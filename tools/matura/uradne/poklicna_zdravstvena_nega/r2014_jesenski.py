# Zdravstvena nega, poklicna matura, jesenski rok 2014 (P142-S301-1-1 in 1-2, 1. september 2014). Naloge RIC, rešitve po
# navodilih za ocenjevanje P142-S301-1-3; razlage so naše. Do leta 2019 je izpit imel dve izpitni poli.
LETO, ROK = 2014, "jesenski"
DATUM = "ponedeljek, 1. september 2014"
MINUT = (40, 60)
TOCKE = (30, 30)
RIC = {
    "pola1": "https://www.ric.si/mma/p142-s301-1-1/2015100813264800/?m=1444303608",
    "pola2": "https://www.ric.si/mma/p142-s301-1-2/2015100813264986/?m=1444303609",
    "ocenjevanje": "https://www.ric.si/mma/p142-s301-1-3/2015100813265070/?m=1444303610",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

POLA1 = [
    M(KIR, "Katera trditev je pravilna?", ["Cistostoma je odprtina na trebušni steni, skozi katero je v sečni mehur vstavljen kateter.", "Urostoma je odprtina s cevko v ledvico.",
                                          "Nefrostoma je odprtina, skozi katero je sečevod preusmerjen na trebušno steno.", "Ileostoma je odprtina za odtekanje urina."], "A",
      "B opisuje nefrostomo, C urostomo; ileostoma je na tankem črevesu in izloča blato."),
    M(ZA, "Pacientova temperatura je 34,8 °C. Kako ukrepamo?", ["Izmerimo temperaturo in damo antipiretike.", "Ogrevamo ga postopoma (topel prostor, topla oblačila, topli napitki).",
                                                              "Ogrevamo ga neposredno z grelnimi telesi.", "Ogrevamo ga v vroči kopeli."], "B",
      "Hitro ogrevanje razširi žile v koži; hladna kri z okončin steče k srcu in lahko povzroči motnje ritma, tlak pa pade."),
    M(POS, "S katero preiskavo ugotavljamo kri v blatu?", ["Koprokultura.", "Hemokultura.", "Hemogram.", "Hematest."], "D", "Koprokultura išče bakterije v blatu, hemokultura v krvi."),
    M(INT, "Kako hranimo pacienta z motnjami požiranja?", ["Samo parenteralno.", "Le s tekočino.", "S tekočo hrano v sedečem položaju.", "Z gosto hrano v sedečem položaju."], "D", "Pri motnjah požiranja damo gostejšo (zgoščeno) hrano v sedečem položaju, ker redka tekočina laže zaide v dihala (aspiracija)."),
    M(POS, "V kateri položaj namestimo pacienta za klistir? (A kolensko-prsni položaj, B na hrbtu s pokrčenimi koleni, C ginekološki položaj z nogami v opornicah, D na levem boku z pokrčeno zgornjo nogo)",
      ["A.", "B.", "C.", "D."], "D", "Na sliki D je levi bočni (Simsov) položaj; tako tekočina sledi poteku danke in esastega črevesa."),
    M(ZO, "Kaj je značilno za gibalni razvoj otroka v tretjem mesecu?", ["Glavico že dvigne od podlage.", "Sedi ob opori.", "Plazi se po vseh štirih.", "Sam se obrne s trebuha na hrbet."], "A",
      "Sedenje ob opori in obračanje pridejo okoli 5.–6. meseca, plazenje pozneje."),
    M(ZO, "Kakšna prehrana je priporočljiva za predšolskega otroka z obstipacijo?", ["Bogata z beljakovinami in ogljikovimi hidrati.", "Z vlakninami in omejeno tekočino.", "Sveže sadje, zelenjava in polnovredna žita.", "Rehidracijska raztopina, čaj iz suhih borovnic."], "C",
      "Vlaknine potrebujejo dovolj tekočine; borovnice zapirajo."),
    M(ZA, "Kaj je negativna bilanca tekočin?", ["Vnos in izločanje sta enaka.", "Vsa zaužita tekočina.", "Pacient zaužije več, kot izloči.", "Pacient v 24 urah izloči več tekočine, kot je je zaužil."], "D", "Negativna bilanca tekočin pomeni, da pacient v 24 urah izloči več tekočine, kot je vnese."),
    M(ZA, "Kakšna prehrana je primerna za pacienta z razjedo zaradi pritiska?", ["Bogata z beljakovinami in maščobami.", "Bogata z ogljikovimi hidrati in vitamini.", "Bogata z beljakovinami, vitamini in dovolj tekočine.", "Bogata z vitamini, maščobami in tekočino."], "C",
      "Beljakovine so gradivo za novo tkivo, vitamin C in cink pospešujeta celjenje."),
    M(PP, "Poškodovanec je zaradi obsežne krvavitve v šoku. V kateri položaj ga namestimo?", ["Stabilni bočni.", "Na hrbet z dvignjenimi nogami.", "Polsedeči.", "Na hrbet z dvignjeno glavo."], "B", "Pri šoku zaradi krvavitve poškodovanca položimo na hrbet z dvignjenimi nogami, da se več krvi vrne k srcu in možganom."),
    M(KIR, "Kaj je splošna anestezija?", ["Začasna nezavest pod nadzorom anesteziologa; pacient ne čuti bolečine in ne zaznava dogajanja.", "Pacient je pri zavesti, anestetik se vbrizga ob velike živce.",
                                         "Pacient je pri zavesti, anestetik se vbrizga v operativni predel.", "Kombinacija lokalne in področne anestezije."], "A", "B je področna (regionalna), C lokalna anestezija."),
    M(VAR, "Znaki meningitisa so", ["vročina, glavobol, zaprtje, eritem.", "nizka temperatura, povečan apetit, glavobol.", "otrdelost vratu, bruhanje, fotofobija, močan glavobol.", "glavobol, bruhanje, tenezem, hiperaktivnost."], "C",
      "Vnete možganske ovojnice se ob sklonu glave raztegnejo in bolijo, zato je tilnik trd."),
    K(ZA, 1, "Povežite (1 hitro površinsko dihanje, 2 bradipneja, 3 tahipneja, 4 plitvo počasno dihanje): dihanje nad 20/min; hiperventilacija; hipoventilacija; dihanje pod 12/min.", "3, 1, 4, 2", ""),
    K(ZA, 1, "Povežite (1 hematurija, 2 anurija, 3 poliurija, 4 oligurija): ni urina; 100–400 ml na dan; nad 2000 ml na dan; kri v urinu.", "2, 4, 3, 1", ""),
    K(INT, 1, "Povežite (1 monoplegija, 2 tetraplegija, 3 hemiplegija, 4 paraplegija): popolna ohromelost nog; polovice telesa; ene okončine; vseh okončin.", "4, 3, 1, 2", ""),
    K(POS, 1, "Povežite (1 torakoskopija, 2 laringoskopija, 3 mediastinoskopija, 4 bronhoskopija): prostor med pljučnima kriloma; sapnik in sapnice; žrelo in grlo; pljučna površina in plevra.", "3, 4, 2, 1", ""),
    K(INT, 1, "Povežite (1 stenokardija, 2 cianoza, 3 palpitacija, 4 edemi): otekline gležnjev; bolečina za prsnico v levo roko; modrikasta koža; občutek nenavadnega bitja srca.", "4, 1, 2, 3",
      "Stenokardija je drugo ime za angino pektoris."),
    K(KIR, 1, "Povežite (1 rekonstrukcija, 2 amputacija, 3 rehabilitacija, 4 transplantacija): povrnitev v prvotno stanje; prenovitev poškodovanega organa; odstranitev uda; presaditev organa.", "3, 1, 2, 4", ""),
    K(ZO, 1, "Povežite (1 evocirani potenciali, 2 test Apgar, 3 sednost, 4 prematurus): vnetje kožnih gub; nedonošenček; ocena vitalnosti; pregled sluha.", "3, 4, 2, 1",
      "Pri evociranih potencialih merijo odziv možganov na zvok; tako preverijo sluh tudi pri novorojenčku."),
    K(INT, 1, "Povežite dieto (1 hipertenzija, 2 diabetes, 3 žolčni kamni, 4 celiakija): brez glutena; manj soli in maščob; manj maščob in enostavnih ogljikovih hidratov; brez rumenjaka in težke hrane.", "4, 1, 2, 3", ""),
    K(ZO, 1, "Povežite (1 otitis media, 2 patološka zlatenica, 3 pljučnica, 4 temenice): nega lasišča; merjenje saturacije; gretje ušes; fototerapija.", "4, 3, 1, 2", ""),
    K(PP, 1, "Razvrstite korake kompresijske obveze (1 najprej): preverimo pulz, toploto in barvo kože; položimo sterilno gazo in trdo zvit povoj; pritisnemo na arterijo med rano in srcem; imobiliziramo ud; s krožnimi zavoji pritrdimo gazo in povoj.",
      "5, 2, 1, 4, 3", "Najprej ustavimo krvavitev s pritiskom, nato naredimo obvezo, na koncu preverimo, da ni pretesna."),
    K(INT, 1, "Kaj je sideropenična anemija?", "slabokrvnost zaradi pomanjkanja železa", ""),
    K(VAR, 1, "Naštejte lokalne neželene učinke po cepljenju (dva).", "dva od: rdečina, oteklina, bolečina na mestu vboda", ""),
    K(VAR, 1, "Kateri je najpomembnejši ukrep za preprečevanje prenosa okužb s stikom?", "higiena rok (umivanje in razkuževanje)", ""),
    K(POS, 2, "Naštejte štiri mogoče zaplete bronhoskopije.", "štiri od: krvavitev, perforacija, pnevmotoraks, okužba, hipoksija, aritmija, šok, bolečina", "Za štiri 2 točki, za tri ali dve 1 točka."),
    K(PP, 2, "Naštejte načine ustavljanja krvavitve v prvi pomoči (štiri).", "pritisk na krvaveče mesto, pritisk na področno arterijo med rano in srcem, kompresijska obveza, Esmarchova preveza", "Za štiri 2 točki, za tri ali dve 1 točka."),
    K(VAR, 1, "Katero masko uporabimo pri pacientu s tuberkulozo v aerogeni izolaciji?", "respirator (FFP2 ali FFP3)", "Kirurška maska ne zadrži drobnih aerosolnih delcev."),
]

POLA2 = [
    S("Kolostoma", [KIR], "Pacient ima kolostomo.", [
        P(1, "Kaj je kolostoma?", "kirurško narejena odprtina na debelem črevesu, speljana na trebušno steno, skozi katero pacient izloča blato", ""),
        P(1, "Kateri so mogoči zapleti (tri)?", "tri od: edem, hematom, nekroza stome, ukleščenje, fistula, pogreznitev, stenoza ali prolaps stome, parastomalna kila, dermatitis, absces, krvavitev, alergija na lepilo, poškodba stome", ""),
        P(2, "Katere intervencije izvajamo (štiri)?", "štiri od: psihična podpora, učenje nege (stomaterapevt), primerna prehrana brez napenjajoče in močno začinjene hrane, prhanje je mogoče tudi brez vrečke, nega kože okoli stome, menjava in praznjenje vrečke, opazovanje izločka in zapletov, udobna oblačila, izogibanje dvigovanju težkih bremen",
          "Za štiri 2 točki, za tri 1 točka. Napor poveča pritisk v trebuhu in s tem nevarnost kile ob stomi."),
    ]),
    S("Zapleti negibljivosti", [STA, ZA], "Starejša pacientka je zaradi negibljivosti ogrožena za zastojno pljučnico.", [
        P(1, "Naštejte druge najpogostejše zaplete negibljivosti (dva).", "dva od: razjeda zaradi pritiska, tromboza, kontrakture", ""),
        P(2, "Opišite štiri intervencije za preprečevanje zastojne pljučnice.", "štiri od: dihalne vaje, razgibavanje, spreminjanje položaja, dovolj tekočine, primerna mikroklima, vitalne funkcije, vibromasaža in inhalacije, pomoč pri izkašljevanju", "Za štiri 2 točki, za tri 1 točka."),
    ]),
    S("Stomatitis pri citostatikih", [INT], "Pacient na citostatikih ima rdečo in oteklo ustno sluznico s posameznimi razjedami, pekočo bolečino in težave pri žvečenju in požiranju.", [
        P(1, "Kateri neželeni učinek je izražen?", "stomatitis (2. stopnje)", ""),
        P(2, "Naštejte šest drugih neželenih učinkov citostatikov.", "šest od: slabost, bruhanje, okvare drugih sluznic (ezofagitis, enterokolitis), neješčnost, motnje okusa, driska, zavora kostnega mozga (levkopenija, trombocitopenija, anemija), izpadanje las, spremembe kože, nevropatija, vročina, okvare ledvic, srca in jeter, vpliv na spolne žleze, alergije",
          "Za šest ali pet 2 točki. Citostatiki uničujejo hitro deleče se celice, zato najbolj prizadenejo sluznice, kostni mozeg in lasne mešičke."),
        P(2, "Katere intervencije izvajamo (pet)?", "pet od: čiščenje ust po vsakem obroku in izpiranje med obroki, mehka ščetka in otroška pasta, v 3. in 4. stopnji le vatirane palčke, izpiranje z žajbljevim in kamiličnim čajem (na 2 uri), antiseptične pastile, vazelin za ustnice, mehka nedražeča hrana, zdravila po naročilu, nitkanje le ob normalnih trombocitih, dnevna ocena ust",
          "Za pet 2 točki, za štiri ali tri 1 točka."),
    ]),
    S("Arterijska krvavitev", [PP], "V delovni nesreči delavec močno krvavi iz rane na podlakti; kri je svetlo rdeča in brizga v pulzirajočem curku.", [
        P(1, "Poimenujte poškodbo.", "arterijska krvavitev (iz rane na levi podlakti)", "Na izpitu je bila poškodba prikazana na sliki."),
        P(2, "Opišite ukrepe prve pomoči (šest).", "šest od: varnost, ocena stanja, pritisk na arterijo med rano in srcem ali na rano, kompresijska obveza, ruta pestovalnica, odstranitev nakita in opazovanje prstov, hrbtni položaj z dvignjenimi nogami, klic 112, pokrijemo in pomirimo, opazovanje in vitalne funkcije, prevoz",
          "Za šest 2 točki, za pet ali štiri 1 točka."),
        P(2, "Naštejte znake šoka (pet).", "pet od: bledica, hladen znoj, hiter slabo tipljiv pulz, hitro plitvo dihanje, nizek tlak, akrocianoza, apatija, strah, nemir, zvonjenje v ušesih, temnenje pred očmi, manj urina",
          "Za pet 2 točki, za štiri ali tri 1 točka."),
    ]),
    S("Možganska kap: izločanje in hranjenje", [INT, STA], "Pacient ima po možganski kapi levostransko hemiplegijo; požiralni refleks je ohranjen, a se mu pogosto zaletava. Ima inkontinenco urina in blata.", [
        P(1, "Katera sta najpogostejša vzroka možganske kapi?", "ishemija zaradi krvnega strdka (embolija) in možganska krvavitev", ""),
        P(2, "Opišite štiri intervencije pri izločanju in odvajanju.", "štiri od: poostrena anogenitalna nega, opazovanje izločkov, zaščita kože, primeren pripomoček za inkontinenco, psihična podpora, preprečevanje zaprtja", "Za štiri 2 točki, za tri 1 točka."),
        P(2, "Opišite pet intervencij pri prehranjevanju in pitju.", "pet od: gosta hrana, sedeči ali polsedeči položaj, dieta, po naročilu NGS, preverimo temperaturo, dovolj časa in mir, hrano opišemo in postavimo, da jo vidi in vonja, hranimo počasi z majhnimi zalogaji, hranimo z zdrave strani (žlica na zdravo ustnico), preverimo, da hrana ni zastala, po obroku sedi pol ure, spodbujamo samostojnost s prilagojenim priborom, tekočino po žlici, kozarcu ali cevki",
          "Za pet 2 točki, za štiri ali tri 1 točka."),
    ]),
    S("Gastritis", [INT], "32-letna pacientka se zdravi zaradi gastritisa.", [
        P(1, "Naštejte tri znake gastritisa.", "tri od: slabost, neješčnost, zadah, obložen jezik, bruhanje, slabo počutje, bolečine ali tiščanje v želodcu, zgaga, neprenašanje mastne hrane", "Za tri ali dve 1 točka."),
        P(2, "Opišite štiri intervencije.", "štiri od: zaščita sluznice v akutni fazi, 24–36 ur post z veliko tekočine, majhni nedražeči obroki, temeljito žvečenje, mirovanje, izogibanje stresu, alkoholu in težki hrani, po naročilu gretje, analgetiki, spazmolitiki, antiemetiki in nadomeščanje tekočine",
          "Za štiri ali tri 2 točki, za dve 1 točka."),
    ]),
    S("Bronhialna astma in pršice", [ZO], "Šestletni otrok z astmo je alergičen na pršico; ima pogoste napade težkega dihanja, tiščanje v prsih in piskanje ter se boji napadov.", [
        P(1, "Naštejte tri znake astme.", "tri od: kašelj, težko dihanje, stiskanje v prsih, otežen izdih s piskanjem, tesnoba in strah, slabo počutje", ""),
        P(2, "Naštejte štiri negovalne probleme.", "štiri od: življenjska ogroženost zaradi motenj dihanja, spremenjena barva kože, motnje spanja, strah pred zadušitvijo in ponovnim napadom, slabša samozavest, nevarnost poslabšanja ob alergenih in okužbah, naveličanost zaradi terapije, okrnjeni socialni stiki, omejitve pri živalih, opremi in prostem času",
          "Za štiri ali tri 2 točki, za dve 1 točka."),
        P(2, "Kakšna navodila damo glede bivalnega prostora (štiri)?", "štiri od: preprosto opremljena spalnica, ki se lahko pogosto čisti, okna brez zaves, tla brez preprog (parket, laminat), usnjene sedežne garniture, pogosto zračenje vsaj pol ure, posteljnina pranje pri 60 °C vsaj enkrat na teden, posebne prevleke za vzmetnico in blazine, plišaste igrače prati in zamrzniti, prostor ne sme biti vlažen, sesalnik s HEPA ali vodnim filtrom",
          "Za štiri 2 točki, za tri 1 točka. Pršice živijo v prahu in tekstilu in jih pri 60 °C ali zamrzovanju uničimo."),
    ]),
]
