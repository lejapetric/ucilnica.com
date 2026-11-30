# Slovenščina, poklicna matura, spomladanski rok 2025 (P251-A101-1-1, P251-A101-1-2). Naloge RIC, rešitve po navodilih za
# ocenjevanje P251-A101-1-3; razlage in načrti interpretacij so naši.
LETO, ROK, DATUM = 2025, "spomladanski", "četrtek, 29. maj 2025"
_R = "https://www.ric.si/mma/"
RIC = {1: _R + "P251-A101-1-1.pdf/2025101007152107/?m=1760073321", 2: _R + "P251-A101-1-2.pdf/2025101007152138/?m=1760073321",
       "ocenjevanje": _R + "P251-A101-1-3.pdf/2025101007152125/?m=1760073321"}

PRILOGA = ("Navdihujoče življenje Slovenke, ki je napisala nepozabno Muco Copatarico",
           "Petra Kušar, 6. 1. 2023",
           "Prirejeno po spletni reviji Onaplus (onaplus.delo.si)",
           "Članek o življenju in delu pisateljice Ele Peroci (1922–2001): otroštvo in šolanje, delo z invalidno mladino, urednica pri Mladinski "
           "knjigi in na radiu, materinstvo in nastanek Muce Copatarice, druge pravljice in prevodi. Besedilo ima mednaslove v krepkem tisku, "
           "spominsko znamko Pošte Slovenije s pisateljičinim portretom in ilustracijo Muce Copatarice (Ančka Gošnik Godec).")

POLA1 = [
    N(["razclemba", "sporazumevanje"],
      "Odgovorite na vprašanja o okoliščinah nastanka izhodiščnega besedila.\n\nKdo je tvoril besedilo? ……\nKomu je namenjeno? ……\nKdaj in kje je bilo objavljeno? ……",
      [P(2, "", [("!Petra Kušar; bralcem revije Onaplus (ljubiteljem pravljic Ele Peroci); 6. januarja 2023 v spletni reviji Onaplus",
                  "4 pravilni podatki 2 točki, 3 ali 2 pravilni 1 točka.")])]),
    N(["publicisticna", "razclemba"],
      "Dopolnite preglednico o nebesednih spremljevalcih in njihovi vlogi v izhodiščnem besedilu.",
      [P(None, tabela(["Nebesedni spremljevalec", "Vloga v izhodiščnem besedilu"],
                      [["", "popestritev besedila in ponazoritev podteme"], ["krepki tisk", ""]])),
       P(2, "", [("!slika (znamka in ilustracija Muce Copatarice); poudarjanje naslova in mednaslovov (pritegne bralce)", "Vsaka pravilna rešitev 1 točka.")])]),
    N(["publicisticna", "pomen"],
      "Preberite naslov izhodiščnega besedila in rešite nalogo.",
      [P(1, "Iz naslova izpišite besedi, s katerima avtorica izrazi svoje mnenje o pisateljici in njenem delu.",
         [("!navdihujoče; nepozabno", "Vrednotenjska pridevnika. Točka za obe.")]),
       P(1, "Podčrtajte pravilno rešitev ob poševnici.\n\n//Avtorica je pisateljici in njenemu delu naklonjena / nenaklonjena.//",
         [("!naklonjena", "")]),
       ]),
    N(["uradna", "razclemba"],
      "Preberite 1. odstavek izhodiščnega besedila (//Ela Peroci se je rodila …//) in obkrožite črko pred pravilnim odgovorom.\n\n"
      "1. odstavek ima značilnosti\nA predstavitve osebe.\nB nekrologa.\nC komentarja.\nČ življenjepisa.",
      [P(1, "", [("!Č", "Časovno zaporedje podatkov: rojstvo, šolanje, zaposlitve.")])]),
    N(["razclemba"],
      "Na podlagi izhodiščnega besedila opišite in označite Elo Peroci. V vsak stolpec napišite tri podatke.",
      [P(None, tabela(["Opis", "Oznaka"], [["", ""], ["", ""], ["", ""]])),
       P(3, "", [("Opis (zunanjost s portreta na znamki): sivi, srednje dolgi, rahlo valoviti lasje; okrogel obraz; temne oči (ozke ustnice, jamice v licih).",
                  "Opis = zunanjost, kar vidimo na sliki."),
                 ("Oznaka (notranje lastnosti iz besedila): nežna, čustvena, sočutna (srčna, empatična, nadarjena, z bujno domišljijo).", "Oznaka = značaj."),
                 ("!opis: npr. sivi valoviti lasje, okrogel obraz, temne oči; oznaka: npr. nežna, sočutna, nadarjena",
                  "6 pravilnih 3 točke, 5 ali 4 pravilni 2 točki, 3 ali 2 pravilni 1 točka.")])]),
    N(["razclemba"],
      "Kaj je Ela Peroci delala v navedenih ustanovah? Dopolnite povedi.\n\nV domu za invalidno mladino je …… .\nPri Založbi Mladinska knjiga je …… .\n"
      "Na filozofski fakulteti je …… .\nNa RTV Slovenija je …… .",
      [P(2, "", [("!poučevala; bila urednica revij Pionir in Ciciban; diplomirala iz pedagogike; urejala oddajo Radijska šola",
                  "4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")])]),
    N(["razclemba"],
      "Obkrožite DA, če je trditev v skladu z izhodiščnim besedilom, ali NE, če ni.\n\n– Ela Peroci je odraščala ob številnih knjigah iz domače knjižnice. DA / NE\n"
      "– Pisateljica je svoj umetniški dar odkrila po rojstvu hčera. DA / NE\n– Muco Copatarico poznajo tudi izven slovenskih meja. DA / NE\n"
      "– Pravljica Muca Copatarica je bila tudi dramatizirana. DA / NE\n– Pravljica Moj dežnik je lahko balon je izšla pred Muco Copatarico. DA / NE",
      [P(2, "", [("!NE, NE, DA, DA, DA", "Starši ji niso mogli kupovati knjig; dar je odkrila že kot šolarka; lutkovne predstave doma in v tujini; "
                                          "Moj dežnik je bila njena prva objavljena pravljica. 5 pravilnih 2 točki, 4 ali 3 pravilne 1 točka.")])]),
    N(["razclemba"],
      "Česa iz izhodiščnega besedila o Muci Copatarici ne izvemo?\n\nIz izhodiščnega besedila ne izvemo,\nA kaj je pisateljico spodbudilo, da je "
      "pravljico napisala.\nB kdaj je izšla v knjižni obliki.\nC kdo je slikanico ilustriral.\nČ kolikokrat je bila slikanica do danes ponatisnjena.",
      [P(1, "", [("!Č", "Izvemo le za 15 ponatisov do leta 2007, ne do danes.")])]),
    N(["razclemba"],
      "Navedite tri različne priložnosti, ob katerih je pisateljica dobivala zamisli za pisanje pravljic.",
      [P(2, "", [("!ob delu z invalidno mladino; ob pripovedovanju (sprehodih) s hčerama; ob opazovanju sodobnih mestnih otrok",
                  "3 pravilne 2 točki, 2 ali 1 pravilna 1 točka.")])]),
    N(["razclemba"],
      "V povedi/povedih napišite vsaj dve posebni značilnosti pravljic Ele Peroci in dva podatka, ki dokazujeta, da so njene pravljice priljubljene med bralci.",
      [P(4, "", [("!Pravljice Ele Peroci so nežne, tople in prežete s čustvi. Priljubljenost dokazujejo številni ponatisi in prevodi v tuje jezike, "
                  "Muco Copatarico pa so uprizorili tudi kot lutkovno predstavo doma in v tujini.",
                  "1 za dve značilnosti, 2 za dva podatka o priljubljenosti, 1 za jezik (le, če sta za pomen vsaj 2 točki).")])]),
    N(["razclemba"],
      "Ali ste v otroštvu raje poslušali pravljice ali gledali risanke? Svoj odgovor utemeljite v povedi/povedih.",
      [P(2, "", [("!Npr. Raje sem poslušala pravljice, saj sem si ob poslušanju like in prizore lahko predstavljala po svoje.", "1 za pomen, 1 za jezik.")])]),
    N(["slovarji", "prevzete"],
      "Preberite slovarski sestavek in rešite nalogo.",
      [P(None, "", slika=slovar(
          "**právljica** -e ž lat. ‛fabula’ (19. stol.), právljičen, právljičar.\nNastalo iz *pra̋vl'ica, manjšalnice od *pra̋vl'a ‛govorjenje’, "
          "kar je izpeljanka (tipa káplja) iz *pra̋viti ‛govoriti’ (M. F. pri Be III, 106).")),
       P(1, "Iz katerega jezikovnega priročnika je slovarski sestavek?\n\nA Slovarja slovenskega knjižnega jezika.\nB Slovenskega pravopisa.\n"
            "C Slovenskega etimološkega slovarja.\nČ Slovarja tujk.",
         [("!C", "Sestavek razlaga izvor besede.")]),
       P(2, "Obkrožite DA, če je trditev pravilna, ali NE, če ni.\n\n– V slovarskem sestavku je predstavljen pomen besede //pravljica//. DA / NE\n"
            "– Beseda //pravljica// je domača. DA / NE\n– Besedo //pravljica// lahko naglasimo na dva načina. DA / NE\n"
            "– Iz slovarskega sestavka lahko razberemo spol besede //pravljica//. DA / NE",
         [("!NE, DA, NE, DA", "Sestavek govori o izvoru, ne o pomenu; nastala je iz praviti; ž = ženski spol. 4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")]),
       ]),
    N(["pomenska_razmerja"],
      "Izpisanim besedam pripišite protipomenke.\n\npogosto ……\nvečkrat ……\nkasneje ……\nnaprej ……",
      [P(2, "", [("!redko; manjkrat (enkrat); prej; nazaj", "Samo pravopisno pravilne rešitve. 4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")])]),
    N(["frazemi", "pomen"],
      "Napišite, kaj pomeni podčrtani del v vsaki povedi.\n\n//Imela je __posluh za__ otroški domišljijski svet.// ……\n"
      "//Otroški domišljiji je treba __dati prosto pot__.// ……",
      [P(2, "", [("!razumela je; je treba pustiti svobodo (ne smemo je omejevati)", "1 + 1 točka.")])]),
    N(["besedotvorje"],
      "Rešite nalogo o tvorjenkah.",
      [P(2, "Iz skladenjskih podstav tvorite ustrezne besede.\n\ntak, ki je od otroka ……\ntak, ki je za otroka ……\ntak, ki je kot otrok ……",
         [("!otrokov; otroški; otročji", "Svojilni, vrstni in lastnostni pridevnik. 3 pravilne 2 točki, 2 ali 1 pravilna 1 točka.")]),
       P(1, "V katero besedotvorno vrsto spadajo besede, ki ste jih tvorili?\n\nA zloženke.\nB izpeljanke.\nC sklopi.\nD sestavljenke.",
         [("!B", "Ena podstava + pripona (-ov, -ski, -ji).")]),
       ]),
    N(["pridevnik", "povezanost"],
      "Preberite povedi in rešite nalogo o zaimkih.\n\n//Rodila je hčeri Jelko in Anko. Pogosto __jima__ je pripovedovala pravljice, ki si __jih__ je sama izmislila.//",
      [P(2, "Na kateri besedi se navezujeta podčrtana zaimka?\n\njima ……\njih ……", [("!hčeri (Jelko in Anko); pravljice", "1 + 1 točka.")]),
       P(1, "Katero skupno slovnično lastnost imata zaimka?\n\nA sklon\nB število\nC osebo", [("!C", "Oba sta v 3. osebi; jima je dvojina in dajalnik, jih množina in rodilnik.")]),
       ]),
    N(["samostalnik"],
      "Besede v oklepajih postavite v pravilno obliko.\n\n//Ela Peroci je bila pisateljica, ki je rada delala z …… (otrok), saj so iskreni in prisrčni. "
      "Pogosto je pravljice najprej pripovedovala …… (hči) Jelki in Anki, ki sta ponosni na zapuščino svoje …… (mati). Ko so bile njene pravljice izdane "
      "v knjigah, so doživele velik uspeh ne le pri …… (otrok), ampak tudi pri njihovih …… (starši).//",
      [P(3, "", [("!otroki; hčerama; matere; otrocih; starših", "Otrok ima v množini osnovo otroc-/otrok-; hči in mati podaljšujeta osnovo (-er-). "
                                                            "5 pravilnih 3 točke, 4 pravilne 2 točki, 3 ali 2 pravilni 1 točka.")])]),
    N(["glagol"],
      "Preberite poved in podčrtano osebno glagolsko obliko postavite v sedanjik, velelnik in pogojnik.\n\n//Nekoč __sva__ v vozičku __peljali__ na sprehod mlajšo sestrico.//",
      [P(None, tabela(["", "Sedanjik", "Velelnik", "Pogojnik"], [["sva peljali", "", "", ""]])),
       P(2, "", [("!peljeva; peljiva; bi peljali", "Ohraniti je treba dvojino. 3 pravilne 2 točki, 2 ali 1 pravilna 1 točka.")])]),
    N(["stavcni_cleni"],
      "Obkrožite jedra podčrtanih stavčnih členov.\n\n//__Pošta Slovenije__ je __ob 100-letnici rojstva Ele Peroci__ izdala __spominsko znamko__.//",
      [P(2, "", [("!Pošta; (ob) 100-letnici; znamko", "Jedro je odločilna beseda člena, prilastki so ob njem. 3 pravilne 2 točki, 2 ali 1 pravilna 1 točka.")])]),
    N(["podredje", "pretvorbe"],
      "Preberite poved in rešite nalogo.\n\n//Ideje za pisanje so se ji pogosto utrnile, __medtem ko je opazovala sodobne mestne otroke__.//",
      [P(1, "Poimenujte podčrtani odvisnik.", [("!časovni odvisnik", "Kdaj so se ji utrnile?")]),
       P(2, "Poved pretvorite v enostavčno.", [("!Ideje za pisanje so se ji pogosto utrnile med opazovanjem sodobnih mestnih otrok.", "1 za pretvorbo, 1 za jezik.")]),
       ]),
    N(["glasovi"],
      "Obkrožite štiri besede, v katerih se izgovarja polglasnik.\n\n//pretresti, dežnik, mezinec, srebrne, pravljice, trenutek, urednica, materinstvo//",
      [P(2, "", [("!dežnik, mezinec, srebrne, trenutek", "dežnik [ə], mezinec [-nəc], srebrne [-bər-], trenutek [-tək]. 4 pravilne 2 točki, 3 ali 2 pravilne "
                                                          "1 točka; več kot štiri obkrožene 0 točk.")])]),
    N(["odprta", "uradna"],
      "Napišite uradno prošnjo.\n\nZamislite si, da ste Zarja/Svit Orehek, članica/član dramskega krožka na Šoli za storitvene dejavnosti (Trg mladosti 3, "
      "3320 Velenje). Prvič boste uprizorili lutkovno predstavo. Scenografinjo Marino Hrovatin, avtorico lutk v predstavi Muca Copatarica, prosite za izvedbo "
      "krajše delavnice o izdelavi lutk. Pišite ji v Lutkovno gledališče FRU-FRU (Komenskega ulica 9, 1000 Ljubljana). V prošnji utemeljite tudi, zakaj ste "
      "za izvajalko izbrali prav njo.",
      [P(12, "", ["## Zgradba (4 točke)",
                  ("Naslov sporočevalca in naslovnika, kraj in datum.", "2 točki."),
                  ("Zadeva z izraženo temo (Prošnja za izvedbo delavnice) in nagovor (Spoštovana gospa Hrovatin!).", "1 točka za obe prvini."),
                  ("Vljudnostni zaključek, pozdrav in podpis z vlogo (članica dramskega krožka).", "1 točka za obe prvini."),
                  "## Vsebina (4 točke)",
                  ("Izrek prošnje (prosim, prosimo) in razlog: prva lutkovna predstava.", "1 točka."),
                  ("Kraj in čas delavnice.", "1 točka."),
                  ("Dva podatka o delavnici: trajanje, udeleženci, število udeležencev, izdelava lutk.", "1 točka."),
                  ("Zakaj prav ona: avtorica lutk za Muco Copatarico.", "1 točka."),
                  "## Jezik in slog (4 točke)",
                  ("Jezikovna pravilnost: vsaki 2 napaki −1 točka.", "Do 2 točki."),
                  ("Slog: spoštljiv nagovor in pozdrav (ne Ljuba Marina!), brez ponavljanja in zastranitev, pišeš kot član krožka.", "Do 2 točki."),
                  ("!Uradna prošnja z glavo, zadevo, izrekom prošnje, razlogom, podatki o delavnici, utemeljitvijo izbire, pozdravom in podpisom z vlogo.",
                   "Druga besedilna vrsta (npr. vabilo, obvestilo) 0 točk.")])]),
]

PRIMER_TVORBA = """Šola za storitvene dejavnosti
Trg mladosti 3
3320 Velenje
Velenje, 25. 4. 2025

Gospa Marina Hrovatin
Lutkovno gledališče FRU-FRU
Komenskega ulica 9
1000 Ljubljana

**PROŠNJA ZA IZVEDBO DELAVNICE**

Spoštovana gospa Hrovatin!
@@
Na naši šoli že vrsto let uprizarjamo gledališke predstave. Letos smo se člani dramskega krožka prvič odločili za uprizoritev lutkovne predstave. Ker še ne znamo izdelovati lutk, vas prosimo za sodelovanje.

Veseli bi bili, če bi nam priskočili na pomoč z nasveti in če bi bili pripravljeni izvesti poldnevno delavnico, na kateri bi se naučili izdelovati preproste lutke. Navdušeni smo namreč nad vašimi lutkami, ki ste jih oblikovali za predstavo Muca Copatarica. Delavnico s 15 udeleženci bi radi izvedli v prvem tednu v maju v šolski knjižnici, vendar lahko termin prilagodimo vašim obveznostim.
@@
Upam, da se boste na našo prošnjo odzvali, in vas lepo pozdravljam.

Zarja Orehek,
članica dramskega krožka"""

POLA2 = [
    I("vodena", "Marjan Žiberna: DEDIČ (odlomek, Nič)",
      "Mladi kolesar, ki z očetom že dolgo ne govori (oče ga prezira, kolesarstvo ima za »pedrski šport«, nikoli ne pride na dirke), mora v imenu kluba, "
      "ki je izgubil sponzorja, prositi očeta za pomoč. Premaga ponos, ga prvič po letih pokliče »tata« in nazadnje skoraj v joku moleduje vsaj za svoje "
      "kolo, oče pa se ne odzove – samo sedi pred televizijo.",
      "Marjan Žiberna: Dedič. Maribor: Litera, 2021, str. 197–199",
      ["Opredelite odlomek glede na književno zvrst in ga povzemite.",
       "Razložite problem v odlomku: Zakaj sta se oče in sin odtujila? Kako sin doživlja svojega očeta? Zakaj se pred njim poniža? Citirajte poved, ki "
       "njegovo ponižanje najbolje izrazi.",
       "Povzemite ugotovitve in izrazite svoje mnenje o očetovem odnosu do sina. Ob primeru iz življenja presodite, ali znajo starši sprejeti otroka, če "
       "ne izpolnjuje njihovih pričakovanj.",
       "Svoje besedilo ustrezno členite, pri pisanju upoštevajte slovnična in pravopisna pravila ter slogovno ustreznost."],
      ["## Uvod: zvrst (2) in povzetek (4)",
       ("Epika (roman), prvoosebni pripovedovalec; dialog doda dramatičnost, notranji občutki pa liričnost.", ""),
       ("Sin, ki z očetom skoraj ne govori, ga zaradi kluba brez sponzorja prosi za denar za kolesa; prosi vse bolj ponižno, oče pa ne odgovori.", ""),
       "## Jedro: razlaga (3 × 2) in citat (2)",
       ("Odtujitev: sin je nehal s košarko in začel kolesariti, kar oče prezira; vsak živi svoje življenje, ni skupnih trenutkov.", ""),
       ("Sinov pogled na očeta: hladen, nedostopen, pijan, posmehljiv; sin ga sovraži, a si hkrati želi njegove pozornosti (da bi prišel na dirko).", ""),
       ("Ponižanje: brez kolesa ne more na svetovno prvenstvo; kolesarstvo mu pomeni vse, zato požre ponos in moleduje.", ""),
       ("Citat: »Stal sem pred njim, polnoleten, skoraj pol glave višji od običajnega odraslega moškega, in moledoval kot trileten otrok.«", ""),
       "## Sklep: povzetek, mnenje, presoja s primerom (po 2)",
       ("Povzetek: odlomek pokaže boleče razmerje, v katerem oče z molkom kaznuje sina, ker ni tak, kot si ga je želel.", ""),
       ("Mnenje: oče je krut in sebičen; molk je hujši od jeze, ker sinu odvzame vrednost.", ""),
       ("Presoja: mnogi starši otroka podprejo, nekateri pa vsiljujejo svoje želje (poklic, šport).", ""),
       ("Primer: opišeš prijatelja, ki je moral vpisati šolo po volji staršev, ali Cankarjevega Martina Kačurja.", "")],
      "Po navodilih RIC: zvrst, povzetek; razlaga odtujitve, sinovega doživljanja očeta in vzroka za ponižanje; citat »Stal sem pred njim, polnoleten, "
      "skoraj pol glave višji od običajnega odraslega moškega, in moledoval kot trileten otrok.«; povzetek, mnenje o očetu, presoja s primerom; členitev, jezik.",
      "knjizevnost_druga_polovica"),
    I("samostojna", "Feri Lainšček: HIT POLETJA (odlomek)",
      "Matjaž dekletu prizna, da težko sprejme, da je postala znana pevka in da je vedno na očeh javnosti; mislil je, da bo »malo pela« in jo bo minilo. "
      "Ona je ogorčena, a spozna, da je bila preveč zaposlena s sabo. Pobotata se, ona pa razmišlja, kako bi lahko živela skupaj dva svetova: njegove sanje "
      "o hišici na hribu in njene sanje o pevski karieri.",
      "Feri Lainšček: Hit poletja. Ljubljana: Cankarjeva založba, 2008, str. 102–104",
      "Opredelite odlomek glede na književno zvrst in ga povzemite. Izberite problem oziroma prvino odlomka in ga/jo razložite. Razlago utemeljite s primerom "
      "iz odlomka. Povzemite ugotovitve in napišite svoje mnenje o problemu oziroma prvini v odlomku in na splošno. Mnenje utemeljite s primerom iz lastnih "
      "ali tujih izkušenj ali iz kakega drugega književnega besedila. Svoje besedilo ustrezno členite, pri pisanju upoštevajte pravopisna in slovnična pravila "
      "ter slogovno ustreznost. Interpretacijo lahko tudi izvirno naslovite.",
      ["## Uvod: zvrst (2) in povzetek (4)",
       ("Epika (roman), veliko dialoga (dramatične prvine), pripovedovalec v 3. osebi.", ""),
       ("Matjaž prizna, da ga moti njena slava; dekle je jezno, nato se pobotata, ona pa upa, da bosta združila svoja svetova.", ""),
       "## Jedro: problem (3), razlaga (3), citat (2)",
       ("Problem: različna pričakovanja v partnerski zvezi.", "»Pomanjkljiva komunikacija« le 2, »sprejemanje slave« 1 točka."),
       ("Razlaga: on sanja o mirnem življenju, ona o pevski karieri; o tem nista govorila, zato je težava rasla.", ""),
       ("Citat: »Moral pa je tudi obstajati način, ko sta lahko tako skupaj zaživela dva svetova.«", ""),
       "## Sklep: povzetek, mnenje, presoja, primer (po 2)",
       ("Povzetek: ljubezen sama ne reši razlik v življenjskih ciljih.", ""),
       ("Mnenje: oba bi morala prej odkrito govoriti; kompromis je mogoč, če se spoštujeta.", ""),
       ("Presoja: pari z različnimi cilji (kariera, družina, kraj bivanja) uspejo le s pogovorom.", ""),
       ("Primer: znani par, ki je uskladil kariero, ali par iz okolice, ki se je razšel.", "")],
      "Po navodilih RIC: zvrst, povzetek; osrednji problem različna pričakovanja v partnerski zvezi, razlaga in citat (npr. »Moral pa je tudi obstajati način, "
      "ko sta lahko tako skupaj zaživela dva svetova …«); povzetek, mnenje, presoja s primerom; členitev, jezik.",
      "knjizevnost_druga_polovica"),
]
