// api/routes/api.js
import { Router } from "express";
import ctrlSnovi from "../controllers/snovi.js";
import ctrlMatura from "../controllers/matura.js";
import ctrlNaloge from "../controllers/naloge.js";
import ctrlAvt from "../controllers/avtentikacija.js";
import ctrlProfil from "../controllers/profil.js";
import ctrlPlacila from "../controllers/placila.js";
import { narocninaVklopljena } from "../utils/dostop.js";
import ctrlNapredek from "../controllers/napredek.js";
import ctrlIskanje from "../controllers/iskanje.js";
import ctrlUstni from "../controllers/ustni.js";
import ctrlPriprava from "../controllers/priprava.js";
import ctrlAdmin from "../controllers/admin.js";
import ctrlTestiranje from "../controllers/testiranje.js";
import ctrlStevilke from "../controllers/stevilke.js";
import ctrlPlonk from "../controllers/plonk.js";
import { naloziUporabnika, zahtevajPrijavo, zahtevajBazo, zahtevajAdmina } from "../middleware/uporabnik.js";
import { omejitev, poEmailu, poUporabniku } from "../middleware/varnost.js";
import { zabeleziOgled, zabeleziCas } from "../utils/obiski.js";
import { odgovorOglasi } from "../utils/oglasi.js";

// Omejitve poskusov: ugibanje gesel, množično ustvarjanje računov in pošiljanje e-pošte.
// Na IP so meje višje, ker si cel razred na šoli lahko deli en IP naslov.
const MIN = 60 * 1000;
const URA = 60 * MIN;
const prijavaIp = omejitev({ ime: "prijava-ip", najvec: 60, oknoMs: 15 * MIN });
const prijavaEmail = omejitev({ ime: "prijava-email", najvec: 10, oknoMs: 15 * MIN, kljuc: poEmailu });
const imeIp = omejitev({ ime: "uporabnisko-ime-ip", najvec: 300, oknoMs: 15 * MIN });
const registracijaIp = omejitev({ ime: "registracija-ip", najvec: 20, oknoMs: URA });
const registracijaEmail = omejitev({ ime: "registracija-email", najvec: 10, oknoMs: URA, kljuc: poEmailu });
const potrdiIp = omejitev({ ime: "potrdi-ip", najvec: 30, oknoMs: 15 * MIN });
const ponovnoIp = omejitev({ ime: "ponovno-ip", najvec: 10, oknoMs: URA });
const ponovnoEmail = omejitev({ ime: "ponovno-email", najvec: 3, oknoMs: URA, kljuc: poEmailu });
const pozabljenoIp = omejitev({ ime: "pozabljeno-ip", najvec: 10, oknoMs: URA });
const pozabljenoEmail = omejitev({ ime: "pozabljeno-email", najvec: 3, oknoMs: URA, kljuc: poEmailu });
const ponastaviIp = omejitev({ ime: "ponastavi-ip", najvec: 30, oknoMs: 15 * MIN });
const gesloUporabnik = omejitev({ ime: "geslo-uporabnik", najvec: 10, oknoMs: 15 * MIN, kljuc: poUporabniku });
// čas na strani: vsak odprt zavihek enkrat na minuto, cel razred si lahko deli IP
const casIp = omejitev({ ime: "cas-ip", najvec: 3000, oknoMs: 15 * MIN });
const obiskIp = omejitev({ ime: "obisk-ip", najvec: 300, oknoMs: 15 * MIN });
const placilaUporabnik = omejitev({ ime: "placila-uporabnik", najvec: 20, oknoMs: URA, kljuc: poUporabniku });

const router = Router();

router.use(naloziUporabnika);

// OBISK: brskalnik sporoči, da je stran prikazana (šteje samo prave obiskovalce, ne robotov)
router.post("/obisk", obiskIp, (req, res) => {
  zabeleziOgled(req, req.body ?? {});
  res.status(204).end();
});
// OGLASI: ali naj stran pokaže oglase (plačniki paketa jih ne vidijo)
router.get("/oglasi", (req, res) => {
  res.setHeader("Cache-Control", "private, no-store");
  res.json(odgovorOglasi(req.uporabnik));
});

// ČAS NA STRANI: brskalnik sporoči, koliko sekund je bil obiskovalec aktiven
router.post("/obisk/cas", casIp, (req, res) => {
  zabeleziCas(req, req.body ?? {});
  res.status(204).end();
});

// UPORABNIKI
router.get("/uporabnisko-ime", imeIp, zahtevajBazo, ctrlAvt.preveriUporabniskoIme);
router.post("/registracija", registracijaIp, registracijaEmail, zahtevajBazo, ctrlAvt.registracija);
router.post("/potrdi-email", potrdiIp, zahtevajBazo, ctrlAvt.potrdiEmail);
router.post("/potrdi-email/ponovno", ponovnoIp, ponovnoEmail, zahtevajBazo, ctrlAvt.ponovnoPotrditev);
router.post("/prijava", prijavaIp, prijavaEmail, zahtevajBazo, ctrlAvt.prijava);
router.post("/pozabljeno-geslo", pozabljenoIp, pozabljenoEmail, zahtevajBazo, ctrlAvt.pozabljenoGeslo);
router.post("/ponastavi-geslo", ponastaviIp, zahtevajBazo, ctrlAvt.ponastaviGeslo);
router.post("/odjava", ctrlAvt.odjava);
router.get("/jaz", ctrlAvt.jaz); // gost: 401, z ?gost=1 pa 200 null
router.patch("/jaz", zahtevajPrijavo, ctrlProfil.posodobi);
router.post("/jaz/geslo", zahtevajPrijavo, gesloUporabnik, ctrlProfil.spremeniGeslo);
router.delete("/jaz", zahtevajPrijavo, gesloUporabnik, ctrlProfil.izbrisi);

// PLAČILA (webhook je v app.js)
// Naročnina je začasno izklopljena (NAROCNINA=1 jo vklopi): poti plačil vrnejo 404
const zahtevajNarocnino = (req, res, next) =>
  narocninaVklopljena() ? next() : res.status(404).json({ message: "Naročnina trenutno ni na voljo." });
router.get("/placila/cenik", zahtevajNarocnino, ctrlPlacila.cenikGet);
router.get("/placila/podatki", zahtevajNarocnino, zahtevajBazo, zahtevajPrijavo, ctrlPlacila.podatkiGet);
router.post("/placila/checkout", zahtevajNarocnino, zahtevajBazo, zahtevajPrijavo, placilaUporabnik, ctrlPlacila.checkout);
router.post("/placila/portal", zahtevajNarocnino, zahtevajBazo, zahtevajPrijavo, placilaUporabnik, ctrlPlacila.portal);

// SNOV
router.get("/stevilke", ctrlStevilke.steviloVsebine);
router.get("/plonk", ctrlPlonk.plonkSeznam);
router.get("/snovi", ctrlSnovi.snoviList);
router.get("/snovi/:slug", ctrlSnovi.snovReadOne);

// NALOGE (interaktivne)
router.get("/naloge", ctrlNaloge.nalogeList);
router.get("/naloge/stevilo", ctrlNaloge.nalogeStevilo);
router.get("/naloge/:id", ctrlNaloge.nalogaReadOne);
router.post("/naloge/:id/odgovor", ctrlNaloge.nalogaPreveri);
router.get("/naloge/:id/postopek", ctrlNaloge.nalogaPostopek);

// NAPREDEK (rešene naloge po predmetih in snoveh)
router.get("/napredek", zahtevajPrijavo, ctrlNapredek.napredekList);

// USTNI DEL MATURE (vprašanja po snoveh in samoocena prijavljenega)
router.get("/ustni", ctrlUstni.ustniList);
router.get("/ustni/stevilo", ctrlUstni.ustniStevilo);
router.get("/ustni/napredek", zahtevajPrijavo, ctrlUstni.ustniNapredek);
router.post("/ustni/:id/ocena", zahtevajBazo, zahtevajPrijavo, ctrlUstni.ustniOcena);
// TEDENSKA PRIPRAVA NA MATURO (načrt snovi po tednih, predelanost razlag)
router.get("/priprava", zahtevajPrijavo, ctrlPriprava.pripravaGet);
router.put("/priprava", zahtevajPrijavo, ctrlPriprava.pripravaPut);
router.post("/priprava/zamenjaj", zahtevajPrijavo, ctrlPriprava.pripravaZamenjaj);
router.get("/priprava/branje", zahtevajPrijavo, ctrlPriprava.branjeGet);
router.post("/priprava/branje", zahtevajPrijavo, ctrlPriprava.branjePost);

// ISKANJE PO SNOVI
router.get("/iskanje", ctrlIskanje.iskanje);

// MATURITETNE POLE
router.get("/matura", ctrlMatura.maturaList);
router.get("/matura/naloge", ctrlMatura.maturaNaloge);
router.get("/matura/stevilo", ctrlMatura.maturaStevilo);
router.post("/matura/odgovor", ctrlMatura.maturaOdgovor);
router.get("/matura/:maturaId", ctrlMatura.maturaReadOne);

// ADMIN (samo e-naslovi v ADMIN_EMAIL)
const admin = Router();
admin.use(zahtevajBazo, zahtevajAdmina);
admin.get("/statistika", ctrlAdmin.statistika);
admin.get("/uporabniki", ctrlAdmin.seznam);
admin.get("/uporabniki/:id", ctrlAdmin.podrobnosti);
admin.patch("/uporabniki/:id", ctrlAdmin.uredi);
admin.post("/uporabniki/:id/blokiraj", ctrlAdmin.blokiraj);
admin.post("/uporabniki/:id/odblokiraj", ctrlAdmin.odblokiraj);
admin.post("/uporabniki/:id/odjavi", ctrlAdmin.odjavi);
admin.delete("/uporabniki/:id", ctrlAdmin.izbrisi);
admin.get("/dnevnik", ctrlAdmin.dnevnik);
admin.get("/ogledi", ctrlAdmin.ogledi);
admin.get("/ogledi/povzetek", ctrlAdmin.povzetek);
// Ročno testiranje strani in pol (samo razvojna različica, TESTIRANJE=1)
admin.get("/testiranje/omogoceno", ctrlTestiranje.omogoceno);
admin.get("/testiranje", ctrlTestiranje.seznam);
admin.put("/testiranje/:id", ctrlTestiranje.oznaci);
router.use("/admin", admin);

// Neznana API pot
router.use((req, res) => {
  res.status(404).json({ message: "API pot ne obstaja." });
});

export default router;
