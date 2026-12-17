# Geografija, jesenski rok 2021, 2. izpitni dan (M212-501-2-1, M212-501-2-2, navodila M212-501-2-3)
LETO = 2021
ROK = "jesenski"
IZVEDBA = 2
DATUM = "28. avgust 2021"
RIC = {
    "pola1": "https://www.ric.si/mma/M212-501-2-1.pdf/2022040407574849/?m=1649051868",
    "pola2": "https://www.ric.si/mma/M212-501-2-2.pdf/2022040407574891/?m=1649051868",
    "ocenjevanje": "https://www.ric.si/mma/M212-501-2-3.pdf/2022040407574834/?m=1649051868",
}

POJ2 = "Za popolno pojasnitev 2 točki, za samo opis 1 točka."
POJ1 = "Za popolno pojasnitev 1 točka, za samo opis 0 točk."
DVE2 = "Za dve popolni pojasnitvi 2 točki, za eno pojasnitev ali dva opisa 1 točka."
TRI = "Za tri pravilne rešitve 2 točki, za dve ali eno 1 točka."

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 1: Obča geografija – Regionalna geografija sveta in Evrope
# ---------------------------------------------------------------------------------------------------------------
POLA1 = [
    R("Obča", [
        Q(OBCA, 2, """Med naštetimi pojmi obkrožite podnebni dejavnik in opišite njegov vpliv na podnebje.

temperatura zraka · padavine · vetrovi · topli morski tokovi · zračni tlak · zračna vlaga

Opis: ______""",
          ["(1) topli morski tokovi",
           "(1) ena od: višje temperature / več padavin / manjša letna temperaturna amplituda"]),
        Q(OBCA, 2, """Na sliki 2 v nalogi 5 so s črko A označeni Azorski otoki, nad katerimi se poleti pogosto oblikuje vremenotvorno središče. Ugotovite njegov vpliv na temperature in oblačnost v Evropi, tako da obkrožite pravilni rešitvi.

TEMPERATURE: nizke · srednje · visoke
OBLAČNOST: jasno · pretežno oblačno · oblačno""",
          ["(1) temperature: visoke", "(1) oblačnost: jasno"]),
        Q(OBCA, 2, """S pomočjo klimograma na sliki 1 odgovorite na vprašanji.

Koliko znaša povprečna letna višina padavin? ______ mm
V katerem letnem času je količina padavin najvišja? ______""",
          ["(1) med 840 in 920", "(1) ena od: pozimi / zima / poletje na severni polobli / naše poletje"],
          slika="Slika 1: klimogram: temperatura od okoli 24 °C januarja do okoli 13 °C julija (južna polobla); padavine "
                "z izrazitim viškom maja–avgusta (okoli 150–170 mm na mesec), poleti (decembra–februarja) zelo malo."),
        Q(OBCA, 1, """Vpišite črko V na črto pred območjem s pogostim visokim zračnim tlakom.

______ območje polarne fronte
______ 23,5° vzhodne in zahodne geografske dolžine
______ osrednji del Indijskega oceana pozimi
______ osrednja Azija pozimi
______ območje ob ekvatorju""",
          ["(1) V pri: osrednja Azija pozimi"],
          dodatno="Če kandidat poleg pravilnega območja označi še eno ali več območij, 0 točk."),
        Q(OBCA, 1, "Na sliki 2 je s kvadrati označenih pet območij na Zemlji. Vpišite X v kvadrat, ki je na območju s "
                   "podnebnimi značilnostmi, prikazanimi v klimogramu na sliki 1 v nalogi 3.",
          ["(1) X v kvadratu na jugozahodu Avstralije"],
          slika="Slika 2: nemi zemljevid sveta s petimi kvadrati: v jugovzhodnem delu ZDA, na Japonskem, v ekvatorialni "
                "Afriki, v Južni Ameriki (Urugvaj, Argentina) in na jugozahodu Avstralije. A označuje Azorske otoke, B "
                "zahodno obalo Severne Amerike (Kanada, okoli 50° s. g. š.)."),
        Q(OBCA, 2, """Pojasnite vpliv geografske širine in vpliv reliefa na podnebje območja, ki je na sliki 2 v nalogi 5 označeno s črko B.

Vpliv geografske širine: ______
Vpliv reliefa: ______""",
          ["(1) geografska širina, ena od: Zaradi lege v zmerno toplem pasu / srednjih geografskih širinah / okoli 50° "
           "(SGŠ) / oddaljenosti od ekvatorja se pojavijo letni časi / so razlike med letnimi časi / je večja letna "
           "temperaturna amplituda / prevladujejo zahodni vetrovi / so temperature nižje kot v tropskem pasu.",
           "(1) relief, ena od: Zaradi gorovja / višjih nadmorskih višin so nižje temperature / višje količine padavin. / "
           "Zaradi privetrnih pobočij / gorovja / orografskih ovir je višja količina padavin."],
          dodatno=DVE2),
    ]),
    R("Svet 1", [
        Q(SVET, 2, """Imenujte reko, ki je na sliki 3 označena s črko A, in ocean, v katerega se izliva.

Reka: ______
Ocean: ______""",
          ["(1) Murray", "(1) Indijski ocean"],
          slika="Slika 3: zemljevid vodovja Avstralije; A je največja reka na jugovzhodu celine."),
        Q(SVET, 2, """Obkrožite najdaljšo kitajsko reko. Opišite vzrok za neprostovoljno preselitev več kot enega milijona ljudi ob srednjem toku Modre reke med letoma 1994 in 2012.

REKA: Amur · Modra reka · Rumena reka · Mekong
Opis: ______""",
          ["(1) Modra reka",
           "(1) ena od: gradnja hidroelektrarne (Treh sotesk) / gradnja jezu (Treh sotesk) / gradnja hidroakumulacije / "
           "akumulacijskega jezera"]),
        Q(SVET, 2, "Slika 7 v barvni prilogi prikazuje obseg Aralskega jezera v obdobju 1973–2009. Pojasnite družbeni "
                   "vzrok za spremembo obsega Aralskega jezera v tem obdobju.",
          ["(2) ena od:", "• Obseg se je zmanjšal zaradi namakanja (bombaža) / prevelike rabe rečne vode.",
           "• Zaradi namakanja se je zmanjšal pritok v jezero / jezero usiha.",
           "• Zaradi intenzivnega kmetijstva (ki temelji na namakanju) se je zmanjšal pritok v jezero …"],
          dodatno=POJ2,
          slika="Slika 7 (barvna priloga): satelitski posnetki Aralskega jezera 1973, 1999 in 2009 – jezero se je skrčilo "
                "na nekaj majhnih ostankov, okoli njih je izsušeno dno."),
        Q(SVET, 2, """Obkrožite območje, po katerem teče reka z rečnim režimom, ki je prikazan na sliki 4, in opišite vzrok za višek pretoka.

OBMOČJE: jugozahod ZDA · južna Azija · ekvatorialna Afrika
Opis: ______""",
          ["(1) južna Azija",
           "(1) ena od: monsunsko deževje / monsunsko podnebje / deževna doba v času poletnega monsuna / poletni monsun / "
           "taljenje snega / ledu v gorah"],
          slika="Slika 4: hidrogram (m³/s): pozimi okoli 8000, poleti višek julija in avgusta (okoli 40 000), nato upad."),
        Q(SVET, 2, """Pojasnite eno negativno in eno pozitivno posledico reliefnih pragov na robu Afrike za izrabo reke Kongo.

Pojasnitev (negativna posledica): ______
Pojasnitev (pozitivna posledica): ______""",
          ["(1) negativna posledica, ena od: Zaradi brzic / strmega padca reka ni plovna v notranjost. / Zaradi brzic je "
           "plovnost od obale proti notranjosti kratka. / Zaradi brzic reka ni plovna od notranjosti do izliva.",
           "(1) pozitivna posledica, ena od: Zaradi strmega padca ima velik hidroenergetski potencial. / Zaradi strmega "
           "padca ima reka večje samočistilne sposobnosti. / Zaradi slapov je turistično privlačna."],
          dodatno=DVE2),
    ]),
    R("Svet 2", [
        Q(SVET, 1, "Obkrožite trditev, ki najbolje opisuje izdelke visoke tehnologije.\n\nTrži se predvsem znanje. · "
                   "Veliko vloženega fizičnega dela. · Majhna dodana vrednost. · Velika poraba energije. · Malo "
                   "raziskovalnega dela.",
          ["(1) Trži se predvsem znanje."]),
        Q(SVET, 2, """Opišite dva vpliva neokolonializma na razmere v številnih afriških državah.

1 ______
2 ______""",
          ["(2) dve od: gospodarska / politična odvisnost od nekdanjih kolonialnih držav; nadzor nekdanjih kolonialnih "
           "držav nad gospodarstvom; odtekanje kapitala; družbe imajo še gospodarski / politični vpliv; pogojevanje "
           "naložb in pomoči; vsiljevanje (neustreznih) gospodarskih / političnih reform; ohranjanje nizkih okoljskih "
           "standardov; izkoriščanje afriškega prebivalstva / nizka cena delovne sile; netenje medetničnih sporov"]),
        Q(SVET, 2, """Na sliki 8 v barvni prilogi so s črkami od A do D prikazane gostote poselitev in skupni BDP v štirih izmed petih brazilskih regij. Imenujte regijo z najnižjo gostoto poselitve in opišite eno izmed gospodarskih značilnosti te regije.

Regija: ______
Opis: ______""",
          ["(1) Sever",
           "(1) ena od: lesna industrija / izvoz lesa; nahajališča rud / rudarstvo; živinorejske farme; naftna črpališča; "
           "vodna energija / gradnja hidroelektrarn; razvoj turizma; pristanišča ob Amazonki; (prosta) trgovina …"],
          slika="Slika 8 (barvna priloga): stolpčni graf gostote poselitve brazilskih regij: A okoli 4 preb./km², B okoli "
                "30, C okoli 8, D okoli 78, jug okoli 44; tortni diagram skupnega BDP: 49 %, 15 %, 12 %, 8,3 % in 4,7 %."),
        Q(SVET, 2, """Na sliki 9 v barvni prilogi sta s črkama A in B označeni različni industrijski območji v ZDA. Vpišite črko B pred trditvi, ki ustrezno opisujeta prikazana območja.

______ Industrijsko območje se je razvilo zaradi bližine nahajališč premoga in železove rude.
______ Razvoj teh panog industrije je povezan z univerzitetnimi središči in različnimi raziskovalnimi ustanovami.
______ V Silicijevi dolini se je razvilo najpomembnejše ameriško središče mikroelektronike.
______ K razvoju industrijskih kompleksov so pripomogle plovne reke.""",
          ["(2) B pri drugi trditvi (univerzitetna središča in raziskovalne ustanove) in pri tretji trditvi (Silicijeva "
           "dolina)"],
          slika="Slika 9 (barvna priloga): zemljevid industrijskih območij ZDA: A (modro) – stara industrijska območja ob "
                "Velikih jezerih in na severovzhodu; B (roza) – nova območja na jugu in zahodu (Kalifornija, Phoenix, "
                "Teksas, Florida, Seattle)."),
        Q(SVET, 3, """Na sliki 5 sta grafikona, ki predstavljata sestavo BDP-ja po sektorjih dejavnosti v Avstraliji in ZDA. Primerjajte sekundarni sektor v obeh državah in za vsako državo napišite gospodarsko panogo, ki predstavlja največji delež v izvozu države. Pojasnite razliko med državama v eni izmed navedenih gospodarskih panog.

Gospodarska panoga (ZDA): ______
Gospodarska panoga (Avstralija): ______
Pojasnitev: ______""",
          ["(1) dejavnost (ZDA): industrija",
           "(1) dejavnost (Avstralija): rudarstvo",
           "(1) ena od:",
           "• Avstralija je nastala v starejšem zemeljskem obdobju, zato ima veliko rud, ki jih pridobiva / izvaža.",
           "• V Avstraliji je zaradi večjega števila dnevnih kopov / poznejšega industrijskega razvoja večji delež "
           "izvoza rud.",
           "• V Avstraliji so že iz kolonialnih časov izkoriščali predvsem naravne vire / rude.",
           "• Avstralija spada med vodilne države po zalogah in izvozu mnogih rud.",
           "• ZDA so vodilna industrijska država na svetu in izvažajo veliko industrijskih izdelkov / izdelkov visoke "
           "tehnologije.",
           "• ZDA so se najhitreje industrijsko razvijale / dolga tradicija raznovrstne industrije.",
           "• ZDA varčujejo svoje naravne vire, zato jih ne pridobivajo / jih izvažajo manj …"],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk.",
          slika="Slika 5: tortna diagrama BDP po sektorjih: ZDA – primarne 1 %, sekundarne 19,5 %, terciarne 79,5 %; "
                "Avstralija – primarne 4 %, sekundarne 28 %, terciarne 68 %."),
    ]),
    R("Evropa 1", [
        Q(EVR, 2, """H gorovjema Evrope napišite geološko dobo njunega nastanka.

Skandinavsko gorovje: ______
Pireneji: ______""",
          ["(1) Skandinavsko gorovje, ena od: paleozoik / starejši paleozoik / silur",
           "(1) Pireneji, ena od: kenozoik / terciar / miocen"]),
        Q(EVR, 2, """K vsaki pokrajini napišite črko tiste trditve, ki najpravilneje opisuje njeno značilnost.

A Najpomembnejše industrijsko območje v pokrajini je Porurje.
B Nastala je v terciarju s tektonskim ugrezanjem.
C Pokrajino prekrivajo debele plasti paleozojskih sedimentov.
D Reke so v pleistocenu oblikovale doline v smeri vzhod–zahod.

______ Nemško-Poljsko nižavje
______ Panonska kotlina""",
          ["(1) Nemško-Poljsko nižavje: D", "(1) Panonska kotlina: B"]),
        Q(EVR, 2, "Slika 10 v barvni prilogi prikazuje ledeniško reliefno obliko v Skandinavskem gorovju. Pojasnite "
                  "nastanek te reliefne oblike.",
          ["(2) ena od:", "• Ledeniško dolino / U-dolino / dolino, ki jo je izdolbel ledenik, je zalilo morje.",
           "• Ledenik je oblikoval dolino, ki jo je zalilo morje.",
           "• Ledenik je razširil (poglobil / preoblikoval) rečno dolino, ki jo je zalilo morje."],
          dodatno=POJ2,
          slika="Slika 10 (barvna priloga): fotografija ozkega morskega zaliva med strmimi stenami s slapovi (fjord)."),
        Q(EVR, 2, """S pomočjo slike 11 v barvni prilogi, ki prikazuje geološko delitev Alp, imenujte sedimentno kamnino v Alpah, ki prevladuje severno in južno od Centralnih Alp, ter opišite njen nastanek.

Ime: ______
Opis: ______""",
          ["(1) apnenec",
           "(1) ena od: odlaganje / sprijemanje / sedimentacija / usedanje (odmrlih) morskih organizmov (v morju Tetis)"],
          slika="Slika 11 (barvna priloga): zemljevid Alp z osrednjim pasom Centralnih Alp (rjavo-oranžno) in mejo med "
                "Zahodnimi in Vzhodnimi Alpami; severno in južno od osrednjega pasu sta zeleno obarvana pasova."),
        Q(EVR, 2, """Pojasnite vpliv reliefa na večjo onesnaženost alpskih dolin zaradi tranzitnega prometa in opišite ukrep, ki ga je sprejela Švica za zmanjšanje te onesnaženosti.

Pojasnitev: ______
Opis: ______""",
          ["(1) pojasnitev, ena od: Alpske doline so slabo prevetrene, zato se onesnažen zrak zadržuje na njihovem dnu. / "
           "Za alpske doline je značilna temperaturna inverzija, zato se plini zadržujejo pod inverzijsko plastjo / je "
           "onesnaženost dna dolin velika.",
           "(1) opis, ena od: prepoved vožnje tovornjakov ponoči / ob koncu tedna / med prazniki; prepoved vožnje težkim "
           "tovornjakom (z maso več kot 28 ton); uvedba posebnih taks (na podlagi mase in prevoženih kilometrov); "
           "preusmeritev prometa na železnice; gradnja (baznih) predorov"],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk."),
    ]),
    R("Evropa 2", [
        Q(EVR, 2, """Opišite dve prednosti uvedbe evra v Sloveniji.

1 ______
2 ______""",
          ["(2) dve od: odprava menjave valute; lažje primerjanje cen; lažje nakupovanje; enostavnejše potovanje; "
           "odprava / znižanje transakcijskih stroškov; manjša nihanja deviznega tečaja; povečanje (mednarodne) "
           "trgovine; boljše zavarovanje pred tveganji / gospodarsko krizo; lažji dostop do kapitala; stabilna valuta …"]),
        Q(EVR, 2, "Obkrožite črki pred pravilnima trditvama.",
          ["(1) B", "(1) C"],
          izbire=["Madžarska in Romunija sta šele začeli pristopna pogajanja za vstop v Evropsko unijo.",
                  "Vsaka država članica prevzame vodenje Sveta Evropske unije za šest mesecev.",
                  "Evropsko komisijo sestavljajo komisarji, iz vsake države po eden, ki so odgovorni za posamezna "
                  "področja (npr. kmetijstvo).",
                  "Volitve poslancev v Evropski parlament potekajo vsakih šest mesecev."]),
        Q(EVR, 2, """Opišite dva izmed pogojev, ki ju mora izpolnjevati država za vstop v Evropsko unijo.

1 ______
2 ______""",
          ["(2) dve od: kandidatka mora biti evropska država; usklajenost zakonodaje (z evropskim pravnim redom); "
           "stabilne politične institucije; spoštovanje demokracije / volilna pravica / večstrankarski sistem; "
           "spoštovanje človekovih pravic; zaščita / spoštovanje manjšin; tržno gospodarstvo / sposobnost spopadanja s "
           "konkurenco na trgu EU; stabilnost tečaja valute; nizke obrestne mere; nizek proračunski primanjkljaj; "
           "stabilnost cen / nizka inflacija; vzdržnost javnih financ / javni dolg ne sme presegati 60 % BDP; "
           "sposobnost prevzemanja obveznosti članstva v EU"]),
        Q(EVR, 2, """Preberite besedilo in pojasnite pozitivni učinek programa Erasmus+ na zaposlovanje mladih.

Erasmus+ je program EU za izobraževanje, usposabljanje, mlade in šport v Evropi. Začel se je zgolj kot program študijskih izmenjav, danes pa je veliko več, saj milijonom evropskih prebivalcev omogoča študij, usposabljanje, delovno izkušnjo ali prostovoljsko delo v tujini. Prav tako ponuja možnosti mednarodnega sodelovanja podjetjem, organizacijam in univerzam ter podpira vzdržni razvoj visokega šolstva v partnerskih državah.
V Erasmus+ je v njegovih 30 letih obstoja sodelovalo več kot 9 milijonov ljudi, samo leta 2017 pa je bilo v aktivnosti programa vključenih skoraj 800.000 Evropejcev. Evropski parlament je predlagal trikratno povečanje sredstev za Erasmus+, kar pomeni, da bo v njem lahko sodelovalo več ljudi.
(Vir: europarl.europa.eu)""",
          ["(2) ena od:",
           "• Zaradi izkušenj z delom / študijem v tujini mladi lažje najdejo prvo zaposlitev / so bolj zanimivi "
           "delodajalcem.",
           "• Zaradi možnosti usposabljanja znotraj podjetij / organizacij / univerz mladi hitreje dobijo zaposlitev.",
           "• Zaradi vključenosti podjetij / organizacij v program Erasmus+ ta odpirajo nova delovna mesta.",
           "• Zaradi mednarodnih izkušenj se mladi pogosteje odločajo za ustanovitev lastnih podjetij / kandidirajo za "
           "delovna mesta v tujini.",
           "• Zaradi boljšega znanja tujih jezikov so mladi bolj zaposljivi …"],
          dodatno=POJ2),
        Q(EVR, 2, "Pomagajte si s sliko 6 ter z opisom vzroka in posledice pojasnite pozitivni vpliv nepovratnih "
                  "sredstev za mlade kmete na razvoj podeželja v Sloveniji.",
          ["(2) ena od:",
           "• Ker bodo mladi ostali na posestvih, se bo ohranila poselitev / bo depopulacija ustavljena.",
           "• Ker bodo mladi ostali na kmetijah, se bo ohranila kulturna pokrajina / se bo ustavilo zaraščanje / "
           "deagrarizacija.",
           "• Ker bodo kmetje lahko kupili stroje / opremo / zemljišča, bodo ostali na podeželju / bodo nadaljevali "
           "obdelovanje kmetijskih zemljišč.",
           "• Ker se bodo lahko izobraževali, bodo uvajali trajnostne / okolju prijazne načine kmetovanja.",
           "• Ker bodo na kmetijah ostali mladi, bo več naložb v dopolnilne dejavnosti / turizem na kmetiji …"],
          dodatno=POJ2,
          slika="Slika 6: infografika »Nepovratna sredstva za mlade kmete«: neugodna starostna struktura (povprečni "
                "kmet 57 let, le okoli 5 % pod 35 let), pomoč za zagon dejavnosti 45 000 € ali 18 600 €, pogoji "
                "(prevzem kmetije, poslovni načrt, 6–80 ha površin), cilj spodbujanje medgeneracijskega prenosa."),
    ]),
]

RAZ1 = {
    1: "Podnebni dejavnik je topel morski tok (ostalo so podnebni elementi). Ob obali dvigne temperature, prinese več "
       "padavin in zmanjša temperaturno amplitudo.",
    2: "Poleti se nad Azori razširi Azorski anticiklon: v Evropi je jasno, suho in vroče.",
    3: "Seštevek mesečnih padavin je okoli 880 mm. Največ padavin pade v hladnem delu leta (maj–avgust je na južni "
       "polobli zima).",
    4: "Pozimi se celina ohladi in nad osrednjo Azijo nastane Sibirski anticiklon. Ob ekvatorju in na polarni fronti je "
       "nizek tlak, nad Indijskim oceanom pozimi prav tako.",
    5: "Topla suha poletja in deževne mile zime na južni polobli kažejo sredozemsko podnebje – jugozahodna Avstralija "
       "(Perth).",
    6: "B leži okoli 50° s. g. š., v zmernem pasu z zahodnimi vetrovi in letnimi časi. Obalna gorovja dvigujejo vlažen "
       "zrak s Pacifika, zato je na privetrni strani veliko padavin, v višinah pa je hladneje.",
    7: "Reka A je Murray, ki se izliva v Indijski ocean na jugu Avstralije.",
    8: "Najdaljša kitajska reka je Modra reka (Jangce). Ob gradnji jezu Treh sotesk je akumulacijsko jezero poplavilo "
       "mesta in vasi, zato so preselili več kot milijon ljudi.",
    9: "Iz rek Amudarja in Sirdarja so speljali vodo za namakanje bombažnih polj, zato v Aralsko jezero priteka premalo "
       "vode in jezero se je skoraj izsušilo.",
    10: "Višek pretoka poleti je posledica poletnega monsuna z obilnim deževjem (in taljenja snega v Himalaji) – južna "
        "Azija.",
    11: "Zaradi slapov in brzic na robu celine Kongo ni ploven od notranjosti do morja. Velik padec pa daje ogromen "
        "hidroenergetski potencial (Inga).",
    12: "Pri izdelkih visoke tehnologije je vrednost predvsem v znanju in raziskavah, ne v surovinah in fizičnem delu.",
    13: "Nekdanje kolonialne sile in tuje družbe še vedno nadzorujejo afriška gospodarstva: kapital odteka, pomoč je "
        "pogojena, izkoriščajo poceni delovno silo in nizke okoljske standarde.",
    14: "Najmanj gosto poseljena je regija Sever (A, Amazonija). Tam izkoriščajo les, rude in vodno energijo, razvija se "
        "živinoreja.",
    15: "B so nova industrijska območja »sončnega pasu«, povezana z univerzami in raziskavami, s Silicijevo dolino. Premog, "
        "železova ruda in plovne reke so značilni za stara območja A.",
    16: "Največji del izvoza ZDA so industrijski izdelki, Avstralije pa rude. Avstralija je stara celina z bogatimi "
        "rudišči in pozno industrializacijo, ZDA pa imajo dolgo industrijsko tradicijo.",
    17: "Skandinavsko gorovje je nastalo v paleozoiku (kaledonska orogeneza), Pireneji v terciarju (alpidska "
        "orogeneza).",
    18: "Po Nemško-Poljskem nižavju so ledeniške vode v pleistocenu tekle od vzhoda proti zahodu (pradoline) – D. "
        "Panonska kotlina se je v terciarju tektonsko ugreznila – B.",
    19: "Na sliki je fjord: ledenik je v pleistocenu poglobil rečno dolino v U-dolino, po umiku ledu jo je zalilo morje.",
    20: "Severno in južno od Centralnih Alp prevladuje apnenec. Nastal je v morju Tetis z usedanjem lupin in ogrodij "
        "odmrlih morskih organizmov.",
    21: "Ozke alpske doline so slabo prevetrene, pozimi je pogost temperaturni obrat, zato izpušni plini ostanejo pri "
        "dnu. Švica je tovorni promet preusmerila na železnico (bazni predori, takse, prepoved nočne vožnje).",
    22: "Z evrom ni več menjave valute in stroškov menjave, cene je laže primerjati, potovanja in trgovina so "
        "enostavnejši, valuta pa je stabilna.",
    23: "Predsedovanje Svetu EU se menja vsakih šest mesecev (B). Vsaka država ima enega komisarja (C). Madžarska in "
        "Romunija sta že članici, volitve v Evropski parlament so vsakih pet let.",
    24: "Kandidatka mora biti evropska demokratična država s pravno državo, spoštovanjem človekovih pravic in manjšin, "
        "delujočim tržnim gospodarstvom in usklajeno zakonodajo.",
    25: "Študij in delo v tujini prineseta mladim izkušnje, znanje jezikov in poznanstva, zato so bolj zaposljivi pri "
        "delodajalcih.",
    26: "Nepovratna sredstva omogočijo mladim prevzem in posodobitev kmetije, zato ostanejo na podeželju: poselitev se "
        "ohrani, zemlja se obdeluje, kulturna pokrajina se ne zarašča.",
}

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 2: Obča geografija – Geografija Slovenije
# ---------------------------------------------------------------------------------------------------------------
POLA2 = [
    R("Obča", [
        Q(OBCA, 2, """Pri vsaki trditvi obkrožite demografski pojem, ki ga trditev opisuje.

V letu 2018 se je v Slovenijo priselilo 28.455, iz nje pa izselilo 13.527 prebivalcev.
dnevna migracija · depopulacija · demografska eksplozija · migracijski saldo

Leta 2018 je v Sloveniji več kot polovica delovno aktivnih oseb, to je 457.000, odhajala na delo v drugo občino.
dnevna migracija · depopulacija · demografska eksplozija · migracijski saldo""",
          ["(1) migracijski saldo", "(1) dnevna migracija"]),
        Q(OBCA, 2, """Slika 1 prikazuje naravno gibanje prebivalstva skozi štiri obdobja razvoja družbe. K vsaki trditvi napišite DA, če je pravilna, in NE, če je napačna.

______ Najvišja rodnost je bila v obdobju pospešene industrializacije.
______ Rast števila prebivalcev je bila najvišja na prehodu iz industrijske v poindustrijsko družbo.""",
          ["(1) NE", "(1) NE"],
          slika="Slika 1: model demografskega prehoda v štirih obdobjih od kmetijske do poindustrijske družbe: rodnost in "
                "smrtnost sta v 1. obdobju visoki (okoli 40 ‰), v 2. obdobju smrtnost hitro pade, rodnost ostane "
                "visoka (največji naravni prirastek), v 3. obdobju pade tudi rodnost, v 4. sta obe nizki; krivulja "
                "števila prebivalcev narašča."),
        Q(OBCA, 2, """Imenujte družbeno sestavo prebivalstva, ki jo ponazarja slika 2, in opišite vzrok za uporabo takih napisov v Sloveniji.

Ime družbene sestave: ______
Opis: ______""",
          ["(1) ena od: narodnostna / etnična / jezikovna sestava",
           "(1) ena od: tam živi italijanska narodnostna manjšina; na tem območju je italijanski jezik enakopraven "
           "slovenskemu; obvezna uporaba dvojezičnih napisov; uzakonjena pravica uporabe italijanskega jezika"],
          slika="Slika 2: fotografija dvojezične table ob vstopu v Piran: »Piran – Pirano«, »Gibanje omejeno – "
                "Circolazione limitata«."),
        Q(OBCA, 2, """Iz legende na sliki 9 v barvni prilogi izpišite gostoto prebivalstva države, v kateri je Porurje, in opišite družbenogeografski dejavnik, ki je odločilno vplival na gostoto poselitve Porurja.

Gostota poselitve: ______
Opis: ______""",
          ["(1) 101–300",
           "(1) ena od: (dobra) gospodarska razvitost; nahajališča surovin (železove rude); nahajališča energetskih virov "
           "(premoga); razvita industrija; zgodnja industrializacija; razvit terciarni / kvartarni sektor; možnost "
           "zaposlitve; več delovnih mest; dobre prometne povezave; možnost izobraževanja"],
          slika="Slika 9 (barvna priloga): zemljevid gostote poselitve sveta po državah (preb./km²): do 10, 11–50, 51–100, "
                "101–300, nad 300."),
        Q(OBCA, 2, """Z opisom vzroka in posledice pojasnite demografsko in gospodarsko posledico suburbanizacije v podeželskih naseljih.

Pojasnitev (demografska): ______
Pojasnitev (gospodarska): ______""",
          ["(1) demografska, ena od:",
           "• Zaradi priseljevanja (predvsem mlajšega) prebivalstva je naravni prirastek višji.",
           "• Zaradi priseljevanja se spreminja starostna / izobrazbena / ekonomska ali zaposlitvena sestava.",
           "• Zaradi možnosti zaposlovanja v sekundarnem in terciarnem sektorju se manjša delež zaposlenih v kmetijstvu.",
           "• Prebivalstvo je še vedno zaposleno v mestu, zato je veliko dnevnih migrantov.",
           "• Zaradi priseljevanja se veča število prebivalcev / gostejša poselitev.",
           "(1) gospodarska, ena od:",
           "• Zaradi boljših prometnih povezav se podeželska naselja širijo / nastajajo stanovanjske / oskrbne / "
           "industrijske / obrtne cone.",
           "• Zaradi selitve industrije / terciarnih dejavnosti iz mesta so boljše prometne / informacijske povezave.",
           "• Zaradi selitve industrije / terciarnih dejavnosti se na podeželju opušča kmetijska dejavnost.",
           "• Zaradi selitve industrije / terciarnih dejavnosti se na podeželju poveča možnost zaposlitve."],
          dodatno="Za popolni pojasnitvi 2 točki, za eno popolno pojasnitev ali dva opisa 1 točka."),
    ]),
    R("Slovenija 1", [
        Q(SLO, 2, """Navedite eno naravno nesrečo, ki pogosteje ogroža slovenske gozdove poleti, in eno, ki jih ogroža pogosteje pozimi. Navedeni naravni nesreči naj bosta različni.

Poleti: ______
Pozimi: ______""",
          ["(1) poleti, ena od: vetrolom / požari", "(1) pozimi, ena od: žled / snegolom / vetrolom"]),
        Q(SLO, 2, """Opišite en naravni in en družbeni vzrok za visok delež gozda v Sloveniji.

Naravni vzrok: ______
Družbeni vzrok: ______""",
          ["(1) naravni, ena od: razgiban relief (pomanjkanje ravnin); strmina reliefa; hribovit relief; kraški relief; "
           "slabo rodovitne prsti",
           "(1) družbeni, ena od: opuščanje kmetijstva / deagrarizacija; staranje (kmečkega) prebivalstva; velika skrb "
           "za gospodarno ravnanje z gozdovi; depopulacija; zavarovana območja; ogozdovanje"]),
        Q(SLO, 2, "Obkrožite črki pred pravilnima trditvama.",
          ["(1) C", "(1) D"],
          izbire=["Na pestrost prsti v Sloveniji najbolj vplivata podnebje in raznovrsten relief.",
                  "V Ljubljanski kotlini so se na nanosih proda in peska razvile kisle prsti.",
                  "V gorskem svetu so se na pobočjih iz trdih karbonatnih kamnin razvile plitve prsti.",
                  "Gozdna meja v alpskih pokrajinah je višja kakor na visokih planotah Dinarskokraških pokrajin."]),
        Q(SLO, 2, """Na sliki 3 so s črkami označena območja z različnimi tipi prsti. K vsaki trditvi napišite črko, ki označuje značilnosti območja, ki ga trditev opisuje.

______ Distrična rjava prst spada med najrodovitnejše prsti.
______ Prst na apnencu in dolomitu ima izprane karbonate, ima rjav horizont, je ilovnata, kjer je debelejša, je primerna tudi za njive.
______ Kamninska sestava je silikatna, zato so nastale zelo kisle prsti, na katerih uspevajo zlasti iglavci.""",
          ["(2) A; D; E"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka.",
          slika="Slika 3: nemi zemljevid Slovenije s črkami: A na severovzhodu (Pomurje), B v Julijskih Alpah, C na Krasu, "
                "D na Dolenjskem, E na Pohorju; številka 1 je v osrednji Sloveniji (Ljubljansko barje)."),
        Q(SLO, 2, """Pojasnite vpliv reliefa in vpliv kamninske podlage na značilnosti prsti na območju, ki je na sliki 3 v nalogi 9 označeno s številko 1.

Pojasnitev (vpliv reliefa): ______
Pojasnitev (vpliv kamninske podlage): ______""",
          ["(1) vpliv reliefa: Zaradi uravnanega reliefa / ugreznine / najnižjega reliefa Ljubljanske kotline se voda "
           "zadržuje / so prsti mokrotne / šotne / debelejše.",
           "(1) vpliv kamninske podlage: Zaradi nanosov ilovice in gline so prsti mokrotne / slabo zračne / zbite."],
          dodatno=DVE2),
    ]),
    R("Slovenija 2", [
        Q(SLO, 2, """Imenujte turistična kraja, ki sta na sliki 4 označena s črkama A in B.

A: ______
B: ______""",
          ["(1) A: Kranjska Gora", "(1) B: Bovec"],
          slika="Slika 4: zemljevid pohodniške poti Juliana okoli Triglavskega narodnega parka; A je na severu v Zgornjesavski "
                "dolini zahodno od Jesenic, B na zahodu v zgornjem Posočju severno od Kobarida."),
        Q(SLO, 2, """Cestni odsek med Ljubljano in Jesenicami je del kraka avtocestnega križa in del enega izmed evropskih prometnih koridorjev. Imenujte ju.

Krak avtocestnega križa: ______
Evropski prometni koridor: ______""",
          ["(1) Ilirika / A2", "(1) X. / deseti koridor / 10."]),
        Q(SLO, 2, """Glede na besedilo opišite dva vpliva pohodniške poti Juliana na trajnostni razvoj pokrajine Triglavskega narodnega parka.

NOVA POHODNIŠKA POT OKROG TRIGLAVA
Snovalci nove pohodne poti so pri njenem načrtovanju želeli razbremeniti najbolj obiskane turistične točke Triglavskega narodnega parka, saj so večji del poti speljali daleč stran od njih. Pot se tako vije po robu Julijskih Alp in Triglavskega narodnega parka, skozi številne vasi, v katere turisti ponavadi ne zaidejo, in čudovito pokrajino, ki bo turiste navdušila s svojo raznovrstnostjo. Vsak pohodnik bo tako imel možnost spoznati bogato naravno in kulturno dediščino tega območja z neizmernim biotskim bogastvom.
Juliana bo omogočila domačinom, da obiskovalcem predstavijo svoje rokodelske in kulinarične izdelke, gostinsko ponudbo in ponudbo doživetij. Pohodniška pot tako lokalnemu prebivalstvu odpira nove možnosti za ohranitev vasi in kulturne pokrajine.

1 ______
2 ______""",
          ["(2) dve od: (turistična) razbremenitev Triglavskega narodnega parka; ponudba / prodaja domačih izdelkov; "
           "ohranjanje poselitve / zmanjšanje odseljevanja; ohranjanje kulturne dediščine / obnavljanje stavb v "
           "tradicionalnem slogu; ohranjanje čistih virov pitne vode; ohranjanje biotske pestrosti; ohranjanje "
           "habitatov; ohranitev rabe tal …"]),
        Q(SLO, 2, """Pojasnite dve različni spremembi v zunanji podobi naselij zaradi razvoja turizma.

1 ______
2 ______""",
          ["(2) dve od:",
           "• Zaradi želje po povečani dostopnosti kraja uredijo / zgradijo prometno infrastrukturo.",
           "• Zaradi večje privlačnosti kraja uredijo okolico.",
           "• Zaradi širitve turistične ponudbe zgradijo kolesarske / pešpoti / učne / rekreacijske poti / kulturne / "
           "športne / trgovske objekte.",
           "• Zaradi turističnega povpraševanja se povečajo bivalne zmogljivosti / gradijo hotele / apartmaje / se "
           "naselje širi / se spreminja namembnost poslopij / se kmetijska zemljišča spreminjajo v gradbene parcele …"],
          dodatno=DVE2),
        Q(SLO, 2, "Z opisom vzroka in posledice pojasnite en problem, ki omejuje Luko Koper pri njenem nadaljnjem "
                  "razvoju.",
          ["(2) ena od:",
           "• Ker Luko Koper obdaja zavarovano območje / naravni rezervat / Škocjanski zatok, se ne more širiti.",
           "• Zaradi pomanjkanja prostora najemajo skladišča zunaj Kopra / v Sežani.",
           "• Zaradi litoralizacije / interesa drugih gospodarskih dejavnosti (industrije, turizma, kmetijstva) se ne "
           "morejo širiti.",
           "• Zaradi hrupa / onesnaževanja morja / nevarnosti nesreč se javnost / okoljevarstveniki z njenim širjenjem "
           "ne strinjajo.",
           "• Zaradi povečane količine pretovora je potreben drugi tir / je prometna infrastruktura preobremenjena.",
           "• Zaradi prepočasne gradnje drugega tira Luka Koper ne more povečati pretovora / razširiti ponudbe.",
           "• Zaradi plitvosti morja v pristanišče ne morejo pripluti večje ladje / morsko dno poglabljajo."],
          dodatno=POJ2),
    ]),
    R("Slovenija – pokrajine 1", [
        Q(POK, 2, """Pred trditve, ki opisujejo značilnosti Predalpskih pokrajin, napišite DA, če je trditev pravilna, in NE, če je napačna.

______ Predalpske pokrajine se razprostirajo zahodno, južno in vzhodno od Ljubljanske kotline.
______ Ljubljanska in Velenjska kotlina sta edini kotlini v Predalpskih pokrajinah.
______ V Predalpskih pokrajinah je pestra geološka zgradba.""",
          ["(2) NE; NE; DA"],
          dodatno=TRI),
        Q(POK, 2, """Sliki 5 in 6 prikazujeta geološko zgradbo dveh Predalpskih pokrajin. Na črto pod vsako sliko vpišite ime pokrajine, katere geološke značilnosti so prikazane na posamezni sliki. Izbirajte med: Brkini, Ljubljanska kotlina (brez Ljubljanskega barja), Posavsko hribovje, Pohorje.

Slika 5: ______
Slika 6: ______""",
          ["(1) slika 5: Ljubljanska kotlina (brez Ljubljanskega barja)", "(1) slika 6: Posavsko hribovje"],
          slika="Slika 5: stolpčni graf kamnin – močno prevladuje karbonatni prod, grušč in til (okoli 70 %). Slika 6: "
                "pestra sestava – dolomit, kremenov peščenjak in konglomerat, glinovec in meljevec, apnenec, lapor."),
        Q(POK, 2, """Na sliki 10 v barvni prilogi je s črko A označen največji kraj v eni izmed pokrajin predalpskega hribovja. Imenujte pokrajino, v kateri leži označeni kraj, in napišite gospodarsko panogo, ki je najbolj prispevala k razvoju omenjenega kraja.

Ime pokrajine: ______
Gospodarska panoga: ______""",
          ["(1) ena od: Idrijsko-Cerkljansko hribovje / Idrijsko hribovje / Zahodno predalpsko hribovje",
           "(1) rudarstvo"],
          slika="Slika 10 (barvna priloga): reliefni zemljevid med Tolminom, Škofjo Loko, Vrhniko in Novo Gorico; A je kraj "
                "v dolini severovzhodno od Nove Gorice, med Cerknim in Žirmi (Idrija)."),
        Q(POK, 2, "Pojasnite vpliv reliefa na razvoj ene izmed primarnih dejavnosti v pokrajini, ki ste jo imenovali v "
                  "nalogi 18.",
          ["(2) ena od:", "• Zaradi razgibanega / strmega / višjega reliefa se je razvilo gozdarstvo.",
           "• Zaradi razgibanega / strmega / višjega reliefa se je razvila živinoreja.",
           "• Zaradi razgibanega / strmega / višjega reliefa je malo poljedelstva."],
          dodatno=POJ2),
        Q(POK, 2, "Pojasnite vpliv prevladujoče kamnine iz slike 5 v nalogi 17 na značilnosti prsti in s tem na "
                  "kmetijsko rabo tal v tej pokrajini.",
          ["(2) ena od:",
           "• Razvile so se evtrične rjave prsti, kar je vplivalo na razvoj poljedelstva / veliko njiv / polj.",
           "• Razvile so se bazične / rodovitne / debele / zračne prsti, kar je vplivalo na razvoj poljedelstva …"],
          dodatno=POJ2),
    ]),
    R("Slovenija – pokrajine 2", [
        Q(POK, 2, """Imenujte reki, ki sta na sliki 7 označeni s črkama A in B.

A: ______
B: ______""",
          ["(1) A: Vipava", "(1) B: Rižana"],
          slika="Slika 7: nemi zemljevid jugozahodne Slovenije z rečno mrežo: A je reka v dolini severovzhodno od Gorice, "
                "B reka, ki se izliva v Koprski zaliv; C in D sta na toku Notranjske reke (C pri Škocjanu, D višje v "
                "toku pri Ilirski Bistrici); 1 je ob obali, 2 v notranjosti na jugovzhodu."),
        Q(POK, 2, """Na sliki 7 v nalogi 21 sta s črkama C in D označeni dve območji Notranjske reke. Izpišite črko območja, kjer reka ponikne, in opišite vzrok za to.

Črka območja: ______
Opis: ______""",
          ["(1) C",
           "(1) ena od: prehod s flišnega na kraški svet; ponor v Škocjanskih jamah; prehod z neprepustne na prepustno "
           "podlago; reka priteče na kras / apnenec / prepustno podlago"]),
        Q(POK, 2, "Obkrožite črki pred pravilnima trditvama.",
          ["(1) B", "(1) C"],
          izbire=["Srednjeveško jedro Nove Gorice je na današnji meji med Italijo in Slovenijo.",
                  "Gričevje Goriških brd ima zaradi lege v termalnem pasu dobre pogoje za gojenje vinske trte in češenj.",
                  "Litoralizacija vpliva na višje cene zemljišč.",
                  "Dvojnost kamninske zgradbe Obsredozemskih pokrajin se kaže v prepletu apnenca in dolomita."]),
        Q(POK, 2, """S pomočjo besedila opišite dve rešitvi za ohranjanje kakovosti morja ob slovenski obali.

Koprska občina je zjutraj ugotovila, da so se fekalne vode iztekale v morje pri Žusterni, in zato na tamkajšnjem kopališču izobesila rdečo zastavo. Agencija RS za okolje (Arso) in Nacionalni inštitut za javno zdravje do nadaljnjega odsvetujeta kopanje med kopališčem Žusterna pri Kopru in kopalnim območjem Žusterna – Avtokamp Jadranka.
(Vir: siol.net)

1 ______
2 ______""",
          ["(2) dve od: gradnja čistilnih naprav; redne meritve / obveščanje o kakovosti vode; ureditev iztokov v morje "
           "daleč od kopaliških območij; ureditev kanalizacije / priključitev vseh objektov na kanalizacijo; poostren "
           "nadzor nad iztoki iz gospodinjstev in drugih objektov; vzdrževanje kanalizacije …"]),
        Q(POK, 2, """Klimograma A in B na sliki 8 prikazujeta podnebne značilnosti krajev, ki sta na sliki 7 v nalogi 21 označena s številkama 1 in 2. Na črto napišite črko klimograma, ki na sliki 7 prikazuje značilnosti kraja, označenega s številko 2, in pojasnite svojo odločitev.

Črka klimograma kraja 2: ______
Pojasnitev: ______""",
          ["(1) A",
           "(1) ena od: Zaradi višjih nadmorskih višin so v notranjosti Obsredozemskih pokrajin nižje temperature. / "
           "Zaradi višjega reliefa je v notranjosti več padavin. / Zaradi večje nadmorske višine so v notranjosti "
           "temperature nižje in je več padavin."],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk. Pravilne so tudi rešitve, ki se "
                  "nanašajo na obalne dele.",
          slika="Slika 8: klimogram A – več padavin (80–150 mm na mesec, višek jeseni), julij okoli 20 °C, januar okoli "
                "1 °C; klimogram B – manj padavin (55–115 mm), julij okoli 23 °C, januar okoli 4 °C."),
    ]),
]

RAZ2 = {
    1: "Razlika med priseljenimi in izseljenimi je migracijski saldo. Vsakodnevna vožnja na delo v drugo občino je "
       "dnevna migracija.",
    2: "Najvišja rodnost je bila v kmetijski družbi (1. obdobje), ne med industrializacijo (NE). Število prebivalcev "
       "najhitreje raste v 2. in 3. obdobju, ko je naravni prirastek največji, ne na prehodu v poindustrijsko družbo "
       "(NE).",
    3: "Dvojezična tabla kaže narodnostno (jezikovno) sestavo. V Slovenski Istri živi italijanska narodna skupnost, zato "
       "je italijanščina tam enakopravna in napisi so obvezno dvojezični.",
    4: "Nemčija ima 101–300 preb./km². Porurje je gosto poseljeno, ker se je na premogu in železu zgodaj razvila težka "
       "industrija, ki je privabila veliko delavcev.",
    5: "Mladi iz mesta se selijo na podeželje: prebivalcev in otrok je več, večina pa se vozi na delo v mesto. Ob "
       "boljših cestah nastajajo stanovanjske in poslovne cone, kmetijstvo se opušča.",
    6: "Poleti gozdove ogrožajo požari in viharji (vetrolom), pozimi žled in sneg (snegolom).",
    7: "Slovenija je hribovita in kraška, s slabimi prstmi, zato je gozdu prepuščenih veliko površin. Ker kmetje "
       "opuščajo obdelavo, se zemljišča zaraščajo.",
    8: "Na trdih apnencih v gorah so prsti plitve (C), gozdna meja pa je v Alpah višja kot na dinarskih planotah, kjer "
       "jo znižujejo burja in mraz (D). Pestrost prsti določata predvsem kamnine in relief; na karbonatnem produ "
       "Ljubljanske kotline so evtrične prsti.",
    9: "Po ključu: distrične rjave prsti na severovzhodu (A, Pomurje); rjave pokarbonatne prsti na Dolenjskem (D); "
       "kisle prsti na silikatnem Pohorju z iglavci (E).",
    10: "Ljubljansko barje je ugreznina, najnižji in uravnan del kotline, kjer voda zastaja. Na nanosih gline in "
        "ilovice so prsti mokrotne, šotne in slabo zračne.",
    11: "Kraj A na severu je Kranjska Gora, kraj B v zgornjem Posočju je Bovec.",
    12: "Avtocesta Ljubljana–Jesenice je del kraka Ilirika (A2) in X. panevropskega koridorja.",
    13: "Pot preusmeri turiste stran od najbolj obleganih točk parka, domačinom pa omogoči prodajo izdelkov in storitev, "
        "zato vasi ostanejo poseljene, dediščina se ohranja.",
    14: "Zaradi turizma naselja dobijo nove ceste in parkirišča, hotele in apartmaje, kolesarske poti in urejeno "
        "okolico; nekdanja gospodarska poslopja dobijo novo namembnost.",
    15: "Luka Koper se ne more širiti, ker jo obdajata mesto in naravni rezervat Škocjanski zatok, okolica pa nasprotuje "
        "hrupu in onesnaževanju. Pojasni vzrok in posledico.",
    16: "Predalpske pokrajine so severno, zahodno, vzhodno in južno okoli Ljubljanske kotline; poleg Ljubljanske in "
        "Velenjske so še Celjska, Slovenjgraška in druge kotline (NE, NE). Geološka zgradba je pestra (DA).",
    17: "Karbonatni prod in grušč prevladujeta v Ljubljanski kotlini (slika 5). Pestra zgradba z dolomitom, "
        "peščenjakom in glinavcem je značilna za Posavsko hribovje (slika 6).",
    18: "A je Idrija v Idrijsko-Cerkljanskem hribovju; mesto se je razvilo zaradi rudnika živega srebra.",
    19: "Idrijsko-Cerkljansko hribovje je strmo in razgibano, zato je malo njiv; razvila sta se gozdarstvo in "
        "živinoreja.",
    20: "Na karbonatnem produ Ljubljanske kotline so nastale evtrične rjave prsti, ki so rodovitne in zračne, zato je "
        "veliko njiv.",
    21: "Reka A je Vipava, reka B, ki se izliva pri Kopru, je Rižana.",
    22: "Notranjska reka teče po flišu Brkinov, pri Škocjanu (C) pa priteče na apnenec in ponikne v Škocjanske jame.",
    23: "Goriška brda so v termalnem pasu, ugodnem za vinsko trto in češnje (B). Litoralizacija zviša cene zemljišč ob "
        "obali (C). Srednjeveško jedro je v Gorici (Italija), dvojnost kamnin pa je preplet apnenca in fliša.",
    24: "Kakovost morja ohranijo čistilne naprave, urejena kanalizacija z iztoki daleč od kopališč ter redne meritve "
        "in nadzor.",
    25: "Kraj 2 je v notranjosti, višje nad morjem: tam je hladneje in pade več padavin – klimogram A. Kraj 1 ob obali "
        "je toplejši in bolj suh (B).",
}
