// Statistika 6: ocenjevanje parametrov (intervali zaupanja za povprečje z z in t, za delež,
// velikost vzorca, razlika povprečij).
import { stevilo, izbira, T, L, zaokrozi } from "../lib.mjs";
import { zZaupanje, tKrit } from "../statistika-lib.mjs";

const PRIMERI = [
  ["porabo vode na gospodinjstvo", "m³", 14, 3], ["čas vožnje do službe", "minut", 32, 9], ["mesečno porabo za hrano", "€", 420, 80],
  ["telesno višino študentov", "cm", 174, 9], ["število ur spanja", "ur", 7.2, 1.1], ["ceno kosila", "€", 8.5, 1.6],
  ["težo novorojenčkov", "g", 3400, 450], ["število točk na izpitu", "točk", 64, 13], ["porabo goriva", "l/100 km", 6.4, 0.9],
];
const STOPNJE = [0.9, 0.95, 0.99];
const pct = (g) => `${T(g * 100, 0)} %`;

export default function ({ serija }) {
  serija("ci-z", 10, (r) => {
    const [ime, en, m, s] = r.izberi(PRIMERI), n = r.izberi([36, 40, 49, 50, 64, 80, 100, 120, 144, 200]), g = r.izberi(STOPNJE);
    const x = zaokrozi(m * (1 + r.int(-8, 8) / 100), m < 20 ? 2 : 1), sd = zaokrozi(s * (1 + r.int(-15, 15) / 100), s < 2 ? 2 : 1);
    const z = zZaupanje(g), se = sd / Math.sqrt(n), e = z * se, sp = r.int(0, 1), v = sp ? x - e : x + e;
    return stevilo({ tezavnost: 2, vrednost: zaokrozi(v, 3), toleranca: Math.max(0.01 * e, 0.006), besedilo: `V vzorcu ${n} enot smo merili ${ime}: \\(\\bar x = ${L(x, 2)}\\) ${en}, \\(s = ${L(sd, 2)}\\) ${en}. Izračunaj ${sp ? "spodnjo" : "zgornjo"} mejo ${pct(g)} intervala zaupanja za povprečje (na dve decimalki).`, rezultat: `${sp ? "\\(\\mu_{sp}" : "\\(\\mu_{zg}"} = ${L(v, 2)}\\) ${en}`, postopek: `<p>Velik vzorec (\\(n = ${n} \\ge 30\\)), zato uporabimo \\(z\\): za ${pct(g)} je \\(z_{\\alpha/2} = ${L(z, 3)}\\).</p><p>\\(SE = \\frac{s}{\\sqrt n} = \\frac{${L(sd, 2)}}{\\sqrt{${n}}} = ${L(se, 4)}\\), \\(e = ${L(z, 3)} \\cdot ${L(se, 4)} = ${L(e, 3)}\\).</p><p>Interval: \\(${L(x, 2)} \\pm ${L(e, 3)}\\), torej \\([${L(x - e, 2)};\\ ${L(x + e, 2)}]\\).</p>` });
  });
  serija("ci-t", 10, (r) => {
    const [ime, en, m, s] = r.izberi(PRIMERI), n = r.int(6, 25), g = r.izberi(STOPNJE), a = (1 - g) / 2;
    const x = zaokrozi(m * (1 + r.int(-8, 8) / 100), m < 20 ? 2 : 1), sd = zaokrozi(s * (1 + r.int(-15, 15) / 100), s < 2 ? 2 : 1);
    const t = tKrit(zaokrozi(a, 3), n - 1), se = sd / Math.sqrt(n), e = t * se, sp = r.int(0, 1), v = sp ? x - e : x + e;
    return stevilo({ tezavnost: 3, vrednost: zaokrozi(v, 3), toleranca: Math.max(0.01 * e, 0.006), besedilo: `Na majhnem vzorcu ${n} enot (populacija je normalna) smo merili ${ime}: \\(\\bar x = ${L(x, 2)}\\) ${en}, \\(s = ${L(sd, 2)}\\) ${en}. Izračunaj ${sp ? "spodnjo" : "zgornjo"} mejo ${pct(g)} intervala zaupanja za povprečje (na dve decimalki).`, rezultat: `${sp ? "\\(\\mu_{sp}" : "\\(\\mu_{zg}"} = ${L(v, 2)}\\) ${en}`, postopek: `<p>Majhen vzorec, zato uporabimo porazdelitev \\(t\\) z \\(df = n - 1 = ${n - 1}\\): \\(t_{${L(a, 3)}} = ${L(t, 3)}\\).</p><p>\\(SE = \\frac{${L(sd, 2)}}{\\sqrt{${n}}} = ${L(se, 4)}\\), \\(e = ${L(t, 3)} \\cdot ${L(se, 4)} = ${L(e, 3)}\\).</p><p>Interval: \\([${L(x - e, 2)};\\ ${L(x + e, 2)}]\\).</p>` });
  });
  serija("ci-delez", 9, (r) => {
    const n = r.izberi([100, 150, 200, 250, 300, 400, 500, 800, 1000]), k = Math.round(n * r.int(8, 85) / 100), p = k / n, g = r.izberi(STOPNJE);
    const z = zZaupanje(g), se = Math.sqrt(p * (1 - p) / n), e = z * se, sp = r.int(0, 1), v = sp ? p - e : p + e;
    const kaj = r.izberi(["anketirancev podpira predlog", "kupcev je zadovoljnih", "študentov dela ob študiju", "izdelkov ima napako", "gospodinjstev ima psa"]);
    return stevilo({ tezavnost: 2, vrednost: zaokrozi(v, 4), toleranca: 0.0015, besedilo: `Od ${n} naključno izbranih ${kaj.split(" ")[0]} ${k} ${kaj.split(" ").slice(1).join(" ")}. Izračunaj ${sp ? "spodnjo" : "zgornjo"} mejo ${pct(g)} intervala zaupanja za delež v populaciji (na tri decimalke).`, rezultat: `\\(${sp ? "\\pi_{sp}" : "\\pi_{zg}"} = ${L(v, 3)}\\)`, postopek: `<p>\\(p = \\frac{${k}}{${n}} = ${L(p, 4)}\\), \\(SE_p = \\sqrt{\\frac{p(1-p)}{n}} = \\sqrt{\\frac{${L(p, 4)} \\cdot ${L(1 - p, 4)}}{${n}}} = ${L(se, 4)}\\).</p><p>\\(z_{\\alpha/2} = ${L(z, 3)}\\), \\(e = ${L(e, 4)}\\); interval \\([${L(p - e, 3)};\\ ${L(p + e, 3)}]\\).</p>` });
  });
  serija("velikost-povp", 7, (r) => {
    const [ime, en, , s] = r.izberi(PRIMERI), g = r.izberi(STOPNJE), z = zZaupanje(g), e = zaokrozi(s * r.izberi([0.1, 0.15, 0.2, 0.25, 0.3, 0.5]), s < 2 ? 2 : 1);
    const n = Math.ceil((z * s / e) ** 2);
    return stevilo({ tezavnost: 3, vrednost: n, toleranca: 1, besedilo: `Koliko enot moramo vključiti v vzorec, da bomo ${ime} ocenili s ${pct(g)} zaupanjem in napako največ ${T(e, 2)} ${en}? Iz prejšnjih raziskav vemo \\(\\sigma = ${L(s, 2)}\\) ${en}.`, rezultat: `\\(n = ${n}\\)`, postopek: `<p>\\(n = \\left(\\frac{z_{\\alpha/2}\\,\\sigma}{e}\\right)^2 = \\left(\\frac{${L(z, 3)} \\cdot ${L(s, 2)}}{${L(e, 2)}}\\right)^2 = ${L((z * s / e) ** 2, 2)}\\)</p><p>Zaokrožimo <strong>navzgor</strong>: \\(n = ${n}\\).</p>` });
  });
  serija("velikost-delez", 6, (r) => {
    const g = r.izberi(STOPNJE), z = zZaupanje(g), e = r.izberi([0.01, 0.02, 0.03, 0.04, 0.05]), znan = r.int(0, 1), p = znan ? r.int(10, 40) / 100 : 0.5;
    const n = Math.ceil(z * z * p * (1 - p) / (e * e));
    return stevilo({ tezavnost: 3, vrednost: n, toleranca: 1, besedilo: `Kolikšen vzorec potrebujemo, da delež ocenimo s ${pct(g)} zaupanjem in napako največ ${T(e * 100, 0)} ${["", "odstotno točko", "odstotni točki", "odstotne točke", "odstotne točke"][e * 100] ?? "odstotnih točk"}? ${znan ? `Predhodna raziskava je dala \\(p = ${L(p, 2)}\\).` : "O deležu ne vemo ničesar."}`, rezultat: `\\(n = ${n}\\)`, postopek: `<p>${znan ? `Vzamemo \\(p = ${L(p, 2)}\\).` : "Ker deleža ne poznamo, vzamemo najslabši primer \\(p = 0{,}5\\)."}</p><p>\\(n = \\frac{z^2 p(1-p)}{e^2} = \\frac{${L(z, 3)}^2 \\cdot ${L(p, 2)} \\cdot ${L(1 - p, 2)}}{${L(e, 2)}^2} = ${L(z * z * p * (1 - p) / (e * e), 2)}\\) → \\(n = ${n}\\) (navzgor).</p>` });
  });
  serija("iz-intervala", 6, (r) => {
    const a = zaokrozi(r.int(100, 900) / 10, 1), e = zaokrozi(r.int(5, 60) / 10, 1), b = a + 2 * e, kaj = r.int(0, 1);
    return stevilo({ tezavnost: 1, vrednost: kaj ? zaokrozi(e, 2) : zaokrozi(a + e, 2), toleranca: 0.01, besedilo: `Interval zaupanja za povprečje je \\([${L(a, 1)};\\ ${L(b, 1)}]\\). Kolikšn${kaj ? "a je napaka ocene \\(e\\)" : "o je vzorčno povprečje \\(\\bar x\\)"}?`, rezultat: kaj ? `\\(e = ${L(e, 2)}\\)` : `\\(\\bar x = ${L(a + e, 2)}\\)`, postopek: `<p>Interval je simetričen okoli \\(\\bar x\\): \\(\\bar x = \\frac{${L(a, 1)} + ${L(b, 1)}}{2} = ${L(a + e, 2)}\\), \\(e = \\frac{${L(b, 1)} - ${L(a, 1)}}{2} = ${L(e, 2)}\\).</p>` });
  });
  serija("razlika-z", 6, (r) => {
    const [ime, en, m, s] = r.izberi(PRIMERI), n1 = r.izberi([40, 50, 60, 80, 100]), n2 = r.izberi([35, 45, 60, 75, 90]), g = r.izberi(STOPNJE), z = zZaupanje(g);
    const x1 = zaokrozi(m * (1 + r.int(2, 12) / 100), m < 20 ? 2 : 1), x2 = zaokrozi(m * (1 - r.int(0, 8) / 100), m < 20 ? 2 : 1);
    const s1 = zaokrozi(s * (1 + r.int(-15, 15) / 100), s < 2 ? 2 : 1), s2 = zaokrozi(s * (1 + r.int(-15, 15) / 100), s < 2 ? 2 : 1);
    const d = x1 - x2, se = Math.sqrt(s1 * s1 / n1 + s2 * s2 / n2), e = z * se, sp = r.int(0, 1), v = sp ? d - e : d + e;
    return stevilo({ tezavnost: 3, vrednost: zaokrozi(v, 3), toleranca: Math.max(0.01 * e, 0.006), besedilo: `Primerjamo ${ime} v dveh skupinah. Skupina A: \\(n_1 = ${n1}\\), \\(\\bar x_1 = ${L(x1, 2)}\\), \\(s_1 = ${L(s1, 2)}\\); skupina B: \\(n_2 = ${n2}\\), \\(\\bar x_2 = ${L(x2, 2)}\\), \\(s_2 = ${L(s2, 2)}\\) (${en}). Izračunaj ${sp ? "spodnjo" : "zgornjo"} mejo ${pct(g)} intervala zaupanja za \\(\\mu_1 - \\mu_2\\) (na dve decimalki).`, rezultat: `${L(v, 2)} ${en}`, postopek: `<p>Velika vzorca: \\(SE = \\sqrt{\\frac{s_1^2}{n_1} + \\frac{s_2^2}{n_2}} = \\sqrt{\\frac{${L(s1, 2)}^2}{${n1}} + \\frac{${L(s2, 2)}^2}{${n2}}} = ${L(se, 4)}\\).</p><p>\\(\\bar x_1 - \\bar x_2 = ${L(d, 2)}\\), \\(e = ${L(z, 3)} \\cdot ${L(se, 4)} = ${L(e, 3)}\\).</p><p>Interval: \\([${L(d - e, 2)};\\ ${L(d + e, 2)}]\\).</p>` });
  });
  serija("izbira-pojmi", 6, (r) => {
    const V = [
      ["Kaj se zgodi z intervalom zaupanja, če povečamo stopnjo zaupanja (pri istem vzorcu)?", "Interval postane širši.", ["Interval postane ožji.", "Interval se ne spremeni.", "Premakne se v levo."], "Večja stopnja zaupanja pomeni večji \\(z_{\\alpha/2}\\) in s tem večjo napako \\(e\\)."],
      ["Kaj se zgodi z intervalom zaupanja, če vzorec povečamo s 100 na 400 enot?", "Širina se približno razpolovi.", ["Širina se podvoji.", "Širina se zmanjša na četrtino.", "Širina ostane enaka."], "\\(e\\) je sorazmerna z \\(\\frac{1}{\\sqrt n}\\); \\(\\sqrt{400}/\\sqrt{100} = 2\\)."],
      ["Kdaj pri intervalu zaupanja za povprečje uporabimo porazdelitev \\(t\\)?", "Pri majhnem vzorcu (n < 30) in neznani σ.", ["Vedno, ko je n ≥ 30.", "Pri ocenjevanju deleža.", "Kadar je populacija majhna."], "Pri majhnih vzorcih \\(s\\) slabo oceni \\(\\sigma\\), zato vzamemo \\(t\\) z \\(n-1\\) prostostnimi stopnjami."],
      ["Kaj pomeni 95 % interval zaupanja?", "Pri ponavljanju vzorčenja bi 95 % tako dobljenih intervalov zajelo pravo vrednost parametra.", ["95 % podatkov leži v intervalu.", "Parameter je z verjetnostjo 95 % enak sredini intervala.", "95 % vzorčnih povprečij je enakih."], "Zaupanje se nanaša na postopek: večina intervalov, dobljenih na enak način, vsebuje parameter."],
      ["Koliko prostostnih stopenj ima \\(t\\) pri intervalu zaupanja za povprečje iz vzorca z n = 12?", "11", ["12", "10", "13"], "\\(df = n - 1 = 11\\)."],
      ["Kateri \\(z_{\\alpha/2}\\) pripada 99 % intervalu zaupanja?", "2,576", ["1,96", "1,645", "2,326"], "Ploščina med 0 in z je 0,495, kar da \\(z = 2{,}576\\)."],
      ["Kateri \\(z_{\\alpha/2}\\) pripada 90 % intervalu zaupanja?", "1,645", ["1,96", "1,282", "2,576"], "Ploščina med 0 in z je 0,45, kar da \\(z = 1{,}645\\)."],
      ["Kakšno vrednost deleža vzamemo pri določanju velikosti vzorca, če deleža ne poznamo?", "p = 0,5", ["p = 0", "p = 1", "p = 0,05"], "Produkt \\(p(1-p)\\) je največji pri \\(p = 0{,}5\\), zato je vzorec dovolj velik v vsakem primeru."],
      ["Kako zaokrožimo izračunano velikost vzorca?", "Vedno navzgor.", ["Vedno navzdol.", "Na najbližje celo število.", "Na desetice."], "Z manjšim vzorcem napaka ne bi bila zagotovljena."],
    ];
    const [b, p, n, raz] = r.izberi(V);
    return izbira({ r, tezavnost: 1, besedilo: b, pravilna: p, napacne: n, postopek: `<p>${raz}</p>` });
  });
}
