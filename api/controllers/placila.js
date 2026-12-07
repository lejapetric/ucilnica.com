// api/controllers/placila.js
import Uporabnik from "../models/uporabnik.js";
import { javniNaslov } from "../utils/seo.js";
import {
  stripeKlient, cenaId, paketZaCeno, podaljsaj, kasnejsi, OBDOBJA, PLACLJIVI_PAKETI,
  preveriPodatkeZaRacun, stripeNaslov, NapakaPodatkov, DRZAVE,
} from "../utils/placila.js";

const javniUrl = (req) => javniNaslov(req);

function zahtevajStripe(res) {
  const stripe = stripeKlient();
  if (!stripe) res.status(503).json({ message: "Plačila trenutno niso na voljo." });
  return stripe;
}

// GET /api/placila/cenik  → { osnovni: { mesecno: { znesek, valuta }, ... }, premium: { ... } }
let cenik = null;
let cenikOb = 0;
const CENIK_TTL = 60 * 60 * 1000;

const cenikGet = async (req, res) => {
  const stripe = zahtevajStripe(res);
  if (!stripe) return;
  if (!cenik || Date.now() - cenikOb > CENIK_TTL) {
    const nov = {};
    for (const paket of PLACLJIVI_PAKETI) {
      nov[paket] = {};
      for (const [obdobje, { naziv }] of Object.entries(OBDOBJA)) {
        const id = cenaId(paket, obdobje);
        if (!id) continue;
        const cena = await stripe.prices.retrieve(id);
        nov[paket][obdobje] = { naziv, znesek: cena.unit_amount / 100, valuta: cena.currency };
      }
    }
    cenik = nov;
    cenikOb = Date.now();
  }
  res.status(200).json(cenik);
};

// GET /api/placila/podatki  → shranjeni podatki za račun (za izpolnitev obrazca) in zgodovina plačil
const podatkiGet = async (req, res) => {
  const u = await Uporabnik.findById(req.uporabnik._id).select("podatkiZaRacun placila").lean();
  const { soglasjeOb, ...podatki } = u?.podatkiZaRacun ?? {};
  res.status(200).json({
    podatki: u?.podatkiZaRacun
      ? podatki
      : { ime: [req.uporabnik.ime, req.uporabnik.priimek].filter(Boolean).join(" "), email: req.uporabnik.email, drzava: "SI" },
    drzave: DRZAVE,
    placila: (u?.placila ?? []).slice(-20).reverse(),
  });
};

// Stripe kupec z imenom, naslovom in davčno številko plačnika (te so potem na vseh računih)
function stripeKupecPodatki(uporabnik, p, obstaja) {
  const polja = [
    p.podjetje && { name: "Podjetje", value: p.podjetje.slice(0, 140) },
    p.davcna && { name: "Davčna številka", value: p.davcna },
  ].filter(Boolean);
  return {
    email: p.email,
    name: p.podjetje || p.ime,
    address: stripeNaslov(p),
    // "" pri obstoječem kupcu pobriše prej vpisano podjetje/davčno
    ...((polja.length || obstaja) && { invoice_settings: { custom_fields: polja.length ? polja : "" } }),
    preferred_locales: ["sl"],
    metadata: { uporabnik: String(uporabnik._id), placnik: p.ime, davcna: p.davcna || "" },
  };
}

// POST /api/placila/checkout  { paket, obdobje, podatki: { ime, email, ulica, posta, kraj, drzava,
//   podjetje?, davcna?, pogoji: true, odstop: true } }  → { url } na Stripe Checkout
const checkout = async (req, res) => {
  const stripe = zahtevajStripe(res);
  if (!stripe) return;
  const { paket, obdobje, podatki: vhod } = req.body ?? {};
  if (!PLACLJIVI_PAKETI.includes(paket) || !Object.hasOwn(OBDOBJA, obdobje))
    return res.status(400).json({ message: "Neznan paket ali obdobje." });
  const cena = cenaId(paket, obdobje);
  if (!cena) return res.status(400).json({ message: "Ta paket še ni na voljo." });
  let podatki;
  try {
    podatki = preveriPodatkeZaRacun(vhod);
  } catch (napaka) {
    if (napaka instanceof NapakaPodatkov) return res.status(400).json({ message: napaka.message });
    throw napaka;
  }

  // Podatke shranimo pri nas (za račune) in pri Stripe kupcu, da so na vseh računih
  const uporabnik = req.uporabnik;
  const zaStripe = stripeKupecPodatki(uporabnik, podatki, Boolean(uporabnik.stripeKupec));
  if (uporabnik.stripeKupec) {
    await stripe.customers.update(uporabnik.stripeKupec, zaStripe);
  } else {
    const kupec = await stripe.customers.create(zaStripe);
    uporabnik.stripeKupec = kupec.id;
  }
  await Uporabnik.updateOne(
    { _id: uporabnik._id },
    { $set: { stripeKupec: uporabnik.stripeKupec, podatkiZaRacun: { ...podatki, soglasjeOb: new Date() } } }
  );

  const url = javniUrl(req);
  const narocnina = OBDOBJA[obdobje].narocnina;
  const seja = await stripe.checkout.sessions.create({
    mode: narocnina ? "subscription" : "payment",
    customer: uporabnik.stripeKupec,
    client_reference_id: String(uporabnik._id),
    line_items: [{ price: cena, quantity: 1 }],
    metadata: { uporabnik: String(uporabnik._id), paket, obdobje },
    // Enkratno plačilo: Stripe naredi račun (PDF) in ga pošlje na e-naslov za račun
    ...(!narocnina && { invoice_creation: { enabled: true, invoice_data: { metadata: { paket, obdobje } } } }),
    locale: "sl",
    success_url: `${url}/narocnina.html?uspeh=1`,
    cancel_url: `${url}/narocnina.html`,
  });
  res.status(200).json({ url: seja.url });
};

// POST /api/placila/portal  → { url } na Stripe portal (preklic, kartica, računi)
const portal = async (req, res) => {
  const stripe = zahtevajStripe(res);
  if (!stripe) return;
  if (!req.uporabnik.stripeKupec)
    return res.status(400).json({ message: "Nimaš še nobenega plačila." });
  const seja = await stripe.billingPortal.sessions.create({
    customer: req.uporabnik.stripeKupec,
    return_url: `${javniUrl(req)}/narocnina.html`,
  });
  res.status(200).json({ url: seja.url });
};

// Zapiše plačilo v zgodovino uporabnika (vsako samo enkrat)
async function zapisiPlacilo(filter, placilo) {
  await Uporabnik.updateOne(
    { ...filter, "placila.stripeId": { $ne: placilo.stripeId } },
    { $push: { placila: { ...placilo, datum: placilo.datum ?? new Date() } } }
  );
}

// Enkratno plačilo (šolsko leto): +10 mesecev, vsako plačilo samo enkrat
async function obdelajEnkratnoPlacilo(seja) {
  const { uporabnik: id, paket, obdobje } = seja.metadata ?? {};
  const meseci = OBDOBJA[obdobje]?.meseci;
  if (!id || !PLACLJIVI_PAKETI.includes(paket) || !meseci) return;
  const uporabnik = await Uporabnik.findById(id);
  if (!uporabnik) return;
  await Uporabnik.updateOne(
    { _id: uporabnik._id, obdelanaPlacila: { $ne: seja.id } },
    {
      $set: { paket, paketVelja: podaljsaj(uporabnik.paketVelja, meseci) },
      $push: { obdelanaPlacila: seja.id },
    }
  );
  await zapisiPlacilo({ _id: uporabnik._id }, {
    stripeId: seja.id, znesek: (seja.amount_total ?? 0) / 100, valuta: seja.currency,
    paket, obdobje, racun: typeof seja.invoice === "string" ? seja.invoice : seja.invoice?.id,
  });
}

// Plačan račun naročnine (prvi in vsak naslednji): dostop do konca obdobja računa
async function obdelajRacun(racun) {
  const uporabnik = await Uporabnik.findOne({ stripeKupec: racun.customer });
  const vrstica = racun.lines?.data?.[0];
  const placano = paketZaCeno(vrstica?.pricing?.price_details?.price);
  // Račune enkratnih plačil (invoice_creation) obdela že checkout.session.completed
  if (!uporabnik || !placano || !OBDOBJA[placano.obdobje].narocnina || !vrstica?.period?.end) return;
  const konec = new Date(vrstica.period.end * 1000);
  await Uporabnik.updateOne(
    { _id: uporabnik._id },
    { $set: { paket: placano.paket, paketVelja: kasnejsi(uporabnik.paketVelja, konec) } }
  );
  await zapisiPlacilo({ _id: uporabnik._id }, {
    stripeId: racun.id, znesek: (racun.amount_paid ?? 0) / 100, valuta: racun.currency,
    paket: placano.paket, obdobje: placano.obdobje, racun: racun.hosted_invoice_url,
    datum: racun.status_transitions?.paid_at ? new Date(racun.status_transitions.paid_at * 1000) : undefined,
  });
}

// POST /api/placila/webhook  (Stripe kliče ta naslov; telo mora ostati surovo za podpis)
const webhook = async (req, res) => {
  const stripe = zahtevajStripe(res);
  if (!stripe) return;
  let dogodek;
  try {
    dogodek = stripe.webhooks.constructEvent(
      req.body, req.get("stripe-signature"), process.env.STRIPE_WEBHOOK_SECRET
    );
  } catch {
    return res.status(400).json({ message: "Neveljaven podpis." });
  }

  const objekt = dogodek.data.object;
  if (dogodek.type === "checkout.session.completed" && objekt.mode === "payment" && objekt.payment_status === "paid")
    await obdelajEnkratnoPlacilo(objekt);
  else if (dogodek.type === "invoice.paid")
    await obdelajRacun(objekt);

  res.status(200).json({ prejeto: true });
};

export default { cenikGet, podatkiGet, checkout, portal, webhook };
