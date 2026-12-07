// api/controllers/testiranje.js
// Admin stran Testiranje: seznam vseh strani in pol s kljukicami »preverjeno«.
// Samo za admine in samo na razvojni različici (testiranjeOmogoceno), drugje pot ne obstaja.
import TestPregled from "../models/test-pregled.js";
import { seznamZaTestiranje, testiranjeOmogoceno, SKUPINE } from "../utils/testiranje.js";

const ID = /^[a-f0-9]{10}$/;

function samoNaRazvoju(req, res) {
  if (testiranjeOmogoceno()) return true;
  res.status(404).json({ message: "API pot ne obstaja." });
  return false;
}

// GET /api/admin/testiranje/omogoceno  → { omogoceno }  (admin stran pokaže povezavo samo, če je vklopljeno)
const omogoceno = (req, res) => res.json({ omogoceno: testiranjeOmogoceno() });

// GET /api/admin/testiranje  → { skupine, postavke: [{ id, predmet, ime, skupina, naslov, url, red, stanje, cas?, admin? }] }
// stanje: ne (še ni preverjeno) | ok (preverjeno, vsebina enaka) | znova (preverjeno, a se je vsebina vmes spremenila)
async function seznam(req, res, next) {
  if (!samoNaRazvoju(req, res)) return;
  try {
    const pregledi = new Map((await TestPregled.find({}).lean()).map((p) => [p.kljuc, p]));
    const postavke = seznamZaTestiranje().map(({ odtis, ...p }) => {
      const pr = pregledi.get(p.id);
      if (!pr) return { ...p, stanje: "ne" };
      return { ...p, stanje: pr.odtis === odtis ? "ok" : "znova", cas: pr.cas, admin: pr.admin };
    });
    res.json({ skupine: SKUPINE, postavke });
  } catch (e) {
    next(e);
  }
}

// PUT /api/admin/testiranje/:id  { preverjeno: true | false }
async function oznaci(req, res, next) {
  if (!samoNaRazvoju(req, res)) return;
  try {
    const { id } = req.params;
    const postavka = ID.test(id) && seznamZaTestiranje().find((p) => p.id === id);
    if (!postavka) return res.status(404).json({ message: "Te strani ali pole ni na seznamu." });
    if (typeof req.body?.preverjeno !== "boolean") return res.status(400).json({ message: "Manjka preverjeno (true ali false)." });
    if (!req.body.preverjeno) {
      await TestPregled.deleteOne({ kljuc: id });
      return res.json({ id, stanje: "ne" });
    }
    const cas = new Date();
    await TestPregled.updateOne(
      { kljuc: id },
      { $set: { odtis: postavka.odtis, admin: req.uporabnik.email, cas } },
      { upsert: true }
    );
    res.json({ id, stanje: "ok", cas, admin: req.uporabnik.email });
  } catch (e) {
    next(e);
  }
}

export default { omogoceno, seznam, oznaci };
