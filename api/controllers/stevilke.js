// api/controllers/stevilke.js
// Koliko vsebine ima Učilnica (za naslovnico). Podatki se med delovanjem ne spreminjajo,
// zato se preštejejo enkrat ob zagonu.
import { snovi, naloge, matura } from "../data/index.js";

const stevilke = {
  predmeti: new Set(snovi.map((s) => s.predmet)).size,
  razlage: snovi.length,
  naloge: naloge.length,
  pole: matura.length,
};

// GET /api/stevilke → { predmeti, razlage, naloge, pole }
const steviloVsebine = (req, res) => {
  res.status(200).json(stevilke);
};

export default { steviloVsebine };
