# Zgodovina, jesenski rok 2022, 1. izpitni dan (M222-511-1-1, M222-511-1-2, navodila M222-511-1-3)
LETO = 2022
ROK = "jesenski"
DATUM = "27. avgust 2022"
RIC = {
    "pola1": "https://www.ric.si/mma/M222-511-1-1.pdf/2023040312531319/?m=1680519193",
    "pola2": "https://www.ric.si/mma/M222-511-1-2.pdf/2023040312531413/?m=1680519194",
    "ocenjevanje": "https://www.ric.si/mma/M222-511-1-3.pdf/2023040312532347/?m=1680519203",
}

STIRI = "Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka."
SEST = "Za šest pravilnih rešitev 3 točke, za pet ali štiri 2 točki, za tri ali dve 1 točka."

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 1: Obča zgodovina
# ---------------------------------------------------------------------------------------------------------------
POLA1 = [
    R("Vzpon meščanstva in uveljavitev parlamentarizma", [
        Q(SREDNJI, 3, """V 18. stoletju se je razvilo razsvetljenstvo, filozofsko-kulturno gibanje.

1.1. Navedite tri predstavnike francoskega razsvetljenstva.
1.2. Pojasnite, za katere ideje se je zavzemalo razsvetljenstvo.
1.3. Opišite, kakšen je bil pogled razsvetljencev na vlogo posameznika v družbi.""",
          ["(1) 1.1 – tri od: Diderot; Montesquieu; Voltaire; d'Alembert; Rousseau; Condorcet",
           "(1) 1.2 – dve od: naravne pravice; razum; delitev oblasti; suverenost ljudstva; verska strpnost; izobrazba …",
           "(1) 1.3 – ena od: Pravice posameznika temeljijo na naravnem pravu; vsak naj bo osebno svoboden in ima pravico do "
           "življenja in lastnine. …"]),
        Q(SREDNJI, 3, """Med 16. in 18. stoletjem je Severno Ameriko zajelo evropsko priseljevanje. Pri reševanju si pomagajte s sliko 4 v barvni prilogi.

Povežite območje v Severni Ameriki z evropsko državo, ki je nadzirala to območje, tako da na črto pred levim stolpcem vpišete ustrezno črko iz desnega stolpca: A španska posest · B angleška posest · C francoska posest

______ območje Albanyja
______ območje Quebeca
______ območje San Diega
______ območje Missourija
______ območje New Yorka
______ območje El Pasa""",
          ["(3) B; C; A; C; B; A"],
          dodatno=SEST,
          slika="Slika 4 (barvna priloga): kolonije v Severni Ameriki."),
        Q(SREDNJI, 2, """Temelji za oblikovanje Združenih držav Amerike so bili postavljeni 4. julija 1776.

Za samoumevne štejemo tele resnice: da so po rojstvu vsi ljudje enaki; da jim je Stvarnik dal določene neodtujljive pravice, med njimi življenje, svobodo in prizadevanje za srečo; da so bile za zavarovanje teh pravic med ljudmi uvedene vlade, pooblastila vlad pa izvirajo iz privoljenja vladavin; da je takrat, kadar katerakoli vladavina začne škodovati tem ciljem, pravica ljudstva, da jo spremeni ali odpravi ter postavi novo ...

3.1. Kako se imenuje dokument, katerega odlomek je zapisan v besedilu?
3.2. Pojasnite, kako se je v Združenih državah Amerike uresničevalo načelo delitve oblasti.""",
          ["(1) 3.1 – Deklaracija o neodvisnosti",
           "(1) 3.2 – Oblast je razdeljena na zakonodajno, izvršno in sodno vejo."]),
        Q(SREDNJI, 3, """»Ancien regime« je označeval francoski politični in družbeni sistem z velikimi političnimi in družbenimi razlikami.

4.1. S pomočjo slike 1 naštejte predstavljene stanove francoske družbe.
4.2. Navedite, po čem so se stanovi razlikovali med seboj.
4.3. Pojasnite, zakaj se je stan, ki ga na karikaturi predstavlja »možak s palico«, čutil zapostavljenega v tej ureditvi.""",
          ["(1) 4.1 – prvi stan (duhovščina), drugi stan (plemstvo), tretji stan (vsi ostali)",
           "(1) 4.2 – dve od: privilegiji; lastništvo zemlje; politične pravice; višina davkov",
           "(1) 4.3 – ena od: Tretji stan je bil večina prebivalstva in je plačeval večino davkov, a je bil brez političnih "
           "pravic in privilegijev. …"],
          slika="Slika 1: karikatura stanovske države."),
        Q(SREDNJI, 3, "Francoska revolucija je prinesla obračun z absolutizmom in nove politične ureditve v Franciji.\n\n"
                      "Obkrožite črke pred tremi pravilnimi trditvami.",
          ["(1) A", "(1) D", "(1) E"],
          izbire=["Leta 1789 je Ludvik XVI. po 175 letih sklical državne stanove.",
                  "Napad na Bastiljo 14. julija je temeljni vzrok za začetek francoske revolucije.",
                  "Temeljna zahteva narodne skupščine ob ustanovitvi je bila uvedba republike.",
                  "Revolucionarji so za ohranitev reda ustanovili narodno gardo.",
                  "Deklaracija o pravicah človeka in državljana je uvod v ustavo.",
                  "Leta 1793 je Francija postala ustavna monarhija."]),
        Q(SREDNJI, 2, """Leta 1792 je v narodni skupščini Jacques Danton spregovoril o težavah republike:

Plat zvona, ki jo bomo bili, ne bo znak za preplah, temveč znak za napad na sovražnike domovine. Da jih premagamo, potrebujemo drznost, spet drznost in vedno drznost: in Francija bo rešena.

6.1. S pomočjo besedila navedite, kako se je na zunanji pritisk odzvala Francija.
6.2. Pojasnite, zakaj se je proti Franciji oblikovala koalicija evropskih držav.""",
          ["(1) 6.1 – ena od: Napovedala je vojno / napadla sovražne države; začele so se koalicijske vojne.",
           "(1) 6.2 – ena od: Vladarji so se bali širjenja revolucije in njenih idej. …"]),
        Q(XIX, 1, "Čas francoske revolucije je izkoristil Napoleon Bonaparte, ki se je leta 1804 okronal za francoskega "
                  "cesarja.\n\nNavedite pridobitve francoske revolucije, ki jih je Napoleon uzakonil v Civilnem zakoniku.",
          ["(1) tri od: enakost pred zakonom; svoboda posameznika; ločitev Cerkve od države; svoboda lastnine; odprava "
           "fevdalne družbe; svoboda vesti …"]),
        Q(XIX, 2, """Po zasedbi cesarskega prestola se je Napoleon usmeril v graditev imperija. Pri reševanju si pomagajte s sliko 5 v barvni prilogi.

8.1. Naštejte štiri evropske države, ki jih Napoleon ni osvojil.
8.2. Pojasnite, kako je Napoleon poskušal zlomiti odpor Anglije.""",
          ["(1) 8.1 – štiri od: Velika Britanija in Irska; Rusija; Osmanska država; Avstrijsko cesarstvo; Švedska; Norveška in "
           "Danska",
           "(1) 8.2 – S celinsko zaporo (trgovinsko blokado) je hotel gospodarsko oslabiti Anglijo."],
          slika="Slika 5 (barvna priloga): Napoleonova osvajanja."),
        Q(XIX, 3, """Leta 1814 je Dunaj za več kot pol leta postal politično in kulturno središče Evrope.

Rusija s svojo avtokratsko tradicijo, ki jo je poosebljal car Aleksander I.; liberalna Anglija z že razvitimi demokratičnimi tradicijami in institucijami; /…/; Avstrija, najbolj poliglotska, najbolj ranljiva in zato najbolj konservativna med vsemi evropskimi velesilami; Prusija s stalnim občutkom, da je nobena od drugih sil ne spoštuje v tisti meri, kot bi to po njenem mnenju zaslužila ...

9.1. Navedite države, ki so imele vodilno vlogo na dunajskem kongresu.
9.2. Zapišite, katera načela so zagovarjale vodilne sile na dunajskem kongresu.
9.3. Pojasnite, zakaj je bila ustanovljena Sveta aliansa.""",
          ["(1) 9.1 – tri od: Avstrija; Rusija; Velika Britanija; Prusija",
           "(1) 9.2 – dve od: obnova starega reda (restavracija); zatiranje revolucij; razmere pred revolucijo; legitimnost "
           "starih dinastij; ravnotežje moči",
           "(1) 9.3 – ena od: za trajni mir v Evropi; za obrambo Evrope pred revolucionarnimi zahtevami v imenu krščanstva in "
           "legitimnosti …"]),
        Q(XIX, 4, """V 19. stoletju so na družbeni, politični in gospodarski red evropskih držav vplivale tri velike ideologije.

Kaj natančno je bil liberalizem ni mogoče zanesljivo ugotoviti; španski častnik, ki se je upiral absolutizmu Ferdinanda II., je imel gotovo drugačne cilje kakor angleški whig, ki je hotel spremeniti sestavo spodnjega doma; nemški burš, ki je zahteval nemško enotnost na konstitucionalni podlagi, se je znatno razlikoval od ruskega plemiča, ki je hotel odpraviti tlačanstvo. Kljub temu pa je bil vsem skupen klic po svobodi, ki so jo večinoma razumeli kot osebno svobodo – svobodo zbiranja, govora, tiska – in kot osvoboditev od državne samovolje ...

Skupni učinek čvrstih oblastniških računov, želje po uveljavitvi krepkih avtoritet v notranjosti in varnosti pred spet oživelo francosko hegemonijo ali po brzdanju ruske želje po njej je bil red, ki je bil z vidika ravnotežja in avtoritete stabilnejši od reda pred francosko revolucijo.

Obkrožite črko pred izbrano ideologijo 19. stoletja: A LIBERALIZEM · B KONZERVATIVIZEM

10.1. Katera je ključna značilnost ideologije v odnosu do družbenega reda?
10.2. Navedite dve državi, ki sta pripadali temu bloku.
10.3. Zapišite, za kaj si je ideologija prizadevala na področju vladanja.
10.4. Pojasnite, kakšen je bil odnos ideologije do religije.""",
          ["(1) 10.1 – A, ena od: družbene spremembe; ustava; red na podlagi državljanske enakosti; osebna svoboda …; B, ena "
           "od: ohranitev obstoječega reda; obnova reda pred revolucijo; stanovska ureditev; monarhično načelo …",
           "(1) 10.2 – A: Velika Britanija in Francija; B: dve od Rusija, Avstrijsko cesarstvo, Prusija",
           "(1) 10.3 – A, ena od: ustavna monarhija; delitev oblasti na zakonodajno, izvršno in sodno …; B, ena od: monarhija; "
           "legitimnost vladarjev; oblast izhaja iz tradicije …",
           "(1) 10.4 – A, ena od: ločitev Cerkve od države; vera je zasebna stvar …; B, ena od: krščanska država; javni pomen "
           "religije; vpliv Cerkve na posvetne zadeve …"]),
        Q(XIX, 2, """V prvi polovici 19. stoletja so se kljub delovanju Svete alianse v Evropi začela številna narodna in liberalna gibanja. Pri reševanju si pomagajte s sliko 6 v barvni prilogi.

11.1. Naštejte pet držav, v katerih je med letoma 1815 in 1830 prišlo do revolucije.
11.2. Pojasnite, kakšne posledice je julijska revolucija v Franciji prinesla Evropi.""",
          ["(1) 11.1 – pet od: Portugalska; Španija; Francija; Velika Britanija; Osmanska država; Avstrijsko cesarstvo; Rusija; "
           "Kraljestvo obeh Sicilij; Nizozemska; Srbija",
           "(1) 11.2 – ena od: val revolucij v Evropi; ponekod politične reforme, drugje represija; poraz načela "
           "legitimnosti …"],
          slika="Slika 6 (barvna priloga): revolucije v Evropi."),
        Q(XIX, 2, """Osmanska država je v 19. stoletju doživljala globoko krizo, ki so jo posamezni narodi poskušali izkoristiti za osamosvojitev izpod osmanske oblasti.

Povežite v pravilne pare tako, da na črto v levem stolpcu vpišete ustrezno črko iz desnega stolpca: A prvi srbski upor · B drugi srbski upor

______ 1804
______ Miloš Obrenović
______ 1815
______ Đorđe Petrović Karađorđe""",
          ["(2) A; B; B; A"],
          dodatno=STIRI),
    ]),
    R("Od nacionalnih gibanj do prve svetovne vojne", [
        Q(XIX, 3, """Narodna in liberalna gibanja so dosegla vrhunec v revolucionarnem letu 1848. Marca 1848 je revolucija zajela tudi Avstrijsko cesarstvo.

Starega kanclerja so tako rekoč pustili na cedilu in ni imel druge izbire, kot da je odstopil. Za človeka, ki je devetintrideset let vodil zunanjo politiko monarhije, je prišel čas osamljenosti. Cesarska družina se ni več zmenila zanj in na pot v izgnanstvo se je lahko odpravil le s pomočjo svojega starega prijatelja barona Rotschilda, ki je poskrbel za to, da je dobil denar.

13.1. Kakšno usodo je doživel Metternich ob izbruhu marčne revolucije na Dunaju?
13.2. Navedite dve družbeni skupini, ki sta sodelovali v marčni revoluciji.
13.3. Pojasnite, kaj je določal zakon o zemljiški odvezi.""",
          ["(1) 13.1 – ena od: odstopil je; zbežal je z Dunaja; cesar ga je odslovil",
           "(1) 13.2 – dve od: meščani; delavci; študenti",
           "(1) 13.3 – Fevdalizem je bil odpravljen ob plačilu odškodnine."]),
        Q(XIX, 3, "Od začetka 19. stoletja so se v posameznih evropskih državah začele sprejemati ustave.\n\nObkrožite "
                  "črke pred tremi pravilnimi trditvami.",
          ["(1) B", "(1) C", "(1) F"],
          izbire=["Znotraj Nemške zveze sta imeli leta 1830 zgolj dve državi ustavo.",
                  "Francija je svojo prvo ustavo dobila leta 1791.",
                  "Ustava lahko omogoča izvedbo volitev, ki so temelj za uvedbo parlamentarizma.",
                  "Ustava na Saškem se je zgledovala po nizozemski ustavi.",
                  "Pred letom 1848 je ustavo dobila tudi Rusija.",
                  "Belgija je dobila svojo ustavo, ko se je rešila nizozemske nadoblasti."]),
        Q(XIX, 2, """Pomemben mejnik v procesu združevanja Nemčije je bila izvolitev Bismarcka za ministrskega predsednika Prusije. Pri reševanju si pomagajte s sliko 7 v barvni prilogi.

15.1. Navedite dve državi, s katerima se je Bismarck zapletel v vojaški spopad v procesu združevanja Nemčije.
15.2. Pojasnite, kakšne posledice je imela za nemški narod francosko-pruska vojna.""",
          ["(1) 15.1 – dve od: Danska; Avstrijsko cesarstvo; Francija",
           "(1) 15.2 – ena od: Nastalo je Nemško cesarstvo z nemškim cesarjem; Nemčija je pridobila Alzacijo in Loreno; "
           "razglasitev v Versaillesu je okrepila francoski revanšizem. …"],
          slika="Slika 7 (barvna priloga): združitev Nemčije."),
        Q(XIX, 1, "Bismarckova politika ni bila usmerjena zgolj proti zunanjim sovražnikom, ampak tudi proti nekaterim "
                  "notranjim silam.\n\nZapišite, proti komu so bili naperjeni ukrepi kulturnega boja.",
          ["(1) proti katoliški Cerkvi"],
          slika="Slika 2: karikatura kulturnega boja (Kulturkampf)."),
        Q(XIX, 2, """Vodilno vlogo v procesu združevanja Italije je imelo kraljestvo Piemont-Sardinija.

Viktor Emanuel II. je bil junaški, pravičen in velikodušen kralj. V času njegovega vladanja je Italija postala svobodna in neodvisna država. Zato so ga imenovali tudi »oče domovine«. Po njegovi kratki bolezni ga je italijansko ljudstvo objokovalo. V stalen spomin na svojega prvega kralja so hvaležni Italijani postavili v Rimu veličasten spomenik.

17.1. Navedite vladarja, ki je bil zaslužen za združitev Italije.
17.2. Pojasnite, zakaj je ravno Piemont prevzel vodilno vlogo v procesu združevanja Italije.""",
          ["(1) 17.1 – Viktor Emanuel II.",
           "(1) 17.2 – ena od: bil je ustavna monarhija; gospodarsko najrazvitejši; imel pogodbe o svobodni trgovini; veliko "
           "vlagal v železnice …"]),
        Q(XIX, 2, """Prva faza vladavine Franca Jožefa je bila v znamenju Bachovega absolutizma.

18.1. Kako še drugače imenujemo obdobje Bachovega absolutizma?
18.2. Pojasnite, kako se je Bachov absolutizem kazal v gospodarskem razvoju.""",
          ["(1) 18.1 – neoabsolutizem",
           "(1) 18.2 – ena od: gospodarski liberalizem / svoboda; odprava carin med Avstrijo in Ogrsko; odprava cehov; "
           "dokončanje južne železnice …"]),
        Q(XIX, 5, """V drugi polovici 19. stoletja je prihajalo do številnih sprememb, toda dve evropski državi, Rusija in Avstro-Ogrska, sta uvajanje sprememb zavračali. Pri reševanju si pomagajte z besediloma in s sliko 8 v barvni prilogi.

Videnje Taaffeja v odnosu države do posameznih narodov:
Že večkrat sem izjavil, da se v Avstriji ne sme pritiskati ob zid nobenega naroda. To je temelj moje politike. Toda praktičnega izvajanja nacionalne enakopravnosti ne gre razumeti tako, kot da naj bi za nacionalni razvoj vseh narodov te državne polovice uporabljali enaka sredstva in doprinašali enake žrtve. Predstavljajte si, prosim: oče ima več sinov različnih starosti. Vse enako možno ljubi. Miza je pogrnjena za vse, toda vsi ne potrebujejo za svoj zdravi razvoj vseh jedi in v enaki količini.

Vojna velikih sil na Daljnem Krimu je prizadevala tudi naše kraje. Ljudje so jo najbolj občutili skozi pomanjkanje hrane in draginjo, nekateri pa so znali iz potreb za oskrbovanje vojske potegniti tudi dobiček. /.../ Krimsko vojno, prvi vojni spopad med evropskimi silami po Napoleonovem padcu, so povzročile osvojevalne težnje ruskega carja Nikolaja I. po turškem imperiju. Car je svoje zahteve skušal zakriti z versko preobleko in je januarja 1853 zahteval pravice pravoslavne Cerkve v svetih krajih v Palestini ter sultanovo priznanje, da je Rusija zaščitnica vseh podložnikov krščanske vere in slovanskega porekla.

Obkrožite črko pred izbrano državo: A AVSTRO-OGRSKA · B RUSIJA

V obliki krajšega razmišljanja naštejte štiri narode, ki so živeli v tej multinacionalni državi, navedite vladarja, ki je državi vladal ob koncu 19. stoletja, pojasnite, kakšen je bil odnos države do manjšinskih narodov, pojasnite, kakšne spremembe je država doživela na gospodarskem področju v drugi polovici 19. stoletja, in zapišite eno pomembnejšo vojno, v katero je bila država vpletena v tem obdobju.""",
          ["(1) štirje narodi – A: štirje od Avstrijci / Nemci, Hrvati, Slovenci, Madžari, Čehi, Poljaki, Moravani …; B: štirje "
           "od Rusi, Belorusi, Ukrajinci, Litvanci, Latvijci, Estonci, Finci …",
           "(1) vladar – A: Franc Jožef; B: Nikolaj II.",
           "(1) odnos do manjšin – A, ena od: zapostavljanje manjših narodov in pritisk na nenemške in nemadžarske narode; "
           "manjši narodi so zahtevali vsaj jezikovno enakopravnost …; B, ena od: avtokracija je zatirala neruske narode in "
           "jim ni priznavala pravic …",
           "(1) gospodarske spremembe – A, dve od: hitra industrializacija; pomorska sila; gospodarski liberalizem; Trst kot "
           "glavno pristanišče; dokončanje južne železnice …; B, dve od: odprava tlačanstva; modernizacija; gradnja "
           "železnic; izvoz žita; železarstvo v Ukrajini …",
           "(1) vojna – A, ena od: italijansko-avstrijska vojna; avstrijsko-pruska vojna; B, ena od: krimska vojna; "
           "rusko-turška vojna"],
          slika="Slika 8 (barvna priloga): Evropa konec 19. stoletja."),
        Q(XIX, 2, """Leta 1870 je bila v Franciji uvedena tretja republika, kljub temu so se težave Francije nadaljevale.

20.1. Kaj je poskušala vzpostaviti pariška komuna v času svojega delovanja?
20.2. S pomočjo slike 3 zapišite, kakšno usodo je doživela pariška komuna.""",
          ["(1) 20.1 – ena od: socialno pravičen sistem; splošna oborožitev ljudstva; tovarne v rokah delavcev; enakopravnost "
           "žensk",
           "(1) 20.2 – Vojska jo je v »krvavem tednu« zatrla."],
          slika="Slika 3: pariška komuna."),
        Q(XIX, 2, """Velika Britanija se je v viktorijanski dobi pospešeno industrializirala in postala imperialistična velesila, o čemer priča izjava Cecila Rhodesa:

Samo pomislite na vse te zvezde, ki jih vsako noč vidite nad sabo, na te širne svetove, ki jih nikoli ne bomo mogli doseči. Če bi mogel, bi aneksiral tudi planete. O tem pogosto razmišljam. Prav žalosten postanem, ko jih vidim tako jasno, pa vendar so tako oddaljeni.

21.1. S pomočjo besedila pojasnite, kakšne kolonialne interese je imela Velika Britanija.
21.2. S pomočjo slike 9 v barvni prilogi navedite tri kolonije, ki jih je upravljala Velika Britanija.""",
          ["(1) 21.1 – Želela je čim bolj razširiti imperij in zavladati še neobvladanim delom sveta.",
           "(1) 21.2 – tri od: Ciper; Indija; Egipt; Kenija; Rodezija; Uganda; Sudan; Bocvana …"],
          slika="Slika 9 (barvna priloga): kolonialna razdelitev sveta."),
        Q(XIX, 1, "Leta 1901 je E. Arnaud v listu Independance Belge prvič uporabil besedo pacifizem.\n\nRazložite, kaj "
                  "pomeni pacifizem.",
          ["(1) Pacifizem je prizadevanje za mirno reševanje sporov med državami."]),
        Q(XIX, 2, """Osmanska država se je v 19. stoletju ukvarjala z notranjimi in zunanjepolitičnimi težavami.

Ruski car Nikolaj I. je v pogovoru z britanskim veleposlanikom dejal; »Imamo bolnega moža v naročju. Bila bi sreča, če bi nam nekega dne odpadel.« Car se je pri izrazu »bolni mož« navezoval na turškega sultana Abdula Medžida I., ampak je izrek kasneje prišel v veljavo za celotno Osmansko cesarstvo.

23.1. S pomočjo besedila navedite, kakšno poimenovanje se je uveljavilo za Osmansko cesarstvo.
23.2. Pojasnite, kakšne interese je imela Avstro-Ogrska na Balkanu.""",
          ["(1) 23.1 – »bolnik ob Bosporju« (bolni mož)",
           "(1) 23.2 – ena od: Balkan je bil njeno interesno območje; hotela je obdržati upravo nad nekaterimi ozemlji, zlasti "
           "Bosno in Hercegovino. …"]),
        Q(XIX, 2, """Imperialistične velesile so svoj vpliv v svetu širile s pomočjo vojske, zato so vojsko na prehodu iz 19. v 20. stoletje poskušale čim bolj okrepiti.

Preglednica 1: bojne ladje in stroški za vojno mornarico (v milijonih britanskih funtov, preračunano na današnje cene)
Velesila | Število bojnih ladij | Stroški za vojno mornarico
Nemško cesarstvo | 24 | 10,7
Avstro-Ogrska | 7 | 2,3
Italija | 3 | 4,7
Francija | 17 | 11,7
Rusija | 22 | 11,9
Velika Britanija | 39 | 36,8
Osmanska država | 1 | 0,5

24.1. S pomočjo preglednice 1 navedite štiri države, ki so najbolj krepile svojo mornarico.
24.2. Pojasnite, zakaj so države vlagale toliko denarja v mornarico.""",
          ["(1) 24.1 – Velika Britanija, Rusija, Francija, Nemško cesarstvo",
           "(1) 24.2 – ena od: Menile so, da se bo vojna in prihodnost velesil odločala na morju; močna mornarica je bila "
           "znak velesile. …"]),
        Q([SREDNJI, XIX], 3, """Naštetim dogodkom dodajte ustrezno letnico: 1773, 1793, 1804, 1821, 1830, 1867.

______ Izšla je knjiga Kapital nemškega filozofa in političnega teoretika Karla Marxa.
______ Kralja Ludvika XVI. so usmrtili z giljotino.
______ Izbruhnil je bojkot kolonistov proti davku na čaj, imenovan bostonska čajanka.
______ Organiziran je bil kongres predstavnikov Svete alianse v Ljubljani.
______ Napoleon se je okronal za francoskega cesarja.
______ Belgija se je uprla nizozemski nadoblasti.""",
          ["(3) 1867; 1793; 1773; 1821; 1804; 1830"],
          dodatno=SEST),
    ]),
]

RAZ1 = {
    1: "Francoski razsvetljenci so bili npr. Voltaire, Montesquieu in Rousseau. Zavzemali so se za razum, naravne pravice, "
       "delitev oblasti in strpnost; posameznik naj bi bil svoboden in imel pravico do življenja in lastnine.",
    2: "Albany in New York sta bila angleška (B), Quebec in Missouri francoska (C), San Diego in El Paso španska (A).",
    3: "Odlomek je iz Deklaracije o neodvisnosti (1776); v ZDA je oblast razdeljena na kongres, predsednika in sodišča.",
    4: "Karikatura prikazuje duhovščino, plemstvo in tretji stan. Stanovi so se razlikovali po privilegijih, zemlji in "
       "davkih. Tretji stan je nosil davke brez političnih pravic.",
    5: "Pravilne so A, D in E. Napad na Bastiljo je bil začetek (ne vzrok) revolucije, skupščina je sprva hotela ustavno "
       "monarhijo, leta 1793 pa je bila Francija že republika.",
    6: "Francija je na pritisk odgovorila z vojno, monarhije pa so se povezale, ker so se bale širjenja revolucije.",
    7: "Civilni zakonik je ohranil enakost pred zakonom, osebno svobodo, lastnino in ločitev Cerkve od države.",
    8: "Napoleon ni osvojil Britanije, Rusije, Osmanske države in Švedske; Britanijo je hotel zlomiti s celinsko zaporo.",
    9: "Na kongresu so odločale Avstrija, Rusija, Britanija in Prusija po načelih legitimnosti, restavracije in ravnotežja. "
       "Sveta aliansa je branila stari red pred revolucijami.",
    10: "Primer za liberalizem: zahteval je spremembe, ustavo in osebno svobodo; tak tabor sta bili Britanija in Francija; "
        "zagovarjal je ustavno monarhijo z delitvijo oblasti in ločitev Cerkve od države. Konzervativizem: ohranitev "
        "starega reda, Rusija, Avstrija, Prusija, legitimna monarhija, krščanska država.",
    11: "Revolucije so bile npr. v Španiji, na Portugalskem, v Franciji, Neapelju in Srbiji. Julijska revolucija 1830 je "
        "sprožila nov val revolucij in porazila načelo legitimnosti.",
    12: "Prvi srbski upor (1804) je vodil Karađorđe (A), drugega (1815) Miloš Obrenović (B).",
    13: "Metternich je moral odstopiti in zbežati. V revoluciji so sodelovali meščani, delavci in študenti. Zemljiška "
        "odveza je odpravila fevdalna bremena proti odškodnini.",
    14: "Pravilne so B, C in F. Leta 1830 je imelo ustavo več nemških držav, saška ustava se je zgledovala po belgijski, "
        "Rusija pa pred 1848 ustave ni dobila.",
    15: "Bismarck se je vojskoval z Dansko, Avstrijo in Francijo. Po francosko-pruski vojni je nastalo Nemško cesarstvo, ki "
        "je dobilo Alzacijo in Loreno.",
    16: "Kulturni boj je bil usmerjen proti katoliški Cerkvi.",
    17: "Italijo je združil Viktor Emanuel II. Piemont je vodil, ker je imel ustavo, razvito gospodarstvo in železnice.",
    18: "Bachov absolutizem imenujemo tudi neoabsolutizem; v gospodarstvu je uvedel liberalizem, odpravil cehe in carine z "
        "Ogrsko.",
    19: "Primer za Avstro-Ogrsko: v njej so živeli Nemci, Madžari, Čehi, Poljaki, Slovenci in Hrvati; vladal je Franc Jožef; "
        "manjši narodi so bili zapostavljeni; država se je industrializirala, Trst je postal glavno pristanišče; bojevala "
        "se je s Prusijo (1866). Rusija: Nikolaj II., rusifikacija, odprava tlačanstva, železnice, krimska vojna.",
    20: "Pariška komuna je hotela socialno pravično družbo in delavske tovarne, a jo je vojska zatrla v krvavem tednu.",
    21: "Britanija je hotela čim večji imperij; upravljala je npr. Indijo, Egipt in Kenijo.",
    22: "Pacifizem je prizadevanje za mirno reševanje sporov.",
    23: "Osmansko cesarstvo so imenovali »bolnik ob Bosporju«. Avstro-Ogrska je na Balkanu hotela obdržati BiH in svoj vpliv.",
    24: "Največ so v mornarico vlagale Britanija, Rusija, Francija in Nemčija, ker so verjele, da se bo vojna odločala na "
        "morju.",
    25: "Kapital 1867, usmrtitev Ludvika XVI. 1793, bostonska čajanka 1773, ljubljanski kongres 1821, Napoleon cesar 1804, "
        "belgijska vstaja 1830.",
}

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 2: Narodna zgodovina
# ---------------------------------------------------------------------------------------------------------------
POLA2 = [
    R("Razvoj zgodovinskih dežel in Slovenci", [
        Q(SREDNJI, 2, """Po propadu Samove plemenske zveze so Alpski Slovani oblikovali prvo slovansko kneževino, ki je ohranila samostojnost do okoli leta 743. Pri reševanju si pomagajte s sliko 2 v barvni prilogi.

1.1. Kdo so bili sosedje Alpskih Slovanov, ki so ogrožali njihovo samostojnost?
1.2. Pojasnite, zakaj so Alpski Slovani izgubili zunanjo samostojnost.""",
          ["(1) 1.1 – Avari / Obri",
           "(1) 1.2 – ena od: Proti Avarom so potrebovali bavarsko pomoč, ki je pomenila priznanje bavarske / frankovske "
           "nadoblasti. …"],
          slika="Slika 2 (barvna priloga): Alpski Slovani v 7. in 8. stoletju."),
        Q(SREDNJI, 2, """Karantanska družba je bila razslojena. Posebne ugodnosti so uživali kosezi.

Koseška oborožena sila je bila temelj knežje oblasti, sporno pa je, ali so kosezi pripadali plemstvu ali knežji »družini«. Kot t. i. politično ljudstvo so kosezi odločali pri volitvah ali ustoličevanju novega kneza na Krnskem gradu (vsaj pred začetkom 9. stoletja). Po uvedbi fevdalizma po začetku 9. stoletja je bil del kosezov vključen v razvoj plemstva, večinoma pa so kot poseben sloj ostali tesno povezani z vojvodo oz. mejnim grofom.

2.1. Navedite dva privilegija, ki so ju uživali kosezi v karantanski družbi.
2.2. Katero znamenje oblasti je bilo povezano z ustoličevanjem karantanskih knezov?""",
          ["(1) 2.1 – dva od: sodelovanje pri izbiri in ustoličevanju kneza; lastno pravo in sodstvo; odločanje pri volitvah",
           "(1) 2.2 – knežji kamen"]),
        Q(SREDNJI, 1, "S slovansko naselitvijo vzhodnoalpskega prostora se je pričelo obdobje kolonizacije, ki je vrh "
                      "dosegla med 10. in 12. stoletjem.\n\nPojasnite, s kakšnim namenom se je izvajala kolonizacija na "
                      "slovenskih tleh.",
          ["(1) ena od: za pridobivanje in povečanje obdelovalnih površin; za večje dohodke zemljiških gospodov (nastanek "
           "zemljiških gospostev) …"]),
        Q(SREDNJI, 2, """Poleg Karantanije je bila za Franke strateško pomembna tudi Spodnja Panonija.

Povežite imena posameznikov, ki so bili dejavni na ozemlju Spodnje Panonije, z njihovo vlogo tako, da na črto v levem stolpcu vpišete ustrezno črko iz desnega stolpca: A Pribina · B Kocelj · C Ciril · D Rastislav

______ spodnjepanonski (samostojni) knez
______ velikomoravski knez
______ škof sirmijske škofije
______ frankovski mejni grof""",
          ["(2) B; D; C; A"],
          dodatno=STIRI),
        Q(SREDNJI, 4, """Na slovenskem ozemlju so se postopoma oblikovale dežele in s tem deželna zavest.

Ko je deželni zbor razpisan in so komisarji s pooblastilom ter instrukcijo na poti, preverimo odzivnost deželnih stanov. Knez je v razpisu deželnega zbora izrazil pričakovanje, da se bodo povabljeni srečanja z njim oziroma komisarji zanesljivo udeležili. Neposlušnim je obljubil kazen. Prihod na zbor ni bil samo pravica deželanov, ampak – poudarili smo že večkrat – bila je njihova dolžnost. Z dedno prisego so obljubili, »da bodo posploševali koristi deželnega kneza in odvračali škodo, da bodo zvesti in poslušni.

Obkrožite črko pred izbrano slovensko deželo: A KOROŠKA · B ŠTAJERSKA

5.1. Navedite najpomembnejšo plemiško rodbino do prihoda Habsburžanov na to ozemlje.
5.2. V katerem kraju je bil sedež deželnega kneza?
5.3. S kom so se Habsburžani zapletli v boj za prevlado nad to deželo v 13. stoletju?
5.4. Pojasnite, kako je v deželi vladal deželni knez.""",
          ["(1) 5.1 – ena od: Traungavci / Otokarji; Eppensteini; Spanheimi",
           "(1) 5.2 – A: Celovec; B: Gradec",
           "(1) 5.3 – s češkim kraljem Otokarjem II. Přemyslom",
           "(1) 5.4 – dve od: s pomočjo deželnih stanov in deželnega zbora, ki ga je sklical vsaj enkrat letno; spoštoval je "
           "deželne privilegije; imel je sodno in upravno oblast …"]),
        Q(SREDNJI, 3, "Med plemiškimi rodbinami so pomembno vlogo imeli Celjski grofje.\n\nObkrožite črke pred tremi "
                      "pravilnimi trditvami.",
          ["(1) C", "(1) D", "(1) E"],
          izbire=["Vzpon Celjskih grofov je povezan z bitko proti Turkom na Kosovskem polju.",
                  "Sigismund Luksemburški je za ženo vzel Ulrikovo hčer, Barbaro Celjsko.",
                  "Herman II. je svoje otroke poročal v pomembne plemiške rodbine.",
                  "Friderik II. se je po smrti žene poročil s plemkinjo nižjega rodu, Veroniko Deseniško.",
                  "Spor med Celjskimi grofi in Habsburžani se je končal šele z izumrtjem Celjskih grofov.",
                  "Zaradi boja za skrbništvo nad Leopoldom so ogrski plemiči izvedli atentat na Ulrika II."]),
        Q(SREDNJI, 2, """Pred turško nevarnostjo so se prebivalci slovenskih dežel različno zavarovali.

A kadar je prišla velika nevarnost za graščaka in njegovo družino, tedaj se je zaklenil v svoj dobro utrjeni grad, kmeta pa je pustil brez pomoči zunaj – v njegovi borni koči. In če je došel potem sovražnik, moral je ubogi kmet zapustiti dvor in dom; pobegnil je visoko gor v planine in pečine, da si reši življenje. Sovražnik mu je pa požgal brez ovire in usmiljenja hišo, skedenj, vzel mu je vse, kar je našel, in odpeljal s seboj, česar ni mogel kar na mestu uničiti.

7.1. Kako so se kmetje v času turških napadov izognili nevarnosti?
7.2. Pojasnite, kako je plemstvo izkoristilo kmete za obrambo pred Turki.""",
          ["(1) 7.1 – dva od: zidali so tabore; skrivali so se v jamah, gozdovih, planinah in pečinah; selili so se v "
           "notranjost …",
           "(1) 7.2 – ena od: kmete so vključili v pomožno (črno) vojsko; morali so utrjevati gradove"]),
        Q(SREDNJI, 2, """Na konec turške nevarnosti je najbolj vplival nastanek Vojne krajine. Pomagajte si s sliko 3 v barvni prilogi.

8.1. Kaj je bila Vojna krajina?
8.2. Navedite notranjeavstrijske dežele, ki so financirale Vojno krajino.""",
          ["(1) 8.1 – ena od: obrambni pas trdnjav ob turški meji (od Drave do Jadrana) na območju Slavonije, Hrvaške in "
           "Dalmacije",
           "(1) 8.2 – Kranjska, Koroška, Štajerska (za tri navedbe 1 točka)"],
          slika="Slika 3 (barvna priloga): turški vpadi na slovensko ozemlje."),
        Q(SREDNJI, 3, """Zaostreni odnosi med kmeti in zemljiškimi gospodi so pripeljali do kmečkih uporov. Na Slovenskem so se kmečki upori pojavili v vseh deželah. Pri reševanju si pomagajte s sliko 4 v barvni prilogi.

9.1. Katerega leta je potekal največji kmečki upor na Slovenskem?
9.2. Navedite dežele, ki jih je zajel ta upor.
9.3. Pojasnite, zakaj so bili kmetje v boju proti zemljiškemu gospodu večinoma neuspešni.""",
          ["(1) 9.1 – 1515",
           "(1) 9.2 – tri od: Štajerska; Koroška; Kranjska; Goriška",
           "(1) 9.3 – dva od: slaba organiziranost; brez osrednjega vodstva; slaba oborožitev; premalo vojaških izkušenj; "
           "neenotnost in nejasni cilji; naivno zaupanje v cesarja …"],
          slika="Slika 4 (barvna priloga): največji kmečki upori."),
        Q(SREDNJI, 3, """Sredi 16. stoletja se je na slovenskem ozemlju širil protestantizem. Temu so sledili deželnoknežji ukrepi proti protestantizmu v notranjeavstrijskih deželah.

Ko je Rinaldo Scarlichi napovedal vizitacijo celotne ljubljanske škofije, je v pastirskem pismu razložil njen pomen z besedami: Vizitacija naj prinese obilne pastoralne sadove, obnovi duhovniško disciplino ter pripomore k pospeševanju bogoslužja in poboljšanju življenja vernikov, med katerimi naj odpravi ostanke luteranstva, čarovništva in praznoverja. [1631]

10.1. Naštejte deželnoknežje ukrepe proti protestantom v notranjeavstrijskih deželah.
10.2. S kakšnim namenom so škofje opravljali vizitacijo?
10.3. Pojasnite, zakaj se je protestantizem ohranil le v Prekmurju.""",
          ["(1) 10.1 – dva od: izgon protestantov in predikantov; prepoved Mandelčeve tiskarne; odstavitev protestantskih "
           "sodnikov; jezuitski kolegiji; ukinitev protestantskih šol; prepoved bogoslužja; verske komisije; sežig "
           "knjig …",
           "(1) 10.2 – ena od: preverjali so versko stanje vernikov, delo duhovnikov in življenje v župnijah; hoteli so "
           "odpraviti luteranstvo in praznoverje ter okrepiti disciplino …",
           "(1) 10.3 – ena od: Prekmurje je bilo del Ogrske, kjer protireformacije niso izvajali, ker so Habsburžani zaradi "
           "turške nevarnosti popuščali ogrskemu plemstvu. …"]),
        Q(SREDNJI, 3, "Z Marijo Terezijo je slovensko ozemlje dosegel tudi razsvetljeni absolutizem.\n\nObkrožite črke pred "
                      "tremi pravilnimi trditvami.",
          ["(1) A", "(1) B", "(1) D"],
          izbire=["Z vojaško reformo je stalno najemniško vojsko zamenjala stalna in redna vojska.",
                  "V materni jezik so začeli prevajati učbenike in posamezne vladne odloke.",
                  "Uvajali so hlevsko živinorejo in zasadili nove kulturne rastline – pšenico in koruzo.",
                  "Novonastale kmetijske družbe so pospeševale čebelarstvo.",
                  "Za šolskega nadzornika na Kranjskem je bil imenovan France Prešeren.",
                  "Marija Terezija je leta 1784 uvedla splošno šolsko obveznost za dečke."]),
    ]),
    R("Slovensko nacionalno preoblikovanje", [
        Q(SREDNJI, 2, """V času Marije Terezije se je pojavila potreba po slovenskem pravopisu.

Klic avtorja nemško pisane in leta 1768 v Ljubljani izdane /…/ avguštinskega meniha Marka Pohlina, ki je odločno zavračal tujce in izobražene sonarodnjake, ker da zaničujejo kranjski jezik, in slovensko govoreče sodeželane pozival, naj se ga ne sramujejo, je bil zato dvakratno prevratniško dejanje: na eni strani je spodbujal k večji samozavesti pri uporabi slovenščine, na drugi pa v jeziku odkrival vez, ki je slovensko govoreče Kranjce družila v posebno, od nemško govorečih kranjskih prebivalcev različno jezikovno enoto.

12.1. Navedite naslov prve znanstvene slovenske slovnice.
12.2. Pojasnite, zakaj lahko štejemo izid tega dela za začetek slovenskega narodnega preporoda.""",
          ["(1) 12.1 – Kranjska gramatika (po ključu RIC)",
           "(1) 12.2 – ena od: zavest o enotnosti slovenskega jezika; jezik kot povezovalni element; strokovna literatura v "
           "slovenščini; navdih za nove slovnice, slovarje in učbenike …"]),
        Q(SREDNJI, 1, "Zavest o enotnosti slovenskega naroda je prišla v ospredje v Zoisovem krožku. Program članov tega "
                      "krožka je obsegal pripravo slovnice, slovarja slovenskega jezika in slovenske znanstvene "
                      "zgodovine.\n\nNavedite ime in priimek avtorja zgodovinskega dela Poskus zgodovine Kranjske in ostalih "
                      "dežel južnih Slovanov Avstrije.",
          ["(1) Anton Tomaž Linhart"]),
        Q(XIX, 2, """Ob prihodu Francozov na slovenska tla so imeli prebivalci Ilirskih provinc do njih različna pričakovanja.

14.1. Kako se je izboljšal položaj slovenskega jezika v času Ilirskih provinc?
14.2. Pojasnite, zakaj so imele nekatere družbene skupine negativen odnos do Ilirskih provinc.""",
          ["(1) 14.1 – ena od: učbeniki v slovenščini; prvi časopis v slovenščini; slovenščina v občinskih uradih; slovenščina "
           "kot učni jezik na nekaterih šolah …",
           "(1) 14.2 – dve od: plemstvo je izgubilo sodno oblast in privilegije; trgovce so ovirale nove meje in carine; "
           "duhovščina je nasprotovala civilni poroki in verski enakopravnosti; kmetje so pričakovali odpravo fevdalizma, "
           "a so bili dvojno obremenjeni …"],
          slika="Slika 1: Lublanske novize."),
        Q(XIX, 2, """Prvi je zamisel o enotnem črkopisu za vse južne Slovane izrazil Jernej Kopitar, vendar se vsi niso strinjali z njegovo idejo in sledila je abecedna vojna.

Zdaj pa o neki Dajnkovi ukani. Obiskal je vse župnike mariborskega okrožja ter si od vsakega dal napisati potrdilo, da si vsi močno žele uvedbo njegovih črk.

15.1. Kako se imenujeta črkopisa, ki sta vsebovala tudi črke iz cirilice?
15.2. Pojasnite, zakaj sta bila oba črkopisa kmalu prepovedana.""",
          ["(1) 15.1 – dajnčica in metelčica",
           "(1) 15.2 – ena od: vsebovala sta črke iz cirilice in povečala zmedo; naletela sta na odpor izobražencev (Čop, "
           "Prešeren) …"]),
        Q(XIX, 2, """Prelom v narodnem gibanju je pomenil začetek izhajanja Kmetijskih in rokodelskih novic.

16.1. Kdo je bil urednik Kmetijskih in rokodelskih novic?
16.2. Pojasnite, zakaj je bilo pomembno izhajanje Kmetijskih in rokodelskih novic.""",
          ["(1) 16.1 – Janez Bleiweis",
           "(1) 16.2 – dve od: edini časopis v slovenščini; širile so slovenščino in gajico; krepile narodno zavest in "
           "identiteto; uporabljale pojma Slovenec in slovenski jezik …"]),
        Q(XIX, 2, """Leta 1848 je revolucionarno vrenje zajelo tudi slovensko ozemlje. V mestih so poročali o nemirih, medtem ko je še bolj vrelo na podeželju.

Tudi na Ižanskem je postalo praznično tiste dni. Odložili so sekire in motike, drevo je ostalo v brazdi, vile na gnoju, ljudje so pa praznovali. In ker ni bilo zapovedanega praznika, da bi hodili poslušat božjo besedo v cerkev, tedaj so odšli praznovat v gostilno. Tam se je tudi razlegala beseda, ki sicer ni bila božja, je pa bila nenavadna, zanimiva in všečna.

17.1. Opišite, kako so se kmetje odzvali na začetek revolucije.
17.2. Pojasnite, kdaj dokončno so se kmetje povsem umirili.""",
          ["(1) 17.1 – dva od: sekali so gozdove; napadali gradove; požigali urbarje; nehali plačevati dajatve in opravljati "
           "tlako; praznovali v gostilnah …",
           "(1) 17.2 – po razglasitvi zemljiške odveze / odpravi fevdalizma"]),
        Q(XIX, 3, """Z zahtevami po Zedinjeni Sloveniji je slovensko nacionalno gibanje iz kulturnega preraslo v politično.

1. Da se politično razkropljeni narod Slovencev na Kranjskem, Štajerskim, Primorskim in Koroškim kakor jeden narod v eno kraljestvo z imenom »Slovenija« zedini, in da ima za-se svoj deželni zbor.
2. Da ima slovenski jezik v Sloveniji popolnoma tiste pravice, ktere ima nemški jezik v nemških deželah, da bode tedaj naši volji pripušeno, kdaj in kako hočemo slovenski jezik v šole in pisarnice upeljati.
3. Da bode naša Slovenija obstojni del Austrijanskega ne nemškega cesarstva. Mi nočemo, da bi bila naša dežela pri nemškem zboru namestovana, le tiste postave nas bodo vezale, ktere nam bode Cesar z našimi poročniki dal.

18.1. Kakšno (pre)ureditev države je program predvideval za Avstrijsko cesarstvo?
18.2. Kje je program doživel najmočnejšo mednarodno podporo?
18.3. Navedite vsebinsko različne zahteve programa Zedinjena Slovenija.""",
          ["(1) 18.1 – federativno ureditev Avstrijskega cesarstva",
           "(1) 18.2 – na vseslovanskem kongresu v Pragi",
           "(1) 18.3 – tri od: združitev narodnostnega ozemlja; odprava starih dežel; meje po narodnostnem načelu; lasten "
           "deželni zbor; slovenščina kot uradni in učni jezik; federalizacija monarhije; univerza …"]),
        Q(XIX, 1, """Po porazu revolucije se je postopoma uvedel Bachov absolutizem ali neoabsolutizem.

Odlomek iz pisma Matije Majerja Jožefu Muršcu, 1851
»S politiko sedaj ni nič začeti – samo opazovati moramo, kaj se godi – in skrbno se literarnega dela poprijeti. To je sedaj naša politika.«

Pojasnite, na katerem področju je lahko znova vendarle delovalo narodno gibanje.""",
          ["(1) Narodno gibanje je lahko delovalo le na kulturnem / literarnem področju."]),
        Q(XIX, 3, """V času ustavne dobe se je obnovilo politično življenje. Narodna zavest se širila predvsem na velikih ljudskih zborovanjih na prostem.

Slovenski gospodar je v Mariboru 20. avgusta 1868 poročal:
G. Rajiž: »Bratje Slovenci! Dogovorili ste se in sklenili, da hočete v uradnije svoj slovenski jezik in samo slovenski. Tirjajmo svoj jezik tudi v naše šole in sicer v domače ljudske šole in v više, ki se jim pravi realke in gimnazije. — Da se človek uči misliti in razumeti to, kar ga obdaja, da si zna za svoje potrebe vse sam zapisovati, da zna dobro knjigo prebirati, da časopise, to kar se po svetu dela in godi, razume, za to so ljudske šole./…/ Ves namen naših učilnic je bil ta, da bi nas bili v Nemce spremenili. Tega pa nečemo ! (Gromoviti klici: Nečemo!)«

20.1. Kje so pripravili prvo večje ljudsko zborovanje na prostem?
20.2. Zakaj je bilo največ taborov organiziranih na obrobju slovenskega etničnega ozemlja?
20.3. Pojasnite, zakaj je bila uvedba slovenskega jezika v šolah in uradih tako pomembna za Slovence, da so to zahtevo množično izražali na taborih.""",
          ["(1) 20.1 – v Ljutomeru",
           "(1) 20.2 – ena od: zaradi narodne ogroženosti; germanizacije; iredentizma; pomikanja severne etnične meje proti "
           "jugu …",
           "(1) 20.3 – ena od: Slovenščina bi postala enakovredna nemščini; krepila bi se narodna zavest; Slovenci bi bili bolj "
           "izobraženi in bi bolje razumeli odloke. …"]),
        Q(XIX, 2, """Za ukinitev taborov so bila med drugimi kriva tudi nesoglasja med mladoslovenci in staroslovenci.

Povežite politične poglede s politično skupino, ki jih je skupina zagovarjala, tako da na črto v levem stolpcu vpišete ustrezno črko iz desnega stolpca: A mladoslovenci · B staroslovenci

______ »Vse za vero, dom, cesarja!«
______ »Vse za domovino, omiko in svobodo!«
______ liberalci
______ konzervativci""",
          ["(2) B; A; A; B"],
          dodatno=STIRI),
        Q(XIX, 5, """Po skoraj petnajstletnem obdobju slogaštva so se politična nasprotja poglobila in povzročila nastanek prvih slovenskih političnih strank.

Ivan Šušteršič v trialističnem memorandumu Francu Ferdinandu
»Naš državno pravni program je trializem. Zavzemamo se zanj ne le iz narodnih, temveč tudi dinastičnih vzrokov; kajti pretežna masa slovenskega ljudstva je cesarju zvesta in stremi za veliko, mogočno monarhijo pod žezlom habsburške dinastije. Združitev jugoslovanskih pokrajin v tretje državnopravno telo v okviru monarhije je dinastična potreba /…/ Jugoslovanska država v okviru monarhije […] bi postavila […] jugoslovanske narodne struje v službo dinastične svetovalne politike.«

»1. [A]vstroogrski Jugoslovani štejejo za končni cilj svojega narodnopolitičnega stremljenja popolno narodno združitev vseh Jugoslovanov ne glede na različnost imen, vere, pisave in dialektov ali jezikov;
2. kot deli velikega enotnega naroda stremijo, da se konstituirajo kot enoten narod, ne glede na vse umetno napravljene državno-pravne in politične pregraje, želeč skupno nacionalno-avtonomno kulturno življenje kot svobodna enota v popolnoma demokratični konfederaciji narodov;
3. […]«

Obkrožite črko pred izbrano politično stranko: A KATOLIŠKA NARODNA STRANKA · B JUGOSLOVANSKA SOCIALDEMOKRATSKA STRANKA

S pomočjo besedil v krajšem esejskem razmišljanju zapišite, katerega leta je bila ustanovljena politična stranka, kateri politično-idejni usmeritvi je sledila, kdo so bili njeni volivci, navedite značilnosti njenega programa in pojasnite, kakšen odnos so imeli znotraj stranke do nacionalnega in jugoslovanskega vprašanja.""",
          ["(1) leto – A: 1892; B: 1896",
           "(1) usmeritev – A: konservativizem / katoliška, klerikalna ideologija; B: socializem",
           "(1) volivci – A, ena od: kmetje; katoliški meščani; delavci …; B, ena od: delavci; izobraženci; drobni obrtniki",
           "(1) program – A, ena od: življenje po katoliški veri; Zedinjena Slovenija; boljši položaj kmetov in delavcev; "
           "splošna in enaka volilna pravica …; B, ena od: odprava kapitalizma; socialistična družba; 8-urni delavnik; "
           "prepoved dela otrok do 14 let; višje mezde; demokratizacija …",
           "(1) nacionalno vprašanje – A, ena od: trializem; južni Slovani bi imeli svojo enoto v monarhiji; enakopravnost "
           "Slovencev; tesnejša povezava s Hrvati …; B, ena od: neoilirizem; popolna združitev vseh Jugoslovanov v enoten "
           "narod …"]),
        Q(XIX, 3, """Po letu 1867 se je začela gospodarska rast, ki se je med drugimi kazala v hitrem nastajanju novih delniških družb in bank. Pri reševanju si pomagajte s sliko 5 v barvni prilogi.

23.1. Navedite imeni delniških družb, ki sta bili ustanovljeni na slovenskem ozemlju po letu 1867.
23.2. Navedite industrijske dejavnosti, ki so bile v tistem času najbolj razvite na Slovenskem.
23.3. Pojasnite, kateri dejavniki so vplivali na gospodarsko rast.""",
          ["(1) 23.1 – Kranjska industrijska družba in Trboveljska premogokopna družba (za dve navedbi 1 točka)",
           "(1) 23.2 – dve od: železarstvo; premogovništvo; rudarstvo; predelava svinca in cinka; steklarstvo; tekstilna, lesna "
           "industrija; usnjarstvo …",
           "(1) 23.3 – dva od: dualistična preobrazba; stabilne razmere; več delnic v obtoku; južna železnica; carinska "
           "politika; industrializacija …"],
          slika="Slika 5 (barvna priloga): gospodarstvo pred 1. svetovno vojno."),
        Q(XIX, 2, """Proti koncu 19. stoletja se je stopnjevala agrarna kriza in s tem izseljevanje.

24.1. Navedite vzroke za agrarno krizo.
24.2. Opišite, kdo so bile aleksandrinke.""",
          ["(1) 24.1 – dva od: zadolženost kmetij; visoki davki; odškodnina za zemljiško odvezo; prepočasna posodobitev; nizke "
           "cene zaradi tuje konkurence; propad kmečke obrti in prevozništva",
           "(1) 24.2 – Ženske iz Vipavske doline, s Krasa in Goriškega, ki so v Egiptu delale kot služkinje in dojilje."]),
        Q([SREDNJI, XIX], 3, """Pred naštete dogodke dodajte letnice: 1461, 1584, 1848, 1853, 1859, 1868.

______ prenos sedeža lavantinske škofije iz Št. Andraža v Maribor
______ Kozlerjev zemljevid slovenskih dežel in pokrajin
______ prvi tabor na Slovenskem
______ Dalmatinova Biblija
______ vseslovanski kongres v Pragi
______ ustanovitev ljubljanske nadškofije""",
          ["(3) 1859; 1853; 1868; 1584; 1848; 1461"],
          dodatno=SEST),
    ]),
]

RAZ2 = {
    1: "Karantanijo so ogrožali Avari; ker je za pomoč prosila Bavarce, je izgubila zunanjo samostojnost.",
    2: "Kosezi so izbirali in ustoličevali kneza in imeli svoje pravo; znamenje oblasti je bil knežji kamen.",
    3: "Kolonizacija je pridobivala nove njive in s tem večje dohodke zemljiškim gospodom.",
    4: "Ključ RIC: samostojni knez – Kocelj (B), velikomoravski knez – Rastislav (D), sirmijski škof – Metod (v ponujenih "
       "imenih Ciril, C), mejni grof – Pribina (A).",
    5: "Primer za Štajersko: pred Habsburžani so vladali Traungavci (Otokarji), sedež je bil Gradec, za deželo so se "
       "Habsburžani bojevali z Otokarjem II. Přemyslom, knez pa je vladal z deželnim zborom in spoštoval privilegije. "
       "Koroška: Eppensteini / Spanheimi, Celovec.",
    6: "Pravilne so C, D in E. Celjski so se vzpeli po bitki pri Nikopolju, Barbara je bila Hermanova hči, Ulrika II. pa so "
       "ubili Hunyadiji v boju za skrbništvo nad Ladislavom.",
    7: "Kmetje so se skrivali v jamah in gozdovih ter gradili tabore; plemstvo jih je vključilo v črno vojsko in utrjevanje "
       "gradov.",
    8: "Vojna krajina je bila obrambni pas trdnjav ob turški meji, ki so ga financirale Kranjska, Koroška in Štajerska.",
    9: "Največji upor je bil leta 1515 na Kranjskem, Štajerskem in Koroškem; kmetje so propadli zaradi slabe organizacije in "
       "oborožitve ter zaupanja v cesarja.",
    10: "Protestante so izganjali, prepovedali tiskarno, šole in bogoslužje; z vizitacijami so škofje preverjali versko "
        "življenje. V Prekmurju (Ogrska) protireformacije ni bilo.",
    11: "Pravilne so A, B in D. Pšenico so poznali že prej (nova je bila koruza in krompir), šolski nadzornik je bil Blaž "
        "Kumerdej, šolsko obveznost pa je Marija Terezija uvedla leta 1774 za dečke in deklice.",
    12: "Ključ RIC priznava Kranjsko gramatiko (Pohlin, 1768), ki jo besedilo opisuje; prvo zares znanstveno slovnico je "
        "sicer napisal Kopitar (1808). Pohlinova slovnica je okrepila zavest o enotnosti in vrednosti slovenščine.",
    13: "Poskus zgodovine Kranjske je napisal Anton Tomaž Linhart.",
    14: "V Ilirskih provincah je slovenščina prišla v šole in uradne razglase. Plemstvo, duhovščina in trgovci so izgubili "
        "privilegije oziroma trge, kmetje pa so bili razočarani.",
    15: "Dajnčica in metelčica sta vsebovali cirilske črke, zato sta povzročili zmedo in bili prepovedani.",
    16: "Novice je urejal Janez Bleiweis; bile so edini slovenski časopis in so krepile narodno zavest in gajico.",
    17: "Kmetje so nehali opravljati tlako, napadali gradove in sekali gozdove; umirila jih je šele zemljiška odveza.",
    18: "Zedinjena Slovenija je predvidevala federalizacijo Avstrije, največ podpore je dobila na kongresu v Pragi, zahtevala "
        "je združeno Slovenijo, deželni zbor in slovenščino v šolah in uradih.",
    19: "V Bachovem času je narodno gibanje delovalo le na kulturnem in literarnem področju.",
    20: "Prvi tabor je bil v Ljutomeru (1868); največ jih je bilo na ogroženem obrobju. Slovenščina v šolah in uradih bi "
        "Slovence izenačila z Nemci in krepila zavest.",
    21: "Staroslovenci so bili konservativni (»vera, dom, cesar«, B), mladoslovenci liberalni (»domovina, omika, "
        "svoboda«, A).",
    22: "Primer za Katoliško narodno stranko (1892): konservativna katoliška usmeritev, volivci kmetje in katoliški "
        "meščani, program usklajen s katoliško vero in Zedinjeno Slovenijo, rešitev v trializmu. Socialdemokrati (1896): "
        "socializem, delavci, 8-urni delavnik, neoilirizem in združitev južnih Slovanov.",
    23: "Po 1867 sta nastali Kranjska industrijska družba in Trboveljska premogokopna družba; razvita sta bila železarstvo in "
        "premogovništvo, rast pa sta spodbudila železnica in stabilnost po dualizmu.",
    24: "Agrarno krizo so povzročili dolgovi, davki, odškodnina in tuja konkurenca. Aleksandrinke so bile Goričanke, ki so "
        "služile v Egiptu.",
    25: "Lavantinska škofija v Maribor 1859, Kozlerjev zemljevid 1853, prvi tabor 1868, Dalmatinova Biblija 1584, kongres v "
        "Pragi 1848, ljubljanska škofija 1461.",
}
