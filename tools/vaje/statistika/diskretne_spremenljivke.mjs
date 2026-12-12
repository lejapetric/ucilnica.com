// Statistika 4: diskretne slučajne spremenljivke (zakon, upanje, varianca, binomska,
// negativna binomska, Poissonova, aproksimacija binomske s Poissonovo).
import { stevilo, T, L, zaokrozi } from "../lib.mjs";
import { C, fakulteta } from "../statistika-lib.mjs";

const zakon = (x, p) => `\\(X \\sim \\begin{pmatrix} ${x.join(" & ")} \\\\ ${p.map((v) => L(v, 3)).join(" & ")} \\end{pmatrix}\\)`;
const bin = (n, p, k) => C(n, k) * p ** k * (1 - p) ** (n - k);
const poi = (l, k) => (l ** k / fakulteta(k)) * Math.exp(-l);

export default function ({ serija }) {
  serija("k", 6, (r) => {
    const x = [0, 1, 2, 3], a = [1, r.int(1, 4), r.int(1, 4), r.int(1, 4)], s = a.reduce((u, v) => u + v, 0);
    if (s === 10 || 100 % s && 1000 % s) return null; // k naj bo končno decimalno število
    const k = 1 / s;
    return stevilo({ tezavnost: 1, vrednost: zaokrozi(k, 4), toleranca: 0.0005, besedilo: `Porazdelitveni zakon: \\(X \\sim \\begin{pmatrix} ${x.join(" & ")} \\\\ ${a.map((v) => (v === 1 ? "k" : `${v}k`)).join(" & ")} \\end{pmatrix}\\). Določi \\(k\\).`, rezultat: `\\(k = ${L(k, 4)}\\)`, postopek: `<p>Vsota verjetnosti je 1: \\(${s}k = 1 \\Rightarrow k = \\frac{1}{${s}} = ${L(k, 4)}\\).</p>` });
  });
  serija("upanje", 7, (r) => {
    const x = [r.int(-2, 1), r.int(2, 3), r.int(4, 5), r.int(6, 9)], w = x.map(() => r.int(1, 5)), s = w.reduce((a, b) => a + b, 0);
    if (100 % s && 20 % s) return null;
    const p = w.map((v) => v / s), m = x.reduce((a, v, i) => a + v * p[i], 0);
    return stevilo({ tezavnost: 2, vrednost: zaokrozi(m, 4), toleranca: 0.005, besedilo: `${zakon(x, p)}. Izračunaj \\(M(X)\\).`, rezultat: `\\(M(X) = ${L(m, 3)}\\)`, postopek: `<p>\\(M(X) = \\sum p_i x_i = ${x.map((v, i) => `${L(p[i], 3)} \\cdot ${v < 0 ? `(${v})` : v}`).join(" + ")} = ${L(m, 3)}\\)</p>` });
  });
  serija("varianca", 7, (r) => {
    const x = [0, 1, 2, 3, 4].slice(0, r.int(3, 5)), w = x.map(() => r.int(1, 6)), s = w.reduce((a, b) => a + b, 0);
    if (100 % s && 20 % s) return null;
    const p = w.map((v) => v / s), m = x.reduce((a, v, i) => a + v * p[i], 0), e2 = x.reduce((a, v, i) => a + v * v * p[i], 0), V = e2 - m * m;
    return stevilo({ tezavnost: 3, vrednost: zaokrozi(V, 4), toleranca: 0.005, besedilo: `${zakon(x, p)}. Izračunaj varianco \\(V(X)\\).`, rezultat: `\\(V(X) = ${L(V, 3)}\\)`, postopek: `<p>\\(M(X) = ${L(m, 3)}\\), \\(\\sum p_i x_i^2 = ${L(e2, 3)}\\).</p><p>\\(V(X) = \\sum p_i x_i^2 - M(X)^2 = ${L(e2, 3)} - ${L(m, 3)}^2 = ${L(V, 3)}\\)</p>` });
  });
  serija("binom-tocno", 8, (r) => {
    const n = r.int(5, 20), p = r.int(5, 60) / 100, k = r.int(0, Math.min(n, 6)), v = bin(n, p, k);
    return stevilo({ tezavnost: 2, vrednost: zaokrozi(v, 4), toleranca: 0.0015, besedilo: `Izdelek je slab z verjetnostjo ${T(p, 2)}. Pregledamo ${n} izdelkov. Kolikšna je verjetnost, da je slabih natanko ${k}? (Na štiri decimalke.)`, rezultat: `\\(P(X = ${k}) = ${L(v, 4)}\\)`, postopek: `<p>\\(X \\sim B(${n};\\ ${L(p, 2)})\\).</p><p>\\(P(X = ${k}) = \\binom{${n}}{${k}} ${L(p, 2)}^{${k}} \\cdot ${L(1 - p, 2)}^{${n - k}} = ${C(n, k)} \\cdot ${L(p ** k, 5)} \\cdot ${L((1 - p) ** (n - k), 5)} = ${L(v, 4)}\\)</p>` });
  });
  serija("binom-najvec", 7, (r) => {
    const n = r.int(6, 15), p = r.int(5, 40) / 100, k = r.int(1, 3), v = Array.from({ length: k + 1 }, (_, i) => bin(n, p, i)), s = v.reduce((a, b) => a + b, 0);
    const vsaj = r.int(0, 1);
    return stevilo({ tezavnost: 3, vrednost: zaokrozi(vsaj ? 1 - s : s, 4), toleranca: 0.002, besedilo: `Verjetnost zapleta pri posegu je ${T(p, 2)}. Opravijo ${n} posegov. Kolikšna je verjetnost, da so zapleti ${vsaj ? `vsaj ${k + 1}-krat` : `največ ${k}-krat`}? (Na štiri decimalke.)`, rezultat: `\\(P = ${L(vsaj ? 1 - s : s, 4)}\\)`, postopek: `<p>\\(X \\sim B(${n};\\ ${L(p, 2)})\\).</p><p>\\(P(X \\le ${k}) = ${v.map((x) => L(x, 4)).join(" + ")} = ${L(s, 4)}\\)${vsaj ? `; \\(P(X \\ge ${k + 1}) = 1 - ${L(s, 4)} = ${L(1 - s, 4)}\\)` : ""}.</p>` });
  });
  serija("binom-upanje", 5, (r) => {
    const n = r.int(10, 200), p = r.int(5, 90) / 100, sig = r.int(0, 1), v = sig ? Math.sqrt(n * p * (1 - p)) : n * p;
    return stevilo({ tezavnost: 1, vrednost: zaokrozi(v, 4), toleranca: 0.01, besedilo: `\\(X \\sim B(${n};\\ ${L(p, 2)})\\). Izračunaj ${sig ? "standardni odklon \\(\\sigma(X)\\)" : "pričakovano vrednost \\(M(X)\\)"} (na dve decimalki).`, rezultat: `${L(v, 2)}`, postopek: sig ? `<p>\\(\\sigma(X) = \\sqrt{npq} = \\sqrt{${n} \\cdot ${L(p, 2)} \\cdot ${L(1 - p, 2)}} = ${L(v, 2)}\\)</p>` : `<p>\\(M(X) = np = ${n} \\cdot ${L(p, 2)} = ${L(v, 2)}\\)</p>` });
  });
  serija("negbin", 7, (r) => {
    const rr = r.int(1, 4), p = r.int(30, 90) / 100, k = rr + r.int(0, 4), v = C(k - 1, rr - 1) * p ** rr * (1 - p) ** (k - rr);
    return stevilo({ tezavnost: 3, vrednost: zaokrozi(v, 4), toleranca: 0.0015, besedilo: `Košarkar zadene met z verjetnostjo ${T(p, 2)}. Meče, dokler ne zadene ${rr}-krat. Kolikšna je verjetnost, da potrebuje natanko ${k} metov? (Na štiri decimalke.)`, rezultat: `\\(P(X = ${k}) = ${L(v, 4)}\\)`, postopek: `<p>\\(X \\sim B_N(${rr};\\ ${L(p, 2)})\\).</p><p>\\(P(X = ${k}) = \\binom{${k - 1}}{${rr - 1}} ${L(p, 2)}^{${rr}} \\cdot ${L(1 - p, 2)}^{${k - rr}} = ${L(v, 4)}\\)</p>` });
  });
  serija("negbin-upanje", 4, (r) => {
    const rr = r.int(2, 8), p = r.int(20, 90) / 100, m = rr / p;
    return stevilo({ tezavnost: 2, vrednost: zaokrozi(m, 4), toleranca: 0.01, besedilo: `Izdelek je uporaben z verjetnostjo ${T(p, 2)}. Delavec izdeluje, dokler nima ${rr} uporabnih. Koliko izdelkov v povprečju izdela? (Na dve decimalki.)`, rezultat: `\\(M(X) = ${L(m, 2)}\\)`, postopek: `<p>\\(X \\sim B_N(${rr};\\ ${L(p, 2)})\\): \\(M(X) = \\frac{r}{p} = \\frac{${rr}}{${L(p, 2)}} = ${L(m, 2)}\\)</p>` });
  });
  serija("poisson", 7, (r) => {
    const l = r.int(5, 60) / 10, k = r.int(0, 5), v = poi(l, k);
    return stevilo({ tezavnost: 2, vrednost: zaokrozi(v, 4), toleranca: 0.0015, besedilo: `V klicni center v povprečju pokliče ${T(l, 1)} strank na minuto (Poissonova porazdelitev). Kolikšna je verjetnost, da v določeni minuti pokliče natanko ${k} strank? (Na štiri decimalke.)`, rezultat: `\\(P(X = ${k}) = ${L(v, 4)}\\)`, postopek: `<p>\\(\\lambda = ${L(l, 1)}\\): \\(P(X = ${k}) = \\frac{${L(l, 1)}^{${k}}}{${k}!} e^{-${L(l, 1)}} = ${L(v, 4)}\\)</p>` });
  });
  serija("poisson-obdobje", 5, (r) => {
    const l = r.int(2, 8), t = r.izberi([2, 3, 0.5]), L2 = l * t, v = 1 - poi(L2, 0);
    return stevilo({ tezavnost: 3, vrednost: zaokrozi(v, 4), toleranca: 0.0015, besedilo: `V povprečju se zgodi ${l} okvar na teden (Poissonova porazdelitev). Kolikšna je verjetnost vsaj ene okvare v ${t === 0.5 ? "pol tedna" : `${t} tednih`}? (Na štiri decimalke.)`, rezultat: `\\(P = ${L(v, 4)}\\)`, postopek: `<p>Parameter prilagodimo obdobju: \\(\\lambda = ${l} \\cdot ${L(t, 1)} = ${L(L2, 1)}\\).</p><p>\\(P(X \\ge 1) = 1 - e^{-${L(L2, 1)}} = ${L(v, 4)}\\)</p>` });
  });
  serija("aproksimacija", 5, (r) => {
    const n = r.izberi([100, 200, 300, 500, 1000]), p = r.izberi([0.002, 0.005, 0.01, 0.02]), l = n * p, k = r.int(0, 3), v = poi(l, k);
    return stevilo({ tezavnost: 3, vrednost: zaokrozi(v, 4), toleranca: 0.002, besedilo: `Verjetnost okvare izdelka je ${T(p, 3)}. Oceni verjetnost, da je med ${n} izdelki natanko ${k} okvarjenih (aproksimacija s Poissonovo; na štiri decimalke).`, rezultat: `\\(P \\approx ${L(v, 4)}\\)`, postopek: `<p>\\(p \\le 0{,}05\\), \\(n \\ge 20\\): \\(B(${n};\\ ${L(p, 3)}) \\approx \\mathrm{Poiss}(\\lambda)\\), \\(\\lambda = np = ${L(l, 2)}\\).</p><p>\\(P(X = ${k}) \\approx \\frac{${L(l, 2)}^{${k}}}{${k}!} e^{-${L(l, 2)}} = ${L(v, 4)}\\)</p>` });
  });
}
