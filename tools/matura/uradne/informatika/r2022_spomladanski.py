LETO, ROK, DATUM = 2022, "spomladanski", "ponedeljek, 13. junij 2022"
RIC = {
    1: "https://www.ric.si/mma/M221-451-1-1.pdf/2022101109554093/?m=1665474940",
    2: "https://www.ric.si/mma/M221-451-1-2.pdf/2022101109554052/?m=1665474940",
    "ocenjevanje": "https://www.ric.si/mma/M221-451-1-3.pdf/2022101109554140/?m=1665474941",
}

NAGRADA = """# Nagradna denarnica – Metka
import random

def nagrajevanje(a, b):  # naročena funkcija
    if a > b:
        zamenjava = a
        a = b
        b = zamenjava
    print("Število tvojih bankovcev v denarnici je", b-a, "in so:")
    denarnica = [5, 10, 20, 10, 50, 10, 5, 20, 50]
    nagrada = 0
    for bankovec in denarnica[a:b]:  # izbira bankovcev iz denarnice
        print(bankovec, "€")
        nagrada = nagrada + bankovec
    return nagrada

# Testiranje:
                                     # naključna številka:
n_številka = random.randrange(0, 8)
                                     # srečna številka:
s_številka = int(input("Vnesi srečno številko med 1 in 9:")) - 1

izplačilo = nagrajevanje(s_številka, n_številka)
print("Nagrada je vredna", izplačilo, "€.")"""

POLA1 = [
    N(["druzbeni_vidiki"],
      "Družbeni razvoj je šel od agrarne prek industrijske do informacijske družbe; vsaka oblika ustvarja tipične izdelke, ki jih prejšnje niso poznale. Označite izdelke, tipične za informacijsko družbo.",
      [P(1, "", [
           ("!B in E", "Računalniško omrežje in kriptovaluta. Avtomobil je izdelek industrijske družbe, šifrirni stroj in papirnati denar pa sta starejša."),
       ], slika=izbire("Avtomobil.", "Računalniško omrežje.", "Šifrirni stroj.", "Papirnati denar.", "Kriptovaluta."))]),

    N(["zapis_podatkov"],
      "Butalski vrtec obiskuje 62 otrok. Vzgojiteljice so vsakemu otroku izdelale kodo iz dveh znakov, ☯ in ☼. Najmanj koliko mestna mora biti koda, če so vse kode enako dolge in se vse začnejo z ☼? Računsko utemeljite.",
      [P(1, "", [
           ("2^5 = 32 < 62 ≤ 2^6 = 64", "Za razlikovanje 62 otrok potrebujemo 6 mest."),
           ("!7 mest", "Prvo mesto je pri vseh enako (☼), zato ne nosi informacije in ga prištejemo."),
       ])]),

    N(["zgradba_racunalnika"],
      "Poimenujte in opredelite funkcije označenih enot von Neumannovega modela računalnika.",
      [P(None, "", slika=opis("Shema: enota 3 je s puščico povezana v enoto 1, ta pa s puščico v enoto 4. Enota 1 je z enoto 2 povezana v obe smeri; enoti 1 in 2 sta skupaj v sivem okvirju.")),
       P(1, "", [
           ("!1 CPE: obdeluje podatke in izvaja ukaze", ""),
           ("!2 pomnilnik: hrani podatke in programe", "Primarni (RAM) med izvajanjem, sekundarni (disk) trajno."),
           ("!3 vhodne enote: podatke pretvorijo v dvojiško obliko", ""),
           ("!4 izhodne enote: podatke pretvorijo v ljudem razumljivo obliko", ""),
       ])]),

    N(["strojna_oprema", "slika"],
      "Razmerje stranic (X : Y, širina proti višini) je pomembno tudi pri zaslonih. Na sliki so tri naprave: pokončen pametni telefon, širok televizor in bolj kvadraten starejši monitor. Pod vsako vpišite ustrezno razmerje: A 9 : 18, B 16 : 9, C 4 : 3.",
      [P(1, "", [
           ("!Monitor: C (4 : 3); televizor: B (16 : 9); telefon: A (9 : 18)", "Telefon je višji kot širok, zato je prvo število manjše."),
       ])]),

    N(["programska_oprema", "komuniciranje"],
      "Datoteko z zapiski predavanj lahko shranimo v oblak ali neposredno na napravo. Zapišite in utemeljite eno dobro lastnost vsakega načina.",
      [P(1, "", [
           ("!Oblak: datoteka je dostopna tudi z drugih naprav (in je varna, če naprava odpove).", ""),
           ("!Naprava: datoteka je dostopna tudi brez povezave v omrežje.", ""),
       ])]),

    N(["temeljni_pojmi"],
      "Šahovnica ima 64 polj, polovica je belih in polovica črnih. Odgovore pojasnite z računom.",
      [P(1, "Koliko bitov informacije dobimo, če izvemo, da figura stoji na črnem polju?", [
           ("I = −log_{2}(1/2)", "Dve enako verjetni možnosti."),
           ("!1 bit", ""),
       ]),
       P(1, "Koliko bitov dobimo, če izvemo, da figura stoji v prvi vrsti?", [
           ("I = −log_{2}(1/8)", "Vrstic je 8."),
           ("!3 biti", ""),
       ])]),

    N(["omrezja", "zapis_podatkov"],
      "Datoteko smo prenesli s konstantno hitrostjo 512 kib/s v 3 minutah in 35 sekundah.",
      [P(2, "Kako velika je bila datoteka? Računsko utemeljite in rezultat zaokrožite na MiB natančno.", [
           (None, "t = 3 · 60 + 35 = 215 s"),
           ("512 kib/s · 215 s = 110 080 kib", ""),
           ("110 080 kib / 8 = 13 760 KiB; 13 760 / 1024 = 13,44 MiB", ""),
           ("!13 MiB", ""),
       ])]),

    N(["zapis_podatkov"],
      "V butalsko šolo je bilo vpisanih 16 dijakov s številkami 0–15, za zapis so predvideli 4 bite. Sredi leta je prišla nova dijakinja s številko 16. Peter je rekel, da petih bitov ne morejo uporabiti, lahko pa večkrat po štiri bite: "
      "številke 15 dijakov bodo zapisane s 4 biti, preostalih dveh pa z 8 biti.",
      [P(2, "Opišite, kako naj se zapišejo identifikacijske številke dijakov.", [
           ("!Številke 0–14 zapišemo s 4 biti (0000 … 1110).", ""),
           ("!Koda 1111 je ubežni znak: 15 → 1111 0000, 16 → 1111 0001.", "Ko sistem prebere 1111, ve, da sledijo še štirje biti."),
       ])]),

    N(["baze"],
      "Povežite pojme s področja podatkovnih baz: 1 model realnosti, 2 relacija, 3 primarni ključ, 4 logični podatkovni model, 5 konceptualni podatkovni model z A model E-R, B tabela, C relacijski podatkovni model, D atribut, E podatkovna baza.",
      [P(2, "", [
           ("!1 E, 2 B, 3 D, 4 C, 5 A", "Podatkovna baza je model realnosti; relacija je tabela; primarni ključ je atribut; relacijski model je logični, model E-R pa konceptualni."),
       ])]),

    N(["omrezja", "zapis_podatkov"],
      "Naslov naprave v protokolu Ethernet ima 48 bitov in je shranjen v šestih 8-bitnih registrih; zapišemo ga s šestimi dvomestnimi šestnajstiškimi števili.",
      [P(1, "Zapišite vrednosti v registrih za naslov 00–0E–FF–07–94–1A.", [
           (None, "Vsako šestnajstiško števko zapišemo s štirimi biti."),
           ("!00000000, 00001110, 11111111, 00000111, 10010100, 00011010", ""),
       ]),
       P(1, "Peter je med naslovi svojega računalnika našel še en šestnajstiški zapis, ki ni naslov povezavne plasti. Za kateri naslov gre? Podajte primer.", [
           ("!Naslov IPv6, npr. F8E2:0000:2345:1BC2:1234:0000:34F1:12A0", "Osem štirimestnih šestnajstiških števil, ločenih z dvopičji."),
       ]),
       P(1, "Kje v dokumentu HTML so šestnajstiški zapisi in kaj pomenijo? Podajte primer.", [
           ("!Pri zapisu barv, npr. `<p style=\"color:#FF0000\">` za rdeče besedilo.", "Po dve števki za rdečo, zeleno in modro komponento."),
       ])]),

    N(["omrezja"],
      "Internetni model (TCP/IP) ima pet plasti. Na sliki so podani Aplikacijska plast (pravila za komuniciranje med aplikacijami prek omrežja) in Fizična plast (prenos signalov prek fizičnega medija); vmes so tri prazne vrstice s po dvema okvirjema (plast in opis).",
      [P(3, "Dopolnite manjkajoče dele z gradniki: A skrbi za prenos podatkov med neposredno povezanimi napravami; B omrežna plast; C varnostna plast; D ustvarja paketke in skrbi za iskanje poti do cilja; "
             "E vzpostavljanje povezave med procesi v različnih napravah; F povezavna plast; G transportna plast; H skrbi za šifriranje prenašanih paketkov.", [
           ("!Pod aplikacijsko: G – E (transportna plast)", ""),
           ("!Nato: B – D (omrežna plast)", ""),
           ("!Nad fizično: F – A (povezavna plast)", ""),
           (None, "C in H sta zavajajoča gradnika: varnostne plasti ta model nima."),
       ])]),

    N(["slika", "programiranje"],
      "Pri črno-beli sliki je piksel zapisan s stopnjo črnosti 0 ≤ b ≤ 255. Temnenje za c odstotkov: `min(255, round(b * (100+c)/100))`.",
      [P(None, "", slika=koda("def Potemni(b, c):\n    noviB = round(b * (100+c)/100)\n    return min(255, noviB)")),
       P(1, "Kakšna napaka bi se lahko zgodila, če bi izpustili funkcijo `min`?", [
           ("!Nova vrednost bi lahko bila večja od 255.", "Npr. 200 · 1,5 = 300, česar z 8 biti ne zapišemo."),
       ]),
       P(1, "Kakšna napaka pa bi se lahko zgodila, če bi izpustili funkcijo `round`?", [
           ("!Vrednost bi lahko bila necelo število.", ""),
       ]),
       P(1, "Skrajno levi piksel v vrstici želimo potemniti za cLevo, skrajno desnega za cDesno odstotkov, vmesne pa linearno sorazmerno. Dopolnite `PotemniVrstico(vrstica, cLevo, cDesno)`.", [
           ("@koda", "def PotemniVrstico(vrstica, cLevo, cDesno):\n    sirina = len(vrstica)\n    for i in range(sirina):\n        c = cLevo + i * (cDesno - cLevo) / max(sirina - 1, 1)\n        vrstica[i] = Potemni(vrstica[i], c)",
            "Pri i = 0 je c = cLevo, pri zadnjem pikslu (i = sirina − 1) pa c = cDesno."),
           (None, "Rešitev RIC deli s `sirina`, zato zadnji piksel ne doseže povsem cDesno; za točko je to dovolj."),
       ])]),

    N(["programiranje"],
      "Za srečelov obiskovalcev občinskih strani je Metka napisala funkcijo `nagrajevanje` in jo preizkusila s to kodo (vrstice so oštevilčene od 1 do 24):",
      [P(None, "", slika=koda(NAGRADA)),
       P(1, "Navedite številke vrstic, ki vsebujejo komentarje.", [
           ("!1, 4, 12, 17, 18 in 20", "Komentar se začne z #; v vrsticah 4 in 12 je za kodo."),
       ]),
       P(1, "Parameter a je vedno različen od b. Katere vrstice v funkciji se kljub temu lahko ne izvedejo in zakaj?", [
           ("!Vrstice 6–8 (zamenjava), kadar je a < b.", "Pogoj `a > b` tedaj ni izpolnjen."),
       ]),
       P(1, "V kateri vrstici se funkcija začne in v kateri konča?", [
           ("!Začne se v 4. in konča v 15. vrstici.", ""),
       ]),
       P(1, "Funkcija vsebuje eno zanko. V kateri vrstici se konča?", [
           ("!V 14. vrstici.", "To je zadnja zamaknjena vrstica telesa zanke."),
       ])]),

    N(["strojna_oprema"],
      "Nika izbira med računalnikoma, ki se razlikujeta le v zunanjem pomnilniku: prvi ima disk SSD 512 GB, drugi trdi disk 1 TB.",
      [P(1, "Napišite vsaj en razlog za računalnik z diskom SSD.", [
           ("!SSD je bistveno hitrejši (pa tudi tišji, lažji, odpornejši na udarce).", ""),
       ]),
       P(1, "Napišite vsaj en razlog za računalnik s trdim diskom.", [
           ("!Trdi disk ima večjo kapaciteto (pri enaki ceni).", ""),
       ]),
       P(2, "Navedite dve skupni lastnosti ključa USB, pomnilniške kartice in diska SSD. Utemeljite.", [
           ("!Vsi so pomnilne enote, ki podatke hranijo trajno.", ""),
           ("!Vsi uporabljajo polprevodniško (flash) tehnologijo brez gibljivih delov.", ""),
       ]),
       P(1, "V specifikaciji piše 8 MB predpomnilnika. Čemu služi predpomnilnik?", [
           ("!Hrani podatke, ki jih je CPE nedavno uporabljala, da do njih dostopa hitreje kot do glavnega pomnilnika.", ""),
       ])]),

    N(["algoritem"],
      "Na listku je Peter našel ta diagram poteka:",
      [P(None, "", slika=diagram([("zacetek",), ("ukaz", "i = 1"),
                                  ("pogoj", "i < 500", [("ce", "i % 3 == 0", [("ukaz", "i = i*4 - 10")], [("ukaz", "i = i*3")]), ("izhod", "i")],
                                   [("konec",)])], sirina=460)),
       P(3, "Zapišite zadnje tri vrednosti, ki se izpišejo.", [
           ("@slika", tabela(["i pred korakom", "i % 3", "nov i (izpis)"], [
               [1, 1, 3], [3, 0, 2], [2, 2, 6], [6, 0, 14], [14, 2, 42], [42, 0, 158], [158, 2, 474], [474, 0, 1886]])),
           ("!158, 474, 1886", "Po izpisu 1886 pogoj i < 500 ni več izpolnjen."),
       ]),
       P(1, "Ali diagram predstavlja algoritem? Utemeljite.", [
           ("!Da.", "Koraki so nedvoumni in postopek se konča v končnem številu korakov."),
       ]),
       P(1, "Kolikokrat se izvede zanka?", [("!8-krat", "Toliko je izpisanih vrednosti.")])]),
]

POLA2 = [
    N(["programiranje", "algoritem"],
      "Skokve vektor dolžine n vsebuje vsa cela števila od 1 do n, vsako natanko enkrat (npr. p = [2, 1, 3, 5, 4] za indekse 1 … 5). Pri igri Skok nazaj igralec izbere začetni indeks i in ga ponavljajoče popravlja na p[i], dokler se ne vrne na začetni indeks. "
      "Za i = 4: p[4] = 5, nato p[5] = 4 → nazaj po dveh skokih.",
      [P(3, "Zapišite funkcijo `SkokNazaj(p, i)`, ki vrne najmanjše število skokov do vrnitve na začetni indeks.", [
           ("@koda", "def SkokNazaj(p, i):\n    i0 = i\n    i = p[i-1]\n    korak = 1\n    while i != i0:\n        i = p[i-1]\n        korak = korak + 1\n    return korak",
            "Naloga šteje indekse od 1, Python pa od 0, zato uporabljamo p[i−1]."),
       ]),
       P(2, "Koliko je pri dolžini n največja vrednost, ki jo vrne funkcija? Utemeljite.", [
           ("!n", "Vsak indeks obiščemo največ enkrat, preden se vrnemo."),
           (None, "Primer: p = [2, 3, …, n, 1] in i = 1: 1 → 2 → … → n → 1, kar je n skokov."),
       ])]),

    N(["pisna", "zapis_podatkov"],
      "Za predstavitev podatkov uporabljamo različne načine kodiranja.",
      [P(2, "Koda male črke m v urejeni kodni tabeli slovenskih znakov je 88. Zapišite besedo češnja z desetiškimi kodami.", [
           (None, "Abeceda: a b c č d e f g h i j k l m n o p r s š t u v z ž; m je 14. črka, zato ima a kodo 88 − 13 = 75."),
           ("!78 80 94 89 85 75", "č = 75 + 3, e = 75 + 5, š = 75 + 19, n = 75 + 14, j = 75 + 10, a = 75"),
       ]),
       P(1, "Utemeljite, zakaj ste nalogo lahko rešili.", [
           ("!Ker je tabela urejena po abecedi, iz kode ene črke določimo kode vseh drugih.", ""),
       ]),
       P(1, "Ali bi zadostovali dve mesti, če bi s simboli ♠ ♥ ♣ ♦ kodirali male in velike črke slovenske abecede? Utemeljite.", [
           ("4 · 4 = 16 < 50", "Črk je 2 · 25 = 50."),
           ("!Ne.", ""),
       ]),
       P(1, "Kako dolge bi morale biti kode? Utemeljite.", [
           ("4^3 = 64 ≥ 50", ""),
           ("!3 mesta", ""),
       ])]),

    N(["splet"],
      "Peter je za učiteljico izdelal spletno stran z naslovom »Slavnostna otvoritev zeliščnega vrta srednje šole Butale«, izbrano fotografijo vrt.jpg in podnapisom »Izbrana fotografija«. Datoteka spletna_stran.html je v mapi splet, slika v podmapi splet\\slike.",
      [P(None, "", slika=koda("<html>\n<head>\n<title>Zeliščni vrt</title>\n</head>\n<body>\n<h1>Slavnostna otvoritev zeliščnega vrta srednje šole Butale</h1>\n<center>\n<img src=\"C:\\splet\\slike\\vrt.jpg\" alt=\"Fotografije ni.\">\n<br />Izbrana fotografija\n</center>\n</body>\n</html>")),
       P(1, "Mapo splet je prekopiral na ključ USB in stran v šoli odprl s ključa. Namesto slike se je izpisalo »Fotografije ni.«. Zakaj? Utemeljite.", [
           ("!Uporabil je absolutno pot (C:\\splet\\…), na šolskem računalniku pa je mapa na ključu, ne na C:.", ""),
       ]),
       P(1, "Popravite kodo, da se bo slika prikazala ne glede na to, kam kopiramo mapo splet.", [
           ("!`<img src=\"slike/vrt.jpg\" alt=\"Fotografije ni.\">`", "Relativna pot od mape, v kateri je stran."),
       ]),
       P(3, "Dodajte tabelo z dvema vrsticama in enim stolpcem: v prvi vrstici fotografija, v drugi podnapis.", [
           ("@koda", "<table>\n  <tr>\n    <td><center><img src=\"slike/vrt.jpg\" alt=\"Fotografije ni.\"></center></td>\n  </tr>\n  <tr>\n    <td><center>Izbrana fotografija</center></td>\n  </tr>\n</table>",
            "Tabela nadomesti element center pod naslovom h1."),
           ("!Tabela (table) z dvema vrsticama (tr), vsaka z eno celico (td).", ""),
       ])]),

    N(["zapis_podatkov", "strojna_oprema"],
      "Za hitro strojno branje podatkov uporabljamo različne kodne zapise.",
      [P(None, "", slika=opis("Kodni zapis A: kvadratni vzorec črnih in belih kvadratkov s tremi večjimi kvadrati v kotih. Kodni zapis B: niz navpičnih črt različnih debelin s številkami pod njimi.")),
       P(2, "Za katera kodna zapisa gre in s katero napravo ju preberemo?", [
           ("!A: koda QR; B: črtna koda", ""),
           ("!Naprava: čitalnik kod ali pametni telefon s kamero", ""),
       ]),
       P(3, "Približno koliko bitov informacije lahko največ shrani vsak zapis? Utemeljite.", [
           ("Črtna koda EAN: 13 števk; 10^{13} ≈ 2^{43}", "Uporabimo 10^3 ≈ 2^{10}."),
           ("!Črtna koda: približno 40 bitov", ""),
           ("!Koda QR: od nekaj sto do več tisoč bitov", "Že najmanjša koda QR hrani 34 števk (≈ 110 bitov), največje pa več tisoč znakov."),
       ]),
       P(2, "Podjetje Butalska sol bo za inventuro označilo vsa osnovna sredstva (stole, mize …). Kateri zapis naj uporabi? Utemeljite.", [
           ("!Črtno kodo.", "Osnovnih sredstev je veliko manj kot 10^{13}, zato zadošča; je preprosta in poceni."),
       ]),
       P(1, "Zakaj desni zapis za potrdilo PCT (covid-19) ni bil zadovoljiv in so uporabili levega?", [
           ("!Potrdilo vsebuje več podatkov, kot jih lahko shrani črtna koda.", "Ime, datume, digitalni podpis …"),
       ]),
       P(1, "S katerim zapisom je povezana kratica EAN?", [("!S črtno kodo (B).", "")])]),

    N(["baze"],
      "Šola bo za izdajo dvojnikov spričeval postavila informacijski sistem. Pomagajte definirati podatkovno bazo (diagram rišite sproti).",
      [P(2, "Entiteta Dijak: na spričevalo izpišemo ime, priimek, rojstni datum, datum vpisa in datum zaključka šolanja. Definirajte atribute, označite primarni ključ in ga utemeljite.", [
           ("!Atributi: id_dijaka, ime, priimek, rojstni_datum, datum_vpisa, datum_zakljucka", ""),
           ("!Primarni ključ: id_dijaka", "Edini zagotovo enoličen podatek; ime in priimek se lahko ponovita."),
       ]),
       P(3, "Definirajte entitete in atribute za ime predmeta, razred, v katerem ga obiskujejo, ter ime in priimek profesorja, ki ga je predaval v posameznem šolskem letu. Utemeljite atribute.", [
           ("!PREDMET: id_predmeta (ključ), ime_predmeta, razred", "Ime in razred sta iz besedila, id zagotavlja enoličnost."),
           ("!IZVEDBA_PREDMETA: id_izvedbe (ključ), id_predmeta (tuji ključ), ime_profesorja, priimek_profesorja, solsko_leto", "Isti predmet se izvaja vsako leto, lahko z drugim profesorjem, zato izvedbe ločimo od predmeta."),
       ]),
       P(3, "Definirajte entiteto, ki omogoča sestaviti spričevalo (predmeti, ki jih je dijak obiskoval, in ocene). Zapišite in utemeljite atribute.", [
           ("!OCENA: id_ocene (ključ), id_dijaka (tuji ključ), id_izvedbe (tuji ključ), ocena", "Tuja ključa povesta, čigava je ocena in pri kateri izvedbi predmeta je bila dobljena."),
       ]),
       P(2, "Narišite relacijsko-entitetni diagram in označite števnosti.", [
           ("@slika", entitete(
               ("DIJAK", ["#id_dijaka", "ime", "priimek", "rojstni_datum", "datum_vpisa", "datum_zakljucka"]),
               ("PREDMET", ["#id_predmeta", "ime_predmeta", "razred"]),
               ("IZVEDBA_PREDMETA", ["#id_izvedbe", "→id_predmeta", "ime_profesorja", "priimek_profesorja", "solsko_leto"]),
               ("OCENA", ["#id_ocene", "→id_dijaka", "→id_izvedbe", "ocena"]),
               razmerja=["PREDMET 1 : N IZVEDBA_PREDMETA", "DIJAK 1 : N OCENA", "IZVEDBA_PREDMETA 1 : N OCENA"])),
           ("!PREDMET 1 : N IZVEDBA_PREDMETA, DIJAK 1 : N OCENA, IZVEDBA_PREDMETA 1 : N OCENA", ""),
       ])]),

    N(["programiranje"],
      "Pekova blagajna izpisuje račune v angleščini (»5 croissants«, »4 buns«, »2 loafs of bread«, »1 doughnut«, »3 pretzels«), pek pa jih želi v slovenščini (»5 rogljičkov«, »4 žemlje«, »2 štruci kruha«, »1 krof«, »3 preste«).",
      [P(1, "Tabela opisi vsebuje npr. `['rogljiček', 'rogljička', 'rogljički', 'rogljičkov']` oziroma `['žemlja', 'žemlji', 'žemlje', 'žemelj']`. Kakšno vlogo ima?", [
           ("!Vsebuje vse slovnične oblike imena izdelka glede na število: ednino, dvojino, obliko za 3 in 4 ter množino.", ""),
       ]),
       P(4, "Programska oprema je odprtokodna. Peter je našel spodnjo funkcijo. Napišite funkcijo `izpisiIzdelek(stevilo, opisi)`, ki vrača nize v slovenščini.", [
           ("@koda", "def izpisiIzdelek(stevilo, opisi):\n    ostanek = stevilo % 100\n    if ostanek == 1:\n        oblika = opisi[0]\n    elif ostanek == 2:\n        oblika = opisi[1]\n    elif ostanek == 3 or ostanek == 4:\n        oblika = opisi[2]\n    else:\n        oblika = opisi[3]\n    return str(stevilo) + ' ' + oblika",
            "Slovenščina ima štiri oblike; odločajo zadnji dve števki (101 rogljiček, 102 rogljička …)."),
           (None, "Število pred stikanjem pretvorimo v niz s `str`, sicer Python javi napako (v izvirni funkciji in rešitvah RIC tega ni)."),
       ], slika=koda("def printItem(number, labels):\n    if number % 100 == 1:\n        row = number + ' ' + labels[0]\n    else:\n        row = number + ' ' + labels[1]\n    return row")),
       P(3, "Dopolnite `printItemSiEn(language, number, labels, opisi)`, ki izpiše izdelek v slovenščini (language = 0) ali angleščini (language = 1). Uporabite `printItem` in `izpisiIzdelek`.", [
           ("@koda", "def printItemSiEn(language, number, labels, opisi):\n    if language == 0:\n        return izpisiIzdelek(number, opisi)\n    else:\n        return printItem(number, labels)", ""),
       ]),
       P(2, "Dopolnite funkcijo tako, da v argumentu price dobi ceno enega izdelka in poleg izdelka izpiše skupno ceno (npr. »5 rogljičkov – 5,00 €«).", [
           ("@koda", "def printItemSiEn(language, number, labels, opisi, price):\n    if language == 0:\n        row = izpisiIzdelek(number, opisi)\n    else:\n        row = printItem(number, labels)\n    return row + ' – ' + format(number * price, '.2f') + ' €'",
            "Skupna cena je število izdelkov krat cena enega, zaokrožena na dve decimalki."),
           (None, "V zgledu iz pole je pri prestah v angleščini 1,50 €, v slovenščini pa 1,00 €; gre za tipkarsko napako, cena mora biti v obeh jezikih enaka."),
       ])]),
]
