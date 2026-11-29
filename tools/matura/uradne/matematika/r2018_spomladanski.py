# Spomladanski rok 2018, prave pole RIC: M181-401-1-1 (osnovna), M181-402-1-1 in M181-402-1-2 (višja)
# Stara oblika mature: obe ravni imata enako izpitno polo 1 (12 nalog, 80 točk), višja raven še polo 2 (4 naloge, 40 točk).
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M181-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, MEJA, LIM, BINOM, SISTEM, naloga, tabela, mreza, krivulja, tocka, svg, MODRA, RDECA
from slike import krivulja_omejena, crta, puscica

LETO, ROK = 2018, "spomladanski"
RIC = {
}
FUN = "/views/matematika/snov/funkcije/"

# =================================================================== IZPITNA POLA 1 (obe ravni)
p1n1 = naloga(
    "1", "stevilske_mnozice", 6,
    r"V spodnji preglednici so dane izjave. Ugotovite njihove logične vrednosti in v razdelku Vrednost izjave obkrožite 1, če je izjava resnična (pravilna), ali 0, če je izjava neresnična (nepravilna). Glejte rešeni primer v prvi vrstici."
    + tabela(["Izjava", "Vrednost izjave"], [[r"Za vsak \(a \in \mathbb{R}\) velja \((-a^2)^3 = a^6\).", "0 (rešeni primer)"],
                                             [r"Števili 8 in 15 sta tuji si števili.", "1 &nbsp; 0"],
                                             [r"Število \((2^{10} + 2^{11})\) je večkratnik števila 3.", "1 &nbsp; 0"],
                                             [r"Za vsak \(a \in \mathbb{R}\) velja \(|a| = a\).", "1 &nbsp; 0"],
                                             [r"\(\mathrm{i}^{2018} = 1\)", "1 &nbsp; 0"],
                                             [r"Za poljubni števili \(a, b \in \mathbb{R}\) velja \((a + b)^3 = a^3 + b^3\).", "1 &nbsp; 0"],
                                             [r"Obstajata števili \(a, b \in \mathbb{R}\), da velja \((a + b)^3 = a^3 + b^3\).", "1 &nbsp; 0"]]),
    r"1, 1, 0, 0, 0, 1",
    [
        ("!8 in 15: 1", "D(8, 15) = 1, ker je 8 = 2<sup>3</sup> in 15 = 3 · 5."),
        ("!2<sup>10</sup> + 2<sup>11</sup> = 2<sup>10</sup>(1 + 2) = 3 · 2<sup>10</sup>: 1", ""),
        ("!|a| = a za vsak a: 0", "Protiprimer: |−1| = 1 ≠ −1."),
        ("!i<sup>2018</sup> = i<sup>4 · 504 + 2</sup> = i<sup>2</sup> = −1: 0", ""),
        ("!(a + b)<sup>3</sup> = a<sup>3</sup> + b<sup>3</sup> za poljubna a, b: 0", "Protiprimer: a = b = 1 da 8 ≠ 2."),
        ("!obstajata a, b: 1", "Npr. a = 0 in b poljuben: obe strani sta b<sup>3</sup>."),
    ],
)


def _paralelogram(vektor, oznake_tock=()):
    """Paralelogram ABCD (A(0, 0), B(4, 0), D(1, 4)) z vektorjema a, b in modrim vektorjem v."""
    s, L, T = 26, 22, 14
    X = lambda x: L + x * s
    Y = lambda y: T + (4 - y) * s
    A, B, C, D = (0, 0), (4, 0), (5, 4), (1, 4)
    r = (crta(X, Y, *B, *C, crtkano=True, debelina=1) + crta(X, Y, *D, *C, crtkano=True, debelina=1)
         + puscica(X, Y, *A, *B, "a⃗", 2.6, -0.6, "currentColor") + puscica(X, Y, *A, *D, "b⃗", -0.2, 2.3, "currentColor"))
    for (x, y), n, dx, dy in ((A, "A", -14, 12), (B, "B", 6, 12), (C, "C", 6, -2), (D, "D", -14, -2)):
        r += f'<text x="{X(x) + dx:.1f}" y="{Y(y) + dy:.1f}" font-size="12" font-style="italic" fill="currentColor">{n}</text>'
    for (x, y), n, dx, dy in oznake_tock:
        r += (f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="2.5" fill="currentColor"/>'
              f'<text x="{X(x) + dx:.1f}" y="{Y(y) + dy:.1f}" font-size="12" font-style="italic" fill="currentColor">{n}</text>')
    (x1, y1), (x2, y2) = vektor
    r += puscica(X, Y, x1, y1, x2, y2, "v⃗", (x1 + x2) / 2 + 0.25, (y1 + y2) / 2 + 0.1)
    return svg(190, 140, r, "Paralelogram ABCD z vektorji")


p1n2 = naloga(
    "2", "vektorji_ravnina_prostor", 5,
    r"Na vsaki od spodnjih slik so paralelogrami \(ABCD\) ter vektorji \(\vec{a}\), \(\vec{b}\) in \(\vec{v}\). Točke \(E\), \(F\) in \(G\) so razpolovišča stranic, točka \(S\) pa presečišče diagonal. Pod vsakim paralelogramom zapišite vektor \(\vec{v}\) kot linearno kombinacijo vektorjev \(\vec{a}\) in \(\vec{b}\). Glejte rešeni primer: če \(\vec{v}\) kaže od \(A\) do razpolovišča \(F\) stranice \(BC\), je \(\vec{v} = \vec{a} + \frac{1}{2}\vec{b}\)."
    r"<br>2.1. \(\vec{v} = \overrightarrow{DB}\)"
    + _paralelogram(((1, 4), (4, 0)))
    + r"<br>2.2. \(\vec{v} = \overrightarrow{CE}\), \(E\) je razpolovišče \(AB\)"
    + _paralelogram(((5, 4), (2, 0)), [((2, 0), "E", -4, 14)])
    + r"<br>2.3. \(\vec{v} = \overrightarrow{GF}\), \(G\) je razpolovišče \(DC\), \(F\) razpolovišče \(BC\)"
    + _paralelogram(((3, 4), (4.5, 2)), [((3, 4), "G", -4, -6), ((4.5, 2), "F", 6, 4)])
    + r"<br>2.4. \(\vec{v} = \overrightarrow{SB}\)"
    + _paralelogram(((2.5, 2), (4, 0)), [((2.5, 2), "S", -14, -2)])
    + r"<br>2.5. \(\vec{v} = \overrightarrow{CA}\)"
    + _paralelogram(((5, 4), (0, 0))),
    r"2.1. \(\vec{a} - \vec{b}\); 2.2. \(-\frac{1}{2}\vec{a} - \vec{b}\); 2.3. \(\frac{1}{2}\vec{a} - \frac{1}{2}\vec{b}\); 2.4. \(\frac{1}{2}\vec{a} - \frac{1}{2}\vec{b}\); 2.5. \(-\vec{a} - \vec{b}\)",
    [
        (None, "Velja AB⃗ = DC⃗ = a⃗ in AD⃗ = BC⃗ = b⃗. Vektor v⃗ zapišemo kot pot po stranicah paralelograma."),
        ("!2.1: v⃗ = DA⃗ + AB⃗ = −b⃗ + a⃗", ""),
        ("!2.2: v⃗ = CB⃗ + BE⃗ = −b⃗ − " + U("1", "2") + "a⃗", ""),
        ("!2.3: v⃗ = GC⃗ + CF⃗ = " + U("1", "2") + "a⃗ − " + U("1", "2") + "b⃗", ""),
        ("!2.4: v⃗ = " + U("1", "2") + "DB⃗ = " + U("1", "2") + "a⃗ − " + U("1", "2") + "b⃗", "Diagonali se razpolavljata."),
        ("!2.5: v⃗ = CA⃗ = −(a⃗ + b⃗) = −a⃗ − b⃗", ""),
    ],
)

p1n3 = naloga(
    "3", "zaporedja_vrste", 7,
    r"Dano je aritmetično zaporedje \(11, \dfrac{47}{4}, \dfrac{25}{2}, \ldots\) Izračunajte trinajsti člen in vsoto prvih trinajstih členov tega zaporedja. Koliko členov tega zaporedja je manjših od 1000? Zapišite odgovor.",
    r"\(a_{13} = 20\), \(s_{13} = \dfrac{403}{2}\), od 1000 je manjših 1319 členov.",
    [
        ("d = " + U("47", "4") + " − 11 = " + U("3", "4"), ""),
        ("!a<sub>13</sub> = 11 + 12 · " + U("3", "4") + " = 20", ""),
        ("!s<sub>13</sub> = " + U("13", "2") + "(11 + 20) = " + U("403", "2"), ""),
        ("11 + (n − 1) · " + U("3", "4") + " < 1000  ⇒  n − 1 < 1318,67", ""),
        ("!Od 1000 je manjših 1319 členov.", "n je naravno število, zato je n ≤ 1319."),
    ],
)


def _p1n4(X, Y):
    return krivulja_omejena(X, Y, lambda x: 2 / x, -6, 6, -6, 6) + tocka(X, Y, 0.5, 4, "T(½, 4)")


p1n4 = naloga(
    "4", ["funkcije", "diferencialni_racun"], 6,
    r"Dana je funkcija \(f\) s predpisom \(f(x) = \dfrac{2}{x}\)."
    r"<br>4.1. Narišite graf funkcije \(f\). (2)"
    r"<br>4.2. Zapišite enačbo tangente na graf funkcije \(f\) v točki z absciso \(x_0 = \dfrac{1}{2}\). (4)",
    r"4.2. \(y = -8x + 8\)",
    [
        "## 4.1",
        ("@slika", mreza((-6, 6), (-6, 6), _p1n4, sirina=260)),
        (None, "Graf je hiperbola z asimptotama x = 0 in y = 0; veji ležita v 1. in 3. kvadrantu."),
        "## 4.2",
        ("f(" + U("1", "2") + ") = 4", ""),
        ("f′(x) = −" + U("2", "x<sup>2</sup>") + "  ⇒  k = f′(" + U("1", "2") + ") = −8", ""),
        ("y − 4 = −8(x − " + U("1", "2") + ")", ""),
        ("!y = −8x + 8", ""),
    ],
    snov=FUN + "racionalna_razlaga.html",
)

p1n5 = naloga(
    "5", "verjetnostni_racun", 7,
    r"Naj bo \(\mathbb{N}_{20} = \{1, 2, 3, \ldots, 20\}\)."
    r"<br>5.1. Iz množice \(\mathbb{N}_{20}\) naključno izberemo eno število. Izračunajte verjetnosti dogodkov:<br>\(A\) – izbrali smo število, ki je deljivo s 3,<br>\(B\) – izbrali smo število, ki je deljivo z 2 in s 3. (4)"
    r"<br>5.2. Iz množice \(\mathbb{N}_{20}\) izberemo dve števili. Izračunajte verjetnost dogodka<br>\(C\) – vsaj eno od izbranih števil je deljivo s 3. (3)",
    r"\(P(A) = \dfrac{3}{10}\), \(P(B) = \dfrac{3}{20}\), \(P(C) = \dfrac{99}{190} \approx 0{,}521\)",
    [
        "## 5.1",
        ("A = {3, 6, 9, 12, 15, 18}", "Šest ugodnih izidov od 20."),
        ("!P(A) = " + U("6", "20") + " = " + U("3", "10"), ""),
        ("B = {6, 12, 18}", "Deljivo z 2 in s 3 pomeni deljivo s 6."),
        ("!P(B) = " + U("3", "20"), ""),
        "## 5.2",
        ("n = " + BINOM(20, 2) + " = 190", ""),
        ("P(C′) = " + U(BINOM(14, 2), BINOM(20, 2)) + " = " + U("91", "190"), "Nasprotni dogodek: nobeno od števil ni deljivo s 3 (izbiramo izmed 14 števil)."),
        ("!P(C) = 1 − " + U("91", "190") + " = " + U("99", "190") + " ≈ 0,521", ""),
    ],
)

p1n6 = naloga(
    "6", ["algebrski_izrazi_enacbe_neenacbe", "stevilske_mnozice"], 7,
    r"Dana sta polinoma \(p\) in \(q\) s predpisoma \(p(x) = x^3 + 2x\) in \(q(x) = -2x^2 - 1\). Rešite enačbo \(p(x) = q(x)\) v množici kompleksnih števil. Dokažite, da ima vsaka rešitev enačbe \(p(x) = q(x)\) absolutno vrednost 1.",
    r"\(x_1 = -1\), \(x_{2,3} = \dfrac{-1 \pm \mathrm{i}\sqrt{3}}{2}\); vse imajo absolutno vrednost 1.",
    [
        ("x<sup>3</sup> + 2x<sup>2</sup> + 2x + 1 = 0", ""),
        ("(x + 1)(x<sup>2</sup> + x + 1) = 0", "x = −1 je ničla; delimo s (x + 1) (Hornerjev algoritem)."),
        ("!x<sub>1</sub> = −1,  x<sub>2,3</sub> = " + U("−1 ± i" + K("3"), "2"), ""),
        ("!|x<sub>1</sub>| = 1,  |x<sub>2,3</sub>| = " + K(U("1", "4") + " + " + U("3", "4")) + " = 1", ""),
    ],
    snov=FUN + "polinomska_razlaga.html",
)

p1n7 = naloga(
    "7", "funkcije", 6,
    r"Izrazi v levem stolpcu preglednice predstavljajo funkcijske predpise. Na desni strani so s črkami od A do L označeni izrazi, ki tudi predstavljajo funkcijske predpise. V desni stolpec preglednice vpišite črke tako, da bosta v vsaki vrstici preglednice ustrezni funkciji enaki. Glejte rešeni primer."
    + tabela(["Izraz", "Črka"], [[r"\(\cos(-x)\)", "F"], [r"\(\cos(2x)\)", ""], [r"\(\tan x\)", ""], [r"\(\dfrac{1}{\sin x \cos x}\)", ""],
                                 [r"\((\sin x + \cos x)^2 - 1\)", ""], [r"\(\cos\left(\dfrac{\pi}{2} - x\right)\)", ""], [r"\(\sin(2\pi - x)\)", ""]])
    + r"A: \(\sin(2x)\), B: \(\dfrac{\cos x}{\sin x}\), C: \(\dfrac{\sin x}{\cos x}\), D: \(\cos^2 x - \sin^2 x\), E: \(-\cos x\), F: \(\cos x\), G: \(\sin x\), H: \(-\sin x\), I: \(\tan x + \cot x\), J: 1, K: 0, L: \(\dfrac{1}{\sin x} + \dfrac{1}{\cos x}\)",
    r"D, C, I, A, G, H",
    [
        ("!cos(2x) = cos<sup>2</sup> x − sin<sup>2</sup> x: D", ""),
        ("!tan x = " + U("sin x", "cos x") + ": C", ""),
        ("!tan x + cot x = " + U("sin<sup>2</sup> x + cos<sup>2</sup> x", "sin x cos x") + " = " + U("1", "sin x cos x") + ": I", ""),
        ("!(sin x + cos x)<sup>2</sup> − 1 = 2 sin x cos x = sin(2x): A", ""),
        ("!cos(" + U("π", "2") + " − x) = sin x: G", ""),
        ("!sin(2π − x) = sin(−x) = −sin x: H", "Sinus je periodičen s periodo 2π in lih."),
    ],
    snov=FUN + "kotne_razlaga.html",
)

p1n8 = naloga(
    "8", "stoznice", 8,
    r"Dan je pravokotnik \(ABCD\) z oglišči \(A(-3, -2)\), \(B(3, -2)\), \(C(3, 2)\) in \(D(-3, 2)\)."
    r"<br>8.1. Zapišite enačbo elipse v središčni legi, ki je včrtana v pravokotnik \(ABCD\) in se dotika vseh štirih njegovih stranic. (3)"
    r"<br>8.2. Zapišite enačbo hiperbole v središčni legi, ki ima teme v točki \(T(0, 2)\), njeni asimptoti pa sta nosilki diagonal pravokotnika \(ABCD\). (2)"
    r"<br>8.3. Zapišite enačbo krožnice, ki ima središče v točki \(C\) in poteka skozi točko \(A\). (3)",
    r"\(\dfrac{x^2}{9} + \dfrac{y^2}{4} = 1\); \(\dfrac{x^2}{9} - \dfrac{y^2}{4} = -1\); \((x - 3)^2 + (y - 2)^2 = 52\)",
    [
        "## 8.1",
        ("a = 3,  b = 2", "Elipsa se dotika stranic x = ±3 in y = ±2."),
        ("!" + U("x<sup>2</sup>", "9") + " + " + U("y<sup>2</sup>", "4") + " = 1", ""),
        "## 8.2",
        (None, "Teme je na osi y, zato ima hiperbola obliko x²/a² − y²/b² = −1 z b = 2. Asimptoti y = ±(b/a)x sta diagonali, torej b/a = 2/3 in a = 3."),
        ("!" + U("x<sup>2</sup>", "9") + " − " + U("y<sup>2</sup>", "4") + " = −1", ""),
        "## 8.3",
        ("r<sup>2</sup> = |AC|<sup>2</sup> = 6<sup>2</sup> + 4<sup>2</sup> = 52", ""),
        ("!(x − 3)<sup>2</sup> + (y − 2)<sup>2</sup> = 52", ""),
    ],
)


def _p1n9(X, Y):
    return (krivulja_omejena(X, Y, lambda x: (x - 1) ** 2, -3, 4, -2, 7) + crta(X, Y, -2, 7, 3.5, -1.25, "currentColor")
            + tocka(X, Y, 2, 1, "A(2, 1)", 6, 4) + tocka(X, Y, -1.5, 6.25, "B", -16, 0) + tocka(X, Y, 0, 4, "4", 5, -4))


p1n9 = naloga(
    "9", ["funkcije", "algebrski_izrazi_enacbe_neenacbe"], 7,
    r"Klemen je poskušal grafično poiskati presečišči premice in parabole, vendar mu to ni uspelo, saj presečišča \(B\) ni mogel natančno odčitati (glejte sliko). Zapišite enačbi premice in parabole na sliki ter izračunajte koordinati točke \(B\). Točko \(B\) zapišite."
    r"<br>Na sliki: premica seka ordinatno os v točki \((0, 4)\) in poteka skozi \(A(2, 1)\); parabola ima teme v točki \((1, 0)\) in poteka skozi \((0, 1)\) in \(A\)."
    + mreza((-3, 4), (-2, 7), _p1n9, sirina=220),
    r"\(y = -\dfrac{3}{2}x + 4\), \(y = (x - 1)^2\), \(B\left(-\dfrac{3}{2}, \dfrac{25}{4}\right)\)",
    [
        ("k = " + U("1 − 4", "2 − 0") + " = −" + U("3", "2") + ",  n = 4", ""),
        ("!premica: y = −" + U("3", "2") + "x + 4", ""),
        ("!parabola: y = (x − 1)<sup>2</sup>", "Teme T(1, 0), vodilni koeficient izračunamo iz točke (0, 1): a = 1."),
        ("(x − 1)<sup>2</sup> = −" + U("3", "2") + "x + 4  ⇒  2x<sup>2</sup> − x − 6 = 0", ""),
        ("x<sub>1</sub> = 2 (točka A),  x<sub>2</sub> = −" + U("3", "2"), ""),
        ("!B(−" + U("3", "2") + ", " + U("25", "4") + ")", ""),
    ],
    snov=FUN + "kvadratna_razlaga.html",
)


def _p1n10(X, Y):
    f = lambda x: 0.5 * math.log(x - 2) / math.log(1 / 3)
    return (krivulja(X, Y, f, 2.02, 9) + crta(X, Y, 2, -3, 2, 3, "currentColor", crtkano=True)
            + tocka(X, Y, 5, -0.5, "A(5, −½)", -10, 16))


p1n10 = naloga(
    "10", "funkcije", 6,
    r"Na sliki je graf logaritemske funkcije \(f\) s predpisom \(f(x) = a \log_{\frac{1}{3}}(x + b)\), njegova navpična asimptota z enačbo \(x = 2\) in točka \(A\left(5, -\frac{1}{2}\right)\), ki leži na grafu funkcije \(f\). Poiščite realni števili \(a\) in \(b\) ter izračunajte, za kateri \(x_0 \in \mathbb{R}\) je vrednost funkcije \(f\) enaka \(-\dfrac{5}{2}\)."
    + mreza((-1, 9), (-3, 3), _p1n10, sirina=280),
    r"\(b = -2\), \(a = \dfrac{1}{2}\), \(x_0 = 245\)",
    [
        ("!b = −2", "Asimptota je tam, kjer je x + b = 0, torej x = −b = 2."),
        ("−" + U("1", "2") + " = a log<sub>1/3</sub> 3 = −a", "Vstavimo točko A."),
        ("!a = " + U("1", "2"), ""),
        (U("1", "2") + " log<sub>1/3</sub>(x − 2) = −" + U("5", "2") + "  ⇒  log<sub>1/3</sub>(x − 2) = −5", ""),
        ("x − 2 = (" + U("1", "3") + ")<sup>−5</sup> = 243", "Definicija logaritma."),
        ("!x<sub>0</sub> = 245", ""),
    ],
    snov=FUN + "logaritemska_razlaga.html",
)


def _p1n11(X, Y):
    f = lambda x: 0.245 * x * (x - 2) * (x - 5)
    pol1 = " ".join(f"{X(0 + 2 * i / 40):.1f},{Y(f(2 * i / 40)):.1f}" for i in range(41))
    pol2 = " ".join(f"{X(2 + 3 * i / 60):.1f},{Y(f(2 + 3 * i / 60)):.1f}" for i in range(61))
    return (f'<polygon points="{pol1}" fill="{MODRA}" fill-opacity="0.15"/><polygon points="{pol2}" fill="{RDECA}" fill-opacity="0.15"/>'
            + krivulja(X, Y, f, -0.4, 5.6)
            + f'<text x="{X(0.4):.1f}" y="{Y(1.9):.1f}" font-size="11" fill="currentColor">S₁ = 1,3</text>'
            + f'<text x="{X(2.6):.1f}" y="{Y(-1.2):.1f}" font-size="11" fill="currentColor">S₂ = 3,9</text>'
            + f'<text x="{X(5):.1f}" y="{Y(0) - 5:.1f}" font-size="10" text-anchor="middle" fill="currentColor">5</text>'
            + f'<text x="{X(2):.1f}" y="{Y(0) - 5:.1f}" font-size="10" text-anchor="middle" fill="currentColor">2</text>')


p1n11 = naloga(
    "11", "integralski_racun", 8,
    r"Na sliki je graf zvezne funkcije \(f\), ki ima natanko tri ničle: \(x_1 = 0\), \(x_2 = 2\) in \(x_3 = 5\). Ploščina območja, ki ga omejujeta graf funkcije \(f\) in abscisna os na intervalu \([0, 2]\), je \(S_1 = 1{,}3\). Ploščina območja, ki ga omejujeta graf funkcije \(f\) in abscisna os na intervalu \([2, 5]\), je \(S_2 = 3{,}9\) (glejte sliko)."
    + mreza((-1, 6), (-3, 3), _p1n11, sirina=280)
    + r"S slike preberite ali izračunajte določene integrale: \(\displaystyle\int_0^2 f(x)\,dx\), \(\displaystyle\int_2^5 f(x)\,dx\), \(\displaystyle\int_0^5 f(x)\,dx\), \(\displaystyle\int_0^2 4f(x)\,dx\), \(\displaystyle\int_2^5 \left(f(x) + 2x^2\right)dx\), \(\displaystyle\int_1^3 f(x - 1)\,dx\).",
    r"1,3; −3,9; −2,6; 5,2; 74,1; 1,3",
    [
        ("!" + INT("2", "0") + " f(x) dx = 1,3", "Na [0, 2] je graf nad osjo x."),
        ("!" + INT("5", "2") + " f(x) dx = −3,9", "Na [2, 5] je graf pod osjo x, zato je integral negativen."),
        ("!" + INT("5", "0") + " f(x) dx = 1,3 − 3,9 = −2,6", "Aditivnost integrala."),
        ("!" + INT("2", "0") + " 4f(x) dx = 4 · 1,3 = 5,2", ""),
        (INT("5", "2") + " 2x<sup>2</sup> dx = " + U("2x<sup>3</sup>", "3") + MEJA("5", "2") + " = " + U("2", "3") + "(125 − 8) = 78", ""),
        ("!" + INT("5", "2") + " (f(x) + 2x<sup>2</sup>) dx = −3,9 + 78 = 74,1", ""),
        ("!" + INT("3", "1") + " f(x − 1) dx = " + INT("2", "0") + " f(t) dt = 1,3", "Uvedemo t = x − 1; graf je le premaknjen za 1 v desno."),
    ],
)

p1n12 = naloga(
    "12", ["geometrijski_liki_telesa", "funkcije"], 7,
    r"Kurilno olje je mogoče naročiti v trgovini A ali v trgovini B. Doplačati je treba tudi prevoz. Cene za liter olja in za prevoz so podane v spodnji preglednici. Cena prevoza je v obeh trgovinah neodvisna od količine kupljenega olja in od razdalje."
    + tabela(["", "Trgovina A", "Trgovina B"], [["Cena za liter olja", "0,811 €", "0,795 €"], ["Cena prevoza", "36 €", "51 €"]])
    + r"12.1. Jure ima posodo za kurilno olje v obliki kvadra. Široka je 8 dm, dolga 17 dm in visoka 12,5 dm. Jure je izmeril, da olje v posodi sega do višine 3 dm. Dokupil bo toliko olja, da bo posoda polna do vrha. V kateri od trgovin, A ali B, bo Jure kupil kurilno olje, da bo za olje s prevozom plačal manj? Koliko bo plačal? Zapišite odgovor. (5)"
    r"<br>12.2. Pri kateri količini olja bo za olje in prevoz skupaj plačal v obeh trgovinah enako? V kateri trgovini bo nakup olja cenejši za večje in v kateri za manjše količine olja? (2)",
    r"12.1. V trgovini B, plačal bo 1078,14 €. &nbsp; 12.2. Pri 937,5 l; za manjše količine je cenejša trgovina A, za večje trgovina B.",
    [
        "## 12.1",
        ("V = 8 · 17 · (12,5 − 3) dm<sup>3</sup> = 1292 dm<sup>3</sup> = 1292 l", "Dokupiti mora olje do vrha, torej za višino 9,5 dm."),
        ("A: 1292 · 0,811 + 36 = 1083,81 €", ""),
        ("B: 1292 · 0,795 + 51 = 1078,14 €", ""),
        ("!Kupil bo v trgovini B in plačal 1078,14 €.", ""),
        "## 12.2",
        ("0,811x + 36 = 0,795x + 51  ⇒  0,016x = 15", ""),
        ("!x = 937,5 l", ""),
        ("!Za manj kot 937,5 l je cenejša trgovina A, za več pa trgovina B.", "Trgovina A ima cenejši prevoz, a dražji liter olja."),
    ],
)

POLA1 = [p1n1, p1n2, p1n3, p1n4, p1n5, p1n6, p1n7, p1n8, p1n9, p1n10, p1n11, p1n12]

# =================================================================== IZPITNA POLA 2 (višja raven)
_f = lambda x: (2 * x - 2) / (x * x + 4 * x + 3)


def _vr1(g, ymin=-4, ymax=9):
    def r(X, Y):
        return (krivulja_omejena(X, Y, g, -7, 7, ymin, ymax) + crta(X, Y, -1, ymin, -1, ymax, "currentColor", crtkano=True, debelina=1)
                + crta(X, Y, -3, ymin, -3, ymax, "currentColor", crtkano=True, debelina=1))
    return r


vr2n1 = naloga(
    "1", ["funkcije", "diferencialni_racun"], 14,
    r"Naloga 1 je obvezna. Dana je funkcija \(f\), za katero velja, da je \(f(2x - 1) = \dfrac{x - 1}{x^2 + x}\) za poljuben \(x \in \mathbb{R} \setminus \{0, -1\}\)."
    r"<br>1.1. Dokažite, da funkcijo \(f\) lahko podamo s predpisom \(f(x) = \dfrac{2x - 2}{x^2 + 4x + 3}\). (2 točki)"
    r"<br>1.2. Izračunajte, v katerih vrednostih spremenljivke \(x\) ima funkcija \(f\) stacionarne točke. (4 točke)"
    r"<br>1.3. Določite vse ničle in pole funkcije \(f\). Narišite graf funkcije \(f\) in zapišite enačbo njegove vodoravne asimptote. (6 točk)"
    r"<br>1.4. Narišite krivulji, dani z enačbama \(y = |f(x)|\) in \(y = f(|x|)\). (2 točki)",
    r"1.2. \(x_{1,2} = 1 \pm 2\sqrt{2}\) &nbsp; 1.3. ničla \(x = 1\), pola \(x = -1\) in \(x = -3\), asimptota \(y = 0\)",
    [
        "## 1.1",
        ("t = 2x − 1  ⇒  x = " + U("t + 1", "2"), "Uvedemo novo spremenljivko."),
        ("x − 1 = " + U("t − 1", "2") + ",  x<sup>2</sup> + x = x(x + 1) = " + U("(t + 1)(t + 3)", "4"), ""),
        ("!f(t) = " + U("t − 1", "2") + " · " + U("4", "(t + 1)(t + 3)") + " = " + U("2t − 2", "t<sup>2</sup> + 4t + 3"), ""),
        "## 1.2",
        ("f′(x) = " + U("2(x<sup>2</sup> + 4x + 3) − (2x − 2)(2x + 4)", "(x<sup>2</sup> + 4x + 3)<sup>2</sup>") + " = " + U("−2x<sup>2</sup> + 4x + 14", "(x<sup>2</sup> + 4x + 3)<sup>2</sup>"), "Odvod količnika."),
        ("x<sup>2</sup> − 2x − 7 = 0", "f′(x) = 0"),
        ("!x<sub>1,2</sub> = 1 ± 2" + K("2"), ""),
        "## 1.3",
        ("!ničla: x = 1;  pola: x = −1, x = −3", "x<sup>2</sup> + 4x + 3 = (x + 1)(x + 3)"),
        ("!vodoravna asimptota: y = 0", "Stopnja števca je manjša od stopnje imenovalca."),
        ("@slika", mreza((-7, 7), (-4, 9), _vr1(_f), sirina=280)),
        (None, "Začetna vrednost f(0) = −2/3. Lokalni maksimum je pri x = 1 + 2√2 ≈ 3,83 (f ≈ 0,17), lokalni minimum med poloma pri x = 1 − 2√2 ≈ −1,83 (f ≈ 5,83)."),
        "## 1.4",
        (None, "y = |f(x)|: dele grafa pod osjo x prezrcalimo čez os x."),
        ("@slika", mreza((-7, 7), (-4, 9), _vr1(lambda x: abs(_f(x))), sirina=280)),
        (None, "y = f(|x|): del grafa za x ≥ 0 obdržimo in ga prezrcalimo čez os y."),
        ("@slika", mreza((-7, 7), (-3, 3), lambda X, Y: krivulja(X, Y, lambda x: _f(abs(x)), -7, 7), sirina=280)),
    ],
    snov=FUN + "racionalna_razlaga.html",
)


def _vr2a(X, Y):
    pts = [(1, -1), (5, -1), (5, 1), (1, 5)]
    p = " ".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in pts)
    return (f'<polygon points="{p}" fill="{MODRA}" fill-opacity="0.2" stroke="{MODRA}" stroke-width="1.5" stroke-dasharray="5 4"/>')


def _vr2c(X, Y):
    return (f'<circle cx="{X(1):.1f}" cy="{Y(0):.1f}" r="{X(0.5) - X(0):.1f}" fill="none" stroke="{MODRA}" stroke-width="2"/>'
            + f'<circle cx="{X(2):.1f}" cy="{Y(0):.1f}" r="{X(math.sqrt(2) / 4) - X(0):.1f}" fill="none" stroke="{RDECA}" stroke-width="2"/>'
            + f'<text x="{X(0.7):.1f}" y="{Y(0.65):.1f}" font-size="11" fill="{MODRA}">C₁</text>'
            + f'<text x="{X(1.9):.1f}" y="{Y(0.5):.1f}" font-size="11" fill="{RDECA}">C₂</text>')


vr2n2 = naloga(
    "2", ["mnozice", "geometrijski_liki_telesa", "zaporedja_vrste"], 13,
    r"Naloga 2 je obvezna. Rešite naloge o množicah točk v ravnini."
    r"<br>2.1. V koordinatnem sistemu ponazorite množico točk \(A = \{(x, y) \in \mathbb{R} \times \mathbb{R};\ (|x - 3| < 2) \land (y > -1) \land (x + y < 6)\}\). (4 točke)"
    r"<br>2.2. Izračunajte ploščino območja \(B = \{(x, y) \in \mathbb{R} \times \mathbb{R};\ (|x - 3| \le 2) \land (y \ge -1) \land (x + y \le 2018)\}\). (3 točke)"
    r"<br>2.3. V koordinatnem sistemu ponazorite množici točk \(C_1 = \{(x, y) \in \mathbb{R} \times \mathbb{R};\ (x - 1)^2 + y^2 = 2^{-2}\}\) in \(C_2 = \{(x, y) \in \mathbb{R} \times \mathbb{R};\ (x - 2)^2 + y^2 = 2^{-3}\}\). (2 točki)"
    r"<br>2.4. Za vsako naravno število \(n\) je \(D_n = \{(x, y) \in \mathbb{R} \times \mathbb{R};\ (x - n)^2 + y^2 \le 2^{-n-1}\}\). Izračunajte ploščino območja \(D_1 \cup D_2 \cup D_3 \cup \ldots \cup D_n \cup \ldots\) (4 točke)",
    r"2.2. 8064 &nbsp; 2.4. \(\dfrac{\pi}{2}\)",
    [
        "## 2.1",
        ("|x − 3| < 2  ⇔  1 < x < 5", ""),
        ("@slika", mreza((-1, 7), (-2, 6), _vr2a, sirina=240)),
        (None, "Območje je štirikotnik z oglišči (1, −1), (5, −1), (5, 1) in (1, 5). Robovi so črtkani, ker so neenakosti stroge."),
        "## 2.2",
        (None, "Območje B je pravokotni trapez med premicama x = 1 in x = 5, nad premico y = −1 in pod premico y = 2018 − x."),
        ("x = 1: dolžina 2017 − (−1) = 2018;  x = 5: dolžina 2013 − (−1) = 2014", "Osnovnici trapeza."),
        ("!S = " + U("2018 + 2014", "2") + " · 4 = 8064", ""),
        "## 2.3",
        ("C<sub>1</sub>: središče (1, 0), r = " + U("1", "2") + ";  C<sub>2</sub>: središče (2, 0), r = " + U(K("2"), "4") + " ≈ 0,35", ""),
        ("@slika", mreza((-1, 3), (-1, 1), _vr2c, sirina=300)),
        "## 2.4",
        ("D<sub>n</sub>: krog s središčem (n, 0) in r<sub>n</sub><sup>2</sup> = 2<sup>−n−1</sup>", "Krogi se ne prekrivajo (r₁ + r₂ < 1), zato ploščine seštejemo."),
        ("S = π(" + U("1", "4") + " + " + U("1", "8") + " + " + U("1", "16") + " + …)", "Geometrijska vrsta z a₁ = π/4 in k = 1/2."),
        ("!S = " + U("π/4", "1 − 1/2") + " = " + U("π", "2"), ""),
    ],
)

vr2n3 = naloga(
    "3", ["zaporedja_vrste"], 13,
    r"Naloga 3 je izbirna (izberete nalogo 3 ali 4). Realno zaporedje je podano rekurzivno: \(a_{n+2} = 2a_{n+1} - a_n\), \(a_1 = 2\) in \(a_2 = 3\)."
    r"<br>3.1. S popolno indukcijo dokažite, da za poljubno naravno število \(n\) velja \(a_n = n + 1\). (3 točke)"
    r"<br>3.2. Izračunajte vsoto vrste \(\displaystyle\sum_{n=1}^{\infty} \frac{1 + 2^{a_n}}{3^{a_n}}\). (4 točke)"
    r"<br>3.3. Izračunajte limite: \(\displaystyle\lim_{n\to\infty} \sqrt{\frac{2a_n}{a_n + 1}}\), \(\displaystyle\lim_{n\to\infty} \frac{\sin x}{a_n x}\), kjer je \(x \ne 0\), in \(\displaystyle\lim_{x\to 0} \frac{\sin x}{a_n x}\), kjer je \(n \in \mathbb{N}\). (6 točk)",
    r"3.2. \(\dfrac{3}{2}\) &nbsp; 3.3. \(\sqrt{2}\); 0; \(\dfrac{1}{n + 1}\)",
    [
        "## 3.1",
        ("a<sub>1</sub> = 2 = 1 + 1,  a<sub>2</sub> = 3 = 2 + 1", "Baza indukcije (rekurzija potrebuje dva začetna člena)."),
        (None, "Indukcijska predpostavka: a_k = k + 1 za vse k ≤ n."),
        ("!a<sub>n+1</sub> = 2a<sub>n</sub> − a<sub>n−1</sub> = 2(n + 1) − n = n + 2", "Indukcijski korak."),
        "## 3.2",
        ("Σ " + U("1 + 2<sup>n+1</sup>", "3<sup>n+1</sup>") + " = Σ (" + U("1", "3") + ")<sup>n+1</sup> + Σ (" + U("2", "3") + ")<sup>n+1</sup>", "Vsota dveh konvergentnih geometrijskih vrst."),
        ("= " + U("1/9", "1 − 1/3") + " + " + U("4/9", "1 − 2/3") + " = " + U("1", "6") + " + " + U("4", "3"), ""),
        ("!= " + U("3", "2"), ""),
        "## 3.3",
        ("!" + LIM("n→∞") + K(U("2n + 2", "n + 2")) + " = " + K("2"), ""),
        ("!" + LIM("n→∞") + U("sin x", "(n + 1)x") + " = " + U("sin x", "x") + " · " + LIM("n→∞") + U("1", "n + 1") + " = 0", "x je konstanta."),
        ("!" + LIM("x→0") + U("sin x", "(n + 1)x") + " = " + U("1", "n + 1") + " · " + LIM("x→0") + U("sin x", "x") + " = " + U("1", "n + 1"), ""),
    ],
)

vr2n4 = naloga(
    "4", "verjetnostni_racun", 13,
    r"Naloga 4 je izbirna (izberete nalogo 3 ali 4). V predavalnici je 40 stolov, ki so razdeljeni v 5 vrst tako, da je v vsaki vrsti enako število stolov. Na stole se naključno posede 8 študentov matematike: Maja, Eva, Ela, Jan, Tim, Nik, Luka in France."
    r"<br>4.1. Izračunajte verjetnosti dogodkov:<br>\(A\) – prva vrsta ostane prazna,<br>\(B\) – v prvi vrsti so zasedeni natanko 3 stoli,<br>\(C\) – vsi študenti so se posedli v isto vrsto. (7 točk)"
    r"<br>Maja, Eva, Ela, Jan, Tim, Nik, Luka in France ob popoldnevih igrajo družabne igre. Vsak natanko enkrat vrže pošteno igralno kocko."
    r"<br>4.2. Izračunajte verjetnosti dogodkov:<br>\(D\) – nihče ne vrže šestice,<br>\(E\) – natanko dva vržeta šestico,<br>\(F\) – vsaj dva vržeta šestico in<br>\(H\) – šestico vržeta samo Maja in France. (6 točk)",
    r"\(P(A) \approx 0{,}13677\), \(P(B) \approx 0{,}1466\), \(P(C) \approx 6{,}50 \cdot 10^{-8}\); \(P(D) \approx 0{,}233\), \(P(E) \approx 0{,}260\), \(P(F) \approx 0{,}395\), \(P(H) \approx 0{,}00930\)",
    [
        "## 4.1",
        ("n = " + BINOM(40, 8) + " = 76904685", "Vsak izid je izbira 8 zasedenih stolov izmed 40; v vsaki vrsti je 8 stolov."),
        ("!P(A) = " + U(BINOM(32, 8), BINOM(40, 8)) + " = " + U("10518300", "76904685") + " ≈ 0,13677", "Vsi sedijo na 32 stolih izven prve vrste."),
        ("!P(B) = " + U(BINOM(8, 3) + BINOM(32, 5), BINOM(40, 8)) + " = " + U("11277056", "76904685") + " ≈ 0,1466", ""),
        ("!P(C) = " + U("5", "76904685") + " ≈ 6,50 · 10<sup>−8</sup>", "Ugodnih izidov je 5: v vsaki vrsti je zasedenih vseh 8 stolov."),
        "## 4.2",
        (None, "Met vsakega je Bernoullijev poskus z verjetnostjo uspeha p = 1/6; n = 8."),
        ("!P(D) = (" + U("5", "6") + ")<sup>8</sup> ≈ 0,233", ""),
        ("!P(E) = " + BINOM(8, 2) + "(" + U("1", "6") + ")<sup>2</sup>(" + U("5", "6") + ")<sup>6</sup> ≈ 0,260", ""),
        ("!P(F) = 1 − (" + U("5", "6") + ")<sup>8</sup> − 8 · " + U("1", "6") + "(" + U("5", "6") + ")<sup>7</sup> ≈ 0,395", "Nasprotni dogodek: nihče ali natanko eden vrže šestico."),
        ("!P(H) = (" + U("1", "6") + ")<sup>2</sup>(" + U("5", "6") + ")<sup>6</sup> ≈ 0,00930", "Točno določena dva vržeta šestico, ostalih šest ne."),
    ],
)

POLE = [
    ("osnovna", 1, POLA1),
    ("visja", 1, POLA1),
    ("visja", 2, [vr2n1, vr2n2, vr2n3, vr2n4]),
]
