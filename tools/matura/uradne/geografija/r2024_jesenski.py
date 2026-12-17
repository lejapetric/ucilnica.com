# Geografija, jesenski rok 2024, 1. izpitni dan (M242-501-1-1, M242-501-1-2, navodila M242-501-1-3)
LETO = 2024
ROK = "jesenski"
DATUM = "28. avgust 2024"
RIC = {
    "pola1": "https://www.ric.si/mma/M242-501-1-1.pdf/2025040611044808/?m=1743930288",
    "pola2": "https://www.ric.si/mma/M242-501-1-2.pdf/2025040611044736/?m=1743930287",
    "ocenjevanje": "https://www.ric.si/mma/M242-501-1-3.pdf/2025040611044462/?m=1743930284",
}

POJ2 = "Za popolno pojasnitev 2 točki, za samo opis 1 točka."
POJ1 = "Za popolno pojasnitev 1 točka, za samo opis 0 točk."

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 1: Obča geografija – Regionalna geografija sveta in Evrope
# ---------------------------------------------------------------------------------------------------------------
POLA1 = [
    R("Obča", [
        Q(OBCA, 2, """Imenujte zunanji preoblikovalni proces na delu reke, ki je na sliki 1 označen s črko A, in imenujte reliefno obliko, ki bo zaradi tega procesa zelo verjetno nastala v prihodnosti.

Preoblikovalni proces: ______
Reliefna oblika: ______""",
          ["(1) ena od: rečna erozija / bočna erozija / erozija",
           "(1) ena od: mrtvica / mrtvi meander / okljuk / rokav / rečni otok"],
          slika="Slika 1: letalski posnetek reke z močno zavitimi meandri v ravnini; puščica A kaže na ozek vrat med "
                "dvema zavojema, kjer se okljuka skoraj stikata."),
        Q(OBCA, 2, """Na črto pred vsako reliefno obliko napišite črko tistega preoblikovalnega procesa, ki je odločilno vplival na nastanek reliefne oblike.

A akumulacija · B erozija · C tektonika
______ vadi
______ laguna
______ vršaj
______ kraško polje""",
          ["(2) vadi: B; laguna: A; vršaj: A; kraško polje: B / C / B, C"],
          dodatno="Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka."),
        Q(OBCA, 2, """Pred vsako trditvijo o krnicah napišite DA, če je pravilna, in NE, če je napačna.

______ Krnice so običajno na začetku fjorda.
______ So območja kopičenja ledu pleistocenske kontinentalne poledenitve.
______ Zanje je značilna široka kotanja pod vrhovi gora, v kateri je lahko jezero.
______ Zaradi močnega preperevanja se jezera v njih zasipavajo.""",
          ["(2) NE; NE; DA; DA"],
          dodatno="Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka."),
        Q(OBCA, 2, "Pojasnite nastanek kraške reliefne oblike, prikazane na sliki 2.",
          ["(2) ena od:",
           "• Zaradi odlaganja / izločanja kalcijevega karbonata / raztopljenih karbonatov na rastlinah se izoblikujejo "
           "(lehnjakovi) pragovi / kaskade / slapovi / brzice.",
           "• Zaradi izločanja lehnjaka / kalcijevega karbonata se oblikujejo pragovi / kaskade / slapovi / brzice."],
          dodatno=POJ2,
          slika="Slika 2: fotografija reke, ki teče čez več nizkih stopnic (lehnjakovih pragov) in pri tem tvori "
                "kaskade (Krka pri Žužemberku)."),
        Q(OBCA, 2, "Pojasnite možnost uporabe obnovljivih virov energije v pokrajini, prikazani na sliki 7 v barvni "
                   "prilogi.",
          ["(2) ena od:",
           "• Na območjih z visokim plimovanjem je mogoče izkoriščati razliko med plimo in oseko / nastajajo plimske "
           "elektrarne.",
           "• Kjer so stalni visoki valovi, lahko nastanejo elektrarne, ki izkoriščajo moč morskih valov.",
           "• Ob obali pogosteje pihajo vetrovi, zato je možna postavitev vetrnic / možno izkoriščanje vetrne energije."],
          dodatno=POJ2,
          slika="Slika 7 (barvna priloga): skalnat rt nad razburkanim oceanom z valovi, ki butajo ob čeri."),
    ]),
    R("Svet 1", [
        Q(SVET, 2, """K vsakemu opisu polarnega območja napišite črko S, če velja za Arktiko, in črko J, če velja za Antarktiko.

______ Na polu in v njegovi bližini prevladuje morski led.
______ Ima največje zaloge ledu na Zemlji.
______ Vpliva na pojav ledenih gora v severnem Atlantiku.""",
          ["(2) S; J; S"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka."),
        Q(SVET, 2, """Med naravnimi jezeri obkrožite tisto jezero, ki leži v Afriki, in opišite njegov nastanek.

Ohridsko jezero · Kaspijsko jezero · Tanganjiško jezero · Bodensko jezero
Opis: ______""",
          ["(1) Tanganjiško jezero",
           "(1) ena od:", "• jezero je tektonskega nastanka / je nastalo s tektoniko", "• vglobljeno jezero",
           "• jezero je nastalo zaradi ugrezanja / prelamljanja površja", "• razmikanje litosferskih plošč",
           "• odmikanje vzhodnega dela Afrike"]),
        Q(SVET, 2, """Reki Sir Darja in Amu Darja so tamkajšnje oblasti po letu 1960 čezmerno izkoriščale za namakanje površin, zlasti za pridelavo bombaža, kar je vodilo v okoljsko katastrofo nekoč četrtega največjega jezera na svetu. S pomočjo slike 8 v barvni prilogi imenujte to jezero in napišite znak X pred trditvi, ki pravilno opisujeta značilnosti te katastrofe.

Ime jezera: ______
______ Površina jezera se je močno skrčila, voda je postala manj slana.
______ Površina jezera se je močno skrčila, voda je postala bolj slana.
______ Ostanke pesticidov iz osušenega jezerskega dna so vetrovi raznesli daleč v okolico, kar onesnažuje okolje.
______ Podnebne spremembe prinašajo večjo količino padavin v porečju obeh rek, kar je ublažilo okoljsko katastrofo.""",
          ["(1) Aralsko jezero",
           "(1) X pri drugi trditvi (voda je postala bolj slana) in X pri tretji trditvi (ostanki pesticidov)"],
          dodatno="Za dve pravilni rešitvi 1 točka, za eno 0 točk.",
          slika="Slika 8 (barvna priloga): zemljevid Srednje Azije (Kazahstan, Uzbekistan, Turkmenistan, Kirgizistan, "
                "Tadžikistan) z mesti in rekama Sir Darja in Amu Darja, ki tečeta proti jezeru na meji med "
                "Kazahstanom in Uzbekistanom."),
        Q(SVET, 2, """S pomočjo slike 9 v barvni prilogi pojasnite razliko v slanosti med zahodnim in vzhodnim delom Sredozemskega morja in razliko v slanosti med zahodno in vzhodno obalo severnega dela Jadranskega morja.

Pojasnitev (Sredozemsko morje): ______
Pojasnitev (Jadransko morje): ______""",
          ["(1) Sredozemsko morje, ena od:",
           "• Zaradi dotoka manj slane vode iz Atlantika je voda v zahodnem Sredozemlju manj slana.",
           "• Zaradi večje oddaljenosti vzhodnega Sredozemlja od Gibraltarja (tam v Sredozemsko morje pritekajo "
           "največje količine manj slane vode) je voda v vzhodnem Sredozemlju bolj slana.",
           "• Hladnejša voda v zahodnem Sredozemlju manj izhlapeva, zato je tam nižja slanost kot v vzhodnem "
           "Sredozemlju.",
           "• Skozi Gibraltar se voda bolj meša kot skozi Sueški prekop.",
           "• Zaradi višjih temperatur / večjega izhlapevanja v vzhodnem delu Sredozemlja je tam slanost večja. …",
           "(1) Jadransko morje, ena od:",
           "• Zahodna obala severnega Jadrana dobiva velike količine sladke vode iz alpskih rek / Pada, zato je voda "
           "tam manj slana.",
           "• Z izlivi večjih rek (Pada) iz severne Italije v ta del Jadrana se zmanjša slanost zahodne obale "
           "severnega dela Jadranskega morja v primerjavi z vzhodnim delom.",
           "• Sladko vodo iz severnega dela Jadranskega morja morski tok odnaša proti jugu vzdolž italijanske obale, "
           "zato je voda tam manj slana. …"],
          dodatno="Upoštevamo tudi smiselne obrnjene rešitve. Za dve popolni pojasnitvi 2 točki, za dva opisa ali "
                  "eno pojasnitev 1 točka.",
          slika="Slika 9 (barvna priloga): zemljevid slanosti površinske vode Sredozemskega morja v promilih. Ob "
                "Gibraltarju in v zahodnem delu je slanost nižja (okoli 36–37 ‰, modro-zeleno), proti vzhodu "
                "narašča do okoli 39 ‰ (rdeče); ob zahodni obali severnega Jadrana je slanost nižja kot ob vzhodni."),
        Q(SVET, 2, """Pojasnite gospodarsko posledico izgradnje elektrarne Jez treh sotesk na Modri reki in opišite demografsko posledico te izgradnje.

Pojasnitev: ______
Opis: ______""",
          ["(1) pojasnitev, ena od:",
           "• Večja proizvodnja elektrike omogoča večjo / hitrejšo gospodarsko rast.",
           "• Domača proizvodnja elektrike pomeni nižjo ceno / večjo energetsko neodvisnost.",
           "• Velik energetski obrat v notranjosti Kitajske omogoča rast novih gospodarskih središč v notranjosti. …",
           "(1) opis, ena od:", "• selitev prebivalstva", "• ljudje so zapustili svoj dom",
           "• manjši delež zaposlenih v primarnem sektorju", "• večji delež zaposlenih v sekundarnem / terciarnem sektorju"],
          dodatno=POJ1),
    ]),
    R("Svet 2", [
        Q(SVET, 2, """Slika 3 prikazuje deleže v svetovni proizvodnji nafte po državah v letu 2020. Imenujte državo Jugozahodne Azije, ki je označena s črko A. Opišite vzrok za manjši izvoz nafte iz Rusije v države EU po drugi polovici leta 2022.

Država Jugozahodne Azije (A): ______
Opis: ______""",
          ["(1) Saudova Arabija / Savdska Arabija",
           "(1) opis, ena od:", "• vojna v Ukrajini", "• gospodarska blokada / embargo",
           "• ekonomske / gospodarske sankcije", "• prepoved uvoza", "• spor z Zahodom / EU"],
          slika="Slika 3: tortni diagram deležev v svetovni proizvodnji nafte 2020: ZDA 16 %, A 13 %, Rusija 12 %, "
                "Kanada 5 %, Iran 5 %, Irak 5 %, ZAE 4 %, Kitajska 4 %, Kuvajt 3 % in druge."),
        Q(SVET, 2, """Slika 4 prikazuje število zaposlenih in število maquilador v Mehiki. Opišite eno prednost teh obratov za tuje vlagatelje in eno negativno posledico za gospodarski razvoj Mehike.

Opis (prednost): ______
Opis (negativna posledica): ______""",
          ["(1) prednosti, ena od:", "• cenejša delovna sila", "• cenejša zemljišča", "• davčne olajšave",
           "• ni carinskih dajatev", "• nižji okoljski standardi", "• manj stroga delovna zakonodaja",
           "• nižji stroški", "• večji dobiček",
           "(1) negativne posledice, ena od:", "• neenakomeren gospodarski / regionalni razvoj države",
           "• počasnejši razvoj osrednjega / južnega dela države", "• odtekanje kapitala v tujino / v prestolnico",
           "• lastniki industrijskih obratov so tujci", "• ni povezovanja z drugimi domačimi gospodarskimi panogami",
           "• manj plačana delovna sila"],
          slika="Slika 4: zemljevid Mehike s številom zaposlenih v maquiladorah po zveznih državah in krogi za število "
                "obratov. Največ jih je v zveznih državah ob meji z ZDA na severu."),
        Q(SVET, 2, """V desnem stolpcu so s črkami označene trditve o gospodarskih značilnostih nekaterih držav. Pred vsako državo v levem stolpcu napišite črko ustrezne trditve.

______ Kuba
______ Avstralija
______ Indija

A Rudarstvo prinaša več kot polovico vrednosti vsega izvoza, industrija pa je usmerjena na domači trg.
B Na severu države so s pomočjo tujega kapitala začeli graditi hidroelektrarne ter odpirati rudnike železove rude, mangana in boksita.
C Po letu 1990 je država doživela gospodarsko krizo zaradi padca izvoza sladkorja.
D H gospodarski rasti po letu 2000 je močno pripomogla informacijsko-komunikacijska tehnologija.""",
          ["(2) Kuba: C; Avstralija: A; Indija: D"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve ali eno 1 točka."),
        Q(SVET, 2, "V času širjenja covida-19 so države sprejele številne ukrepe za zajezitev pandemije. Pojasnite vpliv "
                   "teh ukrepov na proizvodnjo nafte.",
          ["(2) ena od:",
           "• Zaradi ukrepov / karantene se je ustavila / zmanjšala industrijska proizvodnja / promet / gospodarske "
           "dejavnosti, kar je povzročilo manjše povpraševanje po nafti.",
           "• Zaradi manjšega povpraševanja po nafti / manjše industrijske proizvodnje so cene nafte padale.",
           "• Države proizvajalke nafte so morale zmanjšati proizvodnjo zaradi manjšega povpraševanja.",
           "• Zaradi popolnega zaprtja (lockdowna) se je zmanjšala potreba po nafti / energiji."],
          dodatno=POJ2),
        Q(SVET, 2, """S pomočjo besedila napišite pojem, s katerim označujemo novejšo obliko gospodarske odvisnosti manj razvitih afriških držav od bolj razvitih držav, in pojasnite vlogo afriških držav v kitajski politiki »pohoda v svet«.

»21 let Foruma kitajsko-afriškega sodelovanja
Kitajska je svojo politiko »pohoda v svet« začela na prehodu tisočletja in Afrika je v tem pohodu odigrala ključno vlogo. V zadnjih dveh desetletjih je Kitajska v trgovinski izmenjavi z Afriko prehitela Evropo in ZDA ter jo povečala za dvajsetkrat. Tako je v zadnjih 12 letih Kitajska največja afriška trgovinska partnerica in več kot polovica afriških držav je odvisna od trgovine s Kitajsko. Prav tako je Kitajska v tem obdobju financirala vsak peti infrastrukturni projekt in gradila vsakega tretjega v Afriki.«

Pojem: ______
Pojasnitev: ______""",
          ["(1) neokolonializem",
           "(1) pojasnitev, ena od:",
           "• Zaradi hitrega razvoja gospodarstva / industrije Kitajska potrebuje surovine / energijske vire / rude, "
           "ki jih imajo afriške države.",
           "• Kitajska za svoje hitro razvijajoče se gospodarstvo / industrijo nima dovolj lastnih surovin / "
           "energijskih virov / rud, zato jih uvaža iz afriških držav.",
           "• Ker večina afriških držav nima razvite lastne industrije, uvažajo različne izdelke iz Kitajske.",
           "• Kitajska za svoje industrijske izdelke potrebuje afriški trg.",
           "• Kitajska ponuja afriškim državam ugodna posojila / nižje cene za velike gradbene projekte.",
           "• Zaradi naraščajoče potrebe po hrani v Afriki kupujejo zemljišča za pridelovanje kulturnih rastlin."],
          dodatno=POJ1),
    ]),
    R("Evropa 1", [
        Q(EVR, 2, """Imenujte skupino naravnega rastlinstva, ki je prikazana na sliki 10 v barvni prilogi, in obkrožite državo, na območju katere te skupine rastlinstva ne najdemo.

Skupina naravnega rastlinstva: ______
Islandija · Norveška · Danska · Rusija""",
          ["(1) ena od: tundrsko rastlinstvo / rastje / tundra", "(1) Danska"],
          slika="Slika 10 (barvna priloga): fotografija ravne, kamnite pokrajine brez dreves, porasle z nizkim "
                "mahom, lišaji in pritlikavim grmičevjem."),
        Q(EVR, 2, "Obkrožite črki pred pravilnima trditvama.",
          ["(1) B", "(1) C"],
          izbire=["V sredozemskem podnebju je zaradi vlažnih zim prevladujoča skupina naravnega rastlinstva "
                  "listopadni gozd.",
                  "Stepsko rastlinstvo v Evropi raste v južnem delu Vzhodne Evrope.",
                  "Julijska izoterma 10 °C je v Severni Evropi meja rasti gozda.",
                  "Najbolj izkrčena skupina naravnega rastlinstva v Evropi je stepsko rastlinstvo."]),
        Q(EVR, 2, """Opišite naravni in družbeni vzrok za pogoste gozdne požare poleti v Južni Evropi.

Naravni vzrok: ______
Družbeni vzrok: ______""",
          ["(1) naravni vzrok, ena od:", "• poletna suša / manjša količina padavin", "• suho rastlinstvo",
           "• samovžig", "• udari strel / nevihte s strelami", "• visoke temperature", "• podnebne spremembe",
           "(1) družbeni vzrok, ena od:", "• povečan obisk turistov", "• nepazljivost turistov",
           "• namerni požigi", "• neposredno kurjenje v naravi"]),
        Q(EVR, 2, """Imenujte skupino naravnega rastlinstva, ki prevladuje na območju, ki je na sliki 11 v barvni prilogi označeno s črko A. Opišite dve lastnosti prsti, na kateri raste ta skupina naravnega rastlinstva.

Skupina naravnega rastlinstva: ______
Opis: 1 ______ 2 ______""",
          ["(1) iglasti gozd / tajga / borealni gozd",
           "(1) dve od:", "• izprana prst / debel horizont E / eluvialni horizont", "• vlažna prst", "• plitva prst",
           "• siva barva", "• malo organskih snovi / mineralov", "• slabo preperela organska snov / iglice",
           "• kisla prst / nizek pH", "• slabo rodovitna prst / neprimerna za poljedelstvo"],
          dodatno="Za dve pravilni rešitvi pri opisu 1 točka.",
          slika="Slika 11 (barvna priloga): zemljevid rastlinskih pasov v Vzhodni Evropi in Rusiji: tundra na severu, "
                "nato širok temnozelen pas, mešani gozd, gozdna stepa in stepa na jugu. Črka A je v temnozelenem pasu "
                "severovzhodno od Moskve."),
        Q(EVR, 2, "Vzročno-posledično pojasnite vpliv naravnega rastlinstva na lastnost prsti, katere profil je "
                  "prikazan na sliki 5.",
          ["(2) ena od:",
           "• Iz odmrlega travniškega (stepskega) rastlinstva / visokotravne stepe nastane veliko humusa / debel "
           "humusni (humozni) horizont / debel A-horizont.",
           "• Zaradi odmrlega travniškega rastlinstva je prst črne (temnejše) barve / rodovitna / primerna za "
           "kmetijstvo."],
          dodatno=POJ2,
          slika="Slika 5: profil prsti do globine 120 cm z zelo debelim temnim A-horizontom (do okoli 80 cm), pod "
                "katerim je C-horizont s kamni (černozjom)."),
    ]),
    R("Evropa 2", [
        Q(EVR, 1, "Obkrožite črko pred ustreznim naslovom za sliko 12 v barvni prilogi.",
          ["(1) A"],
          izbire=["Prihodi tujih turistov v države Evropske unije leta 2014.",
                  "Prihodi tujih turistov v turistično najbolj razvite države Evrope leta 2014.",
                  "Prihodi tujih turistov v evropske države z dobro razvitim zimskim turizmom leta 2014."],
          slika="Slika 12 (barvna priloga): zemljevid držav Evropske unije, obarvanih po številu prihodov tujih "
                "turistov na prebivalca (od 0,4 ali manj do 2,0 ali več), s krogi za število prihodov v milijonih. "
                "Države zunaj EU (npr. Norveška, Švica) so brez podatka. Največ prihodov na prebivalca imajo Ciper, "
                "Hrvaška, Avstrija in Malta, največje kroge pa Francija, Španija in Italija."),
        Q(EVR, 3, """S pomočjo slike 12 v barvni prilogi imenujte državo Srednje Evrope, ki jo je obiskalo najmanj tujih turistov. Opišite družbenogeografska vzroka za prihod tujih turistov v državo Južne Evrope, ki ima takoj za Ciprom najvišje število prihodov tujih turistov na prebivalca.

Država Srednje Evrope: ______
Opis vzrokov za državo Južne Evrope: 1 ______ 2 ______""",
          ["(1) Slovaška",
           "(2) dve od:", "• raznovrstnost turistične ponudbe", "• veliko kulturnozgodovinskih znamenitosti",
           "• veliko vlaganje v razvoj turizma", "• dobra turistična / prometna infrastruktura",
           "• masovni turizem / množični turizem", "• konkurenčne cene",
           "• razmah letalskega prometa / čarterski poleti"]),
        Q(EVR, 2, """V vsako osenčeno državo na sliki 6 vpišite samo eno črko trditve, ki pravilno opisuje turistične značilnosti posamezne države.""",
          ["(1) Italija: F", "(1) Avstrija: C"],
          slika="Slika 6: nemi zemljevid Evrope z dvema osenčenima državama: Avstrijo in Italijo.",
          izbire=["Turizem je s svojimi velikimi potrebami na vzhodu države pripeljal do velikih konfliktov pri "
                  "oskrbi z vodo.",
                  "Pravi masovni turizem se je začel razvijati šele po letu 2000, z višjo življenjsko ravnijo v "
                  "industrializiranih državah.",
                  "S številnimi vlaganji in subvencijami za razvoj turizma se je v zahodnem delu države močno povečal "
                  "turistični obisk.",
                  "Največ turističnih območij je na severu države in so omejena samo na zimsko sezono.",
                  "Največ turističnih tokov je usmerjenih na sredozemsko obalo in turistično privlačne otoke.",
                  "Zaradi prijetnega podnebja, morja, Alp in jezer ter kulturno-zgodovinskih spomenikov je med "
                  "turistično najprivlačnejšimi državami."]),
        Q(EVR, 2, "Gorski prelazi imajo pomembno vlogo pri razvoju prometa v Alpah. Pojasnite vpliv tehnološkega "
                  "razvoja pri gradnji prometne infrastrukture na pomen gorskih prelazov v Alpah.",
          ["(2) ena od:",
           "• Pomen gorskih prelazov upada, ker je cenejša / hitrejša gradnja predorov.",
           "• Razvita tehnologija omogoča lažjo / cenejšo gradnjo predorov / viaduktov / mostov, zato pomen prelazov "
           "upada."],
          dodatno=POJ2),
        Q(EVR, 2, "Pojasnite en primer, kako si Evropska unija prizadeva zmanjšati škodljiv vpliv prometa na okolje.",
          ["(2) ena od:",
           "• S prepovedjo proizvodnje vozil z dizelskim motorjem / motorjem z notranjim izgorevanjem bi zmanjšali "
           "izpuste CO₂ v ozračje / bi omejili porabo fosilnih goriv.",
           "• S povečanjem železniškega prometa / preusmeritvijo prometa na železnico bi se zmanjšali izpusti "
           "toplogrednih plinov.",
           "• Z večjo uporabo lokalno pridelane hrane bi se zmanjšala intenzivnost prometa.",
           "• S prepovedjo / omejitvijo prometa v mestnih središčih / spodbujanjem javnega prometa bi se zmanjšali "
           "izpusti.",
           "• S subvencijami za vozila na električni pogon bi se zmanjšala prodaja vozil na fosilna goriva. …"],
          dodatno=POJ2),
    ]),
]

RAZ1 = {
    1: "Na zunanji strani zavoja reka spodjeda breg (bočna erozija), zato se okljuka približujeta. Ko reka ob visoki "
       "vodi prebije ozki vrat (A), stari zavoj odreže – nastane mrtvica (mrtvi rokav).",
    2: "Vadi so suhe doline v puščavi, ki jih je izdolbla voda (erozija). Laguna in vršaj nastaneta z odlaganjem "
       "(akumulacija): laguno loči od morja peščena sipina, vršaj pa nasuje hudournik. Kraško polje je nastalo s "
       "tektoniko in korozijo, zato ključ priznava B in C.",
    3: "Krnice so v visokogorju na začetku ledeniških dolin, ne fjordov (NE), in so nastale v gorski, ne kontinentalni "
       "poledenitvi (NE). So široke kotanje pod vrhovi, kjer je lahko jezero (DA), ki ga zasipava grušč s pobočij "
       "(DA).",
    4: "Na sliki so lehnjakovi pragovi s slapovi. Reka nosi raztopljen kalcijev karbonat, ki se na mahu in rastlinah ob "
       "brzicah izloča kot lehnjak; pragovi rastejo in zajezijo vodo v kaskade. Poveži izločanje karbonata z "
       "obliko.",
    5: "Ob skalnati oceanski obali so stalni veliki valovi, močna plima in pogost veter. To omogoča elektrarne na "
       "valovanje, plimske elektrarne in vetrnice. Pojasni naravno danost in vrsto rabe.",
    6: "Na severnem tečaju je zamrznjeno Severno ledeno morje (S). Antarktika je celina z debelim ledenim pokrovom in "
       "ima največ ledu na Zemlji (J). Ledene gore v severnem Atlantiku se odlamljajo z ledenikov Grenlandije (S).",
    7: "Tanganjiško jezero je v Vzhodnoafriškem tektonskem jarku, kjer se Afriška plošča razpira; zato je globoko "
       "tektonsko jezero.",
    8: "Aralsko jezero se je zaradi odvzema vode za namakanje močno skrčilo, preostala voda je postala bolj slana. "
       "Veter raznaša sol in ostanke pesticidov z izsušenega dna. Za točko morata biti označeni obe pravilni trditvi.",
    9: "V zahodno Sredozemlje skozi Gibraltar priteka manj slana atlantska voda, na vzhodu pa je topleje in je "
       "izhlapevanje večje, zato je voda bolj slana. V severnem Jadranu prinaša Pad veliko sladke vode, ki jo tok "
       "nese ob italijanski obali proti jugu, zato je zahodna obala manj slana.",
    10: "Jez treh sotesk je največja hidroelektrarna na svetu: daje veliko poceni elektrike za industrijo in razvoj "
        "notranjosti Kitajske. Za jezero so morali preseliti več kot milijon ljudi.",
    11: "Za ZDA ima drugi največji delež Saudova Arabija (A). Po ruskem napadu na Ukrajino je EU uvedla sankcije in "
        "embargo na rusko nafto, zato je izvoz v EU upadel.",
    12: "Maquiladore so tovarne tujih podjetij ob meji z ZDA. Vlagateljem prinašajo poceni delovno silo, davčne in "
        "carinske olajšave ter mile predpise. Za Mehiko je slabo, da dobiček odteka v tujino, razvoj je osredotočen "
        "na sever, plače pa so nizke.",
    13: "Kuba je po razpadu Sovjetske zveze izgubila kupca sladkorja (C). V Avstraliji rudarstvo ustvari več kot "
        "polovico izvoza (A). Indija je zrasla z informacijsko tehnologijo (D). Trditev B opisuje Brazilijo.",
    14: "Med zaprtjem so se ustavili promet in industrija, zato je povpraševanje po nafti padlo, cene so strmoglavile "
        "in proizvajalke so morale zmanjšati črpanje. Pojasni ukrep, povpraševanje in posledico za proizvodnjo.",
    15: "Gospodarska odvisnost nekdanjih kolonij od razvitih držav brez neposredne oblasti je neokolonializem. "
        "Kitajska potrebuje afriške surovine in trg za svoje izdelke, Afriki pa ponuja posojila in gradnjo "
        "infrastrukture.",
    16: "Na sliki je tundra: nizek mah, lišaji in grmičevje brez dreves. Je na Islandiji, na severu Norveške in "
        "Rusije, Danska pa je nima.",
    17: "B: stepe so v južni Ukrajini in Rusiji. C: severno od julijske izoterme 10 °C je prehladno za gozd. A je "
        "napačna (v Sredozemlju prevladuje zimzeleno rastlinstvo), D je napačna (najbolj izkrčen je listnati gozd).",
    18: "Naravni vzroki so vroča in suha poletja, izsušeno rastlinje in strele. Družbeni so turisti, ki neprevidno "
        "kurijo, in namerni požigi.",
    19: "A je v pasu tajge (iglasti gozd). Rastejo na podzolih: kisle, izprane, vlažne, slabo rodovitne prsti s slabo "
        "razkrojenimi iglicami. Dve lastnosti prineseta točko.",
    20: "Debel temen A-horizont kaže černozjom. V stepi trave vsako leto odmrejo in se razkrojijo v humus, ki se "
        "zaradi malo padavin ne izpira – zato je prst temna in zelo rodovitna.",
    21: "Na zemljevidu so obarvane le države EU, druge evropske države so brez podatka, zato gre za prihode tujih "
        "turistov v države EU.",
    22: "Najmanj prihodov v Srednji Evropi ima Slovaška. Takoj za Ciprom je Hrvaška: veliko turistov privabljajo "
        "kulturna dediščina in raznolika ponudba, dobra infrastruktura (avtoceste, letališča), čarterski poleti in "
        "ugodne cene. Dva vzroka prineseta 2 točki.",
    23: "Italija ima morje, Alpe, jezera in veliko kulturnih spomenikov (F). Avstrija je z vlaganji močno razvila "
        "turizem v zahodnem delu (Tirolska, Salzburško) (C).",
    24: "Nekoč so prelazi določali poti čez Alpe. Danes sodobna tehnologija omogoča dolge predore (Gotthard, Brenner) "
        "in viadukte, zato promet poteka pod gorami in pomen prelazov upada.",
    25: "EU zmanjšuje vpliv prometa npr. s prepovedjo prodaje novih avtomobilov na fosilna goriva po letu 2035, s "
        "spodbujanjem železniškega in javnega prometa ter subvencijami za električna vozila. Pojasni ukrep in "
        "njegov učinek.",
}

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 2: Obča geografija – Geografija Slovenije
# ---------------------------------------------------------------------------------------------------------------
POLA2 = [
    R("Obča", [
        Q(OBCA, 2, """K vsakemu od obeh pojmov na levi pripišite le po eno črko ustreznega opisa na desni.

______ deagrarizacija
______ depopulacija

A Selitev prebivalstva v tujino.
B Zapuščanje območij, ki jih je zajela urbanizacija.
C Širjenje mestnega načina življenja.
D Preslojevanje kmečkega prebivalstva.
E Zmanjševanje števila prebivalcev na nekem območju.
F Uveljavljanje kmečkega načina življenja.""",
          ["(1) deagrarizacija: D", "(1) depopulacija: E"]),
        Q(OBCA, 2, """Slika 1 prikazuje rast svetovnega prebivalstva po letu 1800 in projekcijo rasti do leta 2100 po celinah. Napišite črko, s katero je na grafu označena rast prebivalstva v Evropi. Opišite vzrok za demografsko eksplozijo v svetu po letu 1950.

Rast prebivalstva v Evropi je označena s črko ______.
Opis: ______""",
          ["(1) E",
           "(1) opis, ena od:", "• napredek v zdravstvu / medicini", "• upad umrljivosti / mortalitete",
           "• višji naravni prirastek", "• boljši pogoji za življenje"],
          slika="Slika 1: ploskovni graf rasti svetovnega prebivalstva po celinah 1800–2100 (do okoli 10 milijard). "
                "Pas A (Afrika) se po letu 2000 močno razširi, B (Azija) je največji, C, D in E so tanjši pasovi na "
                "dnu; E se po letu 2000 ne veča več; vrh je Avstralija z Oceanijo."),
        Q(OBCA, 4, """S pomočjo slike 10 v barvni prilogi, ki prikazuje migracijski saldo po državah sveta med letoma 2017 in 2021, rešite naslednje naloge:

Imenujte vrsto migracij glede na prevladujoč vzrok na sliki prikazanih selitev. ______
Imenujte sektor dejavnosti, v katerem se zaposluje najmanj priseljencev. ______
Pojasnite spremembo stopnje umrljivosti v državah priseljevanja. ______""",
          ["(1) ekonomske / gospodarske (migracije / selitve)", "(1) primarni (sektor)",
           "(2) ena od:",
           "• Umrljivost se zmanjša, ker se priseljuje predvsem mlajše prebivalstvo / zaradi izboljšanih zdravstvenih "
           "razmer.",
           "• Ker je višja rodnost, se umrljivost zmanjša."],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 2 točki, za samo opis 1 točka.",
          slika="Slika 10 (barvna priloga): zemljevid sveta z migracijskim saldom 2017–2021 (pozitiven v modrih, "
                "negativen v rdečih odtenkih). Pozitiven je v ZDA, Kanadi, Avstraliji, zahodni Evropi in zalivskih "
                "državah, negativen v številnih državah Afrike, Latinske Amerike in Azije."),
        Q(OBCA, 2, """Starostna piramida na sliki 2 prikazuje značilnosti prebivalstva ene izmed držav. V krajšem sestavku opišite značilnosti te države. V opisu morate smiselno uporabiti naslednje pojme: naravni prirastek, pričakovana življenjska doba, razvitost zdravstva, teorija demografskega prehoda.""",
          ["(2) Primera rešitve:",
           "• Kljub visokemu naravnemu prirastku je v državi zaradi slabše razvitega zdravstva pričakovana življenjska "
           "doba pod svetovnim povprečjem / nižja. To državo po teoriji demografskega prehoda uvrščamo v 2. fazo.",
           "• Naravni prirastek v državi je nad svetovnim povprečjem, pričakovana življenjska doba pa pod svetovnim "
           "povprečjem. Največ k temu prispeva slabo razvito zdravstvo. Zaradi visokega deleža mladega prebivalstva "
           "državo uvrščamo v 2. fazo po teoriji demografskega prehoda. …"],
          dodatno="Za smiselno uporabljene štiri pojme 2 točki, za tri ali dva 1 točka.",
          slika="Slika 2: starostna piramida v obliki širokega trikotnika: najmlajši razred (0–4 leta) ima okoli 8 % na "
                "spol, vsak višji razred manj; nad 65 let je prebivalcev zelo malo."),
    ]),
    R("Slovenija 1", [
        Q(SLO, 2, """Imenujte veter v Vipavski dolini, ki pogosto vpliva na nagnjenost dreves, kot jo prikazuje slika 3. V okvir na levi strani slike 3 vpišite ustrezno stran neba. Izbirajte med: jugozahod, severovzhod, severozahod, jugovzhod.

Veter: ______""",
          ["(1) severovzhod / SV (v okvirju)", "(1) burja"],
          slika="Slika 3: fotografija bora na kamnitem pobočju, ki je zaradi vetra močno nagnjen in skoraj polegel v "
                "desno; prazen okvir je na levi strani slike, od koder piha veter."),
        Q(SLO, 2, """Pred vsako trditev o padavinah v Sloveniji napišite DA, če je pravilna, in NE, če je napačna.

______ Najnižja letna količina padavin je v Obpanonskih pokrajinah in znaša med 500 in 600 mm.
______ V Sloveniji so prisotne orografske, ciklonske in konvekcijske padavine.
______ S kontinentalnostjo je povezana večja količina padavin poleti.
______ V severozahodni Sloveniji je največ padavin zaradi ciklonov.""",
          ["(2) NE; DA; DA; NE"],
          dodatno="Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka."),
        Q(SLO, 2, """S pomočjo slike 11 v barvni prilogi opišite značilnosti dveh podnebnih elementov na območju Slovenije.

1 ______
2 ______""",
          ["(2) dve od:", "• suho / brez padavin", "• nizka stopnja vlage / nizka relativna vlažnost",
           "• jasno / sončno / pretežno jasno / delno oblačno", "• nizke temperature",
           "• visok zračni tlak / zračni tlak med 1015 in 1020 mb / hPa", "• veter piha proti morju / burja"],
          slika="Slika 11 (barvna priloga): satelitska vremenska karta Evrope 23. 2. 2023 z izobarami in frontami. Nad "
                "srednjo Evropo in Slovenijo je območje visokega zračnega tlaka (okoli 1015–1020 hPa) brez oblakov, "
                "nad severnim Atlantikom in Skandinavijo pa so cikloni s frontami."),
        Q(SLO, 2, "Pojasnite vpliv zimskega vremena na proizvodnjo energije iz obnovljivih virov v najbolj poseljenih "
                  "delih Slovenije.",
          ["(2) ena od:",
           "• Zaradi manjše prevetrenosti se pozimi v kotlinah / dolinah / ravninah pojavlja temperaturni obrat z "
           "manjšim sončnim obsevanjem, zato je izkoristek sončnih panelov / vetrnic slabši.",
           "• S pogostim temperaturnim obratom pozimi se zmanjšuje učinkovitost delovanja vetrnic / sončnih panelov.",
           "• V Obsredozemskih pokrajinah je več burje, zato je tam smiselno postaviti vetrnice.",
           "• Zaradi večjega števila sončnih dni v Obsredozemskih pokrajinah je tam smiselna postavitev sončnih "
           "panelov.",
           "• Zaradi padavin v obliki snega / manj padavin je manjši pretok rek / manjši hidroenergetski potencial."],
          dodatno=POJ2),
        Q(SLO, 2, """Napišite črko območja iz slike 12 v barvni prilogi, kjer je bila izmerjena najvišja absolutna temperatura v Sloveniji, in pojasnite vzrok za ta temperaturni rekord.

Črka: ______
Pojasnitev: ______""",
          ["(1) B",
           "(1) Zaradi večje kontinentalnosti / oddaljenosti od morja / notranjosti / manjšega vpliva morja se "
           "območja na vzhodu / na območju B poleti bolj segrejejo."],
          dodatno=POJ1,
          slika="Slika 12 (barvna priloga): barvni reliefni zemljevid Slovenije s tremi puščicami: A na obali pri "
                "Kopru, B v Spodnjem Posavju na jugovzhodu (Cerklje ob Krki), C v Julijskih Alpah na severozahodu."),
    ]),
    R("Slovenija 2", [
        Q(SLO, 2, """Imenujte zemljiški kategoriji (rabi tal) v Sloveniji, ki sta na sliki 4 označeni s črkama A in B. Izbirajte med naslednjimi: gozd, travniki in pašniki, sadovnjaki, močvirja, njive.

A: ______
B: ______""",
          ["(1) A: travniki in pašniki", "(1) B: njive / njiva"],
          slika="Slika 4: črtni graf površine kmetijskih zemljišč v uporabi 1991–2020 (ha): skupaj okoli 500 000 ha, "
                "A okoli 300 000 ha, B okoli 180 000 ha, trajni nasadi okoli 30 000 ha."),
        Q(SLO, 2, """K vsaki trditvi o slovenskem kmetijstvu napišite DA, če je pravilna, in NE, če je napačna.

______ Največji delež njiv je namenjen pridelavi pšenice.
______ Slovenija spada med evropske države z najvišjo specializacijo v kmetijstvu.
______ Ena izmed težav ekološkega kmetijstva so nekonkurenčne cene.""",
          ["(2) NE; NE; DA"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka."),
        Q(SLO, 2, """Opišite dve spremembi v videzu slovenskega podeželja, na kateri vpliva povprečna starost lastnikov kmetij.

1 ______
2 ______""",
          ["(2) dve od:", "• neobdelana / opuščena kmetijska zemljišča", "• zaraščanje (kmetijskih zemljišč)",
           "• ozelenjevanje", "• ogozdovanje", "• praznjenje podeželskih naselij / zapuščanje vasi",
           "• opuščanje kulturne pokrajine", "• slabo vzdrževana infrastruktura",
           "• sprememba biotske raznovrstnosti …"]),
        Q(SLO, 2, "Slika 13 v barvni prilogi prikazuje spremembe v rabi tal v delu Vipavske doline med letoma 1975 in "
                  "2012. Pojasnite eno od teh sprememb.",
          ["(2) ena od:",
           "• Z regulacijo potoka (Hubelj) so preprečili poplave / pridobili več uporabnih površin.",
           "• Zaradi odstranjevanja osuševalnih jarkov se je povečal delež njiv / zmanjšal delež travnikov / ni več "
           "žive meje / ni več gozda.",
           "• Zaradi melioracij / izboljšav / komasacij / združevanja parcel je večji delež njiv / so nekatera območja "
           "zasadili z vinogradi.",
           "• Zaradi pozidave je manj obdelovalnih površin.",
           "• Za izboljšanje prometne povezanosti so zgradili avtocesto."],
          dodatno=POJ2,
          slika="Slika 13 (barvna priloga): dva zemljevida rabe tal Ajdovskega polja. Leta 1975 prevladujejo travniki, "
                "razdeljeni z mrežo jarkov, ob vijugastem potoku je gozd, njiv je malo. Leta 2012 je potok reguliran, "
                "jarkov ni več, prevladujejo velike pravokotne njive, nekaj je vinogradov in pozidanih površin."),
        Q(SLO, 2, """S pomočjo slike 5 imenujte obpanonsko gričevje, kjer je največ kmetijskih gospodarstev. Pojasnite družbenogeografski vzrok za število kmetijskih gospodarstev v statistični regiji, ki je označena s črko A.

Ime pokrajine: ______
Pojasnitev: ______""",
          ["(1) ena od: Slovenske gorice / Haloze / Dravinjske gorice",
           "(1) pojasnitev, ena od:",
           "• Število kmetijskih gospodarstev je manjše, ker je večina prebivalcev zaposlenih v sekundarnem sektorju / "
           "v industriji.",
           "• Zaradi izkoriščanja rjavega premoga je bilo največ zaposlenih v rudarstvu, zato je število kmetijskih "
           "gospodarstev manjše.",
           "• Zaradi možnosti zaposlitve v drugih panogah je manj zaposlenih v kmetijstvu.",
           "• Ker je najmanjša statistična regija, je tudi najmanjše število kmetij / kmetijskih gospodarstev."],
          dodatno=POJ1,
          slika="Slika 5: zemljevid statističnih regij Slovenije po številu kmetijskih gospodarstev v štirih razredih. "
                "Največ jih ima Podravska regija (najtemnejša), regija A (Zasavska, v osrednjem delu) je med "
                "najsvetlejšimi."),
    ]),
    R("Slovenija – pokrajine 1", [
        Q(POK, 2, """Dopolnite sestavek tako, da na vsako črto vpišete ustrezno geološko dobo.

Obsredozemske pokrajine sestavljajo kraške in flišne pokrajine. Kamnina, ki prevladuje v kraških pokrajinah, je večinoma nastajala v ______, medtem ko so kamnine, ki sestavljajo flišne pokrajine, nastajale v ______.""",
          ["(2) mezozoiku / kredi; kenozoiku / terciarju / eocenu"],
          dodatno="Vrstni red je pomemben."),
        Q(POK, 2, """Na sliki 6 so s črkami A, B, C, D in E označene pokrajine Obsredozemske Slovenije. Imenujte pokrajine, ki so označene s črkami B, C in E.

B: ______
C: ______
E: ______""",
          ["(2) B: Kras (s Podgrajskim podoljem); C: Brkini (z dolino Notranjske reke); E: Vipavska dolina (in Goriško "
           "polje)"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka.",
          slika="Slika 6: shematski zemljevid Obsredozemske Slovenije, razdeljen na pokrajine: A na severu (Goriška "
                "brda), E pod njo (Vipavska dolina), B v sredini (Kras), C na jugovzhodu (Brkini) in D na jugozahodu "
                "pri Kopru (Koprsko primorje)."),
        Q(POK, 2, """Med označenimi pokrajinami na sliki 6 v nalogi 16 napišite črko tiste pokrajine, kjer ni površinskih voda, in črko tiste, ki so jo leta 1986 povezali s cesto prek Italije in tako precej skrajšali pot do glavnega zaposlitvenega središča.

Črka pokrajine brez površinskih voda: ______
Črka pokrajine, ki so jo leta 1986 povezali s cesto prek Italije: ______""",
          ["(1) B", "(1) A"]),
        Q(POK, 2, """Razvrstite tri največje slovenske manjšine s priznanim statusom manjšine v sosednjih državah od najbolj do najmanj številčne. Opišite spremembo odnosa Italije do slovenske manjšine od 90. let prejšnjega stoletja naprej.

1: ______
2: ______
3: ______
Opis: ______""",
          ["(1) 1: v Italiji; 2: v Avstriji; 3: na Madžarskem",
           "(1) ena od:", "• odnos se je izboljšal", "• Italija je bolj naklonjena slovenski manjšini",
           "• razmere za Slovence so se izboljšale", "• italijanska politika je bolj strpna / razumevajoča",
           "• sprejetje zakona o zaščiti slovenske manjšine", "• ureditev manjšinske zakonodaje"],
          dodatno="Vrstni red je pomemben. Za tri pravilne rešitve pri razvrstitvi 1 točka."),
        Q(POK, 2, "Pojasnite družbenogeografski razlog, zakaj slovensko obalo imenujemo »slovensko okno v svet«.",
          ["(2) ena od:",
           "• Gradnja Luke Koper je omogočila stik z mednarodnimi trgi.",
           "• Ustanovitev marine (pristanišča) Izola / Portorož je omogočila rast pomorskega turističnega prometa.",
           "• Ustanovitev ladjarske družbe / Splošne plovbe je omogočila razvoj pomorskega prometa / je Slovenijo "
           "postavila na zemljevid ladjarskih držav.",
           "• Ustanovitev Srednje pomorske šole / Fakultete za pomorstvo in promet je omogočila pridobitev ustreznih "
           "pomorskih poklicev.",
           "• Gradnja ladjedelnice je omogočila proizvodnjo in popravilo ladij, s čimer se je krepil pomorski promet."],
          dodatno=POJ2),
    ]),
    R("Slovenija – pokrajine 2", [
        Q(POK, 2, """Imenujte vrh, ki je na sliki 14 v barvni prilogi označen s črko A, in kraj, ki je označen s črko B.

Vrh (A): ______ Kraj (B): ______""",
          ["(1) A: Stol", "(1) B: Bovec"],
          slika="Slika 14 (barvna priloga): reliefni zemljevid Alpskih pokrajin; A je vrh v zahodnih Karavankah nad "
                "Žirovnico, B je kraj v Zgornjem Posočju na zahodu."),
        Q(POK, 2, """Pred vsako trditev napišite J, če velja za Julijske Alpe, K, če velja za Karavanke, in O, če velja za obe pokrajini.

______ V pokrajini ni visokogorskih jezer.
______ Severna pobočja so bolj strma od južnih.
______ Najpogostejša oblika naselja so samotne kmetije.
______ Nekatere reke v pokrajini so del jadranskega povodja.""",
          ["(2) K; O; K; J"],
          dodatno="Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka."),
        Q(POK, 2, """Slike 7, 8 in 9 prikazujejo kamninsko zgradbo Julijskih Alp, Kamniško-Savinjskih Alp in vzhodnih Karavank. Napišite številko slike, ki prikazuje kamninsko zgradbo vzhodnih Karavank, in geološko obdobje, v katerem je nastajala prevladujoča kamnina, ki gradi Alpske pokrajine v Sloveniji.

Številka slike: ______
Geološko obdobje: ______""",
          ["(1) slika 7", "(1) ena od: mezozoik / trias"],
          slika="Slike 7–9: stolpčni grafi deležev kamnin. Na sliki 7 je kamnin več vrst: apnenec, dolomit, starejše "
                "predornine s tufi, glinovec in meljevec, globočnine in metamorfne kamnine. Na sliki 8 prevladuje "
                "apnenec (okoli 70 %). Na sliki 9 prevladuje apnenec, sledijo mlajše predornine s tufi in dolomit."),
        Q(POK, 2, """Pojasnite vzrok za spremembo v številu glav živine na bohinjskih planinskih pašnikih, ki je prikazana v tabeli, in opišite spremembo v rabi tal na tem območju.

Leto | 1900 | 1910 | 1921 | 1960 | 1981 | 1991 | 2000 | 2010
Število glav živine | 3609 | 3066 | 3387 | 2942 | 2175 | 1793 | 800 | 781

Pojasnitev: ______
Opis: ______""",
          ["(1) ena od:",
           "• Zaradi industrializacije / deagrarizacije / odseljevanja mladega prebivalstva primanjkuje delovne sile v "
           "kmetijstvu / se je število glav živine zmanjšalo.",
           "• Manjša produktivnost planšarstva v primerjavi z intenzivno živinorejo povzroči zmanjšanje števila živali.",
           "• Zaradi nacionalizacije planin / pašnikov se planšarstvo opušča / se zmanjša število glav živine. …",
           "(1) ena od:", "• večji delež gozda / ogozdovanje", "• manjši delež pašnikov"],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk."),
        Q(POK, 2, """S pomočjo besedila pojasnite vpliv Triglavskega narodnega parka na spreminjanje števila prebivalcev v naseljih znotraj parka v prihodnosti.

»Znotraj meja Triglavskega narodnega parka je v letu 2010 živelo 2444 ljudi v 33 naseljih. V celoti je znotraj parka 21 naselij (87 % prebivalcev TNP), preostalih 12 naselij leži v parku zgolj z delom svoje površine. Največje naselje, ki je v celoti znotraj Triglavskega narodnega parka, je bila Stara Fužina s 576 prebivalci. Najmanjši naselji, gledano v celoti, znotraj parka, v katerih je stalna naselitev, pa sta bili Strmec na Predelu in Radovna z zgolj desetimi prebivalci.«""",
          ["(2) ena od:",
           "• Število prebivalcev se bo zmanjšalo, saj so zaradi TNP otežene številne gospodarske dejavnosti / "
           "industrija / gradnja infrastrukture / gradnja stavb.",
           "• Število prebivalcev se bo povečalo zaradi privlačnosti bivanja v naravnem okolju / elitne lokacije / "
           "obnavljanja kmečkih domov ali naselij / zaradi državnih zakonskih obvez."],
          dodatno=POJ2),
    ]),
]

RAZ2 = {
    1: "Deagrarizacija je preslojevanje kmečkega prebivalstva v nekmečke poklice (D). Depopulacija je zmanjševanje "
       "števila prebivalcev na nekem območju (E).",
    2: "Evropa (E) je po letu 2000 skoraj ne raste več. Po letu 1950 je zaradi napredka medicine, cepljenja in "
       "boljše prehrane umrljivost hitro padla, rodnost v manj razvitih državah pa je ostala visoka – zato "
       "demografska eksplozija.",
    3: "Ljudje se večinoma selijo za delom (ekonomske migracije) v razvite države, kjer jih je v kmetijstvu "
       "(primarni sektor) najmanj zaposlenih. Ker se priseljujejo predvsem mladi, se v državah priseljevanja "
       "umrljivost zniža. Pri zadnjem delu poveži vzrok in posledico.",
    4: "Piramida s širokim dnom kaže mlado prebivalstvo in velik naravni prirastek. Pričakovana življenjska doba je "
       "kratka zaradi slabo razvitega zdravstva, zato je starih malo. Po teoriji demografskega prehoda je država v 2. "
       "fazi. V sestavku moraš uporabiti vse štiri pojme.",
    5: "V Vipavski dolini piha burja s severovzhoda proti morju, zato so drevesa nagnjena proti jugozahodu. V okvir na "
       "levi zato vpišeš severovzhod.",
    6: "Najmanj padavin je na severovzhodu (okoli 800 mm, ne 500–600 mm) (NE). V Sloveniji so vse tri vrste padavin "
       "(DA). Celinsko podnebje ima višek padavin poleti (DA). Na severozahodu je največ padavin zaradi orografskega "
       "dviganja vlažnega zraka ob Alpah (NE).",
    7: "Nad Slovenijo je anticiklon: zračni tlak okoli 1015–1020 hPa, jasno in suho vreme brez padavin, nizka "
       "vlažnost in hladno; ob obali piha burja. Dva elementa prineseta 2 točki.",
    8: "Najbolj poseljeni so kotline in doline, kjer pozimi nastaja temperaturni obrat z meglo; sonca je malo in "
       "vetra skoraj ni, zato sončne elektrarne in vetrnice proizvedejo malo energije. Pojasni vremenski pojav in "
       "posledico.",
    9: "Najvišja temperatura v Sloveniji (40,8 °C, Cerklje ob Krki, 2013) je bila izmerjena na jugovzhodu (B). Tam je "
       "podnebje bolj celinsko: oddaljenost od morja in nizka lega omogočata, da se kotline poleti močno segrejejo.",
    10: "Med kmetijskimi zemljišči v Sloveniji imajo največ površine travniki in pašniki (A), sledijo njive (B), "
        "trajnih nasadov je najmanj.",
    11: "Na njivah je največ koruze, ne pšenice (NE). Slovenija ima razdrobljene, mešane kmetije z nizko "
        "specializacijo (NE). Ekološki pridelki so dražji in težje konkurirajo (DA).",
    12: "Ker so lastniki kmetij stari, mladi pa zapuščajo podeželje, ostajajo zemljišča neobdelana in se zaraščajo z "
        "grmovjem in gozdom, vasi se praznijo, kulturna pokrajina propada. Dve spremembi prineseta 2 točki.",
    13: "Na Ajdovskem polju so potok regulirali, odstranili jarke in mejice ter združili parcele (komasacija), zato so "
        "travnike zamenjale velike njive in vinogradi. Pojasni ukrep in spremembo rabe.",
    14: "Največ kmetijskih gospodarstev je v Slovenskih goricah (Podravska regija). Zasavska regija (A) je majhna in je "
        "bila zaradi rudnikov rjavega premoga in industrije usmerjena v nekmetijske dejavnosti, zato ima malo kmetij.",
    15: "Kraške pokrajine gradijo predvsem mezozojski (kredni) apnenci. Fliš (lapor, peščenjak) je nastal v "
        "terciarju (eocen), torej v kenozoiku.",
    16: "B je Kras s Podgrajskim podoljem, C Brkini z dolino Notranjske reke, E pa Vipavska dolina z Goriškim poljem.",
    17: "Kras (B) je iz apnenca, zato voda ponikne in površinskih tokov ni. Goriška brda (A) so leta 1986 dobila cesto "
        "prek Italije, ki je skrajšala pot do Nove Gorice.",
    18: "Največ Slovencev zunaj meja živi v Italiji, nato v Avstriji (Koroška) in na Madžarskem (Porabje). Od 90. let "
        "se je odnos Italije izboljšal: leta 2001 je sprejela zakon o zaščiti slovenske manjšine.",
    19: "Obala je edini dostop Slovenije do morja: Luka Koper povezuje slovensko gospodarstvo s svetovnimi trgi, "
        "razvila sta se pomorski promet in turizem, ladjarstvo in pomorsko šolstvo. Pojasni dejavnost in njen pomen.",
    20: "A je Stol, najvišji vrh Karavank. B je Bovec v Zgornjem Posočju.",
    21: "Visokogorska jezera so v Julijskih Alpah, Karavanke jih nimajo (K). Severna pobočja so strmejša v obeh "
        "gorstvih (O). Samotne kmetije so značilne za Karavanke (K). V jadransko povodje spada Soča v Julijskih "
        "Alpah (J).",
    22: "Vzhodne Karavanke imajo najbolj pestro sestavo, tudi magmatske in metamorfne kamnine – slika 7. Alpske "
        "pokrajine gradijo predvsem triasni apnenci in dolomiti (mezozoik).",
    23: "Število živine se je zmanjšalo, ker so se ljudje zaposlili v industriji, mladi so se odselili, planšarstvo pa "
        "je postalo nedonosno. Zato se planine zaraščajo z gozdom, pašnikov je manj. Za točko pri pojasnitvi poveži "
        "vzrok in posledico.",
    24: "Narodni park omejuje gradnjo in gospodarske dejavnosti, zato se lahko mladi odseljujejo in prebivalcev bo "
        "manj. Lahko pa bivanje v neokrnjeni naravi postane privlačno in se ljudje priseljujejo. Pojasni enega od "
        "vplivov z vzrokom.",
}
