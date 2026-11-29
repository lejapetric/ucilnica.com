# Jesenski rok 2021, prave pole RIC: M212-401-1-1, M212-401-1-2 (osnovna), M212-402-1-1, M212-402-1-2 (višja)
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M212-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, MEJA, LIM, BINOM, naloga, tabela, mreza, krivulja, tocka, svg, MODRA, RDECA
from slike import krivulja_omejena, crta

LETO, ROK = 2021, "jesenski"
FUN = "/views/matematika/snov/funkcije/"
S2 = K("2")


def _puscica(X, Y, x1, y1, x2, y2, napis, nx, ny, barva=MODRA):
    """Vektor od (x1, y1) do (x2, y2) z ostjo in oznako pri (nx, ny) v koordinatah mreže."""
    a, b, c, d = X(x1), Y(y1), X(x2), Y(y2)
    kot = math.atan2(d - b, c - a)
    k1 = (c - 9 * math.cos(kot - 0.4), d - 9 * math.sin(kot - 0.4))
    k2 = (c - 9 * math.cos(kot + 0.4), d - 9 * math.sin(kot + 0.4))
    return (f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="{barva}" stroke-width="2"/>'
            f'<polygon points="{c:.1f},{d:.1f} {k1[0]:.1f},{k1[1]:.1f} {k2[0]:.1f},{k2[1]:.1f}" fill="{barva}"/>'
            f'<text x="{X(nx):.1f}" y="{Y(ny):.1f}" font-size="13" font-style="italic" fill="currentColor">{napis}</text>')


def _lik_mreza(tocke, X, Y, barva="currentColor", prosojnost=0.25):
    pts = " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in tocke)
    return f'<polygon points="{pts}" fill="{barva}" fill-opacity="{prosojnost}" stroke="{barva}" stroke-width="1.6"/>'


# =================================================================== IZPITNA POLA 1 (brez računala)
p1a1 = naloga(
    "A1", "stevilske_mnozice", 3,
    r"V spodnji preglednici ob vsaki trditvi obkrožite DA, če je trditev resnična (pravilna), ali NE, če je trditev neresnična (nepravilna). (Glejte prvo trditev.)"
    + tabela(["Trditev", "Resničnost trditve"], [["Število 125 je deljivo s 5.", "DA"], ["Število 2021 je deljivo s 5.", ""],
                                                [r"Število \(2^{2021} + 2^{2023}\) je deljivo s 5.", ""], ["Število 100! je deljivo s 5.", ""]]),
    r"NE, DA, DA",
    [
        ("!2021: NE", "Zadnja števka je 1, deljiva s 5 so le števila, ki se končajo z 0 ali 5."),
        ("2<sup>2021</sup> + 2<sup>2023</sup> = 2<sup>2021</sup>(1 + 2<sup>2</sup>) = 5 · 2<sup>2021</sup>", "Izpostavimo skupni faktor."),
        ("!2<sup>2021</sup> + 2<sup>2023</sup>: DA", ""),
        ("!100! = 1 · 2 · … · 5 · … · 100: DA", "Med faktorji je tudi 5."),
    ],
)


def _p1a2(X, Y):
    return _lik_mreza([(1, 4), (3, 4), (4, 2), (3, 1), (2, 1)], X, Y)


p1a2 = naloga(
    "A2", "geometrijski_liki_telesa", 2,
    r"Izračunajte ploščino lika." + mreza((-0.5, 5), (-0.5, 5), _p1a2, sirina=220),
    r"\(S = 6\)",
    [
        ("S<sub>pravokotnika</sub> = 3 · 3 = 9", "Lik včrtamo v pravokotnik [1, 4] × [1, 4]."),
        ("S<sub>odrezano</sub> = " + U("1 · 3", "2") + " + " + U("1 · 2", "2") + " + " + U("1 · 1", "2") + " = 3", "Odštejemo tri pravokotne trikotnike v vogalih (levo, desno zgoraj, desno spodaj)."),
        ("!S = 9 − 3 = 6", ""),
    ],
)


def _p1a3(X, Y):
    f = lambda x: (x + 2) / (x - 1)
    return (crta(X, Y, 1, -5, 1, 6, RDECA, crtkano=True) + crta(X, Y, -6, 1, 6, 1, RDECA, crtkano=True)
            + krivulja_omejena(X, Y, f, -6, 6, -5, 6)
            + tocka(X, Y, -2, 0, "−2", -14, 14) + tocka(X, Y, 0, -2, "−2", 5, 12))


p1a3 = naloga(
    "A3", "funkcije", 3,
    r"Brez uporabe odvoda narišite graf racionalne funkcije \(f\colon \mathbb{R} - \{1\} \to \mathbb{R}\), dane s predpisom \(f(x) = \dfrac{x + 2}{x - 1}\).",
    r"Ničla \(x = -2\), pol \(x = 1\), vodoravna asimptota \(y = 1\), \(f(0) = -2\).",
    [
        ("x + 2 = 0  ⇒  x = −2", "Ničla."),
        ("x − 1 = 0  ⇒  x = 1", "Pol (navpična asimptota), lihe stopnje: funkcija tam spremeni predznak."),
        ("y = 1", "Vodoravna asimptota: števec in imenovalec imata enako stopnjo, količnik vodilnih koeficientov je 1."),
        ("f(0) = " + U("2", "−1") + " = −2", "Presečišče z osjo y."),
        ("@slika", mreza((-6, 6), (-5, 6), _p1a3, sirina=300)),
    ],
    snov=FUN + "racionalna_razlaga.html",
)


def _p1a4(X, Y):
    return (_puscica(X, Y, 0, 0, -5, 2, "a⃗", -3.6, 1.5) + _puscica(X, Y, -4, -2, 1, -3, "b⃗", -1.6, -3.2, RDECA))


p1a4 = naloga(
    "A4", "vektorji_ravnina_prostor", 2,
    r"Zapišite koordinate (komponente) vektorjev \(\vec{a}\) in \(\vec{b}\), ki sta narisana na sliki." + mreza((-6, 2), (-4, 3), _p1a4, sirina=280),
    r"\(\vec{a} = (-5, 2)\), \(\vec{b} = (5, -1)\)",
    [
        ("!a⃗ = (−5 − 0, 2 − 0) = (−5, 2)", "Koordinate vektorja: konec minus začetek."),
        ("!b⃗ = (1 − (−4), −3 − (−2)) = (5, −1)", ""),
    ],
)

p1a5 = naloga(
    "A5", "geometrijski_liki_telesa", 3,
    r"Sod v obliki valja ima višino 50 cm in prostornino 20 ℓ. Izračunajte polmer valja. Rezultat zapišite v decimetrih, zaokroženo na eno decimalko.",
    r"\(r \approx 1{,}1\ \mathrm{dm}\)",
    [
        ("v = 5 dm,  V = 20 dm<sup>3</sup>", "1 ℓ = 1 dm³."),
        ("πr<sup>2</sup> · 5 = 20  ⇒  r<sup>2</sup> = " + U("4", "π"), "V = πr²v."),
        ("!r = " + U("2", K("π")) + " ≈ 1,1 dm", ""),
    ],
)

p1a6 = naloga(
    "A6", "diferencialni_racun", 2,
    r"Izračunajte odvod funkcije s predpisom \(f(x) = \sin x - \mathrm{e}^{-x}\).",
    r"\(f'(x) = \cos x + \mathrm{e}^{-x}\)",
    [
        ("(e<sup>−x</sup>)′ = e<sup>−x</sup> · (−1)", "Odvod posredne funkcije."),
        ("!f′(x) = cos x + e<sup>−x</sup>", ""),
    ],
)


def _kvadrat_odrezan():
    o, s = 30, 140 / 7
    d = [f'<polygon points="{o},{20} {o + 140},{20} {o + 140},{160} {o + 4 * s},{160} {o},{160 - 4 * s}" fill="currentColor" fill-opacity="0.2" stroke="currentColor" stroke-width="1.6"/>',
         f'<polyline points="{o},{160 - 4 * s} {o},{160} {o + 4 * s},{160}" fill="none" stroke="currentColor" stroke-width="1"/>',
         f'<text x="{o + 66}" y="14" font-size="13" font-style="italic" fill="currentColor">a</text>',
         f'<text x="{o + 32}" y="{160 - 26}" font-size="13" font-style="italic" fill="currentColor">x</text>',
         f'<text x="{o + 4 * s + 26}" y="176" font-size="13" font-style="italic" fill="currentColor">y</text>']
    return svg(200, 182, "".join(d), "Kvadrat z odrezanim vogalom")


p1a7 = naloga(
    "A7", "geometrijski_liki_telesa", 3,
    r"Kvadratu s stranico dolžine 7 odrežemo enakokraki pravokotni trikotnik s krakoma dolžine 4 (glejte sliko). Izračunajte obseg tako nastalega petkotnika." + _kvadrat_odrezan(),
    r"\(o = 20 + 4\sqrt{2}\)",
    [
        ("x = 4" + S2, "Hipotenuza enakokrakega pravokotnega trikotnika s krakoma 4."),
        ("y = 7 − 4 = 3", "Ostanek stranice (enako na obeh odrezanih stranicah)."),
        ("!o = 7 + 7 + 3 + 3 + 4" + S2 + " = 20 + 4" + S2, ""),
    ],
)

p1a8 = naloga(
    "A8", "funkcije", 2,
    r"Funkcija \(f\colon \mathbb{R} \to \mathbb{R}\) ima predpis \(f(x) = \sqrt[5]{x}\). Zapišite predpis inverzne funkcije \(f^{-1}\) in predpis odvoda \(f'\) dane funkcije \(f\).",
    r"\(f^{-1}(x) = x^5\), \(f'(x) = \dfrac{1}{5}x^{-4/5} = \dfrac{1}{5\sqrt[5]{x^4}}\)",
    [
        ("y = " + K("x", 5) + "  ⇒  x = y<sup>5</sup>", "Izrazimo x in zamenjamo vlogi spremenljivk."),
        ("!f<sup>−1</sup>(x) = x<sup>5</sup>", ""),
        ("!f′(x) = (x<sup>1/5</sup>)′ = " + U("1", "5") + " x<sup>−4/5</sup> = " + U("1", "5" + K("x<sup>4</sup>", 5)), "Odvod potence."),
    ],
)

p1b1 = naloga(
    "B1", "stevilske_mnozice", 5,
    r"Dana je kvadratna enačba \(x^2 - 2x + a = 0\). Naj bo \(x_1 = 1 - 2\mathrm{i}\) rešitev enačbe. Zapišite še drugo rešitev in izračunajte \(a\). "
    r"Izračunajte, za katere \(a \in \mathbb{R}\) enačba \(x^2 - 2x + a = 0\) nima realnih rešitev.",
    r"\(x_2 = 1 + 2\mathrm{i}\), \(a = 5\); ni realnih rešitev za \(a > 1\).",
    [
        ("!x<sub>2</sub> = x̄<sub>1</sub> = 1 + 2i", "Enačba ima realne koeficiente, zato sta rešitvi konjugirani."),
        ("!a = x<sub>1</sub> x<sub>2</sub> = 1 + 4 = 5", "Vietovo pravilo: produkt rešitev je prosti člen."),
        ("D = 4 − 4a < 0", "Realnih rešitev ni, ko je diskriminanta negativna."),
        ("!a > 1", ""),
    ],
)


def _p1b2(X, Y):
    r5 = math.sqrt(5)
    return (f'<circle cx="{X(0):.1f}" cy="{Y(0):.1f}" r="{X(5) - X(0):.1f}" fill="none" stroke="{MODRA}" stroke-width="2"/>'
            + crta(X, Y, -3.2, -6.4, 3.2, 6.4, RDECA, debelina=2)
            + tocka(X, Y, r5, 2 * r5, "P₁", 7, 4) + tocka(X, Y, -r5, -2 * r5, "P₂", -24, 4))


p1b2 = naloga(
    "B2", "stoznice", 8,
    r"V ravnino, opremljeno s koordinatnim sistemom, narišite krožnico z enačbo \(x^2 + y^2 = 25\) in premico z enačbo \(2x - y = 0\) ter izračunajte in zapišite njuni presečišči.",
    r"\(P_1(\sqrt{5}, 2\sqrt{5})\), \(P_2(-\sqrt{5}, -2\sqrt{5})\)",
    [
        ("@slika", mreza((-7, 7), (-7, 7), _p1b2, sirina=280)),
        (None, "Krožnica ima središče v izhodišču in polmer 5, premica y = 2x gre skozi izhodišče s smernim koeficientom 2."),
        ("x<sup>2</sup> + (2x)<sup>2</sup> = 25  ⇒  5x<sup>2</sup> = 25", "Vstavimo y = 2x v enačbo krožnice."),
        ("x = ±" + K("5"), ""),
        ("!P<sub>1</sub>(" + K("5") + ", 2" + K("5") + "),  P<sub>2</sub>(−" + K("5") + ", −2" + K("5") + ")", "y = 2x."),
    ],
)

p1b3 = naloga(
    "B3", "funkcije", 6,
    r"Dana je funkcija \(f\) s predpisom \(f(x) = -4\sin\left(x + \dfrac{\pi}{4}\right)\). Izračunajte \(f\left(\dfrac{\pi}{4}\right)\) in ničle funkcije \(f\) ter zapišite zalogo vrednosti \(Z_f\). "
    r"Izračunajte smerni koeficient tangente na graf funkcije \(f\) v točki \(T\left(\dfrac{3\pi}{4}, 0\right)\).",
    r"\(f\left(\dfrac{\pi}{4}\right) = -4\); ničle \(x = -\dfrac{\pi}{4} + k\pi,\ k \in \mathbb{Z}\); \(Z_f = [-4, 4]\); \(k = 4\)",
    [
        ("!f(" + U("π", "4") + ") = −4 sin " + U("π", "2") + " = −4", ""),
        ("x + " + U("π", "4") + " = kπ", "Sinus je enak 0 pri večkratnikih π."),
        ("!x = −" + U("π", "4") + " + kπ,  k ∈ ℤ", ""),
        ("!Z<sub>f</sub> = [−4, 4]", "Amplituda je 4."),
        ("f′(x) = −4 cos(x + " + U("π", "4") + ")", ""),
        ("!k = f′(" + U("3π", "4") + ") = −4 cos π = 4", "Smerni koeficient tangente je vrednost odvoda."),
    ],
    snov=FUN + "kotne_razlaga.html",
)

p1b4 = naloga(
    "B4", "funkcije", 7,
    r"Naj bo \(f\) funkcija s predpisom \(f(x) = a \cdot 3^{x-1} + b\), \(a, b \in \mathbb{R}\). Izračunajte števili \(a\) in \(b\), če je \(f(1) = -1\) in \(f(3) = -17\). "
    r"Naj bo \(a = b = 1\). Zapišite največjo množico, na kateri je funkcija \(f\) definirana, in zalogo vrednosti funkcije \(f\).",
    r"\(a = -2\), \(b = 1\); \(D_f = \mathbb{R}\), \(Z_f = (1, \infty)\)",
    [
        ("f(1) = a + b = −1", "3⁰ = 1."),
        ("f(3) = 9a + b = −17", ""),
        ("8a = −16", "Odštejemo enačbi."),
        ("!a = −2,  b = 1", ""),
        ("f(x) = 3<sup>x−1</sup> + 1", "Za a = b = 1."),
        ("!D<sub>f</sub> = ℝ", "Eksponentna funkcija je definirana za vsa realna števila."),
        ("!Z<sub>f</sub> = (1, ∞)", "3<sup>x−1</sup> zavzame vse pozitivne vrednosti, premik za 1 navzgor."),
    ],
    snov=FUN + "eksponentna_razlaga.html",
)


def _p1b5(X, Y):
    p = lambda x: -(x + 3) ** 2 * (x - 2) / 9
    n = 80
    s1 = " ".join(f"{X(-3 + 5 * i / n):.1f},{Y(p(-3 + 5 * i / n)):.1f}" for i in range(n + 1))
    s2 = " ".join(f"{X(2 + i / n):.1f},{Y(p(2 + i / n)):.1f}" for i in range(n + 1))
    return (f'<polygon points="{s1}" fill="{MODRA}" fill-opacity="0.2" stroke="none"/>'
            f'<polygon points="{s2} {X(3):.1f},{Y(0):.1f}" fill="{RDECA}" fill-opacity="0.2" stroke="none"/>'
            + crta(X, Y, 3, 0.6, 3, -4.4, "currentColor", crtkano=True)
            + krivulja_omejena(X, Y, p, -4.3, 3.6, -4.5, 6)
            + f'<text x="{X(-1.2):.1f}" y="{Y(1.2):.1f}" font-size="13" fill="currentColor">S₁</text>'
            f'<text x="{X(2.25):.1f}" y="{Y(-0.6):.1f}" font-size="11" fill="currentColor">S₂</text>'
            f'<text x="{X(0.3):.1f}" y="{Y(4.6):.1f}" font-size="13" font-style="italic" fill="{MODRA}">p</text>'
            + tocka(X, Y, -3, 0, "−3", -10, 14) + tocka(X, Y, 2, 0, "2", -12, 14))


p1b5 = naloga(
    "B5", "integralski_racun", 6,
    r"Na sliki je narisan graf polinoma \(p\) tretje stopnje. Ploščina lika \(S_1\), ki ga graf omejuje z abscisno osjo med ničlama \(-3\) in \(2\), je enaka \(\dfrac{625}{108}\), "
    r"ploščina lika \(S_2\), ki ga graf omejuje z abscisno osjo in premico \(x = 3\), pa je enaka \(\dfrac{193}{108}\)."
    + mreza((-5, 4), (-5, 6), _p1b5, sirina=280)
    + r"Zapišite predpis \(p(x)\) polinoma \(p\) v faktorizirani obliki in izračunajte vodilni koeficient. Izračunajte \(\displaystyle\int_{-3}^{3} p(x)\,\mathrm{d}x\).",
    r"\(p(x) = -\dfrac{1}{9}(x + 3)^2(x - 2)\), vodilni koeficient \(-\dfrac{1}{9}\); \(\displaystyle\int_{-3}^{3} p(x)\,\mathrm{d}x = 4\)",
    [
        ("p(x) = a(x + 3)<sup>2</sup>(x − 2)", "Pri −3 se graf osi le dotakne (dvojna ničla), pri 2 jo seka (enojna ničla)."),
        ("p(0) = a · 9 · (−2) = 2", "Z grafa preberemo začetno vrednost p(0) = 2."),
        ("!a = −" + U("1", "9") + ",  p(x) = −" + U("1", "9") + "(x + 3)<sup>2</sup>(x − 2)", ""),
        (INT("3", "−3") + " p(x) dx = S<sub>1</sub> − S<sub>2</sub>", "Na [−3, 2] je graf nad osjo x, na [2, 3] pod njo."),
        ("!" + INT("3", "−3") + " p(x) dx = " + U("625", "108") + " − " + U("193", "108") + " = " + U("432", "108") + " = 4", ""),
    ],
    snov=FUN + "polinomska_razlaga.html",
)


def _p1b6(X, Y):
    f = lambda x: 1 + 1 / x
    n = 60
    krv = " ".join(f"{X(1 + 2 * i / n):.1f},{Y(f(1 + 2 * i / n)):.1f}" for i in range(n + 1))
    return (f'<polygon points="{X(0):.1f},{Y(4 / 3):.1f} {X(0):.1f},{Y(2):.1f} {krv}" fill="currentColor" fill-opacity="0.2" stroke="currentColor" stroke-width="1"/>'
            + crta(X, Y, 1, 0, 1, 2, crtkano=True) + crta(X, Y, 3, 0, 3, 4 / 3, crtkano=True)
            + krivulja(X, Y, f, 0.22, 5.4) + tocka(X, Y, 3, 0, "3", -4, 14)
            + f'<text x="{X(4.4):.1f}" y="{Y(1.55):.1f}" font-size="13" font-style="italic" fill="{MODRA}">f</text>')


p1b6 = naloga(
    "B6", "integralski_racun", 8,
    r"Na sliki je del grafa funkcije \(f\) s predpisom \(f(x) = 1 + \dfrac{1}{x}\). Izračunajte ploščino osenčenega območja. Rezultat naj bo točen."
    + mreza((-0.5, 5.5), (-0.5, 5.5), _p1b6, sirina=260),
    r"\(S = \ln 3\)",
    [
        ("f(1) = 2,  f(3) = " + U("4", "3"), "Osenčeno območje leži med premicama y = 4/3 in y = 2."),
        ("S<sub>1</sub> = 1 · (2 − " + U("4", "3") + ") = " + U("2", "3"), "Na [0, 1] je osenčen pravokotnik."),
        ("S<sub>2</sub> = " + INT("3", "1") + " (1 + " + U("1", "x") + " − " + U("4", "3") + ") dx = (ln x − " + U("x", "3") + ")" + MEJA("3", "1"), "Na [1, 3] je osenčeno med grafom in premico y = 4/3."),
        ("S<sub>2</sub> = ln 3 − 1 + " + U("1", "3") + " = ln 3 − " + U("2", "3"), ""),
        ("!S = S<sub>1</sub> + S<sub>2</sub> = ln 3", ""),
    ],
)

vr1c1 = naloga(
    "C1", "geometrijski_liki_telesa", 10,
    r"Rešite spodnji med seboj neodvisni nalogi."
    r"<br>1.1. V trikotniku \(ABC\) s podatki \(c = |AB| = 6\) cm, \(a : b = 3 : 4\), \(\alpha : \beta = 1 : 2\) izračunajte velikost kota \(\alpha\) in dolžino stranice \(a\). "
    r"Rezultata zapišite zaokroženo na dve decimalki. (4 točke)"
    r"<br>1.2. V trikotniku \(ABC\) leži točka \(T\) na stranici \(BC\) tako, da je \(|BT| : |TC| = 3 : 4\), točka \(U\) pa razpolavlja stranico \(AC\). "
    r"Naj bo točka \(P\) presečišče daljic \(AT\) in \(BU\). Izračunajte razmerje \(|AP| : |PT|\). (6 točk)",
    r"1.1. \(\alpha \approx 48{,}19°\), \(a = \dfrac{54}{7} \approx 7{,}71\) cm &nbsp; 1.2. \(|AP| : |PT| = 7 : 3\)",
    [
        "## 1.1",
        (U("a", "b") + " = " + U("sin α", "sin 2α") + " = " + U("1", "2 cos α") + " = " + U("3", "4"), "Sinusni izrek in β = 2α."),
        ("!cos α = " + U("2", "3") + ",  α ≈ 48,19°", ""),
        ("γ = 180° − 3α ≈ 35,43°", ""),
        ("!a = " + U("c sin α", "sin γ") + " ≈ 7,71 cm", "Točno: sin 3α = sin α(3 − 4 sin²α) = 7/9 sin α, zato a = 6 · 9/7 = 54/7."),
        "## 1.2",
        ("AT⃗ = a⃗ + " + U("3", "7") + "(b⃗ − a⃗) = " + U("4", "7") + "a⃗ + " + U("3", "7") + "b⃗", "Naj bo a⃗ = AB⃗, b⃗ = AC⃗; T deli BC v razmerju 3 : 4."),
        ("AP⃗ = m AT⃗ = a⃗ + n(" + U("1", "2") + "b⃗ − a⃗)", "P leži na AT in na BU."),
        (U("4m", "7") + " = 1 − n,  " + U("3m", "7") + " = " + U("n", "2"), "Primerjamo koeficienta pri nekolinearnih a⃗ in b⃗."),
        ("m = " + U("7", "10"), ""),
        ("!|AP| : |PT| = 7 : 3", ""),
    ],
)

vr1c2 = naloga(
    "C2", "funkcije", 10,
    r"Dana je funkcija \(f\colon \mathbb{R} \to \mathbb{R}\) s predpisom \(f(x) = \dfrac{\mathrm{e}^x}{(1 + \mathrm{e}^x)^2}\)."
    r"<br>2.1. Dokažite, da je \(f\) soda funkcija, in zapišite zalogo vrednosti funkcije \(f\). (3 točke)"
    r"<br>2.2. Zapišite predpis funkcije \(F\), katere odvod je funkcija \(f\), in velja \(F(0) = \dfrac{1}{2}\). (4 točke)"
    r"<br>2.3. Naj bo število \(a \in \mathbb{R}\) izbrano tako, da velja \(\displaystyle\int_0^a f(x)\,\mathrm{d}x = \dfrac{1}{4}\). Izračunajte število \(a\). "
    r"Za to realno število \(a\) izračunajte še \(\displaystyle\int_{-a}^{a} f(x)\,\mathrm{d}x\). (3 točke)",
    r"2.1. \(Z_f = \left(0, \dfrac{1}{4}\right]\) &nbsp; 2.2. \(F(x) = \dfrac{\mathrm{e}^x}{1 + \mathrm{e}^x}\) &nbsp; 2.3. \(a = \ln 3\), \(\displaystyle\int_{-a}^{a} f(x)\,\mathrm{d}x = \dfrac{1}{2}\)",
    [
        "## 2.1",
        ("f(−x) = " + U("e<sup>−x</sup>", "(1 + e<sup>−x</sup>)<sup>2</sup>") + " = " + U("e<sup>−x</sup> · e<sup>2x</sup>", "(e<sup>x</sup> + 1)<sup>2</sup>") + " = f(x)", "Števec in imenovalec pomnožimo z e<sup>2x</sup>."),
        ("f(x) = " + U("1", "e<sup>−x</sup> + 2 + e<sup>x</sup>"), "Delimo z e<sup>x</sup>."),
        ("e<sup>x</sup> + e<sup>−x</sup> ≥ 2", "Vsota pozitivnega števila in njegove obratne vrednosti; enakost pri x = 0. Ko gre |x| → ∞, gre f proti 0."),
        ("!Z<sub>f</sub> = (0, " + U("1", "4") + "]", ""),
        "## 2.2",
        (INT("", "") + " " + U("e<sup>x</sup>", "(1 + e<sup>x</sup>)<sup>2</sup>") + " dx = " + INT("", "") + " " + U("dt", "t<sup>2</sup>") + " = −" + U("1", "t") + " + C", "Uvedemo novo spremenljivko t = 1 + e<sup>x</sup>, dt = e<sup>x</sup> dx."),
        ("F(x) = 1 − " + U("1", "1 + e<sup>x</sup>"), "Iz F(0) = −1/2 + C = 1/2 sledi C = 1."),
        ("!F(x) = " + U("e<sup>x</sup>", "1 + e<sup>x</sup>"), ""),
        "## 2.3",
        ("F(a) − F(0) = " + U("e<sup>a</sup>", "1 + e<sup>a</sup>") + " − " + U("1", "2") + " = " + U("1", "4"), ""),
        ("4e<sup>a</sup> = 3 + 3e<sup>a</sup>  ⇒  e<sup>a</sup> = 3", ""),
        ("!a = ln 3", ""),
        ("!" + INT("a", "−a") + " f(x) dx = 2 · " + U("1", "4") + " = " + U("1", "2"), "f je soda, zato je integral na simetričnem intervalu dvakratnik integrala na [0, a]."),
    ],
)

# =================================================================== IZPITNA POLA 2 (z računalom)
p2a1 = naloga(
    "A1", "mnozice", 2,
    r"V spodnji preglednici so dane izjave. Ugotovite njihove logične vrednosti in v razdelku Vrednost izjave obkrožite 1, če je izjava resnična (pravilna), ali 0, če je izjava neresnična (nepravilna)."
    + tabela(["Izjava", "Vrednost izjave"], [[r"\(A\): Število 49 je praštevilo.", ""], [r"\(B\): Največji skupni delitelj števil 36 in 84 je 12.", ""]]),
    r"\(A\): 0, \(B\): 1",
    [
        ("!49 = 7 · 7,  A: 0", "49 ni praštevilo."),
        ("36 = 2<sup>2</sup> · 3<sup>2</sup>,  84 = 2<sup>2</sup> · 3 · 7", "Razcep na prafaktorje."),
        ("!D(36, 84) = 2<sup>2</sup> · 3 = 12,  B: 1", ""),
    ],
)

p2a2 = naloga(
    "A2", "geometrijski_liki_telesa", 2,
    r"Vsota velikosti središčnega in obodnega kota nad istim krožnim lokom je 33°. Koliko meri vsak izmed njiju?",
    r"Obodni kot meri 11°, središčni 22°.",
    [
        ("φ + 2φ = 33°", "Središčni kot je dvakrat večji od obodnega nad istim lokom."),
        ("!obodni φ = 11°,  središčni 2φ = 22°", ""),
    ],
)

p2a3 = naloga(
    "A3", "funkcije", 2,
    r"Zapišite teme grafa kvadratne funkcije, dane s predpisom \(f(x) = x^2 - 2x + 1\).",
    r"\(T(1, 0)\)",
    [
        ("f(x) = (x − 1)<sup>2</sup>", "Popoln kvadrat."),
        ("!T(1, 0)", ""),
    ],
    snov=FUN + "kvadratna_razlaga.html",
)

p2a4 = naloga(
    "A4", "zaporedja_vrste", 3,
    r"Dano je zaporedje s splošnim členom \(a_n = 20 - 3n\). Izračunajte vsoto vseh pozitivnih členov danega zaporedja.",
    r"\(s_6 = 57\)",
    [
        ("a<sub>1</sub> = 17,  d = −3", "Zaporedje je aritmetično."),
        ("20 − 3n > 0  ⇒  n < 6,67", "Pozitivnih je prvih 6 členov."),
        ("!s<sub>6</sub> = " + U("6", "2") + "(17 + 2) = 57", "a₆ = 2."),
    ],
)

p2a5 = naloga(
    "A5", "algebrski_izrazi_enacbe_neenacbe", 2,
    r"Cena puloverja je bila znižana za 20 %. Kolikšna je bila prvotna cena puloverja, če je po znižanju stal 84 €?",
    r"105 €",
    [
        ("0,8 C = 84", "Po znižanju ostane 80 % cene."),
        ("!C = 105 €", ""),
    ],
)

p2a6 = naloga(
    "A6", "integralski_racun", 3,
    r"Izračunajte določena integrala \(\displaystyle\int_0^{2\sqrt{2}} x\,\mathrm{d}x\) in \(\displaystyle\int_{-2\sqrt{2}}^{2\sqrt{2}} x\,\mathrm{d}x\).",
    r"4 in 0",
    [
        ("!" + INT("2" + S2, "0") + " x dx = " + U("x<sup>2</sup>", "2") + MEJA("2" + S2, "0") + " = " + U("8", "2") + " = 4", ""),
        ("!" + INT("2" + S2, "−2" + S2) + " x dx = " + U("8", "2") + " − " + U("8", "2") + " = 0", "Funkcija je liha, interval simetričen."),
    ],
)


def _trikotnik():
    A, B = (30, 150), (230, 150)
    C = (64.6, 20.8)
    d = [f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]}" fill="none" stroke="currentColor" stroke-width="1.6"/>',
         f'<path d="M{A[0] + 24},{A[1]} A24,24 0 0 0 {A[0] + 24 * math.cos(math.radians(75)):.1f},{A[1] - 24 * math.sin(math.radians(75)):.1f}" fill="none" stroke="currentColor"/>',
         f'<path d="M{B[0] - 26 * math.cos(math.radians(52.5)):.1f},{B[1] - 26 * math.sin(math.radians(52.5)):.1f} A26,26 0 0 0 {B[0] - 26},{B[1]}" fill="none" stroke="currentColor"/>',
         f'<text x="{A[0] + 12}" y="{A[1] - 12}" font-size="12" font-style="italic" fill="currentColor">α</text>',
         f'<text x="{B[0] - 34}" y="{B[1] - 12}" font-size="12" font-style="italic" fill="currentColor">β</text>',
         f'<text x="{A[0] - 14}" y="{A[1] + 4}" font-size="13" font-style="italic" fill="currentColor">A</text>',
         f'<text x="{B[0] + 4}" y="{B[1] + 4}" font-size="13" font-style="italic" fill="currentColor">B</text>',
         f'<text x="{C[0] - 4}" y="{C[1] - 6}" font-size="13" font-style="italic" fill="currentColor">C</text>']
    return svg(250, 165, "".join(d), "Trikotnik ABC")


p2a7 = naloga(
    "A7", "geometrijski_liki_telesa", 3,
    r"Izračunajte dolžino stranice \(AC\) (glejte sliko), če so \(\alpha = 75°\), \(\beta = 52{,}5°\) in \(|BC| = 12\). Rezultat zaokrožite na tri decimalke." + _trikotnik(),
    r"\(|AC| \approx 9{,}856\)",
    [
        (U("|AC|", "sin β") + " = " + U("|BC|", "sin α"), "Sinusni izrek."),
        ("!|AC| = " + U("12 · sin 52,5°", "sin 75°") + " ≈ 9,856", ""),
    ],
)

p2a8 = naloga(
    "A8", "funkcije", 3,
    r"Funkcija \(h\colon [0, 20] \to \mathbb{R}\) s predpisom \(h(t) = 3 \cdot 1{,}2^t + 14\) opisuje spreminjanje višine predmeta v odvisnosti od časa. Čas je merjen v sekundah, višina pa v metrih. "
    r"Izračunajte, na kolikšni višini je predmet ob času \(t = 0\). Izračunajte, kdaj je predmet na višini 30 metrov. Rezultat zaokrožite na eno decimalko.",
    r"\(h(0) = 17\) m; \(t \approx 9{,}2\) s",
    [
        ("!h(0) = 3 + 14 = 17 m", ""),
        ("3 · 1,2<sup>t</sup> + 14 = 30  ⇒  1,2<sup>t</sup> = " + U("16", "3"), ""),
        ("!t = " + U("log(16/3)", "log 1,2") + " ≈ 9,2 s", "Logaritmiramo."),
    ],
    snov=FUN + "eksponentna_razlaga.html",
)


def _p2b1(X, Y):
    return (krivulja(X, Y, lambda x: x / 2 + 1.5, -6, 4)
            + f'<polygon points="{X(-3):.1f},{Y(0):.1f} {X(0):.1f},{Y(0):.1f} {X(0):.1f},{Y(1.5):.1f}" fill="{MODRA}" fill-opacity="0.2" stroke="none"/>'
            + tocka(X, Y, -3, 0, "−3", -10, 14) + tocka(X, Y, 0, 1.5, "3/2", 5, -4)
            + f'<text x="{X(2.6):.1f}" y="{Y(3.6):.1f}" font-size="13" font-style="italic" fill="{MODRA}">p</text>')


p2b1 = naloga(
    "B1", "funkcije", 7,
    r"Dana je premica \(p\) z enačbo \(x - 2y + 3 = 0\). Narišite premico \(p\) in izračunajte ploščino trikotnika, ki ga premica \(p\) oklepa s koordinatnima osema. "
    r"Zapišite enačbo premice, ki je vzporedna premici \(p\) in poteka skozi točko \(A(-2, -10)\).",
    r"\(S = \dfrac{9}{4}\); \(y = \dfrac{1}{2}x - 9\)",
    [
        ("y = " + U("1", "2") + "x + " + U("3", "2"), "Eksplicitna oblika."),
        ("@slika", mreza((-6, 4), (-2, 4), _p2b1, sirina=300)),
        ("presečišči: (−3, 0) in (0, " + U("3", "2") + ")", "Ničla in začetna vrednost."),
        ("!S = " + U("3 · 3/2", "2") + " = " + U("9", "4"), "Pravokotni trikotnik s katetama na oseh."),
        ("y + 10 = " + U("1", "2") + "(x + 2)", "Vzporedna premica ima enak smerni koeficient."),
        ("!y = " + U("1", "2") + "x − 9", ""),
    ],
    snov=FUN + "linearna_razlaga.html",
)

p2b2 = naloga(
    "B2", "geometrijski_liki_telesa", 5,
    r"V prazen akvarij, ki stoji na vodoravni podlagi, smo nalili 18 litrov vode. Akvarij ima obliko kvadra z dolžino 5 dm, širino 3 dm in višino 4 dm. "
    r"Do katere višine sega voda? Koliko odstotkov volumna akvarija predstavlja volumen nalite vode?",
    r"Voda sega do višine 1,2 dm; to je 30 % volumna.",
    [
        ("5 · 3 · h = 18", "18 ℓ = 18 dm³."),
        ("!h = 1,2 dm", ""),
        ("V = 5 · 3 · 4 = 60 dm<sup>3</sup>", ""),
        ("!" + U("18", "60") + " = 0,3 = 30 %", ""),
    ],
)

p2b3 = naloga(
    "B3", "geometrijski_liki_telesa", 7,
    r"Trikotnik \(\triangle ABC\) ima dolžine stranic 4, 6 in 8. Trikotnik \(\triangle A'B'C'\) je podoben trikotniku \(\triangle ABC\), njegova najkrajša stranica pa ima dolžino 8. V spodnjo preglednico vpišite rešitve."
    + tabela(["Naloga", "Rešitev"], [[r"Obseg \(\triangle ABC\)", ""], [r"Obseg \(\triangle A'B'C'\)", ""], [r"Ploščina \(\triangle ABC\)", ""], [r"Ploščina \(\triangle A'B'C'\)", ""],
                                     [r"Razmerje obsegov \(\dfrac{o_{\triangle A'B'C'}}{o_{\triangle ABC}}\)", ""], [r"Razmerje ploščin \(\dfrac{S_{\triangle A'B'C'}}{S_{\triangle ABC}}\)", ""]]),
    r"18; 36; \(3\sqrt{15} \approx 11{,}619\); \(12\sqrt{15} \approx 46{,}476\); 2; 4",
    [
        ("k = " + U("8", "4") + " = 2", "Razmerje podobnosti; stranice A′B′C′ so 8, 12, 16."),
        ("!o = 4 + 6 + 8 = 18,  o′ = 36", ""),
        ("s = 9,  S = " + K("9 · 5 · 3 · 1") + " = " + K("135"), "Heronov obrazec."),
        ("!S = 3" + K("15") + " ≈ 11,619,  S′ = k<sup>2</sup> S = 12" + K("15") + " ≈ 46,476", "Ploščini sta v razmerju k²."),
        ("!" + U("o′", "o") + " = 2,  " + U("S′", "S") + " = 4", ""),
    ],
)

p2b4 = naloga(
    "B4", "zaporedja_vrste", 8,
    r"Peti člen padajočega geometrijskega zaporedja je osemkratnik drugega člena, produkt drugega in četrtega člena pa je 144. Izračunajte prvi člen \(a_1\) in količnik \(q\).",
    r"\(q = 2\), \(a_1 = -3\)",
    [
        ("a<sub>1</sub>q<sup>4</sup> = 8a<sub>1</sub>q  ⇒  q<sup>3</sup> = 8", "a<sub>n</sub> = a<sub>1</sub>q<sup>n−1</sup>."),
        ("!q = 2", ""),
        ("a<sub>1</sub>q · a<sub>1</sub>q<sup>3</sup> = 16a<sub>1</sub><sup>2</sup> = 144  ⇒  a<sub>1</sub> = ±3", ""),
        ("!a<sub>1</sub> = −3", "Pri q = 2 je zaporedje padajoče le, če je prvi člen negativen: −3, −6, −12, …"),
    ],
)

p2b5 = naloga(
    "B5", "verjetnostni_racun", 6,
    r"Marjetica ima 21 prijateljic in 11 prijateljev (le enemu prijatelju je ime Andrej in le enemu Borut). Na zabavo bo povabila 3 prijateljice in 4 prijatelje. "
    r"Na koliko načinov lahko to stori? Kolikšna je verjetnost, da bosta med povabljenci Andrej in Borut, če bo Marjetica izbirala povabljence naključno?",
    r"438 900 načinov; \(P = \dfrac{6}{55} \approx 0{,}109\)",
    [
        ("!" + BINOM("21", "3") + " · " + BINOM("11", "4") + " = 1330 · 330 = 438 900", "Neodvisno izberemo prijateljice in prijatelje (kombinacije)."),
        ("P = " + U(BINOM("9", "2"), BINOM("11", "4")) + " = " + U("36", "330"), "Andrej in Borut sta izbrana, ostala dva prijatelja izberemo med 9; izbira prijateljic na verjetnost ne vpliva."),
        ("!P = " + U("6", "55") + " ≈ 0,109", ""),
    ],
)


def _kvadrat():
    d = ['<rect x="40" y="20" width="120" height="120" fill="none" stroke="currentColor" stroke-width="1.6"/>',
         '<text x="24" y="152" font-size="13" font-style="italic" fill="currentColor">A</text>',
         '<text x="164" y="152" font-size="13" font-style="italic" fill="currentColor">B</text>',
         '<text x="164" y="16" font-size="13" font-style="italic" fill="currentColor">C</text>',
         '<text x="24" y="16" font-size="13" font-style="italic" fill="currentColor">D</text>']
    return svg(200, 160, "".join(d), "Kvadrat ABCD")


p2b6 = naloga(
    "B6", "vektorji_ravnina_prostor", 7,
    r"Kvadrat \(ABCD\) ima stranico dolžine \(a\). Podana sta vektorja \(\vec{a} = \overrightarrow{AB}\) in \(\vec{b} = \overrightarrow{AC}\). "
    r"Za katero realno število \(m\) sta vektorja \(m\vec{a} + \vec{b}\) in \(\vec{a} - 2\vec{b}\) pravokotna?" + _kvadrat(),
    r"\(m = -3\)",
    [
        ("(ma⃗ + b⃗) · (a⃗ − 2b⃗) = 0", "Vektorja sta pravokotna, ko je skalarni produkt 0."),
        ("m a⃗<sup>2</sup> − 2m a⃗·b⃗ + a⃗·b⃗ − 2b⃗<sup>2</sup> = 0", ""),
        ("a⃗<sup>2</sup> = a<sup>2</sup>,  b⃗<sup>2</sup> = 2a<sup>2</sup>,  a⃗·b⃗ = a · a" + S2 + " · cos 45° = a<sup>2</sup>", "|AC| = a√2, kot med AB in AC je 45°."),
        ("ma<sup>2</sup> − 2ma<sup>2</sup> + a<sup>2</sup> − 4a<sup>2</sup> = −ma<sup>2</sup> − 3a<sup>2</sup> = 0", ""),
        ("!m = −3", ""),
    ],
)

vr2c1 = naloga(
    "C1", "zaporedja_vrste", 10,
    r"Rešite naslednji dve nalogi o zaporedjih in vrstah."
    r"<br>1.1. Naj bo \(q\) realno število. Dano je zaporedje s splošnim členom \(a_n = 3q^n\) in prvim členom \(a_1 = 1\). Izračunajte \(a_{10}\) in limito danega zaporedja \(\lim\limits_{n\to\infty} a_n\). "
    r"Od vključno katerega člena zaporedja naprej se členi \(a_n\) razlikujejo od limite za manj kot \(\varepsilon = 10^{-8}\)? Poiščite najmanjše tako število \(n\). "
    r"Izračunajte vsoto vseh členov zaporedja s sodimi indeksi \(\displaystyle\sum_{k=1}^{\infty} a_{2k}\). (8 točk)"
    r"<br>1.2. Poiščite vsa realna števila \(x\), za katera je geometrijska vrsta \(\displaystyle\sum_{k=1}^{\infty} (3x - 1)^k\) konvergentna. (2 točki)",
    r"1.1. \(a_{10} = \dfrac{1}{19683} \approx 5{,}08 \cdot 10^{-5}\), limita 0, \(n = 18\), \(\displaystyle\sum a_{2k} = \dfrac{3}{8}\) &nbsp; 1.2. \(x \in \left(0, \dfrac{2}{3}\right)\)",
    [
        "## 1.1",
        ("3q = 1  ⇒  q = " + U("1", "3") + ",  a<sub>n</sub> = 3<sup>1−n</sup>", ""),
        ("!a<sub>10</sub> = 3<sup>−9</sup> = " + U("1", "19683") + " ≈ 5,08 · 10<sup>−5</sup>", ""),
        ("!" + LIM("n→∞") + " a<sub>n</sub> = 0", "|q| < 1."),
        ("3<sup>1−n</sup> < 10<sup>−8</sup>  ⇒  n − 1 > 8 · " + U("log 10", "log 3") + " ≈ 16,77", ""),
        ("!n = 18", "Od 18. člena naprej."),
        ("a<sub>2</sub> + a<sub>4</sub> + … = " + U("1", "3") + " + " + U("1", "27") + " + …", "Geometrijska vrsta s prvim členom 1/3 in količnikom 1/9."),
        ("!" + U("1/3", "1 − 1/9") + " = " + U("3", "8"), ""),
        "## 1.2",
        ("|3x − 1| < 1  ⇒  −1 < 3x − 1 < 1", "Geometrijska vrsta konvergira, ko je |količnik| < 1."),
        ("!0 < x < " + U("2", "3"), ""),
    ],
)

vr2c2 = naloga(
    "C2", "verjetnostni_racun", 10,
    r"Verjetnost dogodka, da lokostrelec Janez zadene tarčo, je 0,6."
    r"<br>2.1. Janez desetkrat ustreli v tarčo. Izračunajte verjetnost dogodka \(A_1\), da zadene tarčo natanko osemkrat, in verjetnost dogodka \(A_2\), da zadene tarčo več kot sedemkrat. (4 točke)"
    r"<br>2.2. Janez 5 dni zapored vsak dan po desetkrat ustreli v tarčo. Izračunajte verjetnost dogodka \(B\), da niti en dan ne zadene tarče več kot sedemkrat. (3 točke)"
    r"<br>2.3. Janez desetkrat ustreli v tarčo. Izračunajte verjetnost dogodka \(C\), da je tarčo zadel več kot sedemkrat, če vemo, da jo je zadel v vseh prvih petih poskusih. (3 točke)",
    r"2.1. \(P(A_1) \approx 0{,}1209\), \(P(A_2) \approx 0{,}1673\) &nbsp; 2.2. \(P(B) \approx 0{,}4004\) &nbsp; 2.3. \(P(C) \approx 0{,}6826\)",
    [
        "## 2.1",
        ("!P(A<sub>1</sub>) = " + BINOM("10", "8") + " 0,6<sup>8</sup> · 0,4<sup>2</sup> ≈ 0,1209", "Bernoullijevo zaporedje poskusov."),
        ("P(A<sub>2</sub>) = P(8) + P(9) + P(10)", ""),
        ("!P(A<sub>2</sub>) ≈ 0,1209 + 0,0403 + 0,0060 ≈ 0,1673", ""),
        "## 2.2",
        ("!P(B) = (1 − 0,1673)<sup>5</sup> ≈ 0,4004", "Dnevi so neodvisni; vsak dan mora veljati nasprotni dogodek A₂."),
        "## 2.3",
        (None, "Prvih 5 zadetkov že ima, več kot 7 zadetkov pomeni vsaj 3 zadetke v zadnjih petih strelih."),
        ("P(C) = " + BINOM("5", "3") + " 0,6<sup>3</sup> 0,4<sup>2</sup> + " + BINOM("5", "4") + " 0,6<sup>4</sup> 0,4 + 0,6<sup>5</sup>", ""),
        ("!P(C) = 0,3456 + 0,2592 + 0,07776 ≈ 0,6826", ""),
    ],
)

# =================================================================== POLE
POLE = [
    ("osnovna", 1, [p1a1, p1a2, p1a3, p1a4, p1a5, p1a6, p1a7, p1a8, p1b1, p1b2, p1b3, p1b4, p1b5, p1b6]),
    ("osnovna", 2, [p2a1, p2a2, p2a3, p2a4, p2a5, p2a6, p2a7, p2a8, p2b1, p2b2, p2b3, p2b4, p2b5, p2b6]),
    ("visja", 1, [p1b1, p1b2, p1b3, p1b4, p1b5, p1b6, vr1c1, vr1c2]),
    ("visja", 2, [p2b1, p2b2, p2b3, p2b4, p2b5, p2b6, vr2c1, vr2c2]),
]
