# Zdravstvena nega, poklicna matura, zimski rok 2023 (P233-S301-1-1, 2. februar 2024). Naloge RIC, rešitve po
# navodilih za ocenjevanje P233-S301-1-3; razlage so naše.
LETO, ROK = 2023, "zimski"
DATUM = "petek, 2. februar 2024"
MINUT = 100
TOCKE = (30, 30)
RIC = {
    "pola": "https://www.ric.si/mma/P233-S301-1-1.pdf/20240407132506/?m=1712489106",
    "ocenjevanje": "https://www.ric.si/mma/P233-S301-1-3.pdf/20240407132507/?m=1712489106",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

DEL1 = [
    M(ZA, "Kaj je značilno za stridor?", ["Naporno dihanje s pomožnimi dihalnimi mišicami.", "Oteženo dihanje, ko pacient leži.", "Piskajoče dihanje zaradi zožitve dihalnih poti.",
                                         "Nepravilen ritem z obdobji apneje in hiperventilacije."], "C", "A je dispneja, B ortopneja, D Cheyne-Stokesovo dihanje."),
    M(ZA, "Kaj je značilno za urinsko inkontinenco med naporom (stresno)?", ["Uhajanje urina pri dvigovanju bremen, smehu, kihanju, kašljanju.", "Uhajanje urina, ker zaradi oslabelosti ne pride do stranišča.",
                                                                         "Nenadna močna potreba po uriniranju zaradi preaktivnega mehurja.", "Uhajanje manjših količin iz polnega mehurja, šibek curek."], "A",
      "B je funkcionalna, C urgentna, D prelivna inkontinenca."),
    M(INT, "Kako imenujemo popolno ohromitev obeh spodnjih okončin?", ["Hemipareza.", "Hemiplegija.", "Parapareza.", "Paraplegija."], "D",
      "Plegija je popolna, pareza delna ohromitev; hemi pomeni polovico telesa, para obe nogi."),
    M(ZA, "Po čem prepoznamo nočno apnejo?", ["Je prekomerno zaspan in zaspi ob neobičajnem času.", "Med spanjem večkrat za kratek čas preneha dihati.", "Zbudi ga mravljinčenje v nogah.", "Med spanjem govori in hodi."], "B",
      "A je narkolepsija, C sindrom nemirnih nog, D somnambulizem."),
    M(POS, "Katera farmacevtska oblika je predpisana z okrajšavo gtt.?", ["Kapsula.", "Svečka.", "Sirup.", "Kapljice."], "D", "Guttae so kapljice."),
    M(PP, "Kateri znaki se pojavijo pri pretresu možganov?", [
        "Nezavest dlje kot 30 minut, motnje govora, trajna amnezija.", "Ves čas nezavest, razširjena zenica na strani poškodbe, hemipareza na nasprotni strani.",
        "Kratka nezavest do 30 minut, slabost, bruhanje, vrtoglavica, glavobol, ne spominja se dogodka pred poškodbo.", "Brez motenj zavesti, kri iz nosu in ušesa, očalni hematom."], "C",
      "A je udarnina možganov, B znotrajlobanjska krvavitev, D zlom lobanjskega dna."),
    M(INT, "Pacient je imel pred tednom miokardni infarkt. Kateri obrok je primeren?", ["File brancina, kuhan krompir, dušena zelenjava, probiotični jogurt.", "Pečena piščančja bedra, pražen krompir, paradižnikova solata, puding.",
                                                                                      "Ocvrte sardele, krompirjeva solata, tiramisu.", "Goveji golaž, polenta, mešana solata, čokoladni krof."], "A",
      "Po infarktu je hrana lahka, z malo nasičenih maščob, brez ocvrtega."),
    M(KIR, "Kaj je značilno za makulo?", ["Čvrsta eflorescenca nad ravnjo kože.", "Eflorescenca s pigmentacijo, drugačno od okolice.", "Mehurček z bistro tekočino.", "Mehurček z gnojem."], "B",
      "Makula je pega v ravni kože; A je papula, C vezikula, D pustula."),
    M(ZO, "Kakšne so telesne značilnosti nedonošenčka takoj po rojstvu?", [
        "Kratek ozek prsni koš, štrleča prsnica, izbočen trebuh, prosojna koža z malo podkožnega maščevja.", "Sodčast prsni koš, otekle dojke, dobro razvito podkožno maščevje.",
        "Dolg in širok prsni koš, ugreznjen trebuh, veliko podkožnega maščevja.", "Kratek širok prsni koš, trd napet trebuh."], "A",
      "Nedonošenček ni imel časa nabrati maščobe, zato je koža tanka in prosojna."),
    M(ZO, "Kateri nevarnosti je izpostavljen otrok pri vročinskih krčih?", ["Afaziji.", "Hipovolemičnemu šoku.", "Hipotermiji.", "Aspiraciji."], "D",
      "Med krči otrok ne obvladuje požiranja in lahko vdihne slino ali izbruhano vsebino."),
    M(STA, "Kako imenujemo starost, določeno z datumom rojstva?", ["Psihološka.", "Sociološka.", "Kronološka.", "Biološka."], "C", "Biološka starost je stanje telesa, ki se s kronološko ne ujema nujno."),
    M(KIR, "Robovi kirurške rane so se razprli, rana je vneta, celjenje je dolgotrajnejše. Za katero celjenje gre?", ["Primarno.", "Sekundarno.", "Odloženo primarno.", "Odloženo sekundarno."], "B",
      "Pri sekundarnem celjenju se rana zapolni z granulacijskim tkivom od dna navzgor."),
    K(ZA, 1, "Povežite ukrepe s stanjem (1 hipoksija, 2 hipotermija, 3 hipertenzija, 4 hipertermija): merimo tlak, manj soli in maščob; pulzna oksimetrija, dvignemo vzglavje, kisik; merimo temperaturo, antipiretik, tekočina; "
             "merimo temperaturo, topla oblačila in napitki, ogrejemo prostor.", "3, 1, 4, 2", ""),
    K(ZA, 1, "Povežite opis (1 hipotenzija, 2 hipoventilacija, 3 ortopneja, 4 dispneja): plitvo in počasno dihanje, glavobol, znojenje, zmedenost; naporno dihanje, tesnoba, lovi sapo; težje diha leže, lažje sede; "
             "omotica, žeja, temnenje pred očmi, hladna bleda koža.", "2, 4, 3, 1", ""),
    K(ZA, 1, "Povežite ukrepe s težavo (1 hemoroidi, 2 vomitus, 3 inkontinenca blata, 4 prekomerno znojenje): dovolj tekočine, pogosta higiena in menjava perila, brez prepiha; opazujemo izbruhano, sedeči ali bočni položaj, tekočina po požirkih; "
             "poostrena anogenitalna nega, brez pikantne in trde hrane, mehko blato; vaje za medenično dno, zaščitno mazilo.", "4, 2, 1, 3", ""),
    K(ZA, 1, "Povežite pripomoček (1 vrtljivi krožnik, 2 sobno dvigalo, 3 deska za prelaganje, 4 deska za presedanje): hidravlični dvig negibljivega pacienta; drsni premik s postelje na posteljo; potisk na voziček ali stol; "
             "pacient stopi nanj in se zasuka.", "2, 3, 4, 1", ""),
    K(VAR, 1, "Povežite odpadek (1 neinfektivni, 2 ostri infektivni, 3 infektivni, 4 nevarne kemikalije): pretečen koncentrat razkužila; uporabljen pripomoček za inkontinenco; uporabljena britvica; drenažni sistem, ki ga ni mogoče izprazniti.",
      "4, 1, 2, 3", "Pripomoček za inkontinenco je neinfektivni odpadek, sistem s telesno tekočino pa infektiven."),
    K(PP, 1, "Povežite položaj s stanjem (1 epileptični napad, 2 poškodba glave, 3 poškodba trebuha, 4 pljučni edem): hrbtni s podloženim vzglavjem in koleni; sedeči z nogami navzdol; hrbtni z glavo v nevtralnem položaju; stabilni bočni.",
      "3, 4, 2, 1", "Pokrčena kolena sprostijo trebušne mišice; po epileptičnem napadu je pacient nezavesten, zato bočni položaj."),
    K(INT, 1, "Povežite znake (1 angina pektoris, 2 hipertenzija, 3 apendicitis, 4 ileus): bolečina za prsnico, ki v mirovanju popusti; bolečina desno spodaj, slabost, vročina; glavobol, zvonjenje v ušesih, rdečica; trd trebuh, zapora blata in vetrov, bruhanje.",
      "1, 3, 2, 4", ""),
    K(INT, 1, "Povežite ukrepe z boleznijo (1 možganska kap, 2 gastritis, 3 žolčni kamni, 4 cistitis): hidracija, opazovanje urina, uroantiseptiki; manjši lahki obroki, antiemetiki; karenca, spazmolitiki, nato hrana brez maščob in rumenjaka; "
              "menjavanje položajev, nadzor požiranja, ustna nega.", "4, 2, 3, 1", ""),
    K(ZO, 1, "Povežite vzrok (1 sideropenična anemija, 2 bronhialna astma, 3 angina, 4 hemofilija): alergeni; pomanjkanje železa; pomanjkanje faktorja strjevanja; beta hemolitični streptokok.", "2, 1, 4, 3", ""),
    K(ZO, 1, "Povežite ukrepe po porodu (1 poporodna krvavitev, 2 krčenje maternice, 3 ragade, 4 epiziotomijska rana): dojenje z nastavkom, suhe bradavice, mazilo; lega na levem boku, hladni obkladki, napihljiv obroč; "
             "prepojenost vložka, VF, masaža maternice; dojenje, oksitocin, prazen mehur, tipanje vrha maternice.", "3, 4, 1, 2", "Ragade so razpoke bradavic."),
    K(PP, 1, "Razvrstite poškodovance (1 najprej): odrgnina kolena; odprti zlom golenice; nezavest.", "3, 2, 1", ""),
    K(ZA, 1, "Pri odraslem smo izmerili 65 utripov na minuto. Kako imenujemo vrednost?", "normokardija", "Normalno je 60 do 100 utripov."),
    K(ZA, 1, "Kaj je regurgitacija?", "vračanje majhnih količin želodčne vsebine v požiralnik in usta (bljuvanje)", ""),
    K(ZO, 1, "Kaj ugotavljamo s perianalnim odtisom?", "okužbo s podančico (njena jajčeca)", "Podančica odlaga jajčeca okoli zadnjika, zato odtis z lepilnim trakom vzamemo zjutraj pred umivanjem."),
    K(PP, 1, "Sklepna glavica je zdrsnila iz jamice in se vrnila; prisotni so oteklina, bolečina, omejena gibljivost in podplutba. Kako imenujemo poškodbo?", "zvin (distorzija)", "Pri izpahu glavica ostane zunaj jamice."),
    K(ZO, 1, "Kaj ugotavljamo s testom Denver II?", "otrokov razvoj (osebnostno-socialni, fina in groba motorika, govor)", ""),
    K(ZO, 1, "Katero pisavo uporabljajo slepi otroci?", "Braillovo pisavo (brajico)", ""),
    K(POS, 1, "Predpisanih je 500 mg, v 4-ml ampuli sta 2 g. Koliko ml pripravite?", "1 ml", [(None, "2000 mg v 4 ml je 500 mg/ml"), (None, "500 : 500 = 1 ml")]),
]

DEL2 = [
    S("Prvo vstajanje po operaciji", [VAR, KIR], "Pacient ima po operaciji predpisano prvo vstajanje in pri hoji uporablja bergle.", [
        P(2, "Katere intervencije izvajamo za preprečevanje padca ob prvem vstajanju (pet)?",
          "pet od: preverimo identiteto; ocenimo samooskrbo in tveganje za padec; informiramo pacienta; izmerimo VF; povijemo noge z elastičnimi povoji; perilo prave velikosti; posteljo spustimo na najnižjo višino, odstranimo ograjico; "
          "zavrta kolesa; postopno vstajanje (1 do 2 minuti sedi); varna nedrseča obutev; poučimo o uporabi bergel in jih prilagodimo višini; pomoč in spremstvo, opazovanje; suha tla brez ovir, dobra osvetlitev; poskrbimo za cevke (kateter, infuzija, dren)",
          "Postopno vstajanje prepreči ortostatsko hipotenzijo."),
        P(2, "Katerim drugim nevarnostim je izpostavljen v bolnišnici (pet)?",
          "pet od: bolnišnične okužbe, napačna aplikacija zdravil, zamenjava vzorcev, pacienta, dokumentacije ali diete, opekline z vročo hrano, razjeda zaradi pritiska, samopoškodbe, zapleti zdravljenja, psihosocialna stiska", ""),
    ]),
    S("Negibljiv starostnik", [ZA, STA], "79-letni pacient je negibljiv in v celoti odvisen od pomoči.", [
        P(1, "Naštejte zaplete negibljivosti (štiri).", "razjeda zaradi pritiska, venska tromboza, kontrakture, zastojna pljučnica", ""),
        P(1, "Za kaj se uporablja shema po Nortonovi?", "za oceno ogroženosti za razjedo zaradi pritiska", ""),
        P(2, "Naštejte intervencije za preprečevanje razjede zaradi pritiska (pet).",
          "pet od: ocena ogroženosti; razbremenitev (pritisk, strižne sile, trenje); obračanje na 2 uri; antidekubitusne blazine; razgibavanje; čista, suha, zaščitena koža; prehranjenost in tekočina; nadzor teže; dokumentiranje in poročanje", ""),
    ]),
    S("Subdermalna opeklina", [PP], "Poškodovanec se je hudo opekel v travniškem požaru; nastale so subdermalne opekline.", [
        P(2, "Opišite subdermalno opeklino (štiri).", "štiri od: globoka (3. stopnje), poškodovane vse plasti kože, koža bela ali črna, trda, suha, ne boli, ni kapilarnega povratka, celi se z brazgotinami in kontrakturami",
          "Ne boli, ker so uničeni živčni končiči."),
        P(2, "Opišite ukrepe prve in nujne medicinske pomoči (pet).",
          "pet od: poskrbimo za varnost in ugotovimo mehanizem; ročno varujemo vratno hrbtenico; ocenimo ABC in pulz pod opeklino; 112; ocenimo globino in površino; 100-% kisik po naročilu; hitri travmatološki pregled, SAMPLE; "
          "odstranimo oblačila (prilepljenih ne trgamo); opeklinska obloga z gelom ALI hlajenje s fiziološko raztopino ali pitno vodo in sterilna obveza; pokrijemo z odejo; VF in glukoza; infuzija in analgetiki po naročilu; hiter prevoz",
          "Za 2 točki morata biti navedena varnost in opeklinska obloga z gelom ali hlajenje."),
    ]),
    S("Odvzem urina", [POS], "Pri pacientki je naročen odvzem urina za preiskavo.", [
        P(2, "Kako očistimo spolovilo pred odvzemom urina za mikrobiološko preiskavo (pet)?",
          "pet od: intimna nega; razpremo sramne ustnice; sterilni tamponi; prelijemo jih z antiseptično ali sterilno fiziološko raztopino; brišemo od spredaj nazaj; z enkratnimi potegi; trikrat ponovimo; za vsak poteg nov tampon",
          "Za 2 točki morata biti navedena sterilna tampona in njihovo prelivanje z antiseptično ali fiziološko raztopino."),
        P(1, "Kateri curek prestrežemo?", "srednji curek", "Prvi curek spere bakterije iz sečnice."),
        P(1, "Kaj opazujemo z organoleptičnim pregledom urina?", "barvo, bistrost (primesi), vonj", "Organoleptično pomeni s čutili."),
    ]),
    S("Levkemija", [INT], "Pacientka se zaradi levkemije zdravi s citostatiki, ki so poškodovali črevesno sluznico in povzročili drisko.", [
        P(2, "Naštejte znake levkemije (pet).",
          "pet od: vročina, nagnjenost k okužbam, petehije in hematomi, krvavitve iz nosu, nočno znojenje, bledica, nekroze v ustih, povečane bezgavke, vranica in jetra, anemija, spremenjeno število levkocitov in trombocitov, "
          "bolečine v kosteh, utrujenost, hujšanje, slabost, zasoplost", ""),
        P(2, "Opišite intervencije ob poškodovani črevesni sluznici (pet).",
          "pet od: dovolj tekočine; visokokalorična hrana v manjših obrokih; manj vlaknin, maščob, sladkorja, začimb in kofeina; nič napenjajočega; živila z elektroliti; anogenitalna nega in higiena rok; bilanca tekočine; beležimo hrano; "
          "dnevno tehtanje; opazujemo blato, turgor in sluznice, bolečine; zaščitna izolacija po naročilu; zdravila; počitek; čisto perilo; dokumentiranje", ""),
    ]),
    S("Demenca", [STA, DUS], "Oskrbovanka doma starejših občanov je vključena v program za osebe z demenco.", [
        P(2, "Naštejte motnje kognitivnih funkcij (štiri).",
          "štiri od: motnje pozornosti, abstraktnega mišljenja, govora, kratkoročnega in dolgoročnega spomina, orientacije, višjih funkcij (ne zna izvesti naučenih gibov, ne prepozna predmetov), izguba socialnega stika, halucinacije, blodnje", ""),
        P(2, "Naštejte intervencije za pomoč pri orientaciji (pet).",
          "pet od: nadzor in vodenje; jasne slikovne oznake prostorov; velika ura in koledar z datumom; večkrat povemo čas in datum; dnevni časopis; ponoči diskretna lučka; fotografije bližnjih in predmeti od doma; vsakodnevna rutina; "
          "prostor okrašen glede na letni čas in praznike; pogovor o njenem življenju; potrpežljivost", ""),
    ]),
    S("Vnetje ustne sluznice pri otroku", [ZO], "Dveletnik ima vročino, ne je, v ustih ima mehurčke, ki so postali razjede z belkasto oblogo; dlesni so otekle in krvavijo.", [
        P(1, "Kako imenujemo stanje?", "stomatitis (herpetični gingivostomatitis)", "Povzroča ga virus herpes simpleks."),
        P(2, "Katere intervencije izvajamo (štiri)?",
          "štiri od: pogosta ustna nega; pred obrokom tuširanje ust s predpisano raztopino z analgetikom; hladni, malo sladkani zeliščni čaji; tekoča ali kašasta lahka hrana; nič sladkega, kislega ali grobega; "
          "preprečevanje (zdrava usta, umivanje rok, čiščenje igrač); opazovanje sluznice; nežno čiščenje z vatirano palčko in kamiličnim čajem; dokumentiranje", ""),
    ]),
    S("Obstipacija pri otroku", [ZO], "Desetletna deklica ima obstipacijo.", [
        P(1, "Naštejte znake obstipacije (tri).", "tri od: napenjanje, trdo blato v obliki bobkov, napet boleč trebuh, kri v blatu, hemoroidi, blato vsak tretji dan ali redkeje, inapetenca, razdražljivost, glavobol, slabost", ""),
        P(2, "Naštejte intervencije (pet).",
          "pet od: mešana prehrana z vlakninami (sadje, zelenjava, polnozrnato); dobro žvečenje; dovolj tekočine; na tešče mineralna voda in namočene suhe slive in fige; masaža trebuha v smeri urnega kazalca; opazujemo blato; "
          "navajanje na redno odvajanje; veliko gibanja; anogenitalna nega; mazila za hemoroide in fisure; odvajala in klistir po naročilu; mirno okolje in podpora; dokumentiranje",
          "Masaža v smeri urnega kazalca sledi poteku debelega črevesa."),
    ]),
]
