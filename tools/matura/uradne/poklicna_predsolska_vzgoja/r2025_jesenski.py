# Vzgoja predšolskega otroka, poklicna matura, jesenski rok 2025 (P252-S310-1-1). Naloge RIC, rešitve po navodilih za
# ocenjevanje P252-S310-1-3; razlage so naše.
LETO, ROK = 2025, "jesenski"
DATUM = "torek, 26. avgust 2025"
MINUT = 100
TOCKE = (30, 40)
RIC = {
    "pola": "https://www.ric.si/mma/P252-S310-1-1.pdf/2026040909045442/?m=1775718294",
    "ocenjevanje": "https://www.ric.si/mma/P252-S310-1-3.pdf/2026040909045438/?m=1775718294",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

DEL1 = [
    M(KUR, "Program predšolske vzgoje, ki traja 240–600 ur na leto, je", ["dnevni program.", "poldnevni program.", "krajši program.", "vzgojnovarstvena družina."], "C", "Dnevni program traja 6–9 ur na dan, poldnevni 4–6 ur, krajši pa se meri v urah na leto."),
    M(RAZ, "Kaj je socialna zmožnost ali kompetenca?", ["Skupek pravil za obnašanje v socialnem okolju.", "Skupek moralnih vrednot, ki otroku pomagajo vključiti se v družbo.",
                                                     "Skupek vedenj in veščin, ki otroku pomagajo vključiti se v socialno okolje.", "Skupek vedenj in veščin, ki otroka ovirajo pri vključevanju v družbo."], "C", "Socialna kompetenca je skupek vedenj in veščin, ki otroku pomagajo vključiti se v socialno okolje."),
    M(RAZ, "Regresivne razvojne spremembe pomenijo", ["premik vedenja od bolj učinkovitega k manj učinkovitemu.", "povečanje količine ali pogostosti določenega vedenja.",
                                                     "zmanjšanje pogostosti ali količine določenega vedenja.", "spremembe v kakovosti govora ali telesnih gibov."], "A",
      "Regresija = nazadovanje (npr. otrok ob rojstvu sorojenca spet zmoči hlačke). Nasprotje so progresivne spremembe."),
    M(PED, "Kako imenujemo proces, v katerem otrok negativna sporočila, ki jih dobi od drugih, ponotranji?", ["Stereotipiziranje.", "Stigmatizacija.", "Socializacija.", "Motivacija."], "B", "Stigmatizacija pomeni, da otrok ponotranji negativne oznake, ki mu jih pripisujejo drugi."),
    M(PED, "Zakonsko zvezo opredeljujemo kot", ["naravno potrjeno zvezo moškega in ženske.", "družbeno potrjeno zvezo moškega in ženske.",
                                               "naravno potrjeno zvezo neke osebe z eno ali več osebami.", "družbeno potrjeno zvezo neke osebe z eno ali več osebami."], "D",
      "Sociološka opredelitev je splošna (zajema tudi poligamijo in istospolne zveze), bistvo je družbena potrditev."),
    M(KUR, "Otrok je lahko v vrtcu na dan največ", ["6 ur.", "7 ur.", "8 ur.", "9 ur."], "D", "Dnevni program traja od 6 do 9 ur."),
    M(RAZ, "Telegrafski govor pomeni", ["govor, ki ga sestavlja nekaj ključnih (pivot) besed.", "zaostanek v razvoju govora, ki se kaže v napačnem spreganju.",
                                        "stopnjo v predjezikovnem obdobju.", "nezmožnost uporabe prispodob."], "A", "Npr. »Mama papa.« okoli drugega leta: le nosilne besede, brez veznikov in končnic."),
    M(PED, "Kaj so vrednote?", ["Osebna prepričanja, ki jim vsakodnevno sledimo.", "S strani družbe postavljeni cilji, o katerih ne dvomimo.",
                               "Posplošeni cilji, ki jih cenimo, želimo in se zanje zavzemamo.", "Sistem prepričanj in sodb glede tega, kaj je prav."], "C", "Vrednote so posplošeni cilji, ki jih cenimo in si zanje prizadevamo (npr. poštenost, svoboda)."),
    M(ZDR, "Ko opazimo pritrjenega klopa, ga je treba", ["čim prej namazati s kremo.", "čim prej odstraniti s pinceto.", "čim manj premikati in odpade sam.", "čim bolj zavrteti v smeri urinega kazalca."], "B",
      "Klopa primemo s pinceto čim bliže koži in ga izvlečemo; mazanje ga draži, da izloči več slin (večje tveganje okužbe)."),
    K(KUR, 7, "DA ali NE? (1) Ustanoviteljica javnega vrtca je država. (2) Vrednotenje vzgojnega dela mora biti subjektivno in kritično. (3) Tip navezanosti otroka je odvisen od genetskih dejavnikov. "
      "(4) Bistvo sintetične metode opismenjevanja je, da posamezen glas v jeziku povežemo s črko oziroma znakom. (5) Področje jezika je najpomembnejše področje dejavnosti v vrtcu. "
      "(6) Mediacija je mednarodno uveljavljena metoda mirnega reševanja sporov. (7) Med počitkom v vrtcu popolnoma zatemnimo prostor.",
      "(1) NE, (2) NE, (3) NE, (4) DA, (5) NE, (6) DA, (7) NE",
      "(1) Javne vrtce ustanavlja občina. (2) Vrednotenje mora biti čim bolj objektivno. (3) Navezanost je odvisna od odziva staršev. (5) Vsa področja so enakovredna. (7) Prostor le zasenčimo."),
    K(RAZ, 2, "Zunanje škodljive dejavnike, ki imajo lahko negativne posledice za otrokov razvoj v predrojstvenem obdobju, imenujemo ______. Med njimi so tudi značilnosti matere in njenega življenjskega sloga, na primer ______.",
      "teratogeni dejavniki; starost matere (prehrana, čustveno stanje, okužbe …)", ""),
    K(RAZ, 1, "V otrokovem razvoju poznamo t. i. ______, ki so najbolj primerna za učenje.", "kritična obdobja", ""),
    K(KUR, 2, "Načelo omogočanja izbire in drugačnosti omogoča otrokom, da izbirajo med ______, ne pa med ______.",
      "ponujenimi dejavnostmi (vsebinami); sodelovanjem in nesodelovanjem (usmerjeno dejavnostjo in prosto igro)", ""),
    K(ZDR, 2, "Vrata igralnice se morajo odpirati ______ in morajo zaradi varnosti imeti nameščeno ______.", "navzven; zaščito proti priščipnjenju prstov", "Odpiranje navzven omogoča hitro evakuacijo."),
    K(RAZ, 2, "Novorojenčki imajo raje ______ okus, drugih okusov pa običajno ne marajo. Sposobnost razlikovanja med okusi je ______ in dobro razvita že ob rojstvu.", "sladek; prirojena", ""),
    K(PED, 1, "Navedite in opišite eno obliko učne metode razlaganja.",
      "ena od: pripovedovanje (razlaga stvarnosti ali doživetij); opisovanje (lastnosti predmetov, pojavov, živali); obrazložitev (utemeljevanje, dokazovanje); pojasnitev (najzahtevnejša: pojmi, definicije, teorije)", ""),
    K(ZDR, 2, "Naštejte štiri vplive prekomerne glasnosti na otroke in vzgojiteljico.", "štiri od: otežena komunikacija, razdražljivost, stres, vpliv na sluh, glavoboli …", "Za štiri 2 točki, za tri ali dve 1 točka."),
    K(RAZ, 1, "Pojasnite pojem abstraktno mišljenje.", "Mišljenje ni več omejeno na tukaj in zdaj; razumemo pojave, ki niso konkretni; razmišljamo hipotetično.", ""),
    K(RAZ, 1, "Navedite eno izmed možnih posledic stresnega okolja za telesni razvoj.", "zavira telesno rast ali povzroča psihosomatska obolenja", ""),
]

DEL2 = [
    S("Pravljica o strogem očetu", [PED, RAZ], "Vzgojiteljica šestletnim otrokom prebere klasično pravljico, v kateri oče pogosto kaznuje otroke za njihove napake. Nato se o prebranem pogovori z otroki.", [
        P(2, "Poimenujte in s petimi značilnostmi opišite vzgojni stil, ki je opisan v pravljici.",
          "represivni (avtoritarni, strogi) stil; pet od: kazni in prepovedi; otrok je objekt; zunanja motivacija; enosmerna komunikacija; občutek manjvrednosti; v ospredju zahteve staršev; stroga, nepopustljiva pravila; previsoke zahteve …",
          "Poimenovanje 1 točka, pet značilnosti 1 točka."),
        P(3, "Pojasnite, kako agresivni model vpliva na agresivno vedenje pri otrocih. Navedite in opišite še dva dejavnika agresivnega vedenja.",
          "Otroci, ki opazujejo agresivni model, v igri posnemajo opazovano vedenje. Dva od: odzivi staršev (odobravanje agresivnost okrepi); starost (pri malčku več instrumentalne agresivnosti, telesna s starostjo upada); "
          "spol (fantje bolj telesno, dekleta bolj posredno); osebnostni dejavniki (nižja frustracijska toleranca) …", "Pojasnilo 1 točka, dva dejavnika z opisom 2 točki."),
    ]),
    S("Sadna solata", [ZDR, KUR], "V poletnih mesecih bi vzgojiteljica z otroki rada pripravila sadno solato.", [
        P(2, "Navedite dva kriterija izbire sadja in pri vsakem dodajte dve vrsti sadja, ki mu ustrezata.",
          "dva od: lokalno, sezonsko, ekološko pridelano; štiri vrste, npr. lubenice, melone, borovnice, jagode, maline, ribez …", "Dva kriterija 1 točka, štiri vrste 1 točka."),
        P(2, "S tremi primeri razložite, kako pri malici uresničujemo načelo omogočanja izbire in drugačnosti.",
          "otrok lahko zavrne hrano, ki je ne mara; odloča o količini; izbira med ponujeno hrano; upoštevamo različnost glede količine in vrste hrane …", "Za tri 2 točki, za dve 1 točka."),
    ]),
    S("Ugriz med prepirom", [KUR, ZDR], "Jan in Nik se spreta zaradi igrače, ki jo hočeta imeti oba. Med prepirom Jan ugrizne Nika, sledovi ugriza so zelo vidni.", [
        P(2, "Zapišite in s primerom pojasnite tri načela uresničevanja ciljev Kurikula za vrtce, ki jih mora vzgojiteljica upoštevati pri spontani igri.",
          "tri od: omogočanje izbire in drugačnosti (otrok izbere, kaj, s kom in kako se igra); spoštovanje zasebnosti in intimnosti (umik od skupine); uravnoteženost (igrače, primerne razvoju); enake možnosti in upoštevanje različnosti; "
          "multikulturalizem; horizontalna povezanost; sodelovanje z okoljem …", "Tri s primerom 2 točki; dve s primerom ALI tri brez primera 1 točka."),
        P(2, "Predstavite ustrezno oskrbo ugriznine v opisanem primeru in v primeru, da pri ugrizu pride do krvavitve.",
          "Brez krvavitve: hladimo, dokler sta prisotni bolečina in oteklina. S krvavitvijo: speremo z milnico, sterilno obvežemo in poskrbimo za obisk zdravnika.", "Vsak primer 1 točka."),
    ]),
    S("Fina motorika in opismenjevanje", [IGR, PED], "Vzgojiteljica v skupini petletnih otrok opaža občasne težave pri dejavnostih z drobnimi gibi. Na roditeljskem sestanku spodbudi starše, da tudi doma razvijajo fino motoriko.", [
        P(3, "Drobni gibi so pomembni za opismenjevanje. Opišite eno značilnost porajajoče se pismenosti. Opišite tudi dve aktivnosti, s katerimi bi krepili zanimanje za opismenjevanje in branje.",
          "ena od: tri- in štiriletniki rišejo znake, podobne črkam, in jih kombinirajo z risbo; črk še ne povezujejo z glasovi; črke si izmišljajo in jim dajejo pomen; želijo, da odrasli prebere, kaj so napisali …; "
          "dve od: risanje črk s palico v pesku; kazanje črk s telesom; branje in obnavljanje zgodb; samostojno pripovedovanje o dogodkih; oblikovanje črk iz plastelina …", "Značilnost 1 točka, dve aktivnosti 2 točki."),
        P(2, "Poimenujte stopnjo socializacije, ki poteka v družini, in z dvema opisoma navedite, kaj je značilno zanjo.",
          "primarna socializacija; dva od: poteka v intimnih skupinah; temelji na ljubezni in pozornosti staršev; močan socialni nadzor; intenziven čustveni, socialni in intelektualni razvoj; razvoj jezika …", "Vsak del 1 točka."),
    ]),
    S("Spori v kuhinjskem kotičku", [PED, RAZ], "Otroci drugega starostnega obdobja se radi igrajo v kotičku kuhinja, a se pogosto sprejo o tem, kdo bo glavni kuhar in kaj bodo kuhali.", [
        P(2, "Navedite štiri načine, kako lahko vzgojiteljica pomaga otrokom pri uspešnem reševanju konfliktov.",
          "štiri od: sprejme in potrdi otrokova občutja; začne s problemom, ki ga poimenuje otrok; otroke dejavno vključi v reševanje; ne rešuje namesto njih; predlogov ne obsoja; spodbuja čim več rešitev; svoje predloge doda šele na koncu …", ""),
        P(3, "Opišite eno značilnost prosocialnega in eno značilnost proindividualnega vedenja v predšolskem času. Oblikujte navodilo, ki ga vzgojiteljica lahko da otrokom, da se bodo laže dogovorili za svoje vloge.",
          "prosocialno: prostovoljna pomoč drugim brez pričakovanja nagrade, razumevanje čustev drugih, deljenje igrač …; proindividualno: vedenje za dobiček zase, tudi agresivno, tekmovalnost ob občinstvu …; "
          "navodilo, npr.: »Poimenujte vloge, z izštevanko določite, kdo bo kaj, čez nekaj časa pa vloge zamenjate; povedala vam bom, kdaj.«", "Vsak del 1 točka."),
    ]),
    S("Delovni dan vzgojiteljice", [ZDR, KUR, PED], "Delovni dan vzgojiteljice je vezan na delo v igralnici. Sem sodita delo z otroki in sodelovanje s starši.", [
        P(2, "S štirimi kriteriji predstavite ustrezno delovno obutev vzgojiteljice.", "štiri od: naravni materiali, ustrezna velikost, zračnost, nedrseč podplat, nepremočljiv podplat …", ""),
        P(3, "S štirimi primeri pojasnite, kako uredimo igralnico v vrtcu, da ustreza kriteriju fleksibilnosti prostora.",
          "ureditev se spreminja glede na starost in dejavnosti; tematski kotički (knjižni, simbolna igra, gradniki); prostor za dejavnosti vse skupine, manjših skupin in kotiček za umik; paravani, nizke police in omare za pregrajevanje, ki jih sooblikujejo otroci; "
          "igrače, nestrukturiran material, knjige in slike na dosegu otrok", "Za štiri 3 točke, za tri 2 točki, za dve 1 točka."),
        P(2, "Poimenujte in opišite dve obliki sodelovanja s starši, ki sta vsak dan vključeni v delo vzgojitelja.",
          "vsakodnevni stiki in sprotne informacije (ob prihodu in odhodu: pozdrav, kratka informacija o počutju otroka); obveščanje prek oglasne deske (dejavnosti, članki, sporočila, bolezni)", "Dve z opisom 2 točki; sicer 1 točka."),
    ]),
    S("Projekt Moj domači kraj", [KUR, PED], "Vzgojiteljica in pomočnica sta s skupino otrok, starih 5–6 let, pripravili projekt Moj domači kraj. Sodelovali so s pobratenim vrtcem iz drugega mesta.", [
        P(3, "Navedite pet področij dejavnosti iz Kurikula za vrtce in za vsako področje določite primerno dejavnost za projekt Moj domači kraj.",
          "pet od: gibanje (sprehodi, stare gibalne igre, ljudski plesi); jezik (informacije o kraju v knjigah, legende); umetnost (risanje, fotografiranje znamenitosti, pesmi); družba (obisk kulturnih in zgodovinskih krajev, življenje nekoč); "
          "narava (naravne znamenitosti, reka, gozd); matematika (maketa, simboli v kraju, zaporedje dogodkov) …", "Pet z dejavnostjo 3 točke, štiri ali tri 2 točki, dve ALI pet brez dejavnosti 1 točka."),
        P(2, "Navedite in opišite tri poglavitne naloge pouka.",
          "materialna (pridobivanje znanja); funkcionalna (razvijanje spretnosti in sposobnosti); vzgojna (oblikovanje vrednot, prepletena z izobraževanjem)", "Za tri 2 točki, za dve 1 točka."),
    ]),
    S("Dve polovici žemlje", [RAZ, ZDR], "Vzgojiteljica pri malici vsakemu otroku da žemljo. Ker je v košari tudi nekaj polovic, Neli dobi dve polovici. Tomaž se pritoži: »Hej, kako pa to, da je Neli dobila dve?«", [
        P(3, "Poimenujte in opišite značilnost mišljenja po Piagetu, ki je prikazana v primeru. Opišite še eno značilnost mišljenja predšolskega otroka.",
          "(ne)ohranjanje količine (konzervacija): količina ostane enaka, če ničesar ne dodamo ali odvzamemo, tudi če se spremeni oblika; Tomaž tega še ne razume. Ena od: animizem; artificializem; razvrščanje le po eni značilnosti …",
          "Poimenovanje z opisom 2 točki, dodatna značilnost 1 točka."),
        P(2, "Z dvema utemeljitvama predstavite pomen malice v vrtcu.",
          "dve od: majhen želodec zahteva pogostejše obroke; otroci se veliko gibljejo in potrebujejo energijo; malica nadomesti preskočen obrok (utrujenost, izbirčnost) …", ""),
    ]),
]
