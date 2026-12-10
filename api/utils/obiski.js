// api/utils/obiski.js
// Štetje obiskov in dnevnik obiskov za admin stran.
//
// Dva vira:
//   1. strežnik (middleware belezObiske): vsaka zahteva strani HTML. To so lahko tudi roboti, ki se
//      izdajajo za brskalnik, zato se te zahteve štejejo samo kot "zahteve".
//   2. brskalnik (POST /api/obisk iz components.js): stran je res prikazana in JavaScript se je izvedel.
//      Samo ti obiskovalci se štejejo kot ljudje, samo ti ogledi gredo v dnevnik obiskov.
//
// Obiskovalec je prijavljen uporabnik (njegov id) ali gost, ki ga določa zgoščena vrednost IP naslova
// in brskalnika s ključem, ki se menja vsak dan (brez piškotkov). Dnevnik obiskov (zbirka ogledi) pa
// hrani tudi IP, približno lokacijo (lokalna baza, brez zunanjih storitev) in napravo; zapisi po
// 30 dneh izginejo sami.
//
// Vse se zbira v pomnilniku in se v bazo zapiše enkrat na minuto, da odpiranje strani ne čaka na bazo.
import crypto from "node:crypto";
import net from "node:net";
import geoip from "fast-geoip";
import Obisk from "../models/obisk.js";
import Ogled from "../models/ogled.js";
import Uporabnik from "../models/uporabnik.js";
import { bazaPovezana } from "../db.js";
import { preberiZeton } from "./zeton.js";

const CASOVNI_PAS = "Europe/Ljubljana";
const IZPRAZNI_MS = 60 * 1000;
const NAJVEC_V_POMNILNIKU = 50_000;
const NAJVEC_OGLEDOV = 20_000;
// Čas na strani: brskalnik sporoča aktivni čas (stran je vidna, obiskovalec ni nedejaven) vsako minuto
const NAJVEC_SEKUND = 120; // eno sporočilo šteje največ 2 minuti
const REZERVA_S = 5; // zamuda omrežja med dvema sporočiloma

// "2026-12-01" po slovenskem času (dan se začne ob polnoči v Sloveniji, ne v UTC)
const oblikaDneva = new Intl.DateTimeFormat("sv-SE", { timeZone: CASOVNI_PAS, year: "numeric", month: "2-digit", day: "2-digit" });
export const dan = (datum = new Date()) => oblikaDneva.format(datum);

// Roboti, iskalniki, AI (Claude, ChatGPT …), predogledi povezav, orodja za preverjanje strani
const BOT =
  /bot\b|bot\/|bot;|crawl|spider|slurp|scrap|facebookexternalhit|meta-external|preview|monitor|uptime|pingdom|headless|lighthouse|pagespeed|gtmetrix|chrome-lighthouse|phantom|selenium|puppeteer|playwright|claude|anthropic|openai|chatgpt|gptbot|perplexity|bytespider|petalbot|yandex|baidu|semrush|ahrefs|mj12|dotbot|ccbot|whatsapp|telegram|discord|slack|skype|linkedin|twitter|pinterest|embedly|quora|vercel|curl|wget|python|httpx|aiohttp|node-fetch|undici|axios|okhttp|go-http|java\/|libwww|scan|check|validator/i;
export const jeBot = (ua) => !ua || ua.length < 20 || BOT.test(ua);

// Odpiranje strani: "/", "/…/stran.html" (ne deli strani v /components/)
export function jeStran(req) {
  if (req.method !== "GET") return false;
  if (req.path.startsWith("/components/") || req.path.startsWith("/api/")) return false;
  if (!(req.path === "/" || req.path.endsWith(".html"))) return false;
  // Brskalnik pove, ali odpira stran ali jo vstavlja v okvir (predogledi), sliko …
  const cilj = req.get("sec-fetch-dest");
  return !cilj || cilj === "document";
}

function obiskovalec(req, danes) {
  const zeton = preberiZeton(req);
  if (zeton) return { kljuc: `u:${zeton.id}`, uporabnik: zeton.id };
  const kljuc = crypto
    .createHmac("sha256", `${process.env.JWT_SECRET ?? ""}|obisk|${danes}`)
    .update(`${req.ip}|${req.get("user-agent") ?? ""}`)
    .digest("base64url")
    .slice(0, 22);
  return { kljuc: `g:${kljuc}`, uporabnik: null };
}

// ------------------------------------------------------------
// Naprava iz glave User-Agent (dovolj natančno za pregled, ne za statistiko brskalnikov)
// ------------------------------------------------------------
export function opisNaprave(ua = "") {
  const brskalnik =
    (/Edg(e|A|iOS)?\//.test(ua) && "Edge") ||
    (/OPR\/|Opera/.test(ua) && "Opera") ||
    (/SamsungBrowser/.test(ua) && "Samsung") ||
    (/Firefox|FxiOS/.test(ua) && "Firefox") ||
    (/Chrome|CriOS/.test(ua) && "Chrome") ||
    (/Safari/.test(ua) && "Safari") ||
    "drugo";
  const sistem =
    (/iPhone|iPad|iPod/.test(ua) && "iOS") ||
    (/Android/.test(ua) && "Android") ||
    (/CrOS/.test(ua) && "ChromeOS") ||
    (/Windows/.test(ua) && "Windows") ||
    (/Mac OS X|Macintosh/.test(ua) && "macOS") ||
    (/Linux/.test(ua) && "Linux") ||
    "drugo";
  const naprava = /iPad|Tablet/.test(ua) || (/Android/.test(ua) && !/Mobile/.test(ua)) ? "tablica" : /Mobi|iPhone|iPod/.test(ua) ? "telefon" : "racunalnik";
  return { brskalnik, sistem, naprava };
}

// Zasebni in posebni naslovi nimajo lokacije
function javniIp(ip) {
  if (!ip) return null;
  const a = ip.startsWith("::ffff:") ? ip.slice(7) : ip;
  if (net.isIPv4(a)) {
    const [x, y] = a.split(".").map(Number);
    if (x === 10 || x === 127 || x === 0 || (x === 172 && y >= 16 && y <= 31) || (x === 192 && y === 168) || (x === 169 && y === 254) || (x === 100 && y >= 64 && y <= 127))
      return null;
    return a;
  }
  if (net.isIPv6(a)) return /^(::1?$|f[cd]|fe[89ab])/i.test(a) ? null : a;
  return null;
}

export async function lokacija(ip) {
  const javni = javniIp(ip);
  if (!javni) return {};
  try {
    const l = await geoip.lookup(javni);
    return l ? { drzava: l.country || undefined, regija: l.region || undefined, mesto: l.city || undefined } : {};
  } catch {
    return {};
  }
}

// Od kod je obiskovalec prišel: samo tuje strani, brez poizvedbe (?…), da ne shranimo osebnih podatkov iz naslova
export function virObiska(vir, gostitelj) {
  if (typeof vir !== "string" || !vir) return undefined;
  try {
    const u = new URL(vir);
    if (!/^https?:$/.test(u.protocol)) return undefined;
    const host = u.hostname.replace(/^www\./, "").toLowerCase();
    if (gostitelj && host === String(gostitelj).replace(/^www\./, "").split(":")[0].toLowerCase()) return undefined;
    const pot = u.pathname === "/" ? "" : u.pathname.slice(0, 80);
    return (host + pot).slice(0, 120);
  } catch {
    return undefined;
  }
}

// ------------------------------------------------------------
// Zbiranje v pomnilniku
// ------------------------------------------------------------
// dan|obiskovalec → { dan, obiskovalec, uporabnik, ogledi, zahteve, cas, clovek, zadnji }
let cakajoci = new Map();
// obiskovalec → kdaj je nazadnje sporočil čas (da več zavihkov ali ponarejena sporočila ne štejejo
// več časa, kot ga je res minilo)
let zadnjiCas = new Map();
// posamezni ogledi in prijave za dnevnik
let dnevnik = [];

function zapis(req, zdaj) {
  const danes = dan(zdaj);
  const { kljuc, uporabnik } = obiskovalec(req, danes);
  const id = `${danes}|${kljuc}`;
  let z = cakajoci.get(id);
  if (!z) {
    if (cakajoci.size >= NAJVEC_V_POMNILNIKU) return null;
    z = { dan: danes, obiskovalec: kljuc, uporabnik, ogledi: 0, zahteve: 0, cas: 0, clovek: false, zadnji: zdaj };
    cakajoci.set(id, z);
  }
  z.zadnji = zdaj;
  return z;
}

// Strežnik: zahteva strani (lahko tudi robot)
export function zabeleziZahtevo(req, zdaj = new Date()) {
  if (jeBot(req.get("user-agent"))) return;
  const z = zapis(req, zdaj);
  if (z) z.zahteve++;
}

// Brskalnik: stran je prikazana (POST /api/obisk)
export function zabeleziOgled(req, { pot, vir } = {}, zdaj = new Date()) {
  if (jeBot(req.get("user-agent"))) return false;
  const z = zapis(req, zdaj);
  if (!z) return false;
  z.ogledi++;
  z.clovek = true;
  dodajVDnevnik(req, "ogled", z, zdaj, {
    pot: typeof pot === "string" && pot.startsWith("/") ? pot.slice(0, 200) : undefined,
    vir: virObiska(vir, req.get("host")),
  });
  return true;
}

// Brskalnik: obiskovalec je bil toliko sekund aktiven na strani (POST /api/obisk/cas).
// Šteje se največ toliko, kolikor je minilo od prejšnjega sporočila tega obiskovalca.
export function zabeleziCas(req, { sekunde } = {}, zdaj = new Date()) {
  if (jeBot(req.get("user-agent"))) return 0;
  const s = Math.floor(Number(sekunde));
  if (!Number.isFinite(s) || s <= 0) return 0;
  const z = zapis(req, zdaj);
  if (!z) return 0;
  const prej = zadnjiCas.get(z.obiskovalec);
  const minilo = prej ? (zdaj - prej) / 1000 + REZERVA_S : NAJVEC_SEKUND;
  const dodaj = Math.max(0, Math.min(s, NAJVEC_SEKUND, Math.floor(minilo)));
  zadnjiCas.set(z.obiskovalec, zdaj);
  z.cas += dodaj;
  z.clovek = true;
  return dodaj;
}

// Prijava ali registracija (iz kontrolerja)
export function zabeleziDogodek(req, dogodek, uporabnik, zdaj = new Date()) {
  dodajVDnevnik(req, dogodek, { obiskovalec: `u:${uporabnik._id}`, uporabnik: String(uporabnik._id) }, zdaj, {});
}

function dodajVDnevnik(req, dogodek, z, zdaj, dodatno) {
  if (dnevnik.length >= NAJVEC_OGLEDOV) return;
  const jezik = String(req.get("accept-language") ?? "").split(",")[0].trim().slice(0, 20) || undefined;
  dnevnik.push({
    cas: zdaj,
    dogodek,
    obiskovalec: z.obiskovalec,
    uporabnik: z.uporabnik ?? undefined,
    ip: req.ip,
    jezik,
    ...opisNaprave(req.get("user-agent") ?? ""),
    ...dodatno,
  });
}

// Middleware pred statičnimi datotekami: zabeleži zahtevo strani, ko je odgovor uspešen
export function belezObiske(req, res, next) {
  if (jeStran(req)) res.on("finish", () => res.statusCode < 400 && zabeleziZahtevo(req));
  next();
}

// Zapiše zbrane obiske v bazo. Pokliče ga časovnik in admin stran (da so številke sveže).
export async function izprazniObiske() {
  // stara sporočila časa niso več potrebna (prej kot pred NAJVEC_SEKUND se tako ali tako ne štejejo)
  const meja = Date.now() - NAJVEC_SEKUND * 1000;
  for (const [k, cas] of zadnjiCas) if (cas < meja) zadnjiCas.delete(k);
  if ((!cakajoci.size && !dnevnik.length) || !bazaPovezana()) return;
  const zapisi = [...cakajoci.values()];
  const ogledi = dnevnik;
  cakajoci = new Map();
  dnevnik = [];
  try {
    if (zapisi.length)
      await Obisk.bulkWrite(
        zapisi.map((z) => ({
          updateOne: {
            filter: { dan: z.dan, obiskovalec: z.obiskovalec },
            update: {
              $inc: { ogledi: z.ogledi, zahteve: z.zahteve, cas: z.cas },
              ...(z.clovek ? { $set: { clovek: true } } : {}),
              $setOnInsert: { uporabnik: z.uporabnik ?? undefined, zacetek: z.zadnji, ...(z.clovek ? {} : { clovek: false }) },
            },
            upsert: true,
          },
        })),
        { ordered: false }
      );
    if (ogledi.length) {
      const lokacije = new Map();
      for (const o of ogledi) if (!lokacije.has(o.ip)) lokacije.set(o.ip, await lokacija(o.ip));
      await Ogled.insertMany(
        ogledi.map((o) => ({ ...o, ...lokacije.get(o.ip) })),
        { ordered: false }
      );
    }
    // zadnji obisk in skupni čas na strani prijavljenih
    const zadnji = new Map();
    for (const z of zapisi)
      if (z.uporabnik && z.clovek) {
        const prej = zadnji.get(z.uporabnik);
        zadnji.set(z.uporabnik, { zadnji: prej && prej.zadnji > z.zadnji ? prej.zadnji : z.zadnji, cas: (prej?.cas ?? 0) + z.cas });
      }
    if (zadnji.size)
      await Uporabnik.bulkWrite(
        [...zadnji].map(([id, { zadnji: cas, cas: sekunde }]) => ({
          updateOne: {
            filter: { _id: id },
            update: { $max: { zadnjiObisk: cas }, ...(sekunde ? { $inc: { casNaStrani: sekunde } } : {}) },
          },
        })),
        { ordered: false }
      );
  } catch (err) {
    console.error(`Obiskov ni bilo mogoče zapisati: ${err.message}`);
  }
}

// Zažene server.js (testi ne), da se obiski redno zapisujejo
export function zacniBelezenjeObiskov() {
  setInterval(() => izprazniObiske(), IZPRAZNI_MS).unref();
}

// Za teste
export const cakajociObiski = () => [...cakajoci.values()];
export const cakajociOgledi = () => [...dnevnik];
export const pocistiObiske = () => {
  cakajoci = new Map();
  zadnjiCas = new Map();
  dnevnik = [];
};
