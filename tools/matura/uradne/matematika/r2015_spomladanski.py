# Spomladanski rok 2015, prave pole RIC: M151-401-1-1 (osnovna), M151-402-1-1 in M151-402-1-2 (višja)
# Stara oblika mature: obe ravni imata enako izpitno polo 1 (12 nalog, 80 točk), višja raven še polo 2 (4 naloge, 40 točk).
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M151-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, MEJA, LIM, BINOM, SISTEM, naloga, tabela, mreza, krivulja, tocka, svg, MODRA, RDECA
from slike import krivulja_omejena, crta, poligon, trig_graf

LETO, ROK = 2015, "spomladanski"
RIC = {
}
FUN = "/views/matematika/snov/funkcije/"

# =================================================================== IZPITNA POLA 1 (obe ravni)
p1n1 = naloga(
    "1", "stevilske_mnozice", 6,
    r"Primerjajte števili \(a\) in \(b\) ter v srednji stolpec vstavite simbole \(>\), \(<\) ali \(=\) (glejte prva dva rešena primera)."
    + tabela(["število \\(a\\)", "", "število \\(b\\)"], [["−1", "&gt;", r"\(-\dfrac{5}{2}\)"], ["−1", "&lt;", r"\(\dfrac{3}{2}\)"],
                                                         [r"\(-\dfrac{7}{2}\)", "", r"\(-\dfrac{5}{2}\)"], [r"\(-\dfrac{2}{3}\)", "", r"\(-\dfrac{5}{2}\)"],
                                                         [r"\(-2\sqrt{3}\)", "", r"\(-3\sqrt{2}\)"], [r"\(\pi\)", "", "3,14"], [r"\(e\)", "", "2,7"],
                                                         [r"\(2015^{2015}\)", "", r"\(2015!\)"]]),
    r"\(<\), \(>\), \(>\), \(>\), \(>\), \(>\)",
    [
        ("!−" + U("7", "2") + " < −" + U("5", "2"), ""),
        ("!−" + U("2", "3") + " > −" + U("5", "2"), ""),
        ("!−2" + K("3") + " > −3" + K("2"), "2√3 = √12 < √18 = 3√2; pri negativnih številih se neenakost obrne."),
        ("!π > 3,14", "π = 3,14159…"),
        ("!e > 2,7", "e = 2,718…"),
        ("!2015<sup>2015</sup> > 2015!", "Prvo število je produkt 2015 faktorjev 2015, drugo produkt faktorjev 1, 2, …, 2015."),
    ],
)

p1n2 = naloga(
    "2", "vektorji_ravnina_prostor", 8,
    r"Dani so vektorji \(\vec{a} = (4, -3, 1)\), \(\vec{b} = (-2, 5, 3)\) in \(\vec{c} = (x, 2, 4)\)."
    r"<br>2.1. Izračunajte \(2\vec{a} + \vec{b}\). (2)"
    r"<br>2.2. Izračunajte \(\vec{a} \cdot \vec{b}\). (2)"
    r"<br>2.3. Izračunajte dolžino vektorja \(\vec{b}\). (2)"
    r"<br>2.4. Določite \(x\) tako, da bosta vektorja \(\vec{a}\) in \(\vec{c}\) pravokotna. (2)",
    r"2.1. \((6, -1, 5)\) &nbsp; 2.2. \(-20\) &nbsp; 2.3. \(\sqrt{38}\) &nbsp; 2.4. \(x = \frac{1}{2}\)",
    [
        ("!2a⃗ + b⃗ = (8, −6, 2) + (−2, 5, 3) = (6, −1, 5)", ""),
        ("!a⃗ · b⃗ = −8 − 15 + 3 = −20", ""),
        ("!|b⃗| = " + K("4 + 25 + 9") + " = " + K("38"), ""),
        ("a⃗ · c⃗ = 4x − 6 + 4 = 0", "Pravokotna vektorja imata skalarni produkt 0."),
        ("!x = " + U("1", "2"), ""),
    ],
)

p1n3 = naloga(
    "3", ["funkcije", "diferencialni_racun", "integralski_racun"], 8,
    r"Dana je funkcija \(f\) s predpisom \(f(x) = 2\sin x - 1\)."
    r"<br>3.1. V dani koordinatni sistem narišite graf funkcije \(f\). (3)"
    r"<br>3.2. Izračunajte odvod \(f'(x)\). (2)"
    r"<br>3.3. Izračunajte nedoločeni integral \(\displaystyle\int f(x)\,dx\). (3)",
    r"3.2. \(f'(x) = 2\cos x\) &nbsp; 3.3. \(-2\cos x - x + C\)",
    [
        "## 3.1",
        (None, "Graf funkcije sin x raztegnemo v smeri osi y za faktor 2 in premaknemo za 1 navzdol. Ničle: x = π/6 + 2kπ in 5π/6 + 2kπ; maksimum 1 pri π/2, minimum −3 pri −π/2."),
        ("@slika", trig_graf([(lambda x: 2 * math.sin(x) - 1, MODRA)], (-4, 5), (-3.5, 1.5), sirina=440, visina=190)),
        "## 3.2",
        ("!f′(x) = 2 cos x", ""),
        "## 3.3",
        ("!∫ (2 sin x − 1) dx = −2 cos x − x + C", ""),
    ],
    snov=FUN + "kotne_razlaga.html",
)

p1n4 = naloga(
    "4", "stevilske_mnozice", 8,
    r"Dano je kompleksno število \(z = \sqrt{5} - 2\mathrm{i}\). Izračunajte:"
    r"<br>4.1. \(z \cdot \overline{z}\) (2)<br>4.2. \(|z|\) (1)<br>4.3. \(z^2 + \mathrm{i}^{19}\) (3)<br>4.4. \(z^{-1}\) (2)",
    r"4.1. 9 &nbsp; 4.2. 3 &nbsp; 4.3. \(1 - (4\sqrt{5} + 1)\mathrm{i}\) &nbsp; 4.4. \(\dfrac{\sqrt{5} + 2\mathrm{i}}{9}\)",
    [
        ("!z · z̄ = (" + K("5") + " − 2i)(" + K("5") + " + 2i) = 5 + 4 = 9", ""),
        ("!|z| = " + K("9") + " = 3", ""),
        ("z<sup>2</sup> = 5 − 4" + K("5") + "i − 4 = 1 − 4" + K("5") + "i,  i<sup>19</sup> = i<sup>16</sup> · i<sup>3</sup> = −i", ""),
        ("!z<sup>2</sup> + i<sup>19</sup> = 1 − (4" + K("5") + " + 1)i", ""),
        ("!z<sup>−1</sup> = " + U("z̄", "z z̄") + " = " + U(K("5") + " + 2i", "9"), ""),
    ],
)

p1n5 = naloga(
    "5", "geometrijski_liki_telesa", 5,
    r"Janez je dobil nalogo, da izračuna širino jezera med točkama \(A\) in \(B\). Izmeril je \(|AC| = 255\) m, \(|BC| = 232\) m in kot \(\alpha = \angle ACB = 56^\circ\) (kot pri oglišču \(C\)). Kolikšna je razdalja med točkama \(A\) in \(B\)? Rezultat zaokrožite na meter natančno."
    + poligon([(30, 150), (230, 150), (140, 20)], [(18, 164, "A"), (236, 160, "C"), (140, 14, "B"), (205, 140, "α")], sirina=260, visina=175),
    r"\(|AB| \approx 230\) m",
    [
        ("|AB|<sup>2</sup> = 255<sup>2</sup> + 232<sup>2</sup> − 2 · 255 · 232 · cos 56°", "Kosinusni izrek: poznamo dve stranici in kot med njima."),
        ("|AB| ≈ 229,5 m", ""),
        ("!|AB| ≈ 230 m", ""),
    ],
)

p1n6 = naloga(
    "6", ["algebrski_izrazi_enacbe_neenacbe", "funkcije"], 6,
    r"Pri katerih vrednostih realnega števila \(x\) leži graf funkcije \(f\), ki je dana s predpisom \(f(x) = 2x^2 + 4x - 2\), pod premico z enačbo \(y = -x + 1\)?",
    r"\(x \in \left(-3, \dfrac{1}{2}\right)\)",
    [
        ("2x<sup>2</sup> + 4x − 2 < −x + 1  ⇒  2x<sup>2</sup> + 5x − 3 < 0", ""),
        ("(2x − 1)(x + 3) < 0  ⇒  x<sub>1</sub> = −3,  x<sub>2</sub> = " + U("1", "2"), ""),
        ("!x ∈ (−3, " + U("1", "2") + ")", "Parabola je odprta navzgor, negativna je med ničlama."),
    ],
    snov=FUN + "kvadratna_razlaga.html",
)

p1n7 = naloga(
    "7", "funkcije", 7,
    r"Eksponentna funkcija \(f\) ima predpis \(f(x) = 3^x - \dfrac{2}{3}\)."
    r"<br>7.1. Natančno izračunajte neznani koordinati točk \(A(-3, y)\) in \(B\left(x, \dfrac{25}{3}\right)\) na grafu funkcije \(f\). (5)"
    r"<br>7.2. Graf funkcije \(f\) ima vodoravno asimptoto. Zapišite njeno enačbo. Ali je funkcija \(f\) naraščajoča ali padajoča? Odgovor utemeljite. (2)",
    r"7.1. \(A\left(-3, -\frac{17}{27}\right)\), \(B\left(2, \frac{25}{3}\right)\) &nbsp; 7.2. \(y = -\frac{2}{3}\), naraščajoča",
    [
        "## 7.1",
        ("!y = 3<sup>−3</sup> − " + U("2", "3") + " = " + U("1", "27") + " − " + U("18", "27") + " = −" + U("17", "27"), ""),
        (U("25", "3") + " = 3<sup>x</sup> − " + U("2", "3") + "  ⇒  3<sup>x</sup> = 9", ""),
        ("!x = 2", ""),
        "## 7.2",
        ("!y = −" + U("2", "3"), ""),
        ("!f je naraščajoča", "Osnova 3 je večja od 1."),
    ],
    snov=FUN + "eksponentna_razlaga.html",
)

p1n8 = naloga(
    "8", "zaporedja_vrste", 7,
    r"V geometrijskem zaporedju s količnikom 2 je vsota prvih dvanajstih členov enaka 28665. Zapišite splošni člen tega zaporedja. Koliko začetnih členov zaporedja je manjših od 3829? Zapišite odgovor.",
    r"\(a_n = 7 \cdot 2^{n-1}\); prvih 10 členov je manjših od 3829.",
    [
        ("28665 = a<sub>1</sub> · " + U("2<sup>12</sup> − 1", "2 − 1") + " = 4095a<sub>1</sub>  ⇒  a<sub>1</sub> = 7", ""),
        ("!a<sub>n</sub> = 7 · 2<sup>n−1</sup>", ""),
        ("7 · 2<sup>n−1</sup> < 3829  ⇒  2<sup>n−1</sup> < 547  ⇒  n < 10,095", "2⁹ = 512 < 547 < 1024 = 2¹⁰"),
        ("!Prvih 10 členov je manjših od 3829.", ""),
    ],
)

p1n9 = naloga(
    "9", "verjetnostni_racun", 5,
    r"V razredu z 28 dijaki je 20 deklet in 8 fantov."
    r"<br>9.1. V ponedeljek bo profesor naključno izbral enega od njih in ocenil njegovo znanje. Izračunajte verjetnost, da bo izbrani dijak fant. (2)"
    r"<br>9.2. V sredo bosta naključno izbrana dva. Izračunajte verjetnost, da bosta to dve dekleti. (3)",
    r"9.1. \(\dfrac{2}{7}\) &nbsp; 9.2. \(\dfrac{95}{189} \approx 0{,}503\)",
    [
        ("!P(A) = " + U("8", "28") + " = " + U("2", "7"), ""),
        ("!P(B) = " + U(BINOM(20, 2), BINOM(28, 2)) + " = " + U("190", "378") + " = " + U("95", "189") + " ≈ 0,503", ""),
    ],
)


def _p1n10(X, Y):
    n = 40
    pod = " ".join(f"{X(1 + i / n):.1f},{Y(4 - (1 + i / n) ** 2):.1f}" for i in range(n + 1))
    return (f'<polygon points="{pod} {X(2.5):.1f},{Y(0):.1f}" fill="{MODRA}" fill-opacity="0.25"/>'
            + krivulja(X, Y, lambda x: 4 - x * x, -2.5, 2.5) + crta(X, Y, -0.3, 5.6, 3, -1, RDECA) + tocka(X, Y, 1, 3, "A(1, 3)", 6, -4))


p1n10 = naloga(
    "10", ["diferencialni_racun", "integralski_racun"], 8,
    r"Parabola ima enačbo \(y = -x^2 + 4\)."
    r"<br>10.1. V točki \(A(1, 3)\) položimo tangento na parabolo. Zapišite enačbo tangente. (3)"
    r"<br>10.2. Parabola, tangenta na parabolo v točki \(A\) in abscisna os omejujejo enostavni lik. Izračunajte njegovo ploščino. (5)",
    r"10.1. \(y = -2x + 5\) &nbsp; 10.2. \(S = \dfrac{7}{12}\)",
    [
        "## 10.1",
        ("y′ = −2x  ⇒  k = −2", ""),
        ("!y = −2x + 5", "3 = −2 · 1 + n ⇒ n = 5."),
        "## 10.2",
        ("@slika", mreza((-2.5, 3), (-1, 5.5), _p1n10, sirina=220)),
        ("S<sub>1</sub> = " + U("1", "2") + " · " + U("3", "2") + " · 3 = " + U("9", "4"), "Trikotnik pod tangento na [1, 5/2]: tangenta seka os x pri x = 5/2."),
        ("S<sub>2</sub> = " + INT("2", "1") + "(4 − x<sup>2</sup>) dx = (4x − " + U("x<sup>3</sup>", "3") + ")" + MEJA("2", "1") + " = " + U("5", "3"), "Del pod parabolo na [1, 2]."),
        ("!S = " + U("9", "4") + " − " + U("5", "3") + " = " + U("7", "12"), ""),
    ],
)

p1n11 = naloga(
    "11", ["algebrski_izrazi_enacbe_neenacbe", "stevilske_mnozice"], 6,
    r"Razmerje med številom odraslih in številom otrok na koncertu je bilo \(2 : 3\). Otrok je bilo 456. Vstopnica za odraslega je bila dvakrat dražja od vstopnice za otroka. Izkupiček od prodaje vstopnic je znašal 14896 evrov. Kolikšna je bila cena vstopnice za odraslega? Zapišite odgovor.",
    r"28 evrov",
    [
        ("x = " + U("2", "3") + " · 456 = 304", "Število odraslih."),
        ("304 · 2c + 456 · c = 14896  ⇒  1064c = 14896", "c je cena vstopnice za otroka."),
        ("c = 14", ""),
        ("!Vstopnica za odraslega je stala 28 evrov.", ""),
    ],
)

p1n12 = naloga(
    "12", "funkcije", 6,
    r"Izračunajte limite."
    r"<br>12.1. \(\displaystyle\lim_{x\to 7} \frac{x^2 - 49}{x^2 - 2x - 35}\) (2)"
    r"<br>12.2. \(\displaystyle\lim_{x\to 0} \frac{\sin 3x}{5x}\) (2)"
    r"<br>12.3. \(\displaystyle\lim_{x\to 2} \frac{\sqrt{x} - \sqrt{2}}{x - 2}\) (2)",
    r"12.1. \(\frac{7}{6}\) &nbsp; 12.2. \(\frac{3}{5}\) &nbsp; 12.3. \(\frac{\sqrt{2}}{4}\)",
    [
        ("!" + LIM("x→7") + U("(x − 7)(x + 7)", "(x − 7)(x + 5)") + " = " + U("14", "12") + " = " + U("7", "6"), ""),
        ("!" + LIM("x→0") + U("sin 3x", "3x") + " · " + U("3", "5") + " = " + U("3", "5"), "Uporabimo lim sin t / t = 1."),
        ("!" + LIM("x→2") + U(K("x") + " − " + K("2"), "(" + K("x") + " − " + K("2") + ")(" + K("x") + " + " + K("2") + ")") + " = " + U("1", "2" + K("2")) + " = " + U(K("2"), "4"), "x − 2 = (√x − √2)(√x + √2)"),
    ],
)

POLA1 = [p1n1, p1n2, p1n3, p1n4, p1n5, p1n6, p1n7, p1n8, p1n9, p1n10, p1n11, p1n12]

# =================================================================== IZPITNA POLA 2 (višja raven)
vr2n1 = naloga(
    "1", ["geometrijski_liki_telesa", "integralski_racun"], 13,
    r"Naloga 1 je obvezna. Rešite te naloge:"
    r"<br>1.1. Pravokotnik s stranicama \(a = 5\) in \(b = 3\) zavrtimo okrog stranice \(a\). Izračunajte površino in prostornino tako nastalega telesa. Rezultat naj bo točen. (3 točke)"
    r"<br>1.2. Trikotnik \(ABC\) s stranicami \(a = 13\), \(b = 20\) in \(c = 21\) zavrtimo okrog stranice \(c\). Izračunajte površino tako nastale vrtenine. Rezultat naj bo točen. (6 točk)"
    r"<br>1.3. Krivuljo z enačbo \(y = 4 - x^2\) zavrtimo na intervalu \([-2, 2]\) okrog abscisne osi. Izračunajte prostornino tako nastale vrtenine. Rezultat naj bo točen. (4 točke)",
    r"1.1. \(P = 48\pi\), \(V = 45\pi\) &nbsp; 1.2. \(P = 396\pi\) &nbsp; 1.3. \(V = \dfrac{512\pi}{15}\)",
    [
        "## 1.1",
        (None, "Nastane valj s polmerom r = 3 in višino v = 5."),
        ("!P = 2πr<sup>2</sup> + 2πrv = 18π + 30π = 48π", ""),
        ("!V = πr<sup>2</sup>v = 45π", ""),
        "## 1.2",
        (None, "Nastaneta dva stožca s skupno osnovno ploskvijo; polmer je višina v_c trikotnika, površino sestavljata le plašča."),
        ("s = 27,  S = " + K("27 · 14 · 7 · 6") + " = 126", "Heronov obrazec."),
        ("r = v<sub>c</sub> = " + U("2S", "c") + " = 12", ""),
        ("!P = πr(a + b) = 12π · 33 = 396π", ""),
        "## 1.3",
        ("V = π" + INT("2", "−2") + "(4 − x<sup>2</sup>)<sup>2</sup> dx = π(16x − " + U("8x<sup>3</sup>", "3") + " + " + U("x<sup>5</sup>", "5") + ")" + MEJA("2", "−2"), ""),
        ("!V = 2π(32 − " + U("64", "3") + " + " + U("32", "5") + ") = " + U("512π", "15"), ""),
    ],
)


def _vr2a(X, Y):
    return (krivulja_omejena(X, Y, lambda x: (x - 1) / (x + 1), -6, 6, -5, 5) + crta(X, Y, -1, -5, -1, 5, "currentColor", crtkano=True, debelina=1)
            + crta(X, Y, -6, 1, 6, 1, "currentColor", crtkano=True, debelina=1))


def _vr2b(X, Y):
    g = lambda x: (abs(x) - 1) / (abs(x) + 1)
    n = 60
    pts = " ".join(f"{X(-1 + 2 * i / n):.1f},{Y(g(-1 + 2 * i / n)):.1f}" for i in range(n + 1))
    return f'<polygon points="{pts}" fill="{MODRA}" fill-opacity="0.2"/>' + krivulja(X, Y, g, -6, 6)


vr2n2 = naloga(
    "2", ["funkcije", "diferencialni_racun", "integralski_racun"], 14,
    r"Naloga 2 je obvezna. Dana je racionalna funkcija \(f(x) = \dfrac{x - 1}{x + 1}\)."
    r"<br>2.1. V dani koordinatni sistem narišite krivuljo \(y = f(x)\). Zapišite predpis inverzne funkcije \(f^{-1}\) in definicijsko območje funkcije \(f^{-1}\). (4 točke)"
    r"<br>2.2. Naj premica \(y = 8x + n\) seka krivuljo \(y = f(x)\). Dokažite, da abscisi presečišč zadoščata enačbi \(8x^2 + (n + 7)x + n + 1 = 0\). (2 točki)"
    r"<br>2.3. Izračunajte, za katere vrednosti parametra \(n\) je premica \(y = 8x + n\) tangenta na krivuljo \(y = f(x)\). (3 točke)"
    r"<br>2.4. Na spodnji sliki je narisana ena od krivulj \(y = |f(x)|\), \(y = f(|x|)\), \(y = f(x)\), \(y = f(-x)\), \(y = -f(x)\). Obkrožite enačbo krivulje, ki je narisana na sliki. Izračunajte ploščino lika, ki ga določata abscisna os in narisana krivulja. Rezultat naj bo točen. (5 točk)"
    + mreza((-6, 6), (-2, 2), lambda X, Y: krivulja(X, Y, lambda x: (abs(x) - 1) / (abs(x) + 1), -6, 6), sirina=300),
    r"2.1. \(f^{-1}(x) = \dfrac{1 + x}{1 - x}\), \(D_{f^{-1}} = \mathbb{R} \setminus \{1\}\) &nbsp; 2.3. \(n = 1\) ali \(n = 17\) &nbsp; 2.4. \(y = f(|x|)\), \(S = 4\ln 2 - 2\)",
    [
        "## 2.1",
        ("@slika", mreza((-6, 6), (-5, 5), _vr2a, sirina=280)),
        ("y(x + 1) = x − 1  ⇒  x(1 − y) = 1 + y", "Izrazimo x z y."),
        ("!f<sup>−1</sup>(x) = " + U("1 + x", "1 − x") + ",  D<sub>f<sup>−1</sup></sub> = ℝ \\ {1}", ""),
        "## 2.2",
        (U("x − 1", "x + 1") + " = 8x + n  ⇒  x − 1 = 8x<sup>2</sup> + 8x + nx + n", ""),
        ("!8x<sup>2</sup> + (n + 7)x + n + 1 = 0", ""),
        "## 2.3",
        ("D = (n + 7)<sup>2</sup> − 32(n + 1) = n<sup>2</sup> − 18n + 17 = 0", "Tangenta ima s krivuljo eno skupno točko: D = 0."),
        ("!n = 1  ali  n = 17", ""),
        "## 2.4",
        ("!y = f(|x|)", "Graf je simetričen glede na os y in za x ≥ 0 sovpada z grafom f."),
        ("@slika", mreza((-6, 6), (-2, 2), _vr2b, sirina=300)),
        ("S = 2" + INT("1", "0") + U("1 − x", "1 + x") + " dx = 2" + INT("1", "0") + "(" + U("2", "1 + x") + " − 1) dx", "Na [−1, 1] je krivulja pod osjo x; ničli sta ±1."),
        ("= 2(2 ln(1 + x) − x)" + MEJA("1", "0") + " = 2(2 ln 2 − 1)", ""),
        ("!S = 4 ln 2 − 2", ""),
    ],
    snov=FUN + "racionalna_razlaga.html",
)

vr2n3 = naloga(
    "3", "verjetnostni_racun", 13,
    r"Naloga 3 je izbirna (izberete nalogo 3 ali 4). V posodi imamo 10 kroglic: 5 rdečih, 3 modre in 2 beli."
    r"<br>3.1. Iz posode naključno izvlečemo hkrati 4 kroglice. Izračunajte verjetnosti dogodkov:<br>\(A\) – vse izvlečene kroglice so rdeče,<br>\(B\) – dve izvlečeni kroglici sta rdeči, dve pa modri,<br>\(C\) – vsaj ena izvlečena kroglica je bela. (5 točk)"
    r"<br>3.2. Iz posode naključno izvlečemo hkrati 2 kroglici. Izračunajte verjetnost dogodka, da sta obe izvlečeni kroglici modri, če vemo, da je vsaj ena od njiju modra. (6 točk)"
    r"<br>3.3. Iz posode izvlečemo vse kroglice in jih naključno postavimo v vrsto. Izračunajte verjetnost dogodka, da stojijo v vrsti vse tri modre kroglice skupaj. (2 točki)",
    r"3.1. \(P(A) = \frac{1}{42}\), \(P(B) = \frac{1}{7}\), \(P(C) = \frac{2}{3}\) &nbsp; 3.2. \(\frac{1}{8}\) &nbsp; 3.3. \(\frac{1}{15}\)",
    [
        "## 3.1",
        ("n = " + BINOM(10, 4) + " = 210", ""),
        ("!P(A) = " + U(BINOM(5, 4), "210") + " = " + U("5", "210") + " = " + U("1", "42"), ""),
        ("!P(B) = " + U(BINOM(5, 2) + BINOM(3, 2), "210") + " = " + U("30", "210") + " = " + U("1", "7"), ""),
        ("!P(C) = 1 − " + U(BINOM(8, 4), "210") + " = 1 − " + U("70", "210") + " = " + U("2", "3"), "Nasprotni dogodek: nobena ni bela."),
        "## 3.2",
        ("n = " + BINOM(10, 2) + " = 45", ""),
        ("P(E) = 1 − " + U(BINOM(7, 2), "45") + " = " + U("24", "45"), "E: vsaj ena je modra."),
        ("P(D) = " + U(BINOM(3, 2), "45") + " = " + U("3", "45"), "D: obe sta modri (D je del E)."),
        ("!P(D | E) = " + U("P(D)", "P(E)") + " = " + U("3", "24") + " = " + U("1", "8"), ""),
        "## 3.3",
        ("!P = " + U("3! · 8!", "10!") + " = " + U("6", "90") + " = " + U("1", "15"), "Tri modre zlepimo v en blok: 8 enot razporedimo na 8! načinov, znotraj bloka 3! načinov."),
    ],
)

vr2n4 = naloga(
    "4", ["funkcije", "zaporedja_vrste", "diferencialni_racun"], 13,
    r"Naloga 4 je izbirna (izberete nalogo 3 ali 4). Dana je realna funkcija \(f\) s predpisom \(f(x) = 2^x\)."
    r"<br>4.1. Rešite enačbo \(f(x) + f(2x) = f(x + 2)\). Rezultat naj bo točen. (3 točke)"
    r"<br>4.2. Dokažite, da velja \((f(1) + f'(1)) \cdot \ln 2 = f'(1) + f''(1)\). (3 točke)"
    r"<br>4.3. Izračunajte vsoto \(\displaystyle\sum_{n=1}^{10} f(n) = f(1) + f(2) + \ldots + f(10)\). (3 točke)"
    r"<br>4.4. Kdaj konvergira vrsta \(\displaystyle\sum_{n=1}^{\infty} f(nx)\)? Izračunajte \(x \in \mathbb{R}\), da bo vsota te vrste enaka 1. (4 točke)",
    r"4.1. \(x = \log_2 3\) &nbsp; 4.3. 2046 &nbsp; 4.4. za \(x < 0\); \(x = -1\)",
    [
        "## 4.1",
        ("2<sup>x</sup> + 2<sup>2x</sup> = 4 · 2<sup>x</sup>  ⇒  2<sup>x</sup>(2<sup>x</sup> − 3) = 0", ""),
        ("!x = log<sub>2</sub> 3", "2ˣ > 0."),
        "## 4.2",
        ("f′(x) = 2<sup>x</sup> ln 2,  f″(x) = 2<sup>x</sup>(ln 2)<sup>2</sup>", ""),
        ("leva: (2 + 2 ln 2) ln 2 = 2 ln 2 + 2(ln 2)<sup>2</sup>", ""),
        ("!desna: 2 ln 2 + 2(ln 2)<sup>2</sup>", "Izraza sta enaka."),
        "## 4.3",
        ("!s<sub>10</sub> = 2 · " + U("2<sup>10</sup> − 1", "2 − 1") + " = 2046", "Geometrijsko zaporedje z a₁ = 2 in q = 2."),
        "## 4.4",
        ("Σ 2<sup>nx</sup> = 2<sup>x</sup> + (2<sup>x</sup>)<sup>2</sup> + …", "Geometrijska vrsta s količnikom 2ˣ."),
        ("!vrsta konvergira za 2<sup>x</sup> < 1, torej x < 0", ""),
        (U("2<sup>x</sup>", "1 − 2<sup>x</sup>") + " = 1  ⇒  2<sup>x</sup> = " + U("1", "2"), ""),
        ("!x = −1", ""),
    ],
    snov=FUN + "eksponentna_razlaga.html",
)

POLE = [
    ("osnovna", 1, POLA1),
    ("visja", 1, POLA1),
    ("visja", 2, [vr2n1, vr2n2, vr2n3, vr2n4]),
]
