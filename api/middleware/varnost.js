// api/middleware/varnost.js
// Zaščita pred pogostimi napadi:
//   varnostneGlave   glave HTTP (CSP, prepoved vstavljanja strani v tuj okvir, HSTS …)
//   preveriIzvor     zahteve, ki kaj spremenijo (POST, PUT, PATCH, DELETE), sprejme samo s te strani (CSRF)
//   omejitev         največ n zahtev v časovnem oknu na IP, e-naslov ali uporabnika (ugibanje gesel, pošiljanje e-pošte)
import { javniNaslov } from "../utils/seo.js";
import { CSP_OGLASI, oglasiVklopljeni } from "../utils/oglasi.js";

// ------------------------------------------------------------
// Glave
// ------------------------------------------------------------
// Strani uporabljajo vrstične skripte (<script> in onclick=…), zato 'unsafe-inline' ostane.
// CSP kljub temu omeji, od kod se smejo nalagati skripte, slogi in pisave in kam sme stran
// pošiljati podatke (connect-src, form-action), in prepove vstavljanje strani v tuje okvirje.
// YouTube: predvajalnik (iframe_api, okvir youtube-nocookie) in sličice videov (i.ytimg.com).
function sestaviCsp(oglasi) {
  const d = (seznam, kljuc) => (oglasi ? [...seznam, ...CSP_OGLASI[kljuc]] : seznam).join(" ");
  return [
    "default-src 'self'",
    d(["script-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net https://www.youtube.com"], "script"),
    d(["style-src 'self' 'unsafe-inline' https://fonts.googleapis.com https://cdn.jsdelivr.net"], "style"),
    "font-src 'self' data: https://fonts.gstatic.com https://cdn.jsdelivr.net",
    d(["img-src 'self' data: blob: https://i.ytimg.com"], "img"),
    "media-src 'self' blob:",
    d(["connect-src 'self' https://cdn.jsdelivr.net"], "connect"),
    d(["frame-src 'self' https://www.youtube-nocookie.com https://www.youtube.com"], "frame"),
    "frame-ancestors 'self'",
    "object-src 'none'",
    "base-uri 'self'",
    "form-action 'self'",
  ].join("; ");
}
// Z vklopljenimi oglasi (ADSENSE_CLIENT ali OGLASI_PREDOGLED) CSP dovoli še Googlove oglasne domene
const CSP = sestaviCsp(oglasiVklopljeni());

export function varnostneGlave(req, res, next) {
  res.setHeader("Content-Security-Policy", CSP);
  res.setHeader("X-Content-Type-Options", "nosniff");
  res.setHeader("X-Frame-Options", "SAMEORIGIN");
  res.setHeader("Referrer-Policy", "strict-origin-when-cross-origin");
  res.setHeader("Cross-Origin-Opener-Policy", "same-origin");
  res.setHeader("Permissions-Policy", "camera=(), microphone=(), geolocation=(), payment=()");
  // Brskalnik naj stran odpira samo prek HTTPS (le, ko je zahteva že prišla prek HTTPS)
  if (req.secure) res.setHeader("Strict-Transport-Security", "max-age=31536000");
  next();
}

// ------------------------------------------------------------
// CSRF: tuja stran ne sme v imenu prijavljenega uporabnika poslati zahteve, ki kaj spremeni
// ------------------------------------------------------------
const VARNE_METODE = new Set(["GET", "HEAD", "OPTIONS"]);

const gostitelj = (naslov) => {
  try {
    return new URL(naslov).host.toLowerCase();
  } catch {
    return null;
  }
};

export function preveriIzvor(req, res, next) {
  if (VARNE_METODE.has(req.method)) return next();
  const izvor = req.get("origin");
  if (izvor) {
    const dovoljeni = new Set([String(req.get("host") ?? "").toLowerCase(), gostitelj(javniNaslov(req))]);
    if (dovoljeni.has(gostitelj(izvor))) return next();
  } else if (req.get("sec-fetch-site") !== "cross-site") {
    // Brez glave Origin (stari brskalniki, curl, testi): zavrne le, če brskalnik pove, da je zahteva s tuje strani
    return next();
  }
  res.status(403).json({ message: "Zahteva ni dovoljena." });
}

// ------------------------------------------------------------
// Omejitev števila zahtev (v pomnilniku strežnika; dovolj za en strežnik na Railway)
// ------------------------------------------------------------
const stevci = new Map();
const omejitve = new Set();

function pocisti(zdaj) {
  for (const [kljuc, z] of stevci) if (z.konec <= zdaj) stevci.delete(kljuc);
}
setInterval(() => pocisti(Date.now()), 5 * 60 * 1000).unref();

// Za teste: počisti vse števce
export function ponastaviOmejitve() {
  stevci.clear();
}

// ime: ime omejitve, najvec: zahtev v oknu, oknoMs: dolžina okna,
// kljuc(req): po čem šteje (privzeto IP); vrne null, če zahteve ne šteje
export function omejitev({ ime, najvec, oknoMs, kljuc = (req) => req.ip, sporocilo }) {
  if (omejitve.has(ime)) throw new Error(`Omejitev ${ime} že obstaja.`);
  omejitve.add(ime);
  return (req, res, next) => {
    const k = kljuc(req);
    if (k === null || k === undefined || k === "") return next();
    const zdaj = Date.now();
    const id = `${ime}|${k}`;
    let z = stevci.get(id);
    if (!z || z.konec <= zdaj) {
      z = { st: 0, konec: zdaj + oknoMs };
      stevci.set(id, z);
    }
    z.st++;
    if (z.st > najvec) {
      const sekund = Math.ceil((z.konec - zdaj) / 1000);
      res.setHeader("Retry-After", String(sekund));
      const minut = Math.max(1, Math.ceil(sekund / 60));
      return res.status(429).json({
        message: sporocilo ?? `Preveč poskusov. Poskusi znova čez ${minut} min.`,
      });
    }
    next();
  };
}

// Pogosti ključi
export const poEmailu = (req) => {
  const e = req.body?.email;
  return typeof e === "string" ? e.toLowerCase().trim().slice(0, 254) : null;
};
export const poUporabniku = (req) => (req.uporabnik ? String(req.uporabnik._id) : null);
