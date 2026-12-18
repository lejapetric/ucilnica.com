# Vzgoja predšolskega otroka, poklicna matura, zimski rok 2024 (P243-S310-1-1). Naloge RIC, rešitve po navodilih za
# ocenjevanje P243-S310-1-3; razlage so naše.
LETO, ROK = 2024, "zimski"
DATUM = "torek, 4. februar 2025"
MINUT = 100
TOCKE = (30, 40)
RIC = {
    "pola": "https://www.ric.si/mma/P243-S310-1-1.pdf/2025040611133178/?m=1743930811",
    "ocenjevanje": "https://www.ric.si/mma/P243-S310-1-3.pdf/2025040611133102/?m=1743930811",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

DEL1 = [
    M(RAZ, "Pojem binokularna občutljivost pomeni", ["da dojenček ob rojstvu vse predmete vidi dvojno.", "da sta sliki iz obeh očes združeni v tridimenzionalno sliko.", "drug izraz za globinsko občutljivost.", "da je otrok slaboviden."], "B", "Binokularna občutljivost pomeni, da možgani sliki obeh očes združijo v eno, tridimenzionalno podobo."),
    M(PED, "Kako imenujemo učno obliko, pri kateri vzgojitelj dela hkrati s celotno skupino?", ["Frontna.", "Frontalna.", "Frekventna.", "Formalna."], "B", "Pri frontalni obliki vzgojitelj dela hkrati s celotno skupino."),
    M(PED, "Kako imenujemo znanstveno disciplino, ki se ukvarja z raziskovanjem vzgoje predšolskega otroka v vrtcu?", ["Specialna pedagogika.", "Obča pedagogika.", "Predšolska pedagogika.", "Družinska pedagogika."], "C", "Predšolska pedagogika proučuje vzgojo predšolskih otrok v vrtcu in družini."),
    M(PED, "Kdo vodi roditeljski sestanek oddelka v vrtcu?", ["Svetovalna delavka.", "Vzgojiteljica.", "Pomočnica vzgojiteljice.", "Ravnateljica."], "B", "Roditeljski sestanek oddelka vodi vzgojiteljica."),
    M(ZDR, "Pred oživljanjem", ["poškodovanca pregledamo, ali nima dodatnih poškodb.", "poškodovanca namestimo v bočni položaj.",
                              "preverimo odzivnost poškodovanca, sprostimo dihalno pot in preverimo dihanje.", "preverimo odzivnost poškodovanca in hitro začnemo masažo srca."], "C",
      "Najprej odzivnost, nato sprostitev dihalne poti in preverjanje dihanja; oživljamo le, če ne diha normalno."),
    M(RAZ, "Pojem območje bližnjega razvoja je uvedel", ["Piaget.", "Vigotski.", "Freud.", "Erikson."], "B", "Območje bližnjega razvoja je razlika med tem, kar otrok zmore sam, in tem, kar zmore s pomočjo odraslega."),
    M(PED, "Za katero obliko opazovanja gre pri opazovanju slik, filmov?", ["Neposredno.", "Postopno.", "Posredno.", "Nezanimivo."], "C", "Predmet opazujemo prek posrednika (slike, filma), ne v resnici."),
    M(RAZ, "Katera razvojna značilnost otroka se kaže v pripravljenosti, da sprejme mnenje drugega?", ["Sugestibilnost.", "Gnetljivost.", "Čutnost.", "Čustvenost."], "A", "Sugestibilnost je dovzetnost otroka za mnenje in vpliv drugih."),
    M(KUR, "Kako se imenuje skupina otrok, v katero so vključeni otroci od 2. do 4. leta starosti?", ["Homogena skupina.", "Mešana skupina.", "Heterogena skupina.", "Kombinirana skupina."], "D",
      "Kombinirani oddelek združuje otroke obeh starostnih obdobij (prvo do 3 let, drugo od 3 let)."),
    K(KUR, 7, "DA ali NE? (1) Apgarjev test izvedejo eno uro po rojstvu. (2) Pomočnica vzgojiteljice lahko vodi poldnevni program. (3) Ob odkritju uši okuženega otroka odstranimo iz igralnice. "
      "(4) V otrokovem razvoju poznamo kritična obdobja. (5) Po zakonu so otroci v vrtcu lahko največ 9 ur. (6) Načrtovanje življenja in dela v vrtcu je miselni proces. (7) Kompleksna čustva imenujemo tudi čustva samozavedanja.",
      "(1) NE, (2) NE, (3) NE, (4) DA, (5) DA, (6) DA, (7) DA",
      "(1) Apgar izvedejo 1 in 5 minut po rojstvu. (2) Program vodi vzgojiteljica. (3) Otroka ne izpostavljamo; obvestimo starše, ki ga oskrbijo doma."),
    K(RAZ, 2, "V predšolskem obdobju se začne tudi ______ hrbtenice. Zdrava odrasla hrbtenica ima obliko ______.", "ukrivljanje; črke S", ""),
    K(KUR, 2, "V oddelke prvega starostnega obdobja so vključeni otroci od ______ do ______ let, v oddelke drugega starostnega obdobja pa od ______ let do ______.", "11 mesecev do 3 let; 3 let do vstopa v šolo", ""),
    K(RAZ, 2, "Prva stopnja moralnega presojanja po Kohlbergu se imenuje ______. Zanjo je značilno tudi, da ______.",
      "predkonvencionalna; ena od: pomembna je velikost fizičnih posledic; pravilo jaz tebi, ti meni; presoja po pravilih staršev in vzgojiteljev (zunanji kriteriji) …", ""),
    K(ZDR, 2, "Prostor, kjer bodo otroci počivali, mora vzgojitelj pred počitkom ______, ______ in ______.", "tri od: počistiti, zatemniti, prezračiti, poskrbeti za ustrezno temperaturo in tišino …", "Za tri 2 točki, za dve 1 točka."),
    K(PED, 1, "Model moralne vzgoje, ki poudarja aktivno vlogo otroka v komunikaciji z vzgojiteljem, se imenuje ______.", "procesno-razvojni model", ""),
    K(RAZ, 1, "Z opisom vedenja otroka pojasnite separacijsko anksioznost.", "Mama odide iz prostora ali vidnega polja in otrok začne glasno jokati ter jo s pogledom in premikanjem išče.", "Pojavi se okoli 8. meseca."),
    K(RAZ, 1, "Pojasnite, v čem se kažeta spolna identiteta in spolna stabilnost.",
      "npr. otrok pravilno odgovori, ali je fantek ali punčka (identiteta); razume, da se spol s starostjo ne spremeni, ve, ali bo mamica ali očka (stabilnost)", ""),
    K(ZDR, 2, "Naštejte štiri prenašalce bolezni na ljudi, s katerimi se lahko srečamo v naših krajih.", "štiri od: pes, mačka, lisica, klop, glodavci …", ""),
    K(KUR, 1, "Navedite tri načine, kako se lahko financirajo programi predšolske vzgoje.", "javna sredstva, sredstva ustanovitelja (občine), plačilo staršev, donacije …", ""),
]

DEL2 = [
    S("Zoja ne želi jesti s priborom", [ZDR, RAZ], "Šestletna Zoja ne želi jesti z vilicami in nožem, zato jih vsakokrat vrže na tla.", [
        P(2, "Navedite štiri primere ustreznega ravnanja vzgojiteljice pri poteku kosila v drugi starostni skupini.",
          "štiri od: dovolj časa in prijetno vzdušje; spodbuja samostojnost in po potrebi pomaga; navaja na primerno vedenje pri mizi; spodbuja sodelovanje pri pospravljanju; otrok ne pita in jih spodbuja k pokušanju; "
          "je zgled pri uporabi pribora in vljudnostnih izrazov; ne grozi s hrano; upošteva izbiro …", ""),
        P(2, "Oblikujte predlog, kako bi vzgojiteljica Zoji lahko pomagala, da usvoji spretnost uporabe vilic in noža. Pojasnite, kako to vpliva na razvoj pozitivne samopodobe.",
          "npr. v igri vlog Zoja s pravim priborom reže »meso« igračam ali ob pesmici »Žiga žaga« odreže košček mehke hrane; vzgojiteljica jo pohvali za trud, pohvala krepi pozitivno samopodobo.", "Predlog in pojasnilo 2 točki, eno 1 točka."),
    ]),
    S("Miha brca storže", [PED, KUR], "Na sprehodu v gozdu Miha brca storže tako visoko, da občasno kakšen prileti drugemu otroku v hrbet ali glavo. Kljub opozorilom vzgojiteljice ne neha.", [
        P(3, "S tremi primeri pojasnite vzgojiteljičino ravnanje, ko otrok vzbuja pozornost z neprimernim vedenjem.",
          "vedenje ignorira in počaka, da preneha; ga opozori in prosi, da preneha zaradi lastne varnosti; ga opozori in prosi, da preneha zaradi varnosti drugih otrok", "Za tri 3 točke, za dve 2, za eno 1."),
        P(2, "Navedite štiri področja dejavnosti iz Kurikula za vrtce in jim določite primerno dejavnost za obisk gozda.",
          "štiri od: gibanje (hoja in tek po različnih površinah, ovire); jezik (poimenovanje predmetov, površin); umetnost (izštevanke, zvoki narave); narava (vreme, živo in neživo, vrsta gozda); družba (pravila, poklici v gozdu); matematika (oblike, orientacija, razvrščanje) …",
          "Štiri z dejavnostjo 2 točki; sicer 1 točka."),
    ]),
    S("Neža in prve besede", [RAZ, IGR, ZDR], "Neža je stara leto in pol in počasi usvaja prve besede. Navdušena je nad avtomobili. Tudi kadar vidi kolo ali skiro, pokaže nanj in reče »avto«.", [
        P(3, "Pojasnite pripisovanje preozkega in preširokega pomena besedam. Katero od obeh je opisano v zgornjem primeru?",
          "Preozek pomen: splošno ime otrok uporablja kot lastno ime (»muca« je le njegova muca). Preširok pomen: ime posploši na celo skupino (»oči« so vsi moški). V primeru je preširok pomen.", "Vsak del 1 točka."),
        P(2, "Navedite štiri vloge odraslega iz področja dejavnosti jezik, ki jih lahko uresničujemo v opisani situaciji.",
          "štiri od: govori v »neotroškem« jeziku; pozna otrokov razvoj in mu prilagodi pričakovanja; spodbuja izražanje občutij; prilagaja se otroku pri izbiri teme; bere primerne pravljice in pesmice; omogoča stik s knjižnim jezikom …", ""),
        P(1, "Kako vzgojiteljica ustrezno poskrbi za higieno rok pri Neži?", "Nežo pridrži in ji roke umije pod tekočo toplo vodo.", ""),
    ]),
    S("Ravnotežje pri gibalni urici", [RAZ, KUR, ZDR], "Vzgojiteljica pri gibalni urici otrokom naroči, naj dvignejo najprej levo in nato desno nogo. Triletnega Tomaža vsakokrat zanese, da skoraj pade.", [
        P(2, "Opišite dve značilnosti gibalnega razvoja v predšolskem obdobju, pri katerih imajo otroci lahko težave z ravnotežjem.",
          "dve od: tek je sprva hitra hoja s trdim stopanjem na celo stopalo; pri 2,5 leta skočijo sonožno; štiriletnik dobro lovi in meče žogo …", ""),
        P(2, "Zapišite tri načela uresničevanja ciljev Kurikula za vrtce, ki jih mora vzgojiteljica upoštevati v opisani situaciji.",
          "tri od: razvojno-procesni pristop; omogočanje izbire in drugačnosti; enake možnosti in upoštevanje različnosti; sodelovanje s starši …", "Za tri 2 točki, za dve 1 točka."),
        P(2, "Navedite štiri navodila, ki bodo omogočila varno izvedbo vaj v telovadnici.", "štiri od: upoštevanje navodil; brez divjanja, zaletavanja, plezanja, kričanja …", ""),
    ]),
    S("Razkužila in sodelovanje s starši", [ZDR, PED], "Starša na pogovorni uri zanima, kako je z uporabo razkužil v vrtcu.", [
        P(1, "Navedite tri konkretne primere, ko je v vrtcu potrebna uporaba razkužila.",
          "tri od: previjalna miza in roke po previjanju; tla po bruhanju; polulani ležalniki; stranišča; igrače, ki jih je poslinil bolan otrok …", ""),
        P(2, "Navedite pet pravic staršev, ki jih morajo upoštevati v vrtcu.",
          "pet od: postopno uvajanje; obvestilo o programih; sprotna izmenjava informacij; poglobljen razgovor o otroku; sodelovanje pri načrtovanju; po dogovoru sodelovanje pri vzgojnem delu; seznanjanje s pravicami in odgovornostmi …", ""),
        P(3, "S tremi primeri pojasnite profesionalnost strokovnih delavcev v komunikaciji s starši.",
          "tri od: pripravljenost za sodelovanje (lažje razumevanje otroka); konstruktivno reševanje konfliktov; spoštovanje zasebnosti družine (ne posegamo v način življenja); ob sumu zlorabe posvet s sodelavci in strokovnjaki …", ""),
    ]),
    S("Sara ne more zaspati", [RAZ, ZDR], "Priprava na počitek v kombiniranem oddelku. Petletna Sara ne more zaspati, vzgojiteljica pa vztraja, da mora zaspati.", [
        P(3, "Presodite in utemeljite, ali so v opisanem primeru zadovoljene otrokove čustvene potrebe. Poimenujte dve čustveni potrebi otroka.",
          "Niso, ker vzgojiteljica ne upošteva individualnih potreb in značilnosti otroka. Dve od: potreba po ljubezni, varnosti, uspehu, spoštovanju in priznavanju, koristnosti …", "Presoja z utemeljitvijo 1 točka, dve potrebi 2 točki."),
        P(2, "Predstavite ustrezno razporeditev ležalnikov in jo utemeljite.",
          "ena od: čim bolj razmaknjeni, da se ne motijo; vzgojitelj lahko pristopi do vsakega otroka; čim večja razdalja med glavami (manj prenosa okužb)", "Razporeditev z utemeljitvijo 2 točki."),
    ]),
    S("Uš na vzglavniku", [ZDR, PED], "Po počitku je vzgojiteljica na vzglavniku našla uš.", [
        P(2, "Navedite štiri ukrepe, s katerimi bo vzgojiteljica zmanjšala možnost širjenja uši.",
          "štiri od: preobleče posteljnino; obvestilo na oglasni deski; obvesti sosednje skupine; umakne in očisti plišaste igrače; umakne frizerski kotiček; pregleda svoje lasišče …", ""),
        P(2, "Poimenujte in opišite obliko sodelovanja, s katero starše obvestimo, da so se v skupini pojavile uši.",
          "obveščanje prek oglasne deske: obesimo obvestilo o ušeh, starše informiramo in prosimo za sodelovanje (pregled lasišča)", "Poimenovanje in opis 2 točki."),
    ]),
    S("Prijatelja v različnih skupinah", [KUR, RAZ], "Z novim šolskim letom so preoblikovali skupine. Prijatelja Tine in Peter nista več v isti skupini, zato Tine ne želi več v vrtec.", [
        P(2, "Zapišite štiri cilje predšolske vzgoje v vrtcu.",
          "štiri od: razumevanje in sprejemanje sebe in drugih; dogovarjanje; upoštevanje različnosti in sodelovanje; prepoznavanje čustev; radovednost, raziskovalni duh, domišljija; jezikovni razvoj; doživljanje umetnosti; znanja z različnih področij; "
          "telesni in gibalni razvoj, samostojnost pri higieni in skrbi za zdravje", "Za štiri 2 točki, za tri 1 točka."),
        P(2, "Opišite dva pomena odnosov z vrstniki za otrokov razvoj.",
          "dva od: prijateljstvo daje občutek vrednosti in samopotrjevanja; otroci s prijatelji raje hodijo v vrtec/šolo; prijatelji so čustvena opora ob stresu; vrstniške skupine dajejo občutek pripadnosti …", ""),
    ]),
]
