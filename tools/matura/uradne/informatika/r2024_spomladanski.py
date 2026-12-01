LETO, ROK, DATUM = 2024, "spomladanski", "sreda, 12. junij 2024"
RIC = {
    1: "https://www.ric.si/mma/M241-451-1-1.pdf/2024100320222201/?m=1727979742",
    2: "https://www.ric.si/mma/M241-451-1-2.pdf/2024100320222221/?m=1727979742",
    "ocenjevanje": "https://www.ric.si/mma/M241-451-1-3.pdf/2024100320222291/?m=1727979742",
}

VOZ = {"A": (40, 150), "B": (150, 40), "E": (120, 95), "F": (110, 225), "G": (250, 60), "H": (240, 160), "C": (300, 220),
       "D": (380, 140), "I": (330, 45)}
POV = [("A", "E", ""), ("A", "F", ""), ("E", "F", ""), ("B", "G", ""), ("B", "H", ""), ("G", "I", ""), ("I", "D", ""),
       ("H", "D", ""), ("G", "H", "")]

ARTIKLI = preglednica([
    ["", "", "**DDV:**", "", "9,50 %", "", "**Rok uporabe:**", 10],
    ["", "", "**Marža:**", "", "23 %", "", "", ""],
    ["", "", "", "", "", "", "", ""],
    ["", "**Koda artikla**", "**Naziv artikla**", "**Rok uporabe**", "**Proizvodna cena**", "**Prodajna cena**", "**Nova koda artikla**", ""],
    ["", "M0062", "Ovseni kosmiči", 12, "0,74 €", "", "", ""],
    ["", "M0057", "Ajdova kaša", 10, "0,91 €", "", "", ""],
    ["", "R0048", "Pirini napihnjenci", 8, "1,18 €", "", "", ""],
    ["", "F8101", "Proso", 9, "1,25 €", "", "", ""],
    ["", "T0605", "Indijski oreščki", 6, "2,86 €", "", "", ""],
    ["", "T0604", "Basmati riž", 10, "0,78 €", "", "", ""],
    ["", "T0306", "Dimljen tofu", 3, "2,25 €", "", "", ""],
], prva=2)

POLA1 = [
    N(["zvok"],
      "Posnetek koncerta simfoničnega orkestra shranimo v digitalnem zapisu. Zvok vzorčimo, pri čemer vsak vzorec zapišemo z nizom bitov. Za kakovost zvoka sta pomembna dva od spodaj naštetih podatkov. Obkrožite ju.",
      [P(1, "", [
           ("!B in D", "Število bitov za vzorec določa natančnost posameznega odčitka, frekvenca vzorčenja pa, kako pogosto odčitamo. Ostalo vpliva le na velikost zapisa ali ni povezano z digitalizacijo."),
       ], slika=izbire("čas trajanja koncerta", "število bitov za zapis enega vzorca", "število instrumentov v orkestru", "frekvenca vzorčenja", "velikost diska, na katerem so zapisani vzorci"))]),

    N(["druzbeni_vidiki", "omrezja"],
      "Butalski župan je slišal, da imata pri digitalnem podpisovanju dokumentov svojo vlogo javni in zasebni ključ. Pri Petru je naročil oba ključa in odslej podpisoval vse uradne dokumente samo še s svojim javnim ključem. "
      "Zakaj so podpisi na tako podpisanih dokumentih neustrezni? Utemeljite odgovor s primerom.",
      [P(1, "", [
           ("!Javni ključ je dostopen vsakomur, zato bi lahko dokument v županovem imenu »podpisal« kdorkoli.", "Pravilno podpisujemo z zasebnim ključem (ima ga le podpisnik), podpis pa drugi preverijo z javnim ključem. Primer: Cefizelj vzame županov javni ključ in podpiše odlok, ki ga župan nikoli ni izdal."),
       ])]),

    N(["zgradba_racunalnika"],
      "V sodobnih procesorjih lahko strojni ukazi izrecno zapišejo rezultate operacij na različna mesta. Obkrožite vsa ustrezna mesta.",
      [P(1, "", [
           ("!B in C", "Ukaz lahko rezultat zapiše v register ali na naslov v delovnem pomnilniku. Predpomnilnik upravlja strojna oprema sama (ukaz ga ne naslavlja izrecno), na SSD pišemo prek V/I, bralni pomnilnik (ROM) pa je samo za branje."),
       ], slika=izbire("pomnilnik SSD", "delovni pomnilnik", "procesorski register", "predpomnilnik", "bralni pomnilnik"))]),

    N(["slika", "zapis_podatkov"],
      "Metka Hitra je za šolski časopis napisala prispevek. Ker je bila datoteka `sportni_tabor.docx` velika, jo je stisnila in poslala mentorici. Nato je stisnila še dve sliki v formatu jpg, vendar je ugotovila, da stiskanje v tem primeru nima želenega učinka. "
      "Napišite, kaj je razlog za to.",
      [P(1, "", [
           ("!Podatki v datotekah jpg so že stisnjeni, zato jih programi za stiskanje ne morejo več bistveno zmanjšati.", "Stisnjeni podatki nimajo več ponavljanj, ki bi jih lahko izkoristili."),
       ])]),

    N(["video"],
      "Peter Zmeda je želel digitalizirati filme nemih burlesk Charlieja Chaplina. S kakšno frekvenco bo tipično vzorčil filme pri digitalizaciji? Utemeljite odgovor.",
      [P(1, "", [
           ("!C (24 Hz)", "Filmi so nemi, zato vzorčimo le sliko, in to s 24 sličicami na sekundo. (Če bi imel film zvočno spremljavo, bi zvok vzorčil z 48 kHz.)"),
       ], slika=izbire("2,4 Hz", "4,8 Hz", "24 Hz", "480 Hz", "24 kHz", "48 kHz"))]),

    N(["druzbeni_vidiki", "omrezja"],
      "Da zagotovimo varnost pri komunikaciji v omrežjih, uporabljamo identifikacijo in overjanje. Z identifikacijo se prejemnik in pošiljatelj prepričata o identiteti drug drugega, z overjanjem pa to tudi dokažeta.",
      [P(1, "Luka Kratkohlačnica je nastavil uporabniško ime in geslo na `9vdo5s5m` in `euh7fyz9`. Zdaj je pozabil, kateri niz je uporabniško ime in kateri geslo. Mu lahko pomagate? Utemeljite odgovor.", [
           ("!Ne (iz nizov samih ne moremo ugotoviti).", "Oba sta enako naključna niza. Lahko pa poskusi obe možnosti."),
       ]),
       P(1, "Peter Zmeda je za butalsko šolo izdelal e-redovalnico, pri tem pa predvidel samo eno vrsto pravice za dostop. Zakaj je njegova odločitev pomanjkljiva? Navedite konkreten primer.", [
           ("!Učitelji morajo ocene spreminjati, dijaki in starši pa jih smejo le brati.", "Z eno vrsto pravic bi lahko dijak spremenil svojo oceno."),
       ])]),

    N(["temeljni_pojmi"],
      "V butalski šoli vsak oddelek izvoli predsednika, tajnika in blagajnika. V razredu je 32 učencev. Vsak učenec na listek napiše svoje ime, listke dajo v vrečko in jih vlečejo. Vsak učenec je lahko izvoljen le za eno funkcijo, zato izvlečenih listkov ne vračajo.",
      [P(1, "Najprej volijo predsednika. Koliko bitov informacije dobijo, ko izvejo, da je na izžrebanem listku ime Anžeta Meketača? Odgovor računsko utemeljite.", [
           ("!I = log_{2} 32 = 5 bitov", "32 enako verjetnih možnosti."),
       ]),
       P(1, "Po predsedniku izžrebajo še tajnika in blagajnika. Ali so, ko so izvedeli ime blagajnika, dobili več, manj ali enako informacije kot pri imenu predsednika? Odgovor utemeljite.", [
           ("log_{2} 30 ≈ 4,91 < 5", "Pri blagajniku je v vrečki le še 30 listkov."),
           ("!Manj.", ""),
       ])]),

    N(["slika"],
      "Pri pouku umetnosti je profesorica dala učencem sliko metulja v datotekah Metulj-1 in Metulj-2; ena je v formatu SVG, druga v JPEG. Metka je pogledala detajl slike Metulj-2 v zelo povečani obliki in bila presenečena nad nejasnimi obrisi.",
      [P(None, "", slika=opis("Dve enaki sliki metulja. Povečan detajl slike Metulj-1 ima ostre, gladke obrise, povečan detajl slike Metulj-2 pa zabrisane, kockaste obrise.")),
       P(1, "V katerem formatu je zapisana slika Metulj-2?", [
           ("!JPEG", "Rastrska slika pri povečavi pokaže posamezne točke."),
       ]),
       P(1, "Zapišite dve značilnosti zapisa slike v datoteki Metulj-2, ki ju format slike Metulj-1 nima.", [
           ("!Slika je zapisana s posameznimi slikovnimi točkami (rastrsko) in je stisnjena z izgubami.", "SVG opisuje like z geometrijo in ne izgublja podatkov."),
       ])]),

    N(["baze"],
      "Peter je na spletu našel naslednji metazapis podatkovne baze:",
      [P(None, "", slika=koda('''
          +-------------------+           +------------------------+
          | Banka             |           | Avtomobil              |
          |-------------------|1         N|------------------------|
          | --- Oznaka banke  |-----------| --- Financirala banka  |
          |     Obrestna mera |           |     Model              |
          |     Znesek posojila           | --- Registrska številka|
          |     Odplačilna doba           |     Leto               |
          +-------------------+           +------------------------+''')),
       P(2, "Petru pomagajte določiti v metamodelu: entitete, atribute v posameznih entitetah, primarna ključa, tuje ključe (in primarni ključ, na katerega se nanašajo) ter števnost odnosa.", [
           ("!Entiteti: Banka, Avtomobil", ""),
           ("!Banka: Oznaka banke, Obrestna mera, Znesek posojila, Odplačilna doba; Avtomobil: Financirala banka, Model, Registrska številka, Leto", ""),
           ("!PK: Banka – Oznaka banke; Avtomobil – Registrska številka", "Ti atributi enolično določajo zapis."),
           ("!FK: Avtomobil.Financirala banka → Banka.Oznaka banke (Banka nima tujega ključa)", ""),
           ("!Števnost: Banka 1 : N Avtomobil", "Ena banka financira več avtomobilov."),
       ])]),

    N(["programiranje"],
      "Peter Zmeda je našel listek, na katerem je napisana spodnja programska koda.",
      [P(None, "", slika=koda('''
           1  def krneki(y):
           2      k = 3
           3      y = y - k
           4      print(y)
           5      y = 2**y - y**2
           6      print(y)
           7      if y % 2 != 0:
           8          print(y // k)
           9      elif y % 3 != 0:
          10          print(y)
          11      elif y % 7 == 0:
          12          print(y % k)
          13      else:
          14          print(y**k)
          15      print((y - k)**k)''')),
       P(2, "Kaj izpiše funkcija, če jo kličemo z vrednostjo 8, `krneki(8)`? Utemeljite odgovor.", [
           ("y = 8 − 3 = 5", "vrstica 4 izpiše 5"),
           ("y = 2^5 − 5^2 = 32 − 25 = 7", "vrstica 6 izpiše 7"),
           ("7 % 2 = 1 ≠ 0 → 7 // 3 = 2", "vrstica 8"),
           ("(7 − 3)^3 = 64", "vrstica 15"),
           ("!5, 7, 2, 64", ""),
       ]),
       P(1, "Peter bo vrstice od 7 do 14 nadomestil s klicem nove funkcije `delaneki`, ki naj se obnaša enako. Napišite funkcijo.", [
           ("@koda", '''def delaneki(y, k):
    if y % 2 != 0:
        print(y // k)
    elif y % 3 != 0:
        print(y)
    elif y % 7 == 0:
        print(y % k)
    else:
        print(y**k)''', "Funkcija potrebuje obe vrednosti, y in k, zato ju podamo kot parametra."),
       ]),
       P(1, "Popravite funkcijo `krneki` tako, da vrstice od 7 do 14 nadomestite s klicem funkcije `delaneki`.", [
           ("@koda", '''def krneki(y):
    k = 3
    y = y - k
    print(y)
    y = 2**y - y**2
    print(y)
    delaneki(y, k)
    print((y - k)**k)''', ""),
       ])]),

    N(["zgradba_racunalnika", "strojna_oprema"],
      "Različne vrste pomnilnikov so v računalniku organizirane v pomnilniško hierarhijo: nivo A je najhitrejši in najmanjši, nivo C pa počasnejši in večji. Za vsako trojico dopolnite nivoja A in B.",
      [P(1, "Nivo C: trdi disk", [("!A: predpomnilnik, B: glavni pomnilnik", "")]),
       P(1, "Nivo C: shramba v oblaku", [("!A: glavni pomnilnik, B: trdi disk", "")]),
       P(1, "Nivo C: glavni pomnilnik", [("!A: registri, B: predpomnilnik", "Hierarhija: registri → predpomnilnik → glavni pomnilnik → disk → oblak.")])]),

    N(["zapis_podatkov"],
      "Lan je dobil nalogo, da izdela kodni tabeli, s katerima bo mogoče enolično zakodirati in odkodirati besedo ANANAS. Kode so sestavljene iz znakov O in X. Pri prvi tabeli naj bodo kode enako dolge, pri drugi so lahko različno dolge. V obeh primerih naj bo kodiran zapis besede čim krajši.",
      [P(2, "Pomagajte Lanu in zapišite kode za znake A, N in S v obeh tabelah.", [
           ("A × 3, N × 2, S × 1", "Pogostejšim znakom damo krajše kode."),
           ("!Enako dolge: A = OO, N = OX, S = XO", "Trije znaki potrebujejo 2 znaka kode (12 znakov za besedo)."),
           ("!Različno dolge: A = O, N = XO, S = XX", "Nobena koda ni začetek druge; beseda ima 3 + 4 + 2 = 9 znakov."),
       ]),
       P(1, "Pri kodah z različno dolžino mora veljati pravilo, da nobena koda ni predpona druge. Ponazorite s primerom, kaj gre lahko narobe, če pravilo ni izpolnjeno.", [
           ("!Zapis se ne da enolično odkodirati.", "Npr. O = O, R = OX, P = XXX, T = XXO: ROPOT = OX O XXX O XXO in RRTT = OX OX XXO XXO dasta isti niz OXOXXXOXXO."),
       ])]),

    N(["programiranje"],
      "Imamo tri funkcije: `vsota(a, b, c)` vrne vsoto števil a, b in c; `produkt(a, b)` vrne produkt števil a in b; `ostanek(a, b)` vrne ostanek pri celoštevilskem deljenju a z b.",
      [P(1, "Kaj vrne klic `ostanek(17, 6)`?", [("!5", "17 = 2 · 6 + 5")]),
       P(1, "Kaj vrne klic `produkt(ostanek(11, 4), vsota(-4, 5, 0))`?", [("produkt(3, 1)", ""), ("!3", "")]),
       P(1, "Kaj vrne klic `produkt(vsota(ostanek(vsota(7, 5, 3), ostanek(27, 23)), -2, -3), 5)`?", [
           ("vsota(7, 5, 3) = 15, ostanek(27, 23) = 4, ostanek(15, 4) = 3", "Računamo od znotraj navzven."),
           ("vsota(3, −2, −3) = −2", ""),
           ("!produkt(−2, 5) = −10", ""),
       ]),
       P(1, "Kaj vrne klic `vsota(vsota(6, 8, 2), produkt(-2, -3), 5, 4)`?", [
           ("!Napako, ker ima zunanji klic funkcije vsota štiri argumente namesto treh.", ""),
       ])]),

    N(["omrezja"],
      "Omrežno komuniciranje pomeni prenos podatkov med napravami, ki so prek omrežja povezane med sabo. Delovanje omrežja je večplastno.",
      [P(2, "Aplikacijska plast je vrhnji del modela omrežnih plasti. Kateri od naštetih protokolov spadajo v to plast: a) DNS, b) TRR, c) FTP, d) HTTP, e) DDR3, f) SMTP, g) SSD, h) SSH?", [
           ("!a), c), d), f), h)", "DNS (imena), FTP (datoteke), HTTP (splet), SMTP (pošta), SSH (oddaljen dostop). TRR je bančni račun, DDR3 vrsta pomnilnika, SSD disk."),
       ]),
       P(2, "Na shematskem prikazu omrežja so vozlišča in povezave za prenos podatkov. Kako imenujemo naprave v vozliščih? Naštejte vsaj dva možna medija za prenos podatkov med vozlišči.", [
           ("!Usmerjevalniki.", ""),
           ("!Mediji: žična (bakrena), optična, brezžična povezava.", ""),
       ]),
       P(1, "V vozlišču A je paket, ki mora priti do vozlišča C, v vozlišču B pa paket, ki mora priti do vozlišča D. Ali se lahko prenosa izvedeta glede na shemo? Če se prenos ne more izvesti, ustrezno popravite shemo.", [
           ("!B → D: možen (npr. B–G–I–D ali B–H–D).", ""),
           ("!A → C: ni možen, A je v ločenem delu omrežja; dodati moramo povezavo (npr. F–C).", "Shema je naša poenostavljena risba z enako lastnostjo kot uradna."),
           ("@slika", omrezje(VOZ, POV + [("F", "C", "")], izbrane=[("F", "C")], sirina=420, visina=260)),
       ], slika=omrezje(VOZ, POV, sirina=420, visina=260))]),

    N(["druzbeni_vidiki"],
      "Z razvojem digitalne tehnologije se povečuje količina informacij, ki so na voljo.",
      [P(1, "Ko imamo na voljo množico zanesljivih in nezanesljivih podatkov, govorimo o (izberite najustreznejši odgovor):", [
           ("!A", ""),
       ], slika=izbire("informacijski onesnaženosti.", "računalniškem oblaku.", "zgoščeni množici.", "podatkovni preobilnosti.", "informacijski pismenosti.")),
       P(3, "Pojasnite preostale štiri pojme, pri čemer naj iz pojasnila izhaja, da pri posameznem pojmu ne gre za razpolaganje z množico zanesljivih in nezanesljivih podatkov.", [
           ("!računalniški oblak: shranjevanje podatkov in dostop do njih na strežnikih ponudnikov prek omrežja", ""),
           ("!zgoščena množica: strnjena skupina podatkov", ""),
           ("!podatkovna preobilnost: tako velika količina podatkov, da jo težko obdelamo", "Ne glede na zanesljivost."),
           ("!informacijska pismenost: sposobnost razlikovanja med zanesljivimi in nezanesljivimi podatki", "To je spretnost osebe, ne lastnost podatkov."),
       ])]),
]

# ---------------------------------------------------------------- izpitna pola 2
POLA2 = [
    N(["zapis_podatkov", "strojna_oprema"],
      "Podatki v pomnilnih enotah računalnika so zapisani v dvojiški obliki. Da jih lahko uporabljamo, morajo biti ustrezno urejeni, označeni in poimenovani.",
      [P(1, "Datoteka je osnovna enota za trajno hranjenje podatkov. Peter je v svojem mobilnem telefonu iskal trdi disk, a ga seveda ni našel. Na katerem mediju se hranijo datoteke s fotografijami v telefonu?", [
           ("!Na bliskovnem pomnilniku (SSD oz. pomnilniški kartici).", ""),
       ]),
       P(1, "V datotekah so shranjeni podatki različne vrste. Poleg videa naštejte še tri vrste podatkov.", [
           ("!besedilo, slike, zvok", ""),
       ]),
       P(1, "Ime datoteke sestoji iz imena in podaljška, ločenih s piko. Kaj nam običajno pove podaljšek?", [
           ("!Vrsto podatkov v datoteki in s tem, s katerim programom jo odpremo.", ""),
       ]),
       P(2, "Ali nam podaljšek vedno pove, ali so shranjeni podatki zgoščeni? Odgovor utemeljite s primerom.", [
           ("!Ne vedno: podaljšek lahko poljubno spremenimo, vsebina pa ostane enaka.", "Npr. datoteko slika.jpg preimenujemo v slika.bmp, pa je še vedno stisnjena."),
           (None, "Običajno pa podaljšek ustreza vsebini: bmp je nestisnjena slika, jpg stisnjena."),
       ])]),

    N(["omrezja"],
      "Peter Zmeda se je ob prenovi ušarnice odločil vgraditi mrežo za osem naprav (A–H). Izbira med tremi topologijami: **vodilo** (vse naprave na enem skupnem vodu), **zvezda** (vse naprave na enem stikalu) in **drevo** (osrednje stikalo, nanj dve notranji stikali, na prvem A–D, na drugem E–H). "
      "Pri primerjavah opazujte prepustnost (količina prenesenih podatkov na časovno enoto) in zakasnitev (čas prenosa od izvora do ponora). Podatek se pri prehodu skozi notranje stikalo dodatno zamudi, skozenj pa lahko hkrati potujeta dva podatka.",
      [P(1, "V katerem primeru je boljša topologija vodila od topologije zvezde?", [
           ("!Ko komunicirata samo dve napravi: vodilo ima manjšo zakasnitev (ni stikala).", ""),
       ]),
       P(1, "V katerem primeru je boljša topologija zvezde od topologije vodila?", [
           ("!Ko hkrati komunicirata dva para naprav: zvezda ima večjo prepustnost.", "Po vodilu lahko naenkrat potuje le en podatek."),
       ]),
       P(1, "V katerem primeru je boljša topologija drevesa od topologije zvezde?", [
           ("!Ko komunicirajo pari naprav na istem notranjem stikalu (npr. A–B, C–D, E–F, G–H): drevo ima največjo prepustnost.", ""),
       ]),
       P(2, "V ušarnici je šest kamer in dve podatkovni skladišči posnetkov. Predlagajte Petru topologijo in razporeditev kamer in skladišč, da bo prepustnost čim večja.", [
           ("!Drevo: kamere na A, B, C in njihovo skladišče na D; kamere na E, F, G in skladišče na H.", "Promet vsake polovice ostane na svojem notranjem stikalu, zato se ne ovirata."),
       ])]),

    N(["algoritem"],
      "Peter Zmeda je ob hiši zgradil pameten rezervoar za deževnico. Senzorji vsako minuto odčitajo prostornino vode. Če se prostornina v zadnjih petih minutah poveča za kritično vrednost (20 litrov) ali več, se sproži alarm.",
      [P(1, "Senzorji so po minutah 0 do 10 odčitali (v litrih): 2, 11, 13, 14, 19, 23, 24, 25, 27, 30, 31. Kdaj se je sprožil alarm?", [
           ("23 − 2 = 21 ≥ 20", "V 5. minuti glede na minuto 0. Pozneje je povečanje v petih minutah največ 13 L (npr. 24 − 11 v 6. minuti)."),
           ("!Po 5. minuti.", ""),
       ]),
       P(None, "Peter je v rezervoar vgradil črpalko, ki izčrpa 3 litre vode na minuto. Senzorji so po minutah 0 do 12 odčitali: 1, 4, 5, 7, 8, 12, 10, 9, 6, 10, 11, 14, 16."),
       P(2, "Ali je možno, da je bila črpalka vključena med 4. in 5. minuto? Utemeljite odgovor.", [
           ("!Da, možno je.", "Prostornina se je povečala z 8 na 12 L. Če je črpalka izčrpala 3 L, je v tem času priteklo 7 L vode."),
       ]),
       P(2, "Najmanj koliko vode je črpalka izčrpala med 6. in 8. minuto? Utemeljite odgovor.", [
           ("10 L → 6 L: razlika 4 L", ""),
           ("!vsaj 4 litre", "Če ni nič priteklo, je izčrpala 4 L; ker črpa 3 L na minuto, je lahko izčrpala tudi 6 L in sta pritekla 2 L. RIC prizna oba odgovora z utemeljitvijo."),
       ])]),

    N(["splet"],
      "Knjižničarka Anka je začela izdelovati spletno stran z naslovi najbolj branih knjig, vendar se ji je pri nekaterih ukazih zataknilo. Stran naj bo videti tako:",
      [P(None, "", slika=opis("Tabela z robom. V prvi vrstici je čez oba stolpca velik naslov »Najbolj brane knjige«. V drugi vrstici je levo oštevilčen seznam (1. Harry Potter, 2. Norišnica, 3. Dnevnik Ane Frank), desno slika knjige. "
                               "V tretji vrstici je čez oba stolpca besedilo »Spletna stran knjižnice: www.knjiznica.si« (povezava) in »Ime knjižničarke: Ana Knjižničarka« (povezava za e-pošto). V zavihku brskalnika piše »Šolska knjižnica«.")),
       P(9, "Pomagajte Anki dokončati spletno stran. Dopolnite praznine (označene s ____).", [
           ("!title, /title; table, /table; colspan = 2 (obakrat); h1; ol, /ol; img src; alt; a href, /a; a href, /a", "Po 1 točka za vsako vrstico rešitve."),
           ("@koda", '''<html>
<head>
  <title>Šolska knjižnica</title>
</head>
<body>
  <table border="1">
    <tr>
      <th colspan="2"><h1>Najbolj brane knjige</h1></th>
    </tr>
    <tr>
      <td>
        <ol>
          <h2><li> Harry Potter</li>
          <li> Norišnica </li>
          <li> Dnevnik Ane Frank</li></h2>
        </ol>
      </td>
      <td>
        <img src="slika.jpg" alt="Slika najbolj brane knjige">
      </td>
    </tr>
    <tr>
      <td colspan="2">
        Spletna stran knjižnice:
        <a href="https://www.knjiznica.si">www.knjiznica.si</a><br>
        Ime knjižničarke: <a href="mailto:ime@knjiznica.si">Ana Knjižničarka</a>
      </td>
    </tr>
  </table>
</body>
</html>''', "colspan=\"2\" razširi celico čez oba stolpca; oštevilčen seznam je ol; alt je nadomestno besedilo slike."),
       ], slika=koda('''
          <html>
          <head>
            <____>Šolska knjižnica<____>
          </head>
          <body>
            <____>
              <tr>
                <th colspan="____"><____>Najbolj brane knjige</h1></th>
              </tr>
              <tr>
                <td>
                  <____>
                    <h2><li> Harry Potter</li>
                    <li> Norišnica </li>
                    <li> Dnevnik Ane Frank</li></h2>
                  <____>
                </td>
                <td>
                  <____ ="slika.jpg" ____="Slika najbolj brane knjige">
                </td>
              </tr>
              <tr>
                <td colspan="____">
                  Spletna stran knjižnice:
                  <____ ="https://www.knjiznica.si">www.knjiznica.si<____><br>
                  Ime knjižničarke: <____ ="mailto:ime@knjiznica.si">Ana Knjižničarka<____>
                </td>
              </tr>
            <____>
          </body>
          </html>'''))]),

    N(["baze"],
      "Direktor butalske poliklinike želi nov informacijski sistem. Na polikliniki so zaposleni zdravniki, o vsakem hranijo kontaktne podatke (ime, priimek, naslov, telefonska številka). "
      "Vsak zdravnik ima lahko specializacijo z enega ali več področij in za vsako področje je lahko več specialistov. O pacientih hranijo ime, priimek, naslov in številko zdravstvene kartice. "
      "Pacienti prihajajo na različne specialistične preglede; vsak pacient je naročen na točno določen dan in uro. Specialist, ki bolnika pregleda, postavi diagnozo in predpiše zdravljenje.",
      [P(4, "Narišite relacijski podatkovni model. Entitete naj vsebujejo vse atribute, omenjene v besedilu, njihovo število pa lahko po potrebi razširite.", [
           ("@slika", entitete(
               ("ZDRAVNIK", ["#id_zdravnika", "ime", "priimek", "naslov", "telefon"]),
               ("SPECIALIZACIJA", ["#id_specializacije", "področje"]),
               ("ZDRAVNIK_SPECIALIZACIJA", ["#→id_zdravnika", "#→id_specializacije"]),
               ("PACIENT", ["#št_kartice", "ime", "priimek", "naslov"]),
               ("PREGLED", ["#id_pregleda", "→id_zdravnika", "→št_kartice", "datum", "ura", "diagnoza", "zdravljenje"]),
               razmerja=["ZDRAVNIK 1 : N ZDRAVNIK_SPECIALIZACIJA", "SPECIALIZACIJA 1 : N ZDRAVNIK_SPECIALIZACIJA",
                         "ZDRAVNIK 1 : N PREGLED", "PACIENT 1 : N PREGLED"])),
           ("!Entitete ZDRAVNIK, SPECIALIZACIJA, PACIENT, PREGLED (in vmesna ZDRAVNIK_SPECIALIZACIJA)", ""),
       ]),
       P(2, "V diagramu označite števnost in vse števnosti oblike N:M ustrezno razrešite.", [
           ("!ZDRAVNIK M : N SPECIALIZACIJA razrešimo z vmesno entiteto ZDRAVNIK_SPECIALIZACIJA (dve razmerji 1 : N).", ""),
           ("!ZDRAVNIK 1 : N PREGLED, PACIENT 1 : N PREGLED", "Pregled hkrati razreši razmerje M : N med zdravniki in pacienti."),
       ]),
       P(2, "Za vsako entiteto označite primarni ključ in za dva od njih utemeljite izbiro.", [
           ("!ZDRAVNIK: id_zdravnika", "Noben opisani atribut (ime, priimek …) zdravnika ne določa enolično, zato dodamo umetni ključ."),
           ("!PACIENT: št_kartice", "Številka zdravstvene kartice že enolično določa pacienta."),
           ("!SPECIALIZACIJA: id_specializacije; PREGLED: id_pregleda", ""),
       ]),
       P(2, "Na diagramu označite vse tuje ključe, ki nastopajo v vašem modelu.", [
           ("!ZDRAVNIK_SPECIALIZACIJA: id_zdravnika, id_specializacije; PREGLED: id_zdravnika, št_kartice", "ZDRAVNIK, SPECIALIZACIJA in PACIENT tujih ključev nimajo."),
       ])]),

    N(["preglednice"],
      "V Butalah so odprli trgovino z izdelki za zdravo prehrano. Lastnica Marička si je izdelala spodnjo preglednico s seznamom artiklov.",
      [P(None, "", slika=ARTIKLI),
       P(None, "Pomagate si lahko s funkcijami `MID(besedilo; zacetek; stevilo)`, `CONCAT(besedilo1; besedilo2; …)`, `IF(X; A; B)`, `COUNTIF(obseg; pogoj)` in `SUMIF(obseg; pogoj; obseg_seštevanja)`."),
       P(2, "V celico F6 vstavite formulo za izračun prodajne cene: prodajna cena = proizvodna cena + proizvodna cena · DDV + (proizvodna cena + proizvodna cena · DDV) · marža. Formulo oblikujte tako, da jo lahko kopirate navzdol.", [
           ("!=E6+E6*$E$2+(E6+E6*$E$2)*$E$3", "DDV (E2) in maržo (E3) zaklenemo z $."),
       ]),
       P(3, "Nove kode artiklov naj bodo sestavljene iz prvih dveh znakov stare kode, prvega znaka naziva artikla in roka uporabe. V celico G6 vstavite ustrezno formulo, ki jo lahko kopirate navzdol.", [
           ("!=CONCAT(MID(B6;1;2);MID(C6;1;1);D6)", "Za M0062, Ovseni kosmiči, 12 dobimo M0O12."),
       ]),
       P(1, "V celico F17 vstavite formulo, ki bo preštela, koliko artiklov ima rok uporabe krajši od roka uporabe v celici H2.", [
           ("!=COUNTIF(D6:D12;\"<\"&H2)", "ali =COUNTIF(D6:D12;CONCAT(\"<\";H2))"),
       ]),
       P(2, "V celico F19 vstavite formulo, ki bo primerjala rok uporabe ajdove kaše in basmati riža ter izpisala »Ajdova kaša ima daljši rok uporabe.«, »Basmati riž ima daljši rok uporabe.« ali »Ajdova kaša in basmati riž imata enak rok uporabe.«", [
           ("!=IF(D7>D11;\"Ajdova kaša ima daljši rok uporabe.\";IF(D7<D11;\"Basmati riž ima daljši rok uporabe.\";\"Ajdova kaša in basmati riž imata enak rok uporabe.\"))", "Tri možnosti zahtevajo gnezdeni IF. Tu sta roka enaka (10), zato se izpiše tretje besedilo."),
       ]),
       P(2, "V celico F21 vstavite formulo, ki bo seštela prodajne cene tistih artiklov, ki imajo rok uporabe krajši od roka v celici H2.", [
           ("!=SUMIF(D6:D12;\"<\"&H2;F6:F12)", "Pogoj preverjamo v stolpcu D, seštevamo stolpec F."),
       ])]),
]
