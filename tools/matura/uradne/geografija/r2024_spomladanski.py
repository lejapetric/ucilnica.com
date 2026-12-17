# Geografija, spomladanski rok 2024 (M241-501-1-1, M241-501-1-2, navodila M241-501-1-3)
LETO = 2024
ROK = "spomladanski"
DATUM = "3. junij 2024"
RIC = {
    "pola1": "https://www.ric.si/mma/M241-501-1-1.pdf/2024100320222789/?m=1727979747",
    "pola2": "https://www.ric.si/mma/M241-501-1-2.pdf/2024100320222400/?m=1727979744",
    "ocenjevanje": "https://www.ric.si/mma/M241-501-1-3.pdf/2024100320222356/?m=1727979743",
}

POJ2 = "Za popolno pojasnitev 2 točki, za samo opis 1 točka."
POJ1 = "Za popolno pojasnitev 1 točka, za samo opis 0 točk."

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 1: Obča geografija – Regionalna geografija sveta in Evrope
# ---------------------------------------------------------------------------------------------------------------
POLA1 = [
    R("Obča", [
        Q(OBCA, 2, """S pomočjo slike 7 v barvni prilogi dopolnite trditvi.

Navpični prerez skozi prst od površja do matične podlage imenujemo ______.
Izprane snovi se kopičijo v horizontu, ki je na sliki 7 v barvni prilogi označen s črko ______.""",
          ["(1) profil", "(1) B"],
          slika="Slika 7 (barvna priloga): fotografija prereza prsti z merilom in označenimi horizonti od vrha navzdol: "
                "A (tanek temen), E (debel svetel), B (rjav) in R (kamnita podlaga)."),
        Q(OBCA, 2, """Obkrožite DA, če je trditev pravilna, ali NE, če je napačna.

Najpomembnejši dejavnik, ki vpliva na razporeditev naravnega rastlinstva na Zemlji, je podnebje. DA NE
Razporeditev višinskih rastlinskih pasov, ki se oblikujejo na gorskih območjih, je odvisna tudi od geografske širine. DA NE""",
          ["(1) DA", "(1) DA"]),
        Q(OBCA, 2, """K vsaki skupini naravnega rastlinstva, ki ju prikazujeta sliki 8 in 9 v barvni prilogi, napišite črko območja na sliki 10 v barvni prilogi, kjer ta skupina naravnega rastlinstva prevladuje. Med navedenimi črkami obkrožite tisto, ki na sliki 10 v barvni prilogi prikazuje pokrajino, kjer je bilo naravno rastlinstvo najbolj spremenjeno.

Črka območja rastlinstva na sliki 8: ______
Črka območja rastlinstva na sliki 9: ______
Naravno rastlinstvo je najbolj spremenjeno na območju, ki je na sliki 10 v barvni prilogi označeno s črko: C · D · F · G""",
          ["(2) slika 8: A; slika 9: D; najbolj spremenjeno: D"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve ali eno 1 točka.",
          slika="Slika 8 (barvna priloga): gost tropski deževni gozd z lianami. Slika 9: jesenski listnati gozd ob "
                "travniku. Slika 10: fizični zemljevid Evrope, Afrike in Azije s črkami: A v Kongovski kotlini, B v "
                "Sahelu, C v Sahari oziroma na Arabskem polotoku, D v Srednji Evropi, E v Srednji Aziji, F na severu "
                "Evrope (Skandinavija, Finska), G v Sibiriji in H na Pirenejskem polotoku."),
        Q(OBCA, 2, """Imenujte skupino prsti, ki prevladuje na območju, ki je na sliki 10 v barvni prilogi označeno s črko F, in opišite dve lastnosti te prsti, razen barve.

Skupina prsti: ______
Opis: ______""",
          ["(2) skupina prsti, ena od: podzol / siva sprana prst / prsti gorskih in hladnih območij",
           "lastnosti, dve od:", "• malo hranilnih snovi / organskih snovi / humusa / slabo rodovitne",
           "• zakisanost / kislost", "• vlažnost / mokrotnost", "• spranost", "• plitvost", "• ni zračna",
           "• slabo prepustna"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve ali eno 1 točka."),
        Q(OBCA, 2, """Pojasnite dva vpliva kmetijstva na degradacijo prsti.

1 ______
2 ______""",
          ["(2) dve od:",
           "• Z uporabo umetnih gnojil / fitofarmacevtskih sredstev / škropiv povzroča kemizacijo / zastrupljanje / "
           "onesnaževanje prsti.",
           "• Z neustreznimi oblikami obdelovanja na strmem reliefu / z odstranjevanjem rastlinske odeje povzroča "
           "erozijo / odnašanje vrhnje plasti prsti.",
           "• Zaradi dolgotrajnega namakanja povzroča zaslanjevanje prsti.",
           "• Zaradi uporabe mehanizacije / težkih strojev povzroča zbitost prsti.",
           "• Pretirana paša povzroča zbitost prsti / odstranjevanje rastlinske odeje / erozijo prsti.",
           "• Monokulturna / intenzivna pridelava povzroča enostransko izčrpavanje prsti.",
           "• Obdelovanje kmetijskih površin povzroča vetrno erozijo."],
          dodatno="Za dve pojasnitvi 2 točki, za eno pojasnitev ali dva opisa 1 točka."),
    ]),
    R("Svet 1", [
        Q(SVET, 2, """Na sliki 11 v barvni prilogi so s črkami A, B, C in D označena štiri območja v Aziji. Dopolnite povedi:

Podnebni dejavnik, ki je skupen območjema, označenima s črkama A in B, je ______.
Podnebni dejavnik, ki odločilno vpliva na razlike v podnebju med območjema, ki sta označeni s črkama C in D, je ______.""",
          ["(1) A in B, ena od: bližina morja / lega ob morju / lega ob obali / oddaljenost od morja / razporeditev "
           "kopnega in morja / kontinentalnost / celinskost",
           "(1) C in D, ena od: relief (izoblikovanost površja / orografska ovira / pregrada) / nadmorska višina"],
          slika="Slika 11 (barvna priloga): fizični zemljevid Azije. A je na obali Severnega ledenega morja v zahodni "
                "Sibiriji, B ob tihooceanski obali na Daljnem vzhodu, C na Tibetanski planoti severno od Himalaje in D "
                "južno od Himalaje v Gangeškem nižavju."),
        Q(SVET, 2, """Pri vsaki trditvi napišite DA, če je trditev pravilna, in NE, če je napačna.

______ Zahodni vetrovi, ki prinašajo vremenske fronte, v Afriki odločilno vplivajo na rast in uspevanje tropskega deževnega gozda.
______ Podnebja polarnih območij in podnebja gorskih območij v Severni Ameriki so lahko podobno hladna, vendar pa gorska podnebja prejmejo več padavin.""",
          ["(1) NE", "(1) DA"]),
        Q(SVET, 2, """S pomočjo slike 12 v barvni prilogi obkrožite območje ZDA, ki ima največjo spremembo v količini padavin v smeri od obalnih delov proti notranjosti. Opišite en vzrok za manjšo količino padavin v zahodni polovici ZDA (z izjemo obalnih delov) v primerjavi z vzhodno polovico.

severozahodni del · severovzhodni del · jugozahodni del · jugovzhodni del
Opis: ______""",
          ["(1) severozahodni del ZDA",
           "(1) ena od:", "• gorska / orografska pregrada", "• visok relief", "• zavetrna lega / stran gora",
           "• spuščanje zraka", "• padavinska senca", "• manjši vpliv morja …"],
          dodatno="Pravilne so tudi rešitve, ki opisujejo vzrok za večjo namočenost vzhodne polovice.",
          slika="Slika 12 (barvna priloga): zemljevid povprečne letne količine padavin v ZDA 1961–1990 (od pod 127 mm "
                "do nad 4572 mm). Na severozahodni obali je zelo veliko padavin, takoj v notranjosti za gorami pa zelo "
                "malo; na jugozahodu so puščave; vzhodna polovica je enakomerno vlažna (zeleno)."),
        Q(SVET, 2, "S pomočjo klimograma na sliki 1, ki prikazuje podnebje velemesta v Indiji, pojasnite vzrok za "
                   "spreminjanje kakovosti zraka v tem mestu v letu 2016, ki ga prikazuje slika 2.",
          ["(2) ena od:",
           "• Zaradi pogostih padavin / močnejših vetrov je ozračje poleti / v času poletnega monsuna manj "
           "onesnaženo.",
           "• Zaradi šibkih vetrov / manjše količine padavin / nižjih temperatur / temperaturne inverzije pozimi / v "
           "času zimskega monsuna je ozračje bolj onesnaženo.",
           "• Poletni monsun premeša / izpere ozračje, zato je ozračje manj onesnaženo.",
           "• Zaradi večje porabe toplote / manjše količine padavin je ozračje pozimi bolj onesnaženo.",
           "• Manjša poraba toplote / požiganje biomase v času zimskega monsuna / večja premešanost ozračja poleti "
           "prinese čistejši / manj onesnažen zrak. …"],
          dodatno=POJ2,
          slika="Slika 1: klimogram New Delhija: temperatura od okoli 14 °C januarja do okoli 33 °C maja in junija; "
                "padavine skoraj samo julija in avgusta (okoli 200 mm), druge mesece le nekaj mm. Slika 2: graf "
                "povprečne mesečne koncentracije delcev PM2,5 v letu 2016: januarja in novembra okoli 250–280 µg/m³, "
                "julija do septembra okoli 30–50 µg/m³."),
        Q(SVET, 2, "Pojasnite, kako lahko podnebne spremembe vplivajo na spremembo površine nekaterih držav.",
          ["(2) ena od:",
           "• Zaradi dviga morske gladine morje lahko preplavi dele otoških držav / dele držav ob morju.",
           "• Vojne zaradi podnebnih sprememb lahko povzročijo povečanje / zmanjšanje površine posameznih držav.",
           "• Zaradi taljenja ledu polarnih območij se lahko odkrije novo kopno, s čimer se lahko poveča površina "
           "nekaterih držav. …"],
          dodatno=POJ2),
    ]),
    R("Svet 2", [
        Q(SVET, 2, """Imenujte obliko kmetijstva glede na vloženo delo, ki je prikazana na sliki 13 v barvni prilogi, in opišite dve spremembi v pridelavi prikazane kulturne rastline, ki sta posledica zelene revolucije.

Oblika kmetijstva glede na vloženo delo: ______
Opis: 1 ______ 2 ______""",
          ["(1) intenzivno (poljedelstvo / kmetijstvo)",
           "(1) dve od:", "• povečanje riževih površin", "• dodatna žetev riža / več letin",
           "• nove / odporne / visokorodne / gensko spremenjene vrste riža",
           "• več namakalnih / obdelovalnih površin / melioracije", "• večji hektarski donos",
           "• degradacija / večja kemizacija / uporaba škropiv / gnojil", "• združevanje posesti",
           "• uporaba mehanizacije"],
          dodatno="Za dve pravilni rešitvi pri opisu 1 točka, za eno 0 točk.",
          slika="Slika 13 (barvna priloga): fotografija terasastih riževih polj na pobočju, obdanih s palmami."),
        Q(SVET, 2, """Opišite dva negativna vpliva plantažnega kmetijstva v Afriki.

1 ______
2 ______""",
          ["(2) dve od:", "• izkoriščanje delovne sile / nizke plače", "• večanje socialnih razlik / neenakosti",
           "• plantažne kulture nadomestijo gojenje tradicionalnih / prehranskih kultur",
           "• lokalno prebivalstvo mora hrano uvažati", "• tržno / izvozno usmerjeno",
           "• dobiček gre v druge države / na druge celine / značilno je tuje lastništvo",
           "• nevarnost odvisnosti od ene plantažne kulture / monokulture / gibanja cen na svetovnem trgu / "
           "podnebnih sprememb",
           "• hitrejše širjenje bolezni / škodljivcev", "• krčenje naravnega rastlinstva / (tropskega deževnega) gozda",
           "• zmanjšanje biotske pestrosti", "• pritisk na vodne vire / velika poraba vode",
           "• degradacija / kemizacija / uporaba pesticidov / škropiv / gnojil / izčrpavanje / zaslanjevanje / "
           "erozija prsti …"]),
        Q(SVET, 2, "Obkrožite črki pred trditvama, ki opisujeta značilnosti kmetijstva v Braziliji.",
          ["(1) B", "(1) C"],
          izbire=["Največji nasadi kave so zaradi primernega podnebja nastali s prihodom Portugalcev na severozahodu "
                  "države.",
                  "S požiganjem amazonskega gozda nastajajo velikanska kmetijska posestva s prevladujočo ekstenzivno "
                  "pašno živinorejo.",
                  "Evropski načini kmetovanja so se z evropskimi priseljenci najbolj razvili na jugu Brazilije.",
                  "V osrednjem delu je zaradi potrošnje v glavnem mestu nastalo veliko plantaž s pomarančami."]),
        Q(SVET, 2, "Pojasnite vpliv naravnega rastlinstva na prevladujočo obliko kmetijstva v Avstraliji na območju, ki "
                   "je na sliki 3 označeno s črko A.",
          ["(2) Zaradi savanskega rastlinstva / območij, poraslih s travo / višje / gostejše trave je za to območje "
           "značilno/-a ekstenzivno kmetijstvo / pašna / ekstenzivna živinoreja / ekstenzivna govedoreja."],
          dodatno=POJ2,
          slika="Slika 3: obris Avstralije s črko A v severnem delu celine (Severni teritorij)."),
        Q(SVET, 2, "Pojasnite vzrok za nastanek prevladujočega tradicionalnega kmetijskega pasu v severovzhodnem delu "
                   "ZDA.",
          ["(2) ena od:",
           "• Zaradi potreb po oskrbi velikih mest z mlekom in mlečnimi izdelki / velikega trga je nastal mlečni pas "
           "/ pas mlečne živinoreje / intenzivne / hlevske živinoreje.",
           "• Zaradi mokrotnih / vlažnih / kislih prsti je kmetijstvo usmerjeno v mlečno živinorejo / manj usmerjeno "
           "v poljedelstvo.",
           "• Zaradi večje vlažnosti / kontinentalnega vlažnega podnebja je kmetijstvo usmerjeno v mlečno "
           "živinorejo."],
          dodatno=POJ2),
    ]),
    R("Evropa 1", [
        Q(EVR, 2, """Imenujte vrsto naravnih jezer po nastanku, ki jih najdemo na območju, ki je na sliki 4 v nalogi 19 označeno s črko A, in površine na Nizozemskem, ki so jih pridobili z osuševanjem morja.

Vrsta jezer po nastanku: ______
Površine na Nizozemskem: ______""",
          ["(1) ledeniška (jezera) / ledeniška akumulacijska (jezera)", "(1) polderji"],
          slika="Slika 4 (pri nalogi 19): zemljevid Evrope s tortnimi diagrami deleža hidroenergije v proizvodnji "
                "elektrike po državah in senčenjem pomembnejših območij pridobivanja hidroenergije; črka A je na "
                "Finskem."),
        Q(EVR, 2, "Med naštetimi rekami obkrožite dve, ki se izlivata v Severno morje.\n\nLoara · Temza · Rona · "
                  "Donava · Visla · Ren",
          ["(1) Temza", "(1) Ren"]),
        Q(EVR, 2, """Opišite en naravnogeografski in en družbenogeografski vzrok za veliko onesnaženost Sredozemskega morja.

Naravnogeografski vzrok: ______
Družbenogeografski vzrok: ______""",
          ["(1) ena od:", "• zaprtost morja", "• slaba samočistilna sposobnost",
           "• majhna izmenjava vode z (Atlantskim) oceanom", "• šibki (morski) tokovi",
           "(1) ena od:", "• ladijski / vodni / morski / pomorski promet / ladijske nesreče / balastna voda",
           "• pritok onesnaženih rek", "• intenzivno kmetijstvo v zaledju", "• gosta poselitev na obalah / litoralizacija",
           "• neurejene komunalne odplake", "• industrija na obalah", "• črpanje / izlivi nafte",
           "• veliko turistov / (množični) turizem …"]),
        Q(EVR, 2, "S pomočjo slike 4 vzročno-posledično pojasnite hidrološki razlog za razliko v deležu hidroenergije v "
                  "energetski oskrbi Norveške in Švedske.",
          ["(2) ena od:",
           "• Norveška ima višji odstotek hidroenergije zaradi bolj vodnatih rek / večjega pretoka / večjega strmca "
           "rek / večje hitrosti / moči rek.",
           "• Švedska ima nižji odstotek hidroenergije zaradi manj vodnatih rek / manjšega pretoka / manjšega strmca "
           "/ počasnejšega toka."],
          dodatno=POJ2,
          slika="Slika 4: zemljevid Evrope s tortnimi diagrami deleža hidroenergije: Norveška ima skoraj vso elektriko "
                "iz hidroenergije, Švedska približno polovico."),
        Q(EVR, 2, "S pomočjo slike 14 v barvni prilogi pojasnite spremembo kislosti jezer na Norveškem med letoma 1990 "
                  "in 2017.",
          ["(2) ena od:",
           "• Vrednost pH jezer se je med letoma 1990 in 2017 zvišala / jezera so manj kisla / bolj nevtralna zaradi "
           "opuščanja / zapiranja težke industrije na Norveškem / v Zahodni / Srednji Evropi / zmanjšanja izpustov SO₂.",
           "• Vrednost pH jezer se je zvišala / jezera so manj kisla / bolj nevtralna zaradi apnjenja jezer.",
           "• Zaradi manjše kislosti padavin / manjše onesnaženosti zraka se je pH jezer zvišal / jezera so manj "
           "kisla / bolj nevtralna.",
           "• Zaradi mednarodnih ekoloških prizadevanj Norvežanov se je kislost jezer zmanjšala / so jezera manj "
           "kisla / se je vrednost pH zvišala."],
          dodatno=POJ2,
          slika="Slika 14 (barvna priloga): trije zemljevidi Norveške (1990, 2003, 2017) z jezeri, obarvanimi po pH "
                "(pod 5,0; 5,0–5,5; 5,5 in več). Leta 1990 je na jugu veliko jezer s pH pod 5,0, do leta 2017 jih je "
                "večina s pH 5,5 in več."),
    ]),
    R("Evropa 2", [
        Q(EVR, 1, "Obkrožite črko pred ustreznim naslovom za sliko 5.",
          ["(1) C"],
          izbire=["Delež obdelovalnih površin v državah Evrope.", "Delež industrije v BDP evropskih držav.",
                  "Stopnja urbanizacije v evropskih državah.", "Odstotek verujočih v državah v Evropi."],
          slika="Slika 5: zemljevid evropskih držav z vpisanimi odstotki: npr. Belgija 98 %, Nizozemska 91 %, Velika "
                "Britanija 83 %, Francija 80 %, Španija 80 %, Nemčija 77 %, Italija 70 %, Poljska 60 %, Slovenija 54 %, "
                "Bosna in Hercegovina 49 %."),
        Q(EVR, 1, "Imenujte glavno mesto države, ki ima na sliki 5 v nalogi 21 vpisan najvišji odstotek.",
          ["(1) Bruselj / Brussel / Bruxelles"]),
        Q(EVR, 2, """Obkrožite evropsko državo z najvišjim naravnim prirastkom in opišite dva družbenogeografska vzroka zanj.

Irska · Srbija · Albanija
Opis: 1 ______ 2 ______""",
          ["(1) ena od: Albanija / Irska",
           "(1) Albanija, družbenogeografski vzrok, dve od:", "• prevladujoča (muslimanska) vera / islam",
           "• slabša gospodarska razvitost / nizek življenjski standard", "• vpliv tradicije / kulture",
           "• nizka stopnja izobrazbe", "• ni načrtovanja družine", "• večji delež mladega prebivalstva",
           "• večji delež kmečkega prebivalstva",
           "Irska, družbenogeografski vzrok, dve od:", "• več mladega prebivalstva", "• priseljevanje (mladih)",
           "• hitra gospodarska rast / možnost zaposlitve", "• finančne vzpodbude za mlade družine",
           "• vpliv tradicije / kulture", "• vpliv vere", "• nižja stopnja smrtnosti"],
          dodatno="Za dve rešitvi pri opisu 1 točka, za eno 0 točk."),
        Q(EVR, 3, """Na območjih, ki sta na sliki 6 označeni s črkama A in B, sta za doseganje političnih ciljev delovali ilegalni organizaciji. Opišite glavni cilj posamezne organizacije ter opišite podoben skrajni način, s katerim sta organizaciji opozarjali na svoje zahteve.

Cilj organizacije na območju, označenem s črko A: ______
Cilj organizacije na območju, označenem s črko B: ______
Podobnost v načinu opozarjanja na zahteve organizacije: ______""",
          ["(1) območje A, ena od: priključitev k Irski / k Republiki Irski / združitev z Irsko / odcepitev od "
           "Združenega kraljestva / Velike Britanije",
           "(1) območje B, ena od: avtonomija / večja stopnja avtonomije / osamosvojitev / neodvisnost / samostojnost "
           "/ odcepitev (od Španije) / nastanek nove države (Baskije)",
           "(1) ena od: terorizem / teroristični napadi / bombni napadi / atentati / atentati na politike / nasilje / "
           "protesti"],
          slika="Slika 6: obrisi zahodne Evrope; A je na Severnem Irskem, B na severu Španije ob Biskajskem zalivu "
                "(Baskija)."),
        Q(EVR, 3, """V enem izmed stolpcev so nekateri podatki o prebivalstvu leta 1990 za Vzhodno Nemčijo, v drugem stolpcu pa so podatki za Zahodno Nemčijo. Opišite razliko v politični ureditvi med Vzhodno in Zahodno Nemčijo pred združitvijo ter z opisom vzroka in posledice pojasnite razliko med Vzhodno in Zahodno Nemčijo leta 1990 v deležu verujočih ali deležu fizičnih delavcev.

1. stolpec | 2. stolpec
2 % javnih uslužbencev | 8 % javnih uslužbencev
42 % fizičnih delavcev | 35 % fizičnih delavcev
25 % protestantov | 43 % protestantov
6 % katolikov | 40 % katolikov

Opis: ______
Pojasnitev: ______""",
          ["(1) ena od:", "• V Vzhodni Nemčiji je bil socializem / komunizem.",
           "• V Vzhodni Nemčiji je bil enostrankarski sistem.", "• V Vzhodni Nemčiji je bila nižja stopnja demokracije.",
           "(2) fizični delavci, ena od:",
           "• V Vzhodni Nemčiji je prevladovala težka industrija, zato je večji delež fizičnih delavcev.",
           "• Industrija v Zahodni Nemčiji je bila tehnološko bolj razvita, zato je bilo manj fizičnih delavcev / več "
           "višje izobražene delovne sile. …",
           "verujoči, ena od:",
           "• V socializmu je bila cerkev zapostavljena, zato je v Vzhodni Nemčiji manjši delež verujočih.",
           "• Položaj cerkve v Zahodni Nemčiji je bil močnejši, zato je tam delež vernikov večji.",
           "• Zaradi slabšega položaja cerkve je bil delež vernikov v Vzhodni Nemčiji manjši."],
          dodatno="Pri opisu so pravilne tudi rešitve, ki opisujejo značilnosti družbene ureditve v Zahodni Nemčiji. "
                  "Za popolno pojasnitev 2 točki, za samo opis 1 točka."),
    ]),
]

RAZ1 = {
    1: "Navpični prerez prsti od površja do matične podlage je profil prsti. Snovi, ki jih voda izpere iz zgornjih "
       "horizontov (E), se kopičijo v horizontu B.",
    2: "Podnebje (toplota in padavine) najbolj določa, kje raste katero rastlinstvo. Višinski pasovi so odvisni tudi "
       "od geografske širine: bliže ekvatorju je npr. gozdna meja višje kot v polarnih širinah.",
    3: "Slika 8 je tropski deževni gozd (A, Kongovska kotlina), slika 9 listnati gozd (D, Srednja Evropa). Najbolj je "
       "naravno rastlinstvo spremenjeno v gosto poseljeni Srednji Evropi (D), kjer so gozdove v veliki meri "
       "izkrčili za polja in naselja.",
    4: "F je na severu Evrope v pasu tajge, kjer prevladujejo podzoli (sive sprane prsti). Hladno in vlažno podnebje "
       "povzroča izpiranje, zato so kisle, revne s hranili in humusom, plitve in mokrotne.",
    5: "Kmetijstvo degradira prst z gnojili in škropivi (kemizacija), z erozijo na strmih ali golih tleh, z "
       "zaslanjevanjem ob namakanju, z zbijanjem s težkimi stroji in z izčrpavanjem ob monokulturah. Vsakemu "
       "vplivu dodaj vzrok.",
    6: "A (ob Severnem ledenem morju) in B (ob Tihem oceanu) imata skupno lego ob morju. Med C (Tibet) in D "
       "(Gangeško nižavje) je odločilen relief: Himalaja je pregrada in Tibet je zelo visoko, zato je tam mrzlo in "
       "suho, južno od gora pa vroče in monsunsko vlažno.",
    7: "Tropski deževni gozd v Afriki je odvisen od dviganja vročega zraka ob ekvatorju (konvekcijski dež), ne od "
       "zahodnih vetrov s frontami (NE). Gorska podnebja so lahko enako hladna kot polarna, vendar zaradi "
       "orografskih padavin prejmejo več padavin (DA).",
    8: "Na severozahodu ZDA je ob obali zelo mokro, takoj za Kaskadnim gorovjem pa suho – sprememba je največja. "
       "Zahodna notranjost je v padavinski senci gora (zahodni vetrovi s Tihega oceana izgubijo vlago na privetrni "
       "strani), zato je tam manj padavin kot na vzhodu.",
    9: "Delhi ima poleti (julij–september) monsunsko deževje, ki izpira prah in delce, zato je zrak čistejši. Pozimi "
       "ni padavin, vetrovi so šibki, pogost je temperaturni obrat, poleg tega kurijo in požigajo ostanke na poljih, "
       "zato je onesnaženje največje. Poveži vremenske razmere z onesnaženostjo.",
    10: "Zaradi dviga morske gladine bi morje lahko preplavilo nizke otoške države (npr. Maldivi, Tuvalu) in obalne "
        "nižine, zato bi se njihova površina zmanjšala. Pojasni vzrok in posledico.",
    11: "Terasasta riževa polja z veliko ročnega dela so intenzivno poljedelstvo. Zelena revolucija je prinesla "
        "visokorodne sorte riža, namakanje, umetna gnojila in več letin na leto, zato so donosi zrasli.",
    12: "Plantaže so v tuji lasti in usmerjene v izvoz: domačini delajo za nizke plače, namesto hrane gojijo "
        "izvozne kulture, države so odvisne od cen ene kulture, gozd se krči, prst pa izčrpava. Dva vpliva prineseta "
        "2 točki.",
    13: "B: v Amazoniji požigajo gozd za velike pašne farme. C: na jugu Brazilije so evropski priseljenci (Nemci, "
        "Italijani) razvili evropsko kmetijstvo. A je napačna, ker so nasadi kave na jugovzhodu (São Paulo, Minas "
        "Gerais), D pa, ker plantaže pomaranč niso povezane z Brasílio.",
    14: "Na severu Avstralije je savana s travo in redkim drevjem, ki je primerna za pašo, ne za poljedelstvo. Zato "
        "prevladuje ekstenzivna pašna živinoreja (govedoreja) na velikih posestvih.",
    15: "Na severovzhodu ZDA je mlečni pas: velika mesta potrebujejo vsak dan sveže mleko, vlažno podnebje in kisle "
        "prsti pa so bolj primerne za travnike kot za njive. Pojasni vzrok in posledico.",
    16: "Na Finskem je na tisoče ledeniških jezer, ki so nastala v kotanjah, izdolbenih in zajezenih z morenami "
        "pleistocenskega ledenega pokrova. Z morja osušene površine na Nizozemskem so polderji.",
    17: "V Severno morje se izlivata Temza in Ren. Loara se izliva v Atlantski ocean (Biskajski zaliv), Rona v "
        "Sredozemsko morje, Donava v Črno morje, Visla pa v Baltsko morje.",
    18: "Sredozemsko morje je skoraj zaprto, z oceanom se povezuje le skozi Gibraltar, zato se voda počasi izmenjuje "
        "(naravni vzrok). Onesnažujejo ga ladijski promet, turizem, gosta poselitev in industrija ob obalah ter "
        "onesnažene reke (družbeni vzrok).",
    19: "Norveška ima strme gore in obilne padavine, zato so njene reke vodnate in imajo velik padec – skoraj vsa "
        "elektrika je iz hidroenergije. Švedska je nižja, reke tečejo počasneje in imajo manjši padec, zato je "
        "delež manjši. Poveži lastnost rek z deležem.",
    20: "Leta 1990 je bilo na jugu Norveške veliko kislih jezer (pH pod 5) zaradi kislega dežja, ki ga je prinašal "
        "veter iz industrijske Evrope. Ker so izpuste SO₂ zmanjšali in jezera apnili, je pH zrasel in jezera so "
        "manj kisla.",
    21: "Visoki odstotki v Beneluksu in Veliki Britaniji ter nižji na Balkanu in v Sloveniji ustrezajo deležu "
        "mestnega prebivalstva, torej stopnji urbanizacije.",
    22: "Najvišji odstotek (98 %) ima Belgija, njeno glavno mesto je Bruselj.",
    23: "Najvišji naravni prirastek med naštetimi ima Albanija (ključ priznava tudi Irsko). V Albaniji so vzroki "
        "islamska tradicija, kmečko in mlado prebivalstvo ter nizka izobrazba; na Irskem katoliška tradicija, "
        "priseljevanje mladih in spodbude za družine. Dva vzroka prineseta točko.",
    24: "A je Severna Irska: IRA se je borila za odcepitev od Združenega kraljestva in združitev z Irsko. B je "
        "Baskija: ETA se je borila za neodvisnost Baskije od Španije. Obe sta uporabljali terorizem (bombne napade, "
        "atentate).",
    25: "Vzhodna Nemčija je bila socialistična enostrankarska država, Zahodna pa demokratična. V socializmu so "
        "cerkev zapostavljali, zato je bilo na vzhodu manj vernih (prvi stolpec), poleg tega je bila tam težka "
        "industrija, zato več fizičnih delavcev. Pojasnitev potrebuje vzrok in posledico.",
}

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 2: Obča geografija – Geografija Slovenije
# ---------------------------------------------------------------------------------------------------------------
POLA2 = [
    R("Obča", [
        Q(OBCA, 2, """V ustrezna polja v križanki vpišite vrsto turizma, ki jo prikazujeta sliki 6 in 7 v barvni prilogi.

Navpično 1: slika 6
Vodoravno 2: slika 7""",
          ["(1) 1: zdraviliški / zdravstveni", "(1) 2: verski"],
          slika="Slika 6 (barvna priloga): ljudje telovadijo v termalnem bazenu v zdravilišču. Slika 7: množica "
                "romarjev pred mošejo z minareti (Meka)."),
        Q(OBCA, 2, """Zaradi dohodka iz turizma se gospodarstvo hitreje razvija. Opišite še eno pozitivno posledico turizma na gospodarstvo in eno negativno posledico, ki jo, poleg onesnaževanja, turizem povzroča okolju.

Pozitivna posledica (gospodarstvo): ______
Negativna posledica (okolje): ______""",
          ["(1) pozitivna posledica (gospodarstvo), ena od:", "• zaposlovanje / delovna mesta",
           "• razvoj drugih dejavnosti", "• razvoj kmetijstva / industrije / gradbeništva / prometa / storitev",
           "• razvoj infrastrukture / gradnja prometnic", "• dvig BDP",
           "(1) negativna posledica (okolje), ena od:",
           "• uničevanje kmetijskih površin / zelenih površin / gozda / degradacija prsti", "• velika poraba pitne vode",
           "• velika količina odpadkov / povečan hrup", "• večja pozidanost površin / »betonska džungla«",
           "• manjša biotska pestrost / vnos tujerodnih invazivnih vrst"]),
        Q(OBCA, 2, """Pred vsako trditvijo napišite, ali se nanaša na železniški, cestni ali vodni promet.

______ Zaradi dviga osebnega standarda v manj razvitih državah so se povečali negativni učinki na okolje.
______ V razvitih državah (predvsem na Japonskem in v Franciji) so ga začeli uvajati oziroma posodabljati za premagovanje večjih razdalj za potnike.
______ Za okolje je problematičen predvsem zaradi širjenja tujerodnih in invazivnih rastlinskih vrst po svetu.""",
          ["(2) cestni; železniški; vodni"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka."),
        Q(OBCA, 2, "Pojasnite vpliv cestne infrastrukture na suburbanizacijo.",
          ["(2) ena od:",
           "• Dobra cestna povezava pospešuje suburbanizacijo.",
           "• Dobra cestna povezava med mestom in okolico pospešuje nastanek / širjenje suburbaniziranih naselij / "
           "selitev prebivalcev v okolico mest.",
           "• Zgraditev novih / kakovostnejših / gostejših prometnih povezav v okolici mest omogoča hitrejše dnevne "
           "migracije med mestom in suburbaniziranim območjem, kar spodbuja suburbanizacijo.",
           "• Ob novih prometnicah se nameščajo nova nakupovalna središča / stanovanjske soseske / proizvodne "
           "dejavnosti, kar pospešuje suburbanizacijo.",
           "• Cestni promet zmanjšuje kakovost življenja v mestu (hrup / onesnažen zrak / prometni zastoji / "
           "pozidane površine), zato se prebivalci selijo v okolico mesta.",
           "• Slaba cestna povezava ovira / upočasnjuje suburbanizacijo."],
          dodatno=POJ2),
        Q(OBCA, 2, """S slike 8 v barvni prilogi, ki prikazuje delež urbanega prebivalstva po svetu, izpišite delež urbanega prebivalstva v Saudovi Arabiji in pojasnite vzrok za razliko v deležu urbanega prebivalstva med Saudovo Arabijo in Indijo.

Delež urbanega prebivalstva v Saudovi Arabiji: ______
Pojasnitev: ______""",
          ["(1) nad 80 %",
           "(1) ena od:",
           "• Večina prebivalstva v Saudovi Arabiji je zaposlena v sekundarnem / terciarnem (kvartarnem) sektorju / "
           "država je gospodarsko bolj razvita, zato je tam več urbanega prebivalstva.",
           "• V Saudovi Arabiji so slabši pogoji za kmetijstvo, zato večina prebivalstva živi v mestih.",
           "• Večina prebivalstva v Indiji se ukvarja s poljedelstvom / kmetijstvom, zato je delež urbanega "
           "prebivalstva v Indiji manjši.",
           "• Indija ima boljše naravne danosti za kmetijstvo / poljedelstvo, zato večina prebivalstva živi na "
           "podeželju.",
           "• V Indiji je slabše razvit sekundarni / terciarni (kvartarni) sektor / gospodarstvo, zato večina ljudi "
           "še vedno živi na podeželju."],
          dodatno=POJ1,
          slika="Slika 8 (barvna priloga): zemljevid sveta z deležem urbanega prebivalstva po državah (0–20 %, 20–40 %, "
                "40–60 %, 60–80 %, nad 80 %) in največjimi mesti. Saudova Arabija je v razredu nad 80 %, Indija v "
                "razredu 20–40 %."),
    ]),
    R("Slovenija 1", [
        Q(SLO, 2, """Obkrožite veliko slovensko pokrajinsko enoto (makroregijo), v kateri je največ melišč, in kamnino, ki je najbolj zastopana v grušču teh melišč.

VELIKA SLOVENSKA POKRAJINSKA ENOTA: Predalpske pokrajine · Dinarskokraške pokrajine · Alpske pokrajine · Obpanonske pokrajine
KAMNINA: dolomit · granodiorit · apnenec · lapor""",
          ["(1) Alpske pokrajine", "(1) apnenec"]),
        Q(SLO, 3, """S pomočjo slike 1 dopolnite povedi.

Pojav, prikazan na sliki 9 v barvni prilogi, je najpogostejši v pokrajini, ki je na sliki 1 označena s črko ______.
Na območju, ki je na sliki 1 označeno s črko B, glede na nastanek prevladuje ______ tip reliefa.
Mezozojske kamnine gradijo območji, ki sta na sliki 1 označeni s črkama ______ in ______.""",
          ["(1) D", "(1) kraški", "(1) B in C / C in B"],
          dodatno="Pri zadnji povedi za dve pravilni rešitvi 1 točka, za eno 0 točk.",
          slika="Slika 1: senčen reliefni zemljevid Slovenije s črkami: A v osrednji Sloveniji (Polhograjsko oziroma "
                "Škofjeloško hribovje), B na Krasu, C na Dolenjskem oziroma Kočevskem in D na severovzhodu (Slovenske "
                "gorice). Slika 9 (barvna priloga): fotografija zemeljskega plazu na travnatem pobočju z drevesi."),
        Q(SLO, 2, """Visoke dinarske planote celinske Slovenije so redko poseljene. Imenujte reliefno obliko v tej pokrajini, kjer je poselitev najgostejša, in pojasnite vzrok za gostejšo poselitev.

Reliefna oblika: ______
Pojasnitev: ______""",
          ["(1) ena od: kraško polje / podolje",
           "(1) ena od:", "• Uravnan relief omogoča cenejšo gradnjo / poljedelstvo / kmetovanje.",
           "• Zaradi bolj položnega reliefa je prst debelejša.",
           "• Zaradi nižje nadmorske višine pride voda na površje / je lažja oskrba z vodo.",
           "• Uravnano / nižje površje omogoča boljše prometne povezave."],
          dodatno=POJ1),
        Q(SLO, 3, """Izmed treh napisanih višinskih pasov v Sloveniji obkrožite tistega, v katerem je največ površja, ki je na sliki 10 v barvni prilogi prikazano z rumeno barvo, ter pojasnite, kako je relief v teh pokrajinah vplival na kmetijstvo.

NADMORSKA VIŠINA: od 100 m do 300 m · od 301 m do 500 m · od 501 m do 700 m
Pojasnitev: ______""",
          ["(1) od 301 m do 500 m",
           "(2) ena od:", "• Zaradi gričevja se je razvilo vinogradništvo / sadjarstvo.",
           "• Položnejša pobočja so omogočila razvoj vinogradništva / sadjarstva.",
           "• Veliko prisojnih pobočij omogoča pridelovanje vinske trte in sadja.",
           "• Položnejša pobočja omogočajo poljedelstvo.",
           "• Zaradi lege v termalnem pasu so manj pogoste pozebe …"],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 2 točki, za samo opis 1 točka.",
          slika="Slika 10 (barvna priloga): geološka karta Slovenije v barvah. Rumena barva (terciarne kamnine) "
                "prevladuje v gričevjih severovzhodne Slovenije (Slovenske gorice, Haloze, Goričko) ter v Brdih in "
                "Slovenski Istri; zelena in modra (mezozojske kamnine) prekrivata Alpe in Dinarski kras."),
    ]),
    R("Slovenija 2", [
        Q(SLO, 2, "Med naštetimi kraji obkrožite tri kraje z rudarsko tradicijo.\n\nVipava · Trbovlje · Trebnje · "
                  "Idrija · Velenje",
          ["(2) Trbovlje; Idrija; Velenje"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka."),
        Q(SLO, 2, """Na sliki 2 v ustrezen okvirček vpišite črko posameznega energetskega objekta.

A hidroelektrarna Fala
B jedrska elektrarna Krško
C hidroelektrarna Doblar""",
          ["(2) A v okvirčku ob Dravi pri Mariboru; B v okvirčku ob Savi na jugovzhodu; C v okvirčku ob Soči na zahodu"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka.",
          slika="Slika 2: nemi zemljevid Slovenije z rekami in šestimi praznimi okvirčki ob rekah na severu, zahodu, "
                "v osrednjem delu in na jugovzhodu."),
        Q(SLO, 2, """Imenujte dva razmestitvena dejavnika, ki sta poleg razpoložljive energije in prometne dostopnosti vplivala na razvoj industrije v Velenjski kotlini.

1 ______
2 ______""",
          ["(2) dve od:", "• surovine", "• bližina trga / tržišče", "• delovna sila", "• podpora državne politike",
           "• politika policentričnega razvoja …"]),
        Q(SLO, 2, """Ena večjih industrijskih pridobitev v Sloveniji po letu 2015 je nova lakirnica avstrijsko-kanadskega proizvajalca Magna, ki so jo postavili v Hočah na Dravsko-Ptujskem polju. Opišite eno prednost in eno slabost te lokacije za lakirnico.

Prednost: ______
Slabost: ______""",
          ["(1) prednost, ena od:", "• bližina meje z Avstrijo / večjih mest", "• prometna dostopnost",
           "• bližina avtoceste / železnice / letališča", "• uravnan relief", "• tradicija",
           "• (razpoložljiva) delovna sila", "• stimulativno / podporno lokalno politično okolje …",
           "(1) slabost, ena od:", "• uničenje kmetijskih zemljišč / degradacija prsti",
           "• treba je bilo krčiti gozd / posekati drevesa", "• obrat leži na vodonosniku",
           "• ogroženo je delovanje lokalnih lakirnic", "• ogrožena je podtalnica …"]),
        Q(SLO, 2, "Termoelektrarna Šoštanj je ob zadnji prenovi (gradnja bloka 6) veliko sredstev vložila tudi v "
                  "zmanjšanje negativnih okoljskih vplivov. Pojasnite, zakaj ji kljub vloženim sredstvom po letu 2030 "
                  "grozi zaprtje.",
          ["(2) ena od:",
           "• Uporaba fosilnih goriv povzroča izpuste toplogrednih plinov / onesnažuje zrak.",
           "• Nedonosno poslovanje zaradi visoke cene premoga.",
           "• Raba fosilnih goriv v energetiki bo zaradi vpliva na podnebne spremembe obdavčena.",
           "• Zaradi vpliva na podnebne spremembe / globalno segrevanje bodo termoelektrarne zaprli / opustili "
           "fosilna goriva.",
           "• Zaradi previsoke cene emisijskih kuponov bo proizvodnja elektrike nedonosna.",
           "• Zaradi preusmeritve v obnovljive vire energije bo energija iz termoelektrarn manj konkurenčna.",
           "• Zaradi mednarodnih zavez bo treba zmanjšati ogljični odtis / opustiti fosilna goriva …"],
          dodatno=POJ2),
    ]),
    R("Slovenija – pokrajine 1", [
        Q(POK, 2, """Imenujte geološko dobo, v kateri so zunanje sile najbolj preoblikovale pokrajino, prikazano na sliki 11 v barvni prilogi. Imenujte reliefno obliko, ki je poleg jezerske kotanje posledica tega preoblikovanja.

Geološka doba: ______
Reliefna oblika: ______""",
          ["(1) ena od: pleistocen / kvartar / kenozoik",
           "(1) ena od:", "• morenski nasipi / morena", "• balvani", "• rečno-ledeniške terase",
           "• ledeniške / U doline", "• krnice", "• obvisele doline", "• priostreni vrhovi"],
          slika="Slika 11 (barvna priloga): letalski posnetek Blejskega jezera z otokom v sredini, obdanega z gozdom, "
                "travniki in naselji."),
        Q(POK, 2, """Imenujte terciarno dejavnost, ki je najpogostejša dopolnilna dejavnost za prebivalce v naselju, prikazanem na sliki 3, ter opišite pozitiven vpliv te dejavnosti na razvoj pokrajine.

Terciarna dejavnost: ______
Opis: ______""",
          ["(1) turizem na kmetiji / turizem / kmečki turizem",
           "(1) ena od:", "• manjše odseljevanje / ohranja se poselitev",
           "• prometna infrastruktura se ohranja / izboljšuje", "• kolesarske in pohodniške poti",
           "• dodatni viri zaslužka", "• ohranja se kulturna pokrajina / trajnostni razvoj podeželja",
           "• ohranjata se kulturna / naravna dediščina", "• večja prepoznavnost pokrajine"],
          slika="Slika 3: fotografija samotne kmetije s travniki na pobočju pod strmimi gorami (Solčavsko)."),
        Q(POK, 2, "Obkrožite črki pred pravilnima trditvama o Severovzhodnem predalpskem hribovju.",
          ["(2) dve od: A / B / D"],
          dodatno="Za tri ali dve rešitvi 2 točki, za eno 1 točka.",
          izbire=["Zaradi neprepustne podlage magmatskih in metamorfnih kamnin so se na Pohorju izoblikovala barja z "
                  "jezeri.",
                  "Po hribovju poteka del razvodnice med porečjema Savinje in Drave.",
                  "Dravska dolina je zaradi vrezanosti v trde kamnine in ozkosti primerna za gradnjo hidroelektrarn, "
                  "ki imajo največji hidroenergetski potencial pozimi.",
                  "Veliko delovnih mest so pokrajini prinesli rudnik rjavega premoga, rudnik svinca in cinka ter "
                  "železarna na Ravnah."]),
        Q(POK, 2, "S pomočjo slike 10 v barvni prilogi pojasnite vpliv kamnin na razlike v reliefu med vzhodnim in "
                  "zahodnim delom Zahodnega predalpskega hribovja.",
          ["(2) ena od:",
           "• Zahodni deli so zgrajeni pretežno iz apnenca / bolj odpornih / mlajših / mezozojskih kamnin, zato je "
           "relief višji / bolj strm / manj uravnan / je več kraških pojavov / je bolj kraški.",
           "• Vzhodni deli so zgrajeni iz starejših / manj odpornih / paleozojskih kamnin, zato je relief nižji / "
           "položnejši / manj strm / bolj uravnan."],
          dodatno=POJ2),
        Q(POK, 2, """Na sliki 4 so s številkami označene pokrajine v Ljubljanski kotlini. Imenujte eno pokrajino v Ljubljanski kotlini, ki ima velik delež njivskih površin, in pojasnite vpliv ene izmed lastnosti prsti na prevladujočo rabo tal v tektonsko najmlajši pokrajini Ljubljanske kotline.

Pokrajina: ______
Pojasnitev: ______""",
          ["(1) ena od: Kamniško-Bistriško polje / ravan / Kranjsko-Sorško polje / Ljubljansko polje",
           "(1) Zaradi slabo rodovitnih / spranih / kislih / vlažnih / mokrotnih / šotnih prsti prevladujejo travniki / "
           "mokrišča / barje / manj poljedelskih površin / manj njiv."],
          dodatno=POJ1,
          slika="Slika 4: senčen relief Ljubljanske kotline s šestimi pokrajinami, označenimi s številkami od 1 na "
                "severozahodu (Kranjsko-Sorško polje) prek 3 (Ljubljansko polje) in 4 (Kamniško-Bistriška ravan) do 6 "
                "na jugu (Ljubljansko barje)."),
    ]),
    R("Slovenija – pokrajine 2", [
        Q(POK, 2, """Klimogram na sliki 5 prikazuje podnebne značilnosti enega od krajev v Sloveniji. Imenujte podnebni tip, ki ga prikazuje klimogram, in napišite januarsko izotermo, ki omejuje razširjenost tega podnebja v Sloveniji.

Podnebni tip: ______
Januarska izoterma: ______""",
          ["(1) submediteransko / obsredozemsko podnebje", "(1) 0 °C"],
          slika="Slika 5: klimogram: temperatura od okoli 3–4 °C januarja do okoli 22 °C julija; padavine vse leto "
                "okoli 80–130 mm na mesec, z viškom jeseni."),
        Q(POK, 2, "Obkrožite črki pred pravilnima trditvama.",
          ["(1) B", "(1) E"],
          izbire=["Brkini so hribovje iz apnenca.",
                  "V Goriških brdih prevladuje fliš, ki je sprijeta sedimentna kamnina in jo gradita pretežno lapor "
                  "ter peščenjak.",
                  "V Slovenski Istri je najbolj razširjena prst jerovica.",
                  "V Vipavski dolini in na Krasu pozimi pogosto piha burja z obale proti severovzhodu.",
                  "Slovenska obala ima značilnosti riaškega tipa obal."]),
        Q(POK, 2, """Imenujte kmetijsko panogo, ki je ob sadjarstvu zelo razširjena v Goriških brdih. Opišite naravnogeografski vzrok, zakaj se ta panoga ni razvila v Brkinih.

Kmetijska panoga: ______
Opis: ______""",
          ["(1) vinogradništvo",
           "(1) ena od:", "• višje nadmorske višine", "• nižje temperature", "• manjši vpliv morja",
           "• večja nevarnost pozeb / zmrzali / žled", "• večja količina padavin"],
          dodatno="Upoštevamo tudi rešitve, ki se nanašajo na Goriška brda."),
        Q(POK, 2, """Opišite dva naravnogeografska in dva družbenogeografska vzroka, ki otežujeta nadaljnji razvoj gospodarske dejavnosti, prikazane na sliki 12 v barvni prilogi.

Naravnogeografski vzrok: 1 ______ 2 ______
Družbenogeografski vzrok: 1 ______ 2 ______""",
          ["(1) naravnogeografski vzrok, dve od:", "• plitvo morje", "• malo prostora za širitev",
           "• bližina Škocjanskega zatoka / zavarovano območje / območja z veliko biotsko pestrostjo",
           "(1) družbenogeografski vzrok, dve od:", "• slaba / zastarela železniška / prometna povezava",
           "• navzkrižje interesov med dejavnostmi (turizem, kmetijstvo, urbanizacija, industrija, okolje …)",
           "• nasprotovanje domačinov / lokalnega prebivalstva", "• naravovarstveni zakoni",
           "• konkurenca tržaškega / reškega pristanišča …"],
          dodatno="Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka.",
          slika="Slika 12 (barvna priloga): letalski posnetek Luke Koper z obsežnim parkiriščem novih avtomobilov, "
                "dvigali in ladjami ob pomolih ter mestom v ozadju."),
        Q(POK, 2, """V kratkem sestavku pojasnite razliko med procesoma ogozdovanja in pogozdovanja. Pri pojasnitvi smiselno uporabite vse zapisane pojme: pogozdovanje, ogozdovanje, Kras, črni bor.""",
          ["(2) Primer rešitve: Kras je bil v preteklosti gola pokrajina z zelo malo gozdnimi površinami. Kasneje so ga "
           "začeli načrtno pogozdovati s črnim borom. Zaradi opuščanja kmetijstva / deagrarizacije / depopulacije se "
           "je začelo ogozdovanje."],
          dodatno="Pravilnih rešitev je več, navedena je le ena. Za smiselno uporabljene štiri pojme 2 točki, za tri "
                  "ali dva pojma 1 točka."),
    ]),
]

RAZ2 = {
    1: "Slika 6 kaže telovadbo v termalnem bazenu – zdraviliški turizem. Slika 7 kaže množico romarjev v Meki – "
       "verski turizem.",
    2: "Turizem odpira delovna mesta in spodbuja druge dejavnosti (gradbeništvo, promet, kmetijstvo). Okolju škodi z "
       "veliko porabo vode, odpadki in hrupom, pozidavo obal in uničevanjem narave.",
    3: "Z rastjo standarda v manj razvitih državah narašča število avtomobilov (cestni). Japonska in Francija sta "
       "razvili hitre vlake za potnike (železniški). Ladje z balastno vodo širijo tujerodne vrste (vodni).",
    4: "Dobre ceste skrajšajo vožnjo med mestom in okolico, zato se ljudje laže preselijo na obrobje in se vsak dan "
       "vozijo na delo; ob cestah nastajajo tudi nakupovalna središča in soseske. Pojasni vzrok in posledico.",
    5: "Saudova Arabija ima nad 80 % mestnega prebivalstva: zaradi puščave je kmetijstva malo, gospodarstvo pa temelji "
       "na nafti in storitvah v mestih. V Indiji večina ljudi še živi na podeželju in se preživlja s kmetijstvom.",
    6: "Melišča so pod strmimi stenami visokogorja, torej v Alpskih pokrajinah. Ker so Julijske in Kamniško-Savinjske "
       "Alpe večinoma iz apnenca, je v grušču največ apnenca.",
    7: "Zemeljski plazovi so najpogostejši v gričevjih iz laporja in gline (D, Slovenske gorice). Kras (B) ima kraški "
       "relief. Mezozojski apnenec in dolomit gradita Kras (B) in Dinarski kras na Dolenjskem in Kočevskem (C).",
    8: "Na visokih dinarskih planotah je poselitev zgoščena na kraških poljih in v podoljih: tam je ravno, prst je "
       "debelejša, voda je bliže površju in prometne povezave so boljše. Za točko poveži lastnost z vzrokom.",
    9: "Rumena barva na geološki karti so terciarne kamnine, ki gradijo gričevja v višinah okoli 300–500 m. Na "
       "položnih in prisojnih pobočjih gričevij so se razvili vinogradi in sadovnjaki, v termalnem pasu pa je manj "
       "pozeb. Pojasnitev poveže relief s kmetijstvom.",
    10: "Trbovlje (rjavi premog), Idrija (živo srebro) in Velenje (lignit) so rudarski kraji. Vipava in Trebnje "
        "nimata rudarske tradicije.",
    11: "Fala je najstarejša hidroelektrarna na Dravi pri Mariboru, jedrska elektrarna Krško stoji ob Savi na "
        "jugovzhodu, hidroelektrarna Doblar pa na Soči na zahodu.",
    12: "Poleg energije (premog) in prometa so na industrijo v Velenju vplivali delovna sila, trg in politika "
        "policentričnega razvoja, ki je spodbujala razvoj regionalnih središč (Gorenje). Dva dejavnika prineseta "
        "2 točki.",
    13: "Prednosti Hoč so ravnina, bližina avtoceste, letališča in Maribora, meja z Avstrijo in delovna sila. Slabosti "
        "so izguba kmetijskih zemljišč in gozda ter lega nad vodonosnikom Dravskega polja, zato je ogrožena podtalnica.",
    14: "Šoštanj kuri lignit, ki ob gorenju sprošča veliko CO₂. Zaradi podnebnih zavez EU, dragih emisijskih kuponov "
        "in prehoda na obnovljive vire bo elektrika iz premoga predraga in nekonkurenčna.",
    15: "Blejsko jezero in okolico je oblikoval ledenik v pleistocenu (kvartar). Ob jezerski kotanji je pustil morene "
        "in balvane, nastale pa so tudi ledeniške doline in rečno-ledeniške terase.",
    16: "Na odmaknjeni gorski kmetiji je najpogostejša dopolnilna dejavnost turizem na kmetiji. Prinaša dodaten "
        "zaslužek, zato ljudje ostajajo, ohranja se kulturna pokrajina in dediščina, pokrajina pa postane bolj "
        "prepoznavna.",
    17: "A: na neprepustnem Pohorju so barja z jezerci. B: hribovje je razvodnica med Savinjo in Dravo. D: rudnika v "
        "Mežici in premog ter železarna na Ravnah so dajali delo. C je napačna, ker imajo hidroelektrarne na Dravi "
        "največji potencial poleti, ko se tali sneg v Alpah.",
    18: "Na zahodu (Cerkljansko, Idrijsko) so trdi mezozojski apnenci in dolomiti, zato je relief višji, strmejši in "
        "ponekod kraški. Na vzhodu so starejše, manj odporne paleozojske kamnine, zato je relief nižji in bolj uravnan.",
    19: "Veliko njiv imajo Kranjsko-Sorško in Ljubljansko polje ter Kamniško-Bistriška ravan. Tektonsko najmlajše je "
        "Ljubljansko barje, ki se še ugreza; njegove prsti so mokrotne, šotne in slabo rodovitne, zato prevladujejo "
        "travniki in mokrišča.",
    20: "Mile zime (nad 0 °C) in topla poletja z viškom padavin jeseni kažejo obsredozemsko podnebje. Njegovo mejo v "
        "Sloveniji določa januarska izoterma 0 °C.",
    21: "B: v Goriških brdih prevladuje fliš iz laporja in peščenjaka. E: slovenska obala ima zalive potopljenih rečnih "
        "ustij (riaška obala). Brkini so iz fliša (A napačna), v Istri prevladuje rjava prst na flišu (C napačna), "
        "burja pa piha s kopnega proti morju, torej proti jugozahodu (D napačna).",
    22: "V Brdih je razširjeno vinogradništvo. Brkini so višji, bolj oddaljeni od morja, hladnejši in bolj namočeni, "
        "nevarnost pozeb je večja, zato tam vinska trta ne uspeva dobro (prevladuje sadjarstvo).",
    23: "Luki Koper širitev ovirajo naravne danosti (plitvo morje, malo prostora, zavarovani Škocjanski zatok) in "
        "družbeni dejavniki (zastarela železniška povezava, nasprotovanje domačinov, nasprotujoči interesi in "
        "konkurenca Trsta in Reke). Štirje vzroki prinesejo 2 točki.",
    24: "Pogozdovanje je načrtna saditev gozda – Kras so v 19. stoletju pogozdovali s črnim borom. Ogozdovanje je "
        "naravno zaraščanje opuščenih kmetijskih površin z gozdom, ki je na Krasu posledica opuščanja kmetijstva. "
        "V odgovoru uporabi vse štiri pojme.",
}
