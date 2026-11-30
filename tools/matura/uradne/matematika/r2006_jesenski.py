# Jesenski rok 2006, prave pole RIC: M062-401-1-1 (osnovna), M062-402-1-1 in M062-402-1-2 (višja)
# Stara oblika mature: obe ravni imata enako izpitno polo 1 (12 nalog, 80 točk), višja raven še polo 2 (3 obvezne naloge, 40 točk).
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M062-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, naloga, mreza, krivulja, tocka, MODRA, RDECA
from slike import crta, krivulja_omejena, poligon

LETO, ROK = 2006, "jesenski"
RIC = {
    "osnovna1": "https://www.ric.si/mma/m062-401-1-1/2007110812323980/?m=1194521559",
    "visja1": "https://www.ric.si/mma/m062-402-1-1/2007110812340309/?m=1194521643",
    "visja2": "https://www.ric.si/mma/m062-402-1-2/2007110812343160/?m=1194521671",
    "ocenjevanje": "https://www.ric.si/mma/m062-401-1-3/2007110812331847/?m=1194521598",
}
NAVODILO = {("visja", 2): "90 minut, 3 strukturirane naloge, 40 točk. Vse naloge so obvezne. Računalo je dovoljeno."}
FUN = "/views/matematika/snov/funkcije/"


# =================================================================== IZPITNA POLA 1 (obe ravni)
def _p1n1(X, Y):
    return (krivulja_omejena(X, Y, lambda x: -x * x + 2 * x + 3, -2, 4, -3, 5, MODRA) + krivulja_omejena(X, Y, lambda x: x + 1, -3, 4, -3, 5, RDECA)
            + tocka(X, Y, 2, 3, "T₁", 6, 0) + tocka(X, Y, -1, 0, "T₂", -18, -6))


p1n1 = naloga(
    "1", "funkcije", 6,
    r"Izračunajte presečišči parabole \(y = -x^2 + 2x + 3\) in premice \(y = x + 1\).",
    r"\(T_1(2, 3)\), \(T_2(-1, 0)\)",
    [
        ("−x<sup>2</sup> + 2x + 3 = x + 1  ⇒  x<sup>2</sup> − x − 2 = 0", ""),
        ("(x − 2)(x + 1) = 0  ⇒  x<sub>1</sub> = 2,  x<sub>2</sub> = −1", ""),
        ("!T<sub>1</sub>(2, 3),  T<sub>2</sub>(−1, 0)", "Ordinati izračunamo iz enačbe premice."),
        ("@slika", mreza((-3, 4), (-3, 5), _p1n1, sirina=220)),
    ],
)


def _p1n2(X, Y):
    pts = " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in [(-3, -6), (1, -2), (-3, -2)])
    return (f'<polygon points="{pts}" fill="currentColor" fill-opacity="0.2" stroke="none"/>'
            + crta(X, Y, -3, -7, -3, 3, MODRA) + crta(X, Y, -5, -2, 4, -2, RDECA) + krivulja_omejena(X, Y, lambda x: x - 3, -4, 4, -7, 3, "currentColor")
            + tocka(X, Y, -3, -6, "A", -14, 4) + tocka(X, Y, 1, -2, "B", 4, 14) + tocka(X, Y, -3, -2, "C", -14, -4))


p1n2 = naloga(
    "2", "funkcije", 7,
    r"V koordinatni sistem narišite premice z enačbami \(3 + x = 0\), \(2 + y = 0\) in \(x - y = 3\) ter izračunajte ploščino trikotnika, ki ga oklepajo.",
    r"\(S = 8\)",
    [
        ("x = −3,  y = −2,  y = x − 3", ""),
        ("@slika", mreza((-5, 4), (-7, 3), _p1n2, sirina=230)),
        ("A(−3, −6),  B(1, −2),  C(−3, −2)", "Presečišča po dveh premic."),
        ("|AC| = 4,  |BC| = 4", "Trikotnik je pravokoten s pravim kotom pri C."),
        ("!S = " + U("4 · 4", "2") + " = 8", ""),
    ],
)

p1n3 = naloga(
    "3", "funkcije", 5,
    r"Dana je funkcija \(f(x) = \sqrt{3x + 4}\). Izračunajte \(f(4)\) in \(f\left(\frac{3}{4}\right)\). Zapišite definicijsko območje funkcije \(f\).",
    r"\(f(4) = 4\), \(f\left(\frac{3}{4}\right) = \frac{5}{2}\), \(D_f = \left[-\frac{4}{3}, \infty\right)\)",
    [
        ("!f(4) = " + K("16") + " = 4", ""),
        ("!f(" + U("3", "4") + ") = " + K(U("9", "4") + " + 4") + " = " + K(U("25", "4")) + " = " + U("5", "2"), ""),
        ("3x + 4 ≥ 0  ⇒  x ≥ −" + U("4", "3"), "Pod korenom ne sme biti negativno število."),
        ("!D<sub>f</sub> = [−" + U("4", "3") + ", ∞)", ""),
    ],
)

p1n4 = naloga(
    "4", "funkcije", 7,
    r"Rešite enačbo \(\log_3(x + 71) + \log_3(x - 9) - \log_3(x - 1) = 2\).",
    r"\(x = 10\)",
    [
        ("log<sub>3</sub> " + U("(x + 71)(x − 9)", "x − 1") + " = 2", "Pravila za logaritem produkta in kvocienta."),
        ("(x + 71)(x − 9) = 9(x − 1)", "Definicija logaritma: 3² = 9."),
        ("x<sup>2</sup> + 53x − 630 = 0  ⇒  (x − 10)(x + 63) = 0", ""),
        ("!x = 10", "Rešitev −63 odpade, ker logaritmi negativnih števil niso definirani (potrebno je x > 9)."),
    ],
)

p1n5 = naloga(
    "5", "verjetnostni_racun", 6,
    r"Aleš, Boris, Maja, Nina in Tina se naključno postavijo v vrsto za vstopnice. Kolikšna je verjetnost dogodka \(A\), da stojijo dekleta na začetku vrste?",
    r"\(P(A) = \frac{1}{10}\)",
    [
        ("n = 5! = 120", ""),
        ("m = 3! · 2! = 12", "Tri dekleta na prvih treh mestih v poljubnem vrstnem redu, nato fanta."),
        ("!P(A) = " + U("12", "120") + " = " + U("1", "10"), ""),
    ],
)

_s = 7
_romb = poligon([(20, 120), (20 + 18 * _s, 120), (20 + 18 * _s + 9 * math.sqrt(3) * _s, 120 - 9 * _s), (20 + 9 * math.sqrt(3) * _s, 120 - 9 * _s)],
                [(6, 132, "A"), (20 + 18 * _s - 4, 136, "B"), (20 + 18 * _s + 9 * math.sqrt(3) * _s + 4, 120 - 9 * _s, "C"), (20 + 9 * math.sqrt(3) * _s - 4, 120 - 9 * _s - 6, "D"),
                 (42, 114, "30°"), (20 + 9 * math.sqrt(3) * _s - 40, 104, "v = 9")],
                sirina=270, visina=145,
                crtkano=[(20 + 9 * math.sqrt(3) * _s, 120 - 9 * _s, 20 + 9 * math.sqrt(3) * _s, 120), (20, 120, 20 + 18 * _s + 9 * math.sqrt(3) * _s, 120 - 9 * _s)])

p1n6 = naloga(
    "6", "geometrijski_liki_telesa", 8,
    r"Višina romba \(ABCD\) meri 9. Kot ob osnovnici je \(\angle DAB = \alpha = 30^\circ\). Izračunajte točno dolžino stranice in točno dolžino daljše diagonale romba. Narišite skico.",
    r"\(a = 18\), \(e = |AC| = 18\sqrt{2 + \sqrt{3}} = 9(\sqrt{6} + \sqrt{2})\)",
    [
        ("@slika", _romb),
        ("sin α = " + U("v", "a") + "  ⇒  a = " + U("9", "sin 30°"), ""),
        ("!a = 18", ""),
        ("β = 180° − 30° = 150°", "Daljša diagonala AC leži nasproti topega kota β."),
        ("e<sup>2</sup> = a<sup>2</sup> + a<sup>2</sup> − 2a<sup>2</sup> cos 150° = 324(2 + " + K("3") + ")", "Kosinusni izrek v trikotniku ABC."),
        ("!e = 18" + K("2 + " + K("3")) + " = 9(" + K("6") + " + " + K("2") + ")", ""),
    ],
)

p1n7 = naloga(
    "7", "vektorji_ravnina_prostor", 8,
    r"Dana sta vektorja \(\vec{a} = (-3, 1)\) in \(\vec{b} = (2, 4)\). Zapišite vektor \(2\vec{a} - \frac{1}{2}\vec{b}\), izračunajte skalarni produkt \(\vec{a} \cdot \vec{b}\) in kot \(\alpha\) med vektorjema \(\vec{a}\) in \(\vec{b}\). Velikost kota zaokrožite na stotinko stopinje natančno.",
    r"\(2\vec{a} - \frac{1}{2}\vec{b} = (-7, 0)\), \(\vec{a} \cdot \vec{b} = -2\), \(\alpha \approx 98{,}13^\circ\)",
    [
        ("!2<b>a</b> − " + U("1", "2") + "<b>b</b> = (−6, 2) − (1, 2) = (−7, 0)", ""),
        ("!<b>a</b> · <b>b</b> = −6 + 4 = −2", ""),
        ("cos α = " + U("−2", K("10") + " · " + K("20")) + " = −" + U("1", "5" + K("2")) + " ≈ −0,1414", ""),
        ("!α ≈ 98,13°", ""),
    ],
)

p1n8 = naloga(
    "8", "algebrski_izrazi_enacbe_neenacbe", 7,
    r"Če števec nekega ulomka zmanjšamo za 3, imenovalec pa pomnožimo z 2, dobimo število \(\frac{2}{7}\). Če števec istega ulomka pomnožimo z 2, imenovalec pa zmanjšamo za 3, dobimo število 2. Kateri ulomek je to?",
    r"\(\frac{11}{14}\)",
    [
        (U("x − 3", "2y") + " = " + U("2", "7") + ",  " + U("2x", "y − 3") + " = 2", "Ulomek označimo z x/y."),
        ("7x − 21 = 4y,  x = y − 3", ""),
        ("7(y − 3) − 21 = 4y  ⇒  3y = 42  ⇒  y = 14,  x = 11", ""),
        ("!Ulomek je " + U("11", "14") + ".", ""),
    ],
)

p1n9 = naloga(
    "9", "stevilske_mnozice", 7,
    r"V množici kompleksnih števil rešite enačbo \((1 + \mathrm{i})z + 2\mathrm{i} = 1\). Zapišite realni in imaginarni del rešitve.",
    r"\(z = -\frac{1}{2} - \frac{3}{2}\mathrm{i}\); \(\operatorname{Re} z = -\frac{1}{2}\), \(\operatorname{Im} z = -\frac{3}{2}\)",
    [
        ("z = " + U("1 − 2i", "1 + i"), ""),
        ("z = " + U("(1 − 2i)(1 − i)", "(1 + i)(1 − i)") + " = " + U("1 − 3i + 2i<sup>2</sup>", "2") + " = " + U("−1 − 3i", "2"), "Razširimo s konjugirano vrednostjo imenovalca."),
        ("!Re z = −" + U("1", "2") + ",  Im z = −" + U("3", "2"), ""),
    ],
)

p1n10 = naloga(
    "10", "funkcije", 6,
    r"Določite število \(a\) tako, da bo ostanek pri deljenju polinoma \(p(x) = x^3 - 2x + a\) s polinomom \(q(x) = x - 3\) enak 4. Zapišite količnik \(k(x)\) pri tem deljenju.",
    r"\(a = -17\), \(k(x) = x^2 + 3x + 7\)",
    [
        ("p(3) = 27 − 6 + a = 21 + a", "Ostanek pri deljenju z x − 3 je enak p(3)."),
        ("21 + a = 4  ⇒  a = −17", ""),
        ("!a = −17", ""),
        ("x<sup>3</sup> − 2x − 17 = (x − 3)(x<sup>2</sup> + 3x + 7) + 4", "Hornerjev algoritem s koeficienti 1, 0, −2, −17 pri x = 3 da 1, 3, 7 in ostanek 4."),
        ("!k(x) = x<sup>2</sup> + 3x + 7", ""),
    ],
)

p1n11 = naloga(
    "11", "diferencialni_racun", 6,
    r"Dana je funkcija \(f(x) = \sin 3x + 4\cos x\). Izračunajte njen odvod in dokažite enakost \(f\left(\frac{\pi}{6}\right) - f'\left(\frac{\pi}{6}\right) = 3 + 2\sqrt{3}\).",
    r"\(f'(x) = 3\cos 3x - 4\sin x\)",
    [
        ("!f′(x) = 3 cos 3x − 4 sin x", ""),
        ("f(" + U("π", "6") + ") = sin " + U("π", "2") + " + 4 cos " + U("π", "6") + " = 1 + 2" + K("3"), ""),
        ("f′(" + U("π", "6") + ") = 3 cos " + U("π", "2") + " − 4 sin " + U("π", "6") + " = 0 − 2 = −2", ""),
        ("!f(" + U("π", "6") + ") − f′(" + U("π", "6") + ") = 1 + 2" + K("3") + " + 2 = 3 + 2" + K("3"), ""),
    ],
)


def _p1n12(X, Y):
    pts = [(-2 + i / 20, (-2 + i / 20) ** 2) for i in range(41)] + [(0, 0)]
    pot = "M -2 0 L " + " L ".join(f"{X(x):.1f} {Y(y):.1f}" for x, y in pts)
    pot = "M " + f"{X(-2):.1f} {Y(0):.1f} L " + " L ".join(f"{X(x):.1f} {Y(y):.1f}" for x, y in pts) + " Z"
    tri = " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in [(1, 0), (2, 1), (2, 0)])
    return (f'<path d="{pot}" fill="currentColor" fill-opacity="0.2" stroke="none"/><polygon points="{tri}" fill="currentColor" fill-opacity="0.2" stroke="none"/>'
            + krivulja_omejena(X, Y, lambda x: x * x, -2.4, 0, -1, 5, MODRA) + crta(X, Y, 0, 0, 1, 0, MODRA, False, 2.5)
            + crta(X, Y, 1, 0, 4, 3, MODRA, False, 2) + crta(X, Y, -2, 0, -2, 4, "currentColor", True) + crta(X, Y, 2, 0, 2, 1, "currentColor", True))


p1n12 = naloga(
    "12", "integralski_racun", 7,
    r"Narišite graf funkcije \(f(x) = \begin{cases} x^2; & x < 0 \\ 0; & 0 \le x \le 1 \\ x - 1; & x > 1 \end{cases}\). Izračunajte \(\displaystyle\int_{-2}^{2} f(x)\,dx\).",
    r"\(\dfrac{19}{6}\)",
    [
        ("@slika", mreza((-3, 4), (-1, 5), _p1n12, sirina=230)),
        (INT("2", "−2") + "f(x) dx = " + INT("0", "−2") + "x<sup>2</sup> dx + " + INT("1", "0") + "0 dx + " + INT("2", "1") + "(x − 1) dx", "Integral razdelimo po delih predpisa."),
        ("= " + U("8", "3") + " + 0 + " + U("1", "2"), "Zadnji integral je ploščina trikotnika s katetama 1 in 1."),
        ("!= " + U("19", "6"), ""),
    ],
)

POLA1 = [p1n1, p1n2, p1n3, p1n4, p1n5, p1n6, p1n7, p1n8, p1n9, p1n10, p1n11, p1n12]


# =================================================================== IZPITNA POLA 2 (višja raven, tri obvezne naloge)
def _vr1a(X, Y):
    return (krivulja_omejena(X, Y, lambda x: x ** 3 - 3 * x + 2, -3, 3, -4, 6, MODRA)
            + tocka(X, Y, -2, 0, "", 0, 0) + tocka(X, Y, -1, 4, "(−1, 4)", -20, -8) + tocka(X, Y, 1, 0, "(1, 0)", 4, 14) + tocka(X, Y, 0, 2, "", 0, 0))


def _vr1b(X, Y):
    h = lambda x: (x ** 3 - 3 * x + 2) / (x * x - 2 * x)
    return (crta(X, Y, 0, -8, 0, 8, RDECA, True) + crta(X, Y, 2, -8, 2, 8, RDECA, True) + krivulja_omejena(X, Y, lambda x: x + 2, -8, 6, -8, 8, RDECA)
            + krivulja_omejena(X, Y, h, -8, -0.02, -8, 8, MODRA) + krivulja_omejena(X, Y, h, 0.02, 1.98, -8, 8, MODRA) + krivulja_omejena(X, Y, h, 2.02, 6, -8, 8, MODRA)
            + tocka(X, Y, -2, 0, "", 0, 0) + tocka(X, Y, 1, 0, "", 0, 0))


vr2n1 = naloga(
    "1", ["funkcije", "diferencialni_racun"], 15,
    r"Dani sta funkciji \(f(x) = x^3 - 3x + 2\) in \(g(x) = x^2 - 2x\)."
    r"<br>a) Izračunajte ničli funkcije \(f\) in točki, v katerih doseže funkcija \(f\) lokalna ekstrema. Narišite graf funkcije \(f\). (6 točk)"
    r"<br>b) Narišite graf racionalne funkcije \(h(x) = \dfrac{f(x)}{g(x)}\). (Stacionarnih točk ni treba računati.) (4 točke)"
    r"<br>c) Izračunajte ničli funkcije \(u(x) = g(|x + 1|) - 3\). (5 točk)",
    r"a) ničli −2 in 1 (dvojna); maksimum \((-1, 4)\), minimum \((1, 0)\) &nbsp; b) pola 0 in 2, poševna asimptota \(y = x + 2\) &nbsp; c) \(x = 2\), \(x = -4\)",
    [
        "## a)",
        ("f(x) = (x − 1)<sup>2</sup>(x + 2)", "Ugibamo ničlo 1 in delimo."),
        ("!ničli: x = −2,  x = 1 (dvojna)", ""),
        ("f′(x) = 3x<sup>2</sup> − 3 = 0  ⇒  x = ±1", ""),
        ("!maksimum (−1, 4),  minimum (1, 0)", ""),
        ("@slika", mreza((-3, 3), (-4, 6), _vr1a, sirina=220)),
        "## b)",
        ("h(x) = " + U("(x − 1)<sup>2</sup>(x + 2)", "x(x − 2)"), ""),
        ("!pola: x = 0,  x = 2", "Ničle so iste kot pri f: −2 in dvojna 1."),
        ("x<sup>3</sup> − 3x + 2 = (x + 2)(x<sup>2</sup> − 2x) + (x + 2)", "Deljenje števca z imenovalcem."),
        ("!poševna asimptota: y = x + 2", ""),
        ("@slika", mreza((-8, 6), (-8, 8), _vr1b, sirina=300)),
        "## c)",
        ("u(x) = |x + 1|<sup>2</sup> − 2|x + 1| − 3", ""),
        ("t = |x + 1|:  t<sup>2</sup> − 2t − 3 = (t − 3)(t + 1) = 0", "Nova neznanka; t ≥ 0, zato t = −1 odpade."),
        ("|x + 1| = 3", ""),
        ("!x = 2,  x = −4", ""),
    ],
)

vr2n2 = naloga(
    "2", "zaporedja_vrste", 12,
    r"Naj bo \(\dfrac{x + 1}{x} + \left(\dfrac{x + 1}{x}\right)^2 + \left(\dfrac{x + 1}{x}\right)^3 + \ldots\) \((x \ne 0, x \ne -1)\) neskončna geometrijska vrsta."
    r"<br>a) Izračunajte točno vsoto vrste za \(x = -\dfrac{\sqrt{3}}{2}\). (4 točke)"
    r"<br>b) Za katero število \(x\) je vsota vrste enaka 1? (3 točke)"
    r"<br>c) Izračunajte, za katere vrednosti \(x\) je dana vrsta konvergentna. (5 točk)",
    r"a) \(s = \frac{\sqrt{3} - 2}{2}\) &nbsp; b) \(x = -2\) &nbsp; c) \(x < -\frac{1}{2}\), \(x \ne -1\)",
    [
        (None, "Prvi člen in količnik sta enaka: a₁ = q = (x + 1)/x. Za konvergentno vrsto je s = a₁/(1 − q) = ((x + 1)/x)/(−1/x) = −(x + 1)."),
        "## a)",
        ("q = 1 + " + U("1", "x") + " = 1 − " + U("2", K("3")) + " ≈ −0,155", "|q| < 1, vrsta je konvergentna."),
        ("!s = −(1 − " + U(K("3"), "2") + ") = " + U(K("3") + " − 2", "2"), ""),
        "## b)",
        ("−(x + 1) = 1  ⇒  x = −2", ""),
        ("!x = −2", "Preverimo: q = (−1)/(−2) = 1/2, vrsta je konvergentna."),
        "## c)",
        ("|" + U("x + 1", "x") + "| < 1  ⇒  −1 < 1 + " + U("1", "x") + " < 1  ⇒  −2 < " + U("1", "x") + " < 0", ""),
        ("x < 0  in  1 > −2x  ⇒  x < −" + U("1", "2"), "Neenačbo −2 < 1/x pomnožimo z negativnim x."),
        ("!x < −" + U("1", "2") + "  (x ≠ −1)", ""),
    ],
)

_pravok = poligon([(20, 130), (240, 130), (240, 40), (20, 40)],
                  [(6, 142, "A"), (244, 142, "B"), (244, 36, "C"), (6, 36, "D"), (246, 112, "M"), (126, 98, "P"), (126, 146, "a"), (8, 90, "b")],
                  sirina=270, visina=155, crtkano=[(20, 130, 240, 40), (20, 40, 240, 107.5)])

vr2n3 = naloga(
    "3", ["geometrijski_liki_telesa", "diferencialni_racun", "vektorji_ravnina_prostor"], 13,
    r"V pravokotnikih, ki nastopajo v naslednjih nalogah, označimo \(|AB| = a\) in \(|BC| = b\)."
    r"<br>a) Obseg pravokotnika meri \(880\ \mathrm{cm}\). Izračunajte stranici \(a\) in \(b\), tako da bo ploščina pravokotnika največja. (4 točke)"
    r"<br>b) Pravokotnik (\(a = 8\ \mathrm{cm}\), \(b = 3\ \mathrm{cm}\)) zavrtimo za \(360^\circ\) okrog osi zunaj pravokotnika, ki je vzporedna stranici \(BC\) in od nje oddaljena za \(d = 2\ \mathrm{cm}\). Izračunajte prostornino in površino vrtenine. Rezultat naj bo točen. (5 točk)"
    r"<br>c) Točka \(M\) leži na stranici \(BC\) tako, da je \(|BM| : |MC| = 1 : 3\). Presečišče daljic \(DM\) z diagonalo \(AC\) označimo s \(P\). V kolikšnem razmerju deli točka \(P\) diagonalo \(AC\)? Zapišite razmerje \(|AP| : |PC|\). (4 točke)",
    r"a) \(a = b = 220\ \mathrm{cm}\) &nbsp; b) \(V = 288\pi\ \mathrm{cm^3}\), \(P = 264\pi\ \mathrm{cm^2}\) &nbsp; c) \(|AP| : |PC| = 4 : 3\)",
    [
        "## a)",
        ("a + b = 440  ⇒  S(a) = a(440 − a)", ""),
        ("S′(a) = 440 − 2a = 0  ⇒  a = 220", "Lahko tudi s temenom parabole."),
        ("!a = b = 220 cm", "Največjo ploščino ima kvadrat."),
        "## b)",
        ("r<sub>1</sub> = d + a = 10 cm,  r<sub>2</sub> = d = 2 cm,  v = b = 3 cm", "Nastane valj, iz katerega je izrezan ožji valj (cev)."),
        ("V = π(r<sub>1</sub><sup>2</sup> − r<sub>2</sub><sup>2</sup>)v = π(100 − 4) · 3", ""),
        ("!V = 288π cm<sup>3</sup>", ""),
        ("P = 2π(r<sub>1</sub><sup>2</sup> − r<sub>2</sub><sup>2</sup>) + 2πr<sub>1</sub>v + 2πr<sub>2</sub>v = 192π + 60π + 12π", "Dva kolobarja, zunanji in notranji plašč."),
        ("!P = 264π cm<sup>2</sup>", ""),
        "## c)",
        ("@slika", _pravok),
        ("△APD ~ △CPM", "Kota pri P sta sovršna, AD ∥ CM."),
        (U("|AP|", "|PC|") + " = " + U("|AD|", "|CM|") + " = " + U("b", "3b/4"), "|CM| = 3/4 |BC|."),
        ("!|AP| : |PC| = 4 : 3", ""),
    ],
)

POLE = [
    ("osnovna", 1, POLA1),
    ("visja", 1, POLA1),
    ("visja", 2, [vr2n1, vr2n2, vr2n3]),
]
