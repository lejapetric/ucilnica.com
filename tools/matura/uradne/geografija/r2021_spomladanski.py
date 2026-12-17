# Geografija, spomladanski rok 2021 (M211-501-1-1, M211-501-1-2, navodila M211-501-1-3)
LETO = 2021
ROK = "spomladanski"
DATUM = "3. junij 2021"
RIC = {
    "pola1": "https://www.ric.si/mma/m211-501-1-1-pdf/2021101409035904/?m=1634195039",
    "pola2": "https://www.ric.si/mma/m211-501-1-2-pdf/2021101409035905/?m=1634195039",
    "ocenjevanje": "https://www.ric.si/mma/m211-501-1-3-pdf/2021101409035906/?m=1634195039",
}

POJ2 = "Za popolno pojasnitev 2 točki, za samo opis 1 točka."
POJ1 = "Za popolno pojasnitev 1 točka, za samo opis 0 točk."
DVE2 = "Za dve popolni pojasnitvi 2 točki, za eno pojasnitev ali dva opisa 1 točka."
TRI = "Za tri pravilne rešitve 2 točki, za dve ali eno 1 točka."

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 1: Obča geografija – Regionalna geografija sveta in Evrope
# ---------------------------------------------------------------------------------------------------------------
POLA1 = [
    R("Obča", [
        Q(OBCA, 2, """Med navedenimi skupinami naravnega rastlinstva izpišite tisto, ki prevladuje na območjih severno od severnega tečajnika, in tisto, ki prevladuje na območjih, ki se najbolj približajo ekvatorju.

listnati gozd · tundrsko rastlinstvo · iglasti gozd · savansko rastlinstvo · stepsko rastlinstvo · puščavsko rastlinstvo

Območja severno od severnega tečajnika: ______
Območja, ki se najbolj približajo ekvatorju: ______""",
          ["(1) tundrsko rastlinstvo", "(1) savansko rastlinstvo"]),
        Q(OBCA, 2, """Izmed navedenih skupin naravnega rastlinstva v nalogi 1 izpišite tisto, ki prevladuje na območju, katerega podnebne značilnosti so prikazane v klimogramu na sliki 1. Opišite prilagoditev izbrane skupine naravnega rastlinstva na podnebne razmere, prikazane na sliki 1.

Prevladujoča skupina naravnega rastlinstva: ______
Opis: ______""",
          ["(1) ena od: listnati gozd / mešani gozd", "(1) opis, ena od: drevesa odvržejo listje / odpadlo listje (pozimi)"],
          slika="Slika 1: klimogram (686 mm): temperatura od okoli −3 °C pozimi do okoli 19 °C julija, padavine vse leto "
                "z rahlim poletnim viškom – zmerno celinsko podnebje."),
        Q(OBCA, 2, """Opišite lastnosti prsti hladnih območij (tundrskih prsti) in černozemov (črnih prsti) tako, da v opisa smiselno vključite dva pojma, ki ustrezno označujeta značilnosti posamezne skupine prsti. Uporabite vse navedene pojme. Izbirajte med: zračnost, zakisanost, puhlica, debel humusni horizont.

Prsti hladnih območij (tundrske prsti): ______
Černozemi (črne prsti): ______""",
          ["(1) tundrske prsti, ena od: Zračnost prsti je majhna, prsti so zakisane. / V prsteh je majhna zračnost in "
           "veliko vode, zato so prsti zakisane …",
           "(1) černozemi, ena od: Nastale so na puhlici in imajo globok humusni horizont. / Prsti so zračne in imajo "
           "debel humusni horizont. / Prsti so zračne, nastale so na puhlici."],
          dodatno="Za smiselno uporabljene štiri pojme v obeh opisih 2 točki. Za smiselno uporabljena tri ali dva pojma v "
                  "obeh opisih ALI smiselno uporabljen en pojem v vsakem opisu 1 točka."),
        Q(OBCA, 2, "Obkrožite črki pred pravilnima trditvama.",
          ["(1) C", "(1) D"],
          izbire=["Prst je prepereli del Zemljine skorje, ki v razmeroma kratkem času postane rodoviten.",
                  "Mineralni delci v prsti nastajajo s preperevanjem organskih snovi.",
                  "Pri višji vlažnosti in višjih temperaturah nastajajo debelejše prsti.",
                  "Struktura prsti nam pove, kako so mineralni delci v prsti povezani.",
                  "Izredno stare in zelo vlažne prsti na karbonatni podlagi so bazične."]),
        Q(OBCA, 2, """Imenujte skupino prsti, prikazano na sliki 2, ki ima med vsemi skupinami prsti najdebelejši E – eluvialni horizont, in pojasnite, kako ta horizont vpliva na rodovitnost prsti.

Skupina prsti: ______
Pojasnitev: ______""",
          ["(1) skupina prsti, ena od: feralsol / prsti vlažnih tropskih in subtropskih območij / rdečkasto rumena prst "
           "vročih in vlažnih predelov / rdeča / rdečerumena tropska prst / feralitna prst",
           "(1) pojasnitev, ena od: Zaradi izpiranja je prst manj rodovitna. / Horizont je izpran, zato je slabše "
           "rodovitna. / Zaradi veliko padavin je potrebno gnojenje …"],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk.",
          slika="Slika 2: profil prsti pod tropskim gozdom, globok okoli 120 cm: tanka O in A horizonta, zelo debel "
                "rumenkast E (eluvialni) horizont do okoli 60 cm, pod njim B (iluvialni) horizont in C – preperela "
                "matična podlaga."),
    ]),
    R("Svet 1", [
        Q(SVET, 2, """Na sliki 6 v barvni prilogi so s številkami 1, 2, 3 in 4 označena gorovja. Izpišite številko najstarejšega gorovja in imenujte orogenezo, v kateri je to gorovje nastalo.

Številka gorovja: ______
Orogeneza: ______""",
          ["(1) 4", "(1) hercinska"],
          slika="Slika 6 (barvna priloga): reliefni zemljevid sveta. Gorovja: 1 Skalno gorovje, 2 Andi, 3 Atlas, "
                "4 Zmajeve gore. A je v Vzhodni Afriki (Vzhodnoafriški tektonski jarek), B v Himalaji, C na Malih "
                "Antilih."),
        Q(SVET, 2, """Na sliki 6 v barvni prilogi je s črko A označeno območje, ki je nastalo predvsem s tektonskim prelamljanjem. Imenujte dve reliefni obliki, ki sta nastali kot posledici tektonskega prelamljanja.

1 ______
2 ______""",
          ["(2) dve od: tektonski jarek / Vzhodnoafriški / Srednjeafriški tektonski jarek; tektonski hrbet; kotlina / "
           "kotlina Viktorijinega jezera / tektonska kotlina; jezerska kotanja; vulkan / ognjenik; tektonska gruda / "
           "čok; udorina"]),
        Q(SVET, 2, """Današnja reliefna izoblikovanost gorovja, ki je na sliki 6 v barvni prilogi označeno s črko B, je posledica delovanja različnih preoblikovalnih procesov v preteklosti. Za posamezno geološko dobo opišite prevladujoč proces, ki je odločilno vplival na današnjo reliefno podobo označenega gorovja.

Terciar: ______
Pleistocen: ______""",
          ["(1) terciar, ena od: (alpidska) orogeneza / (alpidsko) gubanje; (horizontalni) tektonski premiki / "
           "približevanje / kolizija / trk / podrivanje / subdukcija litosferskih plošč / podrivanje Indijske / "
           "Indoavstralske plošče pod Evrazijsko ploščo",
           "(1) pleistocen, ena od: (gorska) poledenitev / ledeniško preoblikovanje / delovanje ledenika / ledeniška "
           "erozija / ledeniška akumulacija"]),
        Q(SVET, 2, "Pojasnite vpliv reliefa na podnebne značilnosti Severne Amerike.",
          ["(2) ena od:",
           "• Ker gorovje na zahodu / Skalno gorovje / Severnoameriške Kordiljere / Obalno gorovje / Sierra Nevada "
           "zadrži padavine, je notranjost sušna / manj vlažna / je privetrna stran gora bolj namočena.",
           "• Zaradi reliefne odprtosti v smeri sever–jug hladne mase s severa / snežni meteži (pozebe) prodrejo "
           "globoko proti jugu.",
           "• Zaradi reliefne odprtosti v smeri sever–jug tople zračne mase / vročinski valovi (suše) prodrejo daleč "
           "na sever.",
           "• Zaradi reliefne odprtosti v smeri sever–jug nastajajo tornadi / se mešajo tople in hladne zračne mase.",
           "• Zaradi reliefne odprtosti proti jugu / jugovzhodu sega vpliv hurikanov globoko v notranjost.",
           "• V gorah / na območjih z višjimi nadmorskimi višinami so temperature nižje / so padavine v obliki snega."],
          dodatno=POJ2),
        Q(SVET, 2, "Pojasnite vzrok za nastanek območja, ki je na sliki 6 v barvni prilogi označeno s črko C.",
          ["(2) ena od:",
           "• Zaradi stika (dveh) litosferskih plošč nastane (vulkansko) otočje.",
           "• Zaradi podrivanja / subdukcije Južnoameriške / Severnoameriške litosferske plošče pod Karibsko litosfersko "
           "ploščo je nastalo (vulkansko) otočje / Mali Antili.",
           "• Zaradi podrivanja / subdukcije litosferskih plošč lava prodira na površje.",
           "• Zaradi vulkanskega delovanja je nastalo otočje."],
          dodatno=POJ2),
    ]),
    R("Svet 2", [
        Q(SVET, 2, """Opišite naravnogeografski in družbenogeografski vzrok za intenzivnejši rečni promet po Modri reki v primerjavi z reko Kongo.

Naravnogeografski vzrok: ______
Družbenogeografski vzrok: ______""",
          ["(1) naravnogeografski vzrok, ena od: nižinski relief; ni brzic / pragov / kataraktov; daljša reka; možnost "
           "plovbe (globoko) v notranjost",
           "(1) družbenogeografski vzrok, ena od: bolj razvito kmetijstvo; večja gospodarska razvitost; večja gostota "
           "prebivalstva; več večjih mest; gostejša poselitev ob reki"],
          dodatno="Upoštevamo tudi rešitve, ki se nanašajo na Kongo."),
        Q(SVET, 2, """S pomočjo slike 7 v barvni prilogi, ki prikazuje delež turistov v Avstraliji leta 2017, na črto pred pravilnima trditvama napišite DA.

______ Kljub veliki oddaljenosti je Avstralijo leta 2017 obiskalo 20 % turistov iz Evrope.
______ 40 % turistov je tega leta prišlo iz Azije.
______ Večina turistov prihaja iz držav s poindustrijskim razvojem.
______ Med vsemi državami je največ kitajskih turistov.""",
          ["(2) DA pri prvi trditvi (20 % turistov iz Evrope) in DA pri tretji trditvi (večina iz držav s "
           "poindustrijskim razvojem)"],
          dodatno="Če kandidat poleg dveh pravilnih rešitev napiše še en DA, 1 točka. Če kandidat napiše štirikrat DA, "
                  "0 točk.",
          slika="Slika 7 (barvna priloga): tortni diagram turistov v Avstraliji 2017: Nova Zelandija 16 %, Kitajska "
                "15 %, ZDA 9 %, Velika Britanija 9 %, Japonska 5 %, Singapur 5 %, Malezija 4 %, ostala Azija 18 %, "
                "ostala Evropa 11 %, ostalo 8 %."),
        Q(SVET, 2, """Opišite pozitivno gospodarsko in pozitivno demografsko posledico turističnega obiska za lokalno prebivalstvo na Karibskem otočju.

Gospodarska posledica: ______
Demografska posledica: ______""",
          ["(1) gospodarska posledica, ena od: zaposlitev v turizmu; prodaja lokalnih izdelkov; opravljanje turističnih "
           "prevozov; prodaja kmetijskih pridelkov hotelom / restavracijam; razvoj gradbeništva; povečan dobiček; "
           "razvoj (turistične) infrastrukture",
           "(1) demografska posledica, ena od: manjše odseljevanje / manjša depopulacija; večji delež aktivnega "
           "prebivalstva; manjša brezposelnost; delež zaposlenih v terciarnem sektorju se povečuje; znanje številnih "
           "jezikov; izobraževanje za turistično dejavnost / višja stopnja izobrazbe; večja gostota prebivalstva / več "
           "večjih mest; priseljevanje prebivalstva; spreminjanje narodnostne sestave"]),
        Q(SVET, 2, "Pojasnite eno rešitev za prometno stanje, prikazano na sliki 3, značilno za mnoga velemesta po svetu.",
          ["(2) ena od:",
           "• Z razvojem javnega prometa bi mesta razbremenili osebnih avtomobilov.",
           "• S sistemom hitrih avtobusov, ki pripeljejo dnevne migrante iz terminalov / parkirišč okoli mesta, se "
           "promet zmanjša.",
           "• S sistemom vstopa v mesto samo določenim prevoznim sredstvom (par–nepar) v določenem dnevu.",
           "• Dovoliti vstop v mesta le vozilom s polnim številom potnikov, kar zmanjša skupno število vozil.",
           "• Integriran sistem javnih prevozov, s katerim lahko z enotno vozovnico prestopaš z ene linije na drugo.",
           "• S prostorskim načrtovanjem se delovna mesta razpršijo.",
           "• Z zgraditvijo kolesarskih stez se spodbuja kolesarjenje."],
          dodatno=POJ2,
          slika="Slika 3: fotografija prometnega zastoja – večpasovna cesta v indijskem velemestu, popolnoma zapolnjena "
                "z avtomobili in avtobusi."),
        Q(SVET, 2, """Preberite besedilo in pojasnite vzrok za spremembe v številu kitajskih turistov po svetu.

Kitajska postaja najpomembnejši igralec tudi na področju turizma. Leta 2016 je okoli 136 milijonov Kitajcev turistično potovalo v tujino. Večina jih še vedno potuje v sosednje države, vedno več pa na zahod, tudi v Evropo. Kitajska je s približno 9% deležem Kitajcev v globalnem turizmu že prehitela ZDA (66 milijonov). Kitajski turisti v tujini porabijo bistveno več denarja, to je okoli 300 milijard dolarjev, drugače od ameriških, ki letno v tujini pustijo okoli 100 milijard dolarjev.
(Prirejeno po: Kuzma, V., 2018: Kitajski turizem. Perspectives.)""",
          ["(2) ena od:",
           "• Z izboljšanjem ekonomskega stanja prebivalstva / povečanjem srednjega sloja si Kitajci lahko privoščijo "
           "obisk tujine / nakupe v tujini.",
           "• S povečanjem urbanega prebivalstva se je povečala želja po spoznavanju novih kultur / kulinarike.",
           "• Zaradi hitre gospodarske rasti se povečuje poslovni turizem."],
          dodatno=POJ2),
    ]),
    R("Evropa 1", [
        Q(EVR, 2, """V preglednico pred vsako trditev vpišite DA, če je pravilna, in NE, če je napačna.

______ Večje izhlapevanje morske vode omogoča pogoste in obilne poletne padavine v Sredozemlju.
______ V alpskih dolinah in kotlinah se pozimi pogosto pojavi temperaturni obrat (inverzija).
______ Islandski anticiklon ima pozimi večji vpliv na vreme v Evropi kakor poleti.""",
          ["(2) NE; DA; NE"],
          dodatno=TRI),
        Q(EVR, 2, """V preglednici 1 so s črkami A, B in C označene povprečne mesečne temperature (v stopinjah Celzija) v treh evropskih krajih. Napišite črko kraja, ki leži najbližje Atlantskemu oceanu, in črko kraja, ki je od njega najbolj oddaljen.

Kraj | jan. | feb. | mar. | apr. | maj | jun. | jul. | avg. | sep. | okt. | nov. | dec.
A | 0,5 | 1,2 | 4,6 | 8,7 | 13,9 | 16,6 | 18,4 | 17,8 | 13,6 | 9,1 | 4,4 | 1,8
B | –6,1 | –4,8 | 0,4 | 9,3 | 15,5 | 19,0 | 20,8 | 20,1 | 14,9 | 7,8 | 2,0 | –2,6
C | 5,1 | 5,1 | 6,3 | 8,0 | 10,5 | 13,3 | 14,9 | 14,6 | 13,0 | 10,3 | 6,7 | 5,3

Črka kraja, ki leži najbližje Atlantskemu oceanu: ______
Črka kraja, ki je od Atlantskega oceana najbolj oddaljen: ______""",
          ["(1) C", "(1) B"]),
        Q(EVR, 2, """S pomočjo slike 8 v barvni prilogi napišite, koliko znaša zračni tlak nad Avstrijo. Med navedenimi vremenskimi razmerami obkrožite tisto, ki najbolje opisuje vreme nad Pirenejskim polotokom, dne, 12. 12. 2016.

Zračni tlak: ______ hPa/mb
VREMENSKE RAZMERE NAD PIRENEJSKIM POLOTOKOM: suho in vroče · sončno z meglo po nižinah in kotlinah · deževno in toplo""",
          ["(1) upoštevajo se vrednosti od 1022 do 1028 hPa", "(1) sončno z meglo po nižinah in kotlinah"],
          slika="Slika 8 (barvna priloga): vremenska satelitska slika Evrope 12. 12. 2016 z izobarami: ciklona (N) nad "
                "severnim Atlantikom in Skandinavijo, nad Srednjo Evropo in Pirenejskim polotokom anticiklon (V) z "
                "izobarami okoli 1025 hPa in jasnim nebom."),
        Q(EVR, 2, "S pomočjo slike 9 v barvni prilogi, ki prikazuje letno količino padavin v Evropi, pojasnite vzrok za "
                  "večjo količino padavin na območju, označenem s črko A, v primerjavi z območjem, označenim s črko B.",
          ["(2) ena od:",
           "• Zaradi dviganja zraka čez gorsko pregrado / Alpe nastajajo orografske padavine.",
           "• Zaradi zahodnih vetrov se zračne gmote nad Alpami dvigajo in kondenzirajo.",
           "• Zaradi orografskega učinka prihaja do kondenzacije.",
           "• Zaradi bližine morja se padavine izcedijo na orografskih ovirah.",
           "• Zaradi večje oddaljenosti od morja / kontinentalnosti / celinskosti padavine ne dosežejo Panonske nižine.",
           "• Zaradi zaprtosti z vseh strani se zrak nad Panonsko nižino spušča in suši …"],
          dodatno=POJ2,
          slika="Slika 9 (barvna priloga): zemljevid letne količine padavin v Evropi; A je v Alpah (temno modro, "
                "1000–2000 mm in več), B v Panonski nižini (svetlo, 500–750 mm)."),
        Q(EVR, 2, """Z opisom vzroka in posledice pojasnite vlogo človeka pri v besedilu opisanih podnebnih spremembah v Evropi.

Na Nizozemskem so v bližini mesta Tilburg zabeležili 39,1 °C. Številka je presegla rekord 38,6 °C iz avgusta 1944. V Belgiji se je živo srebro ustavilo na 38,9 °C. S tem je bil tudi v Belgiji presežen prejšnji rekord iz leta 1947, ko so izmerili 38,8 °C.
(Vir: 24ur.com)""",
          ["(2) ena od:", "• Človek izpušča toplogredne pline, zato se ozračje segreva.",
           "• Človek uporablja fosilna goriva, zato se povečujejo koncentracije toplogrednih plinov v ozračju.",
           "• Človek povečuje učinek tople grede, zato se ozračje segreva …"],
          dodatno=POJ2),
    ]),
    R("Evropa 2", [
        Q(EVR, 1, """Na sliki 4 so s črkami A, B in C označeni grafi, ki prikazujejo deleže (odstotke) zaposlenih v primarnem, sekundarnem in terciarnem sektorju na Nizozemskem, v Moldaviji in na Madžarskem. Napišite črko grafa, ki prikazuje omenjene deleže na Nizozemskem.

Črka grafa: ______""",
          ["(1) C"],
          slika="Slika 4: trije tortni diagrami zaposlenosti (primarni / sekundarni / terciarni sektor): A 5 / 30 / 65 %, "
                "B 32 / 12 / 56 %, C 1 / 17 / 82 %."),
        Q(EVR, 1, "Obkrožite kmetijski pridelek, katerega pridelava je prikazana na sliki 5.\n\nriž · tobak · sončnična "
                  "semena · agrumi · pluta",
          ["(1) agrumi"],
          slika="Slika 5: stolpčni graf »Pridelano leta 2018«: Španija okoli 3300, "
                "Italija okoli 1800, Grčija okoli 950, Portugalska okoli 300."),
        Q(EVR, 2, """Opišite dva različna cilja skupne kmetijske politike v Evropski uniji.

1 ______
2 ______""",
          ["(2) dve od: zagotovitev hrane / dvig kmetijske proizvodnje; dostopne cene pridelkov; dvig življenjskega "
           "standarda kmetom; zagotovljene / zaščitene odkupne cene; neposredna plačila kmetijam; subvencije / podpora / "
           "posojila za ekološko / sonaravno kmetovanje / za opuščanje množične proizvodnje / za inovacije v "
           "kmetijstvu; programi izobraževanja; kmetijske svetovalne službe; ohranjanje poselitve na podeželju; "
           "varovanje narave / biotske pestrosti / trajnostnega razvoja; subvencije"]),
        Q(EVR, 2, """S pomočjo slike 10 v barvni prilogi imenujte območja na Nizozemskem, ki so jih pridobili iz morja. Opišite še dve fazi pridobivanja kmetijskih površin na teh območjih po prvi fazi, ki jo predstavlja gradnja nasipov.

Ime: ______
Prva faza: gradnja nasipov
Druga faza: ______
Tretja faza: ______""",
          ["(2) polderji; druga faza, ena od: gradnja kanalov, jarkov, zapornic / črpanje vode s črpalkami / z mlini na "
           "veter / odtekanjem po kanalih / izsuševanje; tretja faza, ena od: kultiviranje osušenih / blatnih tal / "
           "gojenje slanoljubnih rastlin (halofitov) / razsoljevanje (prsti) / priprava ali nasutje rodovitne prsti / "
           "priprava kmetijskih zemljišč"],
          dodatno=TRI,
          slika="Slika 10 (barvna priloga): risba pridobivanja zemlje iz morja: nasip ob morju, za njim mreža kanalov, "
                "mlini na veter in pravokotne njive."),
        Q(EVR, 2, """Na sliki 11 v barvni prilogi so s črkami A, B, C, D in E označena območja v Evropi. K vsaki trditvi napišite črko območja, ki ga trditev opisuje.

______ Kmetijska proizvodnja je zaradi privatizacije kmetijskih zemljišč po letu 1990 zelo upadla.
______ V 19. stoletju so bolezni večkrat uničile pridelek, kar je povzročilo lakoto in izseljevanje.
______ K visoki produktivnosti kmetijstva sta prispevali tradicija obveznega šolanja kmetov in nadzor kakovosti kmetijskih pridelkov.""",
          ["(2) D; A; C"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka.",
          slika="Slika 11 (barvna priloga): reliefni zemljevid Evrope; A na Irskem, B v zahodni Franciji, C na Danskem, "
                "D v vzhodni Srednji Evropi (Madžarska), E v severni Italiji."),
        Q(EVR, 2, """Obkrožite podnebno značilnost, ki omejuje kmetijstvo na območju Vzhodne Evrope in je v legendi na sliki 12 v barvni prilogi označeno s črko A. Pojasnite vzrok za to podnebno značilnost tega območja.

PODNEBNA ZNAČILNOST: poletna suša · poletne nizke temperature · deževje poleti · majhna letna temperaturna amplituda
Pojasnitev: ______""",
          ["(1) poletna suša",
           "(1) pojasnitev: Zaradi celinske lege / lege v notranjosti celine / oddaljenosti od Atlantika / celinskosti je "
           "majhna povprečna letna količina padavin / je manj kot 500 mm padavin letno / je veliko izhlapevanje / so "
           "visoke poletne temperature / je polsušno (in sušno) podnebje / je pogosta poletna suša."],
          slika="Slika 12 (barvna priloga): zemljevid omejitvenih naravnih dejavnikov za poselitev in kmetijstvo v "
                "Vzhodni Evropi in Rusiji: kmetijski trikotnik, močvirna tla, stalno zamrznjena tla, gorski svet; "
                "območje A je na jugu ob Kaspijskem jezeru in v južni Rusiji."),
    ]),
]

RAZ1 = {
    1: "Severno od severnega tečajnika je tundra, okoli ekvatorja pa so poleg deževnega gozda tudi savane – med "
       "naštetimi je to savansko rastlinstvo.",
    2: "Klimogram kaže zmerno celinsko podnebje s hladno zimo. Tam raste listnati (mešani) gozd, ki se mrazu prilagodi "
       "tako, da jeseni odvrže listje.",
    3: "Tundrske prsti so mokre in slabo zračne, zato kisle (zakisane). Černozemi so nastali na puhlici, so zračni in "
       "imajo debel humusni horizont.",
    4: "V toplem vlažnem podnebju preperevanje hitro napreduje, zato so prsti debelejše (C), struktura pa pove, kako so "
       "delci povezani (D). Prst nastaja zelo počasi, mineralni delci nastanejo iz kamnin, stare in vlažne prsti so "
       "sprane in kisle.",
    5: "Tak profil imajo prsti vlažnih tropov (feralsoli). Obilne padavine iz E-horizonta izperejo hranila, zato so "
       "slabo rodovitne in potrebujejo gnojenje.",
    6: "Zmajeve gore (4) so najstarejše; nastale so v hercinski orogenezi. Skalno gorovje, Andi in Atlas so mlajši.",
    7: "Pri prelamljanju se deli skorje pogreznejo (tektonski jarki, kotline z jezeri) ali dvignejo (grude, hrbti), ob "
       "prelomih pa nastajajo vulkani.",
    8: "Himalaja (B) je v terciarju nastala z gubanjem ob trku Indijske in Evrazijske plošče, v pleistocenu pa so jo "
       "preoblikovali ledeniki.",
    9: "Gorovja na zahodu zadržijo vlago s Pacifika, zato je notranjost suha. Ker ni gorovja v smeri vzhod–zahod, "
       "prodirajo hladne zračne mase daleč na jug in tople na sever – nastajajo tornadi in pozebe.",
    10: "Mali Antili (C) so vulkansko otočje: oceanska plošča se podriva pod Karibsko, magma se dviga in gradi vulkane.",
    11: "Jangce teče po nižinah brez slapov in je ploven globoko v notranjost, ob njem pa je gosto poseljeno in "
        "gospodarsko razvito območje. Kongo ima katarakte, poselitev ob njem je redka.",
    12: "Evropa: Velika Britanija 9 % + ostala Evropa 11 % = 20 % (DA). Iz Azije je več kot 40 % (Kitajska, Japonska, "
        "Singapur, Malezija, ostala Azija), največ turistov je iz Nove Zelandije, večina pa iz razvitih držav (DA).",
    13: "Turizem domačinom daje zaposlitev in trg za izdelke ter pridelke. Zato se manj ljudi odseljuje, več je "
        "aktivnega prebivalstva, ljudje se izobražujejo in učijo jezikov.",
    14: "Zastoje zmanjša dober javni promet (z enotno vozovnico in parkirišči P+R), omejitve vstopa avtomobilov v "
        "mesto in kolesarske steze. Pojasni, kako ukrep zmanjša število avtomobilov.",
    15: "Z gospodarsko rastjo se je na Kitajskem okrepil srednji sloj, ki si lahko privošči potovanja in nakupe v "
        "tujini.",
    16: "Sredozemlje ima suha poletja zaradi subtropskega anticiklona (NE). V alpskih dolinah je pozimi pogost "
        "temperaturni obrat (DA). Islandski je ciklon, ne anticiklon (NE).",
    17: "Najmanjša amplituda in mile zime kažejo oceanski vpliv – kraj C je ob Atlantiku. Kraj B ima mrzle zime in "
        "največjo amplitudo, zato je najbolj celinski.",
    18: "Nad Avstrijo je okoli 1025 hPa (anticiklon). V anticiklonu je pozimi jasno, v nižinah in kotlinah pa se "
        "zadržuje megla.",
    19: "Zahodni vetrovi nosijo vlažen zrak proti Alpam (A), kjer se dviga, ohlaja in izceja (orografske padavine). "
        "Panonska nižina (B) je daleč od morja in v zavetrju gora, zato je bolj suha.",
    20: "Človek kuri fosilna goriva in izpušča toplogredne pline, ki krepijo učinek tople grede, zato se ozračje "
        "segreva in vročinski rekordi so pogostejši.",
    21: "Nizozemska je visoko razvita: v kmetijstvu dela le 1 %, v storitvah 82 % – graf C.",
    22: "Največ pridela Španija, nato Italija in Grčija – to so agrumi, značilni za sredozemsko podnebje.",
    23: "Skupna kmetijska politika EU zagotavlja dovolj hrane po dostopnih cenah, kmetom stabilen dohodek (neposredna "
        "plačila), spodbuja pa tudi sonaravno kmetovanje in ohranjanje podeželja.",
    24: "Iz morja pridobljena zemlja so polderji. Po gradnji nasipov vodo izčrpajo (nekoč z mlini, danes s črpalkami) "
        "in speljejo po kanalih, nato tla razsolijo in pripravijo za obdelavo.",
    25: "Po privatizaciji po letu 1990 je kmetijstvo upadlo v nekdanjih socialističnih državah (D). Krompirjeva plesen "
        "je v 19. stoletju povzročila lakoto na Irskem (A). Danska (C) slovi po izobraženih kmetih in nadzoru kakovosti.",
    26: "Na jugu Vzhodne Evrope (A) je daleč od Atlantika malo padavin in poleti vroče, zato je pogosta poletna suša.",
}

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 2: Obča geografija – Geografija Slovenije
# ---------------------------------------------------------------------------------------------------------------
POLA2 = [
    R("Obča", [
        Q(OBCA, 2, """Na sliki 9 v barvni prilogi so označena glavna nahajališča in oskrbne poti s fosilnimi gorivi po svetu. Pri vsaki trditvi obkrožite DA, če je pravilna, in NE, če je napačna.

DA NE Največja izvoznica nafte v Južni Ameriki je Venezuela.
DA NE Evropa se z zemeljskim plinom v največjem deležu oskrbuje iz Sibirije.
DA NE V Aziji je med največjimi izvoznicami fosilnih goriv Japonska.""",
          ["(2) DA; DA; NE"],
          dodatno=TRI,
          slika="Slika 9 (barvna priloga): zemljevid sveta z naftnimi polji, polji zemeljskega plina in premoga ter "
                "puščicami oskrbnih poti (nafta rdeče, plin oranžno, premog črno). Iz Venezuele vodijo puščice proti "
                "ZDA, iz Sibirije plinovodi v Evropo, Japonska je cilj puščic."),
        Q(OBCA, 2, """Na črto pod vsakim opisom napišite ime ustreznega obnovljivega energijskega vira.

Izkoriščanje energijskega vira je odvisno od vremenskih razmer. Graditev elektrarn je zelo draga, presežkov energije pa se pri njihovem obratovanju ne da shraniti. V razvoju teh elektrarn je Danska med vodilnimi v Evropi. ______

Uporablja se predvsem za ogrevanje, lahko pa tudi za proizvodnjo elektrike. Odvisen je od naravnih razmer. Do 18. stoletja je bil glavni energijski vir. Pri uporabi tega obnovljivega energijskega vira se v ozračje sprošča CO₂. ______""",
          ["(1) ena od: veter / vetrna energija / energija vetra",
           "(1) ena od: biomasa / lesna biomasa / les / lesni odpadki / lesna energija"]),
        Q(OBCA, 2, """Gospodarski razvoj nekaterih držav je odvisen od izvoza rud, kar lahko prinaša velik dobiček. Opišite še eno pozitivno in eno negativno posledico te odvisnosti.

Opis (pozitivna posledica): ______
Opis (negativna posledica): ______""",
          ["(1) pozitivna posledica, ena od: kapital za nadaljnji razvoj države; večji gospodarski razvoj; delovna "
           "mesta / več zaposlenih; razvoj infrastrukture; razvoj drugih gospodarskih dejavnosti; tehnološki razvoj; "
           "privabljanje tujih investicij",
           "(1) negativna posledica, ena od: nihanje cen rud na trgu; pomanjkanje povpraševanja; odvisnost od enega "
           "vira zaslužka; zmanjšanje zalog rud; nestabilno gospodarstvo; okoljski problemi; izkoriščanje poceni "
           "delovne sile"]),
        Q(OBCA, 2, """Graf na sliki 1 prikazuje spreminjanje deleža industrije v celotnem BDP po različnih državah v obdobju med 1995 in 2016. Opišite vzrok za upad deleža industrije v prikazanih državah v letu 2008 in obkrožite dejavnik, ki je najbolj vplival na rast po letu 2013 v večini prikazanih držav.

Opis: ______
DEJAVNIK: cenejša delovna sila · nižji okoljski standardi · finančni kapital · surovine""",
          ["(1) opis, ena od: gospodarska / ekonomska kriza; globalna kriza; finančna kriza; dolžniška kriza; pok "
           "nepremičninskega balona; recesija",
           "(1) finančni kapital"],
          slika="Slika 1: črtni graf deleža industrije v BDP 1995–2016 za Nemčijo (okoli 22 %), Slovenijo, Italijo, ZDA "
                "in Veliko Britanijo (okoli 10 %). Okoli leta 2009 vse krivulje izrazito padejo, po 2013 večinoma "
                "rahlo naraščajo."),
        Q(OBCA, 2, """S pomočjo slik 10 in 11 v barvni prilogi primerjajte industrijsko mestno četrt v Angliji leta 1950 in 2020. Z opisom vzroka in posledice pojasnite okoljsko in demografsko spremembo.

Okoljska sprememba: ______
Demografska sprememba: ______""",
          ["(1) okoljska sprememba, ena od:",
           "• Ni več tovarniških hal, zato je manj onesnažen zrak / je reka čistejša / manj gost promet.",
           "• Tovarno so zamenjali objekti, ki manj onesnažujejo okolje.",
           "• Težko industrijo je zamenjala nova vrsta industrije, ki manj onesnažuje okolje / je okolju prijaznejša.",
           "• Zaradi čistejšega zraka je več zelenih površin / okolje za bivanje prijaznejše.",
           "• Manj je industrijskih objektov, zato je več prostora za zelene / rekreativne površine.",
           "(1) demografska sprememba, ena od:",
           "• Zaradi manjših potreb po delovni sili je manjša gostota prebivalstva.",
           "• Terciarne (storitvene) dejavnosti zaposlujejo kvalificirano / visoko izobraženo delovno silo.",
           "• Zaradi razvoja novih industrijskih panog je manjša potreba po delovni sili / je manj zaposlene delovne "
           "sile / je delovna sila bolj izobražena / je več mlajše delovne sile."],
          dodatno="Za dve pojasnitvi 2 točki, za eno pojasnitev ali dva opisa 1 točka.",
          slika="Slika 10 (barvna priloga): risba industrijske četrti 1950 – opečnate tovarniške hale z visokim "
                "dimnikom in vrste delavskih hiš. Slika 11: ista četrt 2020 – sodobne poslovne stavbe, parkirišča, "
                "zelenice in drevesa."),
    ]),
    R("Slovenija 1", [
        Q(SLO, 2, """Besedilo opisuje značilnosti reke Mure. Izpišite dva hidrološka pojma, ki sta opisana v besedilu. Izbirajte med: porečje, povodje, rečni režim, rečni sistem (rečje), razvodnica, pretok reke.

Mura je reka, ki izvira v Radstadtskih Turah v Avstriji. Območje, ki ga odmaka, obsega dele Avstrije, Slovenije, Hrvaške in Madžarske. Njeni večji levi pritoki so Taurach, Liesing in Murica v Avstriji ter Ledava, desni pritoki so Kainach in Solba v Avstriji ter Ščavnica v Sloveniji. O gradnji verige hidroelektrarn na slovenskem delu Mure se govori že dolgo. Njihovi gradnji nasprotujejo številni naravovarstveniki in velik del domačinov, ki so že ustanovili več civilnih pobud.

1 ______
2 ______""",
          ["(2) rečni sistem (rečje); porečje"]),
        Q(SLO, 1, "Na sliko 2 z osnovno rečno mrežo Slovenije vrišite razvodnico med porečjema Save in Drave, ki naj "
                  "poteka od slovensko-avstrijske do slovensko-hrvaške državne meje.",
          ["(1) Vrisana mora biti črta, ki poteka od slovensko-avstrijske do slovensko-hrvaške državne meje (črta ne sme "
           "sekati rečnega toka)."],
          slika="Slika 2: nemi zemljevid Slovenije z rečno mrežo; A je reka na jugozahodu ob morju, B reka na "
                "severozahodu (zgornje Posočje), C reka v osrednji Sloveniji, D reka na severovzhodu (Mura)."),
        Q(SLO, 3, """Hidrograma na slikah 3 in 4 prikazujeta povprečne mesečne pretoke dveh rek. V prazna kvadratka na slikah 3 in 4 vpišite ustrezno enoto za vodni (rečni) pretok. Ugotovite, katerima rekama pripadata hidrograma na slikah 3 in 4, tako da s slike 2 v nalogi 7 za vsak hidrogram izpišete ustrezno črko. Izbirajte med črkami A, B, C in D.

Črka za hidrogram na sliki 3: ______
Črka za hidrogram na sliki 4: ______""",
          ["(1) m³/s", "(1) hidrogram na sliki 3: A", "(1) hidrogram na sliki 4: D"],
          dodatno="Zadošča vpis ustrezne enote v en kvadrat. Če se zapisa enote pri slikah 3 in 4 razlikujeta, 0 točk.",
          slika="Slika 3: hidrogram z majhnimi pretoki (do okoli 6 m³/s): visoki pozimi in jeseni (višek decembra), "
                "izrazit minimum julija in avgusta. Slika 4: hidrogram z velikimi pretoki (do okoli 500 m³/s): višek "
                "maja in junija, najnižji pozimi."),
        Q(SLO, 2, "Pojasnite vpliv kamninske zgradbe na kakovost skalne vode v Sloveniji.",
          ["(2) ena od:", "• Zaradi apnenca / prepustnih kamnin strupene snovi / kemikalije (hitreje) pronicajo v vodo.",
           "• Zaradi prepustnih kamnin se voda hitreje onesnaži.",
           "• Zaradi hitrejšega odtoka v notranjost imajo vode slabšo samočistilno sposobnost."],
          dodatno=POJ2),
        Q(SLO, 2, """Pojasnite vpliv naravnogeografske in družbenogeografske značilnosti Tržaškega zaliva na večjo ekološko občutljivost morske vode.

Naravnogeografska značilnost: ______
Družbenogeografska značilnost: ______""",
          ["(1) naravnogeografska značilnost, ena od:",
           "• Ker je morje (v Tržaškem zalivu) plitvo, ima manjšo samočistilno sposobnost / se hitreje koncentrirajo "
           "škodljive snovi.",
           "• Ker je morje zaprto / plitvo, so morski tokovi šibkejši.",
           "• Ker so morski tokovi šibki, se voda počasneje izmenjuje.",
           "(1) družbenogeografska značilnost, ena od:",
           "• Zaradi večje zgostitve prebivalstva / naselij / gospodarskih dejavnosti / pristaniških dejavnosti / "
           "pomorskega prometa / turizma / litoralizacije je več odpadnih voda / je večja kanalizacijska obremenjenost.",
           "• Zaradi kmetijskih dejavnosti se poveča vnos hranil (dušika in fosforja) / pesticidov.",
           "• Zaradi povečanega vnosa hranil / pesticidov prihaja do cvetenja morja."],
          dodatno=DVE2),
    ]),
    R("Slovenija 2", [
        Q(SLO, 2, """Opišite dve demografski spremembi v Sloveniji po letu 2000, ki sta posledici pozitivnega migracijskega salda.

1 ______
2 ______""",
          ["(2) dve od: povečanje števila prebivalcev; višja rodnost; večji naravni prirastek; spremenila se je "
           "narodnostna sestava; več prebivalcev druge narodnosti; spremenila se je verska sestava; več delovno "
           "aktivnega prebivalstva; več mlajšega prebivalstva …"]),
        Q(SLO, 2, """Graf na sliki 5 prikazuje zaposlitveno sestavo prebivalstva v Sloveniji leta 2003 po sektorjih dejavnosti. Imenujte gospodarsko dejavnost, ki je del sektorja, označenega s črko C, v kateri je bilo zaposlenega največ prebivalstva. Napišite tudi, kako se je spreminjal delež tega sektorja po letu 2003.

Gospodarska dejavnost, ki zaposluje največ prebivalstva: ______
Sprememba: ______""",
          ["(1) industrija", "(1) sprememba, ena od: se je zmanjšal / je upadal"],
          slika="Slika 5: tortni diagram zaposlenih v Sloveniji 2003: A 56,2 %, B 4,4 %, C 39,4 %."),
        Q(SLO, 2, "Obkrožite črki pred dvema trditvama, ki najbolj točno opisujeta demografske značilnosti Ljubljanske "
                  "kotline.",
          ["(1) C", "(1) E"],
          izbire=["Nižja rodnost v zadnjih dvajsetih letih je bila pogosto vzrok za upadanje števila prebivalstva.",
                  "Zaradi ekonomskih vzrokov in selitev v mesta je izrazit proces suburbanizacije.",
                  "K hitrejšemu gospodarskemu razvoju pokrajine je pripomogel pozitivni migracijski saldo.",
                  "Povprečna starost prebivalstva v Ljubljanski kotlini je nad 60 let.",
                  "Etnična sestava prebivalstva v Ljubljanski kotlini je bolj heterogena od etnične sestave v "
                  "pokrajinah, ki jo obdajajo."]),
        Q(SLO, 2, """Pojasnite gibanje naravnega prirastka v Sloveniji v letih po 2. svetovni vojni (med 1945 in 1952) in po letu 1990.

Po 2. svetovni vojni (med 1945 in 1952): ______
Po letu 1990: ______""",
          ["(1) po 2. svetovni vojni, ena od: Naravni prirastek se je povečal zaradi manjše umrljivosti. / … zaradi "
           "večje rodnosti. / … zaradi optimizma po vojni.",
           "(1) po letu 1990, ena od: Naravni prirastek se je zmanjšal zaradi načrtovanja družine. / … zaradi nižje "
           "rodnosti. / … zaradi želje po dokončanju študija. / … ker se mladi odločajo za družino pozneje. / … ker "
           "poskušajo prej urediti stanovanjsko problematiko. / … ker so se odločali za manj otrok."],
          dodatno="Za dve smiselni pojasnitvi 2 točki, za eno pojasnitev ali dva smiselna opisa 1 točka."),
        Q(SLO, 2, """Starostni piramidi na slikah 6 in 7 prikazujeta starostno in spolno sestavo prebivalstva Goričkega in Pomurske ravnine. Napišite številko slike, ki prikazuje značilnosti prebivalstva Pomurske ravnine, in pojasnite svojo odločitev.

Značilnosti prebivalstva Pomurske ravnine prikazuje slika ______.
Pojasnitev: ______""",
          ["(1) 7",
           "(1) pojasnitev, ena od:",
           "• Zaradi priseljevanja v Pomursko ravnino je večji delež mlajšega prebivalstva / otrok / aktivnega / "
           "zrelega prebivalstva.",
           "• Zaradi odseljevanja je na Goričkem večji delež starejšega prebivalstva / manjši delež aktivnega / mladega "
           "prebivalstva / otrok.",
           "• Zaradi večjega števila delovnih mest je več aktivnega prebivalstva.",
           "• Zaradi prevladujočega kmetijstva je na Goričkem več starejšega prebivalstva."],
          dodatno="Za smiselno pojasnitev 1 točka, za samo opis 0 točk.",
          slika="Sliki 6 in 7: starostni piramidi 1991. Na sliki 6 so najširše starejše skupine (60–74 let), mlajših je "
                "malo. Na sliki 7 so najširše skupine 20–44 let, starejših je manj."),
    ]),
    R("Slovenija – pokrajine 1", [
        Q(POK, 2, """Imenujte ledeniško dolino, ki je na sliki 12 v barvni prilogi označena s črko A, in planoto, označeno s črko B.

A (ledeniška dolina): ______
B (planota): ______""",
          ["(1) A, ena od: Trenta / Zgornja Soška dolina", "(1) B: Pokljuka"],
          slika="Slika 12 (barvna priloga): reliefni zemljevid Julijskih Alp; A je dolina zahodno od Triglava, B planota "
                "vzhodno od Triglava, nad Bohinjem."),
        Q(POK, 2, """Imenujte prevladujoč zunanji preoblikovalni proces, ki je v geološki preteklosti izoblikoval gorske vrhove na sliki 13 v barvni prilogi, in geološko obdobje njihovega najintenzivnejšega preoblikovanja.

Zunanji preoblikovalni proces: ______
Geološka doba: ______""",
          ["(1) ena od: (ledeniška) erozija / poledenitev / ledeniško preoblikovanje / gorska poledenitev",
           "(1) ena od: pleistocen / kvartar"],
          slika="Slika 13 (barvna priloga): fotografija ostrih, strmih apnenčastih vrhov (Špikova skupina) nad "
                "jesenskim gozdom."),
        Q(POK, 2, "Obkrožite črki pred trditvama, ki opisujeta značilnosti Kamniško-Savinjskih Alp.",
          ["(1) B", "(1) C"],
          izbire=["Gradijo jih pretežno apnenci in dolomiti, ki so se odlagali v Panonskem morju.",
                  "Na prisojnem pobočju je razvito planinsko pašništvo.",
                  "Reke, ki izvirajo v gorovju, imajo snežno-dežni rečni režim.",
                  "Na območju Kamniško-Savinjskih Alp ni smučarskih centrov."]),
        Q(POK, 2, "S pomočjo slike 14 v barvni prilogi pojasnite vpliv kamnin v legendi, označenih s črko A, na reliefne "
                  "značilnosti Karavank.",
          ["(2) ena od:",
           "• Zaradi paleozojskih / silikatnih / manj odpornih / mehkejših kamnin so nižje nadmorske višine.",
           "• Zaradi manj odpornih / mehkejših kamnin so Karavanke položnejše / bolj uravnane / manj strme.",
           "• Zaradi neprepustnih kamnin v Karavankah so reke izoblikovale doline / je gostejše rečno omrežje."],
          dodatno=POJ2,
          slika="Slika 14 (barvna priloga): geološka karta severozahodne Slovenije: Julijske in Kamniško-Savinjske Alpe "
                "so večinoma iz mezozojskih kamnin (roza), v Karavankah je pas kamnin A (rjavo) – starejše, paleozojske "
                "kamnine."),
        Q(POK, 2, "Slika 8 prikazuje spremembo rabe tal na Veliki planini med letoma 2002 in 2017. Pojasnite naravno "
                  "geografsko posledico teh sprememb.",
          ["(2) ena od:",
           "• Zaradi izsekavanja gozda / gradnje vlak (cest) se na območju poveča erozija.",
           "• Manj gozda vpliva na večjo vetrovnost območja.",
           "• Z zmanjševanjem gozda / povečanjem travniških površin se poveča vodni odtok.",
           "• S krčenjem gozda se krči habitat za gozdne živali.",
           "• Več travnih površin prinaša več travniških rastlinskih in živalskih vrst …"],
          dodatno=POJ2,
          slika="Slika 8: črtni graf 2002–2017: površina trajnih travnikov naraste s okoli 325 na 400 ha, površina "
                "gozda upade s okoli 190 na 120 ha."),
    ]),
    R("Slovenija – pokrajine 2", [
        Q(POK, 2, """Imenujte prevladujoč zunanji preoblikovalni proces v Dinarskokraških pokrajinah in eno lastnost vodovja v teh pokrajinah.

Preoblikovalni proces: ______
Lastnost vodovja: ______""",
          ["(1) korozija / kemično / kraško preperevanje / raztapljanje apnenca / kemična erozija",
           "(1) ena od: malo površinskih voda; redka rečna mreža; vertikalni odtok; reke tečejo le po kraških poljih; "
           "voda ponikne / ponikalnice; veliko podzemnih voda; prisotnost skalne vode; manjša samočistilna sposobnost …"]),
        Q(POK, 2, """Dopolnite trditve tako, da pri vsaki napišete ustrezno ime Dinarskokraške pokrajine.

V dinarski smeri se od Logatca do Babnega polja razteza ______.
Mejno dinarskokraško hribovje (planota), ki edino nima dinarske slemenitve, se imenuje ______.
Pokrajina, preko katere poteka tudi razvodnica med Črnim in Jadranskim morjem ter je hkrati znana po najbolj obiskani kraški jami, se imenuje ______.""",
          ["(2) Notranjsko podolje; Gorjanci; Pivška kotlina / Postojnska kotlina / Pivka"],
          dodatno=TRI),
        Q(POK, 2, """S pomočjo besedila navedite en družbenogeografski in en naravnogeografski vzrok za postavitev sedeža podjetja Slovenski državni gozdovi v Kočevju.

Kočevje, 1. julij 2016 – Ustanovitev družbe Slovenski državni gozdovi je zgodovinski dogodek za Kočevsko in Slovenijo, je ob začetku delovanja podjetja v Kočevju ocenil pristojni minister Dejan Židan. Prvi mož družbe Miha Marenče želi, da bi bila družba pomemben igralec pri dobavi gozdno-lesnih sortimentov.
(Vir: sta.si)

Družbenogeografski vzrok: ______
Naravnogeografski vzrok: ______""",
          ["(1) družbenogeografski vzrok, ena od: gozdarska tradicija; gozdarsko znanje; podpora policentričnemu razvoju; "
           "dobra prometna dostopnost …",
           "(1) naravnogeografski vzrok, ena od: velik delež gozda / velika gozdnatost …"]),
        Q(POK, 2, "S pomočjo slike 15 v barvni prilogi pojasnite lego naselij na kraških poljih.",
          ["(2) ena od:", "• Zaradi kraških poplav so naselja na dvignjenem robu polja.",
           "• Zaradi manjše verjetnosti poplav so naselja na višjih legah.",
           "• Kraške poplave / redne poplave onemogočajo poselitev najnižjih delov polja.",
           "• Kraške poplave onemogočajo poselitev celega polja …"],
          dodatno=POJ2,
          slika="Slika 15 (barvna priloga): risba kraškega polja z vijugasto reko po ravnem dnu; naselje stoji na robu "
                "polja ob vznožju pobočja."),
        Q(POK, 2, "Pojasnite trditev: Kraška polja so najhladnejša naseljena območja v Sloveniji, čeprav niso na zgornji "
                  "meji poselitve.",
          ["(2) ena od:", "• Zaradi temperaturne inverzije / temperaturnega obrata so višje lege toplejše.",
           "• Na kraških poljih se nabira hladen zrak, višje lege pa so toplejše.",
           "• Kraška polja so vbočene uravnave, zato je na njih pogost temperaturni obrat / toplotni obrat.",
           "• Hladen zrak se ponoči uleže na dno kraških polj, zato se pojavi temperaturni obrat / inverzija …"],
          dodatno=POJ2),
    ]),
]

RAZ2 = {
    1: "Venezuela je največja izvoznica nafte v Južni Ameriki (DA), Evropa dobi največ plina iz Sibirije (DA). "
       "Japonska fosilna goriva uvaža, ne izvaža (NE).",
    2: "Prvi vir je veter (vetrne elektrarne, Danska). Drugi je biomasa (les), ki je bila do industrijske revolucije "
       "glavni vir energije; pri gorenju sprošča CO₂.",
    3: "Izvoz rud prinaša kapital za razvoj, delovna mesta in infrastrukturo. Ker je država odvisna od enega vira, jo "
       "prizadenejo nihanja cen, zaloge pa se izčrpajo.",
    4: "Leta 2008 je izbruhnila svetovna finančna in gospodarska kriza, zato je industrija upadla. Po letu 2013 je "
       "rast omogočil predvsem dotok finančnega kapitala (naložbe).",
    5: "Težko industrijo z dimniki so zamenjale čiste dejavnosti in zelenice, zato sta zrak in reka čistejša. Sodobne "
       "dejavnosti potrebujejo manj, a bolj izobraženih delavcev, zato je delavsko prebivalstvo redkejše.",
    6: "Območje, ki ga reka odmaka, je porečje. Reka z vsemi pritoki je rečni sistem (rečje).",
    7: "Razvodnica med Savo in Dravo poteka po vzpetinah (Karavanke, Pohorje, Slovenske gorice) in ne seka nobene reke.",
    8: "Pretok se meri v m³/s. Majhna reka z zimskim viškom in poletnim minimumom je sredozemska reka ob morju (A). "
       "Velika reka z viškom maja–junija, ko se tali sneg v Alpah, je Mura (D).",
    9: "Skalna voda je v prepustnih apnencih: onesnažila hitro pronicajo skozi razpoke, voda pa se ne prečisti kot v "
       "produ, zato je ranljiva.",
    10: "Tržaški zaliv je plitev in zaprt, tokovi so šibki, zato se voda počasi menjava. Ob obali je veliko ljudi, "
        "pristanišč in turizma ter kmetijstvo z gnojili, kar obremenjuje morje (cvetenje morja).",
    11: "Priseljenci so po letu 2000 povečali število prebivalcev in delež mladih ter aktivnih, rodnost se je dvignila, "
        "narodnostna in verska sestava pa sta bolj pestri.",
    12: "Sektor C (39,4 %) je sekundarni, v njem je največ zaposlenih v industriji. Njegov delež od leta 2003 upada.",
    13: "Priseljevanje (pozitiven migracijski saldo) je pospešilo razvoj kotline (C), prebivalstvo pa je etnično bolj "
        "pestro kot v okolici (E). Število prebivalcev raste, povprečna starost je okoli 40 let.",
    14: "Po vojni je bil baby boom: več rojstev zaradi optimizma in manjše umrljivosti. Po letu 1990 so se mladi zaradi "
        "študija, stanovanj in načrtovanja družine odločali za manj otrok in pozneje.",
    15: "Pomurska ravnina ima več delovnih mest, zato je tam več mladih in aktivnih – slika 7. Goričko se prazni in "
        "stara (slika 6).",
    16: "Ledeniška dolina A zahodno od Triglava je Trenta (zgornja Soška dolina), planota B nad Bohinjem je Pokljuka.",
    17: "Ostre vrhove so v pleistocenu izoblikovali ledeniki z ledeniško erozijo.",
    18: "Na prisojnih pobočjih so planine s pašništvom (B), reke imajo snežno-dežni režim (C). Apnenci so se odložili v "
        "mezozojskem morju (Tetida), ne v Panonskem, smučišča pa so (Krvavec, Velika planina).",
    19: "V Karavankah so poleg apnenca tudi paleozojske, manj odporne in neprepustne kamnine (A), ki hitreje "
        "preperevajo. Zato so tam nižji, položnejši deli in gostejša rečna mreža.",
    20: "Na Veliki planini je gozda manj, travnikov pa več. Brez gozda je več erozije in hitrejši odtok vode, gozdne "
        "živali pa izgubljajo življenjski prostor.",
    21: "Na Krasu prevladuje korozija (raztapljanje apnenca). Voda ponika v podzemlje, zato je na površju malo rek.",
    22: "Od Logatca do Babnega polja se razteza Notranjsko podolje, Gorjanci nimajo dinarske slemenitve. Pivka ima "
        "razvodnico in Postojnsko jamo.",
    23: "Kočevsko je najbolj gozdnata pokrajina Slovenije, z dolgo gozdarsko tradicijo in znanjem, umestitev sedeža "
        "pa podpira tudi policentrični razvoj.",
    24: "Dno kraških polj redno poplavlja, zato so naselja na robovih polj, na višjem in suhem svetu.",
    25: "Kraška polja so zaprte kotanje: ponoči se hladen zrak steka na dno in tam ostane (temperaturni obrat), zato je "
        "dno hladnejše od višjih leg.",
}
