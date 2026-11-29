# Jesenski rok 2015, prave pole RIC: M152-401-1-1 (osnovna), M152-402-1-1 in M152-402-1-2 (višja)
# Stara oblika mature: obe ravni imata enako izpitno polo 1 (12 nalog, 80 točk), višja raven še polo 2 (4 naloge, 40 točk).
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M152-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, MEJA, LIM, BINOM, SISTEM, naloga, tabela, mreza, krivulja, tocka, svg, MODRA, RDECA
from slike import krivulja_omejena, crta, poligon, stevilska_premica

LETO, ROK = 2015, "jesenski"
RIC = {
}
FUN = "/views/matematika/snov/funkcije/"

# =================================================================== IZPITNA POLA 1 (obe ravni)
p1n1 = naloga(
    "1", "mnozice", 5,
    r"Dana sta intervala \(A = [-2, 3)\) in \(B = [1, 5]\)."
    r"<br>1.1. Množici \(A\) in \(B\) ponazorite na številski premici. (2)"
    r"<br>1.2. Zapišite intervale \(A \cup B\), \(A \cap B\) in \(A \setminus B\). (3)",
    r"\(A \cup B = [-2, 5]\), \(A \cap B = [1, 3)\), \(A \setminus B = [-2, 1)\)",
    [
        "## 1.1",
        ("@slika", stevilska_premica([(-2, 3, True, False, MODRA)], -3, 6)),
        ("@slika", stevilska_premica([(1, 5, True, True, RDECA)], -3, 6)),
        "## 1.2",
        ("!A ∪ B = [−2, 5]", ""),
        ("!A ∩ B = [1, 3)", ""),
        ("!A \\ B = [−2, 1)", "Iz A odstranimo števila, ki so v B (od 1 naprej)."),
    ],
)


def _pravokotni(tocke, napisi, kot_pravi):
    x, y = kot_pravi
    d = poligon(tocke, napisi, sirina=170, visina=150)
    return d.replace("</svg>", f'<rect x="{x}" y="{y}" width="8" height="8" fill="none" stroke="currentColor"/></svg>')


p1n2 = naloga(
    "2", "geometrijski_liki_telesa", 6,
    r"Izračunajte neznane količine \(\alpha\), \(x\) in \(y\). Rezultate zaokrožite na eno decimalno mesto natančno."
    r"<br>2.1. Pravokotni trikotnik s katetama 9 in 5; \(\alpha\) je kot, ki leži nasproti katete 5. \(\alpha = \)? (2)"
    + _pravokotni([(40, 20), (40, 130), (100, 130)], [(26, 80, "9"), (66, 145, "5"), (44, 40, "α")], (40, 122))
    + r"<br>2.2. Pravokotni trikotnik s hipotenuzo \(x\), kotom 65° in kateto 5, ki leži nasproti kota 65°. \(x = \)? (2)"
    + poligon([(20, 110), (140, 30), (60, 130)], [(70, 60, "x"), (104, 90, "5"), (28, 112, "65°")], sirina=170, visina=150)
    + r"<br>2.3. Trikotnik s stranicama 6 in 7, ki oklepata kot 70°; \(y\) je tretja stranica. \(y = \)? (2)"
    + poligon([(20, 120), (140, 120), (140, 20)], [(60, 60, "y"), (74, 136, "6"), (146, 74, "7"), (112, 114, "70°")], sirina=170, visina=150),
    r"\(\alpha \approx 29{,}1^\circ\), \(x \approx 5{,}5\), \(y \approx 7{,}5\)",
    [
        ("!tan α = " + U("5", "9") + "  ⇒  α ≈ 29,1°", ""),
        ("!sin 65° = " + U("5", "x") + "  ⇒  x = " + U("5", "sin 65°") + " ≈ 5,5", ""),
        ("!y<sup>2</sup> = 6<sup>2</sup> + 7<sup>2</sup> − 2 · 6 · 7 · cos 70°  ⇒  y ≈ 7,5", "Kosinusni izrek."),
    ],
)

p1n3 = naloga(
    "3", "zaporedja_vrste", 8,
    r"Dani sta števili \(a_1 = 3\) in \(a_2 = 6\)."
    r"<br>3.1. Števili \(a_1\) in \(a_2\) sta prva dva člena aritmetičnega zaporedja. Zapišite peti člen tega zaporedja in izračunajte vsoto prvih sto členov. (4)"
    r"<br>3.2. Števili \(a_1\) in \(a_2\) sta prva dva člena geometrijskega zaporedja. Zapišite četrti člen tega zaporedja in izračunajte vsoto prvih petnajst členov. (4)",
    r"3.1. \(a_5 = 15\), \(s_{100} = 15150\) &nbsp; 3.2. \(a_4 = 24\), \(s_{15} = 98301\)",
    [
        "## 3.1",
        ("d = 3", ""),
        ("!a<sub>5</sub> = 3 + 4 · 3 = 15", ""),
        ("!s<sub>100</sub> = " + U("100", "2") + "(2 · 3 + 99 · 3) = 15150", ""),
        "## 3.2",
        ("q = 2", ""),
        ("!a<sub>4</sub> = 3 · 2<sup>3</sup> = 24", ""),
        ("!s<sub>15</sub> = 3 · " + U("2<sup>15</sup> − 1", "2 − 1") + " = 98301", ""),
    ],
)

p1n4 = naloga(
    "4", ["funkcije", "algebrski_izrazi_enacbe_neenacbe"], 7,
    r"Rešite enačbi brez uporabe računala."
    r"<br>4.1. \(2^{x-1} + 3 \cdot 2^x = \dfrac{7}{8}\) (3)"
    r"<br>4.2. \(\log(x + 2) = 1 - \log x\) (4)",
    r"4.1. \(x = -2\) &nbsp; 4.2. \(x = -1 + \sqrt{11}\)",
    [
        "## 4.1",
        ("2<sup>x−1</sup>(1 + 6) = " + U("7", "8"), "3 · 2ˣ = 6 · 2ˣ⁻¹."),
        ("2<sup>x−1</sup> = " + U("1", "8") + " = 2<sup>−3</sup>", ""),
        ("!x = −2", ""),
        "## 4.2",
        ("log(x(x + 2)) = 1  ⇒  x<sup>2</sup> + 2x − 10 = 0", ""),
        ("x<sub>1,2</sub> = −1 ± " + K("11"), ""),
        ("!x = −1 + " + K("11"), "Rešitev −1 − √11 je negativna, log x pa zanjo ni definiran."),
    ],
    snov=FUN + "logaritemska_razlaga.html",
)

p1n5 = naloga(
    "5", "funkcije", 8,
    r"Poenostavite izraza."
    r"<br>5.1. \(\dfrac{\cos(2x) - 1}{\sin(2x)}\) (4)"
    r"<br>5.2. \(\cos(x + 30^\circ) - \sin(x - 60^\circ) + \sin(180^\circ - x)\) (4)",
    r"5.1. \(-\tan x\) &nbsp; 5.2. \(\sqrt{3}\cos x\)",
    [
        "## 5.1",
        (U("cos<sup>2</sup> x − sin<sup>2</sup> x − (sin<sup>2</sup> x + cos<sup>2</sup> x)", "2 sin x cos x") + " = " + U("−2 sin<sup>2</sup> x", "2 sin x cos x"), ""),
        ("!= −tan x", ""),
        "## 5.2",
        ("cos(x + 30°) = " + U(K("3"), "2") + "cos x − " + U("1", "2") + "sin x", "Adicijski izrek."),
        ("sin(x − 60°) = " + U("1", "2") + "sin x − " + U(K("3"), "2") + "cos x,  sin(180° − x) = sin x", ""),
        ("!" + U(K("3"), "2") + "cos x − " + U("1", "2") + "sin x − " + U("1", "2") + "sin x + " + U(K("3"), "2") + "cos x + sin x = " + K("3") + " cos x", ""),
    ],
    snov=FUN + "kotne_razlaga.html",
)

p1n6 = naloga(
    "6", "vektorji_ravnina_prostor", 7,
    r"V trirazsežnem prostoru sta dani točki \(A(3, -2, 1)\) in \(B(-3, 1, 7)\)."
    r"<br>6.1. Izračunajte koordinate točke \(M\), da velja \(\overrightarrow{AM} = 2 \cdot \overrightarrow{AB}\). (3)"
    r"<br>6.2. Dan je vektor \(\vec{b} = (x + 1, 2, -4x)\). Izračunajte realno število \(x\), da bo vektor \(\vec{b}\) pravokoten na krajevni vektor \(\vec{r}_A\) točke \(A\). (4)",
    r"6.1. \(M(-9, 4, 13)\) &nbsp; 6.2. \(x = -1\)",
    [
        "## 6.1",
        ("AB⃗ = (−6, 3, 6)", ""),
        ("!r⃗<sub>M</sub> = r⃗<sub>A</sub> + 2AB⃗ = (3, −2, 1) + (−12, 6, 12) = (−9, 4, 13)", ""),
        "## 6.2",
        ("b⃗ · r⃗<sub>A</sub> = 3(x + 1) − 4 − 4x = 0", ""),
        ("!x = −1", ""),
    ],
)


def _p1n7(X, Y):
    return (krivulja_omejena(X, Y, lambda x: (x - 1) / (2 * x + 1), -5, 5, -4, 4) + crta(X, Y, -0.5, -4, -0.5, 4, "currentColor", crtkano=True, debelina=1)
            + crta(X, Y, -5, 0.5, 5, 0.5, "currentColor", crtkano=True, debelina=1) + tocka(X, Y, 1, 0, "", 0, 0) + tocka(X, Y, 0, -1, "", 0, 0))


p1n7 = naloga(
    "7", ["funkcije", "diferencialni_racun"], 8,
    r"V dani koordinatni sistem narišite graf funkcije \(f\), ki je dana s predpisom \(f(x) = \dfrac{x - 1}{2x + 1}\). Zapišite presečišči grafa s koordinatnima osema in enačbi navpične in vodoravne asimptote. Računsko dokažite, da funkcija \(f\) nima stacionarnih točk.",
    r"\((1, 0)\), \((0, -1)\), \(x = -\frac{1}{2}\), \(y = \frac{1}{2}\), \(f'(x) = \dfrac{3}{(2x + 1)^2} \ne 0\)",
    [
        ("!presečišči: (1, 0) in (0, −1)", "Ničla x = 1; začetna vrednost f(0) = −1."),
        ("!asimptoti: x = −" + U("1", "2") + ",  y = " + U("1", "2"), "Pol je ničla imenovalca; vodoravna asimptota je razmerje vodilnih koeficientov."),
        ("@slika", mreza((-5, 5), (-4, 4), _p1n7, sirina=260)),
        ("f′(x) = " + U("(2x + 1) − 2(x − 1)", "(2x + 1)<sup>2</sup>") + " = " + U("3", "(2x + 1)<sup>2</sup>"), ""),
        ("!f′(x) ≠ 0 za vsak x ∈ D<sub>f</sub>", "Števec odvoda je konstanta 3, zato f nima stacionarnih točk."),
    ],
    snov=FUN + "racionalna_razlaga.html",
)

p1n8 = naloga(
    "8", "verjetnostni_racun", 7,
    r"Na izbiro imamo črke I, D, E, J in A."
    r"<br>8.1. Koliko različnih besed, v katerih vsaka črka nastopi natanko enkrat, lahko zapišemo? (2)"
    r"<br>8.2. Koliko različnih besed z dvema črkama lahko sestavimo iz danih črk, če se črke ne smejo ponavljati? (2)"
    r"<br>8.3. Iz danih črk naključno izberemo natanko tri črke (črke se ne ponavljajo). Kolikšna je verjetnost, da smo izbrali vse tri samoglasnike? (3)",
    r"8.1. 120 &nbsp; 8.2. 20 &nbsp; 8.3. \(\dfrac{1}{10}\)",
    [
        ("!5! = 120", "Permutacije petih črk."),
        ("!5 · 4 = 20", "Variacije brez ponavljanja."),
        ("n = " + BINOM(5, 3) + " = 10,  m = 1", "Samoglasniki so I, E in A."),
        ("!P = " + U("1", "10"), ""),
    ],
)

p1n9 = naloga(
    "9", "algebrski_izrazi_enacbe_neenacbe", 5,
    r"Rešite neenačbo \(2x^2(x - 1) < 3x - x^2\).",
    r"\(x \in (-\infty, -1) \cup \left(0, \dfrac{3}{2}\right)\)",
    [
        ("2x<sup>3</sup> − x<sup>2</sup> − 3x < 0", ""),
        ("x(2x − 3)(x + 1) < 0", "Ničle: −1, 0 in 3/2."),
        ("!x ∈ (−∞, −1) ∪ (0, " + U("3", "2") + ")", "Polinom tretje stopnje s pozitivnim vodilnim koeficientom je negativen levo od −1 in med 0 in 3/2."),
    ],
)


def _p1n10(X, Y):
    r = 2.5
    def odsek(cx, cy, p1, p2):
        return f'M{X(p1[0]):.1f},{Y(p1[1]):.1f} A{X(r) - X(0):.1f},{X(r) - X(0):.1f} 0 0,1 {X(p2[0]):.1f},{Y(p2[1]):.1f} Z'
    return (f'<path d="{odsek(2, -1.5, (0, 0), (4, 0))}" fill="{MODRA}" fill-opacity="0.3"/>'
            + f'<path d="{odsek(2, -1.5, (0, -3), (0, 0))}" fill="{MODRA}" fill-opacity="0.3"/>'
            + f'<circle cx="{X(2):.1f}" cy="{Y(-1.5):.1f}" r="{X(r) - X(0):.1f}" fill="none" stroke="currentColor" stroke-width="1.5"/>'
            + tocka(X, Y, 0, -3, "A", -14, 4) + tocka(X, Y, 4, 0, "B", 4, -5) + tocka(X, Y, 2, -1.5, "S", 5, 4))


p1n10 = naloga(
    "10", "stoznice", 6,
    r"Nalogo rešite brez uporabe računala. Na sliki je krožnica, dana z enačbo \(x^2 + y^2 - 4x + 3y = 0\). Točki \(A\) in \(B\) sta presečišči krožnice z ordinatno in abscisno osjo (različni od izhodišča). Osenčena sta odseka, ki ju od kroga odrežeta koordinatni osi."
    + mreza((-1, 5), (-4.5, 1.5), _p1n10, sirina=220)
    + r"10.1. Zapišite točki \(A\) in \(B\) s koordinatami. (2)"
    r"<br>10.2. Zapišite koordinati središča in polmer kroga. (2)"
    r"<br>10.3. Izračunajte ploščino osenčenega dela (oba odseka). Rezultat naj bo točen. (2)",
    r"10.1. \(A(0, -3)\), \(B(4, 0)\) &nbsp; 10.2. \(S\left(2, -\frac{3}{2}\right)\), \(r = \frac{5}{2}\) &nbsp; 10.3. \(\frac{25\pi}{8} - 6\)",
    [
        "## 10.1",
        ("!A(0, −3),  B(4, 0)", "x = 0: y² + 3y = 0; y = 0: x² − 4x = 0."),
        "## 10.2",
        ("(x − 2)<sup>2</sup> + (y + " + U("3", "2") + ")<sup>2</sup> = 4 + " + U("9", "4") + " = " + U("25", "4"), "Dopolnimo do popolnih kvadratov."),
        ("!S(2, −" + U("3", "2") + "),  r = " + U("5", "2"), ""),
        "## 10.3",
        (None, "Kot AOB je pravi, zato je AB premer (Talesov izrek). Odseka skupaj sta polkrog brez pravokotnega trikotnika OAB."),
        ("!S = " + U("πr<sup>2</sup>", "2") + " − " + U("3 · 4", "2") + " = " + U("25π", "8") + " − 6", ""),
    ],
)


def _p1n11(X, Y):
    n = 50
    zg = " ".join(f"{X(3 * i / n):.1f},{Y(3 * i / n + 2):.1f}" for i in range(n + 1))
    sp = " ".join(f"{X(3 * i / n):.1f},{Y((3 * i / n) ** 2 - 6 * i / n + 2):.1f}" for i in reversed(range(n + 1)))
    return (f'<polygon points="{zg} {sp}" fill="{MODRA}" fill-opacity="0.2"/>' + krivulja(X, Y, lambda x: x * x - 2 * x + 2, -1, 3.6)
            + krivulja(X, Y, lambda x: x + 2, -1, 4, RDECA))


p1n11 = naloga(
    "11", "integralski_racun", 7,
    r"Izračunajte ploščino lika, ki ga omejujeta krivulji \(y = x + 2\) in \(y = x^2 - 2x + 2\).",
    r"\(S = \dfrac{9}{2}\)",
    [
        ("x + 2 = x<sup>2</sup> − 2x + 2  ⇒  x<sub>1</sub> = 0,  x<sub>2</sub> = 3", ""),
        ("@slika", mreza((-1, 4), (-1, 7), _p1n11, sirina=180)),
        ("S = " + INT("3", "0") + "(3x − x<sup>2</sup>) dx = (" + U("3x<sup>2</sup>", "2") + " − " + U("x<sup>3</sup>", "3") + ")" + MEJA("3", "0"), "Premica je nad parabolo."),
        ("!S = " + U("27", "2") + " − 9 = " + U("9", "2"), ""),
    ],
)

p1n12 = naloga(
    "12", "geometrijski_liki_telesa", 6,
    r"Po vzponu na vrh Triglava (nadmorska višina 2864 m) se nam v lepem vremenu odpre čudovit razgled."
    r"<br>12.1. Pod kotom 67°11′ (merjeno od navpičnice) vidimo planinski dom Planika, ki je od vrha Triglava oddaljen 1194 m (zračna razdalja). Izračunajte nadmorsko višino planinskega doma Planika. Rezultat zaokrožite na metre. (3)"
    r"<br>12.2. Na zemljevidu, ki je narisan v merilu 1 : 50000, je razdalja med vrhom Triglava in vrhom Stola (nadmorska višina 2236 m) 50,7 cm. Na meter natančno izračunajte, koliko sta vrh Triglava in vrh Stola oddaljena drug od drugega v naravi. (3)",
    r"12.1. 2401 m &nbsp; 12.2. približno 25358 m",
    [
        "## 12.1",
        ("h<sub>1</sub> = 1194 · cos 67°11′ ≈ 463 m", "Višinska razlika je priležna kateta ob kotu, merjenem od navpičnice."),
        ("!h = 2864 − 463 = 2401 m", ""),
        "## 12.2",
        ("50,7 cm · 50000 = 2535000 cm = 25350 m", "Vodoravna razdalja."),
        ("2864 − 2236 = 628 m", "Višinska razlika."),
        ("!d = " + K("25350<sup>2</sup> + 628<sup>2</sup>") + " ≈ 25358 m", "Pitagorov izrek."),
    ],
)

POLA1 = [p1n1, p1n2, p1n3, p1n4, p1n5, p1n6, p1n7, p1n8, p1n9, p1n10, p1n11, p1n12]

# =================================================================== IZPITNA POLA 2 (višja raven)


def _vr1(X, Y):
    n = 60
    a = math.pi / 3
    pts = " ".join(f"{X(a * i / n):.1f},{Y(2 * (a * i / n) * math.sin(3 * a * i / n)):.1f}" for i in range(n + 1))
    return f'<polygon points="{pts}" fill="{MODRA}" fill-opacity="0.25"/>' + krivulja_omejena(X, Y, lambda x: 2 * x * math.sin(3 * x), -0.5, 1.5, -1.5, 1.5)


vr2n1 = naloga(
    "1", ["funkcije", "diferencialni_racun", "integralski_racun"], 14,
    r"Naloga 1 je obvezna. Dana je funkcija s predpisom \(f(x) = 2x\sin(3x)\)."
    r"<br>1.1. Izračunajte ničle funkcije \(f\). (3 točke)"
    r"<br>1.2. Zapišite enačbo tangente na graf funkcije \(f\) v točki \(A\) z absciso \(x = \dfrac{\pi}{6}\). (4 točke)"
    r"<br>1.3. Osenčeno območje na sliki je omejeno s krivuljo \(y = 2x\sin(3x)\) in abscisno osjo na intervalu \(\left[0, \dfrac{\pi}{3}\right]\). Izračunajte natančno vrednost ploščine osenčenega območja. (7 točk)"
    + mreza((-0.5, 1.5), (-1.5, 1.5), _vr1, sirina=240, korak=0.5),
    r"1.1. \(x = \dfrac{k\pi}{3}\), \(k \in \mathbb{Z}\) &nbsp; 1.2. \(y = 2x\) &nbsp; 1.3. \(S = \dfrac{2\pi}{9}\)",
    [
        "## 1.1",
        ("2x = 0  ali  sin(3x) = 0", ""),
        ("!x = " + U("kπ", "3") + ",  k ∈ ℤ", "x = 0 je zajet pri k = 0."),
        "## 1.2",
        ("f(" + U("π", "6") + ") = " + U("π", "3") + " · sin " + U("π", "2") + " = " + U("π", "3"), ""),
        ("f′(x) = 2 sin(3x) + 6x cos(3x)  ⇒  k = f′(" + U("π", "6") + ") = 2", ""),
        ("!y = 2x", "y − π/3 = 2(x − π/6)."),
        "## 1.3",
        ("∫ 2x sin(3x) dx = −" + U("2", "3") + "x cos(3x) + " + U("2", "9") + " sin(3x) + C", "Integracija po delih: u = 2x, dv = sin(3x) dx."),
        ("S = (−" + U("2", "3") + " · " + U("π", "3") + " · cos π + " + U("2", "9") + " sin π) − 0", ""),
        ("!S = " + U("2π", "9"), ""),
    ],
)


def _vr2(X, Y):
    cx, cy, r = -2, 3, 3
    R = X(r) - X(0)
    t = math.sqrt(r * r - (3 / math.sqrt(2)) ** 2)
    m = (cx + 1.5, cy - 1.5)  # pravokotna projekcija središča na premico
    u = (1 / math.sqrt(2), 1 / math.sqrt(2))
    a = (m[0] - t * u[0], m[1] - t * u[1])
    b = (m[0] + t * u[0], m[1] + t * u[1])
    d = f'M{X(a[0]):.1f},{Y(a[1]):.1f} A{R:.1f},{R:.1f} 0 1,1 {X(b[0]):.1f},{Y(b[1]):.1f} Z'
    return (f'<path d="{d}" fill="{MODRA}" fill-opacity="0.25" stroke="{MODRA}" stroke-width="1.5"/>'
            + f'<circle cx="{X(cx):.1f}" cy="{Y(cy):.1f}" r="{R:.1f}" fill="none" stroke="currentColor" stroke-dasharray="4 3"/>'
            + crta(X, Y, -6, -4, 2, 4, RDECA) + tocka(X, Y, cx, cy, "z₁", 5, -4))


vr2n2 = naloga(
    "2", "stevilske_mnozice", 14,
    r"Naloga 2 je obvezna. V množici kompleksnih števil je dano število \(z_1 = -2 + 3\mathrm{i}\)."
    r"<br>2.1. Za katera kompleksna števila \(u = x + y\mathrm{i}\); \(x, y \in \mathbb{R}\), velja \(|z_1 - \mathrm{Re}(u)| = \sqrt{10}\) in \(u \cdot \overline{u} = 13\)? (6 točk)"
    r"<br>2.2. Dana je enačba \(x^3 + ax^2 + bx + c = 0\); \(a, b, c \in \mathbb{R}\). Izračunajte koeficiente \(a\), \(b\) in \(c\), da bosta števili \(z_1 = -2 + 3\mathrm{i}\) in \(z_2 = 1\) rešitvi te enačbe. (4 točke)"
    r"<br>2.3. V kompleksni ravnini narišite množico kompleksnih števil \(A = \{w \in \mathbb{C};\ (|w - z_1| \le 3) \land (\mathrm{Im}(w) \ge \mathrm{Re}(w) + 2)\}\). Izračunajte ploščino območja \(A\). Rezultat naj bo točen. (4 točke)",
    r"2.1. \(u = -1 \pm 2\sqrt{3}\,\mathrm{i}\), \(u = -3 \pm 2\mathrm{i}\) &nbsp; 2.2. \(a = 3\), \(b = 9\), \(c = -13\) &nbsp; 2.3. \(S = \dfrac{9(3\pi + 2)}{4}\)",
    [
        "## 2.1",
        ("|(−2 − x) + 3i| = " + K("(x + 2)<sup>2</sup> + 9") + " = " + K("10") + "  ⇒  x + 2 = ±1", ""),
        ("x<sub>1</sub> = −1,  x<sub>2</sub> = −3", ""),
        ("u · ū = x<sup>2</sup> + y<sup>2</sup> = 13", ""),
        ("!u = −1 ± 2" + K("3") + "i,  u = −3 ± 2i", ""),
        "## 2.2",
        (None, "Koeficienti so realni, zato je rešitev tudi konjugirano število −2 − 3i."),
        ("(x<sup>2</sup> + 4x + 13)(x − 1) = x<sup>3</sup> + 3x<sup>2</sup> + 9x − 13", ""),
        ("!a = 3,  b = 9,  c = −13", ""),
        "## 2.3",
        ("@slika", mreza((-6, 2), (-1, 7), _vr2, sirina=240)),
        ("d(z<sub>1</sub>, premica) = " + U("|−2 − 3 + 2|", K("2")) + " = " + U("3", K("2")), "Premica y = x + 2; središče kroga leži nad njo."),
        (None, "Tetiva na premici je iz središča vidna pod kotom 90° (cos(θ/2) = 1/√2). Območje A je 3/4 kroga in pravokotni trikotnik s katetama 3."),
        ("!S = " + U("3", "4") + " · 9π + " + U("9", "2") + " = " + U("9(3π + 2)", "4"), ""),
    ],
)


def _kocka():
    a, ox, oy, dx, dy = 110, 40, 170, 45, -35
    P = lambda x, y, z: (ox + x * a + y * dx, oy - z * a + y * dy)
    A, B, C, D = P(0, 0, 0), P(1, 0, 0), P(1, 1, 0), P(0, 1, 0)
    E, F, G, H = P(0, 0, 1), P(1, 0, 1), P(1, 1, 1), P(0, 1, 1)
    Pm, S = P(0, 0.5, 0), P(0.5, 0.5, 1)
    L = lambda p, q, extra="": f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="currentColor" stroke-width="1.3"{extra}/>'
    dash = ' stroke-dasharray="5 4"'
    d = [L(A, B), L(B, C), L(C, D, dash), L(D, A, dash), L(E, F), L(F, G), L(G, H), L(H, E), L(A, E), L(B, F), L(C, G), L(D, H, dash),
         L(E, G, dash), L(F, H, dash),
         f'<line x1="{B[0]:.1f}" y1="{B[1]:.1f}" x2="{S[0]:.1f}" y2="{S[1]:.1f}" stroke="{MODRA}" stroke-width="2"/>',
         f'<line x1="{C[0]:.1f}" y1="{C[1]:.1f}" x2="{Pm[0]:.1f}" y2="{Pm[1]:.1f}" stroke="{RDECA}" stroke-width="2"/>']
    for p, t, ddx, ddy in ((A, "A", -12, 12), (B, "B", 4, 12), (C, "C", 5, 4), (D, "D", -12, -2), (E, "E", -12, 0), (F, "F", 4, 12),
                           (G, "G", 5, 0), (H, "H", -12, -2), (Pm, "P", -12, 2), (S, "S", 4, -4)):
        d.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="2.2" fill="currentColor"/><text x="{p[0] + ddx:.1f}" y="{p[1] + ddy:.1f}" font-size="12" font-style="italic" fill="currentColor">{t}</text>')
    return svg(230, 200, "".join(d), "Kocka ABCDEFGH")


vr2n3 = naloga(
    "3", ["vektorji_ravnina_prostor", "geometrijski_liki_telesa"], 12,
    r"Naloga 3 je izbirna (izberete nalogo 3 ali 4). Dana je kocka \(ABCDEFGH\) z robom \(a\). Točka \(P\) je razpolovišče daljice \(AD\), točka \(S\) pa presečišče diagonal kvadrata \(EFGH\). Rešite naloge:"
    + _kocka()
    + r"3.1. Z baznimi vektorji \(\overrightarrow{AB} = \vec{a}\), \(\overrightarrow{AD} = \vec{b}\) in \(\overrightarrow{AE} = \vec{c}\) izrazite vektorja \(\overrightarrow{BS}\) in \(\overrightarrow{CP}\), izračunajte skalarni produkt \(\overrightarrow{BS} \cdot \overrightarrow{CP}\) ter kot med vektorjema \(\overrightarrow{BS}\) in \(\overrightarrow{CP}\). (5 točk)"
    r"<br>3.2. Točke \(D\), \(P\) in \(F\) so oglišča trikotnika \(DPF\). Izračunajte velikost največjega notranjega kota tega trikotnika. (4 točke)"
    r"<br>3.3. Kocki včrtamo kroglo. Za koliko odstotkov je prostornina včrtane krogle manjša od prostornine kocke? Zapišite odgovor. (3 točke)",
    r"3.1. \(\overrightarrow{BS} = -\frac{1}{2}\vec{a} + \frac{1}{2}\vec{b} + \vec{c}\), \(\overrightarrow{CP} = -\vec{a} - \frac{1}{2}\vec{b}\), produkt \(\frac{a^2}{4}\), kot \(\approx 79{,}48^\circ\) &nbsp; 3.2. \(\approx 109{,}47^\circ\) &nbsp; 3.3. za približno 48 %",
    [
        "## 3.1",
        ("!BS⃗ = −" + U("1", "2") + "a⃗ + " + U("1", "2") + "b⃗ + c⃗,  CP⃗ = −a⃗ − " + U("1", "2") + "b⃗", ""),
        ("!BS⃗ · CP⃗ = " + U("1", "2") + "a<sup>2</sup> − " + U("1", "4") + "a<sup>2</sup> = " + U("a<sup>2</sup>", "4"), "Bazni vektorji so paroma pravokotni in dolgi a."),
        ("|BS⃗| = " + U("a" + K("6"), "2") + ",  |CP⃗| = " + U("a" + K("5"), "2"), ""),
        ("cos φ = " + U("a<sup>2</sup>/4", "a<sup>2</sup>" + K("30") + "/4") + " = " + U("1", K("30")), ""),
        ("!φ ≈ 79,48°", ""),
        "## 3.2",
        ("|DP| = " + U("a", "2") + ",  |PF| = " + U("3a", "2") + ",  |DF| = a" + K("3"), "Največji kot leži nasproti najdaljše stranice DF, torej pri P."),
        ("cos φ<sub>P</sub> = " + U("a<sup>2</sup>/4 + 9a<sup>2</sup>/4 − 3a<sup>2</sup>", "2 · a/2 · 3a/2") + " = −" + U("1", "3"), "Kosinusni izrek."),
        ("!φ<sub>P</sub> ≈ 109,47°", ""),
        "## 3.3",
        ("V<sub>krogle</sub> = " + U("4", "3") + "π(" + U("a", "2") + ")<sup>3</sup> = " + U("πa<sup>3</sup>", "6"), ""),
        (U("V<sub>krogle</sub>", "V<sub>kocke</sub>") + " = " + U("π", "6") + " ≈ 0,524", ""),
        ("!Prostornina krogle je za približno 48 % manjša od prostornine kocke.", ""),
    ],
)


def _vr4(X, Y):
    pts = " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in ((1, 1), (5, 1), (7, 7), (1, 5)))
    return (f'<polygon points="{pts}" fill="{MODRA}" fill-opacity="0.12" stroke="{MODRA}" stroke-width="1.5"/>'
            + f'<circle cx="{X(3):.1f}" cy="{Y(5):.1f}" r="{X(math.sqrt(20)) - X(0):.1f}" fill="none" stroke="{RDECA}" stroke-width="1.5"/>'
            + crta(X, Y, 1, 1, 7, 7, "currentColor", crtkano=True, debelina=1) + crta(X, Y, 5, 1, 1, 5, "currentColor", crtkano=True, debelina=1)
            + tocka(X, Y, 1, 1, "A", -12, 12) + tocka(X, Y, 5, 1, "B", 4, 12) + tocka(X, Y, 7, 7, "C", 5, -4) + tocka(X, Y, 1, 5, "D", -14, -2)
            + tocka(X, Y, 3, 5, "S", 4, -4))


vr2n4 = naloga(
    "4", ["stoznice", "geometrijski_liki_telesa", "diferencialni_racun"], 12,
    r"Naloga 4 je izbirna (izberete nalogo 3 ali 4). V ravnini so dane točke \(A(1, 1)\), \(B(5, 1)\) in \(C(7, 7)\). Z zrcaljenjem točke \(B\) čez premico \(y = x\) dobimo točko \(D\)."
    r"<br>4.1. V koordinatni sistem narišite točke \(A\), \(B\), \(C\) in \(D\) ter zapišite enačbo trikotniku \(ABC\) očrtane krožnice. (4 točke)"
    r"<br>4.2. Izračunajte ploščino štirikotnika \(ABCD\). (2 točki)"
    r"<br>4.3. Trikotnik \(ABC\) zavrtimo za 360° okrog stranice \(AC\). Tako dobimo geometrijsko telo \(G\). Dokažite, da je prostornina telesa \(G\) enaka \(V = \dfrac{\pi e f^2}{12}\), pri čemer sta \(e = |AC|\) in \(f = |BD|\). (2 točki)"
    r"<br>4.4. Izračunajte absciso točke \(T\) na osi \(x\), tako da bo vsota kvadratov razdalj od točke \(T\) do točke \(A\) in od točke \(T\) do točke \(C\) minimalna. (4 točke)",
    r"4.1. \(D(1, 5)\), \((x - 3)^2 + (y - 5)^2 = 20\) &nbsp; 4.2. 24 &nbsp; 4.4. \(x = 4\)",
    [
        "## 4.1",
        ("D(1, 5)", "Zrcaljenje čez y = x zamenja koordinati."),
        ("@slika", mreza((-1, 9), (-1, 10), _vr4, sirina=240)),
        ("(x − p)<sup>2</sup> + (y − q)<sup>2</sup> = r<sup>2</sup> skozi A, B, C  ⇒  p = 3,  q = 5", "Središče leži na simetrali AB (x = 3) in je enako oddaljeno od A in C."),
        ("!(x − 3)<sup>2</sup> + (y − 5)<sup>2</sup> = 20", ""),
        "## 4.2",
        ("e = |AC| = 6" + K("2") + ",  f = |BD| = 4" + K("2") + ",  AC ⊥ BD", "ABCD je deltoid s simetralo AC."),
        ("!S = " + U("e · f", "2") + " = " + U("6" + K("2") + " · 4" + K("2"), "2") + " = 24", ""),
        "## 4.3",
        (None, "Nastaneta dva stožca s skupno osnovno ploskvijo polmera f/2 (razdalja B do AC); višini e₁ in e₂ se seštejeta v e."),
        ("!V = " + U("π(f/2)<sup>2</sup>e<sub>1</sub>", "3") + " + " + U("π(f/2)<sup>2</sup>e<sub>2</sub>", "3") + " = " + U("πf<sup>2</sup>(e<sub>1</sub> + e<sub>2</sub>)", "12") + " = " + U("πef<sup>2</sup>", "12"), ""),
        "## 4.4",
        ("g(x) = (x − 1)<sup>2</sup> + 1 + (7 − x)<sup>2</sup> + 49 = 2x<sup>2</sup> − 16x + 100", "T(x, 0)."),
        ("g′(x) = 4x − 16 = 0", ""),
        ("!x = 4", ""),
    ],
)

POLE = [
    ("osnovna", 1, POLA1),
    ("visja", 1, POLA1),
    ("visja", 2, [vr2n1, vr2n2, vr2n3, vr2n4]),
]
