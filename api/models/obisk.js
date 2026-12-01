// api/models/obisk.js
// En zapis na obiskovalca in dan: koliko strani je odprl in ali je bil prijavljen.
// Obiskovalec je prijavljen uporabnik (njegov id) ali gost, ki ga določa zgoščena vrednost
// IP naslova in brskalnika z naključno soljo, ki se menja vsak dan (brez piškotkov, IP se ne shrani).
// Zapisi po 400 dneh izginejo sami (TTL).
import mongoose from "mongoose";

const obiskSchema = new mongoose.Schema({
  dan: { type: String, required: true }, // "2026-12-01" (po slovenskem času)
  obiskovalec: { type: String, required: true }, // "u:<id uporabnika>" ali "g:<zgoščena vrednost>"
  uporabnik: { type: mongoose.Schema.Types.ObjectId, ref: "Uporabnik" },
  ogledi: { type: Number, default: 0 },
  zacetek: { type: Date, default: Date.now },
});

obiskSchema.index({ dan: 1, obiskovalec: 1 }, { unique: true });
obiskSchema.index({ zacetek: 1 }, { expireAfterSeconds: 400 * 24 * 60 * 60 });

export default mongoose.model("Obisk", obiskSchema, "obiski");
