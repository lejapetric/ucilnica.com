# Zdravstvena nega, poklicna matura, jesenski rok 2023 (P232-S301-1-1, 30. avgust 2023). Naloge RIC, rešitve po
# navodilih za ocenjevanje P232-S301-1-3; razlage so naše.
LETO, ROK = 2023, "jesenski"
DATUM = "sreda, 30. avgust 2023"
MINUT = 100
TOCKE = (30, 30)
RIC = {
    "pola": "https://www.ric.si/mma/P232-S301-1-1.pdf/20240407122506/?m=1712485506",
    "ocenjevanje": "https://www.ric.si/mma/P232-S301-1-3.pdf/20240407122507/?m=1712485506",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

DEL1 = [
    M(ZA, "Kaj je značilno za ortopnejo?", ["Naporno, oteženo dihanje, ko pacient leži.", "Nepravilen ritem z obdobji apneje in hiperventilacije.", "Piskajoče dihanje zaradi zožitve dihalnih poti.",
                                           "Plitvo in počasno, previdno dihanje."], "A", "Orthos pomeni pokonci: pacient lažje diha sede ali stoje. B je Cheyne-Stokesovo dihanje, C stridor."),
    M(ZA, "Kaj je značilno za prelivno urinsko inkontinenco?", ["Nenadna močna potreba po uriniranju zaradi preaktivnega mehurja.", "Ne pride pravočasno do stranišča zaradi oslabelosti.",
                                                               "Uhajanje manjših količin iz polnega mehurja, šibek curek, uriniranje po kapljicah.", "Uhajanje pri dvigovanju bremen, smehu, kihanju."], "C",
      "Mehur se ne izprazni, zato se urin preliva. A je urgentna, B funkcionalna, D stresna inkontinenca."),
    M(INT, "Kako imenujemo popolno ohromitev desne polovice telesa?", ["Desnostranska parapareza.", "Desnostranska paraplegija.", "Desnostranska hemipareza.", "Desnostranska hemiplegija."], "D",
      "Hemi pomeni polovica telesa, plegija popolna ohromitev."),
    M(ZA, "Po čem prepoznamo sindrom nemirnih nog?", ["Med spanjem čuti napetost, mravljinčenje in trganje v nogah.", "Med spanjem težko diha, govori in hodi.", "Čez dan je preveč aktiven, zvečer težko zaspi.",
                                                     "Čez dan zaspi zaradi bolečin in otečenih nog."], "A", "Pri sindromu nemirnih nog pacient v mirovanju in med spanjem čuti napetost, mravljinčenje in trganje v nogah, ki ga sili k premikanju."),
    M(POS, "Katera farmacevtska oblika je predpisana z okrajšavo ung.?", ["Pasta.", "Mazilo.", "Emulzija.", "Kapljice."], "B", "Unguentum je mazilo."),
    M(PP, "Kateri znaki se pojavijo pri subduralnem hematomu zaradi hude poškodbe glave?", [
        "Nezavest nad 30 minut, motnje govora, zmedenost, amnezija.", "Ves čas nezavest, razširjena zenica na strani poškodbe, hemipareza na nasprotni strani.",
        "Brez motenj zavesti, očalni hematom, kri iz nosu in ušesa.", "Kratka nezavest, slabost, bruhanje, glavobol, amnezija za dogodek."], "B",
      "Hematom pritiska na možgane in okulomotorni živec iste strani; ker se živčne poti križajo, je ohromelost na nasprotni strani. A je udarnina, C zlom lobanjskega dna, D pretres."),
    M(KIR, "Pacient je 10. dan po odstranitvi žolčnih kamnov. Kateri obrok je primeren?", ["Ocvrt oslič, krompirjeva solata z majonezo, hruškov kompot.", "Ješprenova enolončnica s suhim mesom, orehova potica.",
                                                                                           "Jajčne testenine z zelenjavno omako, solata s stročjim fižolom, krof.", "Dušen piščanec, zelenjavni riž, cvetačna solata, jabolčna čežana."], "D",
      "Brez žolčnika je prebava maščob slabša, zato se izogibamo ocvrtemu, majonezi, suhemu mesu, jajcem in mastnemu pecivu. Cvetača sicer napenja, a je obrok med ponujenimi edini nemasten."),
    M(KIR, "Kaj je značilno za pustulo?", ["Čvrsta eflorescenca nad ravnjo kože.", "Pega z drugačno pigmentacijo.", "Mehurček z gnojno tekočino.", "Mehurček z bistro tekočino."], "C", "Pus je gnoj; A je papula, B makula, D vezikula."),
    M(ZO, "Kakšne so fiziološke značilnosti nedonošenčka takoj po rojstvu?", [
        "Črno-zelen mekonij, dobro razvita sesalni in požiralni refleks, enakomerno trebušno dihanje.", "Blato s sluzjo in krvjo, oslabljena ali odsotna sesalni in požiralni refleks, nepravilno površno dihanje, nagnjenost k apneji.",
        "Aholično blato, odsoten sesalni refleks, globoko dihanje.", "Zlatorumeno kašasto blato, dobro razvita refleksa, nagnjenost k regurgitaciji."], "B",
      "Nezreli živčevje in pljuča povzročita slabe reflekse in apneje. A opisuje donošenega novorojenčka."),
    M(ZO, "V kateri položaj namestimo otroka med vročinskimi krči?", ["V bočni položaj.", "V hrbtni z dvignjenimi nogami.", "V polsedeči položaj.", "V hrbtni položaj."], "A", "Bočni položaj prepreči aspiracijo sline ali izbruhane vsebine."),
    M(STA, "Kako imenujemo starost glede na to, kako starega se človek počuti?", ["Kronološka.", "Biološka.", "Psihološka.", "Sociološka."], "C", "Psihološka starost pove, kako starega se človek počuti; kronološka je starost po letih."),
    M(KIR, "Robovi kirurške rane so bili v prvih urah približani, rana se je zacelila v 10 dneh z minimalno brazgotino. Katero celjenje je to?", ["Odloženo sekundarno.", "Sekundarno.", "Odloženo primarno.", "Primarno."], "D", "Pri primarnem celjenju so robovi rane približani (šivi), rana se zaceli v približno 7–10 dneh z minimalno brazgotino."),
    K(ZA, 1, "Povežite ukrepe s stanjem (1 tusis, 2 hipotermija, 3 hipertenzija, 4 hipertermija): merimo temperaturo, antipiretik, tekočina; topla oblačila in napitki; merimo tlak, manj soli in maščob; "
             "opazujemo dihanje in izmeček, mikroklima, inhalacije.", "4, 2, 3, 1", "Tusis je kašelj."),
    K(ZA, 1, "Povežite (1 hipotenzija, 2 Cheyne-Stokesovo dihanje, 3 Kussmaulovo dihanje, 4 hipoksija): enakomerno, nenormalno globoko dihanje; omotica, žeja, temnenje pred očmi, hladna bleda koža; "
             "cianoza, dispneja, aritmija, nemir, zmedenost; ritem, ki se poglablja, nato upočasni in za kratek čas ustavi.", "3, 1, 4, 2", "Kussmaulovo dihanje se pojavi pri ketoacidozi."),
    K(ZA, 1, "Povežite ukrepe s težavo (1 vomitus, 2 prekomerno znojenje, 3 meteorizem, 4 obstipacija): tekočina, pogosta higiena in menjava perila, brez prepiha; vlaknine, tekočina, gibanje, laksativ; "
             "opazujemo izbruhano, sedeči ali bočni položaj, tekočina po požirkih; lahka hrana z manj vlakninami, črevesna cevka.", "2, 4, 1, 3", ""),
    K(ZA, 1, "Povežite pripomoček (1 drsna podloga, 2 hodulja, 3 deska za presedanje, 4 bergle): potisk in drsenje na voziček ali stol; opora pri hoji po ravnini in stopnicah; stabilna hoja s kolesi ali brez; premikanje po postelji.", "3, 4, 2, 1", ""),
    K(VAR, 1, "Povežite odpadek (1 mešani komunalni, 2 ostri infektivni, 3 infektivni, 4 neinfektivni iz zdravstva): izpraznjena urinska vrečka; maska pri pacientu v izolaciji; papirnate brisače; igla po inzulinu.", "4, 3, 1, 2", ""),
    K(PP, 1, "Povežite položaj (1 poškodba medenice, 2 kardiogeni šok, 3 oteženo dihanje, 4 prevoz nosečnice): polsedeči; polsedeči s spuščenimi nogami; na levem boku; hrbtni na ravni podlagi.", "3, 2, 4, 1",
      "Na levem boku maternica ne pritiska na spodnjo votlo veno."),
    K(INT, 1, "Povežite (1 ileus, 2 možganska kap, 3 miokardni infarkt, 4 angina pektoris): trd trebuh, zapora blata in vetrov, bruhanje; stenokardija, ki v mirovanju ne popusti; glavobol, povešen ustni kot, afazija; "
              "bolečina za prsnico, ki v mirovanju popusti.", "1, 3, 2, 4", ""),
    K(INT, 1, "Povežite ukrepe (1 gastritis, 2 apendicitis, 3 hipertenzija, 4 cistitis): hidracija, opazovanje urina, uroantiseptiki; merjenje tlaka, manj soli in maščob; VF, ocena bolečine, priprava na operacijo; "
              "hidracija, manjši lahki obroki, antiemetiki.", "4, 3, 2, 1", ""),
    K(ZO, 1, "Povežite vzrok (1 otitis media, 2 diareja, 3 hemofilija, 4 sideropenična anemija): rotavirus; pnevmokok; pomanjkanje železa; pomanjkanje faktorja strjevanja.", "2, 1, 4, 3", ""),
    K(ZO, 1, "Povežite ukrepe po porodu (1 epiziotomijska rana, 2 lohija, 3 mastitis, 4 venska tromboza): lega na levem boku, hladni obkladki, napihljiv obroč; antitrombotiki, merjenje obsega uda; "
             "nadaljujemo dojenje, mehčanje dojke, počitek; anogenitalna nega, menjava vložkov, opazovanje čišče.", "1, 4, 3, 2", "Lohije so poporodni izcedek (čišča)."),
    K(PP, 1, "Razvrstite poškodovance (1 najprej): usekanina goleni; zastoj srca; izpah kolena.", "2, 1, 3", ""),
    K(ZA, 1, "Kako imenujemo krvni tlak 155/95 mm Hg?", "arterijska hipertenzija (1. stopnje)", ""),
    K(ZA, 1, "Kaj je navzea?", "siljenje na bruhanje (slabost)", ""),
    K(POS, 1, "Kaj ugotavljamo s koprokulturo?", "povzročitelje okužb (bakterije) v blatu", "Kopros pomeni blato."),
    K(PP, 1, "Gospa je pri drsanju padla; ud je deformiran, otekel, boleč, slišne so krepitacije. Kako imenujemo poškodbo?", "zlom (fraktura)", "Krepitacije so škrtanje odlomljenih koščkov kosti."),
    K(ZO, 1, "S katero preiskavo ugotavljamo nepravilnosti v razvoju kolkov pri dojenčku?", "z ultrazvokom kolkov", ""),
    K(ZO, 1, "Kateri pripomoček uporabljajo slabovidni otroci za branje?", "ena od: očala, povečevalno steklo (lupa), elektronsko povečevalo, prilagojen računalnik", ""),
    K(POS, 1, "Predpisanih je 100 mg, v 1-ml ampuli je 0,2 g. Koliko ml pripravite?", "0,5 ml", [(None, "0,2 g = 200 mg v 1 ml"), (None, "100 : 200 = 0,5 ml")]),
]

DEL2 = [
    S("Varnost pri delu", [VAR], "Zdravstveni delavec je pri delu izpostavljen različnim tveganjem.", [
        P(2, "Naštejte ukrepe za preprečevanje ergonomskih tveganj (pet).",
          "pet od: opremljenost s pripomočki za premikanje; pravila varnega dvigovanja; varovanje hrbtenice (zravnan hrbet, glava pokonci, obračanje z nogami, ne z rotacijo trupa); kinestetika; uporaba pripomočkov (pas z ročaji, deska, krožnik, drsna podloga, dvigalo); "
          "stabilna obutev; pravilna uporaba postelje; nedrseča tla brez ovir; delo v paru; pacienta spodbujamo k sodelovanju; postelja na delovni višini", ""),
        P(2, "Naštejte ukrepe za preprečevanje poškodb pri delu z električnimi napravami (pet).",
          "pet od: uporaba po navodilih; suhe roke; pred premikanjem izvlečemo vtič; izklapljamo za vtič, ne za kabel; ne uporabljamo poškodovanih vtičnic; kabel varujemo pred mehanskimi, toplotnimi in kemijskimi vplivi; "
          "ob iskrenju, dimu ali stresanju napravo izklopimo in obvestimo vzdrževalca; poškodovane naprave odstranimo; popravlja le usposobljena oseba; naprave ne smejo priti v stik z vodo", ""),
    ]),
    S("Venska tromboza po operaciji", [KIR], "Po operaciji se je pri pacientu razvila venska tromboza.", [
        P(1, "Kaj je venska tromboza?", "nastanek krvnega strdka na notranji steni vene, ki jo delno ali popolnoma zamaši", ""),
        P(1, "Naštejte najpogostejše vzroke (tri).", "tri od: negibljivost, upočasnjen ali oviran krvni obtok (nosečnost, mavec), poškodba žile, okvara endotelija, nagnjenost k strjevanju krvi", "To je Virchowa trias: zastoj krvi, okvara žilne stene, večja strjevanje."),
        P(2, "Naštejte preventivne intervencije (pet).", "pet od: gibanje in zgodnje vstajanje, elastični povoji ali kompresijske nogavice, antikoagulanti po naročilu, vaje za noge, prehrana z manj maščob in holesterola, opustitev razvad",
          "Ključ našteje točno šest ukrepov."),
    ]),
    S("Epidermalna opeklina", [PP], "Poškodovanec ima epidermalno opeklino.", [
        P(1, "Naštejte vzroke suhih opeklin (dva).", "dva od: sonce, ogenj, vroča kovina ali predmet", "Mokre opekline (oparine) povzročijo vroče tekočine in para."),
        P(1, "Katere stopnje je epidermalna opeklina?", "prve stopnje (površinska)", ""),
        P(2, "Opišite epidermalno opeklino (štiri).", "štiri od: površinska, poškodovan le epidermis, koža rdeča in suha, boli, bolečina izgine po 48 do 72 urah, kapilarni povratek je normalen", ""),
    ]),
    S("Kapilarni odvzem krvi", [POS], "Pri pacientu je naročen kapilarni odvzem krvi.", [
        P(1, "Katera prsta sta najprimernejša pri desničarju?", "prstanec in sredinec leve roke", "Nedominantna roka; palec in kazalec potrebujemo za prijemanje."),
        P(1, "Kako postavimo lanceto glede na kožne brazde?", "pravokotno na potek kožnih brazd", "Kaplja se tako ne razleze po brazdi."),
        P(2, "Opišite postopek kapilarnega odvzema za merjenje krvnega sladkorja (pet).",
          "pet od: identiteta in pojasnilo; udoben položaj; razkužimo roke in nadenemo rokavice; vključimo merilnik in vstavimo listič; topel prst; razkužimo z enim potegom in počakamo, da se posuši; zbodemo; lanceto v zbiralnik ostrih predmetov; "
          "prvo kapljo obrišemo s sterilnim suhim zložencem; drugo kapljo na listič; pacient pritisne zloženec na vbodno mesto; odstranimo rokavice; odčitamo in dokumentiramo",
          "Za 2 točki morajo biti navedeni zaščitne rokavice, razkuževanje vbodnega mesta in brisanje prve kaplje."),
    ]),
    S("Anemija pri levkemiji", [INT, VAR], "Pri pacientu z levkemijo so se pojavili znaki anemije.", [
        P(2, "Naštejte splošne znake anemije (pet).", "pet od: glavobol, šumenje v ušesih, omotica, razbijanje srca, dihalna stiska, pospešen pulz, nizek tlak, bleda koža in sluznice, utrujenost, oslabelost, slaba koncentracija, slab apetit, driska ali zaprtje", ""),
        P(2, "Naštejte ukrepe zaščitne izolacije (pet).",
          "pet od: standardni ukrepi; enoposteljna soba s sanitarijami in predprostorom; zaprta vrata z napisom; nadtlak in filter HEPA; plašč, kirurška maska, razkužene roke in sterilne rokavice pred vstopom; sterilno perilo pri nevtropeniji; "
          "pripomočki za enkratno uporabo; redno razkuževanje okolice; nadzor vode; le toplotno obdelana hrana; pacient ne zapušča sobe (sicer maska FFP3); omejeni obiski, le zdravi obiskovalci", ""),
    ]),
    S("Alzheimerjeva bolezen", [STA, DUS], "Oskrbovanec doma starejših ima Alzheimerjevo bolezen z izrazitimi motnjami spomina.", [
        P(2, "Naštejte intervencije pri aktivnosti komunikacija in izražanje čustev (pet).",
          "pet od: upoštevamo njegove sposobnosti; opazujemo neverbalno komunikacijo; terapevtska komunikacija; vsaka priložnost za pogovor z njim in svojci; miren topel ton, ne nasprotujemo, usmerjamo k realnosti; poslušamo, ne skačemo v besedo; "
          "pomagamo obdržati rdečo nit; jasna enostavna navodila; ne šepetamo; odstranimo moteče dejavnike; usklajena verbalna in neverbalna komunikacija; spodbujamo, da govori o sebi; vključujemo v dejavnosti; dokumentiramo", ""),
        P(2, "Naštejte intervencije pri aktivnosti izogibanje nevarnostim (pet).",
          "pet od: upoštevamo samooskrbo; preprečujemo okužbe, padce in poškodbe; nadzor in vodenje; razumljive oznake prostorov; preusmerjamo pozornost, vključujemo v dejavnosti; zavarujemo teraso in okna; odstranimo nevarne predmete (čistila, ostri predmeti); "
          "prepoznavamo samomorilnost; iščemo vzroke vznemirjenosti, deeskalacija; socialna varnost; dokumentiramo", ""),
    ]),
    S("Vnetje kože v plenični regiji", [ZO], "Osemmesečni otrok ima v anogenitalnem predelu rdečo, vlažno kožo, ki se rosi.", [
        P(1, "Kako imenujemo pojav?", "intertrigo (sednost)", ""),
        P(2, "Katere intervencije izvajamo (pet)?",
          "pet od: pogosta skrbna anogenitalna nega; kože ne drgnemo; izpiramo s kamilično kopeljo ali prevretkom hrastovega lubja; kamilični obkladki; kožo dobro osušimo, tudi na zraku; otroško mazilo; redna menjava plenic; "
          "antimikotik po naročilu; opazovanje kože; pestovanje in čustvena opora; menjava položajev; igra in pogovor; dokumentiranje", ""),
    ]),
    S("Epileptični napad pri otroku", [ZO], "Osemletni otrok je imel epileptični napad.", [
        P(1, "Kaj je značilno za generalizirani napad (grand mal) (tri)?", "tri od: tonično-klonični krči, nezavest, navzgor obrnjene oči, krčevito dihanje, cianoza, pena na ustih, ugriz jezika, nehoteno uriniranje, otrok se napada ne spominja, prenehanje dihanja", ""),
        P(2, "Naštejte intervencije ob napadu (pet).",
          "pet od: sprostimo dihalno pot in ovratnik; bočni položaj; zaščitimo pred poškodbami; opazujemo potek, trajanje in sprožilce; po napadu ostanemo ob otroku; če napad traja več kot 5 minut, 112; zdravila po naročilu; poučimo starše; "
          "svetujemo Center za epilepsijo otrok in mladostnikov; dokumentiramo", "Otroka med krči ne držimo na silo in mu ničesar ne vtikamo v usta."),
    ]),
]
