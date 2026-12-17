# Geografija, spomladanski rok 2023 (M231-501-1-1, M231-501-1-2, navodila M231-501-1-3)
LETO = 2023
ROK = "spomladanski"
DATUM = "1. junij 2023"
RIC = {
    "pola1": "https://www.ric.si/mma/M231-501-1-1.pdf/20231009132246/?m=1696850566",
    "pola2": "https://www.ric.si/mma/M231-501-1-2.pdf/20231009132256/?m=1696850576",
    "ocenjevanje": "https://www.ric.si/mma/M231-501-1-3.pdf/20231009132304/?m=1696850584",
}

POJ2 = "Za popolno pojasnitev 2 točki, za samo opis 1 točka."
POJ1 = "Za popolno pojasnitev 1 točka, za samo opis 0 točk."

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 1: Obča geografija – Regionalna geografija sveta in Evrope
# ---------------------------------------------------------------------------------------------------------------
POLA1 = [
    R("Obča", [
        Q(OBCA, 2, """Dopolnite shemo, ki prikazuje različne oblike sladke vode na kopnem.

sladka voda na kopnem → jezera · podzemna voda · ______ · ______""",
          ["(2) dve od:", "• reke / tekoče vode / reke in potoki", "• led / led in sneg / ledeniki",
           "• mokrišča / močvirja / barje"]),
        Q(OBCA, 2, """Imenujte vrsto podzemne vode, ki je prikazana na sliki 10 v barvni prilogi, in opišite dve njeni pozitivni lastnosti.

Vrsta podzemne vode: ______
Opis: 1 ______ 2 ______""",
          ["(1) prosta talna voda / podtalnica / talna voda",
           "(1) dve od:", "• je enostavno dostopna / jo je enostavno izrabljati / je blizu površja", "• se obnavlja",
           "• ima samočistilno sposobnost / se sama prečiščuje", "• je vir pitne vode / je pitna / zaloge pitne vode",
           "• je sladka", "• je primerna za namakanje", "• v sušnem delu leta napaja reke"],
          dodatno="Za dva opisa 1 točka, za en opis 0 točk.",
          slika="Slika 10 (barvna priloga): risba prereza tal: pod rastlinami in prstjo je plast proda in kamenja, med "
                "katerimi je voda (modro), pod njo neprepustna kamnina."),
        Q(OBCA, 2, "Jezero na sliki 1 se nahaja na območju, kjer se v prihodnosti podnebje in pretočnost jezera ne "
                   "bosta spremenila. Pojasnite, kako se bo v prihodnosti spremenila količina vode v jezeru.",
          ["(2) ena od:",
           "• Ker se bo v jezeru nalagalo / odlagalo vedno več sedimentov, se bo količina vode manjšala.",
           "• Količina vode se bo zmanjšala, ker se bo jezero polnilo z usedlinami / ker se bo vanj iz okolice spirala "
           "preperina / ker ga bodo reke / potoki zapolnili s sedimenti.",
           "• Količina vode bo manjša, ker se bo jezero spremenilo v mokrišče / ker bo jezero izginilo."],
          dodatno=POJ2,
          slika="Slika 1: prerez jezera z gladino na vrhu, vodnimi rastlinami ob bregovih in plastjo usedlin na dnu."),
        Q(OBCA, 2, """Na sliki 2 so s številkami 1, 2 in 3 označena tri morja. Obkrožite črko pred rešitvijo, ki pravilno razvršča morja od tistega z najvišjo do tistega z najnižjo slanostjo, in napišite povprečno slanost svetovnega morja.

A 3 2 1 · B 2 3 1 · C 3 1 2 · D 1 3 2 · E 2 1 3 · F 1 2 3
Povprečna slanost svetovnega morja (ne pozabite na enoto): ______""",
          ["(1) ena od: C / A", "(1) med 33 in 36 ‰ / promilov / promili / g/kg / g/l / ppt"],
          slika="Slika 2: nemi zemljevid sveta. Številki 1 in 2 sta morji ob severni Evropi, številka 3 je v severnem "
                "Atlantskem oceanu, črka A pa ob zahodni obali Severne Amerike (Kalifornija)."),
        Q(OBCA, 2, "Pojasnite smer morskega toka na območju, ki je na sliki 2 v nalogi 4 označeno s črko A.",
          ["(2) ena od:",
           "• Teče (od severa) proti jugu / proti ekvatorju / proti nižjim geografskim širinam, ker je zaradi trka ob "
           "obalo spremenil smer.",
           "• Teče (od severa) proti jugu / ekvatorju / proti nižjim geografskim širinam zaradi odklonske / "
           "Coriolisove sile.",
           "• V teh geografskih širinah tečejo morski tokovi od zahoda proti vzhodu in zaradi trka ob obalo je morski "
           "tok na območju A (Kalifornijski morski tok) usmerjen proti jugu.",
           "• Ker je morski tok hladen, teče od severa proti jugu / od višjih k nižjim geografskim širinam / proti "
           "ekvatorju."],
          dodatno=POJ2),
    ]),
    R("Svet 1", [
        Q(SVET, 2, """Slika 11 v barvni prilogi prikazuje skupine naravnega rastlinstva. Imenujte prevladujočo skupino naravnega rastlinstva na območju, ki je na sliki 11 v barvni prilogi označeno s črko A, in prevladujočo skupino prsti na območju, ki je označeno s črko B.

Skupina naravnega rastlinstva (A): ______
Prevladujoča skupina prsti (B): ______""",
          ["(1) iglasti gozd / tajga / borealni gozd",
           "(1) prsti vlažnih tropskih in subtropskih območij / rdečkasto rumene prsti vročih in vlažnih predelov / "
           "feralsoli / rdeče rumene prsti"],
          slika="Slika 11 (barvna priloga): zemljevid skupin naravnega rastlinstva na svetu. A je v Sibiriji, B v "
                "jugovzhodni Aziji (Indokitajski polotok), C v Južni Ameriki (pampa v Argentini)."),
        Q(SVET, 2, """Napišite DA, če je trditev pravilna, oziroma NE, če je napačna.

______ Relief je najpomembnejši pedogenetski dejavnik, ki vpliva na značilnosti prsti na svetu.
______ Tekstura prsti nam pove razmerje med peskom, meljem in glino.
______ Pri višjih temperaturah in višji vlažnosti nastaja debelejša plast prsti.
______ Sivo barvo prsti dajejo železovi oksidi.""",
          ["(2) NE; DA; DA; NE"],
          dodatno="Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka."),
        Q(SVET, 2, """Na sliki 3 je prikazan profil prsti. Imenujte horizont, označen s črko C, in opišite prevladujoč proces v horizontu, označenem s črko E.

Horizont (C): ______
Opis (E): ______""",
          ["(1) preperela / razpadla matična / kamninska podlaga / preperina / preperelina",
           "(1) ena od: izpiranje (mineralnih / organskih snovi) / eluviacija"],
          slika="Slika 3: profil prsti pod iglastim gozdom z označenimi horizonti O, A, E (svetel, siv), B in C "
                "(kamnita podlaga)."),
        Q(SVET, 2, """Obkrožite vzrok, ki v največji meri povzroča krčenje gozda v brazilskem delu Amazonije, in pojasnite negativen vpliv tega procesa na globalne podnebne spremembe.

selilno poljedelstvo · oljkarstvo · govedoreja
Pojasnitev: ______""",
          ["(1) govedoreja",
           "(1) ena od:",
           "• S krčenjem amazonskega (pra)gozda se povečuje delež ogljikovega dioksida v atmosferi (zmanjša ponor "
           "ogljikovega dioksida), kar prispeva k dvigu povprečnih temperatur / učinku tople grede / povečuje število "
           "ekstremnih vremenskih pojavov.",
           "• Večino novih površin pridobivajo s požiganjem gozda, s čimer se neposredno poveča delež ogljikovega "
           "dioksida / toplogrednih plinov v atmosferi, to pa prispeva k višanju temperatur.",
           "• Govedorejske farme, ki nadomestijo amazonski (pra)gozd, povečajo izpuste metana v ozračje / prispevajo k "
           "učinku tople grede / višajo povprečne temperature."],
          dodatno=POJ1),
        Q(SVET, 2, "Z opisom vzroka in posledice pojasnite vpliv naravnega rastlinstva na rodovitnost prsti na območju, "
                   "ki je na sliki 11 v barvni prilogi označeno s črko C.",
          ["(2) ena od:",
           "• Zaradi (visokotravne) stepe / stepskega rastlinstva je v prsti veliko organskih snovi / humusa / je "
           "bolj rodovitna.",
           "• Travniške rastline se vsako leto razgradijo / hitro preperevajo, zato je posledično prst bogata z "
           "organskimi snovmi / humusom / ima debel humozni horizont / je bolj rodovitna."],
          dodatno=POJ2),
    ]),
    R("Svet 2", [
        Q(SVET, 2, """Naravna rast prebivalstva je v nekaterih afriških državah precej nad svetovnim povprečjem. V preglednico vpišite manjkajoči podatek in opišite eno demografsko posledico naravnega prirasta v državah, kot je Nigerija.

 | Rodnost (‰) | Umrljivost (‰) | Naravni prirast (‰)
Nigerija | 38 | ______ | 23

Opis: ______""",
          ["(1) 15",
           "(1) ena od:", "• veliko mladega prebivalstva", "• nižja povprečna starost", "• (hitra) rast prebivalstva",
           "• demografska eksplozija", "• prenaseljenost", "• naraščanje gostote prebivalstva"]),
        Q(SVET, 2, """Pred vsako trditvijo napišite Z, če velja za ZDA, in K, če velja za Kanado, oziroma O, če velja za ZDA in Kanado.

______ Francoskim priseljencem je uspelo obdržati jezikovno samostojnost vse do danes.
______ Na jugovzhodu države so že v 17. stoletju ustanavljali plantaže tobaka, za delovno silo so uporabili sužnje iz Afrike.
______ Poselitev je skoncentrirana ob južni meji.
______ Avtohtono prebivalstvo živi tudi v rezervatih.""",
          ["(2) K; Z; K; O"],
          dodatno="Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka."),
        Q(SVET, 2, """Slika 12 v barvni prilogi prikazuje odstotek ene izmed etničnih skupin prebivalstva v ZDA. Imenujte to etnično skupino in državo, iz katere prihaja večina njenih pripadnikov.

Ime etnične skupine: ______
Država: ______""",
          ["(1) azijski Američani / Azijci / prebivalci azijskega porekla", "(1) ena od: Kitajska / Indija"],
          slika="Slika 12 (barvna priloga): zemljevid ZDA po okrožjih z deležem ene etnične skupine (skupaj 7,2 %). "
                "Najvišji deleži so na Havajih, v Kaliforniji (San Francisco, Los Angeles), okoli Seattla in New Yorka."),
        Q(SVET, 2, """Slika 4 prikazuje versko sestavo Indije. Imenujte drugo najpogostejšo vero v Indiji in pojasnite njen vpliv na kmetijstvo.

Vera: ______
Pojasnitev: ______""",
          ["(1) islam / muslimanska vera",
           "(1) ena od:",
           "• Ker vera / islam prepoveduje uživanje svinjine, nimajo prašičereje / svinjereje / se ukvarjajo z drugimi "
           "vrstami živinoreje.",
           "• Ker vera / islam prepoveduje uživanje alkohola, je manj vinogradništva …"],
          dodatno=POJ1,
          slika="Slika 4: tortni diagram verske sestave Indije: velika večina hindujcev, drugi največji delež (okoli 14 %) "
                "in nekaj manjših deležev drugih ver."),
        Q(SVET, 2, "Pojasnite odnose med priseljenci in večinskim prebivalstvom v Južnoafriški republiki (JAR) po letu "
                   "1948.",
          ["(2) ena od:",
           "• Zaradi bojazni pred izgubo vpliva so priseljenci / manjšinsko prebivalstvo uvedli apartheid / politiko "
           "rasnega razlikovanja.",
           "• Zaradi uvedbe apartheida je bilo avtohtono / večinsko prebivalstvo odrinjeno od političnega odločanja.",
           "• Uvedba apartheida je povzročila zatiranje avtohtonega / večinskega prebivalstva / je močno zmanjšala "
           "temeljne pravice avtohtone večine.",
           "• Ukinitev apartheida (v letu 1994) je formalno izenačila status obeh skupin prebivalstva.",
           "• Z ustanovitvijo bantustanov so ločili domače in priseljeno prebivalstvo."],
          dodatno=POJ2),
    ]),
    R("Evropa 1", [
        Q(EVR, 2, """Obkrožite državo, v kateri prevladuje kontinentalno vlažno podnebje, in mesto, kjer je izrazit višek padavin posledica konvekcije.

Prevladujoče kontinentalno vlažno podnebje: Danska · Litva · Norveška
Izrazit višek padavin je posledica konvekcije: Rim · London · Moskva""",
          ["(1) Litva", "(1) Moskva"]),
        Q(EVR, 2, """Imenujte jezero, ki je na sliki 5 označeno s puščico, in opišite njegov vpliv na podnebne značilnosti v bližnji okolici.

Ime jezera: ______
Opis: ______""",
          ["(1) Bodensko (jezero)",
           "(1) ena od:", "• večja vlažnost zraka / večja količina padavin", "• pogost pojav megle",
           "• višje temperature pozimi", "• oddajanje akumulirane toplote pozimi",
           "• bolj blago podnebje / manjše temperaturne amplitude", "• večja vetrovnost"],
          slika="Slika 5: zemljevid stičišča Švice, Nemčije in Avstrije; puščica kaže na jezero na njihovi meji."),
        Q(EVR, 2, """Pred vsako trditvijo o podnebnih vzrokih za razmere, ki jih opisuje besedilo, napišite DA, če je trditev pravilna, oziroma NE, če je napačna.

»Vulkanski pepel, ki ga bruha islandski ognjenik Eyjafjallajökull, povzroča težave v letalskem prometu v celinski Evropi. Zračni prostor so zaprle Velika Britanija, Irska in skandinavske države, v prihodnjih dneh pa bosta to morali storiti še Belgija in Nizozemska, medtem ko so letališča na Islandiji odprta.«

______ Vulkanski pepel z območja Islandije proti celini prenaša vzhodnik.
______ Zaradi odklonske sile se planetarni vetrovi, ki pihajo proti Islandiji, odklanjajo na levo glede na smer gibanja.
______ Večja verjetnost, da zračne mase prinesejo vulkanski pepel v Južno Evropo, je pozimi.""",
          ["(2) NE; NE; DA"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve ali eno 1 točka."),
        Q(EVR, 2, """Sliki 6 in 7 prikazujeta podnebne značilnosti dveh krajev v Evropi. Napišite, koliko znaša temperaturna amplituda kraja, ki prikazuje značilnosti kontinentalnega polsuhega podnebja. Pojasnite vzrok za razliko med temperaturnima amplitudama obeh krajev.

Temperaturna amplituda znaša: ______
Pojasnitev: ______""",
          ["(1) med 29 in 31 °C",
           "(1) ena od:",
           "• Temperaturna amplituda na sliki 6 je višja zato, ker kraj leži v notranjosti kontinenta / je bolj "
           "oddaljen od oceana.",
           "• Ker se kontinent poleti močno segreje / pozimi ohladi, je letna temperaturna amplituda na sliki 6 večja."],
          dodatno="Za popolno pojasnitev 1 točka, za samo opis 0 točk. Upoštevamo tudi rešitve, ki pojasnjujejo nižjo "
                  "temperaturno amplitudo na sliki 7.",
          slika="Slika 6: klimogram s 256 mm padavin, temperatura od okoli −8 °C januarja do okoli 22 °C julija. "
                "Slika 7: klimogram s 690 mm padavin, temperatura od okoli 0 °C do okoli 18 °C."),
        Q(EVR, 2, "Mednarodna smučarska zveza je januarja 2022 preselila smučarski tekmovanji za zlato lisico iz "
                  "Mariborskega Pohorja v Kranjsko Goro. Pojasnite vpliv podnebnega dejavnika, ki je povzročil "
                  "preselitev tekmovanj, na dolžino smučarske sezone.",
          ["(2) ena od:",
           "• Na višjih nadmorskih višinah je daljša smučarska sezona.",
           "• Zaradi nižjih temperatur na višjih nadmorskih višinah se ohranja snežna odeja dlje časa / je več snežnih "
           "padavin / je omogočeno izdelovanje umetnega snega / se podaljša smučarska sezona.",
           "• Na osojnem pobočju / senčni legi / zavetrni legi se sneg zadržuje dlje, zato je smučarska sezona tam "
           "daljša.",
           "• Zaradi človekovega delovanja se dviga temperatura / prihaja do segrevanja ozračja / učinka tople grede."],
          dodatno="Za popolno pojasnitev 2 točki, za samo opis 1 točka. Upoštevamo tudi rešitve, ki pojasnjujejo vpliv "
                  "reliefa / nadmorske višine / ekspozicije na krajšo smučarsko sezono."),
    ]),
    R("Evropa 2", [
        Q(EVR, 2, """Slika 8 prikazuje proizvodnjo primarne energije in porabo končne energije v EU po posameznih energijskih virih leta 2018. Napišite črko grafa, ki prikazuje proizvodnjo primarne energije, in severnoevropsko državo, iz katere države EU uvažajo največ nafte in zemeljskega plina.

Graf: ______
Država: ______""",
          ["(1) A", "(1) Norveška"],
          slika="Slika 8: dva tortna diagrama. A: obnovljivi viri 34,3 %, jedrska energija 30,9 %, trdna goriva 21,6 %, "
                "zemeljski plin 9,3 %, surova nafta 3,9 %. B: nafta in naftni proizvodi 35,9 %, zemeljski plin 21,3 %, "
                "trdna goriva 15,2 %, energija iz obnovljivih virov 14,6 %, jedrska energija 12,9 %, drugo 0,1 %."),
        Q(EVR, 2, """Opišite dva naravnogeografska pogoja za postavitev elektrarn na Danskem, prikazanih na sliki 9.

1 ______
2 ______""",
          ["(2) dve od:", "• plitvo morje", "• odsotnost vetrnih ovir / uravnan relief", "• stalni / zahodni veter",
           "• dovolj visoka hitrost vetra / velika vetrovnost"],
          slika="Slika 9: fotografija vetrnih elektrarn v morju ob obali."),
        Q(EVR, 2, """S pomočjo slike 13 v barvni prilogi napišite eno izmed pomembnih gospodarskih dejavnosti, značilnih za prikazano območje. Opišite dva družbena vzroka za visoko gospodarsko razvitost območja.

Gospodarska dejavnost: ______
Opis: 1 ______ 2 ______""",
          ["(1) ena od: promet / pomorski (morski) / ladijski / vodni promet / industrija / pristaniška dejavnost / "
           "ladjedelništvo / pomorstvo",
           "(1) dve od:", "• dobra infrastruktura / povezava", "• dobra prometna infrastruktura",
           "• z rečnimi kanali povezana pristanišča (reke) / deli pristanišča", "• rečni kanali",
           "• širše evropske povezave", "• kolonialna preteklost / kolonije", "• politična / finančna podpora / tradicija",
           "• bližina avtocest", "• terminali za pretovarjanje tovora", "• transportna podjetja",
           "• nove pristaniške površine v morju", "• dobro razvita industrija", "• kapital / vlaganja"],
          dodatno="Za dve pravilni rešitvi pri opisu 1 točka, za eno 0 točk.",
          slika="Slika 13 (barvna priloga): zemljevid pristanišča Europoort pri Rotterdamu z bazeni, pomoli in nasutimi "
                "pristaniškimi površinami v morju ob ustju Rena in Maasa."),
        Q(EVR, 2, "Pojasnite družbenogeografski vzrok za večjo gospodarsko razvitost severa v primerjavi z južnim delom "
                  "Italije.",
          ["(2) ena od:",
           "• Zaradi bližine gospodarsko razvitejših delov Evrope / lege v sončnem pasu / lege v modri banani / "
           "izobražene delovne sile se je industrija na severu začela razvijati hitreje.",
           "• Zaradi boljših razmer za razvoj kmetijstva je imel sever večji hektarski donos / večji izvoz kmetijskih "
           "pridelkov.",
           "• Boljša prometna infrastruktura je omogočala hitrejši razvoj gospodarstva.",
           "• S skladom za razvoj juga Italije (Mezzogiorna) so prepozno, neuspešno vlagali v kmetijstvo, industrijo.",
           "• Z gradnjo tovarn težke in petrokemične industrije brez nahajališč rud / ustrezne delovne sile so bili na "
           "jugu neuspešni.",
           "• Denar za vlaganje v gospodarski razvoj južnega dela Italije je poniknil v rokah mafije in skorumpiranih "
           "uradnikov."],
          dodatno=POJ2),
        Q(EVR, 2, "Pojasnite vzrok za nastanek elektroenergetskih obratov, ki v Franciji proizvedejo največji delež "
                  "električne energije.",
          ["(2) ena od:",
           "• Zaradi pomanjkanja lastnih energijskih virov / premoga / nafte je Francija vlagala v gradnjo jedrskih "
           "elektrarn.",
           "• Zaradi velike porabe električne energije / želje po energijski neodvisnosti so gradili jedrske "
           "elektrarne.",
           "• Zaradi naftne krize / dviga cen fosilnih goriv so vlagali v jedrske elektrarne.",
           "• Francija lahko izkorišča hidroenergijo le na območju Alp in Pirenejev / ima omejene možnosti za "
           "izkoriščanje hidroenergije, zato izkoriščajo jedrsko energijo.",
           "• Zaradi politične odločitve se je Francija usmerila v gradnjo jedrskih elektrarn."],
          dodatno=POJ2),
    ]),
]

RAZ1 = {
    1: "Sladka voda na kopnem je poleg jezer in podzemne vode še v rekah in potokih, v ledenikih in snegu ter v "
       "mokriščih. Dva manjkajoča pojma prineseta 2 točki.",
    2: "Voda v porah proda in peska nad neprepustno plastjo je talna voda (podtalnica). Je blizu površja in lahko "
       "dostopna, obnavlja se in se pri pretakanju skozi prod sama prečisti, zato je pomemben vir pitne vode.",
    3: "Reke in potoki v jezero prinašajo gradivo, ki se useda na dno, ob bregovih pa se širi rastlinje. Jezero se "
       "zato počasi zasipava, vode je vse manj in sčasoma postane mokrišče.",
    4: "Najbolj slano je odprto morje v subtropskih širinah Atlantika (3); morji ob severni Evropi (1, 2) sta manj "
       "slani zaradi hladnega podnebja in dotoka rek. Povprečna slanost svetovnega morja je okoli 35 ‰.",
    5: "Ob zahodni obali Severne Amerike teče hladni Kalifornijski tok od severa proti jugu: zahodni vetrovi gonijo "
       "vodo proti vzhodu, ob obali se tok obrne proti ekvatorju. Za 2 točki poveži smer z vzrokom.",
    6: "A v Sibiriji je pas tajge (iglasti gozd). B v jugovzhodni Aziji je v tropskem vlažnem podnebju, kjer so rdeče "
       "in rumene feralitne prsti (feralsoli).",
    7: "Najpomembnejši dejavnik za razporeditev prsti je podnebje, ne relief (NE). Tekstura pove razmerje peska, melja "
       "in gline (DA). V toplem in vlažnem je preperevanje močno, zato je prst debelejša (DA). Rdečo barvo dajejo "
       "železovi oksidi, siva barva pa je posledica izpiranja (NE).",
    8: "C je preperela matična podlaga (preperina). V E-horizontu prevladuje izpiranje: voda iz njega odnaša hranila "
       "in okside, zato je svetel in siv.",
    9: "V brazilski Amazoniji gozd najbolj krčijo za pašnike goveda. Ob požiganju se sprosti CO₂, gozd ga nato ne "
       "veže več, govedo pa izloča metan – učinek tople grede se krepi.",
    10: "C je stepa (pampa). Trave vsako leto odmrejo in se razkrojijo v humus, ki se zaradi malo padavin ne izpere, "
        "zato je prst (černozjom) zelo rodovitna.",
    11: "Naravni prirastek je rodnost minus umrljivost, torej 38 − 23 = 15 ‰. Visok prirastek pomeni hitro rast "
        "prebivalstva, veliko mladih in nizko povprečno starost.",
    12: "V Kanadi so Francozi (Québec) ohranili svoj jezik (K). Plantaže tobaka s sužnji so bile na jugovzhodu ZDA (Z). "
        "Prebivalci Kanade živijo večinoma ob južni meji z ZDA (K). Rezervati so v obeh državah (O).",
    13: "Najvišji deleži v Kaliforniji, na Havajih in v New Yorku kažejo azijske Američane, ki so večinoma kitajskega "
        "ali indijskega porekla.",
    14: "Druga najpogostejša vera v Indiji je islam. Muslimani ne jedo svinjine in ne pijejo alkohola, zato ne redijo "
        "prašičev in je manj vinogradništva. Pojasni vzrok in posledico.",
    15: "Po letu 1948 je belska manjšina (potomci priseljencev) uvedla apartheid: črnci so bili ločeni, brez političnih "
        "pravic, pregnani v bantustane. Apartheid so odpravili leta 1994. Pojasni odnos in njegovo posledico.",
    16: "Kontinentalno vlažno podnebje ima Litva (bolj v notranjosti celine). Moskva ima poleti, ko se celina segreje, "
        "največ padavin iz konvekcijskih neviht.",
    17: "Jezero na stičišču Švice, Nemčije in Avstrije je Bodensko jezero. Velika vodna gmota poleti hladi, pozimi "
        "pa greje okolico, zato je podnebje blažje, vlažnejše in pogosto megleno.",
    18: "V zmernih širinah pihajo zahodni vetrovi, ki so pepel nesli proti vzhodu, ne vzhodnik (NE). Na severni polobli "
        "Coriolisova sila vetrove odklanja v desno (NE). Pozimi se polarna fronta in cikloni pomaknejo proti jugu, "
        "zato je takrat večja verjetnost, da pepel doseže južno Evropo (DA).",
    19: "Klimogram 6 (256 mm padavin) kaže kontinentalno polsuho podnebje z amplitudo okoli 30 °C (od −8 do 22 °C). "
        "Kraj leži globoko v notranjosti celine, ki se poleti močno segreje in pozimi ohladi; kraj 7 je bliže morju.",
    20: "Na Pohorju je bilo zaradi toplega vremena premalo snega. Kranjska Gora leži višje in v hladnejši alpski "
        "dolini, zato se sneg tam dlje obdrži in sezona je daljša. Pojasni dejavnik (nadmorska višina, lega) in "
        "njegov vpliv.",
    21: "Primarna energija je pridobljena doma (A): v EU največ iz obnovljivih virov in jedrske energije, nafte pa je "
        "malo. Večino nafte in plina EU uvozi, iz severne Evrope največ iz Norveške.",
    22: "Danska ima plitvo morje, kjer je gradnja vetrnic poceni, in ravno površje brez ovir, čez katero pihajo stalni "
        "in močni zahodni vetrovi. Dva pogoja prineseta 2 točki.",
    23: "Europoort je največje evropsko pristanišče: pomorski promet, pretovor in industrija. Razvitost izvira iz "
        "dobrih prometnih povezav (Ren, kanali, avtoceste), kapitala, tradicije trgovine in kolonialne preteklosti.",
    24: "Sever Italije leži blizu razvitih delov Evrope (Modra banana), ima izobraženo delovno silo in dobre povezave, "
        "zato se je industrija razvila zgodaj. Na jugu so bila vlaganja neuspešna, ovirata ga tudi mafija in "
        "korupcija. Pojasni vzrok in posledico.",
    25: "Francija ima malo premoga in nafte, zato se je po naftni krizi odločila za jedrske elektrarne, ki dajejo "
        "večino njene elektrike in zagotavljajo energetsko neodvisnost.",
}

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 2: Obča geografija – Geografija Slovenije
# ---------------------------------------------------------------------------------------------------------------
POLA2 = [
    R("Obča", [
        Q(OBCA, 2, """Dopolnite povedi.

Kontinent z največjim deležem zaposlenih v kmetijstvu je ______.
______ je proces opuščanja kmetijstva in kmečkega načina življenja ter zmanjševanja deleža kmečkega prebivalstva.""",
          ["(1) Afrika", "(1) deagrarizacija"]),
        Q(OBCA, 2, """Sliki 6 in 7 v barvni prilogi prikazujeta dve različni kmetijski pokrajini. Za vsako sliko obkrožite značilno obliko kmetijstva.

Slika 6: samooskrbno · plantažno · specializirano · ekstenzivno
Slika 7: ekstenzivno · intenzivno · selilno · polikulturno""",
          ["(1) specializirano", "(1) intenzivno"],
          slika="Slika 6 (barvna priloga): pokrajina na Nizozemskem: široka polja tulipanov v pisanih pasovih in mlin na "
                "veter. Slika 7: terasasta riževa polja na pobočju s palmami."),
        Q(OBCA, 2, """Slika 8 v barvni prilogi prikazuje kmetijsko rabo tal po svetu. Napišite zemljiško kategorijo, ki je v legendi označena s črko A. Izbirajte med: gozd, pašniki, pozidano, njive. Navedite vzrok, ki zavira razvoj živinoreje na območju, ki je na sliki 8 v barvni prilogi označeno s črko C.

Zemljiška kategorija (A): ______
Opis (C): ______""",
          ["(1) pašniki", "(1) ena od: muha cece / spalna bolezen"],
          slika="Slika 8 (barvna priloga): zemljevid kmetijske rabe tal po svetu v dveh barvnih lestvicah (A zeleno, B "
                "oranžno, od 0 do 100 %). Črka C je v osrednji Afriki."),
        Q(OBCA, 2, """Opišite dva vzroka za visoko stopnjo produktivnosti ameriškega kmetijstva, razen kemizacije, in dve družbeni posledici visoke produktivnosti.

Opis (vzrok): 1 ______ 2 ______
Opis (posledica): 1 ______ 2 ______""",
          ["(1) vzrok, dve od:", "• visoka stopnja tehnološke razvitosti / gensko spremenjeni organizmi",
           "• razvita mehanizacija", "• velike posesti / večanje farm", "• subvencije",
           "• specializacija / monokulturna proizvodnja / kmetijski pasovi",
           "• agrobiznis / korporacije, ki združujejo proizvodnjo, predelavo in prodajo kmetijskih pridelkov",
           "• poceni (najeta) delovna sila", "• visoka intenzivnost",
           "(1) posledica, dve od:", "• nižja cena (na trgu)", "• presežki hrane / hiperprodukcija",
           "• nizka kakovost (hrane)", "• možnost izvoza / tržna usmerjenost", "• dobiček",
           "• razvita predelovalna industrija", "• visoka stopnja samooskrbe / manj uvoza", "• manjši delež zaposlenih"],
          dodatno="Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka."),
        Q(OBCA, 2, """Obkrožite državo, za katero je značilna raba tal, ki jo prikazuje slika 7 v barvni prilogi, in pojasnite poseg, s katerim je človek oblikoval to pokrajino.

DRŽAVA: Izrael · Indonezija · Argentina · Nigerija
Pojasnitev: ______""",
          ["(1) Indonezija",
           "(1) ena od:", "• Za pridobitev kmetijskih površin je zgradil (kulturne) terase.",
           "• Z gradnjo teras / kulturnih teras / uravnanega površja je človek preprečil erozijo tal / površinsko "
           "odtekanje vode / omogočil namakanje obdelovalnih površin.",
           "• Z ustvarjanjem uravnanih površin na strmih pobočjih je omogočil uporabo mehanizacije / olajšal obdelavo "
           "kmetijskih površin."],
          dodatno=POJ1),
    ]),
    R("Slovenija 1", [
        Q(SLO, 2, """Imenujte kraško reliefno obliko na sliki 1, prikazano s črko A, in zunanji preoblikovalni proces, ki je povzročil nastanek te reliefne oblike.

Reliefna oblika: ______
Zunanji preoblikovalni proces: ______""",
          ["(1) žlebiči / žlebič",
           "(1) ena od: korozija / kemijsko (kemično) preperevanje / kemijska (kemična) erozija / raztapljanje "
           "(apnenca) / erozija"],
          slika="Slika 1: fotografija gole apnenčaste skale z vzporednimi ozkimi navpičnimi žlebovi, ločenimi z ostrimi "
                "grebeni; črka A je na enem od žlebov."),
        Q(SLO, 2, """Današnja reliefna izoblikovanost gorovja, ki je prikazano na sliki 2, je rezultat delovanja različnih preoblikovalnih procesov v preteklosti. Za posamezno geološko dobo napišite prevladujoč proces, ki je odločilno vplival na današnjo reliefno podobo gorovja.

Terciar: ______
Pleistocen: ______""",
          ["(1) terciar, ena od: (alpidska) orogeneza / (alpidsko) gubanje / gorotvorje / (horizontalni) tektonski "
           "premiki / tektonika / približevanje / podrivanje / subdukcija litosferskih plošč / približevanje Afriške "
           "in Evrazijske litosferske plošče",
           "(1) pleistocen, ena od: (gorska) poledenitev / ledeniško preoblikovanje (delovanje) / ledeniška erozija / "
           "ledeniška akumulacija"],
          slika="Slika 2: fotografija ostrega skalnatega gorskega vrha z grebeni in strmimi stenami nad dolinami."),
        Q(SLO, 2, """K vsaki trditvi v preglednici vpišite številko območja s slike 9 v barvni prilogi, ki ga posamezna trditev opisuje.

Številka območja | Trditev
______ | Na položnejših flišnih predelih so nastale debelejše prsti.
______ | Na območju prevladujejo karbonatne kamnine, ki so bile preoblikovane s korozijo in ledeniško ter rečno erozijo.""",
          ["(1) 5", "(1) 2"],
          slika="Slika 9 (barvna priloga): geološka karta Slovenije z oštevilčenimi območji: 1 v Idrijsko-Cerkljanskem "
                "hribovju, 2 v Julijskih Alpah, 3 na Dolenjskem (Dinarski kras), 4 na severovzhodu (Slovenske gorice) "
                "in 5 v Slovenski Istri; v Karavankah sta s črkama označeni dve območji: B na zahodu in A vzhodneje; "
                "črka C je v gričevju na severovzhodu."),
        Q(SLO, 2, """Na sliki 9 v barvni prilogi sta s črkama A in B označeni območji v Karavankah, ki ju gradijo različne kamnine. Izpišite črko območja, ki je prometno lažje prehodno, in pojasnite odločitev.

Črka: ______
Pojasnitev: ______""",
          ["(1) A",
           "(1) ena od:",
           "• Območja iz starejših / paleozojskih / silikatnih kamnin (peščenjak, skrilavec, glinovec) so bolj uravnana "
           "/ nižja / primernejša za cestne povezave.",
           "• Ker so paleozojske kamnine manj odporne (proti vplivom zunanjih procesov), je relief na njih nižji / "
           "uravnan / čez prelaze potekajo cestne povezave.",
           "• Ker je relief nižji / uravnan / ima nižje nadmorske višine, čezenj lažje potekajo cestne povezave."],
          dodatno="Za popolno pojasnitev 1 točka, za samo opis 0 točk. Upoštevamo tudi rešitve, ki pojasnjujejo slabšo "
                  "prometno prehodnost na območju B."),
        Q(SLO, 2, "Pojasnite nastanek površja, ki je na sliki 9 v barvni prilogi označeno s črko C.",
          ["(2) ena od:",
           "• V Panonskem morju so se odlagali sedimenti / nanosi / kamnine / lapor in gline, ki so jih kasneje reke "
           "razrezale v gričevja.",
           "• V morske sedimente so reke vrezovale svoje struge / doline."],
          dodatno=POJ2),
    ]),
    R("Slovenija 2", [
        Q(SLO, 2, """Pojmoma na levi pripišite črko ustrezne razlage na desni.

______ urbanizacija
______ depopulacija

A Selitev mestnega prebivalstva.
B Zapuščanje območij, ki jih je zajela deagrarizacija.
C Širjenje mestnega načina življenja.
D Preslojevanje kmečkega prebivalstva v prebivalstvo, ki sprejema nekmečki način življenja.
E Večanje podeželskih naselij.""",
          ["(1) urbanizacija: C", "(1) depopulacija: B"],
          dodatno="Vrstni red je pomemben."),
        Q(SLO, 2, """Slika 10 v barvni prilogi prikazuje značilno podeželsko naselje v Sloveniji. Imenujte tip naselja na sliki 10, tip reliefa glede na nastanek, za katerega je to naselje značilno, in ime velike slovenske pokrajinske enote, kjer se naselje najpogosteje pojavlja.

Tip naselja: ______
Tip reliefa glede na nastanek: ______
Velika slovenska pokrajinska enota: ______""",
          ["(2) razloženo naselje; rečni relief / fluvialni relief; Obpanonske pokrajine / Subpanonske pokrajine / "
           "Obpanonska Slovenija"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka.",
          slika="Slika 10 (barvna priloga): letalski posnetek gričevja z vinogradi v terasah, po slemenu potekata cesta "
                "in raztresene posamezne domačije."),
        Q(SLO, 2, "Obkrožite črki pred pravilnima trditvama.",
          ["(1) C", "(1) E"],
          izbire=["Avtohtono neslovensko prebivalstvo v Sloveniji so Italijani, Madžari in Hrvati.",
                  "Največ zamejskih Slovencev živi v Avstriji.",
                  "Narodnostna meja Slovencev se ne ujema z državnimi mejami.",
                  "Z izseljevanjem Slovencev v 19. stoletju se je močno spremenila narodnostna sestava prebivalstva v "
                  "Sloveniji.",
                  "V mestih je bolj pestra narodnostna sestava kot na podeželju."]),
        Q(SLO, 2, """Slika 3 prikazuje zaposlitveno sestavo prebivalstva v Sloveniji leta 2003 po sektorjih dejavnosti. Napišite, kolikšen je bil delež zaposlenih v sektorju, ki mu pripadajo podjetja Petrol, OMV in MOL. Pojasnite, kako se bo v prihodnje najverjetneje spreminjal delež zaposlenih v sektorju z najnižjim odstotkom zaposlenih.

Delež: ______
Pojasnitev: ______""",
          ["(1) 56,2 %",
           "(1) ena od:", "• Delež se bo zmanjševal zaradi boljše / številčnejše kmetijske mehanizacije.",
           "• Delež bo nižji zaradi staranja prebivalstva na podeželju / staranja kmečkega prebivalstva / opuščanja "
           "kmetijstva.",
           "• Delež bo nižji, ker manjše kmetije propadajo / se vedno manj ljudi ukvarja s kmetijstvom / se kmetije "
           "večajo / se vedno več ljudi zaposluje v drugih sektorjih."],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk.",
          slika="Slika 3: tortni diagram zaposlitvene sestave Slovenije 2003: 56,2 %, 39,4 % in 4,4 %."),
        Q(SLO, 2, """V krajše vsebinsko smiselno zaokroženo besedilo povežite štiri izmed naštetih pojmov: ekonomski migranti, politični migranti, Združene države Amerike/ZDA, Argentina, Jugovzhodna Evropa, 2. svetovna vojna.""",
          ["(2) Primera rešitve (pravilnih rešitev je več):",
           "• Iz Slovenije se je pred 2. svetovno vojno v ZDA odselilo veliko ekonomskih migrantov. Tik po 2. svetovni "
           "vojni pa so se v Argentino selili politični migranti.",
           "• Po 2. svetovni vojni se je zaradi nestrinjanja s sistemom / preganjanja / drugačnega razmišljanja v "
           "Argentino odselilo veliko političnih migrantov. V Slovenijo pa so se priseljevali ekonomski migranti iz "
           "Jugovzhodne Evrope …"],
          dodatno="Za štiri smiselno uporabljene pojme 2 točki, za tri ali dva 1 točka."),
    ]),
    R("Slovenija – pokrajine 1", [
        Q(POK, 2, """Imenujte Alpsko pokrajino, ki je prikazana na sliki 11 v barvni prilogi. Napišite vejo fizične geografije, ki se ukvarja s proučevanjem reliefa.

Ime pokrajine: ______
Veja geografije: ______""",
          ["(1) Karavanke", "(1) geomorfologija"],
          slika="Slika 11 (barvna priloga): planinski zemljevid gorske verige ob meji z Avstrijo z vrhovi Stol, Begunjščica "
                "in Veliki vrh ter planinskimi kočami."),
        Q(POK, 2, """Izmed naštetih kamnin napišite tri, ki so najbolj pogoste v Julijskih Alpah.

peščenjak, skrilavec, dolomit, granodiorit, karbonatni prod in pesek, silikatni prod in pesek, apnenec, gnajs, tuf
1 ______ 2 ______ 3 ______""",
          ["(2) apnenec; dolomit; karbonatni prod in pesek"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve ali eno 1 točka."),
        Q(POK, 2, """Pred vsako trditvijo napišite K, če velja za Karavanke, J, če velja za Julijske Alpe, in KS, če velja za Kamniško-Savinjske Alpe.

______ Jezera ledeniškega nastanka so pomemben del turistične ponudbe.
______ Manjši delež karbonatnih kamnin je vzrok za gosto rečno mrežo.
______ Mesto je dalo del imena gorski pokrajini.
______ Od vseh slovenskih pokrajin prejme ta pokrajina največ padavin.""",
          ["(2) J; K; KS; J"],
          dodatno="Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka."),
        Q(POK, 2, """Reliefna oblika, ki je prikazana na sliki 12 v barvni prilogi, je značilna za nekatere doline v alpskih pokrajinah. Imenujte to reliefno obliko in pojasnite njen nastanek.

Reliefna oblika: ______
Pojasnitev: ______""",
          ["(1) vršaj",
           "(1) ena od:", "• Hudournik / reka izgubi erozijsko moč, zato začne odlagati gradivo.",
           "• Ker se strmec zmanjša, začne hudournik / reka odlagati / akumulirati gradivo.",
           "• Ker vodotok priteče na ravnino, začne odlagati gradivo …"],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk.",
          slika="Slika 12 (barvna priloga): blokdiagram gorske doline: hudournik priteče iz strme stranske doline in na "
                "dnu glavne doline pahljačasto nasuje gradivo."),
        Q(POK, 2, "Pojasnite vpliv reliefne oblike na sliki 12 v barvni prilogi na rabo tal.",
          ["(2) ena od:",
           "• Na vršaju / produ in pesku se je razvila rodovitna / debelejša prst, kar omogoča kmetijstvo / "
           "poljedelstvo.",
           "• Zaradi majhnih naklonov je več pozidanih površin.",
           "• Zaradi majhnih naklonov / rodovitne prsti so na vršajih uredili obdelovalne površine.",
           "• Zaradi manjše mokrotnosti / manjše verjetnosti poplav je več obdelovalnih površin / njiv / pozidanih "
           "površin / naselij."],
          dodatno=POJ2),
    ]),
    R("Slovenija – pokrajine 2", [
        Q(POK, 2, """Imenujte pokrajino, ki je na sliki 4 označena s številko 1, in kraj, ki je pomembno križišče slovenskega železniškega omrežja ter je označen s črko A.

Pokrajina (1): ______
Kraj (A): ______""",
          ["(1) Brkini / Brkini z dolino Notranjske Reke", "(1) Divača"],
          slika="Slika 4: zemljevid Obsredozemske Slovenije s Tržaškim zalivom. Številka 1 je v hribovju jugovzhodno od "
                "Krasa, črka A na Krasu ob železniški progi."),
        Q(POK, 2, "Obkrožite črki pred pravilnima trditvama o Obsredozemskih pokrajinah.",
          ["(1) B", "(1) C"],
          izbire=["Na jerovici je najpogostejša kulturna rastlina koruza.",
                  "Fliš je kamnina, ki hitro razpada, na njej se razvijejo evtrične rjave prsti.",
                  "V Vipavski dolini so z melioracijami povečali obseg kmetijskih površin.",
                  "Oljke uspevajo v Koprskem gričevju in Brkinih."]),
        Q(POK, 2, """Vodoprepustna apnenčasta podlaga pomeni oviro za razvoj poljedelstva na Krasu. Opišite še dve naravnogeografski omejitvi za to kmetijsko panogo v tej pokrajini.

1 ______
2 ______""",
          ["(2) dve od:", "• plitve (tanke) / nesklenjene / kamnite / skeletne prsti",
           "• manj ravnih površin / razgiban relief / kraški pojavi", "• močan veter / burja / vetrna erozija",
           "• poletna / pogosta suša", "• pogosti požari"]),
        Q(POK, 2, """Slika 5 prikazuje rabo tal na Krasu v letih 2002 in 1825. Obkrožite črko stolpca, ki prikazuje stanje leta 2002, in pojasnite vzrok za spremembo v rabi tal.

Pojasnitev: ______""",
          ["(1) B",
           "(1) ena od:",
           "• Zaradi pogozdovanja se je povečal delež gozda / zmanjšal delež travnikov in pašnikov.",
           "• Zaradi opuščanja kmetijstva / odseljevanja prebivalstva je prišlo do ogozdovanja / povečanja deleža "
           "gozda / se je zmanjšal delež travnikov in pašnikov / vinogradov / njiv in vrtov."],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk.",
          slika="Slika 5: dva stolpca rabe tal v %. Stolpec A: največ travnikov in pašnikov (okoli 67 %), gozda okoli "
                "15 %, nekaj njiv, vrtov in vinogradov. Stolpec B: gozd okoli 65 %, travniki in pašniki okoli 25 %, "
                "malo drugega."),
        Q(POK, 2, """Obkrožite črko pred vrsto blaga, ki prevladuje v pretovoru Luke Koper, in pojasnite, kako razvitost slovenskega železniškega omrežja vpliva na obseg pretovora v tem pristanišču.

Pojasnitev: ______""",
          ["(1) C",
           "(1) Zastarela / enotirna / premalo zmogljiva železniška povezava ovira povečanje pretovora."],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk.",
          izbire=["naftni derivati in potniki", "razsuti tovor in zemeljski plin", "kontejnerski tovor in avtomobili"]),
    ]),
]

RAZ2 = {
    1: "Največji delež zaposlenih v kmetijstvu ima Afrika. Opuščanje kmetijstva in kmečkega načina življenja je "
       "deagrarizacija.",
    2: "Nizozemska polja tulipanov gojijo eno samo kulturo za trg – specializirano kmetijstvo. Riževe terase z veliko "
       "dela na majhni površini so intenzivno kmetijstvo.",
    3: "Kategorija A pokriva sušne in hladne predele, kjer prevladuje paša – pašniki. V osrednji Afriki (C) živinorejo "
       "ovira muha cece, ki prenaša spalno bolezen na govedo.",
    4: "ZDA imajo velike, specializirane in mehanizirane farme, sodobne tehnologije, subvencije in agrobiznis. Zato "
       "pridelajo veliko poceni hrane, imajo presežke za izvoz, v kmetijstvu pa dela malo ljudi. Štirje opisi "
       "prinesejo 2 točki.",
    5: "Terasasta riževa polja so značilna za Indonezijo (Bali, Java). Ljudje so strma pobočja uravnali v terase, da so "
       "pridobili njive, preprečili erozijo in omogočili namakanje riža.",
    6: "Ozki žlebovi na goli apnenčasti skali so žlebiči. Nastanejo s korozijo: deževnica s CO₂ raztaplja apnenec in "
       "ga odnaša po žlebovih.",
    7: "V terciarju so gorovje dvignili in nagubali tektonski premiki v alpidski orogenezi. V pleistocenu ga je "
       "preoblikovala poledenitev: ledeniki so izdolbli doline in krnice ter izostrili vrhove.",
    8: "Flišna Slovenska Istra (5) ima na položnejših pobočjih debelejše prsti. Julijske Alpe (2) so iz karbonatnih "
       "kamnin, ki jih je preoblikovala korozija ter ledeniška in rečna erozija.",
    9: "Območje A v Karavankah gradijo manj odporne paleozojske kamnine (skrilavci, peščenjaki), zato je relief nižji "
       "in uravnan, z nizkimi prelazi. B je iz trdnega apnenca in je višji, strmejši in težje prehoden.",
    10: "Gričevje C (Slovenske gorice) je iz usedlin Panonskega morja (lapor, glina, pesek), ki so jih po umiku morja "
        "reke razrezale v slemena in doline.",
    11: "Urbanizacija je širjenje mestnega načina življenja (C). Depopulacija je praznjenje območij, ki ga povzroči "
        "deagrarizacija (B).",
    12: "Domačije, raztresene po slemenih med vinogradi, tvorijo razloženo naselje. Tak je rečni relief gričevij v "
        "Obpanonskih pokrajinah (Slovenske gorice, Haloze).",
    13: "Narodnostna meja se ne ujema z državno, saj Slovenci živijo tudi v Italiji, Avstriji, na Madžarskem in "
        "Hrvaškem (C). V mestih je več priseljencev, zato je sestava pestrejša (E). Avtohtoni manjšini sta le "
        "italijanska in madžarska (ter romska skupnost), največ zamejcev pa živi v Italiji.",
    14: "Petrol, OMV in MOL so trgovina in storitve, torej terciarni sektor (56,2 %). Najmanjši je primarni sektor "
        "(kmetijstvo, 4,4 %), ki se bo še zmanjševal zaradi mehanizacije, staranja kmetov in opuščanja kmetij.",
    15: "Npr.: Pred 2. svetovno vojno so se v ZDA izseljevali ekonomski migranti, po njej pa so v Argentino odšli "
        "politični migranti. V Slovenijo so se pozneje priseljevali ekonomski migranti iz Jugovzhodne Evrope. "
        "Uporabi vsaj štiri pojme smiselno.",
    16: "Zemljevid s Stolom, Begunjščico in koroško mejo prikazuje Karavanke. Relief proučuje geomorfologija.",
    17: "Julijske Alpe so iz apnenca in dolomita, njihove doline pa zasipava karbonatni prod in pesek.",
    18: "Ledeniški jezeri Bled in Bohinj sta v Julijskih Alpah (J). Karavanke imajo več neprepustnih kamnin in gosto "
        "rečno mrežo (K). Ime Kamnik je dalo ime Kamniško-Savinjskim Alpam (KS). Največ padavin prejmejo Julijske "
        "Alpe (J).",
    19: "Ko hudournik priteče iz strme doline na položno dno glavne doline, izgubi hitrost in moč ter odloži gradivo v "
        "obliki pahljače – vršaj.",
    20: "Vršaji so položni, suhi in varni pred poplavami, zato so na njih naselja in njive, prst na produ in pesku pa je "
        "dovolj debela za kmetovanje. Pojasni lastnost vršaja in rabo.",
    21: "Številka 1 so Brkini (z dolino Notranjske Reke). A je Divača, kjer se od proge Ljubljana–Koper odcepi proga "
        "proti Sežani in Italiji.",
    22: "Fliš hitro prepereva in na njem nastanejo rjave prsti (B). V Vipavski dolini so z osuševanjem in "
        "komasacijami povečali kmetijske površine (C). Na jerovici so vinogradi (teran), ne koruza, oljke pa v "
        "Brkinih ne uspevajo.",
    23: "Na Krasu so prsti plitve in kamnite, relief je razgiban z vrtačami, poleti je suša, burja pa izsušuje in "
        "odnaša prst. Dve omejitvi prineseta 2 točki.",
    24: "Leta 2002 je na Krasu več gozda kot travnikov (B), leta 1825 pa je bil Kras gol in pašen. Spremembo je "
        "povzročilo pogozdovanje s črnim borom in opuščanje paše, zato se je zarastel.",
    25: "Luka Koper pretovarja predvsem kontejnerje in avtomobile. Ker je železniška povezava v zaledje enotirna in "
        "premalo zmogljiva, omejuje rast pretovora.",
}
