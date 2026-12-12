// Statistika 10: linearna regresija (b̂, â, napoved, determinacijski koeficient D,
// standardna napaka sε, test za naklon).
import { stevilo, izbira, L, zaokrozi } from "../lib.mjs";
import { tKrit } from "../statistika-lib.mjs";
import { par, tabelaXY } from "../statistika-par.mjs";

const sums = (d) => `\\(n = ${d.n}\\), \\(\\bar x = ${L(d.mx, 3)}\\), \\(\\bar y = ${L(d.my, 3)}\\), \\(S_{xx} = ${L(d.Sxx, 2)}\\), \\(S_{yy} = ${L(d.Syy, 2)}\\), \\(S_{xy} = ${L(d.Sxy, 2)}\\)`;
const ok = (d) => Math.abs(d.r) >= 0.3 && Math.abs(d.r) < 0.999;

export default function ({ serija }) {
  serija("naklon", 9, (r) => {
    const d = par(r, r.int(8, 25));
    if (!ok(d)) return null;
    return stevilo({ tezavnost: 2, vrednost: zaokrozi(d.b, 4), toleranca: Math.max(Math.abs(d.b) * 0.005, 0.002), besedilo: `Za odvisnost ${d.iy} od ${d.ix} poznamo: ${sums(d)}. Izračunaj regresijski koeficient \\(\\hat b\\) (na tri decimalke).`, rezultat: `\\(\\hat b = ${L(d.b, 3)}\\)`, postopek: `<p>\\(\\hat b = \\frac{S_{xy}}{S_{xx}} = \\frac{${L(d.Sxy, 2)}}{${L(d.Sxx, 2)}} = ${L(d.b, 3)}\\)</p><p>Ko se ${d.ix} poveča za 1, se ${d.iy} v povprečju ${d.b > 0 ? "poveča" : "zmanjša"} za ${L(Math.abs(d.b), 3)}.</p>` });
  });
  serija("premica", 10, (r) => {
    const d = par(r, r.int(5, 7));
    if (!ok(d)) return null;
    return stevilo({ tezavnost: 3, vrednost: zaokrozi(d.a, 3), toleranca: Math.max(Math.abs(d.a) * 0.005, 0.02), besedilo: `<p>Določi regresijsko premico \\(\\hat y = \\hat a + \\hat b x\\). Koliko je \\(\\hat a\\) (na dve decimalki)?</p>${tabelaXY(d)}`, rezultat: `\\(\\hat y = ${L(d.a, 2)} ${d.b < 0 ? "-" : "+"} ${L(Math.abs(d.b), 3)}x\\)`, postopek: `<p>\\(\\bar x = ${L(d.mx, 3)}\\), \\(\\bar y = ${L(d.my, 3)}\\), \\(S_{xx} = ${L(d.Sxx, 3)}\\), \\(S_{xy} = ${L(d.Sxy, 3)}\\).</p><p>\\(\\hat b = \\frac{${L(d.Sxy, 3)}}{${L(d.Sxx, 3)}} = ${L(d.b, 4)}\\); \\(\\hat a = \\bar y - \\hat b\\bar x = ${L(d.my, 3)} - (${L(d.b, 4)}) \\cdot ${L(d.mx, 3)} = ${L(d.a, 2)}\\).</p>` });
  });
  serija("napoved", 10, (r) => {
    const d = par(r, r.int(8, 25));
    if (!ok(d)) return null;
    const x0 = r.int(Math.min(...d.x), Math.max(...d.x)), y0 = d.a + d.b * x0;
    return stevilo({ tezavnost: 2, vrednost: zaokrozi(y0, 3), toleranca: Math.max(Math.abs(y0) * 0.005, 0.05), besedilo: `Za odvisnost ${d.iy} od ${d.ix} poznamo: ${sums(d)}. Napovej vrednost ${d.iy} pri \\(x = ${x0}\\) (na dve decimalki).`, rezultat: `\\(\\hat y(${x0}) = ${L(y0, 2)}\\)`, postopek: `<p>\\(\\hat b = \\frac{${L(d.Sxy, 2)}}{${L(d.Sxx, 2)}} = ${L(d.b, 4)}\\), \\(\\hat a = ${L(d.my, 3)} - (${L(d.b, 4)}) \\cdot ${L(d.mx, 3)} = ${L(d.a, 3)}\\).</p><p>\\(\\hat y = ${L(d.a, 3)} ${d.b < 0 ? "-" : "+"} ${L(Math.abs(d.b), 4)} \\cdot ${x0} = ${L(y0, 2)}\\)</p>` });
  });
  serija("determinacija", 9, (r) => {
    const d = par(r, r.int(8, 25));
    if (!ok(d)) return null;
    const n = d.n, se2 = (d.Syy - d.b * d.Sxy) / (n - 2), sy2 = d.Syy / (n - 1), D = 1 - se2 / sy2;
    return stevilo({ tezavnost: 3, vrednost: zaokrozi(D, 4), toleranca: 0.004, besedilo: `Za odvisnost ${d.iy} od ${d.ix} poznamo: ${sums(d)}. Izračunaj determinacijski koeficient \\(D = 1 - \\frac{s_\\varepsilon^2}{s_y^2}\\) (na tri decimalke).`, rezultat: `\\(D = ${L(D, 3)}\\)`, postopek: `<p>\\(\\hat b = ${L(d.b, 4)}\\); \\(s_\\varepsilon^2 = \\frac{S_{yy} - \\hat b S_{xy}}{n - 2} = \\frac{${L(d.Syy, 2)} - ${L(d.b, 4)} \\cdot ${L(d.Sxy, 2)}}{${n - 2}} = ${L(se2, 3)}\\).</p><p>\\(s_y^2 = \\frac{S_{yy}}{n-1} = ${L(sy2, 3)}\\).</p><p>\\(D = 1 - \\frac{${L(se2, 3)}}{${L(sy2, 3)}} = ${L(D, 3)}\\): model pojasni ${L(D * 100, 1)} % variance ${d.iy}.</p>` });
  });
  serija("s-epsilon", 7, (r) => {
    const d = par(r, r.int(8, 25));
    if (!ok(d)) return null;
    const se = Math.sqrt((d.Syy - d.b * d.Sxy) / (d.n - 2));
    return stevilo({ tezavnost: 3, vrednost: zaokrozi(se, 4), toleranca: Math.max(se * 0.005, 0.002), besedilo: `Za odvisnost ${d.iy} od ${d.ix} poznamo: ${sums(d)}. Izračunaj standardno napako regresije \\(s_\\varepsilon\\) (na tri decimalke).`, rezultat: `\\(s_\\varepsilon = ${L(se, 3)}\\)`, postopek: `<p>\\(\\hat b = ${L(d.b, 4)}\\).</p><p>\\(s_\\varepsilon = \\sqrt{\\frac{S_{yy} - \\hat b S_{xy}}{n-2}} = \\sqrt{\\frac{${L(d.Syy, 2)} - ${L(d.b, 4)} \\cdot ${L(d.Sxy, 2)}}{${d.n - 2}}} = ${L(se, 3)}\\)</p>` });
  });
  serija("t-naklon", 8, (r) => {
    const d = par(r, r.int(6, 20), 1.6);
    if (Math.abs(d.r) < 0.1 || Math.abs(d.r) > 0.999) return null;
    const se = Math.sqrt((d.Syy - d.b * d.Sxy) / (d.n - 2)), sb = se / Math.sqrt(d.Sxx), t = d.b / sb, k = tKrit(0.025, d.n - 2), zav = Math.abs(t) >= k;
    return stevilo({ tezavnost: 3, vrednost: zaokrozi(t, 3), toleranca: 0.02, besedilo: `Za odvisnost ${d.iy} od ${d.ix} poznamo: ${sums(d)}. Preveri \\(H_0: b = 0\\) pri \\(\\alpha = 0{,}05\\). Koliko je testna statistika \\(t\\) (na dve decimalki)?`, rezultat: `\\(t = ${L(t, 2)}\\); \\(H_0\\) ${zav ? "zavrnemo" : "ne zavrnemo"}`, postopek: `<p>\\(\\hat b = ${L(d.b, 4)}\\), \\(s_\\varepsilon = ${L(se, 4)}\\), \\(s_{\\hat b} = \\frac{s_\\varepsilon}{\\sqrt{S_{xx}}} = ${L(sb, 4)}\\).</p><p>\\(t = \\frac{\\hat b}{s_{\\hat b}} = ${L(t, 2)}\\), \\(t_{0{,}025}(${d.n - 2}) = ${L(k, 3)}\\).</p><p>\\(|t| ${zav ? "\\ge" : "&lt;"} ${L(k, 3)}\\), zato ${zav ? "\\(H_0\\) zavrnemo: naklon je statistično značilen" : "\\(H_0\\) ne zavrnemo"}.</p>` });
  });
  serija("izbira-pojmi", 6, (r) => {
    const V = [
      ["Kaj pomeni b̂ = −2,4 v modelu cena = â + b̂·starost?", "Z vsakim letom starosti se cena v povprečju zmanjša za 2,4 enote.", ["Cena je 2,4-krat manjša.", "Pri starosti 0 je cena −2,4.", "Korelacija je −2,4."], "Naklon pove povprečno spremembo \\(y\\), ko se \\(x\\) poveča za 1."],
      ["Kaj meri determinacijski koeficient D?", "Delež variance y, pojasnjen z linearnim modelom.", ["Naklon premice.", "Povprečno napako napovedi v enotah y.", "Verjetnost, da je model pravilen."], "\\(D\\) je med 0 in 1; pri enostavni regresiji je \\(D \\approx r^2\\)."],
      ["Kakšen je predznak b̂ v primerjavi z r?", "Vedno enak.", ["Vedno nasproten.", "Neodvisen.", "Odvisen od n."], "Oba imata v števcu \\(S_{xy}\\), imenovalca pa sta pozitivna."],
      ["Zakaj je napoved zunaj razpona x tvegana (ekstrapolacija)?", "Ne vemo, ali linearna zveza velja tudi tam.", ["Ker je tam b̂ = 0.", "Ker je D tam negativen.", "Napoved je tam vedno natančnejša."], "Model je ocenjen le na opazovanem razponu \\(x\\)."],
      ["Skozi katero točko vedno gre regresijska premica?", "(x̄, ȳ)", ["(0, 0)", "(0, ȳ)", "(x̄, 0)"], "Iz \\(\\hat a = \\bar y - \\hat b\\bar x\\) sledi \\(\\hat y(\\bar x) = \\bar y\\)."],
      ["Koliko prostostnih stopenj ima t pri testu za naklon?", "n − 2", ["n − 1", "n", "1"], "Ocenimo dva parametra (\\(a\\) in \\(b\\))."],
    ];
    const [b, p, n, raz] = r.izberi(V);
    return izbira({ r, tezavnost: 1, besedilo: b, pravilna: p, napacne: n, postopek: `<p>${raz}</p>` });
  });
}
