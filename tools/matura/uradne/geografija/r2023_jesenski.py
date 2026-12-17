# Geografija, jesenski rok 2023, 1. izpitni dan (M232-501-1-1, M232-501-1-2, navodila M232-501-1-3)
LETO = 2023
ROK = "jesenski"
DATUM = "28. avgust 2023"
RIC = {
    "pola1": "https://www.ric.si/mma/M232-501-1-1.pdf/20240329104350/?m=1711705430",
    "pola2": "https://www.ric.si/mma/M232-501-1-2.pdf/20240329104351/?m=1711705430",
    "ocenjevanje": "https://www.ric.si/mma/M232-501-1-3.pdf/20240329104352/?m=1711705430",
}

POJ2 = "Za popolno pojasnitev 2 točki, za samo opis 1 točka."
POJ1 = "Za popolno pojasnitev 1 točka, za samo opis 0 točk."

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 1: Obča geografija – Regionalna geografija sveta in Evrope
# ---------------------------------------------------------------------------------------------------------------
POLA1 = [
    R("Obča", [
        Q(OBCA, 2, "Obkrožite črki pred zapisoma, ki opisujeta zunanje preoblikovalne procese.",
          ["(1) B", "(1) C"],
          izbire=["Gravitacija Sonca in Lune povzroča plimovanje.",
                  "Temperaturne razlike med dnevom in nočjo povzročajo razpadanje kamnin.",
                  "Površinsko spiranje preperine je najmočnejše na strmih pobočjih na mehki geološki podlagi.",
                  "Izbruh vulkana je povzročil nastanek novega otoka pred obalo Islandije."]),
        Q(OBCA, 2, """Imenujte prevladujoč zunanji preoblikovalni proces na pobočju, ki je na sliki 1 označeno s črko A. Imenujte reliefno obliko, ki je na sliki 1 označena s črko B.

Zunanji preoblikovalni proces: ______
Reliefna oblika: ______""",
          ["(1) ena od: (mehansko) preperevanje / zmrzalno preperevanje / termično preperevanje / denudacija",
           "(1) melišče"],
          slika="Slika 1: fotografija visokogorja: A je gola, razpokana skalna stena, B pod njo pobočje iz nasutega "
                "kamenja (grušča) z zaplatami snega."),
        Q(OBCA, 2, """Pred vsako trditvijo napišite C, če opisuje značilnost celinske poledenitve, G, če opisuje značilnost gorske poledenitve, in O, če opisuje značilnost obeh poledenitev.

______ Poledenitev je bila obsežnejša v pleistocenu.
______ Debelina ledu lahko presega nekaj kilometrov.
______ Značilne erozijske oblike so obvisele doline, krnice in ledeniški pragovi.
______ Z globalnim segrevanjem se zmanjšuje obseg poledenitve.""",
          ["(2) O; C; G; O"],
          dodatno="Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka."),
        Q(OBCA, 2, "Pojasnite nastanek tipa morske obale, prikazane na sliki 7 v barvni prilogi.",
          ["(2) ena od:",
           "• Reka zaradi upočasnitve rečnega toka ob izlivu akumulira material / ustvari delto.",
           "• Reka z akumulacijo gradiva podaljšuje kopno / svoj tok v morje / ustvari delto.",
           "• Zaradi šibkih morskih tokov se rečni material odloži ob izlivu reke …"],
          dodatno=POJ2,
          slika="Slika 7 (barvna priloga): satelitski posnetek reke, ki se razcepi v številne rokave in v morje nasipa "
                "obsežno pahljačo kopnega; morje pred njo je motno od mulja (delta reke Jukon)."),
        Q(OBCA, 2, """Pojasnite gostoto poselitve na reliefni obliki na sliki 7 v barvni prilogi ter njeno primernost za kmetijstvo.

Gostota poselitve: ______
Primernost za kmetijstvo: ______""",
          ["(1) gostota poselitve, ena od:",
           "• Zaradi pogostih poplav / neprimernosti za gradnjo je poselitev redka.",
           "• (Akumulacijsko) gradivo lahko povzroči zamašitev rečne struge in poplave v delti, zato je poselitev redka.",
           "• (Akumulacijsko) gradivo, ki gradi delto, je zaradi nestabilnosti neprimerno za gradnjo.",
           "• Reka pogosto zamenjuje svojo strugo v delti in tako onemogoča naselitev.",
           "• Območja delt so lahko namenjena intenzivnemu kmetijstvu in jih zato ne poselijo tako gosto.",
           "• V delti prevladuje mokroten svet, ki je manj primeren za gradnjo …",
           "(1) primernost za kmetijstvo, ena od:",
           "• Na rečnih naplavinah v delti se razvijejo rodovitne prsti, ki so primerne za kmetijstvo.",
           "• Območja delt so primerna za kmetijstvo, saj omogočajo umetno namakanje.",
           "• Pogoste poplave nanašajo v delte rodoviten rečni mulj …"],
          dodatno="Za dve popolni pojasnitvi 2 točki, za eno popolno pojasnitev ali dva opisa 1 točka."),
    ]),
    R("Svet 1", [
        Q(SVET, 2, """Napišite S pred morskim tokom, ki vpliva na nižjo količino padavin v Severni Ameriki, in J pred morskim tokom, ki vpliva na nižjo količino padavin v Južni Ameriki.

______ Brazilski tok · ______ Agulhaški tok
______ Kalifornijski tok · ______ Benguelski tok
______ Zalivski tok · ______ Perujski tok""",
          ["(1) S: Kalifornijski tok", "(1) J: Perujski tok"],
          dodatno="Za dve pravilni rešitvi in eno napačno 1 točka, za dve pravilni rešitvi in dve napačni 0 točk."),
        Q(SVET, 2, """Na sliki 2, ki prikazuje prerez Avstralije od zahoda proti vzhodu, so s kvadratki označena območja z različnimi hidrografskimi značilnostmi. V kvadratek, ki označuje areično območje, vpišite A in opišite hidrološko značilnost tega območja.

Opis: ______""",
          ["(1) A v kvadratku nad Jezerom Eyre (notranjost celine)",
           "(1) opis, ena od:", "• ni stalno tekočih voda / rek", "• reke tečejo le ob nalivih",
           "• izhlapevanje je večje od količine padavin", "• arteška / subarteška / ujeta voda"],
          slika="Slika 2: prerez Avstralije od Indijskega oceana na zahodu do Tihega oceana na vzhodu (do 2000 m). Trije "
                "kvadratki: nad zahodno planoto, nad nižavjem z Jezerom Eyre (−12 m) in nad gorovjem na vzhodu."),
        Q(SVET, 2, """S pomočjo slike 3 reke v levem stolpcu smiselno povežite s trditvami v desnem stolpcu tako, da pred vsako trditvijo napišete ustrezno ime reke, ki jo opisuje. Ime posamezne reke lahko napišete le enkrat.

Reke: Oranje, Zambezi, Niger, Kongo, Nil
______ Ob izlivu so pomembna nahajališča nafte.
______ Teče po puščavi Namib.
______ Eden izmed pritokov ima izvir v Viktorijinem jezeru.
______ Ima največje porečje.""",
          ["(2) Niger; Oranje; Nil; Kongo"],
          dodatno="Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka.",
          slika="Slika 3: nemi zemljevid Afrike z rekami."),
        Q(SVET, 2, "Pojasnite, zakaj suše v Afriki močneje prizadenejo Sahel kot Saharo.",
          ["(2) ena od:",
           "• V Sahelu je polsuho / polsuho tropsko podnebje, zato je tam več rastlinstva / več živali / gostejša "
           "poselitev.",
           "• V Sahari je puščavsko / suho / tropsko suho podnebje, zato so tam rastline / živali prilagojene na "
           "pomanjkanje padavin.",
           "• V Sahari je prebivalstvo naseljeno ob izvirih podzemne / arteške vode / v oazah / ob rekah in ljudje "
           "imajo dostop do vode vse leto."],
          dodatno=POJ2),
        Q(SVET, 2, "Pojasnite dva vzroka za gosto poselitev prebivalstva ob reki Ind.\n\n1 ______\n2 ______",
          ["(2) dve od:",
           "• Ker reka Ind teče v puščavi / polpuščavi / suhem / polsuhem podnebju, je mogoča celoletna oskrba z vodo.",
           "• Ob Indu je nizka količina padavin, zato je potrebno namakanje polj / se je razvilo namakalno kmetijstvo / "
           "poljedelstvo.",
           "• Zaradi poplavljanja reka nanaša rodovitni mulj / so prsti rodovitnejše.",
           "• Reka Ind teče po nižavju / ravnini, zato je gradnja enostavnejša …"],
          dodatno="Za dve popolni pojasnitvi 2 točki, za eno popolno pojasnitev ali dva opisa 1 točka."),
    ]),
    R("Svet 2", [
        Q(SVET, 2, """K posamezni državi napišite črko ustrezne trditve.

A Država je zaradi hitrega gospodarskega razvoja, ki je temeljil na razvoju industrije, dobila ime »mali azijski tiger«.
B Industrijski razvoj te države je dosegel le posamezna mesta, medtem ko je večina podeželja še naprej manj razvita.
C Elektrotehnična in avtomobilska industrija po drugi svetovni vojni sta doživeli hiter razvoj in država je postala svetovna gospodarska velesila, katere gospodarski razvoj je temeljil na tradiciji, marljivosti in lojalnosti podjetjem.
D Država leži na južnem delu največjega polotoka Vzhodne Azije in je postala svetovna industrijska sila.

______ Indija
______ Japonska""",
          ["(1) Indija: B", "(1) Japonska: C"]),
        Q(SVET, 2, """S pomočjo slike 8 v barvni prilogi, ki prikazuje porabo fosilnih goriv in porabo fosilnih goriv na prebivalca po državah v letu 2016, dopolnite povedi.

Azijska država, ki ima največjo porabo fosilnih goriv na prebivalca, je ______.
Država, ki porabi največ fosilnih goriv na svetu, je ______.
Od latinskoameriških držav ima enako količino porabe fosilnih goriv kot Brazilija tudi ______.""",
          ["(2) Saudova Arabija / Katar / Kuvajt / Združeni arabski emirati / Singapur / Bahrajn; Kitajska; Mehika"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka.",
          slika="Slika 8 (barvna priloga): zemljevid sveta s porabo fosilnih goriv na prebivalca (barve držav) in "
                "skupno porabo (krogi). Največji krog je nad Kitajsko, temne države z veliko porabo na prebivalca so "
                "ZDA, Kanada, Avstralija in države Arabskega polotoka; v Latinski Ameriki sta kroga Mehike in "
                "Brazilije enaka. S črko X so označene države Severne Afrike."),
        Q(SVET, 2, """Pred vsako trditvijo napišite DA, če je pravilna, in NE, če je napačna.

______ Razvoj starih industrijskih območij, ki ležijo na jugovzhodu ZDA, je temeljil na rabi premoga in železove rude.
______ Razvoj industrijskih panog z višjo dodano vrednostjo v ZDA je povezan s sodelovanjem industrijskih obratov z univerzami in raziskovalnimi ustanovami.
______ Kanada je država s pomanjkanjem rud in energijskih virov, zato je odvisna od uvoza le-teh.""",
          ["(2) NE; DA; NE"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka."),
        Q(SVET, 2, """Izmed obnovljivih virov energije imenujte tisti vir, ki ima v državah Severne Afrike, ki so na sliki 8 v barvni prilogi označene s črko X, velike možnosti za izkoriščanje. Z opisom vzroka in posledice pojasnite možnost za rabo hidroenergije na Arabskem polotoku.

Energijski vir z velikimi možnostmi: ______
Pojasnitev: ______""",
          ["(1) ena od: sončna / solarna energija / Sonce / vetrna energija / veter",
           "(1) ena od:",
           "• Zaradi puščavskega podnebja so možnosti za izrabo hidroenergije majhne.",
           "• Ker ni stalnih vodotokov / se pojavljajo le občasni vodotoki / vadiji, so možnosti zelo majhne.",
           "• Ker je areično območje, so možnosti zelo majhne.",
           "• Zaradi premajhne vodnatosti vodotokov je možnost rabe hidroenergije zelo majhna.",
           "• Zaradi majhne količine padavin je hidroenergetski potencial zelo majhen / zanemarljiv."],
          dodatno=POJ1),
        Q(SVET, 2, "Elektrarne na reki Nil omogočajo proizvodnjo električne energije. Pojasnite še en vpliv reke Nil na "
                   "razmeroma dobro razvitost industrije v Egiptu.",
          ["(2) ena od:",
           "• Ribištvo omogoča razvoj živilskopredelovalne industrije.",
           "• Namakanje z vodo iz Nila omogoči razvoj živilske industrije.",
           "• Razvito kmetijstvo omogoča razvoj živilske industrije.",
           "• Bližina glavnega mesta zagotavlja velik trg.",
           "• Nil omogoča tovorni promet, to pa pripomore k razvoju industrije …"],
          dodatno=POJ2),
    ]),
    R("Evropa 1", [
        Q(EVR, 2, "Obkrožite črki pred pravilnima trditvama o prsteh Evrope.",
          ["(1) C", "(1) D"],
          izbire=["Zaradi velike količine padavin območja Severne Evrope prekrivajo slabo rodovitne prsti.",
                  "Na prsti v Južni Evropi vplivajo deževna poletja.",
                  "Na vzhodu Evrope najbolj rodovitne prsti nastajajo na puhlični podlagi.",
                  "Na zahodu Evrope so padavine razporejene skozi vse leto, vendar prsti niso zelo izprane."]),
        Q(EVR, 2, """Naravno rastlinstvo se je na območju, ki je na sliki 9 v barvni prilogi označeno s črko A, prilagodilo na vodne razmere. Opišite dve značilnosti podnebja, ki sta vplivali na to prilagoditev.

1 ______
2 ______""",
          ["(2) dve od:", "• sušna poletja / majhna količina padavin poleti", "• večja količina padavin pozimi",
           "• neenakomerna razporeditev / količina padavin", "• visoke temperature", "• večje izhlapevanje",
           "• večja evapotranspiracija"],
          slika="Slika 9 (barvna priloga): zemljevid naravnega rastlinstva Evrope; A je na jugu Grčije (Peloponez, "
                "sredozemsko rastlinstvo), B na jugu Ukrajine oziroma Rusije (stepa)."),
        Q(EVR, 3, """Imenujte prevladujočo skupino naravnega rastlinstva in skupino prsti na območju, ki je na sliki 9 v barvni prilogi označeno s črko B. Opišite vpliv tega naravnega rastlinstva na značilnost te prsti.

Naravno rastlinstvo: ______
Skupina prsti: ______
Opis: ______""",
          ["(1) ena od: (visokotravna) stepa / stepsko rastlinstvo",
           "(1) ena od: černozemi / prsti stepskih območij / černozjom / črne prsti",
           "(1) ena od: veliko humusa / debel humusni horizont / A-horizont / veliko organske snovi / velika "
           "rodovitnost / veliko hranil / črna / temnejša barva prsti"]),
        Q(EVR, 3, """S pomočjo legende na sliki 4 izberite ustrezno značilnost in smer morskega toka tako, da ustrezen simbol vrišete v prazen kvadratek na sliki 4. Pojasnite spremembo v naravnem rastlinstvu Severne Evrope, če bi vpliv morskega toka oslabel.""",
          ["(1) v kvadratek je vrisan simbol toplega morskega toka s smerjo proti severovzhodu",
           "(2) ena od:", "• Zaradi nižjih temperatur bi bilo več hladnoljubnega rastlinstva.",
           "• Nižje srednje letne temperature bi povzročile izginjanje listnatih / iglastih gozdov / gozdove bi "
           "zamenjala tundra.",
           "• Zaradi nižjih srednjih letnih temperatur bi ledeniki prekrivali večji del Severne Evrope / ne bi bilo "
           "rastlinstva.",
           "• Zaradi krajše vegetacijske dobe bi bilo več hladnoljubnih rastlin.",
           "• Zaradi nižjih temperatur bi se višinski rastlinski pasovi premaknili na nižje nadmorske višine."],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 2 točki, za samo opis 1 točka.",
          slika="Slika 4: nemi zemljevid Evrope s praznim kvadratkom v Atlantskem oceanu zahodno od Britanskega otočja "
                "in legendo s štirimi simboli: hladen morski tok proti severovzhodu ali jugozahodu (polna puščica) in "
                "topel morski tok proti severovzhodu ali jugozahodu (črtkana puščica)."),
    ]),
    R("Evropa 2", [
        Q(EVR, 2, """Imenujte državo, kjer prevladuje tip obale, ki ga prikazuje slika 5, in opišite, zakaj je ta tip obale primeren za razvoj turizma.

Država: ______
Opis: ______""",
          ["(1) Hrvaška",
           "(1) ena od:", "• obala je razčlenjena", "• ima veliko otokov / polotokov / zalivov", "• mirnejše morje",
           "• manjša moč vetra", "• plitvejše morje"],
          slika="Slika 5: reliefna shema obale z dolgimi, vzporednimi otoki in polotoki, ki potekajo vzporedno z obalo "
                "(dalmatinski tip obale)."),
        Q(EVR, 2, """V drugi polovici 20. stoletja sta urejena turistična infrastruktura in pestra turistična ponudba spodbudili razcvet množičnega turizma v državah Južne Evrope. Opišite še dva družbenogeografska vzroka za razvoj te vrste turizma in demografsko posledico tega razvoja.

Opis (družbenogeografski vzrok): 1 ______ 2 ______
Opis (demografska posledica): ______""",
          ["(2) družbenogeografski vzrok, dve od:",
           "• čarterski poleti / dobra prometna povezanost / dobra prometna infrastruktura / motorizacija",
           "• bližina najrazvitejših evropskih držav", "• rast življenjske ravni / višji dohodki / večja kupna moč",
           "• uporaba interneta / IKT", "• nižje cene storitev (hotelov)", "• vlaganje denarja",
           "demografska posledica, ena od:", "• višja izobrazba / znanje tujih jezikov",
           "• manjše odseljevanje (mladega prebivalstva)", "• priseljevanje (mlajše delovne sile) / litoralizacija",
           "• večja gostota prebivalstva", "• krepitev lastne identitete", "• praznjenje / depopulacija notranjosti"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka."),
        Q(EVR, 2, """Glede na sliko 10 v barvni prilogi obkrožite DA, če je trditev pravilna, in NE, če je napačna.

Železniška povezava med Padsko nižino in glavnim mestom Švice je speljana skozi dva predora. DA NE
Največ predorov je zgrajenih v Centralnih Alpah zaradi apnenčaste kamninske podlage. DA NE
Eden izmed pomembnih evropskih prometnih koridorjev poteka od Salzburga prek Ljubljane proti Zagrebu. DA NE""",
          ["(2) DA; NE; DA"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka.",
          slika="Slika 10 (barvna priloga): zemljevid Alp s prometnimi povezavami (avtoceste, glavne ceste, železnice, "
                "prelazi in predori)."),
        Q(EVR, 1, "Švica je bila prva izmed držav, ki se je začela ukvarjati s problematiko tovornega prometa čez Alpe. "
                  "Pojasnite vpliv teh ukrepov na promet v sosednjih državah Švice.",
          ["(1) ena od:",
           "• Ker so tovorni promet omejili, se je povečal v sosednjih državah.",
           "• Zaradi prepovedi vožnje tovornjakov ponoči / ob koncu tedna / med prazniki / z maso nad 28 ton se je "
           "promet preusmeril na ceste / prelaze v sosednjih državah / je bilo tam več gneče in onesnaževanja.",
           "• Uvedba posebnih taks / preusmeritev tovornjakov na železnice / gradnja baznih predorov je povzročila "
           "večjo gnečo na cestah (prelazih) v sosednjih državah."],
          dodatno=POJ1),
        Q(EVR, 3, """Slika 6 prikazuje spremembe mednarodnih turističnih prihodov v letih 2019, 2020 ter od januarja do marca 2021. Opišite vzrok za spremembe in pojasnite vpliv teh sprememb na turizem. Opišite ukrep, s katerim so države zmanjšale posledice spremenjenih razmer.

Opis (vzrok): ______
Pojasnitev: ______
Opis (ukrep): ______""",
          ["(1) opis (vzrok), ena od: koronavirus / covid-19 / SARS-CoV-2 / pandemija / epidemija",
           "(1) pojasnitev, ena od:",
           "• Zmanjšanje števila turistov je povzročilo izpad dohodka iz turizma / brezposelnost v turistični dejavnosti "
           "/ propadanje turističnih podjetij / zapiranje hotelov.",
           "• Zaradi prepovedi potovanj / zaprtih mej se je število turistov zmanjšalo.",
           "(1) opis (ukrep), ena od: finančna pomoč podjetjem / zaposlenim v turizmu / turistični boni / razvoj "
           "domačega / lokalnega turizma / znižanje cen storitev"],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk.",
          slika="Slika 6: infografika UNWTO o mednarodnih turističnih prihodih: svet 2019 +4 %, 2020 −73 %, januar–marec "
                "2021 −83 %; po celinah: Evropa 2020 −69 %, Azija in Pacifik 2020 −84 %, januar–marec 2021 −94 %."),
    ]),
]

RAZ1 = {
    1: "Zunanji procesi poganja Sončeva energija in gravitacija na površju: razpadanje kamnin zaradi temperaturnih "
       "razlik (B) in spiranje preperine (C). Plimovanje je posledica gravitacije Lune in Sonca, vulkanizem pa je "
       "notranji proces.",
    2: "V visokogorju se voda v razpokah ponoči zmrzne in razširi, zato skale razpadajo (mehansko, zmrzalno "
       "preperevanje). Grušč se nabira pod steno in tvori melišče.",
    3: "Obe poledenitvi sta bili največji v pleistocenu in se zdaj zaradi segrevanja krčita (O). Več kilometrov "
       "debel led imajo le celinski pokrovi (C), krnice, obvisele doline in pragove pa izoblikuje gorski ledenik (G).",
    4: "Ob izlivu se reka upočasni, izgubi moč in odloži gradivo; ker morski tokovi in plima tega ne odnesejo, "
       "kopno raste v morje in nastane delta.",
    5: "Delta je nizka, mokrotna in pogosto poplavljena, rokavi menjajo strugo, zato je poselitev redka. Rečni mulj pa "
       "daje rodovitne prsti, ki so primerne za kmetijstvo, če je vodni režim urejen.",
    6: "Ob zahodni obali Severne Amerike teče hladni Kalifornijski tok, ob zahodni obali Južne Amerike hladni Perujski "
       "(Humboldtov) tok. Hladni tokovi ohlajajo zrak, zmanjšajo izhlapevanje in padavine.",
    7: "Areično območje nima odtoka v morje – to je notranjost Avstralije z Jezerom Eyre. Padavin je manj kot "
       "izhlapevanja, stalnih rek ni, reke tečejo le po nalivih, voda pa je v arteških bazenih.",
    8: "Ob izlivu Nigra (Nigerija) so velika nahajališča nafte. Oranje teče ob puščavi Namib. Beli Nil izvira iz "
        "Viktorijinega jezera. Kongo ima največje porečje v Afriki.",
    9: "Sahel ima polsuho podnebje s kratko deževno dobo, zato tam živi veliko ljudi in živine, ki so odvisni od "
       "dežja. Ko ga zmanjka, izgubijo pridelek in pašo. V Sahari so ljudje že prilagojeni in živijo ob stalnih "
       "virih vode v oazah.",
    10: "Ind teče skozi suho nižavje, zato daje vodo za namakanje vse leto, poplave pa prinašajo rodoviten mulj. "
        "Ravnina je primerna za kmetijstvo in gradnjo, zato je ob reki gosto poseljeno. Dva vzroka z razlago "
        "prineseta 2 točki.",
    11: "V Indiji je industrija razvita v posameznih mestih, podeželje pa zaostaja (B). Japonska je po vojni postala "
        "velesila z elektrotehniko in avtomobili, z delavnostjo in lojalnostjo podjetjem (C). A in D opisujeta npr. "
        "Tajvan oziroma Južno Korejo.",
    12: "Največjo porabo na prebivalca v Aziji imajo naftne države (Katar, Saudova Arabija, Kuvajt). Največ fosilnih "
        "goriv skupaj porabi Kitajska. V Latinski Ameriki ima Mehika enako velik krog kot Brazilija.",
    13: "Stara industrijska območja ZDA so na severovzhodu ob Velikih jezerih, ne na jugovzhodu (NE). Visoka "
        "tehnologija se razvija ob univerzah in inštitutih (DA). Kanada je bogata z rudami in energijo (NE).",
    14: "V puščavah Severne Afrike je veliko sonca (in vetra). Arabski polotok je puščava brez stalnih rek, z malo "
        "padavinami, zato hidroenergije skoraj ne more izrabljati. Pojasni vzrok in posledico.",
    15: "Nil omogoča namakanje in razvito kmetijstvo, ki daje surovine živilski industriji, poleg tega je plovna pot "
        "za tovor, ob njem pa sta velik trg in delovna sila v Kairu.",
    16: "Na vzhodu Evrope so na puhlici nastale najbolj rodovitne prsti – černozjom (C). Na zahodu je padavin dovolj "
        "vse leto, a niso tako obilne, da bi prsti močno izprale (D). Na severu je slabo rodovitna prst zaradi "
        "mraza, ne velike količine padavin, Južna Evropa pa ima suha poletja.",
    17: "Na jugu Grčije je sredozemsko podnebje: poletja so vroča in suha, padavine so pozimi. Zato je rastlinstvo "
        "zimzeleno in prilagojeno na sušo (makija). Dve značilnosti prineseta 2 točki.",
    18: "Na jugu Ukrajine je stepa s černozjomom. Trave vsako leto odmrejo in se razkrojijo v humus, zato je prst "
        "temna, rodovitna in ima debel humusni horizont.",
    19: "Ob zahodni Evropi teče topel Severnoatlantski tok proti severovzhodu (črtkana puščica proti SV). Ogreva "
        "Severno Evropo; če bi oslabel, bi se ohladilo, gozd bi se umaknil tundri in rastlinski pasovi bi se pomaknili "
        "nižje.",
    20: "Na sliki so dolgi otoki vzporedno z obalo – dalmatinski tip, značilen za Hrvaško. Razčlenjena obala z "
        "otoki in zalivi ima mirno, toplo morje, veliko plaž in zavetja za navtični turizem.",
    21: "Množični turizem so omogočili višji dohodki v razvitih državah, bližina Srednje Evrope, avtomobili in čarterski "
        "poleti ter nizke cene. Posledica je priseljevanje k obali (litoralizacija) in praznjenje notranjosti.",
    22: "Železnica od Padske nižine do Berna gre skozi predora Simplon in Lötschberg (DA). Centralne Alpe so iz trdih "
        "magmatskih in metamorfnih kamnin, ne apnenca (NE). Koridor Salzburg–Ljubljana–Zagreb obstaja (DA).",
    23: "Švica je omejila tovornjake (teža, nočne vožnje, takse) in promet preusmerila na železnico. Tovornjaki so "
        "zato ubrali poti čez Avstrijo in Francijo, kjer je več gneče in onesnaženja.",
    24: "Upad prihodov leta 2020 in 2021 je povzročila pandemija covida-19 (zaprte meje, prepovedi potovanj). Turizem je "
        "izgubil dohodke, hoteli so zapirali, ljudje so izgubljali delo. Države so pomagale s turističnimi boni, "
        "finančno pomočjo in spodbujanjem domačega turizma.",
}

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 2: Obča geografija – Geografija Slovenije
# ---------------------------------------------------------------------------------------------------------------
POLA2 = [
    R("Obča", [
        Q(OBCA, 2, """Slika 1 prikazuje umrljivost po državah sveta. Izpišite vrednost za umrljivost v Iranu in opišite vzrok za večjo umrljivost v Evropi v primerjavi z Iranom.

Umrljivost v Iranu: ______
Opis: ______""",
          ["(1) pod 6 ‰",
           "(1) ena od:", "• več starejšega prebivalstva v Evropi", "• manjši delež mladega prebivalstva v Evropi",
           "• nižja rodnost v Evropi"],
          dodatno="Upoštevajo se tudi rešitve, ki opisujejo nižjo umrljivost v Iranu.",
          slika="Slika 1: zemljevid sveta z umrljivostjo po državah v štirih razredih (pod 6 ‰, 6–9 ‰, 9–12 ‰, 12 ‰ in "
                "več). Iran je v najsvetlejšem razredu, Evropa in Rusija v temnejših razredih."),
        Q(OBCA, 2, """Opišite pozitiven vpliv imigracij na naravno rast prebivalstva in gospodarstvo v Evropi.

Opis (naravna rast): ______
Opis (gospodarstvo): ______""",
          ["(1) naravna rast, ena od:", "• več mladega prebivalstva", "• manjša umrljivost",
           "• večja rodnost / naravni prirastek",
           "(1) gospodarstvo, ena od:", "• višja gospodarska rast", "• več inovacij / novih idej",
           "• zapolnjena delovna mesta", "• več aktivnega prebivalstva", "• več delovne sile",
           "• cenejša delovna sila"]),
        Q(OBCA, 2, """K vsaki trditvi napišite sestavo prebivalstva, ki jo opisuje trditev.

Zaradi urbanizacije se je zmanjšalo število kmetov. ______
97 % vseh hindujcev živi v Indiji. ______
V nekaterih afriških državah je delež nepismenih okoli 50 %. ______""",
          ["(2) ekonomska / zaposlitvena / dejavnostna; verska; izobrazbena"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka."),
        Q(OBCA, 2, """Slika 2 prikazuje prevladujoče demografske prehode v evropskih, afriških in srednjeameriških državah. Izpišite številko grafa, ki prikazuje demografski razvoj srednjeameriških držav, in odločitev pojasnite.

Številka: ______
Pojasnitev: ______""",
          ["(1) 2",
           "(1) ena od:", "• Zaradi boljših življenjskih razmer se je zmanjšala umrljivost.",
           "• Zaradi boljšega gospodarskega razvoja / zaposlenosti prebivalstva / načrtovanja družine se je močno "
           "zmanjšala / se zmanjšuje rodnost.",
           "• Manjša rodnost vpliva na manjši naravni prirastek.",
           "• Evropske države so v 4. fazi razvoja, afriške države pa večinoma ne dosegajo 3. faze razvoja.",
           "• Zaradi kasnejšega izboljšanja življenjskih razmer v Srednji Ameriki so se spremembe v rodnosti in "
           "umrljivosti pojavile kasneje kot v Evropi / prej kot v Afriki."],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk.",
          slika="Slika 2: trije grafi rodnosti in umrljivosti. Graf 1 (1960–2010): rodnost visoka in počasi pada, "
                "umrljivost pada – faza 2. Graf 2 (1920–2010): umrljivost hitro pade, rodnost pada pozneje – fazi 2 in 3. "
                "Graf 3 (1700–2010): zajema vse štiri faze, rodnost in umrljivost sta na koncu nizki."),
        Q(OBCA, 2, "Slika 3 prikazuje starostno piramido Slovenije za leto 2020 in projekcijo za leto 2050. Pojasnite "
                   "družbene spremembe, ki jih bo povzročila sprememba v starostni sestavi.",
          ["(2) ena od:",
           "• Z naraščanjem deleža prebivalstva nad 65 let se bodo povečali izdatki za pokojnine / zdravstvo / "
           "dolgotrajno oskrbo / bo potrebna pokojninska reforma.",
           "• Z zmanjševanjem deleža aktivnega prebivalstva bo težko zagotavljati sredstva za pokojnine / bodo "
           "pokojnine nizke / bo treba podaljšati delovno dobo.",
           "• Zaradi staranja prebivalstva bo treba zagotoviti več domov za starostnike / infrastrukturo za "
           "dolgotrajno oskrbo.",
           "• Povečala se bodo sredstva za pokojnine, zato bo treba podaljšati delovno dobo / spodbujati "
           "individualno varčevanje.",
           "• Zaradi staranja bo pomanjkanje delovne sile / več priseljevanja (imigracij) …"],
          dodatno=POJ2,
          slika="Slika 3: starostni piramidi Slovenije 2020 in projekcija 2050. Leta 2020 je piramida najširša pri 40–65 "
                "letih, leta 2050 pa pri 70–80 letih, z ožjim dnom in sredino."),
    ]),
    R("Slovenija 1", [
        Q(SLO, 2, """Napišite dva podnebna elementa, katerih vrednosti ne morete ugotoviti s pomočjo slike 13 v barvni prilogi.

1 ______
2 ______""",
          ["(1) temperatura", "(1) ena od: vlaga / padavine / veter"],
          dodatno="Vrstni red ni pomemben.",
          slika="Slika 13 (barvna priloga): sinoptična karta Evrope z izobarami in frontami: anticiklon nad Britanskim "
                "otočjem (A, okoli 1030 hPa) in nad Srednjo Evropo, cikloni nad Skandinavijo in južno od Italije (C, "
                "okoli 1005 hPa)."),
        Q(SLO, 1, "Opišite glavni vzrok za veliko količino padavin v kraju, katerega podnebne značilnosti so prikazane "
                  "v klimogramu na sliki 4.",
          ["(1) ena od: gorska / orografska pregrada / višji relief / visoke nadmorske višine"],
          slika="Slika 4: klimogram s padavinami okoli 150–250 mm vsak mesec in viškom novembra (okoli 350 mm); "
                "temperatura od okoli −1 °C januarja do okoli 17 °C julija."),
        Q(SLO, 2, "Obkrožite črki pred pravilnima trditvama.",
          ["(1) A", "(1) B"],
          izbire=["V Mariboru je glavni padavinski višek poleti, letna količina padavin pa je višja kot v Lendavi.",
                  "V gorskem podnebju, ki ga najdemo tudi v najvišjih delih nekaterih Visokih dinarskih planot, je "
                  "povprečna mesečna temperatura vse leto nižja kot drugod.",
                  "Kadar je območje Slovenije pod vplivom Islandskega ciklona, nastopijo padavine, temperature pa se "
                  "nekoliko znižajo.",
                  "V jugozahodni Sloveniji je največ padavin pozimi, spomladanske temperature so višje od jesenskih."]),
        Q(SLO, 3, """Slike 5, 6, 7 in 8 ponazarjajo različne vremenske razmere. Izpišite številko slike, ki ponazarja vremenske razmere v Obsredozemski Sloveniji za vremensko situacijo, ki je prikazana na sliki 13 v barvni prilogi, in pojasnite vzrok za take vremenske razmere.

Številka slike za vremenske razmere v Obsredozemski Sloveniji: ______
Pojasnitev: ______""",
          ["(1) 8",
           "(2) ena od:",
           "• Nad celino / Srednjo / Jugovzhodno Evropo je visok zračni tlak / anticiklon, zato piha burja / pihajo "
           "vetrovi proti obali.",
           "• Nad Sredozemljem je območje nizkega tlaka / ciklona, zato piha veter s celine proti morju.",
           "• Ker so razlike v zračnem tlaku med celino in morjem, je vetrovno / piha veter."],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 2 točki, za samo opis 1 točka.",
          slika="Slike 5–8: risbe ljudi v različnem vremenu: 5 – vroče, sonce, človek se poti; 6 – mraz in sneg; 7 – "
                "dež z dežnikom; 8 – sončno, a zelo vetrovno, veter nosi listje in mrši lase."),
        Q(SLO, 2, "Pojasnite razporeditev višinskih rastlinskih pasov na sliki 14 v barvni prilogi.",
          ["(2) ena od:",
           "• Zaradi temperaturnega obrata / inverzije je iglasti gozd na nižjih nadmorskih višinah kot listnati gozd.",
           "• Ker se v kotanji zadržuje mrzel zrak, rastejo hladnoljubne rastline / iglavci / smreke na nižjih "
           "nadmorskih višinah kot toploljubne rastline / listavci.",
           "• Ker se v kotanji / mrazišču zadržuje hladnejši zrak, je prišlo do vegetacijskega obrata."],
          dodatno=POJ2,
          slika="Slika 14 (barvna priloga): fotografija globoke kraške kotanje: na dnu in spodnjih pobočjih so smreke, "
                "višje na robu pa listnati gozd."),
    ]),
    R("Slovenija 2", [
        Q(SLO, 2, """Graf na sliki 9 prikazuje delež njiv, pašnikov in travnikov ter trajnih nasadov v Sloveniji. K zemljiškima kategorijama pripišite pripadajoč delež površin iz grafa.

______ trajni nasadi
______ njivske površine""",
          ["(1) 6 %: trajni nasadi", "(1) 37 %: njivske površine"],
          slika="Slika 9: polkrožni diagram z deleži 57 %, 37 % in 6 %."),
        Q(SLO, 2, "Obkrožite dve pravilni trditvi o slovenskem kmetijstvu.",
          ["(1) B", "(1) C"],
          izbire=["Med kulturnimi rastlinami prevladuje pridelava krompirja.",
                  "Najpomembnejši naravni omejitveni dejavnik je relief.",
                  "S procesom komasacije se je zmanjšala razdrobljenost kmetijskih zemljišč.",
                  "Večina kmetijske pridelave poteka na površinah kmetijskih podjetij."]),
        Q(SLO, 2, "Opišite dve pozitivni posledici zmanjševanja števila kmetij za slovensko kmetijstvo.\n\n1 ______\n"
                  "2 ______",
          ["(2) dve od:", "• velikost kmetij se veča",
           "• manjši stroški pridelave / večja ekonomičnost pridelave / bolj učinkovite kmetije",
           "• večja specializiranost kmetij", "• manjša razdrobljenost zemljišč",
           "• višja življenjska raven / višji dohodki kmetov …"]),
        Q(SLO, 2, """Opišite dve ekološki in dve ekonomski posledici spremembe števila ekoloških kmetij, ki je prikazana na sliki 10.

Ekološki posledici: 1 ______ 2 ______
Ekonomski posledici: 1 ______ 2 ______""",
          ["(1) ekološka posledica, dve od:",
           "• manjše onesnaževanje okolja / zraka / vode / prsti / boljša kakovost vode / podtalnice",
           "• manj izpustov toplogrednih plinov",
           "• manjša uporaba fitofarmacevtskih sredstev / umetnih gnojil / pesticidov",
           "• ohranjanje biotske raznovrstnosti / vzdrževanje naravnega ravnovesja",
           "(1) ekonomska posledica, dve od:", "• pridelana hrana ima višjo ceno / večjo dodano vrednost",
           "• višje subvencije", "• več delovnih mest", "• manjša odvisnost od uvoza ekološko pridelane hrane",
           "• dražja pridelava", "• manjši hektarski donos"],
          dodatno="Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka.",
          slika="Slika 10: stolpčni graf števila kmetijskih gospodarstev v kontroli ekološke pridelave 2009–2019: od "
                "okoli 2100 leta 2009 do okoli 3800 leta 2019, vsako leto več."),
        Q(SLO, 2, "Kmetijstvo je pomembno za pridelavo hrane. Pojasnite še en vpliv kmetijstva na slovensko podeželje.",
          ["(2) ena od:",
           "• Več zaposlenih v kmetijstvu ohranja poselitev na podeželju / demografsko ogroženih območjih.",
           "• Dopolnilne dejavnosti na kmetijah omogočajo razvoj turizma na podeželju.",
           "• Zaradi ohranjanja poselitve se na podeželju izboljšuje / ohranja infrastruktura.",
           "• Kmetijstvo na podeželju ohranja kulturno krajino / preprečuje zaraščanje gozda / ogozdovanje.",
           "• Zaradi rabe zemljišč v kmetijstvu se omejujejo druge dejavnosti."],
          dodatno=POJ2),
    ]),
    R("Slovenija – pokrajine 1", [
        Q(POK, 2, """Imenujte dinarski planoti, ki sta na sliki 11 označeni s številkama 1 in 2.

1 ______
2 ______""",
          ["(1) 1: Nanos", "(1) 2: Krimsko višavje / Krim"],
          slika="Slika 11: senčen reliefni zemljevid Slovenije z dinarskimi pokrajinami, označenimi s črkami od A na "
                "zahodu do G na jugovzhodu, ter številkama 1 (planota nad Vipavsko dolino) in 2 (višavje južno od "
                "Ljubljanskega barja)."),
        Q(POK, 2, """Na sliki 11 v nalogi 16 so s črkami označene dinarske pokrajine. Napišite črki pokrajin, ki sta prikazani na slikah 15 in 16 v barvni prilogi.

Pokrajina na sliki 15 v barvni prilogi je označena s črko: ______
Pokrajina na sliki 16 v barvni prilogi je označena s črko: ______""",
          ["(1) F ali G", "(1) D"],
          slika="Slika 15 (barvna priloga): gričevje z vinogradi, sadovnjaki in posamičnimi hišami (Bela krajina). "
                "Slika 16: travnat vrh z rušjem in posameznimi skalami nad gozdno mejo (Snežnik)."),
        Q(POK, 2, """V prazna polja preglednice vpišite ustrezno značilnost prsti in vodovja visokih dinarskih planot in kraških polj. Izbirajte med naštetimi značilnostmi.

Značilnosti prsti: prevladujejo rjave pokarbonatne prsti · na naplavinah so ponekod nastale oglejene prsti · prevladujejo distrične rjave prsti · na dnu vrtač se pojavlja podzol
Značilnosti vodovja: ni površinskih voda · običajno teče reka · pojavljajo se stalna jezera · na teh območjih tečejo najdaljše slovenske reke

 | značilnost prsti | značilnost vodovja
visoke dinarske planote | ______ | ______
kraška polja | ______ | ______""",
          ["(2) visoke dinarske planote: prevladujejo rjave pokarbonatne prsti; ni površinskih voda",
           "kraška polja: na naplavinah so ponekod nastale oglejene prsti / prevladujejo rjave pokarbonatne prsti; "
           "običajno teče reka"],
          dodatno="Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka."),
        Q(POK, 2, "Pojasnite lego naselij znotraj kraških polj.",
          ["(2) ena od:",
           "• Zaradi pogostih poplav na dnu polj so naselja na njihovem robu.",
           "• Da se izognejo poplavnim vodam / kraškim poplavam, so naselja na robu polj.",
           "• Najnižji deli polj so pogosto poplavljeni, zato so naselja nad območji vsakoletnih poplav.",
           "• Da se izognejo poplavam, so naselja na višjih delih polja …"],
          dodatno=POJ2),
        Q(POK, 2, "Pojasnite, zakaj je raba vode kraških izvirov, kljub njihovi stalnosti in izdatnosti, lahko "
                  "problematična.",
          ["(2) ena od:",
           "• Kraške vode imajo slabo samočistilno sposobnost, zato so izviri pogosto onesnaženi.",
           "• Zaradi slabe samočistilne sposobnosti so kraške vode pogosto onesnažene.",
           "• Kraške vode se hitreje onesnažijo, zato je voda na izvirih lahko oporečna …"],
          dodatno=POJ2),
    ]),
    R("Slovenija – pokrajine 2", [
        Q(POK, 2, """S slike 12 izpišite črki, s katerima sta označeni naselji Rogaška Slatina in Sevnica.

Rogaška Slatina: ______
Sevnica: ______""",
          ["(1) D", "(1) A"],
          slika="Slika 12: zemljevid vzhodne Slovenije s panonskimi ravninami in gričevji, mesti (Ljubljana, Kamnik, "
                "Velenje, Slovenj Gradec, Trbovlje, Litija) in črkami A–D: A ob Savi južno od Trbovelj, B na "
                "jugovzhodu, C med Trbovljami in Celjem, D vzhodno od Celja ob meji s Hrvaško."),
        Q(POK, 2, """Slika 17 v barvni prilogi prikazuje pokrajine, kjer živijo zamejski Slovenci v Italiji. Imenujte pokrajino, ki je označena s črko A. Opišite demografsko posledico asimilacije za slovensko prebivalstvo v teh pokrajinah.

Pokrajina: ______
Opis: ______""",
          ["(1) Beneška Slovenija",
           "(1) ena od:", "• manj pripadnikov slovenske manjšine", "• manjša uporaba slovenskega jezika",
           "• mlajše generacije ne poznajo slovenskega jezika", "• manjše uveljavljanje narodnostnih pravic",
           "• manjša moč narodnostnih manjšin", "• izguba kulturne identitete"],
          slika="Slika 17 (barvna priloga): zemljevid obmejnega pasu v Italiji od Kanalske doline do Trsta z označenimi "
                "pokrajinami (Kanalska dolina, Rezija, Beneška Slovenija, Goriška, Tržaška). A je v hribovju "
                "severovzhodno od Vidma ob meji s Slovenijo."),
        Q(POK, 2, "Pojasnite, kako je vstop Slovenije v Evropsko unijo vplival na položaj zamejskih Slovencev.",
          ["(2) ena od:",
           "• Zaradi odprtja meja / prostega pretoka ljudi / blaga / kapitala / storitev se je zmanjšalo izseljevanje "
           "Slovencev iz obmejnih pokrajin / se je okrepilo sodelovanje z matično državo.",
           "• Ker je slovenščina postala eden od uradnih jezikov EU, se je zanimanje za učenje slovenščine povečalo / se "
           "je povečala uporaba slovenščine v javnih institucijah.",
           "• Zaradi večje veljave Slovenije v EU se je bilo lažje dogovarjati glede manjšinskih pravic."],
          dodatno=POJ2),
        Q(POK, 2, """K vsakemu mestu napišite eno črko ustreznega opisa.

A Na reki, ki teče skozi mesto, je zgrajena hidroelektrarna Vrhovo.
B Posledica nekoč razvite železarne je onesnažen zrak v mestu.
C Skozi mesto teče reka Mura.
D Najnovejša avtocestna povezava je pospešila gospodarski razvoj mesta.
E Mesto je bilo del industrijskega polmeseca.

Maribor: ______
Krško: ______
Murska Sobota: ______""",
          ["(2) Maribor: E; Krško: A; Murska Sobota: D"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka."),
        Q(POK, 2, "Pojasnite vpliv podnebja na prevladujočo rabo tal v pokrajini, ki jo prikazuje slika 18 v barvni "
                  "prilogi.",
          ["(2) ena od:",
           "• Zaradi lege v termalnem (toplem) pasu / manjše nevarnosti pozeb / manj megle prevladujejo vinogradi.",
           "• Višek padavin je poleti, ko je vinska trta v rastni dobi.",
           "• Jeseni je več sonca / manj padavin, kar je potrebno za zorenje grozdja."],
          dodatno=POJ2,
          slika="Slika 18 (barvna priloga): letalski posnetek gričevja z naseljem Jeruzalem; slemena in pobočja so v "
                "celoti pokrita z vinogradi v terasah, po slemenu vodi cesta."),
    ]),
]

RAZ2 = {
    1: "Iran je v najnižjem razredu umrljivosti (pod 6 ‰), ker ima mlado prebivalstvo. Evropa ima več starejših in "
       "nizko rodnost, zato vsako leto umre več ljudi na 1000 prebivalcev, čeprav je zdravstvo boljše.",
    2: "Priseljenci so večinoma mladi: povečajo rodnost in zmanjšajo umrljivost. Gospodarstvu dajejo delovno silo, "
       "zapolnijo prosta delovna mesta in prinašajo nove ideje.",
    3: "Število kmetov opisuje zaposlitvena (ekonomska) sestava, hindujci versko sestavo, nepismenost pa izobrazbeno "
       "sestavo.",
    4: "Srednja Amerika je vmes med Evropo (graf 3, vse faze že od 18. stoletja) in Afriko (graf 1, šele 2. faza): "
       "umrljivost je padla v 20. stoletju, rodnost pa pada pozneje – graf 2.",
    5: "Do leta 2050 bo v Sloveniji veliko več starejših in manj aktivnih. Država bo potrebovala več denarja za "
       "pokojnine, zdravstvo in domove za starejše, delovno dobo bo treba podaljšati, delovne sile pa bo "
       "primanjkovalo. Pojasni vzrok in posledico.",
    6: "Sinoptična karta kaže zračni tlak (izobare), fronte in ciklone oziroma anticiklone, ne pa temperature in "
       "padavin ali vlage.",
    7: "Kraj ima zelo veliko padavin vse leto z viškom jeseni – to so orografske padavine ob visoki gorski pregradi "
       "(npr. Julijske Alpe nad Posočjem).",
    8: "Maribor ima višek padavin poleti in več padavin kot Lendava, ki je bolj na vzhodu (A). V gorskem podnebju "
       "je vse leto hladneje kot drugod (B). Islandski ciklon nad Slovenijo prinese južne vetrove, toplo in deževno "
       "vreme; na jugozahodu pa je največ padavin jeseni, ne pozimi.",
    9: "Ob anticiklonu nad srednjo Evropo in ciklonu nad Sredozemljem hladen zrak odteka čez Dinaride proti morju – v "
       "Obsredozemski Sloveniji piha burja (slika 8: sončno in vetrovno). Za 2 točki pojasni razliko v tlaku in "
       "posledico.",
    10: "V kraških kotanjah se ponoči nabira hladen zrak, zato je na dnu hladneje kot višje: tam rastejo smreke in "
        "drugi iglavci, višje pa listavci – rastlinski (vegetacijski) obrat.",
    11: "Med kmetijskimi zemljišči imajo največ travniki in pašniki (57 %), njiv je 37 %, trajnih nasadov pa 6 %.",
    12: "Kmetijstvo najbolj omejuje relief (B), komasacija pa je zmanjšala razdrobljenost zemljišč (C). Na njivah "
        "prevladuje koruza, ne krompir, večina pridelave pa poteka na družinskih kmetijah.",
    13: "Ko kmetij ostane manj, se preostale povečajo, specializirajo in postanejo bolj ekonomične; zemljišča so manj "
        "razdrobljena, dohodki kmetov pa višji.",
    14: "Število ekoloških kmetij se je skoraj podvojilo. Manj škropiv in umetnih gnojil pomeni čistejšo vodo, prst in "
        "večjo biotsko pestrost; ekonomsko pa so pridelki dražji, donosi manjši, subvencije in dodana vrednost večje. "
        "Štirje opisi prinesejo 2 točki.",
    15: "Kmetijstvo ohranja poselitev in delovna mesta na podeželju, kulturno krajino (preprečuje zaraščanje) in "
        "omogoča dopolnilne dejavnosti, kot je turizem na kmetiji. Pojasni vpliv in posledico.",
    16: "Planota nad Vipavsko dolino je Nanos (1), višavje južno od Ljubljanskega barja je Krim (2).",
    17: "Gričevje z vinogradi in sadovnjaki je značilno za Belo krajino oziroma Dolenjsko na jugovzhodu (F ali G). "
        "Vrh z rušjem nad gozdno mejo je Snežnik (D).",
    18: "Na visokih dinarskih planotah so rjave pokarbonatne prsti, površinskih voda ni, ker voda ponikne. Na kraških "
        "poljih po dnu teče reka (ponikalnica), na naplavinah pa so nastale oglejene prsti.",
    19: "Dno kraških polj je ob visoki vodi poplavljeno, zato so naselja na robu polj, na nekoliko višjih, suhih "
        "legah, njive in travniki pa na dnu.",
    20: "Voda v krasu teče hitro po razpokah in se ne prečisti, zato se onesnaženje s površja (gnojnica, odpadki) hitro "
        "prenese v izvire. Zato je voda iz kraških izvirov lahko oporečna, čeprav je izdatna.",
    21: "Rogaška Slatina je vzhodno od Celja ob hrvaški meji (D), Sevnica ob Savi (A).",
    22: "A je Beneška Slovenija. Zaradi asimilacije je Slovencev vse manj, mladi slovensko ne znajo več, slovenska "
        "identiteta pa se izgublja.",
    23: "Z vstopom v EU in schengenski prostor so meje odprli, povezave z matico so se okrepile, slovenščina je postala "
        "uradni jezik EU, Slovenija pa je laže zagovarjala pravice manjšine. Pojasni spremembo in njen vpliv.",
    24: "Maribor je bil del industrijskega polmeseca (E). Na Savi pri Krškem in navzgor je hidroelektrarna Vrhovo (A). "
        "Murska Sobota se je hitreje razvila po zgraditvi pomurske avtoceste (D); Mura teče mimo, ne skozi mesto.",
    25: "Na sliki so vinogradi na slemenih Jeruzalema. Ležijo v termalnem pasu, kjer je topleje in manj megle ter "
        "pozeb, poletni dež pomaga rasti, sončna jesen pa zorenju grozdja.",
}
