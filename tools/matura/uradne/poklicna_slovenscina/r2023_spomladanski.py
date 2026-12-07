# Slovenščina, poklicna matura, spomladanski rok 2023 (P231-A101-1-1, P231-A101-1-2). Naloge RIC, rešitve po navodilih
# za ocenjevanje P231-A101-1-3; razlage in načrti interpretacij so naši.
LETO, ROK, DATUM = 2023, "spomladanski", "ponedeljek, 29. maj 2023"
_R = "https://www.ric.si/mma/"
RIC = {1: _R + "P231-A101-1-1.pdf/20231010110848/?m=1696928928", 2: _R + "P231-A101-1-2.pdf/20231010110858/?m=1696928938",
       "ocenjevanje": _R + "P231-A101-1-3.pdf/20231010110905/?m=1696928945"}

PRILOGA = ("240 let od prvega vzpona na Triglav, simbol slovenstva",
           "Klara Širovnik, 26. avgust 2018 (MMC RTV SLO)",
           "Prirejeno po spletni strani RTV SLO",
           "Ob 240. obletnici besedilo opiše prvi vzpon na Triglav 26. avgusta 1778 (Luka Korošec, Matevž Kos, Štefan Rožič in Lovrenc "
           "Willomitzer na pobudo Žige Zoisa, ki je razpisal nagrado), Hacquetov neuspeli poskus, starejše osvojitve Storžiča in Grintavca "
           "(Scopoli), dve razlagi imena, zastavo na vrhu ob osamosvojitvi 1991, krčenje Triglavskega ledenika in planinski dom na Kredarici. "
           "Ob besedilu je fotografija Aljaževega stolpa s pojasnilom.")

POLA1 = [
    N(["razclemba", "sporazumevanje"],
      "Odgovorite na vprašanja o dejavnikih sporočanja.\n\nKdo je napisal besedilo?\nKdaj in kje je bilo objavljeno?\nKaj je avtorico spodbudilo, da ga je napisala?",
      [P(2, "", [("!Klara Širovnik; 26. avgusta 2018 na spletni strani (MMC) RTV SLO; 240. obletnica prvega vzpona na Triglav",
                  "4 pravilne 2 točki, 3 ali 2 pravilni 1 točka.")])]),
    N(["razclemba", "povezanost", "publicisticna"],
      "Rešite nalogo o temi in podtemah izhodiščnega besedila.",
      [P(1, "Tema besedila je …… .", [("!Triglav, najvišji slovenski vrh (simbol slovenstva).", "Samo ena podtema (npr. prvi vzpon) ni dovolj.")]),
       P(1, "V katero časopisno rubriko bi glede na temo uvrstili izhodiščno besedilo?\n\nLokalno / Slovenija / Kronika / Svet / Gospodarstvo / Šport / "
            "Kultura / Zabava / Oglasi", [("!Slovenija", "")]),
       P(2, "Kako si v izhodiščnem besedilu sledijo podteme? Na črtice napišite številke od 1 do 6.\n\n…… prve osvojitve slovenskih visokih gora\n"
            "…… planinski dom pod Triglavom\n…… prvi vzpon na Triglav\n…… izvor imena najvišje slovenske gore\n…… Triglavski ledenik\n"
            "…… Triglav kot simbol slovenskega naroda",
         [("!2; 6; 1; 3; 5; 4", "6 pravilnih 2 točki, 5 ali 4 pravilne 1 točka.")]),
       ]),
    N(["razclemba"],
      "Izhodiščno besedilo dopolnjujejo nebesedni spremljevalci pisanja. Poimenujte dva različna in določite njuno vlogo.",
      [P(None, tabela(["Nebesedni spremljevalec pisanja", "Vloga v izhodiščnem besedilu"], [["……", "……"], ["……", "……"]])),
       P(3, "", [("!fotografija – ponazoritev teme (popestritev); krepki tisk – poudarjanje pomembnih delov besedila",
                  "Sprejemljiva tudi členjenost na odstavke (preglednost). 4 pravilne 3 točke, 3 pravilne 2 točki, 2 pravilni 1 točka.")])]),
    N(["razclemba"],
      "Obkrožite DA, če je trditev v skladu z izhodiščnim besedilom, ali NE, če ni.\n\n"
      "– Na vrh Triglava so se prvi povzpeli idrijski zdravnik in trije Bohinjci. DA / NE\n– Kot dokaz osvojitve vrha so v skalo vklesali začetnice petih mož. DA / NE\n"
      "– Ob razglasitvi Slovenije za državo je na Triglavu vihrala slovenska zastava. DA / NE\n– Na Kredarici je najvišje slovensko planinsko zatočišče. DA / NE\n"
      "– Triglav je znamenit tudi zaradi našega edinega ledenika. DA / NE\n– Strokovnjaki domnevajo, da bo Triglavski ledenik v desetih letih izginil. DA / NE",
      [P(3, "", [("!NE, DA, DA, NE, NE, NE", "Idrijski zdravnik je bil Scopoli (Storžič); štirje + Zois = pet začetnic; ledenik je drugi največji. "
                                              "6 pravilnih 3 točke, 5 ali 4 pravilne 2 točki, 3 ali 2 pravilni 1 točka.")])]),
    N(["razclemba"],
      "Kaj je prve osvojitelje Triglava spodbudilo, da so se povzpeli na vrh, in kaj je njegova osvojitev pomenila za Slovence?",
      [P(2, "", [("!Spodbuda: nagrada, ki jo je razpisal Žiga Zois. Pomen: Slovenci smo se uvrstili v vrh svetovnih alpinističnih uspehov.", "Po 1 točka.")])]),
    N(["razclemba"],
      "V katerem zaporedju so bile osvojene navedene gore? Na črtice napišite številke od 1 do 4.\n\n…… Triglav\n…… Mont Blanc\n…… Storžič\n…… Grintavec",
      [P(1, "", [("!3; 4; 1; 2", "Storžič 1758, Grintavec 1759, Triglav 1778, Mont Blanc 1786. Točka za vse.")])]),
    N(["razclemba"],
      "Ponovno preberite zadnji odstavek in rešite nalogo o Kredarici.",
      [P(1, "Kaj vse je na Kredarici? Obkrožite črke pred tremi pravilnimi odgovori.\n\nNa Kredarici je\nA hotel.\nB Aljažev stolp.\n"
            "C postojanka za vremenoslovce.\nČ prostor za prenočevanje.\nD zdravstveni dom.\nE reševalna postojanka.",
         [("!C, Č, E", "Aljažev stolp je na vrhu Triglava.")]),
       P(2, "Ali se vam zdi prav, da v domu na Kredarici ne zavrnejo nikogar, tudi če nimajo več prostih postelj? Odgovorite v povedi/povedih in "
            "svoje mnenje utemeljite.",
         [("!Zdi se mi prav, saj je bolje, da utrujen planinec prespi na klopi, kot da bi nadaljeval pot in tvegal nesrečo.", "1 za utemeljeno mnenje, 1 za jezik.")]),
       ]),
    N(["povezanost", "pomenska_razmerja"],
      "Da avtorica ne bi ponavljala imena //Triglav//, v besedilu uporablja različne besedne zveze. Napišite štiri izmed njih.",
      [P(2, "", [("!najvišji slovenski vrh; skrivnostna, a vabljiva gora; slovenski očak; naš najvišji vrh (simbol slovenstva)",
                  "4 pravilne 2 točki, 3 ali 2 pravilni 1 točka.")])]),
    N(["slovarji", "funkcijske"],
      "Preberite slovarski sestavek in rešite nalogo.",
      [P(None, "", slika=slovar(
          "**očák** -a m (á)\n1. rel. vsak pomembnejši prednik judovskega naroda v stari zavezi od Abrahama dalje: //očak Jakob// /…/ // nav. mn., "
          "star. prednik sploh /…/\n2. knjiž., navadno s prilastkom kdor je najstarejši in navadno najvplivnejši med delavci na določenem področju: "
          "//Vodnik je očak slovenskega pesništva//\n3. ekspr. star, častitljiv mož: //pred cerkvijo so se zbrali vaški očaki// /…/\n"
          "4. ekspr., s prilastkom zelo visoka, mogočna gora: //zadaj so kipeli beli očaki; očak Triglav / gorski očaki//\n● zastar. //oglejski očak// patriarh")),
       P(1, "V katerem slovarskem pomenu je rabljena beseda //očak// v izhodiščnem besedilu?", [("!v četrtem", "")]),
       P(1, "Iz slovarskega sestavka izpišite kvalifikator, ki kaže vrsto slogovne zaznamovanosti besede //očak// v izhodiščnem besedilu.",
         [("!ekspr.", "Ekspresivno.")]),
       P(2, "//Danes ni popolnoma jasno, kako je slovenski očak dobil ime.// Besedo //očak// nadomestite s slogovno nezaznamovano besedno zvezo iz "
            "slovarskega sestavka in napišite preoblikovano poved.",
         [("!Danes ni popolnoma jasno, kako je zelo visoka, mogočna slovenska gora dobila ime.", "Pazi na ujemanje: gora je dobila. 1 za pretvorbo, 1 za jezik.")]),
       ]),
    N(["samostalnik"],
      "Dopolnite poved tako, da napišete imena in priimke iz oklepajev v pravilni obliki.\n\n//Avgusta leta 1778 se je zdravnik Lovrenc Willomitzer "
      "na pobudo podjetnika in mecena …… (Žiga Zois) skupaj z …… (Luka Korošec), …… (Matevž Kos) in …… (Štefan Rožič) povzpel na najvišjo slovensko goro.//",
      [P(2, "", [("!Žige Zoisa; Lukom Korošcem; Matevžem Kosom; Štefanom Rožičem", "Korošec – Korošcem (izpad polglasnika). "
                                                                                  "4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")])]),
    N(["pomen", "frazemi"],
      "Preberite izpisano poved.\n\n//Ob slovesni razglasitvi samostojnosti leta 1991 smo Slovenci na malih zaslonih lahko spremljali plapolanje "
      "zastave na našem najvišjem vrhu.//\n\nNapišite besedo, ki pomeni isto kot besedna zveza //mali zaslon//.",
      [P(1, "", [("!televizija", "")])]),
    N(["stavcni_cleni", "pridevnik"],
      "Rešite nalogo o besedni zvezi //prvi vzpon na najvišji slovenski vrh//.",
      [P(1, "V besedni zvezi obkrožite jedro.", [("!vzpon", "")]),
       P(2, "Pridevniške besede iz besedne zveze prepišite na ustrezna mesta.\n\nLastnostni pridevnik: ……\nVrstni pridevnik: ……\nŠtevnik: ……",
         [("!najvišji; slovenski; prvi", "3 pravilne 2 točki, 2 ali 1 pravilna 1 točka.")]),
       P(1, "Dopolnite preglednico.\n\nOsnovnik: …… · Primernik: …… · Presežnik: najvišji", [("!visok; višji", "Točka za obe.")]),
       ]),
    N(["glagol", "nepregibne"],
      "Preberite poved in rešite nalogo.\n\n//Če se boste __povzpeli__ na Triglav, boste na Kredarici najbrž tudi prespali.//",
      [P(2, "Podčrtanemu glagolu določite osebo, število, čas in vid.", [("!druga; množina; prihodnjik; dovršni", "4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")]),
       P(1, "S katero besedo bi lahko nadomestili besedo //najbrž//?\n\nA morda\nB najverjetneje\nC zagotovo", [("!B", "")]),
       P(1, "V katero besedno vrsto spadata beseda //najbrž// in njena sopomenka?", [("!členek", "")]),
       ]),
    N(["podredje"],
      "Dopolnite povedi z ustreznimi odvisnimi stavki, ki bodo v skladu z vsebino izhodiščnega besedila.\n\n"
      "//Štirje možje so se poleti leta 1778 odločili, …… .// (Kaj?)\n//Žiga Zois je razpisal nagrado, …… .// (Čemu?)\n"
      "//Triglavski ledenik je bolj ogrožen kot drugi alpski ledeniki, …… .// (Zakaj?)",
      [P(4, "", [("!da se bodo povzpeli na Triglav; da bi spodbudil odpravo na Triglav; ker leži na jugovzhodnem robu Alp",
                  "Predmetni, namerni, vzročni odvisnik. Po 1 točka, 1 za jezik vsaj dveh.")])]),
    N(["podredje", "priredje", "pretvorbe"],
      "Preberite poved in rešite nalogo.\n\n//Čeprav so včasih vse postelje zasedene, na Kredarici ne zavrnejo nobenega planinca.//",
      [P(1, "Vprašajte se po odvisnem stavku.", [("!Kljub čemu na Kredarici ne zavrnejo nobenega planinca?", "")]),
       P(1, "Poimenujte vrsto odvisnika.", [("!dopustni odvisnik", "")]),
       P(2, "Poved pretvorite v priredno zloženo tako, da se pomen ne bo spremenil.",
         [("!Včasih so vse postelje zasedene, a na Kredarici kljub temu ne zavrnejo nobenega planinca.", "Protivno priredje. 1 za pretvorbo, 1 za jezik.")]),
       ]),
    N(["besedotvorje", "pomenska_razmerja"],
      "Rešite nalogo o tvorjenkah //ranocelnik// in //zdravnik//. V vsaki povedi podčrtajte pravilno možnost.\n\n"
      "– Tvorjenki sodita v isto besedno družino / tematsko polje.\n– Skladenjska podstava tvorjenke ranocelnik je ta, ki celi rane / to, kar celi rane.\n"
      "– Skladenjska podstava tvorjenke zdravnik je ta, ki zdravi / ta, ki skrbi za zdravje ljudi.",
      [P(2, "", [("!tematsko polje; ta, ki celi rane; ta, ki zdravi", "Različna korena, isto področje. 3 pravilne 2 točki, 2 ali 1 pravilna 1 točka.")])]),
    N(["zacetnica"],
      "Rešite nalogo o rabi velike oziroma male začetnice.",
      [P(1, "Dopolnite poved.\n\n//V besedni zvezi Triglavski ledenik prvo besedo pišemo z veliko začetnico, ker …… .//",
         [("!je to zemljepisno lastno ime (ime ledenika)", "")]),
       P(2, "Napišite smiselno poved, v kateri bo beseda //triglavski// ustrezno napisana z malo začetnico.",
         [("!Pohodniki so se vzpenjali po strmi triglavski steni.", "Svojilni pridevnik, ne del imena. 1 za pomen, 1 za jezik.")]),
       ]),
    N(["odprta", "publicisticna"],
      "Napišite poročilo.\n\nZamislite si, da ste Žan/Živa Kranjc, dijak/dijakinja Srednje gostinske in turistične šole Radovljica. S člani "
      "planinskega krožka ste se udeležili pohoda na Triglav, ki ga je organiziralo Planinsko društvo Naveza. Za šolski časopis napišite poročilo. "
      "Pomagajte si s podatki iz javnega vabila na pohod. Napišite tudi, kaj vas je na pohodu posebej navdušilo. Vaše besedilo naj vsebuje najmanj 100 besed.\n\n"
      "Podatki iz vabila: pohod na Triglav 8. in 9. septembra 2022; srednje zahtevna do zelo zahtevna pot; zbor 8. 9. ob 6. uri na avtobusni postaji "
      "v Radovljici; vožnja do doline Vrata, vzpon proti Kredarici (približno 6 ur), nočitev na Kredarici, jutranji vzpon na Triglav (1,5 ure), sestop "
      "in vrnitev v Vrata, vožnja domov; obvezna oprema: planinski čevlji, čelada, samovarovalni komplet, primerna obleka, hrana in pijača; vodi "
      "izkušen gorski vodnik.",
      [P(12, "", ["## Zgradba (2 točki)",
                  ("Tematski naslov (ne le »Poročilo«) in podpis.", "1 točka."),
                  ("Obseg (vsaj 90 besed) in odstavki.", "1 točka."),
                  "## Vsebina (6 točk)",
                  ("Podatki o dogodku: kaj, kje, kdaj.", "3 podatki 2 točki, 2 podatka 1 točka."),
                  ("Potek: organizator in udeleženci; opis poti (vsaj 3 podatki); oprema, težavnost ali vodnik – v povedih.", "Po 1 točka, skupaj 3."),
                  ("Posebna zanimivost, pripetljaj ali vzdušje.", "1 točka."),
                  "## Jezik in slog (4 točke)",
                  ("Jezikovna pravilnost: vsake 3 napake −1 točka.", "Do 2 točki."),
                  ("Slog: natančnost, preteklik, brez ponavljanja, brez prvin uradnega pisma in brez »Sem Živa Kranjc«.",
                   "Do 2 točki; le, če je za vsebino vsaj 3 točke."),
                  ("!Poročilo z naslovom, podatki o pohodu, potekom v povedih in osebnim vtisom.", "Druga besedilna vrsta 0 točk.")])]),
]

PRIMER_TVORBA = """**POHOD NA TRIGLAV**

V četrtek in petek, 8. in 9. septembra 2022, se je pet članov planinskega krožka naše šole udeležilo pohoda na Triglav, ki ga je organiziralo Planinsko društvo Naveza. Pridružilo se nam je še dvanajst drugih planincev, vodil pa nas je izkušen gorski vodnik.

Ob šestih zjutraj smo se zbrali na avtobusni postaji v Radovljici in se odpeljali v dolino Vrata. Od tam smo se po označeni poti v dobrih šestih urah povzpeli do Kredarice, kjer smo prespali, da smo nabrali moči za jutranji vzpon. Vodnik je pred zahtevnim delom poti preveril, ali imamo vsi čelade in samovarovalne komplete.

Na vrh smo stopili po uri in pol napornega vzpenjanja in bili poplačani z veličastnim razgledom. Fotografirali smo se ob Aljaževem stolpu in po stari navadi krstili tiste, ki so bili na vrhu prvič. Takih je bilo kar devet. Najbolj me je navdušil sončni vzhod nad oblaki. Utrujeni, a ponosni smo se popoldne vrnili v dolino in nato domov.

Žan Kranjc"""

POLA2 = [
    I("vodena", "Anja Mugerli: SPOVIN (odlomek, Stiki in izkušnje)",
      "Prvoosebni pripovedovalec, gospod Domenis, se pogovarja s sogovornico o šolanju svoje hčere Arne, ki jo je sam poučeval doma (izleti, "
      "raziskovanje narave, nočni pouk, projekti, dokumentarci). Sogovornica mu očita, da je Arna svet spoznavala le prek njega, da ni imela "
      "sošolcev in stikov ter izkušenj s konflikti in da jo je privezal nase.",
      "Anja Mugerli: Spovin. Maribor: Založba Litera, 2017, str. 19–20",
      ["Opredelite odlomek glede na književno zvrst in ga povzemite.",
       "Razložite problem: V čem se Arnino šolanje in učenje razlikujeta od običajnega izobraževanja? Kaj je po mnenju sogovornice njuna glavna "
       "pomanjkljivost? Kako ocenjuje delo gospoda Domenisa, Arninega očeta? Citirajte poved, v kateri izrazi misel o njegovi odgovornosti.",
       "Povzemite ugotovitve in izrazite svoje mnenje o Arninem šolanju. Ob primeru iz življenja presodite, zakaj so za posameznikov razvoj "
       "pomembni stiki z ljudmi in lastne izkušnje.",
       "Svoje besedilo ustrezno členite, pri pisanju upoštevajte slovnična in pravopisna pravila ter slogovno ustreznost."],
      ["## Uvod: zvrst (2) in povzetek (4)",
       ("Epika: roman, prvoosebni pripovedovalec (oče), odlomek je skoraj ves dialog.", ""),
       ("Oče zagovarja domače šolanje hčere, sogovornica pa trdi, da ji je odvzel stike z vrstniki in lastne izkušnje.", ""),
       "## Jedro: razlaga (3 × 2) in citat (2)",
       ("Razlika: pouk doma, en učitelj (oče), učenje iz izkušenj v naravi, izleti, projekti, brez sošolcev in »piflanja«.", "1. vprašanje."),
       ("Pomanjkljivost: premalo socializacije, stikov z vrstniki in izkušenj s konflikti.", "2. vprašanje."),
       ("Ocena: kot učitelj je delo opravil dobro (Arna je vse razrede opravila), a jo je privezal nase.", "3. vprašanje."),
       ("Citat: »Se vam ne zdi, da ste ji s tem, ko ji niste dali možnosti, da hodi v šolo, hkrati vzeli možnost, da bi si ustvarila svoj svet?«", ""),
       "## Sklep: povzetek, mnenje, presoja s primerom (po 2)",
       ("Povzetek: domače šolanje da znanje, ne pa nujno samostojnosti.", ""),
       ("Mnenje: učenje z izkušnjami je dragoceno, a otrok potrebuje vrstnike.", ""),
       ("Presoja s primerom: v skupini se naučimo sodelovanja in reševanja sporov; opišeš izkušnjo iz šole ali krožka.", "Primer opišeš."),
       (None, "Vsaj 400 besed, uvod–jedro–sklep v odstavkih.")],
      "Po navodilih RIC: zvrst, povzetek; razlaga razlik do običajnega šolanja, glavne pomanjkljivosti (socializacija, izkušnje) in ocene očetovega "
      "dela; citat »Se vam ne zdi, da ste ji s tem, ko ji niste dali možnosti, da hodi v šolo, hkrati vzeli možnost, da bi si ustvarila svoj svet?« "
      "ali »Kaj vas ne skrbi, da je svet vsa ta leta spoznavala izključno prek vas?«; povzetek, mnenje, presoja s primerom; členitev, jezik.",
      "knjizevnost_druga_polovica"),
    I("samostojna", "Miško Kranjec: NA VALOVIH MURE (odlomek)",
      "Mlado dekle pred Nacijem zajoka, on jo brezbrižno tolaži in razmišlja, da je vse preprosto. Ona mu nato zašepeta, da bosta dobila otroka, "
      "in navdušeno slika skupni dom, kravico, njivo in sina. Naci je ne posluša več: nekaj se v njem prelomi, obrne se in odide.",
      "Miško Kranjec: Na valovih Mure. Ljubljana: Mladinska knjiga, 1973, str. 16–17",
      "Opredelite odlomek glede na književno zvrst in ga povzemite. Izberite problem oziroma prvino odlomka in ga/jo razložite. Razlago utemeljite s "
      "primerom iz odlomka. Povzemite ugotovitve in napišite svoje mnenje o problemu oziroma prvini v odlomku in na splošno. Mnenje utemeljite s "
      "primerom iz lastnih ali tujih izkušenj ali iz kakega drugega književnega besedila. Svoje besedilo ustrezno členite, pri pisanju upoštevajte "
      "slovnična in pravopisna pravila ter slogovno ustreznost. Interpretacijo lahko tudi izvirno naslovite.",
      ["## Uvod: zvrst (2) in povzetek (4)",
       ("Epika (roman socialnega realizma), pripovedovalec v 3. osebi, Nacijeve misli v polpremem govoru.", ""),
       ("Dekle Naciju pove, da pričakuje otroka, in sanja o skupnem življenju; on se zgrozi in odide.", ""),
       "## Jedro: problem (3), razlaga (3), citat (2)",
       ("Problem: različno dojemanje zveze in starševstva.", "Osrednji problem 3 točke; odnos med fantom in dekletom 2; Nacijeva nezrelost 1."),
       ("Razlaga: zanjo je zveza obljuba skupnega doma, zanj trenutna igra (»tvoj za ta trenutek«); novica o otroku razkrije prepad.", ""),
       ("Citat: »Čakala je, da jo objame, vzdigne in poljubi.« ali »Kakor da se je nekaj prelomilo v njem in se mu zvrtelo v glavi …«", ""),
       "## Sklep: povzetek, mnenje, presoja, primer (po 2)",
       ("Povzetek: ista novica, dve popolnoma različni pričakovanji.", ""),
       ("Mnenje: Naci ravna neodgovorno; dekle je naivno, a iskreno.", ""),
       ("Presoja: o pričakovanjih se je treba pogovoriti, preden je prepozno.", ""),
       ("Primer: opišeš primer iz okolice ali drugo književno besedilo.", "")],
      "Po navodilih RIC: zvrst, povzetek; osrednji problem različno dojemanje zveze oz. starševstva (2 točki za odnos med fantom in dekletom), "
      "razlaga in citat (»Čakala je, da jo objame, vzdigne in poljubi.«); povzetek, mnenje, presoja s primerom; členitev, jezik.",
      "knjizevnost_prva_polovica"),
]
