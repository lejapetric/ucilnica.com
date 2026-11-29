# Jesenski rok 2018, prave pole RIC: M182-401-1-1 (osnovna), M182-402-1-1 in M182-402-1-2 (višja)
# Stara oblika mature: obe ravni imata enako izpitno polo 1 (12 nalog, 80 točk), višja raven še polo 2 (4 naloge, 40 točk).
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M182-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, MEJA, LIM, BINOM, SISTEM, naloga, tabela, mreza, krivulja, parametricna, tocka, svg, MODRA, RDECA
from slike import krivulja_omejena, crta, puscica

LETO, ROK = 2018, "jesenski"
RIC = {
}
FUN = "/views/matematika/snov/funkcije/"
DN = "DA &nbsp; NE"
VR = "negativna &nbsp; enaka nič &nbsp; pozitivna"

# =================================================================== IZPITNA POLA 1 (obe ravni)
p1n1 = naloga(
    "1", "stevilske_mnozice", 7,
    r"S katerimi izmed števil 2, 3, 4, 5, 6, 8 in 9 je deljivo število 102030405060? V preglednici obkrožite pravilne odgovore."
    + tabela(["Število 102030405060 je deljivo:", ""], [[f"{z} {n}", DN] for z, n in (("z", 2), ("s", 3), ("s", 4), ("s", 5), ("s", 6), ("z", 8), ("z", 9))]),
    r"z 2: DA; s 3: DA; s 4: DA; s 5: DA; s 6: DA; z 8: NE; z 9: NE",
    [
        ("!z 2: DA,  s 5: DA", "Zadnja števka je 0."),
        ("!s 3: DA,  z 9: NE", "Vsota števk je 1 + 2 + 3 + 4 + 5 + 6 = 21, ki je deljiva s 3, ni pa deljiva z 9."),
        ("!s 4: DA", "Zadnji dve števki tvorita število 60, ki je deljivo s 4."),
        ("!s 6: DA", "Število je deljivo z 2 in s 3."),
        ("!z 8: NE", "Zadnje tri števke tvorijo število 060 = 60, ki ni deljivo z 8."),
    ],
)


def _p1n2(X, Y):
    return (crta(X, Y, -4, -2, 2, 4, MODRA) + crta(X, Y, -4, -0.5, 2, 2.5, RDECA) + crta(X, Y, -4, 1, 2, 1, "currentColor")
            + f'<text x="{X(1.2):.1f}" y="{Y(3.7):.1f}" font-size="12" font-style="italic" fill="{MODRA}">p₁</text>'
            + f'<text x="{X(1.4):.1f}" y="{Y(2.6):.1f}" font-size="12" font-style="italic" fill="{RDECA}">p₂</text>'
            + f'<text x="{X(1.5):.1f}" y="{Y(1) - 4:.1f}" font-size="12" font-style="italic" fill="currentColor">p₃</text>'
            + tocka(X, Y, 0, 1.5, "3/2", 5, -2) + tocka(X, Y, 0, 2, "2", -12, -2) + tocka(X, Y, -3, 0, "−3", -8, 14) + tocka(X, Y, -2, 0, "−2", -4, 14))


p1n2 = naloga(
    "2", "funkcije", 7,
    r"Na sliki so narisane premice \(p_1\), \(p_2\) in \(p_3\). Premica \(p_1\) poteka skozi točki \((-2, 0)\) in \((0, 2)\), premica \(p_2\) skozi točki \((-3, 0)\) in \(\left(0, \frac{3}{2}\right)\), premica \(p_3\) pa je vzporedna abscisni osi in poteka skozi točko \((0, 1)\)."
    + mreza((-4, 2), (-2, 4), _p1n2, sirina=220)
    + r"2.1. Zapišite enačbe premic \(p_1\), \(p_2\) in \(p_3\). (4)"
    r"<br>2.2. Zapišite element množice \(p_1 \cap p_2 \cap p_3\). (1)"
    r"<br>2.3. Izračunajte ploščino štirikotnika z oglišči \((-2, 0)\), \((-1, 0)\), \((0, 1)\) in \((0, 2)\). (2)",
    r"2.1. \(p_1\colon y = x + 2\), \(p_2\colon y = \frac{1}{2}x + \frac{3}{2}\), \(p_3\colon y = 1\) &nbsp; 2.2. \((-1, 1)\) &nbsp; 2.3. \(S = \dfrac{3}{2}\)",
    [
        "## 2.1",
        ("!p<sub>1</sub>: y = x + 2", "k = 2/2 = 1, n = 2."),
        ("!p<sub>2</sub>: y = " + U("1", "2") + "x + " + U("3", "2"), "k = (3/2)/3 = 1/2, n = 3/2."),
        ("!p<sub>3</sub>: y = 1", ""),
        "## 2.2",
        ("x + 2 = 1  ⇒  x = −1", "Preverimo: −1/2 + 3/2 = 1, točka leži tudi na p₂."),
        ("!(−1, 1)", ""),
        "## 2.3",
        ("S = S<sub>1</sub> − S<sub>2</sub> = " + U("2 · 2", "2") + " − " + U("1 · 1", "2"), "Štirikotnik je razlika trikotnikov z oglišči (−2, 0), (0, 0), (0, 2) in (−1, 0), (0, 0), (0, 1)."),
        ("!S = " + U("3", "2"), ""),
    ],
    snov=FUN + "linearna_razlaga.html",
)


def _p1n3(X, Y):
    return (puscica(X, Y, 0, 0, 2, -1, "a⃗", 2.1, -1.2) + puscica(X, Y, 0, 0, -1, 4, "b⃗", -1.6, 3.8, RDECA)
            + puscica(X, Y, 0, 0, -2, 1, "−a⃗", -2.9, 1.3, "currentColor") + puscica(X, Y, 0, 0, 1, 3, "a⃗ + b⃗", 1.1, 3.1, "#2a9d5c"))


p1n3 = naloga(
    "3", "vektorji_ravnina_prostor", 7,
    r"V koordinatni sistem narišite vektorje \(\vec{a} = (2, -1)\), \(\vec{b} = (-1, 4)\), nasprotni vektor vektorja \(\vec{a}\) ter vsoto vektorjev \(\vec{a}\) in \(\vec{b}\). Izračunajte dolžino najdaljšega izmed teh štirih vektorjev.",
    r"Najdaljši je \(\vec{b}\): \(|\vec{b}| = \sqrt{17}\).",
    [
        ("−a⃗ = (−2, 1),  a⃗ + b⃗ = (1, 3)", ""),
        ("@slika", mreza((-4, 4), (-2, 5), _p1n3, sirina=240)),
        ("|a⃗| = |−a⃗| = " + K("5") + ",  |b⃗| = " + K("17") + ",  |a⃗ + b⃗| = " + K("10"), ""),
        ("!|b⃗| = " + K("1 + 16") + " = " + K("17"), "Najdaljši je vektor b⃗."),
    ],
)

p1n4 = naloga(
    "4", ["algebrski_izrazi_enacbe_neenacbe", "funkcije"], 6,
    r"Brez uporabe računala poiščite vse rešitve enačb:"
    r"<br>4.1. \(x^2 + 2x + 2 = 0\) (2)"
    r"<br>4.2. \(2\sin x + 1 = 0\) (2)"
    r"<br>4.3. \(\tan x + 1 = 0\) (1)"
    r"<br>4.4. \(x^2 = 4\) (1)",
    r"4.1. \(x_{1,2} = -1 \pm \mathrm{i}\) &nbsp; 4.2. \(x = -\frac{\pi}{6} + 2k\pi\), \(x = \frac{7\pi}{6} + 2k\pi\) &nbsp; 4.3. \(x = -\frac{\pi}{4} + k\pi\) &nbsp; 4.4. \(x_{1,2} = \pm 2\) (\(k \in \mathbb{Z}\))",
    [
        "## 4.1",
        ("D = 4 − 8 = −4", "Diskriminanta je negativna: realnih rešitev ni, kompleksni sta konjugirani."),
        ("!x<sub>1,2</sub> = " + U("−2 ± 2i", "2") + " = −1 ± i", ""),
        "## 4.2",
        ("sin x = −" + U("1", "2"), ""),
        ("!x = −" + U("π", "6") + " + 2kπ,  x = " + U("7π", "6") + " + 2kπ,  k ∈ ℤ", "Sinus je negativen v 3. in 4. kvadrantu."),
        "## 4.3",
        ("!tan x = −1  ⇒  x = −" + U("π", "4") + " + kπ,  k ∈ ℤ", "Tangens ima periodo π."),
        "## 4.4",
        ("!x<sub>1,2</sub> = ±2", ""),
    ],
)


def _p1n5(X, Y):
    f = lambda x: -0.5 * (x + 2) * (x - 3)
    return (krivulja(X, Y, f, -3, 4) + tocka(X, Y, 0, 3, "A(0, 3)", -50, 4) + tocka(X, Y, -2, 0, "B(−2, 0)", -40, 16)
            + tocka(X, Y, 3, 0, "C(3, 0)", -6, 16) + tocka(X, Y, 0.5, 25 / 8, "T", 6, -4))


p1n5 = naloga(
    "5", "funkcije", 7,
    r"Na sliki je graf kvadratne funkcije \(f\), ki poteka skozi točke \(A(0, 3)\), \(B(-2, 0)\) in \(C(3, 0)\)."
    r"<br>5.1. Zapišite predpis funkcije \(f\). (3)"
    r"<br>5.2. Izračunajte koordinati temena grafa funkcije \(f\). (2)"
    r"<br>5.3. V natanko koliko točkah se sekata graf funkcije \(f\) in premica z enačbo \(y = 0\)? (1)"
    r"<br>5.4. Poiščite vse vrednosti parametra \(m \in \mathbb{R}\), za katere se graf funkcije \(f\) in premica z enačbo \(y = m\) sekata v dveh različnih točkah. (1)",
    r"5.1. \(f(x) = -\frac{1}{2}(x + 2)(x - 3)\) &nbsp; 5.2. \(T\left(\frac{1}{2}, \frac{25}{8}\right)\) &nbsp; 5.3. v dveh &nbsp; 5.4. \(m < \frac{25}{8}\)",
    [
        "## 5.1",
        ("f(x) = a(x + 2)(x − 3)", "Ničelna oblika: ničli sta −2 in 3."),
        ("3 = a · 2 · (−3)  ⇒  a = −" + U("1", "2"), "Vstavimo A(0, 3)."),
        ("!f(x) = −" + U("1", "2") + "(x + 2)(x − 3) = −" + U("1", "2") + "x<sup>2</sup> + " + U("1", "2") + "x + 3", ""),
        "## 5.2",
        ("p = " + U("−2 + 3", "2") + " = " + U("1", "2"), "Teme leži na sredini med ničlama."),
        ("!q = f(" + U("1", "2") + ") = −" + U("1", "2") + " · " + U("5", "2") + " · (−" + U("5", "2") + ") = " + U("25", "8"), ""),
        ("@slika", mreza((-4, 5), (-2, 4), _p1n5, sirina=270)),
        "## 5.3",
        ("!V dveh točkah.", "Premica y = 0 je abscisna os, f pa ima dve ničli."),
        "## 5.4",
        ("!m < " + U("25", "8"), "Parabola je odprta navzdol; vodoravna premica pod temenom jo seka dvakrat."),
    ],
    snov=FUN + "kvadratna_razlaga.html",
)


def _p1n6(X, Y):
    return (krivulja_omejena(X, Y, lambda x: 6 * x / (x * x - 4), -6, 6, -5, 5)
            + crta(X, Y, -2, -5, -2, 5, "currentColor", crtkano=True, debelina=1) + crta(X, Y, 2, -5, 2, 5, "currentColor", crtkano=True, debelina=1))


p1n6 = naloga(
    "6", ["funkcije", "diferencialni_racun"], 8,
    r"Dana je funkcija \(f\) s predpisom \(f(x) = \dfrac{6x}{x^2 - 4}\). Zapišite ničlo, pola in enačbo vodoravne asimptote grafa funkcije \(f\). Izračunajte odvod funkcije \(f\). Narišite graf funkcije \(f\) v dani koordinatni sistem.",
    r"ničla \(x = 0\), pola \(x = -2\) in \(x = 2\), asimptota \(y = 0\), \(f'(x) = \dfrac{-6(x^2 + 4)}{(x^2 - 4)^2}\)",
    [
        ("!ničla: x = 0;  pola: x = −2, x = 2", "x<sup>2</sup> − 4 = (x − 2)(x + 2)"),
        ("!vodoravna asimptota: y = 0", "Stopnja števca je manjša od stopnje imenovalca."),
        ("f′(x) = " + U("6(x<sup>2</sup> − 4) − 6x · 2x", "(x<sup>2</sup> − 4)<sup>2</sup>"), "Odvod količnika."),
        ("!f′(x) = " + U("−6(x<sup>2</sup> + 4)", "(x<sup>2</sup> − 4)<sup>2</sup>"), "Odvod je povsod negativen: funkcija na vsakem intervalu definicijskega območja pada."),
        ("@slika", mreza((-6, 6), (-5, 5), _p1n6, sirina=280)),
    ],
    snov=FUN + "racionalna_razlaga.html",
)

p1n7 = naloga(
    "7", "geometrijski_liki_telesa", 6,
    r"Imamo dve prazni cisterni, ki imata obliko valja in stojita na osnovnih ploskvah."
    r"<br>7.1. Prva cisterna ima obliko pokončnega valja s polmerom 3 dm. Vanjo nalijemo 120 litrov jabolčnega soka in jo tako napolnimo do dveh tretjin. Izračunajte višino cisterne. Rezultat zaokrožite na desetinko decimetra. (3)"
    r"<br>7.2. Druga cisterna ima obliko enakostraničnega valja (osni presek je kvadrat). Vanjo nalijemo 120 litrov jabolčnega soka in jo tako napolnimo do vrha. Izračunajte polmer cisterne. Rezultat zaokrožite na desetinko decimetra. (3)",
    r"7.1. \(v \approx 6{,}4\) dm &nbsp; 7.2. \(r \approx 2{,}7\) dm",
    [
        "## 7.1",
        ("V = " + U("3", "2") + " · 120 l = 180 dm<sup>3</sup>", "120 l je dve tretjini prostornine; 1 l = 1 dm<sup>3</sup>."),
        ("πr<sup>2</sup>v = 180  ⇒  v = " + U("180", "9π") + " = " + U("20", "π"), ""),
        ("!v ≈ 6,4 dm", ""),
        "## 7.2",
        ("v = 2r  ⇒  V = πr<sup>2</sup> · 2r = 2πr<sup>3</sup> = 120", ""),
        ("!r = " + K(U("60", "π"), 3) + " ≈ 2,7 dm", ""),
    ],
)

p1n8 = naloga(
    "8", "funkcije", 6,
    r"Dani sta funkciji \(f\) in \(g\) s predpisoma \(f(x) = 2\log_3(3x - 1) - 1\) in \(g(x) = 2\log_3(x - 1) + 3\). Izračunajte koordinati presečišča grafov funkcij \(f\) in \(g\). Presečišče zapišite.",
    r"\(P\left(\dfrac{4}{3}, 1\right)\)",
    [
        ("2log<sub>3</sub>(3x − 1) − 2log<sub>3</sub>(x − 1) = 4", "f(x) = g(x)"),
        ("log<sub>3</sub> " + U("3x − 1", "x − 1") + " = 2  ⇒  " + U("3x − 1", "x − 1") + " = 9", "Razlika logaritmov in definicija logaritma."),
        ("3x − 1 = 9x − 9  ⇒  x = " + U("4", "3"), "x > 1, zato je rešitev v definicijskem območju obeh funkcij."),
        ("y = g(" + U("4", "3") + ") = 2log<sub>3</sub> " + U("1", "3") + " + 3 = −2 + 3 = 1", ""),
        ("!P(" + U("4", "3") + ", 1)", ""),
    ],
    snov=FUN + "logaritemska_razlaga.html",
)


def _p1n9(X, Y):
    return (krivulja(X, Y, lambda x: x ** 3 / 32 - 1.5 * x, -7.5, 7.5) + tocka(X, Y, -4, 4, "(−4, 4)", -18, -8) + tocka(X, Y, 4, -4, "(4, −4)", -18, 16))


p1n9 = naloga(
    "9", ["funkcije", "diferencialni_racun", "integralski_racun"], 6,
    r"Na sliki je graf lihe funkcije, ki je polinom 3. stopnje. Lokalna ekstrema ima v \(x_1 = -4\) in \(x_2 = 4\), skozi točki \((-4, 4)\) in \((4, -4)\). V spodnji preglednici označite, ali je vrednost v prvem stolpcu pozitivna ali negativna ali enaka nič. (Glejte rešeni primer v prvi vrstici.)"
    + mreza((-8, 8), (-6, 6), _p1n9, sirina=300)
    + tabela(["", "Vrednost"], [[r"\(f(4)\)", "negativna (rešeni primer)"], [r"\(f(0)\)", VR], [r"\(f'(6)\)", VR], [r"\(f'(-4)\)", VR],
                                [r"\(\dfrac{f(2) - f(0)}{2}\)", VR], [r"\(\displaystyle\int_0^4 f(x)\,dx\)", VR], [r"\(\displaystyle\int_{-4}^4 f(x)\,dx\)", VR]]),
    r"enaka nič; pozitivna; enaka nič; negativna; negativna; enaka nič",
    [
        ("!f(0): enaka nič", "Liha funkcija poteka skozi izhodišče."),
        ("!f′(6): pozitivna", "Desno od minimuma pri x = 4 funkcija narašča."),
        ("!f′(−4): enaka nič", "V lokalnem ekstremu je odvod enak 0."),
        ("!" + U("f(2) − f(0)", "2") + ": negativna", "Na [0, 4] funkcija pada, zato je f(2) < f(0); to je smerni koeficient sekante."),
        ("!" + INT("4", "0") + " f(x) dx: negativna", "Na (0, 4] je graf pod osjo x."),
        ("!" + INT("4", "−4") + " f(x) dx: enaka nič", "Integral lihe funkcije na simetričnem intervalu je 0."),
    ],
)

p1n10 = naloga(
    "10", ["verjetnostni_racun", "mnozice"], 7,
    r"V 4. e razredu je 30 dijakov. Fizikalni krožek obiskuje 16 dijakov, astronomski krožek pa 18 dijakov tega razreda. Dva dijaka 4. e ne obiskujeta nobenega od teh dveh krožkov."
    r"<br>10.1. Koliko dijakov 4. e obiskuje fizikalni in astronomski krožek? Zapišite odgovor. (2)"
    r"<br>10.2. Izračunajte verjetnost dogodka \(A\), da naključno izbran dijak 4. e obiskuje astronomski krožek in ne obiskuje fizikalnega. (2)"
    r"<br>10.3. Izračunajte verjetnost dogodka \(B\), da med tremi naključno izbranimi dijaki 4. e vsaj eden obiskuje fizikalni krožek. (3)",
    r"10.1. 6 dijakov &nbsp; 10.2. \(P(A) = \dfrac{2}{5}\) &nbsp; 10.3. \(P(B) = \dfrac{132}{145} \approx 0{,}910\)",
    [
        "## 10.1",
        ("|F ∪ A| = 30 − 2 = 28", ""),
        ("28 = 16 + 18 − |F ∩ A|  ⇒  |F ∩ A| = 6", "Moč unije."),
        ("!Oba krožka obiskuje 6 dijakov.", ""),
        "## 10.2",
        ("18 − 6 = 12", "Le astronomski krožek."),
        ("!P(A) = " + U("12", "30") + " = " + U("2", "5"), ""),
        "## 10.3",
        ("n = " + BINOM(30, 3) + " = 4060", ""),
        ("P(B′) = " + U(BINOM(14, 3), BINOM(30, 3)) + " = " + U("364", "4060"), "Nasprotni dogodek: nihče od treh ne obiskuje fizikalnega krožka (14 dijakov)."),
        ("!P(B) = 1 − " + U("364", "4060") + " = " + U("132", "145") + " ≈ 0,910", ""),
    ],
)


def _p1n11(X, Y):
    b = 4 / math.sqrt(3)
    return (parametricna(X, Y, lambda t: 4 + 4 * math.cos(t), lambda t: 2 + b * math.sin(t), 0, 2 * math.pi)
            + tocka(X, Y, 4, 2, "S", 5, -4) + tocka(X, Y, 0, 2, "", 0, 0) + tocka(X, Y, 2, 0, "", 0, 0) + tocka(X, Y, 6, 0, "", 0, 0))


p1n11 = naloga(
    "11", "stoznice", 7,
    r"Elipsa s središčem v točki \(S(4, 2)\) se dotika ordinatne osi (ima z ordinatno osjo natanko eno skupno točko), na abscisni osi pa odreže daljico dolžine 4. Izračunajte polosi elipse in zapišite njeno enačbo. Narišite skico. Rezultati naj bodo točni.",
    r"\(a = 4\), \(b = \dfrac{4\sqrt{3}}{3}\), \(\dfrac{(x - 4)^2}{16} + \dfrac{(y - 2)^2}{\frac{16}{3}} = 1\)",
    [
        ("!a = 4", "Elipsa se dotika osi y, središče je 4 enote od nje."),
        (None, "Daljica dolžine 4 na osi x je simetrična glede na x = 4, zato elipsa poteka skozi (2, 0) in (6, 0)."),
        (U("(2 − 4)<sup>2</sup>", "16") + " + " + U("(0 − 2)<sup>2</sup>", "b<sup>2</sup>") + " = 1  ⇒  " + U("4", "b<sup>2</sup>") + " = " + U("3", "4"), ""),
        ("!b = " + U("4", K("3")) + " = " + U("4" + K("3"), "3"), ""),
        ("!" + U("(x − 4)<sup>2</sup>", "16") + " + " + U("(y − 2)<sup>2</sup>", "16/3") + " = 1", ""),
        ("@slika", mreza((-1, 9), (-2, 5), _p1n11, sirina=280)),
    ],
)

p1n12 = naloga(
    "12", ["geometrijski_liki_telesa", "zaporedja_vrste"], 6,
    r"Osnovna ploskev pokončne piramide s prostornino \(\dfrac{27}{4}\) cm³ je pravokotnik s stranicama dolžin \(a\) in \(b\). Dolžino višine te piramide označimo z \(v\). Števila \(a\), \(b\) in \(v\) v tem vrstnem redu tvorijo naraščajoče aritmetično zaporedje z diferenco \(\dfrac{3}{2}\). Izračunajte dolžine osnovnih robov in višine piramide.",
    r"\(a = 1{,}5\) cm, \(b = 3\) cm, \(v = 4{,}5\) cm",
    [
        ("a = x − " + U("3", "2") + ",  b = x,  v = x + " + U("3", "2"), ""),
        (U("(x − 3/2) · x · (x + 3/2)", "3") + " = " + U("27", "4"), "V = O · v / 3, O = ab."),
        ("4x<sup>3</sup> − 9x − 81 = 0", ""),
        ("(x − 3)(4x<sup>2</sup> + 12x + 27) = 0  ⇒  x = 3", "Kvadratni faktor nima realnih ničel (D < 0)."),
        ("!a = 1,5 cm,  b = 3 cm,  v = 4,5 cm", ""),
    ],
)

POLA1 = [p1n1, p1n2, p1n3, p1n4, p1n5, p1n6, p1n7, p1n8, p1n9, p1n10, p1n11, p1n12]

# =================================================================== IZPITNA POLA 2 (višja raven)
vr2n1 = naloga(
    "1", ["funkcije", "diferencialni_racun", "integralski_racun"], 14,
    r"Naloga 1 je obvezna. Dana je funkcija \(f\) s predpisom \(f(x) = \dfrac{1 - \cos x}{\sin^2 x}\)."
    r"<br>1.1. Zapišite definicijsko območje funkcije \(f\) in izračunajte \(\lim\limits_{x\to 0} f(x)\). (3 točke)"
    r"<br>1.2. Izračunajte abscise vseh presečišč grafa funkcije \(f\) in grafa funkcije \(g\) s predpisom \(g(x) = \dfrac{1}{\sin x}\). (3 točke)"
    r"<br>1.3. Dokažite, da funkcija \(f\) nima lokalnih ekstremov. Zapišite vse intervale naraščanja funkcije \(f\). (4 točke)"
    r"<br>1.4. Dokažite, da je ploščina območja med grafom funkcije \(f\), abscisno osjo in premicama z enačbama \(x = \dfrac{\pi}{6}\) in \(x = \dfrac{\pi}{3}\) enaka \(\dfrac{4\sqrt{3} - 6}{3}\). Nalogo rešite brez uporabe računala. (4 točke)",
    r"1.1. \(D_f = \mathbb{R} \setminus \{k\pi;\ k \in \mathbb{Z}\}\), limita \(\frac{1}{2}\) &nbsp; 1.2. \(x = \frac{\pi}{2} + 2k\pi\) &nbsp; 1.3. narašča na \((2k\pi, \pi + 2k\pi)\)",
    [
        "## 1.1",
        ("!D<sub>f</sub> = ℝ \\ {kπ; k ∈ ℤ}", "sin x ≠ 0"),
        ("f(x) = " + U("1 − cos x", "(1 − cos x)(1 + cos x)") + " = " + U("1", "1 + cos x"), "sin<sup>2</sup> x = 1 − cos<sup>2</sup> x"),
        ("!" + LIM("x→0") + " f(x) = " + U("1", "1 + 1") + " = " + U("1", "2"), ""),
        "## 1.2",
        (U("1", "1 + cos x") + " = " + U("1", "sin x") + "  ⇒  sin x − cos x = 1", ""),
        (K("2") + " sin(x − " + U("π", "4") + ") = 1  ⇒  x − " + U("π", "4") + " = " + U("π", "4") + " ali " + U("3π", "4") + " (+2kπ)", ""),
        ("!x = " + U("π", "2") + " + 2kπ,  k ∈ ℤ", "x = π + 2kπ ni v definicijskem območju."),
        "## 1.3",
        ("f′(x) = " + U("sin x", "(1 + cos x)<sup>2</sup>") + " = " + U("(1 − cos x)<sup>2</sup>", "sin<sup>3</sup> x"), ""),
        (None, "V definicijskem območju je sin x ≠ 0, zato f′(x) ≠ 0: stacionarnih točk in s tem lokalnih ekstremov ni."),
        ("!f narašča na (2kπ, π + 2kπ),  k ∈ ℤ", "Tam je sin x > 0, torej f′(x) > 0."),
        "## 1.4",
        ("∫ " + U("dx", "1 + cos x") + " = ∫ " + U("dx", "2cos<sup>2</sup>(x/2)") + " = tan " + U("x", "2") + " + C", ""),
        ("S = tan " + U("π", "6") + " − tan " + U("π", "12") + " = " + U(K("3"), "3") + " − (2 − " + K("3") + ")", "tan(π/12) = tan(π/4 − π/6) = 2 − √3"),
        ("!S = " + U("4" + K("3") + " − 6", "3"), ""),
    ],
    snov=FUN + "kotne_razlaga.html",
)

vr2n2 = naloga(
    "2", ["stevilske_mnozice", "geometrijski_liki_telesa", "verjetnostni_racun"], 13,
    r"Naloga 2 je obvezna. Rešite naslednje naloge iz kompleksnih števil."
    r"<br>2.1. Kompleksna števila \(z_1 = 1\), \(z_2 = 1 + \mathrm{i}\), \(z_3 = 1 + \mathrm{i} + \mathrm{i}^2\) in \(z_4 = 1 + \mathrm{i} + \mathrm{i}^2 + \mathrm{i}^3\) so oglišča štirikotnika v kompleksni ravnini. Izračunajte volumen telesa \(T_1\), ki nastane, če ta lik zavrtimo za 360° okoli njegove stranice. Izračunajte volumen telesa \(T_2\), ki nastane, če ta lik zavrtimo za 360° okoli njegove diagonale. (4 točke)"
    r"<br>2.2. Izračunajte \(\mathrm{i} \cdot \mathrm{i}^2 \cdot \mathrm{i}^3 \cdot \ldots \cdot \mathrm{i}^{1000}\). (3 točke)"
    r"<br>2.3. Za vsako naravno število \(n\) izračunajte \(1 + \mathrm{i} + \mathrm{i}^2 + \mathrm{i}^3 + \ldots + \mathrm{i}^n\). (4 točke)"
    r"<br>2.4. Naključno izberemo naravno število \(1 \le n \le 2018\). Izračunajte verjetnost dogodka \(A\), da velja \(1 + \mathrm{i} + \mathrm{i}^2 + \mathrm{i}^3 + \ldots + \mathrm{i}^n = 0\). (2 točki)",
    r"2.1. \(V(T_1) = \pi\), \(V(T_2) = \dfrac{\sqrt{2}\pi}{6}\) &nbsp; 2.2. 1 &nbsp; 2.4. \(P(A) = \dfrac{252}{1009}\)",
    [
        "## 2.1",
        ("z<sub>1</sub> = 1,  z<sub>2</sub> = 1 + i,  z<sub>3</sub> = i,  z<sub>4</sub> = 0", "Štirikotnik je enotski kvadrat."),
        ("!V(T<sub>1</sub>) = π · 1<sup>2</sup> · 1 = π", "Vrtenje okoli stranice da valj z r = v = 1."),
        ("!V(T<sub>2</sub>) = 2 · " + U("1", "3") + "π(" + U(K("2"), "2") + ")<sup>2</sup> · " + U(K("2"), "2") + " = " + U(K("2") + "π", "6"), "Vrtenje okoli diagonale da dvojni stožec z r = v = √2/2."),
        "## 2.2",
        ("i · i<sup>2</sup> · … · i<sup>1000</sup> = i<sup>1 + 2 + … + 1000</sup> = i<sup>500500</sup>", "1 + 2 + … + 1000 = 1000 · 1001 / 2"),
        ("!= 1", "500500 je deljivo s 4."),
        "## 2.3",
        (None, "Ker je 1 + i + i² + i³ = 0, se vsota ponavlja s periodo 4. Zapišimo n = 4k + o, o ∈ {0, 1, 2, 3}:"),
        ("!o = 0: 1;  o = 1: 1 + i;  o = 2: i;  o = 3: 0", ""),
        "## 2.4",
        ("n ∈ {3, 7, 11, …, 2015}: 504 števil", "Vsota je 0 natanko za n = 4k + 3."),
        ("!P(A) = " + U("504", "2018") + " = " + U("252", "1009"), ""),
    ],
)

vr2n3 = naloga(
    "3", "zaporedja_vrste", 13,
    r"Naloga 3 je izbirna (izberete nalogo 3 ali 4). Za vsak \(n \in \mathbb{N}\) je vsota prvih \(n\) členov zaporedja enaka \(S_n = a_1 + a_2 + a_3 + \ldots + a_n = -2n^2 + 24n\)."
    r"<br>3.1. Dokažite, da je splošni člen zaporedja \(a_n = 26 - 4n\). Dokažite, da je zaporedje aritmetično. (4 točke)"
    r"<br>3.2. Najmanj koliko členov je potrebno sešteti, da je vsota \(S_n\) negativna? Zapišite odgovor. (3 točke)"
    r"<br>3.3. Za kateri \(n \in \mathbb{N}\) je vrednost \(S_n\) največja? Kolikšna je v tem primeru vrednost \(S_n\)? (2 točki)"
    r"<br>3.4. Naj bo dano zaporedje s splošnim členom \(b_n = \dfrac{a_n}{a_{n+1}}\). Izračunajte \(\lim\limits_{n\to\infty} b_n\). Koliko členov zaporedja \(\{b_n\}\) leži zunaj \(\varepsilon\)-okolice limite, če je \(\varepsilon = 0{,}01\)? Zapišite odgovor. (4 točke)",
    r"3.2. vsaj 13 členov &nbsp; 3.3. \(S_6 = 72\) &nbsp; 3.4. limita 1, zunaj okolice leži 105 členov",
    [
        "## 3.1",
        ("a<sub>1</sub> = S<sub>1</sub> = 22 = 26 − 4 · 1", ""),
        ("a<sub>n</sub> = S<sub>n</sub> − S<sub>n−1</sub> = −2n<sup>2</sup> + 24n + 2(n − 1)<sup>2</sup> − 24(n − 1) = 26 − 4n", "Za n > 1."),
        ("!a<sub>n+1</sub> − a<sub>n</sub> = −4", "Razlika zaporednih členov je konstantna, zato je zaporedje aritmetično."),
        "## 3.2",
        ("−2n<sup>2</sup> + 24n < 0  ⇔  n(n − 12) > 0  ⇔  n > 12", ""),
        ("!Sešteti je treba vsaj 13 členov.", ""),
        "## 3.3",
        ("S<sub>n</sub> = −2(n − 6)<sup>2</sup> + 72", "Teme parabole."),
        ("!n = 6,  S<sub>6</sub> = 72", ""),
        "## 3.4",
        ("b<sub>n</sub> = " + U("26 − 4n", "22 − 4n") + "  ⇒  " + LIM("n→∞") + " b<sub>n</sub> = 1", ""),
        ("|b<sub>n</sub> − 1| = " + U("4", "|22 − 4n|") + " ≥ 0,01  ⇔  |4n − 22| ≤ 400  ⇔  n ≤ 105,5", ""),
        ("!Zunaj ε-okolice leži 105 členov.", ""),
    ],
)


def _vr4(X, Y):
    fi = math.radians(55)
    B = (math.cos(fi), math.sin(fi))
    # Os simetrije trapeza je simetrala osnovnice AB (premica skozi O pod kotom φ/2); C je zrcalna slika D čez njo
    C = (-math.sin(fi), math.cos(fi))
    A, D = (1, 0), (0, -1)
    pts = " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in (A, B, C, D))
    return (parametricna(X, Y, math.cos, math.sin, 0, 2 * math.pi, "currentColor")
            + f'<polygon points="{pts}" fill="{MODRA}" fill-opacity="0.12" stroke="{MODRA}" stroke-width="2"/>'
            + crta(X, Y, *A, *C, RDECA, crtkano=True) + crta(X, Y, *B, *D, RDECA, crtkano=True)
            + crta(X, Y, 0, 0, *B, "currentColor", debelina=1)
            + tocka(X, Y, *A, "A", 5, 14) + tocka(X, Y, *B, "B", 5, -5) + tocka(X, Y, *C, "C", -14, -4) + tocka(X, Y, *D, "D", 5, 14)
            + tocka(X, Y, 0, 0, "O", -14, 14))


vr2n4 = naloga(
    "4", ["geometrijski_liki_telesa", "funkcije"], 13,
    r"Naloga 4 je izbirna (izberete nalogo 3 ali 4). Štirikotnik je ortodiagonalen, če se njegovi diagonali sekata pod pravim kotom. Ploščina poljubnega ortodiagonalnega štirikotnika z dolžinama diagonal \(e\) in \(f\) je enaka \(S = \dfrac{ef}{2}\)."
    r"<br>Naj bodo \(A(1, 0)\), \(D(0, -1)\), \(B(x_1, y_1)\), \(y_1 > 0\), in \(C(x_2, y_2)\) take točke na enotski krožnici, da je štirikotnik \(ABCD\) trapez z osnovnicama \(AB\) in \(CD\). Diagonali trapeza se sekata v točki \(P\). Označimo z \(O\) izhodišče koordinatnega sistema in s \(\varphi\) velikost kota \(AOB\)."
    r"<br>4.1. Dokažite, da je trapez \(ABCD\) enakokrak. Narišite skico. (2 točki)"
    r"<br>4.2. Izračunajte velikosti kotov \(DCA\), \(DBA\), \(BAC\) in \(BDC\) ter dokažite, da je trapez \(ABCD\) ortodiagonalen. (5 točk)"
    r"<br>4.3. Koordinati točke \(B\) ter dolžino diagonale \(f = |BD|\) izrazite s \(\varphi\). (3 točke)"
    r"<br>4.4. Ploščino trapeza \(ABCD\) izrazite s \(\varphi\). Katero točko \(B\) na enotski krožnici bi morali izbrati, da bi bila ploščina trapeza \(ABCD\) največja? Odgovor utemeljite. (3 točke)",
    r"4.2. vsi štirje koti merijo 45° &nbsp; 4.3. \(B(\cos\varphi, \sin\varphi)\), \(f = \sqrt{\cos^2\varphi + (\sin\varphi + 1)^2}\) &nbsp; 4.4. \(S = 1 + \sin\varphi\), \(B(0, 1)\)",
    [
        "## 4.1",
        ("@slika", mreza((-1.5, 1.5), (-1.5, 1.5), _vr4, sirina=240, korak=0.5)),
        (None, "Vzporedni tetivi AB in CD odrežeta na krožnici skladna loka AD in BC (simetrala tetive AB je tudi simetrala tetive CD in je os simetrije lika). Zato sta kraka AD in BC enako dolga in trapez je enakokrak."),
        "## 4.2",
        ("∠AOD = 90°  ⇒  ∠DCA = ∠DBA = 45°", "Obodni kot nad tetivo AD je polovica središčnega kota."),
        ("∠BAC = ∠BDC = 45°", "Izmenična kota ob vzporednicah: ∠BAC = ∠DCA, ∠BDC = ∠DBA."),
        ("!∠DCA = ∠DBA = ∠BAC = ∠BDC = 45°", ""),
        ("∠APB = 180° − 45° − 45° = 90°", "V trikotniku ABP sta kota ob A in B enaka 45°. Diagonali sta pravokotni, trapez je ortodiagonalen."),
        "## 4.3",
        ("!B(cos φ, sin φ)", ""),
        ("!f = |BD| = " + K("cos<sup>2</sup> φ + (sin φ + 1)<sup>2</sup>"), ""),
        "## 4.4",
        ("S = " + U("e · f", "2") + " = " + U("f<sup>2</sup>", "2") + " = " + U("cos<sup>2</sup> φ + sin<sup>2</sup> φ + 2 sin φ + 1", "2"), "V enakokrakem trapezu sta diagonali enako dolgi: e = f."),
        ("!S = 1 + sin φ", ""),
        ("!B(0, 1)", "sin φ je največji pri φ = 90°."),
    ],
)

POLE = [
    ("osnovna", 1, POLA1),
    ("visja", 1, POLA1),
    ("visja", 2, [vr2n1, vr2n2, vr2n3, vr2n4]),
]
