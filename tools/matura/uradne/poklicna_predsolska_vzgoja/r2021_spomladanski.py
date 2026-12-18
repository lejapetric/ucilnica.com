# Vzgoja predšolskega otroka, poklicna matura, spomladanski rok 2021 (P211-S310-1-1). Naloge RIC, rešitve po navodilih za
# ocenjevanje P211-S310-1-3; razlage so naše.
LETO, ROK = 2021, "spomladanski"
DATUM = "četrtek, 10. junij 2021"
MINUT = 100
TOCKE = (30, 40)
RIC = {
    "pola": "https://www.ric.si/mma/p211-s310-1-1-pdf/2021101409222989/?m=1634196149",
    "ocenjevanje": "https://www.ric.si/mma/p211-s310-1-3-pdf/2021101409305140/?m=1634196651",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

DEL1 = [
    M(PED, "Za kateri model moralne vzgoje je značilno, da otrok le poslušno sledi vzgojiteljevim napotkom?", ["Kulturno-transmisijski model.", "Permisivni model.", "Permanentni model.", "Procesno-razvojni model."], "A", "Kulturno-transmisijski model zahteva, da otrok le posluša in sledi pravilom odraslega."),
    M(PED, "Jaka je uspešno končal tečaj drsanja. Katero vrsto izobraževanja je zaključil?", ["Formalno izobraževanje.", "Informalno izobraževanje.", "Formativno izobraževanje.", "Neformalno izobraževanje."], "D",
      "Tečaj je organiziran in nameren, a ne daje javno veljavne listine."),
    M(ZDR, "Razkužilo v igralnici uporabimo, kadar", ["čistimo mize pred obrokom.", "čistimo garderobo.", "čistimo previjalno mizo po previjanju.", "čistimo umazana tla v igralnici."], "C", "Previjalno mizo po vsakem previjanju razkužimo, ker se lahko prek izločkov širijo okužbe; mize in tla zadošča očistiti."),
    M(KUR, "V heterogenem oddelku, v katerem so otroci od tretjega do petega leta, sta strokovni delavki dnevno skupaj najmanj", ["4 ure.", "5 ur.", "6 ur.", "7 ur."], "A", "V oddelku drugega starostnega obdobja je sočasnost najmanj 4 ure."),
    M(RAZ, "Izberite pravilni ciklus vedenja novorojenčka.", ["Spanje – zbujanje – vznemirjenost in jok", "Spanje – hranjenje – zbujanje", "Dremavost – budnost – hranjenje", "Spanje – hranjenje – spanje"], "A", "Po navodilih RIC je ciklus vedenja novorojenčka spanje – zbujanje – vznemirjenost in jok."),
    M(PED, "Za katero učno obliko je značilno, da otroke razdelimo na manjše delovne skupine?", ["Frontalna učna oblika.", "Skupna učna oblika.", "Skupinska učna oblika.", "Formalna učna oblika."], "C", "Pri skupinski učni obliki otroke razdelimo v manjše delovne skupine."),
    M(RAZ, "Na kateri stopnji osebnostnega razvoja po Freudu se pojavi Ojdipov kompleks?", ["Na oralni.", "Na analni.", "Na falični.", "Na genitalni."], "C", "Ojdipov kompleks se po Freudu pojavi na falični stopnji (približno 3.–6. leto)."),
    M(PED, "Katera didaktična metoda učenja prevladuje v vrtcu?", ["Metoda eksperimenta.", "Metoda pogovora.", "Igra.", "Delo z lutko."], "B",
      "Po ključu RIC metoda pogovora; igra je v drugih nalogah opredeljena kot prevladujoča dejavnost oz. način dela."),
    M(KUR, "Krajši program vodi", ["vzgojiteljica ali pedagoška vodja.", "vzgojiteljica ali svetovalna delavka.", "vzgojiteljica ali pomočnica vzgojiteljice.", "vzgojiteljica ali pomočnica ravnateljice."], "C", "Krajši program lahko vodi vzgojiteljica ali pomočnica vzgojiteljice."),
    K(ZDR, 7, "DA ali NE? (1) Vzgojiteljica je dolžna poskrbeti za čistočo zob otrok v vrtcu. (2) Proces socializacije posameznika učloveči. (3) Intenzivna rast živčnega sistema poteka do 5. oziroma 6. leta. "
      "(4) Roditeljski sestanek oddelka vodi vzgojiteljica. (5) Restitucija kot vzgojna metoda je poravnava oziroma nadomestitev škode. (6) Otroci znajo že v prvem letu starosti oceniti količino, kadar gre za manjša števila. "
      "(7) Kurikulum za vrtce je formalnopravna podlaga za delo v vseh javnih vrtcih v Republiki Sloveniji.",
      "(1) NE, (2) DA, (3) DA, (4) DA, (5) DA, (6) DA, (7) NE",
      "(1) Vzgojiteljica otroke navaja na umivanje zob, za čistočo zob pa so odgovorni starši. (7) Kurikulum je strokovna, ne pravna podlaga."),
    K(PED, 2, "Otrokove pravice, ki jih delimo v tri skupine: ______, ______ in ______, so zapisane v ______.", "skrbstvo, varovanje (zaščita), udeležba (sodelovanje); Konvenciji o otrokovih pravicah", ""),
    K(ZDR, 2, "Pred delitvijo hrane si mora vzgojiteljica ______, ______ in ______.", "umiti roke; speti (pokriti) lase; nadeti predpasnik", "Za tri 2 točki."),
    K(RAZ, 1, "Obdobja, ki so najprimernejša za učenje in v katerih otrok pokaže največ sposobnosti, da se določeno stvar nauči, imenujemo ______.", "kritična obdobja", ""),
    K(RAZ, 2, "Nekatere otroke pri počitku zmoti že najmanjši šum. To komponento temperamenta imenujemo ______. Rednost v bioloških funkcijah zajema komponenta ______.", "prag odzivnosti; ritmičnost", ""),
    K(RAZ, 2, "Razumevanje, da predmet obstaja tudi takrat, kadar ga ne zaznavamo, imenujemo ______. Razumevanje, da je predmet, ki ga opazujemo, isti, ki smo ga že opazovali, imenujemo ______.", "stalnost predmeta; istovetnost predmeta", ""),
    K(RAZ, 1, "Opišite, kako lahko starši ali vzgojitelji pomagajo napredovati otroku v razvoju govora.",
      "ena od: ob besedi pokažejo predmet; za otrokom besedo pravilno ponovijo (»oža« – »roža«); jasno izgovarjajo; govor prilagodijo otroku (enostavnejše besede, poudarki)", ""),
    K(ZDR, 2, "Naštejte štiri ukrepe vzgojiteljice, s katerimi zmanjša možnost širjenja nalezljive bolezni.", "štiri od: pogostejše zračenje; temeljitejše umivanje rok; higiena nosu, kihanja in kašljanja; redno čiščenje igrač …", ""),
    K(RAZ, 1, "S primerom ponazorite posredno agresivnost.", "npr. otrok drugemu skrije barvice; mu na skrivaj strga risbo; obrekuje; se zlaže, da ga je drugi spotaknil", "Posredna agresivnost je prikrita."),
    K(PED, 1, "Navedite dve značilnosti tradicionalne/nuklearne družine.", "dve od: dvogeneracijska; odrasli delajo zunaj družine; otrok je obravnavan kot osebnost; vzgajajo ga tudi institucije; vsak član ima svojo vlogo …", ""),
]

DEL2 = [
    S("Ožbej spet moči ležalnik", [RAZ, KUR, ZDR], "Šestletni Ožbej je v zadnjem mesecu med počitkom spet začel močiti ležalnik in včasih sesati palec, čeprav je bil že dobro leto suh.", [
        P(2, "Poimenujte in opišite vrsto razvojnih sprememb, ki so zajete v opisanem primeru.", "regresivne spremembe: premik od bolj kompleksnega, učinkovitega k preprostejšemu, manj učinkovitemu vedenju", "Vsak del 1 točka."),
        P(2, "Zapišite tri načela uresničevanja ciljev Kurikula za vrtce, ki jih mora vzgojiteljica upoštevati v opisani situaciji.",
          "tri od: spoštovanje zasebnosti in intimnosti; sodelovanje s starši; razvojno-procesni pristop; omogočanje izbire in drugačnosti; enake možnosti …", "Za tri 2, za dve 1 točka."),
        P(1, "Kakšno je ustrezno ravnanje vzgojiteljice v opisani situaciji?", "brez obtožb; dečka odpelje v sanitarije, ga umije in preobleče; preobleče in očisti ležalnik (razkužilo)", "Vključeni morajo biti bistveni deli (brez obtožb, umivanje in preoblačenje)."),
    ]),
    S("Najboljši prijatelj", [RAZ], "Otroci okrog četrtega leta začnejo uporabljati izraz »najboljši prijatelj«, do tedaj je prijateljstvo bolj trenutno in priložnostno.", [
        P(2, "Opišite dva pomena prijateljstva za otroke.", "dva od: občutek vrednosti in samopotrjevanja; s prijatelji raje hodijo v vrtec/šolo; čustvena opora ob stresu …", ""),
        P(2, "Opišite tri značilnosti medvrstniških odnosov, pomembnih za sklenitev prijateljstva.",
          "tri od: sodelovanje (sprejme drugega v igro); deljenje stvari; reševanje konfliktov (spoštuje mnenja); ustrezna komunikacija; empatija (razume občutke drugih) …", "Tri z opisom 2 točki; dve z opisom ALI tri brez opisa 1 točka."),
    ]),
    S("Zimski pohod", [ZDR, KUR], "Vzgojiteljica načrtuje zimski pohod za skupino predšolskih otrok.", [
        P(2, "Predstavite navodila za starše glede obutve, oblačil in zaščite, da bodo otroci ustrezno pripravljeni na pohod.",
          "obutev in obleka nepremočljiva, dobro izolirana; zaščita: negovalna krema, kapa, šal, rokavice …", "Vsak del 1 točka."),
        P(2, "Navedite štiri področja dejavnosti iz Kurikula za vrtce in jim določite primerno dejavnost za zimski pohod.",
          "štiri od: gibanje (hoja po snegu, ovire); jezik (poimenovanje oblačil, površin); umetnost (izštevanke, zvoki narave); narava (vreme, agregatna stanja vode); družba (pravila, poklici); matematika (oblike, orientacija, oblike snega) …",
          "Štiri z dejavnostjo 2 točki; sicer 1 točka."),
        P(2, "Opišite dva predloga dejavnosti na zimskem pohodu, s katerimi bodo otroci razvijali področje zaznavanja.",
          "dva od: tipajo sneg, listje in plodove; vonjajo liste in mah; opisujejo barve; igra »vidim nekaj rumenega«; poslušajo gozdne zvoke in škripanje čevljev …", ""),
    ]),
    S("Uravnotežen zajtrk", [ZDR], "Uravnotežena prehrana omogoča, da se otrok pravilno razvija.", [
        P(2, "Sestavite zajtrk tako, da pokrijete potrebe po vseh snoveh, ki jih za razvoj potrebuje otrok. Izbiro posameznega živila utemeljite z uvrstitvijo v ustrezno skupino hranilnih snovi.",
          "npr. kruh (ogljikovi hidrati), skutni namaz (beljakovine, maščobe), paprika in paradižnik (vitamini, minerali), čaj (voda)", "Za pet ali štiri 2 točki."),
        P(2, "Kakšna je vloga vzgojiteljice pri pripravi na zajtrk? Navedite štiri primere ustreznega ravnanja.",
          "štiri od: dovolj časa za umivanje rok; spodbuja sodelovanje pri pripravi miz in delitvi; prijetno vzdušje (glasba, pesem); spodbuja umiritev; prezrači prostor; obriše mize; nadene predpasnik …", "Za štiri 2, za tri 1 točka."),
        P(2, "Kakšna je vloga vzgojiteljice pri poteku zajtrka? Navedite štiri primere ustreznega ravnanja.",
          "štiri od: upošteva izbiro; dovolj časa in prijetno vzdušje; navaja na vedenje pri mizi; spodbuja pospravljanje; ne pita in spodbuja pokušanje; je zgled, ne grozi s hrano …", "Za štiri 2, za tri 1 točka."),
    ]),
    S("Hoja v koloni do telovadnice", [PED, ZDR, IGR], "S skupino triletnikov in štiriletnikov se odpravljate v telovadnico. Otroci morajo hoditi v koloni, a vsi tega ne upoštevajo.", [
        P(2, "S štirimi primeri pojasnite, kaj moramo upoštevati, kadar govorimo o pravilih v skupini.",
          "štiri od: dogovor o skupnih pravilih; nazorna pravila, ki odpravljajo trpinčenje; pri oblikovanju sodelujejo otroci; pravilna oblika; nekatere meje so stalne, druge spremenljive; prilagodljivost in doslednost; razmislek o posledicah …", ""),
        P(1, "Navedite tri ukrepe, ki omogočajo varen potek dejavnosti v telovadnici.",
          "tri od: ustrezna navodila; dovolj svetlobe; ustrezna temperatura in zračenje; zaščitene stene; dovolj spremljevalcev; stalen nadzor; število otrok glede na prostor; varni pripomočki …", ""),
        P(2, "Navedite štiri vloge odraslega s področja dejavnosti gibanje, ki jih lahko uresničujemo pri dejavnostih v telovadnici.",
          "štiri od: prijetno vzdušje; izzivi; spodbuja, usmerja, popravlja; spremlja gibalni razvoj; pohvali; pozornost nadarjenim in manj spretnim; povezuje področja; različne metode; sodelovanje; varnost …", ""),
    ]),
    S("Spomladansko druženje", [RAZ, IGR, PED], "V vrtcu organizirajo spomladansko druženje za otroke in starše. Igrišče je polno poligonov, samokolnic, hodulj, blazin za prevale in trampolinov.", [
        P(2, "Opišite dve značilnosti gibalnega razvoja predšolskega otroka.",
          "dve od: samostojna hoja med 9. in 13. mesecem; do konca 2. leta usklajeno teče in skoči sonožno; po eni nogi skače okoli 4. leta; slabo ravnotežje otežuje ustavljanje; štiriletnik dobro meče in lovi žogo …", "Brez opisa 0 točk."),
        P(2, "Opišite še dve dejavnosti, s katerima razvijamo velike gibe (grobo motoriko) otrok.", "dve od: vodenje žoge okoli ovir; hoja vzvratno čez ovire; hoja po gredi; preskakovanje kolebnice …", ""),
        P(2, "Za katero obliko sodelovanja z otrokovimi starši gre v opisanem primeru? Navedite še tri primere te oblike sodelovanja.",
          "neformalna oblika; tri od: kulturne prireditve, izleti, pikniki, likovne ali pekarske delavnice …", "Oblika in trije primeri 2 točki; samo eno 1 točka."),
    ]),
    S("Maja reče »Dido«", [RAZ, PED], "Enoletna Maja se pogosto pogovarja sama s seboj: »bababa … dedede«. Kadar želi vodo, steguje roko proti steklenički in reče »Dido«. Vzgojiteljica ji ponudi stekleničko in reče: »Izvoli svojo stekleničko.«", [
        P(1, "Katero značilnost razvoja govora prepoznate v prvi povedi?", "bebljanje (čebljanje)", ""),
        P(1, "Opišite značilnosti prve besede.", "Prva beseda je skupina glasov, s katerimi otrok nekaj poimenuje in ima zanj pomen.", ""),
        P(2, "Poimenujte in opišite obliko vzgoje, ki jo uporablja vzgojiteljica v opisanem primeru.",
          "namerna (intencionalna) vzgoja: vnaprej določen načrt, cilji in naloge; ali neposredna vzgoja: vzgojiteljica vzgaja s pedagoško besedo", "Poimenovanje in opis 2 točki."),
    ]),
    S("Oblačenje za sprehod v vetru", [PED, ZDR], "Skupina štiriletnikov se v vetru odpravlja na sprehod. Otroci, ki si še ne znajo zavezati vezalk in zapeti jopice, potrebujejo pomoč vzgojiteljice.", [
        P(2, "Poimenujte in opišite dve metodi socialnega učenja, ki naj ju uporabi vzgojiteljica pri učenju samostojnosti.",
          "navajanje (z vztrajnim ponavljanjem in zgledom oblikujemo navade, ki postanejo samodejne); spodbujanje (otroka usmerjamo, da naredi, kar zmore; sredstva: pohvala, nagrada, obljuba)", "Obe z opisom 2 točki; ena z opisom ALI dve brez 1 točka."),
        P(2, "Navedite štiri ukrepe za varen sprehod.", "štiri od: dovolj spremljevalcev, navodila otrokom, odsevni jopiči, prometni predpisi, hoja v koloni …", ""),
    ]),
]
