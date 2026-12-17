# Zgodovina, jesenski rok 2021, 2. izpitni dan (M212-511-2-1, M212-511-2-2, navodila M212-511-2-3)
LETO = 2021
ROK = "jesenski"
IZVEDBA = 2
DATUM = "28. avgust 2021"
RIC = {
    "pola1": "https://www.ric.si/mma/M212-511-2-1.pdf/2022040407574921/?m=1649051869",
    "pola2": "https://www.ric.si/mma/M212-511-2-2.pdf/2022040407574967/?m=1649051870",
    "ocenjevanje": "https://www.ric.si/mma/M212-511-2-3.pdf/2022040407574914/?m=1649051869",
}

STIRI = "Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka."
SEST = "Za šest pravilnih rešitev 3 točke, za pet ali štiri 2 točki, za tri ali dve 1 točka."

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 1: Obča zgodovina
# ---------------------------------------------------------------------------------------------------------------
POLA1 = [
    R("Različni modeli vladanja", [
        Q(SREDNJI, 2, """Konec 4. stoletja se je začelo veliko preseljevanje ljudstev, ki ga je spodbudilo prodiranje Hunov proti zahodu.

Nazadnje so se spopadli na Katalavnijskih poljanah. Lahka konjenica Hunov se je spustila nad rimsko vojsko kot vihar, a se je ob njenih jeklenih oklepih razletela na kosce … Tihe reke so pordele od krvi. »Bič božji« se je zlomil … Strtega duha je kmalu zatem umrl.

1.1. Navedite ime vladarja, omenjenega v besedilu.
1.2. Pojasnite, zakaj se ga je oprijel vzdevek »bič božji«.""",
          ["(1) 1.1 – Atila",
           "(1) 1.2 – ena od: zaradi hitrih in silovitih vojaških napadov; zaradi velikih pustošenj; zaradi krutih dejanj …"]),
        Q(SREDNJI, 3, """V 5. in 6. stoletju so se na ozemlju rimskega imperija naselila različna germanska ljudstva. Pri reševanju si pomagajte s sliko 5 v barvni prilogi.

2.1. Navedite pet germanskih ljudstev, ki so se naselila na območju zahodnorimskega cesarstva.
2.2. Kateri dve germanski ljudstvi sta v 5. stoletju oplenili Rim?
2.3. Opišite odnose med rimskim cesarstvom in germanskimi ljudstvi po njihovi naselitvi na ozemlje cesarstva.""",
          ["(1) 2.1 – pet od: Zahodni Goti (Vizigoti); Vzhodni Goti (Ostrogoti); Langobardi; Vandali; Alemani; Bavarci; Svebi; "
           "Franki; Burgundi; Angli; Sasi …",
           "(1) 2.2 – Zahodni Goti (Vizigoti) in Vandali",
           "(1) 2.3 – dve od: germanski vladarji so sodelovali z rimsko oblastjo in dobivali rimske nazive; sprejeli so "
           "krščanstvo; germanska in antična kultura sta se prepletali; prizadevali so si za sožitje s staroselci; večinoma so "
           "živeli ločeno od staroselcev; v rimski vojski so bili germanski najemniki; Rimljani so jih imeli za barbare …"],
          slika="Slika 5 (barvna priloga): selitve ljudstev, 4.–6. stoletje."),
        Q(SREDNJI, 3, """Vse od 5. stoletja so med vzhodnorimskim cesarstvom in nekdanjo zahodno polovico rimskega cesarstva naraščale razlike.

Povežite značilnosti vzhodne in zahodne polovice tako, da na črte v levem stolpcu vpišete ustrezno črko iz desnega stolpca: V vzhodna polovica · Z zahodna polovica

______ centralizirana oblast
______ naturalno gospodarstvo
______ denarno gospodarstvo
______ politična razdrobljenost
______ germanska prevlada
______ živahna trgovina""",
          ["(3) V; Z; V; Z; Z; V"],
          dodatno=SEST),
        Q(SREDNJI, 2, """Na zajetnem delu ozemlja nekdanjega zahodnorimskega cesarstva je nastala frankovska država, ki je dosegla vrhunec na prelomu iz 8. v 9. stoletje.

Karel Veliki je bil dejaven tudi na kulturnem področju. /…/ Ustanovil je dvorno šolo, v katero mu je za učitelje uspelo privabiti pomembne učenjake tistega časa, dal je razviti pisavo iz malih črk /…/ ter prevesti številna besedila iz latinščine v frankovščino. Znanosti je dolgoročno koristilo odprtje številnih novih samostanov, ki so se razvili v središča raziskav in dokumentacije. Tam so sedeli menihi in prepisovali knjige, poučevali v samostanski šoli in raziskovali naravo.

4.1. Kako imenujemo obdobje kulturnega napredka v času Karla Velikega?
4.2. Navedite tri značilnosti tega obdobja na kulturnem področju.""",
          ["(1) 4.1 – karolinška renesansa",
           "(1) 4.2 – tri od: samostanske šole; dvorna šola; dvorna akademija; reforma pisave (karolinška minuskula); "
           "prevajanje latinskih besedil; prepisovanje knjig; širjenje pismenosti; razvoj arhitekture …"]),
        Q(SREDNJI, 2, """V času frankovske države se je začel oblikovati nov družbeni red, fevdalizem.

Pojasnite pojma, povezana s to družbeno ureditvijo.
ALOD
FEVD""",
          ["(1) alod – ena od: zemlja, podeljena v zasebno last kot nagrada; prejemnik ni bil vezan na prisego zvestobe",
           "(1) fevd – ena od: zemlja, podeljena v zameno za vojaško službo; prejemnik je moral gospodu priseči zvestobo"]),
        Q(SREDNJI, 3, "Fevdalizem je bil temelj srednjeveške evropske družbene ureditve, kot oblika vladanja pa se je "
                      "uveljavila stanovska monarhija.\n\nObkrožite črke pred tremi pravilnimi trditvami.",
          ["(1) A", "(1) B", "(1) E"],
          izbire=["Stanovsko monarhijo je vodil vladar kot najvišji iz plemstva.",
                  "Srednjeveška družba se je delila na tri rede: plemstvo, duhovščino in kmete.",
                  "Za prehranjevanje celotne družbe so skrbeli meščani.",
                  "V srednjeveški družbi je vladala enakost vseh verujočih.",
                  "Plemstvo in duhovščina sta bila upravičena do soudeležbe pri vladanju.",
                  "Škofje in visoka duhovščina niso mogli biti hkrati tudi zemljiški gospodje."]),
        Q(SREDNJI, 4, """Vojaška moč fevdalnega reda se je znašla na preizkušnji, ko so konec 9. stoletja v Evropo vdrli Madžari. Pri reševanju si pomagajte z besedilom ter s slikama 6 in 7 v barvni prilogi.

Čeprav niso bili sorodniki Hunov, so imeli podobne roparske navade in so se naselili na istih »hungarskih« ravnicah. Šestdeset let, od 895 do 955, so z vsakoletnimi roparskimi pohodi pustošili po nekdanjem karolinškem cesarstvu. Bili so prav tako ubijalski kakor Vikingi, a veliko urnejši. Bili so mojstri izsiljevanja, izterjevanja neznanskih vsot za tribut ali odkupnino. /…/ Nazadnje pa so le naleteli na silo, ki jim je bila kos; proti zadnjemu vdoru na Bavarsko leta 955 so se združili knezi in plemiči vse Nemčije. Oton Saški je pri Lechfeldu blizu Augsburga po treh dneh klanja, od 10. do 12. avgusta, Nemce naposled povedel k znameniti zmagi.

7.1. Iz katere smeri so Madžari prodirali proti središču Evrope?
7.2. Na kakšne načine so ogrožali evropsko prebivalstvo?
7.3. Opišite posledice madžarskega poraza na Leškem polju.
7.4. Pojasnite daljnosežne posledice madžarske naselitve za Slovane.""",
          ["(1) 7.1 – z vzhoda (iz Spodnje Panonije)",
           "(1) 7.2 – tri od: roparski pohodi; pustošenje; ubijanje; izsiljevanje; izterjevanje tributa in odkupnin …",
           "(1) 7.3 – ena od: Madžari so se ustalili in osnovali državo v Panonski nižini; sprejeli so krščanstvo; Oton I. je "
           "okrepil oblast in bil pozneje kronan za cesarja …",
           "(1) 7.4 – ena od: Madžari so ločili severne (zahodne) Slovane od južnih; Velika Moravska je izginila; spremenila "
           "se je etnična in politična podoba Podonavja …"],
          slika="Sliki 6 in 7 (barvna priloga): vdor Madžarov v Podonavje; Evropa okoli leta 1000."),
        Q(SREDNJI, 2, """V drugi polovici 11. stoletja je izbruhnil investiturni spor. Razrešen je bil leta 1122 z Wormskim konkordatom, v katerem je bilo zapisano:

Jaz, Henrik, po božji volji prevzvišeni cesar Rimljanov, iz ljubezni do Boga in do svete rimske Cerkve /…/ za moj dušni blagor prepuščam Bogu in njegovima svetima apostoloma Petru in Pavlu in sveti katoliški Cerkvi sleherno investituro s prstanom in palico in dovoljujem, da v mojem kraljestvu in cesarstvu v vseh cerkvah volijo cerkvene dostojanstvenike po kanonskem pravu in da je posvetitev svobodna.

8.1. Kdo sta bila glavna protagonista investiturnega spora, prikazana na sliki 1?
8.2. Glede na besedilo pojasnite, kaj je glede investiture določal Wormski konkordat.""",
          ["(1) 8.1 – cesar Henrik IV. in papež Gregor VII. (za obe navedbi 1 točka)",
           "(1) 8.2 – ena od: umestitev škofov v cerkveno službo je pravica papeža; umestitev v posesti je pravica posvetnega "
           "vladarja"],
          slika="Slika 1: slikovno gradivo k nalogi."),
        Q(SREDNJI, 2, """V začetku 13. stoletja je moral oslabljeni angleški kralj Ivan Brez dežele priznati plemstvu številne privilegije. Med določili, ki jih je vsebovala listina plemiških privilegijev, je bilo tudi:

/…/ baroni bodo izmed vseh baronov v kraljestvu po svoji lastni volji izvolili petindvajset predstavnikov in ti bodo z močjo, ki jim bo dana, branili mir in svoboščine, ki so jim bile dane in s to pričujočo listino zagotovljene.

9.1. Navedite naslov listine plemiških privilegijev iz leta 1215.
9.2. Katero politično telo se je razvilo iz sveta 25 baronov, omenjenega v besedilu?""",
          ["(1) 9.1 – Magna charta libertatum (Velika listina svoboščin)",
           "(1) 9.2 – parlament (zgornji dom)"]),
        Q(SREDNJI, 2, """Na politični razvoj zahodne Evrope so daljnosežno vplivali vojaški spopadi med Francijo in Anglijo v 14. in 15. stoletju, ki so se v zgodovino zapisali kot stoletna vojna.

10.1. Pojasnite enega od vzrokov za stoletno vojno.
10.2. Kdo je bila francoska junakinja te vojne, prikazana na sliki 2?""",
          ["(1) 10.1 – ena od: spor glede pravice do francoske krone; spor glede nadoblasti nad Gaskonjo; Anglija je hotela "
           "zaokrožiti svoje francoske posesti …",
           "(1) 10.2 – Ivana Orleanska (Jeanne d'Arc)"],
          slika="Slika 2: slikovno gradivo k nalogi."),
        Q(SREDNJI, 2, """Na prehodu iz srednjega v novi vek sta se kot pomembni sili v Sredozemlju okrepili Španija in Beneška republika.

Povežite pojme z državama tako, da na črte v levem stolpcu vpišete ustrezno črko iz desnega stolpca: B Beneška republika · S Španija

______ kortes
______ veliki svet
______ dož
______ rekonkvista""",
          ["(2) S; B; B; S"],
          dodatno=STIRI),
        Q(SREDNJI, 3, "V novem veku se je v Evropi uveljavila nova oblika vladanja – absolutizem.\n\nObkrožite črke pred tremi "
                      "pravilnimi trditvami, povezanimi z značilnostmi absolutistične države.",
          ["(1) A", "(1) E", "(1) F"],
          izbire=["V zunanji politiki je prevladoval ekspanzionizem.",
                  "V notranji politiki je naraščala moč plemstva.",
                  "V gospodarski politiki se je spodbujal razvoj poljedelstva in drobne obrti.",
                  "Finančna politika je bila usmerjena k znižanju davkov.",
                  "Vzpostavljena je bila centralizirana uprava.",
                  "Vladar je v svojih rokah združeval vso oblast."]),
        Q(SREDNJI, 3, """V Angliji so poskusi uvajanja absolutizma sprožili močan odpor. Leta 1689 je moral kralj podpisati deklaracijo o pravicah parlamenta, Bill of Rights.

In zdaj, ko so imenovani cerkveni in posvetni gospodje, zbrani v skladu z namenom svojih volil in pooblastil, in ko polno in svobodno zastopajo celokupno državno skupnost /…/, da bi potrdili in ohranili svoje starodavne pravice in svoboščine, tukaj razglašajo:
/…/ Da je kraljevo prilaščanje pravice suspendirati zakone in izvajanja zakonov brez odobritve Parlamenta nezakonito.
/…/ Da se svoboda govora in razpravljanja ali parlamentarnega postopka ne sme napadati in spodbijati v nobenem sodišču ali kakem drugem kraju izven samega Parlamenta.

13.1. Glede na besedilo pojasnite, kaj je Bill of Rights določal glede kraljeve zakonodajne oblasti.
13.2. Glede na besedilo pojasnite, kaj je Bill of Rights določal glede svobode govora parlamentarnih poslancev.
13.3. Kako imenujemo obliko vladanja, v kateri kralj vlada v soglasju s parlamentom?""",
          ["(1) 13.1 – Kralj je lahko izvajal zakonodajno oblast le v soglasju s parlamentom.",
           "(1) 13.2 – Poslanci zaradi besed, izrečenih v parlamentu, niso smeli biti preganjani.",
           "(1) 13.3 – parlamentarna (ustavna) monarhija"]),
        Q(SREDNJI, 5, """V drugi polovici 17. stoletja so se na prestolih evropskih držav utrdili absolutistični vladarji. Pri reševanju si pomagajte s sliko 8 v barvni prilogi.

Ludvik XIV. se je kot kralj videl v božji milosti in je zagotavljal izključno prevlado katoliške državne Cerkve. /…/ Razveljavitev nantskega edikta, ki je zagotavljal versko svobodo, je leta 1685 sprožila val beguncev francoskih hugenotov.

Da bi se patriarh ne mogel dokopati do preveč močnega položaja in prevelikega vpliva, Peter Veliki odpravi patriarhovstvo in ga nadomesti z duhovniškim kolegijem, presveto upravno sinodo /…/. S tem Peter I. zgradi podlago za preoblikovanje ruske Cerkve v državno.

Obkrožite črko pred izbranim vladarjem: A LUDVIK XIV. · B PETER I. VELIKI

V obliki krajšega razmišljanja opišite izbranega vladarja, pri čemer upoštevajte te elemente: na koga se je opiral pri vladanju; kam je preselil svoj dvor; opišite značilnosti njegovega odnosa do vere oz. Cerkve; kakšen je bil njegov odnos do plemstva; s katerimi evropskimi državami se je zapletel v vojne.""",
          ["(1) opora – dve od: vojska; uradništvo; Cerkev (državna vera)",
           "(1) dvor – A: v Versailles; B: v Sankt Peterburg (Petergof)",
           "(1) vera – A, dve od: prevlada katoliške Cerkve kot državne; preklic nantskega edikta; preganjanje hugenotov …; "
           "B, dve od: pravoslavno Cerkev je oblikoval v državno; namesto patriarha je uvedel sinodo; sklepe sinode je "
           "potrjeval car … (za dve ali eno rešitev 1 točka)",
           "(1) plemstvo – A, ena od: omejil je njegovo moč; pritegnil ga je na dvor, kjer ga je nadzoroval; drago dvorno "
           "življenje ga je spravilo v odvisnost od kralja …; B, ena od: omejil je njegovo moč; položaj je bil odvisen od "
           "zaslug; vsilil mu je evropski videz (britje brad) …",
           "(1) vojne – A, dve od: Avstrija (Sveto rimsko cesarstvo); Nizozemska; Španija; Anglija; Savoja …; B, dve od: "
           "Osmansko cesarstvo; Švedska; Prusija; Danska …"],
          slika="Slika 8 (barvna priloga): Evropa okoli leta 1700."),
    ]),
    R("Etnične, družbene in gospodarske spremembe", [
        Q(SREDNJI, 2, """V srednjeveški Evropi so poleg starih nastala številna nova mesta.

15.1. Na katerih lokacijah so v srednjem veku nastajala nova mesta?
15.2. Navedite privilegije, ki so jih vladarji ali veliki zemljiški gospodje podelili mestnemu prebivalstvu.""",
          ["(1) 15.1 – dve od: ob trgovskih in prometnih poteh; ob dvorih (gradovih); ob rekah; ob pristaniščih …",
           "(1) 15.2 – dve od: pravica do sejmov; samouprava; osebna svoboda; mestno obzidje; obvezna pot skozi mesto; "
           "(ponekod) kovanje denarja …"],
          slika="Slika 3: srednjeveški Chester."),
        Q(SREDNJI, 2, """V srednjem veku so se evropska trgovska mesta začela povezovati v zveze mest.

Članstvo ni bilo omejeno le na Nemčijo, niti ne samo na obmorska mesta. V različnih obdobjih je mreži pripadalo več kot dvesto mest. Raztezala se je od Dinanta na zahodu do Osla na severu in Narve na vzhodu. /…/ od leta 1372 je bilo svobodno cesarsko mesto Lübeck potrjeno kot kraj prizivnega sodišča in najpogostejše sestajališče triletne »generalne skupščine« Zveze.

16.1. Kako se je imenovala zveza mest, opisana v besedilu?
16.2. Pojasnite vzrok za nastanek mestnih zvez.""",
          ["(1) 16.1 – Hansa (hanzeatska zveza)",
           "(1) 16.2 – ena od: zaščita trgovskih interesov; boljše možnosti za trgovanje; močnejši položaj pri pogajanjih z "
           "vladarji in fevdalci; skupna zaščita pred gusarji …"]),
        Q(SREDNJI, 1, """Z razvojem trgovine se je povečeval pritok Judov v srednjeveška mesta.

V mnogih italijanskih mestih so že vsaj od 11. stoletja obstajale z zidom obdane in z vrati varovane četrti, rezervirane za jude. To je bilo skladno tako s stališči mestnih sodnikov, ki so zahtevali ločevanje (segregacijo), kakor tudi z judovskimi verskimi zakoni, ki so jim prepovedovali bivanje med nejudi.

Kako s tujko imenujemo zaprto judovsko mestno četrt?""",
          ["(1) geto"]),
        Q(SREDNJI, 2, """Humanizem in renesansa sta tesno povezani gibanji, ki sta se začeli v Italiji v 14. stoletju.

18.1. Zakaj sta se humanizem in renesansa najprej uveljavila v Italiji?
18.2. Opišite temeljne značilnosti teh dveh gibanj.""",
          ["(1) 18.1 – ena od: italijanska mesta so bila bogata; bogato meščanstvo je podpiralo znanost in umetnost "
           "(mecenstvo); prebivalci mest so bili izobraženi; v Italijo so se zatekli bizantinski učenjaki …",
           "(1) 18.2 – tri od: v središču je človek, ne Bog; pomembno je življenje na zemlji; oživljanje antične kulture; "
           "študij jezikov; nova, na poskusih oprta znanstvena metoda; lepota narave in telesa … (za tri ali dve 1 točka)"]),
        Q(SREDNJI, 3, """Obdobje humanizma in renesanse so zaznamovali nekateri pomembni misleci in znanstveniki.

Povežite osebnosti z njihovimi deli tako, da na črto pred njihovimi imeni v levem stolpcu vpišete ustrezno črko iz desnega stolpca: A Vladar · B O gibanju nebesnih teles · C O delovanju človeškega telesa · D Hvalnica norosti · E Utopija · F Dvogovor o dveh glavnih svetovnih sestavih

______ Erazem Rotterdamski
______ Andreas Vesalius
______ Niccolo Machiavelli
______ Thomas More
______ Nikolaj Kopernik
______ Galileo Galilei""",
          ["(3) D; C; A; E; B; F"],
          dodatno=SEST),
        Q(SREDNJI, 1, """Sredi 15. stoletja je Johannes Gutenberg iznašel metodo tiskanja s premičnimi kovinskimi črkami.

Pojasnite posledice Gutenbergove iznajdbe na kulturnem področju.""",
          ["(1) dve od: več knjig; širjenje pismenosti; znanje je postalo dostopnejše; razvoj knjižnega jezika; hitrejše "
           "širjenje novih idej (tudi reformacije); listi z novicami (predhodniki časopisov); propagandni letaki …"],
          slika="Slika 4: slikovno gradivo k nalogi."),
        Q(SREDNJI, 2, """V 16. stoletju se je razmahnilo gibanje za reformo Cerkve, katerega posledica je bil nastanek protestantske veroizpovedi. Eden od začetnikov tega gibanja, Martin Luther, je leta 1517 pisal majnskemu nadškofu:

Po deželi nosijo naokrog pod imenom Vaše volilnoknežje Milosti papeški odpustek za gradnjo cerkve sv. Petra. /…/ nesrečne duše zaradi tega verjamejo, da jim je blaženost zagotovljena, če le kupijo odpustkovno pismo; dalje verjamejo, da duše pri priči odletijo iz vic, kakor hitro zanje spustijo denar v skrinjico; ta milost odpustka je nadalje tako močna, da ne more biti noben greh tako hud, da ne bi mogel biti pozabljen in odpuščen.

21.1. Navedite dva razloga za začetek reformacije.
21.2. Opišite značilnosti protestantske cerkve, po katerih se je razlikovala od katoliške.""",
          ["(1) 21.1 – dva od: trgovanje z odpustki; nepotizem; simonija; kopičenje cerkvenega bogastva; nemoralno življenje "
           "duhovščine …",
           "(1) 21.2 – tri od: ločenost od papeža; bogoslužje v domačem jeziku; duhovniki se smejo poročiti; zavračanje "
           "čaščenja svetnikov in vic; odprava redovništva in posvečanja duhovščine; le nekateri zakramenti; preprostejše "
           "cerkve …"]),
        Q(SREDNJI, 2, """V drugi polovici 16. stoletja so se v Evropi začele dolgotrajne verske vojne, najprej v Franciji.

V noči 24. avgusta 1572 je prišlo do pokola /…/ na t. i. »krvavi pariški poroki« med kraljevo sestro Margareto s Henrikom Navarro. /…/ Kraljeva mati, regentka Katarina Medici, je ukazala zapreti mestna vrata in sistematično pobiti vse, ki niso mogli dokazati svojega katolištva.

22.1. Kateri dogodek opisuje besedilo?
22.2. Kaj je glede verske svobode določal nantski edikt iz leta 1598?""",
          ["(1) 22.1 – šentjernejska noč (pokol hugenotov v Parizu)",
           "(1) 22.2 – Hugenotom (francoskim protestantom) je dal versko svobodo in pravico do (krajevno omejenega) "
           "bogoslužja."]),
        Q(SREDNJI, 2, """Začetek novega veka zaznamujejo velika zemljepisna odkritja, pri katerih sta bili sprva vodilni sili Španija in Portugalska. Pri reševanju si pomagajte s sliko 9 v barvni prilogi.

23.1. Odprava katerega španskega pomorščaka je s plovbo proti zahodu prva obkrožila svet in dejansko dokazala, da je Zemlja okrogla?
23.2. Opišite, kako sta si Španija in Portugalska na prelomu iz 15. v 16. stoletje s sporazumoma v Tordesillasu in Zaragozi razdelili »novi svet«.""",
          ["(1) 23.1 – (odprava Ferdinanda) Magellana",
           "(1) 23.2 – ena od: Črta v Atlantiku (približno 46. poldnevnik) je dala Španiji svet zahodno, Portugalski vzhodno od "
           "nje; Portugalska je dobila Afriko, Azijo in Brazilijo, Španija skoraj vso Ameriko in Tihi ocean; druga črta je "
           "potekala čez Tihi ocean …"],
          slika="Slika 9 (barvna priloga): zemljepisna odkritja na prehodu v novi vek."),
        Q(SREDNJI, 2, """Zemljepisna odkritja so imela daljnosežne družbene in gospodarske posledice za ves svet.

24.1. Navedite štiri vrste rastlin, ki so jih Evropejci prinesli iz Amerike.
24.2. Pojasnite negativne posledice zemljepisnih odkritij za prebivalce »novega sveta«.""",
          ["(1) 24.1 – štiri od: koruza; krompir; paradižnik; paprika; fižol; tobak; kakav; arašidi; ananas …",
           "(1) 24.2 – tri od: uničevanje domorodnega prebivalstva in kultur; smrtonosne bolezni; nasilno pokristjanjevanje; "
           "zasužnjevanje in trgovina s sužnji … (za tri ali dve 1 točka)"]),
        Q(SREDNJI, 3, """Na črto pred navedenim dogodkom vpišite ustrezno letnico: 962, 1066, 1240, 1453, 1555, 1648.

______ sklenitev augsburškega miru
______ Turki osvojijo Konstantinopel
______ Viljem Osvajalec zmaga pri Hastingsu
______ kronanje Otona I. za svetorimskega cesarja
______ vdor Mongolov v Evropo
______ sklenitev vestfalskega miru""",
          ["(3) 1555; 1453; 1066; 962; 1240; 1648"],
          dodatno=SEST),
    ]),
]

RAZ1 = {
    1: "Vladar je Atila; »bič božji« so ga imenovali zaradi silovitih pohodov in pustošenja.",
    2: "Na zahodu so se naselili npr. Vizigoti, Ostrogoti, Vandali, Franki in Langobardi; Rim so oplenili Vizigoti (410) in "
       "Vandali (455). Germani so sodelovali z Rimom, prevzemali krščanstvo in služili v vojski.",
    3: "Vzhod: centralizirana oblast, denarno gospodarstvo, trgovina (V); zahod: naturalno gospodarstvo, razdrobljenost, "
       "germanska prevlada (Z).",
    4: "Karolinška renesansa je prinesla dvorno šolo, karolinško minuskulo, samostanske šole in prepisovanje knjig.",
    5: "Alod je bil podeljen v svobodno last brez obveznosti, fevd pa v zameno za zvestobo in vojaško službo.",
    6: "Pravilne so A, B in E. Hrano so pridelovali kmetje, družba je bila neenaka, škofje pa so bili pogosto tudi zemljiški "
       "gospodje.",
    7: "Madžari so prišli z vzhoda, ropali in izsiljevali odkupnine. Po porazu pri Lechfeldu (955) so se ustalili in "
       "pokristjanili, Oton I. pa je postal cesar. Madžari so ločili zahodne in južne Slovane.",
    8: "Spor sta bila cesar Henrik IV. in papež Gregor VII.; Wormski konkordat je dal cerkveno umestitev papežu, posvetno "
       "vladarju.",
    9: "Listina je Magna Carta; iz sveta baronov se je razvil parlament.",
    10: "Stoletna vojna je izbruhnila zaradi angleških zahtev po francoski kroni in posestih; junakinja je Ivana Orleanska.",
    11: "Kortes in rekonkvista sta španska (S), veliki svet in dož beneška (B).",
    12: "Pravilne so A, E in F. Pod absolutizmom je moč plemstva padala, spodbujali so manufakture in trgovino "
        "(merkantilizem), davki pa so rasli.",
    13: "Bill of Rights je kralju odvzel pravico, da sam ustavi zakone, in zaščitil svobodo govora v parlamentu; nastala je "
        "parlamentarna monarhija.",
    14: "Primer za Ludvika XIV.: opiral se je na vojsko in uradnike, dvor preselil v Versailles, preklical nantski edikt in "
        "preganjal hugenote, plemstvo nadzoroval na dvoru in se vojskoval s Habsburžani, Nizozemsko in Anglijo. Peter "
        "Veliki: Sankt Peterburg, sinoda namesto patriarha, službeno plemstvo, vojne s Švedsko in Turki.",
    15: "Nova mesta so nastajala ob poteh, rekah in gradovih; dobila so pravico do sejmov, obzidja in samouprave.",
    16: "Opisana je Hansa; mesta so se povezala za zaščito trgovine in skupno moč.",
    17: "Zaprta judovska četrt je geto (beseda izvira iz Benetk).",
    18: "Italija je imela bogata mesta, mecene in antično dediščino; gibanji sta v središče postavili človeka in "
        "zgledovanje po antiki.",
    19: "Erazem – Hvalnica norosti (D), Vesalius – anatomija (C), Machiavelli – Vladar (A), More – Utopija (E), Kopernik – "
        "nebesna telesa (B), Galilei – Dvogovor (F).",
    20: "Tisk je pocenil knjige, širil pismenost in ideje ter knjižne jezike.",
    21: "Reformacijo so sprožile zlorabe (odpustki, simonija); protestanti so zavrnili papeža, uvedli domači jezik in "
        "poročene duhovnike.",
    22: "Opisana je šentjernejska noč (1572); nantski edikt je hugenotom dal versko svobodo.",
    23: "Svet je prva obplula Magellanova odprava (1522); Tordesillas in Zaragoza sta svet razdelila na špansko (zahod) in "
        "portugalsko (vzhod) polovico.",
    24: "Iz Amerike so prinesli koruzo, krompir, paradižnik in fižol; domačini so umirali zaradi bolezni, nasilja in "
        "suženjstva.",
    25: "Augsburški mir 1555, Konstantinopel 1453, Hastings 1066, Oton I. 962, Mongoli 1240, vestfalski mir 1648.",
}

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 2: Narodna zgodovina
# ---------------------------------------------------------------------------------------------------------------
POLA2 = [
    R("Slovensko nacionalno preoblikovanje", [
        Q(XIX, 3, """V prvih letih avstrijskega parlamentarizma so na državni in deželnih ravneh zahteve Slovencev le redko naletele na posluh. To se je začelo spreminjati v osemdesetih letih 19. stoletja, kar je v spominih poudaril slovenski poslanec Fran Šuklje:

Toda opis deželnega zbora iz l. 1883 bi bil nepopoln, ako ne bi obsegal obenem osebe vladnega zastopnika, deželnega predsednika barona Antona Winklerja. /…/ Velika pridobitev je bila za slovensko stvar, da je Taaffe pričetkom svoje vlade poslal nam Slovencem za deželnega predsednika na Kranjsko rojaka, ne le po pokolenju, temveč po prepričanju.

1.1. V času vladanja katerega predsednika avstrijske vlade je slovenščina dobila več pravic, kot jih je imela dotlej?
1.2. Navedite razloge, zaradi katerih so lahko slovenski politiki dosegli največje uspehe na Kranjskem.
1.3. Pojasnite, zakaj se je Frana Šukljeta in sodelavcev oprijelo ime »elastiki«.""",
          ["(1) 1.1 – (Eduard) Taaffe",
           "(1) 1.2 – dva od: Kranjska je dobila slovenskega deželnega predsednika; večina prebivalcev je bila slovenska; vlada "
           "ni več podpirala nemške ustavoverne stranke; slovenska stranka je dobila večino v deželnem zboru in na občinskih "
           "volitvah v Ljubljani … (za dve ali eno 1 točka)",
           "(1) 1.3 – ena od: zagovarjali so prilagodljivo popuščanje vladi za drobne cilje; menili so, da z radikalnimi "
           "zahtevami ne bodo uspeli …"]),
        Q(XIX, 3, """Narodna stranka se je v začetku devetdesetih let 19. stoletja razcepila na Katoliško narodno stranko in Narodnonapredno stranko.

Povežite zahteve strank tako, da na črte v levem stolpcu vpišete ustrezno črko politične stranke v desnem stolpcu: K Katoliška narodna stranka · N Narodnonapredna stranka

______ pravna država
______ uskladitev vseh področij z načeli katoliške vere
______ reševanje kmečkega vprašanja
______ uvedba splošne (moške) volilne pravice
______ narodna avtonomija oz. Zedinjena Slovenija
______ razvoj vrhunskih slovenskih kulturnih ustanov""",
          ["(3) N; K; K; K; N; N"],
          dodatno=SEST),
        Q(XIX, 3, """Med Slovenci se je ob koncu 19. stoletja začelo krepiti neoslovansko gibanje, ki si je prizadevalo za sodelovanje slovanskih narodov v monarhiji. Pri reševanju si pomagajte s sliko 7 v barvni prilogi.

3.1. V katerem mestu na Kranjskem je bilo nemško prebivalstvo v večini?
3.2. Pripadniki katerih treh narodov so v večjem številu, poleg Slovencev, še prebivali na ozemlju današnje Slovenije.
3.3. Pojasnite zunanjepolitično usmeritev neoslovanskega gibanja.""",
          ["(1) 3.1 – Kočevje",
           "(1) 3.2 – Nemci, Italijani, Madžari",
           "(1) 3.3 – ena od: naslonitev Avstro-Ogrske na Rusijo; povezovanje s slovanskimi državami in (južno)slovanskimi "
           "narodi"],
          slika="Slika 7 (barvna priloga): slovensko etnično ozemlje na pragu 20. stoletja."),
        Q(XIX, 2, """Tik pred 1. svetovno vojno se je med mladimi Slovenci pojavila tajna organizacija, ki je rešitev slovenskega vprašanja iskala zunaj meja Avstro-Ogrske.

Nehati mora separatizem med Slovenci, Srbo-hrvati in Bolgari, ne smemo si biti več tujci, ker le v tem vidimo rešitev našega narodnostnega vprašanja. Priti moramo do narodnega vjedinjenja vseh Jugoslovanov, s tem bomo postali močni in od naših sovražnikov nepremagljivi.

4.1. Navedite, kako so se imenovali člani te tajne organizacije.
4.2. Pojasnite, kako so hoteli rešiti slovensko vprašanje.""",
          ["(1) 4.1 – preporodovci",
           "(1) 4.2 – ena od: z združitvijo južnih Slovanov v Jugoslavijo; jugoslovanska država lahko nastane le na ruševinah "
           "Avstro-Ogrske; po revolucionarni poti …"]),
        Q(XIX, 2, """V drugi polovici 19. stoletja je država liberalizirala gospodarstvo, Trst pa je postal cvetoče trgovsko in gospodarsko središče. Pri reševanju si pomagajte s sliko 1.

5.1. Katera novost je Trstu omogočila tako hiter gospodarski razvoj?
5.2. Kakšne ugodnosti so od tega razvoja pridobile s Slovenci poseljene pokrajine?""",
          ["(1) 5.1 – južna železnica (Dunaj–Trst), železniška povezava z notranjostjo",
           "(1) 5.2 – dve od: Trst je zaposlil delovno silo iz zaledja; železnica je potrebovala premog in surovine iz "
           "slovenskih krajev; izdelki slovenskih tovarn so dobili nove trge … (ključ RIC navaja tudi dotok cenejših tujih "
           "izdelkov)"],
          slika="Slika 1: železniška postaja v Trstu."),
        Q(XIX, 2, """Industrializacijo so zaznamovale velike spremembe v načinu proizvodnje, pridobivanju delovne sile in energentov ter prevozu surovin in končnih izdelkov. Pri reševanju si pomagajte s sliko 8 v barvni prilogi.

Uporaba premoga je tudi na Slovenskem postala ločnica modernizacijskih tendenc. O tem več kot nazorno priča konsolidacija fužinarstva in oblikovanje sodobnih industrijskih železarskih obratov na Jesenicah, Ravnah in Prevaljah in v Štorah. /…/ Vse te steklarne so živahno delovale, dokler jim je bilo na voljo obilje lesa ali oglja v bližini. Kakor hitro pa se je lesna masa zaradi posekov oddaljevala, so pričele usihati tudi steklarne, kajti prestavljanje mesta proizvodnje, prevoz lesa ali oglja je višal proizvodne stroške.

6.1. Glede na besedilo pojasnite, kaj je bilo treba spremeniti v proizvodnem procesu za uspešno preoblikovanje v sodoben industrijski obrat.
6.2. Navedite imeni dveh največjih delniških družb, ki sta posodobiti železarstvo na Slovenskem.""",
          ["(1) 6.1 – ena od: posodobiti oskrbo z energijo (namesto lesa premog); znižati stroške energije",
           "(1) 6.2 – Kranjska industrijska družba in Trboveljska premogokopna družba"],
          slika="Slika 8 (barvna priloga): gospodarstvo na Slovenskem od sredine 19. stoletja do leta 1918."),
        Q(XIX, 3, "V gospodarskem razvoju so si sledila leta konjunkture in krize, kar je vplivalo na različno dinamiko "
                  "razvoja podjetij na Slovenskem. Pri reševanju si pomagajte s sliko 8 v barvni prilogi.\n\nObkrožite črke "
                  "pred tremi pravilnimi trditvami.",
          ["(1) B", "(1) D", "(1) E"],
          izbire=["Industrijski razvoj na Slovenskem je bil najhitrejši v južnih predelih.",
                  "Večina rudnikov svinca in cinka je bila na Koroškem.",
                  "Rudnik živega srebra v Idriji je povečal svoj pomen z železniško povezavo s svetom.",
                  "Zlom dunajske borze leta 1873 je za daljši čas upočasnil gospodarski razvoj monarhije.",
                  "Nove prometne povezave so povzročile propadanje prevozništva.",
                  "V prehrambni industriji je ob koncu 19. stoletja pridobivalo večjo vlogo vinogradništvo."]),
        Q(XIX, 1, """Spremembe v kmetijstvu v drugi polovici 19. stoletja so sprožile val izseljevanja.

S pomočjo slike 2 pojasnite soodvisnost vpliva kmetijske in industrijske proizvodnje na izseljevanje.""",
          ["(1) ena od: Agrarna prenaseljenost je ustvarila presežek delovne sile, ki ga zaostala industrija doma ni mogla "
           "zaposliti, zato so se ljudje izseljevali; ko se je prenaseljenost zmanjšala, se je selitev preusmerila v bližnja "
           "industrijska središča …"],
          slika="Slika 2: slikovno gradivo k nalogi."),
        Q(XIX, 2, """Slovenci so se selili na različne konce sveta. Za nekatere poklice je bilo značilno izseljevanje v posamezne dežele.

Povežite območje priseljevanja in izseljevanja tako, da ustrezno črko iz desnega stolpca vpišete na črto v levem stolpcu: A Kranjska · B Goriška · C Zasavje · D Istra

______ Egipt
______ Vestfalija
______ Tržaška
______ Severna Amerika""",
          ["(2) B; C; D; A"],
          dodatno=STIRI),
    ]),
    R("Razvoj slovenskega naroda v 20. stoletju", [
        Q(XX, 3, """V 20. stoletje so Slovenci vstopili kot narod z razvito kulturno identiteto. To je v svojih razpravah poudarjal tudi sociolog univerze v Gradcu Ludwig Gumplowicz:

Pravijo, da se dandanes otroci že rode bolj inteligentni; zdi se nam pa, da se godi isto z mladimi kulturnimi narodi. Ne rabijo več stoletij, da se dvignejo na višino starejših kulturnih narodov: danes se to zgodi neverjetno hitro. Za vzgled takšnega hitrega kulturnega razvoja bi lahko navedli tudi Slovence.

10.1. Glede na besedilo navedite, kakšen je bil slovenski kulturni razvoj.
10.2. Opišite vlogo Slovenske matice v tem procesu.
10.3. Kakšno je bilo razmerje nemščine in slovenščine kot učnega jezika v srednjih šolah?""",
          ["(1) 10.1 – hiter (hitrejši kot pri večjih narodih)",
           "(1) 10.2 – ena od: izdajala je znanstvena in literarna dela; izdajala je srednješolske učbenike; dokazovala je, da "
           "je slovenščina enakopravna drugim jezikom …",
           "(1) 10.3 – ena od: prevladovala je nemščina; slovenščina je bila učni jezik le na nekaterih gimnazijah; edina "
           "popolna slovenska gimnazija je bila zasebna škofijska v Šentvidu; večina gimnazij je bila nemških ali dvojezičnih …"]),
        Q(XX, 2, """Uveljavljanje slovenščine na univerzitetni ravni ni bilo brez težav in predsodkov, kar je v svojih spominih opisal profesor Matija Murko:

Moje imenovanje za rednega profesorja slovanske filologije v Gradcu je bilo izvršeno 11. aprila 1902 in ob koncu aprila sem že bil na svojem mestu. Ko sem se prišel zahvalit cesarju Francu Jožefu, me je do neke mere presenetil z izjavo, da mora biti slovenščina prav zaostala, kakor so to po navadi govorili v protislovenskih birokratskih in vojaških krogih. Jaz sem mu odgovoril, da ima slovenščina célo biblijo in prvo slovnico iz istega stoletja kot nemščina.

11.1. Glede na besedilo opišite, kakšno utemeljitev je v bran slovenščine uporabil profesor Murko.
11.2. Kako se je avstrijska oblast odzvala na pobudo za ustanovitev slovenske univerze v Ljubljani?""",
          ["(1) 11.1 – Slovenščina ima prevod Biblije in prvo slovnico iz istega (16.) stoletja kot nemščina – knjižni jezik "
           "sega v reformacijo.",
           "(1) 11.2 – Oblast je ustanovitev slovenske univerze v Ljubljani zavrnila."]),
        Q(XX, 2, """Pred začetkom 1. svetovne vojne so se zaostrile razmere na Balkanskem polotoku.

12.1. Kateri dogodek, ki je bil povod za 1. svetovno vojno, je prikazan na sliki 3?
12.2. Pojasnite, s katerimi izrednimi ukrepi se je avstrijska oblast odzvala na ta dogodek.""",
          ["(1) 12.1 – sarajevski atentat (na Franca Ferdinanda)",
           "(1) 12.2 – dve od: omejitev državljanskih svoboščin; parlament ni deloval; vojska je dobila velika pooblastila nad "
           "civilisti; preganjanje protiavstrijskih izjav; prepoved strank, nekaterih časopisov in društev …"],
          slika="Slika 3: slikovno gradivo k nalogi."),
        Q(XX, 2, """Dolgotrajna vojna se ni občutila le na bojišču, temveč so se z njo vsakodnevno srečevali tudi v zaledju.

Velika stiska je bila s petrolejem in tobakom, primanjkovalo je celo krompirja. Zavladalo je veliko pomanjkanje premoga. Težave so imeli z ulično razsvetljavo. Prodajali so nadomestke jedi in maščob. To je bilo pravzaprav obdobje začetkov intenzivne industrijske proizvodnje hrane in različnih nadomestkov.

13.1. Glede na besedilo navedite, kako se je pomanjkanje kazalo v prehrani prebivalstva.
13.2. Kaj so oblasti storile s prebivalstvom v neposredni bližini fronte?""",
          ["(1) 13.1 – tri od: primanjkovalo je krompirja; slabši kruh; primesi v živilih; nadomestki jedi in maščob; "
           "industrijska proizvodnja hrane …",
           "(1) 13.2 – ena od: preselile so ga v notranjost; ustanovile so begunska taborišča; država je skrbela za begunce …"]),
        Q(XX, 4, """Med vojno sta nastali dve deklaraciji, ki sta opredelili zahteve južnih Slovanov v Avstro-Ogrski. Majniško deklaracijo so podpisali maja 1917, Krfsko deklaracijo pa julija 1917.

Podpisani poslanci /…/ izjavljajo, da zahtevajo na temelju narodnega načela in hrvaškega državnega prava, naj se vsa ozemlja monarhije, v katerih prebivajo Slovenci, Hrvati in Srbi, združijo pod žezlom habsburško-lotarinške dinastije v samostojno državno telo, ki bodi prosto vsakega narodnega gospostva tujcev in osnovano na demokratični podlagi. Za uresničevanje te zahteve enotnega naroda bomo zastavili vse moči.

1. Država Srbov, Hrvatov in Slovencev, ki so znani tudi pod imenom južni Slovani, bo svobodno neodvisno kraljestvo, z enotnim teritorijem in enotnim državljanstvom. To bo ustavna, demokratična in parlamentarna monarhija pod vodstvom dinastije Karađorđevićev, ki je dokazala, da se po idejah in čustvih ne loči od naroda in da nadvse ceni svobodo in voljo ljudstva.
2. Ta država se bo imenovala: Kraljevina Srbov, Hrvatov in Slovencev, vladar pa: kralj Srbov, Hrvatov in Slovencev.

Obkrožite črko pred izbrano deklaracijo: A MAJNIŠKA DEKLARACIJA · B KRFSKA DEKLARACIJA

14.1. Katera skupina politikov iz Avstro-Ogrske je bila podpisnica deklaracije?
14.2. Pri kom so podpisniki iskali politično pomoč?
14.3. V kateri državi in pod katero dinastijo naj bi po mnenju podpisnikov deklaracije Slovenci živeli po vojni?
14.4. Kakšen je bil odmev deklaracije med Slovenci?""",
          ["(1) 14.1 – A: Jugoslovanski (poslanski) klub; B: Jugoslovanski odbor",
           "(1) 14.2 – A, ena od: pri avstrijski vladi; v deklaracijskem gibanju …; B, ena od: pri silah antante; pri "
           "Kraljevini Srbiji …",
           "(1) 14.3 – A: v (jugoslovanski) državi v okviru Avstro-Ogrske pod Habsburžani (habsburško-lotarinško dinastijo); "
           "B: v Kraljevini Srbov, Hrvatov in Slovencev pod Karađorđevići",
           "(1) 14.4 – A, ena od: poenotila je delovanje slovenskih politikov; sprožila je deklaracijsko gibanje; naletela je "
           "na širok odziv …; B, ena od: postala je podlaga za pogajanja o združevanju; med Slovenci ni imela širokega "
           "odmeva …"]),
        Q(XX, 3, """Po razpadu Avstro-Ogrske je na njenem jugu nastala Država Slovencev, Hrvatov in Srbov. Pri reševanju si pomagajte s sliko 9 v barvni prilogi.

15.1. Navedite ime organa, ki je imel v tej državi neposredno oblast na Slovenskem.
15.2. S katerimi težavami se je soočila ta oblast?
15.3. Pojasnite pomen te države za razvoj slovenske državnosti.""",
          ["(1) 15.1 – Narodna vlada za Slovenijo (Narodna vlada SHS v Ljubljani)",
           "(1) 15.2 – tri od: vzpostavitev reda in novih organov oblasti; preskrba s hrano; zdravstvena oskrba; vračanje "
           "vojakov s front; prehod vojsk čez ozemlje; prodiranje italijanske vojske … (za tri ali dve 1 točka)",
           "(1) 15.3 – ena od: Slovenci so bili prvič omenjeni v imenu države; prvič so dobili narodno vlado; prvič so imeli "
           "slovenske vojaške enote …"],
          slika="Slika 9 (barvna priloga): Kraljevina Srbov, Hrvatov in Slovencev."),
        Q(XX, 3, """Država Slovencev, Hrvatov in Srbov se je s Kraljevino Srbijo hitro združila v Kraljevino Srbov, Hrvatov in Slovencev. Pri reševanju si pomagajte s sliko 9 v barvni prilogi.

Po sklepu sedanjega odbora Narodnega sveta z dne 24. novembra 1918 je posebno odposlanstvo Narodnega sveta dne 1. decembra 1918 ob 8. uri zvečer v slovesni spomenici na prestolonaslednika Aleksandra razglasilo zedinjenje vsega naroda Slovencev, Hrvatov in Srbov v enotno jugoslovansko državo pod vladavino kralja Petra I. oziroma prestolonaslednika Aleksandra kot regenta.

16.1. V katerem mestu je bil dogodek, opisan v besedilu?
16.2. Katera predvojna država, poleg Srbije, je tudi postala del Kraljevine Srbov, Hrvatov in Slovencev?
16.3. Kaj se je po združitvi zgodilo z organi oblasti Države Slovencev, Hrvatov in Srbov?""",
          ["(1) 16.1 – Beograd",
           "(1) 16.2 – Črna gora",
           "(1) 16.3 – ena od: Narodno vijeće v Zagrebu je prenehalo delovati; Narodna vlada za Slovenijo je izgubila "
           "pristojnosti in jo je zamenjala deželna vlada; organi so postali pokrajinski, podrejeni Beogradu …"]),
        Q(XX, 2, """Po 1. svetovni vojni je del slovenskega prebivalstva ostal zunaj nove jugoslovanske države, nekatera sporna ozemlja pa je ta pridobila.

Povežite pojme tako, da na črto v levem stolpcu vpišete ustrezno črko iz desnega stolpca: A plebiscit · B sporazum v Rapallu · C Rudolf Maister · D Trianonska mirovna pogodba

______ izguba Primorske
______ pridobitev Prekmurja
______ izguba južnega dela Koroške
______ pridobitev Maribora in Radgone""",
          ["(2) B; D; A; C"],
          dodatno=STIRI),
        Q(XX, 1, """Največji delež Slovencev zunaj Kraljevine SHS je ostal v Italiji. Odnos do njih se je še poslabšal, ko so oblast v Italiji prevzeli fašisti.

Pojasnite, na kakšne načine so se Slovenci upirali italijanskim poskusom raznarodovanja.""",
          ["(1) dva od: tajne organizacije; TIGR z nasilnimi sredstvi; uničevanje simbolov raznarodovanja; skrivni pouk "
           "slovenščine; širjenje slovenskega tiska iz Jugoslavije …"]),
        Q(XX, 3, """Politične stranke so se ob pripravah na sprejetje ustave Kraljevine SHS razdelile na zagovornice centralizma in zagovornice avtonomije posameznih delov države.

Povežite stališče političnih strank do tega vprašanja tako, da na črto pred stranko v levem stolpcu vpišete ustrezno črko iz desnega stolpca: A avtonomija · C centralizem

______ Jugoslovanska demokratska stranka
______ Komunistična partija Jugoslavije
______ Slovenska ljudska stranka
______ Jugoslovanska muslimanska organizacija
______ Narodna radikalna stranka
______ Hrvaška kmečka stranka""",
          ["(3) C; C; A; A; C; A"],
          dodatno=SEST),
        Q(XX, 1, """Najmočnejša slovenska politična stranka v obdobju med svetovnima vojnama je bila Slovenska ljudska stranka, njen voditelj pa je bil najpomembnejši slovenski politik tega obdobja.

Navedite ime in priimek voditelja Slovenske ljudske stranke, prikazanega na sliki 4.""",
          ["(1) Anton Korošec"],
          slika="Slika 4: portret politika."),
        Q(XX, 2, """Slovenci so v prvi Jugoslaviji živeli v upravnih enotah s sedežem na slovenskem ozemlju. Pri reševanju si pomagajte s sliko 10 v barvni prilogi.

21.1. Navedite ime upravne enote, v kateri so Slovenci živeli pred začetkom 2. svetovne vojne.
21.2. Pojasnite, zakaj so lahko imeli Slovenci jezikovne težave pri komuniciranju s centralnimi oblastmi.""",
          ["(1) 21.1 – Dravska banovina",
           "(1) 21.2 – ena od: uradni jezik je bil (neobstoječi) srbsko-hrvaško-slovenski; centralne oblasti so pisale v "
           "cirilici; uzakonjeni sta bili latinica in cirilica; vsi Slovenci niso znali srbsko ali hrvaško …"],
          slika="Slika 10 (barvna priloga): Kraljevina Jugoslavija."),
        Q(XX, 2, """Zaradi težavnega sporazumevanje med številnimi političnimi strankami, ki so bile večinoma oblikovane po narodnem načelu, je kralj Aleksander Karađorđević sklenil:

Da se ustava kraljevine Srbov, Hrvatov in Slovencev, z dne 28. junija 1921, ukine. Vsi državni zakoni ostanejo v veljavi, dokler se po potrebi z mojim ukazom ne ukinejo. Na isti način se bodo sprejemali v bodoče novi zakoni. Narodna skupščina, izvoljena 11. septembra 1927, se razpušča.

22.1. Kako imenujemo ukrep, opisan v besedilu?
22.2. Pojasnite, kako je hotel kralj utrditi enotno nacionalno zavest državljanov.""",
          ["(1) 22.1 – (šestojanuarska, kraljeva) diktatura",
           "(1) 22.2 – ena od: državo je preimenoval v Kraljevino Jugoslavijo; iz imena so izbrisali narodne oznake; hoteli so "
           "oblikovati enoten jugoslovanski narod; prepovedali so stranke po narodnem načelu; spodbujali so organizacije za "
           "vso državo …"]),
        Q(XX, 5, """V jugoslovanski državi se je slovensko gospodarstvo, tako kmetijstvo kot industrija, znašlo pred novimi izzivi. Pri reševanju si pomagajte s sliko 5 in sliko 11 v barvni prilogi.

Obkrožite črko pred izbrano gospodarsko dejavnostjo: A KMETIJSTVO · B INDUSTRIJA

V obliki krajšega razmišljanja orišite gospodarsko dejavnost, pri čemer upoštevajte te elemente: opišite, v katerih delih Slovenije je ta dejavnost prevladovala; navedite pet panog te gospodarske dejavnosti; pojasnite, na kakšne načine se je vstop v jugoslovansko državo kazal v razvoju dejavnosti; navedite, kakšen delež slovenskega prebivalstva se je v primerjavi z drugimi deli Jugoslavije preživljal s to dejavnostjo, in pojasnite, kako je jugoslovanski carinski sistem vplival na prodajo proizvodov te gospodarske dejavnosti.""",
          ["(1) območje – A, ena od: južni predeli Slovenije; obrobje Panonske nižine; kraji, odmaknjeni od prometnih zvez …; "
           "B, ena od: okolica večjih mest in industrijskih središč; Zasavje; Gorenjska …",
           "(1) panoge – A, pet od: govedoreja; poljedelstvo; vinogradništvo; sadjarstvo; hmeljarstvo; konjereja; ovčereja; "
           "perutninarstvo …; B, pet od: železarstvo; tekstilna; kovinska; kemična; lesna; papirna industrija; gradbeništvo …",
           "(1) vstop v Jugoslavijo – A, dve od: prekinjeni stiki z industrijskimi središči, kamor so prodajali pridelke; "
           "konkurenca cenejših pridelkov z juga; nazadovanje poljščin in živinoreje; cene kmetijskih pridelkov so padale glede "
           "na industrijske …; B, dve od: manj konkurence izdelkov iz nekdanje Avstro-Ogrske; Trst ni bil več izvozno "
           "pristanišče; velik trg s slabo razvito industrijo; hitra rast števila obratov; cene industrijskih izdelkov so rasle "
           "hitreje …",
           "(1) delež prebivalstva – A: s kmetijstvom se je preživljal manjši delež kot v Jugoslaviji; B: z industrijo se je "
           "preživljal večji delež kot v Jugoslaviji",
           "(1) carinski sistem – A, ena od: zaščiteno je bilo cenejše blago z juga države; ovirana je bila prodaja čez mejo "
           "na stare trge …; B, ena od: carinska zaščita je spodbudila rast industrije; omejila je tujo konkurenco …"],
          slika="Slika 5: slikovno gradivo k nalogi. Slika 11 (barvna priloga): slovensko gospodarstvo pred drugo svetovno "
                "vojno."),
        Q(XX, 1, """Čas med obema svetovnima vojnama je bil zaznamovan z ustanovitvijo številnih novih slovenskih kulturnih ustanov.

Navedite vsaj tri slovenske kulturno-znanstvene ustanove, ki so bile ustanovljene v obdobju med obema vojnama.""",
          ["(1) tri od: Univerza v Ljubljani; Akademija znanosti in umetnosti; Narodno gledališče; Narodna galerija; Radio "
           "Ljubljana; Etnografski muzej; Narodna in univerzitetna knjižnica …"],
          slika="Slika 6: diploma o izvolitvi za člana akademije."),
        Q([XIX, XX], 3, """Na črto pred navedenim dogodkom vpišite ustrezno letnico: 1869, 1896, 1919, 1931, 1934, 1939.

______ Izdana je bila ustava Kraljevine Jugoslavije.
______ V atentatu je bil ubit kralj Aleksander.
______ Ustanovljena je bila Banovina Hrvaška.
______ Ustanovljena je bila Jugoslovanska socialdemokratska stranka.
______ Ustanovljena je bila Kranjska industrijska družba.
______ Pod jugoslovansko oblast je prišlo Prekmurje.""",
          ["(3) 1931; 1934; 1939; 1896; 1869; 1919"],
          dodatno=SEST),
    ]),
]

RAZ2 = {
    1: "V času Taaffejeve vlade (1879–1893) je Kranjska dobila slovenskega deželnega predsednika Winklerja in slovensko "
       "večino v deželnem zboru. »Elastiki« so z zmernim popuščanjem dosegali drobne cilje.",
    2: "Narodnonapredna: pravna država, Zedinjena Slovenija, kulturne ustanove (N); katoliška: katoliška načela, kmečko "
       "vprašanje, splošna volilna pravica (K).",
    3: "Na Kranjskem so bili Nemci v večini v Kočevju; na današnjem ozemlju so živeli še Nemci, Italijani in Madžari. "
       "Neoslovani so se naslanjali na Rusijo in povezovanje Slovanov.",
    4: "Člani tajne organizacije Preporod so bili preporodovci; zavzemali so se za Jugoslavijo zunaj Avstro-Ogrske, tudi z "
       "revolucijo.",
    5: "Razvoj Trsta je omogočila južna železnica (1857); slovensko zaledje je dobilo delo, trge in prodajo premoga.",
    6: "Obrati so morali les in oglje zamenjati s premogom; železarstvo sta posodobili Kranjska industrijska družba in "
       "Trboveljska premogokopna družba.",
    7: "Pravilne so B, D in E. Industrija je bila najhitrejša v osrednjem in severnem delu, Idrija ni imela železnice, "
       "vinogradništvo pa je prizadela trtna uš.",
    8: "Kmetije so bile prenaseljene, industrija pa premalo razvita, da bi zaposlila presežek, zato so se ljudje "
       "izseljevali.",
    9: "Egipt – Goriška (aleksandrinke), Vestfalija – Zasavje (rudarji), Trst – Istra, Severna Amerika – Kranjska.",
    10: "Slovenski kulturni razvoj je bil hiter; Slovenska matica je izdajala znanstvena dela in učbenike, v srednjih šolah "
        "pa je prevladovala nemščina (prva slovenska gimnazija je bila škofijska v Šentvidu).",
    11: "Murko je opozoril, da ima slovenščina Biblijo in slovnico že iz 16. stoletja; Dunaj slovenske univerze ni dovolil.",
    12: "Slika prikazuje sarajevski atentat (28. 6. 1914); oblast je omejila svoboščine in stranke ter dala oblast vojski.",
    13: "Primanjkovalo je krompirja in drugih živil, uporabljali so nadomestke; prebivalce ob fronti so izselili v begunska "
        "taborišča.",
    14: "Primer za Majniško deklaracijo: podpisal jo je Jugoslovanski klub, podporo je iskala pri ljudstvu "
        "(deklaracijsko gibanje), državo je predvidevala v okviru habsburške monarhije in doživela širok odziv. Krfska: "
        "Jugoslovanski odbor, antanta in Srbija, Kraljevina SHS pod Karađorđevići.",
    15: "Na Slovenskem je vladala Narodna vlada v Ljubljani; spopadala se je s preskrbo, vračanjem vojakov in italijanskim "
        "prodiranjem. Slovenci so tedaj prvič imeli svojo vlado.",
    16: "Zedinjenje so razglasili v Beogradu; poleg Srbije se je pridružila Črna gora, organi Države SHS pa so bili "
        "ukinjeni ali podrejeni Beogradu.",
    17: "Primorska – Rapallo (B), Prekmurje – Trianon (D), Koroška – plebiscit (A), Maribor – Maister (C).",
    18: "Primorci so se upirali s tajnimi društvi, TIGR, skrivnim poukom in tihotapljenjem knjig.",
    19: "Centralizem: JDS, KPJ, radikali (C); avtonomija: SLS, JMO, HSS (A).",
    20: "Voditelj SLS je bil Anton Korošec.",
    21: "Slovenci so živeli v Dravski banovini; uradni jezik je bil »srbsko-hrvaško-slovenski«, pogosto v cirilici.",
    22: "To je šestojanuarska diktatura (1929); kralj je državo preimenoval v Jugoslavijo in prepovedal narodne stranke.",
    23: "Primer za industrijo: zgoščena je bila v Zasavju, na Gorenjskem in okrog mest; panoge so bile železarska, "
        "tekstilna, lesna, papirna in kemična; v Jugoslaviji je dobila velik trg brez konkurence; z industrijo se je "
        "preživljal večji delež kot drugod; carine so jo varovale pred tujo konkurenco.",
    24: "Med vojnama so nastali Univerza v Ljubljani (1919), Narodna galerija, Radio Ljubljana in SAZU (1938).",
    25: "Oktroirana ustava 1931, atentat 1934, Banovina Hrvaška 1939, JSDS 1896, KID 1869, Prekmurje 1919.",
}
