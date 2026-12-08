// api/utils/dostop.js
// Kdo sme videti kaj. Čiste funkcije brez baze, da jih lahko testiramo.
//
//   brezplacno (gost ali prijavljen): snov, interaktivne naloge, vse nerešene
//                 pole in zadnja rešena pola za vsak predmet in raven
//   osnovni:      vse za predmete v PAKET_OSNOVNI
//   premium:      vse za vse predmete
//
// ZAČASNO: dokler prijava in plačila ne delujejo, je zaklep izklopljen in vsi
// vidijo vse rešitve. Zaklep vklopiš z ZAKLEP=1 v .env (in ponovnim zagonom).

export const PREDMETI = ["matematika", "fizika", "anglescina", "slovenscina"];
export const PAKETI = ["brezplacno", "osnovni", "premium"];
export const PAKET_OSNOVNI = ["matematika", "anglescina", "slovenscina", "poklicna_matematika", "poklicna_slovenscina", "poklicna_italijanscina", "poklicna_madzarscina", "poklicna_anglescina"];

function paketVeljaven(uporabnik, zdaj) {
  return !uporabnik.paketVelja || new Date(uporabnik.paketVelja) >= zdaj;
}

// Ali ima uporabnik plačan dostop do celotne vsebine predmeta?
export function imaPolniDostop(uporabnik, predmet, zdaj = new Date()) {
  if (!uporabnik || !paketVeljaven(uporabnik, zdaj)) return false;
  if (uporabnik.paket === "premium") return true;
  if (uporabnik.paket === "osnovni") return PAKET_OSNOVNI.includes(predmet);
  return false;
}

const jeResena = (pola) => (pola.naloge ?? []).some((n) => n.razlaga);
const ROK_RED = { predmaturitetni: -1, spomladanski: 0, jesenski: 1, zimski: 2 };
const vrstniRed = (pola) => pola.leto * 10 + (ROK_RED[pola.rok] ?? 0);

// Id-ji rešenih pol, ki so javne: najnovejši rešeni rok za vsak predmet + raven + vrsto
// (uradne in vadbene posebej; vse izpitne pole tega roka, npr. pola 1 in pola 2)
const kljucPole = (p) => `${p.predmet}|${p.raven}|${p.vrsta ?? "vadbena"}`;
export function javneResenePole(pole) {
  const najnovejse = new Map();
  for (const pola of pole.filter(jeResena)) {
    const kljuc = kljucPole(pola);
    najnovejse.set(kljuc, Math.max(najnovejse.get(kljuc) ?? -Infinity, vrstniRed(pola)));
  }
  return new Set(pole.filter((p) => jeResena(p) && vrstniRed(p) === najnovejse.get(kljucPole(p))).map((p) => p.id));
}

// Naročnina (plačila, stran Naročnina) je ZAČASNO izklopljena: vse vadbene pole z rešitvami
// so odklenjene za vse. Vklopiš jo z NAROCNINA=1 v .env (in ponovnim zagonom).
export const narocninaVklopljena = () => process.env.NAROCNINA === "1";

// Ali je zaklep plačljivih rešitev vklopljen? Velja samo, ko je vklopljena tudi naročnina.
// Bere se ob vsakem klicu, da ga lahko testi vklopijo/izklopijo.
export const zaklepVklopljen = () => narocninaVklopljena() && process.env.ZAKLEP === "1";

export function lahkoVidiResitve(uporabnik, pola, javne, zdaj = new Date()) {
  if (!zaklepVklopljen()) return true;
  return javne.has(pola.id) || imaPolniDostop(uporabnik, pola.predmet, zdaj);
}

export { jeResena };
