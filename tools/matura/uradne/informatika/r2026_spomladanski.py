LETO, ROK, DATUM = 2026, "spomladanski", "ponedeljek, 15. junij 2026"
RIC = {
    1: "https://www.ric.si/mma/M261-451-1-1.pdf/2026100708353414/?m=1791354934",
    2: "https://www.ric.si/mma/M261-451-1-2.pdf/2026100708353400/?m=1791354934",
    "ocenjevanje": "https://www.ric.si/mma/M261-451-1-3.pdf/2026100708353461/?m=1791354934",
}

ANALOGNI = [(0, 2), (0.8, 2.3), (1.5, 2.0), (2, 1.4), (2.65, 0.5), (3, 0.8), (4, 3)]
VZORCI = [(0, 2), (1, 2), (2, 1), (3, 1), (4, 3)]


def pogoj(*vrstice):
    return koda("\n".join(vrstice))


OCENE = preglednica([
    ["", "Predmet", "Ocena 1", "Ocena 2", "Ocena 3", "Ocena 4", "Ocena 5", "Ocena 6", "Povprečje", "Št. ocen"],
    ["", "Slovenščina", 4, 3, 4, 4, 5, "", "", ""],
    ["", "Matematika", 4, "", 4, 5, 2, 4, "", ""],
    ["", "Angleščina", 5, 5, "", 4, 4, "", "", ""],
    ["", "Informatika", 5, 5, "", "", "", "", "", ""],
    ["", "Zgodovina", 5, 3, 4, "", "", "", "", ""],
    ["", "", "", "", "", "", "", "", "", ""],
    ["", "**Odlične**", "", "", "", "", "", "", "", ""],
    ["", "**Negativne**", "", "", "", "", "", "", "", ""],
], prva=3)

POLA1 = [
    N(["zvok", "zapis_podatkov"],
      "Metka ima program, ki analogni signal digitalizira s frekvenco 1 ms (vzorec vsako milisekundo) in dvobitno globino (nivoji 0, 1, 2 in 3 V). "
      "Narišite, kaj za spodnji analogni signal izriše Metkin program.",
      [P(None, "", slika=signal(ANALOGNI, y_max=3, oznaka_y="napetost [V]", oznaka_t="čas [ms]", nivoji=True)),
       P(1, "", [
           ("t = 0, 1, 2, 3, 4 ms", "Vzorce vzamemo vsako milisekundo, torej v petih točkah."),
           ("U ≈ 2; 2,3; 1,4; 0,8; 3 V", "Odčitamo analogni signal v teh trenutkih."),
           ("!vzorci: 2, 2, 1, 1, 3 V", "Dve biti dajo 4 nivoje (0–3 V); vsako vrednost zaokrožimo na najbližji nivo in točke povežemo."),
           ("@slika", signal(ANALOGNI, y_max=3, oznaka_y="napetost [V]", oznaka_t="čas [ms]", nivoji=True, vzorci=VZORCI)),
       ])]),

    N(["programski_jezik", "programiranje"],
      "Samo eden od štirih pogojnih stavkov je sintaktično pravilen. Kateri? Obkrožite ga.",
      [P(None, "", slika=slike_v_vrsti(
          ("A", pogoj("if a%2:", "    print(a-1)", "elif:", "    print(a+1)", "else:", "    print(a)")),
          ("B", pogoj("if a%2==0:", "    print(a-1)", "elif a%3==0:", "    print(a+1)", "elif:", "    print(a)")),
          ("C", pogoj("if a%2!=0:", "    print(a-1)", "elif a%3!=0:", "    print(a+1)", "elif(a%5!=0):", "    print(a)")),
          ("D", pogoj("if a%2=0:", "    print(a-1)", "else a%3=0:", "    print(a+1)", "else:", "    print(a)")))),
       P(1, "", [
           ("A, B: `elif:` brez pogoja", "elif vedno potrebuje pogoj, zato sta A in B napačna."),
           ("D: `a%2=0`, `else a%3=0:`", "= je prireditev, ne primerjava (==), else pa ne sme imeti pogoja."),
           ("!C", "Oklepaji okoli pogoja `(a%5!=0)` so dovoljeni, zato je C edini pravilen."),
       ])]),

    N(["omrezja"],
      "Spodnji naslov IPv6 napišite na najkrajši možen način:\n\n`3202:0000:0000:0000:0DEC:0000:0000:0012`",
      [P(1, "", [
           ("0DEC → DEC, 0012 → 12", "V vsaki skupini smemo izpustiti vodilne ničle."),
           ("0000 → 0", "Skupina samih ničel se zapiše kot 0."),
           ("!3202::DEC:0:0:12", "Najdaljše zaporedje ničelnih skupin (tri skupine za 3202) nadomestimo z ::. To smemo storiti samo enkrat, zato zadnji dve ničelni skupini ostaneta 0:0."),
       ])]),

    N(["splet"],
      "Peter Zmeda je za spletno stran napisal kodo html s povezavami do likovnih izdelkov svojih sošolcev. Želel je, da se na strani najprej prikaže naslov *Izdelki dijakov*, pod njim pa seznam povezav Ana, Urh in Jaka. "
      "Toda ko je stran odprl v brskalniku, se naslov na spletni strani ni prikazal.\n\n"
      "Nedvoumno popravite spodnjo kodo tako, da se bo naslov Izdelki dijakov prikazal na vrhu spletne strani.",
      [P(None, "", slika=koda('''
          <html>
          <head>
            <title>Izdelki dijakov</title>
          </head>
          <body>
            <br><br>
            <h2>
            <ul>
              <li><a href="../izdelki/ana.html">Ana</a></li>
              <li><a href="../izdelki/urh.html">Urh</a></li>
              <li><a href="../izdelki/jaka.html">Jaka</a></li>
            </ul>
            </h2>
          </body>
          </html>''')),
       P(1, "", [
           (None, "Element `<title>` je v glavi (`<head>`), zato se izpiše le v zavihku brskalnika, ne na strani. Na stran pride samo vsebina `<body>`."),
           ("!Takoj za `<body>` dodamo `<h1>Izdelki dijakov</h1>`.", ""),
           ("@koda", '''<body>
  <h1>Izdelki dijakov</h1>
  <br><br>
  ...''', "Naslov je zdaj prvi element v telesu strani."),
       ])]),

    N(["zapis_podatkov"],
      "Zapišite desetiško vrednost vrednosti, ki jo hrani osembitni register kot `10101110`.",
      [P(1, "", [
           ("1·2^7 + 0·2^6 + 1·2^5 + 0·2^4 + 1·2^3 + 1·2^2 + 1·2^1 + 0·2^0", "Vsak bit pomnožimo z ustrezno potenco števila 2."),
           ("128 + 32 + 8 + 4 + 2", ""),
           ("!10101110_{2} = 174_{10}", ""),
       ])]),

    N(["omrezja", "druzbeni_vidiki"],
      "Peter je obiskal butalsko restavracijo s hitro prehrano, v kateri je naročil butaburger. Med čakanjem je želel preveriti stanje na svojem bančnem računu, "
      "saj restavracija ponuja brezplačno brezžično omrežje.\n\n"
      "Kmalu je ugotovil, da povezava med njegovo napravo in dostopno točko ni šifrirana, kar pomeni, da lahko prometu prisluškuje kdorkoli.",
      [P(1, "Peter vseeno želi preveriti stanje na svojem bančnem računu. Kaj mora najprej izmenjati z banko in zakaj?", [
           ("!Certifikat, s katerim se banka overovi (dokaže, da je res banka).", "Tako Peter ve, da se pogovarja s pravim strežnikom in ne s prisluškovalcem, ki se izdaja za banko."),
       ]),
       P(1, "Kateri protokol naj pri tem uporabi, da bo lahko varno komuniciral?", [
           ("!SSL/TLS (HTTPS)", "TLS šifrira promet med napravo in banko in zagotavlja njegovo celovitost, ne glede na to, da omrežje samo ni šifrirano. Sprejemljiv je tudi npr. IPsec (VPN)."),
       ])]),

    N(["zapis_podatkov", "druzbeni_vidiki"],
      "Petrova mama ima velik problem, saj si nikakor ne more zapomniti URL-naslova banke in PIN-kode za vstop vanjo. Peter je mami pomagal tako, da je na list papirja zapisal oba podatka, enega kot QR-kodo in enega kot črtno kodo. "
      "Poleg tega je na mamin tablični računalnik namestil aplikacijo za branje črtnih in QR-kod.",
      [P(None, "", slika=opis("Na levi je QR-koda, na desni črtna koda; pod črtno kodo so, kot je običajno, natisnjene tudi številke, ki jih koda zapisuje.")),
       P(1, "S katero kodo je zapisal URL-naslov spletne banke?", [
           ("!S QR-kodo.", "Črtna koda (npr. EAN) zapisuje le kratko zaporedje števk, URL-naslov pa vsebuje črke in posebne znake, ki jih lahko zapiše QR-koda."),
       ]),
       P(1, "Takšna zapisa spletnega naslova in PIN-številke dajeta lažen občutek varnosti, saj na prvi pogled izgleda, da so podatki šifrirani. "
            "To je do neke mere res, saj nepridiprav lahko prebere podatke samo z uporabo ustrezne aplikacije. Da tega ne bo mogel prebrati brez naprave, mora Peter na listu papirja vseeno nekaj popraviti. Kaj in kako?", [
           ("!Odstraniti (prekriti) mora številke, natisnjene pod črtno kodo.", "Te števke so ravno PIN-koda v berljivi obliki, zato jo lahko vsak prebere brez aplikacije."),
       ])]),

    N(["programiranje"],
      "Peter Zmeda je dobil tabelo z meritvami višine vode v rezervoarju na vsako minuto. Meritve bi rad grafično predstavil tako, da bo po osi y navzdol tekel čas, po osi x pa bodo prikazane vrednosti meritev, torej v obliki vrstičnega grafikona. "
      "Na primer za meritve: 12, 7, 4, 19, 1 naj program izpiše",
      [P(None, "", slika=koda('''
          ...........*
          ......*
          ...*
          ..................*
          *''')),
       P(2, "Bodite pozorni na znake ».«! Pomagajte Petru napisati funkcijo `VrsticniGrafikon(meritve)`, ki bo vrednosti iz tabele meritve izpisala v obliki vrstičnega grafikona, kot je opisan zgoraj.\n\n"
            "Namig: V jeziku Python ukaz `print(\".\")` izpiše piko, zaključi vrstico in gre v novo vrstico, medtem ko `print(\".\", end=\"\")` samo izpiše piko.", [
           (None, "Za meritev 12 je v vrstici 11 pik in zvezdica: zvezdica stoji na 12. mestu. Za vsako meritev m izpišemo m − 1 pik in nato zvezdico z novo vrstico."),
           ("@koda", '''def VrsticniGrafikon(meritve):
    for i in range(len(meritve)):
        for j in range(meritve[i] - 1):
            print(".", end="")
        print("*")''', "Zunanja zanka gre po meritvah, notranja izpiše pike."),
       ])]),

    N(["baze"],
      "Pri relacijskih podatkovnih bazah pogosto srečujemo izraza primarni in sestavljeni ključ.",
      [P(1, "Pojasnite, kaj določa primarni ključ in za kaj ga uporabljamo.", [
           ("!Primarni ključ nedvoumno in enolično določa zapis (vrstico) v tabeli.", "Nobena dva zapisa nimata enakega primarnega ključa, zato z njim zapis poiščemo in se nanj sklicujemo iz drugih tabel (tuji ključ)."),
       ]),
       P(1, "Pojasnite, kakšna je povezava med primarnim in sestavljenim ključem.", [
           ("!Sestavljeni ključ sestoji iz več atributov; če primarni ključ sestoji iz več atributov, je to sestavljeni ključ.", "Primer: v tabeli vpisov je par (id_dijaka, id_predmeta) skupaj enoličen, posamezen atribut pa ne."),
       ])]),

    N(["splet"],
      "Na sliki je prikazana drevesna struktura map, ki jo uporabljamo pri izdelavi spletne strani.",
      [P(None, "", slika=koda('''
          projekt
          └── strani
              ├── sestavek
              │   ├── css
              │   └── script
              └── dodatki
                  ├── video
                  └── zvok''')),
       P(1, "Spletno stran `index.html`, ki je v mapi `sestavek`, želimo oblikovati s stilno predlogo `style.css`, ki je v mapi `css`. V ta namen imamo v datoteki `index.html` ukaz "
            "`<link href='______'>`. Na črto napišite ustrezno besedilo, da bo uporabljena želena slogovna datoteka, ne glede na to, če mapo `projekt` z vsemi podmapami prestavimo na drugo mesto.", [
           (None, "Uporabiti moramo relativno pot (od mape, v kateri je index.html), ker se absolutna pot ob premiku spremeni."),
           ("!css/style.css", "Mapa css je neposredno v mapi sestavek."),
       ]),
       P(1, "Na spletno stran `index.html` želimo vključiti videoposnetek `predstavitev.mp4`, ki je v mapi `video`. Podobno kot pri prejšnjem vprašanju napišite besedilo v ukaz `<video controls src='______'>`.", [
           ("sestavek → .. (strani) → dodatki → video", "Iz mape sestavek gremo eno raven navzgor v strani in nato navzdol."),
           ("!../dodatki/video/predstavitev.mp4", ""),
       ]),
       P(1, "Na spletni strani `index.html` je vključena slika z ukazom `<img src='../../logo.gif'>`. V kateri mapi je datoteka `logo.gif`?", [
           ("sestavek → .. = strani → .. = projekt", "Vsak .. pomeni eno raven navzgor."),
           ("!V mapi projekt.", ""),
       ])]),

    N(["druzbeni_vidiki", "vloga_it", "odlocanje"],
      "Digitalne tehnologije vplivajo na naše življenje. V spodnjem seznamu so na levi strani naštete tri tehnologije, na desni pa trije opisi vpliva digitalnih tehnologij na naše življenje.",
      [P(None, "", slika=tabela(["Tehnologija", "Vpliv"], [
           ["socialna omrežja", "čim popolnejša simulacija vedenja šimpanza"],
           ["umetna inteligenca", "urejanje besedila kot storitev"],
           ["računalništvo v oblaku", "iskanje prijateljev za partijo taroka"]])),
       P(3, "Vsako od tehnologij povežite z opisom njenega najustreznejšega vpliva.", [
           ("!socialna omrežja – iskanje prijateljev za partijo taroka", "Socialna omrežja povezujejo ljudi s skupnimi interesi."),
           ("!umetna inteligenca – čim popolnejša simulacija vedenja šimpanza", "UI posnema (simulira) inteligentno vedenje."),
           ("!računalništvo v oblaku – urejanje besedila kot storitev", "Program teče na strežniku ponudnika, mi ga uporabljamo prek spleta (programska oprema kot storitev, SaaS)."),
       ])]),

    N(["zapis_podatkov", "programiranje"],
      "V 8-bitni kodni tabeli ASCII je vsakemu znaku prirejena koda s številsko vrednostjo.",
      [P(1, "Velika tiskana črka A ima kodo 65. Zapišite še kode črk B, C in D, vendar v dvojiškem zapisu.", [
           ("B = 66, C = 67, D = 68", "Črke si sledijo po abecedi."),
           ("65 = 64 + 1 = 01000001_{2}", ""),
           ("!B = 01000010, C = 01000011, D = 01000100", ""),
       ]),
       P(1, "Mala tiskana črka a ima kodo 97. Zapišite še kode črk b, c in d, prav tako v dvojiškem zapisu.", [
           ("b = 98, c = 99, d = 100", "97 = 64 + 32 + 1 = 01100001_{2}"),
           ("!b = 01100010, c = 01100011, d = 01100100", "Male črke se od velikih razlikujejo le v bitu z vrednostjo 32."),
       ]),
       P(1, "Napišite funkcijo `VelikeCrke(crka)`, ki velike tiskane črke angleške abecede pusti nespremenjene, male tiskane črke angleške abecede pa spremeni v velike. "
            "Uporabite lahko funkciji `ord` in `chr`. Primer: `ord(\"A\")` = 65, `chr(97)` = \"a\".", [
           (None, "Male črke imajo kode od 97 (a) do 122 (z); velika črka ima kodo za 32 manjšo."),
           ("@koda", '''def VelikeCrke(crka):
    if ord(crka) >= 97 and ord(crka) <= 122:
        return chr(ord(crka) - 32)
    else:
        return crka''', ""),
       ])]),

    N(["algoritem", "programiranje"],
      "Peter je zaprosil očeta za povečanje žepnine. Oče ve, da se Peter uči programiranja. Da bi ga spodbudil k učenju, mu je obljubil povečanje žepnine, če pravilno odgovori na nekaj vprašanj o programu, zapisanem s spodnjim diagramom poteka.",
      [P(None, "", slika=diagram([
           ("zacetek",), ("ukaz", "k = 18, t = 3, n = 0"),
           ("pogoj", "t <= k", [("ce", "k % t == 0", [("ukaz", "t = t + 3\nn = n + 1")], [("ukaz", "k = k - 3")])],
            [("izhod", "k, t, n"), ("konec",)])], sirina=460)),
       P(1, "Kakšne so vrednosti spremenljivk k, t in n ob koncu izvajanja programa?", [
           (None, "Sledimo programu:"),
           ("@slika", tabela(["k", "t", "n", "k % t", "korak"], [
               [18, 3, 0, 0, "t = 6, n = 1"], [18, 6, 1, 0, "t = 9, n = 2"], [18, 9, 2, 0, "t = 12, n = 3"],
               [18, 12, 3, 6, "k = 15"], [15, 12, 3, 3, "k = 12"], [12, 12, 3, 0, "t = 15, n = 4"], [12, 15, 4, "", "t > k: konec"]])),
           ("!k = 12, t = 15, n = 4", ""),
       ]),
       P(3, "Program, zapisan z diagramom poteka, zapišite v poljubnem programskem jeziku.", [
           ("@koda", '''k = 18
t = 3
n = 0
while t <= k:
    if k % t == 0:
        t = t + 3
        n = n + 1
    else:
        k = k - 3
print(k, t, n)''', "Romb z vračanjem je zanka while, notranji romb je if–else."),
       ])]),

    N(["strojna_oprema", "zgradba_racunalnika", "zapis_podatkov"],
      "Petrov program obdeluje genom rastline *Paris japonica*, katere zapis je sestavljen iz približno 150 milijard baznih parov. Posamezen nukleotid zapišemo z eno od ASCII-črk: »A«, »C«, »G« ali »T«, "
      "kar pomeni, da je velikost zapisa genoma približno 150 milijard bajtov.",
      [P(2, "Pri obdelavi program pregleda vse nukleotide genoma 2024-krat. Peter se pritožuje, da njegov program deluje zelo počasi. Njegov računalnik vsebuje 2,5 GHz Intel Core i5 procesor, 8 GB RAM, 16 MB predpomnilnika in 500 GB SSD-diska. "
            "Katera komponenta v konfiguraciji Petrovega računalnika je kritična in zakaj?", [
           ("150 GB > 8 GB", "Genom ne gre v delovni pomnilnik."),
           ("!Kritičen je RAM (premajhen).", "Program mora genom ob vsakem od 2024 pregledov znova brati z diska, ki je mnogo počasnejši od pomnilnika. Z dovolj RAM-a bi bil genom ves čas v pomnilniku."),
       ]),
       P(1, "Na Petrovem računalniku poganjamo program, ki za svoje spremenljivke uporablja 4 kB prostora. Zakaj predpomnilnik poveča hitrost delovanja programa? Obkrožite ustrezen odgovor.", [
           ("!A", "Predpomnilnik je hitrejši (krajši čas dostopa) od glavnega pomnilnika; 4 kB spremenljivk gre v celoti vanj."),
       ], slika=izbire("Ker ima predpomnilnik krajši čas dostopa do podatkov.", "Ker je predpomnilnik fizično bližje mikroprocesorju.",
                       "Ker je v predpomnilniku vedno dovolj prostora.", "Ker se v predpomnilnik vedno prenese celotni program.")),
       P(2, "Vsi nukleotidi se v genomu pojavljajo približno enako pogosto. Predlagajte način, s katerim bomo porabili manj prostora za genomov zapis. Za koliko vaš pristop zmanjša velikost zapisa genoma?", [
           ("4 znaki → log_{2} 4 = 2 bita", "Ker so pogostosti enake, so najboljše enako dolge kode, npr. A = 00, C = 01, G = 10, T = 11."),
           ("!2 bita namesto 8 → zapis se zmanjša na četrtino (s 150 GB na približno 37,5 GB).", ""),
       ])]),

    N(["preglednice"],
      "Jurček Griža se pripravlja na študij. Če hoče biti sprejet na želeni študijski program, mora imeti čim višje povprečje iz predmetov, ki jih je izbral za maturo. "
      "Zato si je pripravil preglednico, v kateri beleži ocene pri maturitetnih predmetih. Pri vsakem predmetu lahko v šolskem letu dobi največ šest ocen.",
      [P(None, "", slika=OCENE),
       P(None, "Uporabite lahko funkcije `AVERAGE(obseg)` (povprečje), `COUNT(obseg)` (prešteje celice s števili), `COUNTA(obseg)` (prešteje neprazne celice), "
               "`COUNTBLANK(obseg)` (prešteje prazne celice), `COUNTIF(obseg; pogoj)` (prešteje celice, ki ustrezajo pogoju) in `SUM(obseg)` (vsota)."),
       P(1, "Pomagajte Jurčku v celico I4 vpisati formulo, s katero bo izračunal povprečno oceno pri posameznem predmetu, tako da jo bo lahko kopiral še v druge celice.", [
           ("!=AVERAGE(C4:H4)", "Relativni naslovi se pri kopiranju navzdol spremenijo v C5:H5 … AVERAGE prazne celice izpusti. (=SUM(C4:H4)/6 bi bilo pravilno le pri šestih ocenah.)"),
       ]),
       P(1, "Kakšno formulo bi moral Jurček vpisati v celico I12, da bi se v tej celici izpisalo trenutno povprečje vseh povprečnih ocen?", [
           ("!=AVERAGE(I4:I8)", "Povprečja predmetov so v I4 do I8."),
       ]),
       P(1, "Pomagajte Jurčku v celico J4 vpisati formulo, s katero bo izračunal število pridobljenih ocen pri posameznem predmetu, tako da jo bo lahko kopiral še v druge celice.", [
           ("!=COUNT(C4:H4)", "Prešteje celice s števili. Enakovredno: =COUNTA(C4:H4) ali =6-COUNTBLANK(C4:H4)."),
       ]),
       P(1, "Pomagajte Jurčku v celico C10 vpisati formulo, s katero bo izračunal število odličnih ocen pri posameznem ocenjevanju, tako da jo bo lahko kopiral še v druge celice.", [
           ("!=COUNTIF(C4:C8;5)", "Stolpec ene ocene so vrstice 4 do 8; pri kopiranju v desno se C spremeni v D, E …"),
       ]),
       P(1, "Pomagajte Jurčku v celico C11 vpisati formulo, s katero bo izračunal število negativnih ocen pri vseh maturitetnih predmetih.", [
           ("!=COUNTIF(C4:H8;1)", "Negativna ocena je 1; štejemo po vseh ocenah vseh predmetov."),
       ])]),
]

# ---------------------------------------------------------------- izpitna pola 2
SLIKE = {"A": "0332;3333;3203;3333", "B": "0332;3013;3203;1330", "C": "1320;3201;2013;1330", "D": "2301;3201;0123;0132"}


def mreza(ukaz):
    m = [[0] * 4 for _ in range(4)]
    for q, cetvorka in enumerate(ukaz.split(";")):
        for p, v in enumerate(cetvorka):
            m[(q // 2) * 2 + p // 2][(q % 2) * 2 + p % 2] = int(v)
    return m


TABELA_1 = preglednica([[""] * 8] * 5 + [[1, 1, "", 1, 1, "", 1, 1]] + [[""] * 8] * 2)

POLA2 = [
    N(["preglednice"],
      "Imamo preglednico, v kateri so v 6. vrstici vrednosti oz. formule v stolpcih A, B, D, E, G in H (vse prikazujejo vrednost 1), ostale celice so prazne.",
      [P(None, "", slika=TABELA_1),
       P(2, "V celici A6 je vpisana vrednost 1, v celici B6 pa je vpisana formula `=IF(A6>10;A6;A6+B7)`. Vrednosti oz. formuli, ki sta v celicah A6 in B6, kopiramo navzgor (do A2 in B2). "
            "Kaj se izpiše v celici B2? Utemeljite odgovor.", [
           ("A2 = A3 = … = A6 = 1", "Kopirana vrednost je povsod 1."),
           ("B6 = A6 + B7 = 1 + 0 = 1", "B7 je prazna (0)."),
           ("B5 = A5 + B6 = 2, B4 = 3, B3 = 4, B2 = 5", "Pri kopiranju navzgor se B7 spremeni v celico pod trenutno."),
           ("!B2 = 5", "Seštevamo vrednosti v stolpcu A od spodaj navzgor (A6 do A2)."),
       ]),
       P(2, "V celici D6 je formula `=D5+1`, v celici E6 pa formula `=IF(D6>10;D6;D6+E7)`. Vrednosti oz. formuli, ki sta v celicah D6 in E6, kopiramo navzgor (do D2 in E2). "
            "Kaj se izpiše v celici D2? Utemeljite svoj odgovor.", [
           ("D2 = D1 + 1", "Pri kopiranju štiri vrstice navzgor se D5 spremeni v D1."),
           ("!D2 = 0 + 1 = 1", "Celica D1 je prazna, zato šteje kot 0."),
       ]),
       P(1, "V celici G6 je formula `=G5+1`, v celici H6 pa formula `=IF(G6>10;G6;G6+H7)`. Vrednosti oz. formuli, ki sta v celicah G6 in H6, kopiramo navzgor (do G2 in H2) in navzdol (do konca stolpca). "
            "Kaj se izpiše v celici H2?", [
           ("G2 = 1, G3 = 2, …, G11 = 10, G12 = 11, …", "Kot pri 1.2 se v stolpcu G vrstice štejejo od 1 naprej."),
           ("H12 = G12 = 11", "Ko je G > 10, IF vrne kar G in seštevanje se ustavi."),
           ("H2 = 1 + 2 + … + 10 + 11", ""),
           ("!H2 = 66", ""),
       ])]),

    N(["omrezja"],
      "V butalski šoli želijo v računalniški učilnici vse računalnike s kabli povezati v omrežje Internet.",
      [P(2, "Katero topologijo naj uporabijo? Utemeljite svoj odgovor.", [
           ("!Zvezdo: v središču je stikalo, računalniki so v krakih.", "Zvezda je dobro razmerje med hitrostjo in zanesljivostjo: okvara enega kabla ali računalnika ne vpliva na druge, dodajanje računalnikov je preprosto."),
       ]),
       P(2, "Navedite največjo slabost zgoraj izbrane topologije in utemeljite svoj odgovor.", [
           ("!Središčno vozlišče (stikalo) je kritična točka.", "Če stikalo preneha delovati, preneha delovati celotno omrežje."),
       ]),
       P(1, "Seveda imajo računalnike tudi v drugih učilnicah. Katero povezovalno napravo naj uporabijo za pošiljanje paketov med računalniki v različnih učilnicah? Razložite svoj odgovor.", [
           ("!Usmerjevalnik, ki poveže stikali obeh učilnic.", "Usmerjevalnik paketa usmerja med omrežji, zato lokalni promet ostane v posamezni učilnici."),
       ])]),

    N(["slika", "video"],
      "Butalska srednja šola želi izboljšati svojo prepoznavnost z izdelavo nove večpredstavnostne celostne grafične podobe. Izbrali so skupino, sestavljeno iz učiteljev in dijakov, ki naj bi opravila to nalogo. "
      "Ko so se lotili dela, so spoznali, da obstaja mnogo formatov večpredstavnostnih vsebin: AVI, BMP, GIF, JPEG, MOV, MPEG, MP4, PNG, SVG, TIFF, WEBP, WMV ipd.\n\n"
      "Kmalu so ugotovili, da nimajo dovolj znanja in izkušenj, da bi izbrali ustrezen večpredstavnostni format za posamezni element celostne podobe. Priskočite jim na pomoč.",
      [P(2, "Prvi element celostne podobe predstavlja spletna galerija fotografij različnih šolskih dogodkov. Kateri večpredstavnostni format izmed zgoraj naštetih bi bil najprimernejši za zapis fotografij? "
            "Opišite tiste lastnosti izbranega formata (izbranih formatov), zaradi katerih menite, da je le-ta primernejši od ostalih.", [
           ("!JPEG (tudi PNG ali WEBP)", ""),
           (None, "Za splet potrebujemo (i) čim manjšo velikost zapisa, da se stran hitro nalaga, in (ii) čim boljšo kakovost slike. JPEG to doseže z izgubnim stiskanjem, pri katerem oko izgube na fotografiji skoraj ne opazi."),
       ]),
       P(2, "Drugi element celostne podobe je animirani oglas. Ponovno izberite najprimernejši format (formate) in utemeljite, zakaj je primernejši od ostalih.", [
           ("!GIF", ""),
           (None, "Gre za preprosto animacijo (npr. logotipa), ne za film. Format mora (i) omogočati preprosto animacijo in (ii) zasesti malo prostora. Video formati (AVI, MP4, MOV …) so za to preveliki, GIF pa podpira kratke animacije z malo barvami."),
       ]),
       P(1, "Tretji element celostne podobe je predstavitev šole in dosežkov njenih dijakov. Predstavitev bo v obliki brošure velikosti A4 in plakata velikosti 4A0 (1682 mm × 2378 mm). "
            "Pri izdelavi brošure in plakata želi šola uporabiti isto izvorno slikovno gradivo, tako da slike pri tem ne bi izgubile na kakovosti. Izberite najprimernejši format (formate) in utemeljite, zakaj je primernejši od ostalih.", [
           ("!Za sheme, logotipe in napise SVG (vektorski zapis); za fotografije velika slika brez izgubnega stiskanja (BMP ali TIFF).", "Vektorsko sliko lahko poljubno povečamo brez izgube kakovosti. Fotografije ne moremo zapisati vektorsko, zato vzamemo visokokakovostno veliko sliko za plakat in jo za brošuro pomanjšamo."),
       ])]),

    N(["zapis_podatkov", "slika", "programiranje"],
      "V mestu so postavili prikazovalnik kvadratne oblike s šestnajstimi lučkami (4 × 4), pri čemer lahko vsaka od lučk gori s štirimi jakostmi svetlobe: 0 (črna), 1 (temno siva), 2 (svetlo siva) in 3 (bela). "
      "Primere štirih slik, prikazanih s prikazovalnikom, podajajo slike A, B, C in D, ki jih bomo uporabili v nadaljevanju naloge.",
      [P(None, "", slika=slike_v_vrsti(*((f"Slika {k}", luci(mreza(v))) for k, v in SLIKE.items()))),
       P(1, "Najmanj koliko bitov informacije moramo poslati eni lučki, če želimo povsem izkoristiti njene zmožnosti? Utemeljite svoj odgovor.", [
           ("!log_{2} 4 = 2 bita", "Lučka ima 4 stanja, z dvema bitoma zapišemo 2^2 = 4 različne vrednosti."),
       ]),
       P(1, "Koliko bitov informacije pa moramo poslati celotnemu prikazovalniku, da prikaže niz sedmih povsem neodvisnih slik? Utemeljite svoj odgovor.", [
           ("ena slika: 16 · 2 bit = 32 bit", ""),
           ("!7 · 32 bit = 224 bitov", "Ker so slike neodvisne, moramo za vsako poslati vse podatke."),
       ]),
       P(None, "Za prižiganje lučk definiramo ukaz iz štirikrat po štiri vrednosti: prva četvorka prižiga lučke zgornjega levega kvadranta, druga zgornjega desnega, tretja spodnjega levega in četrta spodnjega desnega. "
               "Četvorke so ločene s podpičji. Vrstni red lučk v posameznem kvadrantu je prav tako zgoraj levo, zgoraj desno, spodaj levo in spodaj desno. "
               "Za prikaz slike B mora računalnik poslati ukaz `0332;3013;3203;1330`."),
       P(1, "Zapišite ukaz, ki ga mora računalnik poslati prikazovalniku, da se bo prikazala slika A.", [
           (None, "Slika A se od B razlikuje le v zgornjem desnem in spodnjem desnem kvadrantu, ki sta povsem bela (3)."),
           ("!0332;3333;3203;3333", ""),
       ]),
       P(1, "Če želimo po sliki B prikazati še sliko C, lahko ukaz okrajšamo, kadar ostanejo lučke posameznega kvadranta na sliki C enako prižgane kot na sliki B. Ko pošljemo sliko C, ki sledi sliki B, tako pošljemo okrajšani ukaz `1320;3201;2013;;`. "
            "Zapišite najkrajši ukaz za prikaz slike B, ki sledi sliki A.", [
           ("A: 0332;3333;3203;3333  B: 0332;3013;3203;1330", "Prvi in tretji kvadrant sta enaka, zato ju izpustimo (ostane prazno mesto med podpičji)."),
           ("!;3013;;1330", ""),
       ]),
       P(3, "Peter je opazil, da bi za zgornji levi kvadrant slike B zapisal: črna, bela, bela, svetlo siva. Zaradi ponavljanja bele barve (ponavljanju rečemo četa) lahko zapiše: 1 x 0, 2 x 3, 1 x 2. "
            "Ukaz za sliko B je tako: `1 x 0, 2 x 3, 1 x 2; 1 x 3, 1 x 0, 1 x 1, 1 x 3; 1 x 3, 1 x 2, 1 x 0, 1 x 3; 1 x 1, 2 x 3, 1 x 0`. "
            "Zapišite ukaza za prikaz slik D in A. Ocenite velikost tako kodiranega ukaza za prikaz slike A v bitih in utemeljite svoj odgovor. (Namig: razmislite, kako boste kodirali podatke.)", [
           ("D = 2301;3201;0123;0132", "Najprej zapišemo sliko D po kvadrantih; nobena barva se v kvadrantu ne ponovi zaporedoma."),
           ("!D: 1 x 2, 1 x 3, 1 x 0, 1 x 1; 1 x 3, 1 x 2, 1 x 0, 1 x 1; 1 x 0, 1 x 1, 1 x 2, 1 x 3; 1 x 0, 1 x 1, 1 x 3, 1 x 2", ""),
           ("!A: 1 x 0, 2 x 3, 1 x 2; 4 x 3; 1 x 3, 1 x 2, 1 x 0, 1 x 3; 4 x 3", "Takemu kodiranju pravimo kodiranje dolžin čet (RLE)."),
           ("ena četa: 2 bita za dolžino (1–4) + 2 bita za barvo = 4 biti", "Dolžino 1–4 zapišemo kot 0–3, torej z dvema bitoma."),
           ("čet: 3 + 1 + 4 + 1 = 9", ""),
           ("!A: 9 · 4 bit = 36 bitov", "Velikost je odvisna od izbranega kodiranja; pomembna je utemeljitev."),
       ]),
       P(2, "Obstajajo prikazovalniki, kjer vsak posamezen kvadrant vsebuje 256 lučk. Napišite funkcijo `razdeli_na_cete`, ki kot parameter prejme tabelo s podatki o barvi lučk posameznega kvadranta in za vsako četo izpiše `d x b`, kjer je d dolžina čete in b barva čete. "
            "Na primer, za `kvad = [0,0,2,2,2,3,3,3,2,2,2,2,1,3,2,2,2,3,3,3,3,0,0,0,0,1,1,1,1,1]` naj funkcija izpiše 2 x 0, 3 x 2, 3 x 3, 4 x 2, 1 x 1, 1 x 3, 3 x 2, 4 x 3, 4 x 0, 5 x 1 (vsako v svoji vrstici).", [
           (None, "Četa se konča, ko je naslednja lučka drugačne barve. Takrat izpišemo dolžino in začnemo šteti znova; zadnjo četo izpišemo po zanki."),
           ("@koda", '''def razdeli_na_cete(kvad):
    d = 1
    for i in range(len(kvad) - 1):
        if kvad[i] == kvad[i + 1]:
            d += 1
        else:
            print(d, "x", kvad[i])
            d = 1
    print(d, "x", kvad[-1])''', ""),
       ])]),

    N(["baze"],
      "Izobraževalni center izvaja različne tečaje. Podatki, ki opredeljujejo tečaj, so: ime tečaja, cena tečaja, zahtevana stopnja izobrazbe za tečajnika in trajanje tečaja v urah. "
      "Posamezen tečaj se lahko ponovi večkrat v različnih terminih. Tečaje vodijo predavatelji, ki so opredeljeni s podatki: priimek, ime, naslov, področje predavanja. "
      "Udeleženci tečajev so opredeljeni s podatki: priimek, ime, stopnja izobrazbe, datum rojstva, naslov. Vpišejo se na razpisane tečaje, ki se začnejo na določen datum na izbrani lokaciji in imajo določeno število ur na dan. Po zaključenem tečaju dobijo oceno. "
      "En udeleženec gre lahko na več tečajev, posamezen predavatelj lahko vodi več tečajev. Razpisani tečaj opravi vedno isti predavatelj.\n\n"
      "Podatkovni analitik je na podlagi opisa začel izdelovati ER-diagram, ki bo omogočal izdelavo podatkovne baze izobraževalnega centra, a ga ni dokončal. Analitikov osnutek ER-diagrama dopolnite z odgovori na sledeča vprašanja.",
      [P(None, "", slika=entitete(
           ("TEČAJ", ["ime", "cena", "zahtevana stopnja izobrazbe", "trajanje (v urah)"]),
           ("RAZPISANI TEČAJ", ["začetni datum", "lokacija", "število ur na dan"]),
           ("PREDAVATELJ", ["priimek", "ime", "naslov", "področje predavanja"]),
           ("UDELEŽENEC", ["priimek", "ime", "stopnja izobrazbe", "datum rojstva", "naslov"]),
           ("VPIS", ["ocena"]))),
       P(3, "ER-diagramu določite razmerja med entitetami.", [
           ("!TEČAJ – je podlaga za – RAZPISANI TEČAJ", "Isti tečaj se izvede v več terminih."),
           ("!PREDAVATELJ – vodi – RAZPISANI TEČAJ", ""),
           ("!RAZPISANI TEČAJ – vključuje – VPIS; UDELEŽENEC – se vpiše – VPIS", "VPIS razreši razmerje več-več med udeleženci in razpisanimi tečaji; v njem je ocena."),
       ]),
       P(3, "Razmerjem določite števnosti.", [
           ("!TEČAJ 1 : N RAZPISANI TEČAJ", ""),
           ("!PREDAVATELJ 1 : N RAZPISANI TEČAJ", "Razpisani tečaj vodi vedno isti predavatelj, predavatelj vodi več tečajev."),
           ("!RAZPISANI TEČAJ 1 : N VPIS, UDELEŽENEC 1 : N VPIS", ""),
       ]),
       P(2, "Na diagramu označite ali dodajte primarne ključe.", [
           ("!id_tečaja, id_razpisa, id_predavatelja, id_udeleženca, id_vpisa", "Vsaka entiteta dobi umetni enolični identifikator."),
       ]),
       P(2, "Na diagramu označite ali dodajte tuje ključe.", [
           ("!RAZPISANI TEČAJ: tečaj_id, predavatelj_id; VPIS: udeleženec_id, razpis_id", "Tuji ključ je vedno na strani N."),
           ("@slika", entitete(
               ("TEČAJ", ["#id_tečaja", "ime", "cena", "zahtevana_stopnja", "trajanje_ur"]),
               ("RAZPISANI_TEČAJ", ["#id_razpisa", "→tečaj_id", "začetni_datum", "lokacija", "ure_na_dan", "→predavatelj_id"]),
               ("PREDAVATELJ", ["#id_predavatelja", "priimek", "ime", "naslov", "področje"]),
               ("UDELEŽENEC", ["#id_udeleženca", "priimek", "ime", "stopnja_izobrazbe", "datum_rojstva", "naslov"]),
               ("VPIS", ["#id_vpisa", "→udeleženec_id", "→razpis_id", "ocena"]),
               razmerja=["TEČAJ 1 : N RAZPISANI_TEČAJ (je podlaga za)", "PREDAVATELJ 1 : N RAZPISANI_TEČAJ (vodi)",
                         "RAZPISANI_TEČAJ 1 : N VPIS (vključuje)", "UDELEŽENEC 1 : N VPIS (se vpiše)"])),
       ])]),

    N(["programiranje", "algoritem"],
      "V Butalah so namestili nov sistem za merjenje količine padavin. Sistem deluje tako, da na koncu vsake minute sporoči, koliko litrov dežja je padlo na kvadratni meter v tej minuti. Opisane meritve se shranjujejo v tabelo `meritve`.\n\n"
      "Dežurni butalski vremenoslovec Fida Kljukec mora občasno na občino sporočiti, koliko dežja je padlo v nekem časovnem obdobju. Količino dežja izračuna tako, da sešteje ustrezne meritve iz tabele `meritve`.",
      [P(1, "Koliko dežja je padlo od konca tretje do konca sedme minute, če so v tabeli podatki `meritve = [6, 9, 4, 7, 4, 5, 3, 1]`?", [
           ("4. do 7. minuta: 7 + 4 + 5 + 3", "Upoštevamo meritve 4., 5., 6. in 7. minute (indeksi 3 do 6)."),
           ("!19 L/m^2", ""),
       ]),
       P(3, "Pomagajte Fidu Kljukcu napisati funkcijo `kolicina_dezja(i, j)`, ki kot parametra dobi števili i in j ter vrne količino dežja, ki je padla med i-to in j-to minuto.", [
           ("@koda", '''def kolicina_dezja(i, j):
    kolicina = 0
    for k in range(i, j):
        kolicina += meritve[k]
    return kolicina''', "Za i = 3, j = 7 sešteje meritve[3] do meritve[6], kar je 19."),
       ]),
       P(1, "Peter Zmeda je vnaprej naračunal, koliko dežja je padlo od začetka do konca prve, druge, tretje minute … in to shranil v tabelo `skupno = [6, 15, 19, 26, __, __, __, __]`. Napišite manjkajoče vrednosti.", [
           ("26 + 4 = 30, 30 + 5 = 35, 35 + 3 = 38, 38 + 1 = 39", "Vsak element je prejšnji plus nova meritev."),
           ("!skupno = [6, 15, 19, 26, 30, 35, 38, 39]", ""),
       ]),
       P(3, "Napišite čim bolj učinkovito funkcijo `izracunaj_skupno`, ki kot parameter dobi tabelo `meritve` in vrne tabelo `skupno`.", [
           ("@koda", '''def izracunaj_skupno(meritve):
    skupno = [meritve[0]]
    for i in range(1, len(meritve)):
        skupno.append(skupno[-1] + meritve[i])
    return skupno''', "En prehod tabele: vsoto ne računamo vsakič znova, ampak k prejšnji prištejemo novo meritev."),
       ]),
       P(2, "V primeru da ima Peter Zmeda že naračunano tabelo `skupno`, lahko funkcijo `kolicina_dezja` sprogramira na precej bolj učinkovit način le z enim odštevanjem. Pokažite mu, kako.", [
           ("skupno[j−1] = vsota do konca j-te minute, skupno[i−1] = vsota do konca i-te minute", ""),
           ("@koda", '''def kolicina_dezja_2(i, j):
    return skupno[j - 1] - skupno[i - 1]''', "Primer: skupno[6] − skupno[2] = 38 − 19 = 19, kot pri 6.1."),
       ])]),
]
