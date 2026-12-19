// api/controllers/plonk.js
// Seznam obstoječih plonk listkov (ustvari jih tools/plonk/), da brskalnik ne ugiba
// z zahtevami, ki za predmete brez listkov vrnejo 404 (rdeča napaka v konzoli).
import { readdirSync } from "node:fs";
import { join, relative, sep } from "node:path";
import { fileURLToPath } from "node:url";

const PUBLIC_DIR = fileURLToPath(new URL("../../public", import.meta.url));
const VIEWS_DIR = join(PUBLIC_DIR, "views");

function poisci(mapa, out = []) {
  for (const v of readdirSync(mapa, { withFileTypes: true })) {
    const pot = join(mapa, v.name);
    if (v.isDirectory()) poisci(pot, out);
    else if (v.name.endsWith("_plonk.html") || v.name === "plonk.html") out.push("/" + relative(PUBLIC_DIR, pot).split(sep).join("/"));
  }
  return out;
}

// Prebere se ob prvem klicu (datoteke se spremenijo le z novo objavo)
let seznam = null;

// GET /api/plonk → ["/views/matematika/snov/mnozice/mnozice_plonk.html", "/views/matematika/plonk/plonk.html", …]
const plonkSeznam = (req, res) => {
  seznam ??= poisci(VIEWS_DIR).sort();
  res.status(200).json(seznam);
};

export default { plonkSeznam };
