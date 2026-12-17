# Geografija, spomladanski rok 2026 (M261-501-1-1, M261-501-1-2, navodila M261-501-1-3)
LETO = 2026
ROK = "spomladanski"
DATUM = "3. junij 2026"
RIC = {
    "pola1": "https://www.ric.si/mma/M261-501-1-1.pdf/2026100708353443/?m=1791354934",
    "pola2": "https://www.ric.si/mma/M261-501-1-2.pdf/2026100708353596/?m=1791354935",
    "ocenjevanje": "https://www.ric.si/mma/M261-501-1-3.pdf/2026100708353435/?m=1791354934",
}

POJ2 = "Za popolno pojasnitev 2 točki, za samo opis 1 točka."
POJ1 = "Za popolno pojasnitev 1 točka, za samo opis 0 točk."

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 1: Obča geografija – Regionalna geografija sveta in Evrope
# ---------------------------------------------------------------------------------------------------------------
POLA1 = [
    R("Obča", [
        Q(OBCA, 2, """Imenujte pedogenetski dejavnik, ki najpomembneje vpliva na razporeditev skupin prsti na svetu, in obkrožite lastnost prsti, ki vpliva na zadrževanje vode v prsti.

Pedogenetski dejavnik: ______
LASTNOST PRSTI: pH · tekstura · barva""",
          ["(1) podnebje", "(1) tekstura"]),
        Q(OBCA, 2, """Imenujte skupino prsti, ki nastaja na območju, ki je na sliki 8 v barvni prilogi označeno s črko A, in skupino naravnega rastlinstva, ki porašča območje, označeno s črko B.

Skupina prsti (A): ______
Skupina naravnega rastlinstva (B): ______""",
          ["(1) ena od:", "• sive sprane prsti", "• podzoli", "• prsti gorskih in hladnih območij",
           "(1) tundrsko rastlinstvo / tundra"],
          slika="Slika 8 (barvna priloga): zemljevid sveta z razširjenostjo skupin prsti. Črka A je v širokem pasu "
                "severne Evrazije (Rusija, Sibirija), ki ga pokriva območje tajge; črka B je severneje, ob arktični "
                "obali Evrazije."),
        Q(OBCA, 2, "Opišite dve prilagoditvi skupine rastlinstva na sliki 1 na podnebne razmere.",
          ["(2) dve od:", "• listi, preobraženi v trne / bodice", "• povoščeni / debelejši / mesnati listi",
           "• globoke / razvejene korenine", "• shranjevanje vode (v delih rastline)", "• dolgoživa semena",
           "• več eteričnih olj", "• hiter rastni cikel rastlin (hitro cvetenje rastlin)",
           "• odebeljena stebla / debla …"],
          slika="Slika 1: fotografija puščavske pokrajine z visokimi stebričastimi kaktusi (saguaro), nizkim "
                "trnastim grmičevjem in gorami v ozadju."),
        Q(OBCA, 2, "Z opisom vzroka in posledice pojasnite ukrep, s katerim človek lahko varuje prst pred degradacijo.",
          ["(2) ena od:",
           "• Z gradnjo kulturnih teras na pobočjih lahko preprečimo odnašanje prsti ob nalivih / erozijo.",
           "• Z oranjem v smeri plastnic / vodoravno po pobočju zmanjšamo erozijo prsti na pobočjih.",
           "• Urejanje erozijskih jarkov / hudourniških strug omogoča odtekanje vode in zmanjša erozijo na pobočjih.",
           "• S pogozdovanjem / zasajanjem dreves preprečimo erozijo.",
           "• Postavljanje ograj / živih mej varuje prst pred vetrom.",
           "• S kolobarjenjem pridelkov na poljih / z manj intenzivnimi oblikami kmetijstva se zmanjšuje "
           "enostransko izčrpavanje prsti / zagotavlja obnavljanje hranil.",
           "• Ekološko / sonaravno kmetijstvo / prepoved uporabe gnojil (agrotehničnih sredstev) zmanjša kemično "
           "onesnaženje prsti / uporabo težkih kmetijskih strojev.",
           "• Urejanje divjih odlagališč odpadkov prepreči kemično onesnaževanje prsti.",
           "• Zmerno / učinkovito namakanje preprečuje zaslanjevanje / zmanjša izsuševanje prsti.",
           "• Zavarovanje območja prepreči širjenje pozidanih površin / infrastrukture na kmetijskih površinah. …"],
          dodatno=POJ2),
        Q(OBCA, 2, "Pojasnite vpliv rastlinstva na eno od lastnosti prsti v pokrajinah visokotravne stepe.",
          ["(2) ena od:",
           "• Prsti / črnozjomi / černozemi so temne barve zaradi velike količine humusa.",
           "• V prsti je veliko humusa / debel A-horizont zaradi vsakoletnega odmiranja travniškega rastlinstva.",
           "• Zaradi velike količine humusa / debelega A-horizonta je prst rodovitna."],
          dodatno=POJ2),
    ]),
    R("Svet 1", [
        Q(SVET, 2, """Na sliki 2 so s črkami A, B, C in D označeni pasovi stalnega visokega in stalnega nizkega zračnega tlaka ob ekvatorju in na severni polobli. Pred vsako trditvijo napišite DA, če je trditev pravilna, ali NE, če je napačna.

______ V pasu, označenem s črko D, zaradi visokih temperatur prevladuje spuščanje zraka.
______ Prevladujoči vetrovi, ki pihajo na območju med pasovoma, označenima s črkama C in D, so vzrok za večjo količino padavin na vzhodu celin.""",
          ["(1) NE", "(1) DA"],
          slika="Slika 2: shema Zemlje s pasovi zračnega tlaka. D je pas ob ekvatorju (0°), C pas okoli 30° s. g. š., "
                "B pas okoli 60° s. g. š. in A pas ob severnem tečaju (90°)."),
        Q(SVET, 2, "S pomočjo slike 3 obkrožite črki pred dvema pravilnima trditvama.",
          ["(1) B", "(1) E"],
          slika="Slika 3: nemi zemljevid Avstralije z Novo Zelandijo, Novo Gvinejo in okoliškimi morji, z "
                "vzporedniki in poldnevniki.",
          izbire=["Na skrajnem jugovzhodnem delu Avstralije (Tasmanija) prevladuje subtropsko vlažno podnebje.",
                  "Na nekoliko večjo količino padavin v severni Avstraliji vpliva tudi zimski monsun, ki piha z "
                  "območja Azije.",
                  "Večji del Avstralije ima suho in polsuho podnebje zaradi gorovja na jugovzhodu celine.",
                  "Na skrajnem severnem delu Avstralije prevladuje tropsko polsuho podnebje.",
                  "Na majhno količino padavin v zahodnem delu Avstralije vpliva tudi hladni morski tok."]),
        Q(SVET, 2, """Klimogram na sliki 4 prikazuje značilnosti enega izmed podnebnih tipov v Afriki. Imenujte ta tip podnebja in obkrožite območje v Afriki, na katerem je kraj, katerega podnebne značilnosti so prikazane na klimogramu.

Podnebni tip: ______
OBMOČJE: severno od Kongovske kotline · južno od Kongovske kotline · Vzhodnoafriško višavje""",
          ["(1) savansko podnebje / savansko", "(1) južno od Kongovske kotline"],
          slika="Slika 4: klimogram. Temperatura je vse leto okoli 25 °C. Padavine so izrazito razporejene: veliko "
                "jih je od novembra do aprila (do okoli 190 mm na mesec, največ decembra), od maja do septembra pa "
                "jih skoraj ni."),
        Q(SVET, 2, "Na veliko količino padavin na zahodnih obalah Severne Amerike v zmerno toplem pasu vpliva višja "
                   "nadmorska višina z orografskimi padavinami. Pojasnite še en vzrok za veliko količino padavin na "
                   "tem območju.",
          ["(2) ena od:",
           "• Prevladujejo zahodni vetrovi, ki iznad oceana prinašajo vlažen zrak.",
           "• Topli morski (Aljaški) tok vpliva na večje izhlapevanje.",
           "• V bližini (na polarni fronti) je stalno območje nizkega zračnega tlaka (Aleutski ciklon), kjer "
           "nastajajo potujoči cikloni."],
          dodatno=POJ2),
        Q(SVET, 2, "Pojasnite negativen vpliv monsunskega kroženja zraka v Aziji med majem in septembrom na "
                   "poljedelstvo v Bengalskem nižavju.",
          ["(2) ena od:",
           "• Poplave zaradi (poletnega) monsuna / deževja ogrožajo pridelek.",
           "• Monsunsko deževje napolni reke, ki s povečano erozijsko močjo podirajo nasipe in uničujejo pridelek / "
           "odnašajo rodovitno prst.",
           "• Močni vetrovi potiskajo morsko vodo proti nižavju, ki s poplavami uničuje pridelek.",
           "• Zakasnitev monsunskega deževja lahko povzroči propadanje rastlin (zaradi pomanjkanja vode)."],
          dodatno=POJ2),
    ]),
    R("Svet 2", [
        Q(SVET, 2, """Imenujte najpomembnejše ameriško središče mikroelektronike, katerega območje je prikazano na sliki 9 v barvni prilogi. Opišite dva vzroka, ki sta vplivala na razvoj tega območja.

Ime: ______
Opis: 1 ______ 2 ______""",
          ["(1) Silicijeva dolina",
           "(1) dve od:", "• bližina univerz",
           "• veliko raziskovalcev / veliko izobraženih mladih / visoka stopnja izobrazbe",
           "• že obstoječi obrati elektrotehnične industrije", "• dotok kapitala / velika vlaganja",
           "• številne vojaške in letalske ustanove …", "• urejena infrastruktura (prometna, telekomunikacijska)"],
          dodatno="Za dve pravilni rešitvi pri opisu 1 točka.",
          slika="Slika 9 (barvna priloga): zemljevid zaliva San Francisco. Zeleno je označeno območje južno od zaliva "
                "z mesti Palo Alto, Mountain View, Sunnyvale, Santa Clara, Cupertino in San Jose (okrožje Santa "
                "Clara)."),
        Q(SVET, 2, """Pred vsako trditvijo napišite ime države, ki jo opisuje trditev. Izbirajte med: Argentina, Kuba, Mehika, Brazilija, Venezuela, Peru.

______ Regija Jugovzhod je gospodarsko najmočnejša regija v državi, regija Severovzhod pa je gospodarsko najšibkejši del.
______ Država je bila zaradi črpanja nafte ena gospodarsko najmočneje razvitih držav Južne Amerike, nato pa je bila s slabo državno politiko pahnjena na rob preživetja.
______ V državi so nastala številna industrijska območja, na katerih so podjetja ustanavljali državljani severne, gospodarsko bolj razvite države.""",
          ["(2) Brazilija; Venezuela; Mehika"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka."),
        Q(SVET, 2, """Pred trditvijo napišite AFR, če opisuje značilnosti rudarstva v Afriki, AVS, če opisuje značilnosti rudarstva v Avstraliji, ali O, če opisuje značilnosti obeh celin.

______ Zaradi predkambrijskih in paleozojskih kamnin je celina bogata z rudami.
______ Na celini so najpomembnejša svetovna nahajališča diamantov, zlata in platine.
______ K hitri rasti kitajskega gospodarstva je močno pripomoglo uvažanje surovin s te celine.
______ Na severozahodu celine so veliki rudniki železove rude.""",
          ["(2) O; AFR; O / AVS; AVS"],
          dodatno="Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka."),
        Q(SVET, 2, "Pojasnite enega izmed ukrepov, ki so vplivali na hiter gospodarski razvoj Kitajske.",
          ["(2) ena od:",
           "• Zaradi manjšega vpliva politike / V posebnih gospodarskih conah so bila območja bolj privlačna za tuja "
           "vlaganja.",
           "• Zaradi veliko poceni delovne sile so bili stroški dela nizki / je bil dobiček večji.",
           "• Zaradi nizkih stroškov dela so bili privlačni za finančni kapital / prihod podjetij od drugod / so bili "
           "močan konkurent na svetovnem trgu.",
           "• Zaradi nižjih davkov / milejših okoljskih standardov so bili vabljivi za številne finančne naložbe / "
           "akumulacijo kapitala / zasebna vlaganja.",
           "• Posebne gospodarske cone so nastale ob obali, kjer so manjši transportni stroški."],
          dodatno=POJ2),
        Q(SVET, 2, """Pojasnite vpliv v besedilu opisanih možnih ukrepov na rudarstvo v osrednji Afriki.

»Kar 55 % kobalta izvira iz rudnikov bakra v osrednji Afriki. Številni največji proizvajalci izdelkov, povezanih z baterijami (npr. Apple, Volkswagen, Ford …), so se povezali v skupino, ki bo bdela nad pregledovanjem etične proizvodnje kobalta (in pozneje tudi drugih surovin) in se bo odrekla nakupu surovin iz virov z neetičnim načinom pridobivanja.«
(Prirejeno po: https://siol.net/avtomoto/novice/resnica-o-rudi-iz-afrike-ki-razdvaja-avtomobilski-svet-519047. Pridobljeno: 20. 2. 2024.)""",
          ["(2) ena od:",
           "• Zaradi manjšega povpraševanja po rudah / višjih cen izkopa bo država pridobila manj sredstev za razvoj "
           "gospodarstva / bo prizadeto gospodarstvo / bo rudarstvo izgubljalo pomen.",
           "• Regija je odvisna od rudarstva, zato bi odhod odjemalcev vplival na gospodarstvo.",
           "• Regija bo pritisnila na upravljavce rudnikov za uvajanje ukrepov za zaščito rudarjev / boljše delovne "
           "razmere / ukinitev otroške delovne sile.",
           "• Zaradi prekinitve pogodb z nekaterimi podjetji bo regija poiskala druge odjemalce.",
           "• Zaradi boljših delovnih razmer / višje cene delovne sile bo izkop rud postal dražji / cena rude višja.",
           "• Zaradi boljših pogojev dela se bo izboljšal (socialni) položaj delavcev / bo manj nesreč …"],
          dodatno=POJ2),
    ]),
    R("Evropa 1", [
        Q(EVR, 2, """Imenujte reko, ki je na sliki 10 v barvni prilogi označena s črko A, in povodje, ki mu pripada ta reka.

Reka (A): ______
Povodje: ______""",
          ["(1) Sava", "(1) črnomorsko (povodje) / (povodje) Črnega morja"],
          slika="Slika 10 (barvna priloga): blokdiagram Panonske nižine s Karpati na severu in vzhodu. Označena so "
                "mesta Dunaj, Bratislava, Budimpešta, Zagreb in Beograd ter Donava. Puščica A kaže na reko, ki teče "
                "mimo Zagreba proti vzhodu in se pri Beogradu izliva v Donavo."),
        Q(EVR, 2, """S pomočjo slike 5 napišite geološko obdobje kvartarja, v katerem so reke v Srednji Evropi oblikovale pradoline, in obkrožite prevladujočo smer teh dolin.

Geološko obdobje: ______
SMER DOLIN: sever – jug · vzhod – zahod · jugozahod – severovzhod""",
          ["(1) pleistocen", "(1) vzhod – zahod"],
          slika="Slika 5: blokdiagram s tremi čelnimi morenami (št. 1, 2, 3) in ledom (LED) na severu. Med morenami "
                "potekajo pradoline, ki jih je oblikovala talna voda ledenika; tečejo vzporedno z robom ledu."),
        Q(EVR, 2, """Slika 11 v barvni prilogi prikazuje prečni prerez Skandinavije ob 62. vzporedniku. K vsaki trditvi napišite DA, če je pravilna, ali NE, če je napačna.

______ Zaliv med Švedsko in Finsko imenujemo Finski zaliv.
______ Na območju, ki je označeno s črko A, prevladuje fjordski tip obale.
______ Slanost vode v Atlantskem oceanu je na tej geografski širini višja od slanosti vode v zalivu.""",
          ["(2) NE; NE; DA"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve ali eno 1 točka.",
          slika="Slika 11 (barvna priloga): prerez od zahoda proti vzhodu: Atlantski ocean, Skandinavsko gorovje, "
                "nižji svet proti vzhodu, zaliv in Finska plošča. Črka A je na vzhodni obali zaliva, na nizki "
                "Finski plošči."),
        Q(EVR, 2, """Slika 6 prikazuje proizvodnjo električne energije v obdobju 1981–2017 v eni od severnoevropskih držav. Imenujte to državo in pojasnite vzrok za največ pridobljene elektrike iz hidroenergije v tej državi.

Država: ______
Pojasnitev: ______""",
          ["(1) Islandija",
           "(1) pojasnitev, ena od:",
           "• Zaradi goratega površja / večjega naklona površja / strmega reliefa imajo reke velik hidroenergetski "
           "potencial.",
           "• Zaradi taljenja ledenikov imajo reke veliko vode / so reke vodnate.",
           "• Večino geotermalne energije uporabljajo za ogrevanje, toplotno energijo, zato uporabljajo več vode za "
           "pridobivanje električne energije.",
           "• Ker nimajo nahajališč drugih (neobnovljivih) energijskih virov / premoga / nafte, so se usmerili v "
           "izkoriščanje hidroenergije."],
          dodatno=POJ1,
          slika="Slika 6: črtni graf proizvodnje elektrike v TWh, 1981–2017. Proizvodnja iz hidroenergije raste "
                "z okoli 3 na okoli 14 TWh (skok okoli leta 2008), iz geotermalne energije pa s skoraj 0 na okoli "
                "5 TWh. Drugih virov na grafu ni."),
        Q(EVR, 2, "Na ustju rek Maas, Šelda in Ren so Nizozemci izvedli velikanski poseg. Pojasnite njegov pomen za "
                  "Nizozemsko.",
          ["(2) ena od:",
           "• Z gradnjo zapornic so preprečili poplave / zavarovali kopno pred poplavami.",
           "• Z delta projektom / delta planom / zapornicami v času viharnih valov (in visoke plime) preprečijo vdor "
           "morske vode po rekah v notranjost države.",
           "• Z delta projektom (planom) / s sistemom pregrad / nasipov / zapornic preprečujejo morju vdor na "
           "izsušena ozemlja / polderje / gosto poseljena območja.",
           "• S sistemom protipoplavnih nasipov / zapornic na ustjih naštetih rek zavarujejo kopno pred neurji, ki z "
           "morja ogrožajo celino / omogočajo poseljevanje prej poplavljenih območij.",
           "• Z gradnjo sodobnih cest čez nasipe in zapornice se je izboljšala prometna povezanost."],
          dodatno=POJ2),
    ]),
    R("Evropa 2", [
        Q(EVR, 2, """Smiselno dopolnite povedi. Izbirajte med naslednjimi pojmi: rodnost, smrtnost, naravni prirastek, migracijski saldo, migranti, gostota prebivalstva.

Število živorojenih otrok na 1000 prebivalcev v enem letu na določenem ozemlju imenujemo ______.
______ je razlika med številom živorojenih in umrlih na 1000 prebivalcev v enem letu na določenem ozemlju.
______ je razlika med številom priseljenih in odseljenih v enem letu na določenem ozemlju.""",
          ["(2) rodnost; naravni prirastek; migracijski saldo"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka."),
        Q(EVR, 2, """Dopolnite povedi z ustrezno skupino indoevropskih jezikov ali z ustrezno veroizpovedjo.

Danski in nizozemski jezik spadata v skupino ______ jezikov, litovski in latvijski pa v skupino ______ jezikov.
Prevladujoča krščanska vera v Veliki Britaniji je ______ vera.""",
          ["(2) germanskih; baltskih; protestantska / anglikanska"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka."),
        Q(EVR, 2, """Slika 12 v barvni prilogi prikazuje gostoto prebivalstva v Evropi. Opišite družbenogeografski vzrok za gostoto na območju, označenem s črko A, in naravnogeografski vzrok za gostoto na območju, označenem s črko B.

Družbenogeografski vzrok (A): ______
Naravnogeografski vzrok (B): ______""",
          ["(1) družbenogeografski vzrok (A), ena od:", "• razvita industrija / zgodnja industrializacija",
           "• dobra prometna povezanost", "• bližina sosednjih razvitih delov Evrope",
           "• veliko delovnih mest / možnost zaposlitve", "• večja mesta", "• visoka gospodarska razvitost",
           "• visoko razvite storitvene in trgovske dejavnosti …",
           "(1) naravnogeografski vzrok (B), ena od:", "• strm (gorati) relief / gorovje / Alpe",
           "• visoka nadmorska višina", "• hladno podnebje", "• malo ravnih površin", "• kratka vegetacijska doba …"],
          slika="Slika 12 (barvna priloga): zemljevid gostote prebivalstva v Evropi (od pod 10 do nad 400 prebivalcev "
                "na km²). Črka A je v severni Italiji pri Milanu in Torinu (Padska nižina, zelo gosto poseljeno); "
                "črka B je v Alpah med Marseillom, Torinom in Münchnom (redko poseljeno)."),
        Q(EVR, 2, "Slika 13 v barvni prilogi prikazuje delež izseljenega prebivalstva v članicah Evropske unije. "
                  "Pojasnite delež izseljenega prebivalstva v Romuniji.",
          ["(2) ena od:",
           "• Zaradi nižjega dohodka / visoke stopnje brezposelnosti / slabših možnosti za življenje / visoke stopnje "
           "korupcije / manj razvitega gospodarstva / slabših plač / slabših kariernih možnosti … je delež "
           "izseljenega prebivalstva med najvišjimi v EU / delež izseljenega prebivalstva presega 10 % / je delež "
           "izseljenega prebivalstva velik."],
          dodatno=POJ2,
          slika="Slika 13 (barvna priloga): zemljevid članic EU v treh odtenkih modre glede na delež izseljenega "
                "prebivalstva (pod 5 %, od 5 do 10 %, 10 % ali več). Romunija je v najtemnejšem razredu (10 % ali "
                "več), skupaj npr. s Poljsko, Bolgarijo, Hrvaško, baltskimi državami in Portugalsko."),
        Q(EVR, 2, "Na sliki 7 je prikazana starostna piramida Nemčije za leto 2021. Pojasnite eno pričakovano "
                  "spremembo v kategoriji aktivnega prebivalstva v naslednjih 10 letih.",
          ["(2) ena od:",
           "• Zaradi upokojitve najbolj številnih generacij se bo število aktivnega prebivalstva zmanjšalo.",
           "• Ker se bo upokojilo več ljudi, kot jih bo vstopilo na trg delovne sile, se bo število zaposlenih "
           "zmanjšalo / bo zaposlenih primanjkovalo.",
           "• Ker je trenutna kategorija aktivnega prebivalstva bolj številna od mlajših kategorij, bo manj delovne "
           "sile.",
           "• Zaradi upada števila aktivnega prebivalstva se bo povečala potreba po tuji delovni sili / bo "
           "primanjkovala delovna sila.",
           "• Ker je v mlajših kategorijah več moških, bo v kategorijo aktivnega prebivalstva vstopilo več moške "
           "delovne sile. …"],
          dodatno=POJ2,
          slika="Slika 7: starostna piramida Nemčije 2021 (moški levo, ženske desno, v tisočih oseb). Najširši del je "
                "pri starosti okoli 55–65 let (označeno »obdobje baby boom«), pod tem se piramida oži; zarezi sta "
                "pri okoli 75 let (konec 2. svetovne vojne) in pri okoli 30 let (nižja rodnost v nekdanji Vzhodni "
                "Nemčiji). Pri mladih je nekaj več moških (»presežek moških«)."),
    ]),
]

RAZ1 = {
    1: "Prst nastaja pod vplivom podnebja, matične podlage, reliefa, živih bitij, vode in časa. Za razporeditev skupin "
       "prsti po svetu je odločilno podnebje: pasovi prsti se v grobem ujemajo s toplotnimi in padavinskimi pasovi. "
       "Vodo v prsti zadržuje tekstura (velikost delcev): glinasta prst zadrži veliko vode, peščena jo hitro prepušča.",
    2: "Območje A je v pasu tajge (iglasti gozd hladnega zmernega pasu), kjer zaradi hladnega in vlažnega podnebja "
       "nastajajo sive sprane prsti (podzoli). Severneje, na območju B ob arktični obali, je zaradi kratkega in "
       "hladnega poletja le tundra (mahovi, lišaji, pritlikavo grmičevje).",
    3: "Na sliki je puščavsko rastlinstvo (kaktusi), ki se mora prilagoditi suši in vročini. Vsaka prilagoditev naj "
       "pove, kaj se pri rastlini spremeni in kaj ji to prinese, npr. listi so preobraženi v bodice, da rastlina "
       "manj izhlapeva; mesnato steblo shranjuje vodo za sušno obdobje.",
    4: "Naloga zahteva vzrok in posledico: najprej ukrep (kaj človek naredi), nato, kako to varuje prst. Npr. »S "
       "terasami na pobočjih upočasnimo odtekanje vode, zato nalivi ne odnašajo prsti.« Samo ime ukrepa (npr. "
       "»terase«) je le opis in prinese 1 točko.",
    5: "V visokotravni stepi vsako leto odmre velika količina trav. Iz njihovih ostankov nastane veliko humusa, zato "
       "je prst (černozjom) temna, ima debel humusni horizont in je zelo rodovitna. Za 2 točki poveži rastlinstvo "
       "(odmiranje trav) z lastnostjo prsti (barva, humus, rodovitnost).",
    6: "D je ekvatorski pas nizkega zračnega tlaka: zaradi visokih temperatur se zrak dviga (ne spušča), zato je prva "
       "trditev napačna. Med C (subtropski pas visokega tlaka) in D pihajo pasati z vzhoda; ko pridejo s toplega "
       "oceana na vzhodne obale celin, prinašajo dež, zato je druga trditev pravilna.",
    7: "B: ko je na severni polobli zima (december–februar), piha azijski zimski monsun čez ekvator proti severni "
       "Avstraliji in nad toplim morjem nabere vlago, zato tam takrat dežuje. E: ob zahodni obali teče hladni Zahodnoavstralski tok, ki zmanjšuje izhlapevanje in padavine. "
       "A je napačna (Tasmanija ima zmerno toplo vlažno podnebje), C je napačna (suhost povzroča subtropski pas "
       "visokega tlaka, gorovje pa zadrži le vlago z vzhoda), D je napačna (sever ima tropsko vlažno ali savansko "
       "podnebje).",
    8: "Temperatura je vse leto visoka, padavine pa so razdeljene na deževno in sušno dobo, kar je značilno za savansko "
       "podnebje. Deževna doba je od novembra do aprila, torej v poletju južne poloble, zato je kraj južno od "
       "Kongovske kotline.",
    9: "Na zahodni obali Severne Amerike v zmernih širinah pihajo zahodni vetrovi s Tihega oceana in prinašajo vlažen "
       "zrak. Prispevata tudi topli Aljaški tok (več izhlapevanja) in Aleutski ciklon. Za 2 točki pojasni, zakaj "
       "vzrok povzroči padavine (npr. veter prinaša vlago z oceana).",
    10: "Od maja do septembra piha poletni monsun z Indijskega oceana in prinese obilno deževje. Reke v Bengalskem "
        "nižavju (Ganges, Brahmaputra) prestopijo bregove, poplave uničijo pridelek in odnesejo prst. Navedi "
        "pojav (deževje, poplava) in njegovo posledico za poljedelstvo.",
    11: "Na zemljevidu je območje med Palo Altom in San Josejem južno od zaliva San Francisco: to je Silicijeva "
        "dolina. Razvila se je zaradi bližine univerz (Stanford), izobraženih ljudi, vlaganj kapitala, vojaških in "
        "letalskih naročil ter dobre infrastrukture. Za opis točke potrebuješ dva vzroka.",
    12: "Brazilija: bogati Jugovzhod (São Paulo, Rio de Janeiro) in revni Severovzhod. Venezuela: največje zaloge "
        "nafte, a jo je slaba politika pahnila v gospodarsko krizo. Mehika: ob meji z ZDA so nastale tovarne "
        "maquiladoras, ki so jih ustanavljala podjetja iz ZDA.",
    13: "Obe celini imata stare predkambrijske in paleozojske ščite, bogate z rudami (O). Diamanti, zlato in platina "
        "so značilni za južno Afriko (AFR). Kitajska uvaža surovine iz obeh celin, zato velja O (ključ priznava tudi "
        "AVS). Velike rudnike železove rude na severozahodu (Pilbara) ima Avstralija (AVS).",
    14: "Kitajska je od leta 1978 odpirala gospodarstvo: posebne gospodarske cone ob obali so z nižjimi davki in "
        "manj birokracije privabile tuji kapital, poceni delovna sila pa je omogočila nizke stroške proizvodnje. "
        "Napiši ukrep in pojasni, zakaj je pospešil razvoj.",
    15: "Če veliki kupci kupujejo le etično pridobljen kobalt, bodo rudniki morali izboljšati delovne razmere in "
        "opustiti otroško delo, kar bo podražilo izkop. Ker je gospodarstvo regije odvisno od rudarstva, bi izguba "
        "kupcev zmanjšala prihodke. Pojasni vzrok (ukrep kupcev) in posledico za rudarstvo.",
    16: "Reka, ki teče mimo Zagreba in se pri Beogradu izliva v Donavo, je Sava. Donava se izliva v Črno morje, zato "
        "Sava spada v črnomorsko povodje.",
    17: "Pradoline so nastale v pleistocenu (ledena doba), ko je skandinavski ledeni pokrov segal do Srednje Evrope. "
        "Talnica se ni mogla odtekati proti severu, zato je tekla vzporedno z robom ledu, torej od vzhoda proti zahodu.",
    18: "Zaliv med Švedsko in Finsko je Botnijski (Finski zaliv je med Finsko in Estonijo), zato NE. Območje A je na "
        "nizki Finski plošči, kjer so skerni in nizke obale, fjordi so na strmi zahodni (norveški) obali, zato NE. "
        "Botnijski zaliv ima zaradi dotoka rek in slabe povezave z oceanom brakično vodo, zato je Atlantik slanejši "
        "(DA).",
    19: "Država, ki elektriko pridobiva samo iz vodnih in geotermalnih virov, je Islandija. Za točko pri pojasnitvi "
        "povej vzrok in posledico, npr. ledeniki in gorat relief dajejo vodnate reke z velikim padcem, zato imajo "
        "velik hidroenergetski potencial. Samo »veliko rek« je opis in prinese 0 točk.",
    20: "Gre za delta projekt (Deltawerken): sistem nasipov, jezov in zapornic na ustju Rena, Maasa in Šelde, zgrajen "
        "po katastrofalni poplavi leta 1953. Pomen pojasni z vzrokom in posledico, npr. zapornice ob viharnem "
        "valu zaprejo ustja, zato morje ne poplavi polderjev pod morsko gladino.",
    21: "Rodnost je število živorojenih na 1000 prebivalcev v enem letu. Naravni prirastek je razlika med rodnostjo in "
        "smrtnostjo. Migracijski saldo je razlika med številom priseljenih in odseljenih.",
    22: "Danščina in nizozemščina sta germanska jezika (kot angleščina in nemščina), litovščina in latvijščina pa sta "
        "edina živa baltska jezika. V Veliki Britaniji prevladuje protestantska, natančneje anglikanska vera.",
    23: "A je v Padski nižini (Milano, Torino), ki je gosto poseljena zaradi razvite industrije, velikih mest in "
        "delovnih mest (družbeni vzrok). B je v Alpah, ki so redko poseljene zaradi strmega reliefa, visoke nadmorske "
        "višine in hladnega podnebja (naravni vzrok).",
    24: "Romunija je v najtemnejšem razredu (10 % ali več izseljenih). Pojasni povezavo: zaradi nižjih plač, "
        "brezposelnosti in slabših možnosti za življenje se ljudje selijo v razvitejše članice EU, zato je delež "
        "izseljenih velik. Samo vzrok brez navezave na delež prinese 1 točko.",
    25: "Najštevilčnejše generacije (baby boom, okoli 55–65 let) bodo v naslednjih 10 letih odšle v pokoj, mlajše "
        "generacije pod njimi pa so manj številne. Zato se bo aktivnega prebivalstva zmanjšalo in bo delovne sile "
        "primanjkovalo, kar bo povečalo potrebo po tujih delavcih.",
}

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 2: Obča geografija – Geografija Slovenije
# ---------------------------------------------------------------------------------------------------------------
POLA2 = [
    R("Obča", [
        Q(OBCA, 1, "Obkrožite vrsto prometa, ki najmanj spreminja videz pokrajine.\n\ncestni · železniški · "
                   "telekomunikacijski",
          ["(1) telekomunikacijski"]),
        Q(OBCA, 1, "Obkrožite del mesta, ki ga prikazuje slika 8 v barvni prilogi.\n\nposlovna četrt · etnična "
                   "četrt · marginalno naselje · obrtna cona",
          ["(1) etnična četrt"],
          slika="Slika 8 (barvna priloga): fotografija mestne ulice z večnadstropnimi stanovanjskimi hišami in "
                "pročelji trgovin z napisi v kitajskih pismenkah (kitajska četrt velikega mesta)."),
        Q(OBCA, 2, """Pri vsakem turističnem kraju ali območju obkrožite črko prevladujoče vrste turizma v kraju ali na območju, tako da obkrožite V, če prevladuje verski turizem, Z, če prevladuje zdraviliški turizem, in O, če prevladuje obalni turizem.

V Z O Blatno jezero
V Z O Podčetrtek
V Z O Kreta
V Z O Rim""",
          ["(2) Blatno jezero: Z / O; Podčetrtek: Z; Kreta: O; Rim: V"],
          dodatno="Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka."),
        Q(OBCA, 2, """Napišite dve mestni funkciji, ki sta se umaknili iz mestnih središč na mestno obrobje, in opišite vzrok za to.

Mestna funkcija: 1 ______ 2 ______
Opis: ______""",
          ["(2) mestna funkcija, dve od:", "• trgovska", "• stanovanjska / bivalna / bivanjska", "• industrijska",
           "• obrtna",
           "opis, ena od:", "• nižja cena zemljišč na obrobju", "• visoke cene v notranjem delu mesta",
           "• pomanjkanje prostora v notranjem delu mesta", "• več prostora na obrobju",
           "• boljša kakovost življenja na obrobju", "• hrup v notranjem delu mesta",
           "• boljša prometna dostopnost na obrobju / več parkirišč …"],
          dodatno="Za tri pravilne rešitve (dve funkciji in opis) 2 točki, za dve ali eno 1 točka."),
        Q(OBCA, 2, """Slika 9 v barvni prilogi prikazuje gibanje mestnega prebivalstva v svetu do leta 2050. S črkami A, B, C, D in E je prikazano gibanje mestnega prebivalstva po celinah. Izpišite črko iz legende, ki prikazuje predvideno gibanje mestnega prebivalstva v Afriki, in pojasnite svojo odločitev.

Črka: ______
Pojasnitev: ______""",
          ["(1) C",
           "(1) pojasnitev, ena od:",
           "• V Afriki je najmanjši delež mestnega prebivalstva / mestno prebivalstvo narašča počasneje, ker se "
           "največji delež prebivalstva ukvarja s kmetijstvom (in živi na podeželju) / je industrija slabo razvita / "
           "je gospodarsko najmanj razvita celina.",
           "• V Afriki bo delež mestnega prebivalstva v prihodnosti naraščal zaradi hitrega gospodarskega razvoja / "
           "pospešene industrializacije / večjih možnosti zaposlitve. …"],
          dodatno=POJ1,
          slika="Slika 9 (barvna priloga): črtni graf deleža mestnega prebivalstva (v %) za obdobje 1950–2050 za svet, "
                "Slovenijo, Oceanijo in celine A–E. B (okoli 64 % → 87 %) in A (okoli 52 % → 82 %) sta najvišje; E "
                "naraste z okoli 41 % na 86 %; D z okoli 17 % na 64 %; C je ves čas najnižje (okoli 14 % → 56 %)."),
        Q(OBCA, 2, """Med zimskošportnimi središči postajajo pomembnejša tista na višji nadmorski višini. Pojasnite vzrok za to in opišite posledico smučarskega turizma za okolje (poleg onesnaževanja).

Pojasnitev (vzrok): ______
Opis (posledica za okolje): ______""",
          ["(1) pojasnitev, ena od:",
           "• Zaradi globalnega segrevanja ozračja / dviga povprečnih temperatur je na višjih nadmorskih višinah "
           "debelejša snežna odeja / več snega / so nižje temperature / je daljša smučarska sezona.",
           "• Na višjih nadmorskih višinah so nižje temperature, zato se sneg dlje časa obdrži / je več snega / je "
           "daljša smučarska sezona.",
           "(1) opis, ena od:", "• sekanje gozda", "• večja možnost plazov", "• erozija prsti",
           "• rušenje naravnega ekosistema", "• sprememba rastlinskega in živalskega ekosistema",
           "• pozidava / gradnja turistične / prometne / namestitvene infrastrukture", "• več vode za zasneževanje"],
          dodatno="Za popolno pojasnitev 1 točka, za samo opis 0 točk. Upoštevamo tudi rešitve, ki pojasnjujejo "
                  "izginjanje snežne odeje v nižjih legah."),
    ]),
    R("Slovenija 1", [
        Q(SLO, 2, "Med naštetimi pojmi obkrožite tri sile, ki vplivajo na oblikovanje površja v Sloveniji.\n\n"
                  "Sončevo sevanje · denudacija · gravitacija · moč vode · preperevanje · akumulacija",
          ["(2) Sončevo sevanje; gravitacija; moč vode"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve ali eno 1 točka."),
        Q(SLO, 2, """Imenujte veliko slovensko pokrajinsko enoto, v kateri je največ žlebičev, in vrsto kamnin po nastanku, v kateri nastajajo žlebiči.

Ime pokrajine: ______
Vrsta kamnin: ______""",
          ["(1) Alpske pokrajine / Alpe / Alpski svet / Alpska Slovenija",
           "(1) ena od:", "• sedimentne kamnine / sedimenti", "• usedline",
           "• biokemične usedline / biokemični sedimenti"]),
        Q(SLO, 2, """Pred vsako trditvijo napišite DA, če je trditev pravilna, in NE, če je napačna.

______ Zunanji preoblikovalni procesi znižujejo višinsko razliko v Julijskih Alpah.
______ Mehansko preperevanje je v Sloveniji najmočnejše v Obpanonskih pokrajinah.
______ Denudacija je v Sloveniji najizrazitejša v Dinarskokraških pokrajinah.
______ V zgornjem toku Soče prevladuje bočna erozija.""",
          ["(2) DA; NE; NE; NE"],
          dodatno="Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka."),
        Q(SLO, 2, """S pomočjo slike 1 dopolnite povedi.

Reliefna oblika, prikazana na sliki 10 v barvni prilogi, je najbolj značilna za pokrajino, ki je na sliki 1 označena s črko ______.
Na območju, ki je na sliki 1 označeno s črko B, glede na mineraloško (kemijsko) zgradbo prevladujejo ______ kamnine.
Terciarne kamnine prevladujejo na območjih, ki sta na sliki 1 označeni s črkama ______ in ______.""",
          ["(2) E; silikatne; C in D / D in C"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve ali eno 1 točka.",
          slika="Slika 1: senčen reliefni zemljevid Slovenije s črkami. A je v Julijskih Alpah, B v Pohorju, C na "
                "severovzhodu (Slovenske gorice), F v osrednjem delu Dolenjske, D na obali pri Kopru (flišna Istra) "
                "in E tik ob njej na Krasu. Slika 10 (barvna priloga): fotografija suhe doline – travnata dolina "
                "brez vodnega toka s strmimi pobočji in skalnimi apnenčastimi čermi."),
        Q(SLO, 2, "Pojasnite vpliv enega od zunanjih preoblikovalnih procesov na nastanek reliefne oblike, ki je "
                  "prikazana na sliki 10 v barvni prilogi.",
          ["(2) ena od:",
           "• Z rečno erozijo je nastala rečna dolina / struga.",
           "• Nekoč je na tem območju tekla reka, ki je vrezala rečno strugo.",
           "• Reka je poniknila, zato je dolina / struga ostala suha.",
           "• Zaradi korozije / raztapljanja apnenca / kemične erozije / kraške erozije / prestavitve reke v "
           "notranjost je rečna dolina ostala suha."],
          dodatno=POJ2,
          slika="Slika 10 (barvna priloga): suha dolina na krasu – travnata dolina brez vode, ob pobočjih štrlijo "
                "apnenčaste skale."),
    ]),
    R("Slovenija 2", [
        Q(SLO, 2, """Slika 2 prikazuje sestavo oskrbe z obnovljivimi viri energije v Sloveniji leta 2019. Imenujte energijski vir, označen s črko A, in obkrožite vrsto energetskih objektov, katerih število se je v Sloveniji po letu 2000 najbolj povečalo.

Energijski vir (A): ______
VRSTA ENERGETSKEGA OBJEKTA: jedrske elektrarne · termoelektrarne · sončne elektrarne · hidroelektrarne""",
          ["(1) les / biomasa / les in druga (trdna) biomasa / drva", "(1) sončne elektrarne"],
          slika="Slika 2: tortni diagram oskrbe z obnovljivimi viri v Sloveniji 2019: A 48 %, vodna energija 34 %, "
                "tekoča biogoriva 8 %, geotermalna energija 5 %, sončna energija 3 %, bioplin 2 %."),
        Q(SLO, 2, "Obkrožite črki pred trditvama, ki pravilno opisujeta značilnosti razvoja slovenske industrije po "
                  "osamosvojitvi.",
          ["(1) A", "(1) C"],
          izbire=["Reorganizacija in modernizacija industrije s prihodom tujega kapitala.",
                  "Načrtna industrializacija regionalnih središč.",
                  "Manjšanje števila zaposlenih v podjetjih lesnopredelovalne in tekstilne industrije.",
                  "Delež prebivalstva, zaposlenega v industriji, preseže zaposlene v kmetijstvu.",
                  "Majhen delež zaposlenih v industriji, širitev na obsežen trg v Jugovzhodni Evropi."]),
        Q(SLO, 2, """Vpišite črko V v kvadrat na sliki 3, ki označuje lego Premogovnika Velenje. Opišite dva vzroka za zmanjševanje izkopa lignita v tem premogovniku v zadnjem času.

1 ______
2 ______""",
          ["(1) V (vpisana v kvadrat v Šaleški dolini, severozahodno od Celja)",
           "(1) dve od:", "• visoka cena izkopa / cenejši uvoz premoga",
           "• slabša kvaliteta lignita / nizka energijska vrednost",
           "• mednarodne zaveze za zmanjšanje uporabe premoga / opuščanje rabe premoga / zmanjšanje izpustov / "
           "negativnega vpliva na okolje",
           "• več obnovljivih virov energije", "• visoka cena emisijskih kuponov / emisijski kuponi",
           "• težave pri izkopu / podiranje rovov", "• zapiranje TEŠ …"],
          dodatno="Za dve ali eno pravilno rešitev pri opisu 1 točka.",
          slika="Slika 3: nemi zemljevid Slovenije z rekami in štirimi praznimi kvadrati v severnem, osrednjem in "
                "vzhodnem delu države; v enega od njih je treba vpisati črko V."),
        Q(SLO, 2, "Pojasnite vpliv vojne v Ukrajini na energetsko oskrbo Slovenije.",
          ["(2) ena od:",
           "• Zaradi sankcij / embarga za ruski plin / nafto se je zmanjšal delež plina / nafte v energetski oskrbi "
           "Slovenije / povečal delež bioplina.",
           "• Zaradi težav pri dobavi plina / nafte iz Rusije se je povečal uvoz iz drugih / afriških / azijskih "
           "držav / Norveške / ZDA.",
           "• Zaradi prepovedi uvoza plina iz Rusije od začetka vojne več plina uvozimo prek plinovodov iz Italije / "
           "Hrvaške.",
           "• Zaradi dražjega plina / nafte se preusmerjamo na nove trge / energijske vire."],
          dodatno=POJ2),
        Q(SLO, 2, """Preberite besedilo in pojasnite vpliv izgradnje načrtovanih energetskih objektov na okolje ob reki Savi.

»V okviru projekta SRESA je predvidena izgradnja verige 10 hidroelektrarn na srednji Savi. Hidroelektrarne na srednji Savi bodo proizvodnjo električne energije iz OVE povečale za 1.044 GWh in omogočile dolgoročno varno in zanesljivo dobavo električne energije. S sklenitvijo verige HE na Savi z izgradnjo manjkajočih HE na srednji Savi bo zagotovljeno optimalno izkoriščanje hidroenergetskega potenciala reke Save, s čimer se bo povečala zanesljivost, stabilnost in konkurenčnost slovenskega elektroenergetskega sistema.«
(Prirejeno po: www.gen-energija.si/investiramo-in-razvijamo/hidroelektrarne-na-reki-savi. Pridobljeno: 14. 3. 2024.)""",
          ["(2) ena od:",
           "• Zajezitve vode / akumulacijska jezera s hidroelektrarnami bodo negativno vplivala na biotsko pestrost "
           "(vodnega ekosistema) / migracije rib.",
           "• Zaradi zastajanja vode / manjšega pretoka reke se bo poslabšalo ekološko stanje reke / se bodo "
           "kopičila kemična onesnaževala / bo voda bolj onesnažena / bo imela manjšo samočistilno sposobnost.",
           "• Akumulacijska jezera / zajezitve vode bodo vplivala na nivo podtalnice nizvodno.",
           "• Zaradi zastajanja proda / sedimenta v akumulacijskih jezerih / zajezitvah se bo povečala vodna erozija "
           "nizvodno.",
           "• S kontroliranjem rečnega pretoka se bo zmanjšala možnost poplav. …"],
          dodatno=POJ2),
    ]),
    R("Slovenija – pokrajine 1", [
        Q(POK, 2, """Imenujte najzahodnejšo pokrajino Predalpskih pokrajin, ki v celoti leži v Sloveniji, in največje mesto Predalpskih pokrajin vzhodno od Ljubljane.

Pokrajina: ______
Mesto: ______""",
          ["(1) ena od:", "• Zahodno predalpsko hribovje", "• Tolminsko hribovje (s Srednjesoško dolino)",
           "• Idrijsko hribovje", "• Idrijsko-Cerkljansko hribovje",
           "(1) Celje"]),
        Q(POK, 2, """Potnik je v Ljubljani vstopil na vlak in se začel peljati proti Litiji. Ko ga je sprevodnik vprašal, kam potuje, je dejal, da še ne ve, ali bi šel po Savi navzdol proti Hrvaški ali proti Mariboru. Imenujte kraj, do katerega se je moral potnik odločiti, kam bo nadaljeval pot.

Imenujte energijski vir, ki je vplival na to, da je železniška proga iz Celja proti Ljubljani skozi Posavsko hribovje speljana po daljši poti, ob Savinji in Savi, namesto da bi potekala po trasi, kjer poteka avtocesta.

Kraj: ______
Energijski vir: ______""",
          ["(1) Zidani Most", "(1) rjavi premog / premog"]),
        Q(POK, 2, """Pred trditvijo napišite S, če velja za Severovzhodno predalpsko hribovje, V, če velja za Vzhodno predalpsko hribovje, O, če velja za obe pokrajini, in N, če ne velja za nobeno od omenjenih pokrajin.

______ Ugrezninska jezera so posledica rudarske dejavnosti.
______ Nad 800 m nadmorske višine se pojavi termalni pas, kar je zlasti ugodno za vinsko trto.
______ V regiji prevladuje površinski vodni tok.""",
          ["(2) S; N; O"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka."),
        Q(POK, 2, """Imenujte obliko naselja, ki je prikazano na sliki 11 v barvni prilogi, in opišite dve značilnosti takih naselij.

Oblika naselja: ______
Opis: 1 ______ 2 ______""",
          ["(1) zaselek",
           "(1) dve od:", "• lega v hribovitem svetu / značilni so za hribovite dele",
           "• pretežno kmečka / agrarna naselja / prevlada kmetijske dejavnosti",
           "• v strnjeni skupini je manjše število domačij / do 10 / 15 domačij", "• naselje brez središča",
           "• hiše brez reda", "• prevladuje starejše / kmečko prebivalstvo …"],
          dodatno="Za dve pravilni rešitvi pri opisu 1 točka.",
          slika="Slika 11 (barvna priloga): fotografija majhne skupine kmečkih hiš in gospodarskih poslopij na pobočju "
                "v hribovitem svetu, obdane s travniki, njivami in gozdom; do nje vodi ozka cesta."),
        Q(POK, 2, "Slika 4 prikazuje avtocestno omrežje v Sloveniji. Pojasnite vpliv reliefa na potek avtocest v "
                  "Predalpskih pokrajinah.",
          ["(2) ena od:",
           "• Zaradi lažje prehodnosti avtocestno omrežje poteka po kotlinah / dolinah / nižjih delih ob Predalpskih "
           "hribovjih / se avtoceste izogibajo hribovitim delom.",
           "• Ker so večja naselja v dolinah / kotlinah / na ravninah, je avtocestno omrežje speljano tako, da "
           "povezuje ta območja.",
           "• Zaradi bolj zapletene reliefne zgradbe v Predalpskih hribovjih poteka avtocestno omrežje večinoma po "
           "ravninah / dolinah / kotlinah.",
           "• Zaradi težje / dražje gradnje v hribovitih delih poteka avtocestno omrežje večinoma po nižjih / "
           "ravninskih delih Predalpskih pokrajin.",
           "• Zaradi reliefnih ovir / hribovitega reliefa / zapletene reliefne zgradbe poteka del avtocestnega "
           "omrežja preko viaduktov, mostov, prelazov, skozi predore. …"],
          dodatno=POJ2,
          slika="Slika 4: zemljevid Slovenije z avtocestami A1–A5, ki se križajo pri Ljubljani: proti Kranju in "
                "Karavankam, proti Celju in Mariboru (skozi Trojane), proti Novemu mestu, proti Kopru in proti "
                "Murski Soboti."),
    ]),
    R("Slovenija – pokrajine 2", [
        Q(POK, 2, """Napišite eno padavinsko in eno temperaturno razliko, po katerih se obsredozemsko (submediteransko) podnebje, ki je značilno za Slovenijo, razlikuje od sredozemskega podnebja.

Padavinska razlika: ______
Temperaturna razlika: ______""",
          ["(1) padavinska razlika, ena od:", "• več padavin", "• višek padavin je pozno jeseni / ne pozimi",
           "• manj izrazite poletne suše", "• bolj enakomerno razporejene padavine",
           "(1) temperaturna razlika, ena od:", "• nižje temperature",
           "• povprečne letne / zimske / mesečne temperature so nižje",
           "• večje letne temperaturne razlike (amplitude)"]),
        Q(POK, 2, """Imenujte kamnino, ki gradi reliefno obliko, prikazano na sliki 5, in prevladujoč tip obale, ki je značilen za Slovensko Istro. Obkrožite območje, na katerem je nastala ta kamnina.

Kamnina: ______
Tip obale: ______
OBMOČJE NASTANKA KAMNINE: v morju · v jezeru · v rekah · pod ledenikom""",
          ["(2) fliš; riaški / abrazijski / visoki; v morju"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve ali eno 1 točka.",
          slika="Slika 5: fotografija visokega strmega klifa nad morjem (Strunjanski klif), v katerem se vidijo "
                "plasti kamnin."),
        Q(POK, 2, "Pojasnite pravilnost trditve: »Slika 6 prikazuje kamninsko sestavo pokrajine, ki je na sliki 7 "
                  "označena s črko A«.",
          ["(2) ena od:",
           "• Trditev ni pravilna, ker v pokrajini A prevladuje apnenec.",
           "• Pokrajina A je Kras in je večinoma zgrajena iz apnenca / ne spada med flišne pokrajine.",
           "• Trditev je napačna, saj pokrajina A spada med kraške pokrajine, kjer prevladuje apnenec."],
          dodatno=POJ2,
          slika="Slika 6: stolpčni graf kamninske sestave pokrajine (deleži kamnin): največ je fliša (okoli 65 %), "
                "nekaj apnenca (okoli 15 %) ter gline in melja (okoli 5 %). Slika 7: zemljevid zahodne Slovenije "
                "in Tržaškega zaliva (Nova Gorica, Trst, Koper, Piran). Črka A je na kraški planoti severno od "
                "Trsta."),
        Q(POK, 2, """V tabeli so prikazane občine z največjim deležem površin trajnih nasadov glede na površino vseh kmetijskih zemljišč v uporabi v Sloveniji leta 2020. Pojasnite tako kmetijsko usmeritev teh občin.

Občine | Delež površine trajnih nasadov glede na površino vseh kmetijskih zemljišč v uporabi (v %)
Brda | 88,4
Izola | 81,3
Piran | 64,6
Koper | 43,3

(Prirejeno po: gis.stat.si. Pridobljeno: 19. 2. 2024.)""",
          ["(2) ena od:",
           "• Zaradi gričevnatega reliefa / nižjega reliefa / submediteranskega podnebja / višjih temperatur / "
           "manjših strmin / lege v termalnem pasu so te občine usmerjene v sadjarstvo in vinogradništvo / je več "
           "sadovnjakov in vinogradov.",
           "• V Slovenski Istri je zaradi višjih temperatur razvito pridelovanje oljk.",
           "• V občinah Koper / Piran je več ravnin kot v Brdih ali Izoli, zato je manj trajnih nasadov / "
           "sadovnjakov, vinogradov / več vrtnarstva.",
           "• V teh občinah je razvita pridelava sadja zaradi višjih temperatur / bližine trga / potreb v turistični "
           "sezoni."],
          dodatno="Za popolno pojasnitev 2 točki, za samo opis 1 točka. Upoštevamo tudi druge rešitve, ki smiselno "
                  "pojasnjujejo kmetijsko usmeritev posamezne občine."),
        Q(POK, 2, """Pojasnite pozitivne vplive turističnih obiskov, opisanih v prispevku 5. 10. 2023, na domače prebivalstvo.

»Na koprskem potniškem terminalu je za oktober napovedanih kar osemnajst prihodov potniških ladij, ki bodo v naše mesto na krovu pripeljale več kot 21 tisoč potnikov. Samo ta četrtek bodo na potniškem terminalu pristale kar štiri potniške ladje, Azamara Club Cruises – Azamara Journey, Azamara Quest, Azamara Onward in Azamara Pursuit. Gre za svetovni dogodek, za edinstveno srečanje potniških ladij Azamara. Prihod štirih potniških ladij nosi tudi velik pomen, saj z ladjami priplujejo tudi ugledni turistični novinarji z vsega sveta, ki nato obširno medijsko poročajo o edinstvenem dogodku v našem mestu. Ob letošnjem prihodu ladij Azamara bodo na Titovem trgu ponovno priredili večer s koncertom Perpetum Jazzile.«
(Prirejeno po: https://obalaplus.si/koper-danes-gosti-stiri-potniske-ladje-hkrati/. Pridobljeno: 19. 2. 2024.)""",
          ["(2) ena od:",
           "• Domače prebivalstvo se zaposluje v trgovinah za turiste / v vodenju turistov / v uvajanju izletov na "
           "druga območja Slovenije.",
           "• Domače prebivalstvo omogoča degustacijo / prodajo domačih pridelkov / izdelkov, kar spodbuja kmetijsko "
           "pridelavo.",
           "• Zaradi večjega turističnega obiska izboljšajo prometno dostopnost / uvedejo izposojo koles / turistične "
           "vlake.",
           "• Zmanjša se brezposelnost zaradi potreb zaposlovanja v turistični sezoni.",
           "• Večja prepoznavnost / turistična promocija / medijska pozornost vpliva na večji turistični obisk.",
           "• Višji dohodki omogočajo boljši življenjski standard domačega prebivalstva."],
          dodatno=POJ2),
    ]),
]

RAZ2 = {
    1: "Telekomunikacije (kabli, oddajniki, brezžični prenos) skoraj ne posegajo v prostor, medtem ko ceste in železnice "
       "zahtevajo trase, nasipe, predore in mostove.",
    2: "Napisi v kitajskih pismenkah in trgovine priseljencev kažejo na del mesta, kjer živi in dela ena etnična "
       "skupnost (npr. Chinatown v New Yorku): to je etnična četrt.",
    3: "Ob Blatnem jezeru so termalni izviri (Hévíz) in kopališča, zato ključ priznava Z in O. Podčetrtek je slovensko "
       "zdravilišče (Terme Olimia). Kreta je sredozemski otok z obalnim turizmom. V Rimu je Vatikan, središče "
       "verskega (romarskega) turizma.",
    4: "Iz središč mest so se na obrobje preselile trgovina (nakupovalna središča), stanovanja (suburbanizacija), "
       "industrija in obrt. Vzrok je npr. dražja in manjša zemljišča v središču oziroma več prostora in parkirišč na "
       "obrobju. Za vsako od treh sestavin dobiš delno točko.",
    5: "Afrika je najmanj urbanizirana celina, zato je njena krivulja najnižja – to je C (okoli 14 % leta 1950 in "
       "okoli 56 % leta 2050). Za točko pri pojasnitvi povej zakaj, npr. ker večina prebivalcev živi na podeželju in "
       "se ukvarja s kmetijstvom.",
    6: "Zaradi podnebnih sprememb je v nižjih legah vse manj snega, višje pa je hladneje in sneg obleži dlje, zato je "
       "sezona daljša. Posledica za okolje je npr. sekanje gozda za proge, erozija, plazovi ali poraba vode za "
       "umetno zasneževanje.",
    7: "Sile so vzroki, ki poganjajo procese: Sončevo sevanje (segrevanje, ohlajanje), gravitacija (pobočni procesi) "
       "in moč vode (erozija). Denudacija, preperevanje in akumulacija so procesi, ki jih te sile povzročajo, ne sile.",
    8: "Žlebiči nastajajo z raztapljanjem karbonatnih kamnin, največ jih je v Alpskih pokrajinah na golem apnencu "
       "visokogorja. Apnenec je sedimentna (biokemična) kamnina.",
    9: "Zunanji procesi (erozija, preperevanje) znižujejo vrhove, zato je prva trditev pravilna. Mehansko preperevanje "
       "je najmočnejše v visokogorju (Alpe), ne v Obpanonskih pokrajinah. Na krasu prevladuje korozija, denudacija "
       "pa je najizrazitejša na neprepustnih kamninah (fliš, Alpe). V zgornjem toku Soče prevladuje globinska "
       "erozija (soteske), bočna pa je značilna za spodnji tok.",
    10: "Suha dolina je značilna za Kras (E). Pohorje (B) je zgrajeno iz magmatskih in metamorfnih, torej silikatnih "
        "kamnin. Terciarne kamnine (lapor, peščenjak, fliš) so v Slovenskih goricah (C) in v flišni Istri (D).",
    11: "Suho dolino je nekoč izdolbla reka (rečna erozija). Ko je voda zaradi raztapljanja apnenca (korozije) poniknila "
        "v podzemlje, je dolina ostala brez stalnega toka. Za 2 točki poveži proces in njegovo posledico za obliko.",
    12: "Skoraj polovica obnovljivih virov v Sloveniji je les in druga trdna biomasa (ogrevanje z drvmi, sekanci). Po "
        "letu 2000 se je najbolj povečalo število sončnih elektrarn, zlasti na strehah zgradb.",
    13: "Po osamosvojitvi je industrija izgubila jugoslovanski trg in se preoblikovala: s tujim kapitalom so podjetja "
        "modernizirali (A), tekstilna in lesna industrija pa sta propadali in odpuščali (C). Načrtna industrializacija "
        "regionalnih središč (B) in preseganje deleža zaposlenih v kmetijstvu (D) sodita v čas po drugi svetovni "
        "vojni, širitev na jugovzhodni trg (E) pa ne opisuje tega obdobja.",
    14: "Premogovnik Velenje je v Šaleški dolini. Izkop lignita se zmanjšuje zaradi podnebnih zavez in dragih emisijskih "
        "kuponov, slabe kakovosti lignita, dragega izkopa in prehoda na obnovljive vire. Za točko zadostuje en "
        "pravilen vzrok.",
    15: "Po letu 2022 je EU uvedla sankcije in zmanjšala uvoz ruskega plina in nafte. Slovenija je zato plin "
        "začela kupovati drugje (npr. utekočinjeni plin prek terminalov v Italiji in na Hrvaškem), cene energije pa "
        "so se zvišale. Navedi spremembo in vzrok zanjo.",
    16: "Veriga hidroelektrarn reko spremeni v zaporedje jezer: voda zastaja, ribe ne morejo potovati, kopiči se "
        "onesnaženje in sediment, nizvodno pa se poveča erozija in spremeni gladina podtalnice. Pozitivna posledica je "
        "nadzor nad poplavami. Navedi poseg in njegovo posledico.",
    17: "Najzahodnejša Predalpska pokrajina v celoti v Sloveniji je Zahodno predalpsko hribovje (Idrijsko-Cerkljansko "
        "in Tolminsko hribovje). Največje mesto Predalpskih pokrajin vzhodno od Ljubljane je Celje.",
    18: "Proga iz Ljubljane gre ob Savi do Zidanega Mosta, kjer se odcepita proga ob Savi proti Zagrebu in proga ob "
        "Savinji proti Celju in Mariboru. Proga je speljana mimo zasavskih rudnikov rjavega premoga (Trbovlje, Hrastnik), "
        "ki so jih ob gradnji Južne železnice želeli povezati.",
    19: "Ugrezninska jezera (Velenjska jezera) so v Šaleški dolini, ki spada v Severovzhodno predalpsko hribovje (S). "
        "Termalni pas je v pobočjih nižjih gričevij, ne nad 800 m, zato N. V obeh pokrajinah, zgrajenih večinoma iz "
        "neprepustnih kamnin, prevladuje površinski vodni tok (O).",
    20: "Majhna skupina nekaj kmečkih domačij brez središča v hribovitem svetu je zaselek. Za točko pri opisu "
        "potrebuješ dve značilnosti, npr. leži v hribovju in ima do 10 domačij.",
    21: "V Predalpskih pokrajinah se avtoceste držijo dolin in kotlin (Ljubljanska kotlina, Savinjska dolina), kjer je "
        "gradnja lažja in cenejša in kjer so večja naselja. Kjer se hribovju ni mogoče izogniti (Trojane), so potrebni "
        "predori in viadukti. Pojasni reliefno oviro in njen vpliv na traso.",
    22: "Obsredozemsko podnebje ima več padavin kot sredozemsko, z viškom jeseni in brez izrazite poletne suše. Zaradi "
        "lege bolj na severu in vpliva celine so temperature nižje, zlasti pozimi, in letna temperaturna razlika večja.",
    23: "Strunjanski klif je zgrajen iz fliša (izmenjava laporja in peščenjaka), ki je nastal z usedanjem v morju. "
        "Slovenska Istra ima riaško obalo (potopljena rečna ustja), ki je zaradi abrazije visoka in strma.",
    24: "Graf kaže, da v pokrajini prevladuje fliš, pokrajina A pa je Kras, ki je zgrajen večinoma iz apnenca. Trditev "
        "je zato napačna. Za 2 točki poveži oceno trditve (napačna) z razlogom (Kras = apnenec, ne fliš).",
    25: "Brda in Slovenska Istra imajo submediteransko podnebje z milimi zimami in gričevnat flišni relief, ki je "
        "primeren za vinograde, sadovnjake in oljčnike. Pojasni povezavo med naravnimi razmerami in usmeritvijo, "
        "ne le naštej nasadov.",
    26: "Obiski potniških ladij prinesejo zaposlitev v turizmu, trgovini in vodenju, zaslužek pri prodaji domačih "
        "izdelkov ter medijsko prepoznavnost mesta, ki privabi nove obiskovalce. Pojasni vpliv in posledico za "
        "domačine, npr. več delovnih mest zmanjša brezposelnost.",
}
