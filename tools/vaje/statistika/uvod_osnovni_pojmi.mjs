// Statistika 1: populacija, vzorec, enota, spremenljivke in merske lestvice.
import { izbira } from "../lib.mjs";

// [spremenljivka, vrsta, lestvica]
const SPR = [
  ["telesna višina študenta (cm)", "številska zvezna", "razmernostna"],
  ["število otrok v družini", "številska diskretna", "razmernostna"],
  ["barva oči", "opisna (atributivna)", "nominalna"],
  ["spol", "opisna (atributivna)", "nominalna"],
  ["šolska ocena (1–5)", "opisna (atributivna)", "ordinalna"],
  ["najvišja dosežena izobrazba", "opisna (atributivna)", "ordinalna"],
  ["čas teka na 100 m (s)", "številska zvezna", "razmernostna"],
  ["število obiskov zdravnika na mesec", "številska diskretna", "razmernostna"],
  ["temperatura zraka (°C)", "številska zvezna", "intervalna"],
  ["letnica rojstva", "številska diskretna", "intervalna"],
  ["poštna številka kraja bivanja", "opisna (atributivna)", "nominalna"],
  ["mesečna plača (€)", "številska zvezna", "razmernostna"],
  ["zadovoljstvo s storitvijo (zelo nezadovoljen … zelo zadovoljen)", "opisna (atributivna)", "ordinalna"],
  ["število napak v izdelku", "številska diskretna", "razmernostna"],
  ["teža vreče cementa (kg)", "številska zvezna", "razmernostna"],
  ["krvna skupina", "opisna (atributivna)", "nominalna"],
  ["vrstni red na tekmi (1., 2., 3. …)", "opisna (atributivna)", "ordinalna"],
  ["število prodanih vstopnic", "številska diskretna", "razmernostna"],
  ["življenjska doba žarnice (h)", "številska zvezna", "razmernostna"],
  ["zakonski stan", "opisna (atributivna)", "nominalna"],
  ["stopnja strinjanja na lestvici 1–5", "opisna (atributivna)", "ordinalna"],
  ["poraba goriva (l/100 km)", "številska zvezna", "razmernostna"],
  ["število dvigov na bankomatu v uri", "številska diskretna", "razmernostna"],
  ["vrsta prevoza v službo", "opisna (atributivna)", "nominalna"],
  ["IQ (inteligenčni kvocient)", "številska zvezna", "intervalna"],
  ["čin v vojski", "opisna (atributivna)", "ordinalna"],
  ["število zaposlenih v podjetju", "številska diskretna", "razmernostna"],
  ["vodostaj reke (cm)", "številska zvezna", "razmernostna"],
  ["državljanstvo", "opisna (atributivna)", "nominalna"],
  ["velikost majice (S, M, L, XL)", "opisna (atributivna)", "ordinalna"],
];
const VRSTE = ["številska zvezna", "številska diskretna", "opisna (atributivna)"];
const LESTVICE = ["nominalna", "ordinalna", "intervalna", "razmernostna"];
const RAZLAGA = {
  "številska zvezna": "Vrednosti so števila, merimo jih in lahko zavzamejo katerokoli vrednost na intervalu.",
  "številska diskretna": "Vrednosti so števila, ki jih dobimo s štetjem (števno mnogo vrednosti).",
  "opisna (atributivna)": "Vrednosti so opisi (kategorije), ne merjena števila.",
  nominalna: "Kategorije lahko le ločimo med sabo (enako / različno), vrstnega reda ni.",
  ordinalna: "Kategorije imajo naravni vrstni red, razlik med njimi pa ne moremo meriti.",
  intervalna: "Razlike so smiselne, ničla pa je dogovorjena (ni absolutna), zato razmerja niso smiselna.",
  razmernostna: "Obstaja absolutna ničla, smiselna so tudi razmerja (dvakrat več).",
};

// [opis raziskave, populacija, vzorec, enota, spremenljivka]
const RAZ = [
  ["Na fakulteti s 3000 študenti so 150 naključno izbranih študentov vprašali, koliko ur na teden študirajo.", "vsi študenti fakultete", "150 izbranih študentov", "en študent", "število ur študija na teden"],
  ["Iz pošiljke 10 000 vijakov so izbrali 200 vijakov in izmerili njihovo dolžino.", "vseh 10 000 vijakov v pošiljki", "200 izbranih vijakov", "en vijak", "dolžina vijaka"],
  ["Na zavodu za zaposlovanje so iz evidence izbrali 180 ljudi in zabeležili starost ob prvi zaposlitvi.", "vsi ljudje v evidenci zavoda", "180 izbranih ljudi", "ena oseba", "starost ob prvi zaposlitvi"],
  ["Mlekarna je izmed vseh paketov mleka iz nove proizvodnje analizirala 28 paketov in merila obstojnost.", "vsi paketi mleka iz nove proizvodnje", "28 analiziranih paketov", "en paket mleka", "obstojnost mleka v dneh"],
  ["Anketirali so 400 naključno izbranih volivcev o podpori stranki.", "vsi volivci", "400 anketiranih volivcev", "en volivec", "podpora stranki (da / ne)"],
  ["V bolnišnici so pregledali 60 kartotek pacientov, zdravljenih z novim zdravilom, in zabeležili, ali je bilo zdravljenje uspešno.", "vsi pacienti, zdravljeni z novim zdravilom", "60 pregledanih pacientov", "en pacient", "uspešnost zdravljenja"],
];
const POJMI = ["populacija", "vzorec", "statistična enota", "spremenljivka"];

export default function ({ serija }) {
  serija("vrsta", 26, (r) => {
    const [ime, vrsta] = r.izberi(SPR);
    return izbira({ r, tezavnost: 1, besedilo: `Kakšna je spremenljivka <em>${ime}</em>?`, pravilna: vrsta, napacne: VRSTE.filter((v) => v !== vrsta), postopek: `<p>${RAZLAGA[vrsta]}</p>` });
  });
  serija("lestvica", 26, (r) => {
    const [ime, , lest] = r.izberi(SPR);
    return izbira({ r, tezavnost: 2, besedilo: `Na kateri merski lestvici merimo spremenljivko <em>${ime}</em>?`, pravilna: lest, napacne: LESTVICE.filter((v) => v !== lest), postopek: `<p>${RAZLAGA[lest]}</p>` });
  });
  serija("raziskava", 20, (r) => {
    const raz = r.izberi(RAZ), i = r.int(0, 3);
    const odg = raz.slice(1);
    return izbira({ r, tezavnost: 2, besedilo: `${raz[0]} Kaj je v tej raziskavi ${POJMI[i]}?`, pravilna: odg[i], napacne: odg.filter((_, j) => j !== i), postopek: `<p>Populacija: ${odg[0]}. Vzorec: ${odg[1]}. Statistična enota: ${odg[2]}. Spremenljivka: ${odg[3]}.</p>` });
  });
  serija("parameter", 8, (r) => {
    const [opis, prav, nap] = r.izberi([
      ["povprečje \\(\\mu\\) vseh enot populacije", "parameter", "statistika (vzorčna ocena)"],
      ["povprečje \\(\\bar x\\), izračunano iz vzorca", "statistika (vzorčna ocena)", "parameter"],
      ["delež \\(p\\) v celotni populaciji", "parameter", "statistika (vzorčna ocena)"],
      ["delež \\(\\bar p\\), izračunan iz vzorca", "statistika (vzorčna ocena)", "parameter"],
      ["standardni odklon \\(s\\), izračunan iz vzorca", "statistika (vzorčna ocena)", "parameter"],
      ["standardni odklon \\(\\sigma\\) celotne populacije", "parameter", "statistika (vzorčna ocena)"],
      ["koeficient korelacije \\(r\\), izračunan iz vzorca", "statistika (vzorčna ocena)", "parameter"],
      ["koeficient korelacije \\(\\rho\\) v populaciji", "parameter", "statistika (vzorčna ocena)"],
    ]);
    return izbira({ r, tezavnost: 1, besedilo: `Ali je ${opis} parameter ali statistika?`, pravilna: prav, napacne: [nap], postopek: "<p>Parametri opisujejo populacijo in so navadno neznani (grške črke \\(\\mu, \\sigma, p, \\rho\\)); statistike izračunamo iz vzorca (\\(\\bar x, s, \\bar p, r\\)) in z njimi ocenjujemo parametre.</p>" });
  });
}
