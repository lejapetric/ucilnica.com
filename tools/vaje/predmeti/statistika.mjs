// Statistika (za fakulteto): vsaka snov ima svojo datoteko v tools/vaje/statistika/<slug>.mjs.
// Številske naloge so iz predlog z naključnimi (a ponovljivimi) podatki; vrednosti iz tabel
// (Φ, t, χ², Spearman) so iste kot na /views/statistika/formule.html (tools/vaje/statistika-lib.mjs).
import { izMape } from "../mapa.mjs";
export default (z) => izMape("statistika", z);
