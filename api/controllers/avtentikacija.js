// api/controllers/avtentikacija.js
import crypto from "node:crypto";
import bcrypt from "bcryptjs";
import Uporabnik, { TIPI_SOL } from "../models/uporabnik.js";
import { letoMatureZaLetnik } from "../utils/priprava.js";
import { napakaUporabniskegaImena, jeZasedeno } from "../utils/uporabnisko-ime.js";
import { nastaviPrijavo, pobrisiPrijavo } from "../utils/zeton.js";
import { posljiPotrditev, posljiPonastavitev } from "../utils/eposta.js";
import { javniNaslov } from "../utils/seo.js";
import { jeAdmin } from "../utils/admin.js";
import { zabeleziDogodek } from "../utils/obiski.js";

const BLOKIRAN = "Tvoj račun je blokiran. Če misliš, da gre za napako, nam piši.";
const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
const POTRDITEV_VELJA_MS = 24 * 60 * 60 * 1000;

// Geslo: vsaj 8 znakov, vsaj ena velika črka in vsaj ena številka.
export function napakaGesla(geslo) {
  if (typeof geslo !== "string" || geslo.length < 8) return "Geslo mora imeti vsaj 8 znakov.";
  if (geslo.length > 200) return "Geslo je predolgo.";
  if (!/\p{Lu}/u.test(geslo)) return "Geslo mora vsebovati vsaj eno veliko tiskano črko.";
  if (!/\d/.test(geslo)) return "Geslo mora vsebovati vsaj eno številko.";
  return null;
}

// Povezava v e-pošti mora kazati na pravo domeno (JAVNI_URL), ne na glavo Host iz zahteve
const javniUrl = (req) => javniNaslov(req);
const hash = (zeton) => crypto.createHash("sha256").update(zeton).digest("hex");

// Shrani nov žeton in pošlje e-pošto. Napaka pri pošiljanju (npr. Resend zavrne pošiljatelja)
// ne podre registracije: izpiše se v konzolo strežnika skupaj s povezavo, vrne pa false.
async function posljiNovoPotrditev(req, uporabnik) {
  const zeton = crypto.randomBytes(32).toString("base64url");
  uporabnik.potrditevHash = hash(zeton);
  uporabnik.potrditevVelja = new Date(Date.now() + POTRDITEV_VELJA_MS);
  await uporabnik.save();
  const povezava = `${javniUrl(req)}/potrdi.html?zeton=${zeton}`;
  try {
    return await posljiPotrditev(uporabnik, povezava);
  } catch (err) {
    console.error(
      `E-pošte za potrditev (${uporabnik.email}) ni bilo mogoče poslati: ${err.message}\n` +
        `Povezava za potrditev: ${povezava}`
    );
    return false;
  }
}

// GET /api/uporabnisko-ime?ime=…  → { prosto, napaka? }  (sprotno preverjanje v obrazcu;
// prijavljenemu uporabniku njegovo ime šteje kot prosto)
const preveriUporabniskoIme = async (req, res) => {
  const ime = typeof req.query.ime === "string" ? req.query.ime : "";
  const napaka = napakaUporabniskegaImena(ime);
  if (napaka) return res.status(200).json({ prosto: false, napaka });
  const zasedeno = await jeZasedeno(ime, req.uporabnik?._id);
  res.status(200).json(zasedeno ? { prosto: false, napaka: "To uporabniško ime je že zasedeno." } : { prosto: true });
};

// POST /api/registracija  { uporabniskoIme, email, geslo, tipSole?, sola?, letnik? }
// Vrsta šole, šola in letnik so neobvezni; iz letnika se izračuna leto mature.
// Račun se ustvari nepotrjen; prijava je mogoča šele po kliku na povezavo v e-pošti.
// Če nepotrjen račun s tem e-naslovom že obstaja, se podatki in geslo prepišejo in
// pošlje se nova povezava (npr. ko prva e-pošta ni prišla). Če potrjen račun že obstaja in se
// geslo ujema, se uporabnik prijavi (200, zePrijavljen: true), sicer dobi 409 (obstaja: true).
const registracija = async (req, res) => {
  const { uporabniskoIme, email, geslo, tipSole, sola, letnik } = req.body ?? {};
  const napakaImena = napakaUporabniskegaImena(uporabniskoIme);
  if (napakaImena) return res.status(400).json({ message: napakaImena });
  if (typeof email !== "string" || !email.trim()) return res.status(400).json({ message: "Vpiši e-naslov." });
  if (!EMAIL.test(email)) return res.status(400).json({ message: "E-naslov ni veljaven." });
  const napaka = napakaGesla(geslo);
  if (napaka) return res.status(400).json({ message: napaka });
  const prazno = (v) => v === undefined || v === null || v === "";
  if (!prazno(tipSole) && !TIPI_SOL.includes(tipSole))
    return res.status(400).json({ message: "Vrsta šole ni veljavna." });
  if (!prazno(sola) && (typeof sola !== "string" || sola.trim().length > 120))
    return res.status(400).json({ message: "Ime šole je predolgo." });
  let razred;
  if (!prazno(letnik)) {
    razred = Number(letnik);
    if (!Number.isInteger(razred) || razred < 1 || razred > 4)
      return res.status(400).json({ message: "Letnik ni veljaven." });
  }

  const obstojec = await Uporabnik.findOne({ email: email.toLowerCase().trim() }).select("+gesloHash");
  if (obstojec && obstojec.emailPotrjen !== false) {
    // Potrjen račun že obstaja: če se geslo ujema, uporabnika kar prijavimo (namesto napake),
    // sicer ga le napotimo na prijavo. Podatkov računa ne spreminjamo.
    if (!(await obstojec.preveriGeslo(geslo)))
      return res.status(409).json({
        message: "Račun s tem e-naslovom že obstaja. Prijavi se z njim.",
        obstaja: true,
      });
    if (obstojec.blokiran) return res.status(403).json({ message: BLOKIRAN, blokiran: true });
    nastaviPrijavo(res, obstojec);
    zabeleziDogodek(req, "prijava", obstojec);
    return res.status(200).json({ ...obstojec.toJSON(), zePrijavljen: true });
  }
  if (await jeZasedeno(uporabniskoIme, obstojec?._id))
    return res.status(409).json({ message: "To uporabniško ime je že zasedeno. Izberi drugo.", zasedeno: true });
  const uporabnik = obstojec ?? new Uporabnik({ email, emailPotrjen: false });
  Object.assign(uporabnik, {
    uporabniskoIme: uporabniskoIme.trim(),
    tipSole: prazno(tipSole) ? "neznano" : tipSole,
    sola: prazno(sola) ? "" : sola.trim(),
    letnik: razred,
    letoMature: letoMatureZaLetnik(razred),
  });
  await uporabnik.nastaviGeslo(geslo);
  let poslano;
  try {
    poslano = await posljiNovoPotrditev(req, uporabnik);
  } catch (err) {
    if (err.code === 11000)
      return res.status(409).json(
        err.keyPattern?.uporabniskoImeKljuc
          ? { message: "To uporabniško ime je že zasedeno. Izberi drugo.", zasedeno: true }
          : { message: "Uporabnik s tem e-naslovom že obstaja." }
      );
    throw err;
  }
  res.status(201).json({ email: uporabnik.email, potrditev: true, poslano });
};

// POST /api/potrdi-email  { zeton, geslo }  → potrdi e-naslov in prijavi uporabnika
// Geslo iz registracije je obvezno: nepotrjen račun lahko kdorkoli znova registrira z istim
// e-naslovom in svojim geslom. Brez preverjanja gesla bi lastnik e-naslova s klikom na povezavo
// potrdil račun z geslom napadalca, ta pa bi se nato lahko prijavil vanj.
const potrdiEmail = async (req, res) => {
  const { zeton, geslo } = req.body ?? {};
  if (typeof zeton !== "string" || zeton.length < 20 || zeton.length > 100)
    return res.status(400).json({ message: "Povezava ni veljavna." });
  if (typeof geslo !== "string" || !geslo)
    return res.status(400).json({ message: "Vpiši geslo, ki si ga izbral(a) ob registraciji.", geslo: true });
  const uporabnik = await Uporabnik.findOne({ potrditevHash: hash(zeton) }).select("+potrditevVelja +gesloHash");
  if (!uporabnik || !(uporabnik.potrditevVelja > new Date()))
    return res.status(400).json({ message: "Povezava ni veljavna ali je potekla. Zahtevaj novo." });
  if (!(await uporabnik.preveriGeslo(geslo)))
    return res.status(400).json({
      message: "Geslo se ne ujema z geslom iz registracije. Če ga ne veš več, se registriraj znova z istim e-naslovom.",
      geslo: true,
    });
  if (uporabnik.blokiran) return res.status(403).json({ message: BLOKIRAN, blokiran: true });
  uporabnik.emailPotrjen = true;
  uporabnik.potrditevHash = undefined;
  uporabnik.potrditevVelja = undefined;
  await uporabnik.save();
  nastaviPrijavo(res, uporabnik);
  zabeleziDogodek(req, "registracija", uporabnik);
  res.status(200).json(uporabnik);
};

// POST /api/potrdi-email/ponovno  { email }  → nova povezava (odgovor je vedno enak,
// da se ne da ugotoviti, kateri e-naslovi imajo račun)
const ponovnoPotrditev = async (req, res) => {
  const { email } = req.body ?? {};
  if (typeof email === "string" && EMAIL.test(email)) {
    const uporabnik = await Uporabnik.findOne({ email: email.toLowerCase().trim() });
    if (uporabnik && uporabnik.emailPotrjen === false) await posljiNovoPotrditev(req, uporabnik);
  }
  res.status(200).json({ message: "Če račun čaka na potrditev, smo ti poslali novo povezavo." });
};

// Za neobstoječ e-naslov vseeno preverimo geslo (proti izmišljeni zgoščeni vrednosti), da odgovor
// traja enako dolgo in iz časa ni mogoče ugotoviti, kateri e-naslovi imajo račun.
let laznaZgoscena = null;
const laznoPreverjanje = async (geslo) => {
  laznaZgoscena ??= await bcrypt.hash(crypto.randomBytes(16).toString("hex"), 12);
  await bcrypt.compare(geslo, laznaZgoscena);
  return false;
};

// POST /api/prijava  { email, geslo }
// Polje email sprejme e-naslov ali uporabniško ime (brez @).
const NAPACNA_PRIJAVA = "Napačen e-naslov, uporabniško ime ali geslo.";
const prijava = async (req, res) => {
  const { email, geslo } = req.body ?? {};
  if (typeof email !== "string" || typeof geslo !== "string" || !email.trim() || !geslo)
    return res.status(400).json({ message: "Vpiši e-naslov ali uporabniško ime in geslo." });
  if (email.length > 254 || geslo.length > 200) return res.status(401).json({ message: NAPACNA_PRIJAVA });
  const kdo = email.trim().toLowerCase();
  const uporabnik = await Uporabnik.findOne(kdo.includes("@") ? { email: kdo } : { uporabniskoImeKljuc: kdo }).select("+gesloHash");
  const pravilno = uporabnik ? await uporabnik.preveriGeslo(geslo) : await laznoPreverjanje(geslo);
  if (!pravilno) return res.status(401).json({ message: NAPACNA_PRIJAVA });
  if (uporabnik.emailPotrjen === false)
    return res.status(403).json({
      message: "E-naslov še ni potrjen. Klikni na povezavo, ki smo ti jo poslali po e-pošti.",
      potrditev: true,
    });
  if (uporabnik.blokiran) return res.status(403).json({ message: BLOKIRAN, blokiran: true });
  nastaviPrijavo(res, uporabnik);
  zabeleziDogodek(req, "prijava", uporabnik);
  res.status(200).json(uporabnik);
};

// POST /api/pozabljeno-geslo  { email }  → e-pošta s povezavo za novo geslo (velja 1 uro).
// Odgovor je vedno enak, da se ne da ugotoviti, kateri e-naslovi imajo račun.
const PONASTAVITEV_VELJA_MS = 60 * 60 * 1000;
const pozabljenoGeslo = async (req, res) => {
  const { email } = req.body ?? {};
  if (typeof email === "string" && email.length <= 254 && EMAIL.test(email.trim())) {
    const uporabnik = await Uporabnik.findOne({ email: email.toLowerCase().trim() });
    if (uporabnik && !uporabnik.blokiran) {
      const zeton = crypto.randomBytes(32).toString("base64url");
      uporabnik.ponastavitevHash = hash(zeton);
      uporabnik.ponastavitevVelja = new Date(Date.now() + PONASTAVITEV_VELJA_MS);
      await uporabnik.save();
      const povezava = `${javniUrl(req)}/ponastavi-geslo.html?zeton=${zeton}`;
      try {
        await posljiPonastavitev(uporabnik, povezava);
      } catch (err) {
        console.error(`E-pošte za ponastavitev gesla (${uporabnik.email}) ni bilo mogoče poslati: ${err.message}`);
      }
    }
  }
  res.status(200).json({ message: "Če račun s tem e-naslovom obstaja, smo ti poslali povezavo za novo geslo." });
};

// POST /api/ponastavi-geslo  { zeton, geslo }  → nastavi novo geslo, odjavi vse naprave in prijavi.
// Ker je povezava prišla na e-naslov, je s tem e-naslov tudi potrjen.
const ponastaviGeslo = async (req, res) => {
  const { zeton, geslo } = req.body ?? {};
  if (typeof zeton !== "string" || zeton.length < 20 || zeton.length > 100)
    return res.status(400).json({ message: "Povezava ni veljavna." });
  const napaka = napakaGesla(geslo);
  if (napaka) return res.status(400).json({ message: napaka, geslo: true });
  const uporabnik = await Uporabnik.findOne({ ponastavitevHash: hash(zeton) }).select("+ponastavitevVelja +gesloHash");
  if (!uporabnik || !(uporabnik.ponastavitevVelja > new Date()))
    return res.status(400).json({ message: "Povezava ni veljavna ali je potekla. Zahtevaj novo." });
  if (uporabnik.blokiran) return res.status(403).json({ message: BLOKIRAN, blokiran: true });
  await uporabnik.nastaviGeslo(geslo);
  uporabnik.ponastavitevHash = undefined;
  uporabnik.ponastavitevVelja = undefined;
  uporabnik.emailPotrjen = true;
  uporabnik.potrditevHash = undefined;
  uporabnik.potrditevVelja = undefined;
  uporabnik.sejaVerzija = (uporabnik.sejaVerzija ?? 0) + 1;
  await uporabnik.save();
  nastaviPrijavo(res, uporabnik);
  zabeleziDogodek(req, "prijava", uporabnik);
  res.status(200).json(uporabnik);
};

// POST /api/odjava
const odjava = (req, res) => {
  pobrisiPrijavo(res);
  res.status(204).end();
};

// GET /api/jaz  (admin: true, če je uporabnik admin, da glava pokaže povezavo na admin stran)
// GET /api/jaz?gost=1  gost dobi 200 in null namesto 401 (da brskalnik ne izpiše napake)
const jaz = (req, res) => {
  if (!req.uporabnik) {
    if (req.query.gost === "1") return res.status(200).json(null);
    return res.status(401).json({ message: "Za to se moraš prijaviti." });
  }
  const u = req.uporabnik.toJSON();
  if (jeAdmin(req.uporabnik)) u.admin = true;
  res.status(200).json(u);
};

export default { preveriUporabniskoIme, registracija, potrdiEmail, ponovnoPotrditev, pozabljenoGeslo, ponastaviGeslo, prijava, odjava, jaz };
