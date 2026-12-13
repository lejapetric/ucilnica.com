// api/utils/uporabnisko-ime.js
// Uporabniško ime: 3–30 znakov, črke (tudi šumniki), številke, pika, podčrtaj in vezaj.
// Edinstveno ne glede na velike/male črke (polje uporabniskoImeKljuc v modelu).
import Uporabnik from "../models/uporabnik.js";

export const UPORABNISKO_IME = /^[\p{L}\p{N}._-]{3,30}$/u;

export function napakaUporabniskegaImena(v) {
  if (typeof v !== "string" || !v.trim()) return "Vpiši uporabniško ime.";
  const t = v.trim();
  if (t.length < 3) return "Uporabniško ime mora imeti vsaj 3 znake.";
  if (t.length > 30) return "Uporabniško ime ima lahko največ 30 znakov.";
  if (!UPORABNISKO_IME.test(t)) return "Uporabniško ime lahko vsebuje le črke, številke, pike, vezaje in podčrtaje (brez presledkov).";
  return null;
}

// "ana marija", "novak" → "AnaMarijaNovak"; brez imena se uporabi začetek e-naslova
export function predlogImena({ ime, priimek, email } = {}) {
  const besede = `${ime ?? ""} ${priimek ?? ""}`.split(/\s+/).map((b) => b.replace(/[^\p{L}\p{N}]/gu, "")).filter(Boolean);
  let osnova = besede.map((b) => b.charAt(0).toLocaleUpperCase("sl") + b.slice(1)).join("");
  if (!osnova) osnova = String(email ?? "").split("@")[0].replace(/[^\p{L}\p{N}._-]/gu, "");
  osnova = osnova.slice(0, 26);
  if (osnova.length < 3) osnova = `Dijak${osnova}`;
  return osnova;
}

// Prvo prosto ime: Osnova, Osnova2, Osnova3 … (zasedena = množica ključev z malimi črkami)
export function prostoIme(osnova, zasedena) {
  if (!zasedena.has(osnova.toLowerCase())) return osnova;
  for (let i = 2; ; i++) {
    const ime = `${osnova.slice(0, 30 - String(i).length)}${i}`;
    if (!zasedena.has(ime.toLowerCase())) return ime;
  }
}

export async function jeZasedeno(ime, razenId) {
  const najden = await Uporabnik.findOne({ uporabniskoImeKljuc: ime.trim().toLowerCase() }).select("_id").lean();
  return Boolean(najden && String(najden._id) !== String(razenId));
}

// Ob zagonu: obstoječim računom brez uporabniškega imena nastavi ImePriimek (ob podvojitvi s številko)
export async function dodeliUporabniskaImena() {
  const brez = await Uporabnik.find({ uporabniskoIme: { $in: [null, ""] } }).select("ime priimek email").lean();
  if (!brez.length) return 0;
  const zasedena = new Set(
    (await Uporabnik.find({ uporabniskoImeKljuc: { $exists: true } }).select("uporabniskoImeKljuc").lean()).map((u) => u.uporabniskoImeKljuc)
  );
  for (const u of brez) {
    const ime = prostoIme(predlogImena(u), zasedena);
    zasedena.add(ime.toLowerCase());
    await Uporabnik.updateOne({ _id: u._id }, { $set: { uporabniskoIme: ime, uporabniskoImeKljuc: ime.toLowerCase() } });
  }
  console.log(`Uporabniška imena: dodeljena ${brez.length} obstoječim računom.`);
  return brez.length;
}
