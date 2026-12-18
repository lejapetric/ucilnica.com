LETO = 2024
ROK = "jesenski"
DATUM = "30. avgust 2024"
RIC = {
    "pola1": "https://www.ric.si/mma/M242-701-1-1.pdf/2025040611045828/?m=1743930298",
    "pola2": "https://www.ric.si/mma/M242-701-1-2.pdf/2025040611045858/?m=1743930298",
    "ocenjevanje": "https://www.ric.si/mma/M242-701-1-3.pdf/2025040611045893/?m=1743930298",
}
MINUT = (90, 90)
TOCKE = (60, 60)

POLA1 = [
    N([OP], "Ekonomski problem se nanaša na omejene vire in neomejene potrebe.", [
        P(1, "Opredelite pojem dobrina.", "Vsako sredstvo, ki zadovolji človekovo potrebo in zagotavlja koristnost.", ""),
        P(1, "Navedite primer komplementarnih in primer substitutnih dobrin.", "komplementarni: avto in bencin; substitutni: avtobus in vlak", "Komplementarni dobrini uporabljamo skupaj, substitutni zadovoljita isto potrebo."),
    ]),
    N([OP], "Tina se v poletnih dneh hladi s sladoledom v kepicah.", [
        P(1, "Opredelite pojem mejna koristnost.", "Zadovoljstvo, ki ga prinese dodatna enota dobrine.", ""),
        P(None, tabela(["Kepice", "TU", "MU"], [["0", "0", "–"], ["1", "7", ""], ["2", "12", ""], ["3", "16", ""], ["4", "", "3"], ["5", "19", ""]])),
        P(1, "Izračunajte manjkajoče podatke.", "MU: 7, 5, 4; TU pri 4 kepicah 19; MU pri 5 kepicah 0", "TU_{4} = 16 + 3 = 19, MU_{5} = 19 − 19 = 0."),
    ]),
    N([OP], "Marko kupuje limonado po 3,00 EUR za kozarec in sladoled po 2,00 EUR za kepico. Vso žepnino bo porabil za 18 kepic sladoleda in 8 kozarcev limonade.", [
        P(1, "Vrišite Markovo premico alternativnih možnosti nakupa.", "premica od 20 kozarcev limonade do 30 kepic sladoleda", "Žepnina = 18 · 2 + 8 · 3 = 60 EUR."),
        P(1, "Za vsak dodaten kozarec limonade se mora odpovedati ___.", "1,5 kepice sladoleda", "3 / 2 = 1,5."),
    ]),
    N([OP], "Povežite proizvodne dejavnike s primeri.", [
        P(None, povezi(["narava", "delo", "kapital", "podjetništvo"], ["Proizvodni dejavnik, ki ga izdeluje, predeluje in oblikuje človek.", "Sposobnost posameznika, da organizira ostale proizvodne dejavnike in prevzema tveganje.", "Učinkovitost posameznika je odvisna od izobrazbe, znanja, sposobnosti in spretnosti.", "Prst razlikujemo glede na rodovitnost, rude glede na vsebnost kovin."])),
        P(2, "Vpišite črke.", "C, D, B, A", "Proizvodni dejavnik, ki ga ustvari človek, je kapital (C); organiziranje dejavnikov in prevzemanje tveganja je podjetništvo (D); izobrazba in znanje določata učinkovitost dela (B); prst in rude so del narave (A)."),
    ]),
    N([OP], "Slika prikazuje osnovni model ekonomskega krožnega toka (gospodinjstva, podjetja, trg potrošnih dobrin, trg proizvodnih dejavnikov).", [
        P(1, "S polno črto vrišite stvarne, s črtkano denarne tokove.", "stvarni: dejavniki od gospodinjstev k podjetjem, dobrine od podjetij h gospodinjstvom; denarni tokovi v nasprotni smeri", ""),
        P(1, "Model dopolnite s trgom kapitalnih dobrin.", "trg kapitalnih dobrin ob podjetjih", "Na njem podjetja kupujejo stroje in opremo od drugih podjetij."),
    ]),
    N([DEN], "Slika prikazuje obliko menjave (blago se zamenja za denar, denar pa za drugo blago).", [
        P(1, "Slika prikazuje" + izb(["neposredno menjavo.", "posredno menjavo.", "verižno menjavo."]), "B", ""),
        P(1, "Opredelite pojem denar.", "Zakonito, splošno sprejeto sredstvo, ki posreduje v menjavi.", ""),
    ]),
    N([OP], "Slika prikazuje krivuljo alternativnih možnosti proizvodnje v Grandiji (kapitalne in potrošne dobrine).", [
        P(1, "Vrišite proizvodno izbiro za pospešen razvoj v prihodnje (točka A).", "točka A na krivulji pri veliki količini kapitalnih dobrin", ""),
        P(1, "Opredelite pojem proizvodnja.", "Proces preoblikovanja proizvodnih dejavnikov v proizvode ali storitve.", ""),
    ]),
    N([PS], "V podjetju Skiro, d. o. o., 6 delavcev naredi vsak teden 95 električnih skirojev.", [
        P(1, "Navedite primer fiksnega proizvodnega dejavnika.", "na primer proizvodna dvorana, zemljišče ali stroji", ""),
        P(None, tabela(["Delavci", "CP", "MP"], [["6", "95", "–"], ["7", "", "10"], ["8", "", "45"], ["9", "", "25"], ["10", "", "20"], ["11", "", "0"]])),
        P(1, "Izračunajte manjkajoče podatke.", "CP: 105, 150, 175, 195, 195", "CP_{n} = CP_{n−1} + MP."),
    ]),
    N([PS], "Slika prikazuje povprečne in mejne stroške podjetja Skiro na dan (AC, AVC, AFC, MC).", [
        P(None, opis("krivulji MC in AC se sekata v najnižji točki AC pri Q = 30 in približno 22 EUR.")),
        P(2, "Optimalni obseg je, ko je MC = ___; to je pri proizvodnji ___ koles na dan.", "AC (22,00 EUR); 30", "Optimalni obseg je pri najnižjih povprečnih stroških, kjer jih seka MC."),
    ]),
    N([PS], "Podjetje Kraška pica je v letu 2023 speklo 21.132 pic in jih prodalo po 10,80 EUR. Stroški na pico: material 3,45 EUR, amortizacija 0,20 EUR, plače 5,70 EUR, drugo 1,10 EUR.", [
        P(1, "Proizvodni stroški so znašali ___ EUR, prihodek pa ___ EUR.", "220.829,40 EUR; 228.225,60 EUR", "Stroški na pico 10,45 EUR · 21.132; prihodek 10,80 · 21.132."),
        P(1, "Izračunajte ekonomičnost.", "1,03", "228.225,60 / 220.829,40."),
    ]),
    N([TS], "Povežite dejavnike tržne konkurence s primeri.", [
        P(None, povezi(["število ponudnikov", "razlikovanje izdelkov", "mobilnost proizvodnih dejavnikov", "racionalno ravnanje"], ["Ustanovitev podjetja za proizvodnjo čipov zahteva več milijard evrov začetnega kapitala.", "Družina Novak spremlja spletno mesto Primerjaj cene.", "Spletna stran ponuja 89 različnih blagovnih znamk oblačil.", "Lestvica 50 največjih in 50 najboljših gradbenih podjetij."])),
        P(2, "Vpišite črke.", "C, D, B, A", "Visok začetni kapital omejuje vstop v panogo, torej mobilnost proizvodnih dejavnikov (C); primerjanje cen je racionalno ravnanje kupcev (D); 89 blagovnih znamk pomeni razlikovanje izdelkov (B); lestvica 50 največjih podjetij kaže število ponudnikov (A)."),
    ]),
    N([TS], "Tržne strukture se med seboj razlikujejo.", [
        P(1, "DA ali NE: v monopolistični konkurenci ponudniki proizvajajo istovrstne izdelke.", "NE", ""),
        P(1, "Utemeljitev.", "Proizvajajo diferencirane izdelke (razlikujejo se po znamki, obliki, servisu).", ""),
    ]),
    N([PP], "", [
        P(2, "Navedite štiri dejavnike tržne ponudbe.", "na primer cena proizvoda, cene sorodnih proizvodov, proizvodni stroški, število ponudnikov, vreme", ""),
    ]),
    N([PP], "Preglednica prikazuje individualno povpraševanje treh kupcev po vstopnicah za koncert.", [
        P(None, tabela(["Cena (EUR)", "Nika", "Peter", "Timi"], [["90,00", "5", "–", "–"], ["80,00", "7", "3", "–"], ["70,00", "11", "6", "4"], ["60,00", "16", "10", "7"], ["50,00", "22", "13", "10"]])),
        P(1, "Pri 60,00 EUR bi prodali ___ vstopnic.", "33", "16 + 10 + 7."),
        P(1, "Pri 60,00 EUR bi Nika porabila ___ EUR.", "960,00 EUR", "16 · 60."),
    ]),
    N([PP], "Češnja je sadno drevo, katerega plodovi dozorijo v začetku poletja.", [
        P(1, "Obseg povpraševanja po češnjah se zmanjša zaradi" + izb(["slabe letine češenj.", "podražitve češenj.", "nizkih cen jagod, ki jih kupci kupijo več.", "manjše kupne moči kupcev zaradi inflacije."]), "B", "Obseg povpraševanja spremeni le cena dobrine; ostalo premakne krivuljo."),
        P(1, "Grafično ponazorite manjši obseg povpraševanja.", "premik po krivulji D navzgor: P0 → P1, Q0 → Q1", ""),
    ]),
    N([EL], "Podjetje Fresh proda 700 kozarcev mareličnega kompota po 8,00 EUR in 900 kozarcev breskovega po 10,00 EUR. Če se marelični podraži za 15 %, proda 1.100 kozarcev breskovega.", [
        P(1, "Marelični in breskov kompot sta substituta / komplementarni dobrini.", "substituta", ""),
        P(1, "Če se marelični kompot podraži za 1 %, se povpraševanje po breskovem poveča / zmanjša za ___ %.", "poveča; 1,48 % (1,43 % po sredinski metodi)", "%ΔQ = 200 / 900 = 22,2 %; 22,2 / 15 = 1,48."),
    ]),
    N([PP], "Vremenske razmere so bile zelo ugodne za sadjarstvo, potrošniki pa raje kupujejo agrume.", [
        P(2, "Na sliki trga jabolk vrišite spremembi.", "ponudba v desno (S1), povpraševanje v levo (D1)", ""),
    ]),
    N([PS, DEN], "Preglednico dopolnite.", [
        P(None, tabela(["Pojem", "Opredelitev"], [["", "Presežek prihodkov nad stroški podjetja."], ["obrestna mera", ""]])),
        P(1, "Kateri pojem je opredeljen?", "dobiček", ""),
        P(1, "Opredelite obrestno mero.", "Cena posojilnega kapitala, izražena v odstotkih.", ""),
    ]),
    N([PS], "Slika prikazuje spremembo na trgu delovne sile v zdravstvu: ponudba se premakne iz S v S1 (v levo).", [
        P(1, "Ravnotežna plača bo nižja / enaka / višja.", "višja", ""),
        P(1, "Utemeljitev.", "Zdravstvenih delavcev je manj (ponudba dela se je zmanjšala).", ""),
    ]),
    N([PS, DEN], "Podjetnik Marko načrtuje investicijo 500.000,00 EUR, kapital si izposodi po 6-% obrestni meri in pričakuje 8-% donosnost.", [
        P(1, "Izračunajte pričakovani dobiček.", "40.000,00 EUR", "0,08 · 500.000."),
        P(1, "Marko bo ustvaril ustrezno visok / prenizek dobiček, saj je pričakovana rentabilnost ___ od obrestne mere.", "ustrezno visok; višja", ""),
    ]),
    N([BDP], "Med članicami EU so precejšnje razlike med BDP in BNP.", [
        P(1, "Na Irskem posluje veliko multinacionalk, ki povečujejo irski BDP / BNP.", "BDP", "Proizvodnja je na Irskem, dohodek pa gre tujim lastnikom."),
        P(1, "Plača Slovenca, ki dela v Luksemburgu, je del luksemburškega / slovenskega BDP in luksemburškega / slovenskega BNP.", "luksemburškega BDP; slovenskega BNP", ""),
    ]),
    N([BDP], "Prebivalstvo vpliva na velikost in strukturo BDP.", [
        P(1, "Prebivalstvo je vir ___, ki je sposobna ustvarjati BDP.", "delovne sile (aktivnega prebivalstva)", ""),
        P(1, "Proizvodnja ob optimalnem obsegu močno presega slovenske potrebe, zato so podjetja prisiljena ___.", "izvažati", ""),
    ]),
    N([BDP], "Gibanje prebivalstva Slovenije v letu 2021: srednje število 2.108.078,5; umrli 23.261; naravna rast −4.277; stopnja emigracij 10,03 ‰; migracijski saldo 2.480.", [
        P(1, "Izračunajte nataliteto.", "18.984", "23.261 − 4.277."),
        P(1, "Izračunajte imigracije.", "23.624", "Emigracije = 10,03 · 2.108.078,5 / 1000 = 21.144; imigracije = 21.144 + 2.480."),
    ]),
    N([POL], "OECD navaja kot primer dobre politike davčno razbremenitev najnižje plačanih delavcev.", [
        P(1, "Ta ukrep je" + izb(["ekspanzivne fiskalne politike.", "ekspanzivne denarne politike.", "restriktivne fiskalne politike.", "restriktivne denarne politike."]), "A", ""),
        P(1, "Utemeljite smiselnost v recesiji.", "Razpoložljivi dohodek se poveča, agregatno povpraševanje zraste in spodbudi gospodarsko rast.", ""),
    ]),
    N([POL], "Povežite cilje ekonomske politike z izjavami predstavnika IMF.", [
        P(None, povezi(["stabilna raven cen", "nizka stopnja brezposelnosti", "gospodarska rast oz. razvoj"], ["Slovenija bi si morala prizadevati za visoke investicije za nadaljnjo rast.", "IMF pričakuje, da se bo inflacija znižala.", "Poudaril je pomen aktivne politike zaposlovanja."])),
        P(2, "Vpišite črke.", "C, A, B", "Visoke investicije za rast so cilj gospodarske rasti (C); nižja inflacija pomeni stabilno raven cen (A); aktivna politika zaposlovanja zmanjšuje brezposelnost (B)."),
    ]),
    N([DEN], "ECB je ugotovila, da je količina denarja v obtoku prevelika.", [
        P(2, "ECB je sprejela ukrepe ekspanzivne / restriktivne politike. Obrestno mero je znižala / zvišala na 3,5 %, da bi znižala / zvišala inflacijo.", "restriktivne; zvišala; znižala", ""),
    ]),
    N([MM, EU], "Gospodarsko povezovanje držav temelji na mednarodnih sporazumih.", [
        P(1, "Opredelite pojem carinska unija.", "Integracija, ki odpravi medsebojne carine in poenoti carine do tretjih držav.", ""),
        P(1, "Opredelite pojem devizni tečaj.", "Cena domačega denarja, izražena v tujem denarju.", ""),
    ]),
    N([MM], "Zaključni tečaj v sredo je bil 1,056 USD za evro, v četrtek ob 18. uri 1,062 USD za evro. Vpišite DA ali NE.", [
        P(None, da_ne(["Evro je v četrtek apreciiral, saj je bilo treba za en evro odšteti več dolarjev.", "Dolar je v četrtek revalviral, njegova vrednost je znašala 0,9416 evra.", "Dobrina, ki je v sredo stala 50,00 EUR, je v četrtek stala 53,10 USD."])),
        P(2, "Vpišite DA ali NE.", "DA, NE, DA", "Revalvacija je le pri fiksnem tečaju; 50 · 1,062 = 53,10 USD."),
    ]),
    N([INF], "Podatki za Slovenijo 2021: delovno sposobni 1.739 tisoč, aktivni 1.028 tisoč, delovno aktivni 981 tisoč.", [
        P(1, "Izračunajte število brezposelnih.", "47.000", "1.028.000 − 981.000."),
        P(1, "Izračunajte stopnjo brezposelnosti.", "4,57 %", "47.000 / 1.028.000 · 100."),
    ]),
    N([POL], "Skupščina ZZZS je obravnavala predloga zakonov v sklopu zdravstvene reforme. Vpišite DA ali NE.", [
        P(None, da_ne(["Zavarovanec plačuje prispevke na osebni račun, zavarovalnice jih investirajo v delnice in mu izplačujejo mesečno rento do smrti.", "Večanje koeficienta starostne odvisnosti in naraščanje števila kroničnih bolnikov sta pomembna razloga za zdravstveno reformo.", "Razlog za reformo je bil spodbujanje predčasnega upokojevanja.", "Eno od načel socialne države je zagotoviti zdravstvene pravice, ki se financirajo po sistemu obveznega zdravstvenega zavarovanja."])),
        P(2, "Vpišite DA ali NE.", "NE, DA, NE, DA", "Prva trditev opisuje naložbeni pokojninski sistem, ne zdravstva."),
    ]),
]

POLA2 = [
    N([OP], "Granija je agrarna država, bogata z obdelovalno zemljo in vodnimi viri; proizvaja piro in rž.", [
        P(2, "Opredelite pojem krivulja alternativnih možnosti proizvodnje.", "Prikazuje največje možne količine dveh dobrin, ki jih država proizvede ob polni in najboljši izrabi vseh proizvodnih dejavnikov.", ""),
        P(None, opis("krivulja alternativnih možnosti proizvodnje rži (navpična os) in pire (vodoravna os); največ 26 tisoč ton pire; pri 18 tisoč tonah pire 20 tisoč ton rži; med 5 in 10 tisoč tonami pire se rž zmanjša za 5 tisoč ton.")),
        P(3, "Proizvedejo največ ___ ton pire. Pri 18.000 tonah pire največ ___ ton rži. Povečanje pire s 5.000 na 10.000 ton pomeni žrtvovati ___ ton rži, kar predstavlja ___.", "26.000; 20.000; 5.000; alternativni strošek", ""),
        P(1, "Proizvedli so 25.000 ton rži in 10.000 ton pire. Narišite točko A.", "točka A pod krivuljo", ""),
        P(1, "Navedite razlog za proizvodnjo v točki A.", "na primer brezposelnost, neobdelana zemlja, suša ali toča", ""),
        P(1, "Pojasnite ukrep za približanje potencialnemu BDP.", "na primer subvencije za zaposlovanje v kmetijstvu ali za namakalne sisteme", ""),
        P(1, "V Speltiji povpraševanje po piri in rži narašča. Predlagajte ukrep.", "povečanje dejavnikov (namakanje, priseljevanje delavcev) ali boljše metode (kakovostna semena, gnojila)", ""),
        P(1, "Posledice ukrepa vrišite s črtkano črto.", "krivulja se premakne navzven", ""),
    ], naslov="Krivulja alternativnih možnosti proizvodnje"),
    N([PS], "Slaščičarna Ledoslad, d. o. o., prodaja veganske sadne sladolede; največ malinovega in borovničevega.", [
        P(1, "Opredelite proizvodni strošek.", "V denarju izraženi potroški proizvodnih dejavnikov.", ""),
        P(1, "Opredelite dobiček.", "Poslovni izid, ko so prihodki večji od stroškov (nagrada podjetniku za tveganje).", ""),
        P(2, "Navedite po dva primera fiksnih in variabilnih stroškov slaščičarne.", "fiksni: najem prostora, zavarovanje, časovna amortizacija; variabilni: maline, borovnice, sladkor, energija za stroje", ""),
        P(None, tabela(["Sestavina", "Malinov (EUR)", "Borovničev (EUR)"], [["materialni stroški", "196,25", "159,50"], ["delovna sila", "127,50", "102,00"], ["amortizacija", "55,00", "44,00"], ["drugi stroški", "147,50", "118,00"]])
          + "<p>Stroški veljajo za 25 litrov malinovega in 20 litrov borovničevega sladoleda na dan.</p>"),
        P(3, "Stroški malinovega sladoleda so ___ EUR na dan, skupni stroški ___ EUR. Povprečni stroški za liter so višji za malinov / borovničev sladoled in znašajo ___ EUR/liter.", "526,25; 949,75; borovničev; 21,18", "Borovničev: 423,50 / 20 = 21,18; malinov: 526,25 / 25 = 21,05."),
        P(1, "Kepica stane 2,00 EUR; prodajo 350 kepic malinovega in 280 borovničevega na dan. Izračunajte dnevni prihodek.", "1.260,00 EUR", "(350 + 280) · 2."),
        P(1, "Dnevni dobiček je ___ EUR.", "310,25 EUR", "1.260 − 949,75."),
        P(1, "Večji dobiček prinaša kepica malinovega / borovničevega sladoleda in znaša ___ EUR/kepico.", "malinovega; 0,50 EUR", "(700 − 526,25) / 350 = 0,50; borovničev (560 − 423,50) / 280 = 0,49."),
    ], naslov="Stroški"),
    N([PP, EL], "Pametne ure nadomeščajo klasične ročne ure.", [
        P(2, "Opredelite splošni zakon povpraševanja.", "Obseg povpraševanja se ob višji ceni zmanjša in obratno, ceteris paribus.", ""),
        P(2, "Z učinkom realnega dohodka pojasnite odziv na podražitev pametnih ur.", "Višja cena zmanjša kupno moč potrošnika, zato se obseg povpraševanja zmanjša.", ""),
        P(1, "Kateri dejavnik povpraševanja opisuje primer: športniki radi merijo telesno aktivnost?", "potrebe", ""),
        P(1, "S primerom pojasnite vpliv dohodka na povečanje povpraševanja.", "na primer plače so se povečale, zato kupijo več pametnih ur", ""),
        P(None, opis("trg pametnih ur: S in D; pri 450 EUR je povpraševanje 500 ur, pri 500 EUR 300 ur; cena 450 EUR je nad ravnotežno.")),
        P(2, "Cena 450,00 EUR je višja / nižja od ravnotežne, zato bodo ponudniki ___ cene, s čimer se bo povečal obseg povpraševanja / povpraševanje.", "višja; znižali; obseg povpraševanja", ""),
        P(1, "Izračunajte koeficient cenovne elastičnosti ob zvišanju cene s 450 na 500 EUR.", "−3,60 (−4,75 po sredinski metodi)", "%ΔQ = −40 %, %ΔP = 11,11 %."),
        P(1, "Zvišanje cene je / ni smiselno, ker ___.", "ni; je povpraševanje elastično in se prihodek zmanjša z 225.000 na 150.000 EUR", ""),
    ], naslov="Trg in tržno povpraševanje"),
    N([PS, INF, DEN], "Ana je zaposlena in zasluži 1.200,00 EUR na mesec; Jan je lastnik podjetja Matica. Vsak mesec varčujeta na Aninem računu.", [
        P(1, "Opredelite plačo.", "Plačilo za delo, ki ga zaposleni opravijo.", ""),
        P(1, "Opredelite obresti.", "Znesek, ki ga prejme varčevalec, ker se je začasno odpovedal porabi denarja.", ""),
        P(1, "V podjetju Matica z uspešnim poslovanjem ustvarijo ___, ki ga delno akumulirajo.", "dobiček", ""),
        P(1, "Ana prejme realno / nominalno plačo.", "nominalno", ""),
        P(1, "Denar na varčevalnem računu prinaša plačo / obresti / rento.", "obresti", ""),
        P(1, "Plača se je v petih letih povečala za 12 %. Izračunajte plačo ob zaposlitvi.", "1.071,43 EUR", "1.200 / 1,12."),
        P(1, "Cene so se zvišale za 10,5 %. Anina kupna moč se je znižala / ostala / zvišala.", "zvišala", "Plače so zrasle bolj kot cene."),
        P(1, "Privarčevani znesek je realno manjši kot pred petimi leti. Zakaj?", "Obrestna mera je bila nižja od stopnje inflacije (realno negativna).", ""),
        P(1, "Zanimanje mladih družin za nakup stanovanja se je povečalo. Vrišite spremembo na trgu posojilnega kapitala.", "povpraševanje se premakne v desno (D1)", ""),
        P(1, "Novo ravnovesje bo pri višji / enaki / nižji obrestni meri.", "višji", ""),
    ], naslov="Dohodki"),
    N([BDP, MM], "UMAR ugotavlja, da se gospodarska rast v letu 2023 umirja, tudi pri zunanjetrgovinskih partnericah.", [
        P(1, "Zapišite formulo za BDP po metodi izdatkov.", "Y = C + I + G + (X − M)", ""),
        P(1, "BDP 2022 je 57.038 mio EUR, nominalno 9,1 % več kot leta 2021, cene so zrasle za 6,4 %. Izračunajte realni BDP po cenah 2021.", "53.607,14 mio EUR", "57.038 / 1,064."),
        P(1, "Izračunajte gospodarsko rast.", "2,54 %", "1,091 / 1,064 − 1."),
        P(1, "Rast je bila negativna / nič / pozitivna, realni BDP je bil manjši / enak / večji.", "pozitivna; večji", ""),
        P(None, tabela(["Kazalnik 2022", "Vrednost"], [["BDP na prebivalca v USD", "28.473"], ["BDP na prebivalca v SKM v USD", "48.362"], ["indeks BDP na prebivalca v SKM (EU = 100)", "92"]])),
        P(1, "BDP v SKM je večji od BDP v USD, kar pomeni, da so bile cene v Sloveniji nižje / enake / višje kot v ZDA.", "nižje", ""),
        P(1, "BDP na prebivalca v SKM je bil za ___ % manjši / večji od povprečja EU.", "8 %; manjši", ""),
        P(1, "Pretirana navezanost na EU je lahko usodna, ker ___.", "recesija v EU neposredno vpliva na gospodarsko aktivnost Slovenije", ""),
        P(1, "Vlada je prodala obveznice slovenskim državljanom, kar je / ni zabeleženo v plačilni bilanci.", "ni", "Ni čezmejnega toka."),
        P(1, "Krka je izplačala dividende delničarju iz Splita: debetna / kreditna postavka.", "debetna", ""),
        P(1, "Podjetje je najelo posojilo pri avstrijski banki: debetna / kreditna postavka.", "kreditna", ""),
    ], naslov="Bruto domači proizvod (BDP) in mednarodna vpetost Slovenije"),
    N([POL, DEN], "V obdobju 2023–2025 pričakujemo zmernejšo rast ob nadaljnji rasti zaposlenosti; inflacija se bo približala cilju.", [
        P(1, "Navedite cilj centralne banke.", "stabilna raven cen (nizka inflacija)", ""),
        P(1, "Navedite dva načina izdajanja primarnega denarja.", "dva od: krediti državi, tujini, poslovnim bankam", ""),
        P(1, "Opredelite redistributivno funkcijo fiskalne politike.", "Enakomernejša porazdelitev dohodka in bogastva.", ""),
        P(2, "Pojasnite, kako vlada s transferji gospodinjstvom doseže višjo gospodarsko rast.", "Transferji povečajo porabo gospodinjstev, poveča se povpraševanje po dobrinah, podjetja proizvedejo več.", ""),
        P(None, tabela(["Neto mesečna davčna osnova nad (EUR)", "do (EUR)", "Dohodnina"], [["", "729,58", "16 %"], ["729,58", "2.145,83", "116,73 + 26 % nad 729,58"], ["2.145,83", "4.291,67", "484,96 + 33 % nad 2.145,83"], ["4.291,67", "6.180,00", "1.193,08 + 39 % nad 4.291,67"], ["6.180,00", "", "1.929,53 + 45 % nad 6.180,00"]])),
        P(1, "Patrikova neto mesečna davčna osnova je 1.200,00 EUR. Izračunajte dohodnino.", "239,04 EUR", "116,73 + (1.200 − 729,58) · 0,26."),
        P(1, "Dohodnina je proporcionalni / progresivni davek.", "progresivni", ""),
        P(None, tabela(["Podatki 2022", ""], [["stopnja tveganja revščine", "12,1 %"], ["mediana letnega ekvivalentnega dohodka", "16.544,00 EUR"], ["letni prag tveganja revščine", "9.927,00 EUR"], ["Ginijev koeficient", "0,231"]])),
        P(2, "Patrik (neto plača 960,00 EUR) je / ni bil reven, saj je bila njegova mesečna plača od kriterija nižja / višja za ___ EUR.", "ni; višja; 132,75 EUR", "Mesečni prag = 9.927 / 12 = 827,25 EUR."),
        P(1, "Neenakost je bila leta 2022 manjša / enaka / večja kot leta 2009 (Gini 0,227).", "večja", ""),
    ], naslov="Ekonomska politika in makroekonomski cilji"),
]
