# Jesenski rok 2004, prave pole RIC: M042-401-1-1 (osnovna, izpitna pola 1) in M042-402-1-2 (višja, izpitna pola 2)
# Oblika mature 2004: pola 1 ima 12 nalog za 72 točk, pola 2 na višji ravni 3 obvezne strukturirane naloge za 72 točk.
# Pola 1 višje ravni v arhivu RIC ni objavljena, zato je tu ni.
# Rešitve pole 1 so preverjene z navodili za ocenjevanje (M042-401-1-3). Za polo 2 RIC navodil ni objavil,
# zato so tam rešitve in postopki v celoti naši (preračunani dvakrat).
import math
from lib import U, K, INT, naloga, mreza, krivulja, tocka, MODRA, RDECA
from slike import crta, krivulja_omejena, poligon

LETO, ROK = 2004, "jesenski"
RIC = {
    "osnovna1": "https://www.ric.si/mma/m042-401-1-1/2011021813352646/?m=1298032526",
    "visja2": "https://www.ric.si/mma/m042-402-1-2/2011021813361375/?m=1298032573",
    "ocenjevanje": "https://www.ric.si/mma/m042-401-1-3/2011021813354385/?m=1298032543",
    "ocenjevanje_visja2": None,  # RIC navodil za polo 2 ni objavil
}
TOCKE = {("osnovna", 1): 72, ("visja", 2): 72}
NAVODILO = {
    ("osnovna", 1): "120 minut, 12 nalog, 72 točk. Računalo je dovoljeno.",
    ("visja", 2): "90 minut, 3 strukturirane naloge, 72 točk. Vse naloge so obvezne. Računalo je dovoljeno.",
}
FUN = "/views/matematika/snov/funkcije/"


# =================================================================== IZPITNA POLA 1 (osnovna raven)
def _p1n1(X, Y):
    pts = " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in [(0, 1), (3, 0), (3, 4), (0, 4)])
    return (f'<polygon points="{pts}" fill="currentColor" fill-opacity="0.15" stroke="{MODRA}" stroke-width="1.6"/>'
            + tocka(X, Y, 0, 1, "A", -14, 4) + tocka(X, Y, 3, 0, "B", 4, 14) + tocka(X, Y, 3, 4, "C", 4, -5) + tocka(X, Y, 0, 4, "D", -14, -5))


p1n1 = naloga(
    "1", "geometrijski_liki_telesa", 5,
    r"V dani koordinatni sistem narišite točke \(A(0, 1)\), \(B(3, 0)\), \(C(3, 4)\) in \(D(0, 4)\) ter izračunajte ploščino štirikotnika \(ABCD\).",
    r"\(S = \frac{21}{2}\)",
    [
        ("@slika", mreza((-2, 5), (-2, 5), _p1n1, sirina=220)),
        ("|AD| = 3,  |BC| = 4,  v = 3", "Stranici AD in BC sta navpični, torej vzporedni: ABCD je trapez z višino 3."),
        ("!S = " + U("3 + 4", "2") + " · 3 = " + U("21", "2"), ""),
    ],
)


def _p1n2(X, Y):
    return (krivulja_omejena(X, Y, lambda x: x * x / 2 - x - 1.5, -3, 5, -3, 5, MODRA)
            + tocka(X, Y, -1, 0, "", 0, 0) + tocka(X, Y, 3, 0, "", 0, 0) + tocka(X, Y, 1, -2, "T", 4, 14) + tocka(X, Y, 0, -1.5, "", 0, 0))


p1n2 = naloga(
    "2", "funkcije", 7,
    r"Izračunajte ničli, teme, presečišče z ordinatno osjo in narišite graf kvadratne funkcije \(f(x) = \frac{1}{2}x^2 - x - \frac{3}{2}\).",
    r"ničli \(-1\) in \(3\), \(T(1, -2)\), \(\left(0, -\frac{3}{2}\right)\)",
    [
        ("f(x) = " + U("1", "2") + "(x<sup>2</sup> − 2x − 3) = " + U("1", "2") + "(x − 3)(x + 1)", ""),
        ("!x<sub>1</sub> = −1,  x<sub>2</sub> = 3", ""),
        ("!T(1, −2)", "Abscisa temena leži na sredini med ničlama; f(1) = 1/2 − 1 − 3/2 = −2."),
        ("!f(0) = −" + U("3", "2"), ""),
        ("@slika", mreza((-3, 5), (-3, 5), _p1n2, sirina=220)),
    ],
)

p1n3 = naloga(
    "3", "funkcije", 5,
    r"Premica \(p\) poteka skozi točki \(A(-1, 3)\) in \(B(3, 5)\). Na stotinko stopinje natančno izračunajte kot \(\alpha\), pod katerim premica seka os \(x\), in kot \(\beta\), pod katerim seka os \(y\).",
    r"\(\alpha \approx 26{,}57^\circ\), \(\beta \approx 63{,}43^\circ\)",
    [
        ("k = " + U("5 − 3", "3 + 1") + " = " + U("1", "2"), ""),
        ("!α = arctan " + U("1", "2") + " ≈ 26,57°", ""),
        ("!β = 90° − α ≈ 63,43°", "Koordinatni osi sta pravokotni."),
    ],
)

p1n4 = naloga(
    "4", "algebrski_izrazi_enacbe_neenacbe", 5,
    r"Rešite enačbo \(\dfrac{2x + 1}{3(x - 1)} - \dfrac{x + 2}{3(x + 1)} = \dfrac{1}{x - 1}\).",
    r"\(x = 0\)",
    [
        ("(2x + 1)(x + 1) − (x + 2)(x − 1) = 3(x + 1)", "Pomnožimo s skupnim imenovalcem 3(x − 1)(x + 1); x ≠ ±1."),
        ("2x<sup>2</sup> + 3x + 1 − x<sup>2</sup> − x + 2 = 3x + 3  ⇒  x<sup>2</sup> − x = 0", ""),
        ("x = 0  ali  x = 1", ""),
        ("!x = 0", "Rešitev x = 1 odpade, ker imenovalec ne sme biti 0."),
    ],
)

p1n5 = naloga(
    "5", "algebrski_izrazi_enacbe_neenacbe", 6,
    r"Poenostavite izraz \(\dfrac{\sqrt{a\sqrt{a}}\,\left(a^{-\frac{1}{2}}b\right)^{\frac{3}{2}}}{(a^0 + b^0)\,b\sqrt{b}}\); \(a, b > 0\).",
    r"\(\dfrac{1}{2}\)",
    [
        (K("a" + K("a")) + " = a<sup>3/4</sup>,  b" + K("b") + " = b<sup>3/2</sup>,  a<sup>0</sup> + b<sup>0</sup> = 2", ""),
        ("(a<sup>−1/2</sup>b)<sup>3/2</sup> = a<sup>−3/4</sup>b<sup>3/2</sup>", ""),
        (U("a<sup>3/4</sup> · a<sup>−3/4</sup> b<sup>3/2</sup>", "2b<sup>3/2</sup>"), ""),
        ("!= " + U("1", "2"), ""),
    ],
)

p1n6 = naloga(
    "6", "funkcije", 6,
    r"Rešite enačbo: \(\cos x + \cos 2x = 0\).",
    r"\(x = \pi + 2k\pi\), \(x = \pm\frac{\pi}{3} + 2k\pi\); \(k \in \mathbb{Z}\)",
    [
        ("cos x + 2 cos<sup>2</sup> x − 1 = 0", "cos 2x = 2 cos² x − 1."),
        ("(2 cos x − 1)(cos x + 1) = 0", ""),
        ("cos x = " + U("1", "2") + "  ali  cos x = −1", ""),
        ("!x = ±" + U("π", "3") + " + 2kπ  ali  x = π + 2kπ;  k ∈ ℤ", "Vse rešitve skupaj lahko zapišemo tudi kot x = π/3 + 2kπ/3."),
    ],
)

p1n7 = naloga(
    "7", "stoznice", 6,
    r"Zapišite enačbo krožnice, ki poteka skozi izhodišče koordinatnega sistema, njeno središče pa je v presečišču premic \(2x - 3y - 9 = 0\) in \(y + 1 = 0\).",
    r"\((x - 3)^2 + (y + 1)^2 = 10\)",
    [
        ("y = −1:  2x + 3 − 9 = 0  ⇒  x = 3", ""),
        ("S(3, −1),  r<sup>2</sup> = 3<sup>2</sup> + 1<sup>2</sup> = 10", "Polmer je razdalja od S do izhodišča."),
        ("!(x − 3)<sup>2</sup> + (y + 1)<sup>2</sup> = 10", ""),
    ],
)

p1n8 = naloga(
    "8", "funkcije", 6,
    r"Rešite enačbo \(\log_8(x^2 - 3x) = \dfrac{2}{3}\).",
    r"\(x_1 = 4\), \(x_2 = -1\)",
    [
        ("x<sup>2</sup> − 3x = 8<sup>2/3</sup> = " + K("8<sup>2</sup>", "3") + " = 4", "Definicija logaritma."),
        ("x<sup>2</sup> − 3x − 4 = (x − 4)(x + 1) = 0", ""),
        ("!x<sub>1</sub> = 4,  x<sub>2</sub> = −1", "Pri obeh je x² − 3x = 4 > 0, zato ustrezata obe rešitvi."),
    ],
)

p1n9 = naloga(
    "9", ["zaporedja_vrste", "verjetnostni_racun"], 6,
    r"Zapišite prvih deset členov zaporedja \(a_n = n^2 + 1\). Kolikšna je verjetnost dogodka, da je naključno izbrano število izmed teh desetih členov zaporedja deljivo s 5?",
    r"2, 5, 10, 17, 26, 37, 50, 65, 82, 101; \(P = 0{,}4\)",
    [
        ("!2, 5, 10, 17, 26, 37, 50, 65, 82, 101", ""),
        ("deljiva s 5: 5, 10, 50, 65  ⇒  m = 4,  n = 10", ""),
        ("!P = " + U("4", "10") + " = 0,4", ""),
    ],
)

p1n10 = naloga(
    "10", "stevilske_mnozice", 6,
    r"Izračunajte realno število \(x\) tako, da bo tudi število \(z = 5\mathrm{i}^3 + 3x\mathrm{i}^2 + (x - 1)\mathrm{i} + 1\) realno (\(\mathrm{i}\) je imaginarna enota).",
    r"\(x = 6\)",
    [
        ("z = −5i − 3x + (x − 1)i + 1 = (1 − 3x) + (x − 6)i", "i² = −1, i³ = −i."),
        ("Im z = x − 6 = 0", ""),
        ("!x = 6", ""),
    ],
)

p1n11 = naloga(
    "11", "diferencialni_racun", 7,
    r"Polinom \(p(x) = x^3 + 4x^2 + ax + 20\) ima lokalni minimum v točki \(A(-1, y_1)\). Izračunajte realno število \(a\) in ordinato \(y_1\).",
    r"\(a = 5\), \(y_1 = 18\)",
    [
        ("p′(x) = 3x<sup>2</sup> + 8x + a", ""),
        ("p′(−1) = 3 − 8 + a = 0", "V lokalnem ekstremu je odvod 0."),
        ("!a = 5", ""),
        ("!y<sub>1</sub> = p(−1) = −1 + 4 − 5 + 20 = 18", "p″(−1) = 2 > 0, zato je to res minimum."),
    ],
)


def _p1n12(X, Y):
    pts = [(4 * i / 60, 3 * math.sqrt(4 * i / 60)) for i in range(61)] + [(4, 0)]
    pot = "M " + " L ".join(f"{X(x):.1f} {Y(y):.1f}" for x, y in pts) + " Z"
    return (f'<path d="{pot}" fill="currentColor" fill-opacity="0.2" stroke="none"/>' + krivulja_omejena(X, Y, lambda x: 3 * math.sqrt(x), 0, 6, -1, 7, MODRA)
            + tocka(X, Y, 1, 3, "", 0, 0) + tocka(X, Y, 4, 6, "(4, 6)", -40, -6))


p1n12 = naloga(
    "12", "integralski_racun", 7,
    r"Narišite graf funkcije \(f(x) = 3\sqrt{x}\) v dani koordinatni sistem in izračunajte ploščino lika, ki ga na intervalu \([0, 4]\) omejujeta graf funkcije \(f\) in abscisna os.",
    r"\(S = 16\)",
    [
        ("@slika", mreza((-1, 6), (-1, 7), _p1n12, sirina=210)),
        ("S = " + INT("4", "0") + "3" + K("x") + " dx = [2x<sup>3/2</sup>]<sub>0</sub><sup>4</sup>", "∫3x^(1/2) dx = 3 · (2/3) x^(3/2)."),
        ("!S = 2 · 8 = 16", ""),
    ],
)

POLA1 = [p1n1, p1n2, p1n3, p1n4, p1n5, p1n6, p1n7, p1n8, p1n9, p1n10, p1n11, p1n12]

# =================================================================== IZPITNA POLA 2 (višja raven, tri obvezne naloge; rešitve so naše)
_h = 2 * math.sqrt(3) * 40
_tri = poligon([(20, 20 + _h), (180, 20 + _h), (100, 20)], [(6, 34 + _h, "A"), (184, 34 + _h, "B"), (96, 14, "C"), (166, 20 + _h * 0.75, "D")], sirina=210, visina=_h + 45,
               crtkano=[(20, 20 + _h, 160, 20 + _h * 0.75)])

vr2n1 = naloga(
    "1", "vektorji_ravnina_prostor", 21,
    r"V enakostraničnem trikotniku \(ABC\) s stranico dolžine 4 naj bosta vektorja \(\overrightarrow{AB} = \vec{a}\) in \(\overrightarrow{AC} = \vec{b}\). Točka \(D\) naj leži na stranici \(BC\) tako, da je \(|BD| : |DC| = 1 : 3\)."
    r"<br>a) Izrazite vektor \(\overrightarrow{AD}\) z vektorjema \(\vec{a}\) in \(\vec{b}\) ter izračunajte njegovo dolžino. Rezultat naj bo točen. (5 točk)"
    r"<br>b) Izračunajte kot med vektorjema \(\overrightarrow{AD}\) in \(\overrightarrow{AC}\). Kot zapišite na minuto natančno. (5 točk)"
    r"<br>c) Izračunajte število \(x\) tako, da bo vektor \(x\vec{a} + \frac{1}{2}\vec{b}\) vzporeden vektorju \(2\vec{a} - \vec{b}\). (5 točk)"
    r"<br>d) Izračunajte število \(y\) tako, da bo vektor \(\vec{a} + y\vec{b}\) pravokoten na vektor \(5\vec{a} - 4\vec{b}\). (6 točk)",
    r"a) \(\overrightarrow{AD} = \frac{3}{4}\vec{a} + \frac{1}{4}\vec{b}\), \(|\overrightarrow{AD}| = \sqrt{13}\) &nbsp; b) \(\varphi \approx 46^\circ 6'\) &nbsp; c) \(x = -1\) &nbsp; d) \(y = 2\)",
    [
        "## a)",
        ("@slika", _tri),
        ("AD = <b>a</b> + " + U("1", "4") + "(<b>b</b> − <b>a</b>)", "BD je četrtina stranice BC = b − a."),
        ("!AD = " + U("3", "4") + "<b>a</b> + " + U("1", "4") + "<b>b</b>", ""),
        ("<b>a</b> · <b>b</b> = 4 · 4 · cos 60° = 8,  <b>a</b><sup>2</sup> = <b>b</b><sup>2</sup> = 16", ""),
        ("|AD|<sup>2</sup> = " + U("9", "16") + " · 16 + 2 · " + U("3", "16") + " · 8 + " + U("1", "16") + " · 16 = 9 + 3 + 1 = 13", ""),
        ("!|AD| = " + K("13"), ""),
        "## b)",
        ("AD · <b>b</b> = " + U("3", "4") + " · 8 + " + U("1", "4") + " · 16 = 10", ""),
        ("cos φ = " + U("10", "4" + K("13")) + " ≈ 0,6934", ""),
        ("!φ ≈ 46°6′", ""),
        "## c)",
        (U("x", "2") + " = " + U("1/2", "−1"), "Vektorja a in b nista vzporedna, zato morata biti koeficienta sorazmerna."),
        ("!x = −1", "Res: −a + ½b = −½(2a − b)."),
        "## d)",
        ("(<b>a</b> + y<b>b</b>) · (5<b>a</b> − 4<b>b</b>) = 5 · 16 − 4 · 8 + 5y · 8 − 4y · 16 = 48 − 24y", ""),
        ("48 − 24y = 0", "Pravokotna vektorja imata skalarni produkt 0."),
        ("!y = 2", ""),
    ],
)


def _vr2(X, Y):
    f = lambda x: x + 8 / (x * x)
    pts = [(2 + 3 * i / 40, f(2 + 3 * i / 40)) for i in range(41)] + [(5 - 3 * i / 40, 5 - 3 * i / 40) for i in range(41)]
    pot = "M " + " L ".join(f"{X(x):.1f} {Y(y):.1f}" for x, y in pts) + " Z"
    return (f'<path d="{pot}" fill="currentColor" fill-opacity="0.2" stroke="none"/>'
            + krivulja_omejena(X, Y, lambda x: x, -5, 7, -5, 9, RDECA) + crta(X, Y, 2, -5, 2, 9, "currentColor", True, 0.8) + crta(X, Y, 5, -5, 5, 9, "currentColor", True, 0.8)
            + krivulja_omejena(X, Y, f, -5, -0.05, -5, 9, MODRA) + krivulja_omejena(X, Y, f, 0.05, 7, -5, 9, MODRA)
            + tocka(X, Y, -2, 0, "", 0, 0) + tocka(X, Y, 2 * 2 ** (1 / 3), 3 * 2 ** (1 / 3), "T", -4, 16))


vr2n2 = naloga(
    "2", ["funkcije", "diferencialni_racun", "integralski_racun"], 27,
    r"Dana je funkcija \(f(x) = x + \dfrac{8}{x^2}\)."
    r"<br>a) Zapišite definicijsko območje, ničlo, pol, poševno asimptoto in stacionarno točko. (Obe koordinati stacionarne točke zapišite na eno decimalko natančno.) (10 točk)"
    r"<br>b) V dani koordinatni sistem narišite graf funkcije \(f\). Izračunajte ploščino lika, ki ga oklepajo graf funkcije \(f\) ter premice \(y = x\), \(x = 2\) in \(x = 5\). (10 točk)"
    r"<br>c) Točka \(P(x, f(x))\), \((x > 0)\) leži na grafu funkcije \(f\). Vzporednica abscisni osi skozi točko \(P\) seka ordinatno os v točki \(N\), vzporednica ordinatni osi skozi točko \(P\) pa seka abscisno os v točki \(M\). Izračunajte natančno vrednost abscise točke \(P\), za katero je ploščina trikotnika \(OMN\) ekstremna. Narišite sliko. (7 točk)",
    r"a) \(D_f = \mathbb{R} \setminus \{0\}\), ničla \(-2\), pol \(x = 0\), asimptota \(y = x\), \(T(2{,}5;\ 3{,}8)\) &nbsp; b) \(S = \frac{12}{5}\) &nbsp; c) \(x = \sqrt[3]{4}\)",
    [
        "## a)",
        ("!D<sub>f</sub> = ℝ \\ {0}", ""),
        ("f(x) = " + U("x<sup>3</sup> + 8", "x<sup>2</sup>") + " = 0  ⇒  x = −2", ""),
        ("!ničla −2,  pol x = 0 (sod),  poševna asimptota y = x", "Ulomek 8/x² gre proti 0, ko gre x v neskončnost."),
        ("f′(x) = 1 − " + U("16", "x<sup>3</sup>") + " = 0  ⇒  x = " + K("16", "3") + " = 2" + K("2", "3") + " ≈ 2,52", ""),
        ("!T(2,5;  3,8)", "f(2∛2) = 3∛2 ≈ 3,78; to je lokalni minimum."),
        "## b)",
        ("@slika", mreza((-5, 7), (-5, 9), _vr2, sirina=280)),
        ("S = " + INT("5", "2") + "(f(x) − x) dx = " + INT("5", "2") + U("8", "x<sup>2</sup>") + " dx = [−" + U("8", "x") + "]<sub>2</sub><sup>5</sup>", "Graf je nad asimptoto, ker je 8/x² > 0."),
        ("!S = −" + U("8", "5") + " + 4 = " + U("12", "5"), ""),
        "## c)",
        ("N(0, f(x)),  M(x, 0)", "Trikotnik OMN je pravokoten s katetama x in f(x)."),
        ("S(x) = " + U("x · f(x)", "2") + " = " + U("1", "2") + "(x<sup>2</sup> + " + U("8", "x") + ")", ""),
        ("S′(x) = " + U("1", "2") + "(2x − " + U("8", "x<sup>2</sup>") + ") = 0  ⇒  x<sup>3</sup> = 4", ""),
        ("!x = " + K("4", "3") + " ≈ 1,59", "S″ > 0, zato je ploščina tam najmanjša."),
    ],
)

vr2n3 = naloga(
    "3", "zaporedja_vrste", 24,
    r"Prva dva člena neskončne geometrijske vrste sta \(a_1 = x\) in \(a_2 = x^2 - x\) (\(x \in \mathbb{R}\); \(x \ne 0\), \(x \ne 1\))."
    r"<br>a) Za katere vrednosti \(x\) je vrsta konvergentna (ima vsoto)? (5 točk)"
    r"<br>b) Izračunajte \(x\) tako, da bo vsota vrste enaka 5. (4 točke)"
    r"<br>c) Izračunajte \(x\) tako, da bo \(4a_1^4 + a_2 = 0\). (5 točk)"
    r"<br>d) Naj bo \(x = \frac{4}{3}\). Koliko začetnih členov te vrste moramo sešteti, da se bo njihova vsota za manj kakor \(10^{-8}\) razlikovala od vsote neskončne vrste? Odgovor napišite s stavkom. (10 točk)",
    r"a) \(0 < x < 2\), \(x \ne 1\) &nbsp; b) \(x = \frac{5}{3}\) &nbsp; c) \(x = \frac{1}{2}\) &nbsp; d) vsaj 18 členov",
    [
        "## a)",
        ("q = " + U("x<sup>2</sup> − x", "x") + " = x − 1", ""),
        ("|x − 1| < 1  ⇒  0 < x < 2", ""),
        ("!0 < x < 2,  x ≠ 1", "x = 1 je izločen že v podatkih."),
        "## b)",
        ("s = " + U("x", "1 − (x − 1)") + " = " + U("x", "2 − x") + " = 5", ""),
        ("!x = " + U("5", "3"), "Leži na intervalu konvergence."),
        "## c)",
        ("4x<sup>4</sup> + x<sup>2</sup> − x = x(4x<sup>3</sup> + x − 1) = 0", ""),
        ("4x<sup>3</sup> + x − 1 = (2x − 1)(2x<sup>2</sup> + x + 1)", "Kvadratni faktor nima realnih ničel (D = −7)."),
        ("!x = " + U("1", "2"), "x = 0 ni dovoljen."),
        "## d)",
        ("a<sub>1</sub> = " + U("4", "3") + ",  q = " + U("1", "3") + ",  s = " + U("4/3", "2/3") + " = 2", ""),
        ("s − s<sub>n</sub> = " + U("a<sub>1</sub>q<sup>n</sup>", "1 − q") + " = 2 · (" + U("1", "3") + ")<sup>n</sup>", "Ostanek vrste je spet geometrijska vrsta."),
        ("2 · 3<sup>−n</sup> < 10<sup>−8</sup>  ⇒  3<sup>n</sup> > 2 · 10<sup>8</sup>  ⇒  n > " + U("log(2 · 10<sup>8</sup>)", "log 3") + " ≈ 17,4", ""),
        ("!Sešteti moramo vsaj 18 začetnih členov.", "Pri n = 17 je razlika še približno 1,5 · 10⁻⁸, pri n = 18 pa 5,2 · 10⁻⁹."),
    ],
)

POLE = [
    ("osnovna", 1, POLA1),
    ("visja", 2, [vr2n1, vr2n2, vr2n3]),
]
