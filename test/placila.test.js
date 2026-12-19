// Plačila: checkout, webhook (podpis, enkratno plačilo, naročnina). Stripe in baza sta nadomeščena.
import { test, before, after } from "node:test";
import assert from "node:assert/strict";
import mongoose from "mongoose";

process.env.JWT_SECRET = "testna-skrivnost";
process.env.NAROCNINA = "1";
process.env.STRIPE_SECRET_KEY = "sk_test_nadomestek";
process.env.STRIPE_WEBHOOK_SECRET = "whsec_test";
process.env.STRIPE_CENA_OSNOVNI_MESECNO = "price_osnovni_mesecno";
process.env.STRIPE_CENA_PREMIUM_SOLSKO = "price_premium_solsko";

const { default: app } = await import("../app.js");
const { default: Uporabnik } = await import("../api/models/uporabnik.js");
const { stripeKlient, podaljsaj } = await import("../api/utils/placila.js");
const { nastaviPrijavo } = await import("../api/utils/zeton.js");

// --- nadomestna baza ---
const ana = new Uporabnik({ ime: "Ana", email: "ana@primer.si", gesloHash: "x" });
ana.obdelanaPlacila = [];
const baza = [ana];
const najdi = (f) => baza.find((u) => Object.entries(f).every(([k, v]) => String(u[k]) === String(v))) ?? null;
Uporabnik.findById = async (id) => najdi({ _id: id });
Uporabnik.findOne = async (f) => najdi(f);
Uporabnik.updateOne = async (f, u) => {
  const z = najdi({ _id: f._id });
  if (!z || (f.obdelanaPlacila?.$ne && z.obdelanaPlacila.includes(f.obdelanaPlacila.$ne))) return;
  const ze = f["placila.stripeId"]?.$ne;
  if (ze && (z.placila ?? []).some((p) => p.stripeId === ze)) return;
  Object.assign(z, u.$set);
  for (const [k, v] of Object.entries(u.$push ?? {})) {
    if (!z[k]) z[k] = [];
    z[k].push(v);
  }
};
Object.defineProperty(mongoose.connection, "readyState", { get: () => 1, configurable: true });

// --- nadomestni Stripe ---
const stripe = stripeKlient();
const klici = [];
stripe.customers.create = async (p) => (klici.push(["kupec", p]), { id: "cus_ana" });
stripe.customers.update = async (id, p) => (klici.push(["posodobi", id, p]), { id });
stripe.checkout.sessions.create = async (p) => (klici.push(["seja", p]), { url: "https://checkout.stripe.test/s" });

let server, url;
before(async () => {
  server = app.listen(0);
  await new Promise((r) => server.once("listening", r));
  url = `http://localhost:${server.address().port}/api`;
});
after(() => server.close());

function piskotek() {
  let c;
  nastaviPrijavo({ cookie: (k, v) => (c = `${k}=${v}`) }, ana);
  return c;
}

function posljiWebhook(dogodek, podpis) {
  const telo = JSON.stringify(dogodek);
  const header = podpis ?? stripe.webhooks.generateTestHeaderString({ payload: telo, secret: "whsec_test" });
  return fetch(`${url}/placila/webhook`, {
    method: "POST",
    headers: { "Content-Type": "application/json", "stripe-signature": header },
    body: telo,
  });
}

const PODATKI = {
  ime: "Mama Ana", email: "Mama@Primer.si", ulica: "Trubarjeva 1", posta: "1000", kraj: "Ljubljana",
  drzava: "SI", pogoji: true, odstop: true,
};
const postCheckout = (body, cookie) => fetch(`${url}/placila/checkout`, {
  method: "POST", headers: { "Content-Type": "application/json", ...(cookie && { cookie }) }, body: JSON.stringify(body),
});

test("checkout zahteva prijavo, preveri paket in ustvari kupca s podatki za račun", async () => {
  const post = postCheckout;
  assert.equal((await post({ paket: "osnovni", obdobje: "mesecno", podatki: PODATKI })).status, 401);
  assert.equal((await post({ paket: "zlati", obdobje: "mesecno", podatki: PODATKI }, piskotek())).status, 400);
  assert.equal((await post({ paket: "osnovni", obdobje: "letno", podatki: PODATKI }, piskotek())).status, 400); // cena ni nastavljena

  const res = await post({ paket: "osnovni", obdobje: "mesecno", podatki: PODATKI }, piskotek());
  assert.equal(res.status, 200);
  assert.equal((await res.json()).url, "https://checkout.stripe.test/s");
  assert.equal(ana.stripeKupec, "cus_ana");
  const kupec = klici.find(([k]) => k === "kupec")[1];
  assert.equal(kupec.email, "mama@primer.si");
  assert.equal(kupec.name, "Mama Ana");
  assert.deepEqual(kupec.address, { line1: "Trubarjeva 1", postal_code: "1000", city: "Ljubljana", country: "SI" });
  assert.equal(ana.podatkiZaRacun.kraj, "Ljubljana");
  assert.ok(ana.podatkiZaRacun.soglasjeOb instanceof Date);
  const seja = klici.find(([k]) => k === "seja")[1];
  assert.equal(seja.mode, "subscription");
  assert.equal(seja.customer, "cus_ana");
  assert.equal(seja.invoice_creation, undefined);
  assert.deepEqual(seja.line_items, [{ price: "price_osnovni_mesecno", quantity: 1 }]);
});

test("checkout zavrne manjkajoče podatke ali soglasja", async () => {
  const napaka = async (podatki) => {
    const res = await postCheckout({ paket: "osnovni", obdobje: "mesecno", podatki }, piskotek());
    assert.equal(res.status, 400);
    return (await res.json()).message;
  };
  assert.match(await napaka(undefined), /Vpiši/);
  assert.match(await napaka({ ...PODATKI, ulica: " " }), /ulico/);
  assert.match(await napaka({ ...PODATKI, email: "ni-naslov" }), /E-naslov/);
  assert.match(await napaka({ ...PODATKI, posta: "10000" }), /4 števke/);
  assert.match(await napaka({ ...PODATKI, drzava: "XX" }), /državo/);
  assert.match(await napaka({ ...PODATKI, davcna: "SI123" }), /Davčna/);
  assert.match(await napaka({ ...PODATKI, davcna: "SI12345678" }), /podjetja/);
  assert.match(await napaka({ ...PODATKI, pogoji: false }), /pogoje/);
  assert.match(await napaka({ ...PODATKI, odstop: "true" }), /odstopa/);
});

test("enkratno plačilo: obstoječ kupec se posodobi, Stripe naredi račun", async () => {
  klici.length = 0;
  const res = await postCheckout({
    paket: "premium", obdobje: "solsko",
    podatki: { ...PODATKI, podjetje: "Gimnazija Primer", davcna: "si 1234 5678" },
  }, piskotek());
  assert.equal(res.status, 200);
  assert.equal(klici.some(([k]) => k === "kupec"), false);
  const [, id, kupec] = klici.find(([k]) => k === "posodobi");
  assert.equal(id, "cus_ana");
  assert.equal(kupec.name, "Gimnazija Primer");
  assert.deepEqual(kupec.invoice_settings.custom_fields[1], { name: "Davčna številka", value: "SI12345678" });
  const seja = klici.find(([k]) => k === "seja")[1];
  assert.equal(seja.mode, "payment");
  assert.equal(seja.invoice_creation.enabled, true);
});

test("webhook zavrne napačen podpis", async () => {
  assert.equal((await posljiWebhook({ type: "invoice.paid" }, "t=1,v1=ponarejeno")).status, 400);
});

test("šolsko leto: +10 mesecev, ponovljen webhook se ne šteje dvakrat", async () => {
  const dogodek = {
    id: "evt_1", type: "checkout.session.completed",
    data: { object: { id: "cs_1", mode: "payment", payment_status: "paid", amount_total: 4900, currency: "eur",
      metadata: { uporabnik: String(ana._id), paket: "premium", obdobje: "solsko" } } },
  };
  assert.equal((await posljiWebhook(dogodek)).status, 200);
  const prvic = ana.paketVelja;
  assert.equal(ana.paket, "premium");
  assert.ok(Math.abs(prvic - podaljsaj(null, 10)) < 60_000);
  await posljiWebhook(dogodek);
  assert.equal(ana.paketVelja, prvic);
  assert.equal(ana.placila.length, 1);
  assert.deepEqual(
    { ...(ana.placila[0].toObject?.() ?? ana.placila[0]), datum: undefined },
    { stripeId: "cs_1", znesek: 49, valuta: "eur", paket: "premium", obdobje: "solsko", datum: undefined }
  );
});

test("račun enkratnega plačila ne podvoji plačila", async () => {
  const pred = ana.placila.length;
  await posljiWebhook({
    id: "evt_3", type: "invoice.paid",
    data: { object: { id: "in_enkratno", customer: "cus_ana", amount_paid: 4900, currency: "eur", lines: { data: [{
      period: { start: 1, end: 1 },
      pricing: { type: "price_details", price_details: { price: "price_premium_solsko", product: "prod_2" } },
    }] } } },
  });
  assert.equal(ana.placila.length, pred);
});

test("plačan račun naročnine nastavi paket do konca obdobja", async () => {
  ana.paket = "brezplacno";
  ana.paketVelja = undefined;
  const konec = Math.floor(Date.now() / 1000) + 30 * 24 * 3600;
  await posljiWebhook({
    id: "evt_2", type: "invoice.paid",
    data: { object: { id: "in_1", customer: "cus_ana", amount_paid: 499, currency: "eur",
      hosted_invoice_url: "https://invoice.stripe.com/i/1", lines: { data: [{
      period: { start: konec - 30 * 24 * 3600, end: konec },
      pricing: { type: "price_details", price_details: { price: "price_osnovni_mesecno", product: "prod_1" } },
    }] } } },
  });
  assert.equal(ana.paket, "osnovni");
  assert.equal(+ana.paketVelja, konec * 1000);
  const zadnje = ana.placila.at(-1);
  assert.equal(zadnje.stripeId, "in_1");
  assert.equal(zadnje.znesek, 4.99);
  assert.equal(zadnje.racun, "https://invoice.stripe.com/i/1");
});
