# Zdravstvena nega, poklicna matura, jesenski rok 2015 (P152-S301-1-1 in 1-2, 31. avgust 2015). Naloge RIC, rešitve po
# navodilih za ocenjevanje P152-S301-1-3; razlage so naše. Do leta 2019 je izpit imel dve izpitni poli.
LETO, ROK = 2015, "jesenski"
DATUM = "ponedeljek, 31. avgust 2015"
MINUT = (40, 60)
TOCKE = (30, 30)
RIC = {
    "pola1": "https://www.ric.si/mma/p152-s301-1-1/2016041509521722/?m=1460706696",
    "pola2": "https://www.ric.si/mma/p152-s301-1-2/2016041509521833/?m=1460706697",
    "ocenjevanje": "https://www.ric.si/mma/p152-s301-1-3/2016041509522034/?m=1460706698",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

POLA1 = [
    M(ZA, "Kaj je tahipneja?", ["Neenakomerno počasno dihanje pod 12 vdihov/min.", "Enakomerno dihanje 14–18 vdihov/min.", "Prenehanje dihanja.", "Pospešeno dihanje nad 20 vdihov/min."], "D", "Tahipneja je pospešeno dihanje, pri odraslem nad 20 vdihov na minuto."),
    M(ZA, "Kolikšna je normalna temperatura telesnega jedra?", ["36,5–37 °C.", "37–37,8 °C.", "37,8–38,5 °C.", "38,5–39 °C."], "B",
      "Jedro (npr. rektalno) je toplejše od ovoja (pazduha), kjer je normalna temperatura 36–37 °C."),
    M(INT, "Kaj je hematemeza?", ["Bruhanje krvi.", "Krvav sputum.", "Kri v blatu.", "Kri v urinu."], "A", "Krvav izkašljan sputum je hemoptiza, kri v urinu hematurija."),
    M(ZA, "Kateri je drugi stadij razjede zaradi pritiska?", ["Poškodovane globlje plasti kože in podkožja.", "Rdečina, ki ne izgine.", "Povrhnja poškodba z odrgnino ali mehurjem.", "Poškodovano vse od kože do kosti."], "C", "Drugi stadij razjede zaradi pritiska je povrhnja poškodba kože z odrgnino ali mehurjem."),
    M(VAR, "Kaj je kontaminacija?", ["Uničenje patogenov in odstranitev umazanije.", "Onesnaženje pripomočkov, površin, kože ali sluznic z mikroorganizmi, umazanijo ali škodljivimi snovmi.",
                                    "Postopek, ki zmanjša število patogenov.", "Postopek, ki uniči vse mikroorganizme in spore."], "B",
      "Kontaminacija je onesnaženje, ostali odgovori opisujejo postopke, ki ga odpravljajo (D je sterilizacija)."),
    M(POS, "Kaj je kolposkopija?", ["Pregled rektuma.", "Pregled rektuma in debelega črevesa.", "Pregled maternice in jajčnikov.", "Pregled nožnice in materničnega vratu."], "D", "Kolposkopija je pregled nožnice in materničnega vratu s povečevalnim instrumentom (kolposkopom)."),
    M(PP, "Poškodovanec s poškodbo prsnega koša je pri zavesti. V kateri položaj ga namestimo?", ["Polsedeči.", "Na hrbet z dvignjenimi nogami.", "Stabilni bočni.", "Na hrbet z rahlo podloženo glavo."], "A",
      "V polsedečem položaju se prsni koš lažje širi, zato poškodovanec lažje diha."),
    M(INT, "Kateri so znaki angine pektoris?", ["Pordelo žrelo in oteženo požiranje.", "Bolečina za prsnico, ki se vedno širi v desno roko.",
                                              "Močna bolečina za prsnico, ki se lahko širi v levo ramo in roko, vrat ali spodnjo čeljust.", "Bolečina, ki ne popusti po nitroglicerinu."], "C",
      "Če bolečina po nitroglicerinu ne popusti, sumimo na infarkt."),
    M(VAR, "Kateri je značilen znak lymske borelioze?", ["Trikotnik Filatova.", "Erythema migrans.", "Urtikarija.", "Ikterus."], "B", "Značilen znak lymske borelioze je erythema migrans, rdečina, ki se širi okoli vboda klopa."),
    M(ZO, "Katere preventivne dejavnosti izvajajo pri rednem pregledu dojenčka v posvetovalnici?", ["Ocena Apgar in cepljenje.", "Ocena Apgar in vitamin K.", "Antropometrične meritve in TSH test.", "Antropometrične meritve in cepljenje po programu."], "D",
      "Apgar, vitamin K in TSH test (presejanje za hipotirozo) opravijo v porodnišnici."),
    M(ZO, "Kateri je značilen znak sladkorne bolezni tipa 1 pri otroku?", ["Polidipsija.", "Cianoza.", "Epistaksa.", "Hipoglikemija."], "A",
      "Polidipsija pomeni čezmerno žejo; nezdravljena bolezen povzroča hiperglikemijo, ne hipoglikemije."),
    M(ZO, "Kateri so značilni znaki EPH-gestoze?", ["Edemi, piurija, hipertenzija.", "Edemi, proteinurija, hipotenzija.", "Edemi, proteinurija, hipertenzija.", "Edemi, polakisurija, hipertermija."], "C",
      "Kratica pove znake: E edemi, P proteinurija, H hipertenzija (danes pravimo preeklampsija)."),
    K(ZA, 1, "Povežite (1 somnolenca, 2 sopor, 3 koma, 4 delirantno skaljena zavest): globoka nezavest; dremavost z odgovori na preprosta vprašanja; globok spanec z odzivom na močne dražljaje; dezorientiranost s halucinacijami.", "3, 1, 2, 4", ""),
    K(ZA, 1, "Povežite (1 hipotenzija, 2 hipertenzija, 3 tahikardija, 4 bradikardija): 55/min; 150/90 mm Hg; 90/50 mm Hg; 105/min.", "4, 2, 1, 3", ""),
    K(ZA, 1, "Povežite (1 retenca, 2 anurija, 3 disurija, 4 poliurija): ni urina; zastoj urina v mehurju; boleče uriniranje; velike količine urina.", "2, 1, 3, 4", ""),
    K(POS, 1, "Povežite (1 diuretiki, 2 analgetiki, 3 antipiretiki, 4 antibiotiki): odvajanje vode; zniževanje temperature; bakterijske okužbe; proti bolečinam.", "1, 3, 4, 2", ""),
    K(INT, 1, "Povežite (1 diabetes, 2 pljučnica, 3 celiakija, 4 obstipacija): živila z vlakninami; merjenje SpO2; merjenje krvnega sladkorja; brezglutenska dieta.", "4, 2, 1, 3", ""),
    K(VAR, 1, "Povežite (1 AIDS, 2 salmoneloza, 3 lymska borelioza, 4 norice): preprečimo praskanje, prhanje s toplo vodo; repelenti; nezaščiten spolni odnos; okužena hrana.", "4, 3, 1, 2", ""),
    K(ZO, 1, "Povežite (1 soor oris, 2 intertrigo, 3 temenice, 4 patološka zlatenica): nega lasišča; fototerapija; umivanje in mazanje kožnih gub; odstranjevanje oblog v ustih.", "3, 4, 2, 1", ""),
    K(ZO, 1, "Povežite znak (1 prirojena srčna napaka, 2 hiperglikemija, 3 cistitis, 4 levkemija): zadah po acetonu; petehije; pekoče uriniranje; betičasti prsti.", "2, 4, 3, 1", ""),
    K(PP, 1, "Razvrstite poškodovance (1 najprej): opeklina podlakti; huda krvavitev iz karotide; zvin gležnja.", "2, 1, 3", ""),
    K(ZA, 1, "Naštejte dva načina merjenja temperature telesnega jedra.", "dva od: rektalno, timpanično (v ušesu), oralno", ""),
    K(INT, 1, "Kaj je disfagija?", "oteženo požiranje oziroma občutek ustavljanja hrane v požiralniku", ""),
    K(POS, 1, "V katerih primerih čistilne klizme ne smemo dati (tri)?", "tri od: bruhanje, bolečine v trebuhu, driska, krvavitev iz prebavil, začetna nosečnost, grozeči splav ali prezgodnji porod, akutna vnetja v trebuhu",
      "Pri vnetju (npr. slepiča) bi klizma lahko povzročila predrtje črevesa."),
    K(ZA, 1, "Kdaj je potrebna poostrena higiena ustne votline (tri)?", "tri od: spremembe v ustih, vročina, hranjenje po sondi ali stomi, operacija v ustih, motnje požiranja, dihanje skozi usta, nezavest, intubacija, umirajoči, citostatiki, bruhanje", ""),
    K(PP, 1, "Poškodovanec ima globoko zadrt tujek v stegnu. Kako oskrbimo rano?", "rano sterilno pokrijemo tako, da tujka ne premikamo", "Tujek zapira poškodovane žile; če ga izvlečemo, lahko rana močno zakrvavi."),
    K(INT, 1, "Pri pacientu na citostatikih je ustna sluznica pordela in otekla z nekaj razjedami; težko žveči in požira. Katera stopnja stomatitisa je to?", "druga stopnja", ""),
    K(VAR, 1, "Kateri pogoji morajo biti izpolnjeni za nastanek nalezljive bolezni (Vogralikova veriga)?", "vir okužbe, pot prenosa, vstopno mesto, količina in virulenca mikroorganizmov, dovzetnost organizma", ""),
    K(ZO, 1, "Kaj je mlečna formula?", "industrijsko pripravljen nadomestek materinega mleka, ki mu je po sestavi čim bolj prilagojen", ""),
    K(ZO, 1, "Naštejte tri znake vnetja srednjega ušesa.", "tri od: bolečina v ušesu, občutljivost na dotik, vročina, odklanjanje hrane, nespečnost, slabši sluh, izcedek iz ušesa, nemir in prijemanje za uho", ""),
]

POLA2 = [
    S("Urinska inkontinenca", [ZA, STA], "65-letna pacientka ima inkontinenco urina.", [
        P(1, "Kaj je inkontinenca urina?", "nehoteno, nenadzorovano uhajanje urina", ""),
        P(1, "Naštejte tri vrste uretralne inkontinence.", "tri od: stresna (med naporom), urgentna, prelivna, popolna, funkcionalna, mešana",
          "Pri stresni inkontinenci urin uide ob kašlju ali dvigovanju, pri urgentni se pojavi nenadna, močna potreba po uriniranju."),
        P(2, "Opišite pet intervencij pri inkontinenci.", "pet od: primeren pripomoček, osebna higiena in poostrena anogenitalna nega, zaščitna krema, redna menjava pripomočka, pogovor in psihična podpora, vaje za medenično dno, uravnotežena prehrana in dovolj tekočine, brez alkohola in kave, preprečevanje zaprtja, izogibanje težkim naporom, redna telesna dejavnost",
          "Pacientka ne sme omejevati pitja, ker koncentriran urin draži mehur."),
    ]),
    S("Hemipareza in negibljivost", [STA, ZA], "87-letni pacient ima zaradi hemipareze omejeno gibljivost.", [
        P(1, "Kaj je hemipareza?", "delna ohromelost ene polovice telesa", ""),
        P(2, "Naštejte štiri najpogostejše zaplete omejene gibljivosti.", "razjeda zaradi pritiska, kontrakture, venska tromboza, zastojna pljučnica", ""),
        P(1, "Na koliko časa obračamo pacienta?", "vsaki 2 uri", ""),
    ]),
    S("Pljučnica", [INT], "V bolnišnico je sprejet pacient s pljučnico.", [
        P(1, "Naštejte tri značilne znake pljučnice.", "tri od: produktiven kašelj, dispneja, vročina, mrzlica, znojenje, bolečina v prsih, cianoza, slab apetit, tahikardija, tahipneja", ""),
        P(1, "Opišite tri intervencije pri dihanju in krvnem obtoku.", "tri od: vitalne funkcije, saturacija, proste dihalne poti (aspiracija), inhalacije in kisik po naročilu, zračenje in vlaženje prostora, polsedeči položaj in spreminjanje položaja", ""),
        P(1, "Opišite dve intervenciji pri prehranjevanju in pitju.", "dve od: manjši obroki večkrat na dan, lahka, vitaminska in kalorična hrana, dovolj mlačne tekočine", ""),
    ]),
    S("Zlom stegnenice", [PP], "V prometni nesreči je poškodovanec utrpel poškodbo, prikazano na sliki: stegnenica je zlomljena na sredini, koža na sliki ni predrta.", [
        P(1, "Poimenujte poškodbo.", "zaprti zlom stegnenice", "Zadostuje »zlom stegnenice«."),
        P(2, "Opišite zaporedje ukrepov prve pomoči (pet).", "pet od: poskrbimo za varnost, ocenimo stanje, pokličemo 112, poškodovanca ne slačimo in ne sezuvamo, le razrahljamo vezalke, imobiliziramo ud, opazujemo in poskrbimo za prevoz",
          "Pri zlomu stegnenice se lahko v mišice izlije do liter in pol krvi, zato pazimo na znake šoka."),
    ]),
    S("Popolna zapora dihalne poti", [PP], "Odraslemu je med jedjo zašel grižljaj v sapnik in nastala je popolna zapora dihalne poti.", [
        P(2, "Naštejte štiri znake popolne zapore.", "štiri od: dušenje, bled, nato zaripel in pomodrel obraz, roka na vratu, nemir in strah, napete žile na vratu, težko sunkovito dihanje, piskajoči ali grčeči glasovi, nenadna nezavest", ""),
        P(1, "Opišite ukrepe prve pomoči (dva).", "dva od: izmenično 5 udarcev med lopatici, 5 pritiskov na trebuh (Heimlichov prijem), opazovanje uspešnosti",
          "Pri Heimlichovem prijemu pest položimo med popek in žličko ter močno potisnemo navznoter in navzgor."),
        P(1, "Kako ukrepamo, če oseba preneha dihati?", "pokličemo 112 in začnemo TPO", "Stisi prsnega koša lahko tujek tudi potisnejo ven."),
    ]),
    S("Nihanje krvnega sladkorja", [INT], "Pacientka s sladkorno boleznijo se zdravi z inzulinom; krvni sladkor ji pogosto niha.", [
        P(2, "Naštejte pet znakov hipoglikemije.", "pet od: motnje vida, slaba zbranost, potenje, bleda koža, napet mišični tonus, krči, lakota, razdražljivost, šumenje v glavi, mravljinci, tremor, motnje zavesti",
          "Za pet 2 točki, za štiri ali tri 1 točka."),
        P(2, "Naštejte pet znakov hiperglikemije.", "pet od: močna žeja, poliurija, bolečina v žlički, utrujenost, slabost in bruhanje, zadah po acetonu, tahipneja in tahikardija, hipotenzija, suha topla koža, neješčnost, zaspanost", ""),
        P(1, "Pri kateri vrednosti inzulina ne damo?", "pod 4 mmol/l", ""),
        P(1, "Kaj naj pacientka zaužije po aplikaciji inzulina?", "obrok hrane", "Inzulin brez hrane povzroči hipoglikemijo."),
    ]),
    S("Vročinski krči", [ZO], "Šestmesečnemu dojenčku je temperatura nenadoma narasla na 39,6 °C; pojavili so se vročinski krči.", [
        P(1, "Naštejte tri znake vročinskih krčev.", "tri od: tonično-klonični krči, zavijanje oči, nenadzorovano izločanje, otrok ne diha, izguba zavesti", ""),
        P(1, "V kateri položaj namestimo dojenčka?", "v stabilni bočni položaj", ""),
        P(1, "Opišite dve intervenciji pri vzdrževanju normalne temperature.", "dve od: antipiretiki ali mlačna kopel po naročilu, merjenje temperature, dokumentiranje in poročanje", ""),
    ]),
    S("Prirojena srčna napaka", [ZO], "V bolnišnico je sprejet dojenček s prirojeno srčno napako.", [
        P(1, "Naštejte tri značilne znake.", "tri od: dispneja, cianoza, tahikardija, hipoksemija, edemi, izstopajoče vratne vene, oligurija, hitra utrujenost", ""),
        P(1, "Opišite tri intervencije pri dihanju.", "tri od: lažje dihanje (dvignjeno vzglavje, mikroklima 20–22 °C in 60 % vlažnosti), vitalne funkcije, saturacija, kisik po naročilu, opazovanje", ""),
        P(1, "Opišite dve intervenciji pri prehranjevanju.", "dve od: uravnotežena lahka hrana, manjši pogosti obroki, počasno hranjenje, tehtanje, omejitev tekočine po naročilu", "Dojenček se pri sesanju hitro utrudi, zato je več manjših obrokov."),
    ]),
]
