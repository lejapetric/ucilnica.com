// Statistika 11: časovne vrste (bazni in verižni indeksi, stopnja rasti, koeficient dinamike,
// tehnični čas, linearni trend in napoved).
import { stevilo, izbira, L, zaokrozi } from "../lib.mjs";
import { vsota } from "../statistika-lib.mjs";

const VRSTE = [["Prodaja (tisoč €)", 120, 8], ["Število prenočitev (tisoč)", 80, 5], ["Proizvodnja (t)", 300, 15], ["Število vpisanih študentov", 900, 40], ["Cena (€)", 50, 3]];
function vrsta(r, n) {
  const [ime, z, d] = r.izberi(VRSTE), smer = r.izberi([1, 1, -1]), leto = r.int(2010, 2018);
  const y = [...Array(n)].map((_, i) => Math.round(z + smer * d * i + r.int(-100, 100) / 100 * d * 0.8));
  const html = `<table class="st-stat-tabela"><tr><th>Leto</th>${y.map((_, i) => `<td>${leto + i}</td>`).join("")}</tr><tr><th>${ime}</th>${y.map((v) => `<td>${v}</td>`).join("")}</tr></table>`;
  return { ime, y, leto, html };
}
const tehnicni = (n) => (n % 2 ? [...Array(n)].map((_, i) => i - (n - 1) / 2) : [...Array(n)].map((_, i) => 2 * i - (n - 1)));

export default function ({ serija }) {
  serija("bazni", 9, (r) => {
    const v = vrsta(r, r.int(5, 7)), k = r.int(1, v.y.length - 1), b = r.int(0, 1) ? 0 : r.int(0, v.y.length - 1);
    if (k === b) return null;
    const I = (v.y[k] / v.y[b]) * 100;
    return stevilo({ tezavnost: 1, vrednost: zaokrozi(I, 2), toleranca: 0.06, besedilo: `<p>Izračunaj bazni indeks za leto ${v.leto + k} z bazo v letu ${v.leto + b} (na eno decimalko).</p>${v.html}`, rezultat: `\\(I_{${v.leto + k}/${v.leto + b}} = ${L(I, 1)}\\)`, postopek: `<p>\\(I_{k/b} = \\frac{y_k}{y_b} \\cdot 100 = \\frac{${v.y[k]}}{${v.y[b]}} \\cdot 100 = ${L(I, 1)}\\)</p><p>Vrednost v letu ${v.leto + k} je za ${L(Math.abs(I - 100), 1)} % ${I >= 100 ? "višja" : "nižja"} kot v letu ${v.leto + b}.</p>` });
  });
  serija("verizni", 9, (r) => {
    const v = vrsta(r, r.int(5, 7)), k = r.int(1, v.y.length - 1), I = (v.y[k] / v.y[k - 1]) * 100;
    return stevilo({ tezavnost: 1, vrednost: zaokrozi(I, 2), toleranca: 0.06, besedilo: `<p>Izračunaj verižni indeks za leto ${v.leto + k} (na eno decimalko).</p>${v.html}`, rezultat: `\\(I = ${L(I, 1)}\\)`, postopek: `<p>\\(I_k = \\frac{y_k}{y_{k-1}} \\cdot 100 = \\frac{${v.y[k]}}{${v.y[k - 1]}} \\cdot 100 = ${L(I, 1)}\\)</p>` });
  });
  serija("tempo", 8, (r) => {
    const v = vrsta(r, r.int(5, 7)), k = r.int(1, v.y.length - 1), Tk = ((v.y[k] - v.y[k - 1]) / v.y[k - 1]) * 100, K = v.y[k] / v.y[k - 1], kaj = r.int(0, 1);
    return stevilo({ tezavnost: 2, vrednost: zaokrozi(kaj ? K : Tk, kaj ? 4 : 2), toleranca: kaj ? 0.0006 : 0.06, besedilo: `<p>Izračunaj ${kaj ? "koeficient dinamike \\(K\\) (na tri decimalke)" : "stopnjo rasti (tempo rasti) \\(T\\) v % (na eno decimalko)"} za leto ${v.leto + k}.</p>${v.html}`, rezultat: kaj ? `\\(K = ${L(K, 3)}\\)` : `\\(T = ${L(Tk, 1)}\\,\\%\\)`, postopek: `<p>Verižni indeks \\(I = \\frac{${v.y[k]}}{${v.y[k - 1]}} \\cdot 100 = ${L(K * 100, 2)}\\).</p><p>${kaj ? `\\(K = \\frac{I}{100} = ${L(K, 3)}\\)` : `\\(T = I - 100 = ${L(Tk, 1)}\\,\\%\\)${Tk < 0 ? " (padec)" : ""}`}</p>` });
  });
  serija("iz-indeksov", 5, (r) => {
    const y0 = r.int(50, 500), I = [...Array(3)].map(() => r.int(90, 115)), y = I.reduce((a, i) => [...a, a[a.length - 1] * i / 100], [y0]), yn = y[3];
    return stevilo({ tezavnost: 2, vrednost: zaokrozi(yn, 2), toleranca: Math.max(yn * 0.002, 0.05), besedilo: `V letu 2020 je bila vrednost ${y0}. Verižni indeksi za leta 2021, 2022 in 2023 so ${I.join(", ")}. Kolikšna je bila vrednost v letu 2023 (na dve decimalki)?`, rezultat: `\\(y_{2023} = ${L(yn, 2)}\\)`, postopek: `<p>\\(y_{2023} = y_{2020} \\cdot K_{2021} K_{2022} K_{2023} = ${y0} \\cdot ${I.map((i) => L(i / 100, 2)).join(" \\cdot ")} = ${L(yn, 2)}\\)</p>` });
  });
  serija("tehnicni-cas", 5, (r) => {
    const n = r.int(4, 9), T = tehnicni(n), i = r.int(0, n - 1), leto = r.int(2010, 2016);
    return stevilo({ tezavnost: 1, vrednost: T[i], toleranca: 0, besedilo: `Časovna vrsta ima podatke za leta ${leto}–${leto + n - 1}. Kakšen je tehnični čas \\(T\\) za leto ${leto + i}?`, rezultat: `\\(T = ${T[i]}\\)`, postopek: `<p>${n % 2 ? `Liho število obdobij (${n}): sredina dobi \\(T = 0\\), korak je 1.` : `Sodo število obdobij (${n}): sredina leži med dvema letoma, zato uporabimo liha števila s korakom 2.`}</p><p>\\(T\\): ${T.join("; ")}.</p>` });
  });
  serija("trend-b", 8, (r) => {
    const v = vrsta(r, r.int(5, 8)), n = v.y.length, T = tehnicni(n), sTy = vsota(T.map((t, i) => t * v.y[i])), sT2 = vsota(T.map((t) => t * t)), b = sTy / sT2, a = vsota(v.y) / n;
    const kaj = r.int(0, 1);
    return stevilo({ tezavnost: 3, vrednost: zaokrozi(kaj ? a : b, 4), toleranca: kaj ? 0.006 : Math.max(Math.abs(b) * 0.003, 0.002), besedilo: `<p>Določi linearni trend \\(y(T) = \\hat a + \\hat b T\\) s tehničnim časom. Koliko je ${kaj ? "\\(\\hat a\\)" : "\\(\\hat b\\)"} (na tri decimalke)?</p>${v.html}`, rezultat: `\\(y(T) = ${L(a, 3)} ${b < 0 ? "-" : "+"} ${L(Math.abs(b), 3)}T\\)`, postopek: `<p>Tehnični čas: \\(T\\) = ${T.join("; ")} (\\(\\sum T = 0\\)).</p><p>\\(\\hat a = \\frac{\\sum y}{n} = \\frac{${vsota(v.y)}}{${n}} = ${L(a, 3)}\\)</p><p>\\(\\sum Ty = ${sTy}\\), \\(\\sum T^2 = ${sT2}\\), \\(\\hat b = \\frac{${sTy}}{${sT2}} = ${L(b, 3)}\\)</p>${n % 2 ? "" : `<p>Pri sodem \\(n\\) je korak \\(T\\) enak 2, zato je sprememba na leto \\(2\\hat b = ${L(2 * b, 3)}\\).</p>`}` });
  });
  serija("napoved", 8, (r) => {
    const v = vrsta(r, r.int(5, 8)), n = v.y.length, T = tehnicni(n), sTy = vsota(T.map((t, i) => t * v.y[i])), sT2 = vsota(T.map((t) => t * t)), b = sTy / sT2, a = vsota(v.y) / n;
    const h = r.int(1, 3), Tn = T[n - 1] + h * (n % 2 ? 1 : 2), yn = a + b * Tn;
    return stevilo({ tezavnost: 3, vrednost: zaokrozi(yn, 3), toleranca: Math.max(Math.abs(yn) * 0.002, 0.05), besedilo: `<p>Z linearnim trendom napovej vrednost za leto ${v.leto + n - 1 + h} (na dve decimalki).</p>${v.html}`, rezultat: `\\(\\hat y = ${L(yn, 2)}\\)`, postopek: `<p>\\(T\\) = ${T.join("; ")}; \\(\\hat a = ${L(a, 3)}\\), \\(\\hat b = \\frac{${sTy}}{${sT2}} = ${L(b, 4)}\\).</p><p>Leto ${v.leto + n - 1 + h} ima \\(T = ${T[n - 1]} + ${h} \\cdot ${n % 2 ? 1 : 2} = ${Tn}\\).</p><p>\\(\\hat y = ${L(a, 3)} ${b < 0 ? "-" : "+"} ${L(Math.abs(b), 4)} \\cdot ${Tn} = ${L(yn, 2)}\\)</p>` });
  });
  serija("izbira-pojmi", 6, (r) => {
    const V = [
      ["Verižni indeks je 94. Kaj to pomeni?", "Vrednost je za 6 % nižja kot v prejšnjem obdobju.", ["Vrednost je za 94 % nižja.", "Vrednost je za 6 % višja.", "Vrednost je 94-krat večja."], "\\(T = I - 100 = -6\\,\\%\\)."],
      ["Koliko je tehnični čas za sredino vrste z lihim številom obdobij?", "0", ["1", "−1", "n/2"], "Tehnični čas izberemo tako, da je \\(\\sum T = 0\\)."],
      ["Zakaj pri sodem številu obdobij tehnični čas teče v korakih po 2?", "Da ostanejo vrednosti cela števila in je ΣT = 0.", ["Ker se podatki zbirajo vsaki dve leti.", "Ker je trend kvadraten.", "Da je b̂ dvakrat večji."], "Sredina leži med dvema letoma (±0,5), pomnožimo z 2: ±1, ±3, …"],
      ["Koeficient dinamike je 1,08. Koliko je stopnja rasti?", "8 %", ["108 %", "0,08 %", "−8 %"], "\\(T = (K - 1) \\cdot 100 = 8\\,\\%\\)."],
      ["Zakaj je pri tehničnem času â = ȳ?", "Ker je ΣT = 0, zato se formula poenostavi.", ["Ker je trend vedno vodoraven.", "Ker je b̂ = 0.", "To velja samo pri sodem n."], "Iz \\(\\hat a = \\bar y - \\hat b\\bar T\\) in \\(\\bar T = 0\\)."],
      ["Za katero obdobje ne moremo izračunati verižnega indeksa?", "Za prvo obdobje.", ["Za zadnje obdobje.", "Za bazno obdobje pri baznih indeksih.", "Za srednje obdobje."], "Verižni indeks potrebuje prejšnje obdobje."],
    ];
    const [b, p, n, raz] = r.izberi(V);
    return izbira({ r, tezavnost: 1, besedilo: b, pravilna: p, napacne: n, postopek: `<p>${raz}</p>` });
  });
}
