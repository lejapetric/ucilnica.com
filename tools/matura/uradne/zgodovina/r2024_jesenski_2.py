# Zgodovina, jesenski rok 2024, 2. izpitni dan (M242-511-2-1, M242-511-2-2, navodila M242-511-2-3)
LETO = 2024
ROK = "jesenski"
IZVEDBA = 2
DATUM = "30. avgust 2024"
RIC = {
    "pola1": "https://www.ric.si/mma/M242-511-2-1.pdf/2025040611045150/?m=1743930291",
    "pola2": "https://www.ric.si/mma/M242-511-2-2.pdf/2025040611045050/?m=1743930290",
    "ocenjevanje": "https://www.ric.si/mma/M242-511-2-3.pdf/2025040611045108/?m=1743930291",
}

STIRI = "Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka."
SEST = "Za šest pravilnih rešitev 3 točke, za pet ali štiri 2 točki, za tri ali dve 1 točka."

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 1: Obča zgodovina
# ---------------------------------------------------------------------------------------------------------------
POLA1 = [
    R("Različni modeli vladanja", [
        Q(SREDNJI, 2, """Selitveni val številnih ljudstev, med 4. in 7. stoletjem, označujemo z izrazom veliko preseljevanje ljudstev. Pri reševanju si pomagajte s sliko 4 v barvni prilogi.

1.1. Navedite, kje je bila pradomovina germanskih ljudstev do 1. stoletja pred Kristusom.
1.2. Pojasnite dva vzroka za selitev ljudstev.""",
          ["(1) 1.1 – (južna) Skandinavija / Norveška in Švedska",
           "(1) 1.2 – dva od: prenaseljenost in pomanjkanje obdelovalne zemlje; požigalništvo; medplemenski spori in vojne; "
           "privlačnost bogatejših dežel; razdeljenost rimskega imperija; pritisk Hunov / Avarov z vzhoda"],
          slika="Slika 4 (barvna priloga): selitev ljudstev in propad zahodnega dela rimske države."),
        Q(SREDNJI, 2, """Germani so bili etnična jezikovna skupnost, sestavljena iz več kot 300 ljudstev. Pri reševanju si pomagajte s sliko 4 v barvni prilogi.

2.1. Navedite pet germanskih ljudstev, ki so se selila na območje nekdanjega rimskega imperija.
2.2. Kaj so v zameno za služenje v rimski vojski pridobili federati?""",
          ["(1) 2.1 – pet od: Vzhodni Goti; Zahodni Goti; Vandali; Bavarci; Burgundi; Langobardi; Alemani; Franki",
           "(1) 2.2 – ena od: denar; hrano; zemljo"]),
        Q(SREDNJI, 1, "Leta 395 se je Rimsko cesarstvo razdelilo na dva dela, na Zahodno in Vzhodno rimsko cesarstvo.\n\n"
                      "Katero ime se je skozi zgodovino uveljavilo za Vzhodno rimsko cesarstvo?",
          ["(1) Bizantinsko cesarstvo / Bizanc"]),
        Q(SREDNJI, 2, """Ob koncu 5. stoletja so se med vsemi germanskimi ljudstvi najbolj povzpeli Franki.

Povežite imena frankovskih vladarjev z njihovo vlogo tako, da na črto v levem stolpcu vpišete ustrezno črko iz desnega stolpca: A Karel Martel · B Klodvik · C Karel Veliki · D Pipin Mali

______ odstavil zadnjega merovinškega kralja
______ od papeža prejel naziv cesarja
______ zedinil Franke
______ premagal Arabce v bitki pri Poitiersu""",
          ["(2) D; C; B; A"],
          dodatno=STIRI),
        Q(SREDNJI, 4, """Po razpadu Rimskega cesarstva sta se oblikovali dve močni državi. Pri reševanju si pomagajte z besediloma ter s slikama 5 in 6 v barvni prilogi.

Toda Justinijan se ni zadovoljil samo s širjenjem krščanske vere navzven, hotel je verski nauk tudi znotraj utrditi /…/. Skliceval je cerkvene sinode, vodil posvetovanja s škofi in teologi, razlagal dogme in verske skrivnosti, sestavljal molitvene obrazce, izdajal liturgične predpise. Iz tega se je razvila posebna oblika prepletanja cerkvene in posvetne oblasti.

Tam ga je svojeročno okronal sam častitljivi in blagoslov podeljujoči predstojnik (Leon III.) z dragoceno krono. Takrat so vsi verni in zvesti Rimljani, poznavajoč varstvo in ljubezen, ki ju je Karel namenjal rimski cerkvi in njenemu zastopniku, gromko in v en glas vzkliknili po božjem ukazu in navdihu svetega Petra, nebeškega ključarja: »Življenje in zmago Karlu, najpobožnejšemu avgustu, od Boga kronanemu velikemu in miroljubnemu cesarju!«

Obkrožite črko pred izbranim vladarjem: A JUSTINIJAN I. · B KAREL VELIKI

5.1. Navedite, v katerem mestu je imel dvorni sedež.
5.2. Pojasnite, kako je poskušal pravno poenotiti državo.
5.3. Naštejte tri takratna ozemlja/države, kamor je širil svojo državo.
5.4. Pojasnite, kakšen odnos je imel do krščanstva.""",
          ["(1) 5.1 – A: Konstantinopel; B: Aachen",
           "(1) 5.2 – A: s kodifikacijo rimskega prava / zbirko Corpus iuris civilis; B: z enotnimi zakonskimi predpisi / "
           "kapitularijami",
           "(1) 5.3 – A, tri od: vzhodnogotska država; zahodnogotska država; vandalska država …; B, tri od: Saška; Bavarska; "
           "Septimanija; Gaskonija; Akvitanija; vojvodini Spoleto in Benevento; kraljestvo Italija; Karantanija …",
           "(1) 5.4 – A, dve od: skliceval je cerkvene sinode; patriarhi so ga imeli za branilca vere; izbiral je patriarha; "
           "razglašal je cerkvene odloke; imel je tudi cerkveno oblast …; B, dve od: papež ga je okronal za cesarja; bil je "
           "zaščitnik papeške države; uveljavil je enotno krščansko identiteto; poenotil bogoslužje in gradil cerkve; "
           "izpeljal verske reforme; skliceval sinode; postavljal škofe; širil krščanstvo …"],
          slika="Slika 5 (barvna priloga): Evropa v času Karla Velikega. Slika 6 (barvna priloga): germanske države in "
                "Justinijanov poskus obnove rimske države (6. stoletje)."),
        Q(SREDNJI, 3, "V visokem srednjem veku se je vzpostavila nova oblika vladavine, stanovska monarhija.\n\nObkrožite "
                      "črke pred tremi pravilnimi trditvami o stanovskih monarhijah.",
          ["(1) A", "(1) C", "(1) F"],
          izbire=["Srednjeveška družba je bila »družba verujočih«.",
                  "Na čelu stanovske države je bila duhovščina.",
                  "Otona I. je papež okronal za cesarja Svetega rimskega cesarstva.",
                  "V španskih krščanskih kraljestvih je imel ob kralju pomembno vlogo veliki svet.",
                  "Obdobje interregnuma v Svetem rimskem cesarstvu se je končalo s Henrikom V.",
                  "Vladarju sta v stanovski monarhiji sledila stan duhovščine in stan plemstva."]),
        Q(SREDNJI, 2, """V 11. stoletju je prišlo do investiturnega boja, saj se je moč papežev vedno bolj krepila. Papež Gregor VII. je leta 1075 določil 27 točk, ki govorijo o privilegijih papeštva:

1. Rimsko cerkev je ustanovil Gospod sam.
2. Samo rimski škof se sme imenovati vesoljni škof.
3. Samo on sme škofe odstavljati ali jih spet sprejemati v cerkveno skupnost. /…/
8. Samo on lahko uporablja cesarske insignije.
12. Njemu je dovoljeno odstavljati cesarje.

7.1. Pojasnite, za kaj si je prizadeval Gregor VII. v odnosu do Cerkve.
7.2. S katerim sporazumom so uredili odnose med Cerkvijo in državo po investiturnem boju?""",
          ["(1) 7.1 – dve od: osvoboditi Cerkev izpod posvetne oblasti; samo papež postavlja škofe; samo papež postavlja "
           "(odstavlja) vladarje; samo papež sme uporabljati cesarske insignije …",
           "(1) 7.2 – wormski konkordat"]),
        Q(SREDNJI, 2, """Z začetkom novega veka so se mnoge stanovske monarhije preoblikovale v absolutne monarhije.

8.1. Navedite, katera je bila prva država z absolutističnim vladarjem.
8.2. Pojasnite, s pomočjo koga so vladarji uveljavili absolutistično oblast.""",
          ["(1) 8.1 – Španija",
           "(1) 8.2 – ena od: s plačanim centraliziranim uradništvom; s pomočjo Cerkve; z najemniško vojsko …"]),
        Q(SREDNJI, 3, """Francija se je v 16. stoletju razvila v absolutno monarhijo s centralistično ureditvijo.

Država, ki jo je zapustil Ludvik XIV., je bila do vratu v dolgovih; regentstvu se jih je z novim pravnim sistemom posrečilo prepoloviti, vendar pa se zaradi stroškov, ki sta jih povzročila vojna za avstrijsko nasledstvo in ekstravagantno življenje na dvoru, iz njih nikakor niso mogli izkopati. Država je sicer poskušala vpeljati nove davke, vendar so jih pri tem vedno minirali parlament in lokalni stanovi. /…/

9.1. Navedite ime palače, ki je postala simbol francoskega absolutizma.
9.2. Pojasnite, zakaj so Ludvika XIV. imenovali Sončni kralj.
9.3. Opišite, zakaj je bila Francija ob koncu vladanja Ludvika XIV. »do vratu v dolgovih«.""",
          ["(1) 9.1 – Versailles",
           "(1) 9.2 – ena od: Sonce je izbral za simbol svoje moči – tako kot Sonce osvetljuje zvezde, naj bi on podanike; v "
           "baletu je nosil masko Sonca. …",
           "(1) 9.3 – dve od: vojne; razkošno življenje na dvoru; gradnja Versaillesa; vzdrževanje najemniške vojske …"]),
        Q(SREDNJI, 3, """V 18. stoletju se je v Evropi pojavilo novo filozofsko-kulturno gibanje, razsvetljenstvo.

Pruski kralj Friderik II. je že v mladosti izpostavil, da je napačno prepričanje »večine vladarjev, da so njihovi podložniki le vladarjevo orodje in služabniki njihovih nebrzdanih strasti /…/. Če bi se knezi lahko rešili teh zmot, če bi hoteli razmisliti o namenu svojega vladanja, bi spoznali, da sta njihov položaj /…/ in njihova vlada orodje ljudstva.«

10.1. Naštejte tri naravne pravice posameznika.
10.2. Kako imenujemo obliko vladavine, ki se je pojavila pod vplivom razsvetljenstva?
10.3. Pojasnite, kakšna je bila razlika med absolutizmom in novo obliko vladavine v odnosu do podložnikov.""",
          ["(1) 10.1 – tri od: življenje; svoboda; enakost; zasebna lastnina; svoboda mišljenja; svoboda veroizpovedi …",
           "(1) 10.2 – razsvetljeni absolutizem",
           "(1) 10.3 – ena od: V absolutizmu so podložnike močno bremenili s tlako in dajatvami, v razsvetljenem "
           "absolutizmu so tlako omejevali in začeli odpravljati podložništvo. …"]),
    ]),
    R("Etnične, družbene in gospodarske spremembe", [
        Q(SREDNJI, 3, "Po propadu Zahodnega rimskega cesarstva se je postopoma razvil nov družbenogospodarski sistem – "
                      "fevdalizem.\n\nObkrožite črke pred tremi pravilnimi trditvami o fevdalizmu.",
          ["(1) B", "(1) D", "(1) E"],
          izbire=["Tlaka je bila delo, ki so ga sužnji opravljali na srenjski zemlji.",
                  "Senior je bila oseba, ki je del svoje zemlje podelila kot plačilo za vojaško službo/zasluge.",
                  "Vse dajatve so bile zapisane v katastrih.",
                  "Vazal je bila oseba, ki je prejela fevd.",
                  "Zemljiško gospostvo je bilo razdeljeno na dominikalno, rustikalno in srenjsko zemljo.",
                  "V kmetijstvu se je namesto pluga uveljavila uporaba rala."]),
        Q(SREDNJI, 2, """S povečanjem gostote prebivalstva v zgodnjem srednjem veku se je povečala potreba po kolonizaciji.

V 12. stoletju začeto naseljevanje nemškega prebivalstva na tujih, predvsem slovanskih področjih, se je nadaljevalo skozi tri stoletja. /…/ Sledila je kolonizacija Šlezije; do leta 1350 je nastalo tu blizu 1500 novih naselbin, v katerih je živelo približno 150.000 do 180.000 priseljencev iz raznih pokrajin stare Nemčije.

12.1. Navedite, katero obliko kolonizacije opisuje besedilo glede na izvor kolonistov.
12.2. Pojasnite, zakaj je bila kolonizacija v interesu zemljiškega gospoda.""",
          ["(1) 12.1 – zunanjo kolonizacijo",
           "(1) 12.2 – ena od: Gospod je dobil nove posesti in nove dajatve / dohodke; vrednost fevda se je povečala. …"]),
        Q(SREDNJI, 1, "Ob lakotah je evropsko prebivalstvo v 14. stoletju ogrožala bolezen, ki se je v Evropo razširila iz "
                      "Azije.\n\nKako imenujemo bolezen, znano kot »črna smrt«?",
          ["(1) kuga"],
          slika="Slika 1: »Dr. Kljun« (zdravnik v času kuge)."),
        Q(SREDNJI, 2, """Srednjeveška mesta so bila upravna, vojaška in cerkvena središča, njihovi prebivalci so se ukvarjali s trgovino in obrtjo. Pri reševanju si pomagajte s sliko 7 v barvni prilogi.

14.1. Navedite tri mesta, ki so spadala v sredozemsko trgovsko območje.
14.2. Pojasnite, kako so cehi omejevali konkurenco.""",
          ["(1) 14.1 – tri od: Benetke; Genova; Milano; Pisa; Lucca; Firence …",
           "(1) 14.2 – dve od: določali so cene in količino izdelkov; povezovali obrtnike iste stroke; določali število "
           "pomočnikov in vajencev; skupaj so nabavljali surovine …"],
          slika="Slika 7 (barvna priloga): trgovina v Evropi in Sredozemlju."),
        Q(SREDNJI, 2, """V obdobju zgodnjega kapitalizma so dobiček iz trgovine vlagali v proizvodnjo.

15.1. Navedite prvi obliki zgodnje kapitalistične proizvodnje.
15.2. Pojasnite, katere družbene spremembe je prinesel gospodarski razvoj.""",
          ["(1) 15.1 – založništvo in manufaktura",
           "(1) 15.2 – ena od: prevlada denarnega gospodarstva; rast finančne moči meščanstva; nova gospodarska središča; "
           "nekateri meščani so se po premoženju in načinu življenja približali plemičem …"],
          slika="Slika 2: slikovno gradivo k nalogi."),
        Q(SREDNJI, 2, """Na severu Apeninskega polotoka se je v 14. stoletju močno okrepilo meščanstvo, zaradi česar sta se ravno na tem območju najprej pojavila humanizem in renesansa.

Povežite imena umetnikov in mislecev z njihovimi deli tako, da na črto v levem stolpcu vpišete ustrezno črko iz desnega stolpca: A Leonardo da Vinci · B Niccolo Machiavelli · C Rafael · D Thomas More

______ Vladar
______ Utopija
______ Zadnja večerja
______ Atenska šola""",
          ["(2) B; D; A; C"],
          dodatno=STIRI),
        Q(SREDNJI, 2, """Znanje Evropejcev o svetu je bilo v srednjem veku pomanjkljivo. Menili so, da je svet ravna plošča. Pri reševanju si pomagajte s sliko 8 v barvni prilogi.

17.1. Navedite, katere dele sveta so Evropejci poznali pred velikimi geografskimi odkritji.
17.2. Pojasnite, zakaj so evropski vladarji denarno podprli raziskovalno plovbo.""",
          ["(1) 17.1 – tri od: Evropa; severna Afrika; del vzhodne Afrike; Indija; del jugovzhodne Azije; del Kitajske …",
           "(1) 17.2 – ena od: obetali so si dobičkonosno trgovino z bogatimi deželami; širitev vpliva zunaj Evrope; širjenje "
           "krščanstva …"],
          slika="Slika 8 (barvna priloga): Evropejcem znan svet do 15. stoletja."),
        Q(SREDNJI, 1, "Evropejci so v stiku z drugimi deželami spoznali številne tehnične dosežke, ki so jim omogočili "
                      "uspešno odkrivanje novih dežel.\n\nNavedite nove tehnične pripomočke, ki so jim olajšali orientacijo "
                      "na morju.",
          ["(1) dva od: kompas; astrolab; sekstant; kvadrant"],
          slika="Slika 3: tehnični pripomoček."),
        Q(SREDNJI, 3, """Geografska odkritja v 15. stoletju so se najprej začela pri Špancih in Portugalcih. Pri reševanju si pomagajte s sliko 9 v barvni prilogi.

19.1. Navedite dva pomorščaka, ki sta odkrivala svet pod špansko zastavo.
19.2. Naštejte tri rastline, ki so jih pripeljali iz Amerike v Evropo.
19.3. Pojasnite gospodarske posledice geografskih odkritij za evropska mesta v Sredozemlju.""",
          ["(1) 19.1 – dva od: Krištof Kolumb; Ferdinand Magellan; Amerigo Vespucci",
           "(1) 19.2 – tri od: koruza; krompir; kumare; fižol; buče; paprika; tobak; vanilja; kakav …",
           "(1) 19.3 – ena od: Središče trgovine se je preselilo na Atlantik; kopenske poti so izgubile pomen; sredozemski "
           "trgovski velesili (Benetke, Genova) sta izgubili vpliv. …"],
          slika="Slika 9 (barvna priloga): poti raziskovalcev."),
        Q(SREDNJI, 3, """Novoodkrita območja v Ameriki so Evropejci začeli postopoma osvajati v 16. stoletju.

Španski osvajalec Francisco Pizarro je dosegel, da ga je leta 1529 španski kralj Karel V., ki je bil tudi cesar Svetega rimskega cesarstva, imenoval za generalnega kapitana Nove Kastilje, ozemlja na območju današnjega Peruja, ki ga je Pizarro nameraval osvojiti. Po izkrcanju na južnoameriški obali se je prebil do inkovskega tabora na andski planoti in tam s hitrim napadom ujel inkovskega vladarja Atahualpo.

20.1. Navedite dva osvajalca, ki sta raziskovala Novi svet.
20.2. Opišite demografske posledice za staroselsko prebivalstvo.
20.3. Pojasnite, kako so osvajalci nadomestili pomanjkanje staroselske delovne sile.""",
          ["(1) 20.1 – dva od: Pizarro; de Montejo; Cortés",
           "(1) 20.2 – ena od: Staroselci so umirali zaradi evropskih bolezni in težkega dela v rudnikih; njihovo število se "
           "je zmanjšalo; uničene so bile stare civilizacije. …",
           "(1) 20.3 – ena od: Staroselce so nadomestili z afriškimi sužnji / začela se je trgovina s sužnji. …"]),
        Q(SREDNJI, 2, """Kmalu po prvih geografskih odkritjih je nastal spor med Španijo in Portugalsko o novoodkritih ozemljih. Pri reševanju si pomagajte s sliko 9 v barvni prilogi.

Imenovani pooblaščenci kralja in kraljice Kastilje, Leona, Aragona, Sicilije, Granade itd. ter kralja Portugalske in Algarve so izjavili, da obstaja med njihovimi pooblastitelji nekaj nesoglasij o tem, kaj pripada kateri strani od odkritij, opravljenih zanju do današnjega dne, zaradi česar so v korist in prid miru ter za ohranitev dolžne medsebojne ljubezni pooblastili svoje pooblaščence, naj potegnejo čez ocean ravno črto od tečaja do tečaja.

21.1. Kje je bil podpisan sporazum, s katerim sta se državi izognili resnejšim sporom?
21.2. Pojasnite, kako je ta sporazum določal razdelitev interesnih območij med Španijo in Portugalsko.""",
          ["(1) 21.1 – v Tordesillasu",
           "(1) 21.2 – Območja sta si razdelili po 46. poldnevniku: zahodno je pripadlo Španiji, vzhodno Portugalski."]),
        Q(SREDNJI, 2, """Po geografskih odkritjih se je začela razvijati svetovna trgovina.

22.1. Navedite, kje je imela sedež nizozemska vzhodnoindijska družba.
22.2. Pojasnite, zakaj so začele nastajati posamezne kolonialne družbe.""",
          ["(1) 22.1 – Amsterdam",
           "(1) 22.2 – Želeli so prevzeti (portugalski) monopol v trgovini z Azijo."]),
        Q(SREDNJI, 5, """V 16. in 17. stoletju je katoliška cerkev doživela veliko pretresov, ki so vplivali na politično in družbeno podobo Evrope. Pri reševanju si pomagajte z besediloma ter s slikama 10 in 11 v barvni prilogi.

Teze Martina Lutra
36. Vsak kristjan, ki občuti resnično kesanje, prejme popolno odpuščanje od kazni in krivde tudi brez nakupa odpustkov.
37. Vsak kristjan, bodi živ ali mrtev, je brez odpustkov po božji milosti deležen vseh dobrot Cerkve in Kristusa.
43. Prav tako jih je treba poučiti, da tisti, ki daje ubogim in pomaga potrebnim, stori bolje, kakor če bi si kupil odpustek, kajti
44. z onim bo človek boljši, s tem pa samo brez kazni.

Tridentinski koncil
6. Martin Luter in drugi reformatorji so zavrgli nauk o odpustkih, češ da je to trgovanje. Tej zlorabi se je uprl tudi koncil; vendar poudarja, da Cerkev ima oblast podeljevati odpustke časnih kazni za določena predpisana dobra dela, kar pride posebej do izraza v postu in ob svetem letu.
7. Reformacija je zavrgla nauk o vicah. Koncil je potrdil verovanje, da so vice prostor, kjer se duše pokojnih po smrti očiščujejo, da bodo lahko čiste prišle v nebeško veselje.

Obkrožite črko pred izbranim verskim gibanjem: A REFORMACIJA · B PROTIREFORMACIJA

V krajšem esejskem razmišljanju zapišite, kaj predstavlja izbrano gibanje; navedite glavne vzroke za začetek gibanja; naštejte današnje države, v katerih je katoliška cerkev v času tega gibanja ohranila svoj primat; pojasnite, kakšen je bil odnos gibanja do odpustkov; opišite, zakaj so nekateri evropski vladarji podprli to gibanje.""",
          ["(1) kaj predstavlja – A: gibanje za prenovo katoliške cerkve; B: gibanje za katoliško obnovo in versko enotnost",
           "(1) vzroki – A, ena od: nepotizem; odpustki; simonija (prodaja cerkvenih služb); nemoralno življenje "
           "duhovščine …; B, ena od: določitev pravic in dolžnosti papeštva; ureditev cerkvene hierarhije; okrepitev "
           "katoliške vere; zatreti reformacijo …",
           "(1) države – dve od: Španija; Portugalska; Italija; Avstrija; (B) Poljska",
           "(1) odpustki – A: zavzemala se je za odpravo odpustkov, kesanje je edina pot do odpuščanja; B: prepovedali so "
           "trgovanje z odpustki / s tridentinskim koncilom odpravili odpustke za denar",
           "(1) podpora vladarjev – A, ena od: priložnost za nadvlado nad Cerkvijo; znebiti se močne Cerkve; omejiti njeno "
           "ekonomsko moč …; B, ena od: utrditi svojo oblast; z verskimi vojnami se znebiti nasprotnikov …"],
          slika="Slika 10 (barvna priloga): zemljevid reformacije. Slika 11 (barvna priloga): verske vojne."),
        Q(SREDNJI, 3, """V času protireformacije je prišlo do hudih verskih spopadov.

Protestantski pastor Johann Daniel Minck iz Großbiberaua je leta 1634 zapisal:
»To leto je bilo prav nevarno ter za vse evangeličane žalostno in nadvse poniževalno. Cesarski so prišli v našo deželo, ropali in pustošili, da za njimi ni ostalo ne goveda ne konj ne svinj ne perutnine ne ničesar podobnega ne v mestih ne v vaseh.

24.1. Kako imenujemo vojno, ki je v Svetem rimskem cesarstvu nemške narodnosti divjala v letih 1618–1648?
24.2. Navedite posledice te vojne.
24.3. Pojasnite, zakaj so v Franciji prav tako divjale verske vojne.""",
          ["(1) 24.1 – tridesetletna vojna",
           "(1) 24.2 – ena od: milijoni žrtev; prizadeti vsi sloji; uničena mesta; opustošene pokrajine …",
           "(1) 24.3 – ena od: Spopadli so se hugenoti in katoliki – boj za vero in oblast; hugenoti so zahtevali versko "
           "svobodo. …"]),
        Q(SREDNJI, 3, """Na črto pred dogodkom vpišite ustrezno letnico: 843, 962, 1273, 1492, 1531, 1555.

______ konec medvladja ali interregnuma
______ verdunska pogodba
______ prva borzna hiša v Antwerpnu
______ augsburški verski mir
______ kronanje Otona I. za cesarja Svetega rimskega cesarstva
______ konec rekonkviste""",
          ["(3) 1273; 843; 1531; 1555; 962; 1492"],
          dodatno=SEST),
    ]),
]

RAZ1 = {
    1: "Germani so izvirali iz južne Skandinavije. Selili so se zaradi prenaseljenosti, privlačnosti rimskega imperija in "
       "pritiska Hunov.",
    2: "Na rimsko ozemlje so se selili npr. Goti, Vandali, Langobardi, Franki in Burgundi. Federati so za službo dobili "
       "zemljo, denar ali hrano.",
    3: "Vzhodno rimsko cesarstvo imenujemo Bizanc (Bizantinsko cesarstvo).",
    4: "Pipin Mali je odstavil zadnjega Merovinga (D), Karel Veliki postal cesar (C), Klodvik zedinil Franke (B), Karel "
       "Martel zmagal pri Poitiersu (A).",
    5: "Primer za Karla Velikega: dvor v Aachnu, poenotil je pravo s kapitularijami, osvojil Saško, Bavarsko in "
       "Langobardsko kraljestvo, papež pa ga je leta 800 okronal; širil in poenotil je krščanstvo. Za Justinijana: "
       "Konstantinopel, Corpus iuris civilis, osvojitev vandalske in vzhodnogotske države, cezaropapizem.",
    6: "Pravilne so A, C in F. Na čelu stanovske države je bil vladar, v Španiji so imeli kortese, interregnum pa se je "
       "končal z Rudolfom Habsburškim.",
    7: "Gregor VII. je hotel osvoboditi Cerkev izpod posvetne oblasti in samo papežu pridržati imenovanje škofov. Spor je "
       "končal wormski konkordat (1122).",
    8: "Prva absolutna monarhija je bila Španija. Vladarji so se opirali na plačano uradništvo, najemniško vojsko in "
       "Cerkev.",
    9: "Simbol absolutizma je Versailles. Ludvik XIV. si je za simbol izbral Sonce, okoli katerega vse kroži. Francijo so "
       "izčrpale vojne, razkošje dvora in gradnja Versaillesa.",
    10: "Naravne pravice so življenje, svoboda, enakost in lastnina. Razsvetljeni absolutizem je podložnikom olajšal "
        "bremena in začel odpravljati podložništvo.",
    11: "Pravilne so B, D in E. Tlako so opravljali podložniki na dominikalni zemlji, dajatve so bile zapisane v urbarjih, "
        "ralo pa je nadomestil plug.",
    12: "Besedilo opisuje zunanjo kolonizacijo, ki je gospodom prinesla nove posesti in dajatve.",
    13: "»Črna smrt« je kuga.",
    14: "V sredozemskem območju so bile npr. Benetke, Genova in Pisa. Cehi so določali cene, količine in število "
        "pomočnikov.",
    15: "Prvi obliki zgodnjega kapitalizma sta založništvo in manufaktura. Okrepilo se je meščanstvo, ki se je po bogastvu "
        "približalo plemstvu.",
    16: "Vladar – Machiavelli (B), Utopija – More (D), Zadnja večerja – Leonardo (A), Atenska šola – Rafael (C).",
    17: "Evropejci so poznali Evropo, severno Afriko in dele Azije. Vladarji so pričakovali dobiček iz trgovine, nova "
        "ozemlja in širjenje krščanstva.",
    18: "Orientacijo so olajšali kompas, astrolab, sekstant in kvadrant.",
    19: "Pod špansko zastavo sta plula Kolumb in Magellan. Iz Amerike so prinesli koruzo, krompir in fižol. Trgovina se je "
        "preselila na Atlantik, sredozemska mesta so nazadovala.",
    20: "Novi svet so osvajali Cortés in Pizarro. Staroselce so pokosile evropske bolezni in prisilno delo, zato so jih "
        "nadomestili z afriškimi sužnji.",
    21: "Sporazum je bil podpisan v Tordesillasu (1494); meja po poldnevniku je zahod dodelila Španiji, vzhod Portugalski.",
    22: "Nizozemska vzhodnoindijska družba je imela sedež v Amsterdamu; družbe so nastale, da bi prevzele portugalski "
        "monopol.",
    23: "Primer za reformacijo: bila je gibanje za prenovo Cerkve, vzroki so bili odpustki, simonija in nemoralnost "
        "duhovščine. Katoliška Cerkev je obdržala primat v Španiji, Italiji, na Portugalskem in v Avstriji. Luther je "
        "odpustke zavrnil, kesanje je edina pot do odpuščanja. Knezi so jo podprli, da bi se znebili moči Cerkve in "
        "prevzeli njeno premoženje. Protireformacija: katoliška obnova (tridentinski koncil), prepoved trgovanja z "
        "odpustki, vladarji so z njo utrjevali oblast.",
    24: "Vojna 1618–1648 je tridesetletna vojna, ki je zahtevala milijone žrtev in opustošila Nemčijo. V Franciji so se "
        "spopadli hugenoti in katoliki.",
    25: "Konec interregnuma 1273, verdunska pogodba 843, borza v Antwerpnu 1531, augsburški mir 1555, Oton I. 962, konec "
        "rekonkviste 1492.",
}

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 2: Narodna zgodovina
# ---------------------------------------------------------------------------------------------------------------
POLA2 = [
    R("Slovensko nacionalno preoblikovanje", [
        Q(SREDNJI, 2, """Začetek narodnega gibanja na Slovenskem je povezan z željo po oblikovanju enotnega slovenskega jezika.

Klic avtorja nemško pisane in leta 1768 v Ljubljani izdane Kraynske grammatike /…/, ki je ogorčeno zavračal tujce in izobražene sorodnjake, ker da zaničujejo kranjski jezik, in slovensko govoreče sodeželane pozival, naj se ga ne sramujejo, je bil zato dvakrat prevratniško dejanje: na eni strani je spodbujal k večji samozavesti pri uporabi slovenščine, na drugi pa v jeziku odkrival vez, ki je slovensko govoreče Kranjce družila v posebno, od nemško govorečih kranjskih prebivalcev različno jezikovno enoto.

1.1. Kdo je avtor Kraynske grammatike/Kranjske gramatike?
1.2. Opišite, do kakšnega spoznanja je prišel avtor glede uporabe slovenskega jezika.""",
          ["(1) 1.1 – Marko Pohlin",
           "(1) 1.2 – ena od: Jezik je povezovalni element, ki slovensko govoreče Kranjce povezuje v posebno skupino. / "
           "Slovenščina naj postane literarni jezik. / Slovenci naj se jezika ne sramujejo. …"]),
        Q(XIX, 3, """Potreba po enotnem črkopisu je pripeljala do abecedne vojne.

»Zdaj pa o neki Dajnkovi ukani. Obiskal je vse župnike mariborskega okrožja ter si od vsakega dal napisati potrdilo, da si vsi močno žele uvedbe njegovih črk. S temi je vložil svojo Reforming Bill pri graškem guberniju in dosegel, da so se šolske knjige natisnile z njegovimi krevljami. Kljub temu pa se župniki upirajo njih uvedbi.«

2.1. Navedite dva črkopisa, ki sta nastala po načelu, da ima vsak glas svoj znak.
2.2. Zakaj sta črkopisa povečala jezikovno zmedo in povzročila abecedno vojno?
2.3. Pojasnite, kako se je razrešila jezikovna zmeda.""",
          ["(1) 2.1 – dajnčica in metelčica (za obe navedbi 1 točka)",
           "(1) 2.2 – ena od: Uvedla sta več novih črk, tudi iz cirilice.",
           "(1) 2.3 – ena od: Oba črkopisa sta bila prepovedana; uveljavila se je gajica, ki je zamenjala bohoričico."]),
        Q(XIX, 3, """Leta 1848 je revolucija zajela tudi slovensko ozemlje. Odzivi Slovencev so bili različni.

Ne le v Ljubljani, kjer so meščani v zahvalo za obljubljeno ustavo /…/ v gledališču priredili ovacije cesarju Ferdinandu I., tudi v manjših mestih in trgih na Slovenskem so bučno proslavili konec absolutizma in začetek ustavne dobe, hkrati pa demonstrirali svojo neomajno zvestobo cesarju in domovini. Toda veselje po svobodi hlepečega meščanstva je že na začetku skalil radikalen nastop nižjih družbenih slojev. /…/ V vseh slovenskih deželah je kmečko prebivalstvo spontano prenehalo izpolnjevati obveznosti do svojih zemljiških gospodov /…/. Tako so ižanski kmetje /…/ razdejali graščino Ig /…/ ter požgali knjige, urbarje in hišno opremo.

3.1. Navedite, kako se je slovensko prebivalstvo odzvalo na vest o revoluciji.
3.2. Kaj so ižanski kmetje skušali doseči s požigom gradu Ig?
3.3. Pojasnite, zakaj zakon o zemljiški odvezi ni izpolnil vseh kmečkih pričakovanj.""",
          ["(1) 3.1 – tri od: gledališke prireditve; slavja na ulicah; kmetje so nehali izpolnjevati obveznosti; požigali so "
           "urbarje in knjige; napadali stanovanja bogatih meščanov, mitnice in gradove; samovoljno sekali gozdove …",
           "(1) 3.2 – ena od: odpravo fevdalizma; zmanjšanje bremen; zemljo; pravico do dobrin, ki jih je imelo plemstvo …",
           "(1) 3.3 – ena od: Kmetje so morali plačati odškodnino, ki je bila zanje veliko breme; zadolževali so se; davke so "
           "morali plačevati v denarju. …"]),
        Q(XIX, 3, "V času revolucije 1848 so Slovenci na Dunaju pripravili prvi slovenski narodni program.\n\nObkrožite "
                  "tri pravilne rešitve, povezane s tem obdobjem na Slovenskem.",
          ["(1) C", "(1) E", "(1) F"],
          izbire=["Program Zedinjena Slovenija je nastal po zaslugi slovenskih študentov v Berlinu in v Pragi.",
                  "Program je bil predstavljen na vseslovanskem kongresu v Beogradu.",
                  "Program je zahteval uvedbo slovenskega jezika v šolah ter ustanovitev univerze.",
                  "Pod vodstvom Frana Miklošiča je bilo organizirano deklaracijsko gibanje.",
                  "Program se je mnogim zdel preveč radikalen, prav tako so mu nasprotovali Nemci na Slovenskem.",
                  "Mladoslovenci so preko taborov poskušali razširiti program Zedinjene Slovenije."]),
        Q(XIX, 1, """Po revoluciji so v Avstrijskem cesarstvu obnovili absolutizem, ki ga imenujemo po takratnem notranjem ministru Alexandru Bachu. Nova vlada je sprejela številne ukrepe.

Čeprav je po eni strani zatirala liberalne politične svoboščine, je po drugi strani na vsak način hotela modernizirati državo. Največjo pozornost je namenjala gospodarstvu, pri tem pa je zavestno sledila liberalni gospodarski politiki. Znižala je carinske stopnje ter odpravila notranjo carinsko mejo med Avstrijo in Ogrsko.

Navedite gospodarske reforme, ki jih je uvedel Bachov absolutizem.""",
          ["(1) dve od: nižje carine; odprava notranje carinske meje; zakon o obrtni svobodi; gradnja železnic; sodoben "
           "denarni sistem …"]),
        Q(XIX, 3, """Spremembe, ki so nastopile po Bachovem absolutizmu, so bile vidne tako v kmetijstvu kot v neagrarnih dejavnostih. Pri reševanju si pomagajte s sliko 5 v barvni prilogi.

6.1. Navedite vodilne neagrarne dejavnosti v drugi polovici 19. stoletja.
6.2. Kako so finančne ustanove na prelomu stoletja pripomogle k razvoju teh dejavnosti?
6.3. Primerjajte, kako je Južna železnica vplivala na mesta, mimo katerih je tekla, in kako na mesta, ki jih je zaobšla.""",
          ["(1) 6.1 – tri od: železarstvo; lesna industrija; tekstilna industrija; rudarstvo / premogovništvo; usnjarstvo; "
           "živilska industrija",
           "(1) 6.2 – ena od: pridobivale so kapital iz drugih delov monarhije; dajale kredite; vlagale v nove obrate; "
           "ustvarjale slovenski kapital proti tujemu; prevzemale lastništvo podjetij …",
           "(1) 6.3 – Mesta ob železnici so se razvijala, mesta, ki jih je zaobšla, pa so stagnirala."],
          slika="Slika 5 (barvna priloga): gospodarstvo na Slovenskem v letih 1850–1918."),
        Q(XIX, 2, """Med razlogi za izseljevanje Slovencev je bila tudi agrarna kriza.

»V avstrijski polovici monarhije je prebivalstvo v letih od 1846 do 1910 naraslo za 57,5 %, število Slovencev pa se je dvignilo le za 18,8 % – najmanj med vsemi narodi Cislajstanije. /…/ Medtem ko so razvitejše dežele zahodnega dela habsburške monarhije po letu 1896 doživljale gospodarsko konjunkturo, je slovensko ozemlje ostalo gospodarsko pasivni, vzdrževani del države.«

7.1. Kateri proces je vplival na počasno demografsko rast prebivalstva na Slovenskem?
7.2. Pojasnite vzroke za ta proces.""",
          ["(1) 7.1 – izseljevanje",
           "(1) 7.2 – dva od: prepočasna industrializacija; agrarna kriza; zadolženost in obubožanje kmetov; konkurenca "
           "cenejšega uvoza; propad podjetij, kmečke obrti in prevozništva; premalo delovnih mest …"]),
        Q(XIX, 4, """V ustavni dobi se je obnovilo politično življenje in središče kulturnega življenja so postale čitalnice, h krepitvi narodne zavesti pa so pripomogli tabori. Pri reševanju si pomagajte s sliko 6 v barvni prilogi ter s slikama 1 in 2.

Obkrožite črko pred izbranim gibanjem: A ČITALNIŠKO GIBANJE · B TABORSKO GIBANJE

8.1. Kdaj in kje je bilo organizirano prvo takšno gibanje na slovenskem ozemlju?
8.2. V katerem delu slovenskega ozemlja je bilo gibanje najmočnejše?
8.3. Opišite namen tega gibanja.
8.4. Pojasnite pomen tega gibanja za razvoj in krepitev slovenskega jezika.""",
          ["(1) 8.1 – A: Trst, 1861; B: Ljutomer, 1868 (za obe navedbi 1 točka)",
           "(1) 8.2 – A: na Primorskem / na robu zahodnega etničnega ozemlja; B: na Spodnjem Štajerskem / na Primorskem / "
           "na robu etničnega ozemlja",
           "(1) 8.3 – A, dve od: kulturne prireditve (besede); žarišče narodne agitacije; razvijanje slovenske besede; "
           "prebujanje narodne zavesti; izobraževanje odraslih …; B, dve od: politična mobilizacija kmetov; zahteva po "
           "Zedinjeni Sloveniji; povezovanje slovenskega prostora; gospodarska in socialna vprašanja …",
           "(1) 8.4 – A, ena od: slovenščina se je uveljavila kot pogovorni jezik ob nemščini; s kulturo se je krepila vloga "
           "slovenščine …; B, ena od: zahtevali so enakopravnost slovenščine v šolah, uradih in javnem življenju …"],
          slika="Slika 1: čitalnica v Novem mestu. Slika 2: tabor na Vižmarjih. Slika 6 (barvna priloga): slovenske "
                "čitalnice, tabori in kulturna društva na začetku ustavne dobe."),
        Q(XIX, 3, """Za prenehanje taborskega gibanja so bila kriva tudi nesoglasja med mladoslovenci in staroslovenci.

Povežite politično usmeritev z njeno značilnostjo tako, da na črto v levem stolpcu vpišete ustrezno črko iz desnega stolpca: A mladoslovenci · B staroslovenci

______ konservativna politika
______ liberalna politika
______ organizirali so tabore
______ skrb za katoliško vero
______ radikalizacija narodne politike
______ nasprotovali so radikalnim zahtevam""",
          ["(3) B; A; A; B; A; B"],
          dodatno=SEST),
        Q(XIX, 3, """Ob koncu 19. stoletja so iz društev nastale prve slovenske politične stranke, ki so imele različen odnos do nacionalnega in jugoslovanskega vprašanja.

Ivan Šušteršič je zapisal:
»Naš državno pravni program je trializem. Zavzemamo se zanj ne le iz narodnih, temveč tudi iz dinastičnih vzrokov; kajti pretežna masa slovenskega ljudstva je cesarju zvesta in stremi za veliko, mogočno monarhijo pod žezlom habsburške dinastije. Združitev jugoslovanskih pokrajin v tretje državnopravno telo v okviru monarhije je dinastična potreba, ker s tem potom ustvari uspešna protiutež zoper tri najnevarnejše sovražnike dinastije: proti madžarskemu šovinizmu, proti srbski in laški iredenti. /…/.«

10.1. Katera slovenska politična stranka je v začetku 20. stoletja zagovarjala nujnost preoblikovanja habsburške monarhije v trialistično politično tvorbo?
10.2. Pojasnite, zakaj so se zavzemali za preoblikovanje države v trialistično.
10.3. Navedite tri enote, ki bi bile del monarhije po trialističnem konceptu.""",
          ["(1) 10.1 – Slovenska ljudska stranka (Katoliška narodna stranka)",
           "(1) 10.2 – ena od: iz dinastičnih vzrokov; povezovanje z drugimi narodi v monarhiji; protiutež madžarskemu "
           "šovinizmu ter srbski in italijanski iredenti …",
           "(1) 10.3 – Avstrija, Ogrska in južnoslovanska (»jugoslovanska«) enota"]),
        Q(XIX, 1, "Največja želja po združitvi vseh južnih Slovanov se je pojavila v Jugoslovanski socialdemokratski "
                  "stranki, katere član je bil med drugimi tudi Ivan Cankar.\n\nPojasnite njegovo stališče do združitve z "
                  "južnimi Slovani.",
          ["(1) ena od: Zavračal je kulturno in jezikovno stapljanje; zagovarjal je politično združitev južnih Slovanov v "
           "(federativno) republiko zunaj Avstro-Ogrske; ločil je politično vprašanje od kulturnega. …"]),
    ]),
    R("Razvoj slovenskega naroda v 20. stoletju", [
        Q(XX, 2, """Po smrti avstrijskega cesarja Franca Jožefa je njegov naslednik Karel I. znova sklical državni zbor. Člani Jugoslovanskega kluba so tako konec maja 1917 predstavili program Majniška deklaracija.

Ker se je cesar Karel I. dejansko odpovedal načrtu, da bi s takojšnjim ustavnim priznanjem enakopravnosti narodov omogočil sklenitev sporazumnega miru, se je Jugoslovanski klub konec julija odločil za opozicijo proti vsaki vladi, ki ne bi priznala Majniške deklaracije kot minimalnega programa.

12.1. Kdo so bili člani Jugoslovanskega kluba?
12.2. Pojasnite, kako so se Slovenci odzvali na zavrnitev zahtev s strani dunajskega dvora.""",
          ["(1) 12.1 – slovenski, hrvaški in srbski poslanci v dunajskem državnem zboru",
           "(1) 12.2 – ena od: deklaracijsko gibanje (okoli 200.000 podpisov, ljudski shodi); podpora vseh strank; opozicija "
           "proti vsaki vladi …"]),
        Q(XX, 2, """Jeseni 1917 je potekala odločilna bitka na soški fronti, kjer se je borila avstro-ogrska vojska proti italijanski že od maja 1915.

13.1. Zakaj je 12. bitka znana kot »čudež pri Kobaridu«?
13.2. Pojasnite, zakaj je bilo bojevanje na soški fronti drugačno kot na zahodni fronti.""",
          ["(1) 13.1 – ena od: Nemško-avstro-ogrski vojski je uspel hiter preboj italijanske obrambe; Italijani so se morali "
           "umakniti do Piave; napad je bil veliko presenečenje. …",
           "(1) 13.2 – Bojevanje je potekalo v visokogorju, v težjih razmerah (gorsko bojevanje)."]),
        Q(XX, 5, """Po razpadu Avstro-Ogrske so se njeni južni Slovani povezali s Kraljevino Srbijo in Črno goro v skupno državo. Po številnih težavah se je država kasneje preimenovala v Kraljevino Jugoslavijo. Pri reševanju si pomagajte z besediloma ter s slikama 7 in 8 v barvni prilogi.

/…/ uvedena šestojanuarska diktatura je bila posledica izredno zaostrenih narodnopolitičnih odnosov med srbskimi in hrvaškimi političnimi vodji ter nasprotij med posameznimi razmeroma demokratičnimi strujami v srbskem političnem življenju, ki so pod kraljevim vodstvom odločali o usodi države. Politične stranke in voditelji so bili sprva zmedeni v oceni pomena uvedbe diktature, razpusta parlamenta in političnih strank. Nekateri med njimi /…/ so uvedbo diktature pozdravili kot možnost za ureditev političnega življenja, v katerem so prevladovali nacionalni boji in politična ter finančna korupcija.

Nezadovoljstvo zaradi političnega položaja in poglabljanja gospodarske krize in poslabševanja socialnega položaja je raslo. Vrhunec je bil atentat na kralja Aleksandra oktobra 1934 v Marseillu. /…/ Državo je razjedalo nerešeno nacionalno vprašanje. Najbolj nezadovoljni so bili Hrvatje. Njihovi politiki v državnih organih centralizirane oblasti niso hoteli sodelovati.

Obkrožite črko pred izbrano državo: A KRALJEVINA SHS · B KRALJEVINA JUGOSLAVIJA

V obliki krajšega razmišljanja navedite, katerega leta je bila ustanovljena ta politična tvorba; navedite težave, s katerimi se je država soočala; opišite pooblastila, ki jih je pridobil kralj s sprejetjem ustave; navedite najpomembnejšo znanstveno-izobraževalno ustanovo, ki je nastala v tem obdobju na Slovenskem, in pojasnite upravno delitev države.""",
          ["(1) leto – A: 1918; B: 1929",
           "(1) težave – A, dve od: narodnopolitični boji; spori med Hrvati in Srbi; centralizirana oblast; nerešeno narodno "
           "vprašanje; pogoste volitve; določanje meja; agrarna reforma …; B, dve od: gospodarska kriza; slab socialni "
           "položaj; nasprotja med političnimi strujami; korupcija …",
           "(1) pooblastila kralja – A, dve od: sklic in razpust skupščine; poveljnik vojske; imenovanje višjih uradnikov …; "
           "B, dve od: ustavo je izdal sam; sklic in razpust skupščine; poveljnik vojske; imenovanje sodnikov in uradnikov; "
           "zakoni so veljali le s kraljevo potrditvijo …",
           "(1) ustanova – A: Univerza (v Ljubljani); B: (Slovenska) akademija znanosti in umetnosti",
           "(1) upravna delitev – A: razdeljena je bila na 33 oblasti; B: razdeljena je bila na 9 banovin"],
          slika="Slika 7 (barvna priloga): upravna ureditev v Kraljevini SHS. Slika 8 (barvna priloga): gospodarstvo "
                "Dravske banovine."),
        Q(XX, 2, """Kraljevina Jugoslavija je kljub političnemu centralizmu Slovencem omogočila gospodarski napredek. Pri reševanju si pomagajte s sliko 8 v barvni prilogi.

15.1. Na katerem kmetijskem območju je bilo razvite največ industrije?
15.2. Pojasnite spremembe, zaradi katerih se je slovensko ozemlje spremenilo v območje z razvito infrastrukturo.""",
          ["(1) 15.1 – ena od: nižinsko kmetijsko območje; gričevnato kmetijsko območje",
           "(1) 15.2 – dve od: nove ceste; avtomobilski in tovorni promet; letalske povezave; avtobusne proge; razvita "
           "železnica …"]),
        Q(XX, 2, """Ob starih industrijskih panogah in njihovih obratih so nastala podjetja v novih industrijskih panogah za široko potrošnjo. Pri reševanju si pomagajte s sliko 8 v barvni prilogi.

Povežite industrijsko panogo s krajem, kjer je bil njen obrat, tako da na črto v levem stolpcu vpišete ustrezno črko iz desnega stolpca: A Rogaška Slatina · B Jesenice · C Kočevje · D Prebold

______ kovinska industrija
______ lesna industrija
______ steklarska industrija
______ tekstilna industrija""",
          ["(2) B; C; A; D"],
          dodatno=STIRI),
        Q(XX, 2, """Z razvojem industrije se je spremenila tudi socialna podoba slovenske družbe.

17.1. Delež katerega prebivalstva se je med obema vojnama krepko zmanjšal?
17.2. Pojasnite, zakaj je njegov delež strmo upadel.""",
          ["(1) 17.1 – kmečkega prebivalstva / kmetov",
           "(1) 17.2 – dva od: cenejši pridelki z juga; slaba konkurenčnost; padec cen; zadolževanje; prodaja kmetij; "
           "zaposlovanje v industriji; izseljevanje …"]),
        Q(XX, 2, """Jugoslovanska vlada je zaradi zunanjih pritiskov spomladi 1941 privolila v podpis trojnega pakta.

1. Vojni državni udar v Jugoslaviji je spremenil politično situacijo na Balkanu. Na Jugoslavijo je treba gledati kot na sovražnika, tudi če se kmalu izjasni za lojalnost, in zato jo je treba čim prej razbiti.
2. Moj namen je, da /…/ vskočim v Jugoslavijo z glavno smerjo proti Beogradu in da njeno vojsko uničim, poleg tega pa da skrajni južni del odcepim od ostalega ozemlja in vzamem v svoje roke kot bazo za podaljšanje nemško-italijanske ofenzive proti Grčiji.

18.1. Zakaj je nemško vodstvo štelo jugoslovansko vlado za nezanesljivo?
18.2. Pojasnite, kako se je Hitler odzval na dogajanje v Kraljevini Jugoslaviji.""",
          ["(1) 18.1 – ena od: Po podpisu pakta so izbruhnile demonstracije; v Beogradu je bil izveden vojaški državni udar; "
           "ljudstvo se je uprlo pridružitvi silam osi. …",
           "(1) 18.2 – ena od: Aprila 1941 je napadel Jugoslavijo / bombardiral Beograd. …"]),
        Q(XX, 2, """Nasilna politika različnih okupatorjev je na Slovenskem spodbudila odpor prebivalstva.

19.1. Pojasnite, kako se je prebivalstvo odzvalo na italijansko okupacijo v Ljubljanski pokrajini.
19.2. S katerimi ukrepi je italijanski okupator odgovoril?""",
          ["(1) 19.1 – dva od: pridruževanje odporniškemu gibanju; pozivi k odporu; ilegalni radio Kričač; ilegalni časopisi in "
           "tiskarne; mobilizacijske komisije za odhod v partizane …",
           "(1) 19.2 – dva od: poostren nadzor; policijska ura; bodeča žica okoli Ljubljane; aretacije; ofenzive proti "
           "partizanom; streljanje talcev; požiganje domov; internacije v taborišča …"],
          slika="Slika 3: Radio Kričač."),
        Q(XX, 2, """Na zavezniški konferenci v Teheranu so države protifašistične koalicije razpravljale med drugimi tudi o odporniškem gibanju v Jugoslaviji.

Druga poglavitna točka je vprašanje Jugoslavije in dalmatinskega obrežja. Partizanske sile držijo na Balkanu nič manj kot 21 nemških divizij. Zato je balkansko bojišče vsekakor eno od tistih območij, na katerem lahko zaposlimo sovražnika do skrajnih meja in si olajšamo težke boje, ki jih imamo pred seboj. /…/ Kar je treba narediti, je, da dajemo pomoč partizanom v materialu in opremi ter da organiziramo nekatere akcije komandosov.

20.1. Koga so države protifašistične koalicije podpirale v boju proti okupatorju do leta 1943?
20.2. Pojasnite, kako so se odločili po novembru 1943 pomagati Titovim partizanom.""",
          ["(1) 20.1 – četnike / ostanke jugoslovanske vojske",
           "(1) 20.2 – dve od: z orožjem; z materialom in opremo; s sanitetnim materialom; s pomočjo pri organizaciji napadov; "
           "s skupnimi akcijami in akcijami komandosov …"]),
        Q(XX, 1, "Po koncu 2. svetovne vojne se je Komunistična partija Jugoslavije polastila oblasti in pričela povojno "
                 "obnovo države.\n\nKako so zagotovili povojno obnovo kljub pomanjkanju kapitala?",
          ["(1) ena od: s prostovoljnim delom ljudi / (mladinskimi) delovnimi brigadami; z delom vojnih ujetnikov"],
          slika="Slika 4: gradnja avtomobilske ceste Ljubljana–Zagreb."),
        Q(XX, 2, """Komunistična partija Jugoslavije se je leta 1952 preimenovala v Zvezo komunistov Jugoslavije. Največja razhajanja v zvezi so se začela zaradi vprašanja liberalizacije družbe in pogleda na razvoj gospodarstva.

Povežite dva različna (ideološka) pogleda z njunimi značilnostmi tako, da na črto v levem stolpcu vpišete ustrezno črko iz desnega stolpca: A konservativni pogled · B liberalni pogled

______ poudarek na prometu in turizmu
______ poudarek na industriji
______ idejna pluralnost
______ proti liberalnemu kapitalizmu""",
          ["(2) B; A; B; A"],
          dodatno=STIRI),
        Q(XX, 3, """Po smrti Tita leta 1980 je državo zajela kriza, ki je vodila v razpad Jugoslavije.

Pozimi 1983 so se omejitvam pri nakupu bencina pridružile redukcije električnega toka, uvedbi depozita za prehod meje so sledili poostreni carinski predpisi, ki so podaljševali vrste na mejnih prehodih in oteževali nakupe v tujini, restriktivni ukrepi pri poslovanju z devizami, ki so jih občani hranili na zasebnih računih, pa so zmanjševali zaupanje ljudi v domače bančne ustanove in spodbujali prenašanje deviznih prihrankov v italijanske in avstrijske obmejne banke.

23.1. Navedite ukrepe, ki jih je država uvedla, da bi omejila odtekanje denarja v tujino.
23.2. Kateri velik športni dogodek so kljub visoki inflaciji organizirali leta 1984?
23.3. Pojasnite, kako so se na neodločnost politike odzvali kulturniki in akademiki.""",
          ["(1) 23.1 – dva od: depozit za prehod meje; poostreni carinski predpisi; omejitve pri poslovanju z devizami",
           "(1) 23.2 – zimske olimpijske igre v Sarajevu",
           "(1) 23.3 – dve od: protesti pred univerzo; alternativna in civilna gibanja; 57. številka Nove revije; članki v "
           "mladinskih in študentskih revijah; dela o tabu temah …"]),
        Q(XX, 2, """Slovenski pogled na krizo v Jugoslaviji se je razlikoval od srbskega.

24.1. Kdo je prevzel vodilno mesto v Zvezi komunistov Slovenije in kasneje postal prvi predsednik samostojne Slovenije?
24.2. Pojasnite, kako je Slovenija stopila na pot demokratizacije.""",
          ["(1) 24.1 – Milan Kučan",
           "(1) 24.2 – ena od: Nastale so nove politične stranke; razpisane so bile prve večstrankarske volitve (1990)."]),
        Q([XIX, XX], 3, """Na črto pred dogodkom vpišite ustrezno letnico: 1869, 1894, 1939, 1954, 1987, 1991.

______ Narodna napredna stranka
______ ustanovitev banovine Hrvaške
______ izid 57. številke Nove revije
______ londonski memorandum
______ odhod zadnjega vojaka Jugoslovanske ljudske armade (JLA) iz Slovenije
______ vseslovenski tabor v Vižmarjih pri Ljubljani""",
          ["(3) 1894; 1939; 1987; 1954; 1991; 1869"],
          dodatno=SEST),
    ]),
]

RAZ2 = {
    1: "Avtor je Marko Pohlin, ki je spoznal, da jezik slovensko govoreče Kranjce povezuje v posebno skupnost.",
    2: "Dajnčica in metelčica sta uvedli nove črke (tudi iz cirilice) in povzročili zmedo. Oba črkopisa so prepovedali, "
       "uveljavila se je gajica.",
    3: "Meščani so slavili ustavo, kmetje pa so nehali izpolnjevati obveznosti in napadali gradove. Ižanci so hoteli "
       "odpraviti fevdalna bremena. Zemljiška odveza je zahtevala odškodnino, ki je kmete zadolžila.",
    4: "Pravilne so C, E in F. Program so pripravili Slovenci na Dunaju, vseslovanski kongres je bil v Pragi, "
       "deklaracijsko gibanje pa je bilo leta 1917.",
    5: "Bachova vlada je znižala carine, odpravila carinsko mejo z Ogrsko, uvedla obrtno svobodo in gradila železnice.",
    6: "Vodilne so bile železarstvo, rudarstvo, lesna in tekstilna industrija. Banke so dajale kredite in vlagale v nove "
       "obrate. Mesta ob železnici so rasla, druga so zaostajala.",
    7: "Rast je zavirala izselitev, ki so jo povzročili agrarna kriza, zadolženost in prepočasna industrializacija.",
    8: "Primer za taborsko gibanje: prvi tabor je bil leta 1868 v Ljutomeru, najmočnejše je bilo na Štajerskem in "
       "Primorskem. Tabori so politično mobilizirali kmete in zahtevali Zedinjeno Slovenijo ter slovenščino v šolah in "
       "uradih. Čitalnice: Trst 1861, Primorska, kulturne prireditve (besede), slovenščina kot jezik družabnosti.",
    9: "Staroslovenci so bili konservativni, skrbeli za vero in nasprotovali radikalnim zahtevam (B); mladoslovenci so bili "
       "liberalni, organizirali tabore in radikalizirali narodno politiko (A).",
    10: "Trializem je zagovarjala Slovenska ljudska stranka, da bi monarhijo okrepila proti madžarskemu šovinizmu in "
        "iredentizmu. Monarhija bi imela avstrijsko, ogrsko in južnoslovansko enoto.",
    11: "Cankar je zagovarjal politično zvezo južnih Slovanov (republiko), zavračal pa kulturno in jezikovno zlitje.",
    12: "Jugoslovanski klub so sestavljali južnoslovanski poslanci na Dunaju. Slovenci so podprli deklaracijo z okoli "
        "200.000 podpisi in shodi (deklaracijsko gibanje).",
    13: "Pri Kobaridu (1917) je avstro-ogrsko-nemška vojska presenetljivo prebila fronto in Italijane potisnila do Piave. "
        "Na soški fronti so se bojevali v visokogorju.",
    14: "Primer za Kraljevino SHS (1918): težave so bili spori med Srbi in Hrvati ter centralizem; kralj je skliceval in "
        "razpuščal skupščino ter poveljeval vojski. Nastala je Univerza v Ljubljani, država pa je bila razdeljena na 33 "
        "oblasti. Kraljevina Jugoslavija (1929): oktroirana ustava, 9 banovin, Akademija znanosti in umetnosti.",
    15: "Industrija je bila razvita na nižinskih in gričevnatih območjih. Gradili so ceste, avtobusne in letalske "
        "povezave.",
    16: "Kovinska industrija – Jesenice (B), lesna – Kočevje (C), steklarska – Rogaška Slatina (A), tekstilna – Prebold (D).",
    17: "Delež kmetov je upadel, ker niso zmogli konkurence cenejših pridelkov, se zadolževali in odhajali v industrijo.",
    18: "Po podpisu pakta so v Beogradu izbruhnile demonstracije in državni udar, zato je Hitler aprila 1941 napadel "
        "Jugoslavijo in bombardiral Beograd.",
    19: "Ljubljančani so se priključili OF, poslušali radio Kričač in tiskali ilegalni tisk. Italijani so uvedli policijsko "
        "uro, ogradili Ljubljano z žico, streljali talce in internirali ljudi.",
    20: "Do leta 1943 so zavezniki podpirali četnike. Po Teheranu so partizanom pošiljali orožje, material in organizirali "
        "skupne akcije.",
    21: "Obnova je slonela na prostovoljnem delu mladinskih delovnih brigad in delu vojnih ujetnikov.",
    22: "Liberalni pogled je poudarjal promet, turizem in idejno pluralnost (B), konservativni pa industrijo in nasprotoval "
        "liberalnemu kapitalizmu (A).",
    23: "Država je uvedla depozit za prehod meje, strožje carine in omejitve deviz. Leta 1984 so bile v Sarajevu zimske "
        "olimpijske igre. Kulturniki so se odzvali z 57. številko Nove revije in civilnimi gibanji.",
    24: "Vodstvo ZKS je prevzel Milan Kučan. Demokratizacija je prinesla nove stranke in večstrankarske volitve 1990.",
    25: "Narodna napredna stranka 1894, banovina Hrvaška 1939, Nova revija 57 1987, londonski memorandum 1954, odhod JLA "
        "1991, tabor v Vižmarjih 1869.",
}
