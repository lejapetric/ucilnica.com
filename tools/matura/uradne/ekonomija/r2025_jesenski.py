LETO = 2025
ROK = "jesenski"
DATUM = "29. avgust 2025"
RIC = {
    "pola1": "https://www.ric.si/mma/M252-701-1-1.pdf/2026041009063846/?m=1775804798",
    "pola2": "https://www.ric.si/mma/M252-701-1-2.pdf/2026041009063875/?m=1775804798",
    "ocenjevanje": "https://www.ric.si/mma/M252-701-1-3.pdf/2026041009063808/?m=1775804798",
}
MINUT = (90, 90)
TOCKE = (60, 60)

POLA1 = [
    N([OP], "Ekonomija je veda, ki proučuje izbiro posameznika ali družbe. Dopolnite preglednico tako, da opredelite naveden pojem in za navedeno opredelitev določite ustrezen pojem.", [
        P(None, tabela(["Pojem", "Opredelitev"], [["potreba", ""], ["", "Vsako sredstvo, ki zadovolji človekovo potrebo in zagotavlja koristnost."]])),
        P(1, "Opredelite pojem potreba.", "Potreba je občutek pomanjkanja.", ""),
        P(1, "Kateri pojem je opredeljen?", "dobrina", ""),
    ]),
    N([PP], "Povprečen človek zaužije do 300 mg kofeina na dan, večinoma s kavo, pravim čajem, čokolado ter gaziranimi ali energijskimi pijačami.", [
        P(2, "Kava in sladkor sta ___ dobrini, kava in energijska pijača pa sta ___ dobrini.", "dopolnjujoči se (komplementarni); nadomestni (substitutni)",
          "Sladkor uporabljamo skupaj s kavo, energijska pijača pa lahko kavo nadomesti kot vir kofeina."),
    ]),
    N([OP], "Trditve se nanašajo na temeljna ekonomska vprašanja. Vpišite DA ali NE.", [
        P(None, da_ne(["Odgovor na vprašanje, za koga proizvajati dobrine, pojasnjuje razdelitev dohodkov in premoženja med ljudi.",
                       "Tehnološka izbira v državi, ki je odvisna od znanja, sredstev in tehnoloških postopkov, je odgovor na vprašanje, za koga proizvajati.",
                       "Odločitev, katere proizvode bodo proizvajali v kmetijstvu, industriji in storitvah, pojasnjuje odgovor na vprašanje, kaj in koliko proizvajati.",
                       "Proizvodna izbira, ki določa okvire za potrošnjo v državi, je odgovor na vprašanje, kako proizvajati."])),
        P(2, "Vpišite DA ali NE.", "DA, NE, DA, NE", "Tehnološka izbira odgovarja na vprašanje kako, proizvodna izbira pa na vprašanje kaj in koliko."),
    ]),
    N([OP], "Anže prejema mesečno žepnino. Slika prikazuje njegovo premico cene (obleka in obutev) in nakupno odločitev v točki A; točka B leži desno od A, zunaj premice, pri enaki količini obleke.", [
        P(2, "Obkrožite dve pravilni trditvi. Anžetova nakupna odločitev v točki B je možna, če" + izb(["z dano žepnino kupi več obutve in manj obleke.", "najame posojilo in kupi enako količino obleke in več obutve.", "z dodatnim zaslužkom od študentskega dela kupi dodatno obutev.", "kupi enako količino obleke, pri tem pa prihrani nekaj žepnine."]),
          "B, C", "Točka B je zunaj premice, zato je dosegljiva le z dodatnim denarjem (posojilo ali zaslužek)."),
    ]),
    N([OP], "Ana kupuje čevlje po ceni 50,00 EUR in obleke po ceni 25,00 EUR.", [
        P(None, tabela(["Količina (Q)", "0", "1", "2", "3", "4"], [["TU obleke", 0, 35, 65, 90, 110], ["MU čevljev", "/", 45, 40, 30, 20]])),
        P(1, "Z izračunom utemeljite Anino optimalno izbiro nakupa, če bi kupila dva para čevljev.", "MU obleke = 40 / 50 · 25 = 20",
          "Ravnotežje: MU_{č}/P_{č} = MU_{o}/P_{o}. Pri dveh parih čevljev je MU_{č} = 40, zato mora biti MU obleke 40 · 25 / 50 = 20. Mejne koristnosti oblek so 35, 30, 25, 20."),
        P(1, "Anina optimalna izbira nakupa je ___ obleka/-i/-e in dva para čevljev.", "4", "MU = 20 ima četrta obleka (110 − 90)."),
    ]),
    N([PS], "Podjetje v proizvodnem procesu učinkovito kombinira proizvodne dejavnike.", [
        P(1, "Opredelite pojem akumulacija kapitala.", "Lastnik del dobička ali celoten dobiček prihrani in ga ne porabi za lastne potrebe.", ""),
        P(1, "Pojasnite, zakaj podjetje akumulira kapital.", "Da ga vloži v proizvodnjo in tako poveča dobiček, ohrani konkurenčnost ali raste.", ""),
    ]),
    N([PS], "Preglednica prikazuje stroške manjšega proizvodnega podjetja.", [
        P(None, tabela(["Q", "TC (EUR)", "FC (EUR)", "VC (EUR)", "MC (EUR)", "AC (EUR)"], [["0", "6.000,00", "", "", "/", "/"], ["1", "", "", "4.000,00", "", ""], ["2", "", "", "6.000,00", "", ""]])),
        P(2, "Izračunajte manjkajoče stroške.", "Q = 0: FC 6.000, VC 0; Q = 1: TC 10.000, FC 6.000, MC 4.000, AC 10.000; Q = 2: TC 12.000, FC 6.000, MC 2.000, AC 6.000",
          ["Pri Q = 0 so vsi stroški fiksni: FC = 6.000.", "TC = FC + VC, MC = ΔTC, AC = TC / Q."]),
    ]),
    N([PS], "Podjetje na trgu ustvari prihodek.", [
        P(1, "Opredelite pojem celotni prihodek podjetja.", "Denarni znesek, ki ga podjetje ustvari s prodajo dobrin: TR = P · Q.", ""),
        P(1, "Grafično prikažite celotni prihodek ob nespremenjeni prodajni ceni.", "premica TR skozi izhodišče", "Pri stalni ceni TR narašča sorazmerno s Q."),
    ]),
    N([PS], "V podjetju Metal so leta 2023 delavci proizvedli 50.000 izdelkov, produktivnost dela je bila 2.500 izdelkov na delavca. V podjetju Kovina je 25 delavcev proizvedlo 60.000 izdelkov.", [
        P(1, "Izračunajte produktivnost dela v podjetju Kovina.", "2.400 izdelkov na delavca", "60.000 / 25 = 2.400."),
        P(1, "Bolj produktivno je bilo podjetje Metal / Kovina, ker ___.", "Metal; je delavec v povprečju izdelal 100 izdelkov več", ""),
    ]),
    N([PS], "Podjetji Metal in Kovina sta vse izdelke prodali po 3,50 EUR. Vpišite DA ali NE.", [
        P(None, tabela(["", "Metal", "Kovina"], [["Količina (Q)", "50.000", "60.000"], ["Kapital (K)", "600.000,00", "500.000,00"], ["Celotni stroški (TC)", "180.000,00", "200.000,00"]])),
        P(None, da_ne(["Donos podjetja Kovina je znašal 2,00 EUR na vsak evro vloženega kapitala.", "Podjetje Metal je poslovalo z izgubo, njegova donosnost je bila negativna.", "Celotni prihodki podjetja Kovina so presegali celotne prihodke podjetja Metal za 20 %.", "Podjetje Metal ima več kapitala, nižje celotne stroške in je poslovalo bolj donosno kot podjetje Kovina."])),
        P(2, "Vpišite DA ali NE.", "NE, DA, DA, NE",
          ["Metal: TR = 175.000, dobiček −5.000 (izguba). Kovina: TR = 210.000, dobiček 10.000, rentabilnost 10.000 / 500.000 = 0,02.", "210.000 / 175.000 = 1,2, torej 20 % več."]),
    ]),
    N([PP], "", [
        P(2, "Opredelite pojem splošni zakon povpraševanja.", "Obseg povpraševanja se spreminja v obratni smeri od spremembe cene, ob nespremenjenih drugih okoliščinah.", ""),
    ]),
    N([PP], "Na trg smuči v Sloveniji vplivajo številni dejavniki. S črko označite spremembo, ki jo opisuje primer.", [
        P(None, povezi(["zmanjšanje povpraševanja", "povečanje obsega povpraševanja", "zmanjšanje ponudbe"], ["Povečanje povpraševanja po deskah, ki so ga spodbudili izjemni rezultati slovenskih deskarjev.", "Znižanje cene smuči.", "Vremenske razmere, ki omogočajo v treh zimskih mesecih le 20 dni smuke.", "Zmanjšanje uvoza smuči iz Avstrije in Italije."])),
        P(2, "Vpišite črke.", "A, B, A, C", "Deske so substitut, zato pade povpraševanje po smučeh. Nižja cena pomeni premik po krivulji. Manj uvoza zmanjša ponudbo."),
    ]),
    N([EL], "Slika prikazuje trg marelic v Malem Dolu.", [
        P(None, opis("padajoča krivulja povpraševanja D; pri 6,00 EUR/kg je količina 5 tisoč kg, pri 7,00 EUR/kg 3 tisoč kg (os P od 6,00 do 8,00 EUR, os Q od 1 do 5 tisoč kg).")),
        P(2, "Povpraševanje je cenovno elastično / neelastično, saj se ob zvišanju cene prihodek ponudnikov poveča / zmanjša na ___ EUR.", "elastično; zmanjša; 21.000,00 EUR",
          "Pri elastičnem povpraševanju višja cena zmanjša prihodek; nova točka s slike: 7,00 EUR · 3.000 kg = 21.000 EUR."),
    ]),
    N([EL], "Povežite koeficiente dohodkovne elastičnosti s trditvami.", [
        P(None, povezi(["–0,8", "0,4", "1,5"], ["Višji dohodki spodbujajo povpraševanje po potovanjih na druge celine.", "Velika večina kadilcev ob zmanjšanju dohodka ne spreminja svojih navad.", "Z znižanjem dohodkov med krizo se poveča povpraševanje po avtomobilih nižjega cenovnega razreda."])),
        P(2, "Vpišite črke.", "C, B, A", "Luksuz > 1, nujna dobrina med 0 in 1, inferiorna dobrina < 0."),
    ]),
    N([PP], "Leto 2023 je bilo za vinogradnike v Brdih težko: hladna pomlad, deževno poletje, toča in bolezni trte so zmanjšali pridelek. Slika prikazuje trg vina iz Goriških brd letnik 2023 (S, D, R).", [
        P(1, "Vrišite in označite posledice za trg vina.", "ponudba se premakne v levo (S1)", ""),
        P(1, "Pojasnite vpliv na ravnotežno ceno in količino.", "Ravnotežna cena se zviša, ravnotežna količina se zmanjša.", ""),
    ]),
    N([TS], "Slika prikazuje tržni delež trgovcev s pogonskimi gorivi v Sloveniji leta 2021.", [
        P(None, opis("tortni prikaz: dva velika trgovca imata večino trga, preostali imajo majhne deleže.")),
        P(1, "Poimenujte tržno strukturo.", "oligopol (z dominantnim podjetjem)", ""),
        P(1, "Odgovor utemeljite.", "Malo močnih podjetij obvladuje večino trga.", ""),
    ]),
    N([DEN], "Dopolnite trditev.", [
        P(2, "Obrestna mera je ___, izražena v ___.", "cena posojilnega kapitala (denarja); odstotkih", ""),
    ]),
    N([PS], "Podjetje M3, d. o. o., ima 120.000,00 EUR ustanovnega kapitala in je v letu 2023 doseglo 16.500,00 EUR dobička.", [
        P(1, "Izračunajte donosnost (rentabilnost) podjetja.", "13,75 %", "16.500 / 120.000 · 100 = 13,75 %."),
        P(1, "Na vsakih 100,00 EUR vloženega kapitala je ustvarilo ___ EUR dobička.", "13,75 EUR", ""),
    ]),
    N([BDP, DEN], "Slika prikazuje kratkoročno agregatno ravnovesje v Grandiji (AS, AD). Centralna banka je znižala temeljno obrestno mero.", [
        P(1, "Vrišite posledice na agregatno povpraševanje.", "AD se premakne v desno (AD1)", "Cenejša posojila povečajo potrošnjo in investicije."),
        P(1, "Splošna raven cen se je znižala / zvišala, realni BDP se je povečal / zmanjšal.", "zvišala; povečal", ""),
    ]),
    N([BDP], "Povežite sestavine agregatnega povpraševanja s primeri.", [
        P(None, povezi(["osebna potrošnja (C)", "investicije (BI)", "potrošnja države (G)", "neto izvoz (X–M)"], ["Država je znižala davek na dobiček podjetij, s čimer so se povečale možnosti za akumulacijo in rast kapitala podjetij.", "Policist Brane je velik del plače porabil za šolske potrebščine sinov.", "Dom upokojencev Polzela je začel graditi prizidek; ministrstvi bosta prispevali 4,7 milijona evrov od 5,6 milijona.", "V primerjavi z letom 2022 se je znižala vrednost uvoza energentov in surovin."])),
        P(2, "Vpišite črke.", "B, A, C, D", "Nižji davek na dobiček podjetjem omogoči več vlaganj, torej investicij (B); nakup šolskih potrebščin je osebna potrošnja (A); gradnjo doma upokojencev financira država (C); manjši uvoz poveča neto izvoz (D)."),
    ]),
    N([BDP], "Preglednica prikazuje strukturo BDP Slovenije po metodi izdatkov za leto 2022. Vpišite DA ali NE.", [
        P(None, tabela(["", "mio EUR", "Letna sprememba obsega (%)"], [["Potrošnja gospodinjstev", "30.788", "2,4"], ["Potrošnja države", "11.109", "–0,5"], ["Bruto investicije", "13.849", "7,9"], ["Saldo menjave s tujino", "1.292", "–1,0"], ["BDP", "57.038", "2,5"]])),
        P(None, da_ne(["Država je imela leta 2022 nižje izdatke kot leta 2021.", "V letu 2022 je izvoz presegal uvoz.", "V letu 2022 največji delež porabe BDP predstavljajo bruto investicije.", "BDP se je leta 2022 zaradi nižjega salda menjave s tujino znižal."])),
        P(2, "Vpišite DA ali NE.", "DA, DA, NE, NE", "Največji delež ima potrošnja gospodinjstev; BDP je realno zrasel za 2,5 %."),
    ]),
    N([BDP], "V Somaliji 60 % BDP ustvarijo s kmetijstvom, 8 % v industriji in 32 % s storitvami.", [
        P(1, "DA ali NE: Somalija sodi med srednje razvite države, saj več kot tretjino BDP ustvarijo s storitvami.", "NE", ""),
        P(1, "Utemeljitev.", "Somalija je nerazvita država, ker največji delež BDP ustvari s kmetijstvom.", ""),
    ]),
    N([INF], "V letu 2022 je bil BDP po tekočih cenah večji za 9,1 %, realno pa za 2,5 %.", [
        P(1, "Izračunajte koeficient rasti cen.", "1,0644", "1,091 / 1,025 = 1,0644."),
        P(1, "V letu 2022 je bila inflacija / deflacija v višini ___ %.", "inflacija; 6,44 %", ""),
    ]),
    N([BDP], "Povežite demografska gibanja z opisi.", [
        P(None, povezi(["rast prebivalstva", "nataliteta", "stopnja mortalitete", "stopnja emigracij"], ["število odseljenih ljudi na tisoč prebivalcev", "razlika med naravno rastjo in migracijami", "v državi je umrlo 25.000 ljudi na tisoč prebivalcev", "število živorojenih v državi"])),
        P(2, "Vpišite črke.", "D, A, C, B", "Število odseljenih na tisoč prebivalcev je stopnja emigracij (D); naravna rast skupaj z migracijami da rast prebivalstva (A); umrli na tisoč prebivalcev so stopnja mortalitete (C); število živorojenih je nataliteta (B)."),
    ]),
    N([BDP], "Sestavni del družbenega bogastva je naravno bogastvo države.", [
        P(1, "Za proizvodnjo hrane so najpomembnejši gozdovi / travniki / kmetijska zemljišča.", "kmetijska zemljišča", ""),
        P(1, "Slovenija je / ni bogata z bakrovo rudo, zato baker izvaža / uvaža.", "ni; uvaža", ""),
    ]),
    N([POL], "Povežite vrste javnofinančnih prihodkov s primeri.", [
        P(None, povezi(["davčni prihodki", "nedavčni prihodki", "kapitalski prihodki"], ["Janez je zaradi nepravilnega parkiranja plačal kazen 120,00 EUR.", "Občina je razpisala prodajo petih nepremičnin v svoji lasti.", "Znižana stopnja DDV 5 % za knjige in časopise.", "Ob registraciji avtomobila letna dajatev za uporabo vozil v cestnem prometu."])),
        P(2, "Vpišite črke.", "B, C, A, A", "Globe so nedavčni prihodki, prodaja premoženja kapitalski, DDV in dajatev za vozila davčni."),
    ]),
    N([POL, EU], "Slika prikazuje delež javnega dolga v BDP v nekaterih državah EU ob koncu leta 2022.", [
        P(None, opis("stolpčni prikaz javnega dolga v % BDP; najvišji ima Grčija, Belgija je nad 100 %, Slovenija pod povprečjem EU.")),
        P(2, "Delež dolga Slovenije je bil pod / nad povprečjem EU. Država z najvišjim deležem je bila ___. Javni dolg Belgije je bil enak / višji / nižji kot BDP Belgije.", "pod; Grčija; višji", ""),
    ]),
    N([MM], "Nemško gospodarstvo se je leta 2023 skrčilo za 0,3 odstotka.", [
        P(2, "Pojasnite možen vpliv na celoten izvoz in plačilno bilanco Slovenije.", "Nemčija je naša najpomembnejša trgovinska partnerica, zato se bo izvoz zmanjšal, saldo tekočega računa pa poslabšal.", ""),
    ]),
    N([POL], "Kazalniki dohodka in revščine v Sloveniji leta 2021: prag tveganja revščine za enočlansko gospodinjstvo 771,00 EUR, stopnja tveganja revščine 11,7 %, minimalna neto plača 736,05 EUR.", [
        P(2, "Zaposleni v enočlanskem gospodinjstvu z minimalno plačo so bili / niso bili med revnimi, ker ___.", "so bile; minimalna plača ni dosegala praga tveganja revščine", "736,05 < 771,00."),
    ]),
    N([POL], "Povežite pokojninska sistema z značilnostmi.", [
        P(None, povezi(["dokladni sistem", "naložbeni sistem"], ["Zavarovanci individualno varčujejo prispevke za pokojnino.", "Sedanje generacije zavarovancev plačujejo prispevke za sedanje upokojence.", "Neugodna demografska gibanja izrazito vplivajo na pokojninski sistem.", "Pokojninski sistem je odvisen od političnih odločitev vlade in državnega zbora."])),
        P(2, "Vpišite črke.", "B, A, A, A", "Pri naložbenem sistemu vsak varčuje za svojo pokojnino (B). Pri dokladnem sistemu sedanji zavarovanci plačujejo za sedanje upokojence, zato nanj močno vplivajo demografska gibanja in politične odločitve (A, A, A)."),
    ]),
]

POLA2 = [
    N([OP], "V državi Landiji rešujejo ekonomski problem. Proizvodnjo robotov in pridelavo žita omejujejo proizvodni dejavniki.", [
        P(1, "Opredelite pojem ekonomski problem.", "Nesorazmerje med omejenimi dobrinami in neomejenimi potrebami.", ""),
        P(1, "Opredelite pojem proizvodnja.", "Dejavnost, ki preoblikuje proizvodne dejavnike v proizvode ali storitve.", ""),
        P(None, tabela(["Žito (tisoč ton)", "0", "2", "4", "6", "8", "10"], [["Roboti (tisoč kosov)", "30", "28", "24", "18", "10", "0"]])),
        P(1, "Vrišite krivuljo alternativnih možnosti proizvodnje.", "konkavna krivulja skozi točke iz preglednice", ""),
        P(1, "Ko se preusmerjajo od žita v robote, uporabijo najprej dejavnike, ki so v pridelavi žita najbolj / najmanj produktivni.", "najmanj", ""),
        P(1, "Z nadaljnjim večanjem proizvodnje robotov preusmerjajo dejavnike, ki so v proizvodnji robotov vse bolj / manj produktivni.", "manj", ""),
        P(1, "Povečanje robotov z 10.000 na 18.000 pomeni, da morajo žrtvovati ___ tisoč ton žita.", "2", "Z 8 na 6 tisoč ton."),
        P(1, "Alternativni stroški dodatnega robota se zmanjšujejo / ne spreminjajo / povečujejo.", "povečujejo", "Zakon naraščajočih alternativnih stroškov."),
        P(1, "Proizvajajo 18.000 robotov, del zemlje pa je neobdelan. Vrišite to izbiro kot točko A.", "točka A pod krivuljo pri 18.000 robotih", ""),
        P(2, "Vlada napoveduje 7.000 ton žita in 22.000 robotov. Navedite in utemeljite ukrep, ki bo to omogočil.", "na primer več dovoljenj za tuje delavce (več delovne sile) ali vlaganja v raziskave in razvoj (večja učinkovitost)",
          "Točka je zunaj krivulje, zato mora ukrep premakniti krivuljo navzven."),
    ], naslov="Proizvodna izbira v državi"),
    N([PS], "Kavarna Kofi posluje družbeno odgovorno.", [
        P(1, "Opredelite pojem proizvodni dejavniki.", "Vse sestavine, ki se uporabljajo v proizvodnem procesu.", ""),
        P(1, "Opredelite pojem proizvodni stroški.", "V denarju izraženi potroški proizvodnih dejavnikov.", ""),
        P(2, "Navedite dva primera kapitala in dva primera fiksnega stroška v kavarni.", "kapital: aparat za kavo, električna pečica, poslovni prostor; fiksni strošek: najemnina, časovna amortizacija aparatov, zavarovanje opreme", ""),
        P(1, "Pripravili so 45.000 skodelic kave, AC = 2,10 EUR, FC = 27.000 EUR. Izračunajte celotni strošek.", "94.500,00 EUR", "45.000 · 2,10."),
        P(1, "Izračunajte povprečne variabilne stroške.", "1,50 EUR", "(94.500 − 27.000) / 45.000."),
        P(1, "Dva barista sta prodala 60.000 skodelic po 2,10 EUR. Ustvarila sta ___ EUR prihodka.", "126.000,00 EUR", ""),
        P(1, "Izračunajte vrednostno produktivnost dela.", "63.000,00 EUR na zaposlenega", "126.000 / 2."),
        P(1, "Navedite in utemeljite ukrep za večjo produktivnost dela.", "na primer hitrejši aparati ali usposabljanje: barist pripravi več kave v istem času", ""),
        P(1, "Navedite in utemeljite ukrep za večjo ekonomičnost.", "na primer cenejši dobavitelj ali višja prodajna cena: razmerje prihodki / stroški se izboljša", ""),
    ], naslov="Poslovanje podjetja"),
    N([PP, BDP], "Trg je prostor, kjer se srečujejo ponudniki in povpraševalci.", [
        P(1, "Opredelite pojem tržna ponudba.", "Količina dobrine, ki so jo ponudniki pripravljeni in zmožni ponuditi pri različnih cenah.", ""),
        P(1, "Sadjarji so zaradi večjega povpraševanja zamenjali nasade marelic s češnjami. Katero funkcijo je opravil cenovni mehanizem?", "alokativno funkcijo", "Cene so usmerile vire v proizvodnjo češenj."),
        P(None, opis("naraščajoča krivulja ponudbe češenj S (P od 3,50 do 8,00 EUR, Q od 600 do 1.400 kg); pri 6,00 EUR je ponudba 1.000 kg, pri 5,50 EUR 800 kg.")),
        P(1, "Kupci kupijo 700 kg po 6,50 EUR in 1.300 kg po 5,50 EUR. Vrišite krivuljo povpraševanja.", "padajoča premica D skozi (700; 6,50) in (1.300; 5,50)", ""),
        P(1, "Ravnovesje je pri ceni ___ EUR in količini ___ kg; prihodek ponudnikov je ___ EUR.", "6,00 EUR; 1.000 kg; 6.000,00 EUR", ""),
        P(2, "Če se cena zniža za 0,50 EUR, se obseg povpraševanja / ponudbe poveča na ___ kg, prihodek ponudnikov pa se poveča / zmanjša za ___ EUR.", "povpraševanja; 1.300 kg; zmanjša; 1.600,00 EUR",
          "Ponudniki pri 5,50 EUR ponudijo 800 kg: 5,50 · 800 = 4.400 EUR, kar je 1.600 EUR manj."),
        P(1, "V Minoriji se je povečal uvoz češenj iz Grandije. Vrišite posledice na trg češenj v Minoriji.", "ponudba se premakne v desno (S1)", ""),
        P(1, "Zapišite formulo za BDP po metodi izdatkov.", "Y = C + G + I + (X − M)", ""),
        P(1, "Predelovalci bodo slabo letino nadomestili z uvozom. Vrišite spremembo na sliki gospodarstva Minorije (AS, AD).", "AD se premakne v levo (AD1)", "Več uvoza zmanjša neto izvoz."),
        P(1, "Realni BDP se bo zmanjšal / povečal, raven cen se bo znižala / zvišala.", "zmanjšal; znižala", ""),
    ], naslov="Tržno ravnovesje"),
    N([DEN], "Denar se začne uporabljati z nastankom blagovno-denarnega gospodarstva.", [
        P(1, "Opredelite pojem denar.", "Zakonito plačilno sredstvo, ki ga vsi sprejemajo; splošni ekvivalent in menjalni posrednik.", ""),
        P(2, "Kdo izdaja primarni denar in kdo knjižni denar?", "primarni: centralna banka; knjižni: poslovne banke", ""),
        P(2, "Vpišite funkcijo denarja: cena solate se giblje med 2,50 in 3,50 EUR; Marjeta je pri branjevki kupila jajca; položi 50 EUR na varčevalni račun vnuka; s kreditno kartico poravna račun 32 EUR.", "merilo vrednosti; menjalni posrednik; hranilec vrednosti; plačilno sredstvo", ""),
        P(1, "Kdo so ponudniki na trgu prihrankov?", "varčevalci (in podjetja) z začasno prostimi sredstvi", ""),
        P(1, "Kdo so povpraševalci na trgu prihrankov?", "potrošniki in podjetja, ki potrebujejo posojila (za porabo ali investicije)", ""),
        P(1, "Navedite funkcijo tržne obrestne mere.", "usmerja prihranke v najdonosnejše naložbe (izbira naložbenih projektov) in spodbuja varčevanje", ""),
        P(1, "Marjeta: 6.000 EUR depozit po 2,2 %; 8.000 EUR za 122 delnic z dividendo 1,55 EUR; 7.000 EUR zamenja za USD po 1,16 USD/EUR in nazaj po 0,88 EUR/USD. Izračunajte donosnost vsake naložbe.", "depozit 2,2 %; delnice 2,36 %; dolarji 2,08 %",
          ["Delnice: 122 · 1,55 = 189,10 EUR; 189,10 / 8.000 = 2,36 %.", "Dolarji: 7.000 · 1,16 = 8.120 USD · 0,88 = 7.145,60 EUR; 145,60 / 7.000 = 2,08 %."]),
        P(1, "Najdonosnejša je bila naložba v depozit / delnice / dolarje. Utemeljite.", "delnice; 2,36 % je več kot pri drugih naložbah", ""),
    ], naslov="Denar"),
    N([INF, POL], "Slika prikazuje podatke o trgu dela v Sloveniji (drugo četrtletje 2023: 996.000 delovno aktivnih in 37.000 brezposelnih).", [
        P(1, "Opredelite pojem brezposelni.", "Nimajo zaposlitve, a jo aktivno iščejo in bi jo sprejeli.", ""),
        P(1, "Aktivno prebivalstvo sestavljajo ___ in ___.", "delovno aktivni (zaposleni) in brezposelni", ""),
        P(1, "Izračunajte stopnjo brezposelnosti v drugem četrtletju 2023.", "3,58 %", "37.000 / (996.000 + 37.000) · 100."),
        P(1, "Navedite tri osebne ali družbene posledice brezposelnosti.", "na primer depresija, nizka samopodoba, več kriminala, izključenost iz družbe", ""),
        P(1, "Presežek iskalcev zaposlitve za nabavne referente, telefoniste, blagajnike in pakirce kaže strukturno / sezonsko / ciklično brezposelnost.", "strukturno", ""),
        P(1, "Pojasnite ukrep vlade za zmanjšanje presežka.", "dodatno usposabljanje brezposelnih za poklice, po katerih je povpraševanje", ""),
        P(1, "Na trgu dela blagajnikov (S, D, W1, L1, L2) vrišite spremembo, da bo ravnovesje pri W1 in L2.", "povpraševanje se premakne v desno (D1)", ""),
        P(1, "Utemeljite razlog za to spremembo.", "na primer odprtje novih trgovin ali državne spodbude za zaposlovanje", ""),
        P(2, "Zaradi gospodarske rasti se je povečalo povpraševanje po delu. Brezposelnost, javnofinančni prihodki, BDP na prebivalca, izdatki za nadomestila: večji / manjši?", "brezposelnost manjša; prihodki večji; BDP na prebivalca večji; izdatki za nadomestila manjši", ""),
    ], naslov="Brezposelnost in ekonomska politika"),
    N([INF, DEN, MM], "Naloga denarne politike je skrbeti za ustrezno količino denarja v obtoku in vrednost valute.", [
        P(1, "Opredelite pojem inflacija.", "Zvišanje splošne ravni cen v državi.", ""),
        P(None, tabela(["Leto", "2015", "2016", "2017", "2018", "2019", "2020", "2021", "2022"], [["Inflacija (%)", "–0,4", "0,5", "1,7", "1,4", "1,8", "–1,1", "4,9", "10,3"]])),
        P(1, "Kdaj je bila v Sloveniji deflacija?", "2015 in 2020", "Negativna stopnja rasti cen."),
        P(1, "Leta 2018 je bila dezinflacija, kar pomeni, da ___.", "je stopnja inflacije nižja kot leto prej", ""),
        P(1, "Pojasnite učinek visoke inflacije na ravnanje gospodinjstev.", "hitreje trošijo in manj varčujejo, ker denar izgublja vrednost", ""),
        P(1, "ECB je leta 2022 vodila ekspanzivno / nevtralno / restriktivno denarno politiko.", "restriktivno", ""),
        P(1, "Navedite ustrezen ukrep ECB.", "zvišanje obrestne mere", ""),
        P(1, "Opredelite pojem devizni tečaj.", "Cena domačega denarja, izražena v tujem denarju.", ""),
        P(1, "Evroobmočje uporablja fiksni / prosto drseči / uravnavano drseči tečaj evra.", "uravnavano drsečega", ""),
        P(None, tabela(["Leto", "2015", "2016", "2017", "2018", "2019", "2020", "2021", "2022"], [["USD za 1 EUR", "1,110", "1,107", "1,133", "1,180", "1,120", "1,144", "1,183", "1,054"]])),
        P(1, "Leta 2022 je bila vrednost evra najnižja / najvišja / nespremenjena.", "najnižja", ""),
        P(1, "Utemeljite vpliv spremembe tečaja leta 2022 na izvoz v ZDA.", "Evro je depreciiral (z 1,183 na 1,054 USD), zato so slovenski izdelki v USD cenejši in izvoz se spodbudi.", ""),
    ], naslov="Stabilne cene in tečajna politika"),
]
