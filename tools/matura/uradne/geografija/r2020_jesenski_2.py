# Geografija, jesenski rok 2020, 2. izpitni dan (M202-501-2-1, M202-501-2-2, navodila M202-501-2-3)
LETO = 2020
ROK = "jesenski"
IZVEDBA = 2
DATUM = "29. avgust 2020"
RIC = {
    "pola1": "https://www.ric.si/mma/m202-501-2-1-pdf/2021042913072535/?m=1619694445",
    "pola2": "https://www.ric.si/mma/m202-501-2-2-pdf/2021042913072568/?m=1619694445",
    "ocenjevanje": "https://www.ric.si/mma/m202-501-2-3-pdf/2021042913072533/?m=1619694445",
}

POJ2 = "Za popolno pojasnitev 2 točki, za samo opis 1 točka."
POJ1 = "Za popolno pojasnitev 1 točka, za samo opis 0 točk."
DVE2 = "Za dve smiselni pojasnitvi 2 točki, za eno pojasnitev ali dva opisa 1 točka."

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 1: Obča geografija – Regionalna geografija sveta in Evrope
# ---------------------------------------------------------------------------------------------------------------
POLA1 = [
    R("Obča", [
        Q(OBCA, 2, """Na sliki 8 v barvni prilogi so prikazane faze v nastajanju prsti. Imenujte začetni proces spreminjanja kamnin v prst in opišite vlogo organizmov pri nastajanju prsti.

Proces: ______
Opis: ______""",
          ["(1) ena od: razpadanje / preperevanje / kemično preperevanje / mehansko (mehanično) preperevanje",
           "(1) ena od: ustvarjajo humus / organsko snov; ustvarjajo hranila za rastline"],
          slika="Slika 8 (barvna priloga): tri faze nastajanja prsti: gola kamnina pod soncem in dežjem, nato razpadla "
                "kamnina z drobnimi delci, nato prst z rastlinami in koreninami."),
        Q(OBCA, 2, """V preglednico napišite skupino naravnega rastlinstva, ki prevladuje na opisani prsti.

Opis prsti | Skupina naravnega rastlinstva
Sive sprane prsti so značilne za zmerno hladno podnebje. Zaradi izpiranja in kislosti so manj primerne za kmetijstvo. | ______
Prsti nastajajo na območju, na katerem prevladujejo visoke temperature in pomanjkanje vode poleti. Rdečkasto barvo jim dajejo železovi oksidi. | ______""",
          ["(1) ena od: iglasti gozd / tajga / borealni gozd",
           "(1) ena od: sredozemsko / mediteransko rastlinstvo / makija"]),
        Q(OBCA, 2, """Obkrožite DA, če je trditev pravilna, oziroma NE, če je napačna.

DA NE Pri nižjih temperaturah in večjih naklonih je izrazito mehanično preperevanje in nastajajo tanjše prsti.
DA NE Struktura ali sestava prsti je lastnost, ki nam pove, kako so mineralni delci v prsti povezani med seboj.""",
          ["(1) DA", "(1) DA"]),
        Q(OBCA, 2, """Obkrožite podnebni tip, ki prevladuje na območju, na katerem nastajajo prsti s profilom, ki ga prikazuje slika 1. Poleg že napisane značilnosti B (iluvialnega) horizonta v profilu prsti na sliki 1 opišite še eno značilnost tega horizonta.

PODNEBNI TIP: oceansko · ekvatorialno · celinsko · sredozemsko
Opis: ______""",
          ["(1) ekvatorialno",
           "(1) ena od: kopičenje / nalaganje spranih snovi (iz horizonta E in A); kopičenje humusnih delcev; kopičenje "
           "drobnih / glinenih delcev; kopičenje železovih / aluminijevih oksidov"],
          slika="Slika 1: profil prsti pod tropskim gozdom: tanka O in A horizonta, E – eluvialni horizont (brez "
                "organskih delcev, ki so bili izprani zaradi velikih količin padavin), B – iluvialni horizont (zelo debel "
                "in rdečkast), C – preperela matična podlaga na globini okoli 100 cm."),
        Q(OBCA, 2, "Pojasnite ukrep, s katerim lahko človek prepreči degradacijo prsti na območju, ki ga prikazuje slika 9 "
                   "v barvni prilogi.",
          ["(2) ena od:",
           "• Z urejanjem kulturnih teras preprečuje erozijo prsti / površinsko odtekanje vode / omogoča zadrževanje "
           "vode v prsti / ohranja vlažnost prsti.",
           "• Z oranjem v smeri plastnic / z urejanjem hudourniških strug / z nasadi grmovja ali dreves preprečuje "
           "erozijo prsti / površinsko odtekanje vode / ohranja vlažnost prsti."],
          dodatno=POJ2,
          slika="Slika 9 (barvna priloga): fotografija njive na pobočju, ki jo je razbrazdal globok erozijski jarek."),
    ]),
    R("Svet 1", [
        Q(SVET, 2, """Na sliki 2 so s črkami A, B, C, D in E označena območja nekaterih puščav. Izmed označenih puščav imenujte dve, na nastanek katerih je odločilno vplival hladen morski tok.

Puščava 1: ______
Puščava 2: ______""",
          ["(1) Atakama", "(1) Namib"],
          dodatno="Vrstni red rešitev ni pomemben.",
          slika="Slika 2: nemi zemljevid sveta s puščavami: A ob zahodni obali Južne Amerike, B v Avstraliji, C v Arabiji, "
                "D ob jugozahodni obali Afrike, E v osrednji Aziji."),
        Q(SVET, 2, """Gorovja v levem stolpcu smiselno povežite z geološkimi obdobji v desnem stolpcu tako, da pred vsako gorovje vpišete ustrezno številko geološkega obdobja njegovega nastanka.

1 predkambrij · 2 paleozoik · 3 kenozoik

______ Brazilsko višavje
______ Apalači
______ Himalaja
______ Andi""",
          ["(2) Brazilsko višavje 1; Apalači 2; Himalaja 3; Andi 3"],
          dodatno="Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka."),
        Q(SVET, 2, "Obkrožite črki pred pravilnima trditvama.",
          ["(1) A", "(1) D"],
          izbire=["Pampe so najrodovitnejše nižavje v Južni Ameriki, kjer je pod travnatimi površinami nastala zelo rodovitna "
                  "prst.",
                  "Zaradi nanosov puhlice je v spodnjem toku Modre reke velika nevarnost poplav.",
                  "Vse reke v Avstralskem nižavju se izlivajo v jezera.",
                  "Reke v Amazonskem nižavju so izoblikovale številne meandre."]),
        Q(SVET, 2, "Pojasnite vpliv reliefa na plovnost afriških rek.",
          ["(2) ena od:",
           "• Zaradi razgibanega / razlomljenega reliefa so reke plovne samo v delu rečnega toka.",
           "• Na območju slapov / brzic reke niso plovne.",
           "• Številni pragovi, brzice in slapovi onemogočajo plovnost.",
           "• Zaradi goratega reliefa so reke manj primerne za plovbo."],
          dodatno=POJ2),
        Q(SVET, 2, """Na sliki 3 je s črko A označena litosferska plošča Kokos. Obkrožite kvadrat, ki prikazuje pravilno smer njenega premikanja, in pojasnite eno od posledic teh tektonskih premikov.

Smer premikanja litosferske plošče Kokos: ↗ · ↙ · ↖ · ↓ · ← · ↘
Pojasnitev: ______""",
          ["(1) ↗ (proti severovzhodu, pod Karibsko ploščo)",
           "(1) ena od: Zaradi podrivanja / subdukcije litosferskih plošč nastajajo gorovja / globokomorski jarki. / "
           "Zaradi subdukcije nastajajo potresi in vulkanski izbruhi. / Zaradi potresov nastaja materialna škoda / "
           "človeške žrtve. / Zaradi potresov / vulkanov je pomanjkanje čiste pitne vode / nastajajo bolezni. / Zaradi "
           "potresov se sprožajo plazovi / podori."],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk.",
          slika="Slika 3: zemljevid litosferskih plošč ob Srednji in Južni Ameriki: plošča Kokos (A) zahodno od Srednje "
                "Amerike, ob njej Karibska, Pacifiška, Nazca in Južnoameriška plošča."),
    ]),
    R("Svet 2", [
        Q(SVET, 2, """Na sliki 4 so s črkami A, B in C prikazana razvojna obdobja, skozi katera prehajajo države glede na delež zaposlenih v primarnem, sekundarnem in terciarnem sektorju dejavnosti. Spreminjanje deležev zaposlenih po posameznem sektorju je prikazano s krivuljami, ki so označene s številkami 1, 2 in 3. Sekundarnemu sektorju dejavnosti pripišite ustrezno številko krivulje in med navedenimi državami obkrožite tisto, ki se nahaja v obdobju, ki je na sliki 4 označeno s črko A.

Številka krivulje, ki prikazuje spreminjanje deleža zaposlenih v sekundarnem sektorju: ______
V obdobju, ki je prikazano s črko A, se nahaja: Brazilija · Avstralija · Nigerija · Kitajska""",
          ["(1) 3", "(1) Nigerija"],
          slika="Slika 4: graf deležev zaposlenih po obdobjih A, B, C: krivulja 2 začne pri okoli 70 % in hitro upada; "
                "krivulja 1 začne pri okoli 15 % in hitro raste do okoli 75 %; krivulja 3 najprej raste do okoli 40 % v "
                "obdobju B in nato pade."),
        Q(SVET, 2, """Opišite en pozitivni vpliv, poleg dobička, in en negativni vpliv kolonializma na gospodarski razvoj afriških držav, v katerih je rudarstvo pomembna gospodarska dejavnost.

Pozitivni vpliv: ______
Negativni vpliv: ______""",
          ["(1) pozitivni vpliv, ena od: razvoj infrastrukture; nova delovna mesta; razvoj drugih gospodarskih panog; "
           "tehnološki razvoj; boljša izobrazba …",
           "(1) negativni vpliv, ena od: čezmerno izkoriščanje naravnih bogastev; prevelika navezanost na izvoz enega "
           "naravnega vira / monostrukturno gospodarstvo; odvisnost od nihanja cen na svetovnem trgu; bogatenje tujih "
           "lastnikov / domače elite; odtekanje kapitala; zapostavljanje drugih dejavnosti …"]),
        Q(SVET, 2, """Na sliki 10 v barvni prilogi so prikazana stara in nova industrijska območja v Združenih državah Amerike. Razložite dve značilnosti, po katerih se industrija na območjih, ki so v legendi označena s črko B, razlikuje od industrije na območjih, označenih s črko A.

1 ______
2 ______""",
          ["(2) dve od: Prevladuje industrija visoke tehnologije. / Zaposluje visoko izobraženo delovno silo. / Višja "
           "produktivnost / višja dodana vrednost. / Industrija je manj obremenjujoča za okolje. / Proizvodnja je bolj "
           "mehanizirana / tehnološko razvitejša / robotizirana. / Zaposluje manj delovne sile …"],
          dodatno="Upoštevamo tudi rešitve, ki smiselno razlagajo razlike v industriji na območjih A.",
          slika="Slika 10 (barvna priloga): zemljevid industrijskih območij ZDA: A (modro) – stara območja ob Velikih "
                "jezerih in na severovzhodu; B (roza) – nova območja na jugu in zahodu (Kalifornija, Teksas, Florida, "
                "Seattle)."),
        Q(SVET, 2, """Slika 5 prikazuje sestavo avstralskega izvoza po dejavnostih. Izpišite dejavnost, katere delež je v izvozu Avstralije v primerjavi z izvozom večine poindustrijskih držav bistveno višji, in opišite vzrok za razliko.

Dejavnost: ______
Opis: ______""",
          ["(1) rudarstvo",
           "(1) ena od: razvoj je temeljil na izvozu naravnih bogastev; mehanizirano rudarstvo; nizki stroški izkoriščanja; "
           "konkurenčnost avstralskih naravnih bogastev; tradicionalna navezanost na izvoz naravnih bogastev; omejena "
           "domača poraba naravnih bogastev …"],
          slika="Slika 5: tortni diagram avstralskega izvoza 2010 po dejavnostih: rudarstvo in industrija sta največja "
                "dela, sledijo storitve, majhna dela sta kmetijstvo in drugo."),
        Q(SVET, 2, """Na sliki 6 so s številkami od 1 do 5 označene brazilske regije, ki se razlikujejo v gospodarski razvitosti. Pojasnite vzrok za dobro gospodarsko razvitost regije, ki je na sliki 6 označena s številko 4, in vzrok za slabo gospodarsko razvitost regije, označene s številko 2.

Regija 4: ______
Regija 2: ______""",
          ["(1) regija 4, ena od: V regiji so največja mesta v Braziliji, zato se je tja priselilo veliko prebivalstva. / "
           "Veliko prebivalstva se je priselilo v času zlate mrzlice. / Zaradi velikih zalog naravnih bogastev je razvito "
           "rudarstvo / industrija. / Zaloge železove rude so omogočile razvoj železarstva / industrije. / V regiji je "
           "veliko plantaž kave / soje / južnega sadja za izvoz.",
           "(1) regija 2, ena od: Je območje prvotne poselitve, zato še danes prevladuje plantažno kmetijstvo. / Zaradi "
           "zgodnjega plantažnega kmetijstva prevladuje temnopolto / manj izobraženo prebivalstvo. / Veliko ozemlja je v "
           "rokah veleposestnikov, ki izkoriščajo delovno silo. / Zaradi prenaseljenosti / kmečkih delavcev brez zemlje "
           "/ pogostih suš je veliko lakote."],
          dodatno="Za dve smiselni pojasnitvi 2 točki, za eno pojasnitev ali dva opisa 1 točka.",
          slika="Slika 6: zemljevid brazilskih regij: 3 Sever (Amazonija), 2 Severovzhod, 1 Osrednji zahod, 4 Jugovzhod, "
                "5 Jug."),
    ]),
    R("Evropa 1", [
        Q(EVR, 1, "Začnite trditev tako, da na črto napišete ustrezno jezero: Ohridsko jezero, Bodensko jezero, Comsko "
                  "jezero.\n\n______ povezuje tri alpske države.",
          ["(1) Bodensko jezero"]),
        Q(EVR, 2, """Obkrožite državo, ki nima dostopa do morja, pa vendar razvija kopališki in navtični turizem. Imenujte vodno površino v tej državi, ob kateri se ti dve dejavnosti razvijata.

Bosna in Hercegovina · Črna gora · Estonija · Madžarska
Vodna površina: ______""",
          ["(1) Madžarska", "(1) Blatno jezero"]),
        Q(EVR, 2, """Imenujte nordijsko državo, katere delež proizvodnje energije po virih prikazuje slika 11 v barvni prilogi. Opišite vzrok za visok delež obnovljivega vira energije, ki ni povezan s hidroenergetskim potencialom.

Država: ______
Vzrok: ______""",
          ["(1) Islandija",
           "(1) ena od: veliko vulkanov / vulkanizem; stik litosferskih plošč / Severnoameriške in Evrazijske plošče; "
           "razmikanje plošč; lega na Srednjeatlantskem hrbtu; lega na tektonskih prelomnicah; veliko gejzirjev / izvirov "
           "termalne / geotermalne vode …"],
          slika="Slika 11 (barvna priloga): tortni diagram proizvodnje energije: geotermalna energija 66,6 %, hidroenergija "
                "19,2 %, nafta 12,5 %, premog 1,7 %."),
        Q(EVR, 3, """Z opisom vzroka in posledice pojasnite negativni učinek človeka na kislost skandinavskih jezer. Navedite možno rešitev za omilitev tega problema.

Pojasnitev: ______
Rešitev: ______""",
          ["(2) ena od: Kisle padavine povzročajo večjo kislost jezer. / Onesnažen zrak povzroča kisle padavine, ki znižujejo "
           "pH jezer. / Človekovi izpusti v zrak povzročajo kisle padavine, ki povečujejo kislost jezer …",
           "(1) ena od: manjše onesnaževanje ozračja; prehod na čistejšo industrijo; vgradnja čistilnih naprav v "
           "energetske in industrijske objekte; prehod na čistejše oblike prometa / trajnostno mobilnost; apnenje jezer …"],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 2 točki, za opis 1 točka."),
        Q(EVR, 2, "Na sliki 7, ki prikazuje slanost Baltskega morja, v kroga vpišite V, kjer je slanost višja, in N, kjer "
                  "je slanost nižja. Opišite vzrok za nižjo povprečno slanost Baltskega morja v primerjavi z Jadranskim "
                  "morjem.",
          ["(1) N v krogu na severu (Botniški zaliv), V v krogu na jugu (zahodni Baltik ob Danski)",
           "(1) ena od: manjše izhlapevanje; nižje temperature; hladnejše podnebje …"],
          dodatno="Upoštevamo rešitve, ki smiselno upoštevajo Jadransko morje.",
          slika="Slika 7: karta slanosti Baltskega morja z dvema praznima krogoma: eden na severu Botniškega zaliva "
                "(najsvetlejše, najmanj slano), drugi na jugozahodu Baltika (temneje, bolj slano)."),
    ]),
    R("Evropa 2", [
        Q(EVR, 2, """S pomočjo slike 12 v barvni prilogi imenujte zahodnoevropsko državo in glavno mesto srednjeevropske države, ki znotraj posamezne regije beležita najvišje število nočitev.

Zahodnoevropska država: ______
Glavno mesto srednjeevropske države: ______""",
          ["(1) Francija", "(1) Berlin"],
          slika="Slika 12 (barvna priloga): zemljevid turističnih nočitev 2015 (milijoni): Španija 422, Francija 410, "
                "Italija 393, Nemčija 378, Velika Britanija 306, Avstrija 113, druge države manj."),
        Q(EVR, 2, """Fjordi so z vidika prometa hkrati ovira in prednost. Napišite vrsto prometa, ki ga fjordi ovirajo, in opišite eno prednost fjorda za razvoj vodnega prometa.

Vrsta prometa: ______
Opis: ______""",
          ["(1) ena od: kopenski / cestni / železniški (promet)",
           "(1) ena od: večja globina; odsotnost čeri; plovnost globoko v notranjost; so široki"]),
        Q(EVR, 2, """Preberite besedilo in predlagajte dva različna ukrepa, ki bi ju lahko sprejeli na Dunaju za zmanjšanje onesnaženosti zraka zaradi prometa.

»Glavni onesnaževalci zraka na Dunaju so cestni promet, gradbena dela in individualna kurišča. Po podatkih raziskave Tehniške univerze Dunaj do 60 odstotkov trdnih delcev ne nastane v avstrijski prestolnici, ampak jih veter prinese iz drugih delov države. Glede trdnih delcev v zraku smo vsi hkrati povzročitelji in oškodovanci. Zato je naša naloga, da prispevamo k njihovemu zmanjševanju. Kazalniki so spodbudni, tudi zaradi številnih ukrepov mesta. Dunaj trenutno izvaja že tretji sveženj ukrepov, ki zajema vse skupine povzročiteljev izpustov«, je povedala dunajska mestna ministrica za okolje Ulli Sima.
(Vir: morel.si)

1 ______
2 ______""",
          ["(2) dve od: spodbujanje uporabe javnega prometa; nizke cene javnega prevoza; urejanje novih prog / postaj / poti "
           "javnega prevoza; kolesarske poti / pešcone; subvencioniranje nakupa električnih vozil; strožji tehnični "
           "pregledi vozil; prepoved / omejitev prometa v mestnih središčih; prepoved / omejitev vožnje dizelskih vozil / "
           "vozil z višjimi izpusti; spodbujanje najema / souporabe vozil …"]),
        Q(EVR, 2, "Pojasnite vpliv turizma na razvoj kmetijstva območja, ki je na sliki 13 v barvni prilogi označeno s "
                  "krogom.",
          ["(2) ena od:",
           "• Zaradi večjega turističnega obiska se zmanjša zanimanje za kmetovanje.",
           "• Zaradi večjih zaslužkov v turizmu veliko ljudi opušča kmetovanje / se zaposluje v storitvenih dejavnostih.",
           "• Zaradi gradnje hotelov / turistične infrastrukture (žičnic, smučarskih prog …) / prometne infrastrukture se "
           "zmanjšuje delež obdelovalnih površin / travnikov / pašnikov …"],
          dodatno=POJ2,
          slika="Slika 13 (barvna priloga): zemljevid sprememb števila kmetij in prebivalcev v Alpah 1980–2010; krog je "
                "med Rosenheimom in Salzburgom na območju, kjer se je število kmetij zmanjšalo, prebivalcev pa ne."),
        Q(EVR, 2, "Slika 14 v barvni prilogi prikazuje BDP na prebivalca po regijah Grčije. Pojasnite vzrok za višino "
                  "BDP-ja na prebivalca v regiji, označeni s črko A.",
          ["(2) ena od:",
           "• BDP na prebivalca je visok zaradi razvitega (obmorskega) turizma / storitvenih dejavnosti / visoke "
           "turistične potrošnje.",
           "• Zaradi številnih pristanišč / letališč / razvitega pomorskega / letalskega prometa je BDP višji.",
           "• BDP na prebivalca je najvišji v državi, ker je v glavnem mestu / Atenah veliko (tujih) vlagateljev.",
           "• BDP je visok, ker Atene kot upravno / politično središče države ponujajo veliko delovnih mest …"],
          dodatno=POJ2,
          slika="Slika 14 (barvna priloga): zemljevid BDP na prebivalca po regijah Grčije; A je Atika (Atene) z najvišjim "
                "razredom (28 200–28 300 €)."),
    ]),
]

RAZ1 = {
    1: "Prst nastane, ko kamnina prepereva (mehansko in kemično). Organizmi prispevajo odmrle snovi, ki se spremenijo v "
       "humus in hranila.",
    2: "Sive sprane prsti (podzoli) so pod iglastim gozdom (tajgo). Rdeča jerovica v vročih, poleti suhih krajih je pod "
       "sredozemskim rastlinstvom (makija).",
    3: "V mrazu in na strmih pobočjih prevladuje mehansko preperevanje, prsti so tanke (DA). Struktura pove, kako so "
       "delci med seboj povezani (DA).",
    4: "Debel izpran E-horizont in rdečkast B-horizont kažeta vlažne trope – ekvatorialno podnebje. V B-horizontu se "
       "kopičijo snovi, izprane od zgoraj (železovi in aluminijevi oksidi, glina).",
    5: "Na sliki je erozijski jarek na njivi. Prst ohranijo terase, oranje vzporedno s plastnicami in sajenje grmovja, "
       "ki upočasnijo odtok vode.",
    6: "Ob zahodnih obalah teče hladen tok, ki ne prinaša padavin: tok Humboldt je ustvaril Atakamo (A), Benguelski "
       "tok pa Namib (D).",
    7: "Brazilsko višavje je predkambrijsko, Apalači paleozojski, Himalaja in Andi pa so mlada kenozojska gorstva.",
    8: "Pampe imajo rodovitne črne prsti pod travami (A), amazonske reke pa veliko meandrirajo (D). Puhlica je ob "
       "Rumeni reki, v Avstraliji pa reke tečejo tudi v morje.",
    9: "Afrika je visoka planota z robnimi pragovi: reke se v slapovih in brzicah spuščajo k morju, zato so plovne le na "
       "posameznih odsekih.",
    10: "Plošča Kokos se pomika proti severovzhodu in se podriva pod Karibsko ploščo. Zato nastajajo vulkani in potresi "
        "v Srednji Ameriki, ki povzročajo žrtve in škodo.",
    11: "Sekundarni sektor (krivulja 3) najprej raste, nato upada. V obdobju A prevladuje kmetijstvo – Nigerija.",
    12: "Kolonializem je prinesel ceste, železnice in delovna mesta, a afriške države ostajajo odvisne od izvoza ene "
        "surovine in nihanja njenih cen, dobiček pa odteka k tujim lastnikom.",
    13: "Nova območja (B) imajo industrijo visoke tehnologije z visoko izobraženimi delavci, večjo dodano vrednostjo in "
        "manjšo obremenitvijo okolja kot stara težka industrija (A).",
    14: "Avstralija izvaža veliko več rud kot večina razvitih držav: ima ogromna in lahko dostopna ležišča, domača poraba "
        "je majhna, rudarstvo pa mehanizirano in poceni.",
    15: "Jugovzhod (4) ima največja mesta (São Paulo, Rio), rudišča in industrijo. Severovzhod (2) je stara plantažna "
        "regija z velikimi posestvi, revnim kmečkim prebivalstvom in sušami.",
    16: "Bodensko jezero si delijo Nemčija, Avstrija in Švica.",
    17: "Madžarska nima morja, kopališki in navtični turizem pa razvija ob Blatnem jezeru.",
    18: "Dve tretjini energije iz geotermalnih virov ima Islandija. Leži na Srednjeatlantskem hrbtu, kjer se plošči "
        "razmikata, zato ima veliko vulkanov in vroče vode.",
    19: "Izpusti žveplovih in dušikovih oksidov iz industrije in prometa nastajajo v Srednji Evropi; veter jih nese na "
        "sever, kjer kisle padavine zakisajo jezera. Pomagajo čistilne naprave in apnenje jezer.",
    20: "Slanost je najnižja na severu Botniškega zaliva (N), višja pa na jugu ob prehodu v Severno morje (V). Baltik je "
        "hladen, voda malo izhlapeva, reke pa prinašajo veliko sladke vode.",
    21: "V Zahodni Evropi ima največ nočitev Francija (410 milijonov), v Srednji Evropi pa Nemčija, katere glavno mesto "
        "je Berlin.",
    22: "Globoki fjordi so ovira za ceste in železnice ob obali, ladjam pa omogočajo plovbo globoko v notranjost brez "
        "čeri.",
    23: "Dunaj lahko zmanjša onesnaženje s cenejšim in boljšim javnim prevozom, kolesarskimi potmi ter omejitvijo "
        "vstopa vozil z visokimi izpusti v središče.",
    24: "Na območju s krogom se je število kmetij zmanjšalo: turizem ponuja boljši zaslužek, zemljišča pa so pozidana s "
        "hoteli in žičnicami, zato ljudje opuščajo kmetovanje.",
    25: "Atika z Atenami (A) je upravno, poslovno in prometno središče Grčije z velikimi pristanišči in letališčem ter "
        "turizmom, zato je BDP na prebivalca najvišji.",
}

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 2: Obča geografija – Geografija Slovenije
# ---------------------------------------------------------------------------------------------------------------
POLA2 = [
    R("Obča", [
        Q(OBCA, 1, "Slika 8 v barvni prilogi prikazuje spreminjanje deleža prebivalcev, zaposlenih v kmetijstvu, v "
                   "nekaterih državah sveta. Obkrožite azijsko državo, ki je označena s črko A.\n\nSaudova Arabija · Peru · "
                   "Tajska · Kenija · Japonska",
          ["(1) Tajska"],
          slika="Slika 8 (barvna priloga): stolpčni graf deleža zaposlenih v kmetijstvu 1982, 1992, 2002, 2011 za "
                "Brazilijo, Kitajsko, Egipt, Francijo, Italijo in državo A (z okoli 62 % na okoli 39 %)."),
        Q(OBCA, 2, "Obkrožite črki pred pravilnima trditvama.",
          ["(1) B", "(1) D"],
          izbire=["Ozelenjevanje je načrtno spreminjanje poljedelskih površin v travnike in pašnike.",
                  "Posledica agrarne prenaseljenosti je iskanje zaposlitve v nekmetijskih dejavnostih.",
                  "Z zeleno revolucijo so zmanjšali lakoto v nekaterih državah severne Afrike.",
                  "Živinoreja povzroča visok delež izpustov toplogrednih plinov."]),
        Q(OBCA, 2, """Imenujte obliko živinoreje, ki jo prikazuje slika 9 v barvni prilogi, in obliko poljedelstva, ki jo prikazuje slika 10 v barvni prilogi.

Oblika živinoreje: ______
Oblika poljedelstva: ______""",
          ["(1) ena od: intenzivna / mlečna / mesna / intenzivna mlečna ali mesna / hlevska / tržna",
           "(1) ena od: intenzivno / monokulturno / namakalno / samooskrbno / tradicionalno / ročno"],
          slika="Slika 9 (barvna priloga): velik hlev z dolgo vrsto krav molznic ob krmilni mizi. Slika 10: ženske ročno "
                "sadijo riž na poplavljenem polju."),
        Q(OBCA, 2, """Poleg že opisanih značilnosti naravnega (ekološkega) kmetijstva opišite še dve.

Opis 1: Manjše onesnaževanje zraka, prsti in voda.
Opis 2: Manjša uporaba fitofarmacevtskih sredstev, pesticidov, kemičnih sredstev.
Opis 3: ______
Opis 4: ______""",
          ["(2) dve od: manjša uporaba umetnih gnojil; prepoved uporabe gensko spremenjenih organizmov; uporaba naravnih "
           "gnojil; uporaba naravnih snovi proti škodljivcem; kolobarjenje; tradicionalna / ročna obdelava; varna / "
           "kakovostna hrana; nižji hektarski donos; višja cena pridelka; gojenje avtohtonih rastlinskih in živalskih "
           "vrst / pasem; večji vložek časa in dela; manj pomorov žuželk / čebel / živali"]),
        Q(OBCA, 1, "Pojasnite vpliv živinoreje na širjenje puščav.",
          ["(1) ena od: Zaradi čezmerne paše se rastlinstvo ne more več obnavljati. / Zaradi čezmerne paše prst nima več "
           "zaščite pred erozijo. / Zaradi prevelikega števila živine je velik pritisk na rastlinstvo. / Pretirana paša "
           "povzroči erozijo prsti."],
          dodatno=POJ1),
        Q(OBCA, 2, "Pojasnite družbenogeografski vzrok za nizko konkurenčnost pridelkov tradicionalnega kmetijstva v "
                   "gospodarsko slabše razvitih državah na svetovnem trgu.",
          ["(2) ena od:",
           "• Zaradi pomanjkanja kapitala za namakanje / terase / mehanizacijo / semena / gnojila je hektarski donos "
           "nizek.",
           "• Ker je večina pridelkov namenjena samooskrbi, je njihova ponudba na trgu majhna.",
           "• Ker je kmetijstvo redko subvencionirano, je cena pridelkov višja.",
           "• Zaradi nižje izobrazbe dosegajo nižje donose / nižjo kakovost.",
           "• Tujci kupujejo ali najemajo najboljšo zemljo za pridelke, ki jih izvozijo v svoje države."],
          dodatno=POJ2),
    ]),
    R("Slovenija 1", [
        Q(SLO, 2, """Slike 1, 2, 3 in 4 ponazarjajo vremenske razmere v Sloveniji pod vplivom različnih vremenotvornih središč. Izpišite številko slike, ki prikazuje vreme, kadar smo pod vplivom azorskega anticiklona, in obkrožite stran neba, s katere se najpogosteje pomikajo zračne mase ob vremenskih razmerah, ki so prikazane na sliki 3.

Številka slike: ______
Zračne mase ob razmerah na sliki 3 se pomikajo predvsem iz: vzhoda · juga · zahoda · severa""",
          ["(1) 1", "(1) zahoda"],
          slika="Slike 1–4: risbe človeka v različnem vremenu: 1 – vročina in sonce, 2 – mraz in sneg, 3 – dež z "
                "dežnikom, 4 – močan veter."),
        Q(SLO, 1, "Klimogram na sliki 5 prikazuje podnebne značilnosti enega izmed slovenskih krajev. Imenujte veliko "
                  "slovensko pokrajinsko enoto (makroregijo), v kateri je ta kraj.",
          ["(1) ena od: Obpanonske pokrajine / Subpanonska / Obpanonska Slovenija"],
          slika="Slika 5: klimogram: januar okoli −1 °C, julij okoli 20–21 °C; padavine z viškom poleti (junij–avgust, okoli "
                "100 mm), pozimi malo."),
        Q(SLO, 3, """Napišite povprečno letno temperaturno amplitudo v kraju, katerega podnebne značilnosti prikazuje klimogram na sliki 5 v nalogi 8, in pojasnite eno značilnost padavin tega kraja v obdobju, ko jih pade največ.

Povprečna letna temperaturna amplituda: ______ °C
Pojasnitev: ______""",
          ["(1) med 21 in 22 °C",
           "(2) ena od: Zaradi visokih temperatur / termike prevladujejo konvekcijske padavine. / Zaradi visokih temperatur / "
           "hitrega dvigovanja zraka so padavine intenzivne / kratkotrajne. / Zaradi konvekcije so pogosti nalivi / "
           "nevihte / neurja / toča / plohe …"],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 2 točki, za samo opis 1 točka."),
        Q(SLO, 2, "Obkrožite črki pred pravilnima trditvama.",
          ["(1) B", "(1) C"],
          izbire=["V osrednji Sloveniji je glavni padavinski višek spomladi ali jeseni, letna količina padavin pa je nižja "
                  "kakor v Lendavi.",
                  "V gorskem podnebju, ki ga najdemo tudi na najvišjih delih nekaterih visokih dinarskih planot, so "
                  "povprečne mesečne temperature nižje kakor v nižinah, kotlinah in na kraških poljih.",
                  "Razlika v povprečni letni temperaturi je večja med Koprom in Pokljuko kakor med Koprom in Mursko "
                  "Soboto.",
                  "V jugozahodni Sloveniji je največ padavin v hladni polovici leta, spomladanske temperature so višje od "
                  "jesenskih."]),
        Q(SLO, 2, "Glede na sliko 11 v barvni prilogi se bo ciklon iznad Atlantskega oceana pomaknil proti vzhodu. "
                  "Pojasnite vpliv tega premika na spremembo temperatur v Sloveniji.",
          ["(2) ena od:",
           "• Temperature v Sloveniji se bodo zvišale, ker prihaja toplejši zrak iznad Atlantika.",
           "• Pozimi je nad oceanom toplejši zrak, zato bodo temperature narasle / zmanjšale se bodo dnevne "
           "temperaturne amplitude.",
           "• Ob visokem zračnem pritisku pozimi so temperature nizke, zato se bo otoplilo, ker s ciklonom prihaja "
           "toplejši zrak …"],
          dodatno="Za smiselno vzročno-posledično pojasnitev 2 točki, za samo opis 1 točka.",
          slika="Slika 11 (barvna priloga): vremenska karta Evrope 31. 1. 2012: močan anticiklon (do 1050 hPa) nad "
                "vzhodno in severno Evropo, nad Atlantikom zahodno od Evrope ciklon s frontami."),
    ]),
    R("Slovenija 2", [
        Q(SLO, 1, "Razložite pojem zdomec.",
          ["(1) ena od: Zdomci so delavci na začasnem delu v tujini. / Zdomci so začasni / ekonomski migranti v tujini."]),
        Q(SLO, 2, """Na sliki 6 je s krivuljami A, B in C prikazano odseljevanje slovenskih državljanov iz Slovenije, priseljevanje slovenskih državljanov nazaj v Slovenijo in migracijski saldo le-teh. Napišite črko krivulje, ki prikazuje migracijski saldo. Opišite vzrok za spremembo selitev po letu 2009, ki jo prikazuje krivulja, označena s črko A.

Migracijski saldo (črka): ______
Opis: ______""",
          ["(1) C",
           "(1) ena od: gospodarska kriza; pomanjkanje delovnih mest; velika brezposelnost; možnost zaposlitve mladih v EU; "
           "ni novih delovnih mest za izobražene …"],
          slika="Slika 6: črtni graf 1992–2013: krivulja A narašča in po letu 2009 strmo zraste na okoli 8000; krivulja B "
                "je med okoli 1000 in 3500; krivulja C je okoli 0, po letu 2009 pa pade na okoli −5500."),
        Q(SLO, 2, "Obkrožite črki pred pravilnima trditvama.",
          ["(1) B", "(1) D"],
          izbire=["V Sloveniji živijo tri avtohtone narodnostne manjšine: Italijani, Madžari in Hrvati.",
                  "Delež mestnega prebivalstva v Sloveniji je pod povprečjem Evrope.",
                  "Kanalska dolina, Rezija in Ziljska dolina so pokrajine zamejskih Slovencev v Italiji.",
                  "Največji delež prebivalcev je zaposlenih v terciarnem sektorju, zato je Slovenija poindustrijska "
                  "država."]),
        Q(SLO, 2, "Pojasnite eno značilnost narodnostne sestave prebivalstva v obalnih mestih.",
          ["(2) ena od:",
           "• Zaradi priseljevanja iz nekdanjih jugoslovanskih republik se je zmanjšal delež Slovencev.",
           "• Zaradi avtohtonega italijanskega prebivalstva je manjši delež Slovencev.",
           "• S spremembo državne meje je tu ostalo veliko Italijanov.",
           "• Zaradi gospodarsko razvitega območja, ki ponuja zaposlitev, se priseljujejo tujci."],
          dodatno=POJ2),
        Q(SLO, 3, """Imenujte pokrajino, ki je na sliki 12 v barvni prilogi označena s črko A. Pojasnite vzrok za nižji delež Slovencev v Monoštru v primerjavi z drugimi kraji imenovane pokrajine.

Ime območja: ______
Pojasnitev: ______""",
          ["(1) Porabje",
           "(2) ena od: Ker je Monošter središče Porabja, je značilno priseljevanje madžarskega prebivalstva. / Zaradi "
           "delovnih mest v središču se priseljuje večinsko / madžarsko prebivalstvo. / Zaradi pogostejših stikov s "
           "Slovenijo je ob meji večji delež Slovencev. / Na podeželje se večinsko prebivalstvo manj priseljuje. / Zaradi "
           "odmaknjenosti podeželja ni priseljevanja madžarskega prebivalstva."],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 2 točki, za samo opis 1 točka.",
          slika="Slika 12 (barvna priloga): zemljevid Slovencev v zamejstvu in narodnih skupnosti v Pomurju z deleži "
                "manjšinskega prebivalstva; A so vasi na Madžarskem tik ob meji, ob njih mesto Monošter."),
    ]),
    R("Slovenija – pokrajine 1", [
        Q(POK, 2, """Pred dve trditvi pripišite ustrezno naselje. Izbirajte med: Ravne na Koroškem, Mežica.

______ Pomembno železarsko središče v Zgornjesavski dolini.
______ Zaradi rudarjenja so nastala ugrezninska jezera.
______ Posledice taljenja svinca so vidne še danes.
______ Še danes obstaja železarska tradicija.""",
          ["(1) Mežica: »Posledice taljenja svinca so vidne še danes.«",
           "(1) Ravne na Koroškem: »Še danes obstaja železarska tradicija.«"]),
        Q(POK, 2, """Na sliki 7 sta s črkama označena klimograma dveh slovenskih krajev, ki ležita v Predalpskem hribovju. Izpišite črko klimograma, ki prikazuje podnebne značilnosti Zahodnega predalpskega hribovja, in opišite vzrok za svojo odločitev.

Črka klimograma: ______
Opis: ______""",
          ["(1) A", "(1) ena od: večja količina padavin / jesenski padavinski višek"],
          slika="Slika 7: klimogram A – veliko padavin (do okoli 200 mm na mesec, višek jeseni); klimogram B – manj "
                "padavin (višek poleti, okoli 130 mm), sicer podobne temperature."),
        Q(POK, 1, """Imenujte v besedilu opisano pokrajino, ki jo uvrščamo med Predalpske pokrajine.

Pokrajina je hribovita in ima gosto rečno mrežo, najvišji vrh Porezen pa doseže nadmorsko višino 1630 m. Med drugo svetovno vojno so bile v ozkih in nedostopnih grapah skrite partizanske bolnišnice. Pokrajina je dobro namočena, saj prejme nad 2000 mm padavin, v višjih delih pa se je razvilo smučarsko središče, ki nosi ime po enem od središč te pokrajine.

Pokrajina: ______""",
          ["(1) ena od: Idrijsko-Cerkljansko hribovje / Cerkljansko hribovje / Zahodno predalpsko hribovje"]),
        Q(POK, 3, """S pomočjo slike 13 v barvni prilogi imenujte:
− reliefno obliko, ki povečuje prometno prehodnost pokrajine na sliki,
− železnico, katere del poteka ob Savinji in Savi,
− krak avtocestnega križa.

Reliefna oblika: ______
Železnica: ______
Krak avtocestnega križa: ______""",
          ["(1) ena od: (rečna) dolina / podolje", "(1) Južna železnica", "(1) Slovenika"],
          slika="Slika 13 (barvna priloga): topografska karta Posavskega hribovja med Velenjem, Celjem, Trbovljami in "
                "Litijo z dolinama Savinje in Save, železnico in avtocesto Ljubljana–Celje."),
        Q(POK, 2, "Pojasnite vpliv kamninske zgradbe Pohorja na lastnosti prsti.",
          ["(2) ena od: Zaradi silikatnih kamnin so tla kisla / manj rodovitna. / Zaradi vododržne podlage je prst bolj "
           "vlažna. / Zaradi nižjih naklonov je prst debelejša."],
          dodatno=POJ2),
    ]),
    R("Slovenija – pokrajine 2", [
        Q(POK, 2, """S pomočjo slike 14 v barvni prilogi imenujte mesti, označeni s črkama A in B.

A: ______
B: ______""",
          ["(1) Izola", "(1) Piran"],
          slika="Slika 14 (barvna priloga): zemljevid Koprskega primorja z deležem gozda po katastrskih občinah (barvna "
                "lestvica 0–10 % do nad 50 %) in krogi za število prebivalcev; A je mesto ob obali med Koprom in "
                "Piranom, B mesto na koncu polotoka."),
        Q(POK, 2, """Obkrožite naslov, ki ga v legendi slike 14 v barvni prilogi prikazuje barvna lestvica. Imenujte enega izmed procesov v zaledju Koprskega primorja v obdobju hitrega razvoja industrije in turizma ob obali.

Naslov barvne lestvice karte: Delež gozda · Delež njiv · Delež zaposlenih v storitvenih dejavnostih · Delež aktivnega prebivalstva
Proces, značilen za zaledje: ______""",
          ["(1) Delež gozda",
           "(1) ena od: depopulacija / odseljevanje; deagrarizacija; ozelenjevanje; ogozdovanje; staranje prebivalstva"]),
        Q(POK, 2, """Preglednico dopolnite tako, da k posamezni pokrajini dopišete ime prevladujoče kamnine in geološko obdobje njenega nastanka.

| Prevladujoča kamnina | Geološka doba
Vipavska dolina | ______ | ______
Kras | ______ | ______""",
          ["(2) Ključ RIC navaja: Vipavska dolina – fliš; Kras – mezozoik / kreda"]),
        Q(POK, 2, """Imenujte naravnogeografski vzrok, ki otežuje nemoten potek pomorskega prometa v Luko Koper in iz nje, ter opišite njegov vpliv na pomorski promet.

Naravnogeografski vzrok: ______
Opis: ______""",
          ["(1) ena od: plitvo morje / (močna) burja / veter / megla",
           "(1) za plitvo morje: večje ladje / ladje z večjim ugrezom ne morejo pripluti / poglabljanje morskega dna; za "
           "burjo: valovi otežujejo plovbo / pristanišče občasno zaprejo; za meglo: večja možnost nesreč / pristanišče "
           "občasno zaprejo"]),
        Q(POK, 2, """Imenujte opisan turistični kraj in pojasnite en negativni učinek turizma na kraško okolje.

Čar kraja ni le v tem, kar vidimo, temveč v zgodbah, ki jih je tod napisala preteklost. Šele ko stopamo po poteh zgodovine, lahko zares začutimo veličino tukajšnje konjeniške tradicije. Spoznajte celotno njeno zgodovino ali pa se popeljite s kočijo skozi številne drevorede in si privoščite edinstveno doživetje.
Nova predstava šole klasičnega jahanja vam pripoveduje zgodbo o ljubezni, ponosu in lepoti. Svoj prostor v zavetju stoletnih dreves pa bodo našli tudi ljubitelji golfa. Zaradi odlične klime je igrišče za golf odprto vse dni v letu.

Ime turističnega kraja: ______
Pojasnitev: ______""",
          ["(1) Lipica",
           "(1) ena od: Zaradi vodoprepustnih kamnin je ogrožena skalna / pitna voda. / Zaradi porabe vode za zalivanje "
           "igrišča za golf / potrebe turistov lahko pride do pomanjkanja vode. / Zaradi gradnje turističnih objektov se "
           "krčijo gozdovi / zmanjša biotska pestrost / poveča erozija. / Zaradi več turistov se poveča onesnaženost "
           "zraka / hrup."],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk."),
    ]),
]

RAZ2 = {
    1: "Azijska država z velikim, a upadajočim deležem kmetov je Tajska.",
    2: "Agrarna prenaseljenost sili ljudi v iskanje dela zunaj kmetijstva (B), živinoreja pa povzroča veliko izpustov "
       "metana (D). Ozelenjevanje ni načrtno, zelena revolucija pa je zmanjšala lakoto predvsem v Aziji.",
    3: "Velik hlev s kravami molznicami je intenzivna (mlečna) živinoreja. Ročno sajenje riža je tradicionalno "
       "(samooskrbno) poljedelstvo.",
    4: "Ekološki kmetje uporabljajo naravna gnojila, kolobarijo in ne smejo uporabljati GSO; donosi so nižji, pridelki "
       "pa dražji in kakovostnejši.",
    5: "Preveč živine popase rastlinje, ki se ne obnovi, gola prst pa je izpostavljena eroziji – puščava se širi.",
    6: "Kmetje v revnih državah nimajo kapitala za mehanizacijo, namakanje in gnojila, zato pridelajo malo in le za "
       "lastne potrebe; na svetovnem trgu niso konkurenčni.",
    7: "Azorski anticiklon prinese vroče sončno vreme (slika 1). Deževje (slika 3) prinašajo zračne mase z zahoda.",
    8: "Mrzle zime, topla poletja in poletni višek padavin kažejo Obpanonske pokrajine.",
    9: "Amplituda je razlika med julijem (okoli 20,5 °C) in januarjem (okoli −1 °C) – okoli 21–22 °C. Poleti prevladujejo "
       "konvekcijske padavine: nevihte in nalivi s točo.",
    10: "Visoke dinarske planote imajo gorsko podnebje in so hladnejše od nižin (B). Pokljuka je veliko hladnejša od "
        "Kopra kot Murska Sobota (C). Osrednja Slovenija ima več padavin kot Lendava, jugozahod pa toplejšo jesen kot "
        "pomlad.",
    11: "Zdaj je Slovenija v mrzlem anticiklonu. Ko se ciklon pomakne na vzhod, s seboj prinese toplejši in vlažnejši "
        "atlantski zrak, zato se bo otoplilo.",
    12: "Zdomec je državljan, ki začasno dela v tujini, a se namerava vrniti.",
    13: "Krivulja C, ki gre pod ničlo, je migracijski saldo. Po letu 2009 je odseljevanje (A) zaradi gospodarske krize in "
        "brezposelnosti močno naraslo.",
    14: "Delež mestnega prebivalstva v Sloveniji je pod evropskim povprečjem (B), večina pa dela v storitvah (D). Avtohtoni "
        "manjšini sta le italijanska in madžarska (ter romska skupnost), Ziljska dolina pa je v Avstriji.",
    15: "V obalnih mestih je delež Slovencev manjši: živi tam avtohtona italijanska skupnost, gospodarstvo pa je "
        "privabilo veliko priseljencev iz drugih jugoslovanskih republik.",
    16: "A je Porabje. Monošter je središče z delovnimi mesti, kamor se priseljujejo Madžari, zato je delež Slovencev "
        "tam manjši kot v vaseh ob meji.",
    17: "V Mežici so talili svinec, posledice v okolju so vidne še danes. Ravne na Koroškem imajo železarsko tradicijo.",
    18: "Zahodno predalpsko hribovje je izpostavljeno vlažnim zračnim masam z jugozahoda, zato pade več padavin z jesenskim "
        "viškom – klimogram A.",
    19: "Porezen, Cerkno in partizanska bolnišnica Franja v grapah – Idrijsko-Cerkljansko hribovje.",
    20: "Prehodnost povečujejo doline Savinje in Save. Ob njih poteka Južna železnica, avtocesta Ljubljana–Celje pa je "
        "del kraka Slovenika.",
    21: "Pohorje je iz silikatnih kamnin (tonalit, metamorfne kamnine), zato so prsti kisle in manj rodovitne, a vlažne.",
    22: "A je Izola, B na koncu polotoka je Piran.",
    23: "Lestvica kaže delež gozda. Ko so se ljudje selili na obalo v industrijo in turizem, se je zaledje praznilo, "
        "kmetovanje opuščalo in površine so se zaraščale z gozdom.",
    24: "Vipavsko dolino gradi fliš (nastal v eocenu, terciar), Kras pa apnenec iz mezozoika (krede).",
    25: "Morje v Koprskem zalivu je plitvo, zato največje ladje ne morejo pripluti in morajo dno poglabljati; promet "
        "ovirata tudi burja in megla.",
    26: "Opisana je Lipica s kobilarno lipicancev in golfiščem. Na krasu voda hitro pronica, zato lahko onesnaženje in "
        "zalivanje golfišča ogrozita skalno vodo.",
}
