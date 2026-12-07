# Jesenski rok 2005, prave pole RIC: M052-401-1-1 (osnovna), M052-402-1-1 in M052-402-1-2 (višja)
# Stara oblika mature: obe ravni imata enako izpitno polo 1 (12 nalog, 80 točk), višja raven še polo 2 (3 obvezne naloge, 40 točk).
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M052-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, naloga, mreza, krivulja, parametricna, tocka, MODRA, RDECA
from slike import crta, krivulja_omejena, poligon

LETO, ROK = 2005, "jesenski"
RIC = {
    "osnovna1": "https://www.ric.si/mma/m052-401-1-1/2007110513563818/?m=1194267398",
    "visja1": "https://www.ric.si/mma/m052-402-1-1/2007110513580208/?m=1194267482",
    "visja2": "https://www.ric.si/mma/m052-402-1-2/2007110513582807/?m=1194267508",
    "ocenjevanje": "https://www.ric.si/mma/m052-401-1-3/2007110913592366/?m=1194613164",
}
NAVODILO = {("visja", 2): "90 minut, 3 strukturirane naloge, 40 točk. Vse naloge so obvezne. Računalo je dovoljeno."}
FUN = "/views/matematika/snov/funkcije/"


# =================================================================== IZPITNA POLA 1 (obe ravni)
def _p1n1(X, Y):
    return (krivulja_omejena(X, Y, lambda x: 2 * x + 2, -2, 3, -3, 4, "currentColor") + krivulja_omejena(X, Y, lambda x: -x + 2, -2, 3, -3, 4, "currentColor")
            + tocka(X, Y, -1, 0, "", 0, 0) + tocka(X, Y, 2, 0, "", 0, 0) + tocka(X, Y, 0, 2, "", 0, 0))


def _p1n1r(X, Y):
    pts = " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in [(-1, 0), (2, 0), (0, 2)])
    return f'<polygon points="{pts}" fill="currentColor" fill-opacity="0.2" stroke="none"/>' + _p1n1(X, Y)


p1n1 = naloga(
    "1", "funkcije", 6,
    r"V koordinatnem sistemu sta narisani dve premici. Zapišite njuni enačbi in izračunajte ploščino trikotnika, ki ga oklepata premici z osjo \(x\). Prva premica poteka skozi točki \((-1, 0)\) in \((0, 2)\), druga skozi točki \((0, 2)\) in \((2, 0)\)."
    + mreza((-2, 3), (-3, 4), _p1n1, sirina=200),
    r"\(y = 2x + 2\), \(y = -x + 2\), \(S = 3\)",
    [
        ("k<sub>1</sub> = " + U("2", "1") + " = 2,  k<sub>2</sub> = " + U("−2", "2") + " = −1,  n = 2", "Obe premici sekata os y v točki 2."),
        ("!y = 2x + 2,  y = −x + 2", ""),
        ("@slika", mreza((-2, 3), (-3, 4), _p1n1r, sirina=200)),
        ("!S = " + U("3 · 2", "2") + " = 3", "Osnovnica na osi x od −1 do 2 meri 3, višina je 2."),
    ],
)

_s2 = poligon([(72.0, 315.2), (312.0, 315.2), (26.8, 30.0)], [(66.0, 331.2, "A"), (316.0, 329.2, "B"), (12.8, 28.0, "C"), (196.0, 189.2, "E"), (37.0, 191.2, "D"), (57.0, 211.2, "81°"), (158.0, 211.2, "45°")],
              sirina=352, visina=345, crtkano=[(72.0, 315.2, 192.0, 195.2)])
_s2 = _s2.replace("</svg>", '<line x1="43.0" y1="195.2" x2="212.0" y2="195.2" stroke="currentColor" stroke-width="1.4"/></svg>')

p1n2 = naloga(
    "2", "geometrijski_liki_telesa", 8,
    r"Na sliki je \(DE \parallel AB\), \(\angle DEA = 45^\circ\), \(\angle ADE = 81^\circ\) in daljica \(AE\) višina na stranico \(BC\) trikotnika \(ABC\). Izračunajte notranje kote \(\alpha\), \(\beta\) in \(\gamma\) trikotnika \(ABC\). Izračunajte tudi dolžino stranice \(AB\), če je \(|BE| = 3\sqrt{2}\ \mathrm{cm}\)." + _s2,
    r"\(\alpha = 99^\circ\), \(\beta = 45^\circ\), \(\gamma = 36^\circ\), \(|AB| = 6\ \mathrm{cm}\)",
    [
        ("!α = 180° − 81° = 99°", "Kota ADE in DAB sta kota ob prečnici vzporednic DE in AB."),
        ("∠EAB = ∠DEA = 45°", "Izmenična kota ob vzporednicah."),
        ("!β = 90° − 45° = 45°", "Trikotnik ABE je pravokoten s pravim kotom pri E."),
        ("!γ = 180° − 99° − 45° = 36°", ""),
        ("|AB| = " + U("|BE|", "cos 45°") + " = 3" + K("2") + " · " + K("2"), ""),
        ("!|AB| = 6 cm", ""),
    ],
)


def _p1n3(X, Y):
    return krivulja_omejena(X, Y, lambda x: -x * x - 2 * x + 3, -4, 2, -3, 5, MODRA) + tocka(X, Y, -1, 4, "T", 4, -5) + tocka(X, Y, -3, 0, "", 0, 0) + tocka(X, Y, 1, 0, "", 0, 0) + tocka(X, Y, 0, 3, "", 0, 0)


p1n3 = naloga(
    "3", "funkcije", 8,
    r"Narišite graf funkcije \(f(x) = -x^2 - 2x + 3\). Zapišite interval, na katerem je funkcija padajoča.",
    r"ničli \(-3\) in \(1\), teme \(T(-1, 4)\); padajoča na \((-1, \infty)\)",
    [
        ("−x<sup>2</sup> − 2x + 3 = −(x + 3)(x − 1)  ⇒  x<sub>1</sub> = −3,  x<sub>2</sub> = 1", ""),
        ("T(−1, 4),  f(0) = 3", "p = −b/(2a) = −1."),
        ("@slika", mreza((-4, 2), (-3, 5), _p1n3, sirina=200)),
        ("!f je padajoča na intervalu (−1, ∞)", "Parabola je obrnjena navzdol, zato pada desno od temena."),
    ],
)

p1n4 = naloga(
    "4", "algebrski_izrazi_enacbe_neenacbe", 6,
    r"Naj bosta \(x_1\) in \(x_2\) rešitvi enačbe \(\sqrt{2}x^2 - 4x - 2\sqrt{2} = 0\). Izračunajte vrednost izraza \((x_1 + x_2)^2 + 2x_1x_2\).",
    r"\(4\)",
    [
        ("x<sub>1</sub> + x<sub>2</sub> = " + U("4", K("2")) + " = 2" + K("2") + ",  x<sub>1</sub>x<sub>2</sub> = " + U("−2" + K("2"), K("2")) + " = −2", "Vietovi formuli."),
        ("!(2" + K("2") + ")<sup>2</sup> + 2 · (−2) = 8 − 4 = 4", ""),
    ],
)


def _p1n5(X, Y):
    pts = " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in [(0, -2), (4, -2), (4, 2), (0, 2)])
    r = 2 * math.sqrt(2)
    return (f'<polygon points="{pts}" fill="none" stroke="currentColor" stroke-width="1.5"/>'
            + parametricna(X, Y, lambda t: 2 + 2 * math.cos(t), lambda t: 2 * math.sin(t), 0, 2 * math.pi)
            + parametricna(X, Y, lambda t: 2 + r * math.cos(t), lambda t: r * math.sin(t), 0, 2 * math.pi, RDECA)
            + tocka(X, Y, 2, 0, "S", 4, 14) + tocka(X, Y, 0, -2, "A", -14, 14) + tocka(X, Y, 4, -2, "B", 4, 14) + tocka(X, Y, 4, 2, "C", 4, -5) + tocka(X, Y, 0, 2, "D", -14, -5))


p1n5 = naloga(
    "5", "stoznice", 6,
    r"Kvadratu z oglišči \(A(0, -2)\), \(B(4, -2)\), \(C(4, 2)\) in \(D(0, 2)\) včrtamo in očrtamo krožnico. Za vsako od krožnic zapišite središče, polmer in enačbo krožnice. Narišite skico v dani koordinatni sistem.",
    r"\(S(2, 0)\); včrtana \(r = 2\), \((x - 2)^2 + y^2 = 4\); očrtana \(r = 2\sqrt{2}\), \((x - 2)^2 + y^2 = 8\)",
    [
        ("S(2, 0)", "Središče kvadrata je presečišče diagonal."),
        ("!včrtana: r<sub>1</sub> = 2,  (x − 2)<sup>2</sup> + y<sup>2</sup> = 4", "Polmer je polovica stranice."),
        ("!očrtana: r<sub>2</sub> = " + K("8") + " = 2" + K("2") + ",  (x − 2)<sup>2</sup> + y<sup>2</sup> = 8", "Polmer je polovica diagonale."),
        ("@slika", mreza((-2, 6), (-4, 4), _p1n5, sirina=240)),
    ],
)

p1n6 = naloga(
    "6", "zaporedja_vrste", 7,
    r"Zapišite prve tri člene zaporedja s splošnim členom \(a_n = 100 - 2n\). Dokažite, da je zaporedje aritmetično, in izračunajte vsoto prvih 5000 členov.",
    r"98, 96, 94; \(d = -2\); \(s_{5000} = -24505000\)",
    [
        ("!a<sub>1</sub> = 98,  a<sub>2</sub> = 96,  a<sub>3</sub> = 94", ""),
        ("!a<sub>n+1</sub> − a<sub>n</sub> = (100 − 2n − 2) − (100 − 2n) = −2", "Razlika zaporednih členov je stalna, zato je zaporedje aritmetično z d = −2."),
        ("a<sub>5000</sub> = 100 − 10000 = −9900", ""),
        ("!s<sub>5000</sub> = " + U("5000", "2") + "(98 − 9900) = −24505000", ""),
    ],
)

p1n7 = naloga(
    "7", "stevilske_mnozice", 7,
    r"Kompleksno število \((5 - 10\mathrm{i})^2 \cdot (2 + \mathrm{i})^{-1}\) zapišite v obliki \(a + b\mathrm{i}\); \(a, b \in \mathbb{R}\).",
    r"\(-50 - 25\mathrm{i}\)",
    [
        ("(5 − 10i)<sup>2</sup> = 25 − 100i + 100i<sup>2</sup> = −75 − 100i", ""),
        ("(2 + i)<sup>−1</sup> = " + U("2 − i", "5"), "Razširimo s konjugirano vrednostjo."),
        ("(−75 − 100i) · " + U("2 − i", "5") + " = (−15 − 20i)(2 − i)", "Krajšamo s 5."),
        ("!= −30 + 15i − 40i + 20i<sup>2</sup> = −50 − 25i", ""),
    ],
)

p1n8 = naloga(
    "8", "diferencialni_racun", 6,
    r"Zapišite enačbo tangente na graf funkcije \(f(x) = \sqrt[3]{x} + 2\) v točki z absciso \(x = -1\).",
    r"\(y = \frac{1}{3}x + \frac{4}{3}\)",
    [
        ("f(−1) = −1 + 2 = 1", ""),
        ("f′(x) = " + U("1", "3") + "x<sup>−2/3</sup>  ⇒  k<sub>t</sub> = f′(−1) = " + U("1", "3"), "(−1)^(−2/3) = 1."),
        ("y − 1 = " + U("1", "3") + "(x + 1)", ""),
        ("!y = " + U("1", "3") + "x + " + U("4", "3"), ""),
    ],
)


def _p1n9(X, Y):
    f = lambda x: 2 * x + 3 * math.cos(x)
    pts = [(math.pi * i / 60, f(math.pi * i / 60)) for i in range(61)] + [(math.pi, 0), (0, 0)]
    pot = "M " + " L ".join(f"{X(x):.1f} {Y(y):.1f}" for x, y in pts) + " Z"
    return f'<path d="{pot}" fill="currentColor" fill-opacity="0.2" stroke="none"/>' + krivulja_omejena(X, Y, f, -1, 4, -1, 7, MODRA)


p1n9 = naloga(
    "9", "integralski_racun", 6,
    r"Izračunajte ploščino lika med grafom funkcije \(f(x) = 2x + 3\cos x\), abscisno osjo in premicama \(x = 0\) in \(x = \pi\)."
    + mreza((-1, 4), (-1, 7), _p1n9, sirina=180),
    r"\(S = \pi^2\)",
    [
        ("S = " + INT("π", "0") + "(2x + 3 cos x) dx", "Funkcija je na [0, π] pozitivna (graf leži nad osjo x)."),
        ("= [x<sup>2</sup> + 3 sin x]<sub>0</sub><sup>π</sup> = π<sup>2</sup> + 0 − 0", ""),
        ("!S = π<sup>2</sup> ≈ 9,87", ""),
    ],
)

p1n10 = naloga(
    "10", "funkcije", 6,
    r"Izračunajte presečišče grafov funkcij \(f(x) = 2^x\) in \(g(x) = 65 \cdot 2^x - 1\).",
    r"\(P\left(-6, \frac{1}{64}\right)\)",
    [
        ("2<sup>x</sup> = 65 · 2<sup>x</sup> − 1  ⇒  64 · 2<sup>x</sup> = 1", ""),
        ("2<sup>x</sup> = 2<sup>−6</sup>  ⇒  x = −6", ""),
        ("!P(−6, " + U("1", "64") + ")", ""),
    ],
)

p1n11 = naloga(
    "11", "funkcije", 8,
    r"Dana je funkcija \(f(x) = \tan\left(\dfrac{2x}{3} - \dfrac{\pi}{6}\right)\). Zapišite definicijsko območje, izračunajte ničle in presečišče grafa z ordinatno osjo.",
    r"\(D_f = \mathbb{R} \setminus \left\{\pi + \frac{3k\pi}{2};\ k \in \mathbb{Z}\right\}\), ničle \(x = \frac{\pi}{4} + \frac{3k\pi}{2}\), \(T\left(0, -\frac{\sqrt{3}}{3}\right)\)",
    [
        (U("2x", "3") + " − " + U("π", "6") + " ≠ " + U("π", "2") + " + kπ  ⇒  " + U("2x", "3") + " ≠ " + U("2π", "3") + " + kπ", "Tangens ni definiran, kjer je kosinus 0."),
        ("!D<sub>f</sub> = ℝ \\ {π + " + U("3kπ", "2") + ";  k ∈ ℤ}", ""),
        (U("2x", "3") + " − " + U("π", "6") + " = kπ  ⇒  " + U("2x", "3") + " = " + U("π", "6") + " + kπ", ""),
        ("!ničle: x = " + U("π", "4") + " + " + U("3kπ", "2") + ",  k ∈ ℤ", ""),
        ("!f(0) = tan(−" + U("π", "6") + ") = −" + U(K("3"), "3") + ":  T(0, −" + U(K("3"), "3") + ")", ""),
    ],
)

p1n12 = naloga(
    "12", "vektorji_ravnina_prostor", 6,
    r"Kot med vektorjema \(\vec{a}\) in \(\vec{b}\) meri \(60^\circ\). Skalarni produkt vektorjev \(\vec{a}\) in \(\vec{b}\) je enak 15, skalarni produkt vektorjev \(\vec{a}\) in \(\vec{a} + \vec{b}\) pa 51. Izračunajte dolžino vektorja \(\vec{a}\) in dolžino vektorja \(\vec{b}\).",
    r"\(|\vec{a}| = 6\), \(|\vec{b}| = 5\)",
    [
        ("<b>a</b> · (<b>a</b> + <b>b</b>) = |<b>a</b>|<sup>2</sup> + <b>a</b> · <b>b</b> = 51", "Distributivnost skalarnega produkta."),
        ("|<b>a</b>|<sup>2</sup> = 36  ⇒  |<b>a</b>| = 6", ""),
        ("15 = 6 · |<b>b</b>| · cos 60° = 3|<b>b</b>|", ""),
        ("!|<b>a</b>| = 6,  |<b>b</b>| = 5", ""),
    ],
)

POLA1 = [p1n1, p1n2, p1n3, p1n4, p1n5, p1n6, p1n7, p1n8, p1n9, p1n10, p1n11, p1n12]


# =================================================================== IZPITNA POLA 2 (višja raven, tri obvezne naloge)
def _vr1(X, Y):
    f = lambda x: (x + 1) ** 2 / (2 * x - 2)
    return (crta(X, Y, 1, -6, 1, 8, RDECA, True) + krivulja_omejena(X, Y, lambda x: x / 2 + 1.5, -6, 8, -6, 8, RDECA)
            + krivulja_omejena(X, Y, f, -6, 0.98, -6, 8, MODRA) + krivulja_omejena(X, Y, f, 1.02, 8, -6, 8, MODRA)
            + tocka(X, Y, -1, 0, "T₁", -16, -6) + tocka(X, Y, 3, 4, "T₂", 2, 16) + tocka(X, Y, 0, -0.5, "", 0, 0))


vr2n1 = naloga(
    "1", ["funkcije", "diferencialni_racun"], 15,
    r"Dana je funkcija \(f(x) = \dfrac{(x + 1)^2}{2x - 2}\)."
    r"<br>a) Izračunajte lokalna ekstrema funkcije \(f\). (5 točk)"
    r"<br>b) Izračunajte ničle, pole in asimptote ter narišite graf funkcije \(f\). (6 točk)"
    r"<br>c) Dokažite, da je funkcija \(g(x) = f(x + 1) - 2\) liha. (4 točke)",
    r"a) maksimum \(T_1(-1, 0)\), minimum \(T_2(3, 4)\) &nbsp; b) dvojna ničla \(-1\), pol \(x = 1\), asimptota \(y = \frac{x}{2} + \frac{3}{2}\) &nbsp; c) \(g(x) = \frac{x^2 + 4}{2x}\)",
    [
        "## a)",
        ("f′(x) = " + U("2(x + 1)(2x − 2) − 2(x + 1)<sup>2</sup>", "(2x − 2)<sup>2</sup>") + " = " + U("(x + 1)(x − 3)", "2(x − 1)<sup>2</sup>"), ""),
        ("f′(x) = 0  ⇒  x<sub>1</sub> = −1,  x<sub>2</sub> = 3", ""),
        ("!maksimum T<sub>1</sub>(−1, 0),  minimum T<sub>2</sub>(3, 4)", "Odvod pri −1 spremeni predznak s + na −, pri 3 z − na +."),
        "## b)",
        ("!ničla: x = −1 (dvojna),  pol: x = 1", ""),
        (U("x<sup>2</sup> + 2x + 1", "2x − 2") + " = " + U("x", "2") + " + " + U("3", "2") + " + " + U("4", "2x − 2"), "Deljenje števca z imenovalcem."),
        ("!poševna asimptota: y = " + U("x", "2") + " + " + U("3", "2"), ""),
        ("@slika", mreza((-6, 8), (-6, 8), _vr1, sirina=300)),
        (None, "Leva veja poteka skozi T(0, −1/2)."),
        "## c)",
        ("g(x) = " + U("(x + 2)<sup>2</sup>", "2x") + " − 2 = " + U("x<sup>2</sup> + 4x + 4 − 4x", "2x") + " = " + U("x<sup>2</sup> + 4", "2x"), ""),
        ("!g(−x) = " + U("x<sup>2</sup> + 4", "−2x") + " = −g(x)", "Zato je g liha."),
    ],
)


def _vr2(X, Y):
    return (parametricna(X, Y, lambda t: 2 + math.sqrt(5) * math.cos(t), lambda t: 1 + math.sqrt(5) * math.sin(t), 0, 2 * math.pi)
            + krivulja_omejena(X, Y, lambda x: 2 * x - 8, 2.5, 6, -3, 4, RDECA)
            + tocka(X, Y, 0, 0, "A", -14, 14) + tocka(X, Y, 4, 0, "B", 4, 14) + tocka(X, Y, 2, 1, "S", 4, -5))


vr2n2 = naloga(
    "2", "stoznice", 13,
    r"Krožnica \(\mathcal{K}\) z enačbo \(x^2 + y^2 - 4x - 2y = 0\) seka os \(x\) v dveh točkah. Levo presečišče označimo z \(A\), desno pa z \(B\)."
    r"<br>a) Izračunajte koordinate točk \(A\) in \(B\). (2 točki)"
    r"<br>b) Izračunajte ploščino manjšega krožnega odseka, ki ga od kroga odreže tetiva \(AB\). Rezultat zaokrožite na dve mesti. (5 točk)"
    r"<br>c) Napišite enačbo tangente na krožnico \(\mathcal{K}\) v desnem presečišču \(B\) z osjo \(x\). (3 točke)"
    r"<br>d) Za katera realna števila \(m\) enačba \(x^2 + y^2 - 4x - 2y - 2m^2 - 9m + 10 = 0\) predstavlja krožnico? (3 točke)",
    r"a) \(A(0, 0)\), \(B(4, 0)\) &nbsp; b) \(S \approx 3{,}54\) &nbsp; c) \(y = 2x - 8\) &nbsp; d) \(m < -5\) ali \(m > \frac{1}{2}\)",
    [
        "## a)",
        ("y = 0:  x<sup>2</sup> − 4x = 0", ""),
        ("!A(0, 0),  B(4, 0)", ""),
        "## b)",
        ("(x − 2)<sup>2</sup> + (y − 1)<sup>2</sup> = 5:  S(2, 1),  r = " + K("5"), ""),
        ("cos φ = " + U("SA · SB", "r<sup>2</sup>") + " = " + U("(−2)(2) + (−1)(−1)", "5") + " = −" + U("3", "5") + "  ⇒  φ ≈ 126,87° ≈ 2,214 rad", "Središčni kot ASB."),
        ("S = " + U("r<sup>2</sup>", "2") + "(φ − sin φ) = " + U("5", "2") + "(2,214 − 0,8)", "Izsek minus trikotnik ASB."),
        ("!S ≈ 3,54", ""),
        "## c)",
        ("k<sub>SB</sub> = " + U("0 − 1", "4 − 2") + " = −" + U("1", "2") + "  ⇒  k<sub>t</sub> = 2", "Tangenta je pravokotna na polmer SB."),
        ("!y = 2x − 8", ""),
        ("@slika", mreza((-2, 6), (-3, 4), _vr2, sirina=240)),
        "## d)",
        ("(x − 2)<sup>2</sup> + (y − 1)<sup>2</sup> = 2m<sup>2</sup> + 9m − 5", "Dopolnimo do popolnih kvadratov."),
        ("2m<sup>2</sup> + 9m − 5 = (2m − 1)(m + 5) > 0", "Kvadrat polmera mora biti pozitiven."),
        ("!m < −5  ali  m > " + U("1", "2"), ""),
    ],
)

vr2n3 = naloga(
    "3", "verjetnostni_racun", 12,
    r"V posodi imamo 10 kroglic: 5 rdečih, 3 modre in 2 beli."
    r"<br>a) Iz posode naključno izvlečemo hkrati 4 kroglice. Izračunajte verjetnosti dogodkov:"
    r"<br>\(A\) – vse izvlečene kroglice so rdeče barve,"
    r"<br>\(B\) – dve izvlečeni kroglici sta rdeči, dve pa modri,"
    r"<br>\(C\) – vsaj ena izvlečena kroglica je bela. (5 točk)"
    r"<br>b) Iz posode naključno izvlečemo hkrati 2 kroglici. Izračunajte verjetnost dogodka, da sta obe izvlečeni kroglici modri, če vemo, da je vsaj ena od njiju modra. (5 točk)"
    r"<br>c) Iz posode izvlečemo vse kroglice in jih naključno postavimo v vrsto. Izračunajte verjetnost dogodka, da stojijo v vrsti vse tri modre kroglice skupaj. (2 točki)",
    r"a) \(P(A) = \frac{1}{42}\), \(P(B) = \frac{1}{7}\), \(P(C) = \frac{2}{3}\) &nbsp; b) \(\frac{1}{8}\) &nbsp; c) \(\frac{1}{15}\)",
    [
        "## a)",
        ("n = (<sup>10</sup><sub>4</sub>) = 210", ""),
        ("!P(A) = " + U("(<sup>5</sup><sub>4</sub>)", "210") + " = " + U("5", "210") + " = " + U("1", "42"), ""),
        ("!P(B) = " + U("(<sup>5</sup><sub>2</sub>) · (<sup>3</sup><sub>2</sub>)", "210") + " = " + U("30", "210") + " = " + U("1", "7"), ""),
        ("!P(C) = 1 − " + U("(<sup>8</sup><sub>4</sub>)", "210") + " = 1 − " + U("70", "210") + " = " + U("2", "3"), "Nasprotni dogodek: nobena bela, vse štiri izmed osmih nebelih."),
        "## b)",
        ("(<sup>10</sup><sub>2</sub>) − (<sup>7</sup><sub>2</sub>) = 45 − 21 = 24", "Izidi z vsaj eno modro kroglico."),
        ("(<sup>3</sup><sub>2</sub>) = 3", "Izidi z dvema modrima."),
        ("!P = " + U("3", "24") + " = " + U("1", "8"), "Pogojna verjetnost."),
        "## c)",
        ("!P = " + U("3! · 8!", "10!") + " = " + U("6", "90") + " = " + U("1", "15"), "Tri modre zlepimo v en blok: 8 enot v vrsti, znotraj bloka 3! razporedov."),
    ],
)

POLE = [
    ("osnovna", 1, POLA1),
    ("visja", 1, POLA1),
    ("visja", 2, [vr2n1, vr2n2, vr2n3]),
]
