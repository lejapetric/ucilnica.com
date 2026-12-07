// Ustvari zbirko plonk listkov predmeta: public/views/<predmet>/plonk/plonk.html
// (vsi plonk listki predmeta kot listki na steni, po vrsti poglavij).
// Prebere že ustvarjene <slug>_plonk.html pod views/<predmet>/snov/.
// Zagon: node tools/plonk/kazalo.mjs [predmet ...]; plonk.mjs ga zažene sam.
// Na strani predmeta (videz »tabla«) do zbirke vodi listek na tabli (polica.js).
import { readFileSync, writeFileSync, readdirSync, existsSync, mkdirSync, statSync } from "node:fs";
import { join, dirname, relative } from "node:path";
import { fileURLToPath } from "node:url";

const koren = join(dirname(fileURLToPath(import.meta.url)), "..", "..");
const views = join(koren, "public", "views");

const ubezi = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
const brezOznak = (s) =>
  s.replace(/<[^>]+>/g, "").replace(/&nbsp;/g, " ").replace(/&amp;/g, "&").replace(/&lt;/g, "<")
    .replace(/&gt;/g, ">").replace(/&quot;/g, '"').replace(/\s+/g, " ").trim();

function plonkDatoteke(mapa) {
  const out = [];
  if (!existsSync(mapa)) return out;
  for (const ime of readdirSync(mapa)) {
    const pot = join(mapa, ime);
    if (statSync(pot).isDirectory()) out.push(...plonkDatoteke(pot));
    else if (ime.endsWith("_plonk.html")) out.push(pot);
  }
  return out;
}

// »4.10.2« → [4, 10, 2]; brez številke na konec
const stevilke = (s) => (s ? s.split(".").map(Number) : [Infinity]);
function primerjaj(a, b) {
  const x = stevilke(a.stevilka), y = stevilke(b.stevilka);
  for (let i = 0; i < Math.max(x.length, y.length); i++) {
    const r = (x[i] ?? -1) - (y[i] ?? -1);
    if (r) return r;
  }
  return a.naslov.localeCompare(b.naslov, "sl");
}

export function zbirka(predmet) {
  const listki = plonkDatoteke(join(views, predmet, "snov")).map((pot) => {
    const html = readFileSync(pot, "utf8");
    const naslov = brezOznak(html.match(/<h1[^>]*>([\s\S]*?)<\/h1>/)?.[1] ?? "");
    const oznaka = brezOznak(html.match(/class="pl-oznaka">([\s\S]*?)<\/span>/)?.[1] ?? "");
    const stevilka = oznaka.match(/(\d+(?:\.\d+)*)\s*$/)?.[1] ?? "";
    // naslovi sklopov brez številke (<span class="pl-st">) in brez »Pazi«
    const sklopi = [...html.matchAll(/<section class="pl-sklop">\s*<h2>([\s\S]*?)<\/h2>/g)]
      .map((m) => brezOznak(m[1].replace(/<span class="pl-st">[\s\S]*?<\/span>/, "")))
      .filter(Boolean);
    const href = "/" + relative(join(koren, "public"), pot).split("\\").join("/");
    return { naslov, stevilka, sklopi, href };
  }).filter((l) => l.naslov);
  if (!listki.length) return 0;
  listki.sort(primerjaj);

  // ime predmeta iz strani predmeta (»Sociologija na maturi« → oznaka strani)
  const stranPredmeta = join(views, predmet, `${predmet}.html`);
  let ime = predmet;
  if (existsSync(stranPredmeta)) {
    const html = readFileSync(stranPredmeta, "utf8");
    ime = brezOznak(html.match(/<title>([\s\S]*?)<\/title>/)?.[1] ?? predmet).split(" | ")[0].replace(/ na maturi$/, "");
  }

  const kartice = listki.map((l, i) => {
    const prikaz = l.sklopi.slice(0, 4);
    const vec = l.sklopi.length - prikaz.length;
    return `            <a class="plonk-kartica" href="${ubezi(l.href)}" style="--i: ${i}">
              <span class="plonk-kartica-st">${ubezi(l.stevilka)}</span>
              <strong>${ubezi(l.naslov)}</strong>
              <ul>
${prikaz.map((s) => `                <li>${ubezi(s)}</li>`).join("\n")}${vec > 0 ? `\n                <li class="plonk-kartica-vec">+ še ${vec}</li>` : ""}
              </ul>
              <span class="plonk-kartica-odpri">Odpri →</span>
            </a>`;
  });

  const st = listki.length;
  const besedaListki = st % 100 === 1 ? "plonk listek" : st % 100 === 2 ? "plonk listka" : st % 100 === 3 || st % 100 === 4 ? "plonk listki" : "plonk listkov";
  const izhod = `<!DOCTYPE html>
<html lang="sl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Plonk listki — ${ubezi(ime)} | Učilnica.com</title>
  <meta name="description" content="Vsi plonk listki za maturo iz predmeta ${ubezi(ime)}: ${st} ${besedaListki}, vsako poglavje na enem listu A4.">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Kalam:wght@400;700&display=swap">
  <link rel="stylesheet" href="/style/style.css">
  <script src="/components/tema.js"></script>
  <link rel="stylesheet" href="/style/plonk.css">
</head>
<body>
  <div id="header"></div>
  <div id="sidebar"></div>

  <div id="mainContent" class="main-content">
    <div class="view-container">
      <div class="view">

        <!-- Ustvari tools/plonk/kazalo.mjs iz plonk listkov predmeta; ne urejaj ročno. -->
        <header class="page-header">
          <span class="page-eyebrow">${ubezi(ime)}</span>
          <h1>Plonk listki</h1>
          <p>
            Vsa snov na kratko: ${st} ${besedaListki}, vsak na enem listu A4, s formulami ali pojmi
            in kratkimi primeri. Izberi poglavje, listek lahko tudi natisneš.
          </p>
          <div class="page-meta">
            <a class="plonk-nazaj" href="/views/${predmet}/${predmet}.html">← ${ubezi(ime)}</a>
          </div>
        </header>

        <div class="plonk-zbirka">
${kartice.join("\n")}
        </div>

      </div>
    </div>
  </div>

  <div id="footer"></div>
  <script src="/components/components.js"></script>
</body>
</html>
`;
  const mapa = join(views, predmet, "plonk");
  mkdirSync(mapa, { recursive: true });
  writeFileSync(join(mapa, "plonk.html"), izhod);
  return st;
}

if (process.argv[1] && fileURLToPath(import.meta.url) === process.argv[1]) {
  const izbrani = process.argv.slice(2);
  const predmeti = izbrani.length ? izbrani : readdirSync(views).filter((p) => statSync(join(views, p)).isDirectory());
  let n = 0;
  for (const p of predmeti) if (zbirka(p)) n++;
  console.log(`Ustvarjenih zbirk plonk listkov: ${n}`);
}
