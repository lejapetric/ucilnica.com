# Zdravstvena nega, poklicna matura, zimski rok 2021 (P213-S301-1-1, 3. februar 2022). Naloge RIC, rešitve po
# navodilih za ocenjevanje P213-S301-1-3; razlage so naše. Slika stome pri 1. nalogi 2. dela je opisana z besedami.
LETO, ROK = 2021, "zimski"
DATUM = "četrtek, 3. februar 2022"
MINUT = 100
TOCKE = (30, 30)
RIC = {
    "pola": "https://www.ric.si/mma/P213-S301-1-1.pdf/2022040612531886/?m=1649242398",
    "ocenjevanje": "https://www.ric.si/mma/P213-S301-1-3.pdf/2022040612531873/?m=1649242398",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

DEL1 = [
    M(POS, "Pacient ima predpisano 95-odstotno koncentracijo kisika. Kateri pripomoček izberemo?", ["Enostavna maska.", "Maska venturi.", "Maska z rezervoarjem brez nepovratnih ventilov.", "Maska z rezervoarjem in nepovratnimi ventili."], "D",
      "Le maska z rezervoarjem in ventili doseže tako visoko koncentracijo."),
    M(ZA, "Kaj je poliurija?", ["Izločanje večjih količin urina ponoči.", "Ostanek urina v mehurju po mikciji.", "Pogosto uriniranje v majhnih količinah.", "Patološko povečanje 24-urne količine urina nad 2000 ml."], "D",
      "A je nikturija, B rezidualni urin, C polakisurija."),
    M(INT, "Kaj je hemipareza?", ["Popolna ohromelost obeh nog.", "Popolna ohromelost ene strani telesa.", "Delna ohromelost ene strani telesa.", "Delna ohromelost obeh nog."], "C", "A je paraplegija, B hemiplegija, D parapareza."),
    M(VAR, "Kaj je asepsa?", ["Stanje popolne odsotnosti vseh oblik mikroorganizmov in spor v določenem okolju in času.", "Odsotnost vegetativnih oblik mikroorganizmov.",
                             "Postopek, ki uniči do 99 % mikroorganizmov.", "Postopek dekontaminacije."], "A", "C opisuje razkuževanje."),
    M(POS, "Kaj so sedativi?", ["Uspavala.", "Pomirjevala.", "Zdravila proti tesnobi.", "Zdravila proti halucinacijam."], "B", "Uspavala so hipnotiki, zdravila proti tesnobi anksiolitiki, proti halucinacijam antipsihotiki."),
    M(PP, "Pri kateri zastrupitvi je dovoljeno izzivanje bruhanja?", ["Jedke snovi, če je pri zavesti.", "Naftni derivati.", "Alkohol, če je pri zavesti.", "Organska topila."], "C",
      "Jedkovine bi pri bruhanju še enkrat poškodovale požiralnik, naftne derivate in topila pa bi pacient lahko vdihnil v pljuča."),
    M(INT, "Kateri so vzroki hipoglikemije?", ["Izpuščeni obroki in prevelik odmerek inzulina.", "Veliko enostavnih ogljikovih hidratov in maščob.", "Premajhen odmerek inzulina.", "Telesna nedejavnost in obilni obroki."], "A",
      "B, C in D vodijo v hiperglikemijo."),
    M(INT, "Kateri so znaki akutnega miokardnega infarkta?", ["Bolečina za prsnico, ki v mirovanju popusti.", "Stiskajoča bolečina za prsnico, ki v mirovanju ne popusti, dispneja, tesnoba.",
                                                            "Kljuvajoča bolečina v desno ramo.", "Levostranska hemipareza, motnje požiranja."], "B", "Pri akutnem miokardnem infarktu je bolečina za prsnico stiskajoča in v mirovanju ne popusti, pridružita se dispneja in tesnoba."),
    M(ZO, "Kateri hormon omogoči nastajanje mleka?", ["Oksitocin.", "Luteinizirajoči hormon.", "Prolaktin.", "Folikel stimulirajoči hormon."], "C", "Oksitocin pa sproži iztekanje mleka (refleks izločanja)."),
    M(ZO, "Kako je videti mekonij?", ["Rjav, kašast, fekulentnega vonja.", "Zlatorumen, kašast, kislega vonja.", "Zlatorumen, cilindričen.", "Črnozelen, lepljiv, brez vonja."], "D", "B je blato dojenega otroka."),
    M(ZO, "Katera živila so primerna za triletnika s sideropenično anemijo?", ["Goveje meso, špinača, borovnice.", "Poliran riž, korenček, hruška.", "Krompir, jabolko, rdeča pesa.", "Mleko, pšenični zdrob, kakav."], "A",
      "Rdeče meso je najboljši vir železa; mleko in kakav vsrkavanje železa celo zavirata."),
    K(ZO, 1, "Povežite (1 26 vdihov/min, 2 90 utripov/min, 3 140 utripov/min, 4 18 vdihov/min): znižano dihanje dojenčka; zvišano dihanje odraslega; zvišan pulz dveletnika; normalen pulz desetletnika.", "4, 1, 3, 2", ""),
    K(ZA, 1, "Povežite (1 hipertermija, 2 hipotenzija, 3 hipoksija, 4 hipertenzija): omotica, temnenje pred očmi, bledica; cianoza, dispneja, nizka SpO2; glavobol, šumenje v ušesih, rdečica; glavobol, rdeča topla koža, žeja, svetleče oči.", "2, 3, 4, 1", ""),
    K(INT, 1, "Povežite (1 hemoroidi, 2 meteorizem, 3 tenezem, 4 sindrom razdražljivega črevesja): boleče siljenje z malo ali nič blata; srbenje zadnjika, sveža kri na blatu; krči in menjavanje driske z zaprtjem; napihnjenost s plini.", "3, 1, 4, 2", ""),
    K(POS, 1, "Povežite preiskavo (1 koagulacijski testi, 2 hemokultura, 3 CRP, 4 hemogram): bela in rdeča krvna slika s trombociti; mikroorganizmi v krvi; hitrost strjevanja krvi; kazalnik vnetja.", "4, 2, 1, 3", ""),
    K(KIR, 1, "Povežite (1 vstrelna, 2 prestrelna, 3 perforantna, 4 ugrizna rana): vstopna rana s kanalom, ki se konča v telesu; vbodna rana, raztrganina ali odtrganina; predrtje votlega organa; vstopna in izstopna rana.", "1, 4, 3, 2", ""),
    K(PP, 1, "Povežite (1 blaga podhladitev otroka, 2 zmerna podhladitev otroka, 3 blaga podhladitev odraslega, 4 zmerna podhladitev odraslega): 35,9–32,0 °C; 36,4–36,0 °C; 32,0–28,0 °C; 35,0–36,0 °C.", "2, 1, 4, 3",
      "Pri otrocih RIC postavlja meje višje kot pri odraslih."),
    K(ZO, 1, "Povežite višino vrha maternice (1 12 tednov, 2 24 tednov, 3 36 tednov, 4 40 tednov): skoraj do žličke; do popka; povesi se na dve tretjini med popkom in žličko; zgornji rob simfize.", "3, 2, 4, 1",
      "Pred porodom se plod spusti v medenico in vrh maternice se povesi."),
    K(ZO, 1, "Povežite (1 evocirani potenciali, 2 APGAR, 3 TSH-test, 4 Guthriejev test): fenilalanin; TSH; sluh novorojenčka; barva, pulz, dihanje, odzivnost, tonus.", "4, 3, 1, 2", ""),
    K(ZO, 1, "Povežite (1 regurgitacija, 2 ruminacija, 3 malabsorpcija, 4 eksplozivno bruhanje): vračanje majhnih količin hrane; motnja vsrkavanja hranil; bruhanje, ki ga otrok sproži sam in vsebino prežveči; silovito bruhanje.", "1, 3, 2, 4", ""),
    K(PP, 1, "Razvrstite poškodovance (1 najprej): zaprti zlom nadlakti; zlom lobanjskega dna; odrgnina na roki.", "2, 1, 3", ""),
    K(VAR, 1, "Razvrstite odstranjevanje osebne varovalne opreme pri kontaktni izolaciji (1–4): plašč in razkuževanje rok; umivanje in razkuževanje rok; rokavice in razkuževanje rok; kirurška maska.", "2, 4, 1, 3",
      "Najprej odstranimo najbolj onesnažene rokavice, maska je zadnja, ker se je dotaknemo le za trakove."),
    K(ZA, 1, "Pacient je zaspan, odziva se na glasen klic in odgovarja le na preprosta vprašanja. Kako imenujemo motnjo zavesti?", "somnolenca", ""),
    K(ZA, 1, "Naštejte znake motenj požiranja (tri).", "tri od: zaletavanje hrane ali tekočine, slinjenje, zastajanje in iztekanje hrane iz ust, boleče požiranje, kašelj, dušenje, odklanjanje hrane", ""),
    K(ZA, 1, "Opišite tretjo stopnjo razjede zaradi pritiska.", "dermalna rana, poškodovana sta koža in podkožje", ""),
    K(ZA, 1, "Kako zagotovimo zasebnost pri osebni higieni (tri)?", "tri od: paravan, pacienta seznanimo in vprašamo za dovoljenje, odkrijemo le umivani del, vprašamo za dovoljenje za nočno omarico, zapremo vrata in okna, obiskovalci zapustijo sobo", ""),
    K(INT, 1, "Naštejte kronične zaplete sladkorne bolezni (tri).", "tri od: mikroangiopatija, makroangiopatija, nefropatija, retinopatija, diabetična noga, nevropatija", ""),
    K(ZO, 1, "Kako preprečujemo padce pri dojenčku (tri)?", "tri od: posteljna ograjica, stalni nadzor, nadzor pri higieni, previjanju in tehtanju, primerna obutev in oblačila, ograjica na stopnišču, nedrseča tla brez ovir", ""),
    K(ZO, 1, "Naštejte znake levkemije pri otroku (tri).", "tri od: bledica, slabokrvnost, petehije, krvavitve iz nosu, utrujenost, slab apetit, slabša odpornost, nepojasnjena vročina, bolečine v trebuhu in okončinah, glavobol, bruhanje", ""),
    K(POS, 1, "V 2-ml ampuli je 40 mg zdravila, predpisanih je 10 mg. Koliko ml pripravite?", "0,5 ml", [(None, "40 mg v 2 ml je 20 mg/ml"), (None, "10 : 20 = 0,5 ml")]),
]

DEL2 = [
    S("Izločalna stoma", [KIR], "Pacientka ima izločalno stomo. Na sliki je stoma na desni strani spodnjega dela trebuha, iz tankega črevesa.", [
        P(1, "Poimenujte stomo s slike.", "ileostoma", "Ileostoma je običajno desno spodaj, kolostoma levo."),
        P(1, "Kateri hrani naj se izogiba (dve)?", "dve od: začinjena, napenjajoča hrana, hrana, po kateri ima blato močan vonj, hrana z veliko vlakninami, mastna in težko prebavljiva hrana", ""),
        P(2, "Naštejte zaplete (pet).", "pet od: krvavitev, edem, hematom, nekroza stome, vkleščenje, absces, fistula, ugreznjenje, dermatitis, parastomalna kila, prolaps, stenoza, zapora tankega črevesa, dehidracija, alergija na lepilo podloge",
          "Pri ileostomi je blato tekoče in pacient hitro izgublja tekočino."),
    ]),
    S("Higiena rok", [VAR], "Preprečevanje okužb, povezanih z zdravstvom.", [
        P(2, "Kdaj razkužujemo roke (pet)?", "pet od: pred delom, pred odmorom in po delu; po stiku z izločki; po dotiku okuženih površin; pred stikom s pacientom in po njem; pred rokavicami in po njih; po nameščanju in odstranitvi maske; pred aseptičnim posegom in po njem",
          "Za štiri 1 točka."),
        P(1, "Katere so najpogostejše napake pri razkuževanju (tri)?", "tri od: razkužilo na vlažne roke, ostanki mila, premalo razkužila, izpuščeni predeli kože, uporaba kreme", ""),
        P(1, "Kako izvajamo tehniko nedotikanja?", "izločkov, ran, sprememb na koži in sluznicah se ne dotikamo z golimi rokami; uporabimo rokavice, osebno varovalno opremo ali sterilne instrumente", ""),
    ]),
    S("Polivanje z jedkovino", [PP], "Delavec se je v tovarni polil po levi roki z jedko snovjo.", [
        P(2, "Naštejte znake (štiri).", "štiri od: draženje kože, pekoča bolečina, rdečina, mehurji, nekroza kože in podkožja", ""),
        P(2, "Opišite dekontaminacijo kože (štiri).",
          "štiri od: takoj odstranimo onesnaženo obleko, obutev, nakit in uro brez drgnjenja; kožo vsaj 20 minut izpiramo z mlačno ali hladno vodo ali blago milnico od glave proti peti; voda ne sme teči na zdravo kožo ali v oči; "
          "odprte rane zaščitimo z nepremočljivim obližem; mehurje predremo in spiramo s fiziološko raztopino; sterilno pokrijemo in povijemo; onesnaženo obleko damo v dvojno vrečo, zapečatimo in označimo", ""),
    ]),
    S("Po operaciji rame", [KIR], "Pacient je imel operacijo desne rame.", [
        P(2, "Opišite pripravo posteljne enote za sprejem po operaciji (štiri).",
          "štiri od: čista urejena postelja, nepremočljiva zaščita, dodatna topla odeja, posteljna ograjica, trapez, preverjena klicna naprava, stojalo za infuzijo, držalo za urinsko steklenico, pripomočki za kisik", ""),
        P(2, "Opišite intervencije pri izločanju in odvajanju (štiri).",
          "štiri od: ocena samooskrbe; nadzor izločanja urina in blata; če v 8 urah ne urinira, obvestimo zdravnika; opazujemo izločke; dostop do urinske steklenice ali stranišča; preprečevanje obstipacije in meteorizma; opazujemo drenažo; bilanca; zdravila; "
          "ukrepi ob bruhanju; nega urinskega katetra; dokumentiranje", "Po anesteziji se pogosto pojavi zastoj urina."),
    ]),
    S("Hiperglikemija", [INT], "Pacient z diabetesom se zdravi z inzulinom.", [
        P(2, "Naštejte znake hiperglikemije (pet).",
          "pet od: visok krvni sladkor, glukoza v urinu, žeja, suha koža in sluznice, poliurija, zadah po acetonu, slaba koncentracija, zaspanost, ohlapen mišični tonus, slabost in bruhanje, hujšanje, zamegljen vid, srbeče spolovilo, lakota, Kussmaulovo dihanje, "
          "slabo celjenje ran, motnje zavesti, bolečine v trebuhu, tahikardija", ""),
        P(2, "Opišite intervencije (štiri).", "štiri od: merimo sladkor v krvi in urinu, VF in opazovanje, inzulin po naročilu, tekočina in elektroliti, redna telesna dejavnost, zdrava uravnotežena prehrana, ukrepi pri motnjah zavesti, dokumentiranje", ""),
    ]),
    S("Nosečnost", [ZO], "Ženska je v sedmem mesecu nosečnosti.", [
        P(1, "Katere hiperpigmentacije se lahko pojavijo (tri)?", "tri od: nosečnostne pege na obrazu (chloasma gravidarum), strije, temna črta na trebuhu (linea fusca), temnejša kolobarja in bradavici, temnejše zunanje spolovilo",
          "Strije niso pigmentacija, a jih ključ upošteva."),
        P(2, "Katere ukrepe vključuje osebna higiena v nosečnosti (štiri)?", "štiri od: higiena rok, dojk, anogenitalna nega, ustna higiena in pregledi pri zobozdravniku, redno prhanje, krema proti strijam, ne kopanje v kadi, milo z ustreznim pH", ""),
        P(1, "Kakšna oblačila so primerna?", "lahka, ohlapna oblačila iz naravnih materialov, ki ne tiščijo", ""),
    ]),
    S("Stomatitis pri otroku", [ZO], "Dveletnik ima stomatitis.", [
        P(1, "Naštejte znake (tri).", "tri od: vročina, mehurčki in razjede v ustih, otekle, rdeče, boleče in krvaveče dlesni, slinjenje, odklanja hrano in pijačo, razdražljivost, jok", ""),
        P(2, "Opišite intervencije (pet).",
          "pet od: higiena rok; opazujemo in negujemo ustno votlino; spiranje in mazanje sluznice po naročilu; nega ustnic; analgetiki; čiščenje in razkuževanje pripomočkov za hranjenje in dud; hladen nesladkan čaj; lahka, tekoča ali kašasta hrana; dokumentiranje", ""),
    ]),
    S("Driska pri dojenčku", [ZO], "Devetmesečni otrok z drisko je dojen in dobiva dopolnilno prehrano.", [
        P(1, "Naštejte vzroke driske (tri).", "tri od: okužba (virusi, bakterije, paraziti), alergija na hrano, zastrupitev s hrano, neprimerna prehrana, psihogeni dejavniki, bolezni črevesa, malabsorpcija", ""),
        P(2, "Opišite intervencije pri prehranjevanju in pitju (pet).",
          "pet od: nesladkan šipkov ali otroški čaj in prekuhana voda v majhnih požirkih; nadaljujemo dojenje; lahka energijsko bogata hrana v majhnih količinah; ni presladke in premastne hrane; oralna rehidracijska raztopina; nadzor infuzije; bilanca; "
          "večkrat na dan tehtamo; znaki dehidracije; higiena rok; dokumentiranje", ""),
    ]),
]
