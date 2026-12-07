# Spomladanski rok 2016, prave pole RIC: M161-401-1-1 (osnovna), M161-402-1-1 in M161-402-1-2 (višja)
# Stara oblika mature: obe ravni imata enako izpitno polo 1 (12 nalog, 80 točk), višja raven še polo 2 (4 naloge, 40 točk).
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M161-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, MEJA, LIM, BINOM, SISTEM, naloga, tabela, mreza, krivulja, tocka, svg, MODRA, RDECA
from slike import krivulja_omejena, crta, poligon, puscica

LETO, ROK = 2016, "spomladanski"
RIC = {
}
FUN = "/views/matematika/snov/funkcije/"

# =================================================================== IZPITNA POLA 1 (obe ravni)
p1n1 = naloga(
    "1", "stevilske_mnozice", 8,
    r"Za poljubni naravni števili \(m\) in \(n\) označimo z \(D(m, n)\) največji skupni delitelj teh dveh števil in z \(v(m, n)\) njun najmanjši skupni večkratnik."
    r"<br>1.1. Razcepite števila 45, 48 in 60 na prafaktorje. (2)"
    r"<br>1.2. Izračunajte \(\left(\dfrac{D(45, 48)}{D(48, 60)} - \dfrac{D(11, 23)}{v(4, 10)}\right) \cdot v(5, 20)\). (6)",
    r"1.1. \(45 = 3^2 \cdot 5\), \(48 = 2^4 \cdot 3\), \(60 = 2^2 \cdot 3 \cdot 5\) &nbsp; 1.2. 4",
    [
        "## 1.1",
        ("!45 = 3<sup>2</sup> · 5,  48 = 2<sup>4</sup> · 3,  60 = 2<sup>2</sup> · 3 · 5", ""),
        "## 1.2",
        ("D(45, 48) = 3,  D(48, 60) = 12,  D(11, 23) = 1", "Skupni prafaktorji z najmanjšimi potencami; 11 in 23 sta praštevili."),
        ("v(4, 10) = 20,  v(5, 20) = 20", ""),
        ("(" + U("3", "12") + " − " + U("1", "20") + ") · 20 = (" + U("5", "20") + " − " + U("1", "20") + ") · 20", ""),
        ("!= 4", ""),
    ],
)


def _p1n2(X, Y):
    return (crta(X, Y, -2, -17 / 6, 6, 23 / 6, MODRA) + tocka(X, Y, -1, -2, "A", -14, 4) + tocka(X, Y, 5, 3, "B", -4, -8)
            + crta(X, Y, -1, 0, -1, -2, "currentColor", crtkano=True, debelina=1) + crta(X, Y, 0, -2, -1, -2, "currentColor", crtkano=True, debelina=1)
            + crta(X, Y, 5, 0, 5, 3, "currentColor", crtkano=True, debelina=1) + crta(X, Y, 0, 3, 5, 3, "currentColor", crtkano=True, debelina=1)
            + f'<text x="{X(2.6):.1f}" y="{Y(1.6):.1f}" font-size="12" font-style="italic" fill="{MODRA}">p</text>')


p1n2 = naloga(
    "2", "funkcije", 6,
    r"Premica \(p\) na sliki poteka skozi točki \(A(-1, -2)\) in \(B(5, 3)\)."
    + mreza((-2, 6), (-3, 4), _p1n2, sirina=260)
    + r"Zapišite enačbo premice v katerikoli izmed znanih oblik. Izračunajte velikost ostrega kota, ki ga premica določa z abscisno osjo. Rezultat zaokrožite na stotinko stopinje.",
    r"\(y = \dfrac{5}{6}x - \dfrac{7}{6}\), \(\varphi \approx 39{,}81^\circ\)",
    [
        ("k = " + U("3 − (−2)", "5 − (−1)") + " = " + U("5", "6"), ""),
        ("!y = " + U("5", "6") + "x − " + U("7", "6"), "−2 = 5/6 · (−1) + n ⇒ n = −7/6."),
        ("tan φ = k = " + U("5", "6"), ""),
        ("!φ ≈ 39,81°", ""),
    ],
    snov=FUN + "linearna_razlaga.html",
)

p1n3 = naloga(
    "3", "algebrski_izrazi_enacbe_neenacbe", 5,
    r"Naj bosta \(a\) in \(b\) poljubni realni števili, \(a > 0\) in \(b \ne 0\). Vsak izraz v levem stolpcu preglednice je enak enemu izrazu v desnem stolpcu. Izrazi v desnem stolpcu so označeni s črkami od A do L. V preglednico v za to namenjen prostor vpišite črko izraza, ki je enak izrazu v levem stolpcu preglednice (prva vrstica je že pravilno izpolnjena)."
    + tabela(["Izraz", "Črka"], [[r"\(a^0\)", "L"], [r"\((ab^2)^2\)", ""], [r"\((a + b^2)^2\)", ""], [r"\((ab^2) : (ab)^3\)", ""], [r"\(\sqrt{a} \cdot \sqrt[3]{ab}\)", ""], [r"\(\sqrt{b^2}\)", ""]])
    + r"(A) \(ab^4\), (B) \(b\), (C) \(|b|\), (D) \(a^2b^4\), (E) \(a^{-2}b^{-1}\), (F) \(a^{\frac{5}{6}}b^{\frac{1}{3}}\), (G) \(a^2 + 2ab^2 + b^4\), (H) \(\sqrt[5]{a^5b^5}\), (I) \(a^2 + b^4\), (J) \(a^{-3}b^{-1}\), (K) \(-1\), (L) 1",
    r"D, G, E, F, C",
    [
        ("!(ab<sup>2</sup>)<sup>2</sup> = a<sup>2</sup>b<sup>4</sup>: D", ""),
        ("!(a + b<sup>2</sup>)<sup>2</sup> = a<sup>2</sup> + 2ab<sup>2</sup> + b<sup>4</sup>: G", "Kvadrat dvočlenika."),
        ("!" + U("ab<sup>2</sup>", "a<sup>3</sup>b<sup>3</sup>") + " = a<sup>−2</sup>b<sup>−1</sup>: E", ""),
        ("!a<sup>1/2</sup> · a<sup>1/3</sup>b<sup>1/3</sup> = a<sup>5/6</sup>b<sup>1/3</sup>: F", ""),
        ("!" + K("b<sup>2</sup>") + " = |b|: C", "Kvadratni koren je nenegativen, b pa je lahko negativen."),
    ],
)

p1n4 = naloga(
    "4", "zaporedja_vrste", 6,
    r"Med števili 7 in 448 vrinite pet števil tako, da dobimo<br>a) prvih 7 členov aritmetičnega zaporedja,<br>b) prvih 7 členov naraščajočega geometrijskega zaporedja.<br>Izračunajte diferenco \(d\) in kvocient \(q\) ter zapišite vrinjene člene obeh zaporedij.",
    r"a) \(d = 73{,}5\): 80,5; 154; 227,5; 301; 374,5 &nbsp; b) \(q = 2\): 14, 28, 56, 112, 224",
    [
        ("a<sub>7</sub> = a<sub>1</sub> + 6d  ⇒  448 = 7 + 6d  ⇒  d = " + U("441", "6") + " = 73,5", ""),
        ("!80,5;  154;  227,5;  301;  374,5", ""),
        ("a<sub>7</sub> = a<sub>1</sub>q<sup>6</sup>  ⇒  q<sup>6</sup> = 64  ⇒  q = 2", "Zaporedje je naraščajoče, zato q = 2 (ne −2)."),
        ("!14,  28,  56,  112,  224", ""),
    ],
)

p1n5 = naloga(
    "5", "stevilske_mnozice", 6,
    r"Določite realni števili \(x\) in \(y\) tako, da velja enakost \((2 + \mathrm{i}x) \cdot (5 + \mathrm{i}) = 14 + \mathrm{i}y\).",
    r"\(x = -4\), \(y = -18\)",
    [
        ("10 + 2i + 5xi + xi<sup>2</sup> = (10 − x) + (2 + 5x)i", "i<sup>2</sup> = −1"),
        ("10 − x = 14,  2 + 5x = y", "Primerjamo realna in imaginarna dela."),
        ("!x = −4,  y = −18", ""),
    ],
)


def _p1n6(X, Y):
    return krivulja_omejena(X, Y, lambda x: -1.5 * (x + 2) * (x + 1) * (x - 1), -3, 2, -3, 4) + tocka(X, Y, 0, 3, "3", 5, 4)


p1n6 = naloga(
    "6", "funkcije", 8,
    r"Na sliki je graf polinoma \(p(x)\) tretje stopnje, ki ima ničle \(x_1 = -2\), \(x_2 = -1\) in \(x_3 = 1\)."
    + mreza((-3, 2), (-3, 4), _p1n6, sirina=180)
    + r"6.1. Odgovorite na spodnja vprašanja: Ali je vodilni koeficient polinoma \(p(x)\) pozitiven ali negativen? Ali je prosti člen polinoma \(p(x)\) pozitiven ali negativen? Koliko realnih rešitev ima enačba \(p(x) = 0\)? Zapišite ostanek pri deljenju polinoma \(p(x)\) s polinomom \(q(x) = x^2 - 1\). (4)"
    r"<br>6.2. Zapišite predpis polinoma \(p\), če njegov graf seka ordinatno os v točki \(T(0, 3)\). (4)",
    r"6.1. negativen; pozitiven; tri; ostanek je 0 &nbsp; 6.2. \(p(x) = -\dfrac{3}{2}(x + 2)(x + 1)(x - 1)\)",
    [
        "## 6.1",
        ("!vodilni koeficient: negativen", "Za velike x graf pada proti −∞."),
        ("!prosti člen: pozitiven", "Prosti člen je p(0), graf seka os y nad izhodiščem."),
        ("!p(x) = 0 ima tri realne rešitve", ""),
        ("!ostanek: 0", "x² − 1 = (x − 1)(x + 1) in oba faktorja delita p(x)."),
        "## 6.2",
        ("p(x) = a(x + 2)(x + 1)(x − 1)", ""),
        ("p(0) = −2a = 3  ⇒  a = −" + U("3", "2"), ""),
        ("!p(x) = −" + U("3", "2") + "(x + 2)(x + 1)(x − 1) = −" + U("3", "2") + "x<sup>3</sup> − 3x<sup>2</sup> + " + U("3", "2") + "x + 3", ""),
    ],
    snov=FUN + "polinomska_razlaga.html",
)


def _trapez():
    k = 22
    T = lambda x, y: (round(20 + k * x, 1), round(30 + k * (3 * math.sqrt(3) - y), 1))
    A, B, C, D, E = T(0, 0), T(9, 0), T(7, 3 * math.sqrt(3)), T(3, 3 * math.sqrt(3)), T(5, 0)
    napisi = [(A[0] - 12, A[1] + 14, "A"), (B[0] + 4, B[1] + 14, "B"), (C[0] + 4, C[1] - 4, "C"), (D[0] - 12, D[1] - 4, "D"), (E[0] - 4, E[1] + 16, "E"),
              (A[0] + 12, A[1] - 6, "60°"), (E[0] + 10, E[1] - 40, "p")]
    return poligon([A, B, C, D], napisi, sirina=250, visina=175, crtkano=[(D[0], D[1], E[0], E[1])])


p1n7 = naloga(
    "7", "geometrijski_liki_telesa", 8,
    r"V trapezu \(ABCD\) meri stranica \(a = |AB| = 9\) cm, \(c = |CD| = 4\) cm, \(d = |AD| = 6\) cm in kot \(\alpha = 60^\circ\)."
    r"<br>7.1. Konstruirajte trapez \(ABCD\). Skozi oglišče \(D\) narišite vzporednico \(p\) k stranici \(b = BC\). Premica \(p\) seka stranico \(a\) v točki \(E\). Zapišite delilno razmerje \(|AE| : |EB|\). (3)"
    r"<br>7.2. Izračunajte obseg in ploščino trapeza \(ABCD\). Rezultata naj bosta točna. (5)",
    r"7.1. \(|AE| : |EB| = 5 : 4\) &nbsp; 7.2. \(o = (19 + \sqrt{31})\) cm, \(S = \dfrac{39\sqrt{3}}{2}\) cm²",
    [
        "## 7.1",
        ("@slika", _trapez()),
        ("|EB| = |DC| = 4 cm,  |AE| = 9 − 4 = 5 cm", "EBCD je paralelogram."),
        ("!|AE| : |EB| = 5 : 4", ""),
        "## 7.2",
        ("b = |DE| = " + K("6<sup>2</sup> + 5<sup>2</sup> − 2 · 6 · 5 · cos 60°") + " = " + K("31") + " cm", "Kosinusni izrek v trikotniku AED; |DE| = |BC|."),
        ("!o = 9 + 4 + 6 + " + K("31") + " = (19 + " + K("31") + ") cm", ""),
        ("v = 6 sin 60° = 3" + K("3") + " cm", ""),
        ("!S = " + U("(9 + 4) · 3" + K("3"), "2") + " = " + U("39" + K("3"), "2") + " cm<sup>2</sup>", ""),
    ],
)

p1n8 = naloga(
    "8", ["algebrski_izrazi_enacbe_neenacbe", "geometrijski_liki_telesa"], 6,
    r"Zemljišče s ploščino 405 m² ima obliko pravokotnika. Za njegovo ograditev bi potrebovali 81 m ograje. Izračunajte dolžino in širino zemljišča.",
    r"22,5 m in 18 m",
    [
        ("ab = 405,  2a + 2b = 81  ⇒  b = 40,5 − a", ""),
        ("a(40,5 − a) = 405  ⇒  a<sup>2</sup> − 40,5a + 405 = 0", ""),
        ("a<sub>1</sub> = 22,5,  a<sub>2</sub> = 18", ""),
        ("!Dolžina je 22,5 m, širina 18 m.", ""),
    ],
)


def _p1n9(X, Y):
    return (krivulja_omejena(X, Y, lambda x: x * x - x - 2, -4, 4, -3, 9) + krivulja_omejena(X, Y, lambda x: x * x, -4, 4, -3, 9, RDECA)
            + tocka(X, Y, -2, 4, "P(−2, 4)", 6, 4))


p1n9 = naloga(
    "9", ["diferencialni_racun", "funkcije"], 7,
    r"Dani sta paraboli z enačbama \(y = x^2 - x - 2\) in \(y = x^2\)."
    r"<br>9.1. Paraboli se sekata v točki \(P\). Izračunajte koordinati točke \(P\). (2)"
    r"<br>9.2. Zapišite enačbi tangent na paraboli v njunem presečišču. (3)"
    r"<br>9.3. Izračunajte kot med parabolama. (2)",
    r"9.1. \(P(-2, 4)\) &nbsp; 9.2. \(y = -5x - 6\), \(y = -4x - 4\) &nbsp; 9.3. \(\varphi \approx 2{,}73^\circ = 2^\circ 44'\)",
    [
        "## 9.1",
        ("x<sup>2</sup> − x − 2 = x<sup>2</sup>  ⇒  x = −2", ""),
        ("!P(−2, 4)", ""),
        ("@slika", mreza((-4, 4), (-3, 9), _p1n9, sirina=200)),
        "## 9.2",
        ("k<sub>1</sub> = 2 · (−2) − 1 = −5,  k<sub>2</sub> = 2 · (−2) = −4", "Odvoda: y′ = 2x − 1 in y′ = 2x."),
        ("!y = −5x − 6,  y = −4x − 4", "Tangenti potekata skozi P(−2, 4)."),
        "## 9.3",
        ("tan φ = |" + U("k<sub>2</sub> − k<sub>1</sub>", "1 + k<sub>1</sub>k<sub>2</sub>") + "| = " + U("1", "21"), "Kot med krivuljama je kot med tangentama."),
        ("!φ ≈ 2,73° = 2°44′", ""),
    ],
    snov=FUN + "kvadratna_razlaga.html",
)

p1n10 = naloga(
    "10", "verjetnostni_racun", 8,
    r"V razredu z 28 učenci je 12 deklet in 16 fantov. Trem fantom je ime Anže."
    r"<br>10.1. Učitelj bo za spraševanje naključno izbral enega od učencev (dekle ali fanta) tega razreda. Izračunajte verjetnost dogodka \(A\), da bo naključno vprašanemu ime Anže. (1)"
    r"<br>10.2. Učitelj bo za spraševanje naključno izbral dva od fantov tega razreda. Izračunajte verjetnost dogodka \(B\), da bo natanko enemu ime Anže. (3)"
    r"<br>10.3. Učitelj bo za spraševanje naključno izbral tri učence tega razreda. Izračunajte verjetnost dogodka \(C\), da bosta v naključno izbrani trojki zastopana oba spola. (4)",
    r"\(P(A) = \dfrac{3}{28}\), \(P(B) = \dfrac{13}{40}\), \(P(C) = \dfrac{16}{21}\)",
    [
        "## 10.1",
        ("!P(A) = " + U("3", "28"), ""),
        "## 10.2",
        ("n = " + BINOM(16, 2) + " = 120,  m = 3 · 13 = 39", "En Anže in en od ostalih 13 fantov."),
        ("!P(B) = " + U("39", "120") + " = " + U("13", "40"), ""),
        "## 10.3",
        ("n = " + BINOM(28, 3) + " = 3276", ""),
        ("P(C′) = " + U(BINOM(12, 3) + " + " + BINOM(16, 3), BINOM(28, 3)) + " = " + U("220 + 560", "3276"), "Nasprotni dogodek: same deklice ali sami fantje."),
        ("!P(C) = 1 − " + U("780", "3276") + " = " + U("16", "21"), ""),
    ],
)


def _p1n11(X, Y):
    return (krivulja(X, Y, lambda x: 2 * x + 2, -2.5, 0) + krivulja(X, Y, lambda x: x * x + 1, 0, 2.2)
            + tocka(X, Y, 0, 2, "", 0, 0) + f'<circle cx="{X(0):.1f}" cy="{Y(1):.1f}" r="3" fill="none" stroke="{MODRA}" stroke-width="1.5"/>')


p1n11 = naloga(
    "11", "funkcije", 5,
    r"Dana je funkcija \(f\) s predpisom \(f(x) = \begin{cases} x^2 + c; & x > 0 \\ 2x + 2; & x \le 0 \end{cases}\)."
    r"<br>11.1. V koordinatni sistem narišite graf funkcije \(f\) za \(c = 1\). V katerih točkah je funkcija zvezna? (4)"
    r"<br>11.2. Določite vrednost konstante \(c\) tako, da bo funkcija \(f\) zvezna za vsak \(x \in \mathbb{R}\). (1)",
    r"11.1. zvezna za vse \(x \ne 0\) &nbsp; 11.2. \(c = 2\)",
    [
        "## 11.1",
        ("@slika", mreza((-3, 3), (-3, 6), _p1n11, sirina=200)),
        (None, "Levo od 0 je premica, ki se konča v točki (0, 2); desno se parabola začne pri (0, 1), a te točke ne vsebuje."),
        ("!f je zvezna za vse x razen za x = 0", "Pri x = 0 je f(0) = 2, limita z desne pa je 1."),
        "## 11.2",
        ("!0<sup>2</sup> + c = 2 · 0 + 2  ⇒  c = 2", "Limiti z leve in z desne pri 0 se morata ujemati."),
    ],
)


def _p1n12():
    r = 60
    A, B = (80, 110), (80 + r, 110)
    C = (80 + r / 2, 110 - r * math.sqrt(3) / 2)
    x0, y1, y2 = A[0] + r / 2, A[1] - r * math.sqrt(3) / 2, A[1] + r * math.sqrt(3) / 2
    lens = (f'<path d="M{x0:.1f},{y1:.1f} A{r},{r} 0 0,1 {x0:.1f},{y2:.1f} A{r},{r} 0 0,1 {x0:.1f},{y1:.1f} Z" fill="{MODRA}" fill-opacity="0.2"/>')
    d = [lens, f'<circle cx="{A[0]}" cy="{A[1]}" r="{r}" fill="none" stroke="currentColor"/>', f'<circle cx="{B[0]}" cy="{B[1]}" r="{r}" fill="none" stroke="currentColor"/>',
         f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]:.1f},{C[1]:.1f}" fill="none" stroke="currentColor" stroke-width="1.6"/>']
    for (x, y), t, dx, dy in ((A, "A", -14, 4), (B, "B", 5, 4), (C, "C", -4, -6)):
        d.append(f'<text x="{x + dx:.1f}" y="{y + dy:.1f}" font-size="12" font-style="italic" fill="currentColor">{t}</text>')
    d.append(f'<text x="{A[0] + r / 2 - 3:.1f}" y="{A[1] + 14}" font-size="12" font-style="italic" fill="currentColor">a</text>')
    d.append(f'<text x="22" y="66" font-size="12" font-style="italic" fill="currentColor">K₁</text><text x="190" y="66" font-size="12" font-style="italic" fill="currentColor">K₂</text>')
    return svg(220, 220, "".join(d), "Krožnici s središčema v A in B")


p1n12 = naloga(
    "12", "geometrijski_liki_telesa", 7,
    r"Na sliki je enakostranični trikotnik \(ABC\) s stranico \(a = 2\) cm. Vsaka od krožnic poteka skozi dve oglišči trikotnika in ima središče v tretjem oglišču. Krožnici omejujeta kroga \(K_1\) in \(K_2\). Izračunajte ploščino preseka \(K_1 \cap K_2\)."
    + _p1n12(),
    r"\(S = \left(\dfrac{8\pi}{3} - 2\sqrt{3}\right)\) cm² \(\approx 4{,}91\) cm²",
    [
        ("r = a = 2 cm", ""),
        (None, "Presek je sestavljen iz dveh skladnih krožnih odsekov. Tetiva skupnih točk obeh krožnic je iz središča vidna pod kotom 2 · 60° = 120°."),
        ("S<sub>i</sub> = " + U("πr<sup>2</sup> · 120°", "360°") + " = " + U("4π", "3") + " cm<sup>2</sup>", "Ploščina krožnega izseka."),
        ("S<sub>odsek</sub> = " + U("4π", "3") + " − " + U("1", "2") + " · 2<sup>2</sup> · sin 120° = " + U("4π", "3") + " − " + K("3"), "Od izseka odštejemo trikotnik."),
        ("!S = 2(" + U("4π", "3") + " − " + K("3") + ") = " + U("8π", "3") + " − 2" + K("3") + " ≈ 4,91 cm<sup>2</sup>", ""),
    ],
)

POLA1 = [p1n1, p1n2, p1n3, p1n4, p1n5, p1n6, p1n7, p1n8, p1n9, p1n10, p1n11, p1n12]

# =================================================================== IZPITNA POLA 2 (višja raven)


def _vr1(X, Y):
    b = 16 / math.pi ** 2
    f = lambda x: math.cos(2 * x)
    g = lambda x: b * (x - math.pi / 4) ** 2
    n = 40
    zg = " ".join(f"{X(math.pi / 4 * i / n):.1f},{Y(f(math.pi / 4 * i / n)):.1f}" for i in range(n + 1))
    sp = " ".join(f"{X(math.pi / 4 * i / n):.1f},{Y(g(math.pi / 4 * i / n)):.1f}" for i in reversed(range(n + 1)))
    return (f'<polygon points="{zg} {sp}" fill="{MODRA}" fill-opacity="0.2"/>' + krivulja(X, Y, f, -1, 2.5) + krivulja_omejena(X, Y, g, -0.3, 1.9, -1.5, 1.6, RDECA))


vr2n1 = naloga(
    "1", ["funkcije", "integralski_racun"], 13,
    r"Naloga 1 je obvezna. Dani sta funkciji s predpisom \(f(x) = \cos(2x) + a\) in \(g(x) = b\left(x - \dfrac{\pi}{4}\right)^2\), \(a \in \mathbb{R}\), \(b > 0\)."
    r"<br>1.1. V preglednico zapišite definicijski območji in zalogi vrednosti funkcij \(f\) in \(g\). (3 točke)"
    r"<br>1.2. Določite vrednost parametrov \(a\) in \(b\) tako, da bosta imeli funkciji \(f\) in \(g\) presečišči pri \(x_1 = 0\) in \(x_2 = \dfrac{\pi}{4}\). (4 točke)"
    r"<br>1.3. Naj bo \(a = 0\) in \(b = \dfrac{16}{\pi^2}\). Izračunajte ploščino območja med grafoma funkcij \(f\) in \(g\) med presečiščema. (6 točk)",
    r"1.1. \(D_f = D_g = \mathbb{R}\), \(Z_f = [a - 1, a + 1]\), \(Z_g = [0, \infty)\) &nbsp; 1.2. \(a = 0\), \(b = \dfrac{16}{\pi^2}\) &nbsp; 1.3. \(S = \dfrac{1}{2} - \dfrac{\pi}{12} \approx 0{,}2382\)",
    [
        "## 1.1",
        ("!D<sub>f</sub> = ℝ,  Z<sub>f</sub> = [a − 1, a + 1];  D<sub>g</sub> = ℝ,  Z<sub>g</sub> = [0, ∞)", "Kosinus zavzame vrednosti iz [−1, 1]; g je parabola s temenom (π/4, 0), odprta navzgor."),
        "## 1.2",
        ("x = " + U("π", "4") + ": cos " + U("π", "2") + " + a = 0  ⇒  a = 0", ""),
        ("x = 0: 1 + a = b · " + U("π<sup>2</sup>", "16"), ""),
        ("!a = 0,  b = " + U("16", "π<sup>2</sup>"), ""),
        "## 1.3",
        ("@slika", mreza((-1, 2.5), (-1.5, 1.6), _vr1, sirina=280, korak=0.5)),
        ("S = " + INT("π/4", "0") + "(cos 2x − " + U("16", "π<sup>2</sup>") + "(x − " + U("π", "4") + ")<sup>2</sup>) dx", "Na intervalu je graf f nad grafom g."),
        ("= " + U("1", "2") + "sin 2x" + MEJA("π/4", "0") + " − " + U("16", "3π<sup>2</sup>") + "(x − " + U("π", "4") + ")<sup>3</sup>" + MEJA("π/4", "0"), ""),
        ("= " + U("1", "2") + " − " + U("16", "3π<sup>2</sup>") + " · " + U("π<sup>3</sup>", "64"), ""),
        ("!S = " + U("1", "2") + " − " + U("π", "12") + " ≈ 0,2382", ""),
    ],
    snov=FUN + "kotne_razlaga.html",
)

vr2n2 = naloga(
    "2", ["verjetnostni_racun", "geometrijski_liki_telesa"], 14,
    r"Naloga 2 je obvezna. Dodekaeder je pravilni polieder, omejen z 12 pravilnimi petkotniki. Na vsako ploskev napišemo po eno izmed števil od 1 do 12, ki se ne ponavljajo."
    r"<br>2.1. Hkrati zakotalimo dva oštevilčena dodekaedra. Kolikšna je verjetnost dogodka \(A\), da je vsota števil na obeh zgornjih ploskvah praštevilo, manjše ali enako 5? (4 točke)"
    r"<br>2.2. En oštevilčeni dodekaeder zakotalimo 20-krat. Kolikšna je verjetnost dogodka \(B\), da se bo v teh 20 ponovitvah poskusa število 7 pojavilo na zgornji ploskvi natanko 3-krat? Rezultat zaokrožite na tri decimalna mesta. (4 točke)"
    r"<br>2.3. Naj bo dolžina roba dodekaedra enaka \(a = 6\) cm. Izračunajte vsoto dolžin vseh robov in površino tega dodekaedra. (6 točk)",
    r"2.1. \(P(A) = \dfrac{7}{144}\) &nbsp; 2.2. \(P(B) \approx 0{,}150\) &nbsp; 2.3. 180 cm, \(P \approx 743{,}25\) cm²",
    [
        "## 2.1",
        ("n = 12 · 12 = 144", ""),
        ("vsota 2: (1, 1);  3: (1, 2), (2, 1);  5: (1, 4), (4, 1), (2, 3), (3, 2)", "Praštevila do 5 so 2, 3 in 5."),
        ("!P(A) = " + U("7", "144"), ""),
        "## 2.2",
        ("!P(B) = " + BINOM(20, 3) + "(" + U("1", "12") + ")<sup>3</sup>(" + U("11", "12") + ")<sup>17</sup> ≈ 0,150", "Bernoullijeva formula, p = 1/12."),
        "## 2.3",
        ("" + U("12 · 5", "2") + " = 30 robov", "Vsak rob si delita dve ploskvi."),
        ("!l = 30 · 6 cm = 180 cm", ""),
        ("S<sub>5</sub> = " + U("5 · a · v<sub>a</sub>", "2") + ",  v<sub>a</sub> = " + U("a", "2") + " tan 54°", "Pravilni petkotnik razdelimo na 5 enakokrakih trikotnikov s središčnim kotom 72°."),
        ("!P = 12 S<sub>5</sub> = 15a<sup>2</sup> tan 54° ≈ 743,25 cm<sup>2</sup>", ""),
    ],
)

vr2n3 = naloga(
    "3", ["zaporedja_vrste", "funkcije"], 13,
    r"Naloga 3 je izbirna (izberete nalogo 3 ali 4). Naj bo \(\{a_n\}\) geometrijsko zaporedje s kvocientom \(q = e^2\) in prvim členom \(a_1 = 1\). Naj bo dano še zaporedje s splošnim členom \(b_n = \ln(a_n)\)."
    r"<br>3.1. Zapišite splošni člen zaporedja \(\{a_n\}\) in dokažite, da je zaporedje \(\{b_n\}\) aritmetično z diferenco \(d = 2\). (4 točke)"
    r"<br>3.2. Izračunajte vsoto prvih 100 členov zaporedja \(\{b_n\}\). (2 točki)"
    r"<br>3.3. Dokažite, da za poljuben par naravnih števil \(m\), \(n\) velja, da \(b_m\) in \(b_n\) nista tuji si števili. (3 točke)"
    r"<br>3.4. Naj bo za vsako naravno število \(n\) \(p_n\) polinom, definiran s predpisom \(p_n(x) = b_1 + b_2x + b_3x^2 + \ldots + b_{n+1}x^n\). Dokažite, da ima za vsako naravno število \(n\) polinom \(p_n\) na intervalu \([0, \infty)\) natanko eno ničlo. (4 točke)",
    r"3.1. \(a_n = e^{2(n-1)}\), \(b_n = 2n - 2\) &nbsp; 3.2. 9900",
    [
        "## 3.1",
        ("!a<sub>n</sub> = (e<sup>2</sup>)<sup>n−1</sup> = e<sup>2(n−1)</sup>", ""),
        ("b<sub>n</sub> = ln e<sup>2n−2</sup> = 2n − 2", ""),
        ("!b<sub>n+1</sub> − b<sub>n</sub> = 2", "Razlika je konstantna, zaporedje je aritmetično z d = 2."),
        "## 3.2",
        ("!s<sub>100</sub> = " + U("100", "2") + "(0 + 198) = 9900", "b₁ = 0, b₁₀₀ = 198."),
        "## 3.3",
        ("!b<sub>m</sub> = 2(m − 1),  b<sub>n</sub> = 2(n − 1)", "Obe števili sta sodi, zato je 2 njun skupni delitelj in nista tuji."),
        "## 3.4",
        ("p<sub>n</sub>(x) = 0 + 2x + 4x<sup>2</sup> + … + 2nx<sup>n</sup> = 2x(1 + 2x + … + nx<sup>n−1</sup>)", ""),
        (None, "Za x ≥ 0 je q(x) = 1 + 2x + … + nx^(n−1) ≥ 1 > 0, zato q na [0, ∞) nima ničel."),
        ("!x = 0 je edina ničla p<sub>n</sub> na [0, ∞)", ""),
    ],
    snov=FUN + "eksponentna_razlaga.html",
)


def _vr4():
    k = 26
    A, B, C = (0, 0), (3, 0), (1, 2)
    Bp = (2 * B[0] - A[0], 2 * B[1] - A[1])
    Cp = (2 * C[0] - B[0], 2 * C[1] - B[1])
    Ap = (2 * A[0] - C[0], 2 * A[1] - C[1])
    X = lambda x: 40 + k * (x + 1)
    Y = lambda y: 20 + k * (4 - y)
    pts = lambda *t: " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in t)
    d = [f'<polygon points="{pts(Ap, Bp, Cp)}" fill="none" stroke="currentColor" stroke-dasharray="5 4"/>',
         f'<polygon points="{pts(A, B, C)}" fill="{MODRA}" fill-opacity="0.15"/>',
         crta(X, Y, *A, *Bp, "currentColor", debelina=1), crta(X, Y, *B, *Cp, "currentColor", debelina=1), crta(X, Y, *C, *Ap, "currentColor", debelina=1),
         puscica(X, Y, *A, *B, "c⃗", 1.4, -0.4), puscica(X, Y, *B, *C, "a⃗", 2.1, 1.2), puscica(X, Y, *C, *A, "b⃗", 0.05, 1.1)]
    for (x, y), t, dx, dy in ((A, "A", -6, 16), (B, "B", -2, 16), (C, "C", -14, -4), (Ap, "A′", -18, 4), (Bp, "B′", 4, 14), (Cp, "C′", -4, -6)):
        d.append(f'<text x="{X(x) + dx:.1f}" y="{Y(y) + dy:.1f}" font-size="12" font-style="italic" fill="currentColor">{t}</text>')
    return svg(260, 200, "".join(d), "Trikotnika ABC in A′B′C′")


vr2n4 = naloga(
    "4", ["vektorji_ravnina_prostor", "geometrijski_liki_telesa"], 13,
    r"Naloga 4 je izbirna (izberete nalogo 3 ali 4). V trikotniku \(ABC\) naj bo \(\vec{a} = \overrightarrow{BC}\), \(\vec{b} = \overrightarrow{CA}\) in \(\vec{c} = \overrightarrow{AB}\). Točke \(A'\), \(B'\) in \(C'\) konstruiramo tako, da je \(\overrightarrow{AB'} = 2\overrightarrow{AB}\), \(\overrightarrow{BC'} = 2\overrightarrow{BC}\) in \(\overrightarrow{CA'} = 2\overrightarrow{CA}\)."
    + _vr4()
    + r"4.1. Izrazite vektorje \(\overrightarrow{A'B'}\), \(\overrightarrow{B'C'}\) in \(\overrightarrow{C'A'}\) kot linearne kombinacije vektorjev \(\vec{a}\), \(\vec{b}\) in \(\vec{c}\). (3 točke)"
    r"<br>4.2. Izračunajte ploščino in obseg trikotnika \(B'BC'\), če je \(|\vec{a}| = 2\), \(|\vec{c}| = 3\) in kot \(CBB'\) meri 133°. Rezultata zapišite na 4 mesta natančno. (7 točk)"
    r"<br>4.3. V kakšnem razmerju sta ploščini trikotnikov \(ABC\) in \(A'B'C'\)? (3 točke)",
    r"4.1. \(2\vec{c} - \vec{b}\), \(2\vec{a} - \vec{c}\), \(2\vec{b} - \vec{a}\) &nbsp; 4.2. \(S \approx 4{,}388\), \(o \approx 13{,}43\) &nbsp; 4.3. \(1 : 7\)",
    [
        "## 4.1",
        ("A′B′⃗ = A′A⃗ + AB′⃗ = −b⃗ + 2c⃗", "A′ leži na podaljšku CA za A, |AA′| = |CA|."),
        ("!A′B′⃗ = 2c⃗ − b⃗,  B′C′⃗ = 2a⃗ − c⃗,  C′A′⃗ = 2b⃗ − a⃗", "Analogno za ostala dva vektorja."),
        "## 4.2",
        ("|BB′| = |c⃗| = 3,  |BC′| = 2|a⃗| = 4,  ∠B′BC′ = 133°", ""),
        ("!S = " + U("1", "2") + " · 3 · 4 · sin 133° ≈ 4,388", ""),
        ("|B′C′|<sup>2</sup> = 9 + 16 − 24 cos 133° ≈ 41,37  ⇒  |B′C′| ≈ 6,432", "Kosinusni izrek."),
        ("!o ≈ 3 + 4 + 6,432 ≈ 13,43", ""),
        "## 4.3",
        ("S<sub>B′BC′</sub> = " + U("1", "2") + " · |c⃗| · 2|a⃗| · sin(180° − β) = 2S<sub>ABC</sub>", "Enako velja za ostala dva zunanja trikotnika."),
        ("S<sub>A′B′C′</sub> = S<sub>ABC</sub> + 3 · 2S<sub>ABC</sub> = 7S<sub>ABC</sub>", ""),
        ("!S<sub>ABC</sub> : S<sub>A′B′C′</sub> = 1 : 7", ""),
    ],
)

POLE = [
    ("osnovna", 1, POLA1),
    ("visja", 1, POLA1),
    ("visja", 2, [vr2n1, vr2n2, vr2n3, vr2n4]),
]
