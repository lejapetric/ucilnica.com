# Zdravstvena nega, poklicna matura, jesenski rok 2017 (P172-S301-1-1 in 1-2, 31. avgust 2017). Naloge RIC, rešitve po
# navodilih za ocenjevanje P172-S301-1-3; razlage so naše. Do leta 2019 je izpit imel dve izpitni poli.
LETO, ROK = 2017, "jesenski"
DATUM = "četrtek, 31. avgust 2017"
MINUT = (40, 60)
TOCKE = (30, 30)
RIC = {
    "pola1": "https://www.ric.si/mma/p172-s301-1-1/2018040611044737/?m=1523005365",
    "pola2": "https://www.ric.si/mma/p172-s301-1-2/2018040611044879/?m=1523005366",
    "ocenjevanje": "https://www.ric.si/mma/p172-s301-1-3/2018040611044945/?m=1523005367",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

POLA1 = [
    M(ZA, "Kaj je somnolenca?", ["Pacient se ne odziva na nobene dražljaje.", "Pacient napačno doživlja dogajanje in je zbegan.",
                                "Pacient je zaspan in odgovarja le na preprosta vprašanja.", "Pacient je nemiren in se odziva le na močne dražljaje."], "C",
      "Somnolenca je najblažja kvantitativna motnja zavesti; sledita ji sopor in koma."),
    M(INT, "Kaj je disfagija?", ["Motnja požiranja.", "Slaba prebava.", "Siljenje na bruhanje.", "Vračanje želodčne vsebine v požiralnik."], "A", "Fagein pomeni jesti; slaba prebava je dispepsija."),
    M(ZA, "Po kateri lestvici ocenimo ogroženost za razjedo zaradi pritiska?", ["Morse.", "Apgar.", "Glasgow.", "Waterlow."], "D",
      "Morse ocenjuje ogroženost za padec, Apgar stanje novorojenčka, Glasgow zavest."),
    M(POS, "Kaj je kolposkopija?", ["Endoskopija danke in debelega črevesa.", "Endoskopija maternice.", "Endoskopija nožnice in materničnega vratu.", "Endoskopija kolčnega sklepa."], "C",
      "Kolpos je nožnica; A je kolonoskopija, B histeroskopija."),
    M(PP, "Poškodovanec, ki je pri zavesti, je močno krvavel iz podlakti; krvavitev ste ustavili. V kateri položaj ga namestimo?", ["Na hrbet z dvignjenimi nogami, vzglavjem in podloženimi koleni.",
                                                                                                                                  "Na hrbet z nogami, dvignjenimi za 30 cm.", "V stabilni bočni položaj.", "V polsedeči položaj."], "B",
      "Po veliki izgubi krvi grozi šok; dvignjene noge vrnejo nekaj krvi v osrednji obtok."),
    M(INT, "Kateri so znaki arterijske hipertenzije?", ["Glavobol, vrtoglavica, rdečica obraza, zvonjenje v ušesih, dispneja, utrujenost.", "Vrtoglavica, cianoza, ortopneja, hipotermija.",
                                                      "Glavobol, bledica, hipertermija, anemija.", "Rdečica, bradikardija, bradipneja, ascites."], "A", "Znaki arterijske hipertenzije so glavobol, vrtoglavica, rdečica obraza, zvonjenje v ušesih, dispneja in utrujenost."),
    M(INT, "Katera živila so prepovedana pacientu z nevtropenijo?", ["Omleta z marmelado in slivov kompot.", "Probiotični jogurt z oreščki in naravnim medom.",
                                                                  "Prekuhana zelenjava in ribe v konzervi.", "Dušeno zelje s pire krompirjem in kuhana govedina."], "B",
      "Pacient z malo nevtrofilci se ne more braniti pred mikrobi; probiotiki so žive bakterije, med in oreščki pa lahko vsebujejo glive in bakterije."),
    M(VAR, "Kateri so znaki streptokokne angine?", ["Glavobol, trikotnik Filatova, vročina.", "Malinast jezik, vezikule v ustih, solzenje.",
                                                  "Kašelj z izmečkom, razjede v ustih, bolečina v obrazu.", "Pordeli nebnici, bolečine pri požiranju, povečane boleče vratne bezgavke."], "D",
      "Trikotnik Filatova in malinast jezik sta znaka škrlatinke."),
    M(ZO, "Kakšna je nega popka tridnevnega novorojenčka, ki se celi brez zapletov?", ["S sterilnim zložencem in 100-odstotnim etanolom.", "Z vodo in blagim milom ter sterilnim zložencem.",
                                                                                     "S sterilnim zložencem in sterilno fiziološko raztopino.", "Z vatirano palčko in 3-odstotnim vodikovim peroksidom."], "C",
      "Danes popka ne mažemo z alkoholom; zadošča čiščenje s fiziološko raztopino in suha nega."),
    M(ZO, "Kdaj se začne izločati prehodno mleko?", ["1.–2. dan po porodu.", "4.–5. dan po porodu.", "7.–8. dan po porodu.", "9.–10. dan po porodu."], "B",
      "Prve dni se izloča mlezivo, okoli 4. dne pa mleka hitro prihaja več (»nalivanje dojk«)."),
    M(ZO, "Kateri so znaki prirojene srčne napake pri otroku?", ["Cianoza, utrujenost, dispneja, betičasti prsti.", "Rdečica obraza, bolečine v mišicah, znojenje.",
                                                               "Vročina, polakisurija, žeja.", "Mišični krči, zaspanost, nizka temperatura."], "A", "Pri prirojeni srčni napaki je kri slabše oksigenirana: pojavijo se cianoza, utrujenost, dispneja in betičasti prsti."),
    M(ZO, "Katera živila so primerna za predšolskega otroka z drisko?", ["Kruh s semeni in pašteto, kompot iz suhih sliv.", "Polnozrnati kruh z mlečnim namazom, jabolko, čaj z medom.",
                                                                       "Polnozrnate testenine z mesno omako, solata, sadni sok.", "Dušena riba s kuhanim krompirjem, banana, čaj iz suhih borovnic."], "D",
      "Banana in borovnice zapirajo, kuhana riba in krompir sta lahko prebavljiva. Suhe slive in polnozrnata hrana odvajajo."),
    K(ZA, 1, "Povežite (1 ortopneja, 2 Cheyne-Stokesovo dihanje, 3 hipoventilacija, 4 hiperventilacija): plitvo, počasno dihanje z zastajanjem CO2; težko dihanje leže, ki izgine sede; hitro površinsko dihanje s prevelikim izdihom CO2; nepravilen ritem z obdobji apneje.",
      "3, 1, 4, 2", ""),
    K(ZA, 1, "Povežite (1 tahikardija, 2 bradikardija, 3 hipertenzija, 4 hipotenzija): 110/min; 90/55 mm Hg; 56/min; 150/90 mm Hg.", "1, 4, 2, 3", ""),
    K(KIR, 1, "Povežite (1 cistostoma, 2 kolostoma, 3 ileostoma, 4 urostoma): sečevod speljan na trebušno steno; tanko črevo na trebušni steni; kateter skozi trebušno steno v mehur; debelo črevo na trebušni steni.",
      "4, 3, 1, 2", ""),
    K(ZA, 1, "Povežite (1 disurija, 2 nikturija, 3 enuresis nocturna, 4 anurija): pogosto uriniranje ponoči; ni nastajanja urina; boleče uriniranje; nezavedno močenje postelje.", "2, 4, 1, 3", ""),
    K(INT, 1, "Povežite (1 paraplegija, 2 parapareza, 3 tetrapareza, 4 tetraplegija): delna ohromelost vseh okončin; delna ohromelost nog; popolna ohromelost vseh okončin; popolna ohromelost nog.",
      "3, 2, 4, 1", "Tetra- pomeni vse štiri okončine, para- obe nogi; -pareza je delna, -plegija popolna ohromelost."),
    K(POS, 1, "Povežite (1 antipiretiki, 2 antiseptiki, 3 antimikotiki, 4 antihistaminiki): uničujejo mikroorganizme na koži in sluznicah; proti glivam; proti alergiji; za znižanje temperature.", "2, 3, 4, 1", ""),
    K(INT, 1, "Povežite (1 nefropatija, 2 nevropatija, 3 retinopatija, 4 diabetična noga): okvara žil in živcev nog; okvara ledvic; okvara mrežnice; okvara perifernega in avtonomnega živčevja.",
      "4, 1, 3, 2", ""),
    K(VAR, 1, "Povežite (1 kontaminacija, 2 inkubacija, 3 dekolonizacija, 4 izolacija): odstranjevanje MRSA s kože in sluznic; prehodno onesnaženje z mikroorganizmi; osamitev pacienta; čas od okužbe do znakov bolezni.",
      "3, 1, 4, 2", ""),
    K(ZO, 1, "Povežite (1 mekonij, 2 kolostrum, 3 regurgitacija, 4 ruminacija): blato v prvih 24 urah; nehoteno vračanje hrane takoj po hranjenju; prvo mleko z veliko protiteles; vračanje hrane, ki jo dojenček sproži sam in jo prežvekuje.",
      "1, 3, 2, 4", ""),
    K(INT, 1, "Povežite (1 hemofilija, 2 levkemija, 3 sideropenična anemija, 4 perniciozna anemija): pomanjkanje folne kisline in B12; maligni levkociti; pomanjkanje železa; prirojena motnja strjevanja.",
      "4, 2, 3, 1", ""),
    K(PP, 1, "Razvrstite poškodovance (1 najprej): odprti zlom golenice; popolna zapora dihalne poti; zlom ključnice.", "2, 1, 3",
      "Popolna zapora dihalne poti povzroči smrt v nekaj minutah. Odprti zlom lahko močno krvavi in se okuži."),
    K(ZA, 1, "Poimenujte v latinščini dve mesti za merjenje pulza na nogi.", "dve od: arteria femoralis (dimlje), arteria poplitea (pod kolenom), arteria dorsalis pedis (hrbtišče stopala), arteria tibialis posterior (za notranjim gležnjem)",
      "Na izpitu je bilo mesti treba označiti tudi na sliki noge."),
    K(ZA, 1, "Zakaj pacienta pri bruhanju namestimo v sedeči ali bočni položaj?", "da preprečimo aspiracijo izbruhane vsebine v dihala oziroma zadušitev", ""),
    K(ZA, 1, "Kaj opazujemo pri stanju las in lasišča (tri)?", "tri od: prhljaj, pretirano izpadanje las, uši, lišaji ali rane, srbeče lasišče, mastni lasje", ""),
    K(VAR, 1, "Kako preverimo identiteto pacienta pred intervencijo (dva načina)?", "dva od: preverimo podatke v dokumentaciji, vprašamo pacienta, kako mu je ime in kako se piše, pogledamo identifikacijsko zapestnico",
      "Pacienta vprašamo odprto (»Kako vam je ime?«), ne pa »Ste vi gospod Novak?«, ker zmeden pacient lahko pritrdi."),
    K(PP, 1, "V katerih primerih ob epileptičnem napadu pokličemo 112 (dva)?", "dva od: prvi napad, zaporedni napadi, napad traja več kot 5 minut, poškodba ali bruhanje, oseba se po napadu ne zave, napad v vodi, nosečnica, sladkorni bolnik", ""),
    K(ZO, 1, "Opišite znake glivičnega vnetja nožnice (dva).", "dva od: bel izcedek, podoben sesirjenemu mleku, srbenje zunanjega spolovila, rdečina, rahla oteklina", ""),
    K(POS, 1, "V 5-ml ampuli je 8 mg zdravila, predpisani so 4 mg. Koliko ml pripravimo?", "2,5 ml", [(None, "8 mg je v 5 ml, torej 1,6 mg v 1 ml."), (None, "4 mg je polovica od 8 mg, zato vzamemo polovico ampule: 2,5 ml.")]),
]

POLA2 = [
    S("Motnje požiranja", [INT, ZA], "Pacient težko požira.", [
        P(2, "Naštejte znake motenj požiranja (pet).", "pet od: zaletavanje hrane ali tekočine, čezmerno slinjenje, zastajanje hrane v ustih in iztekanje iz ust, težavno in boleče požiranje, kašelj, dušenje",
          "Za pet 2 točki, za štiri ali tri 1 točka."),
        P(1, "Naštejte možna zapleta (dva).", "dva od: aspiracija, dehidracija, podhranjenost, pljučnica", ""),
        P(1, "Kakšna naj bo konsistenca hrane?", "gosta, mehka ali pasirana", "Redka tekočina najhitreje steče v grlo, preden se zapre poklopec."),
    ]),
    S("Drenaža rane", [KIR], "Pacient ima v predelu kirurške rane drenažno cevko z aktivno drenažo.", [
        P(2, "Opišite razliko med pasivno in aktivno drenažo.", "Pri pasivni drenaži tekočina odteka zaradi razlike v tlaku in težnosti (prosti pad), pri aktivni pa jo izsesava podtlak (vakuumska steklenica ali črpalka).",
          "Za vsako pravilno opisano vrsto 1 točka."),
        P(2, "Opišite intervencije pri pacientu z drenažo (pet).", "pet od: opazovanje količine in videza izločka, prehodnost cevke (ni prepognjena ali stisnjena), delovanje vakuuma, steklenica nižje od rane, aseptična preveza vstopnega mesta, opazovanje kože in obloge, menjava steklenice, bilanca tekočin, vitalne funkcije in bolečina, splošno počutje in samooskrba, dokumentiranje, prepoznavanje zapletov",
          "Za pet 2 točki, za štiri ali tri 1 točka. Steklenica mora biti nižje, da izloček ne steče nazaj v rano."),
    ]),
    S("Kontaktna izolacija (VRE)", [VAR], "Pri pacientu se zaradi okužbe z VRE (proti vankomicinu odporni enterokok) izvaja kontaktna izolacija.", [
        P(1, "Katero masko uporabimo pri kontaktni izolaciji?", "kirurško masko", "Respirator (FFP2/FFP3) potrebujemo pri aerogenem prenosu, npr. pri tuberkulozi."),
        P(1, "S katerimi pravili seznanimo pacienta v izolaciji (dva)?", "dva od: namen in postopki izolacije, higiena rok (posebej po uporabi stranišča), ne zapušča sobe, omejitve obiskov", ""),
        P(2, "Kako pripravimo bolniško sobo (štiri)?", "štiri od: enoposteljna soba s sanitarijami, napis kontaktna izolacija na vratih, osebna varovalna oprema in razkužilo pri vhodu, koš za odpadke iz zdravstva, čista razkužena postelja, pripomočki samo za tega pacienta (merilnik tlaka, termometer)",
          "Za štiri 2 točki, za tri ali dve 1 točka."),
    ]),
    S("Zapora dihalne poti pri otroku", [PP, ZO], "Pri osemletnem otroku je zaradi tujka prišlo do zapore dihalne poti.", [
        P(1, "Naštejte znake delne zapore (dva).", "dva od: učinkovit kašelj, odgovarja na vprašanja, jok, je pri zavesti", "Pri delni zapori otroka le spodbujamo h kašlju."),
        P(1, "Naštejte znake popolne zapore (tri).", "tri od: neučinkovit ali tih kašelj, ne more govoriti, dispneja, cianoza, ožanje zavesti, roka na vratu, nemir in strah", ""),
        P(2, "Opišite ukrepe pri popolni zapori (pet).", "pet od: do 5 udarcev med lopatici, do 5 pritiskov na trebuh (Heimlichov prijem), izmenjavanje do izpada tujka ali prihoda reševalcev, preverjanje po vsakem udarcu, ob nezavesti sprostimo dihalno pot in odstranimo vidni tujek, otroka položimo na trdo podlago, 5 začetnih vpihov, TPO 15 : 2, pred vpihom pogledamo v usta, klic 112",
          "Za pet 2 točki, za štiri ali tri 1 točka."),
    ]),
    S("Zdravila", [POS], "Pacient ima predpisano zdravilo proti bolečinam.", [
        P(2, "Pojasnite pravila za shranjevanje zdravil (štiri).", "štiri od: upoštevamo navodila proizvajalca, čist, suh prostor s temperaturo do 24 °C, omarice, ki se zaklepajo, izvirna embalaža z navodilom, razvrščena po abecedi, obliki ali učinku, termolabilna zdravila v hladilniku samo za zdravila, narkotiki zaklenjeni skupaj z evidenco",
          "Za štiri 2 točki, za tri 1 točka."),
        P(2, "Naštejte pravila za varno dajanje zdravil (enajst).", "pravi pacient, pravo zdravilo, pravi odmerek, pravi čas, pravi način, pravi fiziološki pogoji, pravilno informiranje, privoljenje pacienta, opazovanje po aplikaciji, vrednotenje učinka, dokumentiranje",
          "Za enajst 2 točki, za deset ali devet 1 točka. Prvih pet je osnovno pravilo »5 P«."),
    ]),
    S("Hranjenje po možganski kapi", [INT, STA], "Pacient je po možganski kapi; ima levostransko hemiparezo in se hrani per os.", [
        P(1, "Katera sta najpogostejša vzroka možganske kapi?", "krvni strdek (embolija) in krvavitev", "Ishemična kap (zapora žile) je veliko pogostejša od hemoragične."),
        P(1, "S katere strani hranimo pacienta z levostransko hemiparezo?", "z zdrave, desne strani", "Na ohromeli strani pacient slabše čuti in hrana mu zastaja v ustih."),
        P(2, "Opišite intervencije pri prehranjevanju in pitju (štiri).", "štiri od: mehka, kašasta hrana, hrano postavimo pred pacienta, da jo vidi in vonja, upoštevamo dieto, preverimo temperaturo, hranimo počasi in potrpežljivo, žlica do 1/3, preverimo, da hrana ni zastala v ustih, po obroku sedi še pol ure, spodbujamo samostojnost, nedrseča podlaga, bilanca tekočin, dokumentiranje",
          "Za štiri 2 točki, za tri 1 točka."),
    ]),
    S("Opekline pri majhnem otroku", [ZO], "Dveletni otrok ima opeklino leve dlani.", [
        P(2, "Opišite ukrepe za preprečevanje opeklin pri majhnih otrocih (štiri).", "štiri od: preverimo temperaturo hrane in pijače, vroče posode ne puščamo v dosegu, nadzorujemo temperaturo vode pri umivanju, varujemo pred likalnikom, izpušno cevjo in svečami, zavarujemo štedilnik (zadnje plošče, ograjica), vžigalice spravimo, otroka ne puščamo ob ognju brez nadzora",
          "Za štiri 2 točki, za tri 1 točka."),
        P(1, "Katere so druge pogoste nezgode pri majhnih otrocih (tri)?", "tri od: padci, zastrupitve, vreznine, zadušitev, utopitev, prometne nesreče, električni udar", ""),
    ]),
    S("Bronhialna astma pri otroku", [ZO], "Otrok, star 18 mesecev, se zdravi zaradi bronhialne astme.", [
        P(1, "Naštejte znake bronhialne astme (tri).", "tri od: dispneja (piskanje, stridor), suh dražeč kašelj, tiščanje v prsih, tahipneja, bledica ali cianoza, utrujenost", ""),
        P(2, "Opišite intervencije pri otroku z astmo (pet).", "pet od: opazovanje in vitalne funkcije (zlasti dihanje), SpO2, dvignjeno vzglavje (polsedeči ali sedeči položaj), mikroklima (vlažnost 60 %, 21 °C), manjši pogosti obroki in dovolj tekočine, odstranjevanje alergenov, kisik in inhalacije po naročilu, merjenje PEF pred in po bronhodilatatorju, dokumentiranje",
          "Za pet 2 točki, za štiri ali tri 1 točka."),
    ]),
]
