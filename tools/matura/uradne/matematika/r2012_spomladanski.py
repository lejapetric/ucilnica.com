# Spomladanski rok 2012, prave pole RIC: M121-401-1-1 (osnovna), M121-402-1-1 in M121-402-1-2 (višja)
# Stara oblika mature: obe ravni imata enako izpitno polo 1 (12 nalog, 80 točk), višja raven še polo 2 (4 naloge, 40 točk).
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M121-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, naloga, tabela, mreza, krivulja, tocka, svg, MODRA, RDECA
from slike import crta, krivulja_omejena, puscica

LETO, ROK = 2012, "spomladanski"
RIC = {
}
FUN = "/views/matematika/snov/funkcije/"
ZELENA = "#2a9d4b"


# =================================================================== IZPITNA POLA 1 (obe ravni)
def _p1n1(X, Y):
    return (krivulja(X, Y, lambda x: 1.5 * x + 3, -3.3, 4.6) + krivulja(X, Y, lambda x: 1.5 * x - 6, 1.3, 7.3)
            + tocka(X, Y, 4, 9, "A", -14, -4) + tocka(X, Y, 0, 3, "3", -14, 4) + tocka(X, Y, 4, 0, "4", 5, 14)
            + f'<text x="{X(-3.2):.1f}" y="{Y(-3):.1f}" font-size="12" fill="currentColor">p₁</text>'
            + f'<text x="{X(5):.1f}" y="{Y(-3.5):.1f}" font-size="12" fill="currentColor">p₂</text>')


p1n1 = naloga(
    "1", "funkcije", 8,
    r"V koordinatnem sistemu sta narisani vzporedni premici \(p_1\) in \(p_2\). Premica \(p_1\) poteka skozi točko \(A(4, 9)\). V spodnji preglednici vpišite parametre in enačbi obeh premic."
    + mreza((-4, 8), (-7, 10), _p1n1, sirina=260)
    + tabela(["", r"Premica \(p_1\)", r"Premica \(p_2\)"], [[r"\(k\)", "", ""], [r"\(n\)", "", ""], ["Enačba premice", "", ""]]),
    r"\(k_1 = \dfrac{3}{2}\), \(n_1 = 3\), \(y = \dfrac{3}{2}x + 3\); \(k_2 = \dfrac{3}{2}\), \(n_2 = -6\), \(y = \dfrac{3}{2}x - 6\)",
    [
        ("k<sub>1</sub> = " + U("9 − 3", "4 − 0") + " = " + U("3", "2"), "Premica p₁ poteka skozi (0, 3) in A(4, 9)."),
        ("!k<sub>1</sub> = " + U("3", "2") + ",  n<sub>1</sub> = 3,  y = " + U("3", "2") + "x + 3", ""),
        ("k<sub>2</sub> = k<sub>1</sub> = " + U("3", "2"), "Vzporedni premici imata enaka smerna koeficienta."),
        ("0 = " + U("3", "2") + " · 4 + n<sub>2</sub>  ⇒  n<sub>2</sub> = −6", "Premica p₂ poteka skozi (4, 0)."),
        ("!k<sub>2</sub> = " + U("3", "2") + ",  n<sub>2</sub> = −6,  y = " + U("3", "2") + "x − 6", ""),
    ],
    snov=FUN + "linearna_razlaga.html",
)

p1n2 = naloga(
    "2", "algebrski_izrazi_enacbe_neenacbe", 8,
    r"Okrajšajte ulomka:"
    r"<br>2.1. \(\dfrac{x^2 - 2x - 3}{x^2 - 1}\), \(x \ne -1\), \(x \ne 1\) (3)"
    r"<br>2.2. \(\dfrac{x^5 - 4x^3}{x^6 + 2x^5}\), \(x \ne 0\), \(x \ne -2\) (5)",
    r"2.1. \(\dfrac{x - 3}{x - 1}\) &nbsp; 2.2. \(\dfrac{x - 2}{x^2}\)",
    [
        "## 2.1",
        (U("(x − 3)(x + 1)", "(x − 1)(x + 1)"), "Vietovo pravilo in razlika kvadratov."),
        ("!= " + U("x − 3", "x − 1"), ""),
        "## 2.2",
        (U("x<sup>3</sup>(x<sup>2</sup> − 4)", "x<sup>5</sup>(x + 2)") + " = " + U("x<sup>3</sup>(x − 2)(x + 2)", "x<sup>5</sup>(x + 2)"), "Izpostavimo skupni faktor."),
        ("!= " + U("x − 2", "x<sup>2</sup>"), ""),
    ],
)

p1n3 = naloga(
    "3", "algebrski_izrazi_enacbe_neenacbe", 6,
    r"Tone je kupil tri žepne svetilke in dva cepina ter plačal 100 €. Tina je po isti ceni kupila štiri žepne svetilke in en cepin ter plačala 80 €. Koliko stane žepna svetilka in koliko cepin? Odgovor zapišite.",
    r"Žepna svetilka stane 12 €, cepin 32 €.",
    [
        ("3s + 2c = 100,  4s + c = 80", "s je cena svetilke, c cena cepina."),
        ("c = 80 − 4s  ⇒  3s + 160 − 8s = 100  ⇒  s = 12", ""),
        ("c = 80 − 48 = 32", ""),
        ("!Žepna svetilka stane 12 €, cepin pa 32 €.", ""),
    ],
)

_f4 = lambda x: x if x <= 1 else 1


def _g4(g, barva=RDECA):
    def r(X, Y):
        return (krivulja(X, Y, _f4, -2.5, 3.5, "currentColor") + krivulja_omejena(X, Y, g, -2.5, 3.5, -2.5, 2.5, barva))
    return r


p1n4 = naloga(
    "4", "funkcije", 5,
    r"V spodnjih koordinatnih sistemih je narisan graf funkcije \(f\). Narišite še grafe funkcij \(g_1(x) = -f(x)\), \(g_2(x) = f(x) + 1\), \(g_3(x) = f(x - 2)\), \(g_4(x) = 2f(x)\) in \(g_5(x) = f(-x)\)."
    + mreza((-2.5, 3.5), (-2.5, 2.5), lambda X, Y: krivulja(X, Y, _f4, -2.5, 3.5), sirina=220),
    r"glej slike",
    [
        (None, "Graf funkcije f je premica y = x za x ≤ 1 in vodoravni poltrak y = 1 za x > 1. Graf f je narisan črno, iskani graf rdeče."),
        ("!g<sub>1</sub>(x) = −f(x)", "Zrcaljenje čez os x."),
        ("@slika", mreza((-2.5, 3.5), (-2.5, 2.5), _g4(lambda x: -_f4(x)), sirina=200)),
        ("!g<sub>2</sub>(x) = f(x) + 1", "Premik za 1 navzgor."),
        ("@slika", mreza((-2.5, 3.5), (-2.5, 2.5), _g4(lambda x: _f4(x) + 1), sirina=200)),
        ("!g<sub>3</sub>(x) = f(x − 2)", "Premik za 2 v desno."),
        ("@slika", mreza((-2.5, 3.5), (-2.5, 2.5), _g4(lambda x: _f4(x - 2)), sirina=200)),
        ("!g<sub>4</sub>(x) = 2f(x)", "Razteg v smeri osi y s faktorjem 2."),
        ("@slika", mreza((-2.5, 3.5), (-2.5, 2.5), _g4(lambda x: 2 * _f4(x)), sirina=200)),
        ("!g<sub>5</sub>(x) = f(−x)", "Zrcaljenje čez os y."),
        ("@slika", mreza((-2.5, 3.5), (-2.5, 2.5), _g4(lambda x: _f4(-x)), sirina=200)),
    ],
)

p1n5 = naloga(
    "5", ["stevilske_mnozice", "verjetnostni_racun"], 7,
    r"V preglednico zapišite vse naravne delitelje števila 36 in prvih šest večkratnikov števila 6."
    + tabela(["", ""], [["Delitelji:", ""], ["Večkratniki:", ""]])
    + r"Naključno izberemo eno od naravnih števil od 1 do 36 (vključno z 1 in 36). Izračunajte verjetnost dogodkov \(A\), \(B\) in \(C\)."
    r"<br>Dogodek \(A\): Izberemo število 7."
    r"<br>Dogodek \(B\): Izberemo število, ki je hkrati delitelj števila 36 in večkratnik števila 6."
    r"<br>Dogodek \(C\): Izberemo število, ki je delitelj števila 36 ali večkratnik števila 6.",
    r"delitelji: 1, 2, 3, 4, 6, 9, 12, 18, 36; večkratniki: 6, 12, 18, 24, 30, 36; \(P(A) = \dfrac{1}{36}\), \(P(B) = \dfrac{1}{9}\), \(P(C) = \dfrac{11}{36}\)",
    [
        ("!delitelji: 1, 2, 3, 4, 6, 9, 12, 18, 36", ""),
        ("!večkratniki: 6, 12, 18, 24, 30, 36", ""),
        ("!P(A) = " + U("1", "36"), ""),
        ("!P(B) = " + U("4", "36") + " = " + U("1", "9"), "V obeh seznamih so 6, 12, 18 in 36."),
        ("!P(C) = " + U("9 + 6 − 4", "36") + " = " + U("11", "36"), "Unija: 9 deliteljev in 6 večkratnikov, 4 števila sta šteta dvakrat."),
    ],
)

_slika6 = svg(180, 180, '<path d="M20,160 L20,20 L160,20 A140,140 0 0 0 20,160 Z" fill="currentColor" fill-opacity="0.18" stroke="none"/>'
              '<rect x="20" y="20" width="140" height="140" fill="none" stroke="currentColor" stroke-width="1.6"/>'
              '<path d="M160,20 A140,140 0 0 0 20,160" fill="none" stroke="currentColor" stroke-width="1.6"/>'
              '<text x="8" y="174" font-size="12" fill="currentColor">A</text><text x="164" y="174" font-size="12" fill="currentColor">B</text>'
              '<text x="164" y="16" font-size="12" fill="currentColor">C</text><text x="8" y="16" font-size="12" fill="currentColor">D</text>', "Kvadrat s krožnim lokom")

p1n6 = naloga(
    "6", "geometrijski_liki_telesa", 6,
    r"V kvadratu \(ABCD\) s stranico dolžine 4 narišemo krožni lok s središčem v oglišču \(B\). Glejte sliko." + _slika6
    + r"Natančno izračunajte obseg in ploščino osenčenega lika, označenega na sliki.",
    r"\(o = 8 + 2\pi\), \(S = 16 - 4\pi\)",
    [
        ("l = " + U("2π · 4", "4") + " = 2π", "Lok je četrtina krožnice s polmerom 4."),
        ("!o = 4 + 4 + 2π = 8 + 2π", "Lik omejujeta stranici AD in DC ter lok."),
        ("!S = 4<sup>2</sup> − " + U("π · 4<sup>2</sup>", "4") + " = 16 − 4π", "Od kvadrata odštejemo četrtino kroga."),
    ],
)

p1n7 = naloga(
    "7", "funkcije", 6,
    r"Izračunajte osnovo \(a\) logaritemske funkcije \(f(x) = \log_a x\), katere graf poteka skozi točko \(A\left(\dfrac{1}{8}, -\dfrac{3}{2}\right)\).",
    r"\(a = 4\)",
    [
        ("log<sub>a</sub> " + U("1", "8") + " = −" + U("3", "2") + "  ⇒  a<sup>−3/2</sup> = " + U("1", "8"), ""),
        ("a<sup>3/2</sup> = 8  ⇒  a = 8<sup>2/3</sup>", ""),
        ("!a = 4", ""),
    ],
    snov=FUN + "logaritemska_razlaga.html",
)


def _p1n8(X, Y):
    return (crta(X, Y, 0, 2, 1, 2, "currentColor", crtkano=True, debelina=1) + crta(X, Y, 1, 0, 1, 2, "currentColor", crtkano=True, debelina=1)
            + crta(X, Y, 0, -2, 3, -2, "currentColor", crtkano=True, debelina=1) + crta(X, Y, 3, 0, 3, -2, "currentColor", crtkano=True, debelina=1)
            + puscica(X, Y, 0, 0, 1, 2, "a", 0.25, 1.6) + puscica(X, Y, 0, 0, 3, -2, "b", 2, -1.1))


def _p1n8r(X, Y):
    return _p1n8(X, Y) + puscica(X, Y, 0, 0, 1, -6, "c", 1.2, -4.5, barva=RDECA)


p1n8 = naloga(
    "8", "vektorji_ravnina_prostor", 7,
    r"V koordinatnem sistemu sta narisana vektorja \(\vec{a}\) in \(\vec{b}\). Zapišite ta dva vektorja s komponentama (koordinatama). Izračunajte vektor \(\vec{c} = -2\vec{a} + \vec{b}\) in ga narišite v koordinatni sistem. Izračunajte še vektor \((\vec{a} \cdot \vec{b})\vec{a}\)."
    + mreza((-1, 4), (-3, 3), _p1n8, sirina=200),
    r"\(\vec{a} = (1, 2)\), \(\vec{b} = (3, -2)\), \(\vec{c} = (1, -6)\), \((\vec{a} \cdot \vec{b})\vec{a} = (-1, -2)\)",
    [
        ("!a = (1, 2),  b = (3, −2)", ""),
        ("!c = −2(1, 2) + (3, −2) = (1, −6)", ""),
        ("@slika", mreza((-2, 4), (-7, 3), _p1n8r, sirina=200)),
        ("a · b = 1 · 3 + 2 · (−2) = −1", ""),
        ("!(a · b) a = (−1, −2)", ""),
    ],
)

p1n9 = naloga(
    "9", "geometrijski_liki_telesa", 7,
    r"Dan je trikotnik \(ABC\) s podatki \(\alpha = 30^\circ\), \(\beta = 50^\circ\) in \(a = 7\ \mathrm{cm}\). Na milimeter natančno izračunajte dolžino stranice \(b\). Nato izračunajte še ploščino trikotnika na \(\mathrm{cm^2}\) natančno.",
    r"\(b \approx 10{,}7\ \mathrm{cm}\), \(S \approx 37\ \mathrm{cm^2}\)",
    [
        ("b = " + U("a sin β", "sin α") + " = " + U("7 · sin 50°", "0,5"), "Sinusni izrek."),
        ("!b ≈ 10,7 cm = 107 mm", ""),
        ("γ = 180° − 30° − 50° = 100°", ""),
        ("S = " + U("1", "2") + " a b sin γ ≈ " + U("1", "2") + " · 7 · 10,72 · sin 100°", ""),
        ("!S ≈ 37 cm<sup>2</sup>", ""),
    ],
)

p1n10 = naloga(
    "10", "funkcije", 7,
    r"Pokažite, da je število \(-4\) ena od ničel polinoma \(p(x) = x^3 + 6x^2 + 10x + 8\). Poiščite preostali dve ničli polinoma \(p\). Zapišite presečišče \(N\) grafa polinoma \(p\) z ordinatno osjo. Točka \(T\) leži na grafu polinoma \(p\) in ima absciso \(-1\). Zapišite točko \(T\).",
    r"\(x_{2,3} = -1 \pm \mathrm{i}\), \(N(0, 8)\), \(T(-1, 3)\)",
    [
        ("p(−4) = −64 + 96 − 40 + 8 = 0", ""),
        ("p(x) = (x + 4)(x<sup>2</sup> + 2x + 2)", "Hornerjev algoritem."),
        ("!x<sub>2,3</sub> = " + U("−2 ± " + K("4 − 8"), "2") + " = −1 ± i", ""),
        ("!N(0, 8)", "Začetna vrednost p(0) = 8."),
        ("!T(−1, 3)", "p(−1) = −1 + 6 − 10 + 8 = 3."),
    ],
    snov=FUN + "polinomska_razlaga.html",
)

p1n11 = naloga(
    "11", "zaporedja_vrste", 7,
    r"Števila \(\sqrt{2x + 2}\), \(3 - 4x\) in \(6 - 6x\) sestavljajo končno aritmetično zaporedje. Izračunajte \(x\) in zapišite zaporedje.",
    r"\(x = -\dfrac{1}{2}\); zaporedje 1, 5, 9",
    [
        ("2(3 − 4x) = " + K("2x + 2") + " + 6 − 6x", "Srednji člen je aritmetična sredina sosednjih."),
        (K("2x + 2") + " = −2x", ""),
        ("2x + 2 = 4x<sup>2</sup>  ⇒  2x<sup>2</sup> − x − 1 = 0", "Kvadriramo; pogoj je −2x ≥ 0."),
        ("x<sub>1</sub> = 1,  x<sub>2</sub> = −" + U("1", "2"), ""),
        ("!x = −" + U("1", "2"), "x = 1 ne ustreza pogoju −2x ≥ 0."),
        ("!1, 5, 9", ""),
    ],
)


def _p1n12(X, Y):
    f = lambda x: (x * x + 9) / x
    return (krivulja_omejena(X, Y, f, -12, -0.05, -14, 14) + krivulja_omejena(X, Y, f, 0.05, 12, -14, 14)
            + crta(X, Y, -12, -12, 12, 12, "currentColor", crtkano=True, debelina=1) + tocka(X, Y, -3, -6, "A", -14, -6))


p1n12 = naloga(
    "12", "diferencialni_racun", 6,
    r"Na sliki je graf funkcije \(f(x) = \dfrac{x^2 + 9}{x}\)."
    + mreza((-12, 12), (-14, 14), _p1n12, sirina=240, korak=3, oznake=False)
    + r"Izračunajte odvod funkcije. V točki \(A\) doseže funkcija svoj lokalni maksimum. Zapišite razdaljo \(d_1\) točke \(A\) od premice \(x = 4\) in razdaljo \(d_2\) točke \(A\) od premice \(y = -1\).",
    r"\(f'(x) = \dfrac{x^2 - 9}{x^2}\), \(A(-3, -6)\), \(d_1 = 7\), \(d_2 = 5\)",
    [
        ("!f′(x) = " + U("2x · x − (x<sup>2</sup> + 9)", "x<sup>2</sup>") + " = " + U("x<sup>2</sup> − 9", "x<sup>2</sup>"), ""),
        ("f′(x) = 0  ⇒  x = ±3", "Lokalni maksimum je pri x = −3 (veja za x < 0)."),
        ("A(−3, −6)", "f(−3) = 18/(−3) = −6."),
        ("!d<sub>1</sub> = |−3 − 4| = 7", ""),
        ("!d<sub>2</sub> = |−6 − (−1)| = 5", ""),
    ],
)

POLA1 = [p1n1, p1n2, p1n3, p1n4, p1n5, p1n6, p1n7, p1n8, p1n9, p1n10, p1n11, p1n12]


# =================================================================== IZPITNA POLA 2 (višja raven)
def _vr1a(X, Y):
    return (krivulja_omejena(X, Y, lambda x: x ** 3, -3, 3, -4, 4) + krivulja_omejena(X, Y, lambda x: 1 / x, -4, -0.05, -4, 4, RDECA)
            + krivulja_omejena(X, Y, lambda x: 1 / x, 0.05, 4, -4, 4, RDECA) + tocka(X, Y, 1, 1, "", 0, 0) + tocka(X, Y, -1, -1, "", 0, 0)
            + f'<text x="{X(-3.6):.1f}" y="{Y(3.4):.1f}" font-size="11" fill="{MODRA}">y = x³</text>'
            + f'<text x="{X(2):.1f}" y="{Y(0.9):.1f}" font-size="11" fill="{RDECA}">y = x⁻¹</text>')


def _vr1b(X, Y):
    b = math.e
    pts = [(0, 0)] + [(i / 30, (i / 30) ** 3) for i in range(1, 31)] + [(1 + (b - 1) * i / 40, 1 / (1 + (b - 1) * i / 40)) for i in range(1, 41)] + [(b, 0)]
    pot = "M " + " L ".join(f"{X(x):.1f} {Y(y):.1f}" for x, y in pts) + " Z"
    return (f'<path d="{pot}" fill="{MODRA}" fill-opacity="0.2" stroke="none"/>' + krivulja_omejena(X, Y, lambda x: x ** 3, -0.5, 1.6, -0.5, 2.5)
            + krivulja(X, Y, lambda x: 1 / x, 0.4, 3.5, RDECA) + crta(X, Y, b, -0.5, b, 2.5, "currentColor", crtkano=True, debelina=1)
            + f'<text x="{X(b) + 3:.1f}" y="{Y(0) + 13:.1f}" font-size="11" fill="currentColor">b = e</text>')


def _vr1c(X, Y, risi_g=False):
    a = 2
    t = (krivulja_omejena(X, Y, lambda x: (x + a) ** 3 - 1, -5, 3, -5, 5) + crta(X, Y, -a, -5, -a, 5, "currentColor", crtkano=True, debelina=1)
         + crta(X, Y, -5, -1, 0, -1, "currentColor", crtkano=True, debelina=1)
         + f'<text x="{X(-a):.1f}" y="{Y(0) + 13:.1f}" font-size="10" text-anchor="end" fill="currentColor">−a </text>'
         + f'<text x="{X(a):.1f}" y="{Y(0) + 13:.1f}" font-size="10" text-anchor="middle" fill="currentColor">a</text>'
         + f'<text x="{X(-4.8):.1f}" y="{Y(4.3):.1f}" font-size="11" fill="{MODRA}">y = f₁(x)</text>')
    if risi_g:
        t += (krivulja_omejena(X, Y, lambda x: -1 / (x - a), -5, a - 0.02, -5, 5, RDECA) + krivulja_omejena(X, Y, lambda x: -1 / (x - a), a + 0.02, 5, -5, 5, RDECA)
              + crta(X, Y, a, -5, a, 5, RDECA, crtkano=True, debelina=1) + f'<text x="{X(2.6):.1f}" y="{Y(-3.2):.1f}" font-size="11" fill="{RDECA}">y = g₁(x)</text>')
    return t


vr2n1 = naloga(
    "1", ["funkcije", "diferencialni_racun", "integralski_racun"], 14,
    r"Naloga 1 je obvezna. Dani sta funkciji \(f(x) = x^3\) in \(g(x) = x^{-1}\)."
    r"<br>1.1. V koordinatni sistem narišite grafa funkcij \(f\) in \(g\). (2 točki)"
    r"<br>1.2. Grafa funkcij \(f\) in \(g\) se sekata dvakrat, obakrat pod istim kotom. Izračunajte odvoda funkcij in kot med grafoma v enem od presečišč. (4 točke)"
    r"<br>1.3. Natančno izračunajte število \(b\), \(b > 1\), za katero je ploščina lika, omejenega z grafoma funkcij \(f\) in \(g\), abscisno osjo in premico z enačbo \(x = b\), enaka \(\dfrac{5}{4}\). (4 točke)"
    r"<br>1.4. Naj bo število \(a > 0\). V koordinatnem sistemu je narisan graf funkcije \(f_1\), ki je vzporedno premaknjen graf funkcije \(f\). Zapišite funkcijski predpis za funkcijo \(f_1\). V ta koordinatni sistem narišite še graf funkcije \(g_1(x) = -(x - a)^{-1}\). (4 točke)"
    + mreza((-5, 4), (-5, 5), _vr1c, sirina=240, oznake=False),
    r"1.2. \(f'(x) = 3x^2\), \(g'(x) = -x^{-2}\), \(\varphi = \arctan 2 \approx 63{,}43^\circ\) &nbsp; 1.3. \(b = \mathrm{e}\) &nbsp; 1.4. \(f_1(x) = (x + a)^3 - 1\)",
    [
        "## 1.1",
        ("@slika", mreza((-4, 4), (-4, 4), _vr1a, sirina=260)),
        "## 1.2",
        ("x<sup>3</sup> = " + U("1", "x") + "  ⇒  x<sup>4</sup> = 1  ⇒  x = ±1", "Presečišči sta (1, 1) in (−1, −1)."),
        ("!f′(x) = 3x<sup>2</sup>,  g′(x) = −x<sup>−2</sup>", ""),
        ("k<sub>1</sub> = f′(1) = 3,  k<sub>2</sub> = g′(1) = −1", ""),
        ("tan φ = |" + U("k<sub>2</sub> − k<sub>1</sub>", "1 + k<sub>1</sub>k<sub>2</sub>") + "| = |" + U("−4", "−2") + "| = 2", ""),
        ("!φ = arctan 2 ≈ 63,43°", ""),
        "## 1.3",
        ("@slika", mreza((-0.5, 3.5), (-0.5, 2.5), _vr1b, sirina=240)),
        ("S = " + INT("1", "0") + "x<sup>3</sup> dx + " + INT("b", "1") + U("1", "x") + " dx = " + U("1", "4") + " + ln b", "Do x = 1 lik od zgoraj omejuje graf f, nato graf g."),
        (U("1", "4") + " + ln b = " + U("5", "4") + "  ⇒  ln b = 1", ""),
        ("!b = e", ""),
        "## 1.4",
        ("!f<sub>1</sub>(x) = (x + a)<sup>3</sup> − 1", "Prevoj grafa je premaknjen iz (0, 0) v (−a, −1)."),
        (None, "Graf g₁ dobimo iz grafa g z zrcaljenjem čez os x in premikom za a v desno: navpična asimptota x = a, vodoravna y = 0."),
        ("@slika", mreza((-5, 5), (-5, 5), lambda X, Y: _vr1c(X, Y, True), sirina=260, oznake=False)),
    ],
)

vr2n2 = naloga(
    "2", "stoznice", 14,
    r"Naloga 2 je obvezna. Rešite te naloge:"
    r"<br>2.1. Premica se v točki \(A(-3, -1)\) dotika krožnice \(x^2 + y^2 = 10\). Napišite enačbo te premice. (3 točke)"
    r"<br>2.2. Kakšna je medsebojna lega premice \(y = -3x - 10\) in krožnice \(x^2 + y^2 - 8x + 4y - 20 = 0\)? Odgovor utemeljite. (3 točke)"
    r"<br>2.3. Izračunajte realno število \(a\) tako, da bo os \(x\) tangenta krožnice \(x^2 + y^2 + 2ax + 4y - a + 2 = 0\). (4 točke)"
    r"<br>2.4. Izračunajte realno število \(b\) tako, da bo središče krožnice \(x^2 + y^2 + 2bx + 4y - b + 2 = 0\) ležalo na premici \(y = -3x - 10\). (4 točke)",
    r"2.1. \(y = -3x - 10\) &nbsp; 2.2. premica je tangenta &nbsp; 2.3. \(a = 1\) ali \(a = -2\) &nbsp; 2.4. \(b = \dfrac{8}{3}\)",
    [
        "## 2.1",
        ("k<sub>OA</sub> = " + U("1", "3") + "  ⇒  k = −3", "Tangenta je pravokotna na polmer OA."),
        ("!y = −3x − 10", "Premica skozi A(−3, −1)."),
        "## 2.2",
        ("(x − 4)<sup>2</sup> + (y + 2)<sup>2</sup> = 40:  S(4, −2),  r = 2" + K("10"), ""),
        ("d(S, p) = " + U("|3 · 4 + (−2) + 10|", K("10")) + " = " + U("20", K("10")) + " = 2" + K("10"), "Premica 3x + y + 10 = 0."),
        ("!Premica je tangenta krožnice.", "Razdalja središča od premice je enaka polmeru."),
        "## 2.3",
        ("(x + a)<sup>2</sup> + (y + 2)<sup>2</sup> = a<sup>2</sup> + a + 2", "S(−a, −2)."),
        ("r = 2:  a<sup>2</sup> + a + 2 = 4  ⇒  a<sup>2</sup> + a − 2 = 0", "Os x je tangenta, ko je polmer enak oddaljenosti središča od osi x."),
        ("!a = 1  ali  a = −2", ""),
        "## 2.4",
        ("S(−b, −2)", ""),
        ("−2 = −3(−b) − 10  ⇒  3b = 8", ""),
        ("!b = " + U("8", "3"), ""),
    ],
)

vr2n3 = naloga(
    "3", "zaporedja_vrste", 12,
    r"Naloga 3 je izbirna (izberete nalogo 3 ali 4). Dano je geometrijsko zaporedje \(1, \dfrac{1}{4}, \dfrac{1}{16}, \dfrac{1}{64}, \ldots\) Splošni člen označimo z \(a_n\)."
    r"<br>3.1. Izračunajte vsoto geometrijske vrste \(1 + \dfrac{1}{4} + \dfrac{1}{16} + \dfrac{1}{64} + \ldots\) (3 točke)"
    r"<br>3.2. Zapišite splošni člen \(a_n\) danega zaporedja. Kateri člen tega zaporedja je enak \(2^{-2012}\)? (3 točke)"
    r"<br>3.3. Ugotovite, kateri členi zaporedja \(b_n = a_n^{-1}\) so večji od \(10^{20}\) in manjši od \(10^{30}\). (3 točke)"
    r"<br>3.4. Zapišite splošni člen aritmetičnega zaporedja \(c_n = \log_2\left(a_n^{-1}\right)\). Seštejte prvih trideset členov tega zaporedja. (3 točke)",
    r"3.1. \(\dfrac{4}{3}\) &nbsp; 3.2. \(a_n = 4^{1 - n}\), \(a_{1007}\) &nbsp; 3.3. \(b_{35}, b_{36}, \ldots, b_{50}\) &nbsp; 3.4. \(c_n = 2n - 2\), \(s_{30} = 870\)",
    [
        "## 3.1",
        ("q = " + U("1", "4"), ""),
        ("!s = " + U("1", "1 − 1/4") + " = " + U("4", "3"), ""),
        "## 3.2",
        ("!a<sub>n</sub> = 4<sup>1 − n</sup> = 2<sup>2 − 2n</sup>", ""),
        ("2 − 2n = −2012  ⇒  n = 1007", ""),
        ("!a<sub>1007</sub> = 2<sup>−2012</sup>", ""),
        "## 3.3",
        ("b<sub>n</sub> = 4<sup>n − 1</sup>:  10<sup>20</sup> < 4<sup>n − 1</sup> < 10<sup>30</sup>", ""),
        (U("20", "log 4") + " < n − 1 < " + U("30", "log 4") + "  ⇒  34,2 < n < 50,8", ""),
        ("!b<sub>35</sub>, b<sub>36</sub>, …, b<sub>50</sub>", ""),
        "## 3.4",
        ("!c<sub>n</sub> = log<sub>2</sub> 4<sup>n − 1</sup> = 2n − 2", ""),
        ("s<sub>30</sub> = " + U("30", "2") + "(c<sub>1</sub> + c<sub>30</sub>) = 15 · (0 + 58)", ""),
        ("!s<sub>30</sub> = 870", ""),
    ],
)


def _vr4(X, Y):
    return (krivulja(X, Y, lambda x: 2 * x + 5, -4.5, 0.5, RDECA) + tocka(X, Y, -4, 2, "z₁", -6, -7) + tocka(X, Y, 0, 0, "", 0, 0)
            + tocka(X, Y, -2, 1, "S", 6, 12) + crta(X, Y, 0, 0, -4, 2, "currentColor", crtkano=True, debelina=1))


vr2n4 = naloga(
    "4", "stevilske_mnozice", 12,
    r"Naloga 4 je izbirna (izberete nalogo 3 ali 4). Dano je kompleksno število \(z_1 = -4 + 2\mathrm{i}\)."
    r"<br>4.1. Poiščite kompleksno število \(w\), za katero je \(2w + \overline{w} = 20z_1^{-1} + 1\). (4 točke)"
    r"<br>4.2. Za katera realna števila \(a\) je \(|a + 4\mathrm{i}| = |z_1|\)? (2 točki)"
    r"<br>4.3. Za katera realna števila \(b\) je \((b + z_1)^2\) (čisto) imaginarno število? (3 točke)"
    r"<br>4.4. Narišite v kompleksni ravnini množico vseh kompleksnih števil (točk) \(z = x + y\mathrm{i}\), ki so enako oddaljena od števila (točke) \(z_1\) in izhodišča kompleksne ravnine. Med komponentama \(x\) in \(y\) velja zveza \(y = kx + n\). Izračunajte \(k\) in \(n\). (3 točke)",
    r"4.1. \(w = -1 - 2\mathrm{i}\) &nbsp; 4.2. \(a = \pm 2\) &nbsp; 4.3. \(b = 2\) ali \(b = 6\) &nbsp; 4.4. \(k = 2\), \(n = 5\)",
    [
        "## 4.1",
        ("20z<sub>1</sub><sup>−1</sup> = " + U("20(−4 − 2i)", "16 + 4") + " = −4 − 2i", ""),
        ("w = p + qi:  2w + " + "w̄" + " = 3p + qi = −3 − 2i", ""),
        ("!w = −1 − 2i", ""),
        "## 4.2",
        ("a<sup>2</sup> + 16 = 16 + 4", "|z₁|² = 20."),
        ("!a = −2  ali  a = 2", ""),
        "## 4.3",
        ("(b − 4 + 2i)<sup>2</sup> = (b − 4)<sup>2</sup> − 4 + 4(b − 4)i", ""),
        ("(b − 4)<sup>2</sup> = 4", "Realna komponenta mora biti 0 (imaginarna je tedaj ±8 ≠ 0)."),
        ("!b = 2  ali  b = 6", ""),
        "## 4.4",
        ("|z − z<sub>1</sub>| = |z|", "Množica je simetrala daljice med 0 in z₁."),
        ("(x + 4)<sup>2</sup> + (y − 2)<sup>2</sup> = x<sup>2</sup> + y<sup>2</sup>  ⇒  8x − 4y + 20 = 0", ""),
        ("!y = 2x + 5:  k = 2,  n = 5", ""),
        ("@slika", mreza((-5, 2), (-1, 4), _vr4, sirina=240)),
    ],
)

POLE = [
    ("osnovna", 1, POLA1),
    ("visja", 1, POLA1),
    ("visja", 2, [vr2n1, vr2n2, vr2n3, vr2n4]),
]
