# Jesenski rok 2013, prave pole RIC: M132-401-1-1 (osnovna), M132-402-1-1 in M132-402-1-2 (višja)
# Stara oblika mature: obe ravni imata enako izpitno polo 1 (12 nalog, 80 točk), višja raven še polo 2 (4 naloge, 40 točk).
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M132-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, BINOM, naloga, tabela, mreza, krivulja, parametricna, tocka, MODRA, RDECA
from slike import crta, krivulja_omejena, poligon, trig_graf

LETO, ROK = 2013, "jesenski"
RIC = {
}
FUN = "/views/matematika/snov/funkcije/"

# =================================================================== IZPITNA POLA 1 (obe ravni)
p1n1 = naloga(
    "1", "stevilske_mnozice", 7,
    r"Dano je štirinajstmestno število \(\overline{2222200000111a}\). Zapišite vse možnosti za števko \(a\), za katere je dano število"
    r"<br>deljivo z 2: __<br>deljivo s 3: __<br>deljivo s 4: __<br>deljivo s 5: __<br>deljivo s 6: __<br>deljivo z 9: __<br>deljivo z 10: __",
    r"2: 0, 2, 4, 6, 8; 3: 2, 5, 8; 4: 2, 6; 5: 0, 5; 6: 2, 8; 9: 5; 10: 0",
    [
        ("!z 2:  a ∈ {0, 2, 4, 6, 8}", "Zadnja števka je soda."),
        ("vsota števk: 5 · 2 + 3 · 1 + a = 13 + a", ""),
        ("!s 3:  a ∈ {2, 5, 8}", "13 + a mora biti deljivo s 3."),
        ("!s 4:  a ∈ {2, 6}", "Zadnji dve števki 1a morata tvoriti število, deljivo s 4: 12 ali 16."),
        ("!s 5:  a ∈ {0, 5}", ""),
        ("!s 6:  a ∈ {2, 8}", "Število mora biti deljivo z 2 in s 3."),
        ("!z 9:  a = 5", "13 + a mora biti deljivo z 9."),
        ("!z 10:  a = 0", ""),
    ],
)

p1n2 = naloga(
    "2", "algebrski_izrazi_enacbe_neenacbe", 5,
    r"Poenostavite izraz \(\dfrac{a + 1}{a + 6} - \dfrac{(a + 2)(a - 4)}{a^2 + 4a - 12}\), če je \(a \ne -6\) in \(a \ne 2\).",
    r"\(\dfrac{1}{a - 2}\)",
    [
        ("a<sup>2</sup> + 4a − 12 = (a + 6)(a − 2)", "Razstavimo imenovalec drugega ulomka."),
        (U("(a + 1)(a − 2) − (a + 2)(a − 4)", "(a + 6)(a − 2)"), "Skupni imenovalec."),
        ("= " + U("a<sup>2</sup> − a − 2 − a<sup>2</sup> + 2a + 8", "(a + 6)(a − 2)") + " = " + U("a + 6", "(a + 6)(a − 2)"), ""),
        ("!= " + U("1", "a − 2"), ""),
    ],
)


def _p1n3(X, Y):
    return tocka(X, Y, 1, 2, "x₁ = 1 + 2i", 5, -5) + tocka(X, Y, 1, -2, "x₂ = 1 − 2i", 5, 14)


p1n3 = naloga(
    "3", "stevilske_mnozice", 5,
    r"Rešite enačbo \(x(x - 2) + 5 = 0\) in narišite rešitvi v kompleksni ravnini.",
    r"\(x_{1,2} = 1 \pm 2\mathrm{i}\)",
    [
        ("x<sup>2</sup> − 2x + 5 = 0", ""),
        ("x<sub>1,2</sub> = " + U("2 ± " + K("4 − 20"), "2") + " = " + U("2 ± 4i", "2"), "Diskriminanta je −16, " + "√−16 = 4i."),
        ("!x<sub>1,2</sub> = 1 ± 2i", ""),
        ("@slika", mreza((-3, 4), (-3, 3), _p1n3, sirina=240)),
    ],
)

p1n4 = naloga(
    "4", "geometrijski_liki_telesa", 5,
    r"Na sliki je narisan štirikotnik \(ABCD\). \(|AB| = 11\), \(|AD| = 6\), \(|DC| = 9\), stranica \(AB\) je vzporedna s \(CD\), kot \(\angle BAD = 90^\circ\). Kako se imenuje tak štirikotnik? Izračunajte natančno dolžino stranice \(BC\) in kot \(\angle ABC = \beta\) na desetinko stopinje."
    + poligon([(20, 130), (196, 130), (164, 34), (20, 34)], [(8, 144, "A"), (198, 144, "B"), (166, 28, "C"), (8, 28, "D"), (170, 118, "β")], sirina=220, visina=150),
    r"pravokotni trapez, \(|BC| = 2\sqrt{10}\), \(\beta \approx 71{,}6^\circ\)",
    [
        ("!Štirikotnik je (pravokotni) trapez.", "Ima par vzporednih stranic in pravi kot."),
        ("|BC|<sup>2</sup> = 6<sup>2</sup> + (11 − 9)<sup>2</sup> = 40", "Višina iz C na AB odreže pravokotni trikotnik s katetama 6 in 2."),
        ("!|BC| = 2" + K("10"), ""),
        ("tan β = " + U("6", "2") + " = 3", ""),
        ("!β ≈ 71,6°", ""),
    ],
)


def _p1n5(X, Y):
    return (krivulja_omejena(X, Y, lambda x: x * x - 2 * x + 7 / 3, -1.5, 4, -1, 6) + krivulja(X, Y, lambda x: x / 2 + 7 / 3, -1.5, 4, RDECA))


p1n5 = naloga(
    "5", ["funkcije", "algebrski_izrazi_enacbe_neenacbe"], 8,
    r"Na sliki sta narisana grafa funkcij \(f(x) = x^2 - 2x + \dfrac{7}{3}\) in \(g(x) = \dfrac{x}{2} + \dfrac{7}{3}\). Izračunajte presečišči grafov \(f\) in \(g\). Rešite neenačbo \(f(x) > g(x)\). Nalogo rešite brez uporabe računala."
    + mreza((-1.5, 4), (-1, 6), _p1n5, sirina=240),
    r"\(T_1\left(0, \dfrac{7}{3}\right)\), \(T_2\left(\dfrac{5}{2}, \dfrac{43}{12}\right)\); \(x \in (-\infty, 0) \cup \left(\dfrac{5}{2}, \infty\right)\)",
    [
        ("x<sup>2</sup> − 2x + " + U("7", "3") + " = " + U("x", "2") + " + " + U("7", "3") + "  ⇒  x<sup>2</sup> − " + U("5", "2") + "x = 0", ""),
        ("x(x − " + U("5", "2") + ") = 0:  x<sub>1</sub> = 0,  x<sub>2</sub> = " + U("5", "2"), ""),
        ("!T<sub>1</sub>(0, " + U("7", "3") + "),  T<sub>2</sub>(" + U("5", "2") + ", " + U("43", "12") + ")", "g(5/2) = 5/4 + 7/3 = 43/12."),
        ("!x ∈ (−∞, 0) ∪ (" + U("5", "2") + ", ∞)", "Parabola je nad premico zunaj intervala med presečiščema."),
    ],
    snov=FUN + "kvadratna_razlaga.html",
)


def _p1n6(X, Y):
    return (parametricna(X, Y, lambda t: -1 + 3 * math.cos(t), lambda t: -2 + 2 * math.sin(t), 0, 2 * math.pi)
            + tocka(X, Y, -1, -2, "S", 4, -5) + tocka(X, Y, 2, -2, "T₁", 4, -5) + tocka(X, Y, -1, 0, "T₂", -18, -5)
            + tocka(X, Y, -4, -2, "T₃", -18, -5) + tocka(X, Y, -1, -4, "T₄", 4, 14))


p1n6 = naloga(
    "6", "stoznice", 8,
    r"V dani koordinatni sistem narišite elipso \(4x^2 + 9y^2 + 8x + 36y + 4 = 0\). Zapišite središče in temena elipse.",
    r"\(S(-1, -2)\), temena \((2, -2)\), \((-1, 0)\), \((-4, -2)\), \((-1, -4)\)",
    [
        ("4(x + 1)<sup>2</sup> + 9(y + 2)<sup>2</sup> = 36", "Dopolnimo do popolnih kvadratov: 4 + 36 − 4 = 36."),
        (U("(x + 1)<sup>2</sup>", "9") + " + " + U("(y + 2)<sup>2</sup>", "4") + " = 1", ""),
        ("!S(−1, −2),  a = 3,  b = 2", ""),
        ("!T<sub>1</sub>(2, −2),  T<sub>2</sub>(−1, 0),  T<sub>3</sub>(−4, −2),  T<sub>4</sub>(−1, −4)", ""),
        ("@slika", mreza((-5, 3), (-5, 1.5), _p1n6, sirina=260)),
    ],
)

_skica7 = ('<svg viewBox="0 0 230 170" width="230" height="170" role="img" aria-label="Skica k nalogi" style="max-width:100%">'
           '<defs><marker id="pu132" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="currentColor"/></marker></defs>'
           '<rect x="30" y="30" width="160" height="120" fill="none" stroke="currentColor" stroke-opacity="0.5"/>'
           '<line x1="30" y1="150" x2="190" y2="150" stroke="currentColor" stroke-width="2" marker-end="url(#pu132)"/>'
           '<line x1="30" y1="150" x2="30" y2="30" stroke="currentColor" stroke-width="2" marker-end="url(#pu132)"/>'
           f'<line x1="190" y1="150" x2="30" y2="110" stroke="{RDECA}" stroke-width="2" marker-end="url(#pu132)"/>'
           '<circle cx="30" cy="110" r="2.5" fill="currentColor"/>'
           '<text x="16" y="164" font-size="13" fill="currentColor">A</text><text x="194" y="164" font-size="13" fill="currentColor">B</text>'
           '<text x="194" y="28" font-size="13" fill="currentColor">C</text><text x="16" y="28" font-size="13" fill="currentColor">D</text>'
           '<text x="16" y="114" font-size="13" fill="currentColor">T</text><text x="104" y="166" font-size="13" fill="currentColor" font-weight="bold" font-style="italic">a</text>'
           f'<text x="36" y="76" font-size="13" fill="currentColor" font-weight="bold" font-style="italic">b</text><text x="108" y="120" font-size="13" fill="{RDECA}">BT</text></svg>')

p1n7 = naloga(
    "7", "vektorji_ravnina_prostor", 8,
    r"Pravokotnik \(ABCD\) naj ima stranici dolgi \(|AB| = 4\) in \(|AD| = 3\). Točka \(T\) naj leži na stranici \(AD\) tako, da je \(|AT| = 1\). Naj bo \(\overrightarrow{AB} = \vec{a}\) in \(\overrightarrow{AD} = \vec{b}\). Narišite skico z označenimi vektorji \(\vec{a}\), \(\vec{b}\) in \(\overrightarrow{BT}\). Izrazite vektor \(\overrightarrow{BT}\) z vektorjema \(\vec{a}\) in \(\vec{b}\). Dokažite, da sta vektorja \(\overrightarrow{BT}\) in \(\dfrac{3}{16}\vec{a} + \vec{b}\) pravokotna.",
    r"\(\overrightarrow{BT} = -\vec{a} + \dfrac{1}{3}\vec{b}\); skalarni produkt je 0",
    [
        ("@slika", _skica7),
        ("!BT = BA + AT = −a + " + U("1", "3") + "b", "|AT| = 1 je tretjina stranice AD."),
        ("a · a = 16,  b · b = 9,  a · b = 0", "Stranici pravokotnika sta pravokotni."),
        ("(−a + " + U("1", "3") + "b) · (" + U("3", "16") + "a + b) = −" + U("3", "16") + " · 16 + " + U("1", "3") + " · 9", "Upoštevamo distributivnost, mešana člena sta 0."),
        ("!= −3 + 3 = 0", "Skalarni produkt je 0, zato sta vektorja pravokotna."),
    ],
)

p1n8 = naloga(
    "8", "funkcije", 6,
    r"Nalogo rešite brez uporabe računala. Z uporabo zvez med kotnimi funkcijami izračunajte natančno vrednost izraza \(\sin 2x\), če je \(\cos x = -\dfrac{\sqrt{5}}{3}\) in \(x \in \left(\pi, \dfrac{3\pi}{2}\right)\).",
    r"\(\sin 2x = \dfrac{4\sqrt{5}}{9}\)",
    [
        ("sin<sup>2</sup> x = 1 − " + U("5", "9") + " = " + U("4", "9"), ""),
        ("sin x = −" + U("2", "3"), "V tretjem kvadrantu je sinus negativen."),
        ("sin 2x = 2 sin x cos x = 2 · (−" + U("2", "3") + ") · (−" + U(K("5"), "3") + ")", ""),
        ("!sin 2x = " + U("4" + K("5"), "9"), ""),
    ],
    snov=FUN + "kotne_razlaga.html",
)

p1n9 = naloga(
    "9", "funkcije", 6,
    r"Nalogo rešujte brez uporabe računala. Rešite enačbi:"
    r"<br>9.1. \(\log_x \dfrac{5}{3} = -1\) (2)"
    r"<br>9.2. \(3^x + 3^{x + 2} = \dfrac{10}{9}\) (4)",
    r"9.1. \(x = \dfrac{3}{5}\) &nbsp; 9.2. \(x = -2\)",
    [
        "## 9.1",
        ("x<sup>−1</sup> = " + U("5", "3"), "Definicija logaritma."),
        ("!x = " + U("3", "5"), ""),
        "## 9.2",
        ("3<sup>x</sup>(1 + 3<sup>2</sup>) = 10 · 3<sup>x</sup> = " + U("10", "9"), "Izpostavimo 3ˣ."),
        ("3<sup>x</sup> = " + U("1", "9") + " = 3<sup>−2</sup>", ""),
        ("!x = −2", ""),
    ],
    snov=FUN + "eksponentna_razlaga.html",
)

p1n10 = naloga(
    "10", "zaporedja_vrste", 8,
    r"Vsi členi nekega aritmetičnega zaporedja so pozitivna števila. Produkt prvega in tretjega člena tega zaporedja je enak 5, vsota petega in sedmega člena pa je 10. Izračunajte prvi člen in diferenco tega zaporedja. Zapišite splošni člen in tristoti člen tega zaporedja.",
    r"\(a_1 = \dfrac{5}{3}\), \(d = \dfrac{2}{3}\), \(a_n = \dfrac{2n + 3}{3}\), \(a_{300} = 201\)",
    [
        ("a<sub>1</sub>(a<sub>1</sub> + 2d) = 5,  2a<sub>1</sub> + 10d = 10", ""),
        ("a<sub>1</sub> = 5 − 5d  ⇒  (5 − 5d)(5 − 3d) = 5", ""),
        ("3d<sup>2</sup> − 8d + 4 = 0:  d<sub>1</sub> = 2,  d<sub>2</sub> = " + U("2", "3"), ""),
        ("!a<sub>1</sub> = " + U("5", "3") + ",  d = " + U("2", "3"), "Pri d = 2 bi bil a₁ = −5, kar ni pozitivno."),
        ("!a<sub>n</sub> = " + U("5", "3") + " + (n − 1) · " + U("2", "3") + " = " + U("2n + 3", "3"), ""),
        ("!a<sub>300</sub> = " + U("603", "3") + " = 201", ""),
    ],
)


def _p1n11(X, Y):
    a = 2 / 3  # a = π/3 v enotah π/2, le za skico
    pts = [(0, 0)] + [(a * i / 40, 2 * math.sin(a * i / 40 * math.pi / 2)) for i in range(1, 41)] + [(a, 0)]
    pot = "M " + " L ".join(f"{X(x):.1f} {Y(y):.1f}" for x, y in pts) + " Z"
    return (f'<path d="{pot}" fill="currentColor" fill-opacity="0.2" stroke="none"/>' + crta(X, Y, a, 0, a, 2 * math.sin(math.pi / 3), "currentColor", crtkano=True, debelina=1)
            + f'<text x="{X(a):.1f}" y="{Y(0) + 14:.1f}" font-size="11" text-anchor="middle" fill="currentColor">a</text>')


p1n11 = naloga(
    "11", "integralski_racun", 7,
    r"Na sliki je narisan graf funkcije \(f(x) = 2\sin x\). Izračunajte realno število \(a \in (0, \pi)\), da bo ploščina osenčenega lika med grafom funkcije \(f\), premico \(x = a\) in abscisno osjo enaka 1."
    + trig_graf([(lambda x: 2 * math.sin(x), MODRA)], (-0.4, 4.4), (-2.4, 2.4), sirina=420, visina=200, risbe=_p1n11),
    r"\(a = \dfrac{\pi}{3}\)",
    [
        (INT("a", "0") + "2 sin x dx = 1", ""),
        ("[−2 cos x]<sub>0</sub><sup>a</sup> = −2 cos a + 2 = 1", ""),
        ("cos a = " + U("1", "2"), ""),
        ("!a = " + U("π", "3"), "Edina rešitev na intervalu (0, π)."),
    ],
)

p1n12 = naloga(
    "12", "verjetnostni_racun", 7,
    r"Na kongresu naravoslovcev se je zbralo 10 fizikov in 8 kemikov. Le enemu fiziku je ime France, le enemu kemiku Klemen. Udeleženci kongresa bodo izbrali iz svojih vrst 5-člansko predsedstvo, v katerem morajo biti 3 fiziki in 2 kemika."
    r"<br>12.1. Na koliko načinov lahko to storijo, če ni nobenih drugih omejitev? (2)"
    r"<br>12.2. Izračunajte verjetnost dogodka \(A\), da bo v predsedstvu vsaj ena od prej omenjenih oseb (fizik France ali kemik Klemen), če med fiziki in kemiki izbirajo člane predsedstva naključno. (5)",
    r"12.1. 3360 &nbsp; 12.2. \(P(A) = \dfrac{19}{40} = 0{,}475\)",
    [
        "## 12.1",
        ("!n = " + BINOM("10", "3") + " · " + BINOM("8", "2") + " = 120 · 28 = 3360", ""),
        "## 12.2",
        ("m<sub>A′</sub> = " + BINOM("9", "3") + " · " + BINOM("7", "2") + " = 84 · 21 = 1764", "Nasprotni dogodek: ni ne Franceta ne Klemena."),
        ("P(A′) = " + U("1764", "3360") + " = " + U("21", "40"), ""),
        ("!P(A) = 1 − " + U("21", "40") + " = " + U("19", "40") + " = 0,475", ""),
    ],
)

POLA1 = [p1n1, p1n2, p1n3, p1n4, p1n5, p1n6, p1n7, p1n8, p1n9, p1n10, p1n11, p1n12]

# =================================================================== IZPITNA POLA 2 (višja raven)
vr2n1 = naloga(
    "1", ["vektorji_ravnina_prostor", "funkcije", "geometrijski_liki_telesa"], 14,
    r"Naloga 1 je obvezna. V ravnini so dane točke \(A(-2, 1)\), \(B(3, -2)\) in \(C(2, 3)\)."
    r"<br>1.1. Koliko je točka \(C\) oddaljena od premice skozi točki \(A\) in \(B\)? Rezultat naj bo točen. (3 točke)"
    r"<br>1.2. Izračunajte enačbo premice nosilke težiščnice na stranico \(AC\) trikotnika \(ABC\) in velikost kota pri oglišču \(A\). (5 točk)"
    r"<br>1.3. Izračunajte oglišče \(D\) tako, da bo štirikotnik \(ABCD\) paralelogram. (2 točki)"
    r"<br>1.4. Na desetinko natančno izračunajte volumen vrtenine, ki nastane z vrtenjem paralelograma \(ABCD\) okoli stranice \(AB\). (4 točke)",
    r"1.1. \(d = \dfrac{11\sqrt{34}}{17}\) &nbsp; 1.2. \(y = -\dfrac{4}{3}x + 2\), \(\alpha \approx 57{,}53^\circ\) &nbsp; 1.3. \(D(-3, 6)\) &nbsp; 1.4. \(V \approx 260{,}8\)",
    [
        "## 1.1",
        ("p<sub>AB</sub>: 3x + 5y + 1 = 0", "k = −3/5, premica skozi A."),
        ("d = " + U("|3 · 2 + 5 · 3 + 1|", K("9 + 25")) + " = " + U("22", K("34")), "Razdalja točke od premice."),
        ("!d = " + U("11" + K("34"), "17"), ""),
        "## 1.2",
        ("S<sub>AC</sub>(0, 2)", "Razpolovišče stranice AC; težiščnica poteka skozi B in S."),
        ("!y = −" + U("4", "3") + "x + 2", "k = (2 − (−2))/(0 − 3) = −4/3."),
        ("AB = (5, −3),  AC = (4, 2)", ""),
        ("cos α = " + U("20 − 6", K("34") + " · " + K("20")) + " = " + U("14", K("680")), ""),
        ("!α ≈ 57,53° = 57°32′", ""),
        "## 1.3",
        ("D = A + C − B", "V paralelogramu je AD = BC."),
        ("!D(−3, 6)", ""),
        "## 1.4",
        ("r = d = " + U("22", K("34")) + ",  v = |AB| = " + K("34"), "Vrtenina ima enako prostornino kot valj s polmerom r in višino |AB|: stožca, ki ju pri robovih odvzamemo in dodamo, sta enaka."),
        ("V = πr<sup>2</sup>v = π · " + U("484", "34") + " · " + K("34") + " = " + U("242" + K("34"), "17") + "π", ""),
        ("!V ≈ 260,8", ""),
    ],
)

vr2n2 = naloga(
    "2", ["funkcije", "diferencialni_racun", "integralski_racun"], 13,
    r"Naloga 2 je obvezna. Imamo funkcijo \(f(x) = a\sin x + 2\), \(a \in \mathbb{R}\)."
    r"<br>2.1. Za katera števila \(a\) se graf funkcije \(f\) dotika osi \(x\)? Za katera števila \(a\) graf funkcije \(f\) seka os \(x\)? (2 točki)"
    r"<br>2.2. Določite število \(a\), da bo tangenta na graf funkcije \(f\) v točki z absciso \(\dfrac{\pi}{3}\) vzporedna premici \(3x + 2y + 2 = 0\). (3 točke)"
    r"<br>2.3. Število \(-\dfrac{\pi}{6}\) je ničla funkcije \(f\). Izračunajte število \(a\) in zapišite vse ničle te funkcije. (4 točke)"
    r"<br>2.4. Določite število \(a > 0\), da bo ploščina lika med grafom funkcije \(f\) in abscisno osjo na intervalu \(\left[0, \dfrac{\pi}{3}\right]\) enaka \(\dfrac{4\pi + 15}{6}\). (4 točke)",
    r"2.1. dotika: \(a = \pm 2\); seka: \(|a| > 2\) &nbsp; 2.2. \(a = -3\) &nbsp; 2.3. \(a = 4\), \(x = -\frac{\pi}{6} + 2k\pi\), \(x = \frac{7\pi}{6} + 2k\pi\) &nbsp; 2.4. \(a = 5\)",
    [
        "## 2.1",
        ("zaloga vrednosti: [2 − |a|, 2 + |a|]", ""),
        ("!dotika se, če je |a| = 2 (a = −2 ali a = 2)", "Najmanjša vrednost je tedaj 0."),
        ("!seka, če je |a| > 2 (a < −2 ali a > 2)", ""),
        "## 2.2",
        ("y = −" + U("3", "2") + "x − 1  ⇒  k = −" + U("3", "2"), ""),
        ("f′(" + U("π", "3") + ") = a cos " + U("π", "3") + " = " + U("a", "2") + " = −" + U("3", "2"), ""),
        ("!a = −3", ""),
        "## 2.3",
        ("f(−" + U("π", "6") + ") = −" + U("a", "2") + " + 2 = 0", ""),
        ("!a = 4", ""),
        ("4 sin x + 2 = 0  ⇒  sin x = −" + U("1", "2"), ""),
        ("!x = −" + U("π", "6") + " + 2kπ,  x = " + U("7π", "6") + " + 2kπ,  k ∈ ℤ", ""),
        "## 2.4",
        ("S = " + INT("π/3", "0") + "(a sin x + 2) dx = [−a cos x + 2x]<sub>0</sub><sup>π/3</sup>", "Za a > 0 je f(x) > 0 na tem intervalu."),
        ("= −" + U("a", "2") + " + " + U("2π", "3") + " + a = " + U("3a + 4π", "6"), ""),
        (U("3a + 4π", "6") + " = " + U("4π + 15", "6"), ""),
        ("!a = 5", ""),
    ],
    snov=FUN + "kotne_razlaga.html",
)


def _vr3(X, Y):
    return ('<rect x="{:.1f}" y="{:.1f}" width="{:.1f}" height="{:.1f}" fill="currentColor" fill-opacity="0.08" stroke="currentColor" stroke-width="1.6"/>'.format(X(-4), Y(4), X(0) - X(-4), Y(0) - Y(4))
            + parametricna(X, Y, lambda t: -2 + math.sqrt(8) * math.cos(t), lambda t: 2 + math.sqrt(8) * math.sin(t), 0, 2 * math.pi)
            + parametricna(X, Y, lambda t: -2 + math.sqrt(20) * math.cos(t), lambda t: 2 + math.sqrt(5) * math.sin(t), 0, 2 * math.pi, barva=RDECA)
            + parametricna(X, Y, lambda y: (y - 2) ** 2 / 2 - 2, lambda y: y, -1.2, 5.2, barva="#2a9d4b")
            + tocka(X, Y, -2, 2, "S", 4, -5))


vr2n3 = naloga(
    "3", "stoznice", 13,
    r"Naloga 3 je izbirna (izberete nalogo 3 ali 4). Kvadrat s stranico 4 postavimo v drugi kvadrant koordinatnega sistema tako, da je eno oglišče v izhodišču koordinatnega sistema, še dve oglišči pa ležita na koordinatnih oseh."
    r"<br>3.1. Zapišite enačbo krožnice, očrtane danemu kvadratu. (3 točke)"
    r"<br>3.2. Zapišite enačbo elipse, ki ima vodoravno os dvakrat daljšo od navpične in poteka skozi oglišča danega kvadrata. Zapišite gorišči te elipse. (4 točke)"
    r"<br>3.3. Zapišite enačbo hiperbole, ki se dotika navpičnih stranic danega kvadrata, njeni asimptoti pa sta nosilki diagonal kvadrata. (2 točki)"
    r"<br>3.4. Zapišite enačbo parabole, ki ima teme v presečišču diagonal kvadrata in poteka skozi oglišči kvadrata, ki ležita na osi \(y\). Izračunajte kot, pod katerim parabola seka abscisno os. (4 točke)",
    r"3.1. \((x + 2)^2 + (y - 2)^2 = 8\) &nbsp; 3.2. \(\frac{(x + 2)^2}{20} + \frac{(y - 2)^2}{5} = 1\), \(F_{1,2}(-2 \pm \sqrt{15}, 2)\) &nbsp; 3.3. \(\frac{(x + 2)^2}{4} - \frac{(y - 2)^2}{4} = 1\) &nbsp; 3.4. \((y - 2)^2 = 2(x + 2)\), \(\varphi \approx 26{,}57^\circ\)",
    [
        (None, "Oglišča kvadrata so (0, 0), (−4, 0), (−4, 4) in (0, 4), presečišče diagonal je S(−2, 2)."),
        "## 3.1",
        ("r = |SO| = " + K("8"), "Polmer je polovica diagonale."),
        ("!(x + 2)<sup>2</sup> + (y − 2)<sup>2</sup> = 8", ""),
        "## 3.2",
        (U("(x + 2)<sup>2</sup>", "4b<sup>2</sup>") + " + " + U("(y − 2)<sup>2</sup>", "b<sup>2</sup>") + " = 1", "Središče je S, a = 2b."),
        (U("4", "4b<sup>2</sup>") + " + " + U("4", "b<sup>2</sup>") + " = 1  ⇒  b<sup>2</sup> = 5,  a<sup>2</sup> = 20", "Vstavimo oglišče (0, 0)."),
        ("!" + U("(x + 2)<sup>2</sup>", "20") + " + " + U("(y − 2)<sup>2</sup>", "5") + " = 1", ""),
        ("e = " + K("20 − 5") + " = " + K("15"), ""),
        ("!F<sub>1,2</sub>(−2 ± " + K("15") + ", 2)", ""),
        "## 3.3",
        ("a = 2,  " + U("b", "a") + " = 1  ⇒  b = 2", "Temeni sta na navpičnih stranicah, asimptoti imata smerna koeficienta ±1."),
        ("!" + U("(x + 2)<sup>2</sup>", "4") + " − " + U("(y − 2)<sup>2</sup>", "4") + " = 1", ""),
        "## 3.4",
        ("(y − 2)<sup>2</sup> = 2p(x + 2)", "Oglišči (0, 0) in (0, 4) ležita simetrično glede na vodoravno os parabole."),
        ("4 = 4p  ⇒  p = 1", "Vstavimo (0, 0)."),
        ("!(y − 2)<sup>2</sup> = 2(x + 2)", ""),
        ("2(y − 2) y′ = 2  ⇒  y′ = " + U("1", "y − 2") + " = −" + U("1", "2"), "Parabola seka abscisno os v (0, 0)."),
        ("!φ = arctan " + U("1", "2") + " ≈ 26,57°", ""),
        ("@slika", mreza((-7, 3), (-1.5, 5.5), _vr3, sirina=300)),
    ],
)


def _vr4(X, Y):
    return (krivulja_omejena(X, Y, lambda x: 2 * 3 ** (1 - x), -0.4, 5, -0.5, 8) + tocka(X, Y, 0, 6, "A(0, 6)", 6, -2) + tocka(X, Y, 1, 2, "B(1, 2)", 6, -4))


vr2n4 = naloga(
    "4", ["funkcije", "zaporedja_vrste"], 13,
    r"Naloga 4 je izbirna (izberete nalogo 3 ali 4). V spodnjem koordinatnem sistemu je narisan graf funkcije s predpisom \(f(x) = 2 \cdot a^{1 + bx}\)."
    + mreza((-1, 5), (-1, 8), _vr4, sirina=240)
    + r"4.1. Izračunajte vrednosti parametrov \(a\) in \(b\). (4 točke)"
    r"<br>4.2. Tabelirajte funkcijo \(h: \mathbb{N} \to \mathbb{R}^+\), definirano s predpisom \(h(n) = 2 \cdot 3^{1 - n}\) od 1 do 4. Vrednosti zapišite v obliki ulomka. (1 točka)"
    + tabela(["n", "1", "2", "3", "4"], [["h(n)", "", "", "", ""]])
    + r"4.3. Pokažite, da tvorijo vrednosti \(a_n = h(n) = 2 \cdot 3^{1 - n}\) geometrijsko zaporedje, in izračunajte količnik danega geometrijskega zaporedja. Koliko členov v tem zaporedju je večjih od \(2 \cdot 10^{-2013}\)? (4 točke)"
    r"<br>4.4. S popolno indukcijo dokažite, da je vsota prvih \(n\) členov danega geometrijskega zaporedja s splošnim členom \(a_n = 2 \cdot 3^{1 - n}\) enaka \(S_n = 3 - 3^{1 - n}\). (4 točke)",
    r"4.1. \(a = 3\), \(b = -1\) &nbsp; 4.2. \(2, \frac{2}{3}, \frac{2}{9}, \frac{2}{27}\) &nbsp; 4.3. \(q = \frac{1}{3}\), 4220 členov &nbsp; 4.4. dokaz z indukcijo",
    [
        "## 4.1",
        ("f(0) = 2a = 6", "Točka A leži na grafu."),
        ("!a = 3", ""),
        ("f(1) = 2 · 3<sup>1 + b</sup> = 2  ⇒  1 + b = 0", "Točka B leži na grafu."),
        ("!b = −1", ""),
        "## 4.2",
        ("!h(1) = 2,  h(2) = " + U("2", "3") + ",  h(3) = " + U("2", "9") + ",  h(4) = " + U("2", "27"), ""),
        "## 4.3",
        (U("a<sub>n + 1</sub>", "a<sub>n</sub>") + " = " + U("2 · 3<sup>−n</sup>", "2 · 3<sup>1 − n</sup>") + " = " + U("1", "3"), "Količnik zaporednih členov je stalen."),
        ("!q = " + U("1", "3"), ""),
        ("2 · 3<sup>1 − n</sup> > 2 · 10<sup>−2013</sup>  ⇒  (n − 1) log 3 < 2013", ""),
        ("n < 1 + " + U("2013", "log 3") + " ≈ 4220,08", ""),
        ("!Takih členov je 4220.", ""),
        "## 4.4",
        ("n = 1:  S<sub>1</sub> = a<sub>1</sub> = 2 = 3 − 3<sup>0</sup>", "Osnovni korak."),
        ("S<sub>n + 1</sub> = S<sub>n</sub> + a<sub>n + 1</sub> = 3 − 3<sup>1 − n</sup> + 2 · 3<sup>−n</sup>", "Indukcijska predpostavka za S_n."),
        ("= 3 − 3 · 3<sup>−n</sup> + 2 · 3<sup>−n</sup> = 3 − 3<sup>−n</sup>", ""),
        ("!S<sub>n + 1</sub> = 3 − 3<sup>1 − (n + 1)</sup>", "Trditev velja tudi za n + 1, zato velja za vsa naravna števila."),
    ],
    snov=FUN + "eksponentna_razlaga.html",
)

POLE = [
    ("osnovna", 1, POLA1),
    ("visja", 1, POLA1),
    ("visja", 2, [vr2n1, vr2n2, vr2n3, vr2n4]),
]
