# Geografija, jesenski rok 2025, 2. izpitni dan (M252-501-2-1, M252-501-2-2, navodila M252-501-2-3)
LETO = 2025
ROK = "jesenski"
IZVEDBA = 2
DATUM = "29. avgust 2025"
RIC = {
    "pola1": "https://www.ric.si/mma/M252-501-2-1.pdf/2026041009063256/?m=1775804792",
    "pola2": "https://www.ric.si/mma/M252-501-2-2.pdf/2026041009063194/?m=1775804791",
    "ocenjevanje": "https://www.ric.si/mma/M252-501-2-3.pdf/2026041009063179/?m=1775804791",
}

POJ2 = "Za popolno pojasnitev 2 točki, za samo opis 1 točka."
POJ1 = "Za popolno pojasnitev 1 točka, za samo opis 0 točk."

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 1: Obča geografija – Regionalna geografija sveta in Evrope
# ---------------------------------------------------------------------------------------------------------------
POLA1 = [
    R("Obča", [
        Q(OBCA, 2, """Imenujte skupini naravnega rastlinstva, ki prevladujeta v bližini severnega tečajnika.

1 ______
2 ______""",
          ["(1) ena od:", "• tundrsko rastlinstvo", "• tundra",
           "(1) ena od:", "• tajga", "• iglasti gozd", "• borealni gozd"],
          dodatno="Vrstni red ni pomemben."),
        Q(OBCA, 2, """Imenujte skupino rastlin glede na prilagoditev na vodne razmere, ki je prikazana na sliki 7 v barvni prilogi. Opišite dva načina, s katerima so se te rastline prilagodile na vodne razmere.

Skupina rastlin: ______
Opis: 1 ______ 2 ______""",
          ["(1) skupina rastlin, ena od:", "• kserofiti / kserofilne rastline",
           "• sušoljubne rastline (sušoljubno rastlinstvo)", "• sukulenti",
           "(1) opis, dve od:", "• majhni / povoščeni listi", "• listi, preobraženi v trne / bodice / iglice",
           "• debela debla", "• globoke korenine", "• razvejene korenine", "• kopičijo vodo"],
          dodatno="Za dva pravilna opisa 1 točka, za samo en opis 0 točk.",
          slika="Slika 7 (barvna priloga): fotografija puščavske pokrajine z jukami (Joshua tree) z drobnimi trdimi "
                "listi in skalnimi bloki v ozadju."),
        Q(OBCA, 2, """Med navedenimi lastnostmi prsti izberite dve, ki veljata za podzole, in za vsako opišite vzrok.

velika zračnost · bazičnost · slabo preperela organska snov · siva barva
Lastnost prsti: ______ Opis vzroka: ______
Lastnost prsti: ______ Opis vzroka: ______""",
          ["(2) lastnost prsti in opis vzroka:", "• slabo preperela organska snov: nizke temperature",
           "• siva barva: močno izpiranje / prevladujoč / debel E-horizont / redukcija / pomanjkanje kisika / "
           "pomanjkanje humusa"],
          dodatno="Za dve pravilno izbrani lastnosti in pripadajoča smiselna opisa 2 točki, za samo eno lastnost in "
                  "opis 1 točka. Za dve pravilni lastnosti (brez opisa) 1 točka."),
        Q(OBCA, 2, """Imenujte skupino prsti, katere profil je prikazan na sliki 1, in pojasnite nastanek A horizonta v tej prsti.

Skupina prsti: ______
Pojasnitev: ______""",
          ["(1) skupina prsti, ena od:", "• černozem / črnozjom / černozjom", "• črne prsti",
           "• prsti stepskih območij",
           "(1) pojasnitev, ena od:",
           "• Humozen / humusni horizont je nastal s preobrazbo organskih snovi / preperele trave v humus.",
           "• Zaradi majhne količine padavin / slabega izpiranja je nastal debel humozen / humusni horizont."],
          dodatno=POJ1,
          slika="Slika 1: profil prsti do globine 120 cm. Na vrhu je tanek O-horizont s travo, pod njim zelo debel "
                "temen A-horizont (od okoli 5 do 80 cm), ki postopno prehaja v svetlejši C-horizont s kamni."),
        Q(OBCA, 2, """Pojasnite dva negativna vpliva človeka na kakovost prsti v pokrajini, ki je prikazana na sliki 8 v barvni prilogi.

1 ______
2 ______""",
          ["(2) dve od:", "• Zaradi (pretiranega) namakanja pride do zaslanjevanja prsti.",
           "• Z gnojenjem ali škropljenjem se onesnažuje prst (kemizacija prsti).",
           "• Z odstranjevanjem naravnega rastlinstva se prst izpostavi eroziji.",
           "• Z intenzivno obdelavo se lahko pretirano izčrpa prst.",
           "• S specializirano pridelavo / monokulturo se enostransko izčrpava prst."],
          dodatno="Za dve popolni pojasnitvi 2 točki, za eno pojasnitev ali dva opisa 1 točka.",
          slika="Slika 8 (barvna priloga): sušna pokrajina pod gorami z velikimi zelenimi krogi namakanih polj "
                "(krožni namakalni sistemi) sredi puste rjave okolice."),
    ]),
    R("Svet 1", [
        Q(SVET, 2, """Slika 9 v barvni prilogi prikazuje zračni tlak in vetrove v svetu v enem od mesecev v letu. Obkrožite ta mesec. Imenujte stalne vetrove v zmerno toplem pasu.

MESEC: julij · januar
Stalni vetrovi: ______""",
          ["(1) januar", "(1) (planetarni) zahodnik / zahodni (vetrovi)"],
          slika="Slika 9 (barvna priloga): zemljevid sveta z zračnim tlakom in smermi vetrov. Nad Azijo je obsežno "
                "območje zelo visokega zračnega tlaka (sibirski anticiklon), nad severnim Atlantikom in Tihim oceanom "
                "pa izrazita ciklona (islandski in aleutski)."),
        Q(SVET, 2, """Opišite reliefni in podnebni vzrok za pojav močnega viharja (tornado) na območju, ki ga prikazuje slika 10 v barvni prilogi.

Opis (reliefni vzrok): ______
Opis (podnebni vzrok): ______""",
          ["(1) reliefni vzrok, ena od:", "• reliefna odprtost v smeri sever – jug",
           "• reliefna odprtost osrednjega dela celine / od Hudsonovega zaliva do Mehiškega zaliva",
           "• ni reliefnih ovir v smeri sever – jug", "• gorske verige potekajo v smeri sever – jug",
           "• velika (prostrana) nižavja",
           "(1) podnebni vzrok, ena od:", "• vdor hladnega zraka s severa in toplega z juga",
           "• stik toplih in hladnih zračnih mas", "• velika pregretost površja"],
          slika="Slika 10 (barvna priloga): zemljevid ZDA z verjetnostjo pojava tornada 12. 5. 2021; največja "
                "verjetnost je v osrednjih nižavjih (Oklahoma, Kansas, Teksas), z obročem do Mississippija."),
        Q(SVET, 2, """Če je trditev o podnebju Avstralije pravilna, obkrožite DA, če je napačna, obkrožite NE.

Za obalni pas na jugovzhodu je značilno savansko podnebje. DA NE
Cikloni z območja južne polarne fronte prinašajo dež jugozahodnemu delu celine. DA NE
Na vreme na severu vplivajo monsuni. DA NE
Najvišje temperature v notranjosti celine so julija. DA NE""",
          ["(2) NE; DA; DA; NE"],
          dodatno="Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka."),
        Q(SVET, 2, """S pomočjo slike 11 v barvni prilogi napišite število sušnih mesecev v Sahelu. Pojasnite družbeni vzrok za pogostejšo sušo v tem delu Afrike.

Število sušnih mesecev: ______
Pojasnitev: ______""",
          ["(1) ena od: 10 / 6 / med 6 in 10",
           "(1) ena od:",
           "• Zaradi krčenja naravnega rastlinstva se pospešuje proces dezertifikacije.",
           "• Zaradi krčenja naravnega rastlinstva / uničevanja rastlinske odeje je večje izhlapevanje / manjša "
           "vlažnost / manj kroženja vode.",
           "• Zaradi planetarnega segrevanja ozračja je manj padavin / se krajša deževna doba.",
           "• Rast števila prebivalcev povzroča obremenitev virov pitne vode / večje število glav živine / več "
           "živinoreje.",
           "• Več glav živine porabi več pitne vode / pretirana paša povzroča izsuševanje vodnjakov / širjenje puščav "
           "/ dezertifikacijo."],
          dodatno=POJ1,
          slika="Slika 11 (barvna priloga): zemljevid Afrike s črtami enakega povprečnega števila sušnih mesecev in "
                "verjetnostjo suše. V Sahelu južno od Sahare je od 6 do 10 sušnih mesecev; B je v Kongovski kotlini "
                "ob ekvatorju, kjer sušnih mesecev skoraj ni."),
        Q(SVET, 2, "Pojasnite vpliv podnebja na kmetijstvo na območju, ki je na sliki 11 v barvni prilogi označeno s "
                   "črko B.",
          ["(2) ena od:",
           "• Zaradi velike količine padavin / spranih prsti je razvito selilno poljedelstvo.",
           "• Zaradi velike količine padavin / visoke vlage / visokih temperatur uspevajo tropske kulture / je več "
           "letin / je razvito plantažno poljedelstvo.",
           "• Zaradi muhe cece / spalne bolezni je manj živinoreje."],
          dodatno=POJ2),
    ]),
    R("Svet 2", [
        Q(SVET, 2, """Slika 2 prikazuje starostni piramidi Indije in Kitajske. Pred trditvami spodaj napišite DA, če je trditev pravilna, in NE, če je napačna.

______ Kitajska ima višji delež starejšega prebivalstva.
______ Več kot 15 % prebivalstva Indije je mlajšega od 10 let.
______ Kitajska ima značilnosti druge faze demografskega prehoda.""",
          ["(2) DA; DA; NE"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka.",
          slika="Slika 2: starostni piramidi v %. Piramida Indije je široka pri dnu in se enakomerno oži proti vrhu "
                "(vsaka petletna skupina mladih ima okoli 4–5 % na spol). Piramida Kitajske je ožja pri dnu, najširša "
                "pri starosti 25–55 let in ima več starejših."),
        Q(SVET, 2, """V preglednici sta opisa prebivalstva dveh azijskih držav. V vsako prazno polje vpišite ime države, opisane v stolpcu. Izbirajte med naslednjimi državami: Saudova Arabija, Iran, Turčija, Japonska, Tajska.

Ime države | ______ | ______
Opis prebivalstva | neenakomerna spolna sestava prebivalstva; prevladujoča veroizpoved je islam; izrazita prevlada mestnega prebivalstva | izrazita prevlada mestnega prebivalstva; visoka pričakovana življenjska doba; ena od prevladujočih veroizpovedi je budizem""",
          ["(1) Saudova Arabija", "(1) Japonska"]),
        Q(SVET, 2, "Obkrožite pravilni trditvi o prebivalstvu Latinske Amerike.",
          ["(1) B", "(1) E"],
          izbire=["Zaradi prevlade špansko in francosko govorečega prebivalstva območje imenujemo Latinska Amerika.",
                  "Staroselci so večinsko prebivalstvo v goratih delih andskih držav.",
                  "V Venezueli prevladuje portugalski jezik.",
                  "Najbolj razširjena veroizpoved na celini je protestantizem.",
                  "V Argentini prevladuje prebivalstvo evropskega porekla."]),
        Q(SVET, 2, """Opišite pozitivno in negativno posledico ustanovitve rezervatov za staroselce v Severni Ameriki.

Opis (pozitivna posledica): ______
Opis (negativna posledica): ______""",
          ["(1) pozitivna posledica, ena od:", "• namenili so jim določeno ozemlje", "• (delna) avtonomija",
           "• ohranjanje identitete / tradicije", "• ohranjanje števila prebivalcev",
           "• možnost samostojnega gospodarskega razvoja / turizma / igralniškega turizma / izkoriščanja naravnih "
           "virov",
           "(1) negativna posledica, ena od:", "• slaba gospodarska razvitost / pomanjkanje delovnih mest",
           "• pomanjkljiva infrastruktura", "• slabša možnost izobraževanja",
           "• izolacija / težje vključevanje v družbo / rasno razlikovanje",
           "• socialna izključenost / alkoholizem / zloraba prepovedanih drog"]),
        Q(SVET, 2, "Pojasnite vzrok za spreminjanje izvornih držav priseljencev v Avstralijo po letu 1975, ki jo "
                   "prikazuje slika 12 v barvni prilogi.",
          ["(2) ena od:",
           "• Avstralija je v tem času odpravila politiko bele Avstralije / dovolila priseljevanje tudi "
           "Neevropejcem, zato se priseljujejo Kitajci / Indijci / prebivalci z drugih celin.",
           "• Avstralija je spremenila politiko priseljevanja in posledično se priseli manjši delež priseljencev iz "
           "Velike Britanije / Evrope / večji delež priseljencev iz Azije.",
           "• Zaradi konca kolonializma / manjšega vpliva Velike Britanije dovolijo priseljevanje iz drugih celin."],
          dodatno=POJ2,
          slika="Slika 12 (barvna priloga): stolpčni graf števila priseljencev v Avstralijo po obdobjih od pred letom "
                "1956 do 2006–2016 za Veliko Britanijo, Italijo, Grčijo, Indijo, Kitajsko in Vietnam. Do leta 1975 "
                "prevladujejo priseljenci iz Velike Britanije, Italije in Grčije, po letu 1975 naraščajo priseljenci "
                "iz Vietnama, Kitajske in Indije, ki v obdobju 2006–2016 presežejo Britance."),
    ]),
    R("Evropa 1", [
        Q(EVR, 2, """Imenujte ožino, ki je na sliki 3 označena s številko 1, in zaliv, ki je označen s številko 2.

1 (ožina): ______
2 (zaliv): ______""",
          ["(1) Gibraltarska vrata (ožina)", "(1) Biskajski (zaliv)"],
          slika="Slika 3: reliefni zemljevid Evrope. Številka 1 je med južno Španijo in Afriko, številka 2 v zalivu "
                "med severno Španijo in zahodno Francijo."),
        Q(EVR, 2, """Med rekami obkrožite tisti dve, ki se v morje izlivata tako, kot prikazuje slika 4.

REKA: Rona · Pad · Laba · Temza · Donava""",
          ["(1) Laba", "(1) Temza"],
          slika="Slika 4: shema rečnega ustja v obliki lijaka, ki se proti morju širi (estuarij), brez nanosov na "
                "ustju."),
        Q(EVR, 2, """Opišite dva načina onesnaževanja morske vode zaradi gostega prometa v Sredozemskem morju.

1 ______
2 ______""",
          ["(2) dve od:", "• naftni madeži", "• invazivne tujerodne vrste morskih organizmov",
           "• odpadki iz plastike / mikroplastike", "• izpusti balastne vode", "• drugi / različni izpusti z ladij",
           "• ladijske nesreče …"]),
        Q(EVR, 2, "Slika 13 v barvni prilogi prikazuje stopnjo slanosti v Baltskem morju in okoliških zalivih. "
                  "Pojasnite vzrok za razliko v stopnji slanosti med območjema, ki sta na sliki 13 v barvni prilogi "
                  "označeni s črkama A in B.",
          ["(2) ena od (območje A):",
           "• Zaradi nizkih / nižjih temperatur / majhnega / manjšega izhlapevanja je slanost na območju A manjša / "
           "nižja.",
           "• Zaradi izlivanja rek v bolj zaprti del zaliva / morja je slanost na območju A nižja.",
           "• Zaradi slabše pretočnosti morja / omejenega, manjšega stika z bolj slanimi morji je slanost na območju "
           "A nizka / nižja."],
          dodatno="Za popolno pojasnitev 2 točki, za samo opis 1 točka. Upoštevajo se tudi rešitve, ki opisujejo "
                  "vzrok za višjo slanost na območju B.",
          slika="Slika 13 (barvna priloga): zemljevid slanosti Baltskega morja v promilih. A je na severu Botnijskega "
                "zaliva (okoli 3 ‰), B na jugozahodu Baltskega morja ob Danskih ožinah (okoli 8 ‰ in več, proti "
                "Severnemu morju do 20 ‰)."),
        Q(EVR, 2, "Podnebne spremembe vplivajo na vodostaj reke Ren, kot je prikazan na sliki 5. Pojasnite vpliv te "
                  "spremembe na gospodarstvo držav ob Renu.",
          ["(2) ena od:",
           "• Zaradi nižjega vodostaja je oviran prevoz težjega tovora.",
           "• Nižji vodostaj omogoča prevoz lažjega tovora z manjšimi ladjami, to pa ovira delovanje industrije / "
           "energetskih obratov / oskrbo prebivalstva.",
           "• Nižji vodostaj ovira delovanje pristanišč ob rekah.",
           "• Nižji vodostaj onemogoča trajektne povezave z enega brega reke na drugi breg / podaljša se potovanje "
           "po kopnem.",
           "• Z nadomestitvijo rečnega prevoza s prevozom po kopnem se podraži promet.",
           "• Nižji vodostaj omejuje namakanje kmetijskih površin."],
          dodatno=POJ2,
          slika="Slika 5: fotografija Rena ob izjemno nizkem vodostaju: široki prodni bregovi so suhi, po ozki strugi "
                "plujeta tovorni ladji."),
    ]),
    R("Evropa 2", [
        Q(EVR, 2, """Pri vsaki trditvi napišite ime procesa, ki ga trditev opisuje.

V Bolgariji so po letu 1990 številna nekoč pomembna kmetijska območja doživela množično opuščanje kmetijstva in preslojevanje kmečkega prebivalstva v nekmečko. ______
Neobdelane njive v notranjih delih Hrvaške prerašča trava in marsikje se polja spreminjajo v obsežne travnike. ______""",
          ["(1) deagrarizacija", "(1) ozelenjevanje"]),
        Q(EVR, 2, """Slika 14 v barvni prilogi prikazuje pokrajino na danskem otoku. Imenujte prevladujočo obliko kmetijstva glede na vložena sredstva. Izmed klimogramov, ki so na sliki 6 označeni s črkami A, B in C, izberite in izpišite črko tistega klimograma, ki prikazuje značilnosti podnebja v tej pokrajini.

Oblika kmetijstva: ______
Črka klimograma: ______""",
          ["(1) intenzivno (kmetijstvo) / intenzivno (poljedelstvo)", "(1) A"],
          slika="Slika 14 (barvna priloga): letalski posnetek ravnega otoka, ves pokrit s pravilnimi, obdelanimi "
                "njivami in polji ob morju. Slika 6: trije klimogrami. A: temperatura od okoli 0 do 17 °C, padavine "
                "vse leto zmerne (okoli 40–70 mm), največ poleti in jeseni. B: temperature od okoli 4 do 15 °C, "
                "padavine vse leto in več jih je pozimi. C: od okoli −10 do 18 °C, padavin malo, največ poleti."),
        Q(EVR, 2, """Opišite dva vzroka za povečano kmetijsko pridelavo v Evropi v obdobju 1950–1980 kljub upadu deleža kmečkega prebivalstva.

1 ______
2 ______""",
          ["(2) dve od:", "• večja vlaganja v kmetijstvo", "• večja vlaganja v kmetijske raziskave",
           "• večja uporaba umetnih gnojil", "• uporaba novih vrst", "• uporaba novih tehnik obdelovanja",
           "• več namakanja", "• razvoj strojnega dela / mehanizacije / avtomatizacije", "• modernizacija kmetijstva",
           "• uporaba rastlinjakov …"]),
        Q(EVR, 2, """Opišite dve ekonomski in dve okoljski posledici skupne evropske kmetijske politike.

Opis (ekonomski posledici): 1 ______ 2 ______
Opis (okoljski posledici): 1 ______ 2 ______""",
          ["(1) ekonomske posledice, dve od:", "• manjši stroški proizvodnje", "• večji hektarski donos",
           "• manj presežkov pridelkov", "• bolj celovit sistem subvencij",
           "• manjši delež proračuna, namenjenega za kmetijske podpore", "• določevanje kvot za pridelke",
           "• padec odkupnih cen pridelkov", "• večji dohodek …",
           "(1) okoljske posledice, dve od:", "• manj onesnaževanja tal / vode", "• manjši pritisk na biodiverziteto",
           "• finančne spodbude za okolju prijaznejšo pridelavo", "• finančne spodbude za opuščanje kmetijstva",
           "• manjša poraba fitofarmacevtskih sredstev / škropiv / pesticidov",
           "• finančne spodbude za ekosistemske funkcije kmetijstva", "• ohranjanje kulturne pokrajine …"],
          dodatno="Za štiri pravilne opise 2 točki, za tri ali dva opisa 1 točka."),
        Q(EVR, 2, "V Južni Evropi se namesto zimske pojavlja poletna praha (začasno neobdelano zemljišče). Pojasnite, "
                  "zakaj je ta praha v tej regiji bolj primerna od zimske.",
          ["(2) ena od:",
           "• Poleti je prevroče / presuho, zato zemlja tedaj miruje.",
           "• Poleti je za sajenje / sejanje večine kulturnih rastlin podnebje presuho / prevroče, zato jih sadijo / "
           "sejejo pozimi.",
           "• Pozimi so temperaturne / padavinske razmere bolj primerne za kmetijstvo, zato kmetje tedaj obdelujejo "
           "polja.",
           "• Pozimi je dovolj padavin / so zmernejše temperature, zato je tedaj bolj primeren čas za kmetovanje / "
           "pridelovanje različnih kulturnih rastlin …"],
          dodatno=POJ2),
    ]),
]

RAZ1 = {
    1: "Ob severnem tečajniku (66,5° s. g. š.) se srečata tundra (severneje, brez dreves) in tajga oziroma borealni "
       "iglasti gozd (južneje).",
    2: "Juke in kaktusi so kserofiti – rastline, prilagojene na sušo. Prilagoditve so npr. majhni, povoščeni ali v "
       "trne preobraženi listi (manj izhlapevanja), globoke in razvejene korenine ter shranjevanje vode v deblu. "
       "Za točko pri opisu potrebuješ dva načina.",
    3: "Podzoli nastajajo v hladnem in vlažnem podnebju tajge. Zaradi nizkih temperatur se iglice slabo razkrajajo, "
       "zato je na vrhu slabo preperela organska snov. Močno izpiranje odnese hranila in železove spojine iz "
       "zgornjega dela, zato nastane siv izprani E-horizont. Prst je kisla, ne bazična.",
    4: "Debel temen A-horizont, ki počasi prehaja v matično podlago, je značilen za černozjom v stepah. Vsako leto "
       "odmrejo trave, ki se razkrojijo v humus, zaradi malo padavin pa se ta ne izpira.",
    5: "Na sliki so namakana krožna polja v sušnem svetu. Ob pretiranem namakanju voda izhlapi, soli ostanejo v "
       "prsti (zaslanjevanje); z gnojili in škropivi se prst onesnaži, monokultura jo izčrpava. Vsakemu vplivu "
       "dodaj posledico.",
    6: "Nad Azijo je močan sibirski anticiklon, ki nastane ob zelo mrzli celini, zato je to januar. V zmerno toplem "
       "pasu pihajo stalni zahodni vetrovi (zahodnik).",
    7: "Severna Amerika nima gorovij v smeri vzhod–zahod, zato se nad osrednjimi nižavji prosto srečujeta hladen "
       "zrak s severa in topel vlažen zrak iznad Mehiškega zaliva. Ob njunem stiku in pregretem površju nastajajo "
       "močne nevihte s tornadi.",
    8: "Jugovzhodna obala ima vlažno subtropsko podnebje, ne savanskega (NE). Pozimi se polarna fronta pomakne proti "
       "severu in cikloni prinašajo dež na jugozahod (DA). Sever je pod vplivom monsunov (DA). Na južni polobli je "
       "julij zima, najtopleje je decembra in januarja (NE).",
    9: "Na zemljevidu ima Sahel od 6 do 10 sušnih mesecev. Družbeni vzrok je ravnanje ljudi: zaradi rasti "
       "prebivalstva sekajo drevje in je preveč živine, ki popase rastlinje; tla se izsušijo in širi se puščava "
       "(dezertifikacija).",
    10: "Kongovska kotlina (B) ima ekvatorialno podnebje: vse leto je vroče in mokro, prsti so sprane in revne. Zato "
        "se je razvilo selilno poljedelstvo, uspevajo tropske kulture na plantažah, živinoreje pa je malo zaradi "
        "muhe cece.",
    11: "Kitajska piramida je zgoraj širša, zato ima Kitajska več starejših (DA). V Indiji imata dve najmlajši "
        "skupini (0–9 let) skupaj nad 15 % prebivalstva (DA). Kitajska z nizko rodnostjo in smrtnostjo je v četrti, "
        "ne v drugi fazi demografskega prehoda (NE).",
    12: "Neenakomerna spolna sestava (veliko moških delavcev priseljencev) in islam opisujeta Saudovo Arabijo. "
        "Visoka pričakovana življenjska doba, prevlada mest in budizem (ob šintoizmu) opisujejo Japonsko.",
    13: "V gorskih delih Andov (Peru, Bolivija) so staroselci večina (B). V Argentini prevladujejo potomci evropskih "
        "priseljencev (E). Latinska Amerika se imenuje po romanskih jezikih, predvsem španščini in portugalščini (A "
        "je napačna), v Venezueli govorijo špansko, prevladuje pa katolištvo.",
    14: "Rezervati so staroselcem zagotovili ozemlje, delno samoupravo in ohranjanje kulture, ponekod tudi zaslužek "
        "(igralnice, turizem). A so pogosto na slabi zemlji, oddaljeni, brez delovnih mest in z družbenimi težavami.",
    15: "Do leta 1973 je veljala politika »bele Avstralije«, ki je dovoljevala priseljevanje večinoma Evropejcem. Ko "
        "so jo odpravili, so se začeli priseljevati Azijci (Vietnamci, Kitajci, Indijci), zato se je izvor "
        "priseljencev spremenil.",
    16: "Ožina med Španijo in Afriko so Gibraltarska vrata, zaliv med Španijo in Francijo je Biskajski zaliv.",
    17: "Slika kaže lijakasto ustje (estuarij), ki ga plima in oseka sproti čistita. Tako se v Severno morje izliva "
        "Laba, v Rokavski preliv Temza; Rona, Pad in Donava imajo delte.",
    18: "Gost ladijski promet onesnažuje morje z izlitjem nafte ob nesrečah in pranju rezervoarjev, z odpadki in "
        "plastiko ter z balastno vodo, ki prinaša tujerodne vrste. Dva načina prineseta 2 točki.",
    19: "A je na severu Botnijskega zaliva: tam je hladno, izhlapevanje je majhno, vanj se izliva veliko rek, z "
        "oceanom pa je povezan le skozi ozke Danske ožine. Zato je voda skoraj sladka (okoli 3 ‰), pri B pa "
        "slanejša zaradi bližine Severnega morja.",
    20: "Ob sušnih poletjih ima Ren nizek vodostaj, ladje lahko naložijo manj tovora ali sploh ne plujejo. To podraži "
        "prevoz, ovira oskrbo industrije in elektrarn s surovinami ter delo pristanišč. Pojasni vzrok in posledico.",
    21: "Opuščanje kmetovanja in prehod kmetov v nekmečke poklice je deagrarizacija. Spreminjanje njiv v travnike je "
        "ozelenjevanje.",
    22: "Dansko podeželje je skoraj v celoti obdelano, z velikimi vlaganji v stroje in gnojila – intenzivno "
        "kmetijstvo. Danska ima zmerno oceansko podnebje s hladnejšimi zimami okoli 0 °C in zmernimi padavinami vse "
        "leto, kar kaže klimogram A.",
    23: "Pridelava je rasla kljub manj kmetom, ker je kmetijstvo postalo strojno in intenzivno: mehanizacija, umetna "
        "gnojila, nove sorte, namakanje in večja vlaganja.",
    24: "Skupna kmetijska politika EU s subvencijami in kvotami vpliva na stroške, donose in cene ter zmanjšuje "
        "presežke; novejši ukrepi spodbujajo okolju prijazno kmetovanje, manj škropiv in ohranjanje kulturne "
        "krajine. Štirje opisi prinesejo 2 točki.",
    25: "V južni Evropi so poletja vroča in suha, zato poleti brez namakanja skoraj nič ne uspeva, zemljišče pa počiva. "
        "Pozimi in spomladi je dovolj padavin in toplo, zato takrat sejejo žita in obdelujejo polja.",
}

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 2: Obča geografija – Geografija Slovenije
# ---------------------------------------------------------------------------------------------------------------
POLA2 = [
    R("Obča", [
        Q(OBCA, 2, """K vsaki trditvi napišite vrsto celoletnega turizma, ki jo opisuje trditev.

______ Pogosto se razvija ob termalnih vrelcih.
______ Osnovni motiv so strokovna srečanja, ki se dopolnjujejo z ogledi znamenitosti, kulinariko ali kulturnimi prireditvami.""",
          ["(1) ena od:", "• zdraviliški (turizem)", "• kopališki (turizem)", "• termalni (turizem)",
           "(1) ena od:", "• kongresni (turizem)", "• poslovni (turizem)"]),
        Q(OBCA, 2, """Obkrožite DA, če je trditev o vrstah prometa pravilna, in NE, če je napačna.

Rečno-kanalski promet je v glavnem namenjen prevozu tovora. DA NE
Vodni promet je najdražja oblika prevoza tovora. DA NE
Železniški promet se je močno razvil v 19. stoletju. DA NE""",
          ["(2) DA; NE; DA"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka."),
        Q(OBCA, 2, """Slika 1 prikazuje tovorni promet v Sloveniji med letoma 1991 in 2019. Napišite črko krivulje, ki prikazuje cestni tovorni promet. Opišite vzrok za spremembo gibanja indeksa pristaniškega tovornega prometa v prikazanem obdobju.

Črka krivulje: ______
Opis: ______""",
          ["(1) A",
           "(1) ena od:", "• gospodarska rast", "• vključitev v EU / vključitev v evropske integracije",
           "• gradnja avtoceste", "• razvoj Luke Koper / vlaganja v Luko Koper",
           "• odprtost za mednarodne trge / prost pretok blaga", "• gospodarska kriza leta 2008 …"],
          slika="Slika 1: črtni graf indeksov tovornega prometa v Sloveniji 1991–2019 (1991 = 100) za štiri krivulje: "
                "A, B, pristaniški in zračni tovorni promet. A in pristaniški promet hitro naraščata na okoli 500–550; "
                "B ostaja okoli 100–150; zračni promet po letu 2008 močno upade."),
        Q(OBCA, 2, """Opišite eno negativno okoljsko in eno negativno gospodarsko posledico množičnega turizma na življenje domačinov v turistični pokrajini.

Opis (okoljska posledica): ______
Opis (gospodarska posledica): ______""",
          ["(1) okoljska posledica, ena od:", "• hrup", "• onesnaževanje okolja / vode / prsti / ozračja",
           "• izguba / pozidava kmetijskih zemljišč",
           "(1) gospodarska posledica, ena od:", "• višje cene nepremičnin / storitev", "• prometni zastoji",
           "• izginjanje tradicionalnih dejavnosti / manj razvite druge dejavnosti", "• zaslužek samo v sezoni"]),
        Q(OBCA, 2, "Pojasnite ukrep na področju turizma za trajnostni razvoj pokrajine, ki je prikazana na sliki 9 v "
                   "barvni prilogi.",
          ["(2) ena od:",
           "• Prodaja domačih kmetijskih pridelkov / mlečnih izdelkov, zato se ohranja živinoreja / planšarstvo.",
           "• Pastirski domovi / bivališča so opremljeni s sončnimi elektrarnami / obnovljivimi viri energije.",
           "• S prostorsko zakonodajo / zavarovanjem območja ohranjajo kulturno krajino / pokrajino / biodiverziteto.",
           "• Z urejanjem / vzdrževanjem poti omejujejo negativne učinke turizma.",
           "• Z omejevanjem gradnje namestitvenih zmogljivosti lahko preprečimo množični turizem / povečamo "
           "zaslužek …"],
          dodatno=POJ2,
          slika="Slika 9 (barvna priloga): fotografija planine s pastirskimi stanovi z lesenimi strehami na travnati "
                "jasi sredi gozda pod gorami, s smerokazi za planince (Velika planina oziroma planina v Julijskih Alpah)."),
    ]),
    R("Slovenija 1", [
        Q(SLO, 2, """Imenujte tip reliefa po nastanku, ki ga prikazuje slika 10 v barvni prilogi. Poleg jezerske kotanje napišite še eno od reliefnih oblik, ki je vidna na sliki 11 v barvni prilogi.

Tip reliefa po nastanku (slika 10): ______
Reliefna oblika (slika 11): ______""",
          ["(1) tip reliefa po nastanku, ena od:", "• rečni / fluvialni (tip reliefa)", "• normalni",
           "(1) reliefna oblika, ena od:", "• krnica", "• priostreni vrhovi", "• gorski grebeni", "• melišče",
           "• U / ledeniška / koritasta dolina"],
          slika="Slika 10 (barvna priloga): pogled z višine na reko, ki vijuga po ozki zeleni dolini z gozdnatimi "
                "pobočji in vasjo ob bregu. Slika 11 (barvna priloga): visokogorsko jezero v krnici pod skalnimi "
                "grebeni in ostrimi vrhovi z melišči in zaplatami snega."),
        Q(SLO, 2, "Obkrožite črki pred trditvama, ki pravilno opisujeta značilnosti predalpskih hribovij.",
          ["(1) B", "(1) D"],
          izbire=["Izoblikovala so se v paleozoiku.",
                  "V Zahodnem in Vzhodnem predalpskem hribovju so višji deli zgrajeni iz apnenca in dolomita.",
                  "Nadmorska višina večine predalpskih hribovij presega zgornjo gozdno mejo.",
                  "Živinoreja je pomembnejša od poljedelstva.",
                  "Za najvišje dele Pohorskega Podravja so značilni kraški pojavi."]),
        Q(SLO, 2, """Na sliki 2 je s črko A označena Predalpska pokrajina, s črko B pa Obsredozemska pokrajina. Preglednico dopolnite tako, da k vsaki pokrajini napišete prevladujočo osnovno reliefno obliko, k pokrajini, označeni s črko A, pa še geološko obdobje nastanka kamnin.

 | reliefna oblika | geološko obdobje nastanka kamnin
Pokrajina A | ______ | ______
Pokrajina B | ______ | terciar""",
          ["(2) pokrajina A, reliefna oblika, ena od: kotlina / nižina / ravnina",
           "pokrajina A, geološko obdobje, ena od: kvartar / kenozoik / pleistocen / holocen",
           "pokrajina B, reliefna oblika: gričevje"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka.",
          slika="Slika 2: senčen reliefni zemljevid Slovenije. Črta A kaže na kotlino v vzhodnem delu Predalpskih "
                "pokrajin (Celjska kotlina), črta B na gričevje na jugozahodu ob morju (Koprska brda)."),
        Q(SLO, 2, """Obkrožite po površini najobsežnejši višinski pas v Sloveniji, kjer živi največ prebivalstva, in pojasnite vzrok za to.

VIŠINSKI PAS: od 100 m do 200 m · od 200 m do 300 m · od 300 m do 400 m
Pojasnitev: ______""",
          ["(1) od 200 m do 300 m",
           "(1) pojasnitev, ena od:",
           "• V tem višinskem pasu prevladuje ravninski / gričevnat relief, zato je gradnja enostavnejša / je največ "
           "naselij.",
           "• Zaradi prevladujočega ravninskega reliefa so boljše možnosti za kmetijstvo / poljedelstvo.",
           "• Na kvartarnih naplavinah / terciarnih sedimentih je nastala rodovitna prst.",
           "• Rodovitna prst omogoča intenzivno kmetijstvo.", "• Ravnine so prometno dobro povezane."],
          dodatno=POJ1),
        Q(SLO, 2, "V krajšem sestavku pojasnite nastanek reliefne oblike v Ljubljanski kotlini, ki jo prikazuje slika 3.",
          ["(2) ena od:",
           "• Reke so (v času ledenih dob) odlagale / akumulirale veliko količino gradiva, v času medledenih dob "
           "(zaradi otoplitve / večje količine vode) pa so v te nanose vrezovale globoke struge.",
           "• V času ledenih dob se je reka širila / je potekala bočna erozija, v času medledenih dob pa je potekala "
           "globinska erozija / je reka strugo poglabljala.",
           "• V času ledenih dob je imela reka manjši rečni pretok, zato je nalagala material / akumulirala gradivo, "
           "v času medledenih dob pa je strugo poglabljala / potekala je (globinska) erozija …"],
          dodatno="Za smiselno pojasnitev 2 točki, za samo opis 1 točka.",
          slika="Slika 3: štiri zaporedne sheme prereza doline: (1) reka teče po široki ravnini, (2) zareže strugo v "
                "nanose, (3) na nižji ravni odloži nove nanose in (4) se znova vreže, tako da ob reki nastanejo "
                "stopnice – rečne terase."),
    ]),
    R("Slovenija 2", [
        Q(SLO, 2, """Slika 4 prikazuje rudarske kraje v Sloveniji. Izpišite dva premogovnika, v katerih so kopali ali še kopljejo premog, in en rudnik, v katerem niso kopali premoga. K vsakemu izpisanemu premogovniku pripišite vrsto premoga, ob kraju, v katerem niso kopali premoga, pa pripišite ustrezno rudo.

Premogovnik in vrsta premoga: 1 ______ 2 ______
Rudnik, v katerem niso kopali premoga, in vrsta rude: ______""",
          ["(2) premogovnik in vrsta premoga, dve od:", "• Velenje – lignit", "• Trbovlje – rjavi premog",
           "• Zagorje – rjavi premog", "• Hrastnik – rjavi premog", "• Laško – rjavi premog",
           "• Senovo – rjavi premog", "• Kanižarica – rjavi premog",
           "rudnik, v katerem niso kopali premoga, in vrsta rude, ena od:", "• Idrija – živo srebro",
           "• Mežica – svinec / cink", "• Žirovski vrh – uran"],
          dodatno="Za tri pravilne rešitve (pravilne povezave med kraji in energijskim virom oziroma rudo) 2 točki, "
                  "za dve ali eno 1 točka.",
          slika="Slika 4: zemljevid Slovenije z rudarskimi kraji: Mežica, Velenje, Trbovlje, Zagorje, Hrastnik, Laško, "
                "Senovo, Idrija, Žirovski vrh in Kanižarica."),
        Q(SLO, 2, """Izkoriščanje naravnih bogastev vpliva na kakovost zraka in vode v pokrajini. Opišite še dve okoljski posledici njihovega izkoriščanja.

1 ______
2 ______""",
          ["(2) dve od:", "• ugrezanje / posedanje tal", "• nastanek ugrezninskih / antropogenih jezer",
           "• drsenje preperine / zemeljski plaz / usad", "• kopičenje jalovine", "• odstranjeni deli pobočij",
           "• gramozne jame", "• ustvarjanje golosekov", "• degradacija prsti …"]),
        Q(SLO, 2, """Slika 5 prikazuje hidroenergetski potencial Soče, Save in Drave v letu 2007. Imenujte reko, ki je označena s številko 3. Napišite letni čas, v katerem ima ta reka največji pretok.

Ime reke (št. 3): ______
Letni čas: ______""",
          ["(1) Soča", "(1) pomlad"],
          slika="Slika 5: stolpčni graf hidroenergetskega potenciala treh rek: stolpec 1 okoli 3200, stolpec 2 okoli "
                "2500, stolpec 3 okoli 1500 (najmanjši)."),
        Q(SLO, 2, "Pojasnite vpliv razmestitvenega dejavnika, ki je odločilno vplival na postavitev največje tovarne v "
                  "Kidričevem.",
          ["(2) Za proizvodnjo aluminija je potrebne veliko električne energije, zato je tovarna blizu "
           "hidroelektrarne / hidroenergetsko najbolj izrabljene reke / blizu reke, ki proizvaja največ električne "
           "energije."],
          dodatno=POJ2),
        Q(SLO, 2, "Slika 12 v barvni prilogi prikazuje največji industrijski objekt v bližini reke Meže. Pojasnite, "
                  "zakaj je bila namestitev tega objekta na tem območju manj primerna.",
          ["(2) ena od:",
           "• Zaradi lege v ozki dolini / slabše prevetrenosti / pogoste temperaturne inverzije je večje "
           "onesnaževanje.",
           "• Zaradi ozke doline je malo možnosti za širitev.",
           "• Zaradi pomanjkanja prostora je tovarna / objekt v neposredni bližini naselja.",
           "• V bližini ni surovine (železove rude), zato jo je treba dovažati od drugod.",
           "• V bližini ni nahajališča premoga, ki je bil ob postavitvi glavni vir energije za železarno.",
           "• Zaradi prometne odmaknjenosti so višji stroški prevoza.",
           "• Zaradi hudourniškega značaja rek je večja možnost poplav."],
          dodatno=POJ2,
          slika="Slika 12 (barvna priloga): fotografija velikega industrijskega kompleksa (železarna Ravne) na dnu ozke "
                "gozdnate doline, tik ob naselju."),
    ]),
    R("Slovenija – pokrajine 1", [
        Q(POK, 2, """Imenujte reki, ki sta na sliki 6 označeni s črkama A in B.

A: ______
B: ______""",
          ["(1) A: Pivka", "(1) B: Unica"],
          slika="Slika 6: shema reke sedmerih imen od Postojne do Ljubljane s ponikalnicami in podzemnimi tokovi. A je "
                "reka pri Postojni (ponikne v Postojnsko jamo), B teče po Planinskem polju proti Logatcu in Vrhniki."),
        Q(POK, 2, "Slika 13 v barvni prilogi prikazuje klimogram kraja v Dinarskokraških pokrajinah. Obkrožite črki "
                  "pred pravilnima trditvama o podnebju tega kraja.",
          ["(1) A", "(1) C"],
          izbire=["Pri razporeditvi padavin je razviden vpliv kontinentalnosti.",
                  "Letna količina padavin potrjuje, da kraj leži v zahodnem delu Dinarskokraških pokrajin.",
                  "Povprečna letna temperatura ne presega 13 stopinj Celzija.",
                  "Letna količina padavin je nad slovenskim povprečjem."],
          slika="Slika 13 (barvna priloga): klimogram 1971–2000, letna količina padavin 1147 mm. Temperatura od okoli "
                "−0,2 °C januarja do okoli 19,9 °C julija; padavine od okoli 50 mm pozimi do okoli 130 mm junija, "
                "največ poleti in jeseni."),
        Q(POK, 2, """Pojasnite naravnogeografski vzrok za onesnaženost reke Krupe, ki je opisana v besedilu.

»Življenja ob onesnaženi Krupi se navadimo; PCB je še vedno tu, a kljub temu stavijo na turizem. Na Semiškem so se leta 1983 srečali s hudim onesnaženjem reke Krupe s polikloriranimi bifenili PCB, ki jih je semiška tovarna kondenzatorjev po uporabi odvrgla v naravo. Krupa prihaja na površje sredi belokranjskega ravnika. Po vodnatosti je največji vodni vir, a so se morali zaradi onesnaževanja zateči k drugim virom. Krupa je odtlej nepopravljivo onesnažena, vodni in okoliški biotop pa sta zastrupljena. Leta 2011 so študije Zavoda za zdravstveno varstvo Novo mesto pokazale, da so ribe iz reke neužitne, s PCB so obremenjena tudi ob Krupi pridelana živila. Naravna in kulturna dediščina ob reki pa ponujata možnost turizma /…/.«
(Prirejeno po: www.dolenjskilist.si. Pridobljeno: 13. 12. 2022.)""",
          ["(2) ena od:",
           "• Zaradi krasa / vodoprepustnih kamnin / apnenca v Beli krajini se vode pretakajo v podzemlju / imajo "
           "majhno samočistilno sposobnost.",
           "• Ker so kraške vode občutljive za onesnaževanje / snovi neposredno prehajajo v notranjost, je treba "
           "paziti na odlaganje (nevarnih) odpadkov.",
           "• Nevarni odpadki se neposredno spirajo v skalno vodo …"],
          dodatno=POJ2,
          slika="Slika 7: fotografija kraškega izvira Krupe pod skalno steno, obdanega z drevjem."),
        Q(POK, 2, "Slika 14 v barvni prilogi prikazuje število podjetij v posameznih občinah Slovenije. Pojasnite "
                  "vzrok za razlike v številu podjetij med občinami Dinarskokraških pokrajin.",
          ["(2) ena od:",
           "• Več podjetij je na območju dobrih prometnih povezav / v bližini večjih naselij.",
           "• Ravninski deli so bolj poseljeni / bolje prometno povezani, zato je tam več podjetij.",
           "• V bližini dobrih prometnic / avtocest / železnic nastajajo industrijsko-poslovne cone / je več "
           "podjetij.",
           "• Višji deli so slabše prometno povezani / manj poseljeni, zato je tam manj podjetij.",
           "• Kjer so območja redkeje poseljena, je manj podjetij …"],
          dodatno=POJ2,
          slika="Slika 14 (barvna priloga): zemljevid občin Slovenije po številu podjetij (2021) v petih razredih. V "
                "Dinarskokraških pokrajinah imajo več podjetij občine ob avtocesti in v podoljih (npr. Postojna, "
                "Novo mesto), manj pa redko poseljene občine na planotah (npr. Kočevsko, Loški Potok)."),
        Q(POK, 2, "V zaprtih kraških reliefnih oblikah je pogost značilen vremenski pojav, ki vpliva tudi na rastlinsko "
                  "razporeditev. Pojasnite rastlinsko razporeditev, prikazano na sliki 15 v barvni prilogi.",
          ["(2) ena od:",
           "• Zaradi dotekanja hladnega zraka / temperaturnega obrata (inverzije) je na dnu mrazišča hladneje kot na "
           "višjih nadmorskih višinah / listavci rastejo višje od iglavcev.",
           "• Zaradi nižjih temperatur od okolice na dnu mrazišča rastejo iglasti gozdovi / trave.",
           "• Zaradi nižjih nočnih in jutranjih temperatur se pojavlja rastlinski obrat."],
          dodatno=POJ2,
          slika="Slika 15 (barvna priloga): fotografija globoke kraške kotanje (mrazišče na Trnovski planoti): na dnu "
                "so trave in posamezni iglavci, višje na pobočjih pa listnati bukov gozd."),
    ]),
    R("Slovenija – pokrajine 2", [
        Q(POK, 2, """Opišite dve naravnogeografski značilnosti Obpanonskih pokrajin Slovenije, po katerih se te ločijo od pokrajin v Panonski kotlini.

1 ______
2 ______""",
          ["(2) dve od:", "• večja količina padavin", "• bolj enakomerno razporejene padavine",
           "• več padavin pozimi", "• večji delež gričevij / večja razgibanost površja / višji relief",
           "• višja povprečna nadmorska višina", "• več termalnega pasu", "• manjša celinskost",
           "• bolj rodovitna prst / zemlja", "• manjša temperaturna amplituda …"],
          dodatno="Upoštevamo tudi smiselne rešitve za Panonsko kotlino."),
        Q(POK, 2, """K vsakemu opisu Obpanonskih pokrajin napišite črko G, če velja za gričevja, P, če velja za Pomursko ravan, in V, če velja za Vzhodno Krško kotlino.

______ Prevladujejo distrične rjave prsti.
______ Prevladujejo evtrične rjave prsti.
______ Kamnine so terciarne starosti.
______ Imajo najmanj megle.""",
          ["(2) P; V / G / V, G; G; G"],
          dodatno="Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka."),
        Q(POK, 2, """S pomočjo slike 16 v barvni prilogi, ki prikazuje delež prebivalcev, ki so se opredelili za Slovence, imenujte Obpanonski pokrajini, kjer je delež Slovencev najmanjši. Imenujte avtohtono narodnostno manjšino na tem območju.

Obpanonski pokrajini: 1 ______ 2 ______
Avtohtona narodnostna manjšina: ______""",
          ["(2) dve od:", "• Pomurska ravan", "• Ravensko", "• Dolinsko", "• Lendavske gorice", "• Goričko",
           "ena od:", "• madžarska / Madžari", "• romska / Romi"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka. Če kandidat poleg Pomurske ravni napiše še "
                  "Ravensko, Dolinsko ali Lendavske gorice, se upošteva samo ena rešitev.",
          slika="Slika 16 (barvna priloga): zemljevid Slovenije z naselji v barvah glede na delež prebivalcev, ki so se "
                "opredelili za Slovence (od pod 50 % do nad 90 %). Najnižji deleži so ob meji z Madžarsko na "
                "skrajnem severovzhodu (okolica Lendave) in v nekaterih obalnih naseljih ter večjih mestih."),
        Q(POK, 2, """Med hidrogrami, ki so na sliki 8 označeni s črkami A, B in C, izberite in napišite črko tistega hidrograma, ki prikazuje rečni režim večje reke v Obpanonski Sloveniji. Pojasnite prednost tega režima za kmetijstvo v pokrajinah ob tej reki.

Črka hidrograma: ______
Pojasnitev: ______""",
          ["(1) C", "(1) Visok poletni vodostaj omogoča namakanje."],
          dodatno="Za popolno pojasnitev 1 točka.",
          slika="Slika 8: trije hidrogrami mesečnih pretokov. A: visoki pretoki jeseni, pozimi in spomladi, zelo nizki "
                "poleti (avgust). B: dva viška, spomladi (april–maj) in jeseni (november), nižek poleti. C: nizki "
                "pretoki pozimi, izrazit višek pozno spomladi in poleti (maj–julij)."),
        Q(POK, 2, "Pojasnite en primer povečane ogroženosti pred naravnimi nesrečami v topli polovici leta na gričevju "
                  "Obpanonskih pokrajin zaradi vpliva podnebnih sprememb.",
          ["(2) ena od:",
           "• Zaradi pogostejših vročinskih valov / višjih povprečnih temperatur bo suša pogostejša / večja "
           "verjetnost požarov.",
           "• Zaradi močnejših neviht / obilnejših padavin se bo povečala verjetnost hudourniških poplav.",
           "• Zaradi močnejših padavin se bo povečala verjetnost usadov / zemeljskih plazov / drsenja tal.",
           "• Zaradi močnejših neurij bo večja verjetnost vetrolomov / toče …"],
          dodatno=POJ2),
    ]),
]

RAZ2 = {
    1: "Turizem ob termalnih vrelcih je zdraviliški (termalni, kopališki). Turizem, katerega glavni motiv so "
       "strokovna srečanja, je kongresni oziroma poslovni turizem. Oba sta celoletna.",
    2: "Po rekah in kanalih vozijo predvsem tovor (DA). Vodni promet je najcenejši način prevoza velikih količin "
       "tovora (NE). Železnice so se razmahnile v 19. stoletju z industrijsko revolucijo (DA).",
    3: "Po osamosvojitvi in gradnji avtocest je cestni tovorni promet zelo narasel (krivulja A). Pristaniški promet je "
       "rasel z razvojem Luke Koper, vključitvijo v EU in prostim pretokom blaga, nekoliko pa ga je zavrla kriza "
       "leta 2008.",
    4: "Množični turizem prinaša hrup, onesnaženje in pozidavo (okoljske posledice) ter dražje nepremičnine in "
       "storitve, gnečo in odvisnost od sezonskega zaslužka (gospodarske posledice).",
    5: "Na planini trajnostni turizem pomeni, da obiskovalci kupujejo domače mlečne izdelke, zato se planšarstvo "
       "ohranja; poti so urejene, gradnja je omejena, energija pa iz sonca. Pojasni ukrep in njegovo posledico.",
    6: "Ozka dolina z vijugasto reko in vasmi ob njej je oblikovana z rečno erozijo: rečni (fluvialni) relief. Na "
       "sliki 11 je visokogorska pokrajina, ki jo je oblikoval ledenik: krnica, ostri grebeni in vrhovi, melišča.",
    7: "V Zahodnem in Vzhodnem predalpskem hribovju so višji deli iz apnenca in dolomita (B). Zaradi strmega reliefa "
       "je živinoreja pomembnejša od poljedelstva (D). Hribovja so nastala v terciarju, ne paleozoiku; večinoma so "
       "pod gozdno mejo, Pohorje pa je iz silikatnih kamnin brez krasa.",
    8: "Celjska kotlina (A) je ravnina oziroma kotlina, zasuta s kvartarnimi rečnimi nanosi. Koprska brda (B) so "
       "gričevje iz terciarnega fliša.",
    9: "Največ površja in prebivalcev je v pasu od 200 do 300 m: tam so kotline, ravnine in nižja gričevja z "
       "rodovitno prstjo, kjer je gradnja lažja in prometne povezave dobre.",
    10: "Slika kaže nastanek rečnih teras. V ledenih dobah so reke imele veliko gradiva in so ga nalagale, v toplejših "
        "medledenih dobah pa so se z več vode vrezovale v lastne nanose. Ostanki starejših nanosov so višje stopnice "
        "– terase.",
    11: "Rjavi premog so kopali v Zasavju (Trbovlje, Zagorje, Hrastnik), Laškem, na Senovem in v Kanižarici, lignit "
        "pa kopljejo v Velenju. Rudnika brez premoga sta Idrija (živo srebro) in Mežica (svinec, cink), uran pa so "
        "kopali na Žirovskem vrhu.",
    12: "Rudarjenje povzroča posedanje tal in nastanek ugrezninskih jezer, plazove, kopičenje jalovine, odkopana "
        "pobočja in gramoznice ter degradacijo prsti. Dve posledici prineseta 2 točki.",
    13: "Najmanjši hidroenergetski potencial med temi tremi rekami ima Soča (največ ga ima Drava, nato Sava). Soča ima "
        "dežno-snežni režim z izrazitim viškom spomladi, ko se tali sneg in je veliko dežja.",
    14: "V Kidričevem je tovarna aluminija (Talum). Elektroliza aluminija porabi ogromno elektrike, zato so jo "
        "postavili blizu verige hidroelektrarn na Dravi.",
    15: "Železarna na Ravnah stoji v ozki Mežiški dolini: prostora za širitev je malo, tovarna je tik ob naselju, "
        "zaradi slabe prevetrenosti in temperaturnega obrata se onesnaženje zadržuje, surovine pa je treba voziti od "
        "daleč.",
    16: "Reka sedmerih imen: Pivka teče skozi Postojno in ponikne v Postojnsko jamo (A), na Planinskem polju priteče "
        "na dan kot Unica (B), nato pa se pri Vrhniki pojavi kot Ljubljanica.",
    17: "Padavine imajo višek poleti, zime so hladne (okoli 0 °C) – to kaže vpliv celine (A). Povprečna letna "
        "temperatura je okoli 10 °C, torej ne presega 13 °C (C). Letna količina 1147 mm je pod slovenskim "
        "povprečjem in premajhna za zahodni, zelo namočen del Dinarskega krasa.",
    18: "Bela krajina je kraška: voda se skozi razpoke v apnencu hitro pretaka v podzemlje in se ne prečisti. Zato je "
        "strupeni PCB, odvržen v naravo, prišel naravnost v izvir Krupe.",
    19: "Več podjetij je v občinah z večjimi naselji in dobrimi prometnimi povezavami (podolja, avtoceste), manj pa na "
        "redko poseljenih in odmaknjenih kraških planotah. Pojasni vzrok in posledico.",
    20: "V kraških kotanjah se hladen zrak steka na dno (temperaturni obrat), zato je spodaj hladneje kot na pobočjih. "
        "Na dnu rastejo trave in iglavci, ki prenesejo mraz, višje pa listavci – rastlinski obrat.",
    21: "Obpanonske pokrajine so na robu Panonske kotline: so bolj razgibane in višje (gričevja), imajo več padavin, "
        "ki so bolj enakomerno razporejene, in manj izrazito celinsko podnebje.",
    22: "Distrične (kisle) rjave prsti prevladujejo na prodnih nanosih Pomurske ravni (P). Evtrične rjave prsti so v "
        "Vzhodni Krški kotlini in gričevjih. Gričevja so iz terciarnih kamnin in imajo, ker so višja od kotlin, "
        "najmanj megle (G).",
    23: "Najmanjši delež Slovencev je ob meji z Madžarsko: na Pomurski ravni (Dolinsko, Ravensko) in v Lendavskih "
        "goricah ter na Goričkem. Tam živi avtohtona madžarska narodna skupnost, v Prekmurju pa tudi Romi.",
    24: "Mura in Drava imata snežni režim z viškom pozno spomladi in poleti, ko se tali sneg v Alpah (C). Ker je veliko "
        "vode prav v času rasti in suše, jo lahko uporabijo za namakanje.",
    25: "Zaradi podnebnih sprememb so vročinski valovi in suše pogostejši, nevihte pa močnejše. Na gričevjih iz "
        "laporja to pomeni več zemeljskih plazov in usadov po nalivih, hudourniške poplave in točo. Poveži vzrok s "
        "posledico.",
}
