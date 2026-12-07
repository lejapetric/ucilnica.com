# Spomladanski rok 2014, prave pole RIC: M141-401-1-1 (osnovna), M141-402-1-1 in M141-402-1-2 (višja)
# Stara oblika mature: obe ravni imata enako izpitno polo 1 (12 nalog, 80 točk), višja raven še polo 2 (4 naloge, 40 točk).
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M141-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, MEJA, LIM, BINOM, SISTEM, naloga, tabela, mreza, krivulja, parametricna, tocka, svg, MODRA, RDECA
from slike import krivulja_omejena, crta

LETO, ROK = 2014, "spomladanski"
RIC = {
}
FUN = "/views/matematika/snov/funkcije/"

# =================================================================== IZPITNA POLA 1 (obe ravni)
p1n1 = naloga(
    "1", "mnozice", 6,
    r"Dane so množice \(A = \{2, 4, 6, 8, 10\}\), \(B = \{2, 3, 4, 5, 6, 7, 8\}\) in \(C = \{1, 3, 5\}\). Zapišite množice \(B \cup C\), \(A \cap B\), \(A \setminus B\) in \(A \times (A \setminus B)\) tako, da navedete njihove elemente. Napišite vse podmnožice množice \(C\)."
    r"<br>1.1. \(B \cup C\) (1)<br>1.2. \(A \cap B\) (1)<br>1.3. \(A \setminus B\), \(A \times (A \setminus B)\) (2)<br>1.4. Podmnožice množice \(C\) (2)",
    r"\(B \cup C = \{1, \ldots, 8\}\), \(A \cap B = \{2, 4, 6, 8\}\), \(A \setminus B = \{10\}\), \(A \times (A \setminus B) = \{(2, 10), (4, 10), (6, 10), (8, 10), (10, 10)\}\)",
    [
        ("!B ∪ C = {1, 2, 3, 4, 5, 6, 7, 8}", ""),
        ("!A ∩ B = {2, 4, 6, 8}", ""),
        ("!A \\ B = {10}", ""),
        ("!A × (A \\ B) = {(2, 10), (4, 10), (6, 10), (8, 10), (10, 10)}", ""),
        ("!∅, {1}, {3}, {5}, {1, 3}, {1, 5}, {3, 5}, {1, 3, 5}", "Trielementna množica ima 2³ = 8 podmnožic."),
    ],
)

p1n2 = naloga(
    "2", "algebrski_izrazi_enacbe_neenacbe", 7,
    r"Izračunajte diskriminante in poiščite vse rešitve kvadratnih enačb. Rezultate zapišite v preglednico."
    + tabela(["Enačba", "Diskriminanta", "Rešitve enačbe"], [[r"\(x^2 - 6x + 9 = 0\)", "", ""], [r"\(x^2 - 3x - 10 = 0\)", "", ""], [r"\(x^2 - 6x + 10 = 0\)", "", ""]]),
    r"\(D = 0\), \(x = 3\); \(D = 49\), \(x_1 = 5\), \(x_2 = -2\); \(D = -4\), \(x_{1,2} = 3 \pm \mathrm{i}\)",
    [
        ("!D = 36 − 36 = 0,  x<sub>1,2</sub> = 3", "Dvojna rešitev."),
        ("!D = 9 + 40 = 49,  x<sub>1</sub> = 5,  x<sub>2</sub> = −2", ""),
        ("!D = 36 − 40 = −4,  x<sub>1,2</sub> = " + U("6 ± 2i", "2") + " = 3 ± i", "Negativna diskriminanta: kompleksni rešitvi."),
    ],
)

p1n3 = naloga(
    "3", "algebrski_izrazi_enacbe_neenacbe", 6,
    r"Izračunajte \(\sqrt[3]{a \cdot \sqrt{a \cdot b^3}} : \sqrt[4]{a \cdot b^5}\). Nalogo rešite brez uporabe računala, rezultat zapišite v obliki \(\sqrt[k]{a^m b^n}\), \(k, m, n \in \mathbb{Z}\), \(k, m, n\) so paroma tuja števila.",
    r"\(\sqrt[4]{a b^{-3}}\)",
    [
        (K("a · " + K("ab<sup>3</sup>"), 3) + " = (a · a<sup>1/2</sup>b<sup>3/2</sup>)<sup>1/3</sup> = a<sup>1/2</sup>b<sup>1/2</sup>", "Zapišemo z racionalnimi eksponenti."),
        (K("ab<sup>5</sup>", 4) + " = a<sup>1/4</sup>b<sup>5/4</sup>", ""),
        ("a<sup>1/2 − 1/4</sup>b<sup>1/2 − 5/4</sup> = a<sup>1/4</sup>b<sup>−3/4</sup>", "Deljenje potenc z isto osnovo."),
        ("!" + K("ab<sup>−3</sup>", 4), ""),
    ],
)

p1n4 = naloga(
    "4", "geometrijski_liki_telesa", 7,
    r"Plašč pokončnega stožca razgrnemo v ravnino. Dobimo krožni izsek, ki je enak polovici kroga s polmerom 12 cm. Izračunajte površino in prostornino tega pokončnega stožca. Rezultata naj bosta točna.",
    r"\(P = 108\pi\) cm², \(V = 72\sqrt{3}\pi\) cm³",
    [
        ("s = 12 cm", "Polmer izseka je stranica stožca."),
        ("2πr = " + U("2π · 12", "2") + "  ⇒  r = 6 cm", "Dolžina loka polkroga je obseg osnovne ploskve."),
        ("v = " + K("12<sup>2</sup> − 6<sup>2</sup>") + " = 6" + K("3") + " cm", ""),
        ("!P = πr<sup>2</sup> + πrs = 36π + 72π = 108π cm<sup>2</sup>", ""),
        ("!V = " + U("πr<sup>2</sup>v", "3") + " = " + U("π · 36 · 6" + K("3"), "3") + " = 72" + K("3") + "π cm<sup>3</sup>", ""),
    ],
)

p1n5 = naloga(
    "5", "vektorji_ravnina_prostor", 6,
    r"V prostoru sta dani točki \(A(1, 2, 3)\) in \(B(2, 3, 4)\) ter vektor \(\vec{c} = (1, -2, 1)\). Zapišite vektor \(\overrightarrow{AB}\) s komponentami. Izračunajte natančno dolžino vektorja \(\vec{c}\) in računsko dokažite, da sta vektorja \(\overrightarrow{AB}\) in \(\vec{c}\) pravokotna.",
    r"\(\overrightarrow{AB} = (1, 1, 1)\), \(|\vec{c}| = \sqrt{6}\), \(\overrightarrow{AB} \cdot \vec{c} = 0\)",
    [
        ("!AB⃗ = (1, 1, 1)", ""),
        ("!|c⃗| = " + K("1 + 4 + 1") + " = " + K("6"), ""),
        ("!AB⃗ · c⃗ = 1 − 2 + 1 = 0", "Skalarni produkt je 0, vektorja sta pravokotna."),
    ],
)

p1n6 = naloga(
    "6", "funkcije", 6,
    r"Brez uporabe računala rešite enačbo \(\log_2 x = 2 - \log_2(x - 3)\).",
    r"\(x = 4\)",
    [
        ("log<sub>2</sub>(x(x − 3)) = 2  ⇒  x(x − 3) = 4", ""),
        ("x<sup>2</sup> − 3x − 4 = 0  ⇒  x = 4 ali x = −1", ""),
        ("!x = 4", "x = −1 ni v definicijskem območju (x > 3)."),
    ],
    snov=FUN + "logaritemska_razlaga.html",
)


def _p1n7(X, Y):
    f = lambda x: (2 * x * x - 8) / (x * x - 3 * x - 4)
    return (krivulja_omejena(X, Y, f, -10, 17, -6, 9) + crta(X, Y, -1, -6, -1, 9, "currentColor", crtkano=True, debelina=1)
            + crta(X, Y, 4, -6, 4, 9, "currentColor", crtkano=True, debelina=1) + crta(X, Y, -10, 2, 17, 2, "currentColor", crtkano=True, debelina=1))


p1n7 = naloga(
    "7", "funkcije", 8,
    r"Na sliki je narisan graf racionalne funkcije \(f(x) = \dfrac{2x^2 - a}{x^2 - 3x + b}\). Graf seka abscisno os v točkah \(-2\) in \(2\), ordinatno os v točki \((0, 2)\), navpični asimptoti sta \(x = -1\) in \(x = 4\)."
    + mreza((-10, 17), (-6, 9), _p1n7, sirina=380)
    + r"Dopolnite besedilo (vrednosti odčitajte s slike ali jih izračunajte): Ničli funkcije sta \(x_1 = \)__ in \(x_2 = \)__. Pola funkcije sta v \(x = \)__ in \(x = \)__. Začetna vrednost \(f(0) = \)__. Enačba vodoravne asimptote je __. (4)"
    r"<br>Izračunajte vrednosti konstant \(a\) in \(b\). (4)",
    r"ničli \(-2\), \(2\); pola \(-1\), \(4\); \(f(0) = 2\); \(y = 2\); \(a = 8\), \(b = -4\)",
    [
        ("!x<sub>1</sub> = −2,  x<sub>2</sub> = 2;  pola x = −1, x = 4;  f(0) = 2;  y = 2", "Vodoravna asimptota je razmerje vodilnih koeficientov 2 : 1."),
        ("2x<sup>2</sup> − a = 2(x − 2)(x + 2) = 2x<sup>2</sup> − 8", ""),
        ("!a = 8", ""),
        ("x<sup>2</sup> − 3x + b = (x + 1)(x − 4) = x<sup>2</sup> − 3x − 4", ""),
        ("!b = −4", ""),
    ],
    snov=FUN + "racionalna_razlaga.html",
)

p1n8 = naloga(
    "8", "funkcije", 7,
    r"Brez uporabe računala izračunajte natančno vrednost izrazov \(\sin 2x\) in \(\cos\left(x + \dfrac{\pi}{3}\right)\), če je \(\sin x = \dfrac{3}{4}\) in je \(x\) ostri kot.",
    r"\(\sin 2x = \dfrac{3\sqrt{7}}{8}\), \(\cos\left(x + \frac{\pi}{3}\right) = \dfrac{\sqrt{7} - 3\sqrt{3}}{8}\)",
    [
        ("cos x = " + K("1 − " + U("9", "16")) + " = " + U(K("7"), "4"), "x je oster kot, zato je cos x > 0."),
        ("!sin 2x = 2 · " + U("3", "4") + " · " + U(K("7"), "4") + " = " + U("3" + K("7"), "8"), ""),
        ("cos(x + " + U("π", "3") + ") = cos x · " + U("1", "2") + " − sin x · " + U(K("3"), "2"), "Adicijski izrek."),
        ("!= " + U(K("7"), "8") + " − " + U("3" + K("3"), "8") + " = " + U(K("7") + " − 3" + K("3"), "8"), ""),
    ],
    snov=FUN + "kotne_razlaga.html",
)

p1n9 = naloga(
    "9", "verjetnostni_racun", 7,
    r"V majhnem podjetju je zaposlenih 8 moških in 4 ženske. Štirje od njih se bodo udeležili seminarja."
    r"<br>9.1. Na koliko načinov lahko izberejo udeležence seminarja, da bo zastopanost spolov enaka? (2)"
    r"<br>9.2. Na koliko načinov lahko izberejo udeležence seminarja, če se mora seminarja udeležiti več moških kakor žensk? (2)"
    r"<br>9.3. Kolikšna je verjetnost, da bodo v naključno izbrani delegaciji vsi štirje udeleženci istega spola? (3)",
    r"9.1. 168 &nbsp; 9.2. 294 &nbsp; 9.3. \(\dfrac{71}{495} \approx 0{,}143\)",
    [
        ("!" + BINOM(8, 2) + BINOM(4, 2) + " = 28 · 6 = 168", "Dva moška in dve ženski."),
        ("!" + BINOM(8, 3) + BINOM(4, 1) + " + " + BINOM(8, 4) + " = 224 + 70 = 294", "Trije moški in ena ženska ali štirje moški."),
        ("n = " + BINOM(12, 4) + " = 495,  m = " + BINOM(8, 4) + " + " + BINOM(4, 4) + " = 71", ""),
        ("!P = " + U("71", "495") + " ≈ 0,143", ""),
    ],
)

p1n10 = naloga(
    "10", "zaporedja_vrste", 7,
    r"Števila 2, 5, 8, 11 so prvi štirje členi neskončnega aritmetičnega zaporedja. Zapišite splošni člen tega zaporedja. Izračunajte, kateri člen tega zaporedja je enak 6041. Izračunajte vsoto prvih 100 členov tega zaporedja.",
    r"\(a_n = 3n - 1\), \(a_{2014} = 6041\), \(s_{100} = 15050\)",
    [
        ("d = 3,  a<sub>n</sub> = 2 + (n − 1) · 3", ""),
        ("!a<sub>n</sub> = 3n − 1", ""),
        ("3n − 1 = 6041  ⇒  n = 2014", ""),
        ("!6041 je 2014. člen", ""),
        ("!s<sub>100</sub> = " + U("100", "2") + "(2 · 2 + 99 · 3) = 15050", ""),
    ],
)

p1n11 = naloga(
    "11", "integralski_racun", 6,
    r"Dana je realna funkcija \(f(x) = \dfrac{a}{x^2}\), \(a \in \mathbb{R}^+\), \(x \ne 0\). Izračunajte konstanto \(a\), da bo ploščina območja med grafom funkcije \(f(x)\), abscisno osjo ter premicama \(x = 1\) in \(x = 4\) enaka 3.",
    r"\(a = 4\)",
    [
        (INT("4", "1") + U("a", "x<sup>2</sup>") + " dx = (−" + U("a", "x") + ")" + MEJA("4", "1") + " = −" + U("a", "4") + " + a = " + U("3a", "4"), ""),
        (U("3a", "4") + " = 3", ""),
        ("!a = 4", ""),
    ],
)

p1n12 = naloga(
    "12", ["geometrijski_liki_telesa", "algebrski_izrazi_enacbe_neenacbe"], 7,
    r"Zunanji rob okvira slike je pravokotnik dimenzij 11 dm × 8 dm. Okvir slike je ob vseh štirih robovih enako širok. Znotraj notranjega roba okvira je slika s ploščino 61,75 dm². Izračunajte širino okvira.",
    r"0,75 dm",
    [
        ("(11 − 2x)(8 − 2x) = 61,75", "x je širina okvira; slika je za 2x krajša v obeh smereh."),
        ("16x<sup>2</sup> − 152x + 105 = 0", "Pomnožimo s 4 in uredimo."),
        ("x<sub>1</sub> = 8,75,  x<sub>2</sub> = 0,75", ""),
        ("!Okvir je širok 0,75 dm.", "8,75 dm je več od polovice širine 8 dm."),
    ],
)

POLA1 = [p1n1, p1n2, p1n3, p1n4, p1n5, p1n6, p1n7, p1n8, p1n9, p1n10, p1n11, p1n12]

# =================================================================== IZPITNA POLA 2 (višja raven)


def _vr1a(X, Y):
    return (krivulja(X, Y, lambda x: -x * x / 4 + x, -1.5, 5.5) + crta(X, Y, -1, -1, 2.5, 2.5, RDECA, debelina=1.2) + crta(X, Y, 1.5, 2.5, 5, -1, RDECA, debelina=1.2)
            + tocka(X, Y, 2, 1, "T(2, 1)", 4, -6))


def _vr1b(X, Y):
    return (parametricna(X, Y, lambda t: 2 + 2 * math.cos(t), math.sin, 0, 2 * math.pi) + tocka(X, Y, 2 - math.sqrt(3), 0, "F₁", -6, 14)
            + tocka(X, Y, 2 + math.sqrt(3), 0, "F₂", -6, 14))


vr2n1 = naloga(
    "1", ["funkcije", "stoznice", "integralski_racun"], 15,
    r"Naloga 1 je obvezna. Dana je kvadratna funkcija s predpisom \(f(x) = -\dfrac{x^2}{4} + x\)."
    r"<br>1.1. V koordinatni sistem narišite graf funkcije \(f\). Dokažite, da sta tangenti na graf funkcije \(f\) v presečiščih z osjo \(x\) med seboj pravokotni. (4 točke)"
    r"<br>1.2. Krivulja z enačbo \(y^2 = f(x)\) je elipsa. Zapišite njeno enačbo v obliki \(\dfrac{(x - p)^2}{a^2} + \dfrac{(y - q)^2}{b^2} = 1\). Zapišite njena temena in gorišči. Izračunajte prostornino telesa, ki ga dobimo tako, da to elipso zavrtimo za 360° okrog osi \(x\). (8 točk)"
    r"<br>1.3. Krivulja z enačbo \(y^2 = -f(x)\) je hiperbola. Zapišite njeno enačbo v obliki \(\dfrac{(x - p)^2}{a^2} - \dfrac{(y - q)^2}{b^2} = 1\) in izračunajte enačbi njenih asimptot. (3 točke)",
    r"1.2. \(\frac{(x - 2)^2}{4} + y^2 = 1\), temena \((0, 0)\), \((4, 0)\), \((2, \pm 1)\), gorišči \((2 \pm \sqrt{3}, 0)\), \(V = \frac{8\pi}{3}\) &nbsp; 1.3. \(\frac{(x - 2)^2}{4} - y^2 = 1\), \(y = \pm\frac{1}{2}(x - 2)\)",
    [
        "## 1.1",
        ("@slika", mreza((-1.5, 5.5), (-1.5, 2.5), _vr1a, sirina=280)),
        ("f′(x) = −" + U("x", "2") + " + 1:  f′(0) = 1,  f′(4) = −1", "Ničli sta 0 in 4."),
        ("!k<sub>1</sub> · k<sub>2</sub> = −1", "Tangenti sta pravokotni."),
        "## 1.2",
        (U("x<sup>2</sup>", "4") + " − x + y<sup>2</sup> = 0  ⇒  " + U("(x − 2)<sup>2</sup>", "4") + " + y<sup>2</sup> = 1", "Dopolnimo do popolnega kvadrata."),
        ("!temena (0, 0), (4, 0), (2, −1), (2, 1)", "a = 2, b = 1, središče (2, 0)."),
        ("!F<sub>1</sub>(2 − " + K("3") + ", 0),  F<sub>2</sub>(2 + " + K("3") + ", 0)", "e² = a² − b² = 3."),
        ("@slika", mreza((-1, 5), (-1.5, 1.5), _vr1b, sirina=260, korak=0.5)),
        ("V = π" + INT("4", "0") + "(−" + U("x<sup>2</sup>", "4") + " + x) dx = π(−" + U("x<sup>3</sup>", "12") + " + " + U("x<sup>2</sup>", "2") + ")" + MEJA("4", "0"), "y² = f(x)."),
        ("!V = π(8 − " + U("16", "3") + ") = " + U("8π", "3"), ""),
        "## 1.3",
        ("!" + U("(x − 2)<sup>2</sup>", "4") + " − y<sup>2</sup> = 1", ""),
        ("!y = " + U("1", "2") + "x − 1,  y = −" + U("1", "2") + "x + 1", "Asimptoti y = ±(b/a)(x − 2)."),
    ],
)

vr2n2 = naloga(
    "2", ["funkcije", "diferencialni_racun", "integralski_racun"], 14,
    r"Naloga 2 je obvezna. Dana je funkcija s predpisom \(f(x) = \dfrac{2\sin x + \tan x}{\cos x}\)."
    r"<br>2.1. Določite definicijsko območje funkcije \(f\) in izračunajte njene ničle. (5 točk)"
    r"<br>2.2. Dokažite, da je funkcija \(f\) liha. (2 točki)"
    r"<br>2.3. Ali funkcija narašča ali pada v točki z absciso \(x_0 = \dfrac{2\pi}{3}\)? Odgovor utemeljite. (3 točke)"
    r"<br>2.4. Izračunajte \(\displaystyle\int f(x)\,dx\). (4 točke)",
    r"2.1. \(D_f = \mathbb{R} \setminus \{\frac{\pi}{2} + k\pi\}\), ničle \(k\pi\), \(\pm\frac{2\pi}{3} + 2k\pi\) &nbsp; 2.3. pada (\(f'(x_0) = -6\)) &nbsp; 2.4. \(-2\ln|\cos x| + \frac{1}{\cos x} + C\)",
    [
        "## 2.1",
        ("!D<sub>f</sub> = ℝ \\ {" + U("π", "2") + " + kπ; k ∈ ℤ}", "cos x ≠ 0"),
        ("f(x) = " + U("sin x (2 cos x + 1)", "cos<sup>2</sup> x"), ""),
        ("!x = kπ,  x = " + U("2π", "3") + " + 2kπ,  x = −" + U("2π", "3") + " + 2kπ;  k ∈ ℤ", "sin x = 0 ali cos x = −1/2."),
        "## 2.2",
        ("!f(−x) = " + U("−2 sin x − tan x", "cos x") + " = −f(x)", "Sinus in tangens sta liha, kosinus je sod."),
        "## 2.3",
        ("f(x) = 2 tan x + " + U("sin x", "cos<sup>2</sup> x") + "  ⇒  f′(x) = " + U("sin<sup>2</sup> x + 2 cos x + 1", "cos<sup>3</sup> x"), ""),
        ("f′(" + U("2π", "3") + ") = " + U("3/4 − 1 + 1", "−1/8") + " = −6", ""),
        ("!f′(x<sub>0</sub>) < 0: funkcija v x<sub>0</sub> pada", ""),
        "## 2.4",
        ("∫ (" + U("2 sin x", "cos x") + " + " + U("sin x", "cos<sup>2</sup> x") + ") dx", "u = cos x, du = −sin x dx."),
        ("= −∫ " + U("2 du", "u") + " − ∫ " + U("du", "u<sup>2</sup>") + " = −2 ln|u| + " + U("1", "u") + " + C", ""),
        ("!∫ f(x) dx = −2 ln|cos x| + " + U("1", "cos x") + " + C", ""),
    ],
    snov=FUN + "kotne_razlaga.html",
)

vr2n3 = naloga(
    "3", ["mnozice", "verjetnostni_racun", "zaporedja_vrste"], 11,
    r"Naloga 3 je izbirna (izberete nalogo 3 ali 4). Množica \(A_n = \{2, 5, 8, 11, \ldots, 3n - 1\} = \{3k - 1;\ 1 \le k \le n\}\) ima \(n\) elementov."
    r"<br>3.1. Naj bo \(n = 6\). Koliko je vseh preslikav iz množice \(A_6\) v množico \(A_6\)? Koliko je med njimi bijektivnih preslikav? (2 točki)"
    r"<br>3.2. Za kateri \(n\) ima množica \(A_n\) 128 podmnožic? (2 točki)"
    r"<br>3.3. Za kateri \(n\) ima množica \(A_n\) petkrat več podmnožic s tremi elementi kakor podmnožic z dvema elementoma? (3 točke)"
    r"<br>3.4. Dokažite z matematično (popolno) indukcijo, da je vsota vseh elementov množice \(A_n\) enaka \(\dfrac{n(3n + 1)}{2}\). (4 točke)",
    r"3.1. 46656 preslikav, 720 bijekcij &nbsp; 3.2. \(n = 7\) &nbsp; 3.3. \(n = 17\)",
    [
        "## 3.1",
        ("!6<sup>6</sup> = 46656", "Vsak od 6 elementov ima 6 možnih slik."),
        ("!6! = 720", ""),
        "## 3.2",
        ("!2<sup>n</sup> = 128  ⇒  n = 7", ""),
        "## 3.3",
        (BINOM("n", 3) + " = 5" + BINOM("n", 2) + "  ⇒  " + U("n − 2", "3") + " = 5", ""),
        ("!n = 17", ""),
        "## 3.4",
        ("n = 1: s<sub>1</sub> = 2 = " + U("1 · 4", "2"), "Baza indukcije."),
        ("s<sub>n+1</sub> = s<sub>n</sub> + a<sub>n+1</sub> = " + U("n(3n + 1)", "2") + " + 3n + 2 = " + U("3n<sup>2</sup> + 7n + 4", "2"), "Indukcijska predpostavka."),
        ("!= " + U("(n + 1)(3(n + 1) + 1)", "2"), "(n + 1)(3n + 4) = 3n² + 7n + 4."),
    ],
)


def _vr4(X, Y):
    return (f'<circle cx="{X(0):.1f}" cy="{Y(0):.1f}" r="{X(3) - X(0):.1f}" fill="none" stroke="{MODRA}" stroke-width="2"/>'
            + f'<circle cx="{X(3):.1f}" cy="{Y(0):.1f}" r="3.5" fill="none" stroke="{MODRA}" stroke-width="1.5"/>')


vr2n4 = naloga(
    "4", "stevilske_mnozice", 11,
    r"Naloga 4 je izbirna (izberete nalogo 3 ali 4). Števili \(z\) in \(w\) sta kompleksni števili."
    r"<br>4.1. Naj bo \(z = 3 + 2\mathrm{i}\) in \(w = \dfrac{z + 3}{z - 3}\). Izračunajte \(\mathrm{Re}\,w\) in \(\mathrm{Im}\,w\). (3 točke)"
    r"<br>4.2. Naj bo \(z = 3 + y\mathrm{i}\). Izračunajte, za katera realna števila \(y\) je \(\left|\dfrac{z + 3}{z - 3}\right| = \sqrt{5}\). (3 točke)"
    r"<br>4.3. V kompleksni ravnini narišite množico vseh kompleksnih števil \(z = x + y\mathrm{i}\), za katera je \(w = \dfrac{z + 3}{z - 3}\) čisto imaginarno število. (5 točk)",
    r"4.1. \(\mathrm{Re}\,w = 1\), \(\mathrm{Im}\,w = -3\) &nbsp; 4.2. \(y = \pm 3\) &nbsp; 4.3. krožnica \(x^2 + y^2 = 9\) brez točke \((3, 0)\)",
    [
        "## 4.1",
        ("w = " + U("6 + 2i", "2i") + " = " + U("(6 + 2i)(−i)", "2") + " = 1 − 3i", ""),
        ("!Re w = 1,  Im w = −3", ""),
        "## 4.2",
        ("|" + U("6 + yi", "yi") + "| = " + U(K("36 + y<sup>2</sup>"), "|y|") + " = " + K("5"), ""),
        ("36 + y<sup>2</sup> = 5y<sup>2</sup>  ⇒  y<sup>2</sup> = 9", ""),
        ("!y = ±3", ""),
        "## 4.3",
        ("w = " + U("(x + 3) + yi", "(x − 3) + yi") + " = " + U("(x<sup>2</sup> + y<sup>2</sup> − 9) − 6yi", "(x − 3)<sup>2</sup> + y<sup>2</sup>"), "Razširimo s konjugirano vrednostjo imenovalca."),
        ("Re w = 0  ⇒  x<sup>2</sup> + y<sup>2</sup> = 9", ""),
        ("!krožnica x<sup>2</sup> + y<sup>2</sup> = 9 brez točke (3, 0)", "Za z = 3 izraz w ni definiran."),
        ("@slika", mreza((-4, 4), (-4, 4), _vr4, sirina=220)),
    ],
)

POLE = [
    ("osnovna", 1, POLA1),
    ("visja", 1, POLA1),
    ("visja", 2, [vr2n1, vr2n2, vr2n3, vr2n4]),
]
