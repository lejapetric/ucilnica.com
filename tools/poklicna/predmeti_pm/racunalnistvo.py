# Računalništvo kot drugi predmet poklicne mature (tehnik računalništva), po predmetnem izpitnem
# katalogu: 1. del pisnega izpita 22 točk, 2. del 48 točk, ustni izpit 30 točk.
from predmeti_pm import P, D, T

PREDMET = dict(
    ime="Računalništvo",
    rod="računalništva",
    osnova="informatika",
    opis="Računalništvo kot drugi predmet poklicne mature za tehnike računalništva: strojna oprema, računalniška omrežja, podatkovne baze, algoritmi in programiranje ter spletne tehnologije.",
    kartica="Drugi predmet za tehnike računalništva: strojna oprema, omrežja, podatkovne baze, programiranje in splet.",
    sklopi={
        1: ("Strojna oprema", "Zgradba računalnika, enote, predstavitev podatkov."),
        2: ("Računalniška omrežja", "Modeli OSI in TCP/IP, IPv4 in IPv6, podomrežja, VLAN, varnost."),
        3: ("Podatkovne baze", "ER model, relacijski model, normalizacija, SQL in NoSQL."),
        4: ("Programiranje in splet", "Algoritmi, podatkovne strukture, OOP, HTML in CSS."),
    },
    meta=[("1", "Izpitna pola"), ("22 + 48", "Točk pisno"), ("30", "Točk ustno"), ("2.", "Predmet PM")],
    izpit=[
        "Računalništvo je <strong>drugi predmet</strong> poklicne mature v programu <strong>tehnik računalništva</strong>. Izpit ima pisni (70 točk) in ustni del (30 točk).",
        "Pisna pola ima <strong>1. del</strong> (22 točk) s krajšimi nalogami iz vseh področij in <strong>2. del</strong> (48 točk) s strukturiranimi nalogami: naslavljanje omrežij, načrt podatkovne baze in poizvedbe SQL, algoritmi in programska koda, spletna stran. Dovoljeno je žepno računalo brez programiranja.",
        "<strong>Ustni izpit</strong>: tri vprašanja iz različnih področij, pogosto ob shemi omrežja, kodi ali konfiguraciji.",
    ],
    pole_opis="Vadbene pole v zgradbi poklicne mature: 1. del s krajšimi nalogami (22 točk) in 2. del s strukturiranimi nalogami (48 točk).",
    katalog=("Predmetni izpitni katalog za poklicno maturo, računalništvo", "https://www.ric.si/poklicna-matura/predmeti/drugi-predmet/"),
)

POGLAVJA = [
    P(1, "rac_strojna_oprema", "Strojna oprema in predstavitev podatkov", "Von Neumannova arhitektura, procesor, pomnilniki, vodila, vhodno-izhodne enote, številski sistemi.",
      "Zgradba računalnika in zapis podatkov v njem.",
      ["opiše zgradbo računalnika in naloge procesorja, pomnilnika in vodil,", "loči vrste pomnilnikov (registri, predpomnilnik, RAM, ROM, SSD, HDD),", "pretvarja med številskimi sistemi in računa velikosti podatkov."],
      "1. del pole in ustni izpit.",
      ["Zamenjaš 1 KiB (1024 B) in 1 kB (1000 B).", "RAM opišeš kot trajni pomnilnik.", "Pri pretvorbi prebereš ostanke v napačnem vrstnem redu."],
      [D("Zgradba računalnika", "Procesor, pomnilnik, vodila, enote.", """
**Von Neumannova arhitektura**: procesor (krmilna enota, aritmetično-logična enota, registri), pomnilnik za program in podatke, vhodno-izhodne enote, povezane z **vodili** (podatkovno, naslovno, krmilno). Cikel ukaza: prevzem – dekodiranje – izvršitev.

| Pomnilnik | Lastnost |
| registri, predpomnilnik (L1–L3) | najhitrejši, majhni, v procesorju |
| RAM (DDR) | delovni, izgubi vsebino ob izklopu |
| ROM / flash (UEFI) | trajni, zagon |
| SSD (NVMe, SATA) | trajni, hiter, brez gibljivih delov |
| HDD | trajni, magnetni, počasnejši, cenejši na GB |

Matična plošča: podnožje CPU, čipovje, reže RAM, PCIe, M.2, SATA, USB. Napajalnik (W, izkoristek 80 PLUS).""",
         T("Izberi komponente", "Za grafično delo izberi pomnilnik in disk ter utemelji.", "»izberi«, »konfiguracija«.", "strojna oprema",
           ("Zahteve.", "Veliki projekti, hitro nalaganje."),
           ("RAM.", "32 GB DDR5 (velike datoteke v delovnem pomnilniku)."),
           ("Disk.", "NVMe SSD za sistem in projekte, HDD za arhiv."))),
       D("Predstavitev podatkov", "Številski sistemi, kodiranje, velikosti.", """
| Desetiško | Dvojiško | Šestnajstiško |
| 10 | 1010 | A |
| 255 | 1111 1111 | FF |

- **bit**, **bajt** = 8 bitov; 1 KiB = 1024 B, 1 MiB = 1024 KiB (predpone SI: 1 kB = 1000 B),
- znaki: ASCII (7 bitov), **UTF-8** (1–4 bajte),
- slika: velikost = širina × višina × barvna globina (24 bitov = 3 B na piksel),
- negativna cela števila: dvojiški komplement.""",
         T("Velikost slike", "Nestisnjena slika 1920 × 1080 s 24-bitno barvo. Velikost v MiB?", "»velikost datoteke«.", "podatki; velikost",
           ("Število pikslov.", "1920 · 1080 = 2 073 600."),
           ("Bajti.", "× 3 B = 6 220 800 B."),
           ("MiB.", "6 220 800 / 1 048 576 ≈ 5,93 MiB.")))]),

    P(2, "rac_omrezja_osnove", "Omrežni modeli in naprave", "OSI in TCP/IP, protokoli, MAC naslov, stikalo, usmerjevalnik, mediji, brezžična omrežja.",
      "Kako podatki potujejo po omrežju in katera naprava dela na kateri plasti.",
      ["našteje plasti modela OSI in TCP/IP ter protokole,", "loči stikalo, usmerjevalnik, dostopno točko in požarni zid,", "pozna prenosne medije (UTP, optika) in brezžična omrežja Wi-Fi."],
      "1. del pole in ustni izpit.",
      ["Stikalo umestiš na 3. plast (dela z MAC na 2.).", "TCP in UDP zamenjana (TCP zanesljiv, UDP brez potrditev).", "DNS in DHCP zamenjana."],
      [D("Modeli in protokoli", "OSI, TCP/IP.", """
| OSI plast | Enota | Primeri |
| 7 aplikacijska | podatki | HTTP(S), DNS, SMTP, FTP, SSH |
| 6 predstavitvena, 5 sejna | | TLS, kodiranje |
| 4 transportna | segment | TCP (zanesljiv, povezava), UDP (hiter, brez potrditev) |
| 3 omrežna | paket | IP, ICMP; usmerjevalnik |
| 2 povezavna | okvir | Ethernet, MAC naslov; stikalo |
| 1 fizična | bit | kabel, radijski signal |

Vrata: HTTP 80, HTTPS 443, SSH 22, DNS 53, DHCP 67/68. **DHCP** dodeli IP naslove, **DNS** prevaja imena v IP, **ARP** IP v MAC.""",
         T("Umesti protokol", "Na kateri plasti dela in kaj počne DNS?", "»plast«, »protokol«.", "OSI; DNS",
           ("Plast.", "Aplikacijska (7)."),
           ("Transport.", "Običajno UDP, vrata 53."),
           ("Naloga.", "Prevede www.primer.si v IP naslov."))),
       D("Naprave in mediji", "Stikalo, usmerjevalnik, kabli, Wi-Fi.", """
- **stikalo** (switch): posreduje okvirje po MAC tabeli znotraj LAN,
- **usmerjevalnik** (router): povezuje omrežja, izbira pot po usmerjevalni tabeli, pogosto NAT,
- **požarni zid**: filtrira promet po pravilih,
- **dostopna točka**: brezžični dostop, standardi Wi-Fi 5 (802.11ac), Wi-Fi 6 (ax); zaščita WPA2/WPA3,
- mediji: **UTP** Cat5e/6 (do 100 m), **optika** (enorodovna za velike razdalje, večrodovna), topologije zvezda, obroč, mreža.""",
         T("Izberi napravo", "Dve ločeni omrežji 192.168.1.0/24 in 192.168.2.0/24 morata komunicirati. Katera naprava?", "»poveži omrežji«.", "usmerjevalnik",
           ("Ugotovi.", "Različni podomrežji → potrebna 3. plast."),
           ("Naprava.", "Usmerjevalnik (ali L3 stikalo)."),
           ("Nastavitev.", "Vsak računalnik ima privzeti prehod = vmesnik usmerjevalnika.")))]),

    P(2, "rac_naslavljanje", "IP naslavljanje, podomrežja in VLAN", "IPv4, maska, CIDR, podomrežja, zasebni naslovi, NAT, IPv6, VLAN, varnost omrežij.",
      "Najpogostejša računska naloga: razdelitev naslovnega prostora na podomrežja.",
      ["izračuna omrežni in razpršeni naslov, število gostiteljev in obseg naslovov,", "razdeli omrežje na podomrežja (tudi VLSM),", "pozna IPv6 zapis, VLAN in osnovne varnostne ukrepe (ACL, VPN, segmentacija)."],
      "2. del pole (naslavljanje) in ustni izpit.",
      ["Pozabiš odšteti 2 naslova (omrežni in razpršeni).", "Maska /26 = 255.255.255.192 (ne .128).", "IPv6 skrajšaš z več kot enim ::."],
      [D("IPv4 in podomrežja", "Maska, CIDR, izračun.", """
IPv4: 32 bitov, 4 okteti. **Maska** loči omrežni in gostiteljski del: /24 = 255.255.255.0.

> **Število gostiteljev:** 2^(32 − n) − 2. **Velikost bloka** v zadnjem oktetu: 256 − vrednost maske.

| CIDR | Maska | Gostiteljev |
| /24 | 255.255.255.0 | 254 |
| /25 | .128 | 126 |
| /26 | .192 | 62 |
| /27 | .224 | 30 |
| /30 | .252 | 2 (povezava med usmerjevalnikoma) |

Zasebni naslovi: 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16; v internet prek **NAT**.""",
         T("Izračunaj podomrežje", "Naslov 192.168.10.77/27. Omrežni, razpršeni naslov in obseg gostiteljev?", "»omrežni naslov«, »broadcast«.", "IPv4; podomrežje",
           ("Velikost bloka.", "/27 → maska .224 → blok 32."),
           ("Omrežje.", "77 leži v bloku 64–95 → 192.168.10.64."),
           ("Razpršeni in obseg.", "192.168.10.95; gostitelji .65–.94 (30)."))),
       D("IPv6, VLAN in varnost", "Novejši naslovi in segmentacija.", """
**IPv6**: 128 bitov, 8 skupin po 4 šestnajstiške števke: 2001:0db8:0000:0000:0000:ff00:0042:8329 → 2001:db8::ff00:42:8329 (vodilne ničle izpustiš, en sam :: za zaporedje ničel). Predpona običajno /64. Vrste: globalni unicast, link-local (fe80::), multicast.

**VLAN** loči eno fizično stikalo na več logičnih omrežij (oddelki, gostje); trunk povezava prenaša več VLAN-ov (802.1Q); med VLAN-i usmerja usmerjevalnik.

Varnost: močna gesla, WPA3, posodobitve, ACL, požarni zid, VPN, segmentacija, varnostne kopije, zaščita pred zlonamerno kodo in lažnim predstavljanjem (phishing).""",
         T("Skrajšaj IPv6", "Skrajšaj 2001:0db8:0000:0000:0001:0000:0000:0001.", "»skrajšaj«, »IPv6«.", "IPv6",
           ("Odstrani vodilne ničle.", "2001:db8:0:0:1:0:0:1."),
           ("Najdaljše zaporedje ničel nadomesti s ::.", "Dve enako dolgi: izberi prvo."),
           ("Rezultat.", "2001:db8::1:0:0:1.")))]),

    P(3, "rac_podatkovne_baze", "Podatkovne baze in SQL", "ER model, relacijski model, ključi, normalizacija, SQL: SELECT, JOIN, GROUP BY, DML, DDL, NoSQL.",
      "Načrtovanje baze in poizvedbe SQL so stalni del 2. dela pole.",
      ["nariše ER diagram z entitetami, atributi in povezavami (1:1, 1:N, M:N),", "pretvori ER model v relacijske tabele s primarnimi in tujimi ključi ter normalizira do 3NF,", "napiše poizvedbe SQL (SELECT, JOIN, GROUP BY, HAVING, INSERT, UPDATE, DELETE, CREATE TABLE) in pozna NoSQL."],
      "2. del pole (načrt baze, poizvedbe).",
      ["Povezavo M:N pustiš brez vmesne tabele.", "WHERE namesto HAVING pri pogoju nad agregatom.", "Pri JOIN pozabiš pogoj povezovanja."],
      [D("Načrtovanje baze", "ER, relacije, normalizacija.", """
**Entiteta** (dijak), **atribut** (ime), **povezava** (dijak – obiskuje – predmet). Kardinalnost 1:1, 1:N, M:N.

Pretvorba v tabele: vsaka entiteta tabela; 1:N → tuji ključ na strani N; **M:N → vmesna tabela** s tujima ključema.

| Normalna oblika | Pogoj |
| 1NF | atomarne vrednosti, brez ponavljajočih skupin |
| 2NF | 1NF + vsi atributi odvisni od celega ključa |
| 3NF | 2NF + ni tranzitivnih odvisnosti |

Integriteta: primarni ključ enoličen in ne NULL, tuji ključ kaže na obstoječi zapis.""",
         T("Od ER do tabel", "Dijak se lahko vpiše v več krožkov, krožek ima več dijakov. Zapiši tabele.", "»relacijski model«, »M:N«.", "ER; M:N",
           ("Entitete.", "Dijak(id, ime, priimek), Krozek(id, naziv)."),
           ("Povezava M:N.", "Vmesna tabela Vpis(dijak_id, krozek_id, datum)."),
           ("Ključi.", "PK v Vpis = (dijak_id, krozek_id), oba sta tudi FK."))),
       D("SQL", "Poizvedbe in spremembe.", """
| Ukaz | Primer |
| SELECT … WHERE … ORDER BY | SELECT ime FROM Dijak WHERE razred = '4A' ORDER BY priimek; |
| JOIN | SELECT d.ime, k.naziv FROM Dijak d JOIN Vpis v ON d.id = v.dijak_id JOIN Krozek k ON k.id = v.krozek_id; |
| agregati | COUNT, SUM, AVG, MIN, MAX |
| GROUP BY … HAVING | SELECT razred, COUNT(*) FROM Dijak GROUP BY razred HAVING COUNT(*) > 25; |
| DML | INSERT INTO …, UPDATE … SET … WHERE …, DELETE FROM … WHERE … |
| DDL | CREATE TABLE, ALTER TABLE, DROP TABLE |

**NoSQL**: dokumentne (MongoDB, JSON), ključ-vrednost (Redis), stolpčne, grafne baze; prilagodljiva shema, horizontalno skaliranje.""",
         T("Poizvedba z združevanjem", "Izpiši naziv vsakega krožka in število vpisanih dijakov, samo krožke z vsaj 10 dijaki.", "»število«, »za vsak«, »vsaj«.", "SQL; GROUP BY",
           ("Tabele in povezava.", "Krozek JOIN Vpis ON k.id = v.krozek_id."),
           ("Združevanje.", "GROUP BY k.naziv, COUNT(v.dijak_id)."),
           ("Pogoj nad agregatom.", "HAVING COUNT(v.dijak_id) >= 10.")))]),

    P(4, "rac_algoritmi_programiranje", "Algoritmi in programiranje", "Diagram poteka, spremenljivke, pogoji, zanke, funkcije, tabele, iskanje in urejanje, OOP.",
      "Branje in pisanje kode ter algoritmično razmišljanje.",
      ["zapiše algoritem z diagramom poteka ali psevdokodo,", "uporablja spremenljivke, pogojne stavke, zanke, funkcije in tabele,", "pozna linearno in dvojiško iskanje, urejanje ter osnove objektnega programiranja (razred, objekt, dedovanje)."],
      "2. del pole (sledenje kodi, dopolnjevanje, pisanje) in ustni izpit.",
      ["Zanka teče eno ponovitev preveč (indeksi od 0).", "Dvojiško iskanje na neurejeni tabeli.", "Razred in objekt zamenjana."],
      [D("Osnove programiranja", "Kontrolne strukture in funkcije.", """
| Struktura | Primer (Python) |
| pogoj | if x > 0: … elif x == 0: … else: … |
| zanka s štetjem | for i in range(1, 11): |
| zanka s pogojem | while vsota < 100: |
| funkcija | def ploscina(a, b): return a * b |
| seznam (tabela) | t = [3, 7, 1]; t[0] je prvi element |

**Sledenje kodi**: tabela vrednosti spremenljivk po vsakem koraku. Iskanje: **linearno** O(n), **dvojiško** O(log n) na urejeni tabeli. Urejanje: mehurčno, z vstavljanjem, izbiranjem O(n²), quicksort/mergesort O(n log n).""",
         T("Sledi kodi", "Kaj izpiše: s = 0; for i in range(1, 6): if i % 2 == 1: s += i; print(s)?", "»kaj izpiše«, »sledenje«.", "zanka; pogoj",
           ("Vrednosti i.", "1, 2, 3, 4, 5."),
           ("Liha i prištej.", "s = 1 + 3 + 5."),
           ("Izpis.", "9."))),
       D("Objektno programiranje", "Razred, objekt, enkapsulacija, dedovanje, polimorfizem.", """
**Razred** je načrt (lastnosti in metode), **objekt** je primerek razreda. Načela:

- **enkapsulacija**: podatki so skriti (private), dostop prek metod (get/set),
- **dedovanje**: podrazred prevzame lastnosti nadrazreda (Avto extends Vozilo),
- **polimorfizem**: ista metoda se v podrazredih obnaša različno (prekrivanje),
- **konstruktor** ustvari in inicializira objekt.

Primer: razred Racun z atributom stanje in metodama polog(znesek) ter dvig(znesek), ki preveri, ali je stanja dovolj.""",
         T("Načrtuj razred", "Napiši razred Pravokotnik z atributoma a, b in metodo ploscina.", "»razred«, »metoda«.", "OOP; razred",
           ("Konstruktor.", "def __init__(self, a, b): self.a = a; self.b = b"),
           ("Metoda.", "def ploscina(self): return self.a * self.b"),
           ("Uporaba.", "p = Pravokotnik(3, 4); p.ploscina() → 12.")))]),

    P(4, "rac_splet", "Spletne tehnologije", "HTML zgradba, semantični elementi, obrazci, CSS izbirniki, škatlasti model, flexbox, odzivnost, HTTP.",
      "Izdelava preprostih spletnih strani s HTML in CSS.",
      ["napiše pravilno strukturiran HTML dokument s semantičnimi elementi, povezavami, slikami, tabelami in obrazci,", "oblikuje strani s CSS (izbirniki, škatlasti model, flexbox, medijske poizvedbe),", "pozna delovanje spleta: odjemalec, strežnik, HTTP, URL."],
      "2. del pole (koda) in ustni izpit.",
      ["Izbirnik razreda .ime zamenjaš z id #ime.", "Slika brez atributa alt.", "Margin in padding zamenjana."],
      [D("HTML", "Zgradba in elementi.", """
Osnova: &lt;!DOCTYPE html&gt;, &lt;html lang="sl"&gt;, &lt;head&gt; (meta charset, title, povezava na CSS), &lt;body&gt;.

| Element | Namen |
| header, nav, main, section, article, footer | semantična zgradba |
| h1–h6, p, ul/ol/li | besedilo in seznami |
| a href | povezava |
| img src alt | slika (alt za dostopnost) |
| table, tr, th, td | tabela |
| form, input, label, select, button | obrazec (action, method GET/POST) |""",
         T("Napiši obrazec", "Napiši obrazec za prijavo na novice z e-naslovom in gumbom.", "»obrazec«, »input«.", "HTML; obrazec",
           ("Element form.", "&lt;form action=\"/prijava\" method=\"post\"&gt;"),
           ("Polje z oznako.", "&lt;label for=\"mail\"&gt;E-naslov&lt;/label&gt; &lt;input type=\"email\" id=\"mail\" name=\"mail\" required&gt;"),
           ("Gumb.", "&lt;button type=\"submit\"&gt;Prijavi se&lt;/button&gt;&lt;/form&gt;"))),
       D("CSS in odzivnost", "Izbirniki, škatlasti model, flexbox.", """
| Izbirnik | Primer |
| element | p { color: navy; } |
| razred | .opomba { … } |
| id | #glava { … } |
| potomec | nav a { … } |
| psevdorazred | a:hover { … } |

**Škatlasti model**: vsebina + padding (notranji rob) + border + margin (zunanji rob); box-sizing: border-box vključi padding in rob v širino.

**Flexbox**: display: flex; justify-content (glavna os), align-items (prečna), flex-wrap. **Odzivnost**: meta viewport, relativne enote (%, rem, vw), @media (max-width: 600px) { … }.""",
         T("Postavi menijske povezave v vrsto", "Povezave v nav naj bodo v eni vrsti z razmikom, na telefonu ena pod drugo.", "»flex«, »media«.", "CSS; flexbox",
           ("Vrsta.", "nav { display: flex; gap: 1rem; }"),
           ("Poravnava.", "justify-content: center;"),
           ("Telefon.", "@media (max-width: 600px) { nav { flex-direction: column; } }")))]),
]
