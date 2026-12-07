# Jesenski rok 2022, poklicna matura, prava pola RIC P222-C101-1-1; rešitve po navodilih P222-C101-1-3.
import math
from lib import U, naloga, tabela, mreza, krivulja, tocka, svg, MODRA, RDECA
from slike import krivulja_omejena, crta, poligon

LETO, ROK = 2022, "jesenski"
DATUM = "četrtek, 25. avgust 2022"
RIC = {"pola": "https://www.ric.si/mma/P222-C101-1-1.pdf/2023040412410803/?m=1680604868",
       "ocenjevanje": "https://www.ric.si/mma/P222-C101-1-3.pdf/2023040414031763/?m=1680609797"}


def _deltoid(s=14):
    A, B = (0.0, 0.0), (12.0, 0.0)
    D = (7 * math.cos(math.radians(120)), 7 * math.sin(math.radians(120)))
    # C je zrcalna slika A čez diagonalo BD
    bx, by = D[0] - B[0], D[1] - B[1]
    t = ((A[0] - B[0]) * bx + (A[1] - B[1]) * by) / (bx * bx + by * by)
    P = (B[0] + t * bx, B[1] + t * by)
    C = (2 * P[0] - A[0], 2 * P[1] - A[1])
    px = lambda p: (round(70 + p[0] * s, 1), round(150 - p[1] * s, 1))
    a, b, c, d = map(px, (A, B, C, D))
    return poligon([a, b, c, d], napisi=[(a[0] - 12, a[1] + 14, "A"), (b[0] + 4, b[1] + 14, "B"), (c[0] + 4, c[1] - 4, "C"), (d[0] - 12, d[1] - 4, "D"),
                                         (a[0] + 8, a[1] - 6, "120°"), ((a[0] + b[0]) / 2, a[1] + 14, "12 cm"), ((a[0] + d[0]) / 2 - 34, (a[1] + d[1]) / 2, "7 cm")],
                   sirina=280, visina=200, crtkano=[(b[0], b[1], d[0], d[1])])


NALOGE = [
    naloga("A1", "ulomki_odstotki", 4,
           r"Davek na dodano vrednost je \(22\ \%\). Cena prenosnega računalnika z DDV je \(980\) EUR. Koliko bi stal isti računalnik, če bi bil DDV \(20\ \%\)?",
           r"\(963{,}94\) EUR",
           [("1,22x = 980  ⇒  x ≐ 803,28 EUR", "Cena brez davka."), ("!1,20 · 803,28 ≐ 963,94 EUR", "")]),
    naloga("A2", ["izrazi_potence", "realna_stevila_koreni"], 4,
           r"Poenostavite izraz \(\sqrt[5]{32x^{-2}y} \cdot \sqrt[10]{x^{14}y^{-2}}\) za \(x, y > 0\).",
           r"\(2x\)",
           [("<sup>5</sup>√(32x<sup>−2</sup>y) = <sup>10</sup>√(32<sup>2</sup>x<sup>−4</sup>y<sup>2</sup>)", "Razširimo korenski eksponent na 10."),
            ("<sup>10</sup>√(32<sup>2</sup>x<sup>−4</sup>y<sup>2</sup> · x<sup>14</sup>y<sup>−2</sup>) = <sup>10</sup>√(2<sup>10</sup>x<sup>10</sup>)", "32² = 2¹⁰."), ("!= 2x", "")]),
    naloga("A3", "linearna_funkcija", 4,
           r"Lana in Ema sta spekli borovničeve in čokoladne mafine. Paket s tremi borovničevimi in štirimi čokoladnimi stane \(9{,}60\) EUR, paket s petimi borovničevimi in dvema čokoladnima pa \(9{,}00\) EUR. Izračunajte ceno borovničevega in čokoladnega mafina.",
           r"borovničev \(1{,}20\) EUR, čokoladni \(1{,}50\) EUR",
           [("3x + 4y = 9,6;  5x + 2y = 9", ""), ("10x + 4y = 18  ⇒  7x = 8,4", "Drugo enačbo pomnožimo z 2 in odštejemo prvo."),
            ("!x = 1,20 EUR", "Borovničev."), ("!y = 1,50 EUR", "Čokoladni.")]),
    naloga("A4", "kombinatorika_verjetnost", 4,
           r"Mednarodnega srečanja so se udeležili predstavniki treh držav, po dva iz vsake. Zapišite vse načine, kako se lahko šest udeležencev razdeli v tri pare, če v nobenem paru nista predstavnika iste države.",
           r"\(8\) načinov",
           [(None, "Države označimo z A, B, C, predstavnike z A₁, A₂, B₁, B₂, C₁, C₂. A₁ gre v par z enim od štirih iz B ali C, nato je preostanek določen na dva načina."),
            ("!A₁B₁, A₂C₁, B₂C₂ · A₁B₁, A₂C₂, B₂C₁", ""), ("!A₁B₂, A₂C₁, B₁C₂ · A₁B₂, A₂C₂, B₁C₁", ""),
            ("!A₁C₁, A₂B₁, B₂C₂ · A₁C₁, A₂B₂, B₁C₂", ""), ("!A₁C₂, A₂B₁, B₂C₁ · A₁C₂, A₂B₂, B₁C₁", "")]),
    naloga("A5", "kvadratna_funkcija", 4,
           r"Dana je parabola \(y = (x - 2)^2\). Zapišite dotikališče z abscisno osjo in presečišče z ordinatno osjo. Parabolo narišite.",
           r"\((2, 0)\), \((0, 4)\)",
           [("!(2, 0)", "Teme je na osi x."), ("!(0, 4)", "y(0) = 4."),
            ("@slika", mreza((-1.5, 5.5), (-1.5, 6.5), lambda X, Y: krivulja_omejena(X, Y, lambda x: (x - 2) ** 2, -1.5, 5.5, -1.5, 6.5)
                             + tocka(X, Y, 2, 0, "(2, 0)") + tocka(X, Y, 0, 4, "(0, 4)"), sirina=240))]),
    naloga("A6", "eksponentna_logaritemska", 4,
           r"Izračunajte osnovo \(a\) in zapišite predpis eksponentne funkcije \(f(x) = 2a^x\), če njen graf poteka skozi \(A(3, 54)\).",
           r"\(a = 3\), \(f(x) = 2 \cdot 3^x\)",
           [("2a<sup>3</sup> = 54  ⇒  a<sup>3</sup> = 27", ""), ("!a = 3", ""), ("!f(x) = 2 · 3<sup>x</sup>", "")]),
    naloga("A7", "statistika_pm", 4,
           r"Tine se je pet dni pripravljal na preizkus iz matematike. Prvi dan je rešil \(7\) nalog, drugi \(5\), tretji \(11\), četrti in peti dan pa obakrat enako število. Povprečno je rešil \(11\) nalog na dan. Koliko nalog je rešil peti dan?",
           r"\(16\) nalog",
           [("(7 + 5 + 11 + 2x)/5 = 11", ""), ("23 + 2x = 55", ""), ("!x = 16", "")]),
    naloga("A8", "realna_stevila_koreni", 5,
           r"Zapišite vsa cela števila \(x\), ki zadoščajo pogoju:<br>a) \(|x| = 4\);<br>b) \(-2 \le x < 3\);<br>c) \(x(5 + x) = 0\).",
           r"a) \(-4, 4\) &nbsp; b) \(-2, -1, 0, 1, 2\) &nbsp; c) \(0, -5\)",
           [("!a) −4, 4", ""), ("!b) −2, −1, 0, 1, 2", "3 ni vključeno."), ("!c) 0, −5", "Produkt je 0, ko je en faktor 0.")]),
    naloga("A9", ["obsegi_ploscine", "trikotnik_kotne"], 5,
           r"Dan je deltoid \(ABCD\) z \(|AB| = |BC| = 12\ \mathrm{cm}\), \(|AD| = |CD| = 7\ \mathrm{cm}\) in \(\alpha = 120^\circ\). Narišite skico, izračunajte ploščino deltoida in dolžino diagonale \(f = |BD|\).",
           r"\(S \doteq 72{,}75\ \mathrm{cm}^2\), \(f \doteq 16{,}64\ \mathrm{cm}\)",
           [("@slika", _deltoid()), (None, "Diagonala BD razdeli deltoid na dva skladna trikotnika ABD in CBD."),
            ("!S = 2 · " + U("12 · 7 · sin 120°", "2") + " ≐ 72,75 cm<sup>2</sup>", ""),
            ("f<sup>2</sup> = 12<sup>2</sup> + 7<sup>2</sup> − 2 · 12 · 7 · cos 120° = 277", "Kosinusni izrek v trikotniku ABD."), ("!f ≐ 16,64 cm", "")]),
    naloga("A10", "odvod_pm", 6,
           r"Funkcija \(f\) je dana s predpisom \(f(x) = x^3 - 6x^2 + 12x\). Zapišite odvod in izračunajte \(x\), za katerega je \(f'(x) = 0\).",
           r"\(f'(x) = 3x^2 - 12x + 12\), \(x = 2\)",
           [("!f′(x) = 3x<sup>2</sup> − 12x + 12", ""), ("3(x<sup>2</sup> − 4x + 4) = 3(x − 2)<sup>2</sup> = 0", ""), ("!x = 2", "")]),
    naloga("A11", "eksponentna_logaritemska", 6,
           r"Na sliki je graf funkcije \(f(x) = 2 + \ln x\) s točkami \(A(x_1, 0)\), \(B(e, y_2)\) in \(C(4, y_3)\). Izračunajte točne vrednosti neznanih koordinat."
           + mreza((-3.5, 6.5), (-2.5, 5.5), lambda X, Y: krivulja_omejena(X, Y, lambda x: 2 + math.log(x), 0.005, 6.5, -2.5, 5.5)
                   + tocka(X, Y, math.exp(-2), 0, "A") + tocka(X, Y, math.e, 3, "B") + tocka(X, Y, 4, 2 + math.log(4), "C"), sirina=280),
           r"\(x_1 = e^{-2}\), \(y_2 = 3\), \(y_3 = 2 + \ln 4\)",
           [("2 + ln x = 0  ⇒  ln x = −2", "Ničla."), ("!x<sub>1</sub> = e<sup>−2</sup>", ""), ("!y<sub>2</sub> = 2 + ln e = 3", ""), ("!y<sub>3</sub> = 2 + ln 4", "")]),
    naloga("B1", "linearna_funkcija", 10,
           r"Na sliki sta premici \(p\) in \(q\)."
           + mreza((-7.5, 8.5), (-3.5, 8.5), lambda X, Y: krivulja_omejena(X, Y, lambda x: 0.8 * x + 2.4, -7.5, 8.5, -3.5, 8.5)
                   + krivulja_omejena(X, Y, lambda x: -2 * x + 8, -1, 6, -3.5, 8.5, barva=RDECA)
                   + f'<text x="{X(7)}" y="{Y(8)}" font-size="12" font-style="italic" fill="currentColor">p</text><text x="{X(5.6)}" y="{Y(-2.5)}" font-size="12" font-style="italic" fill="currentColor">q</text>', sirina=320)
           + r"1.1. S slike odčitajte koordinati presečišča premic in izračunajte ploščino trikotnika, ki ga premici oklepata z abscisno osjo. (4 točke)<br>1.2. Zapišite enačbo premice \(p\) in izračunajte koordinati presečišča \(p\) s simetralo lihih kvadrantov \(y = x\). (6 točk)",
           r"1.1. \(P(2, 4)\), \(S = 14\) &nbsp; 1.2. \(y = \dfrac{4}{5}x + \dfrac{12}{5}\); \((12, 12)\)",
           ["## 1.1", ("!P(2, 4)", ""), ("Ničli premic: −3 in 4, stranica na osi x je 7, višina 4", ""), ("!S = 7 · 4/2 = 14", ""),
            "## 1.2", ("k = (4 − 0)/(2 − (−3)) = " + U("4", "5"), "Točki (−3, 0) in (2, 4)."), ("!y = " + U("4", "5") + "x + " + U("12", "5"), ""),
            (U("4", "5") + "x + " + U("12", "5") + " = x  ⇒  x = 12", ""), ("!(12, 12)", "")]),
    naloga("B2", ["zaporedja_pm", "kombinatorika_verjetnost"], 10,
           r"Med počitnicami sta Tilen in Gašper prebrala knjigo s \(516\) stranmi.<br>2.1. Tilen je prvi dan prebral \(40\) strani, nato vsak dan \(7\) strani več kot prejšnji dan. Gašper je prvi dan prebral \(66\) strani, nato vsak dan po \(50\) strani. V koliko dneh je vsak prebral knjigo? (7 točk)<br>2.2. Iz črk besede TOLKIEN sestavljamo nize dolžine \(5\) (brez ponavljanja črk). Izračunajte verjetnost, da sestavimo niz TILEN. (3 točke)",
           r"2.1. Tilen \(8\) dni, Gašper \(10\) dni &nbsp; 2.2. \(P = \dfrac{1}{2520} \doteq 0{,}0004\)",
           ["## 2.1", ("516 = " + U("n", "2") + "(80 + (n − 1) · 7)", "Vsota aritmetičnega zaporedja, a₁ = 40, d = 7."),
            ("7n<sup>2</sup> + 73n − 1032 = 0", ""), ("!n = 8", "Tilen (druga rešitev je negativna)."),
            ("516 = 66 + 50(n − 1)  ⇒  n − 1 = 9", ""), ("!n = 10", "Gašper."),
            "## 2.2", ("n = 7 · 6 · 5 · 4 · 3 = 2520", "Variacije petih od sedmih črk."), ("!P = 1/2520 ≐ 0,0004", "")]),
    naloga("B3", ["povrsine_prostornine", "ulomki_odstotki"], 10,
           r"Premer Marsa je približno \(6800\ \mathrm{km}\), obseg Zemlje po ekvatorju pa približno \(40000\ \mathrm{km}\). Privzamemo, da sta oba krogli.<br>3.1. Izračunajte površino Marsa in razmerje med površino Marsa in površino Zemlje. (6 točk)<br>3.2. Na Zemlji živi približno \(8\) milijard ljudi. Približno koliko milijard ljudi bi lahko živelo na Marsu pri enaki gostoti poselitve? (4 točke)",
           r"3.1. \(P_M \doteq 1{,}45 \cdot 10^8\ \mathrm{km}^2\), razmerje \(\doteq 0{,}285\) &nbsp; 3.2. približno \(2{,}28\) milijarde",
           ["## 3.1", ("R<sub>M</sub> = 3400 km", ""), ("!P<sub>M</sub> = 4π · 3400<sup>2</sup> ≐ 145267244 km<sup>2</sup>", ""),
            ("2πR<sub>Z</sub> = 40000  ⇒  R<sub>Z</sub> ≐ 6366 km", ""), ("P<sub>Z</sub> = 4π · 6366<sup>2</sup> ≐ 509264183 km<sup>2</sup>", ""),
            ("!P<sub>M</sub> : P<sub>Z</sub> ≐ 0,285", ""),
            "## 3.2", ("8 · 10<sup>9</sup> / 509264183 ≐ 15,7 ljudi/km<sup>2</sup>", ""), ("!145267244 · 15,7 ≐ 2,28 · 10<sup>9</sup>", "Približno 2,28 milijarde ljudi.")]),
]
