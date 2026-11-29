# Jesenski rok 2017, prave pole RIC: M172-401-1-1 (osnovna), M172-402-1-1 in M172-402-1-2 (višja)
# Stara oblika mature: obe ravni imata enako izpitno polo 1 (12 nalog, 80 točk), višja raven še polo 2 (4 naloge, 40 točk).
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M172-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, MEJA, LIM, BINOM, SISTEM, naloga, tabela, mreza, krivulja, tocka, svg, MODRA, RDECA
from slike import crta, kot_lok

LETO, ROK = 2017, "jesenski"
RIC = {
}
FUN = "/views/matematika/snov/funkcije/"

# =================================================================== IZPITNA POLA 1 (obe ravni)
p1n1 = naloga(
    "1", "funkcije", 6,
    r"Zapišite enačbo premice \(p\), ki poteka skozi točki \(T_1(4, 1)\) in \(T_2(-2, 4)\). Določite ordinato \(y_3\) točke \(T_3(-12, y_3)\), da bo ležala na premici \(p\).",
    r"\(y = -\dfrac{1}{2}x + 3\), \(y_3 = 9\)",
    [
        ("k = " + U("4 − 1", "−2 − 4") + " = −" + U("1", "2"), ""),
        ("1 = −" + U("1", "2") + " · 4 + n  ⇒  n = 3", "Vstavimo T₁."),
        ("!p: y = −" + U("1", "2") + "x + 3", ""),
        ("!y<sub>3</sub> = −" + U("1", "2") + " · (−12) + 3 = 9", ""),
    ],
    snov=FUN + "linearna_razlaga.html",
)


def _p1n2(X, Y):
    return (krivulja(X, Y, lambda x: 2 / (1 + x * x), -4.5, 4.5, "currentColor")
            + crta(X, Y, -1.5, 1, 1.5, 1, "currentColor", crtkano=True, debelina=1)
            + crta(X, Y, -1, 0, -1, 1.5, "currentColor", crtkano=True, debelina=1) + crta(X, Y, 1, 0, 1, 1.5, "currentColor", crtkano=True, debelina=1)
            + tocka(X, Y, 0, 2, "2", -12, -2))


p1n2 = naloga(
    "2", ["funkcije", "diferencialni_racun"], 8,
    r"Na sliki je del grafa odvedljive funkcije \(f\), ki se asimptotično bliža abscisni osi in je simetričen glede na ordinatno os. Funkcija \(f\) nima ničel. Zapišite ugotovitve, ki veljajo za to funkcijo in se dajo razbrati iz grafa. Graf poteka skozi točke \((0, 2)\), \((-1, 1)\) in \((1, 1)\)."
    + mreza((-4.5, 4.5), (-0.5, 2.5), _p1n2, sirina=320)
    + tabela(["", ""], [["Definicijsko območje funkcije \\(f\\)", r"\(D_f = \)"], ["Zaloga vrednosti funkcije \\(f\\)", r"\(Z_f = \)"],
                        ["Koordinati presečišča grafa funkcije \\(f\\) z ordinatno osjo", ""], [r"Vrednost funkcije \(f\) pri \(x = -1\)", r"\(f(-1) = \)"],
                        [r"Za kateri \(x\) funkcija \(f\) doseže globalni maksimum?", ""], [r"Ali je funkcija \(f\) soda ali liha? Odgovor utemeljite.", ""],
                        [r"Zapišite vrednost \(f'(0)\)", r"\(f'(0) = \)"]]),
    r"\(D_f = \mathbb{R}\), \(Z_f = (0, 2]\), \((0, 2)\), \(f(-1) = 1\), \(x = 0\), soda, \(f'(0) = 0\)",
    [
        ("!D<sub>f</sub> = ℝ", ""),
        ("!Z<sub>f</sub> = (0, 2]", "Funkcija nima ničel in se le bliža osi x, največja vrednost je 2."),
        ("!T(0, 2),  f(−1) = 1", ""),
        ("!globalni maksimum pri x = 0", ""),
        ("!f je soda", "Graf je simetričen glede na ordinatno os: f(−x) = f(x)."),
        ("!f′(0) = 0", "V maksimumu odvedljive funkcije je tangenta vodoravna."),
    ],
)

p1n3 = naloga(
    "3", ["geometrijski_liki_telesa", "algebrski_izrazi_enacbe_neenacbe"], 6,
    r"Vsota dolžin katet pravokotnega trikotnika je 56, dolžina njegove hipotenuze je 40. Izračunajte dolžini katet.",
    r"24 in 32",
    [
        ("a + b = 56,  a<sup>2</sup> + b<sup>2</sup> = 40<sup>2</sup>", "Pitagorov izrek."),
        ("a<sup>2</sup> + (56 − a)<sup>2</sup> = 1600  ⇒  a<sup>2</sup> − 56a + 768 = 0", ""),
        ("(a − 24)(a − 32) = 0", ""),
        ("!Dolžini katet sta 24 in 32.", ""),
    ],
)


def _p1n4a(X, Y):
    pts = " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in ((-1, 1), (2, 1), (2, 3), (-1, 3)))
    return (f'<polygon points="{pts}" fill="{MODRA}" fill-opacity="0.2"/>'
            + crta(X, Y, -1, 1, 2, 1, MODRA, debelina=2) + crta(X, Y, -1, 1, -1, 3, MODRA, debelina=2)
            + crta(X, Y, 2, 1, 2, 3, MODRA, crtkano=True) + crta(X, Y, -1, 3, 2, 3, MODRA, crtkano=True)
            + tocka(X, Y, 1, 2, "z₁", 5, -4))


def _p1n4b(X, Y):
    return f'<circle cx="{X(0):.1f}" cy="{Y(0):.1f}" r="{X(3) - X(0):.1f}" fill="{MODRA}" fill-opacity="0.2" stroke="{MODRA}" stroke-width="2"/>'


p1n4 = naloga(
    "4", "stevilske_mnozice", 6,
    r"V kompleksni ravnini narišite množici točk \(A = \{z \in \mathbb{C};\ (-1 \le \mathrm{Re}\,z < 2) \land (1 \le \mathrm{Im}\,z < 3)\}\) in \(B = \{z \in \mathbb{C};\ |z| \le 3\}\). Izberite eno število \(z_1\) iz množice \(A\) in ga zapišite v obliki \(z_1 = a + b\mathrm{i}\); \(a, b \in \mathbb{R}\).",
    r"npr. \(z_1 = 1 + 2\mathrm{i}\)",
    [
        (None, "Množica A je pravokotnik; spodnji in levi rob (polna črta) spadata zraven, zgornji in desni (črtkano) ne."),
        ("@slika", mreza((-2, 3), (-1, 4), _p1n4a, sirina=200)),
        ("!z<sub>1</sub> = 1 + 2i", "Npr. središče pravokotnika (katerokoli število iz A je pravilno)."),
        (None, "Množica B je krog s središčem v izhodišču in polmerom 3, skupaj z robom."),
        ("@slika", mreza((-4, 4), (-4, 4), _p1n4b, sirina=220)),
    ],
)

p1n5 = naloga(
    "5", "integralski_racun", 8,
    r"Izračunajte nedoločeni integral \(\displaystyle\int \left(\frac{2x^2 - 3}{x} + \sqrt[3]{x^2} - e^x + 5\right) dx\).",
    r"\(x^2 - 3\ln|x| + \dfrac{3}{5}x^{\frac{5}{3}} - e^x + 5x + C\)",
    [
        (U("2x<sup>2</sup> − 3", "x") + " = 2x − " + U("3", "x") + ",  " + K("x<sup>2</sup>", 3) + " = x<sup>2/3</sup>", "Integrand razstavimo na člene."),
        ("∫ 2x dx = x<sup>2</sup>,  ∫ " + U("3", "x") + " dx = 3 ln|x|,  ∫ x<sup>2/3</sup> dx = " + U("3", "5") + "x<sup>5/3</sup>", ""),
        ("!x<sup>2</sup> − 3 ln|x| + " + U("3", "5") + "x<sup>5/3</sup> − e<sup>x</sup> + 5x + C", ""),
    ],
)

p1n6 = naloga(
    "6", "vektorji_ravnina_prostor", 7,
    r"Točke \(A\), \(B\) in \(S\) ležijo v ravnini. Točka \(S\left(-\dfrac{1}{2}, \dfrac{7}{2}\right)\) je razpolovišče daljice \(AB\). Zapišite koordinati točke \(B\), če je \(A(3, 4)\). Ali sta krajevna vektorja \(\vec{r}_A\) in \(\vec{r}_B\) pravokotna? Odgovor utemeljite.",
    r"\(B(-4, 3)\); vektorja sta pravokotna.",
    [
        (U("3 + x", "2") + " = −" + U("1", "2") + ",  " + U("4 + y", "2") + " = " + U("7", "2"), "Formula za razpolovišče."),
        ("!B(−4, 3)", ""),
        ("!r⃗<sub>A</sub> · r⃗<sub>B</sub> = 3 · (−4) + 4 · 3 = 0", "Skalarni produkt je 0, zato sta krajevna vektorja pravokotna."),
    ],
)


def _piramida():
    # poševna projekcija: osnovna ploskev 12 × 5 v ravnini, višina 8
    k = 16
    P = lambda x, y, z: (40 + k * x + 0.45 * k * y, 175 - k * z - 0.35 * k * y)
    A, B, C, D = P(0, 0, 0), P(12, 0, 0), P(12, 5, 0), P(0, 5, 0)
    S0, V = P(6, 2.5, 0), P(6, 2.5, 8)
    pts = lambda *t: " ".join(f"{x:.1f},{y:.1f}" for x, y in t)
    L = lambda p, q, d="": f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="currentColor" stroke-width="1.4"{d}/>'
    dash = ' stroke-dasharray="5 4"'
    d = [L(A, B), L(B, C), L(C, D, dash), L(D, A, dash), L(V, A), L(V, B), L(V, C), L(V, D, dash),
         L(A, C, dash), L(V, S0, dash), f'<polyline points="{pts(V, A)}" stroke="{RDECA}" stroke-width="2.2" fill="none"/>',
         f'<line x1="{A[0]:.1f}" y1="{A[1]:.1f}" x2="{S0[0]:.1f}" y2="{S0[1]:.1f}" stroke="{RDECA}" stroke-width="2.2" stroke-dasharray="5 4"/>',
         kot_lok(A, S0, V, 26).replace('stroke="currentColor"', f'stroke="{RDECA}"'),
         f'<text x="{A[0] + 30:.1f}" y="{A[1] - 8:.1f}" font-size="13" fill="{RDECA}">φ</text>',
         f'<text x="{(A[0] + B[0]) / 2:.1f}" y="{A[1] + 16:.1f}" font-size="12" fill="currentColor">a = 12</text>',
         f'<text x="{(B[0] + C[0]) / 2 + 6:.1f}" y="{(B[1] + C[1]) / 2 + 6:.1f}" font-size="12" fill="currentColor">b = 5</text>',
         f'<text x="{S0[0] + 5:.1f}" y="{(S0[1] + V[1]) / 2:.1f}" font-size="12" fill="currentColor">v = 8</text>']
    return svg(300, 200, "".join(d), "Pokončna piramida s pravokotno osnovno ploskvijo")


p1n7 = naloga(
    "7", "geometrijski_liki_telesa", 7,
    r"Osnovna ploskev pokončne piramide je pravokotnik s stranicama \(a = 12\) in \(b = 5\), višina piramide pa je 8. Narišite skico in na njej označite kot \(\varphi\) med stranskim robom in osnovno ploskvijo. Izračunajte prostornino piramide in velikost kota \(\varphi\) na desetinko stopinje natančno.",
    r"\(V = 160\), \(\varphi \approx 50{,}9^\circ\)",
    [
        ("@slika", _piramida()),
        ("!V = " + U("a · b · v", "3") + " = " + U("12 · 5 · 8", "3") + " = 160", ""),
        ("d = " + K("12<sup>2</sup> + 5<sup>2</sup>") + " = 13", "Diagonala osnovne ploskve; vrh leži nad njenim središčem."),
        ("tan φ = " + U("v", "d/2") + " = " + U("8", "6,5"), "Pravokotni trikotnik iz višine, polovice diagonale in stranskega roba."),
        ("!φ ≈ 50,9°", ""),
    ],
)


def _p1n8(X, Y):
    def krog(cx, cy, r):
        return f"M{cx - r:.1f},{cy:.1f} a{r:.1f},{r:.1f} 0 1,0 {2 * r:.1f},0 a{r:.1f},{r:.1f} 0 1,0 {-2 * r:.1f},0 Z"
    r1, r2 = X(3) - X(0), X(math.sqrt(2)) - X(0)
    return (f'<path d="{krog(X(3), Y(0), r1)} {krog(X(3), Y(-1), r2)}" fill="currentColor" fill-opacity="0.35" fill-rule="evenodd" stroke="currentColor" stroke-width="1.5"/>')


p1n8 = naloga(
    "8", "stoznice", 6,
    r"Na sliki je označeno območje v ravnini, ki ga omejujeta krivulji, dani z enačbama \((x - 3)^2 + y^2 = 9\) in \(x^2 + y^2 - 6x + 2y + 8 = 0\). Izračunajte ploščino osenčenega območja med krivuljama. Rezultat naj bo točen."
    + mreza((-1, 7), (-4, 4), _p1n8, sirina=240),
    r"\(S = 7\pi\)",
    [
        ("r<sub>1</sub> = 3", "Prva krožnica ima središče (3, 0)."),
        ("(x − 3)<sup>2</sup> + (y + 1)<sup>2</sup> = 2  ⇒  r<sub>2</sub><sup>2</sup> = 2", "Dopolnimo do popolnih kvadratov: x² − 6x + 9 + y² + 2y + 1 = −8 + 10."),
        ("!S = πr<sub>1</sub><sup>2</sup> − πr<sub>2</sub><sup>2</sup> = 9π − 2π = 7π", "Manjši krog leži v celoti v večjem."),
    ],
)

p1n9 = naloga(
    "9", "funkcije", 6,
    r"Koti \(\alpha\), \(\beta\) in \(\gamma\) so ostri koti trikotnika. Brez uporabe računala dokažite, da je \(\sin\gamma = \dfrac{1 + 2\sqrt{6}}{6}\), če je \(\cos\alpha = \dfrac{1}{3}\) in \(\beta = 30^\circ\).",
    r"Dokaz z adicijskim izrekom.",
    [
        ("γ = 180° − α − 30° = 150° − α", ""),
        ("sin α = " + K("1 − " + U("1", "9")) + " = " + U("2" + K("2"), "3"), "α je oster kot, zato je sin α > 0."),
        ("sin γ = sin 150° cos α − cos 150° sin α", "Adicijski izrek."),
        ("= " + U("1", "2") + " · " + U("1", "3") + " + " + U(K("3"), "2") + " · " + U("2" + K("2"), "3") + " = " + U("1", "6") + " + " + U(K("6"), "3"), ""),
        ("!sin γ = " + U("1 + 2" + K("6"), "6"), ""),
    ],
    snov=FUN + "kotne_razlaga.html",
)

p1n10 = naloga(
    "10", "verjetnostni_racun", 7,
    r"Izmed prvih 30 naravnih števil naključno izberemo dve števili. Izračunajte verjetnosti dogodkov:<br>\(A\) – obe števili sta sodi,<br>\(B\) – vsaj eno število je večkratnik števila 3.",
    r"\(P(A) = \dfrac{7}{29} \approx 0{,}241\), \(P(B) = \dfrac{49}{87} \approx 0{,}563\)",
    [
        ("n = " + BINOM(30, 2) + " = 435", ""),
        ("!P(A) = " + U(BINOM(15, 2), BINOM(30, 2)) + " = " + U("105", "435") + " = " + U("7", "29"), "Sodih števil je 15."),
        ("P(B′) = " + U(BINOM(20, 2), BINOM(30, 2)) + " = " + U("190", "435") + " = " + U("38", "87"), "Nasprotni dogodek: nobeno ni večkratnik števila 3 (takih je 20)."),
        ("!P(B) = 1 − " + U("38", "87") + " = " + U("49", "87") + " ≈ 0,563", ""),
    ],
)

p1n11 = naloga(
    "11", "stevilske_mnozice", 5,
    r"Ceno puloverja so znižali za 20 %, a ker ni šel v prodajo, so ga pocenili še za 30 %. Po drugi pocenitvi ga je Jan kupil in zanj plačal 30,24 €. Odgovorite v povedih na spodnja vprašanja."
    r"<br>Koliko odstotkov prvotne cene puloverja je Jan plačal?<br>Kolikšna je bila začetna cena puloverja?<br>Kolikšna je bila cena puloverja neposredno pred drugim znižanjem?",
    r"56 %; 54 €; 43,20 €",
    [
        ("0,8 · 0,7 = 0,56", "Zaporedni znižanji se množita."),
        ("!Jan je plačal 56 % prvotne cene.", ""),
        ("c = " + U("30,24", "0,56") + " = 54", ""),
        ("!Začetna cena je bila 54 €.", ""),
        ("0,8 · 54 = 43,20", ""),
        ("!Pred drugim znižanjem je pulover stal 43,20 €.", ""),
    ],
)

p1n12 = naloga(
    "12", "zaporedja_vrste", 8,
    r"Zaporedje je dano s splošnim členom \(a_n = \dfrac{1 + 2^n}{4^n}\)."
    r"<br>12.1. Izračunajte in zapišite prve tri člene danega zaporedja. (2)"
    r"<br>12.2. Izračunajte limito danega zaporedja. (1)"
    r"<br>12.3. Zapišite zaporedje kot vsoto dveh geometrijskih zaporedij in izračunajte vsoto vrste \(\displaystyle\sum_{n=1}^{\infty} a_n\). (5)",
    r"12.1. \(\frac{3}{4}, \frac{5}{16}, \frac{9}{64}\) &nbsp; 12.2. 0 &nbsp; 12.3. \(\frac{4}{3}\)",
    [
        "## 12.1",
        ("!a<sub>1</sub> = " + U("3", "4") + ",  a<sub>2</sub> = " + U("5", "16") + ",  a<sub>3</sub> = " + U("9", "64"), ""),
        "## 12.2",
        ("!" + LIM("n→∞") + " a<sub>n</sub> = " + LIM("n→∞") + "((" + U("1", "4") + ")<sup>n</sup> + (" + U("1", "2") + ")<sup>n</sup>) = 0", ""),
        "## 12.3",
        ("a<sub>n</sub> = (" + U("1", "4") + ")<sup>n</sup> + (" + U("1", "2") + ")<sup>n</sup>", ""),
        ("Σ (" + U("1", "4") + ")<sup>n</sup> = " + U("1/4", "1 − 1/4") + " = " + U("1", "3") + ",  Σ (" + U("1", "2") + ")<sup>n</sup> = " + U("1/2", "1 − 1/2") + " = 1", "Geometrijski vrsti s |q| < 1."),
        ("!Σ a<sub>n</sub> = " + U("1", "3") + " + 1 = " + U("4", "3"), ""),
    ],
)

POLA1 = [p1n1, p1n2, p1n3, p1n4, p1n5, p1n6, p1n7, p1n8, p1n9, p1n10, p1n11, p1n12]

# =================================================================== IZPITNA POLA 2 (višja raven)
vr2n1 = naloga(
    "1", ["algebrski_izrazi_enacbe_neenacbe", "diferencialni_racun"], 13,
    r"Naloga 1 je obvezna. Dana je kvadratna enačba \((2m^2 + 3)x^2 + (3m^2 - 2)x + m^2 - 5 = 0\) z neznanko \(x\) in realnim parametrom \(m\)."
    r"<br>1.1. Dokažite, da ima enačba realne rešitve za vse vrednosti parametra \(m\). (3 točke)"
    r"<br>1.2. Izračunajte rešitvi enačbe. Določite vse vrednosti parametra \(m\), za katere sta obe rešitvi negativni. (6 točk)"
    r"<br>1.3. Za katere vrednosti parametra \(m\) je vsota rešitev enačbe najmanjša? Izračunajte rešitvi v tem primeru. (4 točke)",
    r"1.2. \(x_1 = -1\), \(x_2 = \dfrac{5 - m^2}{2m^2 + 3}\); \(m < -\sqrt{5}\) ali \(m > \sqrt{5}\) &nbsp; 1.3. Taka vrednost \(m\) ne obstaja.",
    [
        "## 1.1",
        ("D = (3m<sup>2</sup> − 2)<sup>2</sup> − 4(2m<sup>2</sup> + 3)(m<sup>2</sup> − 5) = m<sup>4</sup> + 16m<sup>2</sup> + 64", ""),
        ("!D = (m<sup>2</sup> + 8)<sup>2</sup> > 0", "Diskriminanta je za vsak m pozitivna, vodilni koeficient 2m² + 3 pa nikoli ni 0."),
        "## 1.2",
        ("x<sub>1,2</sub> = " + U("−3m<sup>2</sup> + 2 ± (m<sup>2</sup> + 8)", "2(2m<sup>2</sup> + 3)"), ""),
        ("!x<sub>1</sub> = −1,  x<sub>2</sub> = " + U("5 − m<sup>2</sup>", "2m<sup>2</sup> + 3"), ""),
        (U("5 − m<sup>2</sup>", "2m<sup>2</sup> + 3") + " < 0  ⇔  m<sup>2</sup> > 5", "Imenovalec je pozitiven."),
        ("!m < −" + K("5") + " ali m > " + K("5"), ""),
        "## 1.3",
        ("x<sub>1</sub> + x<sub>2</sub> = " + U("2 − 3m<sup>2</sup>", "2m<sup>2</sup> + 3"), "Vietovo pravilo."),
        ("(x<sub>1</sub> + x<sub>2</sub>)′(m) = " + U("−26m", "(2m<sup>2</sup> + 3)<sup>2</sup>") + " = 0  ⇒  m = 0", ""),
        (None, "Odvod je za m < 0 pozitiven, za m > 0 negativen: pri m = 0 je vsota največja (2/3). Za |m| → ∞ se vsota le bliža −3/2, a je ne doseže."),
        ("!Vrednost m, pri kateri bi bila vsota najmanjša, ne obstaja, zato tudi rešitvi ne obstajata.", ""),
    ],
)

vr2n2 = naloga(
    "2", ["zaporedja_vrste", "geometrijski_liki_telesa"], 14,
    r"Naloga 2 je obvezna. Rešite naslednje naloge iz zaporedij."
    r"<br>2.1. Trije zaporedni členi naraščajočega geometrijskega zaporedja imajo vsoto 52. Če prvemu členu prištejemo 1, drugemu 8, tretjega pa zmanjšamo za 1, dobimo zaporedne člene aritmetičnega zaporedja. Izračunajte prve tri člene obeh zaporedij. (Uganjene rešitve ne bodo točkovane.) (6 točk)"
    r"<br>2.2. Notranji koti trikotnika \(\alpha\), \(\beta\) in \(\gamma\) so zaporedni členi aritmetičnega zaporedja. Dokažite, da za stranice \(a\), \(b\) in \(c\) tega trikotnika velja zveza \(a^2 - ac + c^2 = b^2\). (3 točke)"
    r"<br>2.3. Izračunajte vse vrednosti parametra \(m\), \(m > 0\), da bodo rešitve enačbe \(x^4 - (1 + m^2)x^2 + m^2 = 0\) zaporedni členi aritmetičnega zaporedja. (5 točk)",
    r"2.1. 4, 12, 36 in 5, 20, 35 &nbsp; 2.3. \(m = 3\) ali \(m = \dfrac{1}{3}\)",
    [
        "## 2.1",
        ("a + aq + aq<sup>2</sup> = 52", ""),
        ("2(aq + 8) = (a + 1) + (aq<sup>2</sup> − 1)  ⇒  a(q − 1)<sup>2</sup> = 16", "Srednji člen aritmetičnega zaporedja je aritmetična sredina sosednjih."),
        (U("1 + q + q<sup>2</sup>", "(q − 1)<sup>2</sup>") + " = " + U("13", "4") + "  ⇒  3q<sup>2</sup> − 10q + 3 = 0", "Enačbi delimo."),
        ("q = 3,  a = 4", "q = 1/3 da padajoče zaporedje (36, 12, 4)."),
        ("!4, 12, 36  in  5, 20, 35", ""),
        "## 2.2",
        ("α + γ = 2β,  α + β + γ = 180°  ⇒  β = 60°", ""),
        ("!b<sup>2</sup> = a<sup>2</sup> + c<sup>2</sup> − 2ac cos 60° = a<sup>2</sup> − ac + c<sup>2</sup>", "Kosinusni izrek."),
        "## 2.3",
        ("(x<sup>2</sup> − 1)(x<sup>2</sup> − m<sup>2</sup>) = 0  ⇒  x ∈ {−1, 1, −m, m}", ""),
        ("m > 1: −m, −1, 1, m  ⇒  m − 1 = 2  ⇒  m = 3", "Razlika je 2."),
        ("m < 1: −1, −m, m, 1  ⇒  1 − m = 2m  ⇒  m = " + U("1", "3"), "Razlika je 2m."),
        ("!m = 3  ali  m = " + U("1", "3"), "Za m = 1 rešitve niso štiri različne."),
    ],
)

vr2n3 = naloga(
    "3", ["funkcije", "zaporedja_vrste"], 13,
    r"Naloga 3 je izbirna (izberete nalogo 3 ali 4). Dana je funkcija \(f\colon (0, \infty) \to \mathbb{R}\) s predpisom \(f(x) = 2\ln x\)."
    r"<br>3.1. Rešite enačbo \(2f(x) = f(2x)\). (3 točke)"
    r"<br>3.2. Dokažite, da je \(f\left(\frac{1}{2}\right) + f\left(\frac{2}{3}\right) = f\left(\frac{1}{3}\right)\). (3 točke)"
    r"<br>3.3. Dokažite z matematično (popolno) indukcijo, da za vsako naravno število \(n\) velja \(f\left(\frac{1}{2}\right) + f\left(\frac{2}{3}\right) + f\left(\frac{3}{4}\right) + \ldots + f\left(\frac{n}{n+1}\right) = f\left(\frac{1}{n+1}\right)\). (4 točke)"
    r"<br>3.4. Ali je vrsta \(\displaystyle\sum_{n=1}^{\infty} f\left(\frac{n}{n+1}\right)\) konvergentna? Odgovor utemeljite. (3 točke)",
    r"3.1. \(x = 2\) &nbsp; 3.4. Vrsta ni konvergentna.",
    [
        "## 3.1",
        ("4 ln x = 2 ln(2x)  ⇒  x<sup>2</sup> = 2x", ""),
        ("!x = 2", "x = 0 ni v definicijskem območju."),
        "## 3.2",
        ("!2 ln " + U("1", "2") + " + 2 ln " + U("2", "3") + " = 2 ln(" + U("1", "2") + " · " + U("2", "3") + ") = 2 ln " + U("1", "3") + " = f(" + U("1", "3") + ")", ""),
        "## 3.3",
        ("n = 1: f(" + U("1", "2") + ") = f(" + U("1", "1 + 1") + ")", "Baza indukcije."),
        ("f(" + U("1", "n + 1") + ") + f(" + U("n + 1", "n + 2") + ") = 2 ln(" + U("1", "n + 1") + " · " + U("n + 1", "n + 2") + ")", "Indukcijski korak: uporabimo predpostavko za prvih n členov."),
        ("!= 2 ln " + U("1", "n + 2") + " = f(" + U("1", "n + 2") + ")", ""),
        "## 3.4",
        ("s<sub>n</sub> = f(" + U("1", "n + 1") + ") = −2 ln(n + 1)", "Delna vsota iz 3.3."),
        ("!" + LIM("n→∞") + " s<sub>n</sub> = −∞: vrsta ni konvergentna", ""),
    ],
    snov=FUN + "logaritemska_razlaga.html",
)

vr2n4 = naloga(
    "4", "vektorji_ravnina_prostor", 13,
    r"Naloga 4 je izbirna (izberete nalogo 3 ali 4). Bazna vektorja \(\overrightarrow{AB} = \vec{a}\) in \(\overrightarrow{AD} = \vec{b}\) določata paralelogram \(ABCD\)."
    r"<br>4.1. Naj bosta \(\overrightarrow{AB} = \vec{a} = (x - 1, 1)\) in \(\overrightarrow{AD} = \vec{b} = (2, \sqrt{x - 1})\). Pri kateri vrednosti spremenljivke \(x\) paralelogram postane pravokotnik? (4 točke)"
    r"<br>4.2. Na stranici \(BC\) leži točka \(E\) tako, da velja \(|BE| : |EC| = 1 : 3\). Točka \(F\) razpolavlja stranico \(CD\), daljici \(AE\) in \(BF\) se sekata v točki \(S\). Izračunajte razmerje \(|AS| : |SE|\). (5 točk)"
    r"<br>4.3. Kot med vektorjema \(\vec{a}\) in \(\vec{b}\) meri 60°. Izračunajte dolžino vektorja \(\vec{c} = \vec{a} + 2\vec{b}\), če je \(|\vec{a}| = 4\), \(|2\vec{a} - \vec{b}| = 7\) in \(|\vec{a}| < |\vec{b}|\). (4 točke)",
    r"4.1. \(x = 1\) &nbsp; 4.2. \(8 : 1\) &nbsp; 4.3. \(|\vec{c}| = 2\sqrt{39}\)",
    [
        "## 4.1",
        ("a⃗ · b⃗ = 2(x − 1) + " + K("x − 1") + " = 0", "Pravokotnik: a⃗ ⊥ b⃗."),
        (K("x − 1") + " = 2 − 2x  ⇒  4x<sup>2</sup> − 9x + 5 = 0  ⇒  x ∈ {1, " + U("5", "4") + "}", "Kvadriramo; preizkus je obvezen."),
        ("!x = 1", "Za x = 5/4 je leva stran 1/2, desna pa −1/2."),
        "## 4.2",
        ("AE⃗ = a⃗ + " + U("1", "4") + "b⃗,  BF⃗ = b⃗ − " + U("1", "2") + "a⃗", ""),
        ("AS⃗ = n(a⃗ + " + U("1", "4") + "b⃗) = a⃗ + m(b⃗ − " + U("1", "2") + "a⃗)", ""),
        ("n = 1 − " + U("m", "2") + ",  " + U("n", "4") + " = m  ⇒  n = " + U("8", "9") + ",  m = " + U("2", "9"), "Primerjamo koeficienta pri a⃗ in b⃗."),
        ("!|AS| : |SE| = " + U("8", "9") + " : " + U("1", "9") + " = 8 : 1", ""),
        "## 4.3",
        ("|2a⃗ − b⃗|<sup>2</sup> = 4 · 16 − 4 · 4|b⃗| · " + U("1", "2") + " + |b⃗|<sup>2</sup> = 49", ""),
        ("|b⃗|<sup>2</sup> − 8|b⃗| + 15 = 0  ⇒  |b⃗| = 5", "|b⃗| = 3 ne ustreza pogoju |a⃗| < |b⃗|."),
        ("|c⃗|<sup>2</sup> = 16 + 4 · 4 · 5 · " + U("1", "2") + " + 4 · 25 = 156", ""),
        ("!|c⃗| = 2" + K("39"), ""),
    ],
)

POLE = [
    ("osnovna", 1, POLA1),
    ("visja", 1, POLA1),
    ("visja", 2, [vr2n1, vr2n2, vr2n3, vr2n4]),
]
