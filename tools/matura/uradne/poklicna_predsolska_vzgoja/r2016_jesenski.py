# Vzgoja predšolskega otroka, poklicna matura, jesenski rok 2016 (P162-S310-1-1 in 1-2, 31. avgust 2016). Naloge RIC, rešitve po
# navodilih za ocenjevanje P162-S310-1-3; razlage so naše. Do leta 2019 je izpit imel dve izpitni poli. Izbire A, B, C, Č so tu A–D.
LETO, ROK = 2016, "jesenski"
DATUM = "sreda, 31. avgust 2016"
MINUT = (30, 60)
TOCKE = (30, 40)
RIC = {
    "pola1": "https://www.ric.si/mma/p162-s310-1-1/2017040714303768/?m=1491568196",
    "pola2": "https://www.ric.si/mma/p162-s310-1-2/2017040714303961/?m=1491568198",
    "ocenjevanje": "https://www.ric.si/mma/p162-s310-1-3/2017040714303918/?m=1491568198",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

POLA1 = [
    M(RAZ, "Prečno ali transverzalno raziskovanje je", ["preučevanje različnih starostnih skupin ob približno enakem času.", "spremljanje iste starostne skupine nekaj let.", "nestandardizirano opazovanje lastnega duševnega sveta.", "standardizirano opazovanje lastnega duševnega sveta."], "A",
      "B je vzdolžno (longitudinalno) raziskovanje, C in D sta introspekcija."),
    M(KUR, "Kdo je ustanovitelj javnega vrtca?", ["Država.", "Fizična ali pravna oseba.", "Ministrstvo.", "Občina."], "D", "Javni vrtec ustanovi občina (lokalna skupnost); zasebnega vrtca lahko ustanovi fizična ali pravna oseba."),
    M(PED, "Kako imenujemo vzgojiteljico, ki spodbuja udeležbo otrok v vseh elementih kurikula, poskuša slediti njihovim željam in interesom ter jim ponuja dejavnosti, med katerimi lahko izbirajo?", ["Indirektivna.", "Direktivna.", "Nedirektivna.", "Neopredeljena."], "C", "Nedirektivna vzgojiteljica otrokom ponuja možnosti izbire in sledi njihovim interesom, namesto da jim vse vodi in določa."),
    M(PED, "Kako imenujemo družino, ki je nastala z zasebno lastnino, sloni na spoštovanju moža-očeta, ki so mu vsi podrejeni, ima dvojni sistem vrednot, otroci pa so najnižji sloj v družini?", ["Patriarhalna.", "Nuklearna.", "Rodovna.", "Poligamna."], "A", "V patriarhalni družini ima vso oblast oče, žena in otroci pa so mu podrejeni."),
    M(ZDR, "Vzgojiteljica v vrtcu nadzoruje temperaturo. Najvišjo temperaturo (23 °C) mora zagotoviti", ["v telovadnici.", "v igralnici 2. starostnega obdobja.", "v garderobi.", "v igralnici 1. starostnega obdobja."], "D",
      "Najmlajši otroci se več igrajo na tleh in slabše uravnavajo telesno temperaturo."),
    M(RAZ, "Kako Kohlberg poimenuje stopnjo moralnega presojanja, pri kateri je motiv za vedenje nagrada ali izogibanje kazni?", ["Predkonvencionalna stopnja.", "Konvencionalna stopnja.", "Postkonvencionalna stopnja.", "Stopnja moralne vzajemnosti."], "A", "Na predkonvencionalni stopnji otrok presoja dejanja po njihovih posledicah zase: dobro je, kar prinese nagrado, slabo, kar prinese kazen."),
    M(PED, "Kako imenujemo obliko vzgojnega ukrepanja, s katerim se omogoči posamezniku, ki je povzročil materialno ali moralno škodo, da to popravi?", ["Mediacija.", "Restitucija.", "Kaznovanje.", "Institucija."], "B", "Restitucija pomeni popravo škode: posameznik sam popravi, kar je povzročil. Mediacija je reševanje spora s pomočjo nevtralne tretje osebe."),
    M(PED, "Kdaj izvedemo evalvacijo?", ["Po izvedeni dejavnosti.", "Med izvajanjem dejavnosti.", "Pri načrtovanju dejavnosti.", "Evalvacija v vrtcu ni potrebna."], "A", "Evalvacijo (ovrednotenje) izvedemo po izvedeni dejavnosti, ko presodimo, kaj je uspelo in kaj bi naslednjič izboljšali."),
    M(PED, "Kako imenujemo komunikacijo, pri kateri smo pozorni predvsem na mimiko obraza, gibe rok in celotno govorico telesa?", ["Govorna.", "Neverbalna ali nebesedna.", "Verbalna ali besedna.", "Neverjetna."], "B", "Neverbalna (nebesedna) komunikacija obsega mimiko, kretnje, držo telesa in pogled."),
    K(PED, 7, "DA ali NE? (1) Pri sodelovanju med vrtcem in starši je pomembna jasna delitev odgovornosti in pristojnosti. (2) Oralna stopnja razvoja je prva stopnja po Eriksonovi teoriji osebnostnega razvoja. "
      "(3) Socializacija je kratkotrajen proces v otroštvu. (4) Pozimi ob pojavu prehladnih epidemij zmanjšamo pogostost prezračevanja. (5) Vzgojno-varstveno družino vodita vzgojiteljica in pomočnica vzgojiteljice. "
      "(6) Otrok je lahko v vrtcu dnevno največ devet ur. (7) Socialni govor pomeni, da so otroci sposobni prilagajati govor poslušalcem.",
      "(1) DA, (2) NE, (3) NE, (4) NE, (5) NE, (6) DA, (7) DA",
      "(2) oralna stopnja je Freudova; prva Eriksonova je zaupanje proti nezaupanju. (3) socializacija traja vse življenje. (4) zračimo pogosteje. "
      "(5) vzgojno-varstveno družino vodi en strokovni delavec na domu."),
    K(RAZ, 2, "Med 11. in 12. letom v razvoju mišljenja vstopimo na ___ raven. Zanjo je značilno ___ mišljenje.",
      "formalnologično; abstraktno (hipotetično, logično)", ""),
    K(ZDR, 2, "Ob močni krvavitvi iz nadlahti zaustavljamo krvavitev ___, ob močni krvavitvi iz stegenske mišice pa ___.",
      "s pritiskom v predelu pazduhe (ali neposrednim pritiskom na rano); s pritiskom v predelu dimelj (ali neposrednim pritiskom na rano)",
      "Pritisk na arterijo med srcem in rano."),
    K(PED, 1, "Posplošenim in vnaprej postavljenim sodbam o drugačnih in družbenih skupinah pravimo ___.", "stereotipi", ""),
    K(RAZ, 2, "Novorojenčki raje opazujejo ___ kakor druge dražljaje. Raje gledajo tudi ___ kakor pa »prazne slike«.",
      "človeške obraze (gibanje, gibljive dražljaje); vzorce", ""),
    K(PED, 2, "Otrokove pravice so pravice ___ in ___ od ___ do ___.", "otrok in mladostnikov od rojstva do polnoletnosti (18. leta)", ""),
    K(RAZ, 1, "Pojasnite razliko med bebljanjem in prvo besedo.", "Prva beseda je skupek glasov, ki ima za otroka pomen; bebljanje za otroka še nima pomena.", ""),
    K(RAZ, 1, "Navedite primer instrumentalne agresivnosti.", "Otrok odrine drugega otroka, da pride do igrače, s katero se želi igrati.",
      "Agresivnost je sredstvo za cilj, ne namen prizadeti drugega."),
    K(PED, 1, "Navedite tri dejavnike, ki družini zmanjšujejo vzgojno moč.",
      "Tri od: odtujeni odnosi, napačno dodeljene vloge, privilegiran prvorojenec ali ločevanje po spolu, neenotna vzgoja, nezreli starši, otrok kot nadomestilo za starševski smisel, simbiotični odnos, pretirana zaščitniškost, neustrezna komunikacija.", ""),
    K(ZDR, 2, "Pojasnite, zakaj spada razkužilo med nevarne snovi. Skicirajte oznako za nevarne snovi, ki je narisana na embalaži razkužila.",
      "Razkužilo je ob zaužitju škodljivo za zdravje (uničuje bakterijsko floro prebavil ...). Oznaka: piktogram z embalaže (npr. klicaj za zdravju škodljivo/dražilno ali jedko).",
      "Pojasnitev 1 točka, skica 1. RIC je priložil sliko oznake; tu jo opišemo z besedami."),
]

POLA2 = [
    S("Higiena rok", [ZDR], "Skrb za higieno rok močno zmanjša prenos okužb v vrtcu.", [
        P(2, "Opišite skrb za higieno rok v vrtcu pri otrocih, starih 11 mesecev, 2 leti in 5 let.",
          "11 mesecev: vzgojiteljica otroku umije in obriše roke. 2 leti: pomaga pri umivanju (odmeri milo, preveri, ali so roke sprane in obrisane). 5 let: otrok sam skrbi za higieno rok pod nadzorom.",
          "Vse tri starosti 2 točki, dve 1."),
        P(2, "Navedite in pojasnite okoliščino, ko je treba pogosteje umivati roke.", "Med epidemijo (ob bolezni v skupini), ker tako zmanjšamo prenos okužb.", ""),
    ]),
    S("Zdrava prehrana", [ZDR], "V vrtcu je treba otrokom zagotoviti zdravo, energijsko in hranilno ustrezno prehrano.", [
        P(1, "Ali je treba hrano prilagajati starosti otrok? Odgovor utemeljite.",
          "Da, ker imajo mlajši otroci manj razvito zobovje, manjšo porabo energije in manjši želodec.", ""),
        P(3, "Sestavite obrok, ki bo hranilno ustrezen. Utemeljite svojo izbiro.",
          "Npr. juha, puranji zrezek v smetanovi omaki, riž, mešana solata, limonada. Beljakovine – zrezek; maščobe – smetanova omaka; ogljikovi hidrati – riž; vitamini – solata, limonada; "
          "minerali – meso (Fe), smetana (Ca); voda – juha, limonada.",
          "Jedilnik 1 točka; vseh šest hranilnih skupin z živili 2, vse skupine brez živil ali vsaj tri z živili 1."),
    ]),
    S("Tomaž in žebljiček", [RAZ], "Petmesečni Tomaž prime lesene kocke s celo dlanjo, barvastega žebljička pa mu kljub poskusom ne uspe pobrati.", [
        P(2, "Poimenujte in opišite sposobnost drobnih gibov (fine motorike), ki se pri Tomažu še ni razvila.",
          "Pincetni prijem: droben predmet prime s palcem in kazalcem (z dvema prstoma).", "Razvije se okrog 9. meseca."),
        P(2, "Opišite dve dejavnosti, s katerima bi lahko razvijali drobne gibe (fino motoriko).",
          "Dve od: natikanje kroglic na vrvico, risanje, rezanje s škarjami, gnetenje plastelina ali slanega testa, zapenjanje gumbov, zavezovanje vezalk, listanje knjige.", ""),
        P(1, "Pojasnite, zakaj je pomembno, da razvijamo drobne gibe (fino motoriko).",
          "Ena od: nadzor gibov rok in prstov je pomemben za opismenjevanje (pisanje); roke postanejo orodje za ročna opravila.", ""),
    ]),
    S("Alja na hodniku", [RAZ, PED], "Alja že deset minut leži na hodniku, joka, brca in vpije »Ne bom!«, ker ji je vzgojiteljica prepovedala sedeti na mizi med kosilom.", [
        P(2, "Poimenujte opisani vedenjski pojav in navedite starost, pri kateri se začne pojavljati.", "Trma (napad togote); po prvem letu, najbolj med 2. in 3. letom.", ""),
        P(2, "Navedite tri mogoče vzroke opisanega vedenjskega pojava.",
          "Tri od: frustracija, utrujenost, vzbujanje pozornosti, nerazvite strategije za spopadanje z omejitvami, nizka frustracijska toleranca.", "Trije 2 točki, dva 1."),
        P(3, "Navedite tri smernice za ustrezno odzivanje vzgojiteljice ob pojavu opisanega vedenja.",
          "Tri od: odzovemo se zrelo in umirjeno; poskrbimo za varnost otroka; ko se umiri, se pogovorimo; ponudimo tolažbo; pogoste izbruhe skušamo preprečiti vnaprej; pri mlajšem otroku preusmerimo pozornost.", ""),
    ]),
    S("Stimulativna igralnica", [KUR], "V vrtcu urejate igralnico za otroke prvega starostnega obdobja.", [
        P(4, "Navedite štiri možnosti, kako jo boste uredili, da bo ustrezala merilu (kriteriju) stimulativnosti prostora.",
          "Štiri od: tematski kotički (knjižni, simbolna igra, gradniki) in kotiček za umik; vsaj en prilagodljiv kotiček; stene odsevajo vsebino dela; panoji in police za izdelke, ki jih otroci urejajo sami; "
          "igrače pregledno urejene v višini otrokovih oči.", "Vsaka možnost 1 točka."),
    ]),
    S("Evalvacija", [PED], "Evalvacija je pomemben del vzgojno-izobraževalnega dela.", [
        P(3, "Navedite šest elementov, ki jih preverjamo z evalvacijo.",
          "Šest od: uresničevanje ciljev; izbira sredstev; odzivi otrok (interes, motivacija, pobuda); napredek otrok; ustreznost zahtevnosti; časovni obseg; kaj je uspelo; česa ni (vzroki); kaj izboljšati, opustiti, ohraniti.",
          "Šest 3 točke, pet ali štiri 2, tri ali dva 1."),
        P(3, "Kje upoštevamo ugotovitve evalvacije? Navedite tri možnosti.",
          "Tri od: pri načrtovanju nadaljnjih dejavnosti; pri izpopolnitvi dejavnosti; pri načrtovanju za celoten oddelek, za skupine otrok ali za posamezne otroke.", ""),
    ]),
    S("Mama ustreže vsaki želji", [PED], "Mama ustreže vsaki želji svoje 4-letne hčere. Če ji kdaj ne more ustreči, ima občutek krivde in hčer potolaži z darilom.", [
        P(1, "Poimenujte vzgojni slog, v katerem odrašča hči.", "Popustljivi (permisivni, laissez-faire, anarhični).", ""),
        P(1, "Navedite še dve značilnosti tega vzgojnega sloga.",
          "Dve od: odsotnost jasnih pravil in smernic; pretirana popustljivost (zlasti matere); pogosta odsotnost očeta; otrok je glava družine; vzgojna zmeda.", ""),
        P(2, "Navedite dve možni posledici, ki ju lahko na otroku pusti ta vzgojni slog.",
          "Dve od: otrok ne pozna meja in z neprimernim vedenjem vzbuja pozornost; razvajenost; nesamostojnost, podrejenost nagonom; zmedenost (starši enkrat popustljivi, drugič strogi); izkoriščanje staršev.", ""),
    ]),
    S("Miha in novi bratec", [PED, RAZ], "Petletni Miha je pred kratkim dobil bratca. V dejavnostih je uspešen, s prijatelji pa se slabše razume, pogosto jih grize in tepe. Vzgojiteljica povabi starše na pogovor.", [
        P(2, "Poimenujte formalno obliko sodelovanja med vrtcem in starši, ki jo je izbrala vzgojiteljica, in pojasnite, kaj je značilno za to obliko sodelovanja.",
          "Pogovorna (govorilna) ura: individualni pogovor s starši samo o njihovem otroku (razvoj, spretnosti, vedenje, sodelovanje v skupini).", ""),
        P(2, "Navedite primer ustreznega vzgojiteljičinega pristopa do Miha in opišite, kako naj z njim vzpostavi ustrezno sporazumevanje.",
          "Pristop: spusti se na višino njegovih oči, se ga dotakne, sede z njim in počaka, da se umiri, umakne ga od drugih. Komunikacija: ne sili z vprašanji, ubesedi njegova čustva, odgovarja strokovno, "
          "ponudi pomoč v prihodnje, pove, da z njim ni nič narobe, neustrezna so le dejanja.",
          "Pristop 1 točka, komunikacija 1."),
        P(2, "Čemu naj vzgojiteljica nameni pozornost, da bo omilila Mihovo stisko? Navedite dve možnosti.",
          "Dve od: posveti se Mihovim željam in potrebam; spodbudi ga, da vodi dejavnost, ki ga veseli; nevsiljivo s skupino obravnava teme o družini, rojstvu in spopadanju s stresom.",
          "Stiska je verjetno povezana z ljubosumjem na bratca."),
    ]),
]
