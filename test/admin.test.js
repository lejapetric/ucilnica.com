// Admin stran: kdo je admin (ADMIN_EMAIL), blokiranje, urejanje, izbris, statistika in štetje obiskov.
// Baza je nadomeščena s seznamom v pomnilniku (MongoDB v testih ni na voljo).
import { test, before, after, beforeEach } from "node:test";
import assert from "node:assert/strict";
import mongoose from "mongoose";
import jwt from "jsonwebtoken";

process.env.JWT_SECRET = "testna-skrivnost";
process.env.NODE_ENV ??= "test";
process.env.ADMIN_EMAIL = " Leja@Primer.si , drugi@primer.si";
const { default: app } = await import("../app.js");
const { default: Uporabnik } = await import("../api/models/uporabnik.js");
const { default: Obisk } = await import("../api/models/obisk.js");
const { default: Napredek } = await import("../api/models/napredek.js");
const { default: Ustni } = await import("../api/models/ustni.js");
const { default: Priprava } = await import("../api/models/priprava.js");
const { default: Branje } = await import("../api/models/branje.js");
const { default: AdminDnevnik } = await import("../api/models/admin-dnevnik.js");
const { default: Ogled } = await import("../api/models/ogled.js");
const { jeAdmin } = await import("../api/utils/admin.js");
const obiski = await import("../api/utils/obiski.js");
const { ponastaviOmejitve } = await import("../api/middleware/varnost.js");

const nov = (podatki) => new Uporabnik({ gesloHash: "x", ...podatki });
let baza, dnevnik, izbrisano;
let leja, drugi, ana, nepotrjen;

const zSelect = (v) => ({ select: () => zSelect(v), lean: () => v, then: (ok, err) => Promise.resolve(v).then(ok, err) });
Uporabnik.findById = (id) => zSelect(baza.find((u) => String(u._id) === String(id)) ?? null);
Uporabnik.findOne = (q) =>
  zSelect(baza.find((u) => (q.uporabniskoImeKljuc ? u.uporabniskoIme?.toLowerCase() === q.uporabniskoImeKljuc : u.email === q.email)) ?? null);
Uporabnik.prototype.save = async function () {
  return this;
};
Uporabnik.deleteOne = async (q) => void (baza = baza.filter((u) => String(u._id) !== String(q._id)));
for (const [ime, Model] of Object.entries({ Napredek, Ustni, Priprava, Branje, Obisk }))
  Model.deleteMany = async (q) => void izbrisano.push([ime, String(q.uporabnik)]);
AdminDnevnik.create = async (z) => void dnevnik.push(z);
Object.defineProperty(mongoose.connection, "readyState", { get: () => 1, configurable: true });

beforeEach(async () => {
  leja = nov({ ime: "Leja", uporabniskoIme: "Leja", email: "leja@primer.si" });
  drugi = nov({ ime: "Drugi", email: "drugi@primer.si" });
  ana = nov({ ime: "Ana", priimek: "Novak", email: "ana@primer.si" });
  nepotrjen = nov({ ime: "Neža", email: "neza@primer.si", emailPotrjen: false });
  await ana.nastaviGeslo("Geslo1234");
  baza = [leja, drugi, ana, nepotrjen];
  dnevnik = [];
  izbrisano = [];
  ponastaviOmejitve();
});

let server, url;
before(async () => {
  server = app.listen(0);
  await new Promise((r) => server.once("listening", r));
  url = `http://localhost:${server.address().port}`;
});
after(() => server.close());

const piskotek = (u) =>
  `piflar_zeton=${jwt.sign({ sub: String(u._id), v: u.sejaVerzija ?? 0 }, process.env.JWT_SECRET, { algorithm: "HS256" })}`;
const zahteva = (metoda, pot, u, telo) =>
  fetch(url + "/api" + pot, {
    method: metoda,
    headers: { ...(u ? { Cookie: piskotek(u) } : {}), ...(telo ? { "Content-Type": "application/json" } : {}) },
    body: telo ? JSON.stringify(telo) : undefined,
  });

test("admin je samo potrjen e-naslov iz ADMIN_EMAIL (velike črke in presledki ne motijo)", () => {
  assert.equal(jeAdmin(nov({ ime: "L", email: "leja@primer.si" })), true);
  assert.equal(jeAdmin(nov({ ime: "D", email: "drugi@primer.si" })), true);
  assert.equal(jeAdmin(nov({ ime: "A", email: "ana@primer.si" })), false);
  assert.equal(jeAdmin(nov({ ime: "L", email: "leja@primer.si", emailPotrjen: false })), false, "nepotrjen ni admin");
  assert.equal(jeAdmin(nov({ ime: "L", email: "leja@primer.si", blokiran: true })), false);
  assert.equal(jeAdmin(null), false);
});

test("admin API: gost dobi 401, navaden uporabnik 404, admin dostop", async () => {
  assert.equal((await zahteva("GET", "/admin/dnevnik")).status, 401);
  assert.equal((await zahteva("GET", "/admin/dnevnik", ana)).status, 404);
  assert.equal((await zahteva("POST", "/admin/uporabniki/" + leja._id + "/blokiraj", ana, {})).status, 404);
  AdminDnevnik.find = () => ({ sort: () => ({ skip: () => ({ limit: () => ({ lean: async () => [] }) }) }) });
  AdminDnevnik.countDocuments = async () => 0;
  const res = await zahteva("GET", "/admin/dnevnik", leja);
  assert.equal(res.status, 200);
  assert.deepEqual(await res.json(), { zapisi: [], skupaj: 0, stran: 1, strani: 1 });
});

test("/api/jaz pove, ali je uporabnik admin", async () => {
  assert.equal((await (await zahteva("GET", "/jaz", leja)).json()).admin, true);
  assert.equal((await (await zahteva("GET", "/jaz", ana)).json()).admin, undefined);
});

test("blokiranje: odjavi z vseh naprav, prepreči prijavo, zapiše v dnevnik; odblokiranje", async () => {
  const stariPiskotek = piskotek(ana);
  const res = await zahteva("POST", `/admin/uporabniki/${ana._id}/blokiraj`, leja, { razlog: "  spam  " });
  assert.equal(res.status, 200);
  const odg = await res.json();
  assert.equal(odg.blokiran, true);
  assert.equal(odg.blokiranRazlog, "spam");
  assert.equal("sejaVerzija" in odg, false, "admin ne vidi notranjih polj");
  assert.equal(ana.sejaVerzija, 1);
  assert.deepEqual(
    dnevnik.map((z) => [z.admin, z.akcija, z.email, z.podrobnosti]),
    [["leja@primer.si", "blokiraj", "ana@primer.si", "spam"]]
  );

  // star piškotek ne velja, nov (s pravo različico) tudi ne, ker je račun blokiran
  assert.equal((await fetch(url + "/api/jaz", { headers: { Cookie: stariPiskotek } })).status, 401);
  assert.equal((await zahteva("GET", "/jaz", ana)).status, 401);
  // gost z ?gost=1: 200 in null (brez napake v konzoli)
  const gost = await fetch(url + "/api/jaz?gost=1");
  assert.equal(gost.status, 200);
  assert.equal(await gost.json(), null);
  // prijava s pravim geslom: 403 z razlogom
  const prijava = await zahteva("POST", "/prijava", null, { email: "ana@primer.si", geslo: "Geslo1234" });
  assert.equal(prijava.status, 403);
  assert.equal((await prijava.json()).blokiran, true);
  // z napačnim geslom ne izda, da je blokiran
  assert.equal((await zahteva("POST", "/prijava", null, { email: "ana@primer.si", geslo: "Napacno123" })).status, 401);

  const odbl = await zahteva("POST", `/admin/uporabniki/${ana._id}/odblokiraj`, leja, {});
  assert.equal(odbl.status, 200);
  assert.equal(ana.blokiran, false);
  assert.equal(ana.blokiranRazlog, undefined);
  assert.equal((await zahteva("POST", "/prijava", null, { email: "ana@primer.si", geslo: "Geslo1234" })).status, 200);
});

test("sebe in drugega admina ni mogoče blokirati, odjaviti ali izbrisati", async () => {
  for (const cilj of [leja, drugi]) {
    assert.equal((await zahteva("POST", `/admin/uporabniki/${cilj._id}/blokiraj`, leja, {})).status, 400);
    assert.equal((await zahteva("POST", `/admin/uporabniki/${cilj._id}/odjavi`, leja, {})).status, 400);
    assert.equal((await zahteva("DELETE", `/admin/uporabniki/${cilj._id}`, leja, { email: cilj.email })).status, 400);
  }
  assert.equal(leja.blokiran, false);
  assert.equal(dnevnik.length, 0);
});

test("neznan ali neveljaven id: 404", async () => {
  assert.equal((await zahteva("POST", "/admin/uporabniki/123/blokiraj", leja, {})).status, 404);
  assert.equal((await zahteva("PATCH", `/admin/uporabniki/${"a".repeat(24)}`, leja, { ime: "X" })).status, 404);
});

test("urejanje podatkov in paketa, ročna potrditev e-naslova", async () => {
  let res = await zahteva("PATCH", `/admin/uporabniki/${ana._id}`, leja, {
    ime: " Anja ",
    letnik: "4",
    tipSole: "srednja_strokovna",
    paket: "premium",
    paketVelja: "2027-06-30",
  });
  assert.equal(res.status, 200);
  assert.equal(ana.ime, "Anja");
  assert.equal(ana.letnik, 4);
  assert.equal(ana.tipSole, "srednja_strokovna");
  assert.equal(ana.paket, "premium");
  assert.equal(ana.paketVelja.toISOString().slice(0, 10), "2027-06-30");
  assert.equal(dnevnik.length, 1);
  assert.match(dnevnik[0].podrobnosti, /ime: Ana → Anja/);
  assert.match(dnevnik[0].podrobnosti, /paket: brezplacno → premium/);

  for (const napacno of [{ paket: "zlati" }, { letnik: 7 }, { uporabniskoIme: "a b" }, { uporabniskoIme: "Leja" }, { paketVelja: "jutri" }, { emailPotrjen: false }]) {
    res = await zahteva("PATCH", `/admin/uporabniki/${ana._id}`, leja, napacno);
    assert.equal(res.status, 400, JSON.stringify(napacno));
  }

  res = await zahteva("PATCH", `/admin/uporabniki/${nepotrjen._id}`, leja, { emailPotrjen: true });
  assert.equal(res.status, 200);
  assert.equal(nepotrjen.emailPotrjen, true);
  assert.equal((await res.json()).emailPotrjen, true);
});

test("odjava z vseh naprav poveča različico seje", async () => {
  const res = await zahteva("POST", `/admin/uporabniki/${ana._id}/odjavi`, leja, {});
  assert.equal(res.status, 200);
  assert.equal(ana.sejaVerzija, 1);
  assert.equal(dnevnik[0].akcija, "odjavi");
});

test("izbris zahteva e-naslov za potrditev in pobriše vse podatke", async () => {
  assert.equal((await zahteva("DELETE", `/admin/uporabniki/${ana._id}`, leja, { email: "napak@primer.si" })).status, 400);
  assert.ok(baza.includes(ana));

  ana.stripeKupec = "cus_1";
  ana.paket = "osnovni";
  const placan = await zahteva("DELETE", `/admin/uporabniki/${ana._id}`, leja, { email: "ANA@primer.si" });
  assert.equal(placan.status, 409, "plačan paket najprej opozori");
  assert.ok(baza.includes(ana));

  const res = await zahteva("DELETE", `/admin/uporabniki/${ana._id}`, leja, { email: "ana@primer.si", kljubPaketu: true });
  assert.equal(res.status, 204);
  assert.ok(!baza.includes(ana));
  assert.deepEqual(izbrisano.map(([m]) => m).sort(), ["Branje", "Napredek", "Obisk", "Priprava", "Ustni"]);
  assert.equal(dnevnik[0].akcija, "izbrisi");
});

test("statistika: obiski po dnevih in števila uporabnikov", async () => {
  const danes = obiski.dan();
  Obisk.aggregate = async (cevovod) =>
    cevovod[0].$match.cas
      ? [{ _id: null, cas: 90_000, casPrijavljeni: 60_000, od: "2026-12-10" }]
      : [{ _id: danes, obiskovalci: 12, prijavljeni: 3, ogledi: 40, roboti: 30, zahteve: 90, cas: 3600, casPrijavljeni: 1200 }];
  Obisk.bulkWrite = async () => {};
  const stari = { aggregate: Uporabnik.aggregate, countDocuments: Uporabnik.countDocuments };
  let klic = 0;
  Uporabnik.aggregate = async (cevovod) =>
    cevovod[0].$match.createdAt ? [{ _id: danes, n: 2 }] : [{ _id: "premium", n: 1 }, { _id: "osnovni", n: 4 }];
  Uporabnik.countDocuments = async () => [100, 7, 2, 30, 55, 9, 20][klic++];
  try {
    const res = await zahteva("GET", "/admin/statistika", leja);
    assert.equal(res.status, 200);
    const s = await res.json();
    assert.equal(s.poDnevih.length, 30);
    assert.equal(s.poDnevih.at(-1).dan, danes);
    assert.deepEqual(s.danes, {
      dan: danes,
      obiskovalci: 12,
      prijavljeni: 3,
      ogledi: 40,
      roboti: 30,
      zahteve: 90,
      cas: 3600,
      casPrijavljeni: 1200,
      registracije: 2,
    });
    assert.equal(s.zadnjih7.obiskovalci, 12);
    assert.deepEqual(s.cas, { danes: 3600, zadnjih7: 3600, zadnjih30: 3600, skupaj: 90_000, skupajPrijavljeni: 60_000, od: "2026-12-10" });
    assert.deepEqual(s.uporabniki, {
      skupaj: 100,
      potrjeni: 93,
      nepotrjeni: 7,
      blokirani: 2,
      aktivniDanes: 3,
      aktivni7: 30,
      aktivni30: 55,
      novi7: 9,
      novi30: 20,
      osnovni: 4,
      premium: 1,
    });
  } finally {
    Object.assign(Uporabnik, stari);
  }
});

test("seznam uporabnikov: iskanje je varno pred regex in vrne strani", async () => {
  let pogoj;
  const stari = { find: Uporabnik.find, countDocuments: Uporabnik.countDocuments };
  Uporabnik.find = (q) => {
    pogoj = q;
    const v = [{ ...ana.toObject(), sejaVerzija: 3 }];
    const veriga = { select: () => veriga, sort: () => veriga, skip: () => veriga, limit: () => veriga, lean: async () => v };
    return veriga;
  };
  Uporabnik.countDocuments = async () => 51;
  try {
    const res = await zahteva("GET", "/admin/uporabniki?q=a.*(&filter=blokirani&stran=2", leja);
    assert.equal(res.status, 200);
    const s = await res.json();
    assert.equal(s.strani, 2);
    assert.equal(s.stran, 2);
    assert.equal(s.uporabniki[0].email, "ana@primer.si");
    assert.equal("sejaVerzija" in s.uporabniki[0], false);
    assert.equal("gesloHash" in s.uporabniki[0], false);
    assert.equal(pogoj.blokiran, true);
    assert.equal(pogoj.$or[0].email.source, "a\\.\\*\\(");
  } finally {
    Object.assign(Uporabnik, stari);
  }
});

test("štetje obiskov: zahteve strani (tudi roboti) in pravi ogledi iz brskalnika", async () => {
  obiski.pocistiObiske();
  const brskalnik = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36";
  const glave = { "User-Agent": brskalnik, "Accept-Language": "sl-SI,sl;q=0.9" };
  // strežnik: zahteve strani
  await fetch(url + "/", { headers: glave });
  await fetch(url + "/prijava.html", { headers: glave });
  await fetch(url + "/style/style.css", { headers: glave }); // ni stran
  await fetch(url + "/ne-obstaja.html", { headers: glave }); // 404
  await fetch(url + "/", { headers: { "User-Agent": "Googlebot/2.1 (+http://www.google.com/bot.html)" } }); // robot
  await fetch(url + "/", { headers: { "User-Agent": "Claude-User (claude-code/1.0; +https://support.anthropic.com/)" } }); // AI
  await fetch(url + "/", { headers: { ...glave, "Sec-Fetch-Dest": "iframe" } }); // v okvirju
  // robot, ki se izdaja za brskalnik, a ne izvede JavaScripta
  await fetch(url + "/", { headers: { "User-Agent": brskalnik.replace("130", "129") } });
  // brskalnik: stran je prikazana (JavaScript)
  const obisk = (telo, dodatno = {}) =>
    fetch(url + "/api/obisk", { method: "POST", headers: { ...glave, "Content-Type": "application/json", ...dodatno }, body: JSON.stringify(telo) });
  assert.equal((await obisk({ pot: "/", vir: "https://www.google.com/search?q=matura" })).status, 204);
  await obisk({ pot: "/prijava.html", vir: url + "/" }); // lastna stran ni vir
  await obisk({ pot: "/" }, { Cookie: piskotek(ana) });
  await obisk({ pot: "/" }, { "User-Agent": "Mozilla/5.0 HeadlessChrome/130.0.0.0 Safari/537.36" }); // avtomatiziran brskalnik
  await new Promise((r) => setTimeout(r, 20));

  const z = obiski.cakajociObiski();
  const gost = z.find((o) => o.obiskovalec.startsWith("g:") && o.clovek);
  assert.equal(gost.zahteve, 2);
  assert.equal(gost.ogledi, 2);
  assert.ok(!gost.obiskovalec.includes("127.0.0.1"), "v štetju IP ni shranjen");
  const lazni = z.filter((o) => o.obiskovalec.startsWith("g:") && !o.clovek);
  assert.equal(lazni.length, 1, "robot brez JavaScripta: zahteva, a ne človek");
  assert.equal(lazni[0].ogledi, 0);
  const prijavljen = z.find((o) => o.obiskovalec.startsWith("u:"));
  assert.equal(prijavljen.uporabnik, String(ana._id));
  assert.equal(prijavljen.clovek, true);
  assert.equal(z.length, 3, "Googlebot, Claude in HeadlessChrome se ne štejejo");

  const dn = obiski.cakajociOgledi();
  assert.equal(dn.length, 3);
  assert.deepEqual(
    dn.map((o) => [o.pot, o.vir ?? null, o.brskalnik, o.sistem, o.naprava, o.jezik]),
    [
      ["/", "google.com/search", "Chrome", "Windows", "racunalnik", "sl-SI"],
      ["/prijava.html", null, "Chrome", "Windows", "racunalnik", "sl-SI"],
      ["/", null, "Chrome", "Windows", "racunalnik", "sl-SI"],
    ]
  );
  assert.equal(dn[2].uporabnik, String(ana._id));

  const zapisano = [];
  Obisk.bulkWrite = async (ops) => void zapisano.push(...ops);
  const vDnevnik = [];
  Ogled.insertMany = async (sez) => void vDnevnik.push(...sez);
  const zadnji = [];
  const stari = Uporabnik.bulkWrite;
  Uporabnik.bulkWrite = async (ops) => void zadnji.push(...ops);
  try {
    await obiski.izprazniObiske();
  } finally {
    Uporabnik.bulkWrite = stari;
  }
  assert.equal(zapisano.length, 3);
  const robot = zapisano.find((o) => o.updateOne.update.$setOnInsert.clovek === false);
  assert.ok(robot && !robot.updateOne.update.$set, "robot ne dobi clovek: true");
  assert.equal(vDnevnik.length, 3);
  assert.equal(zadnji.length, 1);
  assert.equal(String(zadnji[0].updateOne.filter._id), String(ana._id));
  assert.equal(obiski.cakajociObiski().length, 0);
  assert.equal(obiski.cakajociOgledi().length, 0);
});

test("čas na strani: brskalnik sporoča aktivne sekunde, šteje se največ, kolikor je minilo", async () => {
  obiski.pocistiObiske();
  const brskalnik = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36";
  const cas = (telo, dodatno = {}) =>
    fetch(url + "/api/obisk/cas", {
      method: "POST",
      headers: { "User-Agent": brskalnik, "Content-Type": "application/json", ...dodatno },
      body: JSON.stringify(telo),
    });
  assert.equal((await cas({ sekunde: 60 }, { Cookie: piskotek(ana) })).status, 204);
  await cas({ sekunde: 60 }, { Cookie: piskotek(ana) }); // drug zavihek takoj za tem: skoraj nič ni minilo
  await cas({ sekunde: 100_000 }); // gost, ponarejeno: največ 2 minuti
  await cas({ sekunde: "x" });
  await cas({ sekunde: -5 });
  await cas({ sekunde: 30 }, { "User-Agent": "Googlebot/2.1 (+http://www.google.com/bot.html)" });

  const z = obiski.cakajociObiski();
  const prijavljen = z.find((o) => o.obiskovalec.startsWith("u:"));
  assert.ok(prijavljen.cas >= 60 && prijavljen.cas <= 66, `prijavljen: ${prijavljen.cas}`);
  assert.equal(prijavljen.clovek, true);
  const gost = z.find((o) => o.obiskovalec.startsWith("g:"));
  assert.equal(gost.cas, 120);
  assert.equal(z.length, 2, "robot se ne šteje");

  // po 30 sekundah se šteje 30 (+ rezerva), ne 60
  const zdaj = new Date(Date.now() + 30_000);
  const req = { get: (h) => ({ "user-agent": brskalnik })[h], ip: "127.0.0.1", headers: { cookie: piskotek(ana) } };
  const dodano = obiski.zabeleziCas(req, { sekunde: 60 }, zdaj);
  assert.ok(dodano >= 30 && dodano <= 36, `dodano: ${dodano}`);

  const zapisano = [];
  Obisk.bulkWrite = async (ops) => void zapisano.push(...ops);
  const uporabniki = [];
  const stari = Uporabnik.bulkWrite;
  Uporabnik.bulkWrite = async (ops) => void uporabniki.push(...ops);
  try {
    await obiski.izprazniObiske();
  } finally {
    Uporabnik.bulkWrite = stari;
  }
  assert.equal(zapisano.find((o) => o.updateOne.filter.obiskovalec.startsWith("g:")).updateOne.update.$inc.cas, 120);
  assert.equal(uporabniki.length, 1);
  assert.equal(String(uporabniki[0].updateOne.filter._id), String(ana._id));
  assert.ok(uporabniki[0].updateOne.update.$inc.casNaStrani >= 90);
});

test("prijava se zapiše v dnevnik obiskov z napravo", async () => {
  obiski.pocistiObiske();
  const res = await fetch(url + "/api/prijava", {
    method: "POST",
    headers: { "Content-Type": "application/json", "User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1" },
    body: JSON.stringify({ email: "ana@primer.si", geslo: "Geslo1234" }),
  });
  assert.equal(res.status, 200);
  const [o] = obiski.cakajociOgledi();
  assert.equal(o.dogodek, "prijava");
  assert.equal(o.uporabnik, String(ana._id));
  assert.deepEqual([o.brskalnik, o.sistem, o.naprava], ["Safari", "iOS", "telefon"]);
  obiski.pocistiObiske();
});

test("lokacija: zasebni naslovi je nimajo, javni jo dobijo iz lokalne baze", async () => {
  assert.deepEqual(await obiski.lokacija("127.0.0.1"), {});
  assert.deepEqual(await obiski.lokacija("::ffff:192.168.1.5"), {});
  assert.deepEqual(await obiski.lokacija("10.2.3.4"), {});
  assert.deepEqual(await obiski.lokacija(undefined), {});
  assert.equal((await obiski.lokacija("193.2.1.66")).drzava, "SI");
});

test("vir obiska: samo tuja stran, brez poizvedbe", () => {
  assert.equal(obiski.virObiska("https://www.instagram.com/", "ucilnica.com"), "instagram.com");
  assert.equal(obiski.virObiska("https://l.facebook.com/l.php?u=xyz", "ucilnica.com"), "l.facebook.com/l.php");
  assert.equal(obiski.virObiska("https://ucilnica.com/matematika", "ucilnica.com"), undefined);
  assert.equal(obiski.virObiska("javascript:alert(1)", "x"), undefined);
  assert.equal(obiski.virObiska("", "x"), undefined);
});

test("dnevnik obiskov za admina: filtri in imena prijavljenih", async () => {
  let pogoj;
  Ogled.find = (q) => {
    pogoj = q;
    const v = [
      { _id: "a".repeat(24), cas: new Date(), dogodek: "prijava", uporabnik: ana._id, ip: "193.2.1.66", mesto: "Ljubljana", drzava: "SI" },
      { _id: "b".repeat(24), cas: new Date(), dogodek: "ogled", ip: "8.8.8.8", pot: "/" },
    ];
    const veriga = { sort: () => veriga, skip: () => veriga, limit: () => veriga, lean: async () => v };
    return veriga;
  };
  Ogled.countDocuments = async () => 2;
  const stari = Uporabnik.find;
  Uporabnik.find = () => ({ select: () => ({ lean: async () => [{ _id: ana._id, ime: "Ana", priimek: "Novak", email: "ana@primer.si" }] }) });
  try {
    assert.equal((await zahteva("GET", "/admin/ogledi", ana)).status, 404, "samo admin");
    const res = await zahteva("GET", "/admin/ogledi?dogodek=prijava&kdo=gostje&ip=8.8.8.8", leja);
    assert.equal(res.status, 200);
    const d = await res.json();
    assert.deepEqual(pogoj, { dogodek: "prijava", uporabnik: null, ip: "8.8.8.8" });
    assert.equal(d.zapisi[0].oseba.ime, "Ana Novak");
    assert.equal(d.zapisi[1].oseba, null);
    assert.equal(d.hrambaDni, 30);
  } finally {
    Uporabnik.find = stari;
  }
});

test("dan se šteje po slovenskem času", () => {
  assert.equal(obiski.dan(new Date("2026-12-01T23:30:00Z")), "2026-12-02");
  assert.equal(obiski.dan(new Date("2026-07-01T21:59:00Z")), "2026-07-01");
  assert.equal(obiski.jeBot("Mozilla/5.0 (compatible; bingbot/2.0)"), true);
  assert.equal(obiski.jeBot(""), true);
  assert.equal(obiski.jeBot("Mozilla/5.0 (iPhone) Safari/604.1"), false);
});

test("admin.html ni v zemljevidu strani", async () => {
  const xml = await (await fetch(url + "/sitemap.xml")).text();
  assert.ok(!xml.includes("admin"));
});
