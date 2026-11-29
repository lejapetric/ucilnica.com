# Spomladanski rok 2011, prave pole RIC: M111-401-1-1 (osnovna), M111-402-1-1 in M111-402-1-2 (višja)
# Stara oblika mature: obe ravni imata enako izpitno polo 1 (12 nalog, 80 točk), višja raven še polo 2 (3 obvezne naloge, 40 točk).
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M111-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, BINOM, LIM, naloga, mreza, krivulja, parametricna, tocka, MODRA, RDECA
from slike import crta, krivulja_omejena, poligon, puscica

LETO, ROK = 2011, "spomladanski"
RIC = {
}
NAVODILO = {("visja", 2): "90 minut, 3 strukturirane naloge, 40 točk. Vse naloge so obvezne. Računalo je dovoljeno."}
FUN = "/views/matematika/snov/funkcije/"

# =================================================================== IZPITNA POLA 1 (obe ravni)
p1n1 = naloga(
    "1", "funkcije", 8,
    r"Dana je funkcija s predpisom \(f(x) = -3x + 5\). Izračunajte \(f\left(-\dfrac{1}{2}\right)\). Izračunajte, za kateri \(x\) je vrednost te funkcije \(\dfrac{11}{2}\). Za katere \(x\) so vrednosti funkcije negativne?",
    r"\(f\left(-\frac{1}{2}\right) = \frac{13}{2}\), \(x = -\frac{1}{6}\), \(f(x) < 0\) za \(x > \frac{5}{3}\)",
    [
        ("!f(−" + U("1", "2") + ") = " + U("3", "2") + " + 5 = " + U("13", "2"), ""),
        ("−3x + 5 = " + U("11", "2") + "  ⇒  −3x = " + U("1", "2"), ""),
        ("!x = −" + U("1", "6"), ""),
        ("−3x + 5 < 0  ⇒  3x > 5", "Pri deljenju z negativnim številom se znak neenakosti obrne."),
        ("!x > " + U("5", "3"), ""),
    ],
    snov=FUN + "linearna_razlaga.html",
)

p1n2 = naloga(
    "2", "zaporedja_vrste", 5,
    r"Prvi člen aritmetičnega zaporedja je \(-4\), peti člen pa 8. Izračunajte diferenco (razliko) in stoti člen tega zaporedja.",
    r"\(d = 3\), \(a_{100} = 293\)",
    [
        ("a<sub>5</sub> = a<sub>1</sub> + 4d  ⇒  8 = −4 + 4d", ""),
        ("!d = 3", ""),
        ("!a<sub>100</sub> = −4 + 99 · 3 = 293", ""),
    ],
)

p1n3 = naloga(
    "3", "algebrski_izrazi_enacbe_neenacbe", 5,
    r"Poenostavite izraz \(\left((-a)^4\right)^3 \cdot (-a)^{-3} : a^9\).",
    r"\(-1\)",
    [
        ("((−a)<sup>4</sup>)<sup>3</sup> = (−a)<sup>12</sup> = a<sup>12</sup>", "Soda potenca."),
        ("(−a)<sup>−3</sup> = −a<sup>−3</sup>", "Liha potenca."),
        ("a<sup>12</sup> · (−a<sup>−3</sup>) : a<sup>9</sup> = −a<sup>12 − 3 − 9</sup> = −a<sup>0</sup>", ""),
        ("!= −1", ""),
    ],
)

p1n4 = naloga(
    "4", "geometrijski_liki_telesa", 8,
    r"V ostrokotnem trikotniku, v katerem je stranica \(b\) daljša od stranice \(a\), merijo: stranica \(a = \sqrt{17}\ \mathrm{cm}\), višina \(v_c = 4\ \mathrm{cm}\) in težiščnica \(t_c = 5\ \mathrm{cm}\). Izračunajte stranico \(c\) in ploščino trikotnika. Narišite skico.",
    r"\(c = 8\ \mathrm{cm}\), \(S = 16\ \mathrm{cm^2}\)",
    [
        ("@slika", poligon([(15, 130), (215, 130), (190, 30)], [(3, 142, "A"), (218, 142, "B"), (186, 24, "C"), (186, 144, "D"), (112, 144, "M"), (204, 82, "a"), (194, 100, "v"), (146, 88, "t")], sirina=235, visina=150,
                           crtkano=[(190, 30, 190, 130), (190, 30, 115, 130)])),
        ("|DB| = " + K("a<sup>2</sup> − v<sub>c</sub><sup>2</sup>") + " = " + K("17 − 16") + " = 1 cm", "D je nožišče višine, M razpolovišče stranice c."),
        ("|DM| = " + K("t<sub>c</sub><sup>2</sup> − v<sub>c</sub><sup>2</sup>") + " = " + K("25 − 16") + " = 3 cm", ""),
        ("|MB| = |DM| + |DB| = 4 cm", "Ker je b > a, je nožišče D med M in B."),
        ("!c = 2|MB| = 8 cm", ""),
        ("!S = " + U("c · v<sub>c</sub>", "2") + " = " + U("8 · 4", "2") + " = 16 cm<sup>2</sup>", ""),
    ],
)

p1n5 = naloga(
    "5", "stevilske_mnozice", 6,
    r"Kompleksno število \((5 - 10\mathrm{i})^2 (2 + \mathrm{i})^{-1}\) zapišite v obliki \(a + b\mathrm{i}\), \(a, b \in \mathbb{R}\).",
    r"\(-50 - 25\mathrm{i}\)",
    [
        ("(5 − 10i)<sup>2</sup> = 25 − 100i + 100i<sup>2</sup> = −75 − 100i", ""),
        (U("−75 − 100i", "2 + i") + " = " + U("(−75 − 100i)(2 − i)", "5"), "Razširimo s konjugirano vrednostjo imenovalca."),
        ("= " + U("−150 + 75i − 200i + 100i<sup>2</sup>", "5") + " = " + U("−250 − 125i", "5"), ""),
        ("!= −50 − 25i", ""),
    ],
)


def _p1n6(X, Y):
    return krivulja_omejena(X, Y, lambda x: 2 * (x + 2) * (x - 1) ** 2, -2.5, 2.5, -3, 9) + tocka(X, Y, 0, 4, "", 0, 0)


p1n6 = naloga(
    "6", "funkcije", 6,
    r"Zapišite polinom tretje stopnje, katerega graf je narisan v koordinatnem sistemu."
    + mreza((-3, 3), (-3, 9), _p1n6, sirina=200),
    r"\(p(x) = 2(x + 2)(x - 1)^2 = 2x^3 - 6x + 4\)",
    [
        ("p(x) = a(x + 2)(x − 1)<sup>2</sup>", "Enkratna ničla −2 (graf seka os) in dvojna ničla 1 (graf se osi dotika)."),
        ("p(0) = a · 2 · 1 = 4  ⇒  a = 2", "Graf seka ordinatno os v točki (0, 4)."),
        ("!p(x) = 2(x + 2)(x − 1)<sup>2</sup> = 2x<sup>3</sup> − 6x + 4", ""),
    ],
    snov=FUN + "polinomska_razlaga.html",
)

p1n7 = naloga(
    "7", "stoznice", 7,
    r"Elipsa s središčem v izhodišču koordinatnega sistema ima dve temeni \(T_1(2, 0)\) in \(T_2(-2, 0)\) ter poteka skozi točko \(A\left(\sqrt{3}, \dfrac{\sqrt{2}}{2}\right)\). Zapišite njeno enačbo in drugi dve temeni.",
    r"\(\dfrac{x^2}{4} + \dfrac{y^2}{2} = 1\), \(T_3(0, \sqrt{2})\), \(T_4(0, -\sqrt{2})\)",
    [
        (U("x<sup>2</sup>", "4") + " + " + U("y<sup>2</sup>", "b<sup>2</sup>") + " = 1", "a = 2."),
        (U("3", "4") + " + " + U("1/2", "b<sup>2</sup>") + " = 1  ⇒  b<sup>2</sup> = 2", "Vstavimo točko A."),
        ("!" + U("x<sup>2</sup>", "4") + " + " + U("y<sup>2</sup>", "2") + " = 1", ""),
        ("!T<sub>3</sub>(0, " + K("2") + "),  T<sub>4</sub>(0, −" + K("2") + ")", ""),
    ],
)

_B8 = (-2, 2 * math.sqrt(3))


def _p1n8(X, Y, c=False):
    t = (puscica(X, Y, 0, 0, 4, 0, "a", 3.6, -0.6) + puscica(X, Y, 0, 0, _B8[0], _B8[1], "b", -2.4, 3)
         + f'<text x="{X(0.3):.1f}" y="{Y(0.5):.1f}" font-size="11" fill="currentColor">120°</text>')
    if c:
        t += (puscica(X, Y, 0, 0, -8, 0, "−2a", -7, -0.6, barva="currentColor", crtkano=True)
              + puscica(X, Y, -8, 0, -9, math.sqrt(3), "½b", -9.9, 0.6, barva="currentColor", crtkano=True)
              + puscica(X, Y, 0, 0, -9, math.sqrt(3), "c", -5, 1.4, barva=RDECA))
    return t


p1n8 = naloga(
    "8", "vektorji_ravnina_prostor", 8,
    r"Vektorja \(\vec{a}\) in \(\vec{b}\) na spodnji sliki sta dolga 4 enote, kot med njima pa je \(120^\circ\)."
    + mreza((-3, 5), (-1, 4), _p1n8, sirina=200, oznake=False)
    + r"Skicirajte vektor \(\vec{c} = -2\vec{a} + \dfrac{1}{2}\vec{b}\) ter izračunajte skalarna produkta \(\vec{a} \cdot \vec{b}\) in \(\vec{a} \cdot \vec{c}\).",
    r"\(\vec{a} \cdot \vec{b} = -8\), \(\vec{a} \cdot \vec{c} = -36\)",
    [
        ("@slika", mreza((-10.5, 5), (-1, 4), lambda X, Y: _p1n8(X, Y, True), sirina=350, oznake=False)),
        ("!a · b = |a| |b| cos 120° = 4 · 4 · (−" + U("1", "2") + ") = −8", ""),
        ("a · c = −2 a · a + " + U("1", "2") + " a · b = −2 · 16 + " + U("1", "2") + " · (−8)", "Distributivnost skalarnega produkta, a · a = |a|² = 16."),
        ("!a · c = −36", ""),
    ],
)

p1n9 = naloga(
    "9", "funkcije", 7,
    r"Naj bo \(f(x) = a \cdot 3^{x - 1} + b\), \(a, b \in \mathbb{R}\). Določite števili \(a\) in \(b\) tako, da bo \(f(1) = -1\) in \(f(3) = -17\). Zapišite še definicijsko območje \(D_f\) in zalogo vrednosti \(Z_f\) tako dobljene funkcije.",
    r"\(a = -2\), \(b = 1\), \(D_f = \mathbb{R}\), \(Z_f = (-\infty, 1)\)",
    [
        ("a + b = −1,  9a + b = −17", ""),
        ("8a = −16", "Odštejemo enačbi."),
        ("!a = −2,  b = 1", ""),
        ("!D<sub>f</sub> = ℝ,  Z<sub>f</sub> = (−∞, 1)", "f(x) = −2 · 3^(x − 1) + 1: izraz −2 · 3^(x − 1) zavzame vse negativne vrednosti."),
    ],
    snov=FUN + "eksponentna_razlaga.html",
)

p1n10 = naloga(
    "10", "funkcije", 7,
    r"Izračunajte ničle funkcij \(f(x) = \sin\dfrac{x}{3}\) in \(g(x) = 2\sin\dfrac{x}{3} + 1\).",
    r"\(f\): \(x = 3k\pi\); \(g\): \(x = -\dfrac{\pi}{2} + 6k\pi\), \(x = \dfrac{7\pi}{2} + 6k\pi\), \(k \in \mathbb{Z}\)",
    [
        (U("x", "3") + " = kπ", "Ničle funkcije f."),
        ("!x = 3kπ,  k ∈ ℤ", ""),
        ("sin " + U("x", "3") + " = −" + U("1", "2"), "Ničle funkcije g."),
        (U("x", "3") + " = −" + U("π", "6") + " + 2kπ  ali  " + U("x", "3") + " = " + U("7π", "6") + " + 2kπ", ""),
        ("!x = −" + U("π", "2") + " + 6kπ,  x = " + U("7π", "2") + " + 6kπ,  k ∈ ℤ", ""),
    ],
    snov=FUN + "kotne_razlaga.html",
)

p1n11 = naloga(
    "11", "verjetnostni_racun", 6,
    r"Marjetica ima 21 prijateljic in 11 prijateljev (le enemu prijatelju je ime Andrej in le enemu Borut). Na zabavo bo povabila 3 svoje prijateljice in 4 prijatelje. Na koliko načinov lahko to stori? Kolikšna je verjetnost, da bosta med temi povabljenci Andrej in Borut, če bo Marjetica izbirala povabljence naključno?",
    r"438900 načinov; \(P = \dfrac{6}{55} \approx 0{,}109\)",
    [
        ("!" + BINOM("21", "3") + " · " + BINOM("11", "4") + " = 1330 · 330 = 438900", ""),
        ("P = " + U(BINOM("9", "2"), BINOM("11", "4")) + " = " + U("36", "330"), "Izbira prijateljic ne vpliva na verjetnost; poleg Andreja in Boruta izbere še 2 od preostalih 9 prijateljev."),
        ("!P = " + U("6", "55") + " ≈ 0,109", ""),
    ],
)


def _p1n12(X, Y):
    pts = [(1, 0)] + [(1 + i / 40, 4 / math.log(2) / (1 + i / 40)) for i in range(41)] + [(2, 0)]
    pot = "M " + " L ".join(f"{X(x):.1f} {Y(y):.1f}" for x, y in pts) + " Z"
    f = lambda x: 4 / math.log(2) / x
    return (f'<path d="{pot}" fill="currentColor" fill-opacity="0.3" stroke="none"/>' + krivulja_omejena(X, Y, f, 0.2, 4, -6, 8)
            + krivulja_omejena(X, Y, f, -3, -0.2, -6, 8) + f'<text x="{X(2):.1f}" y="{Y(0) + 13:.1f}" font-size="10" text-anchor="middle" fill="currentColor">2</text>'
            + f'<text x="{X(1):.1f}" y="{Y(0) + 13:.1f}" font-size="10" text-anchor="middle" fill="currentColor">1</text>')


p1n12 = naloga(
    "12", "integralski_racun", 7,
    r"Na sliki je graf funkcije \(f(x) = \dfrac{a}{x}\). Na dve decimalki izračunajte število \(a\), če je ploščina osenčenega lika na sliki enaka 4."
    + mreza((-3, 4), (-4, 8), _p1n12, sirina=220, oznake=False),
    r"\(a = \dfrac{4}{\ln 2} \approx 5{,}77\)",
    [
        ("S = " + INT("2", "1") + U("a", "x") + " dx = a [ln x]<sub>1</sub><sup>2</sup> = a ln 2", "Osenčeni lik leži med x = 1 in x = 2."),
        ("a ln 2 = 4", ""),
        ("!a = " + U("4", "ln 2") + " ≈ 5,77", ""),
    ],
)

POLA1 = [p1n1, p1n2, p1n3, p1n4, p1n5, p1n6, p1n7, p1n8, p1n9, p1n10, p1n11, p1n12]


# =================================================================== IZPITNA POLA 2 (višja raven, tri obvezne naloge)
def _vr1(X, Y):
    h = lambda x: (3 * x * x - 3) / (2 * x * x + 1)
    return (krivulja(X, Y, h, -6, 6) + crta(X, Y, -6, 1.5, 6, 1.5, "currentColor", crtkano=True, debelina=1)
            + tocka(X, Y, 0, -3, "T(0, −3)", 6, 4) + tocka(X, Y, -1, 0, "", 0, 0) + tocka(X, Y, 1, 0, "", 0, 0)
            + f'<text x="{X(4):.1f}" y="{Y(1.5) - 5:.1f}" font-size="11" fill="currentColor">y = 3/2</text>')


vr2n1 = naloga(
    "1", ["funkcije", "diferencialni_racun", "algebrski_izrazi_enacbe_neenacbe"], 15,
    r"Imamo funkciji \(f(x) = \dfrac{2x^2 - 8}{2x^2 + 1}\) in \(g(x) = \dfrac{x}{2} + 1\)."
    r"<br>a) Zapišite funkcijski predpis za inverzno funkcijo \(g^{-1}\) funkcije \(g\). (2 točki)"
    r"<br>b) Naj bo \(h(x) = (g \circ f)(x) = g(f(x))\). Pokažite, da je \(h(x) = \dfrac{3x^2 - 3}{2x^2 + 1}\). (2 točki)"
    r"<br>c) Izračunajte ničli, ekstrem in vodoravno asimptoto funkcije \(h(x) = \dfrac{3x^2 - 3}{2x^2 + 1}\) in v dani koordinatni sistem narišite graf te funkcije. (5 točk)"
    r"<br>d) Zapišite množico realnih števil \(x\), za katere je \(2g(x) - 3 \le h(x)\). (6 točk)",
    r"a) \(g^{-1}(x) = 2x - 2\) &nbsp; c) ničli \(\pm 1\), minimum \(T(0, -3)\), asimptota \(y = \frac{3}{2}\) &nbsp; d) \(x \in \left(-\infty, -\frac{1}{2}\right] \cup [1, 2]\)",
    [
        "## a)",
        ("x = " + U("y", "2") + " + 1  ⇒  y = 2x − 2", "Zamenjamo spremenljivki in izrazimo y."),
        ("!g<sup>−1</sup>(x) = 2x − 2", ""),
        "## b)",
        ("h(x) = " + U("1", "2") + " · " + U("2x<sup>2</sup> − 8", "2x<sup>2</sup> + 1") + " + 1 = " + U("2x<sup>2</sup> − 8 + 4x<sup>2</sup> + 2", "2(2x<sup>2</sup> + 1)"), ""),
        ("!h(x) = " + U("6x<sup>2</sup> − 6", "2(2x<sup>2</sup> + 1)") + " = " + U("3x<sup>2</sup> − 3", "2x<sup>2</sup> + 1"), ""),
        "## c)",
        ("!ničli x<sub>1</sub> = −1,  x<sub>2</sub> = 1", ""),
        ("h′(x) = " + U("6x(2x<sup>2</sup> + 1) − (3x<sup>2</sup> − 3) · 4x", "(2x<sup>2</sup> + 1)<sup>2</sup>") + " = " + U("18x", "(2x<sup>2</sup> + 1)<sup>2</sup>"), ""),
        ("!minimum T(0, −3)", "Odvod pri x = 0 preide iz negativnih v pozitivne vrednosti."),
        ("!y = " + U("3", "2"), "Vodoravna asimptota je razmerje vodilnih koeficientov."),
        ("@slika", mreza((-6, 6), (-3.5, 2.5), _vr1, sirina=360)),
        "## d)",
        ("x + 2 − 3 ≤ " + U("3(x − 1)(x + 1)", "2x<sup>2</sup> + 1"), "2g(x) − 3 = x − 1."),
        ("(x − 1)(2x<sup>2</sup> + 1) − 3(x − 1)(x + 1) ≤ 0", "Pomnožimo s pozitivnim imenovalcem 2x² + 1."),
        ("(x − 1)(2x<sup>2</sup> − 3x − 2) = (x − 1)(2x + 1)(x − 2) ≤ 0", ""),
        ("!x ∈ (−∞, −" + U("1", "2") + "] ∪ [1, 2]", "Ničle −1/2, 1, 2; polinom tretje stopnje s pozitivnim vodilnim koeficientom je negativen levo od −1/2 in med 1 in 2."),
    ],
    snov=FUN + "racionalna_razlaga.html",
)

vr2n2 = naloga(
    "2", "zaporedja_vrste", 11,
    r"Dano je zaporedje s splošnim členom \(a_n = \sqrt{n^2 + 4n} - n\), \(n \in \mathbb{N}\)."
    r"<br>a) Računsko pokažite, da število \(1{,}97\) ni člen danega zaporedja. (3 točke)"
    r"<br>b) Izračunajte limito zaporedja. (4 točke)"
    r"<br>c) Kateri členi niso v \(\varepsilon\)-okolici števila 2, če je \(\varepsilon = \dfrac{1}{10}\)? Zapišite odgovor. (4 točke)",
    r"a) \(n \approx 64{,}68 \notin \mathbb{N}\) &nbsp; b) 2 &nbsp; c) členi \(a_1\) do \(a_{18}\)",
    [
        "## a)",
        (K("n<sup>2</sup> + 4n") + " = n + 1,97  ⇒  n<sup>2</sup> + 4n = n<sup>2</sup> + 3,94n + 3,8809", ""),
        ("0,06n = 3,8809  ⇒  n ≈ 64,68", ""),
        ("!n ∉ ℕ, zato 1,97 ni člen zaporedja.", ""),
        "## b)",
        ("a<sub>n</sub> = " + U("(n<sup>2</sup> + 4n) − n<sup>2</sup>", K("n<sup>2</sup> + 4n") + " + n") + " = " + U("4n", K("n<sup>2</sup> + 4n") + " + n"), "Razširimo z izrazom √(n² + 4n) + n."),
        ("= " + U("4", K("1 + 4/n") + " + 1"), "Števec in imenovalec delimo z n."),
        ("!" + LIM("n→∞") + " a<sub>n</sub> = " + U("4", "1 + 1") + " = 2", ""),
        "## c)",
        ("2 − a<sub>n</sub> ≥ " + U("1", "10") + "  ⇒  " + K("n<sup>2</sup> + 4n") + " ≤ n + 1,9", "Vsi členi so manjši od 2."),
        ("4n ≤ 3,8n + 3,61  ⇒  n ≤ 18,05", ""),
        ("!Členi a<sub>1</sub> do a<sub>18</sub> niso v ε-okolici.", ""),
    ],
)


def _vr3(X, Y):
    return (parametricna(X, Y, lambda t: 5 + 5 * math.cos(t), lambda t: 10 + 5 * math.sin(t), 0, 2 * math.pi)
            + krivulja_omejena(X, Y, lambda x: 7 * x, -0.5, 2.3, -1, 16, RDECA) + krivulja(X, Y, lambda x: 0.75 * x, -0.5, 11, "#2a9d4b")
            + crta(X, Y, 5, 10, 1, 7, "currentColor", crtkano=True, debelina=1) + crta(X, Y, 5, 10, 2, 14, "currentColor", crtkano=True, debelina=1)
            + tocka(X, Y, 5, 10, "S", 5, -4) + tocka(X, Y, 1, 7, "A", -14, 4) + tocka(X, Y, 2, 14, "B", -14, -2) + tocka(X, Y, 8, 6, "D(8, 6)", 6, 12))


vr2n3 = naloga(
    "3", "stoznice", 14,
    r"Krožnica \(K\) ima središče v točki \(S(5, 10)\) in se dotika ordinatne osi (osi \(y\)). Premica z enačbo \(y = 7x\) seka krožnico \(K\) v točkah \(A\) in \(B\)."
    r"<br>a) Zapišite enačbo krožnice \(K\) in izračunajte koordinate točk \(A\) in \(B\). (5 točk)"
    r"<br>b) Pokažite, da je kot \(ASB\) pravi. (3 točke)"
    r"<br>c) Iz izhodišča koordinatnega sistema načrtamo na krožnico \(K\) obe tangenti. Ena izmed tangent je ordinatna os. Zapišite enačbo druge tangente in izračunajte koordinati njenega dotikališča s krožnico \(K\). (6 točk)",
    r"a) \((x - 5)^2 + (y - 10)^2 = 25\), \(A(1, 7)\), \(B(2, 14)\) &nbsp; b) \(\overrightarrow{SA} \cdot \overrightarrow{SB} = 0\) &nbsp; c) \(y = \frac{3}{4}x\), \(D(8, 6)\)",
    [
        "## a)",
        ("!(x − 5)<sup>2</sup> + (y − 10)<sup>2</sup> = 25", "Polmer je oddaljenost središča od osi y, r = 5."),
        ("(x − 5)<sup>2</sup> + (7x − 10)<sup>2</sup> = 25  ⇒  50x<sup>2</sup> − 150x + 100 = 0", ""),
        ("x<sup>2</sup> − 3x + 2 = 0:  x<sub>1</sub> = 1,  x<sub>2</sub> = 2", ""),
        ("!A(1, 7),  B(2, 14)", ""),
        "## b)",
        ("SA = (−4, −3),  SB = (−3, 4)", ""),
        ("!SA · SB = 12 − 12 = 0", "Skalarni produkt je 0, zato je kot ASB pravi."),
        "## c)",
        ("y = kx:  (x − 5)<sup>2</sup> + (kx − 10)<sup>2</sup> = 25", ""),
        ("(1 + k<sup>2</sup>)x<sup>2</sup> − (10 + 20k)x + 100 = 0", ""),
        ("D = (10 + 20k)<sup>2</sup> − 400(1 + k<sup>2</sup>) = 400k − 300 = 0", "Tangenta ima s krožnico eno skupno točko."),
        ("!k = " + U("3", "4") + ",  y = " + U("3", "4") + "x", ""),
        ("x = " + U("10 + 15", "2 · 25/16") + " = 8", ""),
        ("!D(8, 6)", ""),
        ("@slika", mreza((-1, 12), (-1, 16), _vr3, sirina=240)),
    ],
)

POLE = [
    ("osnovna", 1, POLA1),
    ("visja", 1, POLA1),
    ("visja", 2, [vr2n1, vr2n2, vr2n3]),
]
