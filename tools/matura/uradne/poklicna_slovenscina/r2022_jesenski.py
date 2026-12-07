# Slovenščina, poklicna matura, jesenski rok 2022 (P222-A101-1-1, P222-A101-1-2). Naloge RIC, rešitve po navodilih
# za ocenjevanje P222-A101-1-3; razlage in načrti interpretacij so naši.
LETO, ROK, DATUM = 2022, "jesenski", "sreda, 24. avgust 2022"
_R = "https://www.ric.si/mma/"
RIC = {1: _R + "P222-A101-1-1.pdf/2023040412410659/?m=1680604866", 2: _R + "P222-A101-1-2.pdf/2023040412410612/?m=1680604866",
       "ocenjevanje": _R + "P222-A101-1-3.pdf/2023040412410676/?m=1680604866"}

PRILOGA = ("Kdaj ste nazadnje pisali z roko?",
           "Larisa Pukšič, 24. januar 2019",
           "Prirejeno po spletni strani časopisa Dnevnik",
           "Besedilo se začne z vprašanji bralcem in navezavo na Teden pisanja z roko ter mednarodni dan pisanja z roko. Pod mednaslovi "
           "(Čestitk ni spoštljivo pošiljati po mobilnem telefonu; Pomembno je krepiti miselne funkcije; Teden pisanja z roko) predstavi mnenje "
           "komunikologinje Marijane Jazbec o opuščanju pisanja z roko in o spoštljivih sporočilih, razlago nevrologa Blaža Koritnika o vplivu "
           "pisanja na možgane ter delovanje društva Radi pišemo z roko. Ob besedilu sta fotografiji rokopisov dveh znanih oseb.")

POLA1 = [
    N(["razclemba", "sporazumevanje"],
      "Odgovorite na vprašanja o dejavnikih sporočanja.\n\nKdo je napisal izhodiščno besedilo?\nKdaj in kje je bilo objavljeno?\n"
      "Katera dva dogodka sta avtorico spodbudila, da ga je napisala?",
      [P(2, "", [("!Larisa Pukšič; 24. 1. 2019 na spletni strani Dnevnika; projekt Teden pisanja z roko in mednarodni dan pisanja z roko",
                  "4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")])]),
    N(["razclemba", "sporazumevanje"],
      "S katerim prevladujočim namenom je bilo tvorjeno izhodiščno besedilo?\n\nSporočevalka je tvorila besedilo predvsem, da bi\n"
      "A bralcem poročala o dogodkih, ki so potekali ob Tednu pisanja z roko.\nB bralcem predstavila različne načine pisanja.\n"
      "C bralce spodbudila, naj večkrat pišejo z roko.\nČ bralcem predstavila, kako pisanje z roko vpliva na možgane.\n"
      "D bralce seznanila z delovanjem društva Radi pišemo z roko.",
      [P(1, "", [("!C", "Vse podteme služijo spodbudi k pisanju z roko.")])]),
    N(["razclemba", "publicisticna"],
      "Kateri trditvi o izhodiščnem besedilu sta pravilni? Označite ju z X.\n\n…… Besedilo ima naslov in več mednaslovov.\n…… Napisano je v obliki intervjuja.\n"
      "…… Vsebuje več različnih nebesednih prvin.\n…… Namenjeno je predvsem strokovnjakom.\n…… Avtorica je v uvodu povzela celotno besedilo.",
      [P(2, "", [("!Besedilo ima naslov in več mednaslovov. Vsebuje več različnih nebesednih prvin.", "Po 1 točka; več kot dve oznaki 0 točk.")])]),
    N(["razclemba", "publicisticna"],
      "Čemu je avtorica na začetku besedila postavila vprašanja? Odgovorite v povedi/povedih.",
      [P(2, "", [("!Z vprašanji je želela pritegniti pozornost bralcev in jih spodbuditi, da razmislijo o pisanju z roko.", "1 za pomen, 1 za jezik.")])]),
    N(["razclemba", "povezanost"],
      "Rešite nalogo o temi in podtemah izhodiščnega besedila.",
      [P(1, "Tema besedila je …… .", [("!pisanje z roko", "")]),
       P(2, "Kako si v besedilu sledijo podteme? Na črtice napišite številke od 1 do 4.\n\n…… spreminjanje načina pisanja\n…… delovanje društva Radi pišemo z roko\n"
            "…… (ne)primernost uporabe novih tehnologij\n…… vpliv pisanja na možgane",
         [("!1; 4; 2; 3", "4 pravilne 2 točki, 3 ali 2 pravilni 1 točka.")]),
       ]),
    N(["razclemba"],
      "Kako sta fotografiji povezani s temo besedila? Odgovorite v povedi/povedih.",
      [P(2, "", [("!Fotografiji prikazujeta rokopisa dveh ljudi in potrjujeta, da je vsaka pisava edinstvena.", "1 za pomen, 1 za jezik.")])]),
    N(["razclemba"],
      "Obkrožite DA, če je trditev v skladu z izhodiščnim besedilom, ali NE, če ni.\n\n– S pisanjem z roko lahko izboljšamo svoj spomin. DA / NE\n"
      "– S pojavom novih tehnologij je pisanje z roko zelo hitro izgubilo svoj pomen. DA / NE\n– Teden pisanja z roko obeležujemo od leta 2016. DA / NE\n"
      "– Pobudnik za uvedbo Tedna pisanja z roko je bilo društvo Radi pišemo z roko. DA / NE\n"
      "– Danes društvo organizira različna predavanja za osnovno- in srednješolce. DA / NE\n– Dan pisanja z roko obeležujemo samo v Sloveniji. DA / NE",
      [P(3, "", [("!DA, NE, DA, NE, DA, NE", "Daljši proces; pobudnica je bila Jazbečeva, društvo je nastalo 2017; dan je mednaroden. "
                                              "6 pravilnih 3 točke, 5 ali 4 pravilne 2 točki, 3 ali 2 pravilni 1 točka.")])]),
    N(["razclemba"],
      "Preberite drugi odstavek (//V dobi mobilnih telefonov …//) in rešite nalogo.",
      [P(2, "Avtorica pravi, da pisanje z roko vse bolj opuščamo. Kateri razlogi za to so omenjeni v besedilu? Napišite dva.",
         [("!Vse bolj uporabljamo telefone in računalnike. Tipkanje je učinkovitejše in priročnejše.", "Po 1 točka.")]),
       P(2, "Ali sami pišete osebna sporočila, kot so čestitke ali voščila, z roko ali kako drugače? Odgovorite v povedi/povedih in svoj odgovor utemeljite.",
         [("!Voščila pišem z roko, saj tako naslovniku pokažem, da ga cenim, čeprav mi to vzame več časa.", "1 za utemeljeno mnenje, 1 za jezik.")]),
       ]),
    N(["razclemba"],
      "Rešite nalogo o osebah, ki ju avtorica omenja v besedilu.",
      [P(1, "Kaj sta po izobrazbi?\n\n//Marijana Jazbec je ……, Blaž Koritnik pa …… .//", [("!magistrica komunikologije; nevrolog", "Točka za obe.")]),
       P(2, "Zakaj je avtorica izbrala prav njiju? (1 Marijana Jazbec, 2 Blaž Koritnik)\n\n…… Raziskuje delovanje človeških možganov.\n"
            "…… Raziskuje sporazumevalne procese.\n…… S pomočjo društva ozavešča javnost o pomembnosti pisanja z roko.\n"
            "…… Mlade na delavnicah spodbuja, naj bodo ponosni na svojo pisavo.",
         [("!2; 1; 1; 1", "4 pravilne 2 točki, 3 pravilne 1 točka.")]),
       P(2, "Zakaj priporočata, da ohranimo pisanje z roko?\n\n//Marijani Jazbec se zdi pisanje z roko pomembno, ker ……, Blaž Koritnik pa ta način pisanja priporoča, ker …… .//",
         [("!z njim izkazujemo naklonjenost naslovnikom (ohranjamo kulturo komuniciranja); z njim krepimo miselne funkcije", "Po 1 točka.")]),
       ]),
    N(["slovarji", "naglas"],
      "Preberite slovarski sestavek in rešite nalogo.",
      [P(None, "", slika=slovar(
          "**rokopís** -a m (ȋ)\n1. z roko napisano besedilo: //pretipkati rokopis; rokopis Prešernove pesmi// /…/ • //njegovo novelo sem bral še v "
          "rokopisu// še pred natisom; //knjiga je ostala v rokopisu// ni bila izdana, objavljena\n// besedilo, zlasti leposlovno, znanstveno, ki se predloži "
          "za objavo, tiskanje /…/\n2. z roko napisano besedilo iz dobe pred iznajdbo tiska: //srednjeveški rokopisi// /…/\n3. način pisanja znakov za pisno "
          "sporazumevanje pri posamezniku; pisava: //imeti čitljiv, grd, lep, razločen rokopis// /…/\n♦ lit. //rateški, stiški rokopis// /…/")),
       P(1, "V katerem slovarskem pomenu je rabljena beseda //rokopis// v izhodiščnem besedilu (pod fotografijama)?", [("!v tretjem", "Način pisanja posameznika.")]),
       P(2, "Obkrožite DA, če je trditev pravilna, ali NE, če ni.\n\n– Beseda //rokopis// je naglašena na prvem in zadnjem zlogu. DA / NE\n"
            "– Beseda //rokopis// spada med pregibne besedne vrste. DA / NE\n– Oznaka //-a// pomeni obliko besede rokopis v imenovalniku dvojine. DA / NE\n"
            "– V slovarskem sestavku sta dve frazeološki gnezdi. DA / NE",
         [("!NE, DA, NE, NE", "Naglas je le na zadnjem zlogu; -a = rodilnik ednine; frazeoloških gnezd (●) ni, • označuje ustaljene zveze. "
                              "4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")]),
       ]),
    N(["besedotvorje"],
      "Rešite nalogo o tvorjenki //rokopis//.",
      [P(1, "Katera vrsta tvorjenke je beseda //rokopis//?\n\nA Izpeljanka.\nB Sestavljenka.\nC Zloženka.\nČ Sklop.", [("!C", "Roka + pisati.")]),
       P(1, "Katera skladenjska podstava te tvorjenke je pravilna?\n\nA to, kar se piše z roko\nB ta, ki piše z roko\nC z roko napisano besedilo",
         [("!A", "")]),
       ]),
    N(["prevzete"],
      "Kateri domači sopomenki ustrezata podčrtanima besedama?\n\n//Vsak __ekstrem__ je slab.\nNekatere __aktivnosti__ so za možgane napornejše kot druge.//",
      [P(2, "", [("!skrajnost (pretiravanje); dejavnosti", "Po 1 točka.")])]),
    N(["besedne_vrste", "pomenska_razmerja"],
      "Preberite uvodni odstavek (//Še znate pisati …//) in rešite nalogo.",
      [P(2, "Podčrtanim besedam določite besedno vrsto.\n\n//__pisati__\n__pisane__ črke\n__pisanje__//",
         [("!glagol; pridevnik; samostalnik", "3 pravilne 2 točki, 2 ali 1 pravilna 1 točka.")]),
       P(1, "Podčrtane besede so\nA sopomenke.\nB nadpomenka in podpomenki.\nC blizuzvočnice.\nČ besede iz iste besedne družine.", [("!Č", "Skupni koren pis-.")]),
       ]),
    N(["frazemi"],
      "S katero nezaznamovano besedo lahko nadomestimo podčrtani frazem?\n\n//Še tako težka aktivnost čez čas postane __mačji kašelj__.//",
      [P(1, "", [("!lahka (preprosta, malenkost)", "")])]),
    N(["glagol", "napake"],
      "Dopolnite povedi tako, da ustrezno uporabite glagol //morati// ali //moči//.\n\n//Ljudje …… pisati tudi z roko, sicer sčasoma na ta način ne bomo …… "
      "napisati niti krajšega besedila. Za naše možgane so namreč aktivnosti, ki jih le redko opravljamo, vse težje, zato jih čez čas ne …… več opraviti.//",
      [P(2, "", [("!moramo; mogli; moremo", "Morati = dolžnost, moči = zmožnost. 3 pravilne 2 točki, 2 ali 1 pravilna 1 točka.")])]),
    N(["povezanost"],
      "Na kateri besedi/besedni zvezi se nanašata podčrtana zaimka?\n\n//Nihče nima take pisave kot mi. Zato moramo biti ponosni __nanjo__ in si "
      "prizadevati, da bo še dolgo ostala čitljiva in tekoča. To bomo dosegli, če bomo več pisali z roko, in to je temeljno sporočilo, ki __ga__ želimo s "
      "svojim društvom deliti med ljudmi.//",
      [P(2, "", [("!nanjo – pisavo; ga – (temeljno) sporočilo", "Po 1 točka.")])]),
    N(["stavcni_cleni"],
      "Preberite poved in rešite nalogo.\n\n//V dobi mobilnih telefonov in računalnikov vse bolj opuščamo pisanje z roko.//",
      [P(2, "V preglednico izpišite stavčne člene: povedek, predmet, prislovno določilo časa.",
         [("!opuščamo; pisanje z roko; v dobi mobilnih telefonov in računalnikov", "3 pravilne 2 točki, 2 ali 1 pravilna 1 točka.")]),
       P(1, "V besedni zvezi //v dobi mobilnih telefonov in računalnikov// obkrožite jedro.", [("!v dobi (dobi)", "")]),
       ]),
    N(["podredje", "priredje", "pretvorbe"],
      "Naslednjo enostavčno poved razširite v zloženo tako, da bo v prvi zloženi povedi dopolnjevalni stavek izražal vzrok, v drugi pa posledico.\n\n"
      "//Tipkanja se zaradi učinkovitosti in priročnosti ni bilo težko navaditi.//",
      [P(3, "", [("!Tipkanja se ni bilo težko navaditi, ker je učinkovito in priročno. Tipkanje je učinkovito in priročno, zato se ga ni bilo težko navaditi.",
                  "Po 1 točka za pretvorbo, 1 za jezik.")])]),
    N(["glasovi"],
      "Obkrožite besedi, v katerih izgovorimo polglasnik.\n\n//sestanek · proces · teden · včeraj · pomen//",
      [P(1, "", [("!sestanek, teden", "sestanek [sestanək], teden [tédən]. Točka za obe.")])]),
    N(["locila"],
      "V vsaki trojici povedi obkrožite črko pred tisto, ki je pravopisno pravilna.\n\nA Ta dan obeležujemo 23. 1.\nB Ta dan obeležujemo 23.1.\n"
      "C Ta dan obeležujemo 23. 1..\n\nA Marijana Jazbec meni, da je pisava edinstvena in, da moramo biti ponosni nanjo.\n"
      "B Marijana Jazbec meni, da je pisava edinstvena in da moramo biti ponosni nanjo.\nC Marijana Jazbec meni, da je pisava edinstvena, in da moramo biti ponosni nanjo.",
      [P(2, "", [("!A; B", "Pika okrajšave je hkrati končna; pred in med istovrstnima odvisnikoma ni vejice. Po 1 točka.")])]),
    N(["odprta", "publicisticna"],
      "Napišite komentar.\n\nPredstavljajte si, da ste Anja/Anže Kotnik. Udeležili ste se predavanja, ki ga je organiziralo društvo Radi pišemo z roko. "
      "Za šolski časopis napišite krajši komentar o pomembnosti pisanja z roko. V uvodu predstavite problem in se opredelite do njega. V jedrnem delu "
      "navedite argumente, ki podpirajo vaše mnenje, in argumente, ki mu nasprotujejo. V zaključku povzemite svoje ugotovitve. Pomagajte si z "
      "izhodiščnim besedilom. Komentar ustrezno naslovite. Vaše besedilo naj vsebuje najmanj 150 besed.",
      [P(12, "", ["## Zgradba (2 točki)",
                  ("Naslov, ki poimenuje temo, in podpis.", "1 točka."),
                  ("Dolžina (vsaj 120 besed) in odstavki.", "1 točka."),
                  "## Vsebina (6 točk)",
                  ("Uvod: predstavitev problema in opredelitev do njega.", "Po 1 točka."),
                  ("Jedro: argumenti za tvoje mnenje (vsaj 2) in protiargumenti (vsaj 1).", "2 + 1 točka."),
                  ("Zaključek: povzetek, skladen z mnenjem iz uvoda.", "1 točka."),
                  "## Jezik in slog (4 točke)",
                  ("Jezikovna pravilnost: vsake 3 napake −1 točka.", "Do 2 točki."),
                  ("Slog: enogovorno publicistično besedilo, brez »Pozdravljeni« in »Sem Anže«, brez poročanja o poteku predavanja, brez ponavljanja.",
                   "Do 2 točki; le, če je za vsebino vsaj 3 točke."),
                  ("!Komentar z naslovom, opredelitvijo, argumenti in protiargumenti ter sklepom.", "Druga besedilna vrsta 0 točk.")])]),
]

PRIMER_TVORBA = """**O PISANJU Z ROKO**

Skupaj s sošolci sem obiskala predavanje društva Radi pišemo z roko. Predavatelji so poudarili, da mladi zaradi novih tehnologij skoraj ne pišemo več z roko. Prepričana sem, da ima pisanje z roko še vedno pomembno mesto v našem življenju.

Seveda je tipkanje hitrejše in natipkano besedilo lažje popravimo. S kratkim sporočilom se v hipu dogovorimo za sestanek, prihranimo čas in energijo za druge dejavnosti.

Vendar pogosto pozabljamo, da osebnih sporočil, čestitk ali sožalja ni primerno natipkati, saj z ročno napisanim sporočilom pokažemo spoštovanje in naklonjenost. Poleg tega strokovnjaki opozarjajo, da pisanje z roko krepi spomin, koncentracijo in razmišljanje. Pisava je tudi del naše osebnosti, saj nihče nima take kot mi.

Po predavanju sem ugotovila, da se brez pisanja z roko še bolj odtujimo drug od drugega in oslabimo svoje miselne sposobnosti. Zato bom pogosteje pisala z roko, naj bo to v voščilih, osebnih sporočilih ali v dnevniku.

Anja Kotnik"""

POLA2 = [
    I("vodena", "Jani Virk: BREZ IMENA (odlomek, Izbranec)",
      "Dva mopedista, ki sta fanta pred mesecem še klofutala in zmerjala, ga po uspešni nogometni tekmi ustavita, hvalita in skoraj prisilno "
      "odpeljeta k svoji druščini. Tam ga predstavita kot trofejo, fantje mu obljubljajo menedžerje in klube. Fant nezaupljivo molči, po "
      "dvajsetih minutah se izgovori na trening in olajšano odkolesari domov.",
      "Jani Virk: Brez imena. Ljubljana: Mladinska knjiga, 2018, str. 97–98",
      ["Opredelite odlomek glede na književno zvrst in ga povzemite.",
       "Razložite problem v odlomku: Kako in zakaj sta mopedista spremenila svoj odnos do fanta? Kakšni so njegovi občutki ob njunem ravnanju? "
       "Kaj je pomembno druščini, h kateri ga odpeljeta? Citirajte poved ali del povedi, ki pove, kako je fant doživel srečanje s to druščino.",
       "Povzemite ugotovitve in izrazite svoje mnenje o dogajanju v odlomku. Ob primeru iz življenja presodite, kaj vse vpliva na položaj "
       "posameznika med vrstniki.",
       "Svoje besedilo ustrezno členite, pri pisanju upoštevajte slovnična in pravopisna pravila ter slogovno ustreznost."],
      ["## Uvod: zvrst (2) in povzetek (4)",
       ("Epika: roman, pripovedovalec v 3. osebi, dolge povedi, polpremi govor in sleng.", ""),
       ("Nekdanja nasilneža fanta po tekmi sprejmeta v svojo druščino, ta ga slavi, on pa nezaupljivo odide.", ""),
       "## Jedro: razlaga (3 × 2) in citat (2)",
       ("Mopedista: iz zaničevanja (»seljačko govno«) v navdušenje, ker je postal uspešen nogometaš in jima koristi njegov sloves.", "1. vprašanje."),
       ("Občutki: nezaupanje, previdnost, nelagodje, nazadnje olajšanje.", "2. vprašanje."),
       ("Druščina: uspeh, slava, zveze, videz (kajenje, menedžerji, Facebook).", "3. vprašanje."),
       ("Citat: »… kul, je rekel, z veseljem, je dodal po premolku, zajahal svoje kolo in se olajšano zapodil proti svojemu bloku.«", ""),
       "## Sklep: povzetek, mnenje, presoja s primerom (po 2)",
       ("Povzetek: sprejetost v skupini je odvisna od uspeha, ne od osebe.", ""),
       ("Mnenje: prijaznost mopedistov je preračunljiva; fant ravna modro.", ""),
       ("Presoja s primerom: položaj med vrstniki določajo uspeh, videz, denar, priljubljenost; opišeš primer iz razreda.", "Primer opišeš."),
       (None, "Vsaj 400 besed, uvod–jedro–sklep v odstavkih.")],
      "Po navodilih RIC: zvrst, povzetek; razlaga spremembe odnosa mopedistov (zaradi uspeha na tekmi), fantovih občutkov in vrednot druščine; "
      "citat »… kul, je rekel, z veseljem, je dodal po premolku, zajahal svoje kolo in se olajšano zapodil proti svojemu bloku.« ali »Molčal je in "
      "tu in tam prikimal …«; povzetek, mnenje, presoja s primerom; členitev, jezik.",
      "knjizevnost_druga_polovica"),
    I("samostojna", "Samo Rugelj: RESNICA IMA TVOJE OČI (odlomek)",
      "Sin Rok očetu Mihi prizna, da ima ljubico, ki je noseča. Oče je jezen in mu očita, da je uničil družino in tudi njegovo življenje. "
      "Rok mu vrne, da ve za očetov skrivni test DNK o starševstvu, čeprav je obljubil, da ga ne bo nikoli naredil, in sklene: »Tvoja resnica ima "
      "tvoje oči. Moja pa moje.«",
      "Samo Rugelj: Resnica ima tvoje oči. Maribor: Litera, 2018, str. 151–153",
      "Opredelite odlomek glede na književno zvrst in ga povzemite. Izberite problem oziroma prvino odlomka in ga/jo razložite. Razlago utemeljite s "
      "primerom iz odlomka. Povzemite ugotovitve in napišite svoje mnenje o problemu oziroma prvini v odlomku in na splošno. Mnenje utemeljite s "
      "primerom iz lastnih ali tujih izkušenj ali iz kakega drugega književnega besedila. Svoje besedilo ustrezno členite, pri pisanju upoštevajte "
      "pravopisna in slovnična pravila ter slogovno ustreznost. Interpretacijo lahko tudi izvirno naslovite.",
      ["## Uvod: zvrst (2) in povzetek (4)",
       ("Epika (roman), skoraj ves odlomek je dialog, zato dramatične prvine.", ""),
       ("Sin prizna nezvestobo, oče ga obsoja, sin pa razkrije očetovo skrivnost s testom DNK.", ""),
       "## Jedro: problem (3), razlaga (3), citat (2)",
       ("Problem: težave v partnerskem odnosu (v zakonu).", "Osrednji problem 3 točke; nezvestoba, nezaupanje, slaba komunikacija 2; očetovi nasveti 1."),
       ("Razlaga: oba moška skrivata nekaj pred partnerkama; sin z ljubico, oče z dvomom v očetovstvo; vsak vidi le svojo resnico.", ""),
       ("Citat: »Zato ne govori meni, kaj je treba in česa ni treba. Tvoja resnica ima tvoje oči. Moja pa moje.«", ""),
       "## Sklep: povzetek, mnenje, presoja, primer (po 2)",
       ("Povzetek: nezaupanje in skrivnosti se prenašajo iz roda v rod.", ""),
       ("Mnenje: nihče ni brez napak; obsojati drugega je lažje kot priznati svoje.", ""),
       ("Presoja: zveza brez odkritosti in zaupanja težko preživi.", ""),
       ("Primer: opišeš primer iz okolice ali drugo književno besedilo o nezvestobi.", "")],
      "Po navodilih RIC: zvrst, povzetek; osrednji problem težave v partnerskem odnosu oz. zakonu (2 točki za nezvestobo, nezaupanje, težave v "
      "komunikaciji), razlaga in citat (»Zato ne govori meni, kaj je treba in česa ni treba. Tvoja resnica ima tvoje oči. Moja pa moje.«); povzetek, "
      "mnenje, presoja s primerom; členitev, jezik.",
      "knjizevnost_druga_polovica"),
]
