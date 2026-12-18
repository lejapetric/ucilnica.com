# Zdravstvena nega, poklicna matura, jesenski rok 2020 (P202-S301-1-1, 31. avgust 2020). Naloge RIC, rešitve po
# navodilih za ocenjevanje P202-S301-1-3; razlage so naše. Slika pri 26. nalogi je opisana z besedami.
LETO, ROK = 2020, "jesenski"
DATUM = "ponedeljek, 31. avgust 2020"
MINUT = 100
TOCKE = (30, 30)
RIC = {
    "pola": "https://www.ric.si/mma/p202-s301-1-1-pdf/2021041113525799/?m=1618141977",
    "ocenjevanje": "https://www.ric.si/mma/p202-s301-1-3-pdf/2021041113525868/?m=1618141978",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

DEL1 = [
    M(ZA, "Kaj je značilno za somnolenco?", ["Napačno doživlja okolje, tesnoba.", "Ne odziva se na dražljaje.", "Globoko spi, odziva se le na močne dražljaje.", "Prebudijo ga fiziološki dražljaji, odgovarja na preprosta vprašanja."], "D", "Pri somnolenci je pacient zaspan, a ga prebudimo z običajnimi dražljaji in odgovarja na preprosta vprašanja. Opis C ustreza soporju, B komi."),
    M(KIR, "Kako oskrbimo nefrostomo?", ["Praznimo stomalno vrečko in opazujemo blato.", "Redno praznimo urinsko vrečko in stomo prevezujemo aseptično.", "Praznimo urinsko vrečko, stomo čistimo s tekočo vodo.", "Menjamo vrečko in podlogo, umivamo z vodo in milom."], "B",
      "Nefrostoma je kateter iz ledvice skozi kožo; ker vodi neposredno v ledvico, je nega aseptična."),
    M(VAR, "Katero izolacijo izvajamo pri okužbi z VRE?", ["Kapljično.", "Aerogeno.", "Kontaktno.", "Zaščitno."], "C", "Pri okužbi z VRE (proti vankomicinu odpornimi enterokoki) izvajamo kontaktno izolacijo, ker se prenašajo z dotikom."),
    M(POS, "S katero preiskavo ugotavljamo kri v blatu?", ["Hemogram.", "Hemokultura.", "Hematest.", "Koprokultura."], "C", "S hematestom ugotavljamo prikrito (okultno) kri v blatu. Koprokultura je mikrobiološka preiskava blata, hemokultura pa krvi."),
    M(INT, "Katera hrana je primerna pri arterijski hipertenziji?", ["Ocvrt zrezek, riž, zeljna solata.", "Dušena govedina, kuhan krompir, zelena solata.", "Svinjska pečenka, ocvrt krompir.", "Testenine s pršutom in sirovo omako."], "B", "Pri hipertenziji je primerna nemastna, manj slana hrana: dušena govedina, kuhan krompir in zelena solata."),
    M(KIR, "Katere intervencije izvajamo pri ileusu?", ["Veliko vlaknin, analgetik in odvajalo.", "Počitek na levem boku, gretje trebuha.", "Prhanje proti srbenju, diuretik.", "Merimo VF in diurezo, nadzorujemo infuzijo in sukcijo, čistilna klizma po naročilu."], "D", "Pri ileusu (zapori črevesa) spremljamo vitalne funkcije in diurezo, nadzorujemo infuzijo in razbremenitev želodca (sukcija), klizmo damo le po naročilu."),
    M(INT, "Katere intervencije izvajamo pri bakterijskem meningitisu?", ["Tekočina po požirkih, počitek v mirnem zatemnjenem prostoru, opazujemo zavest.", "Veliko tekočine, spodbujamo gibanje.", "Televizija in obiski.", "Obilni obroki in kopeli."], "A",
      "Pacient je občutljiv na svetlobo in hrup, zavest se lahko hitro poslabša."),
    M(ZO, "Katere intervencije izvajamo pri dojenčku s temenicami?", ["Umivanje kožnih gub in mazilo.", "Lasišče namažemo z otroškim oljem, pustimo vsaj 30 minut, izčešemo in operemo s šamponom.", "Raztopina v usta.", "Antimikotik v usta."], "B",
      "Temenice so luske loja na lasišču; olje jih zmehča."),
    M(ZO, "Kaj je značilno za ruminacijo?", ["Bruhanje s predhodno slabostjo.", "Vračanje majhnih količin po hranjenju.", "Hitro, nenadno bruhanje.", "Bruhanje, ki ga otrok sproži sam in izbruhano prežvekuje."], "D", "Ruminacija pomeni, da otrok sam sproži bruhanje ter izbruhano hrano znova prežvekuje in požira."),
    M(ZO, "Katere intervencije izvajamo pri nosečnici z gestacijskim diabetesom?", ["Živila z visokim glikemičnim indeksom.", "Hladni obkladki, uterotoniki.", "Živila z nizkim glikemičnim indeksom, telesna dejavnost, nadzor glukoze.", "Antibiotik."], "C", "Pri gestacijskem diabetesu svetujemo živila z nizkim glikemičnim indeksom, telesno dejavnost in redno merjenje glukoze v krvi."),
    M(PP, "Kateri so znaki I. stopnje anafilaksije?", ["Urtikarija, angioedem, bruhanje.", "Generalizirana urtikarija, srbenje, oslabelost, nemir, tahikardija.", "Urtikarija, hipotenzija, kolaps.", "Urtikarija, dušenje, stridor."], "B", "Pri I. stopnji so prizadeti le koža in splošno počutje."),
    K(ZA, 1, "Povežite (1 120 utripov/min, 2 12 vdihov/min, 3 23 vdihov/min, 4 50 utripov/min): znižano dihanje desetletnika; normalno dihanje štiriletnika; znižan pulz odraslega; normalen pulz dojenčka.", "2, 3, 4, 1", ""),
    K(ZA, 1, "Povežite (1 hipertenzija, 2 ortopneja, 3 hipotermija, 4 stridor): rdečica, šumenje v ušesih, vrtoglavica; piskajoče dihanje; oteženo dihanje leže; hladna koža, okorni gibi, zaspanost.", "1, 4, 2, 3", ""),
    K(ZA, 1, "Povežite (1 popolna, 2 urgentna, 3 prelivna, 4 med naporom): kapljanje pri zastoju urina; uhajanje zaradi poškodbe živcev sfinktra; pri kihanju in kašljanju; nenadna močna potreba.", "3, 1, 4, 2", ""),
    K(POS, 1, "Povežite položaj (1 polbočni, 2 sedeči, 3 kolensko-komolčni, 4 ginekološki): pregled ženskih spolnih organov; hranjenje in ustna nega; preprečevanje razjede zaradi pritiska; rektalni pregled.", "4, 2, 1, 3", ""),
    K(POS, 1, "Povežite (1 laringoskopija, 2 mediastinoskopija, 3 torakoskopija, 4 rinoskopija): žrelo in grlo; pljučna površina in poprsnica; nos in obnosne votline; prostor med pljučnima kriloma.", "1, 3, 4, 2", ""),
    K(INT, 1, "Povežite (1 angina pektoris, 2 akutni miokardni infarkt, 3 bronhialna astma, 4 pljučnica): bolečina, ki ne mine; bolečina, ki popusti; bolečina v prsih, vročina z mrzlico, kašelj; nenadna dihalna stiska s piskajočim izdihom.", "2, 1, 4, 3", ""),
    K(ZO, 1, "Povežite (1 lanugo, 2 milije, 3 kazeozni verniks, 4 mekonij): bela sirasta snov; prvo črnozeleno blato; dlačice, ki odpadejo; drobne bele bunkice loja.", "3, 4, 1, 2", ""),
    K(ZO, 1, "Povežite znake (1 dehidracija, 2 diabetes, 3 prirojena srčna napaka, 4 levkemija): krvavitve iz nosu, bolečine v okončinah, slabokrvnost; podočnjaki, slab turgor, oligurija; betičasti prsti, cianoza, edemi; poliurija, polifagija, polidipsija.",
      "4, 1, 3, 2", ""),
    K(ZO, 1, "Povežite (1 diafragma, 2 kondom, 3 maternični vložek, 4 kontracepcijske tablete): prepreči izliv in varuje pred spolnimi okužbami; zmanjša izločanje gonadotropinov; vstavi se v nožnico s spermicidom; prepreči ugnezditev, deluje do pet let.",
      "2, 4, 1, 3", ""),
    K(PP, 1, "Povežite ukrep (1 stisnemo nosnici, glava naprej, 2 pritisk na a. carotis, 3 pritisk na a. femoralis, 4 pritisk na a. brachialis): krvavitev iz stegna; iz vratu; iz podlakti; epistaksa.", "3, 2, 4, 1", ""),
    K(PP, 1, "Razvrstite poškodovance (1 najprej): opeklina obraza; odrgnina komolca; zaprti zlom podlaktnice.", "1, 3, 2", "Opeklina obraza lahko pomeni tudi opeklino dihalnih poti."),
    K(ZA, 1, "Kdaj ne merimo temperature timpanično?", "pri vnetju ali poškodbi ušesa (predrt bobnič, krvavitev)", ""),
    K(ZA, 1, "Kako imenujemo bilanco, ko pacient zaužije več, kot izloči?", "pozitivna bilanca tekočine", ""),
    K(ZA, 1, "Kaj je halitoza?", "slab zadah iz ust", ""),
    K(INT, 1, "Na sliki so svetleje obarvani vsi štirje udi. Poimenujte njihovo popolno ohromitev.", "tetraplegija", ""),
    K(ZO, 1, "Dveletnik v bolnišnici odklanja nego, joka, išče starše, je nezaupljiv in boječ. Kako imenujemo ta odziv?", "psihični hospitalizem", ""),
    K(STA, 1, "Naštejte starostne spremembe kože (tri).", "tri od: zgubana ohlapna koža, pigmentna znamenja, manj podkožnega maščevja, tanjša in suha koža, manj dlak na običajnih mestih", ""),
    K(PP, 1, "Naštejte kontraindikacije za ročno varovanje vratne hrbtenice (tri).", "tri od: velik odklon glave od fiziološke drže, odpor proti premikanju, krč vratnih mišic, več bolečine ob premiku, nevrološki izpadi ob premiku, ogrožena dihalna pot", "V teh primerih glavo stabiliziramo v položaju, v katerem jo najdemo."),
    K(POS, 1, "Predpisanih je 10 mg, v 5-ml viali je 25 mg. Koliko ml pripravite?", "2 ml", [(None, "25 mg v 5 ml je 5 mg/ml"), (None, "10 : 5 = 2 ml")]),
]

DEL2 = [
    S("Oteženo dihanje", [ZA], "Pacient je sprejet v bolnišnico in oteženo diha.", [
        P(1, "Kaj opazujemo pri dihanju (tri)?", "tri od: frekvenca, ritem, globina, motnje dihanja", ""),
        P(1, "Naštejte znake oteženega dihanja (tri).", "tri od: dispneja, tesnoba in tiščanje v prsih, dušenje, tahipneja, plitvo dihanje, dihanje s pomožnimi mišicami, cianoza, hipoksija, stridor", ""),
        P(2, "Opišite intervencije (pet).",
          "pet od: opazujemo dihanje in SpO2; mikroklima; sedeči ali polsedeči položaj; veliko mlačne tekočine; manjši obroki; čiščenje nosu in ust, aspiracija; dihalne vaje in gibanje; pomoč pri izkašljevanju; inhalacije; kisik; VF; dokumentiranje", ""),
    ]),
    S("Hranjenje", [ZA], "Pacient potrebuje pomoč pri hranjenju in pitju.", [
        P(1, "Katere so posledice nepravilnega prehranjevanja (tri)?", "tri od: podhranjenost, kaheksija, debelost, prebavne motnje, bolezni in slabša odpornost, bolečine v trebuhu, nemir, utrujenost", ""),
        P(1, "Naštejte načine enteralnega hranjenja (tri).", "tri od: per os, po nazogastrični ali nazoduodenalni sondi, po gastrostomi, po jejunostomi", ""),
        P(2, "Kaj ugotovimo pred hranjenjem (pet)?",
          "pet od: prehranjenost in samooskrba; prehranske navade in razvade; način hranjenja; zobje in proteza; dieta in konsistenca; alergije; vid in tresenje rok; krvni sladkor pri diabetiku; ali mora biti tešč ali ima karenco; omejitev tekočine; zdravila ob obroku; motnje požiranja", ""),
    ]),
    S("Zlom reber brez premika", [PP], "Pacient ima zlom reber brez premika.", [
        P(1, "Katera sta značilna znaka (dva)?", "dva od: močna bolečina, ki se poveča pri dotiku, dihanju in kašlju, plitvo dihanje, dispneja, hematom", ""),
        P(2, "Katere ukrepe izvedemo (pet)?", "pet od: varnost in mehanizem; začetna ocena in hitri travmatološki pregled; 112; polsedeči položaj; roko na poškodovani strani imobiliziramo s trikotno ruto; VF in opazovanje; prevoz v bolnišnico", ""),
        P(1, "Naštejte zaplete (tri).", "tri od: pnevmotoraks, hematotoraks, udarnina pljuč, poškodba jeter, ledvic ali vranice, šok", ""),
    ]),
    S("Infuzija in flebitis", [POS], "Pri pacientu z infuzijo se je razvil flebitis.", [
        P(2, "Opišite intervencije pri pacientu z infuzijo (pet).",
          "pet od: pravila varne aplikacije; uravnavamo pretok; opazujemo vbodno mesto; menjavamo tekočino in sistem; VF in počutje; prepoznavamo zaplete; bilanca; nadzor črpalk; odstranimo kanilo, ko ni več potrebna; dokumentiramo", ""),
        P(1, "Naštejte znake flebitisa (tri).", "tri od: bolečina nad kanilo, toplejša koža, trda zadebeljena vena, upočasnjen pretok, oteklina in rdečina", ""),
        P(1, "Kako ukrepamo ob zapletih (dva)?", "dva od: takoj ustavimo pretok, obvestimo diplomirano medicinsko sestro ali zdravnika, dokumentiramo", ""),
    ]),
    S("Možganska kap", [INT], "Pacient se zdravi zaradi možganske kapi.", [
        P(2, "Opišite razliko med ishemično in hemoragično kapjo.", "ishemična: zapora arterije, ki prehranjuje del možganov; hemoragična: krvavitev v možgane", ""),
        P(2, "Naštejte znake (pet).", "pet od: hemipareza ali hemiplegija, povešena polovica obraza, afazija, motnje pisanja in računanja, disfagija, inkontinenca, motnje zavesti, motnje vida, motnje ravnotežja, glavobol, vrtoglavica, bruhanje", ""),
    ]),
    S("Lymska borelioza", [VAR, INT], "Gospod je po prihodu iz gozda na nadlahti opazil klopa.", [
        P(1, "Kako se prenaša lymska borelioza?", "z vbodom okuženega klopa (transmisivno)", ""),
        P(1, "Opišite značilno spremembo na koži.", "rdečina, ki se postopno veča, na sredini bledi in dobi obliko obroča, ki se širi navzven (erythema migrans)", ""),
        P(1, "Opišite preventivne ukrepe (tri).", "tri od: izogibamo se območjem s klopi, svetla oblačila z dolgimi rokavi in hlačnicami, pokrivalo, repelenti, po vrnitvi pregledamo kožo in lasišče, se oprhamo, zamenjamo oblačila", ""),
        P(1, "Opišite odstranitev klopa (dva).", "dva od: s pinceto ga primemo ob koži in izvlečemo, čim prej in v celoti, mesto razkužimo, opazujemo ga vsaj mesec dni", ""),
    ]),
    S("Padec porodne teže", [ZO], "Novorojenček je star 3 dni.", [
        P(1, "Za koliko odstotkov upade porodna teža?", "za 7 do 10 %", ""),
        P(1, "Naštejte vzroke (dva).", "dva od: izločanje mekonija, izločanje urina, premajhen vnos tekočine", ""),
        P(1, "Kako pri tehtanju preprečimo padec (dva)?", "dva od: otroka ves čas nadzorujemo in se ne obrnemo stran, roke držimo tik nad otrokom, počakamo, da se umiri", ""),
    ]),
    S("Vnetje srednjega ušesa", [ZO], "Dveletni otrok ima vnetje srednjega ušesa.", [
        P(2, "Naštejte znake (pet).", "pet od: huda kljuvajoča bolečina, občutljivost uha na dotik, vročina, nemir, prijemanje za uho, odklanjanje hrane, nespečnost, kihanje, kašelj, vnete oči, slabši sluh, izcedek iz ušesa po predrtju bobniča", ""),
        P(1, "Opišite intervencije za obvladovanje bolečine.", "analgetik po naročilu zdravnika in lokalno gretje ušesa", ""),
    ]),
]
