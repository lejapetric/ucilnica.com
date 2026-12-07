LETO, ROK, IZVEDBA, DATUM = 2024, "jesenski", 2, "četrtek, 29. avgust 2024"
RIC = {
    1: "https://www.ric.si/mma/M242-451-2-1.pdf/2025040611044488/?m=1743930284",
    2: "https://www.ric.si/mma/M242-451-2-2.pdf/2025040611044499/?m=1743930284",
    "ocenjevanje": "https://www.ric.si/mma/M242-451-2-3.pdf/2025040611085421/?m=1743930534",
}

ARTIKLI = preglednica([
    ["", "", "**DDV:**", "", "8,90 %", "", "**Rok uporabe:**", 8],
    ["", "", "**Marža:**", "", "25 %", "", "", ""],
    ["", "", "", "", "", "", "", ""],
    ["", "**Koda artikla**", "**Naziv artikla**", "**Rok uporabe**", "**Proizvodna cena**", "**Prodajna cena**", "**Nova koda artikla**", "**Izpis nove kode artikla**"],
    ["", "M0062", "Ovseni kosmiči", 12, "0,74 €", "", "", ""],
    ["", "M0057", "Ajdova kaša", 10, "0,91 €", "", "", ""],
    ["", "R0048", "Pirini napihnjenci", 8, "1,18 €", "", "", ""],
    ["", "F8101", "Proso", 9, "1,25 €", "", "", ""],
    ["", "T0605", "Indijski oreščki", 6, "2,86 €", "", "", ""],
    ["", "T0604", "Basmati riž", 10, "0,78 €", "", "", ""],
    ["", "T0306", "Dimljen tofu", 3, "2,25 €", "", "", ""],
], prva=2)

POLA1 = [
    N(["komuniciranje", "zapis_podatkov"],
      "Digitalne naprave si izmenjujejo podatkovne pakete iz ničel in enic. Pri prenosu lahko pride do napake, ko se kakšna enica spremeni v ničlo ali nasprotno. "
      "Najpreprostejša zaščita, ki omogoča zaznavo takšnih sprememb, je paritetna vsota – vsota ničel in enic po modulu dve. Na primer: paritetna vsota 100110110101 je 1, paritetna vsota 100110110111 pa 0.\n\n"
      "Čim splošneje opišite primer napake v paketu, ki je s pomočjo paritetne vsote ne moremo zaznati.",
      [P(1, "", [
           ("!Če se spremeni sodo število bitov (npr. dva).", "Vsaka sprememba bita obrne paritetno vsoto; dve spremembi jo obrneta nazaj, zato se vsota ne spremeni."),
       ])]),

    N(["zapis_podatkov"],
      "V butalski šoli so se učili o številskih sistemih. Števke so po velikosti 0, 1 in naprej do 9; če je števk premalo, nadaljujemo z A, B in tako naprej po abecedi. "
      "Napišite, katero je najmanjše desetiško število, ki je v neznanem številskem sistemu zapisano kot 5A. Utemeljite odgovor.",
      [P(1, "", [
           ("A = 10 → osnova vsaj 11", "Števka mora biti manjša od osnove; manjša osnova da manjše število."),
           ("5A_{11} = 5 · 11 + 10", ""),
           ("!65", ""),
       ])]),

    N(["splet"],
      "Na sliki je prikazana drevesna struktura map, ki jo uporabljamo pri izdelavi spletne strani. Kje vse je lahko datoteka s spletno stranjo, če je v njej naslov stilne predloge zapisan kot `../static/style.css`?",
      [P(None, "", slika=koda('''
          projekt
          ├── app
          │   └── css
          └── static''')),
       P(1, "", [
           ("../ = projekt", "Mapa static je v mapi projekt, zato mora biti stran v mapi, katere nadrejena mapa je projekt."),
           ("!B ali D (v mapi app ali v mapi static)", ""),
       ], slika=izbire("`projekt`", "`app`", "`css`", "`static`"))]),

    N(["slika", "zapis_podatkov"],
      "Peter Zmeda ima USB-ključek velikosti 1 MiB, na katerem bi rad shranil črno-belo sliko velikosti 1024 × 768 slikovnih točk. Za zapis sivine uporablja 16 bitov na slikovno točko. "
      "Ali lahko Peter zapiše sliko na USB-ključek v nestisnjeni obliki? Utemeljite odgovor.",
      [P(1, "", [
           ("1024 · 768 · 2 B = 1 572 864 B = 1,5 MiB", "16 bitov = 2 bajta; 1 MiB = 1 048 576 B."),
           ("!Ne, 1,5 MiB > 1 MiB.", ""),
       ])]),

    N(["slika", "zapis_podatkov"],
      "Peter je narisal črno-belo sliko velikosti 521 535 488 slikovnih pik in jo v nestisnjeni obliki, brez dodatnih metapodatkov, shranil v datoteko »mojaslika.bmp«. Katero velikost datoteke je dobil?",
      [P(1, "", [
           ("1 bit na piko (črna ali bela)", ""),
           ("521 535 488 / 8 = 65 191 936 B", ""),
           ("65 191 936 / 1024 = 63 664 KiB", ""),
           ("!A", ""),
       ], slika=izbire("63664 KiB", "65,19 MiB", "5,21 GiB"))]),

    N(["omrezja"],
      "Podatke na internetu prenašamo v paketih, ki so omejeno dolgi. Protokol TCP zagotovi, da so podatki dostavljeni od pošiljatelja do prejemnika v istem zaporedju, kot so bili poslani. To doseže v dveh korakih.",
      [P(1, "V prvem koraku mora protokol TCP podatke, ki so lahko poljubno dolgi, poslati po paketnem IP-omrežju. Kako to naredi?", [
           ("!Podatke razdeli na manjše dele (segmente), od katerih vsakega pošlje v svojem IP-paketu.", ""),
       ]),
       P(1, "V drugem koraku mora protokol TCP zagotoviti isti vrstni red prejemniku dostavljenih podatkov. Kako to naredi?", [
           ("!Segmente oštevilči; prejemnik jih po zaporednih številkah uredi v prvotni vrstni red.", "Paketi lahko potujejo po različnih poteh in prispejo pomešani."),
       ])]),

    N(["omrezja", "temeljni_pojmi"],
      "V lokalnem omrežju butalske občine so nameščena štiri stikala (angl. switch). Vsako stikalo ima 28 izhodnih UTP-vtičnic. Ena izmed vtičnic se je pokvarila.",
      [P(1, "Najmanj koliko bitov je dolgo sporočilo sistemskemu administratorju, ki opisuje, katera izmed UTP-vtičnic ne deluje?", [
           ("4 · 28 = 112 vtičnic", ""),
           ("2^6 = 64 < 112 ≤ 128 = 2^7", ""),
           ("!7 bitov", ""),
       ]),
       P(1, "Najmanj koliko bitov je dolgo sporočilo, ki opisuje, na katerem stikalu je nedelujoča vtičnica?", [
           ("!2 bita", "Štiri stikala: log_{2} 4 = 2."),
       ])]),

    N(["omrezja"],
      "V omrežjih uporabljamo različne naslove. Spodaj je napisanih osem naslovov, vendar so nekateri napisani napačno.",
      [P(2, "Naslove v srednjem stolpcu povežite z ustrezno plastjo (levo) in ustreznim imenom protokola (desno). Plasti: povezavna, mrežna, prenosna. Protokoli: Ethernet (MAC), IPv4, IPv5, IPv6. "
            "Naslovi: `1.2.3.4.5`, `1a-2b-3c-4d-5e-6f-ff`, `4.3.2.31`, `AAAA::4860::8888`, `1g-2b-3c-4d-5e-6f`, `B:4860:EEEE::1`, `ff-00-1a-2b-3c-4d`, `2001:0000:4860:fff0:8888:1KKK:0000:EEEE`.", [
           (None, "Najprej izločimo napačne: 1.2.3.4.5 ima 5 bajtov, 1a-…-ff 7 bajtov, AAAA::4860::8888 dvakrat ::, 1g in 1KKK vsebujeta nešestnajstiške znake."),
           ("!4.3.2.31: mrežna plast, IPv4", "Štiri desetiška števila 0–255."),
           ("!B:4860:EEEE::1: mrežna plast, IPv6", "Šestnajstiške skupine z enim ::."),
           ("!ff-00-1a-2b-3c-4d: povezavna plast, Ethernet (MAC)", "Šest bajtov."),
           (None, "Prenosna plast in IPv5 ostaneta brez naslova (na prenosni plasti so naslovi vrata)."),
       ])]),

    N(["programiranje"],
      "Pri programiranju pogosto uporabljamo spremenljivke, ki hranijo vrednosti, ki se lahko spreminjajo med izvajanjem programa.",
      [P(None, "", slika=koda('''
          x = 41
          y = 7
          z = 0
          while x > 0:
              x = x - y
              z = z + 1
          x = x * (y - z)''')),
       P(2, "Kako se spreminja vrednost spremenljivke x med izvajanjem programa?", [
           ("41 → 34 → 27 → 20 → 13 → 6 → −1", "Šestkrat odštejemo 7, z je takrat 6."),
           ("x = −1 · (7 − 6) = −1", ""),
           ("!41, 34, 27, 20, 13, 6, −1, −1", ""),
       ])]),

    N(["komuniciranje"],
      "Vsak proces komuniciranja je sestavljen iz več osnovnih elementov.",
      [P(1, "Izberite si primer komuniciranja, ki vsebuje šest osnovnih elementov komuniciranja.", [
           ("!Telefonski pogovor.", ""),
       ]),
       P(2, "Ob primeru komuniciranja iz prejšnjega vprašanja opredelite, kaj je vsak od osnovnih elementov.", [
           ("!oddajnik: kdor govori; prejemnik: kdor posluša; sporočilo: govor prvega; povratna zveza: odgovor drugega; šum: motnje na zvezi; medij (kanal): telefonska povezava", "Za 2 točki pet ali šest elementov."),
       ])]),

    N(["druzbeni_vidiki", "omrezja"],
      "Varnost v omrežju pomeni, da so uporabniki zaščiteni pred drugimi uporabniki in da jih informacijski sistemi ustrezno prepoznajo. Pri tem pogosto naletimo na pojme avtentikacija, avtorizacija in identifikacija.",
      [P(2, "Vsakemu opisu pripišite ustrezen pojem: (a) ugotavljanje pristnosti identitete; (b) določitev ravni pravic uporabnika; (c) predstavitev identitete v okolju drugim.", [
           ("!(a) avtentikacija (overovitev), (b) avtorizacija, (c) identifikacija", "Najprej povemo, kdo smo (identifikacija), sistem to preveri (avtentikacija) in nam dodeli pravice (avtorizacija)."),
       ]),
       P(1, "Kam spada varnostni način preverjanje v dveh korakih ali dvofaktorska verifikacija?", [
           ("!B", "Gre za dodatno preverjanje pristnosti identitete."),
       ], slika=izbire("Identifikacija.", "Avtentikacija.", "Avtorizacija."))]),

    N(["temeljni_pojmi", "slika", "pisna"],
      "Peter je na vrhu gore fotografiral zanimiv prizor. Prijateljici Metki je poslal fotografijo prek socialnega omrežja, dedku, ki zna prebirati le sporočila SMS, pa je poslal sporočilo: »Na vrhu gore je na kamnu počival črn ptič z rumenim kljunom in gledal v modro nebo.«",
      [P(None, "", slika=opis("Fotografija črnega ptiča z rumenim kljunom na kamnu pred modrim nebom.")),
       P(2, "Poimenujte in opišite, kakšen način predstavitve informacije je dobila Metka in kakšen Petrov dedek, pri čemer naj vaš odgovor izpostavi različnost oblike informacije.", [
           ("!Metka: slikovna predstavitev, posnetek realnosti, kot jo je videl Peter.", ""),
           ("!Dedek: pisna (besedilna) predstavitev, opis realnosti z Petrovimi besedami.", "Opis je izbor podatkov, ki se je Petru zdel pomemben."),
       ]),
       P(1, "Petrov dedek je zagotovo dobil slabšo predstavitev informacije kot Metka. Kaj bi moral narediti Peter, da bi za dedka izboljšal predstavitev?", [
           ("!Opis bi moral vsebovati več podatkov (podrobnosti o prizoru).", ""),
       ])]),

    N(["programska_oprema", "strojna_oprema"],
      "Pomembno opravilo računalnika je, da so zunanje naprave, ki so priključene nanj, dostopne za aplikacije. Uporabnik na primer pričakuje, da bo lahko uporabljal tiskalnik, ki ga je priključil na računalnik.",
      [P(1, "Na Petrovem računalniku hkrati tečeta dva programa, ki tiskata vsak svoj dokument. V izpisu tiskalnika je pomešano besedilo iz obeh dokumentov. V katerem delu programske opreme je prišlo do napake in zakaj?", [
           ("!V operacijskem sistemu.", "Operacijski sistem dodeljuje vire (tiskalnik) aplikacijam; očitno ga je hkrati dodelil dvema."),
       ]),
       P(1, "Del programske opreme, ki skrbi za neposredno komunikacijo s tiskalnikom, je gonilnik. Peter je tiskalnik znamke GO zamenjal s tiskalnikom IR in moral zamenjati tudi gonilnik. Zakaj?", [
           ("!Tiskalnik drugega proizvajalca uporablja drug protokol (ukaze) za komuniciranje.", ""),
       ]),
       P(2, "Peter je slišal za datoteke po standardu PDF in PostScript. Ali mu lahko znanje o standardih pomaga pri nakupu naslednjega tiskalnika? Kako? Utemeljite odgovor.", [
           ("!Da: kupi tiskalnik, ki razume enega od standardov (npr. PostScript ali PDF).", "Tak tiskalnik sprejme dokument v standardnem zapisu, zato ob menjavi ne potrebuje posebnega gonilnika."),
       ])]),

    N(["omrezja"],
      "Peter Zmeda se je pri informatiki učil, da si naprave v omrežju podatke izmenjujejo z uporabo različnih protokolov, ki so razdeljeni v plasti zaradi boljše modularnosti.",
      [P(3, "Navedite po en protokol v treh različnih plasteh in zapišite, čemu je namenjen (kakšno storitev ponuja).", [
           ("!mrežna plast: IP (IPv4), prenos paketa do naslovnika po najboljših močeh", ""),
           ("!prenosna plast: TCP, zanesljiva dostava v istem vrstnem redu", ""),
           ("!aplikacijska plast: FTP, prenos datotek in pregledovanje oddaljenih map", "Sprejemljivi so tudi drugi (Ethernet, UDP, HTTP, DNS …)."),
       ]),
       P(1, "Za dostop do virov v omrežju potrebujemo nedvoumen naslov, na primer URL `ftp://ftp.arnes.si:12345/ubuntu/ubuntu-22.04.2-lts-arm64.img`. Del naslova so tudi vrata **12345**. Za katero plast gre in čemu so namenjena vrata?", [
           ("!Vrata so naslov na prenosni plasti: določajo proces (program) na napravi, ki ponuja vir.", "Tako paket, ki pride na napravo, nedvoumno dostavimo pravemu procesu."),
       ]),
       P(1, "Peter se je spomnil, da naslovi URL navadno sploh nimajo vrat. Zakaj?", [
           ("!Za standardne protokole so vrata vnaprej določena, zato jih lahko izpustimo.", "Npr. 80 za HTTP, 443 za HTTPS, 21 za FTP, 22 za SSH."),
       ])]),

    N(["splet"],
      "Vzgojiteljica Tinka želi izdelati spletno stran `index.html` za vrtčevsko skupino VEVERIČKE. V zavihku brskalnika naj se prikaže naslov VEVERIČKE. Stran želi shraniti v mapi `splet`, ki je tako kot mapa `izdelki` podmapa mape `vrtec`. "
      "Na vrhu strani naj bo naslov *Likovni izdelki skupine VEVERIČKE*. Na strani naj bodo v obliki seznama prikazana imena otrok (Ana, Urh, Jaka …), od vsakega imena pa povezava na stran z otrokovimi izdelki. "
      "Vse strani z izdelki so v mapi `izdelki`: Anini na `ana.html`, Urhovi na `urh.html` in tako naprej.",
      [P(5, "Dopolnite kodo HTML (podani so le elementi `<html>`, `<head>` in `<body>`) z ustreznimi ukazi.", [
           ("@koda", '''<html>
<head>
  <title>VEVERIČKE</title>
</head>
<body>
  <h1>Likovni izdelki skupine VEVERIČKE</h1>
  <ul>
    <li><a href="../izdelki/ana.html">Ana</a></li>
    <li><a href="../izdelki/urh.html">Urh</a></li>
    <li><a href="../izdelki/jaka.html">Jaka</a></li>
  </ul>
</body>
</html>''', "Točke: title v glavi, naslov h1, seznam ul/li, povezave a, pravilen relativni naslov ../izdelki/… (iz mape splet gremo v vrtec in nato v izdelki)."),
       ])]),
]

# ---------------------------------------------------------------- izpitna pola 2
POLA2 = [
    N(["baze"],
      "Človek nenehno zaznava stvarno okolico. Posamezni deli okolice se posebej vtisnejo v spomin; te elemente imenujemo entitete. Da bi v entitetni množici lahko razlikovali vsako posamezno entiteto, moramo imeti v spominu nekaj lastnosti ali atributov, ki predstavnika entitete delajo edinstvenega.",
      [P(None, "", slika=opis("Fotografija mestne ulice s stavbami, drevesi, ljudmi in vozili.")),
       P(2, "Na sliki je upodobljena realna okolica, sestavljena iz entitet z različnimi atributi. Smiselno določite tri entitete.", [
           ("!stavba, drevo, oseba (ali vozilo)", ""),
       ]),
       P(2, "Za vsako od prej naštetih entitet določite po tri atribute.", [
           ("!stavba: višina, hišna številka, število oken", ""),
           ("!drevo: vrsta, višina, debelina debla", ""),
           ("!oseba: ime, višina, spol (vozilo: tip, letnik, registrska številka)", ""),
       ]),
       P(1, "Kako rešimo težavo, do katere pride, če imata dva ali več predstavnikov entitete vse vrednosti atributov enake?", [
           ("!Dodamo atribut, ki nedvoumno loči predstavnike (primarni ključ, npr. id).", ""),
       ])]),

    N(["omrezja", "zapis_podatkov"],
      "Butalska občina je postavila novo lokalno omrežje z osmimi stikali, od katerih ima vsako 24 UTP-priključkov. Lavdon Štimani je predlagal, da vsakemu priključku dodelijo enolično številsko oznako oblike:\n\n"
      "<številka stikala> + 8 · <številka UTP-priključka na stikalu>\n\n"
      "Stikala so oštevilčena od 0 do 7, priključki od 0 do 23.",
      [P(1, "O katerem UTP-priključku govorimo, če je označen s številko 83? Utemeljite odgovor.", [
           ("83 = 3 + 8 · 10", "Ostanek pri deljenju z 8 je številka stikala, količnik številka priključka."),
           ("!stikalo 3, priključek 10", ""),
       ]),
       P(1, "Na petem stikalu se je pokvaril sedemnajsti UTP-priključek. Kakšno oznako ima?", [
           ("peto stikalo = 4, sedemnajsti priključek = 16", "Štejemo od 0."),
           ("!4 + 8 · 16 = 132", ""),
       ]),
       P(1, "Koliko bitov potrebujemo za enolično označevanje UTP-priključkov? Utemeljite odgovor.", [
           ("največja oznaka: 7 + 8 · 23 = 191", ""),
           ("!8 bitov (2^8 = 256 > 191)", ""),
       ]),
       P(1, "Ali je mogoče enolično označevati UTP-priključke z manj biti? Utemeljite odgovor.", [
           ("!Ne: priključkov je 8 · 24 = 192 > 128 = 2^7.", ""),
       ]),
       P(1, "Župan je zapovedal postaviti še tri stikala (skupaj 11). Lavdon predlaga, da se številke priključkov množijo z 11, številke stikal pa so od 0 do 10. Ali je mogoče oznako zapisati z manj biti, kot če uporabimo Lavdonov obrazec? Utemeljite odgovor.", [
           ("največja oznaka: 10 + 11 · 23 = 263 → 9 bitov", ""),
           ("!Ne: priključkov je 11 · 24 = 264 > 256, zato potrebujemo vsaj 9 bitov.", ""),
       ])]),

    N(["slika", "zapis_podatkov"],
      "Peter je s fotoaparatom slikal drevo pred hišo. Izbral je format RAW z ločljivostjo 4000 × 3000 točk. Ko je želel sliko poslati Metki po e-pošti, je bila e-pošta zavrnjena, ker je priponka presegala dovoljeno velikost 25 MiB.",
      [P(1, "Pomagajte Petru izračunati velikost datoteke s sliko, če je vsaka točka zapisana s 24 biti.", [
           ("4000 · 3000 · 3 B = 36 000 000 B", ""),
           ("!36 000 000 / 2^{20} ≈ 34,33 MiB > 25 MiB", ""),
       ]),
       P(2, "Na podlagi izračuna dajte Petru dva bistveno različna predloga, kaj naj naredi, da bo Metki lahko poslal sliko v formatu RAW in v enem kosu. Svoja predloga utemeljite.", [
           ("!1. Zmanjša ločljivost: število točk ≤ 25 · 2^{20} · 8 / 24 ≈ 8,7 milijona (npr. 3400 × 2550).", ""),
           ("!2. Zmanjša bitno globino: ≤ 25 · 2^{20} · 8 / 12 000 000 ≈ 17,5 bita, torej npr. 16 bitov.", ""),
       ]),
       P(1, "Peter je drevo ponovno slikal z enako ločljivostjo in bitno globino, a v formatu JPEG. Sliko je sedaj lahko poslal. Pojasnite, zakaj.", [
           ("!JPEG uporablja izgubno stiskanje, zato je datoteka bistveno manjša.", ""),
       ]),
       P(1, "Metka je primerjala prejeti sliki (pomanjšano RAW in JPEG). Zdi se ji, da je slika JPEG najboljša. Ali je to možno? Utemeljite odgovor.", [
           ("!Da.", "Zmanjšanje ločljivosti ali bitne globine kakovost poslabša bolj kot izgubno stiskanje JPEG, ki odstrani predvsem podrobnosti, ki jih oko slabo zazna."),
       ])]),

    N(["programiranje", "algoritem"],
      "Peter Zmeda je ob hiši zgradil pameten rezervoar za deževnico. Senzorji vsako minuto odčitajo prostornino vode. Če se prostornina v zadnjih petih minutah poveča za kritično vrednost (20 litrov) ali več, se sproži alarm in izpiše sporočilo, da so možne poplave.",
      [P(2, "Senzorji so odčitali prostornine (v litrih) po minutah 0 do 10: 1, 14, 15, 16, 18, 21, 22, 23, 36, 37, 39. Kdaj vse se je sprožil alarm?", [
           ("minuta 5: 21 − 1 = 20", "Primerjamo z vrednostmi v zadnjih petih minutah."),
           ("minuta 8: 36 − 16 = 20 (glede na minuto 3)", "Pri ostalih minutah je razlika manjša od 20 (npr. minuta 9: 37 − 18 = 19)."),
           ("!Po 5. in po 8. minuti.", ""),
       ]),
       P(3, "Napišite funkcijo `monitor(podatki)`, ki bo sprožila alarm in izpisala ustrezno sporočilo, če se prostornina v zadnjih petih minutah poveča za kritično vrednost ali več. Za sprožitev alarma uporabite funkcijo `start_alarm()`.", [
           ("@koda", '''podatki = [1, 14, 15, 16, 18, 21, 22, 23, 36, 37, 39]

def monitor(podatki):
    kriticna_vrednost = 20
    for i in range(1, len(podatki)):
        for j in range(max(0, i - 5), i):      # zadnjih 5 minut
            if podatki[i] - podatki[j] >= kriticna_vrednost:
                start_alarm()
                print("Minuta:", i, "=> možna poplava")
                break''', "Za vsako minuto pregledamo največ pet prejšnjih meritev; break prepreči večkraten alarm v isti minuti."),
       ]),
       P(None, "Peter je v rezervoar vgradil črpalko, ki izčrpa 3 litre vode na minuto. Senzorji so nato po minutah 0 do 12 odčitali: 1, 4, 5, 7, 8, 12, 10, 9, 7, 10, 11, 14, 16."),
       P(2, "Kdaj se je črpalka zagotovo prižgala? Utemeljite odgovor.", [
           ("!Od konca 5. do konca 8. minute.", "Takrat se je prostornina zmanjševala (12 → 10 → 9 → 7 L), kar je mogoče le s črpanjem."),
       ]),
       P(2, "Najmanj koliko vode je izčrpala črpalka? Utemeljite odgovor.", [
           ("12 L − 7 L = 5 L", "Najmanj toliko, saj je med črpanjem lahko še pritekalo."),
           ("!vsaj 5 litrov", ""),
       ])]),

    N(["zapis_podatkov", "programiranje"],
      "Časovne podatke lahko predstavimo kot zaporedje številskih vrednosti. Absolutna časovna vrsta vsebuje izmerjene vrednosti, relativna pa razlike od prejšnje vrednosti, pri čemer je prva vrednost enaka prvi absolutni.",
      [P(2, "Dopolnite relativno časovno vrsto za absolutno vrsto 55, 41, 56, 25, 63, 54, 71, 90 (začetek relativne: 55, −14, 15, −31).", [
           ("63 − 25 = 38, 54 − 63 = −9, 71 − 54 = 17, 90 − 71 = 19", ""),
           ("!55, −14, 15, −31, 38, −9, 17, 19", ""),
       ]),
       P(3, "Napišite funkcijo `izpis_rel_vrednosti(tabela)`, ki bo izpisala relativne vrednosti za absolutno časovno vrsto v tabeli.", [
           ("@koda", '''def izpis_rel_vrednosti(tabela):
    print(tabela[0])                     # prva ostane enaka
    for i in range(1, len(tabela)):
        print(tabela[i] - tabela[i - 1])''', ""),
       ]),
       P(3, "Najbolj levi bit pomeni predznak, preostali biti pa vrednost (pri 8 bitih je 1 = 00000001, −1 = 10000001). Zapišite v tem 8-bitnem zapisu števila 98, 131 in −56.", [
           ("!98 = 01100010", "98 = 64 + 32 + 2"),
           ("!131: ni mogoče zapisati", "S 7 biti za vrednost je največje število 127."),
           ("!−56 = 10111000", "56 = 32 + 16 + 8 = 0111000, spredaj predznak 1."),
       ]),
       P(2, "Števila v časovni vrsti so predstavljena s 16-bitnim zapisom s predznakom. Obseg pomeni razliko med največjo in najmanjšo vrednostjo. Kateri od obeh zapisov (absolutni ali relativni) ima večji obseg? Utemeljite odgovor.", [
           ("!Relativni.", "Razlike so lahko pozitivne in negativne in so lahko do dvakrat večje od razpona absolutnih vrednosti (v primeru: absolutne 25–90, obseg 65; relativne −31–55, obseg 86)."),
       ])]),

    N(["preglednice"],
      "V Butalah so odprli trgovino z izdelki za zdravo prehrano. Lastnica Marička si je izdelala spodnjo preglednico s seznamom artiklov.",
      [P(None, "", slika=ARTIKLI),
       P(None, "Pomagate si lahko s funkcijami `MID(besedilo; zacetek; stevilo)` (npr. `=MID(\"avtomehanik\"; 5; 3)` vrne »meh«), `CONCAT(besedilo1; besedilo2; …)`, `IF(X; A; B)`, "
               "`COUNTIF(obseg; pogoj)` in `SUMIF(obseg; pogoj; obseg_seštevanja)`."),
       P(2, "V celico F6 vstavite formulo za izračun prodajne cene: prodajna cena = proizvodna cena + proizvodna cena · DDV + (proizvodna cena + proizvodna cena · DDV) · marža. Formulo oblikujte tako, da jo lahko kopirate navzdol.", [
           ("!=E6+E6*$E$2+(E6+E6*$E$2)*$E$3", "DDV in maržo zaklenemo z $."),
       ]),
       P(2, "Lastnica želi nove kode, sestavljene iz drugega in zadnjega znaka stare kode, tretjega znaka naziva artikla in roka uporabe. V celico G6 vstavite ustrezno formulo, ki jo lahko kopirate navzdol.", [
           ("!=CONCAT(MID(B6;2;1);MID(B6;5;1);MID(C6;3;1);D6)", "Stare kode imajo 5 znakov, zato je zadnji znak 5. Za M0062, Ovseni kosmiči, 12 dobimo 02s12."),
       ]),
       P(2, "V celico H6 vstavite formulo, ki bo izpisala: »Nova koda artikla Ovseni kosmiči je 02s12.« in jo lahko kopirate navzdol.", [
           ("!=CONCAT(\"Nova koda artikla \";C6;\" je \";G6;\".\")", ""),
       ]),
       P(2, "V celico F17 vstavite formulo, ki bo preštela, koliko artiklov ima prodajno ceno nižjo od dveh evrov.", [
           ("!=COUNTIF(F6:F12;\"<2\")", ""),
       ]),
       P(2, "V celico F21 vstavite formulo, ki bo seštela prodajne cene artiklov, ki imajo rok uporabe krajši od roka v celici H2.", [
           ("!=SUMIF(D6:D12;\"<\"&H2;F6:F12)", "Pogoj preverjamo v stolpcu D, seštevamo stolpec F. Operator & stakne znak < z vrednostjo iz H2."),
       ])]),
]
