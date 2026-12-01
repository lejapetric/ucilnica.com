# Slovenščina, poklicna matura, spomladanski rok 2024 (P241-A101-1-1, P241-A101-1-2). Naloge RIC, rešitve po navodilih
# za ocenjevanje P241-A101-1-3; razlage in načrti interpretacij so naši.
LETO, ROK, DATUM = 2024, "spomladanski", "sreda, 29. maj 2024"
_R = "https://www.ric.si/mma/"
RIC = {1: _R + "P241-A101-1-1.pdf/2024100320272115/?m=1727980041", 2: _R + "P241-A101-1-2.pdf/2024100320272165/?m=1727980041",
       "ocenjevanje": _R + "P241-A101-1-3.pdf/2024100320272200/?m=1727980042"}

PRILOGA = ("Perkmandeljc, jamski škrat",
           "S. G., 31. december 2021",
           "Prirejeno po spletnem portalu zon.si, rubrika Od rudnikov do tehnologije",
           "Besedilo predstavi perkmandeljca, škrata iz zasavskih rudniških rovov: izvor imena (nem. Berg in Mann, 'gorski mož'), videz, "
           "njegovo nagajanje in pomoč rudarjem, upodobitev v slikanici ilustratorja Jožeta Ovnika (1997), pričevanje kustosa Bogdana Šteha, "
           "računalniško igro dijakov, pecivo »perkmandlčki« ter (pod mednaslovoma Igra, pecivo, društvo … in Skrivnostni škrat še živi v jami) "
           "videospot skupine Orlek z animacijo Dušana Kastelica. Ob besedilu sta Ovnikova upodobitev in zajem zaslona iz videospota.")

POLA1 = [
    N(["razclemba", "publicisticna"],
      "Preberite trditve o izhodiščnem besedilu in obkrožite črke pred tremi pravilnimi.\n\nA Besedilo je bilo objavljeno na spletu.\n"
      "B Namenjeno je predvsem tistim, ki jih zanimata zasavska tradicija in kultura.\nC Besedilo je znanstveno.\nČ Besedilo je dvogovorno.\n"
      "D Avtor v besedilu predstavlja del rudarske dediščine.\nE Sliki sta edini nebesedni prvini v besedilu.",
      [P(2, "", [("!A, B, D", "Besedilo je publicistično in enogovorno; nebesedne prvine so tudi mednaslovi in poudarki. 3 pravilne 2 točki, 2 pravilni 1 točka; več kot tri 0 točk.")])]),
    N(["publicisticna", "povezanost"],
      "V kateri rubriki je bilo besedilo objavljeno? V povedi/povedih pojasnite, kako je naslov rubrike povezan s temo izhodiščnega besedila.\n\n"
      "(Rubrike na vrhu spletne strani: Aktualno, Intervju, Kronika, 1+1=2, Šport, Doživetja, Od rudnikov do tehnologije.)",
      [P(3, "", [("!Od rudnikov do tehnologije. Perkmandeljc izvira iz rudniškega izročila, danes pa živi tudi v videospotu in računalniški igri.",
                  "1 za rubriko, 1 za pojasnilo, 1 za jezik.")])]),
    N(["razclemba", "povezanost"],
      "Katero vlogo imajo posamezni deli izhodiščnega besedila?\n\n…… naslov\n…… uvodni odstavek\n…… mednaslov\n\n1 napoved teme\n2 napoved podteme\n"
      "3 povzetek besedila\n4 natančnejša predstavitev teme\n5 izražanje avtorjevega mnenja",
      [P(2, "", [("!1; 4; 2", "3 pravilne 2 točki, 2 pravilni 1 točka.")])]),
    N(["razclemba", "povezanost"],
      "Rešite nalogo o mednaslovih.",
      [P(2, "Štirje odstavki med uvodnim in šestim niso naslovljeni. Možne mednaslove uredite po vrstnem redu tako, kot bi si smiselno sledili v "
            "besedilu. Na črtice napišite številke 1–4.\n\n…… Izvor škratovega imena\n…… Resnična ali izmišljena bitja?\n…… Dobri, a poredni škratje\n"
            "…… Slikanica o skrivnostnem škratu",
         [("!1; 4; 2; 3", "Ime, nagajanje in pomoč, Ovnikova slikanica, vera rudarjev. 4 pravilne 2 točki, 3 ali 2 pravilni 1 točka.")]),
       P(1, "Zadnji odstavek (//Perkmandeljc je od prvih pripovedi …//) naslovite sami.",
         [("!Perkmandeljc – ikona rudarskih mest (Simbol rudarstva)", "")]),
       ]),
    N(["razclemba"],
      "Na črti napišite, s katero od podtem je povezana posamezna slika (Ovnikova upodobitev in zajem zaslona iz videospota).",
      [P(2, "", [("!Prva: z Ovnikovo slikanico o perkmandeljcu. Druga: z videospotom pesmi Perkmandeljc skupine Orlek.",
                  "Prepis napisa pod sliko ni dovolj. Po 1 točka.")])]),
    N(["razclemba"],
      "Katere podatke o perkmandeljcu najdemo v izhodiščnem besedilu? Obkrožite tri ustrezne črke.\n\nIz izhodiščnega besedila izvemo,\n"
      "A kaj naj bi počel v rudniških rovih.\nB kdo mu je nadel ime.\nC od kdaj ga zasavski rudarji poznajo.\nČ kaj je pomenil rudarjem.\n"
      "D kdo ga je prvi upodobil.\nE kdo je napisal pesem o njem.",
      [P(2, "", [("!A, C, Č", "Odkar so začeli kopati; pomočnik in nadloga. 3 pravilne 2 točki, 2 pravilni 1 točka; več kot tri 0 točk.")])]),
    N(["razclemba"],
      "V kateri povedi se avtor besedila razodeva?\n\nA Škratovo ime izhaja iz popačenk nemških besed Berg, ki pomeni 'gora', in Mann, ki pomeni 'moški'.\n"
      "B V predstavah ljudi je zaživel kot možicelj z dolgo brado, velikimi, izbočenimi rdečimi očmi in zeleno svetilko v roki.\n"
      "C Tudi rudarji so bili prepričani, da ti škratje niso le plod domišljije.\nČ Perkmandeljc je del rudarske tradicije in zasavske kulture.\n"
      "D Zgodbe o teh zanimivih jamskih škratih tudi pripadniki sodobnih generacij vpijajo s široko odprtimi očmi.",
      [P(1, "", [("!D", "Vrednotenje (zanimivih) in ekspresivna slika (s široko odprtimi očmi).")])]),
    N(["razclemba"],
      "Obkrožite DA, če je trditev o perkmandeljcu v skladu z izhodiščnim besedilom, ali NE, če ni.\n\n"
      "– Perkmandeljca poznajo v več rudarskih mestih. DA / NE\n– Čeprav je bil včasih nadležen, so ga rudarji spoštovali. DA / NE\n"
      "– Njegovo ime izvorno pomeni »jamski škrat«. DA / NE\n– Z njim so nekoč v Zasavju strašili otroke. DA / NE\n"
      "– Pred nesrečami v jamah so ga rudarji pogosto videvali. DA / NE\n– Skupina Orlek ga je ponovno obudila, ko je bil že pozabljen. DA / NE",
      [P(3, "", [("!DA, DA, NE, DA, NE, NE", "Ime pomeni 'gorski mož'; nihče ga ni videl; nikoli ni bil pozabljen. "
                                              "6 pravilnih 3 točke, 5 ali 4 pravilne 2 točki, 3 ali 2 pravilni 1 točka.")])]),
    N(["razclemba"],
      "Kako so s perkmandeljcem povezane osebe, ki so omenjene v izhodiščnem besedilu? Dopolnite povedi.\n\n"
      "//Dušan Kastelic …… .\nMarija Juraja …… .\nJože Ovnik …… .\nBogdan Šteh …… .//",
      [P(2, "", [("!mu je v videospotu nadel animirano obleko; peče pecivo »perkmandlčki«; je izdal slikanico o njem (ga je ilustriral); "
                  "je kustos rudarskega muzeja, ki pripoveduje o perkmandeljcih",
                  "Samo »animator« ali »ilustrator« ni dovolj. 4 pravilne 2 točki, 3 ali 2 pravilni 1 točka.")])]),
    N(["razclemba"],
      "V Zasavju na različne načine ohranjajo spomin na rudarsko dediščino. Ali menite, da je za mlade pomembno poznavanje dediščine domačega "
      "kraja? Odgovorite v povedi/povedih in svoje mnenje utemeljite.",
      [P(2, "", [("!Npr. Zdi se mi zelo pomembno, saj nam povezava s preteklostjo daje občutek pripadnosti in pove, kdo smo.",
                  "1 za utemeljeno mnenje, 1 za jezik.")])]),
    N(["razclemba", "pomen"],
      "V besedilu je avtor o perkmandeljcu napisal, da je //znamenit, a še vedno skrivnosten//. V povedi/povedih razložite, zakaj ga je tako označil.",
      [P(2, "", [("!Znamenit je, ker zanj ve veliko ljudi (ikona rudarskih mest), skrivnosten pa, ker ga ni še nihče videl in o njem govorijo le zgodbe.",
                  "1 za pomen, 1 za jezik.")])]),
    N(["povezanost", "pomenska_razmerja"],
      "Da ne bi ponavljal imena //perkmandeljc//, avtor zanj v besedilu uporabi različne besedne zveze. Napišite štiri izmed njih.",
      [P(2, "", [("!skrivnostni škrat; rudniški škrat; poredni škrat; najbolj znani pravljični lik Zasavja (jamski škrat)",
                  "4 pravilne 2 točki, 3 ali 2 pravilni 1 točka.")])]),
    N(["slovarji", "pomen"],
      "Preberite slovarski sestavek in rešite nalogo.",
      [P(None, "", slika=slovar(
          "**ikóna** -e ž (ọ̑)\n1. v vzhodni cerkvi nabožna, sveta podoba: //pred ikonami so gorele sveče; okajena, stara, zlata ikona// /…/\n"
          "2. s prilastkom predstavnik določenega področja popularne kulture, ki je širše znan in visoko cenjen: //modna ikona; ameriške pop ikone; "
          "velja za ikono slovenskega športa//\n3. rač. grafični lik, sličica na zaslonu (elektronske) naprave, s katero se požene program, izvede "
          "določena funkcija, nastavitev, izbira: //klikniti ikono// /…/")),
       P(1, "Iz katerega jezikovnega priročnika je slovarski sestavek?", [("!Iz Slovarja slovenskega knjižnega jezika (SSKJ).", "")]),
       P(1, "V katerem slovarskem pomenu je rabljena beseda //ikona// v zadnjem odstavku izhodiščnega besedila?",
         [("!V drugem (predstavnik popularne kulture, ki je širše znan in cenjen).", "")]),
       P(2, "Obkrožite DA, če je trditev pravilna, ali NE, če ni.\n\n– Beseda //ikona// je naglašena na drugem zlogu. DA / NE\n"
            "– Beseda //ikona// spada med pregibne besedne vrste. DA / NE\n– Oznaka //-e// pomeni obliko besede ikona v množini. DA / NE\n"
            "– Beseda //ikona// se lahko uporablja v frazemih. DA / NE",
         [("!DA, DA, NE, NE", "-e je končnica rodilnika ednine; znaka ● za frazeme v sestavku ni. 4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")]),
       ]),
    N(["pomenska_razmerja", "besedotvorje"],
      "Določite pomenska razmerja med besedami oz. besednimi zvezami.\n\n…… škrat – perkmandeljc\n…… rudniški škrat – perkmandeljc\n"
      "…… rudniški – rudnik – rudar\n…… rudar – knap\n\n1 sopomensko razmerje\n2 protipomensko razmerje\n3 nadpomensko-podpomensko razmerje\n"
      "4 podpomensko-nadpomensko razmerje\n5 pripadnost isti besedni družini",
      [P(2, "", [("!3; 1; 5; 1", "4 pravilne 2 točki, 3 ali 2 pravilni 1 točka.")])]),
    N(["funkcijske", "pomen"],
      "Podčrtana slogovno zaznamovana izraza nadomestite z nezaznamovano besedo ali besedno zvezo.\n\n"
      "//V Zasavju ga poznajo, odkar so tam v globinah zemlje začeli __vihteti krampe in lopate__.//\n"
      "//Tega porednega škrata je v svoje ime __vtkalo__ tudi Rudarsko muzejsko in etnološko društvo Perkmandeljc Trbovlje.//",
      [P(2, "", [("!kopati (delati, rudariti); vključilo (dodalo)", "Po 1 točka.")])]),
    N(["pridevnik", "besedotvorje"],
      "Iz naslednjih samostalnikov tvorite svojilne pridevnike in z njimi dopolnite besedne zveze.\n\n"
      "//perkmandeljc → …… vragolije\nrudar → …… malica\noče → …… zgodbe//",
      [P(2, "", [("!perkmandeljčeve; rudarjeva; očetove", "Pripona -ev/-ov, za c, č, j -ev. 3 pravilne 2 točki, 2 pravilni 1 točka.")])]),
    N(["glagol"],
      "Preberite poved in rešite nalogo.\n\n//Perkmandeljc je skrivnostni škrat, ki __naj bi živel__ v rudniških rovih.//",
      [P(1, "V katerem naklonu je glagol v podčrtani besedni zvezi?", [("!v pogojnem naklonu", "")]),
       P(1, "Kaj je avtor s podčrtano besedno zvezo izrazil?\n\nA željo.\nB ukaz.\nC namero.\nČ domnevo.",
         [("!Č", "Naj bi = tako pravijo, ni preverjeno.")]),
       ]),
    N(["glagol"],
      "Nedoločnike v oklepajih postavite v ustrezno obliko in z njimi dopolnite besedilo.\n\n//Čeprav ga niso …… (moči) videti, so v škrata "
      "perkmandeljca verjeli vsi rudarji. Tudi bali so se ga, kajti včasih naj bi koga …… (vreči) v globino. Danes si je menda …… (najti) novo "
      "zaposlitev. Rešila ga je glasba in tako zdaj v jami …… (skakati) ob divjih ritmih, posvečenih prav njemu.//",
      [P(2, "", [("!mogli; vrgel; našel; skače", "4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")])]),
    N(["stavcni_cleni"],
      "V izpisani povedi podčrtajte stavčne člene in njihove dele.\n\n//Opozarjal jih je na bližajoče se rudarske nesreče.//",
      [P(2, "", [("!Opozarjal je = povedek; jih = predmet (v tožilniku); na nesreče = predmet (predložni, v tožilniku); bližajoče se rudarske = levi prilastek",
                  "Osebek (on) je izpuščen. 4 pravilne podčrtave 2 točki, 3 ali 2 pravilne 1 točka.")])]),
    N(["podredje"],
      "Rešite nalogo o podredno zloženih povedih.",
      [P(2, "Povedi dopolnite z odvisniki tako, da bodo v skladu z izhodiščnim besedilom.\n\n//Perkmandeljc pleše ob glasbi, …… .// (Zakaj?)\n"
            "//Perkmandeljc pleše ob glasbi, …… .// (Čemu?)\n//Perkmandeljc pleše ob glasbi, …… .// (Kateri?)",
         [("!ker v rudniku nima več dela; da bi pregnal dolgčas; ki je posvečena prav njemu", "3 pravilne 2 točki, 2 pravilni 1 točka.")]),
       P(1, "S katerimi odvisniki je bilo treba dopolniti povedi?\n\nA Z namernim, predmetnim in prilastkovim.\nB Z vzročnim, namernim in osebkovim.\n"
            "C Z vzročnim, namernim in prilastkovim.\nČ Z namernim, načinovnim in prilastkovim.",
         [("!C", "")]),
       ]),
    N(["locila"],
      "V 6. odstavku so omenjeni »perkmandlčki«. Čemu je beseda napisana v narekovajih?\n\nNarekovaj zaznamuje\nA začetek in konec citata.\n"
      "B posebno slogovno vrednost besede.\nC dobesedni navedek v premem govoru.",
      [P(1, "", [("!B", "Narečno, domače ime peciva.")])]),
    N(["zacetnica"],
      "Utemeljite rabo velike oz. male začetnice v podčrtanih besedah tako, da dopolnite povedi.\n\n"
      "//Škrati __perkmandeljci__ so veljali tako za pomočnike rudarjev kot tudi za veliko nadlogo.// Beseda je zapisana z malo začetnico, ker je to …… .\n"
      "//Veliko prepoznavnost je pravljični lik Zasavja dosegel z videospotom pesmi __Perkmandeljc__.// Beseda je zapisana z veliko začetnico, ker je to …… .",
      [P(2, "", [("!občno poimenovanje (vrsta škrata); stvarno lastno ime (naslov pesmi)", "Po 1 točka.")])]),
    N(["odprta", "uradna"],
      "Napišite javno vabilo.\n\nPredstavljajte si, da ste dijak/dijakinja Srednje tehniške in poklicne šole Trbovlje. Ob trboveljskem občinskem "
      "prazniku 1. junija boste na šoli pripravili razstavo z naslovom Skrivnostni škrat perkmandeljc. Na otvoritev razstave povabite dijake, njihove "
      "starše in učitelje. Pri pisanju javnega vabila si pomagajte z izhodiščnim besedilom, manjkajoče podatke si izmislite in besedilo ustrezno oblikujte.",
      [P(12, "", ["## Ustreznost besedilni vrsti (3 točke)",
                  ("Naslov besedilne vrste ali izrek vabila.", "1 točka."),
                  ("Organizator: Srednja tehniška in poklicna šola Trbovlje.", "1 točka."),
                  ("Nebesedne prvine: poudarjeni podatki, likovni elementi, členjenost.", "Dve različni prvini 1 točka."),
                  "## Vsebina (5 točk)",
                  ("Na kaj vabimo (otvoritev razstave Skrivnostni škrat perkmandeljc), kje, kdaj (datum in ura).", "Po 1 točka."),
                  ("Okoliščine: koga vabimo, ob kateri priložnosti (občinski praznik), zanimivost razstave, spremljevalni program.",
                   "2 navedbi 2 točki, 1 navedba 1 točka."),
                  "## Jezik in slog (4 točke)",
                  ("Jezikovna pravilnost: vsaki 2 napaki −1 točka.", "Do 2 točki."),
                  ("Slog: natančni podatki, brez ponavljanja, brez prvin uradnega pisma (naslovi, kraj in datum, podpis) in brez »Sem dijak …«.",
                   "Do 2 točki; le, če je za vsebino in ustreznost vsaj 4 točke."),
                  ("!Javno vabilo z naslovom, organizatorjem, podatki o dogodku in vabljivim besedilom.",
                   "Uradno vabilo ali obvestilo: brez točk za ustreznost in slog; druga vrsta 0 točk.")])]),
]

PRIMER_TVORBA = """Srednja tehniška in poklicna šola Trbovlje

**VABILO NA OTVORITEV RAZSTAVE**
**SKRIVNOSTNI ŠKRAT PERKMANDELJC**

Poznate bogato rudarsko preteklost Trbovelj? Vas zanimajo zgodbe, ki so jih pripovedovali knapi? Bi se radi preizkusili v računalniški igri Perkmandeljc, ki so jo izdelali dijaki naše šole?

Ob trboveljskem občinskem prazniku vabimo dijake, starše in učitelje na otvoritev razstave o škratu, ki je rudarjem pomagal in nagajal.

**Otvoritev bo v petek, 1. junija, ob 17. uri v šolski knjižnici.**

Po ogledu bodo člani skupine Orlek zaigrali pesem Perkmandeljc, za sladek konec pa bomo postregli s »perkmandlčki«.

Prijazno vabljeni!"""

POLA2 = [
    I("vodena", "Igor Karlovšek: PETA OSEBNA (odlomek, Srečanje)",
      "Domen z mamo obišče očeta v zaporu. Oče je upadel in postaran, premika se, kot da mora za vse vprašati dovoljenje. Najprej dolgo objema "
      "mamo, nato na kratko Domna, potem pa nervozno sprašuje o vsem mogočem in nenadoma utihne. Domen spozna, da bodo njihova življenja stekla "
      "v različne smeri in da očeta v pomembnih trenutkih ne bo ob njem.",
      "Igor Karlovšek: Peta osebna. Dob pri Domžalah: Miš, 2022, str. 90–91",
      ["Opredelite odlomek glede na književno zvrst in ga povzemite.",
       "Razložite problem v odlomku: Kaj Domen doživlja ob srečanju z očetom? Kaj opazi v njegovem obnašanju? Česa se Domen zave? Citirajte poved, "
       "ki to zavedanje najbolje izraža.",
       "Povzemite ugotovitve in izrazite svoje mnenje o očetovem obnašanju ob srečanju z družino. Ob primeru iz življenja presodite, ali znamo "
       "sprejeti napake svojih staršev.",
       "Svoje besedilo ustrezno členite, pri pisanju upoštevajte slovnična in pravopisna pravila ter slogovno ustreznost."],
      ["## Uvod: zvrst (2) in povzetek (4)",
       ("Epika: mladinski roman, pripovedovalec v 3. osebi, ki se drži Domnovega pogleda (doživljanje).", ""),
       ("Domen in mama obiščeta očeta v zaporu; oče je spremenjen, objame oba, govori preveč in nato utihne; Domen spozna, kaj je oče izgubil.", ""),
       "## Jedro: razlaga (3 × 2) in citat (2)",
       ("Doživljanje: šok (»presekalo ga je v prsih«), sram ob očetovi šibkosti, nelagodje, pogrešanje.", "1. vprašanje."),
       ("Oče: upadel, ponižan, negotov, močno objema mamo, govori zmedeno ali molči; morda ga peče vest.", "2. vprašanje."),
       ("Spoznanje: družina bo živela ločeno, oče ne bo ob njem v pomembnih trenutkih; oče je s kaznivim dejanjem izbral nekaj drugega namesto sina.", "3. vprašanje."),
       ("Citat: »Domna je pretreslo spoznanje, kako bodo njihova življenja stekla v povsem različne smeri.« ali »V najpomembnejših trenutkih ga ne bo, da bi ga kaj vprašal.«", ""),
       "## Sklep: povzetek, mnenje, presoja s primerom (po 2)",
       ("Povzetek: obisk v zaporu pokaže, da zaradi očetove napake trpi vsa družina.", ""),
       ("Mnenje: očetovo vedenje razkriva sram in kesanje; je človeško, a otroku ne vrne izgubljenega časa.", ""),
       ("Presoja s primerom: napake staršev je težko sprejeti, ker od njih pričakujemo zgled; odpuščanje pride z leti in pogovorom.", "Primer opišeš."),
       (None, "Vsaj 400 besed, uvod–jedro–sklep v odstavkih.")],
      "Po navodilih RIC: zvrst, povzetek; razlaga Domnovega doživljanja, očetovega vedenja in Domnovega spoznanja; citat »Domna je pretreslo "
      "spoznanje, kako bodo njihova življenja stekla v povsem različne smeri.« ali »V najpomembnejših trenutkih ga ne bo, da bi ga kaj vprašal.«; "
      "povzetek, mnenje o očetovem obnašanju, presoja s primerom; členitev, jezik.",
      "knjizevnost_druga_polovica"),
    I("samostojna", "Feri Lainšček: HIT POLETJA (odlomek)",
      "Pri družinskem kosilu se starša spet prepirata o denarju. Hči Tina ju prekine in pove, da je študija konec; najprej si izmisli, da jo je "
      "profesor vzel na piko, nato pa izbruhne, da že dve leti nima pogojev, da dela na črno in da jima to govori že ves čas, a je nočeta slišati. "
      "Starša tarnata, Tina pa napove, da si bo poiskala službo in se odselila.",
      "Feri Lainšček: Hit poletja. Ljubljana: Cankarjeva založba, 2008, str. 9–11",
      "Opredelite odlomek glede na književno zvrst in ga povzemite. Izberite problem oziroma prvino odlomka in ga/jo razložite. Razlago utemeljite s "
      "primerom iz odlomka. Povzemite ugotovitve in napišite svoje mnenje o problemu oziroma prvini v odlomku in na splošno. Mnenje utemeljite s "
      "primerom iz lastnih ali tujih izkušenj ali iz kakega drugega književnega besedila. Svoje besedilo ustrezno členite, pri pisanju upoštevajte "
      "slovnična in pravopisna pravila ter slogovno ustreznost. Interpretacijo lahko tudi izvirno naslovite.",
      ["## Uvod: zvrst (2) in povzetek (4)",
       ("Epika (roman) z dramatičnimi prvinami: prepir v dialogu, pogovorni in slengovski jezik.", ""),
       ("Prepir staršev pri kosilu, Tinina izpoved, da je opustila študij, njun panični odziv in njena odločitev, da gre od doma.", ""),
       "## Jedro: problem (3), razlaga (3), citat (2)",
       ("Problem: starši, ki ne poslušajo otrok in ne sprejmejo resnice.", "Osrednji problem 3 točke; skrhani odnosi v družini 2; opustitev študija le 1."),
       ("Razlaga: Tina jima že dolgo govori, a starša sta zaposlena s svojimi spori; ko izve resnico, ju bolj skrbi lastna sramota kot hči.", ""),
       ("Citat: »Že ves čas vama govorim, vidva pa nočeta slišati.« ali »Celi dve leti že nimam pogojev.«", ""),
       "## Sklep: povzetek, mnenje, presoja, primer (po 2)",
       ("Povzetek: nekomunikacija v družini pripelje do izbruha in razhoda.", ""),
       ("Mnenje: Tina je ravnala pošteno, čeprav pozno; starša bi morala najprej poslušati.", ""),
       ("Presoja: mladi pogosto skrivajo neuspeh, ker se bojijo razočarati starše; odprt pogovor prepreči hujše posledice.", ""),
       ("Primer: opišeš primer iz okolice ali drugo književno besedilo o mladem, ki ga starši ne slišijo.", "")],
      "Po navodilih RIC: zvrst, povzetek; osrednji problem starši, ki ne poslušajo otrok oz. ne sprejemajo resnice (2 točki za skrhane odnose v "
      "družini), jasna razlaga in ustrezen citat (»Celi dve leti že nimam pogojev. Švercam se v študentu, po pajzlih, povsod.«, »Reči so take, "
      "kot so.«); povzetek, mnenje, splošna presoja s primerom; členitev, jezik.",
      "knjizevnost_druga_polovica"),
]
