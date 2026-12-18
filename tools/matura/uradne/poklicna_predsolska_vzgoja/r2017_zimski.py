# Vzgoja predšolskega otroka, poklicna matura, zimski rok 2017 (P173-S310-1-1 in 1-2, 2. februar 2018). Naloge RIC, rešitve po
# navodilih za ocenjevanje P173-S310-1-3; razlage so naše. Do leta 2019 je izpit imel dve izpitni poli. Izbire A, B, C, Č so tu A–D.
LETO, ROK = 2017, "zimski"
DATUM = "petek, 2. februar 2018"
MINUT = (30, 60)
TOCKE = (30, 40)
RIC = {
    "pola1": "https://www.ric.si/mma/p173-s310-1-1/2018040611041219/?m=1523005330",
    "pola2": "https://www.ric.si/mma/p173-s310-1-2/2018040611041331/?m=1523005331",
    "ocenjevanje": "https://www.ric.si/mma/p173-s310-1-3/2018040611041475/?m=1523005332",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

POLA1 = [
    M(PED, "Česa vzgojitelj ne sme početi?", ["Predlagati in spodbujati.", "Usmerjati, preverjati in popravljati.", "Urejati in sankcionirati.", "Zastraševati, poniževati in telesno kaznovati."], "D", "Zastraševanje, poniževanje in telesno kaznovanje so prepovedani in kršijo otrokove pravice."),
    M(RAZ, "Otrok, ki se blago in počasi odziva, počasi prilagaja spremembam in razmeroma težko sprejema novosti, je najverjetneje", ["težaven tip temperamenta.", "kaotičen tip temperamenta.", "počasen tip temperamenta.", "lahko vzgojljiv tip temperamenta."], "C",
      "Thomas in Chess: lahek, težaven in počasen (počasi se ogreje) tip temperamenta."),
    M(KUR, "Največ koliko otrok je po veljavnem zakonu lahko v oddelku 2. starostnega obdobja?", ["17 otrok.", "19 otrok.", "22 otrok.", "24 otrok."], "D",
      "Homogeni oddelek 2. obdobja: 22 otrok, s fleksibilnim normativom do 24."),
    M(KUR, "Pravnoformalni okvir za delovanje vrtca", ["so zapisi in predlogi.", "so zakoni in pravilniki.", "je Kurikulum za vrtce.", "je Bela knjiga o vzgoji in izobraževanju."], "B", "Pravnoformalni okvir delovanja vrtca določajo zakoni in pravilniki (npr. Zakon o vrtcih); kurikulum je strokovni dokument."),
    M(KUR, "Katero načelo uresničevanja ciljev Kurikula za vrtce poudarja povezanost med družino in vrtcem?", ["Načelo sodelovanja z okoljem.", "Načelo vertikalne povezanosti.", "Načelo horizontalne povezanosti.", "Načelo razvojno-procesnega pristopa."], "B",
      "Vertikalna povezanost: družina–vrtec–šola (prim. jesenski rok 2019)."),
    M(PED, "Kako imenujemo proces, v katerem vsi udeleženci sprejemajo, pošiljajo in interpretirajo sporočila?", ["Komunikacija.", "Karakterizacija.", "Konzervacija.", "Konkretizacija."], "A", "Komunikacija je proces, v katerem udeleženci pošiljajo, sprejemajo in razlagajo sporočila."),
    M(RAZ, "Jasna ali specifična navezanost je", ["stopnja v razvoju navezanosti.", "tip navezanosti.", "strategija odzivanja pri izbruhu togote.", "stopnja razvoja v razvoju čustev."], "A",
      "Tipi navezanosti so varna, izogibajoča, ambivalentna, dezorganizirana; jasna navezanost je stopnja (3.)."),
    M(ZDR, "Ograja, ki obdaja igrišče vrtca, mora biti visoka vsaj", ["1,00 m.", "1,20 m.", "1,50 m.", "2,00 m."], "B", "Po normativih mora biti ograja igrišča vrtca visoka vsaj 1,20 m."),
    M(PED, "Otrokovo učenje je odvisno od interakcije med odraslim in otrokom. Ta interakcija mora biti", ["posebna.", "pozitivna.", "nedosledna.", "negativna."], "B", "Za uspešno učenje mora biti interakcija med odraslim in otrokom pozitivna: spoštljiva, spodbudna in topla."),
    K(KUR, 7, "DA ali NE? (1) Poldnevni program v vrtcu traja od 4 do 6 ur. (2) Ustrezna vlažnost igralnice v vrtcu je med 40 % in 60 %. "
      "(3) V vrtčevski skupini ustvarjamo vzdušje, v katerem vlada tekmovalna napetost. (4) Kadar se novorojenčkovi refleksi pojavljajo dlje, kot je pričakovano, lahko nakazujejo zastoj v razvoju. "
      "(5) Eno od načel razvoja pozornosti je od pasivne k aktivni pozornosti. (6) Starši so pri izbiri vrtca vezani na vrtec v občini stalnega ali začasnega prebivališča. "
      "(7) Pri sodelovanju s starši upoštevamo družinsko zasebnost.",
      "(1) DA, (2) DA, (3) NE, (4) DA, (5) DA, (6) NE, (7) DA",
      "(3) vzdušje naj bo sproščeno in sodelovalno. (6) starši lahko izberejo katerikoli vrtec."),
    K(RAZ, 1, "Če otrok doživi premočne čustvene travme, se lahko pojavijo tako imenovana ___ obolenja, ki se kažejo kot pomanjkanje apetita, driska, kožni izpuščaji, bolečine v trebuhu ...",
      "psihosomatska", ""),
    K(RAZ, 2, "Vigotski pravi, da se z razvojem mišljenja zunanji monolog ___. Pravi tudi, da ima pri razvoju mišljenja ključno vlogo otrokova ___.",
      "ponotranji; igra", ""),
    K(PED, 2, "Otrokove pravice so pravice ___ in ___, zapisane so v ___.",
      "otrok in mladostnikov do 18. leta; v Konvenciji o otrokovih pravicah", "Tri pravilne 2 točki, dve 1."),
    K(RAZ, 2, "V predoperativnem obdobju razvoja mišljenja se pojavijo ___ funkcije. Ta sposobnost otrokom omogoča, da razmišljajo o stvareh, ki trenutno niso ___ prisotne.",
      "simbolne; fizično (dejansko)", "Simbolna funkcija omogoča jezik, simbolno igro in odloženo posnemanje."),
    K(ZDR, 2, "Otroci v vrtcu lahko spijo na ležalnikih, ki morajo biti označeni z ___ in jih preoblačimo ___.",
      "imenom (znakom, simbolom) otroka; vsaj na 14 dni (po potrebi)", ""),
    K(RAZ, 1, "Opišite primer razvojnega strahu pri predšolskem otroku.",
      "Ena od: dojenčki se bojijo glasnih pokov in hrupa aparatov; malčki velikih živali, temnih prostorov, sesalnika; v 3. in 4. letu ločitve od staršev, teme, žuželk; v 5. in 6. letu hudih sanj, nadnaravnih bitij, divjih živali, neviht.", ""),
    K(ZDR, 2, "Otroci v vrtcu preživijo večino časa v copatah. Navedite štiri značilnosti ustreznih otroških copat.",
      "Štiri od: nedrseč podplat, nepremočljiv podplat, zračnost, stabilnost (oprijem pete), enostavno obuvanje.", ""),
    K(PED, 1, "Kaj je zunanja odgovornost posameznika?",
      "Odgovornost do družbenih in kulturnih vrednot ter vrednostnih sistemov, ki so zunaj človeka in temeljijo na razumskem razmišljanju.", ""),
    K(RAZ, 1, "S primerom pojasnite pojem abstraktno mišljenje.",
      "Npr. predvidevamo, kaj bi se zgodilo, če na Zemlji ne bi bilo težnosti; razumemo metafore (»počasen kot želva«) ali simbole (H2O).",
      "Mišljenje brez opore v konkretnih predmetih; razvije se v formalnologičnem obdobju."),
]

POLA2 = [
    S("Priprava na počitek", [ZDR], "Otroci prvega starostnega obdobja se pripravljajo na počitek.", [
        P(2, "Opišite, kako vzgojiteljica ustrezno uredi prostor.",
          "Prostor je čist, prezračen in delno zatemnjen; ležalnike razporedi tako, da lahko pristopi do vsakega otroka.", ""),
        P(1, "Ali morajo vsi otroci spati? Utemeljite.",
          "Načeloma da, ker otroci do tretjega leta potrebujejo dnevni počitek; če otrok ne zaspi, ga ne silimo.", ""),
        P(1, "Navedite štiri zunanje dejavnike, ki lahko zmotijo spanje.",
          "Hrup, močna svetloba, neustrezna temperatura (prevroče, prehladno), neudobna spalna površina.", ""),
    ]),
    S("Jesenski gozd", [ZDR, KUR], "Vzgojiteljica načrtuje obisk jesenskega gozda v bližini vrtca.", [
        P(2, "Opišite, kaj mora storiti pred izvedbo dejavnosti, da bo ta varna.",
          "Predhodno si ogleda gozd; obvesti starše; pogovori se z otroki (kam gredo, kaj bodo videli, pravila vedenja).", "Tri 2 točki, dve 1."),
        P(1, "Navedite dve strupeni rastlini z jesenskimi plodovi, ki bi lahko privabili otroke.",
          "Dve od: črni trn, trdoleska, tisa, glog, brogovita, jerebika, bršljan.", "Ključ RIC navaja tudi rastline, ki so le pogojno strupene (npr. surovi plodovi)."),
        P(1, "Kateri so trije najpogostejši simptomi ob zastrupitvi s strupenimi rastlinami?",
          "Tri od: bolečine v trebuhu, trebušni krči, bruhanje, driska, vrtoglavica, slabost.", ""),
        P(2, "Navedite štiri področja dejavnosti iz Kurikula za vrtce in jim določite primerno dejavnost za obisk jesenskega gozda.",
          "Štiri od: gibanje (hoja po različnih površinah, premagovanje ovir); jezik (poimenovanje rastlin in dreves); umetnost (posnemanje zvokov narave, fotografiranje); narava (prepoznava rastline, živo in neživo); "
          "družba (pravila vedenja, poklici v gozdu); matematika (oblike, orientacija, razvrščanje).",
          "Štiri z dejavnostjo 2 točki; tri z dejavnostjo ali štiri brez 1."),
    ]),
    S("Sodelovanje s starši", [PED, KUR], "Sodelovanje med vrtcem in starši je pomemben vidik kakovosti predšolske vzgoje.", [
        P(2, "Navedite pet nalog (pristojnosti), ki jih mora vzgojiteljica upoštevati pri sodelovanju z otrokovimi starši.",
          "Pet od: spoštuje zasebnost, kulturo, jezik, vero in vrednote družin; varuje osebne podatke; omogoča sprotno izmenjavo informacij; obvešča prek oglasne deske; pripravi roditeljske sestanke in pogovorne ure; "
          "ima pravico do strokovne avtonomije; vabi starše k sodelovanju pri dejavnostih.",
          "Pet ali štiri 2 točki, tri ali dve 1."),
        P(2, "Navedite pet najpomembnejših pravic staršev, ki jih poudarja načelo sodelovanja s starši.",
          "Pet od: postopno uvajanje otroka; obvestila o programih; sprotna izmenjava informacij; poglobljen razgovor o otroku; sodelovanje pri načrtovanju življenja v vrtcu; sodelovanje pri vzgojnem delu po dogovoru; "
          "seznanjanje s pravicami in odgovornostmi; dostopna publikacija vrtca; obveščanje o dejavnostih v oddelku.",
          "Pet ali štiri 2 točki, tri ali dve 1."),
    ]),
    S("Stimulativna igralnica", [KUR], "", [
        P(4, "S štirimi primeri pojasnite, kako uredimo igralnico v vrtcu za otroke prvega starostnega obdobja, da ustreza zahtevi/kriteriju stimulativnosti prostora.",
          "Štiri od: tematski kotički (knjižni, simbolna igra, gradniki); kotiček za umik v zasebnost; vsaj en fleksibilen kotiček; stene odsevajo vsebino dela (plakati, fotografije, jedilnik, koledar); "
          "police in panoji za izdelke, ki jih otroci urejajo sami; igrače pregledno urejene v višini otrokovih oči in dosegljive.",
          "Vsak primer 1 točka."),
    ]),
    S("Andrej in Rok pri športu", [RAZ, ZDR], "Šestletna Andrej in Rok se redno udeležujeta športnih dejavnosti. Andrej enkrat tedensko obiskuje gibalne urice, Rok trikrat tedensko hodi na dveurni trening gimnastike.", [
        P(2, "Pojasnite, kako bodo opisane telesne dejavnosti najverjetneje vplivale na razvoj otrok.",
          "Zmerna vadba (Andrej) spodbuja dober telesni in gibalni razvoj; pretirana vadba (Rok) je lahko prevelika obremenitev in zaviralno vpliva na telesni razvoj.", ""),
        P(3, "Navedite in opišite še tri dejavnike okolja, ki lahko vplivajo na telesni in gibalni razvoj otrok.",
          "Socioekonomske razmere (izobrazba in dohodek staršev, prehrana, dostop do športa); kakovost zdravstvene oskrbe (cepiva, pre- in postnatalna nega); urbanizacija (manj fizičnega dela, več športnih površin); "
          "letni časi in podnebje (višina raste bolj poleti, masa jeseni in pozimi); stres in pomanjkanje čustvene bližine (zavira izločanje rastnega hormona).",
          "Ključ RIC piše »dve od« za 3 točke, čeprav naloga zahteva tri dejavnike; navajamo vse možne."),
    ]),
    S("Opazovanje besednega zaklada", [PED, RAZ], "Vzgojiteljica želi preveriti razlike med dečki in deklicami v besednem zakladu. Vsak dan bo 30 minut opazovala otroke med igro in natančno zapisovala njihov pogovor ter okoliščine.", [
        P(1, "Katero tehniko opazovanja bo uporabila vzgojiteljica?", "Anekdotski zapiski.", ""),
        P(4, "Navedite in opišite še dve tehniki opazovanja.",
          "Dve od: dnevnik (vsakodnevno zapisovanje dogodkov, običajno ga pišejo starši, zlasti mejnike); zapisovanje kritičnih dogodkov (opazovalec čaka na določeno vedenje in opiše potek); "
          "ček lista (seznam vedenj; v določenem času označujemo, ali se je pojavilo); ocenjevalna lestvica (označujemo stopnjo izraženosti vedenja).",
          "Dve z opisom 4 točke; dve in en opis 3; dve brez opisa ali ena z opisom 2; ena brez opisa 1."),
        P(2, "Ali lahko vzgojiteljica ugotovitve svojega opazovanja posploši na vse predšolske otroke? Svoj odgovor utemeljite.",
          "Ne. Vzorec (ena skupina) ni reprezentativen, zato ugotovitve veljajo le za njeno skupino.", "Odgovor 1 točka, utemeljitev 1."),
    ]),
    S("Vesna in punčkina obleka", [PED], "Petletna Vesna je med igro poškodovala punčkino obleko. Po pogovoru z vzgojiteljico se odloči, da bo punčko odnesla domov in ji z mamino pomočjo sešila novo obleko.", [
        P(1, "Poimenujte metodo socialnega učenja.", "Restitucija.", "Otrok sam popravi škodo, ki jo je povzročil."),
        P(3, "Navedite šest pogojev za uporabo te metode.",
          "Šest od: napake so dovoljene; povračilo je iskreno; odsotnost jeze; povzročitelj se mora potruditi; povračilo zadovolji oškodovanca; poteka v zvezi s storjenim prekrškom; vezana je na vrednoto; "
          "povzročitelja ne kritiziramo in mu ne vzbujamo krivde.",
          "Šest 3 točke, pet ali štiri 2, tri ali dve 1."),
    ]),
    S("Luka in Vid v peskovniku", [IGR, RAZ], "Dveletna Luka in Vid opazujeta starejše otroke v peskovniku. Želita graditi gradove, a ne znata napolniti vedra z mivko. Veliko sprašujeta in vztrajata pri gradnji.", [
        P(1, "Katera razvojna značilnost otroka je opisana v primeru?", "Radovednost in motiviranost (usmerjenost v igro).", ""),
        P(5, "Kakšen je pomen igre za otrokov razvoj? Navedite pet značilnosti.",
          "Pet od: razvija čutila, zaznave in predstave; bogati domišljijo; primerja, raziskuje, sklepa, rešuje probleme (mišljenje, govor); razvija opazovanje; pridobiva izkušnje o lastnostih predmetov; "
          "dojema kakovostne in količinske lastnosti (daljše–krajše, večje–manjše); okolje mu postaja razumljivejše.",
          "Vsaka značilnost 1 točka."),
    ]),
]
