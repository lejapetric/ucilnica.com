// Celoten potek registracija → prijava → dostop → odjava prek HTTP.
// Baza je nadomeščena s seznamom v pomnilniku (MongoDB v testih ni na voljo).
import { test, before, after } from "node:test";
import assert from "node:assert/strict";
import mongoose from "mongoose";

process.env.JWT_SECRET = "testna-skrivnost";
process.env.NODE_ENV ??= "test";
process.env.NAROCNINA = "1";
process.env.ZAKLEP = "1";
const { default: app } = await import("../app.js");
const { default: Uporabnik } = await import("../api/models/uporabnik.js");
const { default: Napredek } = await import("../api/models/napredek.js");
const { default: Ustni } = await import("../api/models/ustni.js");
const { default: Priprava } = await import("../api/models/priprava.js");
const { default: Branje } = await import("../api/models/branje.js");
const { default: Obisk } = await import("../api/models/obisk.js");
const eposta = await import("../api/utils/eposta.js");

const baza = [];
const zSelect = (v) => ({ select: () => zSelect(v), lean: async () => v, then: (ok, err) => Promise.resolve(v).then(ok, err) });
Uporabnik.findOne = (q) =>
  zSelect(
    baza.find((u) =>
      q.uporabniskoImeKljuc ? u.uporabniskoIme?.toLowerCase() === q.uporabniskoImeKljuc :
      q.email ? u.email === q.email : q.ponastavitevHash ? u.ponastavitevHash === q.ponastavitevHash : u.potrditevHash === q.potrditevHash
    ) ?? null
  );
Uporabnik.findById = (id) => zSelect(baza.find((u) => String(u._id) === String(id)) ?? null);
Uporabnik.prototype.save = async function () {
  if (baza.includes(this)) return this;
  if (baza.some((u) => u.email === this.email)) throw Object.assign(new Error("dup"), { code: 11000 });
  baza.push(this);
  return this;
};
Uporabnik.deleteOne = async (q) => {
  const i = baza.findIndex((u) => String(u._id) === String(q._id));
  if (i >= 0) baza.splice(i, 1);
};
const napredek = [];
Napredek.updateOne = async (filter, posodobitev) => {
  let z = napredek.find((n) => String(n.uporabnik) === String(filter.uporabnik) && n.naloga === filter.naloga);
  if (!z) napredek.push((z = { ...filter, ...posodobitev.$setOnInsert, poskusi: 0, napacni: 0, reseno: false }));
  for (const [k, v] of Object.entries(posodobitev.$inc ?? {})) z[k] += v;
  Object.assign(z, posodobitev.$set);
  if (posodobitev.$min && !z.resenoOb) Object.assign(z, posodobitev.$min);
};
Napredek.find = (filter) => {
  const v = napredek.filter((n) => String(n.uporabnik) === String(filter.uporabnik));
  return { select: () => ({ lean: async () => v }) };
};
Napredek.deleteMany = async (q) => {
  for (let i = napredek.length - 1; i >= 0; i--)
    if (String(napredek[i].uporabnik) === String(q.uporabnik)) napredek.splice(i, 1);
};
const ustniZapisi = [];
Ustni.findOneAndUpdate = async (filter, posodobitev) => {
  let z = ustniZapisi.find((n) => String(n.uporabnik) === String(filter.uporabnik) && n.vprasanje === filter.vprasanje);
  if (!z) ustniZapisi.push((z = { ...filter, ponovitve: 0, stevci: { znam: 0, negotovo: 0, ne_znam: 0 } }));
  Object.assign(z, posodobitev.$set);
  z.ponovitve += posodobitev.$inc.ponovitve;
  for (const [k, v] of Object.entries(posodobitev.$inc)) if (k.startsWith("stevci.")) z.stevci[k.slice(7)] += v;
  return z;
};
Ustni.find = (filter) => {
  const v = ustniZapisi.filter((n) => String(n.uporabnik) === String(filter.uporabnik) && (!filter.predmet || n.predmet === filter.predmet));
  return { select: () => ({ lean: async () => v }) };
};
Ustni.deleteMany = async (q) => {
  for (let i = ustniZapisi.length - 1; i >= 0; i--)
    if (String(ustniZapisi[i].uporabnik) === String(q.uporabnik)) ustniZapisi.splice(i, 1);
};
const izbrisani = [];
Priprava.deleteMany = async (q) => void izbrisani.push(["priprava", String(q.uporabnik)]);
Branje.deleteMany = async (q) => void izbrisani.push(["branje", String(q.uporabnik)]);
Obisk.deleteMany = async (q) => void izbrisani.push(["obisk", String(q.uporabnik)]);
Object.defineProperty(mongoose.connection, "readyState", { get: () => 1, configurable: true });

let server, url;
before(async () => {
  server = app.listen(0);
  await new Promise((r) => server.once("listening", r));
  url = `http://localhost:${server.address().port}/api`;
});
after(() => server.close());

const post = (pot, body, piskotek) =>
  fetch(url + pot, {
    method: "POST",
    headers: { "Content-Type": "application/json", ...(piskotek && { cookie: piskotek }) },
    body: JSON.stringify(body),
  });
const zahteva = (metoda, pot, body, piskotek) =>
  fetch(url + pot, {
    method: metoda,
    headers: { "Content-Type": "application/json", ...(piskotek && { cookie: piskotek }) },
    body: JSON.stringify(body),
  });
const zetonIzEposte = () => eposta.zadnjaEposta.besedilo.match(/zeton=([\w-]+)/)[1];
const get = (pot, piskotek) => fetch(url + pot, { headers: piskotek ? { cookie: piskotek } : {} });
const piskotekIz = (res) => res.headers.get("set-cookie")?.split(";")[0];

test("registracija, potrditev e-naslova, prijava, dostop glede na paket, odjava", async () => {
  const geslo = "Skrivnost123";
  assert.equal((await post("/registracija", { uporabniskoIme: "AnaNovak", email: "ana@primer.si", geslo: "kratko" })).status, 400);
  assert.equal((await post("/registracija", { uporabniskoIme: "AnaNovak", email: "ana@primer.si", geslo: "skrivnost123" })).status, 400, "brez velike črke");
  assert.equal((await post("/registracija", { uporabniskoIme: "AnaNovak", email: "ana@primer.si", geslo: "Skrivnost" })).status, 400, "brez številke");
  assert.equal((await post("/registracija", { email: "ana@primer.si", geslo })).status, 400, "brez uporabniškega imena");
  assert.equal((await post("/registracija", { uporabniskoIme: "Ana Novak", email: "ana@primer.si", geslo })).status, 400, "presledek");
  assert.equal((await post("/registracija", { uporabniskoIme: "An", email: "ana@primer.si", geslo })).status, 400, "prekratko");

  const reg = await post("/registracija", { uporabniskoIme: "AnaNovak", email: "Ana@Primer.si", geslo });
  assert.equal(reg.status, 201);
  assert.equal((await reg.json()).email, "ana@primer.si");
  assert.equal(reg.headers.get("set-cookie"), null, "pred potrditvijo ni prijave");
  assert.equal(baza[0].uporabniskoIme, "AnaNovak");
  assert.equal(baza[0].tipSole, "neznano", "privzeta vrsta šole je neznano");
  assert.equal(baza[0].letnik, undefined);
  assert.equal(eposta.zadnjaEposta.za, "ana@primer.si");
  assert.match(eposta.zadnjaEposta.html, /Potrdi e-naslov/);

  // Ponovna registracija nepotrjenega e-naslova pošlje novo povezavo (stara ne velja več)
  const prvi = zetonIzEposte();
  const ponovna = await post("/registracija", { uporabniskoIme: "AnaNovak", email: "ana@primer.si", geslo });
  assert.equal(ponovna.status, 201);
  assert.equal(baza.length, 1);
  assert.notEqual(zetonIzEposte(), prvi);
  assert.equal((await post("/prijava", { email: "ana@primer.si", geslo: "napacno123" })).status, 401);
  const nepotrjen = await post("/prijava", { email: "ana@primer.si", geslo });
  assert.equal(nepotrjen.status, 403);
  assert.equal((await nepotrjen.json()).potrditev, true);

  // Nova povezava razveljavi staro
  const stari = zetonIzEposte();
  assert.equal((await post("/potrdi-email/ponovno", { email: "ana@primer.si" })).status, 200);
  assert.equal((await post("/potrdi-email", { zeton: stari, geslo })).status, 400);
  assert.equal((await post("/potrdi-email", { zeton: "x".repeat(43), geslo })).status, 400);
  // Brez gesla ali z napačnim geslom se e-naslov ne potrdi (in povezava ostane veljavna)
  assert.equal((await post("/potrdi-email", { zeton: zetonIzEposte() })).status, 400);
  const napacnoGeslo = await post("/potrdi-email", { zeton: zetonIzEposte(), geslo: "Drugo12345" });
  assert.equal(napacnoGeslo.status, 400);
  assert.equal((await napacnoGeslo.json()).geslo, true);
  assert.equal(napacnoGeslo.headers.get("set-cookie"), null);

  const potrditev = await post("/potrdi-email", { zeton: zetonIzEposte(), geslo });
  assert.equal(potrditev.status, 200);
  const potrjen = await potrditev.json();
  assert.equal(potrjen.emailPotrjen, true);
  assert.equal(potrjen.gesloHash, undefined);
  assert.equal(potrjen.potrditevHash, undefined);
  assert.match(potrditev.headers.get("set-cookie"), /HttpOnly/i);
  assert.equal((await (await get("/jaz", piskotekIz(potrditev))).json()).uporabniskoIme, "AnaNovak");

  // Ponovna registracija potrjenega računa: z drugim geslom 409 (brez prijave in brez sprememb),
  // z istim geslom pa se uporabnik kar prijavi
  const drugoGeslo = await post("/registracija", { uporabniskoIme: "MojcaKos", email: "ana@primer.si", geslo: "Drugo1234" });
  assert.equal(drugoGeslo.status, 409);
  assert.equal((await drugoGeslo.json()).obstaja, true);
  assert.equal(drugoGeslo.headers.get("set-cookie"), null);
  const znova = await post("/registracija", { uporabniskoIme: "MojcaKos", email: "Ana@primer.si", geslo });
  assert.equal(znova.status, 200);
  const znovaTelo = await znova.json();
  assert.equal(znovaTelo.zePrijavljen, true);
  assert.equal(znovaTelo.uporabniskoIme, "AnaNovak", "podatki obstoječega računa ostanejo");
  assert.equal(znovaTelo.gesloHash, undefined);
  assert.equal((await (await get("/jaz", piskotekIz(znova))).json()).uporabniskoIme, "AnaNovak");
  const prijava = await post("/prijava", { email: "ana@primer.si", geslo });
  assert.equal(prijava.status, 200);
  const piskotek = piskotekIz(prijava);

  // prijava z uporabniškim imenom (velike/male črke niso pomembne)
  assert.equal((await post("/prijava", { email: "ananovak", geslo })).status, 200);
  assert.equal((await post("/prijava", { email: "ananovak", geslo: "Napacno123" })).status, 401);
  assert.equal((await post("/prijava", { email: "nekdo", geslo })).status, 401);

  // sprotno preverjanje uporabniškega imena
  const prosto = async (ime, piskotek) => (await (await get(`/uporabnisko-ime?ime=${encodeURIComponent(ime)}`, piskotek)).json()).prosto;
  assert.equal(await prosto("anaNOVAK"), false, "zasedeno ne glede na velike črke");
  assert.equal(await prosto("AnaNovak", piskotek), true, "svoje ime je prosto");
  assert.equal(await prosto("Nekdo.Drug"), true);
  assert.equal(await prosto("a b"), false);

  assert.equal((await get("/jaz")).status, 401);
  assert.equal((await (await get("/jaz", piskotek)).json()).uporabniskoIme, "AnaNovak");

  const zaklenjena = "/matura/matematika-osnovna-2024-spomladanski-1";
  assert.equal((await (await get(zaklenjena, piskotek)).json()).odklenjena, false);
  baza[0].paket = "osnovni";
  assert.equal((await (await get(zaklenjena, piskotek)).json()).odklenjena, true);

  assert.equal((await get("/jaz", "piflar_zeton=ponarejen")).status, 401);

  // Napredek: gost ga nima, prijavljenemu se shranijo poskusi in rešene naloge
  assert.equal((await get("/napredek")).status, 401);
  await post("/naloge/mnozice-2/odgovor", { odgovor: "6" }, piskotek);
  await post("/naloge/mnozice-2/odgovor", { odgovor: "7" }, piskotek);
  await post("/naloge/mnozice-3/odgovor", { odgovor: "8" }); // gost: se ne shrani
  const zapisi = await (await get("/napredek?poglavje=mnozice", piskotek)).json();
  assert.equal(zapisi.length, 1);
  assert.equal(zapisi[0].naloga, "mnozice-2");
  assert.equal(zapisi[0].poskusi, 2);
  assert.equal(zapisi[0].reseno, true);
  assert.equal(zapisi[0].stanje, "uspesno", "zadnji poskus je bil pravilen");
  assert.equal(zapisi[0].napacni, 1);
  assert.equal(zapisi[0].predmet, "matematika");
  assert.equal(zapisi[0].vir, "vaja");

  // Neuspešna naloga: zadnji odgovor napačen; filter po stanju in predmetu
  await post("/naloge/mnozice-1/odgovor", { odgovor: "1, 2" }, piskotek);
  const neuspesne = await (await get("/napredek?stanje=neuspesno&predmet=matematika", piskotek)).json();
  assert.deepEqual(neuspesne.map((z) => z.naloga), ["mnozice-1"]);
  assert.equal((await (await get("/napredek?stanje=uspesno", piskotek)).json()).length, 1);
  assert.equal((await (await get("/napredek?predmet=fizika", piskotek)).json()).length, 0);
  // Ponovni poskus, ki uspe, nalogo premakne med uspešne
  await post("/naloge/mnozice-1/odgovor", { odgovor: "4, 5" }, piskotek);
  assert.equal((await (await get("/napredek?stanje=neuspesno", piskotek)).json()).length, 0);

  // Maturitetna izbirna naloga: napačen odgovor je neuspešen, pravilen uspešen
  const mat = await (await get("/matura/naloge?predmet=fizika&vrsta=vadbena", piskotek)).json();
  const izbirna = mat.find((n) => n.odklenjena && n.odgovor?.tip === "izbira" && !n.odgovor.vec);
  assert.ok(izbirna, "odklenjena izbirna naloga iz fizike");
  const kljuc = `${izbirna.pola.id}-${izbirna.id}`;
  const crke = [];
  for (const c of "ABCDE") {
    const r = await (await post("/matura/odgovor", { pola: izbirna.pola.id, naloga: izbirna.id, odgovor: c }, piskotek)).json();
    crke.push(r.pravilno);
    if (r.pravilno) break;
  }
  assert.ok(crke.at(-1), "ena od črk je pravilna");
  let mz = (await (await get("/napredek?vir=matura", piskotek)).json()).find((z) => z.naloga === kljuc);
  assert.equal(mz.predmet, "fizika");
  assert.equal(mz.stanje, "uspesno");
  assert.equal(mz.poskusi, crke.length);
  assert.ok(mz.poglavja.length >= 1);
  const napacna = "ABCDE"[crke.length - 1] === "A" ? "B" : "A";
  await post("/matura/odgovor", { pola: izbirna.pola.id, naloga: izbirna.id, odgovor: napacna }, piskotek);
  mz = (await (await get(`/napredek?vir=matura&poglavje=${mz.poglavja[0]}`, piskotek)).json()).find((z) => z.naloga === kljuc);
  assert.equal(mz.stanje, "neuspesno");

  // Ustni del: samoocena se shrani prijavljenemu, zadnja ocena velja, števci se seštevajo
  assert.equal((await post("/ustni/mat-u-or-3-1/ocena", { ocena: "znam" })).status, 401);
  assert.equal((await post("/ustni/mat-u-or-3-1/ocena", { ocena: "mogoce" }, piskotek)).status, 400);
  assert.equal((await post("/ustni/ne-obstaja/ocena", { ocena: "znam" }, piskotek)).status, 404);
  assert.equal((await post("/ustni/mat-u-or-3-1/ocena", { ocena: "ne_znam" }, piskotek)).status, 200);
  const ocena = await (await post("/ustni/mat-u-or-3-1/ocena", { ocena: "negotovo" }, piskotek)).json();
  assert.equal(ocena.ocena, "negotovo");
  assert.equal(ocena.ponovitve, 2);
  assert.deepEqual(ocena.stevci, { znam: 0, negotovo: 1, ne_znam: 1 });
  const ustniNapredek = await (await get("/ustni/napredek?predmet=matematika", piskotek)).json();
  assert.deepEqual(ustniNapredek.map((z) => [z.vprasanje, z.ocena, z.poglavje]), [["mat-u-or-3-1", "negotovo", "mnozice"]]);

  const odjava = await post("/odjava", {}, piskotek);
  assert.equal(odjava.status, 204);
  assert.match(odjava.headers.get("set-cookie"), /piflar_zeton=;/);
});

test("urejanje profila, nastavitve, sprememba gesla in izbris računa", async () => {
  const geslo = "Profil1234";
  await post("/registracija", { uporabniskoIme: "BorKos", email: "bor@primer.si", geslo });
  await post("/potrdi-email", { zeton: zetonIzEposte(), geslo });
  const piskotek = piskotekIz(await post("/prijava", { email: "bor@primer.si", geslo }));
  const drugaNaprava = piskotekIz(await post("/prijava", { email: "bor@primer.si", geslo }));

  assert.equal((await zahteva("PATCH", "/jaz", { ime: "Bor" })).status, 401);
  assert.equal((await zahteva("PATCH", "/jaz", { letnik: 7 }, piskotek)).status, 400);
  assert.equal((await zahteva("PATCH", "/jaz", { tipSole: "fakulteta" }, piskotek)).status, 400);
  assert.equal((await zahteva("PATCH", "/jaz", { uporabniskoIme: " " }, piskotek)).status, 400);
  assert.equal((await zahteva("PATCH", "/jaz", { uporabniskoIme: "AnaNovak" }, piskotek)).status, 400, "zasedeno");
  assert.equal((await zahteva("PATCH", "/jaz", { slika: "javascript:alert(1)" }, piskotek)).status, 400);
  assert.equal((await zahteva("PATCH", "/jaz", { predmeti: ["matematika", "../admin"] }, piskotek)).status, 400);
  assert.equal((await zahteva("PATCH", "/jaz", { predmeti: "matematika" }, piskotek)).status, 400);

  const slika = "data:image/jpeg;base64,/9j/4AAQSkZJRg==";
  const res = await zahteva("PATCH", "/jaz", {
    uporabniskoIme: "Bor.Kos", letnik: "4", tipSole: "srednja_strokovna", letoMature: "2027",
    ravenMatematike: "visja", sola: "Gimnazija Kranj", starost: "", slika, nastavitve: { novice: true },
    predmeti: ["poklicna_matematika", "poklicna_slovenscina", "poklicna_matematika"],
  }, piskotek);
  assert.equal(res.status, 200);
  const u = await res.json();
  assert.equal(u.letnik, 4);
  assert.equal(u.tipSole, "srednja_strokovna");
  assert.equal(u.ravenMatematike, "visja");
  assert.equal(u.slika, slika);
  assert.equal(u.nastavitve.novice, true);
  assert.equal(u.nastavitve.opomniki, true);
  assert.deepEqual(u.predmeti, ["poklicna_matematika", "poklicna_slovenscina"]);

  assert.equal((await post("/jaz/geslo", { staro: "napacno", novo: "Novo12345" }, piskotek)).status, 400);
  assert.equal((await post("/jaz/geslo", { staro: geslo, novo: "slabo" }, piskotek)).status, 400);
  const sprememba = await post("/jaz/geslo", { staro: geslo, novo: "Novo12345" }, piskotek);
  assert.equal(sprememba.status, 200);
  assert.equal((await post("/prijava", { email: "bor@primer.si", geslo: "Novo12345" })).status, 200);
  // Sprememba gesla odjavi druge naprave, ta naprava dobi nov piškotek
  assert.equal((await get("/jaz", drugaNaprava)).status, 401);
  assert.equal((await get("/jaz", piskotek)).status, 401);
  const novPiskotek = piskotekIz(sprememba);
  assert.equal((await get("/jaz", novPiskotek)).status, 200);

  assert.equal((await zahteva("DELETE", "/jaz", { geslo }, novPiskotek)).status, 400);
  assert.equal((await zahteva("DELETE", "/jaz", { geslo: "Novo12345" }, novPiskotek)).status, 204);
  assert.equal(baza.some((x) => x.email === "bor@primer.si"), false);
  assert.deepEqual(izbrisani.map(([zbirka]) => zbirka), ["priprava", "branje", "obisk"], "izbriše tudi tedensko pripravo");
  assert.equal((await post("/prijava", { email: "bor@primer.si", geslo: "Novo12345" })).status, 401);
});

test("star račun brez polja emailPotrjen se lahko prijavi", async () => {
  const star = new Uporabnik({ ime: "Star", email: "star@primer.si" });
  await star.nastaviGeslo("staro123");
  baza.push(star);
  assert.equal((await post("/prijava", { email: "star@primer.si", geslo: "staro123" })).status, 200);
});

test("napaka pri pošiljanju e-pošte ne podre registracije", async () => {
  const fetchPrej = globalThis.fetch;
  process.env.RESEND_API_KEY = "re_test";
  globalThis.fetch = async (u, o) =>
    String(u).startsWith("https://api.resend.com")
      ? new Response('{"message":"You can only send testing emails to your own email address"}', { status: 403 })
      : fetchPrej(u, o);
  const napakePrej = console.error;
  const izpis = [];
  console.error = (...a) => izpis.push(a.join(" "));
  try {
    const res = await post("/registracija", { uporabniskoIme: "EvaZupan", email: "eva@primer.si", geslo: "Geslo1234" });
    assert.equal(res.status, 201);
    assert.equal((await res.json()).poslano, false);
    assert.match(izpis.join("\n"), /403[\s\S]*potrdi\.html\?zeton=/);
  } finally {
    globalThis.fetch = fetchPrej;
    console.error = napakePrej;
    delete process.env.RESEND_API_KEY;
  }
});

test("pozabljeno geslo: e-pošta s povezavo, novo geslo, stara prijava ne velja več", async () => {
  const u = new Uporabnik({ ime: "Pozabljiva", email: "pozabi@primer.si", emailPotrjen: true });
  await u.nastaviGeslo("Staro1234");
  baza.push(u);
  const stara = piskotekIz(await post("/prijava", { email: "pozabi@primer.si", geslo: "Staro1234" }));
  assert.equal((await get("/jaz", stara)).status, 200);

  // Odgovor je enak za neobstoječ e-naslov (ni mogoče ugotoviti, kdo ima račun)
  const prej = eposta.zadnjaEposta;
  const neznan = await post("/pozabljeno-geslo", { email: "nihce@primer.si" });
  assert.equal(neznan.status, 200);
  assert.equal(eposta.zadnjaEposta, prej, "za neobstoječ račun ni e-pošte");

  const zahteva = await post("/pozabljeno-geslo", { email: "Pozabi@Primer.si" });
  assert.equal(zahteva.status, 200);
  assert.equal(eposta.zadnjaEposta.za, "pozabi@primer.si");
  assert.match(eposta.zadnjaEposta.besedilo, /ponastavi-geslo\.html\?zeton=/);
  const zeton = zetonIzEposte();

  assert.equal((await post("/ponastavi-geslo", { zeton: "x".repeat(43), geslo: "Novo12345" })).status, 400);
  const slabo = await post("/ponastavi-geslo", { zeton, geslo: "kratko" });
  assert.equal(slabo.status, 400);
  assert.equal((await slabo.json()).geslo, true);

  const ok = await post("/ponastavi-geslo", { zeton, geslo: "Novo12345" });
  assert.equal(ok.status, 200);
  assert.ok(piskotekIz(ok), "po novem geslu je prijavljen");
  assert.equal((await get("/jaz", stara)).status, 401, "stara prijava ne velja več");
  assert.equal((await post("/prijava", { email: "pozabi@primer.si", geslo: "Staro1234" })).status, 401);
  assert.equal((await post("/prijava", { email: "pozabi@primer.si", geslo: "Novo12345" })).status, 200);
  // povezavo je mogoče uporabiti samo enkrat
  assert.equal((await post("/ponastavi-geslo", { zeton, geslo: "Tretje12345" })).status, 400);
});

test("registracija z neobvezno šolo in letnikom izračuna leto mature", async () => {
  const geslo = "Sola12345";
  const osnova = { uporabniskoIme: "IzaRus", email: "iza@primer.si", geslo };
  assert.equal((await post("/registracija", { ...osnova, tipSole: "fakulteta" })).status, 400);
  assert.equal((await post("/registracija", { ...osnova, letnik: "5" })).status, 400);
  assert.equal((await post("/registracija", { ...osnova, sola: "x".repeat(121) })).status, 400);
  const res = await post("/registracija", { ...osnova, tipSole: "gimnazija", sola: " Gimnazija Vič ", letnik: "4" });
  assert.equal(res.status, 201);
  const u = baza.find((x) => x.email === "iza@primer.si");
  assert.equal(u.tipSole, "gimnazija");
  assert.equal(u.sola, "Gimnazija Vič");
  assert.equal(u.letnik, 4);
  const zdaj = new Date();
  assert.equal(u.letoMature, zdaj.getMonth() >= 6 ? zdaj.getFullYear() + 1 : zdaj.getFullYear());
});
