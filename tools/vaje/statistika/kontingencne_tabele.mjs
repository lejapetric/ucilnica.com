// Statistika 8: kontingenčne tabele (2 × 2): pričakovane frekvence, χ², odločitev,
// kontingenčni koeficient C in C_nor, manjkajoče robne vsote.
import { stevilo, izbira, T, L, zaokrozi } from "../lib.mjs";
import { CHI1 } from "../statistika-lib.mjs";

const TEME = [
  ["Spol", ["moški", "ženske"], "Kadi", ["da", "ne"]],
  ["Vrsta šole", ["gimnazija", "strokovna"], "Nadaljuje študij", ["da", "ne"]],
  ["Kraj bivanja", ["mesto", "podeželje"], "Ima avto", ["da", "ne"]],
  ["Spol", ["moški", "ženske"], "Športno aktiven", ["da", "ne"]],
  ["Starost", ["do 40 let", "nad 40 let"], "Uporablja spletno banko", ["da", "ne"]],
  ["Zdravilo", ["novo", "placebo"], "Izboljšanje", ["da", "ne"]],
];

function tabela(r) {
  const [a1, [v1, v2], b1, [s1, s2]] = r.izberi(TEME);
  const f = [[r.int(8, 70), r.int(8, 70)], [r.int(8, 70), r.int(8, 70)]];
  const v = [f[0][0] + f[0][1], f[1][0] + f[1][1]], s = [f[0][0] + f[1][0], f[0][1] + f[1][1]], n = v[0] + v[1];
  const chi = (n * (f[0][0] * f[1][1] - f[0][1] * f[1][0]) ** 2) / (v[0] * v[1] * s[0] * s[1]);
  const html = `<table class="st-stat-tabela"><tr><th>${a1} \\ ${b1}</th><th>${s1}</th><th>${s2}</th><th>skupaj</th></tr><tr><th>${v1}</th><td>${f[0][0]}</td><td>${f[0][1]}</td><td>${v[0]}</td></tr><tr><th>${v2}</th><td>${f[1][0]}</td><td>${f[1][1]}</td><td>${v[1]}</td></tr><tr><th>skupaj</th><td>${s[0]}</td><td>${s[1]}</td><td>${n}</td></tr></table>`;
  return { f, v, s, n, chi, html, a1, b1, v1, s1 };
}
const chiPost = ({ f, v, s, n, chi }) => `<p>\\(\\chi^2 = \\frac{n(f_{11}f_{22} - f_{12}f_{21})^2}{f_{1\\bullet} f_{2\\bullet} f_{\\bullet1} f_{\\bullet2}} = \\frac{${n}(${f[0][0]} \\cdot ${f[1][1]} - ${f[0][1]} \\cdot ${f[1][0]})^2}{${v[0]} \\cdot ${v[1]} \\cdot ${s[0]} \\cdot ${s[1]}} = ${L(chi, 3)}\\)</p>`;

export default function ({ serija }) {
  serija("pricakovana", 12, (r) => {
    const t = tabela(r), i = r.int(0, 1), j = r.int(0, 1), e = (t.v[i] * t.s[j]) / t.n;
    return stevilo({ tezavnost: 1, vrednost: zaokrozi(e, 2), toleranca: 0.01, besedilo: `<p>Dana je kontingenčna tabela:</p>${t.html}<p>Izračunaj pričakovano frekvenco v celici (vrstica ${i + 1}, stolpec ${j + 1}) ob predpostavki neodvisnosti (na dve decimalki).</p>`, rezultat: `\\(f'_{${i + 1}${j + 1}} = ${L(e, 2)}\\)`, postopek: `<p>\\(f' = \\frac{\\text{vsota vrstice} \\cdot \\text{vsota stolpca}}{n} = \\frac{${t.v[i]} \\cdot ${t.s[j]}}{${t.n}} = ${L(e, 2)}\\)</p>` });
  });
  serija("hi-kvadrat", 14, (r) => {
    const t = tabela(r);
    return stevilo({ tezavnost: 2, vrednost: zaokrozi(t.chi, 3), toleranca: Math.max(0.01 * t.chi, 0.01), besedilo: `<p>Dana je kontingenčna tabela:</p>${t.html}<p>Izračunaj \\(\\chi^2\\) (na dve decimalki).</p>`, rezultat: `\\(\\chi^2 = ${L(t.chi, 2)}\\)`, postopek: `${chiPost(t)}<p>Enako dobimo z \\(\\sum \\frac{(f - f')^2}{f'}\\) po vseh štirih celicah.</p>` });
  });
  serija("odlocitev", 12, (r) => {
    const t = tabela(r), alfa = r.izberi([0.05, 0.01, 0.1]), k = CHI1[alfa], zavrni = t.chi > k;
    return izbira({ r, tezavnost: 2, besedilo: `<p>Ali sta spremenljivki <em>${t.a1}</em> in <em>${t.b1}</em> povezani? Preveri pri \\(\\alpha = ${L(alfa, 2)}\\).</p>${t.html}`, pravilna: zavrni ? "Da, H₀ (neodvisnost) zavrnemo." : "Ne, H₀ (neodvisnost) ne zavrnemo.", napacne: [zavrni ? "Ne, H₀ (neodvisnost) ne zavrnemo." : "Da, H₀ (neodvisnost) zavrnemo."], postopek: `${chiPost(t)}<p>Tabela 2 × 2 ima \\(df = (2-1)(2-1) = 1\\); \\(\\chi^2_{${L(alfa, 2)}}(1) = ${L(k, 3)}\\).</p><p>\\(${L(t.chi, 3)} ${zavrni ? "&gt;" : "\\le"} ${L(k, 3)}\\), zato ${zavrni ? "\\(H_0\\) zavrnemo: spremenljivki sta povezani" : "\\(H_0\\) ne zavrnemo: povezanosti ne moremo potrditi"}.</p>` });
  });
  serija("c-nor", 12, (r) => {
    const t = tabela(r), C = Math.sqrt(t.chi / (t.chi + t.n)), Cn = C * Math.SQRT2, kaj = r.int(0, 1);
    if (Cn < 0.05) return null;
    return stevilo({ tezavnost: 3, vrednost: zaokrozi(kaj ? Cn : C, 3), toleranca: 0.004, besedilo: `<p>Za tabelo</p>${t.html}<p>izračunaj ${kaj ? "normirani kontingenčni koeficient \\(C_{nor}\\)" : "kontingenčni koeficient \\(C\\)"} (na tri decimalke).</p>`, rezultat: kaj ? `\\(C_{nor} = ${L(Cn, 3)}\\)` : `\\(C = ${L(C, 3)}\\)`, postopek: `${chiPost(t)}<p>\\(C = \\sqrt{\\frac{\\chi^2}{\\chi^2 + n}} = \\sqrt{\\frac{${L(t.chi, 3)}}{${L(t.chi, 3)} + ${t.n}}} = ${L(C, 3)}\\)</p><p>\\(C_{nor} = C\\sqrt2 = ${L(Cn, 3)}\\) → ${Cn < 0.2 ? "šibka" : Cn <= 0.5 ? "srednja" : "močna"} povezanost.</p>` });
  });
  serija("chi-iz-c", 4, (r) => {
    const n = r.int(80, 400), Cn = r.int(10, 60) / 100, C = Cn / Math.SQRT2, chi = (n * C * C) / (1 - C * C);
    return stevilo({ tezavnost: 3, vrednost: zaokrozi(chi, 3), toleranca: 0.02, besedilo: `Pri anketi ${n} ljudi je normirani kontingenčni koeficient tabele 2 × 2 enak \\(C_{nor} = ${L(Cn, 2)}\\). Koliko je bil \\(\\chi^2\\) (na dve decimalki)?`, rezultat: `\\(\\chi^2 = ${L(chi, 2)}\\)`, postopek: `<p>\\(C = \\frac{C_{nor}}{\\sqrt2} = ${L(C, 4)}\\), \\(C^2 = ${L(C * C, 4)}\\).</p><p>Iz \\(C^2 = \\frac{\\chi^2}{\\chi^2 + n}\\) sledi \\(\\chi^2 = \\frac{nC^2}{1 - C^2} = \\frac{${n} \\cdot ${L(C * C, 4)}}{${L(1 - C * C, 4)}} = ${L(chi, 2)}\\).</p>` });
  });
  serija("izbira-pojmi", 6, (r) => {
    const V = [
      ["Koliko prostostnih stopenj ima χ² pri tabeli 2 × 2?", "1", ["2", "3", "4"], "\\(df = (v-1)(s-1) = 1 \\cdot 1 = 1\\)."],
      ["Koliko prostostnih stopenj ima χ² pri tabeli 3 × 4?", "6", ["12", "7", "5"], "\\(df = (3-1)(4-1) = 6\\)."],
      ["Kaj trdi ničelna domneva pri χ² testu?", "Spremenljivki sta neodvisni.", ["Spremenljivki sta povezani.", "Vse frekvence so enake.", "Povprečji sta enaki."], "Pod \\(H_0\\) izračunamo pričakovane frekvence \\(f' = f_{i\\bullet}f_{\\bullet j}/n\\)."],
      ["Kaj pomeni χ² = 0?", "Opažene frekvence so enake pričakovanim (popolna neodvisnost).", ["Popolna povezanost.", "Napaka v izračunu, χ² ne more biti 0.", "Negativna povezanost."], "\\(\\chi^2\\) meri odstopanje od neodvisnosti; 0 pomeni nobenega odstopanja."],
      ["Zakaj kontingenčni koeficient C pri tabeli 2 × 2 normiramo (C√2)?", "Ker je največja vrednost C le 1/√2 ≈ 0,707.", ["Ker je C lahko negativen.", "Ker je C lahko večji od 1.", "Ker χ² nima enot."], "Normiranje razširi razpon na [0, 1], da lažje ocenimo moč povezanosti."],
      ["Ali lahko χ² test pokaže smer povezanosti?", "Ne, pove le, ali povezanost obstaja.", ["Da, pozitiven χ² pomeni pozitivno povezanost.", "Da, če je tabela 2 × 2.", "Samo pri α = 0,01."], "\\(\\chi^2 \\ge 0\\); smer razberemo iz primerjave deležev v tabeli."],
    ];
    const [b, p, n, raz] = r.izberi(V);
    return izbira({ r, tezavnost: 1, besedilo: b, pravilna: p, napacne: n, postopek: `<p>${raz}</p>` });
  });
}
