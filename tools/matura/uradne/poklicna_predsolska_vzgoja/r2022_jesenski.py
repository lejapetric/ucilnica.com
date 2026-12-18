# Vzgoja predšolskega otroka, poklicna matura, jesenski rok 2022 (P222-S310-1-1). Naloge RIC, rešitve po navodilih za
# ocenjevanje P222-S310-1-3; razlage so naše.
LETO, ROK = 2022, "jesenski"
DATUM = "sreda, 31. avgust 2022"
MINUT = 100
TOCKE = (30, 40)
RIC = {
    "pola": "https://www.ric.si/mma/P222-S310-1-1.pdf/2023040412411032/?m=1680604870",
    "ocenjevanje": "https://www.ric.si/mma/P222-S310-1-3.pdf/2023040412411042/?m=1680604870",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

DEL1 = [
    M(PED, "Kako v vrtcu imenujemo socialno enoto, ki jo sestavlja vnaprej in od zunaj določeno omejeno število posameznikov?", ["Načrtovana skupina.", "Neformalna skupina.", "Frontalna skupina.", "Formalna skupina."], "D", "Formalna skupina je vnaprej in od zunaj določena (npr. oddelek v vrtcu), neformalna pa nastane spontano."),
    M(KUR, "Področja dejavnosti po Kurikulu za vrtce so", ["gibanje, jezik, umetnost, družba, naravoslovje in matematika.", "gibanje, jezik, umetnost, družboslovje, naravoslovje in matematika.",
                                                          "gibanje, jezik, umetnost, družba, narava in matematika.", "gibanje, jezik, glasba, okolje, narava in matematika."], "C", "Kurikulum za vrtce določa področja gibanje, jezik, umetnost, družba, narava in matematika."),
    M(KUR, "Kdo vodi vzgojno-varstveno družino?", ["Vzgojitelj ali pomočnik vzgojitelja.", "Vzgojitelj in pomočnik vzgojitelja.", "Vzgojitelj in svetovalni delavec.", "Vzgojitelj ali svetovalni delavec."], "A", "Vzgojno-varstveno družino vodi vzgojitelj ali pomočnik vzgojitelja."),
    M(PED, "Kako imenujemo didaktično načelo, ki poudarja vlogo in pomen čutnega zaznavanja?", ["Načelo zaznavanja.", "Načelo čutenja.", "Načelo individualizacije.", "Načelo nazornosti."], "D", "Načelo nazornosti poudarja učenje z neposrednim čutnim zaznavanjem."),
    M(RAZ, "Katera od značilnosti pozornosti otroka ne drži?", ["Pozornost se razvija od nesistematičnega iskanja k sistematičnemu iskanju.", "Otroke v prvih mesecih pritegnejo nekontrastne pastelne barve, ki umirjajo.",
                                                               "Otrokovo pozornost v zgodnjem obdobju pritegnejo koti in robovi figur.", "Novorojenčki raje opazujejo človeške obraze kot druge dražljaje."], "B",
      "Dojenčke pritegnejo močni kontrasti (črno-belo), ne pastelne barve."),
    M(PED, "S katero metodo socialnega učenja iščemo alternativno rešitev spora?", ["Z restitucijo.", "Z mediacijo.", "Z nagrado.", "S spodbujanjem."], "B", "Mediacija je alternativno reševanje sporov s pomočjo nevtralne tretje osebe."),
    M(ZDR, "Ob oteženem dihanju zaradi oslovskega kašlja otroka namestimo", ["v sedeč položaj.", "v ležeč položaj.", "v polsedeč položaj.", "na trebuh."], "C", "Pri oteženem dihanju zaradi kašlja otroka namestimo v polsedeči položaj, ki olajša dihanje."),
    M(RAZ, "Katera od značilnosti mišljenja se razvije na formalnologični ravni mišljenja?", ["Miselno ohranjanje količin.", "Finalizem.", "Deduktivno mišljenje.", "Hipotetično mišljenje."], "D",
      "Ohranjanje količin je konkretnologično, finalizem predoperativen; hipotetično sklepanje je značilno za formalnologično raven."),
    M(PED, "Katere so osnovne naloge družine?", ["Biološke, ekonomske in socialno-psihološke.", "Biološke, ergonomske in duhovne.", "Pedagoške, psihološke in sociološke.", "Biološke, ekološke in psihološke."], "A", "Osnovne naloge družine so biološke (rojstvo, skrb), ekonomske (preskrba) in socialno-psihološke (vzgoja, čustvena opora)."),
    K(KUR, 7, "DA ali NE? (1) Starši so pri izbiri vrtca vezani na občino stalnega prebivališča. (2) Regresivne razvojne spremembe pomenijo premik od bolj kompleksnega k enostavnejšemu vedenju. "
      "(3) Sklenitev prijateljstva kratkoročno pripomore k otrokovi pozitivni samopodobi. (4) Vsakodnevna sterilizacija igralnice je obvezna. (5) V kombiniranem oddelku je največ sedem otrok prvega starostnega obdobja. "
      "(6) Teratogeni dejavniki najmočneje vplivajo na razvoj otroka v embrionalnem obdobju predrojstvenega razvoja. (7) Na prvem roditeljskem sestanku vzgojiteljica staršem predstavi letni delovni načrt skupine.",
      "(1) NE, (2) DA, (3) NE, (4) NE, (5) DA, (6) DA, (7) DA",
      "(3) Prijateljstvo k pozitivni samopodobi prispeva dolgoročno. (4) Igralnico čistimo, ne steriliziramo."),
    K(RAZ, 2, "Vsako prostovoljno vedenje, ki je namenjeno pomoči drugemu, imenujemo ______ vedenje. Vedenje, katerega namen je doseči dobiček zase, pa imenujemo ______ vedenje.", "prosocialno; proindividualno", ""),
    K(PED, 2, "Otrokove pravice so zapisane v ______, delimo pa jih v tri skupine: ______, ______ in ______.", "Konvenciji o otrokovih pravicah; skrbstvo, varovanje, udeležba", ""),
    K(PED, 1, "Metodo vzgojno-izobraževalnega dela, ki vključuje utemeljevanje in dokazovanje različnih primerov, imenujemo ______.", "obrazložitev (metoda razlaganja)", ""),
    K(ZDR, 2, "Izpuščaji, ki se nenadoma pojavijo na koži otroka, so lahko simptom ______, zato otroka ______.", "nalezljive bolezni; odstranimo iz igralnice (izoliramo)", ""),
    K(RAZ, 2, "Med čustvenimi potrebami poznamo ______, ki se kaže v tem, da otrok občuti ugodje, ko zmore nekaj sam, brez pomoči. Ena od drugih čustvenih potreb je še ______.",
      "potreba po osamosvajanju (uveljavljanju in priznanju); npr. potreba po ljubezni, varnosti ali uspehu", ""),
    K(RAZ, 1, "Pojasnite pojem ročnost ali stranskost.", "Ročnost je prevlada roke, s katero pišemo.", ""),
    K(ZDR, 2, "Naštejte štiri dejavnike, ki lahko zmotijo otrokov počitek.", "štiri od: vročina, mraz, moteči glasovi, pogrešanje staršev, brez svoje ninice …", ""),
    K(RAZ, 1, "Opišite primer instrumentalne agresivnosti.", "npr. Špela odrine Majo od škatle z igračami, ker hoče najti igračo; Jernej odrine druge, da bi bil prvi v garderobi …", ""),
    K(PED, 1, "Navedite tri stebre, ki so temelj dobre komunikacije z otrokom.", "tri od: sočutna odrasla oseba, pozorno poslušanje, prepoznavanje neverbalne komunikacije, pozitivna sporočila", ""),
]

DEL2 = [
    S("Nace se uči nemščine", [PED, RAZ], "Šestletni Nace dvakrat na teden po vrtcu obiskuje tečaj nemščine, saj se družina namerava preseliti v sosednjo državo, kjer bo hodil v šolo.", [
        P(2, "Poimenujte in pojasnite obliko izobraževanja, ki se je udeležuje Nace.", "neformalno izobraževanje: organizirano in namerno, a zunaj formalnega sistema vzgoje in izobraževanja", "Vsak del 1 točka."),
        P(2, "Poimenujte in pojasnite tisto značilnost oziroma nalogo družine, ki jo izvajata starša, ko pripravljata Naceta na novo kulturno okolje.",
          "socialno-psihološka in duhovna naloga: socializacija (prevzemanje tradicije, kulture, norm in običajev) in individualizacija (razvoj osebnih lastnosti)", "Vsak del 1 točka."),
        P(3, "Opišite tri značilnosti jezikovne stopnje razvoja govora.",
          "tri od: začne se s prvo besedo; pri večini med 10. in 14. mesecem; do 1,5 leta enobesedne povedi; do 2. leta do 400 besed; sprva telegrafski govor …", ""),
    ]),
    S("Pordele oči pri Anji", [ZDR, PED], "Po počitku vzgojiteljica pri enoletni Anji opazi, da so njene oči pordele in trepalnice zlepljene z rumeno oblogo.", [
        P(2, "S štirimi ukrepi predstavite ustrezen odziv vzgojiteljice.",
          "štiri od: povpraša po počutju; Anjo umakne iz igralnice; individualno poskrbi zanjo (pijača, mir, počitek); poostrena higiena rok; pogostejše zračenje; umik in čiščenje igrač, s katerimi se je igrala …", "Gre za sum na gnojno vnetje očesne veznice."),
        P(2, "Navedite pet dolžnosti, ki jih morajo upoštevati starši otrok v vrtcu.",
          "pet od: redno plačujejo; upoštevajo poslovni čas in dnevni red; spoštujejo delo in osebje; spremstvo ob prihodu in odhodu; odsotnost sporočijo do 8. ure; takoj sporočijo nalezljivo bolezen; ob poškodbi čim prej pridejo; opozorijo na posebnosti zdravja; "
          "pisno napovedo izpis; upoštevajo obvestila; postopno uvajanje; sporočajo spremembe dosegljivosti", ""),
    ]),
    S("Potepuška mačka", [ZDR, PED], "Na sprehodu srečamo potepuško mačko in Tine jo želi pobožati.", [
        P(1, "Ali vzgojiteljica Tinetu lahko dovoli pobožati mačko? Svoj odgovor utemeljite.", "Ne, ker lahko prenaša bolezni (toksoplazmoza, mikrosporija …).", ""),
        P(2, "Navedite štiri simptome, ki kažejo na okužbo z glistami.", "štiri od: srbečica okoli zadnjika, gliste v blatu, slabo počutje, prebavne težave, slabša koncentracija in spanje …", ""),
        P(2, "Navedite in opišite metodo socialnega učenja, ki naj jo uporabi vzgojiteljica, da otrokom pojasni, zakaj ne smejo pobožati potepuške mačke.",
          "seznanjanje in prepričevanje: otroka navadimo, da dejanje opravi na zaželen način ali česa ne počne, v skladu z njegovo starostjo in zrelostjo", "Vsak del 1 točka."),
    ]),
    S("Zoja ne zna šiliti", [RAZ], "Petletna Zoja bi rada narisala svojo družino, a imajo vse barvice polomljeno konico. Čaka, da jih kdo ošili, ker sama ne zna.", [
        P(2, "Poimenujte stopnjo socio-emocionalnega razvoja po Eriksonu, na kateri je Zoja. Pojasnite eno značilnost te stopnje.",
          "iniciativnost proti krivdi; ena od: otrok je prodoren in z agresivnostjo skuša doseči cilj; razvija se vest; konflikt med željo po pobudi in krivdo zaradi posledic; če starši pobude zavračajo, se razvije občutek krivde …", "Vsak del 1 točka."),
        P(2, "Poimenujte in opišite obliko gibanja, ki jo potrebuje Zoja, da bi ošilila barvice.", "fina motorika (drobni gibi): gibi zapestja, rok in prstov, ki zahtevajo majhne mišice", "Vsak del 1 točka."),
    ]),
    S("Gozd po dežju", [ZDR, KUR], "Po dežju se vzgojiteljica odpravi z otroki v gozd, kjer je veliko blatnih luž.", [
        P(2, "Oblikujte navodilo za starše o ustrezni obutvi in obleki za obisk gozda.", "Obutev naj bo nepremočljiva in omogoča skakanje po lužah; oblačila udobna, večplastna, take, ki se lahko umažejo.", "Vsak del 1 točka."),
        P(3, "Zapišite in s primerom pojasnite tri načela uresničevanja ciljev Kurikula za vrtce, ki jih mora vzgojiteljica upoštevati pri obisku gozda.",
          "tri od: omogočanje izbire (izbere dejavnost); spoštovanje zasebnosti (umik od skupine); uravnoteženost (dejavnosti z različnih področij); enake možnosti in multikulturalizem; horizontalna povezanost; sodelovanje z okoljem (naravni viri); "
          "razvojno-procesni pristop (nove izkušnje) …", "Tri s primerom 3 točke, dve 2, ena ALI tri brez primera 1."),
    ]),
    S("Jošt sestavlja avtomobil", [RAZ, KUR, IGR], "V kombiniranem oddelku triletni Jošt sestavlja avtomobil iz raznobarvnih žebljičkov. Njegovo pozornost vedno znova prekinjajo otroci, ki se glasno igrajo z avtomobilčki.", [
        P(2, "Katera dimenzija temperamenta je opisana v tem primeru? Opišite njene značilnosti.",
          "odkrenljivost (lahkota, s katero nepomemben dražljaj zmoti dejavnost) ali obseg pozornosti in vztrajnost (kako dolgo otrok sledi dejavnosti kljub motnjam)", "Vsak del 1 točka."),
        P(2, "Napišite dve prednosti vzgojno-izobraževalnega dela v kombiniranih oddelkih v vrtcu.",
          "dve od: medvrstniško sodelovanje; spodbudno okolje za socialno-emocionalni, kognitivni in govorni razvoj; starejši se učijo obzirnosti; starejši organizirajo igro; samozavest starejših; mlajši se učijo od starejših …", ""),
        P(1, "Utemeljite, ali je Joštova igrača primerna za njegovo starost.", "Ni, ker so v oddelku tudi otroci, mlajši od treh let, ki bi se z žebljički lahko zadušili.", ""),
    ]),
    S("Dramska igra za obletnico", [PED], "Bliža se obletnica vrtca in vzgojiteljica z vsemi otroki v skupini pripravlja dramsko igro.", [
        P(2, "Poimenujte in opišite obliko pedagoškega dela, ki ga uporabi vzgojiteljica pri pripravi otrok na dramsko igro.",
          "skupna (frontalna) oblika; ena od: sodelujejo vsi otroci; vzgojitelj dela hkrati s celo skupino; pojasni naloge, spodbuja, poskrbi za material", "Vsak del 1 točka."),
        P(2, "V šestih korakih pojasnite proces spoprijemanja s konflikti in njihovega reševanja.",
          "poimenujemo problem; damo predloge; tehtamo predloge; izberemo skupni dogovor; izvedemo sklep; preverimo učinkovitost", "Za šest ali pet 2 točki, za štiri ali tri 1."),
    ]),
    S("Sergeja se težko loči od mame", [RAZ, PED], "Enoletna Sergeja je končala uvajanje, a ima vsak dan velike težave pri ločitvi od mame: neutolažljivo joka, se je oklepa in joka še dolgo potem, ko mama odide.", [
        P(3, "V katerem obdobju razvoja navezanosti je Sergeja? Časovno opredelite to stopnjo in opišite eno značilnost.",
          "jasna (specifična) navezanost; od približno 8 mesecev do 1,5–2 let; ena od: strah pred ločitvijo od skrbnika; ob nevarnosti se mami približa; okoli 9. meseca navezanost na vsaj eno, pri 1,5 leta na vsaj dve osebi …", "Vsak del 1 točka."),
        P(3, "Opišite tri ključne elemente, na katere mora biti pozorna vzgojiteljica v jutranjem času, ko otroci prihajajo v vrtec.",
          "tri od: pripravi sredstva (mehke igrače, knjige, gradnike); prijazno sprejme starše, z otrokom vzpostavi očesni stik, ga ogovori po imenu, se ga dotakne; opazuje otroke in se posveti tistim, ki se težko vključijo; ponudi počitek ali umik; pozorna je na zdravstveno stanje …", ""),
    ]),
]
