# Jesenski rok 2014, prave pole RIC: M142-401-1-1 (osnovna), M142-402-1-1 in M142-402-1-2 (višja)
# Stara oblika mature: obe ravni imata enako izpitno polo 1 (12 nalog, 80 točk), višja raven še polo 2 (4 naloge, 40 točk).
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M142-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, BINOM, SISTEM, naloga, mreza, krivulja, parametricna, tocka, MODRA, RDECA
from slike import crta, krivulja_omejena

LETO, ROK = 2014, "jesenski"
RIC = {
}
FUN = "/views/matematika/snov/funkcije/"

# =================================================================== IZPITNA POLA 1 (obe ravni)
p1n1 = naloga(
    "1", "algebrski_izrazi_enacbe_neenacbe", 6,
    r"Števec nekega ulomka je za 1 večji od imenovalca. Če števec pomnožimo z 2, imenovalec pa povečamo za 12, dobimo nov ulomek, ki je enak \(\dfrac{3}{2}\). Poiščite prvotni ulomek.",
    r"\(\dfrac{33}{32}\)",
    [
        ("ulomek " + U("x + 1", "x"), "Imenovalec označimo z x."),
        (U("2(x + 1)", "x + 12") + " = " + U("3", "2"), ""),
        ("4x + 4 = 3x + 36  ⇒  x = 32", "Navzkrižno pomnožimo."),
        ("!" + U("33", "32"), ""),
    ],
)


def _p1n2(X, Y):
    return (crta(X, Y, 6, 0, 0, 3, MODRA) + crta(X, Y, 0, 3, 6, 3, MODRA) + crta(X, Y, 6, 3, 6, 0, MODRA)
            + tocka(X, Y, 6, 0, "A", 5, 14) + tocka(X, Y, 0, 3, "B", -14, -5) + tocka(X, Y, 6, 3, "C", 5, -5))


p1n2 = naloga(
    "2", ["geometrijski_liki_telesa", "vektorji_ravnina_prostor"], 8,
    r"V dani koordinatni sistem narišite točke \(A(6, 0)\), \(B(0, 3)\) in \(C(6, 3)\). Natančno izračunajte obseg in ploščino trikotnika \(ABC\). Na stotinko stopinje natančno izračunajte velikost kota \(\beta = \angle ABC\).",
    r"\(o = 9 + 3\sqrt{5}\), \(S = 9\), \(\beta \approx 26{,}57^\circ\)",
    [
        ("@slika", mreza((-1, 7), (-1, 4), _p1n2, sirina=260)),
        ("a = |BC| = 6,  b = |AC| = 3", "Trikotnik je pravokoten s pravim kotom pri C."),
        ("c = |AB| = " + K("36 + 9") + " = " + K("45") + " = 3" + K("5"), "Pitagorov izrek."),
        ("!o = 9 + 3" + K("5"), ""),
        ("!S = " + U("a · b", "2") + " = 9", ""),
        ("tan β = " + U("b", "a") + " = " + U("1", "2"), ""),
        ("!β ≈ 26,57°", ""),
    ],
)

p1n3 = naloga(
    "3", "funkcije", 7,
    r"Dana je linearna funkcija \(f(x) = (m - 1)x + 2\)."
    r"<br>3.1. Za \(m = \dfrac{3}{2}\) izračunajte ničlo funkcije in presečišče grafa z ordinatno osjo. (4)"
    r"<br>3.2. Izračunajte \(m\), da bo graf funkcije vzporeden premici \(3x - y + 1 = 0\). (3)",
    r"3.1. \(x_0 = -4\), \(N(0, 2)\) &nbsp; 3.2. \(m = 4\)",
    [
        "## 3.1",
        ("f(x) = " + U("1", "2") + "x + 2", ""),
        (U("1", "2") + "x + 2 = 0", ""),
        ("!x<sub>0</sub> = −4,  N(0, 2)", "Presečišče z ordinatno osjo je začetna vrednost f(0) = 2."),
        "## 3.2",
        ("y = 3x + 1  ⇒  k = 3", "Premico zapišemo v eksplicitni obliki."),
        ("m − 1 = 3", "Vzporedni premici imata enaka smerna koeficienta."),
        ("!m = 4", ""),
    ],
    snov=FUN + "linearna_razlaga.html",
)


def _p1n4(X, Y):
    return (crta(X, Y, -4.5, 0, -2, 0, MODRA, debelina=2) + crta(X, Y, -2, 0, 0, 2, MODRA, debelina=2) + crta(X, Y, 0, 2, 1, 2, MODRA, debelina=2)
            + crta(X, Y, 1, 2, 2, 0, MODRA, debelina=2) + crta(X, Y, 2, 0, 4.5, 0, MODRA, debelina=2))


p1n4 = naloga(
    "4", "funkcije", 6,
    r"V koordinatnem sistemu je narisan graf odsekoma linearne funkcije \(f\)."
    + mreza((-4.5, 4.5), (-3.5, 3.5), _p1n4, sirina=300)
    + r"4.1. Izračunajte ploščino trapeza med grafom te funkcije in abscisno osjo. (2)"
    r"<br>4.2. Dopolnite funkcijski predpis funkcije \(f\): \(f(x) = 0\) za \(x < -2\); \(f(x) = \)__ za \(-2 \le x \le 0\); \(f(x) = \)__ za __; \(f(x) = -2x + 4\) za \(1 \le x \le 2\); \(f(x) = \)__ za \(x > 2\). (4)",
    r"4.1. \(S = 5\) &nbsp; 4.2. \(x + 2\); \(2\) za \(0 < x < 1\); \(0\)",
    [
        "## 4.1",
        ("S = " + U("a + c", "2") + " · v = " + U("4 + 1", "2") + " · 2", "Osnovnici trapeza sta 4 (od −2 do 2) in 1 (od 0 do 1), višina je 2."),
        ("!S = 5", ""),
        "## 4.2",
        ("!f(x) = x + 2  za −2 ≤ x ≤ 0", "Premica skozi (−2, 0) in (0, 2)."),
        ("!f(x) = 2  za 0 < x < 1", ""),
        ("!f(x) = 0  za x > 2", ""),
    ],
    snov=FUN + "linearna_razlaga.html",
)

p1n5 = naloga(
    "5", "funkcije", 5,
    r"Nalogo rešite brez uporabe računala. Rešite enačbo \(\log_2(4 - x) + \log_2(-4 - x) = 7\).",
    r"\(x = -12\)",
    [
        ("log<sub>2</sub>((4 − x)(−4 − x)) = 7", "Vsota logaritmov je logaritem produkta."),
        ("(4 − x)(−4 − x) = 2<sup>7</sup> = 128", ""),
        ("x<sup>2</sup> − 16 = 128  ⇒  x<sup>2</sup> = 144", ""),
        ("x<sub>1</sub> = 12,  x<sub>2</sub> = −12", ""),
        ("!x = −12", "Pogoja 4 − x > 0 in −4 − x > 0 zahtevata x < −4, zato x = 12 ni rešitev."),
    ],
    snov=FUN + "logaritemska_razlaga.html",
)

p1n6 = naloga(
    "6", "stoznice", 6,
    r"Izračunajte in zapišite presečišči elipse \(4x^2 + y^2 - 8 = 0\) in parabole \(y^2 = 4x\).",
    r"\(P_1(1, 2)\), \(P_2(1, -2)\)",
    [
        ("4x<sup>2</sup> + 4x − 8 = 0  ⇒  x<sup>2</sup> + x − 2 = 0", "Vstavimo y² = 4x v enačbo elipse."),
        ("(x + 2)(x − 1) = 0:  x<sub>1</sub> = 1,  x<sub>2</sub> = −2", ""),
        ("y<sup>2</sup> = 4  ⇒  y = ±2", "Za x = −2 bi bilo y² = −8, zato to rešitev izločimo."),
        ("!P<sub>1</sub>(1, 2),  P<sub>2</sub>(1, −2)", ""),
    ],
)

p1n7 = naloga(
    "7", "stevilske_mnozice", 6,
    r"Izračunajte realno število \(x\), za katero je kompleksno število \(z = (2 - \mathrm{i})^2 + \mathrm{i}^{20} + x\mathrm{i}\) realno.",
    r"\(x = 4\)",
    [
        ("(2 − i)<sup>2</sup> = 4 − 4i + i<sup>2</sup> = 3 − 4i", ""),
        ("i<sup>20</sup> = (i<sup>4</sup>)<sup>5</sup> = 1", ""),
        ("z = 4 + (x − 4)i", ""),
        ("!x = 4", "Število je realno, ko je imaginarna komponenta enaka 0."),
    ],
)

p1n8 = naloga(
    "8", "zaporedja_vrste", 7,
    r"Števila \(\dfrac{1}{2}\), \(x\), \(y\) so prvi trije členi aritmetičnega zaporedja, njihova vsota je 6. Izračunajte \(x\), \(y\) in četrti člen \(a_4\) ter zapišite splošni člen \(a_n\) tega zaporedja.",
    r"\(x = 2\), \(y = \dfrac{7}{2}\), \(a_4 = 5\), \(a_n = \dfrac{3}{2}n - 1\)",
    [
        ("3a<sub>1</sub> + 3d = 6  ⇒  " + U("3", "2") + " + 3d = 6", "a₁ + (a₁ + d) + (a₁ + 2d) = 6."),
        ("d = " + U("3", "2"), ""),
        ("!x = 2,  y = " + U("7", "2"), ""),
        ("!a<sub>4</sub> = 5", ""),
        ("!a<sub>n</sub> = " + U("1", "2") + " + (n − 1) · " + U("3", "2") + " = " + U("3", "2") + "n − 1", ""),
    ],
)

p1n9 = naloga(
    "9", "funkcije", 8,
    r"Število 2 je dvakratna ničla polinoma \(p(x) = 2x^4 - 3x^3 - 15x^2 + ax - 12\). Izračunajte koeficient \(a\) in preostali ničli polinoma \(p\).",
    r"\(a = 32\), \(x_3 = -3\), \(x_4 = \dfrac{1}{2}\)",
    [
        ("p(2) = 32 − 24 − 60 + 2a − 12 = 2a − 64 = 0", "2 je ničla, zato je p(2) = 0."),
        ("!a = 32", ""),
        ("p(x) : (x − 2)<sup>2</sup> = 2x<sup>2</sup> + 5x − 3", "Dvakrat delimo s Hornerjevim algoritmom (ali delimo z x² − 4x + 4)."),
        ("2x<sup>2</sup> + 5x − 3 = (2x − 1)(x + 3) = 0", ""),
        ("!x<sub>3</sub> = −3,  x<sub>4</sub> = " + U("1", "2"), ""),
    ],
    snov=FUN + "polinomska_razlaga.html",
)

p1n10 = naloga(
    "10", "vektorji_ravnina_prostor", 8,
    r"Vektorja \(\vec{a} = (x, 2, -1)\) in \(\vec{b} = (3, y, 2)\) sta med seboj pravokotna, dolžina vektorja \(\vec{a}\) je enaka 3. Izračunajte števili \(x\) in \(y\).",
    r"\(x = 2\), \(y = -2\) ali \(x = -2\), \(y = 4\)",
    [
        ("a · b = 3x + 2y − 2 = 0", "Pravokotna vektorja imata skalarni produkt 0."),
        ("|a| = " + K("x<sup>2</sup> + 5") + " = 3  ⇒  x<sup>2</sup> = 4", ""),
        ("!x = 2,  y = −2", ""),
        ("!x = −2,  y = 4", ""),
    ],
)

p1n11 = naloga(
    "11", "verjetnostni_racun", 5,
    r"V razredu je 15 deklet in 10 fantov. Med seboj bodo izžrebali tričlanski odbor za pripravo maturantskega plesa. Izračunajte verjetnost, da bosta v tem odboru zastopana oba spola.",
    r"\(P = \dfrac{3}{4}\)",
    [
        ("n = " + BINOM("25", "3") + " = 2300", "Število vseh izidov."),
        ("P(A') = " + U(BINOM("15", "3") + " + " + BINOM("10", "3"), "2300") + " = " + U("455 + 120", "2300") + " = " + U("1", "4"), "Nasprotni dogodek: vsi trije istega spola."),
        ("!P(A) = 1 − " + U("1", "4") + " = " + U("3", "4"), ""),
    ],
)

p1n12 = naloga(
    "12", "diferencialni_racun", 8,
    r"Tangenta na graf funkcije \(f(x) = \ln(x + 5) + x^2\) je vzporedna premici z enačbo \(y = -7x + 1\) in se dotika grafa funkcije \(f\) v dveh točkah. Natančno izračunajte koordinati dotikališč \(D_1\) in \(D_2\).",
    r"\(D_1(-4, 16)\), \(D_2\left(-\dfrac{9}{2}, \dfrac{81}{4} - \ln 2\right)\)",
    [
        ("f′(x) = " + U("1", "x + 5") + " + 2x = −7", "Smerni koeficient tangente je −7."),
        ("1 + 2x(x + 5) = −7(x + 5)  ⇒  2x<sup>2</sup> + 17x + 36 = 0", ""),
        ("x<sub>1</sub> = −4,  x<sub>2</sub> = −" + U("9", "2"), "Obe vrednosti sta v definicijskem območju x > −5."),
        ("!D<sub>1</sub>(−4, 16)", "f(−4) = ln 1 + 16."),
        ("!D<sub>2</sub>(−" + U("9", "2") + ", " + U("81", "4") + " − ln 2)", "f(−9/2) = ln ½ + 81/4."),
        (None, "Pri tem gre za dve različni vzporedni tangenti, premica skozi D₁ in D₂ pa ni tangenta na graf."),
    ],
)

POLA1 = [p1n1, p1n2, p1n3, p1n4, p1n5, p1n6, p1n7, p1n8, p1n9, p1n10, p1n11, p1n12]

# =================================================================== IZPITNA POLA 2 (višja raven)


def _vr1(X, Y):
    return (krivulja(X, Y, lambda x: -x * x + 2 * x + 3, -1.8, 3.8) + crta(X, Y, 1, 4, 3, 0, RDECA, debelina=1.2)
            + tocka(X, Y, 1, 4, "T(1, 4)", 6, -4) + tocka(X, Y, -1, 0, "", 0, 0) + tocka(X, Y, 3, 0, "", 0, 0) + tocka(X, Y, 0, 3, "", 0, 0))


vr2n1 = naloga(
    "1", ["funkcije", "integralski_racun", "diferencialni_racun"], 14,
    r"Naloga 1 je obvezna. Nalogo rešite brez uporabe računala. Dana je družina kvadratnih funkcij \(f(x) = ax^2 - (a - 1)x + 3\), \(a \in \mathbb{R} \setminus \{0\}\)."
    r"<br>1.1. Za \(a = -1\) zapišite funkcijski predpis, ničli in maksimum ter narišite parabolo, ki je graf funkcije \(f\). (3 točke)"
    r"<br>1.2. Za \(a = -1\) izračunajte ploščino odseka med parabolo in tetivo, ki povezuje teme in desno presečišče parabole z osjo \(x\). (4 točke)"
    r"<br>1.3. Natančno izračunajte, za katero vrednost parametra \(a\) bo imela funkcija \(f\) ekstremno vrednost pri \(x = -\dfrac{3}{2}\). (3 točke)"
    r"<br>1.4. Za katero vrednost parametra \(a\) je premica \(y = x + 1\) tangenta na graf funkcije \(f\)? Izračunajte dotikališče. (4 točke)",
    r"1.1. \(f(x) = -x^2 + 2x + 3\), ničli \(-1\), \(3\), maksimum 4 v \(T(1, 4)\) &nbsp; 1.2. \(S = \dfrac{4}{3}\) &nbsp; 1.3. \(a = \dfrac{1}{4}\) &nbsp; 1.4. \(a = 8\), \(D\left(\dfrac{1}{2}, \dfrac{3}{2}\right)\)",
    [
        "## 1.1",
        ("!f(x) = −x<sup>2</sup> + 2x + 3 = −(x + 1)(x − 3)", ""),
        ("!ničli −1 in 3,  maksimum 4 v T(1, 4)", "Teme leži na sredini med ničlama, f(1) = 4."),
        ("@slika", mreza((-2, 4), (-1.5, 5), _vr1, sirina=240)),
        "## 1.2",
        ("tetiva: y = −2x + 6", "Premica skozi T(1, 4) in (3, 0)."),
        ("S = " + INT("3", "1") + "(−x<sup>2</sup> + 2x + 3 − (−2x + 6)) dx = " + INT("3", "1") + "(−x<sup>2</sup> + 4x − 3) dx", "Parabola je na tem intervalu nad tetivo."),
        ("= [−" + U("x<sup>3</sup>", "3") + " + 2x<sup>2</sup> − 3x]<sub>1</sub><sup>3</sup> = 0 − (−" + U("4", "3") + ")", ""),
        ("!S = " + U("4", "3"), ""),
        "## 1.3",
        ("f′(x) = 2ax − (a − 1)", ""),
        ("f′(−" + U("3", "2") + ") = −3a − a + 1 = 0", "V ekstremu je odvod enak 0."),
        ("!a = " + U("1", "4"), ""),
        "## 1.4",
        ("f′(x) = 2ax − a + 1 = 1  ⇒  x = " + U("1", "2"), "Smerni koeficient tangente je 1."),
        ("y = " + U("1", "2") + " + 1 = " + U("3", "2"), "Dotikališče leži na premici."),
        ("f(" + U("1", "2") + ") = " + U("a", "4") + " − " + U("a − 1", "2") + " + 3 = " + U("3", "2") + "  ⇒  −" + U("a", "4") + " = −2", "Dotikališče leži tudi na paraboli."),
        ("!a = 8,  D(" + U("1", "2") + ", " + U("3", "2") + ")", ""),
    ],
    snov=FUN + "kvadratna_razlaga.html",
)

vr2n2 = naloga(
    "2", "geometrijski_liki_telesa", 13,
    r"Naloga 2 je obvezna. Rešite te naloge:"
    r"<br>2.1. Dan je trikotnik \(\triangle MNP\) s podatki: \(|MP| = 7\), \(|PN| = 6{,}5\), kot \(PMN\) meri \(60^\circ\). Izračunajte obe mogoči dolžini stranice \(MN\). Rezultata zaokrožite na dve decimalki. (4 točke)"
    r"<br>2.2. Dolžine stranic trikotnika so trije zaporedni členi aritmetičnega zaporedja z diferenco \(d = 1\). Izračunajte dolžine stranic, če meri največji kot trikotnika \(120^\circ\). (4 točke)"
    r"<br>2.3. V trikotniku \(\triangle ABC\) merita stranici \(a = |BC| = 5\) in \(b = |AC| = 4\). Med kotoma \(\alpha\) in \(\beta\) velja zveza \(\alpha = 2\beta\). Izračunajte ploščino trikotnika \(\triangle ABC\). Rezultat zaokrožite na dve decimalki. (5 točk)",
    r"2.1. \(|MN| \approx 5{,}85\) ali \(|MN| \approx 1{,}15\) &nbsp; 2.2. \(\dfrac{3}{2}\), \(\dfrac{5}{2}\), \(\dfrac{7}{2}\) &nbsp; 2.3. \(S \approx 4{,}39\)",
    [
        "## 2.1",
        ("6,5<sup>2</sup> = 7<sup>2</sup> + x<sup>2</sup> − 2 · 7 · x · cos 60°", "Kosinusni izrek za stranico PN, x = |MN|."),
        ("x<sup>2</sup> − 7x + 6,75 = 0", ""),
        ("x<sub>1,2</sub> = " + U("7 ± " + K("22"), "2"), ""),
        ("!|MN| ≈ 5,85  ali  |MN| ≈ 1,15", "Obe rešitvi sta pozitivni, zato obstajata dva trikotnika."),
        "## 2.2",
        ("stranice x − 1, x, x + 1", "Največji kot leži nasproti najdaljše stranice."),
        ("(x + 1)<sup>2</sup> = (x − 1)<sup>2</sup> + x<sup>2</sup> − 2x(x − 1) cos 120°", ""),
        ("x<sup>2</sup> + 2x + 1 = 3x<sup>2</sup> − 3x + 1  ⇒  2x<sup>2</sup> − 5x = 0", ""),
        ("x = " + U("5", "2"), ""),
        ("!" + U("3", "2") + ",  " + U("5", "2") + ",  " + U("7", "2"), ""),
        "## 2.3",
        (U("a", "b") + " = " + U("sin 2β", "sin β") + " = 2 cos β = " + U("5", "4"), "Sinusni izrek in sin 2β = 2 sin β cos β."),
        ("cos β = " + U("5", "8") + ",  sin β = " + U(K("39"), "8"), ""),
        ("γ = 180° − 3β,  sin γ = sin 3β = sin β (3 − 4 sin<sup>2</sup> β) = " + U("9" + K("39"), "128"), ""),
        ("S = " + U("1", "2") + " a b sin γ = 10 · " + U("9" + K("39"), "128"), ""),
        ("!S ≈ 4,39", ""),
    ],
)


def _vr3(X, Y):
    r = math.sqrt(4.5)
    return (parametricna(X, Y, lambda t: 1 + r * math.cos(t), lambda t: math.sqrt(2) / 2 + r * math.sin(t), 0, 2 * math.pi)
            + parametricna(X, Y, lambda t: 1 + 2 * math.sqrt(2) * math.cos(t), lambda t: 2 * math.sin(t), 0, 2 * math.pi, barva=RDECA)
            + tocka(X, Y, -1, 0, "A", -14, 14) + tocka(X, Y, 3, 0, "B", 5, 14) + tocka(X, Y, 3, math.sqrt(2), "C", 6, -4))


vr2n3 = naloga(
    "3", "stoznice", 13,
    r"Naloga 3 je izbirna (izberete nalogo 3 ali 4). Naj bodo \(A(-1, 0)\), \(B(3, 0)\) in \(C(3, \sqrt{2})\) točke v koordinatnem sistemu."
    r"<br>3.1. Zapišite enačbo krožnice, ki poteka skozi točke \(A\), \(B\) in \(C\). (3 točke)"
    r"<br>3.2. Točki \(A\) in \(B\) sta gorišči elipse, ki poteka skozi točko \(C\). Zapišite njeno enačbo in temena. (5 točk)"
    r"<br>3.3. Zapišite enačbo parabole, ki ima teme v točki \(A\) in gorišče v točki \(B\). Naj bosta \(T_1\) in \(T_2\) presečišči te parabole s premico z enačbo \(x = a\), \(0 < a < 3\). Določite število \(a\) tako, da bo ploščina trikotnika \(T_1CT_2\) maksimalna. (5 točk)",
    r"3.1. \((x - 1)^2 + \left(y - \frac{\sqrt{2}}{2}\right)^2 = \frac{9}{2}\) &nbsp; 3.2. \(\frac{(x - 1)^2}{8} + \frac{y^2}{4} = 1\), temena \((1 \pm 2\sqrt{2}, 0)\), \((1, \pm 2)\) &nbsp; 3.3. \(y^2 = 16(x + 1)\), \(a = \frac{1}{3}\)",
    [
        "## 3.1",
        ("S(1, q)", "Središče leži na simetrali daljice AB, to je na premici x = 1."),
        ("|SA|<sup>2</sup> = |SC|<sup>2</sup>:  4 + q<sup>2</sup> = 4 + (" + K("2") + " − q)<sup>2</sup>  ⇒  q = " + U(K("2"), "2"), ""),
        ("r<sup>2</sup> = 4 + " + U("1", "2") + " = " + U("9", "2"), ""),
        ("!(x − 1)<sup>2</sup> + (y − " + U(K("2"), "2") + ")<sup>2</sup> = " + U("9", "2"), ""),
        "## 3.2",
        ("središče (1, 0),  e = 2,  a<sup>2</sup> − b<sup>2</sup> = 4", "Središče elipse je razpolovišče med goriščema."),
        (U("4", "a<sup>2</sup>") + " + " + U("2", "b<sup>2</sup>") + " = 1", "Točka C leži na elipsi."),
        ("4b<sup>2</sup> + 2(b<sup>2</sup> + 4) = b<sup>2</sup>(b<sup>2</sup> + 4)  ⇒  b<sup>4</sup> − 2b<sup>2</sup> − 8 = 0  ⇒  b<sup>2</sup> = 4", ""),
        ("!" + U("(x − 1)<sup>2</sup>", "8") + " + " + U("y<sup>2</sup>", "4") + " = 1", "a² = 8."),
        ("!temena (1 ± 2" + K("2") + ", 0),  (1, ±2)", ""),
        ("@slika", mreza((-3, 5), (-2.5, 3.5), _vr3, sirina=260)),
        "## 3.3",
        (U("p", "2") + " = |AB| = 4  ⇒  p = 8", "Razdalja med temenom in goriščem je p/2."),
        ("!y<sup>2</sup> = 16(x + 1)", ""),
        ("T<sub>1,2</sub>(a, ±4" + K("a + 1") + ")", ""),
        ("S(a) = " + U("1", "2") + " · 8" + K("a + 1") + " · (3 − a) = 4(3 − a)" + K("a + 1"), "Osnovnica je T₁T₂, višina je razdalja od C do premice x = a."),
        ("S′(a) = 4(−" + K("a + 1") + " + " + U("3 − a", "2" + K("a + 1")) + ") = " + U("2(1 − 3a)", K("a + 1")) + " = 0", ""),
        ("!a = " + U("1", "3"), "Odvod pri a = 1/3 preide s pozitivnih na negativne vrednosti, zato je to maksimum."),
    ],
)

vr2n4 = naloga(
    "4", "verjetnostni_racun", 13,
    r"Naloga 4 je izbirna (izberete nalogo 3 ali 4). V mošnjičku imamo 24 dragih kamnov: 18 smaragdov (draguljev zelene barve) in 6 rubinov (draguljev rdeče barve)."
    r"<br>4.1. Iz mošnjička izvlečemo naključno drugega za drugim tri dragulje (in jih ne vračamo v mošnjiček). Izračunajte verjetnosti dogodkov: A – izvlekli smo tri smaragde, B – izvlekli smo najprej rubin, nato smaragd in nazadnje rubin. (3 točke)"
    r"<br>4.2. Iz mošnjička smo izvlekli naključno tri dragulje hkrati. Izračunajte verjetnost dogodka, da smo izvlekli natanko dva smaragda, če vemo, da smo izvlekli vsaj en rubin. (5 točk)"
    r"<br>4.3. Zlikovec nam je ukradel iz mošnjička neznano število smaragdov. Če potem izvlečemo iz mošnjička naključno dva dragulja hkrati, je verjetnost, da bomo izvlekli en smaragd in en rubin, enaka \(\dfrac{1}{2}\). Koliko smaragdov so nam ukradli? (5 točk)",
    r"4.1. \(P(A) = \dfrac{102}{253} \approx 0{,}4032\), \(P(B) = \dfrac{45}{1012} \approx 0{,}0445\) &nbsp; 4.2. \(\dfrac{459}{604} \approx 0{,}7599\) &nbsp; 4.3. 8 ali 15 smaragdov",
    [
        "## 4.1",
        ("n = 24 · 23 · 22 = 12144", "Vrstni red je pomemben."),
        ("!P(A) = " + U("18 · 17 · 16", "12144") + " = " + U("102", "253") + " ≈ 0,4032", ""),
        ("!P(B) = " + U("6 · 18 · 5", "12144") + " = " + U("45", "1012") + " ≈ 0,0445", ""),
        "## 4.2",
        ("n = " + BINOM("24", "3") + " = 2024", "C: natanko dva smaragda, D: vsaj en rubin."),
        ("P(D) = 1 − " + U(BINOM("18", "3"), "2024") + " = 1 − " + U("816", "2024") + " = " + U("151", "253"), ""),
        ("P(C) = " + U(BINOM("18", "2") + " · 6", "2024") + " = " + U("918", "2024") + " = " + U("459", "1012"), ""),
        ("P(C | D) = " + U("P(C ∩ D)", "P(D)") + " = " + U("P(C)", "P(D)"), "Če sta izvlečena natanko dva smaragda, je tretji rubin, zato C ∩ D = C."),
        ("!P(C | D) = " + U("459", "604") + " ≈ 0,7599", ""),
        "## 4.3",
        (U("(18 − k) · 6", BINOM("24 − k", "2")) + " = " + U("12(18 − k)", "(24 − k)(23 − k)") + " = " + U("1", "2"), "k je število ukradenih smaragdov."),
        ("24(18 − k) = (24 − k)(23 − k)  ⇒  k<sup>2</sup> − 23k + 120 = 0", ""),
        ("(k − 8)(k − 15) = 0", ""),
        ("!Ukradli so 8 ali 15 smaragdov.", "Obe rešitvi sta smiselni, saj je bilo smaragdov 18."),
    ],
)

POLE = [
    ("osnovna", 1, POLA1),
    ("visja", 1, POLA1),
    ("visja", 2, [vr2n1, vr2n2, vr2n3, vr2n4]),
]
