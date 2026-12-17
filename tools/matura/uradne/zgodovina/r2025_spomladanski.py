# Zgodovina, spomladanski rok 2025 (M251-511-1-1, M251-511-1-2, navodila M251-511-1-3)
LETO = 2025
ROK = "spomladanski"
DATUM = "9. junij 2025"
RIC = {
    "pola1": "https://www.ric.si/mma/M251-511-1-1.pdf/2025101311090965/?m=1760346549",
    "pola2": "https://www.ric.si/mma/M251-511-1-2.pdf/2025101311090984/?m=1760346549",
    "ocenjevanje": "https://www.ric.si/mma/M251-511-1-3.pdf/2025101311091093/?m=1760346550",
}

STIRI = "Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka."
SEST = "Za šest pravilnih rešitev 3 točke, za pet ali štiri 2 točki, za tri ali dve 1 točka."

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 1: Obča zgodovina
# ---------------------------------------------------------------------------------------------------------------
POLA1 = [
    R("Razvoj demokracije", [
        Q(XX, 3, "Leta 1914 se je začela prva svetovna vojna. Pri reševanju si pomagajte s sliko 6 v barvni prilogi.\n\n"
                 "Obkrožite črke pred tremi pravilnimi trditvami.",
          ["(1) C", "(1) D", "(1) F"],
          slika="Slika 6 (barvna priloga): zemljevid Evrope s taboroma antantnih in centralnih sil ter nevtralnimi "
                "državami.",
          izbire=["Tabor centralnih sil so sestavljale Nemčija, Avstro-Ogrska, Grčija in Bolgarija.",
                  "Pričakovanja, da bo vojna kratka, so bila strnjena v izrek »do velike noči bomo doma«.",
                  "Italija je leta 1915 prestopila v tabor antantnih sil.",
                  "Španija, Nizozemska in Albanija niso vstopile v prvo svetovno vojno.",
                  "Švedska je bila edina skandinavska država, ki se ni vojskovala v prvi svetovni vojni.",
                  "Carska Rusija je bila v prvi svetovni vojni zaveznica Kraljevine Črne gore."]),
        Q(XX, 2, """Leta 1917 so v prvo svetovno vojno vstopile Združene države Amerike.

2.1. Opišite en vzrok za vstop ZDA v prvo svetovno vojno.
2.2. Pojasnite, kaj je vstop ZDA v vojno pomenil za antantne sile.""",
          ["(1) 2.1 – ena od: Nemčija je ogrožala gospodarske interese ZDA in (civilne) morske poti. / Nemčija je kršila "
           "mednarodno pravo na morju / razglasila neomejeno podmorniško vojno. / Leta 1915 je bila potopljena potniška "
           "ladja Lusitania z ameriškimi državljani. / Ameriško javno mnenje je podpiralo vstop v vojno. / Antantne "
           "države so bile zadolžene pri ZDA. …",
           "(1) 2.2 – ena od: Antanta je dobila premoč nad centralnimi silami. / Razmerje sil se je prevesilo na stran "
           "antante. / Antantne sile so se močno okrepile. …"]),
        Q(XX, 2, """Po prvi svetovni vojni so bile sklenjene mirovne pogodbe s poraženimi državami.

Povežite države s kraji, kjer so bile sklenjene mirovne pogodbe z njimi, tako da na črto v levem stolpcu vpišete ustrezno črko iz desnega stolpca: A Sevres · B Saint Germain · C Trianon · D Versailles

______ Avstrija
______ Turčija
______ Nemčija
______ Madžarska""",
          ["(2) B; A; D; C"],
          dodatno=STIRI),
        Q(XX, 1, "S prvo svetovno vojno se je spremenila tradicionalna vloga žensk v družbi.\n\nOpišite dve spremembi v "
                 "prid enakopravnosti žensk, ki ju je prinesla prva svetovna vojna.",
          ["(1) dve od: Več držav je uzakonilo žensko volilno pravico. / Ženskam je bil olajšan dostop do izobrazbe. / "
           "Ženske so se začele množično zaposlovati. / Ženske so opravljale tudi tradicionalno moška dela. …"],
          slika="Slika 1: fotografija sufražetk Annie Kenney in Christabel Pankhurst."),
        Q(XX, 3, """Prva svetovna vojna je Rusijo pripeljala na rob propada. Februarja 1917 je bil car odstavljen in vzpostavljena je bila začasna vlada.

Vsekakor je revolucija trajala že osem mesecev, a pokazati je bilo mogoče bore malo. Medtem so začeli vojaki reševati vprašanje miru s tem, da so preprosto uhajali domov, kmetje so požigali graščine in prevzemali veleposestva, delavci so sabotirali in stavkali. […] Politika začasne vlade je nihala med neučinkovitimi reformami in strogimi prisilnimi ukrepi. […] Ljudstvo je […] prehajalo k boljševikom, ki so se zavzemali za mir, zemljo in delavsko kontrolo nad industrijo in za vlado delavskega razreda.

5.1. Zakaj je bilo ljudstvo nezadovoljno z začasno vlado?
5.2. Navedite tri načine, kako je ljudstvo izražalo svoje nezadovoljstvo.
5.3. Navedite tri obljube boljševikov.""",
          ["(1) 5.1 – dve od: Rusija ni izstopila iz vojne. / Vladalo je pomanjkanje / lakota. / Naraščala je "
           "brezposelnost. / Vlada ni izpolnila obljub o razdelitvi zemlje. / Izvajala je prisilne ukrepe. …",
           "(1) 5.2 – tri od: dezerterstvo / beg iz vojske; demonstracije / protesti; stavke; sabotaže; prevzemanje "
           "veleposestev; požiganje graščin …",
           "(1) 5.3 – tri od: mir / izstop iz vojne; zemlja / agrarna reforma; kruh / odprava lakote; delavska / sovjetska "
           "vlada; nadzor delavcev nad proizvodnjo …"]),
        Q(XX, 2, """Po prvi svetovni vojni je revolucionarno vrenje zajelo tudi druge evropske države.

Vseeno pa je nemška revolucija leta 1918 potrdila upe ruskih boljševikov, še sploh zato, ker je bila […] tega leta dejansko proglašena kratkotrajna socialistična republika, spomladi 1919, po umoru njenih voditeljev, pa je bila v Münchnu […] za kratek čas ustanovljena sovjetska republika. To se je prekrivalo z drugim in resnejšim poskusom prenosa boljševizma na Zahod, namreč z madžarsko sovjetsko republiko med marcem in julijem 1919.

6.1. V katerih dveh državah je bilo po prvi svetovni vojni revolucionarno vrenje najmočnejše?
6.2. Opišite, kako sta se končali revolucionarni gibanji v teh dveh državah.""",
          ["(1) 6.1 – Nemčija in Madžarska (za obe navedbi 1 točka)",
           "(1) 6.2 – ena od: Gibanji sta bili nasilno zatrti / ju je zatrla vojska. / Voditelji so bili umorjeni / zaprti "
           "/ so pobegnili v tujino. …"]),
        Q(XX, 3, """V obdobju med obema vojnama so diktature izpodrinile demokracijo. Pri reševanju si pomagajte z besedilom in s sliko 7 v barvni prilogi.

Leta 1918 je bila demokracija zmagoslavna, dvajset let pozneje pa je tako rekoč izumrla. Morda je bilo neizogibno, da je propadla v času politične krize in gospodarskega nemira. […] V začetku tridesetih let so prevladovali znaki, da se večina Evropejcev ni pripravljena boriti zanjo; obstajale so dinamične nedemokratične alternative, ki so ustrezale izzivom modernosti. Evropa je odkrila druge, avtoritarne oblike političnega reda, ki niso bile tuje njenim tradicijam in ki niso bile nič manj učinkovite pri urejanju družbe, industrije in tehnologije.

7.1. Navedite dve evropski državi, ki sta nastali po prvi svetovni vojni in ohranili demokratično ureditev do druge svetovne vojne.
7.2. Pojasnite, zakaj so diktature izpodrinile demokratične sisteme.
7.3. Pojasnite bistveno razliko med totalitarno in avtoritarno diktaturo.""",
          ["(1) 7.1 – dve od: Češkoslovaška; Finska; Irska; Islandija",
           "(1) 7.2 – ena od: Demokracija je počasna pri odločanju. / Diktature ponujajo hitre rešitve težav. / Krizne "
           "razmere ljudi prestrašijo, zato se zatečejo k skrajnim idejam. / Kompromise je v krizi težko doseči. / Mnoge "
           "države niso imele demokratične tradicije. …",
           "(1) 7.3 – ena od: Avtoritarna oblast ne posega v zasebnost posameznika, totalitarna si ga povsem podredi. / "
           "Totalitarna oblast hoče ustvariti »novega človeka«, avtoritarna zahteva le poslušnost. …"],
          slika="Slika 7 (barvna priloga): zemljevida političnih sistemov v Evropi po prvi svetovni vojni (A) in tik pred "
                "drugo svetovno vojno (B)."),
        Q(XX, 2, """Leta 1933 je v Nemčiji oblast prevzela nacistična stranka z Adolfom Hitlerjem na čelu. Pri reševanju si pomagajte s sliko 8 v barvni prilogi.

8.1. Opišite, kako se je Hitler polastil popolne oblasti.
8.2. Navedite dve ozemeljski širitvi Nemčije pred drugo svetovno vojno.""",
          ["(1) 8.1 – dve od: Razpustil je parlament. / Ukinil je stranke razen NSDAP in sindikate. / Nasprotnike je "
           "ustrahoval in zapiral v koncentracijska taborišča. / Ukinil je funkcijo predsednika in se razglasil za "
           "führerja. / Odpravil je svobodo tiska, izvajal propagando. / Ljudi je nadziral gestapo. / V noči dolgih nožev "
           "je obračunal z vodstvom SA. …",
           "(1) 8.2 – dve od: Sudeti; Avstrija; Češka; Moravska; Memel"],
          slika="Slika 8 (barvna priloga): zemljevid nemških osvojitev pred začetkom druge svetovne vojne."),
        Q(XX, 1, "Nacistična ideologija je moškim in ženskam odredila različni družbeni vlogi.\n\nPojasnite nacistični "
                 "pogled na družbeno vlogo moških in žensk.",
          ["(1) ena od: Ženske naj bi rodile čim več otrok, moški pa naj bi se vojskovali / opravljali moška dela. / Ženska "
           "naj bi bila predvsem mati, žena in gospodinja, moški vojak, delavec ali kmet. …"],
          slika="Slika 2: nacistični propagandni plakat."),
        Q(XX, 3, """Totalitarni režimi izvajajo strog nadzor nad ljudmi in vzgajajo mladino v duhu svoje ideologije.

Povežite organizacije v Italiji, Nemčiji in Sovjetski zvezi z njihovo dejavnostjo tako, da na črto v levem stolpcu vpišete ustrezno črko iz desnega stolpca: A mladinska organizacija · B tajna policija

______ Hitler Jugend
______ Opera Nazionale Balilla
______ Gestapo
______ OVRA
______ Komsomol
______ NKVD""",
          ["(3) A; A; B; B; A; B"],
          dodatno=SEST),
        Q(XX, 3, """Španska državljanska vojna v letih 1936–1939 je bila posledica globokih družbenih nasprotij.

Edvard Kocbek je razmere v Španiji v prvih desetletjih 20. stoletja opisal z naslednjimi besedami:
Prvi vzrok tiči v nemogočem gospodarskem položaju španskega ljudstva, predvsem v nerešenem agrarnem vprašanju. […] Zelo majhna plast plemičev, industrijalcev in bogatih meščanov vlada neomejeno s svojim kapitalom ter živi v bogastvu in razkošju, velika večina pa v nevrednih, včasih celo v živalskih razmerah. Zato je razumljivo, da razlika med obema svetovoma ni le gospodarska. V Španiji obstaja močno razredno sovraštvo, veliko družbeno nasprotje, kakor ga ni več zlepa najti.

11.1. Opišite družbene razmere v Španiji v prvih desetletjih 20. stoletja.
11.2. Navedite oba nasprotna tabora v španski državljanski vojni.
11.3. Pojasnite, kako so se na špansko državljansko vojno odzvale evropske velesile.""",
          ["(1) 11.1 – dve od: Ozek sloj (veleposestniki, plemstvo, industrialci) je živel v bogastvu, večina pa v revščini. "
           "/ Agrarno vprašanje ni bilo rešeno. / Med bogatimi in revnimi je bilo veliko razredno nasprotje. / Moč so "
           "imeli veleposestniki, industrialci, Cerkev in vojska. …",
           "(1) 11.2 – republikanci / Ljudska fronta / vladni tabor in nacionalisti / pučisti / frankisti (za obe navedbi "
           "1 točka)",
           "(1) 11.3 – dve od: Sovjetska zveza je pomagala republikancem. / Francija in Velika Britanija sta bili "
           "nevtralni. / Nemčija in Italija sta pomagali nacionalistom / Francu. …"]),
    ]),
    R("Sodelovanje in konflikti v 20. stoletju", [
        Q(XX, 3, "Z nemškim napadom na Poljsko 1. septembra 1939 se je začela druga svetovna vojna.\n\nObkrožite črke "
                 "pred tremi pravilnimi trditvami.",
          ["(1) A", "(1) D", "(1) F"],
          izbire=["Sovjetska zveza je po zasedbi Poljske napadla Finsko in zatem zasedla še pribaltske države.",
                  "Francija in Velika Britanija sta bili dobro pripravljeni na vojno z Nemčijo.",
                  "Na Poljskem se je razmahnilo najmočnejše odporniško gibanje v Evropi.",
                  "ZDA so vstopile v vojno po japonskem napadu na Pearl Harbour decembra 1941.",
                  "Do preobrata v vojni je prišlo po nemškem porazu pri Moskvi marca 1943.",
                  "Veliki trije so se prvič srečali na konferenci v Teheranu konec leta 1943."]),
        Q(XX, 2, """Na konferenci v Potsdamu poleti 1945 so voditelji Sovjetske zveze, ZDA in Velike Britanije sprejeli sklep o denacifikaciji Nemčije. V potsdamskem sporazumu so med drugim zapisali:

Zapreti in predati sodišču je treba vse vojne zločince in osebe, ki so sodelovale pri načrtovanju ali uresničevanju nacističnih ukrepov. Zapreti je treba vse voditelje nacistične stranke, vplivne privržence nacizma in vodje nacističnih uradov in organizacij ter vse druge osebe, ki so nevarne za zasedbene sile in njihove cilje. Vse člane nacistične stranke, ki so več kot formalno sodelovali v njeni dejavnosti, in vse druge osebe, ki so sovražno razpoložene do zavezniških ciljev, je treba odstraniti iz javnih in poljavnih služb in z odgovornih položajev v pomembnih zasebnih podjetjih.

13.1. Navedite tri vrste kazni, ki so po vojni doletele vojne zločince in druge sodelavce nacizma.
13.2. Pojasnite, zakaj je bil za sedež mednarodnega sodišča za vojne zločine izbran Nürnberg.""",
          ["(1) 13.1 – tri od: zaporna kazen; smrtna kazen; zaplemba premoženja; izguba državljanskih pravic / izgon; izguba "
           "zaposlitve v javni službi; izguba vodilnega položaja v podjetjih …",
           "(1) 13.2 – ena od: Nürnberg je bil pomembno nacistično središče. / Tam so prirejali nacistične shode. / Tam je "
           "bila izdana rasna zakonodaja. …"]),
        Q(XX, 2, """Leta 1945 je bila ustanovljena Organizacija združenih narodov.

Organizacija združenih narodov je bila oblikovana kot kompromis med dvema razmišljanjema pokojnega predsednika Roosevelta. Prvo je bilo idealistično: ustvariti resnični svetovni forum, ki bo spodbujal napredne reforme in ohranjal mir. Drugo je bilo realistično: ustvariti forum, v katerem bodo zmagovite velesile sodelovale in, če bo treba, drugim vsilile svojo voljo. Prvi cilj je bil uresničen skozi Generalno skupščino Združenih narodov […]. Drugi cilj je utelešen v Varnostnem svetu Združenih narodov s samo petimi stalnimi članicami – Veliko Britanijo, Francijo, Kitajsko, Združenimi državami in Sovjetsko zvezo […].

14.1. Navedite tri naloge Organizacije združenih narodov.
14.2. Pojasnite, kaj najbolj ovira učinkovito delovanje Organizacije združenih narodov.""",
          ["(1) 14.1 – tri od: ohranjanje miru in varnosti; mirno reševanje sporov; spodbujanje prijateljskih odnosov med "
           "državami; izboljšanje kakovosti življenja; razvoj manj razvitih delov sveta; humanitarna pomoč, skrb za "
           "begunce in otroke; spoštovanje človekovih pravic; odprava revščine, lakote, bolezni, nepismenosti; sodelovanje "
           "v kulturi in znanosti …",
           "(1) 14.2 – ena od: prevelika moč stalnih članic Varnostnega sveta; pravica veta; različni interesi velesil, ki "
           "ne najdejo soglasja …"]),
        Q(XX, 5, """Po drugi svetovni vojni se je svet razdelil na dva nasprotna bloka: vzhodni in zahodni. Začela se je hladna vojna. Pri reševanju si pomagajte s sliko 9 v barvni prilogi ter s slikama 3 in 4.

Obkrožite črko pred izbranim blokom: A VZHODNI BLOK · B ZAHODNI BLOK

V obliki krajšega besedila navedite državo, ki je bila voditeljica tega bloka, in pet evropskih držav, ki so bile ustanovne članice vojaškega zavezništva tega bloka. Opišite dve značilnosti političnega sistema v državah tega bloka in značilnost njihove gospodarske ureditve ter navedite dosežek voditeljice tega bloka v vesoljski tekmi.""",
          ["(1) voditeljica bloka – A: Sovjetska zveza; B: Združene države Amerike",
           "(1) pet ustanovnih članic – A (Varšavski pakt): Poljska, Češkoslovaška, Madžarska, Romunija, Bolgarija, "
           "Albanija, Sovjetska zveza (Vzhodna Nemčija); B (NATO): Velika Britanija, Francija, Italija, Belgija, "
           "Nizozemska, Luksemburg, Norveška, Islandija, Danska, Portugalska",
           "(1) dve značilnosti političnega sistema – A: avtoritaren / totalitaren / represiven sistem; na oblasti "
           "komunistična partija, enostrankarski sistem; ni opozicije; volitve niso svobodne; cenzura; nadzor tajne "
           "policije …; B: demokracija / parlamentarna demokracija; večstrankarski sistem; svobodne volitve; svoboda "
           "govora in tiska …",
           "(1) gospodarska ureditev – A: socialistično gospodarstvo; centralno načrtovanje; podržavljeno gospodarstvo; "
           "kolektivizacija …; B: kapitalistično / tržno gospodarstvo; svoboda trga; zasebna lastnina …",
           "(1) vesoljski dosežek – A: prvi umetni satelit Sputnik (1957) / prvi človek v vesolju Jurij Gagarin (1961) …; "
           "B: prvi človek na Luni Neil Armstrong (1969) …"],
          slika="Slika 9 (barvna priloga): zemljevid Evrope v hladni vojni z blokoma (NATO, Varšavski pakt) in "
                "neuvrščenimi državami. Sliki 3 in 4: simbola oziroma plakata obeh blokov."),
        Q(XX, 2, """Po Stalinovi smrti se je v vzhodnem bloku začel proces destalinizacije. Leta 1956 je na Madžarskem izbruhnila vstaja, novi madžarski premier pa je napovedal velike spremembe.

Jugoslovanski voditelji so reformne ukrepe vlade Imreja Nagyja sprva spremljali z naklonjenostjo […], toda upanje, da bo Madžarska ubrala jugoslovansko pot, se je razblinilo v trenutku, ko je Nagy prisluhnil radikalnim zahtevam upornikov in napovedal oblikovanje koalicijske vlade. Madžarski premier je popustil tam, kjer jugoslovanski voditelji niso bili pripravljeni popustiti niti za ped – pri preoblikovanju enostrankarskega v večstrankarski sistem. Tito je zato drugi sovjetski vojaški poseg ocenil kot nujno zlo in ga podprl, ker je bilo zanj pomembneje, da Madžarska ostane socialistična kot pa neodvisna od Sovjetske zveze.

16.1. Navedite dva vzroka za izbruh madžarske vstaje.
16.2. Opišite, kako se je na vstajo odzvala Sovjetska zveza.""",
          ["(1) 16.1 – dve od: nezadovoljstvo z življenjskimi razmerami; omejevanje svobode; želja po večstrankarskem "
           "sistemu; želja, da bi se otresli sovjetske nadvlade / izstopili iz Varšavskega pakta …",
           "(1) 16.2 – ena od: Sovjetska zveza je vojaško posredovala in vstajo zatrla. / Upornike so zaprli, voditelje "
           "obsodili na smrt; Nagy je bil usmrčen. …"]),
        Q(XX, 1, "Berlin je bil eno največjih kriznih žarišč hladne vojne.\n\nOpišite, kako se je končala druga berlinska "
                 "kriza leta 1961.",
          ["(1) ena od: Med vzhodnim in zahodnim Berlinom je bil zgrajen zid. / Kriza se je končala brez vojaškega spopada. "
           "/ Končala se je z dogovorom med Kennedyjem in Hruščovom. …"],
          slika="Slika 5: fotografija berlinskega zidu."),
        Q(XX, 4, """Napetosti med ZDA in Sovjetsko zvezo nikoli niso prerasle v neposredni vojaški spopad med velesilama, vsaka zase pa sta se vojaško zapletali v državljanske vojne v tretjih državah.

ZDA so takoj začele utrjevati Južni Vietnam v antikomunistično trdnjavo. […] Zunanji minister ZDA John F. Dulles je namreč prestrašil svet z možno črno prihodnostjo: po Kitajski (1949) in Severnem Vietnamu (1954) naj bi se komunistični blok pod vodstvom Moskve postopoma polastil še nadaljnjih držav v Aziji – padale naj bi druga za drugo kot domine: Južni Vietnam, Laos in Kambodža, nato Tajska, Malezija, Burma, nazadnje Tajvan, Indonezija, Filipini in še Japonska.

Namesto kratke intervencije, ki bi v državo prinesla red, je Brežnjev dobil dolgotrajno in vse strašnejšo vojno. […] Razmere so se za Sovjete poslabšale v letih 1982 in 1983, ko je Reagan okrepil pomoč afganistanskim islamistom – mudžahidom […]. Reaganova administracija se je zavedala, da so islamisti sovražno razpoloženi do Združenih držav, nič manj kot do Sovjetske zveze, vendar je sklenila, da jim je kljub temu treba pomagati, ker so imeli ključno vlogo pri izrivanju Sovjetov.

Obkrožite črko pred izbrano državo: A VIETNAM · B AFGANISTAN

18.1. Navedite velesilo, ki se je v času hladne vojne neposredno zapletla v vojno v tej državi.
18.2. Pojasnite vzrok za njen vojaški poseg.
18.3. Kako se je na vojno odzvala nasprotna velesila?
18.4. Opišite, kako se je končala vojna.""",
          ["(1) 18.1 – A: Združene države Amerike; B: Sovjetska zveza",
           "(1) 18.2 – A, ena od: ZDA so se bale širjenja komunizma v Aziji (teorija domin). / V Južnem Vietnamu se je "
           "krepil Vietkong. …; B, ena od: Sovjetska zveza se je bala širjenja islamizma ob svojih južnih mejah. / "
           "Afganistanski komunisti so bili preradikalni in so spodbudili upor islamistov; Sovjeti so jih hoteli "
           "zamenjati z zmernejšo vlado. …",
           "(1) 18.3 – A: Sovjetska zveza / Kitajska je z orožjem podpirala Vietkong / Severni Vietnam …; B: ZDA so z "
           "orožjem podpirale islamiste / mudžahide …",
           "(1) 18.4 – A, ena od: Ameriška vojska se je umaknila; ZDA so bile poražene; zmagali so komunisti; Vietnam se "
           "je združil. …; B, ena od: Sovjetska vojska se je umaknila; Sovjetska zveza je bila poražena; v državljanski "
           "vojni so zmagali mudžahidi / talibani. …"]),
        Q(XX, 2, """Po drugi svetovni vojni so se številne države osamosvojile izpod kolonialnega gospostva. Pri reševanju si pomagajte s sliko 10 v barvni prilogi.

19.1. Navedite tri afriške države, ki so bile formalno samostojne že pred drugo svetovno vojno.
19.2. Kdaj se je osamosvojilo največ afriških držav?""",
          ["(1) 19.1 – tri od: Egipt; Liberija; Etiopija; Južna Afrika",
           "(1) 19.2 – ena od: med 1956 in 1970; leta 1960; v šestdesetih letih; v petdesetih in šestdesetih letih"],
          slika="Slika 10 (barvna priloga): zemljevid dekolonizacije Afrike z letnicami osamosvojitve držav."),
        Q(XX, 2, """Azijski in afriški voditelji so v drugi polovici 20. stoletja igrali čedalje pomembnejšo vlogo v svetu.

Povežite države z njihovimi voditelji tako, da na črto pred imenom v levem stolpcu vpišete ustrezno črko iz desnega stolpca: A Severna Koreja · B Egipt · C LR Kitajska · D Indija

______ Deng Xiaoping
______ Jawaharlal Nehru
______ Gamal Abdel Naser
______ Kim Il-sung""",
          ["(2) C; D; B; A"],
          dodatno=STIRI),
        Q(XX, 2, """Leta 1966 je Mao Zedong začel kitajsko kulturno revolucijo.

›Kulturna revolucija‹ je bila izredno oster in daljnosežen politični spopad […]. Boj za oblast in za zmago ene politične linije je angažiral na stotine milijonov ljudi. […] Tudi v kitajskih čistkah ni manjkalo nehumanih potez – od siljenja ljudi k fizičnemu delu, krutih metod prevzgoje, poslabšanja ali ogrožanja socialne eksistence, do primerov telesnega nasilja in celo ubojev.

21.1. Pojasnite, zakaj je Mao Zedong začel kulturno revolucijo.
21.2. Navedite tri načine, kako so Maovi privrženci obračunavali z domnevnimi nasprotniki.""",
          ["(1) 21.1 – ena od: Mao je želel obračunati z nasprotniki / okrepiti svojo oblast / obračunati z ostanki stare "
           "miselnosti. …",
           "(1) 21.2 – tri od: čistke; prisilne preselitve iz mest na podeželje; prisilno fizično delo; kruta prevzgoja; "
           "izguba službe; odstavljanje komunistov s položajev; javno poniževanje; pretepanje; umori …"]),
        Q(XX, 3, """Leta 1948 je v Palestini nastala judovska država Izrael.

V prvih povojnih letih so britanske mandatne oblasti v Palestini poskušale zajeziti množično priseljevanje Judov ter tako ohraniti dobre odnose z arabskimi državami in svoj primat na Bližnjem vzhodu. Na drugi strani si je Sovjetska zveza prizadevala izriniti stare kolonialne sile s tega območja in je britansko nadvlado učinkovito spodkopavala s spodbujanjem ilegalnega priseljevanja Judov. […] Novembra 1947 je Generalna skupščina OZN s tesno dvotretjinsko večino sprejela resolucijo o delitvi Palestine na judovski in arabski del. Pri tem sta bili ključni ameriška in sovjetska podpora […].

22.1. Opišite odnos Velike Britanije do priseljevanja Judov v Palestino v prvih povojnih letih.
22.2. Opišite odnos Sovjetske zveze do nastajajoče judovske države.
22.3. Pojasnite, kaj se je zgodilo s Palestinci po nastanku Izraela.""",
          ["(1) 22.1 – ena od: Velika Britanija je poskušala ustaviti priseljevanje Judov, da bi ohranila dobre odnose z "
           "arabskimi državami. …",
           "(1) 22.2 – ena od: Sovjetska zveza je spodbujala priseljevanje Judov / podprla delitev Palestine in nastanek "
           "Izraela. …",
           "(1) 22.3 – ena od: Palestinci so ostali brez države. / Bili so pregnani z domov in so zbežali; mnogi živijo v "
           "begunskih taboriščih v sosednjih državah. / Na zasedenih ozemljih so zatirani. / Ustanovili so svoje "
           "organizacije (PLO, Fatah, Hamas); nekateri so se zatekli k terorizmu. / Še vedno si prizadevajo za lastno "
           "državo. …"]),
        Q(XX, 1, """V sedemdesetih letih so zahodne države zašle v gospodarsko krizo. Inflacija in brezposelnost sta naraščali, zato so postajali vse glasnejši zagovorniki ekonomskega (neo)liberalizma.

Omenjeni kritiki so vztrajali, da bi bilo treba državo zadrževati kolikor mogoče stran od trga blaga in storitev. V lasti ne bi smela imeti proizvajalnih sredstev, […] prav tako ne bi smela določati cen oziroma dohodka. Po mnenju »neoliberalcev« bi bilo možno večji del storitev, ki jih trenutno zagotavlja država – zavarovanje, stanovanjska gradnja, pokojnine, zdravstvo, šolstvo – učinkoviteje ponujati znotraj zasebnega sektorja, državljani pa bi zanje plačevali iz dohodka, ki ne bi bil več usmerjen v javna sredstva.

Naštejte tri ukrepe, ki so jih zagovarjali privrženci ekonomskega (neo)liberalizma.""",
          ["(1) tri od: deregulacija / popolna svoboda trga; znižanje davkov; krčenje javnega sektorja in socialnih "
           "transferjev; privatizacija zdravstva, šolstva, zavarovanj in stanovanjske gradnje; država naj ne bi bila "
           "lastnica proizvajalnih sredstev in naj ne bi določala cen ali dohodkov …"]),
        Q(XX, 3, """Leta 1985 je generalni sekretar sovjetske komunistične partije postal Mihail Gorbačov. Nov odnos do držav vzhodnega bloka je napovedal na zasedanju Generalne skupščine OZN konec leta 1988, ko je dejal:

Jasna nam je tudi nujnost načela svobodne izbire. […] Svoboda izbire je univerzalno načelo, pri katerem ne bi smelo biti izjem. Različnost družbenega razvoja posameznih držav postaja čedalje opaznejša značilnost teh procesov. To se nanaša tako na kapitalistični kot na socialistični sistem. […] To objektivno dejstvo zahteva spoštovanje stališč drugega in strpnost, pripravljenost sprejemati drugačnost, ki ni nujno slaba ali sovražna, ter sposobnost, da se naučimo živeti drug ob drugem, medtem ko ostajamo različni in se ne strinjamo drug z drugim o vsaki zadevi.

24.1. Opišite odnos Gorbačova do drugih držav vzhodnega bloka.
24.2. Opišite odnos, ki so ga imeli do držav vzhodnega bloka sovjetski voditelji pred njim.
24.3. Pojasnite, kaj je želel Gorbačov doseči s perestrojko.""",
          ["(1) 24.1 – ena od: Priznaval je njihovo suverenost in pravico do svobodne izbire. / Zagovarjal je strpnost in "
           "pravico do različnih stališč. …",
           "(1) 24.2 – ena od: Države vzhodnega bloka so imeli za podrejene Sovjetski zvezi in jim niso priznavali "
           "suverenosti. / Zavračali so odmik od sovjetskega modela in ga kaznovali z vojaškim posredovanjem. …",
           "(1) 24.3 – ena od: Želel je reformirati / modernizirati / decentralizirati sovjetsko gospodarstvo. / Poskušal "
           "je uvesti tržno gospodarstvo ob ohranitvi socializma. / Poskušal je odpraviti revščino. …"]),
        Q(XX, 3, """Na črto pred dogodkom vpišite ustrezno letnico: 1951, 1962, 1968, 1979, 1989, 1995.

______ padec berlinskega zidu
______ ustanovitev Evropske skupnosti za premog in jeklo
______ praška pomlad
______ islamska revolucija v Iranu
______ daytonski sporazum
______ kubanska raketna kriza""",
          ["(3) 1989; 1951; 1968; 1979; 1995; 1962"],
          dodatno=SEST),
    ]),
]

RAZ1 = {
    1: "Italija je leta 1915 prestopila k antanti (C), Španija, Nizozemska in Albanija niso vstopile v vojno (D), Rusija je "
       "bila zaveznica Črne gore (F). Grčija je bila na strani antante, ne centralnih sil; nevtralne so ostale vse "
       "skandinavske države; izrek o vrnitvi domov se je glasil »do božiča«.",
    2: "ZDA so vstopile v vojno zaradi nemške neomejene podmorniške vojne (Lusitania), ki je ogrožala ameriško trgovino, "
       "in zaradi posojil antanti. Sveže ameriške čete in oprema so antanti prinesle odločilno premoč.",
    3: "Z Avstrijo so mir sklenili v Saint-Germainu (B), s Turčijo v Sèvresu (A), z Nemčijo v Versaillesu (D), z "
       "Madžarsko v Trianonu (C).",
    4: "Med vojno so ženske nadomestile moške v tovarnah in javnih službah; po vojni so mnoge države uvedle žensko "
       "volilno pravico, ženske pa so lažje prišle do izobrazbe in zaposlitve.",
    5: "Začasna vlada ni izstopila iz vojne in ni razdelila zemlje, vladali sta lakota in brezposelnost. Ljudje so "
       "dezertirali, stavkali in požigali graščine. Boljševiki so obljubljali mir, zemljo, kruh in oblast sovjetov.",
    6: "Revolucionarno vrenje je bilo najmočnejše v Nemčiji (spartakisti, Bavarska sovjetska republika) in na Madžarskem "
       "(Béla Kun). Obe gibanji je vojska nasilno zatrla.",
    7: "Demokracijo so do vojne ohranile npr. Češkoslovaška in Finska. V krizi so ljudje iskali hitre rešitve, ki jih je "
       "obljubljala trdna roka, mnoge države pa niso imele demokratične tradicije. Avtoritarna diktatura zahteva le "
       "poslušnost, totalitarna nadzira vse življenje in hoče ustvariti novega človeka.",
    8: "Hitler je po požigu Reichstaga s pooblastilnim zakonom prepovedal stranke in sindikate, nasprotnike pa zaprl v "
       "taborišča; po Hindenburgovi smrti se je razglasil za führerja. Pred vojno je priključil Avstrijo, Sudete in "
       "Memel ter zasedel Češko in Moravsko.",
    9: "Nacisti so ženskam namenili vlogo matere in gospodinje (»otroci, kuhinja, cerkev«), moškim pa vlogo vojaka in "
       "delavca.",
    10: "Mladinske organizacije so bile Hitlerjeva mladina, Balilla in Komsomol (A). Tajne policije so bile gestapo, OVRA "
        "in NKVD (B).",
    11: "V Španiji je majhna elita imela vse bogastvo in moč, večina kmetov in delavcev pa je živela v revščini, zato je "
        "bilo razredno sovraštvo veliko. Spopadla sta se republikanci in Francovi nacionalisti. Nemčija in Italija sta "
        "podprli Franca, Sovjetska zveza republikance, Francija in Britanija pa sta ostali nevtralni.",
    12: "Sovjetska zveza je napadla Finsko in zasedla pribaltske države (A), ZDA so vstopile v vojno po Pearl Harbourju (D), "
        "Veliki trije so se prvič srečali v Teheranu (F). Zahodni zaveznici nista bili pripravljeni, najmočnejše "
        "odporniško gibanje je bilo v Jugoslaviji, prelom pa je prinesel Stalingrad.",
    13: "Vojne zločince so obsodili na smrt ali zapor, jim zaplenili premoženje in jih odstranili iz služb. Nürnberg je bil "
        "mesto nacističnih shodov in rasnih zakonov, zato je imel simbolni pomen.",
    14: "OZN skrbi za mir in varnost, mirno reševanje sporov, človekove pravice in humanitarno pomoč. Delovanje ovira pravica "
        "veta petih stalnih članic Varnostnega sveta, ki imajo različne interese.",
    15: "Primer za zahodni blok: vodile so ga ZDA; NATO so ustanovile Velika Britanija, Francija, Italija, Belgija in "
        "Nizozemska (ter druge). Imeli so večstrankarsko demokracijo in svobodne volitve ter tržno gospodarstvo z "
        "zasebno lastnino. ZDA so leta 1969 pristale na Luni. Za vzhodni blok: Sovjetska zveza, Varšavski pakt (Poljska, "
        "ČSSR, Madžarska, Romunija, Bolgarija), enopartijski sistem in cenzura, plansko gospodarstvo, Sputnik in Gagarin.",
    16: "Madžari so bili nezadovoljni z življenjem in pomanjkanjem svobode, želeli so večstrankarski sistem in izstop iz "
        "Varšavskega pakta. Sovjetska vojska je vstajo zatrla, Nagyja pa so usmrtili.",
    17: "Druga berlinska kriza se je končala z gradnjo berlinskega zidu, a brez vojaškega spopada.",
    18: "Primer za Vietnam: ZDA so posegle, ker so se bale, da bodo azijske države ena za drugo padle v komunizem. "
        "Sovjetska zveza in Kitajska sta Severni Vietnam oskrbovali z orožjem. ZDA so se umaknile, Vietnam se je "
        "združil pod komunisti. Za Afganistan: Sovjetska zveza se je bala islamizma ob svojih mejah, ZDA so oboroževale "
        "mudžahide, Sovjeti so se po porazu umaknili.",
    19: "Pred drugo svetovno vojno so bili samostojni Egipt, Liberija, Etiopija in Južna Afrika. Največ držav se je "
        "osamosvojilo okoli leta 1960 (»leto Afrike«).",
    20: "Deng Xiaoping je vodil LR Kitajsko (C), Nehru Indijo (D), Naser Egipt (B), Kim Il-sung Severno Korejo (A).",
    21: "Mao je s kulturno revolucijo obračunal z nasprotniki v partiji in z »buržoazno« miselnostjo ter utrdil oblast. "
        "Rdeča garda je nasprotnike javno ponižala, pretepala, pošiljala na prisilno delo in podeželje, nekatere ubila.",
    22: "Britanija je priseljevanje Judov omejevala zaradi odnosov z Arabci. Sovjetska zveza je priseljevanje spodbujala "
        "in podprla nastanek Izraela, da bi izrinila Britance. Na stotisoče Palestincev je bilo pregnanih; ostali so "
        "brez države in v begunskih taboriščih.",
    23: "Neoliberalci so zahtevali deregulacijo trga, nižje davke, manjšo državo in privatizacijo zdravstva, šolstva in "
        "pokojnin.",
    24: "Gorbačov je državam vzhodnega bloka priznal svobodno izbiro poti. Njegovi predhodniki so jih imeli za podrejene in "
        "odklone zatrli s tanki (Brežnjevova doktrina). S perestrojko je hotel prenoviti sovjetsko gospodarstvo in "
        "uvesti elemente trga.",
    25: "Berlinski zid 1989, ESPJ 1951, praška pomlad 1968, iranska revolucija 1979, Dayton 1995, kubanska kriza 1962.",
}

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 2: Narodna zgodovina
# ---------------------------------------------------------------------------------------------------------------
POLA2 = [
    R("Razvoj zgodovinskih dežel in Slovenci", [
        Q(SREDNJI, 2, """V 6. stoletju so Slovani začeli naseljevati vzhodnoalpski prostor. Pri reševanju si pomagajte z besedilom in s sliko 3 v barvni prilogi.

Najbolj viden je bil propad antičnih urbanih središč. […] Namesto antičnega pismenstva je nastopilo obdobje zgodnjesrednjeveške nepismenosti. Izoblikovan in kodificiran pravni red ter z njim povezano državo so nadomestile nove oblike. Uveljavil se je nov način poljedelstva, zvezan z drugačnim ustrojem. Propadla je cerkvena organizacija s škofijami […].

1.1. Navedite smer, iz katere je potekala prva naselitev Slovanov v vzhodnoalpski prostor.
1.2. Opišite tri posledice prihoda Slovanov za staroselce.""",
          ["(1) 1.1 – ena od: s severa; s severovzhoda; iz (današnje) Moravske",
           "(1) 1.2 – tri od: Propadla so antična mesta. / Prebivalstvo so zasužnjili ali pobili. / Izginila je pismenost. "
           "/ Izginil je dotedanji pravni red. / Propadel je latinski jezik. / Usahnila je trgovina. / Razpadla je "
           "cerkvena organizacija s škofijami. / Uveljavil se je nov način poljedelstva. …"],
          slika="Slika 3 (barvna priloga): zemljevid naselitve Slovanov v vzhodnoalpski prostor s smermi prihoda."),
        Q(SREDNJI, 3, """Po razpadu Samove plemenske zveze so alpski Slovani oblikovali prvo slovansko kneževino. Pri reševanju si pomagajte s sliko 3 v barvni prilogi.

2.1. Navedite ime te kneževine.
2.2. Katero sosednje ljudstvo je ogrožalo njeno samostojnost?
2.3. Pojasnite, kako se je spremenil politični položaj kneževine po letu 743.""",
          ["(1) 2.1 – Karantanija", "(1) 2.2 – Avari / Obri",
           "(1) 2.3 – ena od: Karantanija je izgubila zunanjo samostojnost in ohranila le notranjo (ustoličevanje knezov). "
           "/ Morala je priznati bavarsko in nato frankovsko nadoblast; postala je vazalna kneževina. …"]),
        Q(SREDNJI, 3, """Z vključitvijo alpskih Slovanov v zahodnoevropski kulturni prostor se je začel proces pokristjanjevanja.

Povežite osebe in pojme, povezane s pokristjanjevanjem, tako da na črto v levem stolpcu vpišete ustrezno črko iz desnega stolpca: A Karantanija · B Spodnja Panonija

______ Modest
______ Gospa Sveta
______ Konstantin in Metod
______ glagolica
______ Brižinski spomeniki
______ Blatenski Kostel""",
          ["(3) A; A; B; B; A; B"],
          dodatno=SEST),
        Q(SREDNJI, 2, """Z uvajanjem fevdalizma se je spremenila družbena podoba današnjega slovenskega prostora.

Nesvoboda ministerialov se je odražala v tem, da so jih njihovi gospodje lahko podarili ali zamenjali, smeli so celo posegati v njihovo osebno življenje, npr. z izbiro žene ali moža. Posledično tudi zemlja, ki so jo prejeli od gospoda, ni bila njihova last, pač pa so jo dobili v najem.

4.1. Opišite, kdo so bili ministeriali.
4.2. Pojasnite, kako se je izražala nesvoboda ministerialov.""",
          ["(1) 4.1 – ena od: Ministeriali so bili nesvobodno / nižje plemstvo. / Bili so sluge svojih gospodov, vzdrževali so "
           "red in imeli obrambno vlogo. / Za službo so prejeli dohodke ali zemljo. …",
           "(1) 4.2 – dve od: Gospodje so jih lahko podarili ali zamenjali. / Posegali so v njihovo osebno življenje. / "
           "Prejeta zemlja ni bila njihova last, dobili so jo v najem. …"]),
        Q(SREDNJI, 2, """Gospodarski in socialni položaj podložnikov je najbolj razviden iz urbarjev.

Najprej je v Zgornji Cirknici 12 kmetij, od katerih ima župan dve. Od ostalih desetih plača vsaka davka en modij pšenice in en modij ovsa, dalje en korec boba, dalje en korec maka, dalje en korec zdroba ali 12 denarjev, […] dalje malo služnost s plačilom dveh kruhov in enega piščanca, dalje o božiču eno kokoš, o veliki noči 20 jajc.

5.1. Navedite pet obveznosti, ki jih je imel podložnik do zemljiškega gospoda v Zgornji Cirknici.
5.2. Pojasnite, kako so se podložniki odzivali na povečevanje dajatev, zapisanih v urbarjih.""",
          ["(1) 5.1 – pet od: pšenica; oves; bob; zdrob; mak; piščanci; kokoši; jajca; kruh; denarne dajatve; velika in mala "
           "pravda; tlaka; desetina …",
           "(1) 5.2 – ena od: Podložniki so izražali nezadovoljstvo / so se uprli. / Izbruhnili so kmečki upori. / "
           "Zahtevali so staro pravdo. …"]),
        Q(SREDNJI, 2, """V slovenskih zgodovinskih deželah je skozi stoletja deželnoknežji položaj pripadal različnim plemiškim rodbinam.

Povežite imena dežel z vladajočimi rodbinami tako, da na črto v levem stolpcu vpišete ustrezno črko iz desnega stolpca: A Eppensteini · B Auerspergi/Turjaški · C Goriški grofje · D Traungavci/Otokarji

______ Štajerska
______ Koroška
______ Kranjska
______ Goriška""",
          ["(2) D; A; B; C"],
          dodatno=STIRI),
        Q(SREDNJI, 1, "Z nastankom dežel se je oblikovala deželna oblast.\n\nPojasnite odnos med deželnim knezom in "
                      "deželnim plemstvom.",
          ["(1) ena od: Deželni knez je imel sodno in vojaško oblast nad deželnim plemstvom. / Plemstvo je skliceval na "
           "deželne zbore. / Odločal je o pomembnih zadevah dežele. / Deželno plemstvo je povezovala pripadnost deželi in "
           "deželno pravo. …"]),
        Q(SREDNJI, 3, """Posebno mesto v slovenski zgodovini pripada celjskim grofom, katerih vzpon se je začel v 14. stoletju.

Leta 1436 je zadela celjske grofe najvišja odlika, po kateri je že grof Herman hrepenel. Cesar Sigismund je […] imenoval celjska grofa Friderika II. in njegovega sina Ulrika za državna kneza […]. Novim knezom je podelil samostojno sodstvo, jim dovolil kovati denar s svojim grbom, kopati zlato in srebro in jim dal sploh vse pravice, ki so jih imeli drugi knezi v cesarstvu.

8.1. Navedite dve pravici, ki so jih Celjani pridobili z naslovom državnih knezov.
8.2. Opišite, kako so bili Celjski povezani z dinastijo Sigismunda Luksemburškega.
8.3. Pojasnite, kaj je določala dedna pogodba, sklenjena med Celjani in Habsburžani.""",
          ["(1) 8.1 – dve od: pravica do sodstva; pravica do kovanja denarja; pravica do kopanja rude / zlata in srebra …",
           "(1) 8.2 – ena od: Herman II. je v boju s Turki (pri Nikopolju) rešil življenje Sigismundu, ki mu je podelil "
           "nazive in posesti. / Barbara Celjska je postala Sigismundova žena. …",
           "(1) 8.3 – Ob izumrtju ene rodbine njene posesti deduje druga."]),
        Q(SREDNJI, 4, """Srednjeveška mesta na Slovenskem so se delila na mesta v notranjosti (celinska mesta) in na obalna (primorska) mesta. Pri reševanju si pomagajte z besedilom in s sliko 4 v barvni prilogi.

Mesta so tu nastajala v obdobju zrelega fevdalizma pod okriljem gradu, kjer je živel zemljiški gospod, na katerega območju je nastalo mesto. Ta gospod je mestu podelil mestni privilegij, s čimer si je v odnosu do mesta pridobil vlogo mestnega gospoda. […] Srednjeveška mesta v primorju so nastala na antičnih in zgodnjesrednjeveških osnovah. […] Stopnjo avtonomije teh mest slikajo posebni akti, ki jih je mesto sprejelo samo – mestni statuti.
Po jezikovni in etnični pripadnosti je bilo prebivalstvo srednjeveških mest na Slovenskem heterogeno; bi- oz. trilingvizem je bil tu, na stičišču slovanskega, romanskega in germanskega sveta, nekaj običajnega.

Obkrožite črko pred izbrano vrsto mest: A MESTA V NOTRANJOSTI · B OBALNA MESTA

9.1. V okvir katere države so spadala mesta v poznem srednjem veku?
9.2. S katerim dokumentom so bile opredeljene mestne pravice?
9.3. V katerem jeziku so uradovali meščani?
9.4. Pojasnite, po čem se je razlikoval obseg te vrste mest od obsega druge vrste mest.""",
          ["(1) 9.1 – A: Sveto rimsko cesarstvo (nemške narodnosti); B: Beneška republika",
           "(1) 9.2 – A: mestni privilegij / listina; B: mestni statut",
           "(1) 9.3 – A: v nemškem jeziku; B: v latinskem / italijanskem jeziku",
           "(1) 9.4 – A: Mesto v notranjosti je obsegalo le območje znotraj obzidja, obalno mesto pa tudi podeželsko "
           "okolico. B: K obalnemu mestu je spadala tudi podeželska okolica, mesto v notranjosti pa je obsegalo le "
           "območje znotraj obzidja."],
          slika="Slika 4 (barvna priloga): zemljevid dežel na Slovenskem na začetku 16. stoletja z mesti."),
        Q(SREDNJI, 3, "Gradovi, cerkve in samostani so bili v srednjem veku kulturna in intelektualna središča.\n\n"
                      "Obkrožite črke pred tremi pravilnimi trditvami.",
          ["(1) B", "(1) D", "(1) E"],
          izbire=["Samostani so bili v srednjem veku grajeni v gotskem in baročnem slogu.",
                  "Marijina cerkev na Ptujski Gori je primer plemiškega mecenstva ptujskih gospodov.",
                  "V samostanih so v skriptorijih tiskali knjige, ki so jih hranili v samostanskih knjižnicah.",
                  "Najbogatejši knjižnici sta bili v samostanih Žiče in Stična.",
                  "Med ohranjenimi verskimi besedili v slovenščini je poznan Stiški rokopis.",
                  "Jožefinski ukrepi niso prizadeli delovanja samostanov na Slovenskem."]),
        Q(SREDNJI, 3, """Po osmanski osvojitvi Bosne in Hercegovine so se začeli turški vpadi v slovenske dežele. Pri reševanju si pomagajte s sliko 5 v barvni prilogi in s sliko 1.

11.1. Navedite deželo in kraj, kamor so Turki vdrli prvič.
11.2. Navedite dve gospodarski posledici turških vpadov.
11.3. Pojasnite, zakaj so bili turški vpadi za kmete veliko breme.""",
          ["(1) 11.1 – Kranjska in Metlika (za obe navedbi 1 točka)",
           "(1) 11.2 – dve od: uničene vasi in mesta; uničena polja; pustote; prekinjena trgovina; pomanjkanje izdelkov; "
           "naraščanje cen …",
           "(1) 11.3 – dve od: novi / višji davki za obrambo; vključitev v obrambo kot pomožna (črna) vojska; pomoč pri "
           "utrjevanju gradov in mest; skrb za lastno varnost, gradnja taborov; večja tlaka …"],
          slika="Slika 5 (barvna priloga): zemljevid smeri turških vpadov v 15. in 16. stoletju. Slika 1: upodobitev turških "
                "vpadov (vir: eheritage.si)."),
        Q(SREDNJI, 5, """V 16. stoletju so izbruhnili veliki kmečki upori na slovenskem ozemlju in v soseščini. Pri reševanju si pomagajte z besedilom in s sliko 6 v barvni prilogi.

Kmet je imel zaradi stalnih in različnih oblik vojskovanj več kot dovolj razlogov za nezadovoljstvo. Stalno povečevanje bremen ob hkratnem slabšanju gospodarskega položaja pa je zmanjševalo tudi njegove pravice. Materialno siromašenje ni bilo le posledica kmetove prisilne vpetosti v vse bolj razvejano vojaško podjetje, ampak je na to vplival tudi fevdalni gospod, ki je […] začel spreminjati dotedanje oblike dajatev […].

Po več manjših porazih je kmečka vojska, ki je štela najmanj 12.000 mož, doživela odločilen poraz […] pri Stubiških Toplicah. Fevdalna oblast […] se je okrutno maščevala: voditelj upora Ambrož (Matija) Gubec in vrhovni poveljnik uporniške vojske Ilija Gregorič sta bila obsojena na smrt in usmrčena, v bojih in za kazen pa je bilo pobitih ok. 4.000 kmetov.

Obkrožite črko pred izbranim kmečkim uporom: A (VSE)SLOVENSKI KMEČKI UPOR · B HRVAŠKO-SLOVENSKI KMEČKI UPOR

V obliki krajšega besedila navedite dve slovenski deželi, ki ju je zajel upor, in dva vzroka upora. Opišite značilnost upora, dva razloga za neuspeh upora in dve posledici poraza za uporne kmete.""",
          ["(1) dve deželi – A: dve od Štajerska, Koroška, Kranjska, Goriška; B: Štajerska in (del) Kranjske",
           "(1) dva vzroka – dve od: omejevanje kmečke trgovine; ponovno uvajanje naturalnih dajatev; večji davki, tlaka in "
           "dajatve; prilaščanje srenjske zemlje; (A) poslabšanje položaja po potresu 1511; (B) zlorabe na posestvih grofa "
           "Tahyja …",
           "(1) značilnost upora – A, ena od: Uporniki so neuspešno posredovali pri cesarju Maksimilijanu. / Zahtevali so "
           "staro pravdo. / Iz upora so se ohranile prve slovenske tiskane besede. / Kmetje so se zbrali v Slovenskih "
           "Konjicah. …; B, ena od: Uporniki so želeli cesarsko namestništvo v Zagrebu in svobodno trgovanje. / Pridružili "
           "so se jim prebivalci nekaterih mest in trgov. / Uskoki so zavrnili sodelovanje. …",
           "(1) dva razloga za neuspeh – dve od: upor ni imel osrednjega vodstva; kmetje so bili slabo oboroženi in brez "
           "vojaških izkušenj; plemiška vojska je bila izurjena, dobro oborožena in je imela konjenico; kmetje so zaman "
           "upali na pomoč cesarja / (B) uskokov …",
           "(1) dve posledici – dve od: usmrtitev voditeljev; usmrtitev in pohabljanje upornikov; (B) »kronanje« Matije "
           "Gubca; večja tlaka in dajatve; enkratna odškodnina; letni davek / uporniški pfenig …"],
          slika="Slika 6 (barvna priloga): zemljevid večjih kmečkih uporov na Slovenskem."),
        Q(SREDNJI, 3, """V 16. stoletju se je tudi v slovenskem prostoru začel širiti protestantizem.

V vsakem mestu, trgu in pri slednji fari je treba imeti učitelje in šolarje: v mestih in trgih, da se učijo latinsko in nemško, pri farah pa, da se od duhovnikov, kaplanov in cerkovnikov učijo slovenskega črkopisa, branja in pisanja. […] Poleg tega naj ima vsak pridigar in duhovnik pri svoji fari učitelja ali cerkovnika, ki naj uči dečke in deklice, meščanske in kmečke otroke slovensko brati in pisati ter na pamet povedati katekizem s kratko razlago.

13.1. Navedite delo, v katerem je Trubar opisal delovanje protestantske cerkve na Slovenskem.
13.2. Pojasnite, zakaj se je moral Trubar kmalu po izidu tega dela umakniti iz slovenskih dežel.
13.3. Opišite organiziranost in delovanje protestantskih šol po Trubarjevi zamisli.""",
          ["(1) 13.1 – Cerkveni red / Cerkovna ordninga",
           "(1) 13.2 – ena od: Deželni knez je menil, da je Trubar posegel na področje, ki je izključna pravica vladarja, "
           "zato ga je izgnal. …",
           "(1) 13.3 – dve od: Šolanje je bilo namenjeno obema spoloma. / Šole naj bi bile v mestih in na podeželju, v vsaki "
           "župniji. / Šolanje naj bi bilo omogočeno vsem, ne glede na stan. / Pouk naj bi potekal v slovenščini. …"]),
        Q(SREDNJI, 2, """Poleg Trubarja so na Slovenskem delovali tudi drugi protestantski pisci.

Povežite imena protestantskih piscev in njihova dela tako, da na črto v levem stolpcu vpišete ustrezno črko iz desnega stolpca: A Sebastijan Krelj · B Adam Bohorič · C Jurij Dalmatin · D Hieronim Megiser

______ prvi prevod celotnega Svetega pisma
______ avtor štirijezičnega slovarja
______ avtor slovenske slovnice, Zimske urice
______ avtor Otročje Biblije""",
          ["(2) C; D; B; A"],
          dodatno=STIRI),
    ]),
    R("Slovensko nacionalno preoblikovanje", [
        Q(SREDNJI, 2, """Leta 1740 je oblast v habsburških deželah prevzela Marija Terezija.

15.1. S katerim dokumentom ji je bilo omogočeno dedovanje vladarskega naziva?
15.2. Navedite razlog, zakaj se je odločila za modernizacijo habsburške monarhije.""",
          ["(1) 15.1 – pragmatična sankcija",
           "(1) 15.2 – ena od: prazna državna blagajna; gospodarska izčrpanost; vojaški neuspehi / poraz s Prusijo; izguba "
           "Šlezije …"]),
        Q(SREDNJI, 1, "Leta 1774 je Marija Terezija uvedla splošno šolsko obveznost.\n\nOpišite spremembo, ki jo je "
                      "prinesla šolska reforma.",
          ["(1) ena od: Uvedeno je bilo obvezno osnovno šolanje (od 6. do 12. leta) za dečke in deklice. / Ustanovljene so "
           "bile strokovne šole. / Uvedeni so bili trije tipi šol: trivialke, glavne šole, normalke. …"]),
        Q(SREDNJI, 2, """Marija Terezija je skrbela tudi za razvoj kmetijstva.

[…] v 60. letih 18. stoletja so bile ustanovljene kmetijske družbe […]. Njihovo praktično delo je bilo v prvih desetletjih pospeševanje kmetijskih kultur […]. Tako so spodbujale kmete k povečevanju proizvodnje lanu in konoplje; s podeljevanjem nagrad so skušale pridobiti kmete, da bi pridelovali krompir; pripomogle so k širjenju krmnih rastlin, zlasti detelje, in so kmetom preskrbovale dobra semena. […] Uvajale in podpirale so gojitev sviloprejk ter pospeševale sadjarstvo in čebelarstvo.

17.1. Opišite tri načine, kako so kmetijske družbe spodbujale kmete k boljšemu gospodarjenju.
17.2. Pojasnite, kaj je kmetom prinesel nevoljniški patent.""",
          ["(1) 17.1 – tri od: spodbujale so pridelavo lanu in konoplje; podeljevale nagrade za krompir; širile krmne rastline "
           "/ deteljo; preskrbovale semena; pospeševale sadjarstvo in čebelarstvo; uvajale gojenje sviloprejk …",
           "(1) 17.2 – ena od: Kmetje so postali osebno svobodni. …"]),
        Q(SREDNJI, 3, "V drugi polovici 18. stoletja se je začela razvijati narodna zavest.\n\nObkrožite črke pred tremi "
                      "pravilnimi trditvami.",
          ["(1) A", "(1) C", "(1) F"],
          izbire=["Marko Pohlin je izdal v nemščini napisano slovnico, Kranjsko gramatiko.",
                  "Za izdajo prve slovenske znanstvene slovnice je poskrbel Jurij Japelj.",
                  "V Zoisovem krogu sta bila Jernej Kopitar in Valentin Vodnik.",
                  "Valentin Vodnik je napisal delo Poskus zgodovine Kranjske.",
                  "Anton T. Linhart si je prizadeval za jezikovno delitev notranjeavstrijskih Slovanov.",
                  "Blaž Kumerdej si je prizadeval za razvoj šolstva na Kranjskem."]),
        Q(XIX, 1, "Jezikoslovec Jernej Kopitar je imel idejo o enotnem črkopisu za vse južne Slovane, vendar se s tem "
                  "niso vsi strinjali. Sledila je abecedna vojna.\n\nKatera pisava se je uveljavila po prepovedi metelčice "
                  "in dajnčice?",
          ["(1) gajica"]),
        Q(XIX, 2, """V predmarčni dobi je slovenski kulturni in narodni razvoj pomembno zaznamoval časopis Kmetijske in rokodelske novice.

20.1. S kakšnim namenom so izhajale Kmetijske in rokodelske novice?
20.2. Pojasnite vlogo časopisa v narodnem gibanju.""",
          ["(1) 20.1 – ena od: Imele so izobraževalno in vzgojno vlogo. / Pomagale naj bi pri razvoju kmetijstva in obrti. / "
           "Namenjene so bile širokemu krogu bralcev. …",
           "(1) 20.2 – ena od: Utrjeval je narodno identiteto. / Imel je povezovalno vlogo, ker so ga brali v vseh "
           "slovenskih deželah. / Širil je pojma Slovenec in slovenski jezik. / Leta 1848 je prvi uporabil pojem "
           "Slovenija. …"],
          slika="Slika 2: naslovnica Kmetijskih in rokodelskih novic."),
        Q(XIX, 2, """Revolucionarno vrenje leta 1848 je zajelo tudi slovensko ozemlje. V slovenskem narodnem programu je bilo zapisano:

1. Da se politično razkropljeni narod Slovencev na Kranjskem, Štajerskim, Primorskim in Koroškim, kakor jeden narod v eno kraljestvo z imenom »Slovenija« zedini, in da ima za-se svoj deželni zbor.
2. Da ima slovenski jezik v Sloveniji popolnoma tiste pravice, ktere ima nemški jezik v nemških deželah, da bode tedaj naši volji pripušeno, kdaj in kako hočemo slovenski jezik v šole in pisarnice upeljati.

21.1. Navedite naslov slovenskega narodnega programa iz leta 1848.
21.2. Navedite dve zahtevi iz prvih dveh točk tega programa.""",
          ["(1) 21.1 – Zedinjena Slovenija",
           "(1) 21.2 – dve od: združitev vseh Slovencev po narodnostnem načelu; slovenski deželni zbor; kraljestvo "
           "Slovenija; slovenščina kot uradni jezik na slovenskem ozemlju …"]),
        Q(XIX, 1, "V podporo narodnemu programu je bilo organizirano peticijsko gibanje, ki je bilo uspešno predvsem na "
                  "Štajerskem in v delu Koroške, manj pa na Kranjskem.\n\nPojasnite vzrok za manjši uspeh programa na "
                  "Kranjskem.",
          ["(1) ena od: Še vedno je prevladovala deželna zavest. / Program se je nekaterim zdel preradikalen. / Programu so "
           "nasprotovali Nemci na Kranjskem. …"]),
        Q(XIX, 2, """V obdobju Bachovega absolutizma je odigral pomembno vlogo zemljevid Petra Kozlerja. Pri reševanju si pomagajte s sliko 7 v barvni prilogi.

23.1. Pojasnite pomen Kozlerjevega zemljevida.
23.2. Zakaj so avstrijske oblasti večino izvodov zemljevida zaplenile že v tiskarni?""",
          ["(1) 23.1 – ena od: Bil je prvi prikaz slovenskega ozemlja s slovenskimi krajevnimi imeni. / Oživil je idejo "
           "Zedinjene Slovenije. …",
           "(1) 23.2 – ena od: Na zemljevidu so bile označene slovenske narodnostne meje. / Slovenija ni bila priznana kot "
           "posebna dežela. …"],
          slika="Slika 7 (barvna priloga): Kozlerjev Zemljovid slovenske dežele in pokrajin."),
        Q(XIX, 3, """Slovensko ozemlje je v 19. stoletju zajel val industrializacije, ki ga je spodbudila gradnja železnice med Dunajem in Trstom.

Leta 1843 so o železni cesti spregovorile tudi Bleiweisove Novice. Bralce med drugim podučijo o moči, ki »grozno težke vozove po tem kolovozu, kakor ptica pod nebom, tako naglo podi«. […] Vozovi za prevažanje ljudi in blaga, ki so pripeti na hlapon, pa pisec poimenuje vozovlak ter zanj pravi, da tako naglo leti, de v eni uri štir, pet, šest, do deset mil […] preleti. […]

24.1. Kako se je imenovala železniška povezava med Dunajem in Trstom?
24.2. Navedite dve pozitivni posledici prihoda železnice v slovenske dežele.
24.3. Pojasnite, zakaj je železnica povzročila propad splavarstva in prevozništva.""",
          ["(1) 24.1 – južna železnica",
           "(1) 24.2 – dve od: hitrejši in cenejši pretok blaga in ljudi; prevoz večjih količin blaga; nova delovna mesta; "
           "širjenje trgovine; razvoj premogovništva in železarstva …",
           "(1) 24.3 – ena od: Prevoz blaga se je preusmeril na železnico, ki je bila hitrejša in cenejša ter je prepeljala "
           "večje količine. …"]),
        Q([SREDNJI, XIX], 3, """Na črto pred dogodkom vpišite ustrezno letnico: 811, 976, 1456, 1478, 1550, 1809.

______ koroški kmečki upor
______ ustanovitev Ilirskih provinc
______ cerkveno-upravna razdelitev Karantanije
______ izumrtje Celjskih grofov
______ nastanek vojvodine Koroške
______ izid Trubarjevega Abecednika in Katekizma""",
          ["(3) 1478; 1809; 811; 1456; 976; 1550"],
          dodatno=SEST),
    ]),
]

RAZ2 = {
    1: "Prvi Slovani so prišli s severa in severovzhoda (iz Moravske). Ob njihovem prihodu so propadla antična mesta, "
       "pismenost, latinščina in cerkvena organizacija, staroselci pa so bili pobiti, zasužnjeni ali so zbežali.",
    2: "Kneževina je bila Karantanija, ki so jo ogrožali Avari. Ko je knez Borut leta 743 prosil Bavarce za pomoč, je "
       "Karantanija priznala bavarsko (nato frankovsko) oblast in izgubila zunanjo samostojnost.",
    3: "Pokrajinski škof Modest, Gospa Sveta in Brižinski spomeniki sodijo h Karantaniji (A). Konstantin (Ciril) in Metod, "
       "glagolica in Kocljev Blatenski Kostel sodijo k Spodnji Panoniji (B).",
    4: "Ministeriali so bili nesvobodno nižje plemstvo v službi gospodov. Gospod jih je lahko podaril ali zamenjal, "
       "posegal v njihove poroke, zemlja pa ni bila njihova.",
    5: "Podložnik je dajal pšenico, oves, bob, mak, zdrob, kruh, piščance, kokoši in jajca ter plačeval denar. Ko so "
       "gospodje dajatve večali, so se kmetje upirali in zahtevali staro pravdo.",
    6: "Štajerska – Traungavci (D), Koroška – Eppensteini (A), Kranjska – Auerspergi/Turjaški (B) po ključu RIC, "
       "Goriška – goriški grofje (C).",
    7: "Deželni knez je bil gospod dežele: imel je sodno in vojaško oblast nad plemstvom in ga skliceval v deželni zbor, "
       "plemstvo pa je bilo povezano z deželnim pravom.",
    8: "Kot državni knezi so Celjani smeli soditi, kovati denar in kopati zlato in srebro. Herman II. je pri Nikopolju "
       "rešil Sigismundu življenje, njegova hči Barbara pa se je s Sigismundom poročila. Dedna pogodba je določala, da "
       "ob izumrtju ene rodbine njene posesti podeduje druga – leta 1456 so jih tako dobili Habsburžani.",
    9: "Primer za mesta v notranjosti: bila so v Svetem rimskem cesarstvu, pravice jim je podelil gospod z mestnim "
       "privilegijem, uradovali so nemško, mesto pa je obsegalo le prostor znotraj obzidja. Obalna mesta so bila beneška, "
       "imela so statute, uradovala latinsko/italijansko in so imela tudi podeželsko okolico.",
    10: "Ptujska Gora je primer plemiškega mecenstva (B), bogati knjižnici sta bili v Žičah in Stični (D), Stiški rokopis "
        "je ohranjeno slovensko besedilo (E). Barok ni srednjeveški slog, knjig v skriptorijih niso tiskali, temveč "
        "prepisovali, Jožef II. pa je samostane ukinjal.",
    11: "Turki so prvič vdrli leta 1408 na Kranjsko pri Metliki. Uničevali so vasi in polja, nastale so pustote, trgovina "
        "je zastala. Kmetje so plačevali nove davke za obrambo, služili v črni vojski, utrjevali gradove in gradili tabore, zato so bili vpadi zanje veliko breme.",
    12: "Primer za vseslovenski upor (1515): zajel je Kranjsko, Štajersko in Koroško; vzrok so bili novi davki in dajatve "
        "ter omejevanje kmečke trgovine. Kmetje so zahtevali staro pravdo (iz upora je pesem »Le vkup, le vkup, uboga "
        "gmajna«). Bili so slabo oboroženi in brez enotnega vodstva, plemiška vojska jih je premagala; voditelje so "
        "usmrtili, kmetje pa so morali plačati odškodnino in uporniški pfenig. Hrvaško-slovenski upor (1573) je vodil "
        "Matija Gubec, poražen je bil pri Stubiških Toplicah.",
    13: "Trubar je cerkev organiziral s Cerkovno ordningo (1564). Ker je posegel v pristojnosti deželnega kneza, ga je ta "
        "izgnal. Šole naj bi bile v vsaki župniji, za dečke in deklice vseh stanov, pouk pa v slovenščini.",
    14: "Dalmatin je prevedel celotno Sveto pismo (C), Megiser sestavil štirijezični slovar (D), Bohorič napisal "
        "slovnico Zimske urice (B), Krelj Otročjo Biblijo (A).",
    15: "Dedovanje ji je omogočila pragmatična sankcija. Po izgubi Šlezije v vojni s Prusijo in s prazno blagajno je "
        "spoznala, da mora državo posodobiti.",
    16: "Reforma iz leta 1774 je uvedla obvezno šolanje za vse otroke od 6. do 12. leta in tri vrste šol (trivialke, "
        "glavne šole, normalke).",
    17: "Kmetijske družbe so kmete nagrajevale za krompir, delile semena, širile deteljo, lan in konopljo ter sadjarstvo "
        "in čebelarstvo. Nevoljniški patent Jožefa II. (1782) je kmetom dal osebno svobodo.",
    18: "Pohlin je napisal Kranjsko gramatiko v nemščini (A), Kopitar in Vodnik sta bila v Zoisovem krogu (C), Kumerdej se je "
        "trudil za šolstvo na Kranjskem (F). Poskus zgodovine Kranjske je napisal Linhart, ne Vodnik; Linhart je poudarjal "
        "povezanost Slovanov, prvo znanstveno slovnico pa je napisal Kopitar.",
    19: "Po prepovedi metelčice in dajnčice se je uveljavila gajica.",
    20: "Novice so poučevale kmete in obrtnike o boljšem gospodarjenju. Ker so jih brali v vseh deželah, so krepile "
        "zavest o enotnem narodu in leta 1848 prve uporabile ime Slovenija.",
    21: "Program se je imenoval Zedinjena Slovenija in je zahteval združitev Slovencev v eno kraljestvo z lastnim "
        "deželnim zborom ter enakopravnost slovenščine v šolah in uradih.",
    22: "Na Kranjskem je bila deželna zavest najmočnejša, mnogi so se bali za obstoj dežele, zato so peticijo podpisali "
        "manj.",
    23: "Kozlerjev zemljevid je prvi prikazal slovensko ozemlje kot celoto s slovenskimi imeni in narodnostnimi mejami; "
        "ker je s tem podpiral Zedinjeno Slovenijo, so ga oblasti zaplenile.",
    24: "Dunaj in Trst je povezala južna železnica. Prinesla je hitrejši in cenejši prevoz, trgovino, delovna mesta ter "
        "razvoj premogovništva in železarstva. Splavarji in furmani so izgubili delo, ker je železnica tovor prevažala "
        "hitreje in ceneje.",
    25: "Koroški kmečki upor 1478, Ilirske province 1809, razdelitev Karantanije 811, izumrtje Celjskih 1456, vojvodina "
        "Koroška 976, Abecednik in Katekizem 1550.",
}
