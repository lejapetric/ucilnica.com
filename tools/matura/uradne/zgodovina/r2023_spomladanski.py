# Zgodovina, spomladanski rok 2023 (M231-511-1-1, M231-511-1-2, navodila M231-511-1-3)
LETO = 2023
ROK = "spomladanski"
DATUM = "7. junij 2023"
RIC = {
    "pola1": "https://www.ric.si/mma/M231-511-1-1.pdf/20231009133717/?m=1696851437",
    "pola2": "https://www.ric.si/mma/M231-511-1-2.pdf/20231009133730/?m=1696851450",
    "ocenjevanje": "https://www.ric.si/mma/M231-511-1-3.pdf/20231009133744/?m=1696851464",
}

STIRI = "Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka."
SEST = "Za šest pravilnih rešitev 3 točke, za pet ali štiri 2 točki, za tri ali dve 1 točka."

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 1: Obča zgodovina
# ---------------------------------------------------------------------------------------------------------------
POLA1 = [
    R("Od mestnih držav do prvih imperijev", [
        Q(STARI, 2, """Na območju Mezopotamije se je razvila prva civilizacija v zgodovini človeštva.

1.1. Katero ljudstvo je ustanovilo prve mestne državice v Medrečju?
1.2. Pojasnite, zakaj se je na tem območju razvila prva pisava – klinopis.""",
          ["(1) 1.1 – Sumerci",
           "(1) 1.2 – ena od: za lažje delovanje državne uprave; za trgovsko poslovanje; za beleženje davkov; za popisovanje "
           "pridelkov …"]),
        Q(STARI, 3, """Življenje na območju doline Nila je bilo odvisno od namakalnega poljedelstva.

Celotno starodavno življenje na območju doline Nila, ki je bila mirna, urejena in najmogočnejša od vseh rek na svetu, je bilo odvisno od obsega tega vsakoletnega napajanja. Celo najmanjša razlika v višini poplave, vsaka še tako neznatna sprememba v obsegu sneženja v etiopskih gorah ali v količini […] padavin v osrednji Afriki je lahko bodisi osiromašila bodisi obogatila življenje na območju reke.

2.1. Od česa so bile odvisne poplave v Egiptu?
2.2. V katerem letnem času je poplavljala reka Nil?
2.3. Pojasnite, zakaj je namakalno poljedelstvo pripeljalo do oblikovanja državnega uradniškega sistema.""",
          ["(1) 2.1 – od sneženja v etiopskih gorah in količine padavin v osrednji Afriki (za obe navedbi 1 točka)",
           "(1) 2.2 – poleti",
           "(1) 2.3 – ena od: Namakanje je zahtevalo tesno povezano družbo in sodelovanje po enotnem načrtu, zato se je "
           "razvilo osrednje vodenje (država z uradniki). …"]),
        Q(STARI, 3, "Zgodovino starega Egipta so zaznamovali številni faraoni.\n\nObkrožite črke pred tremi pravilnimi "
                    "trditvami.",
          ["(1) B", "(1) C", "(1) F"],
          izbire=["Največjo piramido Starega kraljestva je postavil faraon Džoser.",
                  "Faraon Sezostris III. je razpustil službo nomarhov in centraliziral državo.",
                  "Faraon Amenofis IV. je uvedel verovanje v enega boga Atona.",
                  "Howard Carter je leta 1944 v Gizi odkril znamenito Tutankamonovo grobnico.",
                  "V bitki pri Kadešu se je faraon Ramzes II. spopadel s Hiksi.",
                  "Bitka Ramzesa III. z ljudstvi z morja je znana kot najstarejša pomorska bitka v zgodovini."]),
        Q(STARI, 2, """Najpomembnejša zbirka zakonov in upravnih predpisov starega vzhoda je Hamurabijev zakonik.

4.1. Katero načelo se je uveljavilo v Hamurabijevem zakoniku?
4.2. Pojasnite, zakaj so vladarji potrebovali zakonike.""",
          ["(1) 4.1 – talionsko načelo (»oko za oko, zob za zob«)",
           "(1) 4.2 – ena od: za centralizacijo države; urejanje odnosov med sloji; pravosodni, upravni in družbeni red; kazni "
           "kot svarilo …"],
          slika="Slika 1: Hamurabijev zakonik."),
        Q(STARI, 2, """V bronasti dobi sta se na grških tleh razvili kretska (minojska) in mikenska kultura.

Povežite prvi visoki kulturi v grškem svetu z njihovo kulturno dediščino tako, da na črto v levem stolpcu vpišete ustrezno črko iz desnega stolpca: A Kreta · B Mikene

______ Atrejeva grobnica
______ kačja boginja
______ levja vrata
______ palača v Knososu""",
          ["(2) B; A; B; A"],
          dodatno=STIRI),
        Q(STARI, 2, """V času temnega obdobja se je razširil grški naselitveni prostor. Pri reševanju si pomagajte s sliko 4 v barvni prilogi.

6.1. Navedite tri plemena, ki so naselila grški prostor tudi na območju Male Azije.
6.2. Opišite, kako se je spremenilo življenje v temnem obdobju.""",
          ["(1) 6.1 – Dorci, Jonci in Eolci (za vse tri navedbe 1 točka)",
           "(1) 6.2 – dve od: pozabila se je pisava; propadla je arhitektura palač; upadlo je število prebivalcev in naselij; "
           "obrt je nazadovala; razpadla je prejšnja družbena hierarhija; plemstvo se je bogatilo s plenjenjem; nastale so "
           "majhne kraljevine …"],
          slika="Slika 4 (barvna priloga): poselitev Grčije po letu 1200 pr. n. št."),
        Q(STARI, 2, """Po koncu temnega obdobja so se v grškem svetu oblikovale polis. Polis je poleg mesta obsegala tudi pripadajoče ji podeželje.

Polis ne more obstajati iz desetih ljudi. Kakor v vsem, tako mora biti tudi v velikosti polis neka srednja mera: če je polis premajhna, ne more biti avtarkična, se pravi, ne more biti neodvisna, ker ne more zadovoljiti vseh lastnih potreb; če pa je prevelika, ji ni mogoče vladati, kajti »kakšen glas bi moral imeti glasnik, ki bi hotel sklicati vso to nepregledno množico«?

7.1. Katere so po mnenju Aristotela značilnosti polis?
7.2. Pojasnite, zakaj Grki niso oblikovali enotne države.""",
          ["(1) 7.1 – Polis mora biti srednje (prave) velikosti in avtarkična / neodvisna (za obe navedbi 1 točka).",
           "(1) 7.2 – dva od: prepričanje, da so manjše države boljše; razčlenjen, težko prehoden relief; delitev na "
           "plemena; različen čas nastanka polis"]),
        Q(STARI, 4, """Najpomembnejši polis v grškem svetu sta bili Sparta in Atene. Pri reševanju si pomagajte z besediloma in s sliko 5 v barvni prilogi.

Glavne institucije spartanske države, kot jih je določala t. i. Retra […], so bile naslednje: dvojno kraljestvo, tridesetčlanski svet starcev (gerousía; vanj sta bila vključena tudi oba kralja) in vojaški zbor (apélla). Na sodelovanju teh treh institucij so temeljile vse politične odločitve. […] Retra ne omenja eforov, ki naj bi bili imenovani šele več kot stoletje kasneje. […] Kot zastopniki demosa so vse bolj zmanjševali oblast kraljev, zlasti od 6. stol. naprej, dokler ni bila ta omejena v bistvu le na poveljevanje v vojski.

Areopag je izgubil ves politični vpliv, ohranil je le krvno sodstvo in pravico do nadzora v sakralnih zadevah. Oblast so si sedaj delili svet petstotih (boulé), sodišče zapriseženih (heliaía) in ljudski zbor (ekklesía). Vse te institucije so bile po sestavi tako rekoč množične. Osrednjo institucijo atenske demokracije, ljudski zbor […], so teoretično sestavljali vsi polnopravni moški državljani.

Obkrožite črko pred izbrano polis: A SPARTA · B ATENE

8.1. Naštejte tri politične organe v polis.
8.2. Navedite obliko državne ureditve v klasični dobi.
8.3. Katero vojaško zvezo je vodila ta polis in kje je bil njen sedež?
8.4. Opišite posledice njenega vojskovanja v peloponeški vojni.""",
          ["(1) 8.1 – A, tri od: geruzija (svet starcev); apela (ljudska / vojaška skupščina); eforat; dva kralja …; B, tri od: "
           "areopag; svet 500 (bule); eklezija (ljudska skupščina); helieja (ljudsko sodišče) …",
           "(1) 8.2 – A: kraljevina / monarhija; B: demokracija",
           "(1) 8.3 – A: Peloponeško zvezo s sedežem v Sparti; B: Delsko-atiško zvezo s sedežem na Delosu / v Atenah",
           "(1) 8.4 – A, dve od: premagali so Atene; uspeh proti odpravi na Sicilijo; zasužnjenje / poboj Atencev; hegemonija "
           "po vojni; niso uredili razmer v grškem svetu …; B, dve od: poraz in kapitulacija; izguba zunanjih posesti; "
           "podreti so morali Dolgi zid; razpustiti zvezo; oligarhija; izguba ladjevja …"],
          slika="Slika 5 (barvna priloga): zemljevid peloponeške vojne."),
        Q(STARI, 2, """Sredi 6. stoletja pr. Kr. so bili največja grožnja za grški svet Perzijci.

Odločilna za uspeh Grkov je nova taktika poveljnika Miltiada. Ta ukaže težko oboroženim hoplitom, naj v teku napadejo 1 km oddaljeno perzijsko vojsko; tako so manj časa tarča plohi perzijskih puščic in Perzijce presenetijo.

9.1. Opišite, zakaj je Grkom v tej bitki uspelo premagati Perzijce.
9.2. Pojasnite, kako so Atene po grško-perzijskih vojnah izkoristile svojo moč in ugled.""",
          ["(1) 9.1 – ena od: Perzijce so presenetili z Miltiadovo taktiko; poznali so teren; njihova taktika je bila "
           "učinkovitejša; Perzijci so jih pričakovali za obzidjem …",
           "(1) 9.2 – ena od: Postale so najpomembnejša polis; ustanovile so Delsko-atiško zvezo in upravljale njeno blagajno; "
           "dosegle so politično in vojaško premoč. …"]),
        Q(STARI, 3, "Nenehne vojne so povsem izčrpale grške polis. Zaton grških držav je izkoristila Makedonija, ki je "
                    "največji obseg dosegla z Aleksandrom Velikim.\n\nObkrožite črke pred tremi pravilnimi trditvami.",
          ["(1) A", "(1) E", "(1) F"],
          slika="Slika 2: makedonska falanga.",
          izbire=["Filip Makedonski je spremenil način vojskovanja in uvedel makedonsko falango.",
                  "Makedonska vojska je doživela dokončen poraz proti Grkom v bitki pri Hajroneji.",
                  "Po Aleksandrovi smrti je makedonski prestol zasedel Filip Makedonski.",
                  "Prvi spopad med makedonsko in perzijsko vojsko se je končal z zmago Perzijcev.",
                  "Aleksander Veliki se je imel za boga in je vladal kot orientalski absolutni vladar.",
                  "Grška kultura se je razširila vse do Indije."]),
        Q(STARI, 2, """Pred nastankom Rima je bila etnična sestava Apeninskega polotoka zelo pestra. Pri reševanju si pomagajte s sliko 6 v barvni prilogi.

11.1. Navedite štiri ljudstva, ki so se naselila na Apeninskem polotoku.
11.2. Pojasnite, kako so Etruščani vplivali na kulturni razvoj Rima.""",
          ["(1) 11.1 – štiri od: Etruščani; Grki; Kelti; italska plemena; Kartažani; Latini; Sabini; Umbri; Mesapijci …",
           "(1) 11.2 – dve od: gladiatorske igre; način verovanja; abeceda; poimenovanje s tremi imeni; slikarske tehnike; "
           "obok / kupola …"],
          slika="Slika 6 (barvna priloga): poselitev Apeninskega polotoka."),
        Q(STARI, 3, """Doba kraljevine v Rimu je trajala do odstavitve zadnjega rimskega kralja leta 509 pr. Kr.

Medtem je v Rimu zasedel prestol […] krut in predrzen tiran; kot pravi izročilo, so zaradi njega spodili dinastijo in uveljavili republiko. […] To je pomenilo konec etruščanske nadvlade v Rimu.

12.1. Kdo je bil zadnji rimski kralj?
12.2. Zakaj so ga Rimljani odstavili?
12.3. Pojasnite, kako so se v času kraljevine razlikovali patriciji in plebejci.""",
          ["(1) 12.1 – Tarkvinij Ošabni (Superbus)",
           "(1) 12.2 – ena od: zaradi njegove krutosti; vladal je kot tiran …",
           "(1) 12.3 – ena od: Plebejci so imeli slabši pravni in socialni položaj; patriciji so imeli privilegije in "
           "politične pravice, plebejci ne. …"]),
        Q(STARI, 5, """Rimsko zgodovino je zaznamovalo tako obdobje republike kot obdobje cesarstva. Pri reševanju si pomagajte z besediloma in s sliko 7 v barvni prilogi.

Republika, ki se je v zelo kratkem času iz majhne države razvila v sredozemsko velesilo, se je morala prej ali slej spopasti z naraščajočo družbeno neenakostjo, posledico osvajalske zunanje politike. Številne državljanske vojne so utrle pot družbenim in ustavnim spremembam. […] Rimska družba je zašla v hudo krizo; Italci in drugi prebivalci provinc so se upirali, ker niso imeli nobene politične oblasti, večje pravice pa so zahtevali tudi rimski državljani, zlasti majhni zemljiški posestniki, ki jih je neprijazna gospodarska politika pahnila v dolgove.

Selitev cesarske prestolnice na vzhod je pomenila začetek novega obdobja. […] Propadanje zahodnega sveta je postajalo v tem obdobju vse bolj očitno, čeprav se je Rim trudil, da bi ohranil nekdanje dostojanstvo. […] Na meje cesarstva so vse bolj pritiskala barbarska plemena, kljubovala pa jim je vse šibkejša cesarska vojska. […] Gospodarstvo je zabredlo v resno krizo in število prebivalcev se je naglo zmanjševalo. Z razpadom cesarstva se je vladarjeva oblast dejansko skrčila samo na Italijo.

Obkrožite črko pred izbranim obdobjem rimske zgodovine: A OBDOBJE REPUBLIKE · B OBDOBJE CESARSTVA

V obliki krajšega razmišljanja navedite, v katerem stoletju je bila vzpostavljena politična ureditev, navedite okoliščine, ki so spodbudile njen nastanek, in tri dežele, osvojene v tem obdobju, opišite vlogo senata in pojasnite težave, s katerimi so se srečevali v tem obdobju.""",
          ["(1) stoletje – A: 6. stoletje pr. Kr.; B: 1. stoletje pr. Kr.",
           "(1) okoliščine – A, ena od: izgon zadnjega (etruščanskega) kralja; upor ljudstva proti kraljevini …; B, ena od: "
           "kriza republike; Cezarjeva smrt; državljanska vojna …",
           "(1) tri dežele – A, tri od: Galija; Hispanija; Numidija; Afrika; Egipt; Makedonija; Azija; Kilikija; Ilirik; "
           "Sirija; Pont; Kartagina; Sicilija …; B, tri od: Britanija; Mavretanija; Kirenaika; Dakija; Trakija; Bitinija; "
           "Arabija; Panonija …",
           "(1) vloga senata – A, ena od: glavni nosilec politike; svetoval je konzulom; pripravljal predloge zakonov; bil "
           "pomembnejši od ljudske skupščine …; B, ena od: senat je izgubljal moč na račun cesarja; število senatorjev se je "
           "zmanjšalo; pooblastila so mu bila vrnjena le navidezno …",
           "(1) težave – A, dve od: družbena neenakost; propadanje malih kmetov in rast mestnega proletariata; državljanske "
           "vojne; senat ni ustrezal željam množic …; B, dve od: vpadi barbarov; pomanjkanje delovne sile; gospodarski "
           "razsul; hiperinflacija; šibka centralna oblast; pogoste menjave vladarjev …"],
          slika="Slika 7 (barvna priloga): širjenje rimske države."),
        Q(STARI, 3, """V času rimskega cesarstva se je na oblasti zvrstilo več cesarskih dinastij.

Povežite cesarje z njihovimi značilnostmi tako, da črke iz desnega stolpca prepišete na ustrezno črto v levem stolpcu: A Neron · B Vespazijan · C Trajan · D Karakala · E Dioklecijan · F Konstantin Veliki

______ tetrarhija
______ Constitutio Antoniniana
______ Konstantinopel
______ požig Rima
______ največji obseg cesarstva
______ Kolosej""",
          ["(3) E; D; F; A; C; B"],
          dodatno=SEST),
        Q(STARI, 2, """Rim je svojo gospodarsko in politično moč dosegel tudi z vojsko, ki so jo nenehno posodabljali.

Kljub vsem reformam pa je rimska vojska postajala vse bolj nesposobna za uresničevanje velikih osvajalskih načrtov rimske države. […] To je pripeljalo do velike Mariju pripisane reforme, s katero je vojaščina postala poklic. Vpoklic na premoženjski osnovi so odpravili in kot edini pogoj za vojaško obveznosti obdržali rimsko državljanstvo.

15.1. Kaj je z vojaško reformo odpravil vojskovodja Gaj Marij?
15.2. Opišite, kaj pomeni izraz »Marijeve mule«.""",
          ["(1) 15.1 – vpoklic (novačenje) na premoženjski osnovi",
           "(1) 15.2 – Vojaki so morali na hrbtu nositi težak tovor (okoli 40 kg) – vse, kar so potrebovali na pohodih."]),
        Q(STARI, 1, "V poznem cesarstvu je primanjkovalo delovne sile.\n\nPojasnite, kako so to pomanjkanje Rimljani "
                    "reševali v kmetijstvu.",
          ["(1) ena od: Namesto latifundij so uvedli kolonat (zakupništvo); zemljo so razdelili revnim naseljencem, ki so "
           "lastnikom dajali del pridelka. …"]),
    ]),
    R("Različni modeli vladanja", [
        Q(SREDNJI, 3, "Selitveni val številnih ljudstev je med 4. in 7. stoletjem zajel tudi Rimsko cesarstvo. Pri "
                      "reševanju si pomagajte s sliko 8 v barvni prilogi.\n\nObkrožite črke pred tremi pravilnimi "
                      "trditvami.",
          ["(1) A", "(1) B", "(1) C"],
          slika="Slika 8 (barvna priloga): zemljevid velike selitve ljudstev.",
          izbire=["Leta 410 so Rim oplenili in za kratek čas zavzeli Zahodni Goti.",
                  "Germanski vojskovodja Odoaker je leta 476 odstavil zadnjega zahodnorimskega cesarja.",
                  "Hunski poglavar Atila je bil leta 451 poražen na Katalunskih poljih.",
                  "Selitve Germanov so spodbudili Ogri, nomadsko ljudstvo, ki se je naselilo v Panoniji.",
                  "Prva neodvisna germanska država na območju zahodnorimske države je bila država Frankov.",
                  "Germani so Rimljane naseljevali na obmejnih območjih kot federate."]),
        Q(SREDNJI, 2, """Po propadu Zahodnega rimskega cesarstva se je na vzhodu ohranilo Vzhodno rimsko cesarstvo, znano tudi kot Bizantinsko cesarstvo. Zlato dobo je cesarstvo doživelo za časa Justinijana I.

Naslonjen na tradicijo rimske države ima […] med srednjeveškimi deželami poseben položaj. Bizanc ima odlično upravno organizacijo z dobro izšolanim, razpredenim uradniškim aparatom, odlično opremljeno vojsko z vojaško tehniko v premoči, visoko razvit gospodarski in finančni sistem. Bizanc ima ogromna bogastva in sčasoma se njegovo denarno gospodarstvo čedalje bolj razvija. […] Na denarju, bolj kakor na njegovi vojaški moči, temeljita moč in ugled Bizanca, katerega plačilna zmožnost je bila v najboljših časih skoraj neizčrpana.

18.1. Navedite štiri vzroke, zakaj se je Bizantinsko cesarstvo ohranilo skoraj tisoč let dlje kot Zahodno rimsko cesarstvo.
18.2. Opišite politično ureditev države za časa Justinijana I.""",
          ["(1) 18.1 – štiri od: boljše denarno gospodarstvo; razvit finančni in davčni sistem; manj vpadov; odlična uprava "
           "in izšolano uradništvo; dobro opremljena vojska; centralizacija …",
           "(1) 18.2 – Vladar je imel posvetno in cerkveno (versko) oblast (cezaropapizem)."]),
        Q(SREDNJI, 2, """Iz nekdanje poznoantične in germanske plemenske družbe se je razvila nova srednjeveška družbena ureditev – fevdalizem.

Poglavitna ekonomska vrednost v fevdalizmu je postala zemlja. Z zemljo pa je bila povezana oblast; navsezadnje je bila ideja fevdalizma ta, da je državni glavar lastnik vse zemlje. Državni glavar je dajal zemljo (fevde) v popolno izkoriščanje plemstvu; med plemstvom pa se je ta delila po hierarhični lestvici (vazalstvo). Fevdni gospod je moral svojemu višjemu gospodarju dajati vojake in denar (fevdni odnosi), sicer pa je bil samostojen.

19.1. Glede na besedilo opišite dolžnosti vazala do seniorja.
19.2. Pojasnite načelo »Vazal mojega vazala, ni moj vazal«.""",
          ["(1) 19.1 – ena od: Vazal je moral seniorju dajati vojake in denar / mu priseči zvestobo. …",
           "(1) 19.2 – ena od: Vazal je bil zavezan le svojemu seniorju, ne pa seniorju svojega seniorja. …"]),
        Q(SREDNJI, 2, """Frankovska država je dosegla največji obseg za časa Karla Velikega. Ta je razširil meje frankovske države, centraliziral državo in jo na novo upravno razdelil. Pri reševanju si pomagajte s sliko 9 v barvni prilogi.

20.1. Navedite štiri ozemeljske pridobitve Karla Velikega.
20.2. Pojasnite, kako je Karel Veliki upravno razdelil frankovsko državo.""",
          ["(1) 20.1 – štiri od: Saška; Bavarska; vojvodini Spoleto in Benevento; kraljestvo Italija; Septimanija; "
           "Karantanija; Panonija; Češka; Toskana; Bretanija; Korzika; Španska marka …",
           "(1) 20.2 – ena od: Ukinil je plemenske kneževine in državo razdelil na grofije in mejne grofije (marke) za "
           "varovanje meja. …"],
          slika="Slika 9 (barvna priloga): Evropa v času Karla Velikega."),
        Q(SREDNJI, 1, """Pod Karlom Velikim je frankovska država doživela razcvet tudi na kulturnem področju.

Med učenjaki in pesniki Karlovega dvora je tudi Anglosas Alkuin iz Yorka, ki vodi palačno šolo kraljevega dvora v Aachnu. V prepisovalnih šolah ohranjajo in oživljajo zgodnjekrščansko in antično slovstvo. Veliko del onih časov se nam ni ohranilo v izvirniku, pač pa v prepisih karolinških pisalnih šol.

Pojasnite dve značilnosti karolinške renesanse.""",
          ["(1) dve od: dvorna šola v Aachnu; poučevanje sedmih svobodnih umetnosti; učenjaki na dvoru; karolinška "
           "minuskula; samostani in skriptoriji so širili pismenost …"],
          slika="Slika 3: Brižinski spomeniki."),
        Q(SREDNJI, 3, """V 10. stoletju je nemški prestol zasedla Saška dinastija ali dinastija Otonov. Po kronanju Otona I. leta 962 za cesarja se je stkala močna vez med papežem in cesarjem.

Otonova oblast je slonela na njegovi vojaški in politični organizaciji, na vključitvi nemškega škofovstva v fevdalno hierarhijo in na sporazumu s papežem, ki mu je cesar priznaval tako imenovano dediščino svetega Petra, to je cerkveno državo – sad daril Pipina in Karla Velikega. Obenem pa si je ohranil posebno pravico, privilegium Othonis (962), na podlagi katere nobenega papeža ne bi smeli izvoliti brez njegovega soglasja.

22.1. Katero cerkveno pravico so si jemali cesarji dinastije Otonov?
22.2. Opišite, kako se je ustvarjala vez med bogom in stanovskim vladarjem.
22.3. Pojasnite, kaj je določal wormski konkordat glede umeščanja visoke duhovščine na cerkvene posesti.""",
          ["(1) 22.1 – pravico do soodločanja pri izvolitvi papeža / njegovega imenovanja ali odstavitve",
           "(1) 22.2 – ena od: z maziljenjem; prek božjega prava; s cerkvenim posvečenjem vladarja …",
           "(1) 22.3 – Visoko duhovščino na cerkvene posesti (posvetno) umešča posvetni vladar."]),
        Q(SREDNJI, 2, """V visokem srednjem veku se je v evropskem prostoru uveljavil nov model vladanja – stanovska monarhija.

Stanovi so bili organizirani sloji: plemstvo, duhovščina, meščanstvo […]; imeli so svoje posebne pravice (privilegije); izven stanov stoječe ljudstvo je bilo brez političnih pravic […]. Stanovi so bili drug od drugega ločeni. Prehod iz enega stanu v drugega je bil zelo otežen. Pripadnost k nekaterim stanovom je bila določena po rojstvu […]. Stanovi so se med seboj ločevali po pravni in socialni veljavi. […]. Stanovom nasproti je stal monarh. Zahteval je od stanov za državne potrebe razne dajatve, ki so jih le-ti dajali le proti koncesijam.

23.1. Kateri trije stanovi so pomagali vladarju pri vladanju?
23.2. Pojasnite enega od vzrokov za nastanek stanovske monarhije.""",
          ["(1) 23.1 – plemstvo, duhovščina in meščanstvo (za vse tri navedbe 1 točka)",
           "(1) 23.2 – ena od: Vladarji so zaradi davkov stanovom priznali privilegije; fevdalna razdrobljenost je okrepila "
           "plemstvo in duhovščino; meščanstvo je v zameno za kapital hotelo sodelovati pri odločanju; meddinastični spori "
           "so vladarje prisilili k sodelovanju s stanovi. …"]),
        Q(SREDNJI, 1, "Tudi kraljestva na Pirenejskem polotoku so v poznem srednjem veku postala stanovske monarhije.\n\n"
                      "Pojasnite, kakšna je bila vloga kortesa pri sprejemanju zakonov.",
          ["(1) ena od: Zakoni so veljali le, če jih je poleg vladarja potrdil tudi kortes / kortes je imel zakonodajno "
           "oblast."]),
        Q(SREDNJI, 3, """Na črto pred dogodkom vpišite ustrezno letnico: 395, 568, 800, 843, 955, 1054.

______ kronanje Karla Velikega za rimskega cesarja
______ delitev rimskega cesarstva
______ bitka na Leškem polju
______ velika shizma
______ selitev Langobardov v Italijo
______ verdunska pogodba""",
          ["(3) 800; 395; 955; 1054; 568; 843"],
          dodatno=SEST),
    ]),
]

RAZ1 = {
    1: "Prve mestne države so ustanovili Sumerci. Klinopis je nastal zaradi potreb uprave: beleženja davkov, pridelkov in "
       "trgovine.",
    2: "Poplave so bile odvisne od snega v etiopskih gorah in deževja v osrednji Afriki; Nil je poplavljal poleti. "
       "Namakanje je zahtevalo skupno načrtovanje, zato je nastala država z uradniki.",
    3: "Pravilne so B, C in F. Največjo piramido je zgradil Keops, Tutankamonovo grobnico je Carter odkril leta 1922 v "
       "Dolini kraljev, pri Kadešu pa se je Ramzes II. bojeval s Hetiti.",
    4: "Hamurabijev zakonik temelji na talionskem načelu »oko za oko«. Zakoniki so vladarjem služili za red in "
       "centralizacijo.",
    5: "Atrejeva grobnica in levja vrata so mikenski (B), kačja boginja in palača v Knososu kretski (A).",
    6: "Grčijo in Malo Azijo so poselili Dorci, Jonci in Eolci. V temnem obdobju sta propadla pisava in palačna kultura, "
       "prebivalstvo pa se je zmanjšalo.",
    7: "Aristotel pravi, da mora biti polis srednje velikosti in samozadostna. Enotne države ni bilo zaradi razčlenjenega "
       "reliefa in prepričanja, da so majhne države boljše.",
    8: "Primer za Atene: organi so bili areopag, bule, eklezija in helieja; bile so demokracija in vodile Delsko-atiško "
       "zvezo; v peloponeški vojni so bile poražene, izgubile so ladjevje, Dolgi zid in zvezo. Za Sparto: geruzija, apela, "
       "efori, dvojno kraljestvo, Peloponeška zveza, zmaga in hegemonija.",
    9: "Pri Maratonu so Grki zmagali zaradi Miltiadovega napada v teku. Atene so nato ustanovile Delsko-atiško zvezo in "
       "postale vodilna polis.",
    10: "Pravilne so A, E in F. Pri Hajroneji je Makedonija zmagala, Filip je bil Aleksandrov oče (ne naslednik), prvi "
        "spopad s Perzijci (Granik) pa je dobil Aleksander.",
    11: "Na polotoku so živeli Etruščani, Latini, Grki in Kelti. Od Etruščanov so Rimljani prevzeli abecedo, obok, "
        "gladiatorske igre in vero.",
    12: "Zadnji kralj je bil Tarkvinij Ošabni, odstavljen zaradi krutosti. Patriciji so imeli politične pravice in "
        "privilegije, plebejci ne.",
    13: "Primer za republiko: nastala je v 6. stoletju pr. Kr. po izgonu kralja, osvojila je Galijo, Hispanijo in Kartagino, "
        "senat je bil glavni organ oblasti, težave pa so bile družbena neenakost, propad malih kmetov in državljanske "
        "vojne. Cesarstvo: 1. stoletje pr. Kr., po Cezarjevi smrti, Britanija in Dakija, senat izgublja moč, vpadi in "
        "gospodarska kriza.",
    14: "Tetrarhija – Dioklecijan (E), Constitutio Antoniniana – Karakala (D), Konstantinopel – Konstantin (F), požig Rima "
        "– Neron (A), največji obseg – Trajan (C), Kolosej – Vespazijan (B).",
    15: "Marij je odpravil novačenje po premoženju in uvedel poklicno vojsko; »mule« so bili vojaki z vso opremo na hrbtu.",
    16: "Namesto sužnjev na latifundijah so uvedli kolonat – zakupnike, ki so dajali del pridelka.",
    17: "Pravilne so A, B in C. Selitve so sprožili Huni, prva germanska država je bila vizigotska, federati pa so bili "
        "Germani v rimski službi.",
    18: "Bizanc je preživel zaradi denarnega gospodarstva, davkov, uprave in vojske. Justinijan je imel posvetno in "
        "cerkveno oblast.",
    19: "Vazal je seniorju dolgoval zvestobo, vojake in denar, zavezan pa je bil samo svojemu seniorju.",
    20: "Karel Veliki je osvojil Saško, Bavarsko, langobardsko Italijo in Špansko marko ter državo razdelil na grofije in "
        "marke.",
    21: "Karolinška renesansa je prinesla dvorno šolo v Aachnu, učenjake (Alkuin), karolinško minuskulo in skriptorije.",
    22: "Otoni so soodločali pri izvolitvi papeža. Vladar je dobil božjo potrditev z maziljenjem. Wormski konkordat je "
        "posvetnemu vladarju pustil umeščanje škofov na posesti, papežu pa duhovno investituro.",
    23: "Vladarju so pomagali plemstvo, duhovščina in meščanstvo, ker je za davke potreboval njihovo privolitev.",
    24: "V Španiji so zakoni veljali šele, ko jih je potrdil kortes.",
    25: "Karel Veliki 800, delitev cesarstva 395, Leško polje 955, shizma 1054, Langobardi 568, verdunska pogodba 843.",
}

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 2: Narodna zgodovina
# ---------------------------------------------------------------------------------------------------------------
POLA2 = [
    R("Razvoj zgodovinskih dežel in Slovenci", [
        Q(SREDNJI, 3, """V 6. stoletju so Slovani začeli naseljevati vzhodnoalpski prostor. Pri reševanju si pomagajte z besedilom in s sliko 6 v barvni prilogi.

Slovani se pri svojem prodiranju, ki je potekalo pod avarskim pokroviteljstvom, niso naselili v prazen prostor, ampak so v njem naleteli na romansko in romanizirano staroselsko prebivalstvo. […] Preko teh staroselcev, ki so bili posredniki antične tradicije, so Slovani prevzeli številna antična krajevna in vodna imena […], pa tudi nekatere segmente vsakdanjega gospodarskega življenja.

1.1. Iz katerih dveh glavnih smeri so se Slovani naseljevali v Vzhodnih Alpah?
1.2. Navedite tri ljudstva, s katerimi so se srečali v tem prostoru in neposrednem sosedstvu.
1.3. Opišite, kaj so Slovani prevzeli od staroselcev.""",
          ["(1) 1.1 – s severovzhoda / severa (Moravska) in z jugovzhoda / vzhoda (Panonija) (za obe navedbi 1 točka)",
           "(1) 1.2 – tri od: Romani / romanizirani staroselci; Langobardi; Bavarci; Avari",
           "(1) 1.3 – dve od: antično tradicijo in znanje; krajevna in vodna imena; stalno naselitev; poljedelstvo, "
           "planšarstvo, vinogradništvo, sadjarstvo, dvoletno kolobarjenje, ralo …"],
          slika="Slika 6 (barvna priloga): naselitev Slovanov v vzhodnoalpski prostor."),
        Q(SREDNJI, 3, "V 7. stoletju so v Vzhodnih Alpah nastale prve slovanske državne tvorbe.\n\nObkrožite črke pred "
                      "tremi pravilnimi trditvami.",
          ["(1) A", "(1) E", "(1) F"],
          izbire=["Prva znana slovanska državna tvorba je bila Samova plemenska zveza.",
                  "Po razpadu Samove plemenske zveze je Karantanija izgubila samostojnost.",
                  "Središče Karantanije je bil Karnij.",
                  "Na čelu karantanske družbe so bili kosezi.",
                  "Večino karantanskega prebivalstva so sestavljali svobodni kmetje.",
                  "Na dnu karantanske družbe so bili sužnji."]),
        Q(SREDNJI, 2, """V drugi polovici 9. stoletja sta krščansko vero med Slovani širila brata Metod in Konstantin.

Ob tem imamo prav za Spodnjo Panonijo edino nesporno poročilo […] v Conversio Bagoariorum et Carantanorum, da si je »neki Grk, po imenu Metodij, na novo izmislil slovanske črke in z njimi po filozofsko izpodrinil latinski jezik in rimski nauk in ugledne latinske črke ter tako pri vsem ljudstvu spravil na slab glas maše, evangelije in božjo službo tistih, ki so jo opravljali po latinsko«.

3.1. Opišite temeljno značilnost misijonarskega delovanja Metoda in Konstantina.
3.2. Kako se je imenovala prva slovanska pisava?""",
          ["(1) 3.1 – ena od: uvedla sta slovansko bogoslužje / ljudski jezik v bogoslužju; prevajala sta verske knjige v "
           "slovanski jezik …",
           "(1) 3.2 – glagolica"],
          slika="Slika 1: slikovno gradivo k nalogi."),
        Q(SREDNJI, 2, """V srednjem veku je na današnjem slovenskem ozemlju potekala načrtna kolonizacija.

Povežite tip kolonizacije z njegovimi značilnostmi tako, da na črto v levem stolpcu vpišete ustrezno črko iz desnega stolpca: A nižinska kolonizacija · B višinska kolonizacija

______ uveljavljanje triletnega kolobarjenja
______ poseljevanje gričevnatih in goratih območij
______ naselitev kočevskih Nemcev
______ dolge njive""",
          ["(2) A; B; B; A"],
          dodatno=STIRI),
        Q(SREDNJI, 2, """V poznem srednjem veku so se okrepile posamezne dinastične rodbine, ozemlja pod njihovo oblastjo pa so se oblikovala v dežele.

Dežela je skupnost, v kateri svoje interese združujejo lokalni plemiški oblastniki, ki kot sebi nadrejeno oblast priznavajo instanco deželnega kneza, ta pa ima najvišjo sodno in vojaško ter zakonodajno moč. […] Tu se izkazujeta skupni interes in povezanost plemiških oblastnikov, ki svojo pripadnost določeni personalni zvezi – deželi – izkazujejo na deželnih zborih pod vodstvom deželnega kneza.

5.1. Navedite štiri dežele v okviru Svetega rimskega cesarstva, v katerih je živelo slovensko govoreče prebivalstvo.
5.2. Opišite, kako je bila organizirana deželna oblast.""",
          ["(1) 5.1 – Kranjska, Štajerska, Koroška, Goriška (za vse štiri navedbe 1 točka)",
           "(1) 5.2 – dve od: najvišjo oblast je imel deželni knez; plemstvo, duhovščina in mesta so bili v deželnem zboru; "
           "zbor je vodil knez; pravice je urejalo deželno pravo …"]),
        Q(SREDNJI, 3, """V poznem srednjem veku so imele posamezne plemiške rodbine obsežne posesti na današnjem slovenskem ozemlju. Pri reševanju si pomagajte s sliko 7 v barvni prilogi.

6.1. Katera institucija, poleg plemiških rodbin, je imela v svojih rokah velike posesti na današnjem slovenskem ozemlju?
6.2. Kateri mogočni plemiški rodbini sta se v 15. stoletju bojevali za prevlado na tem ozemlju?
6.3. Opišite, kako se je končala vojna (fajda) med tema rodbinama.""",
          ["(1) 6.1 – (katoliška) Cerkev / škofije (Bamberg, Brixen, Freising, Krka, Salzburg)",
           "(1) 6.2 – Habsburžani in Celjski",
           "(1) 6.3 – Sklenili so dedno pogodbo: ob izumrtju ene rodbine njene posesti podeduje druga."],
          slika="Slika 7 (barvna priloga): fevdalna posest na Slovenskem sredi 15. stoletja."),
        Q(SREDNJI, 1, "Srednjeveški samostani so imeli pomembno vlogo pri razvoju kulturnega življenja na današnjem "
                      "slovenskem ozemlju.\n\nPojasnite kulturni pomen srednjeveških samostanov.",
          ["(1) dve od: prepisovanje knjig; ohranjanje rokopisov; knjižnice; šole; kronike; razvoj umetnosti in arhitekture; "
           "znanost …"],
          slika="Slika 2: slikovno gradivo k nalogi."),
        Q(SREDNJI, 3, """V 15. stoletju so se začeli turški vpadi na današnje slovensko ozemlje. Pri reševanju si pomagajte z besedilom in s sliko 8 v barvni prilogi.

Leta 1471 je celjski stotnik po velikem vpadu poslal državnemu zboru v Regensburg poročilo, v katerem je zapisal: »Na Kranjskem so hudi sovražniki razrušili in požgali blizu 40, na Štajerskem 24 cerkva, iz prve so odpeljali 10.000 in iz druge 5000 duš, pet trgov in do dvesto vasi so oropali in razdejali.«

8.1. Opišite tri posledice turških vpadov.
8.2. Navedite štiri območja ali kraje, v okolici katerih so se naselili uskoki.
8.3. Pojasnite, zakaj so uskoke naselili prav na teh območjih.""",
          ["(1) 8.1 – tri od: ropanje in požiganje vasi, trgov in mest; poboji; opustošene pokrajine / pustote; uničeni "
           "pridelki; oropane in požgane cerkve; odvedba v sužnost …",
           "(1) 8.2 – štiri od: Žumberk; Bela krajina; Krško polje / Brežice; Postojna; Senožeče; Gorica; Vipavska dolina; "
           "Trst; Kras; Dravsko polje / Ptuj; Veržej …",
           "(1) 8.3 – ena od: Območja so bila opustela, domačini so se izselili; za obrambo meje, ki je najbolj trpela ob "
           "vpadih. …"],
          slika="Slika 8 (barvna priloga): smeri turških vpadov v 15. in 16. stoletju."),
        Q(SREDNJI, 5, """V 16. stoletju so se odnosi med kmeti in zemljiškimi gospodi močno zaostrili, to pa je vodilo v čedalje pogostejše in obsežnejše kmečke upore. Janez Vajkard Valvasor je o tem zapisal:

Kmalu nato so se spet začeli upirati kmetje […]. Ker so, kakor so sklenili, zahtevali staro pravico od cesarskih uradnikov, so to kmečko vojsko imenovali staro pravdo. […] Da bi se pogubna vstaja pravočasno zatrla, je cesar, ker ni dobrota nič zalegla, ukazal najeti […] vojake in napasti kmete. Tako so zbrali 850 konj in pet krdel pešcev, ki so […] z nekaj topovi […] napadli kmete […]. Ker pa so bili ti oboroženi le z loki, meči, grebeni in majhnimi sulicami, a brez oklepov, so jih z lahkoto razgnali in premagali. Nato so jih po dvanajst in dvanajst po drevesih pobesili, druge pa spodili. […] Voditeljem so, kolikor so jih ujeli, sodili z mečem, vsem drugim pa so naložili denarno kazen.

Pri reševanju si pomagajte z besedilom in s sliko 9 v barvni prilogi.

Obkrožite črko pred izbranim kmečkim uporom: A VSESLOVENSKI KMEČKI UPOR · B HRVAŠKO-SLOVENSKI KMEČKI UPOR

V obliki krajšega razmišljanja navedite, katerega leta je izbruhnil kmečki upor in katere dežele ali območja je zajel, ter opišite tri razloge za upor, dva vzroka za poraz kmečkih upornikov in dve posledici poraza za uporne kmete.""",
          ["(1) leto – A: 1515; B: 1573",
           "(1) dežele – A: dve od Kranjska, Štajerska, Koroška, Goriška; B: dve od (del) Štajerske / Kozjansko, (del) "
           "Kranjske / okolica Brežic, Hrvaško Zagorje",
           "(1) trije razlogi – tri od: večje dajatve, tlaka in davki; kršenje stare pravde; omejevanje kmečke trgovine; "
           "prilaščanje srenjske zemlje; (A) naturalne dajatve, potres 1511, kuga, lakota; (B) samovolja Tahyja …",
           "(1) dva vzroka poraza – dva od: slaba oborožitev in izurjenost kmetov; dobro oborožena plemiška vojska s topovi in "
           "konjenico; upanje na cesarja; (A) ni bilo osrednjega vodstva, zahteve niso bile enotne; (B) zanašanje na "
           "uskoke …",
           "(1) dve posledici – dve od: usmrtitev voditeljev; pobijanje in pohabljanje upornikov; večja tlaka in dajatve; "
           "denarna kazen / uporniški pfenig; (B) »kronanje« Matije Gubca z razbeljeno krono …"],
          slika="Slika 9 (barvna priloga): zemljevid največjih kmečkih uporov."),
        Q(SREDNJI, 3, """Sredi 16. stoletja se je protestantizem razširil tudi na današnjem slovenskem ozemlju.

Povežite osebnosti slovenskega protestantizma z njihovimi deli ali dejavnostjo tako, da na črto pred imenom osebnosti vpišete ustrezno črko iz desnega stolpca: A avtor štirijezičnega slovarja · B avtor prevoda Svetega pisma · C avtor slovnice Zimske urice · D avtor Cerkovne ordninge · E prvi tiskar v Ljubljani · F avtor Otročje Biblije

______ Adam Bohorič
______ Primož Trubar
______ Janž Mandelc
______ Hieronim Megiser
______ Sebastijan Krelj
______ Jurij Dalmatin""",
          ["(3) C; D; E; A; F; B"],
          dodatno=SEST),
        Q(SREDNJI, 3, """V skladu z augsburškim verskim mirom se je v notranjeavstrijskih deželah pod vodstvom katoliškega deželnega kneza konec 16. stoletja začel proces izkoreninjenja protestantizma.

Z nastopom vojvode Ferdinanda leta 1596 se je začel polagoma krepiti pritisk oblasti na protestantsko plemstvo. Nekateri plemiči so se začeli z družinami izseljevati že kmalu po letu 1600, in sicer v protestantske dele cesarstva, največja sprememba v sestavi deželnega plemstva pa je nastopila po 1. avgustu 1628, ko je bila ukazana izselitev vsem plemičem, ki niso hoteli prestopiti nazaj v katolicizem.

11.1. Kaj je določal augsburški verski mir?
11.2. Navedite tri ukrepe, s katerimi je bil izkoreninjen protestantizem v notranjeavstrijskih deželah.
11.3. Pojasnite, zakaj se je protestantizem obdržal v Prekmurju.""",
          ["(1) 11.1 – ena od: cuius regio, eius religio – deželni knez odloča o veri podložnikov; priznano je bilo "
           "luteranstvo; kdor ni sprejel kneževe vere, se je lahko izselil …",
           "(1) 11.2 – tri od: prepoved protestantskega bogoslužja; ukinitev protestantskih šol; izgon predikantov; izgon "
           "protestantskega plemstva in meščanstva; spreobračanje; sežiganje knjig; uničevanje cerkva in pokopališč; "
           "prepoved Mandelčeve tiskarne; verska komisija; jezuitski kolegiji; vizitacije …",
           "(1) 11.3 – ena od: Prekmurje je bilo del Ogrske, kjer zaradi turške nevarnosti protireformacija ni bila tako "
           "ostra; ogrski kralj je bil popustljiv do plemstva, ki je branilo deželo; plemstvo je odločalo o veri "
           "podložnikov. …"]),
        Q(SREDNJI, 2, """Marija Terezija je izvedla številne reforme, s katerimi je utrdila moč države. Med drugim je leta 1774 uvedla splošno šolsko obveznost.

Med predlogi […] je v začetku leta 1772 dospel načrt Blaža Kumerdeja. Predlagal je ustanovitev javnih šol na Kranjskem, ki bi jih obiskovali vsi otroci ne glede na spol in stanovsko pripadnost. Vladarici je med drugim zagotavljal, da bi opismenjeni ljudje lažje premostili težave nevednosti (praznoverja) in revščine, lažje bi razumeli v deželnem jeziku objavljene zahteve države […], bolje bi gospodarili, postali bi trgovsko prožnejši in boljši plačniki davkov ter nenazadnje tudi boljši vojaki. Šola bi morala biti v slovenskem jeziku, saj bi le tako lahko zajela vse otroke, zato pa bi morali imeti prevedene ustrezne šolske knjige (učbenike) tako za učence kot za učitelje.

12.1. Navedite tri koristi države od uvedbe splošne šolske obveznosti.
12.2. Pojasnite pomen šolske reforme za slovensko govoreče prebivalstvo.""",
          ["(1) 12.1 – tri od: ljudje bi laže razumeli predpise; bolje bi gospodarili in trgovali; bili bi boljši davkoplačevalci "
           "in vojaki; manj nevednosti in praznoverja; izhod iz revščine …",
           "(1) 12.2 – ena od: Šolanje v slovenščini je krepilo narodno zavest; nastajali so slovenski učbeniki; potrebni so "
           "bili slovensko govoreči učitelji; šolo so obiskovali vsi otroci. …"]),
        Q(SREDNJI, 2, """Cesar Jožef II. je nadaljeval reforme svoje matere Marije Terezije. V nasprotju z njo je globoko posegel tudi na versko področje.

Po odločitvi, ki jo je Jožef II. sprejel v začetku leta 1782, da naj bi v več valovih ukinili vse samostane, ki nič ne prispevajo k rasti državne blaginje oziroma za njeno rast niso nujno potrebni, so se med nekoristnimi samostani znašli predvsem kontemplativni in spokorni redovi, med koristnimi pa zlasti tisti, ki so opravljali šolske dejavnosti in se ukvarjali z nego bolnikov.

13.1. Kaj je določal tolerančni patent Jožefa II.?
13.2. Pojasnite, zakaj je Jožef II. ukinil nekatere samostane, drugih pa ne.""",
          ["(1) 13.1 – ena od: versko strpnost – protestanti, judje in pravoslavni so smeli svobodno izpovedovati vero, "
           "graditi skromne molilnice in opravljati državne službe. …",
           "(1) 13.2 – Ukinil je samostane, od katerih država ni imela koristi (kontemplativne, spokorne redove), ohranil pa "
           "tiste, ki so učili ali skrbeli za bolnike."]),
    ]),
    R("Slovensko nacionalno preoblikovanje", [
        Q(SREDNJI, 2, "Konec 18. stoletja se je začelo t. i. slovensko narodno prebujenje, v katerem so imeli ključno vlogo "
                      "izobraženci iz kroga barona Žige Zoisa.\n\nObkrožite črki pred pravilnima trditvama.",
          ["(1) A", "(1) B"],
          izbire=["Med člani Zoisovega kroga sta bila Blaž Kumerdej in Valentin Vodnik.",
                  "Anton Tomaž Linhart je menil, da so notranjeavstrijski Slovani poseben slovanski narod.",
                  "Jurij Japelj je bil urednik Lublanskih novic.",
                  "Jernej Kopitar je napisal prvo slovensko znanstveno zgodovino."]),
        Q(XIX, 3, """Leta 1809 je Napoleon ustanovil Ilirske province, v katere je združil ozemlja, pridobljena od Avstrijskega cesarstva ter nekdanjih Beneške in Dubrovniške republike.

Napoleona so pri ustanovitvi Ilirskih provinc vodili gospodarski in vojaški motivi: s to 750 km dolgo tvorbo na območju med Jadranom, Italijo, Habsburško monarhijo in osmanskim cesarstvom si je Francija zagotovila za svoje gospodarstvo in trgovino pomembno suhozemsko povezavo proti Vzhodu, obenem pa je na delu morske obale, ki ga do tedaj še ni nadzorovala, uveljavila carinsko zaporo in prekinila trgovske vezi med Avstrijo in Veliko Britanijo.

15.1. Navedite tri vzroke za ustanovitev Ilirskih provinc.
15.2. Po kateri antični pokrajini oziroma provinci so dobile ime Ilirske province?
15.3. Pojasnite dva razloga za kmečko nezadovoljstvo v času francoske oblasti.""",
          ["(1) 15.1 – tri od: vojaški razlogi; gospodarski razlogi; kopenska povezava proti vzhodu / Osmanskemu cesarstvu; "
           "Avstrija je bila odrezana od morja; prekinitev trgovine med Avstrijo in Britanijo (carinska zapora) …",
           "(1) 15.2 – Ilirik / Illyricum",
           "(1) 15.3 – dva od: fevdalizem ni bil odpravljen; visoki davki; delo pri gradnji cest; prehranjevanje francoskih "
           "vojakov; služenje vojske …"],
          slika="Slika 3: slikovno gradivo k nalogi."),
        Q(XIX, 4, """V predmarčnem času sta slovenski kulturni in narodni razvoj pomembno zaznamovala dva kroga izobražencev: krog Janeza Bleiweisa ter krog Matije Čopa in Franceta Prešerna.

Obkrožite črko pred izbranim krogom izobražencev: A BLEIWEISOV KROG · B ČOP-PREŠERNOV KROG

16.1. Katero publikacijo je izdajal?
16.2. Kateremu krogu bralcev oziroma sloju prebivalstva je bila namenjena ta publikacija?
16.3. Kakšen je bil odnos izobražencev tega kroga do gajice?
16.4. Pojasnite pomen izobražencev v tem krogu za razvoj slovenske narodne zavesti.""",
          ["(1) 16.1 – A: Kmetijske in rokodelske novice; B: Krajnska čbelica",
           "(1) 16.2 – A: kmetom / obrtnikom; B: izobražencem / meščanstvu",
           "(1) 16.3 – oba kroga sta gajico sprejela in pripomogla k njeni uveljavitvi",
           "(1) 16.4 – ena od: širili so narodno zavest in rabo slovenščine; zagovarjali samostojen slovenski kulturni razvoj "
           "in zavračali ilirizem; (A) Novice so bile edini redni slovenski časopis in so povezovale Slovence; (B) slovenščino "
           "so hoteli dvigniti na raven velikih knjižnih jezikov …"],
          slika="Sliki 4 in 5: slikovno gradivo k nalogi."),
        Q(XIX, 2, """Spomladi 1848 je revolucionarni val zajel tudi slovenske dežele, kjer je izbruhnila vrsta krajevnih kmečkih uporov in nemirov. Laibacher Zeitung je marca 1848 poročal:

Z žalostjo poročamo svojim bralcem o dejanju najbolj razuzdanega in odvratnega vandalizma, ki ga je predvčerajšnjim zagrešila kmetska divjost in surovost. […] 21. marca zvečer po osmi so prišle kmetske skupine s sekirami in najraznovrstnejšim rušilnim orodjem. Z velikim truščem so vlomili grajska vrata in v trenutku je bilo vse grajsko dvorišče polno roparske drhali. […] To lepo bivališče grofovske rodbine, opremljeno z vsem udobjem, je zdaj prava razvalina in kaže očem obiskovalca gole zidove.

Pri reševanju si pomagajte z besedilom in s sliko 10 v barvni prilogi.

17.1. Kje je izbruhnil najbolj znan upor kmetov?
17.2. Pojasnite, kaj so kmetje pričakovali od revolucije.""",
          ["(1) 17.1 – na Igu / na Ižanskem",
           "(1) 17.2 – ena od: odpravo fevdalizma, tlake in dajatev; zemljiško odvezo; nižje davke; odpravo sodne oblasti "
           "zemljiškega gospoda …"],
          slika="Slika 10 (barvna priloga): leto 1848 na slovenskem ozemlju."),
        Q(XIX, 1, "Razgibano politično in kulturno življenje v času marčne revolucije je spodbudilo izdajanje novih "
                  "časopisov. Pri reševanju si pomagajte s sliko 10 v barvni prilogi.\n\nNavedite tri mesta, v katerih so "
                  "izhajali slovenski časopisi.",
          ["(1) Ljubljana, Celje, Trst (za vse tri navedbe 1 točka)"]),
        Q(XIX, 2, """Po neuspehu revolucije leta 1848 je nastopilo desetletno obdobje neoabsolutizma, imenovano Bachov absolutizem.

Desetletje 1849–1859 je bilo v celoti mračen čas nesvobode. […] Časopisi so smeli samo »pretresati tuje zadeve in govoriti o tem, kar se v Kini in Sibiriji godi, o domačih rečeh pa so morali molčati«, kakor so zapisale Novice ob koncu tega obdobja. Zlasti so bila prizadeta politična društva in časopisi.

19.1. Navedite tri značilnosti Bachovega absolutizma na notranjepolitičnem področju.
19.2. Pojasnite, kako je Bachov absolutizem vplival na slovensko narodno gibanje.""",
          ["(1) 19.1 – tri od: prepoved političnih društev in tiska; absolutistično vladanje; represija; policijski nadzor; "
           "cenzura …",
           "(1) 19.2 – ena od: Gibanje se je s političnega umaknilo na kulturno področje; politična društva so prenehala, "
           "politični tisk je usahnil; razvijalo se je literarno delo. …"]),
        Q(XIX, 1, "Po koncu Bachovega absolutizma in obnovitvi ustavnega življenja leta 1860 je slovensko kulturno in "
                  "politično življenje potekalo v čitalnicah.\n\nPojasnite pomen čitalnic za slovensko narodno gibanje.",
          ["(1) dve od: utrjevale so narodno zavest; razvijale slovensko kulturo; prirejale prireditve v slovenščini "
           "(besede, koncerte, predstave); utrjevale rabo slovenščine; bile so središče političnega življenja pred "
           "strankami …"]),
        Q(XIX, 2, """Konec 19. stoletja je slovenske dežele zajel val izseljevanja, zlasti v industrijska središča zahodne Evrope in v Združene države Amerike.

21.1. Navedite tri vzroke za izseljevanje kmečkega prebivalstva.
21.2. Pojasnite, kdo so bile aleksandrinke.""",
          ["(1) 21.1 – tri od: agrarna kriza; zadolženost in drobljenje kmetij; propad domače obrti in prevozništva; "
           "prepočasna modernizacija; visoki davki; nizke cene zaradi tuje konkurence; prenaseljeno podeželje; premalo "
           "delovnih mest; beg pred vojsko; revščina …",
           "(1) 21.2 – Aleksandrinke so bile ženske z Goriškega (Vipavska dolina, Kras), ki so odhajale v Egipt (Aleksandrijo, "
           "Kairo) za služkinje, dojilje in varuške."]),
        Q(XIX, 2, """Konec 19. stoletja je krizo slovenskega podeželja poskušalo reševati krščansko socialno gibanje pod vodstvom Janeza Evangelista Kreka.

V zadnjem poglavju »Črnih bukev« […] Krek poda smernice »boja proti vsemu kapitalizmu« […]. Na začetku opredeli kmečki stan kot nujno potreben element v državi, saj proizvaja hrano in potrebne surovine. Obenem pa je za Kreka ravno kmečki stan tisti, ki ga […] ogroža kapitalizem. Izhajajoč iz takih stališč predlaga: […] Država mora zakonsko predpisati obveznost ustanavljanja kmečkih zadrug z vso potrebno samoupravo in samostojnostjo. […] Kmečke zadruge […] bi skrbele za […] unovčevanje pridelkov in nakupovanje vsega, kar kmetje potrebujejo. […] Sčasoma bi morali doseči, da bi kmete kreditirale samo zadruge.

22.1. Opišite odnos Janeza Evangelista Kreka do kapitalizma.
22.2. Pojasnite, kako so zadruge pomagale kmetom.""",
          ["(1) 22.1 – ena od: Nasprotoval mu je, ker ogroža kmeta, in mu napovedal »boj«. …",
           "(1) 22.2 – dve od: prodaja pridelkov; nakup orodja, gnojil, semen; izobraževanje; modernizacija; krediti; nakup "
           "propadlih kmetij na dražbah in oddaja kmetom …"]),
        Q(XIX, 2, """Konec 19. stoletja se je na slovenskih tleh oblikovalo socialdemokratsko gibanje. Leta 1896 je bila ustanovljena Jugoslovanska socialdemokratska stranka.

23.1. Kateri sloj prebivalstva je sestavljal volilno bazo te stranke?
23.2. Navedite dve programski izhodišči socialdemokratske stranke.""",
          ["(1) 23.1 – delavci",
           "(1) 23.2 – dve od: pravičnejša družba; boljši položaj delavcev (8-urni delavnik, višje mezde, proste nedelje, "
           "prepoved otroškega dela); demokratizacija; svoboda izražanja; splošna in enaka volilna pravica (tudi za "
           "ženske); ločitev Cerkve od države; brezplačno šolstvo; zdravstveno zavarovanje; socialna država; svoboda "
           "delavskega organiziranja …"]),
        Q([XIX, XX], 2, """V 19. in začetku 20. stoletja so obstajale različne ideje, v okviru katerih naj bi se reševalo slovensko nacionalno vprašanje.

Povežite nacionalne ideje oziroma gibanja z njihovimi zahtevami tako, da na črto v levem stolpcu vpišete ustrezno črko iz desnega stolpca: A ustanovitev samostojne jugoslovanske države zunaj Avstro-Ogrske · B oblikovanje južnoslovanske državne enote v okviru Avstro-Ogrske · C stapljanje južnoslovanskih jezikov in kultur · D enakopravnost slovanskih narodov z drugimi narodi Avstrije

______ trializem
______ preporodovci
______ avstroslavizem
______ (neo)ilirizem""",
          ["(2) B; A; D; C"],
          dodatno=STIRI),
        Q([SREDNJI, XIX], 3, """Na črto pred dogodkom vpišite ustrezno letnico: 1408, 1550, 1689, 1713, 1821, 1869.

______ kongres Svete alianse v Ljubljani
______ tolminski kmečki upor
______ prvi turški vpad na slovensko ozemlje
______ tabor v Vižmarjah
______ prvi tiskani knjigi v slovenskem jeziku
______ Valvasorjeva Slava vojvodine Kranjske""",
          ["(3) 1821; 1713; 1408; 1869; 1550; 1689"],
          dodatno=SEST),
    ]),
]

RAZ2 = {
    1: "Slovani so prišli s severa (Moravska) in jugovzhoda (Panonija). Srečali so Romane, Langobarde, Bavarce in Avare. Od "
       "staroselcev so prevzeli krajevna imena in kmetijska znanja.",
    2: "Pravilne so A, E in F. Karantanija je po razpadu Samove zveze ostala samostojna, središče je bil Krnski grad, na "
       "čelu družbe pa knez.",
    3: "Ciril in Metod sta uvedla slovansko bogoslužje in prevajala knjige v slovanski jezik; prva slovanska pisava je "
       "glagolica.",
    4: "Nižinska kolonizacija je uvajala triletno kolobarjenje in dolge njive (A), višinska je poselila hribe in pripeljala "
       "kočevske Nemce (B).",
    5: "Slovenci so živeli na Kranjskem, Štajerskem, Koroškem in Goriškem. Deželo je vodil deželni knez z deželnim zborom.",
    6: "Velike posesti je imela tudi Cerkev (škofije). Za prevlado sta se bojevala Habsburžani in Celjski; spor je končala "
       "dedna pogodba.",
    7: "Samostani so prepisovali knjige, imeli knjižnice in šole ter hranili rokopise.",
    8: "Turki so ropali in požigali, ljudi pobijali in odvajali, nastajale so pustote. Uskoke so naselili npr. v Žumberku, "
       "Beli krajini in na Krasu, da bi branili opustela obmejna območja.",
    9: "Primer za vseslovenski upor 1515: zajel je Kranjsko, Štajersko in Koroško; vzroki so bili večje dajatve, tlaka in "
       "kršenje stare pravde. Kmetje so bili slabo oboroženi, plemiška vojska pa je imela konjenico in topove. Voditelje so "
       "usmrtili, kmetom pa naložili uporniški pfenig. Za upor 1573: Hrvaško Zagorje in Kozjansko, Tahy, Gubčevo "
       "»kronanje«.",
    10: "Bohorič – Zimske urice (C), Trubar – Cerkovna ordninga (D), Mandelc – prvi tiskar v Ljubljani (E), Megiser – "
        "štirijezični slovar (A), Krelj – Otročja biblija (F), Dalmatin – prevod Svetega pisma (B).",
    11: "Augsburški mir je določil, da o veri podložnikov odloča knez. Protestantizem so zatrli z izgonom predikantov in "
        "plemstva, zaprtjem šol in sežiganjem knjig. V Prekmurju se je ohranil, ker je bilo del Ogrske, kjer je kralj "
        "zaradi Turkov potreboval plemstvo.",
    12: "Država je od šol pričakovala boljše gospodarje, davkoplačevalce in vojake. Šola v slovenščini je krepila narodno "
        "zavest in zahtevala slovenske učbenike.",
    13: "Tolerančni patent je nekatolikom dal versko svobodo. Jožef II. je ukinil samostane brez družbene koristi, ohranil "
        "pa tiste, ki so učili ali negovali bolnike.",
    14: "Pravilni sta A in B. Lublanske novice je urejal Vodnik, prvo znanstveno zgodovino pa je napisal Linhart.",
    15: "Francija je hotela kopensko pot na vzhod in odrezati Avstrijo od morja. Ime izhaja iz antičnega Ilirika. Kmetje so "
        "bili nezadovoljni, ker fevdalizem ni bil odpravljen, davki pa so bili visoki.",
    16: "Primer za Bleiweisov krog: izdajal je Kmetijske in rokodelske novice za kmete in obrtnike, sprejel gajico in s "
        "časopisom povezoval Slovence. Čop-Prešernov krog: Krajnska čbelica za izobražence, gajica, dvig slovenščine na "
        "raven evropskih jezikov.",
    17: "Najbolj znan upor je bil na Igu; kmetje so pričakovali odpravo fevdalnih bremen.",
    18: "Slovenski časopisi so leta 1848 izhajali v Ljubljani, Celju in Trstu.",
    19: "Bachov absolutizem je prepovedal politična društva in tisk ter uvedel cenzuro, zato se je narodno gibanje umaknilo "
        "na kulturno področje.",
    20: "Čitalnice so s prireditvami v slovenščini krepile narodno zavest in bile središče političnega življenja.",
    21: "Kmetje so odhajali zaradi agrarne krize, zadolženosti in pomanjkanja dela. Aleksandrinke so bile Goričanke, ki so "
        "služile v Egiptu kot dojilje in varuške.",
    22: "Krek je kapitalizmu nasprotoval kot nevarnosti za kmeta. Zadruge so kmetom prodajale pridelke, nabavljale potrebščine "
        "in dajale posojila.",
    23: "Volivci socialdemokratov so bili delavci; stranka je zahtevala 8-urni delavnik, splošno volilno pravico in "
        "socialno državo.",
    24: "Trializem – južnoslovanska enota v monarhiji (B), preporodovci – samostojna Jugoslavija (A), avstroslavizem – "
        "enakopravnost Slovanov v Avstriji (D), ilirizem – stapljanje jezikov (C).",
    25: "Kongres v Ljubljani 1821, tolminski upor 1713, prvi turški vpad 1408, tabor v Vižmarjih 1869, prvi knjigi 1550, "
        "Slava vojvodine Kranjske 1689.",
}
