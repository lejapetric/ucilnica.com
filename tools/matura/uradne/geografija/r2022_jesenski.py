# Geografija, jesenski rok 2022, 1. izpitni dan (M222-501-1-1, M222-501-1-2, navodila M222-501-1-3)
LETO = 2022
ROK = "jesenski"
DATUM = "27. avgust 2022"
RIC = {
    "pola1": "https://www.ric.si/mma/M222-501-1-1.pdf/2023040312532004/?m=1680519200",
    "pola2": "https://www.ric.si/mma/M222-501-1-2.pdf/2023040312532063/?m=1680519200",
    "ocenjevanje": "https://www.ric.si/mma/M222-501-1-3_.pdf/2023040312532314/?m=1680519203",
}

POJ2 = "Za popolno pojasnitev 2 točki, za samo opis 1 točka."
POJ1 = "Za popolno pojasnitev 1 točka, za samo opis 0 točk."
DVE2 = "Za dve popolni pojasnitvi 2 točki, za eno pojasnitev ali dva opisa 1 točka."
TRI = "Za tri pravilne rešitve 2 točki, za dve ali eno 1 točka."

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 1: Obča geografija – Regionalna geografija sveta in Evrope
# ---------------------------------------------------------------------------------------------------------------
POLA1 = [
    R("Obča", [
        Q(OBCA, 1, "Na sliki 1 je prikazano razmerje med vodami na kopnem. Obkrožite črko pred obliko vode, ki "
                   "predstavlja 22 % voda na kopnem.",
          ["(1) A"],
          slika="Slika 1: tortni diagram voda na kopnem: 77,3 %, 22 % in 0,7 %.",
          izbire=["podzemne vode", "voda v ledenikih in ledenih pokrovih", "voda v rekah in jezerih"]),
        Q(OBCA, 2, """Na sliko 2, ki prikazuje osnovno rečno mrežo Južne Amerike, vrišite razvodnico med rekama Orinoko in Amazonka od Karibskega morja do Atlantskega oceana in imenujte reko, ki je na sliki 2 označena s črko A.

Ime reke (A): ______""",
          ["(1) Vrisana mora biti črta od Karibskega morja do Atlantskega oceana (črta ne sme sekati rečnega toka).",
           "(1) Parana"],
          slika="Slika 2: nemi zemljevid rečne mreže Južne Amerike s črtkano črto ekvatorja; A kaže na veliko reko na "
                "jugovzhodu celine, ki teče proti jugu do La Plate."),
        Q(OBCA, 2, "S pomočjo slike 3 obkrožite črki pred pravilnima trditvama.\n\nIz hidrograma na sliki 3 lahko "
                   "razberemo",
          ["(1) B", "(1) C"],
          slika="Slika 3: stolpčni graf povprečnih mesečnih pretokov (m³/s) od januarja do decembra: viška aprila "
                "(okoli 350) in novembra (okoli 370), najnižji pretok avgusta (okoli 160).",
          izbire=["razporeditev padavin čez leto.", "rečni režim.", "povprečni pretok meseca septembra.",
                  "poloblo, na kateri teče reka.", "vodostaj reke."]),
        Q(OBCA, 3, """Imenujte vrsto jezera po nastanku, ki je prikazano na sliki 10 v barvni prilogi, in z opisom vzroka in posledice pojasnite nihanje vodne gladine v jezeru.

Jezero glede na nastanek: ______
Pojasnitev: ______""",
          ["(1) ena od: vulkansko jezero / kratersko jezero",
           "(2) ena od:",
           "• Gladina je višja ob močnejših padavinah (dežju) / nalivih / manjšem izhlapevanju / nižjih temperaturah.",
           "• Gladina je nižja v sušnem obdobju / obdobju brez padavin / močnem izhlapevanju / visokih temperaturah.",
           "• Ker jezero nima pritoka in odtoka, je višina gladine odvisna od padavin / dežja.",
           "• Gladina je višja spomladi zaradi taljenja snega."],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 2 točki, za samo opis 1 točka.",
          slika="Slika 10 (barvna priloga): fotografija turkiznega jezera v okroglem kraterju s strmimi stenami, v "
                "ozadju vulkanski stožci."),
        Q(OBCA, 2, """Pojasnite dve pozitivni lastnosti proste talne vode kot pomembnega vira pitne vode.

1 ______
2 ______""",
          ["(2) dve od:",
           "• Ima samočistilno sposobnost, ker se nahaja v sipkih kamninah / produ in pesku / produ / pesku.",
           "• Obnavlja se, ker se padavine stekajo vanjo / ker ima stik s površjem.",
           "• Je lahko dostopna, ker je blizu površja / ker je v sipkih kamninah / produ / pesku."],
          dodatno=DVE2),
    ]),
    R("Svet 1", [
        Q(SVET, 2, "Obkrožite črki pred pravilnima trditvama o podnebju Afrike.",
          ["(1) A", "(1) C"],
          izbire=["Z oddaljevanjem od ekvatorja se povečuje letna temperaturna amplituda.",
                  "Ob ekvatorju je velika količina padavin zaradi spuščanja in segrevanja zraka.",
                  "Na podnebne značilnosti zahodne obale Afrike vpliva tudi Kanarski morski tok.",
                  "Na severu in jugu Afrike je oceansko podnebje."]),
        Q(SVET, 2, """Slika 11 v barvni prilogi prikazuje povprečne januarske in julijske temperature dveh severnoameriških mest, ki ležita skoraj na isti geografski širini. Pri vsaki trditvi napišite DA, če je pravilna, ali NE, če je napačna.

______ Prince Rupert ima nižjo povprečno letno temperaturno amplitudo od Cartwrighta.
______ Na januarsko povprečno temperaturo v Cartwrightu vpliva hladen Zalivski tok.
______ Zaradi lege obeh mest v bližini polarne fronte prevladuje tundrsko rastlinstvo.""",
          ["(2) DA; NE; NE"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka.",
          slika="Slika 11 (barvna priloga): zemljevid Severne Amerike z morskimi tokovi. Prince Rupert na zahodni obali: "
                "januar 2 °C, julij 14 °C. Cartwright na vzhodni obali (Labrador): januar −15 °C, julij 13 °C. Ob "
                "Labradorju teče hladen tok (modra puščica), topel tok se odmika proti Evropi."),
        Q(SVET, 2, """Na črto pod sliko 4 napišite ime kraja v Avstraliji, katerega podnebne značilnosti le-ta prikazuje. Izbirajte med kraji na sliki 5. Obkrožite dejavnik, ki najbolj vpliva na podnebne značilnosti Darwina.

Kraj: ______
DEJAVNIK: relief · hladen morski tok · monsunsko kroženje zraka · lega v notranjosti""",
          ["(1) Perth", "(1) monsunsko kroženje zraka"],
          slika="Slika 4: klimogram (883 mm): temperature okoli 24 °C v januarju in okoli 13 °C v juliju, padavine z "
                "viškom maja–avgusta (zima na južni polobli), poleti skoraj suho. Slika 5: zemljevid Avstralije s "
                "kraji Darwin, Tennant Creek, Alice Springs, Brisbane, Perth in Hobart."),
        Q(SVET, 2, """Slika 6 prikazuje količino padavin v Južni in Jugovzhodni Aziji od decembra do februarja. V kvadrat vrišite smer monsunskih vetrov v tem obdobju ter pojasnite vzrok za njihovo značilno smer.

Pojasnitev: ______""",
          ["(1) Upoštevamo vse vrisane smeri od severa / severovzhoda / severozahoda proti jugu / jugovzhodu / jugozahodu.",
           "(1) ena od:",
           "• Ker se od decembra do februarja kopno bolj ohladi kot morje / ocean, je nad kopnim visok zračni tlak / "
           "piha monsun / veter s kopnega proti morju / oceanu.",
           "• Nad kopnim je visok zračni tlak (nad morjem / oceanom nizek zračni tlak), zato veter piha s kopnega "
           "proti morju / oceanu.",
           "• Monsuni pihajo od decembra do februarja z ohlajene celine na toplejše morje / ocean.",
           "• Intertropska konvergenčna cona (termični ekvator) se premakne proti jugu, zato vetrovi pihajo od severa "
           "proti jugu."],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk.",
          slika="Slika 6: zemljevid padavin december–februar: Indija in celinska Azija skoraj suhe (pod 50 mm), največ "
                "padavin nad Indonezijo; prazen kvadrat je ob vzhodni obali Indije."),
        Q(SVET, 2, """S pomočjo besedila pojasnite, poleg že omenjenih, še eno okoljsko posledico podnebnih sprememb za otočje Tuvalu.

Polinezijsko otočje Tuvalu leži v Tihem oceanu v bližini ekvatorja. Sestavlja ga devet koralnih otokov, od tega pet atolov. Površje otočja je uravnano, nadmorska višina večjega dela pa ne presega 2 metra. Zaradi majhne površine otokov so zaloge podtalnice omejene, in se je prebivalstvo prisiljeno oskrbovati z deževnico. Vzhodni pasati v poletnih mesecih prinašajo sušno vreme, v zimskih mesecih pa zahodni vetrovi povzročajo občasna neurja. Vse pogosteje se pojavljajo tudi tropski cikloni. Otočje je gosto poseljeno, število prebivalcev pa še vedno narašča. Glavna gospodarska panoga pa je ribištvo.
(Povzeto po: Kočar, J., 2012. Tuvalu in njegova ranljivost na dviganje morske gladine. Geografija v šoli, letnik XXI, št. 3, str. 55–62.)

Pojasnitev: ______""",
          ["(2) ena od:",
           "• Zaradi taljenja ledenikov / dviga povprečne temperature zraka (in vode) / globalnega segrevanja ozračja "
           "se bo dvignila gladina morja.",
           "• Dvig gladine morja bo povzročil poplave / uničevanje rodovitnih površin / uničenje koral / prostora za "
           "življenje / vdor slane vode v podtalnico / morsko erozijo (abrazijo) / močnejše valovanje.",
           "• Zaradi zakisovanja morja (raztapljanja CO₂ v morju) bo prizadet morski ekosistem …"],
          dodatno=POJ2),
    ]),
    R("Svet 2", [
        Q(SVET, 2, """Na črto pred vsako trditvijo napišite vrsto prometa, ki ga trditev opisuje.

______ Omogoča najhitrejši prenos informacij.
______ Omogoča največji obseg prepeljanega tovora.""",
          ["(1) ena od: telekomunikacijski promet / telekomunikacije / svetovni splet / internet",
           "(1) ena od: morski / pomorski promet / vodni promet / ladijski promet"]),
        Q(SVET, 2, """S pomočjo slike 12 v barvni prilogi imenujte regijo, v kateri je bila letna rast letalskega prometa iz Evropske unije v obdobju 2017/18 najmanjša, in regijo, ki je imela z Evropsko unijo največji obseg letalskega prometa.

Regija z najmanjšo rastjo letalskega prometa: ______
Regija z največjim obsegom letalskega prometa: ______""",
          ["(1) Avstralija, Oceanija in Antarktika", "(1) Ostala Evropa izven EU 28"],
          slika="Slika 12 (barvna priloga): zemljevid letalskega prometa iz EU-28 po regijah z deležem, številom "
                "potnikov in letno rastjo 2017/18: Ostala Evropa izven EU 28 36,3 %, Severna Amerika 19,3 %, Bližnji in "
                "Srednji vzhod 13,1 %, … Avstralija, Oceanija in Antarktika 0,1 % z rastjo −7,8 %."),
        Q(SVET, 2, """S pomočjo besedila imenujte hidroenergetski objekt in reko, na kateri se ta objekt nahaja.

Ogromna ladja se bo na prvi plovbi preizkusila prihodnje leto, potnike pa bo popeljala po več kitajskih provincah. Z nje bo čudovit pogled na objekt, ki je največji te vrste na svetu. Prav z njegovim odprtjem leta 2003 je bila tudi omogočena večja možnost križarjenja po tej reki. Lastnik ladje je ameriško podjetje Victoria Cruises, ki je sporočilo, da bo največja ladja za križarjenje na svetu kombinacija zahodnega in kitajskega sloga.

Hidroenergetski objekt: ______
Reka: ______""",
          ["(1) Jez treh sotesk / Tri soteske",
           "(1) ena od: Jangce Kjang / Jangce / Chang Jiang / Modra reka / Dolga reka"]),
        Q(SVET, 2, """Z opisom vzroka in posledice pojasnite en pozitivni in en negativni vpliv naravnogeografskih lastnosti Karibskega otočja na turizem.

Pozitivni vpliv: ______
Negativni vpliv: ______""",
          ["(1) pozitivni vpliv, ena od:",
           "• Zaradi lege v tropskem pasu so vse leto visoke temperature.",
           "• Zaradi lege v tropskem pasu je morje toplo.",
           "• Zaradi vulkanskega / gorskega površja / visokih temperatur so otoki privlačni za turiste.",
           "• Zaradi tropskega rastlinstva je obala bolj privlačna …",
           "(1) negativni vpliv, ena od:",
           "• Pogosti potresi ogrožajo turistično privlačnost območja.",
           "• Lega v tropskem pasu in toplo morje omogočata pogoste tropske nevihte / hurikane / tropske ciklone.",
           "• Zaradi vlažnega / vročega podnebja je večja nevarnost pojava tropskih bolezni.",
           "• Zaradi tropskih žuželk in plazilcev je manjši občutek varnosti / večje tveganje za zdravje …"],
          dodatno=DVE2),
        Q(SVET, 2, "Pojasnite en ukrep, s katerim lahko država ublaži močan upad mednarodnega turizma, kot se je to "
                   "zgodilo v času pandemije novega koronavirusa (covid-19).",
          ["(2) ena od:",
           "• S podeljevanjem finančnih spodbud / turističnih bonov / vavčerjev državljanom za turistično bivanje v "
           "domači državi se bo omilil izpad tujih gostov.",
           "• Z davčnimi olajšavami se bo omilil izpad dohodka.",
           "• S pokritjem stroškov delovne sile se zmanjša izpad dohodka.",
           "• S povečano promocijo domačih turističnih ponudnikov se poveča domače povpraševanje …"],
          dodatno=POJ2),
    ]),
    R("Evropa 1", [
        Q(EVR, 2, """Imenujte skupini prsti, ki pokrivata večino območij okoli severnega tečajnika.

1 ______
2 ______""",
          ["(2) dve od: tundrske prsti / kriosoli / glejsoli; prsti gorskih in hladnih območij; sive sprane prsti / podzoli"]),
        Q(EVR, 2, """Imenujte skupini naravnega rastlinstva na območjih, ki sta na sliki 7 označeni s črkama A in B.

Območje A: ______
Območje B: ______""",
          ["(1) območje A, ena od: stepsko rastlinstvo / stepa / visokotravna stepa / nizkotravna stepa / travnato "
           "rastlinstvo",
           "(1) območje B, ena od: sredozemsko / mediteransko rastlinstvo / makija / gariga"],
          slika="Slika 7: zemljevid naravnega rastlinstva Evrope. A je v pasu južne Rusije in Ukrajine (oranžno), B na "
                "jugu Italije ob Sredozemlju, C v Srednji Evropi (svetlo zeleno, listnati in mešani gozd)."),
        Q(EVR, 2, "Obkrožite črki pred pravilnima trditvama.",
          ["(1) A", "(1) B"],
          izbire=["Na prsti s tundrskim podnebjem močno vplivajo občasno ali stalno zamrznjena tla.",
                  "Prst v Južni Evropi je lahko zaradi prisotnosti železovih oksidov obarvana rdeče.",
                  "Na območjih z iglastim gozdom so se razvile debele, s humusom in hranili bogate prsti.",
                  "Prsti na gorskih območjih so plitve, vendar dobro razvite."]),
        Q(EVR, 2, """Obkrožite letno količino padavin območja, ki je na sliki 7 v nalogi 17 označeno s črko A, in pojasnite vpliv padavin na lastnosti prsti na tem območju.

LETNA KOLIČINA PADAVIN: pod 250 mm · od 250 do 500 mm · nad 500 mm
Pojasnitev: ______""",
          ["(1) od 250 do 500 mm",
           "(1) ena od:",
           "• Zaradi manjše količine padavin je prisoten debel A-horizont / prsti niso sprane.",
           "• Zaradi manjše količine padavin so prsti zračne / prsti niso zbite.",
           "• Zaradi majhne količine padavin je naravno rastlinstvo travnato / stepsko, kar je omogočilo nastanek "
           "rodovitnih prsti …"],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk."),
        Q(EVR, 2, "Pojasnite vpliv prsti na naravno rastlinstvo na območju, ki je na sliki 7 v nalogi 17 označeno s "
                  "črko C.",
          ["(2) ena od:",
           "• Zaradi rodovitnih prsti (kambisolov / rjavih gozdnih prsti) prevladuje listnati / mešani gozd / veliko "
           "drevesnih vrst.",
           "• Zaradi rodovitnih prsti (kambisolov / rjavih gozdnih prsti) so listnati / mešani gozd močno izkrčili.",
           "• Naravno rastlinstvo / gozd / mešani gozd so zaradi rodovitnih prsti / kambisolov / rjavih gozdnih prsti "
           "izkrčili za kmetijske površine."],
          dodatno=POJ2),
    ]),
    R("Evropa 2", [
        Q(EVR, 2, """Na sliki 13 v barvni prilogi so s črkami A, B, C in D označena pomembnejša nahajališča nekaterih energijskih virov in rud v Evropi. K vsakemu energijskemu viru ali rudnemu bogastvu napišite črko nahajališča.

______ zemeljski plin
______ železova ruda
______ rjavi premog""",
          ["(2) zemeljski plin: B; železova ruda: A; rjavi premog: C"],
          dodatno=TRI,
          slika="Slika 13 (barvna priloga): zemljevid nahajališč rud in energijskih virov v Evropi. A kaže na severno "
                "Švedsko (Kiruna), B na severovzhod Nizozemske (Groningen), C na vzhod Nemčije (Lužica), D na Porurje."),
        Q(EVR, 2, "Obkrožite dva opisa, ki sta značilna za finsko industrijo.\n\nmodra banana · industrija visoke "
                  "tehnologije · celuloza in papir · črni trikotnik · največja izvoznica mobilnih telefonov · izvoz "
                  "železove rude",
          ["(1) industrija visoke tehnologije", "(1) celuloza in papir"]),
        Q(EVR, 2, """Opišite dva vzroka, zaradi katerih se je industrijska proizvodnja v Rusiji v prvih letih po razpadu Sovjetske zveze zmanjšala.

1 ______
2 ______""",
          ["(2) dve od: propad zastarelih panog / obratov; neučinkovita / nekonkurenčna industrija; konkurenca "
           "razvitejše industrije z zahoda; korupcija; upad domače potrošnje / kupne moči; propad trga / zmanjšan trg"]),
        Q(EVR, 2, """Sliki 8 in 9 prikazujeta deleže zaposlenih v Porurju po sektorjih dejavnosti v letih 1970 in 2011. Napišite številko slike, ki predstavlja deleže zaposlenih v letu 2011, in pojasnite vzrok za spremembo deleža zaposlenih v sekundarnem sektorju.

Slika, ki prikazuje leto 2011: ______
Pojasnitev: ______""",
          ["(1) slika 8",
           "(1) ena od:",
           "• Zmanjšan delež zaposlenih v rudarstvu zaradi premogovne krize / visokih stroškov / zamenjave energentov "
           "v industriji in gospodinjstvih.",
           "• Zmanjšanje števila zaposlenih v težki industriji / jeklarstvu / metalurgiji zaradi zmanjšanja "
           "povpraševanja / konkurence iz tujine.",
           "• Zaradi večjega zaposlovanja v terciarnih in kvartarnih dejavnostih je manjše število zaposlenih v "
           "sekundarnih dejavnostih."],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk.",
          slika="Slika 8: tortni diagram: primarne dejavnosti 1,0 %, sekundarne 26,0 %, terciarne in kvartarne 73,0 %. "
                "Slika 9: primarne 1,5 %, sekundarne 58,4 %, terciarne in kvartarne 40,1 %."),
        Q(EVR, 2, "S pomočjo slike 14 v barvni prilogi pojasnite prestrukturiranje rudarstva in industrije v Veliki "
                  "Britaniji v drugi polovici 20. stoletja.",
          ["(2) ena od:",
           "• Zaradi cenejše delovne sile v drugih delih sveta se zmanjša število obratov tekstilne industrije.",
           "• Zaradi strožje okoljske zakonodaje / izčrpanih zalog se zmanjša izkop premoga.",
           "• Zaradi manjšega izkopa premoga se zmanjša število obratov težke industrije / metalurgije.",
           "• Po naftni in premogovni krizi se usmerijo v industrijo visoke tehnologije / letalsko industrijo.",
           "• Nekonkurenčnost težke industrije vodi v zmanjšanje števila njenih obratov …"],
          dodatno=POJ2,
          slika="Slika 14 (barvna priloga): zemljevida severne in srednje Anglije 1950 in 2006. Leta 1950 je veliko "
                "premogovnikov (črni rombi) in obratov tekstilne ter težke industrije; leta 2006 premogovnikov skoraj "
                "ni več, prevladujejo drugi znaki industrije (elektrotehnična, kemična, živilska) in narodni park."),
    ]),
]

RAZ1 = {
    1: "Od vse vode na kopnem je največ (77 %) v ledenikih, 22 % je podzemne vode, v rekah in jezerih pa je le manjši "
       "del.",
    2: "Razvodnica poteka po vzpetinah med porečjema (Gvajansko višavje), od Karibskega morja do Atlantika, in ne seka "
       "nobene reke. Reka A na jugovzhodu je Parana.",
    3: "Hidrogram kaže povprečne mesečne pretoke, torej rečni režim in pretok vsakega meseca. Padavin, vodostaja in "
       "poloble iz njega ne moremo razbrati.",
    4: "Na sliki je jezero v kraterju ugaslega vulkana. Nima pritokov in odtoka, zato gladina niha s padavinami in "
       "izhlapevanjem: ob deževju naraste, v suši upade.",
    5: "Prosta talna voda je v produ in pesku, ki vodo filtrira (samočiščenje), padavine pa jo hitro obnavljajo. Ker je "
       "blizu površja, je lahko dostopna.",
    6: "Proti povratnikom se letna temperaturna amplituda veča (A), hladni Kanarski tok hladi in suši zahodno obalo "
       "(C). Ob ekvatorju se zrak dviga, zato dežuje; na severu in jugu je sredozemsko podnebje.",
    7: "Prince Rupert ima amplitudo 12 °C, Cartwright 28 °C (DA). Ob Labradorju teče hladen Labradorski tok, ne "
       "Zalivski (NE). Prince Rupert ima zaradi oceanskega vpliva gozd, ne tundre (NE).",
    8: "Padavine pozimi (maj–avgust na južni polobli) kažejo sredozemsko podnebje jugozahodne Avstralije – Perth. Na "
       "Darwin na severu najbolj vpliva monsun.",
    9: "Pozimi se celina ohladi bolj kot morje, nad njo je visok zračni tlak, zato monsun piha s celine (s severa, "
       "severovzhoda) proti morju in je suh.",
    10: "Globalno segrevanje dviga morsko gladino: nizke atole poplavlja, slana voda vdira v podtalnico, valovi "
        "erodirajo obalo, zakisovanje oceana pa uničuje korale.",
    11: "Informacije se najhitreje prenašajo s telekomunikacijami (internet). Največ tovora prepelje pomorski promet.",
    12: "Na zemljevidu je rast negativna (−7,8 %) le za Avstralijo, Oceanijo in Antarktiko. Največji delež (36,3 %) "
        "ima Ostala Evropa izven EU 28.",
    13: "Največja hidroelektrarna na svetu, odprta 2003, je Jez treh sotesk na reki Jangce.",
    14: "Tropska lega prinaša toplo morje in vroče vreme vse leto, kar privablja turiste. Isto toplo morje poganja "
        "hurikane, otoki pa so tudi potresno ogroženi.",
    15: "Država lahko z boni spodbudi domači turizem, s pokritjem plač in davčnimi olajšavami pa pomaga podjetjem "
        "preživeti. Pojasni ukrep in njegov učinek.",
    16: "Okoli severnega tečajnika so tundrske prsti (kriosoli) na zamrznjenih tleh, južneje pa sive sprane prsti "
        "(podzoli) pod tajgo.",
    17: "A v južni Rusiji in Ukrajini je stepa. B na jugu Italije ima sredozemsko rastlinstvo (makija, gariga).",
    18: "V tundri prsti oblikujejo zamrznjena tla (A), jerovica na jugu Evrope je rdeča zaradi železovih oksidov (B). "
        "Pod iglastim gozdom so prsti revne in sprane, gorske prsti pa slabo razvite.",
    19: "V stepi pade 250–500 mm padavin. Zaradi malo padavin se hranila ne izpirajo, trave pa dajo veliko humusa, "
        "zato je A-horizont debel (černozjom).",
    20: "V Srednji Evropi so rodovitne rjave gozdne prsti (kambisoli), na katerih raste listnati in mešani gozd. "
        "Ker so rodovitne, so gozd večinoma izkrčili za njive.",
    21: "Zemeljski plin je v Groningenu (B), železova ruda v Kiruni na Švedskem (A), rjavi premog v Lužici (C).",
    22: "Finska ima industrijo visoke tehnologije (Nokia) in zaradi gozdov velik izvoz celuloze in papirja.",
    23: "Po razpadu SZ so zastareli in nekonkurenčni obrati propadli, notranji trg in kupna moč sta se zmanjšala, "
        "pojavila se je konkurenca z Zahoda in korupcija.",
    24: "Leta 2011 je bilo manj zaposlenih v industriji in več v storitvah – to je slika 8. Ob premogovni krizi so "
        "zapirali premogovnike in železarne, ljudje so se zaposlili v terciarnem sektorju.",
    25: "Leta 1950 je bilo v Angliji polno premogovnikov in tekstilne ter težke industrije, do 2006 so premogovniki "
        "zaprli zaradi krize in izčrpanosti, tekstil pa se je preselil v države s cenejšo delovno silo. Razvila se je "
        "sodobna industrija.",
}

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 2: Obča geografija – Geografija Slovenije
# ---------------------------------------------------------------------------------------------------------------
POLA2 = [
    R("Obča", [
        Q(OBCA, 2, """Opišite tri posledice deagrarizacije.

1 ______
2 ______
3 ______""",
          ["(2) tri od: opuščanje kmetijstva / kmečkega načina življenja; zmanjševanje obdelovalnih površin / njiv / "
           "travnikov / pašnikov; ogozdovanje / povečevanje gozdnih površin; ozelenjevanje / zaraščanje njiv; "
           "intenzifikacija kmetijstva; zmanjševanje deleža kmečkega prebivalstva; znižanje rodnosti / naravnega "
           "prirastka / števila prebivalcev na podeželju; staranje prebivalstva na podeželju; depopulacija"],
          dodatno=TRI),
        Q(OBCA, 1, "Obkrožite črko pred ustreznim naslovom karte na sliki 1.",
          ["(1) C"],
          slika="Slika 1: zemljevid sveta v odtenkih zelene: najtemnejše (50 % in več) so države podsaharske Afrike, "
                "svetle so razvite države (manj kot 5 %). A je v severni Rusiji (Sibirija).",
          izbire=["Delež obdelovalnih površin", "Delež namakalnih površin znotraj kmetijskih zemljišč",
                  "Delež kmetijstva v BDP", "Delež poljedelstva v kmetijstvu"]),
        Q(OBCA, 1, "Opišite naravni vzrok, ki omejuje kmetovanje na območju, ki je na sliki 1 v nalogi 2 označeno s "
                   "črko A.",
          ["(1) ena od: hladno podnebje / zmerno hladno podnebje / nizke temperature / krajša vegetacijska doba / kisla "
           "prst / plitva prst / sprana prst / slabo rodovitna prst / sive sprane prsti / podzoli / permafrost / "
           "zamrznjena prst / večja mokrotnost / pogoste poplave"]),
        Q(OBCA, 2, """Imenujte zemljiško kategorijo (rabo tal) in obliko kmetijstva glede na vložena sredstva na sliki 6 v barvni prilogi.

Zemljiška kategorija: ______
Oblika kmetijstva glede na vložena sredstva: ______""",
          ["(1) ena od: njiva / njive / polje / polja", "(1) ena od: intenzivno / intenzivno kmetijstvo / poljedelstvo"],
          slika="Slika 6 (barvna priloga): fotografija več deset kombajnov, ki v vrsti žanjejo ogromno žitno polje."),
        Q(OBCA, 2, "Pojasnite negativni vpliv kmetovanja, prikazanega na sliki 6 v barvni prilogi, na okolje.",
          ["(2) ena od:",
           "• Zaradi uporabe zaščitnih sredstev / umetnih gnojil pride do kemizacije prsti / zastrupljanja prsti / "
           "degradacije prsti / onesnaževanja vodovja.",
           "• Zaradi monokulturnega kmetijstva prihaja do enostranskega izčrpavanja / pretiranega izčrpavanja prsti.",
           "• V delu leta, ko na poljih ni rastlin, prihaja do močnejše erozije / vetrne erozije / odnašanja prsti.",
           "• Zaradi uporabe gensko spremenjenih rastlin lahko pride do zmanjšanja biodiverzitete.",
           "• Zaradi uporabe težke mehanizacije je prst bolj zbita.",
           "• Zaradi načina obdelovanja / uporabe mehanizacije je v zraku več prašnih delcev / je zrak bolj onesnažen."],
          dodatno=POJ2),
        Q(OBCA, 2, "Pojasnite razlog za povečanje pridelave hrane v razvitih državah, čeprav so se obdelovalne površine "
                   "ponekod celo zmanjšale.",
          ["(2) ena od:",
           "• Zaradi večje vloge znanosti v kmetijstvu / se uporablja visoko razvita tehnologija / se uporabljajo "
           "specializirani stroji / računalniki.",
           "• Vedno več kmetijskih pridelkov pridelujejo v rastlinjakih, kjer je večji hektarski donos.",
           "• Zaradi močnejše specializacije je večji hektarski donos.",
           "• Z gojenjem novih vrst (gensko spremenjenih vrst) kulturnih rastlin je večji hektarski donos.",
           "• Zaradi obveznega izobraževanja kmetov se povečuje hektarski donos.",
           "• Zaradi dosežkov sodobne agronomske znanosti (uporaba umetnih gnojil, zaščitnih sredstev) na enakih ali "
           "manjših površinah pridelajo več.",
           "• Zaradi več namakalnih površin se poveča hektarski donos.",
           "• Zaradi težnje po večjem dobičku / izvozu se več vlaga v kmetijstvo …"],
          dodatno=POJ2),
    ]),
    R("Slovenija 1", [
        Q(SLO, 2, """Imenujte geološko obdobje najintenzivnejšega preoblikovanja doline, ki je na sliki 2 označena s črko A, in imenujte prevladujočo kamnino, ki gradi vrhove v alpskih pokrajinah.

Geološko obdobje: ______
Ime kamnine: ______""",
          ["(1) ena od: pleistocen / kvartar / kenozoik", "(1) apnenec"],
          slika="Slika 2: reliefni zemljevid Julijskih Alp; A je v široki dolini Trente oziroma zgornjega Posočja "
                "zahodno od Triglava."),
        Q(SLO, 2, "Obkrožite črki pred pravilnima trditvama.",
          ["(1) C", "(1) D"],
          izbire=["Pohorje se je dvignilo v mlajšem paleozoiku in ga večinoma gradijo magmatske in metamorfne kamnine.",
                  "Kotline so nasute s prodom in peskom mezozojske starosti.",
                  "Ledeniške in rečne doline so rezultat erozije in akumulacije.",
                  "Obpanonska gričevja so večinoma iz laporja in gline, zato hitreje preperevajo."]),
        Q(SLO, 2, """Na sliki 7 v barvni prilogi so s številkami od 1 do 5 označena nekatera območja Slovenije. K vsakemu opisu v preglednici napišite ustrezno številko območja.

Opis | Številka območja
Območje je zgrajeno iz neprepustnih kamnin, na katerih preperina hitro zdrsne. | ______
Na območju je reka nasula vršaj, na katerem so rodovitne prsti vplivale na razvoj kmetijstva. | ______""",
          ["(1) 3", "(1) 4"],
          slika="Slika 7 (barvna priloga): reliefni zemljevid Slovenije s številkami: 1 na skrajnem severovzhodu, 3 in 4 "
                "v severovzhodni Sloveniji (3 v gričevju Slovenskih goric, 4 na ravnini ob Dravi), 2 na Krasu, 5 v "
                "Dinarskih pokrajinah na jugu."),
        Q(SLO, 2, "Pojasnite vpliv notranjih sil na oblikovanje pokrajine, ki je prikazana na sliki 2 v nalogi 7.",
          ["(2) ena od:",
           "• Zaradi horizontalnih tektonskih pritiskov se je površje (v terciarju) nagubalo.",
           "• Zaradi stikov litosferskih plošč se je površje nagubalo.",
           "• Pritiski Afriške / Jadranske plošče na Evrazijsko so povzročili gubanje površja.",
           "• Alpe so nastale z gubanjem v terciarju.",
           "• Zaradi subdukcije / podrivanja Afriške / Jadranske plošče pod Evrazijsko ploščo so nastale Alpe / "
           "nagubano / mlado nagubano gorovje / prihaja do potresov."],
          dodatno=POJ2),
        Q(SLO, 2, "Pojasnite nastanek reliefne oblike v Ljubljanski kotlini, ki je na sliki 8 v barvni prilogi označena "
                  "s črko A.",
          ["(2) ena od:",
           "• Zaradi (večkratnega) izmenjevanja erozije in akumulacije so nastale rečne / rečno-ledeniške / fluvialne "
           "/ fluvio-glacialne terase.",
           "• Med ledenimi dobami so reke zasipavale / nanašale nanose v doline in kotline, v medledenih obdobjih so "
           "se reke vrezovale v lastno naplavino / v nanose / so erodirale …"],
          dodatno=POJ2,
          slika="Slika 8 (barvna priloga): letalski posnetek gozdnate pokrajine z reko; A je ravna travnata površina, "
                "ki se s strmim robom spušča proti nižjemu delu ob reki (rečna terasa)."),
    ]),
    R("Slovenija 2", [
        Q(SLO, 2, "Obkrožite dva opisa, ki veljata za prebivalstvo Slovenije.\n\nvisoka rodnost · negativen migracijski "
                  "saldo · prevladuje zrelo prebivalstvo · tretja faza demografskega prehoda · naravni prirast okoli 0 ‰",
          ["(1) prevladuje zrelo prebivalstvo", "(1) naravni prirast okoli 0 ‰"]),
        Q(SLO, 2, """Pri posamezni trditvi obkrožite DA, če je trditev pravilna, ali NE, če je napačna.

DA NE Najštevilnejša skupina zamejskih Slovencev živi na Madžarskem.
DA NE Slovenci v Avstriji se lahko izobražujejo v slovenščini tudi v srednji šoli.
DA NE Slovenska manjšina v Italiji živi tudi v Podjuni.""",
          ["(2) NE; DA; NE"],
          dodatno=TRI),
        Q(SLO, 2, """Opišite dva vpliva priseljevanja po 2. svetovni vojni na družbeno sestavo prebivalstva Slovenije.

1 ______
2 ______""",
          ["(2) dve od: zmanjšan delež Slovencev; povečan delež neslovenskega prebivalstva / prebivalstva islamske / "
           "pravoslavne vere; zmanjšan delež katolikov; večji delež zaposlenih v sekundarnem sektorju; nižja "
           "izobrazbena sestava; pestrejša jezikovna sestava; večja narodnostna / verska pestrost"]),
        Q(SLO, 2, """Na sliki 9 v barvni prilogi je prikazano število prebivalcev Slovenije, ki so se ob popisu leta 2002 opredelili za pripadnike treh narodnih manjšin v Sloveniji. Imenujte manjšino, ki je v legendi označena s črko A, in opišite eno pravico, ki jo imajo pripadniki avtohtonih narodnih manjšin v Sloveniji.

Manjšina (A): ______
Opis: ______""",
          ["(1) Italijani / italijanska manjšina",
           "(1) ena od: dvojezični napisi na območjih, kjer živijo; izobraževanje / šole v materinščini; predstavnik v "
           "parlamentu / občinskem svetu; delovanje organizacij / društev; izdaja časopisov / mediji v maternem "
           "jeziku; uradi in javne storitve v maternem jeziku; gojenje odnosov z matično državo"],
          slika="Slika 9 (barvna priloga): zemljevid Slovenije s krogi, velikimi po številu pripadnikov treh manjšin "
                "(A modra, B rumena, C rdeča). Modri krogi (A) so zgoščeni v Slovenski Istri, rumeni (B) v Prekmurju, "
                "rdeči (C) so razpršeni po vsej državi."),
        Q(SLO, 2, """Napišite vrsto selitev glede na prevladujoč vzrok za izseljevanje iz Slovenije neposredno po 2. svetovni vojni in opišite dva razloga za te selitve.

Vrsta selitev: ______
Opis:
1 ______
2 ______""",
          ["(2) politične selitve; opis, dve od: izselitev nemške manjšine ob koncu vojne; izseljevanje nasprotnikov "
           "nove oblasti / političnega sistema / komunizma / socializma; nestrinjanje s političnim sistemom / "
           "preganjanje političnih nasprotnikov; izseljevanje Italijanov iz obalnih mest po določitvi meje med "
           "Jugoslavijo in Italijo"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka."),
    ]),
    R("Slovenija – pokrajine 1", [
        Q(POK, 2, "Na sliki 3 v okvirček vpišite T, kjer je Triglav, in G, kjer je Grintovec.",
          ["(2) T v levem okvirčku (v Julijskih Alpah), G v desnem okvirčku (v Kamniško-Savinjskih Alpah)"],
          slika="Slika 3: reliefni zemljevid severozahodne Slovenije s tremi okvirčki: levi v Julijskih Alpah, srednji "
                "nad Jesenicami v Karavankah, desni severno od Kranja v Kamniško-Savinjskih Alpah."),
        Q(POK, 2, """Dopolnite trditvi tako, da pri vsaki vpišete ustrezno ime ene ali dveh Alpskih pokrajin.

Alpska pokrajina, kjer potekajo tudi smučarski teki na Pokljuki, se imenuje ______.
Jezersko leži na stiku med ______ in ______.""",
          ["(1) Julijske Alpe", "(1) Karavankami in Kamniško-Savinjskimi Alpami"]),
        Q(POK, 2, """Na sliki 4 sta s črkama A in B označena klimograma dveh slovenskih krajev v Alpskih pokrajinah. Eden je v Zgornjesavski dolini, drugi pa v dolini ob srednjem toku Soče. Izpišite črko klimograma, ki prikazuje podnebje kraja, ki leži v Zgornjesavski dolini, in opišite vzrok za razlike v temperaturah med krajema.

Črka klimograma: ______
Opis: ______""",
          ["(1) B",
           "(1) za Zgornjesavsko dolino, ena od: manjši vpliv morja / višja nadmorska višina / pogostejši temperaturni "
           "obrat / bolj izrazit temperaturni obrat"],
          dodatno="Upoštevamo tudi rešitve, ki se nanašajo na dolino ob srednjem toku Soče.",
          slika="Slika 4: klimogram A ima zelo veliko padavin (do okoli 250 mm na mesec) in višje temperature (julij "
                "okoli 20 °C); klimogram B ima manj padavin (okoli 50–160 mm na mesec) in nižje temperature (julij "
                "okoli 16 °C, zima pod 0 °C)."),
        Q(POK, 2, "Primerjajte kamninsko zgradbo Karavank in Kamniško-Savinjskih Alp ter pojasnite njen vpliv na "
                  "gostoto rečne mreže.",
          ["(2) ena od:",
           "• Zaradi večjega deleža neprepustnih kamnin / paleozojskih glinavcev / skrilavcev je rečna mreža v "
           "Karavankah gostejša.",
           "• Zaradi manjšega deleža prepustnih / karbonatnih kamnin / apnenca je rečna mreža v Karavankah gostejša."],
          dodatno="Za popolno pojasnitev 2 točki, za samo opis 1 točka. Upoštevamo tudi rešitve, ki se nanašajo na "
                  "Kamniško-Savinjske Alpe."),
        Q(POK, 2, "Z opisom vzroka in posledice pojasnite družbenogeografski dejavnik, ki je prispeval k razvoju mesta "
                  "Tržič.",
          ["(2) ena od:",
           "• Zaradi lege ob cesti na prelaz Ljubelj so se razvile dejavnosti prometne oskrbe.",
           "• Zaradi lege ob poti Ljubljana–Celovec je imel dobro dostopnost.",
           "• Zaradi bližine prelaza Ljubelj so se razvile oskrbne dejavnosti.",
           "• Zaradi dobre prometne lege so se razvile številne dejavnosti / industrija.",
           "• Zaradi razvoja čevljarske industrije se je v mestu povečalo število prebivalcev.",
           "• Zaradi politike policentričnega razvoja se je povečalo število delovnih mest / se je razvila industrija …"],
          dodatno=POJ2),
    ]),
    R("Slovenija – pokrajine 2", [
        Q(POK, 2, """Imenujte mesto, ki je na sliki 10 v barvni prilogi označeno s črko A, in reko, ki je označena s črko B.

A (mesto): ______
B (reka): ______""",
          ["(1) Sežana", "(1) Dragonja"],
          slika="Slika 10 (barvna priloga): zemljevid Tržaškega zaliva, Krasa in Slovenske Istre; A kaže na mesto na "
                "Krasu severovzhodno od Trsta, B na reko na jugu Slovenske Istre ob meji s Hrvaško."),
        Q(POK, 2, """Opišite demografsko značilnost, po kateri se Brkini razlikujejo od Vipavske doline, in hidrološko značilnost, po kateri so podobni Vipavski dolini.

Opis (demografska značilnost): ______
Opis (hidrološka značilnost): ______""",
          ["(1) demografska značilnost, ena od: nižji naravni prirastek / nižja rodnost; manjše število prebivalcev / "
           "zmanjševanje števila prebivalcev; več starejšega prebivalstva / manj mlajšega prebivalstva; območje "
           "odseljevanja; redkejša poselitev",
           "(1) hidrološka značilnost, ena od: površinski rečni tok; reke poplavljajo; gostejša rečna mreža; podoben "
           "rečni režim / dežni rečni režim; jadransko povodje"],
          dodatno="Upoštevamo tudi rešitve, ki se nanašajo na Vipavsko dolino."),
        Q(POK, 2, """Imenujte tip podeželskega naselja, ki je značilen za pokrajino, prikazano na sliki 11 v barvni prilogi. Pri trditvah, ki se nanašata na Goriška brda, obkrožite DA, če je trditev pravilna, ali NE, če je napačna.

Tip podeželskega naselja: ______
Zaradi depopulacije je vse več opuščenih vinogradov in sadovnjakov. DA NE
Goriška brda so z južne strani odprta za podnebne vplive z morja, s severozahodne strani pa so izpostavljena burji. DA NE""",
          ["(2) ena od: razloženo naselje / gručasta vas; NE; NE"],
          dodatno=TRI,
          slika="Slika 11 (barvna priloga): Goriška brda – gričevje z vinogradi, posamezne hiše in manjše skupine hiš "
                "na slemenih."),
        Q(POK, 2, """Slika 5 prikazuje kamninsko zgradbo ene od Obsredozemskih pokrajin. Imenujte tip prsti, ki je značilen za to pokrajino, in pojasnite vpliv te prsti na poljedelstvo.

Tip prsti: ______
Pojasnitev: ______""",
          ["(1) ena od: jerovica / jerina / terra rossa / rjava pokarbonatna (prst)",
           "(1) pojasnitev, ena od:",
           "• Zaradi vsebnosti železovih oksidov (organskih snovi) je jerovica primerna za rast nekaterih kulturnih "
           "rastlin (vinske trte, zelenjave).",
           "• Poljedelstvo je možno na dnu vrtač / v delanih vrtačah, kjer je prst debelejša.",
           "• Padavine so iz rjave pokarbonatne prsti sprale karbonate / baze, zato je prst manj primerna za "
           "poljedelstvo.",
           "• Plitve prsti slabše zadržujejo vodo / so manj primerne za poljedelstvo.",
           "• Zaradi velike količine skeletnih delcev so manj primerne za poljedelstvo / obdelavo."],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk.",
          slika="Slika 5: stolpčni graf kamnin: močno prevladuje apnenec (okoli 75 %), malo je fliša in dolomita – "
                "zgradba Krasa."),
        Q(POK, 2, """Pojasnite dve spremembi po izgradnji drugega tira železniške proge med Koprom in Divačo.

1 ______
2 ______""",
          ["(2) dve od:",
           "• Ker bo proga bolj pretočna, bo peljalo več vlakov na dan / se bo čas potovanja skrajšal.",
           "• Drugi tir bo omogočil prevoz več vlakov in s tem povečanje zmogljivosti pretovora v Luki Koper / bo Luka "
           "Koper postala bolj konkurenčna drugim pristaniščem.",
           "• Zaradi povečanega pretovora v Luki Koper se bo povečala možnost zaposlitve / večja bo gospodarska rast / "
           "se bodo razvijale druge gospodarske dejavnosti.",
           "• Drugi tir bo omogočil boljšo / hitrejšo povezavo Luke Koper z zaledjem / z notranjostjo države / z "
           "drugimi evropskimi državami, kar pomeni več tranzita / večjo gospodarsko rast / razvoj mest ob progi.",
           "• Z izgradnjo drugega tira se bo cestni promet preusmeril na železnico in s tem pozitivno vplival na okolje "
           "(manjše onesnaževanje zraka / manj izpustov CO₂) …"],
          dodatno="Za dve pravilni pojasnitvi 2 točki, za eno pojasnitev ali dva opisa 1 točka."),
    ]),
]

RAZ2 = {
    1: "Ko se ljudje zaposlijo zunaj kmetijstva, opuščajo obdelavo: njive in travniki se zaraščajo, gozd se širi, "
       "podeželje se prazni in stara.",
    2: "Najvišji deleži so v revnih afriških državah, najnižji v razvitih – karta kaže delež kmetijstva v BDP.",
    3: "A je v Sibiriji: tam kmetovanje omejujejo mraz, kratka vegetacijska doba, zamrznjena tla in revne, sprane prsti.",
    4: "Na sliki so velikanske njive, ki jih žanje vrsta kombajnov – to je intenzivno, močno mehanizirano poljedelstvo.",
    5: "Pri velikih monokulturah s težkimi stroji in kemikalijami se prst izčrpava, zbija in onesnažuje, gnojila "
       "pridejo v vodo, golo polje pa odnaša veter.",
    6: "Razvite države pridelajo več na manjši površini, ker imajo večji hektarski donos: boljše sorte, gnojila, "
       "namakanje, rastlinjake in sodobno tehnologijo.",
    7: "Doline v Julijskih Alpah je najbolj preoblikoval ledenik v pleistocenu. Vrhove gradi apnenec (in dolomit).",
    8: "Ledeniške in rečne doline sta oblikovali erozija in akumulacija (C), lapor in glina v gričevju hitro "
       "preperevata (D). Pohorje se je dvignilo v terciarju, kotline pa so zasute s kvartarnim prodom.",
    9: "Neprepustno gričevje s plazovi je območje 3 (Slovenske gorice), vršaj z rodovitno prstjo pa 4 (Dravsko polje).",
    10: "Alpe so nastale, ko Afriška (Jadranska) plošča pritiska ob Evrazijsko: kamnine so se v terciarju nagubale "
        "in dvignile. Dvigovanje in potresi trajajo še danes.",
    11: "A je rečna terasa. V ledenih dobah so reke nasipale prod, v toplih obdobjih so se vanj vrezale; ob večkratni "
        "menjavi so nastale terase na več višinah.",
    12: "Slovenija ima nizko rodnost, naravni prirast okoli 0 ‰ in prevladuje zrelo (staro) prebivalstvo. Migracijski "
        "saldo je pozitiven.",
    13: "Največ zamejskih Slovencev živi v Italiji, ne na Madžarskem (NE). Na Koroškem v Avstriji so slovenske srednje "
        "šole (DA). Podjuna je na avstrijskem Koroškem, ne v Italiji (NE).",
    14: "Priseljenci iz drugih jugoslovanskih republik so zmanjšali delež Slovencev in katolikov ter povečali "
        "narodnostno, jezikovno in versko pestrost; večinoma so delali v industriji.",
    15: "Modri krogi so ob obali v Slovenski Istri, kjer živi italijanska manjšina (A). Avtohtone manjšine imajo "
        "dvojezične napise, šole in medije v maternem jeziku ter predstavnika v državnem zboru.",
    16: "Po vojni so bile selitve predvsem politične: odšli so Nemci, Italijani z obale in nasprotniki komunistične "
        "oblasti.",
    17: "Triglav je v Julijskih Alpah (levi okvirček), Grintovec v Kamniško-Savinjskih Alpah (desni okvirček).",
    18: "Pokljuka je v Julijskih Alpah. Jezersko leži med Karavankami in Kamniško-Savinjskimi Alpami.",
    19: "Zgornjesavska dolina (B) je hladnejša in bolj suha: leži višje, je dlje od morja in ima pogost temperaturni "
        "obrat. Ob Soči (A) se pozna vpliv morja, zato je topleje in več dežuje.",
    20: "Karavanke so iz več neprepustnih kamnin (paleozojski skrilavci, glinavci), zato voda odteka po površju in je "
        "rečna mreža gostejša. Kamniško-Savinjske Alpe so večinoma iz prepustnega apnenca.",
    21: "Tržič se je razvil na poti čez Ljubelj proti Celovcu: tam so bile prometne in oskrbne dejavnosti, nato "
        "obrt in čevljarska industrija. Pojasni vzrok in posledico.",
    22: "Mesto A na Krasu je Sežana, reka B na meji s Hrvaško je Dragonja.",
    23: "Brkini se praznijo in starajo (redka poselitev, odseljevanje), Vipavska dolina pa ne. Oboje je iz fliša, zato "
        "imata gosto površinsko rečno mrežo.",
    24: "V Goriških brdih so razložena naselja in manjše gruče na slemenih. Vinogradi niso opuščeni, saj je "
        "vinogradništvo donosno (NE), burja pa tam ni značilna (NE).",
    25: "Kras je iz apnenca, na njem nastaja jerovica (terra rossa). Je plitva in skeletna, zato je poljedelstvo "
        "možno le v vrtačah, kjer je prst debelejša; uspeva vinska trta (teran).",
    26: "Drugi tir poveča zmogljivost proge: Luka Koper lahko pretovori več blaga, postane konkurenčnejša, nastanejo "
        "delovna mesta, del tovora pa se s cest preseli na železnico.",
}
