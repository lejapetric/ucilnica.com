# Zdravstvena nega, poklicna matura, zimski rok 2025 (P253-S301-1-1, 3. februar 2026). Naloge RIC, rešitve po
# navodilih za ocenjevanje P253-S301-1-3; razlage so naše. Slika pri 29. nalogi je opisana z besedilom.
LETO, ROK = 2025, "zimski"
DATUM = "torek, 3. februar 2026"
MINUT = 110
TOCKE = (35, 35)
RIC = {
    "pola": "https://www.ric.si/mma/P253-S301-1-1.pdf/2026041007521231/?m=1775800332",
    "ocenjevanje": "https://www.ric.si/mma/P253-S301-1-3.pdf/2026041007492952/?m=1775800169",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

DEL1 = [
    M(INT, "Katere aktivnosti zdravstvene nege izvajamo pri pacientu s hipoksijo?", [
        "Merimo vitalne funkcije in pulzno oksimetrijo, po naročilu apliciramo kisik, dvignemo vzglavje in uredimo mikroklimo.",
        "Merimo vitalne funkcije in oksimetrijo, opazujemo počutje, namestimo ga v Trendelenburgov položaj in apliciramo bronhodilatatorje.",
        "Merimo vitalne funkcije in oksimetrijo, noge povijamo s kompresijskim povojem in ga namestimo v Simsov položaj.",
        "Merimo vitalne funkcije in oksimetrijo, namestimo ga v polbočni položaj, svetujemo varovalno dihanje in uredimo mikroklimo."], "A",
      "Pri pomanjkanju kisika pomagata kisik in dvignjeno vzglavje (lažje dihanje); Trendelenburgov položaj dihanje oteži."),
    M(ZA, "Katere ukrepe izvajamo pri enteralno hranjenem pacientu s povečanim rezidualnim volumnom?", ["Začnemo ga hraniti per os.", "Povečamo vnos hrane.", "Ob obroku apliciramo več tekočine.", "Ne hranimo ga, posvetujemo se z zdravnikom."], "D",
      "Velik ostanek pomeni, da se želodec ne prazni; z nadaljnjim hranjenjem bi tvegali bruhanje in aspiracijo."),
    M(VAR, "Katera pravila upoštevamo za varno dvigovanje in premikanje pacienta?", [
        "Posteljo dvignemo, stojimo s široko razširjenimi stopali, pacienta primemo za pas in hlače ter ga prestavimo na voziček.",
        "Posteljo dvignemo, stojimo s prekrižanimi nogami, pacienta primemo pod pazduhami in ga povlečemo navzgor.",
        "Posteljo dvignemo, stojimo z rahlo razmaknjenimi stopali, pacienta držimo čim bliže sebi, gibi so enakomerni.",
        "Posteljo dvignemo, stopala imamo tesno skupaj, pacienta držimo blizu in ga premikamo s silo rok."], "C",
      "Rahlo razmaknjena stopala dajo stabilno oporo, breme blizu telesa najmanj obremeni hrbtenico; vlečenje pod pazduhami poškoduje ramena."),
    M(ZA, "Kaj je insomnia?", ["Med spanjem večkrat za kratek čas preneha dihati.", "Težko zaspi, se ponoči prebuja in ne more takoj zaspati nazaj.",
                              "Čez dan zaspi ob neobičajnem času.", "Ponoči ima mravljinčenje v nogah."], "B", "Insomnia je nespečnost; A je apneja, C narkolepsija, D nemirne noge."),
    M(POS, "S katero punkcijo pridobimo plevralni punktat?", ["Z abdominalno.", "Z lumbalno.", "S torakalno.", "S punkcijo vene."], "C", "Plevra obdaja pljuča, do nje pridemo skozi prsno steno (toraks)."),
    M(PP, "Poškodovanka ima opeklino z elektriko nizke napetosti. Kako ukrepamo?", [
        "Z neprevodnim predmetom odstranimo kabel, ocenimo stanje, pokličemo 112, opeklino hladimo z ledom in sterilno oskrbimo.",
        "Primemo za kabel in ga izvlečemo iz vtičnice, ocenimo stanje, pokličemo 112, hladimo s hladno vodo.",
        "Zavarujemo kraj, električar izključi vod, ocenimo stanje in pokličemo 112.",
        "Izklopimo varovalko, ocenimo stanje, pokličemo 112, opeklino hladimo z opeklinsko oblogo z gelom in obvežemo."], "D",
      "Pri nizki napetosti tok najprej izklopimo; led poškoduje tkivo, kabla ne primemo. C velja za visoko napetost."),
    M(INT, "Kateri obrok je primeren za pacienta z gastritisom?", ["Bučna juha, rižota z zelenjavo in piščancem.", "Gobji golaž in gratinirane skutne palačinke.",
                                                                 "Kisla repa z ocvirki, ajdovi žganci in kranjska klobasa.", "Solata s piščancem na žaru, majonezni preliv, koruzni kruh."], "A",
      "Pri gastritisu je hrana lahko prebavljiva, nemastna in nekisla."),
    M(STA, "Katere športne dejavnosti odsvetujemo pri osteoporozi?", ["Hoja, kolesarjenje, šah.", "Smučanje, drsanje, tenis.", "Pohodništvo, ples, balinanje.", "Plavanje, počasen tek, pilates."], "B",
      "Odsvetujemo športe z velikim tveganjem padca in sunkovitimi obremenitvami, ker kosti hitro zlomijo."),
    M(ZO, "Kaj je značilno za Moorov refleks?", ["Čvrsto prime predmet v dlani.", "Ob obratu glave se roka in noga na isti strani iztegneta, na nasprotni skrčita.",
                                                "Ob dotiku podlage s stopali naredi korak.", "Ob hitrem kratkem spustu razširi roke in jih nato sklene v objem."], "D", "A je prijemalni, B tonični vratni, C refleks hoje."),
    M(ZO, "Kateri obrok je primeren za predšolskega otroka s celiakijo?", ["Ričet s prekajenim mesom, prekmurska gibanica.", "Kisla repa s koruznimi žganci, sadni kompot.",
                                                                        "Piščančja obara s pirinimi cmočki, vaniljev puding.", "Ječmenova rižota z grahom, palačinke s čokolado."], "B",
      "Pri celiakiji ne sme glutena (pšenica, ječmen, pira, rž); koruza ga ne vsebuje."),
    M(KIR, "Pri kateri infekcijski bolezni se značilno pojavi otrpel tilnik?", ["Pri gnojnem meningitisu.", "Pri lajmski boreliozi.", "Pri hepatitisu D.", "Pri influenci."], "A",
      "Otrpel tilnik je znak draženja možganskih ovojnic."),
    M(STA, "Katere spremembe sečil se značilno pojavijo pri starostniku?", [
        "Poveča se sečni mehur, zmanjša se prostata, zapiralke postanejo ohlapne.", "Poveča se delovanje ledvic, zapiralke ohlapne, poveča se mehur.",
        "Zmanjša se delovanje ledvic, zmanjša se sečni mehur, poveča se prostata.", "Zmanjša se sečni mehur, zapiralke ohlapne, zmanjša se prostata."], "C",
      "Ledvice delujejo slabše, mehur ima manjšo prostornino, pri moških se prostata povečuje."),
    K(ZA, 2, "DA ali NE? (1) Delirij je lahko znak zelo hude dehidracije. (2) Negativna bilanca tekočin je, ko pacient zaužije več tekočine, kot je izloči. "
             "(3) Pacient z disfagijo naj po hranjenju vsaj pol ure ostane v sedečem položaju. (4) Enteralno hranjenje je hranjenje po centralnem venskem katetru.",
      "DA, NE, DA, NE", "Pri negativni bilanci pacient izloči več, kot prejme; hranjenje po venskem katetru je parenteralno, enteralno poteka po prebavilih."),
    K(ZA, 2, "DA ali NE? (1) Pacient z ileostomo naj uživa manj tekočine. (2) Miserere je bruhanje blata pri zapori črevesa. (3) Ob krvavitvi iz zgornjih prebavil je blato črno (melena). "
             "(4) Pacient z diarejo naj uživa veliko vlaknin.", "NE, DA, DA, NE", "Pri ileostomi izgublja veliko tekočine, zato mora piti več; pri driski vlaknine odsvetujemo."),
    K(INT, 1, "Povežite (1 sistola, 2 diastola, 3 asistolija, 4 ekstrasistola): raztezanje srca; predčasni udarci z daljšo pavzo; krčenje srca; prenehanje krčenja srca.", "2, 4, 1, 3", ""),
    K(ZA, 1, "Povežite (1 arterijska hipertenzija, 2 arterijska hipotenzija, 3 hipertermija, 4 hipotermija): glavobol, bolečine v mišicah, žeja, znojenje, rdeča koža, lesk oči; "
             "glavobol, zvonjenje v ušesih, vrtoglavica, vročinski navali, rdečica obraza; počasni gibi, zaspanost, zmedenost, padec temperature jedra; omotica, žeja, temnjenje pred očmi, hladna bleda koža.",
      "3, 1, 4, 2", ""),
    K(ZA, 1, "Povežite (1 poliurija, 2 polakisurija, 3 anurija, 4 oligurija): 100 do 400 ml urina v 24 urah; pogosto uriniranje v majhnih količinah; ni izločanja urina; več kot 2000 ml v 24 urah.", "4, 2, 3, 1", ""),
    K(ZA, 1, "Povežite ukrep z zapletom (1 venska tromboza, 2 razjeda zaradi pritiska, 3 kontrakture, 4 zastojna pljučnica): ocena po Nortonovi in obračanje; razgibavanje in fiziološka lega; "
             "kompresijsko povijanje nog in zgodnje vstajanje; čiščenje dihalnih poti, spreminjanje položaja in hidracija.", "2, 3, 1, 4", ""),
    K(KIR, 1, "Povežite (1 hematom, 2 hemostaza, 3 hematemesis, 4 hemoptiza): izlitje krvi v tkiva zaradi poškodbe kapilar; penasta izkašljana kri; zaustavljanje zunanje krvavitve; izbruhana kri.", "1, 4, 2, 3",
      "Kri iz pljuč je svetla in penasta, izbruhana je lahko temna kot kavna usedlina."),
    K(INT, 1, "Povežite (1 primarni tumor, 2 benigni tumor, 3 maligni tumor, 4 metastaze): drugotna rakava rast na organih; nezločesta novotvorba; začetno žarišče zločeste novotvorbe; zločesta novotvorba.", "4, 2, 1, 3", ""),
    K(INT, 1, "Povežite (1 levkemija, 2 sideropenična anemija, 3 hiperglikemija, 4 hipoglikemija): bleda koža, utrujenost, krhki nohti, ragade v ustnih kotih; vročina, bledica, petehije, epistakse, povečane bezgavke; "
              "žeja, suha koža, poliurija, zadah po acetonu; lakota, tresenje, znojenje, tahikardija.", "2, 1, 3, 4", ""),
    K(KIR, 1, "Povežite (1 sekundarno celjenje, 2 primarno celjenje, 3 aktivna drenaža, 4 pasivna drenaža): deluje s podtlakom; robovi približani, brez izločka in vnetja; deluje s prostim padom; "
              "robovi razprti, celjenje dolgotrajnejše.", "3, 2, 4, 1", ""),
    K(POS, 1, "Razvrstite korake odvzema urina iz stalnega urinskega katetra (1–6): mesto odvzema enkrat razkužimo z alkoholnim zložencem; odvzemno mesto trikrat razkužimo; odstranimo nastavek za vakuumski odvzem; "
              "vstavimo nastavek v odvzemno mesto; pol ure pred odvzemom s stiščkom zapremo cevko na vrečki; v vakuumsko epruveto odvzamemo urin.", "6, 2, 5, 3, 1, 4",
      "Zapremo cevko, da se urin nabere; mesto trikrat razkužimo, vstavimo nastavek, odvzamemo, odstranimo nastavek in mesto še enkrat razkužimo."),
    K(PP, 1, "Razvrstite poškodovance (1 najprej): ugriz črne vdove; globoka ureznina na dlani; zvin zapestja.", "2, 1, 3", "Najprej zaustavimo krvavitev, nato ugriz (nadzor splošnega stanja), nazadnje zvin."),
    K(VAR, 2, "Naštejte štiri ostre infektivne odpadke.", "štiri od: injekcijske igle, skalpeli, lancete, britvice, igle infuzijskih sistemov, vijaki, noži, troakarji", ""),
    K(PP, 1, "Kaj preverimo pod mestom poškodbe pred imobilizacijo in po njej?", "dve od: pulz, občutljivost, gibljivost, barvo uda, oteklino, kapilarni povratek", "Imobilizacija ne sme stisniti žil ali živcev."),
    K(INT, 2, "Naštejte vrste pljučnice.", "pet od: virusna, bakterijska (bronhopnevmonija), aspiracijska, hipostatska (zastojna), bolnišnična, atipična, ventilatorska", "Za štiri ali pet 2 točki, za tri 1 točka."),
    K(ZO, 1, "Kateri hormon vpliva na krčenje maternice po porodu?", "oksitocin", ""),
    K(ZA, 2, "Na sliki (opis) so označena štiri mesta za merjenje pulza: vrat ob sapniku, notranja stran nadlakti, zapestje na palčni strani in podkolenska jama. Zapišite strokovna poimenovanja.",
      "arteria carotis, arteria brachialis, arteria radialis, arteria poplitea", ""),
    K(POS, 1, "Pacient ima predpisanih 200 mg zdravila, v 10-ml viali je 500 mg. Koliko ml pripravite?", "4 ml", [(None, "500 mg : 10 ml = 50 mg/ml; 200 : 50 = 4 ml")]),
]

DEL2 = [
    S("Povišana telesna temperatura", [ZA], "Pacientu je bila izmerjena telesna temperatura 38,9 °C.", [
        P(1, "Strokovno poimenujte izmerjeno vrednost.", "hipertermija (febris, pyrexia)", ""),
        P(1, "Za koliko utripov se pospeši pulz pri porastu temperature za 1 °C?", "za 8 do 12 utripov na minuto", ""),
        P(2, "Naštejte aktivnosti zdravstvene nege (pet).",
          "pet od: pogosto merimo temperaturo in vitalne funkcije, ponujamo tekočino, lahka hrana v manjših obrokih, opazujemo izločanje urina, higiena ust in telesa, menjava perila, primerna mikroklima brez prepiha, "
          "mir in počitek, antipiretiki po naročilu, ohlajanje po naročilu, dokumentiranje in obveščanje zdravnika", ""),
    ]),
    S("Higiena ustne votline", [ZA], "Pri pacientu je treba izvesti higieno ustne votline.", [
        P(2, "Zakaj je higiena ustne votline pomembna (pet razlogov)?",
          "pet od: zdravje zob in dlesni, nemoteno prehranjevanje, čista, vlažna in nepoškodovana sluznica, preprečevanje vnetij in okužb, preprečevanje ventilatorske pljučnice, odstranjevanje ostankov hrane in oblog, "
          "preprečevanje zobne gnilobe, osvežitev in preprečevanje zadaha, dobro počutje", ""),
        P(2, "Kaj opazujemo pri oceni ustne votline (pet)?",
          "pet od: ustnice, ustne kote, jezik in predel pod njim, sluznico, trdo in mehko nebo, dlesni, zobe, slino, zadah, spremembe (barva, obloge, razjede, krvavitve), protezo", ""),
    ]),
    S("Sinkopa", [PP], "Pri pacientu je ob prvem vstajanju prišlo do sinkope.", [
        P(1, "Razložite, kaj je sinkopa.", "Nenadna in kratkotrajna izguba zavesti zaradi zmanjšanega pretoka krvi skozi možgane, z zmanjšanim mišičnim tonusom; pacient ne vzdrži pokončne drže.", ""),
        P(2, "Naštejte simptome in znake (pet).",
          "pet od: omotica, slabost, temnjenje pred očmi, zvonjenje v ušesih, zehanje, oblivanje vročine, nemoč v udih, bledica, potenje, bradikardija, hipotenzija, omedlevica s padcem; traja do dve minuti, po njej oseba ni zmedena", ""),
        P(2, "Kako ukrepamo (pet)?",
          "pet od: ocenimo stanje; ob opozorilnih znakih naj se usede, počepne ali uleže; zavarujemo pred padcem; položimo ga vodoravno in dvignemo noge (ali glava med koleni pri sedenju); svež zrak in odpet ovratnik; "
          "ko je pri zavesti, kozarec vode; izmerimo tlak, sladkor in vitalne funkcije; pregledamo poškodbe pri padcu; dokumentiramo in obvestimo zdravnika", ""),
    ]),
    S("Odpust s kirurško rano", [KIR], "Pacient bo po operaciji odpuščen domov. Kirurška rana se celi per primam.", [
        P(2, "Naštejte dejavnike, ki vplivajo na celjenje rane (pet).",
          "pet od: starost, hidracija in prehranjenost, spremljajoče bolezni (sladkorna bolezen, rak, ateroskleroza, anemija, okužbe), prekrvavitev in oksigenacija, imunska odpornost, zdravila, velikost in lokacija rane, "
          "videz rane, oskrba in obloge, temperatura okolja, kajenje in alkohol, stres", ""),
        P(1, "Katere hranilne snovi so najpomembnejše za celjenje?", "beljakovine (ali vitamini, minerali)", "Beljakovine so gradivo za novo tkivo, vitamin C za kolagen, cink za delitev celic."),
        P(2, "Naštejte aktivnosti ob odpustu (pet).",
          "pet od: obvestimo pacienta in svojce, odstranimo venski kanal, pacient se obleče in vzame osebne stvari, izročimo vrednostne predmete s podpisom, uredimo dokumentacijo in odpustnico, "
          "ustna in pisna navodila za domačo oskrbo, odjavimo hrano, poskrbimo za prevoz, očistimo posteljno enoto", ""),
    ]),
    S("Citostatiki pri levkemiji", [INT], "Pacientka z levkemijo se zdravi s citostatiki.", [
        P(1, "Kaj je levkemija?", "krvni rak: v krvi se pojavijo rakave bele krvničke", ""),
        P(2, "Naštejte stranske učinke citostatikov (pet).",
          "pet od: okvare sluznic (stomatitis), slabost, bruhanje, neješčnost, motnje okusa, driska ali zaprtje, zavora kostnega mozga (levkopenija, trombocitopenija, anemija), alopecija, nevropatija, vročina, okvara organov, "
          "vpliv na spolne žleze, alergijska reakcija", "Citostatiki uničujejo hitro deleče se celice, zato prizadenejo sluznice, kostni mozeg in lasne mešičke."),
        P(2, "Naštejte aktivnosti pri driski zaradi citostatikov (pet).",
          "pet od: več tekočine, visokokalorična dieta v manjših obrokih, higiena rok, anogenitalna nega po vsakem odvajanju, osušitev in zaščita kože s kremo, bilanca tekočin, dnevno tehtanje, opazovanje blata, "
          "turgorja kože in sluznic, bolečin in krčev, vitalne funkcije, zdravila po naročilu, počitek, dokumentiranje", "Za strokovno sporen predlog (npr. vlaknine) največ 1 točka."),
    ]),
    S("Zunajmaternična nosečnost", [ZO], "Pacientka v 8. tednu nosečnosti je prišla na prvi pregled; ugotovljena je bila zunajmaternična nosečnost.", [
        P(2, "Kaj vključuje prvi pregled nosečnice (pet)?",
          "pet od: pregled dokumentacije, anamneza, telesna masa, vitalne funkcije, pregled konstitucije, hrbtenice in medenice, ginekološki pregled, laboratorijske preiskave urina in krvi, ultrazvok", ""),
        P(1, "Naštejte mesta zunajmaternične nosečnosti (tri).", "tri od: jajcevod, jajčnik, maternični vrat, trebušna mrena", "Najpogosteje se zarodek ugnezdi v jajcevodu."),
        P(1, "Naštejte znake (tri).", "tri od: povišan hCG, krvavitev iz nožnice, bolečine v spodnjem delu trebuha, zatrdlina ob jajcevodu ali jajčniku, potrditev z ultrazvokom", ""),
        P(1, "Naštejte zapleta (dva).", "dva od: ruptura jajcevoda, zarastline, odstranitev jajcevoda, zmanjšana plodnost, smrt matere ali zarodka", ""),
    ]),
    S("Zlatenica novorojenčka", [ZO], "Pri novorojenčku se je pojavila zlatenica.", [
        P(1, "Razložite, kaj je zlatenica.", "Koncentracija bilirubina v serumu je tako velika, da se koža, sluznice in beločnice obarvajo rumeno.", ""),
        P(1, "Zakaj je nevarna?", "Bilirubin lahko prestopi v možgane in jih okvari.", ""),
        P(1, "Naštejte načina zdravljenja (dva).", "dva od: fototerapija s fiberoptično blazinico, v grelni posteljici s svetilko, s posteljico Bilibed, izmenjalna transfuzija", ""),
    ]),
    S("Hemofilija", [ZO], "Štiriletni otrok ima hemofilijo.", [
        P(1, "Kaj je hemofilija?", "Podedovana motnja strjevanja krvi zaradi pomanjkanja ali zmanjšane aktivnosti koagulacijskega faktorja.", ""),
        P(2, "Naštejte znake (štiri).",
          "štiri od: spontane krvavitve in hematomi, hujše krvavitve po manjših poškodbah, modrice in otekline sklepov po manjših udarcih, boleče otekline mišic in sklepov, dolgotrajno krvavenje po posegih, kri v urinu in blatu, "
          "krvavitve iz nosu, bolečine", ""),
        P(1, "Kateri ukrep je pri izogibanju nevarnostim najpomembnejši?", "Otroka zavarujemo pred padci in poškodbami pri igri.", ""),
    ]),
]
