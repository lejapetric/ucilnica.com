import { test } from "node:test";
import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";

// Številke na naslovnici in straneh predmetov (poglavja, naloge za vajo) se ujemajo s podatki.
// Če test pade: node tools/stevila-strani.mjs
test("številke na straneh se ujemajo s podatki", () => {
  assert.doesNotThrow(() =>
    execFileSync("node", [new URL("../tools/stevila-strani.mjs", import.meta.url).pathname, "--preveri"], { stdio: "pipe" })
  );
});
