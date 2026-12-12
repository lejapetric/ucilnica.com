// api/controllers/profil.js
// Urejanje profila, nastavitev, sprememba gesla in izbris računa prijavljenega uporabnika.
import Uporabnik, { TIPI_SOL, RAVNI } from "../models/uporabnik.js";
import Napredek from "../models/napredek.js";
import Ustni from "../models/ustni.js";
import Priprava from "../models/priprava.js";
import Branje from "../models/branje.js";
import Obisk from "../models/obisk.js";
import { napakaGesla } from "./avtentikacija.js";
import { napakaUporabniskegaImena, jeZasedeno } from "../utils/uporabnisko-ime.js";
import { nastaviPrijavo, pobrisiPrijavo } from "../utils/zeton.js";
import { readdirSync } from "node:fs";
import { fileURLToPath } from "node:url";

// Veljavni predmeti = mape v public/views (splošna: "matematika", poklicna: "poklicna_matematika")
const PREDMETI = new Set(
  readdirSync(fileURLToPath(new URL("../../public/views/", import.meta.url)), { withFileTypes: true })
    .filter((d) => d.isDirectory() && /^[a-z_]+$/.test(d.name))
    .map((d) => d.name)
);
const MAX_PREDMETOV = 40;

const SLIKA = /^data:image\/(jpeg|png|webp);base64,[A-Za-z0-9+/=]+$/;
const MAX_SLIKA = 120_000;

export class Napaka extends Error {
  status = 400;
}

export const besedilo = (v, ime, max = 100, obvezno = false) => {
  if (typeof v !== "string") throw new Napaka(`${ime} ni veljavno.`);
  const t = v.trim();
  if (obvezno && !t) throw new Napaka(`${ime} je obvezno.`);
  if (t.length > max) throw new Napaka(`${ime} je predolgo.`);
  return t;
};

// Prazno ("" ali null) pobriše podatek
export const celo = (v, ime, min, max) => {
  if (v === "" || v === null) return undefined;
  const n = Number(v);
  if (!Number.isInteger(n) || n < min || n > max) throw new Napaka(`${ime} ni veljavna vrednost.`);
  return n;
};

export const izbira = (v, ime, mozne) => {
  if (v === "" || v === null) return undefined;
  if (!mozne.includes(v)) throw new Napaka(`${ime} ni veljavna izbira.`);
  return v;
};

// PATCH /api/jaz  { uporabniskoIme?, ime?, priimek?, starost?, sola?, tipSole?, letnik?, letoMature?,
//                   ravenMatematike?, predmeti?: ["matematika", …], slika?,
//                   nastavitve?: { novice?, opomniki? } }
const posodobi = async (req, res) => {
  const p = req.body ?? {};
  const u = req.uporabnik;
  try {
    if ("uporabniskoIme" in p) {
      const napaka = napakaUporabniskegaImena(p.uporabniskoIme);
      if (napaka) throw new Napaka(napaka);
      if (await jeZasedeno(p.uporabniskoIme, u._id)) throw new Napaka("To uporabniško ime je že zasedeno. Izberi drugo.");
      u.uporabniskoIme = p.uporabniskoIme.trim();
    }
    if ("ime" in p) u.ime = besedilo(p.ime, "Ime", 100);
    if ("priimek" in p) u.priimek = besedilo(p.priimek, "Priimek", 100);
    if ("sola" in p) u.sola = besedilo(p.sola, "Šola", 120);
    if ("starost" in p) u.starost = celo(p.starost, "Starost", 10, 120);
    if ("letnik" in p) u.letnik = celo(p.letnik, "Letnik", 1, 4);
    if ("letoMature" in p) u.letoMature = celo(p.letoMature, "Leto mature", 2000, 2100);
    if ("tipSole" in p) u.tipSole = izbira(p.tipSole, "Tip šole", TIPI_SOL) ?? "neznano";
    if ("ravenMatematike" in p) u.ravenMatematike = izbira(p.ravenMatematike, "Raven matematike", RAVNI);
    if ("predmeti" in p) {
      if (!Array.isArray(p.predmeti) || p.predmeti.length > MAX_PREDMETOV || !p.predmeti.every((x) => PREDMETI.has(x)))
        throw new Napaka("Izbira predmetov ni veljavna.");
      u.predmeti = [...new Set(p.predmeti)];
    }
    if ("slika" in p) {
      if (p.slika === null || p.slika === "") u.slika = undefined;
      else if (typeof p.slika !== "string" || !SLIKA.test(p.slika) || p.slika.length > MAX_SLIKA)
        throw new Napaka("Slika mora biti JPG, PNG ali WEBP in manjša od 90 KB.");
      else u.slika = p.slika;
    }
    if (p.nastavitve && typeof p.nastavitve === "object") {
      for (const k of ["novice", "opomniki"])
        if (typeof p.nastavitve[k] === "boolean") u.nastavitve[k] = p.nastavitve[k];
    }
  } catch (err) {
    if (err instanceof Napaka) return res.status(400).json({ message: err.message });
    throw err;
  }
  await u.save();
  res.status(200).json(u);
};

// POST /api/jaz/geslo  { staro, novo }
const spremeniGeslo = async (req, res) => {
  const { staro, novo } = req.body ?? {};
  const u = await Uporabnik.findById(req.uporabnik._id).select("+gesloHash");
  if (typeof staro !== "string" || !(await u.preveriGeslo(staro)))
    return res.status(400).json({ message: "Trenutno geslo ni pravilno." });
  const napaka = napakaGesla(novo);
  if (napaka) return res.status(400).json({ message: napaka });
  await u.nastaviGeslo(novo);
  // Odjavi vse ostale naprave (tudi morebitni ukradeni piškotek), ta ostane prijavljena
  u.sejaVerzija = (u.sejaVerzija ?? 0) + 1;
  await u.save();
  nastaviPrijavo(res, u);
  res.status(200).json({ message: "Geslo je spremenjeno. Na drugih napravah si odjavljen(a)." });
};

// Izbriše račun z vsemi podatki uporabnika (uporablja ga tudi admin)
export async function izbrisiRacun(id) {
  await Napredek.deleteMany({ uporabnik: id });
  await Ustni.deleteMany({ uporabnik: id });
  await Priprava.deleteMany({ uporabnik: id });
  await Branje.deleteMany({ uporabnik: id });
  await Obisk.deleteMany({ uporabnik: id });
  await Uporabnik.deleteOne({ _id: id });
}

// DELETE /api/jaz  { geslo }  → izbriše račun in napredek
const izbrisi = async (req, res) => {
  const { geslo } = req.body ?? {};
  const u = await Uporabnik.findById(req.uporabnik._id).select("+gesloHash");
  if (typeof geslo !== "string" || !(await u.preveriGeslo(geslo)))
    return res.status(400).json({ message: "Geslo ni pravilno." });
  await izbrisiRacun(u._id);
  pobrisiPrijavo(res);
  res.status(204).end();
};

export default { posodobi, spremeniGeslo, izbrisi };
