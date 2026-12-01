LETO, ROK, IZVEDBA, DATUM = 2021, "jesenski", 2, "sobota, 28. avgust 2021"
RIC = {
    1: "https://www.ric.si/mma/M212-451-2-1.pdf/2022040407574742/?m=1649051867",
    2: "https://www.ric.si/mma/M212-451-2-2.pdf/2022040407574790/?m=1649051867",
    "ocenjevanje": "https://www.ric.si/mma/M212-451-2-3_novo.pdf/2022041108062149/?m=1649657181",
}

PIN = preglednica([
    ["**Ime**", "**Priimek**", "**DŠ**", "**Koda**", "**Odmik**", "**PIN**"],
    ["Lukež", "Drnulja", "42939549", 76, 1, "2939"],
    ["Andraž", "Slamorezec", "23487322", 65, "", ""],
    ["Pavla", "Zaropotaj", "30575009", 80, "", ""],
    ["Jurček", "Griža", "78087265", 74, "", ""],
    ["Bošte", "Krevs", "69517491", 66, "", ""],
    ["Petra", "Strama", "53087827", 80, "", ""],
    ["Marko", "Črmaž", "87765380", 77, "", ""],
    ["Špela", "Kišovar", "71110267", 138, "", ""],
])

CRKA_S = koda(".###.\n#...#\n#....\n.###.\n....#\n#...#\n.###.")

POLA1 = [
    N(["algoritem", "programski_jezik"],
      "Ali lahko vsak algoritem zapišemo v programskem jeziku Python? Utemeljite.",
      [P(1, "", [
           ("!Da.", "Program je le eden od načinov zapisa algoritma (poleg psevdokode, diagrama poteka in naravnega jezika); Python je splošno namenski jezik, v katerem lahko zapišemo vsak postopek."),
       ])]),

    N(["zapis_podatkov"],
      "Vsak način kodiranja (A png, B Unicode, C zip, D UTF-8, E mp4, F wav) priredite največ eni obliki podatkov: brezizgubno stisnjena datoteka, video, zvok, znaki (vključno s kitajskimi in japonskimi pismenkami), slika.",
      [P(1, "", [
           ("!brezizgubno stisnjena datoteka – C (zip); video – E (mp4); zvok – F (wav)", ""),
           ("!znaki – B ali D (Unicode / UTF-8); slika – A (png)", "Eden od B in D ostane nerazporejen, ker vsaka oblika dobi le en način."),
       ])]),

    N(["pisna", "zapis_podatkov"],
      "Peter je našel listek z zapisom `110010000100000101010011` in pripisom ISO-8859-2 (Latin 2). V kodni tabeli ISO-8859-2 ima A kodo 65, S 83, Č pa 200. Razvozlajte sporočilo.",
      [P(1, "", [
           (None, "Razdelimo na zloge: 11001000 | 01000001 | 01010011"),
           ("200, 65, 83", ""),
           ("!ČAS", ""),
       ])]),

    N(["zvok"],
      "Nestisnjena datoteka (brez glave in repa) z Odo radosti ima 38 631 600 bajtov. Posnetek je vzorčen s 44 100 Hz, 16 biti, stereo. Koliko časa traja posnetek? Utemeljite.",
      [P(1, "", [
           ("44 100 · 16 · 2 = 1 411 200 bitov/s = 176 400 B/s", ""),
           ("t = 38 631 600 / 176 400 = 219 s", ""),
           ("!219 s = 3 min 39 s", ""),
       ])]),

    N(["komuniciranje"],
      "Cezarjeva šifra krožno zamakne črke slovenske abecede (z zamikom 3: A → Č, B → D, …, V → A, Z → B, Ž → C), ostali znaki ostanejo. Županova hči je uporabila zamik 13 in poslala: MHM CS JČUICV. Ugotovite vsebino.",
      [P(1, "", [
           (None, "Abeceda ima 25 črk (A = 0, B = 1, … Ž = 24). Dešifriramo z zamikom 13 nazaj (oziroma 12 naprej)."),
           (None, "M (13) → A (0), H (8) → T (20), J (10) → V (22), Č (3) → O (15), U (21) → H (8), I (9) → U (21), C (2) → N (14), S (18) → E (5), V (22) → I (9)"),
           ("!ATA NE VOHUNI", "V 26-črkovni angleški abecedi je zamik 13 (ROT13) sam sebi obraten, v 25-črkovni slovenski pa ni, zato moramo res zamikati nazaj."),
       ])]),

    N(["temeljni_pojmi"],
      "Cefizelj je razbil občinsko blagajno s srebrniki (na eni strani številka, na drugi podoba Šprince Marogle).",
      [P(1, "Iz blagajne je padlo 10 srebrnikov. Koliko informacije je dobil, ko je videl, da je le na enem padla podoba, na drugih pa številka?", [
           (None, "Izvedel je, kateri od 10 srebrnikov kaže podobo: 10 enako verjetnih možnosti."),
           ("!log_{2} 10 ≈ 3,32 bita", ""),
       ]),
       P(1, "Srebrnik je metal v zrak in petkrat zapored je padla podoba. Koliko informacije je dobil?", [
           ("5 · log_{2} 2 = 5", ""),
           ("!5 bitov", ""),
       ])]),

    N(["baze"],
      "V butalski šoli so se učili o entitetah in atributih.",
      [P(1, "Kaj je atribut?", [("!Lastnost entitete.", "")]),
       P(1, "Pojme SLADOLED, METKA HITRA, KAPACITETA, ŠTEVILO SEDEŽEV, DIJAK, ČOKOLADEN, 8 GB, AVTOMOBIL, IME IN PRIIMEK, OKUS, 5, SRAM razporedite v vrstice (entiteta – atribut – vrednost); prva je SLADOLED – OKUS – ČOKOLADEN.", [
           ("@slika", tabela(["Entiteta", "Atribut", "Vrednost"], [
               ["SLADOLED", "OKUS", "ČOKOLADEN"], ["DIJAK", "IME IN PRIIMEK", "METKA HITRA"], ["SRAM", "KAPACITETA", "8 GB"], ["AVTOMOBIL", "ŠTEVILO SEDEŽEV", "5"]])),
           ("!DIJAK – IME IN PRIIMEK – METKA HITRA; SRAM – KAPACITETA – 8 GB; AVTOMOBIL – ŠTEVILO SEDEŽEV – 5", ""),
       ])]),

    N(["programska_oprema", "zapis_podatkov"],
      "Povežite pojme A 計算機科學, B ključ, C prozorno ozadje, D A$123 z izdelki oziroma standardi 1 OpenOffice Calc, 2 GIF, 3 Unicode, 4 SQL.",
      [P(2, "", [
           ("!A 3, B 4, C 2, D 1", "Pismenke zapišemo z Unicode; ključ je pojem iz baz (SQL); GIF podpira prosojnost; A$123 je absolutni sklic na celico v preglednici."),
       ])]),

    N(["baze"],
      "Pri relacijskih podatkovnih bazah srečujemo izraza primarni in tuji ključ.",
      [P(1, "Kaj je primarni ključ in za kaj ga uporabljamo?", [("!Atribut (ali skupina), ki enolično označuje vsak zapis v tabeli.", "")]),
       P(1, "Kaj je tuji ključ in za kaj ga uporabljamo?", [("!Atribut, ki se sklicuje na primarni ključ druge tabele in tako povezuje zapise v različnih tabelah.", "")])]),

    N(["omrezja"],
      "V butalskem računskem centru so na usmerjevalnik povezani strežnik, trije računalniki in požarna pregrada; za požarno pregrado sta spletni strežnik in internet. Uporabljajo IPv4.",
      [P(None, "", slika=opis("Shema: na osrednji usmerjevalnik so povezani strežnik in trije računalniki ter požarna pregrada; na požarno pregrado sta povezana spletni strežnik in internet.")),
       P(1, "Kakšno topologijo uporabljajo?", [("!Zvezdo.", "Vse naprave so povezane na osrednji element.")]),
       P(2, "Kateri element predstavlja ozko grlo za hitrost delovanja? Utemeljite.", [
           ("!Usmerjevalnik.", "Prek njega poteka ves promet med napravami (podobno velja za požarno pregrado za promet z internetom)."),
       ])]),

    N(["splet", "omrezja"],
      "Naslov URL je sestavljen iz protokola, naslova strežnika, naslova vira na strežniku in številke vrat. Butalska knjižnica: `psks://knjiznica.bu:4242/Sodni_spisi/Višnja_gora.pdf`.",
      [P(2, "Kateri so štirje deli naslova URL? Opišite jih na zgornjem primeru.", [
           ("!psks – protokol", ""),
           ("!knjiznica.bu – ime strežnika (domena)", ""),
           ("!4242 – številka vrat (storitev)", ""),
           ("!Sodni_spisi/Višnja_gora.pdf – pot do vira na strežniku", ""),
       ]),
       P(1, "Kaj lahko napadalec doseže pri protokolu http in česa ne more pri https?", [
           ("!Pri http vidi (in lahko spremeni) nešifrirano vsebino prenosa, pri https je vsebina šifrirana.", ""),
       ])]),

    N(["slika"],
      "Za zapis barv uporabljamo različne barvne modele.",
      [P(1, "Kaj pomenijo črke v oznaki CMYK?", [("!Cyan (sinja), Magenta (škrlatna), Yellow (rumena), Key/Black (črna)", "")]),
       P(1, "Napišite primer naprave, ki slike prikazuje na odštevalni način.", [("!Tiskalnik", "")]),
       P(1, "Rdeča (#FF0000) je v CMYK (0 %, 100 %, 100 %, 0 %). Kako tiskalnik natisne rdečo črto?", [
           ("!Natisne enako količino škrlatne in rumene, sinje in črne pa nič.", "Škrlatna vpije zeleno, rumena modro, odbije se le rdeča."),
       ])]),

    N(["odlocanje"],
      "Družina Novak, ki živi v bloku, izbira pasmo psa z odločitvenim modelom. Drevo: Domača_žival (ni primerna, primerna, odlična izbira) s podkriteriji Kriterij_1, Cena (predrago, sprejemljivo) in Nega_živali (prezahtevno, obvladljivo).",
      [P(1, "Kateri kriterij, ki je tudi izločitveni, ne sme manjkati?", [
           ("!Glasnost (lajanje) psa", "V bloku ne smejo motiti sosedov."),
       ]),
       P(1, "Zapišite mersko lestvico za Kriterij_1.", [("!je glasen, ni glasen", "")]),
       P(1, "Izpolnite pravilo, iz katerega je razvidno, da je Kriterij_1 izločitveni (Kriterij_1 | Cena | Nega_živali | Domača_žival).", [
           ("!je glasen | * | * | ni primerna", "Ne glede na ostala kriterija je glasen pes neprimeren."),
       ]),
       P(1, "Kateri kriterij je primeren za analizo kaj-če?", [
           ("!Cena", "Ceno lahko spreminjamo (npr. popust), glasnosti in nege izbranega psa pa ne."),
       ])]),

    N(["programska_oprema"],
      "Dodeljevanje virov uporabniškim programom je pomembno opravilo (npr. vrstni red tiskanja dveh uporabnikov).",
      [P(1, "Kako se imenuje program, ki skrbi za dodeljevanje virov?", [("!Operacijski sistem", "")]),
       P(2, "Ali tudi pametni telefoni potrebujejo operacijski sistem? Utemeljite.", [
           ("!Da.", "Tudi telefon ima vire (pomnilnik, zaslon, zvočnik, mikrofon, procesor), ki jih mora nekdo dodeljevati aplikacijam."),
       ]),
       P(2, "Razložite pojma večuporabniški in večopravilni operacijski sistem.", [
           ("!Večuporabniški: na istem računalniku lahko dela več uporabnikov (z ločenimi računi).", ""),
           ("!Večopravilni: hkrati (navidezno) izvaja več procesov.", ""),
       ])]),

    N(["programiranje"],
      "Dijaki pišejo štiri šolske naloge po 100 točk. Končna ocena je povprečje; če dijak pri vsaki nalogi doseže vsaj 35 točk, se povprečje pomnoži z 1,1 (npr. 41, 38, 65, 52 → 49 · 1,1 = 53,9).",
      [P(2, "Izračunajte končno povprečje: Juš 32, 38, 51, 53; Nika 57, 42, 77, 89; Lana 80, 36, 88, 83; Matej 38, 35, 58, 52.", [
           ("@slika", tabela(["Dijak", "Povprečje", "Vse ≥ 35?", "Končno"], [
               ["Juš", "43,5", "ne (32)", "43,5"], ["Nika", "66,25", "da", "72,9"], ["Lana", "71,75", "da", "78,9"], ["Matej", "45,75", "da (35 je še dovolj)", "50,3"]])),
           ("!Juš 43,5; Nika 72,9; Lana 78,9; Matej 50,3", ""),
       ]),
       P(3, "Napišite funkcijo, ki sprejme tabelo štirih ocen in vrne True, če je treba povprečje pomnožiti s faktorjem, sicer False.", [
           ("@koda", "SPODNJA_MEJA = 35\n\ndef pomnozim_s_faktorjem(ocene):\n    for ocena in ocene:\n        if ocena < SPODNJA_MEJA:\n            return False\n    return True",
            "Že ena ocena pod mejo pomeni, da faktorja ni. Mejo zapišemo kot konstanto, dolžine tabele pa ne vpisujemo ročno."),
       ])]),
]

POLA2 = [
    N(["preglednice", "baze"],
      "Peter je za knjižnico Butenknjiga v preglednici izdelal aplikacijo za izposojo s stolpci: stranka (ime, priimek, naslov), knjižnično gradivo (naslov, kategorija, avtor, založba, leto izdaje), datum izposoje in datum vrnitve.",
      [P(1, "Vpišite podatke: Laudon Štimani (Butale 24) si je 4. januarja sposodil mladinsko knjigo (M) Ptički brez gnezda (Fran Milčinski, Karantanija, 2005) in jo vrnil 20. januarja; tedaj si je sposodil ZF roman Štoparski vodnik po galaksiji (Douglas Adams, Založba Pivec, 2014) in ga vrnil 27. januarja. "
             "Fida Kljukec (Butale 13) si je 21. januarja sposodil Ptičke brez gnezda in jih vrnil 30. januarja.", [
           ("@slika", tabela(["Ime", "Priimek", "Naslov", "Naslov gradiva", "Kat.", "Avtor", "Založba", "Leto", "Izposoja", "Vrnitev"], [
               ["Laudon", "Štimani", "Butale 24", "Ptički brez gnezda", "M", "Fran Milčinski", "Karantanija", 2005, "4. 1.", "20. 1."],
               ["Laudon", "Štimani", "Butale 24", "Štoparski vodnik po galaksiji", "ZF", "Douglas Adams", "Založba Pivec", 2014, "20. 1.", "27. 1."],
               ["Fida", "Kljukec", "Butale 13", "Ptički brez gnezda", "M", "Fran Milčinski", "Karantanija", 2005, "21. 1.", "30. 1."]])),
           ("!Tri vrstice, vsaka izposoja posebej", "Podatki o stranki in knjigi se ponavljajo; v rešitvah RIC je pri prvi izposoji pomotoma 5. 1."),
       ]),
       P(3, "Laudon se je preselil, Peter pa bi moral popraviti več vrstic. Predlagajte model E-R z entitetami, atributi, ključi in števnostmi, da se naslov popravi le na enem mestu.", [
           ("@slika", entitete(
               ("STRANKA", ["#id_stranke", "ime", "priimek", "naslov"]),
               ("GRADIVO", ["#id_gradiva", "naslov", "kategorija", "avtor", "založba", "leto_izdaje"]),
               ("IZPOSOJA", ["#id_izposoje", "→id_stranke", "→id_gradiva", "datum_izposoje", "datum_vrnitve"]),
               razmerja=["STRANKA 1 : N IZPOSOJA", "GRADIVO 1 : N IZPOSOJA"])),
           ("!STRANKA, GRADIVO in IZPOSOJA; STRANKA 1 : N IZPOSOJA, GRADIVO 1 : N IZPOSOJA", "Naslov je zapisan le enkrat v tabeli STRANKA."),
       ]),
       P(1, "Peter nima sistema za upravljanje baz. Kako lahko model izvede s preglednicami?", [
           ("!Vsako entiteto da na svoj delovni list (tabelo), tabele pa povezuje prek ključev.", ""),
       ])]),

    N(["zapis_podatkov"],
      "Lučka, Lana in Luka so izdelali kodne tabele za prvih deset velikih črk.",
      [P(None, "", slika=tabela(["Črka", "Lučka", "Lana", "Luka"], [
           ["A", "1111", "00", "0"], ["B", "1110", "100", "1"], ["C", "1101", "1010", "10"], ["Č", "1100", "10110", "11"],
           ["D", "1011", "101110", "100"], ["E", "1010", "01", "101"], ["F", "1001", "110", "110"], ["G", "1000", "1110", "111"],
           ["H", "0111", "11110", "1000"], ["I", "0110", "111110", "1001"]])),
       P(2, "Ali lahko z vsemi tremi tabelami enolično zapišemo besedo DEDI? Utemeljite.", [
           ("!Z Lučkino in Lanino da, z Lukovo ne.", ""),
           (None, "Lučka ima vse kode enako dolge; pri Lani nobena koda ni začetek (predpona) druge. Pri Luki je D = 100, kar lahko preberemo tudi kot B A A ali C A."),
       ]),
       P(2, "Katero tabelo je najbolj smiselno uporabiti za besedo ADA? Utemeljite.", [
           ("!Lanino.", "Je enolična in porabi 10 bitov, Lučkina pa 12."),
       ]),
       P(1, "Z izbrano tabelo zapišite ADA.", [("00 | 101110 | 00", ""), ("!0010111000", "")])]),

    N(["programiranje", "slika"],
      "Prikazovalnik ima 80 × 48 LED. `Prizgi(x, y, R, G, B)` prižge točko (0 ≤ x < 80, 0 ≤ y < 48, izhodišče spodaj levo); (0, 0, 0) točko ugasne. Črke so široke 5 in visoke 7 točk.",
      [P(2, "Napišite `IzpisiS(barva)`, ki izpiše črko S s spodnjim levim kotom v točki (3, 5). Barva je 24-bitno število (prvih 8 bitov rdeča, nato zelena, nato modra). Oblika črke (# prižgana, . ugasnjena), od zgoraj navzdol:", [
           ("@koda", "def Prizgi3V(x, y, R, G, B):      # tri točke vodoravno\n    for i in range(3):\n        Prizgi(x+i, y, R, G, B)\n\ndef Prizgi2N(x, y, R, G, B):      # dve točki navpično\n    for i in range(2):\n        Prizgi(x, y+i, R, G, B)\n\ndef IzpisiS(barva):\n    x, y = 3, 5\n    R = barva // (256*256)\n    G = (barva // 256) % 256\n    B = barva % 256\n    Prizgi3V(x+1, y, R, G, B)\n    Prizgi(x, y+1, R, G, B)\n    Prizgi2N(x+4, y+1, R, G, B)\n    Prizgi3V(x+1, y+3, R, G, B)\n    Prizgi2N(x, y+4, R, G, B)\n    Prizgi(x+4, y+5, R, G, B)\n    Prizgi3V(x+1, y+6, R, G, B)",
            "Komponente barve dobimo s celoštevilskim deljenjem in ostankom pri deljenju z 256. Vrstice rišemo od spodaj (y) navzgor (y+6)."),
       ], slika=CRKA_S),
       P(1, "Funkciji za uporabnost manjkata dva parametra. Katera in zakaj?", [
           ("!x in y (položaj črke)", "Brez njiju vse črke izpišemo na isto mesto, npr. besede AHA ne moremo izpisati."),
       ]),
       P(2, "Na sredo prikazovalnika naj se izpiše SOL rdeče za 2 s, nato je zaslon ugasnjen 1 s, nato SOL modro 2 s, ugasnjeno 1 s in tako naprej v nedogled. Med črkami je ena točka presledka. Uporabite `Cakaj(cas)` in funkcije IzpisiS, IzpisiO, IzpisiL (s parametri x, y, barva).", [
           ("@koda", "def IzpisiSol(x, y, barva):\n    IzpisiS(x, y, barva)\n    IzpisiO(x + 6, y, barva)\n    IzpisiL(x + 12, y, barva)\n\ndef ReklamaZaSol():\n    rdeca = 255 * 256 * 256\n    modra = 255\n    crna = 0\n    x = (80 - (5 + 1 + 5 + 1 + 5)) // 2\n    y = (48 - 7) // 2\n    while True:\n        IzpisiSol(x, y, rdeca)\n        Cakaj(2)\n        IzpisiSol(x, y, crna)\n        Cakaj(1)\n        IzpisiSol(x, y, modra)\n        Cakaj(2)\n        IzpisiSol(x, y, crna)\n        Cakaj(1)",
            "Napis je širok 17 točk, zato je x = 31; visok je 7, zato je y = 20. Ugasnemo tako, da isti napis izpišemo s črno (0)."),
       ])]),

    N(["splet"],
      "Peter izdeluje spletno stran o zvezdah. Opis strani je sestavljen iz glave in telesa.",
      [P(2, "Napišite, kateri podatki sodijo v glavo in kateri v telo.", [
           ("!Glava: metapodatki o strani (naslov, nabor znakov `<meta charset=\"utf-8\">`, povezave na sloge).", ""),
           ("!Telo: vsebina, ki se prikaže na strani.", ""),
       ]),
       P(2, "Označite, ali spodnje značke sodijo v glavo ali v telo: `<title>Zvezde</title>`, `<img src=\"severnica.png\">`, `<h1>Rimska cesta</h1>`, `<p>Zgodbe o Mlečni cesti</p>`, `<meta charset=\"utf-8\">`, `<a href=\"galaksija.html\">GALAKSIJA</a>`.", [
           ("!Glava: title, meta", ""),
           ("!Telo: img, h1, p, a", ""),
       ]),
       P(2, "Kje se prikaže naslov »Zvezde« in kje »Rimska cesta«?", [
           ("!»Zvezde« (title) na zavihku oz. v naslovni vrstici brskalnika; »Rimska cesta« (h1) kot naslov na sami strani.", ""),
       ]),
       P(1, "Stran index.html je v mapi strani, slika severnica.png pa v mapi slike (obe sta v mapi Akcija na disku D:; tam sta še mapi slogi in ozadja). Slika se z `<img src=\"severnica.png\">` ni prikazala. Kako popraviti kodo?", [
           ("!`<img src=\"../slike/severnica.png\">`", "Iz mape strani gremo eno raven višje (..) in nato v mapo slike."),
       ]),
       P(1, "Kako se imenuje uporabljena oblika naslavljanja?", [("!Relativno naslavljanje", "")]),
       P(1, "Zvočni posnetek ima v formatu wav in mp3. Katerega naj objavi? Utemeljite.", [
           ("!MP3", "Za enako dolg posnetek je treba prenesti bistveno manj podatkov kot pri wav."),
       ])]),

    N(["preglednice"],
      "Banka bo komitentom poslala nove PIN-številke: štiri zaporedne števke iz osemmestne davčne številke (DŠ), pri čemer je začetek odmaknjen za ostanek pri deljenju kode začetnice imena (ISO 8859-2) s 5. "
      "Lukež: DŠ 42939549, L ima kodo 76, 76 mod 5 = 1, PIN = 2939. Na voljo sta funkciji MID(besedilo; zacetek; stevilo) in MOD(deljenec; delitelj).",
      [P(None, "", slika=PIN),
       P(3, "V stolpec E vpišite odmik za vsakega občana.", [
           ("!Andraž 0, Pavla 0, Jurček 4, Bošte 1, Petra 0, Marko 2, Špela 3", "65, 80, 80 so deljiva s 5; 74 → 4, 66 → 1, 77 → 2, 138 → 3."),
       ]),
       P(1, "Napišite formulo za odmik v celici E3.", [("!=MOD(D3; 5)", "")]),
       P(3, "V stolpec F vpišite PIN-številke.", [
           ("!Andraž 2348, Pavla 3057, Jurček 7265, Bošte 9517, Petra 5308, Marko 7653, Špela 1026", "Začnemo pri števki 1 + odmik in vzamemo štiri števke."),
       ]),
       P(1, "Napišite formulo za PIN v celici F3.", [("!=MID(C3; 1+E3; 4)", "Položaji v MID se štejejo od 1, zato prištejemo 1.")]),
       P(2, "S funkcijami RAND(), ROUNDDOWN(stevilo; st_decimalk) in TEXT(stevilo) napišite formulo za G3, ki ustvari naključno PIN-številko med 1000 in 9999.", [
           ("!=TEXT(ROUNDDOWN(RAND()*9000+1000; 0))", "RAND()·9000 je med 0 in 8999,99…; s +1000 in zaokrožanjem navzdol dobimo cela števila 1000 … 9999."),
       ])]),

    N(["programiranje"],
      "Butalska banka ima šparovčke s številkami 1 … 1200. Zanje skrbijo uradniki po vrsti Matevž, Francot, Mihaela, Rozi, Matevž, Francot … (šparovček 39 šteje Mihaela).",
      [P(1, "Kdo bo štel denar v šparovčku 893?", [("893 % 4 = 1", ""), ("!Matevž", "")]),
       P(4, "Dopolnite funkcijo `skrbnikSparovcka(stevilka)`, ki vrne ime uradnika.", [
           ("@koda", "def skrbnikSparovcka(stevilka):\n    skrbnik = ['Matevž', 'Francot', 'Mihaela', 'Rozi']\n    return skrbnik[(stevilka - 1) % 4]",
            "Šparovčki se štejejo od 1, indeksi seznama pa od 0, zato najprej odštejemo 1."),
       ]),
       P(None, "Seznami OSEBA (po abecedi), SPAROVCEK in BOGATAS so vzporedni: npr. [0] Avtokupil, Rozalija – 642 – True; [1] Brezovidel, Micka – 367 – False; [2] Bučopihal, Francot – 918 – False; … [899] Železobutnil, Jurež – 783 – True. BOGATAS pove, ali je v šparovčku več kot 1000 tolarjev."),
       P(1, "Kako je ime lastniku šparovčka 783?", [("!Jurež Železobutnil", "Šparovček 783 je na indeksu 899.")]),
       P(4, "Dopolnite funkcijo `butalskiBogatasi(BOGATAS)`, ki vrne število bogatašev.", [
           ("@koda", "def butalskiBogatasi(BOGATAS):\n    dolzina = len(BOGATAS)\n    stevilo = 0\n    for i in range(dolzina):\n        if BOGATAS[i] == True:\n            stevilo += 1\n    return stevilo",
            "V poli je funkcija `length`, ki je Python nima; pravilno je `len`."),
       ])]),
]
