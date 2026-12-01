// api/controllers/admin.js
// Admin stran: statistika obiskov in uporabnikov, seznam uporabnikov, urejanje podatkov,
// blokiranje, odjava z vseh naprav in izbris računa. Vse spremembe se zapišejo v dnevnik.
// Dostop: samo e-naslovi v ADMIN_EMAIL (middleware zahtevajAdmina).
import mongoose from "mongoose";
import Uporabnik, { TIPI_SOL, RAVNI } from "../models/uporabnik.js";
import Obisk from "../models/obisk.js";
import Napredek from "../models/napredek.js";
import Ustni from "../models/ustni.js";
import AdminDnevnik from "../models/admin-dnevnik.js";
import { PAKETI } from "../utils/dostop.js";
import { jeAdmin, adminEmaili } from "../utils/admin.js";
import { dan, izprazniObiske } from "../utils/obiski.js";
import { Napaka, besedilo, celo, izbira, izbrisiRacun } from "./profil.js";

const DAN_MS = 24 * 60 * 60 * 1000;
const NA_STRAN = 50;
const ID = /^[a-f0-9]{24}$/i;
const CASOVNI_PAS = "Europe/Ljubljana";

// Podatki, ki jih admin vidi v seznamu in podrobnostih (brez gesla, žetonov in slike)
const POLJA =
  "ime priimek email emailPotrjen starost tipSole letnik letoMature ravenMatematike sola " +
  "paket paketVelja blokiran blokiranRazlog blokiranOb zadnjiObisk createdAt updatedAt";

const SKRITO = [
  "gesloHash",
  "potrditevHash",
  "potrditevVelja",
  "obdelanaPlacila",
  "stripeKupec",
  "sejaVerzija",
  "slika",
  "__v",
];
const zaAdmina = (vhod) => {
  const u = { ...vhod };
  for (const k of SKRITO) delete u[k];
  return {
    ...u,
    emailPotrjen: u.emailPotrjen !== false,
    admin: adminEmaili().has(String(u.email).toLowerCase()) && u.emailPotrjen !== false,
  };
};

const ubezi = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");

// Zadnjih n dni kot ["2026-11-02", …, "2026-12-01"]
function zadnjiDnevi(n, zdaj = new Date()) {
  const dnevi = new Set();
  for (let i = n + 1; i >= 0; i--) dnevi.add(dan(new Date(zdaj.getTime() - i * DAN_MS)));
  return [...dnevi].slice(-n);
}

async function zapisiVDnevnik(req, akcija, u, podrobnosti = "") {
  try {
    await AdminDnevnik.create({ admin: req.uporabnik.email, akcija, uporabnik: u._id, email: u.email, podrobnosti });
  } catch (err) {
    console.error(`Admin dnevnik: ${err.message}`);
  }
}

// Uporabnik iz :id ali odgovor 404
async function najdi(req, res, polja = "") {
  const id = String(req.params.id);
  const u = ID.test(id) ? await Uporabnik.findById(id).select(polja) : null;
  if (!u) res.status(404).json({ message: "Uporabnik ne obstaja." });
  return u;
}

// Drugega admina (ali sebe) ni mogoče blokirati, odjaviti ali izbrisati
function zasciten(req, res, u) {
  if (String(u._id) === String(req.uporabnik._id)) {
    res.status(400).json({ message: "Tega ne moreš narediti svojemu računu." });
    return true;
  }
  if (jeAdmin(u)) {
    res.status(400).json({ message: "Tega ne moreš narediti drugemu adminu (najprej ga odstrani iz ADMIN_EMAIL)." });
    return true;
  }
  return false;
}

// GET /api/admin/statistika
const statistika = async (req, res) => {
  await izprazniObiske(); // da so današnje številke sveže
  const zdaj = new Date();
  const dnevi = zadnjiDnevi(30, zdaj);
  const danes = dnevi.at(-1);
  const pred = (dni) => new Date(zdaj.getTime() - dni * DAN_MS);
  const potrjen = { emailPotrjen: { $ne: false } };

  const [
    obiskiPoDnevih,
    registracijePoDnevih,
    skupaj,
    nepotrjeni,
    blokirani,
    aktivni7,
    aktivni30,
    novi7,
    novi30,
    paketi,
  ] = await Promise.all([
    Obisk.aggregate([
      { $match: { dan: { $gte: dnevi[0] } } },
      {
        $group: {
          _id: "$dan",
          obiskovalci: { $sum: 1 },
          prijavljeni: { $sum: { $cond: [{ $ifNull: ["$uporabnik", false] }, 1, 0] } },
          ogledi: { $sum: "$ogledi" },
        },
      },
    ]),
    Uporabnik.aggregate([
      { $match: { createdAt: { $gte: pred(32) } } },
      {
        $group: {
          _id: { $dateToString: { format: "%Y-%m-%d", date: "$createdAt", timezone: CASOVNI_PAS } },
          n: { $sum: 1 },
        },
      },
    ]),
    Uporabnik.countDocuments({}),
    Uporabnik.countDocuments({ emailPotrjen: false }),
    Uporabnik.countDocuments({ blokiran: true }),
    Uporabnik.countDocuments({ zadnjiObisk: { $gte: pred(7) } }),
    Uporabnik.countDocuments({ zadnjiObisk: { $gte: pred(30) } }),
    Uporabnik.countDocuments({ ...potrjen, createdAt: { $gte: pred(7) } }),
    Uporabnik.countDocuments({ ...potrjen, createdAt: { $gte: pred(30) } }),
    Uporabnik.aggregate([
      {
        $match: { paket: { $in: ["osnovni", "premium"] }, $or: [{ paketVelja: null }, { paketVelja: { $gte: zdaj } }] },
      },
      { $group: { _id: "$paket", n: { $sum: 1 } } },
    ]),
  ]);

  const obiski = new Map(obiskiPoDnevih.map((o) => [o._id, o]));
  const registracije = new Map(registracijePoDnevih.map((r) => [r._id, r.n]));
  const poDnevih = dnevi.map((d) => ({
    dan: d,
    obiskovalci: obiski.get(d)?.obiskovalci ?? 0,
    prijavljeni: obiski.get(d)?.prijavljeni ?? 0,
    ogledi: obiski.get(d)?.ogledi ?? 0,
    registracije: registracije.get(d) ?? 0,
  }));
  const zadnjih7 = poDnevih.slice(-7);
  const vsota = (sez, k) => sez.reduce((s, d) => s + d[k], 0);
  const placljivi = Object.fromEntries(paketi.map((p) => [p._id, p.n]));

  res.status(200).json({
    danes: poDnevih.at(-1) ?? { dan: danes, obiskovalci: 0, prijavljeni: 0, ogledi: 0, registracije: 0 },
    zadnjih7: { obiskovalci: vsota(zadnjih7, "obiskovalci"), ogledi: vsota(zadnjih7, "ogledi") },
    uporabniki: {
      skupaj,
      potrjeni: skupaj - nepotrjeni,
      nepotrjeni,
      blokirani,
      aktivniDanes: poDnevih.at(-1)?.prijavljeni ?? 0,
      aktivni7,
      aktivni30,
      novi7,
      novi30,
      osnovni: placljivi.osnovni ?? 0,
      premium: placljivi.premium ?? 0,
    },
    poDnevih,
  });
};

// GET /api/admin/uporabniki?q=&filter=vsi|aktivni|blokirani|nepotrjeni|placljivi&razvrsti=novi|aktivni|ime&stran=1
const FILTRI = {
  vsi: () => ({}),
  aktivni: () => ({ zadnjiObisk: { $gte: new Date(Date.now() - 30 * DAN_MS) } }),
  blokirani: () => ({ blokiran: true }),
  nepotrjeni: () => ({ emailPotrjen: false }),
  placljivi: () => ({ paket: { $in: ["osnovni", "premium"] } }),
};
const RAZVRSTI = {
  novi: { createdAt: -1 },
  aktivni: { zadnjiObisk: -1, createdAt: -1 },
  ime: { priimek: 1, ime: 1 },
};

const seznam = async (req, res) => {
  const q = typeof req.query.q === "string" ? req.query.q.trim().slice(0, 100) : "";
  const filter = FILTRI[String(req.query.filter)] ?? FILTRI.vsi;
  const razvrsti = RAZVRSTI[String(req.query.razvrsti)] ?? RAZVRSTI.novi;
  const stran = Math.max(1, Math.min(10_000, Number.parseInt(req.query.stran, 10) || 1));

  const pogoj = filter();
  if (q) {
    const izraz = new RegExp(ubezi(q), "i");
    const ali = [{ email: izraz }, { ime: izraz }, { priimek: izraz }, { sola: izraz }];
    if (ID.test(q)) ali.push({ _id: q });
    // "Ana Novak": ime in priimek skupaj
    const [ime, ...ostalo] = q.split(/\s+/);
    if (ostalo.length)
      ali.push({ ime: new RegExp(`^${ubezi(ime)}`, "i"), priimek: new RegExp(`^${ubezi(ostalo.join(" "))}`, "i") });
    pogoj.$or = ali;
  }

  const [uporabniki, skupaj] = await Promise.all([
    Uporabnik.find(pogoj)
      .select(POLJA)
      .sort(razvrsti)
      .skip((stran - 1) * NA_STRAN)
      .limit(NA_STRAN)
      .lean(),
    Uporabnik.countDocuments(pogoj),
  ]);
  res.status(200).json({
    uporabniki: uporabniki.map(zaAdmina),
    skupaj,
    stran,
    strani: Math.max(1, Math.ceil(skupaj / NA_STRAN)),
  });
};

// GET /api/admin/uporabniki/:id  (podatki in kratek povzetek dejavnosti)
const podrobnosti = async (req, res) => {
  const id = String(req.params.id);
  if (!ID.test(id)) return res.status(404).json({ message: "Uporabnik ne obstaja." });
  const u = await Uporabnik.findById(id)
    .select(POLJA + " stripeKupec")
    .lean();
  if (!u) return res.status(404).json({ message: "Uporabnik ne obstaja." });
  const oid = new mongoose.Types.ObjectId(id);
  const [naloge, resene, ustni, obiski, dnevnik] = await Promise.all([
    Napredek.countDocuments({ uporabnik: oid }),
    Napredek.countDocuments({ uporabnik: oid, reseno: true }),
    Ustni.countDocuments({ uporabnik: oid }),
    Obisk.aggregate([
      { $match: { uporabnik: oid, dan: { $gte: zadnjiDnevi(30)[0] } } },
      { $group: { _id: null, dni: { $sum: 1 }, ogledi: { $sum: "$ogledi" } } },
    ]),
    AdminDnevnik.find({ uporabnik: oid }).sort({ cas: -1 }).limit(20).lean(),
  ]);
  const { stripeKupec, ...ostalo } = u;
  res.status(200).json({
    ...zaAdmina(ostalo),
    stripe: Boolean(stripeKupec),
    dejavnost: {
      naloge,
      resene,
      ustni,
      dniObiska30: obiski[0]?.dni ?? 0,
      ogledi30: obiski[0]?.ogledi ?? 0,
    },
    dnevnik,
  });
};

// PATCH /api/admin/uporabniki/:id
//   { ime?, priimek?, starost?, sola?, tipSole?, letnik?, letoMature?, ravenMatematike?,
//     paket?, paketVelja? ("2027-06-30" ali null = brez omejitve), emailPotrjen?: true }
const uredi = async (req, res) => {
  const u = await najdi(req, res);
  if (!u) return;
  const p = req.body ?? {};
  const spremembe = [];
  const nastavi = (polje, vrednost) => {
    const prej = u[polje] instanceof Date ? u[polje].toISOString().slice(0, 10) : u[polje];
    const potem = vrednost instanceof Date ? vrednost.toISOString().slice(0, 10) : vrednost;
    if (String(prej ?? "") !== String(potem ?? "")) spremembe.push(`${polje}: ${prej ?? "—"} → ${potem ?? "—"}`);
    u[polje] = vrednost;
  };
  try {
    if ("ime" in p) nastavi("ime", besedilo(p.ime, "Ime", 100, true));
    if ("priimek" in p) nastavi("priimek", besedilo(p.priimek, "Priimek", 100));
    if ("sola" in p) nastavi("sola", besedilo(p.sola, "Šola", 120));
    if ("starost" in p) nastavi("starost", celo(p.starost, "Starost", 10, 120));
    if ("letnik" in p) nastavi("letnik", celo(p.letnik, "Letnik", 1, 4));
    if ("letoMature" in p) nastavi("letoMature", celo(p.letoMature, "Leto mature", 2000, 2100));
    if ("tipSole" in p) nastavi("tipSole", izbira(p.tipSole, "Tip šole", TIPI_SOL) ?? "gimnazija");
    if ("ravenMatematike" in p) nastavi("ravenMatematike", izbira(p.ravenMatematike, "Raven matematike", RAVNI));
    if ("paket" in p) nastavi("paket", izbira(p.paket, "Paket", PAKETI) ?? "brezplacno");
    if ("paketVelja" in p) {
      if (p.paketVelja === null || p.paketVelja === "") nastavi("paketVelja", undefined);
      else {
        const d =
          typeof p.paketVelja === "string" && /^\d{4}-\d{2}-\d{2}$/.test(p.paketVelja)
            ? new Date(`${p.paketVelja}T23:59:59Z`)
            : null;
        if (!d || Number.isNaN(d.getTime())) throw new Napaka("Datum veljavnosti paketa ni veljaven.");
        nastavi("paketVelja", d);
      }
    }
    if ("emailPotrjen" in p) {
      if (p.emailPotrjen !== true) throw new Napaka("E-naslov lahko samo ročno potrdiš.");
      if (u.emailPotrjen === false) {
        u.emailPotrjen = true;
        u.potrditevHash = undefined;
        u.potrditevVelja = undefined;
        spremembe.push("e-naslov ročno potrjen");
      }
    }
  } catch (err) {
    if (err instanceof Napaka) return res.status(400).json({ message: err.message });
    throw err;
  }
  await u.save();
  if (spremembe.length) await zapisiVDnevnik(req, "uredi", u, spremembe.join("; "));
  res.status(200).json(zaAdmina(u.toObject()));
};

// POST /api/admin/uporabniki/:id/blokiraj  { razlog? }
// Blokiran uporabnik se ne more prijaviti, vse njegove prijave (piškotki) prenehajo veljati.
const blokiraj = async (req, res) => {
  const u = await najdi(req, res);
  if (!u || zasciten(req, res, u)) return;
  const razlog = typeof req.body?.razlog === "string" ? req.body.razlog.trim().slice(0, 300) : "";
  u.blokiran = true;
  u.blokiranRazlog = razlog || undefined;
  u.blokiranOb = new Date();
  u.sejaVerzija = (u.sejaVerzija ?? 0) + 1;
  await u.save();
  await zapisiVDnevnik(req, "blokiraj", u, razlog);
  res.status(200).json(zaAdmina(u.toObject()));
};

// POST /api/admin/uporabniki/:id/odblokiraj
const odblokiraj = async (req, res) => {
  const u = await najdi(req, res);
  if (!u) return;
  u.blokiran = false;
  u.blokiranRazlog = undefined;
  u.blokiranOb = undefined;
  await u.save();
  await zapisiVDnevnik(req, "odblokiraj", u);
  res.status(200).json(zaAdmina(u.toObject()));
};

// POST /api/admin/uporabniki/:id/odjavi  → odjava z vseh naprav
const odjavi = async (req, res) => {
  const u = await najdi(req, res);
  if (!u || zasciten(req, res, u)) return;
  u.sejaVerzija = (u.sejaVerzija ?? 0) + 1;
  await u.save();
  await zapisiVDnevnik(req, "odjavi", u);
  res.status(200).json({ message: "Uporabnik je odjavljen z vseh naprav." });
};

// DELETE /api/admin/uporabniki/:id  { email }  → izbris računa in vseh podatkov
// Za potrditev mora admin vpisati e-naslov uporabnika (zaščita pred napačnim klikom).
const izbrisi = async (req, res) => {
  const u = await najdi(req, res);
  if (!u || zasciten(req, res, u)) return;
  const email = typeof req.body?.email === "string" ? req.body.email.trim().toLowerCase() : "";
  if (email !== u.email) return res.status(400).json({ message: "Za potrditev vpiši e-naslov uporabnika." });
  if (
    u.stripeKupec &&
    ["osnovni", "premium"].includes(u.paket) &&
    !(u.paketVelja && u.paketVelja < new Date()) &&
    req.body?.kljubPaketu !== true
  )
    return res.status(409).json({
      message: "Uporabnik ima plačan paket. Naročnino najprej prekliči v Stripe, nato potrdi izbris.",
      paket: true,
    });
  await izbrisiRacun(u._id);
  await zapisiVDnevnik(req, "izbrisi", u);
  res.status(204).end();
};

// GET /api/admin/dnevnik?stran=1
const dnevnik = async (req, res) => {
  const stran = Math.max(1, Math.min(10_000, Number.parseInt(req.query.stran, 10) || 1));
  const [zapisi, skupaj] = await Promise.all([
    AdminDnevnik.find({})
      .sort({ cas: -1 })
      .skip((stran - 1) * NA_STRAN)
      .limit(NA_STRAN)
      .lean(),
    AdminDnevnik.countDocuments({}),
  ]);
  res.status(200).json({ zapisi, skupaj, stran, strani: Math.max(1, Math.ceil(skupaj / NA_STRAN)) });
};

export default { statistika, seznam, podrobnosti, uredi, blokiraj, odblokiraj, odjavi, izbrisi, dnevnik };
