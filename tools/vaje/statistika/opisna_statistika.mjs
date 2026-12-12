// Statistika 2: opisna statistika po pravilih predmeta (vzorčna varianca z n − 1,
// kvantil posamičnih podatkov, grupirani podatki z linearno interpolacijo).
import { stevilo, izbira, T, L, zaokrozi } from "../lib.mjs";
import { vsota, povp, var1, uredi, mediana, kvantil, niz } from "../statistika-lib.mjs";

const podatki = (r, n, a, b) => Array.from({ length: n }, () => r.int(a, b));
// grupirani podatki: meje razredov in frekvence
function grupe(r) {
  const K = r.int(4, 6), d = r.izberi([2, 5, 10, 20]), x0 = r.int(1, 10) * d;
  const meje = Array.from({ length: K + 1 }, (_, i) => x0 + i * d);
  const f = Array.from({ length: K }, (_, i) => r.int(3, 12) + (i > 0 && i < K - 1 ? r.int(5, 20) : 0));
  const F = f.map((_, i) => vsota(f.slice(0, i + 1)));
  const xs = f.map((_, i) => meje[i] + d / 2);
  return { K, d, meje, f, F, xs, n: F[K - 1] };
}
const tabela = (g) => `<table class="tabela"><thead><tr><th>razred</th><th>\\(f_i\\)</th></tr></thead><tbody>${g.f.map((fi, i) => `<tr><td>[${g.meje[i]}, ${g.meje[i + 1]})</td><td>${fi}</td></tr>`).join("")}</tbody></table>`;
const tabelaF = (g) => `<table class="tabela"><thead><tr><th>razred</th><th>\\(f_i\\)</th><th>\\(F_i\\)</th><th>\\(x_{si}\\)</th></tr></thead><tbody>${g.f.map((fi, i) => `<tr><td>[${g.meje[i]}, ${g.meje[i + 1]})</td><td>${fi}</td><td>${g.F[i]}</td><td>${T(g.xs[i], 2)}</td></tr>`).join("")}</tbody></table>`;

export default function ({ serija }) {
  serija("povprecje", 7, (r) => {
    const a = podatki(r, r.int(6, 10), 10, 60), m = povp(a);
    return stevilo({ tezavnost: 1, vrednost: zaokrozi(m, 4), toleranca: 0.01, besedilo: `Podatki: ${niz(a)}. Izračunaj aritmetično sredino (na dve decimalki).`, rezultat: `\\(\\bar x = ${L(m, 2)}\\)`, postopek: `<p>\\(\\bar x = \\frac{\\sum x_i}{n} = \\frac{${vsota(a)}}{${a.length}} = ${L(m, 2)}\\)</p>` });
  });
  serija("mediana", 7, (r) => {
    const a = podatki(r, r.int(7, 12), 1, 40), b = uredi(a), me = mediana(a), n = a.length;
    return stevilo({ tezavnost: 1, vrednost: me, besedilo: `Podatki: ${niz(a)}. Določi mediano.`, rezultat: `\\(M_e = ${L(me, 1)}\\)`, postopek: `<p>Ranžirna vrsta: ${niz(b)}.</p><p>${n % 2 ? `\\(n = ${n}\\) je liho: mediana je ${(n + 1) / 2}. vrednost, \\(M_e = ${me}\\).` : `\\(n = ${n}\\) je sodo: \\(M_e = \\frac{${b[n / 2 - 1]} + ${b[n / 2]}}{2} = ${L(me, 1)}\\).`}</p>` });
  });
  serija("odklon", 8, (r) => {
    const a = podatki(r, r.int(5, 8), 2, 30), m = povp(a), s2 = var1(a), s = Math.sqrt(s2), sx2 = vsota(a.map((x) => x * x));
    return stevilo({ tezavnost: 2, vrednost: zaokrozi(s, 4), toleranca: 0.02, besedilo: `Vzorčni podatki: ${niz(a)}. Izračunaj vzorčni standardni odklon \\(s\\) (na dve decimalki).`, rezultat: `\\(s = ${L(s, 2)}\\)`, postopek: `<p>\\(\\bar x = ${L(m, 3)}\\), \\(\\sum x_i^2 = ${sx2}\\).</p><p>\\(s^2 = \\frac{\\sum x_i^2 - n\\bar x^2}{n - 1} = \\frac{${sx2} - ${a.length} \\cdot ${L(m, 3)}^2}{${a.length - 1}} = ${L(s2, 3)}\\), \\(s = ${L(s, 2)}\\).</p>` });
  });
  serija("kv", 6, (r) => {
    const m = r.int(20, 200), s = zaokrozi(m * r.int(5, 45) / 100, 1), kv = (100 * s) / m;
    return stevilo({ tezavnost: 1, vrednost: zaokrozi(kv, 2), toleranca: 0.1, enota: "%", besedilo: `Povprečje je ${T(m, 1)}, standardni odklon ${T(s, 1)}. Izračunaj variacijski koeficient v odstotkih (na eno decimalko).`, rezultat: `\\(K_v = ${L(kv, 1)}\\,\\%\\)`, postopek: `<p>\\(K_v = \\frac{s}{\\bar x} \\cdot 100 = \\frac{${L(s, 1)}}{${m}} \\cdot 100 = ${L(kv, 1)}\\,\\%\\). ${kv < 30 ? "Razpršenost je majhna do zmerna." : "Razpršenost je velika."}</p>` });
  });
  serija("kvantil", 8, (r) => {
    const a = podatki(r, r.izberi([8, 10, 12, 15, 20]), 1, 50), p = r.izberi([0.25, 0.75, 0.1, 0.9, 0.3, 0.6]), q = kvantil(a, p), b = uredi(a);
    const ime = { 0.25: "prvi kvartil \\(q_1\\)", 0.75: "tretji kvartil \\(q_3\\)", 0.1: "prvi decil \\(x_{0{,}1}\\)", 0.9: "deveti decil \\(x_{0{,}9}\\)", 0.3: "kvantil \\(x_{0{,}3}\\)", 0.6: "kvantil \\(x_{0{,}6}\\)" }[p];
    return stevilo({ tezavnost: 3, vrednost: q.x, besedilo: `Podatki: ${niz(a)}. Določi ${ime} po pravilu za posamične podatke.`, rezultat: `${L(q.x, 1)}`, postopek: `<p>Ranžirna vrsta: ${niz(b)}.</p><p>\\(np = ${a.length} \\cdot ${L(p, 2)} = ${L(q.np, 2)}\\). ${q.celo ? `Celo število: povprečje ${q.k}. in ${q.k + 1}. vrednosti: \\(\\frac{${b[q.k - 1]} + ${b[q.k]}}{2} = ${L(q.x, 1)}\\).` : `Ni celo: vzamemo ${q.k}. vrednost (zaokrožimo navzgor): ${q.x}.`}</p>` });
  });
  serija("rang", 6, (r) => {
    const a = podatki(r, r.izberi([10, 12, 15, 20, 25]), 1, 30), b = uredi(a), x = r.izberi(a), R = a.filter((v) => v <= x).length, P = (100 * R) / a.length;
    return stevilo({ tezavnost: 2, vrednost: zaokrozi(P, 2), toleranca: 0.1, enota: "%", besedilo: `Podatki: ${niz(a)}. Izračunaj kvantilni rang \\(P_{${x}}\\) v odstotkih.`, rezultat: `\\(P_{${x}} = ${L(P, 1)}\\,\\%\\)`, postopek: `<p>Ranžirna vrsta: ${niz(b)}. Vrednosti, manjših ali enakih ${x}: \\(R_{${x}} = ${R}\\).</p><p>\\(P_{${x}} = \\frac{R}{n} = \\frac{${R}}{${a.length}} = ${L(P, 1)}\\,\\%\\): toliko podatkov je največ ${x}.</p>` });
  });
  serija("grupe-povprecje", 7, (r) => {
    const g = grupe(r), m = vsota(g.f.map((f, i) => f * g.xs[i])) / g.n;
    return stevilo({ tezavnost: 2, vrednost: zaokrozi(m, 4), toleranca: 0.02, besedilo: `Grupirani podatki: ${tabela(g)} Izračunaj aritmetično sredino (na dve decimalki).`, rezultat: `\\(\\bar x = ${L(m, 2)}\\)`, postopek: `<p>Sredine razredov: ${g.xs.map((x) => T(x, 1)).join("; ")}; \\(n = ${g.n}\\).</p><p>\\(\\bar x = \\frac{\\sum f_i x_{si}}{n} = \\frac{${T(vsota(g.f.map((f, i) => f * g.xs[i])), 2)}}{${g.n}} = ${L(m, 2)}\\)</p>` });
  });
  serija("grupe-mediana", 7, (r) => {
    const g = grupe(r), np = g.n / 2, k = g.F.findIndex((F) => F >= np), Fp = k ? g.F[k - 1] : 0, me = g.meje[k] + ((np - Fp) / g.f[k]) * g.d;
    return stevilo({ tezavnost: 3, vrednost: zaokrozi(me, 4), toleranca: 0.02, besedilo: `Grupirani podatki: ${tabela(g)} Izračunaj mediano (na dve decimalki).`, rezultat: `\\(M_e = ${L(me, 2)}\\)`, postopek: `${tabelaF(g)}<p>\\(\\frac n2 = ${L(np, 1)}\\); \\(F_{${k}} = ${Fp} &lt; ${L(np, 1)} \\le F_{${k + 1}} = ${g.F[k]}\\): mediana je v razredu [${g.meje[k]}, ${g.meje[k + 1]}).</p><p>\\(M_e = ${g.meje[k]} + \\frac{${L(np, 1)} - ${Fp}}{${g.f[k]}} \\cdot ${g.d} = ${L(me, 2)}\\)</p>` });
  });
  serija("grupe-modus", 6, (r) => {
    const g = grupe(r), mx = Math.max(...g.f);
    if (g.f.filter((f) => f === mx).length > 1) return null;
    const k = g.f.indexOf(mx), fp = k ? g.f[k - 1] : 0, fn = k < g.K - 1 ? g.f[k + 1] : 0, mo = g.meje[k] + ((mx - fp) / ((mx - fp) + (mx - fn))) * g.d;
    return stevilo({ tezavnost: 3, vrednost: zaokrozi(mo, 4), toleranca: 0.02, besedilo: `Grupirani podatki: ${tabela(g)} Izračunaj modus (na dve decimalki).`, rezultat: `\\(M_o = ${L(mo, 2)}\\)`, postopek: `<p>Modalni razred ima največjo frekvenco: [${g.meje[k]}, ${g.meje[k + 1]}), \\(f = ${mx}\\); sosednji frekvenci ${fp} in ${fn}.</p><p>\\(M_o = ${g.meje[k]} + \\frac{${mx} - ${fp}}{(${mx} - ${fp}) + (${mx} - ${fn})} \\cdot ${g.d} = ${L(mo, 2)}\\)</p>` });
  });
  serija("grupe-rang", 6, (r) => {
    const g = grupe(r), k = r.int(1, g.K - 2), x = g.meje[k] + r.int(1, 4) * (g.d / 5), Fp = g.F[k - 1], R = Fp + (g.f[k] * (x - g.meje[k])) / g.d, P = (100 * R) / g.n;
    return stevilo({ tezavnost: 3, vrednost: zaokrozi(P, 2), toleranca: 0.2, enota: "%", besedilo: `Grupirani podatki: ${tabela(g)} Kolikšen odstotek enot ima vrednost manjšo od ${T(x, 2)}? (Kvantilni rang, na eno decimalko.)`, rezultat: `\\(P_{${L(x, 2)}} = ${L(P, 1)}\\,\\%\\)`, postopek: `<p>${T(x, 2)} leži v razredu [${g.meje[k]}, ${g.meje[k + 1]}), pred njim je \\(F_{${k}} = ${Fp}\\) enot.</p><p>\\(R = ${Fp} + ${g.f[k]} \\cdot \\frac{${L(x, 2)} - ${g.meje[k]}}{${g.d}} = ${L(R, 2)}\\), \\(P = \\frac{${L(R, 2)}}{${g.n}} = ${L(P, 1)}\\,\\%\\).</p>` });
  });
  serija("asimetrija", 4, (r) => {
    const m = r.int(30, 80), [opis, prav, nap] = r.izberi([
      [`\\(\\bar x = ${m + 4}\\), \\(M_e = ${m + 1}\\), \\(M_o = ${m}\\)`, "asimetrična v desno", ["asimetrična v levo", "simetrična"]],
      [`\\(\\bar x = ${m - 4}\\), \\(M_e = ${m - 1}\\), \\(M_o = ${m}\\)`, "asimetrična v levo", ["asimetrična v desno", "simetrična"]],
      [`\\(\\bar x = M_e = M_o = ${m}\\)`, "simetrična", ["asimetrična v desno", "asimetrična v levo"]],
      [`\\(\\bar x = ${m + 7}\\), \\(M_e = ${m + 3}\\), \\(M_o = ${m + 1}\\)`, "asimetrična v desno", ["asimetrična v levo", "simetrična"]],
    ]);
    return izbira({ r, tezavnost: 2, besedilo: `Za porazdelitev velja ${opis}. Kakšna je porazdelitev?`, pravilna: prav, napacne: nap, postopek: "<p>Če je \\(\\bar x &gt; M_e &gt; M_o\\), je porazdelitev asimetrična v desno (dolg desni rep); če je \\(\\bar x &lt; M_e &lt; M_o\\), v levo; če so enaki, je simetrična.</p>" });
  });
}
