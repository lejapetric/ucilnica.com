# Zdravstvena nega, poklicna matura, spomladanski rok 2026 (P261-S301-1-1). Naloge RIC, rešitve po navodilih za
# ocenjevanje P261-S301-1-2; razlage so naše. Slika pri 29. nalogi je opisana z besedilom.
LETO, ROK = 2026, "spomladanski"
DATUM = "torek, 9. junij 2026"
MINUT = 110
TOCKE = (35, 35)
RIC = {
    "pola": "https://www.ric.si/mma/P261-S301-1-1.pdf/2026100609050023/?m=1791270300",
    "ocenjevanje": "https://www.ric.si/mma/P261-S301-1-2.pdf/2026100609050022/?m=1791270300",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

DEL1 = [
    M(INT, "Katere aktivnosti zdravstvene nege izvajamo pri pacientu z arterijsko hipotenzijo?", [
        "Redno merimo krvni tlak, svetujemo opustitev razvad, prehrano z manj soli in maščob, redno telesno dejavnost, izogibanje stresu ter aplikacijo antihipertenzivov.",
        "Redno merimo krvni tlak, svetujemo izogibanje stresu, omejitev tekočin, prehrano z veliko vlaknin in ogljikovih hidratov ter hitro vstajanje s postelje.",
        "Redno merimo krvni tlak, svetujemo prehrano z manj ogljikovimi hidrati in zadostno hidracijo ter povijanje nog s kompresijskim povojem po naročilu zdravnika.",
        "Redno merimo krvni tlak, svetujemo prehrano z veliko beljakovin in ogljikovih hidratov, omejitev tekočine ter izogibanje vsakršni telesni dejavnosti."], "C",
      "Pri nizkem tlaku pomagata dovolj tekočine in kompresija nog (manj krvi zastaja v venah). A opisuje hipertenzijo, omejitev tekočin in hitro vstajanje tlak še znižata."),
    M(ZA, "Znak česa je povečan rezidualni volumen pri pacientu, ki se hrani enteralno?", ["Pozitivne tekočinske bilance.", "Upočasnjenega praznjenja želodca.", "Aspiracije želodčne vsebine.", "Znižanega abdominalnega pritiska."], "B",
      "Rezidualni volumen je hrana, ki ostane v želodcu pred naslednjim obrokom; če je velik, se želodec prazni prepočasi (in grozi aspiracija)."),
    M(ZA, "Kateri deli telesa, ki jih uvrščamo med gibalne (vmesne) dele, pacientu omogočajo gibanje?", ["Vrat, ramena, pas in kolki.", "Glava, prsni koš, pas in noge.", "Roke, prsni koš, kolki in medenica.", "Glava, ramena, roke in medenica."], "A",
      "V kinestetiki telo delimo na mase (glava, prsni koš, medenica, roke, noge) in vmesne prostore (vrat, ramena, pas, kolki), ki omogočajo gibanje med masami."),
    M(ZA, "Kaj je značilno za nočno apnejo?", ["Med počitkom ima mravljinčenje ali trganje v nogah.", "Čez dan zaspi za kratek čas ob neobičajnem času.", "Težko zaspi in se ponoči pogosto prebuja.", "Med spanjem večkrat za kratek čas preneha dihati."], "D",
      "A je sindrom nemirnih nog, B narkolepsija, C nespečnost."),
    M(POS, "Pri pacientu je naročen odvzem likvorja. S katero punkcijo se pridobi vzorec?", ["Z abdominalno punkcijo.", "Z lumbalno punkcijo.", "S punkcijo vene.", "S torakalno punkcijo."], "B",
      "Likvor (možganska tekočina) odvzamemo z vbodom med ledvenimi vretenci."),
    M(PP, "Delavec se je poškodoval pri vzdrževanju električnega daljnovoda. Kako boste ukrepali?", [
        "Sami izključimo daljnovod, ocenimo stanje, pokličemo 112, izvajamo prvo pomoč.",
        "Ocenimo stanje in takoj nudimo prvo pomoč, pokličemo 112, nato izključimo vod in zavarujemo kraj.",
        "Zavarujemo kraj, usposobljen električar izključi vod, ocenimo stanje, pokličemo 112 in izvajamo prvo pomoč.",
        "Ocenimo stanje, začnemo oživljanje, pokličemo 112, prisotni naj odidejo, nato izključimo daljnovod."], "C",
      "Najprej lastna varnost: visoke napetosti ne sme izklapljati laik, kraja se ne približamo, dokler vod ni izključen."),
    M(INT, "Kateri obrok je primeren za pacienta z arterijsko hipertenzijo?", ["Zelenjavna juha, široki rezanci, piščančje prsi v naravni omaki.", "Ocvrt sir s tatarsko omako, pečen krompir, mešana solata.",
                                                                            "Pasulj s suhim svinjskim mesom, prekmurska gibanica.", "Krompirjevi svaljki v smetanovi omaki s štirimi siri."], "A",
      "Pri hipertenziji omejimo sol in nasičene maščobe; suho meso, siri, ocvrta hrana in smetana jih vsebujejo veliko."),
    M(STA, "Katera živila so najbolj priporočljiva za preprečevanje in zdravljenje osteoporoze?", ["Testenine, riž, jabolko, piščančje meso, kakav.", "Krompir, kava, avokado, rdeče meso.",
                                                                                                 "Riž, gazirana pijača, banana, ajda.", "Mleko, sir, sardele, jajca, mandlji."], "D",
      "Za kosti potrebujemo kalcij in vitamin D (mlečni izdelki, sardele, jajca, mandlji); kava in gazirane pijače izgubo kalcija povečajo."),
    M(ZO, "Kaj je značilno za tonični vratni refleks?", ["Ob hitrem spustu razširi roke in jih sklene v objem.", "Ko drži glavo na eno stran, se roka in noga na tej strani iztegneta, na nasprotni skrčita.",
                                                       "Ko se s stopali dotakne podlage, naredi korak naprej.", "Čvrsto prime predmet, ki mu ga potisnemo v dlan."], "B",
      "A je Morov refleks, C refleks hoje, D prijemalni refleks."),
    M(ZO, "Kateri obrok je primeren za predšolskega otroka z obstipacijo?", ["Zelenjavna juha s polnozrnatim kruhom, kompot iz suhih sliv.", "Prežganka, palačinke s čokoladnim namazom.",
                                                                          "Dunajski zrezek, pečen krompir, jabolčna čežana.", "Korenčkova juha z rižem, zmečkane banane."], "A",
      "Pri zaprtju pomagajo vlaknine (polnozrnato, zelenjava) in suhe slive; riž, korenje in banane zapirajo."),
    M(KIR, "Za katero infekcijsko bolezen je značilna fotofobija?", ["Za lajmsko boreliozo.", "Za hepatitis B.", "Za gnojni meningitis.", "Za vnetje nebnic."], "C",
      "Pri meningitisu so draženje mehkih možganskih ovojnic, glavobol, otrdel tilnik in preobčutljivost za svetlobo (fotofobija)."),
    M(STA, "Katere spremembe prebavil se značilno pojavijo pri starostniku?", [
        "Poveča se delovanje jeter, okus je manj intenziven, stanjša se ustna sluznica.", "Upade delovanje jeter, poveča se izločanje prebavnih sokov, odebeli se ustna sluznica.",
        "Povečata se izločanje sline in število okušalnih čutnic, upočasnita se peristaltika in izločanje sokov.", "Zmanjšata se izločanje sline in število okušalnih čutnic, upočasnita se peristaltika in izločanje sokov."], "D",
      "S starostjo vse te funkcije upadajo: manj sline, slabši okus, počasnejša prebava."),
    K(ZA, 2, "DA ali NE? (1) Pacient, ki je tešč, ne sme ničesar zaužiti 24 ur. (2) Jejunostoma je kirurško narejena odprtina v zgornjem delu debelega črevesa. "
             "(3) Karenca hrane in pijače lahko traja več dni. (4) Pozitivna bilanca tekočin je takrat, ko pacient izloči več tekočine, kot je je zaužil.",
      "NE, NE, DA, NE",
      "Tešč pomeni običajno 6 do 8 ur brez hrane; jejunum je del tankega črevesa; pri pozitivni bilanci pacient prejme več, kot izloči. Za štiri pravilne 2 točki, za dve ali tri 1 točka."),
    K(ZA, 2, "DA ali NE? (1) Navzea je refleksna izpraznitev želodčne vsebine skozi usta. (2) Pozni zaplet pri kolostomi je lahko tudi prolaps črevesa. (3) Hematemesis je bruhanje krvi. "
             "(4) Meteorizem je indikacija za uvajanje črevesne cevke.",
      "NE, DA, DA, DA", "Navzea je slabost (občutek siljenja na bruhanje), bruhanje je emesis. Meteorizem (napenjanje) olajšamo s črevesno cevko."),
    K(ZA, 1, "Povežite (1 dispneja, 2 hipoventilacija, 3 Kussmaulovo dihanje, 4 Cheyne-Stokesovo dihanje): plitvo in počasno dihanje; naporno, težko dihanje; "
             "nepravilen ritem z obdobji apneje in hiperventilacije; nenormalno globoko, enakomerno in hitro dihanje.", "2, 1, 4, 3",
      "Kussmaulovo dihanje je značilno za ketoacidozo, Cheyne-Stokesovo za hudo prizadetost dihalnega centra."),
    K(ZA, 1, "Povežite (1 rektalno, 2 timpanično, 3 aksilarno, 4 oralno merjenje): merjenje v ustih; pod pazduho; v debelem črevesu; v ušesu.", "4, 3, 1, 2", ""),
    K(ZA, 1, "Povežite (1 nikturija, 2 enuresis nocturna, 3 retenca urina, 4 rezidualni volumen): zastoj urina v mehurju; ostanek urina po spontani mikciji; nezavedno močenje postelje v spanju; "
             "izločanje večjih količin urina ponoči.", "3, 4, 2, 1", ""),
    K(ZA, 1, "Povežite preventivni ukrep z zapletom, ki ga preprečuje (1 razjeda zaradi pritiska, 2 venska tromboza, 3 zastojna pljučnica, 4 otrdelost sklepov): "
             "fiziološka lega in gibanje v postelji; antikoagulantna terapija in vaje za noge; skrb za mikroklimo, spreminjanje položaja in gibanje; antidekubitusna blazina in ustrezna prehranjenost.",
      "4, 2, 3, 1", "Gibanje in fiziološka lega ohranjata gibljivost sklepov, mikroklima in spreminjanje lege prezračujeta pljuča."),
    K(INT, 1, "Povežite (1 hematotoraks, 2 pnevmoragija, 3 hemohezija, 4 melena): krvavitev v plevralni prostor; krvavitev iz spodnjega dela prebavil; krvavitev iz pljuč; krvavitev iz zgornjega dela črevesja.",
      "1, 3, 2, 4", "Melena je črno, katranasto blato pri krvavitvi iz zgornjih prebavil; hemohezija je sveža kri v blatu."),
    K(INT, 1, "Povežite (1 karcinom, 2 sarkom, 3 limfom, 4 levkemija): maligni tumor mezgovničnega tkiva; maligni tumor epitelnega izvora; maligna sprememba belih krvničk; maligni tumor vezivnega tkiva.",
      "3, 1, 4, 2", ""),
    K(INT, 1, "Povežite (1 hiperglikemija, 2 hemofilija, 3 hipoglikemija, 4 prirojena srčna bolezen): pogoste krvavitve, hematomi, otekline sklepov; cianoza, dispneja, izstopanje vratnih ven, edemi, betičasti prsti; "
              "žeja, suha koža, poliurija, zadah po acetonu; lakota, tresenje, bledica, znojenje, tahikardija.", "2, 4, 1, 3", ""),
    K(KIR, 1, "Povežite (1 dehiscenca rane, 2 primarno celjenje, 3 drenaža rane, 4 terciarno celjenje): odprtje rane zaradi popuščanja šiva; rana zaradi izločka in možnosti okužbe ni takoj zašita; "
              "odvajanje izločka po cevki; rana, pri kateri se robovi približajo v prvih urah.", "1, 4, 3, 2", ""),
    K(POS, 1, "Razvrstite korake odvzema urina za mikrobiološko preiskavo (1–6): pacient prvi curek izloči v stranišče; očisti spolovilo s sterilnimi tamponi z antiseptikom; "
              "izročimo mu označen sterilen lonček in razložimo postopek; umije spolovilo in roke; zapre lonček, ga odloži in si umije roke; prestreže srednji curek v lonček.",
      "4, 3, 1, 2, 6, 5", "Vrstni red: lonček in razlaga, umivanje, antiseptično čiščenje, prvi curek v stranišče, srednji curek v lonček, zapiranje in umivanje rok."),
    K(PP, 1, "Razvrstite poškodovance po vrstnem redu nudenja prve pomoči (1 najprej): huda poškodba glave; izpah palca na roki; zaprt zlom golenice.", "1, 3, 2",
      "Najprej življenjsko ogrožajoče stanje, nato večja poškodba (zlom), nazadnje lažja."),
    K(VAR, 2, "Naštejte štiri odpadke, ki jih razvrščamo med nenevarne neinfektivne odpadke iz zdravstva.",
      "štiri od: material in pripomočki za enkratno uporabo, pripomočki za inkontinenco, tamponi in zloženci, obvezilni material, ki ni močno prepojen s krvjo ali gnojem, uporabljena osebna varovalna oprema, "
      "izpraznjeni infuzijski sistemi brez igel, izpraznjene urinske vrečke, drenažne cevke, cevke za aspiracijo",
      "Za štiri 2 točki, za tri 1 točka."),
    K(PP, 1, "Razložite namen imobilizacije poškodovanega uda.", "dve od: preprečimo premikanje uda, zmanjšamo bolečino, zmanjšamo možnost dodatnih poškodb in zapletov (okužba, šok)", ""),
    K(INT, 2, "Naštejte pet vzrokov za nastanek bronhitisa.",
      "pet od: genetski dejavniki, alergeni, dražilne snovi v industriji, cigaretni dim, prah, vlaga, škodljive snovi v zraku (plini, smog), okužbe, nekatera zdravila", "Za pet 2 točki, za tri ali štiri 1 točka."),
    K(ZO, 1, "Kateri hormon je odgovoren za iztis mleka iz dojke doječe matere?", "oksitocin", "Prolaktin spodbuja nastajanje mleka, oksitocin njegovo iztekanje (refleks izliva)."),
    K(ZA, 2, "Na sliki (opis) so s puščicami označena štiri mesta za merjenje pulza: senca, zapestje na palčni strani, dimlje in podkolenska jama. Zapišite strokovna poimenovanja.",
      "arteria temporalis, arteria radialis, arteria femoralis, arteria poplitea", "Za štiri pravilne 2 točki, za dve ali tri 1 točka."),
    K(POS, 1, "Pacient ima predpisanih 2000 enot zdravila, v 5-ml viali je 10 000 enot. Koliko ml pripravite v brizgalko?", "1 ml",
      [(None, "koncentracija: 10 000 E : 5 ml = 2000 E/ml; 2000 E : 2000 E/ml = 1 ml")]),
]

DEL2 = [
    S("Febrilen pacient", [ZA], "Pri merjenju telesne temperature je bilo ugotovljeno, da je pacient febrilen.", [
        P(1, "Kaj pomeni izraz febrilen?", "Pacient ima povišano telesno temperaturo (vročino, hipertermijo).", ""),
        P(2, "Naštejte pet znakov pri febrilnem pacientu.",
          "pet od: izmerjena povišana temperatura, znojenje, rdeča in topla koža, svetleč lesk oči, slabo počutje, glavobol, bolečine v mišicah, moti ga svetloba, suha usta, slab apetit, žeja, "
          "pospešen utrip in dihanje, vročinski krči, blodnje, mrzlica", "Za pet 2 točki, za tri ali štiri 1 točka."),
        P(1, "Kako se imenujejo zdravila proti vročini?", "antipiretiki", ""),
    ]),
    S("Stomatitis pri citostatski terapiji", [INT], "Pacient, ki se zdravi s citostatiki, ima stomatitis prve stopnje.", [
        P(1, "Kaj je stomatitis?", "vnetje ustne sluznice", ""),
        P(1, "Opišite stomatitis prve stopnje (tri značilnosti).", "tri od: rahla rdečina in oteklina ustne sluznice, rahla pekoča bolečina, občutek neugodja", ""),
        P(2, "Naštejte pet aktivnosti zdravstvene nege pri stomatitisu prve stopnje.",
          "pet od: intenzivna nega ust po vsakem obroku, mehka zobna ščetka in otroška zobna pasta, izpiranje z nesladkanim kamiličnim ali žajbljevim čajem, antiseptične tablete, zaščita ustnic (vazelin), "
          "mehka, nedražeča hrana, zadostna hidracija, zdravila po naročilu, previdna nitka, redni pregledi ust, dokumentiranje", ""),
    ]),
    S("Nezavesten poškodovanec", [PP], "Pri poškodovancu je bila ugotovljena nezavest.", [
        P(1, "Razložite stanje nezavesti.", "Huda motnja zavesti s popolno odsotnostjo zavedanja sebe in okolice tudi ob močnih dražljajih; pacient diha, pulz je prisoten.", ""),
        P(1, "S katerima lestvicama ocenjujemo stanje zavesti?", "Glasgowska lestvica (GCS) in lestvica AVPU", ""),
        P(1, "Zakaj je nezavesten pacient življenjsko ogrožen?", "Zaradi zapore dihalne poti (zapadel jezik) ali zadušitve z aspiracijo izbruhane vsebine ali krvi.", ""),
        P(2, "Opišite nameščanje v stabilni bočni položaj (pet korakov).",
          "Poskrbimo za varnost in ocenimo stanje (DRABC); pokleknemo, odstranimo očala in predmete iz žepov; bližnjo roko upognemo v komolcu pravokotno na telo z dlanjo navzgor; "
          "drugo roko položimo čez prsni koš s hrbtiščem dlani ob lice; oddaljeno nogo pokrčimo v kolenu; primemo pod kolenom in lopatico ter obrnemo na bok; zgornjo nogo namestimo s kolkom in kolenom pod pravim kotom; "
          "glavo nagnemo nazaj z roko pod licem; pokličemo 112 in preverjamo vitalne funkcije.", "Za 2 točki mora biti razviden način nameščanja."),
    ]),
    S("Premestitev pred artroskopijo", [KIR], "Pacient bo premeščen na ortopedski oddelek zaradi načrtovane artroskopije.", [
        P(2, "Naštejte pet aktivnosti zdravstvene nege ob premestitvi.",
          "pet od: preverimo identiteto in podatke o premestitvi, obvestimo pacienta in svojce, preverimo prosto posteljo na drugem oddelku, uredimo pacienta, pacient vzame osebne stvari, "
          "izročimo vrednostne predmete s podpisom, uredimo dokumentacijo, naročimo prevoz in spremstvo, izročimo dokumentacijo, preusmerimo hrano, poskrbimo za čiščenje posteljne enote", ""),
        P(1, "Kaj je artroskopija?", "endoskopska preiskava sklepa, za pregled in zdravljenje", ""),
        P(1, "Naštejte tri možne zaplete endoskopskih preiskav.", "tri od: krvavitev, perforacija ali poškodba, okužba, bolečina", ""),
        P(1, "Kaj je področna anestezija?", "Pacient je pri zavesti, anesteziran je le del telesa: anestetik vbrizgajo ob večje živce ali živčne pleteže operativnega področja.", ""),
    ]),
    S("Alopecija pri radioterapiji", [INT], "Pacientka z možganskim tumorjem se zdravi z radioterapijo, pojavila se je alopecija.", [
        P(1, "Kaj je alopecija?", "izpadanje las in dlak", ""),
        P(2, "Naštejte štiri spremembe na koži pri radioterapiji.",
          "štiri od: rdečina (eritem), pekoča bolečina, suho ali mokro luščenje, nekrotični ulkus, fibroza, atrofija (tanjša koža), hiperpigmentacija, izpadanje dlak na mestu obsevanja, občutljivost kože", ""),
        P(2, "Naštejte pet aktivnosti nege lasišča pri alopeciji.",
          "pet od: brez močnih kemikalij, brez sušilnika in sponk, nežno česanje, blagi šamponi, redkejše umivanje, kratki lasje, pokrivalo ali lasulja, zaščita pred soncem, opazovanje kože, psihična opora, dokumentiranje", ""),
    ]),
    S("Preeklampsija", [ZO], "Pri nosečnici je bila v 32. tednu ugotovljena preeklampsija.", [
        P(2, "Naštejte pet dejavnikov tveganja.",
          "pet od: starost nad 35 ali pod 18 let, prva nosečnost, večplodna nosečnost, preeklampsija v prejšnji nosečnosti, sladkorna bolezen, hipertenzija, bolezni ledvic, avtoimune bolezni, prekomerna telesna masa", ""),
        P(2, "Naštejte pet znakov preeklampsije.",
          "pet od: hipertenzija, proteinurija, edemi, glavobol, slabost, bruhanje, bolečine v trebuhu ali hrbtu, hiter porast teže, motnje vida, dispneja, hiperrefleksija, tesnoba",
          "Klasična trojica je hipertenzija, proteinurija in edemi."),
        P(1, "Naštejte možne zaplete (dva ali tri).", "dva od: zastoj plodove rasti, prezgodnja ločitev posteljice, prezgodnji porod, smrt matere ali ploda, eklampsija", ""),
    ]),
    S("Zlatenica novorojenčka", [ZO], "Pri novorojenčku se je pojavila zlatenica.", [
        P(1, "Opredelite patološko zlatenico.", "Povečana koncentracija bilirubina, ki se pojavi v prvih 24 urah in traja več kot teden pri donošenčku oziroma več kot dva tedna pri nedonošenčku.",
          "Zaradi neskladja s katalogom so pri tej nalogi vsi kandidati dobili 3 točke."),
        P(1, "Opišite fototerapijo s posteljico Bilibed (dva koraka).", "dva od: otrok je samo v plenici, oblečen v posebno obleko za Bilibed, položen neposredno na vir modre svetlobe, leži na poliuretanski foliji", ""),
        P(1, "Katera je prednost posteljice Bilibed?", "Otroku ni treba pokrivati oči oziroma je ves čas pri materi.", ""),
    ]),
    S("Sideropenična anemija", [ZO], "Pri petletnem otroku je zdravnik diagnosticiral sideropenično anemijo.", [
        P(1, "Kaj je sideropenična anemija?", "slabokrvnost zaradi pomanjkanja železa", ""),
        P(2, "Naštejte pet znakov.",
          "pet od: bledica kože, ustnic, nohtov in veznic, utrujenost, zadihanost ob naporu, razdražljivost, slab apetit, zaostanek v rasti, povečana vranica, šum na srcu, ragade ustnih kotov, krhki lasje in nohti, "
          "gladek boleč jezik, vrtoglavica, glavobol, razbijanje srca", ""),
        P(1, "Napišite posebnosti pri dajanju železovih preparatov (eno ali dve).",
          "ena od: običajno zjutraj na tešče, skupaj z vitaminom C (sveže stisnjen sok), ne z mlekom, blato se lahko obarva črno (obstipacija), otrok naj zdravila ne zadržuje v ustih",
          "Vitamin C izboljša, mleko (kalcij) zmanjša vsrkavanje železa."),
    ]),
]
