# Zdravstvena nega, poklicna matura, spomladanski rok 2018 (P181-S301-1-1 in 1-2, 11. junij 2018). Naloge RIC, rešitve po
# navodilih za ocenjevanje P181-S301-1-3; razlage so naše. Do leta 2019 je izpit imel dve izpitni poli.
LETO, ROK = 2018, "spomladanski"
DATUM = "ponedeljek, 11. junij 2018"
MINUT = (40, 60)
TOCKE = (30, 30)
RIC = {
    "pola1": "https://www.ric.si/mma/p181-s301-1-1/2018100410112728/?m=1538640688",
    "pola2": "https://www.ric.si/mma/p181-s301-1-2/2018100410112860/?m=1538640688",
    "ocenjevanje": "https://www.ric.si/mma/p181-s301-1-3/2018100410112950/?m=1538640690",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

POLA1 = [
    M(KIR, "Kaj je traheostoma?", ["Kirurška odprtina na vratu, ki vodi v sapnik.", "Kirurška odprtina na vratu, ki vodi v požiralnik.", "Kirurška odprtina na vratu, ki vodi v žrelo.", "Kirurška odprtina na vratu, ki vodi v pljuča."], "A",
      "Trahea je sapnik; odprtina v požiralnik bi bila ezofagostoma."),
    M(INT, "Katera živila so primerna za pacienta z obstipacijo?", ["Čokolino, banana, korenčkov sok.", "Mlečni kruh s čokoladnim namazom, jabolčna čežana.", "Polnozrnati kruh, suhe fige, zelena solata.", "Testenine iz bele moke, marelice, puding."], "C",
      "Vlaknine povečajo prostornino blata in pospešijo peristaltiko; banana, korenje in bela moka zapirajo."),
    M(VAR, "Med katere odpadke odvržemo uporabljeno injekcijsko iglo, ki je prišla v stik s krvjo?", ["Infektivne odpadke.", "Ostre infektivne odpadke.", "Ostre neinfektivne odpadke.", "Nenevarne patološke odpadke."], "B",
      "Igla je ostra in okužena, zato gre v trdo zbiralnikov posodo za ostre infektivne odpadke."),
    M(POS, "Za kaj se uporabljajo antacidi?", ["Za zniževanje holesterola.", "Za izločanje prebavnih encimov.", "Za odvajanje vode iz telesa.", "Za nevtralizacijo želodčne kisline."], "D", "Odvajanje vode je naloga diuretikov."),
    M(ZO, "Kateri hormon pospešuje krčenje maternice?", ["Prolaktin.", "Oksitocin.", "Noradrenalin.", "Gonadotropin."], "B", "Prolaktin spodbuja nastajanje mleka, oksitocin pa krčenje maternice in iztekanje mleka."),
    M(INT, "Kateri so znaki angine pektoris?", ["Bolečina pri požiranju, pordeli nebnici in vročina.", "Bolečina za prsnico, ki izžareva v levo roko in ne popusti po nitroglicerinu.",
                                              "Bolečina za prsnico, ki izžareva v levo roko in popusti po nitroglicerinu.", "Bolečina v epigastriju, ki izžareva v desno ramo."], "C",
      "Če bolečina po nitroglicerinu ne popusti, sumimo na srčni infarkt (B). A opisuje angino v grlu (tonzilitis)."),
    M(INT, "Katera prehrana je primerna za pacienta po možganski kapi z motnjo požiranja?", ["Zelena solata, telečji zrezek.", "Pečen piščanec, krompirjeva solata.", "Čista kokošja juha, kuhana govedina.", "Gosta kremna juha, puding."], "D",
      "Redke tekočine (čista juha) najlažje zaidejo v dihala, trda hrana pa se težko prežveči. Najvarnejša je gosta, gladka hrana."),
    M(VAR, "Kako se najpogosteje prenaša beta hemolitični streptokok, ki povzroča škrlatinko?", ["Po krvi.", "Kapljično.", "Transmisivno.", "Aerogeno."], "B", "Streptokok, ki povzroča škrlatinko, se najpogosteje prenaša kapljično, s kašljanjem, kihanjem in govorjenjem."),
    M(ZO, "Katere so telesne značilnosti nedonošenčka takoj po rojstvu?", ["Tanka prosojna koža z malo maščevja, kratki nohti, kratek in ozek vrat.",
                                                                        "Rožnata koža s kazeoznim verniksom, dobro razvito podkožno maščevje.",
                                                                        "Suha, luščeča se koža, dobro razvito maščevje.", "Pomodrela koža, nohti preraščajo konice prstov."], "A",
      "B opisuje donošenega novorojenčka; luščenje kože in dolgi nohti kažejo na prenošenost."),
    M(ZO, "Katera igrača spodbuja družabnost pri predšolskem otroku? (A plišasti medvedek, B družabna igra s figurami in kocko (Človek, ne jezi se), C pobarvanka z dinozavri, D lesen gugalni konjiček)",
      ["A.", "B.", "C.", "D."], "B",
      "Pri družabni igri se mora otrok igrati z drugimi, čakati na vrsto in upoštevati pravila. Ostale igrače so za igro v samoti."),
    M(ZO, "Trimesečni dojenček ima dispnejo. V kateri položaj ga namestimo za spanje in počitek?", ["Trebušni, ravno ležišče, glavica nagnjena vstran.", "Ravno ležišče, izmenično bočni in hrbtni položaj na dve uri.",
                                                                                                 "Vzglavje dvignjeno za 30°, izmenično trebušni in hrbtni.", "Vzglavje dvignjeno za 30–60°, izmenično bočni in hrbtni."], "D",
      "Dvignjeno vzglavje zniža prepono in olajša dihanje; trebušni položaj za spanje dojenčka ni varen."),
    M(ZO, "Kateri so značilni znaki bronhialne astme pri otroku?", ["Gnojen izmeček, Kussmaulovo dihanje.", "Vročina, hipoventilacija.", "Napadi suhega, dražečega kašlja, stridor.", "Produktiven kašelj, hiperventilacija."], "C",
      "Kussmaulovo dihanje je značilno za ketoacidozo, gnojen izmeček za bakterijsko okužbo."),
    K(ZA, 1, "Povežite (1 normalna zavest, 2 somnolenca, 3 zmedenost, 4 delirantno skaljena zavest): buden, a neorientiran; prebudijo ga fiziološki dražljaji; orientiran in kritično presoja; dezorientiran s halucinacijami.",
      "3, 2, 1, 4", ""),
    K(ZA, 1, "Povežite (1 normokardija, 2 bradikardija, 3 tahikardija, 4 asistolija): 65/min; prenehanje krčenja srca; 52/min; 105/min.", "1, 4, 2, 3", ""),
    K(ZA, 1, "Povežite (1 enuresis nocturna, 2 nikturija, 3 rezidualni volumen, 4 retenca urina): zastoj urina v mehurju; več urina ponoči; nezavedno močenje postelje v spanju; do 50 ml urina ostane po mikciji.",
      "4, 2, 1, 3", "Pri nikturiji se človek zbudi in gre na stranišče, pri enurezi pa urin odteče med spanjem."),
    K(POS, 1, "Povežite (1 torakoskopija, 2 laringoskopija, 3 mediastinoskopija, 4 bronhoskopija): žrelo in grlo; prostor med pljučnima kriloma; sapnik in sapnice; pljučna površina in plevralni prostor.",
      "2, 3, 4, 1", "Mediastinum je prostor med pljuči, kjer ležita srce in velike žile."),
    K(POS, 1, "Povežite (1 biopsija, 2 punkcija, 3 spirometrija, 4 elektroencefalografija): odvzem telesne tekočine z iglo; električna dejavnost možganske skorje; delovanje pljuč; odvzem spremenjenega tkiva.",
      "2, 4, 3, 1", ""),
    K(INT, 1, "Povežite ukrep (1 stomatitis, 2 levkopenija, 3 sideropenična anemija, 4 trombocitopenija): preprečevanje poškodb; hladna mehka hrana; živila z železom; nevtropenična dieta.",
      "4, 1, 3, 2", "Pri premalo trombocitih že majhna poškodba povzroči krvavitev."),
    K(PP, 1, "Povežite ukrep (1 krvavitev iz karotide, 2 amputacija goleni, 3 oparina podlakti, 4 površinska rana): hemostatska gaza in pritisk s prsti; hlajenje; namenski zažemek; spiranje s fiziološko raztopino in obliž.",
      "1, 3, 2, 4", "Vratu ne smemo podvezati, zato krvavitev iz karotide ustavimo z neposrednim pritiskom."),
    K(ZO, 1, "Povežite čas uvajanja (1 po 6. mesecu, 2 po 1. letu, 3 najpozneje do 10. meseca, 4 med 4. in 6. mesecem): med; sadje; jajce; gosta hrana s koščki.",
      "2, 4, 1, 3", "Med šele po letu dni zaradi nevarnosti botulizma."),
    K(ZO, 1, "Povežite ukrep (1 nahod, 2 bronhitis, 3 levkemija, 4 hemofilija): zaščitna izolacija, sterilna dieta; čiščenje nosu s fiziološko raztopino; izogibanje poškodbam; kisik po naročilu.",
      "3, 1, 4, 2", ""),
    K(PP, 1, "Razvrstite poškodovance (1 najprej): odrgnina kolena; nezavest; zaprti zlom nadlahti.", "3, 1, 2", ""),
    K(POS, 1, "V katerih primerih pacientu izmerimo pulzno oksimetrijo (dva)?", "dva od: pri kisikovi terapiji, pri nenadnem poslabšanju stanja, pri dispneji, pri cianozi (hipoksiji), pri boleznih dihal ali srca", ""),
    K(ZA, 1, "Naštejte vzroke dehidracije (tri).", "tri od: premalo pitja, bruhanje, driska, čezmerno znojenje, povišana temperatura, čezmerno pitje alkohola",
      "Alkohol zavira hormon, ki zadržuje vodo (ADH), zato človek izloči več urina."),
    K(KIR, 1, "Kakšna je konsistenca blata iz ileostome?", "tekoče ali kašasto", "Ileostoma je na tankem črevesu, preden debelo črevo blatu odvzame vodo."),
    K(ZA, 1, "S katerimi ukrepi razbremenimo ogrožene dele telesa (dva)?", "dva od: obračanje na 2 uri (pri ogroženih na 1 uro), antidekubitusna blazina, pripomočki za razbremenitev (blazine različnih velikosti)", ""),
    K(ZA, 1, "Na katere spremembe smo pozorni pri higieni las in lasišča (tri)?", "tri od: pretirano izpadanje las, srbeče lasišče, lišaji ali rane, prhljaj, uši, mastni lasje", ""),
    K(PP, 1, "V kateri položaj namestimo poškodovanca v kardiogenem šoku?", "v polsedeči položaj z nogami, spuščenimi navzdol",
      "Pri kardiogenem šoku srce ne zmore prečrpati krvi; dvignjene noge bi ga še dodatno obremenile, polsedeči položaj pa olajša dihanje."),
    K(ZO, 1, "V katerih primerih mora nosečnica prekiniti telesno vadbo (tri)?", "tri od: močne bolečine v trebuhu, hrbtenici ali medenici, bolečine v mečih, krvavitev iz nožnice, oteženo dihanje, omotica, slabost, močan glavobol", ""),
    K(POS, 1, "Predpisanih je 10 mg, 1-mililitrska ampula vsebuje 50 mg. Koliko ml pripravimo?", "0,2 ml", [(None, "50 mg je v 1 ml."), (None, "10 mg : 50 mg/ml = 0,2 ml.")]),
]

POLA2 = [
    S("Zlom kolka in zastojna pljučnica", [STA, ZA], "Starejši pacient si je zlomil kolk in je zaradi negibljivosti ogrožen za zastojno pljučnico. Na trtici se je pojavila rdečina, ki na pritisk ne izgine.", [
        P(1, "Katero stopnjo razjede zaradi pritiska ima pacient?", "prvo stopnjo", "Prva stopnja je rdečina na nepoškodovani koži, ki na pritisk ne zbledi."),
        P(2, "Opišite intervencije za preprečevanje zastojne pljučnice (štiri).", "štiri od: dihalne vaje, aktivno in pasivno razgibavanje, redno spreminjanje položaja, dovolj tekočine, primerna mikroklima (vlažnost 40–60 %, 20–22 °C), merjenje vitalnih funkcij, vibromasaža, inhalacije, pomoč pri izkašljevanju",
          "Za štiri 2 točki, za tri 1 točka. Ležeč pacient diha plitvo, sluz zastaja v spodnjih delih pljuč in se okuži."),
        P(1, "Naštejte izpostavljena mesta za razjedo v polsedečem položaju (tri).", "tri od: zatilje, lopatici, trtica, sednici, konice prstov (pritisk odeje), peti",
          "V polsedečem položaju telo drsi navzdol, zato sta trtica in sednici še posebno obremenjeni."),
    ]),
    S("Higiena ustne votline", [ZA], "Pri pacientu ste opazili pomanjkljivo higieno ustne votline.", [
        P(2, "Zakaj izvajamo higieno ustne votline (pet)?", "pet od: ohranjamo zdrave zobe in dlesni, čisto in vlažno sluznico, odstranjujemo ostanke hrane in obloge, osvežimo usta, dobro počutje, preprečujemo vnetja, pljučnico, zobno gnilobo, zobne obloge in obloge na sluznici, slab zadah, omogočamo nemoteno prehranjevanje",
          "Za pet 2 točki, za štiri ali tri 1 točka. Bakterije iz ust lahko pri ležečem pacientu zaidejo v pljuča."),
        P(2, "V katerih primerih higieno ustne votline izvajamo pogosteje (pet)?", "pet od: povišana temperatura, nezavest, pomanjkanje sline, spremembe v ustih, motnje požiranja, dihanje skozi usta, dehidracija, bruhanje, hranjenje po sondi ali parenteralno, posegi v ustih, nekatera zdravila (citostatiki, antibiotiki, imunosupresivi), obsevanje glave in vratu, traheostoma ali intubacija, umirajoči",
          "Za pet 2 točki, za štiri ali tri 1 točka."),
    ]),
    S("Nezavest", [PP], "Pri oceni stanja ste ugotovili, da je pacient v nezavesti.", [
        P(1, "Zakaj je nezavestni pacient življenjsko ogrožen?", "zaradi zadušitve oziroma zapore dihalne poti ali aspiracije izbruhane vsebine ali krvi v pljuča",
          "Mišice so ohlapne, jezik zdrsne nazaj in zapre žrelo, zaščitni refleksi (kašelj, požiranje) pa ne delujejo."),
        P(1, "Kako se zenici odzivata na svetlobo pri globoki nezavesti?", "zenici se ne odzivata na svetlobo", ""),
        P(2, "Kako ukrepamo pri nezavestnem pacientu (pet)?", "pet od: poskrbimo za varnost, ocenimo odzivnost, sprostimo dihalno pot in preverimo dihanje in obtok, nezavestnega, ki diha, namestimo v stabilni bočni položaj, pokličemo 112, do prihoda ekipe ga nadzorujemo in merimo vitalne funkcije, poskrbimo za prevoz, ob zastoju začnemo TPO",
          "Za pet 2 točki, za štiri ali tri 1 točka. Med rešitvami morata biti stabilni bočni položaj in klic na 112, sicer 0 točk."),
    ]),
    S("Drenaža rane", [KIR], "Pacient je bil operiran in ima drenažo rane.", [
        P(1, "Kakšen je namen drenaže rane?", "odvajanje krvi, gnoja, druge tekočine ali zraka po cevki, kar omogoča boljše celjenje in preprečuje okužbo", ""),
        P(2, "Kaj opazujemo pri drenaži (štiri)?", "štiri od: količino in videz izločka, prehodnost cevke, vstopno mesto in kožo okoli cevke, prepojenost obveze, bilanco tekočin, vitalne funkcije in bolečino, splošno počutje, morebitne zaplete",
          "Za štiri 2 točki, za tri 1 točka. Nenadno povečanje svetlo rdečega izločka pomeni krvavitev."),
        P(1, "Kateri so možni zapleti drenaže (tri)?", "tri od: okužba, krvavitev, zamašitev cevke, izpad cevke, vraščanje cevke v tkivo", ""),
    ]),
    S("Apendicitis", [KIR], "Pacient je sprejet v bolnišnico zaradi vnetja slepiča.", [
        P(1, "Naštejte značilne znake apendicitisa (tri).", "tri od: bolečina (najprej okoli popka ali pod žličko, nato v spodnjem desnem delu trebuha), slabost, bruhanje, povišana temperatura (rektalna za 1 °C višja od aksilarne)", ""),
        P(1, "Kateri je nevaren zaplet apendicitisa?", "predrtje (perforacija), peritonitis ali absces", "Ob predrtju se gnoj razlije po trebušni votlini in povzroči vnetje potrebušnice."),
        P(2, "Opišite intervencije po operaciji slepiča (štiri).", "štiri od: opazovanje počutja in vitalnih funkcij, oskrba rane in drenaže, zdravila po naročilu, dovolj tekočine, lahka hrana, zgodnje vstajanje, nadzor izločanja in odvajanja, črevesna cevka ali klizma po naročilu, dokumentiranje",
          "Za štiri 2 točki, za tri 1 točka. Zgodnje vstajanje spodbuja peristaltiko in preprečuje trombozo."),
    ]),
    S("Alkoholni delirij", [DUS], "Pri pacientu se je zaradi odtegnitvenega stanja razvil alkoholni delirij.", [
        P(2, "Naštejte znake delirija (pet).", "pet od: motnje orientacije, slušne in vidne halucinacije, preganjalne blodnje, motnje pozornosti in spomina, nespečnost ali obrnjen ritem spanja, tremor, nemir, agresivnost, bledica ali rdečica, znojenje, tahikardija, hipertenzija, bruhanje, hipertermija, inkontinenca",
          "Za pet 2 točki, za štiri ali tri 1 točka."),
        P(2, "Opišite intervencije pri prehranjevanju in pitju (štiri).", "štiri od: opazovanje navad in motenj pri hranjenju, dovolj tekočine, bilanca tekočin, kalorično in beljakovinsko bogata prehrana z upoštevanjem diete, nadzor telesne mase, zdravila po naročilu, dokumentiranje",
          "Za štiri 2 točki, za tri 1 točka. Zaradi znojenja, vročine in nemira pacient hitro izgubi veliko tekočine."),
    ]),
    S("Materino mleko in dojenje", [ZO], "Mati doji. Ker ima preveč mleka, si ga iztiska z električno črpalko.", [
        P(1, "Kako lahko hranimo materino mleko?", "v hladilniku (do 4 °C, do 48 ur) ali globoko zamrznjeno (do 3 mesece)", ""),
        P(2, "Opišite prednosti dojenja za mater (štiri).", "štiri od: maternica se hitreje krči (oksitocin), manjša poporodna krvavitev, lažja izguba odvečne telesne mase, enostavno in najcenejše hranjenje, boljša samopodoba in zadovoljstvo, polno dojenje zavira ovulacijo, manjše tveganje za raka dojke in jajčnikov",
          "Za štiri 2 točki, za tri 1 točka."),
    ]),
    S("Psihični hospitalizem", [ZO], "Triletni otrok ima po sprejemu v bolnišnico znake psihičnega hospitalizma.", [
        P(1, "Kaj je psihični hospitalizem?", "duševna in čustvena prizadetost otroka zaradi hospitalizacije, ki se kaže v spremenjenem vedenju", ""),
        P(2, "Naštejte znake psihičnega hospitalizma (pet).", "pet od: nemir, protestiranje, ne je, ne spi, joka, negativen odnos do osebja, ponovno močenje postelje, grizenje nohtov, žalost in brezvoljnost, nima želja, nezaupljivost, zapiranje vase",
          "Za pet 2 točki, za štiri ali tri 1 točka. Ponovno močenje postelje je primer regresije, vrnitve na zgodnejšo razvojno stopnjo."),
    ]),
]
