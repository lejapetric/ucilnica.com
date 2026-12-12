// Statistika 7: testiranje hipotez (z in t test za povprečje, test deleža, razlika povprečij,
// kritične vrednosti, odločitve, izbira H1, p-vrednost).
import { stevilo, izbira, T, L, zaokrozi } from "../lib.mjs";
import { zAlfa, tKrit, desno } from "../statistika-lib.mjs";

const PRIMERI = [
  ["povprečna teža zavitka", "g", 500, 12], ["povprečni čas vožnje", "minut", 30, 8], ["povprečna mesečna poraba", "€", 400, 70],
  ["povprečno število ur spanja", "ur", 7, 1.2], ["povprečna cena kosila", "€", 8, 1.5], ["povprečno število točk", "točk", 60, 12],
  ["povprečna poraba goriva", "l/100 km", 6.5, 0.9], ["povprečna dolžina žeblja", "mm", 50, 1.5],
];
const ALFE = [0.05, 0.01, 0.1];
const ZNAK = { "≠": "\\neq", ">": "&gt;", "<": "&lt;" };

// kritična vrednost in odločitev za dani test
function kriticno(stat, alfa, smer, krit) {
  const k = krit(smer === "≠" ? alfa / 2 : alfa);
  const zavrni = smer === "≠" ? Math.abs(stat) > k : smer === ">" ? stat > k : stat < -k;
  const pog = smer === "≠" ? `|${L(stat, 2)}| ${zavrni ? "&gt;" : "\\le"} ${L(k, 3)}` : smer === ">" ? `${L(stat, 2)} ${zavrni ? "&gt;" : "\\le"} ${L(k, 3)}` : `${L(stat, 2)} ${zavrni ? "&lt;" : "\\ge"} -${L(k, 3)}`;
  return { k, zavrni, pog };
}
const odl = (z) => (z ? "\\(H_0\\) zavrnemo" : "\\(H_0\\) ne zavrnemo");

export default function ({ serija }) {
  serija("z-test", 10, (r) => {
    const [ime, en, m0, s] = r.izberi(PRIMERI), n = r.izberi([36, 40, 49, 50, 64, 81, 100]), smer = r.izberi(["≠", ">", "<"]), alfa = r.izberi(ALFE);
    const x = zaokrozi(m0 + (r.int(-30, 30) / 100) * s, s < 2 ? 2 : 1), sd = zaokrozi(s * (1 + r.int(-10, 10) / 100), s < 2 ? 2 : 1);
    const se = sd / Math.sqrt(n), z = zaokrozi((x - m0) / se, 2);
    if (z === 0) return null;
    return stevilo({ tezavnost: 2, vrednost: z, toleranca: 0.02, besedilo: `Trdimo, da je ${ime} ${T(m0, 2)} ${en}. Na vzorcu ${n} enot smo dobili \\(\\bar x = ${L(x, 2)}\\), \\(s = ${L(sd, 2)}\\). Izračunaj testno statistiko za \\(H_0: \\mu = ${L(m0, 2)}\\), \\(H_1: \\mu ${ZNAK[smer]} ${L(m0, 2)}\\) (na dve decimalki).`, rezultat: `\\(z = ${L(z, 2)}\\)`, postopek: `<p>Velik vzorec, zato \\(z = \\frac{\\bar x - \\mu_0}{s/\\sqrt n} = \\frac{${L(x, 2)} - ${L(m0, 2)}}{${L(sd, 2)}/\\sqrt{${n}}} = \\frac{${L(x - m0, 2)}}{${L(se, 4)}} = ${L(z, 2)}\\).</p>` });
  });
  serija("z-odlocitev", 8, (r) => {
    const [ime, en, m0, s] = r.izberi(PRIMERI), n = r.izberi([36, 49, 64, 100, 144]), smer = r.izberi(["≠", ">", "<"]), alfa = r.izberi(ALFE);
    const x = zaokrozi(m0 + (r.int(-40, 40) / 100) * s, s < 2 ? 2 : 1), sd = s;
    const z = zaokrozi((x - m0) / (sd / Math.sqrt(n)), 2), { k, zavrni, pog } = kriticno(z, alfa, smer, (a) => zAlfa(a));
    return izbira({ r, tezavnost: 2, besedilo: `\\(H_0: \\mu = ${L(m0, 2)}\\), \\(H_1: \\mu ${ZNAK[smer]} ${L(m0, 2)}\\) (${ime}). Vzorec: \\(n = ${n}\\), \\(\\bar x = ${L(x, 2)}\\), \\(s = ${L(sd, 2)}\\) ${en}. Kakšna je odločitev pri \\(\\alpha = ${L(alfa, 2)}\\)?`, pravilna: zavrni ? "H₀ zavrnemo." : "H₀ ne zavrnemo.", napacne: [zavrni ? "H₀ ne zavrnemo." : "H₀ zavrnemo."], postopek: `<p>\\(z = \\frac{${L(x, 2)} - ${L(m0, 2)}}{${L(sd, 2)}/\\sqrt{${n}}} = ${L(z, 2)}\\).</p><p>${smer === "≠" ? "Dvostranski" : "Enostranski"} test: kritična vrednost \\(z_{${smer === "≠" ? "\\alpha/2" : "\\alpha"}} = ${L(k, 3)}\\).</p><p>\\(${pog}\\), zato ${odl(zavrni)}.</p>` });
  });
  serija("t-test", 9, (r) => {
    const [ime, en, m0, s] = r.izberi(PRIMERI), n = r.int(6, 20), smer = r.izberi(["≠", ">", "<"]), alfa = r.izberi([0.05, 0.01]);
    const x = zaokrozi(m0 + (r.int(-80, 80) / 100) * s, s < 2 ? 2 : 1), sd = zaokrozi(s * (1 + r.int(-20, 20) / 100), s < 2 ? 2 : 1);
    const t = zaokrozi((x - m0) / (sd / Math.sqrt(n)), 2);
    if (t === 0) return null;
    const { k, zavrni, pog } = kriticno(t, alfa, smer, (a) => tKrit(zaokrozi(a, 3), n - 1));
    return stevilo({ tezavnost: 3, vrednost: t, toleranca: 0.02, besedilo: `Na vzorcu ${n} enot (normalna populacija) preverjamo, ali je ${ime} ${smer === "≠" ? "različna od" : smer === ">" ? "večja od" : "manjša od"} ${T(m0, 2)} ${en}. Dobili smo \\(\\bar x = ${L(x, 2)}\\), \\(s = ${L(sd, 2)}\\). Izračunaj testno statistiko \\(t\\) (na dve decimalki) in se odloči pri \\(\\alpha = ${L(alfa, 2)}\\).`, rezultat: `\\(t = ${L(t, 2)}\\); ${odl(zavrni)}`, postopek: `<p>\\(H_0: \\mu = ${L(m0, 2)}\\), \\(H_1: \\mu ${ZNAK[smer]} ${L(m0, 2)}\\).</p><p>\\(t = \\frac{${L(x, 2)} - ${L(m0, 2)}}{${L(sd, 2)}/\\sqrt{${n}}} = ${L(t, 2)}\\), \\(df = ${n - 1}\\).</p><p>Kritična vrednost: \\(t_{${L(smer === "≠" ? alfa / 2 : alfa, 3)}}(${n - 1}) = ${L(k, 3)}\\); \\(${pog}\\), zato ${odl(zavrni)}.</p>` });
  });
  serija("delez-test", 8, (r) => {
    const n = r.izberi([100, 150, 200, 300, 400, 500]), p0 = r.izberi([0.1, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6]), k = Math.round(n * (p0 + r.int(-8, 8) / 100)), p = k / n;
    const smer = r.izberi(["≠", ">", "<"]), alfa = r.izberi(ALFE), se = Math.sqrt(p0 * (1 - p0) / n), z = zaokrozi((p - p0) / se, 2);
    if (z === 0 || k <= 0) return null;
    const { k: kr, zavrni, pog } = kriticno(z, alfa, smer, (a) => zAlfa(a));
    return stevilo({ tezavnost: 3, vrednost: z, toleranca: 0.02, besedilo: `Podjetje trdi, da je delež zadovoljnih strank ${T(p0 * 100, 0)} %. V vzorcu ${n} strank je bilo zadovoljnih ${k}. Preizkusi \\(H_0: \\pi = ${L(p0, 2)}\\) proti \\(H_1: \\pi ${ZNAK[smer]} ${L(p0, 2)}\\) pri \\(\\alpha = ${L(alfa, 2)}\\). Koliko je testna statistika (na dve decimalki)?`, rezultat: `\\(z = ${L(z, 2)}\\); ${odl(zavrni)}`, postopek: `<p>\\(p = \\frac{${k}}{${n}} = ${L(p, 4)}\\).</p><p>\\(z = \\frac{p - \\pi_0}{\\sqrt{\\pi_0(1-\\pi_0)/n}} = \\frac{${L(p, 4)} - ${L(p0, 2)}}{\\sqrt{${L(p0, 2)} \\cdot ${L(1 - p0, 2)}/${n}}} = \\frac{${L(p - p0, 4)}}{${L(se, 4)}} = ${L(z, 2)}\\).</p><p>Kritična vrednost ${L(kr, 3)}: \\(${pog}\\), zato ${odl(zavrni)}.</p>` });
  });
  serija("dva-vzorca", 7, (r) => {
    const [ime, en, m, s] = r.izberi(PRIMERI), n1 = r.izberi([40, 50, 60, 80, 100]), n2 = r.izberi([36, 45, 60, 70, 90]);
    const x1 = zaokrozi(m + (r.int(-20, 40) / 100) * s, s < 2 ? 2 : 1), x2 = zaokrozi(m + (r.int(-20, 20) / 100) * s, s < 2 ? 2 : 1);
    const s1 = zaokrozi(s * (1 + r.int(-15, 15) / 100), s < 2 ? 2 : 1), s2 = zaokrozi(s * (1 + r.int(-15, 15) / 100), s < 2 ? 2 : 1);
    const se = Math.sqrt(s1 * s1 / n1 + s2 * s2 / n2), z = zaokrozi((x1 - x2) / se, 2);
    if (z === 0) return null;
    const { k, zavrni, pog } = kriticno(z, 0.05, "≠", (a) => zAlfa(a));
    return stevilo({ tezavnost: 3, vrednost: z, toleranca: 0.02, besedilo: `Ali se ${ime} razlikuje med skupinama? A: \\(n_1 = ${n1}\\), \\(\\bar x_1 = ${L(x1, 2)}\\), \\(s_1 = ${L(s1, 2)}\\); B: \\(n_2 = ${n2}\\), \\(\\bar x_2 = ${L(x2, 2)}\\), \\(s_2 = ${L(s2, 2)}\\) (${en}). Izračunaj testno statistiko (na dve decimalki) in se odloči pri \\(\\alpha = 0{,}05\\).`, rezultat: `\\(z = ${L(z, 2)}\\); ${odl(zavrni)}`, postopek: `<p>\\(H_0: \\mu_1 = \\mu_2\\), \\(H_1: \\mu_1 \\neq \\mu_2\\).</p><p>\\(z = \\frac{\\bar x_1 - \\bar x_2}{\\sqrt{s_1^2/n_1 + s_2^2/n_2}} = \\frac{${L(x1 - x2, 2)}}{${L(se, 4)}} = ${L(z, 2)}\\).</p><p>\\(${pog}\\) (\\(z_{0{,}025} = 1{,}96\\)), zato ${odl(zavrni)}.</p>` });
  });
  serija("kriticna", 6, (r) => {
    const alfa = r.izberi([0.1, 0.05, 0.01]), smer = r.izberi(["≠", ">"]), mali = r.int(0, 1), n = r.int(5, 25);
    const a = smer === "≠" ? alfa / 2 : alfa, k = mali ? tKrit(zaokrozi(a, 3), n - 1) : zAlfa(a);
    return stevilo({ tezavnost: 2, vrednost: k, toleranca: 0.002, besedilo: `Kolikšna je kritična vrednost pri ${smer === "≠" ? "dvostranskem" : "enostranskem"} testu za povprečje pri \\(\\alpha = ${L(alfa, 2)}\\), če ${mali ? `imamo majhen vzorec \\(n = ${n}\\)` : "imamo velik vzorec"}?`, rezultat: `${L(k, 3).replace("{,}", ",")}`, postopek: `<p>${smer === "≠" ? `Dvostranski test: v vsakem repu je \\(\\alpha/2 = ${L(a, 3)}\\).` : `Enostranski test: v enem repu je \\(\\alpha = ${L(a, 3)}\\).`}</p><p>${mali ? `Iz tabele \\(t\\) pri \\(df = ${n - 1}\\): \\(t = ${L(k, 3)}\\).` : `Iz tabele normalne porazdelitve: \\(z = ${L(k, 3)}\\).`}</p>` });
  });
  serija("p-vrednost", 5, (r) => {
    const z = r.int(80, 300) / 100 * (r.int(0, 1) ? 1 : -1), dvo = r.int(0, 1), p = dvo ? zaokrozi(2 * desno(Math.abs(z)), 4) : desno(Math.abs(z));
    return stevilo({ tezavnost: 3, vrednost: p, toleranca: 0.002, besedilo: `Testna statistika je \\(z = ${L(z, 2)}\\). Izračunaj p-vrednost ${dvo ? "dvostranskega" : `enostranskega (H₁ v smeri ${z > 0 ? "večje" : "manjše"} vrednosti)`} testa (na štiri decimalke).`, rezultat: `\\(p = ${L(p, 4)}\\)`, postopek: `<p>Verjetnost v repu: \\(P(Z &gt; ${L(Math.abs(z), 2)}) = 0{,}5 - \\Phi(${L(Math.abs(z), 2)}) = ${L(desno(Math.abs(z)), 4)}\\).</p>${dvo ? `<p>Dvostranski test: \\(p = 2 \\cdot ${L(desno(Math.abs(z)), 4)} = ${L(p, 4)}\\).</p>` : ""}<p>Če je \\(p &lt; \\alpha\\), \\(H_0\\) zavrnemo.</p>` });
  });
  serija("izbira-pojmi", 7, (r) => {
    const V = [
      ["Kaj je napaka 1. vrste?", "Zavrnemo H₀, čeprav je resnična.", ["Ne zavrnemo H₀, čeprav je napačna.", "Zavrnemo H₁, čeprav je resnična.", "Izberemo napačno stopnjo značilnosti."], "Verjetnost napake 1. vrste je stopnja značilnosti \\(\\alpha\\)."],
      ["Kaj je napaka 2. vrste?", "Ne zavrnemo H₀, čeprav je napačna.", ["Zavrnemo H₀, čeprav je resnična.", "Izračunamo napačno testno statistiko.", "Izberemo enostranski namesto dvostranskega testa."], "Njena verjetnost je \\(\\beta\\); moč testa je \\(1 - \\beta\\)."],
      ["Proizvajalec trdi, da baterija zdrži vsaj 20 ur. Sumimo, da zdrži manj. Kakšna je H₁?", "μ < 20", ["μ > 20", "μ ≠ 20", "μ = 20"], "Domnevo, ki jo želimo dokazati (manj), postavimo v \\(H_1\\); enakost je vedno v \\(H_0\\)."],
      ["Preverjamo, ali stroj polni zavitke s povprečno 500 g (ne preveč in ne premalo). Kakšna je H₁?", "μ ≠ 500", ["μ > 500", "μ < 500", "μ = 500"], "Odstopanje v obe smeri pomeni dvostranski test."],
      ["Preverjamo, ali nova metoda poučevanja poveča povprečni rezultat (prej 60 točk). Kakšna je H₁?", "μ > 60", ["μ < 60", "μ ≠ 60", "μ = 60"], "Zanima nas samo povečanje, zato je test enostranski desno."],
      ["p-vrednost testa je 0,03. Kaj velja?", "Pri α = 0,05 H₀ zavrnemo, pri α = 0,01 ne.", ["H₀ zavrnemo pri α = 0,01 in α = 0,05.", "H₀ ne zavrnemo pri nobeni običajni α.", "H₀ je resnična z verjetnostjo 0,03."], "H₀ zavrnemo, ko je \\(p &lt; \\alpha\\): \\(0{,}03 &lt; 0{,}05\\), a \\(0{,}03 &gt; 0{,}01\\)."],
      ["Kaj pomeni »H₀ ne zavrnemo«?", "Podatki ne dajejo dovolj dokazov proti H₀.", ["Dokazali smo, da je H₀ resnična.", "H₁ je zagotovo napačna.", "Naredili smo napako 1. vrste."], "Ne zavrniti H₀ ni isto kot dokazati H₀."],
      ["Kaj se zgodi s kritičnim območjem, če zmanjšamo α s 0,05 na 0,01?", "Kritično območje se zmanjša (meja se odmakne).", ["Kritično območje se poveča.", "Ostane enako.", "Test postane enostranski."], "Manjša \\(\\alpha\\) pomeni strožji kriterij: npr. 1,96 → 2,576."],
    ];
    const [b, p, n, raz] = r.izberi(V);
    return izbira({ r, tezavnost: 1, besedilo: b, pravilna: p, napacne: n, postopek: `<p>${raz}</p>` });
  });
}
