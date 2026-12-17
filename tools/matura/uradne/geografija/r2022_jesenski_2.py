# Geografija, jesenski rok 2022, 2. izpitni dan (M222-501-2-1, M222-501-2-2, navodila M222-501-2-3)
LETO = 2022
ROK = "jesenski"
IZVEDBA = 2
DATUM = "29. avgust 2022"
RIC = {
    "pola1": "https://www.ric.si/mma/M222-501-2-1.pdf/2023040312531568/?m=1680519195",
    "pola2": "https://www.ric.si/mma/M222-501-2-2.pdf/2023040312531543/?m=1680519195",
    "ocenjevanje": "https://www.ric.si/mma/M222-501-2-3.pdf/2023040312532393/?m=1680519203",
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
        Q(OBCA, 2, """Med naštetimi pojmi obkrožite podnebni element in opišite, kako se letna temperaturna amplituda spreminja z oddaljevanjem od morja.

POJMI: morski tokovi · zračni tlak in vetrovi · rotacija Zemlje · geografska širina
Opis: ______""",
          ["(1) zračni tlak in vetrovi", "(1) se povečuje / se veča / je večja"]),
        Q(OBCA, 2, "Obkrožite črki pred pravilnima trditvama.",
          ["(1) B", "(1) D"],
          izbire=["Relativno zračno vlago izražamo v g/m³.", "Hladen zrak sprejme manj vlage od toplega.",
                  "S segrevanjem zraka se zniža absolutna zračna vlaga.",
                  "Pri relativni zračni vlagi 100 % je zrak nasičen z vlago."]),
        Q(OBCA, 2, """Imenujte podnebni tip, katerega značilnosti prikazuje klimogram na sliki 1, in vrsto padavin glede na nastanek, ki prevladujejo v krajih s takšnim podnebjem.

Podnebni tip: ______
Vrsta padavin: ______""",
          ["(1) ena od: kontinentalno / celinsko polsuho podnebje / zmerno hladno", "(1) konvekcijske padavine"],
          slika="Slika 1: klimogram kraja na 345 m (308 mm padavin na leto): temperatura od okoli −18 °C pozimi do okoli "
                "21 °C julija, malo padavin z rahlim viškom poleti."),
        Q(OBCA, 2, """S pomočjo slike 7 v barvni prilogi imenujte vremenotvorno središče, pod vplivom katerega je zahodna polovica Evrope, in pojasnite vremensko situacijo nad Alpami.

Vremenotvorno središče: ______
Pojasnitev: ______""",
          ["(1) islandski ciklon / minimum / depresija",
           "(1) ena od:",
           "• Alpe so pod vplivom ciklona, zato je tam nizek zračni tlak / zračni tlak med 1000–1010 hPa / mb.",
           "• Alpe so pod vplivom ciklona, zato so tam padavine / tam dežuje / tam sneži.",
           "• Alpe so orografska ovira za ciklon, zato so padavine izdatnejše / močneje dežuje / sneži.",
           "• Ker so Alpe pod vplivom ciklona, so temperature nekoliko višje …"],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk.",
          slika="Slika 7 (barvna priloga): vremenska karta Evrope 20. 12. 2019 z izobarami (980–1020 hPa), frontami in "
                "simboli vremena. Nad severnim Atlantikom in zahodno Evropo so središča nizkega tlaka (C), nad vzhodno "
                "Evropo visok tlak (A); nad Alpami so oblaki s padavinami."),
        Q(OBCA, 2, "Pojasnite vpliv podnebnih sprememb na pojavljanje enega od ekstremnih vremenskih pojavov v Evropi.",
          ["(2) ena od:",
           "• Zaradi segrevanja ozračja / temperaturnih nihanj je več neurij / suš / neviht / vetrolomov / vročinskih "
           "valov / pozeb.",
           "• Zaradi višjih temperatur je večja možnost tornadov.",
           "• Zaradi večje količine energije / segrevanja ozračja je intenzivnost vremenskih pojavov večja.",
           "• Zaradi temperaturnih razlik / višjih temperatur so ekstremni vremenski pojavi pogostejši / močnejši …"],
          dodatno=POJ2),
    ]),
    R("Svet 1", [
        Q(SVET, 2, """Napišite imeni azijskih veletokov, ki sta na sliki 2 označena s črkama A in B.

A: ______
B: ______""",
          ["(1) A: Ind", "(1) B: Ganges / Ganga"],
          slika="Slika 2: zemljevid Južne Azije z rečno mrežo; A je reka v Pakistanu, B reka v severovzhodni Indiji ob "
                "meji z Bangladešem."),
        Q(SVET, 2, """Imenujte pomemben vir vode za kmetijstvo v notranjosti Avstralije in opišite njegovo značilnost.

Ime: ______
Opis: ______""",
          ["(1) ena od: arteška voda / ujeta talna voda / subarteška voda",
           "(1) arteška, ena od: ujeta je med neprepustne plasti; je pod pritiskom / sama priteče na površje; je slana; "
           "je topla; ne obnavlja se / se počasneje obnavlja …; subarteška, ena od: ujeta je med neprepustne plasti; ni "
           "pod pritiskom; moramo jo črpati; ne obnavlja se / se počasneje obnavlja; je slana; je topla …"]),
        Q(SVET, 2, """Obkrožite DA, če je trditev pravilna, ali NE, če je napačna.

DA NE Reka sv. Lovrenca se izliva v Tihi ocean.
DA NE Večji del toka reke Kongo v Kongovi kotlini je ploven.
DA NE Nil je pomemben za proizvodnjo električne energije.""",
          ["(2) NE; DA; DA"],
          dodatno=TRI),
        Q(SVET, 2, "Na sliko 3 z osnovno rečno mrežo Afrike vrišite razvodnico med rekama Kongo in Zambezi, ki naj "
                   "poteka od Atlantskega oceana do Indijskega oceana. Pojasnite nastanek Tanganjiškega jezera.",
          ["(1) Črta naj poteka od Atlantskega oceana do Indijskega oceana tako, da gre med izviroma obeh rek.",
           "(1) ena od:", "• Tektonsko udorino / jarek je zalila voda.",
           "• Zaradi tektonskega prelamljanja je nastal tektonski jarek / Srednjeafriški tektonski jarek, ki ga je "
           "zalila voda.",
           "• Del tektonskega jarka je zalila voda.",
           "• Zaradi razlamljanja vzhodnega dela Afrike je nižje dele zalila voda."],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk.",
          slika="Slika 3: nemi zemljevid Afrike z rečno mrežo, ekvatorjem in označenim podolgovatim Tanganjiškim "
                "jezerom na vzhodu."),
        Q(SVET, 2, "S pomočjo slike 8 v barvni prilogi pojasnite razliko v slanosti površinskega sloja morske vode na "
                   "območju, označenem s črko B, glede na slanost morske vode na območju, označenem s črko A.",
          ["(2) ena od:",
           "• Zaradi močnejšega pritoka sladke vode / večje količine padavin / monsunskih padavin na območju točke B je "
           "slanost nižja.",
           "• Zaradi izliva večjih azijskih rek v bližini območja B je slanost nižja.",
           "• Zaradi morskih tokov / mešanja vode na območju točke B je slanost nižja …"],
          dodatno="Za popolno pojasnitev 2 točki, za samo opis 1 točka. Upoštevamo tudi rešitve, ki se nanašajo na "
                  "območje, označeno s črko A.",
          slika="Slika 8 (barvna priloga): zemljevid slanosti površinske morske vode (31–39 ‰). A je v subtropskem "
                "severnem Atlantiku (rumeno-oranžno, okoli 37 ‰), B v Bengalskem zalivu (modro, okoli 32–33 ‰)."),
    ]),
    R("Svet 2", [
        Q(SVET, 2, "Med naštetimi energijskimi viri obkrožite tistega, ki prispeva največji delež v izvozu Venezuele, "
                   "med naštetimi rudami pa tisto, ki prispeva največji delež v izvozu Avstralije.\n\nVENEZUELA: vodna "
                   "energija · zemeljski plin · premog · nafta\nAVSTRALIJA: bakrova ruda · železova ruda · boksit · "
                   "svinčeva ruda",
          ["(1) Venezuela: nafta", "(1) Avstralija: železova ruda"]),
        Q(SVET, 2, """Na sliki 4 so s številkami od 1 do 5 označene brazilske regije, ki se razlikujejo v gospodarski razvitosti. Imenujte regijo, ki je označena s številko 3, in napišite dve gospodarski dejavnosti, ki pomembno prispevata h gospodarskemu razvoju te regije.

Ime regije, označene s številko 3: ______
Gospodarska dejavnost:
1 ______
2 ______""",
          ["(1) regija 3, ena od: Sever / Amazonsko nižavje / Amazonija",
           "(1) gospodarska dejavnost, dve od: rudarstvo / pridobivanje rud; gozdarstvo / pridobivanje lesa; "
           "energetika / hidroenergija; promet / plovba po Amazonki"],
          dodatno="Pri gospodarskih dejavnostih: za dve dejavnosti 1 točka, za samo eno 0 točk.",
          slika="Slika 4: zemljevid brazilskih regij: 3 na severozahodu (največja), 2 na severovzhodu, 1 v osrednjem "
                "delu, 4 na jugovzhodu, 5 na jugu."),
        Q(SVET, 2, """Na sliki 5 so prikazana industrijska območja v Združenih državah Amerike. Opišite dve gospodarski spremembi na območjih južno od Velikih jezer.

1 ______
2 ______""",
          ["(2) dve od: propadanje težke industrije / železarstva / jeklarstva; prestrukturiranje industrije / razvoj "
           "novih industrijskih panog; zapiranje rudnikov / rudnikov železove rude / premogovnikov; premeščanje "
           "industrije; zmanjševanje pomena industrije / rudarstva; večanje pomena terciarnih dejavnosti"],
          slika="Slika 5: zemljevid industrijskih območij ZDA: najgostejša (A) so med Velikimi jezeri in Atlantikom "
                "(Chicago, Detroit, Cleveland, Pittsburgh, New York), črta označuje nekdanji industrijski pas."),
        Q(SVET, 2, "Pojasnite vpliv kolonializma na razvoj industrije v Afriki.",
          ["(2) ena od:",
           "• Kolonizatorji so vlagali predvsem v kmetijstvo / rudarstvo, zato je industrija slabo razvita.",
           "• Ker je bilo zapostavljeno izobraževanje, primanjkuje izobražene delovne sile / je tehnološki razvoj "
           "počasen.",
           "• Odvisnost od nekdanjih gospodarjev / tujih lastnikov afriške države sili k ohranjanju tradicionalno "
           "razvitih panog.",
           "• Zaradi nizke gospodarske razvitosti nimajo sredstev za zagon industrije / je industrija slabo razvita.",
           "• Ker so se pozno osamosvojile, še niso začele z razvojem industrije.",
           "• Zaradi etničnih konfliktov / politične nestabilnosti se ne vlaga v razvoj industrije / je manj tujih "
           "investicij.",
           "• Razvoj infrastrukture omogoča lažjo industrializacijo …"],
          dodatno=POJ2),
        Q(SVET, 2, "Pojasnite vzrok za hiter gospodarski razvoj Kitajske po letu 1980.",
          ["(2) ena od:",
           "• Ustanavljanje posebnih gospodarskih con / odprtih mest je pritegnilo tuje vlagatelje / tuj kapital.",
           "• Dobra infrastruktura / marljiva in prilagodljiva delovna sila / davčne olajšave / dobra prometna "
           "dostopnost je pritegnila tuj kapital.",
           "• Zaradi vlaganja v izobraževanje / tehnološki razvoj so postali bolj konkurenčni.",
           "• Zaradi poceni / marljive / disciplinirane / lojalne delovne sile je višja produktivnost.",
           "• Nižji okoljski standardi / nižji stroški dela / nižji stroški proizvodnje večajo njihovo konkurenčnost / "
           "privabljajo tuje vlagatelje.",
           "• Zaradi postopnega uvajanja tržnega gospodarstva se je povečala produktivnost.",
           "• Počasnejša rast prebivalstva je vplivala na večja vlaganja v gospodarstvo …"],
          dodatno=POJ2),
    ]),
    R("Evropa 1", [
        Q(EVR, 2, """Imenujte geološko dobo nastanka gorovja, ki je na sliki 9 v barvni prilogi označeno s številko 1, in imenujte gorovje, označeno s številko 2.

Geološka doba (1): ______
Ime gorovja (2): ______""",
          ["(1) geološka doba, ena od: paleozoik / starejši paleozoik / silur", "(1) gorovje: Centralni masiv"],
          slika="Slika 9 (barvna priloga): reliefni zemljevid Evrope: 1 v Skandinavskem gorovju, 2 v južni Franciji, "
                "A v sredogorju Nemčije, B v Alpah, C na Balkanu, D na nižavju severne Nemčije, E na Iberskem polotoku."),
        Q(EVR, 2, """S pomočjo opisa imenujte tip obale in med naštetimi morji obkrožite tisto, kjer je ta tip obale najbolj izrazit.

Abrazijska moč vode je majhna, zato morje ob obali odlaga sedimente. Zaradi morske akumulacije nastajajo zemeljske kose, ki ustvarjajo podolžno zaprte zalive.

Tip obale: ______
MORJE: Severno morje · Baltsko morje · Egejsko morje""",
          ["(1) lagunski", "(1) Baltsko morje"]),
        Q(EVR, 2, "Obkrožite črki pred trditvama, ki opisujeta značilnosti pokrajine, katere del je na sliki 9 v barvni "
                  "prilogi označen s črko A.",
          ["(1) B", "(1) C"],
          izbire=["Površje se je nagubalo v terciarju, v pleistocenu pa je bilo močno ledeniško preoblikovano.",
                  "Tektonsko premikanje v terciarju je vplivalo na izkoriščanje rudnih bogastev.",
                  "Zaradi vertikalnih tektonskih premikov so nastali tektonski jarki, kotline in planote.",
                  "Za pokrajino so značilna sredogorja, površje v tej pokrajini pa doseže najvišjo nadmorsko višino v "
                  "Karpatih."]),
        Q(EVR, 2, """Na sliki 9 v barvni prilogi so s črkami B, C, D in E označena območja. K trditvam v preglednici vpišite črko tistega območja, za katero trditev velja.

Trditev | Črka območja
Območje se še vedno dviguje. Kamnine se izmenjujejo v pasovih, severni in južni pas sta pretežno iz apnenca, osrednji del pa je iz magmatskih in metamorfnih kamnin. | ______
Kvartarni rečni nanosi se izmenjujejo z ledeniškimi nanosi in morskim materialom, nastala so številna jezera, močvirja in pradoline. | ______""",
          ["(1) B", "(1) D"]),
        Q(EVR, 2, """Pojasnite nastanek Islandije in pozitivno posledico tega nastanka za gospodarstvo otoka.

Nastanek: ______
Pozitivna posledica: ______""",
          ["(1) nastanek, ena od:",
           "• Zaradi razmikanja Evrazijske in (Severno) Ameriške litosferske plošče je nastal Srednjeatlantski hrbet z "
           "otokom Islandijo.",
           "• Zaradi razmikanja litosferskih plošč prodira lava na površje.",
           "• Zaradi razmikanja litosferskih plošč vmesne prostore polni lava.",
           "(1) pozitivna posledica, ena od:",
           "• Ker je otok vulkanskega nastanka, lahko električno energijo pridobivajo z geotermalno energijo / "
           "izkoriščanjem vroče podzemne vode.",
           "• Geotermalno vodo / vročo podzemno vodo izkoriščajo za ogrevanje rastlinjakov / gojenje različnih "
           "kmetijskih kultur / ogrevanje prometnic / ogrevanje gospodinjstev.",
           "• Zaradi vulkanov / gejzirjev / vulkanskih pojavov je Islandija turistično zanimiva država.",
           "• Zaradi izvirov tople vode so zgradili termalna kopališča.",
           "• Zaradi obilice električne energije se razvija industrija / proizvodnja aluminija …"],
          dodatno=DVE2),
    ]),
    R("Evropa 2", [
        Q(EVR, 1, "Imenujte vejo družbene geografije, ki proučuje vpliv državnega (družbenega) sistema na pokrajino.",
          ["(1) ena od: politična (geografija) / geopolitika"]),
        Q(EVR, 2, """K vsaki trditvi, ki se nanaša na pogoje o vstopu v EU, napišite DA, če je pravilna, ali NE, če je napačna.

______ Država mora pred vstopom v EU sprejeti evro kot nacionalno valuto.
______ V državi mora biti razvito tržno gospodarstvo.
______ Država mora spoštovati načela pravne države.""",
          ["(2) NE; DA; DA"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka."),
        Q(EVR, 2, "Na sliki 6 s črko A označite južnoevropsko državo, ki je ena od ustanoviteljic današnje EU, s črko B "
                  "pa eno od držav, ki je postala članica EU po letu 2005.",
          ["(1) A v Italiji", "(1) ena od: B v Hrvaški / Romuniji / Bolgariji"],
          slika="Slika 6: nemi zemljevid Evrope z mejami držav."),
        Q(EVR, 2, """Opišite dve gospodarski prednosti članstva v EU.

1 ______
2 ______""",
          ["(2) dve od: prosti pretok blaga / storitev / ljudi / kapitala; odprava carin / dajatev; odprava uvoznih / "
           "izvoznih ovir; hitrejši prevoz; lažji izvoz v države nečlanice EU / druge države sveta; skupni nastop držav "
           "EU na drugih trgih; večje tržišče; skupna valuta v večini držav; sporazumi o prosti trgovini z nekaterimi "
           "nečlanicami; finančna podpora v primeru gospodarske krize …"]),
        Q(EVR, 1, "Finančna kriza leta 2008 je najprej močno prizadela gospodarstvo nekaterih držav članic EU in še "
                  "dodatno poglobila politično krizo v EU. Opišite posledico te krize na politične razmere v EU.",
          ["(1) ena od: razmah evroskepticizma; izstop Velike Britanije iz EU / brexit; nezaupanje v institucije EU; "
           "nastanek evroskeptičnih političnih strank / desničarskih gibanj; politična nestabilnost v nekaterih "
           "državah; avtonomistična / separatistična gibanja (Katalonija, Škotska); neupoštevanje dogovorov / "
           "zakonodaje EU; nasprotovanje širitvi EU / upočasnitev širitve EU"]),
        Q(EVR, 2, """S pomočjo slike 10 v barvni prilogi pojasnite spremembo količine odloženega žveplovega dioksida v Evropi med letoma 1990 in 2010. Opišite podnebni vzrok za onesnaženost zraka v Severni Evropi.

Pojasnitev: ______
Opis: ______""",
          ["(1) pojasnitev: Količina odloženega žveplovega dioksida se je zmanjšala zaradi zapiranja obratov težke "
           "industrije (železarn) / zapiranja premogovnikov (rudnikov) / zmanjšanja porabe premoga / lignita / gradnje "
           "čistilnih naprav / novih industrijskih panog / prestrukturiranja industrije / selitve težke industrije iz "
           "Evrope / strožje okoljske zakonodaje …",
           "(1) opis, ena od: zahodni / jugozahodni / južni vetrovi; zahodna zračna cirkulacija; premikanje zraka v "
           "nasprotni smeri urinega kazalca / v ciklonih; kisli dež / kisle padavine"],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk.",
          slika="Slika 10 (barvna priloga): zemljevida odloženega SO₂ (t/km²) 1990 in 2010. Leta 1990 so v Srednji "
                "Evropi (Nemčija, Češka, Poljska) obsežna območja nad 200 do nad 500 t/km²; leta 2010 večinoma le "
                "10–50 t/km² ali manj."),
    ]),
]

RAZ1 = {
    1: "Podnebni element je zračni tlak z vetrovi (drugi so podnebni dejavniki). Dlje od morja je podnebje bolj "
       "celinsko, zato se letna temperaturna amplituda veča.",
    2: "Topel zrak sprejme več vlage kot hladen (B), pri 100 % relativne vlage je zrak nasičen (D). Relativna vlaga je "
       "v odstotkih, absolutna (g/m³) pa se s segrevanjem ne spremeni.",
    3: "Zelo mrzle zime, topla poletja, velika amplituda in le 308 mm padavin kažejo celinsko (polsuho) podnebje. "
       "Poleti pade največ dežja iz nevihtnih (konvekcijskih) oblakov.",
    4: "Zahodno Evropo obvladuje islandski ciklon. Nad Alpami je nizek zračni tlak in fronte prinašajo padavine, ki "
       "jih gore še okrepijo.",
    5: "Toplejše ozračje ima več energije in vlage, zato so neurja, vročinski valovi in suše pogostejši in močnejši. "
       "Pojasni vzrok in posledico.",
    6: "Reka A v Pakistanu je Ind, reka B, ki teče proti Bangladešu, je Ganges.",
    7: "V notranjosti Avstralije uporabljajo arteško vodo iz Velikega arteškega bazena: ujeta je med neprepustnimi "
       "plastmi, je pod pritiskom in sama priteče na površje, a je pogosto slana in se ne obnavlja.",
    8: "Reka sv. Lovrenca teče v Atlantik (NE). Kongo je v kotlini v velikem delu ploven (DA). Na Nilu je jez Asuan s "
       "hidroelektrarno (DA).",
    9: "Razvodnica gre po višjem svetu med izviri Konga in Zambezija. Tanganjiško jezero je nastalo, ko je voda "
       "zalila del Vzhodnoafriškega tektonskega jarka.",
    10: "V Bengalskem zalivu (B) je slanost nizka, ker monsun prinese veliko dežja, reke Ganges in Brahmaputra pa "
        "veliko sladke vode. V subtropskem Atlantiku (A) je suho in voda močno izhlapeva.",
    11: "Venezuela izvaža predvsem nafto, Avstralija železovo rudo.",
    12: "Regija 3 je Sever (Amazonija). Razvijajo se rudarstvo, sečnja gozda, hidroenergija in promet po Amazonki.",
    13: "Južno od Velikih jezer je nekdanji industrijski pas (Rust Belt): rudniki in jeklarne so propadli ali se "
        "preselili, industrija se je prestrukturirala, pomembnejše so storitve.",
    14: "Kolonizatorji so v Afriki vlagali le v rudnike in plantaže za izvoz surovin, ne v industrijo in šolstvo. "
        "Zato po osamosvojitvi ni bilo kapitala, znanja ne izobražene delovne sile.",
    15: "Po letu 1980 je Kitajska z reformami odprla posebne gospodarske cone, ki so s cenejšo delovno silo in "
        "olajšavami privabile tuj kapital in tehnologijo.",
    16: "Skandinavsko gorovje (1) je nastalo v paleozoiku (kaledonska orogeneza). Gorovje 2 v južni Franciji je "
        "Centralni masiv.",
    17: "Kose in zaprti zalivi (lagune) nastanejo ob obali, kjer morje nalaga sediment – lagunska obala je najbolj "
        "izrazita ob Baltskem morju.",
    18: "A je v Srednjeevropskem sredogorju: terciarni premiki so dvignili stare kamnine z rudami blizu površja (B) "
        "in ob prelomih ustvarili tektonske jarke in kotline (C). Nagubale so se Alpe; Karpati niso del te pokrajine.",
    19: "Alpe (B) se še dvigajo in imajo pasove apnenca ob osrednjem magmatsko-metamorfnem delu. Severnoevropsko "
        "nižavje (D) je iz kvartarnih ledeniških in rečnih nanosov z jezeri in pradolinami.",
    20: "Islandija leži na Srednjeatlantskem hrbtu, kjer se razmikata Severnoameriška in Evrazijska plošča in lava "
        "prihaja na površje. Zato ima veliko geotermalne energije za elektriko, ogrevanje in rastlinjake.",
    21: "Politična geografija proučuje vpliv držav in političnih sistemov na pokrajino.",
    22: "Evro ni pogoj za vstop v EU (NE), pogoja pa sta tržno gospodarstvo (DA) in pravna država (DA) – "
        "kopenhagenska merila.",
    23: "Južnoevropska ustanoviteljica EU je Italija. Po letu 2005 so se pridružile Romunija, Bolgarija (2007) in "
        "Hrvaška (2013).",
    24: "V EU je skupni trg: prost pretok blaga, storitev, kapitala in ljudi brez carin, večina pa ima skupno valuto.",
    25: "Kriza je okrepila evroskepticizem in evroskeptične stranke, kar je vodilo do brexita.",
    26: "Med 1990 in 2010 se je odlaganje SO₂ močno zmanjšalo, ker so zaprli premogovnike in železarne, zmanjšali "
        "porabo premoga in uvedli čistilne naprave. Zahodni in jugozahodni vetrovi nosijo onesnaženje iz Srednje "
        "Evrope na sever, kjer pada kot kisel dež.",
}

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 2: Obča geografija – Geografija Slovenije
# ---------------------------------------------------------------------------------------------------------------
POLA2 = [
    R("Obča", [
        Q(OBCA, 2, """Slika 1 prikazuje rast svetovnega prebivalstva med letoma 1050 in 2017. Napišite število ljudi na Zemlji leta 1830 in celino, na kateri je največ držav, ki imajo danes takšno rast prebivalstva, kot je na sliki 1 prikazana po letu 1950.

Število prebivalcev leta 1830: ______
Celina: ______""",
          ["(1) ena od: med 0,9 in 1,1 milijarde / med 900 in 1100 milijoni", "(1) Afrika"],
          slika="Slika 1: graf rasti svetovnega prebivalstva (v milijardah) 1050–2017: do okoli 1800 rahlo pod "
                "1 milijardo, po letu 1950 strmo naraste na okoli 7,5 milijarde."),
        Q(OBCA, 2, """Opišite tri vzroke za nižji naravni prirastek v gospodarsko visoko razvitih državah.

1 ______
2 ______
3 ______""",
          ["(2) tri od: načrtovanje družine; manj otrok v družini; nižja rodnost; višja umrljivost; kasneje se odločajo "
           "za otroke; lagodnejše življenje / višji življenjski standard; višja izobrazba (žensk); več zaposlenih žensk; "
           "manj žensk v rodni dobi; večji delež starejših; manjši delež mladega prebivalstva; urejen socialni sistem "
           "(pokojnine) …"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka."),
        Q(OBCA, 2, "Obkrožite črki pred trditvama, ki smiselno opisujeta značilnosti prebivalstva države, ki so "
                   "prikazane na sliki 2.",
          ["(1) A", "(1) C"],
          slika="Slika 2: starostna piramida v obliki trikotnika s široko osnovo (0–4 let okoli 8 % na spol) in "
                "ozkim vrhom; nad 65 let le po nekaj desetink odstotka (država s 200 milijoni prebivalcev).",
          izbire=["V državi je nizka umrljivost.", "Pričakovana življenjska doba je nad svetovnim povprečjem.",
                  "Rodnost v državi je višja od 20 ‰.", "Podobno starostno piramido ima Kitajska."]),
        Q(OBCA, 2, "Pojasnite vpliv sodobnih političnih medcelinskih migracij na delež vernikov glavnih svetovnih "
                   "verstev v Evropi.",
          ["(2) ena od:",
           "• Priseljujejo se v glavnem ljudje iz Azije / Afrike / arabskih držav, zato se v Evropi povečuje delež "
           "muslimanov.",
           "• Zmanjšuje se delež kristjanov, ker se večinoma priseljujejo muslimani.",
           "• Ker se priseljujejo v glavnem muslimani, se v Evropi manjša delež kristjanov (katolikov / protestantov / "
           "pravoslavcev)."],
          dodatno="Za popolno pojasnitev 2 točki, za samo opis 1 točka. V odgovoru mora biti razvidna povezava med "
                  "eno značilnostjo migrantov in njihovim vplivom na versko sestavo."),
        Q(OBCA, 2, "Pojasnite zgradbo dela mesta, ki je prikazan na sliki 4 v barvni prilogi.",
          ["(2) ena od:",
           "• Zaradi pomanjkanja prostora prevladujejo visoke zgradbe / je malo zelenih površin.",
           "• Zaradi boljše ali hitrejše komunikacije / visokih cen zemljišč prevladujejo visoke zgradbe / se mesta "
           "širijo v višino.",
           "• Zaradi strnjene / goste pozidave je malo zelenih površin / je malo prostora za prometnice (ceste) …"],
          dodatno=POJ2,
          slika="Slika 4 (barvna priloga): pogled od zgoraj na gosto pozidano središče velemesta z nebotičniki "
                "(Manhattan)."),
    ]),
    R("Slovenija 1", [
        Q(SLO, 2, """Obkrožite pojem, ki pravilno dopolnjuje vsako trditev.

Tip prsti, ki je v Sloveniji najbolj razširjen, imenujemo: rendzine · obrečne prsti · rjave pokarbonatne prsti · šotne prsti
Dejavnik, ki je najbolj vplival na raznolikost prsti v Sloveniji, je: relief · rastlinstvo · talna voda · celinsko vlažno podnebje""",
          ["(1) rjave pokarbonatne prsti", "(1) relief"]),
        Q(SLO, 2, """K vsaki trditvi napišite DA, če je pravilna, ali NE, če je napačna.

______ Oglejene prsti so rdečkaste barve zaradi vsebnosti železovih oksidov.
______ Za silikatne nanose proda in peska ob Muri in Dravi so značilne evtrične rjave prsti.
______ Na nanosih ilovice in gline nastajajo mokrotne prsti.""",
          ["(2) NE; NE; DA"],
          dodatno=TRI),
        Q(SLO, 2, """Opišite dva družbena vzroka za visok delež gozda na območju, ki je na sliki 5 v barvni prilogi označeno s črko A.

1 ______
2 ______""",
          ["(2) dve od: redka poselitev; depopulacija / izseljevanje; opuščanje kmetijstva / obdelovalnih površin / "
           "deagrarizacija; ogozdovanje / zaraščanje gozda; gospodarska / prometna odmaknjenost; slabša prometna "
           "povezava; odmaknjenost od večjih naselitvenih centrov; obmejna lega"],
          slika="Slika 5 (barvna priloga): zemljevid deleža gozda po gozdnogospodarskih enotah; najtemnejše (nad 90 %) "
                "so med drugim na Kočevskem ob meji s Hrvaško (A), B je v Julijskih Alpah."),
        Q(SLO, 2, """Dopolnite preglednico tako, da na levi strani napišete ime višinskega bioklimatskega pasu, na desni pa opišete značilnost naravnega rastlinstva v imenovanem višinskem bioklimatskem pasu.

Ime višinskega bioklimatskega pasu | Opis značilnosti naravnega rastlinstva
______ | – prevladuje iglasti gozd – v Posočju rastejo tudi bukovi gozdovi
nižji gorski pas | ______""",
          ["(1) ena od: subalpski pas / višji gorski pas",
           "(1) ena od: prevladuje listnati gozd / gozd; ponekod so že močno zastopani iglavci; listnati in iglasti "
           "gozd / mešani gozd; prevladujejo drevesa"]),
        Q(SLO, 1, "Razložite vzrok za višji delež iglastega gozda v Sloveniji, kot bi pričakovali glede na naravne "
                  "razmere.",
          ["(1) ena od: Pogozdovali so predvsem z iglavci. / Pogozdovali so s črnim borom (Kras). / Sajenje iglavcev "
           "zaradi gospodarskega izkoriščanja. / Večje krčenje listnatega gozda. / Zaradi steljarjenja / krčenja "
           "listnatega gozda po ravninah se je povečal delež rdečega bora / iglavcev. / Zaradi oglarjenja se je "
           "zmanjšal delež bukve / povečal delež iglavcev."]),
        Q(SLO, 1, "Pojasnite vpliv kamninske zgradbe na lastnost prsti na višjih nadmorskih višinah območja, ki je na "
                  "sliki 5 v barvni prilogi označeno s črko B.",
          ["(1) ena od:",
           "• Zaradi karbonatnih kamnin / apnenca je prst bazična / bazična do nevtralna / bogata s karbonati / bazami "
           "/ so nastale rendzine.",
           "• Apnenec mehansko počasneje prepereva, zato je prsti manj / je tanka.",
           "• Zaradi prepustnih kamnin / hitrega odtekanja vode so prsti manj vlažne / bolj suhe / je prsti manj / je "
           "prst bolj tanka.",
           "• Na uravnanih delih z neprepustno podlago so se razvile mokrotne prsti / šotne prsti / vlažne prsti / "
           "oglejene prsti."],
          dodatno=POJ1),
    ]),
    R("Slovenija 2", [
        Q(SLO, 2, """Napišite kmetijsko panogo, ki prevladuje v Goriških brdih, in zemljiško kategorijo (raba tal), ki prevladuje v Alpskih pokrajinah nad gozdno mejo. Izbirajte med: živinoreja, deagrarizacija, oljkarstvo, vinogradništvo, pašniki, njive, ekološko kmetijstvo.

Kmetijska panoga: ______
Zemljiška kategorija: ______""",
          ["(1) vinogradništvo", "(1) pašniki"]),
        Q(SLO, 2, """Obkrožite DA, če je trditev pravilna, ali NE, če je napačna.

Sprememba političnega in gospodarskega sistema po drugi svetovni vojni je v Sloveniji povzročila nacionalizacijo nekaterih kmetijskih zemljišč. DA NE
Modernizacija kmetijstva po osamosvojitvi Slovenije je povzročila znaten porast deleža kmetijstva v slovenskem BDP. DA NE
Razvojna ovira slovenskega kmetijstva, tudi po vstopu Slovenije v EU, ostaja majhna velikost kmetij. DA NE""",
          ["(2) DA; NE; DA"],
          dodatno=TRI),
        Q(SLO, 2, """Opišite dva negativna naravnogeografska vpliva na razvoj kmetijstva na območju, ki je na sliki 6 v barvni prilogi označeno s črko A.

1 ______
2 ______""",
          ["(2) dve od: plitva prst; odsotnost / nedostopnost talne vode; razgiban relief / površje ni ravno; kraški "
           "relief / kraški pojavi; pogosta poletna suša; pogosta burja; vetrna erozija / odnašanje prsti; odsotnost "
           "površinskih voda / rek; nesklenjena prst; večji delež skeletnih delcev v prsti; obsredozemski / "
           "submediteranski padavinski režim; pogosta temperaturna inverzija na dnu vrtač …"],
          slika="Slika 6 (barvna priloga): reliefni zemljevid Slovenije; A je na Krasu, B v osrednji Sloveniji (Posavsko "
                "hribovje), C na severovzhodu (Goričko)."),
        Q(SLO, 2, """Na sliki 6 v barvni prilogi sta s črkama B in C označeni dve območji. Napišite črko tistega območja, kjer prihaja do deagrarizacije, in opišite ukrep, s katerim država pomaga tem območjem.

Črka območja: ______
Opis: ______""",
          ["(1) C",
           "(1) ena od: finančna podpora / subvencija mladim kmetom; pomoč pri preusmeritvi kmetov v donosnejše panoge; "
           "podpora razvoju turizma na kmetijah; davčne olajšave kmetom na teh območjih; gradnja boljših prometnih "
           "povezav …"]),
        Q(SLO, 2, """Z opisom vzroka in posledice pojasnite pozitiven in negativen vpliv podnebnih sprememb na kmetijstvo v Sloveniji.

Pojasnitev pozitivnega vpliva: ______
Pojasnitev negativnega vpliva: ______""",
          ["(1) pozitiven vpliv, ena od:",
           "• Zaradi višjih temperatur se bo podaljšala vegetacijska doba.",
           "• Zaradi višjih temperatur bo več površin primernih za kmetijstvo.",
           "• Toplotno zahtevnejše kulturne rastline bodo lahko uspevale tudi v notranjosti Slovenije / na višjih "
           "nadmorskih višinah.",
           "• Zaradi višjih temperatur lahko pridelujejo nove kulturne rastline …",
           "(1) negativen vpliv, ena od:",
           "• Več neurij predstavlja nevarnost za kmetovanje.", "• Več ujm bo povečalo stroške pridelave.",
           "• Več vročinskih valov pomeni večji toplotni stres za rastline.",
           "• Več vročinskih valov pomeni več suš / manj pridelka.",
           "• Več bo suš, zato bo potrebnega več namakanja.", "• Drugačno podnebje lahko prinese nove škodljivce.",
           "• Hitrejši začetek vegetacijske dobe poveča ranljivost pred pozebami.",
           "• Sprememba padavinskega režima bo povzročila večje stroške pridelave …"],
          dodatno=DVE2),
    ]),
    R("Slovenija – pokrajine 1", [
        Q(POK, 1, """Potoki, ki se stekajo s hribovij, na stiku z ravnico nasujejo reliefno obliko, ki je na sliki 7 v barvni prilogi označena s črko A. Imenujte jo.

Reliefna oblika: ______""",
          ["(1) vršaj"],
          slika="Slika 7 (barvna priloga): fotografija rahlo izbočenega travnika (A) ob vznožju gozdnatega pobočja, ki "
                "se pahljačasto spušča na ravnico."),
        Q(POK, 2, """Opišite dve naravnogeografski značilnosti, po katerih Celjsko kotlino lahko uvrščamo med Obpanonske pokrajine.

1 ______
2 ______""",
          ["(2) dve od: prisotnost gričevja; ravnine / nizka nadmorska višina; večja količina padavin poleti; "
           "konvekcijske padavine; manjša letna količina padavin; več terciarnih nanosov / ostankov Panonskega morja; "
           "več laporja in gline …"]),
        Q(POK, 2, "Obkrožite črki pred pravilnima trditvama o Zahodnem predalpskem hribovju.",
          ["(1) B", "(1) C"],
          izbire=["Zaradi vpliva morja na zahodnem delu pokrajine v iglastih gozdovih prevladuje bor.",
                  "V hribovju poteka razvodnica med porečjema Soče in Save.",
                  "Po dolinah Poljanske in Selške Sore potekajo prometne povezave med pokrajinami Zahodnega "
                  "predalpskega hribovja.",
                  "Rudnik svinca v Idriji je prinesel številna delovna mesta."]),
        Q(POK, 2, """Slika 8 v barvni prilogi prikazuje eno izmed pokrajin Severovzhodnega predalpskega hribovja. Napišite vrsto jezer glede na nastanek in pojasnite še en vpliv rudarjenja na prostorske spremembe v tej pokrajini.

Vrsta jezer: ______
Pojasnitev: ______""",
          ["(1) ena od: ugrezninska / umetna / antropogena",
           "(1) pojasnitev, ena od:",
           "• Zaradi ugrezanja površin so prometnice / industrijske površine / stanovanjski objekti na robu kotline / "
           "izven območja ugrezanja.",
           "• Z območij, ki jih pokrivajo jezera, so umaknili kmetijske površine / naselja / prometnice.",
           "• V okolici jezer gradijo športno-rekreacijske / turistične površine.",
           "• Zaradi priseljevanja / dotoka delovne sile / novih dejavnosti so se naselja povečala / urbanizirala …"],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk.",
          slika="Slika 8 (barvna priloga): letalski posnetek Šaleške doline z več jezeri na dnu doline, ob njih "
                "industrijski obrati in termoelektrarna z dimniki."),
        Q(POK, 3, """Imenujte prevladujočo sedimentno kamnino v Ljubljanski kotlini v pokrajinah, ki so na sliki 3 označene s črkami A, B in C. Pojasnite vpliv ene izmed lastnosti prsti na prevladujočo rabo tal (zemljiško kategorijo) na najstarejši terasi v pokrajini, označeni s številko 1.

Sedimentna kamnina: ______
Pojasnitev: ______""",
          ["(1) ena od: prod / prod in pesek",
           "(2) ena od:", "• Zaradi slabo rodovitnih / spranih / kislih prsti prevladuje gozd.",
           "• Zaradi slabo rodovitnih / spranih / kislih prsti je manjši delež obdelovalnih površin / njiv / polj / "
           "travnikov."],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 2 točki, za samo opis 1 točka.",
          slika="Slika 3: reliefna karta Ljubljanske kotline s črtkanimi mejami pokrajin: 1 na severozahodu (Kranjsko-"
                "Sorško polje), A v osrednjem delu, B na vzhodu, C na jugovzhodu ob Savi (ravnine iz rečnih nanosov)."),
    ]),
    R("Slovenija – pokrajine 2", [
        Q(POK, 2, """Imenujte mesto, ki je na sliki 9 v barvni prilogi označeno s črko A, in reko, ki je označena s črko B.

A (mesto): ______
B (reka): ______""",
          ["(1) Postojna", "(1) Unica"],
          slika="Slika 9 (barvna priloga): zemljevid Notranjske med Vrhniko, Logatcem, Cerknico in Pivko; A je mesto ob "
                "avtocesti na jugozahodu, B reka, ki vijuga po Planinskem polju."),
        Q(POK, 2, """Imenujte kraško polje, kjer poteka dogajanje, opisano v besedilu, in opišite vzrok za občasno poplavljanje dela kraškega polja.

Janez V. Valvazor piše, da v njegovem času jezero tudi do sedem let ni presahnilo, več je tudi pričevanj, da so bile v naseljih ob jezeru poplave. Danes je kraško polje praviloma poplavljeno devet mesecev na leto, vendar se njegov naravni ritem, kot kaže, ruši. Letos je jezero nepričakovano presahnilo spomladi, kar nikoli ni bilo običajno, poplavilo pa avgusta, ko je bilo navadno suho. Tudi v zimskem času je vode manj kot po navadi.
(Vir: rtvslo.si)

Kraško polje: ______
Opis: ______""",
          ["(1) Cerkniško polje",
           "(1) ena od: priteče več vode, kot je odteče; dvig skalne / votlinske vode; neprepustna kamnina / prekritost "
           "z glino / ilovico / vododržni nanosi; deževna obdobja / visoka količina padavin / taljenje snega …"]),
        Q(POK, 2, """V preglednici so opisi dveh Dinarskokraških pokrajin. V vsako prazno polje vpišite ime v stolpcu opisane pokrajine. Izbirajte med naslednjimi: Dolenjsko podolje, Gorjanci, Notranjsko podolje, Pivka, Bloke.

Ime pokrajine | ______ | ______
Opis pokrajine | – nižji svet ob Idrijski prelomnici – sodi v porečje Ljubljanice – naselja, zgoščena na kraških poljih | – planotasto hribovje z alpsko slemenitvijo – 3 % površja prekrivajo vinogradi""",
          ["(1) Notranjsko podolje", "(1) Gorjanci"]),
        Q(POK, 2, """Glede na podatke v preglednici 1, ki prikazuje prihode tujih turistov v nekaterih občinah Dinarskokraških pokrajin v letu 2019, pojasnite družbenogeografski vzrok za večje število prihodov tujih turistov v občino Postojna.

Občina | 2019 (prihodi in prenočitve tujih turistov)
Cerknica | 6920
Grosuplje | 14 643
Kočevje | 4004
Postojna | 110 209
Ribnica | 1057
Črnomelj | 5158""",
          ["(2) ena od:",
           "• Prometna infrastruktura / železnica omogoča ogled Postojnske jame veliko turistom.",
           "• Promocija / trženje Postojnske jame / ponudbe v tujini / drugih turističnih krajih / na spletu / v "
           "medijih privablja številne tuje turiste.",
           "• Bližina avtoceste / lega ob Sloveniki omogoča prihod veliko tujih gostov, ki potujejo čez Slovenijo.",
           "• Prepoznavnost Postojnske jame je večja zaradi bogate tradicije turizma / jamske železnice."],
          dodatno=POJ2),
        Q(POK, 2, "Pojasnite pomen Postojnskih vrat z vidika prometa znotraj Evrope.",
          ["(2) ena od:",
           "• Skozi Postojnska vrata poteka cestna / železniška povezava iz Sredozemlja v Srednjo Evropo.",
           "• Postojnska vrata so najnižji prehod / prelaz na poti iz Sredozemlja v Srednjo Evropo.",
           "• Postojnska vrata so najnižji prehod čez alpsko-dinarsko / dinarsko pregrado in zato pomembna za "
           "tranzitni promet.",
           "• Zaradi najnižjega prehoda poteka skozi Postojnska vrata V. panevropski koridor / Slovenika / avtocesta "
           "A1."],
          dodatno=POJ2),
    ]),
]

RAZ2 = {
    1: "Leta 1830 je na Zemlji živela približno 1 milijarda ljudi. Tako hitro rast prebivalstva ima danes največ "
       "držav v Afriki.",
    2: "V razvitih državah ljudje načrtujejo družino, ženske so izobražene in zaposlene, za otroke se odločajo pozno, "
       "prebivalstvo pa se stara – zato je rojstev malo.",
    3: "Široka osnova piramide pomeni visoko rodnost, nad 20 ‰ (C). Ker je večina prebivalcev mladih, je splošna "
       "umrljivost (na 1000 prebivalcev) nizka (A). Starejših je zelo malo, zato pričakovana življenjska doba ni nad "
       "svetovnim povprečjem; Kitajska ima zaradi nizke rodnosti ožjo osnovo piramide.",
    4: "Politični begunci v Evropo prihajajo večinoma iz muslimanskih držav Azije in Afrike, zato se veča delež "
       "muslimanov in manjša delež kristjanov.",
    5: "V središču velemesta so zemljišča zelo draga, zato gradijo v višino: nebotičniki stojijo strnjeno, zelenih "
       "površin in prostora za ceste je malo.",
    6: "V Sloveniji so najbolj razširjene rjave pokarbonatne prsti na apnencu in dolomitu. Na raznolikost prsti je "
       "najbolj vplival razgiban relief.",
    7: "Oglejene prsti so sivo-modre, ker ni kisika; rdeča je jerovica (NE). Na silikatnem produ Mure in Drave so "
       "distrične (kisle) rjave prsti (NE). Na ilovici in glini voda zastaja, zato nastajajo mokrotne prsti (DA).",
    8: "Kočevsko (A) je redko poseljeno: po vojni so se izselili kočevarski Nemci, kmetijstvo so opustili, površine "
       "so se zarasle, območje je odmaknjeno in obmejno.",
    9: "Iglasti gozd z bukvijo v Posočju je značilen za višji gorski (subalpski) pas. V nižjem gorskem pasu "
       "prevladuje listnati (bukov) in mešani gozd.",
    10: "Ljudje so posekali veliko listnatega gozda (oglarjenje, steljarjenje), pogozdovali pa so z iglavci (smreka, "
        "črni bor), ker so gospodarsko donosnejši.",
    11: "Julijske Alpe (B) so iz apnenca, ki počasi prepereva in je prepusten, zato so prsti tanke, suhe in bazične "
        "(rendzine).",
    12: "V Goriških brdih prevladuje vinogradništvo. Nad gozdno mejo v Alpah so pašniki (planine).",
    13: "Po vojni so z agrarno reformo nacionalizirali del zemlje (DA). Delež kmetijstva v BDP po osamosvojitvi pada "
        "(NE). Majhne in razdrobljene kmetije so še vedno glavna ovira (DA).",
    14: "Na Krasu (A) so prsti plitve in skeletne, vode na površju ni, poleti je suša, burja pa odnaša prst.",
    15: "Deagrarizacija poteka na odmaknjenem Goričkem (C). Država pomaga s subvencijami mladim kmetom, podporo "
        "turizmu na kmetijah in boljšimi cestami.",
    16: "Toplejše podnebje podaljša vegetacijsko dobo in omogoča nove kulture tudi više. Hkrati prinaša več suš, "
        "toče in neurij, pozeb po zgodnjem brstenju in nove škodljivce.",
    17: "Potok ob izstopu iz hriba na ravnino izgubi moč in odloži gradivo v obliki pahljače – vršaj.",
    18: "Celjska kotlina je nizka ravnina z gričevjem iz terciarnih laporjev in glin (ostanki Panonskega morja) ter "
        "ima celinski padavinski režim s poletnim viškom.",
    19: "Prek Zahodnega predalpskega hribovja poteka razvodnica med Sočo in Savo (B), ceste pa vodijo po dolinah "
        "Poljanske in Selške Sore (C). V Idriji so kopali živo srebro, ne svinca.",
    20: "Šaleška jezera so ugrezninska: nastala so, ko se je površje ugreznilo nad izkopanim lignitom. Zaradi "
        "ugrezanja so naselja in ceste prestavili, ob jezerih so uredili rekreacijske površine.",
    21: "Ljubljansko kotlino zapolnjuje prod in pesek. Na najstarejši terasi so prsti dolgo spirane, kisle in slabo "
        "rodovitne, zato tam prevladuje gozd (npr. borov gozd na Sorškem polju).",
    22: "Mesto A je Postojna, reka B na Planinskem polju je Unica.",
    23: "Gre za Cerkniško polje (presihajoče jezero). Ob deževju in taljenju snega priteče več vode, kot je lahko "
        "odteče skozi požiralnike, kraška voda pa se dvigne nad dno polja.",
    24: "Nižji svet ob Idrijski prelomnici s kraškimi polji v porečju Ljubljanice je Notranjsko podolje. Hribovje z "
        "alpsko smerjo slemen in vinogradi je Gorjanci.",
    25: "Postojna ima svetovno znano Postojnsko jamo z jamsko železnico in dolgo turistično tradicijo, ob avtocesti "
        "pa je lahko dostopna tujcem, ki potujejo čez Slovenijo.",
    26: "Postojnska vrata so najnižji prehod čez dinarsko pregrado med Sredozemljem in Srednjo Evropo, zato tam "
        "potekata avtocesta in železnica (V. panevropski koridor).",
}
