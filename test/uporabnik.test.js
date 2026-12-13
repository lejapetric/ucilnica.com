import { test } from "node:test";
import assert from "node:assert/strict";
import Uporabnik from "../api/models/uporabnik.js";

test("geslo se shrani kot hash in ga je mogoče preveriti", async () => {
  const u = new Uporabnik({ ime: "Ana", email: " Ana@Primer.si " });
  await u.nastaviGeslo("skrivnost123");
  assert.notEqual(u.gesloHash, "skrivnost123");
  assert.equal(await u.preveriGeslo("skrivnost123"), true);
  assert.equal(await u.preveriGeslo("napacno"), false);
  assert.equal(u.email, "ana@primer.si");
  assert.equal(u.paket, "brezplacno");
  assert.equal("gesloHash" in u.toJSON(), false);
});

test("paket je lahko samo brezplacno, osnovni ali premium", () => {
  const u = new Uporabnik({ ime: "Ana", email: "a@b.si", gesloHash: "x", paket: "osnovni" });
  assert.equal(u.validateSync(), undefined);
  u.paket = "zlati";
  assert.ok(u.validateSync()?.errors.paket);
});

test("uporabniško ime iz imena in priimka, ob podvojitvi s številko", async () => {
  const { predlogImena, prostoIme, napakaUporabniskegaImena } = await import("../api/utils/uporabnisko-ime.js");
  assert.equal(predlogImena({ ime: "leja", priimek: "Petrič" }), "LejaPetrič");
  assert.equal(predlogImena({ ime: "Ana Marija", priimek: "Novak-Kos" }), "AnaMarijaNovakKos");
  assert.equal(predlogImena({ ime: "", email: "bor.kos@primer.si" }), "bor.kos");
  assert.equal(predlogImena({ ime: "A", email: "x@y.si" }), "DijakA");
  assert.equal(prostoIme("AnaNovak", new Set(["ananovak", "ananovak2"])), "AnaNovak3");
  assert.equal(napakaUporabniskegaImena("LejaPetrič"), null);
  assert.ok(napakaUporabniskegaImena("Leja Petrič"));
  const u = new Uporabnik({ uporabniskoIme: "LejaPetrič", email: "l@p.si", gesloHash: "x" });
  assert.equal(u.validateSync(), undefined);
  assert.equal(u.uporabniskoImeKljuc, "lejapetrič");
  assert.equal("uporabniskoImeKljuc" in u.toJSON(), false);
});
