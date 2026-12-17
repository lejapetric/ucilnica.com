# Geografija, jesenski rok 2025, 1. izpitni dan (M252-501-1-1, M252-501-1-2, navodila M252-501-1-3)
LETO = 2025
ROK = "jesenski"
DATUM = "27. avgust 2025"
RIC = {
    "pola1": "https://www.ric.si/mma/M252-501-1-1.pdf/2026041009063125/?m=1775804791",
    "pola2": "https://www.ric.si/mma/M252-501-1-2.pdf/2026041009063387/?m=1775804793",
    "ocenjevanje": "https://www.ric.si/mma/M252-501-1-3.pdf/2026041009063103/?m=1775804791",
}

POJ2 = "Za popolno pojasnitev 2 točki, za samo opis 1 točka."
POJ1 = "Za popolno pojasnitev 1 točka, za samo opis 0 točk."

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 1: Obča geografija – Regionalna geografija sveta in Evrope
# ---------------------------------------------------------------------------------------------------------------
POLA1 = [
    R("Obča", [
        Q(OBCA, 2, """Na sliki 1 na ozemlju Slovenije vrišite celotno razvodnico med črnomorskim in jadranskim povodjem. Imenujte tudi najbolj vodnato reko v Sloveniji.

Reka: ______""",
          ["(1) razvodnica je pravilno vrisana po celotnem ozemlju Slovenije", "(1) Drava"],
          slika="Slika 1: nemi zemljevid Slovenije z rekami. Črka A je v osrednji Sloveniji (Ljubljanska kotlina), "
                "črka B na zahodu, v Posočju."),
        Q(OBCA, 2, """Na sliki 2 je s črto označen hladen morski tok. Imenujte ga in označite njegovo smer. Imenujte vrsto jezera, označenega s črko A, glede na nastanek.

Hladen morski tok (ime): ______
Vrsta jezera glede na nastanek (A): ______""",
          ["(1) Benguelski (morski tok), smer proti severu",
           "(1) ena od:", "• tektonsko jezero", "• naravno jezero", "• vglobljeno jezero"],
          dodatno="Pri morskem toku je za ime in smer skupaj 1 točka.",
          slika="Slika 2: nemi zemljevid Afrike z rekami. Črta je ob jugozahodni obali Afrike (Namibija), črka A "
                "označuje veliko jezero v Vzhodnoafriškem jarku (Tanganjiško jezero)."),
        Q(OBCA, 2, """Opišite vzrok za visoko slanost nekaterih morij. Med naštetimi morji obkrožite tisto morje, ki ima najvišjo stopnjo slanosti.

Opis: ______
Baltsko morje · Karibsko morje · ekvatorialna morja""",
          ["(1) ena od:", "• visoke temperature", "• večje izhlapevanje", "• manjša količina padavin",
           "• subtropska geografska širina", "• visok zračni tlak", "• spuščanje zraka", "• lega ob povratniku",
           "• manjši dotok rek",
           "(1) Karibsko morje"]),
        Q(OBCA, 2, """Imenujte vrsto podzemne vode na območju, ki je na sliki 1 v nalogi 1 označeno s črko A. Pojasnite razliko v ekološki občutljivosti te podzemne vode v primerjavi s tisto, ki prevladuje na območju, označenem s črko B.

Ime podzemne vode: ______
Pojasnitev: ______""",
          ["(1) talna voda / podtalnica / prosta talna voda",
           "(1) ena od:",
           "• Talna voda / podtalnica je ekološko manj občutljiva, ker teče skozi plasti proda in peska.",
           "• Talna voda teče skozi plasti proda in peska, kjer se prečisti.",
           "• Skalna / votlinska voda je ekološko bolj občutljiva, ker hitro steče v kraško podzemlje / notranjost / "
           "ima majhno samočistilno sposobnost."],
          dodatno=POJ1),
        Q(OBCA, 2, "Pojasnite pomen posega, prikazanega na sliki 6 v barvni prilogi.",
          ["(2) ena od:",
           "• Zunanji breg rečnega rokava / rečne struge so utrdili / obranili pred rečno erozijo.",
           "• Da bi zaščitili cesto, so utrdili rečni breg.",
           "• Z utrjevanjem rečnega brega / z regulacijo reke / s poglabljanjem reke / s širitvijo reke / z gradnjo "
           "zidu ob bregu reke / z obnovo nasipa / z urejanjem struge reke / s sanacijo rečnega brega / s čiščenjem "
           "akumuliranega materiala se zmanjša / ustavi rečna erozija / zmanjša možnost poplav (poplavljanja reke)."],
          dodatno=POJ2,
          slika="Slika 6 (barvna priloga): fotografija gorske reke po poplavi; bager in tovornjak urejata strugo, breg "
                "pod cesto je utrjen z velikimi skalami (skalometom)."),
    ]),
    R("Svet 1", [
        Q(SVET, 2, """S pomočjo slike 7 v barvni prilogi imenujte skupino naravnega rastlinstva, ki prevladuje na območju vzhodno in južno od Velikih jezer v Severni Ameriki, in skupino prsti, ki prevladuje na skrajnem severu Sibirije.

Skupina naravnega rastlinstva vzhodno in južno od Velikih jezer: ______
Skupina prsti na severu Sibirije: ______""",
          ["(1) listnati gozd / listnati in mešani gozd / mešani gozd", "(1) tundrska prst / glejsoli / kriosoli"],
          slika="Slika 7 (barvna priloga): zemljevid skupin rastlinstva na Zemlji v barvah (tundra, tajga, listnati "
                "gozd, stepa, puščava, savana, tropski deževni gozd …)."),
        Q(SVET, 2, """Primerjajte značilnosti stepskih in savanskih pokrajin tako, da v preglednico v vsako vrstico vpišete znak X pri tistih pokrajinah, za katere velja posamezna značilnost.

Značilnost | stepske pokrajine | savanske pokrajine
debelejši A-horizont prsti | |
bolj sprane prsti | |
več obdelovalnih površin | |
rastejo tudi drevesa | |""",
          ["(2) debelejši A-horizont: stepske; bolj sprane prsti: savanske; več obdelovalnih površin: stepske; "
           "rastejo tudi drevesa: savanske"],
          dodatno="Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka."),
        Q(SVET, 2, "Obkrožite črki pred pravilnima trditvama o prsteh Avstralije.",
          ["(1) B", "(1) C"],
          izbire=["Intenzivne oblike kmetijstva so razvite na jugovzhodu zaradi rodovitne črne prsti.",
                  "Na lastnosti prsti na severu vplivajo tudi monsuni.",
                  "Na skrajnjem jugozahodu prevladuje rjava in rdeča sredozemska prst.",
                  "Zaradi posledic subtropskega nizkega zračnega tlaka je v osrednjem delu prst suha.",
                  "Siva sprana prst prevladuje na območju bolj namočenega vzhodnega dela."]),
        Q(SVET, 2, "Pojasnite vpliv Kanarskega toka na rastlinstvo obalnega pasu, ob katerem teče ta morski tok.",
          ["(2) ena od:",
           "• Ker je morski tok hladen, je manj padavin / je manjša vlažnost / prevladuje puščavsko rastlinstvo / "
           "sušeljubno rastlinstvo / kserofitno rastlinstvo / je rastlinstva malo.",
           "• Zaradi nižje količine padavin / manjšega izhlapevanja morja prevladuje rastlinstvo, prilagojeno na "
           "sušo."],
          dodatno=POJ2),
        Q(SVET, 2, "Pojasnite vpliv podnebja na eno izmed lastnosti prsti v nižinah ob ekvatorju.",
          ["(2) ena od:",
           "• Zaradi velike količine padavin je prst sprana / vlažna / slabo rodovitna / se na površju izločajo "
           "aluminijevi / železovi oksidi / prevladuje(-jo) feralsol / feralitne prsti / lateriti.",
           "• Zaradi visokih temperatur / velike količine padavin / intenzivnega kemičnega preperevanja je prst "
           "debelejša."],
          dodatno=POJ2),
    ]),
    R("Svet 2", [
        Q(SVET, 2, """Obkrožite črko pred pravilnim naslovom zemljevida, ki je prikazan na sliki 8 v barvni prilogi. Imenujte vejo družbene geografije, ki proučuje prebivalstvo.

Veja geografije: ______""",
          ["(1) C", "(1) ena od:", "• geografija prebivalstva", "• demogeografija"],
          izbire=["Spreminjanje deleža pripadnikov islamske veroizpovedi.", "Rodnost v državah sveta.",
                  "Naravni prirastek v državah sveta.", "Delež zaposlenih v primarnem sektorju gospodarstva."],
          slika="Slika 8 (barvna priloga): zemljevid držav sveta v odtenkih zelene z legendo v odstotkih (od −1,0–0,0 % "
                "do 3,0–4,0 %). Najtemnejše so države podsaharske Afrike, najsvetlejše Evropa, Rusija in Japonska."),
        Q(SVET, 2, """Starostna piramida na sliki 3 prikazuje demografske značilnosti ene od azijskih držav. Obkrožite državo, katere starostna piramida je prikazana na sliki, in zapišite delež mladega prebivalstva v tej državi.

DRŽAVA: Saudova Arabija · Japonska · Indija
Delež mladega prebivalstva: ______ %""",
          ["(1) Japonska", "(1) 12–14 %"],
          slika="Slika 3: starostna piramida (v %): ozka spodaj, najširša pri starosti 45–50 let in okoli 70 let, "
                "veliko starejših nad 65 let; vsaka petletna skupina mladih (0–14 let) ima le okoli 2 % na spol."),
        Q(SVET, 2, """Za vsako trditev v preglednici z X označite, ali velja za Severno Ameriko, za Avstralijo ali za obe celini.

Trditev | S Amerika | Avstralija | obe celini
Gostota prebivalstva je višja na obalnih območjih. | | |
Avtohtoni prebivalci se imenujejo Aborigini. | | |
Delež priseljencev iz Azije se po 2. svetovni vojni povečuje. | | |
Na celini živita dve skupini avtohtonega prebivalstva. | | |""",
          ["(2) obe celini; Avstralija; obe celini; S Amerika"],
          dodatno="Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka."),
        Q(SVET, 2, """Opišite dve posledici kolonializma na družbene sestave prebivalstva v afriških državah.

1 ______
2 ______""",
          ["(2) dve od:", "• prebivalstvo govori evropske jezike / francoščino / angleščino …",
           "• več prebivalstva je krščanske / katoliške / protestantske veroizpovedi",
           "• večji delež zaposlenih v sekundarnem sektorju gospodarstva",
           "• manjši delež zaposlenih v primarnem sektorju", "• več aktivnega prebivalstva",
           "• višja stopnja izobrazbe / pismenosti", "• večja nacionalna / verska pestrost"]),
        Q(SVET, 2, "S pomočjo slike 9 v barvni prilogi pojasnite razliko v etnični sestavi prebivalstva med Kubo in "
                   "Mehiko.",
          ["(2) ena od:",
           "• Na Kubi živi več mulatov / temnopoltih, ker so v preteklosti tja naselili sužnje za delo na plantažah.",
           "• V Mehiki je več mesticev / Indijancev, ker se je tam ohranilo avtohtono prebivalstvo / se je tja "
           "priselilo manj Evropejcev.",
           "• V Mehiki je več mesticev / Indijancev, ker je tam obstajala stara indijanska / majevska / inkovska "
           "civilizacija.",
           "• Na Kubi je več prebivalstva evropskega porekla, ker je bilo tam pred prihodom Evropejcev manj "
           "avtohtonega prebivalstva."],
          dodatno=POJ2,
          slika="Slika 9 (barvna priloga): zemljevid Srednje Amerike in Karibov s tortnimi diagrami prebivalstva po "
                "poreklu (evropsko poreklo, mestici, Indijanci, mulati, afriško poreklo, drugo). V Mehiki prevladujejo "
                "mestici, na Kubi pa prebivalci evropskega porekla in mulati."),
    ]),
    R("Evropa 1", [
        Q(EVR, 2, """Na sliki 4 so s pikami označeni trije kraji v Evropi. Imenujte podnebje v teh krajih.

Najbolj severno ležeči kraj: ______
Najbolj zahodno ležeči kraj: ______
Najbolj južno ležeči kraj: ______""",
          ["(2) zmerno hladno podnebje; oceansko podnebje; mediteransko / sredozemsko podnebje"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve ali eno 1 točka. Vrstni red je pomemben.",
          slika="Slika 4: nemi zemljevid Evrope s tremi pikami: v osrednji Finski, na zahodni obali Irske in na "
                "Siciliji oziroma Malti."),
        Q(EVR, 2, "Obkrožite črki pred pravilnima trditvama.",
          ["(1) C", "(1) D"],
          izbire=["Podnebni element, ki odločilno vpliva na podnebje Osla, je geografska širina.",
                  "Močan sibirski anticiklon je glavni razlog za majhno količino padavin poleti v Belorusiji.",
                  "V alpskih dolinah in kotlinah je pozimi pogosto hladneje kot v gorah nad njimi, kar je posledica "
                  "temperaturne inverzije.",
                  "Prihodnost smučarskega turizma v Evropi je zaradi podnebnih sprememb vse bolj negotova."]),
        Q(EVR, 2, """V preglednici 1 je za območja južnega dela Baltskega morja, severnega Jadrana in srednjega Sredozemlja navedeno število dni s padavinami. Izpišite črko tistega območja, ki leži v srednjem Sredozemlju, in pojasnite svojo odločitev.

območje | jan. | febr. | mar. | apr. | maj | jun. | jul. | avg. | sept. | okt. | nov. | dec.
A | 10 | 8 | 8 | 10 | 11 | 11 | 8 | 8 | 9 | 10 | 11 | 10
B | 7 | 7 | 7 | 7 | 4 | 2 | 1 | 1 | 4 | 7 | 7 | 7
C | 10 | 8 | 9 | 8 | 8 | 10 | 9 | 9 | 10 | 9 | 11 | 10

Črka območja: ______
Pojasnitev: ______""",
          ["(1) B",
           "(1) ena od:",
           "• Zaradi lege v subtropskem pasu / blizu povratnika / v območju visokega zračnega tlaka je v Sredozemlju "
           "poleti padavin zelo malo.",
           "• Število padavinskih dni poleti od severa Evrope proti srednjemu Sredozemlju zaradi vpliva azorskega "
           "anticiklona upada.",
           "• Krepitev azorskega anticiklona v Sredozemlju poleti povzroča suha poletja.",
           "• V Sredozemlju se pozimi poveča vpliv polarne fronte / ciklonov, zato je tedaj tam več padavinskih "
           "dni. …"],
          dodatno=POJ1),
        Q(EVR, 2, """Na sliki 10 v barvni prilogi so s črkami A, B in C označeni trije klimogrami evropskih mest. Na črto napišite črke teh klimogramov v zaporedju od zahoda proti vzhodu. Napišite, kolikšna je letna temperaturna amplituda v kraju z najvišjo temperaturno amplitudo.

Črke klimogramov: ______
Letna temperaturna amplituda: ______""",
          ["(1) C, A, B", "(1) 21–23 °C"],
          slika="Slika 10 (barvna priloga): trije klimogrami. A: temperatura od okoli 1 °C januarja do okoli 18 °C "
                "julija, največ padavin poleti (okoli 110 mm). B: od okoli −1 °C do okoli 21 °C, največ padavin "
                "junija in julija (okoli 75 mm), skupno manj padavin. C: od okoli 5 °C do okoli 15 °C, padavine "
                "vse leto, največ jeseni in pozimi (okoli 110 mm)."),
        Q(EVR, 2, "Pojasnite, kakšen je vpliv podnebnih sprememb na ogroženost Nizozemske.",
          ["(2) ena od:",
           "• Zaradi dviga morske gladine so morske poplave vse pogostejše.",
           "• Zaradi vse pogostejših neurij so nasipi vse manj stabilni / nastane večja gospodarska škoda.",
           "• Zaradi močnejše morske erozije nasipov so ti vse manj stabilni / so poplave bolj verjetne.",
           "• Zaradi pogostejših vročinskih valov je manjši pridelek / je ogroženo prebivalstvo. …"],
          dodatno=POJ2),
    ]),
    R("Evropa 2", [
        Q(EVR, 2, """Imenujte nordijsko državo, ki ima najslabše možnosti za izrabo hidroenergije, in opišite vzrok za to.

Ime države: ______
Opis: ______""",
          ["(1) Danska",
           "(1) ena od:", "• nižinski / ravninski relief", "• nizka nadmorska višina", "• majhen strmec / padec rek",
           "• nizek hidroenergetski potencial rek"]),
        Q(EVR, 2, """Islandija v velikem obsegu izrablja enega izmed alternativnih virov energije. Opišite vzrok za razširjenost tega vira in opišite dva načina njegove uporabe.

Opis vzroka: ______
Uporaba: 1 ______ 2 ______""",
          ["(1) ena od:", "• razmikanje litosferskih plošč / divergenca litosferskih plošč",
           "• delujoči vulkani / aktivno vulkansko območje / vulkanski nastanek",
           "• lega na globokomorskem hrbtu / Srednjeatlantskem hrbtu", "• postvulkanski pojavi",
           "(1) dve od:", "• proizvodnja elektrike / geotermalne elektrarne", "• ogrevanje rastlinjakov",
           "• ogrevanje stavb", "• ogrevanje cest", "• gradnja kopališč / term"],
          dodatno="Za dva načina uporabe 1 točka."),
        Q(EVR, 2, """Na sliki 5 so s črkami A, B in C označena tri industrijska območja v Evropi. Imenujte območje, na katerem se je industrija razvila najprej, in izpišite črko območja, kjer se je industrija v večjem obsegu razvila najpozneje.

Ime območja: ______
Črka območja: ______""",
          ["(1) Šlezija / Zgornja Šlezija / Gornja Šlezija", "(1) C"],
          slika="Slika 5: nemi zemljevid Evrope. A je v južni Švedski, B na jugu Poljske (Šlezija), C v Romuniji "
                "oziroma Bolgariji."),
        Q(EVR, 2, "Pojasnite, zakaj je imela nekdanja Vzhodna Nemčija bistveno več okoljskih težav kot Zahodna Nemčija.",
          ["(2) ena od:",
           "• V Vzhodni Nemčiji so imeli majhne zaloge črnega / rjavega premoga, zato so v glavnem uporabljali "
           "lignit / premog slabše kakovosti.",
           "• V Vzhodni Nemčiji so se zaradi socializma usmerjali predvsem v razvoj težke industrije.",
           "• Zaradi socialistične ureditve se je vlagalo manj sredstev za zaščito okolja / se je posvečalo okolju "
           "manj pozornosti.",
           "• V Vzhodni Nemčiji je zaradi počasnejšega tehnološkega razvoja kasneje prišlo do prestrukturiranja "
           "industrije. …"],
          dodatno="Za popolno pojasnitev 2 točki, za samo opis 1 točka. Pravilne so tudi rešitve, ki pojasnjujejo "
                  "vzroke za manjše okoljske težave v Zahodni Nemčiji."),
        Q(EVR, 2, """Razglasitev samostojnosti pribaltskih držav leta 1990 je prinesla spremembe v razvoju industrije, podobno kot v Sloveniji. Pojasnite dve spremembi v razvoju industrije v pribaltskih državah, s katerimi so se prilagodili vključevanju v tržno gospodarstvo.

1 ______
2 ______""",
          ["(2) dve od:",
           "• Zaradi tehnološke zastarelosti / slabše kakovosti so začeli uvajati sodobnejšo tehnologijo.",
           "• Zaradi navezanosti na sovjetski trg z nizko produktivnostjo / nekonkurenčnosti je prišlo do "
           "prestrukturiranja industrije / so iskali nove trge.",
           "• Zaradi propadanja podjetij / brezposelnosti je prihajalo do prestrukturiranja industrije.",
           "• Zaradi okoljsko obremenjujoče industrije so začeli več vlagati v razvijanje čistejše proizvodnje / v "
           "čistilne naprave.",
           "• S privatizacijo podjetij se je povečala produktivnost. …"],
          dodatno="Za dve popolni pojasnitvi 2 točki, za eno popolno pojasnitev ali dva opisa 1 točka."),
    ]),
]

RAZ1 = {
    1: "Razvodnica med črnomorskim in jadranskim povodjem poteka od Julijskih Alp čez Notranjsko (Hrušica, Javorniki, "
       "Snežnik) do meje s Hrvaško; vse, kar teče v Savo, Dravo in Muro, spada v črnomorsko povodje. Najbolj vodnata "
       "reka v Sloveniji je Drava.",
    2: "Ob jugozahodni obali Afrike teče hladni Benguelski tok, ki teče od juga proti severu (proti ekvatorju). "
       "Jezero A je Tanganjiško jezero v Vzhodnoafriškem tektonskem jarku, zato je tektonsko jezero.",
    3: "Slanost je visoka tam, kjer je izhlapevanja več kot dotoka sladke vode: v subtropskem pasu z visokimi "
       "temperaturami, visokim zračnim tlakom in malo padavinami. Med naštetimi je to Karibsko morje; Baltsko morje "
       "in ekvatorialna morja imajo veliko dotoka rek oziroma padavin.",
    4: "Na območju A (Ljubljansko polje) je v prodnih in peščenih nanosih talna voda (podtalnica). Na B (Posočje, "
       "kras) je skalna, kraška voda, ki teče po razpokah hitro in se skoraj ne prečisti, zato je bolj občutljiva "
       "za onesnaženje. Za točko poveži razliko z vzrokom.",
    5: "Po poplavi so z velikimi skalami utrdili breg reke pod cesto, da ga voda ne bi več spodjedala. Pomen pojasni "
       "z vzrokom in posledico, npr. utrjen breg zmanjša rečno erozijo in tako zavaruje cesto.",
    6: "Vzhodno in južno od Velikih jezer je na zemljevidu pas listnatega in mešanega gozda (zmerni pas). Na skrajnem "
       "severu Sibirije je tundra, kjer nastajajo tundrske prsti (glejsoli, kriosoli) na zamrznjenih tleh.",
    7: "V stepi trave vsako leto odmrejo, zato nastane debel humusni A-horizont in rodoviten černozjom, ki je zelo "
       "obdelan. V savani je deževna doba, ki prst izpira, med travami pa rastejo posamezna drevesa (npr. akacije, "
       "baobab).",
    8: "B: na severu Avstralije monsunske padavine poleti izpirajo prst. C: jugozahod ima sredozemsko podnebje in "
       "rjave ter rdeče sredozemske prsti. A je napačna (jugovzhod nima černozjoma), D je napačna (subtropski pas ima "
       "visok, ne nizek zračni tlak), E je napačna (siva sprana prst je značilna za hladnejši gozdni pas).",
    9: "Kanarski tok je hladen: ohlaja zrak nad morjem, zato je izhlapevanja in padavin malo. Ob obali zahodne Sahare "
       "zato raste le redko, sušeljubno puščavsko rastlinstvo.",
    10: "Ob ekvatorju je vse leto vroče in zelo mokro: kemično preperevanje je močno, zato je prst debela, obilne "
        "padavine pa izpirajo hranila. Ostanejo železovi in aluminijevi oksidi (rdeče feralitne prsti), ki so slabo "
        "rodovitne.",
    11: "Najtemnejše so države z najvišjim naravnim prirastkom (podsaharska Afrika), v Evropi je ta okoli 0 % ali "
        "negativen; vrednosti v odstotkih in negativne vrednosti kažejo na naravni prirastek. Prebivalstvo proučuje "
        "geografija prebivalstva (demogeografija).",
    12: "Piramida je ozka v dnu in široka pri starejših, kar kaže staro prebivalstvo z nizko rodnostjo – to je "
        "Japonska. Mladi (0–14 let) so trije petletni razredi, vsak s približno 2 % na spol, skupaj okoli 12–14 %.",
    13: "Na obeh celinah je prebivalstvo zgoščeno ob obalah in na obeh se po 2. svetovni vojni povečuje delež "
        "priseljencev iz Azije. Aborigini so avtohtoni prebivalci Avstralije. V Severni Ameriki živita dve skupini "
        "avtohtonega prebivalstva: Indijanci in Inuiti.",
    14: "Kolonialne sile so v Afriko prinesle svoje jezike (angleščina, francoščina sta danes uradna), krščanstvo, "
        "šolstvo in nekaj industrije, zato so se spremenile jezikovna, verska, izobrazbena in zaposlitvena "
        "sestava. Dve posledici prineseta 2 točki.",
    15: "V Mehiki so živele velike indijanske civilizacije (Azteki, Maji), ki so se mešale s Španci, zato prevladujejo "
        "mestici. Na Kubi so domorodce skoraj iztrebili, za delo na plantažah sladkornega trsa pa so pripeljali "
        "afriške sužnje, zato je veliko mulatov in belcev.",
    16: "Pika na Finskem je v zmerno hladnem (borealnem) podnebju, pika na Irskem v oceanskem podnebju (mile zime, "
        "padavine vse leto), pika na Siciliji v sredozemskem podnebju (suha vroča poletja, mile mokre zime).",
    17: "C: v dolinah in kotlinah se pozimi nabira hladen zrak, zato je tam hladneje kot na pobočjih (temperaturni "
        "obrat). D: zaradi segrevanja je snega v nižjih legah vse manj. A je napačna, ker geografska širina ni "
        "podnebni element, ampak dejavnik (in Oslo močno ogreva tudi Severnoatlantski tok); B je napačna, ker sibirski "
        "anticiklon deluje pozimi.",
    18: "Območje B ima poleti skoraj nobenega deževnega dne, pozimi pa jih je več – to je značilno za sredozemsko "
        "podnebje, kjer poleti prevladuje azorski anticiklon. A in C imata padavinske dni enakomerno razporejene vse "
        "leto (Baltik, severni Jadran).",
    19: "Od zahoda proti vzhodu postaja podnebje bolj celinsko: C ima mile zime in sveža poletja (oceansko, na "
        "zahodu), A je vmes, B ima najmrzlejše zime in najtoplejša poletja (na vzhodu). Amplituda v B je okoli "
        "21–23 °C (od okoli −1 do okoli 21 °C).",
    20: "Velik del Nizozemske leži pod morsko gladino in ga varujejo nasipi. Z dvigom morske gladine in pogostejšimi "
        "neurji so nasipi bolj obremenjeni, zato so poplave verjetnejše. Pojasni spremembo in posledico.",
    21: "Danska je nizka in ravna, njene reke so kratke in imajo majhen padec, zato skoraj nima hidroenergetskega "
        "potenciala (večino elektrike pridobi z vetrom).",
    22: "Islandija leži na Srednjeatlantskem hrbtu, kjer se plošči razmikata, zato je vulkansko aktivna in ima veliko "
        "geotermalne energije. Uporabljajo jo za elektriko ter ogrevanje stavb, rastlinjakov, cest in kopališč; za "
        "točko potrebuješ dva načina.",
    23: "Industrija se je med temi območji najprej razvila v Šleziji (B) na ležiščih premoga. Najpozneje, šele v "
        "socializmu po 2. svetovni vojni, se je v večjem obsegu razvila v jugovzhodni Evropi (C).",
    24: "Vzhodna Nemčija je kot socialistična država razvijala težko industrijo in elektriko pridobivala iz lignita, "
        "v varstvo okolja pa ni vlagala. Zato je bilo onesnaženje zraka, voda in prsti veliko večje kot na zahodu.",
    25: "Po osamosvojitvi so pribaltske države izgubile sovjetski trg, zato so industrijo prestrukturirale: zaprle so "
        "nekonkurenčne obrate, privatizirale podjetja, uvajale sodobno tehnologijo in iskale nove trge v EU. Vsaki "
        "spremembi dodaj vzrok.",
}

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 2: Obča geografija – Geografija Slovenije
# ---------------------------------------------------------------------------------------------------------------
POLA2 = [
    R("Obča", [
        Q(OBCA, 2, """Napišite kmetijsko panogo in obkrožite zemljiško kategorijo (rabo tal), ki sta prikazani na sliki 8 v barvni prilogi.

Kmetijska panoga: ______
ZEMLJIŠKA KATEGORIJA: travnik · trajni nasad · njiva · plantaža""",
          ["(1) poljedelstvo", "(1) njiva"],
          slika="Slika 8 (barvna priloga): fotografija traktorja s prikolico na velikem pravkar požetem žitnem polju."),
        Q(OBCA, 2, """Slika 1 prikazuje kmetijski obrat. Napišite obliko kmetijstva glede na vložena finančna sredstva in obliko kmetijstva glede na to, komu je namenjen pridelek.

Oblika (glede na vložena finančna sredstva): ______
Oblika (glede na to, komu je namenjen pridelek): ______""",
          ["(1) intenzivno (kmetijstvo) / intenzivna (živinoreja)", "(1) tržno (kmetijstvo)"],
          slika="Slika 1: fotografija sodobne molzišča – krave v vrsti na vrtljivi molzni napravi v veliki hali."),
        Q(OBCA, 2, """Opišite proces ozelenjevanja in njegov vpliv na intenzivnost kmetijske proizvodnje.

Ozelenjevanje: ______
Vpliv na intenzivnost kmetijske proizvodnje: ______""",
          ["(1) ozelenjevanje, ena od:", "• zaraščanje njivskih površin s travniki", "• več travnikov / pašnikov",
           "• manj njivskih površin / trajnih nasadov",
           "(1) vpliv na intenzivnost kmetijske proizvodnje, ena od:", "• bolj ekstenzivno",
           "• manj intenzivno / manj dela / manj vlaganja"]),
        Q(OBCA, 2, "Pojasnite vzrok za prevladujočo tradicionalno obliko kmetijstva v Sahelu.",
          ["(2) ena od:",
           "• Zaradi malo naravnega rastlinstva / paše prevladuje nomadska / ekstenzivna živinoreja.",
           "• Zaradi premalo padavin / sušnih razmer je mogoča le nomadska živinoreja / ni poljedelstva."],
          dodatno=POJ2),
        Q(OBCA, 2, "Pojasnite okoljski problem, ki je posledica monokulturnega kmetijstva.",
          ["(2) ena od:",
           "• Zaradi prevlade ene kulture je manjša biološka pestrost.",
           "• Pridelava ene same kulturne rastline / pridelka enostransko izčrpava prst.",
           "• Pridelava ene same kulturne rastline lahko pospeši razvoj škodljivcev.",
           "• Oranje / žetev / obdelava na velikih površinah lahko povzroči erozijo prsti.",
           "• Uporaba težke mehanizacije povzroča zbitost prsti.",
           "• Večja uporaba fitofarmacevtskih sredstev / gnojil / škropiv povzroča kemizacijo / onesnaženje prsti / "
           "zmanjšuje populacijo čebel."],
          dodatno=POJ2),
    ]),
    R("Slovenija 1", [
        Q(SLO, 2, """Na vsako črto pred geološkim dogajanjem v Sloveniji napišite ustrezno geološko dobo. Izbirajte med: kvartar, predkambrij, mezozoik, paleozoik, terciar.

______ intenzivno dvigovanje kraških planot
______ nastajanje ledeniških dolin""",
          ["(1) intenzivno dvigovanje kraških planot: terciar", "(1) nastajanje ledeniških dolin: kvartar"]),
        Q(SLO, 2, """Na sliki 2 so s črkami označena nekatera območja v Sloveniji. K vsaki trditvi vpišite eno črko območja s slike 2, ki ga najbolje opisuje trditev.

______ Prevladujejo silikatne kamnine, na katerih nastajajo kisle prsti.
______ Prevladujoče karbonatne kamnine so bile preoblikovane z rečno, ledeniško in kemično erozijo.
______ V prepustnih kamninah so pomembne zaloge skalne vode.
______ V nanosih proda in peska so lepo vidne rečne terase.""",
          ["(2) C; A; F; D / B"],
          dodatno="Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka.",
          slika="Slika 2: senčen reliefni zemljevid Slovenije s črkami: A v Julijskih Alpah, B na skrajnem "
                "severovzhodu (Pomurje), C na Pohorju, D v Ljubljanski kotlini, E na obali v Slovenski Istri in F na "
                "Kočevskem oziroma Notranjskem (dinarski kras)."),
        Q(SLO, 2, """Imenujte prevladujoči tip reliefa v pokrajini, ki je na sliki 2 v nalogi 7 označena s črko E, in opišite dva naravna vzroka, zakaj je ta pokrajina primernejša za poselitev od tiste, ki je na sliki 2 označena s črko F.

Tip reliefa: ______
Opis: 1 ______ 2 ______""",
          ["(1) rečni / fluvialni / normalni relief",
           "(1) dve od:", "• nižji relief / nižja nadmorska višina", "• manjši naklon",
           "• debelejša prst / rodovitnejša prst", "• lažja oskrba z vodo / voda na površju", "• bližina morja",
           "• višja temperatura"],
          dodatno="Za dva pravilna vzroka 1 točka."),
        Q(SLO, 2, "Za najbolj vzhodno veliko slovensko pokrajinsko enoto sta značilni dve osnovni reliefni obliki. "
                  "Pojasnite nastanek tiste, ki ima višjo nadmorsko višino.",
          ["(2) ena od:",
           "• V morju / Panonskem morju so se odlagali sedimenti. Kasneje so jih reke razrezale v gričevja.",
           "• Na morskem dnu je prišlo do odlaganja sedimentov, ki so jih kasneje / v holocenu / kvartarju reke "
           "razrezale v gričevja.",
           "• Gričevja so nastala z odlaganjem sedimentov v morju in rečno erozijo."],
          dodatno=POJ2),
        Q(SLO, 2, "Pojasnite nastanek reliefne oblike, ki je na sliki 9 v barvni prilogi označena s puščico.",
          ["(2) ena od:",
           "• Zaradi morske erozije se je klif pomikal proti notranjosti, zato je pred njim nastala abrazijska "
           "polica / ravnina.",
           "• Abrazijska polica je nastala zaradi pomikanja klifa proti notranjosti.",
           "• Morje je z butanjem valov ob obalo odnašalo material, nastala je abrazijska polica.",
           "• Zaradi abrazije / morske erozije / butanja valov ob obalo se je klif pomikal proti notranjosti. …"],
          dodatno="Za popolno pojasnitev 2 točki, za opis vzroka ali posledice 1 točka.",
          slika="Slika 9 (barvna priloga): fotografija strmega flišnega klifa nad morjem; puščica kaže na ravno, z "
                "algami poraslo skalno polico v plitvem morju pred vznožjem klifa."),
    ]),
    R("Slovenija 2", [
        Q(SLO, 2, """Imenujte eno Obsredozemsko in eno Obpanonsko pokrajino, v katerih se uporabljajo dvojezični napisi.

Obsredozemska pokrajina: ______
Obpanonska pokrajina: ______""",
          ["(1) Koprsko primorje / Slovenska Istra / Koprska brda / Šavrinska brda / Šavrini / Koprsko gričevje / "
           "Obala",
           "(1) ena od:", "• Pomurska ravnina (ravan)", "• Goričko", "• Lendavske gorice"]),
        Q(SLO, 2, """Imenujte družbenogeografski proces, ki je vplival na nastanek naselij, ki so prikazana na sliki 10 v barvni prilogi. Opišite dva vzroka za ta proces.

Proces: ______
Opis: 1 ______ 2 ______""",
          ["(1) suburbanizacija",
           "(1) dve od:", "• bližina delovnih mest", "• cenejša zemljišča / dovolj prostora", "• manj hrupa",
           "• čistejše ozračje", "• bližina izobraževanja", "• bližina kulturnih ustanov",
           "• dobra prometna infrastruktura / povezanost"],
          dodatno="Za dva pravilna vzroka 1 točka.",
          slika="Slika 10 (barvna priloga): letalski posnetek mesta na ravnini z gosto pozidanim središčem in obsežnimi "
                "novimi naselji enodružinskih hiš na obrobju med njivami; v ozadju so zasnežene gore."),
        Q(SLO, 2, """Na sliki 3 sta prikazani starostni piramidi Slovenije za leti 1973 in 2023. Obkrožite črko pod tisto starostno piramido, ki prikazuje leto 2023. Glede na prikazani trend pojasnite, kakšen je eden od izzivov za državo v prihodnosti.""",
          ["(1) A",
           "(1) ena od:",
           "• Zaradi večjega deleža starejšega prebivalstva bo treba zagotoviti več sredstev za dolgotrajno starostno "
           "oskrbo / večje število domov za starejše / treba bo prestrukturirati varčevanje za pokojnino.",
           "• Zaradi manjšega deleža aktivnega prebivalstva bo treba spremeniti migracijsko politiko / spodbujati "
           "priseljevanje / zagotavljati ustrezna delovna mesta za mlade prebivalce doma.",
           "• Manjša rodnost / manjši delež mladega prebivalstva ne bo zagotavljal pokojninskega vplačevanja / več "
           "državnega proračuna bo treba nameniti za pokojnine / višji bodo davki / nujno bo pokojninsko varčevanje / "
           "podaljšala se bo delovna doba.",
           "• Zaradi nizke rodnosti bo država morala uvajati ustrezno pronatalitetno prebivalstveno politiko."],
          dodatno=POJ1,
          slika="Slika 3: dve starostni piramidi Slovenije (moški levo, ženske desno, v tisočih). Piramida A je "
                "najširša pri starosti 45–65 let, ožja pri mladih in ima veliko starih ljudi. Piramida B je široka "
                "pri mladih (do 30 let), proti vrhu se hitro oži, z zarezo pri starosti okoli 30 let."),
        Q(SLO, 2, "Pojasnite naslednjo trditev: »Slovenija je iz dežele odseljevanja pred drugo svetovno vojno postala "
                  "dežela priseljevanja.«",
          ["(2) ena od:",
           "• Boljši gospodarski razvoj / razvoj industrije je prinašal veliko delovnih mest / omogočal zaposlovanje "
           "prebivalcev iz drugih republik / drugih držav.",
           "• Zaradi slabega gospodarskega razvoja pred drugo svetovno vojno je bilo malo delovnih mest.",
           "• Zaradi agrarne prenaseljenosti pred drugo svetovno vojno številne kmetije niso bile zmožne prehraniti "
           "članov družine. …"],
          dodatno=POJ2),
        Q(SLO, 2, "Slika 11 v barvni prilogi prikazuje indeks staranja (razmerje med prebivalci, starimi pod 15 let in "
                  "nad 65 let) v različnih slovenskih statističnih regijah. Pojasnite vzrok za indeks staranja, "
                  "prikazan v statistični regiji, ki je označena s črko A.",
          ["(2) ena od:",
           "• Statistična regija ima najvišji indeks, ker se veliko mladih odseljuje.",
           "• Zaradi pomanjkanja delovnih mest / slabše razvitega gospodarstva se mladi odseljujejo.",
           "• Slabša prometna povezanost / oddaljenost statistične regije otežuje dnevne migracije.",
           "• V statistični regiji je več kmetijstva / več delovnih mest v kmetijstvu / manj pestra izbira delovnih "
           "mest, zato se mladi odseljujejo."],
          dodatno=POJ2,
          slika="Slika 11 (barvna priloga): zemljevid statističnih regij Slovenije po indeksu staranja 2023 (štirje "
                "razredi, od pod 125 do 155 in več). Regija A (Pomurska) je v najvišjem razredu (rdeča)."),
    ]),
    R("Slovenija – pokrajine 1", [
        Q(POK, 2, """K vsaki pokrajini napišite območje, ki ji pripada. Izbirajte med: Stol, Grintovec, Trenta, Logarska dolina, Bled.

Karavanke: ______
Julijske Alpe: ______""",
          ["(1) Stol", "(1) Trenta"]),
        Q(POK, 2, """Imenujte vremenski pojav, ki ga pogosto spremlja megla in je prikazan na sliki 12 v barvni prilogi, ter opišite dva vzroka za njegov nastanek.

Ime vremenskega pojava: ______
Opis: 1 ______ 2 ______""",
          ["(2) temperaturni obrat / temperaturna inverzija",
           "dve od:", "• nizke temperature / hladna polovica leta", "• spuščanje / stekanje hladnega zraka",
           "• visok zračni tlak", "• jasno vreme", "• brezvetrje / mirno vreme",
           "• lega v kotlini / nižini / dolini / kraški globeli / na kraškem polju / mrazišču"],
          dodatno="Za tri pravilne rešitve (pojav in dva vzroka) 2 točki, za dve ali eno 1 točka.",
          slika="Slika 12 (barvna priloga): pogled z gore na morje megle, ki prekriva kotlino; nad meglo so v soncu "
                "zasneženi vrhovi."),
        Q(POK, 2, """Klimogrami na slikah 4, 5 in 6 prikazujejo podnebne značilnosti visokogorja Julijskih Alp, Zgornjesavske doline in Raven na Koroškem. V kvadratek na sliki 7 vpišite številko tiste slike, ki prikazuje značilnosti Raven na Koroškem. Opišite padavinsko značilnost, ki je vplivala na vašo odločitev.

Opis: ______""",
          ["(1) 5",
           "(1) ena od:", "• višek padavin poleti / junija", "• subkontinentalni padavinski režim",
           "• najnižja letna količina padavin", "• manj padavin jeseni"],
          slika="Sliki 4–6: trije klimogrami. Slika 4: julija okoli 17 °C, padavin okoli 80–170 mm na mesec, največ "
                "jeseni (november). Slika 5: julija okoli 18 °C, padavin manj (okoli 50–140 mm), z izrazitim viškom "
                "junija in julija. Slika 6: temperature pod 8 °C (pozimi okoli −8 °C), padavin največ (do okoli "
                "230 mm), višek jeseni. Slika 7: reliefni zemljevid Alp na severu Slovenije s piko A na zahodu ob "
                "meji (Kranjska Gora) in praznim kvadratkom na vzhodu (Koroška)."),
        Q(POK, 2, """Opišite dva vpliva politike Triglavskega narodnega parka na razvoj planinskega pašništva znotraj parka.

1 ______
2 ______""",
          ["(2) dve od:", "• ohranjanje / spodbujanje trajnostne živinoreje",
           "• ohranjanje kulturne pokrajine / pastirskih stanov", "• preprečevanje zaraščanja / ogozdovanja",
           "• pridelava / trženje ekoloških mlečnih izdelkov / sira", "• povečanje turistične privlačnosti",
           "• zaviranje razvoja intenzivne živinoreje / intenzivne pridelave mleka / mlečnih izdelkov / gradnje "
           "modernih pastirskih stanov"]),
        Q(POK, 2, """Izmed naštetih turističnih območij obkrožite tisto, ki je na sliki 7 v nalogi 18 označeno s črko A. Pojasnite pozitiven vpliv turistične dejavnosti na demografske razmere v tej pokrajini.

Kanin · Krvavec · Kranjska Gora · Bohinj · Planica
Pojasnitev: ______""",
          ["(1) Kranjska Gora",
           "(1) ena od:",
           "• Zaradi možnosti zaposlovanja v turizmu je v pokrajini več mladega prebivalstva / se mlado prebivalstvo "
           "ne odseljuje / je višji naravni prirastek / se priseljuje mlajše prebivalstvo / je višja stopnja "
           "izobrazbe."],
          dodatno=POJ1),
    ]),
    R("Slovenija – pokrajine 2", [
        Q(POK, 2, """Na črto pred naštetimi občinami napišite: črko A pred občino, kjer je najbolj razvit turizem, črko B pred občino, katere občinsko središče je nastalo po drugi svetovni vojni.

______ Koper
______ Izola
______ Piran
______ Sežana
______ Nova Gorica""",
          ["(1) A: Piran", "(1) B: Nova Gorica"]),
        Q(POK, 2, """Slovenske Obsredozemske pokrajine se od pravih sredozemskih pokrajin razlikujejo na več načinov. Opišite eno razliko v naravnem rastlinstvu in eno razliko v legi Obsredozemskih pokrajin v primerjavi s sredozemskimi pokrajinami.

Rastlinska razlika: ______
Razlika, povezana z lego: ______""",
          ["(1) rastlinska razlika, ena od:", "• manj zimzelenega rastlinstva", "• več listopadnega rastlinstva",
           "• rastlinstvo lažje prenaša nižje temperature / mraz", "• je manj pravih sredozemskih rastlin",
           "• najdemo tudi rastlinske vrste hladnejših podnebij", "• pravo sredozemsko rastlinstvo večkrat pozebe",
           "• manj toploljubnih rastlin", "• manj prave makije",
           "(1) razlika, povezana z lego, ena od:", "• lega na (severnem) robu Sredozemlja",
           "• lega na meji z Dinarskokraškimi / Alpskimi pokrajinami", "• lega v zmerno toplem pasu",
           "• lega na robu zmerno toplega pasu", "• lega na robu subtropskega pasu",
           "• višja geografska širina / bolj severno"],
          dodatno="Upoštevamo tudi rešitve, ki se nanašajo na sredozemske pokrajine."),
        Q(POK, 2, """Na sliki 13 v barvni prilogi je prikazana reliefna oblika, ki so jo ljudje preoblikovali za kmetijsko rabo. Imenujte to reliefno obliko in tip prsti v teh reliefnih oblikah.

Reliefna oblika: ______
Tip prsti: ______""",
          ["(1) (delana) vrtača",
           "(1) ena od:", "• pokarbonatna prst", "• rendzina", "• jerovica", "• antropogena prst"],
          slika="Slika 13 (barvna priloga): fotografija okrogle kotanje v travnati kraški pokrajini z drevjem; dno je "
                "zorano, prst je rdečerjava (Dutovlje na Krasu)."),
        Q(POK, 2, """Pojasnite nastanek vetra, ki je značilen za Obsredozemske pokrajine in nastane ob vremenski situaciji, ki je prikazana na sliki 15 v barvni prilogi. Opišite eno prilagoditev prebivalstva na ta pojav.

Pojasnitev: ______
Opis: ______""",
          ["(1) pojasnitev, ena od:",
           "• Ciklon / nizek zračni tlak v Sredozemlju povzroči pojav burje / tok zraka proti zahodu / jugozahodu / "
           "Sredozemlju.",
           "• Zaradi razlik v zračnem tlaku nastane burja.",
           "• Zaradi gradienta v zračnem tlaku zrak steče s celine proti Sredozemlju / Jadranu. …",
           "(1) opis, ena od:", "• obtežene strehe", "• prilagojena gradnja strešnih konstrukcij",
           "• strehe imajo manjši naklon / položne strehe", "• razvoj naselij na zavetrnih legah",
           "• postavitev pregrad za burjo ob prometnicah", "• postavitev pregrad / palisad proti snežnim zametom"],
          dodatno="Za popolno pojasnitev nastanka 1 točka, za samo opis 0 točk.",
          slika="Slika 15 (barvna priloga): satelitska vremenska karta Evrope z izobarami in frontami. Nad Britanskim "
                "otočjem je anticiklon (A, 1036 hPa), nad Sredozemljem južno od Italije pa ciklon (C, 998 hPa)."),
        Q(POK, 2, """Slika 14 v barvni prilogi prikazuje Koper z okolico iz zraka. S pomočjo slike pojasnite eno pozitivno in eno negativno posledico prostorskega razvoja Kopra za razvoj kmetijstva v občini.

Pozitivna posledica: ______
Negativna posledica: ______""",
          ["(1) pozitivna posledica, ena od:",
           "• S hitro rastjo prebivalstva se povečujejo možnosti prodaje pridelkov in izdelkov.",
           "• Z razvojem turizma se povečuje povpraševanje po kmetijskih pridelkih / hrani.",
           "• Zaradi hitrega razvoja / litoralizacije je pridelava v zaledju bolj konkurenčna.",
           "• Z bližino in velikostjo trga se povečuje raznovrstnost ponudbe.",
           "(1) negativna posledica, ena od:",
           "• Hitra rast / litoralizacija zaseda najbolj ugodna kmetijska zemljišča.",
           "• Luka Koper se širi na kmetijska zemljišča, to pa onemogoča pridelavo v bližini mesta.",
           "• Visoka zaposljivost v sekundarnih in terciarnih dejavnostih zmanjšuje konkurenčnost poklicev v "
           "kmetijstvu.",
           "• Rast mesta Koper je povzročila selitev kmetijstva v gričevnato zaledje, kjer so razmere za kmetovanje "
           "slabše. …"],
          dodatno="Za dve popolni pojasnitvi 2 točki, za eno pojasnitev ali dva opisa 1 točka.",
          slika="Slika 14 (barvna priloga): letalski posnetek Kopra z obsežnim pristaniščem (Luka Koper) na nasutem "
                "svetu, mestom in novimi naselji ter gričevnatim zaledjem."),
    ]),
]

RAZ2 = {
    1: "Na sliki je traktor na požetem žitnem polju: to je poljedelstvo na njivi. Travnik in trajni nasad (sadovnjak, "
       "vinograd) sta drugi rabi tal, plantaža pa je velik nasad v tropih.",
    2: "Sodobna vrtljiva molzišča zahtevajo veliko vloženega kapitala, zato gre za intenzivno živinorejo. Mleko je "
       "namenjeno prodaji, ne lastni porabi, zato je to tržno kmetijstvo.",
    3: "Ozelenjevanje pomeni, da se njive spreminjajo v travnike in pašnike (npr. ker se kmetje usmerijo v "
       "živinorejo ali opuščajo obdelavo). Travniki zahtevajo manj dela in vlaganj, zato postaja kmetijstvo bolj "
       "ekstenzivno.",
    4: "Sahel je sušni pas na južnem robu Sahare z le kratko deževno dobo. Poljedelstvo brez namakanja skoraj ni "
       "mogoče, rastlinstva je malo, zato pastirji s čredami potujejo za pašo – nomadska živinoreja.",
    5: "Monokultura pomeni gojenje ene same rastline na veliki površini. Posledice so manjša biotska pestrost, "
       "enostransko izčrpavanje prsti, več škodljivcev in zato več škropiv. Pojasni vzrok in okoljsko posledico.",
    6: "Kraške planote so se najmočneje dvigale v terciarju, ob alpidski orogenezi. Ledeniške doline (npr. Bohinj, "
       "Vrata, Trenta) so nastale v pleistocenu, torej v kvartarju.",
    7: "Pohorje (C) je iz magmatskih in metamorfnih silikatnih kamnin s kislimi prstmi. Julijske Alpe (A) so iz "
       "apnenca in dolomita, ki so ga preoblikovali reke, ledeniki in korozija. Dinarski kras (F) je prepusten in "
       "ima zaloge skalne vode. Rečne terase v produ sta Ljubljanska kotlina (D) in Pomurje (B).",
    8: "Slovenska Istra (E) je iz neprepustnega fliša, zato je relief rečni (doline in slemena). V primerjavi s "
       "kraškim Kočevskim (F) je nižja, toplejša, ima več površinske vode in rodovitnejšo prst; dva vzroka "
       "prineseta točko.",
    9: "Obpanonske pokrajine imajo ravnine in gričevja. Gričevja so nastala iz usedlin (lapor, pesek) Panonskega "
       "morja, ki so jih po umiku morja reke razrezale v slemena in doline. Poveži odlaganje v morju z rečno erozijo.",
    10: "Valovi butajo ob vznožje klifa, ga spodjedajo in se klif pomika v notranjost. Pred njim ostane uravnana "
        "skalna površina pod gladino – abrazijska polica.",
    11: "Dvojezični napisi so na narodnostno mešanih območjih: v Slovenski Istri (italijanska skupnost) in v "
        "Prekmurju (madžarska skupnost: Pomurska ravnina, Goričko, Lendavske gorice).",
    12: "Na obrobju mesta so nastala nova naselja hiš: to je suburbanizacija – selitev iz mesta v okolico. Vzroki so "
        "cenejša zemljišča in več prostora, mirnejše in čistejše okolje ter bližina delovnih mest v mestu; dva "
        "vzroka prineseta točko.",
    13: "Leta 2023 je prebivalstvo staro, zato je piramida A široka pri srednjih in starih letih. Izziv: manj "
        "aktivnih bo plačevalo pokojnine za vse več upokojencev, potrebno bo več oskrbe starejših ali več "
        "priseljevanja. Za točko poveži trend in izziv.",
    14: "Pred 2. svetovno vojno je bila Slovenija agrarno prenaseljena in slabo razvita, zato so se ljudje izseljevali. "
        "Po vojni se je hitro industrializirala in postala najrazvitejša republika Jugoslavije, zato so se vanjo "
        "priseljevali delavci iz drugih republik.",
    15: "Pomurje (A) ima najvišji indeks staranja: malo je delovnih mest, gospodarstvo je kmetijsko in manj razvito, "
        "regija je oddaljena, zato se mladi odseljujejo, ostajajo pa starejši.",
    16: "Stol je najvišji vrh Karavank. Trenta je dolina zgornje Soče v Julijskih Alpah. Grintovec in Logarska dolina "
        "sta v Kamniško-Savinjskih Alpah, Bled pa v Blejskem kotu.",
    17: "Na sliki je morje megle nad kotlino: temperaturni obrat. Nastane v hladni polovici leta ob visokem tlaku, "
        "jasnem in mirnem vremenu, ko se hladen zrak steka v kotline in doline. Pojav in dva vzroka prinesejo "
        "2 točki.",
    18: "Ravne na Koroškem so na vzhodnem robu Alp in bolj pod celinskim vplivom: imajo najmanj padavin in višek "
        "poleti (subkontinentalni režim) – to je slika 5. Visokogorje (6) in Zgornjesavska dolina (4) imata viške "
        "jeseni, značilne za alpski svet bližje morju.",
    19: "Park spodbuja tradicionalno, trajnostno pašo: z njo se ohranja kulturna pokrajina in planine se ne zaraščajo, "
        "mleko in sir se tržita kot ekološka. Hkrati park omejuje intenzivno rejo in gradnjo sodobnih objektov.",
    20: "A je ob meji z Avstrijo in Italijo na začetku Zgornjesavske doline: Kranjska Gora. Turizem daje delovna "
        "mesta, zato mladi ostajajo ali se priseljujejo in starostna sestava je ugodnejša.",
    21: "Najbolj turističen je Piran (Portorož). Nova Gorica je bila zgrajena po 2. svetovni vojni, ko je Gorica "
        "pripadla Italiji.",
    22: "Obsredozemske pokrajine ležijo na severnem robu Sredozemlja, bolj severno in ob stiku z Alpami in Dinaridi, "
        "zato imajo hladnejše zime. Zato je manj zimzelenega, pravega sredozemskega rastlinstva in več listopadnega "
        "(npr. puhasti hrast, črni gaber).",
    23: "Kotanja z zorano rdečo prstjo je delana vrtača na Krasu: ljudje so na njeno dno nanašali prst za njive. Prst "
        "je jerovica (rdeča pokarbonatna prst) oziroma antropogena prst.",
    24: "Ko je nad srednjo Evropo anticiklon in nad Sredozemljem ciklon, hladen zrak z velikim tlakom odteka čez "
        "Dinaride proti morju: nastane burja. Ljudje se prilagajajo z obteženimi, položnimi strehami, gradnjo v "
        "zavetju in zaščitnimi pregradami ob cestah.",
    25: "Rast Kopra in pristanišča pomeni velik bližnji trg in turiste, ki kupujejo hrano – to je pozitivno. Negativno "
        "pa je, da mesto in luka pozidavata najboljša ravna kmetijska zemljišča, kmetijstvo pa se umika v slabše "
        "gričevnato zaledje.",
}
