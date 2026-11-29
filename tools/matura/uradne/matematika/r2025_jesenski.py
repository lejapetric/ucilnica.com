# Jesenski rok 2025, prave pole RIC: M252-401-1-1, M252-401-1-2 (osnovna), M252-402-1-1, M252-402-1-2 (višja)
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M252-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, V, LIM, INT, MEJA, SISTEM, naloga, tabela, mreza, krivulja, parametricna, tocka, svg, MODRA, RDECA
from slike import poligon

LETO, ROK = 2025, "jesenski"
FUN = "/views/matematika/snov/funkcije/"
S3 = K("3")

# =================================================================== IZPITNA POLA 1 (brez računala)
p1a1 = naloga(
    "A1", "algebrski_izrazi_enacbe_neenacbe", 3,
    r"Razstavite dana izraza: \(2x^5 - 8x^3\) in \(x^2 - 2x - 24\).",
    r"\(2x^5 - 8x^3 = 2x^3(x - 2)(x + 2)\), \(x^2 - 2x - 24 = (x - 6)(x + 4)\)",
    [
        ("2x<sup>5</sup> − 8x<sup>3</sup> = 2x<sup>3</sup>(x<sup>2</sup> − 4)", "Izpostavimo skupni faktor 2x³."),
        ("!= 2x<sup>3</sup>(x − 2)(x + 2)", "Razlika kvadratov: x² − 4 = (x − 2)(x + 2)."),
        ("!x<sup>2</sup> − 2x − 24 = (x − 6)(x + 4)", "Vietovo pravilo: iščemo števili s produktom −24 in vsoto −2."),
    ],
)

p1a2 = naloga(
    "A2", "funkcije", 3,
    r"Premici \(y = 5x + 2\) in \(y = -x + 3\) se sekata v točki \(T\). Izračunajte koordinati točke \(T\).",
    r"\(T\left(\dfrac{1}{6}, \dfrac{17}{6}\right)\)",
    [
        ("5x + 2 = −x + 3  ⇒  6x = 1", "V presečišču imata premici enako ordinato."),
        ("x = " + U("1", "6") + ",  y = −" + U("1", "6") + " + 3 = " + U("17", "6"), ""),
        ("!T(" + U("1", "6") + ", " + U("17", "6") + ")", ""),
    ],
    snov=FUN + "linearna_razlaga.html",
)

p1a3 = naloga(
    "A3", "stevilske_mnozice", 3,
    r"Dano je kompleksno število \(z = 1 - 2\mathrm{i}\). Izračunajte \(\bar{z}\) in \(z^2\).",
    r"\(\bar{z} = 1 + 2\mathrm{i}\), \(z^2 = -3 - 4\mathrm{i}\)",
    [
        ("!z̄ = 1 + 2i", "Konjugirano število: spremenimo predznak imaginarnega dela."),
        ("z<sup>2</sup> = 1 − 4i + 4i<sup>2</sup>", "Kvadrat razlike: (a − b)² = a² − 2ab + b²."),
        ("!z<sup>2</sup> = −3 − 4i", "i² = −1."),
    ],
)

p1a4 = naloga(
    "A4", "funkcije", 2,
    r"Rešite enačbo \(\log_3(2x + 1) = 2\).",
    r"\(x = 4\)",
    [
        ("2x + 1 = 3<sup>2</sup> = 9", "Definicija logaritma."),
        ("!x = 4", "Preverimo: 2 · 4 + 1 = 9 > 0."),
    ],
    snov=FUN + "logaritemska_razlaga.html",
)

p1a5 = naloga(
    "A5", "funkcije", 3,
    r"Polinom \(p\) je dan s predpisom \(p(x) = -3(x - 1)^2(x + 2)\). Ob vsaki trditvi obkrožite DA, če trditev drži, oziroma NE, če ne drži."
    + tabela(["Trditev", "DA / NE"], [["Vodilni koeficient polinoma je enak −3.", ""], [r"\(x = -1\) je ničla polinoma \(p\).", ""],
                                      [r"Prosti člen (konstantni člen) polinoma \(p\) je enak −6.", ""]]),
    "DA, NE, DA",
    [
        ("!vodilni koeficient: −3 · 1 · 1 = −3: DA", "Pri zmnožku je vodilni člen −3 · x² · x = −3x³."),
        ("!x = −1: NE", "Ničli sta 1 (dvojna) in −2; p(−1) = −3 · 4 · 1 = −12 ≠ 0."),
        ("!p(0) = −3 · 1 · 2 = −6: DA", "Prosti člen je vrednost polinoma pri x = 0."),
    ],
    snov=FUN + "polinomska_razlaga.html",
)


def _elipsa(X, Y):
    return parametricna(X, Y, lambda t: 5 * math.cos(t), lambda t: 3 * math.sin(t), 0, 2 * math.pi) + tocka(X, Y, 5, 0) + tocka(X, Y, -5, 0) + tocka(X, Y, 0, 3) + tocka(X, Y, 0, -3)


p1a6 = naloga(
    "A6", "stoznice", 2,
    r"Na sliki je narisana elipsa s središčem v izhodišču koordinatnega sistema. Zapišite njeno enačbo." + mreza((-6, 6), (-4, 4), _elipsa, sirina=320),
    r"\(\dfrac{x^2}{25} + \dfrac{y^2}{9} = 1\)",
    [
        ("a = 5,  b = 3", "Z grafa odčitamo polosi: elipsa seka os x pri ±5 in os y pri ±3."),
        ("!" + U("x<sup>2</sup>", "25") + " + " + U("y<sup>2</sup>", "9") + " = 1", "Enačba elipse s središčem v izhodišču: x²/a² + y²/b² = 1."),
    ],
)

p1a7 = naloga(
    "A7", "funkcije", 2,
    r"Eksponentna funkcija \(f\) je podana s predpisom \(f(x) = \left(\sqrt{3}\right)^x\). Točka \(A(x_0, 9)\) leži na grafu funkcije \(f\). Izračunajte njeno absciso.",
    r"\(x_0 = 4\)",
    [
        ("(" + S3 + ")<sup>x<sub>0</sub></sup> = 9  ⇒  3<sup>x<sub>0</sub>/2</sup> = 3<sup>2</sup>", "√3 = 3^(1/2) in 9 = 3²."),
        ("!x<sub>0</sub>/2 = 2  ⇒  x<sub>0</sub> = 4", ""),
    ],
    snov=FUN + "eksponentna_razlaga.html",
)

p1a8 = naloga(
    "A8", "zaporedja_vrste", 2,
    r"Dano je zaporedje \(-2, 4, a_3, 16\). Določite manjkajoči člen \(a_3\) tako, da bo zaporedje aritmetično. Določite manjkajoči člen \(a_3\) tako, da bo zaporedje geometrijsko.",
    r"aritmetično: \(a_3 = 10\); geometrijsko: \(a_3 = -8\)",
    [
        ("!d = 4 − (−2) = 6  ⇒  a<sub>3</sub> = 10", "Aritmetično: konstantna razlika. Preverimo: 10 + 6 = 16."),
        ("!q = " + U("4", "−2") + " = −2  ⇒  a<sub>3</sub> = −8", "Geometrijsko: konstanten količnik. Preverimo: −8 · (−2) = 16."),
    ],
)

# ------------------------------------------------------------------- B) krajše strukturirane naloge
def _p1b1(X, Y):
    return krivulja(X, Y, lambda x: -x / 2 + 4, -2, 10) + tocka(X, Y, 0, 4, "4", 4, -4) + tocka(X, Y, 8, 0, "8", 2, 14)


p1b1 = naloga(
    "B1", "funkcije", 8,
    r"Linearna funkcija \(f\) je dana s predpisom \(f(x) = -\dfrac{1}{2}x + 4\). Izračunajte začetno vrednost funkcije \(f\) in ničlo funkcije \(f\). "
    r"Narišite graf funkcije \(f\). Zapišite enačbo premice, ki je pravokotna na graf dane funkcije \(f\) in gre skozi točko \(A(1, -4)\).",
    r"začetna vrednost \(4\), ničla \(x = 8\), pravokotnica \(y = 2x - 6\)",
    [
        ("!f(0) = 4", "Začetna vrednost je prosti člen."),
        ("−" + U("1", "2") + "x + 4 = 0  ⇒  x = 8", "Ničla: f(x) = 0."),
        ("@slika", mreza((-2, 10), (-2, 6), _p1b1, sirina=300)),
        ("k<sub>2</sub> = −" + U("1", "k<sub>1</sub>") + " = 2", "Pravokotni premici: k₁ · k₂ = −1, k₁ = −1/2."),
        ("y + 4 = 2(x − 1)", "Premica skozi A(1, −4)."),
        ("!y = 2x − 6", ""),
    ],
    snov=FUN + "linearna_razlaga.html",
)

p1b2 = naloga(
    "B2", "potence_koreni", 6,
    r"Izračunajte \(\sqrt[3]{a \cdot \sqrt{a \cdot b^3}} : \sqrt[4]{a \cdot b^5}\). Rezultat zapišite v obliki \(\sqrt[k]{a^m b^n}\), \(k, m, n \in \mathbb{Z}\), kjer so \(k, m, n\) paroma tuja števila.",
    r"\(\sqrt[4]{a\,b^{-3}}\)",
    [
        (K("a · " + K("a b<sup>3</sup>"), 3) + " = (a · a<sup>1/2</sup> b<sup>3/2</sup>)<sup>1/3</sup> = a<sup>1/2</sup> b<sup>1/2</sup>", "Korene zapišemo s potencami z ulomljenimi eksponenti: a · a^(1/2) = a^(3/2), nato (3/2)·(1/3) = 1/2."),
        (K("a b<sup>5</sup>", 4) + " = a<sup>1/4</sup> b<sup>5/4</sup>", ""),
        ("a<sup>1/2 − 1/4</sup> b<sup>1/2 − 5/4</sup> = a<sup>1/4</sup> b<sup>−3/4</sup>", "Potence z enako osnovo delimo tako, da eksponente odštejemo."),
        ("!= " + K("a b<sup>−3</sup>", 4), "k = 4, m = 1, n = −3 so paroma tuja."),
    ],
)


def _p1b3(z_resitvijo):
    def r(X, Y):
        t = [f'<line x1="{X(3):.1f}" y1="{Y(2):.1f}" x2="{X(6):.1f}" y2="{Y(6):.1f}" stroke="currentColor" stroke-width="2"/>',
             tocka(X, Y, 3, 2, "A", 5, 12), tocka(X, Y, 6, 6, "B", 6, 10), tocka(X, Y, -2, -2, "C", -14, -4)]
        if z_resitvijo:
            t.append(f'<line x1="{X(-2):.1f}" y1="{Y(-2):.1f}" x2="{X(4):.1f}" y2="{Y(6):.1f}" stroke="{MODRA}" stroke-width="2"/>')
            t.append(tocka(X, Y, 4, 6, "D", -14, -4))
        return "".join(t)
    return mreza((-6, 10), (-5, 7), r, sirina=320)


p1b3 = naloga(
    "B3", "vektorji_ravnina_prostor", 5,
    r"V pravokotnem koordinatnem sistemu v ravnini sta narisana vektor \(\overrightarrow{AB}\) in točka \(C\)." + _p1b3(False)
    + r"Zapišite vektor \(\overrightarrow{AB}\) s koordinatama (komponentama) in izračunajte dolžino vektorja \(\overrightarrow{AB}\). "
    r"Zapišite točko \(D\), za katero velja \(\overrightarrow{CD} = 2\overrightarrow{AB}\). V dani pravokotni koordinatni sistem narišite vektor \(\overrightarrow{CD}\).",
    r"\(\overrightarrow{AB} = (3, 4)\), \(|\overrightarrow{AB}| = 5\), \(D(4, 6)\)",
    [
        ("A(3, 2),  B(6, 6),  C(−2, −2)", "Koordinate odčitamo z mreže."),
        ("!" + V("AB") + " = (6 − 3, 6 − 2) = (3, 4)", "Komponente vektorja: končna točka minus začetna."),
        ("!|" + V("AB") + "| = " + K("3<sup>2</sup> + 4<sup>2</sup>") + " = 5", ""),
        ("!D = C + 2" + V("AB") + " = (−2 + 6, −2 + 8) = (4, 6)", ""),
        ("@slika", _p1b3(True)),
    ],
)

p1b4 = naloga(
    "B4", "funkcije", 5,
    r"Naj bo \(x > 0\) in \(\log_a x^2 = 7\). Izračunajte vrednost izraza \(\log_a \dfrac{a^2}{x}\).",
    r"\(-\dfrac{3}{2}\)",
    [
        ("2 log<sub>a</sub> x = 7  ⇒  log<sub>a</sub> x = " + U("7", "2"), "Logaritem potence."),
        ("log<sub>a</sub> " + U("a<sup>2</sup>", "x") + " = 2 log<sub>a</sub> a − log<sub>a</sub> x", "Logaritem količnika je razlika logaritmov; log_a a = 1."),
        ("!= 2 − " + U("7", "2") + " = −" + U("3", "2"), ""),
    ],
    snov=FUN + "logaritemska_razlaga.html",
)

p1b5 = naloga(
    "B5", "zaporedja_vrste", 8,
    r"Izračunajte prvi člen in količnik naraščajočega geometrijskega zaporedja, če je \(a_2 + a_3 = 12\) in \(a_4 - a_3 = 18\). Zapišite prve štiri člene tega geometrijskega zaporedja.",
    r"\(a_1 = 1\), \(q = 3\); \(1, 3, 9, 27\)",
    [
        (SISTEM("a<sub>1</sub>q(1 + q) = 12", "a<sub>1</sub>q<sup>2</sup>(q − 1) = 18"), "aₙ = a₁qⁿ⁻¹; izpostavimo skupne faktorje."),
        (U("q(q − 1)", "1 + q") + " = " + U("3", "2") + "  ⇒  2q<sup>2</sup> − 5q − 3 = 0", "Drugo enačbo delimo s prvo."),
        ("q<sub>1</sub> = 3,  q<sub>2</sub> = −" + U("1", "2"), "Pri q = −1/2 zaporedje ni naraščajoče (členi menjajo predznak), q = 0 pa ni količnik geometrijskega zaporedja."),
        ("a<sub>1</sub> · 3 · 4 = 12  ⇒  a<sub>1</sub> = 1", ""),
        ("!1, 3, 9, 27", ""),
    ],
)

p1b6 = naloga(
    "B6", "funkcije", 8,
    r"Rešite nalogi:<br>6.1. Kvadratna funkcija \(f\) je dana s predpisom \(f(x) = -2x^2 - 8x + 2\). Izračunajte ničli funkcije \(f\) in točko, v kateri "
    r"funkcija doseže maksimum. Določite zalogo vrednosti. (6 točk)"
    r"<br>6.2. Izračunajte realno število \(b\), da bo imela funkcija \(g(x) = -x^2 + bx + 2024\) največjo vrednost pri \(x = -2\). (2 točki)",
    r"6.1. \(x_{1,2} = -2 \pm \sqrt{5}\), maksimum pri \(x = -2\) (teme \(T(-2, 10)\)), \(Z_f = (-\infty, 10]\) &nbsp; 6.2. \(b = -4\)",
    [
        "## 6.1",
        ("x<sup>2</sup> + 4x − 1 = 0  ⇒  x<sub>1,2</sub> = " + U("−4 ± " + K("20"), "2"), "Enačbo delimo z −2; D = 16 + 4 = 20."),
        ("!x<sub>1,2</sub> = −2 ± " + K("5"), "√20 = 2√5."),
        ("!x = −" + U("b", "2a") + " = −" + U("−8", "−4") + " = −2", "a < 0, zato je v temenu maksimum."),
        ("f(−2) = −8 + 16 + 2 = 10", ""),
        ("!Z<sub>f</sub> = (−∞, 10]", ""),
        "## 6.2",
        (U("b", "2") + " = −2", "Abscisa temena p = −b/(2a) = b/2, ker je a = −1."),
        ("!b = −4", ""),
    ],
    snov=FUN + "kvadratna_razlaga.html",
)

# ------------------------------------------------------------------- C) višja raven, pola 1
def _vr1c1(X, Y):
    return (krivulja(X, Y, lambda x: 20 / (x * x + 4) - 1, -9, 9) + krivulja(X, Y, lambda x: -1, -9, 9, RDECA)
            + tocka(X, Y, 0, 4, "M(0, 4)", 8, 4) + tocka(X, Y, -4, 0, "−4", -10, 14) + tocka(X, Y, 4, 0, "4", 2, 14))


vr1c1 = naloga(
    "C1", ["funkcije", "diferencialni_racun", "integralski_racun"], 10,
    r"Funkcija \(f\) je dana s predpisom \(f(x) = \dfrac{20}{x^2 + 4} - 1\)."
    r"<br>1.1. Za funkcijo \(f\) izračunajte ničli, zapišite enačbo vodoravne asimptote njenega grafa in koordinati točke na grafu, v kateri doseže "
    r"lokalni maksimum. V koordinatni sistem narišite graf funkcije \(f\). (5 točk)"
    r"<br>1.2. Naj bo funkcija \(g\) dana s predpisom \(g(x) = \sqrt{f(x)}\). Zapišite definicijsko območje in zalogo vrednosti funkcije \(g\). (2 točki)"
    r"<br>1.3. Računsko dokažite, da je ploščina lika, ki ga omejujejo abscisna os, premici \(x = 0\) in \(x = 2\) ter graf funkcije \(f\), enaka \(\dfrac{5\pi}{2} - 2\). (3 točke)",
    r"1.1. ničli \(\pm 4\), asimptota \(y = -1\), maksimum \(M(0, 4)\) &nbsp; 1.2. \(D_g = [-4, 4]\), \(Z_g = [0, 2]\) &nbsp; 1.3. \(S = \dfrac{5\pi}{2} - 2\)",
    [
        "## 1.1",
        (U("20", "x<sup>2</sup> + 4") + " = 1  ⇒  x<sup>2</sup> = 16", ""),
        ("!x<sub>1</sub> = −4,  x<sub>2</sub> = 4", ""),
        ("!y = −1", "Ko gre x proti ±∞, gre ulomek proti 0."),
        ("f′(x) = −" + U("40x", "(x<sup>2</sup> + 4)<sup>2</sup>") + " = 0  ⇒  x = 0", "Odvod je pozitiven za x < 0 in negativen za x > 0, zato je v 0 maksimum."),
        ("!M(0, 4)", "f(0) = 20/4 − 1 = 4."),
        ("@slika", mreza((-9, 9), (-2, 5), _vr1c1, sirina=340)),
        "## 1.2",
        ("f(x) ≥ 0  ⇔  x<sup>2</sup> ≤ 16", "Pod korenom ne sme biti negativno število."),
        ("!D<sub>g</sub> = [−4, 4],  Z<sub>g</sub> = [0, 2]", "Največja vrednost f je 4, zato je največja vrednost g √4 = 2; najmanjša je 0 (v ničlah)."),
        "## 1.3",
        ("S = " + INT("2", "0") + " (" + U("20", "x<sup>2</sup> + 4") + " − 1) dx", "Na [0, 2] je f pozitivna (ničli sta ±4), zato je ploščina kar integral."),
        ("= (10 arctan " + U("x", "2") + " − x)" + MEJA("2", "0"), "∫ dx/(x² + a²) = (1/a) arctan(x/a); tu je a = 2, zato 20 · (1/2) = 10."),
        ("!= 10 · " + U("π", "4") + " − 2 = " + U("5π", "2") + " − 2", "arctan 1 = π/4."),
    ],
    snov=FUN + "racionalna_razlaga.html",
)

vr1c2 = naloga(
    "C2", ["stoznice", "diferencialni_racun"], 10,
    r"V ravnini je dana parabola z enačbo \(y^2 + 4x + 4 = 0\)."
    r"<br>2.1. Za dano parabolo zapišite teme in enačbo tiste tangente, ki je pravokotna na premico \(4x - y = 0\). (5 točk)"
    r"<br>2.2. Preverite, ali se dana parabola in krivulja \(x^2 - y^2 - 4x + 3 = 0\) sekata. Odgovor utemeljite. (2 točki)"
    r"<br>2.3. Enačba \(4x^2 + By^2 - 16x + 12 = 0\), \(B \in \mathbb{R}\), predstavlja hiperbolo z imaginarno polosjo 2. Izračunajte \(B\). (3 točke)",
    r"2.1. \(T(-1, 0)\), tangenta \(y = -\dfrac{1}{4}x + \dfrac{15}{4}\) &nbsp; 2.2. Ne sekata se (enačba \(x^2 + 7 = 0\) nima realnih rešitev). &nbsp; 2.3. \(B = -1\)",
    [
        "## 2.1",
        ("y<sup>2</sup> = −4(x + 1)", "Parabola z vodoravno osjo, odprta v levo."),
        ("!T(−1, 0)", ""),
        ("k<sub>t</sub> = −" + U("1", "4"), "Premica 4x − y = 0 ima smerni koeficient 4; pravokotnica ima −1/4."),
        ("2y y′ + 4 = 0  ⇒  y′ = −" + U("2", "y"), "Implicitno odvajamo enačbo parabole."),
        ("−" + U("2", "y") + " = −" + U("1", "4") + "  ⇒  y = 8,  x = −" + U("64 + 4", "4") + " = −17", "Dotikališče (−17, 8)."),
        ("!y = −" + U("1", "4") + "x + " + U("15", "4"), "y − 8 = −(1/4)(x + 17)."),
        "## 2.2",
        ("x<sup>2</sup> − (−4x − 4) − 4x + 3 = 0  ⇒  x<sup>2</sup> + 7 = 0", "Iz enačbe parabole vstavimo y² = −4x − 4."),
        ("!Ne sekata se.", "Enačba x² = −7 nima realnih rešitev."),
        "## 2.3",
        ("4(x − 2)<sup>2</sup> − 16 + By<sup>2</sup> + 12 = 0  ⇒  (x − 2)<sup>2</sup> + " + U("By<sup>2</sup>", "4") + " = 1", "Dopolnimo do popolnega kvadrata in delimo s 4."),
        ("(x − 2)<sup>2</sup> − " + U("y<sup>2</sup>", "−4/B") + " = 1,  b<sup>2</sup> = −" + U("4", "B") + " = 4", "Za hiperbolo mora biti B < 0; imaginarna polos je b = 2."),
        ("!B = −1", ""),
    ],
)

# =================================================================== IZPITNA POLA 2 (z računalom)
p2a1 = naloga(
    "A1", "mnozice", 2,
    r"Dani sta množici \(\mathcal{A} = \{1, 2, 3, 4, 5\}\) in \(\mathcal{B} = \{n \in \mathbb{N};\ 2 \le n < 5\}\). Z naštevanjem elementov zapišite množici \(\mathcal{B}\) in \(\mathcal{A} - \mathcal{B}\).",
    r"\(\mathcal{B} = \{2, 3, 4\}\), \(\mathcal{A} - \mathcal{B} = \{1, 5\}\)",
    [
        ("!ℬ = {2, 3, 4}", "Naravna števila od vključno 2 do 5, brez 5."),
        ("!𝒜 − ℬ = {1, 5}", "Elementi 𝒜, ki niso v ℬ."),
    ],
)

p2a2 = naloga(
    "A2", "geometrija_ravnina_prostor", 3,
    r"V trikotniku \(\triangle ABC\) velja \(\alpha = 48{,}6^\circ\) in \(\gamma = 2\beta\). Izračunajte velikost kota \(\beta\).",
    r"\(\beta = 43{,}8^\circ\)",
    [
        ("48,6° + β + 2β = 180°", "Vsota notranjih kotov trikotnika je 180°."),
        ("!3β = 131,4°  ⇒  β = 43,8°", ""),
    ],
)

p2a3 = naloga(
    "A3", "stevilske_mnozice", 3,
    r"Števili \(a\) in \(b\) sta v razmerju \(a : b = 2 : 3\), njuna vsota pa je enaka \(17{,}5\). Izračunajte števili \(a\) in \(b\).",
    r"\(a = 7\), \(b = 10{,}5\)",
    [
        ("a = 2t,  b = 3t", "Razmerje 2 : 3 zapišemo s parametrom t."),
        ("5t = 17,5  ⇒  t = 3,5", ""),
        ("!a = 7,  b = 10,5", ""),
    ],
)

p2a4 = naloga(
    "A4", "stevilske_mnozice", 2,
    r"Prvotna cena izdelka je bila 120 €. Trgovina je najprej podražila izdelek za 5 %, potem pa je objavila akcijski popust v višini 10 %. Izračunajte novo ceno izdelka.",
    r"\(113{,}40\) €",
    [
        ("120 · 1,05 = 126 €", "Podražitev za 5 %."),
        ("!126 · 0,90 = 113,40 €", "Popust 10 % se računa od nove cene."),
    ],
)

p2a5 = naloga(
    "A5", "geometrija_ravnina_prostor", 3,
    r"V trikotniku \(\triangle ABC\) na sliki je \(ED \parallel BC\), \(|BC| = 12\) cm, \(|AB| = 7\) cm, \(|ED| = 3\) cm. Izračunajte dolžino daljice \(EB\). (Slika ni narisana v merilu.)"
    + poligon([(60, 190), (240, 190), (40, 20)], [(54, 206, "A"), (244, 206, "B"), (28, 18, "C"), (92, 206, "E"), (36, 108, "D")], sirina=270, visina=215,
              crtkano=[(100, 190, 52, 104)]),
    r"\(|EB| = 5{,}25\) cm",
    [
        (U("|AE|", "|AB|") + " = " + U("|ED|", "|BC|"), "Trikotnika AED in ABC sta podobna (vzporedni stranici, skupni kot pri A)."),
        ("|AE| = 7 · " + U("3", "12") + " = 1,75 cm", ""),
        ("!|EB| = 7 − 1,75 = 5,25 cm", ""),
    ],
)

p2a6 = naloga(
    "A6", "diferencialni_racun", 3,
    r"Izračunajte odvod \(\left(x^{-1} + \sin x + \ln x\right)'\).",
    r"\(-x^{-2} + \cos x + \dfrac{1}{x}\)",
    [
        ("(x<sup>−1</sup>)′ = −x<sup>−2</sup>,  (sin x)′ = cos x,  (ln x)′ = " + U("1", "x"), "Odvod vsote je vsota odvodov."),
        ("!−x<sup>−2</sup> + cos x + " + U("1", "x"), ""),
    ],
)

p2a7 = naloga(
    "A7", "statistika", 2,
    r"Povprečna cena bencina v prvih sedmih dneh novembra 2022 je bila \(1{,}430\) €, naslednjih 14 dni je bila \(1{,}482\) €, nato pa do konca meseca (9 dni) \(1{,}464\) €. Izračunajte povprečno ceno bencina v novembru 2022.",
    r"\(\approx 1{,}464\) €",
    [
        (U("7 · 1,430 + 14 · 1,482 + 9 · 1,464", "30"), "Uteženo povprečje: uteži so števila dni (november ima 30 dni)."),
        ("!= " + U("43,934", "30") + " ≈ 1,464 €", ""),
    ],
)

p2a8 = naloga(
    "A8", "kombinatorika", 2,
    r"Koliko štirimestnih števil večjih od 2024 in manjših od 5000 lahko sestavimo s števkami 2, 4, 6 in 8, če lahko vsako števko uporabimo večkrat?",
    r"\(128\)",
    [
        (None, "Na prvem mestu je lahko le 2 ali 4 (število mora biti manjše od 5000). Vsa števila z 2 na začetku so vsaj 2222 > 2024."),
        ("2 · 4 · 4 · 4", "Na ostalih treh mestih je lahko katerakoli od 4 števk (variacije s ponavljanjem)."),
        ("!= 128", ""),
    ],
)


def _trapez():
    A, B, C, D, E = (30, 160), (230, 160), (180, 40), (120, 40), (180, 160)
    d = [f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]} {D[0]},{D[1]}" fill="none" stroke="currentColor" stroke-width="1.6"/>',
         f'<line x1="{C[0]}" y1="{C[1]}" x2="{E[0]}" y2="{E[1]}" stroke="currentColor"/>',
         f'<line x1="{D[0]}" y1="{D[1]}" x2="{E[0]}" y2="{E[1]}" stroke="currentColor" stroke-dasharray="4 3"/>',
         f'<rect x="{E[0]}" y="{E[1] - 9}" width="9" height="9" fill="none" stroke="currentColor"/>',
         f'<text x="{A[0] - 12}" y="{A[1] + 14}" font-size="13" fill="currentColor">A</text>',
         f'<text x="{B[0] + 2}" y="{B[1] + 14}" font-size="13" fill="currentColor">B</text>',
         f'<text x="{C[0] + 2}" y="{C[1] - 4}" font-size="13" fill="currentColor">C</text>',
         f'<text x="{D[0] - 12}" y="{D[1] - 4}" font-size="13" fill="currentColor">D</text>',
         f'<text x="{E[0] - 4}" y="{E[1] + 14}" font-size="13" fill="currentColor">E</text>',
         f'<text x="{B[0] - 26}" y="{B[1] - 10}" font-size="12" fill="currentColor">β</text>']
    return svg(260, 180, "".join(d), "Trapez ABCD")


p2b1 = naloga(
    "B1", "geometrijski_liki_telesa", 5,
    r"Plašč enakostraničnega pokončnega valja meri \(36\pi\). Izračunajte prostornino tega valja. Rezultat zaokrožite na dve decimalki.",
    r"\(V = 54\pi \approx 169{,}65\)",
    [
        ("v = 2r,  pl = 2πrv = 4πr<sup>2</sup>", "Pri enakostraničnem valju je višina enaka premeru."),
        ("4πr<sup>2</sup> = 36π  ⇒  r = 3,  v = 6", ""),
        ("!V = πr<sup>2</sup>v = 54π ≈ 169,65", ""),
    ],
)

p2b2 = naloga(
    "B2", ["geometrijski_liki_telesa", "funkcije"], 7,
    r"V trapezu \(ABCD\) na sliki je \(BC \parallel ED\), \(EC \perp AB\), \(|EC| : |EB| = 2 : 1\), \(|AB| = 7\) cm in \(|CD| = 2\) cm. "
    r"Izračunajte notranji kot pri oglišču \(B\), dolžino stranice \(BC\) in ploščino trapeza \(ABCD\)." + _trapez(),
    r"\(\beta \approx 63{,}43^\circ\), \(|BC| = 2\sqrt{5} \approx 4{,}47\) cm, \(S = 18\ \mathrm{cm}^2\)",
    [
        ("!tan β = " + U("|EC|", "|EB|") + " = 2  ⇒  β ≈ 63,43°", "Trikotnik EBC je pravokoten s pravim kotom pri E."),
        ("|EB| = |CD| = 2 cm,  |EC| = 4 cm", "EBCD je paralelogram (DC ∥ EB in ED ∥ BC), zato sta nasprotni stranici enaki; višina je dvakrat |EB|."),
        ("!|BC| = " + K("2<sup>2</sup> + 4<sup>2</sup>") + " = 2" + K("5") + " ≈ 4,47 cm", "Pitagorov izrek."),
        ("!S = " + U("7 + 2", "2") + " · 4 = 18 cm<sup>2</sup>", "Ploščina trapeza: povprečje osnovnic krat višina."),
    ],
)

p2b3 = naloga(
    "B3", ["kombinatorika", "verjetnostni_racun"], 7,
    r"V majhnem podjetju je zaposlenih 8 moških in 4 ženske. Štirje od njih se bodo udeležili seminarja."
    r"<br>3.1. Na koliko načinov lahko izberejo udeležence seminarja, da bo zastopanost spolov enaka? (2 točki)"
    r"<br>3.2. Na koliko načinov lahko izberejo udeležence seminarja, če se mora seminarja udeležiti več moških kakor žensk? (2 točki)"
    r"<br>3.3. Kolikšna je verjetnost, da bodo v naključno izbrani delegaciji vsi štirje udeleženci istega spola? (3 točke)",
    r"3.1. \(168\) &nbsp; 3.2. \(294\) &nbsp; 3.3. \(P = \dfrac{71}{495} \approx 0{,}1434\)",
    [
        "## 3.1",
        ("!(8 nad 2) · (4 nad 2) = 28 · 6 = 168", "Dva moška in dve ženski; vrstni red ni pomemben."),
        "## 3.2",
        ("(8 nad 3) · (4 nad 1) + (8 nad 4) = 224 + 70", "Trije moški in ena ženska ali štirje moški."),
        ("!= 294", ""),
        "## 3.3",
        ("n = (12 nad 4) = 495,  m = (8 nad 4) + (4 nad 4) = 71", "Vsi moški ali vse ženske."),
        ("!P = " + U("71", "495") + " ≈ 0,1434", ""),
    ],
)

p2b4 = naloga(
    "B4", "funkcije", 8,
    r"Dana je funkcija \(f(x) = 2\sin\left(\dfrac{x}{2} + \dfrac{\pi}{6}\right) - 2\). Zapišite presečišče grafa funkcije \(f\) z ordinatno osjo in izračunajte ničle te funkcije.",
    r"\(N(0, -1)\); ničle \(x = \dfrac{2\pi}{3} + 4k\pi\), \(k \in \mathbb{Z}\)",
    [
        ("!f(0) = 2 sin " + U("π", "6") + " − 2 = 1 − 2 = −1  ⇒  N(0, −1)", "Presečišče z ordinatno osjo: x = 0."),
        ("sin(" + U("x", "2") + " + " + U("π", "6") + ") = 1", "Ničle: f(x) = 0."),
        (U("x", "2") + " + " + U("π", "6") + " = " + U("π", "2") + " + 2kπ", "Sinus je enak 1 pri π/2 + 2kπ."),
        ("!x = " + U("2π", "3") + " + 4kπ,  k ∈ ℤ", "Pomnožimo z 2."),
    ],
    snov=FUN + "kotne_razlaga.html",
)

p2b5 = naloga(
    "B5", "integralski_racun", 6,
    r"Naj bo \(F'(x) = x^3 - 3\mathrm{e}^x - \dfrac{\sin x}{3}\) in \(F(0) = \dfrac{1}{3}\). Izračunajte \(F(x)\).",
    r"\(F(x) = \dfrac{x^4}{4} - 3\mathrm{e}^x + \dfrac{\cos x}{3} + 3\)",
    [
        ("F(x) = " + U("x<sup>4</sup>", "4") + " − 3e<sup>x</sup> + " + U("cos x", "3") + " + C", "Nedoločeni integral: ∫ sin x dx = −cos x, zato −(1/3)sin x da +(1/3)cos x."),
        ("F(0) = 0 − 3 + " + U("1", "3") + " + C = " + U("1", "3") + "  ⇒  C = 3", "Konstanto določimo iz pogoja."),
        ("!F(x) = " + U("x<sup>4</sup>", "4") + " − 3e<sup>x</sup> + " + U("cos x", "3") + " + 3", ""),
    ],
)

p2b6 = naloga(
    "B6", "algebrski_izrazi_enacbe_neenacbe", 7,
    r"V tretjem letniku gimnazije je razmerje med številom fantov in številom deklet \(2 : 3\). Junija so vsi dijaki in dijakinje tega letnika razen "
    r"desetih deklet odšli na strokovno ekskurzijo v Grčijo. V hotelu so dijakinje in dijaki zasedli 40 sob, ki so bile bodisi triposteljne bodisi "
    r"štiriposteljne. Fantje so zasedli vse triposteljne sobe in dekleta so zasedla vse štiriposteljne sobe. Vse postelje so bile zasedene."
    r"<br>Koliko dijakov (fantov in deklet skupaj) je v tem letniku? Koliko triposteljnih sob je bilo namenjenih za fante iz tega letnika?",
    "V letniku je 150 dijakov in dijakinj, za fante je bilo 20 triposteljnih sob.",
    [
        ("fantov 2x,  deklet 3x,  triposteljnih sob y", "Razmerje 2 : 3 zapišemo s parametrom x."),
        (SISTEM("2x = 3y", "3x − 10 = 4(40 − y)"), "Fantje so v triposteljnih sobah; dekleta brez desetih v preostalih 40 − y štiriposteljnih."),
        ("3x − 10 = 160 − " + U("8x", "3") + "  ⇒  " + U("17x", "3") + " = 170  ⇒  x = 30", "Iz prve enačbe y = 2x/3."),
        ("!5x = 150 dijakov,  y = 20 sob", "Preverimo: 60 fantov v 20 sobah, 80 deklet v 20 sobah."),
    ],
)

# ------------------------------------------------------------------- C) višja raven, pola 2
vr2c1 = naloga(
    "C1", "stevilske_mnozice", 10,
    r"Dani sta kompleksni števili \(z = 2\) in \(w = 1 + \sqrt{3}\,\mathrm{i}\)."
    r"<br>1.1. Pokažite, da kompleksna števila \(z, w, -z, -w, \bar{w}\) in \(-\bar{w}\) ležijo na krožnici s središčem v izhodišču koordinatnega sistema in polmerom 2. (3 točke)"
    r"<br>1.2. Določite tako kompleksno število \(u = a + b\mathrm{i}\) \((a, b \in \mathbb{R})\), da bo \(\mathrm{Re}\left(\dfrac{u}{w}\right) = z\sqrt{3}\) in \(\mathrm{Im}\left(\dfrac{u}{w}\right) = -z\). (4 točke)"
    r"<br>1.3. Z matematično indukcijo pokažite, da je \(w^{3n} = (-1)^n \cdot 2^{3n}\) za vsako naravno število \(n\). (3 točke)",
    r"1.1. vsa imajo absolutno vrednost 2 &nbsp; 1.2. \(u = 4\sqrt{3} + 4\mathrm{i}\) &nbsp; 1.3. dokaz z indukcijo",
    [
        "## 1.1",
        ("|w| = " + K("1 + 3") + " = 2,  |z| = 2", "Absolutna vrednost: √(a² + b²) je razdalja od izhodišča."),
        ("!|z| = |−z| = |w| = |−w| = |w̄| = |−w̄| = 2", "Nasprotno in konjugirano število imata enako absolutno vrednost, zato vsa ležijo na krožnici s polmerom 2."),
        "## 1.2",
        (U("u", "w") + " = 2" + S3 + " − 2i", "Re = z√3 = 2√3, Im = −z = −2."),
        ("u = (2" + S3 + " − 2i)(1 + " + S3 + "i) = 2" + S3 + " + 6i − 2i − 2" + S3 + "i<sup>2</sup>", "Pomnožimo z w."),
        ("!u = 4" + S3 + " + 4i", "i² = −1."),
        "## 1.3",
        ("w<sup>2</sup> = −2 + 2" + S3 + "i,  w<sup>3</sup> = (−2 + 2" + S3 + "i)(1 + " + S3 + "i) = −8", "Baza (n = 1): w³ = −8 = (−1)¹ · 2³."),
        ("w<sup>3(n+1)</sup> = w<sup>3n</sup> · w<sup>3</sup> = (−1)<sup>n</sup>2<sup>3n</sup> · (−8)", "Indukcijski korak: predpostavimo, da trditev velja za n."),
        ("!= (−1)<sup>n+1</sup> · 2<sup>3(n+1)</sup>", "Trditev velja tudi za n + 1, torej za vsa naravna števila."),
    ],
)


def _tloris():
    # 1 m = 28 px; izhodišče levo zgoraj
    m, ox, oy = 28, 20, 14
    P = lambda x, y: f"{ox + x * m},{oy + y * m}"
    obris = [(0, 0), (8, 0), (8, 8), (5, 8)]
    d = [f'<rect x="{ox - 10}" y="{oy - 8}" width="{8 * m + 20}" height="{8 * m + 16}" fill="none" stroke="currentColor" stroke-opacity="0.15"/>']
    for i in range(0, 9):
        d.append(f'<line x1="{ox + i * m}" y1="{oy}" x2="{ox + i * m}" y2="{oy + 8 * m}" stroke="currentColor" stroke-opacity="0.12"/>')
        d.append(f'<line x1="{ox}" y1="{oy + i * m}" x2="{ox + 8 * m}" y2="{oy + i * m}" stroke="currentColor" stroke-opacity="0.12"/>')
    crte = [[(0, 0), (8, 0), (8, 8), (5, 8)], [(4, 8), (3, 8), (3, 5), (1, 5), (1, 4), (0, 4), (0, 0)],
            [(4, 0), (4, 3), (3, 3)], [(5, 3), (8, 3)], [(5, 3), (5, 5)], [(5, 5), (8, 5)], [(5, 5), (5, 6)], [(5, 7), (5, 8)], [(3, 4), (3, 5)]]
    for c in crte:
        d.append(f'<polyline points="{" ".join(P(x, y) for x, y in c)}" fill="none" stroke="currentColor" stroke-width="2.4"/>')
    for x, y, t in [(2, 1.8, "kuhinja in"), (2, 2.3, "dnevna soba"), (6.5, 1.6, "soba 1"), (6.5, 4.1, "kopalnica"), (4, 6.2, "hodnik"), (6.5, 6.6, "soba 2")]:
        d.append(f'<text x="{ox + x * m}" y="{oy + y * m}" font-size="11" text-anchor="middle" fill="currentColor">{t}</text>')
    d.append(f'<line x1="{ox + 8 * m + 30}" y1="{oy + 3 * m}" x2="{ox + 9 * m + 30}" y2="{oy + 3 * m}" stroke="currentColor" stroke-width="2"/>'
             f'<text x="{ox + 8.5 * m + 30}" y="{oy + 3 * m - 6}" font-size="11" text-anchor="middle" fill="currentColor">1 m</text>')
    _ = obris
    return svg(8 * m + 100, 8 * m + 30, "".join(d), "Tloris stanovanja")


vr2c2 = naloga(
    "C2", "zaporedja_vrste", 10,
    r"Na spodnji sliki je skica tlorisa stanovanja, katerega prodajna cena je 140000 €. (Slika je narisana na novo, merilo: en kvadratek je 1 m.)" + _tloris()
    + r"2.1. Izračunajte, koliko stane \(\mathrm{m}^2\) tega stanovanja. (Debelino sten zanemarimo.) (2 točki)"
    r"<br>2.2. Andrej je želel kupiti to stanovanje, vendar je imel privarčevanih le 135000 €. Privarčevani denar je zato vložil v banko, ki uporablja letno "
    r"obrestno mero 0,8 % in obrestno obrestovanje z letnim pripisom obresti. Ali bo v petih letih dobil dovolj obresti, da si bo lahko s tem denarjem kupil "
    r"stanovanje, vredno 140000 €, če medtem na banko ne bo nič vlagal in z banke ne bo nič dvigoval? Odgovor utemeljite z računom. (4 točke)"
    r"<br>2.3. Jure se je odločil za nakup tega stanovanja. Privarčevanih ima 100000 €. Razliko do 140000 € bo plačal s posojilom. Posojilo bo vzel pri banki, "
    r"ki uporablja letno obrestno mero 1,2 % in relativno obrestno obrestovanje z mesečnim pripisom obresti. Izposojeni znesek bo vrnil v enakih mesečnih "
    r"obrokih v petih letih po zadolžitvi, prvi obrok pa bo plačal en mesec po najemu posojila. Koliko bo Jure na mesec plačeval banki? (4 točke)",
    r"2.1. \(\approx 2592{,}59\) € na \(\mathrm{m}^2\) &nbsp; 2.2. Da, imel bo \(140487{,}09\) €. &nbsp; 2.3. \(687{,}20\) € na mesec",
    [
        "## 2.1",
        ("S = 8 · 8 − 1 · 4 − 2 · 3 = 54 m<sup>2</sup>", "Tloris dopolnimo do kvadrata 8 m × 8 m in odštejemo manjkajoča pravokotnika spodaj levo."),
        ("!" + U("140000", "54") + " ≈ 2592,59 €/m<sup>2</sup>", ""),
        "## 2.2",
        ("r = 1 + " + U("0,8", "100") + " = 1,008", "Obrestovalni faktor."),
        ("G<sub>5</sub> = 135000 · 1,008<sup>5</sup> ≈ 140487,09 €", "Obrestno obrestovanje: Gₙ = G · rⁿ."),
        ("!Da, 140487,09 € > 140000 €.", ""),
        "## 2.3",
        ("G = 40000 €,  r = 1 + " + U("1,2", "1200") + " = 1,001,  n = 60", "Relativni mesečni faktor: letno mero delimo z 12."),
        ("G · r<sup>60</sup> = a · " + U("r<sup>60</sup> − 1", "r − 1"), "Dolg z obrestmi po 60 mesecih je enak vsoti obrokov z obrestmi (geometrijska vrsta)."),
        ("a = " + U("40000 · 1,001<sup>60</sup> · 0,001", "1,001<sup>60</sup> − 1"), ""),
        ("!a ≈ 687,20 €", ""),
    ],
)

# =================================================================== POLE
POLE = [
    ("osnovna", 1, [p1a1, p1a2, p1a3, p1a4, p1a5, p1a6, p1a7, p1a8, p1b1, p1b2, p1b3, p1b4, p1b5, p1b6]),
    ("osnovna", 2, [p2a1, p2a2, p2a3, p2a4, p2a5, p2a6, p2a7, p2a8, p2b1, p2b2, p2b3, p2b4, p2b5, p2b6]),
    ("visja", 1, [p1b1, p1b2, p1b3, p1b4, p1b5, p1b6, vr1c1, vr1c2]),
    ("visja", 2, [p2b1, p2b2, p2b3, p2b4, p2b5, p2b6, vr2c1, vr2c2]),
]
