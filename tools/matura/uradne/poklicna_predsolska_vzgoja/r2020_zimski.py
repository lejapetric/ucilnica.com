# Vzgoja predšolskega otroka, poklicna matura, zimski rok 2020 (P203-S310-1-1). Naloge RIC, rešitve po navodilih za
# ocenjevanje P203-S310-1-3; razlage so naše.
LETO, ROK = 2020, "zimski"
DATUM = "sreda, 3. februar 2021"
MINUT = 100
TOCKE = (30, 40)
RIC = {
    "pola": "https://www.ric.si/mma/p203-s310-1-1-pdf/2021041113544799/?m=1618142087",
    "ocenjevanje": "https://www.ric.si/mma/p203-s310-1-3-pdf/2021041113544761/?m=1618142087",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

DEL1 = [
    M(PED, "Otrokove pravice so pravice otrok", ["od rojstva do vstopa v šolo.", "od rojstva do vstopa v poklic.", "od rojstva do polnoletnosti.", "od rojstva do petnajstega leta."], "C", "Otrokove pravice veljajo od rojstva do polnoletnosti (18. leta)."),
    M(PED, "Kako imenujemo poravnavanje oziroma alternativno reševanje sporov?", ["Mediacija.", "Restitucija.", "Meditacija.", "Institucija."], "A", "Mediacija je alternativno reševanje sporov s pomočjo nevtralne tretje osebe. Restitucija je poprava škode, meditacija pa sprostitvena tehnika."),
    M(RAZ, "Vzrok za glasovno krčenje oz. glasovno kontrakcijo je", ["upad motivacije za razvoj govora pri otroku.", "začetek zapletene stopnje razvoja govornih organov.", "opuščanje glasov, ki jih v maternem jeziku ni.", "nadomestitev z glasovnim širjenjem."], "C", "Pri glasovnem krčenju otrok opusti glasove, ki jih v njegovem maternem jeziku ni, ker jih v okolju ne sliši."),
    M(PED, "Katera vzgojna sredstva so značilna za demokratični vzgojni slog?", ["Utemeljene nagrade.", "Hude telesne kazni in zastraševanje.", "Nizke zahteve in nizka pričakovanja.", "Jasno postavljena pravila in posledice kršitev."], "D", "Za demokratični slog so značilna jasna pravila, ki jih otrok razume, in dosledne posledice kršitev."),
    M(ZDR, "Otrok v vrtcu oteženo diha. Kako ga namestimo med čakanjem na nujno medicinsko pomoč?", ["Obrnemo ga na bok.", "Namestimo ga v polsedeči položaj.", "Poležemo ga na hrbet s pokrčenimi koleni.", "Namestimo ga v sedeči položaj."], "B", "Pri oteženem dihanju otroka posedemo v polsedeči položaj, ker se tako prsni koš laže razširi."),
    M(RAZ, "Kateri od navedenih primerov ponazarja finalizem (značilnost mišljenja)?", ["Vlak je bolj živ kakor drevo, saj piha paro, piska in hitro gre.", "Seveda sneži, saj imam nov kombinezon za sneg in nove rokavice za sankanje.",
                                                                                  "Le koliko časa so gradili to visoko goro in koliko tovornjakov so potrebovali?", "Jaz imam brata, ime mu je Peter, Peter pa nima nobenega brata."], "B",
      "Finalizem: vse ima namen, ki služi otroku. A je animizem, C artificializem, D egocentrizem."),
    M(PED, "Kateri koncept predšolske vzgoje poudarja igro/krog tišine?", ["Pedagogika Reggio Emilia.", "Pedagogika Montessori.", "Program Soros – Korak za korakom.", "Valdorfska pedagogika."], "B", "Igra tišine (krog tišine) je značilna za pedagogiko Montessori, ki z njo krepi zbranost in samoobvladovanje."),
    M(KUR, "Kurikulum za vrtce vključuje naslednja področja dejavnosti v vrtcu:", ["gibanje, jezik, umetnost, okolje, narava, matematika.", "šport, jezik, umetnost, družba, narava, matematika.",
                                                                                "gibanje, jezik, glasba, družba, dnevna rutina, matematika.", "gibanje, jezik, umetnost, družba, narava, matematika."], "D", "Kurikulum za vrtce določa šest področij: gibanje, jezik, umetnost, družba, narava in matematika."),
    M(PED, "Kako imenujemo didaktično načelo, po katerem otrok do spoznanj prihaja z lastno dejavnostjo in notranjo motivacijo?", ["Načelo sistematičnosti.", "Načelo pozitivne usmerjenosti.", "Načelo nazornosti.", "Načelo interesa in aktivnosti."], "D", "Načelo interesa in aktivnosti pomeni, da otrok do spoznanj pride z lastno dejavnostjo, ki jo poganja notranja motivacija."),
    K(KUR, 7, "DA ali NE? (1) Vzgojno-varstvena družina je oblika programa, ki se izvaja na domu vzgojitelja ali pomočnika vzgojitelja. (2) V vrtcu ima otrok pravico do prinašanja in igranja s svojimi igračami. "
      "(3) Socializacija je dolgotrajen proces, ki sega tudi v odraslost. (4) Sposobnost samostojnega sedenja se pri večini otrok razvije okrog enega leta. (5) Področje jezika je v predšolskem obdobju najpomembnejše področje dejavnosti v vrtcu. "
      "(6) Pomočnik vzgojitelja načrtuje vzgojno-izobraževalno delo v vrtcu. (7) Altruizem je oblika prosocialnega vedenja.",
      "(1) DA, (2) NE, (3) DA, (4) NE, (5) NE, (6) NE, (7) DA",
      "(2) O igračah od doma odloča dogovor v vrtcu. (4) Samostojno sedenje okoli 7. meseca. (6) Načrtuje vzgojitelj, pomočnik sodeluje."),
    K(RAZ, 2, "Ko otrok zase pravilno odgovori, da je deklica/deček, to imenujemo spolna ______. Razumevanje, da biološki spol ostaja enak, imenujemo spolna ______.", "identiteta; stalnost (stabilnost)", ""),
    K(KUR, 1, "Načrtovanje je teoretična podlaga za izvajanje ______ procesa.", "pedagoškega (vzgojno-izobraževalnega)", ""),
    K(RAZ, 2, "Dejavniki, ki vplivajo na to, katere vrste agresivnosti se pri otrocih pojavljajo, so tudi otrokov spol, ______ in ______.", "dva od: starost, agresivni model, odziv staršev, osebnostne lastnosti, frustracijska toleranca …", ""),
    K(KUR, 2, "Glede na trajanje in organizacijo javni vrtci lahko ponudijo naslednje programe: ______, ______, ______ in ______.", "dnevni, poldnevni, krajši, vzgojno-varstvena družina", ""),
    K(ZDR, 2, "Nežno kožo otrokovega obraza dodatno zaščitimo s kremo, kadar je zunaj ______ ali ______.", "dva od: mraz, močan veter, močno sonce (UV-sevanje)", ""),
    K(RAZ, 1, "Navedite eno izmed značilnosti razumevanja pojma časa v predšolskem obdobju.",
      "ena od: čas razumejo po zaporedju in trajanju dogodkov; krajše intervale prej kot daljše; dele dneva prej kot dni v tednu; ne ločijo »čez nekaj dni« od »čez nekaj mesecev« …", ""),
    K(ZDR, 2, "Kakšna je ustrezna temperatura v igralnici drugega starostnega obdobja in zakaj je pomembno, da smo nanjo pozorni?",
      "20 °C; previsoka obremeni telo (pregretje, potenje), prenizka pa povzroči, da telo porablja več energije za ogrevanje", "Vsak del 1 točka."),
    K(KUR, 1, "Navedite vsaj dve temeljni nalogi javnega vrtca.", "dve od: pomoč staršem pri skrbi za otroka; boljša kakovost življenja družin; pogoji za razvoj otrokovih telesnih, duševnih in socialnih sposobnosti", ""),
    K(RAZ, 1, "Pojasnite pojem ročnost ali stranskost.", "Prevlada ene strani telesa (s katero roko pišemo, katera noga je odrivna, na katero uho damo telefon).", ""),
]

DEL2 = [
    S("Pospravljanje pred kosilom", [PED, ZDR], "Vzgojiteljica reče otrokom, naj pred kosilom pospravijo igralnico in si nato umijejo roke. Trije otroci takoj stečejo umit roke in sedejo k mizi, drugi pospravljajo.", [
        P(2, "Pojasnite, s katero metodo socialnega učenja bi vzgojiteljica tem trem otrokom pomagala razumeti pomen skupnega pospravljanja.",
          "seznanjanje in prepričevanje (seznani jih s pravili in vrstnim redom ter razloži njihov pomen) ali spodbujanje (usmeri jih, da naredijo, kar zmorejo)", "Poimenovanje in pojasnitev 2 točki."),
        P(2, "Navedite štiri primere, ko si morajo otroci v vrtcu umiti roke.", "štiri od: pred jedjo, po jedi, ob prihodu v igralnico, po dejavnostih z materiali, po stranišču, po kihanju …", ""),
    ]),
    S("Anja zaspi po zajtrku", [PED, RAZ], "Petletna Anja v vrtcu vsak dan zaspi takoj po zajtrku in ne sodeluje pri dejavnostih. Vzgojiteljica se odloči za pogovor s starši.", [
        P(2, "Poimenujte in opišite obliko formalnega sodelovanja, ki ga bo izbrala vzgojiteljica.", "pogovorna ura: pogovor vzgojiteljice (in pomočnice) s starši o razvoju in delovanju njihovega otroka; o drugih otrocih ne govorimo", ""),
        P(2, "Opišite dva izmed vplivov okolja na telesni ali gibalni razvoj, ki sta lahko vzrok za dekličino utrujenost.", "dva od: preobremenjenost, stres, pretiran šport, nekakovostna prehrana, pospešena rast …", ""),
    ]),
    S("Urejanje igralnice", [KUR, ZDR, RAZ], "Z otroki drugega starostnega obdobja urejate igralnico.", [
        P(2, "S štirimi primeri pojasnite, kako uredimo igralnico, da ustreza kriteriju stimulativnosti prostora.",
          "štiri od: tematski kotički in kotiček za umik; fleksibilen kotiček; stene odražajo vsebino dela; prostor za izdelke, ki ga urejajo otroci; igrače pregledno urejene in dosegljive …", ""),
        P(2, "Poimenujte in opišite čustveno potrebo, ki jo lahko otrokom pomagamo zadovoljiti z aktivnostjo urejanja igralnice.", "potreba po koristnosti: otrok čuti, da je koristen član skupine in s svojo dejavnostjo vpliva na njeno življenje", ""),
        P(2, "Navedite šest primerov ustrezne opreme, da bo igralnica varno opremljena.",
          "šest od: zaobljeni robovi; zaščitena grelna telesa; okna se odpirajo nad višino otrok; pritrjene visoke omare; zaščita proti priščipnjenju; vtičnice nad višino otrok; ogledalo s folijo; obloga sten …", "Za šest ali pet 2 točki."),
    ]),
    S("Evalvacija", [KUR], "Evalvacija je pomemben del vzgojno-izobraževalnega dela.", [
        P(3, "Navedite šest elementov, ki jih preverjamo z evalvacijo.",
          "uresničevanje ciljev; ustreznost sredstev; odzivi otrok; napredek otrok; zahtevnost dejavnosti; časovni obseg; kaj je uspelo in kaj ne (vzroki); kaj izboljšati, opustiti, ohraniti", "Za šest 3, za pet ali štiri 2, za tri ali dve 1."),
        P(2, "Kje upoštevamo ugotovitve evalvacije? Navedite tri možnosti.",
          "tri od: pri načrtovanju nadaljnjih dejavnosti; pri nadgradnji dejavnosti; pri načrtovanju za oddelek, za skupine otrok, za posamezne otroke …", "Za tri 2, za dve ali eno 1."),
    ]),
    S("Samo podira stolpe", [RAZ, PED], "Šestletni Samo rad sestavlja stolpe iz kock. Vsakič, ko se mu stolp podre, se razjezi in podre tudi stolpe drugih otrok.", [
        P(2, "Navedite in opišite enega izmed znakov negativne samopodobe.",
          "en od: negativno vedenje; samopodcenjevanje; nasveti kot kritika; občudovanje brez tekmovanja; pretirano kritiziranje drugih; pretirana skrb za mnenje vrstnikov", "Navedba in opis 2 točki."),
        P(4, "Navedite štiri načine, kako lahko odrasli pomagajo otroku pri uspešnem spopadanju s socialnimi konflikti.",
          "štiri od: sprejmemo in potrdimo otrokova občutja; začnemo s problemom, ki ga poimenuje otrok; otroka vključimo v reševanje in ne rešujemo namesto njega; spodbudimo čim več rešitev, svoje dodamo na koncu; skupaj izberemo najsprejemljivejšo; dogovorimo se o izvedbi", ""),
    ]),
    S("Vanjina zgodba o počitnicah", [RAZ, PED], "Vanja navdušeno pripoveduje o počitnicah, a jo vzgojiteljica stežka spremlja, ker ne ve, kdo so osebe in kaj se je zgodilo prej in kaj pozneje.", [
        P(3, "Opredelite pojem socialni govor in opišite dve njegovi značilnosti.",
          "Socialni govor pomeni, da otrok govor prilagaja poslušalcu. Dve od: razvija se od 2. leta; govorec poudarja različne dele pripovedi; konvencionalno pripovedovanje zgodbe …", "Opredelitev 1, značilnosti 2 točki."),
        P(2, "Poimenujte in opišite dve obliki učne metode razlaganja.", "dve od: pripovedovanje, opisovanje, obrazložitev, pojasnitev (najzahtevnejša: sklepanje, primerjanje, posploševanje)", ""),
    ]),
    S("S kombijem v gledališče", [ZDR, RAZ], "Skupina štiriletnikov se s kombijem odpravlja v bližnje mesto na gledališko predstavo.", [
        P(2, "Napišite štiri pravila za varen potek prevoza otrok iz vrtca do gledališča.", "štiri od: 3 spremljevalci; otroci starejši od 3 let; otroke preštejemo; vsak na svojem sedežu; pripeti; ves čas sedijo …", ""),
        P(3, "Predšolski otroci včasih težje spremljajo gledališko predstavo zaradi značilnosti svoje pozornosti. Navedite dve načeli razvoja pozornosti in eno od navedenih načel opišite.",
          "dve od: od pasivne k aktivni (sprva jo ujamejo barvni in premikajoči se predmeti, nato jo usmerjamo z voljo); od nesistematičnega k sistematičnemu iskanju; od široke osredotočenosti k selektivnemu izbiranju",
          "Dve z opisom 3 točke; ena z opisom ALI dve brez 2 točki; sicer 1."),
    ]),
    S("Uš na Kajini glavi", [ZDR, PED], "Vzgojiteljica opazi, da se Kaji po glavi nekaj sprehaja. Ker se deklica ves čas praska, posumi na uš.", [
        P(2, "Navedite štiri ukrepe vzgojiteljice do odhoda deklice domov.",
          "štiri od: deklice ne izpostavlja; dejavnosti prilagodi, da se glave ne stikajo; razmakne ležalnike; obvesti starše; obvestilo na oglasni deski …", ""),
        P(3, "Navedite pet dolžnosti (obveznosti), ki jih morajo upoštevati starši otrok v vrtcu.",
          "pet od: redno plačujejo; poslovni čas in red; spoštujejo osebje; spremstvo otroka; odsotnost sporočijo do 8. ure; sporočijo nalezljive bolezni; ob poškodbi čim prej pridejo; opozorijo na posebnosti; pisno napovedo izpis; upoštevajo obvestila; postopno uvajanje; dosegljivost",
          "Za pet 3, za štiri 2, za tri ali dve 1."),
    ]),
]
