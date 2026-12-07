LETO, ROK, DATUM = 2023, "spomladanski", "ponedeljek, 12. junij 2023"
RIC = {
    1: "https://www.ric.si/mma/M231-451-1-1.pdf/20231009131954/?m=1696850394",
    2: "https://www.ric.si/mma/M231-451-1-2.pdf/20231009132005/?m=1696850405",
    "ocenjevanje": "https://www.ric.si/mma/M231-451-1-3.pdf/20231009132014/?m=1696850414",
}

BLOK = preglednica([
    ["", "", "", "", "", "", ""],
    ["", "", "", "", "", "", ""],
    ["", 150, 100, 60, 30, 10, ""],
    ["", 100, 80, 60, 40, 30, ""],
    ["", 60, 60, 60, 60, 60, ""],
    ["", 30, 70, 60, 50, 80, ""],
    ["", 10, 30, 60, 80, 90, ""],
    ["", "", "", "", "", "", ""],
    ["", "", "", "", "", "", ""],
])

POLA1 = [
    N(["programiranje"],
      "Kakšno vrednost ima spremenljivka `p` po izvedbi navedenega zaporedja ukazov?",
      [P(None, "", slika=koda("p = 31 / 4\nt = int(p + 0.45)\nk = p + t + p*t\nt = t % 3\np = int(k) // t+1")),
       P(1, "", [
           (None, "p = 7,75; t = int(8,2) = 8"),
           (None, "k = 7,75 + 8 + 62 = 77,75; t = 8 % 3 = 2"),
           ("!p = 77 // 2 + 1 = 38 + 1 = 39", "Celoštevilsko deljenje `//` ima prednost pred seštevanjem, zato se 1 prišteje šele na koncu."),
       ])]),

    N(["omrezja"],
      "Spodnji naslov IPv6 napišite v najbolj okrajšani možni različici: `0009:0000:0000:0000:1000:0000:0B30:0000`",
      [P(1, "", [
           (None, "V vsaki skupini izpustimo vodilne ničle: 9:0:0:0:1000:0:B30:0."),
           ("!9::1000:0:B30:0", "Najdaljše zaporedje ničelnih skupin (tri) nadomestimo z `::`; to smemo narediti le enkrat."),
       ])]),

    N(["slika", "zapis_podatkov"],
      "Fotografije v računalniku običajno predstavimo z rastrskim zapisom. Imamo sliko velikosti 600 × 800 točk; vsaka točka ima tri barvne komponente, vsako zapišemo z 8 biti. Koliko prostora zasede slika v nestisnjeni obliki?",
      [P(1, "", [
           (None, "600 · 800 = 480 000 točk, vsaka zasede 3 · 8 bitov = 3 B"),
           ("!480 000 · 3 B = 1 440 000 B ≈ 1,44 MB (11 520 000 bitov)", ""),
       ])]),

    N(["slika"],
      "Metka Hitra je Petru Zmedi prinesla sliko cvetočega sadnega vrta, ki jo je naslikala z akvareli na risalni papir. Prosila ga je, da sliko digitalizira, ker jo želi objaviti natisnjeno v šolski publikaciji. "
      "Zapišite, kateri barvni model je pravi, da bo slika primerna za tisk v čim višji kakovosti, ter odgovor utemeljite.",
      [P(1, "", [
           ("!CMYK", "Slika bo natisnjena na papir, kjer se barve mešajo snovno (subtraktivno), tako kot pri tiskarskih barvilih C, M, Y in K."),
       ])]),

    N(["zvok"],
      "Impro skupina Veseli Butalci je naredila zvočni posnetek igre in ga želi ponuditi na spletni strani kot poddajo (podcast). Svetujte jim, katero obliko zapisa naj izberejo, da bo datoteka čim manjša. Utemeljite.",
      [P(1, "", [
           ("!MP3 (ali drug izgubni zapis, npr. AAC, Opus)", "Izgubno stiskanje ustvari majhno datoteko, kakovost pa za govor ostane dovolj dobra."),
       ])]),

    N(["komuniciranje"],
      "Peter Zmeda želi poklicati Manco Krasno in ji predlagati, da gresta skupaj v kino. Ker zna njegov brat Pavel zelo dobro oponašati njegov govor, ga skrbi, da Manca ne bo verjela, da govori z njim.",
      [P(2, "Kaj lahko Peter naredi, da bo Manca prepričana, da v resnici govori z njim? Opišite primer komunikacije, s katerim utemeljujete odgovor.", [
           ("!Uporabita skupno skrivnost, ki jo poznata samo onadva.", "S tem se Peter avtenticira (dokaže identiteto)."),
           ("!Primer: Manca ga vpraša, kje sta se prvič srečala; pravilen odgovor pozna samo Peter.", "Možna je tudi uporaba para javnega in zasebnega ključa (digitalni podpis)."),
       ])]),

    N(["temeljni_pojmi"],
      "Človek z interpretacijo podatkov oblikuje informacijo.",
      [P(2, "Ali si lahko iz vsakega podatka ustvarimo informacijo? Odgovor utemeljite s primerom.", [
           ("!Ne.", ""),
           ("!Prejemnik zgradi informacijo na podlagi predznanja; brez njega (ali če iz podatka ne izve nič novega) informacije ne dobi.", "Primer: podatek »37,8« brez vedenja, da gre za telesno temperaturo, nam ne pove ničesar."),
       ])]),

    N(["temeljni_pojmi"],
      "Pavle Zaropotaj, sodnik in župan Višnje Gore, se je odločil, da bo beležil imena polžev, ki bodo zmagali na dirkah. Jurček Griža mu bo po vsaki tekmi sporočal podatke.",
      [P(1, "Na tekmi je sodelovalo 64 polžev, pred tekmo so vsi imeli enako možnost za zmago. Koliko informacije je prejel Pavle, ko mu je Jurček sporočil, kateri polž je prvi prilezel na cilj?", [
           ("I = log_{2} 64", ""),
           ("!6 bitov", ""),
       ]),
       P(1, "Pred tekmo je Jurček Pavlu sporočil, da ima eden od polžev poškodovano hišico in ni več aerodinamičen. Ali se je količina informacije, ki jo je po tekmi sporočil, spremenila? Utemeljite.", [
           ("!Zmanjšala se je.", "Polži nimajo več enakih možnosti za zmago, zato je izid manj negotov in sporočilo prinese manj informacije."),
           (None, "Sprejeto je tudi utemeljeno mnenje, da hišica na izid ne vpliva in količina ostane enaka."),
       ])]),

    N(["preglednice"],
      "V programih za preglednice lahko nad bloki celic izvedemo operacije. Na primer `MAX(B3:F7)` vrne 150, kjer B3:F7 predstavlja blok (pravokotnik), nad katerim smo izvedli operacijo MAX.",
      [P(None, "", slika=BLOK),
       P(1, "Koliko je vrednost izraza `MAX(D4:F6)`?", [
           (None, "Blok D4:F6 vsebuje vrednosti 60, 40, 30, 60, 60, 60, 60, 50, 80."),
           ("!80", "To je vrednost v celici F6."),
       ]),
       P(1, "Koliko je vrednost izraza `MAX(C6:F6; C3:E7)`?", [
           (None, "Funkcija išče največjo vrednost v obeh blokih skupaj. Blok C3:E7 vsebuje celico C3 = 100."),
           ("!100", ""),
       ])]),

    N(["temeljni_pojmi", "algoritem"],
      "Peter Zmeda je v živalskem vrtu našel zapise o starših in potomcih neke čudne živali (vsak primerek je ženskega ali moškega spola). V vsaki vrstici so oče, mati in potomec: »A, B: C« pomeni, da sta imela oče A in mati B potomca C. Zapisi:",
      [P(None, "", slika=koda("A, B: C\nC, B: D\nA, D: B")),
       P(1, "Kdo je ded osebe D po očetovi strani?", [
           (None, "Oče osebe D je C (druga vrstica), oče osebe C pa A (prva vrstica)."),
           ("!A", ""),
       ]),
       P(2, "Kaj je narobe v zgornjih podatkih, da bi bili resnični? Utemeljite.", [
           (None, "Mati osebe D je B (druga vrstica), mati osebe B pa D (tretja vrstica)."),
           ("!D je sama sebi babica po materini strani.", "Če podatke narišemo kot usmerjen graf (starš → potomec), osebe B, C in D tvorijo cikel, kar v rodovniku ni mogoče."),
       ])]),

    N(["programska_oprema"],
      "Naprave (računalniki, tablice, telefoni, parkirni avtomati …) potrebujejo operacijski sistem, katerega osnovna naloga je upravljanje z viri.",
      [P(1, "Opišite konkreten primer, kako operacijski sistem upravlja vhodno-izhodne naprave.", [
           ("!Če dva procesa hkrati želita tiskati, OS poskrbi, da se najprej natisne en in nato drug dokument.", ""),
       ]),
       P(1, "Opišite konkreten primer, kako operacijski sistem upravlja s CPE.", [
           ("!Dvema procesoma, ki se navidezno izvajata hkrati, OS izmenoma dodeljuje procesor.", ""),
       ]),
       P(1, "Kaj se zgodi, če operacijskega sistema ne posodabljamo?", [
           ("!Ostanejo neodpravljene varnostne luknje, ki jih lahko napadalci izrabijo (kraja podatkov ipd.).", ""),
       ])]),

    N(["zapis_podatkov", "baze"],
      "V Butalah je 1. oktobra 2019 živelo 537 prebivalcev.",
      [P(1, "Peter bi vse prebivalce oštevilčil od 0 do 536. Najmanj koliko bitov potrebuje za zapis katerekoli številke?", [
           (None, "2^9 = 512 je premalo (števila do 511), 2^{10} = 1024 zadošča."),
           ("!10 bitov", ""),
       ]),
       P(1, "V Sloveniji je tedaj živelo 2 094 060 prebivalcev. Najmanj koliko bitov bi potrebovali za številke od 0 do 2 094 059?", [
           (None, "2^{20} = 1 048 576 < 2 094 059 < 2^{21} = 2 097 152"),
           ("!21 bitov", ""),
       ]),
       P(1, "Tabela Oseba ima atribute: ime, priimek, starost, naslov, številka čevlja in ŠB (številka Butalca). Katerega lahko uporabimo za primarni ključ? Utemeljite.", [
           ("!ŠB", "Vsak Butalec ima enolično številko; ostali atributi se lahko pri različnih osebah ponovijo."),
       ])]),

    N(["programiranje", "algoritem"],
      "Tabela celih števil je lahko permutacija ali pa ne.",
      [P(4, "Dopolnite funkcijo `jePermutacija(tabela)`, ki ugotovi, ali tabela predstavlja permutacijo števil od 1 do n, kjer je n dolžina tabele. Na primer [1,2,3,4,5,6] in [4,2,3,6,1,5] sta permutaciji, [4,2,3,6,1,7] in [4,2,3,6,1,6] pa nista.", [
           ("@koda", "def jePermutacija(tabela):\n    n = len(tabela)\n    stevec = [0] * (n+1)\n    for i in range(n):\n        if tabela[i] > n or tabela[i] <= 0:\n            return False\n        stevec[tabela[i]] += 1\n    for i in range(1, n+1):\n        if stevec[i] != 1:\n            return False\n    return True",
            "V pomožni tabeli `stevec` štejemo, kolikokrat se pojavi vsaka vrednost (indeksi tabele tečejo od 0, vrednosti pa od 1, zato ima `stevec` n+1 mest)."),
           (None, "Vrednosti izven intervala 1 … n takoj zavrnemo. Na koncu se mora vsaka vrednost pojaviti natanko enkrat. Postopek ima linearno časovno zahtevnost."),
       ])]),

    N(["strojna_oprema", "slika"],
      "V računalniku imamo več vrst pomnilnih enot.",
      [P(2, "Peter je med šolskim letom posnel približno 1500 fotografij dijakov. V kateri vrsti pomnilniške enote ima shranjene slike? Utemeljite.", [
           ("!C", "Zunanji pomnilnik je obstojen; v ostalih bi slike izginile, ko bi zmanjkalo napajanja."),
       ], slika=izbire("V RAM-u.", "V delovnem pomnilniku.", "V zunanjem pomnilniku.", "V predpomnilniku.")),
       P(1, "Kaj se nahaja v predpomnilniku pred vklopom računalnika?", [
           ("!Nič.", "Predpomnilnik je hlapljiv: za hranjenje podatkov potrebuje električno energijo."),
       ]),
       P(2, "Fotografije so velike 2400 × 3600 točk z 24-bitno barvno globino. Najmanj kako velik medij potrebuje Peter za vse fotografije? (A 0,4 GB, B 4 GB, C 40 GB, D 400 GB) Utemeljite.", [
           (None, "Ena fotografija: 2400 · 3600 · 3 B = 25 920 000 B"),
           (None, "1500 · 25 920 000 B = 38 880 000 000 B ≈ 38,88 GB"),
           ("!C (40 GB)", ""),
       ])]),

    N(["programiranje", "algoritem"],
      "Peter Zmeda je na cesti našel listek z delom programa:",
      [P(None, "", slika=koda("stevila = [80, 77, 57, 58, 56, 78, 48, 82, 100, 59]\n\ndef KajDela(tabela, i):\n    for j in range(i+1, len(tabela)):\n        if tabela[j-1] > tabela[j]:\n            neki = tabela[j-1]\n            tabela[j-1] = tabela[j]\n            tabela[j] = neki")),
       P(1, "Kako je videti tabela `stevila` po klicu `KajDela(stevila, 3)`?", [
           (None, "Zanka primerja sosede od indeksa 3 naprej in večjega prestavi desno: 58↔56, 78↔48, 100↔59."),
           ("![80, 77, 57, 56, 58, 48, 78, 82, 59, 100]", ""),
       ]),
       P(2, "Opišite, kaj funkcija naredi (rezultat, ne posameznih korakov).", [
           ("!Največje število med indeksoma i (vključno) in koncem tabele postavi na zadnje mesto tabele.", "Gre za en prehod urejanja z mehurčki."),
       ]),
       P(2, "Kako lahko Peter s funkcijo `KajDela` uredi števila v tabeli, ne da bi uporabil drugo tabelo? Napišite program, ki funkcijo smiselno večkrat pokliče.", [
           ("@koda", "for i in range(len(stevila)-1, -1, -1):\n    KajDela(stevila, i)",
            "Ko kličemo z vse manjšim i, je del tabele od i+1 do konca že urejen; nov element na mestu i se premakne desno do svojega mesta (kot pri vstavljanju)."),
           (None, "Pravilno je tudi `len(stevila)`-krat poklicati `KajDela(stevila, 0)`: vsak prehod postavi naslednje največje število na pravo mesto."),
       ])]),
]

POLA2 = [
    N(["odlocanje"],
      "Na občini Butale želijo spodbuditi obrtnike in podjetnike, da bi razširili dejavnost in zaposlili nove, čim bolj izobražene Butalce. Podpirajo samo okolju prijazno delovanje, mlajši obrtniki pa potrebujejo več spodbude. "
      "Pripravili so razpis z rokom oddaje 3 mesece od objave in prosili Petra Zmedo, naj pripravi odločitveni model, ki bo kandidate pravilno razvrstil.",
      [P(1, "Določite vsaj pet merljivih kriterijev za odločitveni model.", [
           ("!Letni promet, načrt širitve, načrtovano število novozaposlenih, vrsta dejavnosti (okolju prijazna), starost podjetnika, stopnja izobrazbe zaposlenih, datum prijave", ""),
       ]),
       P(2, "Kateri kriterij/-i je/so izločitveni? Utemeljite.", [
           ("!Vrsta dejavnosti in datum prijave", "Kdor ni okolju prijazen ali prijavo odda po roku, izpade ne glede na ostale kriterije."),
       ]),
       P(2, "Kateri kriterij bi bil primeren za analizo »kaj – če«? Utemeljite.", [
           ("!Načrt širitve dejavnosti (ali število novozaposlenih)", "Kandidat lahko preveri, kako bi se njegova uvrstitev spremenila, če bi načrtoval večjo širitev oz. več zaposlitev."),
       ])]),

    N(["zapis_podatkov", "strojna_oprema"],
      "Podatki v pomnilnih enotah so zapisani v dvojiški obliki; da jih lahko uporabljamo, morajo biti urejeni, označeni in poimenovani.",
      [P(1, "Peter je v mobilnem telefonu iskal trdi disk, na katerem so datoteke s fotografijami, a ga ni našel. Na katerem mediju so shranjene?", [
           ("!Na pomnilniku flash (SSD oz. vgrajeni pomnilnik ali pomnilniška kartica).", ""),
       ]),
       P(1, "Naštejte tri vrste podatkov v datotekah (prva je že podana: besedilo).", [
           ("!Slike, zvok, video", ""),
       ]),
       P(1, "Ime datoteke sestoji iz imena in podaljška. Kaj nam običajno pove podaljšek?", [
           ("!Vrsto podatkov v datoteki in s tem, s katerim programom jo odpremo.", ""),
       ]),
       P(2, "Ali nam podaljšek vedno pove, ali so podatki zgoščeni? Utemeljite s primerom.", [
           ("!Običajno da: nezgoščena slika ima podaljšek bmp, zgoščena jpg.", ""),
           ("!Vendar ne vedno: podaljšek lahko poljubno spremenimo, datoteka pa še vedno hrani isto vrsto podatkov.", "Sodobni sistemi zato vrsto prepoznajo tudi po vsebini (začetnih bajtih) datoteke."),
       ])]),

    N(["zapis_podatkov"],
      "ISSN je mednarodna številka serijske publikacije s sedmimi desetiškimi števkami in kontrolno števko; je del kode EAN, ki jo zapišemo s črtno kodo. "
      "Koda EAN s številko ISSN sestoji iz štirih desetiških delov: vrste publikacije (trimestno število, npr. 977), številke ISSN brez kontrolne števke (sedem mest), številke izdaje (dve mesti) in kontrolne števke.",
      [P(3, "Koliko mest zavzema zapis kode EAN, če vsak del posebej zapišemo v dvojiškem sistemu?", [
           (None, "Za n-mestno desetiško število potrebujemo toliko bitov b, da je 2^b > 10^n − 1."),
           (None, "977 < 2^{10} = 1024 → 10 mest; 9 999 999 < 2^{24} ≈ 16,8 milijona → 24 mest"),
           (None, "99 < 2^7 = 128 → 7 mest; 9 < 2^4 = 16 → 4 mesta"),
           ("!10 + 24 + 7 + 4 = 45 mest", ""),
       ]),
       P(2, "Ali bi potrebovali manj mest, če bi kodo EAN kot celotno število zapisali v dvojiškem sistemu? Utemeljite.", [
           (None, "Koda EAN je 13-mestno desetiško število, torej največ 10^{13} − 1."),
           (None, "10^{13} − 1 = 10 · (10^3)^4 − 1 < 2^4 · (2^{10})^4 − 1 = 2^{44} − 1"),
           ("!Da: zadošča 44 mest (manj kot 45).", "Pri zapisu po delih vsak del zapravi nekaj neizkoriščenih kombinacij."),
       ])]),

    N(["programiranje", "algoritem"],
      "Ko pride Butalec na občino, vzame listek z zaporedno številko občana (ZŠO), desetmestno številko UUMMSSNNNK: ura, minuta in sekunda prihoda, trimestna zaporedna številka stranke v dnevu (NNN) in kontrolna številka K, ostanek pri deljenju UUMMSSNNN z 9. "
      "Policaj, ki je prišel ob 11:13:57 kot 24. stranka, ima ZŠO 1113570246 (1+1+1+3+5+7+0+2+4 = 24, ostanek pri deljenju z 9 je 6).",
      [P(4, "Določite ZŠO: župan (12:06:58, 27), županova žena (12:07:04, 28), Cefizelj (13:37:42, 42), pek (14:09:36, 55).", [
           (None, "Ostanek pri deljenju z 9 je enak ostanku vsote števk."),
           ("!župan: 120658027 → vsota 31 → K = 4 → 1206580274", ""),
           ("!žena: 120704028 → vsota 24 → K = 6 → 1207040286", ""),
           ("!Cefizelj: 133742042 → vsota 26 → K = 8 → 1337420428", ""),
           ("!pek: 140936055 → vsota 33 → K = 6 → 1409360556", ""),
       ]),
       P(3, "Napišite funkcijo `kolikoPredZSO(stevilka, vrsta)`, ki vrne −1, če ZŠO ni v vrsti, 0, če je Butalec prvi, sicer pa število Butalcev pred njim. V tabeli `vrsta` je na indeksu 0 ZŠO prvega Butalca itd.", [
           ("@koda", "def kolikoPredZSO(stevilka, vrsta):\n    i = 0\n    for zso in vrsta:\n        if zso == stevilka:\n            return i\n        i = i + 1\n    return -1",
            "Indeks elementa v vrsti je ravno število Butalcev pred njim."),
       ]),
       P(3, "Napišite funkcijo `izlociPrvega(vrsta)`, ki vrne prvo ZŠO in ostale elemente premakne naprej. Za skrajšanje tabele uporabite `skrajsaj(vrsta)`, ki odstrani zadnji element.", [
           ("@koda", "def izlociPrvega(vrsta):\n    naslednji = vrsta[0]\n    for i in range(1, len(vrsta)):\n        vrsta[i-1] = vrsta[i]\n    skrajsaj(vrsta)\n    return naslednji",
            "Prvo številko shranimo, preden jo prepišemo; po premiku je zadnji element podvojen, zato tabelo skrajšamo."),
       ])]),

    N(["baze"],
      "Podjetje Butpro bo upravljalo izposojevalnico plovil na butalskem jezeru. Plovila so različno stara, različnih vrst (čoln, pletna, pedalin, sup …), velikosti in oblik; stranki morajo znati povedati, ali je plovilo na voljo. "
      "Imajo seznam serviserjev s kontaktnimi podatki in za vsako plovilo evidenco servisiranja (kdo in kdaj). Plovila izposojajo domačinom in turistom; domačinom ob koncu sezone pošljejo zahvalo na naslov. "
      "Iz evidence izposoje morajo ugotoviti, ali je plovilo izposojeno, kdo in kdaj si ga je izposodil in kdaj ga je vrnil. Če je stranka kriva za poškodbo, ji pošljejo račun za popravilo.",
      [P(6, "Narišite diagram ER: določite entitete, razmerja med njimi in števnosti razmerij.", [
           ("!Osnovne entitete: PLOVILO, STRANKA, SERVISER", ""),
           ("!Vmesni entiteti: SERVIS in IZPOSOJA", "Nastaneta z normalizacijo razmerij M : N (plovilo–serviser, plovilo–stranka)."),
           ("!PLOVILO 1 : N SERVIS, SERVISER 1 : N SERVIS, PLOVILO 1 : N IZPOSOJA, STRANKA 1 : N IZPOSOJA", ""),
       ]),
       P(3, "Za vsako entiteto smiselno določite atribute in primarni ključ.", [
           ("@slika", entitete(
               ("PLOVILO", ["#id_plovila", "vrsta", "velikost", "oblika", "letnik"]),
               ("STRANKA", ["#id_stranke", "ime", "priimek", "naslov", "telefon", "domačin"]),
               ("SERVISER", ["#id_serviserja", "ime", "priimek", "telefon", "e-pošta"]),
               ("SERVIS", ["#id_servisa", "→id_plovila", "→id_serviserja", "datum", "opis"]),
               ("IZPOSOJA", ["#id_izposoje", "→id_plovila", "→id_stranke", "čas_izposoje", "čas_vračila", "poškodba", "znesek_računa"]),
               razmerja=["PLOVILO 1 : N SERVIS", "SERVISER 1 : N SERVIS", "PLOVILO 1 : N IZPOSOJA", "STRANKA 1 : N IZPOSOJA"])),
           ("!Primarni ključi: id_plovila, id_stranke, id_serviserja, id_servisa, id_izposoje", ""),
           (None, "Plovilo je na voljo, če nima izposoje brez vpisanega časa vračila. Atribut domačin pove, komu pošljemo zahvalo."),
       ])]),

    N(["algoritem", "programiranje"],
      "Z virusom se je okužilo 777 Butalcev, vsak okuženi pa je vedel, od koga se je nalezel. Vsak je dobil enolično številko med 1 in 777; na hišo Štiridesetko so nabili trak s 777 razdelki. "
      "Vsak okuženi je v razdelek s svojo številko vpisal številko tistega, od katerega se je okužil (npr. 105 je v razdelek 105 vpisal 241). Lavdon Štimani, ki je prinesel bolezen v Butale (številka 5), je vpisal 0.",
      [P(2, "Predpostavimo, da je okuženih samo 10 in je trak shranjen v tabeli `trak = [6, 1, 10, 1, 0, 5, 3, 4, 1, 5]`. Kateri okuženi še ni okužil nikogar? Utemeljite.", [
           (None, "Na traku se pojavijo številke 6, 1, 10, 0, 5, 3, 4."),
           ("!2, 7, 8 in 9", "Teh številk ni na traku, zato se od njih ni nalezel nihče."),
       ]),
       P(3, "Napišite funkcijo `NiOkuzil(trak)`, ki izpiše vse Butalce, ki niso okužili nikogar, v približno toliko korakih, kot je dolga tabela.", [
           ("@koda", "def NiOkuzil(trak):\n    dolzina = len(trak)\n    jeOkuzil = [0] * (dolzina + 1)\n    for i in range(dolzina):\n        jeOkuzil[trak[i]] = 1\n    print(\"Ni okužil:\")\n    for i in range(1, dolzina + 1):\n        if jeOkuzil[i] == 0:\n            print(i)",
            "Vrednosti na traku uporabimo kot indekse v tabeli zastavic (posredno naslavljanje), zato potrebujemo le dva prehoda čez tabelo."),
       ]),
       P(2, "Koliko Butalcev se je povprečno nalezlo od enega Butalca (upoštevamo le tiste, od katerih se je kdo nalezel)? Uporabite isti trak.", [
           (None, "Okuževalci so 1, 3, 4, 5, 6, 10 – šest različnih."),
           (None, "V Butalah se je nalezlo 9 Butalcev (Lavdon ne, ker je bolezen prinesel)."),
           ("!9 / 6 = 1,5", ""),
       ]),
       P(3, "Napišite funkcijo `Kuznost(trak)`, ki vrne, koliko Butalcev se je povprečno nalezlo od enega okuženega (le tisti, od katerih se je kdo nalezel).", [
           ("@koda", "def Kuznost(trak):\n    dolzina = len(trak)\n    jeOkuzil = [0] * (dolzina + 1)\n    for i in range(dolzina):\n        jeOkuzil[trak[i]] = 1\n    kuzni = 0\n    for i in range(1, dolzina + 1):\n        if jeOkuzil[i] == 1:\n            kuzni = kuzni + 1\n    return (dolzina - 1) / kuzni",
            "Okužene od nekoga je dolzina − 1 (vsi razen prvega), delimo jih s številom različnih okuževalcev."),
           (None, "Po sklepu komisije so pri tej postavki vsi kandidati prejeli 3 točke. V poli je bila uporabljena funkcija `length`, ki je Python nima; pravilno je `len`."),
       ])]),
]
