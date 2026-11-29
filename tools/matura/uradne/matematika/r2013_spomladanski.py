# Spomladanski rok 2013, prave pole RIC: M131-401-1-1 (osnovna), M131-402-1-1 in M131-402-1-2 (višja)
# Stara oblika mature: obe ravni imata enako izpitno polo 1 (12 nalog, 80 točk), višja raven še polo 2 (4 naloge, 40 točk).
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M131-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, BINOM, naloga, mreza, krivulja, tocka, MODRA, RDECA
from slike import crta, krivulja_omejena, poligon

LETO, ROK = 2013, "spomladanski"
RIC = {
}
FUN = "/views/matematika/snov/funkcije/"
S3 = math.sqrt(3)

# =================================================================== IZPITNA POLA 1 (obe ravni)
p1n1 = naloga(
    "1", ["funkcije", "geometrijski_liki_telesa"], 7,
    r"Zapišite eksplicitno obliko enačbe premice skozi točki \(A(2, -3)\) in \(B(-4, -6)\). Izračunajte ploščino trikotnika med premico in koordinatnima osema.",
    r"\(y = \dfrac{1}{2}x - 4\), \(S = 16\)",
    [
        ("k = " + U("−6 − (−3)", "−4 − 2") + " = " + U("1", "2"), ""),
        ("y + 3 = " + U("1", "2") + "(x − 2)", "Enačba premice skozi točko A."),
        ("!y = " + U("1", "2") + "x − 4", ""),
        ("odseka: m = 8,  n = −4", "Ničla premice je x = 8, začetna vrednost je −4."),
        ("!S = " + U("8 · 4", "2") + " = 16", "Trikotnik je pravokoten, kateti sta odseka na oseh."),
    ],
    snov=FUN + "linearna_razlaga.html",
)

p1n2 = naloga(
    "2", "geometrijski_liki_telesa", 5,
    r"V enakokrakem trikotniku \(ABC\) meri osnovnica \(|AB| = c = 10\) in kot ob vrhu \(C\) meri \(78^\circ\). Izračunajte kota ob osnovnici in dolžino kraka. Narišite skico.",
    r"\(\alpha = \beta = 51^\circ\), \(a = b \approx 7{,}95\)",
    [
        ("@slika", poligon([(20, 140), (200, 140), (110, 29)], [(6, 152, "A"), (204, 152, "B"), (106, 22, "C"), (104, 156, "c = 10"), (115, 64, "78°")], sirina=225, visina=162, crtkano=[(110, 29, 110, 140)])),
        ("!α = β = " + U("180° − 78°", "2") + " = 51°", "Kota ob osnovnici enakokrakega trikotnika sta enaka."),
        ("sin 39° = " + U("c/2", "a") + "  ⇒  a = " + U("5", "sin 39°"), "Višina na osnovnico razpolovi osnovnico in kot ob vrhu."),
        ("!a = b ≈ 7,95", ""),
    ],
)

p1n3 = naloga(
    "3", "algebrski_izrazi_enacbe_neenacbe", 5,
    r"Rešite sistem neenačb \((x + 2)^2 \le x^2 + 8\) in \(\dfrac{1 - 3x}{2} < 5\).",
    r"\(-3 < x \le 1\)",
    [
        ("x<sup>2</sup> + 4x + 4 ≤ x<sup>2</sup> + 8  ⇒  x ≤ 1", ""),
        ("1 − 3x < 10  ⇒  x > −3", ""),
        ("!−3 < x ≤ 1", "Rešitev sistema je presek obeh rešitev, x ∈ (−3, 1]."),
    ],
)

p1n4 = naloga(
    "4", "stevilske_mnozice", 6,
    r"Pokažite, da je kompleksno število \(-2 + \mathrm{i}\sqrt{5}\) rešitev enačbe \(x^2 = -4x - 9\). Zapišite še drugo rešitev te enačbe.",
    r"druga rešitev \(-2 - \mathrm{i}\sqrt{5}\)",
    [
        ("(−2 + i" + K("5") + ")<sup>2</sup> = 4 − 4i" + K("5") + " + 5i<sup>2</sup> = −1 − 4i" + K("5"), "Leva stran."),
        ("−4(−2 + i" + K("5") + ") − 9 = 8 − 4i" + K("5") + " − 9 = −1 − 4i" + K("5"), "Desna stran; obe strani sta enaki."),
        ("!x<sub>2</sub> = −2 − i" + K("5"), "Enačba x² + 4x + 9 = 0 ima realne koeficiente, zato je druga rešitev konjugirana."),
    ],
)

p1n5 = naloga(
    "5", "diferencialni_racun", 7,
    r"Napišite enačbo tangente na graf funkcije \(f(x) = -\dfrac{5}{2}x^2 + 2x + \dfrac{1}{2}\) v presečišču grafa z osjo \(y\). Nalogo rešite brez uporabe računala.",
    r"\(y = 2x + \dfrac{1}{2}\)",
    [
        ("f(0) = " + U("1", "2") + "  ⇒  T(0, " + U("1", "2") + ")", ""),
        ("f′(x) = −5x + 2,  k = f′(0) = 2", ""),
        ("!y = 2x + " + U("1", "2"), ""),
    ],
)

p1n6 = naloga(
    "6", "funkcije", 8,
    r"Dana je funkcija \(f(x) = 2\sin\left(\dfrac{x}{2} + \dfrac{\pi}{6}\right) - 2\). Zapišite presečišče grafa funkcije \(f\) z ordinatno osjo in izračunajte ničle te funkcije.",
    r"\(N(0, -1)\), \(x = \dfrac{2\pi}{3} + 4k\pi\), \(k \in \mathbb{Z}\)",
    [
        ("!f(0) = 2 sin " + U("π", "6") + " − 2 = −1  ⇒  N(0, −1)", ""),
        ("sin(" + U("x", "2") + " + " + U("π", "6") + ") = 1", ""),
        (U("x", "2") + " + " + U("π", "6") + " = " + U("π", "2") + " + 2kπ", ""),
        ("!x = " + U("2π", "3") + " + 4kπ,  k ∈ ℤ", ""),
    ],
    snov=FUN + "kotne_razlaga.html",
)


def _p1n7(X, Y):
    return ('<circle cx="{:.1f}" cy="{:.1f}" r="{:.1f}" fill="none" stroke="{}" stroke-width="2"/>'.format(X(2), Y(-1), X(2) - X(0), MODRA)
            + crta(X, Y, 0, -1, 4, -1, RDECA, debelina=1.2) + tocka(X, Y, 2, -1, "S", 4, -5) + tocka(X, Y, 0, -1, "A", -14, -5) + tocka(X, Y, 4, -1, "B(4, −1)", 5, -5))


p1n7 = naloga(
    "7", "stoznice", 8,
    r"V dani koordinatni sistem narišite krožnico \(x^2 + y^2 - 4x + 2y + 1 = 0\). Računsko pokažite, da točka \(A(0, -1)\) leži na dani krožnici. Zapišite koordinati točke \(B\), če je tetiva \(AB\) premer krožnice. Nalogo rešujte brez uporabe računala.",
    r"krožnica s središčem \(S(2, -1)\) in polmerom 2, \(B(4, -1)\)",
    [
        ("(x − 2)<sup>2</sup> + (y + 1)<sup>2</sup> = 4", "Dopolnimo do popolnih kvadratov."),
        ("!S(2, −1),  r = 2", ""),
        ("0 + 1 − 0 − 2 + 1 = 0", "Koordinati točke A zadoščata enačbi, zato A leži na krožnici."),
        ("!B(4, −1)", "Središče je razpolovišče premera AB: B = 2S − A."),
        ("@slika", mreza((-1.5, 6.5), (-4, 2), _p1n7, sirina=280)),
    ],
)

p1n8 = naloga(
    "8", "vektorji_ravnina_prostor", 6,
    r"Dana sta vektorja \(\vec{a} = (2, -1)\) in \(\vec{b} = (6, -3)\). Izračunajte vektor \(\vec{a} + \vec{b}\) in brez uporabe računala preverite, ali za dana vektorja velja: \(|\vec{a} + \vec{b}| = |\vec{a}| + |\vec{b}|\).",
    r"\(\vec{a} + \vec{b} = (8, -4)\); enakost velja",
    [
        ("!a + b = (8, −4)", ""),
        ("|a + b| = " + K("80") + " = 4" + K("5"), ""),
        ("|a| + |b| = " + K("5") + " + " + K("45") + " = " + K("5") + " + 3" + K("5") + " = 4" + K("5"), ""),
        ("!enakost velja", "Vektorja sta vzporedna in enako usmerjena (b = 3a)."),
    ],
)

p1n9 = naloga(
    "9", "verjetnostni_racun", 7,
    r"Iz črk besede LOGARITEM naključno izberemo tri različne črke. Izračunajte verjetnost dogodka \(A\), da so vse tri izbrane črke soglasniki, in verjetnost dogodka \(B\), da je vsaj ena izbrana črka soglasnik.",
    r"\(P(A) = \dfrac{5}{42} \approx 0{,}119\), \(P(B) = \dfrac{20}{21} \approx 0{,}952\)",
    [
        ("n = " + BINOM("9", "3") + " = 84", "Beseda ima 9 različnih črk: 5 soglasnikov (L, G, R, T, M) in 4 samoglasnike."),
        ("!P(A) = " + U(BINOM("5", "3"), "84") + " = " + U("10", "84") + " = " + U("5", "42"), ""),
        ("P(B′) = " + U(BINOM("4", "3"), "84") + " = " + U("4", "84"), "Nasprotni dogodek: same samoglasnike."),
        ("!P(B) = 1 − " + U("1", "21") + " = " + U("20", "21"), ""),
    ],
)

p1n10 = naloga(
    "10", "zaporedja_vrste", 7,
    r"Drugi člen aritmetičnega zaporedja je \(\dfrac{10}{3}\), vsota kvadratov prvih treh členov pa \(\dfrac{154}{3}\). Izračunajte prvi člen in diferenco zaporedja.",
    r"\(a_1 = \dfrac{1}{3}\), \(d = 3\) ali \(a_1 = \dfrac{19}{3}\), \(d = -3\)",
    [
        ("(a<sub>2</sub> − d)<sup>2</sup> + a<sub>2</sub><sup>2</sup> + (a<sub>2</sub> + d)<sup>2</sup> = 3a<sub>2</sub><sup>2</sup> + 2d<sup>2</sup> = " + U("154", "3"), ""),
        (U("100", "3") + " + 2d<sup>2</sup> = " + U("154", "3") + "  ⇒  d<sup>2</sup> = 9", ""),
        ("!a<sub>1</sub> = " + U("1", "3") + ",  d = 3", ""),
        ("!a<sub>1</sub> = " + U("19", "3") + ",  d = −3", ""),
    ],
)

p1n11 = naloga(
    "11", "integralski_racun", 7,
    r"Dana je funkcija \(f(x) = -x^2 + a\), pri čemer je \(a \ge 9\). Izračunajte število \(a\), če je ploščina lika med grafom funkcije \(f\) in osjo \(x\) na intervalu \([1, 3]\) enaka \(\dfrac{40}{3}\).",
    r"\(a = 11\)",
    [
        ("S = " + INT("3", "1") + "(−x<sup>2</sup> + a) dx", "Za a ≥ 9 je f(x) ≥ 0 na [1, 3]."),
        ("= [−" + U("x<sup>3</sup>", "3") + " + ax]<sub>1</sub><sup>3</sup> = −" + U("26", "3") + " + 2a", ""),
        ("−" + U("26", "3") + " + 2a = " + U("40", "3") + "  ⇒  2a = 22", ""),
        ("!a = 11", ""),
    ],
)

p1n12 = naloga(
    "12", "funkcije", 7,
    r"Naj bo \(\log_b a = 2\). Izračunajte vrednost izraza \(\dfrac{1}{3}\log_b a^6 - 2\log_b \sqrt{a} + \log_b 1 - 4\log_b \dfrac{b}{a^3}\).",
    r"\(22\)",
    [
        (U("1", "3") + " · 6 log<sub>b</sub> a − 2 · " + U("1", "2") + " log<sub>b</sub> a + 0 − 4(1 − 3 log<sub>b</sub> a)", "Pravila za logaritem potence in količnika."),
        ("= 4 − 2 − 4(1 − 6)", ""),
        ("!= 22", ""),
    ],
    snov=FUN + "logaritemska_razlaga.html",
)

POLA1 = [p1n1, p1n2, p1n3, p1n4, p1n5, p1n6, p1n7, p1n8, p1n9, p1n10, p1n11, p1n12]

# =================================================================== IZPITNA POLA 2 (višja raven)
_f = lambda x: 2 * x / (x * x - 1)


def _vr1a(X, Y):
    return (krivulja_omejena(X, Y, _f, -6, 6, -5, 5) + crta(X, Y, -1, -5, -1, 5, "currentColor", crtkano=True, debelina=1)
            + crta(X, Y, 1, -5, 1, 5, "currentColor", crtkano=True, debelina=1))


def _vr1b(X, Y):
    pts = [(1, 0), (1, 1), (S3, S3)] + [(S3 + (5 - S3) * i / 60, _f(S3 + (5 - S3) * i / 60)) for i in range(1, 61)] + [(5, 0)]
    pot = "M " + " L ".join(f"{X(x):.1f} {Y(y):.1f}" for x, y in pts) + " Z"
    return (f'<path d="{pot}" fill="{MODRA}" fill-opacity="0.2" stroke="none"/>' + krivulja_omejena(X, Y, _f, 1.05, 6, -1, 5)
            + crta(X, Y, -0.5, -0.5, 5, 5, RDECA, debelina=1.2) + crta(X, Y, 1, -1, 1, 5, "currentColor", crtkano=True, debelina=1)
            + crta(X, Y, 5, -1, 5, 5, "currentColor", crtkano=True, debelina=1) + tocka(X, Y, S3, S3, "P", -14, -4))


vr2n1 = naloga(
    "1", ["funkcije", "diferencialni_racun", "integralski_racun"], 16,
    r"Naloga 1 je obvezna. Nalogo rešite brez uporabe računala. Dana je funkcija \(f(x) = \dfrac{2x}{x^2 - 1}\)."
    r"<br>1.1. Zapišite definicijsko območje in narišite graf funkcije \(f\). (4 točke)"
    r"<br>1.2. Izračunajte tangens kota med grafom funkcije \(f\) in premico \(y = x\) v presečišču s pozitivno absciso. (4 točke)"
    r"<br>1.3. Natančno izračunajte ploščino lika, ki ga oklepajo graf funkcije \(f\) ter premice \(x = 1\), \(x = 5\), \(y = 0\) in \(y = x\). (4 točke)"
    r"<br>1.4. Poiščite tiste točke na grafu funkcije \(f\), ki so od vodoravne asimptote te funkcije oddaljene za \(\dfrac{9}{40}\). (4 točke)",
    r"1.1. \(D_f = \mathbb{R} \setminus \{-1, 1\}\) &nbsp; 1.2. \(\tan\varphi = 3\) &nbsp; 1.3. \(S = 1 + \ln 12\) &nbsp; 1.4. \(\left(-\frac{1}{9}, \frac{9}{40}\right)\), \(\left(9, \frac{9}{40}\right)\), \(\left(\frac{1}{9}, -\frac{9}{40}\right)\), \(\left(-9, -\frac{9}{40}\right)\)",
    [
        "## 1.1",
        ("!D<sub>f</sub> = ℝ \\ {−1, 1}", "Imenovalec x² − 1 = (x − 1)(x + 1) ne sme biti 0."),
        (None, "Ničla je x = 0, pola sta x = −1 in x = 1 (oba lihe stopnje), vodoravna asimptota je y = 0, ker je stopnja števca manjša od stopnje imenovalca. Funkcija je liha."),
        ("@slika", mreza((-6, 6), (-5, 5), _vr1a, sirina=320)),
        "## 1.2",
        (U("2x", "x<sup>2</sup> − 1") + " = x  ⇒  x<sup>2</sup> = 3  ⇒  P(" + K("3") + ", " + K("3") + ")", "Presečišče s pozitivno absciso."),
        ("f′(x) = " + U("2(x<sup>2</sup> − 1) − 2x · 2x", "(x<sup>2</sup> − 1)<sup>2</sup>") + " = −" + U("2(x<sup>2</sup> + 1)", "(x<sup>2</sup> − 1)<sup>2</sup>"), ""),
        ("k<sub>1</sub> = 1,  k<sub>2</sub> = f′(" + K("3") + ") = −" + U("8", "4") + " = −2", ""),
        ("tan φ = |" + U("k<sub>2</sub> − k<sub>1</sub>", "1 + k<sub>1</sub>k<sub>2</sub>") + "| = |" + U("−3", "−1") + "|", ""),
        ("!tan φ = 3", ""),
        "## 1.3",
        ("@slika", mreza((-0.5, 6), (-1, 5), _vr1b, sirina=260)),
        ("S = " + INT(K("3"), "1") + "x dx + " + INT("5", K("3")) + U("2x", "x<sup>2</sup> − 1") + " dx", "Do x = √3 lik od zgoraj omejuje premica y = x, naprej graf funkcije f."),
        ("= [" + U("x<sup>2</sup>", "2") + "]<sub>1</sub><sup>" + K("3") + "</sup> + [ln|x<sup>2</sup> − 1|]<sub>" + K("3") + "</sub><sup>5</sup> = 1 + ln 24 − ln 2", "Števec je odvod imenovalca."),
        ("!S = 1 + ln 12", ""),
        "## 1.4",
        ("|" + U("2x", "x<sup>2</sup> − 1") + "| = " + U("9", "40"), "Vodoravna asimptota je y = 0."),
        ("9x<sup>2</sup> − 80x − 9 = 0  ⇒  x = 9,  x = −" + U("1", "9"), "Za f(x) = 9/40."),
        ("9x<sup>2</sup> + 80x − 9 = 0  ⇒  x = −9,  x = " + U("1", "9"), "Za f(x) = −9/40."),
        ("!T<sub>1</sub>(−" + U("1", "9") + ", " + U("9", "40") + "),  T<sub>2</sub>(9, " + U("9", "40") + "),  T<sub>3</sub>(" + U("1", "9") + ", −" + U("9", "40") + "),  T<sub>4</sub>(−9, −" + U("9", "40") + ")", ""),
    ],
    snov=FUN + "racionalna_razlaga.html",
)

vr2n2 = naloga(
    "2", "geometrijski_liki_telesa", 12,
    r"Naloga 2 je obvezna. Dan je pokončni krožni stožec s polmerom osnovne ploskve \(3\ \mathrm{cm}\) in višino \(4\ \mathrm{cm}\)."
    r"<br>2.1. Izračunajte točno vrednost površine stožca. (3 točke)"
    r"<br>2.2. Danemu stožcu včrtamo pravilno štiristrano piramido (osnovna ploskev piramide je včrtana osnovni ploskvi stožca). Izračunajte prostornino te piramide. (3 točke)"
    r"<br>2.3. Danemu stožcu očrtamo kroglo. Izračunajte njen polmer. (3 točke)"
    r"<br>2.4. Dani stožec prerežemo z dvema med seboj pravokotnima ravninama, ki potekata skozi os stožca, tako da ga razdelita na štiri enake dele. Izračunajte površino enega dela. Rezultat naj bo točen. (Os stožca je premica, ki poteka skozi njegov vrh in središče osnovne ploskve.) (3 točke)",
    r"2.1. \(24\pi\ \mathrm{cm^2}\) &nbsp; 2.2. \(24\ \mathrm{cm^3}\) &nbsp; 2.3. \(\frac{25}{8}\ \mathrm{cm} = 3{,}125\ \mathrm{cm}\) &nbsp; 2.4. \((6\pi + 12)\ \mathrm{cm^2}\)",
    [
        "## 2.1",
        ("s = " + K("3<sup>2</sup> + 4<sup>2</sup>") + " = 5 cm", "Stranica stožca."),
        ("!P = πr(r + s) = π · 3 · 8 = 24π cm<sup>2</sup>", ""),
        "## 2.2",
        ("a = r" + K("2") + " = 3" + K("2") + " cm,  a<sup>2</sup> = 18 cm<sup>2</sup>", "Diagonala kvadrata je premer osnovne ploskve."),
        ("!V = " + U("a<sup>2</sup> · v", "3") + " = " + U("18 · 4", "3") + " = 24 cm<sup>3</sup>", ""),
        "## 2.3",
        ("(4 − R)<sup>2</sup> + 3<sup>2</sup> = R<sup>2</sup>  ⇒  25 = 8R", "Središče krogle leži na osi stožca, enako oddaljeno od vrha in od roba osnovne ploskve."),
        ("!R = " + U("25", "8") + " cm = 3,125 cm", ""),
        "## 2.4",
        ("P<sub>1</sub> = " + U("P", "4") + " + 2 · " + U("r · v", "2"), "Vsak del ima četrtino plašča in osnovne ploskve ter dva nova pravokotna trikotnika s katetama r in v."),
        ("!P<sub>1</sub> = 6π + 12 = (6π + 12) cm<sup>2</sup>", ""),
    ],
)

vr2n3 = naloga(
    "3", "stevilske_mnozice", 12,
    r"Naloga 3 je izbirna (izberete nalogo 3 ali 4). Rešite naslednje naloge iz deljivosti:"
    r"<br>3.1. Z računom preverite, ali je polinom \(2x^3 - x - 14\) deljiv z \(x - 2\). Zapišite odgovor. (3 točke)"
    r"<br>3.2. Dokažite, da je vsota štirih potenc števila 5, katerih eksponenti so zaporedna naravna števila, deljiva s 26. (3 točke)"
    r"<br>3.3. S popolno indukcijo dokažite, da \(3 \mid (n^3 + 5n)\) za vsako naravno število \(n\). (6 točk)",
    r"3.1. Polinom je deljiv z \(x - 2\). &nbsp; 3.2. \(5^n \cdot 156 = 26 \cdot 6 \cdot 5^n\) &nbsp; 3.3. dokaz z indukcijo",
    [
        "## 3.1",
        ("p(2) = 16 − 2 − 14 = 0", "Po izreku o ostanku je ostanek pri deljenju z x − 2 enak p(2)."),
        ("!Polinom je deljiv z x − 2.", "2x³ − x − 14 = (x − 2)(2x² + 4x + 7)."),
        "## 3.2",
        ("5<sup>n</sup> + 5<sup>n + 1</sup> + 5<sup>n + 2</sup> + 5<sup>n + 3</sup> = 5<sup>n</sup>(1 + 5 + 25 + 125) = 5<sup>n</sup> · 156", ""),
        ("!= 26 · 6 · 5<sup>n</sup>", "Vsota je večkratnik števila 26."),
        "## 3.3",
        ("n = 1:  1 + 5 = 6", "Osnovni korak: 3 deli 6."),
        ("(n + 1)<sup>3</sup> + 5(n + 1) = n<sup>3</sup> + 3n<sup>2</sup> + 3n + 1 + 5n + 5", "Indukcijski korak: predpostavimo, da 3 | (n³ + 5n)."),
        ("= (n<sup>3</sup> + 5n) + 3(n<sup>2</sup> + n + 2)", ""),
        ("!3 | ((n + 1)<sup>3</sup> + 5(n + 1))", "Prvi sumand je deljiv s 3 po indukcijski predpostavki, drugi je večkratnik števila 3."),
    ],
)

vr2n4 = naloga(
    "4", "zaporedja_vrste", 12,
    r"Naloga 4 je izbirna (izberete nalogo 3 ali 4). Rešite te naloge iz zaporedij:"
    r"<br>4.1. Stranice pravokotnega trikotnika oblikujejo aritmetično zaporedje z diferenco 3. Izračunajte stranice tega trikotnika. (2 točki)"
    r"<br>4.2. Dokažite, da ima enačba \(ax^2 + 2bx + c = 0\) realne rešitve, če so realna števila \(a, b, c\) zaporedni členi aritmetičnega zaporedja. (3 točke)"
    r"<br>4.3. Koliko rešitev ima enačba \(ax^2 + 2bx + c = 0\), če so realna števila \(a, b, c\) zaporedni členi geometrijskega zaporedja? (3 točke)"
    r"<br>4.4. V zaporedju štirih realnih števil prva tri oblikujejo geometrijsko zaporedje, zadnja tri pa aritmetično zaporedje. Vsota prvega in zadnjega števila je 14, vsota srednjih dveh pa 12. Izračunajte ta štiri števila. (4 točke)",
    r"4.1. 9, 12, 15 &nbsp; 4.2. \(D = 4d^2 \ge 0\) &nbsp; 4.3. ena (dvojna) rešitev &nbsp; 4.4. \(2, 4, 8, 12\) ali \(\frac{25}{2}, \frac{15}{2}, \frac{9}{2}, \frac{3}{2}\)",
    [
        "## 4.1",
        ("a<sup>2</sup> + (a + 3)<sup>2</sup> = (a + 6)<sup>2</sup>  ⇒  a<sup>2</sup> − 6a − 27 = 0", "Pitagorov izrek, hipotenuza je najdaljša stranica."),
        ("!a = 9,  b = 12,  c = 15", "Rešitev a = −3 ni smiselna."),
        "## 4.2",
        ("a = b − d,  c = b + d", ""),
        ("D = 4b<sup>2</sup> − 4ac = 4b<sup>2</sup> − 4(b<sup>2</sup> − d<sup>2</sup>) = 4d<sup>2</sup>", ""),
        ("!D = 4d<sup>2</sup> ≥ 0", "Diskriminanta ni negativna, zato ima enačba realne rešitve."),
        "## 4.3",
        ("b<sup>2</sup> = ac  ⇒  D = 4b<sup>2</sup> − 4ac = 0", "Lastnost geometrijskega zaporedja."),
        ("!Enačba ima eno (dvojno) rešitev.", ""),
        "## 4.4",
        ("a, b, c, d:  b<sup>2</sup> = ac,  2c = b + d,  a + d = 14,  b + c = 12", ""),
        ("c = 12 − b,  d = 24 − 3b,  a = 3b − 10", ""),
        ("b<sup>2</sup> = (3b − 10)(12 − b)  ⇒  2b<sup>2</sup> − 23b + 60 = 0", ""),
        ("b = 4  ali  b = " + U("15", "2"), ""),
        ("!2, 4, 8, 12", ""),
        ("!" + U("25", "2") + ", " + U("15", "2") + ", " + U("9", "2") + ", " + U("3", "2"), ""),
    ],
)

POLE = [
    ("osnovna", 1, POLA1),
    ("visja", 1, POLA1),
    ("visja", 2, [vr2n1, vr2n2, vr2n3, vr2n4]),
]
