# Zdravstvena nega, poklicna matura, spomladanski rok 2025 (P251-S301-1-1). Naloge RIC, rešitve po navodilih za
# ocenjevanje P251-S301-1-3; razlage so naše. Slika pri 29. nalogi je opisana z besedilom.
LETO, ROK = 2025, "spomladanski"
DATUM = "petek, 6. junij 2025"
MINUT = 110
TOCKE = (35, 35)
RIC = {
    "pola": "https://www.ric.si/mma/P251-S301-1-1.pdf/2025101007152628/?m=1760073326",
    "ocenjevanje": "https://www.ric.si/mma/P251-S301-1-3.pdf/2025101007152629/?m=1760073326",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

DEL1 = [
    M(INT, "Katere aktivnosti zdravstvene nege izvajamo pri pacientu z arterijsko hipertenzijo?", [
        "Merimo tlak, svetujemo prehrano z več ogljikovimi hidrati in povijamo noge s kompresijskim povojem.",
        "Redno merimo tlak, svetujemo opustitev razvad, prehrano z manj soli in maščob, redno telesno dejavnost ter izogibanje stresu.",
        "Redno merimo tlak, svetujemo veliko beljakovin, počitek z dvignjenimi nogami in izogibanje telesni dejavnosti.",
        "Redno merimo tlak, svetujemo izogibanje stresu in več rehidracijskih tekočin s soljo."], "B", "Sol in maščobe tlak zvišujejo, gibanje in manj stresa ga znižata."),
    M(ZA, "S katero metodo preverimo rezidualni volumen pri pacientu z gastrostomo?", ["Z aspiracijo.", "Z inspekcijo.", "Z avskultacijo.", "Z rentgenskim slikanjem."], "A",
      "Z brizgo vsebino želodca posrkamo in izmerimo."),
    M(ZA, "Kateri so stabilni deli telesa, ki se jih dotikamo pri premeščanju pacienta?", ["Vrat, ramena, roke, kolki in noge.", "Glava, vrat, prsni koš, pas in noge.",
                                                                                           "Vrat, prsni koš, pas, medenica in noge.", "Glava, prsni koš, medenica, roke in noge."], "D",
      "V kinestetiki primemo za mase (glava, prsni koš, medenica, roke, noge), ne za vmesne dele (vrat, ramena, pas, kolki)."),
    M(ZA, "Kaj je narkolepsija?", ["Med spanjem za kratek čas preneha dihati.", "Težko zaspi in se ponoči prebuja.", "Čez dan za kratek čas zaspi ob neobičajnem času, na primer med jedjo.", "Ponoči ima mravljinčenje v nogah."], "C", "Pri narkolepsiji človek čez dan nenadoma za kratek čas zaspi, tudi med jedjo ali pogovorom. Prekinitve dihanja med spanjem so apneja, mravljinčenje v nogah pa sindrom nemirnih nog."),
    M(POS, "Pacient ima ascites. S katero punkcijo odstranimo tekočino?", ["S punkcijo vene.", "S torakalno.", "Z lumbalno.", "Z abdominalno."], "D", "Ascites je tekočina v trebušni votlini."),
    M(PP, "Gospodinjo je stresel tok zaradi poškodovanega kabla na aparatu. Kako ukrepamo?", [
        "Izklopimo varovalko, ocenimo stanje, pokličemo 112, izvajamo prvo pomoč.", "Primemo za kabel in ga izvlečemo, ocenimo stanje, pokličemo 112.",
        "Zavarujemo mesto, pokličemo električarja, da izključi vod, ocenimo stanje in pokličemo 112.", "Pokličemo 112 in počakamo reševalce, družina naj odide."], "A",
      "Pri nizki napetosti v gospodinjstvu tok najprej izklopimo z varovalko, nato pomagamo."),
    M(INT, "Kateri obrok je primeren za pacienta s stomatitisom?", ["Svaljki s pikantno omako z gorgonzolo, solata iz pese.", "Korenčkova juha, dušen piščančji zrezek v naravni omaki in pire krompir.",
                                                                  "Krompirjeva zloženka z mletim mesom, kislo zelje.", "Korenčkov pire, goveji zrezek v poprovi omaki, paradižnikova solata."], "B",
      "Hrana naj bo mehka in nedražeča: brez pikantnega, kislega in poprovega."),
    M(STA, "Kateri vitamini in minerali so ključni pri osteoporozi?", ["Vitamin B in magnezij.", "Vitamin E in selen.", "Vitamin D in kalcij.", "Vitamin C in kalij."], "C", "Pri osteoporozi sta ključna kalcij, gradnik kosti, in vitamin D, ki omogoča njegovo vsrkavanje."),
    M(ZO, "Kaj je značilno za hodilni refleks?", ["Ko se s stopali dotakne podlage in je ena noga obremenjena, naredi druga korak naprej.", "Čvrsto prime predmet v dlani.",
                                                 "Ob hitrem spustu razširi roke in jih sklene v objem.", "Ob obratu glave se okončini na isti strani iztegneta."], "A", "Pri hodilnem refleksu novorojenček, ki se s stopali dotakne podlage, naredi korak z drugo nogo. B je prijemalni refleks, C Morojev refleks."),
    M(ZO, "Kateri obrok je primeren za predšolskega otroka z drisko?", ["Bučna juha s polnozrnatim kruhom, grozdje.", "Ričet s hrenovko, pečena jabolka z orehi in medom.",
                                                                     "Zelenjavna juha s prepečencem, jabolčna čežana.", "Skutne palačinke, kompot iz suhih sliv."], "C",
      "Prepečenec in jabolčna čežana (pektin) zapirata; polnozrnato, grozdje in suhe slive odvajajo."),
    M(KIR, "Za katero bolezen je značilna kožna sprememba erythema migrans?", ["Za norice.", "Za škrlatinko.", "Za klopni meningoencefalitis.", "Za lajmsko boreliozo."], "D",
      "Rdečina, ki se širi od mesta vboda klopa, je značilna za boreliozo."),
    M(STA, "Katere spremembe dihal se pojavijo v starosti?", [
        "Povečata se elastičnost in število mešičkov, zmanjša se dihalna moč.", "Zmanjšata se elastičnost dihalnih poti in število mešičkov, poveča se delo dihalnih mišic.",
        "Poveča se pretok krvi v pljučih, zmanjšata se delo mišic in dihalna moč.", "Zmanjša se pretok krvi, poveča se število mešičkov."], "B", "V starosti se zmanjšata elastičnost dihalnih poti in število pljučnih mešičkov, zato morajo dihalne mišice opraviti več dela."),
    K(ZA, 2, "DA ali NE? (1) Ničelna bilanca tekočin je, ko sta vnos in izločanje enaka. (2) Parenteralno hranjenje je hranjenje po jejunostomi. "
             "(3) Pacient ima lahko v času karence predpisano parenteralno prehrano. (4) Pri motnjah požiranja pacienta hranimo s tekočo hrano.",
      "DA, NE, DA, NE", "Hranjenje po jejunostomi je enteralno. Pri disfagiji so primernejše zgoščene tekočine in kašasta hrana, ker se z redko tekočino laže zaleti."),
    K(ZA, 2, "DA ali NE? (1) Piurija je prisotnost gnoja v urinu. (2) Urgentna inkontinenca je uhajanje majhnih količin urina pri kihanju ali kašljanju. "
             "(3) Urinsko vrečko praznimo najpozneje, ko je polna do tretjine. (4) Penjenje urina se pojavi ob prisotnosti beljakovin.",
      "DA, NE, NE, DA", "Uhajanje pri kihanju je stresna inkontinenca. Vrečko praznimo, ko je polna do dveh tretjin."),
    K(ZA, 1, "Povežite (1 ekspiratorna dispneja, 2 inspiratorna dispneja, 3 stridor, 4 ortopneja): piskajoče dihanje pri zoženih dihalnih poteh; otežen izdih; oteženo dihanje leže; otežen vdih.", "3, 1, 4, 2", ""),
    K(ZA, 1, "Povežite (1 normotermija jedra, 2 normotermija ovoja, 3 hipertermija jedra, 4 hipotermija ovoja): 36 do 37,2 °C; pod 36 °C; 37 do 37,8 °C; nad 37,8 °C.", "2, 4, 1, 3",
      "Telesni ovoj (koža, pazduha) je hladnejši od jedra (rektalno, v ušesu)."),
    K(ZA, 1, "Povežite (1 tenezem, 2 meteorizem, 3 vomitus, 4 navzea): boleče siljenje na blato brez odvajanja; refleksna izpraznitev želodca skozi usta; napihnjenost trebuha; občutek siljenja na bruhanje.", "1, 3, 2, 4", ""),
    K(ZA, 1, "Povežite ukrep z zapletom (1 hipostatska pljučnica, 2 kontrakture, 3 venska tromboza, 4 dekubitus): razbremenitev ogroženih delov in higiena kože; razgibavanje in fiziološka lega; "
             "zgodnje vstajanje in elastični povoji; dihalne vaje, čiščenje dihalnih poti, spreminjanje lege.", "4, 2, 3, 1", ""),
    K(KIR, 1, "Povežite (1 hematemesis, 2 epistaksis, 3 petehije, 4 hematurija): krvavitev iz nosu; bruhanje krvi; krvav urin; drobne pikčaste krvavitve v koži.", "2, 1, 4, 3", ""),
    K(INT, 1, "Povežite (1 prekanceroza, 2 metastaze, 3 recidiv, 4 alopecija): ponovitev bolezni po zdravljenju; izpadanje las in dlak; zasevek rakave rasti; predstadij maligne novotvorbe.", "3, 4, 2, 1", ""),
    K(ZO, 1, "Povežite (1 hemofilija, 2 prirojena srčna napaka, 3 levkemija, 4 sideropenična anemija): bleda koža, utrujenost, krhki nohti, ragade; cianoza, dispneja, izstopanje vratnih ven, betičasti prsti; "
             "vročina, bledica, petehije, epistakse, povečane bezgavke; pogoste krvavitve, hematomi, otekline sklepov.", "4, 2, 3, 1", ""),
    K(KIR, 1, "Povežite rano z nastankom (1 razjeda zaradi pritiska, 2 golenja razjeda, 3 maligna kožna rana, 4 diabetična noga): zaradi nevropatije in angiopatije; zaradi vraščanja spremenjenih celic v podkožje; "
              "zaradi dolgotrajnega pritiska in strižne sile; zaradi kronične venske insuficience.", "4, 3, 1, 2", ""),
    K(POS, 1, "Razvrstite korake odvzema urina za osnovno analizo (1–6): zapre lonček, ga odloži in si umije roke; prestreže srednji curek v lonček; izročimo označen lonček in razložimo postopek; "
              "prvi curek izloči v stranišče; umije spolovilo in roke; preostanek urina izloči v stranišče.", "6, 4, 1, 3, 2, 5", "Prizna se tudi 6, 4, 2, 3, 1, 5."),
    K(PP, 1, "Razvrstite poškodovance (1 najprej): zaprt zlom golenice; površinsko zadrti drobci stekla v dlani; nezavesten poškodovanec.", "2, 3, 1", ""),
    K(VAR, 2, "Naštejte neostre infektivne odpadke (štiri).",
      "štiri od: kri in tekočine s krvjo, močno krvav in gnojen obvezilni material, drenažni sistem, ki ga ni mogoče izprazniti, transfuzijski sistemi in vrečke z ostanki krvi, brisi, pripomočki v stiku s kužnimi izločki izoliranih pacientov", ""),
    K(PP, 1, "Razložite imobilizacijo pri poškodbah kosti in sklepov.", "Postopek, s katerim zagotovimo negibnost poškodovanega dela; imobiliziramo sklep nad in pod poškodbo, da zmanjšamo bolečino in dodatne poškodbe.", ""),
    K(INT, 2, "Naštejte sprožilce astmatičnega napada (pet).",
      "pet od: inhalacijski alergeni (pelod, pršice, plesni, dlaka), prehranski alergeni, dim, močan vonj, plini, hladen ali suh zrak in sprememba vremena, telesni napor, psihični dejavniki, okužbe dihal, nekatera zdravila (aspirin), hormoni", ""),
    K(ZO, 1, "Kateri hormon je odgovoren za tvorjenje mleka?", "prolaktin", ""),
    K(ZA, 2, "Na sliki (opis) so označena štiri mesta za merjenje pulza: senca, vrat, notranja stran nadlakti in dimlje. Zapišite strokovna poimenovanja.",
      "arteria temporalis, arteria carotis, arteria brachialis, arteria femoralis", ""),
    K(POS, 1, "Predpisanih je 250 mg, v 2-ml ampuli je 1 g zdravila. Koliko ml pripravite?", "0,5 ml", [(None, "1000 mg : 2 ml = 500 mg/ml; 250 : 500 = 0,5 ml")]),
]

DEL2 = [
    S("Blaga hipotermija", [ZA], "Pri hospitaliziranem pacientu je bila ugotovljena blaga hipotermija.", [
        P(2, "Naštejte znake blage hipotermije (pet).",
          "pet od: pacienta zebe, hladna in bleda koža, sprva tahipneja in tahikardija, nato bradipneja in bradikardija, sprva blaga hipertenzija, nato hipotenzija, nizka temperatura, poliurija, drgetanje, zaspanost, apatija, "
          "nerazločen govor, počasni okorni gibi, zmedenost", ""),
        P(2, "Naštejte aktivnosti zdravstvene nege (pet).",
          "pet od: postopno ogrevamo, pokrijemo in oblečemo v topla oblačila; ogret prostor; ne ogrevamo z grelnimi telesi; topli sladki napitki (ne kava ali alkohol); pogosto merimo temperaturo in vitalne funkcije; "
          "dokumentiramo in obvestimo zdravnika", "Postopno ogrevanje mora biti navedeno. Kdor navede antipiretike, dobi 0 točk."),
    ]),
    S("Slab zadah", [ZA], "Pri osebni higieni ste opazili, da ima pacient slab zadah.", [
        P(1, "Kako strokovno imenujemo slab zadah?", "halitoza", ""),
        P(2, "Naštejte najpogostejše vzroke za spremembe v ustni votlini (pet).",
          "pet od: neustrezna higiena ust, dehidracija, neustrezna prehrana, premalo sline, posegi v ustih (operacija, obsevanje, kemoterapija), dihanje skozi usta, enteralno ali parenteralno hranjenje, kajenje in alkohol, "
          "bolezni ust (stomatitis, soor, karies), oslabljena odpornost, pomanjkanje znanja ali motivacije, zdravila, bolezni prebavil", ""),
        P(1, "S katerimi aktivnostmi odpravljamo slab zadah (tri)?",
          "tri od: dosledna higiena ust, krtačenje ali strganje jezika, odstranitev ostankov hrane in oblog, zadostna hidracija, izogibanje začinjeni hrani, čebuli in česnu, opustitev kajenja, ustne vode, zdravljenje osnovne bolezni", ""),
    ]),
    S("Motnja zavesti", [PP], "Po lestvici Glasgow je bila pri pacientu ugotovljena težja motnja zavesti.", [
        P(2, "Katera stanja lahko privedejo do motenj zavesti (pet)?",
          "pet od: zastrupitev z alkoholom, zdravili ali drogami, acidoza, anafilaksija, epileptični napad, elektrolitske motnje, dehidracija, električna poškodba, hipo- ali hiperglikemija, hipoksija, možganski tumor, uremija, "
          "poškodba glave, hiper- ali hipotermija, okužba, sepsa, delirij, možganska kap, šok, subarahnoidna krvavitev, sinkopa", ""),
        P(1, "Katere odzive ocenjujemo z lestvico Glasgow?", "odpiranje oči, govorni odziv in gibalni odziv", "Najmanj 3, največ 15 točk; 8 ali manj pomeni hudo motnjo zavesti."),
        P(2, "Naštejte ukrepe prve pomoči pri nezavestnem (pet).",
          "pet od: poskrbimo za lastno varnost in ocenimo mehanizem poškodbe; ocenimo odzivnost; sprostimo dihalno pot, preverimo dihanje in obtok; stabilni bočni položaj; pokličemo 112; nadzorujemo vitalne funkcije; "
          "izmerimo krvni sladkor; ob zastoju oživljamo", "Sprostitev dihalne poti mora biti navedena."),
    ]),
    S("Sprejem pred operacijo", [KIR], "Pacient je sprejet na kirurški oddelek zaradi načrtovane operacije v splošni anesteziji.", [
        P(2, "Naštejte aktivnosti ob načrtovanem sprejemu (pet).",
          "pet od: pripravimo posteljno enoto in preverimo pripomočke; pokažemo sobo in prostore ter opremo; predstavimo sopacientom; hišni red; izročimo brisačo in pižamo; čaj; osebna higiena glede na samooskrbo; "
          "identifikacijska zapestnica; vitalne funkcije, teža, višina, bolečina; ocena tveganja za razjedo in padce; ocena samooskrbe in navad; popis lastnine s podpisi; priprava na operacijo; duhovna oskrba; dokumentacija",
          "Identifikacija pacienta mora biti navedena."),
        P(1, "Katera funkcijska preiskava srca se izvede pred operacijo?", "EKG (elektrokardiografija)", ""),
        P(1, "Kaj je splošna anestezija?", "Stanje začasne nezavesti, ki ga nadzoruje anesteziolog; pacient ne čuti bolečine in ne zaznava dogajanja.", ""),
        P(1, "Katere vrste zdravil prejme pacient pri splošni anesteziji?", "anestetik, analgetik in mišični relaksans", ""),
    ]),
    S("Obsevanje pri karcinomu dojke", [INT], "Pacientka s karcinomom dojke se zdravi z obsevanjem.", [
        P(1, "Kaj je karcinom?", "maligni tumor epitelnega izvora", ""),
        P(2, "Naštejte znake karcinoma dojk (pet).",
          "pet od: zatrdlina, sprememba velikosti ali oblike dojke, ugreznjena bradavica, spremenjena koža (pordela, otekla, pomarančasta), izcedek iz bradavice, povečane pazdušne bezgavke, bolečina", ""),
        P(2, "Naštejte aktivnosti nege kože pri obsevanju (pet).",
          "pet od: umivanje z mlačno vodo, milo le pH nevtralno po naročilu; prhanje, ne namakanje; nežno popivanje; barvila oznake ne odstranjuje; brez obkladkov; brez sprejev, losjonov, pudrov, krem; električni brivnik; "
          "v kožne gube zloženec; brez sončenja in ogrevanja; zaščita pred vetrom in poškodbami; nič, kar drgne; bombažna oblačila; opazovanje kože; dokumentiranje", ""),
    ]),
    S("Gestacijski diabetes", [ZO], "Pri pacientki so v 20. tednu nosečnosti odkrili gestacijski diabetes.", [
        P(1, "S katerim testom se potrdi gestacijski diabetes?", "z oralnim glukoznim tolerančnim testom (OGTT)", ""),
        P(2, "Naštejte znake diabetesa (pet).", "pet od: hiperglikemija, poliurija, nikturija, žeja, lakota, utrujenost, hujšanje, srbenje spolovila, nejasen vid, zadah po acetonu, motnje zavesti", ""),
        P(2, "Naštejte zaplete gestacijskega diabetesa (pet).",
          "pet od: spontani splav, smrt ploda, prezgodnji porod, velik plod, preeklampsija, venska tromboza, okužbe sečil, anomalije ploda, dihalna stiska in hipoglikemija novorojenčka, hiperglikemična koma", ""),
    ]),
    S("Fototerapija pri zlatenici", [ZO], "Pri novorojenčku se je pojavila zlatenica.", [
        P(1, "Opredelite fiziološko zlatenico.", "Povečana koncentracija bilirubina, ki se pojavi med 2. in 3. dnem življenja.", ""),
        P(1, "Kako novorojenčka pripravimo na fototerapijo v grelni posteljici s stoječo svetilko (dva koraka)?", "dva od: slečemo ga, pokrijemo mu oči, pokrijemo spolovilo", "Svetloba bi lahko poškodovala mrežnico in spolne žleze."),
        P(1, "Naštejte neugodne vplive te fototerapije (tri).", "tri od: dehidracija, pregretje, alergijska kožna reakcija, driska, porjavelost kože", ""),
    ]),
    S("Celiakija", [ZO], "Pri triletnem otroku je zdravnik postavil diagnozo celiakija.", [
        P(1, "Kaj je celiakija?", "kronična bolezen tankega črevesa zaradi preobčutljivosti na gluten (glutenska enteropatija)", ""),
        P(2, "Naštejte znake celiakije (pet).",
          "pet od: podhranjenost in hujšanje, dolgotrajna driska, obilno smrdeče blato, izguba apetita, velik napet trebuh, bolečine v trebuhu, slabost in bruhanje, tanke okončine, razdražljivost, zaostanek v rasti, utrujenost, anemija, bolečine v kosteh", ""),
        P(1, "Naštejte žita, ki jih otrok s celiakijo ne sme uživati (tri).", "tri od: pšenica (pira, kamut, bulgur, durum), rž, oves, ječmen, tritikala", ""),
    ]),
]
