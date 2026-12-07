LETO, ROK, IZVEDBA, DATUM = 2022, "jesenski", 2, "ponedeljek, 29. avgust 2022"
RIC = {
    1: "https://www.ric.si/mma/M222-451-2-1.pdf/2023040314133821/?m=1680524018",
    2: "https://www.ric.si/mma/M222-451-2-2.pdf/2023040312531610/?m=1680519196",
    "ocenjevanje": "https://www.ric.si/mma/M222-451-2-3.pdf/2023040312532311/?m=1680519203",
}

MERITVE = preglednica([
    ["", "", "**Poskus_1**", "**Poskus_2**", "**Poskus_3**", "**Poskus_4**", "**Poskus_5**", "**Referenčna meritev**"],
    ["Serija A", "Vzorec_A_1", "3,7", "6,1", "5,5", "6,6", "5,6", "**4,9**"],
    ["", "Vzorec_A_2", "4,2", "", "4,1", "5,1", "5,8", ""],
    ["", "Vzorec_A_3", "4,0", "", "4,0", "", "5,4", ""],
    ["", "Vzorec_A_4", "", "6,4", "4,5", "5,5", "3,9", ""],
    ["Serija B", "Vzorec_B_5", "6,5", "6,5", "6,8", "3,6", "4,3", ""],
    ["", "Vzorec_B_6", "5,8", "5,5", "3,8", "6,7", "5,5", ""],
    ["", "Vzorec_B_7", "7,0", "6,0", "", "", "5,4", ""],
    ["", "Vzorec_B_8", "4,0", "5,4", "3,6", "4,6", "6,1", ""],
    ["Povprečje A", "", "3,97", "6,25", "4,53", "5,73", "5,18", ""],
    ["Povprečje B", "", "5,83", "5,85", "4,73", "4,97", "5,33", ""],
    ["Povprečje A in B", "", "5,03", "5,98", "4,61", "5,35", "5,25", ""],
    ["Povprečje vseh meritev", "", "5,22", "", "", "", "", ""],
    ["Razlika med povp. A in B", "", "−1,86", "0,40", "−0,21", "0,77", "−0,15", ""],
    ["Razlika med ref. in povp. A in B", "", "−0,13", "−1,08", "0,29", "−0,45", "−0,35", ""],
    ["Razlika med ref. in povp. vseh meritev", "", "−0,32", "", "", "", "", ""],
    ["Poskus uspel (DA/NE)", "", "DA", "NE", "DA", "NE", "NE", ""],
    ["Število meritev", "", 7, 6, 7, 6, 8, ""],
    ["Število meritev > 5 v A in B", "", 3, 6, 2, 4, 6, ""],
    ["Število vseh meritev", "", 34, "", "", "", "", ""],
])

HTML_PRAZNO = """<html>
<__1__>
<meta content="text/html; charset=utf-8" http-equiv="content-type">
<__2__>Galerija<__3__>
<__4__>
<__5__ style="color: rgb(0, 0, 153); background-color: white;">
<__6__ style="width: 1080px; height: 700px;">
<tr>
<td colspan="__7__">Ptice v okolici mojega doma</td>
</tr>
<__8__>
<td>
<__9__ __9a__="vrabec" src="slika1.png">
</td>
<td>
<__10__ __10a__="sinica" src="slika2.png">
</td>
<td>
<__11__ __11a__="lastovica" src="slika3.png">
</td>
<__12__>
<__13__>
<__14__>
</html>"""

POLA1 = [
    N(["baze"],
      "Koliko entitet in koliko atributov prikazuje tabela?",
      [P(None, "", slika=tabela(["Oznaka", "Opis", "Cena"], [["SD23", "Pisarniška miza", "90,30 €"], ["ER45", "Klubska mizica", "135,80 €"],
                                                           ["FR16", "Tabure", "56,20 €"], ["TE12", "Računalniški stol", "153,80 €"]])),
       P(1, "", [
           (None, "Vsaka vrstica je ena entiteta (izdelek), vsak stolpec en atribut."),
           ("!B (štiri entitete in tri atribute)", ""),
       ], slika=izbire("Tri entitete in pet atributov.", "Štiri entitete in tri atribute.", "Pet entitet in štiri atribute.",
                        "Tri entitete in štiri atribute.", "Pet entitet in tri atribute."))]),

    N(["omrezja"],
      "Vse luči v Petrovem domu so povezane v internet stvari, upravlja jih s pametnim telefonom. Kako telefon oblikuje ukaz za prižiganje namizne luči, da ga prejme samo namizna in ne npr. stropna luč? Utemeljite.",
      [P(1, "", [
           ("!Ukaz pošlje na naslov IP namizne luči.", "Vsaka naprava v omrežju ima svoj naslov, zato paket prejme samo naslovljena naprava."),
       ])]),

    N(["zgradba_racunalnika"],
      "Označite tri pojme, ki so sestavni deli centralne procesne enote (CPE).",
      [P(1, "", [
           ("!B, C, E", "Registri, aritmetično-logična enota in kontrolna enota. Operacijski sistem in gonilniki so programska oprema, diski in izhodne naprave pa so zunaj CPE."),
       ], slika=izbire("Operacijski sistem, ki nadzira in usklajuje delovanje strojne in programske opreme.", "Registri, v katerih so shranjeni operandi.",
                        "Aritmetično-logična enota, ki izvaja aritmetične in logične operacije.", "Trdi diski, ki trajno hranijo podatke.",
                        "Kontrolna enota, ki nadzira delovanje CPE.", "Izhodne naprave, ki omogočajo prikaz rezultatov obdelav.",
                        "Gonilniki, ki so namenjeni pravilnemu delovanju priključenih naprav."))]),

    N(["slika", "video"],
      "Šola bo posnela video v formatu 4K UHD (3840 × 2160 slikovnih točk). Slika za naslovnico bo imela barvno globino 32 bitov. Koliko zlogov bo zasedal nezgoščeni zapis slike?",
      [P(1, "", [
           ("3840 · 2160 · 32 bitov = 265 420 800 bitov", ""),
           ("!265 420 800 / 8 = 33 177 600 zlogov", ""),
       ])]),

    N(["programiranje", "slika"],
      "Pri črno-beli sliki je vsaka točka predstavljena z vrednostjo med 0 (povsem bela) in 255 (povsem črna). Slika velikosti 1280 × 1024 je shranjena v dvorazsežnem polju `slika` s 1280 stolpci in 1024 vrsticami; `slika[a][b]` je točka v vrstici a in stolpcu b. "
      "Dopolnite funkcijo, da bo pobrisala sliko (vse točke bele).",
      [P(None, "", slika=koda("def Pobrisi(slika):\n    for a in range(0, _____):\n        for b in range(0, _____):\n            _______________")),
       P(1, "", [
           ("@koda", "def Pobrisi(slika):\n    for a in range(0, 1024):\n        for b in range(0, 1280):\n            slika[a][b] = 0",
            "Indeks a teče po 1024 vrsticah, b po 1280 stolpcih; bela je vrednost 0."),
           (None, "V rešitvah RIC sta meji zamenjani (a do 1280, b do 1024), kar se ne ujema z opisom polja."),
       ])]),

    N(["vloga_it"],
      "Lesnopredelovalno podjetje Butles ima oddelke Prevoz hlodovine, Žaga, Skladiščenje rezanega lesa in Splošne službe. Ustanovili bodo še oddelek Informatika.",
      [P(2, "Izberite tri naloge, ki bi jih zaposleni v oddelku Informatika opravljali še posebej dobro, in izbire utemeljite z opisom dela, ki ga drugi oddelki ne bi zmogli.", [
           ("!A: vzdrževanje računalniškega omrežja", "Potrebno je poznavanje delovanja omrežij."),
           ("!C: integriranje CNC-strojev v informacijski sistem", "Potrebno je znanje o informacijskih sistemih in povezovanju naprav."),
           ("!F: pomoč zaposlenim pri uporabi računalniških orodij", "Zahteva globlje poznavanje teh orodij."),
       ], slika=izbire("vzdrževanje računalniškega omrežja", "računovodstvo in finance", "integriranje CNC-strojev v informacijski sistem podjetja",
                        "pakiranje in skladiščenje izdelkov", "kadrovanje in izobraževanje zaposlenih", "pomoč zaposlenim pri uporabi računalniških orodij", "marketing in komerciala"))]),

    N(["zapis_podatkov"],
      "V butalski šoli bodo vsakemu učencu dodelili kodo iz znakov ☯ in ❄. Vse kode bodo enako dolge.",
      [P(1, "Najmanj koliko mestna mora biti koda, če je na šoli 129 učencev? Računsko utemeljite.", [
           ("2^7 = 128 < 129 ≤ 2^8 = 256", ""),
           ("!8 mest", ""),
       ]),
       P(1, "Koliko različnih znakov bi morali uporabiti, da bi bile kode natanko štirimestne? Računsko utemeljite.", [
           ("3^4 = 81 < 129 ≤ 4^4 = 256", "S tremi znaki štiri mesta ne zadoščajo."),
           ("4^3 = 64 < 129", "S štirimi znaki tri mesta še ne zadoščajo, zato so potrebna natanko štiri."),
           ("!4 znake", ""),
       ])]),

    N(["pisna", "zapis_podatkov"],
      "Standard Unicode 13.0 razlikuje 143 859 znakov. Koda znaka Č je 0x10C.",
      [P(2, "Označite trditve, ki veljajo za shemo UTF-8: (1) je shema s spremenljivim številom bitov; (2) je shema s stalnim številom bitov; (3) Č v UTF-8 je 00000001 00001100; (4) Č v UTF-8 je 11000100 10001100.", [
           ("!(1) spremenljivo število bitov", "Znak zavzame 1 do 4 zloge."),
           (None, "0x10C = 100 0000 1100_{2} (11 bitov) zahteva dvozložni zapis oblike 110xxxxx 10xxxxxx."),
           (None, "Bite razdelimo: 00100 | 001100 → 110**00100** 10**001100**"),
           ("!(4) 11000100 10001100", "Trditev (3) je zapis UTF-16, ne UTF-8."),
       ])]),

    N(["odlocanje"],
      "Odločitveni modeli nam pomagajo reševati odločitvene probleme.",
      [P(1, "Izberite odgovor, ki navaja sestavne dele odločitvenega modela.", [
           ("!D", "Drevo kriterijev, uteži kriterijev in variante."),
       ], slika=izbire("Drevo kriterijev, uteži variant, variante.", "Drevo variant, uteži kriterijev, kriteriji.",
                        "Drevo variant, uteži kriterijev, kriteriji.", "Drevo kriterijev, uteži kriterijev, variante.")),
       P(1, "V katerem primeru je smiselno uporabiti večparametrske odločitvene modele?", [
           ("!Ko izbiramo med vsaj dvema možnostma (variantama) glede na več kriterijev.", "Model pomaga izbrati najboljšo varianto in izbiro tudi utemeljiti."),
       ])]),

    N(["zapis_podatkov", "programska_oprema"],
      "Podatki v računalniku so shranjeni v dvojiški obliki.",
      [P(1, "Zapišite vsaj še tri vrste podatkov (poleg besedilnih).", [
           ("!Slikovni, zvočni, video podatki", "Tudi metapodatki o datoteki ipd."),
       ]),
       P(1, "Kje v imenu datoteke se odraža vrsta podatkov?", [
           ("!V podaljšku (končnici) imena.", ""),
       ]),
       P(1, "Na Linuxu imena nekaterih datotek ne vsebujejo informacije o vrsti podatkov. Kako lahko operacijski sistem prepozna vrsto podatkov?", [
           ("!Iz vsebine datoteke (značilni začetni bajti oz. »magična števila«) ali iz ločeno vodenih metapodatkov.", ""),
       ])]),

    N(["omrezja"],
      "Elektronske naprave so povezane v internetno omrežje.",
      [P(1, "Zapišite vsaj dva fizična medija za prenos podatkov.", [
           ("!Bakreni (UTP, koaksialni) kabel, optično vlakno, radijski valovi", ""),
       ]),
       P(1, "Metka bo v učilnici vzpostavila LAN s 25 računalniki, tiskalnikom in strežnikom. Katero topologijo (obroč, zvezda, vodilo) naj izbere? Utemeljite.", [
           ("!Zvezdo.", "Upravljanje je lažje, ker je aktivni element le središčno stikalo; okvara ene povezave ne vpliva na druge naprave."),
       ]),
       P(1, "Utemeljite, kdaj je katera od drugih dveh topologij boljša.", [
           ("!Če odpove središčno stikalo, zvezda ne deluje več; vodilo potrebuje manj kabla in nima osrednje točke odpovedi.", ""),
       ])]),

    N(["zvok"],
      "Kvintet Veseli Butalci bo posnel 15 pesmi, vsaka traja natanko 3 minute. Posneti jih mora v petkanalni tehniki, vsak kanal vzorčen s 96 kHz in 32 biti, ter shraniti v brezizgubnem nestisnjenem formatu.",
      [P(1, "V katerem formatu naj shranijo posnetke in zakaj?", [
           ("!WAV (ali AIFF, PCM)", "Nestisnjen brezizgubni zapis ohrani vse podatke vzorčenega zvoka, kar je pomembno za nadaljnjo obdelavo."),
       ]),
       P(1, "Vsaj koliko GB velik pomnilniški ključek potrebujejo? Prikažite izračun.", [
           ("96 000 · 32 · 5 · 180 · 15 = 41 472 000 000 bitov", "96 000 vzorcev/s, 32 bitov, 5 kanalov, 180 s, 15 pesmi"),
           ("41 472 000 000 / 8 = 5 184 000 000 B ≈ 5,18 GB (4,83 GiB)", ""),
           ("!Vsaj 5 GB (v praksi 8 GB)", "Če je ključek označen v GB = 10^9 B, 5 GB ne zadošča natančno; varnejša izbira je naslednja velikost."),
       ]),
       P(1, "Ali je brezizgubni nestisnjeni format primeren tudi za predvajanje prek spleta? Utemeljite.", [
           ("!Ni najprimernejši: datoteke so velike in obremenjujejo omrežje.", "Za splet so primernejši stisnjeni zapisi (brezizgubni FLAC ali izgubni MP3, AAC)."),
       ])]),

    N(["programiranje"],
      "Peter je našel program, a vrstica z definicijo tabele `a` je bila popackana. Pod programom je bil izpis `[20, 8, 18, 6, 3, 2, 5, 26, 12, 15, 14]`.",
      [P(None, "", slika=koda("a = [?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?]\nn = len(a)\nfor x in range(n):\n    if (a[x] % 3 == 1):\n        a[x] = a[x]*2\nprint(a)")),
       P(2, "Kakšne so bile vrednosti v tabeli a? Utemeljite.", [
           (None, "Podvojene so lahko le vrednosti v, ki imajo ostanek 1 pri deljenju s 3; tedaj ima 2v ostanek 2 in je sod. Taki so v izpisu 20, 8, 2, 26 in 14."),
           (None, "Te vrednosti so bile lahko v tabeli že na začetku (ostanek 2, pogoj ni izpolnjen) ali pa njihove polovice 10, 4, 1, 13 in 7."),
           ("!Npr. a = [10, 4, 18, 6, 3, 1, 5, 13, 12, 15, 7]", "Pravilna je tudi tabela, ki je enaka izpisu, ali poljubna kombinacija."),
       ]),
       P(1, "Nove vrednosti želimo izračunati samo na sodih indeksih. Za `a = [99, 70, 54, 97, 76, 3, 79, 17, 22, 44, 97, 96, 14, 17, 40, 66, 58]` zapišite spremenjeno tabelo.", [
           (None, "Sodi indeksi: 99, 54, 76, 79, 22, 97, 14, 40, 58. Ostanek 1 imajo 76, 79, 22, 97, 40 in 58."),
           ("![99, 70, 54, 97, 152, 3, 158, 17, 44, 44, 194, 96, 14, 17, 80, 66, 116]", ""),
       ]),
       P(1, "Popravite program tako, da se vrednosti spreminjajo samo na sodih indeksih.", [
           ("@koda", "n = len(a)\nfor x in range(0, n, 2):\n    if (a[x] % 3 == 1):\n        a[x] = a[x]*2\nprint(a)", "Korak 2 v `range` obišče le sode indekse."),
       ])]),

    N(["splet", "omrezja"],
      "Učiteljica je dijakom pokazala, kje na spletu je izpitni katalog za informatiko.",
      [P(3, "URL `https://www.ric.si/mma/2017%20M-INF-2017/2015083113004713/` sestoji iz treh delov: (a) https, (b) www.ric.si, (c) /mma/…/. Opišite pomen posameznega dela.", [
           ("!a) protokol za dostop do vira na strežniku", ""),
           ("!b) polno ime (domena) strežnika", ""),
           ("!c) pot do vira na strežniku", ""),
       ]),
       P(1, "Kateri del naslova bi lahko zamenjali z naslovom IP?", [
           ("!b) www.ric.si", "Ime strežnika DNS prevede v naslov IP."),
       ]),
       P(1, "Označite pravilen naslov IP.", [
           ("!B", "A in C imata števila nad 255; D ima `::` dvakrat (dvoumno); E vsebuje K, ki ni šestnajstiška števka."),
       ], slika=izbire("222.122.22.260", "BBBB:4860:EEEE::8888", "333.233.133.33", "AAAA::4860::8888", "2001:4860:4860:fff0:8888:1KKK:0000:EEEE"))]),

    N(["programiranje"],
      "Proti bolezni je treba trikrat zaužiti zdravilo. Butalci imajo enolične id med 0 in 4499; Peter hrani podatke v vektorju `zauzil` dolžine 4500. "
      "Na mestih, ki ne pripadajo nobenemu Butalcu, je vrednost −1, drugje število zaužitih odmerkov. Npr. zauzil[0] = 2, zauzil[1] = 3, zauzil[1234] = 0, zauzil[2345] = −1 (Butalca z id 2345 ni).",
      [P(1, "Dopolnite funkcijo `ZauzilOdmerek(zauzil, id)`, ki zabeleži nov odmerek.", [
           ("@koda", "def ZauzilOdmerek(zauzil, id):\n    if zauzil[id] > -1:\n        zauzil[id] = zauzil[id] + 1", "Preverimo, ali Butalec s tem id obstaja."),
       ]),
       P(1, "Dopolnite funkcijo `ZauzilOdmerkov(zauzil, id)`, ki vrne število zaužitih odmerkov.", [
           ("@koda", "def ZauzilOdmerkov(zauzil, id):\n    return zauzil[id]", ""),
       ]),
       P(3, "Dopolnite funkcijo `DelezZavarovanih(zauzil)`, ki vrne odstotek Butalcev, ki so zaužili vse tri odmerke.", [
           ("@koda", "def DelezZavarovanih(zauzil):\n    butalcev = 0\n    zavarovanih = 0\n    for odmerkov in zauzil:\n        if odmerkov > -1:\n            butalcev += 1\n            if odmerkov == 3:\n                zavarovanih += 1\n    return 100 * zavarovanih / butalcev",
            "Mesta z −1 ne štejemo med Butalce, sicer bi bil delež prenizek."),
       ])]),
]

POLA2 = [
    N(["zapis_podatkov", "temeljni_pojmi"],
      "Peter se je odločil, da bo prikaz hitrosti (km/h) spremenil iz zvezne v diskretno obliko.",
      [P(1, "Katerega od prikazovalnikov želi imeti po spremembi?", [
           ("!Prikazovalnik A (digitalni)", "Prikazuje diskretne vrednosti s številkami; kazalec na B se premika zvezno."),
       ], slika=opis("Prikazovalnik A: digitalni zaslon s številko 35 in oznako KM/H. Prikazovalnik B: analogni merilnik z lestvico od 0 do 40 km/h in kazalcem.")),
       P(1, "Vrednosti 0, 5, 10, … 40 kodira s 4-bitno kodo: 0 → 0000, 5 → 0001, …, 30 → 0110. Dopolnite tabelo.", [
           ("!35 → 0111, 40 → 1000", "Koda je zaporedna številka vrednosti v dvojiškem zapisu."),
       ]),
       P(2, "Metka kodira po števkah (0 → 000, 1 → 001, 2 → 010, 3 → 011, 4 → 100, 5 → 101) in doda znaka ZAČ = 110 in KON = 111, npr. 40 → 110 100 000 111. Dopolnite: 5, 50, 15 → ?; ? ← 110 011 101 111, 110 000 111, 110 010 000 111.", [
           ("!5 → 110 101 111; 50 → 110 101 000 111; 15 → 110 001 101 111", ""),
           ("!110 011 101 111 → 35; 110 000 111 → 0; 110 010 000 111 → 20", ""),
       ]),
       P(1, "Za katero kodiranje bi se odločili? Utemeljite.", [
           ("!Za Petrovo.", "Vsaka vrednost zavzame le 4 bite, pri Metki pa 9 ali 12."),
       ])]),

    N(["strojna_oprema"],
      "Pomnilne enote se razlikujejo po namenu, lastnostih in velikosti.",
      [P(1, "V kakšnem razmerju je zlog (byte) z bitom?", [("!1 zlog = 8 bitov", "")]),
       P(1, "Kateri pomnilniki trajno hranijo podatke?", [
           ("!A in D", "Čipi flash in magnetne plošče hranijo podatke brez napajanja; registri, predpomnilnik in delovni pomnilnik ne."),
       ], slika=izbire("Pomnilniški čipi diska SSD (npr. USB-pomnilnik).", "Registri centralne procesne enote.", "Procesorski predpomnilnik.",
                        "Magnetne plošče na trdem disku.", "Delovni pomnilnik računalnika.")),
       P(1, "Računalnik ima 16 GiB delovnega pomnilnika. Prodajalec ponuja disk 8 GiB ali 8 TiB. Katerega naj izbere in zakaj?", [
           ("!8 TiB", "Na 8 GiB ne bi mogel shraniti niti vsebine delovnega pomnilnika, kaj šele operacijskega sistema, programov in podatkov."),
       ]),
       P(1, "Primerjajte hitrost dostopa do podatkov v delovnem pomnilniku in na trdem disku.", [
           ("!Dostop do delovnega pomnilnika je bistveno hitrejši.", ""),
       ]),
       P(1, "Zakaj predpomnilnik poveča hitrost delovanja računalnika?", [
           ("!A", "Programi pogosto potrebujejo sosednje podatke (lokalnost), zato so naslednji podatki že v hitrem predpomnilniku."),
       ], slika=izbire("Ker se ob nalaganju enega podatka v predpomnilnik naložijo še podatki, ki mu v glavnem pomnilniku neposredno sledijo.",
                        "Ker so fizične povezave med predpomnilnikom in procesorjem krajše kot med glavnim pomnilnikom in procesorjem.",
                        "Ker je v predpomnilniku vedno dovolj prostora za podatke in del programa, ki se na procesorju trenutno izvaja.",
                        "Ker se v predpomnilnik vedno prenese celoten program."))]),

    N(["slika"],
      "V fotografskem muzeju je temnica: soba brez oken, v kateri sveti le rdeča luč. Pisan poučni plakat so izobesili pred temnico in v njej.",
      [P(2, "Župan je opazil, da je z barvami plakata v temnici nekaj narobe. Kakšne barve je bil v temnici del, ki je pred temnico bel? Utemeljite.", [
           ("!Rdeč.", "Bel papir odbije vso svetlobo, ki pade nanj; v temnici pada nanj le rdeča."),
       ]),
       P(1, "Zapišite belo barvo v zapisu RGB in CMYK.", [("!RGB: (255, 255, 255) = #FFFFFF; CMYK: (0, 0, 0, 0)", "")]),
       P(1, "Zapišite v obeh zapisih še barvo iz prvega vprašanja.", [("!Rdeča: RGB #FF0000; CMYK (0, 100, 100, 0)", "")]),
       P(1, "Kakšne barve je v temnici del, ki je pred temnico sinje (cyan) barve? Utemeljite.", [
           (None, "Sinje barvilo (C = 100) vpije rdečo svetlobo, odbije pa zeleno in modro, ki ju v temnici ni."),
           ("!Črn (temen).", "Snovno: barvilo plakata (100, 0, 0, 0) in »barva« luči (0, 100, 100, 0) skupaj dasta (100, 100, 100, 0), kar je črna."),
           (None, "V rešitvah RIC je ta vsota napačno označena kot bela; CMYK (100, 100, 100, 0) je črna."),
       ])]),

    N(["splet"],
      "Kozmijan Buta bo najboljše tri fotografije ptic objavil na spletni strani (colspan razširi celico čez več stolpcev).",
      [P(7, "Dokončajte kodo spletne strani.", [
           ("@koda", HTML_PRAZNO, "Prazna mesta so oštevilčena."),
           ("!1 head, 4 /head", ""),
           ("!2 title, 3 /title", ""),
           ("!5 body, 14 /body", ""),
           ("!6 table, 13 /table", ""),
           ("!7 3", "Naslovna celica se razteza čez vse tri stolpce s slikami."),
           ("!8 tr, 12 /tr", ""),
           ("!9, 10, 11: img alt", "Atribut alt poda nadomestno besedilo slike."),
       ]),
       P(2, "Stran je prenesel na strežnik, v brskalniku pa so se namesto slik prikazala le nadomestna besedila (vrabec, sinica, lastovica). Napišite dva možna razloga in ju utemeljite.", [
           ("!Na strežnik je prenesel samo stran, slik pa ne.", ""),
           ("!Slike je prenesel v drugo mapo, kot jo določa pot v atributu src.", "Možno je tudi, da brskalnik ne podpira formata ali da se imena (velike/male črke) ne ujemajo."),
       ], slika=opis("Brskalnik prikazuje tabelo z naslovom »Ptice v okolici mojega doma« in tremi praznimi celicami, v katerih so le ikone manjkajoče slike in besedila vrabec, sinica, lastovica."))]),

    N(["preglednice"],
      "Preglednica služi za analizo meritev vzorcev: meritve so v vrsticah 2–9 in stolpcih C–G, analiza v vrsticah 10–20. V celice stolpca C (vrstice 10–12, 14–15 in 17–19) so vpisane formule, ki jih lahko kopiramo v stolpce D–G. "
      "Na voljo so funkcije AVERAGE, IF, AND, COUNT in COUNTIF (npr. =AVERAGE(E2:F4) vrne 5,1, =COUNT(E2:F4) vrne 5, =COUNTIF(E2:F4; \">5\") vrne 3).",
      [P(None, "", slika=MERITVE),
       P(2, "Ponujene formule so =AVERAGE(C2:G9), =AVERAGE(C2:G5), =AVERAGE(C$2:G$9), =AVERAGE(C2:C9), =AVERAGE(C2:C5), =AVERAGE(C$2:G$5), =AVERAGE(C6:G9), =AVERAGE(C$6:G$9) in =AVERAGE(C6:C9). Katera je v C10 (povprečje serije A za Poskus_1), C11 (serija B), C12 (serija A in B) in C13 (vse meritve v vseh poskusih)?", [
           ("!C10: =AVERAGE(C2:C5)", "(3,7 + 4,2 + 4,0) / 3 = 3,97; prazna celica C5 se ne šteje."),
           ("!C11: =AVERAGE(C6:C9)", "Serija B je v vrsticah 6–9."),
           ("!C12: =AVERAGE(C2:C9)", ""),
           ("!C13: =AVERAGE(C2:G9)", "Ta formula se ne kopira, zato $ ni potreben (sprejeto je tudi =AVERAGE(C$2:G$9))."),
       ]),
       P(3, "V H2 je referenčna meritev. V C14, C15 in C16 vpišite formule: C14 – razlika med povprečji serij A in B; C15 – razlika med referenčno meritvijo in povprečjem serij A in B; C16 – razlika med referenčno meritvijo in povprečjem vseh meritev.", [
           ("!C14: =C10-C11", "3,97 − 5,83 = −1,86"),
           ("!C15: =$H$2-C12", "Sklic na H2 mora ostati enak tudi po kopiranju v D–G (zadošča $H2, ker se vrstica ne spremeni)."),
           ("!C16: =H2-C13", "4,9 − 5,22 = −0,32"),
       ]),
       P(3, "V C17 vpišite formulo, ki izpiše »DA«, če je Poskus_1 uspel, sicer »NE«. Poskus je uspel, če je razlika C15 med −0,3 in +0,3 in je razlika C16 večja od −0,3.", [
           ("!=IF(AND(C15>-0,3; C15<0,3; $C16>-0,3); \"DA\"; \"NE\")", "C16 je ena sama celica, zato jo pri kopiranju zaklenemo z $."),
           (None, "V rešitvah RIC (in na sliki) je zadnji pogoj zapisan kot $C16<-0,3, kar se ujema z izpisom DA na sliki, ne pa z besedilom naloge. Po besedilu bi bil pri C16 = −0,32 rezultat povsod NE."),
       ]),
       P(2, "Ponujene so =COUNTIF(C2:C9;\">5\"), =COUNT(C$2:G$9), =COUNT(C$2:C$9), =COUNTIF(C2:C9;\"<5\") in =COUNT(C2:C9). Katera je v C18 (število meritev v Poskusu_1), C19 (število meritev > 5) in C20 (število vseh meritev)?", [
           ("!C18: =COUNT(C2:C9)", "7"),
           ("!C19: =COUNTIF(C2:C9;\">5\")", "6,5; 5,8; 7,0 → 3"),
           ("!C20: =COUNT(C$2:G$9)", "34"),
       ])]),

    N(["programiranje", "algoritem"],
      "Pred pekarno bo plačljivo parkirišče. Prva ura stane 10 krajcarjev, vsaka naslednja ura je za 1 krajcar cenejša, 10. in vse nadaljnje ure so brezplačne. Začeta ura se šteje kot cela. "
      "Za vsakega sopotnika se znesek zmanjša za 1 krajcar (a ne pod 0); vozniki brez sopotnikov plačajo 3 krajcarje več.",
      [P(4, "Izračunajte znesek: 65 min brez sopotnika, 65 min z 2 sopotnikoma, 243 min brez sopotnika, 245 min s 3 sopotniki (npr. 35 min, 0 → 13; 58 min, 1 → 9).", [
           (None, "65 min sta 2 začeti uri: 10 + 9 = 19. 243 in 245 min je 5 začetih ur: 10 + 9 + 8 + 7 + 6 = 40."),
           ("@slika", tabela(["Minute", "Sopotniki", "Ure", "Osnova", "Znesek"], [
               [35, 0, 1, 10, "10 + 3 = 13"], [58, 1, 1, 10, "10 − 1 = 9"], [65, 0, 2, 19, "19 + 3 = 22"],
               [65, 2, 2, 19, "19 − 2 = 17"], [243, 0, 5, 40, "40 + 3 = 43"], [245, 3, 5, 40, "40 − 3 = 37"]])),
           ("!22, 17, 43, 37 krajcarjev", ""),
       ]),
       P(6, "Napišite funkcijo `parkirnina(minute, sopotniki)`, ki vrne znesek v krajcarjih.", [
           ("@koda", "def parkirnina(minute, sopotniki):\n    ure = minute // 60\n    if minute % 60 != 0:      # začeta ura\n        ure = ure + 1\n    znesek = 0\n    cenaUre = 10\n    for i in range(min(ure, 9)):   # 10. ura in naprej so zastonj\n        znesek = znesek + cenaUre\n        cenaUre = cenaUre - 1\n    if sopotniki > 0:\n        znesek = max(znesek - sopotniki, 0)\n    else:\n        znesek = znesek + 3\n    return znesek",
            "Minute pretvorimo v začete ure, seštejemo padajoče cene prvih 9 ur (10, 9, …, 2), nato upoštevamo popust ali pribitek."),
           (None, "V rešitvah RIC zanka teče do 10 ur, kar bi 10. uro zaračunalo 1 krajcar, čeprav je po besedilu brezplačna; na rezultate iz tabele to ne vpliva."),
       ])]),
]
