# Zgodovina, jesenski rok 2020, 2. izpitni dan (m202-511-2-1, m202-511-2-2, navodila m202-511-2-3)
LETO = 2020
ROK = "jesenski"
IZVEDBA = 2
DATUM = "29. avgust 2020"
RIC = {
    "pola1": "https://www.ric.si/mma/m202-511-2-1-pdf/2021042913072598/?m=1619694445",
    "pola2": "https://www.ric.si/mma/m202-511-2-2-pdf/2021042913072570/?m=1619694445",
    "ocenjevanje": "https://www.ric.si/mma/m202-511-2-3-pdf/2021042913072567/?m=1619694445",
}

STIRI = "Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka."
SEST = "Za šest pravilnih rešitev 3 točke, za pet ali štiri 2 točki, za tri ali dve 1 točka."

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 1: Obča zgodovina
# ---------------------------------------------------------------------------------------------------------------
POLA1 = [
    R("Razvoj demokracije", [
        Q(XX, 3, "Parlamentarna demokracija je politični sistem, ki temelji na delitvi oblasti na tri veje.\n\nObkrožite "
                 "črke pred tremi pravilnimi trditvami.",
          ["(1) A", "(1) D", "(1) E"],
          izbire=["Sistem z delitvijo na tri dele zagotavlja medsebojni nadzor in omejuje možnost zlorabe oblasti.",
                  "Izvršna veja oblasti je policija.",
                  "Sodobna demokracija na ravni države je predvsem neposredna demokracija.",
                  "Pomemben element demokracije je svoboda medijev.",
                  "Demokracija naj bi varovala človekove pravice in svoboščine.",
                  "V demokratičnih ureditvah prevladuje politično enostrankarstvo."]),
        Q(XX, 3, """Na mirovni konferenci v Parizu so se zbrale udeleženke prve svetovne vojne, razen poraženih držav in Rusije.

Členi od 160–213 so urejali vprašanja nemške armade, tako kopnih kot pomorskih sil, ki je lahko odtlej imela največ 100.000 mož kopne vojske, mornarico pa so omejili na 6 linijskih ladij, 6 malih križark, 12 rušilcev in 12 torpedovk.

2.1. Glede na zgornje besedilo navedite, katere ukrepe so sprejeli na konferenci glede nemške vojske.
2.2. Navedite še dve drugi vsebinsko različni določbi, ki ju je mirovna pogodba naložila Nemčiji.
2.3. Pojasnite, zakaj imenujemo ureditev Evrope po prvi svetovni vojni »versajska Evropa«.""",
          ["(1) 2.1 – dva od: omejitev števila vojakov; omejitev mornarice; ukinitev vojnega letalstva; prepoved vojne "
           "industrije",
           "(1) 2.2 – dve od: nove meje; krivda za vojno; reparacije; izguba kolonij; dobave premoga in kovin; prepoved "
           "združitve z Avstrijo",
           "(1) 2.3 – Najpomembnejša pogodba, ki je določila povojno ureditev, je bila sklenjena v Versaillesu."]),
        Q(XX, 2, """Na spremembe v britanski notranji politiki so vplivale spremenjene razmere v kolonializmu in gospodarstvu po prvi svetovni vojni.

3.1. Katere stranke so imele vodilno vlogo v britanskem parlamentu v času med obema vojnama?
3.2. Pojasnite eno značilnost britanske zunanje politike v tridesetih letih 20. stoletja.""",
          ["(1) 3.1 – dve od: konservativna; laburistična; liberalna stranka",
           "(1) 3.2 – ena od: zunanja politika je ostajala konservativna; premoč na morju; ravnotežje med Francijo in Nemčijo; "
           "nevtralnost v španski državljanski vojni; popuščanje Hitlerju (Avstrija, Sudeti) …"]),
        Q(XX, 2, """Kriza demokracije med obema vojnama je omogočala vzpone totalitarnih in avtoritarnih diktatur. Pri reševanju si pomagajte s slikama 6 in 7 v barvni prilogi.

4.1. Navedite pet držav, v katerih so do leta 1939 zavladali avtoritarni režimi.
4.2. Pojasnite enega izmed razlogov za neuspeh demokracije.""",
          ["(1) 4.1 – pet od: Estonija; Latvija; Litva; Poljska; Madžarska; Romunija; Jugoslavija; Bolgarija; Albanija; "
           "Grčija; Turčija; Španija; Portugalska",
           "(1) 4.2 – ena od: demokracija je zapletena in počasna; v krizi je težko doseči soglasje; prestrašeni ljudje "
           "popustijo skrajnim idejam …"],
          slika="Sliki 6 in 7 (barvna priloga): razvoj totalitarnih in avtoritarnih režimov 1919 in 1939."),
        Q(XX, 2, """Po prvi svetovni vojni se je v Italiji povzpela na oblast fašistična stranka pod vodstvom Benita Mussolinija.

Povežite pojma na desni z njihovimi značilnostmi, tako da na črto v stolpcu na levi vpišete ustrezno črko: K korporativizem · T totalitarizem

______ prepoved vseh strank, razen fašistične
______ povezovanje delavcev in delodajalcev
______ stroga cenzura medijev
______ družbeno-ekonomski sistem""",
          ["(2) T; K; T; K"],
          dodatno=STIRI),
        Q(XX, 2, """Vojna in revščina sta razmere v carski Rusiji zaostrili do skrajnosti, februarja 1917 je v Petrogradu izbruhnila revolucija.

Svojo zaprisego ob kronanju je izpolnjeval trmasto in ozkosrčno, kot bi ga bilo strah, da ga bo kaznoval Bog (ali žena), če mu ne bo uspelo vladati kot Ivan Grozni. /.../ Dvajset let se ni menil za nauk zgodovine ne za rotenje neštetih svetovalcev, ki so ga vsi opozarjali na dejstvo, da bo lahko svoj prestol rešil edino tako, da bo dopustil vzpostavitev ljudstvu odgovorne vlade.

6.1. Navedite ime carja, opisanega v zgornjem besedilu.
6.2. Pojasnite, zakaj vladar ni želel vpeljati reform, ki bi državo spremenile v ustavno monarhijo.""",
          ["(1) 6.1 – Nikolaj II.",
           "(1) 6.2 – ena od: verjel je, da mu je oblast dal Bog; ni hotel spremeniti tradicije; nasledniku je hotel predati "
           "enako oblast …"]),
        Q(XX, 3, """Aprila 1917 se je v Rusijo vrnil boljševiški voditelj Vladimir Lenin, ki je svoje videnje prihodnosti države predstavil v programu.

Široki sloji množičnih predstavnikov revolucionarnega brambovstva nedvomno iskreno mislijo in priznavajo vojno samo kot nujno zlo, ne pa ker žele osvajanja. Zaradi vsega tega je treba posebno temeljito vztrajno in potrpežljivo razlagati, da so v zmoti, pojasnjevati, da je kapital neločljivo zvezan z imperialistično vojno, dokazovati, da je mogoče končati vojno z resnično demokratičnim, ne nasilnim mirom, le tedaj če strmoglavimo kapital.

7.1. Kako imenujemo program, katerega del je tudi zgornje besedilo?
7.2. Glede na zgornje besedilo navedite, katero zahtevo je postavil Lenin glede položaja Rusije v vojni.
7.3. Pojasnite eno izmed socialnopolitičnih zahtev boljševikov, zapisanih v tem programu.""",
          ["(1) 7.1 – Aprilske teze",
           "(1) 7.2 – konec vojne (izstop Rusije iz vojne)",
           "(1) 7.3 – ena od: nacionalizacija posestev in velikih podjetij; vsa oblast sovjetom; odprava policije in vojske, "
           "oborožitev ljudstva; nadzor nad proizvodnjo in delitvijo dobrin …"]),
        Q(XX, 4, """Med obema vojnama so v nekaterih državah prišle na oblast totalitarne politične sile. Pri reševanju si pomagajte s slikama 1 in 2 ter sliko 8 v barvni prilogi.

Obkrožite črko pred izbranim totalitarizmom: A STALINIZEM · B NACIZEM

8.1. Kdo je bil voditelj tega režima?
8.2. Pojasnite vzroke za vzpostavitev tega režima.
8.3. Navedite, katere države/območja so bili zasedeni do konca leta 1940.
8.4. Pojasnite, kako so s propagando poveličevali vodjo.""",
          ["(1) 8.1 – A: (Josif V.) Stalin; B: (Adolf) Hitler",
           "(1) 8.2 – A, dva od: velike socialne razlike; posledice prve svetovne in državljanske vojne; izoliranost "
           "komunistične države …; B, dva od: posledice pariške mirovne pogodbe; svetovna gospodarska kriza; neuspešno "
           "vladanje socialdemokratov; reparacije in inflacija …",
           "(1) 8.3 – A, dve od: Estonija; Latvija; Litva; del Poljske …; B, dve od: Avstrija; Češka; del Poljske; Danska; "
           "Norveška; Nizozemska; Belgija; Francija; Porenje; Posarje …",
           "(1) 8.4 – ena od: vodjo so prikazovali kot nedotakljivega; kot nadčloveško veličino …"],
          slika="Sliki 1 in 2: propagandna plakata. Slika 8 (barvna priloga): začetki agresij."),
    ]),
    R("Sodelovanje in konflikti v 20. stoletju", [
        Q(XX, 2, """20. stoletje se je začelo v znamenju kriz in vojn, ki so ogrožale svetovni mir.

9.1. Navedite krizna žarišča od začetka 20. stoletja do prve svetovne vojne.
9.2. Pojasnite vzroke za izbruh prve svetovne vojne.""",
          ["(1) 9.1 – dve od: maroški krizi; aneksijska kriza; rusko-japonska vojna; balkanski vojni; burska vojna",
           "(1) 9.2 – dva od: številni mednarodni spori; neuresničene nacionalne težnje; kolonialni spori; tajne pogodbe in "
           "zavezništva; radikalne rešitve manjših narodov …"],
          slika="Slika 3: slikovno gradivo k nalogi."),
        Q(XX, 2, """Prva svetovna vojna je potekala v znamenju pozicijskega bojevanja. Pri reševanju si pomagajte s sliko 9 v barvni prilogi.

10.1. Navedite po dve bitki na posameznem bojišču.
Balkansko bojišče: ______ ______
Zahodno bojišče: ______ ______
Vzhodno bojišče: ______ ______
10.2. Pojasnite, zakaj se je te vojne prijelo ime velika vojna.""",
          ["(1) 10.1 – balkansko: dve od Kolubara, Cer, Drina; zahodno: dve od Marna, Verdun, Soma, Ypres; vzhodno: dve od "
           "Tannenberg, Mazurska jezera, Galicija",
           "(1) 10.2 – ena od: o izidu ni odločilo nekaj bitk; zajela je skoraj ves svet; trajala je štiri leta; vključeno je "
           "bilo zaledje; veliko novega orožja …"],
          slika="Slika 9 (barvna priloga): Evropa v prvi svetovni vojni."),
        Q(XX, 2, """Leto 1917 je bilo v prvi svetovni vojni iz več razlogov prelomnica.

11.1. Glede na sliko 4 pojasnite, zakaj so ZDA leta 1917 pozivale fante, naj se priključijo marincem.
11.2. Pojasnite, kakšen vpliv je imela odločitev ZDA na potek prve svetovne vojne.""",
          ["(1) 11.1 – ZDA so vstopile v prvo svetovno vojno.",
           "(1) 11.2 – ena od: tehtnica se je nagnila na stran antante; antanta se je okrepila …"],
          slika="Slika 4: ameriški novačilni plakat."),
        Q(XX, 1, "Vojna je potekala v znamenju bojev dveh taborov.\n\nKatera politična zveza je bila zmagovalka prve "
                 "svetovne vojne?",
          ["(1) antanta"]),
        Q(XX, 1, "Nekaterim evropskim državam je bilo kljub temu, da je vojna zajela velik del Evrope, prizaneseno.\n\n"
                 "Navedite evropske države, ki so bile med prvo svetovno vojno nevtralne.",
          ["(1) tri od: Norveška; Švica; Švedska; Danska; Španija; Nizozemska; Albanija"]),
        Q(XX, 3, """Države podpisnice trojnega pakta so med drugo svetovno vojno na zasedenih območjih uvajale različne okupacijske sisteme. Pri reševanju si pomagajte s sliko 10 v barvni prilogi.

14.1. Navedite tri države, ki so se podpisnicam trojnega pakta priključile do konca leta 1940.
14.2. V katerem delu Evrope je bila nemška okupacijska politika najbolj brutalna?
14.3. Pojasnite, kako je poskušala Nemčija podrejeno Evropo čim bolj gospodarsko izkoristiti.""",
          ["(1) 14.1 – tri od: Madžarska; Romunija; Bolgarija; Slovaška; Finska (po ključu RIC)",
           "(1) 14.2 – v vzhodni in jugovzhodni Evropi (Poljska, Sovjetska zveza, Jugoslavija …)",
           "(1) 14.3 – ena od: uporabljala je proizvodne zmogljivosti; izkoriščala naravna bogastva; prebivalce je silila v "
           "prisilno delo …"],
          slika="Slika 10 (barvna priloga): druga svetovna vojna v Evropi."),
        Q(XX, 3, "Prebivalstvo okupiranih držav se je različno odzivalo na okupacijo in okupacijski sistem na svojem "
                 "ozemlju. Pojavila so se odporniška gibanja in kolaboracija.\n\nObkrožite črke pred tremi pravilnimi "
                 "trditvami.",
          ["(1) A", "(1) E", "(1) F"],
          izbire=["Močna gverilska odporniška gibanja so pogosto organizirale leve politične skupine.",
                  "Na Poljskem se je razvila močna gospodarska kolaboracija.",
                  "Najvišjo stopnjo sodelovanja z okupatorjem je predstavljala upravna kolaboracija.",
                  "Na Nizozemskem, Danskem in v Belgiji so prevladovale aktivne oblike odpora.",
                  "Na Poljskem sta se razvili dve odporniški gibanji.",
                  "Francosko odporniško gibanje je bilo razcepljeno na komunistične enote in Resistence."]),
        Q(XX, 2, """Vodilne države protifašistične koalicije so med vojno razpravljale o številnih vojaških vprašanjih, tudi o odprtju druge fronte, ki jo je odločno zahtevala Sovjetska zveza.

Na dan D je veter zares prenehal, kakor smo tudi pričakovali, oblaki pa bili dovolj razbiti in v povprečni višini nekje nad 1200 metrov. /.../ Kmalu po polnoči se je začelo bombardiranje in tik pred svitom je 1136 letal poveljstva bombnikov RAF odvrglo 5853 ton bomb na deset obalnih baterij, razvrščenih v Seinskem zalivu med pristaniščema Cherbourgom in Le Havrejem.

16.1. S katerim dogodkom se je odprla druga fronta?
16.2. Pojasnite, zakaj je bila druga fronta za Sovjetsko zvezo velikega pomena.""",
          ["(1) 16.1 – z izkrcanjem v Normandiji (dan D)",
           "(1) 16.2 – ena od: razbremenila je Sovjetsko zvezo; Nemci so morali del enot umakniti z vzhoda …"]),
        Q(XX, 2, """Zaradi brutalnosti druge svetovne vojne in daljnosežnih posledic so zmagovalci zahtevali temeljit obračun s poraženci, o čemer priča tudi obtožni govor francoskega državnega tožilca na sodnem procesu v Nürnbergu:

Najsi gre za zločine proti miru ali za vojne zločine, nimamo opraviti z naključno, občasno zločinsko dejavnostjo, /.../ opraviti imamo s sistematično zločinsko dejavnostjo, ta pa posredno in neizogibno izvira iz pošastne doktrine, ki so jo namerno izvajali voditelji nacistične Nemčije.

17.1. Katero institucijo so zavezniki ustanovili za kaznovanje vojnih zločincev?
17.2. Pojasnite, zakaj so poleg Nürnberga sodni procesi potekali tudi v Tokiu.""",
          ["(1) 17.1 – mednarodno (vojaško) sodišče za vojne zločine",
           "(1) 17.2 – ena od: Japonska je bila druga največja poraženka; v Tokiu so sodili japonskim vojnim zločincem"]),
        Q(XX, 2, """Spomladi 1945 so v San Franciscu sprejeli Ustanovno listino Organizacije združenih narodov, katere namen je bil ohranjanje svetovnega miru in mednarodne varnosti.

Povežite organe OZN v desnem stolpcu z njihovimi značilnostmi tako, da na črte v levem stolpcu vpišete ustrezne črke: G generalna skupščina · V varnostni svet · S sekretariat · H meddržavno sodišče

______ pet stalnih članic
______ rešuje pravne spore med državami
______ zastopana vsaka država članica
______ skrbi za administrativno delovanje OZN""",
          ["(2) V; H; G; S"],
          dodatno=STIRI),
        Q(XX, 1, "Odnose med velesilami po drugi svetovni vojni označujemo z izrazom hladna vojna.\n\nNavedite značilnosti "
                 "hladne vojne.",
          ["(1) tri od: stalna napetost; oboroževalna tekma; lokalne vojne; krizna žarišča; železna zavesa; stanje med vojno "
           "in mirom; vesoljska tekma … (za tri ali dve 1 točka)"]),
        Q(XX, 2, """Sovjetska zveza je po drugi svetovni vojni razširila svoj vpliv v Evropi.

20.1. Zakaj je Sovjetska zveza državam vzhodne in jugovzhodne Evrope vsilila svojo nadoblast in sistem?
20.2. Pojasnite, kako se je Sovjetska zveza odzvala na odpore proti sovjetizaciji.""",
          ["(1) 20.1 – ena od: države so bile njen varnostni ščit; gospodarsko jih je izkoriščala; imela jih je za svojo "
           "interesno sfero …",
           "(1) 20.2 – ena od: upore je nasilno zadušila; nasprotnike so obsodili na montiranih procesih …"]),
        Q(XX, 5, """V Evropi so obstajala številna krizna vprašanja, zaradi katerih bi nasprotja hladne vojne lahko prerasla v vojaški spopad. Med žarišči so izstopala nemško, avstrijsko in tržaško vprašanje. Pri reševanju si pomagajte s sliko 11 ali slikama 12 in 13 v barvni prilogi.

Obkrožite črko pred izbranim kriznim vprašanjem: A NEMŠKO VPRAŠANJE · B TRŽAŠKO VPRAŠANJE

V obliki krajšega razmišljanja opišite izbrano krizno vprašanje, pri čemer upoštevajte te elemente: kako so zavezniki ravnali z območjem neposredno po vojni; katerega leta je bil prvi prelomni trenutek reševanja kriznega vprašanja; kakšne so bile ozemeljske oziroma upravno-politične spremembe po tem letu; pojasnite, kako so se na te spremembe odzvali prebivalci teh območij; s katerim dogodkom je območje dobilo sedanje meje.""",
          ["(1) po vojni – A: razdelitev na štiri okupacijske cone (ameriško, britansko, francosko, sovjetsko); B: Julijska "
           "krajina je bila razdeljena na cono A (anglo-ameriška uprava) in cono B (jugoslovanska uprava)",
           "(1) prelomno leto – A: 1948/1949; B: 1947",
           "(1) spremembe – A: nastali sta ZRN in NDR; B, ena od: Jugoslavija je dobila večino Primorske in Istre; ustanovljeno "
           "je bilo Svobodno tržaško ozemlje",
           "(1) odziv prebivalcev – A, ena od: mnogi so bežali z vzhoda na zahod; množične migracije …; B, ena od: premik meje "
           "je sprožil selitve; Italijani so se izseljevali z ozemlja, ki je pripadlo Jugoslaviji …",
           "(1) sedanje meje – A: padec berlinskega zidu in združitev Nemčije; B: osimski sporazumi"],
          slika="Slika 11 (barvna priloga): Evropa v letih 1945–1980. Sliki 12 in 13: Julijska krajina 1945–1947; Svobodno "
                "tržaško ozemlje 1947–1954."),
        Q(XX, 3, """Po Stalinovi smrti leta 1953 je val destalinizacije zajel tudi vzhodnoevropske države pod sovjetskim nadzorom.

V dogodke na Madžarskem so se Jugoslovani neposredno zapletli, ko so se Nagy in njegovi sodelavci 4. novembra 1956 zatekli na jugoslovansko ambasado v Budimpešti. Jugoslovansko vodstvo je tedaj celo razmišljalo, da bi madžarskemu premieru ponudilo zatočišče v Jugoslaviji, vendar je naletelo na oster odziv Moskve, ki je zahtevala takojšnjo Nagyevo izročitev sovjetskim oblastem.

22.1. Katerega leta je izbruhnila madžarska vstaja?
22.2. Navedite vzroke za izbruh vstaje.
22.3. Pojasnite, zakaj uporniki niso dobili pomoči zahodnih sil.""",
          ["(1) 22.1 – 1956",
           "(1) 22.2 – dva od: slabe življenjske razmere; neizpolnjene obljube destalinizacije; želja po odpravi enopartijskega "
           "sistema; želja po osvoboditvi izpod sovjetske nadvlade …",
           "(1) 22.3 – ena od: svet je bil blokovsko razdeljen; Zahod se ni hotel vpletati v sovjetsko sfero"]),
        Q(XX, 2, """Z razmahom hladne vojne se je po svetu, zlasti v državah Afrike in Azije, krepil odpor proti blokovski razdeljenosti sveta.

Na tej konferenci šefov in vlad neblokovskih dežel je bila močno izražena skrb, da grozi svetu kakor nikoli doslej možnost spopada, ki bi se pozneje skoraj zagotovo mogel razviti v svetovno vojno. V času atomskega orožja in kopičenja sredstev za množično uničevanje bi tak spopad in vojna neizogibno povzročila opustošenje doslej neslutenega obsega, če ne celo uničenje sveta.

23.1. Navedite, kako se imenuje gibanje, opisano v zgornjem besedilu.
23.2. Pojasnite, kakšni so bili cilji tega gibanja.""",
          ["(1) 23.1 – gibanje neuvrščenih",
           "(1) 23.2 – dva od: dekolonizacija; mir; varnost vseh držav; reševanje gospodarskih težav tretjega sveta"]),
        Q(XX, 3, """Hkrati z demokratizacijo in padcem komunizma so v Jugoslaviji izbruhnili vojaški spopadi.

24.1. Navedite, kaj je bil poglavitni vzrok za izbruh vojne v Jugoslaviji.
24.2. Pojasnite, zakaj se je vojna najbolj zapletla v Bosni in Hercegovini.
24.3. Katerega leta in kje je bil podpisan daytonski mirovni sporazum, ki je končal vojno na območju Jugoslavije?""",
          ["(1) 24.1 – ena od: vztrajanje pri ohranitvi Jugoslavije; težnja, da bi vsi Srbi živeli v eni državi; "
           "centralistične težnje z vodilno vlogo Srbije; mednarodni spori …",
           "(1) 24.2 – dva od: tam so živeli trije večji narodi (Bošnjaki, Srbi, Hrvati); BiH je bila »Jugoslavija v malem«; "
           "obstajale so zamisli o delitvi BiH",
           "(1) 24.3 – leta 1995 v Parizu"],
          slika="Slika 5: slikovno gradivo k nalogi."),
        Q(XX, 3, """Navedenim dogodkom dodajte ustrezno letnico: 1945, 1948, 1949, 1950, 1961, 1968.

______ ustanovitev Organizacije združenih narodov (OZN)
______ začetek korejske vojne
______ ustanovitev Nata
______ ustanovitev Izraela
______ ustanovitev Gibanja neuvrščenih
______ zlom praške pomladi""",
          ["(3) 1945; 1950; 1949; 1948; 1961; 1968"],
          dodatno=SEST),
    ]),
]

RAZ1 = {
    1: "Pravilne so A, D in E. Izvršna oblast je vlada (ne policija), sodobna demokracija je predstavniška, demokracija pa "
       "temelji na večstrankarstvu.",
    2: "Versajska pogodba je Nemčiji omejila vojsko, vzela kolonije in ozemlja, naložila reparacije in krivdo za vojno; po "
       "njej se imenuje povojna ureditev.",
    3: "V britanskem parlamentu so prevladovali konservativci in laburisti; v tridesetih letih je Britanija popuščala "
       "Hitlerju.",
    4: "Do leta 1939 so avtoritarni režimi zavladali npr. na Poljskem, Madžarskem, v Romuniji, Jugoslaviji in Španiji; "
       "demokracija je bila prepočasna za krizo.",
    5: "Totalitarizem: ena stranka, cenzura (T); korporativizem: povezovanje delavcev in delodajalcev kot družbeno-ekonomski "
       "sistem (K).",
    6: "Opisan je Nikolaj II., ki je verjel v oblast od Boga in ni hotel ustave.",
    7: "Leninove Aprilske teze so zahtevale konec vojne, vso oblast sovjetom in nacionalizacijo zemlje.",
    8: "Primer za nacizem: Hitler je prišel na oblast zaradi versajske pogodbe, krize in inflacije; do leta 1940 je zasedel "
       "Avstrijo, Češko, Poljsko, Dansko, Norveško, Beneluks in Francijo; propaganda ga je prikazovala kot nadčloveka. "
       "Stalinizem: Stalin, baltske države in vzhodna Poljska.",
    9: "Pred vojno so bili krizni žarišči maroški krizi, aneksijska kriza in balkanski vojni; vojno so povzročila "
       "zavezništva, imperializem in nacionalizmi.",
    10: "Npr. Cer in Kolubara (Balkan), Marna in Verdun (zahod), Tannenberg in Mazurska jezera (vzhod); vojna je bila "
        "»velika«, ker je bila dolga, svetovna in je zajela zaledje.",
    11: "ZDA so leta 1917 vstopile v vojno in s tem okrepile antanto.",
    12: "Zmagala je antanta.",
    13: "Nevtralne so bile npr. Švica, Švedska, Norveška, Danska, Španija in Nizozemska.",
    14: "Paktu so se pridružile Madžarska, Romunija in Slovaška; najbolj brutalna je bila okupacija na vzhodu; Nemčija je "
        "izkoriščala surovine, tovarne in prisilno delo.",
    15: "Po ključu RIC so pravilne A, E in F: gverile so pogosto vodile levice, na Poljskem sta delovali dve odporniški "
        "gibanji, francoski odpor pa je bil razdeljen.",
    16: "Druga fronta se je odprla z izkrcanjem v Normandiji (6. 6. 1944) in razbremenila Sovjetsko zvezo.",
    17: "Zavezniki so ustanovili mednarodno vojaško sodišče; v Tokiu so sodili Japoncem.",
    18: "Varnostni svet – pet stalnih članic (V), meddržavno sodišče – spori (H), generalna skupščina – vse članice (G), "
        "sekretariat – administracija (S).",
    19: "Hladna vojna je pomenila stalno napetost, oboroževalno tekmo, lokalne vojne in železno zaveso.",
    20: "Sovjetska zveza je vzhodno Evropo imela za varnostni pas in interesno sfero; upore je zadušila s silo.",
    21: "Primer za tržaško vprašanje: po vojni sta bili coni A in B; leta 1947 je Jugoslavija dobila večino Primorske, "
        "nastalo je STO; Italijani so se izseljevali; sedanjo mejo so določili osimski sporazumi (1975). Nemčija: štiri "
        "cone, 1949 ZRN in NDR, beg na zahod, združitev 1990.",
    22: "Madžarska vstaja je bila leta 1956; ljudje so hoteli konec sovjetske nadvlade, Zahod pa se ni vmešal.",
    23: "Opisano je gibanje neuvrščenih, ki si je prizadevalo za mir in dekolonizacijo.",
    24: "Vojna se je začela zaradi srbskih centralističnih teženj; v BiH so živeli trije narodi; daytonski sporazum je bil "
        "podpisan leta 1995 v Parizu.",
    25: "OZN 1945, Koreja 1950, Nato 1949, Izrael 1948, neuvrščeni 1961, praška pomlad 1968.",
}

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 2: Narodna zgodovina
# ---------------------------------------------------------------------------------------------------------------
POLA2 = [
    R("Razvoj zgodovinskih dežel in Slovenci", [
        Q(SREDNJI, 3, """V začetku 16. stoletja je večina prebivalstva na ozemlju današnje Slovenije živela pod vladavino Habsburžanov, razdeljena na več dežel.

Povežite imena mest in dežele v pravilne pare tako, da črko dežele iz desnega stolpca vpišete na črto pred mestom v levem stolpcu: G Goriška · K Kranjska · S Štajerska

______ Črnomelj
______ Celje
______ Tolmin
______ Vipava
______ Ptuj
______ Radovljica""",
          ["(3) K; S; G; K; S; K"],
          dodatno=SEST),
        Q(SREDNJI, 2, """Med oblikovanjem moderne novoveške države se je v deželah vzpostavilo natančno določeno razmerje med vladarjem iz dinastije Habsburžanov in deželnim plemstvom.

Od začetka 15. stoletja naprej je predložilo vsakemu novemu vladarju prepis svojih dotedanjih privilegijev v pisno potrditev. Vladar oziroma deželni knez, ki je spoštoval deželne običaje in potrdil tako predložene deželne privilegije, imenovane »deželni ročin«, je ob tem posamezni deželi obljubil »zaščito«, deželani pa so se zaobljubili, da bodo svojemu knezu v okviru svojih možnosti nudili »nasvet in pomoč«.

2.1. Na kakšne načine je bil plemič podrejen deželnemu knezu?
2.2. Pojasnite trditev, da deželni knez ni imel absolutne oblasti nad plemstvom.""",
          ["(1) 2.1 – dva od: knez je imel nad plemičem sodno in vojaško oblast; plemič se je moral odzvati sklicu deželnega "
           "zbora; knez ga je lahko kaznoval za neposlušnost … (za dva ali enega 1 točka)",
           "(1) 2.2 – ena od: knez je ob prevzemu oblasti obljubil spoštovati privilegije deželanov; za nov davek je potreboval "
           "soglasje deželnega zbora …"]),
        Q(SREDNJI, 4, """Na začetku 15. stoletja sta bili na ozemlju današnje Slovenije zelo pomembni rodbini Goriških in Celjskih.

Obkrožite črko pred izbrano plemiško rodbino: A GORIŠKI · B CELJSKI

3.1. V katerem kraju je bilo središče dinastične posesti?
3.2. V kakšnem odnosu je bila rodbina s Habsburžani?
3.3. Na kakšne načine je rodbina širila svojo dinastično posest?
3.4. Pojasnite, kakšna usoda je doletela dinastijo v 15. stoletju.""",
          ["(1) 3.1 – A: Gorica; B: Celje",
           "(1) 3.2 – A, ena od: bili so lojalni Habsburžanom; pomagali so jim …; B, ena od: bili so v vojni s Habsburžani; "
           "spor je zanetila zveza z Luksemburžani …",
           "(1) 3.3 – tri od: dedovanje; ženitne pogodbe in dote; podelitve vladarja; pridobitve v vojni (za tri ali dve 1 "
           "točka)",
           "(1) 3.4 – A: dinastija je izumrla (1500), posest so po dedni pogodbi prevzeli Habsburžani; B: zadnji Celjski je "
           "bil umorjen v Beogradu (1456), dinastija je izumrla, posest so prevzeli Habsburžani"]),
        Q(SREDNJI, 3, "V poznem srednjem veku se je s povečevanjem vloge neagrarnih dejavnosti spreminjala dotedanja podoba "
                      "gospodarstva na Slovenskem. Pri reševanju si pomagajte s sliko 3 v barvni prilogi.\n\nObkrožite črke "
                      "pred tremi pravilnimi trditvami.",
          ["(1) A", "(1) D", "(1) F"],
          slika="Slika 3 (barvna priloga): gospodarstvo in trgovina na Slovenskem v poznem srednjem veku.",
          izbire=["Vino je bilo pomemben izvozni pridelek s slovenskega ozemlja.",
                  "Razvoj govedoreje je spodbujala močna domača živilskopredelovalna industrija.",
                  "Solni rudniki so prinašali velike dobičke lastnikom rudnikov na Slovenskem.",
                  "Denar so kovali v različnih mestih na Slovenskem.",
                  "Lesarstvo je bilo najbolj razvito v nižinskih predelih blizu večjih mest.",
                  "Obrtna dejavnost je prevladovala v mestih."]),
        Q(SREDNJI, 2, """Spremembam v gospodarstvu je sledilo tudi spreminjanje trgovanja. Pri reševanju si pomagajte s sliko 3 v barvni prilogi.

5.1. Navedite dve vrsti prometa, po katerih je potekalo trgovanje.
5.2. Pojasnite, zakaj so s slovenskega ozemlja izvažali več živinorejskih kakor poljedelskih pridelkov.""",
          ["(1) 5.1 – rečni in cestni promet (delne rešitve ne priznamo)",
           "(1) 5.2 – ena od: več pašnikov, boljše danosti za živinorejo; žita je bilo le za domače potrebe; živinoreja je "
           "dajala presežke …"]),
        Q(SREDNJI, 3, """Začetnik organiziranega delovanja reformacije na Slovenskem je bil Primož Trubar. Leta 1564 je v Cerkovni ordningi med drugim zapisal:

Vsem zastopnim krščenikom je vejdeče, de ti psalmi inu druge duhovske pejsmi se imajo v ti cerkvi pejti; ampak kir so se dosehmal le v latinskim, tim gmajn ludem v nezastopnim jeziku v ti cerkvi pejli inu tudi mašovali, krščovali inu brali le latinski, tu mi držimo za nepridnu inu unucnu /…/.
Obtu mi hočmo, de uže naprej v ti naši kranski deželi, de se ti psalmi, pejsmi inu vse druge službe božje, ti s. zakramenti v tim slovenskim kranskim jeziku se dopernašajo inu dile.

6.1. Zakaj je Trubar označeval uporabo latinskega jezika v bogoslužju kot nepotrebno?
6.2. Pojasnite, kakšno spremembo je glede jezikovne rabe v bogoslužju predlagal Trubar.
6.3. Kakšne načrte je Trubar predstavil v Cerkovni ordningi?""",
          ["(1) 6.1 – ena od: ljudje latinščine niso razumeli; niso mogli doumeti bistva obredov …",
           "(1) 6.2 – rabo slovenskega (kranjskega, maternega) jezika",
           "(1) 6.3 – dva od: protestantska cerkvena organizacija; osnovne šole v mestih in na podeželju; šolanje obeh spolov; "
           "slovenščina kot jezik obredov …"]),
        Q(SREDNJI, 3, """Vladar Notranjeavstrijskih dežel je bil prisiljen popuščati protestantom in protestantizem na Slovenskem je v sedemdesetih letih 16. stoletja dosegel svoj vrh. Pri reševanju si pomagajte s sliko 4 v barvni prilogi.

7.1. V katerem delu današnje Slovenije se je protestantizem najbolj razširil?
7.2. V katerem mestu je bila ustanovljena prva tiskarna na Slovenskem?
7.3. Pojasnite, zakaj je bil vladar Notranjeavstrijskih dežel prisiljen popuščati protestantskemu plemstvu.""",
          ["(1) 7.1 – Prekmurje",
           "(1) 7.2 – Ljubljana",
           "(1) 7.3 – ena od: zaradi protiturške obrambe se ni mogel posvetiti pregonu protestantov; potreboval je protestantsko "
           "plemstvo pri zbiranju davkov za obrambo …"],
          slika="Slika 4 (barvna priloga): reformacija na Slovenskem."),
        Q(SREDNJI, 2, """Leta 1584 je izšla v latinščini napisana slovnica Arcticae Horulae (Zimske urice). Avtor slovnice Adam Bohorič je v predgovoru napisal tudi:

Ko so se namreč lani bogoslovci in drugi izbrani možje slavnih plemenitašev Štajerske, Koroške in Kranjske posvetovali o prevodu in izdaji kranjskega svetega pisma ter odločevali med drugim tudi o nekem določenem, posihdob veljavnem latinsko-kranjskem črkopisu, za kar sem bil le-tem možem po ukazu kranjskih prvakov, svojih milostnih gospodov, tudi jaz prištet: mi je bila poverjena – ne bom prikrival – naloga, naj neke opazke o latinsko-kranjskem pravopisu, ki sem jih bil tedaj prvič predložil in jih niso zavrnili, v metodično celoto uredim in pozapišem.

8.1. Iz zgornjega besedila razberite, v kakšnih okoliščinah je nastala pobuda za izdajo te slovnice.
8.2. Pojasnite, zakaj je bila izdaja Bohoričeve slovnice pomembna za razvoj slovenskega jezika.""",
          ["(1) 8.1 – ena od: ob pripravah na izdajo slovenskega Svetega pisma; zaradi želje po enotnem črkopisu …",
           "(1) 8.2 – ena od: bila je prva slovnica slovenskega jezika; predpisala je bohoričico; z njo se začenja knjižna "
           "slovenščina …"]),
        Q(SREDNJI, 2, """Protireformacija v Notranjeavstrijskih deželah se je začela ob koncu 16. stoletja. V ohranjenem koledarju ljubljanskega škofa Tomaža Hrena naletimo tudi na ta zapis iz februarja 1601:

Štirje luteranski meščani so bili izgnani. 12. februarja so položili katoliško prisego meščani Kranja. (...) Požig protestantskih knjig je bil opravljen 17. februarja.

9.1. Navedite ukrepe, s katerimi so med rekatolizacijo zatirali protestantizem.
9.2. Pojasnite, zakaj se je v protireformaciji ustavil razvoj slovenske pismenosti.""",
          ["(1) 9.1 – tri od: prepoved protestantskega bogoslužja; izgon protestantov in predikantov; katoliška prisega; "
           "požig knjig; zaprtje protestantskih šol; izgon tiskarja … (za tri ali dve 1 točka)",
           "(1) 9.2 – ena od: niso spodbujali slovenskega tiska; katoliška cerkev knjig v narodnih jezikih ni potrebovala …"]),
        Q(SREDNJI, 1, "Za boljšo izobraženost duhovščine je poskrbel cerkveni red, ki je ustanovil več kolegijev, v katerih "
                      "je izobraževanje potekalo na srednješolski in višješolski stopnji.\n\nObkrožite črko pred cerkvenim "
                      "redom, ki je razvil tak šolski sistem.",
          ["(1) C"],
          slika="Slika 1: Valvasorjeva upodobitev kolegija v Ljubljani.",
          izbire=["kapucini", "frančiškani", "jezuiti"]),
        Q(SREDNJI, 1, """Dežele so morali zapustiti tudi plemiči, ki niso hoteli prestopiti v katoliško vero.

Po zmagi nad češkim plemstvom pa je izdal ukaz, da se mora plemstvo na Štajerskem, Koroškem, Kranjskem vrniti v katoliško vero ali oditi v tujino. Že do leta 1630 je deželo zapustilo okrog 750 plemičev in s seboj odneslo tudi precej kapitala.

Pojasnite, zakaj je obdobje protireformacije pomenilo prelom tudi na gospodarskem področju.""",
          ["(1) ena od: dežele je zapustil del bogatega plemstva; izgnani so odnesli kapital, ki ga ni bilo mogoče vložiti v "
           "domači gospodarski razvoj …"]),
        Q(SREDNJI, 2, """Marija Terezija in Jožef II. sta v habsburških deželah izvedla številne reforme, s katerimi sta državo posodobila in centralizirala ter spremenila življenjski utrip vsem slojem prebivalstva.

Povežite izraze v pravilne pare, tako da pred reformni ukrep v levem stolpcu vpišete ustrezno črko pojma iz desnega stolpca: A podložniki · B državna uprava · C duhovščina · D vojska

______ ukinjanje samostanov
______ odprava nevoljništva
______ ustanovitev nabornih okrajev
______ izdelava zemljiškega katastra""",
          ["(2) C; A; D; B"],
          dodatno=STIRI),
        Q(SREDNJI, 2, """Naraščanje števila prebivalstva in gospodarske spremembe od 16. stoletja dalje so povzročili razslojevanje večinskega kmečkega prebivalstva.

13.1. Glede na sliko 5 v barvni prilogi pojasnite, kako se je spreminjala sestava kmečkega prebivalstva.
13.2. Pojasnite razliko med kajžarji in gostači.""",
          ["(1) 13.1 – Delež kajžarjev in gostačev je naraščal (prevladali so), delež gruntarjev pa padal.",
           "(1) 13.2 – Kajžarji so imeli skromno prebivališče in malo zemlje, gostači pa so bili brez stalnega prebivališča "
           "in imetja."],
          slika="Slika 5 (barvna priloga): razslojevanje podeželja v obeh dolinah Sore med letoma 1501 in 1784."),
        Q(SREDNJI, 2, """V času Marije Terezije je vse več prebivalstva iskalo priložnost za zaslužek v neagrarnih gospodarskih panogah.

Zato se je zdelo še najprimernejše, da bi industrializacijo v svoje roke vzela država. Najprej so sklenili reformirati obstoječa državna podjetja. Modernizirali so najpomembnejše rudnike na Slovaškem (baker in plemenite kovine), na Sedmograškem in v Banatu (železo), na Kranjskem (živo srebro), Koroškem (svinec) in Štajerskem (železo).

14.1. Kakšne ukrepe je država naredila za pospeševanje neagrarnega gospodarstva?
14.2. Kateri je bil najpomembnejši gospodarski obrat na ozemlju današnje Slovenije, katerega razvoj je spodbujala država, in v katerem kraju je ta obrat bil?""",
          ["(1) 14.1 – dva od: prepoved uvoza surovin; pospeševanje manufaktur; odprava notranjih carin; modernizacija "
           "rudarstva; odprava cehovskih privilegijev …",
           "(1) 14.2 – rudnik živega srebra v Idriji"]),
    ]),
    R("Slovensko nacionalno preoblikovanje", [
        Q(XIX, 3, "Ilirske province, ustanovljene leta 1809, so Slovencem prinesle številne spremembe.\n\nObkrožite črke pred "
                  "tremi pravilnimi trditvami.",
          ["(1) B", "(1) C", "(1) F"],
          izbire=["Fevdalni sistem je bil odpravljen.",
                  "Ukinjeni so bili deželni stanovi in patrimonialno sodstvo.",
                  "Uvedena je bila enakopravnost slovenskega prebivalstva pred zakonom.",
                  "Povečal se je promet proti Trstu in drugim pristaniščem.",
                  "Politika do katoliške cerkve je bila nespremenjena, uvedli so le civilno poroko.",
                  "V Ljubljani je bila ustanovljena Akademija, ki je vključevala pet fakultet."]),
        Q(XIX, 2, """V predmarčni dobi je bilo pomembno narodno delovanje Prešernovega kroga, ki je najostreje nasprotoval ilirizmu. France Prešeren je 5. julija 1837 v pismu Vrazu zapisal:

Združitev vseh Slovanov v enotnem pismenem jeziku bo prejkone ostala le pobožna želja. Ne bo vam tako zlahka uspelo, da bi štajersko-hrvaško narečje povzdignili na filološki avtokratski prestol.

16.1. Navedite ime almanaha, ki ga je izdajal omenjeni krog.
16.2. Pojasnite odnos Prešernovega kroga do ilirskega gibanja.""",
          ["(1) 16.1 – Kranjska čbelica",
           "(1) 16.2 – ena od: vztrajali so pri samostojnem slovenskem kulturnem razvoju; zavračali so jezikovno povezovanje s "
           "Hrvati in drugimi južnimi Slovani; skupni ilirski jezik se jim je zdel neuresničljiv …"]),
        Q(XIX, 1, """V predmarčni dobi se je z delovanjem majhnega števila »patriotov« počasi uveljavljala narodna zavest.

Mislil sem, da je v vseh rečeh najboljši človek Kranjec, /…/ »Kranjskega« patriotizma sem se nalezel že doma, o Kranjcih in kranjski zemlji so govorili naši kmetje vselej z nekakim ponosom. Slovenije pa ni poznal nihče, še po imenu ne.

Zakaj se je narodna zavest počasi uveljavljala?""",
          ["(1) Pri večini prebivalstva je prevladovala deželna (krajevna) zavest."]),
        Q(XIX, 2, """Zgraditev železnice je imela velik pomen za gospodarski razvoj slovenskih dežel.

Deželni stanovi kot zemljiški gospodje pa radi nove železnice niso bili preveč navdušeni. Bali so se, da bo kmet še huje kot doslej trpel po konkurenci tujega vina in žita, ki bo radi ugodnejših zvez še bolj sililo v deželo. Tudi vozniki so se bali, da jih železnica prežene s cest in jim odvzame zaslužek.

18.1. V katerem mestu se je začela in v katerem končala Južna železnica?
18.2. Pojasnite negativne posledice Južne železnice za kmečko prebivalstvo.""",
          ["(1) 18.1 – Dunaj in Trst (delne rešitve ne priznamo)",
           "(1) 18.2 – ena od: dotok cenejših pridelkov; padec cen domačih pridelkov; cenejše industrijsko blago je izpodrinilo "
           "domačo obrt; propad furmanstva in splavarstva …"],
          slika="Slika 2: Borovniški viadukt na progi Južne železnice."),
        Q(XIX, 3, """Revolucionarno leto 1848 je Slovencem prineslo prvi narodnopolitični program. Bistvo programa je zajel Matija Majar – Ziljski.

Volivci v Kranju so zavrnili izvolitev poslanca v frankfurtski parlament s to obrazložitvijo:
»Mi nočemo imeti nobenega posla z nemško zvezo držav in zato tudi sploh in pod nobenim pogojem ne damo naših glasov za volitev poslanca /…/ ker nismo sovražno razpoloženi do nemške zveze držav, ampak se ji le zato nočemo priključiti, da ne bi bila ogrožena naša narodnost.«

19.1. Navedite ime narodnega programa Slovencev leta 1848.
19.2. Kaj je zahteval program glede slovenskega jezika?
19.3. Pojasnite, zakaj so »volivci v Kranju« zavrnili volitve v frankfurtski parlament.""",
          ["(1) 19.1 – Zedinjena Slovenija",
           "(1) 19.2 – ena od: slovenščina naj bo uradni jezik; učni jezik v šolah; enakopravna nemščini",
           "(1) 19.3 – ena od: ogrožen bi bil razvoj Slovencev; uničena bi bila enotnost Avstrije; bali so se germanizacije …"]),
        Q(XIX, 5, """Po dunajskem kongresu in po porazu marčne revolucije se v habsburški monarhiji vzpostavi absolutizem. Pri reševanju si pomagajte s sliko 6 ali 7 v barvni prilogi.

Med ljudstvo se širijo nove misli, ki jih ne bom nikdar odobraval. Ostanite pri starem redu, ki je še vedno najboljši. /…/ Ne potrebujem učenjakov, temveč le pridnih državljanov, in tako mi vzgajajte mladino. Kdor služi meni, mora poučevati, kakor jaz ukazujem.

Desetletje 1849–1859 je bilo v celoti mračen čas nesvobode. /…/ Časopisi so smeli samo pretresati tuje zadeve in govoriti o tem, kar se v Kini in v Sibiriji godi, o domačih rečeh pa so morali molčati, kakor so napisale Novice ob koncu tega obdobja. Zlasti so bila prizadeta politična društva in časopisje.

Obkrožite črko pred izbranim obdobjem: A PREDMARČNA DOBA · B NEOABSOLUTIZEM

V krajšem razmišljanju opišite izbrano obdobje, pri čemer upoštevajte te elemente: po katerem avstrijskem notranjem ministru je obdobje dobilo ime; kakšen je bil odnos do tiska; kakšen je bil odnos do narodnega gibanja; katere narodne pridobitve so dosegli Slovenci v tem obdobju; opišite razvoj gospodarstva na neagrarnem področju.""",
          ["(1) minister – A: (Klemens) Metternich; B: (Alexander) Bach",
           "(1) tisk – A, ena od: stroga cenzura; časopisi niso smeli kritizirati oblasti ali širiti liberalnih načel …; B, ena "
           "od: stroga cenzura; večina političnih časnikov je prenehala izhajati; policija je lahko prepovedala vsak časnik …",
           "(1) narodno gibanje – A, ena od: režim ga je nadzoroval, a ni nasprotoval vsem kulturnim prizadevanjem; Prešernova "
           "Zdravljica je bila prepovedana …; B, ena od: onemogočeno je bilo delovanje političnih društev; narodno delovanje "
           "se je preneslo na literarno področje; nadzor nad pisatelji …",
           "(1) pridobitve – A, ena od: Kmetijske in rokodelske novice; Kranjska čbelica; uveljavitev gajice …; B, ena od: "
           "Družba sv. Mohorja; Slomšek je prenesel sedež škofije v Maribor; Kozlerjev Zemljovid slovenske dežele …",
           "(1) gospodarstvo – A, dve od: parni stroji; gradnja Južne železnice; industrijska središča ob železnici; "
           "železarstvo in premogovništvo (Zasavje); večji pomen Trsta …; B, dve od: nadaljnja gradnja železnic; razvoj "
           "premogovništva in železarstva …"],
          slika="Sliki 6 in 7 (barvna priloga): gospodarstvo na Slovenskem v prvi polovici 19. stoletja; od sredine 19. "
                "stoletja do leta 1918."),
        Q(XIX, 2, """Politično in kulturno delovanje Slovencev se je v ustavni dobi osredotočilo v čitalnice.

21.1. Kaj so bile čitalnice?
21.2. Pojasnite pomen čitalniškega delovanja.""",
          ["(1) 21.1 – ena od: narodnokulturna društva; zbirališča slovenskih izobražencev in meščanov; središča družabnega "
           "življenja",
           "(1) 21.2 – ena od: prirejale so »besede«; uveljavljale so slovenščino; širile so narodno zavest …"]),
        Q(XIX, 3, """Ob koncu 19. stoletja je slovenske dežele zajela agrarna kriza.

Janez E. Krek je predlagal tole:
2. Kapitalizem razjeda kmečki stan v njegovem jedru. Da se reši in zopet more izvrševati svoje važne dolžnosti, zahtevamo:
/…/
f) kmečke zadruge se morajo zakonito uvesti in dati se jim mora potrebna samoupravna samostojnost. Njihovo delovanje obsegaj: /…/ Nakupovanje vseh zadružnikom za kmetijstvo potrebnih stvarij; umetelnih gnojil, semen, strojev, živine itd; /…/

22.1. Kakšne so bile demografske posledice krize?
22.2. Po zgornjem besedilu opišite vlogo Janeza E. Kreka pri reševanju kmečkega vprašanja.
22.3. Pojasnite, zakaj je kriza bolj prizadela manjše kmetije.""",
          ["(1) 22.1 – izseljevanje (preseljevanje v mesta)",
           "(1) 22.2 – dve od: zadruge za prodajo pridelkov; izobraževanje kmetov; skupni nakup gnojil, semen in orodja; "
           "hranilnice in posojilnice z nizkimi obrestmi; posodobitev kmetijstva …",
           "(1) 22.3 – ena od: male kmetije niso bile konkurenčne; niso mogle odplačevati dolgov; morale so se zadolževati; niso "
           "mogle posodobiti pridelave …"]),
        Q(XIX, 2, """Proti koncu 19. stoletja se je vse bolj krepil germanizacijski pritisk. Zaradi občutka ogroženosti so nastajale zamisli o preureditvi monarhije in povezavi z južnoslovanskimi narodi.

Ivan Šušteršič je julija 1909 v memorandumu prestolonasledniku Francu Ferdinandu zagovarjal preureditev monarhije:
Jugoslovanska država v okviru monarhije /…/ bi postavila od dne do dne naraščajoče jugoslovanske narodne struje v službo dinastične svetovne politike.

23.1. Navedite ime koncepta, ki jo je zagovarjal pisec v zgornjem besedilu.
23.2. Pojasnite, kako bi uresničitev tega koncepta vplivala na preoblikovanje obstoječe monarhije.""",
          ["(1) 23.1 – trializem",
           "(1) 23.2 – Iz dualistične bi nastala trialistična država iz treh enakopravnih delov."]),
        Q(XIX, 2, """Ivan Cankar je svoj pogled na reševanje jugoslovanskega vprašanja izrazil v predavanju Slovenci in Jugoslovani.

Če mislijo ti …narodi, da so si sorodni in da bi najlažje in najboljše živeli, če bi bili združeni, naj se zgodi po njihovi želji, naj si v božjem imenu zgrade zvezno republiko jugoslovansko. Kakšno jugoslovansko vprašanje v kulturnem ali celo jezikovnem smislu zame sploh ne eksistira.

24.1. Kakšnemu združevanju z drugimi južnoslovanskimi narodi je Cankar nasprotoval?
24.2. Kako si je zamišljal prihodnjo skupnost jugoslovanskih narodov?""",
          ["(1) 24.1 – jezikovnemu in kulturnemu združevanju",
           "(1) 24.2 – ena od: kot zvezno republiko; združitev zunaj Avstro-Ogrske; enakopravnost južnoslovanskih narodov …"]),
        Q(XIX, 3, """Na črto pred navedenim dogodkom vpišite ustrezno letnico: 1843, 1848, 1865, 1867, 1868, 1909.

______ prvi tabor v Ljutomeru
______ začetek izhajanja Kmetijskih in rokodelskih Novic
______ sprejetje tivolske resolucije
______ program Zedinjene Slovenije
______ dualistična preobrazba monarhije
______ Mariborski program""",
          ["(3) 1868; 1843; 1909; 1848; 1867; 1865"],
          dodatno=SEST),
    ]),
]

RAZ2 = {
    1: "Kranjska: Črnomelj, Vipava, Radovljica (K); Štajerska: Celje, Ptuj (S); Goriška: Tolmin (G).",
    2: "Plemič je bil knezu podrejen sodno in vojaško, knez pa je moral potrjevati deželne privilegije in za davke dobiti "
       "soglasje deželnega zbora.",
    3: "Primer za Celjske: središče v Celju, širili so se z dedovanjem, porokami in vojnami, bili so v sporu s Habsburžani; z "
       "umorom Ulrika II. (1456) so izumrli in posest so podedovali Habsburžani. Goriški: Gorica, zvesti Habsburžanom, "
       "izumrli leta 1500.",
    4: "Pravilne so A, D in F. Živilske industrije v srednjem veku ni bilo, solnih rudnikov na našem ozemlju ni bilo, "
       "lesarstvo pa je bilo v gozdnatih predelih.",
    5: "Trgovina je potekala po rekah in cestah; zaradi pašnikov so izvažali živino, žita je bilo le za domačo rabo.",
    6: "Trubar je hotel bogoslužje v slovenščini, ker ljudstvo latinščine ni razumelo; v Cerkovni ordningi je načrtoval "
       "protestantsko cerkev in šole za oba spola.",
    7: "Protestantizem se je najbolj obdržal v Prekmurju; prva tiskarna je bila v Ljubljani (Mandelc); vladar je zaradi "
       "turške nevarnosti potreboval protestantsko plemstvo.",
    8: "Slovnica je nastala ob pripravah na Dalmatinovo Biblijo; bila je prva slovnica in uzakonila bohoričico.",
    9: "Protireformacija je izganjala protestante, sežigala knjige in zapirala šole; katoliška cerkev slovenskih knjig ni "
       "potrebovala.",
    10: "Kolegije so ustanavljali jezuiti (C).",
    11: "Izgnani plemiči so s seboj odnesli kapital, ki je manjkal za razvoj dežel.",
    12: "Samostani – duhovščina (C), nevoljništvo – podložniki (A), naborni okraji – vojska (D), kataster – državna uprava "
        "(B).",
    13: "Med kmeti so naraščali kajžarji (hiša in malo zemlje) in gostači (brez lastnega doma).",
    14: "Država je spodbujala manufakture, odpravila notranje carine in posodobila rudnike; najpomembnejši je bil rudnik "
        "živega srebra v Idriji.",
    15: "Pravilne so B, C in F. Fevdalizem ni bil povsem odpravljen, Trst je bil odrezan od zaledja (celinska zapora), "
        "Francozi pa so Cerkvi vzeli več vpliva.",
    16: "Prešernov krog je izdajal Kranjsko čbelico in zavračal ilirski skupni jezik.",
    17: "Narodna zavest se je uveljavljala počasi, ker je prevladovala deželna zavest.",
    18: "Južna železnica je vodila z Dunaja v Trst; kmetom je prinesla konkurenco cenejših pridelkov in vzela zaslužek s "
        "prevozništvom.",
    19: "Program je bil Zedinjena Slovenija; zahteval je slovenščino v šolah in uradih; Kranjčani se niso hoteli vključiti v "
        "Nemčijo, ker bi to ogrozilo narodnost.",
    20: "Primer za neoabsolutizem: imenovan je po Bachu; tisk je bil cenzuriran, politična društva prepovedana, nastala pa "
        "sta Mohorjeva družba in Kozlerjev zemljevid, Slomšek je škofijo prenesel v Maribor; razvijala sta se železnica in "
        "premogovništvo. Predmarčna doba: Metternich, cenzura, Novice, Čbelica, parni stroji.",
    21: "Čitalnice so bile narodna društva, kjer se je uveljavljala slovenščina in širila narodna zavest.",
    22: "Agrarna kriza je sprožila izseljevanje; Krek je ustanavljal zadruge in posojilnice; male kmetije so bile "
        "zadolžene in nekonkurenčne.",
    23: "Šušteršič zagovarja trializem, ki bi monarhijo razdelil na tri enakopravne dele.",
    24: "Cankar je zavračal jezikovno in kulturno zlitje, zavzemal pa se je za zvezno jugoslovansko republiko.",
    25: "Ljutomerski tabor 1868, Novice 1843, tivolska resolucija 1909, Zedinjena Slovenija 1848, dualizem 1867, "
        "Mariborski program 1865.",
}
