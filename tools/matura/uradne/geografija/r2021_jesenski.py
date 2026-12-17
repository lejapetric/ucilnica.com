# Geografija, jesenski rok 2021, 1. izpitni dan (M212-501-1-1, M212-501-1-2, navodila M212-501-1-3)
LETO = 2021
ROK = "jesenski"
DATUM = "27. avgust 2021"
RIC = {
    "pola1": "https://www.ric.si/mma/M212-501-1-1.pdf/2022040407574820/?m=1649051868",
    "pola2": "https://www.ric.si/mma/M212-501-1-2.pdf/2022040407574823/?m=1649051868",
    "ocenjevanje": "https://www.ric.si/mma/M212-501-1-3.pdf/2022040413031439/?m=1649070194",
}

POJ2 = "Za popolno pojasnitev 2 točki, za samo opis 1 točka."
POJ1 = "Za popolno pojasnitev 1 točka, za samo opis 0 točk."

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 1: Obča geografija – Regionalna geografija sveta in Evrope
# ---------------------------------------------------------------------------------------------------------------
POLA1 = [
    R("Obča", [
        Q(OBCA, 2, """Imenujte najstarejšo dobo Zemljine geološke zgodovine in orogenezo, ki je bila najintenzivnejša v kenozoiku.

Geološka doba: ______
Orogeneza: ______""",
          ["(1) predkambrij", "(1) alpidska"]),
        Q(OBCA, 2, """Na sliki 7 v barvni prilogi so s črkami A, B in C označena območja z različnimi vrstami kamnin. Imenujte vrsti kamnin po nastanku, ki sta označeni s črkama A in C.

A: ______
C: ______""",
          ["(1) A, ena od: sedimentne / sedimenti / usedline",
           "(1) C, ena od: magmatske / vulkanske / predornine / globočnine"],
          slika="Slika 7 (barvna priloga): blokdiagram krogotoka kamnin: A so plasti ob morju, kjer se odlagajo usedline, "
                "B kamnine v globini pod pritiskom in vročino, C magma, ki se dviga skozi skorjo na površje (vulkan)."),
        Q(OBCA, 2, """Imenujte prevladujoči tip reliefa, ki ga prikazuje slika 8 v barvni prilogi, in reliefno obliko, ki je na sliki 8 označena s črko A.

Tip reliefa: ______
Reliefna oblika: ______""",
          ["(1) ena od: rečni / fluvialni / normalni (relief)",
           "(1) ena od: mrtvi rokav / mrtvica / mrtvi meander / mrtvi okljuk / mokrišče"],
          slika="Slika 8 (barvna priloga): blokdiagram reke od gorskega povirja do širokega nižinskega dela z meandri; A kaže "
                "na odrezan, s tokom nepovezan lok ob vijugasti reki v ravnini."),
        Q(OBCA, 2, "Pojasnite vpliv temperature na oblikovanje površja nad gozdno mejo na sliki 8 v barvni prilogi.",
          ["(2) ena od:",
           "• Temperaturna nihanja povzročajo mehansko preperevanje.",
           "• Temperaturna nihanja povzročajo razpoke in postopen razpad kamnine.",
           "• Zaradi nihanja temperature kamnine razpadajo / je več podorov / je več melišč.",
           "• Zaradi golega površja so kamnine bolj izpostavljene temperaturnim nihanjem, zato hitreje razpadajo.",
           "• Pogostejše zmrzovanje in taljenje vode povzroča hitrejše razpadanje kamnin / krčenje in raztezanje kamnin.",
           "• Zaradi nižjih temperatur prihaja do ledeniškega preoblikovanja / erozije / akumulacije."],
          dodatno=POJ2),
        Q(OBCA, 2, "Pojasnite negativni vpliv kraškega tipa reliefa na poselitev.",
          ["(2) ena od:",
           "• Ker je prst plitva, je gostota poselitve manjša.",
           "• Zaradi vodoprepustnih tal je površinska voda manj dostopna / ni površinskih voda / je skalna voda manj "
           "dostopna.",
           "• Zaradi neprepustne / slabo prepustne podlage so kraška polja poplavljena.",
           "• Zaradi pogostih poplav na kraških poljih so poseljeni le višji deli.",
           "• Ker je površje razgibano / so kraški pojavi, je otežena gradnja naselij / je manjša poselitev."],
          dodatno=POJ2),
    ]),
    R("Svet 1", [
        Q(SVET, 2, """Imenujte jezeri, ki sta na sliki 1 označeni s črkama A in B.

A: ______
B: ______""",
          ["(1) A: Kaspijsko jezero", "(1) B: Tanganjiško (jezero) / Tanganjika"],
          slika="Slika 1: nemi zemljevid Evrope, Afrike in Azije; A kaže na veliko jezero med Kavkazom in Srednjo Azijo, "
                "B na podolgovato jezero v Vzhodni Afriki, C je puščica ob jugovzhodni obali Afrike (morski tok proti "
                "jugu)."),
        Q(SVET, 2, """Slika 2 prikazuje slanost svetovnih morij in oceanov glede na geografsko širino. Opišite dva vzroka za stopnjo slanosti na območjih z geografsko širino, ki so na sliki 2 označena s črko A.

1 ______
2 ______""",
          ["(2) dve od: visoke temperature; veliko izhlapevanje; malo padavin; majhen dotok rek; območje stalnega visokega "
           "zračnega tlaka / spuščanja zraka"],
          slika="Slika 2: graf slanosti (32–36 ‰) po geografski širini; slanost je najvišja (okoli 35,8 ‰) okoli 20–25° "
                "severne in južne širine (A), ob ekvatorju nekoliko nižja, proti polom najnižja."),
        Q(SVET, 2, """Slika 9 v barvni prilogi prikazuje del toka Rumene reke. Obkrožite del toka, ki ga prikazuje, in opišite vzrok za svojo odločitev.

DEL TOKA: spodnji tok reke · zgornji tok reke
Opis: ______""",
          ["(1) spodnji tok reke",
           "(1) ena od: akumulacija materiala / nanosi reke / nanosi puhlice; zaščitni / varovalni nasipi; dvignjena "
           "struga; ravno površje; meandriranje / nastajanje meandrov (okljukov, rokavov); možnost poplav; izgonska "
           "struga"],
          slika="Slika 9 (barvna priloga): blokdiagram široke ravnine, po kateri teče reka med nasipi; struga je dvignjena "
                "nad okoliška polja in naselja."),
        Q(SVET, 2, "Pojasnite vpliv morskega toka, ki je na sliki 1 v nalogi 6 označen s črko C, na podnebne značilnosti "
                   "jugovzhodne Afrike, če bi se gibal v nasprotni smeri.",
          ["(2) ena od:",
           "• Zaradi hladnega morskega toka bi nastale puščave / bi bilo bolj suho / bi bilo manj padavin.",
           "• Zaradi hladnega morskega toka bi bile temperature nižje / bi bilo hladnejše."],
          dodatno=POJ2),
        Q(SVET, 2, """Na sliki 3 je območje Avstralije. V dva kvadrata na sliki 3 napišite črko tiste trditve, ki najbolje opisuje hidrološke značilnosti posameznega območja.

A Vlažno subtropsko podnebje omogoča stalno rečno mrežo, kjer se reke izlivajo v morje.
B Največje zaloge podzemne vode so v arteškem bazenu med neprepustnima plastema kamnin.""",
          ["(2) B v kvadratu v notranjosti vzhodne Avstralije (Queensland, Veliki arteški bazen); A v kvadratu na "
           "jugovzhodu (porečje Murraya, Novi Južni Wales)"],
          slika="Slika 3: zemljevid Avstralije s petimi praznimi kvadrati: na severozahodu, v osrednji Avstraliji pri Alice "
                "Springsu, v notranjosti vzhodne Avstralije (Queensland), na jugozahodu pri Perthu, na jugovzhodu in na "
                "Tasmaniji."),
    ]),
    R("Svet 2", [
        Q(SVET, 2, """V besedilu dva pojma napačno opisujeta značilnosti selilnega poljedelstva. Obkrožite ju.

Selilno poljedelstvo velja za eno najstarejših oblik samooskrbnega poljedelstva. Kmetje za pridobivanje novih kmetijskih površin požgejo naravno rastlinstvo, kar se dogaja predvsem na območjih s tropskim polsuhim podnebjem. Ko se tla po nekaj letih izčrpajo, postopek ponovijo na drugi lokaciji. Glavni pridelki so bombaž in gomoljnice (sladki krompir).

najstarejša oblika · samooskrbno poljedelstvo · naravno rastlinstvo · tropsko polsuho podnebje · bombaž · gomoljnice""",
          ["(1) tropsko polsuho podnebje", "(1) bombaž"]),
        Q(SVET, 2, """Na črto pred vsako trditev napišite številko kmetijskega območja ZDA iz legende slike 10 v barvni prilogi, ki ustreza opisu.

______ Nastalo je zaradi velike potrebe po vsakodnevni oskrbi mest s kmetijskimi proizvodi.
______ Kmetijsko območje, kjer prevladuje ekstenzivna živinoreja.""",
          ["(1) 2", "(1) 1"],
          slika="Slika 10 (barvna priloga): zemljevid kmetijskih območij ZDA. Območje 1 (oranžno) pokriva zahod, 2 (modro) "
                "severovzhod okoli Velikih jezer in ob atlantski obali, 3 (belo) jugovzhod, 4 in 5 (rumeno) osrednje "
                "nižine; posebej so označeni še sadjarstvo, mešano kmetijstvo, pas subtropskih kultur ter zelenjadarstvo "
                "in mlečna živinoreja."),
        Q(SVET, 2, """Opišite dve spremembi, ki ju je doživelo kmetijsko območje, označeno v legendi slike 10 v barvni prilogi s številko 3.

1 ______
2 ______""",
          ["(2) dve od: zmanjšana pridelava bombaža; razvoj perutninarstva; porast pridelave krmnih rastlin (koruza, žito, "
           "soja); usmerjenost v več različnih kmetijskih kultur; uveljavljanje mešanega kmetijstva …"]),
        Q(SVET, 2, "Pojasnite vpliv zelene revolucije na značilnosti podtalnice.",
          ["(2) ena od:",
           "• Zaradi intenzivnega kmetijstva / povečane uporabe gnojil / pesticidov je podtalnica bolj onesnažena / "
           "manj pitna.",
           "• Zaradi širitve namakalnih sistemov se je gladina podtalnice znižala.",
           "• Zaradi večjega števila prebivalcev / manj lakote / nižje umrljivosti se poveča poraba vode."],
          dodatno=POJ2),
        Q(SVET, 2, "Pojasnite vpliv naravnih razmer na prevladujočo usmeritev kmetijstva na območju Avstralije, ki je v "
                   "legendi slike 4 označeno s črko A.",
          ["(2) ena od:",
           "• Zaradi savanskega podnebja se razvije (ekstenzivna) govedoreja / (pašna) živinoreja.",
           "• Zaradi večje količine padavin se razvije govedoreja.",
           "• Zaradi travnatega rastlinstva / savane se razvije živinoreja.",
           "• Zaradi deževne dobe / zadostne količine padavin (nad 500 mm) se razvije govedoreja.",
           "• Zaradi dostopnosti do arteške / subarteške vode se je razvila živinoreja."],
          dodatno=POJ2,
          slika="Slika 4: zemljevid kmetijskih območij Avstralije; območje A (mrežasti vzorec) pokriva sever in vzhodno "
                "notranjost (savana), notranjost je brez kmetijstva."),
    ]),
    R("Evropa 1", [
        Q(EVR, 2, """Izbranima območjema v Evropi določite prevladujoči tip podnebja, tako da na črto pred njima napišete ustrezno številko podnebnega tipa.

1 oceansko podnebje · 2 celinsko vlažno podnebje · 3 sredozemsko podnebje · 4 celinsko polsuho podnebje · 5 zmerno hladno podnebje

______ osrednja Finska
______ jugozahod Francije""",
          ["(1) osrednja Finska: 5", "(1) jugozahod Francije: 1"]),
        Q(EVR, 2, """Obkrožite podnebni dejavnik, ki je odločilno vplival na precej nižjo povprečno januarsko temperaturo območja, na sliki 5 označenega s črko A, v primerjavi z območjem, označenim s črko B. Obkrožite črko, s katero je označeno območje z najnižjo letno količino padavin.

PODNEBNI DEJAVNIK: geografska širina · relief · morski tokovi · odklonska (Coriolisova) sila · razporeditev kopnega in morja
Črka območja z najnižjo letno količino padavin: A · B · C · D""",
          ["(1) razporeditev kopnega in morja", "(1) A"],
          slika="Slika 5: nemi zemljevid Evrope; A je v Rusiji (vzhodna Evropa), B na Poljskem, C v Franciji, D v južni "
                "Italiji."),
        Q(EVR, 3, """Obkrožite črko pred pravilno trditvijo in opišite dve značilnosti tundrskega rastlinstva.

V Vzhodni Evropi si od severa (Barentsovo morje) proti jugu do Črnega morja sledijo skupine naravnega rastlinstva v tem vrstnem redu:

Opis:
1 ______
2 ______""",
          ["(1) D",
           "(2) opis, dve od: hladnoljubne rastline, prilagojene na nižje temperature; vlagoljubne rastline / higrofiti; "
           "malo rastlinskih vrst; mahovi / lišaji / odporne zeliščne vrste / pritlikavi grmi; uspeva v subpolarnem pasu"],
          izbire=["tundrsko rastlinstvo, iglasti gozd, stepsko rastlinstvo, listnati gozd.",
                  "iglasti gozd, tundrsko rastlinstvo, listnati gozd, stepsko rastlinstvo.",
                  "tundrsko rastlinstvo, stepsko rastlinstvo, iglasti gozd, listnati gozd.",
                  "tundrsko rastlinstvo, iglasti gozd, listnati gozd, stepsko rastlinstvo.",
                  "tundrsko rastlinstvo, listnati gozd, iglasti gozd, stepsko rastlinstvo."]),
        Q(EVR, 3, """S pomočjo vremenske karte na sliki 11 v barvni prilogi rešite nalogo.

Eno izmed glavnih mest severnoevropskih držav ima zračni tlak 1020 hPa. Imenujte ga.
Pojasnite spremembo vremena na Siciliji v prihodnjih dneh.""",
          ["(1) Kopenhagen / København",
           "(2) pojasnitev, ena od:",
           "• Območje nizkega zračnega tlaka / ciklona se bo pomaknilo proti vzhodu, zato se bo razjasnilo / bo manj "
           "oblakov / bo sončno / bo jasno.",
           "• Zračni tlak se bo povišal / območje bo prišlo pod vpliv visokega zračnega tlaka, zato se bo razjasnilo / "
           "bo sončno / bo jasno."],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 2 točki, za samo opis 1 točka.",
          slika="Slika 11 (barvna priloga): vremenska karta Evrope 23. 5. 2011 z izobarami: globok ciklon (okoli 985 hPa) "
                "nad severnim Atlantikom med Islandijo in Britanskim otočjem, nad Dansko izobara okoli 1020 hPa, nad "
                "Iberskim polotokom 1025 hPa; nad južno Italijo in Sicilijo je manjše območje nižjega tlaka z oblaki."),
    ]),
    R("Evropa 2", [
        Q(EVR, 2, """Imenujte jezikovno skupino, ki je v legendi na sliki 12 v barvni prilogi označena s črko A, in eno izmed držav, v kateri ta jezikovna skupina prevladuje.

A (ime jezikovne skupine): ______
Ime države: ______""",
          ["(1) ugrofinska", "(1) ena od: Madžarska / Finska / Estonija"],
          slika="Slika 12 (barvna priloga): zemljevid jezikovnih skupin Evrope; A (svetlo modro) je med neindoevropskimi "
                "jeziki in pokriva Finsko, Estonijo in Madžarsko."),
        Q(EVR, 2, """S pomočjo slike 13 v barvni prilogi, ki prikazuje selitvene tokove in begunsko krizo po letu 2015, pred trditev napišite DA, če je pravilna, in NE, če je napačna.

______ Največ migrantov prihaja v Evropo iz Afrike preko Sardinije.
______ Evropska država, ki je sprejela največ migrantov, je Nemčija.""",
          ["(1) NE", "(1) DA"],
          slika="Slika 13 (barvna priloga): zemljevid selitvenih tokov po letu 2015: države izvora v Afriki in na Bližnjem "
                "vzhodu, tranzitne države in glavne poti (Balkanska pot, italijanska pot čez Sicilijo, iberska pot, "
                "Kanarski otoki); največji krog sprejetih migrantov je v Nemčiji, velik tudi na Švedskem."),
        Q(EVR, 2, """Opišite gospodarsko in demografsko posledico današnjih migracij v državah priseljevanja.

Opis (gospodarska): ______
Opis (demografska): ______""",
          ["(1) gospodarska, ena od: več delovne sile; cenejša delovna sila; dvig števila zaposlenih; večja gospodarska "
           "rast; večji delež brezposelnih; večji stroški za državo; več socialne pomoči; pomanjkanje delovnih mest",
           "(1) demografska, ena od: višja rodnost / naravni prirastek (priseljencev); več mladega prebivalstva; "
           "zmanjševanje deleža avtohtonega prebivalstva; pestrejša narodna / verska / jezikovna sestava; narodna / "
           "verska / jezikovna / kulturna trenja; dvig števila zaposlenih; večji delež brezposelnih"],
          dodatno="Rešitvi se ne smeta podvajati."),
        Q(EVR, 2, """Slika 14 v barvni prilogi prikazuje delež prebivalstva z ruskim maternim jezikom v Ukrajini po popisu leta 2001. Imenujte proces, ki je povzročil jezikovno delitev Ukrajine in je bil značilen za obdobje po II. svetovni vojni v Vzhodni Evropi. Opišite politično posledico, ki izhaja iz nesoglasij med različnima jezikovno-narodnostnima skupinama v državi.

Ime procesa: ______
Opis: ______""",
          ["(1) rusifikacija / priseljevanje Rusov",
           "(1) ena od: vojaški spopadi (konflikti) / vojne; politična kriza; boj za oblast; ustanovitev samostojnih "
           "območij; odcepitve posameznih delov države"],
          slika="Slika 14 (barvna priloga): zemljevid Ukrajine po deležu prebivalstva z ruskim maternim jezikom (2001): na "
                "zahodu in v osrednjem delu manj kot 25 %, na vzhodu in jugu 25–74 %, na Krimu in v Donbasu več kot "
                "75 %; označena sta Krim (priključen Rusiji) in območja pod nadzorom proruskih separatistov."),
        Q(EVR, 2, """S pomočjo slike 6, ki prikazuje deleže posameznih veroizpovedi na Severnem Irskem v letih 1961, 1991 in 2011, napišite veroizpoved, ki je v legendi označena s črko A. Opišite politične težnje pripadnikov te veroizpovedi na Severnem Irskem.

Veroizpoved: ______
Opis: ______""",
          ["(1) katoliška", "(1) ena od: priključitev k matični državi Irski / odcepitev od Združenega kraljestva"],
          slika="Slika 6: stolpčni graf veroizpovedi na Severnem Irskem 1961, 1991, 2011: protestantske veroizpovedi se "
                "zmanjšujejo (z okoli 60 % na okoli 35 %), veroizpoved A ostaja okoli 35–41 %, raste delež ljudi brez "
                "veroizpovedi."),
    ]),
]

RAZ1 = {
    1: "Najstarejša geološka doba je predkambrij. V kenozoiku je potekala alpidska orogeneza (Alpe, Himalaja).",
    2: "A so usedline, ki se odlagajo v morju – sedimentne kamnine. C nastane iz strjene magme – magmatske kamnine.",
    3: "Relief na sliki je oblikovala reka – rečni (fluvialni) relief. A je odrezan meander – mrtvi rokav (mrtvica).",
    4: "Nad gozdno mejo je skala gola, temperatura pa se hitro spreminja: voda v razpokah zmrzuje in se taja, zato "
       "kamnina razpada (mehansko preperevanje) in nastajajo melišča.",
    5: "Na krasu voda ponikne, zato manjka površinske vode, prsti so plitve, površje pa razgibano z vrtačami – "
       "poselitev je redka, na kraških poljih pa omejena na robove zaradi poplav.",
    6: "A je Kaspijsko jezero, B Tanganjiško jezero v Vzhodnoafriškem tektonskem jarku.",
    7: "Okoli povratnikov je stalen visok zračni tlak: zrak se spušča, padavin je malo, voda pa zaradi vročine močno "
       "izhlapeva – zato je slanost največja.",
    8: "Na sliki je široka ravnina, reka teče med nasipi in ima zaradi nanosov dvignjeno strugo – to je spodnji tok.",
    9: "Ob jugovzhodni Afriki teče topel tok, ki prinaša vlago. Če bi tekel v nasprotni smeri, bi prinašal hladno vodo "
       "z juga: bilo bi hladneje in bolj suho, nastala bi lahko puščava.",
    10: "Veliki arteški bazen je v notranjosti vzhodne Avstralije (B). Stalne reke, ki se izlivajo v morje, so na vlažnem "
        "subtropskem jugovzhodu (A).",
    11: "Selilno poljedelstvo je v vlažnih tropih (deževni gozd), ne v polsuhih območjih, glavni pridelki pa so "
        "gomoljnice, koruza in riž, ne bombaž.",
    12: "Ob velikih mestih severovzhoda se je razvilo mlečno in zelenjadarsko kmetijstvo za vsakodnevno oskrbo (2). Na "
        "suhem zahodu prevladuje ekstenzivna živinoreja (1).",
    13: "Jug ZDA (3) je bil nekoč bombažni pas. Pridelava bombaža se je zmanjšala, kmetijstvo pa se je preusmerilo v "
        "mešano kmetijstvo, krmne rastline (soja, koruza) in perutninarstvo.",
    14: "Zelena revolucija je prinesla gnojila, pesticide in namakanje. Gnojila onesnažujejo podtalnico, črpanje za "
        "namakanje pa znižuje njeno gladino.",
    15: "Na severu in vzhodu (A) je savana z deževno dobo in pašniki, zato prevladuje ekstenzivna govedoreja (pašna "
        "živinoreja), vodo pa dajejo tudi arteški vodnjaki.",
    16: "Osrednja Finska ima zmerno hladno podnebje (5), jugozahod Francije oceansko (1).",
    17: "A je globoko v celini, daleč od blažilnega vpliva Atlantika, zato je januar mrzel – odloča razporeditev kopnega "
        "in morja. Območje A ima zaradi celinske lege tudi najmanj padavin.",
    18: "Od severa proti jugu si sledijo tundra, tajga, listnati gozd in stepa (D). V tundri rastejo mahovi, lišaji in "
        "pritlikavo grmičevje, ki prenesejo mraz, vlago in kratko poletje.",
    19: "Izobara 1020 hPa poteka nad Kopenhagnom. Ciklon nad Sicilijo se bo pomaknil proti vzhodu, pritisnil bo višji "
        "zračni tlak, zato se bo razjasnilo.",
    20: "A je ugrofinska skupina (madžarščina, finščina, estonščina).",
    21: "Največ migrantov je prišlo po Balkanski poti in čez Sicilijo, ne čez Sardinijo (NE). Največ jih je sprejela "
        "Nemčija (DA).",
    22: "Priseljenci prinašajo delovno silo, a tudi stroške socialne pomoči. Povečajo delež mladih in rodnost ter "
        "naredijo prebivalstvo bolj pestro, kar lahko vodi v kulturna trenja.",
    23: "Po vojni so v vzhodno Ukrajino priseljevali Ruse in uvajali ruščino (rusifikacija). Razkol med ruskim in "
        "ukrajinskim delom je pripeljal do priključitve Krima Rusiji in vojne v Donbasu.",
    24: "Na Severnem Irskem sta glavni skupini protestanti in katoličani (A). Katoličani si večinoma želijo združitve z "
        "Republiko Irsko.",
}

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 2: Obča geografija – Geografija Slovenije
# ---------------------------------------------------------------------------------------------------------------
POLA2 = [
    R("Obča", [
        Q(OBCA, 2, """Na črto pred vsako trditev napišite vrsto prometa, ki ga le-ta opisuje. Izbirajte med: letalski promet, železniški promet, cestni promet, morski promet.

______ Izrazito prevladuje tovorni promet, za potnike pa je zanimiv predvsem kot turistična oblika prometa.
______ Predstavlja učinkovito obliko javnega prometa. V Evropi je po razvitosti te vrste prometa poznana Švica, v svetu pa Japonska.""",
          ["(1) morski promet", "(1) železniški promet"]),
        Q(OBCA, 2, """Opišite dva negativna učinka, poleg onesnaževanja voda, ki ju morski promet povzroča v okolju.

1 ______
2 ______""",
          ["(2) dve od: onesnaževanje zraka / svetlobno onesnaževanje; povečan hrup; širitev tujerodnih / invazivnih "
           "živalskih in rastlinskih vrst; poraba prostora / gradnja pristanišč; prostorski konflikti; izumiranje vrst "
           "zaradi onesnaževanja …"]),
        Q(OBCA, 2, """Glede na besedilo pojasnite vpliv množičnega turizma na življenje domačinov v svetovno znanih turističnih središčih.

Benečanom turisti, ki v poletnih mesecih še v večjih trumah zasedejo to starodavno mesto v laguni, že pošteno načenjajo živce. Protestnih shodov je vse več, prebivalci pa pravijo, da če se bo tako nadaljevalo, kmalu v mestu ne bo več nobenega domačina, kar bi za Benetke pomenilo tragedijo.""",
          ["(2) ena od:",
           "• Zaradi turistične infrastrukture so visoke cene nepremičnin.",
           "• Zaradi množičnega obiska je gneča / sta hrup in gneča stalen pojav.",
           "• Zaradi velikega števila turistov so visoke cene v trgovinah / lokalih.",
           "• Ponudba mest je osredotočena na potrebe gostov in ne domačinov.",
           "• Zaradi večjega števila turistov je večja poraba pitne vode / večja onesnaženost okolja (zraka / vode).",
           "• Zaradi turizma je več kriminala / več sive ekonomije / več dela na črno / se domačini odseljujejo …"],
          dodatno=POJ2),
        Q(OBCA, 2, "Slika 1 prikazuje število turističnih prihodov po svetovnih območjih v obdobju 1950–2016. Pojasnite "
                   "vzrok za enega od, na sliki vidnih, padcev turističnih prihodov po letu 2000.",
          ["(2) ena od:",
           "• Zaradi terorističnih napadov je bila varnost slabša.",
           "• Zaradi strahu pred terorizmom se ljudje niso odločali za potovanja.",
           "• Zaradi svetovne gospodarske krize je bilo manj vlaganj v turizem.",
           "• Zaradi svetovne gospodarske krize so imeli ljudje manj sredstev / denarja za potovanja …"],
          dodatno=POJ2,
          slika="Slika 1: ploskovni graf turističnih prihodov po regijah 1950–2016 (Evropa, Obe Ameriki, Azija in Tihi "
                "ocean, Srednji vzhod, Afrika) – skupaj z okoli 25 milijonov na 1,2 milijarde; manjša padca sta okoli "
                "leta 2001 in 2009."),
        Q(OBCA, 2, "Slika 2 prikazuje prometni zastoj v enem izmed evropskih mest. Pojasnite enega od ukrepov, ki bi "
                   "prispeval k ureditvi prometnih razmer z vidika trajnostnega razvoja.",
          ["(2) ena od:",
           "• Z uvedbo javnega prometa / podzemne železnice bi se zmanjšalo število avtomobilov v mestih.",
           "• Z omejitvijo dostopa avtomobilom v mestno središče bi se promet v mestu zmanjšal.",
           "• Z ureditvijo kolesarskih stez / plačljivega vstopa za avtomobile bi se prometna gneča zmanjšala.",
           "• Z ureditvijo parkirišč na obrobju mesta in dostopom z javnim potniškim prometom v središče mesta bi se "
           "gneča / zastoji zmanjšali …"],
          dodatno=POJ2,
          slika="Slika 2: fotografija mestne ulice, zapolnjene z avtomobili, taksiji in tramvaji."),
    ]),
    R("Slovenija 1", [
        Q(SLO, 2, """Na črti v besedilu, ki opisuje značilnosti slovenskega morja, vpišite ustrezni številki. Izbirajte med številkami: 25, 33, 37, 50, 60, 100.

V Sloveniji imamo le okoli 47 km obale, vendar se kljub majhnemu koščku Jadranskega morja uvrščamo med pomorske države. Slovensko morje je plitvi del Tržaškega zaliva in dosega globine do 37 m. Slanost morja je nekoliko višja od svetovnega povprečja in znaša okrog ______ ‰. Temperaturna nihanja površinskega sloja morja so čez leto zelo velika, saj se morje poleti ogreje tudi do 26 °C. Razlika med plimo in oseko izjemoma preseže ______ cm.""",
          ["(1) 37 (‰)", "(1) 100 (cm)"]),
        Q(SLO, 2, """Opišite dva vzroka za večjo ekološko občutljivost morja v Tržaškem zalivu.

1 ______
2 ______""",
          ["(2) dve od: plitvo morje; šibki morski tokovi / počasno izmenjevanje vode; izliv onesnaženih rek; ladijski "
           "promet; komunalne odplake / gosta poselitev; veliko turizma; zaprtost (Tržaškega zaliva); majhnost zaliva"]),
        Q(SLO, 2, """Imenujte reko, ki je na sliki 8 v barvni prilogi označena s črko B. Opišite vzrok, zakaj je reka, ki je na sliki 8 v barvni prilogi označena s črko A, primernejša za izkoriščanje hidroenergije v primerjavi z reko, ki je na isti sliki označena s črko C.

B (reka): ______
Opis: ______""",
          ["(1) Sotla",
           "(1) opis, ena od: večji pretok / več vode; večji padec / strmec; večje porečje; hitrejši / močnejši tok; "
           "večji hidropotencial"],
          slika="Slika 8 (barvna priloga): zemljevid spodnjega Posavja; A je Sava pri Radečah, B mejna reka s Hrvaško pri "
                "Bizeljskem, C reka, ki teče od Novega mesta proti Krškemu polju (Krka)."),
        Q(SLO, 2, """Hidrogram na sliki 3 prikazuje rečni režim ene izmed slovenskih rek. Na sliki 4 s črko X označite tisti kvadrat, ki je na območju prikazanega rečnega režima. Pojasnite rečni pretok reke v prvih treh mesecih v letu.

Pojasnitev: ______""",
          ["(1) X v kvadratu na severozahodu Slovenije (Julijske Alpe, Posočje)",
           "(1) pojasnitev, ena od:",
           "• Vodostaj / rečni pretok je majhen / nizek, ker se večina padavin / snega zadrži na površju.",
           "• Zaradi nizkih temperatur se večina padavin / snega zadrži / ne odteče, zato je vodostaj nizek.",
           "• Povirje reke je v visokogorju, zato je vodostaj / rečni pretok pozimi nizek / majhen.",
           "• Zaradi snežnega zadržka / retinence je nizek / najnižji vodostaj / vodni pretok.",
           "• Zaradi nizke količine padavin je vodostaj nizek."],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk.",
          slika="Slika 3: hidrogram (m³/s): januar 19, februar 16, marec 20, april 38, maj 54, junij 48, julij 34, avgust "
                "21, september 30, oktober 46, november 42, december 28 – višek maja (taljenje snega) in drugi višek "
                "jeseni. Slika 4: zemljevid Slovenije s štirimi kvadrati: na severozahodu, v zahodni Sloveniji, na "
                "jugozahodu ob morju in na vzhodu."),
        Q(SLO, 2, "V krajšem, vsebinsko smiselnem besedilu povežite vse navedene pojme: Pomurska ravnina, raba tal, "
                  "onesnaženost.",
          ["(2) ena od:",
           "• V rabi tal Pomurske ravnine prevladujejo njive / polja, kjer prihaja do velike uporabe zaščitnih sredstev "
           "/ gnojil, zato so reke / podtalnica onesnažene.",
           "• Ob uporabi zaščitnih sredstev / gnojil prihaja na njivah / poljih do onesnaževanja prsti / podtalnice / "
           "rek na območju Pomurske ravnine …"],
          dodatno="Za smiselno uporabljene tri pojme 2 točki, za dva 1 točka."),
    ]),
    R("Slovenija 2", [
        Q(SLO, 2, """Napišite črko, s katero je na sliki 5, ki prikazuje energijske vire za proizvodnjo električne energije in toplote v Sloveniji leta 2016, prikazana hidroenergija, in obkrožite hidroelektrarno na Soči.

Črka: ______
HIDROELEKTRARNA: Vrhovo · Medvode · Plave · Formin · Fala""",
          ["(1) A", "(1) Plave"],
          slika="Slika 5: tortni diagram virov za elektriko in toploto v Sloveniji 2016: B 47 %, premog 34 %, A 12 %, "
                "zemeljski plin 3 %, biogoriva in odpadki 3 %, geotermalna in solarna energija 1 %, nafta 0 %."),
        Q(SLO, 2, """Imenujte regijo severovzhodnega predalpskega hribovja, ki jo prikazuje slika 6, in obkrožite črko pred trditvijo, ki velja za to regijo.

Ime regije: ______""",
          ["(1) ena od: Velenjska kotlina / Šaleška dolina", "(1) B"],
          slika="Slika 6: topografska karta z mesti Šoštanj, Velenje (Lokovica, Podkraj pri Velenju, Škale, Topolšica) in "
                "šrafiranim območjem ugrezanja s jezeri severno od Velenja.",
          izbire=["Premogovništvo se je začelo hitreje razvijati po zgraditvi Južne železnice.",
                  "Premogovne plasti so nastale v terciarnih nanosih.",
                  "Zaradi ugrezanja površja in nastanka jezer je premogovnik v zapiranju."]),
        Q(SLO, 2, """K vsakemu obdobju razvoja industrije v Sloveniji pripišite eno črko ustreznega opisa.

A Velik del industrijske proizvodnje je v tuji lasti.
B Poteka načrtna industrializacija regionalnih središč zunaj industrijskega polmeseca.
C Še vedno prevladuje domač kapital, delež zaposlenih v industriji pa je majhen.
D Zaradi agrarne prenaseljenosti je na voljo veliko delovne sile.

______ po 2. svetovni vojni
______ po obdobju gospodarske krize (2013)""",
          ["(1) po 2. svetovni vojni: B", "(1) po obdobju gospodarske krize (2013): A"]),
        Q(SLO, 2, """Preberite besedilo in obkrožite razmestitveni dejavnik, ki je odločilno vplival na postavitev japonske tovarne industrijskih robotov Yaskawa v Kočevju. Opišite možni vpliv te tovarne na demografske značilnosti Kočevja in okolice.

Z novo tovarno industrijskih robotov Yaskawa v Kočevju Slovenija prevzema vodilno vlogo in postaja najmočnejša enota v evropskem delu Yaskawe Electric za izdelovanje robotov. V nekajmesečni poskusni proizvodnji bodo izdelali do 50 robotov na mesec, marca 2019 pa načrtujejo, da bodo proizvodnjo potrojili, saj morajo mesečno poslati na trg 150 robotov. Yaskawa Slovenija je tudi zelo dobro povezana z univerzitetnim okoljem. V zadnjih letih so za potrebe njenih evropskih podjetij postavili več kompetenčnih centrov. »Nimamo težav s pridobivanjem inženirjev niti nas ne skrbi proizvodni kader. Se bomo pa kadrovsko pripravili tudi na okrepitev raziskovalno-razvojnega oddelka,« pojasnjuje direktor.

RAZMESTITVENI DEJAVNIK: surovine · delovna sila · energijski viri · domači kapital
Opis: ______""",
          ["(1) delovna sila",
           "(1) ena od: možnost zaposlovanja mlade / izobražene / visoko kvalificirane delovne sile; večja gostota "
           "prebivalcev; višja rodnost / naravni prirastek; priseljevanje; manj odseljevanja"]),
        Q(SLO, 2, """Opišite pozitiven vpliv morebitne gradnje hidroelektrarn na Muri, kot jih prikazuje slika 9 v barvni prilogi, na gospodarstvo Pomurja in pojasnite, kakšen bi bil njihov negativen vpliv na okolje, če bi jih zgradili.

Opis: ______
Pojasnitev: ______""",
          ["(1) opis, ena od: večja samozadostnost / manjši uvoz električne energije; obnovljiv vir energije; manjša "
           "poraba fosilnih goriv; možnost zaposlovanja; izboljšana infrastruktura; razvoj drugih dejavnosti",
           "(1) pojasnitev, ena od:",
           "• Zaradi premajhnega strmca Mure bi bilo treba zgraditi akumulacijska jezera.",
           "• Ob zgraditvi akumulacijskih jezer bi bila poplavljena kmetijska zemljišča / bogati rastlinski in živalski "
           "ekosistemi / ogroženi poplavni gozdovi / mokrišča / uničene rekreacijske površine / več megle.",
           "• Zaradi nižinskega reliefa bi bilo ob akumulacijskih jezerih treba zgraditi nasipe.",
           "• Z nastankom akumulacijskih jezer bi bila bolj onesnažena podtalnica / spremenila bi se gladina podtalnice "
           "/ bi bila ogrožena kakovost pitne vode."],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk.",
          slika="Slika 9 (barvna priloga): zemljevid Mure z obstoječimi hidroelektrarnami v Avstriji in načrtovanimi na "
                "slovenskem delu; ob reki so območja Nature 2000 in čezmejni biosferni rezervat Mura-Drava-Donava."),
    ]),
    R("Slovenija – pokrajine 1", [
        Q(POK, 2, """Imenujte turistični središči oziroma zdravilišči, ki sta na sliki 10 v barvni prilogi označeni s črkama A in B.

A: ______
B: ______""",
          ["(1) Radenci", "(1) ena od: Moravske Toplice / Terme 3000 / Moravci"],
          slika="Slika 10 (barvna priloga): zemljevid Pomurja; A je kraj jugozahodno od Murske Sobote ob Muri, B kraj "
                "severovzhodno od Murske Sobote na robu Goričkega."),
        Q(POK, 2, "Obkrožite črki pred trditvama, ki opisujeta značilnosti Obpanonske pokrajine, v kateri leži Murska "
                  "Sobota.",
          ["(1) C", "(1) D"],
          izbire=["Panonsko morje je prekrivalo Obpanonske pokrajine in naložilo sedimente kvartarne starosti.",
                  "Ob cestnih povezavah so razporejena razložena naselja.",
                  "Distrične rjave prsti so vzrok za nadpovprečen delež njivskih površin.",
                  "Politika policentričnega razvoja, avtocestna in železniška povezava so pripomogle k hitrejši "
                  "gospodarski razvitosti pokrajine."]),
        Q(POK, 2, """Opišite vpliv reliefa in podnebja na razvoj vinogradništva v Obpanonskih pokrajinah.

Opis (relief): ______
Opis (podnebje): ______""",
          ["(1) relief, ena od: gričevnat relief; razgiban relief; višji svet od dna ravnin; termalni pas",
           "(1) podnebje, ena od: termalni pas; manjša možnost pozeb; manj padavin jeseni; toplejši september; več "
           "sončnih dni jeseni"],
          dodatno="Rešitev »termalni pas« se ne sme podvajati."),
        Q(POK, 2, "S pomočjo slike 11 v barvni prilogi pojasnite spreminjanje števila prebivalcev v Halozah od leta "
                  "1910 do 2010.",
          ["(2) ena od:",
           "• Majhne / samooskrbne kmetije niso omogočale preživetja, zato se je prebivalstvo Haloz odseljevalo.",
           "• Zaradi pomanjkanja delovnih mest / slabe prometne infrastrukture se je prebivalstvo odseljevalo na "
           "Dravsko-Ptujsko polje / v druge dele Slovenije.",
           "• Zaradi pomanjkanja delovnih mest v Halozah / bližnji Hrvaški je prebivalstvo našlo zaposlitev na "
           "Dravsko-Ptujskem polju / v drugih delih Slovenije.",
           "• V večjih naseljih Haloz se zaradi boljše prometne infrastrukture in drugih dejavnosti povečuje število "
           "prebivalcev."],
          dodatno=POJ2,
          slika="Slika 11 (barvna priloga): zemljevid Haloz z indeksom spreminjanja števila prebivalcev 1910–2010: v "
                "večini haloških naselij so oranžni in rdeči krogi (indeks pod 90, mnogo pod 50), rast (zeleni krogi) "
                "je le na severu ob Dravsko-Ptujskem polju in okoli Ptuja."),
        Q(POK, 2, """Preberite sestavek in pojasnite vzrok za poplavljanje območja v spodnjem toku Krke, ki je del Vzhodne krške kotline, ter opišite enega izmed možnih ukrepov, ki bi zmanjšal škodo ob poplavah.

Eno poplavno najbolj ogroženih območij pri nas je Kostanjevica na Krki, ki bo sodelovala v projektu Donavska poplavna ravnica. S projektom, ki naj bi prinesel okoli 280.000 evrov, naj bi do prihodnjega poletja prišli do ukrepov za odpravo težav z naraslimi vodami. Ob vsakem večjem dežju pride voda na otok in ga poplavi. Zadnja velika poplava leta 2014, ko je bil pod vodo celoten otok, je naredila za 2,5 milijona evrov škode.

Pojasnitev: ______
Protipoplavni ukrep: ______""",
          ["(1) pojasnitev, ena od:",
           "• V spodnjem toku je reka nižinska, zato voda odteka počasneje.",
           "• Reka teče po široki ravnini, kjer se razliva po površju.",
           "• Sava z odloženim materialom zajezuje odtekanje Krke / Sava zajezi Krko / voda iz Save teče v Krko.",
           "• V močnem deževju se zapolni kraško podzemlje.",
           "• Večdnevno deževje vpliva na dvig vode v strugi.",
           "(1) protipoplavni ukrep, ena od: gradnja nasipov; načrtno poplavljanje sosednjih neposeljenih območij; "
           "zadrževalniki vode; prepoved gradnje hiš na poplavnih območjih; pregrade v rekah"],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk."),
    ]),
    R("Slovenija – pokrajine 2", [
        Q(POK, 2, """Imenujte planoto, ki je na sliki 7 označena s številko 1, in dinarskokraško pokrajino, katere osrednji kraj je Žužemberk in ki je na isti sliki označena s številko 5.

1 (planota): ______
5 (dinarskokraška pokrajina): ______""",
          ["(1) Trnovski gozd", "(1) Suha krajina"],
          slika="Slika 7: zemljevid Dinarskokraških pokrajin s številkami: 1 na skrajnem severozahodu (nad Vipavsko "
                "dolino), 2 pri Postojni, 3 na jugu ob meji s Hrvaško, 4 na Notranjskem, 5 v osrednji Dolenjski "
                "(Žužemberk), 6 na jugovzhodu ob meji s Hrvaško; A je kraj v podolju južno od Ljubljane."),
        Q(POK, 2, """K posamezni trditvi, ki opisuje značilnost nekaterih dinarskokraških pokrajin, pripišite ustrezno številko s slike 7 v nalogi 21.

______ Čez pokrajino poteka najlažje določljiva razvodnica med Črnim in Jadranskim morjem.
______ Pokrajina ima alpsko slemenitev.""",
          ["(1) 2", "(1) 6"]),
        Q(POK, 2, """Imenujte gospodarsko središče podolja, ki je na sliki 7 v nalogi 21 označeno s črko A, in napišite industrijsko panogo, ki se je razvila na podlagi naravnega bogastva bližnje okolice.

A (gospodarsko središče): ______
Industrijska panoga: ______""",
          ["(1) Ribnica", "(1) ena od: lesna industrija / pohištvena industrija / lesnopredelovalna industrija"]),
        Q(POK, 2, """Obkrožite območje, na katerem je naravna znamenitost, prikazana na sliki 12 v barvni prilogi, in imenujte še en kraški pojav, ki je značilen za to zavarovano območje.

OBMOČJA: Rakov Škocjan · Cerkniško polje · Planinsko polje · Postojnska kotlina
Kraški pojav: ______""",
          ["(1) Rakov Škocjan",
           "(1) ena od: ponikalnica; kraška dolina / udorna dolina; kraška jama / Zelške jame / Tkalca jama; kraški "
           "izvir / ponor; Mali naravni most"],
          slika="Slika 12 (barvna priloga): fotografija visokega kamnitega naravnega mostu (oboka) nad potokom, obdanega "
                "z gozdom."),
        Q(POK, 2, "Slika 13 v barvni prilogi prikazuje prometno obremenjenost slovenskih cest. Z opisom vzroka in "
                  "posledice pojasnite prometno obremenjenost Dolenjskega podolja.",
          ["(2) ena od:",
           "• Zaradi tranzitnega prometa je podolje močno (prometno) obremenjeno.",
           "• Zaradi bližine Ljubljane je veliko dnevnih migracij.",
           "• Ker poteka po podolju glavna cestna povezava med Ljubljano in Novim mestom / avtocestni krak Ilirike / del "
           "A2 / del evropskega X. koridorja, je prometno zelo obremenjeno.",
           "• Je manj prometno obremenjena avtocesta, ker večji del tranzita poteka v smeri JZ–SV / po Sloveniki / po "
           "A1 / po V. koridorju.",
           "• Je manj obremenjena, ker z Dolenjske prihaja manj dnevnih migrantov v Ljubljano (kot iz drugih koncev)."],
          dodatno=POJ2,
          slika="Slika 13 (barvna priloga): zemljevid povprečnega letnega dnevnega prometa: nad 20 000 vozil na dan (rdeče) "
                "po avtocestah od Kopra prek Ljubljane do Maribora in od Ljubljane proti Novemu mestu; drugod manj."),
    ]),
]

RAZ2 = {
    1: "Po morju se prevaža predvsem tovor, potniki pa se vozijo predvsem na križarjenjih. Železnica je učinkovit javni "
       "promet – zgled sta Švica in Japonska.",
    2: "Ladje onesnažujejo zrak (težko gorivo), povzročajo hrup, v balastni vodi prenašajo tujerodne vrste, pristanišča "
       "pa zavzemajo prostor ob obali.",
    3: "Množice turistov dvignejo cene stanovanj in storitev, povzročajo gnečo in hrup, ponudba se prilagaja turistom – "
       "zato se domačini odseljujejo.",
    4: "Padec okoli leta 2001 je sledil terorističnim napadom (strah pred potovanji), padec okoli 2009 pa svetovni "
       "gospodarski krizi, ko so imeli ljudje manj denarja.",
    5: "Trajnostni ukrepi zmanjšajo število avtomobilov: boljši javni promet, kolesarske steze, parkirišča P+R na "
       "obrobju in omejitev vstopa v središče.",
    6: "Slovensko morje ima slanost okoli 37 ‰, razlika med plimo in oseko pa le izjemoma preseže 100 cm.",
    7: "Tržaški zaliv je plitev in zaprt, voda se počasi menjava, vanj pa pritekajo onesnažene reke ter odplake iz "
       "gosto poseljene obale, pristanišč in turizma.",
    8: "Mejna reka B je Sotla. Sava (A) ima veliko večji pretok in porečje kot Krka (C), zato ima večji hidroenergetski "
       "potencial (veriga elektrarn na spodnji Savi).",
    9: "Višek maja in oktobra kaže snežno-dežni režim alpske reke – kvadrat na severozahodu. Pozimi je pretok majhen, "
       "ker sneg ostane v gorah (snežna retinenca) in se stali šele spomladi.",
    10: "Primer: Na Pomurski ravnini v rabi tal prevladujejo njive, kjer porabijo veliko gnojil in škropiv, zato sta "
        "podtalnica in Mura onesnaženi.",
    11: "Hidroenergija je na sliki označena s črko A (12 %). Na Soči je HE Plave.",
    12: "Slika kaže Velenjsko kotlino (Šaleško dolino). Lignit je nastal v terciarnih nanosih (B). Premogovnik še "
        "obratuje; Južna železnica ni šla skozi Velenje.",
    13: "Po vojni je potekala načrtna industrializacija regionalnih središč (B). Po krizi 2013 so veliko podjetij "
        "prodali tujcem, zato je velik del industrije v tuji lasti (A).",
    14: "Direktor poudarja, da imajo dovolj inženirjev in delavcev – odločala je delovna sila. Nova delovna mesta "
        "zadržijo mlade, privabijo priseljence in lahko dvignejo rodnost.",
    15: "Elektrarne bi dale domačo obnovljivo elektriko in delovna mesta. Mura ima majhen strmec, zato bi potrebovali "
        "akumulacijska jezera in nasipe, ki bi uničili poplavne gozdove, mokrišča in spremenili podtalnico.",
    16: "A je zdravilišče Radenci, B Moravske Toplice (Terme 3000).",
    17: "Na Pomurski ravnini so distrične rjave prsti, ki omogočajo veliko njiv (C), razvoj pa so pospešile avtocesta, "
        "železnica in policentrični razvoj (D). Panonsko morje je bilo v terciarju, naselja ob cestah pa so obcestne vasi.",
    18: "Vinogradi so na sončnih pobočjih gričevij, v termalnem pasu nad dnom dolin, kjer je manj pozeb. Jeseni je "
        "veliko sončnih dni in malo padavin, kar pomaga pri zorenju grozdja.",
    19: "Haloze so se praznile: majhne kmetije niso preživele družin, delovnih mest je bilo malo, zato so se ljudje "
        "odseljevali na Dravsko-Ptujsko polje in v mesta.",
    20: "V spodnjem toku Krka teče počasi po ravnini, ob visoki Savi pa voda ne more odteči in Krka se razlije. Škodo "
        "zmanjšajo nasipi, zadrževalniki in prepoved gradnje na poplavnih območjih.",
    21: "Planota 1 nad Vipavsko dolino je Trnovski gozd, pokrajina 5 z Žužemberkom je Suha krajina.",
    22: "Razvodnica med Črnim in Jadranskim morjem čez Postojnska vrata poteka v Pivški kotlini (2). Alpsko slemenitev "
        "imajo Gorjanci (6).",
    23: "Središče Ribniško-Kočevskega podolja je Ribnica, ki ima zaradi gozdov lesno industrijo in tradicijo suhe robe.",
    24: "Naravni most na sliki je v Rakovem Škocjanu, kjer so še ponikalnica Rak, udorne doline in Zelške jame.",
    25: "Skozi Dolenjsko podolje vodi avtocesta Ljubljana–Novi mesto–Zagreb, po kateri poteka tranzit in dnevna "
        "migracija proti Ljubljani, zato je promet gost.",
}
