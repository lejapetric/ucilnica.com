// api/utils/obiski.js
// Štetje obiskov za admin stran: koliko različnih obiskovalcev je odprlo stran na dan, koliko
// strani so odprli in kdaj je bil uporabnik nazadnje na strani (aktivni uporabniki).
//
// Šteje se samo odpiranje strani (HTML), ne slike, skripte ali klici API. Roboti (Google …) se ne štejejo.
// Gost se prepozna po zgoščeni vrednosti IP naslova in brskalnika s ključem, ki se menja vsak dan,
// zato ga ni mogoče slediti čez dneve, IP pa se ne shrani. Brez piškotkov, zato ni potrebna privolitev.
//
// Obiski se zbirajo v pomnilniku in se v bazo zapišejo enkrat na minuto (ena zahteva za vse),
// da odpiranje strani ne čaka na bazo.
import crypto from "node:crypto";
import Obisk from "../models/obisk.js";
import Uporabnik from "../models/uporabnik.js";
import { bazaPovezana } from "../db.js";
import { preberiZeton } from "./zeton.js";

const CASOVNI_PAS = "Europe/Ljubljana";
const IZPRAZNI_MS = 60 * 1000;
const NAJVEC_V_POMNILNIKU = 50_000;

// "2026-12-01" po slovenskem času (dan se začne ob polnoči v Sloveniji, ne v UTC)
const oblikaDneva = new Intl.DateTimeFormat("sv-SE", { timeZone: CASOVNI_PAS, year: "numeric", month: "2-digit", day: "2-digit" });
export const dan = (datum = new Date()) => oblikaDneva.format(datum);

const BOT = /bot|crawl|spider|slurp|facebookexternalhit|preview|monitor|headless|lighthouse|curl|wget|python|node-fetch|axios|go-http|java\//i;
export const jeBot = (ua) => !ua || BOT.test(ua);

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

// dan|obiskovalec → { dan, obiskovalec, uporabnik, ogledi }
let cakajoci = new Map();

export function zabeleziObisk(req, zdaj = new Date()) {
  if (jeBot(req.get("user-agent"))) return;
  const danes = dan(zdaj);
  const { kljuc, uporabnik } = obiskovalec(req, danes);
  const id = `${danes}|${kljuc}`;
  const z = cakajoci.get(id);
  if (z) z.ogledi++;
  else if (cakajoci.size < NAJVEC_V_POMNILNIKU) cakajoci.set(id, { dan: danes, obiskovalec: kljuc, uporabnik, ogledi: 1, zadnji: zdaj });
  if (z) z.zadnji = zdaj;
}

// Middleware pred statičnimi datotekami: zabeleži odprto stran, ko je odgovor uspešen
export function belezObiske(req, res, next) {
  if (jeStran(req)) res.on("finish", () => res.statusCode < 400 && zabeleziObisk(req));
  next();
}

// Zapiše zbrane obiske v bazo. Pokliče ga časovnik in admin stran (da so številke sveže).
export async function izprazniObiske() {
  if (!cakajoci.size || !bazaPovezana()) return;
  const zapisi = [...cakajoci.values()];
  cakajoci = new Map();
  try {
    await Obisk.bulkWrite(
      zapisi.map((z) => ({
        updateOne: {
          filter: { dan: z.dan, obiskovalec: z.obiskovalec },
          update: { $inc: { ogledi: z.ogledi }, $setOnInsert: { uporabnik: z.uporabnik ?? undefined, zacetek: z.zadnji } },
          upsert: true,
        },
      })),
      { ordered: false }
    );
    const zadnji = new Map();
    for (const z of zapisi) if (z.uporabnik) zadnji.set(z.uporabnik, z.zadnji);
    if (zadnji.size)
      await Uporabnik.bulkWrite(
        [...zadnji].map(([id, cas]) => ({ updateOne: { filter: { _id: id }, update: { $max: { zadnjiObisk: cas } } } })),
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
export const pocistiObiske = () => void (cakajoci = new Map());
