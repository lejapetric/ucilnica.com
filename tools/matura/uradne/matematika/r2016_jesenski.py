# Jesenski rok 2016, prave pole RIC: M162-401-1-1 (osnovna), M162-402-1-1 in M162-402-1-2 (višja)
# Stara oblika mature: obe ravni imata enako izpitno polo 1 (12 nalog, 80 točk), višja raven še polo 2 (4 naloge, 40 točk).
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M162-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, MEJA, LIM, BINOM, SISTEM, naloga, tabela, mreza, krivulja, parametricna, tocka, svg, MODRA, RDECA
from slike import krivulja_omejena, crta, poligon

LETO, ROK = 2016, "jesenski"
RIC = {
}
FUN = "/views/matematika/snov/funkcije/"

# =================================================================== IZPITNA POLA 1 (obe ravni)
p1n1 = naloga(
    "1", "algebrski_izrazi_enacbe_neenacbe", 5,
    r"Rešite sistem dveh linearnih enačb \(2x - 3y = 5\), \(y = \dfrac{1}{2}x - 2\).",
    r"\(x = -2\), \(y = -3\)",
    [
        ("2x − 3(" + U("1", "2") + "x − 2) = 5", "Vstavimo drugo enačbo v prvo."),
        (U("1", "2") + "x + 6 = 5  ⇒  x = −2", ""),
        ("!x = −2,  y = −3", ""),
    ],
)

p1n2 = naloga(
    "2", "stevilske_mnozice", 8,
    r"Vsako število v levem stolpcu preglednice je enako enemu številu v desnem stolpcu. Izrazi v desnem stolpcu so označeni s črkami od A do K. V preglednico v za to namenjen prostor vpišite črko izraza, ki je enak izrazu v levem stolpcu preglednice (prva vrstica je že pravilno izpolnjena)."
    + tabela(["Število", "Črka"], [[r"\(\dfrac{3}{2}\)", "D"], ["1", ""], ["−1", ""], [r"\(\dfrac{4}{33}\)", ""], [r"\(\dfrac{1 + \mathrm{i}}{\mathrm{i}}\)", ""], ["0", ""], ["120", ""], ["0,8", ""], ["3", ""]])
    + r"(A) \(0{,}\overline{12}\), (B) \(|-3|\), (C) \(\dfrac{16}{45}\), (D) \(\dfrac{21}{14}\), (E) \(5!\), (F) \(1 - \mathrm{i}\), (G) \(-1 - \mathrm{i}\), (H) \(\dfrac{2/3}{5/6}\), (I) \(\cos 900^\circ\), (J) \(\sin(5\pi)\), (K) \(0{,}\overline{9}\)",
    r"K, I, A, F, J, E, H, B",
    [
        ("!1 = 0,999…: K", "x = 0,999… ⇒ 10x − x = 9 ⇒ x = 1."),
        ("!cos 900° = cos(2 · 360° + 180°) = −1: I", ""),
        ("!0,1212… = " + U("12", "99") + " = " + U("4", "33") + ": A", ""),
        ("!" + U("1 + i", "i") + " = " + U("(1 + i)(−i)", "1") + " = 1 − i: F", ""),
        ("!sin(5π) = 0: J", ""),
        ("!5! = 120: E", ""),
        ("!" + U("2/3", "5/6") + " = " + U("2", "3") + " · " + U("6", "5") + " = " + U("4", "5") + " = 0,8: H", ""),
        ("!|−3| = 3: B", ""),
    ],
)


def _p1n3(X, Y):
    return (tocka(X, Y, 2, 1, "z", 5, -5) + tocka(X, Y, -3, 2, "w", -6, -8)
            + crta(X, Y, 2, 0, 2, 1, "currentColor", crtkano=True, debelina=1) + crta(X, Y, 0, 1, 2, 1, "currentColor", crtkano=True, debelina=1)
            + crta(X, Y, -3, 0, -3, 2, "currentColor", crtkano=True, debelina=1) + crta(X, Y, 0, 2, -3, 2, "currentColor", crtkano=True, debelina=1))


p1n3 = naloga(
    "3", "stevilske_mnozice", 7,
    r"Nalogo rešujte brez uporabe računala. Na sliki sta števili \(z\) in \(w\) v kompleksni ravnini. Zapišite ju in izračunajte \(z \cdot w\), \(z \cdot w^{-1}\), \(|z|\) in \(\overline{w}\)."
    + mreza((-4, 3), (-1, 3), _p1n3, sirina=240),
    r"\(z = 2 + \mathrm{i}\), \(w = -3 + 2\mathrm{i}\), \(zw = -8 + \mathrm{i}\), \(zw^{-1} = -\frac{4}{13} - \frac{7}{13}\mathrm{i}\), \(|z| = \sqrt{5}\), \(\overline{w} = -3 - 2\mathrm{i}\)",
    [
        ("!z = 2 + i,  w = −3 + 2i", ""),
        ("!z · w = −6 + 4i − 3i + 2i<sup>2</sup> = −8 + i", ""),
        ("z · w<sup>−1</sup> = " + U("2 + i", "−3 + 2i") + " = " + U("(2 + i)(−3 − 2i)", "(−3 + 2i)(−3 − 2i)") + " = " + U("−4 − 7i", "13"), "Razširimo s konjugirano vrednostjo imenovalca."),
        ("!z · w<sup>−1</sup> = −" + U("4", "13") + " − " + U("7", "13") + "i", ""),
        ("!|z| = " + K("4 + 1") + " = " + K("5") + ",  w̄ = −3 − 2i", ""),
    ],
)

p1n4 = naloga(
    "4", "funkcije", 7,
    r"Zveza med Fahrenheitovo lestvico [°F] in Celzijevo lestvico [°C] je formula \(F = \dfrac{9C + 160}{5}\)."
    r"<br>4.1. Koliko stopinj °F je pri 37 °C? (1)"
    r"<br>4.2. Koliko stopinj °C je pri 59 °F? (2)"
    r"<br>4.3. Pri kateri temperaturi kažeta oba termometra enako vrednost? (4)",
    r"4.1. 98,6 °F &nbsp; 4.2. 15 °C &nbsp; 4.3. −40°",
    [
        "## 4.1",
        ("!F = " + U("9 · 37 + 160", "5") + " = 98,6 °F", ""),
        "## 4.2",
        ("59 = " + U("9C + 160", "5") + "  ⇒  9C = 135", ""),
        ("!C = 15 °C", ""),
        "## 4.3",
        ("C = " + U("9C + 160", "5") + "  ⇒  4C + 160 = 0", ""),
        ("!C = F = −40", ""),
    ],
    snov=FUN + "linearna_razlaga.html",
)


def _p1n5(X, Y):
    s = 2 / math.sqrt(5)
    return (parametricna(X, Y, math.cos, math.sin, 0, 2 * math.pi, "currentColor") + parametricna(X, Y, lambda t: 2 * math.cos(t), lambda t: 2 * math.sin(t), 0, 2 * math.pi, "currentColor")
            + parametricna(X, Y, lambda t: 2 * math.cos(t), math.sin, 0, 2 * math.pi) + parametricna(X, Y, math.cos, lambda t: 2 * math.sin(t), 0, 2 * math.pi, RDECA)
            + tocka(X, Y, 0, -1, "A", -14, 14) + tocka(X, Y, 2, 0, "B", 4, -5) + tocka(X, Y, s, -s, "C", 5, 4))


p1n5 = naloga(
    "5", "stoznice", 8,
    r"Na sliki so štiri stožnice: dve krožnici s središčem v izhodišču in dve elipsi s središčem v izhodišču. Na sliki so označene točke \(A\), \(B\) in \(C\): \(A\) je spodnje presečišče manjše krožnice z ordinatno osjo, \(B\) desno presečišče večje krožnice z abscisno osjo, \(C\) pa presečišče obeh elips v 4. kvadrantu."
    + mreza((-2.5, 2.5), (-2.5, 2.5), _p1n5, sirina=240)
    + r"5.1. Zapišite enačbe vseh stožnic na sliki. (4)"
    r"<br>5.2. Na sliki so označene točke \(A\), \(B\) in \(C\). Zapišite jih s koordinatami. (4)",
    r"5.1. \(x^2 + y^2 = 1\), \(x^2 + y^2 = 4\), \(\frac{x^2}{4} + y^2 = 1\), \(x^2 + \frac{y^2}{4} = 1\) &nbsp; 5.2. \(A(0, -1)\), \(B(2, 0)\), \(C\left(\frac{2\sqrt{5}}{5}, -\frac{2\sqrt{5}}{5}\right)\)",
    [
        "## 5.1",
        ("!x<sup>2</sup> + y<sup>2</sup> = 1,  x<sup>2</sup> + y<sup>2</sup> = 4", "Polmera krožnic sta 1 in 2."),
        ("!" + U("x<sup>2</sup>", "4") + " + y<sup>2</sup> = 1,  x<sup>2</sup> + " + U("y<sup>2</sup>", "4") + " = 1", "Polosi elips sta 2 in 1."),
        "## 5.2",
        ("!A(0, −1),  B(2, 0)", ""),
        (U("x<sup>2</sup>", "4") + " + y<sup>2</sup> = x<sup>2</sup> + " + U("y<sup>2</sup>", "4") + "  ⇒  x<sup>2</sup> = y<sup>2</sup>", "Odštejemo enačbi elips."),
        (U("5x<sup>2</sup>", "4") + " = 1  ⇒  x<sup>2</sup> = " + U("4", "5"), ""),
        ("!C(" + U("2" + K("5"), "5") + ", −" + U("2" + K("5"), "5") + ")", "C je v 4. kvadrantu: x > 0, y < 0."),
    ],
)


def _p1n6():
    k = 22
    A, B = (20, 180), (20 + 6 * k, 180)
    C = (20 + 3 * k, 180 - math.sqrt(40) * k)
    D = (20 + 3 * k, 180)
    t = ((B[0] - A[0]) * (C[0] - A[0]) + (B[1] - A[1]) * (C[1] - A[1])) / ((C[0] - A[0]) ** 2 + (C[1] - A[1]) ** 2)
    E = (A[0] + t * (C[0] - A[0]), A[1] + t * (C[1] - A[1]))
    r = lambda p: (round(p[0], 1), round(p[1], 1))
    A, B, C, D, E = map(r, (A, B, C, D, E))
    napisi = [(A[0] - 12, A[1] + 12, "A"), (B[0] + 4, B[1] + 12, "B"), (C[0] - 4, C[1] - 6, "C"), (D[0] - 4, D[1] + 14, "D"), (E[0] - 14, E[1], "E")]
    return poligon([A, B, C], napisi, sirina=190, visina=200, crtkano=[(C[0], C[1], D[0], D[1]), (B[0], B[1], E[0], E[1])])


p1n6 = naloga(
    "6", "geometrijski_liki_telesa", 7,
    r"V enakokrakem trikotniku \(ABC\) merita kraka \(AC\) in \(BC\) 7 cm, osnovnica \(AB\) pa 6 cm. Točka \(D\) je razpolovišče osnovnice \(AB\). Točka \(E\) je nožišče (pravokotna projekcija točke \(B\) na stranico \(AC\)) višine na stranico \(AC\). Narišite skico."
    r"<br>6.1. Dokažite, da sta trikotnika \(ADC\) in \(AEB\) podobna. (2)"
    r"<br>6.2. Brez računala izračunajte razdaljo od oglišča \(B\) do nasprotnega kraka. Rezultat naj bo točen. (5)",
    r"6.2. \(|BE| = \dfrac{12\sqrt{10}}{7}\) cm",
    [
        "## 6.1",
        ("@slika", _p1n6()),
        (None, "Oba trikotnika sta pravokotna (pri D in pri E) in imata skupni kot ob oglišču A. Ujemata se v dveh kotih, zato sta podobna."),
        "## 6.2",
        ("|CD| = " + K("7<sup>2</sup> − 3<sup>2</sup>") + " = 2" + K("10") + " cm", "Pitagorov izrek v trikotniku ADC."),
        ("|AC| : |AB| = |CD| : |BE|", "Razmerje enakoležnih stranic (hipotenuza : hipotenuza = kateta : kateta)."),
        ("!|BE| = " + U("6 · 2" + K("10"), "7") + " = " + U("12" + K("10"), "7") + " cm", ""),
    ],
)


def _p1n7(X, Y):
    return (krivulja(X, Y, lambda x: math.log(x + 1, 3) - 1, -0.97, 9) + crta(X, Y, -1, -4, -1, 2.5, "currentColor", crtkano=True, debelina=1)
            + tocka(X, Y, 2, 0, "", 0, 0) + tocka(X, Y, 0, -1, "", 0, 0) + tocka(X, Y, 8, 1, "A(8, 1)", -26, -8))


p1n7 = naloga(
    "7", "funkcije", 7,
    r"Dana je funkcija \(f\) s predpisom \(f(x) = \log_3(x + 1) - 1\). Izračunajte ničlo, začetno vrednost in absciso točke \(A(x, 1)\). Narišite graf funkcije \(f\). Zapišite definicijsko območje in asimptoto.",
    r"ničla \(x = 2\), \(f(0) = -1\), \(A(8, 1)\), \(D_f = (-1, \infty)\), asimptota \(x = -1\)",
    [
        ("!log<sub>3</sub>(x + 1) = 1  ⇒  x + 1 = 3  ⇒  x = 2", "Ničla."),
        ("!f(0) = log<sub>3</sub> 1 − 1 = −1", "Začetna vrednost."),
        ("!log<sub>3</sub>(x + 1) = 2  ⇒  x + 1 = 9  ⇒  x = 8", "Točka A(8, 1)."),
        ("!D<sub>f</sub> = (−1, ∞),  asimptota x = −1", "x + 1 > 0"),
        ("@slika", mreza((-2, 9), (-4, 2.5), _p1n7, sirina=300)),
    ],
    snov=FUN + "logaritemska_razlaga.html",
)

p1n8 = naloga(
    "8", "diferencialni_racun", 5,
    r"Kolikšen mora biti parameter \(a\) funkcije s predpisom \(f(x) = \dfrac{ax^2 - 1}{x^4}\), da bo imela funkcija ekstrem pri \(x = 1\)?",
    r"\(a = 2\)",
    [
        ("f(x) = ax<sup>−2</sup> − x<sup>−4</sup>", ""),
        ("f′(x) = −2ax<sup>−3</sup> + 4x<sup>−5</sup>", ""),
        ("f′(1) = −2a + 4 = 0", "V ekstremu je odvod enak 0."),
        ("!a = 2", "Preverimo: f′(x) = 4(1 − x²)/x⁵ pri x = 1 spremeni predznak, torej je tam res ekstrem (maksimum)."),
    ],
)


def _sestkotnik():
    c, r = (100, 95), 70
    T = [(c[0] + r * math.cos(math.radians(180 + 60 * i)), c[1] - r * math.sin(math.radians(180 + 60 * i))) for i in range(6)]
    # oglišča: A spodaj levo, nato B, C, D, E, F v nasprotni smeri urinega kazalca (T[0] je skrajno levo)
    A, B, C, D, E, F = [T[(i + 1) % 6] for i in range(6)]
    pts = [tuple(round(v, 1) for v in p) for p in (A, B, C, D, E, F)]
    napisi = [(pts[0][0] - 6, pts[0][1] + 16, "A"), (pts[1][0] - 2, pts[1][1] + 16, "B"), (pts[2][0] + 6, pts[2][1] + 4, "C"),
              (pts[3][0] - 2, pts[3][1] - 6, "D"), (pts[4][0] - 6, pts[4][1] - 6, "E"), (pts[5][0] - 14, pts[5][1] + 4, "F")]
    return poligon(pts, napisi, sirina=200, visina=190, crtkano=[(pts[0][0], pts[0][1], pts[2][0], pts[2][1]), (pts[0][0], pts[0][1], pts[4][0], pts[4][1])])


p1n9 = naloga(
    "9", "vektorji_ravnina_prostor", 7,
    r"V pravilnem šestkotniku \(ABCDEF\) meri stranica \(a = 4\). Vektorja \(\overrightarrow{AE}\) in \(\overrightarrow{AC}\) zapišite kot linearno kombinacijo vektorjev \(\overrightarrow{AB} = \vec{a}\) in \(\overrightarrow{AF} = \vec{b}\). Izračunajte natančno dolžino vektorja \(\overrightarrow{AC}\) in skalarni produkt \(\overrightarrow{AC} \cdot \overrightarrow{AE}\).",
    r"\(\overrightarrow{AE} = \vec{a} + 2\vec{b}\), \(\overrightarrow{AC} = 2\vec{a} + \vec{b}\), \(|\overrightarrow{AC}| = 4\sqrt{3}\), \(\overrightarrow{AC} \cdot \overrightarrow{AE} = 24\)",
    [
        ("@slika", _sestkotnik()),
        ("BC⃗ = a⃗ + b⃗,  FE⃗ = a⃗ + b⃗", "Stranici BC in FE sta vzporedni z diagonalo AD, ki je dvakrat daljša od stranice."),
        ("!AC⃗ = AB⃗ + BC⃗ = 2a⃗ + b⃗,  AE⃗ = AF⃗ + FE⃗ = a⃗ + 2b⃗", ""),
        ("a⃗ · b⃗ = 4 · 4 · cos 120° = −8", "Notranji kot pravilnega šestkotnika meri 120°."),
        ("|AC⃗|<sup>2</sup> = 4 · 16 + 4 · (−8) + 16 = 48", ""),
        ("!|AC⃗| = 4" + K("3"), ""),
        ("!AC⃗ · AE⃗ = 2a<sup>2</sup> + 5a⃗ · b⃗ + 2b<sup>2</sup> = 32 − 40 + 32 = 24", ""),
    ],
)


def _p1n10(X, Y):
    n = 40
    zg = " ".join(f"{X(i / n):.1f},{Y(math.sqrt(i / n)):.1f}" for i in range(n + 1))
    sp = " ".join(f"{X(i / n):.1f},{Y((i / n) ** 2):.1f}" for i in reversed(range(n + 1)))
    return (f'<polygon points="{zg} {sp}" fill="{MODRA}" fill-opacity="0.2"/>' + krivulja(X, Y, lambda x: x * x, 0, 1.7)
            + krivulja(X, Y, math.sqrt, 0, 2.5, RDECA) + crta(X, Y, -0.5, -0.5, 2.5, 2.5, "currentColor", crtkano=True, debelina=1))


p1n10 = naloga(
    "10", ["funkcije", "integralski_racun"], 8,
    r"Graf funkcije \(f\colon [0, \infty) \to \mathbb{R}\) s predpisom \(f(x) = x^2\) prezrcalimo prek simetrale lihih kvadrantov \(y = x\). Tako dobimo graf funkcije \(g\)."
    r"<br>10.1. Zapišite predpis funkcije \(g\). (2)"
    r"<br>10.2. Izračunajte ploščino območja, ki ga oklepata grafa funkcij \(f\) in \(g\). (6)",
    r"10.1. \(g(x) = \sqrt{x}\) &nbsp; 10.2. \(S = \dfrac{1}{3}\)",
    [
        "## 10.1",
        ("!g(x) = " + K("x"), "Zrcaljenje čez y = x da inverzno funkcijo: x = y², y ≥ 0."),
        ("@slika", mreza((-0.5, 2.5), (-0.5, 2.5), _p1n10, sirina=200, korak=0.5)),
        "## 10.2",
        ("S = " + INT("1", "0") + "(" + K("x") + " − x<sup>2</sup>) dx", "Grafa se sekata v (0, 0) in (1, 1)."),
        ("= (" + U("2", "3") + "x<sup>3/2</sup> − " + U("x<sup>3</sup>", "3") + ")" + MEJA("1", "0") + " = " + U("2", "3") + " − " + U("1", "3"), ""),
        ("!S = " + U("1", "3"), ""),
    ],
)

p1n11 = naloga(
    "11", "verjetnostni_racun", 5,
    r"Hkrati vržemo dve pošteni igralni kocki. Izračunajte verjetnosti dogodkov<br>\(A\) – kocki pokažeta enako število pik,<br>\(B\) – vsaj na eni kocki pade sodo število pik,<br>\(C\) – vsota pik na obeh kockah je 8.",
    r"\(P(A) = \dfrac{1}{6}\), \(P(B) = \dfrac{3}{4}\), \(P(C) = \dfrac{5}{36}\)",
    [
        ("n = 6 · 6 = 36", ""),
        ("!P(A) = " + U("6", "36") + " = " + U("1", "6"), ""),
        ("!P(B) = 1 − " + U("3 · 3", "36") + " = " + U("3", "4"), "Nasprotni dogodek: na obeh kockah liho število."),
        ("!P(C) = " + U("5", "36"), "(2, 6), (3, 5), (4, 4), (5, 3), (6, 2)."),
    ],
)

p1n12 = naloga(
    "12", "zaporedja_vrste", 6,
    r"Izračunajte vsoto členov \(a_{21} + a_{22} + \ldots + a_{150}\) aritmetičnega zaporedja, če je \(a_4 = 17\) in \(a_5 + a_7 = 50\).",
    r"44590",
    [
        ("a<sub>1</sub> + 3d = 17,  2a<sub>1</sub> + 10d = 50", ""),
        ("d = 4,  a<sub>1</sub> = 5", ""),
        ("a<sub>21</sub> = 85,  a<sub>150</sub> = 601,  število členov 130", ""),
        ("!s = " + U("130", "2") + "(85 + 601) = 44590", ""),
    ],
)

POLA1 = [p1n1, p1n2, p1n3, p1n4, p1n5, p1n6, p1n7, p1n8, p1n9, p1n10, p1n11, p1n12]

# =================================================================== IZPITNA POLA 2 (višja raven)
vr2n1 = naloga(
    "1", "geometrijski_liki_telesa", 13,
    r"Naloga 1 je obvezna. Rešite naslednje naloge iz geometrije."
    r"<br>1.1. V krog s polmerom 3,75 cm včrtamo pravokotnik, katerega stranici sta v razmerju \(4 : 3\). Izračunajte obseg pravokotnika. Koliko odstotkov ploščine kroga predstavlja ploščina pravokotnika? (3 točke)"
    r"<br>1.2. V rombu je razlika dolžin diagonal 2 cm, njegova ploščina pa meri 20 cm². Izračunajte dolžini diagonal in njegovo stranico. Rezultati naj bodo točni. (6 točk)"
    r"<br>1.3. Stranice trikotnika predstavljajo prve tri člene aritmetičnega zaporedja z diferenco 4. Ploščina trikotnika je 96 cm². Izračunajte dolžine stranic. (4 točke)",
    r"1.1. \(o = 21\) cm, približno 61 % &nbsp; 1.2. \(e = (\sqrt{41} + 1)\) cm, \(f = (\sqrt{41} - 1)\) cm, \(a = \sqrt{21}\) cm &nbsp; 1.3. 12 cm, 16 cm, 20 cm",
    [
        "## 1.1",
        ("(4k)<sup>2</sup> + (3k)<sup>2</sup> = 7,5<sup>2</sup>  ⇒  k = 1,5", "Diagonala pravokotnika je premer kroga."),
        ("!o = 2(6 + 4,5) = 21 cm", ""),
        ("!" + U("6 · 4,5", "π · 3,75<sup>2</sup>") + " ≈ 0,611 ≈ 61 %", ""),
        "## 1.2",
        (U("ef", "2") + " = 20,  e − f = 2  ⇒  e<sup>2</sup> − 2e − 40 = 0", ""),
        ("!e = (" + K("41") + " + 1) cm,  f = (" + K("41") + " − 1) cm", ""),
        ("a<sup>2</sup> = (" + U("e", "2") + ")<sup>2</sup> + (" + U("f", "2") + ")<sup>2</sup> = " + U("(e − f)<sup>2</sup> + 2ef", "4") + " = " + U("4 + 80", "4") + " = 21", "Diagonali romba se razpolavljata pod pravim kotom."),
        ("!a = " + K("21") + " cm", ""),
        "## 1.3",
        ("a = b − 4,  c = b + 4,  s = " + U("3b", "2"), ""),
        ("S<sup>2</sup> = " + U("3b", "2") + " · (" + U("b", "2") + " + 4) · " + U("b", "2") + " · (" + U("b", "2") + " − 4) = 96<sup>2</sup>", "Heronov obrazec."),
        ("b<sup>4</sup> − 64b<sup>2</sup> − 49152 = 0  ⇒  b<sup>2</sup> = 256", ""),
        ("!a = 12 cm,  b = 16 cm,  c = 20 cm", "Trikotnik je pravokoten: 12 · 16 / 2 = 96."),
    ],
)

vr2n2 = naloga(
    "2", ["funkcije", "diferencialni_racun"], 13,
    r"Naloga 2 je obvezna. Naj bosta podani funkciji \(f, g\colon \mathbb{R} \to \mathbb{R}\) s predpisoma \(f(x) = x^2 + \cos x\) in \(g(x) = \dfrac{3x^2 + 2x^3}{6}\). Naj bo še funkcija \(h\) definirana s predpisom \(h(x) = \dfrac{x \cdot f'(x)}{g'(x) - x}\)."
    r"<br>2.1. Dokažite, da je \(h(x) = 2 - \dfrac{\sin x}{x}\), in zapišite definicijsko območje funkcije \(h\). (4 točke)"
    r"<br>2.2. Izračunajte limito \(\lim\limits_{x\to 0} h(x)\). (3 točke)"
    r"<br>2.3. Dokažite, da je funkcija \(h\) soda. (2 točki)"
    r"<br>2.4. Dokažite, da funkcija \(h\) nima ničel. (4 točke)",
    r"2.1. \(D_h = \mathbb{R} \setminus \{0\}\) &nbsp; 2.2. 1",
    [
        "## 2.1",
        ("f′(x) = 2x − sin x,  g′(x) = x + x<sup>2</sup>", ""),
        ("h(x) = " + U("x(2x − sin x)", "x<sup>2</sup>") + " = 2 − " + U("sin x", "x"), ""),
        ("!D<sub>h</sub> = ℝ \\ {0}", "Imenovalec g′(x) − x = x² mora biti različen od 0."),
        "## 2.2",
        ("!" + LIM("x→0") + " h(x) = 2 − " + LIM("x→0") + U("sin x", "x") + " = 2 − 1 = 1", ""),
        "## 2.3",
        ("!h(−x) = 2 − " + U("sin(−x)", "−x") + " = 2 − " + U("sin x", "x") + " = h(x)", "Sinus je lih."),
        "## 2.4",
        ("|sin x| < |x|  za x ≠ 0  ⇒  " + U("sin x", "x") + " < 1", ""),
        ("!h(x) > 2 − 1 = 1 > 0", "h je povsod v definicijskem območju večja od 1, zato nima ničel."),
    ],
    snov=FUN + "kotne_razlaga.html",
)


def _vr3(X, Y):
    f = lambda x: abs(x + 2) + abs(1 - x)
    return krivulja(X, Y, f, -4.5, 3.5) + tocka(X, Y, -2, 3, "", 0, 0) + tocka(X, Y, 1, 3, "", 0, 0) + crta(X, Y, -4.5, 5.4, 3.5, 5.4, RDECA, crtkano=True, debelina=1)


vr2n3 = naloga(
    "3", ["funkcije", "algebrski_izrazi_enacbe_neenacbe"], 14,
    r"Naloga 3 je izbirna (izberete nalogo 3 ali 4). Dana je funkcija \(f\colon \mathbb{R} \to \mathbb{R}\) s predpisom \(f(x) = |x + 2| + |1 - x|\)."
    r"<br>3.1. Zapišite predpis funkcije \(f\) brez absolutne vrednosti. (3 točke)"
    r"<br>3.2. Narišite graf funkcije \(f\). (3 točke)"
    r"<br>3.3. Rešite enačbo \(f(x) = 5{,}4\). (4 točke)"
    r"<br>3.4. Za katere vrednosti parametra \(a\) enačba \(|x + 2| + |1 - x| = a^3 - 5\) nima rešitve? (4 točke)",
    r"3.3. \(x_1 = -3{,}2\), \(x_2 = 2{,}2\) &nbsp; 3.4. \(a \in (-\infty, 2)\)",
    [
        "## 3.1",
        ("!f(x) = −2x − 1 za x < −2;  3 za −2 ≤ x ≤ 1;  2x + 1 za x > 1", "Ničli izrazov v absolutnih vrednostih sta −2 in 1."),
        "## 3.2",
        ("@slika", mreza((-4.5, 3.5), (-1, 7), _vr3, sirina=240)),
        "## 3.3",
        ("−2x − 1 = 5,4  ⇒  x = −3,2;   2x + 1 = 5,4  ⇒  x = 2,2", "Na srednjem intervalu je f = 3 ≠ 5,4."),
        ("!x<sub>1</sub> = −3,2,  x<sub>2</sub> = 2,2", ""),
        "## 3.4",
        ("Z<sub>f</sub> = [3, ∞)", ""),
        ("a<sup>3</sup> − 5 < 3  ⇔  a<sup>3</sup> < 8", "Enačba nima rešitve, če desna stran ni v zalogi vrednosti."),
        ("!a ∈ (−∞, 2)", ""),
    ],
)

vr2n4 = naloga(
    "4", "verjetnostni_racun", 14,
    r"Naloga 4 je izbirna (izberete nalogo 3 ali 4). Rešite nalogi iz verjetnosti."
    r"<br>4.1. Imamo 10 kroglic, ki jih označimo s števili od 1 do 10 (različne kroglice prejmejo različne oznake). Vse kroglice damo v vrečo in jih premešamo. Iz vreče nato naključno izvlečemo 2 kroglici. Izračunajte verjetnost \(P(A)\), da je vsota števil na izvlečenih kroglicah enaka 6 (3). Izračunajte verjetnost \(P(B)\), da je vsota števil na izvlečenih kroglicah vsaj 6 (2). Izračunajte verjetnost \(P(C)\), da je vsota števil na izvlečenih kroglicah enaka 6, če sta na izvlečenih kroglicah sodi števili (2). Izračunajte verjetnost \(P(D)\), da je vsota števil na izvlečenih kroglicah najmanjša možna (2). (9 točk)"
    r"<br>4.2. Imamo \(k\) kroglic, ki jih zaporedoma označimo s števili od 1 do \(k\) (različne kroglice prejmejo različne oznake). Vse kroglice damo v vrečo in jih premešamo. Iz vreče nato naključno izvlečemo 2 kroglici. Verjetnost \(P(E)\), da je vsota števil na izvlečenih kroglicah najmanjša možna, je 0,1. Izračunajte število vseh kroglic \(k\). (5 točk)",
    r"4.1. \(P(A) = \frac{2}{45}\), \(P(B) = \frac{41}{45}\), \(P(C) = \frac{1}{10}\), \(P(D) = \frac{1}{45}\) &nbsp; 4.2. \(k = 5\)",
    [
        "## 4.1",
        ("n = " + BINOM(10, 2) + " = 45", ""),
        ("!P(A) = " + U("2", "45"), "Vsota 6: {1, 5} in {2, 4}."),
        ("!P(B) = 1 − " + U("4", "45") + " = " + U("41", "45"), "Vsota manj kot 6: {1, 2}, {1, 3}, {1, 4}, {2, 3}."),
        ("!P(C) = " + U("1", BINOM(5, 2)) + " = " + U("1", "10"), "Parov sodih števil je 10, vsoto 6 ima le {2, 4}."),
        ("!P(D) = " + U("1", "45"), "Najmanjša vsota 3 nastane le iz {1, 2}."),
        "## 4.2",
        (U("1", BINOM("k", 2)) + " = " + U("1", "10") + "  ⇒  " + U("k(k − 1)", "2") + " = 10", ""),
        ("k<sup>2</sup> − k − 20 = 0  ⇒  (k − 5)(k + 4) = 0", ""),
        ("!k = 5", ""),
    ],
)

POLE = [
    ("osnovna", 1, POLA1),
    ("visja", 1, POLA1),
    ("visja", 2, [vr2n1, vr2n2, vr2n3, vr2n4]),
]
