// Statistika 3: osnove verjetnosti (klasična verjetnost, kombinatorika, nasprotni dogodek,
// neodvisni dogodki, pogojna verjetnost, formula o popolni verjetnosti in Bayesova formula).
import { stevilo, izbira, T, L, zaokrozi, ulomek } from "../lib.mjs";
import { C, fakulteta } from "../statistika-lib.mjs";

export default function ({ serija }) {
  serija("kocki", 8, (r) => {
    const s = r.int(3, 11), ugodni = 6 - Math.abs(7 - s), p = ugodni / 36;
    return stevilo({ tezavnost: 1, vrednost: zaokrozi(p, 4), toleranca: 0.002, besedilo: `Vržemo dve pošteni kocki. Kolikšna je verjetnost, da je vsota pik enaka ${s}? (Na štiri decimalke.)`, rezultat: `\\(P = ${ulomek(ugodni, 36)} = ${L(p, 4)}\\)`, postopek: `<p>Vseh izidov je \\(6 \\cdot 6 = 36\\). Vsota ${s} pade v ${ugodni} primerih.</p><p>\\(P = \\frac{m}{n} = \\frac{${ugodni}}{36} = ${L(p, 4)}\\)</p>` });
  });
  serija("krogle", 8, (r) => {
    const b = r.int(3, 10), c = r.int(2, 8), z = r.int(1, 6), n = b + c + z, k = r.int(2, 3);
    const izbor = r.izberi([["belih", b], ["črnih", c]]);
    if (izbor[1] < k) return null;
    const p = C(izbor[1], k) / C(n, k);
    return stevilo({ tezavnost: 2, vrednost: zaokrozi(p, 4), toleranca: 0.002, besedilo: `V posodi je ${b} belih, ${c} črnih in ${z} zelenih kroglic. Na slepo izvlečemo ${k} kroglice hkrati. Kolikšna je verjetnost, da so vse ${izbor[0].replace("ih", "e")}? (Na štiri decimalke.)`, rezultat: `\\(P = ${L(p, 4)}\\)`, postopek: `<p>Vseh izborov: \\(\\binom{${n}}{${k}} = ${C(n, k)}\\). Ugodnih: \\(\\binom{${izbor[1]}}{${k}} = ${C(izbor[1], k)}\\).</p><p>\\(P = \\frac{${C(izbor[1], k)}}{${C(n, k)}} = ${L(p, 4)}\\)</p>` });
  });
  serija("nasprotni", 7, (r) => {
    const p = r.int(5, 40) / 100, n = r.int(3, 8), q = 1 - (1 - p) ** n;
    return stevilo({ tezavnost: 2, vrednost: zaokrozi(q, 4), toleranca: 0.002, besedilo: `Izdelek je slab z verjetnostjo ${T(p, 2)}. Neodvisno izberemo ${n} izdelkov. Kolikšna je verjetnost, da je med njimi vsaj en slab? (Na štiri decimalke.)`, rezultat: `\\(P = ${L(q, 4)}\\)`, postopek: `<p>Nasprotni dogodek: vsi so dobri, \\(P = ${L(1 - p, 2)}^{${n}} = ${L((1 - p) ** n, 4)}\\).</p><p>\\(P(\\text{vsaj en slab}) = 1 - ${L((1 - p) ** n, 4)} = ${L(q, 4)}\\)</p>` });
  });
  serija("kombinacije", 7, (r) => {
    const n = r.int(6, 15), k = r.int(2, 4);
    return stevilo({ tezavnost: 1, vrednost: C(n, k), besedilo: `Na koliko načinov lahko iz ${n} študentov izberemo ${k}-člansko skupino (vrstni red ni pomemben)?`, rezultat: `\\(\\binom{${n}}{${k}} = ${C(n, k)}\\)`, postopek: `<p>Kombinacije brez ponavljanja: \\(\\binom{${n}}{${k}} = \\frac{${n}!}{${k}!\\,(${n} - ${k})!} = ${C(n, k)}\\)</p>` });
  });
  serija("variacije", 6, (r) => {
    const n = r.int(5, 12), k = r.int(2, 3), v = fakulteta(n) / fakulteta(n - k);
    return stevilo({ tezavnost: 1, vrednost: v, besedilo: `Na tekmovanju nastopi ${n} tekmovalcev. Na koliko načinov so lahko razdeljena prva ${k} mesta?`, rezultat: `\\(V = ${v}\\)`, postopek: `<p>Vrstni red je pomemben: variacije \\(V^{${n}}_{${k}} = \\frac{${n}!}{(${n} - ${k})!} = ${Array.from({ length: k }, (_, i) => n - i).join(" \\cdot ")} = ${v}\\)</p>` });
  });
  serija("neodvisni", 7, (r) => {
    const a = r.int(50, 95) / 100, b = r.int(50, 95) / 100, ali = r.int(0, 1), p = ali ? a + b - a * b : a * b;
    return stevilo({ tezavnost: 2, vrednost: zaokrozi(p, 4), toleranca: 0.002, besedilo: `Strelec A zadene z verjetnostjo ${T(a, 2)}, strelec B z ${T(b, 2)}, neodvisno. Oba ustrelita enkrat. Kolikšna je verjetnost, da ${ali ? "je tarča zadeta (vsaj en zadetek)" : "oba zadeneta"}?`, rezultat: `\\(P = ${L(p, 4)}\\)`, postopek: ali ? `<p>\\(P(A \\cup B) = P(A) + P(B) - P(A)P(B) = ${L(a, 2)} + ${L(b, 2)} - ${L(a * b, 4)} = ${L(p, 4)}\\)</p>` : `<p>Neodvisna dogodka: \\(P(A \\cap B) = P(A) \\cdot P(B) = ${L(a, 2)} \\cdot ${L(b, 2)} = ${L(p, 4)}\\)</p>` });
  });
  serija("pogojna", 7, (r) => {
    const mz = r.int(20, 60), mn = r.int(10, 50), zz = r.int(20, 60), zn = r.int(10, 50), n = mz + mn + zz + zn;
    const p = zz / (zz + zn);
    return stevilo({ tezavnost: 2, vrednost: zaokrozi(p, 4), toleranca: 0.002, besedilo: `Anketa: moški — zadovoljni ${mz}, nezadovoljni ${mn}; ženske — zadovoljne ${zz}, nezadovoljne ${zn}. Naključno izberemo anketirano osebo in izkaže se, da je ženska. Kolikšna je verjetnost, da je zadovoljna?`, rezultat: `\\(P = ${L(p, 4)}\\)`, postopek: `<p>Pogojna verjetnost: \\(P(Z \\mid Ž) = \\frac{P(Z \\cap Ž)}{P(Ž)} = \\frac{${zz}/${n}}{${zz + zn}/${n}} = \\frac{${zz}}{${zz + zn}} = ${L(p, 4)}\\)</p>` });
  });
  serija("popolna", 6, (r) => {
    const a = r.int(30, 70) / 100, pa = r.int(1, 8) / 100, pb = r.int(1, 8) / 100, p = a * pa + (1 - a) * pb, bayes = r.int(0, 1), pp = (a * pa) / p;
    return stevilo({ tezavnost: 3, vrednost: zaokrozi(bayes ? pp : p, 4), toleranca: 0.002, besedilo: `Stroj A izdela ${T(100 * a, 0)} % izdelkov, stroj B ostale. Pri A je ${T(100 * pa, 0)} % slabih, pri B ${T(100 * pb, 0)} %. ${bayes ? "Naključno izbran izdelek je slab. Kolikšna je verjetnost, da ga je izdelal stroj A?" : "Kolikšna je verjetnost, da je naključno izbran izdelek slab?"} (Na štiri decimalke.)`, rezultat: `\\(P = ${L(bayes ? pp : p, 4)}\\)`, postopek: `<p>Formula o popolni verjetnosti: \\(P(S) = ${L(a, 2)} \\cdot ${L(pa, 2)} + ${L(1 - a, 2)} \\cdot ${L(pb, 2)} = ${L(p, 4)}\\).</p>${bayes ? `<p>Bayesova formula: \\(P(A \\mid S) = \\frac{${L(a, 2)} \\cdot ${L(pa, 2)}}{${L(p, 4)}} = ${L(pp, 4)}\\)</p>` : ""}` });
  });
  serija("pojmi", 4, (r) => {
    const [vpr, prav, nap, raz] = r.izberi([
      ["Dogodka A in B se ne moreta zgoditi hkrati. Kako jima rečemo?", "nezdružljiva", ["neodvisna", "nasprotna", "gotova"], "Nezdružljiva dogodka: \\(A \\cap B = \\emptyset\\)."],
      ["Velja \\(P(A \\cap B) = P(A) \\cdot P(B)\\). Kakšna sta dogodka?", "neodvisna", ["nezdružljiva", "nasprotna", "nemogoča"], "To je definicija neodvisnosti."],
      ["Koliko je \\(P(A) + P(\\bar A)\\)?", "1", ["0", "0,5", "odvisno od A"], "Dogodek in nasprotni dogodek skupaj tvorita gotov dogodek."],
      ["Statistična verjetnost je …", "relativna frekvenca dogodka pri velikem številu ponovitev", ["razmerje ugodnih in vseh enako verjetnih izidov", "vedno enaka 0,5", "število ugodnih izidov"], "Pri velikem številu ponovitev se relativna frekvenca ustali okoli verjetnosti."],
    ]);
    return izbira({ r, tezavnost: 1, besedilo: vpr, pravilna: prav, napacne: nap, postopek: `<p>${raz}</p>` });
  });
}
