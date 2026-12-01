LETO, ROK, DATUM = 2022, "jesenski", "sobota, 27. avgust 2022"
RIC = {
    1: "https://www.ric.si/mma/M222-451-1-1.pdf/2023040312531653/?m=1680519196",
    2: "https://www.ric.si/mma/M222-451-1-2.pdf/2023040312532214/?m=1680519202",
    "ocenjevanje": "https://www.ric.si/mma/M222-451-1-3.pdf/2023040312531656/?m=1680519196",
}

OCENE = preglednica([
    ["**Ime**", "**Priimek**", "**Spol**", "**Odstotki**", "**Ocene**"],
    ["Suzana", "Ban", "ž", "68,60", 3], ["Iris", "Hrastnik", "ž", "80,50", 4], ["Timotej", "Kolarič", "m", "31,60", 1],
    ["Vid", "Kores", "m", "93,20", 5], ["Martin", "Kositer", "m", "84,20", 4], ["Lara", "Martan", "ž", "84,20", 4],
    ["Melisa", "Meznar", "ž", "44,70", 2], ["Mihajel", "Novak", "m", "81,60", 4], ["Alja", "Ploj", "ž", "90,40", 5],
    ["Eva", "Šubej", "ž", "76,30", 4], ["", "", "", "", ""], ["", "", "", "", ""],
    ["Povprečna ocena deklet", "", "", "", "3,6"], ["Povprečna ocena fantov", "", "", "", "3,5"],
])

CESTE = tabela(["Od", "Do", "Razdalja"], [
    ["A", "B", 3], ["A", "C", 7], ["A", "H", 25], ["B", "C", 4], ["B", "E", 2], ["C", "D", 9],
    ["C", "G", 1], ["D", "G", 3], ["E", "D", 2], ["E", "F", 1], ["F", "G", 1], ["G", "H", 5]])

MODEL = R(
    "<p><strong>Drevo kriterijev</strong></p>"
    "<ul><li><strong>Izbira avtošole</strong>: pripomoček pri izbiri avtošole<ul>"
    "<li><strong>Objektivne vrednosti</strong> (dejstva)<ul><li>Uspešnost: kolikšen odstotek kandidatov opravi izpit v prvo</li>"
    "<li>Avtomobili za vožnjo: kateri avtomobil ima šola za praktični del</li><li>Vključenost tečaja CPP: ali avtošola nudi tečaj CPP</li></ul></li>"
    "<li><strong>Cena</strong> (glede na druge avtošole)<ul><li>Ure vožnje</li><li>Tečaj CPP</li><li>Evidenčni karton izpita</li></ul></li>"
    "<li><strong>Splošno mnenje</strong> (drugih ljudi)<ul><li>Mnenje o avtošoli</li><li>Mnenje o inštruktorjih</li></ul></li>"
    "</ul></li></ul>"
    "<p><strong>Odločitvena pravila</strong> (* pomeni katerakoli vrednost)</p>")
PRAVILA = [
    tabela(["", "Objektivne vrednosti (23 %)", "Cena (54 %)", "Splošno mnenje (23 %)", "Izbira avtošole"], [
        [1, "slabo", "*", "*", "ne izberi"], [2, "*", "neugodno", "*", "ne izberi"], [3, "*", "*", "slabo", "ne izberi"],
        [4, "srednje", "ugodno", "srednje", "primerna izbira"], [5, "srednje", "ugodno", "dobro", "dobra izbira"],
        [6, "dobro", "ugodno", "srednje", "dobra izbira"], [7, "dobro", "ugodno", "dobro", "izberi"]]),
    tabela(["", "Uspešnost (50 %)", "Avtomobili za vožnjo (25 %)", "Vključenost tečaja CPP (25 %)", "Objektivne vrednosti"], [
        [1, "pod 90 %", "*", "*", "slabo"], [2, "*", "slabe", "ni vključen", "slabo"], [3, "dobra", "slabe", "je vključen", "srednje"],
        [4, "dobra", "dobre", "ni vključen", "srednje"], [5, "dobra", "dobre", "je vključen", "dobro"]]),
    tabela(["", "Ure vožnje (60 %)", "Tečaj CPP (20 %)", "Evidenčni karton izpita (20 %)", "Cena"], [
        [1, "drago", "*", "*", "neugodno"], [2, "*", "drago", "drago", "neugodno"],
        [3, "primerna cena", "*", "primerno", "ugodno"], [4, "primerna cena", "primerna cena", "*", "ugodno"]]),
    tabela(["", "Mnenje o avtošoli (25 %)", "Mnenje o inštruktorjih (75 %)", "Splošno mnenje"], [
        [1, "*", "slabe", "slabo"], [2, "slabo", "dobre", "srednje"], [3, "dobro", "dobre", "dobro"]]),
]

HTML_PRAZNO = """<html>
<head>
<__1__>MOJA SPLETNA STRAN<__2__>
<meta charset="UTF-8">
<link rel="stylesheet" href="slog1_p.css">
</head>
<body>
<table>
<tr>
<td colspan=__3__ class="naslov">
<a href="index.html"><img class="domov" src="domov.png"></a>
<h3 class="naslov">Gimnazija Butale<__4__>
<__5__>
</tr>
<tr>
<td class="meni">
<ul>
<li><a href="o_meni.html">O meni</a></li>
<li><a href="prijatelj.html">Moji prijatelji</a></li>
<li><a href="sola.html">Šola</a></li>
<li><a href="idol.html">Moj Idol</a></li>
<li><a href="hobi.html">Hobiji</a></li>
<li><a href="kraj.html">Kraj</a></li>
<li><a href="viri.html">Viri</a></li>
<__6__>
</td>
<td class="glavna">
<h1>Moja spletna stran</h1>
<br><br><br>
<a href="__7__:metka.hitra@gmail.com">
<div><img class="ikona" src="posta.png"></div>
</a>
<p>Avtor: Metka Hitra, 2. a </p>
</td>
<__8__>
</table>
</body>
</html>"""

POLA1 = [
    N(["baze"],
      "Kateri so osnovni elementi entitetno-relacijskega modela?",
      [P(1, "", [
           (None, "Podatek in ključ nista osnovna elementa modela E-R, zato odpadejo A, B, C in E."),
           ("!D", "Entiteta, relacija (razmerje) in atribut."),
       ], slika=izbire("Tabela, zapis in podatek.", "Tabela, zapis in ključ.", "Ključ, polje in relacija.", "Entiteta, relacija in atribut.", "Entiteta, ključ in atribut."))]),

    N(["splet", "slika"],
      "Metka Hitra je v spletno stran vključila sliko snežaka »snezak.png« velikosti 1416 × 672 slikovnih pik z `<img src=\"snezak.png\">`. Ker je bila prevelika in ker je snežak na sliki kvadraten, je kodo popravila v "
      "`<img src=\"snezak.png\" width=\"500\" height=\"500\">`. Tudi tokrat ni bila zadovoljna, saj se ji je snežak zdel presuh. Zakaj? Utemeljite.",
      [P(1, "", [
           (None, "Razmerje stranic slike je 1416 : 672 ≈ 2,1 : 1, zaslonsko pa 1 : 1."),
           ("!Slika (celotna datoteka) je pravokotna, ne kvadratna; z enako širino in višino jo stisnemo v širino, zato je snežak ožji.", "Atributa width in height določata mere vključene slike, ne snežaka na njej."),
       ])]),

    N(["zapis_podatkov"],
      "Pretvorite dvojiško število v šestnajstiško: `10100011110000010011111100001111000011010110010010000110111`",
      [P(1, "", [
           (None, "Od desne proti levi vzamemo po štiri bite; vsaka četverica je ena šestnajstiška števka."),
           (None, "101 0001 1110 0000 1001 1111 1000 0111 1000 0110 1011 0010 0100 0011 0111"),
           ("!51E09F8786B2437_{16}", ""),
       ])]),

    N(["slika"],
      "Butalci bodo pred Butalami postavili jumbo plakat velikosti 3 × 4 m z napisom in sliko žugajočega prsta. Na voljo imajo Inkscape (vektorske slike) in GIMP (točkovne slike). Sliko bodo morali povečati. Katerega naj uporabijo, da bo slika čim bolj kakovostna? Utemeljite.",
      [P(1, "", [
           ("!Inkscape", "Vektorska slika je zapisana z matematičnimi opisi objektov, zato jo lahko poljubno povečamo brez izgube kakovosti (ni vidnih pik)."),
       ])]),

    N(["slika", "strojna_oprema"],
      "Butalski župan je kupil nov projektor in platno. Peter Zmeda je predvajal povsem belo prosojnico, nekaj časa gledal sliko na platnu in rekel: »Modra barva v projektorju vam je crknila.« Zakaj je tako sklepal? Utemeljite.",
      [P(1, "", [
           ("!Na platnu se je namesto bele pokazala rumena barva.", "Bela je v RGB (255, 255, 255), rumena pa (255, 255, 0): manjka modra komponenta."),
       ])]),

    N(["temeljni_pojmi"],
      "V vsakdanjih pogovorih pogosto netočno uporabljamo pojme, ki imajo v informatiki točno določen pomen.",
      [P(1, "Obkrožite pravilne trditve.", [
           ("!A in E", ""),
           (None, "B ne: iz podatkov zgradimo informacijo. C ne: najmanjša enota je 1 bit. D ne: količino informacije izračunamo iz verjetnosti. F ne: entiteta ima atribute, ne obratno."),
       ], slika=izbire("Informacija je prirastek znanja nekega posameznika.", "Besedi podatek in informacija sta v informatiki sopomenki.",
                        "Najmanjša enota za merjenje količine informacije je 1 zlog (angl. byte).", "Količine informacije ne moremo izračunati.",
                        "Da si iz podatkov ustvarimo informacijo, potrebujemo predznanje.", "Vsak atribut ima lahko več lastnosti, imenovanih entitete.")),
       P(1, "Navedite primer uporabe enote za merjenje količine informacije.", [
           ("!Velikost pomnilnika ali datoteke (npr. 8 GB) ali hitrost prenosa (Mbit/s).", ""),
       ])]),

    N(["temeljni_pojmi"],
      "V butalski šoli so se učenci urili o količini informacije.",
      [P(1, "Največ koliko različnih (enako verjetnih) izidov mora imeti dogodek, da dobimo 6 bitov informacije, ko izvemo za enega od izidov? Računsko utemeljite.", [
           ("2^6 = 64", ""),
           ("!64 izidov", ""),
       ]),
       P(1, "Kolikšna je količina informacije, če ima dogodek šest možnih izidov? Računsko utemeljite.", [
           ("!I = log_{2} 6 ≈ 2,58 bita", ""),
       ])]),

    N(["slika"],
      "Peter je fotografijo z izleta obdelal tako, da je del prosojen. Objaviti jo želi na spletu in se odloča med formati PNG, JPG in GIF.",
      [P(2, "Kateri format je najprimernejši? Utemeljite.", [
           ("!PNG", "Podpira prosojnost in milijone barv ter sliko stisne brez izgub. JPG prosojnosti ne podpira, GIF pa ima le 256 barv, kar je za fotografijo premalo."),
       ])]),

    N(["odlocanje"],
      "Ekspertni sistemi so sestavljeni iz treh glavnih delov.",
      [P(1, "Izberite odgovor, ki navaja glavne dele ekspertnega sistema.", [
           ("!B", "Baza znanja, uporabniški vmesnik in mehanizem sklepanja."),
       ], slika=izbire("Baza sklepanja, uporabniški vmesnik in mehanizmi znanja.", "Baza znanja, uporabniški vmesnik in mehanizmi sklepanja.",
                        "Baza znanja, ekspertni vmesnik in mehanizmi sklepanja.", "Baza sklepanja, ekspertni vmesnik in mehanizmi sklepanja.")),
       P(1, "Podajte primer ekspertnega sistema in opišite funkcijo enega od njegovih glavnih delov.", [
           ("!Sistem za določanje bolezni srca iz EKG: baza znanja hrani značilne odčitke in vzroke odstopanj.", "Mehanizem sklepanja na podlagi pravil določi najverjetnejšo bolezen; uporabniški vmesnik zajame meritve in prikaže rezultat."),
       ])]),

    N(["programiranje", "algoritem"],
      "Butalci igrajo Trakoskok. Na trak napišejo n števil (npr. n = 6: 72, 54, 39, 2, 18, 12 na indeksih 1 … 6), nato začetek in konec traku sešijejo, tako da je trak neskončen. "
      "Igralec izbere 1 ≤ k ≤ n (npr. k = 4), začne na indeksu k, nato večkrat preskoči k − 1 polj, dokler ne pride spet na polje k. Rezultat je število skokov; za k = 4 so skoki 4 → 2 → 6 → 4, torej 3.",
      [P(3, "Napišite funkcijo, ki sprejme n in k ter vrne število skokov.", [
           ("@koda", "def Trakoskok(n, k):\n    indx = k\n    stev = 0\n    while True:\n        indx = (indx + k - 1) % n + 1\n        stev = stev + 1\n        if indx == k:\n            break\n    return stev",
            "Skok za k polj naprej na traku z indeksi 1 … n: ostanek `% n` poskrbi za sešitje, `+ 1` pa za indekse od 1 naprej."),
           (None, "Preverimo: (4 + 3) % 6 + 1 = 2, (2 + 3) % 6 + 1 = 6, (6 + 3) % 6 + 1 = 4 → 3 skoki."),
       ])]),

    N(["omrezja", "zapis_podatkov"],
      "Butale bodo za prenos podatkov na omrežni plasti uvedle lastni protokol BKP. Naslov BKP ima 45 bitov in je zapisan z osmiškimi števkami, združenimi po tri in ločenimi s podčrtajem. "
      "Primer: 011 101 100 011 010 110 011 100 111 110 001 011 101 110 100 → 354_326_347_613_564.",
      [P(1, "Koliko naprav lahko priključimo v omrežje BKP? Utemeljite.", [
           ("!2^{45} naprav", "Toliko je različnih 45-bitnih naslovov (če ne rezerviramo posebnih naslovov, npr. za razpošiljanje)."),
       ]),
       P(1, "Pekova naprava naj bi imela naslov BKP 13_584_1_73_452. Ali je naslov pravilen? Utemeljite.", [
           ("!Ne.", "Vsebuje števko 8, ki je v osmiškem sistemu ni."),
       ]),
       P(1, "Pekova spletna stran je na strežniku z naslovom 123_456_7_654_321 v datoteki index.html v korenskem imeniku. Napišite URL.", [
           ("!http://123_456_7_654_321/index.html", ""),
       ])]),

    N(["algoritem"],
      "Neža je na plakatu opazila diagram poteka neznanega algoritma.",
      [P(None, "", slika=diagram([("zacetek",), ("vhod", "N"), ("ukaz", "F = 1"),
                                  ("pogoj", "N > 0", [("ukaz", "F = F * N"), ("ukaz", "N = N - 1")], [("izhod", "F"), ("konec",)])])),
       P(2, "Kakšne rezultate vrne algoritem za N = 1, 5, 7 in −2?", [
           (None, "Zanka zmnoži N · (N − 1) · … · 1."),
           ("@slika", tabela(["N", "F"], [[1, 1], [5, 120], [7, 5040], [-2, 1]])),
           ("!1, 120, 5040, 1", "Pri N = −2 se zanka ne izvede, zato ostane F = 1."),
       ]),
       P(1, "Kaj v splošnem predstavlja F glede na vpisani N > 0?", [
           ("!F = N! (fakulteta števila N)", ""),
       ])]),

    N(["preglednice"],
      "Učiteljica Ančka je v preglednico vpisala odstotke, ki so jih dijaki dosegli pri pisnem ocenjevanju. V stolpcu E naj se izpišejo ocene; Mojca je v E2 vpisala formulo, ki iz D2 določi oceno.",
      [P(None, "", slika=OCENE),
       P(2, "Od formule je ostalo le `=IF(D2 > 85; 5; IF (D2 > 70; 4;`. Dokončajte jo: za dobro (3) je potrebno več kot 55 %, za zadostno (2) vsaj 40 %. Formula mora delovati tudi po kopiranju navzdol.", [
           ("!=IF(D2 > 85; 5; IF(D2 > 70; 4; IF(D2 > 55; 3; IF(D2 >= 40; 2; 1))))", "Relativni sklic D2 se ob kopiranju navzdol spremeni v D3, D4 …; za 2 je meja »vsaj« (>=), za 3 pa »več kot« (>)."),
       ]),
       P(2, "Zapišite formuli za povprečno oceno deklet in fantov s funkcijo `AVERAGEIF(obseg; pogoji; [obseg_za_povprečje])`.", [
           ("!=AVERAGEIF(C2:C11; \"ž\"; E2:E11)", "Povprečje ocen v E2:E11 za vrstice, kjer je v C »ž« (3,6)."),
           ("!=AVERAGEIF(C2:C11; \"m\"; E2:E11)", "Enako za fante (3,5)."),
       ])]),

    N(["programiranje"],
      "Peter Zmeda je napisal program, ki je ob zagonu javil napako:",
      [P(None, "", slika=koda("a = [10, 8, 13, 10, 7, 10, 2, 5, 8, 14]\nn = len(a)\nfor x in range(n):\n    if (a[x] > n):\n        a[x] = a[x+1]*2\nprint(a)")),
       P(1, "Ali gre za sintaktično ali semantično napako? Utemeljite.", [
           ("!Semantična (pomenska) napaka.", "Program je slovnično pravilen, napaka nastane med izvajanjem: pri x = 9 je a[9] = 14 > 10, zato program bere a[10], ki ne obstaja."),
       ]),
       P(1, "Ali bi se dalo napaki izogniti s spremembo vrednosti elementov v tabeli? Utemeljite.", [
           ("!Da: zadnji element mora biti največ n (npr. 1).", "Tedaj pogoj pri zadnjem indeksu ni izpolnjen in program ne seže čez rob tabele."),
       ]),
       P(2, "Tabelo spremenimo v `a = [99, 70, 54, 97, 76, 3, 79, 17, 22, 44, 97, 96, 14, 17, 40, 66, 58, ?]`. Najmanj koliko mora biti vrednost namesto vprašaja, da pride do enake napake?", [
           (None, "Tabela ima 18 elementov, n = 18. Napaka nastane, če velja a[n−1] > n."),
           ("!19", ""),
       ]),
       P(1, "Kaj izpiše spremenjeni program?", [
           (None, "Pogoj je izpolnjen pri indeksih 1, 3, 5 in 9; tam vpišemo dvakratnik naslednjega elementa (pri 9 zaradi `% n` prvega)."),
           ("![8, 26, 13, 14, 7, 4, 2, 5, 8, 16]", ""),
       ], slika=koda("tabela = [8, 10, 13, 10, 7, 10, 2, 5, 8, 10]\nn = len(tabela)\nfor x in range(n):\n    if (tabela[x] == n):\n        tabela[x] = tabela[(x+1) % n]*2\nprint(tabela)"))]),

    N(["video", "programiranje"],
      "Video je zaporedje vsaj 24 okvirjev na sekundo. i-okvir (intra-coded picture) vsebuje celotno (stisnjeno) sliko. p-okvir (predicted picture) pove le, kako iz prejšnjega okvirja naredimo naslednjega: vsaka točka ima poleg RGB še prosojnost. "
      "Naslednji okvir dobimo tako, da p-okvir »naložimo« na prejšnji i-okvir; prosojne točke pustijo prejšnjo vrednost, neprosojne jo nadomestijo. Za poenostavitev je slika enorazsežna, točka pa je povsem prosojna (0) ali neprosojna (1).",
      [P(None, "", slika=opis("Trije okvirji: i-okvir A in i-okvir B s temno sivim ozadjem in nekaj krogci; p-okvir C je bel (povsem prosojen) in ima le dva krogca (temno sivega in črnega), ki ju je treba dodati okvirju A, da dobimo B.")),
       P(1, "i-okvir U je `ff9933 b266ff ff9933 ff9933 b266ff ff9933 b266ff ff9933`, p-okvir V pa `ff9933 ff9933 b266ff ff9933 66cc00 b266ff ff9933 ff9933` s prosojnostmi `0 1 1 0 0 1 1 0`. Zapišite okvir, ki ga dobimo, ko na U naložimo V.", [
           (None, "Kjer je prosojnost 1 (indeksi 1, 2, 5, 6), vzamemo točko iz V, sicer ostane točka iz U."),
           ("!ff9933 ff9933 b266ff ff9933 b266ff b266ff ff9933 ff9933", ""),
       ]),
       P(2, "Napišite funkcijo `Nalozi(u, v, v_prosoj)`, ki naloži p-okvir na i-okvir in vrne nov i-okvir.", [
           ("@koda", "def Nalozi(u, v, v_prosoj):\n    for i in range(len(u)):\n        if v_prosoj[i] == 1:\n            u[i] = v[i]\n    return u",
            "Zanka mora teči po indeksih (v rešitvah RIC piše `for i in u`, kar bi teklo po vrednostih)."),
       ]),
       P(2, "Napišite funkcijo `Najdaljsi(u)`, ki vrne dolžino najdaljšega zaporedja enakih zaporednih vrednosti (za U je to 2).", [
           ("@koda", "def Najdaljsi(u):\n    najdalj = 1\n    dolz = 1\n    for i in range(1, len(u)):\n        if u[i] == u[i-1]:\n            dolz = dolz + 1\n        else:\n            dolz = 1\n        if dolz > najdalj:\n            najdalj = dolz\n    return najdalj",
            "Najdaljše zaporedje posodabljamo v vsakem koraku, zato pravilno upoštevamo tudi zaporedje na koncu tabele (pri rešitvi RIC se zadnje zaporedje ne preveri)."),
       ])]),
]

POLA2 = [
    N(["algoritem"],
      "V Butalah je osem krajev A … H, povezanih z enosmernimi cestami. Številka pri cesti je razdalja. Pot je zaporedje krajev, skozi katere gremo.",
      [P(None, "", slika=opis("Zemljevid: kraji A … H so povezani z enosmernimi cestami (puščicami), kot kaže tabela.")),
       P(None, "", slika=CESTE),
       P(1, "Metka Hitra iz kraja A rada vidi Petra Zmedo iz kraja H. Navedite vsaj šest poti od A do H.", [
           (None, "Iz A gremo v B, C ali neposredno v H; v H pridemo le iz G (ali neposredno iz A)."),
           ("!ABCGH (13), ABCDGH (24), ABEDGH (15), ABEFGH (12), ACDGH (24), ACGH (13), AH (25)", "To je vseh sedem poti."),
       ]),
       P(1, "Katera od vaših poti je najkrajša?", [
           ("!ABEFGH, dolžine 3 + 2 + 1 + 1 + 5 = 12", ""),
       ]),
       P(1, "Katera od vaših poti je najdaljša?", [
           ("!AH, dolžine 25", ""),
       ]),
       P(2, "V kraju E so postavili cestno zaporo. Ali se zato vaša najkrajša pot spremeni? Utemeljite.", [
           ("!Da, ker najkrajša pot vodi skozi E.", ""),
           ("!Nova najkrajša pot je ACGH (ali ABCGH), dolžine 13.", ""),
       ])]),

    N(["slika"],
      "Pri sliki na zaslonu je vir svetlobe zaslon, pri sliki na papirju pa zunanji vir (luč, sonce). Najpogostejša barvna modela RGB in CMYK se razlikujeta v načinu mešanja barv.",
      [P(1, "RGB je model za optično mešanje barv. Kaj je vir svetlobe? Določite komponente za slikovno piko zelene barve.", [
           ("!Vir svetlobe je zaslon sam; zelena: R = 0, G = 255, B = 0.", ""),
       ]),
       P(1, "CMYK je model za snovno mešanje barv. Kaj je vir svetlobe? Določite komponente za rumeno slikovno piko.", [
           ("!Vir je zunanji (svetloba se odbije od papirja); rumena: C = 0, M = 0, Y = 100 % (255), K = 0.", ""),
       ]),
       P(1, "Peter si je zamislil model SBrBm, kjer je svetilnost S = round(0,2 R + 0,5 G + 0,3 B); vsaka komponenta RGB ima 8 bitov. Kolikšna je S za črno piko? Utemeljite.", [
           ("!S = 0", "Črna je (0, 0, 0), zato je vsota 0."),
       ]),
       P(1, "Kolikšna je S za belo piko? Utemeljite.", [
           ("0,2 · 255 + 0,5 · 255 + 0,3 · 255 = 1 · 255", ""),
           ("!S = 255", "Koeficienti se seštejejo v 1, zato je formula normirana."),
       ]),
       P(1, "Svetilnost 128 lahko dosežemo z različnimi kombinacijami komponent. Napišite vsaj dve.", [
           ("!(128, 128, 128) in (0, 255, 0)", "0,5 · 255 = 127,5, kar se zaokroži na 128. Ustrezna je tudi (255, 0, 255): 51 + 76,5 = 127,5."),
       ])]),

    N(["programiranje", "zapis_podatkov"],
      "Butalci bi števila množili le s funkcijami: `Premakni(x, j)` premakne dvojiški zapis x za j mest v levo (j > 0) oziroma desno (j < 0), npr. Premakni(26, 2) = 104 in Premakni(26, −2) = 6; "
      "`Sestej(x, y)` vrne vsoto; `Liho(x)` vrne True, če je x liho.",
      [P(1, "Kakšen je rezultat klicev Premakni(42, 2), Premakni(42, 3) in Premakni(42, −2)?", [
           (None, "42 = 101010_{2}"),
           ("!168, 336, 10", "Premik za 1 mesto levo podvoji število, desno pa ga celoštevilsko razpolovi."),
       ]),
       P(1, "Kakšna je vrednost u v enačbi Premakni(a, j) = a · u za j > 0?", [
           ("!u = 2^j", ""),
       ]),
       P(1, "Zapišite funkcijo `Zmnozi1(x, a, b)`, ki vrne x · (2^a + 2^b) brez operatorjev + in *.", [
           ("@koda", "def Zmnozi1(x, a, b):\n    return Sestej(Premakni(x, a), Premakni(x, b))", "x · 2^a + x · 2^b"),
       ]),
       P(2, "Napišite funkcijo `Zmnozi(x, y)`, ki vrne zmnožek brez operatorjev + in *.", [
           ("@koda", "def Zmnozi(x, y):\n    rez = 0\n    while y > 0:\n        if Liho(y):\n            rez = Sestej(rez, x)\n        x = Premakni(x, 1)\n        y = Premakni(y, -1)\n    return rez",
            "y razstavimo na potence števila 2: za vsako enico v dvojiškem zapisu y prištejemo ustrezno podvojeni x."),
           (None, "Primer 26 · 17: 17 = 10001_{2}, zato je rezultat 26 + 26 · 16 = 442."),
       ])]),

    N(["splet"],
      "Dijaki gimnazije Butale izdelujejo spletno predstavitev iz več strani. Metka Hitra še ni vešča izdelave strani, zato ji pomagajte.",
      [P(None, "", slika=opis("Stran ima tabelo z dvema vrsticama: v prvi je čez oba stolpca pas z ikono hiške (povezava domov) in naslovom »Gimnazija Butale«; v drugi je levo siv meni (O meni, Moji prijatelji, Šola, Moj Idol, Hobiji, Kraj, Viri), desno pa naslov »Moja spletna stran«, ikona pisma in »Avtor: Metka Hitra, 2. a«.")),
       P(7, "Dopolnite kodo, da bo brskalnik prikazal stran kot na sliki (COLSPAN = n: celica se razteza čez n stolpcev; ROWSPAN = n: čez n vrstic).", [
           ("@koda", HTML_PRAZNO, "Prazna mesta so oštevilčena."),
           ("!1 title, 2 /title", "Naslov strani v zavihku."),
           ("!3 2", "Celica v prvi vrstici se razteza čez oba stolpca."),
           ("!4 /h3, 5 /td", "Zapremo naslov in celico."),
           ("!6 /ul", "Zapremo seznam menija."),
           ("!7 mailto", "Povezava, ki odpre pisanje e-pošte."),
           ("!8 /tr", "Zapremo drugo vrstico."),
       ]),
       P(1, "Stran je v datoteki index.html v mapi splet. V kateri mapi je slog1_p.css?", [
           ("!V isti mapi (splet).", "Relativna pot brez mape pomeni isto mapo kot stran."),
       ]),
       P(1, "Metka je imeniško strukturo spremenila: v mapi splet sta mapi vsebina (index.html, slog1_p.css) in slike (domov.png). Ali mora popraviti kodo v index.html? Utemeljite.", [
           ("!Da: pot do slike mora biti `../slike/domov.png`.", "Datoteka CSS je še vedno ob strani, slika pa je zdaj v sosednji mapi (enako bi veljalo za posta.png, če bi jo premaknila)."),
       ])]),

    N(["odlocanje"],
      "Peter Zmeda je izdelal odločitveni model za izbiro avtošole. Cilj: avtošola nudi tečaj cestnoprometnih predpisov (CPP), ima visoko uspešnost tečajnikov, je cenovno ugodna in ima splošno dobro mnenje. Za izločitveni kriterij je izbral uspešnost kandidatov na izpitu.",
      [P(None, "", slika=MODEL),
       *[P(None, "", slika=t) for t in PRAVILA],
       P(3, "Ali model izpolnjuje Petrove cilje? Za vsakega zapišite odgovor in ga utemeljite s podatki iz modela.", [
           ("!Tečaj CPP: da, kriterij Vključenost tečaja CPP.", ""),
           ("!Uspešnost: da, kriterij Uspešnost.", ""),
           ("!Cena: da, kriteriji Ure vožnje, Tečaj CPP in Evidenčni karton (združeni v Ceno).", ""),
           ("!Splošno mnenje: da, kriterij Splošno mnenje (mnenje o avtošoli in inštruktorjih).", ""),
       ]),
       P(2, "Ali model upošteva, da je uspešnost izločitveni kriterij? Utemeljite s podatki.", [
           ("!Da.", "V 1. pravilu druge tabele je pri uspešnosti pod 90 % ne glede na ostalo Objektivne vrednosti = slabo; v 1. pravilu prve tabele pa slabe objektivne vrednosti pomenijo »ne izberi«."),
       ]),
       P(2, "Ali model vsebuje še kakšen izločitveni kriterij? Pojasnite s podatki.", [
           ("!Da: Ure vožnje in Mnenje o inštruktorjih.", "Ure vožnje = drago → Cena = neugodno (tretja tabela) → ne izberi. Mnenje o inštruktorjih = slabe → Splošno mnenje = slabo (četrta tabela) → ne izberi."),
       ]),
       P(2, "Kaj bi morali storiti, da bi bila izločitvena tudi vključenost tečaja CPP? Spremembe označite na podatkih.", [
           ("!V drugi tabeli dodamo pravilo: * | * | ni vključen → slabo.", "Pravili 2 in 4 (ni vključen → slabo/srednje) se spremenita tako, da »ni vključen« vedno vodi v slabo."),
       ]),
       P(1, "Boljši dve avtošoli sta dobili enak rezultat. Kako bi povečal občutljivost modela?", [
           ("!Povečal bi zalogo vrednosti kriterijev (več stopenj), predvsem tam, kjer imata šoli enako vrednost.", "Če zalogo povečamo na listih, jo moramo ustrezno povečati tudi pri nadrejenih kriterijih."),
       ])]),

    N(["programiranje", "algoritem"],
      "Butalci, ki zbolijo, prejmejo od BIJZ odločbo z najmanjšim številom ur karantene. Odločbe izdajajo ob 9. uri, karantena pa traja do polnoči dneva, v katerem se izteče. Prvi dan se konča ob polnoči dneva izdaje. "
      "Če mora Fido Kljukec ostati 7 ur, ostane 1 dan; pri 232 urah (9 dni in 16 ur) ostane do polnoči 11. dne.",
      [P(4, "Izračunajte, do polnoči katerega dne morajo ostati v karanteni pri 198, 138, 177 in 222 urah.", [
           (None, "Ure štejemo od polnoči: prištejemo 9 in rezultat delimo s 24 ter zaokrožimo navzgor."),
           ("@slika", tabela(["Število ur", "ur + 9", "/ 24", "Število dni"], [
               [7, 16, "0,67", 1], [232, 241, "10,04", 11], [198, 207, "8,63", 9], [138, 147, "6,13", 7], [177, 186, "7,75", 8], [222, 231, "9,63", 10]])),
           ("!9, 7, 8, 10", ""),
       ]),
       P(3, "Napišite funkcijo `ZadnjiDanKarantene(ur)`, ki vrne številko zadnjega dne karantene (odločbe ob 9. uri).", [
           ("@koda", "def ZadnjiDanKarantene(ur):\n    ur = ur + 9          # umerimo na polnoč\n    dni = ur // 24\n    if ur % 24 != 0:     # ostanek → začet dan\n        dni = dni + 1\n    return dni",
            "Funkcija število ur, merjeno od polnoči, zaokroži navzgor na cele dni."),
       ]),
       P(3, "Odločbe se zdaj izdajajo ob 15. uri. Z uporabo prejšnje funkcije napišite `NoviZadnjiDanKarantene(ur)`.", [
           ("@koda", "def NoviZadnjiDanKarantene(ur):\n    return ZadnjiDanKarantene(ur + 6)",
            "Odločba pride 6 ur pozneje (15 − 9), zato funkciji podamo 6 ur več."),
       ])]),
]
