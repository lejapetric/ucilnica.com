# Vzgoja predšolskega otroka, poklicna matura, spomladanski rok 2018 (P181-S310-1-1 in 1-2, 11. junij 2018). Naloge RIC, rešitve po
# navodilih za ocenjevanje P181-S310-1-3; razlage so naše. Do leta 2019 je izpit imel dve izpitni poli. Izbire A, B, C, Č so tu A–D.
LETO, ROK = 2018, "spomladanski"
DATUM = "ponedeljek, 11. junij 2018"
MINUT = (30, 60)
TOCKE = (30, 40)
RIC = {
    "pola1": "https://www.ric.si/mma/p181-s310-1-1/2018100410113150/?m=1538640692",
    "pola2": "https://www.ric.si/mma/p181-s310-1-2/2018100410113290/?m=1538640692",
    "ocenjevanje": "https://www.ric.si/mma/p181-s310-1-3/2018100410113350/?m=1538640694",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

POLA1 = [
    M(PED, "Kaj so otrokove pravice?", ["Pravice otrok in mladostnikov do 12. leta.", "Pravice otrok in mladostnikov do 15. leta.", "Pravice otrok in mladostnikov do 18. leta.", "Pravice otrok in mladostnikov do 21. leta."], "C", "Konvencija o otrokovih pravicah velja za vse osebe do 18. leta."),
    M(PED, "Kateri alternativni vzgojni koncept poudarja pomen antropozofije?", ["Pedagogika Reggio Emilia.", "Pedagogika Marie Montessori.", "Program Soros – Korak za korakom.", "Waldorfska pedagogika."], "D",
      "Antropozofija je filozofija Rudolfa Steinerja, utemeljitelja waldorfske pedagogike."),
    M(RAZ, "Katera od navedenih zakonitosti razvoja je zapisana napačno?", ["Vsaka normalno razvijajoča se oseba preide skozi vse razvojne stopnje.", "Na razvoj vplivajo samo zunanji dejavniki.", "Tempo razvoja se pri posamezniku težko spreminja.", "Razvoj poteka v določenih smereh."], "B",
      "Na razvoj vplivajo dednost, okolje in lastna aktivnost."),
    M(KUR, "Največ koliko otrok je po veljavnem zakonu lahko v oddelku 1. starostnega obdobja?", ["16 otrok.", "14 otrok.", "12 otrok.", "10 otrok."], "B",
      "Homogeni oddelek 1. obdobja: 12 otrok, s fleksibilnim normativom do 14. RIC je štel 14."),
    M(PED, "Družino, v kateri živijo oče, mama, otroci in stari starši, imenujemo", ["enostarševska družina.", "razširjena družina.", "tradicionalna družina.", "reorganizirana družina."], "B", "Razširjena družina poleg staršev in otrok vključuje še druge sorodnike, npr. stare starše."),
    M(PED, "Za katero obliko sodelovanja vrtca (vzgojiteljice) s starši gre pri pogovorni uri?", ["Informalno.", "Neformalno.", "Formalno.", "Formativno."], "C",
      "Formalne oblike so vnaprej dogovorjene: pogovorne ure, roditeljski sestanki, pisna obvestila."),
    M(RAZ, "Regresivne spremembe v razvoju pomenijo", ["povečanje ali upadanje količine nekega vedenja.", "spremembo vrste, načina, strukture in organizacije vedenja.", "premik od enostavnejšega h kompleksnejšemu vedenju.", "premik od kompleksnejšega k enostavnejšemu vedenju."], "D",
      "A so kvantitativne, B kvalitativne, C progresivne spremembe."),
    M(ZDR, "Ustrezna vlažnost v igralnici je", ["med 50 in 70 %.", "100 %.", "med 40 in 60 %.", "med 30 in 50 %."], "C", "Primerna relativna vlažnost zraka v igralnici je med 40 in 60 %."),
    M(PED, "Vzgojo, ki poteka v vrtcu in šoli, imenujemo", ["namerna.", "funkcionalna.", "nenamerna.", "osnovna."], "A",
      "Namerna (intencionalna) vzgoja je načrtovana; funkcionalna poteka spontano."),
    K(PED, 7, "DA ali NE? (1) Pomočnica vzgojiteljice vodi roditeljski sestanek. (2) Ob pojavu prebavne epidemije v vrtcu dnevno razkužujemo mize, kljuke in igrače, ki so v dnevni uporabi. "
      "(3) Stopnja jasne ali specifične navezanosti se konča pri približno treh letih. (4) Sklenitev prijateljstva dolgoročno prispeva k otrokovi pozitivni samopodobi, zaupanju in samospoštovanju. "
      "(5) Trma in izbruhi togote so pogosto posledica otrokove frustracije. (6) Otrokom vedno razložimo pomen pravljice. (7) Kurikulum za vrtce je strokovna podlaga za delo v vseh vrtcih v Sloveniji.",
      "(1) NE, (2) DA, (3) NE, (4) DA, (5) DA, (6) NE, (7) NE",
      "(1) roditeljski sestanek vodi vzgojitelj. (3) konča se okrog 2. leta, sledi faza vzajemnega odnosa. (6) pravljica naj deluje sama, otrok si pomen ustvari sam. "
      "(7) Kurikulum je podlaga za javne vrtce; zasebni lahko delajo po drugih programih (npr. waldorfski, Montessori)."),
    K(ZDR, 2, "Ob sumu zloma gležnja nogo ___ in ___.",
      "dve od: imobiliziramo, dvignemo, hladimo",
      "Za 2 točki mora biti ena od rešitev imobilizacija."),
    K(RAZ, 2, "Dejavnike, ki škodljivo vplivajo na razvoj otroka v predrojstvenem obdobju, imenujemo ___ dejavniki. Dve od mogočih posledic njihovega delovanja sta ___ in ___.",
      "teratogeni; dve od: nizka porodna teža, prezgodnje rojstvo, poškodbe možganov, srčne napake, napake živčnega sistema",
      "Tri pravilne 2 točki, dve 1."),
    K(KUR, 2, "Predšolsko vzgojo v vrtcih izvajajo ___ in ___ vrtci. V vrtce se vključujejo otroci, ko dopolnijo starost ___ do ___.",
      "javni in zasebni; 11 mesecev (1 leto) do vstopa v šolo (6 let)", ""),
    K(RAZ, 2, "Sposobnost, da je otrok zmožen pobrati majhen predmet s palcem in kazalcem, imenujemo ___ prijem. Pojavi se pri starosti okrog ___ mesecev.",
      "pincetni; 9", ""),
    K(PED, 1, "Proces ___ posameznika učloveči.", "socializacije", ""),
    K(PED, 1, "Naštejte faze projektnega dela.",
      "Oblikovanje pobude in končnega cilja, načrtovanje izvedbe, uresničitev cilja (izvajanje), evalvacija.", ""),
    K(RAZ, 1, "Pojasnite pomen sposobnosti zaznavanja globine za otroka.",
      "Zaznavanje spremembe višine otroka obvaruje pred poškodbami pri samostojnem gibanju (npr. padec s stopnice); z globinskim vidom oceni razdaljo med predmeti.",
      "Klasični poskus: vizualni prepad (Gibson in Walk)."),
    K(ZDR, 2, "Pojasnite, zakaj spada jedilno olje med nevarne snovi, in skicirajte ustrezno oznako za to vrsto nevarnih snovi.",
      "Na vodnih površinah se razleze v tanko plast in prepreči izmenjavo plinov (organizmi ne morejo dihati). Oznaka: piktogram »nevarno za okolje« (odmrlo drevo in mrtva riba).",
      "Pojasnitev 1 točka, skica 1 točka. RIC je kot skico priložil sliko oznake; tu jo opišemo z besedami."),
    K(RAZ, 1, "Pojasnite pomen razvoja aktivne pozornosti.", "Aktivna (hotena) pozornost je pomembna za učinkovito učenje.",
      "Otrok se zavestno osredotoči na nalogo, tudi če ni sama po sebi zanimiva."),
]

POLA2 = [
    S("Taja in igrače", [RAZ, PED], "V skupini otrok, starih 1 do 3 let, pogosto nastajajo konflikti zaradi igrač. Če Taja ne dobi igrače, s katero se igra Petra, jo ugrizne, cepeta z nogami ali se vrže na tla.", [
        P(2, "Poimenujte in pojasnite razvojno značilnost predšolskega otroka, na katero se nanaša opis.",
          "Egocentričnost oz. trma (biološki primanjkljaj): otrok je dolgo odvisen od odraslih, kar se kaže v potrebi po varnosti in po uveljavljanju; težnja po samostojnosti vodi v pretirano egoistična dejanja, ki jim pravimo trma.",
          "Ime in pojasnilo 2 točki, eno od tega 1."),
        P(2, "Kako ravnati v takem primeru? Opišite vsaj dve ustrezni ravnanji vzgojiteljice.",
          "Dve od: dogovorimo se o pravilih deljenja igrač; z igro spodbujamo sodelovanje; okolje organiziramo tako, da ni večjih konfliktov (dovolj enakih igrač); z igrami in pravljicami učimo reševanje konfliktov; "
          "otroke spodbudimo, da sami predlagajo rešitev; zahteve izražamo postopoma; smo potrpežljivi, vztrajni in dosledni.", ""),
    ]),
    S("Tine in hrana", [PED, ZDR], "4-letni Tine v vrtcu poje malo. Vzgojiteljica ga sili, da poje vse, in mu reče, da mu bo pri počitku vzela najljubšo igračo, če ne bo vsega pojedel.", [
        P(1, "Navedite vzgojno sredstvo, ki ga uporablja vzgojiteljica.", "Grožnja s kaznijo.", ""),
        P(3, "V treh ugotovitvah opišite, kako lahko prepogosta uporaba tega vzgojnega sredstva vpliva na Tinetov razvoj.",
          "Tri od: vceplja strah in hromi energijo za konstruktivne spremembe; vzbuja jezo, trmo, odpor, maščevanje in kljubovanje; otrok se počuti ponižanega in manjvrednega; otrok zasovraži vrtec.",
          "Pri hrani dodatno: prisila lahko povzroči odpor do hrane."),
        P(2, "Poimenujte eno ustrezno vzgojno metodo in eno ustrezno vzgojno sredstvo, ki bi ju lahko uporabila vzgojiteljica, ter za vsako navedite primer.",
          "Metoda: spodbujanje (npr. »Poskusi, če ti ne bo všeč, ti ne bo treba pojesti več.«). Sredstvo: pohvala ali nagrada (npr. »Lepo si se obnašal pri jedi. Zdaj si izberi igračo, ki bo počivala s tabo.«).",
          "Obe imeni in dva primera 2 točki; obe imeni in en primer ali eno ime in dva primera 1."),
    ]),
    S("Otrokova koža in vreme", [ZDR], "Vremenske razmere vplivajo na kožo. Otrokova koža je tanjša in občutljivejša.", [
        P(2, "Na dveh primerih različnih neugodnih vremenskih razmer opišite skrb za otrokovo kožo.",
          "Dva od: poletno sonce (pokrivala, oblačila, krema z ustreznim zaščitnim faktorjem); mraz (topla oblačila, kapa, šal, rokavice, zaščitna krema); močan veter (negovalna krema za obraz, pokrivalo).", ""),
        P(2, "Ob izpostavljenosti kože neugodnim vremenskim razmeram se ta lahko poškoduje. Navedite dve poškodbi, ki lahko nastaneta, in opišite njuno oskrbo.",
          "Sončne opekline: hladimo (hladilne kreme, jogurt), negovalna krema proti izsušitvi. Ozebline: postopno ogrevanje na sobno temperaturo (mlačna voda, topli obkladki), negovalna krema.", ""),
    ]),
    S("Počitek", [ZDR, KUR], "Malčki potrebujejo več spanja kot starejši otroci, potreba po spanju pa je tudi individualna.", [
        P(1, "Kako razlike v potrebi po spanju vplivajo na organizacijo dela v vrtcu?",
          "Ena od: časovni razpored (mlajši potrebujejo spanje prej); dolžina (mlajši spijo dlje); nekateri starejši opoldne ne spijo več (zanje tiha zaposlitev).", ""),
        P(2, "Kako poteka priprava na počitek?",
          "Prostor: očistimo, prezračimo, zatemnimo, znižamo temperaturo, ležalnike razporedimo tako, da je mogoč prehod in se otroci ne motijo. Otroci: higiena, umirjene dejavnosti (tiha glasba, pravljica).",
          "Prostor in otroci 2 točki, samo eno 1."),
        P(1, "Na kaj moramo biti pri počitku pazljivi ob pojavu bolezni?",
          "Ena od: ob oteženem dihanju dvignjeno vzglavje; pri nalezljivih boleznih glave čim bolj narazen; pogosteje menjamo posteljnino in čistimo ležalnike.", ""),
    ]),
    S("Žemlje pri zajtrku", [RAZ], "Vzgojiteljica je razdelila žemlje: nekateri so dobili celo, drugi dve polovici. Jure potoži, da je dobil manj kot Žan, saj ima le eno žemljo, Žan pa dve.", [
        P(2, "Poimenujte značilnost mišljenja, ki je opisan v primeru, in navedite starostno obdobje, za katero je značilna.",
          "Odsotnost ohranjanja (konzervacije) količine oz. miselna ireverzibilnost; predoperativno obdobje, 2–6/7 let.", "Ime in starost 2 točki, eno od tega 1."),
        P(3, "Poimenujte še dve značilnosti mišljenja tega obdobja in vsako ponazorite s primerom.",
          "Dve od: predpojmi (vsi sivolasi moški so dedki); egocentrizem (pripoveduje z zaimki, misleč, da vemo, o kom govori); animizem (avto je živ, ker se premika); artificializem (kdo je nalil jezero?); "
          "finalizem (sneg pada, da se sankamo); centracija (barvice razvrsti le po velikosti, ne hkrati po barvi); realizem (ne loči sanj od resničnosti); nepopolna seriacija; klasifikacija po enem kriteriju.",
          "Dve imeni s primeroma 3 točke, z enim primerom 2, brez primerov ali samo primera 1."),
    ]),
    S("Prva beseda", [RAZ], "Večina otrok spregovori prvo besedo med 10. in 14. mesecem, a jo starši težko prepoznajo, ker je podobna bebljanju.", [
        P(1, "Opredelite pojem prva beseda.", "Kombinacija glasov, ki ima za otroka pomen in z njo označuje določeno stvar.", ""),
        P(4, "Navedite in opišite štiri značilnosti otrokovega govora v prvih treh letih.",
          "Štiri od: do leta in pol enobesedni stavki; pri dveh letih okrog 400 besed; pri treh 900–1000 besed; telegrafski govor; v 2. in 3. letu vse bolj obvlada skladnjo; preširok pomen besed (vsi sivolasi moški so dedki); "
          "preozek pomen (muca je le domača mačka); od 2. leta socialni govor; pri treh letih dvojina in množina.", ""),
        P(2, "Pojasnite dve mogoči posledici odloženega razvoja govora.",
          "Dve od: vrstniki ga redkeje sprejmejo kot partnerja v igri; okolica ga ima za manj sposobnega in otrok se začne vesti v skladu s tem; pozneje težave pri branju.", ""),
    ]),
    S("Na igrišču", [KUR, ZDR], "Z oddelkom prvega starostnega obdobja (otroci 2–3 leta) se odpravljate na igrišče.", [
        P(2, "Zapišite tri načela uresničevanja ciljev Kurikula za vrtce, ki jih moramo upoštevati pri dejavnostih na igrišču.",
          "Tri od: omogočanje izbire in drugačnosti; zasebnost in intimnost; uravnoteženost; enake možnosti in upoštevanje različnosti ter multikulturalizem; horizontalna povezanost; sodelovanje z okoljem; razvojno-procesni pristop.",
          "Tri 2 točki, dve 1."),
        P(2, "Navedite štiri področja dejavnosti iz Kurikula za vrtce in jim določite primerno dejavnost za čas bivanja na prostem.",
          "Štiri od: gibanje (hoja po črti, igre z žogo, igrala, tek); jezik (poimenovanje igral, izštevanke); umetnost (risanje s kredami, rajalne igre); narava (igra s senco, opazovanje vremena); "
          "družba (igre s pravili, pravila vedenja); matematika (merjenje igrišča s koraki, oblike, orientacija).",
          "Štiri z dejavnostjo 2 točki, tri ali štiri brez dejavnosti 1."),
        P(2, "Navedite štiri ukrepe za preprečevanje nevarnosti na igrišču.",
          "Štiri od: varovalna ograja ustrezne višine in zaprta vrata; vzdrževana igrala; varovalna podlaga pod visokimi igrali; senca; brez strupenih rastlin; pregled igrišča; nadzor otrok; postavljena pravila.",
          "Štiri 2 točki, tri ali dve 1."),
    ]),
    S("Jutranji prihod otrok", [PED], "", [
        P(4, "Opišite štiri ključne elemente, na katere mora biti pozorna vzgojiteljica v jutranjem času, ko prihajajo otroci v vrtec.",
          "Pripravi ustrezna sredstva (mehke igrače, knjige, gradnike); prijazno sprejme starše in vsakega otroka (očesni stik, ime, dotik, vpraša, kaj bi počel); "
          "pozorno opazuje otroke in se posveti tistim, ki se težko vključijo; ponudi možnost počitka ali umika v zasebnost.",
          "Vsak element 1 točka. Ob sprejemu pogleda tudi, ali je otrok zdrav."),
    ]),
]
