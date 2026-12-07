LETO, ROK, DATUM = 2025, "spomladanski", "četrtek, 12. junij 2025"
RIC = {
    1: "https://www.ric.si/mma/M251-451-1-1.pdf/2025101311090545/?m=1760346545",
    2: "https://www.ric.si/mma/M251-451-1-2.pdf/2025101311090628/?m=1760346546",
    "ocenjevanje": "https://www.ric.si/mma/M251-451-1-3.pdf/2025101311090613/?m=1760346546",
}

BLOKI = preglednica([
    ["", "", "", "", "", "", ""],
    ["", 50, 10, 93, 76, 69, ""], ["", 75, 65, 40, 14, 2, ""], ["", 24, 73, 41, 10, 44, ""], ["", 95, 14, 86, 59, 62, ""],
    ["", 37, 85, 1, 49, 76, ""], ["", 46, 82, 57, 78, 30, ""], ["", 7, 13, 68, 58, 57, ""],
])

VOZLISCA = {"B": (150, 30), "C": (290, 30), "A": (100, 110), "D": (320, 110), "I": (100, 190), "E": (420, 190),
            "F": (420, 275), "H": (50, 310), "G": (320, 345)}
POVEZAVE = [("B", "C", 8), ("A", "B", 1), ("B", "D", 14), ("C", "D", 5), ("A", "D", 3), ("A", "E", 14), ("D", "E", 4),
            ("D", "I", 11), ("A", "I", 13), ("I", "E", 2), ("I", "H", 1), ("I", "G", 7), ("H", "E", 16), ("D", "G", 20),
            ("E", "F", 15), ("H", "F", 10), ("H", "G", 9), ("F", "G", 3)]
MST = [("A", "B"), ("H", "I"), ("E", "I"), ("A", "D"), ("F", "G"), ("D", "E"), ("C", "D"), ("I", "G")]

POLA1 = [
    N(["strojna_oprema"],
      "Kateri pomnilniški medij je treba nenehno osveževati, da ohrani shranjeno vrednost?",
      [P(1, "", [("!B", "DRAM hrani bit kot naboj v kondenzatorju, ki počasi odteka, zato ga je treba nenehno osveževati. SRAM (tudi predpomnilnik) hrani vrednost v flip-flopu, bliskovni pomnilnik pa jo ohrani celo brez napajanja.")],
         slika=izbire("Statični pomnilnik (SRAM).", "Dinamični pomnilnik (DRAM).", "Bliskovni pomnilnik (SSD).", "Predpomnilnik."))]),

    N(["programiranje", "algoritem"],
      "Dana je funkcija:",
      [P(None, "", slika=koda('''
          def nekaj(a, b):
              vsota = 0
              while a > 5 and b > 7:
                  vsota += a
                  vsota *= b
              return vsota''')),
       P(1, "Napišite, kaj vrne funkcija `nekaj(5, 7)`. Svoj odgovor utemeljite.", [
           ("5 > 5 → False", "Pogoj zanke že na začetku ni izpolnjen, zato se zanka ne izvede niti enkrat."),
           ("!Funkcija vrne 0.", ""),
       ])]),

    N(["programska_oprema"],
      "Programsko opremo, ki skrbi za dodeljevanje virov na računalniku, imenujemo",
      [P(1, "", [("!B", "Operacijski sistem programom dodeljuje procesorski čas, pomnilnik in naprave.")],
         slika=izbire("informacijski sistem.", "operacijski sistem.", "računalniški sistem.", "ekspertni sistem."))]),

    N(["slika", "zapis_podatkov"],
      "Kateri šestnajstiški zapis barve v modelu RGB je pravilen?",
      [P(1, "", [
           (None, "Barva RGB ima 3 bajte, vsak bajt sta 2 šestnajstiški števki: skupaj 6 števk 0–9, A–F."),
           ("!A", "B ima 7 števk, C vsebuje G, ki ni šestnajstiška števka."),
       ], slika=izbire("242AB0", "1DA6F3B", "B0BG24"))]),

    N(["temeljni_pojmi"],
      "V Butalah so med butalsko mladino popularne igre s frnikolami. Peter ima tri škatlice s po štirimi frnikolami. Polovica frnikol je enobarvna, druga polovica je pisana, vse pa so steklene in se na soncu čudovito svetijo. "
      "Metka je občudovala Petrove frnikole. Peter je to opazil in ji eno podaril. Izračunajte količino informacije, ki jo dobi Metka, ko izve, iz katere škatle je frnikola, ki ji jo je podaril Peter. Prikažite tudi izračun.",
      [P(1, "", [
           ("n = 3 enako verjetne škatlice", "Pomembno je le, iz katere škatle je frnikola; barve in število frnikol v škatli so odvečni podatki."),
           ("!I = log_{2} 3 ≈ 1,58 bita", ""),
       ])]),

    N(["zgradba_racunalnika", "strojna_oprema", "programska_oprema"],
      "Računalniški sistemi imajo kompleksen ustroj, ki vključuje tako programsko kot tudi strojno opremo.",
      [P(2, "Vsakemu pojmu določite, kateremu delu računalniškega sistema pripada: programska oprema, V/I enota, CPE ali pomnilnik. Pojmi: aritmetično-logična enota, brskalnik, gonilnik, ključek USB, mikrofon, nadzorna kamera, operacijski sistem, optični bralnik, procesor, projektor, RAM, register, zaslon.", [
           ("@slika", tabela(["Pojem", "Del sistema"], [
               ["aritmetično-logična enota", "CPE"], ["brskalnik", "programska oprema"], ["gonilnik", "programska oprema"],
               ["ključek USB", "pomnilnik (sprejemljivo tudi V/I enota)"], ["mikrofon", "V/I enota"], ["nadzorna kamera", "V/I enota"],
               ["operacijski sistem", "programska oprema"], ["optični bralnik", "V/I enota"], ["procesor", "CPE"],
               ["projektor", "V/I enota"], ["RAM", "pomnilnik"], ["register", "CPE (sprejemljivo tudi pomnilnik)"], ["zaslon", "V/I enota"]])),
           ("!Za 2 točki mora biti pravilno razvrščenih vsaj 11 pojmov (za 1 točko vsaj 7).", "Registri so del CPE, so pa tudi najhitrejši pomnilnik, zato RIC prizna oboje."),
       ])]),

    N(["temeljni_pojmi", "komuniciranje"],
      "Ko obravnavamo komunikacijo, pogosto srečamo pojme podatek, informacija, znanje in modrost. V strokovni literaturi jih predstavljajo tudi s simboli.",
      [P(None, "", slika=opis("Štirje simboli: (1) človek z vprašajem nad glavo in puščicami v različne smeri, ob njem je že zapisano »Pojem: modrost« s pojasnilom, da je modrost sposobnost uporabe znanja in izkušenj za smiselne presoje in odločitve; "
                               "(2) glava z možgani; (3) okvirček z vrsticami 011010, 248754 in VETAKI; (4) stolpčni diagram.")),
       P(2, "Vsakemu od preostalih treh simbolov dodelite enega od naštetih pojmov. Svojo izbiro smiselno pojasnite.", [
           ("!glava z možgani: znanje", "Znanje je novo stanje v naših možganih, ko informacijo razumemo in si jo zapomnimo."),
           ("!011010, 248754, VETAKI: podatek", "Posamezne vrednosti (števila, znaki) brez pomena."),
           ("!stolpčni diagram: informacija", "Obdelani podatki, predstavljeni v razumljivi obliki, ki jim lahko pripišemo pomen."),
       ])]),

    N(["splet", "pisna"],
      "Dva od označevalnih jezikov, ki se pogosto uporabljata, sta HTML in XML.",
      [P(1, "Zapišite neokrajšani imeni jezikov.", [
           ("!HTML: HyperText Markup Language; XML: eXtensible Markup Language", ""),
       ]),
       P(1, "Črka X v imenu jezika XML pomeni, da je jezik razširljiv. Kaj lahko v jeziku razširjamo?", [
           ("!Nabor značk: v XML si lahko ustvarimo lastne značke.", "Z njimi označimo pomen prenesenih podatkov (npr. `<cena>`, `<avtor>`), medtem ko ima HTML vnaprej določen nabor značk."),
       ])]),

    N(["preglednice"],
      "V programih za elektronske preglednice lahko uporabljamo bloke celic in nad njimi izvajamo operacije. Blok je pravokotnik, ki ga določata zgornja leva in spodnja desna celica; na primer blok C3:C7 sestoji iz celic C3, C4, C5, C6 in C7. "
      "Nekatere funkcije kot argument sprejmejo enega ali več s podpičjem ločenih blokov.",
      [P(None, "", slika=BLOKI),
       P(1, "Kakšen je rezultat klica funkcije `MIN(D3:D5;C4:E4)`?", [
           ("D3:D5 = 40, 41, 86; C4:E4 = 73, 41, 10", ""),
           ("!10", ""),
       ]),
       P(1, "Klic funkcije `SUM(D3:D5;C4:E4)` vrne nepričakovanih 291. Utemeljite zakaj.", [
           ("(40 + 41 + 86) + (73 + 41 + 10) = 167 + 124 = 291", ""),
           ("!Celica D4 je v obeh blokih, zato jo SUM upošteva dvakrat.", "Pri MIN dvakratno upoštevanje iste celice ne vpliva na rezultat."),
       ])]),

    N(["splet"],
      "Na butalski gimnaziji imajo prekrasno predstavitev dejavnosti, ki je dostopna na URL-ju `https://gim.butale/strani/sestavek/html`. Drevesna struktura map spletne strani je:",
      [P(None, "", slika=koda('''
          projekt
          |--index.html
          `--strani
             |--index.html
             |--dodatki
             |  |--video
             |  |  `--index.html
             |  |--index.html
             |  `--zvok
             |     `--index.html
             `--sestavek
                |--index.html
                |--css
                |  |--index.html
                |  `--style.css
                `--html
                   `--index.html''')),
       P(1, "Spletno stran s predstavitvijo v datoteki `index.html`, ki je v mapi `html`, želimo oblikovati s slogovno predlogo `style.css`, ki je v mapi `css`. V datoteki `index.html` imamo ukaz `<link href='______'>`. "
            "Napišite ustrezno besedilo, da bo uporabljena želena slogovna datoteka, tudi če mapo `projekt` z vsemi podmapami prestavimo na drugo mesto.", [
           ("html → .. (sestavek) → css", "Relativna pot: ena raven navzgor in v mapo css."),
           ("!../css/style.css", ""),
       ]),
       P(1, "Iz katere datoteke `index.html` se prikaže stran, če uporabimo URL `https://gim.butale/strani/`?", [
           ("!Iz datoteke projekt/strani/index.html", "Če URL kaže na mapo, strežnik pošlje privzeto datoteko index.html v tej mapi."),
       ]),
       P(1, "V spletni strani `index.html` je vgrajena slika z ukazom `<img src='../../logo.gif'>`. V kateri mapi je datoteka `logo.gif`?", [
           ("html/index.html: ../.. = strani", "Za stran v mapi html (predstavitev)."),
           ("!V mapi strani (za index.html v mapi sestavek pa v mapi projekt).", "RIC prizna navedbo vsaj ene od obeh map."),
       ])]),

    N(["druzbeni_vidiki"],
      "Digitalni razkorak (digitalna ločnica) je neenakost, ki jo povzroči nezmožnost dostopa do informacijskih tehnologij ali nezmožnost njihove uporabe. Neenakost lahko nastopi med posamezniki v določeni družbi ali pa med različnimi družbami.",
      [P(1, "Na butalski šoli je bilo v testu vprašanje: »Obkrožite tisto trditev, za katero menite, da povzroča digitalni razkorak zaradi starosti posameznika.« Luka Kratkohlačnica je obkrožil odgovor B. Utemeljite pravilnost njegove odločitve.", [
           ("!Če starejših IKT ne zanima, se je ne naučijo uporabljati in je zato ne morejo uporabljati.", "Digitalni razkorak je ravno nezmožnost uporabe; nezanimanje vodi do pomanjkanja znanja."),
       ], slika=izbire("Starejši težko sledijo hitremu razvoju informacijsko-komunikacijske tehnologije.", "Starejših ljudi informacijsko-komunikacijska tehnologija sploh ne zanima.",
                       "Informacijsko-komunikacijska tehnologija je za starejše nekoristna.")),
       P(1, "Zapišite primer digitalnega razkoraka med posamezniki, ki je pogojen z geografsko lokacijo.", [
           ("!V odročni vasi je internetna povezava počasna ali je sploh ni.", "Prebivalci zato ne morejo enako uporabljati spletnih storitev kot ljudje v mestu."),
       ]),
       P(1, "Ena od spretnosti digitalne pismenosti je sposobnost poiskati informacije na spletu. Opišite postopek, v katerem boste pridobili vremensko napoved za veliko noč leta 2022 in nato še poročilo o vremenu na ta dan. Vremenske napovedi in poročila so na spletu objavljena po datumih.", [
           ("!1. poiščemo datum velike noči 2022 (iskanje »velika noč 2022«); 2. za ta datum poiščemo vremensko napoved; 3. poiščemo poročilo o vremenu na ta dan.", "Ker so objave urejene po datumih, moramo najprej poznati datum (17. april 2022)."),
       ])]),

    N(["slika", "programiranje"],
      "Peter Zmeda je oblikoval vabilo za dobrodelni koncert v obliki slike. Sedaj želi, da bi oblikovalec oblikoval še plakate za tisk, zato mu mora poslati barvno paleto v modelu CMYK, sam pa ima barve zapisane v modelu RGB.\n\n"
      "V modelu RGB so barve predstavljene s tremi celimi števili med 0 in 255, ki povedo, koliko rdeče (R), zelene (G) in modre (B) svetlobe je v barvi. V modelu CMYK so barve predstavljene s štirimi celimi vrednostmi med 0 in 100, ki predstavljajo odstotek turkizne (C), škrlatne (M), rumene (Y) in črne (K) barve. "
      "Peter je našel listek s formulami:\n\n"
      "r = R/255, g = G/255, b = B/255; K = 1 − max(r, g, b); C = (1 − r − K)/(1 − K), M = (1 − g − K)/(1 − K), Y = (1 − b − K)/(1 − K)",
      [P(3, "Pomagajte Petru napisati funkcijo `barvaCMYK(barva)`, ki kot argument dobi seznam treh barvnih vrednosti modela RGB, vrne pa seznam štirih vrednosti v modelu CMYK. Na primer, za rdečo barvo `[255, 0, 0]` mora funkcija vrniti `[0, 100, 100, 0]`.", [
           ("@koda", '''def barvaCMYK(barva):
    r = barva[0] / 255
    g = barva[1] / 255
    b = barva[2] / 255
    K = 1 - max(r, g, b)
    if K == 1:              # črna: pazimo na deljenje z 0
        C = M = Y = 0
    else:
        C = (1 - r - K) / (1 - K)
        M = (1 - g - K) / (1 - K)
        Y = (1 - b - K) / (1 - K)
    return [round(C * 100), round(M * 100), round(Y * 100), round(K * 100)]''',
            "Vrednosti najprej normiramo na 0–1, na koncu jih pretvorimo v odstotke. Pri črni barvi (K = 1) bi formule delile z 0."),
           ("[255, 0, 0]: K = 0, C = 0, M = 1, Y = 1 → [0, 100, 100, 0]", "Preverimo na primeru."),
       ])]),

    N(["odlocanje"],
      "Tehnologija znanja je široko področje. Zajema različne procese, ki se uporabljajo za ustvarjanje, upravljanje, izmenjavo in uporabo znanja. Med drugim gre tudi za tehnologijo odločanja, katere cilj je pomagati ljudem in organizacijam pri racionalnem odločanju.",
      [P(1, "Peter se je prijavil na ducat razpisov za počitniško delo, vendar v nekaterih razpisih opisa del sploh ni razumel. Obkrožite, katero težavo bi Peter zagotovo imel pri odločitvi, če bi bile vse njegove prijave sprejete, in pojasnite zakaj.", [
           ("!B: Številne in slabo opredeljene variante.", "Imel bi 12 možnosti, od katerih nekaterih sploh ne razume. RIC prizna vsako izbiro s smiselno razlago (npr. C: ne ve natančno, kakšno delo si želi)."),
       ], slika=izbire("Veliko število dejavnikov, ki vplivajo na odločitev.", "Številne in slabo opredeljene variante.", "Nejasen cilj odločitve.", "Omejen čas in drugi viri za izpeljavo odločitve.")),
       P(1, "Peter trdi, da je odločitvena funkcija spodnjega odločitvenega drevesa sestavljena iz 12 odločitvenih tabel. Ali ima Peter prav? Utemeljite svoj odgovor.", [
           ("■ = sestavljen kriterij, ◁ = osnovni kriterij", ""),
           ("7 sestavljenih kriterijev", "Odločitvena tabela pripada vsakemu sestavljenemu kriteriju, osnovni kriteriji (listi) je nimajo."),
           ("!Ne, tabel je 7.", ""),
       ], slika=koda('''
          ■ odločitev
          ├── ◁
          ├── ■
          │   ├── ■
          │   │   ├── ◁
          │   │   └── ◁
          │   └── ■
          │       ├── ■
          │       │   ├── ◁
          │       │   └── ◁
          │       └── ◁
          ├── ■
          │   ├── ◁
          │   └── ◁
          ├── ◁
          ├── ■
          │   ├── ◁
          │   └── ◁
          └── ◁''')),
       P(1, "Ko je vnesel vse ocene osnovnih kriterijev in določil funkcije koristnosti za vse tri različice, je dobil radarske (polarne) grafikone. Pomagajte mu izbrati najboljšo različico in pojasnite odločitev.", [
           ("!Različica 3", "Njen lik je največji (ima največjo ploščino), torej je pri kriterijih ocenjena najbolje."),
       ], slika=opis("Trije radarski grafikoni s petimi kriteriji (A–E). Pri različici 1 je zapolnjen srednje velik petkotnik, pri različici 2 manjši nepravilen lik (pri kriteriju D skoraj nič), pri različici 3 pa petkotnik, ki skoraj v celoti zapolni grafikon.")),
       P(1, "Luka Kratkohlačnica je prav tako kot Peter na ista podjetja poslal prošnjo za počitniško delo. Dobil je ducat odgovorov, vendar od drugih podjetij. Ali lahko uporabi kar Petrov odločitveni model? Utemeljite svojo odločitev.", [
           ("!Le če ima enake vrednote in cilje kot Peter, sicer ne.", "Model (kriteriji, odločitvena pravila) odraža vrednote odločevalca. Različice (podjetja) lahko zamenjamo, pravila pa so osebna. Priznana sta oba odgovora s pravilno utemeljitvijo."),
       ])]),

    N(["zapis_podatkov", "programiranje"],
      "Komplet kart za bridž sestoji iz štirih barv (♣, ♦, ♥ in ♠), v vsaki barvi je po trinajst kart: od 2 do 10, fant, dama, kralj in as; skupaj je v kompletu 52 različnih kart. "
      "Miha je izvedel 4000 žrebanj, pri čemer je pri vsakem izvlekel naključno karto, jo zabeležil in vrnil na naključno mesto nazaj v komplet.",
      [P(1, "Napišite, najmanj koliko bitov je porabil za zapis vseh žrebanj, če je vsakega zapisal neodvisno od ostalih in vsa z enakim številom bitov. Odgovor utemeljite z računom.", [
           ("log_{2} 52 ≈ 5,7 → 6 bitov", "2^5 = 32 < 52 ≤ 64 = 2^6"),
           ("!4000 · 6 = 24 000 bitov", ""),
       ]),
       P(1, "Miha je poskus ponovil samo s petimi kartami: ♥10, ♥fant, ♥dama, ♥kralj in ♥as. Tokrat izidov ne bo zapisoval s po enakim številom bitov. Predlagajte kodiranje z različno dolgimi kodami, ki se jih da nedvoumno dekodirati.", [
           ("!♥10 = 0, ♥fant = 10, ♥dama = 110, ♥kralj = 1110, ♥as = 1111", "Nobena koda ni začetek (predpona) druge, zato niz bitov enolično razbijemo na kode."),
       ]),
       P(1, "Ali drži trditev, da bi porabili manj prostora, če bi izide iz prvega vprašanja te naloge zapisovali s kodami različnih dolžin? Utemeljite svoj odgovor.", [
           ("!Ne (bistveno ne): če je žrebanje naključno, so vsi izidi enako pogosti in so kode enakih dolžin skoraj optimalne.", "Krajše kode se izplačajo le, če so nekateri izidi pogostejši od drugih."),
       ]),
       P(2, "Naj bodo možni izidi žrebanj `'10'`, `'fant'`, `'dama'`, `'kralj'` in `'as'`. Napišite funkcijo `kodiraj(zrebanja)`, ki kot argument dobi seznam žrebanj, na primer `kodiraj([\"10\", \"as\", \"as\", \"kralj\", \"as\", \"dama\", \"fant\"])`, in vrne niz zakodiranih vrednosti s kodami iz prejšnjega vprašanja.", [
           ("@koda", '''def kodiraj(zrebanja):
    kode = {"10": "0", "fant": "10", "dama": "110", "kralj": "1110", "as": "1111"}
    niz = ""
    for karta in zrebanja:
        niz += kode[karta]
    return niz''', "Za primer vrne 0 1111 1111 1110 1111 110 10 (brez presledkov)."),
       ])]),

    N(["algoritem"],
      "Na listku papirja je Peter Zmeda našel naslednji diagram poteka. Spremenljivka i je celoštevilska. Operator deljenja »/« nad celimi števili vrne celi del količnika (21 / 10 = 2, 30 / 10 = 3), mod pa ostanek pri celoštevilskem deljenju (21 mod 10 = 1, 30 mod 10 = 0).",
      [P(None, "", slika=diagram([("zacetek",), ("ukaz", "i = 1492"), ("pogoj", "i > 0", [("izhod", "i mod 10"), ("ukaz", "i = i / 10")], [("konec",)])])),
       P(2, "Zapišite zadnje tri vrednosti, ki jih izpiše program, predstavljen z diagramom poteka.", [
           ("@slika", tabela(["i", "izpis i mod 10", "nov i"], [[1492, 2, 149], [149, 9, 14], [14, 4, 1], [1, 1, 0]])),
           ("!9, 4, 1", "Celoten izpis je 2, 9, 4, 1."),
       ]),
       P(2, "Ali je program, predstavljen z diagramom poteka, algoritem? Svoj odgovor utemeljite.", [
           ("!Da.", "Pri vsakem obhodu zanke se število skrajša za eno števko, zato po končno mnogo korakih pride do 0 in se konča (za vsako celo število). Koraki so tudi nedvoumno določeni."),
       ]),
       P(1, "Kaj naredi program za poljubno pozitivno celoštevilsko vrednost, prirejeno spremenljivki i?", [
           ("!Izpiše števke desetiškega zapisa števila od enic proti višjim mestom (v obratnem vrstnem redu).", ""),
       ])]),
]

# ---------------------------------------------------------------- izpitna pola 2
POLA2 = [
    N(["omrezja", "algoritem"],
      "Butalci želijo zgraditi optično omrežje, v katerega bi povezali vse hiše v Butalah. Shema omrežja z možnimi povezavami med posameznimi hišami in ceno izgradnje povezave je prikazana spodaj.",
      [P(None, "", slika=omrezje(VOZLISCA, POVEZAVE, sirina=470, visina=370)),
       P(4, "Pomagajte Butalcem pri načrtovanju optičnega omrežja na podlagi možnih povezav. Gradnja omrežja naj bo čim cenejša, hkrati pa naj omogoča pošiljanje sporočil med vsemi hišami. Narišite to omrežje.", [
           (None, "Iščemo minimalno vpeto drevo. Po Kruskalovem postopku jemljemo povezave od najcenejše naprej in izpustimo tiste, ki bi zaprle krog."),
           ("AB 1, HI 1, EI 2, AD 3, FG 3, DE 4, CD 5", "Vse sprejmemo."),
           ("BC 8? ne (krog B-A-D-C), IG 7: da", "Pri 7 povežemo še del F-G z ostalimi; za 9 hiš potrebujemo natanko 8 povezav."),
           ("@slika", omrezje(VOZLISCA, POVEZAVE, izbrane=MST, sirina=470, visina=370)),
           ("!Povezave AB, HI, EI, AD, FG, DE, CD, IG", ""),
       ]),
       P(1, "Kolikšna je cena najceneje zgrajenega optičnega omrežja za Butale?", [
           ("1 + 1 + 2 + 3 + 3 + 4 + 5 + 7", ""),
           ("!26", ""),
       ])]),

    N(["splet"],
      "Na spletni strani želimo imeti prijavni obrazec z naslovom »Prijavite se«, poljema »E-poštni naslov« in »Geslo«, potrditvenim poljem »Zapomni si me« in gumbom »Prijava«.",
      [P(5, "Dopolnite manjkajoče dele kode HTML (označeni s ____).", [
           ("!1: form, 2: </h1>, 3: input, 4: </div>, 5: button", "Vsaka praznina 1 točka."),
           ("@koda", '''<form action="/login" method="post">
  <h1 class="h3 mb-3 fw-normal">Prijavite se</h1>
  <div class="form-floating">
    <input type="email" class="form-control"
      id="eposta" placeholder="name@example.com">
    <label for="eposta">E-poštni naslov</label>
  </div>
  ...
  </div>
  ...
  <button class="btn btn-primary w-100 py-2"
    type="submit">Prijava</button>
</form>''', "Ujemati se morajo začetne in končne značke: </form> na koncu zahteva <form>, </button> zahteva <button>; vnosno polje za e-pošto je <input>."),
       ], slika=koda('''
          <_____ action="/login" method="post">
            <h1 class="h3 mb-3 fw-normal">Prijavite se<_____>
            <div class="form-floating">
              <__________ type="email" class="form-control"
                id="eposta" placeholder="name@example.com">
              <label for="eposta">E-poštni naslov</label>
            </div>
            <div class="form-floating">
              <input type="password" class="form-control" id="geslo"
                placeholder="Geslo">
              <label for="geslo">Geslo</label>
            <___div>
            <div class="form-check text-start my-3">
              <input class="form-check-input" type="checkbox"
                value="zapomni-si-me" id="zapomni">
              <label class="form-check-label" for="zapomni">
                Zapomni si me
              </label>
            </div>
            <__________ class="btn btn-primary w-100 py-2"
              type="submit">Prijava</button>
          </form>'''))]),

    N(["baze"],
      "Podjetje Spletko, d. o. o., ki se ukvarja s spletno prodajo, je v zadnjem času doživelo skokovito povečanje prometa. Zato želijo posodobiti informacijski sistem. Trenutno uporabljajo preglednico z zavihkom, ki vsebuje vse informacije o uporabnikih, naslovih in naročilih:",
      [P(None, "", slika=tabela(["UporabnikID", "Ime", "Priimek", "Email", "Ulica", "Mesto", "PoštnaŠtevilka", "Država", "DatumNaročila", "Znesek"], [
           [1, "Tina", "Novak", "tina.novak@example.com", "Glavna 10", "Ljubljana", 1000, "Slovenija", "10.01.2024", "150.00"],
           [2, "Marko", "Zupan", "marko.zupan@example.com", "Cesta svobode 15", "Maribor", 2000, "Slovenija", "14.02.2024", "75.00"],
           [3, "Ana", "Mlakar", "ana.mlakar@example.com", "Trg republike 5", "Celje", 3000, "Slovenija", "22.03.2024", "200.00"],
           [4, "Luka", "Hribar", "luka.hribar@example.com", "Obala 12", "Koper", 6000, "Slovenija", "5.04.2024", "50.00"],
           [5, "Maja", "Koren", "maja.koren@example.com", "Poljanska 8", "Novo mesto", 8000, "Slovenija", "7.05.2024", "120.00"],
           [6, "Marko", "Zupan", "marko.zupan@example.com", "Cesta svobode 15", "Maribor", 2000, "Slovenija", "28.05.2024", "140.00"]])),
       P(None, "Informatik Miha se je odločil, da bo sistem nadgradil. Najprej načrtuje razdelitev v več tabel in na koncu uporabo relacijske podatkovne baze."),
       P(2, "Navedite in utemeljite dva razloga za takšno preoblikovanje.", [
           ("!1. Odpravimo podvajanje podatkov (normalizacija).", "Marko Zupan je zapisan dvakrat; če spremeni naslov, ga moramo popraviti na več mestih, sicer nastanejo neskladja. V ločenih tabelah se podatek spremeni le na enem mestu."),
           ("!2. Relacijska baza olajša upravljanje in programiranje.", "Na voljo so poizvedovalni jezik SQL, ključi in pravila celovitosti, sočasni dostop več uporabnikov ipd."),
       ]),
       P(3, "Pomagajte Mihi oblikovati tabele relacijske podatkovne baze z njihovimi atributi. Vsaka tabela mora imeti primarni ključ.", [
           ("@slika", entitete(
               ("Uporabnik", ["#UporabnikID", "Ime", "Priimek", "Email", "Ulica", "→PoštnaŠtevilka"]),
               ("Pošta", ["#PoštnaŠtevilka", "Mesto", "Država"]),
               ("Naročilo", ["#NaročiloID", "→UporabnikID", "DatumNaročila", "Znesek"]),
               razmerja=["Uporabnik 1 : N Naročilo", "Pošta 1 : N Uporabnik"])),
           ("!Uporabnik(UporabnikID, …), Pošta(PoštnaŠtevilka, …), Naročilo(NaročiloID, UporabnikID, …)", "Naročilo dobi svoj ključ NaročiloID, ker ima en uporabnik lahko več naročil (Marko: 75,00 in 140,00). Možne so tudi druge smiselne delitve (npr. ločena tabela naslovov)."),
       ])]),

    N(["programiranje"],
      "Pečar Luka Kratkohlačnica polaga ploščice velikosti 3 × 2 enoti. Polaga jih v vodoravni (dolžina 3, višina 2) ali navpični postavitvi (dolžina 2, višina 3). Pri polaganju mora pogosto zadnjo ploščico v vrsti odrezati, ostanka pa ne more uporabiti. "
      "Luka poda programu višino in dolžino zidu v istih enotah, program pa izpiše, koliko celih ploščic potrebuje za vodoravno in koliko za navpično postavitev. Za zid višine 9 in dolžine 8 izpiše 15 (vodoravno) in 12 (navpično), za višino 8 in dolžino 9 pa 12 in 15.\n\n"
      "Na izpisu programa je ploščica prekrila funkcijo `CelePloscice`, ki vrne, koliko celih ploščic je potrebnih v eni vrsti oziroma stolpcu, poleg tega manjka konec obeh stavkov print:",
      [P(None, "", slika=koda('''
          plo_a = 3        # velikost ploščice ...
          plo_b = 2        # ... a x b

          def ... (prekrito)

          # preberemo velikost zidu
          zid_vis = int(input('Višina zidu > '))
          zid_dol = int(input('Dolžina zidu > '))

          print ('Število ploščic v vodoravni postavitvi: ', CelePloscice(zi ...
          print ('Število ploščic v navpični postavitvi: ', CelePloscice(zi ...''')),
       P(4, "Napišite prekrito funkcijo `CelePloscice` in dopolnite manjkajoči del stavkov print.", [
           ("vodoravno: ⌈8/3⌉ · ⌈9/2⌉ = 3 · 5 = 15", "V vrsti potrebujemo ⌈dolžina zidu / dolžina ploščice⌉ ploščic, prav tako po višini."),
           ("@koda", '''def CelePloscice(zid_dim, pl_dim):
    rezanih = (zid_dim % pl_dim > 0)     # True šteje kot 1
    return zid_dim // pl_dim + rezanih

print('Število ploščic v vodoravni postavitvi: ',
      CelePloscice(zid_dol, plo_a) * CelePloscice(zid_vis, plo_b))
print('Število ploščic v navpični postavitvi: ',
      CelePloscice(zid_dol, plo_b) * CelePloscice(zid_vis, plo_a))''', "Pri navpični postavitvi zamenjamo vlogi a in b."),
       ]),
       P(5, "Luka je ugotovil, da bi moral pri predračunu upoštevati še število ploščic, ki jih mora prerezati (za vodoravno postavitev). Za zid 9 × 8 je to 7, za zid 8 × 9 pa 0. "
            "Napišite funkcijo `RezanihPloscic(zid_dol, zid_vis, plo_a, plo_b)`, ki vrne število ploščic, ki jih mora Luka prerezati.", [
           (None, "Če dolžina zidu ni deljiva z dolžino ploščice, je odrezana zadnja ploščica v vsaki vrsti; če višina ni deljiva, je odrezana vsaka ploščica v zgornji vrsti. Vogalno ploščico bi tako šteli dvakrat."),
           ("@koda", '''def RezanihPloscic(zid_dol, zid_vis, plo_a, plo_b):
    rez_dol = (zid_dol % plo_a > 0)
    rez_vis = (zid_vis % plo_b > 0)
    vrstic = zid_vis // plo_b + rez_vis
    stolpcev = zid_dol // plo_a + rez_dol
    return stolpcev * rez_vis + vrstic * rez_dol - rez_vis * rez_dol''', ""),
           ("9 × 8: 3 · 1 + 5 · 1 − 1 = 7", "Preverimo na primeru."),
       ])]),

    N(["baze", "programiranje"],
      "Butale so zgledna srenja in prav ponosno povedo, da so pri njih vse ceste dvosmerne. Izdelali so register cest: oštevilčili so vsa križišča (od 1 do n) in vse ceste (od 1 do m). "
      "Potrebujejo informacijsko podporo registru, ki bo omogočala učinkovite poizvedbe o tem, kateri križišči povezuje dana cesta in katere ceste so priključene na križišče.",
      [P(3, "Prva butalska ideja je bila, da cestni register shranijo v relacijsko podatkovno bazo. Predlagajte model z entitetami in atributi ter glavnimi in tujimi ključi, ki bo omogočal zahtevani poizvedbi.", [
           ("@slika", entitete(("Križišče", ["#id_križišča"]), ("Cesta", ["#id_ceste", "→id_križišča_1", "→id_križišča_2"]),
                               razmerja=["Križišče 1 : N Cesta (dvakrat: prvo in drugo križišče ceste)"])),
           ("!Entiteti Križišče (glavni ključ id_križišča) in Cesta (glavni ključ id_ceste, tuja ključa id_križišča_1 in id_križišča_2).", "Kateri križišči povezuje cesta, preberemo iz zapisa ceste; ceste v križišču poiščemo med cestami, pri katerih je id_križišča_1 ali id_križišča_2 enak danemu."),
       ]),
       P(None, "Butalci so poskusili še z lastno rešitvijo. Peter je pripravil knjižnico `registerCest.py` s funkcijami `steviloKrizisc()` in `steviloCest()` (vrneta n in m), `PovezujeKrizisci(idCeste)` (vrne tabelo dveh križišč, ki ju povezuje cesta) in `PovezujeCeste(idKrizisca)` (vrne tabelo cest, ki izhajajo iz križišča). Primer uporabe:",
         slika=koda('''
          from registerCest import *
          n = steviloKrizisc()
          m = steviloCest()
          print("v registru je ", n, " križišč in", m, " cest.")
          for idCeste in range(m):   # izpišemo vse ceste in kateri križišči povezujejo
              krizisci = PovezujeKrizisci(idCeste)
              print("cesta ", idCeste, " povezuje križišči ", krizisci[0], " in ", krizisci[1])
          for idKrizisca in range(n):   # izpišemo, koliko cest se sreča v vsakem križišču
              ceste = PovezujeCeste(idKrizisca)
              print("V križišču ", idKrizisca, " se sreča ", len(ceste), " cest.")''')),
       P(4, "Velikost križišča je število cest, ki se stikajo v njem. Z uporabo Petrove knjižnice napišite funkcijo `NajvecjiKrizisci()`, ki poišče največji križišči in ju vrne kot rezultat. (Če poiščete samo največje križišče, dobite nekaj točk.)", [
           (None, "Hranimo največje in drugo največje križišče. Ko najdemo večje od največjega, prejšnje največje postane drugo."),
           ("@koda", '''def NajvecjiKrizisci():
    n = steviloKrizisc()
    prvo, drugo = -1, -1          # številki križišč
    v1, v2 = -1, -1               # njuni velikosti
    for k in range(n):
        vel = len(PovezujeCeste(k))
        if vel > v1:
            drugo, v2 = prvo, v1
            prvo, v1 = k, vel
        elif vel > v2:
            drugo, v2 = k, vel
    return [prvo, drugo]''', ""),
       ]),
       P(3, "Butalci so želeli preveriti, ali je cesta, ki je zabeležena, da povezuje križišči p in q, v resnici zavedena tudi pri obeh križiščih. Napišite program, ki izpiše ceste, ki naj bi povezovale križišči p in q, niso pa navedene pri enem od križišč p ali q.", [
           ("@koda", '''m = steviloCest()
for idCeste in range(m):
    p, q = PovezujeKrizisci(idCeste)
    if idCeste not in PovezujeCeste(p) or idCeste not in PovezujeCeste(q):
        print(idCeste)''', "Zaradi napake v uvodnem primeru naloge je RIC pri tej postavki vsem kandidatom priznal 3 točke."),
       ])]),

    N(["programiranje", "algoritem"],
      "V butalski šoli izračunajo stopnjo zaljubljenosti (od 1 do 100) na sila čuden način, ki ga razložimo v dveh delih.\n\n"
      "**Igra dva na dva.** Imamo seznam števk. V enem koraku tekmovalec sešteje prvo in zadnjo števko; vsota predstavlja prvo ali prvi dve števki novega seznama. Nadaljuje z drugo in predzadnjo števko in tako naprej. "
      "Če je bila dolžina seznama liha, srednjo števko samo pripiše na konec. Če ima novi seznam eno ali dve števki, je igra končana, sicer se korak ponovi. Primer: 2911121 → 31121 (2+1 = 3, 9+2 = 11, 1+1 = 2, srednja 1) → 431 → 53.\n\n"
      "**Seznam števk.** Par napiše svoji imeni z velikimi tiskanimi črkami, združi vse črke in jih abecedno uredi ter prešteje, kolikokrat se pojavi posamezna črka. Te števke tvorijo seznam, na katerem izvedemo igro dva na dva, izidu pa prištejemo 1. "
      "Primer: MIHEC in MANCA: A = 2, C = 2, E = 1, H = 1, I = 1, M = 2, N = 1, torej 2211121 → 3421 → 46, stopnja zaljubljenosti je 47.",
      [P(3, "Mihec se čez en teden na novo zaljubi v sošolko Petro. Pomagajte mu izračunati stopnjo zaljubljenosti.", [
           ("MIHEC + PETRA: A = 1, C = 1, E = 2, H = 1, I = 1, M = 1, P = 1, R = 1, T = 1", "Črke v abecednem vrstnem redu."),
           ("112111111", ""),
           ("→ 22321 → 343 → 64", "1+1, 1+1, 2+1, 1+1 in srednja 1; nato 2+1, 2+2, srednja 3; nato 3+3 in 4."),
           ("!64 + 1 = 65", ""),
       ]),
       P(3, "Napišite funkcijo `dva_na_dva(seznam)`, ki kot argument dobi seznam števk, vrne pa izid igre kot število med 0 in 99.", [
           ("@koda", '''def dva_na_dva(seznam):
    n = len(seznam)
    if n == 0:
        return 0
    if n == 1:
        return seznam[0]
    if n == 2:
        return seznam[0] * 10 + seznam[1]
    nov = []
    for i in range(n // 2):
        vsota = seznam[i] + seznam[n - 1 - i]
        if vsota >= 10:
            nov.append(vsota // 10)
        nov.append(vsota % 10)
    if n % 2 == 1:
        nov.append(seznam[n // 2])
    return dva_na_dva(nov)''', "Rekurzija: dokler je števk več kot dve, naredimo nov korak. Dvomestna vsota prispeva dve števki."),
       ]),
       P(4, "Napišite funkcijo `kalkulator_zaljubljenosti(ime1, ime2)`, ki vrne stopnjo zaljubljenosti med 1 in 100. Predpostavite, da funkcija `dva_na_dva` deluje. Na voljo je `abeceda = 'ABCČDEFGHIJKLMNOPRSŠTUVZŽ'`, imeni pretvorimo v velike črke z `upper()`.", [
           ("@koda", '''abeceda = 'ABCČDEFGHIJKLMNOPRSŠTUVZŽ'

def kalkulator_zaljubljenosti(ime1, ime2):
    imeni = ime1.upper() + ime2.upper()
    seznam = []
    for crka in abeceda:
        stevec = imeni.count(crka)
        if stevec > 0:
            for c in str(stevec):      # npr. 12 → 1, 2
                seznam.append(int(c))
    return dva_na_dva(seznam) + 1''', "Gremo po abecedi, za vsako prisotno črko dodamo števke njenega števila pojavitev (lahko je tudi 10 ali več)."),
       ])]),
]
