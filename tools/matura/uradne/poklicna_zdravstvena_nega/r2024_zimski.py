# Zdravstvena nega, poklicna matura, zimski rok 2024 (P243-S301-1-1, 4. februar 2025). Naloge RIC, rešitve po
# navodilih za ocenjevanje P243-S301-1-3; razlage so naše.
LETO, ROK = 2024, "zimski"
DATUM = "torek, 4. februar 2025"
MINUT = 100
TOCKE = (30, 30)
RIC = {
    "pola": "https://www.ric.si/mma/P243-S301-1-1.pdf/2025040611133132/?m=1743930811",
    "ocenjevanje": "https://www.ric.si/mma/P243-S301-1-3.pdf/2025040611133144/?m=1743930811",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

DEL1 = [
    M(POS, "S katerim pripomočkom apliciramo srednje koncentracije kisika?", ["Enostavna maska.", "Maska venturi.", "Maska z rezervoarjem in nepovratnimi ventili.", "Dvorogi nosni kateter."], "B",
      "Nosni kateter daje nizke, maska z rezervoarjem visoke koncentracije; maska venturi natančno nastavljene srednje."),
    M(ZA, "Kako z inspekcijo preverimo lego nazogastrične sonde?", [
        "S stetoskopom poslušamo ob vbrizgu zraka.", "Z rentgenskim slikanjem.", "Želodčno vsebino nanesemo na indikator pH.", "S svetilko in loparčkom pregledamo, ali se je sonda zvila v ustih."], "D",
      "Inspekcija pomeni pregled z očmi; A je avskultacija, C aspiracija s pH."),
    M(ZA, "Kaj je značilno za kontrakture?", ["Zamašitev žile, rdečina in oteklina okončine.", "Plitvo dihanje in slabša predihanost.", "Prekinjen krvni obtok in odmrtje tkiva.",
                                            "Prisilna drža okončine, negibljiv sklep, boleče in neusklajeno gibanje."], "D", "A je tromboza, B vodi v zastojno pljučnico, C v razjedo."),
    M(ZA, "Pacient je bolečino po lestvici VAS ocenil z 2. Kakšna je?", ["Huda.", "Rahla.", "Srednje močna.", "Nevzdržna."], "B", "Lestvica gre od 0 do 10; 1 do 3 je blaga bolečina."),
    M(POS, "Kako naj pacient zaužije lingvaleto?", ["Raztopi jo v vodi.", "Celo pogoltne.", "Liže jo.", "Da jo pod jezik."], "D", "Lingua je jezik: učinkovina se hitro vsrka skozi sluznico pod jezikom."),
    M(PP, "Kateri znaki se pojavijo pri povrhnji omrzlini odraslega?", [
        "Bleda, manj občutljiva koža perifernih delov, mehurji z bistro tekočino, bolečina.", "Tahikardija, tahipneja, ataksija, drgetanje, apatija.",
        "Bradikardija, bradipneja, hipotenzija, okorelost, zmedenost.", "Modrikastordeča, otekla, srbeča, razpokana koža na rokah ali licih."], "A",
      "B in C sta stopnji podhladitve, D so ozebline."),
    M(KIR, "Pacient ima ileostomo. Kateri obrok je najprimernejši?", ["Jota s kislo repo in klobaso, češnjev zavitek.", "Gobova juha z žganci in orehove palačinke s smetano.",
                                                                    "Cvetačno-brokolijeva juha, testenine s haše omako, zeljnata solata.", "Korenčkova juha, pire krompir, piščančji zrezek v naravni omaki, mehka solata."], "D",
      "Odsvetujemo napenjajočo (zelje, cvetača, brokoli, gobe), kislo in mastno hrano."),
    M(DUS, "Kako dolgo sme trajati posebni varovalni ukrep omejitve gibanja znotraj enega prostora?", ["Do 6 ur.", "Do 8 ur.", "Do 12 ur.", "Do 24 ur."], "C",
      "Po zakonu o duševnem zdravju zdravnik po 12 urah preveri, ali je ukrep še utemeljen (pri pasovih po 4 urah)."),
    M(ZO, "Kako imenujemo novorojenčka, rojenega po 42. tednu?", ["Postmaturus.", "Praematurus.", "Maturus.", "Immaturus."], "A", "Pred 37. tednom je nedonošenček (praematurus), od 37. do 42. donošenček."),
    M(ZO, "Dve leti star otrok ima celiakijo. Kateri obrok je primeren?", ["Ovsena kaša s kakavom.", "Rižev narastek, hruškov kompot.", "Ječmenov narastek z zelenjavo.", "Mlečni kamutov zdrob z jagodami."], "B",
      "Riž nima glutena; oves, ječmen in kamut (pšenica) ga imajo."),
    M(ZO, "Kateri so mogoči zapleti preeklampsije?", ["Splav, zakasneli porod, velik plod.", "Raztrganina jajcevoda, zarastline.", "Okužbe, poškodba maternice, RhD-senzibilizacija.",
                                                    "Zastoj plodove rasti, prezgodnja ločitev posteljice, smrt matere."], "D", "B so zapleti zunajmaternične nosečnosti."),
    M(STA, "Komu je namenjen »Rdeči gumb«?", ["Ogroženim starostnikom, ki živijo doma.", "Starostnikom na rehabilitaciji v zdravilišču.", "Starostnikom v domu starejših.", "Hospitaliziranim starostnikom."], "A",
      "Ob padcu ali slabosti s pritiskom na gumb pokliče pomoč na daljavo."),
    K(ZA, 1, "Povežite (1 40 vdihov/min, 2 75 utripov/min, 3 140 utripov/min, 4 18 vdihov/min): normokardija pri 37-letniku; evpneja pri 37-letniku; normokardija pri 6 dni starem otroku; evpneja pri 6 dni starem otroku.",
      "2, 4, 3, 1", "Novorojenček ima utrip okoli 120 do 160 in 30 do 60 vdihov na minuto."),
    K(INT, 1, "Povežite (1 asistolija, 2 aritmija, 3 ekstrasistole, 4 ventrikularna fibrilacija): predčasni udarci z daljšo pavzo; prenehanje krčenja srca; migetanje prekatov; neenakomerni presledki med udarci.", "3, 1, 4, 2", ""),
    K(ZA, 1, "Povežite (1 navzea, 2 piroza, 3 regurgitacija, 4 malnutricija): vračanje vsebine iz želodca v požiralnik in usta; zgaga; siljenje na bruhanje; podhranjenost.", "3, 2, 1, 4", ""),
    K(ZA, 1, "Povežite vzroke s težavo (1 bruhanje, 2 inkontinenca urina, 3 obstipacija, 4 prekomerno znojenje): zastrupitev s hrano, nosečnost, pretres možganov; vročina, nizek krvni sladkor; "
             "oslabelost medeničnega dna, bolezni živčevja; premalo gibanja, tekočine in vlaknin.", "1, 4, 2, 3", ""),
    K(POS, 1, "Povežite preiskavo (1 kolposkopija, 2 kolonoskopija, 3 bronhoskopija, 4 mediastinoskopija): pregled prostora med pljučnima kriloma; pregled danke in debelega črevesa; pregled nožnice in materničnega vratu; "
              "pregled dihalnih poti.", "4, 2, 1, 3", ""),
    K(PP, 1, "Povežite vzrok z vrsto šoka (1 nevrogeni, 2 citotoksični, 3 hipovolemični, 4 kardiogeni): poškodba hrbtenjače; krvavitve, dehidracija, opekline, bruhanje, driska; zastrupitev s strupi; ishemija srca, okvare zaklopk.",
      "1, 3, 2, 4", ""),
    K(INT, 1, "Povežite dejavnike tveganja z boleznijo (1 kronični bronhitis, 2 osteoporoza, 3 akutni miokardni infarkt, 4 venska tromboza): postmenopavza, redčenje kostnine; ateroskleroza, diabetes, kajenje, hiperlipidemija; "
              "negibljivost, operacije, debelost; cigaretni dim, prah, vlaga, alergeni.", "2, 3, 4, 1", ""),
    K(KIR, 1, "Povežite (1 lokalna, 2 področna, 3 splošna anestezija, 4 premedikacija): pacient prejme hipnotik in sedativ; anestetik se vbrizga v operativni predel; anestetik, analgetik in mišični relaksans; anestetik ob večjih živcih.",
      "4, 1, 3, 2", ""),
    K(PP, 1, "Razvrstite poškodovance (1 najprej): odrgnina kolena; asistolija; zlom reber brez premika.", "3, 1, 2", ""),
    K(ZA, 1, "Razvrstite urejanje polsedečega položaja (1–5): blazina pod kolena in meča; pomik proti vzglavju; dvig vzglavja, blazina in podložitev rok; pokrčimo kolena in pod medenico namestimo sidro; posteljo dvignemo na delovno višino.",
      "4, 2, 5, 3, 1 (ali 4, 3, 5, 2, 1)", "Vedno začnemo z delovno višino postelje."),
    K(ZA, 1, "Katera vitalna funkcija se meri z avskultacijo?", "krvni tlak", "S stetoskopom poslušamo Korotkove tone."),
    K(ZA, 1, "Pacient je v 24 urah pogosto uriniral v majhnih količinah, skupaj 1500 ml. Za katero motnjo gre?", "polakisurija", "Skupna količina je normalna, zato ni oligurija."),
    K(VAR, 1, "Katero izolacijo izvajamo pri pacientih z zmanjšano imunsko odpornostjo?", "zaščitno izolacijo", "Varuje pacienta pred okužbami iz okolja (obratno kot pri kužnem pacientu)."),
    K(ZA, 1, "Zapišite smer umivanja pri pacientu po možganski kapi z levostransko hemiparezo.", "od zdrave proti hromi strani (od desne proti levi)", ""),
    K(PP, 1, "Naštejte znake popolne zapore dihalne poti (tri).", "tri od: ne more govoriti, ne more dihati ali diha z naporom, z roko se prijema za vrat, cianoza, nezavest", ""),
    K(ZO, 1, "Pri kateri starosti otroka svetujemo zobno kremo?", "po drugem letu, ko zna izpljuniti", ""),
    K(ZO, 1, "Naštejte znake angine pri otroku (štiri).",
      "štiri od: bolečine v žrelu in pri požiranju, odklanjanje hrane, rdeče žrelo in nebnici, gnojne obloge, vročina in mrzlica, povečane boleče vratne bezgavke, glavobol, slabost, bolečine v trebuhu, izcedek iz nosu, kašelj", ""),
    K(POS, 1, "V 1-ml ampuli je 3 g zdravila, predpisanih je 1500 mg. Koliko ml pripravite?", "0,5 ml", [(None, "3000 mg/ml; 1500 : 3000 = 0,5 ml")]),
]

DEL2 = [
    S("Stalni urinski kateter", [ZA], "Pacientka ima vstavljen stalni urinski kateter.", [
        P(1, "Kako pogosto praznimo urinsko vrečko?", "na 8 ur (trikrat na dan) oziroma ko je napolnjena do dveh tretjin", ""),
        P(1, "Kakšen mora biti položaj vrečke?", "vedno nižje od sečnega mehurja", "Tako se urin ne vrača v mehur, kar bi povečalo nevarnost okužbe."),
        P(2, "Naštejte intervencije (pet).",
          "pet od: opazujemo barvo in primesi urina, merimo diurezo, nadzorujemo lego vrečke in pretok, pacientka naj pije 2 do 3 litre, higiena rok in anogenitalna nega dvakrat na dan in po blatu, kateter umivamo krožno stran od sečnice, "
          "opazujemo kožo, katetra ne vlečemo, redno praznimo in menjamo vrečko, vitalne funkcije, odvzem urina po naročilu, čisto perilo, dokumentiranje", ""),
    ]),
    S("Globoka venska tromboza", [KIR], "Po obsežni operaciji je pri pacientu povečano tveganje za globoko vensko trombozo.", [
        P(2, "Naštejte znake (štiri).", "štiri od: napetost in teža v nogi, topa bolečina na dotik in pri hoji, oteklina, topla koža, razširjene površinske vene, pordela ali modrikasta koža", ""),
        P(2, "Naštejte preventivne intervencije (štiri).",
          "štiri od: gibanje in zgodnje vstajanje, elastični povoji ali kompresijske nogavice, antikoagulanti po naročilu, vaje za noge, počitek z dvignjenimi nogami, prehrana z manj maščob, opustitev razvad", ""),
    ]),
    S("Zadrt žebelj v dlani", [PP], "Delavcu se je na gradbišču globoko v dlan zadrl žebelj.", [
        P(2, "Kaj ocenjujemo pri oskrbi rane (pet)?", "pet od: mehanizem poškodbe, lokacija, velikost in globina rane, čas nastanka, krvavitev, tujki, gibljivost prstov, okolica rane, bolečina", ""),
        P(2, "Opišite ukrepe prve in nujne medicinske pomoči (pet).",
          "pet od: poskrbimo za varnost in ugotovimo mehanizem poškodbe; posedemo ga; z rokavicami pregledamo rano; tujka ne odstranimo, ampak ga stabiliziramo; rano sterilno pokrijemo; imobiliziramo; opazujemo obvezo; merimo VF; "
          "analgetik po naročilu in pomiritev; hiter prevoz v bolnišnico (112)", "Navedeno mora biti, da tujka ne odstranjujemo: zamaši rano in z odstranitvijo bi povzročili krvavitev."),
    ]),
    S("Rektalna aplikacija laksativa", [POS], "Pacient ima predpisano rektalno aplikacijo laksativa.", [
        P(1, "Kaj je laksativ?", "odvajalo, zdravilo, ki pospeši odvajanje blata", ""),
        P(1, "Katera farmacevtska oblika se najpogosteje aplicira rektalno?", "svečka (supozitorij)", ""),
        P(1, "Opišite položaj pacienta.", "bočni položaj z rahlo pokrčenimi koleni (Simsov položaj)", ""),
        P(1, "Razložite pravilo »pravi fiziološki pogoji«.", "Preverimo, ali pacientovo stanje dopušča aplikacijo zdravila na predpisan način.", "Npr. nezavesten pacient ne more pogoltniti tablete."),
    ]),
    S("Angina pektoris", [INT], "Pacient je odmetaval sneg, ko je začutil stiskajočo bolečino za prsnico.", [
        P(1, "Poimenujte bolečino pri angini pektoris.", "stenokardija", ""),
        P(2, "Opišite značilnosti bolečine (pet).",
          "pet od: močna, za prsnico, stiskajoča ali pekoča, popusti v mirovanju ali po nitroglicerinu, traja 1 do 5 minut, seva v čeljust, vrat, ramena, levo roko ali zgornji del trebuha, dihanje in položaj nanjo ne vplivata", ""),
        P(1, "Kakšen učinek dosežemo z nitroglicerinom?", "razširitev žil, manjša obremenitev srca in boljši dotok krvi, bolečina popusti", ""),
    ]),
    S("Norice", [ZO, KIR], "Tri leta star otrok ima norice.", [
        P(1, "Naštejte načine prenosa virusa varicella zoster (tri).", "tri od: kapljično, po zraku, z nosečnice na plod, z neposrednim stikom", ""),
        P(1, "Opišite razvoj izpuščaja.", "makula → papula → vezikula (lahko pustula) → ko mehurčki počijo, krusta", ""),
        P(2, "Naštejte intervencije pri osebni higieni (pet).",
          "pet od: poostrena higiena, večkrat na dan tuširanje z mlačno vodo, kožo popivnamo, opazujemo kožo in sluznice, poostrena anogenitalna in ustna nega, postrižemo nohte, kopel s hipermanganom po naročilu, "
          "lahka nedražeča oblačila, vsakodnevna menjava perila, zdravila po naročilu, dokumentiranje", "Kratki nohti zmanjšajo praskanje in okužbo mehurčkov."),
    ]),
    S("Novorojenček", [ZO], "V 40. tednu se je rodil deček.", [
        P(1, "Kdaj po rojstvu ocenjujemo po lestvici Apgar?", "po prvi in peti minuti (lahko še po deseti)", ""),
        P(2, "Opišite značilnosti glave novorojenčka (pet).",
          "pet od: glava je četrtina dolžine telesa, lobanjski del je večji od obraznega, kosti so mehke in povezane s šivi, tipljivi sta velika (romboidna, med temenicama in čelnicama) in mala mečava (med temenicama in zatilnico), "
          "prve dni je lahko nepravilne oblike, porodna oteklina ali podkožna krvavitev, lasje kasneje odpadejo", ""),
    ]),
    S("Sladkorna bolezen tipa 1 pri otroku", [ZO], "Sedemletni otrok ima diabetes mellitus tipa 1.", [
        P(1, "Od katerega hormona je odvisen diabetes tipa 1?", "od inzulina", ""),
        P(2, "Naštejte intervencije pri prehranjevanju in pitju (pet).",
          "pet od: pet enakomerno razporejenih obrokov, zdrava uravnotežena prehrana, veliko vlaknin, beljakovin in vitaminov, manj enostavnih sladkorjev in nasičenih maščob, živila z nizkim glikemičnim indeksom, nesladkane pijače, "
          "prehrana glede na telesno dejavnost, pred obrokom izmeri sladkor in si aplicira inzulin, takoj po inzulinu obrok, beleženje zaužitega, pogovor z otrokom, starši ne prinašajo druge hrane, dokumentiranje", ""),
    ]),
]
