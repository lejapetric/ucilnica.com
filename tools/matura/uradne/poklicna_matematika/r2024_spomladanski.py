# Spomladanski rok 2024, poklicna matura, prava pola RIC P241-C101-1-1; rešitve po navodilih P241-C101-1-3.
import math
from lib import U, naloga, tabela, mreza, krivulja, tocka, svg, MODRA, RDECA
from slike import krivulja_omejena, crta, trig_graf, poligon

LETO, ROK = 2024, "spomladanski"
DATUM = "sobota, 8. junij 2024"
RIC = {"pola": "https://www.ric.si/mma/P241-C101-1-1.pdf/2024100320272477/?m=1727980044",
       "ocenjevanje": "https://www.ric.si/mma/P241-C101-1-3.pdf/2024100320272516/?m=1727980045"}

_tan = lambda t: 2 * math.tan(t * math.pi / 2)
_graf_tan = trig_graf([], (-1.2, 3.2), (-3.5, 3.5), prazen=True, sirina=360, visina=220, opis="Graf funkcije f(x) = 2 tan x",
                      risbe=lambda X, Y: krivulja_omejena(X, Y, _tan, -0.999, 0.999, -3.5, 3.5)
                      + krivulja_omejena(X, Y, _tan, 1.001, 2.999, -3.5, 3.5)
                      + crta(X, Y, -1, -3.5, -1, 3.5, crtkano=True) + crta(X, Y, 1, -3.5, 1, 3.5, crtkano=True) + crta(X, Y, 3, -3.5, 3, 3.5, crtkano=True))
_p = lambda x: 2 * x ** 3 - 1.5 * x + 0.5
_romb = poligon([(30, 160), (230, 160), (390, 40), (190, 40)], napisi=[(22, 175, "A"), (232, 175, "B"), (394, 38, "C"), (180, 36, "D"), (58, 152, "α = 37°"), (125, 175, "a = 7 cm"), (196, 105, "v")],
                sirina=420, visina=190, crtkano=[(190, 40, 190, 160)])

NALOGE = [
    naloga("A1", ["ulomki_odstotki", "realna_stevila_koreni"], 4,
           r"Brez uporabe računala izračunajte vrednost izraza \(\left(\dfrac{3}{2} - 0{,}\overline{4}\right) \cdot |1 - 19|\).",
           r"\(19\)",
           [("0,4̄ = " + U("4", "9"), "Periodično decimalno število: x = 0,44…, 10x − x = 4."),
            (U("3", "2") + " − " + U("4", "9") + " = " + U("27 − 8", "18") + " = " + U("19", "18"), ""),
            ("|1 − 19| = 18", ""), ("!" + U("19", "18") + " · 18 = 19", "")]),
    naloga("A2", "stevila_deljivost", 4,
           r"Ali je izjava resnična (DA) ali ne (NE)?<br>a) Število \(51\) je praštevilo.<br>b) Število \(79\) je sestavljeno število.<br>c) Števili \(36\) in \(111\) sta tuji si števili.<br>d) \(36 = 2^2 \cdot 3^2\) je praštevilski razcep števila \(36\).",
           r"a) NE &nbsp; b) NE &nbsp; c) NE &nbsp; d) DA",
           [("!a) NE", "51 = 3 · 17."), ("!b) NE", "79 je praštevilo."), ("!c) NE", "Obe števili sta deljivi s 3 (111 = 3 · 37)."), ("!d) DA", "")]),
    naloga("A3", ["obsegi_ploscine", "trikotnik_kotne"], 4,
           r"Izračunajte višino in ploščino romba, če je dolžina stranice \(7\ \mathrm{cm}\), velikost kota \(\alpha\) pa \(37^\circ\). Narišite skico romba.",
           r"\(v \doteq 4{,}21\ \mathrm{cm}\), \(S \doteq 29{,}5\ \mathrm{cm}^2\)",
           [("@slika", _romb), ("sin 37° = v/7", "Višina je kateta pravokotnega trikotnika s hipotenuzo a."),
            ("!v = 7 · sin 37° ≐ 4,21 cm", ""), ("!S = a · v ≐ 29,5 cm<sup>2</sup>", "Ali S = a² sin α.")]),
    naloga("A4", ["zaporedja_pm", "eksponentna_logaritemska"], 4,
           r"Janez ima na banki \(3500\) EUR. Banka uporablja obrestno obrestovanje z letno obrestno mero \(1{,}1\ \%\) in letno kapitalizacijo. Najmanj koliko let mora Janez varčevati, da se bo njegov znesek povečal na več kot \(3710\) EUR?",
           r"Najmanj \(6\) let.",
           [("r = 1 + 1,1/100 = 1,011", ""), ("3500 · 1,011<sup>n</sup> > 3710", "G<sub>n</sub> = G<sub>0</sub> r<sup>n</sup>."),
            ("1,011<sup>n</sup> > 1,06  ⇒  n > log 1,06 / log 1,011 ≐ 5,33", ""), ("!Najmanj 6 let.", "")]),
    naloga("A5", "polinomi_racionalna", 4,
           r"Poenostavite izraz \(\dfrac{a^2 - a - 6}{a + 1} \cdot \left(\dfrac{a + 2}{a^2 - 1}\right)^{-1}\).",
           r"\((a - 3)(a - 1)\)",
           [("a<sup>2</sup> − a − 6 = (a − 3)(a + 2)", ""), ("a<sup>2</sup> − 1 = (a − 1)(a + 1)", ""),
            ("(" + U("a + 2", "a² − 1") + ")<sup>−1</sup> = " + U("(a − 1)(a + 1)", "a + 2"), "Potenca −1 obrne ulomek."),
            (U("(a − 3)(a + 2)", "a + 1") + " · " + U("(a − 1)(a + 1)", "a + 2"), ""), ("!= (a − 3)(a − 1)", "Krajšamo (a + 2) in (a + 1).")]),
    naloga("A6", "kombinatorika_verjetnost", 4,
           r"Tisa, Živa, Nina in Sara so si pri športni vzgoji postavile poligon z ovirami, na katerem bodo tekmovale, katera bo hitrejša. Izračunajte verjetnost, da se bo Sara uvrstila na drugo mesto, če bodo vse prišle do konca v različnih časih.",
           r"\(P = \dfrac{1}{4}\)",
           [("n = 4! = 24", "Vsi vrstni redi."), ("m = 3! = 6", "Sara je druga, ostale tri razporedimo na preostala mesta."),
            ("!P = 6/24 = " + U("1", "4"), "")]),
    naloga("A7", "kvadratna_funkcija", 4,
           r"Rešite enačbo \(4x^2 - 3x = 1\).",
           r"\(x_1 = 1\), \(x_2 = -\dfrac{1}{4}\)",
           [("4x<sup>2</sup> − 3x − 1 = 0", ""), ("(x − 1)(4x + 1) = 0", "Ali z obrazcem: D = 9 + 16 = 25."),
            ("!x<sub>1</sub> = 1, x<sub>2</sub> = −" + U("1", "4"), "")]),
    naloga("A8", "odvod_pm", 5,
           r"Zapišite odvod funkcije \(f(x) = x^3 - 3x + \ln x\) in izračunajte \(f'(1)\).",
           r"\(f'(x) = 3x^2 - 3 + \dfrac{1}{x}\), \(f'(1) = 1\)",
           [("!f′(x) = 3x<sup>2</sup> − 3 + " + U("1", "x"), "Odvod vsote je vsota odvodov."), ("!f′(1) = 3 − 3 + 1 = 1", "")]),
    naloga("A9", ["povrsine_prostornine", "ulomki_odstotki"], 5,
           r"Stolpnica ima obliko kvadra. Na zunanjih stenah bodo obnovili fasado. Tloris stolpnice je pravokotnik s ploščino \(288\ \mathrm{m}^2\), dolžina ene od stranic tlorisa je \(16\ \mathrm{m}\), stolpnica je visoka \(21\ \mathrm{m}\). Površina oken in vrat predstavlja \(30\ \%\) površine stranskih sten. Koliko kvadratnih metrov fasade je treba obnoviti?",
           r"\(999{,}6\ \mathrm{m}^2\)",
           [("b = 288 : 16 = 18 m", "Druga stranica tlorisa."), ("S<sub>pl</sub> = 2 · (16 + 18) · 21 = 1428 m<sup>2</sup>", "Plašč kvadra."),
            ("0,3 · 1428 = 428,4 m<sup>2</sup>", "Okna in vrata."), ("!1428 − 428,4 = 999,6 m<sup>2</sup>", "Toliko fasade je treba obnoviti.")]),
    naloga("A10", "kotne_funkcije_pm", 6,
           r"Dana je funkcija \(f(x) = 2\tan x\) na intervalu \(\left(-\dfrac{\pi}{2}, \dfrac{3\pi}{2}\right)\) (brez točke \(\dfrac{\pi}{2}\))." + _graf_tan
           + r"Za funkcijo \(f\) na danem intervalu zapišite zalogo vrednosti, začetno vrednost in vsa realna števila \(x\), za katera je \(f\) pozitivna. Izračunajte \(f\left(\dfrac{\pi}{6}\right)\).",
           r"\(Z_f = \mathbb{R}\), \(f(0) = 0\), \(x \in \left(0, \dfrac{\pi}{2}\right) \cup \left(\pi, \dfrac{3\pi}{2}\right)\), \(f\left(\dfrac{\pi}{6}\right) = \dfrac{2\sqrt{3}}{3}\)",
           [("!Z<sub>f</sub> = (−∞, ∞)", ""), ("!f(0) = 2 tan 0 = 0", ""),
            ("!x ∈ (0, π/2) ∪ (π, 3π/2)", "Kjer je graf nad osjo x."),
            ("!f(π/6) = 2 · " + U("√3", "3") + " = " + U("2√3", "3"), "tan 30° = √3/3.")]),
    naloga("A11", "linearna_funkcija", 6,
           r"Anka in Barbara se vsak dan vozita s taksijem podjetja Zmaj. Anka za pot dolgo \(6\ \mathrm{km}\) plača \(11\) EUR, Barbara za pot dolgo \(14\ \mathrm{km}\) plača \(23\) EUR. Cena prevoza je linearno odvisna od dolžine poti, kot kaže graf."
           + mreza((-0.5, 20), (-0.5, 30), lambda X, Y: krivulja(X, Y, lambda x: 1.5 * x + 2, 0, 18.6) + tocka(X, Y, 6, 11, "A(6, 11)") + tocka(X, Y, 14, 23, "B(14, 23)"), sirina=260)
           + r"11.1. Zapišite enačbo premice, ki prikazuje ceno prevoza v odvisnosti od dolžine poti. (4)<br>11.2. Koliko kilometrov je dolga najdaljša pot, ki jo potnik lahko opravi, če ima na voljo \(29\) EUR? (2)",
           r"11.1. \(y = \dfrac{3}{2}x + 2\) &nbsp; 11.2. \(18\ \mathrm{km}\)",
           ["## 11.1", ("k = (23 − 11)/(14 − 6) = " + U("3", "2"), ""), ("11 = " + U("3", "2") + " · 6 + n  ⇒  n = 2", ""),
            ("!y = " + U("3", "2") + "x + 2", ""), "## 11.2", ("29 = " + U("3", "2") + "x + 2  ⇒  x = 18", ""), ("!18 km", "")]),
    naloga("B1", "polinomi_racionalna", 10,
           r"Dan je polinom \(p(x) = 2x^3 - \dfrac{3}{2}x + \dfrac{1}{2}\).<br>1.1. Zapišite stopnjo, prosti člen in vodilni člen polinoma \(p\). Izračunajte \(p(-2)\). (4 točke)<br>1.2. Izračunajte ničle polinoma \(p\) in narišite njegov graf. Pri grafu upoštevajte presečišča s koordinatnima osema. (6 točk)",
           r"1.1. stopnja \(3\), prosti člen \(\dfrac{1}{2}\), vodilni člen \(2x^3\), \(p(-2) = -\dfrac{25}{2}\) &nbsp; 1.2. \(x_1 = -1\), \(x_{2,3} = \dfrac{1}{2}\)",
           ["## 1.1", ("!stopnja 3, prosti člen " + U("1", "2") + ", vodilni člen 2x<sup>3</sup>", ""),
            ("!p(−2) = −16 + 3 + " + U("1", "2") + " = −" + U("25", "2"), ""),
            "## 1.2", ("p(−1) = −2 + " + U("3", "2") + " + " + U("1", "2") + " = 0", "Ničlo poiščemo med delitelji prostega člena (ali s Hornerjem)."),
            ("p(x) = (x + 1)(2x<sup>2</sup> − 2x + " + U("1", "2") + ") = 2(x + 1)(x − " + U("1", "2") + ")<sup>2</sup>", ""),
            ("!x<sub>1</sub> = −1, x<sub>2,3</sub> = " + U("1", "2"), "Ničla 1/2 je dvojna: graf se osi x le dotakne."),
            ("@slika", mreza((-2.5, 2.5), (-2.5, 3.5), lambda X, Y: krivulja_omejena(X, Y, _p, -2.5, 2.5, -2.5, 3.5)
                             + tocka(X, Y, -1, 0, "−1") + tocka(X, Y, 0.5, 0, "1/2") + tocka(X, Y, 0, 0.5, "1/2"), sirina=260))]),
    naloga("B2", ["statistika_pm", "eksponentna_logaritemska", "odvod_pm"], 10,
           r"V preglednici je število prebivalcev na celinah (brez Antarktike) leta 2021 (vir: UNDESA)."
           + tabela(["Celina", "Število prebivalcev v milijonih"], [["Azija", "4695"], ["Afrika", "1394"], ["Evropa", "745"], ["Severna Amerika", "596"], ["Južna Amerika", "434"], ["Oceanija", "44"]])
           + r"2.1. Izračunajte aritmetično sredino in mediano števila prebivalcev na šestih celinah. Katere celine imajo več prebivalcev od aritmetične sredine? (5 točk)<br>2.2. Rast prebivalstva Afrike od leta 1970 približno opisuje funkcija \(f(x) = 366\,e^{0{,}026x}\), kjer je \(f(x)\) ocena števila prebivalcev v milijonih v letu \(1970 + x\). Ocenite število prebivalcev Afrike v letih 1970, 2020 in 2070. Izračunajte odvod funkcije \(f\). (5 točk)",
           r"2.1. \(\bar{x} = 1318\), \(Me = 670{,}5\); Azija in Afrika &nbsp; 2.2. \(366\), \(1343\), \(4928\) milijonov; \(f'(x) = 9{,}516\,e^{0{,}026x}\)",
           ["## 2.1", ("!x̄ = (4695 + 1394 + 745 + 596 + 434 + 44)/6 = 7908/6 = 1318", ""),
            ("!Me = (745 + 596)/2 = 670,5", "Sodo število podatkov: povprečje srednjih dveh urejenih vrednosti."),
            ("!Azija in Afrika", ""),
            "## 2.2", ("!f(0) = 366", "Leto 1970."), ("!f(50) = 366 e<sup>1,3</sup> ≐ 1343", "Leto 2020."), ("!f(100) = 366 e<sup>2,6</sup> ≐ 4928", "Leto 2070."),
            ("!f′(x) = 366 · 0,026 e<sup>0,026x</sup> = 9,516 e<sup>0,026x</sup>", "Odvod sestavljene funkcije.")]),
    naloga("B3", "zaporedja_pm", 10,
           r"Prvi trije členi neskončnega zaporedja so \(4, x, 25\).<br>3.1. Izračunajte vse vrednosti \(x\), da bodo \(4, x, 25\) členi geometrijskega zaporedja, in izračunajte količnik naraščajočega zaporedja. (5 točk)<br>3.2. Izračunajte \(x\), da bodo \(4, x, 25\) členi aritmetičnega zaporedja z diferenco \(10{,}5\). Koliko členov tega zaporedja je manjših od \(1315\)? (5 točk)",
           r"3.1. \(x = \pm 10\), \(q = \dfrac{5}{2}\) &nbsp; 3.2. \(x = 14{,}5\); \(125\) členov",
           ["## 3.1", (U("x", "4") + " = " + U("25", "x") + "  ⇒  x<sup>2</sup> = 100", ""), ("!x<sub>1</sub> = 10, x<sub>2</sub> = −10", ""),
            ("!q = 10/4 = " + U("5", "2"), "Naraščajoče je zaporedje 4, 10, 25."),
            "## 3.2", ("!x = 4 + 10,5 = 14,5", ""), ("4 + (n − 1) · 10,5 < 1315", ""), ("n < 125,9", ""), ("!125 členov", "")]),
]
