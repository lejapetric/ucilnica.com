// Varnostne glave, zaščita pred CSRF, omejitev poskusov prijave in neveljavni piškotki.
import { test, before, after } from "node:test";
import assert from "node:assert/strict";
import mongoose from "mongoose";
import jwt from "jsonwebtoken";

process.env.JWT_SECRET = "testna-skrivnost";
process.env.NODE_ENV ??= "test";
const { default: app } = await import("../app.js");
const { default: Uporabnik } = await import("../api/models/uporabnik.js");
const { ponastaviOmejitve } = await import("../api/middleware/varnost.js");

const ana = new Uporabnik({ ime: "Ana", email: "ana@primer.si", gesloHash: "x" });
const zSelect = (v) => ({ select: () => v, then: (ok, err) => Promise.resolve(v).then(ok, err) });
Uporabnik.findOne = () => zSelect(null);
Uporabnik.findById = (id) => zSelect(String(id) === String(ana._id) ? ana : null);
Object.defineProperty(mongoose.connection, "readyState", { get: () => 1, configurable: true });

let server, url, gostitelj;
before(async () => {
  server = app.listen(0);
  await new Promise((r) => server.once("listening", r));
  gostitelj = `localhost:${server.address().port}`;
  url = `http://${gostitelj}`;
});
after(() => server.close());

const post = (pot, body, glave = {}) =>
  fetch(url + pot, { method: "POST", headers: { "Content-Type": "application/json", ...glave }, body: JSON.stringify(body) });

test("varnostne glave na straneh in API", async () => {
  for (const pot of ["/", "/prijava.html", "/api/snovi"]) {
    const res = await fetch(url + pot);
    assert.match(res.headers.get("content-security-policy"), /frame-ancestors 'self'/);
    assert.match(res.headers.get("content-security-policy"), /object-src 'none'/);
    assert.equal(res.headers.get("x-content-type-options"), "nosniff");
    assert.equal(res.headers.get("x-frame-options"), "SAMEORIGIN");
    assert.equal(res.headers.get("x-powered-by"), null);
  }
});

test("CSRF: zahteve s tuje strani so zavrnjene", async () => {
  ponastaviOmejitve();
  const tuja = await post("/api/prijava", { email: "a@b.si", geslo: "x" }, { Origin: "https://napadalec.si" });
  assert.equal(tuja.status, 403);
  const brezOrigin = await post("/api/odjava", {}, { "Sec-Fetch-Site": "cross-site" });
  assert.equal(brezOrigin.status, 403);
  const domaca = await post("/api/prijava", { email: "a@b.si", geslo: "Napacno123" }, { Origin: url });
  assert.equal(domaca.status, 401);
  // GET s tuje strani (npr. povezava) je dovoljen
  assert.equal((await fetch(url + "/api/snovi", { headers: { Origin: "https://napadalec.si" } })).status, 200);
});

test("omejitev poskusov prijave za en e-naslov", async () => {
  ponastaviOmejitve();
  const poskus = () => post("/api/prijava", { email: "zrtev@primer.si", geslo: "Ugibam123" });
  for (let i = 0; i < 10; i++) assert.equal((await poskus()).status, 401);
  const blokiran = await poskus();
  assert.equal(blokiran.status, 429);
  assert.ok(Number(blokiran.headers.get("retry-after")) > 0);
  // Drug e-naslov z istega IP še gre
  assert.equal((await post("/api/prijava", { email: "drug@primer.si", geslo: "Ugibam123" })).status, 401);
  ponastaviOmejitve();
});

test("ponarejen, pokvarjen ali zastarel piškotek ne prijavi", async () => {
  const jaz = (piskotek) => fetch(url + "/api/jaz", { headers: { cookie: piskotek } });
  const veljaven = jwt.sign({ sub: String(ana._id), v: 0 }, process.env.JWT_SECRET);
  assert.equal((await jaz(`piflar_zeton=${veljaven}`)).status, 200);

  // Pokvarjeno kodiranje ne sme podreti strežnika
  assert.equal((await jaz("piflar_zeton=%E0%A4%A")).status, 401);
  // alg: none (brez podpisa)
  const brezPodpisa = jwt.sign({ sub: String(ana._id), v: 0 }, null, { algorithm: "none" });
  assert.equal((await jaz(`piflar_zeton=${brezPodpisa}`)).status, 401);
  // Podpisan z drugim ključem
  assert.equal((await jaz(`piflar_zeton=${jwt.sign({ sub: String(ana._id) }, "drug-kljuc")}`)).status, 401);
  // Izdan pred spremembo gesla (stara različica seje)
  ana.sejaVerzija = 1;
  assert.equal((await jaz(`piflar_zeton=${veljaven}`)).status, 401);
  const nov = jwt.sign({ sub: String(ana._id), v: 1 }, process.env.JWT_SECRET);
  const res = await jaz(`piflar_zeton=${nov}`);
  assert.equal(res.status, 200);
  assert.match(res.headers.get("cache-control"), /no-store/);
  assert.equal((await res.json()).sejaVerzija, undefined);
});
