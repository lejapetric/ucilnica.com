# Zdravstvena nega, poklicna matura, jesenski rok 2013 (P132-S301-1-1 in 1-2, 31. avgust 2013). Naloge RIC, rešitve po
# navodilih za ocenjevanje P132-S301-1-3; razlage so naše. Do leta 2019 je izpit imel dve izpitni poli.
LETO, ROK = 2013, "jesenski"
DATUM = "sobota, 31. avgust 2013"
MINUT = (40, 60)
TOCKE = (30, 30)
RIC = {
    "pola1": "https://www.ric.si/mma/p132-s301-1-1/2014100714311088/?m=1412685070",
    "pola2": "https://www.ric.si/mma/p132-s301-1-2/2014100714311196/?m=1412685071",
    "ocenjevanje": "https://www.ric.si/mma/p132-s301-1-3/2014100714311218/?m=1412685072",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

POLA1 = [
    M(INT, "Ekspiratorna dispneja se pojavi pri", ["diabetični komi.", "uremiji.", "astmi.", "hipoglikemiji."], "C",
      "Pri astmi so dihalne poti zožene; zrak gre noter, izdih pa je otežen in podaljšan s piskanjem."),
    M(ZO, "Regurgitacija pomeni", ["psihogeno bruhanje.", "bruhanje v loku.", "nenadno vračanje večjih količin želodčne vsebine.", "vračanje majhnih količin hrane takoj po hranjenju."], "D", "Regurgitacija pomeni vračanje majhnih količin hrane takoj po hranjenju (pogosto pri dojenčkih), brez napora bruhanja."),
    M(VAR, "Katero masko uporabimo pri kapljični izolaciji, če se pacientu približamo na manj kot 1 meter?", ["Kirurško masko.", "FFP1.", "FFP2.", "FFP3."], "C",
      "RIC kot pravilno upošteva B ali C. Po današnjih smernicah za kapljično izolacijo običajno zadošča kirurška maska."),
    M(POS, "Na nastajanje in izločanje urina vplivamo z zdravili, ki jih imenujemo", ["analgetiki.", "diuretiki.", "antipiretiki.", "spazmolitiki."], "B", "Diuretiki povečajo nastajanje in izločanje urina. Analgetiki lajšajo bolečino, antipiretiki znižujejo vročino, spazmolitiki sproščajo krče gladkih mišic."),
    M(INT, "Kateri je drugi stadij stomatitisa?", ["Rdečina in oteklina s posameznimi razjedami, pekoča bolečina, težave pri žvečenju in požiranju.", "Rahla rdečina in oteklina, rahlo pekoča bolečina.",
                                                 "Huda rdečina z obsežnimi razjedami, ne more žvečiti.", "Globoke krvaveče razjede, ne more se hraniti skozi usta."], "A", "B je prvi, C tretji, D četrti stadij."),
    M(KIR, "Kdaj odstranimo dlake z britjem pri pripravi operativnega polja?", ["Kadarkoli pred posegom.", "Dve uri pred posegom.", "Tri ure pred posegom.", "En dan pred posegom."], "B",
      "Britje povzroči drobne ranice, v katerih se bakterije hitro namnožijo; zato brijemo čim bližje posegu."),
    M(INT, "Katere zgodnje spremembe kože nastanejo zaradi obsevanja?", ["Hiperpigmentacija.", "Nastanek veziva.", "Rdečina, suho luščenje, pekoča bolečina.", "Razjeda, ki se ne zaceli."], "C",
      "Hiperpigmentacija in vezivo (fibroza) sta pozni spremembi."),
    K(ZO, 1, "Povežite (1 sednost, 2 vitalni znaki novorojenčka, 3 zlatenica novorojenčka, 4 prvo blato): ocena po Apgarjevi; intertrigo; mekonij; hiperbilirubinemija.", "2, 1, 4, 3", ""),
    K(ZA, 1, "Povežite (1 dispneja, 2 hiperventilacija, 3 evpneja, 4 stridor): normalno dihanje; piskajoče dihanje; čezmerno dihanje; oteženo dihanje.", "3, 4, 2, 1", ""),
    K(ZA, 1, "Povežite (1 140/min, 2 145/95 mm Hg, 3 8 vdihov/min, 4 50/min): hipertenzija; tahikardija; bradikardija; bradipneja.", "2, 1, 4, 3", ""),
    K(ZA, 2, "Povežite (1 nikturija, 2 rezidualni urin, 3 oligurija, 4 inkontinenca, 5 polakisurija, 6 anurija): ni urina; nenadzorovano uhajanje; pogosto boleče uriniranje v majhnih količinah; urin, ki ostane po mikciji; več urina ponoči; manj urina na dan.",
      "6, 4, 5, 2, 1, 3", "Za pet ali šest pravilnih 2 točki, za tri ali štiri 1 točka."),
    K(ZA, 2, "Povežite položaj (1 hrbtni, 2 polsedeči, 3 ginekološki, 4 hrbtni z dvignjenimi nogami, 5 stabilni bočni, 6 Simsov): nezavesten bolnik; rektalni pregled; hipovolemični šok; srčno popuščanje; po operaciji hrbtenice; enkratna kateterizacija mehurja.",
      "5, 6, 4, 2, 1, 3", "Za pet ali šest pravilnih 2 točki, za tri ali štiri 1 točka."),
    K(INT, 2, "Povežite (1 citostatiki, 2 alopecija, 3 metastaza, 4 karcinom, 5 limfom, 6 prekanceroza): zasevek; rak limfatičnega sistema; rak epitelnega izvora; predstadij raka; zavirajo delitev hitro rastočih celic; izpadanje las.",
      "3, 5, 4, 6, 1, 2", "Za pet ali šest pravilnih 2 točki, za tri ali štiri 1 točka."),
    K(VAR, 1, "Razvrstite ukrepe ob vbodu z uporabljeno iglo (1 najprej): prijavimo incident; iztisnemo kri; razkužimo; spiramo pod vodo vsaj 10 minut; rano sterilno pokrijemo.", "5, 1, 3, 2, 4", ""),
    K(POS, 1, "Predpisan je kisik s pretokom 2 l/min. Kateri pripomoček izberemo?", "dvorogi nosni kateter (kisikova očala), nosno-žrelni kateter, maska Venturi ali kisikova maska", "Za nizek pretok je najudobnejši nosni kateter."),
    K(POS, 1, "Zakaj je vlaženje kisika pomembno?", "da preprečimo izsušitev sluznice dihal ter s tem poškodbe, krvavitve in okužbe", ""),
    K(ZA, 1, "Kaj je karenca hrane?", "prepoved uživanja hrane in pijače v določenem času (nič per os)", ""),
    K(ZO, 1, "Kateri so najpogostejši zapleti po cepljenju dojenčka (tri)?", "tri od: rdečina, bolečina, oteklina na mestu vboda, povišana temperatura, hematom, alergijska reakcija", ""),
    K(VAR, 1, "Katerim nevarnostim je pacient najpogosteje izpostavljen v bolnišnici (tri)?", "tri od: okužbe, padci, napačna terapija, zamenjava pacienta ali dokumentacije, razjeda zaradi pritiska, samopoškodbe, zapleti operacij, opekline", ""),
    K(VAR, 2, "Katere standardne ukrepe izvajamo za preprečevanje bolnišničnih okužb (pet)?", "pet od: higiena rok, izolacija, osebna varovalna oprema, varno odstranjevanje ostrih predmetov, čiščenje, razkuževanje in sterilizacija pripomočkov, razkuževanje okolice in površin, ravnanje z umazanim perilom, tehnika nedotikanja, cepljenje, pravilna raba antibiotikov",
      "Za pet 2 točki, za štiri 1 točka."),
    K(STA, 2, "Pacient zaradi zloma kolka leži v postelji. Naštejte najpogostejše zaplete omejenega gibanja (štiri).", "razjeda zaradi pritiska, kontrakture, tromboza, zastojna pljučnica, obstipacija", "Za štiri 2 točki, za dve ali tri 1 točka."),
    K(INT, 2, "Pacient prejema citostatike. Opišite ukrepe za preprečevanje stomatitisa (pet).", "pet od: čiščenje ust po vsakem obroku in izpiranje med obroki, mehka ščetka in otroška pasta, v 3. in 4. stadiju vatirane palčke, izpiranje z žajbljevim in kamiličnim čajem, antiseptične tablete ali raztopine, vazelin za ustnice, mehka nedražeča hrana, nitkanje le ob normalnih trombocitih, dnevna ocena ust",
      "Za pet 2 točki, za tri ali štiri 1 točka."),
    K(KIR, 2, "Opišite intervencije pri pripravi pacienta na dan operacije (pet).", "pet od: ocena samooskrbe in sprememb stanja, obvestilo o času posega, higienska priprava, odstranjevanje dlak po navodilu, vitalne funkcije, odstranitev in shramba protez, povijanje nog ali antitrombotične nogavice, izpraznitev mehurja, premedikacija, varnost, preverimo tešč in identifikacijsko zapestnico, dokumentacija in kontrolni list, prevoz v operacijsko dvorano",
      "Za pet 2 točki, za tri ali štiri 1 točka."),
]

POLA2 = [
    S("Dehidracija in infuzija", [ZA, POS], "Pacient je zaradi bruhanja in driske močno dehidriran in dobiva infuzijo. Na mestu vboda kanile sta nastali oteklina in rdečina, mesto boli.", [
        P(2, "Naštejte vsaj šest znakov dehidracije.", "šest od: žeja, oligurija, anurija, razdražljivost, glavobol, vrtoglavica, suha usta, mišični krči, tahikardija, tahipneja, udrte oči, zmanjšan turgor, vročina, delirij, zaspanost, izguba zavesti, nizek tlak",
          "Za šest 2 točki, za štiri ali pet 1 točka."),
        P(2, "Opišite zdravstveno nego pacienta z infuzijo (štiri).", "štiri od: počutje, vitalne funkcije, pretok in kapljice na minuto, lega kanile, vbodno mesto in zapleti, količina in bilanca tekočin, pravilna uporaba infuzijske črpalke", "Za štiri 2 točki, za tri 1 točka."),
        P(2, "Kateri so mogoči zapleti infuzije (štiri)?", "štiri od: tromboflebitis, zračna embolija, pirogena reakcija, alergijska reakcija, paravenozno iztekanje",
          "Za štiri 2 točki, za tri 1 točka. Rdečina, oteklina in bolečina ob kanili kažejo na flebitis."),
    ]),
    S("Angina pektoris", [INT], "68-letni pacient se zdravi zaradi angine pektoris.", [
        P(2, "Kateri so znaki angine pektoris (tri)?", "huda stiskajoča, pekoča bolečina za prsnico, ki se širi v levo ramo, roko, vrat ali spodnjo čeljust; težko dihanje, slabost, znojenje, omotica, tahikardija, aritmija, strah pred smrtjo",
          "Bolečina za prsnico je obvezen odgovor: sama prinese 1 točko, s še dvema znakoma 2 točki."),
        P(1, "Kateri so sprožilni dejavniki (dva)?", "dva od: telesni napor, stres, mraz ali prehod iz toplega v mraz, obilen obrok", "Vsi povečajo porabo kisika v srcu, zožene koronarne žile pa ga ne dovedejo dovolj."),
        P(2, "Kako ukrepamo ob napadu (štiri)?", "štiri od: udoben polsedeči položaj, klic 112 ali zdravnika, nitroglicerin, če ga ima, sicer aspirin, pomirjanje in prisotnost, vitalne funkcije", "Za štiri 2 točki, za tri 1 točka."),
        P(1, "Kakšna je primerna prehrana pri boleznih srca in ožilja?", "lahka hrana v petih manjših obrokih z manj maščob in soli, več sadja, zelenjave in rib", ""),
    ]),
    S("Bronhoskopija", [POS], "Pacient že dlje kašlja in v sputumu je opazil kri; zdravnik ga je napotil na bronhoskopijo.", [
        P(1, "Kaj je bronhoskopija?", "endoskopska preiskava dihalnih poti in pljuč", ""),
        P(1, "Opišite diagnostični namen endoskopskih preiskav (dva).", "dva od: pregled notranjosti votlih organov, ugotavljanje sprememb, odvzem vzorcev za citološke, histološke in mikrobiološke preiskave", ""),
        P(1, "Opišite terapevtski namen endoskopskih preiskav (dva).", "dva od: manjši kirurški posegi, odstranjevanje tujkov, ustavljanje krvavitev, aplikacija zdravil, odstranitev tekočine, razširitev zožitev", ""),
        P(2, "Kateri so mogoči zapleti bronhoskopije (štiri)?", "štiri od: krvavitev, perforacija, okužba, kašelj, pnevmotoraks, hipoksija, motnje ritma, laringospazem, zastoj dihanja", "Za štiri 2 točki, za dva ali tri 1 točka."),
    ]),
    S("Bruhanje pri dojenčku", [ZO], "Trimesečna deklica je ponoči šestkrat bruhala in odklanja tekočino.", [
        P(1, "Kaj opazujemo pri otroku, ki bruha (štiri)?", "štiri od: primesi, barva, količina, vonj, pogostost, čas, tip bruhanja, drugi znaki (bolečine, vročina, driska, kašelj, izguba teže), splošni videz", ""),
        P(1, "Katere tipe bruhanja ločimo pri otroku (dva)?", "dva od: bljuvanje (regurgitacija), eksplozivno bruhanje v loku, bruhanje zmerne moči, ruminacija", ""),
        P(1, "Imenujte dva negovalna problema.", "dva od: dehidracija, nevarnost aspiracije, poškodovana koža okoli vratu, nezadostna prehrana, utrujenost, pomanjkanje znanja staršev", ""),
        P(2, "Katere intervencije izvajamo (pet)?", "pet od: nesladkan čaj ali prekuhana voda po požirkih, večkratno tehtanje, bočni položaj z dvignjenim vzglavjem, opazovanje izbruhane vsebine, osebna higiena in menjava oblačil, urejena posteljica, zdravila po naročilu, bilanca tekočin, opazovanje kože, sluznic in fontanele, vitalne funkcije, pomirjanje, dokumentiranje, nega ustnic, miren prezračen prostor",
          "Za pet 2 točki, za tri ali štiri 1 točka."),
    ]),
    S("Prehrana v nosečnosti", [ZO], "Žena je v 8. tednu nosečnosti.", [
        P(1, "Zakaj je pravilna prehrana v nosečnosti pomembna (dva)?", "dva od: normalna rast in razvoj ploda, večja odpornost, dobro počutje nosečnice, preprečevanje zapletov", ""),
        P(2, "Kakšna je primerna prehrana in katera živila naj vsebuje (pet)?", "pet od: uravnotežena lahka hrana z beljakovinami, vitamini, kalcijem in železom, sveža neoporečna živila, pet obrokov na dan, sadje in zelenjava, pusto meso, ribe, rastlinska olja (omega-3), mleko in mlečni izdelki, polnovredna žita, 2–3 l tekočine",
          "Za pet 2 točki, za štiri 1 točka."),
        P(1, "Katerim živilom naj se izogiba (tri)?", "tri od: sladkor in sladkarije, mastne jedi, slana in konzervirana hrana, pikantne jedi, napenjajoča živila, alkohol, kava, gazirane pijače, školjke, plesnivi siri, surovo meso", ""),
        P(1, "Kakšne posledice ima lahko nepravilna prehrana (dva)?", "dva od: spontani splav, prezgodnji porod, čezmerna teža, slabša odpornost, večje tveganje za EPH-gestozo, nepravilen razvoj otroka", ""),
    ]),
    S("Opeklina roke", [PP], "Pri peki krompirčka si je poškodovanec opekel dlan in polovico podlakti.", [
        P(1, "Opišite prvo pomoč (tri).", "tri od: varnost in ocena stanja, odstranimo vzrok, hlajenje s čisto tekočo vodo okoli 15 °C (15 minut, ne več kot 30), sterilna ali opeklinska obloga, imobilizacija, odstranitev nakita, obleke ne slačimo (razen pri oparinah in kemičnih opeklinah), klic 112 in prevoz", ""),
        P(2, "Po pravilu devetk ocenite deleže telesne površine.", "glava in vrat 9 %, vsaka roka 9 %, trup spredaj 18 %, hrbet 18 %, vsaka noga 18 %, spolovilo in presredek 1 %",
          "Na izpitu so se deleži vpisovali na sliko telesa. Za štiri ali več pravilnih 2 točki, za tri 1 točka. Dlan in polovica podlakti sta približno 4–5 % telesne površine."),
    ]),
]
