# Zdravstvena nega, poklicna matura, zimski rok 2015 (P153-S301-1-1 in 1-2, 3. februar 2016). Naloge RIC, rešitve po
# navodilih za ocenjevanje P153-S301-1-3; razlage so naše. Do leta 2019 je izpit imel dve izpitni poli.
LETO, ROK = 2015, "zimski"
DATUM = "sreda, 3. februar 2016"
MINUT = (40, 60)
TOCKE = (30, 30)
RIC = {
    "pola1": "https://www.ric.si/mma/p153-s301-1-1/2016041509523726/?m=1460706716",
    "pola2": "https://www.ric.si/mma/p153-s301-1-2/2016041509523885/?m=1460706717",
    "ocenjevanje": "https://www.ric.si/mma/p153-s301-1-3/2016041509523931/?m=1460706718",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

POLA1 = [
    M(ZA, "Kaj je evpneja?", ["Enakomerno, mirno dihanje s frekvenco 14–18 vdihov na minuto.", "Neenakomerno, počasno dihanje pod 12 vdihov na minuto.", "Nenormalno hitro dihanje nad 20 vdihov na minuto.", "Prenehanje dihanja."], "A",
      "B je bradipneja, C tahipneja, D apneja."),
    M(POS, "Kolikšno koncentracijo kisika dosežemo z masko z rezervoarjem in nepovratnimi ventili?", ["28 %.", "35 %.", "60 %.", "95 %."], "D",
      "Ventili preprečijo, da bi pacient vdihoval zrak iz okolice, zato vdihuje skoraj čisti kisik iz rezervoarja."),
    M(ZA, "Normalne primesi v urinu so", ["glukoza, beljakovine, eritrociti in soli.", "bakterije, beljakovine, gnoj in sluz.", "glukoza, eritrociti, sluz in barvila.", "hormoni, sluz, epitelne celice in soli."], "D",
      "Glukoza, beljakovine, kri, bakterije in gnoj v urinu kažejo na bolezen."),
    M(ZA, "Zaradi dolgotrajne negibljivosti sklepa lahko nastane", ["dehiscenca sklepa.", "kompresija sklepa.", "kontraktura sklepa.", "korekcija sklepa."], "C", "Mišice in tetive okoli negibljivega sklepa se skrajšajo."),
    M(VAR, "Posteljno posodo ste vstavili v termodezinfektor. Katera postopka sta bila izvedena?", ["Čiščenje in dezinfekcija.", "Čiščenje in dezinsekcija.", "Čiščenje in deratizacija.", "Čiščenje in sterilizacija."], "A",
      "Naprava posodo opere in z vročo vodo razkuži, ne pa sterilizira. Dezinsekcija je uničevanje žuželk, deratizacija glodalcev."),
    M(KIR, "Kaj je premedikacija?", ["Zdravila proti bolečinam po operaciji.", "Uspavala in pomirjevala po operaciji.", "Uspavala in pomirjevala pred operacijo.", "Protivnetna zdravila pred operacijo."], "C", "Pre- pomeni pred."),
    M(PP, "Poškodovanec močno krvavi iz arterije na nadlakti, je pri zavesti in ima znake šoka. V kateri položaj ga namestimo?", ["Sedeči.", "Stabilni bočni.", "Na hrbet z rahlo podloženo glavo.", "Na hrbet z dvignjenim vznožjem."], "D",
      "Pri šoku zaradi izgube krvi dvignemo noge, da več krvi priteče v srce in možgane."),
    M(KIR, "Katere intervencije preprečujejo trombozo in trombembolijo?", ["Čim daljše ležanje, previdnost pri gibanju, kalorična hrana.", "Zgodnje vstajanje, razgibavanje v postelji in kompresija ven pri vstajanju.",
                                                                     "Ležanje z dvignjenimi povitimi nogami, razgibavanje.", "Zgodnje vstajanje, povijanje ni potrebno."], "B",
      "Gibanje mišic goleni poganja vensko kri; kompresija preprečuje zastoj krvi v venah."),
    M(VAR, "Transmisivno se prenaša okužba", ["prek kože, sluznice ali ran.", "z okuženo hrano, predmeti ali umazanimi rokami.", "s kašljem, kihanjem ali prašnimi delci.", "z ugrizi ali piki žuželk."], "D", "Transmisivni prenos poteka z vektorji: ugrizi ali piki žuželk in klopov."),
    M(ZO, "Katere so značilnosti nedonošenčka, rojenega v 26. tednu?", ["Oslabljen sesalni refleks, nima težav z dihanjem.", "Nima težav s termoregulacijo, pojavijo se apneje.",
                                                                       "Ima težave s termoregulacijo in malo podkožnega maščevja.", "Moda so spuščena, iskalni refleks je razvit."], "C",
      "Brez maščevja hitro izgublja toploto, zato je v inkubatorju. Ima tudi težave z dihanjem."),
    M(ZO, "Katera živila izberemo za triletnega otroka s sideropenično anemijo?", ["Pšenični zdrob, kravje mleko, jabolko.", "Rdeče meso, suhe slive in špinača.", "Piščanec, krompir, pomarančni sok.", "Oluščen riž, jogurt, beljak."], "B",
      "Rdeče meso je najboljši vir železa. Kravje mleko vsrkavanje železa zavira."),
    M(ZO, "Kaj je oligomenoreja?", ["Cikel daljši od 35 dni.", "Cikel krajši od 21 dni.", "Močna menstruacija, ki traja več kot sedem dni.", "Menstruacija, krajša od dveh dni."], "A", "B je polimenoreja, C menoragija."),
    K(ZA, 1, "Povežite (1 140/min, 2 95/55 mm Hg, 3 26 vdihov/min, 4 16 vdihov/min): evpneja; tahikardija; tahipneja; hipotenzija.", "4, 1, 3, 2", ""),
    K(ZA, 1, "Povežite (1 hiperventilacija, 2 hipoventilacija, 3 dispneja, 4 ortopneja): hitro površinsko dihanje; oteženo dihanje leže; plitvo počasno dihanje; naporno težko dihanje.", "1, 4, 2, 3", ""),
    K(ZA, 1, "Povežite (1 vomitus, 2 tenezem, 3 meteorizem, 4 obstipacija): boleče siljenje na blato; oteženo neredno odvajanje; napihnjenost; refleksna izpraznitev želodca.", "2, 4, 3, 1", ""),
    K(POS, 1, "Povežite (1 elektrokardiografija, 2 elektronevrografija, 3 elektroencefalografija, 4 elektromiografija): dejavnost možganske skorje; srca; perifernih živcev; skeletnih mišic.", "3, 1, 2, 4", ""),
    K(INT, 1, "Povežite dieto (1 hipertenzija, 2 akutni gastritis, 3 žolčni kamni, 4 celiakija): brez pšenice; manj soli; brez jajčnega rumenjaka; brez svežega kruha.", "4, 1, 3, 2",
      "Svež kruh je težko prebavljiv in draži želodec."),
    K(VAR, 1, "Povežite (1 dezinfekcija, 2 sterilizacija, 3 izolacija, 4 imunizacija): osamitev pacienta; odpornost s cepljenjem; uniči do 99 % mikroorganizmov; uniči vse mikroorganizme.", "3, 4, 1, 2", ""),
    K(ZO, 1, "Povežite (1 temenice, 2 soor oris, 3 hiperbilirubinemija, 4 vakcinacija): nega lasišča; fototerapija; zaščita pred nalezljivimi boleznimi; prekuhavanje pripomočkov za hranjenje.", "1, 3, 4, 2", ""),
    K(ZO, 1, "Povežite (1 rinitis, 2 otitis media, 3 dehidracija, 4 bronhialna astma): gretje ušes; nadomeščanje tekočine; izogibanje alergenom; čiščenje nosu.", "2, 3, 4, 1", ""),
    K(PP, 1, "Razvrstite poškodovance (1 najprej): zlom goleni; izpah gležnja; nezavest.", "2, 3, 1", ""),
    K(POS, 1, "Predpisan je 35-odstotni kisik. Kateri pripomoček izberemo?", "masko Venturi z ustreznim nastavkom (ali dvorogi nosni kateter, enostavno masko, masko z rezervoarjem brez ventilov)",
      "Maska Venturi z barvnim nastavkom da natančno določeno koncentracijo (35 % pri pretoku 8 l/min)."),
    K(ZA, 1, "Kaj je bilanca tekočin?", "razmerje med vso zaužito in izločeno tekočino v določenem času (24 ur)", ""),
    K(ZA, 1, "Ob katerih spremembah pri stalnem urinskem katetru takoj obvestimo zdravnika (dve)?", "dve od: bolečina, povišana temperatura, krvav ali moten urin, urin ne odteka", ""),
    K(ZA, 1, "Pri prhanju je pacient bled, mlahav, diha pospešeno in plitvo. Kako ukrepamo?", "prekinemo prhanje (in pokličemo pomoč)", "Topla voda razširi žile, zato pade krvni tlak in pacient lahko omedli."),
    K(PP, 1, "Poškodovancu teče kri iz nosu. Kako ukrepamo?", "glavo nagnemo naprej, stisnemo nosnici (in na zatilje položimo hladen obkladek)", "Glave ne zvračamo nazaj, ker bi kri tekla v žrelo in želodec."),
    K(INT, 1, "Ustna sluznica pacienta na citostatikih je pordela, otekla, z globokimi krvavečimi razjedami na več kot 50 % površine; hranjenje per os ni mogoče. Katera stopnja stomatitisa je to?", "četrta stopnja", ""),
    K(VAR, 1, "Kakšen je namen ukrepov izolacije?", "preprečiti širjenje okužbe", ""),
    K(ZO, 1, "Naštejte tri primerne igrače za triletnega otroka.", "tri od: kocke, poganjalec ali kolo, družabne igre (spomin), slikanice s preprostimi zgodbami, glasbene igrače, barvice, plastelin, igrače za vlečenje, igrače za igro poklicev", ""),
    K(ZO, 1, "Katere pripomočke pri branju uporabljajo slabovidni otroci (dva)?", "dva od: povečan tisk, povečevalno steklo, prilagojen računalnik, Braillova pisava, korekcijska očala", ""),
]

POLA2 = [
    S("Stalni urinski kateter", [ZA], "Pacient ima vstavljen stalni urinski kateter.", [
        P(1, "Katera so kritična mesta za okužbo (dve)?", "dve od: vstop katetra v sečnico, stik katetra z urinsko vrečko, iztočni stišček vrečke", "Na teh mestih lahko bakterije vstopijo v sicer zaprt sistem."),
        P(1, "Kdaj praznimo urinsko vrečko?", "ko je napolnjena do 2/3 in vsaj vsakih 8 ur", ""),
        P(2, "Opišite pet intervencij pri pacientu s katetrom.", "pet od: opazovanje odtoka urina, opazovanje barve in videza, pogostejša anogenitalna nega, higiena rok, dovolj tekočine (2–3 l na dan), redno praznjenje vrečke, vrečka pod nivojem mehurja, vitalne funkcije",
          "Za pet 2 točki, za štiri ali tri 1 točka."),
    ]),
    S("Pomoč pri gibanju", [ZA, VAR], "Pacient potrebuje pomoč pri gibanju.", [
        P(2, "Naštejte šest pripomočkov za varno vstajanje, hojo in premikanje.", "šest od: držala na steni, sprehajalna palica, bergla, hodulja, deska za presedanje, drsna podloga, deska za prelaganje, pas z ročaji, vrtljivi krožnik, invalidski voziček, sobno dvigalo, kopalno dvigalo",
          "Za šest ali pet 2 točki."),
        P(2, "Opišite šest pravil za pravilno dvigovanje in premikanje pacienta.", "šest od: ugotovimo, kaj zmore sam, postelja na primerni višini, varno okolje brez ovir, uporaba pripomočkov, vzravnana hrbtenica in pokrčena kolena, zanesljiv prijem blizu telesa, stisnemo mišice medeničnega dna, razmaknjena stopala, nedrseči čevlji, udobna obleka, enakomerni gibi, v skupini izberemo vodjo",
          "Za šest 2 točki, za pet ali štiri 1 točka. Ta pravila ščitijo predvsem hrbtenico zdravstvenega delavca."),
    ]),
    S("Kašelj pri pljučnici", [ZA, INT], "Pacient ima pljučnico in kašlja.", [
        P(1, "Opišite razliko med produktivnim in neproduktivnim kašljem.", "Pri produktivnem kašlju se izloča izmeček, neproduktivni kašelj je suh in dražeč, brez izmečka.", ""),
        P(2, "Opišite pet intervencij pri kašljanju in izkašljevanju.", "pet od: pacienta posedemo in nagnemo naprej, papirnati robčki in koš, umivanje in razkuževanje rok po izkašljevanju, ustna higiena, opazovanje kašlja in izmečka, odvzem sputuma po naročilu, vitalne funkcije, pomoč z abdominalnim prijemom, osebna varovalna oprema, dokumentiranje",
          "Za pet 2 točki, za štiri ali tri 1 točka."),
    ]),
    S("Zastrupitev z ogljikovim monoksidom", [PP], "Oseba se je v stanovanju zastrupila z ogljikovim monoksidom zaradi okvarjene peči.", [
        P(2, "Po katerih znakih prepoznamo zastrupitev z CO (pet)?", "pet od: glavobol, zmedenost, slabost, bruhanje, omotičnost, nezavest, krči, tahipneja, ki preide v bradipnejo, tahikardija, ki preide v bradikardijo, rožnata barva kože",
          "Za pet 2 točki, za štiri ali tri 1 točka. CO se na hemoglobin veže močneje od kisika, zato kri ne prenaša kisika. Kompleks je češnjevo rdeč, zato je koža rožnata."),
        P(2, "Opišite prvo pomoč (štiri).", "štiri od: lastna varnost (odpremo okna in vrata), zastrupljenega odstranimo iz prostora, čist zrak in sproščena dihalna pot, ocena odzivnosti in vitalnih funkcij, klic 112, opazovanje, ob zastoju dihanja TPO, prevoz v bolnišnico",
          "Za štiri 2 točki, za tri 1 točka. CO nima vonja, zato reševalec hitro tudi sam izgubi zavest."),
    ]),
    S("Šok", [PP], "Pri poškodovancu so izraženi znaki šoka.", [
        P(2, "Naštejte šest znakov šoka.", "šest od: močna bledica, hladen lepljiv znoj, pospešen slabo tipljiv pulz, pospešeno plitvo dihanje, nizek tlak, bruhanje, žeja, akrocianoza, apatija ali nemir, motnje zavesti, slabost, temnenje pred očmi, zvonjenje v ušesih, občutek omedlevice, strah",
          "Za šest 2 točki, za pet ali štiri 1 točka."),
        P(1, "V kateri položaj namestimo poškodovanca pri kardiogenem šoku?", "v polsedeči položaj", "Pri kardiogenem šoku nog ne dvigamo, ker bi dodatno obremenili oslabelo srce."),
    ]),
    S("Sladkorna bolezen tipa 2", [INT], "Pacient ima sladkorno bolezen tipa 2.", [
        P(1, "Kaj je sladkorna bolezen?", "presnovna motnja z zvišano glukozo v krvi zaradi pomanjkanja inzulina ali zmanjšane odzivnosti celic nanj", "Pri tipu 2 prevladuje zmanjšana odzivnost celic (inzulinska rezistenca)."),
        P(2, "Naštejte kronične zaplete sladkorne bolezni (štiri).", "štiri od: makroangiopatija (srčni infarkt, možganska kap, gangrena nog), nefropatija, retinopatija, diabetična noga, nevropatija",
          "Za štiri 2 točki, za tri 1 točka."),
        P(3, "Opišite sedem ukrepov za preprečevanje diabetične noge.", "sedem od: vsakodnevni pregled nog (z ogledalom), striženje nohtov naravnost in piljenje robov, odstranjevanje poroženele kože, umivanje v mlačni vodi (preverimo s termometrom) z nevtralnim milom, dobro osušiti med prsti, mehke nogavice brez tesne elastike, mehki čevlji prave velikosti, ne hodi bos, nog ne greje z grelnimi telesi, ob poškodbi k zdravniku",
          "Za sedem ali šest 3 točke, za pet ali štiri 2 točki. Zaradi nevropatije bolnik ne čuti bolečine, zato rane opazi prepozno."),
    ]),
    S("Levkemija", [ZO], "Štirinajstletna deklica je sprejeta v bolnišnico zaradi levkemije.", [
        P(1, "Kaj je levkemija?", "maligna bolezen kostnega mozga z nenadzorovano rastjo nenormalnih ali nezrelih levkocitov", ""),
        P(2, "Opišite pet intervencij pri otroku z levkemijo.", "pet od: preprečevanje okužb (izolacija, higiena rok, razkuževanje), opazovanje kože in sluznic (petehije, krvavitve), osebna in ustna higiena, čista oblačila, neoporečna, vitaminsko in kalorično bogata hrana, dovolj tekočine, nadzor izločanja, vitalne funkcije, duševna podpora otroku in staršem, prva pomoč pri krvavitvi iz nosu",
          "Za pet ali štiri 2 točki. Nezreli levkociti ne branijo telesa, poleg tega izpodrinejo trombocite in rdeče krvničke."),
    ]),
    S("Epilepsija pri otroku", [ZO], "Sedemletni otrok se zdravi zaradi epilepsije.", [
        P(2, "Opišite štiri intervencije pri izogibanju nevarnostim.", "štiri od: med napadom ga zaščitimo pred poškodbami, odstranimo nevarne predmete, ostanemo pri njem do konca napada, opazujemo trajanje in potek napada, pri gibanju čelada ali mehka podlaga, ne pleza in ne plava brez nadzora, nikoli sam v kadi",
          "Za štiri 2 točki, za tri 1 točka. Med napadom otroku ne vtikamo ničesar v usta in ga ne zadržujemo."),
        P(1, "Opišite dve intervenciji pri izražanju čustev in potreb.", "dve od: upoštevamo individualne potrebe, upoštevamo vedenjske in učne težave, spodbudno in razumevajoče okolje, vključitev v Center za epilepsijo otrok in mladostnikov, svetovalni telefon Epitel", ""),
    ]),
]
