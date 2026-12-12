// Statistika 5: zvezne slučajne spremenljivke (enakomerna, eksponentna, normalna s tabelo Φ,
// iskanje meje za dani delež, z_α, aproksimacija binomske z normalno).
import { stevilo, T, L, zaokrozi } from "../lib.mjs";
import { Phi, zIz, levo, desno } from "../statistika-lib.mjs";

const zz = (x, m, s) => zaokrozi((x - m) / s, 2);
const PRIMERI = [
  ["Telesna višina moških", "cm", 178, 8], ["Teža jabolk", "g", 180, 20], ["Življenjska doba kalkulatorja", "mesecev", 56, 15],
  ["Število točk na testu", "točk", 63, 12], ["Teža zavitka sladkorja", "g", 1000, 8], ["Čas izdelave izdelka", "minut", 30, 4],
  ["Hitrost avtomobilov na avtocesti", "km/h", 120, 10], ["IQ", "točk", 100, 15], ["Poraba goriva", "l/100 km", 6.5, 0.8],
];

export default function ({ serija }) {
  serija("enakomerna", 6, (r) => {
    const a = r.int(0, 10), b = a + r.int(4, 20), c = r.int(a, b - 2), d = r.int(c + 1, b), p = (d - c) / (b - a);
    return stevilo({ tezavnost: 1, vrednost: zaokrozi(p, 4), toleranca: 0.002, besedilo: `\\(X\\) je enakomerno porazdeljena na intervalu \\([${a}, ${b}]\\). Kolikšna je \\(P(${c} \\le X \\le ${d})\\)?`, rezultat: `\\(P = ${L(p, 4)}\\)`, postopek: `<p>Gostota je \\(\\frac{1}{${b} - ${a}} = \\frac{1}{${b - a}}\\); verjetnost je ploščina pravokotnika: \\(P = \\frac{${d} - ${c}}{${b - a}} = ${L(p, 4)}\\).</p>` });
  });
  serija("eksponentna", 8, (r) => {
    const m = r.izberi([5, 8, 10, 12, 20, 100, 1000, 10000]), x = Math.round(m * r.int(2, 30) / 10), vec = r.int(0, 1), p = vec ? Math.exp(-x / m) : 1 - Math.exp(-x / m);
    return stevilo({ tezavnost: 2, vrednost: zaokrozi(p, 4), toleranca: 0.002, besedilo: `Življenjska doba naprave je porazdeljena eksponentno s povprečjem ${m} ur. Kolikšna je verjetnost, da naprava deluje ${vec ? `več kot ${x} ur` : `kvečjemu ${x} ur`}? (Na štiri decimalke.)`, rezultat: `\\(P = ${L(p, 4)}\\)`, postopek: `<p>\\(\\lambda = \\frac{1}{${m}}\\).</p><p>${vec ? `\\(P(X &gt; ${x}) = e^{-\\lambda x} = e^{-${L(x / m, 3)}} = ${L(p, 4)}\\)` : `\\(P(X \\le ${x}) = 1 - e^{-\\lambda x} = 1 - e^{-${L(x / m, 3)}} = ${L(p, 4)}\\)`}</p>` });
  });
  serija("normalna-levo", 8, (r) => {
    const [ime, en, m, s] = r.izberi(PRIMERI), z0 = r.int(-250, 250) / 100, x = zaokrozi(m + z0 * s, s < 1 ? 2 : 0), z = zz(x, m, s), p = levo(z);
    return stevilo({ tezavnost: 2, vrednost: p, toleranca: 0.003, besedilo: `${ime} je porazdeljena normalno, \\(N(${L(m, 2)}, ${L(s, 2)})\\) ${en}. Kolikšen delež je manjših od ${T(x, 2)} ${en}? (Na štiri decimalke.)`, rezultat: `\\(P = ${L(p, 4)}\\)`, postopek: `<p>\\(z = \\frac{${L(x, 2)} - ${L(m, 2)}}{${L(s, 2)}} = ${L(z, 2)}\\).</p><p>\\(P(Z &lt; ${L(z, 2)}) = 0{,}5 ${z >= 0 ? "+" : "-"} \\Phi(${L(Math.abs(z), 2)}) = 0{,}5 ${z >= 0 ? "+" : "-"} ${L(Math.abs(Phi(z)), 4)} = ${L(p, 4)}\\)</p>` });
  });
  serija("normalna-desno", 7, (r) => {
    const [ime, en, m, s] = r.izberi(PRIMERI), z0 = r.int(-250, 250) / 100, x = zaokrozi(m + z0 * s, s < 1 ? 2 : 0), z = zz(x, m, s), p = desno(z);
    return stevilo({ tezavnost: 2, vrednost: p, toleranca: 0.003, besedilo: `${ime} je porazdeljena normalno, \\(N(${L(m, 2)}, ${L(s, 2)})\\) ${en}. Kolikšna je verjetnost, da je vrednost večja od ${T(x, 2)} ${en}? (Na štiri decimalke.)`, rezultat: `\\(P = ${L(p, 4)}\\)`, postopek: `<p>\\(z = \\frac{${L(x, 2)} - ${L(m, 2)}}{${L(s, 2)}} = ${L(z, 2)}\\).</p><p>\\(P(Z &gt; ${L(z, 2)}) = 0{,}5 ${z >= 0 ? "-" : "+"} \\Phi(${L(Math.abs(z), 2)}) = ${L(p, 4)}\\)</p>` });
  });
  serija("normalna-med", 8, (r) => {
    const [ime, en, m, s] = r.izberi(PRIMERI), a = zaokrozi(m + (r.int(-250, 100) / 100) * s, s < 1 ? 2 : 0), b = zaokrozi(a + (r.int(30, 200) / 100) * s, s < 1 ? 2 : 0);
    const z1 = zz(a, m, s), z2 = zz(b, m, s), p = zaokrozi(Phi(z2) - Phi(z1), 4);
    const kako = z1 < 0 && z2 > 0 ? `\\(\\Phi(${L(-z1, 2)}) + \\Phi(${L(z2, 2)}) = ${L(-Phi(z1), 4)} + ${L(Phi(z2), 4)}\\)` : `\\(|\\Phi(${L(z2, 2)}) - \\Phi(${L(z1, 2)})| = |${L(Phi(z2), 4)} - (${L(Phi(z1), 4)})|\\)`;
    return stevilo({ tezavnost: 3, vrednost: p, toleranca: 0.003, besedilo: `${ime} je porazdeljena normalno, \\(N(${L(m, 2)}, ${L(s, 2)})\\) ${en}. Kolikšen delež je med ${T(a, 2)} in ${T(b, 2)} ${en}? (Na štiri decimalke.)`, rezultat: `\\(P = ${L(p, 4)}\\)`, postopek: `<p>\\(z_1 = \\frac{${L(a, 2)} - ${L(m, 2)}}{${L(s, 2)}} = ${L(z1, 2)}\\), \\(z_2 = \\frac{${L(b, 2)} - ${L(m, 2)}}{${L(s, 2)}} = ${L(z2, 2)}\\).</p><p>\\(P = \\) ${kako} \\(= ${L(p, 4)}\\)</p>` });
  });
  serija("normalna-meja", 8, (r) => {
    const [ime, en, m, s] = r.izberi(PRIMERI), d = r.izberi([5, 10, 20, 25, 30, 40]), zgoraj = r.int(0, 1);
    const z = zIz(0.5 - d / 100) * (zgoraj ? 1 : -1), x = m + z * s;
    return stevilo({ tezavnost: 3, vrednost: zaokrozi(x, 4), toleranca: Math.max(0.01 * s, 0.01), besedilo: `${ime} je porazdeljena normalno, \\(N(${L(m, 2)}, ${L(s, 2)})\\) ${en}. Določi mejo, ${zgoraj ? `nad katero je ${d} % največjih vrednosti` : `pod katero je ${d} % najmanjših vrednosti`} (na dve decimalki).`, rezultat: `\\(x = ${L(x, 2)}\\) ${en}`, postopek: `<p>Ploščina med 0 in \\(z\\): \\(0{,}5 - ${L(d / 100, 2)} = ${L(0.5 - d / 100, 2)}\\); v tabeli \\(z = ${L(Math.abs(z), 3)}\\), meja je ${zgoraj ? "desno" : "levo"} od povprečja: \\(z = ${L(z, 3)}\\).</p><p>\\(x = \\mu + z\\sigma = ${L(m, 2)} ${z < 0 ? "-" : "+"} ${L(Math.abs(z), 3)} \\cdot ${L(s, 2)} = ${L(x, 2)}\\)</p>` });
  });
  serija("z-alfa", 4, (r) => {
    const a = r.izberi([0.1, 0.05, 0.01, 0.005, 0.02]), dvo = r.int(0, 1), z = dvo ? zIz((1 - a) / 2) : zIz(0.5 - a);
    return stevilo({ tezavnost: 2, vrednost: z, toleranca: 0.011, besedilo: dvo ? `Za \\(Z \\sim N(0, 1)\\) določi \\(z_{\\alpha/2}\\), da je \\(P(-z_{\\alpha/2} &lt; Z &lt; z_{\\alpha/2}) = ${L(1 - a, 3)}\\).` : `Za \\(Z \\sim N(0, 1)\\) določi \\(z_\\alpha\\), da je \\(P(Z &gt; z_\\alpha) = ${L(a, 3)}\\).`, rezultat: `\\(z = ${L(z, 3)}\\)`, postopek: `<p>Ploščina od 0 do \\(z\\): ${dvo ? `\\(\\frac{${L(1 - a, 3)}}{2} = ${L((1 - a) / 2, 4)}\\)` : `\\(0{,}5 - ${L(a, 3)} = ${L(0.5 - a, 3)}\\)`}. Iz tabele (najbližja vrednost): \\(z = ${L(z, 3)}\\).</p>` });
  });
  serija("binom-normal", 7, (r) => {
    const n = r.izberi([100, 200, 300, 400, 500, 1000, 2000]), p = r.int(20, 90) / 100, mu = n * p, s = Math.sqrt(n * p * (1 - p));
    if (n * p * (1 - p) <= 9) return null;
    const k = Math.round(mu + (r.int(-200, 200) / 100) * s), vsaj = r.int(0, 1), z = zz(k, mu, s), P = vsaj ? desno(z) : levo(z);
    return stevilo({ tezavnost: 3, vrednost: P, toleranca: 0.004, besedilo: `Izdelek je dober z verjetnostjo ${T(p, 2)}. Oceni verjetnost, da je med ${n} izdelki ${vsaj ? `vsaj ${k}` : `največ ${k}`} dobrih (normalna aproksimacija, na štiri decimalke).`, rezultat: `\\(P \\approx ${L(P, 4)}\\)`, postopek: `<p>\\(npq = ${L(n * p * (1 - p), 2)} &gt; 9\\): \\(X \\approx N(${L(mu, 2)};\\ ${L(s, 3)})\\).</p><p>\\(z = \\frac{${k} - ${L(mu, 2)}}{${L(s, 3)}} = ${L(z, 2)}\\); \\(P = 0{,}5 ${(vsaj ? -1 : 1) * Math.sign(z || 1) > 0 ? "+" : "-"} \\Phi(${L(Math.abs(z), 2)}) = ${L(P, 4)}\\)</p>` });
  });
  serija("reklamacije", 4, (r) => {
    const [ime, en, m, s] = r.izberi(PRIMERI.slice(0, 6)), N = r.izberi([500, 1000, 2000, 5000]), x = zaokrozi(m - (r.int(50, 200) / 100) * s, 0), z = zz(x, m, s), p = levo(z), st = N * p;
    return stevilo({ tezavnost: 3, vrednost: zaokrozi(st, 1), toleranca: Math.max(N * 0.003, 1), besedilo: `${ime} je \\(N(${L(m, 2)}, ${L(s, 2)})\\) ${en}. Koliko od ${N} enot pričakujemo z vrednostjo pod ${T(x, 2)} ${en}?`, rezultat: `približno ${T(st, 0)}`, postopek: `<p>\\(z = ${L(z, 2)}\\), \\(P(X &lt; ${L(x, 2)}) = 0{,}5 - ${L(-Phi(z), 4)} = ${L(p, 4)}\\).</p><p>Pričakovano število: \\(${N} \\cdot ${L(p, 4)} = ${L(st, 1)}\\)</p>` });
  });
}
