# Geografija, jesenski rok 2024, 2. izpitni dan (M242-501-2-1, M242-501-2-2, navodila M242-501-2-3)
LETO = 2024
ROK = "jesenski"
IZVEDBA = 2
DATUM = "29. avgust 2024"
RIC = {
    "pola1": "https://www.ric.si/mma/M242-501-2-1.pdf/2025040611044653/?m=1743930286",
    "pola2": "https://www.ric.si/mma/M242-501-2-2.pdf/2025040611045026/?m=1743930291",
    "ocenjevanje": "https://www.ric.si/mma/M242-501-2-3.pdf/2025040611044720/?m=1743930287",
}

POJ2 = "Za popolno pojasnitev 2 točki, za samo opis 1 točka."
POJ1 = "Za popolno pojasnitev 1 točka, za samo opis 0 točk."

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 1: Obča geografija – Regionalna geografija sveta in Evrope
# ---------------------------------------------------------------------------------------------------------------
POLA1 = [
    R("Obča", [
        Q(OBCA, 2, "Imenujte podnebna tipa, ki prevladujeta v mrzlem pasu.\n\n1 ______\n2 ______",
          ["(1) ena od: polarno podnebje / podnebje večnega ledu in snega",
           "(1) ena od: tundrsko podnebje / subpolarno podnebje"]),
        Q(OBCA, 2, "Obkrožite dva vzroka, ki vplivata na izmenjavo letnih časov.",
          ["(2) B; E"],
          izbire=["razlike v zračnem tlaku", "nagnjenost navidezne Zemljine osi", "geografska dolžina",
                  "rotacija Zemlje", "revolucija Zemlje"]),
        Q(OBCA, 2, """Klimogram na sliki 1 prikazuje značilnosti enega izmed podnebnih tipov v Avstraliji. Obkrožite območje Avstralije, za katero je najbolj značilen, in opišite vzrok za večjo količino padavin med majem in avgustom.

jugovzhod · severovzhod · jugozahod · severozahod
Opis: ______""",
          ["(1) jugozahod",
           "(1) ena od:", "• (potujoči) cikloni / depresije", "• premik polarne fronte",
           "• večji vpliv zahodnih vetrov", "• ciklonske padavine", "• bližina polarne fronte"],
          slika="Slika 1: klimogram (883 mm): temperatura od okoli 24 °C januarja in februarja do okoli 13 °C julija; "
                "padavine z izrazitim viškom od maja do avgusta (okoli 150–180 mm), poleti (december–februar) skoraj "
                "brez padavin."),
        Q(OBCA, 2, "Primerjajte vzhodne in zahodne obale celin v tropskem pasu ter pojasnite vzrok za večjo količino "
                   "padavin na vzhodnih obalah.",
          ["(2) ena od:",
           "• V tropskem pasu pihajo vetrovi iz vzhodne smeri (pasati), zato prinašajo iznad oceanov vlažen zrak.",
           "• Zahodne obale so pod manjšim vplivom vlažnih vetrov, ker prevladujejo vetrovi iz vzhodne smeri.",
           "• Ker v tropskem pasu prevladujejo vzhodni vetrovi, se večina vlage izcedi, preden dosežejo zahod celine.",
           "• Vzhodne obale so pod vplivom toplih morskih tokov, ki povzročijo večje izhlapevanje.",
           "• Nekatere dele zahodnih obal oblivajo hladni morski tokovi, zato je tam izhlapevanje manjše."],
          dodatno=POJ2),
        Q(OBCA, 2, "Navedene pojme povežite v krajše vsebinsko smiselno besedilo, ki pojasnjuje podnebne spremembe: "
                   "temperatura, kratkovalovno sevanje, ogljikov dioksid, Zemljino sevanje, toplota.",
          ["(2) Primera rešitve:",
           "• Sonce s kratkovalovnim sevanjem segreva Zemljino površje. Zemlja seva toploto (toplotne žarke). Zaradi "
           "povečanega deleža ogljikovega dioksida se več toplote zadrži v atmosferi. Zato temperatura narašča.",
           "• Kratkovalovno sevanje Sonca ogreva Zemljino površje, ki oddaja / seva toploto. Ker vedno večja "
           "koncentracija ogljikovega dioksida v atmosferi preprečuje običajno oddajanje Zemljine toplote, "
           "temperatura ozračja narašča. …"],
          dodatno="Za smiselno uporabljenih pet pojmov 2 točki, za smiselno uporabljene štiri ali tri pojme 1 točka."),
    ]),
    R("Svet 1", [
        Q(SVET, 2, """Na sliki 6 v barvni prilogi so s črkami A, B in C označene pokrajine v Aziji. Imenujte jih.

A ______
B ______
C ______""",
          ["(2) A: Malajski polotok; B: Kitajsko nižavje / Severno kitajsko nižavje / Veliko kitajsko nižavje / Vzhodno "
           "kitajsko nižavje; C: Dekanska planota / Dekanski polotok / Indijski polotok / Dekan"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve ali eno 1 točka.",
          slika="Slika 6 (barvna priloga): reliefni zemljevid Azije. A je na ozkem polotoku v jugovzhodni Aziji, B v "
                "nižavju na vzhodu Kitajske, C na osrednjem delu Indijskega polotoka."),
        Q(SVET, 2, """Imenujte prevladujoč notranji preoblikovalni proces, ki je vplival na nastanek reliefne enote, ki je na sliki 2 označena s črko D, in napišite geološko obdobje nastanka te reliefne enote.

Prevladujoč proces: ______
Geološko obdobje: ______""",
          ["(1) ena od: (alpidsko) gubanje / (alpidska) orogeneza / subdukcija / podrivanje / tonjenje ene plošče "
           "pod drugo",
           "(1) ena od: kenozoik / terciar"],
          slika="Slika 2: reliefni zemljevid Južne Amerike; puščica D kaže na gorovje ob zahodni obali (Andi)."),
        Q(SVET, 2, "Obkrožite črki pred pravilnima trditvama o reliefu najstarejšega dela Severne Amerike.",
          ["(2) B; D"],
          izbire=["Na Kanadskem ščitu so se oblikovala številna jezera, ki niso zelo globoka.",
                  "Severovzhodni del Severne Amerike je uravnan in delno potopljen.",
                  "Je pomembna reliefna ločnica, ki vpliva na podnebje vzhodne polovice ZDA.",
                  "Površje je bilo dvignjeno že v predkambriju."]),
        Q(SVET, 2, "S pomočjo slike 7 v barvni prilogi pojasnite vpliv reliefa na slabše pogoje za kmetijstvo v Veliki "
                   "kotlini v primerjavi z Osrednjim nižavjem v Severni Ameriki.",
          ["(2) ena od:",
           "• Reliefna zaprtost preprečuje vlažnim zračnim masam dostop do Velike kotline.",
           "• Reliefna zaprtost povzroča sušno podnebje.", "• Zaradi padavinske sence je tam padavin manj.",
           "• Zaradi visokih gora na zahodu je v Veliki kotlini majhna količina padavin / je podnebje sušno.",
           "• Zaradi visoke nadmorske višine so temperature nižje / je hladneje. …"],
          dodatno=POJ2,
          slika="Slika 7 (barvna priloga): prerez Severne Amerike od zahoda proti vzhodu: Kalifornijsko podolje, Sierra "
                "Nevada, Velika kotlina (puščavska, med gorami), Skalno gorovje, Osrednje nižavje (zeleno, obdelano), "
                "Velika jezera in Apalači."),
        Q(SVET, 2, """Pojasnite vzrok za naravno nesrečo, opisano v besedilu.

»Japonska: dežela sonca, pa tudi visoko v nebo segajočih nebotičnikov, ki skrivajo veliko najbolj moderne tehnologije, kot so ogromne podloge iz gume in jekla ter hidravlični sistemi za ublažitev sunkov. Japonska obala pa je posejana z neverjetno visokimi valobrani in dobro označenimi potmi za beg. Samo takšna opreznost ter seveda redno ponavljajoče se vaje ravnanja so Japonsko spremenile v državo, ki je bila v današnjem svetu nedvomno najbolj pripravljena na katastrofo.«""",
          ["(2) ena od:",
           "• Zaradi lege na stiku litosferskih plošč je tam veliko potresov.",
           "• Zaradi lege na ognjenem obroču je tam veliko potresov.",
           "• Zaradi lege v bližini subdukcije Tihooceanske plošče pod Kitajsko / Evrazijsko tektonsko ploščo je tam "
           "veliko potresov.",
           "• Zaradi potresov obalo ogrožajo cunamiji / popotresni valovi. …"],
          dodatno=POJ2),
    ]),
    R("Svet 2", [
        Q(SVET, 2, """Imenujte obliko kmetijstva glede na finančni vložek, ki je prikazana na sliki 3, in obkrožite pokrajino, za katero je značilna ta oblika.

Oblika: ______
Sahel · Kongovska kotlina · Medmorska Amerika""",
          ["(1) ekstenzivno (kmetijstvo) / ekstenzivna (živinoreja) / ekstenzivna (govedoreja)", "(1) Sahel"],
          slika="Slika 3: črno-bela fotografija črede suhega goveda z dolgimi rogovi na suhem pašniku z redkim drevjem."),
        Q(SVET, 2, "Obkrožite črki pred pravilnima trditvama.",
          ["(2) B; D"],
          izbire=["Z ustanovitvijo »posebnih gospodarskih con« je Kitajska po letu 1980 želela v državo privabiti "
                  "okoljsko manj obremenjujočo industrijo.",
                  "Japonski gospodarski čudež je posledica vlaganja v sodobno tehnologijo in izobraževanje.",
                  "Najpomembnejši razlog za zmanjševanje pomena industrijskega pasu južno od Velikih jezer v ZDA je "
                  "bila konkurenca podjetij iz Kanade.",
                  "V Braziliji je industrija najbolj razvita v regiji Jugovzhod."]),
        Q(SVET, 1, "Slika 4 prikazuje območji z različnim razvojem industrije v ZDA. Imenujte območje, označeno s črko B.",
          ["(1) ena od: sončni pas / območje nove industrije / novi industrijski pas"],
          slika="Slika 4: zemljevid ZDA. A (temno) so zvezne države ob Velikih jezerih in na severovzhodu, B (sivo) "
                "zvezne države na jugu in zahodu od Kalifornije do Floride; posebej so označeni Apalači."),
        Q(SVET, 2, "Pojasnite vzrok za razvoj Silicijeve doline.",
          ["(2) ena od:",
           "• Zaradi zgostitve mlade / izobražene delovne sile / raziskovalcev se je razvila industrija visoke "
           "tehnologije / mikroelektronika.",
           "• Dotok kapitala je omogočil spodbujanje raziskav na področju mikroelektronike / industrije visoke "
           "tehnologije.",
           "• Zaradi bližine univerz je veliko izobražene delovne sile.",
           "• Hiter tehnološki razvoj je pritegnil veliko kapitala. …"],
          dodatno=POJ2),
        Q(SVET, 3, """S pomočjo slike 8 v barvni prilogi imenujte azijsko državo, ki je največja svetovna pridelovalka čaja. Pojasnite vpliv oblike kmetijstva, v katero sodi pridelava čaja, na revščino v Afriki.

Država: ______
Pojasnitev: ______""",
          ["(1) Kitajska",
           "(2) ena od:",
           "• Lastniki plantaž so večinoma tujci / velike korporacije, ki prejmejo najvišji delež dobička od prodaje "
           "pridelka.",
           "• Zaradi širjenja plantaž ostane manj obdelovalnih površin za samooskrbo domačega prebivalstva.",
           "• Intenzivno / monokulturno kmetijstvo pomeni velik pritisk na vodne vire, ki jih lahko zmanjka za "
           "revnejše prebivalstvo.",
           "• Zaradi (delovno) intenzivnega kmetijstva potrebujejo veliko poceni delovne sile.",
           "• Plantažno kmetijstvo zagotavlja delovna mesta / zaposlitev in s tem zmanjšuje revščino.",
           "• Z uveljavljanjem pravične trgovine se zmanjšuje revščina prebivalstva na teh območjih."],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 2 točki, za samo opis 1 točka.",
          slika="Slika 8 (barvna priloga): zemljevid sveta s pridelavo hrane in zaposlenimi v kmetijstvu; znaki za "
                "glavne pridelke (žita, čaj, kava, kakav …) so veliki po obsegu pridelave."),
    ]),
    R("Evropa 1", [
        Q(EVR, 2, """V ustrezna polja križanke vpišite imeni gorovij, ki ju opisuje besedilo.

Vodoravno 1: Nastalo je v hercinski orogenezi in leži v Franciji (dve besedi).
Navpično 2: Največji del gorovja, ki je nastalo v alpidski orogenezi, leži v Romuniji.""",
          ["(1) Vodoravno 1: Centralni masiv", "(1) Navpično 2: Karpati"]),
        Q(EVR, 2, """Imenujte reliefni obliki, ki sta posledici kontinentalne poledenitve v Skandinavskem gorovju, in obkrožite energijski vir, ki je značilen za to gorovje.

Reliefni obliki: 1 ______ 2 ______
Energijski vir: nafta · voda · železova ruda · zemeljski plin""",
          ["(2) reliefni obliki, dve od: ledeniška dolina / U-dolina / fjord / uravnano / zbrušeno / planotasto površje "
           "/ fjell / jezerska kotanja / morena / morenski nasip / grbinasti otočki",
           "energijski vir: voda"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve ali eno 1 točka."),
        Q(EVR, 2, """Imenujte tip obale, ki je na sliki 9 v barvni prilogi označen s puščico, in opišite vpliv takšnih obal na gospodarstvo.

Tip obale: ______
Opis: ______""",
          ["(1) ena od: estuarski / lijakasti",
           "(1) ena od:", "• nastanek pristanišč", "• pristanišča so lahko globlje v notranjosti",
           "• pomorski / vodni / ladijski promet", "• razvoj industrije", "• možnost gradnje plimskih elektrarn"],
          slika="Slika 9 (barvna priloga): fizični zemljevid Evrope. Puščica kaže na ustje Labe ob Severnem morju. "
                "Črke: A na Islandiji, B na Baltskem ščitu (Finska in okolica), C v Srednji Evropi (Češki masiv), D v "
                "severni Afriki ob Sredozemlju in E v Panonski nižini oziroma Karpatih."),
        Q(EVR, 2, """Na sliki 9 v barvni prilogi so s črkami A, B, C, D in E označena nekatera območja v Evropi. Pri vsaki trditvi obkrožite črko tistega območja, na katero se nanaša trditev.

Spada v tektonsko neaktivna območja. A B C D E
Vzrok za vulkanizem na tem območju je razmikanje litosferskih plošč. A B C D E
V geološkem pogledu je najmlajše evropsko kopno. A B C D E
Tektonske sile so povzročile prelamljanje in nastanek grudastih gorstev. A B C D E""",
          ["(2) B; A; A; C"],
          dodatno="Za štiri pravilne trditve 2 točki, za tri ali dve 1 točka."),
        Q(EVR, 2, """Opišite nastanek Panonske kotline in pojasnite vpliv njene kamninske zgradbe na lastnost prsti.

Opis: ______
Pojasnitev: ______""",
          ["(1) opis, ena od: (tektonsko) ugrezanje / (tektonsko) ugrezanje v terciarju / (tektonsko) ugrezanje v "
           "alpidski orogenezi",
           "(1) pojasnitev, ena od:",
           "• Na sedimentih / puhlici je nastala debela / globoka prst / prst z debelim A-horizontom / humusnim "
           "horizontom.",
           "• Na puhlici nastaja zelo rodovitna prst / najbolj rodovitna prst / črna prst."],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk."),
    ]),
    R("Evropa 2", [
        Q(EVR, 1, "Med predlaganimi naslovi obkrožite tistega, ki najbolj ustreza sliki 10 v barvni prilogi.\n\n"
                  "Slovanski jeziki · Blokovska delitev držav · Vzhodna Evropa",
          ["(1) Slovanski jeziki"],
          slika="Slika 10 (barvna priloga): zemljevid Srednje in Vzhodne Evrope z območji, obarvanimi po posameznih "
                "jezikih (poljščina, češčina, slovaščina, ukrajinščina, ruščina, slovenščina, hrvaščina, srbščina, "
                "bolgarščina …); sivi državi A (Madžarska) in B (Romunija) sta brez barve."),
        Q(EVR, 2, """Imenujte jezikovni skupini, ki prevladujeta v državah, ki sta na sliki 10 v barvni prilogi označeni s črkama A in B.

A ______
B ______""",
          ["(1) A: ugrofinska", "(1) B: romanska"]),
        Q(EVR, 2, """S pomočjo slike 11 v barvni prilogi napišite DA pred pravilnima trditvama.

______ Države, ki so zadnje vstopile v EU, imajo nižji BDP na prebivalca po standardu kupne moči, kot je povprečje EU.
______ Regije z najvišjim BDP na prebivalca po standardu kupne moči pripadajo delu območja, ki predstavlja Modro banano.
______ Najvišji BDP na prebivalca po standardu kupne moči ima večina regij evropske populacijske osi.
______ V Švici je največ regij z visokim BDP na prebivalca po standardu kupne moči v EU.""",
          ["(2) DA pred prvo in drugo trditvijo"],
          slika="Slika 11 (barvna priloga): zemljevid evropskih regij po BDP na prebivalca po standardu kupne moči "
                "leta 2018 (EU = 100 %, od pod 65 % do 120 % in več). Najvišje vrednosti (temnozeleno) imajo regije od "
                "južne Anglije prek Beneluksa in zahodne Nemčije do severne Italije, najnižje (rdeče) regije v "
                "Bolgariji, Romuniji, na Hrvaškem, Poljskem in v Grčiji. Švica ni članica EU."),
        Q(EVR, 2, """Opišite en vzrok za izstop Združenega kraljestva iz EU in eno posledico, ki jo ima ta izstop za države EU.

Opis (vzrok): ______
Opis (posledica): ______""",
          ["(1) opis (vzrok), ena od:", "• visoki denarni prispevki v proračun EU", "• plačevanje birokratov / zaposlenih",
           "• evroskepticizem / nezaupanje v evropske institucije", "• nestrinjanje s politiko priseljevanja",
           "• nesprejemanje odločitev EU …",
           "(1) opis (posledica), ena od:",
           "• prost pretok blaga / storitev med EU in Združenim kraljestvom je ukinjen",
           "• obdavčevanje / carinjenje / sanitarni pregled blaga med EU in Združenim kraljestvom",
           "• ni več prostega pretoka potnikov med EU in Združenim kraljestvom",
           "• odseljevanje prebivalcev EU iz Združenega kraljestva / upad priseljevanja iz EU v Združeno kraljestvo",
           "• uporaba potnih listov med EU in Združenim kraljestvom",
           "• umikanje podjetij EU iz Združenega kraljestva …"]),
        Q(EVR, 3, """Pojasnite vpliv naravnih možnosti na kmetijstvo Irske. Opišite vzrok za zmanjšanje števila prebivalcev otoka Irske v obdobju, ki je na sliki 5 označeno z večjo puščico.

Pojasnitev: ______
Opis: ______""",
          ["(2) pojasnitev, ena od:",
           "• Plitve prsti se hitro izčrpajo in so primerne za manj zahtevne kmetijske kulture.",
           "• Slabo rodovitne prsti so manj primerne za kmetijstvo.",
           "• Močvirnata / barjanska / vlažna tla / namočene prsti so za poljedelstvo neuporabne.",
           "• Zaradi oceanskega podnebja / vlažnega podnebja / milih zim / travnatih površin so usmerjeni pretežno v "
           "živinorejo. …",
           "(1) opis, ena od:", "• pomanjkanje hrane / krompirjeva lakota", "• umiranje ljudi",
           "• stradanje prebivalstva", "• slab gospodarski razvoj", "• izseljevanje / ekonomske migracije …"],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 2 točki, za samo opis 1 točka.",
          slika="Slika 5: graf števila prebivalcev otoka Irske (v milijonih) 1800–2020. Število naraste do okoli 8 "
                "milijonov okoli leta 1840, nato (velika puščica) strmo pade do leta 1900 in ostane nizko do okoli "
                "1960; označena je samostojnost Irske (1922) ter delitev na Republiko Irsko in Severno Irsko."),
    ]),
]

RAZ1 = {
    1: "V mrzlem pasu sta polarno podnebje (večnega ledu in snega) in tundrsko (subpolarno) podnebje.",
    2: "Letni časi nastanejo, ker Zemlja kroži okoli Sonca (revolucija) z nagnjeno osjo, zato se kot sončnih žarkov "
       "čez leto spreminja. Rotacija povzroča dan in noč.",
    3: "Največ padavin je od maja do avgusta, ko je na južni polobli zima, poleti pa je suho – sredozemsko podnebje "
       "na jugozahodu Avstralije (Perth). Pozimi se polarna fronta pomakne proti severu in cikloni z zahodnimi "
       "vetrovi prinašajo dež.",
    4: "V tropskem pasu pihajo pasati z vzhoda: na vzhodnih obalah prinašajo vlažen zrak iznad toplega oceana, ob "
       "vzhodnih obalah tečejo tudi topli tokovi. Zahodne obale so v zavetrju, ob njih pa so hladni tokovi, zato so "
       "suhe. Pojasni vzrok in posledico.",
    5: "Sonce segreva površje s kratkovalovnim sevanjem, Zemlja pa oddaja toploto kot dolgovalovno (toplotno) "
       "sevanje. Ogljikov dioksid to sevanje zadržuje v ozračju (učinek tople grede), zato temperatura narašča. "
       "Uporabiti moraš vseh pet pojmov.",
    6: "A je Malajski polotok, B Kitajsko nižavje ob Rumeni in Modri reki, C Dekanska planota na Indijskem polotoku.",
    7: "Andi (D) so nastali s podrivanjem Nazca plošče pod Južnoameriško ploščo in gubanjem v alpidski orogenezi v "
       "terciarju (kenozoik).",
    8: "Najstarejši del Severne Amerike je Kanadski ščit: površje je bilo dvignjeno že v predkambriju (D), danes pa je "
       "uravnano in delno potopljeno (Hudsonov zaliv) (B). Jezera na ščitu so ledeniška in jih je veliko, a niso "
       "nujno plitva; reliefna ločnica za podnebje vzhoda ZDA pa so Apalači in Skalno gorovje, ne ščit.",
    9: "Velika kotlina leži med Sierro Nevado in Skalnim gorovjem: gore zadržujejo vlažen zrak s Pacifika, zato je "
       "kotlina v padavinski senci, suha in deloma puščavska, povrhu pa visoko in hladneje. Osrednje nižavje je "
       "odprto in dobi dovolj padavin.",
    10: "Japonska leži na ognjenem obroču, kjer se Tihooceanska in Filipinska plošča podrivata pod Evrazijsko. Zato so "
        "pogosti močni potresi in cunamiji, na katere so se pripravili s potresno varno gradnjo in valobrani.",
    11: "Čreda goveda na suhi paši kaže ekstenzivno, pašno živinorejo z malo vloženega denarja. Taka je značilna za "
        "Sahel, kjer je preveč suho za poljedelstvo.",
    12: "Japonski gospodarski čudež temelji na sodobni tehnologiji in izobraževanju (B). V Braziliji je industrija "
        "najbolj razvita na Jugovzhodu (São Paulo) (D). Posebne cone na Kitajskem so privabljale tuj kapital, ne "
        "okolju prijazne industrije, upad rjavega pasu ZDA pa je posledica konkurence Azije in prestrukturiranja.",
    13: "Območje B na jugu in zahodu ZDA je sončni pas (Sun Belt) – območje nove industrije visoke tehnologije, kamor se "
        "seli industrija iz starega industrijskega pasu (A).",
    14: "Silicijeva dolina se je razvila ob univerzi Stanford: veliko izobraženih ljudi in raziskovalcev, dotok "
        "tveganega kapitala in vojaška naročila so omogočili razvoj mikroelektronike. Pojasni vzrok in posledico.",
    15: "Največja pridelovalka čaja je Kitajska. Čaj raste na plantažah: dobiček gre tujim lastnikom, delavci imajo "
        "nizke plače, plantaže pa zasedajo zemljo, ki bi lahko pridelovala hrano – revščina se ohranja. Plantaže "
        "pa dajejo tudi delo, pravična trgovina pa lahko revščino zmanjša.",
    16: "Hercinsko gorovje v Franciji je Centralni masiv. Alpidsko gorovje, ki se večinoma razprostira v Romuniji, so "
        "Karpati.",
    17: "Kontinentalni ledeni pokrov je Skandinavsko gorovje zbrusil in uravnal (fjell), izdolbel U-doline, fjorde in "
        "jezerske kotanje ter pustil morene. Zaradi gora in obilnih padavin je značilen vir energije voda "
        "(hidroenergija).",
    18: "Puščica kaže lijakasto ustje (estuarij) Labe. V globokih estuarijih so lahko pristanišča daleč v notranjosti "
        "(Hamburg), zato se razvijata pomorski promet in industrija.",
    19: "Baltski ščit (B) je star in tektonsko miren. Islandija (A) leži na Srednjeatlantskem hrbtu, kjer se plošči "
        "razmikata, zato je vulkanska in geološko najmlajša. Češki masiv (C) je hercinsko gorstvo, ki ga je "
        "alpidska tektonika razlomila v grude.",
    20: "Panonska kotlina je nastala z ugrezanjem ob alpidski orogenezi v terciarju; nato so jo zasuli sedimenti "
        "Panonskega morja in puhlica. Na puhlici so nastale globoke, rodovitne črne prsti.",
    21: "Na zemljevidu so obarvana območja slovanskih jezikov, neslovanski državi (Madžarska, Romunija) pa sta sivi.",
    22: "V Madžarski (A) govorijo madžarščino, ki je ugrofinski jezik, v Romuniji (B) romunščino, ki je romanski jezik.",
    23: "Zadnje članice (Romunija, Bolgarija, Hrvaška) imajo BDP pod povprečjem EU (DA). Najbogatejše regije so v pasu "
        "Modre banane od Londona do Milana (DA). Švica ni članica EU, zato zadnja trditev ne velja.",
    24: "Britanci so izstopili zaradi evroskepticizma, visokih prispevkov v proračun in nasprotovanja priseljevanju. "
        "Posledica je konec prostega pretoka blaga in ljudi: carine, pregledi in potni listi.",
    25: "Irska ima vlažno oceansko podnebje z milimi zimami, prsti so mokrotne, plitve in barjanske, zato je bolj "
        "primerna za travnike in živinorejo kot za poljedelstvo. Strm upad prebivalstva po letu 1845 je posledica "
        "krompirjeve lakote, ki je povzročila smrt in množično izseljevanje.",
}

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 2: Obča geografija – Geografija Slovenije
# ---------------------------------------------------------------------------------------------------------------
POLA2 = [
    R("Obča", [
        Q(OBCA, 1, "S pomočjo slike 12 v barvni prilogi obkrožite črko pred besedilom, ki pravilno dopolnjuje poved.\n\n"
                   "Slika 12 prikazuje",
          ["(1) A"],
          izbire=["delež urbanega prebivalstva po svetu.", "delež zaposlenih v kmetijstvu.",
                  "delež pismenega prebivalstva."],
          slika="Slika 12 (barvna priloga): zemljevid sveta z deleži v petih razredih (od pod 20 % do 80 % in več) in "
                "velikimi mesti. Najvišji deleži so v Ameriki, Evropi in Avstraliji, najnižji v Afriki in južni Aziji."),
        Q(OBCA, 2, """Imenujte del mesta v gospodarsko manj razvitih državah, ki ga prikazuje slika 13 v barvni prilogi, in opišite dve demografski značilnosti takšnih delov mest.

Del mesta: ______
Opis: 1 ______ 2 ______""",
          ["(2) del mesta, ena od: barakarsko naselje / marginalno naselje / favela / slum / revna četrt",
           "opis, dve od:", "• velika gostota poselitve / gosta poseljenost", "• visoka rodnost / naravni prirastek",
           "• več mladega prebivalstva", "• brezposelnost", "• nizka stopnja izobrazbe / neizobraženo prebivalstvo",
           "• krajša življenjska doba / višja umrljivost", "• revščina", "• podhranjenost / lakota"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka.",
          slika="Slika 13 (barvna priloga): fotografija gosto stisnjenih barak s strehami iz pločevine."),
        Q(OBCA, 2, "Obkrožite črki pred trditvama, ki veljata za urbanizirana podeželska naselja.",
          ["(2) C; E"],
          izbire=["Najpogostejša so na območju gorskih in hribovitih pokrajin.",
                  "Ohranja se kulturna identiteta naselij.", "Značilne so dnevne migracije.",
                  "Glavni vir dohodka prebivalstva je kmetijstvo.",
                  "Nekatera so namenjena le za bivanje, zato jih imenujemo spalna naselja."]),
        Q(OBCA, 2, """Slika 1 prikazuje poslovno verigo globalnega podjetja za proizvodnjo čokoladnih izdelkov. Imenujte najpomembnejši razmestitveni dejavnik za lokacijo tovarn in latinskoameriško državo, v kateri so pisarne glavnih prodajnih mest.

Razmestitveni dejavnik: ______
Država: ______""",
          ["(1) tržišče / trg", "(1) ena od: Mehika / Kolumbija"],
          slika="Slika 1: zemljevid sveta z lokacijami podjetja za čokolado: sedež podjetja (Italija), obrati in "
                "tovarne v Evropi, ZDA, Braziliji in Aziji ter pisarne glavnih prodajnih mest, med drugim v Mehiki in "
                "Kolumbiji."),
        Q(OBCA, 1, "Pojasnite vzrok za selitev težke industrije iz gospodarsko razvitih držav v gospodarsko manj "
                   "razvite države.",
          ["(1) ena od:",
           "• Zaradi cenejše delovne sile / nižjih stroškov proizvodnje (nižjih davkov / nižjih cen energije) v manj "
           "razvitih državah je cena končnega izdelka nižja / je zaslužek podjetij višji / je izdelek na trgu bolj "
           "konkurenčen.",
           "• Težka industrija zaposluje manj izobraženo delovno silo / poceni delovno silo, te pa je več v manj "
           "razvitih državah.",
           "• Zaradi strožje okoljske zakonodaje industrijska proizvodnja nekaterih izdelkov v razvitih državah ni "
           "možna / je dražja.",
           "• V manj razvitih državah so na voljo surovine / energijski viri, ki jih težka industrija potrebuje za "
           "proizvodnjo.",
           "• V manj razvitih državah je manj stroga delovna zakonodaja, zato je delovna sila tam cenejša. …"],
          dodatno=POJ1),
        Q(OBCA, 2, """V legendi na sliki 14 v barvni prilogi, ki prikazuje Porurje leta 1840, sta s črkama A in B označena energijski vir in industrijska panoga, značilna za to pokrajino. K črki A napišite ime energijskega vira, k črki B pa industrijsko panogo. Pojasnite okoljsko posledico preobrazbe Porurja, ki se je začela v drugi polovici 20. stoletja.

A (energijski vir): ______
B (industrijska panoga): ______
Pojasnitev: ______""",
          ["(2) A: črni premog / premog; B, ena od: železarstvo / predelava železa / jeklarstvo / črna metalurgija / "
           "metalurgija / težka industrija",
           "pojasnitev, ena od:",
           "• Zaradi zapiranja premogovnikov / uporabe okolju bolj prijaznih energijskih virov je onesnaženost zraka / "
           "vode manjša.",
           "• Zaradi propada težke industrije / načrtne sanacije je več zelenih površin / rekreativnih površin.",
           "• Zaradi razvoja terciarnih dejavnosti / industrije visoke tehnologije se je spremenil videz mest.",
           "• Zaradi manjšega onesnaževanja se je povečala biodiverziteta."],
          dodatno="Za tri pravilne rešitve (energijski vir, industrijsko panogo in popolno pojasnitev) 2 točki, za "
                  "dve 1 točka.",
          slika="Slika 14 (barvna priloga): zemljevid Porurja okoli leta 1840 z reko Ruhr in mesti (Duisburg, Essen, "
                "Dortmund …); znaki A (premogovniki) so nanizani vzdolž doline Ruhra, znaki B (železarne) ob njih."),
    ]),
    R("Slovenija 1", [
        Q(SLO, 2, """Na sliki 2 so s črkami A, B in C označene tri reke. Imenujte jih.

A ______
B ______
C ______""",
          ["(2) A: Pivka; B: Savinja; C: Krka"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve ali eno 1 točka.",
          slika="Slika 2: senčen reliefni zemljevid Slovenije z rekami. A je reka na Notranjskem (pri Postojni), B reka, "
                "ki teče skozi Celjsko kotlino, C reka na Dolenjskem (skozi Novo mesto)."),
        Q(SLO, 2, """Skrbno preberite besedilo, ki opisuje nekatere značilnosti Save. Na črti spodaj napišite hidrološka pojma, ki ju ni mogoče razbrati iz besedila. Izbirajte med naslednjimi hidrološkimi pojmi: rečni sistem (rečje), porečje, povodje, rečni režim, razvodnica, pretok reke.

»Sava nastane s stekanjem rek, ki pritečejo iz Alpskih pokrajin. Območje, ki ga odmaka, obsega večji del Alpskih in Predalpskih pokrajin, sega pa tudi v Dinarskokraške in Obpanonske pokrajine. Vanjo se steka 8 večjih in več manjših pritokov, zato ima v spodnjem toku veliko vode (nad 200 m³/s). Pri Čatežu ima največ vode novembra in aprila, najmanj pa avgusta.«

1 ______
2 ______""",
          ["(1) povodje", "(1) razvodnica"]),
        Q(SLO, 2, """Hidrogram na sliki 3 prikazuje rečni režim ene izmed slovenskih rek. S kvadrati na sliki 4 so označene vodomerne postaje, v katerih merijo pretoke rek. Vpišite X v kvadrat na sliki 4, ki prikazuje značilnosti pretoka reke, prikazanega v hidrogramu na sliki 3, in imenujte prikazan rečni režim.

Rečni režim: ______""",
          ["(1) X v kvadratu desno spodaj (Čatež)", "(1) ena od: dežno-snežni / pluvialno-nivalni / mešani"],
          slika="Slika 3: hidrogram mesečnih pretokov (m³/s): visoko spomladi (aprila okoli 347) in jeseni (novembra "
                "okoli 369), najnižje avgusta (okoli 155). Slika 4: senčen zemljevid Slovenije s petimi kvadrati: "
                "dva na zahodu (Posočje), eden v Julijskih Alpah, eden na severovzhodu ob Muri in eden na jugovzhodu "
                "ob Savi."),
        Q(SLO, 2, "Obkrožite črki pred trditvama o slovenskem morju, ki sta napačni.",
          ["(2) A; E"],
          izbire=["Slanost morja je nekoliko višja od svetovnega povprečja in znaša okrog 34 ‰.",
                  "Slovenija ima le okoli 47 km obale, vendar se kljub majhnemu koščku Jadranskega morja uvršča med "
                  "pomorske države.",
                  "Slovensko morje je plitvi del Tržaškega zaliva in dosega globino med 36 in 38 m.",
                  "Temperaturna nihanja površinskega sloja morja so čez leto velika, saj se morje poleti ogreje tudi "
                  "čez 26 °C.",
                  "Razlika med plimo in oseko, ki je posledica privlačnosti Lune in deloma Sonca, je pogosto nad 1 m."]),
        Q(SLO, 2, "Slika 15 v barvni prilogi prikazuje jezera v eni izmed slovenskih pokrajin. Predvidite, kaj se bo "
                  "dogajalo s površino jezer, in pojasnite svoje predvidevanje.",
          ["(2) ena od:",
           "• Površina jezer se bo večala, ker bodo še naprej izkoriščali lignit / premog.",
           "• Površina se bo večala, ker se bo površje še naprej ugrezalo.",
           "• Površina se bo manjšala, ker bodo uporabljali uvožen premog, jezera pa bodo zasipali / zasipali s "
           "pepelom.",
           "• Površina se bo manjšala, ker bodo termoelektrarno ustavili, jezera pa bodo uredili / zasipali.",
           "• Površina bo enaka, ker ne bodo več kopali lignita.",
           "• Površina bo enaka, ker bo termoelektrarna prenehala delovati, jezera pa bodo uredili za rekreacijo."],
          dodatno=POJ2,
          slika="Slika 15 (barvna priloga): letalski posnetek Velenjskega jezera s termoelektrarno Šoštanj in hladilnimi "
                "stolpi ob obali."),
    ]),
    R("Slovenija 2", [
        Q(SLO, 2, """Med naštetimi zemljiškimi kategorijami obkrožite tisto, ki obsega največ kmetijskih zemljišč v Sloveniji, in imenujte kmetijsko panogo, ki je značilna za to zemljiško kategorijo.

travniki in pašniki · njive in vrtovi · trajni nasadi · druga kmetijska zemljišča
Kmetijska panoga: ______""",
          ["(1) travniki in pašniki", "(1) ena od: živinoreja / govedoreja"]),
        Q(SLO, 2, "S pomočjo slike 5 obkrožite črki pred pravilnima trditvama.",
          ["(2) B; D"],
          izbire=["Za območje, označeno s črko A, je značilno ekstenzivno poljedelstvo in staranje prebivalstva.",
                  "Za območje, označeno s črko A, je značilna suburbanizacija.",
                  "Za območje, označeno s črko B, je značilno krčenje gozdov.",
                  "Za območje, označeno s črko B, je značilno ogozdovanje in staranje prebivalstva."],
          slika="Slika 5: senčen reliefni zemljevid Slovenije. A je v okolici Ljubljane, B na Kočevskem."),
        Q(SLO, 2, """Slike 6, 7, 8 in 9 prikazujejo rabo tal v slovenskih pokrajinah. K vsaki sliki napišite ustrezno pokrajino. Izbirajte med naštetimi pokrajinami: Ljubljansko barje, Julijske Alpe, Goriška brda, Javorniki in Snežnik, Pomurska ravnina.

Slika 6: ______ Slika 7: ______
Slika 8: ______ Slika 9: ______""",
          ["(2) slika 6: Goriška brda; slika 7: Ljubljansko barje; slika 8: Javorniki in Snežnik; slika 9: Julijske Alpe"],
          dodatno="Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka.",
          slika="Slike 6–9: stolpčni grafi rabe tal (njive, vinogradi, sadovnjaki, travniki, pašniki, gozd, drugo). "
                "Slika 6: največ gozda (okoli 45 %), opazen delež vinogradov (okoli 15 %). Slika 7: največ travnikov "
                "(okoli 50 %), nekaj njiv in gozda. Slika 8: skoraj sam gozd (okoli 85 %). Slika 9: gozd (okoli 55 %), "
                "pašniki in drugo (skale, okoli 20 %)."),
        Q(SLO, 2, "S pomočjo slike 16 v barvni prilogi pojasnite prevladujočo lego vinogradov v Obpanonskih pokrajinah.",
          ["(2) ena od:",
           "• Zaradi višjih temperatur tam vinska trta bolje uspeva.",
           "• Zaradi prisojne lege vinogradi prejmejo več toplote.",
           "• Ker je trta toploljubna vrsta, so vinogradi na južni / prisojni strani gričevij.",
           "• Zaradi lege (vinogradov) v termalnem pasu je tam manj pozebe / megle / vlage.",
           "• Zaradi lege v termalnem pasu so vinogradi nad mejo inverzije.",
           "• Vinogradom ustrezajo višje in toplejše lege nad dnom dolin in ravnin. …"],
          dodatno=POJ2,
          slika="Slika 16 (barvna priloga): fotografija gričevja z vinogradom v terasah na prisojnem pobočju; dno dolin "
                "in osojna pobočja porašča jesensko obarvan gozd."),
        Q(SLO, 2, """S pomočjo besedila pojasnite vpliv podnebnih sprememb na spomladanske razmere v kmetijstvu v Sloveniji.

»Lanski februar (2020) je bil v državnem povprečju za 4,5 °C toplejši od tridesetletnega povprečja (1981−2010). V Ljubljani, denimo, je bila povprečna temperatura lani februarja 6,8 °C, kar je skoraj pet stopinj nad dolgoletnim povprečjem, lanski februar pa je bil najtoplejši februar v nizu podatkov. Letos februarja je padel drugi rekord. Medtem ko se običajno v tem delu leta najvišja temperatura zraka giblje med 5 in 10 °C, se je letos v večjem delu Slovenije konec februarja segrelo na okoli 20 °C. Meteorologi so na številnih merilnih mestih izmerili novo najvišjo temperaturo, najtopleje je bilo v Biljah pri Novi Gorici in Dolenjah pri Ajdovščini, 25,3 °C.«""",
          ["(2) ena od:",
           "• Zaradi zgodnje pomladi / toplih / milih zim začnejo kmetijske kulture prej rasti.",
           "• Zaradi zgodnje pomladi / toplih zim se rastna / vegetacijska doba začne prej.",
           "• Zgodnji začetek rastne dobe poveča nevarnost pozeb.",
           "• Zaradi višjih temperatur je večja nevarnost pomladanske suše / je potrebno namakanje.",
           "• Zaradi manjše količine snega so spomladi tla bolj sušna. …"],
          dodatno=POJ2),
    ]),
    R("Slovenija – pokrajine 1", [
        Q(POK, 2, """Imenujte mesto, ki je na sliki 10 označeno s črko A, in kraj s pomembnim železniškim križiščem, ki je označen s črko B.

Mesto: ______
Kraj z železniškim križiščem: ______""",
          ["(1) Ptuj", "(1) Pragersko"],
          slika="Slika 10: zemljevid prometnega omrežja Obpanonskih pokrajin (ceste in železnice). A je mesto ob Dravi "
                "na Dravsko-Ptujskem polju, B kraj na železniški progi jugozahodno od njega, kjer se proge razcepijo."),
        Q(POK, 2, """Pri vsaki trditvi obkrožite pokrajino, ki jo le-ta pravilno opisuje.

V pokrajini je delež zaposlenih v industriji po letu 1991 upadel, predvsem zaradi propada obrata tekstilne industrije.
Vzhodna Krška kotlina · Dravsko-Ptujsko polje · Pomurska ravnina

V pokrajini je veliko razloženih naselij.
Vzhodna Krška kotlina · Pomurska ravnina · Slovenske gorice""",
          ["(1) Pomurska ravnina", "(1) Slovenske gorice"]),
        Q(POK, 2, """Na sliki 17 v barvni prilogi je prikazana infrastruktura najznačilnejše oblike turizma v Obpanonskih pokrajinah. Opišite tri značilnosti te oblike turizma.

1 ______
2 ______
3 ______""",
          ["(2) tri od:", "• celoletni turizem", "• celoletna sezona / ni omejen na letni čas",
           "• namestitev ob termalnih izvirih / uporaba termalne vode", "• velika (največja) zasedenost ležišč",
           "• dolga (najdaljša) bivalna doba turistov", "• veliko (največje) povpraševanje turistov",
           "• veliko tujih turistov", "• zdravstvena dejavnost / objekti za zdravljenje in rehabilitacijo",
           "• bogata ponudba spremljajočih dejavnosti (preventivni programi, centri dobrega počutja, možnosti za "
           "rekreacijo itd.)",
           "• najuspešnejši del slovenske turistične ponudbe", "• poseben status v zdravstvenem sistemu Slovenije",
           "• velike naložbe v zadnjih nekaj letih", "• najvišji dohodki iz turizma", "• več starejših gostov",
           "• gosti iz vseh starostnih skupin"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka.",
          slika="Slika 17 (barvna priloga): letalski posnetek termalnega kopališča z zunanjimi bazeni, vodnimi "
                "toboggani in hotelom (Terme 3000 Moravske Toplice)."),
        Q(POK, 2, """Obkrožite obdobje, v katerem je Maribor doživljal prvi industrijski razcvet. Pojasnite vzrok za propad številnih industrijskih podjetij v mestu po letu 1991.

pred letom 1857 · 1857–1919 · 1920–1945 · 1946–1991
Pojasnitev: ______""",
          ["(1) 1857–1919",
           "(1) ena od:", "• Zaradi razpada Jugoslavije so mnoga med temi podjetji izgubila trg.",
           "• Zaradi tehnološke zastarelosti so bila podjetja manj konkurenčna.",
           "• Zaradi sprostitve uvoza so podjetja dobila močno konkurenco na domačem trgu.",
           "• Zaradi novih predpisov podjetja niso več ustrezala novi okoljski zakonodaji.",
           "• Zaradi tranzicije / prehoda v tržno gospodarstvo je bilo veliko špekulativnih nakupov / načrtnega "
           "izčrpavanja podjetij. …"],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk."),
        Q(POK, 2, "Pojasnite družbenogeografski vzrok za slabšo razvitost industrije v Halozah.",
          ["(2) ena od:",
           "• Zaradi prometne odmaknjenosti / obrobnosti / perifernosti / lege v bližini državne meje ni bilo vlaganj "
           "v razvoj industrije / se ni razvilo večje naselje.",
           "• Zaradi pomanjkanja kapitala niso gradili industrijskih obratov. …"],
          dodatno=POJ2),
    ]),
    R("Slovenija – pokrajine 2", [
        Q(POK, 2, """Imenujte veter, katerega smer je na sliki 11 prikazana s puščicami, in obkrožite njegovo značilnost.

Ime vetra: ______
Značilnosti: topel zrak se spušča · piha ponoči · veter je močan · sledi poslabšanje vremena · zrak je vlažen""",
          ["(1) ena od: pobočni veter / gornik / katabatski veter", "(1) piha ponoči"],
          slika="Slika 11: risba gorske doline s puščicami, ki kažejo gibanje zraka s pobočij in vrhov navzdol v "
                "dolino."),
        Q(POK, 2, "Opišite dva vzroka za hitro rast Velenja.\n\n1 ______\n2 ______",
          ["(2) dve od:", "• razvoj industrije", "• odprtje premogovnika / nahajališče lignita / razvoj rudarstva",
           "• možnosti zaposlitve / zaposlitev v premogovniku / v podjetju Gorenje", "• priseljevanje prebivalcev",
           "• priseljevanje mladega prebivalstva / višja rodnost …"]),
        Q(POK, 2, "Obkrožite črki pred pravilnima trditvama o Vzhodnem predalpskem hribovju.",
          ["(2) B; C"],
          izbire=["Zaradi oddaljenosti od morja pokrajina večinoma prejme letno manj kot 1000 mm padavin.",
                  "V tej pokrajini je železniško križišče Zidani Most, prečka pa ga avtocestni krak Slovenika.",
                  "Območja iz paleozojskih kamnin so bolj uravnana in bolj poseljena.",
                  "Veliko delovnih mest v preteklosti je pokrajini prinesel rudnik lignita v Trbovljah."]),
        Q(POK, 2, "Pojasnite vpliv ene izmed lastnosti prsti na prevladujočo rabo tal na najstarejših terasah v "
                  "Ljubljanski kotlini.",
          ["(2) ena od:",
           "• Zaradi kislih / spranih / plitvih prsti rastejo gozdovi.",
           "• Slabo rodovitne / kisle / plitve / sprane prsti so manj primerne za polja."],
          dodatno=POJ2),
        Q(POK, 2, """Imenujte pokrajino v Ljubljanski kotlini, v kateri leži največji del glavnega mesta Slovenije, in pojasnite vzrok za počasnejšo širitev mesta proti jugu.

Pokrajina: ______
Pojasnitev: ______""",
          ["(1) Ljubljansko polje",
           "(1) pojasnitev, ena od:", "• Zaradi ugrezanja tal na Ljubljanskem barju je tam gradnja draga.",
           "• Pogosto poplavljeno Ljubljansko barje je manj primerno za gradnjo / je razlog za gradnjo na robu barja.",
           "• Zaradi močvirja / barja / mokrotnosti tal je gradnja dražja / zahtevnejša.",
           "• Ker je območje Ljubljanskega barja v večjem delu zaščiteno, je gradnja tam onemogočena."],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk."),
    ]),
]

RAZ2 = {
    1: "Najvišji deleži v Ameriki, Evropi in Avstraliji ter najnižji v Afriki in južni Aziji ustrezajo deležu mestnega "
       "(urbanega) prebivalstva; mesta so označena posebej.",
    2: "Barakarska naselja (slumi, favele) so na obrobju velikih mest v manj razvitih državah. Zanje so značilni gosta "
       "poselitev, mlado prebivalstvo z visoko rodnostjo, revščina, brezposelnost in nizka izobrazba.",
    3: "Urbanizirana podeželska naselja so v okolici mest: prebivalci se vsak dan vozijo na delo v mesto (dnevne "
       "migracije), nekatera so le spalna naselja. Kmetijstvo ni več glavni vir dohodka, prvotna identiteta pa se "
       "izgublja.",
    4: "Tovarne čokolade so v bližini kupcev (trg), ne pridelovalcev kakava. Pisarne prodajnih mest v Latinski Ameriki "
       "so v Mehiki in Kolumbiji.",
    5: "V manj razvitih državah so delovna sila in energija cenejše, predpisi o okolju in delu pa milejši, zato je "
       "proizvodnja cenejša in dobiček večji.",
    6: "Porurje je zraslo na črnem premogu (A) in železarstvu oziroma jeklarstvu (B). Ko so premogovnike in železarne "
       "zaprli, se je onesnaženje zmanjšalo, opuščene površine pa so preuredili v parke in rekreacijska območja.",
    7: "A je Pivka pri Postojni, B Savinja, ki teče skozi Celjsko kotlino, C Krka na Dolenjskem.",
    8: "Iz besedila razberemo rečni sistem (pritoki), porečje (območje, ki ga reka odmaka), pretok (200 m³/s) in "
       "rečni režim (največ vode novembra in aprila). Ne izvemo pa, kateremu povodju Sava pripada (črnomorsko) in "
       "kje poteka razvodnica.",
    9: "Hidrogram ima dva viška (spomladi in jeseni) in nižek poleti – dežno-snežni režim spodnje Save. Tak pretok "
       "merijo na Čatežu ob Savi na jugovzhodu.",
    10: "Napačni sta A (slanost je okoli 37–38 ‰, ne 34 ‰) in E (razlika med plimo in oseko je okoli 0,5 m, le "
        "izjemoma več). Druge trditve so pravilne.",
    11: "Velenjska jezera so ugreznine nad izkopanim lignitom. Dokler bodo kopali, se bo površje ugrezalo in jezera se "
        "bodo večala; ko bodo premogovnik in termoelektrarno zaprli, se bodo ustalila ali jih bodo deloma zasuli. "
        "Napoved poveži z vzrokom.",
    12: "Največ kmetijskih zemljišč v Sloveniji so travniki in pašniki, ki so podlaga za živinorejo (govedorejo).",
    13: "Okolica Ljubljane (A) je območje suburbanizacije. Kočevsko (B) je redko poseljeno, prebivalstvo se stara, "
        "opuščena zemljišča pa se ogozdujejo.",
    14: "Goriška brda (6) imajo opazen delež vinogradov. Ljubljansko barje (7) ima največ travnikov. Javorniki in "
        "Snežnik (8) so skoraj ves gozd. Julijske Alpe (9) imajo gozd, pašnike in veliko neplodnih skalnih površin.",
    15: "Vinogradi so na prisojnih pobočjih gričevij v termalnem pasu: tam je več sonca, topleje in manj pozeb, ker se "
        "hladen zrak in megla zadržujeta na dnu dolin. Pojasni lego in njeno prednost.",
    16: "Tople zime in zgodnja pomlad pomenijo, da rastline prej odženejo in zacvetijo. Ker pa so spomladi še možne "
        "slane, je nevarnost pozebe večja; manj snega in več toplote povečata tudi nevarnost suše.",
    17: "A je Ptuj, najstarejše slovensko mesto ob Dravi. B je Pragersko, kjer se od proge Maribor–Zidani Most odcepi "
        "proga proti Ptuju in Ormožu.",
    18: "V Pomurju je po letu 1991 propadla tekstilna industrija (npr. Mura). Za Slovenske gorice so značilna razložena "
        "naselja po slemenih.",
    19: "Na sliki so terme – zdraviliški turizem ob termalnih vrelcih. Je celoleten, gostje ostajajo dlje, ima največ "
        "nočitev in prihodkov ter ponuja zdravljenje in velnes. Tri značilnosti prinesejo 2 točki.",
    20: "Maribor se je industrializiral po letu 1857, ko je dobil Južno železnico. Po letu 1991 je izgubil jugoslovanski "
        "trg, podjetja so bila tehnološko zastarela in nekonkurenčna, zato so propadla.",
    21: "Haloze so obmejne, prometno odmaknjene in brez večjega središča, zato vanje niso vlagali kapitala za "
        "industrijo. Pojasni vzrok in posledico.",
    22: "Puščice kažejo zrak, ki se ponoči ohladi na pobočjih in kot težji polzi v dolino – pobočni veter gornik "
        "(katabatski veter), ki piha ponoči.",
    23: "Velenje je hitro raslo po 2. svetovni vojni zaradi premogovnika lignita in industrije (Gorenje), ki sta dala "
        "delo; priseljevali so se mladi delavci. Dva vzroka prineseta 2 točki.",
    24: "Skozi Vzhodno predalpsko hribovje poteka železnica prek Zidanega Mosta in avtocesta (B). Paleozojske kamnine "
        "so manj odporne, zato je relief bolj uravnan in poseljen (C). Padavin je več kot 1000 mm, v Trbovljah pa so "
        "kopali rjavi premog, ne lignita.",
    25: "Najstarejše terase so zaradi dolgotrajnega izpiranja prekrite s kislimi, spranimi in slabo rodovitnimi "
        "prstmi, zato jih poraščajo gozdovi (Dobrave).",
    26: "Večji del Ljubljane leži na Ljubljanskem polju. Proti jugu se širi počasi, ker je tam Ljubljansko barje: tla "
        "se ugrezajo, so mokrotna in poplavna, gradnja je draga, del barja pa je zavarovan.",
}
