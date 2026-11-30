# Jesenski rok 2023, poklicna matura, prava pola RIC P232-C101-1-1; rešitve po navodilih P232-C101-1-3.
from lib import U, naloga, tabela, mreza, krivulja, tocka, svg, MODRA, RDECA
from slike import krivulja_omejena, crta

LETO, ROK = 2023, "jesenski"
DATUM = "četrtek, 24. avgust 2023"
RIC = {"pola": "https://www.ric.si/mma/P232-C101-1-1.pdf/20240407123113/?m=1712485873",
       "ocenjevanje": "https://www.ric.si/mma/P232-C101-1-3.pdf/20240407123114/?m=1712485873"}

_f11 = lambda x: (2 * x - 1) / (x + 3)


def _lika():
    t = lambda x, y, s, a="middle": f'<text x="{x}" y="{y}" font-size="12" text-anchor="{a}" fill="currentColor">{s}</text>'
    d = [f'<rect x="70" y="40" width="150" height="90" fill="{MODRA}" fill-opacity="0.15" stroke="currentColor"/>',
         t(145, 148, "2(x + 5)"), t(64, 90, "2x + 1", "end"),
         f'<polygon points="260,130 410,130 335,20" fill="{MODRA}" fill-opacity="0.15" stroke="currentColor"/>',
         f'<line x1="335" y1="20" x2="335" y2="130" stroke="currentColor" stroke-dasharray="4 3"/>',
         t(335, 148, "2(x + 5)"), t(340, 85, "5x", "start")]
    return svg(440, 160, "".join(d), "Pravokotnik s stranicama 2x + 1 in 2(x + 5) ter enakokraki trikotnik z osnovnico 2(x + 5) in višino 5x.")


NALOGE = [
    naloga("A1", ["ulomki_odstotki", "izrazi_potence"], 4,
           r"Brez uporabe računala izračunajte natančno vrednost izraza \(\left(\dfrac{3}{4}\right)^{-2} + 1{,}\overline{7} \cdot \left(1{,}7 + \dfrac{1}{2}\right)\).",
           r"\(\dfrac{256}{45}\)",
           [("(" + U("3", "4") + ")<sup>−2</sup> = " + U("16", "9"), ""), ("1,7̄ = " + U("16", "9"), "10x − x = 17 − 1 = 16."),
            ("1,7 + " + U("1", "2") + " = 2,2 = " + U("11", "5"), "Tu 1,7 ni periodično število."),
            (U("16", "9") + " + " + U("16", "9") + " · " + U("11", "5") + " = " + U("16", "9") + " · " + U("16", "5"), "Izpostavimo 16/9."),
            ("!= " + U("256", "45"), "")]),
    naloga("A2", "realna_stevila_koreni", 4,
           r"Rešite enačbo \(2|x - 5| - 12 = 0\).",
           r"\(x_1 = -1\), \(x_2 = 11\)",
           [("|x − 5| = 6", ""), ("x − 5 = 6  ali  x − 5 = −6", "Obe možnosti za absolutno vrednost."),
            ("!x<sub>1</sub> = 11, x<sub>2</sub> = −1", "")]),
    naloga("A3", ["izrazi_potence", "stevila_deljivost", "polinomi_racionalna"], 4,
           r"Ali je izjava resnična (DA) ali ne (NE)?<br>a) Največji skupni delitelj izrazov \(x^7y^4\) in \(x^5y^7\) je \(x^4y^5\).<br>b) Število \(458200000a5\) je za števko \(a = 1\) deljivo s \(3\).<br>c) Za \(f(x) = x^2 + x\) in \(g(x) = \sin x\) velja \(f(g(x)) = \sin^2 x + \sin x\).<br>d) Za \(p(x) = -x^2 - x - 1\) je ostanek pri deljenju s \(q(x) = x - 1\) enak \(3\).",
           r"a) NE &nbsp; b) NE &nbsp; c) DA &nbsp; d) NE",
           [("!a) NE", "D = x⁵y⁴ (manjši potenci)."), ("!b) NE", "Vsota števk 4 + 5 + 8 + 2 + 1 + 5 = 25 ni deljiva s 3."),
            ("!c) DA", "V f vstavimo sin x."), ("!d) NE", "Ostanek je p(1) = −3.")]),
    naloga("A4", "kombinatorika_verjetnost", 4,
           r"Pred vzponom na Triglav bodo \(5\) fantov in \(3\) dekleta naredili skupinsko fotografijo.<br>4.1. Na koliko načinov se lahko postavijo v vrsto brez omejitev? (2)<br>4.2. Na koliko načinov, če morajo stati fantje skupaj in dekleta skupaj? (2)",
           r"4.1. \(40320\) &nbsp; 4.2. \(1440\)",
           [("!8! = 40320", "Permutacije osmih oseb."),
            ("!5! · 3! · 2! = 1440", "Fantje med seboj, dekleta med seboj, in vrstni red obeh skupin.")]),
    naloga("A5", "ulomki_odstotki", 4,
           r"Humanitarna društva so leta 2020 razdelila \(12000\) paketov pomoči. Leta 2021 se je število povečalo za \(16\ \%\) glede na 2020, leta 2022 pa za \(5\ \%\) glede na 2021. Koliko paketov so razdelili leta 2022?",
           r"\(14616\) paketov",
           [("12000 · 1,16 = 13920", "Leto 2021."), ("!13920 · 1,05 = 14616", "Leto 2022.")]),
    naloga("A6", "kvadratna_funkcija", 4,
           r"Učiteljica je vse dijake 1. A razdelila v tri sobe spletne konference. V prvi sobi je osmina vseh dijakov, v drugi štirikrat toliko kot v prvi, v tretji pa je število dijakov enako kvadratu števila dijakov v prvi sobi. Koliko dijakov je v 1. A?",
           r"\(24\) dijakov",
           [(U("x", "8") + " + 4 · " + U("x", "8") + " + (" + U("x", "8") + ")<sup>2</sup> = x", ""),
            (U("x²", "64") + " = " + U("3x", "8") + "  ⇒  x(x − 24) = 0", ""), ("!x = 24", "Rešitev 0 ne pride v poštev.")]),
    naloga("A7", ["trikotnik_kotne", "obsegi_ploscine"], 4,
           r"V pravokotnem trikotniku \(ABC\) s pravim kotom pri \(C\) je \(a = 10\ \mathrm{cm}\) in \(b = 6\ \mathrm{cm}\). Izračunajte kot \(\alpha\). Izračunajte ploščino podobnega trikotnika \(A'B'C'\), ki ima krajšo kateto trikrat daljšo od krajše katete trikotnika \(ABC\).",
           r"\(\alpha \doteq 59{,}04^\circ\), \(S' = 270\ \mathrm{cm}^2\)",
           [("tan α = a/b = 10/6", ""), ("!α ≐ 59,04° = 59° 2′", ""),
            ("!S′ = " + U("30 · 18", "2") + " = 270 cm<sup>2</sup>", "Obe kateti sta trikrat daljši; ploščina je 9-krat večja (9 · 30).")]),
    naloga("A8", "eksponentna_logaritemska", 5,
           r"Rešite enačbo \(3 \cdot 2^{x + 2} - 7 \cdot 2^x = 80\).",
           r"\(x = 4\)",
           [("2<sup>x</sup>(3 · 4 − 7) = 80", "Izpostavimo 2ˣ."), ("2<sup>x</sup> · 5 = 80  ⇒  2<sup>x</sup> = 16", ""), ("!x = 4", "")]),
    naloga("A9", "obsegi_ploscine", 5,
           r"Vrvico, dolgo \(136\ \mathrm{cm}\), razrežemo na dva enaka dela. Iz prvega oblikujemo romb, iz drugega krožnico. Izračunajte dolžino stranice romba in polmer krožnice.",
           r"\(a = 17\ \mathrm{cm}\), \(r \doteq 10{,}8\ \mathrm{cm}\)",
           [("136 : 2 = 68 cm", ""), ("4a = 68  ⇒  !a = 17 cm", "Obseg romba."), ("2πr = 68  ⇒  !r ≐ 10,8 cm", "Obseg kroga.")]),
    naloga("A10", "linearna_funkcija", 6,
           r"Mira je kupila \(6\ \mathrm{m}^3\) drv. Preglednica kaže količino drv v drvarnici v odvisnosti od števila tednov od nakupa."
           + tabela(["Število tednov", "3", "5", "9"], [["Količina drv (m³)", "4,8", "4", "2,4"]])
           + r"Odvisnost opisuje linearna funkcija \(f\). Zapišite njen predpis in narišite graf. Po koliko tednih bo Miri zmanjkalo drv?",
           r"\(f(x) = -\dfrac{2}{5}x + 6\); po \(15\) tednih",
           [("k = (4 − 4,8)/(5 − 3) = −" + U("2", "5"), ""), ("n = 6", "Začetna količina (ali iz 4,8 = −0,4 · 3 + n)."),
            ("!f(x) = −" + U("2", "5") + "x + 6", ""),
            ("@slika", mreza((-0.5, 17), (-0.5, 8), lambda X, Y: krivulja(X, Y, lambda x: -0.4 * x + 6, 0, 15)
                             + tocka(X, Y, 3, 4.8) + tocka(X, Y, 5, 4) + tocka(X, Y, 9, 2.4) + tocka(X, Y, 15, 0, "15"), sirina=340)),
            ("−" + U("2", "5") + "x + 6 = 0", ""), ("!x = 15 tednov", "")]),
    naloga("A11", ["polinomi_racionalna", "odvod_pm"], 6,
           r"Na sliki je graf funkcije \(f(x) = \dfrac{2x - 1}{x + 3}\) in na njem točka \(A(x, 1)\). Izračunajte absciso točke \(A\) in smerni koeficient tangente na graf v točki \(A\)."
           + mreza((-10.5, 10.5), (-10.5, 10.5), lambda X, Y: krivulja_omejena(X, Y, _f11, -10.5, -3.01, -10.5, 10.5)
                   + krivulja_omejena(X, Y, _f11, -2.99, 10.5, -10.5, 10.5) + tocka(X, Y, 4, 1, "A"), sirina=300),
           r"\(x = 4\), \(k_t = \dfrac{1}{7}\)",
           [(U("2x − 1", "x + 3") + " = 1  ⇒  2x − 1 = x + 3", ""), ("!x = 4", ""),
            ("f′(x) = " + U("2(x + 3) − (2x − 1)", "(x + 3)²") + " = " + U("7", "(x + 3)²"), "Odvod kvocienta."),
            ("!k<sub>t</sub> = f′(4) = " + U("7", "49") + " = " + U("1", "7"), "")]),
    naloga("B1", "eksponentna_logaritemska", 10,
           r"Dana je funkcija \(f(x) = 2\log_3(x + 5) - 1\).<br>1.1. Natančno izračunajte ničlo funkcije \(f\) ter na dve decimalki natančno začetno vrednost. (6 točk)<br>1.2. Z računom pokažite, da graf funkcije \(f\) seka premico \(\dfrac{1}{7}y - 1 = 0\) v točki \(T(76, 7)\). (4 točke)",
           r"1.1. \(x = \sqrt{3} - 5\), \(f(0) \doteq 1{,}93\) &nbsp; 1.2. \(x = 76\)",
           ["## 1.1", ("2 log<sub>3</sub>(x + 5) − 1 = 0  ⇒  log<sub>3</sub>(x + 5) = " + U("1", "2"), ""),
            ("x + 5 = 3<sup>1/2</sup> = √3", "Definicija logaritma."), ("!x = √3 − 5", ""),
            ("!f(0) = 2 log<sub>3</sub> 5 − 1 ≐ 1,93", "log₃ 5 = log 5 / log 3."),
            "## 1.2", ("y = 7", "Enačba premice."), ("2 log<sub>3</sub>(x + 5) − 1 = 7  ⇒  log<sub>3</sub>(x + 5) = 4", ""),
            ("x + 5 = 81", ""), ("!x = 76, presečišče T(76, 7)", "")]),
    naloga("B2", ["statistika_pm", "ulomki_odstotki"], 10,
           r"Picerija je odprta med 12.00 in 22.00.<br>2.1. Med 12.00 in 14.00 v povprečju prodajo \(35\) pic na uro, med 14.00 in 16.00 \(45\) pic na uro, med 16.00 in 22.00 pa \(25\) pic na uro. Koliko pic na uro v povprečju prodajo med 12.00 in 22.00? (5 točk)<br>2.2. Manca in Polona sta naročili dve pici ter eno brezalkoholno in eno alkoholno pijačo in plačali \(24{,}20\) EUR. Pici in brezalkoholna pijača so stale \(20{,}60\) EUR, alkoholna pijača \(3{,}60\) EUR. Davek na hrano in brezalkoholne pijače je \(9{,}5\ \%\), na alkoholne pijače \(22\ \%\). Koliko evrov davka je vključenega v \(24{,}20\) EUR? (5 točk)",
           r"2.1. \(31\) pic na uro &nbsp; 2.2. \(2{,}44\) EUR",
           ["## 2.1", ("x̄ = " + U("2 · 35 + 2 · 45 + 6 · 25", "10") + " = " + U("310", "10"), "Tehtana sredina, uteži so števila ur."), ("!31 pic na uro", ""),
            "## 2.2", ("20,60 : 1,095 ≐ 18,81 EUR", "Cena brez davka (cena z davkom je 109,5 %)."), ("20,60 − 18,81 = 1,79 EUR", ""),
            ("3,60 : 1,22 ≐ 2,95 EUR", ""), ("3,60 − 2,95 = 0,65 EUR", ""), ("!1,79 + 0,65 = 2,44 EUR", "")]),
    naloga("B3", ["obsegi_ploscine", "kvadratna_funkcija", "trikotnik_kotne"], 10,
           r"Na sliki sta pravokotnik in enakokraki trikotnik." + _lika()
           + r"3.1. Pri kateri vrednosti \(x\) imata lika enako ploščino? (6 točk)<br>3.2. Za \(x = 3\) izračunajte kot ob vrhu enakokrakega trikotnika. Kot zaokrožite na minuto natančno. (4 točke)",
           r"3.1. \(x = 2\) &nbsp; 3.2. \(\gamma \doteq 56^\circ 9'\)",
           ["## 3.1", ("(2x + 1) · 2(x + 5) = " + U("2(x + 5) · 5x", "2"), "Ploščini pravokotnika in trikotnika."),
            ("2(2x<sup>2</sup> + 11x + 5) = 5x<sup>2</sup> + 25x", ""), ("x<sup>2</sup> + 3x − 10 = 0  ⇒  (x + 5)(x − 2) = 0", ""),
            ("!x = 2", "x = −5 ne da likov.")]
           + ["## 3.2", ("c = 2 · 8 = 16, v = 15", ""), ("tan " + U("γ", "2") + " = " + U("8", "15"), "Polovica osnovnice in višina."),
              ("!γ ≐ 56,145° ≐ 56° 9′", "")]),
]
