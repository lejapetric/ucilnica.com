// Statistika 9: korelacija (Pearsonov r iz vsot in iz podatkov, test t, Fisherjeva transformacija,
// Spearmanov koeficient in test s tabelo, interpretacija).
import { stevilo, izbira, L, zaokrozi } from "../lib.mjs";
import { tKrit, zZaupanje, SPEARMAN } from "../statistika-lib.mjs";
import { par, tabelaXY } from "../statistika-par.mjs";

const rangi = (a) => {
  const s = [...a].sort((p, q) => p - q);
  return a.map((v) => { const i = s.indexOf(v), j = s.lastIndexOf(v); return (i + j) / 2 + 1; });
};
const opis = (r) => { const a = Math.abs(r); return `${a < 0.3 ? "šibka" : a < 0.7 ? "srednje močna" : "močna"} ${r > 0 ? "pozitivna" : "negativna"}`; };

export default function ({ serija }) {
  serija("r-iz-vsot", 10, (r) => {
    const d = par(r, r.int(8, 30));
    if (Math.abs(d.r) < 0.15) return null;
    return stevilo({ tezavnost: 2, vrednost: zaokrozi(d.r, 3), toleranca: 0.004, besedilo: `Za \\(n = ${d.n}\\) parov (${d.ix}, ${d.iy}) smo izračunali \\(S_{xx} = ${L(d.Sxx, 2)}\\), \\(S_{yy} = ${L(d.Syy, 2)}\\), \\(S_{xy} = ${L(d.Sxy, 2)}\\). Izračunaj Pearsonov koeficient korelacije (na tri decimalke).`, rezultat: `\\(r = ${L(d.r, 3)}\\)`, postopek: `<p>\\(r = \\frac{S_{xy}}{\\sqrt{S_{xx}S_{yy}}} = \\frac{${L(d.Sxy, 2)}}{\\sqrt{${L(d.Sxx, 2)} \\cdot ${L(d.Syy, 2)}}} = ${L(d.r, 3)}\\)</p><p>To je ${opis(d.r)} linearna povezanost.</p>` });
  });
  serija("r-iz-podatkov", 10, (r) => {
    const d = par(r, r.int(5, 7));
    if (Math.abs(d.r) < 0.15) return null;
    return stevilo({ tezavnost: 3, vrednost: zaokrozi(d.r, 3), toleranca: 0.004, besedilo: `<p>Izračunaj Pearsonov koeficient korelacije (na tri decimalke).</p>${tabelaXY(d)}`, rezultat: `\\(r = ${L(d.r, 3)}\\)`, postopek: `<p>\\(\\bar x = ${L(d.mx, 3)}\\), \\(\\bar y = ${L(d.my, 3)}\\).</p><p>\\(S_{xx} = \\sum(x - \\bar x)^2 = ${L(d.Sxx, 3)}\\), \\(S_{yy} = ${L(d.Syy, 3)}\\), \\(S_{xy} = \\sum(x - \\bar x)(y - \\bar y) = ${L(d.Sxy, 3)}\\).</p><p>\\(r = \\frac{${L(d.Sxy, 3)}}{\\sqrt{${L(d.Sxx, 3)} \\cdot ${L(d.Syy, 3)}}} = ${L(d.r, 3)}\\)</p>` });
  });
  serija("t-test-r", 10, (r) => {
    const n = r.int(6, 30), rr = (r.int(15, 95) / 100) * (r.int(0, 3) ? 1 : -1), alfa = r.izberi([0.05, 0.01]);
    const t = (rr * Math.sqrt(n - 2)) / Math.sqrt(1 - rr * rr), k = tKrit(alfa / 2, n - 2), zavrni = Math.abs(t) >= k;
    return stevilo({ tezavnost: 3, vrednost: zaokrozi(t, 3), toleranca: 0.02, besedilo: `Na vzorcu \\(n = ${n}\\) smo dobili \\(r = ${L(rr, 2)}\\). Izračunaj testno statistiko za \\(H_0: \\rho = 0\\) proti \\(H_1: \\rho \\neq 0\\) (na dve decimalki) in se odloči pri \\(\\alpha = ${L(alfa, 2)}\\).`, rezultat: `\\(t = ${L(t, 2)}\\); \\(H_0\\) ${zavrni ? "zavrnemo" : "ne zavrnemo"}`, postopek: `<p>\\(t = \\frac{r\\sqrt{n-2}}{\\sqrt{1-r^2}} = \\frac{${L(rr, 2)}\\sqrt{${n - 2}}}{\\sqrt{1 - ${L(rr, 2)}^2}} = ${L(t, 2)}\\), \\(df = ${n - 2}\\).</p><p>\\(t_{${L(alfa / 2, 3)}}(${n - 2}) = ${L(k, 3)}\\); \\(|t| ${zavrni ? "\\ge" : "&lt;"} ${L(k, 3)}\\), zato ${zavrni ? "\\(H_0\\) zavrnemo: korelacija je statistično značilna" : "\\(H_0\\) ne zavrnemo"}.</p>` });
  });
  serija("fisher-ci", 8, (r) => {
    const n = r.int(15, 120), rr = r.int(30, 92) / 100, g = r.izberi([0.9, 0.95, 0.99]), z = zZaupanje(g), k = (2 * z) / Math.sqrt(n - 3);
    const sp = (1 + rr - (1 - rr) * Math.exp(k)) / (1 + rr + (1 - rr) * Math.exp(k)), zg = (1 + rr - (1 - rr) * Math.exp(-k)) / (1 + rr + (1 - rr) * Math.exp(-k)), kaj = r.int(0, 1);
    return stevilo({ tezavnost: 3, vrednost: zaokrozi(kaj ? zg : sp, 3), toleranca: 0.004, besedilo: `Na vzorcu \\(n = ${n}\\) je \\(r = ${L(rr, 2)}\\). Izračunaj ${kaj ? "zgornjo" : "spodnjo"} mejo ${L(g * 100, 0)} % intervala zaupanja za \\(\\rho\\) (Fisherjeva transformacija, na tri decimalke).`, rezultat: `\\(\\rho_${kaj ? "+" : "-"} = ${L(kaj ? zg : sp, 3)}\\)`, postopek: `<p>\\(k = \\frac{2z_{\\alpha/2}}{\\sqrt{n-3}} = \\frac{2 \\cdot ${L(z, 3)}}{\\sqrt{${n - 3}}} = ${L(k, 4)}\\).</p><p>\\(\\rho_- = \\frac{1+r-(1-r)e^{k}}{1+r+(1-r)e^{k}} = ${L(sp, 3)}\\), \\(\\rho_+ = \\frac{1+r-(1-r)e^{-k}}{1+r+(1-r)e^{-k}} = ${L(zg, 3)}\\).</p><p>Interval: \\([${L(sp, 3)};\\ ${L(zg, 3)}]\\).</p>` });
  });
  serija("fisher-test", 4, (r) => {
    const n = r.int(20, 150), rr = r.int(30, 92) / 100, r0 = r.izberi([0.3, 0.4, 0.5, 0.6, 0.7]);
    if (Math.abs(rr - r0) < 0.05) return null;
    const z = (Math.sqrt(n - 3) / 2) * Math.log(((1 + rr) * (1 - r0)) / ((1 - rr) * (1 + r0)));
    return stevilo({ tezavnost: 3, vrednost: zaokrozi(z, 3), toleranca: 0.02, besedilo: `Na vzorcu \\(n = ${n}\\) je \\(r = ${L(rr, 2)}\\). Izračunaj testno statistiko za \\(H_0: \\rho = ${L(r0, 1)}\\) (Fisherjeva transformacija, na dve decimalki).`, rezultat: `\\(z = ${L(z, 2)}\\)`, postopek: `<p>\\(z = \\frac{\\sqrt{n-3}}{2}\\ln\\frac{(1+r)(1-\\rho_0)}{(1-r)(1+\\rho_0)} = \\frac{\\sqrt{${n - 3}}}{2}\\ln\\frac{${L(1 + rr, 2)} \\cdot ${L(1 - r0, 1)}}{${L(1 - rr, 2)} \\cdot ${L(1 + r0, 1)}} = ${L(z, 2)}\\)</p><p>Primerjamo z \\(z_{\\alpha/2}\\) (npr. 1,96 pri \\(\\alpha = 0{,}05\\)).</p>` });
  });
  serija("spearman", 8, (r) => {
    const n = r.int(6, 10), a = r.premesaj([...Array(n)].map((_, i) => i + 1)), b = a.map((v) => Math.min(n, Math.max(1, v + r.int(-2, 2))));
    const v = rangi(a), w = rangi(b), d2 = v.reduce((s, x, i) => s + (x - w[i]) ** 2, 0), rs = 1 - (6 * d2) / (n * (n * n - 1));
    const ocA = a.map((x) => 10 - x + 1), ocB = b.map((x) => 10 - x + 1);
    return stevilo({ tezavnost: 3, vrednost: zaokrozi(rs, 3), toleranca: 0.004, besedilo: `<p>Dva ocenjevalca sta ocenila ${n} izdelkov (večja ocena je boljša). Izračunaj Spearmanov koeficient \\(r_S\\) (na tri decimalke).</p><table class="st-stat-tabela"><tr><th>Ocenjevalec A</th>${ocA.map((x) => `<td>${x}</td>`).join("")}</tr><tr><th>Ocenjevalec B</th>${ocB.map((x) => `<td>${x}</td>`).join("")}</tr></table>`, rezultat: `\\(r_S = ${L(rs, 3)}\\)`, postopek: `<p>Rangi A: ${rangi(ocA).map((x) => L(x, 1)).join("; ")}; rangi B: ${rangi(ocB).map((x) => L(x, 1)).join("; ")} (vezane vrednosti dobijo povprečni rang).</p><p>\\(\\sum d_i^2 = ${L(d2, 2)}\\).</p><p>\\(r_S = 1 - \\frac{6 \\cdot ${L(d2, 2)}}{${n}(${n}^2 - 1)} = ${L(rs, 3)}\\)</p>` });
  });
  serija("spearman-test", 6, (r) => {
    const n = r.int(6, 15), rs = r.int(40, 95) / 100, eno = r.int(0, 1), al = r.izberi([0.05, 0.01]);
    const k = SPEARMAN[n][(eno ? 2 : 0) + (al === 0.01 ? 1 : 0)];
    if (k == null) return null;
    const zav = rs >= k;
    return izbira({ r, tezavnost: 2, besedilo: `Pri \\(n = ${n}\\) parih smo dobili \\(r_S = ${L(rs, 2)}\\). Ali pri \\(\\alpha = ${L(al, 2)}\\) (${eno ? "enostranski test, pozitivna povezanost" : "dvostranski test"}) potrdimo monotono povezanost?`, pravilna: zav ? "Da, H₀ zavrnemo." : "Ne, H₀ ne zavrnemo.", napacne: [zav ? "Ne, H₀ ne zavrnemo." : "Da, H₀ zavrnemo."], postopek: `<p>Kritična vrednost iz tabele Spearmanovega koeficienta (\\(n = ${n}\\), ${eno ? "enostransko" : "dvostransko"}, \\(\\alpha = ${L(al, 2)}\\)): \\(${L(k, 3)}\\).</p><p>\\(r_S = ${L(rs, 2)} ${zav ? "\\ge" : "&lt;"} ${L(k, 3)}\\), zato ${zav ? "\\(H_0\\) zavrnemo" : "\\(H_0\\) ne zavrnemo"}.</p>` });
  });
  serija("izbira-pojmi", 6, (r) => {
    const V = [
      ["Kaj pomeni r = −0,92?", "Močna negativna linearna povezanost.", ["Šibka negativna povezanost.", "Močna pozitivna povezanost.", "Ni povezanosti."], "Predznak pove smer, absolutna vrednost blizu 1 pa moč."],
      ["Kaj pomeni r = 0?", "Ni linearne povezanosti (nelinearna je lahko).", ["Spremenljivki sta zagotovo neodvisni.", "Popolna povezanost.", "Napaka v izračunu."], "Pearsonov \\(r\\) meri le linearno povezanost; parabola ima lahko \\(r = 0\\)."],
      ["Koliko prostostnih stopenj ima t pri testu za ρ = 0?", "n − 2", ["n − 1", "n", "n − 3"], "Ocenimo dva parametra premice, zato \\(df = n - 2\\)."],
      ["Kdaj uporabimo Spearmanov koeficient namesto Pearsonovega?", "Pri ranžirnih (ordinalnih) podatkih ali nelinearni monotoni povezanosti.", ["Pri nominalnih spremenljivkah.", "Kadar je n > 100.", "Vedno, ko je r negativen."], "Spearman deluje na rangih in meri monotono povezanost."],
      ["Za kaj uporabimo Fisherjevo transformacijo?", "Za interval zaupanja za ρ in test ρ = ρ₀ ≠ 0.", ["Za test ρ = 0 pri majhnem n.", "Za izračun Spearmanovega koeficienta.", "Za kontingenčne tabele."], "Transformirani koeficient je približno normalno porazdeljen s standardnim odklonom \\(1/\\sqrt{n-3}\\)."],
      ["Ali visoka korelacija dokazuje vzročnost?", "Ne, povezanost še ne pomeni vzročnosti.", ["Da, če je r > 0,9.", "Da, če je test značilen.", "Da, pri pozitivni korelaciji."], "Lahko obstaja tretja spremenljivka ali pa je povezava naključna."],
    ];
    const [b, p, n, raz] = r.izberi(V);
    return izbira({ r, tezavnost: 1, besedilo: b, pravilna: p, napacne: n, postopek: `<p>${raz}</p>` });
  });
}
