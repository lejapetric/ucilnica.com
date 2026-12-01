# Slovenščina, poklicna matura, zimski rok 2023 (februar 2024; P233-A101-1-1, P233-A101-1-2). Naloge RIC, rešitve po navodilih
# za ocenjevanje P233-A101-1-3; razlage in načrti interpretacij so naši.
LETO, ROK, DATUM = 2023, "zimski", "četrtek, 1. februar 2024"
_R = "https://www.ric.si/mma/"
RIC = {1: _R + "P233-A101-1-1.pdf/20240407125713/?m=1712487433", 2: _R + "P233-A101-1-2.pdf/20240407125714/?m=1712487433",
       "ocenjevanje": _R + "P233-A101-1-3.pdf/20240407125715/?m=1712487433"}

PRILOGA = ("Delfini ob slovenski obali",
           "Besedilo: mag. Tilen Genov, ustanovitelj in predsednik društva Morigenos; fotografiji: Tilen Genov in Ana Hace",
           "Prirejeno po spletni strani revije National Geographic Slovenija, rubrika Slovenske zgodbe",
           "Besedilo predstavi delfine kot sesalce, prilagojene vodnemu okolju (36 vrst, inteligenca, vloga plenilcev na vrhu prehranjevalne "
           "verige, dolga življenjska doba), nato veliko pliskavko, ki stalno živi v severnem Jadranu (okoli 150 osebkov, socialne enote, "
           "prijateljstva), raziskave društva Morigenos od leta 2002 (prepoznavanje delfinov po obrazu) ter nevarnosti: hrup pomorskega prometa, "
           "ribiške mreže in spojine PCB. Sklene s pozivom k odgovornemu odnosu do morja.")

POLA1 = [
    N(["razclemba", "sporazumevanje"],
      "Katere trditve o izhodiščnem besedilu so pravilne? V vsaki vrstici podčrtajte eno možnost.\n\nIzhodiščno besedilo\n"
      "– je napisal Tilen Genov / sta napisala Tilen Genov in Ana Hace.\n– je bilo objavljeno v rubriki National Geographic / Slovenske zgodbe.\n"
      "– je enogovorno / dvogovorno.\n– je zasebno / javno.\n– je poizvedovalno / prikazovalno / izvršilno.",
      [P(2, "", [("!je napisal Tilen Genov; Slovenske zgodbe; enogovorno; javno; prikazovalno",
                  "Ana Hace je avtorica fotografij. 5 pravilnih 2 točki, 4 ali 3 pravilne 1 točka.")])]),
    N(["razclemba", "povezanost"],
      "Obkrožite črko pred pravilno trditvijo o vlogi naslova izhodiščnega besedila.\n\nNaslov\nA posredno napoveduje temo besedila.\n"
      "B neposredno napoveduje temo besedila.\nC razkriva sporočevalčev odnos do teme besedila.\nČ napoveduje eno od podtem besedila.\nD povzema celotno besedilo.",
      [P(1, "", [("!B", "")])]),
    N(["razclemba", "sporazumevanje"],
      "S katerim prevladujočim namenom je bilo tvorjeno izhodiščno besedilo?\n\nSporočevalec je besedilo tvoril predvsem, da bi\n"
      "A bralce spodbudil, naj se včlanijo v društvo za proučevanje delfinov Morigenos.\nB bralce prepričal, da so delfini ob slovenski obali drugačni od delfinov drugod.\n"
      "C bralci izvedeli, po čem se delfini razlikujejo od drugih morskih bitij.\nČ bralcem predstavil izsledke proučevanja delfinov ob slovenski obali.",
      [P(1, "", [("!Č", "")])]),
    N(["sporazumevanje", "vloge_jezika"],
      "V kateri družbeni vlogi je sporočevalec tvoril besedilo?\n\nSporočevalec je besedilo tvoril kot\nA novinar, torej v javni vlogi.\n"
      "B strokovnjak, torej v poklicni vlogi.\nC uradnik, torej v uradovalni vlogi.\nČ znanec, torej v zasebni vlogi.",
      [P(1, "", [("!B", "Genov je predsednik društva za morske sesalce.")])]),
    N(["strokovna", "razclemba"],
      "V katero besedilno vrsto spada izhodiščno besedilo? Obkrožite črko pred pravilno rešitvijo in jo utemeljite tako, da navedete dve "
      "značilnosti te besedilne vrste, ki ju opazite v besedilu.\n\nA reportaža\nB ocena\nC poljudnoznanstveni članek\nČ novica",
      [P(2, "", [("!C; napisal ga je strokovnjak; uporablja strokovne izraze (latinska imena, Cetacea, spojine PCB)",
                  "Sprejemljivo tudi: objava v poljudnoznanstveni reviji, ozka tema. 1 za izbiro, 1 za dve utemeljitvi.")])]),
    N(["razclemba"],
      "S križcem (X) označite podatke o delfinih, ki jih izvemo iz besedila. Rešitve so štiri.\n\n…… kje in kako se razmnožujejo\n"
      "…… kje v severnem Jadranu jih lahko opazimo\n…… s čim vse se prehranjujejo\n…… kako dolgo živijo\n…… kako dolgo jih v društvu Morigenos že proučujejo\n"
      "…… katere bolezni jih ogrožajo\n…… kako lahko ljudje pripomoremo k njihovi ohranitvi",
      [P(2, "", [("!kje v severnem Jadranu jih lahko opazimo; kako dolgo živijo; kako dolgo jih v društvu Morigenos že proučujejo; "
                  "kako lahko ljudje pripomoremo k njihovi ohranitvi", "4 pravilne 2 točki, 3 ali 2 pravilni 1 točka.")])]),
    N(["razclemba"],
      "Obkrožite DA, če je trditev v skladu z izhodiščnim besedilom, oziroma NE, če ni.\n\n– V Jadranskem morju živi 36 vrst delfinov. DA / NE\n"
      "– V severnem Jadranu stalno živi okoli 150 velikih pliskavk. DA / NE\n– Delfini so zelo navezani na skupino, v kateri živijo. DA / NE\n"
      "– V posameznih skupinah lahko delfine ločimo tudi po videzu. DA / NE\n– V društvu Morigenos poleg delfinov proučujejo tudi jadranske ribe. DA / NE\n"
      "– Delfini so pri nas ogrožena vrsta in počasi izumirajo. DA / NE",
      [P(3, "", [("!NE, DA, DA, DA, NE, NE", "36 vrst je na svetu; populacija je stabilna. 6 pravilnih 3 točke, 5 ali 4 pravilne 2 točki, 3 ali 2 pravilni 1 točka.")])]),
    N(["razclemba"],
      "Avtor v izhodiščnem besedilu izrazi mnenje, da so delfini izjemno zanimive in nekoliko nenavadne živali. Iz 1. in 2. odstavka navedite po "
      "eno lastnost, s katero to trditev utemelji.",
      [P(2, "", [("!1. odstavek: so sesalci, a so se tako prilagodili vodnemu okolju, da so podobni ribam. 2. odstavek: po inteligenci so primerljivi s "
                  "človekom (izumljajo tehnike lova, uporabljajo orodje).", "Samo »podobni so ribam« ali »toplokrvni« ni dovolj. Po 1 točka.")])]),
    N(["razclemba"],
      "Preberite 2. odstavek besedila (//Danes poznamo …//). Katero vlogo imajo delfini za morske ekosisteme in za raziskovanje morja ter zakaj? "
      "Ustrezno dopolnite preglednico.",
      [P(None, tabela(["Vloga", "Razlog"], [["zagotavljanje ravnovesja v morskih ekosistemih", "……"], ["……", "dolga življenjska doba"]])),
       P(2, "", [("!So plenilci na vrhu prehranjevalne verige. So vir podatkov o morskem okolju in procesih v njem.", "Po 1 točka.")])]),
    N(["razclemba"],
      "Preberite predzadnji odstavek besedila (//Žal pa se delfini …//) in rešite nalogo.",
      [P(2, "Naštejte tri različne nevarnosti, ki so jim izpostavljeni delfini v severnem Jadranu.",
         [("!hrup gostega pomorskega prometa; ribiške mreže; kemična onesnaževala (spojine PCB)", "3 pravilne 2 točki, 2 ali 1 pravilna 1 točka.")]),
       P(3, "V smiselno povezanih povedih razložite, kako bi se izboljšalo življenje delfinov v Jadranskem morju, če bi ljudje zmanjšali ali "
            "odpravili nevarnosti v njihovem okolju. Navedite vsaj štiri posledice.",
         [("!Delfini bi doživljali manj stresa in se lažje sporazumevali. Lažje bi iskali hrano in se uspešneje razmnoževali. Redkeje bi se ujeli "
           "v mreže in ne bi umirali zaradi strupov, ki se kopičijo v telesu.", "Štiri posledice 2 točki, tri ali dve 1 točka; 1 za jezik.")]),
       ]),
    N(["razclemba"],
      "Avtor izhodiščno besedilo zaključi s trditvijo, da lahko z odgovornim odnosom vsakdo prispeva k ohranjanju zdravega življenjskega okolja "
      "za delfine. V povedi/povedih napišite, kaj bi lahko vi kot posameznik naredili za to.",
      [P(2, "", [("!Pazil bi, da ne odvržem smeti v morje, in uporabljal ekološka čistila, ki manj onesnažujejo vodo.", "1 za pomen, 1 za jezik.")])]),
    N(["pomenska_razmerja"],
      "Rešite nalogo o pomenskih razmerjih med besedami oz. besednimi zvezami.",
      [P(1, "Iz prvega odstavka besedila izpišite dve nadpomenki za besedo //delfin//.",
         [("!sesalec; žival (toplokrvna žival)", "Točka za obe.")]),
       P(2, "Določite pomenska razmerja med dvojicami.\n\n…… delfin – velika pliskavka\n…… delfin – kit\n…… velika pliskavka – //Tursiops truncatus//\n\n"
            "1 sopomensko razmerje\n2 protipomensko razmerje\n3 nadpomensko-podpomensko razmerje\n4 podpomensko-nadpomensko razmerje\n5 pripadnost isti besedni družini",
         [("!3; 4; 1", "Delfini spadajo med kite; latinsko ime je sopomenka. 3 pravilne 2 točki, 2 ali 1 pravilna 1 točka.")]),
       ]),
    N(["prevzete"],
      "Prevzete besede v oklepajih nadomestite z domačimi ustreznicami.\n\n//Socialne enote delfinov so dokaj …… (stabilne).\n"
      "Spojine PCB so med najbolj …… (toksičnimi) snovmi.\nHrup je pogost vzrok za težave pri …… (komuniciranju).//",
      [P(2, "", [("!stalne (trdne, stanovitne); strupenimi; sporazumevanju", "3 pravilne 2 točki, 2 ali 1 pravilna 1 točka.")])]),
    N(["slovarji", "naglas"],
      "Preberite slovarski sestavek in rešite nalogo.",
      [P(None, "", slika=slovar(
          "**sesálec** -lca [səsau̯ca in sesau̯ca tudi səsalca in sesalca] m (ȃ)\n1. žival, ki v mladosti sesa: //proučevati sesalce; značilnosti sesalcev//\n"
          "♦ zool. //sesalci// toplokrvne, z dlako pokrite živali, katerih samice imajo mlečne žleze in navadno kotijo žive mladiče, Mammalia /…/\n"
          "2. električni aparat za sesanje prahu: //vključiti sesalec / sesalec za prah//")),
       P(1, "Obkrožite pravilni trditvi o besedi //sesalec//.\n\nA V besedi je naglašen prvi samoglasnik.\nB V zadnjem zlogu v imenovalniku ednine "
            "izgovarjamo polglasnik.\nC Beseda se lahko uporablja v frazemih.\nČ Beseda je večpomenka.",
         [("!B, Č", "sesálec – naglas na drugem zlogu; -ec s polglasnikom; dva pomena. Točka za obe.")]),
       P(1, "Iz slovarskega sestavka izpišite kvalifikator oz. označevalec, ki dokazuje, da se beseda //sesalec// uporablja tudi kot strokovni izraz.",
         [("!zool. (zoologija)", "")]),
       P(2, "Tvorite smiselno poved, v kateri bo beseda //sesalec// uporabljena v drugačnem pomenu kot v izhodiščnem besedilu.",
         [("!S sesalcem sem očistil preprogo v dnevni sobi.", "1 za pomen (aparat), 1 za jezik.")]),
       ]),
    N(["glagol"],
      "Podčrtanima glagoloma določite glagolski vid in jima pripišite vidski par.\n\n//Naše raziskave so prve na svetu __pokazale__, da je posamezne "
      "delfine med seboj mogoče __razločevati__ tudi po obrazu.//",
      [P(None, tabela(["Glagol", "Glagolski vid", "Vidski par"], [["so pokazale", "……", "……"], ["razločevati", "……", "……"]])),
       P(2, "", [("!dovršni – so kazale; nedovršni – razločiti", "4 pravilne 2 točki, 3 ali 2 pravilni 1 točka.")])]),
    N(["pridevnik", "besedotvorje"],
      "Iz danih samostalnikov tvorite ustrezne pridevnike in z njimi dopolnite preglednico.",
      [P(None, tabela(["Samostalnik", "Svojilni pridevnik", "Vrstni pridevnik"], [["človek", "človekov", "……"], ["opica", "……", "opičji"], ["delfin", "……", "……"]])),
       P(2, "", [("!človeški; opičin; delfinov – delfinji (delfinski)", "4 pravilne 2 točki, 3 ali 2 pravilni 1 točka.")])]),
    N(["pridevnik", "nepregibne"],
      "Podčrtani besedi postavite v primernik.\n\n//Danes o teh delfinih vemo že __veliko__.\nNjihovo življenjsko območje je razmeroma __veliko__.//",
      [P(2, "", [("!več; večje", "Prvo je prislov (veliko – več), drugo pridevnik (velik – večji). Po 1 točka.")])]),
    N(["stavcni_cleni"],
      "V vsaki vrstici obkrožite jedro besedne zveze.\n\n//nezmožnost iskanja hrane\nvisoka izpostavljenost spojinam PCB\nčloveku podobne opice//",
      [P(2, "", [("!nezmožnost; izpostavljenost; opice", "Jedro je samostalnik, ki ga drugi deli določajo. 3 pravilne 2 točki, 2 ali 1 pravilna 1 točka.")])]),
    N(["stavcni_cleni"],
      "Podčrtajte stavčne člene.\n\n//Delfine od leta 2002 proučujejo člani društva Morigenos.//",
      [P(2, "", [("!Delfine = predmet; od leta 2002 = prislovno določilo časa; proučujejo = povedek; člani društva Morigenos = osebek",
                  "4 pravilni 2 točki, 3 ali 2 pravilna 1 točka.")])]),
    N(["priredje", "podredje", "pretvorbe", "locila"],
      "Preberite zloženo poved in rešite nalogo.\n\n//Spojine PCB so v Evropi od osemdesetih let 20. stoletja sicer prepovedane, vendar so v morskem okolju še "
      "vedno prisotne v precej visokih koncentracijah.//",
      [P(1, "Določite vrsto priredja v povedi.\n\nA posledično\nB protivno\nC stopnjevalno\nČ vezalno", [("!B", "Vendar – protivni veznik.")]),
       P(2, "Priredno zloženo poved pretvorite v poved z dopustnim odvisnikom.",
         [("!Čeprav so spojine PCB v Evropi od osemdesetih let 20. stoletja prepovedane, so v morskem okolju še vedno prisotne v precej visokih koncentracijah.",
           "1 za pretvorbo, 1 za jezik.")]),
       P(1, "Besedno zvezo //od osemdesetih let// bi lahko napisali tudi s številko. Izberite pravilno možnost.\n\nA od 80. let\nB od 80 let\nC od 80-tih let\nČ od 80 – ih let",
         [("!A", "Vrstilni števnik s piko, brez končnice.")]),
       ]),
    N(["napake", "zacetnica", "locila"],
      "V besedilu odpravite štiri pravopisne napake.\n\n//Društvo Morigenos je leta 2002 začelo vspostavljati prvi fotografski identifikacijski katalog delfinov na "
      "področju Slovenskih in okoliških voda. Katalog vključuje že več kot 150 delfinov ki to območje uporabljajo za svoj življenjski prostor.//",
      [P(2, "", [("!vzpostavljati; slovenskih; vključuje; delfinov, ki", "Brez napak 2 točki, 1 ali 2 napaki 1 točka.")])]),
    N(["odprta", "uradna"],
      "Napišite uradno vabilo.\n\nPredstavljajte si, da ste Miro/Mira Dovnik, predsednik/predsednica ekološkega krožka na Srednji tehniški šoli Koper "
      "(Šmarska cesta 4e, 6000 Koper). V okviru raziskovalnega projekta o življenju v morju ste pripravili razstavo o delfinih ob slovenski obali. "
      "Na otvoritev, ki jo bo spremljal tudi krajši kulturni program, povabite Tilna Genova, predsednika društva Morigenos (Kidričevo nabrežje 4, "
      "6330 Piran). Manjkajoče podatke si izmislite.",
      [P(12, "", ["## Ustreznost besedilni vrsti (5 točk)",
                  ("Naslov sporočevalca in naslovnika, kraj in datum.", "2 točki; podatki na napačnih mestih 0."),
                  ("Poimenovanje besedilne vrste (Vabilo) in spoštljiv nagovor.", "1 točka za obe."),
                  ("Pozdrav in podpis z vlogo sporočevalca.", "1 točka za obe."),
                  ("Izrek vabila v 1. osebi (vabim, vabimo).", "1 točka."),
                  "## Vsebina (3 točke)",
                  ("Kraj in čas (datum, ura).", "1 točka za oba."),
                  ("Dogodek: otvoritev razstave o delfinih ob slovenski obali.", "1 točka."),
                  ("Omemba raziskovalnega projekta in kulturnega programa.", "1 točka za obe."),
                  "## Jezik in slog (4 točke)",
                  ("Jezikovna pravilnost: vsaki 2 napaki −1 točka.", "Do 2 točki."),
                  ("Slog: resnični podatki, spoštljiv nagovor (ne »Spoštovani gospod Tilen!«), brez ponavljanja in zastranitev, objektivnost.",
                   "Do 2 točki; le, če je za vsebino vsaj 2 točki."),
                  ("!Uradno vabilo z glavo, nagovorom, izrekom vabila, podatki o dogodku, pozdravom in podpisom.",
                   "Javno vabilo: 0 za ustreznost; druga vrsta (npr. obvestilo) 0 točk.")])]),
]

PRIMER_TVORBA = """Miro Dovnik
Srednja tehniška šola Koper
Šmarska cesta 4e
6000 Koper
Koper, 1. 2. 2024

Tilen Genov
Društvo Morigenos
Kidričevo nabrežje 4
6330 Piran

**Vabilo**

Spoštovani gospod Genov!
@@
Člani ekološkega krožka naše šole vas vabimo na otvoritev razstave o delfinih ob slovenski obali, ki bo v torek, 13. 2. 2024, ob 16. uri v večnamenskem prostoru Srednje tehniške šole Koper. Razstava je nastala v okviru raziskovalnega projekta o življenju v morju, zato smo jo naslovili Morje – zibelka življenja.

Otvoritveno slovesnost bodo s krajšim kulturnim programom popestrili dijaki recitacijskega krožka.
@@
Veseli bomo, če se nam boste pridružili.

Lep pozdrav

Miro Dovnik,
predsednik ekološkega krožka"""

POLA2 = [
    I("vodena", "Mateja Gomboc: BALADA O DREVESU (odlomek, Ranjena)",
      "Ada je prvi dan v novem razredu. Priljubljena Sofija in Patrik ji povesta, da sta »car in carica« razreda in da bo vse v redu, če se jima "
      "bo podredila in jima služila. Ada se jima posmehne, zato se obrneta stran. Sošolci se hehetajo, Mina je prestrašena. Odtlej Ado "
      "trpinčijo: peresnica polna vode, raztresena torba, prerezana knjiga, razbita očala.",
      "Mateja Gomboc: Balada o drevesu. Dob pri Domžalah: Miš, 2021, str. 130–131",
      ["Opredelite odlomek glede na književno zvrst in ga povzemite.",
       "Razložite problem v odlomku: Čemu Sofija in Patrik nagovorita Ado? Kako se na dogajanje odziva večina sošolcev? Zakaj je Ada razočarana? "
       "Citirajte poved, ki najbolje izraža Adino doživljanje nasilnega vedenja sošolcev.",
       "Povzemite ugotovitve in izrazite svoje mnenje o obnašanju sošolcev v odlomku. Ob primeru iz življenja presodite, ali se mladi ustrezno "
       "odzivajo na medvrstniško nasilje.",
       "Svoje besedilo ustrezno členite, pri pisanju upoštevajte slovnična in pravopisna pravila ter slogovno ustreznost."],
      ["## Uvod: zvrst (2) in povzetek (4)",
       ("Epika: mladinski roman, prvoosebna pripovedovalka, dialog in metafore (drevo, hijene).", ""),
       ("Nova sošolka zavrne podrejanje »carju in carici«, zato jo razred začne trpinčiti.", ""),
       "## Jedro: razlaga (3 × 2) in citat (2)",
       ("Sofija in Patrik: hočeta jo podrediti in si zagotoviti oblast, ki jo imata nad razredom.", "1. vprašanje."),
       ("Sošolci: hehetajo se, sledijo vodjema kot trop hijen; Mina je ustrahovana in molči.", "2. vprašanje."),
       ("Razočaranje: upala je na nov začetek in sprejetost (»Mora biti dobro«), dobila pa je ponižanje in osamljenost.", "3. vprašanje."),
       ("Citat: »Toda črepinje so kljub temu ranile opne srca in se zarezale v deblo drevesa.«", "»Kot trop hijen.« je le delno ustrezen."),
       "## Sklep: povzetek, mnenje, presoja s primerom (po 2)",
       ("Povzetek: nasilje se rodi iz želje po moči in se širi, ker drugi molčijo.", ""),
       ("Mnenje: sošolci, ki se smejejo ali molčijo, so soudeleženi; strah je razumljiv, a ni opravičilo.", ""),
       ("Presoja s primerom: nekateri mladi nasilje prijavijo ali stopijo k žrtvi, mnogi pa iz strahu gledajo stran.", "Primer opišeš."),
       (None, "Vsaj 400 besed, uvod–jedro–sklep v odstavkih.")],
      "Po navodilih RIC: zvrst, povzetek; razlaga namena Sofije in Patrika (podreditev), odziva sošolcev (posmeh, sledenje, strah) in Adinega "
      "razočaranja; citat npr. »Toda črepinje so kljub temu ranile opne srca in se zarezale v deblo drevesa.«; povzetek, mnenje o sošolcih, "
      "presoja s primerom; členitev, jezik.",
      "knjizevnost_druga_polovica"),
    I("samostojna", "Sebastijan Pregelj: V ELVISOVI SOBI (odlomek)",
      "Prvoosebni pripovedovalec, deček, se ob dedovi smrti spominja babičine smrti, po kateri je vse ostalo kot prej, in zadnjega obiska pri dedu, "
      "ki je bil bled, a je zatrjeval, da je zdrav, sorodniki pa ga niso poslušali. Spominja se dedovih zgodb, ki jih je rad poslušal, in sklene, "
      "da jih bo zapisal, da se spomin na deda ne bi izgubil.",
      "Sebastijan Pregelj: V Elvisovi sobi. Novo mesto: Goga, 2019, str. 325–326",
      "Opredelite odlomek glede na književno zvrst in ga povzemite. Izberite problem oziroma prvino odlomka in ga/jo razložite. Razlago utemeljite s "
      "primerom iz odlomka. Povzemite ugotovitve in napišite svoje mnenje o problemu oziroma prvini v odlomku in na splošno. Mnenje utemeljite s "
      "primerom iz lastnih ali tujih izkušenj ali iz kakega drugega književnega besedila. Svoje besedilo ustrezno členite, pri pisanju upoštevajte "
      "pravopisna in slovnična pravila ter slogovno ustreznost. Interpretacijo lahko tudi izvirno naslovite.",
      ["## Uvod: zvrst (2) in povzetek (4)",
       ("Epika (roman), prvoosebni pripovedovalec, spomini in notranji monolog.", ""),
       ("Ob dedovi smrti se deček spominja babice, zadnjega obiska pri dedu in njegovih zgodb ter jih sklene zapisati.", ""),
       "## Jedro: problem (3), razlaga (3), citat (2)",
       ("Problem: sprejemanje odhoda bližnjega (doživljanje smrti).", "Osrednji problem 3 točke; spomini na umrle, starost, odnosi v družini 2."),
       ("Razlaga: po babici je dolgo pričakoval, da se bo pojavila; zdaj obžaluje, da deda nihče ni poslušal; žalost spremeni v odločitev, da ohrani njegove zgodbe.", ""),
       ("Citat: »Veliko časa je minilo, preden sem se privadil, da je ni, in se sprijaznil, da je ne bo.« ali »Zapisati moram vse zgodbe, ki mi jih je povedal …«", ""),
       "## Sklep: povzetek, mnenje, presoja, primer (po 2)",
       ("Povzetek: smrt bližnjega sprejemamo postopoma, spomin pa ga ohranja.", ""),
       ("Mnenje: dečkova odločitev je lepa in zrela; žalovanje potrebuje čas.", ""),
       ("Presoja: z bližnjimi se je treba pogovarjati, dokler so še med nami.", ""),
       ("Primer: opišeš izkušnjo izgube starega starša ali primer iz drugega besedila.", "")],
      "Po navodilih RIC: zvrst, povzetek; osrednji problem sprejemanje odhoda bližnjega oz. doživljanje smrti (2 točki za spomine na umrle, "
      "starost in bolezen, odnose v družini; 1 za pripovedovanje zgodb), razlaga in citat; povzetek, mnenje, presoja s primerom; členitev, jezik.",
      "knjizevnost_druga_polovica"),
]
