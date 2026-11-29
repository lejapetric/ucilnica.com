# Jesenski rok 2011, prave pole RIC: M112-401-1-1 (osnovna), M112-402-1-1 in M112-402-1-2 (višja)
# Stara oblika mature: obe ravni imata enako izpitno polo 1 (12 nalog, 80 točk), višja raven še polo 2 (3 obvezne naloge, 40 točk).
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M112-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, BINOM, naloga, mreza, krivulja, parametricna, tocka, svg, MODRA, RDECA
from slike import crta, krivulja_omejena, poligon

LETO, ROK = 2011, "jesenski"
RIC = {
    "osnovna1": "https://www.ric.si/mma/m112-401-1-1/2012101112392721/?m=1349951967",
    "visja1": "https://www.ric.si/mma/m112-402-1-1/2012101112392955/?m=1349951969",
    "visja2": "https://www.ric.si/mma/m112-402-1-2/2012101507514560/?m=1350280305",
    "ocenjevanje": "https://www.ric.si/mma/m112-401-1-3/2012101507514353/?m=1350280303",
}

NAVODILO = {("visja", 2): "90 minut, 3 strukturirane naloge, 40 točk. Vse naloge so obvezne. Računalo je dovoljeno."}
FUN = "/views/matematika/snov/funkcije/"


# =================================================================== IZPITNA POLA 1 (obe ravni)
def _venn(ime, osencka, tri=False, loceni=False):
    """Vennov diagram; osencka je SVG z osenčenim delom, ki lahko uporablja krogi A, B, C prek id-jev."""
    p = f"v112{ime}"
    A = (55, 55) if not loceni else (45, 55)
    B = (105, 55) if not loceni else (125, 55)
    C = (80, 100)
    r = 38
    krog = lambda S, **k: f'<circle cx="{S[0]}" cy="{S[1]}" r="{r}"' + "".join(f' {a.replace("_", "-")}="{v}"' for a, v in k.items()) + "/>"
    defs = (f'<defs><clipPath id="{p}A">{krog(A)}</clipPath><clipPath id="{p}B">{krog(B)}</clipPath><clipPath id="{p}C">{krog(C)}</clipPath>'
            f'<mask id="{p}nB"><rect width="200" height="200" fill="white"/>{krog(B, fill="black")}</mask>'
            f'<mask id="{p}nA"><rect width="200" height="200" fill="white"/>{krog(A, fill="black")}</mask></defs>')
    d = [defs, f'<g fill="{MODRA}" fill-opacity="0.35">' + osencka(p, krog, A, B, C) + "</g>"]
    for S in (A, B) + ((C,) if tri else ()):
        d.append(krog(S, fill="none", stroke="currentColor", stroke_width="1.5"))
    d.append(f'<text x="{A[0] - 40}" y="{A[1] - 32}" font-size="13" font-style="italic" fill="currentColor">A</text>')
    d.append(f'<text x="{B[0] + 30}" y="{B[1] - 32}" font-size="13" font-style="italic" fill="currentColor">B</text>')
    if tri:
        d.append(f'<text x="{C[0] + 30}" y="{C[1] + 38}" font-size="13" font-style="italic" fill="currentColor">C</text>')
    return svg(170, 150 if tri else 105, "".join(d), "Vennov diagram")


_V = {
    "a": _venn("a", lambda p, k, A, B, C: f'<g clip-path="url(#{p}B)">{k(A)}</g>'),
    "b": _venn("b", lambda p, k, A, B, C: f'<g>{k(A)}<g mask="url(#{p}nA)">{k(B)}</g></g>'),
    "c": _venn("c", lambda p, k, A, B, C: f'<g mask="url(#{p}nB)">{k(A)}</g>'),
    "d": _venn("d", lambda p, k, A, B, C: k(B), loceni=True),
    "e": _venn("e", lambda p, k, A, B, C: f'<g clip-path="url(#{p}C)">{k(A)}<g mask="url(#{p}nA)">{k(B)}</g></g>', tri=True),
    "f": _venn("f", lambda p, k, A, B, C: f'<g clip-path="url(#{p}C)"><g mask="url(#{p}nB)">{k(A)}</g></g>', tri=True),
}

p1n1 = naloga(
    "1", "mnozice", 6,
    r"Na slikah označite množice: a) \(A \cap B\), b) \(A \cup B\), c) \(A \setminus B\), d) \(B \setminus A\) (množici \(A\) in \(B\) sta na tej sliki disjunktni), e) \((A \cup B) \cap C\), f) \((A \cap C) \setminus B\).",
    r"glej slike",
    [
        ("!a) A ∩ B", "Skupni del obeh krogov."),
        ("@slika", _V["a"]),
        ("!b) A ∪ B", "Oba kroga v celoti."),
        ("@slika", _V["b"]),
        ("!c) A \\ B", "Del kroga A, ki ni v B."),
        ("@slika", _V["c"]),
        ("!d) B \\ A = B", "Množici sta disjunktni, zato je B \\ A cela množica B."),
        ("@slika", _V["d"]),
        ("!e) (A ∪ B) ∩ C", "Del kroga C, ki leži v A ali v B."),
        ("@slika", _V["e"]),
        ("!f) (A ∩ C) \\ B", "Skupni del A in C brez dela, ki leži v B."),
        ("@slika", _V["f"]),
    ],
)

p1n2 = naloga(
    "2", "algebrski_izrazi_enacbe_neenacbe", 8,
    r"Dane algebrske izraze razstavite na čim več faktorjev v množici realnih števil."
    r"<br>a) \(a^2 - 3a\) (1 točka)<br>b) \(x^2 + 2x - 48\) (1 točka)<br>c) \(a^3 + 2a^2 - 9a - 18\) (2 točki)<br>d) \(2x^4 - 72x^2\) (2 točki)<br>e) \(a^3 - 27\) (2 točki)",
    r"a) \(a(a - 3)\) b) \((x + 8)(x - 6)\) c) \((a + 2)(a - 3)(a + 3)\) d) \(2x^2(x - 6)(x + 6)\) e) \((a - 3)(a^2 + 3a + 9)\)",
    [
        ("!a)  a(a − 3)", "Izpostavimo a."),
        ("!b)  (x + 8)(x − 6)", "Vietovo pravilo: 8 · (−6) = −48, 8 + (−6) = 2."),
        ("c)  a<sup>2</sup>(a + 2) − 9(a + 2) = (a + 2)(a<sup>2</sup> − 9)", "Združevanje členov."),
        ("!(a + 2)(a − 3)(a + 3)", ""),
        ("!d)  2x<sup>2</sup>(x<sup>2</sup> − 36) = 2x<sup>2</sup>(x − 6)(x + 6)", ""),
        ("!e)  (a − 3)(a<sup>2</sup> + 3a + 9)", "Razlika kubov."),
    ],
)

p1n3 = naloga(
    "3", "geometrijski_liki_telesa", 6,
    r"V enakokrakem trikotniku meri osnovnica \(16\ \mathrm{cm}\), krak pa \(10\ \mathrm{cm}\). Izračunajte obseg, višino na osnovnico in ploščino trikotnika ter kot ob osnovnici na desetinko stopinje natančno.",
    r"\(o = 36\ \mathrm{cm}\), \(v = 6\ \mathrm{cm}\), \(S = 48\ \mathrm{cm^2}\), \(\alpha \approx 36{,}9^\circ\)",
    [
        ("!o = 16 + 2 · 10 = 36 cm", ""),
        ("!v = " + K("10<sup>2</sup> − 8<sup>2</sup>") + " = 6 cm", "Višina razpolovi osnovnico."),
        ("!S = " + U("16 · 6", "2") + " = 48 cm<sup>2</sup>", ""),
        ("cos α = " + U("8", "10"), ""),
        ("!α ≈ 36,9°", ""),
    ],
)


def _p1n4(X, Y):
    return (krivulja_omejena(X, Y, lambda x: x * x - 2 * x - 3, -2.5, 4.5, -4.5, 5) + tocka(X, Y, -1, 0, "", 0, 0) + tocka(X, Y, 3, 0, "", 0, 0)
            + tocka(X, Y, 1, -4, "T(1, −4)", 6, 4) + tocka(X, Y, 0, -3, "(0, −3)", -40, 4))


p1n4 = naloga(
    "4", "funkcije", 8,
    r"Imamo kvadratno funkcijo \(f(x) = x^2 - 2x - 3\). Izračunajte ničli in koordinati temena ter zapišite presečišče grafa funkcije \(f\) z osjo \(y\). Narišite graf funkcije \(f\). Na katerem intervalu je funkcija \(f\) negativna?",
    r"ničli \(-1\), \(3\), \(T(1, -4)\), \(N(0, -3)\); \(f(x) < 0\) na \((-1, 3)\)",
    [
        ("!x<sup>2</sup> − 2x − 3 = (x + 1)(x − 3):  x<sub>1</sub> = −1,  x<sub>2</sub> = 3", ""),
        ("!T(1, −4)", "p = −b/(2a) = 1, q = f(1) = −4."),
        ("!N(0, −3)", ""),
        ("@slika", mreza((-2.5, 4.5), (-4.5, 5), _p1n4, sirina=240)),
        ("!f(x) < 0 za x ∈ (−1, 3)", "Parabola je odprta navzgor, pod osjo x je med ničlama."),
    ],
    snov=FUN + "kvadratna_razlaga.html",
)


def _p1n5(X, Y):
    x1, x2 = 3 - 2 * math.sqrt(2), 3 + 2 * math.sqrt(2)
    return (parametricna(X, Y, lambda t: 3 + 3 * math.cos(t), lambda t: -1 + 3 * math.sin(t), 0, 2 * math.pi)
            + tocka(X, Y, 3, -1, "S", 4, -5) + tocka(X, Y, x1, 0, "", 0, 0) + tocka(X, Y, x2, 0, "", 0, 0))


p1n5 = naloga(
    "5", "stoznice", 7,
    r"V koordinatni sistem v ravnini narišite krožnico z enačbo \(x^2 + y^2 - 6x + 2y + 1 = 0\). Izračunajte abscisi presečišč krožnice z osjo \(x\).",
    r"\(S(3, -1)\), \(r = 3\); \(x_{1,2} = 3 \pm 2\sqrt{2}\)",
    [
        ("(x − 3)<sup>2</sup> + (y + 1)<sup>2</sup> = 9", "Dopolnimo do popolnih kvadratov: 9 + 1 − 1 = 9."),
        ("!S(3, −1),  r = 3", ""),
        ("@slika", mreza((-1, 7), (-4.5, 3), _p1n5, sirina=240)),
        ("y = 0:  x<sup>2</sup> − 6x + 1 = 0", ""),
        ("!x<sub>1,2</sub> = 3 ± 2" + K("2"), ""),
    ],
)

p1n6 = naloga(
    "6", "stevilske_mnozice", 7,
    r"Naj bo kompleksno število \(z\) rešitev enačbe \(2z + \mathrm{i}^{139} = 3\mathrm{i}z - 18\). Izračunajte \(|z|\).",
    r"\(|z| = 5\)",
    [
        ("i<sup>139</sup> = i<sup>136</sup> · i<sup>3</sup> = −i", ""),
        ("z(2 − 3i) = −18 + i", ""),
        ("|z| = " + U("|−18 + i|", "|2 − 3i|") + " = " + U(K("325"), K("13")) + " = " + K("25"), "Absolutna vrednost kvocienta je kvocient absolutnih vrednosti."),
        ("!|z| = 5", ""),
    ],
)

p1n7 = naloga(
    "7", "vektorji_ravnina_prostor", 7,
    r"V enakostraničnem trikotniku s stranico dolžine \(a = 6\) leži točka \(M\) na stranici \(BC\) tako, da je \(|BM| : |MC| = 5 : 1\). Izrazite vektor \(\overrightarrow{AM}\) z vektorjema \(\overrightarrow{AB} = \vec{a}\) in \(\overrightarrow{BC} = \vec{b}\) ter izračunajte skalarni produkt \(\overrightarrow{AM} \cdot \overrightarrow{AB}\).",
    r"\(\overrightarrow{AM} = \vec{a} + \dfrac{5}{6}\vec{b}\), \(\overrightarrow{AM} \cdot \overrightarrow{AB} = 21\)",
    [
        ("!AM = AB + BM = a + " + U("5", "6") + "b", ""),
        ("a · a = 36,  a · b = 6 · 6 · cos 120° = −18", "Vektorja AB in BC oklepata kot 120°."),
        ("AM · AB = a · a + " + U("5", "6") + " a · b = 36 − 15", ""),
        ("!AM · AB = 21", ""),
    ],
)

p1n8 = naloga(
    "8", "funkcije", 8,
    r"Kota \(\alpha\) in \(\beta\) sta ostra kota. Vemo, da je \(\sin\alpha = \dfrac{1}{5}\) in \(\sin\beta = \dfrac{4}{5}\). Izračunajte \(\sin(\alpha + \beta)\) na dva načina:"
    r"<br>a) z računalom, tako da najprej izračunate kota \(\alpha\) in \(\beta\), rezultat pa zaokrožite na dve decimalki; (3 točke)"
    r"<br>b) brez računala, ne da bi računali kota \(\alpha\) in \(\beta\), rezultat pa naj bo točen. (5 točk)",
    r"a) \(\approx 0{,}90\) &nbsp; b) \(\dfrac{3 + 8\sqrt{6}}{25}\)",
    [
        "## a)",
        ("α ≈ 11,54°,  β ≈ 53,13°", ""),
        ("!sin(α + β) ≈ sin 64,67° ≈ 0,90", ""),
        "## b)",
        ("cos α = " + K("1 − " + U("1", "25")) + " = " + U("2" + K("6"), "5") + ",  cos β = " + U("3", "5"), "Kota sta ostra, zato sta kosinusa pozitivna."),
        ("sin(α + β) = sin α cos β + cos α sin β = " + U("1", "5") + " · " + U("3", "5") + " + " + U("2" + K("6"), "5") + " · " + U("4", "5"), "Adicijski izrek."),
        ("!sin(α + β) = " + U("3 + 8" + K("6"), "25"), ""),
    ],
    snov=FUN + "kotne_razlaga.html",
)

p1n9 = naloga(
    "9", "funkcije", 6,
    r"Izračunajte vrednost izraza \(\log_a a^2 + \log_b 1 - \log_c \dfrac{1}{c} + 3\log_d \sqrt[6]{d}\), pri čemer so \(a\), \(b\), \(c\) in \(d\) pozitivna realna števila, različna od 1.",
    r"\(\dfrac{7}{2}\)",
    [
        ("log<sub>a</sub> a<sup>2</sup> = 2,  log<sub>b</sub> 1 = 0,  log<sub>c</sub> " + U("1", "c") + " = −1", ""),
        ("3 log<sub>d</sub> d<sup>1/6</sup> = 3 · " + U("1", "6") + " = " + U("1", "2"), ""),
        ("2 + 0 − (−1) + " + U("1", "2"), ""),
        ("!= " + U("7", "2"), ""),
    ],
    snov=FUN + "logaritemska_razlaga.html",
)

p1n10 = naloga(
    "10", "verjetnostni_racun", 5,
    r"Iz črk besede KAŽIPOT sestavljamo besede, dolge 7 črk, vsako črko uporabimo natanko enkrat. Koliko različnih besed lahko sestavimo? Če naključno izberemo eno od teh besed, izračunajte verjetnost dogodkov:"
    r"<br>A – v besedi stojijo soglasniki skupaj,"
    r"<br>B – v besedi se vidi besedica POT (črke P, O in T morajo stati skupaj in v tem vrstnem redu).",
    r"5040 besed; \(P(A) = \dfrac{4}{35}\), \(P(B) = \dfrac{1}{42}\)",
    [
        ("!7! = 5040", "Vseh 7 črk je različnih."),
        ("m<sub>A</sub> = 4! · 4!", "Soglasniki K, Ž, P, T so blok; blok in tri samoglasnike razporedimo na 4! načinov, soglasnike v bloku na 4! načinov."),
        ("!P(A) = " + U("576", "5040") + " = " + U("4", "35"), ""),
        ("m<sub>B</sub> = 5!", "POT je en blok, skupaj s K, A, Ž, I imamo 5 enot."),
        ("!P(B) = " + U("120", "5040") + " = " + U("1", "42"), ""),
    ],
)

p1n11 = naloga(
    "11", "diferencialni_racun", 6,
    r"Dana je funkcija \(f(x) = 2x^3 + 1\). Napišite enačbo tangente na graf funkcije v točki \(A(1, y_1)\).",
    r"\(y = 6x - 3\)",
    [
        ("y<sub>1</sub> = f(1) = 3  ⇒  A(1, 3)", ""),
        ("f′(x) = 6x<sup>2</sup>,  k = f′(1) = 6", ""),
        ("y − 3 = 6(x − 1)", ""),
        ("!y = 6x − 3", ""),
    ],
)

p1n12 = naloga(
    "12", "zaporedja_vrste", 6,
    r"Prvi trije členi geometrijskega zaporedja so \(2\), \(\sqrt{3}\), \(\dfrac{3}{2}\). Izračunajte količnik in četrti člen tega zaporedja. Izračunajte še vsoto pripadajoče geometrijske vrste \(2 + \sqrt{3} + \dfrac{3}{2} + \ldots\) Rezultat naj bo točen. V ulomku odpravite koren iz imenovalca.",
    r"\(q = \dfrac{\sqrt{3}}{2}\), \(a_4 = \dfrac{3\sqrt{3}}{4}\), \(s = 8 + 4\sqrt{3}\)",
    [
        ("!q = " + U(K("3"), "2"), ""),
        ("!a<sub>4</sub> = " + U("3", "2") + " · " + U(K("3"), "2") + " = " + U("3" + K("3"), "4"), ""),
        ("s = " + U("2", "1 − " + K("3") + "/2") + " = " + U("4", "2 − " + K("3")), "|q| < 1, zato vrsta konvergira."),
        ("= " + U("4(2 + " + K("3") + ")", "4 − 3"), "Razširimo z 2 + √3."),
        ("!s = 8 + 4" + K("3"), ""),
    ],
)

POLA1 = [p1n1, p1n2, p1n3, p1n4, p1n5, p1n6, p1n7, p1n8, p1n9, p1n10, p1n11, p1n12]


# =================================================================== IZPITNA POLA 2 (višja raven, tri obvezne naloge)
def _vr1(X, Y):
    g = lambda x: 1 - 3 / x
    pts = [(1 + 2 * i / 60, g(1 + 2 * i / 60)) for i in range(61)] + [(3 - 2 * i / 60, (3 - 2 * i / 60) ** 2 - 3 * (3 - 2 * i / 60)) for i in range(61)]
    pot = "M " + " L ".join(f"{X(x):.1f} {Y(y):.1f}" for x, y in pts) + " Z"
    return (f'<path d="{pot}" fill="{MODRA}" fill-opacity="0.2" stroke="none"/>'
            + krivulja_omejena(X, Y, lambda x: x * x - 3 * x, -2, 5, -6, 8) + krivulja_omejena(X, Y, g, -4, -0.05, -6, 8, RDECA)
            + krivulja_omejena(X, Y, g, 0.05, 5, -6, 8, RDECA) + crta(X, Y, -4, 1, 5, 1, RDECA, crtkano=True, debelina=1)
            + tocka(X, Y, -1, 4, "(−1, 4)", 4, -6) + tocka(X, Y, 1, -2, "(1, −2)", -44, 12) + tocka(X, Y, 3, 0, "(3, 0)", 4, -6))


vr2n1 = naloga(
    "1", ["funkcije", "diferencialni_racun", "integralski_racun"], 16,
    r"Imamo funkciji \(f(x) = x^2 - 3x\) in \(g(x) = 1 - \dfrac{3}{x}\)."
    r"<br>a) Izračunajte vsa tri presečišča grafov funkcij \(f\) in \(g\). Grafa obeh funkcij narišite v dani koordinatni sistem. (6 točk)"
    r"<br>b) Izračunajte kot, pod katerim se sekata grafa teh funkcij v presečišču z najmanjšo absciso. (4 točke)"
    r"<br>c) Izračunajte ploščino lika med grafoma funkcij \(f\) in \(g\). (4 točke)"
    r"<br>d) Zapišite definicijsko območje funkcije \(h(x) = g(f(x))\). (2 točki)",
    r"a) \((-1, 4)\), \((1, -2)\), \((3, 0)\) &nbsp; b) \(\varphi = \arctan\frac{4}{7} \approx 29{,}7^\circ\) &nbsp; c) \(S = \frac{16}{3} - 3\ln 3 \approx 2{,}037\) &nbsp; d) \(D_h = \mathbb{R} \setminus \{0, 3\}\)",
    [
        "## a)",
        ("x<sup>2</sup> − 3x = 1 − " + U("3", "x") + "  ⇒  x<sup>3</sup> − 3x<sup>2</sup> − x + 3 = 0", "Pomnožimo z x ≠ 0."),
        ("x<sup>2</sup>(x − 3) − (x − 3) = (x − 3)(x − 1)(x + 1) = 0", ""),
        ("!(−1, 4),  (1, −2),  (3, 0)", ""),
        (None, "Parabola f ima ničli 0 in 3 ter teme (3/2, −9/4). Hiperbola g ima ničlo 3, pol x = 0 in vodoravno asimptoto y = 1."),
        ("@slika", mreza((-4, 5), (-6, 8), _vr1, sirina=260)),
        "## b)",
        ("f′(x) = 2x − 3,  g′(x) = " + U("3", "x<sup>2</sup>"), ""),
        ("k<sub>1</sub> = f′(−1) = −5,  k<sub>2</sub> = g′(−1) = 3", ""),
        ("tan φ = |" + U("3 − (−5)", "1 + (−5) · 3") + "| = " + U("8", "14") + " = " + U("4", "7"), ""),
        ("!φ ≈ 29,7°", ""),
        "## c)",
        ("S = " + INT("3", "1") + "(1 − " + U("3", "x") + " − x<sup>2</sup> + 3x) dx", "Omejen lik leži med x = 1 in x = 3, kjer je g nad f."),
        ("= [x − 3 ln x − " + U("x<sup>3</sup>", "3") + " + " + U("3x<sup>2</sup>", "2") + "]<sub>1</sub><sup>3</sup>", ""),
        ("!S = " + U("16", "3") + " − 3 ln 3 ≈ 2,037", ""),
        "## d)",
        ("h(x) = 1 − " + U("3", "x<sup>2</sup> − 3x"), ""),
        ("!D<sub>h</sub> = ℝ \\ {0, 3}", "Imenovalec x(x − 3) ne sme biti 0."),
    ],
)

vr2n2 = naloga(
    "2", "geometrijski_liki_telesa", 12,
    r"Pri reševanju spodnjih nalog lahko uporabite natančno vrednost \(\sin 15^\circ = \dfrac{\sqrt{6} - \sqrt{2}}{4}\)."
    r"<br>a) Izračunajte natančno ploščino trikotnika \(ABC\) s stranicama \(a = |BC| = 6\) in \(b = |AC| = 3\sqrt{2} - \sqrt{6}\) ter kotom \(\alpha = \angle BAC = 120^\circ\). (4 točke)"
    r"<br>b) Izračunajte natančno dolžino stranice in ploščino pravilnega dvanajstkotnika, včrtanega krogu s polmerom 2. (4 točke)"
    r"<br>c) Daljica \(PR\) naj bo premer kroga, točka \(T\) pa naj leži na krožnici, ki omejuje ta krog. Kot \(\angle RPT\) meri \(15^\circ\), dolžina daljice \(RT\) pa je \(2\sqrt{6} - 2\sqrt{2}\). Izračunajte polmer in ploščino tega kroga. (4 točke)",
    r"a) \(S = 3(3 - \sqrt{3})\) &nbsp; b) \(\sqrt{6} - \sqrt{2}\), \(S = 12\) &nbsp; c) \(r = 4\), \(S = 16\pi\)",
    [
        "## a)",
        ("sin β = " + U("b sin α", "a") + " = " + U("(3" + K("2") + " − " + K("6") + ") · " + K("3"), "12") + " = " + U(K("6") + " − " + K("2"), "4"), "Sinusni izrek."),
        ("β = 15°,  γ = 180° − 120° − 15° = 45°", ""),
        ("S = " + U("1", "2") + " a b sin γ = " + U("1", "2") + " · 6 · (3" + K("2") + " − " + K("6") + ") · " + U(K("2"), "2"), ""),
        ("!S = 9 − 3" + K("3") + " = 3(3 − " + K("3") + ")", ""),
        "## b)",
        ("a = 2r sin 15° = 4 · " + U(K("6") + " − " + K("2"), "4"), "Središčni kot nad stranico je 30°."),
        ("!a = " + K("6") + " − " + K("2"), ""),
        ("!S = 12 · " + U("1", "2") + " r<sup>2</sup> sin 30° = 12", "Dvanajst enakokrakih trikotnikov s krakom 2."),
        "## c)",
        ("∠PTR = 90°", "Obodni kot nad premerom je pravi (Talesov izrek)."),
        ("|PR| = " + U("|RT|", "sin 15°") + " = " + U("2(" + K("6") + " − " + K("2") + ") · 4", K("6") + " − " + K("2")) + " = 8", ""),
        ("!r = 4,  S = 16π", ""),
    ],
)

vr2n3 = naloga(
    "3", ["verjetnostni_racun", "zaporedja_vrste"], 12,
    r"V spodnjih nalogah upoštevajte lastnosti binomskih simbolov."
    r"<br>a) Za katera naravna števila \(n\) so \(n + 6\), \(\binom{n}{2}\), \(\binom{n}{3}\) prvi trije členi geometrijskega zaporedja? (4 točke)"
    r"<br>b) Imamo polinom \(p(x) = (2 + x)^n = a_n x^n + a_{n-1}x^{n-1} + \ldots + a_1 x + a_0\). Za katero naravno število \(n\) \((n > 1)\) sta koeficienta \(a_{n-1}\) in \(a_{n-2}\) tega polinoma enaka? (4 točke)"
    r"<br>c) V ravnini so narisane tri različne vzporedne premice \(p\), \(q\) in \(r\) ter 12 različnih točk: 5 točk leži na premici \(p\), 4 točke na premici \(q\), 3 točke pa na premici \(r\). Koliko trikotnikov z oglišči v teh točkah lahko narišemo, če naj ena stranica trikotnika leži na premici \(p\)? Koliko trapezov z oglišči v teh točkah lahko narišemo, če naj ena osnovnica trapeza leži na premici \(p\)? (4 točke)",
    r"a) \(n = 3\) ali \(n = 8\) &nbsp; b) \(n = 2\) &nbsp; c) 70 trikotnikov, 90 trapezov",
    [
        "## a)",
        (BINOM("n", "2") + "<sup>2</sup> = (n + 6) " + BINOM("n", "3"), "Kvadrat srednjega člena je produkt sosednjih."),
        (U("n<sup>2</sup>(n − 1)<sup>2</sup>", "4") + " = (n + 6) · " + U("n(n − 1)(n − 2)", "6"), ""),
        ("3n(n − 1) = 2(n + 6)(n − 2)  ⇒  n<sup>2</sup> − 11n + 24 = 0", "Delimo z n(n − 1) ≠ 0."),
        ("!n = 3  ali  n = 8", "Zaporedji 9, 3, 1 in 14, 28, 56."),
        "## b)",
        ("a<sub>n−1</sub> = " + BINOM("n", "1") + " · 2 = 2n,  a<sub>n−2</sub> = " + BINOM("n", "2") + " · 2<sup>2</sup> = 2n(n − 1)", "Binomski izrek: koeficient pri xᵏ je (n nad k) · 2ⁿ⁻ᵏ."),
        ("2n = 2n(n − 1)  ⇒  n − 1 = 1", ""),
        ("!n = 2", "(2 + x)² = x² + 4x + 4."),
        "## c)",
        ("!trikotnikov: " + BINOM("5", "2") + " · 7 = 70", "Dve oglišči na p, tretje na q ali r."),
        ("!trapezov: " + BINOM("5", "2") + " · (" + BINOM("4", "2") + " + " + BINOM("3", "2") + ") = 10 · 9 = 90", "Druga osnovnica leži na q ali na r."),
    ],
)

POLE = [
    ("osnovna", 1, POLA1),
    ("visja", 1, POLA1),
    ("visja", 2, [vr2n1, vr2n2, vr2n3]),
]
