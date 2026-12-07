# Spomladanski rok 2010, prave pole RIC: M101-401-1-1 (osnovna), M101-402-1-1 in M101-402-1-2 (višja)
# Stara oblika mature: obe ravni imata enako izpitno polo 1 (12 nalog, 80 točk), višja raven še polo 2 (3 obvezne naloge, 40 točk).
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M101-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, BINOM, naloga, mreza, krivulja, parametricna, tocka, MODRA, RDECA
from slike import crta, krivulja_omejena, poligon, puscica, trig_graf

LETO, ROK = 2010, "spomladanski"
RIC = {
    "osnovna1": "https://www.ric.si/mma/m101-401-1-1/2010101313142331/?m=1286968463",
    "visja1": "https://www.ric.si/mma/m101-402-1-1/2010101313151247/?m=1286968512",
    "visja2": "https://www.ric.si/mma/m101-402-1-2/2010101313153915/?m=1286968539",
    "ocenjevanje": "https://www.ric.si/mma/m101-401-1-3/2010101313144501/?m=1286968485",
}
NAVODILO = {("visja", 2): "90 minut, 3 strukturirane naloge, 40 točk. Vse naloge so obvezne. Računalo je dovoljeno."}
FUN = "/views/matematika/snov/funkcije/"


# =================================================================== IZPITNA POLA 1 (obe ravni)
def _p1n1(X, Y):
    return (krivulja(X, Y, lambda x: -x / 2 + 5, -1, 12) + tocka(X, Y, 0, 5, "A(0, 5)", 6, -6) + tocka(X, Y, 10, 0, "B(10, 0)", -20, 16)
            + f'<text x="{X(8):.1f}" y="{Y(0.3):.1f}" font-size="11" fill="{RDECA}">β</text>')


p1n1 = naloga(
    "1", "funkcije", 6,
    r"V danem koordinatnem sistemu označite točki \(A(0, 5)\) in \(B(10, 0)\) ter skozi njiju narišite premico. Napišite enačbo te premice in izračunajte kot \(\angle ABO\) (\(O\) je izhodišče koordinatnega sistema). Rezultat zaokrožite na kotne minute.",
    r"\(y = -\dfrac{1}{2}x + 5\), \(\angle ABO \approx 26^\circ 34'\)",
    [
        ("@slika", mreza((-1, 12), (-1, 7), _p1n1, sirina=280)),
        ("k = " + U("0 − 5", "10 − 0") + " = −" + U("1", "2"), ""),
        ("!y = −" + U("1", "2") + "x + 5", "Začetna vrednost je 5."),
        ("tan ∠ABO = " + U("|OA|", "|OB|") + " = " + U("5", "10"), "Trikotnik ABO je pravokoten s pravim kotom pri O."),
        ("!∠ABO ≈ 26°34′", ""),
    ],
    snov=FUN + "linearna_razlaga.html",
)

p1n2 = naloga(
    "2", "algebrski_izrazi_enacbe_neenacbe", 7,
    r"Razstavite izraze v množici realnih števil ali pa napišite, da to ni mogoče: \(2x^3 + x^2\), \(x^2 - 16\), \(x^2 + 25\), \(x^2 - 2x + 15\), \(x^2 - 6x + 8\), \(x^3 + 3x^2 - 9x - 27\).",
    r"\(x^2(2x + 1)\); \((x - 4)(x + 4)\); ni mogoče; ni mogoče; \((x - 2)(x - 4)\); \((x + 3)^2(x - 3)\)",
    [
        ("!2x<sup>3</sup> + x<sup>2</sup> = x<sup>2</sup>(2x + 1)", ""),
        ("!x<sup>2</sup> − 16 = (x − 4)(x + 4)", ""),
        ("!x<sup>2</sup> + 25: ni mogoče", "Vsota kvadratov nima realnih ničel."),
        ("!x<sup>2</sup> − 2x + 15: ni mogoče", "D = 4 − 60 < 0."),
        ("!x<sup>2</sup> − 6x + 8 = (x − 2)(x − 4)", ""),
        ("x<sup>2</sup>(x + 3) − 9(x + 3) = (x + 3)(x<sup>2</sup> − 9)", "Združevanje členov."),
        ("!x<sup>3</sup> + 3x<sup>2</sup> − 9x − 27 = (x + 3)<sup>2</sup>(x − 3)", ""),
    ],
)

p1n3 = naloga(
    "3", "funkcije", 6,
    r"Dani sta kvadratna funkcija \(f(x) = -2x^2 + 3x - 4\) in linearna funkcija \(g(x) = 2x - 4\). Izračunajte presečišči njunih grafov.",
    r"\(P_1(0, -4)\), \(P_2\left(\dfrac{1}{2}, -3\right)\)",
    [
        ("−2x<sup>2</sup> + 3x − 4 = 2x − 4  ⇒  −2x<sup>2</sup> + x = 0", ""),
        ("x(1 − 2x) = 0:  x<sub>1</sub> = 0,  x<sub>2</sub> = " + U("1", "2"), ""),
        ("!P<sub>1</sub>(0, −4),  P<sub>2</sub>(" + U("1", "2") + ", −3)", "Vrednosti izračunamo z g(x)."),
    ],
    snov=FUN + "kvadratna_razlaga.html",
)

p1n4 = naloga(
    "4", "geometrijski_liki_telesa", 6,
    r"V paralelogramu \(ABCD\) merita stranici \(6\ \mathrm{cm}\) in \(4\ \mathrm{cm}\), eden od notranjih kotov pa \(60^\circ\). Narišite skico. Izračunajte ploščino in dolžino daljše od obeh diagonal.",
    r"\(S = 12\sqrt{3}\ \mathrm{cm^2} \approx 20{,}78\ \mathrm{cm^2}\), \(e = 2\sqrt{19}\ \mathrm{cm} \approx 8{,}72\ \mathrm{cm}\)",
    [
        ("@slika", poligon([(15, 120), (165, 120), (215, 33), (65, 33)], [(3, 132, "A"), (166, 134, "B"), (218, 28, "C"), (54, 28, "D"), (80, 134, "6 cm"), (6, 70, "4 cm"), (24, 104, "60°"), (120, 66, "e")], sirina=235, visina=140, crtkano=[(15, 120, 215, 33)])),
        ("!S = a b sin 60° = 6 · 4 · " + U(K("3"), "2") + " = 12" + K("3") + " cm<sup>2</sup> ≈ 20,78 cm<sup>2</sup>", ""),
        ("e<sup>2</sup> = a<sup>2</sup> + b<sup>2</sup> − 2ab cos 120° = 36 + 16 + 24 = 76", "Daljša diagonala leži nasproti topega kota 120°."),
        ("!e = 2" + K("19") + " cm ≈ 8,72 cm", ""),
    ],
)

p1n5 = naloga(
    "5", "funkcije", 8,
    r"Dana je funkcija \(f(x) = 2\sin x - 1\). Izračunajte ničle te funkcije in narišite njen graf v dani koordinatni sistem.",
    r"\(x = \dfrac{\pi}{6} + 2k\pi\), \(x = \dfrac{5\pi}{6} + 2k\pi\), \(k \in \mathbb{Z}\)",
    [
        ("sin x = " + U("1", "2"), ""),
        ("!x = " + U("π", "6") + " + 2kπ,  x = " + U("5π", "6") + " + 2kπ,  k ∈ ℤ", ""),
        (None, "Graf dobimo iz grafa y = sin x z raztegom s faktorjem 2 v smeri osi y in premikom za 1 navzdol: zaloga vrednosti je [−3, 1]."),
        ("@slika", trig_graf([(lambda x: 2 * math.sin(x) - 1, MODRA)], (-4, 4), (-3.4, 3.4), sirina=440, visina=200)),
    ],
    snov=FUN + "kotne_razlaga.html",
)


def _p1n6(X, Y):
    t = ""
    for s in (1, -1):
        t += parametricna(X, Y, lambda u, s=s: s * 4 * math.cosh(u), lambda u: 2 * math.sinh(u), -1.75, 1.75)
    return t + tocka(X, Y, -math.sqrt(20), 0, "F₁", -6, -6) + tocka(X, Y, 4, 0, "B", -12, -6)


p1n6 = naloga(
    "6", "stoznice", 8,
    r"Hiperbola na sliki ima gorišče v točki \(F_1(-\sqrt{20}, 0)\), teme pa v točki \(B(4, 0)\). Napišite enačbo hiperbole in enačbi njenih asimptot."
    + mreza((-12, 12), (-6, 6), _p1n6, sirina=380),
    r"\(\dfrac{x^2}{16} - \dfrac{y^2}{4} = 1\), \(y = \pm\dfrac{1}{2}x\)",
    [
        ("a = 4,  e = " + K("20"), "Središče je v izhodišču."),
        ("b<sup>2</sup> = e<sup>2</sup> − a<sup>2</sup> = 20 − 16 = 4", ""),
        ("!" + U("x<sup>2</sup>", "16") + " − " + U("y<sup>2</sup>", "4") + " = 1", ""),
        ("!y = ±" + U("b", "a") + "x = ±" + U("1", "2") + "x", ""),
    ],
)

p1n7 = naloga(
    "7", "funkcije", 5,
    r"Rešite enačbo \(\log(x + 2) - \log x = 1\).",
    r"\(x = \dfrac{2}{9}\)",
    [
        ("log " + U("x + 2", "x") + " = 1  ⇒  " + U("x + 2", "x") + " = 10", "Desetiški logaritem."),
        ("x + 2 = 10x", ""),
        ("!x = " + U("2", "9"), "Rešitev je pozitivna, zato sta oba logaritma definirana."),
    ],
    snov=FUN + "logaritemska_razlaga.html",
)


def _p1n8(X, Y, c=False):
    t = puscica(X, Y, 0, 0, 4, 2, "a", 3.2, 1.3) + puscica(X, Y, 0, 0, 0, 3, "b", 0.15, 2.4)
    if c:
        t += puscica(X, Y, 0, 0, 2, -2, "c", 1.2, -1.5, barva=RDECA)
    return t


p1n8 = naloga(
    "8", "vektorji_ravnina_prostor", 8,
    r"V koordinatnem sistemu sta narisana vektorja \(\vec{a}\) in \(\vec{b}\). Narišite vektor \(\vec{c} = \dfrac{1}{2}\vec{a} - \vec{b}\). Kolikšni sta točni dolžini vektorjev \(\vec{a}\) in \(\vec{b}\)? Koliko meri kot \(\varphi\) med \(\vec{a}\) in \(\vec{b}\) (rezultat zaokrožite na stotinko stopinje)?"
    + mreza((-4, 5), (-3, 3.5), _p1n8, sirina=260),
    r"\(\vec{c} = (2, -2)\), \(|\vec{a}| = 2\sqrt{5}\), \(|\vec{b}| = 3\), \(\varphi \approx 63{,}43^\circ\)",
    [
        ("a = (4, 2),  b = (0, 3)", "Komponente odčitamo s slike."),
        ("!c = (2, 1) − (0, 3) = (2, −2)", ""),
        ("@slika", mreza((-4, 5), (-3, 3.5), lambda X, Y: _p1n8(X, Y, True), sirina=260)),
        ("!|a| = " + K("20") + " = 2" + K("5") + ",  |b| = 3", ""),
        ("cos φ = " + U("a · b", "|a| |b|") + " = " + U("6", "2" + K("5") + " · 3") + " = " + U("1", K("5")), ""),
        ("!φ ≈ 63,43°", ""),
    ],
)

p1n9 = naloga(
    "9", "stevilske_mnozice", 6,
    r"Izračunajte vrednost izraza \(11 \cdot (-1)^{n - 1} + (3 - 2 \cdot 2)^n - (-1)^{n + 1} + 3 \cdot 1^0\) za vsako sodo naravno število \(n\).",
    r"\(-6\)",
    [
        ("(−1)<sup>n − 1</sup> = −1,  (−1)<sup>n</sup> = 1,  (−1)<sup>n + 1</sup> = −1", "n − 1 in n + 1 sta liha, n je sod."),
        ("11 · (−1) + (−1)<sup>n</sup> − (−1) + 3 · 1 = −11 + 1 + 1 + 3", "3 − 2 · 2 = −1."),
        ("!= −6", ""),
    ],
)

p1n10 = naloga(
    "10", "verjetnostni_racun", 6,
    r"Na zabavi je bilo 16 oseb: 4 poročeni pari, 5 samskih moških in 3 samske ženske. Za družabno igro naključno izberemo 2 osebi. Izračunajte verjetnosti dogodkov:"
    r"<br>A – izbrani osebi sta zakonski par,<br>B – izbrani osebi sta samski in različnih spolov.",
    r"\(P(A) = \dfrac{1}{30}\), \(P(B) = \dfrac{1}{8}\)",
    [
        ("n = " + BINOM("16", "2") + " = 120", ""),
        ("!P(A) = " + U("4", "120") + " = " + U("1", "30"), "Ugodni izidi so 4 zakonski pari."),
        ("!P(B) = " + U("5 · 3", "120") + " = " + U("1", "8"), "En samski moški in ena samska ženska."),
    ],
)

p1n11 = naloga(
    "11", "integralski_racun", 7,
    r"Izračunajte nedoločeni integral \(\displaystyle\int \frac{x - 2\sqrt{x} + 5x^2}{x^2}\,\mathrm{d}x\).",
    r"\(\ln|x| + \dfrac{4}{\sqrt{x}} + 5x + C\)",
    [
        ("∫ (" + U("1", "x") + " − 2x<sup>−3/2</sup> + 5) dx", "Vsak člen števca delimo z x²."),
        ("!= ln|x| + " + U("4", K("x")) + " + 5x + C", "∫ x^(−3/2) dx = −2x^(−1/2)."),
    ],
)

p1n12 = naloga(
    "12", "diferencialni_racun", 7,
    r"Tangenta na graf funkcije \(f(x) = a\ln x + x^2 - 2\) v točki z absciso \(x_0 = 1\) je pravokotna na premico z enačbo \(2x + 3y - 1 = 0\). Izračunajte realno število \(a\).",
    r"\(a = -\dfrac{1}{2}\)",
    [
        ("k<sub>p</sub> = −" + U("2", "3") + "  ⇒  k<sub>t</sub> = " + U("3", "2"), "Pravokotni premici: k₁ · k₂ = −1."),
        ("f′(x) = " + U("a", "x") + " + 2x,  f′(1) = a + 2", ""),
        ("a + 2 = " + U("3", "2"), ""),
        ("!a = −" + U("1", "2"), ""),
    ],
)

POLA1 = [p1n1, p1n2, p1n3, p1n4, p1n5, p1n6, p1n7, p1n8, p1n9, p1n10, p1n11, p1n12]


# =================================================================== IZPITNA POLA 2 (višja raven, tri obvezne naloge)
def _vr1(X, Y):
    f = lambda x: (x - 2) ** 2 / x
    pts = [(1 + 3 * i / 60, f(1 + 3 * i / 60)) for i in range(61)]
    pot = f"M {X(1):.1f} {Y(1):.1f} L {X(4):.1f} {Y(1):.1f} " + " ".join(f"L {X(x):.1f} {Y(y):.1f}" for x, y in reversed(pts)) + " Z"
    return (f'<path d="{pot}" fill="{MODRA}" fill-opacity="0.2" stroke="none"/>'
            + krivulja_omejena(X, Y, f, -7, -0.05, -12, 8) + krivulja_omejena(X, Y, f, 0.05, 9, -12, 8)
            + crta(X, Y, -7, -11, 9, 5, "currentColor", crtkano=True, debelina=1) + crta(X, Y, -7, 1, 9, 1, RDECA, debelina=1.2)
            + tocka(X, Y, 2, 0, "E₁(2, 0)", 4, 14) + tocka(X, Y, -2, -8, "E₂(−2, −8)", -26, 24))


vr2n1 = naloga(
    "1", ["funkcije", "diferencialni_racun", "integralski_racun"], 14,
    r"Dana je funkcija \(f(x) = \dfrac{(x - 2)^2}{x}\)."
    r"<br>a) Določite ničle, pole, asimptote in stacionarne točke dane funkcije. (4 točke)"
    r"<br>b) Narišite graf funkcije \(f\). (3 točke)"
    r"<br>c) Rešite neenačbo \(f(x) \le 1\). (2 točki)"
    r"<br>d) Izračunajte ploščino lika, ki ga omejujeta premica \(y = 1\) in graf funkcije \(f\). (5 točk)",
    r"a) ničla 2, pol 0, asimptoti \(x = 0\) in \(y = x - 4\), \(E_1(2, 0)\), \(E_2(-2, -8)\) &nbsp; c) \((-\infty, 0) \cup [1, 4]\) &nbsp; d) \(S = \frac{15}{2} - 4\ln 4 \approx 1{,}9548\)",
    [
        "## a)",
        ("!ničla x = 2 (dvojna),  pol x = 0", ""),
        ("f(x) = x − 4 + " + U("4", "x"), "Delimo števec z imenovalcem."),
        ("!poševna asimptota y = x − 4", ""),
        ("f′(x) = 1 − " + U("4", "x<sup>2</sup>") + " = 0  ⇒  x = ±2", ""),
        ("!E<sub>1</sub>(2, 0),  E<sub>2</sub>(−2, −8)", ""),
        "## b)",
        ("@slika", mreza((-7, 9), (-12, 8), _vr1, sirina=300)),
        "## c)",
        ("x > 0:  (x − 2)<sup>2</sup> ≤ x  ⇒  x<sup>2</sup> − 5x + 4 ≤ 0  ⇒  1 ≤ x ≤ 4", "Pri x > 0 lahko pomnožimo z x brez spremembe znaka."),
        ("x < 0:  f(x) < 0 ≤ 1", "Za negativne x je števec nenegativen, imenovalec negativen."),
        ("!x ∈ (−∞, 0) ∪ [1, 4]", ""),
        "## d)",
        ("S = " + INT("4", "1") + "(1 − x + 4 − " + U("4", "x") + ") dx = [5x − " + U("x<sup>2</sup>", "2") + " − 4 ln x]<sub>1</sub><sup>4</sup>", "Na [1, 4] je premica nad grafom."),
        ("= (12 − 4 ln 4) − " + U("9", "2"), ""),
        ("!S = " + U("15", "2") + " − 4 ln 4 ≈ 1,9548", ""),
    ],
    snov=FUN + "racionalna_razlaga.html",
)


def _vr2(X, Y):
    return (f'<polygon points="{X(2):.1f},{Y(1):.1f} {X(-1):.1f},{Y(4):.1f} {X(-2):.1f},{Y(-3):.1f}" fill="none" stroke="{MODRA}" stroke-width="1.6"/>'
            + parametricna(X, Y, lambda t: -1.5 + 5 / math.sqrt(2) * math.cos(t), lambda t: 0.5 + 5 / math.sqrt(2) * math.sin(t), 0, 2 * math.pi, barva="currentColor")
            + crta(X, Y, 2, 1, -34 / 25, 37 / 25, RDECA, crtkano=True, debelina=1)
            + tocka(X, Y, 2, 1, "A", 6, 4) + tocka(X, Y, -1, 4, "B", 4, -6) + tocka(X, Y, -2, -3, "C", -14, 12)
            + tocka(X, Y, -34 / 25, 37 / 25, "A′", -20, -2) + tocka(X, Y, -5 / 3, -8 / 3, "M", 8, 4))


vr2n2 = naloga(
    "2", ["vektorji_ravnina_prostor", "geometrijski_liki_telesa", "stoznice"], 13,
    r"V ravnini so dane točke \(A(2, 1)\), \(B(-1, 4)\) in \(C(-2, -3)\)."
    r"<br>a) Dokažite, da je trikotnik \(ABC\) pravokoten. Izračunajte ploščino trikotniku očrtanega kroga. Rezultat naj bo točen. (5 točk)"
    r"<br>b) Izračunajte koordinati točke \(A'\), ki je pravokotna projekcija točke \(A\) na daljico \(BC\). (3 točke)"
    r"<br>c) Točka \(M\) leži na daljici \(AC\). Zapišite koordinati točke \(M\) tako, da bo ploščina trikotnika \(ABM\) enaka 11. (5 točk)",
    r"a) pravi kot pri \(A\), \(S = \frac{25\pi}{2}\) &nbsp; b) \(A'\left(-\frac{34}{25}, \frac{37}{25}\right)\) &nbsp; c) \(M\left(-\frac{5}{3}, -\frac{8}{3}\right)\)",
    [
        "## a)",
        ("AB = (−3, 3),  AC = (−4, −4),  AB · AC = 12 − 12 = 0", ""),
        ("!Kot pri A je pravi.", ""),
        ("R = " + U("|BC|", "2") + " = " + U(K("50"), "2") + " = " + U("5" + K("2"), "2"), "Središče očrtanega kroga je razpolovišče hipotenuze (Talesov izrek)."),
        ("!S = πR<sup>2</sup> = " + U("25π", "2"), ""),
        "## b)",
        ("BC: y = 7x + 11", ""),
        ("AA′: y = −" + U("1", "7") + "x + " + U("9", "7"), "Pravokotnica skozi A."),
        ("!A′(−" + U("34", "25") + ", " + U("37", "25") + ")", "Presečišče obeh premic."),
        "## c)",
        ("AC: y = x − 1,  M(x, x − 1)", ""),
        ("S = " + U("1", "2") + "|(−3)(x − 2) − 3(x − 2)| = |6 − 3x| = 11", "Ploščina trikotnika iz koordinat oglišč."),
        ("x = −" + U("5", "3") + "  (x = " + U("17", "3") + " ne leži na daljici AC)", ""),
        ("!M(−" + U("5", "3") + ", −" + U("8", "3") + ")", ""),
        ("@slika", mreza((-6, 3.5), (-4.5, 5), _vr2, sirina=260)),
    ],
)


def _vr3a(X, Y):
    return tocka(X, Y, 2, -4, "z = 2 − 4i", 6, 4)


def _vr3d(X, Y):
    return parametricna(X, Y, lambda t: 1 + 2 * math.cos(t), lambda t: 2 * math.sin(t), 0, 2 * math.pi) + tocka(X, Y, 1, 0, "", 0, 0)


vr2n3 = naloga(
    "3", "stevilske_mnozice", 13,
    r"Rešite naslednje naloge iz kompleksnih števil."
    r"<br>a) V kompleksni ravnini narišite sliko kompleksnega števila \(z = 10(1 + 2\mathrm{i})^{-1}\). (2 točki)"
    r"<br>b) Izračunajte vsa realna števila \(x\), za katera je število \(z = 6x^3\mathrm{i}^{2009} + 5x^2\mathrm{i}^{2011} - 12x\mathrm{i}^{2013} + 4\mathrm{i}^{2007} + (x^2 + 1)\mathrm{i}^{2008} + x + 5\) realno število. (5 točk)"
    r"<br>c) Dano je kompleksno število \(w = 1 - \mathrm{i}\). Izračunajte vsa kompleksna števila \(z = x + \mathrm{i}y\), za katera je \(\mathrm{Re}(w \cdot z) = 0\) in \(|z \cdot \overline{w}| = 2\). (4 točke)"
    r"<br>d) V kompleksni ravnini narišite množico točk, ki ustreza pogoju \(|z - 1| = 2\). (2 točki)",
    r"a) \(z = 2 - 4\mathrm{i}\) &nbsp; b) \(x = 2\), \(x = -\frac{1}{2}\), \(x = -\frac{2}{3}\) &nbsp; c) \(z_1 = -1 + \mathrm{i}\), \(z_2 = 1 - \mathrm{i}\) &nbsp; d) krožnica s središčem 1 in polmerom 2",
    [
        "## a)",
        ("!z = " + U("10(1 − 2i)", "5") + " = 2 − 4i", ""),
        ("@slika", mreza((-2, 4), (-5, 1.5), _vr3a, sirina=180)),
        "## b)",
        ("i<sup>2009</sup> = i,  i<sup>2011</sup> = −i,  i<sup>2013</sup> = i,  i<sup>2007</sup> = −i,  i<sup>2008</sup> = 1", "Potence števila i se ponavljajo s periodo 4."),
        ("Im z = 6x<sup>3</sup> − 5x<sup>2</sup> − 12x − 4 = 0", "Število je realno, ko je imaginarna komponenta 0."),
        ("(x − 2)(6x<sup>2</sup> + 7x + 2) = (x − 2)(2x + 1)(3x + 2) = 0", "Uganemo ničlo x = 2."),
        ("!x<sub>1</sub> = 2,  x<sub>2</sub> = −" + U("1", "2") + ",  x<sub>3</sub> = −" + U("2", "3"), ""),
        "## c)",
        ("w · z = (x + y) + (y − x)i  ⇒  x + y = 0", ""),
        ("|z| · |w̄| = |z| · " + K("2") + " = 2  ⇒  x<sup>2</sup> + y<sup>2</sup> = 2", ""),
        ("2x<sup>2</sup> = 2  ⇒  x = ±1", ""),
        ("!z<sub>1</sub> = −1 + i,  z<sub>2</sub> = 1 − i", ""),
        "## d)",
        ("!krožnica s središčem v točki 1 in polmerom 2", "|z − 1| je razdalja točke z od točke 1."),
        ("@slika", mreza((-2, 4), (-3, 3), _vr3d, sirina=200)),
    ],
)

POLE = [
    ("osnovna", 1, POLA1),
    ("visja", 1, POLA1),
    ("visja", 2, [vr2n1, vr2n2, vr2n3]),
]
