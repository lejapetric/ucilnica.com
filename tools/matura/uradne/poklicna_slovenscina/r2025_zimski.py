# Slovenščina, poklicna matura, zimski rok 2025 (februar 2026; P253-A101-1-1, P253-A101-1-2). Naloge RIC, rešitve po navodilih
# za ocenjevanje P253-A101-1-3; razlage in načrti interpretacij so naši.
LETO, ROK, DATUM = 2025, "zimski", "ponedeljek, 2. februar 2026"
_R = "https://www.ric.si/mma/"
RIC = {1: _R + "P253-A101-1-1.pdf/2026040913332670/?m=1775734406", 2: _R + "P253-A101-1-2.pdf/2026040913332694/?m=1775734406",
       "ocenjevanje": _R + "P253-A101-1-3.pdf/2026040913332612/?m=1775734406"}

PRILOGA = ("Knjiga, posvečena pasjim prijateljem",
           "Manca Ahčin, 26. avgust 2023",
           "Prirejeno po spletnem portalu STAznanost (znanost.sta.si)",
           "Besedilo predstavi knjigo etimologa Marka Snoja Imena slovenskih psov: sestavo knjige, vrste in najpogostejša pasja imena, "
           "najstarejša znana pasja imena, frazeme s psom in psa v ljudskem slovstvu. Ob besedilu je fotografija avtorja s psoma Lamom in Mokoš.")

POLA1 = [
    N(["razclemba", "sporazumevanje"],
      "Dopolnite povedi s podatki o okoliščinah sporočanja.\n\n//Besedilo avtorice …… je bilo objavljeno dne …… na spletni strani …… . "
      "Besedilo je posebej zanimivo za bralce, ki …… .//",
      [P(2, "", [("!Mance Ahčin; 26. avgusta 2023; STAznanost (znanost.sta.si); imajo radi pse (jih zanima etimologija)",
                  "Pazi na sklon: avtorice Mance Ahčin, dne 26. avgusta. 4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")])]),
    N(["razclemba", "publicisticna"],
      "Kaj je avtorico spodbudilo, da je napisala besedilo?",
      [P(1, "", [("!Izid knjige (slovarja) Marka Snoja Imena slovenskih psov.", "Povod za besedilo je novost – nova knjiga.")])]),
    N(["razclemba", "povezanost"],
      "Rešite nalogo o temi in podtemah izhodiščnega besedila.",
      [P(1, "Imenujte temo besedila.", [("!Knjiga Marka Snoja Imena slovenskih psov.", "")]),
       P(2, "Kako si v izhodiščnem besedilu sledijo podteme? Na črtice napišite številke od 1 do 5.\n\n"
            "…… najstarejša znana pasja imena\n…… povezanost psa in človeka\n…… sestava knjige Imena slovenskih psov\n"
            "…… pes v slovenskem ljudskem izročilu\n…… najpogostejša pasja imena pri nas",
         [("!4; 1; 2; 5; 3", "Vrstni red odstavkov: vez pes–človek, sestava knjige, pasja imena, zgodovina imen, frazemi in ljudsko izročilo. "
                             "5 pravilnih 2 točki, 4 ali 3 pravilne 1 točka.")]),
       P(1, "Kako je s temo izhodiščnega besedila povezana fotografija?",
         [("!Na fotografiji je avtor knjige Marko Snoj s svojima psoma.", "")]),
       ]),
    N(["razclemba", "publicisticna"],
      "Kateri trditvi o izhodiščnem besedilu sta pravilni? Označite ju z X.\n\n…… Besedilo je umetnostno.\n…… Besedilo je prikazovalno.\n"
      "…… Besedilo je ocena knjige.\n…… Besedilo je prevladujoče opisovalno.\n…… Zadnji odstavek je povzetek celotnega besedila.",
      [P(1, "", [("!Besedilo je prikazovalno. Besedilo je prevladujoče opisovalno.",
                  "Predstavi knjigo, ne vrednoti je (ni ocena). Točka le za obe; več kot dve oznaki 0 točk.")])]),
    N(["razclemba"],
      "Določite vrsto besedila glede na ubeseditveno stališče tako, da podčrtate pravilno rešitev ob poševnici in poved dopolnite z utemeljitvijo.\n\n"
      "//Izhodiščno besedilo je prevladujoče subjektivno / objektivno, saj …… .//",
      [P(1, "", [("!objektivno, saj avtorica navaja zgolj dejstva in ne razkriva svojega mnenja.", "Točka za izbiro in utemeljitev skupaj.")])]),
    N(["strokovna", "razclemba"],
      "Rešite nalogo o knjigi Imena slovenskih psov.",
      [P(2, "Kaj iz izhodiščnega besedila izvemo o vsebini knjige? Obkrožite tri pravilne odgovore.\n\nKnjiga govori o\nA komunikaciji med psom in "
            "človekom.\nB stalnih besednih zvezah, ki vsebujejo besedo pes.\nC telesnih značilnostih pasem, ki jih najdemo v Sloveniji.\n"
            "Č izvoru pogostih slovenskih pasjih imen.\nD pojavljanju psa v slovenskem filmu.\nE psih znanih Slovenk in Slovencev.",
         [("!A, B, Č", "Sporazumevanje pes–človek, frazemi, etimološka razlaga imen. 3 pravilne 2 točki, 2 ali 1 pravilna 1 točka.")]),
       P(2, "Med katera besedila spada knjiga Imena slovenskih psov? Obkrožite pravilno možnost in jo utemeljite z dvema dokazoma.\n\n"
            "A praktičnosporazumevalna besedila\nB uradovalna besedila\nC strokovna besedila\nČ publicistična besedila",
         [("!C; avtor je strokovnjak (etimolog); knjiga obravnava strokovne teme (izvor imen, jezikoslovna spoznanja)",
           "1 točka za izbiro, 1 za dve utemeljitvi.")]),
       ]),
    N(["razclemba"],
      "Obkrožite DA, če je trditev v skladu z izhodiščnim besedilom, oziroma NE, če ni.\n\n"
      "– Sobivanje psa in človeka je vplivalo na naš jezik. DA / NE\n– Knjiga Imena slovenskih psov je razdeljena na dva dela. DA / NE\n"
      "– Knjiga vsebuje tudi del literarnega besedila. DA / NE\n– Pes je najpogosteje tematizirana žival v slovenskem ljudskem izročilu. DA / NE\n"
      "– Pes se v ljudskih pesmih pojavlja pogosteje kot v ljudskih pripovedih. DA / NE",
      [P(2, "", [("!DA, DA, DA, NE, NE", "Odlomek iz Jurčičeve Deklice in psoglavcev; najpogostejša žival v folklori je ptica; pes je redek v pesmih, "
                                          "pogost v pripovedih. 5 pravilnih 2 točki, 4 ali 3 pravilne 1 točka.")])]),
    N(["razclemba"],
      "Psom, omenjenim v izhodiščnem besedilu, pripišite lastnika.\n\nAbutiju ……\nHarambaša ……\nMokoš in Lam ……\nSolidon ……",
      [P(2, "", [("!neki (neimenovani) faraon; plemiška družina Herberstein; Marko Snoj; teolog Janez Ludvik Schönleben",
                  "4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")])]),
    N(["razclemba"],
      "Ponovno preberite 4. odstavek (//Slovenska imena psov …//) in dopolnite preglednico z manjkajočimi vrstami slovenskih pasjih imen oziroma z njihovimi primeri.",
      [P(None, tabela(["Vrste imen", "Primeri"], [["……", "Lesi, Berni, Reks"], ["trendovska", "……, ……, ……"], ["……", "Pika, Muri, Sultan"]])),
       P(2, "", [("!imena za pse določene pasme (pasemska imena); Amy, Kan, Jack (Ajša); »zvezde stalnice« (stalno priljubljena imena)",
                  "Tri trendovska imena štejejo kot ena rešitev. 3 pravilne 2 točki, 2 pravilni 1 točka.")])]),
    N(["razclemba"],
      "Avtor knjige ugotavlja, da ljudje pse vse pogosteje dojemajo kot družinske člane in jim zato dajejo človeška imena. V smiselno povezanih "
      "povedih napišite, ali se strinjate s takim pojmovanjem psov in ali se vam uporaba človeških imen za pse zdi sprejemljiva. Svoje mnenje utemeljite.",
      [P(3, "", [("!Npr. Psi so zaradi zvestobe res kot družinski člani, zato si zaslužijo posebno mesto. Kljub temu se mi zdi bolje, da imajo pasja "
                  "imena, saj je pasjih imen veliko, človeška pa naj ostanejo ljudem.",
                  "1 za mnenje o dojemanju psov, 1 za mnenje o človeških imenih, 1 za jezik.")])]),
    N(["pomenska_razmerja", "povezanost"],
      "Da avtorica ne bi ponavljala besede //pes//, v besedilu uporablja različne izraze. V vsako polje v preglednici napišite po eno besedo ali "
      "besedno zvezo iz posameznega odstavka.",
      [P(None, tabela(["", "1. odstavek (Psi so za mnoge …)", "4. odstavek (Slovenska imena psov …)", "5. odstavek (Snoj se v uvodu …)"],
                      [["pes", "", "", ""]])),
       P(2, "", [("!štirinožni prijatelj (živali, ki so se odločile živeti z nami); kosmatinec; štirinožec",
                  "3 pravilne 2 točki, 2 ali 1 pravilna 1 točka.")])]),
    N(["locila", "pomen"],
      "Zakaj je avtorica v 4. odstavku (//Slovenska imena psov …//) besedno zvezo //zvezde stalnice// napisala v narekovajih?\n\n"
      "Besedna zveza je v narekovajih, ker je\nA narečna.\nB strokovni izraz.\nC uporabljena v prenesenem pomenu.\nČ dobesedni navedek.",
      [P(1, "", [("!C", "Imena niso prave zvezde; narekovaji opozarjajo na preneseni pomen.")])]),
    N(["samostalnik"],
      "Dopolnite besedilo tako, da samostalnike v oklepaju postavite v pravilno obliko.\n\n//Psi živijo v sožitju z ljudmi že več …… (tisočletje) in se na "
      "njihovo gostoljubje odzivajo z iskreno …… (hvaležnost). Tudi ljudje so se navadili na življenje s …… (pes) in jih sprejemajo kot čuvaje, "
      "prijatelje ali celo družinske člane. Danes pse najdemo v številnih slovenskih …… (dom).//",
      [P(2, "", [("!tisočletij; hvaležnostjo; psi; domovih", "Rodilnik mn. z vrivanjem -i-; orodnik; orodnik mn. (s psi); mestnik mn. z -ov-. "
                                                          "4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")])]),
    N(["frazemi"],
      "Frazeme iz izhodiščnega besedila povežite z njihovim pomenom.\n\n…… pasja bombica\n…… pasji dnevi\n…… pasja radost\n…… priti na psa\n\n"
      "1 finančno propasti\n2 uspeti v življenju\n3 čas hude vročine\n4 glinena kroglica z žveplom v papirčku, ki ob udarcu poči\n"
      "5 nenadoma prenehati govoriti\n6 navadna salama",
      [P(2, "", [("!4; 3; 6; 1", "4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")])]),
    N(["slovarji", "pomen"],
      "Preberite odlomek iz slovarskega sestavka in rešite nalogo.",
      [P(None, "", slika=slovar(
          "**ukrotíti** -ím dov., ukrótil (ī í)\n1. s svojim ravnanjem doseči, da se žival vede mirno, ubogljivo: //ukrotiti podivjanega žrebca; psa je "
          "lahko ukrotil le s palico / ukrotiti leva, tigra /// ekspr. //ukrotiti otroka, nagajivca//\n// nav. ekspr. s svojim ravnanjem doseči, da se "
          "zmanjša a) stopnja, silovitost pojavljanja: //ukrotiti divjanje vode; ogenj, požar se jim je posrečilo ukrotiti šele proti jutru// /…/ b) "
          "nasprotovanje koga: //ukrotiti nasprotnika// /…/\n2. nav. ekspr. obvladati, zadržati: //ukrotiti jezo, nemir, strast; ukrotiti svoje želje// /…/\n"
          "● ekspr. //plezalec je ukrotil nevarno steno// v nekaj urah preplezal; ekspr. //ta učenec bo enačbo hitro ukrotil// rešil")),
       P(1, "Dopolnite poved z naslovom jezikovnega priročnika, iz katerega je slovarski sestavek.\n\nSlovarski sestavek je iz …… .",
         [("!Slovarja slovenskega knjižnega jezika (SSKJ).", "")]),
       P(2, "Na vsako črtico napišite številko slovarskega pomena, v katerem je uporabljena beseda //ukrotiti//.\n\n"
            "//Ne le otroci, tudi mnogi odrasli težko ukrotijo svojo trmo.// ……\n//Psa ni ukrotil človek, ampak se je sam odločil za sobivanje z njim.// ……\n"
            "//Sunki vetra ogenj v hipu razplamtijo in ga je težko ukrotiti.// ……",
         [("!2; 1; 1", "Trma = čustvo (obvladati); žival; ogenj spada pod podpomen 1 a). 3 pravilne 2 točki, 2 ali 1 pravilna 1 točka.")]),
       P(2, "Obkrožite DA, če je trditev pravilna, oziroma NE, če ni.\n\n– Beseda //ukrotiti// ima v vseh oblikah naglas na istem samoglasniku. DA / NE\n"
            "– Oznaka //dov.// je podatek o glagolskem vidu. DA / NE\n– Drugi pomen besede //ukrotiti// je slogovno zaznamovan. DA / NE\n"
            "– Beseda //ukrotiti// se pojavlja v frazemih. DA / NE",
         [("!NE, DA, DA, DA", "ukrotíti – ukrótil (naglas se premakne); dov. = dovršnik; nav. ekspr.; frazemi za znakom ●. "
                              "4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")]),
       ]),
    N(["nepregibne", "besedne_vrste"],
      "Preberite poved in rešite nalogo.\n\n//Ljudje __pogosto__ izbirajo tovrstna imena.//",
      [P(1, "V katero besedno vrsto oz. podvrsto spada podčrtana beseda?\n\nA pridevnik.\nB prislov.\nC členek.\nČ medmet.",
         [("!B", "Pove, kako pogosto izbirajo – prislov pogostnosti.")]),
       P(2, "Napišite poljubno poved, v kateri boste podčrtano besedo uporabili kot drugo besedno vrsto.",
         [("!Piki je pogosto pasje ime.", "Pogosto ime = pridevnik srednjega spola. 1 za pomen, 1 za jezik.")]),
       ]),
    N(["pretvorbe", "glagol"],
      "Ali je spodnja poved tvorna ali trpna? Podčrtajte pravilni odgovor in napišite sopomensko poved v drugem načinu.\n\n"
      "//Lovski pes je bil upodobljen v olju na platnu okrog leta 1666.//\n\nPoved je tvorna / trpna.",
      [P(3, "", [("!trpna; Lovskega psa so upodobili v olju na platnu okoli leta 1666.",
                  "Trpnik je bil upodobljen; v tvorniku je pes predmet v tožilniku. 1 za določitev, 1 za pretvorbo, 1 za jezik.")])]),
    N(["stavcni_cleni", "pridevnik"],
      "Leve prilastke v besednih zvezah pretvorite v desne in obratno.",
      [P(None, tabela(["Besedna zveza z levim prilastkom", "Besedna zveza z desnim prilastkom"],
                      [["slovenski psi", ""], ["", "značilnosti pasem"], ["", "spremljevalci v življenju"]])),
       P(2, "", [("!psi v Sloveniji (psi Slovencev); pasemske značilnosti; življenjski spremljevalci",
                  "Samo pravopisno pravilne rešitve. 3 pravilne 2 točki, 2 ali 1 pravilna 1 točka.")])]),
    N(["podredje", "pretvorbe"],
      "Preberite dvostavčno poved in rešite nalogo.\n\n//Marko Snoj se zaveda, kako pomembna je vez med človekom in psom.//",
      [P(1, "Vprašajte se po odvisniku.", [("!Česa se zaveda Marko Snoj?", "Zavedati se česa – rodilnik.")]),
       P(1, "Poimenujte vrsto odvisnika.", [("!predmetni odvisnik", "")]),
       P(1, "Poved strnite v sopomensko enostavčno tako, da odvisnik pretvorite v stavčni člen.\n\n//Marko Snoj se zaveda …… .//",
         [("!pomembnosti vezi med človekom in psom", "")]),
       ]),
    N(["besedotvorje"],
      "Podčrtajte besedi, ki imata dvodelno besedotvorno podstavo.\n\n//sporazumevanje, štirinožen, planšarski, desetletje, tematiziran//",
      [P(1, "", [("!štirinožen, desetletje", "štiri + noga, deset + leto: zloženki iz dveh polnopomenskih besed. Točka za obe; več kot dve 0 točk.")])]),
    N(["locila", "podredje"],
      "V povedi vstavite manjkajoča ločila.\n\n//Ljudje se pogosto sprašujejo ali psi razumejo človeški jezik//\n"
      "//Psi lahko živijo z nami v stanovanju ali pa jim v bližini hiše postavimo pesjak//",
      [P(2, "", [("!Ljudje se pogosto sprašujejo, ali psi razumejo človeški jezik. Psi lahko živijo z nami v stanovanju ali pa jim v bližini hiše postavimo pesjak.",
                  "Odvisni vprašalni stavek ločimo z vejico, na koncu pika (ne vprašaj). Pred ločnim ali pa vejice ni. Brez napak 2, 1–2 napaki 1 točka.")])]),
    N(["odprta", "uradna"],
      "Napišite uradno pritožbo.\n\nZamislite si, da ste Gal/Gaja Trdina (Prešernova ulica 24, 9240 Ljutomer). Pri Založbi ZRC (Novi trg 2, 1000 "
      "Ljubljana) ste naročili slovar Marka Snoja Imena slovenskih psov. Ob prejemu pošiljke ste ugotovili, da je knjiga poškodovana, zato ste se jo "
      "odločili vrniti. V pritožbi navedite tudi, kaj pričakujete od založbe. Manjkajoče podatke si izmislite.",
      [P(12, "", ["## Zgradba (4 točke)",
                  ("Naslov sporočevalca in naslovnika, kraj in datum.", "2 točki; manjkajoči podatki ali napačna mesta 0."),
                  ("Zadeva z izraženo temo (Pritožba zaradi …) in nagovor (Spoštovani!).", "1 točka za obe prvini."),
                  ("Vljudnostni zaključek, pozdrav in podpis.", "1 točka za obe prvini."),
                  "## Vsebina (4 točke)",
                  ("Izrek pritožbe.", "1 točka."),
                  ("Okoliščine: kdaj in kako ste knjigo naročili in prejeli.", "1 točka."),
                  ("Vzrok nezadovoljstva: opis poškodbe, knjiga je neuporabna.", "1 točka."),
                  ("Predlog: zamenjava knjige ali vračilo denarja.", "1 točka."),
                  "## Jezik in slog (4 točke)",
                  ("Jezikovna pravilnost: vsaki 2 napaki −1 točka.", "Do 2 točki."),
                  ("Slog: resnični podatki, spoštljiv nagovor in pozdrav (ne Dragi …), brez ponavljanja in zastranitev, objektivnost.",
                   "Do 2 točki; le, če je za vsebino vsaj 2 točki."),
                  ("!Uradna pritožba z glavo, zadevo, izrekom pritožbe, okoliščinami, vzrokom, predlogom rešitve, pozdravom in podpisom.",
                   "Druga besedilna vrsta 0 točk.")])]),
]

PRIMER_TVORBA = """Gal Trdina
Prešernova ulica 24
9240 Ljutomer

Ljutomer, 2. 2. 2026

Založba ZRC
Novi trg 2
1000 Ljubljana

**Pritožba zaradi prejema poškodovane knjige**

Spoštovani!
@@
Pišem vam, ker je bila knjiga Imena slovenskih psov, ki sem jo 20. 1. 2026 naročil in plačal na vaši spletni strani, ob dostavi poškodovana.

Knjigo je 27. 1. 2026 dostavil uslužbenec Pošte Slovenije. Pošiljko sem prevzel osebno. Nobeden od naju ni opazil, da bi bilo z ovojnico kaj narobe. Toda ko sem pošiljko odprl, se je izkazalo, da so bile platnice knjige in večina notranjih strani strgane in popacane. Knjiga je bila gotovo poškodovana, preden je bila poslana na moj naslov.

S tem dopisom se pritožujem zaradi vašega malomarnega ravnanja in vam poškodovani slovar vračam. Prosim, da mi pošljete nov, nepoškodovan izvod ali pa mi vrnete denar. Ob tem vam svetujem, da v prihodnje pred pošiljanjem preverite, ali so knjige v brezhibnem stanju.
@@
V upanju, da boste svojo napako popravili, vas lepo pozdravljam.

Gal Trdina"""

POLA2 = [
    I("vodena", "Rudi Mlinar: NEMIRNI DUH: ROMAN O LOVRU KUHARJU - PREŽIHOVEM VORANCU (odlomek, Knjige)",
      "Mladi Voranc, ki hlastno bere vse knjige, ki jih dobi, sanja o drugačnem svetu (gospoda, tovarne, rudarji). Spomni se pogovora staršev: "
      "mama ga podpira, ker tako rad bere, oče pa ji očita, da ga je »zastrupila« s pripovedovanjem zgodb, in odloči, da bo Voranc kot močan "
      "pomočnik ostal na kmetiji, v šolo pa naj gre brat Lojz.",
      "Rudi Mlinar: Nemirni duh: roman o Lovru Kuharju - Prežihovem Vorancu. Celovec: Mohorjeva, 2022, str. 12–13",
      ["Opredelite odlomek glede na književno zvrst in ga povzemite.",
       "Razložite problem v odlomku: Zakaj knjige Vorancu veliko pomenijo? Zakaj mama podpira sinove želje in zakaj ji oče nasprotuje? Citirajte "
       "poved, ki izraža razlog za očetovo nasprotovanje mami.",
       "Povzemite ugotovitve in izrazite svoje mnenje o očetovih pričakovanjih. Ob primeru iz življenja presodite, ali mladi danes cenijo možnost izobraževanja.",
       "Svoje besedilo ustrezno členite, pri pisanju upoštevajte slovnična in pravopisna pravila ter slogovno ustreznost."],
      ["## Uvod: zvrst (2) in povzetek (4)",
       ("Epika: biografski roman o Prežihovem Vorancu, pripovedovalec v 3. osebi; dialog med staršema doda dramatične prvine.", ""),
       ("Voranc ob hruški sanjari o svetu, ki ga pozna iz knjig, in se spomni, kako je skrit slišal starša: mama je zagovarjala njegovo branje, "
        "oče pa je odločil, da bo v šole šel Lojz, Voranc pa ostane doma kot delavec.", "Povzetek z vsemi glavnimi motivi."),
       "## Jedro: razlaga (3 × 2) in citat (2)",
       ("Knjige: okno v svet zunaj revne kmetije, hrana za domišljijo in želja po znanju (sanje o gospodi, tovarnah, rudarjih).", "1. vprašanje."),
       ("Mama: vidi sinovo nadarjenost, sama je s pripovedovanjem zgodb v njem zbudila ljubezen do besede.", "2. vprašanje."),
       ("Oče: potrebuje močnega delavca na kmetiji, denarja je le za enega sina, kmečka miselnost (šola ni za vse).", "3. vprašanje."),
       ("Citat: »Voranc je močan, sama lahko vidiš, da mi že pri vsakem delu pomaga.«", "Citat potrdi razlog za očetovo nasprotovanje."),
       "## Sklep: povzetek, mnenje, presoja s primerom (po 2)",
       ("Povzetek: v odlomku trčita sinova želja po znanju in očetove gospodarske skrbi.", ""),
       ("Mnenje: oče ravna iz stiske in odgovornosti do kmetije, a spregleda sinove sposobnosti; razumljivo, a krivično.", ""),
       ("Presoja: danes je šolanje dostopno vsem; nekateri mladi ga cenijo (štipendije, študij ob delu), drugi ga jemljejo kot samoumevno.", ""),
       ("Primer: opišeš znanca, ki je ob delu dokončal šolo, ali sošolca, ki šolo zanemarja.", "Primer opišeš, ne le omeniš."),
       (None, "Vsaj 400 besed, uvod–jedro–sklep v odstavkih.")],
      "Po navodilih RIC: zvrst z značilnostjo, povzetek; razlaga, zakaj knjige Vorancu pomenijo svet zunaj kmetije, zakaj ga mama podpira in zakaj "
      "oče nasprotuje (potrebuje delavca, denar le za enega); citat npr. »Voranc je močan, sama lahko vidiš, da mi že pri vsakem delu pomaga.« ali "
      "»Povsod ga lahko ponucam, za vsako delo zna prijeti.«; povzetek, mnenje o očetovih pričakovanjih, presoja s primerom; členitev, jezik.",
      "knjizevnost_druga_polovica"),
    I("samostojna", "Boris Pahor: SPOPAD S POMLADJO (odlomek)",
      "Prepir med moškim in njegovim dekletom v njeni sobi: v knjigi Hôtel du Nord je našel pismo nekega Antoina, ki omenja njuno srečanje na "
      "cesti, zato jo obtožuje skrivnih sestankov; ona zanika, očita mu brskanje po njenih stvareh in da si izmišljuje.",
      "Boris Pahor: Spopad s pomladjo. Ljubljana: Mladinska knjiga, 2009, str. 232–234",
      "Opredelite odlomek glede na književno zvrst in ga povzemite. Izberite problem oziroma prvino odlomka in ga/jo razložite. Razlago utemeljite s "
      "primerom iz odlomka. Povzemite ugotovitve in napišite svoje mnenje o problemu oziroma prvini v odlomku in na splošno. Mnenje utemeljite s "
      "primerom iz lastnih ali tujih izkušenj ali iz kakega drugega književnega besedila. Svoje besedilo ustrezno členite, pri pisanju upoštevajte "
      "pravopisna in slovnična pravila ter slogovno ustreznost. Interpretacijo lahko tudi izvirno naslovite.",
      ["## Uvod: zvrst (2) in povzetek (4)",
       ("Epika (roman) z izrazitimi dramatičnimi prvinami: odlomek je skoraj ves dialog.", ""),
       ("Moški v knjigi najde pismo nekega Antoina in dekletu očita skrivne sestanke. Ona zanika, jezna je, ker je brskal po njenih stvareh. "
        "Prepir pokvari večer, ki bi moral biti srečen.", ""),
       "## Jedro: problem (3), razlaga (3), citat (2)",
       ("Problem: nezaupanje v partnerski zvezi, ljubosumje.", "Osrednji problem prinese 3 točke; »skrhan odnos« le 2."),
       ("Razlaga: on iz enega pisma sklepa na izdajo in jo zaslišuje kot »hladen sodnik«; ona se počuti ponižano, ker ji ne verjame in posega v njeno zasebnost.", ""),
       ("Citat: »A s tem ne misliš menda reči, da ti je tistile Antoine enako blizu kakor jaz.« ali »A s kakšno pravico puščaš njemu, da brska v najino vez?«", ""),
       "## Sklep: povzetek, mnenje, presoja, primer (po 2)",
       ("Povzetek: ljubosumje razjeda zvezo, čeprav dokazov ni.", ""),
       ("Mnenje: moški bi moral vprašati mirno; tudi ona bi lahko pojasnila, kdo je Antoine.", ""),
       ("Presoja: zaupanje je temelj zveze, ljubosumje ga uniči; danes ga spodbujajo tudi družbena omrežja.", ""),
       ("Primer: npr. Shakespearov Othello, ki iz ljubosumja uniči Desdemono, ali znan primer iz okolice.", "")],
      "Po navodilih RIC: zvrst, povzetek; osrednji problem nezaupanje v partnerski zvezi / ljubosumje, jasna razlaga in ustrezen citat (»A s kakšno "
      "pravico puščaš njemu, da brska v najino vez?«, »A s tem ne misliš menda reči, da ti je tistile Antoine enako blizu kakor jaz.«); povzetek, "
      "mnenje, splošna presoja s primerom; členitev, jezik.",
      "knjizevnost_druga_polovica"),
]
