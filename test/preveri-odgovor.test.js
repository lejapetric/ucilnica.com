import { test } from "node:test";
import assert from "node:assert/strict";
import { preveriOdgovor, parseStevilo } from "../api/utils/preveri-odgovor.js";
import { naloge } from "../api/data/index.js";

test("števila: decimalna vejica, ulomki, toleranca", () => {
  assert.equal(parseStevilo("3,5"), 3.5);
  assert.equal(parseStevilo(" -1/2 "), -0.5);
  assert.ok(Number.isNaN(parseStevilo("")));
  assert.ok(preveriOdgovor({ tip: "stevilo", vrednost: 7 }, " 7 "));
  assert.ok(preveriOdgovor({ tip: "stevilo", vrednost: 0.5 }, "1/2"));
  assert.ok(preveriOdgovor({ tip: "stevilo", vrednost: 3.14159, toleranca: 0.01 }, "3,14"));
  assert.ok(!preveriOdgovor({ tip: "stevilo", vrednost: 7 }, "8"));
  assert.ok(!preveriOdgovor({ tip: "stevilo", vrednost: 0 }, ""));
});

test("množice: vrstni red in zavite oklepaje ni pomemben", () => {
  const odg = { tip: "mnozica", elementi: ["4", "5"] };
  assert.ok(preveriOdgovor(odg, "{5, 4}"));
  assert.ok(preveriOdgovor(odg, "4;5"));
  assert.ok(!preveriOdgovor(odg, "4"));
  assert.ok(!preveriOdgovor(odg, "4, 5, 6"));
  assert.ok(preveriOdgovor({ tip: "mnozica", elementi: [] }, "{}"));
});

test("besedilo: presledki in velike črke niso pomembni", () => {
  assert.ok(preveriOdgovor({ tip: "besedilo", sprejemljivi: ["x = 4"] }, "X=4"));
  assert.ok(!preveriOdgovor({ tip: "besedilo", sprejemljivi: ["x = 4"] }, "x=5"));
});

test("vse naloge v naloge.json so veljavne", () => {
  const ids = new Set();
  for (const n of naloge) {
    assert.ok(!ids.has(n.id), `podvojen id ${n.id}`);
    ids.add(n.id);
    for (const polje of ["poglavje", "besedilo", "odgovor", "postopek"]) {
      assert.ok(n[polje], `${n.id}: manjka ${polje}`);
    }
    assert.doesNotThrow(() => preveriOdgovor(n.odgovor, ""), `${n.id}: neznan tip odgovora`);
  }
});

test("več števil hkrati ni pravilen odgovor (ugibanje)", () => {
  const odg = { tip: "stevilo", vrednost: 4 };
  assert.equal(preveriOdgovor(odg, "4 ali 8"), false);
  assert.equal(preveriOdgovor(odg, "8 ali 4"), false);
  assert.equal(preveriOdgovor(odg, "4 8"), false);
  assert.equal(preveriOdgovor(odg, "4 vrstice"), true);
  assert.equal(preveriOdgovor(odg, "x = 4"), true);
});
test("vnosi, ki jih stran sama prikaže: tisočice, enote, π, koreni, ±", () => {
  const st = (vrednost, extra = {}) => ({ tip: "stevilo", vrednost, ...extra });
  assert.ok(preveriOdgovor(st(45360), "45 360"));
  assert.ok(preveriOdgovor(st(10776.18, { toleranca: 0.005 }), "10 776,18"));
  assert.ok(!preveriOdgovor(st(12), "1 2"));
  assert.ok(preveriOdgovor(st(120, { enota: "cm³" }), "120 cm³"));
  assert.ok(preveriOdgovor(st(120, { enota: "cm³" }), "120000 mm³"));
  assert.ok(preveriOdgovor(st(144760, { toleranca: 1, enota: "J" }), "144,76 kJ"));
  assert.ok(preveriOdgovor(st(144760, { toleranca: 1, enota: "J" }), "144,76", { rezultat: "144,76 kJ" }));
  assert.ok(!preveriOdgovor(st(144760, { toleranca: 1, enota: "J" }), "144,76 m"));
  assert.ok(preveriOdgovor(st(100 * Math.PI, { toleranca: 0.01 }), "100π"));
  assert.ok(preveriOdgovor(st(-8 * Math.sqrt(6), { toleranca: 0.01 }), "−8√6"));
  assert.ok(preveriOdgovor(st(-8), "−8√6", { rezultat: "\\(-8\\sqrt{6}\\)" }));
  assert.ok(preveriOdgovor(st(1.28, { toleranca: 0.0128, enota: "s" }), "1,3", { rezultat: "1,3 s" }));
  assert.ok(preveriOdgovor(st(18), "112°18'", { rezultat: "\\(112°\\,18'\\)" }));
  assert.ok(preveriOdgovor(st(0.0000079, { toleranca: 1e-8 }), "7,9·10⁻⁶"));
  const pm = { tip: "mnozica", elementi: ["4", "-4"] };
  for (const v of ["±4", "4 -4", "x1 = -4, x2 = 4", "{−4; 4}"]) assert.ok(preveriOdgovor(pm, v), v);
  assert.ok(!preveriOdgovor(pm, "4"));
  assert.ok(preveriOdgovor({ tip: "mnozica", elementi: ["4", "5"] }, "4 5"));
});

test("besedilo: sprejet je tudi celoten prikazani izraz", () => {
  const odg = { tip: "besedilo", sprejemljivi: ["l'"] };
  assert.ok(preveriOdgovor(odg, "l’école", { rezultat: "l'école" }));
  assert.ok(!preveriOdgovor(odg, "la école", { rezultat: "l'école" }));
  assert.ok(preveriOdgovor({ tip: "besedilo", sprejemljivi: ["TAATCG"] }, "3'-TAATCG-5'", { rezultat: "3'-TAATCG-5'" }));
});

