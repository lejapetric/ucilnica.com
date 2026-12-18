# Zdravstvena nega, poklicna matura, spomladanski rok 2015 (P151-S301-1-1 in 1-2, 10. junij 2015). Naloge RIC, rešitve po
# navodilih za ocenjevanje P151-S301-1-3; razlage so naše. Do leta 2019 je izpit imel dve izpitni poli.
LETO, ROK = 2015, "spomladanski"
DATUM = "sreda, 10. junij 2015"
MINUT = (40, 60)
TOCKE = (30, 30)
RIC = {
    "pola1": "https://www.ric.si/mma/p151-s301-1-1/2015100813274652/?m=1444303666",
    "pola2": "https://www.ric.si/mma/p151-s301-1-2/2015100813274720/?m=1444303667",
    "ocenjevanje": "https://www.ric.si/mma/p151-s301-1-3/2015100813274867/?m=1444303668",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

POLA1 = [
    M(ZA, "Kakšna je normalna frekvenca dihanja pri odrasli zdravi osebi?", ["10–16/min.", "14–18/min.", "19–25/min.", "25–30/min."], "B", "Normalna frekvenca dihanja pri zdravem odraslem je 14–18 vdihov na minuto."),
    M(ZA, "Kaj je hipoksija?", ["Nezadostna oskrba celic in tkiv s kisikom.", "Zadostna oskrba tkiv s kisikom.", "Piskajoče dihanje pri zoženih dihalnih poteh.", "Nenormalno globoko, hitro dihanje."], "A",
      "C je stridor, D Kussmaulovo dihanje."),
    M(INT, "Nevarnost pri motnji požiranja je", ["želodčna razjeda.", "sinusitis.", "aspiracija.", "disfagija."], "C", "Disfagija je motnja požiranja sama, ne njena nevarnost."),
    M(ZA, "Tenezem je", ["boleče siljenje na blato z minimalnim odvajanjem.", "odstranjevanje blata iz debelega črevesa.", "pogosto tekoče blato s krči.", "neredno izločanje trdega blata."], "A", "Tenezem je boleče siljenje na blato, pri katerem se izloči malo ali nič blata."),
    M(KIR, "Kateri so zgodnji znaki tromboze?", ["Bolečina, hladna otekla noga, mravljinčenje.", "Bolečina, izpuščaj na podplatih, pomodrelost.", "Bolečina, hladna otekla noga, izpuščaj.", "Bolečina, lokalna vročina, rdečina in oteklina noge."], "D",
      "Strdek ovira odtok krvi iz noge, zato ta oteče; okolica je vneta, zato topla in rdeča. Hladna noga je znak zapore arterije."),
    M(VAR, "Kakšen je namen ultravijolične svetilke v zdravstvu?", ["Čiščenje površin in zraka.", "Dezinsekcija.", "Dezinfekcija površin in zraka.", "Sterilizacija."], "C", "UV svetloba uniči večino mikroorganizmov, ne pa vseh spor."),
    M(POS, "Koliko zdravila lahko odraslemu vbrizgamo v deltoidno mišico?", ["Do 5 ml.", "Do 4 ml.", "Do 3 ml.", "Do 2 ml."], "D", "Deltoidna mišica je majhna; v glutealno mišico lahko vbrizgamo do 5 ml."),
    M(PP, "Poškodovanec močno krvavi iz rane na levi podlakti. Kako ustavimo krvavitev?", ["Pritisk na a. femoralis in kompresijska obveza.", "Pritisk na a. carotis in obveza.", "Pritisk na a. radialis in obveza.", "Pritisk na a. brachialis in kompresijska obveza."], "D",
      "Pritisnemo arterijo med rano in srcem; a. radialis je za rano na podlakti že prepozno (je pod njo)."),
    M(INT, "Kateri je akutni zaplet sladkorne bolezni?", ["Retinopatija.", "Hipoglikemija.", "Bolečine v prsih.", "Diabetična noga."], "B", "Retinopatija in diabetična noga sta kronična zapleta."),
    M(VAR, "Kateri so značilni znaki škrlatinke?", ["Vročina, bolečina pri požiranju, trikotnik Filatova.", "Vročina, boleč izpuščaj v pasu, krvava driska.", "Vročina, bolečine v sklepih, gnojni mehurček.", "Vročina, luščenje kože obraza, hemipareza."], "A", "Za škrlatinko so značilni vročina, boleče žrelo in izpuščaj, ki ne zajame predela okoli ust (bled trikotnik Filatova)."),
    M(ZO, "Kdaj začnemo zdravemu dojenčku dajati med?", ["Po 2. mesecu.", "Po 6. mesecu.", "Po 9. mesecu.", "Po 12. mesecu."], "D", "Zaradi nevarnosti botulizma."),
    M(ZO, "Kateri je nevaren zaplet vročinskih krčev?", ["Krvavitev.", "Zadušitev.", "Hipotermija.", "Infekcija."], "B", "Otrok med krči ne požira in lahko vdihne slino ali izbruhano vsebino, zato ga položimo na bok."),
    M(ZO, "Kaj je amenoreja?", ["Menstruacija krajša od dveh dni.", "Močna menstruacija več kot sedem dni.", "Izostanek menstruacije za več kot tri mesece.", "Boleča menstruacija."], "C", "D je dismenoreja, B menoragija."),
    K(ZA, 1, "Povežite (1 hipertenzija, 2 tahikardija, 3 bradipneja, 4 bradikardija): 10 vdihov/min; 150/90 mm Hg; 105/min; 45/min.", "3, 1, 2, 4", ""),
    K(ZA, 1, "Povežite (1 hipoventilacija, 2 stridor, 3 hiperventilacija, 4 ortopneja): piskajoče dihanje; plitvo počasno dihanje; težko dihanje leže; hitro površinsko dihanje.", "2, 1, 4, 3", ""),
    K(ZA, 1, "Povežite (1 nikturija, 2 rezidualni volumen, 3 oligurija, 4 inkontinenca): manj urina na dan; nenadzorovano uhajanje; več urina ponoči; urin, ki ostane po mikciji.", "3, 4, 1, 2", ""),
    K(POS, 1, "Povežite (1 analgetik, 2 ekspektorans, 3 antipiretik, 4 diuretik): za izkašljevanje; za znižanje temperature; proti bolečinam; za odvajanje vode.", "2, 3, 1, 4", ""),
    K(INT, 1, "Povežite prehrano (1 celiakija, 2 sideropenična anemija, 3 hipertenzija, 4 obstipacija): veliko balastnih snovi; veliko železa; brez glutena; manj soli.", "4, 2, 1, 3", "Balastne snovi so vlaknine."),
    K(ZO, 1, "Povežite (1 milije, 2 lanugo, 3 prolaktin, 4 soor oris): hormon za nastajanje mleka; lój v izvodilih lojnic; glivična okužba ust; dlačice na koži novorojenčka.", "3, 1, 4, 2", "Milije so drobne bele pikice na nosu novorojenčka in same izginejo."),
    K(ZO, 1, "Povežite (1 diareja, 2 juvenilni diabetes, 3 bronhialna astma, 4 otitis media): oralna rehidracijska raztopina; merjenje PEF; inzulin; gretje ušesa.", "1, 3, 2, 4", ""),
    K(PP, 1, "Razvrstite poškodovance (triaža, 1 najprej): zlom stegnenice; zvin gležnja; huda krvavitev iz karotide.", "2, 3, 1", ""),
    K(POS, 1, "Napišite dve kontraindikaciji za kisik po dvorogem nosnem katetru.", "dve od: zapora ali zožitev nosnic, dihanje skozi usta, poškodba nosu", ""),
    K(POS, 1, "Na katerem boku naj leži pacient pri aplikaciji klizme?", "na levem boku", "Danka in esasto črevo ležita na levi, zato tekočina tako lažje steče globlje. Odgovor »Simsov položaj« po navodilih ne zadostuje."),
    K(ZA, 1, "Pri kopanju v kadi je pacient bled, diha plitvo in pospešeno, pulz je pospešen. Kako ukrepamo?", "prekinemo kopanje, spustimo vodo iz kadi in pokličemo pomoč", ""),
    K(PP, 1, "Poškodovanec ima zadrt tujek v levem očesu. Kako ga oskrbimo?", "tujka ne odstranjujemo, obe očesi pokrijemo s sterilno gazo in ga takoj peljemo k zdravniku",
      "Odgovor »pokrijemo samo levo oko« RIC ne upošteva: očesi se gibljeta skupaj, zato bi se poškodovano oko premikalo."),
    K(INT, 1, "Ustna sluznica pacienta na citostatikih je pordela in otekla z obsežnimi razjedami do 50 % površine; požiranje je močno oteženo. Katera stopnja stomatitisa je to?", "tretja stopnja", ""),
    K(VAR, 1, "Kaj je inkubacija?", "čas od vstopa povzročitelja v telo do pojava znakov bolezni", ""),
    K(ZO, 1, "Katero pisavo uporabljajo slepi in slabovidni otroci?", "Braillovo pisavo", "To je pisava iz izbočenih pik, ki jo berejo s prsti."),
    K(ZO, 1, "Naštejte dva ukrepa za preprečevanje zobne gnilobe pri dojenčku.", "dva od: higiena ustne votline, brez sladkih pijač, brez sladkarij, redni pregledi pri zobozdravniku", "Odgovora »zdrava prehrana« RIC ne upošteva."),
    K(POS, 1, "Zakaj pred vsakim hranjenjem po nazogastrični sondi preverimo njeno lego?", "da preprečimo aspiracijo hrane ali tekočine v dihala oziroma preverimo, da je sonda v želodcu", ""),
]

POLA2 = [
    S("Driska", [INT], "Pacient ima drisko.", [
        P(1, "Naštejte tri znake driske.", "tri od: večkrat na dan tekoče neformirano blato, slabo počutje in izguba moči, trebušni krči, povišana temperatura, slab apetit, dehidracija", ""),
        P(1, "Naštejte tri vzroke driske.", "tri od: slabo prežvečena hrana, strah in napetost, črevesne okužbe, vnetne bolezni črevesja, preobčutljivost za živila, malabsorpcija (npr. celiakija), stranski učinki zdravil", ""),
        P(2, "Naštejte pet intervencij pri driski.", "pet od: higiena rok in osebna higiena, anogenitalna nega, čista in suha koža z zaščitno kremo, opazovanje znakov dehidracije, dovolj tekočine ali infuzija po naročilu, nadomeščanje elektrolitov po naročilu, lahka hrana v manjših obrokih, opazovanje blata in krčev, vitalne funkcije, bilanca tekočin, tehtanje, počitek",
          "Za pet 2 točki, za štiri 1 točka."),
    ]),
    S("Hemiplegija in razjeda", [STA, ZA], "82-letna pacientka ima zaradi hemiplegije omejeno gibljivost. Na trtici ima rdečino, ki po razbremenitvi ne izgine.", [
        P(1, "Razložite, kaj je hemiplegija.", "popolna ohromelost ene polovice telesa", ""),
        P(1, "Kateri zaplet se je pojavil?", "razjeda zaradi pritiska (1. stopnje)", "RIC upošteva tudi »dekubitus« ali »preležanina«."),
        P(2, "Katere štiri intervencije izvajamo?", "štiri od: ocena ogroženosti, obračanje na 2 uri (pri zelo ogroženih na 1 uro), antidekubitusne blazine, pasivno in aktivno razgibavanje, opazovanje kože ter čista in suha koža, negovalna krema, ustrezna prehrana in tekočina ter nadzor telesne mase, dokumentiranje", ""),
    ]),
    S("Pljučnica", [INT], "Pacient ima pljučnico.", [
        P(2, "Naštejte štiri značilne znake pljučnice.", "štiri od: visoka vročina, mrzlica, kašelj z izmečkom ali brez, dispneja in tahipneja, bolečina v prsih ob globokem vdihu, zadihanost v mirovanju, tahikardija, slab apetit, slabo počutje in oslabelost", ""),
        P(1, "Koliko naj znaša relativna vlaga v prostoru?", "50–60 %", ""),
    ]),
    S("Omedlevica", [PP], "Na javni prireditvi je 47-letna gospa omedlela.", [
        P(1, "Naštejte tri vzroke omedlevice.", "tri od: slab zrak, dolgotrajna stoja, vročina, stres, nenadna bolečina, slabokrvnost, utrujenost, izčrpanost, bolezni srca, lakota",
          "Pri dolgem stanju se kri nabira v nogah in v možgane je priteče premalo."),
        P(1, "Naštejte tri znake omedlevice.", "tri od: temnenje pred očmi, bledica, zvonjenje v ušesih, slabost in vrtoglavica, mehke noge, zehanje, široki zenici, nizek tlak, znojenje, kratkotrajna izguba zavesti in padec", ""),
        P(2, "Opišite štiri ukrepe prve pomoči.", "štiri od: zavarujemo jo in zagotovimo zasebnost, namestimo na hrbet z dvignjenimi nogami (ali sede z glavo med koleni), svež zrak in razrahljan ovratnik, ko se zave, ji damo piti vodo, opazovanje in vitalne funkcije, hladen obkladek na čelo, počitek vsaj 20 minut, pri nejasnem vzroku ali ponavljanju k zdravniku", ""),
    ]),
    S("Imobilizacija", [PP], "Poškodovanec ima zaprti zlom zapestja.", [
        P(1, "Pri katerih poškodbah izvajamo imobilizacijo (tri)?", "tri od: zlomi, zvini, izpahi, opekline, poškodbe hrbtenice, obsežne rane, hude krvavitve, poškodbe glave (vratna hrbtenica)", ""),
        P(1, "Kakšen je namen imobilizacije pri zlomu (tri)?", "tri od: poškodovani del je negiben, manjša bolečina, preprečimo dodatne poškodbe žil, živcev in mišic, preprečimo pritisk odlomka na žilo, manj maščobne embolije, manjša nevarnost šoka, manj okužb pri odprtem zlomu", ""),
        P(1, "Naštejte dva pripomočka za imobilizacijo zloma zapestja.", "dva od: trikotna ruta, vakuumska opornica, opornica SAM, ravna deščica, Cramerjeva opornica", ""),
    ]),
    S("Akutni zapleti sladkorne bolezni", [INT], "Pacient s sladkorno boleznijo se zdravi z inzulinom.", [
        P(1, "Katera sta najpogostejša akutna zapleta?", "hipoglikemija in hiperglikemija", ""),
        P(2, "Naštejte štiri vzroke hipoglikemije.", "štiri od: prevelik odmerek inzulina ali tablet, izpuščen ali premajhen obrok, preveč alkohola, prevelik telesni napor, bruhanje, zmanjšana odpornost, droge",
          "Alkohol zavira jetra, da ne sproščajo glukoze iz zalog."),
        P(1, "Opišite ukrepanje pri hipoglikemiji, če je pacient pri zavesti (dva).", "dva od: izključimo inzulinsko črpalko, izmerimo sladkor, sladek čaj ali sok, obrok z ogljikovimi hidrati, opazovanje", ""),
        P(1, "Opišite ukrepanje pri hudi hipoglikemiji v nezavesti (tri).", "tri od: izključimo črpalko, stabilni bočni položaj, nič per os, obvestimo zdravnika ali 112, po naročilu glukagon ali 40–50-odstotna glukoza, izmerimo sladkor", ""),
        P(1, "Pri kateri vrednosti inzulina ne damo?", "pod 4 mmol/l", ""),
    ]),
    S("Hemofilija", [ZO], "V bolnišnico je sprejet devetletni otrok s hemofilijo.", [
        P(1, "Kaj je hemofilija?", "podedovana motnja strjevanja krvi zaradi pomanjkanja faktorja VIII ali IX", "Zadostuje »motnja v strjevanju krvi«."),
        P(1, "Opišite tri intervencije.", "tri od: izogibanje poškodbam, opazovanje kože in sklepov (podplutbe), takojšnja oskrba krvavitve, faktor strjevanja ob krvavitvi, izkaznica o hemofiliji", ""),
        P(1, "Kje se najpogosteje pojavijo krvavitve (dve)?", "dve od: v sklepe, iz nosu, iz ustne sluznice, iz sečil", "Ponavljajoče se krvavitve v sklepe sčasoma sklepe trajno okvarijo."),
    ]),
    S("Vnetje sečil pri dojenčku", [ZO], "Šestmesečna deklica je hospitalizirana zaradi akutnega vnetja sečil.", [
        P(1, "Naštejte tri znake okužbe sečil pri dojenčku.", "tri od: vročina, neješčnost, bledica ali cianoza, bruhanje, driska, razdražljivost, slabše napredovanje, kolike, spremenjena barva ali vonj urina",
          "Dojenček ne more povedati, da ga peče pri uriniranju, zato so znaki pogosto nespecifični."),
        P(1, "Opišite intervencije pri prehranjevanju in pitju (dve).", "dve od: dovolj tekočine, manjši pogosti obroki (dieta ni potrebna), bilanca tekočin, tehtanje, dokumentiranje",
          "V navodilih je za točko dovolj dve pravilni intervenciji, čeprav naloga sprašuje po treh."),
        P(1, "S katero preiskavo urina potrdimo vnetje sečil?", "z mikrobiološko preiskavo urina (urinokultura, urikult, sanford)", ""),
    ]),
]
