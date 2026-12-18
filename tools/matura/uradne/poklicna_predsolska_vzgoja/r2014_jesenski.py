# Vzgoja predšolskega otroka, poklicna matura, jesenski rok 2014 (P142-S310-1-1 in 1-2, 1. september 2014). Naloge RIC, rešitve po
# navodilih za ocenjevanje P142-S310-1-3; razlage so naše. Do leta 2019 je izpit imel dve izpitni poli. Izbire A, B, C, Č so tu A–D.
LETO, ROK = 2014, "jesenski"
DATUM = "ponedeljek, 1. september 2014"
MINUT = (30, 60)
TOCKE = (30, 40)
RIC = {
    "pola1": "https://www.ric.si/mma/p142-s310-1-1/2015100813265172/?m=1444303611",
    "pola2": "https://www.ric.si/mma/p142-s310-1-2/2015100813265243/?m=1444303612",
    "ocenjevanje": "https://www.ric.si/mma/p142-s310-1-3/2015100813265384/?m=1444303613",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

POLA1 = [
    M(PED, "V katerem vzgojnem slogu se dosledno upoštevajo pravila, meje in dogovori?", ["V starem vzgojnem slogu.", "V anarhičnem vzgojnem slogu.", "V avtoritarnem vzgojnem slogu.", "V demokratičnem vzgojnem slogu."], "D",
      "Pri avtoritarnem pravila postavi le odrasli, pri demokratičnem so dogovorjena in se dosledno upoštevajo."),
    M(ZDR, "Katere bolezni se prenašajo s kužnimi kapljicami iz nosu, iz ust in prek dihal?", ["Črevesne bolezni.", "Kapljične bolezni.", "Otroške bolezni.", "Vse bolezni."], "B", "Kapljične bolezni (npr. gripa, prehlad, ošpice) se širijo s kapljicami, ki jih bolnik izloči pri kihanju, kašljanju in govorjenju. Črevesne bolezni se širijo po fekalno-oralni poti."),
    M(PED, "Katera tehnika je predstavljena na sliki? (Na sliki v izpitni poli je seznam vedenj z okenci za označevanje.)", ["Ček lista.", "Anekdotski zapis.", "Portfolio.", "Ocenjevalna lestvica."], "A",
      "Slike tu ne prikazujemo; po ključu RIC je na njej ček lista."),
    M(KUR, "Kako se imenuje skupina otrok, v katero so vključeni otroci od 1. do 3. leta starosti?", ["Homogena skupina.", "Heterogena skupina.", "Kombinirana skupina.", "Mešana skupina."], "B", "Oddelek, v katerem so otroci različne starosti znotraj prvega obdobja (1–3 leta), je heterogen. Homogen oddelek sestavljajo otroci istega letnika, kombiniran pa otroci obeh starostnih obdobij."),
    M(RAZ, "Kako imenujemo razvojno značilnost predšolskega otroka, da sprejema stališča in mnenja drugih ljudi ter se podreja tuji volji?", ["Sugestibilnost.", "Elastičnost.", "Biološki primanjkljaj.", "Izrazita čustvenost."], "A", "Sugestibilnost pomeni dovzetnost za vpliv drugih: otrok hitro prevzame mnenje odraslega in se mu podredi. Zato mora biti vzgojitelj previden pri tem, kaj in kako sporoča."),
    M(PED, "Vzgojiteljica je predstavila nove vsebine s področja gibanja s prikazovanjem (demonstracijo). Kam uvrščate prikazovanje?", ["Med didaktične oblike.", "Med didaktična načela.", "Med didaktične metode.", "Med didaktične metodologije."], "C", "Prikazovanje (demonstracija) je didaktična metoda, tako kot razlaga, pogovor in praktično delo. Oblike povedo, kako je skupina organizirana (frontalno, skupinsko, individualno), načela pa so splošna vodila pouka."),
    M(KUR, "Največ koliko otrok je po veljavnem zakonu lahko v oddelku 2. starostnega obdobja?", ["19 otrok.", "21 otrok.", "24 otrok.", "25 otrok."], "C", "22 otrok, s fleksibilnim normativom do 24."),
    M(PED, "Katera stopnja socializacije poteka v vrtcu?", ["Primarna socializacija.", "Terciarna socializacija.", "Sekundarna socializacija.", "Permanentna socializacija."], "A", "Po navodilih RIC je pravilna primarna socializacija, saj vrtec v predšolskem obdobju dopolnjuje družino pri prvem uvajanju otroka v družbo."),
    M(RAZ, "Kako po Piagetu imenujemo značilnost mišljenja, pri kateri otrok ni zmožen razlikovati svoje perspektive od perspektiv drugih?", ["Animizem.", "Centracija mišljenja.", "Finalizem.", "Egocentrizem."], "D", "Egocentrizem pomeni, da otrok sveta še ne zna videti z zornega kota drugega (npr. misli, da drugi vidi isto kot on). Centracija je osredotočenost na en sam vidik problema, animizem pa pripisovanje življenja neživim stvarem."),
    K(PED, 7, "DA ali NE? (1) Pedagoški optimizem (pozitivna usmerjenost) je didaktična oblika dela. (2) Pravilni vrstni red razvoja govora v predgovorni fazi je: glasovno širjenje, gruljenje, bebljanje. "
      "(3) V prehranski piramidi so mlečni izdelki v tretjem delu. (4) Falična faza po Freudovi teoriji traja od 7. do 11. leta starosti. (5) Kurikulum za vrtce je strokovna podlaga za delo v vrtcih. "
      "(6) Morala je skupek prepričanj, vrednot in sodb o tem, kaj je z družbenega vidika prav in kaj ni. (7) Med počitkom je spanje otrok obvezno.",
      "(1) NE, (2) NE, (3) DA, (4) NE, (5) DA, (6) DA, (7) NE",
      "(1) pedagoški optimizem je didaktično načelo. (2) zaporedje je glasovno širjenje, glasovno krčenje, bebljanje. (4) falična faza traja od 3. do 6. leta; od 7. do 11. je latentna."),
    K(KUR, 2, "Vrtec lahko ustanovi ___ ali ___. Poznamo ___ in ___ vrtce.", "občina ali fizična oz. pravna oseba (zasebnik); javne in zasebne", ""),
    K(RAZ, 2, "Dvoletnik bo pogosteje udaril vrstnika, ki mu je vzel igračko, kar imenujemo ___ agresivnost, po 4. letu pa bo raje zabrusil »Ti tepec nerodni!«. To vedenje imenujemo ___ agresivnost.",
      "telesna (fizična, neposredna, instrumentalna ali reaktivna); besedna (verbalna)", ""),
    K(RAZ, 2, "Temperament je način ___ odzivanja. Dejavnik, ki najbolj določa temperament, je ___.", "čustvenega; dednost (genotip)", ""),
    K(PED, 1, "Vzgoja je zapleten ___ oblikovanja in ___ posameznika.", "proces; samooblikovanja (samouresničevanja, razvoja)", "Obe rešitvi 1 točka."),
    K(KUR, 2, "Glavna področja dejavnosti v Kurikulu za vrtce so: ___, ___, ___, ___, ___ in ___.", "gibanje, jezik, umetnost, družba, narava, matematika", "Šest 2 točki, pet ali štiri 1."),
    K(ZDR, 2, "Navedite štiri elemente varnega okolja v igralnici.",
      "Štiri od: ustrezna talna površina, starosti primerne igrače, varna okna in vrata, varne napeljave, varna oprema, primerni pripomočki.", ""),
    K(PED, 1, "Zapišite štiri osnovne naloge družine.",
      "Biološko-reproduktivna, biološko-socialna, socialno-psihološka (čustvena) in ekonomska (materialna).", ""),
    K(RAZ, 1, "Kaj pomeni pojem animizem?", "Pripisovanje lastnosti žive narave neživim stvarem in pojavom.", "Npr. »Luna me spremlja, ker me ima rada.«"),
    K(RAZ, 1, "Kaj pomeni pojem miselna nepovratnost (ireverzibilnost)?", "Otrok ne zmore v mislih narediti akcije nazaj do izhodiščnega stanja.", "Prizna se tudi pojasnilo s primerom."),
]

POLA2 = [
    S("Modri stol", [PED], "Modri stol je dogovorjen prostor, kjer se otroci umirijo in razmislijo o svojem vedenju. Vzgojiteljica je nanj poslala dva otroka, ki sta se obmetavala z igračami in nista hotela pospravljati.", [
        P(1, "Poimenujte vzgojno sredstvo socialnega učenja, ki ga je uporabila vzgojiteljica.", "Kazen (kaznovanje).", "Odgovor »metoda preprečevanja« se ne prizna."),
        P(2, "Opišite dve priporočili za ustrezno ravnanje vzgojiteljice pri uporabi modrega stola, da bo ta vzgojno učinkovit.",
          "Z otrokom vzpostavi očesni stik, mu pojasni neustrezno ravnanje (jaz-sporočila) in ga brez sarkazma ali poniževanja za kratek čas pošlje na modri stol. Ko se umiri, ga prijazno povabi nazaj v skupino.", ""),
        P(1, "Napišite, kako bi lahko vzgojiteljica še drugače ustrezno ravnala v tej situaciji.",
          "Ena od: najprej ju opomni na pravila in postopno stopnjuje (graja, prepoved, šele nato kazen); spodbudi ju, da sama poiščeta vzroke in predlagata rešitev; dosledno vztraja, da pospravita igrače.", ""),
    ]),
    S("Waldorfski ali javni vrtec", [KUR], "Starši bi dveletnega Jana radi vpisali v vrtec; odločajo se med waldorfskim in javnim vrtcem.", [
        P(2, "Zapišite štiri predloge, kje starši lahko dobijo informacije o javnih in zasebnih vrtcih v Sloveniji.",
          "Štiri od: spletne strani (vrtcev, e-uprave, ministrstva, Zavoda RS za šolstvo); Zakon o vrtcih; publikacije in oglasne deske vrtcev; občina; mediji.", "Štiri 2 točki, tri ali dva 1."),
        P(2, "Navedite štiri razlike med javnimi in zasebnimi vrtci v Sloveniji.",
          "Štiri od: ustanovitelj javnega je občina, zasebnega fizična ali pravna oseba; javni izvajajo Kurikulum za vrtce, zasebni lahko svoj program (s pozitivnim mnenjem Strokovnega sveta); javni so svetovnonazorsko nevtralni; "
          "razlike v financiranju (koncesija, sofinanciranje občine); pri waldorfskem tudi vloga vzgojitelja, pogled na otroka, filozofska izhodišča, cilji, igrače.",
          "Štiri 2 točki, tri ali dve 1."),
        P(2, "V dveh opisih ovrednotite pomen vrtcev v Sloveniji za otrokov razvoj.",
          "Dva od: razvija razumevanje sebe in drugih, sodelovanje in čustveno izražanje; neguje radovednost, domišljijo, jezikovni, spoznavni in gibalni razvoj; posreduje znanje in samostojnost pri higieni; "
          "nove osebe za identifikacijo; širša socializacija z vrstniki; navajanje na sistematičnost in obveznosti; večja psihična odpornost.", ""),
    ]),
    S("Jan in sesanje", [RAZ], "Trinajstmesečni Jan med igro pogosto daje igrače v usta. V postelji z usti poišče rob odeje in ga sesa.", [
        P(1, "Na kateri stopnji razvoja je Jan po Freudovi teoriji? Poimenujte stopnjo.", "Oralna stopnja.", ""),
        P(2, "Pojasnite Janovo vedenje glede na značilnosti te stopnje po Freudu.",
          "Libido je v oralni stopnji osredotočen na usta, zato mu dejavnosti z usti (dajanje igrač v usta, sesanje odeje) prinašajo zadovoljstvo.", ""),
        P(2, "Umestite Jana na ustrezno stopnjo spoznavnega razvoja po Piagetu in pojasnite njegovo vedenje z značilnostmi te stopnje.",
          "Senzomotorična stopnja: otrok spoznava svet z zaznavanjem in gibanjem, tudi z usti tipa in raziskuje predmete.", "Stopnja in pojasnilo 2 točki, eno od tega 1."),
    ]),
    S("Raziskovanje razvoja govora", [RAZ], "Raziskovalci so skupino otrok spremljali od drugega do šestega leta.", [
        P(3, "Poimenujte pristop, ki je bil uporabljen v navedeni študiji. Poimenujte in opišite še drugi pristop raziskovanja.",
          "Vzdolžno (longitudinalno) raziskovanje. Drugi: prečno (transverzalno), pri katerem ob istem času proučujemo različne starostne skupine.",
          "Prvi poimenovan in drugi poimenovan in opisan 3 točke."),
        P(4, "Primerjajte pristopa raziskovanja glede na njune prednosti in pomanjkljivosti (dve prednosti in dve pomanjkljivosti vsakega pristopa).",
          "Vzdolžno: + primerjamo iste osebe, ocenimo spremembe zaradi odraščanja, ni treba izenačevati vzorcev; − dolgotrajno, pripomočki zastarajo, učinek učenja, napor udeležencev. "
          "Prečno: + kratek čas, manj napora, ni učinka učenja, sodobni pripomočki; − spremembe le posredno, ni spremljanja posameznika, izenačevanje vzorcev, nadzor spremenljivk.",
          "Primerjava z vsemi elementi 4 točke; brez primerjave 3; po ena prednost in pomanjkljivost 2; ena 1."),
    ]),
    S("Jutranji prihod", [PED], "", [
        P(4, "Opišite štiri ključne elemente, na katere mora biti pozorna vzgojiteljica v jutranjem času, ko prihajajo otroci v vrtec.",
          "Pripravi sredstva (mehke igrače, knjige, kocke); prijazno sprejme starše in vsakega otroka (očesni stik, ime, dotik); pozorno opazuje otroke in se posveti tistim, ki se težko vključijo; ponudi možnost počitka ali umika.",
          "Vsak element 1 točka."),
    ]),
    S("Preplet rutine in področij", [KUR], "Kurikulum za vrtce poudarja prepletanje področij dejavnosti in dnevne rutine.", [
        P(6, "Poimenujte in opišite tri primere, pri katerih se prepletajo področja dejavnosti z dnevno rutino.",
          "Tri od: obroki (matematika – štetje pogrinjkov; narava – zdrava hrana; družba – kultura pri mizi; jezik – vljudnostni izrazi); urejanje igralnice (razvrščanje, sodelovanje, estetika); "
          "evidenca prisotnosti (matematika – štetje otrok); osebna higiena (narava, družba, jezik, gibanje).",
          "Rutina s primerom in opisom 2 točki, skupaj 6; samo naštevanje rutine 1 točka, skupaj največ 3."),
    ]),
    S("Manj prehladov", [ZDR], "", [
        P(4, "Navedite sedem predlogov, kako lahko vzgojiteljica v vrtcu pripomore k zmanjševanju prehladnih obolenj pri otrocih.",
          "Sedem od: zračenje brez prepiha; primerna temperatura v igralnici; primerna obleka in obutev; dovolj tekočine; čistoča prostorov in pribora; pravilno kašljanje in uporaba robčkov; umivanje in razkuževanje rok; "
          "čiščenje igrač; v vrtec prihajajo le zdravi otroci in odrasli; izolacija obolelih.",
          "Sedem 4 točke, šest 3, pet ali štiri 2, trije 1."),
    ]),
    S("Sprehod ob jezeru", [ZDR], "S skupino otrok se odpravite na sprehod okoli bližnjega jezera.", [
        P(2, "Navedite štiri predloge, kaj bi storili že pri načrtovanju za varen sprehod?",
          "Štiri od: otrokom razložimo, kam gremo, pravila hoje ob vodi in posledice kršitev; staršem naročimo primerno obutev; za manjše otroke sprehajalna vrvica; spremstvo vsaj dveh odraslih.", "Štiri 2 točki, trije 1."),
        P(2, "Navedite štiri predloge, kako zagotovimo varnost otrok med sprehodom okoli jezera?",
          "Štiri od: ves čas opazujemo, ali upoštevajo pravila in ostanejo v skupini; hodijo po urejeni poti brez prerivanja; odrasli hodi ob strani proti vodi; otroci ne hodijo tik ob vodi; opozarjamo na ovire.",
          "Štiri 2 točki, trije 1. (V ključu »ob notranji strani«; smiselno je, da odrasli hodi bliže vodi.)"),
    ]),
]
