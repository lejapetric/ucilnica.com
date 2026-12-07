import { test } from "node:test";
import assert from "node:assert/strict";
import { adsTxt, brezOglasov, nastavitveOglasov, odgovorOglasi } from "../api/utils/oglasi.js";

const zdaj = new Date("2026-12-05");
const env = { ADSENSE_CLIENT: "ca-pub-1234567890123456", ADSENSE_REZA_STRAN: "1111111111", ADSENSE_REZA_SPODAJ: "2222222222" };

test("brez nastavitev oglasov ni", () => {
  assert.deepEqual(odgovorOglasi(null, {}, zdaj), { prikazi: false });
  assert.equal(adsTxt({}), "");
});

test("neveljaven id se ne uporabi", () => {
  assert.equal(nastavitveOglasov({ ADSENSE_CLIENT: "pub-123\"><script>" }).client, null);
  assert.equal(nastavitveOglasov({ ...env, ADSENSE_REZA_STRAN: "abc" }).reze.stran, null);
});

test("gost in brezplačni vidita oglase, plačnik ne, potekel paket spet da", () => {
  assert.equal(odgovorOglasi(null, env, zdaj).prikazi, true);
  assert.equal(odgovorOglasi({ paket: "brezplacno" }, env, zdaj).prikazi, true);
  assert.equal(odgovorOglasi({ paket: "osnovni" }, env, zdaj).prikazi, false);
  assert.equal(odgovorOglasi({ paket: "premium", paketVelja: "2027-06-01" }, env, zdaj).prikazi, false);
  assert.equal(odgovorOglasi({ paket: "premium", paketVelja: "2026-01-01" }, env, zdaj).prikazi, true);
  assert.equal(brezOglasov(null, zdaj), false);
});

test("odgovor vsebuje id-je enot, predogled samo brez pravega id-ja", () => {
  const o = odgovorOglasi(null, env, zdaj);
  assert.equal(o.client, env.ADSENSE_CLIENT);
  assert.deepEqual(o.reze, { stran: "1111111111", spodaj: "2222222222" });
  assert.equal(o.predogled, false);
  assert.equal(odgovorOglasi(null, { OGLASI_PREDOGLED: "1" }, zdaj).predogled, true);
});

test("ads.txt", () => {
  assert.equal(adsTxt(env), "google.com, pub-1234567890123456, DIRECT, f08c47fec0942fa0\n");
});
