// Številke vsebine za naslovnico: /api/stevilke
import { test } from "node:test";
import assert from "node:assert/strict";
import ctrl from "../api/controllers/stevilke.js";
import { snovi, naloge, matura } from "../api/data/index.js";

test("/api/stevilke prešteje predmete, razlage, naloge in pole", () => {
  let status, body;
  const res = { status(s) { status = s; return this; }, json(b) { body = b; return this; } };
  ctrl.steviloVsebine({}, res);
  assert.equal(status, 200);
  assert.equal(body.razlage, snovi.length);
  assert.equal(body.naloge, naloge.length);
  assert.equal(body.pole, matura.length);
  assert.equal(body.predmeti, new Set(snovi.map((s) => s.predmet)).size);
  assert.ok(body.predmeti > 0 && body.razlage > 0);
});
