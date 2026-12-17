# Geografija, jesenski rok 2023, 2. izpitni dan (M232-501-2-1, M232-501-2-2, navodila M232-501-2-3)
LETO = 2023
ROK = "jesenski"
IZVEDBA = 2
DATUM = "29. avgust 2023"
RIC = {
    "pola1": "https://www.ric.si/mma/M232-501-2-1.pdf/20240403061433/?m=1712117673",
    "pola2": "https://www.ric.si/mma/M232-501-2-2_reduced.pdf/20240408105602/?m=1712566562",
    "ocenjevanje": "https://www.ric.si/mma/M232-501-2-3.pdf/20240403061532/?m=1712117732",
}

POJ2 = "Za popolno pojasnitev 2 točki, za samo opis 1 točka."
POJ1 = "Za popolno pojasnitev 1 točka, za samo opis 0 točk."

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 1: Obča geografija – Regionalna geografija sveta in Evrope
# ---------------------------------------------------------------------------------------------------------------
POLA1 = [
    R("Obča", [
        Q(OBCA, 2, """Na črto pred opisoma napišite ime ustrezne plasti notranjosti Zemlje. Izbirajte med naslednjimi plastmi: plašč, astenosfera, pedosfera, litosfera, jedro.

______ Zgornja, trdna plast Zemlje, ki je razlomljena.
______ Plast delno staljenih, gnetljivih kamnin, ki se gibljejo v obliki konvekcijskih tokov.""",
          ["(1) litosfera", "(1) astenosfera"]),
        Q(OBCA, 2, """Litosferske plošče se stikajo na različne načine. Napišite vrsto stika, ki je na sliki 1 označen s črko A, in imenujte reliefno obliko, ki se je izoblikovala ob tem stiku.

Vrsta stika: ______
Reliefna oblika: ______""",
          ["(1) razmikanje (litosferskih / oceanskih plošč) / oddaljevanje / divergentni stik / divergenca",
           "(1) ena od: oceanski hrbet / hrbet / srednjeoceanski hrbet / srednjeatlantski hrbet / vulkanski otok / "
           "otok / otočje / podvodni vulkan / greben"],
          slika="Slika 1: zemljevid litosferskih plošč; puščica A kaže na stik sredi Atlantskega oceana med Južno "
                "Ameriko in Afriko."),
        Q(OBCA, 2, "Opišite dve pozitivni posledici vulkanizma.\n\n1 ______\n2 ______",
          ["(2) dve od:", "• rodovitna prst", "• geotermalna energija", "• vroča (topla) voda", "• rudna bogastva",
           "• nastanek novega površja / novo površje", "• turistični potencial"]),
        Q(OBCA, 2, "Pojasnite vzrok za vulkansko delovanje, ki je na sliki 7 v barvni prilogi označeno s številko 2.",
          ["(2) ena od:",
           "• Podrivanje / subdukcija / tonjenje / primikanje oceanske (litosferske) plošče pod kontinentalno "
           "(litosfersko) ploščo povzroči taljenje kamnin in dvig magme na površje / vulkanski izbruh.",
           "• Zaradi podrivanja / subdukcije oceanske plošče pod kontinentalno ploščo se poveča pritisk v notranjosti, "
           "kar povzroči izbruh magme na površje."],
          dodatno=POJ2,
          slika="Slika 7 (barvna priloga): blokdiagram stikov litosferskih plošč s številkami: 1 oceanski hrbet, 2 "
                "vulkani na celini nad mestom, kjer se oceanska plošča podriva pod celinsko, 3 in 4 vroča točka "
                "oziroma vulkan sredi plošče, 5 vulkani na otočnem loku."),
        Q(OBCA, 2, "V kratkem sestavku pojasnite razliko v potresni aktivnosti med območji mladonagubanih gorstev in "
                   "območji ščitov. Pri tem pravilno uporabite imeni vsaj dveh geoloških dob in ime ene izmed orogenez.",
          ["(2) Primera rešitve (pravilnih rešitev je več):",
           "• Območja mladonagubanih gorstev, ki so nastala z alpidsko orogenezo v terciarju (kenozoiku), so bolj "
           "potresno aktivna od ščitov iz predkambrija, saj so nastala na območju podrivanja (subdukcije) / "
           "približevanja litosferskih plošč (ta območja so še vedno aktivna).",
           "• Ker so območja ščitov iz predkambrija, so potresno manj aktivna od območij mladonagubanih gorovij iz "
           "terciarja (kenozoika), ki ležijo ob aktivnih stikih litosferskih plošč …"],
          dodatno="Za smiselno uporabljene tri pojme 2 točki, za dva pojma 1 točka."),
    ]),
    R("Svet 1", [
        Q(SVET, 1, """Na črto pred pravilno trditvijo napišite črko X.

______ Kambisoli so značilni za polsuha območja zmerno toplega pasu, najdemo pa jih tudi na jugu Avstralije.
______ Černozeme najdemo na polsuhih območjih notranje Azije in so primerni za rast žitaric.""",
          ["(1) X pred drugo trditvijo (černozemi)"]),
        Q(SVET, 2, """Za vsako izmed območij, ki sta na sliki 8 v barvni prilogi označeni s črkama A in B, imenujte prevladujočo skupino prsti.

A: ______
B: ______""",
          ["(1) A, ena od: prsti zmerno toplih in vlažnih območij / rdečkasto rumene prsti vročih predelov / feralsoli / "
           "feralitne prsti",
           "(1) B, ena od: tundrske prsti / glejsoli / prsti gorskih in hladnih območij"],
          slika="Slika 8 (barvna priloga): reliefni zemljevid Južne Amerike; A je v Amazonskem nižavju, B na skrajnem "
                "jugu celine (Patagonija, Ognjena zemlja)."),
        Q(SVET, 3, """Opišite eno značilnost naravnega rastlinstva za vsako od območij, ki sta na sliki 2 označeni s črkama C in D, ter imenujte podnebni dejavnik, ki je odločilno vplival na različnost naravnega rastlinstva na označenih območjih.

Opis za območje C: ______
Opis za območje D: ______
Podnebni dejavnik: ______""",
          ["(1) območje C, ena od:", "• prevladuje sušeljubno / kserofilno rastje / puščavsko rastje",
           "• rastlinstvo je prilagojeno na vročino",
           "• rastlinstvo je prilagojeno na sušo (preobraženi listi, dlakavi listi, globoke korenine, debela debla, "
           "sukulenti …)",
           "• redka poraščenost", "• majhna pestrost rastlinstva", "• majhen letni prirast",
           "• marsikje sploh ni rastlinstva …",
           "(1) območje D, ena od:", "• vegetacijska doba traja vse leto", "• bujno rastlinstvo / tropski deževni gozd",
           "• velika pestrost rastlinstva", "• velik letni prirast",
           "• etažnost (večnadstropnost) tropskega deževnega gozda",
           "• rastlinstvo, prilagojeno na obilico vlage / veliko količino padavin …",
           "(1) geografska širina"],
          slika="Slika 2: zemljevid rastlinskih pasov Afrike; C je v Sahari, D v Kongovski kotlini ob ekvatorju."),
        Q(SVET, 2, "S pomočjo slike 9 v barvni prilogi pojasnite, zakaj je puščavsko rastlinstvo v Severni Ameriki bolj "
                   "razširjeno na zahodnem delu celine in ne na njeni sredini, čeprav je sredina bolj oddaljena od "
                   "oceanov.",
          ["(2) ena od:",
           "• Vlažne zračne mase z zahodne strani ne morejo prek gorovij, zato je tam padavin zelo malo.",
           "• Celina je reliefno bolj odprta proti vzhodu, zato vplivi z morja sežejo z vzhodne strani dlje v notranjost "
           "celine.",
           "• Zaradi hladnega morskega toka ob zahodni obali je tam padavin manj.",
           "• Notranja stran gorovja je v padavinski senci, zato je tam padavin zelo malo.",
           "• Ob zahodnih vetrovih je notranja stran gorovja v zavetrni legi, zato tam prihaja do fenizacije.",
           "• Zaradi spuščanja zračnih mas prek gorovij se te sušijo in ogrevajo, zato je na notranji strani gorovij "
           "vroče in suho …"],
          dodatno=POJ2,
          slika="Slika 9 (barvna priloga): zemljevid naravnega rastlinstva ZDA in Kanade: tundra, iglasti gozd, mešani "
                "gozd, stepa, puščavsko rastlinstvo (na jugozahodu med gorovji), sredozemsko rastlinstvo in "
                "močvirja."),
        Q(SVET, 2, "Pojasnite ekološki pomen tropskega deževnega gozda.",
          ["(2) ena od:",
           "• Zaradi hitre rasti / bujne vegetacije to območje predstavlja pomemben ponor / veliko porabo ogljikovega "
           "dioksida.",
           "• Zaradi hitre in celoletne rasti je to območje pomemben proizvajalec kisika.",
           "• Zaradi ogromnih količin vode / vlage je to območje svetovni podnebni regulator.",
           "• Zaradi velike biotske pestrosti to območje predstavlja gensko banko / skrbi za ohranjanje živalskih in "
           "rastlinskih vrst …"],
          dodatno=POJ2),
    ]),
    R("Svet 2", [
        Q(SVET, 2, "Obkrožite črki pred pravilnima trditvama.",
          ["(1) B", "(1) C"],
          izbire=["Okoli 30 % površja Azije pokrivajo obdelovalne površine.",
                  "Največ kavčuka v Aziji pridobivajo na jugovzhodu celine.",
                  "V veliko azijskih državah se s kmetijstvom ukvarja večina prebivalstva.",
                  "Plantažno kmetijstvo je v Aziji najbolj razširjeno na vzhodu celine."]),
        Q(SVET, 2, """Opišite naravni vzrok za majhen delež obdelovalnih površin za vsako izmed pokrajin, ki sta na sliki 3 označeni s črkama A in B.

Opis za pokrajino A: ______
Opis za pokrajino B: ______""",
          ["(1) A, ena od:",
           "• sprane prsti / izpiranje prsti / slabo rodovitne prsti / prsti se hitro izčrpajo",
           "• velika količina padavin / nad 1500 mm padavin",
           "• rdečkasto rumene prsti vročih predelov / prsti vlažnih tropskih območij / feralsoli / feralitne prsti",
           "• ekvatorialno podnebje",
           "(1) B, ena od:", "• plitve / tanke prsti", "• nizka količina padavin / pod 500 mm padavin",
           "• prsti sušnih (in polsušnih) območij / puščavske prsti / arenosoli / suhe prsti",
           "• malo možnosti za namakanje / malo rek / nestalne tekoče vode",
           "• tropsko polsuho podnebje / tropsko suho in polsuho podnebje"],
          slika="Slika 3: reliefni zemljevid Afrike; A je v Kongovski kotlini, B v Kalahariju na jugu celine."),
        Q(SVET, 2, """Imenujte obliko kmetijstva, prikazano na sliki 10 v barvni prilogi, in obkrožite državo, v kateri je ta oblika kmetijstva najbolj razširjena.

Oblika kmetijstva: ______
DRŽAVA: Argentina · ZDA · Avstralija · Rusija · Kitajska""",
          ["(1) ena od: intenzivno (poljedelstvo) / monokulturno / tržno / sodobno / specializirano", "(1) ZDA"],
          slika="Slika 10 (barvna priloga): letalo škropi obsežno polje z ravnimi vrstami ene kulture."),
        Q(SVET, 2, """Slika 11 v barvni prilogi prikazuje tradicionalno kmetovanje v Andih. Pojasnite prednost in slabost (pomanjkljivost) takšnega načina obdelovanja zemlje.

Prednost: ______
Slabost: ______""",
          ["(1) prednost, ena od:",
           "• Z izdelavo / gradnjo teras so pridobili nove ravne obdelovalne površine.",
           "• S terasami / kulturnimi terasami so zavarovali prst pred erozijo / zmanjšali odtekanje vode.",
           "• S pridobitvijo ravnih površin je lažje obdelovanje zemlje / se lahko pridela več pridelka …",
           "(1) slabost, ena od:",
           "• Zaradi majhnosti teras je otežena strojna obdelava / je potrebno ročno delo.",
           "• Ročno obdelovanje potrebuje veliko delovne sile.",
           "• Zaradi ročnega obdelovanja je nižja produktivnost / se teže razvije tržno kmetijstvo.",
           "• Za vzdrževanje teras je potrebnega veliko vzdrževalnega dela …"],
          dodatno="Za dve pojasnitvi 2 točki, za eno pojasnitev ali dva opisa 1 točka.",
          slika="Slika 11 (barvna priloga): kmetijske terase na strmem pobočju v gorski dolini (Andi)."),
        Q(SVET, 2, "Primerjajte ekstenzivno živinorejo ZDA in Avstralije tako, da pojasnite razliko v povprečni "
                   "velikosti farm med državama.",
          ["(2) ena od:",
           "• Avstralija je bolj suha / manj namočena, zato so farme večje.",
           "• V Avstraliji pade manjša količina padavin, zato so farme večje.",
           "• V Avstraliji je manj travniškega rastlinstva, zato so farme večje.",
           "• Zaradi načrtne delitve zemlje / razdelitve na sekcije / omejitve pri nakupu so v ZDA farme manjše …"],
          dodatno="Za popolno pojasnitev 2 točki, za samo opis 1 točka. Upoštevamo tudi rešitve, ki pojasnjujejo vzroke "
                  "za manjše farme v ZDA."),
    ]),
    R("Evropa 1", [
        Q(EVR, 2, """Imenujte dva izmed podnebnih tipov v Evropi, ki se pojavljata ob petdesetem vzporedniku. Pomagajte si s sliko 4.

1 ______
2 ______""",
          ["(2) dve od:", "• oceansko / atlantsko", "• kontinentalno (celinsko) vlažno", "• kontinentalno (celinsko) polsuho",
           "• gorsko"],
          slika="Slika 4: reliefni zemljevid Evrope z vzporedniki; A je v Franciji ob Atlantiku, B v Ukrajini oziroma "
                "zahodni Rusiji."),
        Q(EVR, 2, """Imenujte prevladujočo vrsto padavin glede na nastanek na območjih, označenih s črkama A in B, na sliki 4 v nalogi 16.

Območje A: ______
Območje B: ______""",
          ["(1) ciklonske", "(1) konvekcijske"]),
        Q(EVR, 2, """Imenujte letni čas, v katerem vremenotvorno središče, ki je na sliki 12 v barvni prilogi označeno s črko B, pogosteje vpliva na vreme v Evropi. Napišite značilnosti dveh podnebnih elementov v času, ko se nad Evropo razširijo vplivi tega vremenotvornega središča.

Letni čas: ______
Značilnosti podnebnih elementov: 1 ______ 2 ______""",
          ["(1) poleti / poletje",
           "(1) dve od:", "• suho / brez padavin / jasno / sončno", "• visoke temperature / vroče",
           "• visok zračni tlak / anticiklon"],
          dodatno="Za dve pravilni rešitvi pri značilnostih 1 točka, za samo eno 0 točk.",
          slika="Slika 12 (barvna priloga): zemljevid zračnega tlaka in vetrov nad severnim Atlantikom in Evropo; B je "
                "območje visokega zračnega tlaka nad Atlantikom pri Azorih."),
        Q(EVR, 2, """Med klimogrami, prikazanimi na sliki 5, izpišite črko tistega, ki prikazuje podnebne značilnosti kraja na skrajnem severu Evrope. Pojasnite razliko v temperaturah med krajema, katerih podnebne značilnosti prikazujeta klimograma A in C.

Črka klimograma: ______
Pojasnitev: ______""",
          ["(1) A",
           "(1) ena od:",
           "• Zaradi vplivov toplega / Severnoatlantskega morskega toka / lege ob Atlantiku / oceanu se območje A "
           "počasneje segreva / ohlaja / so nižje temperaturne razlike (amplitude).",
           "• Zaradi lege v notranjosti kontinenta se območje C hitreje ohlaja / segreva, zato so poletne temperature "
           "višje, zimske pa nižje.",
           "• Zaradi lege v notranjosti kontinenta / celinskosti ima območje C večje temperaturne razlike (amplitude).",
           "• Zaradi nižje geografske širine / južnejše lege so na območju C višje poletne temperature."],
          dodatno=POJ1,
          slika="Slika 5: trije klimogrami. A: 345 mm, temperatura od okoli −4 do 10 °C, padavine vse leto majhne. "
                "B: 535 mm, od okoli −10 do 18 °C, padavine z viškom poleti. C: 549 mm, od okoli −15 do 20 °C, "
                "padavine z viškom poleti."),
        Q(EVR, 2, "Pojasnite vpliv podnebnih sprememb na turizem v Južni Evropi.",
          ["(2) ena od:",
           "• Zaradi visokih temperatur bodo potrebovali več energije za ohlajanje turističnih prostorov.",
           "• Zaradi ekstremno visokih temperatur / vročinskih skrajnosti se bo turistična sezona podaljšala v druge "
           "letne čase / daljša turistična sezona.",
           "• Turizem bo bolj izpostavljen ekstremnim učinkom vremena (poplave, vetrolom, toča, požari, plazovi), to pa "
           "bo oviralo turistično sezono.",
           "• Zaradi vročinskih valov bodo nekatere turistične dejavnosti na prostem spremenile delovni čas / ustavile "
           "delo.",
           "• Zaradi segrevanja ozračja se bodo nižje ležeča smučišča zapirala / bodo morala razširiti turistično "
           "ponudbo.",
           "• Zaradi večjega števila vročih dni se bo v hribovjih in gorovjih povečala možnost za poletni turizem."],
          dodatno=POJ2),
    ]),
    R("Evropa 2", [
        Q(EVR, 2, """Obkrožite jezikovno skupino, ki ji pripadajo Estonci, in večinsko versko pripadnost Slovakov.

ESTONCI: germanski jeziki · ugrofinski jeziki · keltski jeziki · baltski jeziki
SLOVAKI: pravoslavci · katoličani · protestanti""",
          ["(1) ugrofinski jeziki", "(1) katoličani"]),
        Q(EVR, 2, """Pod vsakim besedilom napišite ime evropske države, katere prebivalstvene značilnosti opisuje besedilo.

»Posledica centralizma se močno izraža tudi na jezikovnem področju. Med avtohtonim romanskim prebivalstvom je, poleg enega uradnega jezika, v rabi še okrog 23 drugih jezikov. Zaradi priseljevanja iz nekdanjih kolonij v državi živi visok delež muslimanov.«
Država: ______

»Za obdobje po letu 1990 sta značilni nizka stopnja rodnosti in visok delež odseljenega mladega prebivalstva. Država tudi po vstopu v EU leta 2007 doživlja demografsko krizo.«
Država: ______""",
          ["(1) Francija", "(1) ena od: Bolgarija / Romunija"]),
        Q(EVR, 2, """Imenujte narodnostno manjšino v Španiji, ki živi na območju, ki je na sliki 13 v barvni prilogi označeno s črko A, k trditvi pa napišite črko manjšine, ki jo trditev opisuje.

Ime narodnostne manjšine (A): ______
______ Po referendumu leta 2017 je narodnostna manjšina razglasila samostojnost, te pa matična država ni priznala.""",
          ["(1) Baski", "(1) B"],
          slika="Slika 13 (barvna priloga): zemljevid gostote prebivalstva v Evropi (od pod 1 do nad 200 preb./km²) z "
                "mesti. A je na severu Španije ob Biskajskem zalivu, B na severovzhodu Španije ob Sredozemlju."),
        Q(EVR, 2, """Iz legende na sliki 13 v barvni prilogi izpišite gostoto prebivalstva, ki prevladuje v Vlaški nižini, in pojasnite družbenogeografski vzrok za višjo gostoto prebivalstva v Porurju v primerjavi z Vlaško nižino.

Gostota prebivalstva: ______
Pojasnitev: ______""",
          ["(1) 25–100 (prebivalcev/km²)",
           "(1) Zaradi boljše gospodarske razvitosti v Porurju je več delovnih mest / so boljše možnosti zaposlovanja v "
           "industriji (drugih sekundarnih in terciarnih dejavnostih) / več velikih mest / boljša infrastruktura."],
          dodatno="Za popolno pojasnitev 1 točka, za samo opis 0 točk. Upoštevamo tudi rešitve, ki se nanašajo na "
                  "pojasnitev za Vlaško nižino."),
        Q(EVR, 2, """S pomočjo slike 6 izpišite črko krivulje, ki prikazuje starostno sestavo tujih državljanov EU, in pojasnite vzrok za razlike v starostni sestavi tujih državljanov v EU in državljanov EU.

Črka krivulje: ______
Pojasnitev: ______""",
          ["(1) B",
           "(1) ena od:",
           "• Zaradi priseljevanja predvsem mlajšega (zrelega) prebivalstva je višji delež tujcev med zrelim "
           "prebivalstvom / v starostnih skupinah od 25 do 50 let.",
           "• Zaradi priseljevanja predvsem mlajšega (zrelega) prebivalstva je manjši delež državljanov EU med zrelim "
           "prebivalstvom.",
           "• Zaradi večjega deleža priseljenega mlajšega prebivalstva je višja rodnost (višji naravni prirastek) pri "
           "tujcih.",
           "• Zaradi tradicije / kulture / verske pripadnosti je med priseljenim prebivalstvom višja rodnost.",
           "• Delež starega / starejšega prebivalstva je višji med državljani EU zaradi daljše življenjske dobe / "
           "višjega osebnega standarda …"],
          dodatno=POJ1,
          slika="Slika 6: dve krivulji starostne sestave (moški levo, ženske desno, v %), 1. 1. 2019. Krivulja A je "
                "enakomerna, najširša pri 50–60 letih in ima veliko starejših. Krivulja B je zelo široka pri 25–45 "
                "letih, starejših ima malo."),
    ]),
]

RAZ1 = {
    1: "Litosfera je trdna zgornja plast Zemlje (skorja in vrh plašča), razlomljena v plošče. Pod njo je astenosfera "
       "z delno staljenimi kamninami, v katerih potekajo konvekcijski tokovi, ki premikajo plošče.",
    2: "Sredi Atlantika se plošči razmikata (divergentni stik). Magma se dviga in tvori podvodno gorstvo – "
       "Srednjeatlantski hrbet, ponekod nastanejo vulkanski otoki (Islandija).",
    3: "Vulkanski pepel prepereva v rodovitno prst, vulkanizem daje geotermalno energijo in vročo vodo, rude ter "
       "privablja turiste. Dve posledici prineseta 2 točki.",
    4: "Pri številki 2 se oceanska plošča podriva pod celinsko; ko tone, se segreva, kamnine se talijo in magma se "
       "dviga na površje – nastanejo vulkani (npr. Andi). Poveži subdukcijo s taljenjem in izbruhom.",
    5: "Npr.: Mladonagubana gorstva (Alpe, Himalaja) so nastala v alpidski orogenezi v terciarju na stikih plošč, ki se "
       "še premikajo, zato so pogosti potresi. Ščiti so iz predkambrija, stari in sredi plošč, zato so potresno "
       "mirni. Uporabiti moraš dve dobi in orogenezo.",
    6: "Černozjomi so v suhih stepah notranje Azije in so zelo primerni za žita. Kambisoli (rjave prsti) so značilni "
       "za vlažne zmerne gozdove, ne za polsuha območja.",
    7: "V Amazonskem nižavju (A) so rdeče in rumene feralitne prsti vročih in vlažnih območij. Na hladnem skrajnem "
       "jugu (B) so prsti hladnih in gorskih območij (tundrske prsti, glejsoli).",
    8: "V Sahari (C) je rastlinstva malo, prilagojeno je na sušo in vročino. V Kongovski kotlini (D) raste bujen, "
       "večnadstropen tropski deževni gozd, ki raste vse leto. Razliko povzroča geografska širina (ekvatorialni pas "
       "ob ekvatorju in subtropski suhi pas ob povratniku).",
    9: "Na zahodu so visoka gorovja (Sierra Nevada, Kaskade, Skalno gorovje), ki zadržijo vlažen zrak s Tihega oceana; "
       "notranjost za njimi je v padavinski senci. Osrednje nižavje je odprto in vlažen zrak priteka z Mehiškega "
       "zaliva.",
    10: "Tropski deževni gozd veže ogromno CO₂ in proizvaja kisik, uravnava kroženje vode in podnebje ter hrani "
        "večino rastlinskih in živalskih vrst – je genska banka sveta.",
    11: "Kavčuk pridobivajo predvsem v jugovzhodni Aziji (Tajska, Indonezija, Malezija) (B). V številnih azijskih "
        "državah se s kmetijstvom ukvarja večina ljudi (C). Obdelanih je okoli 15 % Azije, plantaže pa so predvsem na "
        "jugu in jugovzhodu.",
    12: "V Kongovski kotlini (A) so obilne padavine prsti izprale, zato so revne in se hitro izčrpajo. V Kalahariju "
        "(B) je premalo padavin in rek, prsti so tanke in suhe.",
    13: "Na sliki letalo škropi veliko polje ene kulture – intenzivno, specializirano tržno poljedelstvo, najbolj "
        "razširjeno v ZDA.",
    14: "Terase dajo ravne njive na strmem pobočju in varujejo prst pred erozijo. So pa majhne, zato ni mogoča "
        "strojna obdelava; delo je ročno, naporno in produktivnost nizka.",
    15: "Avstralija je bolj suha in ima manj trave, zato potrebuje vsaka žival več pašnika in so farme (posestva) "
        "ogromne. V ZDA je več padavin, zemlja pa je bila razdeljena na manjše parcele.",
    16: "Ob 50. vzporedniku se od zahoda proti vzhodu vrstijo oceansko, kontinentalno vlažno in kontinentalno polsuho "
        "podnebje, v gorah pa gorsko.",
    17: "Na zahodu Evrope (A) prinašajo padavine cikloni s frontami. V notranjosti celine (B) poleti nastajajo "
        "konvekcijske nevihte, ko se kopno močno segreje.",
    18: "Azorski anticiklon (B) se poleti razširi nad Evropo; takrat je vroče, sončno in suho, z visokim zračnim "
        "tlakom. Dve značilnosti prineseta točko.",
    19: "Klimogram A ima hladna poletja (okoli 10 °C) in milo zimo za to širino – to je skrajni sever Evrope ob "
        "Atlantiku. C je v notranjosti celine: zato so poletja toplejša, zime pa mrzlejše kot v A, kjer temperature "
        "blaži Severnoatlantski tok.",
    20: "Podnebne spremembe prinašajo vroča poletja in vročinske valove, požare in neurja, zato bodo turisti poleti "
        "manj prihajali; sezona se bo premaknila v pomlad in jesen, več bo potreb po hlajenju. Pojasni spremembo in "
        "posledico.",
    21: "Estonščina je ugrofinski jezik (sorodna finščini). Slovaki so večinoma katoličani.",
    22: "Centralizem, en uradni jezik in priseljenci iz kolonij opisujejo Francijo. Bolgarija in Romunija sta v EU "
        "vstopili leta 2007 in imata nizko rodnost in množično odseljevanje mladih.",
    23: "A na severu Španije ob Biskajskem zalivu je Baskija – Baski. Referendum o samostojnosti leta 2017 so izvedli v "
        "Kataloniji (B).",
    24: "V Vlaški nižini prevladuje gostota 25–100 preb./km². Porurje je gosteje poseljeno zaradi razvite industrije in "
        "storitev, velikih mest, delovnih mest in dobre infrastrukture.",
    25: "Krivulja B ima zelo veliko ljudi v starosti 25–45 let – to so tuji državljani, ker se v EU priseljujejo "
        "predvsem mladi delavci. Državljani EU (A) so starejši zaradi nizke rodnosti in dolge življenjske dobe.",
}

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 2: Obča geografija – Geografija Slovenije
# ---------------------------------------------------------------------------------------------------------------
POLA2 = [
    R("Obča", [
        Q(OBCA, 2, "Imenujte gospodarski panogi, ki sta lahko prizadeti ob nesreči, prikazani na sliki 8 v barvni "
                   "prilogi.\n\n1 ______\n2 ______",
          ["(2) dve od:", "• ribištvo / ribolov", "• turizem", "• promet / transport", "• trgovina",
           "• ribogojništvo / gojenje školjk", "• solinarstvo"],
          slika="Slika 8 (barvna priloga): letalski posnetek tankerja na morju, okoli katerega se razliva nafta."),
        Q(OBCA, 2, """Pod vsakim besedilom napišite energijski vir, ki je opisan.

»Obnovljivi vir energije dolgoročno predstavlja velik potencial za proizvodnjo energije. Bolj intenzivno ga izrabljajo v zadnjem desetletju. Je čist, obnovljiv vir energije, ki ima majhen vpliv na okolje. Največji potencial za njegovo izkoriščanje je na območjih stalnega visokega zračnega tlaka.«
Energijski vir: ______

»Proizvodnja elektrike je najbolj smotrna v bližini tega vira. Ne obstaja veliko primernih lokacij za izkoriščanje teh zelo velikih zalog energije, ki nastaja in je shranjena v notranjosti Zemlje. Možnost uporabe te vrste energije je odvisna od temperature vode.«
Energijski vir: ______""",
          ["(1) ena od: sončna energija / Sončeva energija / energija Sonca",
           "(1) geotermalna energija / vrelci vroče vode"]),
        Q(OBCA, 2, """Opišite dve možni posledici v besedilu opisane gospodarske dejavnosti na pokrajino v bolivijskih Andih.

»Po nekaterih ocenah je visoko v bolivijskih Andih sedemdeset odstotkov vseh svetovnih zalog litija. Do koder sega pogled, se sijoča belina največjega slanišča na svetu preliva z nežno modrino ostro čistega zraka visokogorske puščave sredi bolivijskih Andov. Podoba Salar de Uyunija, ene največjih naravnih znamenitosti našega planeta, na jasen dan od daleč deluje kot velikanska fatamorgana. Od blizu – kot čudež. Morda ne bo več dolgo tako. Delavci z debelimi svedri vrtajo v sol in mineralno tvarino pod njo, kjer je, ujet med velikimi količinami magnezija in kalija, litij – glavno gonilo baterij vseh elektronskih napravic, ključno gonilo 21. stoletja. Kaj bo »belo zlato« prineslo Boliviji? Naravna bogastva, ki so bila vedno prekletstvo bolivijskega prebivalstva, bi morala končno postati njegova velika prednost in moč; jedro gospodarstva in socialnih programov. A za zdaj se to – razen nekaj osamljenih primerov – še ni zgodilo.«

1 ______
2 ______""",
          ["(2) dve od:", "• gradnja rudarskih / industrijskih obratov", "• odlagališča jalovine / odpadkov",
           "• gradnja naselij / gostejša poselitev", "• razvoj storitvenih dejavnosti",
           "• gradnja prometnic / prometne infrastrukture",
           "• degradacija okolja (onesnaževanje okolja / uničevanje narave / naravne podobe pokrajine / slanišč)"]),
        Q(OBCA, 2, """Pojasnite razmestitveni dejavnik za postavitev znanstveno-tehnoloških parkov in opišite njihov videz.

Pojasnitev: ______
Opis: ______""",
          ["(1) pojasnitev, ena od:",
           "• Ker potrebujejo veliko izobražene delovne sile, se razvijajo v bližini univerz.",
           "• Zaradi raziskovalnega dela / inovativnosti se razvijajo v bližini univerz.",
           "• Zaradi lažje dostopnosti se razvijajo v bližini avtocest / letališč / prometnic.",
           "• Za raziskave potrebujejo moderno infrastrukturo / promet in telekomunikacije.",
           "• Zaradi nenehnega vlaganja v razvoj potrebujejo veliko kapitala / nastajajo na gospodarsko razvitih "
           "območjih.",
           "(1) opis, ena od:", "• urejene / sodobne stavbe", "• sodobna arhitektura",
           "• veliko zelenih površin / parkov", "• urejena parkirišča", "• urejena okolica", "• vodne površine …"],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk."),
        Q(OBCA, 2, "Pojasnite prednost elektrarn, prikazanih na sliki 9 v barvni prilogi.",
          ["(2) ena od:",
           "• Ker ni izgorevanja fosilnih goriv, elektrarne v ozračje ne izpuščajo toplogrednih plinov / ne "
           "onesnažujejo ozračja.",
           "• Ker so manj odvisne od vremenskih vplivov, te elektrarne nemoteno delujejo vse leto / zagotavljajo velike "
           "/ stalne zaloge elektrike.",
           "• Zaradi velike energijske vrednosti potrebujejo manjše količine goriva.",
           "• Prevoz je cenejši zaradi manjše količine goriva."],
          dodatno=POJ2,
          slika="Slika 9 (barvna priloga): fotografija jedrske elektrarne s kupolo reaktorja ob reki in daljnovodih."),
    ]),
    R("Slovenija 1", [
        Q(SLO, 2, """S pomočjo slike 1 dopolnite povedi.

Reka, ki je na sliki 1 označena s črko A, teče v porečju ______.
Jezero, ki je na sliki 1 označeno s črko B, je ______ nastanka.""",
          ["(1) ena od: Lahinje / Kolpe / Save / Donave", "(1) ena od: kraškega / erozijskega / vglobljenega / naravnega"],
          slika="Slika 1: senčen zemljevid Slovenije z rekami. A je reka v Beli krajini na jugovzhodu, B jezero na "
                "Notranjskem oziroma Kočevskem, C kraj v Zgornjesavski dolini na severozahodu, D kraj na Pohorju."),
        Q(SLO, 2, "Obkrožite črki pred dvema pravilnima trditvama.",
          ["(1) B", "(1) D"],
          izbire=["Slanost slovenskega morja je pod svetovnim povprečjem.",
                  "Onesnaženost slovenskih rek se zmanjšuje.",
                  "Večina slovenskih jezer je nastala zaradi posegov ljudi v okolje.",
                  "Gostota rek in potokov je v flišnih pokrajinah večja, kot je na ravninah in v kotlinah Slovenije.",
                  "Reke, ki izvirajo v Obpanonskih pokrajinah, imajo največji pretok poleti."]),
        Q(SLO, 2, """Hidrogram na sliki 2 prikazuje rečni režim ene izmed slovenskih rek. Obkrožite območje v Sloveniji, kjer ima reka prikazan rečni režim, in ta rečni režim imenujte.

OBMOČJE: severozahod · severovzhod · jugozahod · jugovzhod
Rečni režim: ______""",
          ["(1) jugovzhod", "(1) ena od: dežno-snežni / pluvialno-nivalni / mešani"],
          slika="Slika 2: hidrogram mesečnih pretokov (m³/s): viški aprila (okoli 347) in novembra (okoli 369), nižek "
                "avgusta (okoli 155)."),
        Q(SLO, 2, "Na sliki 3 so s črkami označena porečja večjih slovenskih rek. Pojasnite, zakaj so nekatere "
                  "razvodnice na sliki 3 označene s prekinjeno črto.",
          ["(2) ena od:",
           "• Zaradi prepustnih kamnin / apnenca se voda pretaka pod površjem.",
           "• Zaradi prepustnih kamnin voda ponikne in se ne ve natančno, kam se steka.",
           "• Zaradi prevladujočega podzemnega pretakanja vode se ne ve natančno, kam se stekajo vode.",
           "• Vode poniknejo, zato je težko določiti smer pretakanja.",
           "• Zaradi kraškega površja je težko določiti razvodnico."],
          dodatno=POJ2,
          slika="Slika 3: obris Slovenije s porečji, označenimi s črkami A–E; nekatere razvodnice na Notranjskem in "
                "Primorskem so narisane s prekinjeno črto."),
        Q(SLO, 2, "V krajše, vsebinsko smiselno besedilo povežite vse naštete pojme: mokrišče, poplave, odnos do okolja, "
                  "melioracije.",
          ["(2) Primera rešitve (pravilnih rešitev je več):",
           "• Zaradi skrbnejšega odnosa do okolja smo omejili melioracije. Številna mokrišča smo zaščitili in s tem tudi "
           "zmanjšali nevarnost poplav.",
           "• Z melioracijo (izsuševanjem) mokrišč se je njihov obseg precej zmanjšal. Ker nas (zaradi uravnavanja "
           "rečnega pretoka) varujejo pred poplavami, smo jih začeli ohranjati. K temu je pripomoglo tudi to, da se je "
           "naš odnos do okolja spremenil …"],
          dodatno="Smiselno uporabljeni štirje pojmi 2 točki, trije ali dva pojma 1 točka, en pojem 0 točk."),
    ]),
    R("Slovenija 2", [
        Q(SLO, 2, """Napišite vejo obče geografije, v katero spadata geografija turizma in geografija prometa, ter vejo geografije, ki proučuje promet in turizem z vsemi geografskimi dejavniki v določeni pokrajini.

Veja obče geografije: ______
Veja geografije: ______""",
          ["(1) ena od: družbena geografija / ekonomska geografija / gospodarska geografija", "(1) regionalna geografija"]),
        Q(SLO, 2, """Sliki 4 in 5 prikazujeta prometno omrežje v Sloveniji. Napišite številko slike, ki prikazuje avtocestno omrežje, in imenujte panevropski prometni koridor, po katerem poteka avtocesta, ki povezuje obalo s severovzhodnim delom države.

Številka slike: ______
Prometni koridor: ______""",
          ["(1) 5", "(1) peti / V. / 5. (panevropski) koridor"],
          slika="Slika 4: zemljevid Slovenije z barvnimi debelimi črtami in puščicami (prometni koridorji). Slika 5: "
                "zemljevid Slovenije z avtocestnimi kraki v več barvah, ki se stikajo pri Ljubljani."),
        Q(SLO, 2, """Dopolnite povedi tako, da imenujete naselji.

Od železniške proge, ki povezuje Maribor in Koper, se proti Madžarski proga odcepi v ______.
Če se iz Celja z vlakom peljemo proti Ljubljani, se proti Zagrebu proga odcepi v ______.""",
          ["(1) Pragerskem", "(1) Zidanem Mostu"]),
        Q(SLO, 2, """Na sliki 1 v nalogi 6 sta s črkama C in D označena dva slovenska turistična kraja s smučarsko tradicijo. Napišite črko kraja, ki ima boljše naravne pogoje za smučarski turizem, in pojasnite svojo odločitev.

Črka kraja: ______
Pojasnitev: ______""",
          ["(1) C",
           "(1) ena od:", "• Zaradi višje nadmorske višine je višja snežna odeja / daljša smučarska sezona.",
           "• Zaradi višje nadmorske višine so nižje temperature.",
           "• Večja količina padavin / nižje temperature zagotavljajo dolgotrajnejšo snežno odejo.",
           "• Lega v alpskem svetu omogoča širjenje smučišča v visokogorju.",
           "• Zaradi višje nadmorske višine je območje manj občutljivo za globalno segrevanje …"],
          dodatno="Za popolno pojasnitev 1 točka, za samo opis 0 točk. Upoštevamo tudi pojasnitve, ki se nanašajo na "
                  "črko D."),
        Q(SLO, 2, "Pojasnite vpliv pandemije covida-19 na ekološke posledice turizma v Sloveniji v letu 2020.",
          ["(2) ena od:",
           "• Manj turistov pomeni manj emisij prometa / manjšo porabo energije / manj odpadkov / manjši pritisk na "
           "prostor in druge naravne vire.",
           "• Zaradi omejitve gibanja je bil ponekod večji pritisk na lokalna turistična območja / lokalne točke "
           "obiska …"],
          dodatno=POJ2),
    ]),
    R("Slovenija – pokrajine 1", [
        Q(POK, 2, "Med naštetimi geografskimi imeni obkrožite dve, ki nista planoti.\n\nVrata · Pokljuka · Komna · "
                  "Triglav · Velika planina",
          ["(1) Vrata", "(1) Triglav"]),
        Q(POK, 2, """Pri vsaki trditvi obkrožite ime jezera, ki ga trditev opisuje. Če trditev velja za obe jezeri, obkrožite obe imeni.

Ker je pretočno, je manj onesnaženo. Blejsko jezero · Bohinjsko jezero
Nastalo je za čelno moreno po umiku ledenika. Blejsko jezero · Bohinjsko jezero
Zaradi termalnih vrelcev se je turizem razvil prej. Blejsko jezero · Bohinjsko jezero""",
          ["(2) Bohinjsko jezero; Blejsko jezero in Bohinjsko jezero; Blejsko jezero"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve ali eno 1 točka."),
        Q(POK, 2, """S pomočjo slike 6 k črkama A in B napišite ustrezno rabo tal (zemljiško kategorijo) v Julijskih Alpah. Napišite obliko kmetijstva, ki je značilna za Julijske Alpe.

Raba tal (zemljiška kategorija) A: ______, B: ______
Oblika kmetijstva: ______""",
          ["(2) A: pašnik; B: gozd; oblika kmetijstva, ena od: ekstenzivna (živinoreja / govedoreja) / mlečna / mesna "
           "govedoreja / pašništvo / pašna živinoreja / planinsko pašništvo / planšarstvo / tradicionalna"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka.",
          slika="Slika 6: stolpčni graf rabe tal v Julijskih Alpah (1994): njive, vinogradi in sadovnjaki skoraj nič, "
                "travniki okoli 5 %, A okoli 15 %, B okoli 45 %, ostalo okoli 15 %."),
        Q(POK, 2, """Slika 10 v barvni prilogi prikazuje del Karavank z značilno alpsko slemenitvijo. Obkrožite stran neba, s katere je posneta fotografija, in imenujte kamnino, ki gradi najvišje vrhove na sliki.

STRAN NEBA: vzhod · zahod · sever · jug
Kamnina: ______""",
          ["(1) zahod", "(1) apnenec"],
          slika="Slika 10 (barvna priloga): pogled vzdolž ozkega, dolgega grebena Karavank; v ospredju travnato sleme, "
                "v ozadju skalnati vrhovi."),
        Q(POK, 2, """S pomočjo slike 11 v barvni prilogi imenujte dolino v zahodnem delu Triglavskega narodnega parka, kjer je največ počitniških domov. Pojasnite vzrok za naraščanje števila prebivalcev v naseljih na severnem in severovzhodnem obrobju Triglavskega narodnega parka v primerjavi z naselji znotraj parka.

Dolina: ______
Pojasnitev: ______""",
          ["(1) ena od: Trenta / Zgornja Soška dolina",
           "(1) pojasnitev, ena od:",
           "• Na obrobju ležijo večja naselja, kjer je več delovnih mest / večja možnost zaposlitve.",
           "• Zaradi lege ob avtocesti je boljša povezava z večjimi mesti / večja mobilnost prebivalstva.",
           "• Znotraj Triglavskega narodnega parka je strog naravovarstveni režim, zato se naselja ne morejo širiti / "
           "niso dovoljeni posegi v naravo / je slabša prometna povezava.",
           "• V Triglavskem narodnem parku je omejena gospodarska dejavnost, to pa ne spodbuja priseljevanja."],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk.",
          slika="Slika 11 (barvna priloga): zemljevid Triglavskega narodnega parka s krogi, ki kažejo spreminjanje "
                "števila prebivalcev naselij (1991–2010), in znaki za počitniške domove; največ počitniških domov je v "
                "dolini na zahodu parka."),
    ]),
    R("Slovenija – pokrajine 2", [
        Q(POK, 2, """Imenujte reko, ki je na sliki 12 v barvni prilogi označena s črko A, in eno od pokrajin Obpanonske Slovenije, kjer so pomembne zaloge podtalnice.

A (reka): ______
Pokrajina: ______""",
          ["(1) Pesnica",
           "(1) ena od: Dravsko-Ptujsko polje / Dravsko polje / Ptujsko polje / Pomurska ravnina / Vzhodna Krška "
           "kotlina / Krška kotlina / Mursko polje / Ravensko / Dolinsko / Apaško polje"],
          slika="Slika 12 (barvna priloga): zemljevid severovzhodne Slovenije med Ptujem in Mursko Soboto; A kaže na "
                "reko, ki teče skozi Slovenske gorice proti Dravi pri Ptuju."),
        Q(POK, 2, """Pred vsako trditvijo napišite črko S, če opisuje Slovenske gorice, oziroma črko P, če opisuje Pomursko ravnino.

______ Pokrajino sestavljajo večinoma slabo sprijeti terciarni sedimenti.
______ Je ena najmanj gozdnatih pokrajin s približno 10 % njivskih površin Slovenije.
______ V preteklosti je bila v pokrajini dobro razvita tekstilna industrija.
______ Strugi največjih rek sta močno regulirani.""",
          ["(2) S; P; P; S"],
          dodatno="Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka."),
        Q(POK, 2, """V Obpanonskih pokrajinah je več mineralnih in termalnih vrelcev, ki se pogosto uporabljajo za kopanje in plavanje v zdraviliškem turizmu. Opišite še dva primera rabe teh izvirov, katerih lokacije so prikazane na sliki 7.

1 ______
2 ______""",
          ["(2) dve od:", "• ogrevanje stavb / daljinsko ogrevanje", "• stekleničenje (mineralne) vode",
           "• ogrevanje rastlinjakov / steklenjakov / tal"],
          slika="Slika 7: zemljevid Slovenije z lokacijami izrabe geotermalne energije (rdeči znaki) in termalnih "
                "zdravilišč; največ jih je v Pomurju in Posavju."),
        Q(POK, 2, """Sliki 13 in 14 v barvni prilogi prikazujeta dve osnovni reliefni obliki v Obpanonskih pokrajinah. Napišite prevladujočo kamnino v pokrajini, ki je prikazana na sliki 13, in pojasnite, zakaj v tej pokrajini, v primerjavi s pokrajino na sliki 14, ni vinogradov.

Kamnina (pokrajina na sliki 13): ______
Pojasnitev: ______""",
          ["(1) ena od: prod / prod in pesek",
           "(1) ena od:",
           "• Pokrajina na sliki 13 je dno ravnine / nižine, kjer se pojavlja temperaturna inverzija / obrat, ki ovira "
           "rast vinske trte.",
           "• Pokrajina na sliki 14 leži v termalnem pasu nad dnom kotline / ravnine in je zunaj območja temperaturne "
           "inverzije / tu so višje povprečne letne temperature.",
           "• Ker je pokrajina na sliki 13 nižje, je tu večja možnost pozebe.",
           "• Ker je pokrajina na sliki 14 višje, je tu manjša možnost pozebe."],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk.",
          slika="Slika 13 (barvna priloga): pogled na ravnino z njivami in naselji. Slika 14: gričevje z vinogradi na "
                "pobočjih in hišami na slemenih."),
        Q(POK, 2, "Z opisom vzroka in posledice pojasnite starostno sestavo prebivalstva Goričkega.",
          ["(2) ena od:",
           "• Zaradi odseljevanja mladega prebivalstva je prebivalstvo Goričkega starejše.",
           "• Zaradi prometne izoliranosti / obrobne lege / pomanjkanja regionalnega središča je na Goričkem več "
           "starejšega prebivalstva / je indeks starosti prebivalstva visok.",
           "• Zaradi pomanjkanja delovnih mest se mlado prebivalstvo odseljuje …"],
          dodatno=POJ2),
    ]),
]

RAZ2 = {
    1: "Na sliki se iz tankerja razliva nafta. Onesnaženje morja prizadene ribištvo in gojenje školjk, turizem na "
       "obali, pa tudi promet in solinarstvo.",
    2: "Sončna energija ima največji potencial v območjih stalnega visokega tlaka (puščave ob povratnikih), kjer je "
       "jasno vse leto. Energija iz notranjosti Zemlje, vezana na vročo vodo, je geotermalna energija.",
    3: "Pridobivanje litija pomeni gradnjo rudnikov, obratov, cest in naselij, odlagališča odpadkov in uničevanje "
       "slanišča, hkrati pa nova delovna mesta in storitve. Dve posledici prineseta 2 točki.",
    4: "Znanstveno-tehnološki parki nastajajo ob univerzah (izobraženi ljudje, raziskave) in dobrih prometnih "
       "povezavah. So urejeni: sodobne stavbe, zelenice, parkirišča in vodne površine.",
    5: "Jedrska elektrarna ne kuri fosilnih goriv, zato ne izpušča CO₂, deluje vse leto neodvisno od vremena in "
       "potrebuje malo goriva. Pojasni prednost z vzrokom.",
    6: "Reka v Beli krajini (Lahinja) spada v porečje Kolpe, ta pa v porečje Save in Donave. Jezero B je naravno, "
       "kraškega oziroma vglobljenega nastanka.",
    7: "Onesnaženost rek se zaradi čistilnih naprav in manj industrije zmanjšuje (B). Na neprepustnem flišu je rečna "
       "mreža gostejša kot na prodnatih ravninah (D). Slanost morja je nad povprečjem, večina jezer je naravnih, "
       "obpanonske reke pa imajo dežni režim z viški jeseni in spomladi.",
    8: "Dva viška (pomlad, jesen) in nižek poleti pomenita dežno-snežni režim; tak ima npr. Sava na jugovzhodu "
       "(Čatež).",
    9: "Na krasu voda ponikne in teče po podzemlju, pogosto pod površinskimi razvodnicami. Zato ni povsem jasno, kam "
       "se steka, in razvodnice so narisane s prekinjeno črto.",
    10: "Npr.: Z melioracijami smo nekoč izsuševali mokrišča in tako izgubili naravno zaščito pred poplavami. Danes je "
        "naš odnos do okolja skrbnejši, zato mokrišča varujemo. Uporabi vse štiri pojme.",
    11: "Geografija prometa in turizma spadata v družbeno (gospodarsko) geografijo. Vse dejavnike skupaj v določeni "
        "pokrajini proučuje regionalna geografija.",
    12: "Avtocestno omrežje s kraki, ki se stikajo v Ljubljani, je na sliki 5. Avtocesta Koper–Ljubljana–Maribor–"
        "Lendava poteka po 5. panevropskem koridorju.",
    13: "Proga proti Madžarski se od proge Maribor–Koper odcepi na Pragerskem. Proga proti Zagrebu se od proge Celje–"
        "Ljubljana odcepi v Zidanem Mostu.",
    14: "C je v Zgornjesavski dolini v Alpah (Kranjska Gora), D na Pohorju. C leži v hladnejšem alpskem svetu z več "
        "snega, zato je sezona daljša in snežna odeja bolj zanesljiva.",
    15: "Leta 2020 je bilo zaradi pandemije manj turistov, zlasti tujih: manj prometa, izpustov in odpadkov. Hkrati so "
        "domači turisti preplavili priljubljene izletniške točke, kjer se je pritisk na naravo povečal.",
    16: "Pokljuka, Komna in Velika planina so planote. Vrata so ledeniška dolina pod Triglavom, Triglav pa je vrh.",
    17: "Bohinjsko jezero je pretočno (Savica priteče, Sava Bohinjka odteče), zato je čistejše. Obe jezeri sta "
        "nastali po umiku ledenika ob morenah. Na Bledu so termalni vrelci, zato se je tam turizem razvil prej.",
    18: "V Julijskih Alpah je največ gozda (B) in pašnikov (A), njiv skoraj ni. Kmetijstvo je ekstenzivna pašna "
        "živinoreja oziroma planšarstvo.",
    19: "Karavanke so dolg greben v smeri vzhod–zahod; fotografija je posneta vzdolž grebena z zahoda. Najvišje vrhove "
        "gradi apnenec.",
    20: "Največ počitniških domov je v Trenti (Zgornje Posočje). Naselja na obrobju parka (ob Zgornjesavski dolini in "
        "avtocesti) rastejo, ker je tam več dela in boljših povezav, v parku pa so gradnja in dejavnosti omejene.",
    21: "Reka A, ki teče skozi Slovenske gorice proti Dravi, je Pesnica. Velike zaloge podtalnice so v prodnih "
        "ravninah: Dravsko-Ptujsko polje, Mursko polje, Krška kotlina.",
    22: "Slovenske gorice so iz slabo sprijetih terciarnih sedimentov (S). Pomurska ravnina ima malo gozda in veliko "
        "njiv (P) in je imela tekstilno industrijo (P). V Slovenskih goricah sta močno regulirani strugi Pesnice in "
        "Ščavnice (S).",
    23: "Termalno vodo poleg kopanja uporabljajo za ogrevanje stavb in rastlinjakov, mineralno vodo pa stekleničijo "
        "(Radenska, Rogaška). Dva primera prineseta 2 točki.",
    24: "Ravnina (slika 13) je iz proda in peska. Na dnu ravnine se pozimi in spomladi zadržuje hladen zrak "
        "(temperaturni obrat), zato je nevarnost pozeb večja; vinogradi so v termalnem pasu na gričevju (slika 14).",
    25: "Goričko je obrobno, prometno odmaknjeno in brez delovnih mest, zato se mladi odseljujejo, ostajajo pa "
        "starejši – prebivalstvo je staro. Pojasni vzrok in posledico.",
}
