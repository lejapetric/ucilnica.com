LETO, ROK, DATUM = 2025, "jesenski", "četrtek, 28. avgust 2025"
RIC = {
    1: "https://www.ric.si/mma/M252-451-1-1.pdf/2026041009063091/?m=1775804790",
    2: "https://www.ric.si/mma/M252-451-1-2.pdf/2026041009063012/?m=1775804790",
    "ocenjevanje": "https://www.ric.si/mma/M252-451-1-3.pdf/2026041009063081/?m=1775804790",
}

ZALOGE = preglednica([
    ["", "", "", "**Stopnja DDV v %**", "22,0 %", "", "", ""],
    ["", "", "", "", "", "", "", ""],
    ["**Izdelan**", "**Naziv blaga**", "**Količina**", "**Prodajna cena**", "**Davek**", "**Maloprodajna cena**", "**Vrednost**", "**Kritična zaloga**"],
    ["14.01.2020", "Postelja AK203", 2, "852,00 €", "187,44 €", "1.039,44 €", "2.078,88 €", "DA"],
    ["15.01.2020", "Sedežna TSR-B", 1, "665,00 €", "146,30 €", "811,30 €", "811,30 €", "DA"],
    ["15.01.2020", "Postelja AT120", 5, "870,00 €", "191,40 €", "1.061,40 €", "5.307,00 €", "NE"],
    ["16.01.2020", "Garnitura TAJA2", 4, "590,00 €", "129,80 €", "719,80 €", "2.879,20 €", "NE"],
    ["17.01.2020", "Fotelj ADA301", 2, "960,00 €", "211,20 €", "1.171,20 €", "2.342,40 €", "DA"],
    ["17.01.2020", "Sedežna KATA-3", 5, "505,00 €", "111,10 €", "616,10 €", "3.080,50 €", "NE"],
    ["", "", "", "", "", "**SKUPAJ**", "16.499,28 €", ""],
], prva=2)

POLA1 = [
    N(["temeljni_pojmi"],
      "Kaj je na sliki podatek in kaj informacija?",
      [P(None, "", slika=opis("Okrogel prometni znak z rdečim robom, na sredini je število 40.")),
       P(1, "", [
           ("!Podatek: 40", "Samo število, brez pomena."),
           ("!Informacija: omejitev hitrosti na 40 km/h.", "Podatek dobi pomen šele v okoliščinah (prometni znak). Sprejemljivi so tudi drugi smiselni pomeni."),
       ])]),

    N(["programiranje", "algoritem"],
      "Dana je funkcija:",
      [P(None, "", slika=koda('''
          def nekaj(a, b):
              vsota = 0
              while a <= 5 and b <= 7:
                  vsota += a
              return vsota''')),
       P(1, "Napišite, kaj vrne funkcija `nekaj(5, 7)`.", [
           ("5 <= 5 and 7 <= 7 → True", "Pogoj zanke je na začetku izpolnjen."),
           (None, "V zanki se a in b ne spreminjata, zato pogoj ostane resničen."),
           ("!Funkcija ne vrne ničesar, ker se zanka nikoli ne konča.", ""),
       ])]),

    N(["druzbeni_vidiki", "programska_oprema"],
      "Katerega od spodaj naštetih vsiljivcev ne najdemo v računalnikih?",
      [P(1, "", [("!B", "Virus, črv in hrošč (angl. bug, napaka v programu) so pojmi iz računalništva; zlonamerni program je trojanski konj, »računalniškega konja« pa ni.")],
         slika=izbire("Računalniški virus.", "Računalniški konj.", "Računalniški hrošč.", "Računalniški črv."))]),

    N(["zgradba_racunalnika", "strojna_oprema"],
      "Zmogljivost računalnika in zmogljivost procesorja nista povsem neposredno odvisni. Kateri od naštetih dejavnikov vpliva na zmogljivost enega in ne na zmogljivost drugega? Utemeljite odgovor.",
      [P(1, "", [
           ("!C", ""),
           (None, "Procesor deluje enako hitro ne glede na velikost delovnega pomnilnika, računalnik pa deluje hitreje, če ima več pomnilnika (manj prenašanja z diska). Ostali dejavniki so lastnosti procesorja."),
       ], slika=izbire("Frekvenca sistemske ure.", "Število bitov, ki jih lahko procesor obdela v enem ciklu.", "Velikost delovnega pomnilnika.", "Število jeder.", "Velikost predpomnilnika."))]),

    N(["omrezja", "druzbeni_vidiki"],
      "Peter si je hotel ustvariti elektronski bančni račun na spletni banki, ki je novim komitentom ponujala ugodne bančne storitve. Za vsak slučaj je o tem želel slišati še mnenje sošolke Metke. "
      "Poslal ji je spletni naslov banke: `http://www.dobrabanka.si`. Metka mu je uporabo te banke odsvetovala, ker ni varna. Smiselno pojasnite, zakaj.",
      [P(1, "", [
           ("!Stran uporablja protokol http (ne https), zato komunikacija ni šifrirana in ni varna.", "Gesla in bančne podatke bi lahko prestregel kdorkoli na poti; brez certifikata tudi ne vemo, ali je strežnik res banka."),
       ])]),

    N(["temeljni_pojmi", "zapis_podatkov"],
      "V središču Butal so vrli Butalci organizirali sejem. Postavili so 177 stojnic. Stojnice so želeli označiti s kodami iste dolžine, ki bi bile sestavljene iz treh različnih znakov (strela, zvezdica in nota).",
      [P(1, "Najmanj koliko dolge morajo biti kode, da bo vsaka stojnica enolično označena?", [
           ("3^4 = 81 < 177 ≤ 243 = 3^5", "S k znaki iz treh možnih dobimo 3^k različnih kod."),
           ("!5 znakov", ""),
       ]),
       P(1, "Kolikšno količino informacije o nahajanju Metke je dobil Peter, ko je izvedel, na kateri stojnici Metka prodaja lectova srca?", [
           ("I = log_{2} 177", "Vse stojnice so enako verjetne."),
           ("!I ≈ 7,5 bita", ""),
       ])]),

    N(["omrezja", "komuniciranje"],
      "Računalniško omrežje ponuja ti storitvi: `pošlji(komu, kaj)` in `dobil(od_koga, kaj)`. Storitvi sta implementirani tako, da se sporočilo razdeli na manjše dele ali pakete, ki so sestavljeni iz dveh delov: *podatki za delovanje omrežja* in *kaj*.\n\n"
      "Andrej (A) in Berta (B) imata vsak svoj mobilni telefon, kar jima omogoča, da med seboj komunicirata oziroma si izmenjujeta sporočila. Vsako sporočilo po omrežju potuje prek vozlišč.\n\n"
      "V nalogi se bomo osredotočili na tisti del paketov, ki vsebuje podatke za delovanje omrežja. Recimo, da Andrej pošlje Berti sporočilo: »Greva po pouku na sok?«, na katerega Berta odgovori: »Velja.«",
      [P(None, "", slika=opis("Oblak z omrežjem med seboj povezanih vozlišč; telefon A je povezan z enim vozliščem na levi, telefon B z enim vozliščem na desni.")),
       P(1, "Katere podatke za delovanje omrežja morajo vsebovati paketi, da lahko računalniško omrežje prenese in dostavi prvo sporočilo? Utemeljite svoj odgovor.", [
           ("!Vsaj naslov prejemnika (Berte).", "Vozlišča po tem naslovu usmerjajo paket, da pride do prejemnika."),
       ]),
       P(1, "Katere podatke za delovanje omrežja morajo vsebovati paketi prvega sporočila, da lahko Berta potrdi povabilo? Odgovor utemeljite.", [
           ("!Še naslov pošiljatelja (Andreja).", "Berta mora vedeti, komu poslati odgovor »Velja.«"),
       ])]),

    N(["baze"],
      "Pri relacijskih podatkovnih bazah pogosto srečujemo izraza primarni in sestavljeni ključ. Sestavljeni ključ sestoji iz dveh ali več atributov in ima običajno vlogo primarnega ključa.",
      [P(2, "Zakaj bi želeli imeti sestavljen primarni ključ? Svoj odgovor utemeljite in podajte primer.", [
           ("!Ker posamezen atribut entitete ne določa enolično, kombinacija več atributov pa jo.", "Primarni ključ mora vsak zapis določati enolično."),
           ("!Primer: (ime, priimek, datum rojstva) osebe.", "Vsak atribut zase se pri ljudeh ponavlja, kombinacija vseh treh pa z veliko večjo verjetnostjo določa eno osebo."),
       ])]),

    N(["zapis_podatkov"],
      "Števila v računalniku so v enem od dveh osnovnih načinov: s plavajočo ali s stalno vejico. Pri slednjih velja, da za njihovo predstavitev potrebujemo k bitov in da je dvojiška vejica vedno na istem mestu. "
      "Na primer, za k = 5 in vejico po drugem bitu je vrednost 2 predstavljena kot 01000 (dejansko 010,00), vrednost 4,25 pa kot 10001. V tej nalogi bomo predpostavili, da je vejica povsem na desni, kar pomeni, da lahko predstavimo samo celoštevilske vrednosti.\n\n"
      "Poleg tega moramo razlikovati med pozitivnimi in negativnimi števili. Pri predznačeni predstavitvi najbolj levi bit predstavlja predznak (0 = +, 1 = –), ostali biti pa vrednost števila. Na primer za k = 7 je vrednost 22 predstavljena kot 0010110 in vrednost –22 kot 1010110.",
      [P(1, "Katere vrednosti predstavljajo predznačeni k-bitni dvojiški zapisi s stalno vejico, kjer je vejica povsem na desni in je k = 7?", [
           ("6 bitov za vrednost: 0 do 2^6 − 1 = 63", "Prvi bit je predznak."),
           ("0111111 = +63, 1111111 = −63, 0000000 = 1000000 = 0", "Ničla ima dva zapisa (+0 in −0)."),
           ("!Cela števila od −63 do +63.", ""),
       ]),
       P(1, "Peter ima doma akvarij, na katerem je z 0 označil idealno višino vode, z +1, +2 in +3 možno odstopanje navzgor in z −1, −2 in −3 odstopanje navzdol. "
            "Kakšen je najmanjši k, pri katerem lahko Peter predstavi vrednosti v predznačenem dvojiškem zapisu s stalno vejico, ki je povsem na desni?", [
           ("|vrednost| ≤ 3 → 2 bita (11_{2} = 3)", ""),
           ("!k = 3 (1 bit predznaka + 2 bita vrednosti)", ""),
       ])]),

    N(["programiranje"],
      "Naprave za komunikacijo v krajevnih omrežjih uporabljajo naslov MAC (angl. Media Access Control). Vsaka naprava ima svoj in edinstveni naslov MAC, ki ga zapišemo s šestimi dvomestnimi šestnajstiškimi števili, ločenimi s pomišljajem ali dvopičjem: "
      "`A1-34-1C-D8-B4-F0` ali `A1:34:1C:D8:B4:F0`.",
      [P(1, "Napišite funkcijo `dve_H_stevki(niz)`, ki sprejme znakovni niz in preveri, ali je njegova dolžina dve in ali je vsak znak števka v šestnajstiškem sistemu.", [
           ("@koda", '''hex = "0123456789ABCDEFabcdef"

def dve_H_stevki(niz):
    return len(niz) == 2 and niz[0] in hex and niz[1] in hex''', ""),
       ]),
       P(2, "Napišite funkcijo `preveriMAC(niz)`, ki kot argument dobi besedilni niz in vrne `True`, če je niz naslov MAC, drugače vrne `False`. Pri tem lahko uporabite funkcijo `dve_H_stevki`. "
            "Namig: `niz[začetek:konec]` vrne podniz od indeksa začetek (vključno) do indeksa konec (izključno); za `niz = \"A1-34-1C-D8-B4-F0\"` je `niz[4:8]` enako `\"4-1C\"`.", [
           (None, "Naslov ima 6 · 2 števki + 5 ločil = 17 znakov. Števke so na indeksih 0, 3, 6 …, ločila na 2, 5, 8 … in morajo biti vsa enaka."),
           ("@koda", '''def preveriMAC(niz):
    if len(niz) != 17 or niz[2] not in "-:":
        return False
    znak = niz[2]
    for i in range(0, 17, 3):
        if not dve_H_stevki(niz[i:i + 2]):
            return False
        if i + 2 < 17 and niz[i + 2] != znak:
            return False
    return True''', ""),
       ])]),

    N(["zgradba_racunalnika"],
      "V Von Neumannovi arhitekturi ima osrednjo vlogo CPE, ki izvaja ukaze programa tako, da jih enega za drugim prevzema (bere) iz pomnilnika in jih izvršuje.",
      [P(None, "", slika=opis("Shema: centralna procesna enota (programski števec, registri, aritmetično-logična enota, kontrolna enota) je povezana s pomnilnikom in z vhodno-izhodnimi napravami.")),
       P(1, "Naj bodo v registrih naslednje vrednosti: v programskem števcu vrednost 1234, v R0 vrednost 5678 in v R1 vrednost 9876. Kje se nahaja naslednji ukaz, ki bo izveden?", [
           ("!V pomnilniku na naslovu 1234.", "Programski števec hrani naslov naslednjega ukaza."),
       ]),
       P(1, "Kateri del CPE najprej prevzame ukaz?", [
           ("!C", "Kontrolna enota ukaz prevzame, ga dekodira in nato vodi ostale dele CPE."),
       ], slika=izbire("Registri.", "Aritmetično-logična enota.", "Kontrolna enota.", "Nič od naštetega.")),
       P(1, "Ukaz, ki se izvaja, je `ADD R0, @R1, R2` in pomeni, da se bo vsota vrednosti, ki se nahajata v registru R0 in v pomnilniku na naslovu, katerega vrednost je v registru R1, zapisala v register R2. "
            "Recimo, da je v R0 vrednost 5678 in v R1 vrednost 9876. Česa ne poznamo, da bi lahko izračunali vrednost, ki se bo shranila v register R2?", [
           ("!Vrednosti v pomnilniku na naslovu 9876.", "@R1 pomeni »vsebina pomnilnika na naslovu iz R1«, ne število 9876 samo."),
       ])]),

    N(["slika", "programiranje"],
      "Peter Zmeda želi oblikovati vabilo za dobrodelni koncert v obliki slike, ki jo bo objavil na družabnih omrežjih. Od oblikovalca je dobil barvno paleto, vendar so barve zapisane v barvnem modelu CMYK, Peter pa bi za oblikovanje slike potreboval zapis barv v modelu RGB. "
      "Barve iz modela CMYK pretvori v RGB s formulami:\n\n"
      "R = 255 × (1 – C) × (1 – K), G = 255 × (1 – M) × (1 – K), B = 255 × (1 – Y) × (1 – K)\n\n"
      "Opomba: Barve so v modelu CMYK zapisane v območju od 0 do 100 %, pri pretvorbi pa morajo biti vrednosti v območju od 0 do 1.",
      [P(3, "Pomagajte Petru napisati funkcijo `barvaRGB(barva)`, ki kot argument dobi seznam štirih barvnih vrednosti modela CMYK, vrne pa seznam treh barvnih vrednosti modela RGB. "
            "Na primer, za rdečo barvo velja `barva = [0, 100, 100, 0]`, torej mora funkcija vrniti seznam `[255, 0, 0]`.", [
           ("@koda", '''def barvaRGB(barva):
    C = barva[0] / 100
    M = barva[1] / 100
    Y = barva[2] / 100
    K = barva[3] / 100
    R = 255 * (1 - C) * (1 - K)
    G = 255 * (1 - M) * (1 - K)
    B = 255 * (1 - Y) * (1 - K)
    return [round(R), round(G), round(B)]''', "Odstotke najprej delimo s 100, na koncu vrednosti zaokrožimo na cela števila."),
           ("[0, 100, 100, 0] → R = 255, G = 0, B = 0", "Preverimo na primeru."),
       ])]),

    N(["preglednice"],
      "Preglednice so namenjene shranjevanju podatkov v obliki tabel. Omogočajo učinkovito analizo teh podatkov s pomočjo formul, funkcij, filtrov, razvrščanj, grafov in drugih orodij. "
      "V trgovskem podjetju so stanje zalog blaga v skladišču vodili s preglednico, katere del podatkov je prikazan spodaj.",
      [P(None, "", slika=ZALOGE),
       P(1, "Zapišite tipe podatkov, zapisane v prvih treh stolpcih preglednice (Izdelan, Naziv blaga, Količina).", [
           ("!Izdelan: datum; Naziv blaga: besedilo; Količina: število", ""),
       ]),
       P(1, "Davek je produkt prodajne cene in stopnje DDV v % (E2). Zapišite formulo, ki je v celici E5, tako da se lahko kopira do celice E10.", [
           ("!E5: =D5*E$2", "Vrstico 2 zaklenemo z $, da se pri kopiranju navzdol sklic na stopnjo DDV ne premakne."),
       ]),
       P(1, "Maloprodajna cena je seštevek prodajne cene in davka; zapišite formulo v F5. Vrednost je produkt količine in maloprodajne cene; zapišite formulo v G5. Obe se morata dati kopirati do vrstice 10. Kakšna je formula v celici G11, da sešteje stolpec Vrednost?", [
           ("!F5: =D5+E5", "ali =SUM(D5:E5)"),
           ("!G5: =C5*F5", ""),
           ("!G11: =SUM(G5:G10)", ""),
       ]),
       P(1, "Kritična zaloga nastopi takrat (DA), ko je količina blaga manjša od 3. Napišite formulo, ki je v celici H5, tako da se lahko kopira do celice H10.", [
           ("!H5: =IF(C5<3;\"DA\";\"NE\")", "Preverimo: Postelja AK203 ima količino 2 → DA."),
       ])]),

    N(["splet"],
      "Butalska šola na svoji spletni strani konec vsakega šolskega leta objavi najboljše tri tekmovalce iz različnih šolskih tekmovanj. Letos je stran z rezultati izdelal Peter Zmeda:",
      [P(None, "", slika=koda('''
          <!DOCTYPE html>
          <html>
          <head>
            <title>Tekmovanja</title>
          </head>
          <body>
            <h1>Rezultati šolskih tekmovanj</h1>
            <br><br>
            <ul>
              <li><h2>Tekmovanje v znanju fizike
                za Stefanova priznanja:</h2></li>
              <ol>
                <li>Luka Podvrbosmuka</li>
                <li>Maja Korenčkova</li>
                <li>Gregor Brezhlačnice</li>
              </ol>
              <li><h2>Tekmovanje v računalniškem mišljenju Bober:</h2></li>
              <ol>
                <li>Miha Pismouk</li>
                <li>Katja Kimpež</li>
                <li>Alenka Meketač</li>
              </ol>
              <li><h2>Tekmovanje s področja slovenščine
                za Cankarjevo priznanje:</h2></li>
              <ol>
                <li>Sara Copatek</li>
                <ul><li>Tončka Štibalar</li></ul>
                <li>David Travenrož</li>
              </ol>
            </ul>
          </body>
          </html>''')),
       P(4, "Spletni brskalnik zgornjo kodo HTML izriše (angl. render) na zaslon. Kaj se prikaže? Namig: Bodite pozorni na izrisovanje različnih vrst seznamov.", [
           (None, "`<h1>` je glavni naslov, `<ul>` neoštevilčen seznam (alineje), `<ol>` oštevilčen seznam (1., 2., 3.)."),
           ("@koda", '''Rezultati šolskih tekmovanj        (velik naslov)

 • Tekmovanje v znanju fizike za Stefanova priznanja:
     1. Luka Podvrbosmuka
     2. Maja Korenčkova
     3. Gregor Brezhlačnice
 • Tekmovanje v računalniškem mišljenju Bober:
     1. Miha Pismouk
     2. Katja Kimpež
     3. Alenka Meketač
 • Tekmovanje s področja slovenščine za Cankarjevo priznanje:
     1. Sara Copatek
        • Tončka Štibalar
     2. David Travenrož''', "Tončka je v ugnezdenem neoštevilčenem seznamu, zato dobi alinejo in ne številke; David je zato drugi."),
       ]),
       P(1, "Ko si je Peter ogledal spletno stran v brskalniku, je opazil, da se izrišejo rezultati treh tekmovanj. Pri enem od njih je izris drugačen. Popravite kodo HTML tako, da bo izris enak kot pri ostalima dvema.", [
           ("!`<ul><li>Tončka Štibalar</li></ul>` zamenjamo z `<li>Tončka Štibalar</li>`.", "Odstranimo `<ul>` in `</ul>`, da so vsi trije v istem oštevilčenem seznamu."),
       ])]),

    N(["algoritem", "programiranje", "zapis_podatkov"],
      "Na listku papirja je Peter Zmeda našel po delčkih napisan program, ki ga je vnesel v sistem Pišek (bločno programiranje) in ga pognal. Program, zapisan z bloki, se glasi:",
      [P(None, "", slika=koda('''
          nastavi a na 0
          nastavi b na 10
          ponavljaj dokler b > 0
              nastavi a na a + 1
              izpiši a
              izpiši ostanek pri b ÷ 2
              nastavi b na celoštevilski rezultat pri b ÷ 2''')),
       P(1, "Zapišite, kar izpiše ta program. Vrstice izpisa ločite z vejico.", [
           (None, "Sledimo programu:"),
           ("@slika", tabela(["a", "b", "izpis", "nov b"], [[1, 10, "1, 0", 5], [2, 5, "2, 1", 2], [3, 2, "3, 0", 1], [4, 1, "4, 1", 0]])),
           ("!1, 0, 2, 1, 3, 0, 4, 1", ""),
       ]),
       P(2, "Petra je zanimalo, kaj v resnici dela program. Zato je pričel spreminjati začetno vrednost spremenljivke b. Nastavil jo je na 2024. Zapišite zadnje štiri vrstice izpisa.", [
           ("2024 = 11111101000_{2}", "Program izpisuje ostanke pri deljenju z 2, to so dvojiške števke od zadnje proti prvi."),
           (None, "Število ima 11 dvojiških števk, zato se zanka izvede 11-krat; zadnji dve izpisani števki sta prvi dve števki zapisa (obe 1)."),
           ("!10, 1, 11, 1", ""),
       ]),
       P(2, "Kaj naredi algoritem za poljubno število?", [
           ("!Pretvori število v dvojiški zapis in izpiše njegove števke od najmanj pomembne do najbolj pomembne.", "Pred vsako števko izpiše še njeno zaporedno številko a (1, a_{0}, 2, a_{1}, …)."),
       ])]),
]

# ---------------------------------------------------------------- izpitna pola 2
POLA2 = [
    N(["druzbeni_vidiki", "vloga_it"],
      "Uporaba digitalne tehnologije ima številne prednosti, kot na primer: povečanje produktivnosti v gospodarstvu, hitrejša in učinkovitejša komunikacija, nove oblike dela, manj ponavljajočega dela ter lažji dostop do informacij in znanja.\n\n"
      "Digitalna tehnologija poleg prednosti prinaša tudi določene nevarnosti, kot so na primer: odvisnost od tehnologije, vplivi na zdravje, varnost podatkov in zasebnost, digitalni razkorak in neenakost ter vpliv na okolje.\n\n"
      "V različnih situacijah se lahko prednosti oziroma nevarnosti pojavljajo posamično ali po več hkrati.",
      [P(2, "Izberite tri od petih nevarnosti in opišite situacijo, pri kateri se hkrati pojavijo vse tri izbrane nevarnosti. Utemeljite svoj odgovor. Opozorilo: nevarnosti naj bodo povezane ena z drugo, ne dodajajte vsake ločeno v svojem stavku.", [
           ("!Primer: Grafični oblikovalec si ne more privoščiti novega računalnika [digitalni razkorak], zato dela na starem, energijsko potratnem [vpliv na okolje] in počasnem, zaradi katerega preživi več ur v neergonomski drži pred zaslonom [vplivi na zdravje].", "Ena okoliščina (slabši računalnik) poveže vse tri nevarnosti. Sprejemljive so tudi druge smiselne situacije."),
       ]),
       P(3, "Tokrat izberite dve prednosti in dve nevarnosti ter opišite situacijo, pri kateri se pojavijo vse štiri. Utemeljite svoj odgovor.", [
           ("!Primer: Turistična agencija začne prodajati prek spleta in tako doseže več strank [učinkovitejša komunikacija] in z istim številom zaposlenih proda več [produktivnost]. Starejši zaradi slabše digitalne pismenosti ne morejo kupovati [digitalni razkorak], agencija pa zdaj hrani podatke strank na spletu, kjer jih lahko ukradejo [varnost podatkov].", "Vse štiri posledice izhajajo iz iste odločitve (spletna prodaja)."),
       ])]),

    N(["splet"],
      "Dana je drevesna struktura map, ki jo uporabljamo pri izdelavi spletne strani:",
      [P(None, "", slika=koda('''
          /
          ├── etc
          ├── home
          ├── usr
          └── var
              └── www
                  ├── delavnica1
                  │   ├── podatki
                  │   ├── grafi
                  │   └── slike
                  ├── delavnica2
                  │   ├── modeli
                  │   └── fotke
                  └── slike3''')),
       P(None, "Spletna stran, ki je shranjena v datoteki *stran.html*, ta pa v mapi *podatki*, vsebuje sliko *slika1.jpg*."),
       P(2, "Zapišite odvisni (relativni) naslov datoteke slika1.jpg, če je shranjena v mapi **modeli** oziroma v mapi **slike3**.", [
           ("podatki → .. (delavnica1) → .. (www)", "Iz mape podatki gremo dve ravni navzgor do www."),
           ("!modeli: ../../delavnica2/modeli/slika1.jpg", ""),
           ("!slike3: ../../slike3/slika1.jpg", ""),
       ]),
       P(2, "Zapišite neodvisni (absolutni) naslov datoteke slika1.jpg, če je shranjena v mapi **podatki** oziroma v mapi **fotke**.", [
           (None, "Absolutni naslov se začne v korenu / in našteje vse mape do datoteke."),
           ("!podatki: /var/www/delavnica1/podatki/slika1.jpg", ""),
           ("!fotke: /var/www/delavnica2/fotke/slika1.jpg", ""),
       ]),
       P(1, "Tokrat naj bo slika1.jpg v mapi slike3. Peter Zmeda je pripravil novo spletno stran stran1.html, ki vsebuje kodo `<img src=\"../../delavnica2/modeli/../../slike3/slika1.jpg\">`. "
            "V katere mape lahko namesti datoteko stran1.html, da se bo slika prikazala pravilno?", [
           ("www/delavnica2/modeli/../.. = www", "Pot se vrne v www, zato mora ../.. od mape strani priti točno v www."),
           (None, "Mapa strani mora biti dve ravni pod www (in mapa delavnica2/modeli mora obstajati, kar velja)."),
           ("!podatki, grafi, slike, modeli ali fotke", ""),
       ])]),

    N(["programiranje"],
      "Butalska banka Butbank gre v korak s časom, zato je svojim komitentom ponudila možnost uporabe debetnih kartic. Za večjo uporabnost je banka dodala programski vmesnik, ki omogoča strankam, da z bančnega strežnika prenesejo podatke o njihovih transakcijah. "
      "Pri Copatkovih, ki imajo račun pri Butbanki, so za vsakega člana družine naročili svojo kartico, povezano s skupnim računom.\n\n"
      "Ata Gregor se je odločil, da je treba družinske izdatke spraviti pod nadzor. V ta namen želi izračunati vrednost povprečne transakcije zadnjih nekaj transakcij, saj banka omogoča prenos podatkov o zadnjih transakcijah s funkcijo "
      "`zadnje_transakcije(n)`, ki vrne vrednosti zadnjih n transakcij.",
      [P(1, "Kateri podatkovni tip bi bil najprimernejši za vrnjeni rezultat? Utemeljite svoj odgovor.", [
           ("!Tabela (seznam) števil.", "Vrniti moramo več vrednosti istega tipa (zneske)."),
       ]),
       P(1, "Napišite primer vrnjenega rezultata za n = 4.", [
           ("![250.75, 20.50, 78.00, 310.25]", "Štirje zneski, decimalna števila."),
       ]),
       P(3, "Gregor bo funkcijo uporabil v programu `transakcije = zadnje_transakcije(42)`, `povprecje = vrednost_povprecne_transakcije(transakcije)`. "
            "Napišite funkcijo `vrednost_povprecne_transakcije(transakcije)`, ki kot parameter dobi vrednosti transakcij, katerih povprečje želimo izračunati.", [
           ("@koda", '''def vrednost_povprecne_transakcije(transakcije):
    vsota = 0
    for transakcija in transakcije:
        vsota += transakcija
    return vsota / max(1, len(transakcije))''', "max(1, …) prepreči deljenje z 0, če transakcij ni."),
       ])]),

    N(["baze"],
      "V mlinarskem podjetju imajo bogat izbor izdelkov. Svojim kupcem prodajajo izdelke, ki jih razvažajo dostavljavci. Vsak kupec ima izbranega enega dostavljavca. "
      "Peter je najprej na list papirja načrtal model E-R in ga nato uporabil za izdelavo podatkovne baze. Ustvaril je tabele in vanje vnesel podatke, kot je prikazano. "
      "Nato je list z modelom E-R pomotoma zavrgel, zato ga mora ponovno narisati.",
      [P(None, "**Prodaja**", slika=tabela(["št_prodaje", "datum", "stranka", "pošta_stranke", "naslov", "blago", "količina"], [
           [1, "03.01.2020", 3, "Drnovo", "Trgovo 13", 2512, 3], [2, "05.01.2020", 1, "Drnovo", "Trgovo 12", 2522, 4],
           [3, "07.01.2020", 6, "Prekop", "Nova u. 20", 4515, 2], [4, "12.01.2020", 3, "Drnovo", "Trgovo 13", 4515, 1],
           [5, "12.01.2020", 7, "Prekop", "Betiga 24a", 2522, 2]])),
       P(None, "**Kupci**", slika=tabela(["id_kupec", "priimek", "naslov", "pošta_stranke", "dostava"], [
           [1, "Stanovnik", "Trgovo 12", "Drnovo", "MA33"], [3, "Mikač", "Trgovo 13", "Drnovo", "MA23"], [5, "Barog", "Stantetov 25", "Trnovo", "MA33"],
           [6, "Slapnik", "Nova u. 20", "Prekop", "HT12"], [7, "Markovec", "Betiga 24a", "Prekop", "KAT2"], [8, "Markovec", "Nova u. 13", "Trnovo", "MA23"]])),
       P(None, "**Izdelki**", slika=tabela(["naziv", "koda", "zaloga", "rok_veljavnost"], [
           ["Gladka moka", 1545, 350, "15. 07. 2020"], ["Koruzni zdrob", 2512, 315, "1. 07. 2020"], ["Pšenični otrobi", 2522, 120, "9. 08. 2020"],
           ["Koruzni zdrob", 4515, 116, "9. 05. 2020"], ["Ostra moka", 4750, 120, "22. 04. 2020"]])),
       P(None, "**Dostavljalci**", slika=tabela(["cena_na_km", "kamion", "oznaka", "firma_dostave"], [
           ["1,52 €", "da", "HT12", "Htri s.p."], ["0,86 €", "ne", "KAT2", "Kurir d.o.o."], ["0,75 €", "ne", "MA23", "MAM TAM"],
           ["0,75 €", "da", "MA33", "MAM TAM"], ["1,50 €", "da", "TT2", "Transpor TT"]])),
       P(4, "Najprej narišite diagram E-R, ki bo vseboval entitete z atributi, relacije med entitetami, vključno z njihovo števnostjo, in primarne ključe pri vsaki entiteti.", [
           (None, "Vsaka tabela je entiteta. Primarni ključ je atribut z enoličnimi vrednostmi, relacije razberemo iz stolpcev, ki se sklicujejo na druge tabele."),
           ("@slika", entitete(
               ("Prodaja", ["#št_prodaje", "datum", "→stranka", "pošta_stranke", "naslov", "→blago", "količina"]),
               ("Kupci", ["#id_kupec", "priimek", "naslov", "pošta_stranke", "→dostava"]),
               ("Izdelki", ["#koda", "naziv", "zaloga", "rok_veljavnost"]),
               ("Dostavljalci", ["#oznaka", "cena_na_km", "kamion", "firma_dostave"]),
               razmerja=["Kupci 1 : N Prodaja (kupec opravi več nakupov)", "Izdelki 1 : N Prodaja (izdelek je prodan večkrat)",
                         "Dostavljalci 1 : N Kupci (vsak kupec ima enega dostavljavca)"])),
           ("!Entitete Prodaja, Kupci, Izdelki, Dostavljalci; razmerja Kupci 1:N Prodaja, Izdelki 1:N Prodaja, Dostavljalci 1:N Kupci.", ""),
       ]),
       P(3, "Glede na tabele podatkovne baze navedite entitete s tujimi ključi in entitete z njim pripadajočimi primarnimi ključi.", [
           ("@slika", tabela(["Tuji ključ: entiteta", "atribut", "Primarni ključ: entiteta", "atribut"], [
               ["Prodaja", "blago", "Izdelki", "koda"], ["Prodaja", "stranka", "Kupci", "id_kupec"], ["Kupci", "dostava", "Dostavljalci", "oznaka"]])),
           ("!Prodaja.blago → Izdelki.koda; Prodaja.stranka → Kupci.id_kupec; Kupci.dostava → Dostavljalci.oznaka", "Vrednosti tujega ključa (npr. 2512) najdemo v stolpcu primarnega ključa druge tabele."),
       ]),
       P(2, "Atributa pošta_stranke in naslov v tabeli Prodaja sta podvojena glede na tabelo Kupci. Peter se je učil, da je treba v takem primeru bazo normalizirati in podvojena atributa v tabeli Prodaja izbrisati. "
            "Njegov nadrejeni mu je brisanje prepovedal, saj atributa v eni tabeli nimata enake vloge (semantike) kot v drugi. S primerom razložite to razliko.", [
           ("!V tabeli Kupci je naslov za prihodnje dostave, v tabeli Prodaja pa naslov, na katerega je bil dostavljen konkreten nakup.", ""),
           ("!Primer: Slapnik je naročil zdrob na Nova u. 20, nato se je preselil na Stara u. 12.", "V tabeli Kupci popravimo naslov, zapis prodaje pa mora še vedno kazati naslov, kamor je bila dostava res opravljena. Naslednji nakup bo imel nov naslov."),
       ])]),

    N(["programiranje", "algoritem"],
      "Pri pouku informatike so se dijaki naučili, kako lahko uporabijo funkcije, ki jih napišejo njihovi prijatelji. Luka Kratkohlačnica je dobil od Mojce datoteko `najmanjsi.py`. "
      "Funkcije omogočajo ustvarjanje spremenljivke (`Ustvari`), v katero lahko dodajamo (`Vstavi`) celoštevilske vrednosti, ki so manjše ali enake 1000. Poleg tega lahko poizvemo, koliko (`Koliko`) vrednosti je v spremenljivki in katera je najmanjša (`Najmanjsa`). "
      "V vsakem trenutku lahko najmanjšo vrednost izločimo (`Izloci`). Mojca mu je pripisala programček:",
      [P(None, "", slika=koda('''
          from najmanjsi import *
          vrednosti = Ustvari()
          Vstavi(vrednosti, 99)
          Vstavi(vrednosti, 1)
          print("A>", Koliko(vrednosti), Najmanjsa(vrednosti))
          Vstavi(vrednosti, 42)
          print("B>", Koliko(vrednosti), Najmanjsa(vrednosti))
          Izloci(vrednosti)
          print("C>", Koliko(vrednosti), Najmanjsa(vrednosti))''')),
       P(None, "Izpis programa je `A> 2 1`, `B> 3 1`, `C> 2 42`: pri A sta v spremenljivki vrednosti 99 in 1, pri B še 42, pri C pa smo najmanjšo (1) izločili in ostaneta 99 in 42."),
       P(1, "Dodajte zgornjemu programčku poljubne klice Mojčinih funkcij, da bo na koncu ukaz `print(\"D>\", Koliko(vrednosti), Najmanjsa(vrednosti))` izpisal `D> 2 17`.", [
           ("{99, 42}", "Stanje po C."),
           ("@koda", '''Izloci(vrednosti)        # {99}
Vstavi(vrednosti, 17)    # {99, 17}
print("D>", Koliko(vrednosti), Najmanjsa(vrednosti))''', "Dve vrednosti, najmanjša je 17. Mojčine funkcije delujejo kot vrsta s prednostjo."),
       ]),
       P(2, "Kaj izpiše naslednji programček?", [
           ("v: 17 → (17 + 17) % 23 = 11 → 28 % 23 = 5 → 22 % 23 = 22", "Vstavimo 17, 11, 5 in 22."),
           ("!E> 4 5", "Štiri vrednosti, najmanjša 5."),
           ("!F> 3 11", "Izločimo 5, najmanjša je zdaj 11."),
       ], slika=koda('''
          from najmanjsi import *
          vrednosti = Ustvari()
          obseg = 23
          v = 17
          for i in range(4):
              Vstavi(vrednosti, v)
              v = (v + 17) % obseg
          print("E>", Koliko(vrednosti), Najmanjsa(vrednosti))
          Izloci(vrednosti)
          print("F>", Koliko(vrednosti), Najmanjsa(vrednosti))''')),
       P(4, "Luki so bile Mojčine funkcije zelo všeč in domislil se je, da bi jih uporabil za urejanje (sortiranje) vrednosti `[442, 689, 162, 414, 664, 974, 674, 277, 161, 929, 849]`. Mu znate pomagati?", [
           (None, "Vse vrednosti vstavimo, nato ponavljamo: vzamemo najmanjšo in jo izločimo. Tako dobimo vrednosti v naraščajočem vrstnem redu."),
           ("@koda", '''from najmanjsi import *

neurejena = [442, 689, 162, 414, 664, 974, 674, 277, 161, 929, 849]
vrsta = Ustvari()
for x in neurejena:
    Vstavi(vrsta, x)

urejena = []
while Koliko(vrsta) > 0:
    urejena.append(Najmanjsa(vrsta))
    Izloci(vrsta)
print(urejena)''', ""),
       ]),
       P(3, "Dopolnite manjkajoče dele Mojčine kode (označeno z DOPIŠITE KODO). Uporabite lahko `len(tabela)`, `tabela.insert(i, x)` (vstavi x na indeks i) in `tabela.pop(i)` (odstrani element na indeksu i).", [
           (None, "Elemente hranimo urejene naraščajoče: pri vstavljanju poiščemo prvo mesto, kjer je element večji ali enak p. Najmanjši je potem vedno na indeksu 0."),
           ("@koda", '''def Ustvari():
    return []

def Vstavi(vrsta, p):
    i = 0
    while i < len(vrsta) and vrsta[i] < p:   # dopisano
        i = i + 1                            # dopisano
    vrsta.insert(i, p)

def Koliko(vrsta):
    return len(vrsta)

def Najmanjsa(vrsta):
    return vrsta[0]                          # dopisano

def Izloci(vrsta):
    if len(vrsta) > 0:                       # dopisano
        vrsta.pop(0)''', "Rešitev deluje, ni pa najbolj učinkovita (vstavljanje je linearno)."),
       ], slika=koda('''
          def Ustvari():
              return []
          def Vstavi(vrsta, p):
              i = 0
              # DOPIŠITE KODO
              vrsta.insert(i, p)
          def Koliko(vrsta):
              return len(vrsta)
          def Najmanjsa(vrsta):
              # DOPIŠITE KODO
          def Izloci(vrsta):
              # DOPIŠITE KODO'''))]),

    N(["splet"],
      "Luka Kratkohlačnica ustvarja spletno stran, na kateri objavlja opise knjig za Butalski knjižni klub. Na spletu je našel vzorec, vendar v njem manjka 10 značk. Poleg vzorca je našel namig: "
      "»Za vzorec vam v pomoč navajamo nekaj manjkajočih značk. Ker smo seznam sestavljali zelo na hitro, verjetno niso vse značke potrebne, pa tudi kakšna manjka: `class, html, /html, main, /main, sl, strong, /strong`.«",
      [P(10, "Pomagajte Luki dopolniti manjkajoče dele (označeni s ____) vzorca za izdelavo spletne strani Butalskega knjižnega kluba.", [
           (None, "Za vsako praznino pogledamo, kaj zahteva okolica: odprte značke je treba zapreti, sklici med povezavami in razdelki se morajo ujemati."),
           ("@slika", tabela(["Praznina", "Rešitev", "Zakaj"], [
               ["`<!DOCTYPE ___>`", "`html`", "deklaracija HTML5"],
               ["`lang=\"___\"`", "`sl`", "jezik strani je slovenščina"],
               ["`<a href=\"___\">Jesen</a>`", "`#jesen1`", "kaže na razdelek z id=\"jesen1\""],
               ["`<section ___=\"pomlad\">`", "`id`", "na #pomlad se sklicuje meni"],
               ["`<___>` pred Jonatanom", "`article`", "zaključi se z </article>"],
               ["`Mož, ki je računal</___>`", "`a`", "zapre povezavo <a>"],
               ["`<___ id=\"jesen1\">`", "`section`", "zaključi se z </section>"],
               ["`Luis Sepúlveda<___><___>`", "`</strong>`, `</p>`", "zapremo krepko in odstavek"],
               ["`<___>` pred `<footer>`", "`</main>`", "zapre <main>"],
           ])),
           ("!html, sl, #jesen1, id, article, /a, section, /strong, /p, /main", "Iz namiga class, /html, main in strong niso potrebni, manjkata pa article, section, a, /p, id in #jesen1."),
       ])]),
]
