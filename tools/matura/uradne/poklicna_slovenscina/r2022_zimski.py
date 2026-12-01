# Slovenščina, poklicna matura, zimski rok 2022 (februar 2023; P223-A101-1-1, P223-A101-1-2). Naloge RIC, rešitve po navodilih
# za ocenjevanje P223-A101-1-3; razlage in načrti interpretacij so naši.
LETO, ROK, DATUM = 2022, "zimski", "ponedeljek, 13. februar 2023"
_R = "https://www.ric.si/mma/"
RIC = {1: _R + "P223-A101-1-1.pdf/2023040412413278/?m=1680604892", 2: _R + "P223-A101-1-2.pdf/2023040412413291/?m=1680604892",
       "ocenjevanje": _R + "P223-A101-1-3.pdf/2023040412413261/?m=1680604892"}

PRILOGA = ("Prostor za radovedne in vedoželjne",
           "Besedilo in fotografija: Mojca Marot, Dnevnik, 12. september 2020",
           "Prirejeno po spletni strani časopisa Dnevnik",
           "Besedilo poroča o odprtju Tehnoparka v Celju, največjega znanstveno-zabavnega parka v Sloveniji (53 točk v nekdanji blagovnici, "
           "4000 m²). Opiše Newtonovo nihalo, planetarij, sobo z optičnimi iluzijami, ogromen klavir za igranje z nogami, model telesa in mizo "
           "za seciranje, simulator letenja nad Celjem in virtualno kolesarjenje; navaja izjave obiskovalcev in župana Bojana Šrota, vrednost "
           "naložbe (dobrih šest milijonov evrov, od tega 2,9 milijona iz evropskega sklada) in pomoč belgijskega znanstvenika Erica Jacquemyna. "
           "Ob besedilu sta dve fotografiji iz parka.")

POLA1 = [
    N(["razclemba", "sporazumevanje"],
      "Odgovorite na vprašanja o dejavnikih sporočanja.\n\nKdo je napisal besedilo?\nKje in kdaj je bilo objavljeno?\nKaj je avtorico spodbudilo, da ga je napisala?",
      [P(2, "", [("!Mojca Marot; na spletni strani časopisa Dnevnik, 12. 9. 2020; odprtje Tehnoparka v Celju", "4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")])]),
    N(["razclemba", "publicisticna"],
      "V vsaki vrstici podčrtajte ustrezno trditev.\n\nIzhodiščno besedilo je\n– enogovorno / dvogovorno.\n– zasebno / javno.\n"
      "– publicistično / strokovno / praktičnosporazumevalno.\n– zagotavljalno / izvršilno / prikazovalno.",
      [P(2, "", [("!enogovorno; javno; publicistično; prikazovalno", "4 pravilne 2 točki, 3 ali 2 pravilni 1 točka.")])]),
    N(["razclemba"],
      "S križcem (X) označite dve povedi, v katerih se avtorica besedila razodeva.\n\n"
      "…… V središču Celja je vrata odprl Tehnopark, največji znanstveno-zabavni park v Sloveniji.\n"
      "…… Številni obiskovalci se bodo zagotovo dlje časa zadržali v planetariju in sobi z optičnimi iluzijami.\n"
      "…… Kdor pa si želi ogledati Celje, lahko na simulatorju letenja z jadralnim zmajem poleti nad mestom.\n"
      "…… Dogodivščin je toliko, da jih je kar težko našteti in opisati.\n…… Okoli 2,9 milijona so pridobili iz Evropskega sklada za regionalni razvoj.",
      [P(2, "", [("!Številni obiskovalci se bodo zagotovo …; Dogodivščin je toliko, da jih je kar težko našteti in opisati.",
                  "Domneva (zagotovo) in vrednotenje. Po 1 točka; več kot dve oznaki 0 točk.")])]),
    N(["razclemba"],
      "Kako sta fotografiji povezani s temo besedila?",
      [P(1, "", [("!Prikazujeta dogajanje na dveh od 53 točk v Tehnoparku.", "")])]),
    N(["razclemba"],
      "Obkrožite DA, če je trditev v skladu z izhodiščnim besedilom, ali NE, če ni.\n\n– Tehnopark so uredili v prostorih nekdanje trgovine. DA / NE\n"
      "– Obiskovalci se v njem lahko poučijo tudi o varstvu okolja. DA / NE\n– V Tehnoparku imajo poseben prostor za opazovanje vesolja. DA / NE\n"
      "– Obisk v Tehnoparku je omejen na dve uri. DA / NE\n– Nekaj denarja za ureditev Tehnoparka so pridobili s prostovoljnimi prispevki. DA / NE\n"
      "– Nadejajo se, da bo park popestril dogajanje v središču mesta. DA / NE",
      [P(3, "", [("!DA, DA, DA, NE, NE, DA", "Blagovnica T; ekologija; planetarij; denar iz sklada, od države in občine. "
                                              "6 pravilnih 3 točke, 5 ali 4 pravilne 2 točki, 3 ali 2 pravilni 1 točka.")])]),
    N(["razclemba"],
      "V smiselno povezanih povedih napišite, čemu so v Celju odprli Tehnopark, komu je namenjen in zakaj so ustvarjalci parka za pomoč zaprosili "
      "belgijskega znanstvenika.",
      [P(4, "", [("!Tehnopark so odprli, da bi obiskovalci na zabaven način spoznavali naravo, vesolje in tehniko ter da bi se mladi pogosteje "
                  "odločali za naravoslovne poklice. Namenjen je vsem radovednim. Belgijskega znanstvenika so prosili za nasvete, ker odlično pozna "
                  "tehnološke parke po svetu.", "1 namen, 1 komu, 1 zakaj znanstvenik, 1 jezik.")])]),
    N(["razclemba"],
      "Naštejte štiri točke oz. postaje v Tehnoparku, ki jih obiskovalci lahko obiščejo, in napišite, kaj lahko tam počnejo.",
      [P(None, tabela(["Točka/postaja", "Dejavnost na postaji"], [["……", "……"], ["……", "……"], ["……", "……"], ["……", "……"]])),
       P(4, "", [("!Newtonovo nihalo – spoznavanje dveh fizikalnih zakonov; planetarij – spoznavanje vesolja; ogromni klavir – igranje z nogami; "
                  "simulator letenja – virtualni let nad Celjem", "Tudi model telesa, miza za seciranje, optične iluzije, virtualno kolesarjenje. Po 1 točka za par.")])]),
    N(["razclemba"],
      "Česa iz izhodiščnega besedila o Tehnoparku ne izvemo? Obkrožite ustrezni črki.\n\nIz izhodiščnega besedila ne izvemo,\nA v katerem delu Celja je Tehnopark.\n"
      "B koliko morajo obiskovalci plačati za vstopnico.\nC katere znanstvene vsebine so predstavljene.\nČ koliko je stala ureditev parka.\nD kdaj je Tehnopark odprt za obiskovalce.",
      [P(1, "", [("!B, D", "Točka za obe.")])]),
    N(["podredje"],
      "Dopolnite povedi tako, da na črte dopišete ustrezne odvisne stavke, ki bodo v skladu z vsebino izhodiščnega besedila.\n\n"
      "//V Newtonovem nihalu se zadnja krogla v verigi mirujočih premakne, …… .// (Pod katerim pogojem?)\n"
      "//Obiskovalci o Tehnoparku menijo, …… .// (Kaj?)\n//……, je nekaj besed spregovoril tudi župan.// (Kdaj?)",
      [P(3, "", [("!če prvo kroglo zanihamo; da je v njem zabavno in poučno; Ko so odprli Tehnopark", "Pogojni, predmetni, časovni odvisnik. Po 1 točka.")])]),
    N(["razclemba"],
      "S Tehnoparkom želijo ljudi navdušiti za naravoslovje in tehniko. Ali se strinjate, da bi se mladi morali pogosteje odločati za "
      "izobraževanje v tovrstnih programih? Svoje mnenje utemeljite v povedi/povedih.",
      [P(2, "", [("!Strinjam se, saj tovrstnih poklicev primanjkuje in imajo mladi z njimi več možnosti za zaposlitev.", "1 za utemeljeno mnenje, 1 za jezik.")])]),
    N(["prevzete"],
      "Prevzete besede iz izhodiščnega besedila povežite z domačo sopomenko.\n\n…… garancija\n…… astronomija\n…… iluzija\n…… seciranje\n\n"
      "1 prerokovanje\n2 jamstvo\n3 zvezdoslovje\n4 naložba\n5 razteleševanje\n6 čarovništvo\n7 utvara",
      [P(2, "", [("!2; 3; 7; 5", "4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")])]),
    N(["slovarji", "pomen"],
      "Preberite slovarski sestavek in rešite nalogo.",
      [P(None, "", slika=slovar(
          "**virtuálen** -lna -o prid. (ȃ)\n1. ki je, deluje, poteka v računalniškem okolju ali na internetu in posnema resničnost: //virtualni "
          "ogled; virtualni prostor; virtualni sprehod po galeriji, muzeju// /…/ //virtualna realnost// navidezna resničnost /…/\n"
          "2. knjiž. mogoč, potencialen: //videti v drevescu virtualno drevo// /…/\n♦ fiz. //virtualni premik// namišljeni majhen premik iz ravnovesne "
          "lege /…/; //virtualna slika// navidezna slika /…/")),
       P(1, "Iz katerega jezikovnega priročnika je slovarski sestavek?\n\nA Slovarja tujk.\nB Slovenskega pravopisa.\nC Slovenskega etimološkega slovarja.\n"
            "Č Slovarja slovenskega knjižnega jezika.", [("!Č", "")]),
       P(2, "Obkrožite DA, če je trditev pravilna, ali NE, če ni.\n\nBeseda virtualen\n– spada med pregibne besedne vrste. DA / NE\n"
            "– je naglašena na zadnjem zlogu. DA / NE\n– ima s črko e zapisan polglasnik. DA / NE\n– se lahko uporablja v strokovnih izrazih. DA / NE",
         [("!DA, NE, DA, DA", "virtuálen – naglas na predzadnjem zlogu; virtualna (e izpade = polglasnik); fiz. 4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")]),
       P(1, "Kaj pomeni, da lahko Celje prekolesarimo virtualno? Pri odgovoru si pomagajte s slovarskim sestavkom.",
         [("!Da kolesarimo navidezno, v računalniškem okolju, ki posnema resničnost.", "")]),
       ]),
    N(["samostalnik"],
      "Preberite poved in rešite nalogo.\n\n//Človeške organe, kot so srce, __pljuča__ in __jetra__, lahko obiskovalci spoznavajo tako, da jih jemljejo iz modela telesa.//",
      [P(1, "Podčrtajte pravilno rešitev.\n\nPodčrtana samostalnika sta edninska / množinska.", [("!množinska", "Imata le množinske oblike.")]),
       P(3, "Tvorite poljubni povedi, v katerih boste podčrtani samostalnik uporabili v zahtevanem sklonu.\n\n– pljuča v mestniku\n– jetra v orodniku",
         [("!V šoli smo se učili o pljučih. Pripravila sem omako z jetri.", "Po 1 točka za pravilen sklon, 1 za jezik obeh.")]),
       ]),
    N(["naglas", "pridevnik"],
      "Rešite nalogo o mestu naglasa in vrsti pridevnikov.",
      [P(1, "V besedah //mali// in //veliki// (//mali in veliki učenjaki//) obkrožite naglašena samoglasnika.", [("!máli; véliki", "Naglas na prvem zlogu. Točka za obe.")]),
       P(1, "Pridevnika v besedni zvezi //mali in veliki učenjaki// sta\nA lastnostna.\nB vrstna.\nC svojilna.",
         [("!B", "Določena oblika (mali, ne mal) – katere vrste učenjaki.")]),
       ]),
    N(["napake", "pridevnik"],
      "Podčrtajte pravilno možnost ob poševnicah.\n\n//Na istem / enakem mestu lahko obiskovalci spoznavajo naravoslovne pojave in tudi lokalne zanimivosti. Starši po "
      "dveh urah obiska komaj prepričajo njihove / svoje otroke, da bi odšli domov. Eric Jacquemyn, kateri / ki je Celjanom pomagal z nasveti, bi bil "
      "zagotovo vesel številnih obiskovalcev.//",
      [P(2, "", [("!istem; svoje; ki", "Isti = ta sam; svojilni zaimek se nanaša na osebek; ki za osebe. 3 pravilne 2 točki, 2 pravilni 1 točka.")])]),
    N(["stavcni_cleni", "pridevnik"],
      "Leve prilastke v besednih zvezah pretvorite v desne in obratno.",
      [P(None, tabela(["Besedne zveze z levim prilastkom", "Besedne zveze z desnim prilastkom"],
                      [["belgijski znanstvenik", "……"], ["celjske ulice", "……"], ["……", "miza za seciranje"]])),
       P(2, "", [("!znanstvenik iz Belgije; ulice v Celju; secirna miza", "3 pravilne 2 točki, 2 pravilni 1 točka.")])]),
    N(["stavcni_cleni"],
      "Podčrtajte stavčne člene.\n\n//V središču Celja je vrata odprl največji znanstveno-zabavni park v Sloveniji.//",
      [P(2, "", [("!V središču Celja = prislovno določilo kraja; je odprl = povedek; vrata = predmet; največji znanstveno-zabavni park v Sloveniji = osebek",
                  "4 pravilni 2 točki, 3 ali 2 pravilna 1 točka.")])]),
    N(["priredje", "podredje"],
      "Povedi povežite v večstavčni. V prvi povedi naj dopolnjevalni stavek izraža posledico, v drugi pa vzrok.\n\n"
      "//V parku ni nikoli dolgočasno. Obiskovalci tam preživijo več ur.//",
      [P(3, "", [("!V parku ni nikoli dolgočasno, zato obiskovalci tam preživijo več ur. Obiskovalci v parku preživijo več ur, ker tam ni nikoli dolgočasno.",
                  "Posledično priredje (zato) in vzročni odvisnik (ker). Po 1 točka, 1 za jezik.")])]),
    N(["locila"],
      "Dopolnite povedi.\n\n//V besedni zvezi znanstveno-zabavni park je uporabljeno ločilo, ki se imenuje …… . Namesto tega ločila bi lahko uporabili priredni veznik …… .//",
      [P(2, "", [("!vezaj; in", "Po 1 točka.")])]),
    N(["locila", "napake"],
      "Pravopisno uredite poved, v kateri sta dve napaki.\n\n//V Celju so Tehnopark uredili v prostoru velikem 4000. kvadratnih metrov.//",
      [P(1, "", [("!V Celju so Tehnopark uredili v prostoru, velikem 4000 kvadratnih metrov.", "Vejica pred polstavkom; glavni števnik brez pike.")])]),
    N(["odprta", "uradna"],
      "Napišite uradno prijavo.\n\nZamislite si, da ste Julijan/Julija Šmit (Opekarniška ulica 6, 3202 Ljubečna), dijak/dijakinja 4. letnika Ekonomske "
      "šole Celje, ki želi med poletnimi počitnicami zaslužiti nekaj denarja. Na spletni strani Tehnoparka ste prebrali razpis za počitniško delo. "
      "Prijavite se nanj.\n\nRazpis: POMOČNIK VODNIKA V TEHNOPARKU, m/ž (Gubčeva ulica 1, 3000 Celje), 6,00 €/h neto. Iščemo komunikativnega, "
      "prilagodljivega in zanesljivega dijaka zaključnega letnika za pomoč vodniku v času poletnih počitnic. Zaželeno aktivno znanje vsaj enega "
      "tujega jezika. Trajanje: 1 mesec; delovnik izmensko, od srede do nedelje. Prijave z dokazili pošljite do 5. junija na zgornji naslov.",
      [P(12, "", ["## Zgradba (4 točke)",
                  ("Naslov sporočevalca in naslovnika, kraj in datum.", "2 točki."),
                  ("Poimenovanje besedilne vrste s temo (Prijava na razpis …) in nagovor.", "1 točka za obe."),
                  ("Pozdrav in podpis.", "1 točka za obe."),
                  "## Vsebina (4 točke)",
                  ("Izrek prijave v 1. osebi in delovno mesto.", "1 točka."),
                  ("Predstavitev: status, lastnosti, znanja, zanimanje, izkušnje.", "3 navedbe 2 točki, 2 navedbi 1 točka."),
                  ("Priloga (npr. potrdilo o šolanju).", "1 točka."),
                  "## Jezik in slog (4 točke)",
                  ("Jezikovna pravilnost: vsake 3 napake −1 točka.", "Do 2 točki."),
                  ("Slog: resnični podatki, spoštljiv nagovor (ne »Spoštovani Tehnopark!«), brez ponavljanja in zastranitev.",
                   "Do 2 točki; le, če je za vsebino vsaj 2 točki."),
                  ("!Uradna prijava z glavo, zadevo, izrekom prijave, predstavitvijo, pozdravom, podpisom in prilogo.",
                   "Prošnja: brez točk za poimenovanje in izrek; druga vrsta 0 točk.")])]),
]

PRIMER_TVORBA = """Julija Šmit
Opekarniška ulica 6
3202 Ljubečna
Ljubečna, 1. 6. 2023

Tehnopark
Gubčeva ulica 1
3000 Celje

**Prijava na razpis za počitniško delo**

Spoštovani!
@@
Prijavljam se na razpisano počitniško delo pomočnika vodnika v Tehnoparku, ki je bilo objavljeno na spletni strani www.tehnopark.si.

Letos bom zaključila izobraževanje na Ekonomski šoli Celje, smer ekonomski tehnik. Med lanskimi počitnicami sem delala kot natakarica v kavarni v domačem kraju. Aktivno obvladam angleščino, pasivno pa nemščino.

Prepričana sem, da sem primerna kandidatka, saj me naravoslovje zelo zanima. Sem komunikativna, odgovorna in prilagodljiva, delo od srede do nedelje pa mi ustreza.
@@
Upam, da me boste povabili na razgovor, in vas lepo pozdravljam.

Julija Šmit

Priloga:
– potrdilo o šolanju"""

POLA2 = [
    I("vodena", "Snežana Brumec: EDEN IZMED NAS (odlomek, Med nebom in zemljo)",
      "Pilot Knap ob slivovki prijateljem pove, da se boji, da ne bo mogel preživljati premožne Bele, ki je vajena razkošja. Kalšek ga "
      "spodbuja, naj jo zasnubi, Vera pa mu svetuje, naj si poišče sebi primerno dekle. Naslednje dni se Knap z Belo sprehaja po promenadi: "
      "ona sanja o njegovi slavi in junaštvu, on pa o tem, da bi jo odnesel stran od sveta. Ko jo nekoč poljubi, se mu iztrga in odide.",
      "Snežana Brumec: Eden izmed nas. Ljubljana: Beletrina, 2020, str. 40–41",
      ["Opredelite odlomek glede na književno zvrst in ga povzemite.",
       "Razložite različna pogleda Knapovih prijateljev na ljubezensko zvezo med pilotom in Belo. Zakaj je Knap zaskrbljen? V čem se njegovo "
       "razmišljanje o prihodnosti razlikuje od Belinega? Citirajte poved, ki izraža Knapov pogled na prihodnost.",
       "Povzemite ugotovitve in izrazite svoje mnenje o Belinih pričakovanjih. Ob primeru iz življenja presodite, kako lahko posameznik uresniči "
       "svoje načrte in pričakovanja.",
       "Svoje besedilo ustrezno členite, pri pisanju upoštevajte slovnična in pravopisna pravila ter slogovno ustreznost."],
      ["## Uvod: zvrst (2) in povzetek (4)",
       ("Epika: roman, pripovedovalec v 3. osebi, dialog in notranji pogled v Knapa.", ""),
       ("Knap prijateljem zaupa dvome o zvezi z Belo; ob srečanjih ona sanja o njegovi slavi, on o samoti z njo.", ""),
       "## Jedro: razlaga (3 × 2) in citat (2)",
       ("Prijatelja: Kalšek verjame, da bo Knap kot oficir dovolj dober; Vera meni, da sta si preveč različna.", "1. vprašanje."),
       ("Skrb: razlika v premoženju in navadah; boji se, da je ne bo mogel preživljati.", "2. vprašanje."),
       ("Razlika: Bela si želi slave in družbe, Knap mirnega skupnega življenja daleč od pogledov.", "3. vprašanje."),
       ("Citat: »Knap se je ob pogledu nanjo izgubljal v sanjarjenju, kako jo bo vzel v naročje, jo odnesel iz vrvečega sveta na poljano, kjer bi bila sama …«",
        "»Ponesel bi jo tja, kjer je on gospodar …« je le delno ustrezen."),
       "## Sklep: povzetek, mnenje, presoja s primerom (po 2)",
       ("Povzetek: zaljubljenca si prihodnost predstavljata povsem različno.", ""),
       ("Mnenje: Bela ljubi bolj podobo slavnega pilota kot Knapa; njena pričakovanja so nerealna.", ""),
       ("Presoja s primerom: načrte uresničimo z vztrajnostjo in realnimi cilji, ne s sanjarjenjem.", "Primer opišeš."),
       (None, "Vsaj 400 besed, uvod–jedro–sklep v odstavkih.")],
      "Po navodilih RIC: zvrst, povzetek; razlaga pogledov prijateljev (Kalšek, Vera), Knapove skrbi in razlike med njegovimi in Belinimi "
      "predstavami; citat »Knap se je ob pogledu nanjo izgubljal v sanjarjenju, kako jo bo vzel v naročje …«; povzetek, mnenje o Belinih "
      "pričakovanjih, presoja s primerom; členitev, jezik.",
      "knjizevnost_druga_polovica"),
    I("samostojna", "Vinko Möderndorfer: NAVODILA ZA SREČO (odlomek)",
      "Ostareli pisatelj začne na glas govoriti vse, kar si misli: blagajničarko imenuje grdo, hčerko butasto, dolgoletnega prijatelja pisatelja "
      "netalentiranega, zato ta prekine stike. Zdravnik govori o demenci, a pripovedovalec razkrije, da se je pesnik za to sprva zavestno odločil, "
      "ker je vse življenje skrival, kaj misli.",
      "Vinko Möderndorfer: Navodila za srečo. V: Razglednica. Ljubljana: Cankarjeva založba, 2018, str. 180–182",
      "Opredelite odlomek glede na književno zvrst in ga povzemite. Izberite problem oziroma prvino odlomka in ga/jo razložite. Razlago utemeljite s "
      "primerom iz odlomka. Povzemite ugotovitve in napišite svoje mnenje o problemu oziroma prvini v odlomku in na splošno. Mnenje utemeljite s "
      "primerom iz lastnih ali tujih izkušenj ali iz kakega drugega književnega besedila. Svoje besedilo ustrezno členite, pri pisanju upoštevajte "
      "pravopisna in slovnična pravila ter slogovno ustreznost. Interpretacijo lahko tudi izvirno naslovite.",
      ["## Uvod: zvrst (2) in povzetek (4)",
       ("Epika: kratka zgodba, pripovedovalec v 3. osebi, premi govor brez narekovajev.", ""),
       ("Starejši pisatelj vsem v obraz pove, kaj si misli, in s tem prizadene hčer in prijatelja; odločil se je, da ne bo več skrival misli.", ""),
       "## Jedro: problem (3), razlaga (3), citat (2)",
       ("Problem: meje človekove svobode (govora).", "Osrednji problem 3 točke; popolna odkritost, žaljivo govorjenje 2; protest proti zlaganosti 1."),
       ("Razlaga: pravica, da povemo, kar mislimo, se konča tam, kjer začnemo prizadevati druge; odkritost brez obzirnosti postane žalitev.", ""),
       ("Citat: »Kaj me gledaš, tepec, petdeset let že pišeš, pa še zdaj ne znaš postavljati vejic.« ali »Misli, da je lepa, pa ni čisto nič lepa.«", ""),
       "## Sklep: povzetek, mnenje, presoja, primer (po 2)",
       ("Povzetek: popolna svoboda govora pisatelja osami.", ""),
       ("Mnenje: razumem njegov upor proti hinavščini, a žaljenje ni pot.", ""),
       ("Presoja: svoboda izražanja je vrednota, vendar jo omejujejo dostojanstvo in pravice drugih (sovražni govor).", ""),
       ("Primer: opišeš žaljiv komentar na družbenih omrežjih in posledice.", "")],
      "Po navodilih RIC: zvrst, povzetek; osrednji problem meje človekove svobode (2 točki za popolno odkritost, žaljivo govorjenje, nespoštljivo "
      "komunikacijo; 1 za protest proti zlaganosti), razlaga in citat; povzetek, mnenje, presoja s primerom; členitev, jezik.",
      "knjizevnost_druga_polovica"),
]
