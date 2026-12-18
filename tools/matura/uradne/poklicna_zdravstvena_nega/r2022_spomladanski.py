# Zdravstvena nega, poklicna matura, spomladanski rok 2022 (P221-S301-1-1, 9. junij 2022). Naloge RIC, rešitve po
# navodilih za ocenjevanje P221-S301-1-3; razlage so naše.
LETO, ROK = 2022, "spomladanski"
DATUM = "četrtek, 9. junij 2022"
MINUT = 100
TOCKE = (30, 30)
RIC = {
    "pola": "https://www.ric.si/mma/P221-S301-1-1.pdf/2022101107541608/?m=1665467656",
    "ocenjevanje": "https://www.ric.si/mma/P221-S301-1-3.pdf/2022101107541445/?m=1665467654",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

DEL1 = [
    M(ZA, "Kateri so znaki arterijske hipotenzije?", ["Omotica, utrujenost, temnenje pred očmi, hladna bleda koža, tahikardija, žeja, oligurija.", "Temnenje pred očmi, vročinski navali, topla koža.",
                                                     "Glavobol, šumenje v ušesih, rdečica, več urina.", "Razdražljivost, nemirni gibi, cianoza, bradikardija."], "A", "C opisuje hipertenzijo."),
    M(ZA, "Kateri so vzroki za nastanek razjede zaradi pritiska?", ["Vraščanje malignih celic v podkožje.", "Okvara žil in živcev pri diabetesu po manjši poškodbi stopala.",
                                                                    "Kronično popuščanje ven ali slaba prekrvitev arterij nog.", "Dalj časa trajajoč pritisk ali strižna sila, ko je tkivo stisnjeno med kostjo in podlago."], "D",
      "A je maligna razjeda, B diabetična noga, C golenja razjeda."),
    M(ZA, "Kateri so znaki kronične bolečine?", ["Nenadna pekoča bolečina z mravljinčenjem.", "Intenzivna čustva, povišane VF, drži se za boleči predel.", "Normalne VF, suha topla koža, normalni ali razširjeni zenici, nerazpoloženost, brezvoljnost.",
                                                "Tahikardija, tahipneja, potenje, nemir, joka."], "C", "Telo se na dolgotrajno bolečino prilagodi, zato VF niso spremenjene; D je akutna bolečina, A nevropatska."),
    M(POS, "Katere ukrepe izvajamo po abdominalni punkciji?", ["Izmerimo obseg trebuha, ga stehtamo, merimo VF in ga opazujemo.", "Leži na hrbtu brez vzglavnika, peščena vrečka na vbodno mesto.",
                                                             "Leži na trebuhu, hrana z manj beljakovin.", "Karenca do povrnitve požiralnega refleksa."], "A", "Obseg in teža pokažeta, koliko ascitesa je bilo odstranjenega."),
    M(PP, "V kateri položaj namestimo poškodovanca pri hipovolemičnem šoku zaradi zunanje krvavitve?", ["Na hrbet, vodoravno.", "Na hrbet, noge podložimo za 30 cm.", "Polsedeči z nogami navzdol.", "Polsedeči, noge podložimo za 30 cm."], "B",
      "Dvignjene noge vrnejo več krvi k srcu in možganom."),
    M(INT, "Kateri obrok je primeren za pacienta z nevtropenijo?", ["Testenine s tunino in svežo baziliko, zelena solata, tiramisu.", "Svaljki z gorgonzolo, paradižnikova solata, kremna rezina.",
                                                                  "Goveja juha, kuhana govedina, kuhan krompir, jabolčna čežana.", "Gobova juha, ocvrt oslič, krompirjeva solata, hruška."], "C",
      "Pacient z malo nevtrofilcev je dovzeten za okužbe, zato je samo toplotno obdelana hrana; surova zelenjava, zelišča, plesnivi siri in surova jajca (tiramisu) niso dovoljeni."),
    M(INT, "Katere intervencije izvajamo pri arterijski hipertenziji?", ["Merimo tlak in sladkor, omejimo tekočino, povijamo noge.", "Merimo tlak in sladkor, omejimo beljakovine.",
                                                                        "Merimo tlak, omejimo maščobe in beljakovine, počiva z dvignjenimi nogami.", "Merimo tlak, omejimo maščobe in sol, opusti razvade, redno se giblje."], "D", "Pri arterijski hipertenziji merimo tlak, omejimo sol in maščobe, pacient opusti razvade (kajenje, alkohol) in se redno giblje."),
    M(ZO, "S katerim testom ocenjujemo vitalnost novorojenčka?", ["Denver II.", "APGAR.", "Guthriejev test.", "TSH."], "B", "Ocenjujemo barvo, srčni utrip, odzivnost, mišični tonus in dihanje."),
    M(ZO, "Kako imenujemo hitro, nenadno in močno vračanje želodčne vsebine skozi usta?", ["Navzea.", "Ruminacija.", "Regurgitacija.", "Eksplozivno bruhanje."], "D", "Značilno je npr. za pilorostenozo."),
    M(ZO, "Kateri dodatek naj ženska uživa pred zanositvijo in v prvem trimesečju za preprečevanje okvar živčevja ploda?", ["Železo.", "Magnezij.", "Folno kislino.", "Vitamin K."], "C",
      "Folna kislina zmanjša tveganje za okvare nevralne cevi (npr. razcepljeno hrbtenico)."),
    M(DUS, "Kateri so značilni znaki depresije?", ["Potrtost, otopelost, umikanje, jok, glavobol, utrujenost, spremenjen apetit, obstipacija.", "Blodnje, halucinacije, tremor, vročina.",
                                                  "Iluzije, ambivalenca, besedna solata.", "Slabše obvladovanje čustev, pozabljivost, tavanje."], "A", "B je delirij, C shizofrenija, D demenca."),
    M(KIR, "Kako pripravimo operativno polje?", ["Umijemo, obrijemo, namažemo s kremo, sterilno pokrijemo.", "Umijemo, osušimo in dlake odstranimo z električnim brivnikom.",
                                                "Umijemo in obrijemo z britvico, zarišemo polje.", "Depilacijska krema in baktericidna svetilka."], "B",
      "Britvica povzroči drobne ranice, ki povečajo nevarnost okužbe rane."),
    K(ZA, 1, "Povežite (1 apneja, 2 evpneja, 3 bradipneja, 4 tahipneja): normalno dihanje; nad 20 vdihov/min; prenehanje dihanja; pod 12 vdihov/min.", "2, 4, 1, 3", ""),
    K(ZA, 1, "Povežite (1 normotermija jedra, 2 normotermija ovoja, 3 hipotermija, 4 hipertermija): 36,5–37,8 °C; 38,8 °C; 36–37,2 °C; 35,8 °C.", "1, 4, 2, 3",
      "Jedro (rektalno, timpanično) je toplejše od ovoja (aksilarno)."),
    K(ZA, 1, "Povežite (1 nazogastrična sonda, 2 nazoduodenalna sonda, 3 gastrostoma, 4 jejunostoma): odprtina skozi trebušno steno v želodec; cevka skozi nos v dvanajstnik; odprtina v jejunum; cevka skozi nos v želodec.", "3, 2, 4, 1", ""),
    K(INT, 1, "Povežite (1 melena, 2 hemohezija, 3 hematemesis, 4 hematurija): kri v urinu; bruhanje krvi; črno mazavo blato; sveža kri v blatu.", "4, 3, 1, 2",
      "Kri iz zgornjih prebavil se med potjo razgradi in blato počrni; iz spodnjih je sveža."),
    K(ZA, 1, "Povežite (1 venska tromboza, 2 zastojna pljučnica, 3 razjeda zaradi pritiska, 4 kontrakture): plitvo oteženo dihanje; otekla, boleča, topla okončina; omejena poškodba tkiva; otrdeli sklepi v prisilni drži.", "2, 1, 3, 4", ""),
    K(VAR, 1, "Povežite tveganje (1 fizikalno, 2 psihosocialno, 3 biološko, 4 kemijsko): vbod z okuženo iglo; UV-sevanje; politje z razkužilom; ustrahovanje.", "3, 1, 4, 2", ""),
    K(POS, 1, "Povežite (1 uterotonik, 2 antiemetik, 3 antidot, 4 laksativ): pospeši odvajanje; proti slabosti in bruhanju; izniči učinek strupa; spodbuja krčenje maternice.", "4, 2, 3, 1", ""),
    K(PP, 1, "Povežite vzrok (1 toplotne, 2 radiacijske, 3 kemijske, 4 električne opekline): rentgensko slikanje; solna kislina; poškodovana vtičnica; para.", "2, 3, 4, 1", ""),
    K(KIR, 1, "Povežite (1 vnetje slepiča, 2 žolčni kamni, 3 ileus, 4 akutni gastritis): bolečina okoli popka, ki se premakne desno spodaj; bolečina v epigastriju, obložen jezik, zadah; krčevita bolečina pod desnim rebrnim lokom; "
              "trd trebuh, zapora vetrov in blata, miserere.", "1, 4, 2, 3", ""),
    K(ZO, 1, "Povežite refleks (1 oprijemalni, 2 tonični vratni, 3 hodilni, 4 Moorov): nagnjen naprej s stopali na podlagi naredi korak; ob hitrem spustu razširi roke in jih sklene; ob obratu glave se ud na isti strani iztegne; "
             "trdno prime predmet v dlani.", "3, 4, 2, 1", ""),
    K(ZA, 1, "Povežite oznako za blato (1 o, 2 i, 3 e, 4 a): trdo; kašasto; normalno; tekoče.", "1, 3, 4, 2", ""),
    K(PP, 1, "Razvrstite poškodovance (1 najprej): odrgnina kolena; nezavest; poškodba hrbtenice.", "3, 1, 2", ""),
    K(ZA, 1, "Kdaj ne merimo krvnega tlaka na roki (tri)?", "tri od: kanila ali infuzija, arteriovenska fistula, poškodovana ali otekla roka, operacija na roki, odstranjene pazdušne bezgavke, mavec, ohromela roka", ""),
    K(ZA, 1, "Naštejte posledici obstipacije (dve).", "dve od: hemoroidi, poškodba sluznice, poškodba medeničnega dna, perforacija, inkontinenca blata, ileus, bolečine v trebuhu, glavobol, meteorizem, slab apetit, slabost", ""),
    K(PP, 1, "Razložite lestvico AVPU.", "A buden, V odziven na glas, P odziven na bolečino, U neodziven", "Iz angleščine: alert, voice, pain, unresponsive."),
    K(VAR, 1, "Naštejte načine neposrednega prenosa mikroorganizmov skozi sluznice.", "kapljično, aerogeno, s stikom", ""),
    K(ZO, 1, "S katerima ukrepoma znižujemo vročino pri otroku?", "mlačna (ohlajevalna) kopel ali obkladki, antipiretik po naročilu", ""),
    K(POS, 1, "Predpisanih je 2500 enot, v 5-ml viali je 25.000 enot. Koliko ml pripravite?", "0,5 ml", [(None, "25.000 enot v 5 ml je 5000 enot/ml"), (None, "2500 : 5000 = 0,5 ml")]),
]

DEL2 = [
    S("Uspavala", [ZA], "Pacient ima težave s spanjem; zdravnik mu je predpisal uspavalo.", [
        P(1, "Kako strokovno imenujemo uspavalo?", "hipnotik", ""),
        P(1, "Od katere do katere ure običajno damo uspavalo?", "od 22. ure zvečer do 2. ure zjutraj", ""),
        P(2, "Naštejte intervencije pri prehranjevanju in pitju pred spanjem (štiri).",
          "štiri od: večerja vsaj 1 do 2 uri pred spanjem, manj obilna, brez težke in mastne hrane, brez močnih začimb, brez alkohola, kave in tobaka, pomirjevalni čaj ali toplo mleko, ni lačen", ""),
    ]),
    S("Dehidracija", [ZA], "38-letni pacient je zaradi bruhanja in driske dehidriran.", [
        P(2, "Naštejte znake dehidracije (pet).", "pet od: žeja, bledica, oligurija in temen urin, razdražljivost, glavobol, vrtoglavica, suha usta, slab zadah, krči, tahikardija, tahipneja, hipotenzija, vročina, udrte oči, slab turgor kože, zaspanost, delirij, nezavest", ""),
        P(2, "Naštejte intervencije (pet).", "pet od: nadomeščamo tekočino in elektrolite (oralna rehidracijska raztopina), nega pacienta z infuzijo, VF, bilanca tekočine, tehtanje, opazujemo počutje in mikcije, poostrena ustna nega, ob motnjah zavesti nujni ukrepi, dokumentiranje", ""),
    ]),
    S("Krvavitev iz nadlahti", [PP], "Poškodovanec krvavi iz nadlahti.", [
        P(1, "Naštejte krvavitve glede na vrsto žile.", "arterijska, venska, kapilarna", ""),
        P(1, "Naštejte načine zaustavljanja zunanje krvavitve (tri).", "tri od: pritisk na področno arterijo, pritisk na krvaveče mesto, kompresijska obveza, namenski zažemek, žilna prijemalka, tamponada rane", ""),
        P(2, "Naštejte ukrepe prve in nujne medicinske pomoči (pet).",
          "pet od: varnost in mehanizem; pritisk na arterijo z dvigom uda ali zažemek; kompresijska obveza; zažemek nato odstranimo; 112; roko dvignemo in imobiliziramo; na hrbtu z nogami, dvignjenimi za 30 cm; kisik, SpO2 nad 95 %; monitoring; zdravila po naročilu; "
          "alufolija proti podhladitvi; nič per os; pomirimo ga; hiter prevoz", "Kompresijska obveza mora biti med naštetimi."),
    ]),
    S("Zdravilo v nos", [POS], "Pacient ima predpisano zdravilo v nos.", [
        P(1, "Naštejte oblike zdravil za nos.", "kapljice, mazilo, pršilo", ""),
        P(1, "Kaj storimo, če zdravilo priteče v usta?", "pacient ga izpljune in si očisti usta", ""),
        P(1, "Kako pripravimo nos?", "očistimo nosnici (pacient se izpiha)", ""),
        P(1, "Kako preverimo identiteto pacienta (tri)?", "vprašamo ga po imenu, priimku in datumu rojstva; preverimo identifikacijsko zapestnico; primerjamo s podatki v dokumentaciji", ""),
    ]),
    S("Ileus", [KIR], "Pacient je sprejet zaradi ileusa.", [
        P(1, "Zakaj nastane mehanični ileus?", "zaradi zapore črevesa od znotraj ali zunaj (brazgotina, tumor, tujek, zadrgnjenje)", ""),
        P(1, "Zakaj nastane paralitični ileus?", "zaradi motene peristaltike (embolija črevesnih žil, peritonitis, dehidracija, elektrolitske motnje, motnje oživčenja)", "Črevo ni zaprto, ampak ohromi."),
        P(2, "Naštejte intervencije (štiri).",
          "štiri od: karenca hrane in pijače, VF, diureza, nadzor infuzije in sukcije, bilanca tekočine, klizma in črevesna cevka po naročilu (največ 20 minut), zdravila, priprava na operacijo, pomoč pri življenjskih aktivnostih, znaki šoka, počutje in bolečina, dokumentiranje", ""),
    ]),
    S("Izločanje pri starostniku", [STA], "85-letni stanovalec doma starejših ima težave z izločanjem in odvajanjem.", [
        P(2, "Naštejte starostne spremembe (pet).",
          "pet od: počasnejša peristaltika, manj prebavnih sokov, slabše delovanje jeter in ledvic, pogosta obstipacija, manjši mehur, ohlapne zapiralke (inkontinenca), druge motnje mikcije (nikturija), vetrovi, tenezem, hemoroidi, povečana prostata", ""),
        P(2, "Naštejte intervencije (pet).",
          "pet od: samooskrba; opazujemo urin, blato in druge izločke; svetujemo pripomoček za inkontinenco; poostrena intimna nega, menjava predlog, zaščitna krema; preprečevanje obstipacije (gibanje, sadje, zelenjava, tekočina, odvajanje ob stalni uri); "
          "odvajala in klizma po naročilu; pri driski tekočina in elektroliti; vzorci za preiskave; nega katetra ali stome; diureza in bilanca; dokumentiranje", ""),
    ]),
    S("Igra predšolskih otrok", [ZO], "V bolniški sobi se igrata štiri- in petletnik.", [
        P(2, "Razložite pomen igre za razvoj otroka (pet).",
          "pet od: sredstvo spoznavanja in izražanja; z igro raste in zaznava svet; uri čutila; spodbuja domišljijo, ustvarjalnost, spomin in mišljenje; socializacija in sodelovanje; razvoj motorike; pomirja; samostojnost in samoobvladovanje; vztrajnost in pozornost; posnemanje odraslih", ""),
        P(1, "Naštejte primerne igrače za predšolskega otroka (tri).", "tri od: igrače za posnemanje odraslih (blagajna, punčke, orodje), pripomočki za ročna dela, družabne igre, kocke, barvice, plastelin, sestavljanke in knjige, plišaste igrače, kolo, skiro, avtomobilčki", ""),
    ]),
    S("Bruhanje pri dojenčku", [ZO], "Štirimesečni dojen dojenček je sprejet zaradi pogostega bruhanja.", [
        P(1, "Opišite varen položaj ob bruhanju.", "dvignemo ga v naročje in nagnemo naprej (ali ga obrnemo na bok in dvignemo)", "Tako ne aspirira izbruhane vsebine."),
        P(2, "Naštejte intervencije pri prehranjevanju in pitju (pet).",
          "pet od: nadaljujemo pogosto dojenje; hladen nesladkan čaj ali prekuhana voda po žlički ali brizgi ob ustnem kotu, 3 do 5 žličk na 5 minut; podiranje kupčka; po hranjenju na desni bok z dvignjenim vzglavjem; rehidracijska raztopina ali infuzija po naročilu; "
          "večkrat na dan tehtanje; opazovanje; bilanca; dokumentiranje", "Majhne količine pogosto želodec laže zadrži."),
    ]),
]
