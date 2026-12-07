# Jesenski rok 2012, prave pole RIC: M122-401-1-1 (osnovna), M122-402-1-1 in M122-402-1-2 (višja)
# Stara oblika mature: obe ravni imata enako izpitno polo 1 (12 nalog, 80 točk), višja raven še polo 2 (4 naloge, 40 točk).
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M122-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, BINOM, naloga, mreza, krivulja, parametricna, tocka, MODRA, RDECA
from slike import crta, poligon

LETO, ROK = 2012, "jesenski"
RIC = {
}
FUN = "/views/matematika/snov/funkcije/"

# =================================================================== IZPITNA POLA 1 (obe ravni)
p1n1 = naloga(
    "1", "algebrski_izrazi_enacbe_neenacbe", 6,
    r"Rešite te štiri enačbe v množici realnih števil. Rešitve naj bodo zapisane točno."
    r"<br>1.1. \(2x - 1 = 0\) (1)<br>1.2. \(2x^2 - 1 = 0\) (2)<br>1.3. \(2x^3 - 1 = 0\) (1)<br>1.4. \(2x^4 - 1 = 0\) (2)",
    r"1.1. \(x = \dfrac{1}{2}\) &nbsp; 1.2. \(x = \pm\dfrac{\sqrt{2}}{2}\) &nbsp; 1.3. \(x = \sqrt[3]{\dfrac{1}{2}}\) &nbsp; 1.4. \(x = \pm\sqrt[4]{\dfrac{1}{2}}\)",
    [
        ("!1.1.  x = " + U("1", "2"), ""),
        ("!1.2.  x<sup>2</sup> = " + U("1", "2") + "  ⇒  x<sub>1,2</sub> = ±" + U(K("2"), "2"), ""),
        ("!1.3.  x<sup>3</sup> = " + U("1", "2") + "  ⇒  x = " + K(U("1", "2"), 3), "Liha potenca ima eno realno rešitev."),
        ("!1.4.  x<sup>4</sup> = " + U("1", "2") + "  ⇒  x<sub>1,2</sub> = ±" + K(U("1", "2"), 4), "Soda potenca: dve realni rešitvi."),
    ],
)


def _p1n2(X, Y):
    T = [(0, -4), (1, 0), (0, 2), (-1, 0)]
    pot = "M " + " L ".join(f"{X(x):.1f} {Y(y):.1f}" for x, y in T) + " Z"
    return (f'<path d="{pot}" fill="{MODRA}" fill-opacity="0.15" stroke="none"/>'
            + krivulja(X, Y, lambda x: -4 * x - 4, -2, 0.25) + krivulja(X, Y, lambda x: 4 * x - 4, -0.25, 2)
            + krivulja(X, Y, lambda x: -2 * x + 2, -1, 3, RDECA) + krivulja(X, Y, lambda x: 2 * x + 2, -3, 1, RDECA)
            + tocka(X, Y, 0, -4, "(0, −4)", 6, 4) + tocka(X, Y, 1, 0, "", 0, 0) + tocka(X, Y, 0, 2, "(0, 2)", 6, -4) + tocka(X, Y, -1, 0, "", 0, 0))


p1n2 = naloga(
    "2", ["funkcije", "geometrijski_liki_telesa"], 7,
    r"V koordinatni sistem narišite premice z enačbami \(y = -4x - 4\), \(y = 4x - 4\), \(y = -2x + 2\) in \(y = 2x + 2\). Natančno izračunajte obseg in ploščino lika, ki ga omejujejo te premice.",
    r"\(o = 2\sqrt{5} + 2\sqrt{17}\), \(S = 6\)",
    [
        ("@slika", mreza((-3, 3), (-5, 4), _p1n2, sirina=220)),
        ("oglišča (0, −4), (1, 0), (0, 2), (−1, 0)", "Lik je deltoid, simetričen glede na os y."),
        ("a = " + K("1 + 16") + " = " + K("17") + ",  b = " + K("1 + 4") + " = " + K("5"), ""),
        ("!o = 2" + K("5") + " + 2" + K("17"), ""),
        ("!S = " + U("e · f", "2") + " = " + U("6 · 2", "2") + " = 6", "Diagonali sta dolgi 6 in 2."),
    ],
    snov=FUN + "linearna_razlaga.html",
)

p1n3 = naloga(
    "3", "algebrski_izrazi_enacbe_neenacbe", 6,
    r"Poenostavite izraz \(\dfrac{2}{a^2 - 9} - \dfrac{1}{a^2 + 3a}\); \(a \ne -3\), \(a \ne 3\), \(a \ne 0\).",
    r"\(\dfrac{1}{a(a - 3)}\)",
    [
        (U("2", "(a − 3)(a + 3)") + " − " + U("1", "a(a + 3)"), "Razstavimo imenovalca."),
        ("= " + U("2a − (a − 3)", "a(a − 3)(a + 3)") + " = " + U("a + 3", "a(a − 3)(a + 3)"), ""),
        ("!= " + U("1", "a(a − 3)"), ""),
    ],
)

p1n4 = naloga(
    "4", "funkcije", 7,
    r"Dana je funkcija \(f(x) = \dfrac{5}{x^2 - 4}\). Zapišite njeno definicijsko območje \(D_f\). Izračunajte \(f(-3)\) in \(f\left(\frac{3}{2}\right)\). Za kateri vrednosti spremenljivke \(x\) ima funkcija vrednost 5? Vsi rezultati naj bodo točni.",
    r"\(D_f = \mathbb{R} \setminus \{-2, 2\}\), \(f(-3) = 1\), \(f\left(\frac{3}{2}\right) = -\frac{20}{7}\), \(x = \pm\sqrt{5}\)",
    [
        ("!D<sub>f</sub> = ℝ \\ {−2, 2}", ""),
        ("!f(−3) = " + U("5", "9 − 4") + " = 1", ""),
        ("!f(" + U("3", "2") + ") = " + U("5", U("9", "4") + " − 4") + " = " + U("5", "−7/4") + " = −" + U("20", "7"), ""),
        (U("5", "x<sup>2</sup> − 4") + " = 5  ⇒  x<sup>2</sup> − 4 = 1", ""),
        ("!x = ±" + K("5"), ""),
    ],
    snov=FUN + "racionalna_razlaga.html",
)

p1n5 = naloga(
    "5", "diferencialni_racun", 7,
    r"Izračunajte odvode funkcij:"
    r"<br>5.1. \(f_1(x) = 2x^3 - 3x + 4\) (1)"
    r"<br>5.2. \(f_2(x) = \sqrt[3]{x}\) (1)"
    r"<br>5.3. \(f_3(x) = \dfrac{x^2}{x + 1}\); \(x \ne -1\) (2)"
    r"<br>5.4. \(f_4(x) = \ln(2x + 1)\); \(x > -\dfrac{1}{2}\) (1)"
    r"<br>5.5. \(f_5(x) = (x - 1)\mathrm{e}^x\) (2)",
    r"\(6x^2 - 3\); \(\dfrac{1}{3\sqrt[3]{x^2}}\); \(\dfrac{x^2 + 2x}{(x + 1)^2}\); \(\dfrac{2}{2x + 1}\); \(x\mathrm{e}^x\)",
    [
        ("!f<sub>1</sub>′(x) = 6x<sup>2</sup> − 3", ""),
        ("!f<sub>2</sub>′(x) = " + U("1", "3") + "x<sup>−2/3</sup> = " + U("1", "3" + K("x<sup>2</sup>", 3)), "f₂(x) = x^(1/3)."),
        ("!f<sub>3</sub>′(x) = " + U("2x(x + 1) − x<sup>2</sup>", "(x + 1)<sup>2</sup>") + " = " + U("x<sup>2</sup> + 2x", "(x + 1)<sup>2</sup>"), "Odvod kvocienta."),
        ("!f<sub>4</sub>′(x) = " + U("2", "2x + 1"), "Odvod sestavljene funkcije."),
        ("!f<sub>5</sub>′(x) = e<sup>x</sup> + (x − 1)e<sup>x</sup> = xe<sup>x</sup>", "Odvod produkta."),
    ],
)

p1n6 = naloga(
    "6", "geometrijski_liki_telesa", 5,
    r"Dan je enakokrak trapez \(ABCD\) z osnovnicama \(|AB| = 15\) in \(|CD| = 9\), kraka merita 5. Nosilki krakov se sekata v točki \(E\), nastane enakokrak trikotnik \(ABE\). Izračunajte dolžino daljice \(|BE|\). Skica je obvezna.",
    r"\(|BE| = \dfrac{25}{2}\)",
    [
        ("@slika", poligon([(15, 140), (195, 140), (105, 20)], [(3, 152, "A"), (198, 152, "B"), (110, 16, "E"), (40, 92, "D"), (162, 92, "C"), (96, 154, "15"), (100, 88, "9"), (178, 118, "5")], sirina=220, visina=160, crtkano=[(51, 92, 159, 92)])),
        ("△DCE ∼ △ABE", "CD ∥ AB, zato sta trikotnika podobna."),
        (U("|CE|", "|BE|") + " = " + U("9", "15") + " = " + U("3", "5"), ""),
        ("|BE| = |BC| + |CE| = 5 + " + U("3", "5") + "|BE|  ⇒  " + U("2", "5") + "|BE| = 5", ""),
        ("!|BE| = " + U("25", "2"), ""),
    ],
)


def _p1n7(X, Y):
    return (parametricna(X, Y, lambda t: 4 + 4 * math.cos(t), lambda t: 2 * math.sin(t), 0, 2 * math.pi)
            + tocka(X, Y, 0, 0, "A", -14, 14) + tocka(X, Y, 8, 0, "B", 5, 14) + tocka(X, Y, 4, -2, "C", 5, 14) + tocka(X, Y, 4, 2, "D", 5, -5))


p1n7 = naloga(
    "7", "stoznice", 7,
    r"Elipsa na sliki ima temena v točkah \(A(0, 0)\), \(B(8, 0)\), \(C(4, -2)\) in \(D(4, 2)\). Napišite enačbo te elipse in izračunajte razdaljo med njenima goriščema \(F_1\) in \(F_2\)."
    + mreza((-1.5, 9.5), (-3, 3), _p1n7, sirina=280),
    r"\(\dfrac{(x - 4)^2}{16} + \dfrac{y^2}{4} = 1\), \(|F_1F_2| = 4\sqrt{3}\)",
    [
        ("S(4, 0),  a = 4,  b = 2", "Središče je razpolovišče med temenoma A in B."),
        ("!" + U("(x − 4)<sup>2</sup>", "16") + " + " + U("y<sup>2</sup>", "4") + " = 1", ""),
        ("e = " + K("a<sup>2</sup> − b<sup>2</sup>") + " = " + K("12") + " = 2" + K("3"), ""),
        ("!|F<sub>1</sub>F<sub>2</sub>| = 2e = 4" + K("3"), ""),
    ],
)

p1n8 = naloga(
    "8", "funkcije", 8,
    r"Rešite enačbo: \(2\cos^2 x - 3\sin x - 3 = 0\).",
    r"\(x = -\dfrac{\pi}{2} + 2k\pi\), \(x = -\dfrac{\pi}{6} + 2k\pi\), \(x = \dfrac{7\pi}{6} + 2k\pi\), \(k \in \mathbb{Z}\)",
    [
        ("2(1 − sin<sup>2</sup> x) − 3 sin x − 3 = 0", "cos² x = 1 − sin² x."),
        ("2 sin<sup>2</sup> x + 3 sin x + 1 = 0  ⇒  (2 sin x + 1)(sin x + 1) = 0", ""),
        ("!sin x = −1:  x = −" + U("π", "2") + " + 2kπ", ""),
        ("!sin x = −" + U("1", "2") + ":  x = −" + U("π", "6") + " + 2kπ,  x = " + U("7π", "6") + " + 2kπ,  k ∈ ℤ", ""),
    ],
    snov=FUN + "kotne_razlaga.html",
)

p1n9 = naloga(
    "9", "stevilske_mnozice", 6,
    r"Poiščite kompleksno število oblike \(z = a + b\mathrm{i}\), \(a, b \in \mathbb{R}\), za katero velja \(4z + 2\mathrm{i}\overline{z} = 21 + 12\mathrm{i}\).",
    r"\(z = 5 + \dfrac{1}{2}\mathrm{i}\)",
    [
        ("4(a + bi) + 2i(a − bi) = (4a + 2b) + (2a + 4b)i", ""),
        ("4a + 2b = 21,  2a + 4b = 12", "Izenačimo realni in imaginarni komponenti."),
        ("a = 5,  b = " + U("1", "2"), ""),
        ("!z = 5 + " + U("1", "2") + "i", ""),
    ],
)

p1n10 = naloga(
    "10", "verjetnostni_racun", 6,
    r"Iz črk besede TRIGLAV sestavljamo nove besede. Vsakič uporabimo vse črke in vsako le enkrat."
    r"<br>10.1. Koliko različnih besed lahko sestavimo? (2)"
    r"<br>10.2. Koliko je takih besed, v katerih vsi soglasniki stojijo skupaj? (2)"
    r"<br>10.3. Kolikšna je verjetnost dogodka \(A\), da se naključno sestavljena beseda začne s črko T in konča s črko V? (2)",
    r"10.1. 5040 &nbsp; 10.2. 720 &nbsp; 10.3. \(\dfrac{1}{42}\)",
    [
        ("!10.1.  7! = 5040", "Beseda ima 7 različnih črk."),
        ("!10.2.  3! · 5! = 720", "Pet soglasnikov (T, R, G, L, V) obravnavamo kot en blok, ki ga premešamo s samoglasnikoma I in A; znotraj bloka jih razporedimo na 5! načinov."),
        ("!10.3.  P(A) = " + U("5!", "7!") + " = " + U("1", "42"), "Prva in zadnja črka sta določeni, ostalih 5 razporedimo poljubno."),
    ],
)

p1n11 = naloga(
    "11", "vektorji_ravnina_prostor", 7,
    r"Dani sta točki \(A(1, -1, 3)\) in \(B(-3, -2, 10)\) ter vektor \(\vec{b} = (2, -4, 4)\)."
    r"<br>11.1. Zapišite vektor \(\vec{a} = \overrightarrow{AB}\) s komponentami (koordinatami). (2)"
    r"<br>11.2. Izračunajte skalarni produkt vektorjev \(\vec{a}\) in \(\vec{b}\). (2)"
    r"<br>11.3. Izračunajte dolžino vektorja \(\vec{b}\). (1)"
    r"<br>11.4. Na kotno minuto natančno izračunajte kot, ki ga oklepata vektorja \(\vec{a}\) in \(\vec{b}\). (2)",
    r"11.1. \((-4, -1, 7)\) &nbsp; 11.2. 24 &nbsp; 11.3. 6 &nbsp; 11.4. \(\varphi \approx 60^\circ 30'\)",
    [
        ("!a = (−3 − 1, −2 + 1, 10 − 3) = (−4, −1, 7)", ""),
        ("!a · b = −8 + 4 + 28 = 24", ""),
        ("!|b| = " + K("4 + 16 + 16") + " = 6", ""),
        ("|a| = " + K("16 + 1 + 49") + " = " + K("66"), ""),
        ("cos φ = " + U("24", "6" + K("66")) + " = " + U("4", K("66")) + " ≈ 0,4924", ""),
        ("!φ ≈ 60°30′", ""),
    ],
)

p1n12 = naloga(
    "12", "integralski_racun", 8,
    r"Izračunajte pozitivno realno število \(a\) tako, da bo ploščina lika med parabolo \(y = x^2 + a\) in abscisno osjo na intervalu \([1, 2]\) enaka \(\dfrac{20}{3}\).",
    r"\(a = \dfrac{13}{3}\)",
    [
        ("S = " + INT("2", "1") + "(x<sup>2</sup> + a) dx = [" + U("x<sup>3</sup>", "3") + " + ax]<sub>1</sub><sup>2</sup>", "Za a > 0 je parabola nad abscisno osjo."),
        ("= " + U("7", "3") + " + a = " + U("20", "3"), ""),
        ("!a = " + U("13", "3"), ""),
    ],
)

POLA1 = [p1n1, p1n2, p1n3, p1n4, p1n5, p1n6, p1n7, p1n8, p1n9, p1n10, p1n11, p1n12]


# =================================================================== IZPITNA POLA 2 (višja raven)
def _vr1(X, Y):
    return (krivulja(X, Y, lambda x: 2 * x / (x * x + 1), -6, 6) + krivulja(X, Y, lambda x: x / 5, -6, 6, RDECA)
            + tocka(X, Y, 1, 1, "T₁(1, 1)", 4, -6) + tocka(X, Y, -1, -1, "T₂(−1, −1)", -30, 16) + tocka(X, Y, 3, 0.6, "P₂", 2, -8) + tocka(X, Y, -3, -0.6, "P₃", -8, 16))


vr2n1 = naloga(
    "1", ["funkcije", "diferencialni_racun"], 14,
    r"Naloga 1 je obvezna. Nalogo rešujte brez uporabe računala. Dana je funkcija \(f(x) = \dfrac{2x}{x^2 + 1}\)."
    r"<br>1.1. Zapišite ničlo, enačbo asimptote, stacionarne točke in narišite graf funkcije \(f\). Zapišite še definicijsko območje in zalogo vrednosti te funkcije. (5 točk)"
    r"<br>1.2. Zapišite vsa presečišča grafa funkcije \(f\) s premico, ki je dana z enačbo \(y = \dfrac{x}{5}\). Izračunajte tangens kota med to premico in grafom funkcije \(f\) v presečišču z največjo absciso. (5 točk)"
    r"<br>1.3. Za katera realna števila \(k\) ima premica z enačbo \(y = kx\) z grafom funkcije \(f\) tri presečišča? Odgovor utemeljite. (4 točke)",
    r"1.1. ničla 0, asimptota \(y = 0\), \(T_1(1, 1)\), \(T_2(-1, -1)\), \(D_f = \mathbb{R}\), \(Z_f = [-1, 1]\) &nbsp; 1.2. \((0, 0)\), \(\left(3, \frac{3}{5}\right)\), \(\left(-3, -\frac{3}{5}\right)\), \(\tan\varphi = \frac{45}{121}\) &nbsp; 1.3. \(0 < k < 2\)",
    [
        "## 1.1",
        ("!ničla x = 0,  asimptota y = 0", "Stopnja števca je manjša od stopnje imenovalca."),
        ("f′(x) = " + U("2(x<sup>2</sup> + 1) − 2x · 2x", "(x<sup>2</sup> + 1)<sup>2</sup>") + " = " + U("2(1 − x<sup>2</sup>)", "(x<sup>2</sup> + 1)<sup>2</sup>"), ""),
        ("!T<sub>1</sub>(1, 1) (maksimum),  T<sub>2</sub>(−1, −1) (minimum)", "f′(x) = 0 pri x = ±1."),
        ("!D<sub>f</sub> = ℝ,  Z<sub>f</sub> = [−1, 1]", "Imenovalec je vedno pozitiven."),
        ("@slika", mreza((-6, 6), (-2, 2), _vr1, sirina=440)),
        "## 1.2",
        (U("2x", "x<sup>2</sup> + 1") + " = " + U("x", "5") + "  ⇒  x(9 − x<sup>2</sup>) = 0", ""),
        ("!P<sub>1</sub>(0, 0),  P<sub>2</sub>(3, " + U("3", "5") + "),  P<sub>3</sub>(−3, −" + U("3", "5") + ")", ""),
        ("k<sub>1</sub> = " + U("1", "5") + ",  k<sub>2</sub> = f′(3) = " + U("2 · (−8)", "100") + " = −" + U("4", "25"), ""),
        ("tan φ = |" + U("−4/25 − 1/5", "1 − 4/125") + "| = " + U("9/25", "121/125"), ""),
        ("!tan φ = " + U("45", "121"), ""),
        "## 1.3",
        (U("2x", "x<sup>2</sup> + 1") + " = kx  ⇒  x = 0  ali  k(x<sup>2</sup> + 1) = 2", ""),
        ("x<sup>2</sup> = " + U("2 − k", "k") + " > 0", "Za tri presečišča potrebujemo še dve različni neničelni rešitvi."),
        ("!0 < k < 2", "Premica mora biti položnejša od tangente v izhodišču, ki ima smerni koeficient f′(0) = 2."),
    ],
    snov=FUN + "racionalna_razlaga.html",
)

vr2n2 = naloga(
    "2", "zaporedja_vrste", 14,
    r"Naloga 2 je obvezna. Rešite te naloge iz aritmetičnih zaporedij:"
    r"<br>2.1. Za katera realna števila \(x\) je zaporedje \(x - 5\), \(\dfrac{1}{2}(x - 1)\), \(x^2 - 5\) aritmetično? (3 točke)"
    r"<br>2.2. Kolikšna je vsota vseh naravnih števil med 1000 in 10000, deljivih s 17? (4 točke)"
    r"<br>2.3. Dolžine stranic trikotnika oblikujejo aritmetično zaporedje, srednja meri \(7{,}5\ \mathrm{cm}\). Ploščina trikotnika je enaka \(\dfrac{15\sqrt{33}}{4}\ \mathrm{cm^2}\). Natančno izračunajte dolžini najkrajše in najdaljše stranice trikotnika. (4 točke)"
    r"<br>2.4. Zapišite prvi člen \(a_1\), razliko \(d\) in splošni člen \(a_n\) aritmetičnega zaporedja, ki ima vsoto prvih \(n\) členov enako \(S_n = 2n^2 + 3n\). (3 točke)",
    r"2.1. \(x = \pm 3\) &nbsp; 2.2. 2914735 &nbsp; 2.3. \(5{,}75\ \mathrm{cm}\) in \(9{,}25\ \mathrm{cm}\) &nbsp; 2.4. \(a_1 = 5\), \(d = 4\), \(a_n = 4n + 1\)",
    [
        "## 2.1",
        ("2 · " + U("1", "2") + "(x − 1) = (x − 5) + (x<sup>2</sup> − 5)", "Srednji člen je aritmetična sredina sosednjih."),
        ("x − 1 = x<sup>2</sup> + x − 10  ⇒  x<sup>2</sup> = 9", ""),
        ("!x = 3  ali  x = −3", ""),
        "## 2.2",
        ("a<sub>1</sub> = 17 · 59 = 1003,  a<sub>n</sub> = 17 · 588 = 9996,  d = 17", ""),
        ("n = 588 − 59 + 1 = 530", ""),
        ("S = " + U("530", "2") + " · (1003 + 9996) = 265 · 10999", ""),
        ("!S = 2914735", ""),
        "## 2.3",
        ("a = 7,5 − d,  b = 7,5,  c = 7,5 + d,  s = 11,25", ""),
        ("S<sup>2</sup> = 11,25 · 3,75 · (3,75 − d)(3,75 + d) = " + U("225 · 33", "16"), "Heronov obrazec."),
        ("14,0625 − d<sup>2</sup> = 11  ⇒  d<sup>2</sup> = 3,0625  ⇒  d = 1,75", ""),
        ("!a = 5,75 cm,  c = 9,25 cm", ""),
        "## 2.4",
        ("!a<sub>1</sub> = S<sub>1</sub> = 5", ""),
        ("a<sub>2</sub> = S<sub>2</sub> − S<sub>1</sub> = 14 − 5 = 9", ""),
        ("!d = 4,  a<sub>n</sub> = 5 + 4(n − 1) = 4n + 1", ""),
    ],
)

vr2n3 = naloga(
    "3", "verjetnostni_racun", 12,
    r"Naloga 3 je izbirna (izberete nalogo 3 ali 4). V vrečki je shranjenih devet listkov, na katerih so zapisana naravna števila od 1 do 9 (na vsakem listku drugo število). Andrej naključno izvleče iz vrečke dva listka hkrati. Naj bodo \(A\), \(B\) in \(C\) ti dogodki:"
    r"<br>\(A\) – Na obeh listkih, ki ju je izvlekel Andrej, sta zapisani lihi števili."
    r"<br>\(B\) – Vsota števil na listkih, ki ju je izvlekel Andrej, je liho število."
    r"<br>\(C\) – Zmnožek števil na listkih, ki ju je izvlekel Andrej, je število, deljivo z 10."
    r"<br>3.1. Izračunajte verjetnosti dogodkov \(A\), \(B\) in \(C\). (7 točk)"
    r"<br>3.2. Izračunajte pogojno verjetnost \(P(C / B)\). (2 točki)"
    r"<br>3.3. Andrej naključno izvleče iz vrečke dva listka hkrati in ju vrne v vrečko. Ta poskus ponovi trikrat. Izračunajte verjetnost dogodka \(D\), da je Andrej listek s številom 1 izvlekel natanko dvakrat. (3 točke)",
    r"3.1. \(P(A) = \frac{5}{18}\), \(P(B) = \frac{5}{9}\), \(P(C) = \frac{1}{9}\) &nbsp; 3.2. \(\frac{1}{5}\) &nbsp; 3.3. \(\frac{28}{243} \approx 0{,}1152\)",
    [
        "## 3.1",
        ("n = " + BINOM("9", "2") + " = 36", "Lihih števil je 5, sodih 4."),
        ("!P(A) = " + U(BINOM("5", "2"), "36") + " = " + U("10", "36") + " = " + U("5", "18"), ""),
        ("!P(B) = " + U("5 · 4", "36") + " = " + U("5", "9"), "Vsota je liha, ko je eno število liho in drugo sodo."),
        ("!P(C) = " + U("4", "36") + " = " + U("1", "9"), "Potrebni sta število 5 in eno od sodih števil 2, 4, 6, 8."),
        "## 3.2",
        ("C ⊂ B  ⇒  P(B ∩ C) = P(C)", "Pri dogodku C je eno število 5, drugo sodo, zato je vsota liha."),
        ("!P(C / B) = " + U("P(C)", "P(B)") + " = " + U("4", "20") + " = " + U("1", "5"), ""),
        "## 3.3",
        ("p = " + U("8", "36") + " = " + U("2", "9"), "V enem poskusu izvleče listek 1 v 8 od 36 izidov."),
        ("P(D) = " + BINOM("3", "2") + "(" + U("2", "9") + ")<sup>2</sup> · " + U("7", "9"), "Bernoullijeva formula."),
        ("!P(D) = " + U("28", "243") + " ≈ 0,1152", ""),
    ],
)

vr2n4 = naloga(
    "4", "geometrijski_liki_telesa", 12,
    r"Naloga 4 je izbirna (izberete nalogo 3 ali 4). Pravilna štiristrana piramida ima rob osnovne ploskve dolžine 2. Sosednja stranska robova piramide oklepata kot \(2\varphi\) \((0 < \varphi < 45^\circ)\)."
    r"<br>4.1. Izrazite površino piramide s kotom \(\varphi\). (3 točke)"
    r"<br>4.2. Izračunajte kot \(\varphi\), pri katerem je prostornina piramide \(V = \dfrac{4}{3}\). (3 točke)"
    r"<br>4.3. Pokažite, da je prostornina piramide \(V = \dfrac{4\sqrt{\cos 2\varphi}}{3\sin\varphi}\). (4 točke)"
    r"<br>4.4. Naj bo \(\varphi = 30^\circ\). Pokažite, da sta pri tem kotu nasprotna stranska robova piramide pravokotna. (2 točki)",
    r"4.1. \(P = 4 + 4\cot\varphi\) &nbsp; 4.2. \(\varphi \approx 35{,}26^\circ\) &nbsp; 4.3. dokaz &nbsp; 4.4. kot med nasprotnima robovoma je \(90^\circ\)",
    [
        "## 4.1",
        ("v<sub>1</sub> = " + U("1", "tan φ") + " = cot φ", "Stranska ploskev je enakokrak trikotnik z osnovnico 2 in kotom 2φ ob vrhu; višina ga razpolovi."),
        ("!P = a<sup>2</sup> + 4 · " + U("a v<sub>1</sub>", "2") + " = 4 + 4 cot φ", ""),
        "## 4.3",
        ("v = " + K("v<sub>1</sub><sup>2</sup> − 1") + " = " + K("cot<sup>2</sup> φ − 1") + " = " + U(K("cos<sup>2</sup> φ − sin<sup>2</sup> φ"), "sin φ") + " = " + U(K("cos 2φ"), "sin φ"), "Višina piramide, stranska višina in polovica roba osnovne ploskve tvorijo pravokotni trikotnik."),
        ("!V = " + U("1", "3") + " · 4 · v = " + U("4" + K("cos 2φ"), "3 sin φ"), ""),
        "## 4.2",
        ("V = " + U("4", "3") + "  ⇒  v = 1  ⇒  cot<sup>2</sup> φ = 2", ""),
        ("tan φ = " + U("1", K("2")), ""),
        ("!φ ≈ 35,26°", ""),
        "## 4.4",
        ("v = " + U(K("cos 60°"), "sin 30°") + " = " + K("2") + ",  " + U("d", "2") + " = " + K("2"), "Polovica diagonale osnovne ploskve je √2."),
        ("tan " + U("ψ", "2") + " = " + U("d/2", "v") + " = 1  ⇒  " + U("ψ", "2") + " = 45°", "ψ je kot med nasprotnima stranskima robovoma."),
        ("!ψ = 90°", "Nasprotna stranska robova sta pravokotna."),
    ],
)

POLE = [
    ("osnovna", 1, POLA1),
    ("visja", 1, POLA1),
    ("visja", 2, [vr2n1, vr2n2, vr2n3, vr2n4]),
]
