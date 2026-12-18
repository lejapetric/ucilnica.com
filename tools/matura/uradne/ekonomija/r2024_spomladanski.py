LETO = 2024
ROK = "spomladanski"
DATUM = "4. junij 2024"
RIC = {
    "pola1": "https://www.ric.si/mma/M241-701-1-1.pdf/2024100320223203/?m=1727979752",
    "pola2": "https://www.ric.si/mma/M241-701-1-2.pdf/2024100320223273/?m=1727979752",
    "ocenjevanje": "https://www.ric.si/mma/M241-701-1-3.pdf/2024100320223288/?m=1727979752",
}
MINUT = (90, 90)
TOCKE = (60, 60)

POLA1 = [
    N([OP], "Ekonomija je družboslovna veda, ki proučuje učinkovito razporejanje omejenih sredstev. Preglednico dopolnite.", [
        P(None, tabela(["Pojem", "Opredelitev"], [["", "Sposobnost učinkovitega organiziranja dela, narave in kapitala z namenom doseganja dobička, vpeljevanja novosti in prevzemanja tveganja pri poslovanju podjetja."], ["Proizvod", ""]])),
        P(1, "Kateri pojem je opredeljen?", "podjetništvo", ""),
        P(1, "Opredelite pojem proizvod.", "Dobrina, proizvedena v procesu proizvodnje (rezultat človekovega dela).", ""),
    ]),
    N([DEN], "Povežite funkciji denarja s primeri.", [
        P(None, povezi(["menjalni posrednik", "plačilno sredstvo"], ["Tjaša ob rezervaciji apartmaja plača 10 % najemnine.", "Maša v trafiki kupi bombone z bankovcem za pet evrov.", "Miha kupuje s kreditno kartico; banka mu denar odtegne enkrat na mesec.", "Ana prejme obvestilo o preveč plačani dohodnini; znesek ji bodo vrnili na račun."])),
        P(2, "Vpišite črke.", "B, A, B, B", "Menjalni posrednik je denar pri neposredni menjavi blaga za denar; plačilno sredstvo poravnava obveznosti (predplačila, odlog plačila, vračila)."),
    ]),
    N([OP], "Slika prikazuje Markovo premico alternativnih možnosti potrošnje (hrana in bencin). Bencin in hrana sta se podražila, bencin bolj kot hrana.", [
        P(2, "Pojasnite posledice podražitve za Markov nakup ob nespremenjenem dohodku.", "Marko bo zmanjšal nakup obeh dobrin, nakup bencina v večji meri (alternativni strošek hrane se je povečal).",
          "Premica se premakne navznoter, na osi bencina bolj kot na osi hrane."),
    ]),
    N([OP], "Trditve se nanašajo na proizvodne dejavnike. Vpišite DA ali NE.", [
        P(None, da_ne(["Brezposelne osebe uvrščamo med neaktivno prebivalstvo.", "Vsi energetski viri so neomejeni in medsebojno zamenljivi pri pridobivanju električne energije.", "Dejavnike, ki za svoje delovanje potrebujejo počitek, imenujemo kapital podjetja.", "Mizar za izdelavo mize potrebuje deske, vijake, lepilo, žago, kladivo, izvijač in drugo orodje ter stroje, kar predstavlja kapital njegovega podjetja."])),
        P(2, "Vpišite DA ali NE.", "NE, NE, NE, DA", "Brezposelni so del aktivnega prebivalstva. Počitek potrebuje delo, ne kapital."),
    ]),
    N([OP], "Slika prikazuje proizvodne možnosti stanovanj in hrane v državi Žad.", [
        P(1, "V gradbeni industriji so uvedli učinkovitejše metode dela. Vrišite ustrezen premik transformacijske krivulje.", "krivulja se razširi le na osi stanovanj, presečišče na osi hrane ostane", ""),
        P(1, "Potencialne možnosti proizvodnje hrane so se zmanjšale / ostale nespremenjene / povečale.", "ostale nespremenjene", ""),
    ]),
    N([PS], "V procesu reprodukcije nastanejo proizvodni stroški.", [
        P(1, "Opredelite spremenljive stroške (VC).", "Stroški, ki se spreminjajo z obsegom proizvodnje; če podjetje ne proizvaja, jih ni.", ""),
        P(1, "Prikažite jih grafično.", "naraščajoča krivulja VC iz izhodišča", ""),
    ]),
    N([PS], "Podjetje Rišempišem, d. o. o., proizvaja interaktivne table. Podatki za junij: kapital 2.687.500,00 EUR, fiksni stroški 150.000,00 EUR, variabilni stroški na tablo 320,00 EUR, prihodek 712.500,00 EUR, proizvedenih 750 tabel.", [
        P(1, "Izračunajte celotne proizvodne stroške.", "390.000,00 EUR", "150.000 + 320 · 750."),
        P(1, "Izračunajte rentabilnost.", "12 %", "(712.500 − 390.000) / 2.687.500 · 100 = 12 %."),
    ]),
    N([PS], "Trditve se nanašajo na proizvodne stroške kavarne Rogljiček, d. o. o. Vpišite DA, če trditev opisuje proizvodni strošek, in NE, če ga ne.", [
        P(None, da_ne(["Na teden porabijo 50 kilogramov kave.", "Za ogrevanje porabijo 105,30 m^3 plina.", "Letna obraba kavomata znaša 550,00 EUR.", "Za ogrevanje plačajo povprečno 95,00 EUR na mesec.", "Študentu za delo v strežbi nakažejo 230,00 EUR na mesec."])),
        P(2, "Vpišite DA ali NE.", "NE, NE, DA, DA, DA", "Strošek je v denarju izražen potrošek; količina kave ali plina je potrošek, ne strošek."),
    ]),
    N([PS], "Podjetje, ki proizvaja športne copate, je proizvodnjo povečalo z večjim številom zaposlenih. Slika prikazuje mejni in povprečni proizvod zaposlenih na dan.", [
        P(None, opis("krivulji MP in PP; točka A je vrh MP, točka B je presečišče MP in PP (vrh PP, pri treh delavcih), točka C je točka, kjer MP doseže nič (pri osmih delavcih).")),
        P(1, "Ekonomsko sprejemljiv interval zaposlovanja je med točkama A in B / A in C / B in C.", "B in C", "Od največjega PP do MP = 0."),
        P(1, "Utemeljite, zakaj je smiselno zaposliti več kot tri delavce.", "Celotni proizvod narašča vse do osmega delavca.", ""),
    ]),
    N([PS], "V dolgem obdobju v podjetjih nastanejo različni donosi.", [
        P(1, "Naraščajoči donosi obsega nastanejo, ko se poveča obseg nekaterih / vseh dejavnikov, kar vodi v več / manj kot sorazmerno povečanje proizvoda.", "vseh; več", ""),
        P(1, "Navedite en vzrok za naraščajoče donose.", "na primer specializacija (tehnična delitev dela), avtomatizacija, boljše proizvodne metode", ""),
    ]),
    N([TS], "", [
        P(2, "Navedite štiri značilnosti popolne konkurence.", "veliko kupcev in prodajalcev; homogeni izdelki; popolna mobilnost proizvodnih dejavnikov; popolne informacije", ""),
    ]),
    N([TS], "Tržne strukture se razlikujejo. Preglednico dopolnite.", [
        P(None, tabela(["Pojem", "Opredelitev"], [["", "Na trgu je sorazmerno majhno število precej močnih ponudnikov."], ["Monopol", ""]])),
        P(1, "Kateri pojem je opredeljen?", "oligopol", ""),
        P(1, "Opredelite monopol.", "Na trgu je eno samo podjetje (ponudnik).", ""),
    ]),
    N([PP], "Na trg tabličnih računalnikov vplivajo dejavniki ponudbe in povpraševanja. Povežite spremembe s primeri.", [
        P(None, povezi(["zmanjšanje obsega povpraševanja", "zmanjšanje ponudbe", "povečanje obsega povpraševanja", "povečanje povpraševanja"], ["Apple je zaradi pomanjkanja čipov proizvedel 80 namesto 90 milijonov kosov.", "Vlada je razglasila epidemijo, zato se je zelo povečal obseg dela od doma in šolanja na daljavo.", "Trgovine so zaradi tečajnih razlik zvišale ceno tabličnega računalnika.", "Trgovina je znižala ceno novega modela za kupce, ki so zamenjali staro napravo."])),
        P(2, "Vpišite črke.", "B, D, A, C", "Sprememba cene premika po krivulji (obseg), drugi dejavniki premaknejo krivuljo."),
    ]),
    N([EL], "Razvrstite dobrine od 1 (najnižji koeficient dohodkovne elastičnosti) do 4 (najvišji). Knjige so že označene s 3.", [
        P(2, "___ potovanje v tujino, ___ črno-beli televizorji, 3 knjige, ___ zelenjava", "potovanje 4, črno-beli televizorji 1, zelenjava 2", "Črno-beli televizor je inferiorna dobrina (negativen koeficient), zelenjava nujna, potovanje luksuzno."),
    ]),
    N([PP], "Slika prikazuje trg avtomobilov v Sloveniji v letu 2022 (S, D, R).", [
        P(1, "Vrišite spremembo zaradi svetovnega pomanjkanja polprevodnikov.", "ponudba se premakne v levo (S1)", ""),
        P(1, "Ravnotežna količina se je zmanjšala / povečala, cena znižala / zvišala.", "zmanjšala; zvišala", ""),
    ]),
    N([EL], "Cena osnovnega pralnega stroja se je s 350,00 EUR zvišala na 400,00 EUR, ponudba pa se je s 40.000 povečala na 45.000 kosov.", [
        P(1, "Izračunajte koeficient cenovne elastičnosti ponudbe.", "0,87 (0,88 po sredinski metodi)", "%ΔQ = 12,5 %, %ΔP = 14,29 %, E = 12,5 / 14,29 = 0,87."),
        P(1, "Ponudba je cenovno neelastična / elastična.", "cenovno neelastična", "Koeficient je manjši od 1."),
    ]),
    N([DEN], "Povežite oblike denarja s primeri.", [
        P(None, povezi(["kovanci", "bankovci", "knjižni denar"], ["Brezgotovinsko plačilo položnice na bankomatu.", "Andrej je časopis plačal z drobižem.", "ECB je konec leta 2021 prenehala izdajati petstotake.", "Uličnemu igralcu podarimo 1,00 EUR."])),
        P(2, "Vpišite črke.", "C, A, B, A", "Brezgotovinsko plačilo je knjižni (žiralni) denar (C); drobiž in 1 EUR sta kovanca (A); petstotak je bankovec (B)."),
    ]),
    N([PS], "Trditve se nanašajo na trge proizvodnih dejavnikov in dohodke. Vpišite DA ali NE.", [
        P(None, da_ne(["Neto plača je razlika med bruto plačo, prispevki za socialno varnost in dohodnino; delavec jo prejme na račun.", "Obresti so strošek izposoje kapitala in so izražene v odstotkih.", "Renta je cena za uporabo kapitala, s čimer se racionalizira uporaba kapitala.", "Podjetnik bo izposojene prihranke vložil v proizvodnjo ali drugo dejavnost, ki mu prinaša dobiček."])),
        P(2, "Vpišite DA ali NE.", "DA, NE, NE, DA", "Obresti so cena kapitala (obrestna mera je v odstotkih); renta je plačilo za zemljo."),
    ]),
    N([INF], "Realne plače so se zvišale za 5,5 %, cene življenjskih potrebščin pa so se znižale za 2,5 %.", [
        P(1, "Izračunajte spremembo nominalnih plač.", "+2,86 %", "1,055 · 0,975 = 1,0286."),
        P(1, "Kadar je rast nominalnih plač nižja / višja od rasti cen, se kupna moč zmanjša / ne spremeni / poveča.", "višja – poveča (ali nižja – zmanjša)", ""),
    ]),
    N([PS], "Prodaja ekoloških živil v EU narašča; povpraševanje je večje od ponudbe, za ekološko kmetijstvo pa je namenjenih le 7,5 % obdelovalne zemlje.", [
        P(1, "Večje povpraševanje po ekoloških živilih lahko na trgu kmetijskih zemljišč povzroči zmanjšanje / povečanje ravnovesne zemljiške rente.", "povečanje", ""),
        P(1, "Utemeljitev.", "Kmetje bodo želeli pridelati več, zato se poveča povpraševanje po zemljiščih, ob dani ponudbi zemlje pa renta zraste.", ""),
    ]),
    N([INF], "Prebivalstvo je najpomembnejši dejavnik ustvarjanja BDP.", [
        P(1, "Opredelite pojem brezposelne osebe.", "Nimajo zaposlitve, aktivno jo iščejo in bi jo sprejele.", ""),
        P(1, "Navedite obrazec za stopnjo brezposelnosti.", "U = brezposelni / aktivno prebivalstvo · 100", ""),
    ]),
    N([BDP], "Sredi leta 2021 je imela Slovenija 2.108.732 prebivalcev; priselilo se je 23.624, odselilo 21.144 prebivalcev.", [
        P(1, "Izračunajte stopnjo migracijskega salda.", "1,18 ‰", "(23.624 − 21.144) / 2.108.732 · 1000."),
        P(1, "Navedite dva razloga za priseljevanje tujcev.", "na primer delo, višji zaslužek, vojna ali politični razlogi", ""),
    ]),
    N([BDP], "Država Nauru je leta 2021 ustvarila BDP v višini 196.094.585,00 AUD in imela 10.873 prebivalcev.", [
        P(1, "Izračunajte BDP na prebivalca v AUD.", "18.035,00 AUD", ""),
        P(1, "Preračunajte v EUR (1 AUD = 0,6379 EUR).", "11.504,53 EUR", "18.035 · 0,6379."),
    ]),
    N([BDP], "Povežite dejavnike potencialnega BDP s primeri.", [
        P(None, povezi(["prebivalstvo", "naravno bogastvo", "proizvedeno bogastvo", "tehnološki napredek"], ["V gozdovih je bilo leta 2021 posekanega okoli 4 % manj lesa kot leto prej.", "Slovenija je šesto leto zapored povečala proračunsko financiranje raziskovalno-razvojne dejavnosti.", "Leta 2020 se je v Slovenijo priselilo 36.110 prebivalcev; podatki o njihovi starosti in izobrazbi.", "Investicije v osnovna sredstva so leta 2020 znašale 5,6 milijarde EUR."])),
        P(2, "Vpišite črke.", "B, D, A, C", "Gozd je naravno bogastvo (B); financiranje raziskav in razvoja je tehnološki napredek (D); priseljenci povečajo prebivalstvo in delovno silo (A); investicije v osnovna sredstva povečajo proizvedeno bogastvo (C)."),
    ]),
    N([POL], "Javnofinančni prihodki Slovenije oktobra 2022: tekoči prihodki 1.800.327.339 (davčni 1.720.159.398, nedavčni 80.167.941), kapitalski 26.676.927, donacije 167.861, transferni 814.181, sredstva iz EU 75.058.179, skupaj 1.903.044.488.", [
        P(2, "Davčni in ___ prihodki so tekoči prihodki; oktobra 2022 so obsegali ___ EUR, kar je ___ % vseh prihodkov.", "nedavčni; 1.800.327.339; 94,60 %", "1.800.327.339 / 1.903.044.488 · 100."),
    ]),
    N([POL], "Povežite funkcije fiskalne politike s trditvami.", [
        P(None, povezi(["alokacijska funkcija", "prerazdelitvena funkcija", "stabilizacijska in razvojna funkcija"], ["Vlada bo s 485 milijoni EUR krepila konkurenčnost in podpirala tehnološkorazvojna podjetja.", "Izredna denarna socialna pomoč države v finančni stiski.", "Delež javnih izdatkov za formalno izobraževanje je 5,4 % BDP."])),
        P(2, "Vpišite črke.", "C, B, A", "Krepitev konkurenčnosti in podpora razvojnim podjetjem je stabilizacijska in razvojna funkcija (C); socialna pomoč prerazdeljuje dohodek (B); izdatki za izobraževanje so alokacija sredstev za javne dobrine (A)."),
    ]),
    N([DEN, POL], "ECB je 15. 12. 2022 zvišala obrestno mero za 0,5 odstotne točke.", [
        P(1, "Zvišanje obrestne mere je ukrep" + izb(["ekspanzivne fiskalne politike.", "ekspanzivne denarne politike.", "restriktivne fiskalne politike.", "restriktivne denarne politike."]), "D", ""),
        P(1, "Utemeljite smiselnost ukrepa v boju proti inflaciji.", "Krediti se podražijo, zato se manj troši in investira, raven cen pa se zniža.", ""),
    ]),
    N([MM], "Trditve se nanašajo na plačilno bilanco Slovenije. Vpišite DA ali NE.", [
        P(None, da_ne(["Če ima tekoči račun presežek, ima tudi plačilna bilanca presežek, vendar ne v enakem znesku.", "V bilanci storitev so najpomembnejši prejemki in izdatki, povezani s turizmom in transportom.", "Velikost izvoza in uvoza blaga in storitev je prikazana v posebni bilanci, ki jo imenujemo trgovinska bilanca."])),
        P(2, "Vpišite DA ali NE.", "NE, DA, NE", "Plačilna bilanca je vedno uravnotežena; trgovinska bilanca zajema le blago."),
    ]),
    N([MM], "CEFTA je sporazum sedmih držav, ki vključuje medsebojno odpravo carin in zmanjšanje necarinskih ovir.", [
        P(1, "CEFTA je" + izb(["carinska unija.", "prostocarinsko območje.", "gospodarska unija."]), "B", "Ni skupne zunanje carine."),
        P(1, "Navedite dva cilja povezovanja držav v integracije.", "na primer specializacija in večja proizvodnja, prihranki obsega, večja konkurenca", ""),
    ]),
    N([MM], "Podjetje Slanik je leta 2021 za 1.500 kg polenovk plačalo 730.290,00 ISK, leta 2022 pa 5.190,00 EUR.", [
        P(1, "Ob tečaju 1 ISK = 0,0071 EUR v letu 2021 in nespremenjeni ceni v ISK je evro apreciiral / depreciiral / devalviral / revalviral.", "depreciiral", ""),
        P(1, "Utemeljitev.", "Leta 2021 so plačali 5.185,06 EUR, leta 2022 pa 5.190,00 EUR, torej je za isti znesek v ISK treba dati več evrov.", ""),
    ]),
]

POLA2 = [
    N([OP], "Štiričlanska družina Fras se odloča med najemom apartmaja v Izoli in na otoku Krku.", [
        P(1, "Opredelite pojem dobrina.", "Vsako sredstvo, ki zadovolji človekovo potrebo.", ""),
        P(1, "Navedite razliko med morsko in pitno vodo z vidika relativne redkosti.", "Morska voda je prosta dobrina, pitna voda pa relativno redka.", ""),
        P(1, "Opredelite pojem alternativni strošek.", "Neizbrana (žrtvovana) možnost.", ""),
        P(1, "Pojasnite primer alternativnega stroška za družino.", "Če izberejo Izolo, je alternativni strošek bivanje na Krku.", ""),
        P(1, "Izola stane 90,00 EUR na dan, Krk 120,00 EUR na dan, za najem imajo 1.800,00 EUR. Vrišite premico alternativnih možnosti.", "premica od 15 dni na Krku do 20 dni v Izoli", ""),
        P(1, "Prvih 12 dni so bili v Izoli, na Krku pa še največ ___ dni.", "6", "1.800 − 12 · 90 = 720, 720 / 120 = 6."),
        P(2, "Počitnice so podaljšali za 4 dni na Krku. Vrišite točko A in dopolnite: za najem so porabili ___ EUR.", "točka A (12, 10) zunaj premice; 2.280,00 EUR", "12 · 90 + 10 · 120."),
        P(2, "Utemeljite dva načina, kako je družina uresničila podaljšane počitnice.", "porabili so prihranke, namenjene drugim stroškom; denar so si izposodili", ""),
    ], naslov="Gospodinjstva in potrošna izbira"),
    N([PS], "Podjetje Ink, d. o. o., proizvaja nalivna peresa, črnilne vložke in flomastre. Podatki: kapital 4.847.764,00 EUR, prihodki 4.539.121,00 EUR, proizvodni stroški 4.725.251,04 EUR.", [
        P(1, "Izračunajte ekonomičnost.", "0,96", "4.539.121 / 4.725.251,04."),
        P(1, "Podjetje je poslovalo z dobičkom / izgubo.", "izgubo", ""),
        P(1, "Utemeljitev.", "Koeficient ekonomičnosti je manjši od 1 (prihodki so manjši od stroškov).", ""),
        P(1, "Opredelite produktivnost dela.", "Razmerje med ustvarjenim proizvodom in vloženim delom (časom).", ""),
        P(1, "Opredelite točko preloma (prag rentabilnosti).", "Celotni stroški so enaki celotnemu prihodku, poslovni izid je nič.", ""),
        P(None, "Podjetje ima 50 strojev; v proizvodnji dela 20 delavcev." + tabela(["Delavci", "CP", "MP", "PP"], [["20", "150.000", "", ""], ["21", "157.920", "", ""], ["22", "166.980", "", ""], ["23", "175.490", "", ""], ["24", "181.200", "", ""]])),
        P(2, "Izračunajte mejni in povprečni proizvod.", "MP: –; 7.920; 9.060; 8.510; 5.710. PP: 7.500; 7.520; 7.590; 7.630; 7.550", ""),
        P(3, "Delavci so fiksni / variabilni dejavnik. Zakon padajočega mejnega donosa se pojavi z zaposlitvijo ___ delavca. Pri 24 delavcih znaša povprečni proizvod ___ pisal na stroj na dan.", "variabilni; 23.; 3.624", "MP začne padati pri 23. delavcu; 181.200 / 50 strojev = 3.624."),
    ], naslov="Poslovanje podjetja v kratkem roku"),
    N([PP, EL], "V Sloveniji se več kot 11.000 čebelarjev ukvarja s pridelovanjem medu.", [
        P(None, tabela(["Cena (EUR/kozarec)", "6,00", "8,00", "10,00", "12,00", "14,00"], [["Ponudba (tisoč kozarcev)", "700", "750", "800", "850", "900"]])),
        P(1, "Vrišite krivuljo tržne ponudbe.", "naraščajoča premica S skozi točke iz preglednice", ""),
        P(1, "Opredelite pojem individualno povpraševanje.", "Povpraševanje posameznega kupca po dobrini pri različnih cenah.", ""),
        P(1, "Navedite dva objektivna dejavnika povpraševanja po medu.", "na primer dohodek, cena substitutov (marmelada), cena komplementov, število kupcev", ""),
        P(1, "Kupci kupijo 900 tisoč kozarcev po 6,00 EUR in 700 tisoč po 14,00 EUR. Vrišite krivuljo povpraševanja.", "padajoča premica D", ""),
        P(1, "Označite ravnotežno ceno in količino.", "10,00 EUR in 800 tisoč kozarcev", ""),
        P(1, "Opredelite cenovno elastičnost povpraševanja.", "Kako se kupci odzovejo na spremembo cene te dobrine (ceteris paribus).", ""),
        P(1, "Koeficient je −0,17. Če se cena zniža za 10 %, se ___.", "obseg povpraševanja poveča za 1,7 %", ""),
        P(1, "Pri znižanju cene medu z 10,00 na 8,00 EUR se je povpraševanje po dobrini A povečalo z 900 na 1.170 enot. Izračunajte koeficient križne elastičnosti.", "−1,5 (−1,17 po sredinski metodi)", "30 % / (−20 %) = −1,5."),
        P(2, "Dobrina A je komplementarna / substitutna, saj ju potrošnik uporablja vsako zase / skupaj.", "komplementarna; skupaj", ""),
    ], naslov="Trg in konkurenca"),
    N([PP, POL], "Gripa je nalezljiva bolezen s simptomi, ki se pokažejo nenadno in lahko trajajo tedne.", [
        P(1, "Opredelite tržno ravnotežje.", "Stanje, ko se obseg ponudbe in obseg povpraševanja izenačita.", ""),
        P(1, "Vrišite spremembo, ki jo povzroči podražitev pomembne surovine za zdravilo.", "ponudba se premakne v levo (S1)", ""),
        P(1, "Država je predpisala maksimalno ceno za novo protibolečinsko zdravilo. Navedite cilj ukrepa.", "zaščititi kupce pred previsoko ceno", ""),
        P(2, "Vrišite P_{max} in določite Q_{D} in Q_{S}.", "P_{max} pod ravnotežno ceno; Q_{S} na krivulji S, Q_{D} na krivulji D, Q_{D} > Q_{S}", ""),
        P(3, "Nastane presežna ponudba / presežno povpraševanje. Lahko se oblikuje ___ trg, na katerem bo cena nižja / enaka / višja.", "presežno povpraševanje; črni (vzporedni) trg; višja", ""),
        P(1, "Navedite en vir ponudbe na tem trgu.", "na primer zdravila, pretihotapljena iz tujine, ali zdravila kupcev, ki so jih kupili več, kot jih potrebujejo", ""),
        P(1, "Predlagajte in utemeljite ukrep, s katerim bi država v celoti dosegla cilj.", "na primer subvencije proizvajalcem ali uvoz manjkajočih zdravil: ponudba po predpisani ceni se poveča", ""),
    ], naslov="Trg in državna intervencija"),
    N([BDP, POL], "Razlike v gospodarski razvitosti med državami se ne zmanjšujejo.", [
        P(2, "Opredelite BDP.", "Tržna vrednost vseh končnih proizvodov in storitev, ki jih država proizvede v določenem obdobju.", ""),
        P(2, "Pri BDP upoštevamo geografsko / nacionalno načelo, pri BNP geografsko / nacionalno. BNP je bil nižji od BDP, ker so s tujimi dejavniki v Sloveniji ustvarili več / manj kot z domačimi v tujini.", "geografsko; nacionalno; več", ""),
        P(2, "Struktura BDP 2019: 2,3 %, 33,0 %, 64,7 %. Pripišite dejavnosti.", "kmetijstvo 2,3 %; industrija 33,0 %; storitve 64,7 %", ""),
        P(1, "Navedite temeljno nalogo državnega zbora.", "sprejema zakone", ""),
        P(None, tabela(["", "Hrvaška", "Slovenija"], [["prebivalci", "3.878.981", "2.107.180"], ["rast realnega BDP (%)", "5,2", "3,4"], ["BDP/prebivalca (EUR)", "14.726", "24.770"], ["inflacija (%)", "13,5", "10,3"], ["nezaposlenost (%)", "6,7", "4,0"], ["pokritost uvoza z izvozom (%)", "67,4", "93,9"]])),
        P(3, "Ocenite, katera država bolje uresničuje cilje stabilne cene, polna zaposlenost in uravnotežena menjava s tujino.", "Slovenija pri vseh treh: nižja inflacija (10,3 %), nižja nezaposlenost (4,0 %), višja pokritost uvoza z izvozom (93,9 %).", ""),
    ], naslov="Bruto domači proizvod (BDP) in ekonomska politika"),
    N([BDP, POL], "Prebivalci so pomemben dejavnik BDP. Socialno razlikovanje in revščina se pojavljata v vsaki državi.", [
        P(None, tabela(["Leto", "Prebivalci", "Živorojeni", "Umrli", "Rodnost (‰)", "Smrtnost (‰)", "Naravna rast (‰)"], [["2020", "2.095.861", "18.767", "", "8,95", "11,46", "–2,51"], ["2021", "2.108.977", "18.984", "23.261", "", "11,03", ""]])),
        P(1, "Izračunajte število umrlih v letu 2020.", "24.019", "11,46 · 2.095.861 / 1000."),
        P(1, "Izračunajte stopnjo rodnosti za leto 2021.", "9,00 ‰", "18.984 / 2.108.977 · 1000."),
        P(1, "Izračunajte stopnjo naravne rasti za leto 2021.", "−2,03 ‰", "9,00 − 11,03."),
        P(1, "Opredelite pojem migracijski saldo.", "Razlika med priselitvami in odselitvami.", ""),
        P(2, "Pojasnite kazalnika: prag tveganja revščine 9.249,00 EUR in stopnja tveganja revščine 11,7 %.", "Enočlansko gospodinjstvo je potrebovalo vsaj 9.249 EUR letno, da je bilo nad pragom (60 % mediane); 11,7 % ljudi je živelo pod pragom.", ""),
        P(1, "Ginijev koeficient 2019: Hrvaška 28,9 %, Slovenija 24,4 %. Za državljane katere države je podatek ugodnejši?", "Slovenije", ""),
        P(1, "Utemeljitev.", "Nižji Ginijev koeficient pomeni bolj enakomerno porazdelitev dohodkov.", ""),
        P(1, "Navedite funkcijo fiskalne politike, s katero država zmanjšuje socialne razlike.", "prerazdelitvena funkcija", ""),
        P(1, "Pojasnite jo.", "S progresivno obdavčitvijo vzame več tistim z višjimi dohodki in s transferji pomaga socialno šibkejšim.", ""),
    ], naslov="Prebivalci, socialno razlikovanje in revščina"),
]
