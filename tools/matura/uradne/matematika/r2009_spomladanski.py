# Spomladanski rok 2009, prave pole RIC: M091-401-1-1 (osnovna), M091-402-1-1 in M091-402-1-2 (višja)
# Stara oblika mature: obe ravni imata enako izpitno polo 1 (12 nalog, 80 točk), višja raven še polo 2 (3 obvezne naloge, 40 točk).
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M091-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, naloga, mreza, krivulja, parametricna, tocka, MODRA, RDECA
from slike import crta, krivulja_omejena, poligon, puscica

LETO, ROK = 2009, "spomladanski"
RIC = {
    "osnovna1": "https://www.ric.si/mma/m091-401-1-1/2009101211562993/?m=1255341389",
    "visja1": "https://www.ric.si/mma/m091-402-1-1/2009101211572457/?m=1255341444",
    "visja2": "https://www.ric.si/mma/m091-402-1-2/2009101211575921/?m=1255341479",
    "ocenjevanje": "https://www.ric.si/mma/m091-401-1-3/2009101211565384/?m=1255341413",
}
NAVODILO = {("visja", 2): "90 minut, 3 strukturirane naloge, 40 točk. Vse naloge so obvezne. Računalo je dovoljeno."}
FUN = "/views/matematika/snov/funkcije/"

# =================================================================== IZPITNA POLA 1 (obe ravni)
p1n1 = naloga(
    "1", "geometrijski_liki_telesa", 6,
    r"V pravokotnem trikotniku \(ABC\) s pravim kotom pri oglišču \(C\) meri kateta \(b = |AC| = 7\ \mathrm{cm}\), kot pri oglišču \(A\) pa \(\alpha = 51^\circ\). Izračunajte ploščino tega trikotnika. Narišite skico.",
    r"\(S \approx 30{,}25\ \mathrm{cm^2}\)",
    [
        ("@slika", poligon([(20, 130), (160, 130), (160, 30)], [(6, 142, "A"), (164, 142, "C"), (164, 26, "B"), (80, 146, "b = 7 cm"), (166, 84, "a"), (42, 124, "51°")], sirina=220, visina=155)),
        ("a = b tan α = 7 · tan 51° ≈ 8,644 cm", "V pravokotnem trikotniku je tan α razmerje med nasprotno in priležno kateto."),
        ("!S = " + U("a · b", "2") + " ≈ 30,25 cm<sup>2</sup>", ""),
    ],
)

p1n2 = naloga(
    "2", "algebrski_izrazi_enacbe_neenacbe", 8,
    r"Okrajšajte ulomke:"
    r"<br>a) \(\dfrac{204}{5202}\) (3 točke)"
    r"<br>b) \(\dfrac{x^2 - 3x}{x^2 - 9}\) \((x \ne -3, x \ne 3)\) (3 točke)"
    r"<br>c) \(\dfrac{n!}{n! + (n + 1)!}\) \((n \in \mathbb{N})\) (2 točki)",
    r"a) \(\dfrac{2}{51}\) &nbsp; b) \(\dfrac{x}{x + 3}\) &nbsp; c) \(\dfrac{1}{n + 2}\)",
    [
        ("a)  204 = 2<sup>2</sup> · 3 · 17,  5202 = 2 · 3<sup>2</sup> · 17<sup>2</sup>", "Največji skupni delitelj je 102."),
        ("!" + U("204", "5202") + " = " + U("2", "51"), ""),
        ("!b)  " + U("x(x − 3)", "(x − 3)(x + 3)") + " = " + U("x", "x + 3"), ""),
        ("c)  " + U("n!", "n!(1 + (n + 1))"), "(n + 1)! = (n + 1) · n!"),
        ("!= " + U("1", "n + 2"), ""),
    ],
)

p1n3 = naloga(
    "3", "statistika", 5,
    r"Smučarski skakalec Marko je na treningu skočil štirikrat in dosegel naslednje daljave: 94 m, 100 m, 94 m in 96 m. Izračunajte povprečno dolžino njegovih skokov. Koliko metrov bi moral skočiti v petem skoku za trening, da bi povprečje povečal na 98 m?",
    r"povprečje 96 m; peti skok 106 m",
    [
        ("!μ = " + U("94 + 100 + 94 + 96", "4") + " = " + U("384", "4") + " = 96 m", ""),
        (U("384 + x", "5") + " = 98  ⇒  384 + x = 490", ""),
        ("!x = 106 m", ""),
    ],
)

p1n4 = naloga(
    "4", "algebrski_izrazi_enacbe_neenacbe", 6,
    r"Dana je kvadratna enačba \(ax^2 - 4x + 2 = 0\), \(a \in \mathbb{R}\), \(a \ne 0\). Rešite to enačbo za \(a = -2\). Zapišite točni rešitvi. Za katera števila \(a\) ima zgornja enačba dve različni realni rešitvi?",
    r"\(x_{1,2} = -1 \pm \sqrt{2}\); \(a < 2\), \(a \ne 0\)",
    [
        ("−2x<sup>2</sup> − 4x + 2 = 0  ⇒  x<sup>2</sup> + 2x − 1 = 0", ""),
        ("!x<sub>1,2</sub> = " + U("−2 ± " + K("8"), "2") + " = −1 ± " + K("2"), ""),
        ("D = 16 − 8a > 0", "Dve različni realni rešitvi: diskriminanta je pozitivna."),
        ("!a < 2  (a ≠ 0)", ""),
    ],
)

p1n5 = naloga(
    "5", "algebrski_izrazi_enacbe_neenacbe", 5,
    r"Poenostavite izraz \(\dfrac{a^{\frac{7}{3}} \cdot \sqrt{2a^{-3}}}{\sqrt[6]{8a}}\), \(a > 0\).",
    r"\(a^{\frac{2}{3}} = \sqrt[3]{a^2}\)",
    [
        (U("a<sup>7/3</sup> · 2<sup>1/2</sup> a<sup>−3/2</sup>", "2<sup>3/6</sup> a<sup>1/6</sup>"), "Korene zapišemo kot potence; ⁶√8 = 2^(1/2)."),
        ("= a<sup>7/3 − 3/2 − 1/6</sup> = a<sup>4/6</sup>", ""),
        ("!= a<sup>2/3</sup> = " + K("a<sup>2</sup>", 3), ""),
    ],
)

p1n6 = naloga(
    "6", "funkcije", 8,
    r"Rešite enačbe:<br>a) \(6 \cdot 4^x = 3\) (2 točki)<br>b) \(6 \cdot \log_4 x = 3\) (2 točki)<br>c) \(6 \cdot \sin 4x = 3\) (4 točke)",
    r"a) \(x = -\frac{1}{2}\) &nbsp; b) \(x = 2\) &nbsp; c) \(x = \frac{\pi}{24} + \frac{k\pi}{2}\), \(x = \frac{5\pi}{24} + \frac{k\pi}{2}\), \(k \in \mathbb{Z}\)",
    [
        ("a)  4<sup>x</sup> = " + U("1", "2") + "  ⇒  2<sup>2x</sup> = 2<sup>−1</sup>", ""),
        ("!x = −" + U("1", "2"), ""),
        ("b)  log<sub>4</sub> x = " + U("1", "2") + "  ⇒  x = 4<sup>1/2</sup>", ""),
        ("!x = 2", ""),
        ("c)  sin 4x = " + U("1", "2") + ":  4x = " + U("π", "6") + " + 2kπ  ali  4x = " + U("5π", "6") + " + 2kπ", ""),
        ("!x = " + U("π", "24") + " + " + U("kπ", "2") + ",  x = " + U("5π", "24") + " + " + U("kπ", "2") + ",  k ∈ ℤ", ""),
    ],
)

p1n7 = naloga(
    "7", "stevilske_mnozice", 7,
    r"Naj bo \(z_1 = 6\mathrm{i} - 2\mathrm{i}^2 + \mathrm{i}^3\), \(z_2 = (2 - \mathrm{i}) \cdot (-1 + 2\mathrm{i}) - 2\) in \(z_3 = \dfrac{12 - \mathrm{i}}{1 + 2\mathrm{i}}\). Izračunajte kompleksna števila \(z_1\), \(z_2\) in \(z_3\). Kateri izmed števil \(z_1\), \(z_2\) in \(z_3\) sta si nasprotni in kateri konjugirani?",
    r"\(z_1 = 2 + 5\mathrm{i}\), \(z_2 = -2 + 5\mathrm{i}\), \(z_3 = 2 - 5\mathrm{i}\); \(z_3 = -z_2\), \(z_3 = \overline{z_1}\)",
    [
        ("!z<sub>1</sub> = 6i + 2 − i = 2 + 5i", "i² = −1, i³ = −i."),
        ("!z<sub>2</sub> = −2 + 4i + i − 2i<sup>2</sup> − 2 = −2 + 5i", ""),
        ("z<sub>3</sub> = " + U("(12 − i)(1 − 2i)", "5") + " = " + U("10 − 25i", "5"), "Razširimo s konjugirano vrednostjo imenovalca."),
        ("!z<sub>3</sub> = 2 − 5i", ""),
        ("!z<sub>2</sub> in z<sub>3</sub> sta nasprotni,  z<sub>1</sub> in z<sub>3</sub> sta konjugirani.", ""),
    ],
)


def _p1n8a(X, Y):
    return krivulja(X, Y, lambda x: x / 2 + 1, -3, 4)


def _p1n8b(X, Y):
    return parametricna(X, Y, lambda t: 2 + 2 * math.cos(t), lambda t: 2 + 2 * math.sin(t), 0, 2 * math.pi) + tocka(X, Y, 2, 2, "", 0, 0)


def _p1n8c(X, Y):
    return parametricna(X, Y, lambda t: 2 * math.cos(t), lambda t: math.sin(t), 0, 2 * math.pi)


p1n8 = naloga(
    "8", ["funkcije", "stoznice"], 7,
    r"Spodaj so narisane premica, krožnica in elipsa. Zapišite njihove enačbe."
    + mreza((-3, 4), (-3, 3), _p1n8a, sirina=180) + mreza((-2, 5), (-2, 5), _p1n8b, sirina=180) + mreza((-3, 4), (-2.5, 2.5), _p1n8c, sirina=180),
    r"\(y = \dfrac{1}{2}x + 1\); \((x - 2)^2 + (y - 2)^2 = 4\); \(\dfrac{x^2}{4} + y^2 = 1\)",
    [
        ("!y = " + U("1", "2") + "x + 1", "Premica seka os y v 1, os x v −2."),
        ("!(x − 2)<sup>2</sup> + (y − 2)<sup>2</sup> = 4", "Središče (2, 2), polmer 2: krožnica se dotika obeh osi."),
        ("!" + U("x<sup>2</sup>", "4") + " + y<sup>2</sup> = 1", "Polosi a = 2 in b = 1."),
    ],
)


def _p1n9():
    r, cx, cy = 50, 110, 95
    P = [(cx + r * math.cos(math.radians(240 + 60 * i)), cy - r * math.sin(math.radians(240 + 60 * i))) for i in range(6)]
    A, B, C = P[0], P[1], P[2]
    X2 = (B[0] + 2 * (C[0] - B[0]), B[1] + 2 * (C[1] - B[1]))
    s = poligon(P, [(A[0] - 12, A[1] + 12, "A"), (B[0] + 4, B[1] + 12, "B"), (C[0] + 6, C[1] + 4, "C"), (P[3][0] + 2, P[3][1] - 6, "D"),
                    (P[4][0] - 12, P[4][1] - 6, "E"), (P[5][0] - 14, P[5][1] + 4, "F"), ((A[0] + X2[0]) / 2 - 16, (A[1] + X2[1]) / 2 - 8, "𝐱")], sirina=230, visina=190,
                crtkano=[(B[0], B[1], X2[0], X2[1])])
    return s.replace("</svg>", f'<line x1="{A[0]:.1f}" y1="{A[1]:.1f}" x2="{X2[0]:.1f}" y2="{X2[1]:.1f}" stroke="{RDECA}" stroke-width="2"/></svg>')


p1n9 = naloga(
    "9", "vektorji_ravnina_prostor", 7,
    r"V krog s polmerom \(r = 3\ \mathrm{cm}\) včrtajte pravilni šestkotnik \(ABCDEF\). Narišite vektor \(\vec{x} = \overrightarrow{AB} + 2\overrightarrow{BC}\) in izračunajte njegovo dolžino. Rezultat zaokrožite na milimetre.",
    r"\(|\vec{x}| = \sqrt{63}\ \mathrm{cm} \approx 7{,}9\ \mathrm{cm} = 79\ \mathrm{mm}\)",
    [
        ("@slika", _p1n9()),
        ("|AB| = |BC| = 3 cm,  ∠(AB, BC) = 60°", "Stranica pravilnega šestkotnika je enaka polmeru; smer se pri vsakem oglišču obrne za 60°."),
        ("|x|<sup>2</sup> = |AB|<sup>2</sup> + 4 AB · BC + 4|BC|<sup>2</sup> = 9 + 4 · 9 · " + U("1", "2") + " + 36 = 63", ""),
        ("!|x| = " + K("63") + " cm ≈ 7,9 cm = 79 mm", ""),
    ],
)

p1n10 = naloga(
    "10", "zaporedja_vrste", 6,
    r"Naj bo drugi člen geometrijskega zaporedja \(a_2 = 6\), peti člen pa \(a_5 = 162\). Izračunajte prvi člen, količnik in vsoto prvih osemnajstih členov tega zaporedja.",
    r"\(a_1 = 2\), \(q = 3\), \(s_{18} = 3^{18} - 1 = 387420488\)",
    [
        ("q<sup>3</sup> = " + U("a<sub>5</sub>", "a<sub>2</sub>") + " = 27", ""),
        ("!q = 3,  a<sub>1</sub> = 2", ""),
        ("!s<sub>18</sub> = 2 · " + U("3<sup>18</sup> − 1", "3 − 1") + " = 3<sup>18</sup> − 1 = 387420488", ""),
    ],
)

p1n11 = naloga(
    "11", "diferencialni_racun", 8,
    r"Pod kolikšnim kotom seka graf racionalne funkcije \(f(x) = \dfrac{x - 2}{x^2 + 1}\) abscisno os? Rezultat zaokrožite na stotinko stopinje.",
    r"\(\varphi \approx 11{,}31^\circ\)",
    [
        ("x − 2 = 0  ⇒  N(2, 0)", ""),
        ("f′(x) = " + U("x<sup>2</sup> + 1 − 2x(x − 2)", "(x<sup>2</sup> + 1)<sup>2</sup>") + " = " + U("−x<sup>2</sup> + 4x + 1", "(x<sup>2</sup> + 1)<sup>2</sup>"), ""),
        ("k = f′(2) = " + U("5", "25") + " = " + U("1", "5"), ""),
        ("!φ = arctan " + U("1", "5") + " ≈ 11,31°", ""),
    ],
    snov=FUN + "racionalna_razlaga.html",
)


def _p1n12(X, Y):
    pts = [(3 * i / 60, 3 * (3 * i / 60) - (3 * i / 60) ** 2) for i in range(61)]
    pot = "M " + " L ".join(f"{X(x):.1f} {Y(y):.1f}" for x, y in pts) + " Z"
    return f'<path d="{pot}" fill="currentColor" fill-opacity="0.2" stroke="none"/>' + krivulja_omejena(X, Y, lambda x: -x * x + 3 * x, -0.4, 3.4, -1, 3)


p1n12 = naloga(
    "12", "integralski_racun", 7,
    r"Na sliki je graf funkcije \(f(x) = -x^2 + 3x\). Izračunajte ploščino osenčenega lika."
    + mreza((-1, 4), (-1, 3), _p1n12, sirina=220),
    r"\(S = \dfrac{9}{2}\)",
    [
        ("−x<sup>2</sup> + 3x = 0  ⇒  x = 0,  x = 3", "Meji sta ničli funkcije."),
        ("S = " + INT("3", "0") + "(−x<sup>2</sup> + 3x) dx = [−" + U("x<sup>3</sup>", "3") + " + " + U("3x<sup>2</sup>", "2") + "]<sub>0</sub><sup>3</sup> = −9 + " + U("27", "2"), ""),
        ("!S = " + U("9", "2"), ""),
    ],
)

POLA1 = [p1n1, p1n2, p1n3, p1n4, p1n5, p1n6, p1n7, p1n8, p1n9, p1n10, p1n11, p1n12]


# =================================================================== IZPITNA POLA 2 (višja raven, tri obvezne naloge)
def _vr1(X, Y):
    return (krivulja(X, Y, lambda x: 2 * math.sqrt(x) - 3, 0, 10) + tocka(X, Y, 0, -3, "", 0, 0) + tocka(X, Y, 9 / 4, 0, "9/4", 2, 14)
            + krivulja(X, Y, lambda x: -2 * x + 9, 2.5, 6, RDECA) + tocka(X, Y, 4, 1, "T(4, 1)", 6, -4))


vr2n1 = naloga(
    "1", ["funkcije", "diferencialni_racun", "integralski_racun"], 16,
    r"Dana je funkcija \(f(x) = \sqrt{x}\)."
    r"<br>a) Narišite graf funkcije \(g(x) = 2f(x) - 3\). Zapišite definicijsko območje in zalogo vrednosti funkcije \(g\) ter izračunajte njeno ničlo. (4 točke)"
    r"<br>b) V točki \(T(4, y_1)\) položimo normalo na krivuljo \(y = 2\sqrt{x} - 3\). Napišite enačbo te normale. (4 točke)"
    r"<br>c) Naj bo \(h(x) = f(x) + a\), pri čemer je \(a \in \mathbb{R}^+\). Določite \(a\) tako, da bo ploščina lika med grafom funkcije \(h\) in osjo \(x\) na intervalu \([0, 4]\) enaka \(\dfrac{20}{3}\). (4 točke)"
    r"<br>d) Naj bo \(u(x) = f(x + b)\), pri čemer je \(b \in \mathbb{R}^+\). Določite \(b\) tako, da bo ploščina lika med grafom funkcije \(u\), osjo \(x\) in osjo \(y\) enaka \(\dfrac{54}{3}\). (4 točke)",
    r"a) \(D_g = [0, \infty)\), \(Z_g = [-3, \infty)\), ničla \(\frac{9}{4}\) &nbsp; b) \(y = -2x + 9\) &nbsp; c) \(a = \frac{1}{3}\) &nbsp; d) \(b = 9\)",
    [
        "## a)",
        ("@slika", mreza((-1, 10), (-4, 4), _vr1, sirina=300)),
        ("!D<sub>g</sub> = [0, ∞),  Z<sub>g</sub> = [−3, ∞)", ""),
        ("2" + K("x") + " = 3  ⇒  x = " + U("9", "4"), ""),
        ("!ničla x = " + U("9", "4"), ""),
        "## b)",
        ("y<sub>1</sub> = 2 · 2 − 3 = 1,  y′ = " + U("1", K("x")), ""),
        ("k<sub>t</sub> = " + U("1", "2") + "  ⇒  k<sub>n</sub> = −2", "Normala je pravokotna na tangento."),
        ("!y = −2x + 9", "Premica skozi T(4, 1)."),
        "## c)",
        (INT("4", "0") + "(" + K("x") + " + a) dx = [" + U("2", "3") + "x<sup>3/2</sup> + ax]<sub>0</sub><sup>4</sup> = " + U("16", "3") + " + 4a", ""),
        (U("16", "3") + " + 4a = " + U("20", "3"), ""),
        ("!a = " + U("1", "3"), ""),
        "## d)",
        (INT("0", "−b") + K("x + b") + " dx = [" + U("2", "3") + "(x + b)<sup>3/2</sup>]<sub>−b</sub><sup>0</sup> = " + U("2", "3") + "b<sup>3/2</sup>", "Graf seka os x v točki −b."),
        (U("2", "3") + "b<sup>3/2</sup> = 18  ⇒  b<sup>3/2</sup> = 27", ""),
        ("!b = 9", ""),
    ],
)

vr2n2 = naloga(
    "2", "zaporedja_vrste", 12,
    r"Dana je geometrijska vrsta \(3 - \dfrac{x}{2} + \dfrac{x^2}{12} - \dfrac{x^3}{72} + \ldots\), \(x \in \mathbb{R}\), \(x \ne 0\)."
    r"<br>a) Za katera realna števila \(x\) je ta vrsta konvergentna? (2 točki)"
    r"<br>b) Izračunajte število \(x \in \mathbb{R}\), za katero je vsota te vrste enaka \(2x - 4\). (3 točke)"
    r"<br>c) Naj bo \(x = -1\). Koliko odstotkov vsote vseh členov te vrste predstavlja vsota prvih petih členov? Rezultat zaokrožite na 5 mest. (3 točke)"
    r"<br>d) Naj bo \(x = -1\). Kateri členi te vrste so manjši od \(10^{-8}\)? Napišite odgovor. (4 točke)",
    r"a) \(-6 < x < 6\), \(x \ne 0\) &nbsp; b) \(x = 3\) &nbsp; c) 99,987 % &nbsp; d) vsi členi od dvanajstega naprej",
    [
        "## a)",
        ("a<sub>1</sub> = 3,  q = −" + U("x", "6"), ""),
        ("!|q| < 1  ⇒  −6 < x < 6,  x ≠ 0", ""),
        "## b)",
        ("s = " + U("3", "1 + x/6") + " = " + U("18", "6 + x") + " = 2x − 4", ""),
        ("18 = (2x − 4)(x + 6)  ⇒  x<sup>2</sup> + 4x − 21 = 0  ⇒  x = 3,  x = −7", ""),
        ("!x = 3", "x = −7 ni v območju konvergence."),
        "## c)",
        ("q = " + U("1", "6") + ",  s = " + U("3", "5/6") + " = " + U("18", "5"), ""),
        (U("s<sub>5</sub>", "s") + " = 1 − (" + U("1", "6") + ")<sup>5</sup> ≈ 0,99987", "s₅ = s(1 − q⁵)."),
        ("!≈ 99,987 %", ""),
        "## d)",
        ("3 · (" + U("1", "6") + ")<sup>n − 1</sup> < 10<sup>−8</sup>  ⇒  n − 1 > " + U("log(3 · 10<sup>8</sup>)", "log 6") + " ≈ 10,89", ""),
        ("!Manjši od 10<sup>−8</sup> so vsi členi od vključno dvanajstega naprej.", "n > 11,89."),
    ],
)

_slika3a = poligon([(20, 120), (200, 120), (70, 30)], [(6, 132, "A"), (204, 132, "B"), (64, 24, "C"), (106, 134, "c"), (140, 70, "a"), (34, 114, "α"), (176, 114, "β")], sirina=225, visina=140)
_slika3c = poligon([(20, 70), (180, 70), (180, 20)], [(6, 74, "A"), (186, 74, "C"), (186, 18, "B"), (186, 48, "6"), (100, 66, "8"), (186, 140, "15"), (186, 214, "D"), (40, 62, "ε"), (40, 88, "φ")], sirina=225, visina=225,
                   crtkano=[]).replace("</svg>", '<polygon points="20,70 180,70 180,220" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="180" cy="220" r="2.5" fill="currentColor"/></svg>')

vr2n3 = naloga(
    "3", "geometrijski_liki_telesa", 12,
    r"Rešite naslednje naloge iz trigonometrije."
    r"<br>a) Dokažite, da za trikotnik \(ABC\) na sliki velja \(c = \dfrac{a\sin(\alpha + \beta)}{\sin\alpha}\). (3 točke)" + _slika3a
    + r"b) Izračunajte dolžino stranice \(c\) v trikotniku s podatki \(a = 40\), \(b = 30\) in \(\beta = 40^\circ\) (poiščite obe možni rešitvi). (5 točk)"
    r"<br>c) Izračunajte natančno vrednost \(\cos(\varepsilon + \varphi)\), če sta \(\varepsilon\) in \(\varphi\) kota na spodnji sliki, dolžine daljic so \(|AC| = 8\), \(|BC| = 6\) in \(|CD| = 15\), daljici \(AC\) in \(BD\) pa sta pravokotni. (4 točke)" + _slika3c,
    r"b) \(c_1 \approx 46{,}10\), \(c_2 \approx 15{,}18\) &nbsp; c) \(\cos(\varepsilon + \varphi) = -\frac{13}{85}\)",
    [
        "## a)",
        (U("c", "sin γ") + " = " + U("a", "sin α"), "Sinusni izrek."),
        ("sin γ = sin(180° − (α + β)) = sin(α + β)", ""),
        ("!c = " + U("a sin(α + β)", "sin α"), ""),
        "## b)",
        ("b<sup>2</sup> = a<sup>2</sup> + c<sup>2</sup> − 2ac cos β  ⇒  900 = 1600 + c<sup>2</sup> − 80c cos 40°", "Kosinusni izrek za stranico b."),
        ("c<sup>2</sup> − 61,28c + 700 = 0", ""),
        ("!c<sub>1</sub> ≈ 46,10,  c<sub>2</sub> ≈ 15,18", "Obe rešitvi sta pozitivni, zato obstajata dva trikotnika."),
        "## c)",
        ("|AB| = 10:  cos ε = " + U("4", "5") + ",  sin ε = " + U("3", "5"), "Pravokotni trikotnik ABC."),
        ("|AD| = 17:  cos φ = " + U("8", "17") + ",  sin φ = " + U("15", "17"), "Pravokotni trikotnik ACD."),
        ("cos(ε + φ) = " + U("4", "5") + " · " + U("8", "17") + " − " + U("3", "5") + " · " + U("15", "17"), "Adicijski izrek."),
        ("!cos(ε + φ) = " + U("32 − 45", "85") + " = −" + U("13", "85"), ""),
    ],
)

POLE = [
    ("osnovna", 1, POLA1),
    ("visja", 1, POLA1),
    ("visja", 2, [vr2n1, vr2n2, vr2n3]),
]
