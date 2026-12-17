# Geografija, spomladanski rok 2022 (M221-501-1-1, M221-501-1-2, navodila M221-501-1-3)
LETO = 2022
ROK = "spomladanski"
DATUM = "2. junij 2022"
RIC = {
    "pola1": "https://www.ric.si/mma/M221-501-1-1.pdf/2023040410132182/?m=1680596001",
    "pola2": "https://www.ric.si/mma/M221-501-1-2.pdf/2023040410133670/?m=1680596016",
    "ocenjevanje": "https://www.ric.si/mma/M221-501-1-3.pdf/2023040410135378/?m=1680596033",
}

POJ2 = "Za popolno pojasnitev 2 točki, za samo opis 1 točka."
POJ1 = "Za popolno pojasnitev 1 točka, za samo opis 0 točk."

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 1: Obča geografija – Regionalna geografija sveta in Evrope
# ---------------------------------------------------------------------------------------------------------------
POLA1 = [
    R("Obča", [
        Q(OBCA, 1, "Obkrožite črko pred zapisom, ki pravilno zaključuje poved.\n\nObča ali splošna geografija se "
                   "ukvarja s proučevanjem:",
          ["(1) D"],
          izbire=["Posameznih naravnogeografskih dejavnikov na celotnem Zemljinem površju.",
                  "Vseh družbenogeografskih dejavnikov na določenem območju.",
                  "Vseh geografskih dejavnikov na določenem območju.",
                  "Vseh geografskih dejavnikov na celotnem Zemljinem površju.",
                  "Posameznih družbenogeografskih dejavnikov na celotnem Zemljinem površju."]),
        Q(OBCA, 2, "S pomočjo slike 1 obkrožite črki pred trditvama, ki napačno opisujeta značilnosti riaškega tipa "
                   "obale.",
          ["(1) B", "(1) F"],
          slika="Slika 1: shema obale, kjer morje zaliva ozke, razvejene doline rek, ki se izlivajo pravokotno na obalo "
                "(riasi).",
          izbire=["Na oblikovanje obale so vplivali notranji in zunanji preoblikovalni procesi.",
                  "Zaradi dvigovanja gladine je morje zalilo ustja manjših rek, ki tečejo vzporedno z obalo.",
                  "Obala je nastala kot posledica ugrezanja površja.",
                  "Sodi med visoke obale, za katere so značilni klifi.",
                  "Obala je nastala, ko se je zaradi taljenja ledu dvignila morska gladina.",
                  "Ob obalah so nastala obsežna obalna nižavja."]),
        Q(OBCA, 2, """Imenujte akumulacijsko reliefno obliko, ki je na sliki 13 v barvni prilogi označena s črko A, ter napišite geološko obdobje kenozoika, v katerem je nastalo največ takih reliefnih oblik.

Reliefna oblika: ______
Geološka doba: ______""",
          ["(1) ena od: morena / čelna morena / groblja / morenski nasip", "(1) ena od: pleistocen / kvartar"],
          slika="Slika 13 (barvna priloga): blokdiagram ledeniške doline po umiku ledenika; A kaže na lokast nasip "
                "gradiva prečno čez dolino na mestu nekdanjega čela ledenika."),
        Q(OBCA, 2, "Pojasnite nastanek označene reliefne oblike na sliki 12 v barvni prilogi.",
          ["(2) ena od:",
           "• Zaradi hitrega toka / večjega strmca je reka poglabljala / vrezovala svojo strugo / vršila (globinsko) "
           "erozijo / oblikovala (debersko) dolino / dolino v obliki črke V / sotesko.",
           "• Zaradi velike hitrosti rečnega toka je prišlo do globinske erozije.",
           "• V zgornjem toku / v gorah so reke hitre, zato poglabljajo strugo.",
           "• Zaradi tektonskega dvigovanja površja je reka začela vrezovati svojo strugo …"],
          dodatno=POJ2,
          slika="Slika 12 (barvna priloga): blokdiagram gorske pokrajine z označeno ozko, globoko dolino v obliki črke V, "
                "ki jo je vrezala reka."),
        Q(OBCA, 3, """Slika 14 v barvni prilogi prikazuje reliefne značilnosti enega izmed območij, ki so na sliki 2 označena s črkami A, B, C in D. Napišite črko območja, katerega značilnosti so prikazane na sliki 14 v barvni prilogi, in pojasnite vpliv notranjih preoblikovalnih procesov na nastanek reliefa te pokrajine.

Črka območja: ______
Pojasnitev: ______""",
          ["(1) D",
           "(2) ena od:",
           "• Zaradi konvergentnega stika / približevanja litosferskih plošč je nastalo nagubano gorovje / "
           "mladonagubano gorovje / Andi.",
           "• Zaradi podrivanja / subdukcije oceanske litosferske plošče (plošče Nazca) pod kontinentalno (Južnoameriško) "
           "ploščo je prišlo do gubanja / orogeneze.",
           "• Zaradi tektonike / gubanja / orogeneze je nastalo gorovje.", "• Nastanek doline ob prelomih."],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 2 točki, za samo opis 1 točka.",
          slika="Slika 2: nemi zemljevid sveta s črkami: A v Alpah, B na jugu Afrike, C v Skandinaviji, D ob zahodni "
                "obali Južne Amerike (Andi). Slika 14 (barvna priloga): fotografija visokogorske doline z obdelanimi "
                "terasami na pobočjih in visokimi gorami."),
    ]),
    R("Svet 1", [
        Q(SVET, 2, "Obkrožite črki pred pravilnima trditvama o prsteh Avstralije.",
          ["(1) A", "(1) B"],
          izbire=["Severna območja Avstralije prekrivajo rdečkasto rumene prsti vročih in vlažnih predelov.",
                  "Na jugozahodu so značilne prsti, ki nastajajo v sredozemskem podnebju.",
                  "V puščavski notranjosti prsti z namakanjem postanejo rodovitne, saj imajo veliko humusa.",
                  "Na jugu je več padavin, zato so značilne sive sprane prsti."]),
        Q(SVET, 1, """Slika 3 prikazuje območje v Afriki med ekvatorjem in severnim povratnikom. Imenujte skupino naravnega rastlinstva, ki prevladuje na območjih južno od pokrajine, ki je prikazana na sliki 3.

Skupina naravnega rastlinstva: ______""",
          ["(1) ena od: tropski deževni / vlažni gozd / tropski svetli gozd / ekvatorialni gozd"],
          slika="Slika 3: fotografija savane – visoka suha trava, posamezna drevesa (akacije) in nosorog."),
        Q(SVET, 3, """Imenujte prevladujočo skupino naravnega rastlinstva in prevladujočo skupino (tip) prsti na območju, ki je na sliki 15 v barvni prilogi označeno s črko A. Opišite značilnosti te prsti, na katero je odločilno vplivalo naravno rastlinstvo tega območja.

Skupina naravnega rastlinstva: ______
Tip prsti: ______
Opis: ______""",
          ["(1) ena od: (visokotravna) stepa / stepsko (rastlinstvo)",
           "(1) ena od: černozemi / černozjom / črnica / črne prsti / prsti stepskih območij / kambisoli / rjave prsti",
           "(1) ena od: veliko humusa / debel / globok humusni horizont / veliko organske snovi / velika rodovitnost / "
           "veliko hranil / debel / globok A-horizont / črna / temnejša barva prsti"],
          slika="Slika 15 (barvna priloga): zemljevid skupin prsti na svetu (obrnjen). A je v Južni Ameriki v pampi "
                "(Argentina), B je ozek pas južno od Sahare (Sahel)."),
        Q(SVET, 2, "Pojasnite vpliv na sliki 4 prikazanega Brazilskega morskega toka na značilnosti rastlinstva, če bi "
                   "tekel v nasprotni smeri.",
          ["(2) ena od:",
           "• Zaradi hladnega morskega toka / manjše količine padavin bi uspevalo puščavsko / sušoljubno rastlinstvo.",
           "• Zaradi manjše vlage bi uspevalo manj bujno rastlinstvo.",
           "• Zaradi manjše količine padavin bi bilo puščavsko rastlinstvo …"],
          dodatno=POJ2,
          slika="Slika 4: nemi zemljevid Južne Amerike s puščico ob vzhodni obali, ki teče od ekvatorja proti jugu "
                "(topli Brazilski tok)."),
        Q(SVET, 2, """Imenujte pokrajino, ki leži južno od Sahare in je na sliki 15 v barvni prilogi označena s črko B. Pojasnite vpliv kmetijstva na prsti v tej pokrajini.

Ime pokrajine: ______
Pojasnitev: ______""",
          ["(1) Sahel",
           "(1) ena od:", "• Zaradi pretirane paše živine se prsti počasneje obnavljajo.",
           "• Zaradi odstranitve rastlinstva je prst podvržena eroziji / je prst sušnejša.",
           "• Živali pojedo rastline s koreninami vred, zato se zmanjša organski del / manj humusa / manjše rahljanje "
           "prsti.",
           "• Zaradi paše živine prsti postanejo zbite.", "• Pretirana paša pospešuje dezertifikacijo.",
           "• Namakalno poljedelstvo povzroča zaslanjevanje prsti.",
           "• Zaradi poljedelstva se prsti izčrpavajo / poveča se erozija prsti …"],
          dodatno=POJ1),
    ]),
    R("Svet 2", [
        Q(SVET, 2, """Iz podatkov na sliki 16 v barvni prilogi, ki prikazuje pridelovanje hrane in zaposlene v kmetijstvu, pred vsako trditvijo napišite ime države, na katero se nanaša trditev.

______ Južnoameriška država z najvišjim deležem pridelane kave v svetovni proizvodnji.
______ Azijska država, katere delež zaposlenih v kmetijstvu se giblje pod 5 %.
______ Afriška država z največjo pridelavo čaja.""",
          ["(2) Brazilija; Japonska / Izrael / Tajvan / Kuvajt / Katar / Libanon / Brunej; Kenija"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve ali eno 1 točka.",
          slika="Slika 16 (barvna priloga): zemljevid sveta z deležem zaposlenih v kmetijstvu po državah in znaki za "
                "glavne pridelke (kava, čaj, kakav, žita …), velikimi po deležu v svetovni pridelavi."),
        Q(SVET, 2, """Slika 5 prikazuje delež porabljenih gnojil v svetu leta 2014. Opišite dva vzroka za stanje v porabi gnojil na območju Azije.

1 ______
2 ______""",
          ["(2) dve od:", "• ima največ (kmečkega) prebivalstva", "• mora pridelati veliko hrane",
           "• je največja / ima največ obdelovalnih površin", "• manjša ozaveščenost ljudi / kmetovalcev",
           "• odsotna / slabša okoljska zakonodaja / odsotnost okoljskih omejitev", "• zelena revolucija",
           "• želja po večjem pridelku / dohodku", "• je največja izvoznica hrane"],
          slika="Slika 5: tortni diagram porabe gnojil 2014 po celinah: Azija okoli 58 %, Amerika okoli 25 %, Evropa "
                "okoli 12 %, Afrika in Oceanija po nekaj odstotkov."),
        Q(SVET, 2, """Imenujte prevladujočo obliko kmetijstva na območjih s podzemno vodo v Avstraliji. Opišite vzrok za možnost razvoja kmetijstva v notranjosti Avstralije le na območjih z dostopom do podzemne vode.

Oblika kmetijstva: ______
Opis: ______""",
          ["(1) ena od: ekstenzivna živinoreja / govedoreja / ekstenzivna ovčereja / pašna živinoreja / pašništvo",
           "(1) ena od:", "• ni (stalno) tekočih / površinskih voda / je areično območje", "• občasno tekoče vode",
           "• suše / sušno podnebje / puščavsko podnebje / ni padavin / malo padavin",
           "• (podzemna voda) je edini vir vode"]),
        Q(SVET, 2, """Sliki 6 in 7 prikazujeta deset najpomembnejših izvoznih artiklov Kube in Venezuele. Izpišite številko slike, ki predstavlja najpomembnejše izvozne artikle Kube, in pojasnite vzrok za prevladujoč izvozni artikel Kube.

Številka slike: ______
Pojasnitev: ______""",
          ["(1) 6",
           "(1) ena od:",
           "• Ker Kuba leži v tropskem pasu / ima savansko podnebje, uspeva tobak.",
           "• Zaradi kolonialne preteklosti / nekdanje plantažne usmeritve / tradicije je še vedno usmerjena v "
           "kmetijstvo / pridelavo tobaka / v izvoz tobaka.",
           "• Ker (Kuba) nima drugih naravnih virov, je še vedno usmerjena v kmetijstvo.",
           "• Ker je bila (Kuba) dolgo izolirana, se je počasneje gospodarsko razvijala.",
           "• Zaradi visoke kakovosti / prepoznavnosti tobačnih izdelkov je veliko povpraševanje po tobaku …"],
          dodatno=POJ1,
          slika="Slika 6: stolpčni graf izvoza: tobak in tobačni izdelki okoli 17 %, sladkor okoli 13 %, nikelj okoli "
                "10 %, sledijo alkoholne pijače, rude, ribe, železo, les, farmacevtski izdelki. Slika 7: fosilna "
                "goriva in nafta skoraj 90 %, drugi artikli le po nekaj odstotkov."),
        Q(SVET, 2, "Z opisom vzroka in posledice pojasnite vpliv krčenja amazonskega gozda na lastnosti prsti v tej "
                   "pokrajini.",
          ["(2) ena od:",
           "• Ker je manj organskih snovi, je manj humusa / ima prst manj hranljivih snovi / je prst manj rodovitna.",
           "• Zaradi povečane erozije se prst tanjša / pride do degradacije prsti.",
           "• Zaradi odstranitve rastlin / hitrejšega odtoka vode se zmanjša stopnja vlažnosti prsti / je prst bolj "
           "izsušena.",
           "• Ker korenine ne zadržujejo več vode, se zmanjša stopnja vlažnosti prsti.",
           "• Zaradi strojnega obdelovanja postanejo prsti bolj zbite / se spremeni struktura prsti."],
          dodatno=POJ2),
    ]),
    R("Evropa 1", [
        Q(EVR, 2, """S pomočjo slike 8 imenujte zahodnoevropsko reko, ki je označena s črko A, in zaliv, ki je označen s črko B.

A (reka): ______
B (zaliv): ______""",
          ["(1) A: Loara", "(1) B: Biskajski (zaliv)"],
          slika="Slika 8: nemi zemljevid Francije in Britanskega otočja; A je reka v osrednji Franciji, ki teče proti "
                "zahodu v Atlantik, B zaliv ob zahodni obali Francije in severni Španiji."),
        Q(EVR, 2, """Od štirih navedenih trditev o Delta projektu na Nizozemskem sta dve napačni. Zapišite ju pravilno.

Ena od treh rek, ki so oblikovale delto na Nizozemskem, je reka Laba.
Na celotni nizozemski obali so zgradili protipoplavne zapornice.
Z Delta projektom so odpravili nevarnost pred poplavami.
Naravnogeografski vzrok za poplavno ogroženost jugozahodne Nizozemske je poleg vodovja in podnebja tudi relief.

1 ______
2 ______""",
          ["(1) Prva trditev, ena od: Ena od večjih rek, ki so oblikovale delto na Nizozemskem, je Ren / Šelda / Maas. / "
           "Ena od rek, ki so oblikovale delto na Nizozemskem, ni reka Laba.",
           "(1) Druga trditev, ena od: Na ustjih / izlivih rek (Rena, Šelde, Maasa) / na delu nizozemske obale so "
           "zgradili protipoplavne zapornice. / Na celotni nizozemski obali niso zgradili protipoplavnih zapornic. / "
           "Na celotni nizozemski obali so zgradili nasipe."]),
        Q(EVR, 2, """Slika 9 prikazuje slanost Sredozemskega morja. V prazen kvadrat v legendi vpišite enoto, s katero je izražen delež soli v morju, in opišite podnebni vzrok za višjo slanost vzhodnega dela Sredozemskega morja v primerjavi z zahodnim delom.

Opis: ______""",
          ["(1) ‰ / v promilih / g/l / g/kg",
           "(1) ena od:", "• pogostejše spuščanje / adiabatno segrevanje ozračja", "• višji zračni tlak",
           "• višje temperature", "• večje izhlapevanje", "• manj padavin"],
          dodatno="Upoštevamo tudi rešitve, ki opisujejo vzrok za nižjo slanost zahodnega dela Sredozemskega morja.",
          slika="Slika 9: zemljevid slanosti Sredozemskega morja s prazno enoto v legendi (razredi od pod 10 do nad 39) "
                "in morskimi tokovi; slanost narašča od Gibraltarja proti vzhodu."),
        Q(EVR, 2, """S pomočjo slike 17 v barvni prilogi imenujte državo z največjim deležem hidroenergije v Jugovzhodni Evropi in opišite vpliv reliefa na velik hidroenergetski potencial rek na območju, ki je na sliki označeno s črko A.

Država: ______
Opis: ______""",
          ["(1) Albanija",
           "(1) ena od:", "• visoka nadmorska višina / visoko gorovje", "• visok naklon", "• velik padec / strmec rek",
           "• velik pretok rek (v večjem delu leta) / bolj vodnate reke", "• orografske padavine",
           "• taljenje ledenikov / snega", "• velika reliefna energija"],
          slika="Slika 17 (barvna priloga): zemljevid Evrope s pomembnejšimi območji pridobivanja hidroenergije in "
                "tortnimi diagrami deleža hidroenergije po državah; A kaže na Alpe."),
        Q(EVR, 2, """Imenujte morje v Srednji Ameriki, iz katerega morski tok teče preko Atlantika proti Zahodni Evropi, in pojasnite vpliv tega toka na letno temperaturno amplitudo obalnih območij tega dela Evrope.

Morje: ______
Pojasnitev: ______""",
          ["(1) Karibsko (morje)",
           "(1) ena od:",
           "• Letna temperaturna amplituda obalnih območij Zahodne Evrope je manjša zato, ker je Severnoatlantski tok "
           "topel / ker pozimi segreva ozračje.",
           "• Ker je Severnoatlantski tok topel, so zimske temperature višje, zato je letna temperaturna amplituda "
           "manjša."],
          dodatno=POJ1),
    ]),
    R("Evropa 2", [
        Q(EVR, 2, """Pred vsako trditvijo napišite ime evropske države, ki jo opisuje trditev.

______ Država ima štiri uradne jezike in velja za zgleden primer večjezične in večkulturne družbe.
______ Delež pripadnikov muslimanske vere je med najvišjimi v Evropi. Država je narodnostno in versko razdeljena na tri dele.""",
          ["(1) Švica", "(1) Bosna in Hercegovina / BiH"]),
        Q(EVR, 2, """Dopolnite trditve tako, da k vsakemu območju pripišete prevladujočo krščansko vero.

V Jugovzhodni Evropi prevladuje ______.
V Skandinaviji, Veliki Britaniji in večjem delu Nemčije prevladuje ______.""",
          ["(1) pravoslavna (vera) / pravoslavje", "(1) protestantizem / protestantska (vera)"]),
        Q(EVR, 2, """Na sliki 10 so s črkami označene tri države. K vsaki črki pripišite prevladujočo jezikovno skupino v državi.

A: ______
B: ______
C: ______""",
          ["(2) A: ugrofinska; B: romanska; C: slovanska"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve ali eno 1 točka.",
          slika="Slika 10: nemi zemljevid Evrope s tremi državami: A je Madžarska, B Romunija, C Bolgarija oziroma Srbija."),
        Q(EVR, 2, """S pomočjo podatkov v preglednici izračunajte in v preglednico vpišite število prebivalstva na Hrvaškem ter opišite vzrok za nizko gostoto prebivalstva na Norveškem.

Država | Gostota prebivalstva (preb./km²) | Velikost (km²) | Št. prebivalstva
Hrvaška | 73 | 56 594 | ______
Norveška | 14 | |

Opis: ______""",
          ["(1) 4 131 362 (upoštevajo se rešitve med 4,1 in 4,2 milijona)",
           "(1) ena od:", "• hladno podnebje / nizke temperature", "• prevladuje zmerno hladno podnebje",
           "• malo ravnega sveta", "• gorat / hribovit / razgiban relief", "• lega na severu"]),
        Q(EVR, 2, "Na sliki 11 je prikazana starostna piramida Kosova. Pojasnite vzrok za padec števila prebivalstva v "
                  "kategorijah mlajših od 10 let.",
          ["(2) ena od:",
           "• Z izseljevanjem mladih v tujino se zmanjšuje rodnost.",
           "• Zaradi gospodarske krize je sledil upad rodnosti.",
           "• Negotovo gospodarsko okolje mlade sili v izseljevanje.",
           "• Zaradi slabše gospodarske razvitosti je močno izseljevanje / se zmanjšuje rodnost.",
           "• Zaradi dviga izobrazbe se zmanjša rodnost.",
           "• Zaradi dviga izobrazbe je vpliv vere / tradicije manjši.",
           "• Zaradi dviga izobrazbe se uveljavlja načrtovanje družine."],
          dodatno=POJ2,
          slika="Slika 11: starostna piramida Kosova: najširša je pri starosti 10–24 let, pri mlajših od 10 let se "
                "oži, proti vrhu se hitro tanjša."),
    ]),
]

RAZ1 = {
    1: "Obča geografija proučuje posamezne pojave (podnebje, relief, prebivalstvo …) na vsej Zemlji. Vse dejavnike na "
       "določenem območju proučuje regionalna geografija.",
    2: "Riaška obala je nastala, ko je dvig morske gladine (in ugrezanje) zalil ustja rek, ki tečejo pravokotno na "
       "obalo – zato je B napačna. Ob riasih ni obsežnih nižavij, obala je visoka, zato je F napačna.",
    3: "Lokast nasip prek doline na mestu nekdanjega čela ledenika je čelna morena. Največ moren je nastalo v "
       "pleistocenu (kvartar), v ledenih dobah.",
    4: "Na sliki je ozka V-dolina. Reka v gorah teče hitro z velikim strmcem in vrezuje strugo navzdol (globinska "
       "erozija), pobočja pa se ob tem krušijo.",
    5: "Visoke gore s terasami so Andi (D). Nastali so, ko se oceanska plošča Nazca podriva pod Južnoameriško ploščo: "
       "kamnine so se nagubale in dvignile v mlado gorstvo. Za 2 točki poveži premik plošč z nastankom gora.",
    6: "Na severu Avstralije je vroče in vlažno, zato so tam rdeče in rumene prsti tropskih območij (A). Jugozahod ima "
       "sredozemsko podnebje in sredozemske prsti (B). Puščavske prsti imajo malo humusa, sive sprane prsti pa niso "
       "značilne za jug.",
    7: "Na sliki je savana. Južno od savane, proti ekvatorju, je več padavin, zato tam raste tropski deževni (vlažni) "
       "gozd.",
    8: "A je v argentinski pampi: visokotravna stepa s černozjomom. Trave vsako leto odmrejo in dajo veliko humusa, "
       "zato je prst temna, globoka in rodovitna.",
    9: "Brazilski tok je topel in ob vzhodni obali povečuje izhlapevanje in padavine, zato raste bujen gozd. Če bi "
       "tok tekel v nasprotni smeri, bi bil hladen: padavin bi bilo manj in rastlinstvo bi bilo puščavsko, sušeljubno.",
    10: "B je Sahel. Pretirana paša in krčenje rastlinja izpostavita prst eroziji, ta se izsuši in zbije, kar pospeši "
        "dezertifikacijo. Pojasni vzrok in posledico.",
    11: "Največ kave v Južni Ameriki pridela Brazilija. Pod 5 % zaposlenih v kmetijstvu ima npr. Japonska. Največ čaja "
        "v Afriki pridela Kenija.",
    12: "Azija ima največ prebivalcev in obdelovalnih površin ter mora pridelati največ hrane; zelena revolucija je "
        "uvedla umetna gnojila, okoljske omejitve pa so šibke. Zato porabi več kot polovico gnojil sveta.",
    13: "V notranjosti Avstralije je preveč suho za poljedelstvo, stalnih rek ni, zato sta mogoči le ekstenzivna "
        "paša goveda in ovac na območjih, kjer je arteška (podzemna) voda za napajanje.",
    14: "Na sliki 6 so tobak, sladkor in nikelj – to je Kuba (slika 7 je naftna Venezuela). Tobak uspeva v tropskem "
        "podnebju, gojijo ga po kolonialni plantažni tradiciji, kubanske cigare pa so svetovno znane.",
    15: "Ob krčenju gozda ni več listja in korenin: prst izgubi humus in hranila, nalivi jo izpirajo in odnašajo, "
        "zato postane tanka, revna in izsušena.",
    16: "Reka A v osrednji Franciji je Loara, zaliv B med Francijo in Španijo je Biskajski zaliv.",
    17: "Delto na Nizozemskem so oblikovali Ren, Maas in Šelda, ne Laba. Zapornice so zgradili le na ustjih teh rek "
        "(delta projekt), ne na celotni obali, kjer so nasipi.",
    18: "Slanost se meri v promilih (‰). Vzhodno Sredozemlje je toplejše, ima več sonca, manj padavin in višji zračni "
        "tlak, zato voda bolj izhlapeva in je bolj slana.",
    19: "Največji delež hidroenergije v Jugovzhodni Evropi ima Albanija. V Alpah (A) imajo reke velik padec in veliko "
        "vode zaradi orografskih padavin ter taljenja snega in ledenikov, zato je potencial velik.",
    20: "Zalivski tok izvira v Karibskem morju in Mehiškem zalivu. Kot topel Severnoatlantski tok pozimi greje zahodno "
        "Evropo, zato so zime mile in letna temperaturna amplituda je majhna.",
    21: "Štiri uradne jezike (nemščino, francoščino, italijanščino, retoromanščino) ima Švica. Bosna in Hercegovina "
        "ima velik delež muslimanov ter je narodnostno in versko razdeljena (Bošnjaki, Srbi, Hrvati).",
    22: "V Jugovzhodni Evropi prevladuje pravoslavje (Srbija, Bolgarija, Romunija, Grčija). V Skandinaviji, Veliki "
        "Britaniji in severni Nemčiji prevladuje protestantizem.",
    23: "Na Madžarskem (A) govorijo ugrofinski jezik, v Romuniji (B) romanski, v državi C pa slovanski jezik.",
    24: "Število prebivalcev = gostota × površina = 73 × 56 594 ≈ 4,13 milijona. Norveška ima malo prebivalcev na km², "
        "ker je gorata, ima malo ravnega sveta in hladno podnebje na severu.",
    25: "Na Kosovu je bilo nekoč zelo veliko rojstev, v zadnjem desetletju pa se rodnost zmanjšuje: mladi se zaradi "
        "slabih gospodarskih razmer izseljujejo, z višjo izobrazbo pa ljudje načrtujejo manj otrok.",
}

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 2: Obča geografija – Geografija Slovenije
# ---------------------------------------------------------------------------------------------------------------
POLA2 = [
    R("Obča", [
        Q(OBCA, 1, "Napišite vejo geografije, v katero uvrščamo geografijo naselij.",
          ["(1) ena od: družbena (geografija) / obča (geografija) / družbenogeografska (veja)"]),
        Q(OBCA, 2, """Imenujte osrednji del mesta v razvitih državah, ki ga prikazuje slika 1, in obkrožite prevladujočo mestno funkcijo, ki je značilna za ta del mesta.

Del mesta: ______
FUNKCIJA: stanovanjska · upravna · obrtna · izobraževalna""",
          ["(1) ena od: središče / center (mesta) / poslovno središče / downtown / CBD / city / mestno jedro",
           "(1) upravna"],
          slika="Slika 1: fotografija ulice med nebotičniki v središču velikega ameriškega mesta."),
        Q(OBCA, 2, """K vsakemu opisu v preglednici napišite ustrezno vrsto prometa.

Opis | Vrsta prometa
Gre za varno, ekonomično in udobno vrsto prometa, ki je primerna za daljše razdalje. Onesnaževanje okolja je glede na veliko količino prepeljanega tovora manjše, kot je pri drugih vrstah prometa. Gradnja prometne infrastrukture za to vrsto prometa se v sedanjosti počasi ustavlja, v razvitih državah pa se pomen tega prometa povečuje. | ______
Prednost te vrste prometa je v preprostem in zanesljivem transportu velikanske količine snovi po kopnem, ponekod tudi pod morjem, na velike razdalje. Pomanjkljivost pa so veliki začetni stroški in počasna gradnja infrastrukture. | ______""",
          ["(1) železniški", "(1) ena od: cevovodi / naftovodi / plinovodi"]),
        Q(OBCA, 2, """Graf na sliki 2 prikazuje naraščanje deleža urbanega prebivalstva v nekaterih državah sveta. Imenujte državo, v kateri se je delež urbanega prebivalstva med letoma 1980 in 2016 najbolj povečal, in opišite gospodarski vzrok za to.

Država: ______
Vzrok: ______""",
          ["(1) Kitajska",
           "(1) ena od:", "• hitra gospodarska rast", "• razvoj industrije / industrializacija",
           "• nastanek posebnih gospodarskih / ekonomskih con", "• razglasitev odprtih mest / razvoj mest ob obali",
           "• več delovnih mest / možnost zaposlitve", "• razvoj terciarnih dejavnosti", "• gradnja mestne infrastrukture",
           "• gradnja stanovanj", "• deagrarizacija"],
          slika="Slika 2: črtni graf deleža urbanega prebivalstva 1900–2016 za Japonsko, ZDA, Slovenijo, svet, Indijo in "
                "Kitajsko. Kitajska krivulja po letu 1980 strmo naraste z okoli 20 % na okoli 57 %."),
        Q(OBCA, 1, "Pojasnite vpliv morskega prometa na namestitev industrije.",
          ["(1) ena od:",
           "• Industrijske obrate / rafinerije gradijo blizu pristanišč / obal, ker so odvisni od uvoza surovin / "
           "energijskih virov.",
           "• Industrijske objekte gradijo ob pristaniščih / obalah zaradi lažjega izvoza.",
           "• Zaradi zmanjšanja stroškov prevoza v notranjost države postavljajo industrijske objekte ob obali."],
          dodatno=POJ1),
        Q(OBCA, 2, """Sliki 9 in 10 v barvni prilogi prikazujeta dve različni turistični pokrajini. Pojasnite vpliv turizma na razvoj kmetijstva na območju, ki ga prikazuje slika 9, in vpliv podnebnih sprememb na razvoj turizma v pokrajini, prikazani na sliki 10.

Pojasnitev (slika 9): ______
Pojasnitev (slika 10): ______""",
          ["(1) slika 9, ena od:",
           "• Zaradi turistične infrastrukture (hotelov, kopališč, parkirišč) so pozidali kmetijska zemljišča.",
           "• Zaradi zaposlovanja v turizmu se je zmanjšal delež kmečkega prebivalstva / so opuščali kmetijstvo / so "
           "se zarasle kmetijske površine.",
           "• Zaradi vse večjega števila turistov se je povečala potreba po hrani / pridelava hrane / se je "
           "kmetijstvo specializiralo / se kmetijstvo ne opušča.",
           "(1) slika 10, ena od:",
           "• Zaradi segrevanja ozračja / taljenja ledenikov se bo gladina oceanov (morij) dvignila, kar pomeni "
           "nevarnost za turistična naselja tik ob obali.",
           "• Zaradi vse višjih temperatur so ogrožene mnoge živalske in rastlinske vrste, kar negativno vpliva na "
           "razvoj turizma / turistične ponudbe.",
           "• Zaradi pogostejših neviht, neurij in tropskih viharjev se bo vse manj turistov odločilo za obisk "
           "tropskih otokov."],
          dodatno="Za dve pojasnitvi 2 točki, za eno pojasnitev ali dva opisa 1 točka, za samo opis 0 točk.",
          slika="Slika 9 (barvna priloga): letalski posnetek termalnega kopališča s kampom ob reki sredi njiv (Terme "
                "Ptuj). Slika 10: bungalovi na kolih nad turkiznim morjem ob nizkem tropskem otoku (Maldivi)."),
    ]),
    R("Slovenija 1", [
        Q(SLO, 2, """Kraj s podnebnimi značilnostmi, prikazanimi v klimogramu na sliki 3, leži v Predalpskih pokrajinah. Obkrožite pokrajino, v kateri je ta kraj, in s pomočjo slike 3 napišite povprečno letno temperaturno amplitudo v njem.

LEGA KRAJA V PREDALPSKIH POKRAJINAH SLOVENIJE: Zahodne predalpske pokrajine · Ljubljanska kotlina · Severovzhodne predalpske pokrajine
Povprečna letna temperaturna amplituda: ______""",
          ["(1) Severovzhodne predalpske pokrajine", "(1) med 19 in 21 °C"],
          slika="Slika 3: klimogram (1233 mm): temperatura od okoli −1 °C januarja do okoli 19 °C julija; padavine "
                "z viškom poleti (junij–avgust, okoli 150 mm)."),
        Q(SLO, 2, """Imenujte dva podnebna elementa, katerih stanje lahko ugotovimo s pomočjo slike 11 v barvni prilogi.

1 ______
2 ______""",
          ["(2) dve od:", "• temperatura / Sončevo sevanje in temperatura",
           "• vlaga / vlaga v ozračju / vlaga in padavine / padavine", "• (zračni) tlak / tlak in vetrovi / vetrovi"],
          slika="Slika 11 (barvna priloga): vremenska napoved za Slovenijo 26. 2. 2018 zjutraj: temperature od −4 do −19 "
                "°C, sončno in delno oblačno; na jugozahodu (A, na Primorskem) so narisane puščice vetra."),
        Q(SLO, 2, """Imenujte vremenotvorno središče, ki najpogosteje povzroča vremensko stanje v Sloveniji, prikazano na sliki 11 v barvni prilogi, ter imenujte eno reliefno obliko, v kateri lahko ob taki vremenski situaciji pričakujemo najnižje temperature.

Vremenotvorno središče: ______
Reliefna oblika: ______""",
          ["(1) ena od: sibirski anticiklon / sibirski maksimum / vzhodnoevropski anticiklon / maksimum",
           "(1) ena od: kotlina / dolina / podolje / ravnina / nižina / kraško polje / uvala / vrtača / konta …"]),
        Q(SLO, 2, """Imenujte veter, ki se pojavi na območju, ki je na sliki 11 v barvni prilogi označeno s črko A, in pojasnite vzrok za nastanek vetra ob taki vremenski situaciji v Sloveniji.

Ime vetra: ______
Pojasnitev: ______""",
          ["(1) burja",
           "(1) ena od:",
           "• Nad celino je višji zračni tlak, zato veter / burja piha proti morju / JZ / Z.",
           "• Zaradi nižjega zračnega tlaka nad morjem piha veter / burja s celine / s SV / z V.",
           "• Ker je celina ohlajena, je nad njo visok zračni tlak.",
           "• Zaradi velikih temperaturnih razlik med celino in morjem so razlike v zračnem tlaku.",
           "• Veter / burja piha s celine proti morju, ker je nad morjem nižji zračni tlak / nad celino višji zračni "
           "tlak …"],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk."),
        Q(SLO, 2, "Pojasnite vpliv geografske širine na pogostejše padavine v Obsredozemskih pokrajinah v hladni polovici "
                  "leta.",
          ["(2) ena od:",
           "• Območja zmerno toplega pasu / zmernih / srednjih geografskih širin pridejo v hladni polovici leta pod vpliv "
           "potujočih ciklonov / depresij.",
           "• V hladni polovici leta / pozimi se polarna fronta pomakne proti jugu / nad Sredozemlje / nad območje 45° "
           "geografske širine, zato so cikloni pogostejši.",
           "• Zaradi premika polarne fronte proti jugu pridejo potujoči cikloni do subtropskega pasu / Sredozemlja …",
           "• Obsredozemske pokrajine so blizu Genovskega zaliva, kjer se v hladni polovici leta pogosto oblikuje "
           "sredozemski / genovski ciklon."],
          dodatno=POJ2),
    ]),
    R("Slovenija 2", [
        Q(SLO, 2, """K naseljem pripišite gospodarsko panogo, ki je na teh območjih še vedno zelo pomembna gospodarska dejavnost. Vsako gospodarsko panogo lahko zapišete le enkrat. Izbirajte med: energetika, proizvodnja letal, farmacevtska industrija, elektrotehnična industrija, železarstvo.

Šoštanj: ______
Idrija: ______
Novo mesto: ______
Jesenice: ______""",
          ["(2) Šoštanj: energetika; Idrija: elektrotehnična industrija; Novo mesto: farmacevtska industrija; "
           "Jesenice: železarstvo"],
          dodatno="Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka."),
        Q(SLO, 2, """Imenujte energijski vir, ki je vplival na razvoj krajev »Črnega revirja«, in gospodarsko panogo, ki se je razvila na podlagi tega vira.

Energijski vir: ______
Gospodarska panoga: ______""",
          ["(1) premog / rjavi premog",
           "(1) ena od: rudarstvo / premogovništvo / industrija / promet / energetika"]),
        Q(SLO, 2, """Pri posamezni industrijski panogi v pripisanem kraju obkrožite razmestitveni dejavnik, ki je odločilno vplival na njen nastanek.

ŽIVILSKA INDUSTRIJA (Murska Sobota): promet · surovina · delovna sila
TEKSTILNA INDUSTRIJA (Sevnica): tržišče · surovina · delovna sila
LESNA INDUSTRIJA (Slovenj Gradec): tržišče · surovina · energijski vir""",
          ["(2) živilska industrija (Murska Sobota): surovina; tekstilna industrija (Sevnica): delovna sila; lesna "
           "industrija (Slovenj Gradec): surovina"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka."),
        Q(SLO, 2, "Z opisom vzroka in posledice pojasnite en vpliv podnebnih sprememb na porabo električne energije v "
                  "Sloveniji pozimi.",
          ["(2) Zaradi toplejših / milejših zim / višjih temperatur (pozimi) / dviga temperatur / globalnega segrevanja "
           "bo pozimi manjša poraba elektrike za ogrevanje."],
          dodatno=POJ2),
        Q(SLO, 2, "S pomočjo slike 12 v barvni prilogi pojasnite vzrok za nizek vetrni potencial območja, označenega s "
                  "črko A.",
          ["(2) Ker območje leži v kotlini, ta ni prevetrena / je hitrost vetra majhna / je v zavetrju."],
          dodatno=POJ2,
          slika="Slika 12 (barvna priloga): zemljevid povprečne hitrosti vetra v Sloveniji z označenimi potencialno "
                "primernimi območji za vetrne elektrarne (večinoma na grebenih in planotah na jugozahodu); A je v "
                "Ljubljanski kotlini, kjer je hitrost vetra najmanjša."),
    ]),
    R("Slovenija – pokrajine 1", [
        Q(POK, 1, "Med naštetimi vodotoki v Obsredozemskih pokrajinah obkrožite tistega, ki v večjem delu svojega toka "
                  "ne teče po flišnih pokrajinah.\n\nVipava · Rižana · Soča · Dragonja",
          ["(1) Soča"]),
        Q(POK, 2, """K opisom v preglednici pripišite ime ustrezne Obsredozemske pokrajine.

Ime Obsredozemske pokrajine | Opis
______ | Pokrajina z najbolj narodnostno mešanim prebivalstvom.
______ | Pokrajina je planotasta in sega do Tržaškega zaliva.""",
          ["(1) ena od: Slovenska Istra / Koprska brda / Koprsko primorje / Koprsko gričevje / Šavrinska brda / Obala",
           "(1) Kras"]),
        Q(POK, 3, """Slike 4, 5 in 6 prikazujejo kamninsko zgradbo treh različnih slovenskih pokrajin. Napišite številko slike, ki prikazuje kamninsko zgradbo Goriških brd. Imenujte geološko obdobje nastanka prevladujoče kamnine v Goriških brdih in obkrožite osnovno reliefno obliko v tej pokrajini.

Številka slike: ______
Geološko obdobje nastanka kamnine: ______
OSNOVNA RELIEFNA OBLIKA: gričevje · planota · hribovje""",
          ["(1) 5", "(1) ena od: eocen / terciar / kenozoik", "(1) gričevje"],
          slika="Slike 4–6: stolpčni grafi deležev kamnin. Na sliki 4 prevladujejo metamorfne kamnine, nekaj je "
                "globočnin. Na sliki 5 prevladuje fliš (okoli 60 %), nekaj je apnenca. Na sliki 6 prevladujejo glina, "
                "melj in pesek."),
        Q(POK, 2, "Slika 13 v barvni prilogi prikazuje spremembo rabe tal (zemljiških kategorij) na Krasu med letoma 1825 "
                  "in 2002. Z opisom vzroka in posledice pojasnite spremembo ene zemljiške kategorije. Izbirajte med: "
                  "gozd, travniki in pašniki, njive.",
          ["(2) ena od:",
           "• Zaradi pogozdovanja / ogozdovanja / zaraščanja se je delež gozda povečal.",
           "• Zaradi opuščanja kmetijstva / živinoreje se je zmanjšal delež travnikov (in pašnikov) / povečal delež "
           "gozda / se je začelo ogozdovanje.",
           "• Zaradi depopulacije / deagrarizacije se je zmanjšal delež njiv / delež travnikov in pašnikov / povečal "
           "delež gozda …"],
          dodatno=POJ2,
          slika="Slika 13 (barvna priloga): črtni graf rabe tal na Krasu 1825–2002 (ha): travniki in pašniki padejo z "
                "okoli 27 000 na okoli 10 000 ha, gozd naraste s okoli 6000 na okoli 26 000 ha, njive in vrtovi upadejo."),
        Q(POK, 2, "Sliki 14 in 15 v barvni prilogi prikazujeta spremembo rabe tal v delu Vipavske doline med letoma 1975 "
                  "in 2012. Vzrok za spremembe so bile obsežne melioracije, to so posegi osuševanja ali namakanja. "
                  "Pojasnite vpliv melioracij na okolje.",
          ["(2) ena od:",
           "• Zaradi poseka žive meje / gozda je prst bolj izpostavljena (vetrni) eroziji / vetru / burji.",
           "• Zaradi zmanjšanja travniških površin / povečanja njivskih površin / regulacije vodotokov se je zmanjšala "
           "biotska pestrost / so živali (in rastline) izgubile svoj življenjski prostor.",
           "• Zaradi večjega deleža njiv je močnejša erozija.",
           "• Zaradi spremembe rabe tal je hitrejše odtekanje vode / se zniža nivo podtalnice.",
           "• Zaradi intenzivnega kmetijstva / rabe tal je večje onesnaževanje vodovja.",
           "• Zaradi manjšega deleža mokrišč je manjša samočistilnost voda / je večja poplavna ogroženost."],
          dodatno=POJ2,
          slika="Sliki 14 in 15 (barvna priloga): zemljevida rabe tal Ajdovskega polja. Leta 1975 so prevladovali "
                "travniki in mokrotne površine z mrežo jarkov ob vijugastem potoku; leta 2012 je potok reguliran, "
                "prevladujejo velike njive."),
    ]),
    R("Slovenija – pokrajine 2", [
        Q(POK, 2, """Imenujte pokrajini, ki sta na sliki 7 označeni s črkama A in B.

A: ______
B: ______""",
          ["(1) A: Goričko", "(1) B: Porabje"],
          slika="Slika 7: zemljevid severovzhodne Slovenije in obmejnega dela Madžarske; A je gričevje na skrajnem "
                "severovzhodu Slovenije, B območje onkraj meje na Madžarskem."),
        Q(POK, 2, """Na sliki 16 v barvni prilogi, ki prikazuje geološko karto dela Obpanonskih pokrajin, sta s črkama C in D označeni dve pokrajini. Izpišite črko pokrajine, v kateri prevladuje gričevje, in geološko dobo nastanka kamnin, iz katerih so zgrajena nižavja v Obpanonskih pokrajinah.

Gričevje: ______
Geološka doba: ______""",
          ["(1) C", "(1) ena od: kenozoik / kvartar / pleistocen / holocen"],
          slika="Slika 16 (barvna priloga): geološka karta severovzhodne Slovenije: C v rumenem območju terciarnih "
                "kamnin (Slovenske gorice), D na ravnini ob Dravi."),
        Q(POK, 2, """Preglednico dopolnite tako, da k posamezni pokrajini dopišete ime prevladujoče kamnine ali prsti.

Pokrajina | Kamnine | Prsti
Dravsko-Ptujsko polje | prod in pesek | ______
Vzhodna Krška kotlina | ______ | evtrične rjave prsti""",
          ["(1) Dravsko-Ptujsko polje: distrične rjave prsti", "(1) Vzhodna Krška kotlina, ena od: prod in pesek / prod"]),
        Q(POK, 2, "Pojasnite negativen vpliv primarne gospodarske dejavnosti, značilne za Obpanonske pokrajine, na "
                  "vodovje.",
          ["(2) ena od:",
           "• Zaradi intenzivnega kmetijstva / kemizacije se onesnažuje talna voda / se onesnažujejo površinske vode.",
           "• Zaradi intenzivnega kmetijstva / namakanja kmetijskih površin se znižuje gladina podtalnice.",
           "• Zaradi uporabe zaščitnih sredstev in umetnih gnojil so vode (kemično) onesnažene.",
           "• Zaradi širjenja kmetijskih površin izsušujejo mokrišča …"],
          dodatno=POJ2),
        Q(POK, 2, """Slika 8 prikazuje delež starostne skupine nad 65 let po statističnih regijah vzhodnega dela Slovenije. Med tremi navedenimi skupinami vrednosti obkrožite tisto, ki je prikazana z najtemnejšo barvo. Pojasnite vzrok za razliko v deležu starostne skupine nad 65 let Pomurske ravnine v primerjavi s preostalimi deli vzhodne Slovenije.

VREDNOST OBMOČJA, PRIKAZANEGA Z NAJTEMNEJŠO BARVO: 17,0–18,9 % · 19,0–20,9 % · 21,0 ali več %
Pojasnitev: ______""",
          ["(1) 21,0 ali več %",
           "(1) ena od:", "• Zaradi slabšega gospodarskega razvoja mladi zapuščajo območje.",
           "• Ker prevladuje kmetijstvo, je več starega prebivalstva / manj mladega prebivalstva.",
           "• Po končanem študiju se mladi zaradi slabših zaposlitvenih možnosti ne vračajo.",
           "• Ker je manj mladega prebivalstva, je nižja rodnost.",
           "• Ker se mlado prebivalstvo odseljuje, je delež starejših višji …"],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk.",
          slika="Slika 8: zemljevid statističnih regij vzhodne Slovenije v treh sivih odtenkih; najtemnejša je "
                "Pomurska regija na severovzhodu."),
    ]),
]

RAZ2 = {
    1: "Geografija naselij spada v družbeno (obča) geografijo, ki proučuje človeka in njegove dejavnosti.",
    2: "Nebotičniki v središču ameriškega mesta tvorijo poslovno središče (CBD, downtown). Tam so uprave podjetij, "
       "banke in državni uradi – upravna funkcija.",
    3: "Varen, udoben in okolju prijazen prevoz tovora in potnikov na dolge razdalje je železniški promet. Velike "
       "količine nafte ali plina po kopnem in pod morjem prevažajo cevovodi.",
    4: "Kitajska krivulja je po letu 1980 najbolj strma. Z odpiranjem gospodarstva, posebnimi conami in "
       "industrializacijo so nastala delovna mesta v mestih, kamor so se množično selili ljudje s podeželja.",
    5: "Ob pristaniščih je prevoz surovin (nafta, ruda) in izvoz izdelkov najcenejši, zato tam gradijo rafinerije in "
       "težko industrijo.",
    6: "Ob termah (slika 9) so kmetijska zemljišča pozidali, domačini so se zaposlili v turizmu in opuščali "
       "kmetovanje, turisti pa povečajo povpraševanje po hrani. Nizkim tropskim otokom (slika 10) grozita dvig "
       "morske gladine in pogostejši viharji, kar odvrača turiste.",
    7: "Višek padavin poleti kaže bolj celinsko podnebje Severovzhodnih predalpskih pokrajin. Amplituda je razlika "
       "med julijem (okoli 19 °C) in januarjem (okoli −1 °C), torej okoli 20 °C.",
    8: "Napoved prikazuje temperature, oblačnost in padavine (simboli) ter veter (puščice).",
    9: "Zelo mrzlo, jasno vreme pozimi prinese sibirski (vzhodnoevropski) anticiklon. Najnižje temperature so v "
       "kotlinah, dolinah in kraških kotanjah, kamor se steka hladen zrak.",
    10: "Na Primorskem (A) piha burja. Nad ohlajeno celino je visok zračni tlak, nad toplejšim morjem nižji, zato hladen "
        "zrak teče čez Dinaride proti morju.",
    11: "Obsredozemske pokrajine so v zmernih širinah. Pozimi se polarna fronta pomakne proti jugu nad Sredozemlje, "
        "pogosto nastane genovski ciklon, zato je v hladni polovici leta več padavin.",
    12: "Šoštanj ima termoelektrarno (energetika), Idrija elektrotehnično industrijo (Kolektor), Novo mesto "
        "farmacevtsko (Krka), Jesenice pa železarno.",
    13: "Črni revir (Trbovlje, Zagorje, Hrastnik) se je razvil na rjavem premogu: rudarstvo, energetika "
        "(termoelektrarna) in industrija.",
    14: "Živilska industrija v Murski Soboti predeluje kmetijske pridelke Pomurja (surovina). Tekstilna industrija v "
        "Sevnici je potrebovala veliko cenene ženske delovne sile. Lesna industrija v Slovenj Gradcu predeluje les "
        "iz okoliških gozdov (surovina).",
    15: "Zaradi segrevanja so zime toplejše, zato je za ogrevanje (tudi s toplotnimi črpalkami) potrebne manj "
        "elektrike. Pojasni vzrok in posledico.",
    16: "Ljubljanska kotlina (A) je obdana z gorami, zato je v zavetrju in slabo prevetrena; pogosto je brezvetrje "
        "s temperaturnim obratom, zato je vetrni potencial majhen.",
    17: "Soča teče večinoma skozi Alpe in po apnenčastih predelih, Vipava, Rižana in Dragonja pa po flišu.",
    18: "Narodnostno najbolj mešana je Slovenska Istra (italijanska skupnost, priseljenci). Planotasti Kras sega do "
        "Tržaškega zaliva.",
    19: "Goriška brda so iz eocenskega fliša (terciar), kar kaže slika 5 z največjim deležem fliša. Po obliki so "
        "gričevje.",
    20: "Na Krasu so po letu 1825 opuščali pašo in kmetovanje, hkrati so Kras pogozdovali s črnim borom, zato se je "
        "gozd močno razširil, travnikov in pašnikov pa je manj. Pojasni vzrok in posledico.",
    21: "Z melioracijami so osušili mokrišča, posekali mejice in regulirali potok: prst je bolj izpostavljena burji in "
        "eroziji, biotska pestrost se je zmanjšala, voda hitreje odteka, gnojila pa onesnažujejo vodo.",
    22: "A je Goričko na severovzhodu Slovenije, B je Porabje na Madžarskem, kjer živijo porabski Slovenci.",
    23: "Gričevje je C (terciarne kamnine Slovenskih goric). Nižavja so zgrajena iz kvartarnih (pleistocenskih in "
        "holocenskih) rečnih nanosov.",
    24: "Na produ Dravsko-Ptujskega polja so nastale kisle distrične rjave prsti. Vzhodna Krška kotlina je zasuta s "
        "prodom in peskom, na njem pa so evtrične rjave prsti.",
    25: "V Obpanonskih pokrajinah je intenzivno poljedelstvo: gnojila in škropiva onesnažujejo podtalnico in reke, "
        "namakanje znižuje gladino podtalnice, mokrišča pa izsušujejo.",
    26: "Najtemnejša je Pomurska regija z 21 % ali več starejšimi. Tam je malo delovnih mest in prevladuje kmetijstvo, "
        "zato se mladi odseljujejo in se po študiju ne vračajo, delež starejših pa raste.",
}
