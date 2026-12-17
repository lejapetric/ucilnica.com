# Zgodovina, spomladanski rok 2022 (M221-511-1-1, M221-511-1-2, navodila M221-511-1-3)
LETO = 2022
ROK = "spomladanski"
DATUM = "8. junij 2022"
RIC = {
    "pola1": "https://www.ric.si/mma/M221-511-1-1.pdf/2023040410375817/?m=1680597478",
    "pola2": "https://www.ric.si/mma/M221-511-1-2.pdf/2023040410381099/?m=1680597490",
    "ocenjevanje": "https://www.ric.si/mma/M221-511-1-3.pdf/2023040410382479/?m=1680597504",
}

STIRI = "Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka."
SEST = "Za šest pravilnih rešitev 3 točke, za pet ali štiri 2 točki, za tri ali dve 1 točka."

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 1: Obča zgodovina
# ---------------------------------------------------------------------------------------------------------------
POLA1 = [
    R("Razvoj demokracije", [
        Q(XX, 3, """Po atentatu na Franca Ferdinanda in njegovo ženo v Sarajevu, junija 1914, so se zaostrili odnosi med Avstro-Ogrsko in Srbijo.

1.1. Navedite ime in priimek atentatorja, ki je izvedel atentat na njiju.
1.2. Zakaj je Avstro-Ogrska menila, da je za atentat odgovorna Srbija?
1.3. Pojasnite, zakaj atentat na Franca Ferdinanda pomeni povod za prvo svetovno vojno.""",
          ["(1) 1.1 – Gavrilo Princip",
           "(1) 1.2 – ena od: Atentator in Mlada Bosna so hoteli združitev Srbov / južnih Slovanov pod Srbijo; za atentatom naj "
           "bi stala srbska organizacija Črna roka. …",
           "(1) 1.3 – ena od: Po atentatu so na podlagi zavezništev v vojno vstopile druge države; atentat je sprožil politično "
           "in diplomatsko krizo. …"]),
        Q(XX, 3, """Med letoma 1914 in 1918 je potekala prva svetovna vojna. V tem času so se odprla številna bojišča.

Povežite bojišče s pomembno bitko, ki se je odvila tam, tako da na črto pred levim stolpcem vpišete ustrezno črko iz desnega stolpca. Pri reševanju si pomagajte s sliko 5 v barvni prilogi: A zahodno bojišče · B vzhodno bojišče · C avstrijsko-italijansko bojišče · D balkansko bojišče · E solunsko bojišče · F bojišče na morju

______ bitka pri Jutlandiji
______ bitka pri Kobaridu
______ bitka pri Tannenbergu
______ bitka pri Ceru
______ bitka pri Kajmakčalanu
______ bitka pri Verdunu""",
          ["(3) F; C; B; D; E; A"],
          dodatno=SEST,
          slika="Slika 5 (barvna priloga): Evropa v prvi svetovni vojni."),
        Q(XX, 2, """Leta 1917 so se v vojno vključile Združene države Amerike.

Nemška odločitev 1. februarja 1917, da se spusti v totalno podmorniško vojno na Atlantiku, je bila premišljeno tveganje. Spoznali so, da bi potopitev ameriškega nevtralnega ladjevja skoraj gotovo pripeljala do vojne napovedi s strani Združenih držav; toda računali so, da se bo Velika Britanija prisiljena predati, še preden bo prispela ameriška pomoč.

3.1. Navedite vzroke za vključitev ZDA v vojno.
3.2. Kaj je poleg vključitve ZDA prav tako vplivalo na razmerje moči med antantnim in centralnim taborom v začetku leta 1917?""",
          ["(1) 3.1 – tri ali dva od: nemška podmorniška vojna; potop Lusitanie; Nemci so v vojno skušali pritegniti Mehiko; "
           "gospodarski interesi; zadolženost evropskih držav; javno mnenje; kršenje mednarodnega prava …",
           "(1) 3.2 – (februarska) revolucija v Rusiji"]),
        Q(XX, 3, """Ameriški predsednik Wilson je januarja 1918 pred ameriškim kongresom predstavil program, znan kot »14 točk«.

8. Vse francosko ozemlje naj bi se osvobodilo in zasedene pokrajine naj bi povrnile ter popravila naj bi se krivica, ki jo je leta 1871 Franciji prizadela Prusija glede Alzacije in Lorene /…/.
10. Ljudstvom Avstro-Ogrske želimo zagotoviti in obvarovati mesto med narodi sveta, zato naj bi se jim ponudila kar najbolj svobodna možnost za avtonomni razvoj.
13. Ustanovila naj bi se neodvisna poljska država in vanjo naj bi se vključila vsa ozemlja, na katerih prebiva nedvomno poljsko prebivalstvo /…/.
14. Po posebnih pogodbah je treba ustanoviti občo združbo narodov z namenom, da si vzajemno zagotove politično neodvisnost in ozemeljsko nedotakljivost, tako glede velikih kot malih držav.

4.1. Katera točka programa je bila v veliko zadovoljstvo Slovencev in je reševala južnoslovansko vprašanje?
4.2. Kako se je po vojni imenovala »obča združba narodov«, ki jo omenja Wilson v 14. točki?
4.3. Pojasnite pomanjkljivosti te organizacije.""",
          ["(1) 4.1 – 10. točka (avtonomija / samoodločba narodov)",
           "(1) 4.2 – Društvo narodov",
           "(1) 4.3 – dve od: različni interesi velesil; velesile niso sodelovale (ZDA nikoli niso pristopile); počasno "
           "sprejemanje ukrepov; ni imelo lastne vojske …"]),
        Q(XX, 3, "Po koncu vojne so se države zmagovalke zbrale na mirovni konferenci v Parizu.\n\nObkrožite črke pred tremi "
                 "pravilnimi trditvami.",
          ["(1) B", "(1) D", "(1) F"],
          izbire=["Vse pogodbe z državami poraženkami so bile podpisane v Versaillesu.",
                  "Poražene države so morale podpisati sklepe pogodbe.",
                  "Po razpadu Avstro-Ogrske je vso odgovornost za vojno prevzela Avstrija.",
                  "Države zmagovalke so imele različne poglede na kaznovanje Nemčije.",
                  "Nemška vojska je v celoti obdržala vojna letala in mornarico, odrekla pa se je pehoti.",
                  "Zaradi ostrega kaznovanja držav poraženk je versajski mir predstavljal pot v novo vojno."]),
        Q(XX, 2, """Po 1. svetovni vojni so se ZDA vrnile k politiki izolacionizma in liberalni gospodarski politiki. Dvajseta leta so dobila podobo zlate dobe, ki se je končala z gospodarsko krizo. Slovenski narod je o njej poročal:

Tečaji so včeraj znova rapidno padli. Ob otvoritvi borze je izgledalo, da je kriza že minula in posli so se prvo uro razvijali mirno in normalno. Kmalu pa je zavladala zopet depresija, tečaji so popuščali točko za točko, dokler ni končno nastala nepopisna panika. V par minutah je znašala izguba en milijon dolarjev. Izguba se je stopnjevala vsako minuto in je ob 3. dosegla največjo vsoto, kar jih je bilo sploh kdaj zabeleženih na newyorški borzi — eno milijardo dolarjev.

6.1. Navedite gospodarske značilnosti, ki so zaznamovale zlato dobo ZDA do zloma borze.
6.2. Pojasnite, zakaj se je ameriško gospodarstvo konec dvajsetih let zlomilo.""",
          ["(1) 6.1 – tri od: visoka gospodarska rast; hitra modernizacija; nizka brezposelnost; rastoč življenjski standard; "
           "elektrifikacija; padec cen kmetijskih pridelkov in presežki; povezovanje v velike sisteme; večja kupna moč …",
           "(1) 6.2 – ena od: delniške špekulacije; padec cen vrednostnih papirjev; množična prodaja delnic; posli na bančnih "
           "posojilih; kopičenje izdelkov v skladiščih; prekinjeno kroženje denarja in blaga …"]),
        Q(XX, 1, "Gospodarska kriza se je iz ZDA razširila po vsem svetu.\n\nPojasnite, zakaj je ameriška gospodarska kriza "
                 "vplivala tudi na evropsko gospodarstvo.",
          ["(1) ena od: Evropsko gospodarstvo je bilo odvisno od ameriških naložb; nekatere države si po vojni niso opomogle; "
           "Evropa je izgubila trg. …"]),
        Q(XX, 4, """Nestabilne gospodarske razmere so pripomogle h krepitvi totalitarnih sistemov.

Tik pred smrtjo je Lenin v svojem testamentu opozoril na Stalinove nedemokratične namere in priporočil, naj ga odstranijo. Toda ta testament so zatajili. Oblast je prišla v roke triumvirata Stalin, Zinovjev in Kamenjev, ki so sklenili, da se bodo znebili genialnega nasprotnika Leva Trockega. Toda do decembra 1927 je Stalin vse tri izključil iz partije in ji popolnoma zavladal.

Ob podpori in pritiskih velekapitala je priletni predsednik države Hindenburg imenoval januarja 1933 Hitlerja za državnega kanclerja. Hitler je takoj z vso močjo udaril po nasprotnikih in prepovedal vse stranke in organizacije, razen nacističnih /…/. Po Hindenburgovi smrti sredi leta 1934 se je Hitler polastil še funkcije predsednika države in vrhovnega poveljnika vojske. Zdaj je imel res proste roke za oblikovanje nacistične diktatorske države.

Obkrožite črko pred izbranim voditeljem/totalitarnim sistemom: A STALIN · B HITLER

8.1. Kako je prišel na oblast?
8.2. Opišite, kako je onesposobil politične nasprotnike in utrjeval svojo oblast.
8.3. Kako se je imenovala njegova tajna policija?
8.4. Pojasnite, kako je stabiliziral gospodarstvo do 2. svetovne vojne.""",
          ["(1) 8.1 – A, ena od: po Leninovi smrti se je znebil tekmecev v partiji …; B, ena od: NSDAP je na volitvah dobila "
           "največ glasov, predsednik ga je imenoval za kanclerja …",
           "(1) 8.2 – A, dve od: čistke; tajna policija; zrežirani sodni procesi; gulagi; izgon v Sibirijo …; B, dve od: "
           "koncentracijska taborišča; nasilje; gestapo; noč dolgih nožev; obtožba komunistov za požig reichstaga …",
           "(1) 8.3 – A: NKVD; B: gestapo",
           "(1) 8.4 – A, dve od: plansko gospodarstvo (petletke); težka industrija in elektrifikacija; kolektivizacija; "
           "vlaganje v industrializacijo …; B, dve od: korporativizem; manj brezposelnih; javna dela; oboroževalna "
           "industrija; kapital v velikih kartelih …"]),
        Q(XX, 2, """V Italiji je Mussolini prav tako uvedel totalitarni sistem – fašizem. Fašistična agresivnost se je v tridesetih letih prenesla tudi na zunanjo politiko. Pri reševanju si pomagajte s sliko 6 v barvni prilogi.

Z osvajalsko-imperialističnimi težnjami je skušal doseči avtarkijo oziroma samozadostnost ter povečati italijansko ozemlje, kar je bila osrednja želja Italije že od združitve dalje. Mussolini je želel na ta način svoje ozemeljske ambicije prikriti in navidezno upravičiti s t. i. obnovo veličastnega rimskega imperija.

9.1. Navedite ozemlji, ki si ju je prisvojila Italija pred začetkom 2. svetovne vojne.
9.2. Pojasnite, zakaj je Mussolini želel ozemeljsko povečati Italijo.""",
          ["(1) 9.1 – dve od: Albanija; Etiopija / Abesinija; Reka",
           "(1) 9.2 – ena od: želel je obnoviti rimski imperij; imperialistične težnje; avtarkija / gospodarska "
           "samozadostnost …"],
          slika="Slika 6 (barvna priloga): italijanske zasedbe ozemelj v letih 1930–1940."),
        Q(XX, 3, """Španijo je pred začetkom 2. svetovne vojne pretresla državljanska vojna.

Na potek španske državljanske vojne je usodno vplival angleško-francoski pristanek in vztrajanje na politiki nevmešavanja ter podobna odločnost ameriškega predsednika Roosevelta, da se bo najstrožje držal nevtralnosti glede španskega spopada. Seveda ni nikoli šlo za vprašanje, ali se bodo zahodne demokracije neposredno vmešale v spopad. V nevarnosti je bila pravica republikine zakonito izvoljene vlade do kupovanja orožja, streliva in vojaških zalog od drugih demokratičnih držav. /…/

10.1. Katera dva tabora sta se oblikovala v Španiji med državljansko vojno?
10.2. Iz besedila razberite, kako se je imenovala politika Francije in Velike Britanije do španske državljanske vojne.
10.3. V čem se je politika Sovjetske zveze razlikovala od politike Francije in Velike Britanije v odnosu do španske državljanske vojne?""",
          ["(1) 10.1 – republikanci in nacionalisti / pučisti",
           "(1) 10.2 – politika nevmešavanja",
           "(1) 10.3 – ena od: Sovjetska zveza je republikance podprla z orožjem in denarjem (zaradi vmešavanja Nemčije in "
           "Italije). …"]),
    ]),
    R("Sodelovanje in konflikti v 20. stoletju", [
        Q(XX, 3, "Z napadom na Poljsko se je 1. 9. 1939 začela 2. svetovna vojna.\n\nObkrožite črke pred tremi pravilnimi "
                 "trditvami.",
          ["(1) B", "(1) E", "(1) F"],
          izbire=["2. svetovna vojna je predstavljala spopad med antantnimi in centralnimi silami.",
                  "S pogodbo o nenapadanju sta si Nemčija in Sovjetska zveza tajno razdelili Poljsko.",
                  "Rusi so šele spomladi 1941 strli odpor Finske, ki je Sovjetski zvezi odstopila del ozemlja.",
                  "ZDA so vstopile v vojno po napadu na Pearl Midway decembra 1941.",
                  "Nemški blitzkrieg se je leta 1941 končal z napadom na Sovjetsko zvezo blizu Moskve.",
                  "Do preobrata v vojni je prišlo leta 1942, ko so bile nemške vojaške enote razporejene po vsej Evropi."]),
        Q(XX, 2, """Prebivalstvo v okupiranih državah se je različno odzvalo na nemško okupacijo. Pri reševanju si pomagajte s sliko 7 v barvni prilogi.

12.1. Naštejte pet držav, kjer se je pojavilo odporniško gibanje.
12.2. Pojasnite razliko med kolaboracijo in odporniškim gibanjem.""",
          ["(1) 12.1 – pet od: Jugoslavija; Francija; Grčija; Poljska; Italija; Sovjetska zveza; Češkoslovaška …",
           "(1) 12.2 – Kolaboracija je sodelovanje z okupatorjem, odporniško gibanje pa boj proti njemu."],
          slika="Slika 7 (barvna priloga): oborožen odpor v zasedenih evropskih deželah v letih 1940–1945."),
        Q(XX, 1, "Med 2. svetovno vojno so za vojaške potrebe uporabili veliko znanstvenih in tehnoloških izumov, ki so jih "
                 "ali na novo odkrili ali izpopolnili.\n\nNavedite novosti, ki so jih uporabili v letalstvu.",
          ["(1) dve od: radar; reaktivno letalo; letala brez pilotov; vodeni izstrelki / računalniki; atomska bomba …"],
          slika="Slika 1: radarski sistem Chain Home."),
        Q(XX, 3, """Po koncu 2. svetovne vojne so na podlagi Rooseveltove zamisli o ustanovitvi mirovne organizacije ustanovili Organizacijo združenih narodov (OZN).

Roosevelt je skupaj s svojimi glavnimi zaveznicami odločno pripravljal /…/ osnovo za liberalni povojni svetovni red. Prvič je bila to OZN – posodobljeno in učinkovito Društvo narodov, v katerem bi se države lahko sestajale, da bi predstavile svoje težave, razrešile spore in sodelovale pri izločanju in kaznovanju agresivnih držav. Drugič je bil to mednarodni finančni režim z IMF in Mednarodno banko za obnovo in razvoj v središču. Zagotovil bi posojila za obnovo Evrope po vojni in zagotavljal konvertibilnost njenih valut in stabiliziral menjalne tečaje. Tretjič je bil tu še mednarodni trgovski režim z Mednarodno trgovsko organizacijo v središču.

14.1. Opišite, zakaj je bila ustanovljena OZN.
14.2. V katerem organu OZN ima vsaka država članica en glas?
14.3. Pojasnite, kako bi Roosevelt, poleg ustanovitve OZN, zagotovil osnovo za »povojni liberalni svetovni red«.""",
          ["(1) 14.1 – dve od: ohranjanje miru; reševanje sporov; kaznovanje agresivnih držav; sodelovanje na gospodarskem, "
           "kulturnem in znanstvenem področju; humanitarno delovanje; varovanje človekovih pravic …",
           "(1) 14.2 – v generalni skupščini",
           "(1) 14.3 – ena od: z mednarodnim finančnim režimom (IMF, Mednarodna banka); z mednarodnim trgovskim režimom; z "
           "obnovo Evrope; z enotnim mednarodnim ekonomskim sistemom …"]),
        Q(XX, 2, """Zavezništvo med ZDA in Sovjetsko zvezo se je po koncu 2. svetovne vojne začelo krhati.

15.1. Zakaj so se odnosi med ZDA in Sovjetsko zvezo poslabšali?
15.2. Pojasnite posledice razdora med ZDA in Sovjetsko zvezo za svetovno zunanjo politiko.""",
          ["(1) 15.1 – dva od: različni ideološki in politični interesi; nesoglasja glede povojnih mej; medsebojni očitki …",
           "(1) 15.2 – ena od: svet se je razdelil na dva bloka; hladna vojna; oboroževalna tekma; nastanek vojaško-političnih "
           "zvez"]),
        Q(XX, 5, """V času hladne vojne se je Evropa podobno kot svet razdelila na dva dela. Pri reševanju si pomagajte z besediloma ter s sliko 8 v barvni prilogi.

Zahodna Evropa se je v tem času izjemno hitro gospodarsko razvijala. K temu je precej doprinesla Evropska gospodarska skupnost. /…/ Zahodnoevropska družba se je izjemno hitro modernizirala in socialno osamosvajala. Poleg velike gospodarske rasti in produktivnosti je bil temelj takšnega razvoja tudi demografsko prestrukturiranje v smeri urbanizacije in hitrega zmanjševanja kmečkega prebivalstva ter v intenzivnem širjenju izobrazbe, ki je postala lažje dostopna vsem slojem. /…/ Na neprimerljivo nižji življenjski standard od zahodnega so se ljudje v vzhodnoevropskem »realnem socializmu« nekako privadili, čeprav verjetno ne sprijaznili in se tolažili z velikimi materialnim egalitarizmom.

Marshallova pomoč je bila povezana s predpostavko, da se evropske države zedinijo za načrt gospodarske obnove ter za razdelitev sredstev in za gospodarsko ter politično sodelovanje. Za to se je odločilo 17 zahodnoevropskih držav. Marshallov plan je bila pomembna gospodarska podlaga za rekonstrukcijo demokracije v Zahodni Evropi. /…/ Vzhodna Evropa je pod sovjetskim vplivom imela Marshallov plan – upravičeno – za ameriško ofenzivo na Evropo in ga je septembra odklonila, kar je imelo zanjo usodne gospodarske posledice.

Obkrožite črko pred izbranim blokom: A ZAHODNI BLOK · B VZHODNI BLOK

V obliki krajšega razmišljanja naštejte pet držav, ki so sodile v posamezni blok, pojasnite, pod čigavim vplivom je bil ideološko ta blok držav, navedite ime vojaške zveze, ki jo oblikujejo, opišite, kako so se države tega bloka odzvale na Marshallov plan, in pojasnite značilnosti gospodarskega sistema v njem.""",
          ["(1) pet držav – A: Francija, Velika Britanija, Zahodna Nemčija, Nizozemska, Belgija, Italija, Luksemburg …; B: "
           "Češkoslovaška, Madžarska, Poljska, Romunija, Bolgarija, Vzhodna Nemčija …",
           "(1) ideološki vpliv – A: ZDA / demokracija; B: Sovjetska zveza / komunizem",
           "(1) vojaška zveza – A: NATO; B: Varšavski pakt",
           "(1) Marshallov plan – A: države so prejele pomoč in dobile gospodarski zagon; B: pomoč so morale zavrniti, "
           "Sovjetska zveza je ustanovila SEV",
           "(1) gospodarski sistem – A, dva od: hiter razvoj; Evropska gospodarska skupnost; modernizacija; višji standard …; "
           "B, dva od: podržavljeno, plansko gospodarstvo; kolektivizacija; nižji standard …"],
          slika="Slika 8 (barvna priloga): evropske države po 2. svetovni vojni."),
        Q(XX, 2, """Nemčijo so po 2. svetovni vojni razdelili na štiri okupacijske cone. Nesoglasja med velesilami so kmalu prerasla v spor in blokado Berlina.

17.1. Kaj je skušal Stalin doseči z blokado Berlina?
17.2. Pojasnite, zakaj njegov ukrep ni bil uspešen.""",
          ["(1) 17.1 – ena od: prisiliti zahodne sile, da se odrečejo Berlinu / načrtu o zahodnonemški državi; odrezati "
           "zahodni Berlin od zahodnih con …",
           "(1) 17.2 – Zahodne sile so mesto oskrbovale po zračnem mostu."],
          slika="Slika 2: berlinska blokada."),
        Q(XX, 2, """Poleg nemškega vprašanja je povojno Evropo burila tudi usoda Trsta in Avstrije.

Povežite v pravilne pare tako, da na črto v levem stolpcu vpišete ustrezno črko iz desnega stolpca: A Avstrija · B Trst

______ STO
______ 7. člen
______ državna pogodba
______ Memorandum o soglasju""",
          ["(2) B; A; A; B"],
          dodatno=STIRI),
        Q(XX, 1, "Po Stalinovi smrti je mesto generalnega sekretarja sovjetske komunistične partije zasedel Nikita Hruščov, ki "
                 "si je zadal več nalog, najpomembnejša med njimi pa je bila destalinizacija.\n\nNavedite, s katerimi "
                 "ukrepi destalinizacije je Hruščov poskušal izkoreniniti vpliv Stalina.",
          ["(1) dva od: politične svoboščine; omilitev represije; opustitev Stalinove gospodarske politike; izpuščanje "
           "zapornikov iz gulagov; omejena liberalizacija; odprava kulta osebnosti; boljši odnosi z zahodom …"]),
        Q(XX, 1, "Tretji svet ali svet gospodarsko manj razvitih držav se je po 2. svetovni vojni soočil z naglim "
                 "osamosvajanjem nekdanjih kolonij. Osamosvajanje je številnim na novo nastalim afriškim in azijskim "
                 "državam prineslo številne težave.\n\nNavedite gospodarske težave, s katerimi so se soočale nekdanje "
                 "kolonije.",
          ["(1) dve od: nerazvita infrastruktura; pomanjkanje kapitala; gospodarska odvisnost od nekdanjih matičnih držav; "
           "premalo domačih strokovnjakov …"]),
        Q(XX, 3, """Bližnjevzhodna kriza je nastopila z nastankom države Izrael leta 1948. Želja Judov po lastni državi se je uresničila na podlagi resolucije OZN, medtem ko Palestina še danes ni priznana s strani vseh držav.

Varnost države je ogrožala tudi palestinska osvobodilna organizacija (PLO), ustanovljena leta 1964 iz različnih arabskih gverilskih skupin in političnih frakcij s ciljem uničenja Izraela z oboroženim bojem. PLO je podpirala številne gverilske napade na izraelske civilne in vojaške cilje, zato je po svetu zaslovela kot teroristična organizacija. V osemdesetih letih 20. stoletja je Jaser Arafat, predsednik PLO od leta 1969, prevzel vlogo voditelja države in skušal cilje organizacije doseči z diplomatskimi sredstvi.

21.1. Zakaj je palestinska osvobodilna organizacija (PLO) dobila sloves teroristične organizacije?
21.2. Navedite dve teroristični organizaciji, ki še danes delujeta na Bližnjem vzhodu.
21.3. Pojasnite, zakaj je terorizem še danes eden najbolj perečih problemov sodobnega sveta.""",
          ["(1) 21.1 – ena od: napadala je izraelske civilne in vojaške cilje; podpirala gverilske napade; zavzemala se je za "
           "oborožen boj proti Izraelu",
           "(1) 21.2 – dve od: Hamas; Al Kaida; Hezbolah; Palestinski islamski džihad; Islamska država …",
           "(1) 21.3 – ena od: ogroža mednarodni mir in varnost državljanov; boj proti njemu je zelo težak. …"]),
        Q(XX, 2, """Vietnamska vojna je bila dolgotrajen spopad na ozemljih današnjega Vietnama, Laosa in Kambodže. Z vpletenostjo ZDA je vojna postala medijsko zanimiva.

V 60. letih 20. stol. so se ZDA zavezale k obrambi Južnega Vietnama pred komunistično gverilo in njenimi zavezniki v severnovietnamski redni vojski. Do leta 1969 so v Vietnam poslale že več kot pol milijona vojaškega osebja. Vojna je terjala preveč žrtev, da bi ameriška javnost to lahko sprejela, in ameriškemu umiku v začetku leta 1973 je dve leti pozneje sledila zmaga za Severni Vietnam. Spopad je terjal življenja 58.336 Američanov in več kot milijona Vietnamcev.

22.1. Opišite politične razlike med Severnim in Južnim Vietnamom.
22.2. Pojasnite, zakaj se je vietnamska vojna močno zasidrala v kolektivnem spominu Američanov.""",
          ["(1) 22.1 – Sever je bil komunističen (podpirali sta ga Sovjetska zveza in Kitajska), jug (navidezno) demokratičen "
           "/ kapitalističen (podpirale so ga ZDA).",
           "(1) 22.2 – ena od: veliko ameriških žrtev; gospodarska škoda; poboji civilistov; posttravmatski sindrom "
           "veteranov …"]),
        Q(XX, 2, """V času hladne vojne je kubanska kriza najbolj ogrozila svetovni mir.

23.1. Zakaj je namestitev jedrskih raket na Kubi pomenila veliko grožnjo za ZDA?
23.2. Pojasnite posledice kubanske krize.""",
          ["(1) 23.1 – Rakete srednjega dometa bi dosegle in uničile velik del ZDA.",
           "(1) 23.2 – ena od: Sovjetska zveza je umaknila rakete s Kube; »rdeči telefon«; umik ameriških raket iz Turčije; "
           "ZDA niso rušile Castrovega režima …"],
          slika="Slika 3: namestitev jedrskih raket."),
        Q(XX, 2, """Popularna kultura je bila izraz številnih političnih in družbenih sprememb. Pomembno prizorišče ideološkega boja pa so bila tudi športna prizorišča, predvsem olimpijske igre.

Festival rocka v Woodstocku s 300 000 obiskovalci je višek gibanja Open air. Prireditev traja tri dni, na njej nastopajo svetovne zvezde: Jimi Hendrix, Janis Joplin in Joe Cocker. Woodstock hitro postane legenda. Sanje mladostniške subkulture o ljubezni in svobodi se v Woodstocku za tri dni uresničijo.
Glasba postane simbol nove generacije mladine, ki se upre kulturi srednjega sloja, ozkosrčni nravnosti in potrošni miselnosti svojih staršev. Mladina zavrača plitvo in osladno popularno glasbo in se navdušuje za njeno nasprotje, za rock and roll, ki se je razvil iz črnskih ritmov in bluesa.

24.1. Opišite značilnosti popularne kulture.
24.2. V katerih dveh športnih panogah je bilo pogosto rivalstvo med Američani in Rusi?""",
          ["(1) 24.1 – dve od: rock'n'roll; mladinska subkultura; dostopen film; veliki festivali; drugačno preživljanje "
           "prostega časa; idoli; ameriški način življenja; vrednote ljubezni in svobode …",
           "(1) 24.2 – dve od: košarka; hokej; gimnastika; boks; umetnostno drsanje; atletika …"],
          slika="Slika 4: »Čudež na ledu«."),
        Q(XX, 3, """Navedenim dogodkom dodajte ustrezno letnico: 1938, 1940, 1942, 1954, 1956, 1975.

______ Nemčija si je priključila Avstrijo.
______ Delavska vstaja na Poljskem je prerasla v ljudsko vstajo.
______ Na mirovni konferenci v Ženevi je bila potrjena delitev Koreje po 38. vzporedniku.
______ Podpisana je bila helsinška sklepna listina.
______ Nemčija je sprejela sklep o »dokončni rešitvi« judovskega vprašanja.
______ Nemčija, Japonska in Italija so si s podpisom trojnega pakta razdelile interesne sfere.""",
          ["(3) 1938; 1956; 1954; 1975; 1942; 1940"],
          dodatno=SEST),
    ]),
]

RAZ1 = {
    1: "Atentat je izvedel Gavrilo Princip, član Mlade Bosne, za katero naj bi stala srbska Črna roka. Prek sistema "
       "zavezništev se je spor razširil v svetovno vojno.",
    2: "Jutlandija – morje (F), Kobarid – italijanska fronta (C), Tannenberg – vzhodno bojišče (B), Cer – balkansko (D), "
       "Kajmakčalan – solunsko (E), Verdun – zahodno (A).",
    3: "ZDA so vstopile zaradi podmorniške vojne, Lusitanie, Zimmermannove brzojavke (Mehika) in posojil antanti. Hkrati je "
       "Rusijo pretresla februarska revolucija.",
    4: "Slovencem je bila všeč 10. točka o avtonomiji narodov Avstro-Ogrske. Društvo narodov je bilo šibko, ker ZDA niso "
       "pristopile in ni imelo vojske.",
    5: "Pravilne so B, D in F. Pogodbe so bile podpisane na več krajih (Saint-Germain, Trianon …), krivdo je prevzela "
       "Nemčija, ki je izgubila letalstvo in večino mornarice.",
    6: "Zlata doba je pomenila hitro rast, nizko brezposelnost in višji standard; borza se je zrušila zaradi špekulacij in "
       "nakupov delnic na kredit.",
    7: "Evropa je bila odvisna od ameriških posojil in naložb, zato je kriza zajela tudi njo.",
    8: "Primer za Hitlerja: kancler je postal leta 1933, nasprotnike je pošiljal v taborišča in v noči dolgih nožev obračunal "
       "s SA; tajna policija je bila gestapo; gospodarstvo je oživil z javnimi deli in oboroževanjem. Stalin: po Leninovi "
       "smrti, čistke in gulagi, NKVD, petletke in kolektivizacija.",
    9: "Italija si je prisvojila Etiopijo in Albanijo, ker je Mussolini hotel obnoviti rimski imperij.",
    10: "V Španiji sta se spopadla republikanci in nacionalisti. Francija in Britanija sta vodili politiko nevmešavanja, "
        "Sovjetska zveza pa je republikancem pošiljala orožje.",
    11: "Pravilne so B, E in F. Antanta in centralne sile sodijo v 1. svetovno vojno, Finska je podlegla v zimski vojni "
        "1940, ZDA pa so vstopile po napadu na Pearl Harbor.",
    12: "Odpor je bil npr. v Jugoslaviji, Franciji, Grčiji, na Poljskem in v Italiji. Kolaboracija je sodelovanje z "
        "okupatorjem, odpor pa boj proti njemu.",
    13: "V letalstvu so uporabili radar in reaktivna letala.",
    14: "OZN skrbi za mir in reševanje sporov; v generalni skupščini ima vsaka država en glas. Roosevelt je predvidel tudi "
        "finančni (IMF) in trgovski sistem.",
    15: "Velesili sta se razšli zaradi ideologije in povojnih meja; svet se je razdelil v hladni vojni.",
    16: "Primer za zahodni blok: Francija, Britanija, Zahodna Nemčija, Italija in Belgija so bile pod ameriškim vplivom, "
        "povezane v NATO, sprejele so Marshallovo pomoč in razvile tržno gospodarstvo z EGS. Vzhodni blok: Sovjetska zveza, "
        "Varšavski pakt, zavrnitev pomoči, SEV, plansko gospodarstvo.",
    17: "Stalin je hotel zahodne sile izriniti iz Berlina, a so mesto oskrbovale po zračnem mostu.",
    18: "STO in Memorandum o soglasju se nanašata na Trst (B), 7. člen in državna pogodba na Avstrijo (A).",
    19: "Hruščov je obsodil kult Stalina, izpustil zapornike iz gulagov in omilil represijo.",
    20: "Nove države so imele slabo infrastrukturo, malo kapitala in strokovnjakov ter so ostale odvisne od nekdanjih "
        "kolonialnih sil.",
    21: "PLO je izvajala napade na civiliste. Danes delujeta npr. Hamas in Hezbolah. Terorizem ogroža varnost in ga je težko "
        "zatreti.",
    22: "Severni Vietnam je bil komunističen, Južni pa je podpiral zahod. Vojna je Američane zaznamovala z žrtvami in "
        "travmami.",
    23: "Rakete na Kubi bi dosegle večino ZDA. Kriza se je končala z umikom raket in »rdečim telefonom«.",
    24: "Popularno kulturo so zaznamovali rock, mladinska subkultura in festivali; rivalstvo je bilo npr. v hokeju in "
        "košarki.",
    25: "Anšlus 1938, poljska vstaja 1956, Ženeva 1954, Helsinki 1975, »dokončna rešitev« 1942, trojni pakt 1940.",
}

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 2: Narodna zgodovina
# ---------------------------------------------------------------------------------------------------------------
POLA2 = [
    R("Antična kulturna dediščina na tleh današnje Slovenije", [
        Q(STARI, 3, """Izdelki situlske umetnosti pomenijo vrhunec ustvarjanja železnodobnega človeka.

Situle so nekdaj uporabljali bodisi za nagradne pokale zmagovalcem različnih tekmovanj bodisi za obredno posodo, iz katere so zajemali dragoceno pijačo /…/. Situle in pasne spone so izdelovali torevti na poseben način – figure so iztolkli z notranje strani /…/.

1.1. Kako so se imenovali izdelovalci situl?
1.2. Od kod izvira poimenovanje najbolj znane situle na Slovenskem?
1.3. Pojasnite pomen situl za proučevanje življenja v železni dobi.""",
          ["(1) 1.1 – torevti",
           "(1) 1.2 – po kraju Vače, kjer so jo našli",
           "(1) 1.3 – ena od: prikazujejo vsakdanje življenje in verske predstave; pričajo o ureditvi skupnosti; dokazujejo "
           "razvito obrt …"]),
        Q(STARI, 3, "V 3. stoletju pr. Kr. so se na ozemlju današnje Slovenije naselila keltska plemena in uveljavila "
                    "latensko kulturo.\n\nObkrožite črke pred tremi pravilnimi trditvami.",
          ["(1) A", "(1) C", "(1) D"],
          izbire=["S prihodom Keltov se je postopoma razvijalo denarno gospodarstvo.",
                  "Kelti so naše ozemlje poselili z Daljnega vzhoda.",
                  "V 2. stoletju pr. Kr. so keltski Noriki ustanovili Noriško kraljestvo.",
                  "Rimljani so z Noriki navezali dobre trgovske stike.",
                  "Kelti so poznali le preproste načine obdelave kovin.",
                  "Kelti so imeli v Ljubljani kovnico denarja."]),
        Q(STARI, 2, """Mitološko izročilo, geografski opisi in grška zemljepisna imena kažejo, da so Grki poznali naše ozemlje.

Jazon je šel po omenjeni poti iz Črnega morja do Donave, iz Donave po Savi in iz Save v Ljubljanico, ki je v spomin na to potovanje – tako meni Plinij, dobila ime Nauportus, ladjenosec.

3.1. Kdo je glede na mitološko izročilo vodil Argonavte?
3.2. Pojasnite, ali je v besedilu, ki je del mita, tudi kaj zgodovinske resnice o današnjem slovenskem ozemlju.""",
          ["(1) 3.1 – Jazon",
           "(1) 3.2 – ena od: Omenjene reke obstajajo in so bile plovne; Nauportus je rimsko ime za Vrhniko. …"]),
        Q(STARI, 3, """Rimsko osvajanje današnjega slovenskega ozemlja se je začelo z istrsko vojno (178–177 pr. Kr). Pri reševanju si pomagajte s sliko 4 v barvni prilogi.

4.1. Navedite štiri keltska plemena, ki so poseljevala današnje slovensko ozemlje.
4.2. S katero pomembno trgovsko potjo se je povečalo zanimanje Rimljanov za osvajanje današnjega slovenskega ozemlja?
4.3. Pojasnite, zakaj je bilo današnje slovensko ozemlje pomembno za Rimljane z vojaškega vidika.""",
          ["(1) 4.1 – štiri od: Noriki; Latobiki; Tavriski; Serapili; Sereti; Karni …",
           "(1) 4.2 – jantarna pot",
           "(1) 4.3 – ena od: bilo je odskočna deska za osvajanje na vzhod; kraški prehodi so omogočali lahek prehod iz "
           "Podonavja v Italijo; ljudstva (Kimbri, Tevtoni) so čez prelaze ogrožala Rim …"],
          slika="Slika 4 (barvna priloga): rimsko osvajanje slovenskega ozemlja v 2. in 1. stoletju pr. n. št."),
        Q(STARI, 2, """Rimljani so ozemlje današnje Slovenije razdelili na tri upravne enote, ki so na sliki 5 v barvni prilogi označene s številkami 1, 2 in 3.

K številkam pripišite imena upravnih enot.
1 ______
2 ______
3 ______""",
          ["(2) 1 – X. regija (Venetia et Histria) / Italija; 2 – Norik; 3 – Panonija"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka.",
          slika="Slika 5 (barvna priloga): slovensko ozemlje od 1. do 4. stoletja s tremi oštevilčenimi upravnimi enotami."),
        Q(STARI, 3, """Rimljani so na današnjem ozemlju Slovenije ustanovili več mest z različno stopnjo samouprave.

Rečno pristanišče in lega ob cesti, ki je povezovala Emono s Siscijo, sta mu v prometu določala izjemen pomen. Verjetno je bila tu prekladalna postaja za tiste rečne tovore, ki so jih zaradi nevarnih brzic v zgornjem toku Save raje preložili na vozove.

6.1. Pojasnite razloge za ustanavljanje rimskih mest na današnjem slovenskem ozemlju.
6.2. Katero rimsko mesto je opisano v besedilu?
6.3. Navedite vrsti statusa, ki so ga lahko imela rimska mesta.""",
          ["(1) 6.1 – ena od: lažji vojaški in gospodarski nadzor; širjenje rimske uprave in kulture …",
           "(1) 6.2 – Neviodun (Drnovo pri Krškem)",
           "(1) 6.3 – kolonija ali municipij"]),
        Q(STARI, 2, """Preko prostora današnje Slovenije so v rimskem času potekale pomembne trgovske poti.

S kakovostnimi predmeti, izdelanimi iz železa iz osrednje Slovenije, so velike akvilejske podjetniške družine trgovale v Panoniji. Pohorski marmor /…/ je bil v oddaljenih krajih ob Dravi in Donavi cenjeno blago. Ob Dravi navzdol so svoje izdelke prodajale tudi petovionske lončarske delavnice. Severna Istra je imela presežke v proizvodnji vina in olja, Kras in gorata območja pa v živinoreji.

7.1. Na podlagi besedila navedite štiri vrste različnega trgovskega blaga/surovin, ki so jih izvažali z našega ozemlja.
7.2. Katere prometne povezave so omogočale živahno trgovino?""",
          ["(1) 7.1 – štiri od: železni izdelki; marmor; lončarski izdelki; olje; vino; živina",
           "(1) 7.2 – ena od: dober cestni sistem; plovne reke"]),
        Q(STARI, 2, """V poznoantičnem obdobju sta se na današnjem slovenskem ozemlju začeli širiti dve monoteistični religiji.

O njej se ni smelo pisati ali govoriti. Obredi so potekali v zaključenih moških krogih. /…/ Mitra je bog dobrega, bog sonca. Rodil se je iz skale in se neprestano boril proti zlu. Prestal je neštete preizkušnje, da bi lahko daroval prvo živo stvar na zemlji, belega bika.

8.1. Katera religija, opisana v besedilu, se je razširila k nam z vzhoda?
8.2. V čem se je novo verovanje razlikovalo od prvotne rimske religije?""",
          ["(1) 8.1 – mitraizem",
           "(1) 8.2 – Bilo je monoteistično (vera v enega boga)."],
          slika="Slika 1: svetišče (mitrej)."),
    ]),
    R("Razvoj zgodovinskih dežel in Slovenci", [
        Q(SREDNJI, 2, """Po propadu Zahodnega rimskega cesarstva so na današnje slovensko ozemlje prihajala različna ljudstva. Pri reševanju si pomagajte s sliko 6 v barvni prilogi.

9.1. Katero germansko ljudstvo se je leta 568 odselilo v Italijo, njihov prostor pa so poselili Slovani?
9.2. Pojasnite, v čem sta se način življenja in gospodarstvo Slovanov razlikovala od življenja staroselcev.""",
          ["(1) 9.1 – Langobardi",
           "(1) 9.2 – ena od: preprosto obdelovanje zemlje (požigalništvo); velike družine in vaške skupnosti; lov, ribolov, "
           "živinoreja; lončena posoda; poganstvo …"],
          slika="Slika 6 (barvna priloga): naselitev Slovanov v vzhodnoalpski prostor."),
        Q(SREDNJI, 2, """Prihod Slovanov je v Vzhodnih Alpah povzročil postopno uveljavitev nove kulture.

Na novem ozemlju so Slovani našli razvito antično oziroma rimsko kulturo. Močno je bila prizadeta že med preseljevanjem drugih ljudstev, vendar se je staroselsko prebivalstvo ohranilo. Materialna in cerkvena kultura je bila z izjemo romanskih obalnih mest med naseljevanjem Slovanov večinoma uničena. Od prvotnega prebivalstva so prevzeli številna krajevna in vodna imena.

10.1. Navedite dve negativni posledici slovanske poselitve Vzhodnih Alp za staroselce.
10.2. Pojasnite, kaj nakazuje, da so staroselci živeli v sožitju s Slovani.""",
          ["(1) 10.1 – dve od: propad cerkvene organizacije; propad antičnih mest in materialne kulture; propad rimskega prava "
           "in latinščine; usahnila trgovina …",
           "(1) 10.2 – ena od: Slovani so prevzeli krajevna in vodna imena keltskega in rimskega izvora (Ig, Kras, Sava); "
           "imena z »Vlah« za romansko prebivalstvo …"]),
        Q(SREDNJI, 1, "Prva znana državna tvorba, v katero so bili vključeni tudi alpski Slovani, je bila Samova plemenska "
                      "zveza.\n\nKako je nastala prva slovanska državna tvorba?",
          ["(1) Slovani so se pod Samovim vodstvom uspešno uprli Avarom in se povezali v samostojno tvorbo."]),
        Q(SREDNJI, 3, "Po razpadu Samove plemenske zveze so samostojnost ohranili le Karantanci. Pri reševanju si pomagajte "
                      "s sliko 7 v barvni prilogi.\n\nObkrožite črke pred tremi pravilnimi trditvami.",
          ["(1) B", "(1) D", "(1) F"],
          slika="Slika 7 (barvna priloga): Karantanija po letu 828.",
          izbire=["Karantanijo je vodil knez, ki so ga spremljali krščeniki.",
                  "Središče Karantanije je bilo Gosposvetsko polje s Krnskim gradom.",
                  "Knez Valuk je bil prvi pokristjanjeni knez.",
                  "Karantanci so knezu izročali oblast z obredom ustoličevanja.",
                  "Vojni ujetniki in podrejeni staroselski krščanski prebivalci so bili svobodni.",
                  "Izguba samostojnosti je povezana s sodelovanjem v uporu Ljudevita Posavskega."]),
        Q(SREDNJI, 3, """Pokristjanjevanje Karantancev je bilo povezano z vrnitvijo Gorazda in Hotimirja iz Bavarske.

Irska cerkev je širila krščansko vero v mnogih pogledih z drugačnimi sredstvi kot uradna frankovska cerkev. Ne z mečem in silo, marveč z nenasilnimi sredstvi nauka /…/. Poleg tega je upošteval irski nauk stare poganske verske običaje in jih poskušal prilagoditi krščanstvu, v veliki meri je upošteval tudi ljudski jezik /…/.

13.1. Kateri škof je vodil pokristjanjevanje v Karantaniji?
13.2. Navedite tri značilnosti irske metode pokristjanjevanja.
13.3. Pojasnite, kako se je razrešil spor za cerkveni vpliv nad alpskimi Slovani med salzburško (nad)škofijo in oglejskim patriarhatom.""",
          ["(1) 13.1 – Modest",
           "(1) 13.2 – tri od: brez prisile; ljudski jezik; poganske šege s krščansko vsebino; nižja cerkvena desetina; opora "
           "na domače vrhnje sloje",
           "(1) 13.3 – Leta 811 je bila določena cerkvena meja med Salzburgom in Oglejem na reki Dravi."]),
        Q(SREDNJI, 2, """Po ukinitvi kneževin Karantanije in Karniole je slovenski prostor prvič spadal v državni okvir severno od Alp. Pri reševanju si pomagajte s sliko 8 v barvni prilogi.

14.1. V katero cesarstvo je bila v drugi polovici 10. stoletja vključena večina slovenskega prostora?
14.2. S kakšnim namenom so bile ustanovljene mejne krajine (marke), ki so bile sestavni del vojvodine Koroške?""",
          ["(1) 14.1 – Sveto rimsko (rimsko-nemško) cesarstvo",
           "(1) 14.2 – za obrambo (pred Madžari) in nadzor nad tem delom cesarstva"],
          slika="Slika 8 (barvna priloga): upravna ureditev jugovzhodnega dela Svetega rimskega cesarstva v 11. stoletju."),
        Q(SREDNJI, 2, """Med prvimi prejemniki posesti na današnjem slovenskem ozemlju so bile škofije.

Temelje gospostva je leta 973 z dvema darovnicama položil cesar Oton II., ki je freisinškemu škofu Abrahamu /…/ v osrednjih predelih takratne Kranjske podelil velik in zaokrožen teritorialni kompleks. /…/ Na tej podlagi je lahko vodil sistematično kolonizacijsko politiko, katere namen je bilo intenziviranje gospodarstva pridobljenega teritorija. /…/ Vendar domače prebivalstvo kmalu po teh prvih kolonizacijskih ukrepih ni več zadoščalo /…/. Na ravnino je dal škof naseliti koloniste z Bavarske /…/. Manjša skupina kolonistov pa je prišla s Koroške /…/.

15.1. Kateri pomembni zemljiški gospodje so bili lastniki Loškega gospostva?
15.2. Zakaj je naseljevanje poleg pospešitve gospodarstva sprožilo jezikovno-etnične spremembe?""",
          ["(1) 15.1 – freisinški škofje",
           "(1) 15.2 – ena od: Kolonisti so prišli iz nemških dežel (Bavarske, Koroške), ohranili svoj jezik in nastali so "
           "jezikovni otoki. …"]),
        Q(SREDNJI, 2, """Celjski grofje so bili domača dinastija z oblastjo nad velikim delom slovenskega ozemlja.

V pozni jeseni leta 1456 po rojstvu našega Gospoda se je Celje odelo v žalost. /…/ V črnino ogrnjeni konji so kneza pripeljali v cerkev, kamor ga je spremil dolg sprevod ljudi /…/. Oklepljeni vitez je raztrgal bandera knežjih grofij in prelomil rajnikov grb z besedami bolečine: Grofje Celjski in nikoli več.

16.1. O katerem celjskem grofu govori besedilo?
16.2. Pojasnite, kaj so pomenile besede »grofje Celjski in nikoli več«.""",
          ["(1) 16.1 – Ulrik II.",
           "(1) 16.2 – Z Ulrikom II., ki ni imel potomcev, je rodbina izumrla (posesti so po dedni pogodbi dobili "
           "Habsburžani)."]),
        Q(SREDNJI, 4, """V visokem srednjem veku je življenje plemstva in kmetov na Slovenskem potekalo na gradovih in v vaseh. Podeželje pa je zaznamovalo tudi nastajanje mestnih naselij in s tem pojav meščanstva.

Leta 1478 je dal cesar Friderik III. Ljubljančanom pravico, da smejo sprejemati v mestno zidovje tudi s kmetov pobegle ljudi. Nihče ni mogel takih pobeglih ljudi od meščanov terjati. Komur se je posrečilo doseči mestno obzidje in prestopiti prag mestnih vrat, je bil prost, nihče ni mogel več vprašati po njem. /…/ Sicer se je pa zahtevalo od vsakega, kdor je hotel biti sprejet med meščane in postati deležen njihovih pravic, da je že nekaj časa bival v mestu.

Velika večina kmetskega ljudstva je bila nesvobodna, podložna svoji zemljiški gosposki. /…/ Gospodar zemlje je bil hkrati neomejen gospod vseh ljudi, ki so bili na njej naseljeni /…/. Opravljati so mu morali vse potrebne posle na gradu /…/ ali pa jim je dal v obdelovanje kos zemlje, za kar so mu morali dajati del letnih pridelkov in opravljati tlako.

Obkrožite črko pred izbranim delom prebivalstva: A MEŠČANSTVO · B KMETJE (PODLOŽNIKI)

17.1. Navedite, s katerimi dejavnostmi se je ukvarjal izbrani sloj prebivalstva.
17.2. Pojasnite njegov pravni položaj.
17.3. Kaj je pomenil rek »mestni zrak osvobaja«?
17.4. Pojasnite, kako so se zavarovali pred turškimi vpadi.""",
          ["(1) 17.1 – A: trgovina, obrt; B: poljedelstvo, živinoreja, dodatni zaslužek z obrtjo in podeželsko trgovino",
           "(1) 17.2 – A: meščani so bili osebno svobodni, mesto je vodil mestni svet, sodil mestni sodnik; B: kmetje so bili "
           "nesvobodni, podrejeni zemljiškemu gospodu, ki je imel nad njimi sodno oblast; dajali so dajatve in tlako",
           "(1) 17.3 – Kmet, ki je pribežal v mesto, je postal osebno svoboden.",
           "(1) 17.4 – A: utrdili so obzidje in se zaprli za njim; B: skrivali so se v gozdovih in jamah ter gradili tabore "
           "okoli cerkva"]),
        Q(SREDNJI, 1, "Prebivalci srednjeveških mest so bili jezikovno in etnično različni.\n\nKatera dva jezika sta se poleg "
                      "slovenščine še uporabljala v mestih na Slovenskem?",
          ["(1) dva od: nemščina; italijanščina; latinščina"]),
        Q(SREDNJI, 2, """Gradovi, dvori, cerkve, zlasti pa samostani so bili kulturna in intelektualna središča.

Povežite kulturna središča tako, da črko pred opisom v desnem stolpcu napišite na ustrezno črtico v levem stolpcu: A največja knjižnica na Slovenskem · B rokopisi, tudi v slovenščini · C trubadurji in viteški pevci (minezengerji) · D celjski oltar

______ gradovi
______ Ptujska gora
______ kartuzija Žiče
______ cistercijanski samostan Stična""",
          ["(2) C; D; A; B"],
          dodatno=STIRI),
        Q(SREDNJI, 2, """V 15. stoletju so se začeli turški vpadi na naše ozemlje. Ogrožene dežele so bile prisiljene organizirati obrambo.

Ferdinand I. je skušal najprej urediti obrambo na Hrvaškem. Kranjci so pisali, da »predzid krščanstva« zasluži posebno pozornost. Dežela južno od Kolpe je bila tako uničena in izropana, da se ni mogla več braniti. /…/ Stanovi so predlagali, naj bi ob meji vpeljali stalno stražo vse leto in ne več samo v poletih mesecih.

20.1. Kako se je imenoval obrambni pas, ki so ga za obrambo pred Turki organizirali na Hrvaškem?
20.2. Pojasnite, kdo je v tem obrambnem pasu opravljal vojaško službo.""",
          ["(1) 20.1 – Vojna krajina",
           "(1) 20.2 – uskoki (pravoslavno vlaško živinorejsko prebivalstvo, pribežniki pred Turki)"]),
        Q(SREDNJI, 5, """Zaostritev odnosov med zemljiškimi gospodi in kmeti je na prehodu iz 15. v 16. stoletje izzvala velike kmečke upore. Pri reševanju si pomagajte z besediloma ter s sliko 9 v barvni prilogi.

Poslej so nastale kmečke zveze v vseh notranjeavstrijskih deželah, v uporniško gibanje, ki je zajelo skoraj celotno slovensko etnično ozemlje, pa je bilo vključenih okoli 80.000 podložnikov. /…/ Po petih mesecih kmečkega uporništva, razen na Koroškem in organizacijsko in vojaško šibko ter nepovezano in razdrobljeno na posamezne dežele, je prišlo do obračuna. /…/ Za slovenskim kmečkim uporom /…/ so ostale tudi prve v slovenščini tiskane besede. /…/ »stara pravda in »leukhup, leukhup, leukhup, leukhup woga /uboga/ gmaina«.

Zgodovinski spomin je kmete vzpodbujal k vztrajnosti, hkrati pa tudi k skrbnejšim vojaškim pripravam, iz katerih je rasla samozavest, a tudi previsoki cilji, kot so izločitev vloge fevdalcev iz družbe, vzpostavitev cesarskega namestništva v Zagrebu, prevzem skrbi za mejo, mitninska in carinska prostost trgovskih poti za kmečko trgovino ter pobiranje vseh dajatev z lastnimi ljudmi. /…/ Po štirinajstih dneh je bil upor zadušen. /…/ Sredi februarja je v Zagrebu sledil še epilog. Javno sta bila usmrčena voditelja upora /…/

Obkrožite črko pred izbranim uporom: A VSESLOVENSKI KMEČKI UPOR · B HRVAŠKO-SLOVENSKI KMEČKI UPOR

V obliki krajšega razmišljanja navedite letnico kmečkega upora; naštejte tiste slovenske dežele, ki so bile del tega upora; razložite značilnosti upora; pojasnite razloge za neuspeh kmetov in kakšne so bile posledice za uporne kmete oziroma voditelje upora.""",
          ["(1) letnica – A: 1515; B: 1572/1573",
           "(1) dežele – A: tri od Štajerska, Koroška, Kranjska, Goriška; B: Štajerska in (del) Kranjske",
           "(1) značilnosti – A, dve od: zahteva po stari pravdi; neuspešno posredovanje pri cesarju Maksimilijanu; upor proti "
           "fevdalnemu redu; prve tiskane slovenske besede …; B, dve od: cesarsko namestništvo v Zagrebu; svobodna trgovina; "
           "pobiranje dajatev in obramba meje s svojimi ljudmi; uskoki niso sodelovali / so pomagali zatreti upor …",
           "(1) razlogi za neuspeh – dva od: preveliko zaupanje v cesarja; slaba izurjenost in oborožitev (kmečko orodje); "
           "slabo povezana uporniška jedra in otežena komunikacija; neenotne zahteve …",
           "(1) posledice – dve od: povrnitev škode; puntarski pfenig / davek; dodatna tlaka; mučenje, pohabljanje in poboji "
           "upornikov; (B) javna usmrtitev Matije Gubca v Zagrebu …"],
          slika="Slika 9 (barvna priloga): kmečki upori na Slovenskem."),
        Q(SREDNJI, 2, """V 16. stoletju se je v slovenski prostor preko humanizma širila reformacija. Osrednja osebnost slovenskega protestantizma je bil Primož Trubar.

V vsakem mestu, trgu in pri slednji fari je treba imeti učitelje in šolarje: v mestih in trgih, da se učijo latinsko in nemško, pri farah pa, da se od duhovnikov, kaplanov in cerkovnikov učijo slovenskega črkopisa, branja in pisanja.

22.1. V katerem delu je Trubar predstavil organizacijo protestantske cerkve?
22.2. Kakšna je bila njegova vizija glede uporabe jezika in poučevanja?""",
          ["(1) 22.1 – Cerkovna ordninga (Cerkveni red)",
           "(1) 22.2 – ena od: V župnijskih šolah naj se poučuje slovenščina / versko izobraževanje v slovenščini; v mestih in "
           "trgih latinščina in nemščina. …"]),
        Q(SREDNJI, 2, """Poleg Trubarja so na področju literarnega ustvarjanja delovali še drugi protestantski pisci.

K naštetim delom pripišite ime in priimek njihovega avtorja.
Zimske urice: ______
prevod Svetega pisma: ______
Otročja Biblija: ______
Abecednik: ______""",
          ["(2) Adam Bohorič; Jurij Dalmatin; Sebastijan Krelj; Primož Trubar"],
          dodatno=STIRI,
          slika="Slika 2: slikovno gradivo k nalogi."),
        Q(SREDNJI, 2, """Protestantski pisci so v času od 1550 do 1595 izdali okoli 50 slovenskih knjig, od katerih so bile nekatere tiskane tudi pri nas.

Kmalu po tem, ko je bila v Nemčiji natisnjena prva slovenska knjiga, Trubarjev Katekizem (1550), je Ljubljana dobila prvo tiskarno na Slovenskem. Leta 1575 jo je ustanovil /…/ in jo razširil na tiskarstvo in založništvo. Iz njegove delavnice so prišle značilne knjižne vezave, predvsem pa prva na Slovenskem natisnjena slovenska knjiga, tj. Dalmatinov prevod knjige Jezus Sirah.

24.1. Kdo je bil ustanovitelj te tiskarne v Ljubljani?
24.2. Pojasnite, kaj so s tiskanjem verskih knjig želeli doseči protestanti.""",
          ["(1) 24.1 – Janž Mandelc",
           "(1) 24.2 – da bi bilo Sveto pismo / verski nauk dostopen vsakemu verniku v njegovem jeziku"],
          slika="Slika 3: tiskarna."),
        Q(SREDNJI, 3, """Navedenim dogodkom dodajte ustrezno letnico: 828, 869, 976, 1436, 1478, 1564.

______ Celjski grofje so bili povzdignjeni v državne kneze.
______ Karantanija je izgubila notranjepolitično neodvisnost.
______ Trubar je za potrebe protestantske cerkve izdal Cerkveni red.
______ Koroški kmečki upor je bil prvi večji upor na Slovenskem.
______ Kocelj je zavladal kot samostojni knez v Spodnji Panoniji.
______ Cesar Oton II. je ustanovil vojvodino Koroško.""",
          ["(3) 1436; 828; 1564; 1478; 869; 976"],
          dodatno=SEST),
    ]),
]

RAZ2 = {
    1: "Situle so izdelovali torevti; najbolj znana je situla z Vač. Upodobitve na situlah pričajo o vsakdanjem življenju, "
       "obredih in obrti železne dobe.",
    2: "Pravilne so A, C in D. Kelti so prišli z zahoda, bili so odlični kovinarji, kovnice v Ljubljani pa niso imeli.",
    3: "Argonavte je vodil Jazon. Mit ima zgodovinsko jedro: reke obstajajo, Nauportus pa je Vrhnika.",
    4: "Naše kraje so poseljevali Noriki, Latobiki, Tavriski in Karni. Rimljane je pritegnila jantarna pot, ozemlje pa je "
       "bilo vrata v Italijo in odskočna deska na vzhod.",
    5: "Številka 1 je X. regija Italije, 2 je Norik, 3 je Panonija.",
    6: "Mesta so utrjevala rimski nadzor in kulturo. Opisan je Neviodun (Drnovo); mesta so bila kolonije ali municipiji.",
    7: "Izvažali so železo, marmor, lončenino, vino, olje in živino; trgovino so omogočale ceste in plovne reke.",
    8: "Opisan je mitraizem, ki je bil v nasprotju z rimsko vero monoteističen.",
    9: "Leta 568 so v Italijo odšli Langobardi. Slovani so bili pogani, živeli v vaških skupnostih in požigali gozd za njive.",
    10: "S prihodom Slovanov so propadla mesta, cerkvena organizacija in latinščina; sožitje dokazujejo prevzeta imena "
        "(Sava, Kras, Ig).",
    11: "Samova zveza je nastala z uporom Slovanov proti Avarom.",
    12: "Pravilne so B, D in F. Kneza so spremljali kosezi, prvi krščeni knez je bil Hotimir (ali Gorazd), sužnji pa niso "
        "bili svobodni.",
    13: "Pokristjanjevanje je vodil škof Modest po irski metodi: brez sile, v ljudskem jeziku in s prilagoditvijo šeg. Meja "
        "med Salzburgom in Oglejem je bila leta 811 določena na Dravi.",
    14: "Večina ozemlja je spadala v Sveto rimsko cesarstvo; marke so branile mejo pred Madžari.",
    15: "Loško gospostvo so imeli freisinški škofje; nemški kolonisti so ustvarili jezikovne otoke.",
    16: "Besedilo opisuje pogreb Ulrika II.; z njim je rodbina Celjskih izumrla.",
    17: "Primer za meščane: ukvarjali so se s trgovino in obrtjo, bili osebno svobodni, kmet, ki je zbežal v mesto, je "
        "postal svoboden, pred Turki pa so jih branila obzidja. Kmetje: poljedelstvo, podložnost gospodu, tabori.",
    18: "V mestih so govorili tudi nemško, italijansko in latinsko.",
    19: "Gradovi – minezengerji (C), Ptujska gora – celjski oltar (D), Žiče – največja knjižnica (A), Stična – rokopisi "
        "(B).",
    20: "Obrambni pas je bila Vojna krajina, v kateri so službovali uskoki.",
    21: "Primer za vseslovenski upor (1515): zajel je Kranjsko, Štajersko in Koroško, kmetje so zahtevali staro pravdo in "
        "upali na cesarja; neuspešni so bili zaradi slabe oborožitve in razdrobljenosti, sledili so poboji, odškodnina "
        "in puntarski pfenig. Hrvaško-slovenski upor (1573): Štajerska in Kranjska, zahteva po cesarskem namestništvu v "
        "Zagrebu, Gubčeva usmrtitev.",
    22: "Organizacijo cerkve je Trubar opisal v Cerkovni ordningi; zahteval je šole s slovenščino v vsaki župniji.",
    23: "Zimske urice – Bohorič, prevod Svetega pisma – Dalmatin, Otročja Biblija – Krelj, Abecednik – Trubar.",
    24: "Prvo tiskarno v Ljubljani je ustanovil Janž Mandelc; protestanti so hoteli vernikom omogočiti branje Svetega "
        "pisma v maternem jeziku.",
    25: "Celjski knezi 1436, izguba samostojnosti Karantanije 828, Cerkveni red 1564, koroški upor 1478, Kocelj 869, "
        "vojvodina Koroška 976.",
}
