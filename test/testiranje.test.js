// Admin stran Testiranje: seznam strani in pol z odtisi, kljukice in »preveri znova«.
// Baza je nadomeščena s seznamom v pomnilniku (MongoDB v testih ni na voljo).
import { test, before, after, beforeEach } from "node:test";
import assert from "node:assert/strict";
import mongoose from "mongoose";
import jwt from "jsonwebtoken";

process.env.JWT_SECRET = "testna-skrivnost";
process.env.NODE_ENV ??= "test";
process.env.ADMIN_EMAIL = "leja@primer.si";
const { default: app } = await import("../app.js");
const { default: Uporabnik } = await import("../api/models/uporabnik.js");
const { default: TestPregled } = await import("../api/models/test-pregled.js");
const { seznamZaTestiranje, testiranjeOmogoceno } = await import("../api/utils/testiranje.js");
const { ponastaviOmejitve } = await import("../api/middleware/varnost.js");

const nov = (podatki) => new Uporabnik({ gesloHash: "x", ...podatki });
const leja = nov({ ime: "Leja", email: "leja@primer.si" });
const ana = nov({ ime: "Ana", email: "ana@primer.si" });
let pregledi;
const zSelect = (v) => ({ select: () => v, lean: () => v, then: (ok, err) => Promise.resolve(v).then(ok, err) });
Uporabnik.findById = (id) => zSelect([leja, ana].find((u) => String(u._id) === String(id)) ?? null);
TestPregled.find = () => ({ lean: async () => [...pregledi.values()] });
TestPregled.updateOne = async (q, u) => void pregledi.set(q.kljuc, { kljuc: q.kljuc, ...u.$set });
TestPregled.deleteOne = async (q) => void pregledi.delete(q.kljuc);
Object.defineProperty(mongoose.connection, "readyState", { get: () => 1, configurable: true });

let server, url;
before(async () => {
  server = app.listen(0);
  await new Promise((r) => server.once("listening", r));
  url = `http://localhost:${server.address().port}`;
});
after(() => server.close());
beforeEach(() => {
  pregledi = new Map();
  delete process.env.TESTIRANJE;
  ponastaviOmejitve();
});

const piskotek = (u) => `piflar_zeton=${jwt.sign({ sub: String(u._id), v: 0 }, process.env.JWT_SECRET, { algorithm: "HS256" })}`;
const zahteva = (metoda, pot, u, telo) =>
  fetch(url + "/api/admin/testiranje" + pot, {
    method: metoda,
    headers: { ...(u ? { Cookie: piskotek(u) } : {}), ...(telo ? { "Content-Type": "application/json", Origin: url } : { Origin: url }) },
    body: telo ? JSON.stringify(telo) : undefined,
  });

test("seznam ima strani in pole z enoličnimi id-ji in odtisi", () => {
  const s = seznamZaTestiranje();
  assert.ok(s.length > 100);
  assert.equal(new Set(s.map((p) => p.id)).size, s.length, "id-ji so enolični");
  for (const sk of ["Razlage", "Naloge za vajo", "Vadbene pole"]) assert.ok(s.some((p) => p.skupina === sk), sk);
  assert.ok(s.every((p) => /^[a-f0-9]{12}$/.test(p.odtis) && p.url.startsWith("/")));
  assert.deepEqual(seznamZaTestiranje().map((p) => p.odtis), s.map((p) => p.odtis), "odtis je stabilen");
});

test("vklopljeno samo, kadar NODE_ENV ni production ali je TESTIRANJE=1", () => {
  const prej = process.env.NODE_ENV;
  process.env.NODE_ENV = "production";
  assert.equal(testiranjeOmogoceno(), false);
  process.env.TESTIRANJE = "1";
  assert.equal(testiranjeOmogoceno(), true);
  process.env.TESTIRANJE = "0";
  process.env.NODE_ENV = "development";
  assert.equal(testiranjeOmogoceno(), false);
  process.env.NODE_ENV = prej;
});

test("dostop: gost 401, navaden uporabnik 404, na produkciji brez TESTIRANJE 404", async () => {
  assert.equal((await zahteva("GET", "")).status, 401);
  assert.equal((await zahteva("GET", "", ana)).status, 404);
  const prej = process.env.NODE_ENV;
  process.env.NODE_ENV = "production";
  assert.equal((await zahteva("GET", "", leja)).status, 404);
  assert.deepEqual(await (await zahteva("GET", "/omogoceno", leja)).json(), { omogoceno: false });
  process.env.NODE_ENV = prej;
  assert.equal((await zahteva("GET", "", leja)).status, 200);
});

test("kljukica: preverjeno, preveri znova po spremembi, odstranitev", async () => {
  const prva = seznamZaTestiranje()[0];
  let res = await zahteva("PUT", "/" + prva.id, leja, { preverjeno: true });
  assert.equal(res.status, 200);
  assert.equal((await res.json()).stanje, "ok");
  let seznam = (await (await zahteva("GET", "", leja)).json()).postavke;
  assert.equal(seznam.find((p) => p.id === prva.id).stanje, "ok");
  assert.equal(seznam.find((p) => p.id === prva.id).odtis, undefined, "odtis ostane na strežniku");

  pregledi.get(prva.id).odtis = "000000000000"; // vsebina se je vmes spremenila
  seznam = (await (await zahteva("GET", "", leja)).json()).postavke;
  assert.equal(seznam.find((p) => p.id === prva.id).stanje, "znova");

  res = await zahteva("PUT", "/" + prva.id, leja, { preverjeno: false });
  assert.equal((await res.json()).stanje, "ne");
  assert.equal(pregledi.size, 0);

  assert.equal((await zahteva("PUT", "/neobstaja12", leja, { preverjeno: true })).status, 404);
  assert.equal((await zahteva("PUT", "/" + prva.id, leja, { preverjeno: "da" })).status, 400);
});
