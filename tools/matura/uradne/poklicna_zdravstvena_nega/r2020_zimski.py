# Zdravstvena nega, poklicna matura, zimski rok 2020 (P203-S301-1-1, 3. februar 2021). Naloge RIC, rešitve po
# navodilih za ocenjevanje P203-S301-1-3; razlage so naše. Slika pri 25. nalogi je opisana z besedami.
LETO, ROK = 2020, "zimski"
DATUM = "sreda, 3. februar 2021"
MINUT = 100
TOCKE = (30, 30)
RIC = {
    "pola": "https://www.ric.si/mma/p203-s301-1-1-pdf/2021041113544707/?m=1618142087",
    "ocenjevanje": "https://www.ric.si/mma/p203-s301-1-3-pdf/2021041113544774/?m=1618142087",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

DEL1 = [
    M(ZA, "Kaj je značilno za sopor?", ["Prebudijo ga fiziološki dražljaji, odgovarja na preprosta vprašanja.", "Globoko spi, odziva se le na močne dražljaje, ne odgovarja.", "Ne odziva se na nobene dražljaje.", "Napačno doživlja okolje, tesnoba."], "B",
      "A je somnolenca, C koma, D delirij."),
    M(KIR, "Kako oskrbimo kolostomo, kadar je blato formirano?", ["Vrečko na izpust praznimo pri treh četrtinah.", "Vrečko praznimo pri dveh tretjinah.", "Zaprto vrečko menjamo, ko je polna do ene tretjine.", "Vrečko menjamo, ko je polna."], "C",
      "Pri formiranem blatu uporabljamo zaprte vrečke, ki jih zamenjamo, preden postanejo pretežke in odstopijo."),
    M(VAR, "Katero izolacijo izvajamo pri MRSA na koži?", ["Zaščitno.", "Kontaktno.", "Kapljično.", "Aerogeno."], "B", "Pri MRSA na koži izvajamo kontaktno izolacijo, ker se bakterija prenaša z dotikom."),
    M(POS, "S katero preiskavo ugotavljamo krvno sliko in število trombocitov?", ["Koprokultura.", "Hemokultura.", "Hematest.", "Hemogram."], "D", "Hematest je test na prikrito kri v blatu."),
    M(INT, "Katera hrana je primerna pri akutni levkemiji?", ["Puranji zrezek v naravni omaki, kuhan ohrovt, puding.", "Svinjska pečenka, pražen krompir, paradižnikova solata.", "Kislo zelje s klobaso, presna tortica.", "Rižota z morskimi sadeži, zelena solata, sveže sadje."], "A",
      "Ker je pacient dovzeten za okužbe, se izogiba surovi hrani; hrana naj bo lahka in toplotno obdelana."),
    M(INT, "Katere intervencije izvajamo pri cistitisu?", ["Veliko beljakovin, bilanca, gibanje.", "VF in diureza, drenaža, hlajenje trebuha.", "Omejimo tekočino, počitek, gretje trebuha.", "Merimo VF, opazujemo urin, ponudimo veliko tekočine."], "D",
      "Veliko tekočine izplakne bakterije iz sečil."),
    M(ZO, "Katere intervencije izvajamo pri pacientu z noricami?", ["Mrzli napitki, zaščitna izolacija.", "Tekoča hrana, kopanje v kadi.", "Kašasta hrana sobne temperature, večkrat na dan prhanje z mlačno vodo, lahka mehka oblačila.",
                                                                    "Ledeni napitki, groba brisača, kapljična izolacija."], "C", "Kopel v kadi lahko razširi okužbo mehurčkov; drgnjenje poškoduje kožo."),
    M(ZO, "Katere intervencije izvajamo pri dojenčku s sednostjo?", ["Antimikotik v usta, sladek čaj.", "Umivamo kožne gube, jih dobro osušimo, namažemo z mazilom, menjavamo položaje.",
                                                                     "Olje na lasišče in izčešemo.", "Raztopina v usta, hladen čaj, kašasta hrana."], "B", "A opisuje soor, C temenico, D stomatitis."),
    M(ZO, "Kaj je značilno za eksplozivno bruhanje?", ["Hitro, nenadno vračanje večje količine vsebine.", "Bruhanje, ki ga sproži otrok sam.", "Vračanje majhnih količin po hranjenju.", "Bruhanje s predhodno slabostjo."], "A", "B je ruminacija, C regurgitacija."),
    M(ZO, "Katere intervencije izvajamo pri nosečnici s preeklampsijo?", ["Hladni obkladki, uterotoniki.", "Živila z nizkim glikemičnim indeksom, nadzor glukoze.", "Antibiotik.",
                                                                          "Redno nadzira tlak, opravlja preiskave urina in krvi, pozorna je na edeme."], "D", "Preeklampsija se kaže s hipertenzijo, proteinurijo in edemi; B velja za gestacijski diabetes."),
    M(PP, "Kateri so znaki II. stopnje anafilaksije?", ["Generalizirana urtikarija, tahikardija, angioedem, stiskanje v prsih, slabost, bruhanje, bolečine v trebuhu, omotica.", "Urtikarija, bradikardija, nemir.",
                                                       "Urtikarija, hipotenzija, kolaps, nezavest, cianoza.", "Hripavost, stridor, hipertenzija, bradikardija."], "A", "C opisuje III. stopnjo z anafilaktičnim šokom."),
    K(ZA, 1, "Povežite (1 125/80 mm Hg, 2 150/90 mm Hg, 3 50 utripov/min, 4 110 utripov/min): tahikardija; normotenzija; bradikardija; hipertenzija.", "4, 1, 3, 2", ""),
    K(ZA, 1, "Povežite ukrep s stanjem (1 hipertermija, 2 ekspektoracija, 3 hipertenzija, 4 hipoksija): sedeči položaj, inhalacije, sputum; dvignemo vzglavje, saturacija, kisik; antipiretik, tekočina; manj soli in maščob, primerna teža.", "2, 4, 1, 3",
      "Ekspektoracija je izkašljevanje."),
    K(ZA, 1, "Povežite (1 funkcionalna, 2 med naporom, 3 prelivna, 4 popolna inkontinenca): ne pride do stranišča; pri kihanju, kašljanju; nepopolno zapiranje sfinktra zaradi poškodbe živcev; kapljanje pri zastoju v mehurju.", "1, 2, 4, 3", ""),
    K(POS, 1, "Povežite položaj (1 Fowlerjev, 2 Simsov, 3 ginekološki, 4 abdominalni preiskovalni): pregled ženskih spolnih organov; oteženo dihanje, bolezni srca; preiskave debelega črevesa; pregled trebuha.", "3, 1, 2, 4", ""),
    K(POS, 1, "Povežite (1 kolposkopija, 2 histeroskopija, 3 kolonoskopija, 4 gastroskopija): požiralnik, želodec, dvanajstnik; maternica; nožnica in maternični vrat; danka in debelo črevo.", "4, 2, 1, 3", "Hystera je maternica, kolpos nožnica."),
    K(INT, 1, "Povežite (1 arterijska hipertenzija, 2 akutni miokardni infarkt, 3 pljučnica, 4 angina pektoris): težka sapa, šumenje v ušesih, rdečica; bolečina, ki ob mirovanju in nitroglicerinu popusti; bolečina v prsih, vročina, kašelj; "
              "bolečina, ki ne mine.", "1, 4, 3, 2", ""),
    K(ZO, 1, "Povežite (1 fiziološki padec teže, 2 fiziološka anurija, 3 kazeozni verniks, 4 ikterus novorojenčka): bela sirasta snov na koži; po prvem uriniranju 24 ur ne urinira; rumena koža zaradi bilirubina; izločanje mekonija in urina ob majhnem vnosu.",
      "3, 2, 4, 1", "Novorojenček v prvih dneh izgubi do 10 % porodne teže."),
    K(ZO, 1, "Povežite (1 hipoglikemija, 2 vročinski krči, 3 dehidracija, 4 glomerulonefritis): vročina, obračanje oči, nehoteno izločanje, motnje zavesti; slab turgor, udrta mečava, oligurija; lakota, znojenje, tahikardija; vročina, oligurija, edemi, bledica.",
      "2, 3, 1, 4", ""),
    K(ZO, 1, "Povežite (1 koitus interuptus, 2 Billingsova metoda, 3 simptotermalna metoda, 4 laktacijska amenoreja): prekinitev pred izlivom; bazalna temperatura in sluz; prolaktin med dojenjem zavira ovulacijo; opazovanje sluzi.", "1, 3, 4, 2", ""),
    K(PP, 1, "Povežite (1 arterijska, 2 venska, 3 kapilarna, 4 notranja krvavitev): kri mezi, hematom; kri v telesne votline, bledica, hiter pulz; svetlo rdeča, sunkovita; temno rdeča, enakomerna.", "3, 4, 1, 2", ""),
    K(PP, 1, "Razvrstite poškodovance (1 najprej): zaprti zlom nadlaktnice; zvin gležnja; poškodba glave.", "2, 3, 1", ""),
    K(ZA, 1, "Za koliko °C je rektalna temperatura višja od aksilarne?", "od 0,5 do 0,8 °C", ""),
    K(ZA, 1, "Kako imenujemo bilanco, ko pacient izloči več, kot zaužije?", "negativna bilanca tekočine", ""),
    K(INT, 1, "Na sliki sta svetleje obarvani obe nogi. Poimenujte njuno delno ohromitev.", "parapareza", ""),
    K(ZA, 1, "Kaj je kserostomija?", "suha usta (zaradi motenega delovanja žlez slinavk)", ""),
    K(ZO, 1, "Kako imenujemo sobivanje novorojenčka in matere v isti sobi?", "rooming-in", ""),
    K(STA, 1, "Naštejte starostne spremembe kosti, sklepov in mišic (tri).", "tri od: krhke lomljive kosti, manj prožne, obraba hrustanca, slabše gibljivi boleči sklepi, manj mišične mase, ohlapne mišice, manjša mišična moč", ""),
    K(PP, 1, "Zakaj na kraju nesreče odstranimo motoristično čelado (tri)?", "tri od: ovira sprostitev dihalne poti, pregled in oskrbo, prikriva poškodbe glave, upogne vrat naprej (ni nevtralnega položaja), ovira komunikacijo, povzroča utesnjenost",
      "Odstranjujeta jo dva reševalca ob stalnem varovanju vratne hrbtenice."),
    K(POS, 1, "Predpisanih je 200 mg, v 10-ml ampuli je 1 g. Koliko ml pripravite?", "2 ml", [(None, "1000 mg v 10 ml je 100 mg/ml"), (None, "200 : 100 = 2 ml")]),
]

DEL2 = [
    S("Zdravljenje s kisikom", [ZA, POS], "Pacient ima zaradi težav z dihanjem predpisan kisik.", [
        P(2, "Opišite intervencije pri aplikaciji kisika (pet).",
          "pet od: pravilen pripomoček glede na koncentracijo in pretok; pravilna aplikacija; nadzor sistema in vira; vlaženje kisika in menjava vlažilca; dnevno čiščenje maske, menjava nosnega katetra; preprečevanje razjed na nosu in za uhlji; opazovanje, SpO2 in VF; "
          "čiščenje dihalnih poti; dvignjeno vzglavje; vlaženje ustne sluznice; hidracija; mikroklima; dokumentiranje", "Kisik izsušuje sluznice, zato ga vlažimo."),
        P(2, "Kako skrbimo za mikroklimo (štiri)?", "štiri od: redno zračenje brez prepiha, 20 do 22 °C, vlaga 50 do 60 %, vlažilec zraka, pri astmi odstranimo alergene (cvetje, preproge, perje), ne dvigujemo prahu, čiščenje z vlažno krpo", ""),
    ]),
    S("Pomoč pri hranjenju", [ZA], "Pacient potrebuje pomoč pri hranjenju in pitju.", [
        P(2, "Kaj opazujemo med hranjenjem (pet)?", "pet od: koliko in kaj poje, ali dovolj pije, apetit, težave z grizenjem in žvečenjem, okus, odklanjanje ali bruhanje, razpoloženje, motnje požiranja, prebavne težave, počutje, sitost in žeja, položaj", ""),
        P(2, "Po čem prepoznamo motnje požiranja (štiri)?", "štiri od: zaletavanje, slinjenje, zastajanje in iztekanje hrane iz ust, boleče požiranje, kašelj, dušenje, zavračanje hrane in pijače", ""),
    ]),
    S("Nestabilni prsni koš", [PP], "Pacient ima zlom treh zaporednih reber na več mestih.", [
        P(2, "Naštejte znake nestabilnega prsnega koša (pet).", "pet od: močna bolečina, ki se poveča pri dihanju in kašljanju, plitvo dihanje, dispneja, cianoza, paradoksno gibanje prsnega koša, krepitacije, nizka SpO2, hematom",
          "Pri paradoksnem dihanju se zlomljeni del ob vdihu ugrezne namesto dvigne."),
        P(2, "Katere ukrepe izvedemo (pet)?", "pet od: varnost in mehanizem; začetna ocena in hitri travmatološki pregled; prosta dihalna pot; 112; kisik; polsedeči položaj; stabilizacija prsnega koša s povojem, ki ni pretesen; zdravila po naročilu; monitoring in VF; hiter prevoz", ""),
    ]),
    S("Inzulin s peresnikom", [INT, POS], "Pacient z diabetesom se zdravi z inzulinom.", [
        P(1, "Kako shranjujemo inzulinski peresnik (tri)?", "tri od: peresnik v uporabi pri sobni temperaturi; ne na soncu ali ob grelcu; iz hladilnika ga vzamemo dovolj zgodaj, da se segreje; nikoli ne shranjujemo z nameščeno iglo; neodprte peresnike v hladilniku; en peresnik za enega pacienta", ""),
        P(1, "Opišite pripravo pacienta (tri).", "tri od: identiteta, seznanimo ga s postopkom, izmerimo sladkor, določimo mesto vboda, zasebnost, razgalimo mesto, razkužimo in počakamo, da se posuši", ""),
        P(1, "Pri kateri vrednosti sladkorja inzulina ne damo in se posvetujemo z zdravnikom?", "pod 4 mmol/l", ""),
        P(1, "Koliko enot iztisnemo iz peresnika pred aplikacijo?", "2 i. e.", "Tako preverimo pretok in odstranimo zrak iz igle."),
    ]),
    S("Možganska kap", [INT], "Pacient se zdravi zaradi možganske kapi.", [
        P(1, "S katere strani pristopimo pri gibanju in legi?", "z ohromele strani", "Tako spodbujamo ohromelo stran k dejavnosti."),
        P(1, "S katere strani ga hranimo?", "z zdrave strani", "Hrana bi se na ohromeli strani zadrževala v ustih in pacient bi se lahko zaletel."),
        P(2, "Opišite intervencije pri komunikaciji (štiri).",
          "štiri od: ocenimo sluh, vid, razumevanje in pisanje; vzamemo si čas; govorimo počasi, razločno, potrpežljivo, z normalno glasnostjo; kratki stavki; po potrebi ponovimo; očesni stik; usklajena besedna in nebesedna komunikacija; naenkrat govori ena oseba; "
          "vprašanja z več možnimi odgovori; govorne vaje z logopedom; opazujemo neverbalno komunikacijo; spodbujamo in pohvalimo napredek", ""),
    ]),
    S("Klopni meningoencefalitis", [INT], "Gospa je po sprehodu v naravi na telesu opazila klopa.", [
        P(2, "Naštejte znake (pet).", "pet od: slabo počutje, glavobol, fotofobija, vročina nad 39 °C, bolečine v mišicah, slabost, bruhanje, tremor, slaba zbranost, zaspanost, vrtoglavica, motnje govora in vedenja, krči, motnje zavesti, pareze, otrdel vrat", ""),
        P(1, "Opišite intervencije pri spanju in počitku (tri).", "tri od: počitek, mirno okolje, zatemnimo prostor pri fotofobiji, posteljna ograjica, menjava perila, mikroklima, zdravila, opazovanje", ""),
        P(1, "Opišite intervencije pri dihanju in krvnem obtoku (tri).", "tri od: merimo dihanje, SpO2, pulz in tlak, zračenje in mikroklima, proste dihalne poti, zdravila, dokumentiranje", ""),
    ]),
    S("Nevarnosti za predšolskega otroka", [ZO], "Predšolski otrok je star 4 leta.", [
        P(1, "Naštejte nevarnosti iz okolja (štiri).", "štiri od: padci, zadušitev s tujkom, zastrupitev, opekline, elektrika, ostri predmeti, utopitev, prometne nesreče, piki in ugrizi, podhladitev, nasilje, okužbe", ""),
        P(2, "Opišite ukrepe za preprečevanje (pet).",
          "pet od: stalni nadzor; poučimo ga o nevarnostih; odstranimo ostre predmete, kemikalije in drobne dele; zaščitimo vtičnice; zavarujemo stopnišča; nadzor ob vodi; posteljna ograjica; zaščita pred soncem; avtosedež in pas; čelada pri kolesu in skiroju; luči; preprečevanje okužb", ""),
    ]),
    S("Bronhialna astma pri otroku", [ZO], "Šestletni otrok ima bronhialno astmo.", [
        P(1, "Naštejte vzroke astme (tri).", "tri od: okužbe dihal, alergeni, tobačni dim in smog, kronično vnetje nosu in obnosnih votlin, napor, hladen zrak in vreme, močni vonji, dednost", ""),
        P(1, "Opišite intervencije pri prehranjevanju in pitju (dve).", "dve od: dovolj tekočine, več manjših lahkih obrokov, brez alergenih živil, nadzor teže, dokumentiranje", ""),
        P(1, "Opišite intervencije pri učenju in skrbi za zdravje (dve).", "dve od: izogibanje sprožilcem, prepoznavanje zgodnjih znakov poslabšanja, uporaba merilnika pretoka izdihanega zraka, pravilno jemanje zdravil, šola za astmatike", ""),
    ]),
]
