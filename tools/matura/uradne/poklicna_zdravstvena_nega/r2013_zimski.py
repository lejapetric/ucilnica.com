# Zdravstvena nega, poklicna matura, zimski rok 2013 (P133-S301-1-1 in 1-2, 5. februar 2014). Naloge RIC, rešitve po
# navodilih za ocenjevanje P133-S301-1-3; razlage so naše. Do leta 2019 je izpit imel dve izpitni poli.
LETO, ROK = 2013, "zimski"
DATUM = "sreda, 5. februar 2014"
MINUT = (40, 60)
TOCKE = (30, 30)
RIC = {
    "pola1": "https://www.ric.si/mma/p133-s301-1-1/2014100714323668/?m=1412685156",
    "pola2": "https://www.ric.si/mma/p133-s301-1-2/2014100714323713/?m=1412685157",
    "ocenjevanje": "https://www.ric.si/mma/p133-s301-1-3/2014100714323820/?m=1412685158",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

POLA1 = [
    M(ZA, "Katera trditev o Kussmaulovem dihanju je pravilna?", ["Značilna so obdobja apneje in hiperventilacije.", "Je nenormalno globoko, enakomerno in hitro.", "Je plitvo, neenakomerno in počasno.", "Je površinsko in počasno."], "B",
      "Pojavi se pri ketoacidozi: telo z globokim dihanjem izdiha več CO2 in tako zmanjša kislost krvi. A opisuje Cheyne-Stokesovo dihanje."),
    M(ZO, "Kako pravilno shranjujemo izbrizgano materino mleko?", ["Pri sobni temperaturi.", "V hladilniku.", "Pri sobni temperaturi ali v hladilniku.", "Ne shranjuje se."], "B", "V hladilniku zdrži do 48 ur, zamrznjeno do 3 mesece."),
    M(ZA, "Kdaj je pulz pospešen in zelo slabo tipljiv (nitkast)?", ["Pri povišani temperaturi.", "Pri telesni dejavnosti.", "Pri depresiji.", "Pri šoku."], "D", "Srce bije hitro, a z majhnim utripnim volumnom, ker v žilah ni dovolj krvi."),
    M(VAR, "Katero masko uporabimo pri kontaktni izolaciji?", ["Kirurško masko.", "FFP1.", "FFP2.", "FFP3."], "A", "Respiratorje FFP2/FFP3 uporabljamo pri aerogeni izolaciji."),
    M(INT, "Katera trditev o nikturiji je pravilna?", ["Je pogosto simptom hiperglikemije.", "Je posledica krča sfinktra ali angine pektoris.", "Je posledica akutnega abdomna.", "Je posledica šoka ali uremije."], "A",
      "Pri visokem sladkorju se z glukozo izloča več vode, tudi ponoči. Šok in uremija povzročita manj urina."),
    M(INT, "Kaj je metastaza?", ["Lokalno omejen tumor s počasno rastjo.", "Predstadij maligne novotvorbe.", "Od primarnega tumorja oddaljeno žarišče z enakimi ali podobnimi značilnostmi.", "Ponovitev raka po zdravljenju."], "C",
      "A opisuje benigni tumor, B prekancerozo, D recidiv."),
    M(INT, "Ob trombocitopeniji je pomembno", ["uživanje kalorične hrane.", "preventiva, zlasti izogibanje poškodbam.", "redna kateterizacija mehurja.", "redno jemanje aspirina."], "B",
      "Trombocitov je premalo, zato že majhna poškodba krvavi; aspirin bi strjevanje še oslabil."),
    K(ZO, 1, "Povežite (1 patološka zlatenica, 2 soor oris, 3 temenice, 4 intertrigo): nega lasišča in odstranjevanje oblog; nega kožnih gub; ustna higiena in antimikotik; fototerapija.", "3, 4, 2, 1", ""),
    K(VAR, 2, "Povežite (1 dezinfekcija, 2 asepsa, 3 virulenten, 4 sterilizacija, 5 dezinsekcija, 6 dekolonizacija): uničenje vseh mikroorganizmov; odstranjevanje MRSA s kože; uničevanje vegetativnih oblik mikroorganizmov; stanje brez mikroorganizmov; sposoben povzročiti bolezen; uničenje mrčesa.",
      "4, 6, 1, 2, 3, 5", "Za pet ali šest pravilnih 2 točki, za tri ali štiri 1 točka. Dezinfekcija ne uniči spor, zato govorimo o vegetativnih oblikah."),
    K(ZA, 2, "Povežite (1 hematurija, 2 anurija, 3 disurija, 4 retenca, 5 oligurija, 6 glikozurija): boleče uriniranje; kri v urinu; zastoj urina v mehurju; ni urina; glukoza v urinu; 100–400 ml urina na dan.",
      "3, 1, 4, 2, 6, 5", "Za pet ali šest pravilnih 2 točki, za tri ali štiri 1 točka."),
    K(ZA, 1, "Kaj je hipoksija?", "nezadostna oskrba celic in tkiv s kisikom", ""),
    K(ZO, 1, "Triletni otrok je razdražljiv, nima apetita, boli ga trebuh, okoli zadnjika ga srbi, posebno ponoči. Kateri povzročitelj je verjeten?", "podančica (Enterobius vermicularis)",
      "Samice ponoči odlagajo jajčeca okoli zadnjika, kar povzroča srbenje; otrok se popraska in jajčeca z rokami spet zaužije."),
    K(ZO, 1, "Kateri primitivni refleksi novorojenčku omogočajo hranjenje?", "iskalni, sesalni in požiralni refleks", ""),
    K(KIR, 1, "Kateri je najpogostejši nevaren zaplet globoke venske tromboze?", "pljučna embolija", ""),
    K(ZA, 1, "Aksilarna temperatura je 38,6 °C. Navedite štiri spremljajoče znake.", "štiri od: žeja, glavobol, znojenje, slab apetit, utrujenost, slabo počutje, pordela vroča koža, svetleče oči, pospešen pulz in dihanje",
      "Pri dvigu temperature za 1 °C se pulz pospeši za 8–12 utripov na minuto."),
    K(POS, 1, "Kako vzdržujemo vlažilec kisika za enkratno uporabo (dva)?", "dva od: upoštevamo rok uporabe, samo za enega pacienta, vedno dovolj sterilne destilirane vode, ob menjavi razkužimo navoj", ""),
    K(VAR, 1, "Kateri postopki sodijo k higieni rok (tri)?", "tri od: umivanje rok, razkuževanje rok, nega kože rok, uporaba rokavic, tehnika nedotikanja", ""),
    K(ZA, 2, "Opišite ukrepe za preprečevanje razjede zaradi pritiska (pet).", "pet od: mehko ležišče brez gub, antidekubitusne blazine, razbremenitev izpostavljenih mest, razgibavanje in posedanje, obračanje (ogrožene na 2 uri, zelo ogrožene na 1 uro) z obračalnim listom, umivanje z nevtralnim milom, negovalna krema, čisto suho perilo brez gub, beljakovinska in vitaminska prehrana, dovolj tekočine",
      "Za pet 2 točki, za tri ali štiri 1 točka."),
    K(INT, 2, "Pacientki zaradi kemoterapije izpadajo lasje. Kaj ji svetujemo (štiri)?", "štiri od: brez laka in barve za lase, brez močnih sušilcev in sponk, nežno krtačenje in česanje, redkejše umivanje z blagim šamponom, kratki lasje, pokrivalo ali lasulja, duševna podpora",
      "Za štiri 2 točki, za tri 1 točka. Lasje po koncu zdravljenja ponovno zrastejo."),
    K(ZA, 2, "Pacient kašlja in izkašljuje. Katere intervencije izvajamo (štiri)?", "štiri od: osebna varovalna oprema, posedemo ga in nagnemo naprej, papirnati robčki in vreča za smeti, umivanje rok po izkašljevanju, izkašljevalne vaje po navodilu fizioterapevta, zbiranje in odvzem sputuma po naročilu, abdominalni prijem pri izkašljevanju",
      "Za štiri 2 točki, za tri 1 točka."),
    K(KIR, 2, "Kateri dejavniki podaljšajo celjenje rane (tri)?", "tri od: starost, pomanjkanje beljakovin, pomanjkanje vitaminov (C, A, D), ishemija zaradi pritiska, bolezni (sladkorna bolezen, ateroskleroza, anemija), obsevanje in citostatiki",
      "Za tri 2 točki, za dve 1 točka."),
    K(ZA, 2, "Naštejte pet mest, kjer pri sedečem pacientu nastanejo razjede zaradi pritiska.", "zatilje, lopatici, trtica, sednici, pete in konice prstov na nogi",
      "Na izpitu so se mesta označevala na sliki. Za pet 2 točki, za tri ali štiri 1 točka."),
    K(VAR, 1, "Razvrstite ukrepe ob vbodu z uporabljeno iglo (1 najprej): rano sterilno pokrijemo; incident prijavimo; iztisnemo kri; razkužimo z alkoholnim razkužilom; spiramo pod mlačno vodo vsaj 10 minut.", "4, 5, 1, 3, 2", ""),
]

POLA2 = [
    S("Bruhanje in infuzija", [ZA, POS], "Pacient je hospitaliziran zaradi dolgotrajnega bruhanja. Je žejen, ustna sluznica je izsušena, turgor kože zmanjšan. Zdravnik je odredil infuzijo.", [
        P(1, "Kateri so mogoči zapleti bruhanja (dva)?", "dva od: aspiracija, zadušitev, dehidracija, porušeno kislinsko-bazično in elektrolitsko ravnovesje", ""),
        P(1, "Kaj opazujemo pri izbruhani vsebini (tri)?", "tri od: količino, barvo, vonj, primesi, čas, pogostost", ""),
        P(2, "Opišite zdravstveno nego pacienta z infuzijo (pet).", "pet od: počutje, vitalne funkcije, hitrost iztekanja (kapljice na minuto), lega kanile, vbodno mesto in okolica, količina iztekle tekočine",
          "Za pet 2 točki, za tri ali štiri 1 točka. Oteklina ob kanili pomeni, da tekočina teče v tkivo."),
        P(2, "Opišite zdravstveno nego pri bruhanju (pet).", "pet od: sedeči ali bočni položaj, opazovanje izbruhane vsebine, nadomeščanje tekočine, bilanca tekočin, osebna in ustna higiena, pomoč pri bruhanju, menjava perila, pomirjanje, zdravila po naročilu, dokumentiranje",
          "Za pet 2 točki, za tri ali štiri 1 točka."),
    ]),
    S("Arterijska hipertenzija", [INT], "65-letni pacientki so na preventivnem pregledu izmerili 165/100 mm Hg.", [
        P(1, "Napišite normalne vrednosti krvnega tlaka.", "120/80 mm Hg (100–130/60–85 mm Hg)", ""),
        P(2, "Kateri so dejavniki tveganja za povišan tlak (štiri)?", "štiri od: debelost, ateroskleroza, preveč soli, alkohol ali kava, kajenje, hormonska kontracepcija, stres, premalo gibanja", "Za štiri 2 točki, za tri 1 točka."),
        P(1, "Opišite ustrezno prehrano.", "manj soli in manj (nasičenih) maščob ter opustitev razvad", ""),
        P(2, "Kakšna je zdravstvena nega pri hipertenziji (štiri)?", "štiri od: opustitev razvad, redna telesna dejavnost, izogibanje stresu, vzdrževanje telesne mase, redno merjenje tlaka, redno jemanje zdravil, preverjanje holesterola in trigliceridov, spremljanje na preiskave, opazovanje počutja, edemov in glavobola",
          "Za štiri 2 točki, za tri 1 točka."),
    ]),
    S("Kolonoskopija", [POS], "Pacient že dva meseca občasno krvavi iz črevesja; zdravnik ga je napotil na kolonoskopijo.", [
        P(1, "Kaj je kolonoskopija?", "endoskopska preiskava debelega črevesa", ""),
        P(2, "Opišite pripravo pacienta (štiri).", "štiri od: pisna in ustna navodila, dokumentacija, preiskave strjevanja krvi, nekaj dni lahka hrana, čiščenje črevesa po navodilu, posvet o zdravilih, tešč, ne kadi 8 ur, črevo brez blata, izprazni mehur, premedikacija po naročilu",
          "Za štiri 2 točki, za tri 1 točka. Ostanki blata zakrijejo sluznico in preiskava ni zanesljiva."),
        P(1, "V kateri položaj namestimo pacienta?", "levi bočni (Simsov) položaj", ""),
        P(1, "Naštejte najpogostejše zaplete (dva).", "dva od: krvavitev, perforacija, okužba", ""),
    ]),
    S("Zaprtje pri dojenčku", [ZO], "Osemmesečni otrok neredno odvaja trdo, zasušeno blato; odvajanje je boleče.", [
        P(1, "Strokovno poimenujte stanje.", "obstipacija (zaprtje)", ""),
        P(2, "Naštejte vsaj štiri vzroke.", "štiri od: nepravilna prehrana, premalo tekočine, premalo gibanja, razpoka zadnjika, anatomske nepravilnosti prebavil, psihogeni dejavniki, dednost", "Za štiri 2 točki, za tri 1 točka."),
        P(2, "Opišite zdravstveno nego (štiri).", "štiri od: mešana prehrana z vlakninami (sadje, zelenjava), dovolj tekočine, masaža trebuha v smeri urinega kazalca, opazovanje blata, intimna higiena, odvajalo po naročilu, navajanje na redno odvajanje, psihična podpora",
          "Za štiri 2 točki, za tri 1 točka."),
    ]),
    S("Carski rez", [ZO], "Ženska je rodila s carskim rezom.", [
        P(2, "Naštejte mogoče zaplete (tri).", "tri od: krvavitev, bruhanje, vrtoglavica, okužba, bolečina v rani, poškodba sečil", "Za tri 2 točki, za dve 1 točka."),
        P(2, "Opišite zdravstveno nego otročnice (pet).", "pet od: vitalne funkcije in zavest, tipanje višine dna maternice, opazovanje čišče, opazovanje rane, bilanca tekočin, nadzor izločanja, osebna higiena in higiena rok, zdravila po naročilu, telesne vaje, sožitje z novorojenčkom, lahka uravnotežena hrana",
          "Za pet 2 točki, za tri ali štiri 1 točka."),
        P(1, "Kaj opazujemo pri čišči (tri)?", "tri od: barvo, količino, vonj, gostoto, trajanje, bolečino v trebuhu", ""),
    ]),
    S("Električni udar nizke napetosti", [PP], "Poškodovanec je utrpel poškodbe z električnim tokom nizke napetosti.", [
        P(1, "Od česa je odvisna stopnja poškodbe?", "od jakosti napetosti, trajanja, poti toka skozi telo in upornosti tkiva", "Najnevarnejša je pot skozi srce, npr. od roke do roke."),
        P(2, "Opišite ukrepe prve pomoči (štiri).", "štiri od: lastna varnost in prekinitev toka (glavno stikalo, varovalka, vtič), pri visoki napetosti pokličemo elektro službo in ostanemo vsaj 20 m stran, ocena stanja, nezavestnega v bočni položaj ob upoštevanju drugih poškodb, klic 112, TPO ob zastoju, nadzor do prihoda reševalcev, sterilno povijemo rane in ga pokrijemo, električnih opeklin ne hladimo",
          "Za štiri 2 točki, za tri 1 točka."),
    ]),
]
