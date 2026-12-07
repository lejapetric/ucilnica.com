// Poklicna matura, angleščina (tretji predmet): naloge za vajo po snoveh poklicne mature.
// Vzame naloge splošne mature (osnovna raven) iz poglavij, ki jih katalog poklicne mature zajema
// (PIK ANG 2026); naloge, ki navajajo obseg ali zgradbo splošne mature, izpusti. Za zgradbo
// izpita, krajši sestavek in angleščino stroke so lastni pojmovniki. Vse naloge so na eni ravni.
// Zgradi najprej api/data/vaje/anglescina.json (node tools/vaje/gradi.mjs anglescina).
import { readFileSync } from "node:fs";
import { pojmovnik } from "../lib.mjs";

const SM = JSON.parse(readFileSync(new URL("../../../api/data/vaje/anglescina.json", import.meta.url)));

// naloge, ki opisujejo izpit splošne mature (obseg, ravni, esej iz književnosti)
const SPLOSNA = /120[–-]150|220[–-]250|višj\w* rav|književn|literar|izpitn\w* pol\w* [1-4]|\b(VR|OR)\b(?![a-z])/;

// [poglavje splošne mature, s katere ravni (vse = tudi višja)]
const SNOVI = {
  bralno_razumevanje_pm: [["bralno_razumevanje", "vse"]],
  slusno_razumevanje_pm: [["slusno_razumevanje", "vse"]],
  krajsi_sestavek_pm: [["krajsi_pisni_sestavek"]],
  daljsi_sestavek_pm: [["daljsi_pisni_sestavek"], ["pisanje_eseja"]],
  glagolski_casi_pm: [["glagolski_casi"], ["modalni_glagoli"]],
  pogojniki_trpnik_pm: [["pogojniki"], ["trpnik_porocani_govor"]],
  besedne_vrste_pm: [["cleni_predlogi_odvisniki"], ["pridevniki_prislovi"], ["vprasanja_zaimki"]],
  besedisce_pm: [["besedisce"], ["besedotvorje"]],
  ustni_izpit_pm: [["ustni_izpit"], ["opis_slike"]],
};

const IZPIT = [
  ["izpitna pola 1", "Bralno razumevanje: več besedil, 50 minut, 25 točk"],
  ["izpitna pola 2", "Slušno razumevanje: posnetke slišiš dvakrat, do 20 minut, 15 točk"],
  ["izpitna pola 3", "Pisno sporočanje: krajši in daljši sestavek, 50 minut, 30 točk"],
  ["krajši pisni sestavek", "Vodeni sestavek v 50–70 besedah za 10 točk"],
  ["daljši pisni sestavek", "Vodeni ali prosti sestavek v 150–180 besedah za 20 točk"],
  ["ustni izpit", "Izpitni listek s tremi nalogami, do 20 minut, 30 točk"],
  ["izpitni listek", "Listek z eno splošno in dvema strokovnima nalogama, ki ga pripravijo učitelji na šoli"],
  ["slovar", "Pripomoček, enojezični ali dvojezični, ki ga smeš uporabljati pri vseh izpitnih polah"],
  ["tretji predmet", "Predmet poklicne mature, pri katerem izbiraš med angleščino in matematiko"],
  ["sporočilnost", "Merilo: upoštevane so vse iztočnice in sporočilo je jasno"],
  ["vezljivost", "Merilo: povedi in odstavki so povezani s povezovalci"],
  ["iztočnica", "Točka v navodilu, ki jo moraš razviti v sestavku"],
  ["vodeni sestavek", "Sestavek, pri katerem navodilo našteje, kaj moraš napisati"],
  ["prosti sestavek", "Sestavek, v katerem samostojno razviješ in utemeljiš svoje mnenje o temi"],
  ["igra vlog", "Naloga ustnega izpita, v kateri prevzameš vlogo in se pogovarjaš z izpraševalcem"],
  ["pogovor ob iztočnici", "Naloga ustnega izpita, v kateri opišeš sliko, graf ali oglas in odgovarjaš na vprašanja"],
  ["sodelovanje v pogovoru", "Merilo ustnega izpita: odzivaš se na izpraševalca, sprašuješ in razširiš odgovore"],
  ["splošna tema", "Tema ustnega izpita, kot so jaz, moj dom, moja šola, moja država ali medkulturnost"],
  ["strokovna tema", "Tema ustnega izpita s strokovnega področja tvojega izobraževalnega programa"],
];

const KRAJSI = [
  ["Hi Sam,", "Neformalni nagovor prijatelja v e-sporočilu"],
  ["Dear Sir or Madam,", "Formalni nagovor, ko imena naslovnika ne poznaš"],
  ["Yours faithfully,", "Formalni pozdrav, če si začel z Dear Sir or Madam"],
  ["Yours sincerely,", "Formalni pozdrav, če si naslovnika nagovoril z imenom"],
  ["Love,", "Neformalni pozdrav družini ali bližnjemu prijatelju"],
  ["Write soon!", "Neformalni zaključek s prošnjo za hiter odgovor"],
  ["I look forward to hearing from you.", "Formalni zaključek, s katerim pričakuješ odgovor"],
  ["I am writing to apply for …", "Formalni uvod v prijavo na delovno mesto"],
  ["Could you please let me know …?", "Vljudno formalno vprašanje za informacijo"],
  ["How about …ing?", "Neformalni predlog za skupno dejavnost"],
  ["Would you like to come to …?", "Neformalno povabilo"],
  ["Sorry, I can't make it because …", "Neformalno opravičilo, da ne moreš priti"],
  ["I apologise for …", "Formalno opravičilo"],
  ["Thanks a lot for …", "Neformalna zahvala"],
  ["Please let me know by Friday.", "Prošnja za odgovor do določenega dne v vabilu"],
  ["LOST PHONE", "Naslov obvestila o izgubljeni stvari"],
  ["50–70 words", "Obseg krajšega pisnega sestavka na poklicni maturi"],
  ["150–180 words", "Obseg daljšega pisnega sestavka na poklicni maturi"],
];

const STROKA = [
  ["work experience", "Praktično usposabljanje pri delodajalcu"],
  ["employer", "Delodajalec"],
  ["employee", "Zaposleni, delavec"],
  ["colleague", "Sodelavec"],
  ["shift", "Izmena"],
  ["wage", "Urna ali tedenska plača"],
  ["salary", "Mesečna plača"],
  ["customer", "Stranka, kupec"],
  ["complaint", "Pritožba"],
  ["refund", "Vračilo denarja"],
  ["invoice", "Račun, faktura"],
  ["delivery", "Dostava"],
  ["order", "Naročilo"],
  ["deadline", "Rok, do katerega mora biti nekaj narejeno"],
  ["CV", "Življenjepis"],
  ["job interview", "Razgovor za službo"],
  ["apply for", "Prijaviti se (na delovno mesto)"],
  ["skills", "Spretnosti, znanja"],
  ["qualification", "Kvalifikacija, izobrazba"],
  ["be responsible for", "Biti odgovoren za"],
  ["arrange a meeting", "Dogovoriti se za sestanek"],
  ["leave a message", "Pustiti sporočilo"],
  ["call back", "Poklicati nazaj"],
  ["put through", "Prevezati (telefonski klic)"],
  ["device", "Naprava"],
  ["tool", "Orodje"],
  ["equipment", "Oprema"],
  ["procedure", "Postopek"],
  ["consist of", "Sestavljati se iz"],
  ["be made of", "Biti narejen iz (materiala)"],
  ["software", "Programska oprema"],
  ["hardware", "Strojna oprema"],
  ["password", "Geslo"],
  ["download", "Prenesti s spleta"],
  ["upload", "Naložiti na splet"],
  ["personal data", "Osebni podatki"],
  ["cyberbullying", "Spletno nasilje"],
  ["pollution", "Onesnaženje"],
  ["recycle", "Reciklirati"],
  ["waste", "Odpadki"],
  ["renewable energy", "Obnovljiva energija"],
  ["climate change", "Podnebne spremembe"],
  ["environmentally friendly", "Okolju prijazen"],
  ["protective clothing", "Zaščitna obleka"],
  ["safety goggles", "Zaščitna očala"],
  ["gloves", "Rokavice"],
  ["helmet", "Čelada"],
  ["injury", "Poškodba"],
  ["first aid", "Prva pomoč"],
  ["fire extinguisher", "Gasilni aparat"],
  ["emergency exit", "Zasilni izhod"],
  ["hazard", "Nevarnost, vir nevarnosti"],
  ["invention", "Izum"],
  ["artificial intelligence", "Umetna inteligenca"],
  ["automation", "Avtomatizacija"],
  ["research", "Raziskave, raziskovanje"],
  ["advantage", "Prednost"],
  ["disadvantage", "Slabost, pomanjkljivost"],
];

export default async function (z) {
  pojmovnik(z, "izpit_pm_anglescina", IZPIT, { uvod: "izraz" });
  pojmovnik(z, "krajsi_sestavek_pm", KRAJSI, { uvod: "fraza" });
  pojmovnik(z, "strokovna_anglescina_pm", STROKA, { uvod: "izraz" });
  for (const [slug, viri] of Object.entries(SNOVI)) {
    const videne = new Set();
    for (const [poglavje, ravni] of viri) {
      for (const n of SM) {
        if (n.poglavje !== poglavje || (ravni !== "vse" && n.raven === "visja")) continue;
        if (SPLOSNA.test(`${n.besedilo} ${n.rezultat} ${n.postopek} ${(n.moznosti ?? []).join(" ")}`)) continue;
        if (videne.has(n.besedilo)) continue;
        videne.add(n.besedilo);
        const { id, predmet, poglavje: _p, raven, ...ostalo } = n;
        z.dodaj(slug, { ...ostalo, raven: "osnovna" });
      }
    }
  }
}
