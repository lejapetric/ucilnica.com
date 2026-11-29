# Spomladanski rok 2017, prave pole RIC: M171-401-1-1 (osnovna), M171-402-1-1 in M171-402-1-2 (višja)
# Stara oblika mature: obe ravni imata enako izpitno polo 1 (12 nalog, 80 točk), višja raven še polo 2 (4 naloge, 40 točk).
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M171-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, MEJA, LIM, BINOM, SISTEM, naloga, tabela, mreza, krivulja, parametricna, tocka, svg, MODRA, RDECA
from slike import krivulja_omejena, crta, poligon

LETO, ROK = 2017, "spomladanski"
RIC = {
}
FUN = "/views/matematika/snov/funkcije/"

# =================================================================== IZPITNA POLA 1 (obe ravni)


def _p1n1(X, Y):
    pts = " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in ((0, 0), (1, 0), (3, 2), (2, 2)))
    return (f'<polygon points="{pts}" fill="currentColor" fill-opacity="0.25"/>'
            + crta(X, Y, -1, -1, 3.5, 3.5, MODRA) + crta(X, Y, 0, -1, 4, 3, RDECA) + crta(X, Y, -1.5, 2, 4, 2, "currentColor")
            + f'<text x="{X(3.1):.1f}" y="{Y(3.5):.1f}" font-size="12" font-style="italic" fill="{MODRA}">p</text>'
            + f'<text x="{X(3.75):.1f}" y="{Y(3.4):.1f}" font-size="12" font-style="italic" fill="{RDECA}">q</text>'
            + f'<text x="{X(-1.4):.1f}" y="{Y(2) - 4:.1f}" font-size="12" font-style="italic" fill="currentColor">r</text>'
            + tocka(X, Y, 0, 0, "A", -12, -4) + tocka(X, Y, 1, 0, "B", 2, -5) + tocka(X, Y, 3, 2, "C", 5, -4) + tocka(X, Y, 2, 2, "D", -12, -4))


p1n1 = naloga(
    "1", ["funkcije", "geometrijski_liki_telesa"], 7,
    r"V pravokotnem koordinatnem sistemu v ravnini so narisane premice \(p\), \(q\) in \(r\). Te tri premice in abscisna os oklepajo paralelogram \(ABCD\) (gl. sliko). Zapišite enačbe premic ter izračunajte ploščino in obseg paralelograma. Rezultata naj bosta točna."
    r"<br>Na sliki: \(A(0, 0)\), \(B(1, 0)\), \(C(3, 2)\), \(D(2, 2)\); premica \(p\) poteka skozi \(A\) in \(D\), premica \(q\) skozi \(B\) in \(C\), premica \(r\) skozi \(D\) in \(C\)."
    + mreza((-2, 4), (-1, 4), _p1n1, sirina=240)
    + r"Enačba premice \(p\) (1), enačba premice \(q\) (1), enačba premice \(r\) (1), ploščina paralelograma \(ABCD\) (2), obseg paralelograma \(ABCD\) (2).",
    r"\(p\colon y = x\), \(q\colon y = x - 1\), \(r\colon y = 2\), \(S = 2\), \(o = 2 + 4\sqrt{2}\)",
    [
        ("!p: y = x,  q: y = x − 1,  r: y = 2", "Premici p in q imata smerni koeficient 1; q seka os x v točki B(1, 0)."),
        ("!S = a · v<sub>a</sub> = 1 · 2 = 2", "Osnovnica AB = 1, višina je razdalja med osjo x in premico r."),
        ("|BC| = " + K("2<sup>2</sup> + 2<sup>2</sup>") + " = 2" + K("2"), ""),
        ("!o = 2 · 1 + 2 · 2" + K("2") + " = 2 + 4" + K("2"), ""),
    ],
    snov=FUN + "linearna_razlaga.html",
)


def _venn3():
    d = [f'<circle cx="{x}" cy="{y}" r="42" fill="none" stroke="currentColor" stroke-width="1.5"/>' for x, y in ((80, 70), (130, 60), (118, 108))]
    for x, y, t in ((30, 30, "A"), (175, 22, "B"), (160, 160, "C")):
        d.append(f'<text x="{x}" y="{y}" font-size="13" font-style="italic" fill="currentColor">{t}</text>')
    for x, y, t in ((62, 58, "1"), (55, 90, "2"), (95, 100, "3"), (113, 82, "4"), (103, 55, "5"), (148, 50, "6"), (130, 128, "7")):
        d.append(f'<text x="{x}" y="{y}" font-size="12" fill="currentColor">{t}</text>')
    return svg(210, 170, "".join(d), "Vennov diagram množic A, B in C")


p1n2 = naloga(
    "2", "mnozice", 5,
    r"Na sliki so narisane množice \(A\), \(B\) in \(C\). Zapišite množice z naštevanjem elementov: \(A\), \(B \cap C\), \(B \cup A\), \(A - C\) in \(B \times (A \cap B \cap C)\)."
    r"<br>Na sliki: v \(A\) so le 1 in 2, v \(A \cap B\) le 5, v \(A \cap C\) le 3, v \(A \cap B \cap C\) je 4, v \(B\) le 6, v \(C\) le 7."
    + _venn3(),
    r"\(A = \{1, 2, 3, 4, 5\}\), \(B \cap C = \{4\}\), \(B \cup A = \{1, 2, 3, 4, 5, 6\}\), \(A - C = \{1, 2, 5\}\), \(B \times (A \cap B \cap C) = \{(4, 4), (5, 4), (6, 4)\}\)",
    [
        ("!A = {1, 2, 3, 4, 5}", ""),
        ("!B ∩ C = {4}", "B = {4, 5, 6}, C = {3, 4, 7}."),
        ("!B ∪ A = {1, 2, 3, 4, 5, 6}", ""),
        ("!A − C = {1, 2, 5}", "Iz A odstranimo elemente, ki so tudi v C."),
        ("!B × (A ∩ B ∩ C) = B × {4} = {(4, 4), (5, 4), (6, 4)}", "Kartezični produkt: urejeni pari (b, 4), b ∈ B."),
    ],
)

p1n3 = naloga(
    "3", ["algebrski_izrazi_enacbe_neenacbe", "funkcije"], 7,
    r"Rešite enačbe. Rezultati naj bodo točni."
    r"<br>3.1. \(x^2 + 2x = 4\) (2)"
    r"<br>3.2. \(4^x = 2\) (1)"
    r"<br>3.3. \(\log_4 x = 2\) (1)"
    r"<br>3.4. \(4\sin x = 2\) (3)",
    r"3.1. \(x_{1,2} = -1 \pm \sqrt{5}\) &nbsp; 3.2. \(x = \frac{1}{2}\) &nbsp; 3.3. \(x = 16\) &nbsp; 3.4. \(x = \frac{\pi}{6} + 2k\pi\), \(x = \frac{5\pi}{6} + 2k\pi\), \(k \in \mathbb{Z}\)",
    [
        "## 3.1",
        ("x<sup>2</sup> + 2x − 4 = 0", ""),
        ("!x<sub>1,2</sub> = " + U("−2 ± " + K("4 + 16"), "2") + " = −1 ± " + K("5"), ""),
        "## 3.2",
        ("!2<sup>2x</sup> = 2<sup>1</sup>  ⇒  x = " + U("1", "2"), ""),
        "## 3.3",
        ("!x = 4<sup>2</sup> = 16", ""),
        "## 3.4",
        ("sin x = " + U("1", "2"), ""),
        ("!x = " + U("π", "6") + " + 2kπ,  x = " + U("5π", "6") + " + 2kπ,  k ∈ ℤ", ""),
    ],
)


def _deltoid():
    k = 12
    A, C = (60, 110), (60 + 8 * k, 110)
    D = (60 + 4 * k, 110 - 4 * math.sqrt(3) * k)
    B = (60 + 4 * k, 110 + 8 * math.sqrt(2) * k)
    A, B, C, D = [(round(x, 1), round(y, 1)) for x, y in (A, B, C, D)]
    sr = lambda P, Q: ((P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2)
    m_ad, m_dc, m_ab, m_bc = sr(A, D), sr(D, C), sr(A, B), sr(B, C)
    napisi = [(A[0] - 16, A[1] + 5, "A"), (B[0] - 4, B[1] + 16, "B"), (C[0] + 6, C[1] + 5, "C"), (D[0] - 4, D[1] - 7, "D"),
              (m_ad[0] - 42, m_ad[1], "8 cm"), (m_dc[0] + 6, m_dc[1], "8 cm"), (A[0] + 34, A[1] + 15, "8 cm"),
              (m_ab[0] - 48, m_ab[1], "12 cm"), (m_bc[0] + 6, m_bc[1], "12 cm"),
              (A[0] + 10, A[1] - 4, "α"), (C[0] - 18, C[1] - 4, "γ"), (D[0] - 4, D[1] + 24, "δ"), (B[0] - 4, B[1] - 22, "β")]
    return poligon([A, B, C, D], napisi, sirina=260, visina=310, crtkano=[(A[0], A[1], C[0], C[1])])


p1n4 = naloga(
    "4", "geometrijski_liki_telesa", 8,
    r"Izračunajte velikosti notranjih kotov štirikotnika \(ABCD\) in dolžino diagonale \(f = |BD|\). Na sliki je \(|AD| = |DC| = |AC| = 8\) cm in \(|AB| = |BC| = 12\) cm."
    + _deltoid(),
    r"\(\delta = 60^\circ\), \(\beta \approx 38^\circ 57'\), \(\alpha = \gamma \approx 130^\circ 32'\), \(f = 4\sqrt{3} + 8\sqrt{2}\) cm \(\approx 18{,}24\) cm",
    [
        ("!δ = 60°", "Trikotnik ACD je enakostraničen."),
        ("sin " + U("β", "2") + " = " + U("4", "12") + " = " + U("1", "3"), "Diagonala BD razpolovi kot β in pravokotno razpolovi AC."),
        ("!β ≈ 38,94° ≈ 38°57′", ""),
        ("!α = γ = " + U("360° − 60° − 38,94°", "2") + " ≈ 130,53° ≈ 130°32′", "Deltoid je simetričen glede na BD."),
        ("f = v<sub>ACD</sub> + v<sub>ABC</sub> = " + U("8" + K("3"), "2") + " + " + K("12<sup>2</sup> − 4<sup>2</sup>"), "Višini obeh enakokrakih trikotnikov na AC."),
        ("!f = 4" + K("3") + " + 8" + K("2") + " cm ≈ 18,24 cm", ""),
    ],
)

p1n5 = naloga(
    "5", "stevilske_mnozice", 5,
    r"Naj bo \(z = x(4 - 3\mathrm{i}) + 5\mathrm{i} + \mathrm{i}^2\), \(x \in \mathbb{R}\). Izračunajte realno število \(x\) tako, da bo veljalo \(\mathrm{Re}\,z = \mathrm{Im}\,z\).",
    r"\(x = \dfrac{6}{7}\)",
    [
        ("z = 4x − 3xi + 5i − 1 = (4x − 1) + (−3x + 5)i", "i<sup>2</sup> = −1"),
        ("4x − 1 = −3x + 5", ""),
        ("!x = " + U("6", "7"), ""),
    ],
)

p1n6 = naloga(
    "6", "vektorji_ravnina_prostor", 7,
    r"V prostoru \(\mathbb{R}^3\) so dani vektorji \(\vec{a} = (1, 2, -1)\), \(\vec{b} = (3, -2, -1)\) in \(\vec{c} = (1, 1, 2)\)."
    r"<br>6.1. Računsko pokažite, da sta vektorja \(\vec{a}\) in \(\vec{b}\) pravokotna. (2)"
    r"<br>6.2. Izračunajte dolžini vektorjev \(\vec{a}\) in \(\vec{c}\) ter velikost kota \(\varphi\) med njima. Velikost kota zaokrožite na dve decimalni mesti. (5)",
    r"6.2. \(|\vec{a}| = |\vec{c}| = \sqrt{6}\), \(\varphi \approx 80{,}41^\circ\)",
    [
        "## 6.1",
        ("!a⃗ · b⃗ = 1 · 3 + 2 · (−2) + (−1)(−1) = 0", "Skalarni produkt je 0, zato sta vektorja pravokotna."),
        "## 6.2",
        ("!|a⃗| = " + K("1 + 4 + 1") + " = " + K("6") + ",  |c⃗| = " + K("1 + 1 + 4") + " = " + K("6"), ""),
        ("a⃗ · c⃗ = 1 + 2 − 2 = 1", ""),
        ("cos φ = " + U("1", K("6") + " · " + K("6")) + " = " + U("1", "6"), ""),
        ("!φ ≈ 80,41°", ""),
    ],
)


def _p1n7(X, Y):
    return (parametricna(X, Y, lambda t: 3 * math.cos(t), lambda t: 2 * math.sin(t), 0, 2 * math.pi)
            + f'<circle cx="{X(3):.1f}" cy="{Y(0):.1f}" r="{X(3) - X(0):.1f}" fill="none" stroke="{RDECA}" stroke-width="1.8"/>'
            + tocka(X, Y, -math.sqrt(5), 0, "F₁", -6, 14) + tocka(X, Y, math.sqrt(5), 0, "F₂", -6, 14))


p1n7 = naloga(
    "7", "stoznice", 7,
    r"V dani koordinatni sistem narišite elipso z enačbo \(4x^2 + 9y^2 - 36 = 0\). Zapišite gorišči elipse. Zapišite enačbo krožnice, ki ima središče v desnem temenu dane elipse in se dotika ordinatne osi.",
    r"\(F_{1,2}(\pm\sqrt{5}, 0)\), \((x - 3)^2 + y^2 = 9\)",
    [
        (U("x<sup>2</sup>", "9") + " + " + U("y<sup>2</sup>", "4") + " = 1  ⇒  a = 3,  b = 2", ""),
        ("e<sup>2</sup> = 9 − 4 = 5", ""),
        ("!F<sub>1</sub>(−" + K("5") + ", 0),  F<sub>2</sub>(" + K("5") + ", 0)", ""),
        ("!(x − 3)<sup>2</sup> + y<sup>2</sup> = 9", "Desno teme je (3, 0); do osi y je razdalja 3, to je polmer."),
        ("@slika", mreza((-4, 7), (-4, 4), _p1n7, sirina=300)),
    ],
)

p1n8 = naloga(
    "8", "zaporedja_vrste", 5,
    r"Izračunajte, za katere \(x\) so \(x^2 - 3\), \(x - 1\) in \(1 - 2x\) zaporedni členi aritmetičnega zaporedja.",
    r"\(x_1 = 0\), \(x_2 = 4\)",
    [
        ("(x − 1) − (x<sup>2</sup> − 3) = (1 − 2x) − (x − 1)", "Razlika zaporednih členov je stalna."),
        ("x<sup>2</sup> − 4x = 0  ⇒  x(x − 4) = 0", ""),
        ("!x<sub>1</sub> = 0,  x<sub>2</sub> = 4", "Zaporedji sta −3, −1, 1 in 13, 3, −7."),
    ],
)


def _p1n9(X, Y):
    p = lambda x: -0.5 * (x + 2) * (x - 1) ** 2
    return (krivulja_omejena(X, Y, p, -3.5, 3, -4, 5) + krivulja_omejena(X, Y, lambda x: p(x) + 1, -3.5, 3, -4, 5, RDECA)
            + tocka(X, Y, 0, -1, "", 0, 0)
            + f'<text x="{X(-2.9):.1f}" y="{Y(4.3):.1f}" font-size="12" font-style="italic" fill="{MODRA}">p</text>'
            + f'<text x="{X(-2.4):.1f}" y="{Y(4.3):.1f}" font-size="12" font-style="italic" fill="{RDECA}">s</text>')


p1n9 = naloga(
    "9", "funkcije", 6,
    r"Na sliki je graf polinoma \(p\) tretje stopnje. Graf seka abscisno os v točki \((-2, 0)\), dotika se je v točki \((1, 0)\), ordinatno os pa seka v točki \((0, -1)\)."
    + mreza((-4, 3), (-4, 5), lambda X, Y: krivulja_omejena(X, Y, lambda x: -0.5 * (x + 2) * (x - 1) ** 2, -3.5, 3, -4, 5) + tocka(X, Y, 0, -1, "−1", 5, 12), sirina=220)
    + r"9.1. Zapišite predpis polinoma \(p\) v faktorizirani obliki (ničelni obliki). (5)"
    r"<br>9.2. V dani koordinatni sistem narišite graf polinoma \(s(x) = p(x) + 1\). (1)",
    r"\(p(x) = -\dfrac{1}{2}(x + 2)(x - 1)^2\)",
    [
        "## 9.1",
        ("p(x) = a(x + 2)(x − 1)<sup>2</sup>", "−2 je enojna ničla (graf seka os), 1 je dvojna ničla (graf se osi dotika)."),
        ("p(0) = a · 2 · 1 = −1  ⇒  a = −" + U("1", "2"), ""),
        ("!p(x) = −" + U("1", "2") + "(x + 2)(x − 1)<sup>2</sup>", ""),
        "## 9.2",
        (None, "Graf polinoma s dobimo s premikom grafa p za 1 navzgor (rdeča krivulja)."),
        ("@slika", mreza((-4, 3), (-4, 5), _p1n9, sirina=220)),
    ],
    snov=FUN + "polinomska_razlaga.html",
)

p1n10 = naloga(
    "10", ["diferencialni_racun", "funkcije"], 8,
    r"Racionalna funkcija \(f\) ima predpis \(f(x) = \dfrac{x^2 + 3}{x + 1}\). Zapišite točki \(E_1(x_1, y_1)\) in \(E_2(x_2, y_2)\), ki sta lokalna ekstrema funkcije \(f\). V kateri točki ima funkcija lokalni minimum in v kateri lokalni maksimum? Odgovor utemeljite.",
    r"\(E_1(-3, -6)\) je lokalni maksimum, \(E_2(1, 2)\) lokalni minimum.",
    [
        ("f′(x) = " + U("2x(x + 1) − (x<sup>2</sup> + 3)", "(x + 1)<sup>2</sup>") + " = " + U("x<sup>2</sup> + 2x − 3", "(x + 1)<sup>2</sup>"), "Odvod količnika."),
        ("x<sup>2</sup> + 2x − 3 = (x + 3)(x − 1) = 0  ⇒  x<sub>1</sub> = −3,  x<sub>2</sub> = 1", ""),
        ("!E<sub>1</sub>(−3, −6),  E<sub>2</sub>(1, 2)", "f(−3) = 12/(−2), f(1) = 4/2."),
        ("!E<sub>1</sub> je lokalni maksimum, E<sub>2</sub> lokalni minimum", "Imenovalec odvoda je pozitiven; števec (x + 3)(x − 1) pri x = −3 spremeni predznak iz + v −, pri x = 1 pa iz − v +."),
    ],
    snov=FUN + "racionalna_razlaga.html",
)


def _p1n11(X, Y):
    pts = [(-3 + 5 * i / 50) for i in range(51)]
    zg = " ".join(f"{X(x):.1f},{Y(6 - x):.1f}" for x in pts)
    sp = " ".join(f"{X(x):.1f},{Y(x * x):.1f}" for x in reversed(pts))
    return (f'<polygon points="{zg} {sp}" fill="{MODRA}" fill-opacity="0.18"/>'
            + krivulja_omejena(X, Y, lambda x: x * x, -3.5, 3.5, -1, 10) + crta(X, Y, -4, 10, 4, 2, RDECA))


p1n11 = naloga(
    "11", "integralski_racun", 7,
    r"Dani sta realni funkciji \(f\) in \(g\) s predpisoma \(f(x) = x^2\) in \(g(x) = 6 - x\). Izračunajte ploščino lika, ki ga omejujeta grafa funkcij \(f\) in \(g\).",
    r"\(S = \dfrac{125}{6}\)",
    [
        ("x<sup>2</sup> = 6 − x  ⇒  x<sub>1</sub> = −3,  x<sub>2</sub> = 2", ""),
        ("@slika", mreza((-4, 4), (-1, 10), _p1n11, sirina=200)),
        ("S = " + INT("2", "−3") + "(6 − x − x<sup>2</sup>) dx = (6x − " + U("x<sup>2</sup>", "2") + " − " + U("x<sup>3</sup>", "3") + ")" + MEJA("2", "−3"), "Na intervalu je premica nad parabolo."),
        ("= (12 − 2 − " + U("8", "3") + ") − (−18 − " + U("9", "2") + " + 9)", ""),
        ("!S = " + U("125", "6"), ""),
    ],
)

p1n12 = naloga(
    "12", "geometrijski_liki_telesa", 8,
    r"V kvadratu \(ABCD\) s stranico \(a\) je narisana daljica \(AT\), kjer je \(T\) točka na stranici \(DC\) (gl. sliko), tako da je razmerje ploščin nastalih likov \(2 : 3\). Izračunajte razmerje dolžin \(|DT| : |TC|\)."
    + poligon([(30, 20), (130, 20), (130, 120), (30, 120)], [(16, 20, "D"), (136, 20, "C"), (16, 128, "A"), (136, 128, "B"), (106, 14, "T"), (76, 136, "a"), (136, 74, "a")],
              sirina=160, visina=145, crtkano=[]).replace("</svg>", '<line x1="30" y1="120" x2="110" y2="20" stroke="currentColor" stroke-width="1.6"/></svg>'),
    r"\(|DT| : |TC| = 4 : 1\)",
    [
        ("x = |DT|,  S<sub>1</sub> = S<sub>ATD</sub> = " + U("ax", "2"), "Daljica AT razdeli kvadrat na trikotnik ATD in trapez ABCT."),
        ("S<sub>1</sub> = " + U("2", "5") + "a<sup>2</sup>", "Manjši lik je trikotnik; vsota ploščin je a<sup>2</sup>, razmerje 2 : 3."),
        (U("ax", "2") + " = " + U("2a<sup>2</sup>", "5") + "  ⇒  x = " + U("4a", "5"), ""),
        ("!|DT| : |TC| = " + U("4a", "5") + " : " + U("a", "5") + " = 4 : 1", ""),
    ],
)

POLA1 = [p1n1, p1n2, p1n3, p1n4, p1n5, p1n6, p1n7, p1n8, p1n9, p1n10, p1n11, p1n12]

# =================================================================== IZPITNA POLA 2 (višja raven)
_ch = lambda x: (math.exp(x) + math.exp(-x)) / 2
_sh = lambda x: (math.exp(x) - math.exp(-x)) / 2

vr2n1 = naloga(
    "1", ["funkcije", "diferencialni_racun", "integralski_racun"], 14,
    r"Naloga 1 je obvezna. Dani sta realni funkciji \(f\) in \(g\) s predpisoma \(f(x) = \dfrac{1}{2}(e^x + e^{-x})\) in \(g(x) = \dfrac{1}{2}(e^x - e^{-x})\)."
    r"<br>1.1. V preglednico zapišite definicijsko območje in zalogo vrednosti funkcij \(f\) in \(g\). Dokažite, da za vsak \(x \in \mathbb{R}\) velja \(f'(x) = g(x)\) in \(g'(x) = f(x)\). (5 točk)"
    r"<br>1.2. Dokažite, da je funkcija \(f\) soda in da je funkcija \(g\) naraščajoča. (2 točki)"
    r"<br>1.3. Dokažite, da tangenta na graf funkcije \(f\) v točki \(T(1, y_1)\) seka ordinatno os v točki z ordinato \(e^{-1}\). (3 točke)"
    r"<br>1.4. Izračunajte nedoločeni integral \(\displaystyle\int \frac{g(x)}{f(x)}\,dx\). (4 točke)",
    r"1.1. \(D_f = D_g = \mathbb{R}\), \(Z_f = [1, \infty)\), \(Z_g = \mathbb{R}\) &nbsp; 1.4. \(\ln(e^x + e^{-x}) + C\)",
    [
        "## 1.1",
        ("!D<sub>f</sub> = ℝ,  Z<sub>f</sub> = [1, ∞);  D<sub>g</sub> = ℝ,  Z<sub>g</sub> = ℝ", "Po neenakosti med aritmetično in geometrijsko sredino je (eˣ + e⁻ˣ)/2 ≥ 1, enakost pri x = 0."),
        ("!f′(x) = " + U("1", "2") + "(e<sup>x</sup> − e<sup>−x</sup>) = g(x),  g′(x) = " + U("1", "2") + "(e<sup>x</sup> + e<sup>−x</sup>) = f(x)", "(e<sup>−x</sup>)′ = −e<sup>−x</sup>"),
        ("@slika", mreza((-3, 3), (-3, 4), lambda X, Y: krivulja_omejena(X, Y, _ch, -3, 3, -3, 4) + krivulja_omejena(X, Y, _sh, -3, 3, -3, 4, RDECA), sirina=220)),
        "## 1.2",
        ("!f(−x) = " + U("1", "2") + "(e<sup>−x</sup> + e<sup>x</sup>) = f(x)", "f je soda."),
        ("!g′(x) = f(x) ≥ 1 > 0", "g je naraščajoča."),
        "## 1.3",
        ("y<sub>1</sub> = f(1) = " + U("e + e<sup>−1</sup>", "2") + ",  k = f′(1) = g(1) = " + U("e − e<sup>−1</sup>", "2"), ""),
        ("n = y<sub>1</sub> − k · 1 = " + U("e + e<sup>−1</sup> − e + e<sup>−1</sup>", "2"), "Tangenta y = kx + n gre skozi T."),
        ("!n = e<sup>−1</sup>", ""),
        "## 1.4",
        ("t = e<sup>x</sup> + e<sup>−x</sup>,  dt = (e<sup>x</sup> − e<sup>−x</sup>) dx", ""),
        ("∫ " + U("e<sup>x</sup> − e<sup>−x</sup>", "e<sup>x</sup> + e<sup>−x</sup>") + " dx = ∫ " + U("dt", "t") + " = ln|t| + C", ""),
        ("!= ln(e<sup>x</sup> + e<sup>−x</sup>) + C", ""),
    ],
    snov=FUN + "eksponentna_razlaga.html",
)

vr2n2 = naloga(
    "2", "geometrijski_liki_telesa", 13,
    r"Naloga 2 je obvezna. V nalogi obravnavamo štiri trapeze, za vse pa velja: osnovnici merita \(a = |AB| = 6\) cm in \(c = |CD| = 4\) cm, dolžina kraka \(d\) pa je \(d = |AD| = 5\) cm."
    r"<br>2.1. V prvem trapezu se nosilki krakov sekata v točki \(E\). Izračunajte dolžino daljice \(DE\). (2 točki)"
    r"<br>2.2. V drugem trapezu je velikost kota \(\beta = \angle ABC\) enaka 67°. Izračunajte velikost kota \(\alpha = \angle BAD\). Rezultat zaokrožite na minuto. (3 točke)"
    r"<br>2.3. V tretjem trapezu diagonala \(BD\) meri 7 cm. Izračunajte dolžino kraka \(b = |BC|\). (4 točke)"
    r"<br>2.4. V četrtem trapezu je velikost kota \(\alpha = \angle BAD\) enaka 60°. Na stranici \(AD\) je točka \(T\), na stranici \(AB\) pa točka \(V\), da velja \(|AT| = |AV|\). Izračunajte, pri kateri dolžini \(|AT|\) bo ploščina trikotnika \(VBT\) največja. (4 točke)",
    r"2.1. \(|DE| = 10\) cm &nbsp; 2.2. \(\alpha \approx 91^\circ 24'\) &nbsp; 2.3. \(b = 5\) cm &nbsp; 2.4. \(|AT| = 3\) cm",
    [
        "## 2.1",
        (U("a", "c") + " = " + U("d + |DE|", "|DE|") + "  ⇒  " + U("6", "4") + " = " + U("5 + |DE|", "|DE|"), "Trikotnika ABE in DCE sta podobna."),
        ("!|DE| = 10 cm", ""),
        "## 2.2",
        (None, "Skozi D potegnemo vzporednico s krakom BC; seka AB v točki F. Trikotnik AFD ima |AF| = a − c = 2 cm, |AD| = 5 cm in kot ob F enak β = 67°. Naj bo φ = ∠ADF."),
        (U("5", "sin 67°") + " = " + U("2", "sin φ") + "  ⇒  sin φ = " + U("2 sin 67°", "5") + "  ⇒  φ ≈ 21,605°", "Sinusni izrek."),
        ("!α = 180° − 67° − 21,605° ≈ 91,395° ≈ 91°24′", ""),
        "## 2.3",
        ("cos ∠ABD = " + U("6<sup>2</sup> + 7<sup>2</sup> − 5<sup>2</sup>", "2 · 6 · 7") + " = " + U("5", "7"), "Kosinusni izrek v trikotniku ABD."),
        ("∠BDC = ∠ABD", "Izmenična kota ob vzporednicah."),
        ("b<sup>2</sup> = 4<sup>2</sup> + 7<sup>2</sup> − 2 · 4 · 7 · " + U("5", "7") + " = 25", "Kosinusni izrek v trikotniku BCD."),
        ("!b = 5 cm", ""),
        "## 2.4",
        ("x = |AT| = |AV|,  |VB| = 6 − x,  v = x sin 60° = " + U("x" + K("3"), "2"), "Višina trikotnika VBT na stranico VB je razdalja točke T od AB."),
        ("S(x) = " + U("(6 − x) x" + K("3"), "4"), ""),
        ("S′(x) = " + U(K("3"), "4") + "(6 − 2x) = 0  ⇒  x = 3", "Parabola, odprta navzdol: v stacionarni točki je maksimum; x = 3 ≤ 5 leži na AD."),
        ("!|AT| = 3 cm", ""),
    ],
)

vr2n3 = naloga(
    "3", ["funkcije", "algebrski_izrazi_enacbe_neenacbe"], 13,
    r"Naloga 3 je izbirna (izberete nalogo 3 ali 4). Rešite naslednje naloge."
    r"<br>3.1. Rešite enačbo \(\sin\dfrac{x}{2} + \cos x = 1\). (5 točk)"
    r"<br>3.2. Za katere vrednosti \(m \in \mathbb{R}\) ima enačba \(\tan x + \cot x = m\) realne rešitve? (4 točke)"
    r"<br>3.3. Za katere vrednosti \(a \in \mathbb{R}\) ima enačba \((4 - a)\sin x = 2a - 3\) realne rešitve? (4 točke)",
    r"3.1. \(x = 2k\pi\), \(x = \frac{\pi}{3} + 4k\pi\), \(x = \frac{5\pi}{3} + 4k\pi\), \(k \in \mathbb{Z}\) &nbsp; 3.2. \(m \in (-\infty, -2] \cup [2, \infty)\) &nbsp; 3.3. \(a \in \left[-1, \frac{7}{3}\right]\)",
    [
        "## 3.1",
        ("cos x = 1 − 2sin<sup>2</sup> " + U("x", "2"), "Kosinus dvojnega kota."),
        ("sin " + U("x", "2") + "(1 − 2 sin " + U("x", "2") + ") = 0", ""),
        ("!sin " + U("x", "2") + " = 0  ⇒  x = 2kπ", ""),
        ("!sin " + U("x", "2") + " = " + U("1", "2") + "  ⇒  x = " + U("π", "3") + " + 4kπ,  x = " + U("5π", "3") + " + 4kπ,  k ∈ ℤ", "x/2 = π/6 + 2kπ ali 5π/6 + 2kπ."),
        "## 3.2",
        ("tan<sup>2</sup> x − m tan x + 1 = 0", "Pomnožimo s tan x (tan x ≠ 0)."),
        ("D = m<sup>2</sup> − 4 ≥ 0", "Kvadratna enačba za tan x mora imeti realno rešitev; ta ni 0, ker je produkt rešitev 1."),
        ("!m ∈ (−∞, −2] ∪ [2, ∞)", ""),
        "## 3.3",
        ("sin x = " + U("2a − 3", "4 − a") + ",  a ≠ 4", "Za a = 4 dobimo 0 = 5, rešitev ni."),
        ("−1 ≤ " + U("2a − 3", "4 − a") + " ≤ 1", ""),
        ("−1 ≤ " + U("2a − 3", "4 − a") + "  ⇔  a ∈ [−1, 4);   " + U("2a − 3", "4 − a") + " ≤ 1  ⇔  a ∈ (−∞, " + U("7", "3") + "] ∪ (4, ∞)", ""),
        ("!a ∈ [−1, " + U("7", "3") + "]", ""),
    ],
    snov=FUN + "kotne_razlaga.html",
)

vr2n4 = naloga(
    "4", "verjetnostni_racun", 13,
    r"Naloga 4 je izbirna (izberete nalogo 3 ali 4). Mali Simon, ki ne zna niti brati niti pisati, se igra z dedkovim pisalnim strojem. Ta ima 40 enako velikih tipk, na katerih so oznake: 25 velikih črk slovenske abecede, 10 števk in 5 simbolov."
    r"<br>4.1. Simon na slepo pritisne na eno izmed tipk. Kolikšna je verjetnost dogodka \(A\), da bo pritisnil na eno izmed črk svojega imena? (3 točke)"
    r"<br>4.2. Simon na slepo natipka 5 znakov. Kolikšna je verjetnost dogodka \(B\), da bo napisal svoje ime? Kolikšna je verjetnost dogodka \(C\), da bo napisal vse črke svojega imena? (4 točke)"
    r"<br>4.3. Simon na slepo natipka 3 znake. Kolikšna je verjetnost dogodka \(D\), da je natipkal tri enake števke, če vemo, da je najprej pritisnil tipko s sodo števko? (3 točke)"
    r"<br>4.4. Simon na slepo natipka 12 znakov. Kolikšna je verjetnost dogodka \(E\), da je natanko desetkrat natipkal črko slovenske abecede? (3 točke)",
    r"\(P(A) = \frac{1}{8}\), \(P(B) = \frac{1}{40^5} \approx 9{,}77 \cdot 10^{-9}\), \(P(C) = \frac{5!}{40^5} \approx 1{,}17 \cdot 10^{-6}\), \(P(D) = \frac{1}{1600} = 0{,}000625\), \(P(E) \approx 0{,}0844\)",
    [
        "## 4.1",
        ("!P(A) = " + U("5", "40") + " = " + U("1", "8"), "Ime SIMON ima 5 različnih črk."),
        "## 4.2",
        ("n = 40<sup>5</sup>", "Vsak od petih znakov je lahko katerakoli tipka."),
        ("!P(B) = " + U("1", "40<sup>5</sup>") + " ≈ 9,77 · 10<sup>−9</sup>", ""),
        ("!P(C) = " + U("5!", "40<sup>5</sup>") + " ≈ 1,17 · 10<sup>−6</sup>", "Pet različnih črk v poljubnem vrstnem redu."),
        "## 4.3",
        ("P(D<sub>2</sub>) = " + U("5", "40") + ",  P(D<sub>1</sub> ∩ D<sub>2</sub>) = " + U("5", "40<sup>3</sup>"), "D₂: prva je soda števka; D₁ ∩ D₂: trikrat ista soda števka."),
        ("!P(D) = " + U("5/40<sup>3</sup>", "5/40") + " = " + U("1", "40<sup>2</sup>") + " = 0,000625", "Pogojna verjetnost."),
        "## 4.4",
        ("p = " + U("25", "40") + " = " + U("5", "8"), "Bernoullijevo zaporedje 12 poskusov."),
        ("!P(E) = " + BINOM(12, 10) + "(" + U("5", "8") + ")<sup>10</sup>(" + U("3", "8") + ")<sup>2</sup> ≈ 0,0844", ""),
    ],
)

POLE = [
    ("osnovna", 1, POLA1),
    ("visja", 1, POLA1),
    ("visja", 2, [vr2n1, vr2n2, vr2n3, vr2n4]),
]
