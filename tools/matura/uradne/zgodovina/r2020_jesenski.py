# Zgodovina, jesenski rok 2020, 1. izpitni dan (m202-511-1-1, m202-511-1-2, navodila m202-511-1-3)
LETO = 2020
ROK = "jesenski"
DATUM = "27. avgust 2020"
RIC = {
    "pola1": "https://www.ric.si/mma/m202-511-1-1-pdf/2021042913072543/?m=1619694445",
    "pola2": "https://www.ric.si/mma/m202-511-1-2-pdf/2021042913072546/?m=1619694445",
    "ocenjevanje": "https://www.ric.si/mma/m202-511-1-3-pdf/2021042913072584/?m=1619694445",
}

STIRI = "Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka."
SEST = "Za šest pravilnih rešitev 3 točke, za pet ali štiri 2 točki, za tri ali dve 1 točka."

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 1: Obča zgodovina
# ---------------------------------------------------------------------------------------------------------------
POLA1 = [
    R("Vzpon meščanstva in uveljavitev parlamentarizma", [
        Q(SREDNJI, 2, """V 18. stoletju se je v Evropi pojavilo gibanje, v katerem se je uveljavil nov način razmišljanja in nov pogled na družbo.

V vsaki državi obstajajo tri oblasti: zakonodajna oblast, izvršna oblast nad stvarmi, ki so odvisne od pravic ljudstva, in izvršna oblast, povezana s civilnim pravom. Vse bi bilo izgubljeno, če bi imel isti človek v rokah vse tri vrste oblasti: moč sprejemanja zakonov, moč uveljavljanja javnih resolucij in moč razsojanja o zločinih.

1.1. Kako se je imenovalo to gibanje?
1.2. Na katere veje bi se morala deliti oblast?""",
          ["(1) 1.1 – razsvetljenstvo",
           "(1) 1.2 – zakonodajna, izvršna in sodna"]),
        Q(SREDNJI, 2, """Pripadniki novega filozofskega gibanja so imeli velik vpliv na reforme nekaterih vladarjev.

Povežite njihova imena z njihovimi idejami ali dejanji v pravilne pare tako, da v levi stolpec vpišete ustrezno črko osebe iz desnega stolpca: A Charles-Louis de Secondat Montesquieu · B Jean-Jacques Rousseau · C Voltaire · D Denis Diderot

______ družbena pogodba
______ urednik Enciklopedije
______ kritik religije in absolutizma
______ delitev oblasti""",
          ["(2) B; D; C; A"],
          dodatno=STIRI),
        Q(SREDNJI, 3, "Po sedemletni vojni so se v Severni Ameriki zaostrili odnosi med kolonisti in britanskimi oblastmi. Pri "
                      "reševanju si pomagajte s sliko 5 v barvni prilogi.\n\nObkrožite črke pred tremi pravilnimi "
                      "trditvami, ki opisujejo čas ameriške revolucije.",
          ["(1) B", "(1) C", "(1) F"],
          slika="Slika 5 (barvna priloga): nastanek ZDA.",
          izbire=["Eden od avtorjev Deklaracije o neodvisnosti je bil tudi George Washington.",
                  "Nemiri zaradi novih davkov so vrhunec dosegli z bostonsko čajanko.",
                  "Deklaracija o neodvisnosti je bila sprejeta na 3. celinskem kongresu v Philadelphiji.",
                  "Z londonsko mirovno pogodbo je Velika Britanija priznala ameriško neodvisnost.",
                  "Po sprejetju ustave leta 1777 so se Združene države Amerike preoblikovale v zvezno državo.",
                  "Državljanom so zagotovili temeljne človekove in državljanske pravice z Bill of Rights."]),
        Q(SREDNJI, 3, """Leta 1776 je bila sprejeta Deklaracija o neodvisnosti, ki pravi:

Sodimo, da se le-te resnice same po sebi razumejo, da so vsi ljudje ustvarjeni enako, da jim je njihov Stvarnik podaril nekatere neodpravljive pravice, med temi zlasti pravico do življenja, svobode in iskanja sreče. Da so med ljudmi ustanovljene vladavine le z namenom, da bi zagotavljale te pravice. Da črpajo vladavine pravično oblast le iz soglasja tistih, katerim vladajo.

4.1. Glede na zgornje besedilo naštejte tri naravne pravice oz. razsvetljenske ideje.
4.2. Katera dva cilja so želeli uresničiti s sprejetjem Deklaracije o neodvisnosti?
4.3. Kako se je imenovala podobna deklaracija, sprejeta v Franciji leta 1789?""",
          ["(1) 4.1 – tri od: pravica do življenja; pravica do svobode; pravica do iskanja sreče; enakost; suverenost "
           "ljudstva …",
           "(1) 4.2 – dva od: neodvisnost od Velike Britanije; pretrganje stikov z njo; enakost pred zakonom; vlada po volji "
           "ljudstva …",
           "(1) 4.3 – Deklaracija o pravicah človeka in državljana"]),
        Q(SREDNJI, 2, """Ob prihodu Ludvika XVI. na prestol je bila francoska absolutna monarhija v globoki krizi.

Že 1787 so poskušali reformirati državne finance in davčni sistem, toda privilegirani stanovi so zahtevali ustavne spremembe proti vladnim poskusom, da bi odpravili njihovo izvzetost iz obdavčevanja. S sklicem državnih stanov so te poskuse opustili in znova poklicali švicarskega bankirja Jacquesa Neckerja, ki je leta 1781 urejal finance z najemanjem posojil.

5.1. Glede na zgornje besedilo navedite glavni razlog za sklic stanov.
5.2. Pojasnite, zakaj sta privilegirana stanova nasprotovala reformi državnih financ.""",
          ["(1) 5.1 – ena od: finančna kriza; prazna državna blagajna; poskus reforme davkov …",
           "(1) 5.2 – Izgubila bi privilegije in morala plačevati davke."]),
        Q(SREDNJI, 2, """Francoska revolucija se je začela 14. julija 1789.

6.1. S katerim dogodkom, ki ga prikazuje slika 1, se je začela revolucija?
6.2. Pojasnite, zakaj so napadli trdnjavo na sliki 1.""",
          ["(1) 6.1 – napad na Bastiljo",
           "(1) 6.2 – ena od: Bastilja je bila simbol absolutizma; v njej so hoteli dobiti orožje; v njej so bili zaprti "
           "politični zaporniki …"],
          slika="Slika 1: slikovno gradivo k nalogi."),
        Q(SREDNJI, 2, """Septembra 1791 je narodna skupščina sprejela ustavo, kar pa ni omililo zaostrenih političnih in družbenih nasprotij.

7.1. Obkrožite črko pred obliko vladavine, ki jo je po tej ustavi dobila Francija. (A absolutna monarhija · B republika · C ustavna monarhija)
7.2. Katera veja oblasti je bila po tej ustavi v rokah kralja?""",
          ["(1) 7.1 – C (ustavna monarhija)",
           "(1) 7.2 – izvršna oblast"]),
        Q(SREDNJI, 2, """Po smrti kralja Ludvika XVI. se je v konventu vloga žirondincev zmanjševala, naraščal pa je politični pomen jakobincev.

Odpravljeni sta bili poprejšnja preiskava in obramba. Porotniki so se lahko zadovoljili z moralnimi dokazi. Sodišče je moralo izbirati med smrtno kaznijo in oprostitvijo. /…/ Od marca 1793 do 10. junija 1794 je bilo v Parizu 1251 usmrtitev, odtlej pa v nekaj tednih do 9. thermidorja kar 1376.

8.1. Kdo je bil vodja jakobincev?
8.2. Pojasnite dva vzroka, zakaj obdobje njegove vladavine imenujemo »jakobinski teror«.""",
          ["(1) 8.1 – (Maximilien) Robespierre",
           "(1) 8.2 – dva od: brezobzirno nasilje; giljotina kot glavno orožje; množične usmrtitve; usmrtil je tudi svoje "
           "sodelavce (»revolucija žre svoje otroke«) …"]),
        Q(XIX, 1, "Leta 1799 je Napoleon z državnim udarom prevzel oblast v Franciji.\n\nKako se je imenoval zakonik, ki ga "
                  "je izdal Napoleon?",
          ["(1) Civilni zakonik (Code civil, Napoleonov zakonik)"]),
        Q(XIX, 3, """Z vojaškimi pohodi je Napoleon spreminjal politični zemljevid Evrope.

Povežite Napoleonove osvajalske pohode tako, da v levi stolpec vpišete ustrezno črko iz desnega stolpca. Pri reševanju si pomagajte s sliko 6 v barvni prilogi: A Renska zveza · B celinska zapora · C Ilirske province · D pomorska bitka z Veliko Britanijo · E bitka pri Leipzigu · F vojaška odprava v Egipt

______ bitka pri Abukirju
______ bitka pri Trafalgarju
______ bitka pri Jeni
______ poraz pri Borodinu
______ Schönbrunnski mir
______ bitka narodov""",
          ["(3) F; D; A; B; C; E"],
          dodatno=SEST,
          slika="Slika 6 (barvna priloga): Napoleonova osvajanja."),
        Q(XIX, 2, """Po zmagi nad Napoleonom so se septembra 1814 na Dunaju sešli vladarji in vodilni politiki na prvem kongresu moderne dobe, da bi se sporazumeli o novi politični ureditvi Evrope.

Duh poravnave je bil torej več kot konservativen: dejansko je pomaknil uro nazaj. Zasnovan je bil, da prepreči spremembe v svetu, v katerem je le za las manjkalo, pa bi bile sile sprememb pometle z vsemi. /…/ Reakcionarni duh iz leta 1815 je v svoji skrajni obliki, kakršno je utelešal Metternich, nasprotoval vsakršni obliki spremembe, ki ne bi bila odobrena.

11.1. Katera politična tvorba je nadomestila nekdanje Sveto rimsko cesarstvo?
11.2. Opišite dve značilnosti ureditve, ki je prevladala po kongresu v večjem delu Evrope.""",
          ["(1) 11.1 – Nemška zveza",
           "(1) 11.2 – dve od: preprečevanje liberalnih idej; načelo »ničesar spreminjati«; stroga cenzura; politična "
           "represija; prevlada konservativnih idej …"]),
        Q(XIX, 3, """Julijska revolucija v Franciji leta 1830 je močno vplivala na nacionalna gibanja po Evropi.

Najprej so se dvignili prebivalci Bruslja, ki so protestirali zoper oblast severa dežele, nekdanje svobodne Nizozemske, ki si je po priključitvi le-te province popolnoma gospodarsko in politično podrejala. /…/ in sever je pristal na neodvisnost južnih provinc, nekaterih flamskih in drugih valonskih, ki so ustanovile novo belgijsko državo.

12.1. Kakšne so bile posledice julijske revolucije v Franciji?
12.2. Pojasnite vpliv julijske revolucije v Franciji na dogajanje v Belgiji.
12.3. Kakšno obliko vladavine je imela Belgija po letu 1831?""",
          ["(1) 12.1 – ena od: konec oblasti Bourbonov; na oblast je prišel Ludvik Filip Orleanski; konec politične represije; "
           "novi vladar je prisegel parlamentu …",
           "(1) 12.2 – ena od: Belgija se je osvobodila nizozemske nadoblasti; revolucionarno vrenje se je razširilo v Belgijo; "
           "po francoskem vzoru je dobila ustavo",
           "(1) 12.3 – parlamentarna (ustavna) monarhija"]),
        Q(XIX, 4, """V dobi restavracije so se razvile in uveljavile tri idejne predstave o družbi: liberalizem, konservativizem in socializem.

Zagovorniki liberalizma so poudarjali predvsem vladavino prava, svobodo posameznika, ustavne procedure, versko strpnost in univerzalne človekove pravice. Nasprotovali so prerogativam krone, cerkve ali aristokracije, kjerkoli so ti še preživeli.

Konservativizma ni mogoče enostavno predstaviti kot nasprotje demokracije ali vsake spremembe /…/. Kar ga zaznamuje, je njegova zahteva, da se ne ogrozi organske rasti in etabliranih institucij države in družbe – monarhije, Cerkve, socialne hierarhije, lastnine in družine. Od tod njegovo ime iz latinskega conservare – ohraniti.

Obkrožite črko pred izbrano ideologijo: A LIBERALIZEM · B KONSERVATIVIZEM

13.1. V katerem družbenem sloju je prevladovala ta ideologija?
13.2. Kako je opredeljevala vlogo Cerkve v družbi in državi?
13.3. Katero obliko vladavine je zagovarjala?
13.4. Pojasnite, kako je opredeljevala vlogo posameznika v družbi.""",
          ["(1) 13.1 – A: meščanstvo; B: plemstvo (aristokracija)",
           "(1) 13.2 – A, ena od: ločitev Cerkve od države; vera je zasebna zadeva; zmanjšanje vpliva Cerkve; emancipacija "
           "Judov …; B, ena od: »krščanska država«; Cerkev naj odločilno vpliva na posvetne zadeve; nasprotovanje ločitvi "
           "Cerkve in države; zveza »prestola in oltarja« …",
           "(1) 13.3 – A, ena od: ustavna (parlamentarna) monarhija; republika; B: (absolutna) monarhija",
           "(1) 13.4 – A, ena od: poudarjali so vlogo in svobodo posameznika …; B, ena od: država je pomembnejša od "
           "posameznika; prevelika osebna svoboda vodi v kaos …"]),
    ]),
    R("Od nacionalnih gibanj do prve svetovne vojne", [
        Q(XIX, 3, "V prvi polovici 19. stoletja so se nacionalna gibanja razvila zlasti pri narodih, ki so živeli v več "
                  "državah ali v okviru druge države.\n\nObkrožite črke pred tremi pravilnimi trditvami.",
          ["(1) A", "(1) C", "(1) F"],
          izbire=["Po zgledu Belgije so tudi Poljaki leta 1831 odstavili ruskega carja in imenovali začasno vlado.",
                  "Gibanje Mlada Irska je bilo uspešno v boju proti britanski nadvladi leta 1848.",
                  "Drugi srbski upor leta 1815 je Srbom prinesel notranjo samoupravo.",
                  "Vodja drugega srbskega upora je bil Karađorđe (Črni Jurij).",
                  "Grčija je v boju za neodvisnost ostala brez podpore filohelenskih krogov.",
                  "Grčija je postala samostojna z odrinskim mirom (1829) in londonsko konferenco 1830."]),
        Q(XIX, 2, """Leta 1848 je Evropo zajel val revolucij. Marca je izbruhnila tudi revolucija na Dunaju.

15.1. Kateri prvi minister, prikazan na sliki 2, je moral na začetku revolucije zbežati z Dunaja?
15.2. Kaj je leto 1848 prineslo kmetom?""",
          ["(1) 15.1 – (Klemens von) Metternich",
           "(1) 15.2 – ena od: odprava fevdalnega reda; zemljiška odveza (z odškodnino); kmetje so postali osebno svobodni …"],
          slika="Slika 2: portret politika."),
        Q(XIX, 5, """V drugi polovici 19. stoletja sta nastali dve državi, ki sta spremenili politično in gospodarsko podobo Evrope. Izberite eno izmed držav in s pomočjo slike 7 ali 8 v barvni prilogi odgovorite na vprašanja.

V Benetkah in Rimu so razglasili neodvisni republiki. Sicilija in Neapelj sta se obrnila proti svojemu burbonskemu monarhu Ferdinandu II., Karel Albert pa je napovedal »sveto vojno« Avstriji /…/. Vse vstaje so se zlomile pod protinapadi generala Radetzkega /…/. Razmere so se izboljšale desetletje kasneje. Cavourjeva Sardinija se je dejansko ogrela za italijansko stvar, ki naj bi bila najboljša možnost za izgon Avstrijcev.

V letih 1848–1849 se je tako kot Francija in Italija vnela tudi Nemčija; /…/ Nacionalni Vorparlament, ki se je sestal v cerkvi sv. Pavla v Frankfurtu, je sestavil ustavo za poznejši nemški rajh. Toda nobenega od sklepov mu ni uspelo uveljaviti. /…/ Ni se mogel odločiti, ali naj bo Nemčija omejena na nemško etnično ozemlje ali naj vključuje tudi avstrijsko cesarstvo, ki je bilo pretežno nenemško.

Obkrožite črko pred izbrano državo: A ITALIJA · B NEMČIJA

V obliki krajšega razmišljanja opišite nastanek države, pri čemer upoštevajte te elemente: navedite letnico nastanka države; opišite poskuse zedinjenja v revoluciji leta 1848; katera država in politik sta prevzela pobudo in uresničevanje združevanja; pojasnite, zakaj je ravno ta država vodila združevanje; s katero državo (nasprotnico združevanja) se je zapletla v vojno.""",
          ["(1) letnica – A: 1861; B: 1871",
           "(1) poskusi 1848 – A, dve od: v mestih so pregnali tuje gospodarje; v Milanu in Benetkah so razglasili republiko; "
           "Piemont-Sardinija je napovedala vojno Avstriji; sardinski parlament je razglasil združitev z Lombardijo in "
           "Benečijo …; B, dve od: sklicali so vsenemški parlament v Frankfurtu; izvedli volitve; pripravili velikonemški in "
           "malonemški program; sprejeli ustavo in pruskega kralja izvolili za cesarja …",
           "(1) država in politik – A: Piemont (Sardinija) in Cavour; B: Prusija in Bismarck (delne rešitve ne priznamo)",
           "(1) zakaj ta država – A, ena od: Piemont je bil pravna država z liberalnimi načeli; razvito gospodarstvo s tujim "
           "kapitalom; polovica kapitala industrijskih in trgovskih družb na polotoku …; B, ena od: Prusija je bila "
           "gospodarsko najrazvitejša; s carinsko zvezo je nase navezala večino nemških držav; razvita jeklarska in kemijska "
           "industrija ter železnice; ustavna monarhija, privlačna za nemško meščanstvo …",
           "(1) vojna – A: z Avstrijo; B, ena od: s Francijo; z Avstrijo"],
          slika="Sliki 7 in 8 (barvna priloga): združitev Italije v letih 1815–1870; združitev Nemčije v letih 1815–1871."),
        Q(XIX, 2, """Leta 1867 se je Avstrijsko cesarstvo preoblikovalo v dualistično monarhijo.

17.1. Kako se je država imenovala po preoblikovanju?
17.2. Kateri zunanjepolitični vzrok je prisilil cesarja v dualistično preobrazbo?""",
          ["(1) 17.1 – Avstro-Ogrska",
           "(1) 17.2 – ena od: poraz s Prusijo in Italijo leta 1866; Prusija je Avstrijo izključila iz Nemške zveze; Avstrija "
           "je morala Italiji odstopiti Benečijo …"]),
        Q(XIX, 3, """Nemški državnik Otto von Bismarck je pred berlinskim kongresom v govoru nemškemu parlamentu 1878 o bližnjevzhodni krizi dejal:

Vprašanje Dardanel je silno pomembno, če gre za odločitev, ali naj bi Rusija smela Dardanele svojevoljno zapirati ali odpirati. /…/ za čas vojne, torej za najpomembnejši čas, pa bo vedno odločilno, ali je lastnik dardanelskega ključa zaveznik tistih severno od preliva ali pa onih na drugi strani, torej zaveznik Rusije ali nasprotnikov Rusije.

Pri reševanju si pomagajte s sliko 9 v barvni prilogi.

18.1. Zakaj je Bismarck sklical berlinski kongres?
18.2. Navedite države, ki so postale neodvisne po berlinskem kongresu.
18.3. Pojasnite, zakaj so se odnosi med Rusijo in Nemčijo po berlinskem kongresu zaostrili.""",
          ["(1) 18.1 – ena od: Rusija je podprla upore proti Turčiji; Nemčija se je bala ruske prevlade na Balkanu; zahteval "
           "je revizijo miru iz San Stefana …",
           "(1) 18.2 – tri od: Srbija; Črna gora; Romunija (ključ RIC navaja tudi Bolgarijo)",
           "(1) 18.3 – ena od: car je v kongresu videl evropsko koalicijo proti Rusiji; Rusija se je čutila izrinjeno z "
           "Balkana …"],
          slika="Slika 9 (barvna priloga): Balkan po berlinskem kongresu."),
        Q(XIX, 2, """Bogastvo Afrike je evropske države ob koncu 19. stoletja spodbudilo k tekmi za prisvojitev afriškega ozemlja.

Imperialistično politiko so pojmovali kot prizadevanje za zagotovitev surovin in odprtje trga za izdelke. Industrializirane velesile so enostransko izkoriščale zaostala ozemlja.

19.1. Kako imenujemo težnjo po politični in gospodarski nadvladi nad tujim ozemljem?
19.2. Pojasnite tri razloge za kolonialna osvajanja.""",
          ["(1) 19.1 – imperializem",
           "(1) 19.2 – tri od: poceni surovine; poceni delovna sila; novi trgi; ravnovesje moči s sosedi; občutek "
           "večvrednosti in »civiliziranja« …"]),
        Q(XIX, 3, """Do začetka 20. stoletja so si evropske države skoraj v celoti razdelile Afriko. Pri reševanju si pomagajte s sliko 10 v barvni prilogi.

Povežite države in njihove kolonije tako, da na črto v levem stolpcu vpišete ustrezno črko evropske države, ki si je prilastila to ozemlje, iz desnega stolpca: F Francija · N Nemčija · I Italija

______ Libija
______ Kamerun
______ Alžirija
______ Maroko
______ Eritreja
______ Namibija""",
          ["(3) I; N; F; F; I; N"],
          dodatno=SEST,
          slika="Slika 10 (barvna priloga): posest v Afriki pred letom 1914."),
        Q(XIX, 1, "V pričakovanju velike vojne so se velesile začele oboroževati.\n\nPojasnite, zakaj je Nemčija posvetila "
                  "posebno pozornost vojni mornarici.",
          ["(1) ena od: hotela je prehiteti Veliko Britanijo na morju; menila je, da se bo prihodnost velesil odločala na "
           "morju"],
          slika="Slika 3: slikovno gradivo k nalogi."),
        Q(XIX, 2, """Balkanski polotok je zaradi teženj balkanskih narodov kot tudi interesov velesil postal sod smodnika. Balkanski vojni sta bili uvod v prvo svetovno vojno.

22.1. Kaj simbolizira slika 4?
22.2. Katera nova država je nastala po balkanskih vojnah?""",
          ["(1) 22.1 – Balkansko zvezo štirih držav, ki napada (se pripravlja na vojno proti) Turčijo.",
           "(1) 22.2 – Albanija"],
          slika="Slika 4: karikatura."),
        Q(XIX, 1, "Po balkanskih vojnah se razmere na Balkanu niso umirile.\n\nPojasnite, zakaj so se odnosi med "
                  "Avstro-Ogrsko in Srbijo po balkanskih vojnah še bolj zaostrili.",
          ["(1) ena od: Srbija je hotela Veliko Srbijo; podpihovala je protiavstrijsko razpoloženje; obe sta težili k istim "
           "ozemljem; Avstro-Ogrska je v Srbiji videla »balkanski Piemont« …"]),
        Q(XIX, 2, """Konec 19. stoletja in v letih pred prvo svetovno vojno je bil antisemitizem navzoč skoraj v vseh evropskih državah.

Duša judovskega gibanja je bil vse do svoje smrti 1904 pravnik in časnikar Theodor Herzl, po rodu iz Budimpešte. /…/ Vodil je sionistične kongrese, ki so bili nekakšni parlamenti Judov. S pogajanji z osmanskim sultanom v Carigradu in z evropskimi velesilami je nameraval doseči mednarodno zavarovano priznanje za ustanovitev judovske države na palestinskem ozemlju.

24.1. Pojasnite pojem sionizem.
24.2. Kako se je izražal antisemitizem v Rusiji?""",
          ["(1) 24.1 – gibanje za ustanovitev judovske države v Palestini",
           "(1) 24.2 – s pogromi (preganjanjem Judov)"]),
        Q(XIX, 3, """Navedenim dogodkom dodajte ustrezno letnico: 1804, 1814, 1821, 1834, 1870, 1871.

______ kongres Svete alianse v Ljubljani
______ Napoleon postane cesar Francozov
______ začetek delovanja dunajskega kongresa
______ ustanovitev nemške carinske zveze
______ pariška komuna
______ razglasitev tretje republike v Franciji""",
          ["(3) 1821; 1804; 1814; 1834; 1871; 1870"],
          dodatno=SEST),
    ]),
]

RAZ1 = {
    1: "Gibanje je razsvetljenstvo; Montesquieu deli oblast na zakonodajno, izvršno in sodno.",
    2: "Rousseau – družbena pogodba (B), Diderot – Enciklopedija (D), Voltaire – kritika vere in absolutizma (C), "
       "Montesquieu – delitev oblasti (A).",
    3: "Pravilne so B, C in F. Deklaracijo je napisal Jefferson, mir je bil sklenjen v Parizu (1783), ustava pa je iz leta "
       "1787.",
    4: "Deklaracija našteva življenje, svobodo in iskanje sreče; cilj je bil neodvisnost in vlada po volji ljudstva; "
       "francoska je Deklaracija o pravicah človeka in državljana.",
    5: "Stanove so sklicali zaradi prazne blagajne; privilegirana stanova nista hotela plačevati davkov.",
    6: "Revolucija se je začela z napadom na Bastiljo, simbol absolutizma in skladišče orožja.",
    7: "Ustava 1791 je uvedla ustavno monarhijo; kralju je ostala izvršna oblast.",
    8: "Jakobince je vodil Robespierre; teror je pomenil množične usmrtitve z giljotino brez pravega sojenja.",
    9: "Napoleon je izdal Civilni zakonik (1804).",
    10: "Abukir – Egipt (F), Trafalgar – pomorska bitka (D), Jena – Renska zveza (A), Borodino – celinska zapora (B), "
        "Schönbrunn – Ilirske province (C), bitka narodov – Leipzig (E).",
    11: "Sveto rimsko cesarstvo je nadomestila Nemška zveza; prevladala je konservativna ureditev s cenzuro in represijo.",
    12: "Julijska revolucija je pregnala Bourbone in pripeljala Ludvika Filipa; Belgija se je odcepila od Nizozemske in "
        "postala ustavna monarhija.",
    13: "Primer za liberalizem: meščanstvo, ločitev Cerkve in države, ustavna monarhija ali republika, poudarek na "
        "svobodi posameznika. Konservativizem: plemstvo, »prestol in oltar«, monarhija, država nad posameznikom.",
    14: "Pravilne so A, C in F. Mlada Irska ni uspela, drugi srbski upor je vodil Miloš Obrenović, Grke pa so filheleni "
        "podprli.",
    15: "Z Dunaja je zbežal Metternich; kmetje so dobili odpravo fevdalnih bremen (zemljiško odvezo).",
    16: "Primer za Nemčijo: nastala je 1871; leta 1848 je frankfurtski parlament zaman poskušal združitev; združevanje je "
        "vodila Prusija z Bismarckom, ker je bila gospodarsko najmočnejša in vodila carinsko zvezo; vojskovala se je z "
        "Avstrijo in Francijo. Italija: 1861, Piemont in Cavour, vojna z Avstrijo.",
    17: "Po porazu proti Prusiji (1866) je nastala Avstro-Ogrska.",
    18: "Berlinski kongres je popravil ruski mir iz San Stefana; neodvisne so postale Srbija, Črna gora in Romunija, Rusija "
        "pa se je čutila izigrano.",
    19: "To je imperializem; razlogi so bili surovine, trgi, delovna sila in prestiž.",
    20: "Italija: Libija, Eritreja (I); Nemčija: Kamerun, Namibija (N); Francija: Alžirija, Maroko (F).",
    21: "Nemčija je hotela na morju prehiteti Britanijo.",
    22: "Karikatura kaže Balkansko zvezo proti Turčiji; nastala je Albanija.",
    23: "Srbija je hotela Veliko Srbijo in je spodbujala južne Slovane v Avstro-Ogrski.",
    24: "Sionizem je gibanje za judovsko državo v Palestini; v Rusiji so bili pogromi.",
    25: "Ljubljanski kongres 1821, Napoleon cesar 1804, dunajski kongres 1814, carinska zveza 1834, pariška komuna 1871, "
        "tretja republika 1870.",
}

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 2: Narodna zgodovina
# ---------------------------------------------------------------------------------------------------------------
POLA2 = [
    R("Antična kulturna dediščina na tleh današnje Slovenije", [
        Q(STARI, 3, """Pred prihodom Rimljanov so na našem ozemlju živela številna keltska plemena. Pri reševanju si pomagajte s sliko 3 v barvni prilogi.

1.1. Navedite štiri keltska plemena, ki so naseljevala območje današnje Slovenije.
1.2. Po katerih izdelkih so bili Kelti najbolj znani in so jih uvažali celo Rimljani?
1.3. Pojasnite dva strateška razloga, ki sta vplivala na širjenje rimske oblasti na naše ozemlje.""",
          ["(1) 1.1 – štiri od: Kolapijani; Latobiki; Tavriski; Serapili; Sereti; Subokrini; Noriki; Karni",
           "(1) 1.2 – ena od: kovaški izdelki; (keltsko) orožje; izdelki iz železa",
           "(1) 1.3 – dva od: varnostni pomen; izhodišče za širjenje meje proti Podonavju; gospodarske in trgovske povezave; "
           "jantarna pot … (za dva ali enega 1 točka)"],
          slika="Slika 3 (barvna priloga): rimsko osvajanje današnjega slovenskega ozemlja."),
        Q(STARI, 2, """Rimljani so osvojena območja na območju današnje Slovenije upravno razdelili na tri večje upravne enote.

K spodnjim krajem zapišite ime upravne enote, pod katero so sodili. Pri reševanju si pomagajte s sliko 4 v barvni prilogi.
Emona: ______
Petoviona: ______
Celeja: ______
Neviodunum: ______""",
          ["(2) Emona: Italija (X. regija, Venetia et Histria); Petoviona: Panonija; Celeja: Norik; Neviodunum: Panonija "
           "(ključ RIC prizna tudi Norik)"],
          dodatno=STIRI,
          slika="Slika 4 (barvna priloga): naši kraji pod Rimljani."),
        Q(STARI, 3, """Rimska Poetoviona je bila največje rimsko mesto na ozemlju današnje Slovenije. Pri reševanju si pomagajte s sliko 5 v barvni prilogi.

Trajan je več svojim odsluženim vojakom podelil zemljo v zaledju Poetovione. Njihovi nagrobniki pričajo, da gre večinoma za veterane legije XIII. Gemine, ki je prej tu domovala, pa tudi za vojake nekaterih drugih enot. Med njimi naj omenimo le K. Kornelija Vera, ki je prejel dvojno mero zemljišča, kot nam priča njegov nagrobnik, danes vzidan v severno steno mestnega stolpa.

3.1. Iz kakšne naselbine se je razvilo mesto?
3.2. Navedite obrtne dejavnosti, ki so se razvile v mestu.
3.3. Pojasnite, na kakšne načine se je odražala romanizacija v vsakdanjem življenju.""",
          ["(1) 3.1 – iz vojaške naselbine (legijskega tabora)",
           "(1) 3.2 – tri od: steklarstvo; lončarstvo; kamnoseštvo; kovinarstvo …",
           "(1) 3.3 – dva od: oblačenje; državljanske pravice; rimske šege; latinski jezik; nova verovanja (mitraizem, "
           "krščanstvo); urbanizacija …"],
          slika="Slika 5 (barvna priloga): Petovia (Poetoviona) v 2. in 3. stoletju."),
        Q(STARI, 2, """Pomembno vlogo je imela v tistem času tudi rimska Emona.

Na omembe dveh poznoantičnih piscev, Sozomena in Zosima, da je Emono ustanovil Jazon, ko se je /…/ vračal s Kolhide proti domu, se je prvi naslonil Janez Ludvik Schönleben v svojem delu /…/. Zgodba o /…/ ustanovitvi Emone ima še eno različico: po tej Jazon pred gradnjo Emone premaga zmaja, pošast, ki je prebivala v močvirju.

4.1. Kateri grški mit naj bi bil povezan z nastankom Emone?
4.2. Pojasnite, zakaj je Jazon prečkal Emono.""",
          ["(1) 4.1 – mit o Jazonu (Argonavtih)",
           "(1) 4.2 – ena od: vračal se je domov; Argonavti so se prek našega ozemlja vračali v Grčijo; pluli so po "
           "Ljubljanici"]),
        Q(STARI, 3, """Povežite v pravilne pare ostanke materialne antične dediščine s kraji na današnjem slovenskem prostoru tako, da na črto v levem stolpcu vpišete ustrezno črko iz desnega stolpca: A Šempeter v Savinjski dolini · B Ljubljana · C Ptuj · D Drnovo pri Krškem · E Celje · F Ajdovščina

______ obrambni stolp (Claustra Alpium Iuliarum)
______ mitrej
______ kip Emonca
______ Heraklejev tempelj
______ ostanki rimskega pristanišča
______ Spektacijeva grobnica""",
          ["(3) F; C; B; E; D; A"],
          dodatno=SEST),
        Q(STARI, 1, """Leta 394 je na ozemlju današnje Slovenije potekala bitka pri Frigidu.

Na tistem delu (bojišča), kjer so se Rimljani bojevali proti Rimljanom, je bil boj neodločen. Kjer pa so se bojevali za cesarja Teodozija barbarski zavezniki, je bila Evgenijeva stran dosti močnejša. Ko je cesar videl, da so barbari povsem potolčeni, ga je navdala silna bolečina. Vrgel se je na tla in klical Boga na pomoč. Njegova prošnja ni bila zavrnjena.

Pojasnite, zakaj je bil ta zgodovinski dogodek pomemben za celoten Rimski imperij.""",
          ["(1) ena od: poganstvo je bilo dokončno premagano; uveljavilo se je krščanstvo; država je bila zadnjič združena pod "
           "enim cesarjem; premagan je bil zadnji poganski cesar"]),
        Q(STARI, 3, "Slovensko ozemlje je bilo v pozni antiki vse pogosteje prizorišče vpada novih ljudstev.\n\nObkrožite "
                    "črke pred tremi pravilnimi trditvami.",
          ["(1) B", "(1) C", "(1) F"],
          izbire=["Zaradi stalne ogroženosti je naraslo število prebivalcev v mestih.",
                  "Prebivalstvo se je umaknilo v višinske utrdbe ali refugije.",
                  "Višinska naselja so imela razvito cerkveno organizacijo.",
                  "V pozni antiki so v naše kraje vdirali Vandali in Langobardi.",
                  "Leta 642 so se Langobardi iz Panonije preselili v Italijo.",
                  "Po odhodu Langobardov iz Panonije so njihov prostor naselili Slovani."]),
    ]),
    R("Razvoj zgodovinskih dežel in Slovenci", [
        Q(SREDNJI, 3, """Slovanski naselitveni val v vzhodnoalpski prostor se je začel sredi 6. stoletja in doživel vrhunec v zadnjih dveh desetletjih 6. stoletja.

8.1. Zakaj je bil ob prihodu Slovanov ta prostor redko poseljen?
8.2. Kako je naselitev Slovanov vplivala na staroselsko prebivalstvo? V opis vključite dva elementa.
8.3. Pojasnite, zakaj je nastala prva znana državna tvorba, v katero so bili vključeni tudi alpski Slovani.""",
          ["(1) 8.1 – ena od: staroselci so se umikali proti zahodu; zaradi vpadov je bilo veliko naselij požganih; veliko "
           "ljudi je umrlo v spopadih; Langobardi so odšli …",
           "(1) 8.2 – dva od: rimska mesta so bila uničena; razpadla je cerkvena organizacija; izginila sta pismenost in pravni "
           "red; prebivalce so zasužnjili ali pobili; staroselci so prevzemali slovanske navade …",
           "(1) 8.3 – ena od: zaradi upora proti Avarom; zaradi frankovske nevarnosti na zahodu …"]),
        Q(SREDNJI, 2, """Alpski Slovani so po razpadu prve znane državne tvorbe ohranili samostojnost in oblikovali samostojno kneževino Karantanijo.

Jedro Karantanije, ki je ob vseh spremembah od VII. do XI. stoletja ostalo vselej združeno, sestavljajo z gorami zavarovane kotline in doline ob zgornji Dravi in Muri. Okrog tega jedra so razporejene na vzhodu in jugu pokrajine, ki so bile včasih združene z njimi, včasih pa so se odtrgale, podvržene vrhovni oblasti nomadskih ljudstev s središčem v Panonski kotlini.

9.1. Na ozemlju katere današnje države je bila večina ozemlja Karantanije?
9.2. Kje je bilo središče Karantanije?""",
          ["(1) 9.1 – Avstrija",
           "(1) 9.2 – Gosposvetsko polje (Krnski grad)"]),
        Q(SREDNJI, 4, """Na čelu karantanske družbe je bil knez, ki mu je bila oblast predana z ustoličevanjem.

Knez je bil pri Slovencih le prvi med starešinami. In je prejel svojo oblast iz rok preprostega ljudstva, čigar zastopnik je bil kmet na knežjem kamnu. Kmečka noša, živali, požirek vode iz klobuka ga spominjajo, da je iz ljudstva izšel in ga tudi knežje dostojanstvo od njega ne loči. Drugi deli obreda predstavljajo njegovo oblast: Knez je voditelj v vojski in branitelj domovine (mahljaj z mečem), najvišji sodnik in zaščitnik pravice, najvišji duhovnik, pozneje v krščanski dobi varuh prave vere.

10.1. Navedite tri funkcije, ki jih je opravljal knez.
10.2. Kdo je imel pravico po smrti starega kneza izbirati novega?
10.3. Opišite pravice teh, ki so izbirali novega kneza, v karantanski družbi.
10.4. Pojasnite, v čem se je kazala demokratičnost ustoličevanja.""",
          ["(1) 10.1 – tri od: vojskovodja; branitelj domovine; najvišji sodnik; zaščitnik pravice; najvišji duhovnik; varuh "
           "vere",
           "(1) 10.2 – kosezi",
           "(1) 10.3 – dve od: vloga pri ustoličevanju; knežje vojaško spremstvo; pravica nositi orožje; lastno sodstvo",
           "(1) 10.4 – ena od: knez je oblast prejel od ljudstva; bil je preoblečen v kmeta (enakovreden drugim) …"]),
        Q(SREDNJI, 1, "Kako se je imenovala metoda pokristjanjevanja, s katero so Franki v začetnem obdobju širili "
                      "krščanstvo med Karantance?\n\nObkrožite črko pred pravilno rešitvijo.",
          ["(1) C"],
          izbire=["frankovska metoda pokristjanjevanja", "karantanska metoda pokristjanjevanja",
                  "irska metoda pokristjanjevanja"]),
        Q(SREDNJI, 3, """Območje Spodnje Panonije je bilo sredi 9. stoletja vključeno v Vzhodno frankovsko državo.

Pobožni kralj Ludvik je zvedel, da je Pribina z vso dušo vnet za božjo in kraljevo službo. Zato mu je na večkratno prigovarjanje svojih zaupnikov prepustil v last vse, kar je imel prej samo v najemu, z izjemo tistih posesti, ki se zdijo, da pripadajo salzburškemu sedežu /…/.

12.1. Zakaj je kralj Ludvik knezu Pribini podelil v upravljanje mejno grofijo?
12.2. Kateri knez je dosegel politično samostojnost Spodnje Panonije?
12.3. Pojasnite delovanje Konstantina in Metoda v Spodnji Panoniji.""",
          ["(1) 12.1 – Pribina je bil vdan vazal kralja Ludvika.",
           "(1) 12.2 – Kocelj",
           "(1) 12.3 – dva od: uvajala sta slovansko bogoslužje; učila sta slovanske duhovnike; prevajala sta verske knjige; "
           "sestavila sta glagolico (za dva ali enega 1 točka)"]),
        Q(SREDNJI, 2, """V 10. stoletju je današnje slovensko ozemlje prešlo pod Sveto rimsko cesarstvo. Zaradi izjemnega strateškega pomena je bilo organizirano v mejne grofije (marke).

13.1. Kateri družbeno-ekonomski sistem se je oblikoval v tem času?
13.2. Pojasnite značilnosti srednjeveške kolonizacije, ki se je pričela v tem obdobju.""",
          ["(1) 13.1 – fevdalizem",
           "(1) 13.2 – dve od: nižinska kolonizacija; notranja in zunanja; vodili so jo zemljiški gospodje; povečanje "
           "obdelovalnih površin; triletno kolobarjenje; nemško govoreči kolonisti; novi tipi vasi; rast prebivalstva …"]),
        Q(SREDNJI, 2, """Na današnjem slovenskem ozemlju so se utrdile številne plemiške družine in nekatere med njimi so uspele ustvariti dinastična ozemlja.

Povežite plemiške družine z deželami, kjer so imeli največ posesti tako, da črko pred njimi prenesete k deželam: A Eppensteinci · B Traungauci · C Andeški grofje · D Goriški grofje

______ Štajerska
______ Goriška
______ Kranjska
______ Koroška""",
          ["(2) B; D; C; A"],
          dodatno=STIRI),
        Q(SREDNJI, 2, """Po obdobju brezvladja so nemški volilni knezi leta 1273 izvolili novega svetorimskega cesarja.

Grof Rudolf IV. Habsburški je oktobra 1273 ravno oblegal Basel, ko je v taborišče prišel grof Friderik Nürnberški in mu sporočil presenetljivo novico: sedem volilnih knezov cesarstva je v začetku oktobra soglasno izvolilo njega, Rudolfa Habsburškega. Ko je novico prejel še oblegani baselski škof, je zgrožen zaklical: »Ljubi bog, čvrsto drži svoj prestol, sicer ti ga bo Rudolf vzel!« Zdi se, da je že slutil tisto, s čimer noben od volilnih knezov ni računal.

15.1. Zakaj je bila novica o izvolitvi Rudolfa Habsburškega za svetorimskega cesarja presenetljiva za marsikaterega plemiča v cesarstvu?
15.2. Pojasnite, kako si je Rudolf Habsburški zagotovil ozemlje in s tem tudi oblast nad današnjim slovenskim ozemljem.""",
          ["(1) 15.1 – ena od: Rudolf je bil nepomemben fevdalec; ni bil močan ali vpliven vladar",
           "(1) 15.2 – V vojni je porazil češkega kralja Otokarja II. Přemysla in mu vzel ozemlje."]),
        Q(SREDNJI, 1, "Pod Habsburžani je pristala tudi celjska posest. Celjski grofje so vseeno postopoma uspeli vzpostaviti "
                      "številne rodbinske povezave širom Evrope.\n\nKako so te povezave okrepile moč Celjskih grofov?",
          ["(1) ena od: dobili so obsežne posesti; povečal se je njihov ugled; pridobili so politično moč; nove nazive; večjo "
           "gospodarsko moč (kovali so svoj denar)"]),
        Q(SREDNJI, 5, """V visokem srednjem veku so določena ozemlja pridobila številne pravice, kar jih je spremenilo v mestne naselbine. Večina slovenskih mest je nastala od 13. stoletja dalje.

Mesto Lonka leži na ravnem, vendar ob vznožju položnega hriba. Nad njim sta dva gradova, vsak sebi, oba dobro utrjena. Toda lepši je spodnji grad, na katerem stoluje mogočni gospod Jakob Lamberger, mestni glavar in grajski gospod. Malo dlje vstran ima še en, tretji grad. V mestu samem je dvesto petdeset zidanih, vendar s skodlami kritih hiš. Ima cerkev Svetega Jakoba, ki je farna kapela, pozidana s čudovito in lepo umetnostjo. Ob mestu teče proti severu reka, imenovana Sorica (Sovuriza), ki nima toliko vode kot Sora; dobre ribe daje, med katerimi velja postrv za boljše.

Leži na jadranski obali, v Tržaškem zalivu /.../. Na kopenski strani, na vzpetini, je zavarovan s starodavnim obzidjem z vmesnimi stražnimi stolpi, na morski strani pa je utrjen z mogočnim obrambnim stolpom pri morskih Vratih sv. Klemena, ki je opremljen z zadostnim številom topov in vojaških naprav: Ima več trgov, med katerimi se največji ponaša z Monte di Pieta, s Pretorsko palačo, sodno kancelarijo, Fontikom in drugimi, prav tako uglednimi javnimi ter zasebnimi stavbami. Deli se na več ulic, ki se spuščajo z vrha vzpetine in se ob vznožju prepletajo ob morski obali.

Obkrožite črko pred izbranim srednjeveškim mestom: A ŠKOFJA LOKA · B PIRAN

Glede na zgornji besedili in sliko 6 v barvni prilogi v krajšem esejskem razmišljanju zapišite: kateri tip srednjeveškega mesta predstavlja izbrano mesto; dve značilnosti tega tipa mesta; kateri dokument predpisuje pravice meščanom; s katerimi gospodarskimi dejavnostmi so se ukvarjali in pod čigavo oblastjo je bilo mesto.""",
          ["(1) tip – A: celinsko mesto; B: obalno (primorsko) mesto",
           "(1) značilnosti – A, dve od: obdano z obzidjem; nastalo v visokem srednjem veku; na čelu mestni svet s sodnikom; "
           "prebivalci se ukvarjajo s trgovino in obrtjo …; B, dve od: mesto se je raztezalo v zaledje; kontinuiteta iz "
           "antike; samouprava v obliki komune; prebivalci se ukvarjajo s kmetijstvom, trgovino in obrtjo … (za obe navedbi "
           "1 točka)",
           "(1) dokument – A, ena od: mestni statut; ustanovitvena listina …; B, ena od: komunalni zakonik; mestni statut …",
           "(1) dejavnosti – A, dve od: trgovina; obrt; fužinarstvo (železarstvo); ribištvo …; B, dve od: trgovina; obrt; "
           "solinarstvo; ribolov; oljkarstvo; vinogradništvo …",
           "(1) oblast – A: freisinški škofje; B: Beneška republika"],
          slika="Slika 6 (barvna priloga): gospodarstvo in trgovina na Slovenskem v poznem srednjem veku."),
        Q(SREDNJI, 2, """Kljub številnim rodbinskim povezavam in dogovorjenimi zakonskimi zvezami vse poroke Celjskih grofov niso bile odobrene s strani preostale družine.

18.1. Zakaj Veronika Deseniška ni bila primerna za nevesto Friderika II.?
18.2. Pojasnite usodo Veronike Deseniške.""",
          ["(1) 18.1 – ena od: bila je nižjega plemiškega rodu (ni bila primernega stanu); rodbina s poroko ni dobila "
           "posesti",
           "(1) 18.2 – ena od: obtožili so jo čarovništva; sodišče ga ni dokazalo, zato so jo (verjetno) umorili"]),
        Q(SREDNJI, 2, """V srednjem veku sta se na Slovenskem uveljavila dva različna arhitekturna sloga.

Na prazni črti pod sliki 1 in 2 napišite, kateremu arhitekturnemu slogu pripadata objekta.
Slika 1: ______
Slika 2: ______""",
          ["(1) slika 1: romanika (romanski slog)",
           "(1) slika 2: gotika (gotski slog)"],
          slika="Slika 1: Bazilika Žalostne Matere Božje (Stična). Slika 2: Žička kartuzija."),
        Q(SREDNJI, 2, """V srednjem veku so imeli na kulturnem področju zelo pomembno vlogo samostani.

20.1. Navedite dva meniška redova, ki sta delovala na ozemlju današnje Slovenije.
20.2. Pojasnite, na kakšne načine so samostani utrjevali vlogo na kulturnem področju.""",
          ["(1) 20.1 – dva od: cistercijani; benediktinci; kartuzijani; frančiškani; dominikanci …",
           "(1) 20.2 – dva od: prepisovanje knjig; šole; širjenje umetnosti; bogate knjižnice …"]),
        Q(SREDNJI, 3, "V 15. stoletju so slovenske dežele začeli ogrožati Turki.\n\nObkrožite črke pred tremi pravilnimi "
                      "trditvami, ki opisujejo čas turških vpadov.",
          ["(1) B", "(1) C", "(1) F"],
          izbire=["Turško osvajanje proti severu se je okrepilo po zasedbi Dunaja leta 1453.",
                  "Deželni stanovi so za zaščito dežel sprejeli nove obrambne rede.",
                  "Obrambni pas vzdolž meje se je izoblikoval v Vojno krajino.",
                  "Kmetje so se pred Turki skrivali v utrdbah, imenovanih refugije.",
                  "Plemstvo je sestavljalo črno vojsko, kamor so vpoklicali vsakega 20. plemiča.",
                  "Najhujše obdobje vpadov je bilo za časa sultana Sulejmana Veličastnega."]),
        Q(SREDNJI, 3, """Turški vpadi so močno prizadeli slovenske dežele.

Monštrance, kelihe, mašno obleko, knjige, oltarna pregrinjala in druge cerkvene dragocenosti so Turki ugrabili: božje hiše so spremenili v hleve, kjer so plesali in počenjali najostudnejše razuzdanosti. Duhovnike so sežigali, potapljali ali drugače morili, mnoge so odgnali v bridko suženjstvo.

22.1. Navedite demografske posledice turških vpadov.
22.2. Navedite gospodarske posledice turških vpadov.
22.3. Pojasnite, kako so turški vpadi vplivali na pojav kmečkih uporov.""",
          ["(1) 22.1 – dve od: pustote; priseljevanje pravoslavnih uskokov; veliko ubitih; mnogo odpeljanih v suženjstvo … "
           "(za dve ali eno 1 točka)",
           "(1) 22.2 – dve od: gospodarsko izčrpane dežele; manj obdelanih kmetij; rop dobrin; velika materialna škoda; "
           "nazadovanje trgovine in obrti …",
           "(1) 22.3 – dve od: kmetje so bili davčno bolj obremenjeni; bili so najmanj zaščiteni; zaradi črne vojske so bili "
           "vojaško bolj usposobljeni … (za dve ali eno 1 točka)"]),
        Q(SREDNJI, 1, "Kmečki upori so bili posledica nezadovoljstva kmetov zaradi slabega gospodarskega položaja.\n\nNa kaj "
                      "so se sklicevali kmetje ob zavračanju novih bremen, ki so jim jih nalagali zemljiški gospodje? "
                      "Obkrožite črko pred pravilno rešitvijo.",
          ["(1) B"],
          izbire=["na zemljiški kataster", "na staro pravdo", "na puntarski pfening"]),
        Q(SREDNJI, 2, """Leta 1573 je izbruhnil kmečki upor, ki se je razširil čez mejo današnjega slovenskega ozemlja.

Del zapisnika iz zaslišanja Ivana Svrača:
Nameravali smo odpraviti dajatve, davke in vsa druga bremena in pobiti tiste zemljiške gospode, ki so nam nasprotovali. Govorili smo tudi, da bomo potem, ko premagamo zemljiško gospodo, v Zagrebu ustanovili cesarsko oblast. Sami bi potem pobirali davke, dajatve in vse dohodke, sami bi tudi skrbeli za varnost naših meja, ker zemljiški gospodje tako ne skrbijo za meje.

24.1. Glede na zgornje besedilo navedite cilje hrvaško-slovenskega kmečkega upora.
24.2. Pojasnite, kaj se je zgodilo z vodjem upora.""",
          ["(1) 24.1 – dva od: premagati zemljiško gospodo; v Zagrebu ustanoviti cesarsko oblast; sami pobirati davke in "
           "dajatve; sami skrbeti za obrambo meje",
           "(1) 24.2 – ena od: okronali so ga z žarečo železno krono; dali so ga razčetveriti; bil je usmrčen"]),
        Q(SREDNJI, 3, """Pred naštete dogodke dodajte letnice: 1456, 1461, 1515, 1550, 1575, 1584.

______ Abecednik in Katekizem
______ tiskarna Mandelca v Ljubljani
______ Ulrik II. ubit v Beogradu
______ Dalmatinova Biblija
______ 1. vseslovenski kmečki upor
______ ustanovitev ljubljanske škofije""",
          ["(3) 1550; 1575; 1456; 1584; 1515; 1461"],
          dodatno=SEST),
    ]),
]

RAZ2 = {
    1: "Na našem ozemlju so živeli npr. Tavriski, Latobiki, Kolapijani in Noriki; sloveli so po železu in orožju. Rimljani "
       "so prostor zavzeli, ker je varoval Italijo in vodil proti Podonavju.",
    2: "Emona je spadala v Italijo (X. regija), Petoviona in Neviodunum v Panonijo, Celeja v Norik.",
    3: "Petoviona je nastala iz legijskega tabora; razvili so se steklarstvo, lončarstvo in kamnoseštvo; ljudje so "
       "prevzemali latinščino, navade in kulte.",
    4: "Po mitu o Argonavtih je Jazon ob vrnitvi s Kolhide plul po Ljubljanici in ustanovil Emono.",
    5: "Stolp – Ajdovščina (F), mitrej – Ptuj (C), Emonec – Ljubljana (B), Heraklejev tempelj – Celje (E), pristanišče – "
       "Drnovo (D), Spektacijeva grobnica – Šempeter (A).",
    6: "Z bitko pri Frigidu je krščanstvo dokončno premagalo poganstvo.",
    7: "Pravilne so B, C in F: prebivalci so se iz mest umikali v višinska naselja s cerkvami, za Langobardi (ki so "
       "Panonijo zapustili leta 568) pa so prišli Slovani.",
    8: "Prostor je bil redko poseljen, ker so staroselci bežali pred vpadi; Slovani so uničili mesta in cerkveno "
       "organizacijo. Samova zveza je nastala zaradi upora proti Avarom.",
    9: "Večina Karantanije je bila na današnjem Koroškem v Avstriji; središče je bilo pri Krnskem gradu na Gosposvetskem "
       "polju.",
    10: "Knez je bil vojskovodja, sodnik in duhovnik; izbirali so ga kosezi, ki so imeli posebno pravo in orožje; "
        "demokratičnost se kaže v predaji oblasti iz rok kmeta.",
    11: "Karantance so pokristjanjevali po irski metodi (C).",
    12: "Pribina je dobil grofijo kot zvest vazal; samostojnost je dosegel Kocelj, pri katerem sta Konstantin in Metod "
        "uvedla slovansko bogoslužje in glagolico.",
    13: "Oblikoval se je fevdalizem; kolonizacija je s kolonisti in triletnim kolobarjenjem poselila nižine.",
    14: "Štajerska – Traungauci (B), Goriška – Goriški (D), Kranjska – Andeški (C), Koroška – Eppensteinci (A).",
    15: "Rudolf je veljal za nepomembnega grofa; z zmago nad Otokarjem II. (1278) je dobil avstrijske in naše dežele.",
    16: "S porokami so Celjani dobili posesti, ugled in politični vpliv.",
    17: "Primer za Piran: obalno mesto z antično kontinuiteto in komuno, statut, solinarstvo, ribolov in trgovina, pod "
        "Beneško republiko. Škofja Loka: celinsko mesto z obzidjem, statut, obrt in trgovina, pod freisinškimi škofi.",
    18: "Veronika je bila nižjega rodu; obtožili so jo čarovništva in jo dali umoriti.",
    19: "Stiška bazilika je romanska, Žička kartuzija gotska.",
    20: "Na Slovenskem so delovali npr. cistercijani (Stična) in kartuzijani (Žiče); samostani so prepisovali knjige in "
        "imeli šole.",
    21: "Pravilne so B, C in F. Turki so leta 1453 zavzeli Carigrad (ne Dunaja), kmetje so se zatekali v tabore, črno "
        "vojsko pa so sestavljali kmetje.",
    22: "Vpadi so prinesli smrt, ujetništvo in pustote, uničili gospodarstvo, kmetje pa so zaradi davkov in lastne obrambe "
        "postajali bolj uporni.",
    23: "Kmetje so se sklicevali na staro pravdo (B).",
    24: "Uporniki so hoteli premagati gospodo in v Zagrebu postaviti cesarsko oblast; Matija Gubec je bil okronan z "
        "žarečo krono in usmrčen.",
    25: "Abecednik in Katekizem 1550, Mandelčeva tiskarna 1575, Ulrik II. 1456, Dalmatinova Biblija 1584, vseslovenski upor "
        "1515, ljubljanska škofija 1461.",
}
