# Spomladanski rok 2004, prave pole RIC: M041-401-1-1 (osnovna, izpitna pola 1) in M041-402-1-2 (višja, izpitna pola 2)
# Oblika mature 2004: pola 1 ima 12 nalog za 72 točk, pola 2 na višji ravni 3 obvezne strukturirane naloge za 72 točk.
# Pola 1 višje ravni (M041-402-1-1) v arhivu RIC ni objavljena, zato je tu ni.
# Rešitve pole 1 so preverjene z navodili za ocenjevanje (M041-401-1-3). Za polo 2 RIC navodil ni objavil,
# zato so tam rešitve in postopki v celoti naši (preračunani dvakrat).
import math
import re
from lib import U, K, INT, naloga, mreza, krivulja, parametricna, tocka, tabela, svg, MODRA, RDECA
from slike import crta, krivulja_omejena

LETO, ROK = 2004, "spomladanski"
RIC = {
    "osnovna1": "https://www.ric.si/mma/m041-401-1-1/2011020210252616/?m=1296638726",
    "visja2": "https://www.ric.si/mma/m041-402-1-2/2011020210270840/?m=1296638828",
    "ocenjevanje": "https://www.ric.si/mma/m041-401-1-3/2011020210263155/?m=1296638791",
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
    pts = " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in [(1, 0), (3, 0), (2, 1)])
    return (f'<polygon points="{pts}" fill="currentColor" fill-opacity="0.2" stroke="none"/>'
            + krivulja_omejena(X, Y, lambda x: x - 1, -2, 5, -3, 4, MODRA) + krivulja_omejena(X, Y, lambda x: -x + 3, -2, 5, -3, 4, RDECA)
            + tocka(X, Y, 2, 1, "(2, 1)", 4, -6))


p1n1 = naloga(
    "1", "funkcije", 5,
    r"Narišite premici \(y = x - 1\) in \(y = -x + 3\). Izračunajte ploščino trikotnika, ki ga premici oklepata z abscisno osjo.",
    r"\(S = 1\)",
    [
        ("@slika", mreza((-2, 5), (-3, 4), _p1n1, sirina=230)),
        ("Oglišča: (1, 0), (3, 0), (2, 1)", "Ničli premic in njuno presečišče (x − 1 = −x + 3 ⇒ x = 2)."),
        ("!S = " + U("2 · 1", "2") + " = 1", "Osnovnica na osi x meri 2, višina 1."),
    ],
)

p1n2 = naloga(
    "2", "algebrski_izrazi_enacbe_neenacbe", 5,
    r"Cena izdelka po 25-odstotni podražitvi znaša 4.200,00 SIT. Izračunajte prvotno ceno izdelka. Za koliko tolarjev preveč je trgovina podražila izdelek, če je bila dovoljena le 20-odstotna podražitev?",
    r"prvotna cena 3360 SIT; 168 SIT preveč",
    [
        ("1,25 c<sub>0</sub> = 4200  ⇒  c<sub>0</sub> = 3360 SIT", ""),
        ("!prvotna cena: 3360 SIT", ""),
        ("1,20 · 3360 = 4032 SIT", "Cena ob dovoljeni podražitvi."),
        ("!4200 − 4032 = 168 SIT preveč", ""),
    ],
)

p1n3 = naloga(
    "3", "zaporedja_vrste", 6,
    r"Izračunajte, za katere \(x\) so \(x^2 - 7\), \(1 - x\), \(2\) zaporedni členi padajočega geometrijskega zaporedja.",
    r"\(x = -5\)",
    [
        ("(1 − x)<sup>2</sup> = 2(x<sup>2</sup> − 7)", "Kvadrat srednjega člena je produkt sosednjih."),
        ("x<sup>2</sup> + 2x − 15 = 0  ⇒  x = 3  ali  x = −5", ""),
        ("x = 3:  2, −2, 2  (ni padajoče)", ""),
        ("!x = −5:  18, 6, 2", "Količnik je 1/3, zaporedje pada."),
    ],
)


def _p1n4(X, Y):
    T = [(0, 0), (1, 9), (2, 15), (3, 12), (4, 6), (5, 18), (6, 0)]
    pot = "M " + " L ".join(f"{X(x):.1f} {Y(y):.1f}" for x, y in T)
    return (f'<path d="{pot}" fill="none" stroke="{MODRA}" stroke-width="1.8"/>'
            + "".join(crta(X, Y, x, 0, x, y, "currentColor", True, 1) + f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="3" fill="white" stroke="{MODRA}"/>'
                      + f'<text x="{X(x) + 4:.1f}" y="{Y(y) - 4:.1f}" font-size="11" fill="currentColor">{y}</text>' for x, y in T[1:6]))


p1n4 = naloga(
    "4", "statistika", 6,
    r"Marko in Žiga igrata košarko. Marko je odigral pet tekem, Žiga pa tri. Število košev, ki jih je na posameznih tekmah dosegel Marko, je prikazano s frekvenčnim poligonom:"
    + mreza((-1, 7), (-2, 20), _p1n4, sirina=300, visina=230, korak=1, oznake=False)
    + r"Število košev, ki jih je dosegel Žiga, pa s tabelo:" + tabela(["tekma", "število košev"], [["1.", r"\(x\)"], ["2.", "9"], ["3.", "17"]])
    + r"Koliko košev je dosegel Žiga na prvi tekmi, če sta imela oba enako povprečje na tekmo?",
    r"\(x = 10\)",
    [
        ("Marko: 9, 15, 12, 6, 18", "Odčitamo s poligona (na vodoravni osi so tekme, na navpični število košev)."),
        ("N̄<sub>1</sub> = " + U("9 + 15 + 12 + 6 + 18", "5") + " = " + U("60", "5") + " = 12", ""),
        (U("x + 9 + 17", "3") + " = 12  ⇒  x + 26 = 36", ""),
        ("!x = 10 košev", ""),
    ],
)

p1n5 = naloga(
    "5", "geometrijski_liki_telesa", 5,
    r"Diagonali romba \(ABCD\) merita \(e = |AC| = 16\ \mathrm{cm}\) in \(f = |BD| = 12\ \mathrm{cm}\). Izračunajte dolžino stranice romba in njegovo ploščino.",
    r"\(a = 10\ \mathrm{cm}\), \(S = 96\ \mathrm{cm^2}\)",
    [
        ("a = " + K("8<sup>2</sup> + 6<sup>2</sup>"), "Diagonali se razpolavljata in sta pravokotni."),
        ("!a = 10 cm", ""),
        ("!S = " + U("e · f", "2") + " = 96 cm<sup>2</sup>", ""),
    ],
)

p1n6 = naloga(
    "6", "stoznice", 6,
    r"Točki \(A(5, 2)\) in \(B(-1, -2)\) sta krajišči enega od premerov krožnice. Izračunajte središče in polmer te krožnice ter zapišite njeno enačbo.",
    r"\(S(2, 0)\), \(r = \sqrt{13}\), \((x - 2)^2 + y^2 = 13\)",
    [
        ("!S(" + U("5 − 1", "2") + ", " + U("2 − 2", "2") + ") = S(2, 0)", "Središče je razpolovišče premera."),
        ("!r = " + U(K("36 + 16"), "2") + " = " + U(K("52"), "2") + " = " + K("13"), ""),
        ("!(x − 2)<sup>2</sup> + y<sup>2</sup> = 13", ""),
    ],
)

p1n7 = naloga(
    "7", "funkcije", 6,
    r"Rešite enačbo \(\sin x + \cos^2 x - \sin^2 x = 1\).",
    r"\(x = k\pi\), \(x = \frac{\pi}{6} + 2k\pi\), \(x = \frac{5\pi}{6} + 2k\pi\); \(k \in \mathbb{Z}\)",
    [
        ("sin x + 1 − 2 sin<sup>2</sup> x = 1", "cos² x = 1 − sin² x."),
        ("sin x (1 − 2 sin x) = 0", ""),
        ("sin x = 0  ali  sin x = " + U("1", "2"), ""),
        ("!x = kπ,  x = " + U("π", "6") + " + 2kπ,  x = " + U("5π", "6") + " + 2kπ;  k ∈ ℤ", ""),
    ],
)

p1n8 = naloga(
    "8", "funkcije", 6,
    r"Rešite enačbo \(\dfrac{\log 20 + \log x}{\log(5x + 1)} = 2\).",
    r"\(x = \frac{1}{5}\)",
    [
        ("log 20x = 2 log(5x + 1) = log(5x + 1)<sup>2</sup>", ""),
        ("20x = 25x<sup>2</sup> + 10x + 1  ⇒  25x<sup>2</sup> − 10x + 1 = 0", ""),
        ("(5x − 1)<sup>2</sup> = 0", ""),
        ("!x = " + U("1", "5"), "Preizkus: log(5x + 1) = log 2 ≠ 0, vsi logaritmi so definirani."),
    ],
)

_kv = svg(260, 210,
          '<rect x="30" y="40" width="120" height="120" fill="none" stroke="currentColor" stroke-width="1.5"/>'
          + "".join(f'<line x1="{30 + 40 * i}" y1="157" x2="{30 + 40 * i}" y2="163" stroke="currentColor"/>' for i in (1, 2))
          + "".join(f'<line x1="27" y1="{40 + 40 * i}" x2="33" y2="{40 + 40 * i}" stroke="currentColor"/>' for i in (1, 2))
          + '<line x1="30" y1="160" x2="270" y2="160" stroke="none"/>'
          + f'<line x1="30" y1="160" x2="270" y2="200" stroke="{RDECA}" stroke-width="2"/>'
          + '<text x="16" y="174" font-size="13" fill="currentColor">A</text><text x="152" y="174" font-size="13" fill="currentColor">B</text>'
          + '<text x="152" y="36" font-size="13" fill="currentColor">C</text><text x="16" y="36" font-size="13" fill="currentColor">D</text>'
          + f'<text x="200" y="182" font-size="13" font-weight="bold" fill="{RDECA}">x</text>',
          "Kvadrat ABCD s stranico 3 in vektor x = 2AB − 1/3 AD")
_kv = _kv.replace('viewBox="0 0 260 210"', 'viewBox="0 0 290 215"')

p1n9 = naloga(
    "9", "vektorji_ravnina_prostor", 7,
    r"Na sliki je kvadrat \(ABCD\) s stranico dolžine 3. Narišite vektor \(\vec{x} = 2\overrightarrow{AB} - \frac{1}{3}\overrightarrow{AD}\). Izračunajte natančno dolžino vektorja \(\vec{x}\) ter na minuto natančno kot \(\varphi\) med vektorjema \(\vec{x}\) in \(\overrightarrow{AB}\).",
    r"\(|\vec{x}| = \sqrt{37}\), \(\varphi \approx 9^\circ 28'\)",
    [
        ("AB = (3, 0),  AD = (0, 3)", "Postavimo A v izhodišče."),
        ("<b>x</b> = (6, 0) − (0, 1) = (6, −1)", ""),
        ("@slika", _kv),
        ("!|<b>x</b>| = " + K("36 + 1") + " = " + K("37"), ""),
        ("tan φ = " + U("1", "6"), ""),
        ("!φ ≈ 9°28′", ""),
    ],
)

p1n10 = naloga(
    "10", "stevilske_mnozice", 7,
    r"Dano je kompleksno število \(z = 3 - 2\mathrm{i}\). Izračunajte kompleksno število \(w = z^2 - z^{-1} \cdot |z|^2\). Rezultat zapišite v obliki \(w = a + b\mathrm{i}\) (\(a, b \in \mathbb{R}\)).",
    r"\(w = 2 - 14\mathrm{i}\)",
    [
        ("z<sup>2</sup> = 9 − 12i + 4i<sup>2</sup> = 5 − 12i", ""),
        ("z<sup>−1</sup> = " + U("3 + 2i", "13") + ",  |z|<sup>2</sup> = 13", ""),
        ("w = 5 − 12i − (3 + 2i)", ""),
        ("!w = 2 − 14i", ""),
    ],
)

p1n11 = naloga(
    "11", "diferencialni_racun", 6,
    r"Izračunajte kot, pod katerim graf funkcije \(f(x) = \dfrac{x - 2}{x}\) seka abscisno os. Kot zapišite na stotinko stopinje natančno.",
    r"\(\varphi \approx 26{,}57^\circ\)",
    [
        ("x<sub>0</sub> = 2", "Ničla funkcije."),
        ("f(x) = 1 − " + U("2", "x") + "  ⇒  f′(x) = " + U("2", "x<sup>2</sup>"), ""),
        ("tan φ = f′(2) = " + U("1", "2"), ""),
        ("!φ ≈ 26,57°", ""),
    ],
)


def _p1n12(X, Y):
    pts = [(-1 + i / 30, 4 - 4 * (-1 + i / 30) ** 2) for i in range(61)] + [(1 - i / 30, 1 - (1 - i / 30) ** 2) for i in range(61)]
    pot = "M " + " L ".join(f"{X(x):.1f} {Y(y):.1f}" for x, y in pts) + " Z"
    return (f'<path d="{pot}" fill="currentColor" fill-opacity="0.2" stroke="none"/>'
            + krivulja_omejena(X, Y, lambda x: 1 - x * x, -2.5, 2.5, -3, 5, MODRA) + krivulja_omejena(X, Y, lambda x: 4 - 4 * x * x, -2, 2, -3, 5, RDECA))


p1n12 = naloga(
    "12", "integralski_racun", 7,
    r"V dani koordinatni sistem narišite paraboli \(y = 1 - x^2\) in \(y = 4 - 4x^2\). Izračunajte ploščino lika, ki ga omejujeta dani paraboli.",
    r"\(S = 4\)",
    [
        ("@slika", mreza((-3, 3), (-3, 5), _p1n12, sirina=220)),
        ("1 − x<sup>2</sup> = 4 − 4x<sup>2</sup>  ⇒  x<sup>2</sup> = 1  ⇒  x = ±1", "Paraboli se sekata v (±1, 0)."),
        ("S = " + INT("1", "−1") + "((4 − 4x<sup>2</sup>) − (1 − x<sup>2</sup>)) dx = " + INT("1", "−1") + "(3 − 3x<sup>2</sup>) dx", ""),
        ("= [3x − x<sup>3</sup>]<sub>−1</sub><sup>1</sup> = 2 − (−2)", ""),
        ("!S = 4", ""),
    ],
)

POLA1 = [p1n1, p1n2, p1n3, p1n4, p1n5, p1n6, p1n7, p1n8, p1n9, p1n10, p1n11, p1n12]


# =================================================================== IZPITNA POLA 2 (višja raven, tri obvezne naloge; rešitve so naše)
def _vr1(X, Y):
    return (crta(X, Y, -2, 3, 8, 3, "currentColor", True) + crta(X, Y, 3, -4, 3, 8, "currentColor", True)
            + krivulja_omejena(X, Y, lambda x: math.log((x - 3) / 2) + 1, 3.001, 8, -4, 8, MODRA)
            + krivulja_omejena(X, Y, lambda x: 2 * math.exp(x - 1) + 3, -2, 8, -4, 8, RDECA)
            + crta(X, Y, -2, -2, 8, 8, "currentColor", True, 0.8) + tocka(X, Y, 5, 1, "T(5, 1)", 4, 14))


vr2n1 = naloga(
    "1", ["funkcije", "diferencialni_racun", "integralski_racun"], 24,
    r"Dani sta funkciji \(f(x) = \ln\dfrac{x - 3}{2} + 1\) in \(g(x) = 2\mathrm{e}^{x - 1} + 3\)."
    r"<br>a) V tabelo zapišite definicijski območji in zalogi vrednosti funkcij \(f\) in \(g\). (6 točk)"
    r"<br>b) Izračunajte koordinati točke na grafu funkcije \(f\), v kateri je tangenta na graf vzporedna premici \(x - 2y - 4 = 0\). (6 točk)"
    r"<br>c) Izračunajte ploščino lika, ki ga omejujejo abscisna os, premici \(x = 1\) in \(x = 2\) ter graf funkcije \(g\). (8 točk)"
    r"<br>d) Dokažite, da sta funkciji \(f\) in \(g\) druga drugi inverzni funkciji. (4 točke)",
    r"a) \(D_f = (3, \infty)\), \(Z_f = \mathbb{R}\); \(D_g = \mathbb{R}\), \(Z_g = (3, \infty)\) &nbsp; b) \(T(5, 1)\) &nbsp; c) \(S = 2\mathrm{e} + 1\)",
    [
        "## a)",
        ("x − 3 > 0", "Logaritem je definiran le za pozitivne argumente."),
        ("!f: D<sub>f</sub> = (3, ∞),  Z<sub>f</sub> = ℝ", ""),
        ("!g: D<sub>g</sub> = ℝ,  Z<sub>g</sub> = (3, ∞)", "2e^(x−1) zavzame vse pozitivne vrednosti, premik za 3 navzgor."),
        "## b)",
        ("y = " + U("x", "2") + " − 2  ⇒  k = " + U("1", "2"), ""),
        ("f′(x) = " + U("1", "x − 3") + " = " + U("1", "2") + "  ⇒  x = 5", ""),
        ("!T(5, 1)", "f(5) = ln 1 + 1 = 1."),
        ("@slika", mreza((-2, 8), (-4, 8), _vr1, sirina=280)),
        (None, "Modra je f, rdeča g; grafa sta simetrična glede na premico y = x (črtkano)."),
        "## c)",
        ("S = " + INT("2", "1") + "(2e<sup>x−1</sup> + 3) dx = [2e<sup>x−1</sup> + 3x]<sub>1</sub><sup>2</sup>", "g je povsod pozitivna."),
        ("= (2e + 6) − (2 + 3)", ""),
        ("!S = 2e + 1 ≈ 6,44", ""),
        "## d)",
        ("f(g(x)) = ln " + U("2e<sup>x−1</sup>", "2") + " + 1 = (x − 1) + 1 = x", ""),
        ("g(f(x)) = 2e<sup>ln((x−3)/2)</sup> + 3 = (x − 3) + 3 = x", "Velja za x ∈ D_f."),
        ("!f ∘ g = id in g ∘ f = id, zato sta f in g druga drugi inverzni.", "Tudi D_f = Z_g in Z_f = D_g."),
    ],
)


def _vr2(X, Y):
    t1 = math.pi + math.atan(2 / 3)
    return (parametricna(X, Y, lambda t: 1 + 2 * math.cos(t), lambda t: -2 + 3 * math.sin(t), 0, 2 * math.pi, "currentColor")
            + krivulja_omejena(X, Y, lambda x: x - 3, -3, 5, -6, 2, RDECA) + crta(X, Y, -3, -2, 5, -2, "currentColor", True)
            + re.sub(r'stroke-width="[^"]*"', 'stroke-width="5"', parametricna(X, Y, lambda t: 1 + 2 * math.cos(t), lambda t: -2 + 3 * math.sin(t), math.pi, t1, MODRA))
            + tocka(X, Y, -1, -2, "", 0, 0) + tocka(X, Y, 1 - 6 / math.sqrt(13), -2 - 6 / math.sqrt(13), "", 0, 0))


vr2n2 = naloga(
    "2", ["mnozice", "algebrski_izrazi_enacbe_neenacbe", "stoznice"], 23,
    r"Rešite naslednje naloge."
    r"<br>a) Naj bosta \(A = \{x \in \mathbb{R};\ 8x^3 + 12x^2 + 6x + 1 = 0\}\) in \(B = \{x \in \mathbb{R};\ 3|x - 2| - x = 6\}\). Napišite množico \(C = A \times B\) tako, da naštejete vse njene elemente. (7 točk)"
    r"<br>b) Naj bosta \(D = \{x \in [0, 2\pi];\ \cos x - \sin x = 0\}\) in \(E\) množica abscis točk, v katerih funkcija \(f(x) = \sin 2x\) doseže maksimum na intervalu \([0, \pi]\). Zapišite množico \(F = D \cup E\). Koliko elementov ima potenčna množica množice \(F\)? (8 točk)"
    r"<br>c) Dane so množice točk v ravnini: \(K = \{(x, y);\ 9x^2 + 4y^2 - 18x + 16y - 11 = 0\}\), \(L = \{(x, y);\ y - x + 3 \ge 0\}\) in \(M = \{(x, y);\ y > -2\}\). V dani koordinatni sistem narišite množico točk \(N = (K \cap L) \setminus M\). (8 točk)",
    r"a) \(C = \left\{\left(-\frac{1}{2}, 0\right), \left(-\frac{1}{2}, 6\right)\right\}\) &nbsp; b) \(F = \left\{\frac{\pi}{4}, \frac{5\pi}{4}\right\}\), potenčna množica ima 4 elemente &nbsp; c) lok elipse od \((-1, -2)\) do \(\left(1 - \frac{6}{\sqrt{13}}, -2 - \frac{6}{\sqrt{13}}\right)\)",
    [
        "## a)",
        ("8x<sup>3</sup> + 12x<sup>2</sup> + 6x + 1 = (2x + 1)<sup>3</sup> = 0  ⇒  A = {−" + U("1", "2") + "}", "Prepoznamo kub dvočlenika."),
        ("x ≥ 2:  3x − 6 − x = 6  ⇒  x = 6", ""),
        ("x < 2:  6 − 3x − x = 6  ⇒  x = 0", ""),
        ("B = {0, 6}", ""),
        ("!C = {(−" + U("1", "2") + ", 0), (−" + U("1", "2") + ", 6)}", ""),
        "## b)",
        ("cos x = sin x  ⇒  tan x = 1  ⇒  D = {" + U("π", "4") + ", " + U("5π", "4") + "}", ""),
        ("sin 2x = 1  ⇒  2x = " + U("π", "2") + "  ⇒  E = {" + U("π", "4") + "}", "Na [0, π] je 2x ∈ [0, 2π]."),
        ("!F = {" + U("π", "4") + ", " + U("5π", "4") + "}", ""),
        ("!|𝒫(F)| = 2<sup>2</sup> = 4", ""),
        "## c)",
        ("9(x − 1)<sup>2</sup> + 4(y + 2)<sup>2</sup> = 36  ⇒  " + U("(x − 1)<sup>2</sup>", "4") + " + " + U("(y + 2)<sup>2</sup>", "9") + " = 1", "K je elipsa (krivulja) s središčem (1, −2) in polosema 2 in 3."),
        (None, "L je polravnina nad premico y = x − 3 (vključno s premico), M je odprta polravnina nad premico y = −2. Iščemo točke elipse, ki so nad premico y = x − 3 in hkrati niso nad premico y = −2."),
        ("(x − 1)<sup>2</sup>(" + U("1", "4") + " + " + U("1", "9") + ") = 1  ⇒  x − 1 = ±" + U("6", K("13")), "Presečišči elipse s premico y = x − 3 (velja y + 2 = x − 1)."),
        ("!N je lok elipse od točke (−1, −2) do točke (1 − " + U("6", K("13")) + ", −2 − " + U("6", K("13")) + ") ≈ (−0,66; −3,66), z obema krajiščema", "Na sliki je debelejši modri lok."),
        ("@slika", mreza((-3, 5), (-6, 2), _vr2, sirina=250)),
    ],
)

vr2n3 = naloga(
    "3", "geometrijski_liki_telesa", 25,
    r"Imamo štiri trapeze \(ABCD\). V vsakem izmed njih merita osnovnici \(|AB| = a = 16\ \mathrm{cm}\) in \(|CD| = c = 2\ \mathrm{cm}\)."
    r"<br>a) V prvem trapezu tvorijo dolžine stranic \(c\), \(d\), \(b\), \(a\) aritmetično zaporedje. Izračunajte dolžini krakov \(b = |BC|\) in \(d = |AD|\). (5 točk)"
    r"<br>b) V drugem trapezu se nosilki krakov sekata v točki \(E\). Izračunajte dolžino kraka \(b\), če merita daljici \(|CE| = 2\ \mathrm{cm}\) in \(|DE| = 1\ \mathrm{cm}\). (5 točk)"
    r"<br>c) V tretjem trapezu kot \(\angle DAB\) meri \(\alpha = 70^\circ\), kot \(\angle ABC\) pa \(\beta = 60^\circ\). Izračunajte dolžino kraka \(d\). (6 točk)"
    r"<br>d) V četrtem trapezu je krak \(b\) za \(2\ \mathrm{cm}\) daljši od kraka \(d\), ploščina trapeza pa meri \(108\ \mathrm{cm^2}\). Izračunajte dolžini krakov \(b\) in \(d\). (9 točk)",
    r"a) \(d = \frac{20}{3}\ \mathrm{cm}\), \(b = \frac{34}{3}\ \mathrm{cm}\) &nbsp; b) \(b = 14\ \mathrm{cm}\) &nbsp; c) \(d \approx 15{,}83\ \mathrm{cm}\) &nbsp; d) \(d = 13\ \mathrm{cm}\), \(b = 15\ \mathrm{cm}\)",
    [
        "## a)",
        ("2 + 3δ = 16  ⇒  δ = " + U("14", "3"), "Štirje členi zaporedja: c = 2, d, b, a = 16; δ je diferenca."),
        ("!d = " + U("20", "3") + " cm,  b = " + U("34", "3") + " cm", ""),
        "## b)",
        (U("|EC|", "|EB|") + " = " + U("c", "a") + " = " + U("1", "8"), "Trikotnika ECD in EBA sta podobna, ker je CD ∥ AB; E leži onkraj krajše osnovnice."),
        ("|EB| = 8 · 2 = 16 cm", ""),
        ("!b = |EB| − |EC| = 14 cm", "Podatek |DE| = 1 cm da na enak način d = 7 cm."),
        "## c)",
        ("v · (" + U("1", "tan 70°") + " + " + U("1", "tan 60°") + ") = a − c = 14", "Pravokotni projekciji krakov na AB skupaj merita a − c."),
        ("v ≈ " + U("14", "0,3640 + 0,5774") + " ≈ 14,873 cm", ""),
        ("!d = " + U("v", "sin 70°") + " ≈ 15,83 cm", "Enako dobimo s sinusnim izrekom v trikotniku s stranicami d, b in a − c: d = 14 · sin 60° / sin 50°."),
        "## d)",
        ("108 = " + U("16 + 2", "2") + " · v  ⇒  v = 12 cm", ""),
        ("p + q = 14,  d<sup>2</sup> = 144 + p<sup>2</sup>,  (d + 2)<sup>2</sup> = 144 + q<sup>2</sup>", "p in q sta pravokotni projekciji krakov d in b na AB."),
        ("4d + 4 = q<sup>2</sup> − p<sup>2</sup> = 14(q − p)", "Odštejemo enačbi."),
        ("p = 7 − s,  q = 7 + s:  d = 7s − 1,  (7s − 1)<sup>2</sup> = 144 + (7 − s)<sup>2</sup>  ⇒  48s<sup>2</sup> = 192", ""),
        ("s = 2:  p = 5,  q = 9", "Negativni s da negativen d."),
        ("!d = 13 cm,  b = 15 cm", "Preizkus: 13² = 12² + 5², 15² = 12² + 9²."),
    ],
)

POLE = [
    ("osnovna", 1, POLA1),
    ("visja", 2, [vr2n1, vr2n2, vr2n3]),
]
