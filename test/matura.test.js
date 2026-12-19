import { test } from "node:test";
import assert from "node:assert/strict";
import { existsSync } from "node:fs";
import ctrl from "../api/controllers/matura.js";

// Ti testi preverjajo pravila zaklepa, zato ga vklopimo (privzeto je začasno izklopljen).
process.env.NAROCNINA = "1";
process.env.ZAKLEP = "1";

function poklici(handler, { params = {}, query = {}, uporabnik = null } = {}) {
  let status, body;
  const res = {
    status(s) { status = s; return this; },
    json(b) { body = b; return this; },
  };
  handler({ params, query, uporabnik }, res);
  return { status, body };
}

test("starejša rešena pola je zaklenjena za goste, odklenjena za plačnike", () => {
  const id = "matematika-osnovna-2024-spomladanski-1";
  const gost = poklici(ctrl.maturaReadOne, { params: { maturaId: id } });
  assert.equal(gost.body.odklenjena, false);
  assert.equal(gost.body.naloge[0].razlaga, undefined);
  assert.equal(gost.body.naloge[0].rezultat, undefined);
  assert.ok(gost.body.naloge[0].besedilo);

  const placnik = poklici(ctrl.maturaReadOne, {
    params: { maturaId: id },
    uporabnik: { paket: "osnovni" },
  });
  assert.equal(placnik.body.odklenjena, true);
  assert.ok(placnik.body.naloge[0].razlaga);
});

test("zadnja rešena pola je odklenjena za vse, seznam ne vsebuje rešitev", () => {
  const zadnja = poklici(ctrl.maturaReadOne, { params: { maturaId: "matematika-osnovna-2026-spomladanski-1" } });
  assert.equal(zadnja.body.odklenjena, true);
  assert.ok(zadnja.body.naloge[0].razlaga);

  const seznam = poklici(ctrl.maturaList, { query: { predmet: "matematika" } });
  assert.ok(seznam.body.length > 0);
  assert.ok(seznam.body.every((p) => p.naloge === undefined));
});

test("pole leta: spomladanski rok pred jesenskim, z nalogami samo na zahtevo", () => {
  const { body } = poklici(ctrl.maturaList, { query: { predmet: "matematika", leto: "2025", raven: "osnovna", vrsta: "vadbena", naloge: "1" } });
  assert.deepEqual(body.map((p) => p.rok), ["spomladanski", "spomladanski", "jesenski", "jesenski"]);
  assert.deepEqual(body.map((p) => p.stevilka), [1, 2, 1, 2]);
  assert.ok(body.every((p) => p.leto === 2025 && Array.isArray(p.naloge)));
  assert.equal(body[0].naloge[0].razlaga, undefined); // gost, starejša pola

  const zadnje = poklici(ctrl.maturaList, { query: { predmet: "matematika", leto: "2026", raven: "osnovna", vrsta: "vadbena", naloge: "1" } }).body;
  assert.ok(zadnje.length > 0 && zadnje.every((p) => p.naloge[0].razlaga)); // gost, zadnji rešeni rok
});

test("vrsta: prave pole RIC (uradna) in vadbene pole (vaja za maturo) sta ločeni", () => {
  const uradne = poklici(ctrl.maturaList, { query: { predmet: "matematika", vrsta: "uradna" } }).body;
  const vadbene = poklici(ctrl.maturaList, { query: { predmet: "matematika", vrsta: "vadbena" } }).body;
  assert.ok(vadbene.length > 0);
  // Veja production nima pravih pol (api/data/uradne/), dokler dovoljenje RIC ni podpisano:
  // takrat API ne sme vrniti nobene prave pole ali naloge.
  if (!existsSync(new URL("../api/data/uradne/", import.meta.url))) {
    assert.equal(uradne.length, 0);
    assert.equal(poklici(ctrl.maturaNaloge, { query: { predmet: "matematika", vrsta: "uradna" } }).body.length, 0);
    assert.ok(vadbene.every((p) => p.vrsta === "vadbena" && !p.id.startsWith("ric-")));
    return;
  }
  assert.ok(uradne.length > 0);
  assert.ok(uradne.every((p) => p.vrsta === "uradna" && p.id.startsWith("ric-")));
  assert.ok(vadbene.every((p) => p.vrsta === "vadbena" && !p.id.startsWith("ric-")));
  // zadnja rešena prava pola je javna tudi, ko obstaja vadbena pola istega roka
  const zadnja = poklici(ctrl.maturaReadOne, { params: { maturaId: uradne[0].id } }).body;
  assert.equal(zadnja.odklenjena, true);
  const naloge = poklici(ctrl.maturaNaloge, { query: { predmet: "matematika", vrsta: "uradna" } }).body;
  assert.ok(naloge.length > 0 && naloge.every((n) => n.pola.vrsta === "uradna"));
});

test("leto 2021: predmaturitetni preizkus pred spomladanskim in jesenskim rokom", () => {
  const { body } = poklici(ctrl.maturaList, { query: { predmet: "matematika", leto: "2021", raven: "osnovna", vrsta: "vadbena" } });
  assert.deepEqual(body.map((p) => p.rok), ["predmaturitetni", "predmaturitetni", "spomladanski", "spomladanski", "jesenski", "jesenski"]);
});

test("naloge po snovi: samo izbrano poglavje, rešitve po pravilih pole", () => {
  const gost = poklici(ctrl.maturaNaloge, { query: { predmet: "matematika", poglavje: "diferencialni_racun" } });
  assert.ok(gost.body.length > 1);
  assert.ok(gost.body.every((n) => [n.poglavje].flat().includes("diferencialni_racun")));
  assert.ok(gost.body.every((n) => n.pola.id && n.pola.leto));
  for (const n of gost.body) assert.equal(n.razlaga !== undefined, n.odklenjena);
  // novejša leta najprej
  const leta = gost.body.map((n) => n.pola.leto);
  assert.deepEqual(leta, [...leta].sort((a, b) => b - a));

  const placnik = poklici(ctrl.maturaNaloge, {
    query: { predmet: "matematika", poglavje: "diferencialni_racun,integralski_racun" },
    uporabnik: { paket: "osnovni" },
  });
  assert.ok(placnik.body.length > gost.body.length);
  assert.ok(placnik.body.every((n) => n.odklenjena && n.razlaga));
});

test("vse izpitne pole zadnjega rešenega roka so javne", async () => {
  const { javneResenePole } = await import("../api/utils/dostop.js");
  const pola = (id, stevilka) => ({ id, predmet: "matematika", raven: "osnovna", leto: 2027, rok: "spomladanski", stevilka, naloge: [{ razlaga: "x" }] });
  const javne = javneResenePole([pola("a", 1), pola("b", 2), { ...pola("c", 1), leto: 2025 }]);
  assert.deepEqual([...javne].sort(), ["a", "b"]);
});

test("fizika: 36 pol, zadnji rok je javen, starejši zaklenjen (fizika ni v osnovnem paketu)", () => {
  const seznam = poklici(ctrl.maturaList, { query: { predmet: "fizika", vrsta: "vadbena" } });
  assert.equal(seznam.body.length, 36);
  assert.ok(seznam.body.every((p) => p.raven === "enotna"));

  const javna = poklici(ctrl.maturaReadOne, { params: { maturaId: "fizika-2025-jesenski-2-2" } });
  assert.equal(javna.body.odklenjena, true);
  assert.equal(javna.body.naloge.length, 6);

  const id = "fizika-2020-spomladanski-1";
  const gost = poklici(ctrl.maturaReadOne, { params: { maturaId: id } });
  assert.equal(gost.body.odklenjena, false);
  assert.equal(gost.body.naloge.length, 35);
  const osnovni = poklici(ctrl.maturaReadOne, { params: { maturaId: id }, uporabnik: { paket: "osnovni" } });
  assert.equal(osnovni.body.odklenjena, false);
  const premium = poklici(ctrl.maturaReadOne, { params: { maturaId: id }, uporabnik: { paket: "premium" } });
  assert.equal(premium.body.odklenjena, true);
  assert.ok(premium.body.naloge[0].razlaga);
});

test("kemija: 36 pol, zadnji rok je javen, starejši zaklenjen (kemija ni v osnovnem paketu)", () => {
  const seznam = poklici(ctrl.maturaList, { query: { predmet: "kemija", vrsta: "vadbena" } });
  assert.equal(seznam.body.length, 36);
  assert.ok(seznam.body.every((p) => p.raven === "enotna"));

  const javna = poklici(ctrl.maturaReadOne, { params: { maturaId: "kemija-2025-jesenski-2-2" } });
  assert.equal(javna.body.odklenjena, true);
  assert.equal(javna.body.naloge.length, 15);

  const id = "kemija-2020-spomladanski-1";
  const gost = poklici(ctrl.maturaReadOne, { params: { maturaId: id } });
  assert.equal(gost.body.odklenjena, false);
  assert.equal(gost.body.naloge.length, 35);
  const osnovni = poklici(ctrl.maturaReadOne, { params: { maturaId: id }, uporabnik: { paket: "osnovni" } });
  assert.equal(osnovni.body.odklenjena, false);
  const premium = poklici(ctrl.maturaReadOne, { params: { maturaId: id }, uporabnik: { paket: "premium" } });
  assert.equal(premium.body.odklenjena, true);
  assert.ok(premium.body.naloge[0].razlaga);
});

test("biologija: 32 pol, zadnji rok je javen, starejši zaklenjen (biologija ni v osnovnem paketu)", () => {
  const seznam = poklici(ctrl.maturaList, { query: { predmet: "biologija", vrsta: "vadbena" } });
  assert.equal(seznam.body.length, 32);
  assert.ok(seznam.body.every((p) => p.raven === "enotna"));

  const javna = poklici(ctrl.maturaReadOne, { params: { maturaId: "biologija-2025-jesenski-2-2" } });
  assert.equal(javna.body.odklenjena, true);
  assert.equal(javna.body.naloge.length, 7);

  const id = "biologija-2021-spomladanski-1";
  const gost = poklici(ctrl.maturaReadOne, { params: { maturaId: id } });
  assert.equal(gost.body.odklenjena, false);
  assert.equal(gost.body.naloge.length, 40);
  const osnovni = poklici(ctrl.maturaReadOne, { params: { maturaId: id }, uporabnik: { paket: "osnovni" } });
  assert.equal(osnovni.body.odklenjena, false);
  const premium = poklici(ctrl.maturaReadOne, { params: { maturaId: id }, uporabnik: { paket: "premium" } });
  assert.equal(premium.body.odklenjena, true);
  assert.ok(premium.body.naloge[0].razlaga);
});

test("biologija, prave pole RIC: 40 izbirnih nalog in 7 strukturiranih po 10 točk, povezave na RIC", () => {
  const uradne = poklici(ctrl.maturaList, { query: { predmet: "biologija", vrsta: "uradna" } }).body;
  assert.ok(uradne.length >= 2 && uradne.every((p) => p.id.startsWith("ric-biologija-") && p.raven === "enotna"));
  const pola1 = poklici(ctrl.maturaReadOne, { params: { maturaId: "ric-biologija-2025-spomladanski-1" }, uporabnik: { paket: "premium" } }).body;
  assert.equal(pola1.naloge.length, 40);
  assert.ok(pola1.pdf.startsWith("https://www.ric.si/") && pola1.vir.includes("z dovoljenjem RIC"));
  const pola2 = poklici(ctrl.maturaReadOne, { params: { maturaId: "ric-biologija-2025-spomladanski-2" }, uporabnik: { paket: "premium" } }).body;
  assert.deepEqual(pola2.naloge.map((n) => n.tocke), [10, 10, 10, 10, 10, 10, 10]);
  assert.ok(pola2.naloge.every((n) => n.razlaga && n.rezultat));
});

test("sociologija, prave pole RIC: 4 strukturirane naloge po 20 točk in 5 esejev po 20 točk", () => {
  const uradne = poklici(ctrl.maturaList, { query: { predmet: "sociologija", vrsta: "uradna" } }).body;
  assert.ok(uradne.length >= 128);
  assert.ok(uradne.every((p) => p.id.startsWith("ric-sociologija-") && p.raven === "enotna"));
  for (const p of uradne) {
    const pola = poklici(ctrl.maturaReadOne, { params: { maturaId: p.id }, uporabnik: { paket: "premium" } }).body;
    // do 2011: pola 1 so eseji, pola 2 štirje sklopi po 17,5 točke; od 2012 obratno in sklopi po 20 točk
    const eseji = p.leto <= 2011 ? p.stevilka === 1 : p.stevilka === 2;
    assert.equal(pola.naloge.length, eseji ? 5 : 4, p.id);
    assert.ok(pola.naloge.every((n) => n.tocke === (eseji ? 20 : p.leto <= 2011 ? 17.5 : 20)), p.id);
    assert.ok(pola.naloge.every((n) => n.razlaga && n.rezultat && n.poglavje.length > 0), p.id);
  }
  const pola1 = poklici(ctrl.maturaReadOne, { params: { maturaId: "ric-sociologija-2025-spomladanski-1" }, uporabnik: { paket: "premium" } }).body;
  assert.deepEqual(pola1.naloge.map((n) => n.tocke), [20, 20, 20, 20]);
  assert.ok(pola1.pdf.startsWith("https://www.ric.si/") && pola1.vir.includes("z dovoljenjem RIC"));
  assert.ok(pola1.naloge.every((n) => n.razlaga && n.rezultat && n.poglavje.length > 0));
  const pola2 = poklici(ctrl.maturaReadOne, { params: { maturaId: "ric-sociologija-2025-spomladanski-2" }, uporabnik: { paket: "premium" } }).body;
  assert.deepEqual(pola2.naloge.map((n) => n.tocke), [20, 20, 20, 20, 20]);
  assert.ok(pola2.naloge.every((n) => n.tip === "esej" && n.razlaga && n.rezultat && n.poglavje.length > 0));
});

test("geografija, prave pole RIC: od 2012 dve poli po 50 točk, prej 60 + 40 točk", () => {
  const uradne = poklici(ctrl.maturaList, { query: { predmet: "geografija", vrsta: "uradna" } }).body;
  assert.ok(uradne.length >= 2 && uradne.length % 2 === 0);
  assert.ok(uradne.every((p) => p.id.startsWith("ric-geografija-") && p.raven === "enotna"));
  for (const p of uradne) {
    const pola = poklici(ctrl.maturaReadOne, { params: { maturaId: p.id }, uporabnik: { paket: "premium" } }).body;
    if (p.leto >= 2012) assert.equal(pola.naloge.reduce((s, n) => s + n.tocke, 0), 50, p.id);
    assert.ok(pola.pdf.startsWith("https://www.ric.si/") && pola.vir.includes("z dovoljenjem RIC"), p.id);
    assert.ok(pola.naloge.every((n) => n.razlaga && n.rezultat && n.poglavje.length > 0), p.id);
  }
});

test("zgodovina, prave pole RIC: dve poli po 60 točk z nalogami na podlagi virov", () => {
  const uradne = poklici(ctrl.maturaList, { query: { predmet: "zgodovina", vrsta: "uradna" } }).body;
  // jesen 2012 (1. dan) ima le polo 1: RIC je za polo 2 objavil napačna (italijanska) navodila
  assert.ok(uradne.length >= 2 && uradne.filter((p) => p.stevilka === 2).length >= uradne.length / 2 - 1);
  assert.ok(uradne.every((p) => p.id.startsWith("ric-zgodovina-") && p.raven === "enotna"));
  for (const p of uradne) {
    const pola = poklici(ctrl.maturaReadOne, { params: { maturaId: p.id }, uporabnik: { paket: "premium" } }).body;
    assert.equal(pola.naloge.reduce((s, n) => s + n.tocke, 0), 60, p.id);
    assert.ok(pola.pdf.startsWith("https://www.ric.si/") && pola.vir.includes("z dovoljenjem RIC"), p.id);
    assert.ok(pola.naloge.every((n) => n.razlaga && n.rezultat && n.poglavje.length > 0), p.id);
  }
});

test("filozofija, prave pole RIC: komentar besedila in esej po 22 točk, izbira ene naloge", () => {
  const uradne = poklici(ctrl.maturaList, { query: { predmet: "filozofija", vrsta: "uradna" } }).body;
  assert.ok(uradne.length >= 2 && uradne.length % 2 === 0);
  assert.ok(uradne.every((p) => p.id.startsWith("ric-filozofija-") && p.raven === "enotna"));
  for (const p of uradne) {
    const pola = poklici(ctrl.maturaReadOne, { params: { maturaId: p.id }, uporabnik: { paket: "premium" } }).body;
    assert.ok(pola.naloge.every((n) => n.tocke === 22 && n.razlaga && n.rezultat && n.poglavje.length > 0), p.id);
    assert.ok([15].includes(pola.naloge.length) || (pola.naloge.length >= 3 && pola.naloge.length <= 8), p.id);
    assert.ok(pola.pdf.startsWith("https://www.ric.si/") && pola.vir.includes("z dovoljenjem RIC"), p.id);
  }
});

test("umetnostna zgodovina, prave pole RIC: do 2011 ena pola z 9 nalogami, od 2012 dve poli z 8 nalogami", () => {
  const uradne = poklici(ctrl.maturaList, { query: { predmet: "umetnostna_zgodovina", vrsta: "uradna" } }).body;
  assert.ok(uradne.length >= 2);
  assert.ok(uradne.every((p) => p.id.startsWith("ric-umetnostna_zgodovina-") && p.raven === "enotna"));
  for (const p of uradne) {
    const pola = poklici(ctrl.maturaReadOne, { params: { maturaId: p.id }, uporabnik: { paket: "premium" } }).body;
    assert.equal(pola.naloge.length, p.leto >= 2012 ? 8 : 9, p.id);
    assert.ok(pola.naloge.every((n) => n.rezultat && n.razlaga && n.poglavje.length > 0), p.id);
    assert.ok(pola.pdf.startsWith("https://www.ric.si/") && pola.vir.includes("z dovoljenjem RIC"), p.id);
  }
});

test("španščina, prave pole RIC: pola 1 in 2 na obeh ravneh z rešitvami RIC", () => {
  const uradne = poklici(ctrl.maturaList, { query: { predmet: "spanscina", vrsta: "uradna" } }).body;
  assert.ok(uradne.length >= 4);
  assert.ok(uradne.every((p) => p.id.startsWith("ric-spanscina-") && ["osnovna", "visja"].includes(p.raven)));
  for (const p of uradne) {
    const pola = poklici(ctrl.maturaReadOne, { params: { maturaId: p.id }, uporabnik: { paket: "premium" } }).body;
    assert.ok(pola.naloge.length > 0 && pola.naloge.every((n) => n.rezultat && n.poglavje.length > 0), p.id);
    assert.ok([1, 2].includes(pola.stevilka) && pola.vir.includes("z dovoljenjem RIC"), p.id);
  }
});

test("glasba, prave pole RIC: izpitna pola B z rešitvami RIC", () => {
  const uradne = poklici(ctrl.maturaList, { query: { predmet: "glasba", vrsta: "uradna" } }).body;
  assert.ok(uradne.length >= 2);
  assert.ok(uradne.every((p) => p.id.startsWith("ric-glasba-") && p.raven === "enotna"));
  for (const p of uradne) {
    const pola = poklici(ctrl.maturaReadOne, { params: { maturaId: p.id }, uporabnik: { paket: "premium" } }).body;
    assert.ok(pola.naloge.length >= 10 && pola.naloge.every((n) => n.rezultat && n.poglavje.length > 0), p.id);
    assert.ok(pola.pdf.startsWith("https://www.ric.si/") && pola.vir.includes("z dovoljenjem RIC"), p.id);
  }
});

test("psihologija, prave pole RIC: 4 strukturirane naloge po 12 točk ter 14 izbirnih in 4 eseji po 15 točk", () => {
  const uradne = poklici(ctrl.maturaList, { query: { predmet: "psihologija", vrsta: "uradna" } }).body;
  assert.equal(uradne.length, 58);
  assert.ok(uradne.every((p) => p.id.startsWith("ric-psihologija-") && p.raven === "enotna"));
  const pola1 = poklici(ctrl.maturaReadOne, { params: { maturaId: "ric-psihologija-2025-spomladanski-1" }, uporabnik: { paket: "premium" } }).body;
  assert.deepEqual(pola1.naloge.map((n) => n.tocke), [12, 12, 12, 12]);
  assert.ok(pola1.pdf.startsWith("https://www.ric.si/") && pola1.vir.includes("z dovoljenjem RIC"));
  const pola2 = poklici(ctrl.maturaReadOne, { params: { maturaId: "ric-psihologija-2025-spomladanski-2" }, uporabnik: { paket: "premium" } }).body;
  assert.deepEqual(pola2.naloge.map((n) => n.tocke), [...Array(14).fill(1), 15, 15, 15, 15]);
  assert.ok(pola2.naloge.every((n) => n.razlaga && n.rezultat && n.poglavje.length > 0));
});

test("kemija, prave pole RIC: 35 izbirnih nalog in 15 strukturiranih za 45 točk, povezave na RIC", () => {
  const uradne = poklici(ctrl.maturaList, { query: { predmet: "kemija", vrsta: "uradna" } }).body;
  assert.ok(uradne.length >= 2 && uradne.every((p) => p.id.startsWith("ric-kemija-") && p.raven === "enotna"));
  const pola1 = poklici(ctrl.maturaReadOne, { params: { maturaId: "ric-kemija-2025-jesenski-1" }, uporabnik: { paket: "premium" } }).body;
  assert.equal(pola1.naloge.length, 35);
  assert.ok(pola1.pdf.startsWith("https://www.ric.si/") && pola1.vir.includes("z dovoljenjem RIC"));
  const pola2 = poklici(ctrl.maturaReadOne, { params: { maturaId: "ric-kemija-2025-jesenski-2" }, uporabnik: { paket: "premium" } }).body;
  assert.equal(pola2.naloge.length, 15);
  assert.equal(pola2.naloge.reduce((s, n) => s + n.tocke, 0), 45);
  assert.ok(pola2.naloge.every((n) => n.razlaga && n.rezultat));
});

test("fizika, prave pole RIC: 35 izbirnih nalog in 6 strukturiranih po 15 točk, povezave na RIC", () => {
  const uradne = poklici(ctrl.maturaList, { query: { predmet: "fizika", vrsta: "uradna" } }).body;
  assert.ok(uradne.length >= 2 && uradne.every((p) => p.id.startsWith("ric-fizika-") && p.raven === "enotna"));
  const pola1 = poklici(ctrl.maturaReadOne, { params: { maturaId: "ric-fizika-2025-jesenski-1" }, uporabnik: { paket: "premium" } }).body;
  assert.equal(pola1.naloge.length, 35);
  assert.ok(pola1.pdf.startsWith("https://www.ric.si/") && pola1.vir.includes("z dovoljenjem RIC"));
  const pola2 = poklici(ctrl.maturaReadOne, { params: { maturaId: "ric-fizika-2025-jesenski-2" }, uporabnik: { paket: "premium" } }).body;
  assert.deepEqual(pola2.naloge.map((n) => n.tocke), [15, 15, 15, 15, 15, 15]);
  assert.ok(pola2.naloge.every((n) => n.razlaga && n.rezultat));
});

test("informatika, prave pole RIC: 15 nalog (36 točk) in 6 nalog (44 točk), povezave na RIC", () => {
  const uradne = poklici(ctrl.maturaList, { query: { predmet: "informatika", vrsta: "uradna" } }).body;
  assert.ok(uradne.length >= 2 && uradne.every((p) => p.id.startsWith("ric-informatika-") && p.raven === "enotna"));
  const pola1 = poklici(ctrl.maturaReadOne, { params: { maturaId: "ric-informatika-2026-spomladanski-1" }, uporabnik: { paket: "premium" } }).body;
  assert.equal(pola1.naloge.length, 15);
  assert.equal(pola1.naloge.reduce((s, n) => s + n.tocke, 0), 36);
  assert.ok(pola1.pdf.startsWith("https://www.ric.si/") && pola1.vir.includes("z dovoljenjem RIC"));
  const pola2 = poklici(ctrl.maturaReadOne, { params: { maturaId: "ric-informatika-2026-spomladanski-2" }, uporabnik: { paket: "premium" } }).body;
  assert.equal(pola2.naloge.reduce((s, n) => s + n.tocke, 0), 44);
  assert.ok(pola2.naloge.every((n) => n.razlaga && n.rezultat));
});

test("z izklopljenim zaklepom (ZAKLEP ni 1) gost vidi rešitve vseh rešenih pol", () => {
  process.env.ZAKLEP = "0";
  try {
    const gost = poklici(ctrl.maturaReadOne, { params: { maturaId: "matematika-osnovna-2024-spomladanski-1" } });
    assert.equal(gost.body.odklenjena, true);
    assert.ok(gost.body.naloge[0].razlaga);
    const naloge = poklici(ctrl.maturaNaloge, { query: { predmet: "matematika" } });
    assert.ok(naloge.body.filter((n) => n.resena).every((n) => n.odklenjena && n.razlaga));
  } finally {
    process.env.ZAKLEP = "1";
  }
});

test("informatika: 12 pol, zadnji rok je javen, starejši zaklenjen (informatika ni v osnovnem paketu)", () => {
  const seznam = poklici(ctrl.maturaList, { query: { predmet: "informatika", vrsta: "vadbena" } });
  assert.equal(seznam.body.length, 12);
  assert.ok(seznam.body.every((p) => p.raven === "enotna"));

  const javna = poklici(ctrl.maturaReadOne, { params: { maturaId: "informatika-2026-spomladanski-2" } });
  assert.equal(javna.body.odklenjena, true);
  assert.equal(javna.body.naloge.length, 6);
  assert.equal(javna.body.naloge.reduce((s, n) => s + n.tocke, 0), 44);

  const id = "informatika-2024-spomladanski-1";
  const gost = poklici(ctrl.maturaReadOne, { params: { maturaId: id } });
  assert.equal(gost.body.odklenjena, false);
  assert.equal(gost.body.naloge.length, 15);
  assert.equal(gost.body.naloge[0].razlaga, undefined);
  const premium = poklici(ctrl.maturaReadOne, { params: { maturaId: id }, uporabnik: { paket: "premium" } });
  assert.equal(premium.body.odklenjena, true);
  assert.ok(premium.body.naloge[0].razlaga);
  assert.ok(premium.body.naloge.every((n) => n.snov && n.tema?.length));
});

test("slovenščina: 34 pol (esej + razčlemba), pola 2 s prilogo, zadnji rok javen, starejši zaklenjen", () => {
  const seznam = poklici(ctrl.maturaList, { query: { predmet: "slovenscina", vrsta: "vadbena" } });
  assert.equal(seznam.body.length, 34);
  assert.ok(seznam.body.every((p) => p.raven === "enotna"));

  const esej = poklici(ctrl.maturaReadOne, { params: { maturaId: "slovenscina-2026-spomladanski-1" } });
  assert.equal(esej.body.odklenjena, true);
  assert.ok(esej.body.naloge.every((n) => n.tocke === 50 && n.tip === "esej"));
  assert.ok(esej.body.naloge.some((n) => n.id === "2"));

  for (const leto of [2018, 2022, 2026]) {
    const pola = poklici(ctrl.maturaReadOne, { params: { maturaId: `slovenscina-${leto}-spomladanski-2` }, uporabnik: { paket: "premium" } });
    assert.ok(pola.body.priloga.length > 500);
    assert.equal(pola.body.naloge.reduce((s, n) => s + n.tocke, 0), leto === 2018 ? 120 : 90);
    assert.ok(pola.body.naloge.every((n) => n.razlaga && n.snov && n.tema?.length));
  }

  const id = "slovenscina-2024-spomladanski-2";
  const gost = poklici(ctrl.maturaReadOne, { params: { maturaId: id } });
  assert.equal(gost.body.odklenjena, false);
  assert.equal(gost.body.naloge[0].razlaga, undefined);
  const osnovni = poklici(ctrl.maturaReadOne, { params: { maturaId: id }, uporabnik: { paket: "osnovni" } });
  assert.equal(osnovni.body.odklenjena, true);

  const naloge = poklici(ctrl.maturaNaloge, { query: { predmet: "slovenscina", poglavje: "esej", vrsta: "vadbena" }, uporabnik: { paket: "premium" } });
  assert.equal(naloge.body.length, 36);
  assert.ok(naloge.body.every((n) => n.snov.startsWith("/views/slovenscina/snov/esej/esej_razlaga.html#dela-")));
});

test("slovenščina, prave pole RIC: esej + razčlemba, izhodiščnega besedila ne objavimo, povezave na RIC", () => {
  const uradne = poklici(ctrl.maturaList, { query: { predmet: "slovenscina", vrsta: "uradna" } }).body;
  assert.ok(uradne.length >= 2 && uradne.every((p) => p.id.startsWith("ric-slovenscina-") && p.raven === "enotna"));
  const pola2 = poklici(ctrl.maturaReadOne, { params: { maturaId: "ric-slovenscina-2026-spomladanski-2" }, uporabnik: { paket: "premium" } }).body;
  assert.ok(pola2.pdf.startsWith("https://www.ric.si/") && pola2.vir.includes("z dovoljenjem RIC"));
  assert.ok(pola2.priloga.includes("ne objavljamo") && !pola2.priloga.includes("Besedomat je preizkus"));
  assert.equal(pola2.naloge.filter((n) => !n.neobvezna).reduce((s, n) => s + n.tocke, 0), 90);
  assert.ok(pola2.naloge.every((n) => n.razlaga && n.snov && n.tema?.length));
});

test("število nalog po snovi se ujema s stranjo poglavja (naloga v več snoveh šteje pri vsaki)", () => {
  const { status, body } = poklici(ctrl.maturaStevilo, { query: { predmet: "fizika" } });
  assert.equal(status, 200);
  for (const slug of ["nihanje", "indukcija"]) {
    const naloge = poklici(ctrl.maturaNaloge, { query: { predmet: "fizika", poglavje: slug } }).body;
    assert.equal(body[slug], naloge.length);
  }
  assert.deepEqual(poklici(ctrl.maturaStevilo, { query: { predmet: "poklicna_frizerstvo" } }).body, {});
});

test("angleščina: 3 pole na izpitni dan za obe ravni, pola 1 z delom A in B, pola 2 s posnetki, zadnji rok javen", () => {
  const seznam = poklici(ctrl.maturaList, { query: { predmet: "anglescina" } });
  assert.ok(seznam.body.length >= 36);
  assert.equal(seznam.body.length % 6, 0);
  assert.deepEqual([...new Set(seznam.body.map((p) => p.raven))].sort(), ["osnovna", "visja"]);

  for (const raven of ["osnovna", "visja"]) {
    const p1 = poklici(ctrl.maturaReadOne, { params: { maturaId: `anglescina-${raven}-2026-spomladanski-1` } }).body;
    assert.equal(p1.odklenjena, true);
    assert.deepEqual(p1.naloge.map((n) => n.id), ["A1", "A2", "B1", "B2"]);
    assert.equal(p1.naloge.reduce((s, n) => s + n.tocke, 0), 50);
    assert.ok(p1.naloge.every((n) => n.oznaka));
    assert.ok(p1.naloge.filter((n) => n.preverjanje === "tocno").length >= 3);

    const p2 = poklici(ctrl.maturaReadOne, { params: { maturaId: `anglescina-${raven}-2026-spomladanski-2` } }).body;
    assert.ok(p2.naloge.every((n) => n.besedilo.includes("ang-poslusaj") && n.besedilo.includes("ang-transkript")));
  }

  const id = "anglescina-visja-2024-jesenski-1";
  const gost = poklici(ctrl.maturaReadOne, { params: { maturaId: id } });
  assert.equal(gost.body.odklenjena, false);
  assert.equal(gost.body.naloge[0].rezultat, undefined);
  const osnovni = poklici(ctrl.maturaReadOne, { params: { maturaId: id }, uporabnik: { paket: "osnovni" } });
  assert.equal(osnovni.body.odklenjena, true);
});

test("nemščina: 3 pole na izpitni dan za obe ravni od 2012, pola 2 s posnetkom RIC, zadnji rok javen", () => {
  const seznam = poklici(ctrl.maturaList, { query: { predmet: "nemscina" } });
  assert.equal(seznam.body.length, 29 * 6);
  assert.deepEqual([...new Set(seznam.body.map((p) => p.raven))].sort(), ["osnovna", "visja"]);

  for (const raven of ["osnovna", "visja"]) {
    const p1 = poklici(ctrl.maturaReadOne, { params: { maturaId: `ric-nemscina-${raven}-2026-spomladanski-1` } }).body;
    assert.equal(p1.odklenjena, true);
    assert.equal(p1.naloge.reduce((s, n) => s + n.tocke, 0), 43);
    assert.ok(p1.naloge.every((n) => n.oznaka));

    const najstarejsa = poklici(ctrl.maturaReadOne, { params: { maturaId: `ric-nemscina-${raven}-2012-spomladanski-1` } }).body;
    assert.equal(najstarejsa.naloge.reduce((s, n) => s + n.tocke, 0), 43);
  }

  const id = "ric-nemscina-visja-2016-jesenski-2";
  const gost = poklici(ctrl.maturaReadOne, { params: { maturaId: id } });
  assert.equal(gost.body.odklenjena, false);
  assert.equal(gost.body.naloge[0].rezultat, undefined);
});

test("italijanščina: 3 pole na izpitni dan od 2012, jeseni 2020 le osnovna raven, pola 3 do 2014 za 30 točk, pola 2 s posnetkom RIC, zadnji rok javen", () => {
  const seznam = poklici(ctrl.maturaList, { query: { predmet: "italijanscina" } });
  assert.equal(seznam.body.length, 29 * 6 - 3);
  assert.deepEqual([...new Set(seznam.body.map((p) => p.raven))].sort(), ["osnovna", "visja"]);
  assert.equal(seznam.body.filter((p) => p.leto === 2020 && p.rok === "jesenski" && p.raven === "visja").length, 0);

  const tocke = (id) => poklici(ctrl.maturaReadOne, { params: { maturaId: id } }).body.naloge.reduce((s, n) => s + n.tocke, 0);
  for (const [raven, zadnja, najstarejsa] of [["osnovna", 54, 54], ["visja", 55, 53]]) {
    const p1 = poklici(ctrl.maturaReadOne, { params: { maturaId: `ric-italijanscina-${raven}-2026-spomladanski-1` } }).body;
    assert.equal(p1.odklenjena, true);
    assert.equal(p1.naloge.reduce((s, n) => s + n.tocke, 0), zadnja);
    assert.ok(p1.naloge.every((n) => n.oznaka));
    assert.equal(tocke(`ric-italijanscina-${raven}-2012-spomladanski-1`), najstarejsa);
    assert.equal(tocke(`ric-italijanscina-${raven}-2026-spomladanski-3`), 35);
    assert.equal(tocke(`ric-italijanscina-${raven}-2014-spomladanski-3`), 30);
  }

  const id = "ric-italijanscina-visja-2016-jesenski-2";
  const gost = poklici(ctrl.maturaReadOne, { params: { maturaId: id } });
  assert.equal(gost.body.odklenjena, false);
  assert.equal(gost.body.naloge[0].rezultat, undefined);
});

test("francoščina: 3 pole na izpitni dan, višja raven tudi jeseni do 2018, pola 2 s posnetkom RIC, zadnji rok javen", () => {
  const seznam = poklici(ctrl.maturaList, { query: { predmet: "francoscina" } });
  assert.equal(seznam.body.length, 48 * 3);
  assert.deepEqual([...new Set(seznam.body.map((p) => p.raven))].sort(), ["osnovna", "visja"]);

  for (const raven of ["osnovna", "visja"]) {
    const p1 = poklici(ctrl.maturaReadOne, { params: { maturaId: `ric-francoscina-${raven}-2025-jesenski-1` } }).body;
    assert.equal(p1.odklenjena, true);
    assert.equal(p1.naloge.reduce((s, n) => s + n.tocke, 0), raven === "osnovna" ? 40 : 42);
    assert.ok(p1.naloge.every((n) => n.oznaka));

    const najstarejsa = poklici(ctrl.maturaReadOne, { params: { maturaId: `ric-francoscina-${raven}-2012-spomladanski-1` } }).body;
    assert.equal(najstarejsa.naloge.reduce((s, n) => s + n.tocke, 0), raven === "osnovna" ? 46 : 45);
  }
  assert.equal(seznam.body.filter((p) => p.raven === "visja" && p.leto === 2022 && p.rok === "jesenski").length, 0);

  const id = "ric-francoscina-visja-2017-spomladanski-2";
  const gost = poklici(ctrl.maturaReadOne, { params: { maturaId: id } });
  assert.equal(gost.body.odklenjena, false);
  assert.equal(gost.body.naloge[0].rezultat, undefined);
});
