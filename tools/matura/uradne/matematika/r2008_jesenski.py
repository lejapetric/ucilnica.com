# Jesenski rok 2008, prave pole RIC: M082-401-1-1 (osnovna), M082-402-1-1 in M082-402-1-2 (višja)
# Stara oblika mature: obe ravni imata enako izpitno polo 1 (12 nalog, 80 točk), višja raven še polo 2 (3 obvezne naloge, 40 točk).
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M082-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, naloga, mreza, krivulja, parametricna, tocka, MODRA, RDECA
from slike import crta, krivulja_omejena

LETO, ROK = 2008, "jesenski"
RIC = {
    "osnovna1": "https://www.ric.si/mma/m082-401-1-1/2009101509572724/?m=1255593447",
    "visja1": "https://www.ric.si/mma/m082-402-1-1/2009101509583078/?m=1255593510",
    "visja2": "https://www.ric.si/mma/m082-402-1-2/2009101509590618/?m=1255593546",
    "ocenjevanje": "https://www.ric.si/mma/m082-401-1-3/2009101509575750/?m=1255593477",
}
NAVODILO = {("visja", 2): "90 minut, 3 strukturirane naloge, 40 točk. Vse naloge so obvezne. Računalo je dovoljeno."}
FUN = "/views/matematika/snov/funkcije/"
ZELENA = "#1a9850"

# =================================================================== IZPITNA POLA 1 (obe ravni)
p1n1 = naloga(
    "1", "zaporedja_vrste", 6,
    r"Zapišite prvih deset členov aritmetičnega zaporedja s prvim členom 2 in diferenco 3. Koliko odstotkov teh desetih števil je deljivih s 4 in koliko odstotkov je praštevil?",
    r"2, 5, 8, 11, 14, 17, 20, 23, 26, 29; deljivih s 4 je 20 %, praštevil je 60 %",
    [
        ("!2, 5, 8, 11, 14, 17, 20, 23, 26, 29", "Vsak naslednji člen je za 3 večji."),
        ("deljiva s 4: 8, 20  ⇒  " + U("2", "10") + " = 20 %", ""),
        ("praštevila: 2, 5, 11, 17, 23, 29  ⇒  " + U("6", "10") + " = 60 %", ""),
        ("!20 % jih je deljivih s 4, 60 % je praštevil.", ""),
    ],
)


def _p1n2(X, Y):
    return (krivulja_omejena(X, Y, lambda x: 3 * x - 3, -4, 4, -6, 4, MODRA) + krivulja_omejena(X, Y, lambda x: -2 * x - 5, -4, 4, -6, 4, RDECA)
            + tocka(X, Y, -0.4, -4.2, "T", -14, 4))


p1n2 = naloga(
    "2", "funkcije", 7,
    r"Narišite premici \(3x - y - 3 = 0\) in \(2x + y + 5 = 0\) ter izračunajte njuno presečišče.",
    r"\(T\left(-\frac{2}{5}, -\frac{21}{5}\right)\)",
    [
        ("y = 3x − 3,  y = −2x − 5", "Enačbi zapišemo v eksplicitni obliki: modra ima n = −3 in k = 3, rdeča n = −5 in k = −2."),
        ("@slika", mreza((-4, 4), (-6, 4), _p1n2, sirina=230)),
        ("3x − 3 = −2x − 5  ⇒  5x = −2  ⇒  x = −" + U("2", "5"), ""),
        ("y = 3 · (−" + U("2", "5") + ") − 3 = −" + U("21", "5"), ""),
        ("!T(−" + U("2", "5") + ", −" + U("21", "5") + ")", ""),
    ],
)


def _p1n3(X, Y):
    return tocka(X, Y, 2, 1, "2 + i", 5, -5) + tocka(X, Y, 2, -1, "2 − i", 5, 12)


p1n3 = naloga(
    "3", "stevilske_mnozice", 6,
    r"Rešite enačbo \(x^2 - 4x + 5 = 0\) in narišite rešitvi v kompleksni ravnini.",
    r"\(x_{1,2} = 2 \pm \mathrm{i}\)",
    [
        ("D = 16 − 20 = −4", ""),
        ("x<sub>1,2</sub> = " + U("4 ± 2i", "2"), K("−4") + " = 2i"),
        ("!x<sub>1,2</sub> = 2 ± i", ""),
        ("@slika", mreza((-1, 4), (-2, 2), _p1n3, sirina=200)),
        (None, "Rešitvi sta konjugirani števili, zato sta simetrični glede na realno os."),
    ],
)

p1n4 = naloga(
    "4", "diferencialni_racun", 7,
    r"Zapišite enačbo tangente ter enačbo normale na graf funkcije \(f(x) = x^3 - 3x\) v točki \(A(-2, y_0)\).",
    r"tangenta \(y = 9x + 16\), normala \(y = -\frac{1}{9}x - \frac{20}{9}\)",
    [
        ("y<sub>0</sub> = −8 + 6 = −2:  A(−2, −2)", ""),
        ("f′(x) = 3x<sup>2</sup> − 3  ⇒  k<sub>t</sub> = f′(−2) = 9", ""),
        ("!tangenta: y = 9(x + 2) − 2 = 9x + 16", ""),
        ("k<sub>n</sub> = −" + U("1", "k<sub>t</sub>") + " = −" + U("1", "9"), "Normala je pravokotna na tangento."),
        ("!normala: y = −" + U("1", "9") + "x − " + U("20", "9"), ""),
    ],
)


def _p1n5(X, Y):
    f = lambda x: (1 - 2 * x) / (x + 3)
    return (crta(X, Y, -3, -9, -3, 5, RDECA, True) + crta(X, Y, -10, -2, 4, -2, RDECA, True)
            + krivulja_omejena(X, Y, f, -10, -3.05, -9, 5, MODRA) + krivulja_omejena(X, Y, f, -2.95, 4, -9, 5, MODRA)
            + tocka(X, Y, 0.5, 0, "", 0, 0) + tocka(X, Y, 0, 1 / 3, "", 0, 0))


p1n5 = naloga(
    "5", "funkcije", 7,
    r"Dana je racionalna funkcija \(f(x) = \dfrac{1 - 2x}{x + 3}\). Zapišite njeno definicijsko območje in ničlo, enačbi navpične in vodoravne asimptote, presečišče grafa funkcije z ordinatno osjo ter narišite graf.",
    r"\(D_f = \mathbb{R} \setminus \{-3\}\), ničla \(\frac{1}{2}\), asimptoti \(x = -3\) in \(y = -2\), \(N\left(0, \frac{1}{3}\right)\)",
    [
        ("!D<sub>f</sub> = ℝ \\ {−3}", "Imenovalec ne sme biti 0."),
        ("!ničla: 1 − 2x = 0  ⇒  x = " + U("1", "2"), ""),
        ("!navpična asimptota (pol): x = −3", ""),
        ("!vodoravna asimptota: y = " + U("−2", "1") + " = −2", "Števec in imenovalec sta iste stopnje, zato je asimptota količnik vodilnih koeficientov."),
        ("!f(0) = " + U("1", "3") + ":  N(0, " + U("1", "3") + ")", ""),
        ("@slika", mreza((-10, 4), (-9, 5), _p1n5, sirina=300)),
    ],
)

p1n6 = naloga(
    "6", "verjetnostni_racun", 6,
    r"Med petimi knjigami, tremi igračami in dvema zavitkoma bonbonov naključno izberemo tri darila. Izračunajte verjetnost dogodka, da smo izbrali eno knjigo, eno igračo in en zavitek bonbonov.",
    r"\(P = \frac{1}{4}\)",
    [
        ("n = (<sup>10</sup><sub>3</sub>) = 120", "Vse izbire treh daril izmed desetih."),
        ("m = 5 · 3 · 2 = 30", "Po eno darilo iz vsake skupine."),
        ("!P = " + U("30", "120") + " = " + U("1", "4"), ""),
    ],
)


def _p1n7a(X, Y):
    return krivulja_omejena(X, Y, lambda x: 4 - x, -2, 6, -2, 6, MODRA)


def _p1n7b(X, Y):
    return krivulja_omejena(X, Y, lambda x: 4 - x * x, -3, 3, -3, 5, MODRA)


def _p1n7c(X, Y):
    return parametricna(X, Y, lambda t: 2 * math.cos(t), lambda t: 2 * math.sin(t), 0, 2 * math.pi)


def _p1n7d(X, Y):
    return (crta(X, Y, -4, -4, 4, 4, RDECA, True) + crta(X, Y, -4, 4, 4, -4, RDECA, True)
            + parametricna(X, Y, lambda t: 2 * math.cosh(t), lambda t: 2 * math.sinh(t), -1.4, 1.4)
            + parametricna(X, Y, lambda t: -2 * math.cosh(t), lambda t: 2 * math.sinh(t), -1.4, 1.4))


p1n7 = naloga(
    "7", ["funkcije", "stoznice"], 8,
    r"V koordinatne sisteme narišite množice točk, ki ustrezajo pogojem:"
    r"<br>a) \(x + y = 4\) &nbsp; b) \(x^2 + y = 4\) &nbsp; c) \(x^2 + y^2 = 4\) &nbsp; d) \(x^2 - y^2 = 4\)",
    r"a) premica, b) parabola, c) krožnica, d) hiperbola",
    [
        ("!a)  premica y = −x + 4", "Seka osi v točkah (4, 0) in (0, 4)."),
        ("@slika", mreza((-2, 6), (-2, 6), _p1n7a, sirina=190)),
        ("!b)  parabola y = 4 − x<sup>2</sup>", "Teme T(0, 4), ničli ±2."),
        ("@slika", mreza((-3, 3), (-3, 5), _p1n7b, sirina=170)),
        ("!c)  krožnica s središčem (0, 0) in polmerom 2", ""),
        ("@slika", mreza((-3, 3), (-3, 3), _p1n7c, sirina=170)),
        ("!d)  enakoosna hiperbola s temenoma (±2, 0)", "Asimptoti sta premici y = x in y = −x (rdeče)."),
        ("@slika", mreza((-5, 5), (-4, 4), _p1n7d, sirina=230)),
    ],
)

p1n8 = naloga(
    "8", "funkcije", 8,
    r"Rešite enačbo \(\sin(\pi - x) + \cos^2 x = 1\).",
    r"\(x = k\pi\) in \(x = \frac{\pi}{2} + 2k\pi\), \(k \in \mathbb{Z}\)",
    [
        ("sin(π − x) = sin x", ""),
        ("sin x + 1 − sin<sup>2</sup> x = 1  ⇒  sin x (1 − sin x) = 0", "cos² x = 1 − sin² x."),
        ("sin x = 0  ali  sin x = 1", ""),
        ("!x = kπ  ali  x = " + U("π", "2") + " + 2kπ,  k ∈ ℤ", ""),
    ],
)

p1n9 = naloga(
    "9", "geometrijski_liki_telesa", 6,
    r"Osnovna ploskev pokončne prizme je romb z diagonalama \(e = 18\ \mathrm{cm}\) in \(f = 24\ \mathrm{cm}\). Diagonala stranske ploskve meri \(39\ \mathrm{cm}\). Izračunajte površino prizme.",
    r"\(P = 2592\ \mathrm{cm^2}\)",
    [
        ("a = " + K("9<sup>2</sup> + 12<sup>2</sup>") + " = 15 cm", "Diagonali romba se razpolavljata pod pravim kotom."),
        ("v = " + K("39<sup>2</sup> − 15<sup>2</sup>") + " = 36 cm", "Stranska ploskev je pravokotnik a × v."),
        ("P = 2 · " + U("e · f", "2") + " + 4av = 432 + 2160", ""),
        ("!P = 2592 cm<sup>2</sup>", ""),
    ],
)


def _p1n10(X, Y):
    T = [(0, 0), (7, 0), (3, 3), (0, 3)]
    pts = " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in T)
    return (f'<polygon points="{pts}" fill="none" stroke="{MODRA}" stroke-width="1.6"/>'
            + tocka(X, Y, 0, 0, "A", -12, 14) + tocka(X, Y, 7, 0, "B", 4, 14) + tocka(X, Y, 3, 3, "C", 4, -5) + tocka(X, Y, 0, 3, "D", -14, -5))


p1n10 = naloga(
    "10", "vektorji_ravnina_prostor", 7,
    r"Točke \(A(0, 0)\), \(B(7, 0)\), \(C(3, 3)\) in \(D(0, 3)\) so oglišča trapeza. Narišite ga v dani koordinatni sistem. Izračunajte dolžino stranice \(b = |BC|\), skalarni produkt \(\overrightarrow{AB} \cdot \overrightarrow{AC}\) in velikost kota \(\beta = \angle ABC\). Dolžino stranice in skalarni produkt izračunajte natančno, kot \(\beta\) pa zapišite zaokroženo na minute.",
    r"\(b = 5\), \(\overrightarrow{AB} \cdot \overrightarrow{AC} = 21\), \(\beta \approx 36^\circ 52'\)",
    [
        ("@slika", mreza((-1, 8), (-1, 4), _p1n10, sirina=260)),
        ("!b = " + K("(3 − 7)<sup>2</sup> + 3<sup>2</sup>") + " = 5", ""),
        ("!AB · AC = (7, 0) · (3, 3) = 21", ""),
        ("cos β = " + U("BA · BC", "|BA| |BC|") + " = " + U("(−7, 0) · (−4, 3)", "7 · 5") + " = " + U("28", "35") + " = 0,8", ""),
        ("!β ≈ 36°52′", ""),
    ],
)


def _p1n11f(X, Y):
    return krivulja_omejena(X, Y, lambda x: math.log(x, 4), 0.02, 6, -3, 3, MODRA) + tocka(X, Y, 1, 0, "", 0, 0) + tocka(X, Y, 4, 1, "y = f(x)", -20, -8)


def _p1n11(X, Y):
    L = lambda x: math.log(x, 4)
    return (crta(X, Y, -2, -3, -2, 3, RDECA, True)
            + krivulja_omejena(X, Y, L, 0.02, 6, -3, 3, MODRA) + krivulja_omejena(X, Y, lambda x: L(x + 2), -1.98, 6, -3, 3, RDECA)
            + krivulja_omejena(X, Y, lambda x: L(x) - 1, 0.02, 6, -3, 3, ZELENA)
            + tocka(X, Y, 4, 1, "f", 4, -6) + tocka(X, Y, 2, 1, "g", -12, -6) + tocka(X, Y, 4, 0, "h", 4, 14))


p1n11 = naloga(
    "11", "funkcije", 6,
    r"V koordinatnem sistemu je narisan graf logaritemske funkcije \(f(x) = \log_a x\). Zapišite osnovo tega logaritma. V isti koordinatni sistem narišite še grafa funkcij \(g(x) = \log_a(x + 2)\) in \(h(x) = \log_a x - 1\). Grafa nedvoumno označite."
    + mreza((-3, 6), (-3, 3), _p1n11f, sirina=280),
    r"\(a = 4\)",
    [
        ("f(4) = 1  ⇒  log<sub>a</sub> 4 = 1", "S slike preberemo točko (4, 1)."),
        ("!a = 4", ""),
        (None, "Graf g dobimo s premikom grafa f za 2 v levo; navpična asimptota je x = −2. Graf h dobimo s premikom za 1 navzdol; asimptota ostane x = 0."),
        ("@slika", mreza((-3, 6), (-3, 3), _p1n11, sirina=280)),
        (None, "Modra je f, rdeča g, zelena h."),
    ],
)

p1n12 = naloga(
    "12", "integralski_racun", 6,
    r"Izračunajte pozitivno realno število \(a\) tako, da bo ploščina lika, ki ga oklepa graf funkcije \(f(x) = a\sin x\) z osjo \(x\) na intervalu \(\left[0, \frac{\pi}{3}\right]\), enaka 2.",
    r"\(a = 4\)",
    [
        (INT("π/3", "0") + "a sin x dx = [−a cos x]<sub>0</sub><sup>π/3</sup> = −a · " + U("1", "2") + " + a = " + U("a", "2"), ""),
        (U("a", "2") + " = 2", ""),
        ("!a = 4", ""),
    ],
)

POLA1 = [p1n1, p1n2, p1n3, p1n4, p1n5, p1n6, p1n7, p1n8, p1n9, p1n10, p1n11, p1n12]

# =================================================================== IZPITNA POLA 2 (višja raven, tri obvezne naloge)
vr2n1 = naloga(
    "1", ["vektorji_ravnina_prostor", "algebrski_izrazi_enacbe_neenacbe"], 15,
    r"Dana sta vektorja \(\vec{a} = (x, x + 1, -6)\) in \(\vec{b} = (2x^2 + 10x + 11, x - 2, 1)\)."
    r"<br>a) Izračunajte kot med vektorjema \(\vec{a}\) in \(\vec{b}\), če je \(x = -1\). (4 točke)"
    r"<br>b) Poiščite vsa realna števila \(x\), za katera sta \(\vec{a}\) in \(\vec{b}\) pravokotna. (5 točk)"
    r"<br>c) Za katera realna števila \(x\) je \(|\vec{a}| = 7\)? (3 točke)"
    r"<br>d) Za katero realno število \(x\) je dolžina vektorja \(\vec{a}\) najmanjša? Kolikšna je ta najmanjša dolžina? (3 točke)",
    r"a) \(\varphi \approx 109{,}84^\circ\) &nbsp; b) \(x \in \{-4, -2, \frac{1}{2}\}\) &nbsp; c) \(x = -3\) ali \(x = 2\) &nbsp; d) \(x = -\frac{1}{2}\), \(|\vec{a}| = \frac{\sqrt{146}}{2} \approx 6{,}04\)",
    [
        "## a)",
        ("<b>a</b> = (−1, 0, −6),  <b>b</b> = (3, −3, 1)", ""),
        ("<b>a</b> · <b>b</b> = −3 + 0 − 6 = −9,  |<b>a</b>| = " + K("37") + ",  |<b>b</b>| = " + K("19"), ""),
        ("cos φ = " + U("−9", K("37") + " · " + K("19")) + " ≈ −0,3394", ""),
        ("!φ ≈ 109,84° = 109°51′", ""),
        "## b)",
        ("<b>a</b> · <b>b</b> = x(2x<sup>2</sup> + 10x + 11) + (x + 1)(x − 2) − 6 = 0", "Vektorja sta pravokotna, ko je skalarni produkt 0."),
        ("2x<sup>3</sup> + 11x<sup>2</sup> + 10x − 8 = 0", ""),
        ("(x + 2)(2x<sup>2</sup> + 7x − 4) = (x + 2)(x + 4)(2x − 1) = 0", "Ničlo −2 najdemo s Hornerjevim algoritmom med delitelji prostega člena."),
        ("!x<sub>1</sub> = −2,  x<sub>2</sub> = −4,  x<sub>3</sub> = " + U("1", "2"), ""),
        "## c)",
        ("x<sup>2</sup> + (x + 1)<sup>2</sup> + 36 = 49  ⇒  x<sup>2</sup> + x − 6 = 0", ""),
        ("!x<sub>1</sub> = −3,  x<sub>2</sub> = 2", ""),
        "## d)",
        ("|<b>a</b>|<sup>2</sup> = 2x<sup>2</sup> + 2x + 37", "Dolžina je najmanjša, ko je najmanjši njen kvadrat: teme parabole."),
        ("!x = −" + U("2", "4") + " = −" + U("1", "2"), ""),
        ("!|<b>a</b>|<sub>min</sub> = " + K(U("73", "2")) + " = " + U(K("146"), "2") + " ≈ 6,04", ""),
    ],
)


def _vr2(X, Y):
    f = lambda x: math.exp(2 * x) - 4 * x
    pts = [(i / 40, f(i / 40)) for i in range(41)] + [(1, 0), (0, 0)]
    pot = "M " + " L ".join(f"{X(x):.1f} {Y(y):.1f}" for x, y in pts) + " Z"
    return (f'<path d="{pot}" fill="currentColor" fill-opacity="0.2" stroke="none"/>' + crta(X, Y, 1, -1, 1, 8, RDECA, True)
            + krivulja_omejena(X, Y, f, -2, 1.5, -1, 8, MODRA) + tocka(X, Y, math.log(2) / 2, 2 - 2 * math.log(2), "T", 4, 14))


vr2n2 = naloga(
    "2", ["diferencialni_racun", "integralski_racun", "funkcije"], 12,
    r"Dana je funkcija \(f(x) = \mathrm{e}^{2x} - 4x\)."
    r"<br>a) Izračunajte koordinati stacionarne točke funkcije \(f\). Rezultat naj bo točen. (4 točke)"
    r"<br>b) Izračunajte ploščino lika, ki ga oklepajo graf funkcije, koordinatni osi in premica \(x = 1\). (3 točke)"
    r"<br>c) Izračunajte kot med grafom funkcije in osjo \(y\). (2 točki)"
    r"<br>d) Dokažite, da se premica \(y + 4x - 5 = 0\) in graf funkcije sekata v točki z absciso \(x = \dfrac{\log 5}{\log \mathrm{e}^2}\). (3 točke)",
    r"a) \(T\left(\frac{\ln 2}{2}, 2 - 2\ln 2\right)\) &nbsp; b) \(S = \frac{\mathrm{e}^2}{2} - \frac{5}{2}\) &nbsp; c) \(\varphi \approx 26{,}6^\circ\)",
    [
        "## a)",
        ("f′(x) = 2e<sup>2x</sup> − 4 = 0  ⇒  e<sup>2x</sup> = 2  ⇒  x = " + U("ln 2", "2"), ""),
        ("f(" + U("ln 2", "2") + ") = 2 − 2 ln 2", ""),
        ("!T(" + U("ln 2", "2") + ", 2 − 2 ln 2)", ""),
        "## b)",
        ("@slika", mreza((-2, 2), (-1, 8), _vr2, sirina=150)),
        ("S = " + INT("1", "0") + "(e<sup>2x</sup> − 4x) dx = [" + U("1", "2") + "e<sup>2x</sup> − 2x<sup>2</sup>]<sub>0</sub><sup>1</sup> = " + U("e<sup>2</sup>", "2") + " − 2 − " + U("1", "2"), "Funkcija je na [0, 1] pozitivna (najmanjša vrednost je 2 − 2 ln 2 > 0)."),
        ("!S = " + U("e<sup>2</sup>", "2") + " − " + U("5", "2") + " ≈ 1,19", ""),
        "## c)",
        ("k = f′(0) = −2", "Graf seka os y v točki (0, 1)."),
        ("!φ = 90° − arctan 2 ≈ 26,6°", "Kot tangente z osjo x je arctan 2; z osjo y oklepa komplementarni kot."),
        "## d)",
        ("e<sup>2x</sup> − 4x = 5 − 4x  ⇒  e<sup>2x</sup> = 5", "Izenačimo f(x) z y = 5 − 4x."),
        ("log e<sup>2x</sup> = log 5  ⇒  x · log e<sup>2</sup> = log 5", "Logaritmiramo z desetiškim logaritmom."),
        ("!x = " + U("log 5", "log e<sup>2</sup>"), ""),
    ],
)


def _vr3(X, Y):
    T = [(0, -2), (4, -2), (4, 0), (0, 0)]
    pts = " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in T)
    return (f'<polygon points="{pts}" fill="none" stroke="currentColor" stroke-width="1.4"/>'
            + parametricna(X, Y, lambda t: 2 + 2 * math.cos(t), lambda t: -1 + math.sin(t), 0, 2 * math.pi)
            + parametricna(X, Y, lambda t: 2 + math.sqrt(8) * math.cos(t), lambda t: -1 + math.sqrt(2) * math.sin(t), 0, 2 * math.pi, RDECA)
            + tocka(X, Y, 2 - math.sqrt(3), -1, "F₁", -6, 14) + tocka(X, Y, 2 + math.sqrt(3), -1, "F₂", -6, 14))


vr2n3 = naloga(
    "3", "stoznice", 13,
    r"Točke \(A(0, -2)\), \(B(4, -2)\), \(C(4, 0)\) in \(D(0, 0)\) so oglišča pravokotnika."
    r"<br>a) Zapišite enačbo elipse, ki je včrtana danemu štirikotniku in ima osi vzporedni koordinatnima osema. Zapišite gorišči te elipse. (4 točke)"
    r"<br>b) Zapišite enačbo elipse, ki je očrtana danemu štirikotniku in ima osi vzporedni koordinatnima osema ter poteka skozi točko \(T(2, \sqrt{2} - 1)\). (4 točke)"
    r"<br>c) Izračunajte točki na elipsi \((x - 2)^2 + 4(y + 1)^2 = 4\), v katerih je tangenta vzporedna premici \(\sqrt{3}x - 2y + 4 = 0\). (5 točk)",
    r"a) \(\frac{(x - 2)^2}{4} + (y + 1)^2 = 1\), \(F_{1,2}(2 \mp \sqrt{3}, -1)\) &nbsp; b) \(\frac{(x - 2)^2}{8} + \frac{(y + 1)^2}{2} = 1\) &nbsp; c) \(T_1\left(2 - \sqrt{3}, -\frac{1}{2}\right)\), \(T_2\left(2 + \sqrt{3}, -\frac{3}{2}\right)\)",
    [
        "## a)",
        ("središče S(2, −1),  a = 2,  b = 1", "Včrtana elipsa se dotika vseh štirih stranic pravokotnika 4 × 2."),
        ("!" + U("(x − 2)<sup>2</sup>", "4") + " + (y + 1)<sup>2</sup> = 1", ""),
        ("e = " + K("a<sup>2</sup> − b<sup>2</sup>") + " = " + K("3"), ""),
        ("!F<sub>1</sub>(2 − " + K("3") + ", −1),  F<sub>2</sub>(2 + " + K("3") + ", −1)", ""),
        ("@slika", mreza((-1, 5), (-3, 1), _vr3, sirina=280)),
        "## b)",
        ("T(2, " + K("2") + " − 1) je zgornje teme:  b = " + K("2"), "T leži na navpični osi skozi središče S(2, −1)."),
        (U("(0 − 2)<sup>2</sup>", "a<sup>2</sup>") + " + " + U("(0 + 1)<sup>2</sup>", "2") + " = 1  ⇒  a<sup>2</sup> = 8", "Elipsa poteka skozi oglišče D(0, 0)."),
        ("!" + U("(x − 2)<sup>2</sup>", "8") + " + " + U("(y + 1)<sup>2</sup>", "2") + " = 1", "Rdeča elipsa na sliki."),
        "## c)",
        ("k<sub>t</sub> = " + U(K("3"), "2"), "Smerni koeficient dane premice."),
        ("2(x − 2) + 8(y + 1)y′ = 0  ⇒  y′ = −" + U("x − 2", "4(y + 1)"), "Odvajamo implicitno."),
        ("−" + U("x − 2", "4(y + 1)") + " = " + U(K("3"), "2") + "  ⇒  x − 2 = −2" + K("3") + "(y + 1)", ""),
        ("12(y + 1)<sup>2</sup> + 4(y + 1)<sup>2</sup> = 4  ⇒  (y + 1)<sup>2</sup> = " + U("1", "4"), "Vstavimo v enačbo elipse."),
        ("!T<sub>1</sub>(2 − " + K("3") + ", −" + U("1", "2") + "),  T<sub>2</sub>(2 + " + K("3") + ", −" + U("3", "2") + ")", ""),
    ],
)

POLE = [
    ("osnovna", 1, POLA1),
    ("visja", 1, POLA1),
    ("visja", 2, [vr2n1, vr2n2, vr2n3]),
]
