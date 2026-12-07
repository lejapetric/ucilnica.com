// api/models/test-pregled.js
// Ročno testiranje (admin stran Testiranje): katero stran ali polo je admin preveril in kakšen je bil
// takrat odtis njene vsebine. Če je odtis zdaj drugačen, se je stran vmes spremenila (»Preveri znova«).
import mongoose from "mongoose";

const testPregledSchema = new mongoose.Schema(
  {
    kljuc: { type: String, required: true, unique: true }, // id postavke iz api/utils/testiranje.js
    odtis: { type: String, required: true },
    admin: { type: String, required: true }, // e-naslov admina, ki je odkljukal
    cas: { type: Date, default: Date.now },
  },
  { versionKey: false }
);

export default mongoose.model("TestPregled", testPregledSchema, "test_pregledi");
