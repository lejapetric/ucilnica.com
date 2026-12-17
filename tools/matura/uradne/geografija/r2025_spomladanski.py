# Geografija, spomladanski rok 2025 (M251-501-1-1, M251-501-1-2, navodila M251-501-1-3)
LETO = 2025
ROK = "spomladanski"
DATUM = "3. junij 2025"
RIC = {
    "pola1": "https://www.ric.si/mma/M251-501-1-1.pdf/2025101311090766/?m=1760346547",
    "pola2": "https://www.ric.si/mma/M251-501-1-2.pdf/2025101311091371/?m=1760346553",
    "ocenjevanje": "https://www.ric.si/mma/M251-501-1-3.pdf/2025101311090800/?m=1760346548",
}

POJ2 = "Za popolno pojasnitev 2 točki, za samo opis 1 točka."

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 1: Obča geografija – Regionalna geografija sveta in Evrope
# ---------------------------------------------------------------------------------------------------------------
POLA1 = [
    R("Obča", [
        Q(OBCA, 2, """Med naštetimi pojmi obkrožite podnebni dejavnik in razložite vpliv reliefa na temperaturo.

padavine · Sončevo sevanje · razporeditev kopnega in morja · morski valovi
Razlaga: ______""",
          ["(1) razporeditev kopnega in morja",
           "(1) ena od:", "• Temperatura se z višino niža.",
           "• V kotlinah / dolinah / zaprtih kotanjah so pozimi temperature nižje.",
           "• Prisojna pobočja so toplejša / osojna pobočja so hladnejša."]),
        Q(OBCA, 2, """Imenujte podnebni tip, ki ga prikazuje klimogram na sliki 1, in napišite letno temperaturno amplitudo tega kraja (ne pozabite na ustrezno enoto).

Podnebni tip: ______
Temperaturna amplituda: ______""",
          ["(1) subtropsko polsuho (podnebje)", "(1) vse vrednosti med 14 in 17 °C"],
          slika="Slika 1: klimogram kraja Alice Springs (T = 20,9 °C, P = 285 mm). Temperaturna krivulja je najvišja "
                "decembra in januarja (okoli 28 °C) in najnižja junija in julija (okoli 12 °C). Padavin je malo, "
                "v vseh mesecih pod 50 mm, največ poleti (od decembra do marca)."),
        Q(OBCA, 2, """Glede na sliko 6 v barvni prilogi napišite vremenotvorno središče, ki vpliva na vreme v Južni Evropi, in navedite vrednost dveh podnebnih elementov v Sloveniji.

Vremenotvorno središče: ______
Vrednost podnebnih elementov: 1 ______ 2 ______""",
          ["(1) (azorski) anticiklon / (azorski) maksimum",
           "(1) dve od:", "• temperatura je 27 °C",
           "• zračni tlak je enak ali višji od 1020 hPa (mbar) do vključno 1029 hPa (mbar)",
           "• 0 mm padavin / brez padavin"],
          dodatno="Za dve pravilni vrednosti 1 točka.",
          slika="Slika 6 (barvna priloga): vremenska karta Evrope s temperaturami v °C, izobarami, frontami in "
                "vremenskimi znaki. Nad Atlantikom in Južno Evropo je območje visokega zračnega tlaka (A, izobara "
                "1020 hPa), ciklon (C) z vremenskimi frontami je nad severnim Atlantikom in Skandinavijo. Nad "
                "Slovenijo je jasno, temperatura je 27 °C, padavin ni."),
        Q(OBCA, 2, "Pojasnite nastanek najpogostejše vrste padavin po nastanku na območjih z ekvatorialnim podnebjem.",
          ["(2) ena od:",
           "• Zaradi ogretosti površja se zrak dviguje (pri tem se ohlaja) in pride do kondenzacije.",
           "• Zaradi visokih temperatur se topli zrak dviguje (pri tem se ohlaja) in izgublja sposobnost "
           "zadrževanja vlage / se zmanjšuje njegova maksimalna vlaga / se zvišuje njegova relativna vlaga.",
           "• Zaradi stekanja pasatov k ekvatorju se tam zrak dviga, pride do kondenzacije.",
           "• Na ekvatorju je območje nizkega zračnega tlaka, zato se zrak dviguje / vlaga kondenzira."],
          dodatno=POJ2),
        Q(OBCA, 2, "Predvidene podnebne spremembe bodo v 21. stoletju povzročile pogostejše pojavljanje vremenskih "
                   "nesreč. Poleg pogostejših poplav, neviht in toče pojasnite še en vpliv predvidenih sprememb "
                   "temperature na kmetijstvo.",
          ["(2) ena od:",
           "• Zaradi višjih temperatur bodo suše pogostejše.",
           "• Zaradi višjih temperatur bodo nekateri toploljubni kmetijski pridelki uspevali na višjih nadmorskih "
           "višinah / geografskih širinah.",
           "• Zaradi višjih temperatur bo daljša vegetacijska doba.",
           "• Zaradi višjih temperatur bo treba namakati več kmetijskih površin.",
           "• Zaradi vse višjih temperatur bodo pogostejši požari.",
           "• Zaradi zgodnejše vegetacijske dobe je večja nevarnost pozeb."],
          dodatno=POJ2),
    ]),
    R("Svet 1", [
        Q(SVET, 2, """Na sliki 7 v barvni prilogi so s črkami A, B in C označeni Japonsko otočje, Gangeško nižavje in Dekanska planota. Izpišite črko pokrajine z najstarejšimi kamninami in črko pokrajine z najmlajšimi kamninami.

Črka pokrajine z najstarejšimi kamninami: ______
Črka pokrajine z najmlajšimi kamninami: ______""",
          ["(1) C", "(1) B"],
          slika="Slika 7 (barvna priloga): reliefni zemljevid Azije. A kaže na Japonsko otočje, B na nižavje ob "
                "vznožju Himalaje na severu Indije, C na osrednji del Indijskega polotoka."),
        Q(SVET, 2, """Imenujte mladonagubano gorovje na severozahodu Afrike in opišite vzrok za njegov nastanek.

Ime gorovja: ______
Opis: ______""",
          ["(1) Atlas / Atlaško gorovje",
           "(1) ena od:", "• subdukcija / (s)podrivanje / tonjenje ene plošče pod drugo",
           "• trk (kolizija) / podrivanje Afriške plošče pod Evrazijsko ploščo",
           "• trk (kolizija) / podrivanje dveh litosferskih plošč", "• približevanje dveh litosferskih plošč",
           "• alpidska orogeneza / gubanje", "• konvergentni stik litosferskih plošč / konvergenca"]),
        Q(SVET, 2, """S pomočjo slike 8 v barvni prilogi pred vsako trditvijo napišite DA, če je pravilna, in NE, če je napačna.

______ Kuba leži na isti litosferski plošči kot Argentina.
______ Indonezija je potresno bolj ogrožena kot Južnoafriška republika.
______ Evrazijska litosferska plošča je na severu tektonsko manj aktivna kot na jugu.""",
          ["(2) NE; DA; DA"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve ali eno 1 točka.",
          slika="Slika 8 (barvna priloga): potresna območja na svetu z mejami litosferskih plošč (Severnoameriška, "
                "Karibska, Južnoameriška, Afriška, Evrazijska, Indoavstralska, Tihooceanska …). Močnejša potresna "
                "območja so ob Tihem oceanu, v Indoneziji ter v pasu od Sredozemlja do Himalaje; sever Evrazije in "
                "jug Afrike sta brez potresnih območij."),
        Q(SVET, 2, "Pojasnite eno razliko v reliefu ali po nastanku med Jezerskim višavjem in Zmajevimi gorami.",
          ["(2) ena od:",
           "• Zaradi prelamljanja ima Jezersko višavje bolj izrazite tektonske udorine (kotline, jarke) kot Zmajeve "
           "gore / ima večja jezera kot Zmajeve gore.",
           "• Na Jezersko višavje je vplivalo tektonsko dviganje (in grezanje), na Zmajeve gore pa gubanje.",
           "• Na Jezerskem višavju je (bil) vulkanizem bolj aktiven kot v Zmajevih gorah / je vulkanski relief bolj "
           "izrazit kot v Zmajevih gorah.",
           "• Zaradi vulkanizma je Jezersko višavje višje od Zmajevih gora.",
           "• Zmajeve gore so po nastanku starejše, ker so hercinskega nastanka / nastale v paleozoiku.",
           "• Zmajeve gore so posledica gubanja, Jezersko višavje pa je posledica tektonike / prelamljanja / "
           "razlamljanja in grezanja.",
           "• Zmajeve gore so starejše / nastale v paleozoiku / v hercinski orogenezi, zato so bolj uravnane / so "
           "nižje od Jezerskega višavja."],
          dodatno=POJ2),
        Q(SVET, 2, """S pomočjo besedila pojasnite vpliv reliefa na veliko količino padavin na severovzhodu Indije.

»Cherrapunji v hribovju Khasi na severovzhodu Indije ima dva deževna svetovna rekorda. Prvi je največja količina dežja, ki je padla v enem letu: med avgustom 1860 in julijem 1861 je namreč padlo 26470 milimetrov oziroma skoraj 26,5 metra dežja. V Cherrapunjiju so zabeležili tudi najbolj deževen mesec: julija 1861 je padlo 9296 milimetrov dežja.«
(Vir: https://siol.net/trendi/potovanja/najbolj-dezevni-kraji-na-svetu-281104. Pridobljeno: 2. 10. 2023.)""",
          ["(2) ena od:",
           "• Visoko gorovje / Himalaja povzroči orografski dvig vlažnih zračnih mas in obilne padavine.",
           "• Orografski dvig poletnega monsuna povzroči obilne padavine.",
           "• Orografski dvig na privetrni strani povzroči veliko namočenost.",
           "• Dviganje zraka čez gorsko pregrado povzroči nastanek obilnih padavin."],
          dodatno=POJ2),
    ]),
    R("Svet 2", [
        Q(SVET, 2, """Imenujte kmetijski pas v ZDA, ki je na sliki 2 označen s črko A. Opišite družbenogeografski vzrok za njegov nastanek.

Kmetijski pas: ______
Družbenogeografski vzrok: ______""",
          ["(1) mlečni",
           "(1) ena od:", "• trg / tržišče", "• velika mesta", "• veliko prebivalcev / gosta poselitev",
           "• vsakodnevna oskrba mest z mlekom", "• velika potreba po mlečnih proizvodih"],
          slika="Slika 2: zemljevid kmetijskih pasov ZDA (brez legende). Črka A je na severovzhodu ZDA, ob Velikih "
                "jezerih in v Novi Angliji, kjer so velika mesta (New York, Boston, Chicago)."),
        Q(SVET, 2, """Imenujte afriško državo, v kateri je tržna živinoreja najbolj razvita. Med naštetimi oblikami živinoreje obkrožite prevladujočo obliko živinoreje v tej državi.

Država: ______
OBLIKA ŽIVINOREJE: hlevska · mlečna · pašna · specializirana""",
          ["(1) Republika Južna Afrika / JAR / Južnoafriška republika / Južna Afrika", "(1) pašna / mlečna"]),
        Q(SVET, 2, "Obkrožite črki pred pravilnima trditvama o gospodarstvu Latinske Amerike.",
          ["(1) A", "(1) B"],
          izbire=["Brazilski regiji Jugovzhod in Severovzhod sta si glede gospodarskega razvoja zelo različni, "
                  "Jugovzhod je gospodarsko najmočnejša regija, Severovzhod pa gospodarsko najrevnejši del Brazilije.",
                  "V Amazoniji so zelo velike govedorejske farme, ki so večinoma v tuji lasti.",
                  "Andske države, ki ležijo na gorovju iz starejšega zemeljskega obdobja, so znane po nahajališčih "
                  "različnih rud, vendar je pomen rudarstva v zadnjih letih upadel.",
                  "Kolonialna preteklost in tradicija pridelovanja kakovostnega bombaža vplivata na to, da je bombaž "
                  "še vedno glavni izvozni artikel Kube."]),
        Q(SVET, 2, """Pojasnite enega izmed gospodarskih ukrepov, ki so vplivali na razvoj v besedilu opisanega območja.

»Konec sedemdesetih let je v Shenzhenu, podeželskem kraju tik ob meji s Hongkongom, živelo le okoli 80 000 ljudi. Ko so tam ustanovili posebno gospodarsko cono, se je v naslednjih desetletjih Shenzhen spremenil v najhitreje rastoče (vele)mesto v človeški zgodovini. Včasih je veljal za tovarno sveta, danes pa je dom kitajskih tehnoloških velikanov. To kitajsko mesto je pogosto navedeno kot glavna kitajska protiutež ameriški Silicijevi dolini. Tam se kopičijo obetavna zagonska podjetja, obenem pa se pospešeno razvija tehnologija prihodnosti, med drugim imata v mestu sedež podjetji Tencent in Huawei.«
(Prirejeno po: https://svetkapitala.delo.si/ikonomija/v-kitajskem-mestu-shenzhen-prva-samostojna-pokritost-z-omrezjem-5g/. Pridobljeno: 31. 8. 2023.)""",
          ["(2) ena od:",
           "• Zaradi manjšega vpliva politike so bila območja bolj privlačna za tuja vlaganja.",
           "• Zaradi veliko poceni delovne sile so bili stroški dela zelo nizki.",
           "• Zaradi nizkih stroškov dela so bili privlačni za finančni kapital / prihod podjetij od drugod / so bili "
           "močan konkurent na svetovnem trgu.",
           "• Zaradi nižjih davkov / milejših okoljskih standardov je bilo vabljivo za številne finančne naložbe / "
           "akumulacijo kapitala / zasebna vlaganja.",
           "• Z različnimi olajšavami so privabili tuje naložbe.",
           "• Ugodna obalna lega v zaledju Hongkonga je pripomogla k vnosu znanja in tehnologije."],
          dodatno=POJ2),
        Q(SVET, 2, "Slika 9 v barvni prilogi prikazuje spreminjanje količine padavin v mm na desetletje v obdobju "
                   "1950–2015 v Avstraliji. Pojasnite vpliv omenjenih sprememb na območju Avstralije, označenem s "
                   "črko A, na kmetijstvo.",
          ["(2) ena od:",
           "• Zaradi manjše količine padavin bodo morali namakati večja območja / bodo imeli manj vode za namakanje.",
           "• Zaradi pomanjkanja vode za namakanje bodo morali vodo pridobivati iz morja (desalinizacija).",
           "• Zaradi manjše količine padavin bodo pogostejše suše, ki ogrožajo kmetijstvo / bo manj pridelka / "
           "bodo začeli opuščati kmetijstvo.",
           "• Zaradi manjše količine padavin bodo uvajali nove oblike kmetijstva / nove kulturne rastline, ki bodo "
           "prilagojene na sušo.",
           "• Zaradi manjše količine padavin bodo uporabljali še več arteške vode."],
          dodatno=POJ2,
          slika="Slika 9 (barvna priloga): zemljevid Avstralije s spremembo padavin v mm na desetletje (od −50 do "
                "+50 mm). Na severozahodu se je padavin povečalo (zeleno), na vzhodu in jugovzhodu pa zmanjšalo "
                "(rdeče). Črka A je na jugovzhodu celine (porečje Murraya in Darlinga), kjer se je padavin zmanjšalo."),
    ]),
    R("Evropa 1", [
        Q(EVR, 1, "Obkrožite črko pred ustreznim naslovom za sliko 10 v barvni prilogi.",
          ["(1) C"],
          izbire=["Reliefna karta Evrope.", "Karta kamnin v Evropi.", "Tektonske enote Evrope."],
          slika="Slika 10 (barvna priloga): zemljevid Evrope v štirih barvah z legendo A, B, C in D. A (vijolična) "
                "pokriva Fenoskandijo in Vzhodnoevropsko nižavje, B (modra) zahodno Norveško, Škotsko in Irsko, C "
                "(zelena) del Srednje Evrope od Francije do Poljske, D (oranžna) južno Evropo z Alpami, Pireneji, "
                "Apenini, Karpati in Balkanom; rdeče črte so prelomi in gorske verige."),
        Q(EVR, 3, """V legendi na sliki 10 v barvni prilogi so s črkami A, B, C in D označena štiri območja v Evropi. Izpišite črko območja, kjer so najstarejša gorovja, in opišite dve značilnosti nastanka območja, ki je na sliki 10 označeno s črko C.

Najstarejša gorovja so na območju, označenem s črko ______.
Značilnosti nastanka območja, označenega s črko C: 1 ______ 2 ______""",
          ["(1) B",
           "(2) dve od:", "• (hercinska) orogeneza / gubanje", "• nastalo v paleozoiku / mlajšem paleozoiku",
           "• razlamljanje / grezanje (v času alpidskega gubanja)",
           "• nastali so tektonski jarki / tektonski čoki (grude) / kotline", "• zunanji procesi so jih uravnali / znižali",
           "• nastajanje naravnih bogastev / rud / energijskih virov", "• sedimenti morja Tetis"]),
        Q(EVR, 2, """V vsako osenčeno državo na sliki 3 vpišite eno črko trditve, ki najbolje opisuje značilnosti osenčene države.""",
          ["(1) Latvija: F", "(1) Bolgarija: C"],
          slika="Slika 3: nemi zemljevid Evrope z mejami držav; osenčeni sta Latvija in Bolgarija.",
          izbire=["Vrhovi najvišjega gorovja v državi so bili močno preoblikovani v času pleistocenske poledenitve.",
                  "Na površje države, ki je prekrito s sedimenti, je močno vplivala gorska poledenitev v pleistocenu.",
                  "Nižavje na severu države, ki je nastalo tudi s tektonskim ugrezanjem, je prekrito s kvartarnimi "
                  "nanosi.",
                  "Predkambrijske kamnine so razgaljene in segajo do površja.",
                  "V osrednjem delu države se razprostira mladonagubano gorovje, ki proti zahodu prehaja v Dinarsko "
                  "gorstvo.",
                  "Poleg morenskega gradiva se pojavljajo tudi morski in rečni nanosi."]),
        Q(EVR, 2, """Pojasnite nastanek tipa obale, ki je prikazan na sliki 4, in obkrožite območje v Evropi, za katero je ta tip obale značilen.

Pojasnitev: ______
OBMOČJE: severozahod Španije · obale Baltskega morja · zahod Francije""",
          ["(1) pojasnitev, ena od:",
           "• Morje je zalilo izlive (manjših) rek / spodnje dele rečnih dolin.",
           "• Zaradi dviga morske gladine / tektonskega ugrezanja je morje zalilo ustja (manjših) rek.",
           "• Ker je morje zalilo izlive / ustja (manjših) rek, so nastali prečni zalivi / riasi.",
           "(1) severozahod Španije"],
          dodatno="Za popolno pojasnitev 1 točka, za samo opis 0 točk.",
          slika="Slika 4: shema obale, kjer morje sega v več ozkih, razvejenih zalivov, v katere se izlivajo reke "
                "(potopljena rečna ustja)."),
        Q(EVR, 2, """Z opisom vzroka in posledice pojasnite naslednjo trditev.

Dogajanja v terciarju, ki so bila posledica notranjih preoblikovalnih procesov, so pomembno vplivala na gospodarski razvoj sredogorja v Evropi.""",
          ["(2) ena od:",
           "• Naravna bogastva so bila potisnjena proti površju / so bila lažje dostopna, zato se je začela zgodnja "
           "industrializacija / začel zgoden (hiter) razvoj industrije.",
           "• Prelamljanje je omogočilo lažjo dostopnost rud / premoga / energijskih virov / boljšo prometno "
           "prehodnost, zato se je zgodaj razvila industrija.",
           "• Zaradi orogeneze (alpidske) se je območje prelamljalo, zato so naravna bogastva postala dostopnejša. …"],
          dodatno="Za smiselno pojasnitev 2 točki, za samo opis 1 točka. V rešitvi mora biti jasno nakazan vpliv "
                  "tektonike na razvoj industrije."),
    ]),
    R("Evropa 2", [
        Q(EVR, 2, """Imenujte srednjeevropsko državo, kjer govorijo jezik, ki spada v ugrofinsko skupino jezikov, in obkrožite jezikovno skupino, v katero spada jezik, ki ga govorijo v državi, ki je na sliki 5 v nalogi 23 označena s črko B.

Ime države: ______
JEZIKOVNA SKUPINA: germanska · slovanska · romanska · keltska · baltska""",
          ["(1) Madžarska", "(1) slovanska"],
          slika="Slika 5 (pri nalogi 23): nemi zemljevid Srednje in Vzhodne Evrope z mejami držav; črka B je na "
                "Poljskem."),
        Q(EVR, 2, """Po priključitvi ukrajinskega polotoka Krim k Rusiji leta 2014 se je rusifikacija še okrepila. Opišite dve spremembi za prebivalstvo polotoka, ki sta posledici tega procesa.

1 ______
2 ______""",
          ["(2) dve od:",
           "• priseljevanje ruskega prebivalstva / večji delež ruskega prebivalstva / manjši delež Ukrajincev / "
           "odseljevanje Ukrajincev (neruskih narodov)",
           "• uporaba ruščine / prevlada ruskega jezika / manj ukrajinščine", "• manj pravic za Ukrajince / neruske narode",
           "• vodilna mesta zasedajo Rusi", "• prisotnost ruske vojske", "• prevlada ruske kulture",
           "• prevlada ruskih simbolov (zastav)", "• prevlada ruske zakonodaje", "• pogostejši konflikti",
           "• sprememba valute …"]),
        Q(EVR, 2, """Na sliki 5 na ozemlju Severne Makedonije vrišite X in opišite vzrok za zmanjšanje deleža večinskega prebivalstva na severozahodu države v zadnjih 50 letih.

Opis: ______""",
          ["(1) X je vrisan na ozemlju Severne Makedonije",
           "(1) ena od:", "• priseljevanje Albancev", "• naraščanje števila Albancev",
           "• višji naravni prirastek / večja rodnost pri Albancih",
           "• nižji naravni prirastek / manjša rodnost pri Makedoncih / večinskem prebivalstvu",
           "• odseljevanje večinskega prebivalstva / Makedoncev"]),
        Q(EVR, 2, """Dopolnite trditvi, ki se nanašata na severnoirsko vprašanje.

Potomce priseljenih Angležev in Škotov na Severnem Irskem zaradi privrženosti Veliki Britaniji imenujemo ______.
Prevladujoča krščanska veroizpoved med Irci na Severnem Irskem je ______, med Angleži pa ______.""",
          ["(2) unionisti; katoliška / rimokatoliška; protestantska (protestantizem) / anglikanska"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka."),
        Q(EVR, 2, "Slika 11 v barvni prilogi prikazuje spremembo števila prebivalcev v posameznih regijah na Iberskem "
                  "polotoku med letoma 2001 in 2011. Pojasnite vzrok za takšno gibanje prebivalstva.",
          ["(2) ena od:",
           "• Zaradi večje možnosti zaposlitve ob obali / ob Sredozemskem morju / v Madridu in okolici se "
           "prebivalstvo seli s podeželja / iz notranjosti na ta območja.",
           "• Zaradi slabih pogojev za kmetijstvo / sušne notranjosti se prebivalstvo odseljuje / se seli k obalam "
           "Sredozemskega morja / v Madrid (večja mesta).",
           "• Ker se v večjih mestih / ob obali Sredozemskega morja razvija masovni turizem (industrija / druge "
           "gospodarske dejavnosti), se prebivalstvo seli na ta območja / je na voljo več delovnih mest.",
           "• Zaradi centralizacije se v velikih mestih povečuje število prebivalcev, na obrobju / podeželju / v "
           "notranjosti / na periferiji pa se zmanjšuje.",
           "• Zaradi staranja prebivalstva / večje umrljivosti na podeželju se število prebivalstva tam zmanjšuje."],
          dodatno=POJ2,
          slika="Slika 11 (barvna priloga): zemljevid Iberskega polotoka po občinah z barvno lestvico od velikega upada "
                "do velike rasti števila prebivalcev. Rast je ob sredozemski obali, okoli Madrida, Barcelone in "
                "Lizbone ter na jugu; upad prevladuje v notranjosti in na severozahodu."),
    ]),
]

RAZ1 = {
    1: "Podnebni dejavniki so stalne danosti, ki oblikujejo podnebje (geografska širina, razporeditev kopnega in "
       "morja, relief, morski tokovi …); padavine in Sončevo sevanje so podnebni elementi oziroma vir energije, "
       "valovi pa niso dejavnik. Relief vpliva na temperaturo predvsem z nadmorsko višino: temperatura z višino "
       "pada za približno 0,6 °C na 100 m.",
    2: "Klimogram ima visoke temperature in zelo malo padavin (285 mm na leto), torej gre za subtropsko polsuho "
       "podnebje (Alice Springs v notranjosti Avstralije). Amplituda je razlika med najtoplejšim (okoli 28 °C) in "
       "najhladnejšim mesecem (okoli 12 °C), torej okoli 16 °C – enoto °C moraš napisati.",
    3: "Nad Južno Evropo je območje visokega zračnega tlaka, ki se razteza od Azorov: azorski anticiklon. Na karti "
       "pri Sloveniji odčitaš temperaturo 27 °C, zračni tlak nad 1020 hPa in jasno vreme brez padavin; dve vrednosti "
       "prineseta točko.",
    4: "Na ekvatorju prevladujejo konvekcijske padavine: močno segreto površje segreva zrak, ki se dviga, ohlaja in "
       "vodna para kondenzira v nevihtne oblake. Za 2 točki poveži vzrok (segrevanje, dviganje zraka) s "
       "posledico (ohlajanje, kondenzacija).",
    5: "Višje temperature pomenijo več izhlapevanja in pogostejše suše, zato bo treba več namakati; vegetacijska "
       "doba se bo podaljšala in toploljubne kulture bodo uspevale višje ali severneje; zgodnejše cvetenje poveča "
       "nevarnost pozebe. Vsakemu vplivu dodaj vzrok.",
    6: "Dekanska planota (C) je del starega Indijskega ščita s predkambrijskimi kamninami. Gangeško nižavje (B) je "
       "zasuto z najmlajšimi, kvartarnimi rečnimi nanosi. Japonsko otočje (A) je mlado in vulkansko, a kamnine niso "
       "tako mlade kot nanosi v nižavju.",
    7: "Atlas je mladonagubano gorovje, ki je nastalo v alpidski orogenezi, ko se je Afriška plošča približevala in "
       "podrivala pod Evrazijsko ploščo. Za opis zadošča trk oziroma približevanje plošč ali gubanje.",
    8: "Kuba leži na Severnoameriški plošči (ob meji s Karibsko), Argentina na Južnoameriški, zato NE. Indonezija leži "
       "ob stiku plošč in je zelo potresna, JAR je sredi Afriške plošče (DA). Na jugu Evrazijske plošče je pas od "
       "Sredozemlja do Himalaje s pogostimi potresi, sever je miren (DA).",
    9: "Jezersko višavje (vzhodna Afrika) je nastalo z razpiranjem in prelamljanjem ob Vzhodnoafriškem tektonskem "
       "jarku, zato ima jarke z jezeri in vulkane. Zmajeve gore (Drakensberg, jug Afrike) so stare in uravnane. "
       "Napiši razliko in jo pojasni z nastankom.",
    10: "Poletni monsun prinaša vlažen zrak iz Bengalskega zaliva. Ob hribovju Khasi in Himalaji se mora zrak "
        "dvigniti, se ohladi in vlaga kondenzira – nastanejo orografske padavine. Zato ima Cherrapunji rekordne "
        "količine dežja.",
    11: "Na severovzhodu ZDA ob Velikih jezerih je mlečni pas. Razvil se je zaradi bližine velikih mest z veliko "
        "prebivalci, ki potrebujejo vsakodnevno sveže mleko in mlečne izdelke (trg).",
    12: "Tržna živinoreja je v Afriki najbolj razvita v Južnoafriški republiki (velike farme govedi in ovac). "
        "Prevladuje pašna živinoreja na velikih pašnikih vèlda, ključ priznava tudi mlečno.",
    13: "A je pravilna (bogati Jugovzhod s São Paulom in revni Severovzhod). B je pravilna (krčenje amazonskega "
        "gozda za velike govedorejske farme). C je napačna, ker so Andi mlado gorovje, rudarstvo pa ostaja pomembno. "
        "D je napačna, ker je Kuba znana po sladkornem trsu in tobaku, ne po bombažu.",
    14: "Shenzhen je postal posebna gospodarska cona: z nižjimi davki, olajšavami in manj državnega nadzora je "
        "privabil tuja podjetja in kapital, poceni delovna sila pa je znižala stroške. Za 2 točki napiši ukrep "
        "in njegovo posledico za razvoj.",
    15: "Na jugovzhodu Avstralije (A) se je količina padavin zmanjšala. Pomanjkanje vode pomeni pogostejše suše, manj "
        "pridelka in več namakanja oziroma prehod na kulture, ki prenesejo sušo. Poveži spremembo padavin s "
        "posledico za kmetijstvo.",
    16: "Na zemljevidu so območja, ki se razlikujejo po starosti in načinu nastanka (stari ščit, kaledonska, "
        "hercinska in alpidska gorstva), zato je to karta tektonskih enot Evrope.",
    17: "Najstarejša gorovja so kaledonska (B: Škotska, zahodna Norveška); A je še starejši Baltski ščit, ki pa ni "
        "gorovje, ampak uravnana plošča. C so hercinska sredogorja Srednje Evrope: "
        "nastala so z gubanjem v paleozoiku, nato so jih zunanji procesi znižali, ob alpidski orogenezi pa so se "
        "razlomila v grude in jarke. Za vsako značilnost dobiš točko.",
    18: "Latvija je nizka, prekrita z morenami ledenega pokrova ter morskimi in rečnimi nanosi (F). V Bolgariji je na "
        "severu Donavsko nižavje, prekrito s kvartarnimi nanosi (C). Trditev E opisuje Slovenijo oziroma Hrvaško, "
        "D Finsko ali Švedsko, A in B pa alpske države.",
    19: "Na sliki je riaška obala: dvig morske gladine po ledeni dobi je zalil spodnje dele rečnih dolin in nastali so "
        "ozki prečni zalivi (riasi). Ime je dobila po Galiciji na severozahodu Španije.",
    20: "V terciarju je alpidska orogeneza sredogorja razlomila in dvignila; ob tem so se ležišča premoga in rud "
        "približala površju. Lahek dostop do surovin je omogočil zgodnjo industrializacijo (Porurje, Šlezija). V "
        "odgovoru mora biti jasna povezava tektonika → surovine → industrija.",
    21: "Madžarščina je ugrofinski jezik v Srednji Evropi. Na sliki 5 je B Poljska, poljščina pa spada med slovanske "
        "jezike.",
    22: "Rusifikacija pomeni širjenje ruskega jezika, kulture in prebivalstva. Na Krimu se je povečal delež Rusov, "
        "ruščina je prevladala, Ukrajinci in krimski Tatari imajo manj pravic, uvedene so ruska zakonodaja in "
        "valuta. Dve spremembi prineseta 2 točki.",
    23: "Na severozahodu Severne Makedonije živi veliko Albancev, ki imajo višjo rodnost kot Makedonci; poleg tega se "
        "Makedonci odseljujejo. Zato delež večinskega prebivalstva tam upada.",
    24: "Unionisti (lojalisti) želijo, da Severna Irska ostane del Združenega kraljestva. Irci so večinoma katoliki, "
        "potomci Angležev in Škotov pa protestanti (anglikanci, prezbiterijanci).",
    25: "Prebivalstvo narašča ob obalah, v Madridu in velikih mestih, kjer so delovna mesta v turizmu, industriji in "
        "storitvah; suha in kmetijska notranjost pa se prazni in stara. Pojasni vzrok selitve in njeno posledico.",
}

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 2: Obča geografija – Geografija Slovenije
# ---------------------------------------------------------------------------------------------------------------
POLA2 = [
    R("Obča", [
        Q(OBCA, 2, """Napišite pojem, s katerim imenujemo širjenje mest in mestnega načina življenja. Med naštetimi mestnimi funkcijami obkrožite mestotvorno funkcijo.

Pojem: ______
MESTOTVORNA FUNKCIJA: trgovina z živili · javni mestni promet · industrija · komunalne storitve""",
          ["(1) urbanizacija", "(1) industrija"]),
        Q(OBCA, 2, "Obkrožite črki pred trditvama, ki veljata za razložena naselja.",
          ["(1) A", "(1) C"],
          izbire=["Značilna so za slemena obpanonskih gričevij.", "Nastala so kot posledica suburbanizacije.",
                  "Nimajo povsem značilnega središča.", "Glavni vir dohodka prebivalstva je živinoreja.",
                  "Včasih jih imenujemo tudi dolge vasi."]),
        Q(OBCA, 2, """S pomočjo besedila in slike 5 v barvni prilogi opišite dva razmestitvena dejavnika, ki sta odločilno vplivala na gradnjo obrata na sliki.

»Nemško podjetje Carthago, d. o. o., z več kot 800 zaposlenimi spada med večje zasebne delodajalce v Sloveniji. Nenehni širitvi uspešnega obrata v Odrancih je sledil še en korak, gradnja novega obrata v Ormožu. V ospredju bo proizvodnja priljubljenega kombija malibu van, ki spada med pionirje med komfortnimi predelanimi kombiji.«
(Prirejeno po: www.prlekija-on.net/lokalno/30483/tako-nastaja-nova-tovarna-v-ormozu.html. Pridobljeno: 23. 8. 2023.)

1 ______
2 ______""",
          ["(2) dve od:", "• delovna sila / cenejša delovna sila",
           "• promet / transport / bližina avtoceste / bližina železnice / dobre prometne povezave",
           "• trg / bližina evropskega trga", "• (finančni) kapital", "• prostorske možnosti",
           "• politika države / lokalne skupnosti"],
          slika="Slika 5 (barvna priloga): letalski posnetek velike nove tovarniške hale v ravnini sredi njiv; ob njej "
                "potekata cesta in železniška proga, v ozadju je industrijska cona in jezero."),
        Q(OBCA, 2, """Opišite dve gospodarski posledici in okoljsko posledico (razen onesnaževanja) obratovanja tovarne v pokrajini, ki jo prikazuje slika 5 v barvni prilogi.

Gospodarski posledici: 1 ______ 2 ______
Okoljska posledica: ______""",
          ["(1) dve od:", "• manjša brezposelnost / nova delovna mesta",
           "• razvoj industrije in drugih gospodarskih dejavnosti",
           "• manj kmetijskih površin / uničenje kmetijskih površin / manj kmetijstva",
           "• večji dobiček za lokalno skupnost / večji dohodek / dotok kapitala / višji BDP",
           "• boljša / urejena infrastruktura", "• večja konkurenca na trgu delovne sile",
           "(1) ena od:", "• manj naravnega rastlinstva / manj zelenih površin / krčenje gozdov", "• gostejša pozidava",
           "• bolj gosto cestno omrežje", "• krčenje prostora za živalstvo",
           "• krčenje habitata (za rastlinstvo / živalstvo) / biodiverzitete"],
          dodatno="Za dve pravilni gospodarski posledici 1 točka."),
        Q(OBCA, 2, "Posledica suburbanizacije v primestnih naseljih je večje število prebivalcev. Pojasnite še eno "
                   "demografsko posledico suburbanizacije v teh naseljih.",
          ["(2) ena od:",
           "• Zaradi priseljevanja predvsem mlajšega prebivalstva je višji naravni prirastek / višja rodnost / nižja "
           "umrljivost / nižji delež starejšega prebivalstva.",
           "• Zaradi priseljevanja se spreminja starostna sestava prebivalstva / izobrazbena sestava prebivalstva / "
           "ekonomska ali zaposlitvena sestava prebivalstva.",
           "• Zaradi možnosti zaposlovanja v sekundarnem in terciarnem sektorju se manjša delež zaposlenih v "
           "kmetijstvu.",
           "• Prebivalstvo je še vedno zaposleno v mestu (čeprav se odseljuje na podeželje), zato je veliko dnevnih "
           "migrantov / značilna dnevna migracija."],
          dodatno=POJ2),
    ]),
    R("Slovenija 1", [
        Q(SLO, 2, """Imenujte rečni režim, ki je prikazan na sliki 1, in eno izmed velikih slovenskih pokrajinskih enot (makroregij), kjer teče reka s takim rečnim režimom.

Rečni režim: ______
Pokrajina: ______""",
          ["(1) ena od:", "• snežni", "• enostavni",
           "(1) ena od:", "• Obpanonske (Subpanonske) pokrajine / Obpanonska Slovenija", "• Predalpske pokrajine"],
          slika="Slika 1: stolpčni graf mesečnih pretokov reke (m³/s). Pretok narašča od januarja (okoli 150) do "
                "izrazitega viška maja in junija (okoli 550), nato upada do najnižjih vrednosti pozimi; vrh je en sam."),
        Q(SLO, 2, """Imenujte hidrografski pojem, s katerim označujemo spodaj našteta območja. Opišite pozitivno hidrografsko značilnost tovrstnih pokrajin.

Ljubljansko barje · Sečoveljske soline · mrtvice ob Muri · Cerkniško polje · pohorska barja
Ime: ______
Opis: ______""",
          ["(1) ena od:", "• mokrišče", "• močvirje",
           "(1) ena od:", "• uravnavanje rečnega pretoka", "• zadrževalniki vode / upočasnijo vodni odtok",
           "• zmanjšujejo hudourniški značaj", "• ohranjajo mokrotnost pokrajine", "• zmanjšujejo možnost poplav",
           "• zadržujejo vode v pokrajini", "• voda se prečiščuje / povečuje se samočistilna sposobnost vode",
           "• vir pitne vode"]),
        Q(SLO, 2, "Obkrožite črki pred pravilnima trditvama o vodovju Slovenije.",
          ["(1) A", "(1) C"],
          izbire=["Reke, ki imajo dežni rečni režim, imajo največ vode v jesensko-zimskem času, najmanj pa poleti.",
                  "Skalno vodo v Sloveniji najdemo izključno v Dinarskokraških pokrajinah.",
                  "Visokogorska jezera so rezultat delovanja ledenikov in korozije.",
                  "Slovenske reke pripadajo jadranskemu in črnomorskemu porečju."]),
        Q(SLO, 2, "Pojasnite stopnjo slanosti slovenskega morja.",
          ["(2) ena od:",
           "• Zaradi visokih temperatur / večjega izhlapevanja je slanost nadpovprečna (med 37 in 38 promilov).",
           "• Manjša količina padavin / majhen dotok rek povzroča visoko stopnjo slanosti (med 37 in 38 promilov).",
           "• Zaradi zaprtosti / slabe pretočnosti / šibkih morskih tokov / manjše izmenjave vode je morje bolj slano.",
           "• Zaradi plitvosti se poleti morje bolj segreje / je izhlapevanje morja večje in je zato bolj slano.",
           "• Slanost morja je višja, ker morski tok odnaša sladko vodo od izliva reke Pad proti jugu."],
          dodatno=POJ2),
        Q(SLO, 2, "Pojasnite, kako se bo najverjetneje preoblikoval del rečnega brega, ki je na sliki 6 v barvni "
                  "prilogi označen s črko A.",
          ["(2) ena od:",
           "• Ob naslednji visoki vodi / naslednjem večjem rečnem pretoku / vodostaju bo reka erodirala / odnesla ta "
           "del rečnega brega.",
           "• Ker je območje pred tem rečnim bregom močno erodirano, bo večji rečni pretok erodiral / odstranil tudi "
           "ta del.",
           "• Meander / okljuk se bo pomikal proti levi, zato bo na desni strani (notranjem delu) reke več naplavin / "
           "akumulacije / se bo ta del rečnega brega povečal."],
          dodatno=POJ2,
          slika="Slika 6 (barvna priloga): fotografija reke s prodnatim dnom v gozdnati dolini. Puščica A kaže na "
                "porasel breg na zunanji strani zavoja, pod katerim je reka že spodjedla in odnesla del brega "
                "(vidni so izruvani štori in golo prst)."),
    ]),
    R("Slovenija 2", [
        Q(SLO, 2, """Med naštetimi dejavniki obkrožite tistega, ki najbolj omejuje kmetijstvo v Sloveniji, in imenujte prevladujočo rabo tal (zemljiško kategorijo) v Sloveniji.

sušnost tal · podnebje · relief
Raba tal: ______""",
          ["(1) relief", "(1) gozd"]),
        Q(SLO, 2, """Kmetijstvo je pomembno za proizvodnjo hrane. S pomočjo slike 7 v barvni prilogi opišite še dve pozitivni družbenogeografski posledici kmetijstva v pokrajini.

1 ______
2 ______""",
          ["(2) dve od:",
           "• ohranjanje kulturne pokrajine / tradicionalne kmetijske pokrajine / urejene pokrajine",
           "• ohranjanje poseljenosti podeželja / prebivalstva na podeželju",
           "• ohranjanje doživljajske pestrosti pokrajine / tradicije",
           "• razvoj podeželskega turizma / dopolnilnih dejavnosti / predelovalnih obratov",
           "• ohranjanje oskrbnih in podpornih funkcij podeželja",
           "• ohranjanje delovnih mest / dohodek / zaposlitvene možnosti", "• ohranjanje prostorske identitete …"],
          slika="Slika 7 (barvna priloga): letalski posnetek kmetijske pokrajine v Obpanonski Sloveniji: gričevje z "
                "vinogradi, sadovnjaki in gozdom, v dolinah njive in travniki, razložene domačije po slemenih."),
        Q(SLO, 2, """Imenujte reliefno obliko na sliki 8 v barvni prilogi in obliko kmetijstva z vidika vloženega kapitala, ki prevladuje v pokrajini, kjer so take reliefne oblike zelo pogoste.

Reliefna oblika: ______
Oblika kmetijstva: ______""",
          ["(1) vrtača / kraška / delana vrtača", "(1) ekstenzivno (kmetijstvo)"],
          slika="Slika 8 (barvna priloga): fotografija okrogle skledaste kotanje v travnati kraški pokrajini, z "
                "drevesi v ozadju."),
        Q(SLO, 2, """Na sliki 9 v barvni prilogi so s črkami A, B in C označeni klimogrami treh slovenskih krajev. Ob vsaki črki klimograma v preglednici navedite najbolj primerno zemljiško kategorijo (rabo tal), tako da uporabite vse tri zemljiške kategorije in pri vsakem klimogramu napišete le eno kategorijo. Izbirajte med: vinogradi, travniki in pašniki, oljčniki.

Črka klimograma | Zemljiška kategorija (raba tal)
A | ______
B | ______
C | ______""",
          ["(2) A: oljčniki; B: travniki in pašniki; C: vinogradi"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve ali eno 1 točka.",
          slika="Slika 9 (barvna priloga): trije klimogrami za obdobje 1981–2010. A: 13,2 °C in 968 mm, mile zime "
                "(januar okoli 5 °C), vroča poletja (okoli 23 °C), največ padavin jeseni. B: 6,4 °C in 2275 mm, "
                "januar okoli −3 °C, julij okoli 15 °C, zelo veliko padavin, največ jeseni. C: 10,5 °C in 893 mm, "
                "januar okoli 0 °C, julij okoli 21 °C, največ padavin poleti."),
        Q(SLO, 2, """Pojasnite dve družbenogeografski oviri za razvoj slovenskega kmetijstva v primerjavi s kmetijsko najbolj razvitimi državami Evropske unije.

1 ______
2 ______""",
          ["(2) dve od:",
           "• Zaradi manjše modernizacije so donosi manjši.",
           "• Zaradi večje posestne razdrobljenosti so stroški pridelave večji / je onemogočena intenzivna pridelava.",
           "• Zaradi majhnih posesti so donosi majhni / je nizek hektarski donos / stroški pridelave večji.",
           "• Neustrezna prevzemna politika povzroča večji osip mladih kmetov.",
           "• Manjša vlaganja v kmetijstvo / modernizacijo povzročajo slabši ekonomski razvoj / vplivajo na nizko "
           "stopnjo specializacije kmetijstva.",
           "• Velik delež Nature 2000 onemogoča intenzivno pridelavo.",
           "• Zaradi staranja kmečkega prebivalstva / upadanja deleža kmečkega prebivalstva je razvoj počasnejši "
           "(slabši).",
           "• Slaba izobrazbena sestava kmečkega prebivalstva zavira razvoj.",
           "• Zaradi manjših donosov / slabšega ekonomskega položaja kmetov se opušča kmetovanje."],
          dodatno="Za dve popolni pojasnitvi 2 točki, za eno pojasnitev ali dva opisa 1 točka."),
    ]),
    R("Slovenija – pokrajine 1", [
        Q(POK, 2, """Imenujte pokrajino, ki je na sliki 10 v barvni prilogi označena s črko B, in kraško turistično zanimivost, ki je označena s številko 1.

Pokrajina: ______
Turistična zanimivost: ______""",
          ["(1) Krimsko višavje / Krimsko hribovje / Krim z Menišijo", "(1) Postojnska jama"],
          slika="Slika 10 (barvna priloga): reliefni zemljevid Notranjske od Vrhnike in Logatca na severu do "
                "Cerknice in Pivke na jugu. A je v podolju pri Cerknici (Cerkniško polje), B na višavju severovzhodno "
                "od tod (proti Borovnici in Krimu), številka 1 je pri Postojni."),
        Q(POK, 1, "Obkrožite črko pred rešitvijo, s katero se pravilno dokonča poved.\n\nDolomit je",
          ["(1) D"],
          izbire=["jezerska usedlina.", "rečna usedlina.", "ledeniška usedlina.", "morska usedlina."]),
        Q(POK, 1, """Sliki 2 in 3 prikazujeta geološko zgradbo dveh Dinarskokraških pokrajin, ki sta na sliki 10 v barvni prilogi označeni s črkama A in B. Napišite številko slike, ki prikazuje geološko zgradbo pokrajine, ki je na sliki 10 v barvni prilogi označena s črko A.

Številka slike: ______""",
          ["(1) 3"],
          slika="Sliki 2 in 3: stolpčna grafa deležev kamnin v pokrajini. Na sliki 2 prevladuje dolomit (okoli 60 %), "
                "apnenca je okoli 30 %. Na sliki 3 prevladuje apnenec (okoli 45 %), dolomita je okoli 35 %, nekaj je "
                "tudi gline in melja (okoli 15 %)."),
        Q(POK, 2, """Opišite tri različne naravnogeografske vzroke za gostejšo poselitev kraških polj v primerjavi z drugimi deli Dinarskokraških pokrajin.

1 ______
2 ______
3 ______""",
          ["(2) tri od:", "• nižji relief / nižja nadmorska višina", "• uravnan / raven / manj razgiban relief",
           "• voda na površju / lažja dostopnost do vode",
           "• rodovitna prst / debelejša prst / prst, primerna za poljedelstvo / obdelovanje"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka."),
        Q(POK, 2, "Primerjajte pokrajini, ki sta na sliki 10 v barvni prilogi označeni s črkama A in B, in pojasnite, "
                  "zakaj so v pokrajini, označeni s črko A, izmerjene nižje absolutne temperature.",
          ["(2) ena od:",
           "• Zaradi zaprte lege zaradi podolja / zaradi kraških polj / mrazišč je pogost temperaturni obrat / "
           "pogosta temperaturna inverzija.",
           "• Na območje z nižjo nadmorsko višino se pozimi steka mrzel / hladen zrak, zato prihaja do "
           "temperaturnega obrata."],
          dodatno=POJ2),
        Q(POK, 2, "Pojasnite razliko v prometni vlogi med podoljem, ki poteka čez Ribniško in Kočevsko polje, ter "
                  "Postojnskimi vrati.",
          ["(2) ena od:",
           "• Postojnska vrata so prometno pomembnejša, saj so najnižji naravni prehod iz Padske nižine v Panonsko "
           "kotlino / iz Srednje Evrope (ostalega dela) v Sredozemlje / čez Dinarsko gorstvo / Alpsko-dinarsko "
           "pregrado.",
           "• Postojnska vrata so del 5. evropskega prometnega koridorja / so del evropskega cestnega omrežja, zato "
           "je veliko tranzitnega prometa.",
           "• Skozi Postojnska vrata poteka krak slovenskega cestnega in železniškega križa, zato so prometno "
           "pomembnejša.",
           "• Prek Postojnskih vrat poteka avtocesta (boljša prometnica), zato je prometa več. …"],
          dodatno="Za popolno pojasnitev 2 točki, za samo opis 1 točka. Upoštevajo se tudi rešitve, ki smiselno "
                  "pojasnjujejo manj pomembno prometno vlogo podolja, ki poteka čez Ribniško in Kočevsko polje."),
    ]),
    R("Slovenija – pokrajine 2", [
        Q(POK, 2, """K vsaki pokrajini napišite tisto mesto, ki leži v njej. Izbirajte med: Celje, Mežica, Bovec, Idrija.

Pohorsko Podravje: ______
Zahodno predalpsko hribovje: ______""",
          ["(1) Mežica", "(1) Idrija"]),
        Q(POK, 2, """K vsaki trditvi napišite B, če velja za Ljubljansko barje, D, če velja za Dobrave, in K, če velja za Kamniško-Bistriško polje.

______ V rabi tal prevladujejo travniki, pojavlja se tudi nekaj njivskih površin s koruzo.
______ Več kot polovico valovite pokrajine prekrivajo gozdovi, na mlajših terasah pa so njivske površine.
______ Na rahlo nagnjenem prodnatem vršaju je največji delež njivskih površin v Ljubljanski kotlini.""",
          ["(2) B; D; K"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve ali eno 1 točka. Vrstni red je pomemben."),
        Q(POK, 2, """Imenujte gospodarsko panogo sekundarnega sektorja, ki je poleg rudarstva podlaga za nastanek in razvoj naselja na sliki 11 v barvni prilogi. Opišite nastanek jezer, ki so vidna na isti sliki.

Gospodarska panoga: ______
Opis: ______""",
          ["(1) ena od:", "• industrija", "• energetika",
           "(1) ena od:", "• ugrezninska jezera", "• jezera, nastala z ugrezanjem površja",
           "• umetno / antropogeno jezero", "• rudniško jezero"],
          slika="Slika 11 (barvna priloga): pogled na mesto z bloki in hišami v dolini; v ozadju je termoelektrarna z "
                "visokim dimnikom in jezera, za njimi gore (Velenje s Šaleško dolino)."),
        Q(POK, 2, """Slika 4 prikazuje energetski objekt v Vzhodnem predalpskem hribovju. Opišite vzrok za gradnjo visokega dimnika na tem objektu in vzrok za zaprtje objekta v 21. stoletju.

Vzrok za gradnjo: ______
Vzrok za zaprtje: ______""",
          ["(1) vzrok za gradnjo, ena od:", "• onesnaževanje zraka v ozki dolini",
           "• razpršitev izpustov na širše območje", "• velika koncentracija onesnaževal v zraku", "• hribovit relief",
           "• dvig izpustov nad plast inverzije / temperaturnega obrata …",
           "(1) vzrok za zaprtje, ena od:", "• pomanjkanje energenta / premoga", "• zaprtje premogovnika",
           "• neekonomičnost izkopa premoga", "• energetsko prestrukturiranje", "• nedonosnost poslovanja",
           "• referendum"],
          slika="Slika 4: črno-bela fotografija termoelektrarne v ozki, strmi gozdnati dolini ob reki, z izjemno "
                "visokim dimnikom (Termoelektrarna Trbovlje)."),
        Q(POK, 2, "Pojasnite vzrok, ki omejuje prostorsko širitev Ljubljane proti jugu.",
          ["(2) ena od:",
           "• Ljubljansko barje na jugu zaradi pogostih poplav onemogoča širitev mesta / pozidavo.",
           "• Nestabilna podlaga Ljubljanskega barja na jugu onemogoča širitev mesta / pozidavo.",
           "• Zavarovano območje / Krajinski park prepoveduje gradnjo na jugu.",
           "• Gradnja na barjanskih tleh je dražja, zato je manj investicij."],
          dodatno=POJ2),
    ]),
]

RAZ2 = {
    1: "Širjenje mest in mestnega načina življenja je urbanizacija. Mestotvorne funkcije oskrbujejo tudi prebivalce "
       "zunaj mesta in mestu prinašajo dohodek (industrija); trgovina z živili, mestni promet in komunalne storitve "
       "pa služijo predvsem prebivalcem mesta samega.",
    2: "Razložena naselja imajo domačije raztresene posamič po slemenih (npr. v Slovenskih goricah, Halozah) in nimajo "
       "pravega središča. Dolge vasi so obcestna naselja, suburbanizacija in živinoreja pa razloženih naselij ne "
       "opredeljujeta.",
    3: "Tovarna stoji ob avtocesti in železnici (promet, dostop do evropskega trga), na ravnem zemljišču z dovolj "
       "prostora, v kraju s cenejšo delovno silo, vložek pa je tuji kapital. Dva dejavnika prineseta 2 točki.",
    4: "Gospodarske posledice so npr. nova delovna mesta, manj brezposelnosti, večji dohodek občine in boljša "
       "infrastruktura, pa tudi izguba kmetijskih zemljišč. Okoljska posledica (ne onesnaževanje) je npr. pozidava "
       "in izguba habitatov.",
    5: "V primestna naselja se večinoma priseljujejo mlade družine, zato se zviša rodnost in zniža delež starih; "
       "spremeni se izobrazbena in zaposlitvena sestava, veliko ljudi se vsak dan vozi na delo v mesto. Pojasni "
       "vzrok (priseljevanje) in posledico.",
    6: "Graf ima en sam izrazit višek pozno spomladi (maj–junij), ko se tali sneg, zato je to snežni (enostavni) "
       "režim. Tak režim ima npr. Drava ali Mura, ki tečeta skozi Obpanonske pokrajine, pritoki pa tudi skozi "
       "Predalpske.",
    7: "Barja, soline, mrtvice in presihajoča polja so mokrišča: območja, kjer je zemlja stalno ali občasno pod vodo. "
       "Delujejo kot goba – zadržujejo vodo, upočasnijo odtok in zmanjšajo poplave, vodo pa tudi prečistijo.",
    8: "A je pravilna: dežni režim ima viške jeseni in pozimi ter nizko vodo poleti. C je pravilna: visokogorska "
       "jezera so v kotanjah, ki sta jih izdolbla ledenik in korozija. Skalna voda je tudi v Alpah (B je napačna). "
       "D je napačna, ker slovenske reke pripadajo jadranskemu in črnomorskemu povodju; porečje je območje ene "
       "reke s pritoki.",
    9: "Slovensko morje je del Jadrana in Sredozemlja: zaradi visokih temperatur je izhlapevanje veliko, dotok sladke "
       "vode pa majhen, zato je slanost okoli 37–38 ‰, več kot povprečje oceanov (35 ‰). Pojasni vzrok in "
       "posledico.",
    10: "Breg A je na zunanji strani zavoja, kjer je tok najhitrejši; reka ga že spodjeda. Ob naslednji visoki vodi "
        "bo reka odnesla tudi ta del brega, okljuk se bo pomaknil navzven, na notranji strani pa bo odlagala prod.",
    11: "Kmetijstvo v Sloveniji najbolj omejuje relief (strma pobočja, malo ravnin). Gozd prekriva več kot polovico "
        "Slovenije in je prevladujoča raba tal.",
    12: "Kmetijstvo ohranja obdelano kulturno pokrajino in poseljenost podeželja, daje delovna mesta in omogoča "
        "dopolnilne dejavnosti, npr. turizem na kmetiji. Dve posledici prineseta 2 točki.",
    13: "Okrogla kotanja na krasu je vrtača. Kraški svet ima tanko prst, malo površinske vode in razgiban relief, "
        "zato prevladuje ekstenzivno kmetijstvo (pašniki, travniki) z malo vloženega kapitala.",
    14: "A ima mile zime in vroča poletja (sredozemski vpliv, Primorje): oljčniki. B je hladen in zelo namočen kraj "
        "(alpski svet): travniki in pašniki. C ima topla poletja in malo padavin (Obpanonski svet): vinogradi.",
    15: "V primerjavi z najrazvitejšimi državami EU ima Slovenija majhne in razdrobljene kmetije, starejše in manj "
        "izobražene kmete ter manj vlaganj v modernizacijo, zato so stroški višji in donosi manjši. Vsaka ovira "
        "naj ima tudi posledico.",
    16: "B je Krimsko višavje z Menišijo severovzhodno od Cerknice. Številka 1 je pri Postojni: Postojnska jama.",
    17: "Dolomit je karbonatna kamnina, ki je nastala z usedanjem v morju (iz apnenčevega blata, obogatenega z "
        "magnezijem).",
    18: "Pokrajina A je ob Cerkniškem polju (Notranjsko podolje), kjer prevladuje apnenec in so na dnu polj tudi "
        "nanosi gline in melja – to kaže slika 3. Na Krimskem višavju (B) prevladuje dolomit (slika 2).",
    19: "Kraška polja so ravna in nižja od okolice, na njihovem dnu je debelejša, rodovitna prst in vsaj občasno voda "
        "na površju. Zato so primernejša za kmetijstvo in poselitev kot razgibani kraški planoti.",
    20: "Pokrajina A je zaprto podolje s kraškimi polji. V jasnih zimskih nočeh se hladen zrak steka v kotanje in "
        "nastane temperaturni obrat (mrazišče), zato so tam izmerjene nižje temperature kot na višjem višavju B.",
    21: "Postojnska vrata so najnižji prehod čez dinarsko pregrado med Sredozemljem in Srednjo Evropo, zato po njih "
        "poteka avtocesta in železnica (5. koridor) z veliko tranzita. Podolje čez Ribniško in Kočevsko polje je "
        "slepo, vodi v redko poseljeno Kočevsko in ima le lokalen pomen.",
    22: "Mežica (rudnik svinca in cinka) je v Pohorskem Podravju (Mežiška dolina). Idrija (rudnik živega srebra) je v "
        "Zahodnem predalpskem hribovju.",
    23: "Ljubljansko barje je vlažno in poplavno, zato prevladujejo travniki (B). Dobrave so valovite, gozdnate "
        "terase (D). Kamniško-Bistriško polje je prodnat vršaj z največ njivami v kotlini (K).",
    24: "Na sliki je Velenje: poleg rudarstva (lignit) je mesto zraslo z energetiko in industrijo (termoelektrarna "
        "Šoštanj, Gorenje). Jezera so ugreznine – površje se je posedlo nad izkopanim premogom in zalila ga je voda.",
    25: "Termoelektrarna Trbovlje stoji v ozki dolini, kjer se pogosto pojavlja temperaturni obrat; 360-metrski "
        "dimnik dvigne izpuste nad plast inverzije in jih razprši. Zaprli so jo, ko so zaprli zasavske premogovnike "
        "in je bila proizvodnja nedonosna.",
    26: "Južno od Ljubljane je Ljubljansko barje: poplavna, mehka in nestabilna tla, kjer je gradnja draga, poleg tega "
        "je barje zavarovano kot krajinski park. Zato se mesto širi drugam. Poveži lastnost barja s posledico za "
        "širitev.",
}
