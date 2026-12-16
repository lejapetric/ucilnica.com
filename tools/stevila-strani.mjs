// tools/stevila-strani.mjs — številke na straneh uskladi s podatki
//   node tools/stevila-strani.mjs           popravi številke v public/*.html
//   node tools/stevila-strani.mjs --preveri izpiše neskladja in vrne napako (uporablja test/stevila-strani.test.js)
//
// Usklajuje:
//   - naslovnica: število poglavij snovi in tipov nalog splošne mature
//   - stran predmeta: »N lastnih nalog« (naloge za vajo) in »N Poglavij« v glavi
import { readFileSync, writeFileSync, readdirSync, existsSync } from "node:fs";

const koren = new URL("../", import.meta.url);
const pot = (p) => new URL(p, koren);
const snovi = JSON.parse(readFileSync(pot("api/data/snovi.json")));

// naloge za vajo po predmetih (enako kot api/data/index.js)
const steviloVaj = {};
const dodajVaje = (seznam) => seznam.forEach((n) => (steviloVaj[n.predmet] = (steviloVaj[n.predmet] ?? 0) + 1));
dodajVaje(JSON.parse(readFileSync(pot("api/data/naloge.json"))).map((n) => ({ predmet: "matematika", ...n })));
for (const f of readdirSync(pot("api/data/vaje/")).filter((f) => f.endsWith(".json")))
  dodajVaje(JSON.parse(readFileSync(pot(`api/data/vaje/${f}`))));

const poglavij = {};
for (const s of snovi) poglavij[s.predmet] = (poglavij[s.predmet] ?? 0) + 1;

// splošna matura: predmeti gimnazije (brez poklicne mature in statistike za fakulteto)
const splosni = Object.keys(poglavij).filter((p) => !p.startsWith("poklicna_") && p !== "statistika");
const tipiNalog = splosni.reduce((vsota, p) => {
  const mapa = pot(`public/views/${p}/snov/`);
  if (!existsSync(mapa)) return vsota;
  // vse strani z razlago, tudi podstrani poglavja (npr. funkcije: 4.10.1 …)
  for (const f of readdirSync(mapa, { recursive: true }).filter((f) => f.endsWith("_razlaga.html")))
    vsota += (readFileSync(new URL(f, mapa), "utf8").match(/class="tip-naloge[" ]/g) ?? []).length;
  return vsota;
}, 0);

const preveri = process.argv.includes("--preveri");
const neskladja = [];

function uskladi(datoteka, zamenjave) {
  const f = pot(datoteka);
  if (!existsSync(f)) return;
  const prej = readFileSync(f, "utf8");
  let html = prej;
  for (const [re, pravilno, opis] of zamenjave) {
    html = html.replace(re, (m, ...g) => {
      const trenutno = Number(g[0]);
      if (trenutno !== pravilno) neskladja.push(`${datoteka}: ${opis} ${trenutno} → ${pravilno}`);
      return m.replace(g[0], String(pravilno));
    });
  }
  if (!preveri && html !== prej) writeFileSync(f, html);
}

uskladi("public/index.html", [
  [/<strong>(\d+)<\/strong>(\s*<span>Predmetov<\/span>)/, splosni.length, "predmetov"],
  [/<strong>(\d+)<\/strong>(\s*<span>Poglavij snovi<\/span>)/, splosni.reduce((v, p) => v + poglavij[p], 0), "poglavij snovi"],
  [/<strong>(\d+)<\/strong>(\s*<span>Tipov nalog s postopki<\/span>)/, tipiNalog, "tipov nalog"],
]);

for (const p of Object.keys(poglavij)) {
  uskladi(`public/views/${p}/${p}.html`, [
    [/(\d+) lastnih nalog/, steviloVaj[p] ?? 0, "nalog za vajo"],
    [/<strong>(\d+)<\/strong>(\s*<span>Poglavij<\/span>)/, poglavij[p], "poglavij"],
  ]);
}

if (neskladja.length) {
  console.log(neskladja.join("\n"));
  if (preveri) process.exitCode = 1;
} else console.log("Številke na straneh se ujemajo s podatki.");
