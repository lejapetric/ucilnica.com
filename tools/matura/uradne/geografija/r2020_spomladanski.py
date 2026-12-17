# Geografija, spomladanski rok 2020 (M201-501-1-1, M201-501-1-2, navodila M201-501-1-3)
LETO = 2020
ROK = "spomladanski"
DATUM = "4. junij 2020"
RIC = {
    "pola1": "https://www.ric.si/mma/m201-501-1-1/2020101314534033/?m=1602593620",
    "pola2": "https://www.ric.si/mma/m201-501-1-2/2020101314534073/?m=1602593620",
    "ocenjevanje": "https://www.ric.si/mma/m201-501-1-3/2020101314534122/?m=1602593621",
}

POJ2 = "Za popolno pojasnitev 2 točki, za samo opis 1 točka."
POJ1 = "Za popolno pojasnitev 1 točka, za samo opis 0 točk."
DVE2 = "Za dve pojasnitvi 2 točki, za eno pojasnitev ali dva opisa 1 točka."
DA2 = "Če kandidat poleg dveh pravilnih rešitev napiše še en DA, 1 točka. Če kandidat štirikrat napiše DA, 0 točk."

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 1: Obča geografija – Regionalna geografija sveta in Evrope
# ---------------------------------------------------------------------------------------------------------------
POLA1 = [
    R("Obča", [
        Q(OBCA, 2, """Pred dva pojma, ki ne spadata med fizikalne lastnosti morske vode, napišite črko X.

______ plimovanje
______ slanost
______ zrnavost
______ temperatura
______ morski tokovi""",
          ["(2) X pri: slanost; zrnavost"],
          dodatno="Če kandidat poleg dveh pravilnih rešitev napiše še en X, 1 točka. Če kandidat napiše X štirikrat ali "
                  "petkrat, 0 točk."),
        Q(OBCA, 2, """Na sliki 1 je shematsko prikazana delitev podzemnih voda. Na črti napišite manjkajoča pojma.

podzemne vode → talna voda in ______
talna voda → ujeta talna voda in ______""",
          ["(1) skalna / votlinska / kraška (voda)", "(1) prosta talna (voda) / podtalnica"],
          slika="Slika 1: shema: podzemne vode se delijo na talno vodo in (prazna črta); talna voda se deli na ujeto "
                "talno vodo in (prazna črta)."),
        Q(OBCA, 2, """Opišite značilnost rečnega režima reke, ki je prikazan na sliki 2, in napišite mersko enoto, s katero izražamo vodni pretok rek.

Opis: ______
Merska enota: ______""",
          ["(1) ena od: enostavni rečni režim / snežni rečni režim / najvišji pretok vode poleti / junija / zaradi "
           "taljenja snega / najnižji pretok vode pozimi / januarja / zaradi snežnih padavin / nizkih temperatur",
           "(1) m³/s / kubični meter na sekundo / l/s"],
          slika="Slika 2: hidrogram: pozimi okoli 160–170, nato naraščanje do viška junija (okoli 490), potem počasen "
                "upad do okoli 230 decembra – en višek in en nižek."),
        Q(OBCA, 2, """Opišite dve različni funkciji mokrišč v pokrajini.

1 ______
2 ______""",
          ["(2) dve od: zadržujejo vodo / so naravni »zbiralnik« vode / naravni regulator vodnih tokov; zmanjšujejo "
           "možnost poplav; so vodna rezerva za namakanje; so naravna čistilna naprava / ledvica pokrajine / zadržujejo "
           "in razgrajujejo odpadne snovi; so vir pitne vode; ohranjajo posebne rastlinske / živalske vrste / "
           "ekosisteme / biodiverziteto; so rekreacijsko območje; turistična zanimivost"]),
        Q(OBCA, 2, """Na sliki 3 v ustrezni kvadrat vrišite smer Benguelskega morskega toka in pojasnite njegov vpliv na značilnosti rastlinstva na obali, ki jo obliva.

Pojasnitev: ______""",
          ["(1) Puščica v kvadratu ob jugozahodni obali Afrike, usmerjena proti severu (proti ekvatorju).",
           "(1) ena od: Zaradi hladnega morskega toka je nastala puščava / je manj rastlinstva. / Zaradi manjšega "
           "izhlapevanja / majhne količine padavin je rastlinstvo puščavsko / je manj rastlinstva. / Zaradi manjše "
           "količine padavin je rastlinstvo prilagojeno na sušne razmere (majhni, odebeljeni, povoščeni listi, globoke "
           "korenine …)."],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk.",
          slika="Slika 3: zemljevid Atlantika s Severno in Južno Ameriko, Evropo in Afriko ter tremi praznimi kvadrati na "
                "južni polobli: ob zahodni obali Južne Amerike, v južnem Atlantiku ob vzhodni obali Južne Amerike in ob "
                "jugozahodni obali Afrike."),
    ]),
    R("Svet 1", [
        Q(SVET, 2, """Imenujte puščavo in višavje, ki sta na sliki 6 v barvni prilogi označena s črkama A in B.

A (puščava): ______
B (višavje): ______""",
          ["(1) A: Gobi", "(1) B: Gvajansko višavje"],
          slika="Slika 6 (barvna priloga): reliefni zemljevid sveta; A je v osrednji Aziji (Mongolija), B na severu Južne "
                "Amerike severno od Amazonije, C ob zahodni obali Južne Amerike (Andi)."),
        Q(SVET, 2, """Izbranima pokrajinskima enotama (Apalači, Himalaja) pripišite črko pred trditvijo, ki opisuje značilnosti posamezne enote. Razvrstite vse črke.

A Alpidska orogeneza.
B Nastanek v paleozoiku.
C Nahajališča črnega premoga.
D Slemenitev v smeri zahod–vzhod.
E Uravnano gorovje.

Apalači: ______
Himalaja: ______""",
          ["(2) Apalači: B, C, E; Himalaja: A, D"],
          dodatno="Za pet pravilnih rešitev 2 točki, za štiri ali tri 1 točka."),
        Q(SVET, 2, """Napišite DA na črti pred dvema pravilnima trditvama.

______ Na nastanek gorovja na vzhodu Avstralije je odločilno vplivala alpidska orogeneza.
______ Geološko najstarejši del Avstralije je na zahodu celine.
______ V delu Srednjeavstralskega nižavja reke nimajo odtoka v morje.
______ Površje Avstralije je bilo močno preoblikovano s poledenitvijo v pleistocenu.""",
          ["(2) DA pri: »Geološko najstarejši del Avstralije je na zahodu celine.« in »V delu Srednjeavstralskega nižavja "
           "reke nimajo odtoka v morje.«"],
          dodatno=DA2),
        Q(SVET, 2, "Pojasnite nastanek gorovja, ki je na sliki 6 v barvni prilogi označeno s črko C.",
          ["(2) ena od:",
           "• Zaradi podrivanja ene litosferske / tektonske plošče pod drugo je prišlo do gubanja.",
           "• Zaradi približevanja / primikanja dveh litosferskih plošč je nastalo nagubano gorovje.",
           "• Zaradi podrivanja / subdukcije plošče Nazca / oceanske plošče pod Južnoameriško / kontinentalno ploščo je "
           "prišlo do gubanja.",
           "• Zaradi približevanja dveh litosferskih plošč so se nagubali / dvignili Andi."],
          dodatno=POJ2),
        Q(SVET, 2, """S pomočjo slike 4 imenujte reliefno obliko v višavju na vzhodu Afrike, v kateri leži Viktorijino jezero, in pojasnite nastanek te oblike.

Reliefna oblika: ______
Pojasnitev: ______""",
          ["(1) (tektonska) kotlina / udorina / udornina",
           "(1) pojasnitev, ena od: Zaradi razlamljanja / razmikanja litosferskih plošč / razmikanja Afriške in "
           "Somalijske plošče je prišlo do ugrezanja. / Zaradi razmikanja plošč je prišlo do dvigovanja in spuščanja "
           "površja / vertikalnih tektonskih premikov. / Zaradi razlamljanja so se posamezni deli dvignili, drugi pa "
           "ugreznili. / Zaradi tektonskih premikov je prišlo do ugrezanja."],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk.",
          slika="Slika 4: blokdiagram Vzhodne Afrike od Kongove kotline do Indijskega oceana: Srednjeafriški tektonski "
                "jarek s Tanganjiškim jezerom, nato Jezersko višavje z Viktorijinim jezerom v plitvi kotanji med "
                "jarkoma, nato Vzhodnoafriški tektonski jarek."),
    ]),
    R("Svet 2", [
        Q(SVET, 1, "Imenujte demografski pojem, s katerim izražamo zelo hitro rast števila prebivalstva v Afriki v drugi "
                   "polovici 20. stoletja.",
          ["(1) demografska eksplozija / prebivalstvena eksplozija / eksplozija prebivalstva"]),
        Q(SVET, 3, """S pomočjo slike 7 v barvni prilogi imenujte nižavji z največjo gostoto prebivalstva v Vzhodni in Južni Aziji. Opišite naravnogeografski vzrok za visoko gostoto prebivalstva na teh območjih.

Nižavje Vzhodne Azije: ______
Nižavje Južne Azije: ______
Opis: ______""",
          ["(1) ena od: Kitajsko / Severnokitajsko / Vzhodnokitajsko / Veliko kitajsko nižavje",
           "(1) ena od: Bengalsko nižavje / Bengalija / Indogangeško nižavje / Hindustan / Gangeško nižavje / "
           "Severnoindijsko nižavje / Indsko nižavje",
           "(1) ena od: obsežne ravnine / veliko ravnega sveta / obsežna nižavja; rodovitna prst; bližina vode / rek; "
           "toplo / vlažno podnebje …"],
          slika="Slika 7 (barvna priloga): zemljevid gostote prebivalstva Azije 2009 (0 do nad 1000 oseb na km²); "
                "najtemnejša so območja na vzhodu Kitajske, v dolini Gangesa in Bengaliji ter na Javi."),
        Q(SVET, 2, """Vpišite DA pred pravilnima trditvama.

______ Španski Američani so postali največja etnična manjšina v ZDA.
______ Središče naseljevanja španskih Američanov v ZDA je na severovzhodu ZDA.
______ Prvi evropski priseljenci v Avstralijo so bili kaznjenci, sledili pa so jim iskalci zlata.
______ Indijanci v ZDA so na robu izumrtja.""",
          ["(2) DA pri prvi trditvi (Španski Američani največja manjšina) in pri tretji trditvi (kaznjenci in iskalci "
           "zlata)"],
          dodatno=DA2),
        Q(SVET, 2, "Z opisom naravnogeografskega vzroka in posledice pojasnite razliko v gostoti poselitve Avstralije "
                   "med območjema, ki sta na sliki 8 v barvni prilogi označeni s črkama A in B.",
          ["(2) ena od:",
           "• Zaradi sušnosti je območje A (notranjost) manj poseljeno.",
           "• Zaradi težje dostopnosti je območje A manj poseljeno.",
           "• Zaradi puščavskega podnebja je območje A neposeljeno.",
           "• Zaradi slabo rodovitne / puščavske prsti je na območju A manjša poselitev.",
           "• Na območju A ni rečnega omrežja / rek, zato je poselitev manjša.",
           "• Zaradi večje vlažnosti je območje B (jugovzhodna obala) bolj poseljeno.",
           "• Zaradi lažje dostopnosti je območje B bolj poseljeno …"],
          dodatno=POJ2,
          slika="Slika 8 (barvna priloga): zemljevid gostote prebivalstva Avstralije 2016: A v zahodni notranjosti (manj "
                "kot 0,1 preb./km²), B na jugovzhodni obali pri Melbournu (10–100 in več)."),
        Q(SVET, 2, "Z opisom vzroka in posledice pojasnite spremembo v pričakovani življenjski dobi za celotno "
                   "populacijo v Južnoafriški republiki v obdobju 2005–2015, ki jo prikazuje slika 9 v barvni prilogi.",
          ["(2) ena od:",
           "• Zaradi boljših zdravstvenih razmer se je pričakovana življenjska doba podaljšala.",
           "• Zaradi uspešnega zdravljenja okuženih z virusom HIV se je pričakovana življenjska doba podaljšala.",
           "• Zaradi večje ozaveščenosti / informiranosti / boljšega izobraževanja o virusu HIV se je pričakovana "
           "življenjska doba podaljšala.",
           "• Zaradi odkritja zdravil za AIDS se je pričakovana življenjska doba podaljšala …"],
          dodatno=POJ2,
          slika="Slika 9 (barvna priloga): graf pričakovane življenjske dobe v JAR 1960–2015 (moški, ženske, vsi): rast do "
                "okoli 1992 (vsi okoli 62 let), padec do okoli 2005 (okoli 53 let), nato hitra rast do okoli 62 let "
                "leta 2015."),
    ]),
    R("Evropa 1", [
        Q(EVR, 2, "Med naštetimi državami obkrožite dve, ki nimata oceanskega podnebja.\n\nFrancija · Norveška · "
                  "Švedska · Estonija · Španija · Danska",
          ["(1) Švedska", "(1) Estonija"]),
        Q(EVR, 2, """Na sliki 10 v barvni prilogi sta s črkama A in B označeni dve območji. Za vsako izmed njiju napišite podnebni dejavnik, ki odločilno vpliva na nizko letno količino padavin.

Območje A: ______
Območje B: ______""",
          ["(1) območje A: geografska širina / oddaljenost od ekvatorja",
           "(1) območje B: oddaljenost od morja / oceana / kontinentalnost (celinskost)"],
          slika="Slika 10 (barvna priloga): zemljevid letne količine padavin v Evropi; A na severu Rusije ob Barentsovem "
                "morju (300–500 mm), B jugovzhodno od Moskve (300–500 mm); 1 v zahodni Franciji ob Atlantiku, 2 ob "
                "Kaspijskem jezeru (pod 300 mm)."),
        Q(EVR, 2, "Obkrožite črki pred pravilnima trditvama.",
          ["(1) C", "(1) D"],
          izbire=["Pozimi se nad Evropo razširi sibirski ciklon, ki prinaša zelo hladno, vendar suho vreme.",
                  "Azorski anticiklon se nad Evropo pogosto pojavlja v hladni polovici leta.",
                  "Islandski ciklon nastaja nad severnim Atlantikom ter prinaša Evropi vlažno in spremenljivo vreme.",
                  "Vplivi islandskega ciklona so v topli polovici leta oslabljeni in potisnjeni proti severu Evrope."]),
        Q(EVR, 2, "Pojasnite vzrok za razliko v letnih temperaturnih amplitudah med območjema, ki sta na sliki 10 v "
                  "barvni prilogi označeni s številkama 1 in 2.",
          ["(2) Ker se kopno hitreje segreva in ohlaja, so večje letne temperaturne razlike (amplitude) na območju 2."],
          dodatno="Za popolno pojasnitev 2 točki, za samo opis 1 točka. Upoštevamo tudi rešitve, ki pojasnjujejo vzroke "
                  "za nižje temperaturne amplitude območij ob Atlantskem oceanu."),
        Q(EVR, 2, "Pojasnite spremembo v razporeditvi prebivalstva Severne Evrope, ki bi nastala, če bi vplivi "
                  "Severnoatlantskega morskega toka oslabeli.",
          ["(2) ena od:",
           "• Gostota poselitve se bo zmanjšala, ker se bodo temperature znižale / bo podnebje hladnejše.",
           "• Prebivalci se bodo zaradi hladnejšega podnebja / hladnejših zim selili proti jugu držav / v druge države.",
           "• Zanimanje za priseljevanje v Severno Evropo bo manjše zaradi hladnejšega podnebja.",
           "• Število prebivalcev / gostota / razporeditev bo ostala nespremenjena zaradi vpliva globalnega segrevanja "
           "ozračja."],
          dodatno=POJ2),
    ]),
    R("Evropa 2", [
        Q(EVR, 2, """V preglednici 1 so navedeni podatki o številu turističnih prihodov v nekaterih sredozemskih državah v letu 1995 in 2015. Dopolnite preglednico tako, da v prazni polji vpišete ime ustrezne države. Izbirajte med Španijo, Hrvaško in Portugalsko.

Država | Leto 1995 | Leto 2015
Francija | 60 033 000 | 84 452 000
______ | 32 971 000 | 68 215 000
Italija | 31 052 000 | 50 732 000
Grčija | 10 130 000 | 23 599 000
Turčija | 7 083 000 | 39 478 000
Egipt | 2 871 000 | 9 139 000
Maroko | 2 602 000 | 10 177 000
Ciper | 2 100 000 | 2 659 000
______ | 1 485 000 | 12 683 000
Albanija | 304 000 | 4 131 000""",
          ["(1) Španija (32 971 000 / 68 215 000)", "(1) Hrvaška (1 485 000 / 12 683 000)"]),
        Q(EVR, 2, """Slika 5 prikazuje spreminjanje obsega cestnega in železniškega tovornega prometa čez alpska prelaza Gotthard in Brenner v letih 1984–2005. Zapišite skupno količino tovora, prepeljanega čez prelaz Brenner v letu 2004, in obkrožite, za koliko odstotkov se je povečala količina prepeljanega tovora po železnici, čez prelaz Gotthard, med letoma 1996 in 2000.

Skupna količina prepeljanega tovora čez prelaz Brenner v letu 2004: ______ milijoni ton.
Količina prepeljanega tovora po železnici čez prelaz Gotthard se je med letoma 1996 in 2000 povečala za: manj kot 25 % · 25 do 35 % · več kot 35 %""",
          ["(1) 40 do 45 milijonov ton", "(1) več kot 35 %"],
          slika="Slika 5: črtni graf tovora (milijoni ton) 1984–2005: Brenner – cesta naraste s 13 na okoli 32 (2004: "
                "okoli 31,5), Brenner – železnica okoli 10 leta 2004; Gotthard – železnica leta 1996 okoli 11,5, leta 2000 "
                "okoli 17; Gotthard – cesta naraste z 1 na okoli 10."),
        Q(EVR, 2, """Opišite pozitiven in negativen vpliv prometa na razvoj turizma v Alpah.

Pozitivni vpliv: ______
Negativni vpliv: ______""",
          ["(1) pozitivni vpliv, ena od: boljša / hitrejša dostopnost; hitrejša oskrba; nova delovna mesta; ohranjanje "
           "poselitve; več turistov …",
           "(1) negativni vpliv, ena od: izguba turistične privlačnosti; povečan hrup; povečano onesnaževanje (zraka, "
           "prsti, vode); problem s parkirišči; prometni zastoji; degradacija okolja …"]),
        Q(EVR, 2, """Politična organa Evropske unije na levi smiselno povežite s trditvami na desni tako, da na črto pred politični organ vpišete ustrezno črko trditve.

A Organ Evropske unije, ki ga sestavljajo ministri posameznih držav, ki se zberejo glede na obravnavano vsebino.
B Najvišji politični organ Evropske unije, ki ga sestavljajo voditelji držav ali vlad članic Evropske unije.
C Organ Evropske unije, ki ga sestavljajo poslanci iz vseh držav, voljeni neposredno na posebnih evropskih volitvah.
D Organ Evropske unije, ki pripravlja in predlaga zakonodajo, upravlja proračun ter izvaja zakonodajo.

______ Evropska komisija
______ Evropski parlament""",
          ["(1) Evropska komisija: D", "(1) Evropski parlament: C"]),
        Q(EVR, 2, """Preberite spodnje besedilo. Z opisom vzroka in posledice pojasnite pozitiven vpliv kmetovanja po viziji »zelene komponente« na okolje.

V okviru Skupne kmetijske politike Evropske unije bo v obdobju 2015–2020 veljala nova ureditev na področju neposrednih plačil. Ena temeljnih novosti je t. i. vizija »zelena komponenta«, kar pomeni, da se del plačila nameni izvajanju kmetijskih praks, ki zmanjšujejo negativen vpliv na okolje.
(Vir: mkgp.gov.si)""",
          ["(2) ena od:",
           "• Zaradi subvencioniranja ekološke pridelave je manjša poraba pesticidov.",
           "• Zaradi manjše kemizacije / uporabe škropiv / uporabe naravnih gnojil je okolje manj onesnaženo.",
           "• S sajenjem avtohtonih rastlin se zmanjša uporaba škropiv.",
           "• S spodbujanjem polikulturnih zasaditev se izboljšuje kakovost / rodovitnost prsti.",
           "• Z uporabo kolobarjenja / prahe se zmanjšujejo potrebe po pesticidih.",
           "• Z uporabo zelenega gnojenja (detelja, ajda) ohranjamo delež humusa / se tla rahljajo.",
           "• S sajenjem raznovrstnih kmetijskih rastlin se ohranja biotska raznovrstnost.",
           "• Z ohranjanjem različnih kmetijskih kategorij (rabe tal) ohranjamo biotsko pestrost …"],
          dodatno=POJ2),
    ]),
]

RAZ1 = {
    1: "Fizikalne lastnosti morske vode so plimovanje, temperatura in morski tokovi. Slanost je kemijska lastnost, "
       "zrnavost pa je lastnost prsti.",
    2: "Podzemne vode se delijo na talno in skalno (kraško) vodo. Talna voda je ujeta ali prosta (podtalnica).",
    3: "Hidrogram ima en višek junija, ko se tali sneg, in nizek pretok pozimi – snežni (enostavni) režim. Pretok se meri "
       "v m³/s.",
    4: "Mokrišča zadržujejo vodo in blažijo poplave, čistijo vodo kot naravne čistilne naprave in so življenjski prostor "
       "redkih rastlin in živali.",
    5: "Benguelski tok teče ob jugozahodni Afriki proti severu. Je hladen, zato je malo izhlapevanja in padavin – ob "
       "obali je puščava Namib s skromnim, sušnim rastlinjem.",
    6: "Puščava A v Mongoliji je Gobi, višavje B severno od Amazonije je Gvajansko višavje.",
    7: "Apalači so stari paleozojski, uravnani in imajo črni premog (B, C, E). Himalaja je alpidsko gorstvo s slemeni "
       "v smeri zahod–vzhod (A, D).",
    8: "Najstarejši del Avstralije je zahodni ščit. V osrednjem nižavju reke tečejo v slana jezera (Eyre) brez odtoka v "
       "morje. Vzhodno gorovje je staro, Avstralija ni bila poledenela.",
    9: "Andi (C) so nastali, ko se oceanska plošča Nazca podriva pod Južnoameriško: kamnine so se nagubale in dvignile.",
    10: "Viktorijino jezero je v plitvi tektonski kotlini med dvema jarkoma. Ob razmikanju plošč so se deli površja "
        "dvignili, drugi pa ugreznili.",
    11: "Hitro naraščanje prebivalstva zaradi visoke rodnosti in padca umrljivosti je demografska eksplozija.",
    12: "Najgosteje sta poseljena Kitajsko nižavje in Gangeško (Indogangeško) nižavje. To so obsežne ravnine z rodovitno "
        "rečno prstjo, vodo za namakanje riža in toplim vlažnim podnebjem.",
    13: "Hispanci so največja manjšina v ZDA, živijo pa predvsem na jugu in zahodu. V Avstralijo so najprej pripeljali "
        "kaznjence, sledili so iskalci zlata. Indijancev je malo, a niso na robu izumrtja.",
    14: "Notranjost Avstralije (A) je puščava brez rek in rodovitne prsti, zato je skoraj neposeljena. Jugovzhodna "
        "obala (B) ima zmerno vlažno podnebje in lažji dostop, zato je gosto poseljena.",
    15: "Po letu 2005 se pričakovana življenjska doba v JAR hitro podaljšuje, ker so začeli množično zdraviti okužene z "
        "virusom HIV (protivirusna zdravila) in ozaveščati ljudi.",
    16: "Švedska ima večinoma zmerno hladno, Estonija celinsko vlažno podnebje. Francija, Norveška (obala), Španija "
        "(sever) in Danska imajo oceansko podnebje.",
    17: "Na severu (A) je hladno, zato je malo izhlapevanja in padavin – vpliva geografska širina. B je daleč od "
        "Atlantika – celinskost.",
    18: "Islandski ciklon prinaša vlažno, spremenljivo vreme (C), poleti pa je šibkejši in pomaknjen proti severu (D). "
        "Pozimi je nad Azijo sibirski anticiklon, azorski anticiklon pa vpliva predvsem poleti.",
    19: "Območje 2 je globoko v celini: kopno se poleti hitro segreje in pozimi ohladi, zato je amplituda velika. Ob "
        "Atlantiku (1) morje blaži temperature.",
    20: "Topli Severnoatlantski tok greje Severno Evropo. Če bi oslabel, bi bilo hladneje, ljudje bi se pomikali proti "
        "jugu, poselitev severa pa bi se zmanjšala.",
    21: "Drugi najbolj obiskani je Španija (68 milijonov). Najhitrejšo rast z 1,5 na 12,7 milijona je imela Hrvaška.",
    22: "Brenner 2004: cesta okoli 31,5 + železnica okoli 10 = okoli 42 milijonov ton. Gotthard – železnica: s 11,5 na "
        "17 milijonov ton je skoraj 50 % več (več kot 35 %).",
    23: "Promet približa Alpe turistom in prinaša delovna mesta, hkrati pa povzroča hrup, onesnaženje in zastoje, kar "
        "zmanjšuje privlačnost.",
    24: "Evropska komisija predlaga in izvaja zakonodajo (D). Evropski parlament sestavljajo neposredno izvoljeni "
        "poslanci (C).",
    25: "Del plačila dobijo kmetje le, če kolobarijo, ohranjajo travnike in sejejo raznolike rastline. Zato porabijo manj "
        "pesticidov in gnojil, prst ostane rodovitna, ohrani se biotska pestrost.",
}

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 2: Obča geografija – Geografija Slovenije
# ---------------------------------------------------------------------------------------------------------------
POLA2 = [
    R("Obča", [
        Q(OBCA, 2, """Imenujte mestno funkcijo, ki prevladuje na območju, na sliki 1 označenem s črko A, in obkrožite, v katero skupino mestnih funkcij spada dejavnost na območju, ki je na sliki 1 označeno s črko B.

Mestna funkcija (A): ______
MESTNE DEJAVNOSTI (B): mestotvorne dejavnosti · mestoslužne dejavnosti""",
          ["(1) stanovanjska / bivalna / bivanjska", "(1) mestotvorne (dejavnosti)"],
          slika="Slika 1: izrez karte mesta (Škofja Loka); A je območje stanovanjskih hiš in blokov, B obkroženo območje "
                "srednje šole in dijaškega doma."),
        Q(OBCA, 2, "Obkrožite črki pred pravilnima trditvama.",
          ["(1) A", "(1) B"],
          izbire=["Zaradi nenadzorovanih selitev s podeželja je za gospodarsko manj razvite države značilna hitra rast "
                  "mest.",
                  "Podeželska naselja v Sloveniji po velikosti delimo na samotne kmetije, zaselke in vasi.",
                  "Moderne poslovne stavbe so značilnost spalnih naselij.",
                  "Na obrobju mest v državah v razvoju prebivajo srednji in višji sloji prebivalstva."]),
        Q(OBCA, 2, """Imenujte območje združevanja mest, opisano v prvem besedilu, in mestno četrt, opisano v drugem besedilu.

Mesta se zaradi selitev v predmestja in bližnja podeželska naselja neprestano širijo. Pogosto se zgodi, da se zato spojijo s sosednjimi mesti.
Območje: ______

Je stanovanjski del notranjega mesta oz. mestna četrt, značilna za ZDA. V njem živijo pripadniki neke narodnosti, vere ali rase.
Mestna četrt: ______""",
          ["(1) ena od: somestje / konurbacija / megalopolis / megapolis", "(1) geto"]),
        Q(OBCA, 2, """Slika 7 v barvni prilogi prikazuje stopnjo urbanizacije po državah. Imenujte celino, kjer je stopnja urbanizacije najnižja, in pojasnite vzrok za to.

Celina: ______
Pojasnitev: ______""",
          ["(1) Afrika",
           "(1) ena od: Zaradi nižje gospodarske razvitosti / revščine se prebivalci večinoma ukvarjajo s kmetijstvom. / "
           "Države imajo premalo delovnih mest zunaj kmetijstva, zato prebivalstvo ostaja na podeželju. / Države so "
           "nezanimive za tuje vlagatelje, zato se delovna mesta v mestih ustvarjajo počasi. / Prebivalci imajo nižjo "
           "izobrazbo, zato ostajajo na podeželju …"],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk.",
          slika="Slika 7 (barvna priloga): zemljevid deleža mestnega prebivalstva 2011 (pod 30 % do nad 75 %); najsvetlejše "
                "(najmanj urbanizirane) so države Afrike in Južne Azije."),
        Q(OBCA, 2, "Pojasnite vpliv suburbanizacije na spremembe v videzu primestnih naselij.",
          ["(2) ena od:",
           "• Zaradi doseljevanja prebivalcev so zgradili številne bloke / stanovanjske hiše / se je povečalo območje "
           "poselitve.",
           "• Zaradi drugačne arhitekture novih delov naselij so nekdanje vasi preobražene / izginja kmečki videz vasi.",
           "• Zaradi pozidanih površin se je zmanjšal delež kmetijskih površin.",
           "• Zaradi dnevnih selitev imajo suburbanizirana naselja gostejše prometno omrežje / moderne ceste.",
           "• V suburbaniziranih naseljih so nastale industrijsko-poslovne cone / nakupovalna središča.",
           "• Ohranjene kmetije so urejene, z velikimi, modernimi gospodarskimi poslopji.",
           "• Zaradi dobrih prometnih povezav nastajajo načrtno zasnovani deli naselij …"],
          dodatno=POJ2),
    ]),
    R("Slovenija 1", [
        Q(SLO, 2, """Slika 2 prikazuje mesečne koncentracije onesnaženja s trdnimi delci, manjšimi od 10 µm, imenovanimi tudi PM10, v Ljubljani v letu 2012. Napišite letni čas, ko so koncentracije trdnih delcev v povprečju dosegle najvišjo raven, in obkrožite vzrok, ki je izrazito povečal njihovo koncentracijo v zraku.

Letni čas: ______
VZROK: vetrovno vreme · temperaturni obrat · padavine""",
          ["(1) zima", "(1) temperaturni obrat"],
          slika="Slika 2: črtni graf koncentracije PM10 v Ljubljani 2012: januar–februar okoli 40 µg/m³, od aprila do "
                "septembra okoli 15–20, decembra okoli 42."),
        Q(SLO, 2, """Opišite dva različna vzroka za oblikovanje zavarovanih območij.

1 ______
2 ______""",
          ["(2) dve od: varovanje / ohranjanje narave / naravnih znamenitosti; ohranjanje biotske pestrosti; varovanje "
           "(redkih, ogroženih) rastlinskih / živalskih vrst; skrb za trajnostni razvoj / ohranjanje tradicionalnih "
           "gospodarskih panog; omejevanje okolju škodljivih človekovih dejavnosti / preprečitev gradnje / zmanjšanje "
           "degradacije okolja; zaščita vodovarstvenega območja; ohranitev kulturne pestrosti; ohranitev kulturne / "
           "stavbne dediščine / arheoloških najdišč / spomenikov; ohranjanje etnološke dediščine …"]),
        Q(SLO, 2, """Slika 8 v barvni prilogi prikazuje kemijsko stanje podzemne vode v letih 2006–2008. Iz legende slike 8 v barvni prilogi izpišite številko, ki prikazuje območja z najbolj onesnaženo podzemno vodo, in opišite glavni vzrok za onesnaženost.

Številka: ______
Opis: ______""",
          ["(1) 3",
           "(1) ena od: uporaba kemičnih sredstev (škropiva, gnojila, fitofarmacevtska sredstva) v kmetijstvu / "
           "intenzivno kmetijstvo / kemizacija kmetijstva / podtalnica je bližje površju"],
          slika="Slika 8 (barvna priloga): zemljevid kemijskega stanja podzemne vode v Sloveniji 2006–2008 v treh "
                "razredih (1 temno zeleno, 2 svetlo zeleno, 3 rdeče); rdeče (3) so območja na severovzhodu – Pomurje, "
                "Dravsko in Ptujsko polje ter manjše območje ob Savinji."),
        Q(SLO, 2, "Z opisom vzroka in posledice pojasnite vpliv zakonskih omejitev na območju Triglavskega narodnega "
                  "parka na razvoj množičnega turizma.",
          ["(2) ena od:",
           "• Ker je omejena / prepovedana gradnja / so zahtevni postopki pridobivanja soglasij, se prenočitvene "
           "zmogljivosti le počasi povečujejo / se hoteli težje prenavljajo.",
           "• Zaradi varovanja narave je težje pridobivanje soglasij za gradnjo hotelov / žičnic / tekaških prog / "
           "tematskih poti / parkirišč / novih plezalnih smeri.",
           "• Zaradi zakona o ohranjanju stavbne dediščine so prenove zelo drage …"],
          dodatno=POJ2),
        Q(SLO, 2, """Predstavljajte si, da pišete usmeritve prometnega razvoja Ljubljane v prihodnosti, ki morajo izhajati iz vizije trajnostne mobilnosti. Z opisom vzroka in posledice predstavite en predlog za prometni razvoj Ljubljane v skladu s to vizijo.

ETM 2018: Združuj in učinkovito potuj
Mestna občina Ljubljana letos že 17. leto zaporedoma sodeluje v Evropskem tednu mobilnosti (ETM), najbolj razširjeni kampanji za spodbujanje trajnostne mobilnosti, ki tradicionalno poteka med 16. in 22. septembrom.
Tokratni slogan je »Združuj in učinkovito potuj«, ki poudarja, da lahko s premišljenim načrtovanjem in kombiniranjem različnih načinov mobilnosti v istem potovanju (na primer avtobus in kolo, avtomobil in vlak …) bolj učinkovito opravimo začrtano pot in s tem vplivamo na okolje.""",
          ["(2) ena od:",
           "• Za zmanjšanje onesnaženosti zraka naj se več vlaga v javni promet / kolesarske poti / pešpoti / izposojo "
           "koles.",
           "• S cenovno ugodnimi vozovnicami naj se spodbuja uporaba javnega prevoza.",
           "• Za zmanjšanje gneče naj se ponudi javni prevoz s parkirišč na obrobju / spodbuja kombiniranje prevoznih "
           "sredstev.",
           "• Z zaporo mestnega središča naj se povečajo površine za pešce.",
           "• S povečanjem površin za pešce se bo izboljšalo zdravje meščanov / kakovost življenja.",
           "• Avtobusne proge naj se podaljšajo do primestnih območij / uvedejo pogostejši prihodi.",
           "• S subvencijami naj se spodbuja nakup električnih vozil.",
           "• Omeji / prepove naj se promet v središču z zastarelimi avtomobili …"],
          dodatno=POJ2),
    ]),
    R("Slovenija 2", [
        Q(SLO, 2, """Posamezni trditvi v preglednici pripišite pojem, ki najbolje opisuje posamezno trditev. Izbirajte med naštetimi: deagrarizacija, pogozdovanje, ogozdovanje, ozelenjevanje.

Opis | Pojem
Strokovnjaki v Sloveniji priporočajo zasaditev z avtohtonimi drevesnimi vrstami, kot so bukev, gaber in hrast. | ______
Širjenje travnikov na nekdanjih njivah, vrtovih, vinogradih in sadovnjakih je posledica preusmeritve kmetijstva k živinoreji. | ______""",
          ["(1) pogozdovanje", "(1) ozelenjevanje"]),
        Q(SLO, 2, "Obkrožite črki pred pravilnima trditvama.",
          ["(1) B", "(1) E"],
          dodatno="Če kandidat poleg dveh pravilnih rešitev obkroži še tretjo, 1 točka. Če kandidat obkroži štiri ali pet "
                  "rešitev, 0 točk.",
          izbire=["Prevladujoči kulturni rastlini na njivskih površinah v Sloveniji sta pšenica in krompir.",
                  "V nekaterih, nekoč mokrotnih dolinah slovenskih rek je po melioracijah mogoče poljedelstvo.",
                  "Po osamosvojitvi Slovenije se je delež kmečkega prebivalstva zmanjševal hitreje kakor v obdobju po 2. "
                  "svetovni vojni.",
                  "Glavni omejitveni dejavnik hitrejšega razvoja kmetijstva v Sloveniji je podnebje.",
                  "Večja konkurenca v kmetijstvu ob vstopu Slovenije v Evropsko unijo je vplivala na rast povprečne "
                  "velikosti slovenskih kmetij."]),
        Q(SLO, 2, """Sliki 3 in 4 prikazujeta rabo tal v dveh regijah Slovenije. Pod vsako sliko vpišite ustrezno regijo. Izbirajte med naštetimi: Brkini, Goriška brda, Dravsko-Ptujsko polje, Bela krajina, Pohorje.

Slika 3: ______
Slika 4: ______""",
          ["(1) slika 3: Dravsko-Ptujsko polje", "(1) slika 4: Goriška brda"],
          slika="Sliki 3 in 4: raba tal leta 1994. Na sliki 3 prevladujejo njive (okoli 40 %), sledijo travniki, gozd in "
                "drugo. Na sliki 4 prevladuje gozd (okoli 50 %), pomembni so vinogradi in travniki, njiv je malo."),
        Q(SLO, 2, """Glede na preglednico 1 imenujte kmetijsko panogo, ki ji je bil leta 1998 v Ljubljanski kotlini namenjen največji delež zemljiških kategorij, in opišite, zakaj je ta delež največji na najnižji savski terasi.

Delež posameznih zemljiških kategorij v % (raba tal 1998) | Njive | Vinogradi | Sadovnjaki | Travniki | Pašniki | Gozd | Drugo
Zahodno Predalpsko hribovje | 5 | 0 | 1 | 19 | 11 | 61 | 3
Vzhodno Predalpsko hribovje | 11 | 1 | 2 | 18 | 8 | 57 | 5
Severovzhodno Predalpsko hribovje | 5 | 1 | 2 | 12 | 6 | 67 | 5
Ljubljanska kotlina | 22 | 0 | 3 | 26 | 3 | 34 | 13

Kmetijska panoga: ______
Opis: ______""",
          ["(1) živinoreja",
           "(1) ena od: kisla prst; vlažna prst; oglejena / obrečna prst / psevdoglej; mokrotno območje; visok nivo "
           "podtalnice; večja verjetnost poplav; prst vsebuje veliko skeletnih delcev / proda; prst je slabo razvita / "
           "plitva / vsebuje malo organskih snovi / slabše rodovitna"]),
        Q(SLO, 2, """Pojasnite dva problema slovenskega kmetijstva.

1 ______
2 ______""",
          ["(2) dve od:",
           "• Zaradi majhnih kmetij je kmetijstvo nekonkurenčno / samooskrbno / ni tržno usmerjeno.",
           "• Kmečko prebivalstvo je starejše, zato je nižja produktivnost.",
           "• Lagodnejše življenje izven kmetijstva vpliva na deagrarizacijo.",
           "• Zaradi deagrarizacije prihaja do ozelenjevanja / ogozdovanja.",
           "• Zaradi razdrobljenosti kmetij so stroški pridelave večji.",
           "• Z vstopom v Evropsko unijo se je povečala konkurenca.",
           "• S kmetijstvom se ukvarja starejše / manj izobraženo prebivalstvo, zato je uvajanje novosti počasnejše.",
           "• Zaradi razgibanega reliefa je manj možnosti za intenzivno kmetijstvo.",
           "• Velik delež polkmetov vpliva na nižji hektarski donos.",
           "• Zaradi naravnih nesreč (suše, poplave, žled) se pridelek lahko zmanjša.",
           "• Zaradi zastarele mehanizacije je nižja produktivnost.",
           "• Zaradi padca cen se manj ljudi odloča za kmetovanje.",
           "• Zaradi širjenja naselij / infrastrukture se kmetijska zemljišča krčijo …"],
          dodatno=DVE2),
    ]),
    R("Slovenija – pokrajine 1", [
        Q(POK, 2, """S pomočjo slike 9 v barvni prilogi imenujte robno visoko dinarsko planoto v Dinarskokraških pokrajinah, ki je označena s črko A, in reko, ki je označena s črko B.

A (visoka dinarska planota): ______
B (reka): ______""",
          ["(1) Trnovski gozd", "(1) Pivka"],
          slika="Slika 9 (barvna priloga): reliefni zemljevid zahodne Slovenije od Julijskih Alp do Trsta; A je visoka "
                "planota vzhodno od Nove Gorice, B reka v Pivški kotlini severno od Pivke, C planota v Julijskih Alpah "
                "jugozahodno od Bleda (Pokljuka)."),
        Q(POK, 2, """Napišite ime orogeneze, v kateri se je nagubalo Dinarsko gorstvo, in obkrožite geološko obdobje, v katerem je nastala sedimentna kamnina, ki prevladuje v Dinarskokraških pokrajinah.

Orogeneza: ______
GEOLOŠKO OBDOBJE: paleozoik · terciar · mezozoik · kvartar""",
          ["(1) alpidska", "(1) mezozoik"]),
        Q(POK, 2, """Primerjajte dve značilnosti visokih in nizkih dinarskokraških pokrajin tako, da za vsako od njiju v preglednico vpišete razliko v podnebni in demografski značilnosti.

| visoke dinarskokraške pokrajine | nizke dinarskokraške pokrajine
podnebna značilnost | ______ | ______
demografska značilnost | ______ | ______""",
          ["(1) visoke dinarskokraške planote, ena od: večja količina padavin / več snežnih padavin; orografske padavine; "
           "nižje temperature; v podoljih temperaturni obrat / večja temperaturna amplituda; bolj vetrovno; burja; več "
           "oblačnosti; pogostejši žled",
           "(1) nizke dinarskokraške planote, ena od: gostejša poselitev / večje število prebivalcev; poselitev ni "
           "omejena na podolja / doline / nižje predele; bolj razpršena poselitev"]),
        Q(POK, 2, """Napišite ime naravne znamenitosti v Notranjskem podolju, ki jo opisuje besedilo. Pojasnite posebnost rabe tal na kraških poljih Notranjskega podolja.

Slikovita kraška dolina je nastala iz kraške jame z udiranjem in rušenjem stropa, kar dokazujeta dva ohranjena naravna mostova. Po dnu ravne in ilovnate doline vijuga reka, obdana s poplavnimi travniki. Reko polnijo vode, ki se skozi podzemlje stekajo s Cerkniškega polja in izpod Javornikov. Na površje priteče iz Zelških jam na vzhodni strani doline, ponikne pa v Tkalca jami na zahodnem delu doline.

Ime: ______
Pojasnitev: ______""",
          ["(1) Rakov Škocjan",
           "(1) ena od: Zaradi poplavljanja rek / ponikalnic prevladujejo travniki / pašniki. / Zaradi pogostih poplav je "
           "manj njiv / več travnikov. / Na obrobju kraških polj, kjer reke ne poplavljajo, prevladujejo njive / "
           "naselja. / V osrednjem delu kraških polj prevladujejo pašniki / travniki."],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk."),
        Q(POK, 2, """Sliki 5 in 6 prikazujeta kamninsko zgradbo Javornikov in Blok. Napišite številko slike, ki prikazuje kamninsko zgradbo Blok. Pojasnite vpliv kamninske zgradbe na vodne značilnosti te pokrajine.

Številka: ______
Pojasnitev: ______""",
          ["(1) slika 6",
           "(1) ena od: Zaradi fluviokrasa / dolomita, ki je slabo prepusten, je gostejše rečno omrežje / reke ne "
           "poniknejo / tečejo po površju. / Neprepustna kamnina omogoča površinske vodne tokove. / Zaradi neprepustne "
           "podlage je večja možnost poplav / nastanka močvirij."],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk.",
          slika="Slika 5: kamnine – skoraj sam apnenec (okoli 80 %), malo dolomita. Slika 6: prevladuje dolomit (okoli "
                "65 %), apnenca okoli 25 %."),
    ]),
    R("Slovenija – pokrajine 2", [
        Q(POK, 1, "Med znane turistične prireditve v Bohinju spada tudi Kravji bal. Napišite, kateri obliki živinoreje, "
                  "ki je značilna za gore, je ta prireditev namenjena.",
          ["(1) ena od: planinsko pašništvo / planšarstvo / pašništvo / planšarija / pašna / pašniška / ekstenzivna "
           "živinoreja / govedoreja"]),
        Q(POK, 1, "Obkrožite črko pred pravilno trditvijo.",
          ["(1) C"],
          izbire=["Zgornjesavska dolina je dala ime Savi Bohinjki.", "Sora se v Kranju izliva v Savo.",
                  "Soča odmaka območje z največjo količino padavin v Sloveniji."]),
        Q(POK, 2, """Imenujte največjo alpsko planoto, ki je na sliki 9 v barvni prilogi označena s črko C, in navedite nekmetijsko gospodarsko panogo, ki se je razvila na tej planoti na podlagi naravnih dejavnikov.

Planota: ______
Gospodarska panoga: ______""",
          ["(1) Pokljuka", "(1) ena od: turizem / zimski / letni / gorski turizem / gozdarstvo"]),
        Q(POK, 2, """Imenujte industrijsko panogo, na podlagi katere se je razvilo mesto Jesenice, in napišite en razmestitveni dejavnik, ki je vplival na razvoj te panoge prav tam.

Industrijska panoga: ______
Razmestitveni dejavnik: ______""",
          ["(1) ena od: železarstvo / jeklarstvo / črna metalurgija",
           "(1) ena od: prometna povezanost / prometna lega; nahajališče surovin / železove rude; (gospodarska) politika; "
           "tradicija; znanje …"]),
        Q(POK, 2, "Pojasnite vpliv kamninske zgradbe na značilnosti reliefa nad gozdno mejo v Julijskih Alpah.",
          ["(2) ena od:", "• Ker večino površja sestavlja apnenec, so vrhovi ostri.",
           "• Apnenčasta zgradba povzroča prepadna pobočja.",
           "• Ker večino površja sestavlja apnenec, so pogosti kraški pojavi in velika reliefna energija / veliki "
           "nakloni.",
           "• Zaradi trdnih / odpornejših karbonatnih kamnin prevladuje korozija / kraška erozija, kar povzroča "
           "razčlenjenost površja.",
           "• Zaradi golega krasa so značilne visokogorske kraške oblike (žlebiči, škraplje, kotliči …)."],
          dodatno=POJ2),
        Q(POK, 2, "Z opisom vzroka in posledice pojasnite pozitiven učinek podnebnih sprememb, ki smo jim priča v "
                  "zadnjih desetletjih, na turizem v Alpskih pokrajinah.",
          ["(2) ena od:", "• Višje temperature / globalno segrevanje bodo podaljšali kopalno sezono v jezerih.",
           "• Previsoke temperature ob morju bodo turiste poleti z obale preusmerile v Alpske pokrajine.",
           "• Višje temperature bodo podaljšale poletno sezono.",
           "• Višje temperature bodo zmanjšale porabo energije za ogrevanje in znižale stroške …"],
          dodatno=POJ2),
    ]),
]

RAZ2 = {
    1: "Območje A so stanovanjske hiše in bloki – stanovanjska funkcija. Šola z dijaškim domom privablja dijake od "
       "drugod, zato je mestotvorna dejavnost.",
    2: "V manj razvitih državah mesta hitro rastejo zaradi selitev s podeželja (A). Podeželska naselja delimo na "
       "samotne kmetije, zaselke in vasi (B). Poslovne stavbe so v središčih, na obrobju mest v razvoju pa so barakarska "
       "naselja revnih.",
    3: "Ko se mesta zrastejo, nastane somestje (konurbacija). Četrt, kjer živi ena narodnostna ali rasna skupina, je "
       "geto.",
    4: "Najmanj urbanizirana je Afrika: večina ljudi živi od kmetijstva, v mestih je malo delovnih mest v industriji in "
       "storitvah.",
    5: "S suburbanizacijo so ob vaseh zrasle nove hiše in bloki, kmečki videz izginja, kmetijske površine se pozidajo, "
       "nastanejo nove ceste in poslovne cone.",
    6: "Pozimi je v Ljubljanski kotlini pogost temperaturni obrat: hladen zrak ostane pri tleh, nad njim je toplejša "
       "plast, zato se delci iz kurišč in prometa kopičijo.",
    7: "Zavarovana območja ustanavljamo, da varujemo naravne znamenitosti in biotsko pestrost ter kulturno dediščino, "
       "omejimo pa okolju škodljive dejavnosti.",
    8: "Najbolj onesnažena (3) so območja na severovzhodu, kjer je intenzivno poljedelstvo z gnojili in škropivi, "
        "podtalnica pa je v produ blizu površja.",
    9: "V narodnem parku je gradnja omejena, soglasja so zahtevna, zato hotelov, žičnic in parkirišč ne morejo hitro "
       "graditi – množični turizem se ne razvije.",
    10: "Primer: Z gradnjo parkirišč P+R na obrobju in pogostejšimi avtobusi bi ljudje do središča prišli z javnim "
        "prevozom, zato bi bilo manj gneče in onesnaženja.",
    11: "Zasaditev gozda z bukvijo in hrastom je pogozdovanje. Širjenje travnikov na nekdanjih njivah in vinogradih je "
        "ozelenjevanje.",
    12: "Z melioracijami so mokrotne doline osušili za poljedelstvo (B). Konkurenca v EU je vodila v večje kmetije (E). "
        "Na njivah prevladujeta koruza in pšenica, glavna ovira pa so majhne, razdrobljene kmetije in relief.",
    13: "Veliko njiv ima Dravsko-Ptujsko polje (slika 3). Gozd, vinogradi in travniki so značilni za Goriška brda "
        "(slika 4).",
    14: "V Ljubljanski kotlini je največ travnikov (26 %), torej živinoreje. Na najnižji savski terasi so prsti vlažne, "
        "plitve in prodnate, podtalnica je visoka, zato so primernejše za travnike.",
    15: "Slovenske kmetije so majhne in razdrobljene, zato je pridelava draga in nekonkurenčna. Kmetje so stari, mladi "
        "odhajajo, relief pa otežuje strojno obdelavo.",
    16: "Visoka planota A vzhodno od Nove Gorice je Trnovski gozd, reka B v Pivški kotlini je Pivka.",
    17: "Dinarsko gorstvo se je nagubalo v alpidski orogenezi, apnenec pa je nastal v mezozoiku.",
    18: "Visoke dinarske planote imajo več padavin, sneg in nizke temperature, zato so redko poseljene. Nizke pokrajine "
        "so gosteje in bolj razpršeno poseljene.",
    19: "Opisana je kraška dolina Rakov Škocjan. Dno kraških polj redno poplavlja, zato so tam travniki, njive in "
        "naselja pa na robu polj.",
    20: "Bloke so iz dolomita (slika 6), ki je slabo prepusten, zato tam tečejo površinski potoki in nastajajo "
        "mokrišča (fluviokras).",
    21: "Kravji bal praznuje vrnitev krav s poletnih planin – planinsko pašništvo.",
    22: "Največ padavin v Sloveniji pade v Posočju (Julijske Alpe), ki ga odmaka Soča (C). Savo Bohinjko je poimenoval "
        "Bohinj, Sora se v Savo izliva pri Medvodah.",
    23: "Največja alpska planota je Pokljuka. Razvila sta se gozdarstvo in turizem (biatlon, smučarski teki).",
    24: "Jesenice so železarsko mesto. Razvilo se je zaradi železove rude v Karavankah, lesa za oglje, vodne sile ter "
        "pozneje železnice skozi Karavanke.",
    25: "Julijske Alpe so iz apnenca, ki ga razjeda korozija: nastanejo ostri vrhovi, prepadne stene in visokogorski "
        "kras (škraplje, žlebiči).",
    26: "Toplejša poletja podaljšajo sezono kopanja v alpskih jezerih in pohodništva, turisti pa pred vročino ob morju "
        "bežijo v hladnejše gore.",
}
