# Zgodovina, jesenski rok 2025, 2. izpitni dan (M252-511-2-1, M252-511-2-2, navodila M252-511-2-3)
LETO = 2025
ROK = "jesenski"
IZVEDBA = 2
DATUM = "29. avgust 2025"
RIC = {
    "pola1": "https://www.ric.si/mma/M252-511-2-1.pdf/2026041009063551/?m=1775804795",
    "pola2": "https://www.ric.si/mma/M252-511-2-2.pdf/2026041009063308/?m=1775804793",
    "ocenjevanje": "https://www.ric.si/mma/M252-511-2-3.pdf/2026041009063377/?m=1775804793",
}

STIRI = "Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka."
SEST = "Za šest pravilnih rešitev 3 točke, za pet ali štiri 2 točki, za tri ali dve 1 točka."

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 1: Obča zgodovina
# ---------------------------------------------------------------------------------------------------------------
POLA1 = [
    R("Razvoj demokracije", [
        Q(XX, 3, "Leta 1914 se je začela prva svetovna vojna. Pri reševanju si pomagajte s sliko 8 v barvni prilogi.\n\n"
                 "Obkrožite črke pred tremi pravilnimi trditvami.",
          ["(1) B", "(1) C", "(1) E"],
          slika="Slika 8 (barvna priloga): zemljevid Evrope v prvi svetovni vojni.",
          izbire=["Tabor centralnih sil so sestavljale Velika Britanija, Francija in Rusija.",
                  "Carska Rusija je bila v prvi svetovni vojni zaveznica Srbije.",
                  "Centralne in antantne sile so se leta 1914 spopadle v bitkah ob rekah Marni in Kolubari.",
                  "V prvi svetovni vojni so se vojskovale tudi Švedska, Norveška in Danska.",
                  "Za prvo svetovno vojno je bilo značilno pozicijsko vojskovanje.",
                  "Leta 1917 so Združene države Amerike vstopile v vojno na strani centralnih sil."]),
        Q(XX, 2, """Leta 1915 je v prvo svetovno vojno vstopila Italija.

2.1. Opišite razlog za vstop Italije v prvo svetovno vojno.
2.2. Pojasnite, kaj je vstop Italije pomenil za antantne sile.""",
          ["(1) 2.1 – ena od: Italija je želela razširiti ozemlje (proti vzhodu in severu) / priključiti zahodni del "
           "slovenskega ozemlja (Primorsko, del Notranjske) / Južno Tirolsko. …",
           "(1) 2.2 – ena od: Antanta se je okrepila. / Italija je odprla novo (soško) fronto in razbremenila antanto na "
           "zahodni fronti. …"]),
        Q(XX, 2, """Po prvi svetovni vojni so bile sklenjene mirovne pogodbe s poraženimi državami.

Povežite države s kraji, kjer so bile z njimi sklenjene mirovne pogodbe, tako da na črto v levem stolpcu vpišete ustrezno črko iz desnega stolpca: A Saint-Germain · B Trianon · C Sevres · D Versailles

______ Nemčija
______ Avstrija
______ Turčija
______ Madžarska""",
          ["(2) D; A; C; B"],
          dodatno=STIRI),
        Q(XX, 2, """Na pariški mirovni konferenci je bil sprejet sklep o ustanovitvi Društva narodov.

4.1. S kakšnim namenom je bila ustanovljena ta organizacija?
4.2. Pojasnite razlog za neuspeh Društva narodov.""",
          ["(1) 4.1 – ena od: mirno reševanje sporov med državami; zagotavljanje svetovnega miru; sodelovanje med državami …",
           "(1) 4.2 – ena od: Nekatere velesile niso bile članice (ZDA nikoli, Nemčija in Sovjetska zveza dolgo ne). / Brez "
           "velesil ni imelo prave avtoritete. / Ni imelo svoje vojske. …"],
          slika="Slika 1: slikovno gradivo k nalogi."),
        Q(XX, 2, """V Rusiji je bil februarja 1917 odstavljen car in oblast je prevzela začasna vlada.

Vsekakor je revolucija trajala že osem mesecev, a pokazati je bilo mogoče bore malo. Medtem so začeli vojaki reševati vprašanje miru s tem, da so preprosto uhajali domov, kmetje so požigali graščine in prevzemali veleposestva, delavci so sabotirali in stavkali. […] Politika začasne vlade je nihala med neučinkovitimi reformami in strogimi prisilnimi ukrepi. […] Ljudstvo je […] prehajalo k boljševikom, ki so se zavzemali za mir, zemljo in delavsko kontrolo nad industrijo in za vlado delavskega razreda.

5.1. Navedite dva razloga za nezadovoljstvo ljudstva z začasno vlado.
5.2. Navedite tri obljube boljševikov.""",
          ["(1) 5.1 – dva od: Rusija ni izstopila iz vojne; zemlja ni bila razdeljena; pomanjkanje / lakota; neučinkovite "
           "reforme; brezposelnost; prisilni ukrepi …",
           "(1) 5.2 – tri od: mir / izstop iz vojne; kruh; zemlja / agrarna reforma; delavska / sovjetska vlada; delavski "
           "nadzor nad industrijo …"]),
        Q(XX, 1, "S prvo svetovno vojno se je spremenila tradicionalna vloga žensk v družbi.\n\nOpišite dve spremembi v "
                 "prid enakopravnosti žensk, ki ju je prinesla prva svetovna vojna.",
          ["(1) dve od: Več držav je uzakonilo žensko volilno pravico. / Ženske so se začele množično zaposlovati. / "
           "Olajšan je bil dostop do izobrazbe. / Ženske so opravljale tudi tradicionalno moška dela. …"],
          slika="Slika 2: slikovno gradivo k nalogi."),
        Q(XX, 3, """Leta 1929 je ZDA zajela velika gospodarska kriza, ki se je kmalu razširila v Evropo.

Za tiste, ki že po definiciji niso imeli nadzora nad proizvodnimi sredstvi ali dostopa do njih, namreč za moške in ženske, ki so se udinjali za mezdo, je bila prva posledica zloma nezaposlenost v dotlej nepredstavljivem in neslutenem obsegu, ki je trajala dlje, kot je kdorkoli kdaj pričakoval. […] Še bolj dramatična je bila zato, ker državnih ukrepov za socialno varnost, vključno s podporo za brezposelne, tedaj sploh še ni bilo ali pa so bili izjemno pičli, zlasti za tiste, ki so bili brez dela dolgo časa.

7.1. Navedite enega od vzrokov za gospodarsko krizo v ZDA.
7.2. Pojasnite, zakaj je gospodarska kriza zajela tudi Evropo.
7.3. Opišite, kako je gospodarska kriza vplivala na življenje delavcev.""",
          ["(1) 7.1 – ena od: gospodarski liberalizem / popolna gospodarska svoboda; borzne špekulacije; pretirano "
           "zadolževanje; neskladje med ponudbo in povpraševanjem; zasičenost trga …",
           "(1) 7.2 – ena od: Evropsko gospodarstvo je bilo tesno povezano z ameriškim / odvisno od ameriških naložb. / "
           "Evropa je izgubila ameriški trg. / Nekatere države si po vojni niso opomogle. …",
           "(1) 7.3 – dve od: izguba zaposlitve; dolgotrajna brezposelnost; revščina; nastanek revnih mestnih četrti; ni "
           "socialne varnosti / podpore za brezposelne …"]),
        Q(XX, 2, """Za gospodarski sistem v Sovjetski zvezi sta bila značilna plansko gospodarstvo in kolektivizacija.

Povežite pojma, povezana s sovjetsko gospodarsko politiko, in njune značilnosti tako, da na črto v levem stolpcu vpišete ustrezno črko iz desnega stolpca: A kolektivizacija · B plansko gospodarstvo

______ sovhoz
______ elektrifikacija
______ Gosplan
______ kolhoz""",
          ["(2) A; B; B; A"],
          dodatno=STIRI),
        Q(XX, 3, """V obdobju med obema vojnama so v večini evropskih držav demokracijo izpodrinile diktature. Pri reševanju si pomagajte z besedilom in s sliko 9 v barvni prilogi.

Leta 1918 je bila demokracija zmagoslavna, dvajset let pozneje pa je tako rekoč izumrla. Morda je bilo neizogibno, da je propadla v času politične krize in gospodarskega nemira. […] V začetku tridesetih let so prevladovali znaki, da se večina Evropejcev ni pripravljena boriti zanjo; obstajale so dinamične nedemokratične alternative, ki so ustrezale izzivom modernosti.

9.1. Navedite dve po prvi svetovni vojni nastali evropski državi, ki sta ohranili demokratično ureditev do druge svetovne vojne.
9.2. Pojasnite razlog, zakaj so diktature izpodrinile demokracijo.
9.3. Opišite razliko med totalitarno in avtoritarno diktaturo.""",
          ["(1) 9.1 – dve od: Češkoslovaška; Finska; Islandija; Irska",
           "(1) 9.2 – ena od: Diktature so ponujale hitre rešitve. / Demokracija je počasna in temelji na kompromisih, ki "
           "jih je v krizi težko doseči. / Kriza je ljudi pognala k skrajnim idejam. / Ni bilo demokratične tradicije. …",
           "(1) 9.3 – ena od: Totalitarna oblast hoče ustvariti »novega človeka« in si ga povsem podrediti, avtoritarna pa "
           "zahteva le poslušnost in ne posega v zasebnost. …"],
          slika="Slika 9 (barvna priloga): zemljevida političnih sistemov v Evropi po prvi svetovni vojni (A) in tik pred "
                "drugo svetovno vojno (B)."),
        Q(XX, 5, """Nemčija in Italija sta v obdobju med obema vojnama postali totalitarni državi. Pri reševanju si pomagajte s slikama 3 in 4 ter s slikama 10 in 11 v barvni prilogi.

Obkrožite črko pred izbrano državo: A NACISTIČNA NEMČIJA · B FAŠISTIČNA ITALIJA

V obliki krajšega besedila opišite izbrano državo tako, da navedete ime in priimek njenega »velikega vodje«, pojasnite, kako se je polastil totalne oblasti, opišete značilnost gospodarskega sistema države, pojasnite pogled režima na družbeno vlogo moških in žensk ter navedete dve ozemlji, ki si ju je država prisvojila pred drugo svetovno vojno.""",
          ["(1) vodja – A: Adolf Hitler; B: Benito Mussolini",
           "(1) prevzem totalne oblasti – A, ena od: razpustil je parlament; ukinil stranke razen NSDAP; razglasil se je za "
           "führerja; propaganda in kult vodje; nasprotnike je zapiral v koncentracijska taborišča; odpravil svobodo govora "
           "in tiska; gestapo, SA, noč dolgih nožev …; B, ena od: parlamentu je odvzel izvršno oblast; ukinil stranke razen "
           "fašistične; razglasil se je za duceja; propaganda in kult vodje; nasprotnike je ustrahoval z nasiljem in "
           "konfinacijo; OVRA, črnosrajčniki …",
           "(1) gospodarstvo – ena od: brezposelnost so zmanjšali z javnimi deli; rast industrije; oboroževalna industrija; "
           "korporativizem; velika državna posojila; cilj avtarkija / samozadostnost …",
           "(1) vloga spolov – ena od: Ženske naj bi rodile čim več otrok in bile matere in gospodinje, moški pa vojaki, "
           "delavci, kmetje. …",
           "(1) dve ozemlji – A: dve od Sudeti, Avstrija, Češka / Moravska, Memel; B: Etiopija / Abesinija in Albanija"],
          slika="Sliki 3 in 4: slikovno gradivo k nalogi. Slika 10 (barvna priloga): italijanske zasedbe ozemelj. "
                "Slika 11 (barvna priloga): Nemčija v letih 1936–1939."),
    ]),
    R("Sodelovanje in konflikti v 20. stoletju", [
        Q(XX, 2, """Z nemškim napadom na Poljsko 1. septembra 1939 se je začela druga svetovna vojna. V naslednjih dveh letih je nacistična Nemčija zasedla velik del Evrope.

11.1. Pojasnite, zakaj se je nacistična Nemčija želela razširiti na vzhod.
11.2. Opišite način gospodarskega izkoriščanja okupiranih evropskih držav.""",
          ["(1) 11.1 – ena od: Nemčija je hotela »življenjski prostor« (Lebensraum) na rodovitnih in s surovinami bogatih "
           "območjih vzhodne Evrope, od koder bi prebivalce izselila ali uničila in naselila Nemce. …",
           "(1) 11.2 – ena od: izkoriščanje naravnih bogastev; izkoriščanje industrije; prisilno / suženjsko delo "
           "prebivalstva …"],
          slika="Slika 5: nemški zemljevid »Velika Nemčija prihodnosti« (1943)."),
        Q(XX, 3, "Med drugo svetovno vojno so se v nekaterih evropskih državah razmahnila močna odporniška gibanja, hkrati "
                 "pa se je razvila tudi kolaboracija. Pri reševanju si pomagajte s sliko 12 v barvni prilogi.\n\n"
                 "Obkrožite črke pred tremi pravilnimi trditvami.",
          ["(1) A", "(1) C", "(1) D"],
          slika="Slika 12 (barvna priloga): oborožen odpor v zasedenih evropskih deželah v letih 1940–1945.",
          izbire=["V Jugoslaviji se je razmahnilo eno najmočnejših odporniških gibanj v Evropi.",
                  "V Franciji je odporniško gibanje vodil maršal Pétain.",
                  "Odporniško gibanje se je razvilo tudi v skandinavskih državah.",
                  "Odporniško gibanje na Poljskem in v Grčiji je bilo razcepljeno.",
                  "V okupiranih delih Sovjetske zveze ni bilo odporniškega gibanja.",
                  "Odporniška gibanja so se spopadala samo z okupatorji in ne s kolaboracionisti."]),
        Q(XX, 2, """V skoraj vseh med vojno okupiranih evropskih državah so po vojni obračunali s kolaboracijo.

V letih 1944–1951 so uradna sodišča v Franciji zaradi izdajstva in podobnih kaznivih dejanj na smrt obsodila 6763 ljudi. Od teh obsodb jih je bilo izvršenih le 791. Glavna kazen, na katero so bili obsojeni francoski kolaboracionisti, je bila »narodna degradacija«. […] Enajst tisoč državnih uradnikov je bilo odstavljenih ali kako drugače kaznovanih, večina izmed njih pa je v šestih letih službo dobila nazaj.

13.1. Navedite tri vrste kazni, ki so po vojni doletele kolaboracioniste.
13.2. Pojasnite, zakaj je bil povojni obračun v vzhodni Evropi ostrejši kot v zahodni Evropi.""",
          ["(1) 13.1 – tri od: zaporna kazen; smrtna kazen; izguba državljanskih pravic / »narodna degradacija«; izguba "
           "zaposlitve; zaplemba premoženja …",
           "(1) 13.2 – ena od: Vojne grozote so bile na vzhodu hujše. / Obračun s kolaboracionisti je bil del obračuna s "
           "političnimi in razrednimi nasprotniki / del družbene preobrazbe. …"]),
        Q(XX, 2, """Medvojno zavezništvo med Sovjetsko zvezo in Združenimi državami Amerike je po koncu druge svetovne vojne razpadlo in začela se je hladna vojna. Pri reševanju si pomagajte s sliko 13 v barvni prilogi.

14.1. Navedite tri značilnosti hladne vojne.
14.2. Navedite pet ustanovnih članic vojaškega zavezništva vzhodnega bloka.""",
          ["(1) 14.1 – tri od: razdeljenost sveta na dva bloka; napetosti med ZDA in Sovjetsko zvezo; krizna žarišča; "
           "oboroževalna tekma; grožnje z jedrskim orožjem; vesoljska tekma; vmešavanje v notranje zadeve drugih držav; "
           "posredniške vojne; ideologizacija …",
           "(1) 14.2 – pet od: Sovjetska zveza; Poljska; Češkoslovaška; Madžarska; Romunija; Bolgarija; Albanija"],
          slika="Slika 13 (barvna priloga): zemljevid Evrope v hladni vojni."),
        Q(XX, 4, """Poglobitev hladne vojne v Evropi je pripeljala do nastanka dveh nemških držav, Zvezne republike Nemčije ali Zahodne Nemčije in Nemške demokratične republike ali Vzhodne Nemčije. Pri reševanju si pomagajte s slikama 6 in 7 ter s sliko 13 v barvni prilogi.

Obkrožite črko pred izbrano državo: A ZAHODNA NEMČIJA · B VZHODNA NEMČIJA

15.1. Navedite vojaško zavezništvo, ki mu je pripadala ta država.
15.2. Opišite dve značilnosti njenega političnega sistema.
15.3. Opišite značilnost njene gospodarske ureditve.
15.4. Pojasnite, kaj se je zgodilo s to državo po koncu hladne vojne.""",
          ["(1) 15.1 – A: NATO; B: Varšavski pakt",
           "(1) 15.2 – A, dve od: demokracija; večstrankarski sistem; svobodne volitve; svoboda izražanja in tiska …; B, dve "
           "od: avtoritaren / totalitaren sistem; vlada komunistične partije, enostrankarski sistem; ni opozicije; volitve "
           "niso svobodne; cenzura; nadzor tajne policije …",
           "(1) 15.3 – A, ena od: tržno / kapitalistično gospodarstvo; zasebna lastnina; pomoč Marshallovega načrta …; B, "
           "ena od: socialistično, plansko, centralizirano gospodarstvo; državna lastnina …",
           "(1) 15.4 – Obe nemški državi sta se leta 1990 združili v eno; padec berlinskega zidu je bil simboličen konec "
           "razdeljene Nemčije."],
          slika="Sliki 6 in 7: slikovno gradivo k nalogi. Slika 13 (barvna priloga): zemljevid Evrope v hladni vojni."),
        Q(XX, 2, """Kubanska raketna kriza leta 1962 je bila najbolj dramatično soočenje med Sovjetsko zvezo in Združenimi državami Amerike v času hladne vojne. Pri reševanju si pomagajte s sliko 14 v barvni prilogi.

16.1. Zakaj je Sovjetska zveza namestila jedrske rakete na Kubi?
16.2. Pojasnite, kako se je končala kubanska raketna kriza.""",
          ["(1) 16.1 – ena od: Rakete na Kubi bi dosegle velik del ZDA. / Sovjetska zveza je hotela doseči umik ameriških "
           "raket iz Turčije / nevtralizirati ameriško grožnjo. …",
           "(1) 16.2 – ena od: Sovjetska zveza je umaknila rakete s Kube, ZDA iz Turčije. / ZDA so obljubile, da ne bodo "
           "napadle Kube. / Vzpostavili so »rdeči telefon« med Moskvo in Washingtonom. …"],
          slika="Slika 14 (barvna priloga): zemljevid kubanske raketne krize."),
        Q(XX, 3, """Leta 1968 je na Češkoslovaškem krmilo komunistične partije prevzel Aleksander Dubček, ki je napovedal obsežne reforme.

Češkoslovaško je zajel val vsesplošnega navdušenja, ki je ponesel tudi Dubčka. Marca 1968 je izdal Akcijski program, ki je napovedal […] gospodarske reforme v smeri decentralizacije, popolno rehabilitacijo žrtev stalinizma, oblikovanje češkoslovaške federacije, v kateri bi imela Slovaška enake pravice kot Češka, in liberalizacijo političnega sistema. Nove češkoslovaške oblasti so uslišale tudi zahteve po odpravi cenzure in sprostile svobodo medijev.

17.1. Kako imenujemo obdobje reform na Češkoslovaškem leta 1968?
17.2. Navedite tri reforme, ki jih je napovedal Dubček.
17.3. Opišite, kako se je Sovjetska zveza odzvala na njegove reforme.""",
          ["(1) 17.1 – praška pomlad",
           "(1) 17.2 – tri od: liberalizacija političnega sistema; decentralizacija gospodarstva; češkoslovaška federacija; "
           "odprava cenzure; rehabilitacija žrtev stalinizma …",
           "(1) 17.3 – ena od: Sovjetska zveza / Varšavski pakt je vojaško posredoval. / Uvedena je bila Brežnjeva doktrina "
           "omejene suverenosti. / Reforme so odpravili, Dubčka odstavili. / Uvedli so strogo cenzuro. …"]),
        Q(XX, 1, "Na prelomu šestdesetih v sedemdeseta leta je v odnosih med Sovjetsko zvezo in Združenimi državami "
                 "Amerike prišlo do popuščanja napetosti oz. detanta.\n\nPojasnite razlog za detant.",
          ["(1) ena od: strah pred jedrskim spopadom (po kubanski krizi); velikanski stroški oboroževalne tekme; vse več "
           "držav z jedrskim orožjem, zato je bila potrebna regulacija …"]),
        Q(XX, 2, """V drugi polovici 20. stoletja je Afriko zajela dekolonizacija in nastale so številne nove države. Pri reševanju si pomagajte s sliko 15 v barvni prilogi.

19.1. Kdaj se je osamosvojilo največ afriških držav?
19.2. Opišite dve težavi, s katerima so se srečevale ali se še vedno srečujejo številne afriške države.""",
          ["(1) 19.1 – ena od: med 1956 in 1970; v šestdesetih letih; v petdesetih in šestdesetih letih",
           "(1) 19.2 – dve od: odvisnost od nekdanjih kolonialnih sil / neokolonializem; slaba infrastruktura; pomanjkanje "
           "kapitala in strokovnjakov; diktatorski režimi; državljanske in medsebojne vojne; umetno začrtane meje in mejni "
           "spori …"],
          slika="Slika 15 (barvna priloga): zemljevid dekolonizacije Afrike."),
        Q(XX, 2, """Na delu nekdanjega britanskega mandatnega ozemlja v Palestini je bila leta 1948 ustanovljena judovska država Izrael, samostojna država Palestincev pa je ostala le na papirju. Jugoslovansko zunanje ministrstvo je leta 1985 takole opisalo izraelsko politiko do Palestincev:

Izraelu dejansko odgovarja, da na Bližnjem vzhodu ni nič do kraja definirano, dogovorjeno in zagotovljeno, ker to krepi njegovo pozicijo in mu omogoča manevrski prostor za ukrepanje, vključno z agresijo, aneksijo in naseljevanjem okupiranih ozemelj. V sedanjih razmerah v Izraelu ni pripravljenosti […] za priznanje legitimnih pravic Palestincev. Zagovarjajo stališče, da je treba rešitve vsiliti s pritiski in silo, ne s pogajanji.

20.1. Opišite odnos Izraela do Palestincev.
20.2. Pojasnite, zakaj je OZN neučinkovita pri reševanju palestinskega vprašanja.""",
          ["(1) 20.1 – dve od (po besedilu): ne priznava pravic Palestincev; izvaja silo / agresijo; si prisvaja in naseljuje "
           "okupirana ozemlja; se noče pogajati; zavrača palestinsko državo …",
           "(1) 20.2 – ena od: zaradi pravice veta v Varnostnem svetu / ZDA z vetom preprečujejo sklepe, ki so v nasprotju z "
           "interesi Izraela. …"]),
        Q(XX, 3, """Leta 1979 je Sovjetska zveza vdrla v Afganistan in se zapletla v najdaljšo vojno v svoji zgodovini.

Namesto kratke intervencije, ki bi v državo prinesla red, je Brežnjev dobil dolgotrajno in vse strašnejšo vojno. […] Razmere so se za Sovjete poslabšale v letih 1982 in 1983, ko je Reagan okrepil pomoč afganistanskim islamistom – mudžahidom […]. Reaganova administracija se je zavedala, da so islamisti sovražno razpoloženi do Združenih držav, nič manj kot do Sovjetske zveze, vendar je sklenila, da jim je kljub temu treba pomagati, ker so imeli ključno vlogo pri izrivanju Sovjetov.

21.1. Koga so v tej vojni podpirale ZDA?
21.2. Pojasnite razlog za takšno politiko ZDA.
21.3. Opišite, kako se je vojna v Afganistanu končala za Sovjetsko zvezo.""",
          ["(1) 21.1 – islamiste / mudžahide",
           "(1) 21.2 – ena od: ZDA so hotele poraziti / izčrpati Sovjetsko zvezo in zmagati v hladni vojni. …",
           "(1) 21.3 – ena od: Sovjetska zveza je bila poražena in se je leta 1989 umaknila; vojna jo je izčrpala. …"]),
        Q(XX, 2, """Leta 1985 je generalni sekretar sovjetske komunistične partije postal Mihail Gorbačov, ki je poskušal korenito reformirati Sovjetsko zvezo.

Novi voditelj je […] želel glavnino prizadevanj posvetiti temeljitemu pretresu smrti zapisanega gospodarstva Sovjetske zveze ter neučinkovitosti in korupciji. Tuji dolg se je vztrajno povečeval […]. Gospodarstvo […] se je sedaj dejansko krčilo: sovjetska proizvodnja, ki je v preteklosti zaostajala kakovostno, je bila sedaj tudi količinsko nezadostna.

22.1. Navedite tri značilnosti sovjetskega gospodarstva ob nastopu Gorbačova.
22.2. Pojasnite, kaj je Gorbačov želel doseči s perestrojko.""",
          ["(1) 22.1 – tri od: neučinkovitost; nazadovanje; nekakovostni izdelki; nezadostna proizvodnja; zadolženost; "
           "korupcija …",
           "(1) 22.2 – ena od: reformirati / modernizirati / decentralizirati gospodarstvo; uvesti tržno gospodarstvo; "
           "odpraviti revščino …"]),
        Q(XX, 3, """V prvi polovici devetdesetih let so na ozemlju nekdanje Jugoslavije izbruhnile vojne. Pri reševanju si pomagajte s sliko 16 v barvni prilogi.

23.1. Navedite vzrok za vojne v nekdanji Jugoslaviji.
23.2. Pojasnite, zakaj je bila vojna najhujša v Bosni in Hercegovini.
23.3. Kaj je določal daytonski sporazum?""",
          ["(1) 23.1 – ena od: nacionalizem; mednacionalni spori; težnja Srbov, da bi živeli v eni državi …",
           "(1) 23.2 – ena od: V BiH so živeli Srbi, Hrvati in Bošnjaki z različnimi pogledi na prihodnost države; obstajale "
           "so zamisli o delitvi BiH med Srbijo in Hrvaško. …",
           "(1) 23.3 – ena od: BiH je ostala ena država, razdeljena na Federacijo BiH in Republiko Srbsko. / Zagotovljena "
           "je bila svoboda gibanja in pravica beguncev do vrnitve. …"],
          slika="Slika 16 (barvna priloga): Bosna in Hercegovina po daytonskem sporazumu."),
        Q(XX, 1, "Od leta 2004 naprej so v Evropsko unijo vstopile številne nekdanje socialistične države, večina od njih "
                 "pa je bila pozneje vključena tudi v schengensko območje.\n\nPojasnite pojem schengensko območje.",
          ["(1) ena od: Schengensko območje pomeni odprte notranje meje in prosto gibanje brez nadzora na notranjih mejah "
           "(razen izjemoma). …"]),
        Q(XX, 3, """Na črto pred dogodkom vpišite ustrezno letnico: 1929, 1938, 1949, 1956, 1961, 1991.

______ razpad Sovjetske zveze
______ kristalna noč
______ zlom borze na Wall Streetu
______ ustanovitev gibanja neuvrščenih
______ sueška kriza
______ nastanek Ljudske republike Kitajske""",
          ["(3) 1991; 1938; 1929; 1961; 1956; 1949"],
          dodatno=SEST),
    ]),
]

RAZ1 = {
    1: "Rusija je bila zaveznica Srbije (B), leta 1914 sta bili bitki na Marni in Kolubari (C), značilna je bila "
       "pozicijska (rovovska) vojna (E). Britanija, Francija in Rusija so bile antanta, skandinavske države so ostale "
       "nevtralne, ZDA pa so vstopile na strani antante.",
    2: "Italija je z Londonskim sporazumom dobila obljubo ozemelj (Primorska, Južna Tirolska). Antanti je odprla novo, "
       "soško fronto in razbremenila zahodno bojišče.",
    3: "Nemčija – Versailles (D), Avstrija – Saint-Germain (A), Turčija – Sèvres (C), Madžarska – Trianon (B).",
    4: "Društvo narodov naj bi mirno reševalo spore in ohranjalo mir. Brez ZDA in sprva brez Nemčije in Sovjetske zveze "
       "ter brez lastne vojske ni imelo moči.",
    5: "Začasna vlada ni izstopila iz vojne in ni razdelila zemlje, vladala je lakota. Boljševiki so obljubljali mir, "
       "kruh, zemljo in oblast sovjetov.",
    6: "Med vojno so ženske prevzele moška dela; po vojni so ponekod dobile volilno pravico ter lažji dostop do izobrazbe "
       "in zaposlitve.",
    7: "Krizo so povzročili neomejen liberalizem, borzne špekulacije in prevelika ponudba. Evropa je bila odvisna od "
       "ameriških posojil in trga. Delavci so izgubili delo in živeli v revščini brez socialne podpore.",
    8: "Sovhoz in kolhoz sta kmetijski obliki kolektivizacije (A), elektrifikacija in Gosplan pa del planskega "
       "gospodarstva (B).",
    9: "Demokracijo sta ohranili npr. Češkoslovaška in Finska. Diktature so v krizi obljubljale hitre rešitve. "
       "Totalitarna diktatura obvladuje vse življenje posameznika, avtoritarna zahteva le poslušnost.",
    10: "Primer za Nemčijo: Adolf Hitler je razpustil parlament, prepovedal stranke razen NSDAP in se razglasil za "
        "führerja; nasprotnike je zapiral v taborišča. Brezposelnost je zmanjšal z javnimi deli in oboroževanjem, cilj je "
        "bila avtarkija. Ženska naj bi bila mati, moški vojak. Pred vojno je priključil Avstrijo in Sudete. Za Italijo: "
        "Mussolini, duce, korporativizem, Etiopija in Albanija.",
    11: "Nemčija je na vzhodu iskala »življenjski prostor« in surovine, prebivalce pa je hotela izseliti ali uničiti. "
        "Okupirane države je izkoriščala za surovine, industrijo in prisilno delo.",
    12: "Pravilni so A, C in D. Pétain je vodil kolaboracionistični Vichy, odpor je bil močan tudi v zasedeni Sovjetski "
        "zvezi, odporniki pa so se bojevali tudi s kolaboracionisti.",
    13: "Kolaboracioniste so kaznovali s smrtjo, zaporom, »narodno degradacijo«, izgubo službe in premoženja. Na vzhodu je "
        "bil obračun ostrejši, ker so bile vojne grozote hujše in ker so komunisti hkrati obračunavali s političnimi "
        "nasprotniki.",
    14: "Hladno vojno so zaznamovali dva bloka, oboroževalna in vesoljska tekma, jedrske grožnje in posredniške vojne. "
        "Varšavski pakt so ustanovile Sovjetska zveza, Poljska, Češkoslovaška, Madžarska, Romunija, Bolgarija in "
        "Albanija.",
    15: "Primer za Vzhodno Nemčijo: Varšavski pakt, vladavina ene (komunistične) stranke, cenzura in tajna policija "
        "(Stasi), plansko gospodarstvo z državno lastnino; leta 1990 se je združila z Zahodno Nemčijo. Zahodna Nemčija: "
        "NATO, parlamentarna demokracija, tržno gospodarstvo in Marshallov načrt.",
    16: "Rakete na Kubi bi ogrožale ZDA in bile odgovor na ameriške rakete v Turčiji. Kriza se je končala z umikom "
        "sovjetskih raket s Kube (in ameriških iz Turčije) ter z »rdečim telefonom«.",
    17: "Praška pomlad je prinesla liberalizacijo, odpravo cenzure, decentralizacijo gospodarstva in federacijo. Varšavski "
        "pakt je avgusta 1968 vdrl na Češkoslovaško, Dubčka so odstavili.",
    18: "Po kubanski krizi sta se velesili bali jedrske vojne, oboroževanje pa je bilo izjemno drago.",
    19: "Največ držav je samostojnost dobilo v šestdesetih letih. Pestijo jih odvisnost od nekdanjih kolonialnih sil, "
        "pomanjkanje kapitala, diktature, vojne in umetne meje.",
    20: "Po besedilu Izrael ne priznava pravic Palestincev, uporablja silo in naseljuje zasedena ozemlja. OZN je nemočna, "
        "ker ZDA v Varnostnem svetu z vetom ščitijo Izrael.",
    21: "ZDA so podpirale mudžahide, da bi izčrpale in porazile Sovjetsko zvezo. Sovjeti so se leta 1989 poraženi umaknili.",
    22: "Sovjetsko gospodarstvo je bilo neučinkovito, zadolženo, prežeto s korupcijo in je proizvajalo premalo in slabo. "
        "S perestrojko ga je Gorbačov hotel prenoviti in uvesti elemente trga.",
    23: "Vojne je sprožil nacionalizem (težnja Srbov po eni državi). V BiH so prepleteno živeli trije narodi z različnimi "
        "cilji. Daytonski sporazum je ohranil BiH kot eno državo z dvema entitetama.",
    24: "Schengensko območje je prostor brez kontrol na notranjih mejah, kjer ljudje prosto potujejo.",
    25: "Razpad Sovjetske zveze 1991, kristalna noč 1938, zlom borze 1929, gibanje neuvrščenih 1961, sueška kriza 1956, "
        "LR Kitajska 1949.",
}

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 2: Narodna zgodovina
# ---------------------------------------------------------------------------------------------------------------
POLA2 = [
    R("Antična kulturna dediščina na tleh današnje Slovenije", [
        Q(STARI, 1, """Staroselci na današnjem slovenskem ozemlju so imeli stike z Grki.

Predmete grškega izvora (vojaška oprema iz brona in tudi železa, nakit, posodje) so našli v kultnem središču iz 11. do 9. stol. (pr. Kr.) v Škocjanu blizu Divače. […]. Lončarske izdelke grškega izvora iz obdobja od 7. do 4. stoletja (pr. Kr.) so našli v nahajališčih: Stična, Magdalenska gora, Most na Soči, Poštela na Pohorju, Sevnica, Starše pri Mariboru. To so bili predmeti večinoma iz grških kolonij v južni Italiji.

Navedite gospodarsko dejavnost, ki je povezala Grke z današnjim slovenskim ozemljem.""",
          ["(1) trgovina"]),
        Q(STARI, 2, """Grško mitološko izročilo in zemljepisna imena kažejo, da so Grki poznali naše ozemlje.

Jazon je šel po omenjeni poti iz Črnega morja do Donave, iz Donave po Savi in iz Save v Ljubljanico, ki je v spomin na to popotovanje – tako meni Plinij, dobila ime Nauportus, ladjenosec.

2.1. Kdo je vodil odpravo Argonavtov?
2.2. Kateri dve mesti ob Ljubljanici naj bi ustanovili Argonavti?""",
          ["(1) 2.1 – Jazon",
           "(1) 2.2 – Vrhnika / Nauportus in Emona / Ljubljana (za obe navedbi 1 točka)"]),
        Q(STARI, 2, """V 2. st. pr. Kr. so Rimljani postopoma širili oblast na današnjem slovenskem prostoru. Pri reševanju si pomagajte s sliko 3 v barvni prilogi.

3.1. Ustanovitev katere kolonije je bila ključna za širjenje rimskega vpliva na našem ozemlju?
3.2. Pojasnite, zakaj je bilo slovensko ozemlje strateško pomembno za Rimljane.""",
          ["(1) 3.1 – Akvileja / Aquileia / Oglej",
           "(1) 3.2 – ena od: Čez to območje je potekala trgovina. / Bilo je prometno in vojaško pomembno. / Od tod so "
           "dobivali noriško železo. …"],
          slika="Slika 3 (barvna priloga): zemljevid rimskega osvajanja današnjega slovenskega ozemlja."),
        Q(STARI, 2, """Po rimski osvojitvi slovenskega ozemlja so začela nastajati rimska mesta.

Povežite rimska mesta z njihovim statusom tako, da na črto v levem stolpcu vpišete ustrezno črko iz desnega stolpca: A kolonija · B municipij

______ Emona
______ Neviodun
______ Celeia
______ Petoviona""",
          ["(2) A; B; B; A"],
          dodatno=STIRI),
        Q(STARI, 3, """Med rimskimi mesti na Slovenskem je bila zelo pomembna Emona.

5.1. Na križišču katerih treh pomembnih prometnih poti/mest se je razvila Emona?
5.2. Opišite dve urbanistični značilnosti rimskih mest, ki se kažeta na primeru Emone.
5.3. Kako se imenuje kultura, ki je nastala z mešanjem rimske in staroselske kulture?""",
          ["(1) 5.1 – Celeia / Celje, Neviodun / Krško in Akvileja / Oglej (za tri navedbe 1 točka)",
           "(1) 5.2 – dve od: pravokotna oblika; obzidje; štirje glavni vhodi; pravokotno sekajoče se ulice; forum kot "
           "središče javnega življenja …",
           "(1) 5.3 – provincialna kultura"],
          slika="Slika 1: Emona."),
        Q(STARI, 2, """Ob rimskih bogovih so Rimljani na današnjem slovenskem ozemlju častili tudi druga božanstva.

Bogovom so meščani in trgovci priporočali svoje premoženje in blagor svojih duš. Med njimi so imeli najvidnejše mesto mitreji, svetišča boga Mitra, katerega pet svetišč je bilo odkritih v petovionskih mestnih četrtih; [...] Mednje spada tudi mitraizem, ki se je razširil v antičnem svetu zlasti s trgovci in vojaki.

6.1. Katero vzhodnjaško verovanje je bilo poleg čaščenja rimskih bogov močno razširjeno na današnjem slovenskem prostoru?
6.2. Opišite dve značilnosti tega vzhodnjaškega verovanja.""",
          ["(1) 6.1 – mitraizem",
           "(1) 6.2 – dve od: širili so ga trgovci in vojaki; korenine ima v Mezopotamiji; temelji na menjavanju življenja "
           "in smrti / boju dobrega in zla; častili so ga v mitrejih (podzemnih svetiščih) …"]),
        Q(STARI, 2, """Naši kraji so bili prizorišče ene najpomembnejših bitk pozne rimske dobe.

Severni veter – po tvoji zaslugi – s planin privršal je,
Čete sovragov zasul je z ledeno nevihto, puščice
K strelcem usmerjal nazaj, v vrtincu jim lomil je kopja.
S tabo je Bog: na tvoje povelje požene iz votline
Eol viharjev vojsko, na tvoji strani vojskuje
Samo nebo, na vzrok tvoje trombe zavezniške čete.
Čete vetrov privrše. Zardeli so alpski snegovi,
Frigidus barvo vode je spremenil, pred kupi mrličev
skoraj zastal, ko ne bi ga kri deroča pognala.

7.1. O kateri bitki govori besedilo?
7.2. Pojasnite posledico te bitke za rimsko cesarstvo.""",
          ["(1) 7.1 – bitka pri Frigidu / pri Mrzli reki",
           "(1) 7.2 – ena od: Krščanstvo je dokončno prevladalo nad poganstvom. / Poganstvo so začeli preganjati. …"]),
    ]),
    R("Razvoj zgodovinskih dežel in Slovenci", [
        Q(SREDNJI, 3, """Sredi 6. stoletja so se Slovani začeli naseljevati v vzhodnoalpski prostor. Pri reševanju si pomagajte s sliko 4 v barvni prilogi.

8.1. Navedite smer, iz katere je potekal prvi val slovanske poselitve tega prostora.
8.2. S katerima dvema sosednjima ljudstvoma so se Slovani spopadli v času naseljevanja?
8.3. Pojasnite eno od značilnosti slovanske poselitve tega prostora.""",
          ["(1) 8.1 – ena od: s severa; s severovzhoda; iz današnje Moravske; prek Donave in po dolinah alpskih rek",
           "(1) 8.2 – dve od: Bavarci; Langobardi; Avari",
           "(1) 8.3 – ena od: Poselitev ni bila gosta / bila je neenakomerna. / Zajela je predvsem gričevnat svet in že v "
           "antiki poseljena območja. / Najgostejša je bila v dolinah in kotlinah. …"],
          slika="Slika 4 (barvna priloga): zemljevid naselitve Slovanov v vzhodnoalpski prostor."),
        Q(SREDNJI, 2, """Slovani so s seboj prinesli drugačen način življenja.

9.1. Kako so se imenovala bivališča, v katerih so živeli Slovani?
9.2. Opišite značilnost slovanskega gospodarskega življenja po naselitvi.""",
          ["(1) 9.1 – zemljanke",
           "(1) 9.2 – ena od: (ralno ali požigalno) poljedelstvo; živinoreja; lov; ribolov; planšarstvo …"],
          slika="Slika 2: slovansko bivališče."),
        Q(SREDNJI, 3, "Po naselitvi v Vzhodnih Alpah so Slovani postopoma oblikovali svojo prvo državno tvorbo.\n\n"
                      "Obkrožite črke pred tremi pravilnimi trditvami.",
          ["(1) B", "(1) C", "(1) F"],
          izbire=["Po propadu Samove plemenske zveze so Langobardi obnovili nadoblast nad tem ozemljem.",
                  "Leta 623 je Samo vodil slovanski upor proti Avarom.",
                  "Središče Karantanije je bil Krnski grad.",
                  "Karantanija je nastala v boju proti Avarom na vzhodu in Vandalom na zahodu.",
                  "Del Karantanije je bila tudi Karniola.",
                  "Leta 743 so Slovani skupaj z Bavarci premagali Avare."]),
        Q(SREDNJI, 2, """Z izgubo samostojnosti je bila Karantanija vključena v frankovsko državo, o čemer priča tudi zapis o Hotimirjevi spreobrnitvi.

Nato se je – spet z dovoljenjem gospoda in kralja Pipina – k tem ljudstvom na njihovo prošnjo vrnil Hotimir, ki je tudi že postal kristjan. [...] Hotimirja je ljudstvo sprejelo in mu izročilo knežjo oblast. S sabo je vzel duhovnika Majorana, ki je bil v salzburškem samostanu posvečen v duhovnika.

11.1. Kako imenujemo proces širjenja krščanstva, ki so ga izvajali misijonarji?
11.2. Pojasnite dve značilnosti širjenja krščanstva v Karantaniji.""",
          ["(1) 11.1 – pokristjanjevanje",
           "(1) 11.2 – dve od: pridiganje v domačem jeziku; pokristjanjevanje od zgoraj (najprej knezi in plemstvo); "
           "misijonarji so delovali kot gostje; bogoslužje v latinščini; starim šegam so dajali krščansko vsebino …"]),
        Q(SREDNJI, 2, """V 9. stoletju se je v Spodnji Panoniji razširilo krščanstvo.

Salzburški avtor je o njegovem prihodu in delu zapisal: »[...] dokler si ni neki Grk, po imenu Metodij, na novo izmislil slovanskih črk in z njimi po filozofsko izpodrinil latinski jezik in rimski nauk [...]«

12.1. Navedite imeni misijonarjev, ki sta delovala v Spodnji Panoniji.
12.2. Pojasnite posebnost njunega misijonarskega delovanja.""",
          ["(1) 12.1 – Konstantin (Ciril) in Metod",
           "(1) 12.2 – ena od: Uporabljala sta glagolico / slovansko pisavo. / Prevajala sta verska besedila v slovanski "
           "jezik in uvedla slovansko bogoslužje. …"]),
        Q(SREDNJI, 2, """Oblikovanje dežel na slovenskem ozemlju je eden od pomembnejših zgodovinskih procesov. Pri reševanju si pomagajte s sliko 5 v barvni prilogi.

13.1. Navedite štiri zgodovinske dežele, v katerih je živelo slovensko govoreče prebivalstvo.
13.2. Pojasnite razlog, zakaj je bila pri prebivalcih veliko bolj prisotna deželna kot državna pripadnost.""",
          ["(1) 13.1 – Štajerska, Koroška, Kranjska, Goriška (za štiri navedbe 1 točka)",
           "(1) 13.2 – ena od: Vladar države je bil daleč. / Država je bila jezikovno in etnično zelo raznolika. / Za "
           "svojega voditelja so ljudje imeli deželnega kneza. …"],
          slika="Slika 5 (barvna priloga): zemljevid slovenskih zgodovinskih dežel."),
        Q(SREDNJI, 3, """Celjski grofje so bili domača dinastija z oblastjo nad velikim delom današnjega slovenskega in deloma hrvaškega ozemlja.

Ko je na tak način izkazal grof Herman Celjski dobroto kralju Sigmundu in mu pomagal iz njegovega bridkega ujetništva (op., bil je v ogrskem ujetništvu). [...] Zato je prosil kralj Sigmund grofa Hermana Celjskega za roko njegove mlajše hčerke Barbare, da bi mu jo dal za zakonsko ženo, čemur pa grof Herman sprva ni hotel ugoditi.

14.1. V kakšnem sorodstvenem razmerju sta bila Herman II. Celjski in Sigmund/Sigismund Luksemburški?
14.2. Pojasnite, kaj je za celjske grofe pomenilo povišanje v državne kneze.
14.3. Pojasnite posledico smrti Ulrika II. za rodbino Celjskih.""",
          ["(1) 14.1 – Herman II. je bil Sigismundov tast (oče njegove žene Barbare).",
           "(1) 14.2 – ena od: Bili so podrejeni le cesarju / enakovredni Habsburžanom. / Njihova ozemlja so postala "
           "kneževina. / Dobili so pravico kovanja denarja in ograjno sodišče. …",
           "(1) 14.3 – ena od: Rodbina je izumrla, njeno dediščino so po dedni pogodbi podedovali Habsburžani. …"]),
        Q(SREDNJI, 4, """V visokem srednjem veku so začela nastajati srednjeveška mesta.

Naselbinska dediščina prenekaterega zahodnoistrskega mesta datira iz časa pred prihodom Slovanov na polotok ok. l. 600. Nekatera od njih, npr. naselbino na koprskem otoku, Izolo in Piran, pa so sploh ustanovili in poselili begunci pred novimi slovanskimi prišleki.

Gospodarski pomen mest in trgov v notranjosti Slovenije je bil predvsem v tranzitni trgovini (orientalsko blago in sukno z zahoda na vzhod, živina, kože in baker z vzhoda na zahod, železo s severa na jug). […] Avtonomni organi so se v celinskih mestih razvili iz dveh korenin: iz mestnega sodnika kot zastopnika mestnega gospoda in iz skupščine vseh meščanov.

Obkrožite črko pred izbranim tipom mest: A OBALNA MESTA · B CELINSKA MESTA

15.1. Navedite, kdaj je nastalo največ mest tega tipa.
15.2. Pojasnite, kdo je bil nosilec mestne samouprave.
15.3. Navedite tri gospodarske dejavnosti, s katerimi so se ukvarjali v teh mestih.
15.4. Navedite, kdo je imel status meščana.""",
          ["(1) 15.1 – A: v antiki; B: v 12. / 13. stoletju (visoki srednji vek)",
           "(1) 15.2 – A, ena od: mestno plemstvo (nobiles) …; B, ena od: »pravi meščani« / trgovci; mestni svet; skupščina "
           "vseh meščanov; mestni sodnik …",
           "(1) 15.3 – A, tri od: trgovina; obrt; kmetijstvo (vinogradništvo, oljkarstvo); solinarstvo; ribištvo; denarni "
           "posli …; B, tri od: trgovina; obrt; denarni posli …",
           "(1) 15.4 – A, ena od: mestno plemstvo / patriciji; svobodni koloni; trgovci in obrtniki …; B, ena od: osebno "
           "svobodni prebivalci mesta; trgovci in obrtniki …"]),
        Q(SREDNJI, 2, """Srednjeveški samostani so bili središča kulturnega življenja.

Cistercijanski samostan v Stični je kmalu po ustanovitvi v sredini 12. stoletja imel že lastnega bibliotekarja. V času opata Folklanda je nastalo večje število rokopisov, ki so bili rezultat dela zaposlenih mojstrov v pisarski delavnici, kjer so poleg menihov gostovali tudi laiki iz nemškega prostora. Tam naj bi delovalo enajst pisarjev, devet iluminatorjev, sedem pergaminerjev, izdelovalcev pergamenta, in knjigovez.

16.1. Navedite tri poklice, ki so jih opravljali v skriptorijih.
16.2. Pojasnite kulturni pomen srednjeveških samostanov.""",
          ["(1) 16.1 – tri od: pisar / prepisovalec; iluminator; pergaminer; knjigovez",
           "(1) 16.2 – ena od: knjižnice; šole; prepisovanje knjig; pisanje kronik; ohranjanje rokopisov …"]),
        Q(SREDNJI, 3, """V 15. in 16. stoletju so slovensko ozemlje ogrožali turški vpadi. Pri reševanju si pomagajte s sliko 6 v barvni prilogi.

17.1. V katero slovensko deželo so Turki vpadli najprej?
17.2. Navedite dva srednjeveška trga, ki sta bila povzdignjena v mesto.
17.3. Pojasnite, kako se je zaradi turških vpadov spremenilo življenje podložnikov.""",
          ["(1) 17.1 – Kranjska",
           "(1) 17.2 – dva od: Lož; Višnja Gora; Kočevje; Metlika; Črnomelj; Radovljica …",
           "(1) 17.3 – dve od: odvažanje v ujetništvo; slaba zaščita, zato so sami gradili tabore okoli cerkva; nastanek "
           "pustot; vključitev v črno vojsko; novi davki in dajatve …"],
          slika="Slika 6 (barvna priloga): zemljevid smeri turških vpadov."),
        Q(SREDNJI, 5, """V 16. stoletju so zaostreni odnosi med kmeti in zemljiškimi gospodi pripeljali do kmečkih uporov. Pri reševanju si pomagajte z besediloma in s sliko 7 v barvni prilogi.

Na velikem kmečkem zborovanju pri Novem mestu so se 14. maja uporniki dogovorili, da bodo napadli več gradov. Uporniki so zavzeli grad Mehovo. Nato se je upor z Dolenjske razširil čez Savo na Štajersko. Konec maja so uporniki zavzeli gradova Pilštanj in Podčetrtek. Junija je upor zajel Koroško.
11. junija 1515 je cesar s posebno listino prepovedal uporniško gibanje v vseh treh deželah. S tem je hotel pridobiti čas, da bi plemstvo zbralo vojsko proti upornikom.

Gubec: »Veleizdajalci, ker že leta in leta čakamo na staro pravdo, ker hočemo živeti pošteno, kakor so živeli naši očetje in dedje, ker ne moremo več vleči grajskega pluga in brane, ker je glad prišel v deželo prav zato, ker smo hodili vedno na tlako, svoja polja pa prepuščali usodi. Veleizdajalci, ker krvavimo pred Turkom, stavimo utrdbe iz lastnih teles, ker gospoda noče več pomagati pri zidanju, pošiljamo deputacije, se ponižno klanjamo in prosim za stare pravice […]«

Obkrožite črko pred izbranim kmečkim uporom: A VSESLOVENSKI KMEČKI UPOR · B HRVAŠKO-SLOVENSKI KMEČKI UPOR

V obliki krajšega besedila opišite izbrani kmečki upor tako, da navedete leto kmečkega upora in dve slovenski zgodovinski deželi, ki ju je zajel upor, pojasnite dva vzroka za izbruh upora, opišete eno od značilnost upora in pojasnite dva razloga za njegov neuspeh.""",
          ["(1) leto – A: 1515; B: 1573",
           "(1) dve deželi – A: dve od Štajerska, Koroška, Kranjska; B: Štajerska in Kranjska",
           "(1) dva vzroka – dva od: omejevanje kmečke trgovine; nepravično odmerjanje dajatev in davkov; povečevanje tlake; "
           "prisvajanje srenjske zemlje; nasilje zemljiških gospodov; (A) kuga in potres; (B) nasilni fevdalec Tahy …",
           "(1) značilnost – A, ena od: upanje na posredovanje cesarja Maksimilijana; zahteva po stari pravdi; prve "
           "slovenske tiskane besede; zborovanje v Slovenskih Konjicah …; B, ena od: cesarsko namestništvo v Zagrebu; "
           "svobodno trgovanje; sodelovanje kmetov pri pobiranju dajatev; pridružili so se meščani; uskoki niso "
           "sodelovali; osrednje vodstvo in program …",
           "(1) dva razloga za neuspeh – dva od: brez osrednjega vodstva (A); slaba oborožitev; premalo vojaških izkušenj; "
           "izurjena in dobro oborožena plemiška vojska s konjenico; (A) preveliko zaupanje v cesarja; (B) zaman so "
           "računali na uskoke …"],
          slika="Slika 7 (barvna priloga): zemljevid kmečkih uporov na Slovenskem."),
        Q(SREDNJI, 1, "V 16. stoletju je bil za učinkovitejšo obrambo slovenskih dežel oblikovan poseben obrambni sistem.\n\n"
                      "Obkrožite črko pred novim obrambnim sistemom.",
          ["(1) A"],
          izbire=["Vojna krajina.", "Notranja Avstrija.", "Slovenske dežele."]),
        Q(SREDNJI, 2, """Na prehodu iz srednjega v novi vek se je pospešeno razvijal slovenski kulturni prostor.

20.1. Navedite katerega od humanističnih izobražencev, ki so izhajali iz slovenskega prostora.
20.2. Pojasnite vpliv humanizma na slovenske dežele.""",
          ["(1) 20.1 – ena od: Jakob Gallus; Žiga Herberstein; Andrej Perlach; Matija Hvale; Jurij Slatkonja; Bernard "
           "Pergar; Tomaž Preloka; Brikcij Preprost …",
           "(1) 20.2 – ena od: Humanizem je spodbudil širjenje reformacije. / Višji sloji in meščani so začeli ceniti "
           "izobrazbo. / Ljubljanska škofija je postala središče humanistov. …"]),
        Q(SREDNJI, 2, """V 16. stoletju se je v slovenskem prostoru širila reformacija.

V vsakem mestu, trgu in slednji fari je treba imeti učitelje in šolarje: v mestih in trgih, da se učijo latinsko in nemško, pri farah pa, da se od duhovnikov, kaplanov in cerkovnikov učijo slovenskega črkopisa, branja in pisanja. S tem se bo spet povzdignila stara vera in se razširila po vsem svetu, vzpostavili bomo prave, Bogu všečne Božje službe in molitve, bogaboječnost, poštenje, ljubezen do Boga in med ljudmi, malikovanje pa bo zatrto.

21.1. V katerem jeziku naj bi se po Trubarjevem mnenju učili v župnijskih šolah?
21.2. Pojasnite dva dosežka reformacije na Slovenskem.""",
          ["(1) 21.1 – v slovenščini",
           "(1) 21.2 – dva od: slovenščina kot jezik obredov; protestantska cerkvena organizacija; prevod Biblije; temelji "
           "knjižnega jezika; skrb za šolstvo; prva tiskarna v Ljubljani …"]),
        Q(SREDNJI, 2, """V 16. in 17. stoletju je nastopilo obdobje protireformacije in katoliške obnove.

22.1. Navedite meniški red, ki je pomagal pri katoliški obnovi na Slovenskem.
22.2. Pojasnite dva ukrepa, s katerima so izvajali katoliško obnovo in protireformacijo.""",
          ["(1) 22.1 – jezuiti",
           "(1) 22.2 – dva od: škofovske vizitacije; prepoved protestantskega bogoslužja v mestih in trgih; ukinitev "
           "protestantskih šol; izgon predikantov; sežiganje protestantskih knjig; podiranje protestantskih cerkva; verske "
           "komisije …"]),
        Q(SREDNJI, 3, """Sredi 17. stoletja se je v umetnosti na Slovenskem uveljavil barok. Pri reševanju si pomagajte s sliko 8 v barvni prilogi.

Povežite baročne arhitekturne dosežke z mesti tako, da na črto v levem stolpcu vpišete ustrezno črko iz desnega stolpca: A Koper · B Vipava · C Ljubljana · D Maribor

______ Mestna hiša
______ Lanthierijev dvorec
______ Robbov vodnjak
______ dvorec Betnava
______ stolnica Marijinega vnebovzetja
______ kužno znamenje""",
          ["(3) C; B; C; D; A; D"],
          dodatno=SEST,
          slika="Slika 8 (barvna priloga): zemljevid baročne arhitekturne dediščine na Slovenskem."),
        Q(SREDNJI, 2, """V 18. stoletju je oblast nad Habsburško monarhijo in s tem nad večino slovenskega ozemlja prevzela Marija Terezija.

24.1. Navedite model vladanja Marije Terezije.
24.2. Pojasnite prispevek Marije Terezije na področju šolstva.""",
          ["(1) 24.1 – razsvetljeni absolutizem",
           "(1) 24.2 – ena od: splošna šolska obveznost; različne vrste šol; slovenščina ob nemščini v prvih razredih; prvi "
           "učbeniki v slovenščini …"]),
        Q([STARI, SREDNJI], 3, """Na črto pred dogodkom vpišite ustrezno letnico: 181 pr. Kr., 623, 811, 976, 1436, 1478.

______ nastanek prve znane slovanske državne tvorbe
______ koroški kmečki upor
______ povišanje celjskih grofov v državne kneze
______ ustanovitev Aquileie
______ nastanek vojvodine Koroške
______ Karel Veliki določi mejo med Salzburgom in Oglejem""",
          ["(3) 623; 1478; 1436; 181 pr. Kr.; 976; 811"],
          dodatno=SEST),
    ]),
]

RAZ2 = {
    1: "Grške predmete so na naše ozemlje prinašali trgovci – povezovala jih je trgovina.",
    2: "Argonavte je vodil Jazon; po izročilu naj bi ustanovili Nauportus (Vrhniko) in Emono (Ljubljano).",
    3: "Ključna je bila kolonija Akvileja (181 pr. Kr.). Naše ozemlje je bilo za Rim prometno in vojaško pomembno, prek "
       "njega je potekala trgovina z noriškim železom.",
    4: "Emona in Petoviona sta bili koloniji (A), Neviodun in Celeia municipija (B).",
    5: "Emona je ležala na poti med Akvilejo, Celejo in Neviodunom. Bila je pravokotna, obzidana, s pravokotnimi ulicami, "
       "štirimi vrati in forumom. Mešanica rimske in staroselske kulture je provincialna kultura.",
    6: "Razširjen je bil mitraizem, ki so ga širili vojaki in trgovci; temeljil je na boju dobrega in zla, častili pa so ga "
       "v podzemnih mitrejih.",
    7: "Besedilo opisuje bitko pri Frigidu (394), v kateri je Teodozij premagal pogansko stran; krščanstvo je dokončno "
       "prevladalo.",
    8: "Prvi Slovani so prišli s severa (Moravska). Spopadali so se z Bavarci in Langobardi. Poselitev je bila redka in "
       "neenakomerna, najgostejša v dolinah in kotlinah.",
    9: "Slovani so živeli v zemljankah in se ukvarjali s poljedelstvom, živinorejo, lovom in ribolovom.",
    10: "Pravilni so B, C in F. Po propadu Samove zveze so oblast obnovili Avari, Karantanija se je borila proti Avarom in "
        "Bavarcem, Karniola pa je bila samostojna enota.",
    11: "Proces se imenuje pokristjanjevanje. Potekal je od zgoraj, misijonarji so pridigali v domačem jeziku, bogoslužje "
        "pa je bilo latinsko.",
    12: "V Spodnji Panoniji sta delovala Ciril (Konstantin) in Metod, ki sta uporabljala glagolico in slovansko bogoslužje.",
    13: "Slovenci so živeli na Štajerskem, Koroškem, Kranjskem in Goriškem. Deželna zavest je bila močnejša, ker je bil "
        "vladar daleč, država pa narodno pestra.",
    14: "Herman II. je bil Sigismundov tast. Kot državni knezi so bili Celjani podrejeni le cesarju in enakovredni "
        "Habsburžanom. Z umorom Ulrika II. (1456) je rodbina izumrla, dediščino so dobili Habsburžani.",
    15: "Primer za celinska mesta: večinoma so nastala v 12. in 13. stoletju, vodili so jih mestni sodnik in svet "
        "meščanov, živela so od trgovine in obrti, meščani pa so bili osebno svobodni trgovci in obrtniki. Obalna mesta "
        "so antičnega izvora, vodilo jih je mestno plemstvo, ukvarjala so se tudi s solinarstvom in ribištvom.",
    16: "V skriptorijih so delali pisarji, iluminatorji, pergaminerji in knjigovezi. Samostani so imeli knjižnice in šole "
        "ter ohranjali rokopise.",
    17: "Turki so najprej vdrli na Kranjsko (1408). V mesta so bili povzdignjeni npr. Kočevje in Višnja Gora. Kmetje so "
        "gradili tabore, plačevali nove davke, bili v črni vojski in odvedeni v ujetništvo.",
    18: "Primer za vseslovenski upor 1515: zajel je Kranjsko, Štajersko in Koroško; vzrok so bili večja tlaka in dajatve ter "
        "omejevanje kmečke trgovine. Kmetje so zahtevali staro pravdo in računali na cesarja. Bili so slabo oboroženi in "
        "brez enotnega vodstva, plemiška vojska pa izurjena. Hrvaško-slovenski upor je bil leta 1573 pod Gubcem.",
    19: "Za obrambo pred Turki je nastala Vojna krajina.",
    20: "Humanisti s Slovenskega so bili npr. Jakob Gallus in Žiga Herberstein. Humanizem je dvignil ugled izobrazbe in "
        "utrl pot reformaciji.",
    21: "Trubar je hotel župnijske šole v slovenščini. Reformacija je dala prve knjige, prevod Biblije, temelje knjižnega "
        "jezika in tiskarno v Ljubljani.",
    22: "Katoliško obnovo so vodili jezuiti; protestantske pridigarje so izgnali, šole zaprli, knjige zažigali, verske "
        "komisije pa so preganjale protestante.",
    23: "Mestna hiša in Robbov vodnjak sta v Ljubljani (C), Lanthierijev dvorec v Vipavi (B), dvorec Betnava in kužno "
        "znamenje v Mariboru (D), stolnica Marijinega vnebovzetja v Kopru (A).",
    24: "Marija Terezija je vladala kot razsvetljena absolutistka in uvedla splošno šolsko obveznost (1774).",
    25: "Samova zveza 623, koroški kmečki upor 1478, Celjski državni knezi 1436, Akvileja 181 pr. Kr., vojvodina Koroška "
        "976, meja na Dravi 811.",
}
