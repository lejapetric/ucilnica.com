# Vzgoja predšolskega otroka, poklicna matura, zimski rok 2019 (P193-S310-1-1 in 1-2, 5. februar 2020). Naloge RIC, rešitve po
# navodilih za ocenjevanje P193-S310-1-3; razlage so naše. Do leta 2019 je izpit imel dve izpitni poli. Izbire A, B, C, Č so tu A–D.
LETO, ROK = 2019, "zimski"
DATUM = "sreda, 5. februar 2020"
MINUT = (30, 60)
TOCKE = (30, 40)
RIC = {
    "pola1": "https://www.ric.si/mma/p193-s310-1-1/2020040112445304/?m=1585737894",
    "pola2": "https://www.ric.si/mma/p193-s310-1-2/2020040112445249/?m=1585737892",
    "ocenjevanje": "https://www.ric.si/mma/p193-s310-1-3/2020040112445157/?m=1585737891",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

POLA1 = [
    M(KUR, "Vrtec kot javni zavod oz. institucija skrbi za uresničevanje", ["temeljnih starševskih dolžnosti.", "temeljnih otrokovih dolžnosti.", "temeljnih starševskih pravic.", "temeljnih otrokovih pravic."], "D", "Vrtec kot javni zavod skrbi za uresničevanje temeljnih otrokovih pravic (do vzgoje, varstva, zdravja, igre)."),
    M(RAZ, "Kaj pomeni pojem seriacija?", ["Miselno ohranjanje količin.", "Urejanje predmetov po vrstnem redu.", "Razvrščanje predmetov glede na podobnost.", "Pripisovanje značilnosti žive narave neživim stvarem."], "B",
      "Seriacija = urejanje v vrsto (od najmanjšega do največjega). C je klasifikacija, D animizem."),
    M(PED, "Otroku želimo vstop v vrtec olajšati", ["s celoletno prisotnostjo starša v skupini.", "s prepovedjo prisotnosti staršev.", "s postopnim uvajalnim obdobjem.", "s postopnim navajanjem na delo."], "C", "Postopno uvajalno obdobje otroku olajša prehod iz družine v vrtec, saj je starš sprva ob njem, nato pa vse krajši čas."),
    M(ZDR, "Kaj najprej storimo pri otroku ob ugrizu, ki predre kožo, tako da se pokaže kri?", ["Rano očistimo z milnico.", "Rano razkužimo z razkužilom.", "Rano speremo pod tekočo vodo.", "Pri malih ranah zadostuje obliž."], "A", "Ugriz, ki predre kožo, najprej temeljito očistimo z milnico in vodo, s tem mehansko odstranimo slino in bakterije; šele nato rano razkužimo in pokrijemo."),
    M(PED, "Kaj je družina?", ["Družina je sekundarna skupnost najmanj dveh generacij, katere člani so med seboj tesno socialno in čustveno povezani.",
                             "Družina je primarna skupnost najmanj dveh generacij, katere člani so med seboj tesno socialno in čustveno povezani.",
                             "Družina je primarna skupnost najmanj dveh generacij, katere člani so med seboj tesno socialno in čutno povezani.",
                             "Družina je terciarna skupnost najmanj dveh generacij, katere člani so med seboj tesno socialno in čustveno povezani."], "B", "Družina je primarna skupnost vsaj dveh generacij, ki so tesno socialno in čustveno (ne »čutno«) povezane."),
    M(KUR, "Načelo omogočanja izbire in drugačnosti otrokom omogoča, da izbirajo med", ["sodelovanjem in nesodelovanjem.", "vodeno, usmerjeno dejavnostjo in prosto igro.", "alternativnimi dejavnostmi in vsebinami.", "aktivnostjo in neaktivnostjo."], "C", "Načelo omogočanja izbire in drugačnosti pomeni, da otrok izbira med alternativnimi dejavnostmi in vsebinami, ne med tem, ali sploh sodeluje."),
    M(KUR, "Kaj so naloge pomočnika vzgojitelja?", ["Sam pripravlja, načrtuje in izvaja vzgojno-izobraževalno delo.", "Sodeluje s starši pri pripravi, načrtovanju in izvajanju vzgojno-izobraževalnega dela.",
                                               "Sodeluje z vzgojiteljem pri pripravi, načrtovanju in izvajanju vzgojno-izobraževalnega dela.", "Sodeluje z zunanjimi institucijami pri pripravi, načrtovanju in izvajanju vzgojno-izobraževalnega dela."], "C", "Pomočnik vzgojitelja sodeluje z vzgojiteljem pri pripravi, načrtovanju in izvajanju dela; samostojno načrtuje in vodi vzgojitelj."),
    M(RAZ, "Kaj pomeni pojem glasovna kontrakcija?", ["Glasovno krčenje.", "Krči govornih organov.", "Glasovno širjenje.", "Besedna eksplozija."], "A", "Glasovna kontrakcija je glasovno krčenje: otrok opušča glasove, ki jih v maternem jeziku ni, in ohrani le glasove svojega jezika."),
    M(PED, "Pravice otrok in mladih do osemnajstega leta starosti so zapisane v", ["Deklaraciji o človekovih pravicah.", "Konvenciji o otrokovih pravicah.", "Ustavi Republike Slovenije.", "Kurikulu za vrtce."], "B", "Pravice otrok do 18. leta določa Konvencija o otrokovih pravicah (OZN, 1989)."),
    K(KUR, 7, "DA ali NE? (1) S čiščenjem igralnic želimo doseči, da bodo te sterilne. (2) Otroke dejavno vključimo v proces reševanja težav in jih ne rešujemo namesto njih. "
      "(3) Ček lista je instrument, ki ga uporabljamo za oceno novorojenčkovega psihofizičnega stanja. (4) Kurikulum za vrtce je strokovna podlaga za delo v javnih vrtcih v Sloveniji. "
      "(5) Osebni portfolijo otroka v vrtcu je sestavljen iz njegovih risb in drugih likovnih izdelkov. (6) V oddelku prvega starostnega obdobja morata biti ves dan hkrati prisotni vzgojiteljica in pomočnica. "
      "(7) Stereotipi so posplošene in vnaprej postavljene sodbe o drugačnih.",
      "(1) NE, (2) DA, (3) NE, (4) DA, (5) NE, (6) NE, (7) DA",
      "(1) Igralnica je čista, ne sterilna. (3) Za to uporabljamo Apgarjev test. (5) Portfolijo vsebuje tudi zapise, fotografije, izjave. (6) Sočasnost je le del dneva (6 ur)."),
    K(RAZ, 2, "Čustva običajno delimo na osnovna in ______. V prvih dneh življenja pri otroku razločimo le ______ in ______.", "kompleksna (čustva samozavedanja); stanje umirjenosti in stanje povečane aktivnosti", "Za tri 2 točki, za dve 1."),
    K(KUR, 2, "Področja dejavnosti v vrtcu so: ______, ______, ______, ______, ______ in ______.", "gibanje, jezik, umetnost, družba, narava, matematika", "Za šest 2 točki, za pet ali štiri 1."),
    K(ZDR, 2, "Ob evakuaciji pri požaru zadnja zapusti igralnico vzgojiteljica, pred tem pa poskrbi, da ______ in ______.", "dva od: so okna zaprta; je izklopljena elektrika; so vsi otroci zapustili prostor", ""),
    K(RAZ, 2, "Pristop k raziskovanju razvoja človeka, ki lahko traja tudi nekaj let, imenujemo ______. Ena od njegovih pomanjkljivosti je ______.",
      "longitudinalni (vzdolžni); ena od: dolgo čakamo na rezultate, upad vzorca, menjava raziskovalcev, zastareli instrumenti, drago …", ""),
    K(PED, 1, "Otrok mora predmet otipati, pojav videti in aktivno (z vsemi čutili) sodelovati pri reševanju problema. To imenujemo ______ aktivnost.", "neposredna (konkretna)", ""),
    K(RAZ, 1, "Pojasnite pojem socialni govor.", "Otroci so sposobni prilagajati govor poslušalcem.", ""),
    K(ZDR, 2, "V vrtcu skrbimo za ločevanje odpadkov. Katere tri koše je smiselno postaviti v igralnici? Zapišite primer odpadka za posamezen koš.",
      "papir (pobarvanka); plastika in embalaža (jogurtov lonček); biološki odpadki (bananini olupki, papirnati robčki)", "Tri kombinacije 2 točki; dve ALI samo trije koši 1."),
    K(IGR, 1, "S primerom opišite tehniko skupnega branja.", "npr. starši z otrokom berejo knjigo in se z njim pogovarjajo o zgodbi, kažejo slike in povzemajo vsebino", ""),
    K(IGR, 1, "Navedite vsaj tri vrste lutk.", "tri od: prstne lutke, mimične lutke, ploske lutke na palici, marionete, telesne lutke", ""),
]

POLA2 = [
    S("Priprava na obisk gozda", [PED], "Vzgojiteljica načrtuje obisk gozda. Pred tem se v igralnici pogovarjajo o pravilih obnašanja v gozdu in užitnih plodovih.", [
        P(2, "Poimenujte metodo vzgojno-izobraževalnega dela, ki poteka v igralnici. Navedite dve značilnosti te metode.",
          "metoda razgovora (pogovora); dve od: sestavljata ga vprašanje in odgovor; je načrtovan ali spontan; spodbuja aktivno udeležbo; spodbuja razmišljanje in podoživljanje; zahteva razumevanje", "Poimenovanje 1, značilnosti 1 točka."),
        P(2, "V gozdu vzgojiteljica otroke usmerja, da opravijo naloge po svojih najboljših močeh. Poimenujte metodo socialnega učenja in navedite dve značilnosti te metode.",
          "metoda spodbujanja; dve od: spodbujamo samostojnost (skrb zase, odločanje); spodbujamo zaželeno vedenje; sredstva so pohvala, obljuba, nagrada", "Poimenovanje 1, značilnosti 1 točka."),
    ]),
    S("Waldorfski ali javni vrtec", [KUR, PED], "Starši želijo triletnega Petra vpisati v vrtec. Odločajo se med waldorfskim in javnim vrtcem.", [
        P(1, "Zapišite štiri predloge, kje lahko starši dobijo informacije o javnih in zasebnih vrtcih v Sloveniji.", "štiri od: splet, Zakon o vrtcih, publikacije vrtcev, oglasne deske, občine, mediji …", ""),
        P(2, "Navedite štiri razlike med omenjenima dvema vzgojnima konceptoma (vrtcema).",
          "štiri od: vloga vzgojitelja; pogled na otroka; stik z okoljem; vzgojno-filozofska izhodišča; cilji; financiranje; ustanovitelj; strokovni temelji …", ""),
        P(3, "V dveh opisih ovrednotite pomen vrtcev v Sloveniji za otrokov razvoj.",
          "dva od: upoštevanje načel Kurikula (demokratičnost, pluralizem, izbira, odpiranje v okolje); dvigovanje kakovosti; konkurenčnost …", "Dva z opisom 3 točke; dva in en opis 2; dva brez opisa 1."),
    ]),
    S("Tina ne sme v igro", [RAZ], "Tina se želi pridružiti deklicam, ki v kotičku oblačijo dojenčke. Ena izmed deklic ji reče: »Pojdi stran, ti nisi z nami!«", [
        P(1, "Katera vrsta agresivnosti je opisana v zgornjem primeru?", "ena od: besedna, neposredna, sovražna, proaktivna", ""),
        P(4, "Navedite in s primerom opišite še dve vrsti agresivnosti.",
          "dve od: telesna (pretepanje, porivanje); besedna (zmerjanje); posredna (obrekovanje); neposredna; instrumentalna (za predmet, prostor); sovražna (da prizadene); reaktivna (odziv na napad); proaktivna (grožnje, ustrahovanje) …",
          "Vrsta iz 3.1 se ne šteje."),
        P(2, "Opišite dva dejavnika, ki vplivata na razvoj agresivnosti pri otrocih.",
          "dva od: starost (pri malčku instrumentalna); spol (dečki pogosteje); osebnost (nižja frustracijska toleranca); agresivni model (posnemanje); odzivi staršev (odobravanje, telesno kaznovanje) …", ""),
    ]),
    S("Načelo izbire in drugačnosti", [KUR], "Na izvedbeni ravni kurikula upoštevamo otrokove pravice in načela uresničevanja ciljev, zato je nujen preplet področij dejavnosti in dnevne rutine.", [
        P(2, "Z dvema primeroma razložite, kaj pomeni načelo omogočanja izbire in drugačnosti pri organizaciji vsakodnevnih dejavnosti (dnevne rutine).",
          "dva od: otrok lahko zavrne hrano; se umakne v zasebnost; izbere način počitka; odloča o količini hrane; pri spontani igri izbere, kaj in s kom se igra …", ""),
        P(2, "Z dvema primeroma razložite, kaj pomeni načelo omogočanja izbire in drugačnosti pri vodenih dejavnostih.",
          "dva od: izbira med dejavnostmi v manjših skupinah; poglobljen razvoj interesa ali dodatna podpora na šibkem področju; izbira dejavnosti in individualni pristop (drugačna sredstva, podpora vzgojiteljice) …", ""),
    ]),
    S("Spoznavanje pisnega jezika", [IGR], "", [
        P(6, "Navedite in opišite šest primerov, s katerimi lahko pri otrocih v drugem starostnem obdobju spodbujamo spoznavanje pisnega jezika.",
          "šest od: branje zgodb in besedil ob slikah; ime otroka na njegovih stvareh; zapis imena na izdelek; imena predmetov in vprašanja otrok na plakatih; branje napisov na embalaži; branje napisov na sprehodu (STOP, pekarna); "
          "otrok ustvarja knjigo ali strip; igra z glasovi in črkami; raba simbolov; spoznavanje, da izgovorjeno lahko zapišemo in preberemo; tisk v vsakdanji rabi (recept) …", "Vsak primer 1 točka."),
    ]),
    S("Navidezni previs", [RAZ], "V znanem poskusu z navideznim previsom so ugotovili, da se dojenčki ustavijo, ko zaznajo, da se vzorec pod njimi spremeni. To zaznajo kot padec višine.", [
        P(2, "Katero sposobnost vida so raziskovalci preučevali? Pojasnite, kako je ta sposobnost povezana z razvojem gibanja.",
          "zaznavanje globine (globinski vid); ko se otroci začnejo plaziti, globino zaznajo kot nevarno, izkušnje s plazenjem pa globinski vid tudi razvijajo", "Vsak del 1 točka."),
        P(3, "Opišite še tri značilnosti razvoja vida pri dojenčkih in malčkih.",
          "tri od: do 2. meseca slabo ločijo barve; ostrina je slaba, raven odraslega doseže med 2. in 3. letom; raje gledajo obraze; pozorni so na kontraste in vzorce …", ""),
    ]),
    S("Dolgi lasje", [ZDR], "Številne deklice, ki obiskujejo vrtec, imajo dolge lase.", [
        P(1, "Kaj priporočimo staršem, da dolgi lasje ne bi delali težav?", "npr. brez sponk in okraskov (lahko jih pojedo ali se zbodejo); speti z enostavno gumico (manj uši); dobro počesani", "Za dve 1 točka."),
        P(3, "Kateri zajedavci se v dolgih laseh laže skrijejo in zato neopazno namnožijo? Zapišite štiri ukrepe, ki v vrtcu zmanjšajo možnost njihovega širjenja.",
          "uši; štiri od: obvestilo na oglasni deski; pozornost na praskanje; pregled lastne glave; preoblečemo ležalnike in jih razmaknemo; operemo in umaknemo mehke igrače; umaknemo frizerski kotiček; otroci ne stikajo glav …",
          "Zajedavec 1 točka; štirje ukrepi 2, trije ali dva 1."),
    ]),
    S("Potepuški maček", [ZDR], "Skupina otrok z vzgojiteljicama na sprehodu sreča prijaznega potepuškega mačka.", [
        P(1, "Kakšno je ustrezno ravnanje ob srečanju s potepuškim mačkom? Utemeljite.", "Mačka si le ogledamo in ga ne prijemamo, ker ne vemo, ali prenaša povzročitelje bolezni.", ""),
        P(2, "Opišite dve okužbi, ki ju lahko prenašajo mački.",
          "dve od: mikrosporija (glivična, okrogel izpuščaj z rdečim robom in luščenjem); toksoplazmoza (kot prehlad, nevarna za zarodek); bolhe (srbeči rdeči piki); tetanus (krči mišic) …",
          "Toksoplazmozo povzroča zajedavec (praživali), ne virus; ključ RIC jo navaja kot okužbo, kar je pravilno, opis pa je poenostavljen."),
        P(1, "Kako ravnamo, če maček ugrizne otroka do krvi?", "Rano dobro operemo z milom in staršem svetujemo obisk zdravnika.", ""),
    ]),
]
