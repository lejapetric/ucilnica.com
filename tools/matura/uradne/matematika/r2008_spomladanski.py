# Spomladanski rok 2008, prave pole RIC: M081-401-1-1 (osnovna), M081-402-1-1 in M081-402-1-2 (višja)
# Stara oblika mature: obe ravni imata enako izpitno polo 1 (12 nalog, 80 točk), višja raven še polo 2 (3 obvezne naloge, 40 točk).
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M081-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, naloga, mreza, krivulja, parametricna, tocka, MODRA, RDECA
from slike import crta, krivulja_omejena, poligon

LETO, ROK = 2008, "spomladanski"
RIC = {
    "osnovna1": "https://www.ric.si/mma/m081-401-1-1/2008102208460856/?m=1224657968",
    "visja1": "https://www.ric.si/mma/m081-402-1-1/2008102208500174/?m=1224658201",
    "visja2": "https://www.ric.si/mma/m081-402-1-2/2008102208502846/?m=1224658229",
    "ocenjevanje": "https://www.ric.si/mma/m081-401-1-3/2008102208493007/?m=1224658170",
}
NAVODILO = {("visja", 2): "90 minut, 3 strukturirane naloge, 40 točk. Vse naloge so obvezne. Računalo je dovoljeno."}
FUN = "/views/matematika/snov/funkcije/"

# =================================================================== IZPITNA POLA 1 (obe ravni)
p1n1 = naloga(
    "1", "mnozice", 7,
    r"Naj bo \(A\) množica vseh praštevil, manjših od 20, \(B\) množica vseh deliteljev števila 12 in \(C\) množica vseh večkratnikov števila 3, manjših od 20. Zapišite množice \(A\), \(B\), \(C\), \(A \cap B\) in \(B \cup C\).",
    r"\(A = \{2, 3, 5, 7, 11, 13, 17, 19\}\), \(B = \{1, 2, 3, 4, 6, 12\}\), \(C = \{3, 6, 9, 12, 15, 18\}\), \(A \cap B = \{2, 3\}\), \(B \cup C = \{1, 2, 3, 4, 6, 9, 12, 15, 18\}\)",
    [
        ("!A = {2, 3, 5, 7, 11, 13, 17, 19}", ""),
        ("!B = {1, 2, 3, 4, 6, 12}", ""),
        ("!C = {3, 6, 9, 12, 15, 18}", "Gledamo naravne večkratnike; navodila priznajo tudi zapis v celih številih."),
        ("!A ∩ B = {2, 3}", "Praštevili, ki delita 12."),
        ("!B ∪ C = {1, 2, 3, 4, 6, 9, 12, 15, 18}", ""),
    ],
)

p1n2 = naloga(
    "2", "funkcije", 6,
    r"Izračunajte vse ničle funkcije \(f(x) = \tan x - 1\) in presečišče njenega grafa z ordinatno osjo.",
    r"\(x = \frac{\pi}{4} + k\pi\), \(k \in \mathbb{Z}\); \(T(0, -1)\)",
    [
        ("tan x − 1 = 0  ⇒  tan x = 1", ""),
        ("!x = " + U("π", "4") + " + kπ,  k ∈ ℤ", "Tangens ima periodo π."),
        ("!f(0) = tan 0 − 1 = −1:  T(0, −1)", ""),
    ],
)

p1n3 = naloga(
    "3", "funkcije", 7,
    r"Zapišite enačbo kvadratne funkcije, ki ima za \(x = 1\) ekstremno vrednost 4 in ničlo \(x_1 = 3\).",
    r"\(f(x) = -x^2 + 2x + 3\)",
    [
        ("f(x) = a(x − 1)<sup>2</sup> + 4", "Temenska oblika s temenom T(1, 4)."),
        ("f(3) = 4a + 4 = 0  ⇒  a = −1", ""),
        ("!f(x) = −(x − 1)<sup>2</sup> + 4 = −x<sup>2</sup> + 2x + 3", "Enako je f(x) = −(x − 3)(x + 1); druga ničla je simetrična glede na x = 1."),
    ],
)

p1n4 = naloga(
    "4", "algebrski_izrazi_enacbe_neenacbe", 6,
    r"Lastovke so odletele na jug v treh jatah. Število ptic v posameznih jatah je v razmerju \(3 : 10 : 17\). V največji jati je 72 ptic več kakor v obeh manjših jatah skupaj. Koliko lastovk je v vsaki posamezni jati?",
    r"54, 180 in 306 lastovk",
    [
        ("x = 3k,  y = 10k,  z = 17k", ""),
        ("3k + 10k + 72 = 17k  ⇒  4k = 72  ⇒  k = 18", ""),
        ("!54, 180 in 306 lastovk", ""),
    ],
)

p1n5 = naloga(
    "5", "integralski_racun", 6,
    r"Izračunajte točno vrednost določenega integrala \(\displaystyle\int_0^{\pi/2} (\sin x + 3\cos x - x)\,dx\).",
    r"\(4 - \dfrac{\pi^2}{8}\)",
    [
        (INT("π/2", "0") + "(sin x + 3 cos x − x) dx = [−cos x + 3 sin x − " + U("x<sup>2</sup>", "2") + "]<sub>0</sub><sup>π/2</sup>", ""),
        ("= (0 + 3 − " + U("π<sup>2</sup>", "8") + ") − (−1 + 0 − 0)", ""),
        ("!= 4 − " + U("π<sup>2</sup>", "8"), ""),
    ],
)

p1n6 = naloga(
    "6", "algebrski_izrazi_enacbe_neenacbe", 6,
    r"Rešite enačbo \(2x + 3 = \sqrt{x + 3}\).",
    r"\(x = -\frac{3}{4}\)",
    [
        ("4x<sup>2</sup> + 12x + 9 = x + 3", "Kvadriramo obe strani."),
        ("4x<sup>2</sup> + 11x + 6 = 0  ⇒  x = " + U("−11 ± 5", "8"), ""),
        ("x<sub>1</sub> = −" + U("3", "4") + ",  x<sub>2</sub> = −2", ""),
        ("!x = −" + U("3", "4"), "Preizkus: pri x = −2 je leva stran −1, desna 1, zato ta rešitev ne ustreza (nastala je s kvadriranjem)."),
    ],
)

p1n7 = naloga(
    "7", "funkcije", 7,
    r"Preverite, da je število 2 dvojna ničla polinoma \(p(x) = x^4 - 2x^3 + 6x^2 - 32x + 40\). Poiščite še preostali dve (kompleksni) ničli.",
    r"\(x_{3,4} = -1 \pm 3\mathrm{i}\)",
    [
        ("p(2) = 16 − 16 + 24 − 64 + 40 = 0", ""),
        ("p(x) = (x − 2)(x<sup>3</sup> + 6x − 20),  2<sup>3</sup> + 12 − 20 = 0", "Število 2 je ničla tudi količnika, torej je dvojna ničla."),
        ("p(x) = (x − 2)<sup>2</sup>(x<sup>2</sup> + 2x + 10)", ""),
        ("x<sup>2</sup> + 2x + 10 = 0  ⇒  x = " + U("−2 ± " + K("−36"), "2") + " = " + U("−2 ± 6i", "2"), ""),
        ("!x<sub>3,4</sub> = −1 ± 3i", ""),
    ],
)


def _p1n8(X, Y):
    return (parametricna(X, Y, lambda t: 5 * math.cos(t), lambda t: 2 * math.sin(t), 0, 2 * math.pi)
            + tocka(X, Y, -5, 0, "A", -4, 14) + tocka(X, Y, 5, 0, "B", 2, 14) + tocka(X, Y, 0, -2, "C", 5, 14) + tocka(X, Y, 0, 2, "D", 6, -6))


def _p1n8r(X, Y):
    return (parametricna(X, Y, lambda t: 5 * math.cos(t), lambda t: 2 * math.sin(t), 0, 2 * math.pi)
            + parametricna(X, Y, lambda t: 5 + 5 * math.cos(t), lambda t: 5 * math.sin(t), 0, 2 * math.pi, RDECA)
            + tocka(X, Y, -math.sqrt(21), 0, "F₁", -6, 14) + tocka(X, Y, math.sqrt(21), 0, "F₂", -18, 14) + tocka(X, Y, 5, 0, "B", 4, -5))


p1n8 = naloga(
    "8", "stoznice", 8,
    r"Slika prikazuje elipso s temeni \(A(-5, 0)\), \(B(5, 0)\), \(C(0, -2)\) in \(D(0, 2)\). Zapišite točne koordinate gorišč te elipse. Zapišite tudi enačbo krožnice, ki ima središče v točki \(B\) in poteka skozi izhodišče koordinatnega sistema."
    + mreza((-6, 6), (-3, 3), _p1n8, sirina=300),
    r"\(F_{1,2}(\pm\sqrt{21}, 0)\); \((x - 5)^2 + y^2 = 25\)",
    [
        ("a = 5,  b = 2", "Polosi preberemo iz temen."),
        ("e<sup>2</sup> = a<sup>2</sup> − b<sup>2</sup> = 25 − 4 = 21  ⇒  e = " + K("21"), ""),
        ("!F<sub>1</sub>(−" + K("21") + ", 0),  F<sub>2</sub>(" + K("21") + ", 0)", ""),
        ("r = |BO| = 5", ""),
        ("!(x − 5)<sup>2</sup> + y<sup>2</sup> = 25", ""),
        ("@slika", mreza((-6, 11), (-6, 6), _p1n8r, sirina=340)),
    ],
)

p1n9 = naloga(
    "9", "geometrijski_liki_telesa", 6,
    r"Diagonali pravokotnika \(ABCD\) se sekata v točki \(S\). Stranica \(|AB| = a = 10\ \mathrm{cm}\), kot \(\angle BSC = \varphi = 40^\circ\). Izračunajte obseg pravokotnika. Rezultat zaokrožite na tri mesta. Narišite skico.",
    r"\(o \approx 27{,}3\ \mathrm{cm}\)",
    [
        ("@slika", poligon([(20, 100), (220, 100), (220, 27), (20, 27)], [(6, 112, "A"), (224, 112, "B"), (224, 24, "C"), (6, 24, "D"), (116, 116, "a"), (226, 66, "b"), (140, 68, "φ"), (114, 58, "S")],
                           sirina=245, visina=125, crtkano=[(20, 100, 220, 27), (220, 100, 20, 27)])),
        ("∠SBC = " + U("180° − 40°", "2") + " = 70°  ⇒  ∠BAC = 20°", "Trikotnik BSC je enakokrak, ker se diagonali razpolavljata in sta enako dolgi."),
        ("b = a tan 20° ≈ 3,640 cm", "Pravokotni trikotnik ABC."),
        ("!o = 2(a + b) ≈ 27,3 cm", ""),
    ],
)

p1n10 = naloga(
    "10", "funkcije", 6,
    r"Izračunajte osnovo \(a\) logaritemske funkcije \(f(x) = \log_a x\), katere graf poteka skozi točko \(A\left(\dfrac{1}{8}, -\dfrac{3}{2}\right)\).",
    r"\(a = 4\)",
    [
        ("log<sub>a</sub> " + U("1", "8") + " = −" + U("3", "2") + "  ⇒  a<sup>−3/2</sup> = " + U("1", "8"), "Definicija logaritma."),
        ("a<sup>3/2</sup> = 8  ⇒  a = 8<sup>2/3</sup>", ""),
        ("!a = 4", ""),
    ],
)

p1n11 = naloga(
    "11", "verjetnostni_racun", 7,
    r"Iz skupine 7 fantov in 5 deklet naključno izberemo 4 osebe. Izračunajte verjetnost dogodka \(A\), da bodo izbrani trije fantje in eno dekle.",
    r"\(P(A) = \frac{35}{99} \approx 0{,}35\)",
    [
        ("n = (<sup>12</sup><sub>4</sub>) = " + U("12 · 11 · 10 · 9", "4 · 3 · 2 · 1") + " = 495", "Vse izbire štirih oseb."),
        ("m = (<sup>7</sup><sub>3</sub>) · (<sup>5</sup><sub>1</sub>) = 35 · 5 = 175", "Tri fante izberemo izmed sedmih, eno dekle izmed petih."),
        ("!P(A) = " + U("175", "495") + " = " + U("35", "99") + " ≈ 0,35", ""),
    ],
)

p1n12 = naloga(
    "12", "zaporedja_vrste", 8,
    r"Peti člen geometrijskega zaporedja je osemkratnik drugega člena, produkt drugega in četrtega člena pa je 144. Izračunajte prvi člen \(a_1\) in količnik \(q\).",
    r"\(q = 2\), \(a_1 = \pm 3\)",
    [
        ("a<sub>1</sub>q<sup>4</sup> = 8a<sub>1</sub>q  ⇒  q<sup>3</sup> = 8", ""),
        ("!q = 2", ""),
        ("a<sub>1</sub>q · a<sub>1</sub>q<sup>3</sup> = a<sub>1</sub><sup>2</sup>q<sup>4</sup> = 16a<sub>1</sub><sup>2</sup> = 144", ""),
        ("!a<sub>1</sub> = 3  ali  a<sub>1</sub> = −3", "Obe zaporedji (3, 6, 12, … in −3, −6, −12, …) ustrezata pogojema."),
    ],
)

POLA1 = [p1n1, p1n2, p1n3, p1n4, p1n5, p1n6, p1n7, p1n8, p1n9, p1n10, p1n11, p1n12]


# =================================================================== IZPITNA POLA 2 (višja raven, tri obvezne naloge)
def _p(x):
    return -x ** 3 / 18 + x * x / 2


def _vr1(X, Y):
    pts = [(3 * i / 40, _p(3 * i / 40)) for i in range(41)] + [(3 - 3 * i / 40, 3 - 3 * i / 40) for i in range(41)]
    pts2 = [(3 + 3 * i / 40, _p(3 + 3 * i / 40)) for i in range(41)] + [(6 - 3 * i / 40, 6 - 3 * i / 40) for i in range(41)]
    pot = lambda P: "M " + " L ".join(f"{X(x):.1f} {Y(y):.1f}" for x, y in P) + " Z"
    return (f'<path d="{pot(pts)}" fill="currentColor" fill-opacity="0.2" stroke="none"/><path d="{pot(pts2)}" fill="currentColor" fill-opacity="0.2" stroke="none"/>'
            + krivulja_omejena(X, Y, _p, -2, 10, -2, 8, MODRA) + krivulja(X, Y, lambda x: x, -2, 8, RDECA)
            + tocka(X, Y, 6, 6, "T₂(6, 6)", 6, -4) + tocka(X, Y, 9, 0, "9", 2, 14) + tocka(X, Y, 3, 3, "", 0, 0))


vr2n1 = naloga(
    "1", ["funkcije", "diferencialni_racun", "integralski_racun"], 15,
    r"Dan je polinom \(p(x) = -\dfrac{x^3}{18} + \dfrac{x^2}{2}\)."
    r"<br>a) Izračunajte ničle in ekstrema ter narišite graf polinoma. (5 točk)"
    r"<br>b) Simetrala lihih kvadrantov omejuje z grafom polinoma \(p\) dva lika. Dokažite, da sta njuni ploščini enaki. (6 točk)"
    r"<br>c) Naj bo \(T(x, y)\), \(0 < x < 9\), točka na grafu polinoma \(p\) in \(T'\) pravokotna projekcija točke \(T\) na abscisno os. Izračunajte absciso tiste točke \(T\), pri kateri je ploščina trikotnika \(OT'T\) največja. \(O\) je izhodišče koordinatnega sistema. (4 točke)",
    r"a) ničli 0 (dvojna) in 9; \(T_1(0, 0)\) minimum, \(T_2(6, 6)\) maksimum &nbsp; b) \(S_1 = S_2 = \frac{9}{8}\) &nbsp; c) \(x = \frac{27}{4}\)",
    [
        "## a)",
        ("p(x) = " + U("x<sup>2</sup>", "18") + "(9 − x)", ""),
        ("!ničli: x = 0 (dvojna),  x = 9", ""),
        ("p′(x) = −" + U("x<sup>2</sup>", "6") + " + x = " + U("x(6 − x)", "6") + " = 0", ""),
        ("!T<sub>1</sub>(0, 0) minimum,  T<sub>2</sub>(6, 6) maksimum", ""),
        ("@slika", mreza((-2, 10), (-2, 8), _vr1, sirina=320)),
        "## b)",
        ("−" + U("x<sup>3</sup>", "18") + " + " + U("x<sup>2</sup>", "2") + " = x  ⇒  x(x<sup>2</sup> − 9x + 18) = 0  ⇒  x ∈ {0, 3, 6}", "Simetrala lihih kvadrantov je premica y = x."),
        ("S<sub>1</sub> = " + INT("3", "0") + "(" + U("x<sup>3</sup>", "18") + " − " + U("x<sup>2</sup>", "2") + " + x) dx = [" + U("x<sup>4</sup>", "72") + " − " + U("x<sup>3</sup>", "6") + " + " + U("x<sup>2</sup>", "2") + "]<sub>0</sub><sup>3</sup> = " + U("9", "8"), "Na [0, 3] leži premica nad grafom."),
        ("S<sub>2</sub> = " + INT("6", "3") + "(−" + U("x<sup>3</sup>", "18") + " + " + U("x<sup>2</sup>", "2") + " − x) dx = −(0 − " + U("9", "8") + ") = " + U("9", "8"), "Na [3, 6] leži graf nad premico."),
        ("!S<sub>1</sub> = S<sub>2</sub> = " + U("9", "8"), ""),
        "## c)",
        ("S(x) = " + U("x · p(x)", "2") + " = " + U("1", "2") + "(−" + U("x<sup>4</sup>", "18") + " + " + U("x<sup>3</sup>", "2") + ")", "Pravokotni trikotnik s katetama x in p(x)."),
        ("S′(x) = " + U("1", "2") + "(−" + U("2x<sup>3</sup>", "9") + " + " + U("3x<sup>2</sup>", "2") + ") = 0  ⇒  x = " + U("27", "4"), ""),
        ("!x = " + U("27", "4"), "Odvod pri x = 27/4 spremeni predznak s + na −, zato je to maksimum."),
    ],
)


def _vr2(X, Y):
    return (parametricna(X, Y, lambda t: 3 * math.cos(t), lambda t: 3 * math.sin(t), 0, 2 * math.pi)
            + f'<circle cx="{X(3):.1f}" cy="{Y(0):.1f}" r="3.5" fill="white" stroke="currentColor"/>')


vr2n2 = naloga(
    "2", "stevilske_mnozice", 11,
    r"Števili \(z\) in \(w\) sta kompleksni števili."
    r"<br>a) Naj bo \(z = 3 + 2\mathrm{i}\) in \(w = \dfrac{z + 3}{z - 3}\). Izračunajte \(\operatorname{Re} w\) in \(\operatorname{Im} w\). (3 točke)"
    r"<br>b) Naj bo \(z = 3 + y\mathrm{i}\). Izračunajte, za katera realna števila \(y\) je \(\left|\dfrac{z + 3}{z - 3}\right| = \sqrt{5}\). (3 točke)"
    r"<br>c) V kompleksni ravnini ponazorite vsa kompleksna števila \(z = x + y\mathrm{i}\), za katera je \(w = \dfrac{z + 3}{z - 3}\) čisto imaginarno število. (5 točk)",
    r"a) \(\operatorname{Re} w = 1\), \(\operatorname{Im} w = -3\) &nbsp; b) \(y = \pm 3\) &nbsp; c) krožnica \(x^2 + y^2 = 9\) brez točke \((3, 0)\)",
    [
        "## a)",
        ("w = " + U("6 + 2i", "2i") + " = " + U("3 + i", "i") + " = " + U("(3 + i)(−i)", "1") + " = 1 − 3i", ""),
        ("!Re w = 1,  Im w = −3", ""),
        "## b)",
        ("|" + U("6 + yi", "yi") + "| = " + U(K("36 + y<sup>2</sup>"), "|y|") + " = " + K("5"), ""),
        ("36 + y<sup>2</sup> = 5y<sup>2</sup>  ⇒  y<sup>2</sup> = 9", ""),
        ("!y = ±3", ""),
        "## c)",
        ("w = " + U("(x + 3) + yi", "(x − 3) + yi") + " · " + U("(x − 3) − yi", "(x − 3) − yi") + " = " + U("(x<sup>2</sup> + y<sup>2</sup> − 9) − 6yi", "(x − 3)<sup>2</sup> + y<sup>2</sup>"), "Razširimo s konjugirano vrednostjo imenovalca."),
        ("Re w = 0  ⇒  x<sup>2</sup> + y<sup>2</sup> = 9", ""),
        ("!krožnica s središčem v izhodišču in polmerom 3, brez točke (3, 0)", "Pri z = 3 izraz w ni definiran."),
        ("@slika", mreza((-4, 5), (-4, 4), _vr2, sirina=230)),
    ],
)

_piramida = poligon([(30, 140), (120, 145), (90, 20)], [(16, 150, "A"), (122, 160, "B"), (180, 92, "C"), (84, 14, "D")], sirina=210, visina=170,
                    crtkano=[(30, 140, 175, 95)])
_piramida = _piramida.replace("</svg>", '<line x1="120" y1="145" x2="175" y2="95" stroke="currentColor" stroke-width="1.6"/>'
                              '<line x1="90" y1="20" x2="175" y2="95" stroke="currentColor" stroke-width="1.6"/></svg>')

vr2n3 = naloga(
    "3", "vektorji_ravnina_prostor", 14,
    r"Dana je tristrana piramida \(ABCD\)." + _piramida
    + r"a) V trikotniku \(ABC\) s podatki \(\alpha = \angle BAC = 45^\circ\), \(\beta = \angle ABC = 60^\circ\) in polmerom trikotniku očrtane krožnice \(R = 2\ \mathrm{cm}\) je točka \(S\) središče temu trikotniku očrtane krožnice. Izračunajte skalarni produkt \(\overrightarrow{SA} \cdot \overrightarrow{SB}\). (4 točke)"
    r"<br>b) Izrazite vektorja \(\overrightarrow{AB}\) in \(\overrightarrow{CB}\) kot linearno kombinacijo vektorjev \(\overrightarrow{DA} = \vec{a}\), \(\overrightarrow{DB} = \vec{b}\) in \(\overrightarrow{DC} = \vec{c}\). Dokažite, da velja enakost \(\overrightarrow{AB} + \overrightarrow{CD} = \overrightarrow{AD} + \overrightarrow{CB}\). (4 točke)"
    r"<br>c) Naj bo piramida \(ABCD\) enakoroba. Dokažite, da sta nasprotna robova \(AB\) in \(CD\) med seboj pravokotna. (6 točk)",
    r"a) \(\overrightarrow{SA} \cdot \overrightarrow{SB} = -2\sqrt{3}\ \mathrm{cm^2}\) &nbsp; b) \(\overrightarrow{AB} = \vec{b} - \vec{a}\), \(\overrightarrow{CB} = \vec{b} - \vec{c}\)",
    [
        "## a)",
        ("γ = 180° − 45° − 60° = 75°", ""),
        ("∠ASB = 2γ = 150°", "Središčni kot nad tetivo AB je dvakrat večji od obodnega kota γ."),
        ("SA · SB = R · R · cos 150° = 4 · (−" + U(K("3"), "2") + ")", ""),
        ("!SA · SB = −2" + K("3") + " cm<sup>2</sup>", ""),
        "## b)",
        ("!AB = AD + DB = <b>b</b> − <b>a</b>", ""),
        ("!CB = CD + DB = <b>b</b> − <b>c</b>", ""),
        ("AB + CD = (<b>b</b> − <b>a</b>) − <b>c</b>", ""),
        ("AD + CB = −<b>a</b> + (<b>b</b> − <b>c</b>)", ""),
        ("!Obe strani sta enaki −<b>a</b> + <b>b</b> − <b>c</b>.", ""),
        "## c)",
        ("AB · CD = (<b>b</b> − <b>a</b>) · (−<b>c</b>) = −<b>b</b> · <b>c</b> + <b>a</b> · <b>c</b>", "Dovolj je pokazati, da je skalarni produkt enak 0."),
        ("|<b>a</b>| = |<b>b</b>| = |<b>c</b>| = r,  ∠(<b>a</b>, <b>c</b>) = ∠(<b>b</b>, <b>c</b>) = 60°", "Vse stranske ploskve enakorobe piramide so enakostranični trikotniki."),
        ("AB · CD = −r<sup>2</sup> cos 60° + r<sup>2</sup> cos 60° = 0", ""),
        ("!AB ⊥ CD", ""),
    ],
)

POLE = [
    ("osnovna", 1, POLA1),
    ("visja", 1, POLA1),
    ("visja", 2, [vr2n1, vr2n2, vr2n3]),
]
