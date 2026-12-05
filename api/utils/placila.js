// api/utils/placila.js
// Stripe: cene so nastavljene v Stripe nadzorni plošči, tukaj so samo njihovi id-ji (iz .env).
import Stripe from "stripe";

export const PLACLJIVI_PAKETI = ["osnovni", "premium"];

// mesecno in letno sta naročnini (Stripe ju obnavlja sam),
// solsko je enkratno plačilo za 10 mesecev dostopa.
export const OBDOBJA = {
  mesecno: { naziv: "Mesečno", narocnina: true },
  letno: { naziv: "Letno", narocnina: true },
  solsko: { naziv: "Šolsko leto (10 mesecev)", narocnina: false, meseci: 10 },
};

let klient = null;
export function stripeKlient() {
  if (!process.env.STRIPE_SECRET_KEY) return null;
  klient ??= new Stripe(process.env.STRIPE_SECRET_KEY);
  return klient;
}

// STRIPE_CENA_OSNOVNI_MESECNO, STRIPE_CENA_PREMIUM_SOLSKO, ...
export function cenaId(paket, obdobje) {
  return process.env[`STRIPE_CENA_${paket.toUpperCase()}_${obdobje.toUpperCase()}`] || null;
}

// Obratno: iz id-ja cene na računu ugotovi paket in obdobje
export function paketZaCeno(id) {
  for (const paket of PLACLJIVI_PAKETI) {
    for (const obdobje of Object.keys(OBDOBJA)) {
      if (id && cenaId(paket, obdobje) === id) return { paket, obdobje };
    }
  }
  return null;
}

// Podaljša dostop za n mesecev od danes ali od konca veljavnega paketa, če je kasnejši
export function podaljsaj(paketVelja, meseci, zdaj = new Date()) {
  const zacetek = paketVelja && new Date(paketVelja) > zdaj ? new Date(paketVelja) : new Date(zdaj);
  const konec = new Date(zacetek);
  konec.setMonth(konec.getMonth() + meseci);
  return konec;
}

export const kasnejsi = (a, b) => (!a ? b : !b ? a : new Date(Math.max(new Date(a), new Date(b))));

// --- Podatki za račun (vpiše jih kupec pred plačilom) ---
const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
// Države EU + nekaj sosednjih; Stripe zahteva dvočrkovno oznako (ISO 3166-1)
export const DRZAVE = {
  SI: "Slovenija", HR: "Hrvaška", AT: "Avstrija", IT: "Italija", HU: "Madžarska", DE: "Nemčija",
  BA: "Bosna in Hercegovina", RS: "Srbija",
};

export class NapakaPodatkov extends Error {}

const niz = (v, naziv, najvec, obvezno = true) => {
  const s = typeof v === "string" ? v.trim().replace(/\s+/g, " ") : "";
  if (obvezno && !s) throw new NapakaPodatkov(`Vpiši ${naziv}.`);
  if (s.length > najvec) throw new NapakaPodatkov(`Polje »${naziv}« je predolgo.`);
  return s;
};

// Preveri podatke z obrazca; vrne očiščen objekt ali vrže NapakaPodatkov
export function preveriPodatkeZaRacun(p = {}) {
  const podatki = {
    ime: niz(p.ime, "ime in priimek plačnika", 100),
    email: niz(p.email, "e-naslov za račun", 254).toLowerCase(),
    ulica: niz(p.ulica, "ulico in hišno številko", 120),
    posta: niz(p.posta, "poštno številko", 10),
    kraj: niz(p.kraj, "kraj", 60),
    drzava: niz(p.drzava || "SI", "državo", 2).toUpperCase(),
    podjetje: niz(p.podjetje, "podjetje ali šolo", 120, false),
    davcna: niz(p.davcna, "davčno številko", 20, false).toUpperCase().replace(/\s/g, ""),
  };
  if (!EMAIL.test(podatki.email)) throw new NapakaPodatkov("E-naslov za račun ni veljaven.");
  if (!Object.hasOwn(DRZAVE, podatki.drzava)) throw new NapakaPodatkov("Izberi državo s seznama.");
  if (podatki.drzava === "SI" && !/^\d{4}$/.test(podatki.posta))
    throw new NapakaPodatkov("Poštna številka ima 4 števke.");
  if (podatki.davcna && !/^(SI)?\d{8}$|^(?!SI)[A-Z]{2}[0-9A-Z]{2,13}$/.test(podatki.davcna))
    throw new NapakaPodatkov("Davčna številka ni v pravi obliki (npr. SI12345678).");
  if (podatki.davcna && !podatki.podjetje)
    throw new NapakaPodatkov("Ob davčni številki vpiši še ime podjetja ali šole.");
  if (p.pogoji !== true) throw new NapakaPodatkov("Za nakup moraš sprejeti pogoje uporabe.");
  if (p.odstop !== true)
    throw new NapakaPodatkov("Potrdi, da želiš dostop takoj in da s tem izgubiš pravico do odstopa v 14 dneh.");
  return podatki;
}

// Naslov za Stripe kupca
export const stripeNaslov = (p) => ({ line1: p.ulica, postal_code: p.posta, city: p.kraj, country: p.drzava });
