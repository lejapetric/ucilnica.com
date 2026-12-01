# Slovenščina, poklicna matura, zimski rok 2021 (februar 2022; P213-A101-1-1, P213-A101-1-2). Naloge RIC, rešitve po navodilih
# za ocenjevanje P213-A101-1-3; razlage in načrti interpretacij so naši.
LETO, ROK, DATUM = 2021, "zimski", "torek, 1. februar 2022"
_R = "https://www.ric.si/mma/"
RIC = {1: _R + "P213-A101-1-1.pdf/2022040612531419/?m=1649242394", 2: _R + "P213-A101-1-2.pdf/2022040612531512/?m=1649242395",
       "ocenjevanje": _R + "P213-A101-1-3.pdf/2022040612531547/?m=1649242395"}

PRILOGA = ("Želim nekaj vrniti temu planetu",
           "Larisa Daugul, 6. oktober 2018 (rubrika Prostovoljci med nami); fotografija: MMC RTV SLO/Maja Ikanović",
           "Prirejeno po spletni strani RTV SLO",
           "Besedilo predstavi 19-letno Greenpeaceovo prostovoljko Anastazijo Zajec, ki v projektu Sprehodi (od 2016, Ljubljana in Maribor) vodi "
           "ljudi po poteh podnebnih sprememb. Pod mednaslovi opiše postanke pred Termoelektrarno in toplarno Ljubljana (premog, prihodnost "
           "sončne in vetrne energije, sončni paneli na šolah), na Trgu republike (mesto je ponoči do 12 stopinj toplejše) in v Tivoliju (drevesa "
           "znižujejo temperaturo, stres in krvni tlak) ter njeno pot h Greenpeaceu (prijateljica, mednarodna matura, študij medicine). "
           "Ob besedilu je fotografija prostovoljke.")

POLA1 = [
    N(["razclemba", "sporazumevanje"],
      "Ustrezno dopolnite povedi.\n\n//Izhodiščno besedilo, ki ga je napisala ……, je bilo objavljeno dne …… . Fotografijo zanj je prispevala …… . "
      "Ta nebesedna prvina bralcem omogoča, da …… .//",
      [P(2, "", [("!Larisa Daugul; 6. 10. 2018; Maja Ikanović; si lažje predstavljajo prostovoljko Anastazijo", "4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")])]),
    N(["razclemba", "publicisticna"],
      "V vsaki vrstici podčrtajte pravilni odgovor ob poševnicah.\n\n//Izhodiščno besedilo je publicistično / poljudnoznanstveno / strokovno. "
      "Objavljeno je bilo v časopisu / v knjigi / na spletu.//",
      [P(1, "", [("!publicistično; na spletu", "Točka za obe.")])]),
    N(["publicisticna"],
      "Ali je izhodiščno besedilo intervju? Obkrožite pravilni odgovor (DA / NE) in ga utemeljite v povedi/povedih.",
      [P(2, "", [("!NE. Avtorica Anastaziji ne postavlja vprašanj, besedilo ni sestavljeno iz vprašanj in odgovorov.", "1 za odgovor z utemeljitvijo, 1 za jezik.")])]),
    N(["knjizni", "neknjizni"],
      "Rešite nalogo o socialnih jezikovnih zvrsteh.",
      [P(1, "V kateri socialni jezikovni zvrsti je napisano izhodiščno besedilo?\n\nA v knjižnem pogovornem jeziku\nB v knjižnem zbornem jeziku\n"
            "C v pokrajinskem pogovornem jeziku", [("!B", "")]),
       P(1, "V katerem govornem položaju ni treba uporabljati knjižnega zbornega jezika? Obkrožite dva.\n\nA prispevek o Anastaziji Zajec v lokalnem časopisu\n"
            "B klepet z njo med sprehodom po mestu\nC uradna zahvala za obisk na šoli\nČ priprave na okroglo mizo o podnebnih spremembah\n"
            "D govorni nastop o prostovoljcih med nami",
         [("!B, Č", "Zasebni, neuradni položaji. Točka za obe.")]),
       ]),
    N(["publicisticna", "povezanost"],
      "Kako je naslov rubrike (//Prostovoljci med nami//) povezan s temo besedila? Odgovorite v povedi/povedih.",
      [P(2, "", [("!V rubriki predstavljajo prostovoljce, besedilo pa govori o Greenpeaceovi prostovoljki Anastaziji Zajec.", "1 za pomen, 1 za jezik.")])]),
    N(["razclemba"],
      "Obkrožite DA, če je trditev v skladu z izhodiščnim besedilom, ali NE, če ni.\n\n– Fosilna goriva so med največjimi onesnaževalci okolja v Sloveniji. DA / NE\n"
      "– V prihodnje lahko pričakujemo dvig poletne temperature za najmanj 3 °C. DA / NE\n– Mesta so poleti toplejša zaradi zgoščene infrastrukture. DA / NE\n"
      "– Anastazija je že kot osnovnošolka sodelovala z Greenpeaceom. DA / NE\n"
      "– V okviru projekta Sprehodi Anastazija vodi obiskovalce po Ljubljani in Mariboru. DA / NE\n– Anastazija je h Greenpeaceu pripeljala tudi svojo prijateljico. DA / NE",
      [P(3, "", [("!DA, DA, DA, NE, NE, NE", "Pri Greenpeaceu je tri leta (od 16. leta); vodi po Ljubljani; prijateljica je pripeljala njo. "
                                              "6 pravilnih 3 točke, 5 ali 4 pravilne 2 točki, 3 ali 2 pravilni 1 točka.")])]),
    N(["razclemba"],
      "Odgovorite na vprašanja o projektu Sprehodi.\n\nKdo je projekt zasnoval?\nKje se izvaja?\nZakaj prav tam?\nKaj je namen projekta?",
      [P(2, "", [("!Greenpeace s prostovoljci; v Ljubljani in Mariboru; ker se mesta segrevajo bolj kot podeželje; opozoriti na resnost segrevanja ozračja",
                  "4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")])]),
    N(["razclemba"],
      "V izhodiščnem besedilu so omenjene tri lokacije, na katerih se Anastazija Zajec ustavi med sprehodom po Ljubljani. Napišite jih in navedite "
      "razlog, zakaj se ustavi prav tam.",
      [P(None, tabela(["Lokacija", "Razlog"], [["……", "……"], ["……", "……"], ["……", "……"]])),
       P(3, "", [("!Termoelektrarna in toplarna Ljubljana – kurjenje premoga; Trg republike – pregreti tlakovci; park Tivoli – drevesa znižajo temperaturo",
                  "Po 1 točka za lokacijo z razlogom.")])]),
    N(["razclemba"],
      "Kako urbani gozdovi učinkujejo na človeka? Navedite tri učinke.",
      [P(2, "", [("!znižujejo stres in krvni tlak; zvišujejo raven energije; krepijo psihično in fizično zdravje", "Tudi: blažijo onesnaženje in hrup. "
                                                                                                               "3 pravilne 2 točki, 2 ali 1 pravilna 1 točka.")])]),
    N(["razclemba"],
      "Anastazija pravi, da bi planetu, na katerem živi, rada nekaj vrnila. V povedi/povedih razložite, kaj je tisto, kar vrača planetu.",
      [P(2, "", [("!Kot prostovoljka ljudi ozavešča o podnebnih spremembah in jih opozarja na segrevanje ozračja.", "1 za pomen, 1 za jezik.")])]),
    N(["razclemba"],
      "Ali bi se tudi sami kot prostovoljci pridružili Greenpeaceu? Svoj odgovor utemeljite v povedi/povedih.",
      [P(2, "", [("!Pridružil bi se, saj si želim čistejše okolje in rad delam z ljudmi.", "1 za utemeljeno mnenje, 1 za jezik.")])]),
    N(["razclemba", "pomenska_razmerja"],
      "Preberite 3. odstavek (//Bodo poletja toplejša …//) in rešite nalogo.",
      [P(1, "Kako bi lahko po Anastazijinem mnenju šole pripomogle k zmanjšanju onesnaževanja?",
         [("!Na strehe bi lahko namestile sončne panele in uporabljale sončno energijo.", "")]),
       P(2, "Vpišite ustrezne podpomenke: viri energije → …… (dva obnovljiva) in fosilna goriva → …… .",
         [("!sončna energija (sonce); vetrna energija (veter); premog", "3 pravilne 2 točki, 2 ali 1 pravilna 1 točka.")]),
       ]),
    N(["slovarji", "prevzete"],
      "Preberite slovarska sestavka in rešite nalogo.",
      [P(None, "", slika=slovar(
          "**globálen** -lna -o prid. (ȃ) publ.\n1. celoten, skupen: //globalni prejemki; globalna površina gozdov// /…/\n2. približno podan, okviren, "
          "splošen: //razpolagamo samo z globalnimi podatki// /…/\n3. nanašajoč se na vso zemljo, ves svet: //sistem globalne televizije// /…/\n"
          "♦ soc. //globalna družba// /…/; šol. //globalni pouk// /…/")),
       P(None, "", slika=slovar(
          "**globȃlen** -lna prid. ‛celoten, vse obsegajoč, svetoven’ (20. stol.). Tujka, prevzeta in prilagojena prek nem. //global// iz frc. //global// "
          "v enakih pomenih, kar je izpeljano iz frc. //globe// ‛zemeljska krogla’, to pa je izposojeno iz lat. //globus// ‛krogla’.")),
       P(1, "Kateri podatki prevladujejo v slovarskih sestavkih?\n\n…… prvi sestavek\n…… drugi sestavek\n\n1 izgovoru besede\n2 pomenu besede\n"
            "3 rabi besede v frazemih\n4 izvoru besede\n5 tujejezičnih ustreznicah", [("!2; 4", "Točka za obe.")]),
       P(1, "Kaj pomeni besedna zveza //globalno segrevanje//? Pomagajte si s slovarskim sestavkom.", [("!segrevanje vse Zemlje (celega sveta)", "3. pomen.")]),
       P(2, "Obkrožite DA, če je trditev pravilna, ali NE, če ni.\n\nBeseda globalen\n– je pregibna. DA / NE\n– je enopomenka. DA / NE\n"
            "– se lahko uporablja v terminih. DA / NE\n– je prevzeta. DA / NE",
         [("!DA, NE, DA, DA", "Trije pomeni; soc., šol. 4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")]),
       ]),
    N(["naglas", "besedne_vrste"],
      "V vsaki dvojici besed izberite pravilno mesto naglasa in besedi določite tudi besedno vrsto.\n\n//V mestih je poleti bolj vroče kot na podeželju.//\n"
      "//Greje nas toplo sonce.//",
      [P(3, "", [("!póleti – prislov; tôplo – pridevnik", "4 pravilne 3 točke, 3 ali 2 pravilne 2 točki, 1 pravilna 1 točka.")])]),
    N(["glagol"],
      "Osebnim glagolskim oblikam v posameznih stavkih določite glagolski čas.\n\n//Najprej ni bila prepričana,\nda ji bo všeč.\n"
      "Z Greenpeaceom namerava sodelovati tudi v prihodnje.//",
      [P(2, "", [("!preteklik; prihodnjik; sedanjik", "3 pravilne 2 točki, 2 ali 1 pravilna 1 točka.")])]),
    N(["glagol"],
      "Glagole v oklepajih postavite v velelnik, in sicer v 2. osebi množine.\n\n//Ne …… (uporabljati) fosilnih goriv in ne …… (kuriti) s premogom. "
      "Na strehe …… (dati) sončne panele. V vročih dneh …… (iti) v gozd.//",
      [P(2, "", [("!uporabljajte; kurite; dajte; pojdite", "4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")])]),
    N(["podredje"],
      "Na črte vstavite ustrezne podredne veznike, tako da bodo povedi v skladu z izhodiščnim besedilom.\n\n"
      "//V termoelektrarnah še vedno kurimo premog, …… ta v ozračje spušča največ CO2.\nOkolje, v katerem bivamo, bo čistejše, …… čim prej opustimo rabo "
      "fosilnih goriv.\nPodnebne spremembe najbolj čutijo prebivalci mest, …… se tam ponoči ne shladi.\nAnastazija Zajec je delala kot prostovoljka, …… "
      "se je pripravljala na maturo.//",
      [P(2, "", [("!čeprav; če; ker; medtem ko", "4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")])]),
    N(["stavcni_cleni"],
      "V povedi podčrtajte stavčne člene.\n\n//Podnebne spremembe najbolj občutimo prebivalci mest.//",
      [P(2, "", [("!Podnebne spremembe = predmet; najbolj = prislovno določilo (načina, mere); občutimo = povedek; prebivalci mest = osebek",
                  "4 pravilni 2 točki, 3 ali 2 pravilna 1 točka.")])]),
    N(["povezanost", "besedne_vrste"],
      "Rešite nalogo o navezovanju.\n\n//H Greenpeaceu je Anastazijo pred tremi leti pripeljala prijateljica. Najprej ni bila prepričana, da **ji** bo všeč.//",
      [P(1, "Na kateri podatek iz prve povedi se navezuje označena beseda?", [("!na Anastazijo", "")]),
       P(1, "Označena beseda je\nA predlog\nB veznik\nC zaimek\nČ členek", [("!C", "Osebni zaimek v dajalniku.")]),
       ]),
    N(["pretvorbe", "locila"],
      "Preberite poved in rešite nalogo.\n\n//»Ostala pa sem, ker želim temu planetu nekaj vrniti,« doda Anastazija.//",
      [P(1, "Katera oblika poročanega govora je uporabljena v povedi? (premi govor / odvisni govor)", [("!premi govor", "")]),
       P(2, "Poved pretvorite v drugo obliko poročanega govora.\n\n//Anastazija doda, …… .//",
         [("!da je ostala, ker želi temu planetu nekaj vrniti", "Prva oseba → tretja. 1 za pretvorbo, 1 za jezik.")]),
       ]),
    N(["zacetnica"],
      "V vsaki vrstici podčrtajte pravopisno pravilno rešitev.\n\n//Anastazija Zajec je Greenpeaceova / greenpeaceova prostovoljka.\n"
      "Mlada greenpeaceovka / Greenpeaceovka je začela študirati medicino.\nMladi se pogosto navdušujejo nad greenpeaceovskimi / Greenpeaceovskimi idejami.//",
      [P(2, "", [("!Greenpeaceova; greenpeaceovka; greenpeaceovskimi", "Svojilni pridevnik iz lastnega imena ohrani veliko začetnico; prebivalsko-pripadnostna "
                                                                       "imena in vrstni pridevniki so z malo. 3 pravilne 2 točki, 2 ali 1 pravilna 1 točka.")])]),
    N(["odprta", "publicisticna"],
      "Napišite poročilo.\n\nZamislite si, da ste Matej/Mateja Krajnc, dijak/dijakinja Srednje poklicne in tehniške šole Murska Sobota. V okviru "
      "raziskovalnega projekta Ni planeta B ste bili na ekskurziji v Ljubljani. Po mestu ste se sprehodili s prostovoljko Anastazijo Zajec, ki vam je "
      "predstavila posledice podnebnih sprememb v naši prestolnici. Za šolski časopis napišite poročilo. Pomagajte si z izhodiščnim besedilom, dodajte "
      "pa še kakšno zanimivo izkušnjo. Vaše besedilo naj obsega najmanj 100 besed.",
      [P(12, "", ["## Ustreznost besedilni vrsti (2 točki)",
                  ("Tematski naslov (ne le »Poročilo«) in podpis.", "1 točka."),
                  ("Obseg (vsaj 90 besed) in odstavki.", "1 točka."),
                  "## Vsebina (6 točk)",
                  ("Podatki o dogodku: kaj (sprehod, projekt Ni planeta B), kje in kdaj, kdo je vodil, kdo se je udeležil.", "4 podatki 3 točke, 3 ali 2 podatka 1 točka."),
                  ("Potek: vsaj dve postaji in dogajanje na njih.", "Do 2 točki."),
                  ("Posebna zanimivost, izjava ali vzdušje.", "1 točka."),
                  "## Jezik in slog (4 točke)",
                  ("Jezikovna pravilnost: vsake 3 napake −1 točka.", "Do 2 točki."),
                  ("Slog: natančnost, preteklik, brez ponavljanja, brez prvin uradnega pisma in brez »Sem Matej Krajnc«.",
                   "Do 2 točki; le, če je za vsebino vsaj 3 točke."),
                  ("!Poročilo z naslovom, podatki o ekskurziji, potekom po postajah in zanimivostjo.", "Druga besedilna vrsta 0 točk.")])]),
]

PRIMER_TVORBA = """**PO PREGRETI LJUBLJANI**

V petek, 18. 6. 2021, smo se dijaki Srednje poklicne in tehniške šole Murska Sobota v okviru raziskovalnega projekta Ni planeta B odpravili na ekskurzijo v Ljubljano.

Popoldne smo se z Anastazijo Zajec, prostovoljko pri Greenpeaceu, sprehodili po mestu, ki se občutno pregreva. Najprej smo se ustavili pred Termoelektrarno in toplarno Ljubljana, kjer nas je opozorila, da v Sloveniji še vedno kurimo premog. Na Trgu republike smo sami občutili, kako iz tlakovcev puhti vročina. Pravo olajšanje smo doživeli pod krošnjami v Tivoliju, kjer je zaradi dreves občutno hladneje. Tako smo izvedeli, kako pomembna so v mestu drevesa in parki.

Med sprehodom nam je Anastazija povedala nekaj o sebi in nas prepričala, da smo vsi odgovorni za planet, na katerem živimo. Dva sošolca sta se še isti dan pozanimala, kako bi lahko postala prostovoljca.

Matej Krajnc"""

POLA2 = [
    I("vodena", "Jani Virk: BREZ IMENA (odlomek, Kaj naj sploh reče?)",
      "Ločeni oče po dolgem molku sina pokliče in na dolgo govori o noseči prijateljici, poslu, kreditu in odpovedanih skupnih počitnicah, sina pa "
      "ne povabi k sebi. Sin molči in tiho mrmra; razpet je med spoznanjem, da ima očeta najraje na svetu, in da je oče beden lažnivec. Ko oče "
      "prekine, čuti, da se je med njima nekaj nepreklicno končalo.",
      "Jani Virk: Brez imena. Ljubljana: Mladinska knjiga, 2018, str. 56–57",
      ["Opredelite odlomek glede na književno zvrst in ga povzemite.",
       "Razložite problem v odlomku: Katere okoliščine so vplivale na to, da se je odnos med očetom in sinom spremenil? Kakšna je njuna komunikacija − "
       "kako se sin odziva na očetovo zgovornost? Zakaj? Citirajte del povedi, v katerem se odražata dve nasprotni sinovi spoznanji o očetu.",
       "Povzemite ugotovitve in izrazite svoje mnenje o komunikaciji med sinom in očetom. Ob primeru iz življenja presodite, zakaj so za dobre "
       "medčloveške odnose potrebni iskreni pogovori.",
       "Svoje besedilo ustrezno členite, pri pisanju upoštevajte slovnična in pravopisna pravila ter slogovno ustreznost."],
      ["## Uvod: zvrst (2) in povzetek (4)",
       ("Epika: roman, pripovedovalec v 3. osebi, dolge povedi, notranji pogled v sina.", ""),
       ("Telefonski pogovor: oče govori o vsem drugem, le ne o tem, kdaj se bosta videla; sin razočarano molči.", ""),
       "## Jedro: razlaga (3 × 2) in citat (2)",
       ("Okoliščine: ločitev staršev, očetova nova partnerka in otrok, finančne težave, neizpolnjene obljube.", "1. vprašanje."),
       ("Komunikacija: oče z zgovornostjo prikriva krivdo, sin molči in le mrmra.", "2. vprašanje."),
       ("Zakaj: sin je ponosen in prizadet, ne želi prositi za pozornost; razočaran je.", "3. vprašanje."),
       ("Citat: »… v njem sta se kaotično prepletali dve nasprotni spoznanji …, da je oče človek, ki ga je imel najraje na svetu, in da je hkrati ta njegov oče najbolj beden lažnivec.«", ""),
       "## Sklep: povzetek, mnenje, presoja s primerom (po 2)",
       ("Povzetek: veliko besed, a nič resničnega pogovora.", ""),
       ("Mnenje: oče bi moral iskreno povedati, zakaj se ni oglasil; sin bi lahko vprašal.", ""),
       ("Presoja s primerom: iskren pogovor gradi zaupanje; izogibanje odtuji; opišeš primer.", "Primer opišeš."),
       (None, "Vsaj 400 besed, uvod–jedro–sklep v odstavkih.")],
      "Po navodilih RIC: zvrst, povzetek; razlaga okoliščin (nova družina, težave), komunikacije (očetova zgovornost, sinov molk) in razloga; citat "
      "»… v njem sta se kaotično prepletali dve nasprotni spoznanji …«; povzetek, mnenje o komunikaciji, presoja s primerom; členitev, jezik.",
      "knjizevnost_druga_polovica"),
    I("samostojna", "Samo Rugelj: RESNICA IMA TVOJE OČI (odlomek)",
      "Zakonca Miha in Mija na pohodu debatirata o vnukih. On trdi, da naj se stari starši z vnuki ukvarjajo le, kolikor želijo, saj je skrb "
      "za otroke obveza staršev, in prizna, da mu ni prav, da vnuka prideta med prazniki. Mija meni, da je to sebično in da je logično pomagati "
      "otrokom, če potrebujejo pomoč.",
      "Samo Rugelj: Resnica ima tvoje oči. Maribor: Litera, 2018, str. 21–22",
      "Opredelite odlomek glede na književno zvrst in ga povzemite. Izberite problem oziroma prvino odlomka in ga/jo razložite. Razlago utemeljite s "
      "primerom iz odlomka. Povzemite ugotovitve in napišite svoje mnenje o problemu oziroma prvini v odlomku in na splošno. Mnenje utemeljite s "
      "primerom iz lastnih ali tujih izkušenj ali iz kakega drugega književnega besedila. Svoje besedilo ustrezno členite, pri pisanju upoštevajte "
      "pravopisna in slovnična pravila ter slogovno ustreznost. Interpretacijo lahko tudi izvirno naslovite.",
      ["## Uvod: zvrst (2) in povzetek (4)",
       ("Epika (roman), odlomek je pretežno dialog.", ""),
       ("Zakonca med vzponom razpravljata o obveznostih starih staršev do vnukov in se ne strinjata.", ""),
       "## Jedro: problem (3), razlaga (3), citat (2)",
       ("Problem: obveznosti starih staršev do vnukov.", "Osrednji problem 3 točke; obveznosti staršev 2; prosti čas upokojencev 1."),
       ("Razlaga: Miha želi po letih skrbi za otroke čas zase; Mija vidi pomoč družini kot samoumevno.", ""),
       ("Citat: »Ukvarjati se z otroki je obveza njihovih staršev, ne pa starih staršev.« ali »To je egoistično!«", ""),
       "## Sklep: povzetek, mnenje, presoja, primer (po 2)",
       ("Povzetek: dva pogleda na vlogo starih staršev.", ""),
       ("Mnenje: stari starši imajo pravico do svojega časa, a pomoč v sili je del družinske povezanosti.", ""),
       ("Presoja: danes stari starši pogosto pomagajo pri varstvu, kar razbremeni starše.", ""),
       ("Primer: opišeš svoje izkušnje s starimi starši.", "")],
      "Po navodilih RIC: zvrst, povzetek; osrednji problem obveznosti starih staršev do vnukov oz. odnos med starimi starši in vnuki (2 točki za "
      "obveznosti staršev, odnos starši–otroci), razlaga in citat (»Ukvarjati se z otroki je obveza njihovih staršev, ne pa starih staršev.«); "
      "povzetek, mnenje, presoja s primerom; členitev, jezik.",
      "knjizevnost_druga_polovica"),
]
