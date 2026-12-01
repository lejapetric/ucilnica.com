// api/models/ogled.js
// Dnevnik posameznih obiskov za admin stran: kdaj, katera stran, od kod je obiskovalec prišel,
// naprava, IP in približna lokacija (iz lokalne baze, brez zunanjih storitev). Tudi prijave in registracije.
// Zapisi po 30 dneh izginejo sami (TTL), ker so IP naslovi osebni podatek.
import mongoose from "mongoose";

export const HRAMBA_DNI = 30;

const ogledSchema = new mongoose.Schema({
  cas: { type: Date, default: Date.now },
  dogodek: { type: String, enum: ["ogled", "prijava", "registracija"], default: "ogled" },
  obiskovalec: String, // isti ključ kot v zbirki obiski ("u:<id>" ali "g:<zgoščena vrednost>")
  uporabnik: { type: mongoose.Schema.Types.ObjectId, ref: "Uporabnik" },
  pot: String,
  vir: String, // od kod je prišel (tuja stran), npr. "google.com" ali "instagram.com/…"
  ip: String,
  drzava: String, // "SI"
  regija: String,
  mesto: String,
  brskalnik: String,
  sistem: String,
  naprava: String, // racunalnik, telefon, tablica
  jezik: String,
});

ogledSchema.index({ cas: -1 });
ogledSchema.index({ cas: 1 }, { expireAfterSeconds: HRAMBA_DNI * 24 * 60 * 60, name: "hramba" });
ogledSchema.index({ ip: 1, cas: -1 });
ogledSchema.index({ uporabnik: 1, cas: -1 });

export default mongoose.model("Ogled", ogledSchema, "ogledi");
