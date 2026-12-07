// api/utils/testiranje.js
// Seznam vseh strani in pol za ročno testiranje (admin stran Testiranje). Vsaka postavka ima odtis vsebine:
// ko admin postavko odkljuka, se shrani odtis, in če je ob naslednjem zagonu drugačen, stran pokaže »Preveri znova«.
//   stran:        vsebina HTML datoteke (pri nalogah za vajo še naloge snovi, pri ustnem delu še vprašanja)
//   pola:         vse naloge, rešitve in postopki pole
// Skupne datoteke (components/, style/) niso v odtisu, sicer bi vsaka sprememba videza označila vse strani.
// Vklopljeno samo na razvojni različici: TESTIRANJE=1 (npr. na Railwayu za development) ali kadar NODE_ENV ni production.
import { createHash } from "node:crypto";
import { readFileSync, readdirSync, statSync } from "node:fs";
import { join, relative, sep } from "node:path";
import { fileURLToPath } from "node:url";
import { snovi, matura, naloge, ustni } from "../data/index.js";

export function testiranjeOmogoceno() {
  if (process.env.TESTIRANJE === "0") return false;
  return process.env.TESTIRANJE === "1" || process.env.NODE_ENV !== "production";
}

const PUBLIC = fileURLToPath(new URL("../../public/", import.meta.url));

export const IMENA = {
  matematika: "Matematika", fizika: "Fizika", kemija: "Kemija", biologija: "Biologija", informatika: "Informatika",
  geografija: "Geografija", zgodovina: "Zgodovina", slovenscina: "Slovenščina", anglescina: "Angleščina",
  nemscina: "Nemščina", francoscina: "Francoščina", italijanscina: "Italijanščina", spanscina: "Španščina",
  psihologija: "Psihologija", sociologija: "Sociologija", filozofija: "Filozofija", ekonomija: "Ekonomija",
  glasba: "Glasba", umetnostna_zgodovina: "Umetnostna zgodovina",
  poklicna_slovenscina: "Slovenščina", poklicna_matematika: "Matematika", poklicna_anglescina: "Angleščina",
  poklicna_italijanscina: "Italijanščina", poklicna_madzarscina: "Madžarščina", poklicna_kemija: "Kemija",
  poklicna_aranzerstvo: "Aranžerstvo", poklicna_avtomehatronika: "Avtomehatronika", poklicna_elektrotehnika: "Elektrotehnika",
  poklicna_farmacija: "Farmacija", poklicna_frizerstvo: "Frizerstvo",
  poklicna_gastronomija_turisticne: "Gastronomske in turistične storitve", poklicna_gastronomija_turizem: "Gastronomija in turizem",
  poklicna_gospodarstvo: "Ekonomski tehnik", poklicna_graditev_objektov: "Gradbeništvo", poklicna_kmetijstvo: "Kmetijstvo",
  poklicna_kozmetika: "Kozmetika", poklicna_logistika: "Logistika", poklicna_medijska_tehnologija: "Medijska tehnologija",
  poklicna_mehatronika: "Mehatronika", poklicna_naravovarstvo: "Naravovarstvo", poklicna_predsolska_vzgoja: "Predšolska vzgoja",
  poklicna_racunalnistvo: "Računalništvo", poklicna_strojnistvo: "Strojništvo", poklicna_veterinarstvo: "Veterinarstvo",
  poklicna_zasebno_varovanje: "Zasebno varovanje", poklicna_zdravstvena_nega: "Zdravstvena nega", poklicna_zivilstvo: "Živilstvo",
  splosno: "Splošne strani",
};
export const imePredmeta = (p) => (IMENA[p] ?? p) + (p.startsWith("poklicna_") ? " (PM)" : "");
export const SKUPINE = ["Strani predmeta", "Razlage", "Plonk listki", "Naloge za vajo", "Ustni del", "Zvezek", "Strani mature", "Prave pole", "Vadbene pole", "Splošne strani"];

// JSON z urejenimi ključi, da je odtis enak ne glede na vrstni red polj
function urejeno(v) {
  if (Array.isArray(v)) return `[${v.map(urejeno).join(",")}]`;
  if (v && typeof v === "object")
    return `{${Object.keys(v).sort().filter((k) => v[k] !== undefined).map((k) => `${JSON.stringify(k)}:${urejeno(v[k])}`).join(",")}}`;
  return JSON.stringify(v ?? null);
}
const odtis = (...deli) => {
  const h = createHash("sha1");
  for (const d of deli) h.update(d);
  return h.digest("hex").slice(0, 12);
};
const kljuc = (s) => createHash("sha1").update(s).digest("hex").slice(0, 10);

function vseHtml(mapa, izid = []) {
  for (const ime of readdirSync(mapa).sort()) {
    const pot = join(mapa, ime);
    if (statSync(pot).isDirectory()) vseHtml(pot, izid);
    else if (ime.endsWith(".html")) izid.push(pot);
  }
  return izid;
}

const naslovStrani = (html) => {
  const m = html.match(/<h1[^>]*>([\s\S]*?)<\/h1>/) ?? html.match(/<title>([\s\S]*?)<\/title>/);
  if (!m) return "";
  return m[1].replace(/<[^>]+>/g, "").replace(/&amp;/g, "&").replace(/&nbsp;/g, " ").replace(/\s+/g, " ").trim();
};

function zgradiSeznam() {
  const naslovSnovi = new Map(snovi.map((s) => [`${s.predmet}/${s.slug}`, s.naslov]));
  const vaje = new Map();
  for (const n of naloge) {
    const k = `${n.predmet}/${n.poglavje}`;
    if (!vaje.has(k)) vaje.set(k, []);
    vaje.get(k).push(n);
  }
  const ustniPo = new Map();
  for (const v of ustni) {
    const p = v.predmet ?? "matematika";
    if (!ustniPo.has(p)) ustniPo.set(p, []);
    ustniPo.get(p).push(v);
  }
  const postavke = [];
  const dodaj = (k, predmet, skupina, naslov, url, h, red = 0) =>
    postavke.push({ id: kljuc(k), predmet, ime: imePredmeta(predmet), skupina, naslov, url, odtis: h, red });

  for (const datoteka of vseHtml(PUBLIC)) {
    const rel = relative(PUBLIC, datoteka).split(sep).join("/");
    if (rel.startsWith("components/") || rel.startsWith("predogled/")) continue;
    const surovo = readFileSync(datoteka);
    const html = surovo.toString("utf8");
    const url = "/" + rel;
    const deli = rel.split("/");
    let h = odtis(surovo);
    if (deli[0] !== "views") {
      dodaj("stran:" + rel, "splosno", "Splošne strani", naslovStrani(html) || rel, url, h);
      continue;
    }
    const predmet = deli[1];
    const ime = deli.at(-1);
    if (deli[2] === "snov" && deli.length === 5) {
      const slug = deli[3];
      const ns = naslovSnovi.get(`${predmet}/${slug}`) ?? slug;
      let skupina = "Razlage";
      let naslov = ns;
      if (ime.endsWith("_plonk.html")) skupina = "Plonk listki";
      else if (ime.endsWith("_naloge.html")) {
        skupina = "Naloge za vajo";
        h = odtis(surovo, urejeno(vaje.get(`${predmet}/${slug}`) ?? []));
      } else if (!ime.endsWith("_razlaga.html")) naslov = naslovStrani(html) || ime;
      dodaj("stran:" + rel, predmet, skupina, naslov, url, h);
    } else if (deli[2] === "naloge") {
      const stevila = [...vaje].filter(([k]) => k.startsWith(predmet + "/")).map(([k, v]) => [k, v.length]).sort();
      dodaj("stran:" + rel, predmet, "Naloge za vajo", "Vse naloge predmeta (filtri)", url, odtis(surovo, urejeno(stevila)), -1);
    } else if (deli[2] === "ustni") {
      dodaj("stran:" + rel, predmet, "Ustni del", naslovStrani(html) || ime, url, odtis(surovo, urejeno(ustniPo.get(predmet) ?? [])));
    } else if (deli[2] === "matura") {
      const naslov = `${deli.includes("vaja") ? "Vaja: " : ""}${naslovStrani(html) || ime} (${deli.slice(3).join("/")})`;
      dodaj("stran:" + rel, predmet, "Strani mature", naslov, url, h);
    } else if (deli[2] === "zvezek") {
      dodaj("stran:" + rel, predmet, "Zvezek", naslovStrani(html) || ime, url, h);
    } else {
      dodaj("stran:" + rel, predmet, "Strani predmeta", naslovStrani(html) || ime, url, h, -1);
    }
  }

  const ROKI = ["spomladanski", "jesenski", "zimski", "predmaturitetni"];
  for (const p of matura) {
    const vadbena = p.vrsta !== "uradna";
    const leto = Number(p.leto);
    const dveRavni = p.raven === "osnovna" || p.raven === "visja";
    const url = `/views/${p.predmet}/matura${vadbena ? "/vaja" : ""}/pole/leto.html?leto=${leto}${dveRavni ? `&raven=${p.raven}` : ""}#${p.id}`;
    const n = (p.naloge ?? []).length;
    const naslov = `${leto} ${p.rok ?? ""}${dveRavni ? `, ${p.raven} raven` : ""}${p.stevilka ? `, pola ${p.stevilka}` : ""} (${n} ${n === 1 ? "naloga" : n === 2 ? "nalogi" : n < 5 ? "naloge" : "nalog"})`;
    const rok = ROKI.includes(p.rok) ? ROKI.indexOf(p.rok) : 9;
    dodaj((vadbena ? "vadbena:" : "pola:") + p.id, p.predmet, vadbena ? "Vadbene pole" : "Prave pole", naslov, url, odtis(urejeno(p)), -leto * 100 + rok * 10 + (Number(p.stevilka) || 0));
  }
  return postavke;
}

let predpomnilnik = null;
// Vsebina se spremeni samo ob novi različici strani, zato se seznam zgradi enkrat (v razvoju vsakih 30 s znova).
export function seznamZaTestiranje() {
  const zdaj = Date.now();
  const star = process.env.NODE_ENV !== "production" && predpomnilnik && zdaj - predpomnilnik.cas > 30_000;
  if (!predpomnilnik || star) predpomnilnik = { cas: zdaj, postavke: zgradiSeznam() };
  return predpomnilnik.postavke;
}
