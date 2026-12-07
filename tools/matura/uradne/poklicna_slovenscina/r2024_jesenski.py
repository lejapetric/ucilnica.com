# Slovenščina, poklicna matura, jesenski rok 2024 (P242-A101-1-1, P242-A101-1-2). Naloge RIC, rešitve po navodilih
# za ocenjevanje P242-A101-1-3; razlage in načrti interpretacij so naši.
LETO, ROK, DATUM = 2024, "jesenski", "petek, 23. avgust 2024"
_R = "https://www.ric.si/mma/"
RIC = {1: _R + "P242-A101-1-1.pdf/2025040611105051/?m=1743930650", 2: _R + "P242-A101-1-2.pdf/2025040611105036/?m=1743930650",
       "ocenjevanje": _R + "P242-A101-1-3.pdf/2025040611105074/?m=1743930650"}

PRILOGA = ("Mofete v Slovenskih goricah",
           "Maja Hajdinjak, 21. 4. 2022",
           "Prirejeno po spletni izdaji časopisa Vestnik",
           "Besedilo izhaja iz razstave Dihanje Zemlje – mofete in slatinski vrelci na Gradu Negova. Razloži, kaj so mofete (razpoke, skozi "
           "katere izhaja skoraj čist ogljikov dioksid) in kako deluje mofeta Strmec pri Stavešincih; z mednaslovoma Rabska prelomna cona ter "
           "Zdravilne, a lahko tudi nevarne opiše velikost mofet, vpliv plina na tla in rastline, izvor imena (boginja Mefitis, preročišče v "
           "Delfih), rabo slatin in ogljikovega dioksida ter nevarnost zastrupitve. Ob besedilu je fotografija tridimenzionalnega prikaza mofete z razstave.")

POLA1 = [
    N(["razclemba", "sporazumevanje"],
      "Ustrezno dopolnite povedi.\n\n//Izhodiščno besedilo, ki govori o ……, je bilo objavljeno dne …… v …… . Napisala ga je ……, in sicer "
      "predvsem z namenom, da bi …… .//",
      [P(3, "", [("!mofetah (v Slovenskih goricah); 21. 4. 2022; spletni izdaji časopisa Vestnik; Maja Hajdinjak; bralci izvedeli več o mofetah",
                  "Pazi na sklon: v Vestniku. 5 pravilnih 3 točke, 4 ali 3 pravilne 2 točki, 2 ali 1 pravilna 1 točka.")])]),
    N(["razclemba", "publicisticna"],
      "V vsaki dvojici podčrtajte pravilno rešitev ob poševnici.\n\n//Besedilo je namenjeno ožji / širši javnosti in je znanstveno / publicistično. "
      "Avtorica se v njem razodeva / ne razodeva, zato je besedilo objektivno / subjektivno.//",
      [P(2, "", [("!širši; publicistično; ne razodeva; objektivno", "Po 1 točka za vsak par pravilnih rešitev.")])]),
    N(["publicisticna"],
      "V kateri od navedenih časopisnih rubrik bi lahko objavili izhodiščno besedilo? Odgovor utemeljite v povedi/povedih.\n\n"
      "Aktualno · Črna kronika · Šport · Popularno · Fotogalerije · Dogodki",
      [P(2, "", [("!Besedilo bi lahko objavili v rubriki Dogodki, saj je avtorico k pisanju spodbudila razstava o mofetah na Gradu Negova.",
                  "Sprejemljivo je tudi Aktualno (razstava, zanimiva tema). 1 za utemeljitev, 1 za jezik.")])]),
    N(["razclemba", "povezanost"],
      "Rešite nalogo o mednaslovih.",
      [P(1, "Katero vlogo imajo mednaslovi?\n\nA Napovedujejo temo besedila.\nB Povzemajo izhodiščno besedilo.\nC Napovedujejo podtemo besedila.\n"
            "Č Izražajo avtoričino mnenje o podtemi.", [("!C", "Mednaslov stoji nad odstavkom in napove, o čem bo ta govoril.")]),
       P(2, "Drugi (//Mofete so izjemen naravni pojav …//) in četrti (//V Italiji so že …//) odstavek nista naslovljena. Zanju napišite ustrezna mednaslova.",
         [("!2. odstavek: Kaj so mofete? 4. odstavek: Izvor imena (Mofete v preteklosti)", "Po 1 točka.")]),
       ]),
    N(["razclemba"],
      "S katero podtemo izhodiščnega besedila je povezana priložena fotografija?",
      [P(1, "", [("!Z razstavo Dihanje Zemlje – mofete in slatinski vrelci na Gradu Negova.", "")])]),
    N(["razclemba"],
      "Obkrožite DA, če je trditev v skladu z izhodiščnim besedilom, ali NE, če ni.\n\n"
      "– Mofete so do 2 metra globoke kotanje in v nekaterih je vedno voda. DA / NE\n– Poimenovali so jih po glavni svečenici, ki je prerokovala v Delfih. DA / NE\n"
      "– V celotni Rabski prelomni coni je kar osem edinstvenih mofet. DA / NE\n– V Sloveniji najdemo mofete predvsem v Slovenskih goricah. DA / NE\n"
      "– Čisto mineralno vodo neposredno iz mofet lahko pijemo. DA / NE\n– Kar nekaj domačij v Slovenskih goricah so poimenovali po lokalnih slatinah. DA / NE",
      [P(3, "", [("!DA, NE, NE, DA, DA, NE", "Ime po boginji Mefitis; natančno število ni znano; slatine so poimenovali po domačijah, ne obratno. "
                                              "6 pravilnih 3 točke, 5 ali 4 pravilne 2 točki, 3 ali 2 pravilni 1 točka.")])]),
    N(["pomen"],
      "Kaj pomeni navedba, da so mofete edinstven pojav?\n\nTo pomeni, da\nA o mofetah in njihovem nastanku ne vemo prav veliko.\n"
      "B so mofete v Slovenskih goricah izjemno redke.\nC se s tem pojavom ukvarjajo samo znanstveniki.\nČ je to naravni pojav, ki izstopa po svoji pomembnosti, vrednosti.",
      [P(1, "", [("!Č", "Edinstven = izjemen, ki nima primere.")])]),
    N(["razclemba"],
      "S podatki iz drugega odstavka ustrezno dopolnite povedi.\n\n//Mofeta Strmec se nahaja pri kraju …… . Plin tam prihaja na površje, ker …… . "
      "Mehurčke plina lahko zaznamo le, če …… .//",
      [P(2, "", [("!Stavešinci; je v tleh (med glinastimi plastmi) razpoka; se v jarku ob padavinah nabere voda",
                  "3 pravilne 2 točki, 2 ali 1 pravilna 1 točka.")])]),
    N(["razclemba", "strokovna"],
      "Na območju mofet, npr. v Rabski prelomni coni, na površje prihajajo večje količine ogljikovega dioksida. Navedite tri različne posledice "
      "tega pojava za okolje in tri možnosti, kako se ta plin lahko koristno uporabi. Odgovorite s pomočjo tretjega in zadnjega odstavka.",
      [P(3, "", [("!Posledice: slaba prezračenost tal (manj kisika); zakisanost tal; rastline slabo uspevajo, prevladujejo močvirske vrste "
                  "(preživijo organizmi brez kisika). Uporaba: kot plin v zdraviliščih; kot suhi led v medicini; utekočinjen v rastlinjakih.",
                  "6 pravilnih 3 točke, 5 ali 4 pravilne 2 točki, 3 ali 2 pravilni 1 točka.")])]),
    N(["razclemba"],
      "Predstavljajte si, da ste zadolženi za promocijo lokalnega turizma. S čim bi obiskovalce navdušili, da bi obiskali mofete v naravi, in "
      "zakaj bi jih bilo treba pred tem opozoriti na izhajanje nevarnega plina? Odgovorite v povedi/povedih tako, da uporabite podatke iz izhodiščnega besedila.",
      [P(3, "", [("!Obiskovalce bi navdušil z dejstvom, da so mofete edinstven pojav, povezan celo z antičnimi preročišči, plin pa je v pravi "
                  "meri dober za srce. Opozoriti bi jih moral, da ogljikovega dioksida ne zaznamo in lahko v visoki koncentraciji povzroči smrt.",
                  "1 za navdušenje, 1 za razlog opozorila, 1 za jezik.")])]),
    N(["slovarji", "pomenska_razmerja"],
      "Preberite slovarska sestavka in rešite nalogo.",
      [P(None, "", slika=slovar(
          "**slátina** -e ž (ȃ)\nvoda, ki vsebuje večjo količino raztopljenih mineralnih snovi: //naročiti vino in slatino; pije slatino; izvir "
          "slatine; kozarec slatine / radenska, rogaška slatina// /…/\n// izvir take vode: //napotili so se k slatini// /…/")),
       P(None, "", slika=slovar(
          "**slȃtina** -e ž lat. ‛aqua acida’ (18. stol.).\nEnako je stcslovan. //slatina// ‛slanica, morje’, … hrv., srb. //slȁtina// ‛izvir slane "
          "ali kisle vode’, … rus. //solotína// ‛barje, močvirje’ … Pslovan. *//sőltina// je tvorjeno iz *//sőltъ// … /…/")),
       P(1, "Iz katerih jezikovnih priročnikov sta slovarska sestavka?\n\n…… prvi sestavek\n…… drugi sestavek\n\n1 Slovar slovenskega knjižnega jezika\n"
            "2 Slovenski pravopis\n3 Slovar slovenskih frazemov\n4 Slovenski etimološki slovar\n5 Geološki terminološki slovar",
         [("!1; 4", "Drugi sestavek razlaga izvor besede. Točka za obe.")]),
       P(2, "Obkrožite DA, če je trditev o besedi //slatina// pravilna, ali NE, če ni.\n\nBeseda slatina\n– je v slovenščini večpomenka. DA / NE\n"
            "– je slogovno nezaznamovana. DA / NE\n– je prevzeta iz latinščine. DA / NE\n– ima v vseh slovanskih jezikih enak pomen. DA / NE",
         [("!NE, DA, NE, NE", "V SSKJ ima en pomen s podpomenom (//); lat. je le prevod ‛aqua acida’, beseda je slovanska. 4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")]),
       P(2, "Podčrtani izrazi v izpisanem besedilu so v različnih pomenskih razmerjih z besedo //slatina//. Ustrezno jih razvrstite.\n\n"
            "//__Mineralna voda__ iz vrelcev je zelo uporabna. … Marsikateri izvir se je uporabljal za __pitno vodo__ … A taka slatina mora biti čista, "
            "vsebuje lahko lasten ogljikov dioksid, kot na primer __Radenska__.//\n\nnadpomenski izraz: ……\nsopomenski izraz: ……\npodpomenski izraz: ……",
         [("!pitna voda; mineralna voda; Radenska", "3 pravilne 2 točki, 2 ali 1 pravilna 1 točka.")]),
       ]),
    N(["pomen", "pomenska_razmerja"],
      "V besedilu se pojavita tudi besedi //izvir// in //izvor//. Z ustrezno besedo dopolnite vsako poved.\n\n"
      "//Zdravniki se trudijo najti …… bolezni.//\n//Pod skalo je …… bistre studenčnice.//\n//V slovarju je naveden …… besede.//",
      [P(2, "", [("!izvor; izvir; izvor", "Izvir = kraj, kjer priteče voda; izvor = začetek, poreklo. 3 pravilne 2 točki, 2 ali 1 pravilna 1 točka.")])]),
    N(["napake", "samostalnik"],
      "V povedih popravite slovnične napake tako, da besedo v pravilni obliki napišete na črto. Število črt pomeni število napak.\n\n"
      "//Bolani ljudje bi mogli uživati mineralno vodo vsaj dvakrat na dan.// (2 napaki)\n"
      "//Mehurčki, kateri se nahajajo pod zemeljskimi plastmi, lahko pridejo na površje.// (1 napaka)\n"
      "//Ti so skupaj s tremi srcmi zaščitni znak znanega podjetja iz Radenec.// (2 napaki)",
      [P(3, "", [("!bolni; morali; ki; srci; Radencev", "Mogli = zmožnost, morali = dolžnost; kateri → ki; orodnik mn. srci; rodilnik Radencev. "
                                                         "5 pravilnih 3 točke, 4 ali 3 pravilne 2 točki, 2 ali 1 pravilna 1 točka.")])]),
    N(["glagol"],
      "Preberite besedne zveze iz drugega odstavka.\n\n//pritegujejo raziskovalno pozornost · se nabere voda · prihaja na površje//",
      [P(1, "Katera slovnična lastnost ni skupna glagolom v izpisanih besednih zvezah?\n\nA oseba\nB vid\nC naklon",
         [("!B", "Pritegovati, prihajati sta nedovršna, nabrati se dovršen.")]),
       P(2, "Vse tri glagolske oblike postavite v prihodnjik.",
         [("!bodo pritegovala (bodo pritegovali); se bo nabrala; bo prihajal", "3 pravilne 2 točki, 2 ali 1 pravilna 1 točka.")]),
       ]),
    N(["nepregibne", "besedne_vrste"],
      "Preberite izpisano poved.\n\n//__Lažje__ preživijo organizmi, ki ne potrebujejo kisika.//",
      [P(2, "V vsaki vrstici izberite pravilno rešitev ob poševnicah.\n\nPodčrtana beseda spada med prislove / pridevnike / členke "
            "in je v osnovniku / primerniku / presežniku.",
         [("!prislove; primerniku", "Lahko – lažje – najlažje. Po 1 točka.")]),
       P(1, "Napišite poljubno besedno zvezo, v kateri boste podčrtano besedo uporabili kot drugo besedno vrsto.",
         [("!lažje naloge (lažje preživetje)", "Pridevnik v primerniku.")]),
       ]),
    N(["stavcni_cleni", "pridevnik"],
      "Desne prilastke pretvorite v leve. Pretvorjene besedne zveze v celoti napišite.\n\n//jarek v Stavešincih\npreročišče v stari Grčiji\nvrelci v Radencih//",
      [P(2, "", [("!stavešinski jarek; starogrško preročišče; radenski vrelci", "Z malo začetnico. 3 pravilne 2 točki, 2 ali 1 pravilna 1 točka.")])]),
    N(["stavcni_cleni", "pretvorbe", "priredje"],
      "Preberite izpisano poved in rešite nalogo.\n\n//**Zaradi povečane koncentracije ogljikovega dioksida** prihaja tudi do nesreč.//",
      [P(1, "Poimenujte označeni stavčni člen.", [("!prislovno določilo vzroka", "Zakaj prihaja do nesreč?")]),
       P(3, "Izpisano enostavčno poved pretvorite v dvostavčno: podredno in priredno zloženo poved.",
         [("!Ker je koncentracija ogljikovega dioksida povečana, prihaja tudi do nesreč. Koncentracija ogljikovega dioksida je povečana, zato prihaja tudi do nesreč.",
           "Vzročni odvisnik; vezalno-sklepalno priredje z zato. 1 za vsako pretvorbo, 1 za jezik.")]),
       ]),
    N(["glasovi", "soglasniki"],
      "V oglate oklepaje napišite izgovor označenih delov besed.\n\n//ogljiko**v**// [ ]\n//d**io**ksi**d**// [ ] [ ]\n//prero**k**ba// [ ]",
      [P(2, "", [("![u̯]; [ijɔ]; [t]; [g]", "v na koncu besede kot dvoustnični u; vrinjeni j med i in o; zvočna d na koncu → t; k pred zvenečim b → g. "
                                           "4 pravilne 2 točki, 3 ali 2 pravilni 1 točka.")])]),
    N(["locila", "zacetnica"],
      "Katera poved je v celoti napisana pravopisno pravilno?\n\nA Zanima me kaj se zgodi, če spijem preveč mineralne vode iz Rogaške Slatine?\n"
      "B Zanima me, kaj se zgodi, če spijem preveč mineralne vode iz Rogaške slatine?\nC Zanima me, kaj se zgodi, če spijem preveč mineralne vode iz Rogaške Slatine.\n"
      "Č Zanima me kaj se zgodi, če spijem preveč mineralne vode iz Rogaške Slatine.",
      [P(1, "", [("!C", "Odvisni vprašalni stavek z vejico, na koncu pika; Rogaška Slatina je ime naselja (obe veliki).")])]),
    N(["odprta", "uradna"],
      "Napišite javno obvestilo.\n\nZamislite si, da ste predstavnik Zavoda za kulturo, turizem in promocijo Gornja Radgona. Konec meseca ste "
      "načrtovali 30-kilometrski pohod po t. i. Poti med radgonskimi vrelci življenja, ki se vije mimo znanih, a nevarnih mofet. Občane oz. "
      "obiskovalce obvestite, da ta pohod odpade. V obvestilu navedite smiseln razlog za to in ponudite nadomestno rešitev. Ostale manjkajoče podatke si izmislite.",
      [P(12, "", ["## Ustreznost besedilni vrsti (4 točke)",
                  ("Naslov besedilne vrste ali izrek obvestila (Obvestilo / Obveščamo vas).", "1 točka."),
                  ("Poimenovanje naslovnika (občani, obiskovalci).", "1 točka."),
                  ("Navedba sporočevalca (Zavod za kulturo, turizem in promocijo Gornja Radgona).", "1 točka."),
                  ("Členitev in nebesedne prvine (poudarjen naslov, likovni elementi).", "Dve različni prvini 1 točka."),
                  "## Vsebina (4 točke)",
                  ("Ime dogodka, datum ali čas, smiseln razlog odpovedi, nadomestna rešitev z vsemi podatki.", "Po 1 točka za vsak podatek."),
                  "## Jezik in slog (4 točke)",
                  ("Jezikovna pravilnost: vsaki 2 napaki −1 točka.", "Do 2 točki."),
                  ("Slog: natančni podatki, obveščevalno in enogovorno, brez ponavljanja in brez predstavljanja sporočevalca v uvodu.",
                   "Do 2 točki; jezik in slog le, če je za vsebino vsaj 3 točke."),
                  ("!Javno obvestilo o odpovedi pohoda z razlogom in nadomestnim terminom.", "Druga besedilna vrsta (npr. vabilo) 0 točk.")])]),
]

PRIMER_TVORBA = """Zavod za kulturo, turizem in promocijo Gornja Radgona

**OBVESTILO**

Spoštovani občani in obiskovalci!

Obveščamo vas, da pohod po Poti med radgonskimi vrelci življenja, ki smo ga načrtovali v soboto, 31. avgusta 2024, odpade.

Za ta dan je napovedano zelo slabo vreme z nevihtami, ki bi onemogočilo varen dostop do nekaterih najzanimivejših mofet. Pohod bomo zato prestavili za en teden, na **soboto, 7. septembra 2024, ob 8.00**, z zbirnim mestom pred turističnoinformacijskim centrom v Gornji Radgoni. V jarku ob mofeti Strmec bo takrat najverjetneje voda, tako da boste lahko opazovali brbotanje mehurčkov.

Prosimo za razumevanje in upamo, da se nam boste pridružili v nadomestnem terminu."""

POLA2 = [
    I("vodena", "Marjan Žiberna: DEDIČ (odlomek, Ločeni)",
      "Prvoosebni pripovedovalec, ločeni oče, opisuje čas s hčerko Ajdo: boji se, da jo bo razvadil ali pa jo z zavračanjem odtujil, saj ga "
      "po ločitvi drži pokonci. Bivši ženi Maji je hvaležen, ker ga je prosila, naj ostane v stiku z Ajdo, ker je ostala v skupnem stanovanju "
      "namesto da bi se vrnila k materi in ker je kljub razočaranju predlagala enaka pravila pri obeh starših.",
      "Marjan Žiberna: Dedič. Maribor: Litera, 2021, str. 57–58",
      ["Opredelite odlomek glede na književno zvrst in ga povzemite.",
       "Razložite problem v odlomku: Zakaj je bil pripovedovalec po ločitvi zaskrbljen? Zakaj je bil bivši ženi hvaležen? Česa se je Maja po "
       "razhodu zavedala? Citirajte poved, iz katere razberemo njeno nesebičnost.",
       "Povzemite ugotovitve in izrazite svoje mnenje o očetovih strahovih v odlomku. Ob primeru iz življenja presodite, kako pomemben je za otroka dober odnos med starši.",
       "Svoje besedilo ustrezno členite, pri pisanju upoštevajte slovnična in pravopisna pravila ter slogovno ustreznost."],
      ["## Uvod: zvrst (2) in povzetek (4)",
       ("Epika: sodobni roman, prvoosebni pripovedovalec, razmišljanje (notranji monolog) prevladuje nad dogajanjem.", ""),
       ("Ločeni oče razmišlja o skupnem času s hčerko, o svojih strahovih in o hvaležnosti bivši ženi, ki je ravnala razumno in v hčerino dobro.", ""),
       "## Jedro: razlaga (3 × 2) in citat (2)",
       ("Skrb: kako biti dober starš ob vikendih – ne razvaditi hčere, a je tudi ne odbiti; boji se, da je ne bi več hotela k njemu.", "1. vprašanje."),
       ("Hvaležnost: Maja ga je spodbudila, naj ostane v stiku, ostala je v stanovanju (Ajda ima isti dom), predlagala enaka pravila.", "2. vprašanje."),
       ("Maja: otrok potrebuje oba starša; hčere ne sme uporabiti za obračunavanje z bivšim možem.", "3. vprašanje."),
       ("Citat: »Zmogla je obvladati svoje razočaranje, jezo in žalost in rekla, da otrok potrebuje oba starša …«", "»Lahko bi jo uporabila za obračunavanje z mano, a ni napravila tega.« je le delno ustrezen."),
       "## Sklep: povzetek, mnenje, presoja s primerom (po 2)",
       ("Povzetek: ločitev je za starše boleča, a z zrelim dogovorom otrok ohrani oba.", ""),
       ("Mnenje: očetovi strahovi so razumljivi in kažejo, kako mu je mar; ljubezni ne meri v ugajanju.", ""),
       ("Presoja s primerom: otrok ločenih staršev, ki se spoštljivo dogovarjata, je bolj umirjen kot otrok, ki je vpet v spor; opišeš primer iz okolice.",
        "Primer opišeš, ne le omeniš."),
       (None, "Vsaj 400 besed, uvod–jedro–sklep v odstavkih.")],
      "Po navodilih RIC: zvrst, povzetek; razlaga očetove skrbi (razvajanje ali odtujitev hčere), hvaležnosti Maji (stik z Ajdo, stanovanje, "
      "enaka pravila) in Majinega spoznanja (otrok potrebuje oba starša); citat »Zmogla je obvladati svoje razočaranje, jezo in žalost in rekla, "
      "da otrok potrebuje oba starša …«; povzetek, mnenje o očetovih strahovih, presoja s primerom; členitev, jezik.",
      "knjizevnost_druga_polovica"),
    I("samostojna", "Ivan Cankar: MOJE ŽIVLJENJE (odlomek)",
      "Učiteljica pošlje dečka k nadučitelju, ki ga s sladkim, a strašnim glasom obtoži, da je porezal mlada drevesca ob poti. Deček zanika, "
      "nadučitelj ga ima za lažnivca, ker noče povedati, kdo je bil. Zaklenejo ga čez poldne; žalost se spremeni v divji srd, razbije tablico, "
      "raztrga papir in nazadnje izmučen zaspi. Zaklenejo ga tudi naslednji dan.",
      "Ivan Cankar: Moje življenje. Ljubljana: Mladinska knjiga, 1973, str. 65–66",
      "Opredelite odlomek glede na književno zvrst in ga povzemite. Izberite problem oziroma prvino odlomka in ga/jo razložite. Razlago utemeljite s "
      "primerom iz odlomka. Povzemite ugotovitve in napišite svoje mnenje o problemu oziroma prvini v odlomku in na splošno. Mnenje utemeljite s "
      "primerom iz lastnih ali tujih izkušenj ali iz kakega drugega književnega besedila. Svoje besedilo ustrezno členite, pri pisanju upoštevajte "
      "pravopisna in slovnična pravila ter slogovno ustreznost. Interpretacijo lahko tudi izvirno naslovite.",
      ["## Uvod: zvrst (2) in povzetek (4)",
       ("Epika: avtobiografska kratka proza (Cankarjeve črtice o otroštvu), prvoosebni pripovedovalec, dialog.", ""),
       ("Nedolžnega dečka obtožijo, da je porezal drevesca; ker zanika in ne izda drugega, ga kaznujejo z zapiranjem; v samoti ga zgrabi bes.", ""),
       "## Jedro: problem (3), razlaga (3), citat (2)",
       ("Problem: krivica.", "Osrednji problem 3 točke; nasilje močnejšega, nemoč posameznika 2; kaznovanje le 1."),
       ("Razlaga: nadučitelj je v naprej prepričan o krivdi, dečkovo zanikanje šteje za laž, molk o drugem za zakrknjenost; otrok se ne more braniti, "
        "krivica se v njem spremeni v srd.", ""),
       ("Citat: »Saj ne lažem, saj jih res nisem!« ali »Jaz jih nisem; ne vem, kdo da jih je!«", ""),
       "## Sklep: povzetek, mnenje, presoja, primer (po 2)",
       ("Povzetek: odrasli z oblastjo nad otrokom ravna krivično in ga rani.", ""),
       ("Mnenje: kazen brez dokazov je nedopustna; dečkova zvestoba (ne bi izdal) je vredna spoštovanja.", ""),
       ("Presoja: krivica najbolj boli nemočne; danes imajo učenci več pravic (pritožba, zagovor).", ""),
       ("Primer: opišeš, ko so koga krivo obdolžili v razredu, ali primer iz drugega besedila (npr. Cankarjeva Skodelica kave).", "")],
      "Po navodilih RIC: zvrst, povzetek; osrednji problem krivica (2 točki za moč nadvlade, nasilje močnejšega, nemoč posameznika), jasna razlaga "
      "in ustrezen citat (»Saj ne lažem, saj jih res nisem!«, »Jaz jih nisem; ne vem, kdo da jih je!«); povzetek, mnenje, splošna presoja s "
      "primerom; členitev, jezik.",
      "knjizevnost_prva_polovica"),
]
