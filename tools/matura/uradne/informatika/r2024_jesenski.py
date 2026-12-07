LETO, ROK, DATUM = 2024, "jesenski", "sobota, 24. avgust 2024"
RIC = {
    1: "https://www.ric.si/mma/M242-451-1-1.pdf/2025040611044311/?m=1743930283",
    2: "https://www.ric.si/mma/M242-451-1-2.pdf/2025040611044456/?m=1743930284",
    "ocenjevanje": "https://www.ric.si/mma/M242-451-1-3.pdf/2025040611044444/?m=1743930284",
}

# zvočni signal v enotah 0,2 dV (1 = 0,2 dV … 9 = 1,8 dV)
ZVOK = [(0, 3), (1, 6.2), (1.7, 9), (2, 8.8), (3, 6), (4.1, 1.4), (5, 2.2), (6, 6.2), (6.6, 7.5), (7, 7.1), (8, 5), (8.4, 4.7),
        (9, 5), (10, 5.4), (11, 4.6)]
VZORCI = [(t, v) for t, v in enumerate([3, 6, 9, 6, 1, 2, 6, 7, 5, 5, 5, 5])]

PEKARNA = [["KRUH", "1 kg", "1,35 €"], ["BAGETA", "1 kom", "1,29 €"], ["ŽEMLJA", "1 kom", "0,25 €"], ["MAKOVKA", "1 kom", "0,60 €"],
           ["ŠTRUKLJI", "1 kom", "1,20 €"], ["KROF", "1 kom", "0,70 €"], ["BOMBETKA", "1 kom", "0,25 €"], ["ROGLJIČEK", "1 kom", "0,30 €"],
           ["POTIČKA", "1 kom", "0,95 €"], ["BUREK", "1 kom", "1,95 €"], ["ZAVITEK", "1 kom", "1,35 €"], ["MUFFIN", "1 kom", "0,69 €"]]

POLA1 = [
    N(["programiranje"],
      "Kaj izpiše spodnji program?",
      [P(None, "", slika=koda('''
          tabela = [6, 1, 7, 11, 12, 3, 10, 5]
          for i in range(len(tabela)):
              if tabela[i] % 3 == 0:
                  tabela[i] = tabela[i] * 2
          print(tabela)''')),
       P(1, "", [
           ("6, 12, 3 so deljivi s 3", "Samo te vrednosti podvojimo, ostale ostanejo."),
           ("![12, 1, 7, 11, 24, 6, 10, 5]", ""),
       ])]),

    N(["temeljni_pojmi"],
      "Ugotovite, katere trditve so resnične in katere niso. Obkrožite P (pravilno) ali N (nepravilno).",
      [P(1, "", [
           ("@slika", tabela(["Trditev", "P/N"], [
               ["Program je zaporedje kakršnihkoli ukazov.", "**N**: program je zaporedje ukazov, ki rešijo nalogo (algoritem v jeziku, ki ga računalnik razume)."],
               ["Računalnik je naprava za obdelavo podatkov s pomočjo ukazov, ki jih izvede samostojno.", "**P**"],
               ["V vsakem primeru je digitalna naprava natančnejša od analogne.", "**N**: natančnost je odvisna od ločljivosti zapisa."],
               ["Vrednost informacije je odvisna od števila možnosti.", "**N**: od števila možnosti je odvisna količina informacije, vrednost pa od uporabnosti za prejemnika."]])),
           ("!N, P, N, N", "Točka le za vse štiri pravilne odgovore."),
       ])]),

    N(["omrezja"],
      "Butalski policaj je bil na tečaju digitalne forenzike, na katerem so mu povedali, da naj v primeru kibernetskega napada zajame omrežni promet ter v forenzični laboratorij pošlje izvorne in ponorne IP-naslove paketov. "
      "Kibernetski napad se je v resnici zgodil in policaj je ročno poslal: izvorni naslov `1.2.3.4`, ponorni naslov `2001:1470:ff80::53:247`. Iz laboratorija so mu sporočili, da so poslani podatki napačni. Razložite, zakaj.",
      [P(1, "", [
           ("!Prvi naslov je IPv4, drugi IPv6.", "En paket ima oba naslova iste različice protokola IP, zato naslova ne moreta biti iz istega paketa."),
       ])]),

    N(["slika"],
      "Opišite konkretno operacijo, ki jo lažje naredite v vektorski grafiki kot v rastrski (točkovni) grafiki.",
      [P(1, "", [
           ("!Povečanje predmeta (npr. trikotnika) brez izgube kakovosti.", "Vektorska slika je opisana z geometrijskimi liki, zato se ob povečavi le na novo izriše; rastrska slika pa pri povečavi postane kockasta."),
       ])]),

    N(["splet"],
      "Kaj prikaže spletni brskalnik, ko dobi naslednjo kodo HTML?",
      [P(None, "", slika=koda('''
          <html>
          <head>
            <title>Rezultati Bober</title>
          </head>
          <body>
            <p>Prva tri mesta na šolskem tekmovanju Bober:</p>
            <table border="1">
              <tr>
                <td>1.<br>2.<br>3.</td>
                <td>Nika Velika<br>Mitja Lisica<br>Anej Kovač</td>
              </tr>
            </table>
          </body>
          </html>''')),
       P(1, "", [
           ("!Odstavek »Prva tri mesta na šolskem tekmovanju Bober:« in pod njim tabelo z robom z eno vrstico in dvema celicama.", "V levi celici so drug pod drugim 1., 2., 3., v desni Nika Velika, Mitja Lisica, Anej Kovač. Med imeni ni črt, ker so vsa v isti celici (ločena z `<br>`)."),
           ("@slika", R('<table border="1" style="border-collapse:collapse"><tr><td style="padding:2px 8px">1.<br>2.<br>3.</td><td style="padding:2px 8px">Nika Velika<br>Mitja Lisica<br>Anej Kovač</td></tr></table>')),
       ])]),

    N(["temeljni_pojmi"],
      "Šahovska deska ima 64 polj (8 vrst po 8 polj), od tega jih je polovica belih in polovica črnih.",
      [P(1, "Koliko bitov informacije dobimo, če izvemo, da figura stoji na črnem polju? Odgovor pojasnite z računom.", [
           ("p = 1/2", "Dve enako verjetni možnosti: črno ali belo polje."),
           ("!I = −log_{2}(1/2) = 1 bit", ""),
       ]),
       P(1, "Koliko bitov pa dobimo, če izvemo, v kateri vrsti je figura? Odgovor pojasnite z računom.", [
           ("p = 1/8", "Vrst je 8."),
           ("!I = −log_{2}(1/8) = 3 biti", ""),
       ])]),

    N(["druzbeni_vidiki", "omrezja"],
      "V Narodni banki Butale (NBB) so uvedli elektronsko poslovanje, ki omogoča nakazovanje denarja prek spleta. Komitent banki pošlje sporočilo, v katerem navede svoje uporabniško ime, geslo, znesek in prejemnika nakazila. Geslo morajo komitenti poslati v šifrirani obliki. "
      "Luka Kratkohlačnica želi Kozmijanu Buti nakazati 100 BUT, zato oblikuje sporočilo: `ime: lukak`, `geslo: <šifrirano geslo>`, `znesek: 100 BUT`, `prejemnik: Kozmijan Buta`.",
      [P(2, "Cefizlju je uspelo prestreči in prekopirati Lukovo sporočilo. Ali si z njim lahko kako pomaga, kljub temu da je geslo šifrirano? Odgovor utemeljite.", [
           ("!Da.", ""),
           (None, "Šifrirano geslo ostane veljavno, ne da bi ga Cefizelj poznal. V kopiji sporočila zamenja znesek in prejemnika s seboj in ga pošlje banki; banka misli, da nakazilo naroča Luka. Šifrirati bi bilo treba celotno sporočilo in zagotoviti njegovo celovitost."),
       ])]),

    N(["zgradba_racunalnika"],
      "CPE sestoji iz več enot, izmed katerih aritmetično-logična enota skrbi za operacije nad operandi.",
      [P(2, "Aritmetično-logična enota uporablja registre. Za kaj jih uporablja?", [
           ("!(1) za hranjenje operandov in (2) za shranjevanje rezultata operacije", "Registri so najhitrejši pomnilnik neposredno v CPE."),
       ])]),

    N(["programski_jezik"],
      "Programe, ki jih napišemo, lahko računalnik neposredno interpretira ali pa jih prevede in nato prevedene neposredno izvaja na procesorju.",
      [P(2, "Navedite primer, kdaj je za izvajanje programov interpreter oziroma tolmač boljši od prevajalnika. Svoj odgovor utemeljite.", [
           ("!Pri razvoju in testiranju programa (npr. pri učenju programiranja).", "Tolmač izvede program takoj, brez prevajanja, zato vsak popravek hitro preizkusimo; lahko tudi poganjamo posamezne ukaze."),
       ])]),

    N(["temeljni_pojmi", "zapis_podatkov", "komuniciranje"],
      "Učiteljica je pri informatiki na tablo napisala račun 1 + 1 = 10 in dijake vprašala, ali je rezultat pravilen. Peter je takoj odgovoril, da račun ni pravilen. Metka pa je odgovorila, da imamo za točen odgovor premalo podatkov.",
      [P(1, "Kateri podatek bi še potrebovali, da bi lahko nedvoumno odgovorili na vprašanje?", [
           ("!V katerem številskem sistemu so zapisana števila.", "V dvojiškem sistemu je 1 + 1 = 10 pravilno, v desetiškem ne."),
       ]),
       P(1, "Kaj je razlog, da sta si na podlagi istih podatkov ustvarila različni informaciji?", [
           ("!Različno predznanje.", "Informacija nastane, ko podatek razložimo s svojim znanjem."),
       ]),
       P(1, "Učiteljica je povabila Petrovo mamo na osebni razgovor. Napišite, v kakšno komunikacijsko razmerje spada razgovor med učiteljico in Petrovo mamo.", [
           ("!Individualno komuniciranje (ena oseba z eno osebo).", ""),
       ])]),

    N(["zgradba_racunalnika"],
      "Večina današnjih računalnikov je zgrajenih skladno z von Neumannovim modelom računalnika.",
      [P(1, "Narišite von Neumannov model računalnika.", [
           ("@koda", '''+-----------------------------+
|  CPE                        |
|  kontrolna enota            |
|  ALE + registri             |
+-----------------------------+
      |       vodila       |
+-----------+      +----------------+
| pomnilnik |      | vhodno-izhodni |
| (podatki  |      | sistem (V/I    |
| in program)|     | naprave)       |
+-----------+      +----------------+''', "CPE, pomnilnik in vhodno-izhodni sistem, povezani z vodili."),
       ]),
       P(2, "Opredelite funkcije posameznih enot modela.", [
           ("!CPE: izvaja ukaze in računa (kontrolna enota, ALE, registri).", ""),
           ("!Pomnilnik: hrani podatke in program (v istem pomnilniku).", ""),
           ("!Vhodno-izhodni sistem: omogoča priklop naprav (tipkovnica, zaslon, disk …).", "Za 2 točki morajo biti opredeljene vse tri enote."),
       ])]),

    N(["zvok", "zapis_podatkov"],
      "Kozmijan Buta ima v Butalah multimedijski studio. Za občinsko prireditev je posnel zvočni signal, kot ga prikazuje spodnji graf (napetost je v enotah 0,2 dV, torej 1 = 0,2 dV, 9 = 1,8 dV; čas v sekundah).",
      [P(None, "", slika=signal(ZVOK, y_max=9, oznaka_t="t [s]", oznaka_y="napetost [0,2 dV]", nivoji=True)),
       P(1, "Pomagajte Kozmijanu vzorčiti zvočni signal. Frekvenca vzorčenja naj bo 1 Hz. Vsaj koliko bitov potrebujemo za zapis vsakega vzorca?", [
           ("vrednosti od 0,2 do 1,8 dV → 9 različnih nivojev", ""),
           ("2^3 = 8 < 9 ≤ 16 = 2^4", ""),
           ("!4 biti", ""),
       ]),
       P(1, "Zapišite zaporedje vzorčenih bitov.", [
           ("1 Hz → en vzorec na sekundo", ""),
           ("3, 6, 9, 6, 1, 2, 6, 7, 5, 5, 5, 5", "Vrednosti v enotah 0,2 dV (RIC jih zapiše kot 30, 60, 90 …). Priznani so tudi 2 za peti, 6 za deseti in 4 za enajsti vzorec."),
           ("@slika", signal(ZVOK, y_max=9, oznaka_t="t [s]", oznaka_y="napetost [0,2 dV]", nivoji=True, vzorci=VZORCI)),
           ("!0011 0110 1001 0110 0001 0010 0110 0111 0101 0101 0101 0101", "Vsak vzorec zapišemo s 4 biti."),
       ]),
       P(1, "Kako lahko izboljšamo kakovost oziroma verodostojnost posnetka, ki ga dobimo z vzorčenjem?", [
           ("!Vzorčimo pogosteje (višja frekvenca vzorčenja) ali za vzorec uporabimo več bitov (natančnejši odčitek).", ""),
       ])]),

    N(["programiranje", "algoritem"],
      "V butalski trgovini s soljo zaposleni od ponedeljka do petka delajo natanko po 7 ur in ob sobotah natanko po 5 ur. Računovodkinja dobi ob koncu meseca za vsakega zaposlenega število ur, ki jih je opravil ta mesec. Iz števila opravljenih ur mora izračunati število dni, ko je zaposleni delal.",
      [P(4, "Pomagajte računovodkinji in napišite funkcijo `stevilo_delovnih_dni(st_ur)`, ki bo za podano število delovnih ur vrnila število delovnih dni.", [
           ("7 · dnevi + 5 · sobote = st_ur", "Iščemo celoštevilski rešitvi enačbe. V mesecu je največ 22 delavnikov in 5 sobot."),
           ("@koda", '''def stevilo_delovnih_dni(st_ur):
    for dnevi in range(0, 23):
        for sobote in range(0, 6):
            if dnevi * 7 + sobote * 5 == st_ur:
                return dnevi + sobote''', "Preizkusimo vse kombinacije. Če obstaja več rešitev, je dovolj najti eno."),
       ])]),

    N(["splet"],
      "Dana je drevesna struktura map, ki jo uporabljamo pri izdelavi spletne strani. Datoteka `index.html` je v mapi `tretja`.",
      [P(None, "", slika=koda('''
          C://
          └── prva
              ├── druga
              │   └── tretja
              │       └── cetrta
              ├── peta
              └── sesta''')),
       P(4, "V datoteki `index.html` uporabljamo sliko `fotka.jpg`. Za vsako od map prva, cetrta, peta in sesta zapišite odvisni (relativni) naslov slike, kot bi bil zapisan v datoteki `index.html`.", [
           ("tretja → .. (druga) → .. (prva)", ""),
           ("!prva: ../../fotka.jpg", ""),
           ("!cetrta: cetrta/fotka.jpg", "Podmapa mape tretja."),
           ("!peta: ../../peta/fotka.jpg", ""),
           ("!sesta: ../../sesta/fotka.jpg", ""),
       ]),
       P(1, "Tokrat zapišite absolutni naslov datoteke `fotka.jpg`, ki je v mapi tretja, kot bi ga zapisali v datoteko `index.html`.", [
           ("!C://prva/druga/tretja/fotka.jpg", "Absolutni naslov začne v korenu diska."),
       ])]),

    N(["zapis_podatkov", "programiranje"],
      "V Butalah so izumili nov način kodiranja števil. Na primer število 6_{10} = 110_{2} zakodirajo s tabelo `[12, 34, 16, 52, 42, 13]`. Elemente gledamo v parih od leve proti desni. "
      "Če je par urejen nepadajoče (prvo število je manjše ali enako drugemu), predstavlja vrednost 1, sicer 0. Tako 12, 34 predstavljata prvo 1, 16, 52 drugo 1 ter 42, 13 zadnjo 0.",
      [P(1, "Napišite tabelo E, ki kodira vrednost 14_{10}.", [
           ("14 = 1110_{2}", "Potrebujemo štiri pare: trije nepadajoči in zadnji padajoč."),
           ("!E = [35, 45, 7, 59, 43, 90, 20, 19]", "Možne so poljubne druge tabele s tem vzorcem."),
       ]),
       P(3, "Dopolnite funkcijo `Dekodiraj(A)`, ki kot parameter sprejme tabelo A in vrne zakodirano vrednost r. (Če ima tabela liho število elementov, naj vrne −1.)", [
           ("@koda", '''def Dekodiraj(A):
    if len(A) % 2 == 1:
        return -1
    else:
        r = 0
        i = 0
        while i < len(A):
            r = r * 2
            if A[i] <= A[i + 1]:
                r = r + 1
            i = i + 2
        return r''', "Kot pri pretvorbi iz dvojiškega zapisa: r pomnožimo z 2 in prištejemo naslednji bit."),
       ]),
       P(1, "Luka Kratkohlačnica je napisal program, ki v tabelo A doda 20 naključnih števil med 1 in 100, tabelo uredi naraščajoče z `A.sort()` in izpiše `Dekodiraj(A)`. Kaj izpiše njegova koda?", [
           ("10 parov, vsi urejeni nepadajoče → 1111111111_{2}", "V urejeni tabeli je vsak par nepadajoč."),
           ("!2^{10} − 1 = 1023", "Vedno, ne glede na naključna števila."),
       ], slika=koda('''
          import random
          A = []
          for i in range(20):
              n = random.randint(1, 101)
              A.append(n)
          A.sort()
          print(Dekodiraj(A))'''))]),
]

# ---------------------------------------------------------------- izpitna pola 2
MENI = '''
<div class="dropdown">
  <button class="gumb">Domov</button>
  <div class="content">
    <a href="{p}zacetek_poti.html">Začetek poti</a>
  </div>
</div>
<div class="dropdown">
  <button class="gumb">Znani v Butalah</button>
  <div class="content">
    <a href="{p}znani/kozmijan.html">Kozmijan Buta</a>
    <a href="{p}znani/fido.html">Fido Kljukec</a>
    <a href="{p}znani/francot.html">Francot Turkavidel</a>
    <a href="{p}znani/gregor.html">Gregor Brezhlačnice</a>
    <a href="{p}znani/lavdan.html">Lavdan Štimani</a>
  </div>
</div>
<div class="dropdown">
  <button class="gumb">Turistične znamenitosti</button>
  <div class="content">
    <a href="{p}turizem/pekarna/cenik.html">Butalska pekarna</a>
    <a href="{p}turizem/trgovina/sol.html">Butalska sol</a>
    <a href="{p}turizem/cerkev/oznanila.html">Butalska cerkev</a>
  </div>
</div>'''

POLA2 = [
    N(["splet"],
      "Dijaki v tepanjski šoli so pripravili Literarno pot po Butalah in okolici ter vse skupaj predstavili v spletnem sestavku. Pet skupin je predstavilo znane Butalce, preostale skupine pa turistične znamenitosti Butal. "
      "Vstopno stran v datoteki `zacetek_poti.html` je pripravil Peter Zmeda. Za sprehajanje med prispevki je uporabil spustne menije:",
      [P(None, "", slika=koda(MENI.format(p=""))),
       P(2, "Narišite strukturo map projekta Literarna pot po Butalah in okolici.", [
           (None, "Relativne poti v meniju povedo, kje so datoteke glede na zacetek_poti.html."),
           ("@koda", '''projekt
├── zacetek_poti.html
├── znani
│   ├── kozmijan.html … lavdan.html
└── turizem
    ├── pekarna
    ├── trgovina
    └── cerkev''', ""),
       ]),
       P(1, "Metka Hitra je pripravljala stran o Lavdanu Štimanem. V datoteko `lavdan.html` je preprosto skopirala spustni meni iz Petrove datoteke. Žal njena rešitev ni delovala. Zakaj?", [
           ("!Povezave so zapisane relativno glede na mapo projekt (kjer je zacetek_poti.html), lavdan.html pa je v mapi znani.", "Iz mape znani bi npr. `znani/fido.html` kazal na neobstoječo mapo znani/znani."),
       ]),
       P(2, "Pomagajte Metki in popravite kodo spustnega menija tako, da bo delovala za njeno stran.", [
           (None, "Vsem povezavam dodamo `../`, da najprej skočimo iz mape znani v mapo projekt."),
           ("@koda", MENI.format(p="../"), "Pri povezavah na druge znane Butalce bi zadoščalo tudi samo ime datoteke (npr. fido.html)."),
       ])]),

    N(["preglednice"],
      "Butalska pekarna bo vse izdelke eno uro pred zaprtjem prodajala po znižani ceni. V preglednici so redne cene zapisane v stolpcu D (Redna cena), popust (30 %) pa je vpisan v celico C2.",
      [P(None, "", slika=preglednica([["", "Popust:", "30 %", "", ""], ["", "", "", "", ""], ["", "", "", "", ""],
                                       ["", "**Pekovski izdelek**", "**Količina**", "**Redna cena**", "**Cena s popustom**"]] +
                                      [[""] + v + [""] for v in PEKARNA], prva=2)),
       P(2, "V celico E6 vpišite formulo za izračun cene s popustom tako, da jo lahko kopiramo po stolpcu navzdol.", [
           ("!=D6-D6*$C$2", "Popust je vedno v C2, zato ga zaklenemo z $; D6 ostane relativen. Enakovredno =D6*(1-$C$2)."),
       ]),
       P(1, "Pri naslavljanju celic v preglednicah uporabljamo absolutno in relativno naslavljanje. Katerega ste uporabili za rešitev zgornje naloge?", [
           ("!Oboje: relativno (D6) in absolutno ($C$2).", ""),
       ]),
       P(2, "V pekarni želijo imeti obe ceni natisnjeni na nalepko, v stolpcu F, v obliki »Redna cena 1,35 € (S popustom: 0,95 €)«. Napišite formulo za F6, ki jo bo mogoče kopirati navzdol. Cena s popustom naj bo zaokrožena na dve decimalki. "
            "Pomagate si lahko s funkcijama `CONCATENATE(del1; del2; …)`, ki stakne besedila ali vrednosti (npr. `=CONCATENATE(\"Redna cena \"; D6; \" €\")` vrne »Redna cena 1,35 €«), in `ROUND(število; št_števk)`, ki zaokroži število na št_števk decimalk.", [
           ("!=CONCATENATE(\"Redna cena \"; D6; \" €  (S popustom: \"; ROUND(E6; 2); \" €)\")", "Besedilo pišemo v narekovajih, vrednosti celic pa kot sklice."),
       ])]),

    N(["zapis_podatkov", "programiranje"],
      "Peter je na sprehodu po Butalah naletel na skupino mladih Butalcev, ki so se čudili rezultatu naslednjega programa, saj je izpisal `1e+16`:",
      [P(None, "", slika=koda('''
          def Sestej(a, b, k):
              for i in range(k):
                  a = a + b
              return a

          x = 1e+16
          y = 10000000
          print(Sestej(float(x), float(1), y))''')),
       P(2, "Pojasnite, zakaj so dobili ta izpis in ne resnične vsote x + y.", [
           ("!Realna števila so zapisana v plavajoči vejici z mantiso omejene natančnosti.", ""),
           (None, "Pri 10^16 je razmik med sosednjima predstavljivima številoma večji od 1 (približno 2), zato se 10^16 + 1 zaokroži nazaj na 10^16. Vsako prištevanje 1 se torej izgubi."),
       ]),
       P(1, "Ali bi se izpis kaj spremenil, če bi spremenili `y = 10000000` v `y = 1000000000000`? Utemeljite odgovor.", [
           ("!Ne.", "Ne glede na to, kolikokrat prištejemo 1, se a nikoli ne spremeni (program bi le dlje tekel)."),
       ]),
       P(2, "Peter je predlagal, da spremenijo funkcijo Sestej, tako da najprej sešteje vse b v novi spremenljivki r = 0 in na koncu vrne `a + r`. Kaj se izpiše sedaj in zakaj?", [
           ("r = 10^7", "Majhne vrednosti seštevamo, dokler so majhne, zato se ne izgubijo."),
           ("!1.000000001e+16", "Na koncu 10^16 + 10^7 je zapisljivo (to je razlika, ki jo mantisa še zazna)."),
       ], slika=koda('''
          def Sestej(a, b, k):
              r = 0
              for i in range(k):
                  r = r + b
              return a + r'''))]),

    N(["slika", "zapis_podatkov"],
      "Metka Hitra je z mobilnim telefonom posnela fotografijo butalske šole in v programu za obdelavo fotografij popravila osvetlitev in kontrast. Nato je sliko shranila v enem od možnih formatov za shranjevanje slik.",
      [P(2, "Med formati PNG, WAV, EXE, JPG, XLSX, GIF, PDF, MP3, BMP, DOCX in HTML označite tiste, v katerih bi Metka lahko shranila svojo sliko.", [
           ("!PNG, JPG, BMP (GIF se tudi prizna)", "WAV in MP3 sta zvok, EXE program, XLSX in DOCX dokumenta Officea, HTML spletna stran."),
       ]),
       P(2, "Napišite, v katerem od zgornjih formatov naj Metka shrani fotografijo, da bo primerna za izdelavo plakata velikosti A1. Utemeljite odgovor.", [
           ("!BMP", "Za tisk potrebujemo kakovostno sliko; BMP shrani sliko brez izgub (tudi PNG bi bil smiseln)."),
       ]),
       P(2, "Napišite, v katerem formatu naj Metka shrani fotografijo, da bo primerna za objavo na spletni strani. Utemeljite odgovor.", [
           ("!JPG", "Podpira veliko barv (primeren za fotografije) in z izgubnim stiskanjem da majhno datoteko, ki se hitro naloži."),
       ]),
       P(1, "Metka je Petru Zmedi povedala, da je barvna globina njene slike 24 bitov. Kaj lahko Peter sklepa iz tega podatka?", [
           ("!Slika lahko prikaže 2^{24} ≈ 16,7 milijona barv.", "Vsaka točka je zapisana s 24 biti (po 8 bitov za R, G in B)."),
       ]),
       P(1, "Koliko prostora na disku bo zasedla datoteka Metkine slike velikosti 1024 × 768 v rastrski grafiki, če je shranjena v nestisnjeni obliki?", [
           ("1024 · 768 = 786 432 točk", ""),
           ("24 bitov = 3 bajti na točko", ""),
           ("!786 432 · 3 B = 2 359 296 B ≈ 2,25 MiB", ""),
       ]),
       P(1, "Na spletno stran bo Metka dodala tudi logotip šole, ki je izdelan v treh barvah. Napišite, v katerem formatu naj ga shrani, da bo zasedel kar najmanj prostora.", [
           ("!GIF (ali PNG)", "Z malo barvami zadošča paleta, stiskanje brez izgub pa velike enobarvne ploskve zapiše zelo kratko."),
       ])]),

    N(["odlocanje"],
      "Dani so trije realni odločitveni problemi: (1) izbira maturitetnega predmeta; (2) nakup novega avtomobila za družino s tremi otroki; (3) izbira domače živali za družino s tremi otroki, od katerih je en alergičen na živalske dlake, drugi pa na perje, živijo v 6. nadstropju stolpnice. "
      "Izberite si enega od problemov. Spodnje rešitve so primer za problem 3; možne so tudi druge smiselne rešitve.",
      [P(1, "Določite tri najpomembnejše cilje odločanja.", [
           ("!Žival ne ogroža zdravja otrok; primerna je za stanovanje v 6. nadstropju; nakup in oskrba sta cenovno sprejemljiva.", ""),
       ]),
       P(2, "Določite vsaj pet kriterijev.", [
           ("!dlaka, perje, potreben prostor, potreba po sprehodih, nakupna cena, stroški oskrbe", "Za 2 točki vsaj pet smiselnih kriterijev."),
       ]),
       P(2, "Kriterije strukturirajte in narišite drevo kriterijev.", [
           ("@koda", '''Primernost živali
├── Zdravje
│   ├── Dlaka
│   └── Perje
├── Bivanje
│   ├── Prostor
│   └── Sprehodi
└── Stroški
    ├── Nakup
    └── Oskrba''', "Osnovne kriterije združimo v sestavljene po ciljih."),
       ]),
       P(1, "Določite vsaj en izločitveni kriterij.", [
           ("!Zdravje (dlaka oziroma perje)", "Žival z dlako ali perjem ne pride v poštev ne glede na druge lastnosti."),
       ]),
       P(1, "Določite merske lestvice za tiste kriterije, s katerimi boste za izbrani kriterij dokazovali, da je izločitveni.", [
           ("!Dlaka: {ima, nima}; Perje: {ima, nima}; Zdravje: {neprimerno, primerno}; Primernost: {neprimerna, sprejemljiva, dobra, odlična}", "Nadrejeni kriterij ima vsaj eno vrednost več kot podrejeni."),
       ]),
       P(2, "S tabelo (oz. tabelami) odločitvenih pravil pokažite, da je določen kriterij res izločitveni.", [
           ("@slika", tabela(["Dlaka", "Perje", "Zdravje"], [["ima", "*", "neprimerno"], ["*", "ima", "neprimerno"], ["nima", "nima", "primerno"]])),
           ("@slika", tabela(["Zdravje", "Bivanje", "Stroški", "Primernost"], [["neprimerno", "*", "*", "neprimerna"], ["primerno", "…", "…", "sprejemljiva … odlična"]])),
           ("!Če je Zdravje neprimerno, je žival neprimerna pri vseh vrednostih ostalih kriterijev (*).", ""),
       ]),
       P(1, "Kako lahko povečate občutljivost odločitvenega modela?", [
           ("!Povečamo število vrednosti na merskih lestvicah kriterijev.", "Model potem loči več razlik med variantami."),
       ])]),

    N(["programiranje"],
      "Butalci so pripravili tekmovanje v preskakovanju ovir, na katerem je tekmovalo 15 konj. Časi (v sekundah) so zapisani v tabeli `rezultati` (čas 105 s je dosegel prvi konj, 102 s drugi itn.):\n\n"
      "`rezultati = [105, 102, 108, 106, 110, 109, 106, 107, 103, 112, 108, 113, 120, 111, 115]`",
      [P(1, "Kakšen rezultat je dosegel najhitrejši konj?", [
           ("!102 s", "Najmanjši čas (drugi konj)."),
       ]),
       P(1, "Pritožbena komisija je zmagovalnemu konju dodala 6 sekund. Zapišite stavek, ki ustrezno spremeni končni rezultat kaznovanega konja v tabeli rezultati.", [
           ("!rezultati[1] = rezultati[1] + 6", "Zmagovalec je drugi konj, indeks 1."),
       ]),
       P(2, "Napišite funkcijo `povprecje(rezultati)`, ki bo izračunala in vrnila povprečni čas. Rešitev ne sme biti odvisna od vrednosti 15.", [
           ("@koda", '''def povprecje(rezultati):
    vsota = 0
    for i in range(len(rezultati)):
        vsota = vsota + rezultati[i]
    return vsota / len(rezultati)''', "len(rezultati) namesto 15."),
       ]),
       P(1, "Zapišite program, ki izpiše povprečni čas, zaokrožen na desetinko sekunde. Uporabite lahko `round(stevilo, decimalke)`.", [
           ("!print(round(povprecje(rezultati), 1))", ""),
       ]),
       P(1, "V drugi krog se uvrstijo konji, ki so tekmovanje končali v dovoljenem času 1 minute in 50 sekund. Koliko je takšnih konj?", [
           ("1 min 50 s = 110 s", ""),
           ("105, 102, 108, 106, 110, 109, 106, 107, 103, 108", "Časi do vključno 110 s (pred kaznijo)."),
           ("!10", ""),
       ]),
       P(3, "Napišite funkcijo `uvrsceni(rezultati, dovoljen_cas)`, ki bo vrnila, koliko konj je tekmovanje končalo v dovoljenem času.", [
           ("@koda", '''def uvrsceni(rezultati, dovoljen_cas):
    uvrscenih = 0
    for i in range(len(rezultati)):
        if rezultati[i] <= dovoljen_cas:
            uvrscenih = uvrscenih + 1
    return uvrscenih''', "Z <= štejemo tudi konja s točno 110 s, kot pri prejšnjem vprašanju."),
       ]),
       P(1, "Zapišite program, ki izpiše skupno število konj in število konj, uvrščenih v drugi krog, ločeni z vejico in presledkom.", [
           ("!print(str(len(rezultati)) + \", \" + str(uvrsceni(rezultati, 1 * 60 + 50)))", ""),
       ])]),
]
