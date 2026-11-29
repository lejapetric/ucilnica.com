# Spomladanski rok 2026, prave pole RIC: M261-401-1-1, M261-401-1-2 (osnovna), M261-402-1-1, M261-402-1-2 (višja)
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M261-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, V, LIM, INT, MEJA, SISTEM, naloga, tabela, mreza, krivulja, tocka, svg, graf, MODRA, RDECA
from slike import trig_graf, venn, poligon

LETO, ROK = 2026, "spomladanski"
FUN = "/views/matematika/snov/funkcije/"

# =================================================================== IZPITNA POLA 1 (brez računala)
# ------------------------------------------------------------------- A) kratke naloge (osnovna raven)
p1a1 = naloga(
    "A1", "stevilske_mnozice", 3,
    r"Števili \(126\) in \(150\) razcepite na prafaktorje ter poiščite njun največji skupni delitelj.",
    r"\(126 = 2 \cdot 3^2 \cdot 7\), \(150 = 2 \cdot 3 \cdot 5^2\), \(D(126, 150) = 6\)",
    [
        ("!126 = 2 · 63 = 2 · 3 · 21 = 2 · 3<sup>2</sup> · 7", "126 zaporedoma delimo s praštevili 2, 3, 3 in 7."),
        ("!150 = 2 · 75 = 2 · 3 · 25 = 2 · 3 · 5<sup>2</sup>", "Enako razcepimo 150."),
        ("!D(126, 150) = 2 · 3 = 6", "Vzamemo skupne prafaktorje z manjšim eksponentom: 2 in 3 (7 in 5 nista skupna)."),
    ],
)

p1a2 = naloga(
    "A2", "stevilske_mnozice", 2,
    r"Izračunajte \(\dfrac{5}{6} : 0{,}\overline{5}\) in rešitev zapišite v obliki okrajšanega ulomka.",
    r"\(\dfrac{3}{2}\)",
    [
        ("0,<span style=\"text-decoration:overline\">5</span> = " + U("5", "9"), "Periodično decimalno število z eno periodično števko: števka deljeno z 9."),
        (U("5", "6") + " : " + U("5", "9") + " = " + U("5", "6") + " · " + U("9", "5"), "Deljenje z ulomkom je množenje z obratno vrednostjo."),
        ("!= " + U("9", "6") + " = " + U("3", "2"), "Okrajšamo s 5 in nato s 3."),
    ],
)

p1a3 = naloga(
    "A3", "funkcije", 2,
    r"Rešite enačbo \(2^{x-1} - 4 = 0\).",
    r"\(x = 3\)",
    [
        ("2<sup>x − 1</sup> = 4 = 2<sup>2</sup>", "Prenesemo 4 na desno in ga zapišemo kot potenco z osnovo 2."),
        ("x − 1 = 2", "Potenci z enako osnovo sta enaki, ko sta enaka eksponenta."),
        ("!x = 3", ""),
    ],
    snov=FUN + "eksponentna_razlaga.html",
)

p1a4 = naloga(
    "A4", "funkcije", 2,
    r"Na sliki je narisan graf funkcije \(f(x) = A\cos x + B\). Zapišite vrednosti \(A\) in \(B\)."
    + trig_graf([(lambda x: 3 * math.cos(x) - 1, MODRA)], (-5.3, 5.3), (-4.5, 2.5), opis="Graf funkcije f(x) = A cos x + B"),
    r"\(A = 3\), \(B = -1\)",
    [
        ("y<sub>max</sub> = 2,  y<sub>min</sub> = −4", "Z grafa odčitamo največjo in najmanjšo vrednost (vsak razdelek na osi y je 1)."),
        ("!B = " + U("2 + (−4)", "2") + " = −1", "B je premik navzgor ali navzdol: sredina med največjo in najmanjšo vrednostjo."),
        ("!A = " + U("2 − (−4)", "2") + " = 3", "|A| je amplituda. Pri x = 0 je vrednost največja (2), kar se ujema s cos 0 = 1, zato je A pozitiven."),
    ],
    snov=FUN + "kotne_razlaga.html",
)

p1a5 = naloga(
    "A5", "stoznice", 3,
    r"Zapišite enačbo krožnice s središčem \(S(2, 2)\), ki poteka skozi koordinatno izhodišče.",
    r"\((x - 2)^2 + (y - 2)^2 = 8\)",
    [
        ("(x − 2)<sup>2</sup> + (y − 2)<sup>2</sup> = r<sup>2</sup>", "Enačba krožnice s središčem S(p, q): (x − p)² + (y − q)² = r²."),
        ("r<sup>2</sup> = (0 − 2)<sup>2</sup> + (0 − 2)<sup>2</sup> = 8", "Krožnica gre skozi O(0, 0): vstavimo x = 0 in y = 0."),
        ("!(x − 2)<sup>2</sup> + (y − 2)<sup>2</sup> = 8", ""),
    ],
)

p1a6 = naloga(
    "A6", "funkcije", 2,
    r"Izračunajte limiti \(\displaystyle\lim_{x \to -1} \frac{x + 1}{x^2 - 1}\) in \(\displaystyle\lim_{x \to \infty} \frac{x + 1}{x^2 - 1}\).",
    r"\(-\dfrac{1}{2}\) in \(0\)",
    [
        (LIM("x→−1") + " " + U("x + 1", "(x − 1)(x + 1)") + " = " + LIM("x→−1") + " " + U("1", "x − 1"),
         "Vstavljanje da 0/0, zato imenovalec razstavimo kot razliko kvadratov in okrajšamo x + 1."),
        ("!= " + U("1", "−2") + " = −" + U("1", "2"), "Vstavimo x = −1."),
        ("!" + LIM("x→∞") + " " + U("x + 1", "x<sup>2</sup> − 1") + " = 0", "Stopnja števca (1) je manjša od stopnje imenovalca (2), zato gre ulomek proti 0."),
    ],
    snov=FUN + "racionalna_razlaga.html",
)

p1a7 = naloga(
    "A7", "integralski_racun", 3,
    r"Izračunajte vrednost določenega integrala \(\displaystyle\int_0^1 \left(x + \mathrm{e}^x\right) \mathrm{d}x\).",
    r"\(\mathrm{e} - \dfrac{1}{2}\)",
    [
        (INT("1", "0") + " (x + e<sup>x</sup>) dx = (" + U("x<sup>2</sup>", "2") + " + e<sup>x</sup>)" + MEJA("1", "0"),
         "Nedoločeni integral: x²/2 + eˣ (integral vsote je vsota integralov)."),
        ("= (" + U("1", "2") + " + e) − (0 + 1)", "Newton-Leibnizova formula: vrednost pri zgornji meji minus vrednost pri spodnji meji. Pozor: e⁰ = 1."),
        ("!= e − " + U("1", "2"), ""),
    ],
)

p1a8 = naloga(
    "A8", "kombinatorika", 3,
    r"Na pevski reviji bodo nastopili 3 pevski zbori iz Slovenije, 2 zbora iz Hrvaške in 1 iz Italije. Na koliko načinov "
    r"lahko organizator določi vrstni red nastopov vseh šestih zborov, če mora kot prvi in zadnji na programu obvezno "
    r"nastopati eden od slovenskih zborov?",
    r"\(144\)",
    [
        ("3 · 2 = 6", "Prvo mesto: eden od 3 slovenskih zborov, zadnje mesto: eden od preostalih 2 slovenskih zborov."),
        ("4! = 24", "Preostali 4 zbori (1 slovenski, 2 hrvaška, 1 italijanski) se na srednja 4 mesta razporedijo poljubno."),
        ("!6 · 24 = 144", "Pravilo produkta."),
    ],
)

# ------------------------------------------------------------------- B) krajše strukturirane naloge (osnovna in višja raven)
TRDITVE1 = [
    (r"\(\mathcal{A} = \{1, 5\}\)", "NE (rešeni primer)"),
    (r"\(2 \in \mathcal{B}\)", "DA"),
    (r"\(\mathcal{A} \cup \mathcal{B} = \{1, 2, 3, 4, 5, 6, 7, 8, 9\}\)", "NE"),
    (r"Moč množice \(\mathcal{A} \cap \mathcal{B}\) je 2.", "DA"),
    (r"\(\mathcal{B} - \mathcal{A} = \{3, 7, 8\}\)", "DA"),
    (r"\(\mathcal{A}^C = \{3, 7, 8\}\)", "NE"),
    (r"\(\{1, 3\} \in \mathcal{A} \times \mathcal{B}\)", "NE"),
    (r"\((1, 3) \in \mathcal{A} \times \mathcal{B}\)", "DA"),
]

p1b1 = naloga(
    "B1", "mnozice", 7,
    r"Na sliki so dane univerzalna množica \(\mathcal{U}\) ter množici \(\mathcal{A}\) in \(\mathcal{B}\)."
    + venn([(105, 80, "1"), (110, 140, "5")], [(170, 80, "2"), (170, 140, "9")], [(232, 80, "3"), (240, 140, "7"), (215, 168, "8")],
           [(36, 180, "4"), (310, 180, "6")])
    + r"Za vsako trditev ugotovite, ali je pravilna (DA) ali nepravilna (NE). Prva trditev je rešeni primer."
    + tabela(["Trditev", "DA / NE"], [[t, ""] for t, _ in TRDITVE1]),
    "2. DA, 3. NE, 4. DA, 5. DA, 6. NE, 7. NE, 8. DA",
    [
        ("𝒜 = {1, 2, 5, 9},  ℬ = {2, 3, 7, 8, 9},  𝒰 = {1, 2, …, 9}", "Z diagrama preberemo elemente. Pozor: 4 in 6 sta v 𝒰, a zunaj obeh krogov."),
        ("!2 ∈ ℬ: DA", "2 leži v preseku, torej tudi v ℬ."),
        ("!𝒜 ∪ ℬ = {1, 2, 3, 5, 7, 8, 9}: NE", "Unija ne vsebuje 4 in 6."),
        ("!𝒜 ∩ ℬ = {2, 9}, moč 2: DA", "Moč množice je število njenih elementov."),
        ("!ℬ − 𝒜 = {3, 7, 8}: DA", "Elementi ℬ, ki niso v 𝒜."),
        ("!𝒜<sup>C</sup> = 𝒰 − 𝒜 = {3, 4, 6, 7, 8}: NE", "Komplement vsebuje tudi 4 in 6."),
        ("!{1, 3} ∈ 𝒜 × ℬ: NE", "Elementi kartezičnega produkta so urejeni pari (a, b), ne množice."),
        ("!(1, 3) ∈ 𝒜 × ℬ: DA", "1 ∈ 𝒜 in 3 ∈ ℬ."),
    ],
)


def _b2_resitev(X, Y):
    f = lambda x: 4 * x * x + 8 * x - 5
    return (krivulja(X, Y, f, -3.0, 1.0)
            + tocka(X, Y, -2.5, 0, "x₁", -10, 14) + tocka(X, Y, 0.5, 0, "x₂", 2, 14)
            + tocka(X, Y, 0, -5, "N(0, −5)", 5, 4) + tocka(X, Y, -1, -9, "T(−1, −9)", 6, 4))


p1b2 = naloga(
    "B2", "funkcije", 7,
    r"Dana je kvadratna funkcija \(f(x) = 4x^2 + 8x - 5\). Izračunajte ničli, koordinati temena in začetno vrednost "
    r"funkcije ter narišite njen graf. Funkcijo \(f\) zapišite še v temenski obliki."
    r"<br>Ničli (2 točki), teme (2 točki), začetna vrednost (1 točka), graf (1 točka), temenska oblika (1 točka).",
    r"ničli \(x_1 = -\dfrac{5}{2}\), \(x_2 = \dfrac{1}{2}\); teme \(T(-1, -9)\); začetna vrednost \(-5\); \(f(x) = 4(x + 1)^2 - 9\)",
    [
        ("x<sub>1,2</sub> = " + U("−8 ± " + K("64 + 80"), "8") + " = " + U("−8 ± 12", "8"), "Formula za rešitvi kvadratne enačbe: D = b² − 4ac = 64 + 80 = 144."),
        ("!x<sub>1</sub> = −" + U("5", "2") + ",  x<sub>2</sub> = " + U("1", "2"), ""),
        ("p = −" + U("b", "2a") + " = −" + U("8", "8") + " = −1,  q = f(−1) = 4 − 8 − 5 = −9", "Abscisa temena p = −b/(2a), ordinata je vrednost funkcije v p."),
        ("!T(−1, −9)", ""),
        ("!f(0) = −5", "Začetna vrednost je prosti člen c."),
        ("@slika", mreza((-4, 3), (-10, 3), _b2_resitev, sirina=260)),
        ("!f(x) = 4(x + 1)<sup>2</sup> − 9", "Temenska oblika f(x) = a(x − p)² + q."),
    ],
    snov=FUN + "kvadratna_razlaga.html",
)

p1b3 = naloga(
    "B3", "funkcije", 6,
    r"Dana je linearna funkcija \(f(x) = (m - 2)x + m - 1\). Za vsak primer posebej določite vrednost parametra \(m\), da bo veljalo:"
    r"<br>3.1. graf funkcije \(f\) seka ordinatno os pri \(3\), (1 točka)"
    r"<br>3.2. funkcija \(f\) je strogo naraščajoča, (1 točka)"
    r"<br>3.3. ničla funkcije \(f\) je \(-3\), (2 točki)"
    r"<br>3.4. graf funkcije \(f\) je vzporeden s simetralo sodih kvadrantov. (2 točki)",
    r"3.1. \(m = 4\) &nbsp; 3.2. \(m > 2\) &nbsp; 3.3. \(m = \dfrac{5}{2}\) &nbsp; 3.4. \(m = 1\)",
    [
        "## 3.1",
        ("m − 1 = 3  ⇒  m = 4", "Graf seka ordinatno os v začetni vrednosti n = f(0) = m − 1."),
        ("!m = 4", ""),
        "## 3.2",
        ("!m − 2 > 0  ⇒  m > 2", "Linearna funkcija je strogo naraščajoča, ko je smerni koeficient k pozitiven."),
        "## 3.3",
        ("f(−3) = (m − 2)(−3) + m − 1 = 0", "Ničla −3 pomeni f(−3) = 0."),
        ("−3m + 6 + m − 1 = 0  ⇒  −2m = −5", ""),
        ("!m = " + U("5", "2"), ""),
        "## 3.4",
        ("m − 2 = −1", "Simetrala sodih kvadrantov (2. in 4.) je premica y = −x s smernim koeficientom −1; vzporedni premici imata enak smerni koeficient."),
        ("!m = 1", ""),
    ],
    snov=FUN + "linearna_razlaga.html",
)

p1b4 = naloga(
    "B4", "funkcije", 8,
    r"Rešite enačbi:<br>4.1. \(\log_2(x + 1) = 3\) (2 točki)<br>4.2. \(\log(x + 1) + 2\log(x - 2) = 3\log x\) (6 točk)",
    r"4.1. \(x = 7\) &nbsp; 4.2. Enačba nima rešitve.",
    [
        "## 4.1",
        ("x + 1 = 2<sup>3</sup> = 8", "Definicija logaritma: log₂ a = 3 pomeni a = 2³."),
        ("!x = 7", "Preverimo: x + 1 = 8 > 0."),
        "## 4.2",
        ("x > 2", "Pogoji: x + 1 > 0, x − 2 > 0 in x > 0. Vsi veljajo hkrati za x > 2."),
        ("log(x + 1) + log(x − 2)<sup>2</sup> = log x<sup>3</sup>", "Logaritem potence: n log a = log aⁿ."),
        ("log((x + 1)(x − 2)<sup>2</sup>) = log x<sup>3</sup>", "Vsota logaritmov je logaritem produkta."),
        ("(x + 1)(x<sup>2</sup> − 4x + 4) = x<sup>3</sup>", "Logaritma sta enaka, ko sta enaka argumenta."),
        ("x<sup>3</sup> − 3x<sup>2</sup> + 4 = x<sup>3</sup>  ⇒  3x<sup>2</sup> = 4", "Zmnožimo in uredimo."),
        ("x<sub>1,2</sub> = ±" + U("2" + K("3"), "3") + " ≈ ±1,15", ""),
        ("!Enačba nima rešitve.", "Nobena od rešitev ne izpolnjuje pogoja x > 2 (pri 1,15 je x − 2 negativen)."),
    ],
    snov=FUN + "logaritemska_razlaga.html",
)

p1b5 = naloga(
    "B5", "stevilske_mnozice", 6,
    r"Rešite enačbo v množici kompleksnih števil: \(|z|^2 - \mathrm{i}(2 + \mathrm{i}) = z + 7\).",
    r"\(z_1 = 2 - 2\mathrm{i}\), \(z_2 = -1 - 2\mathrm{i}\)",
    [
        ("z = x + iy,  |z|<sup>2</sup> = x<sup>2</sup> + y<sup>2</sup>", "Kompleksno število zapišemo z realnim in imaginarnim delom."),
        ("x<sup>2</sup> + y<sup>2</sup> − 2i − i<sup>2</sup> = x + iy + 7", "Odpravimo oklepaj: i(2 + i) = 2i + i²."),
        ("x<sup>2</sup> + y<sup>2</sup> + 1 − 2i = x + 7 + iy", "i² = −1."),
        (SISTEM("x<sup>2</sup> + y<sup>2</sup> + 1 = x + 7", "−2 = y"), "Kompleksni števili sta enaki, ko imata enaka realna in enaka imaginarna dela."),
        ("x<sup>2</sup> + 4 + 1 = x + 7  ⇒  x<sup>2</sup> − x − 2 = 0", "Vstavimo y = −2."),
        ("(x − 2)(x + 1) = 0  ⇒  x<sub>1</sub> = 2,  x<sub>2</sub> = −1", "Vietovo pravilo."),
        ("!z<sub>1</sub> = 2 − 2i,  z<sub>2</sub> = −1 − 2i", ""),
    ],
)

p1b6 = naloga(
    "B6", ["funkcije", "integralski_racun"], 6,
    r"Dana je funkcija: \(f(x) = \begin{cases} \sin x; & x \ge 0 \\ -\sin x; & x \le 0 \end{cases}\)"
    r"<br>6.1. Narišite graf funkcije \(f\). (2 točki)"
    + trig_graf([], (-6.3, 6.3), (-1.5, 1.5), korak_pol=2, visina=170, prazen=True, opis="Koordinatni sistem za risanje")
    + r"6.2. Zapišite predpis funkcije \(g\), za katero velja \(g(0) = 0\) in \(g'(x) = f(x)\) za vsak \(x \in \mathbb{R}\). (4 točke)",
    r"6.2. \(g(x) = \begin{cases} 1 - \cos x; & x \ge 0 \\ \cos x - 1; & x < 0 \end{cases}\)",
    [
        "## 6.1",
        ("f(x) = sin |x|", "Za x ≤ 0 je −sin x = sin(−x), zato je graf za negativne x zrcalna slika sinusa čez os y (soda funkcija)."),
        ("@slika", trig_graf([(lambda x: math.sin(abs(x)), MODRA)], (-6.3, 6.3), (-1.5, 1.5), korak_pol=2, visina=170, opis="Graf f(x) = sin |x|")),
        "## 6.2",
        ("x ≥ 0:  g(x) = ∫ sin x dx = −cos x + C<sub>1</sub>", "g je primitivna funkcija f na vsakem delu posebej."),
        ("x < 0:  g(x) = ∫ (−sin x) dx = cos x + C<sub>2</sub>", ""),
        ("g(0) = 0:  −1 + C<sub>1</sub> = 0  ⇒  C<sub>1</sub> = 1,   1 + C<sub>2</sub> = 0  ⇒  C<sub>2</sub> = −1", "Pogoj g(0) = 0 uporabimo za oba dela, saj mora biti g zvezna v 0."),
        ("!g(x) = 1 − cos x za x ≥ 0,  g(x) = cos x − 1 za x < 0", ""),
    ],
    snov="/views/matematika/snov/integralski_racun/integralski_racun_razlaga.html",
)

# ------------------------------------------------------------------- C) strukturirane naloge (višja raven)
def _c1_graf(X, Y):
    f = lambda x: (x ** 3 - 3 * x ** 2 + 4) / (x - 1) ** 2
    return (krivulja(X, Y, f, -3.5, 0.55) + krivulja(X, Y, f, 1.5, 7)
            + krivulja(X, Y, lambda x: x - 1, -3.5, 7, RDECA)
            + f'<line x1="{X(1):.1f}" y1="{Y(-6):.1f}" x2="{X(1):.1f}" y2="{Y(8):.1f}" stroke="currentColor" stroke-dasharray="5 4"/>'
            + tocka(X, Y, -1, 0, "−1", -14, 14) + tocka(X, Y, 2, 0, "A(2, 0)", 4, 14) + tocka(X, Y, 3, 1, "B(3, 1)", 6, 12))


vr1c1 = naloga(
    "C1", ["funkcije", "diferencialni_racun"], 10,
    r"Dana je funkcija \(f(x) = \dfrac{x^3 - 3x^2 + 4}{(x - 1)^2}\)."
    r"<br>1.1. Izračunajte ničle, pole, stacionarne točke, prevoje in asimptoto funkcije \(f\). (9 točk)"
    r"<br>1.2. Narišite graf funkcije \(f\). (1 točka)",
    r"1.1. ničli \(-1\) in \(2\); pol \(x = 1\); stacionarna točka \(A(2, 0)\); prevoj \(B(3, 1)\); asimptota \(y = x - 1\)",
    [
        "## Ničle in pol",
        ("x<sup>3</sup> − 3x<sup>2</sup> + 4 = (x + 1)(x − 2)<sup>2</sup>", "Kandidate za ničle iščemo med delitelji 4: števec je 0 pri x = −1 in x = 2 (Hornerjev algoritem)."),
        ("!ničli: x<sub>1</sub> = −1,  x<sub>2</sub> = 2 (dvojna)", ""),
        ("!pol: x = 1 (dvojni, sode stopnje)", "Ničla imenovalca, ki ni ničla števca."),
        "## Stacionarne točke",
        ("f′(x) = " + U("(3x<sup>2</sup> − 6x)(x − 1)<sup>2</sup> − (x<sup>3</sup> − 3x<sup>2</sup> + 4) · 2(x − 1)", "(x − 1)<sup>4</sup>"), "Odvod količnika."),
        ("f′(x) = " + U("x<sup>3</sup> − 3x<sup>2</sup> + 6x − 8", "(x − 1)<sup>3</sup>") + " = " + U("(x − 2)(x<sup>2</sup> − x + 4)", "(x − 1)<sup>3</sup>"),
         "Okrajšamo z x − 1 in uredimo števec."),
        ("x<sup>2</sup> − x + 4 = 0:  D = 1 − 16 < 0", "Kvadratni faktor nima realnih ničel, zato je stacionarna točka le ena."),
        ("!A(2, 0)", "f′(2) = 0, f(2) = 0."),
        "## Prevoj",
        ("f″(x) = " + U("−6x + 18", "(x − 1)<sup>4</sup>") + " = 0  ⇒  x = 3", "Drugi odvod spremeni predznak pri x = 3."),
        ("!B(3, 1)", "f(3) = (27 − 27 + 4)/4 = 1."),
        "## Asimptota",
        ("(x<sup>3</sup> − 3x<sup>2</sup> + 4) : (x<sup>2</sup> − 2x + 1) = x − 1, ostanek −3x + 5", "Stopnja števca je za 1 večja od stopnje imenovalca, zato je asimptota poševna premica: količnik pri deljenju."),
        ("!y = x − 1", ""),
        "## 1.2",
        ("@slika", mreza((-4, 7), (-6, 8), _c1_graf, sirina=300)),
    ],
    snov=FUN + "racionalna_razlaga.html",
)


def _c2_slika():
    # pravokotni trikotnik: C spodaj desno, B spodaj levo, A zgoraj; kot pri A je 30°
    Cx, Cy, Bx, By = 230, 300, 60, 300
    Ax, Ay = 230, 300 - 170 * math.sqrt(3)
    d = [f'<polygon points="{Bx},{By} {Cx},{Cy} {Ax:.1f},{Ay:.1f}" fill="none" stroke="currentColor" stroke-width="1.6"/>']
    # lomljena črta: iz B pravokotno na AC (to je BC), nato pravokotno na AB, nato na AC ...
    px, py = Bx, By
    na_ac = True
    tocke = [(Bx, By)]
    for _ in range(12):
        if na_ac:  # pravokotno na AC (navpična stranica): vodoravno do x = Cx
            qx, qy = Cx, py
        else:  # pravokotno na AB
            ux, uy = (Ax - Bx), (Ay - By)
            dl = math.hypot(ux, uy)
            ux, uy = ux / dl, uy / dl
            t = (px - Bx) * ux + (py - By) * uy
            qx, qy = Bx + t * ux, By + t * uy
        tocke.append((qx, qy))
        px, py, na_ac = qx, qy, not na_ac
    for (x1, y1), (x2, y2) in zip(tocke, tocke[1:]):
        d.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="currentColor" stroke-dasharray="5 4"/>')
    for i, ((x1, y1), (x2, y2)) in enumerate(list(zip(tocke, tocke[1:]))[:4]):
        d.append(f'<text x="{(x1 + x2) / 2 - 4:.1f}" y="{(y1 + y2) / 2 - 5:.1f}" font-size="12" font-style="italic" fill="currentColor">d<tspan font-size="9" dy="3">{i + 1}</tspan></text>')
    d += [f'<text x="{Bx - 14}" y="{By + 14}" font-size="13" fill="currentColor">B</text>',
          f'<text x="{Cx + 6}" y="{Cy + 14}" font-size="13" fill="currentColor">C</text>',
          f'<text x="{Ax + 6:.1f}" y="{Ay + 4:.1f}" font-size="13" fill="currentColor">A</text>']
    return svg(270, 320, "".join(d), "Pravokotni trikotnik z lomljeno črto")


vr1c2 = naloga(
    "C2", ["geometrijski_liki_telesa", "zaporedja_vrste"], 10,
    r"Na sliki je narisan pravokotni trikotnik \(ABC\) s hipotenuzo \(c\), v katerem notranji koti \(\alpha = \sphericalangle BAC\), "
    r"\(\beta = \sphericalangle CBA\) in \(\gamma = \sphericalangle ACB\) po vrsti tvorijo naraščajoče aritmetično zaporedje. "
    r"Trikotniku je včrtana lomljena črta, ki se začne v točki \(B\) in gre vsakokrat pravokotno do nasprotne stranice. "
    r"(Slika ni narisana v merilu.)" + _c2_slika()
    + r"2.1. Izračunajte velikosti kotov \(\alpha\) in \(\beta\). (2 točki)"
    r"<br>2.2. Izrazite dolžine daljic \(d_1\), \(d_2\) in \(d_3\) z dolžino hipotenuze \(c\). (4 točke)"
    r"<br>2.3. Natančno izračunajte dolžino hipotenuze \(c\), če je \(\displaystyle\sum_{k=1}^{\infty} d_k = 12\). (4 točke)",
    r"2.1. \(\alpha = 30^\circ\), \(\beta = 60^\circ\) &nbsp; 2.2. \(d_1 = \dfrac{c}{2}\), \(d_2 = \dfrac{c\sqrt{3}}{4}\), "
    r"\(d_3 = \dfrac{3c}{8}\) &nbsp; 2.3. \(c = 24 - 12\sqrt{3}\)",
    [
        "## 2.1",
        ("γ = 90°,  α + β + γ = 180°,  β − α = γ − β", "γ je pravi kot (hipotenuza je c). Zaporedje je aritmetično, zato je β sredina med α in γ."),
        ("3β = 180°  ⇒  β = 60°", "Vsota α + β + γ = (β − d) + β + (β + d) = 3β."),
        ("!α = 30°,  β = 60°", ""),
        "## 2.2",
        ("!d<sub>1</sub> = a = c · sin α = " + U("c", "2"), "d₁ je kateta BC, ki leži nasproti kota α = 30°."),
        ("!d<sub>2</sub> = d<sub>1</sub> · sin 60° = " + U("c" + K("3"), "4"), "d₂ je višina na hipotenuzo iz C: v pravokotnem trikotniku z d₁ kot hipotenuzo leži nasproti kota β = 60°."),
        ("!d<sub>3</sub> = d<sub>2</sub> · sin 60° = " + U("3c", "8"), "Vsak naslednji pravokotni trikotnik je podoben prejšnjemu, z razmerjem √3/2."),
        "## 2.3",
        ("d<sub>1</sub> + d<sub>2</sub> + d<sub>3</sub> + … = " + U("c", "2") + " + " + U("c" + K("3"), "4") + " + " + U("3c", "8") + " + … = 12",
         "Dolžine tvorijo geometrijsko zaporedje s količnikom k = √3/2; ker je |k| < 1, je vrsta konvergentna."),
        (U("d<sub>1</sub>", "1 − k") + " = " + U(U("c", "2"), "1 − " + U(K("3"), "2")) + " = " + U("c", "2 − " + K("3")) + " = 12", "Vsota neskončne geometrijske vrste: a₁/(1 − k)."),
        ("!c = 12(2 − " + K("3") + ") = 24 − 12" + K("3"), ""),
    ],
)

# =================================================================== IZPITNA POLA 2 (z računalom)
# ------------------------------------------------------------------- A) kratke naloge
p2a1 = naloga(
    "A1", "potence_koreni", 2,
    r"Zapišite izraz \(\sqrt[3]{x} \cdot \sqrt{x}\) v obliki potence \(x^q\), kjer je \(q \in \mathbb{Q}\).",
    r"\(x^{\frac{5}{6}}\)",
    [
        (K("x", 3) + " · " + K("x") + " = x<sup>1/3</sup> · x<sup>1/2</sup>", "Koren zapišemo kot potenco z ulomljenim eksponentom: ⁿ√x = x^(1/n)."),
        ("!= x<sup>1/3 + 1/2</sup> = x<sup>5/6</sup>", "Potenci z enako osnovo zmnožimo tako, da eksponenta seštejemo."),
    ],
)

p2a2_trikotnik = [(70, 20), (300, 135), (20, 210)]
p2a2 = naloga(
    "A2", "geometrija_ravnina_prostor", 2,
    r"Danemu trikotniku konstruirajte očrtano krožnico." + poligon(p2a2_trikotnik, sirina=320, visina=230),
    r"Središče očrtane krožnice je presečišče simetral stranic; polmer je razdalja od središča do oglišča.",
    [
        (None, "Narišemo simetrali dveh stranic: s šestilom iz obeh krajišč stranice zarišemo loka z enakim polmerom (večjim od polovice stranice) in skozi presečišči lokov potegnemo premico."),
        (None, "Presečišče simetral je središče S očrtane krožnice (enako oddaljeno od vseh treh oglišč)."),
        ("!krožnica s središčem S in polmerom |SA|", "S šestilom iz S narišemo krožnico skozi oglišča. Trikotnik je topokoten, zato S leži zunaj trikotnika."),
    ],
)


def _p2a3(X, Y):
    f = lambda x: (x - 2) / (x + 1)
    return (krivulja(X, Y, f, -6, -1.35) + krivulja(X, Y, f, -0.7, 6))


p2a3 = naloga(
    "A3", "funkcije", 3,
    r"Na sliki je graf racionalne funkcije \(f(x) = \dfrac{x - 2}{x + 1}\)." + mreza((-6, 6), (-5, 5), _p2a3, sirina=280)
    + r"Zapišite interval, na katerem je funkcija negativna, definicijsko območje funkcije \(f\) in enačbo vodoravne asimptote.",
    r"\(f(x) < 0\) na \((-1, 2)\); \(D_f = \mathbb{R} \setminus \{-1\}\) oziroma \((-\infty, -1) \cup (-1, \infty)\); \(y = 1\)",
    [
        ("!f(x) < 0 za x ∈ (−1, 2)", "Ničla je 2, pol je −1. Med njima je graf pod abscisno osjo."),
        ("!D<sub>f</sub> = ℝ − {−1}", "Imenovalec ne sme biti 0: x + 1 ≠ 0."),
        ("!y = 1", "Števec in imenovalec sta iste stopnje, asimptota je kvocient vodilnih koeficientov 1/1."),
    ],
    snov=FUN + "racionalna_razlaga.html",
)

p2a4 = naloga(
    "A4", "funkcije", 3,
    r"Zapišite količnik in ostanek pri deljenju polinoma \(p(x) = 3x^3 + x^2 - 8x + 4\) s polinomom \(q(x) = x - 2\).",
    r"količnik \(3x^2 + 7x + 6\), ostanek \(16\)",
    [
        (tabela(["", "3", "1", "−8", "4"], [["2", "", "6", "14", "12"], ["", "3", "7", "6", "<b>16</b>"]]),
         "Hornerjev algoritem pri x = 2: vodilni koeficient prepišemo, nato vsakič pomnožimo z 2 in prištejemo naslednjemu koeficientu."),
        ("!k(x) = 3x<sup>2</sup> + 7x + 6,  r = 16", "Zadnje število je ostanek, ostala so koeficienti količnika (za stopnjo nižji)."),
    ],
    snov=FUN + "polinomska_razlaga.html",
)

p2a5 = naloga(
    "A5", "geometrijski_liki_telesa", 2,
    r"Dani so trije liki: kvadrat s stranico 1, enakostranični trikotnik s stranico 1 in krog s polmerom 1. "
    r"Zapišite, kateri lik ima največjo ploščino in kateri najmanjšo.",
    "največja ploščina: krog; najmanjša ploščina: enakostranični trikotnik",
    [
        ("S<sub>kv</sub> = 1,  S<sub>tr</sub> = " + U(K("3"), "4") + " ≈ 0,43,  S<sub>kr</sub> = π ≈ 3,14", "Ploščine: a², a²√3/4 in πr²."),
        ("!največja: krog,  najmanjša: enakostranični trikotnik", ""),
    ],
)

p2a6 = naloga(
    "A6", "potence_koreni", 2,
    r"Izračunajte vrednost spodnjega izraza. Rezultat zapišite v obliki \(A \cdot 10^B\), kjer je \(A\) število med 1 in 10, "
    r"\(B\) pa celo število. Število \(A\) zaokrožite na tri mesta."
    r"\[0{,}67 \cdot 10^{-10} \cdot \frac{5{,}97 \cdot 10^{24} \cdot 7{,}35 \cdot 10^{22}}{\left(3{,}84 \cdot 10^{6}\right)^2}\]",
    r"\(1{,}99 \cdot 10^{24}\)",
    [
        (U("0,67 · 5,97 · 7,35", "3,84<sup>2</sup>") + " = " + U("29,399…", "14,7456") + " ≈ 1,994", "Posebej izračunamo števila pred potencami (z računalom)."),
        ("10<sup>−10 + 24 + 22 − 12</sup> = 10<sup>24</sup>", "Eksponente seštejemo, eksponent imenovalca (6 · 2 = 12) odštejemo."),
        ("!≈ 1,99 · 10<sup>24</sup>", "Zaokrožimo na tri mesta (tri veljavne števke)."),
    ],
)

p2a7 = naloga(
    "A7", "algebrski_izrazi_enacbe_neenacbe", 3,
    r"Poenostavite dani algebrski izraz: \(\left(1 - \dfrac{x - 2}{x + 2}\right) \cdot \dfrac{x^2 - 4}{4}\).",
    r"\(x - 2\)",
    [
        ("1 − " + U("x − 2", "x + 2") + " = " + U("x + 2 − x + 2", "x + 2") + " = " + U("4", "x + 2"), "Razširimo na skupni imenovalec; pozor na minus pred ulomkom."),
        (U("4", "x + 2") + " · " + U("(x − 2)(x + 2)", "4"), "Razcep razlike kvadratov: x² − 4 = (x − 2)(x + 2)."),
        ("!= x − 2", "Okrajšamo 4 in x + 2."),
    ],
)

p2a8 = naloga(
    "A8", "geometrijski_liki_telesa", 3,
    r"Kroglo s polmerom \(10\) cm pretalimo v kocko. Na milimeter natančno izračunajte osnovni rob kocke.",
    r"\(a \approx 161\) mm \(= 16{,}1\) cm",
    [
        ("a<sup>3</sup> = " + U("4", "3") + "π · 10<sup>3</sup> = " + U("4000π", "3") + " ≈ 4188,8 cm<sup>3</sup>", "Pri pretaljenju se prostornina ohrani: V kocke = V krogle = 4πr³/3."),
        ("!a = " + K(U("4000π", "3"), 3) + " ≈ 16,12 cm ≈ 161 mm", "Tretji koren, zaokrožen na milimeter."),
    ],
)

# ------------------------------------------------------------------- B) krajše strukturirane naloge (osnovna in višja raven)
def _p2b1(X, Y):
    pts = [(0, 0), (4, 0), (5, 3), (1, 3)]
    t = [f'<polygon points="{" ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in pts)}" fill="currentColor" fill-opacity="0.15" stroke="currentColor" stroke-width="1.6"/>']
    for (x, y), n, dx, dy in [((0, 0), "A", 4, -5), ((4, 0), "B", -14, -5), ((5, 3), "C", 4, -5), ((1, 3), "D", 4, -5)]:
        t.append(tocka(X, Y, x, y, n, dx, dy))
    return "".join(t)


p2b1 = naloga(
    "B1", ["pravokotni_koordinatni_sistem_ravnina", "geometrijski_liki_telesa"], 8,
    r"V koordinatnem sistemu je narisan paralelogram z oglišči \(A(0, 0)\), \(B(4, 0)\), \(C(5, 3)\) in \(D\)."
    + mreza((-1, 6), (-1, 4), _p2b1, sirina=260)
    + r"1.1. Zapišite koordinati oglišča \(D\). (1 točka)"
    r"<br>1.2. Izračunajte ploščino paralelograma. (1 točka)"
    r"<br>1.3. Izračunajte obseg paralelograma. (2 točki)"
    r"<br>1.4. Na minuto natančno zapišite velikost kota v paralelogramu pri oglišču \(A\). (2 točki)"
    r"<br>1.5. Zapišite koordinati presečišča diagonal paralelograma. (2 točki)",
    r"1.1. \(D(1, 3)\) &nbsp; 1.2. \(S = 12\) &nbsp; 1.3. \(o = 8 + 2\sqrt{10} \approx 14{,}32\) &nbsp; 1.4. \(71^\circ 34'\) &nbsp; 1.5. \(\left(\dfrac{5}{2}, \dfrac{3}{2}\right)\)",
    [
        ("!1.1  D = A + (C − B) = (1, 3)", "V paralelogramu je vektor AD enak vektorju BC = (1, 3)."),
        ("!1.2  S = |AB| · v = 4 · 3 = 12", "Osnovnica AB leži na abscisni osi, višina je ordinata točke D."),
        ("|AD| = " + K("1<sup>2</sup> + 3<sup>2</sup>") + " = " + K("10") + " ≈ 3,16", "Razdalja med točkama."),
        ("!1.3  o = 2 · 4 + 2" + K("10") + " ≈ 14,32", ""),
        ("tan α = " + U("3", "1") + " = 3", "Kot pri A je kot med abscisno osjo in stranico AD (naklon premice AD)."),
        ("!1.4  α ≈ 71,565° ≈ 71° 34′", "0,565° · 60 ≈ 34′."),
        ("!1.5  S = " + U("A + C", "2") + " = (" + U("5", "2") + ", " + U("3", "2") + ")", "Diagonali paralelograma se razpolavljata: presečišče je razpolovišče AC."),
    ],
)

p2b2 = naloga(
    "B2", "zaporedja_vrste", 6,
    r"Dani sta dve aritmetični zaporedji. Prvo zaporedje ima splošni člen \(a_n = 4n + \dfrac{7}{2}\). Drugo zaporedje s splošnim "
    r"členom \(b_n\) ima prvi člen \(b_1 = \dfrac{99}{2}\) in diferenco \(d = \dfrac{1}{2}\)."
    r"<br>2.1. Izračunajte razliko \(a_{25} - a_{23}\). (2 točki)"
    r"<br>2.2. Izračunajte naravno število \(n\), za katero je \(a_n = b_n\). (4 točke)",
    r"2.1. \(8\) &nbsp; 2.2. \(n = 13\)",
    [
        ("d<sub>a</sub> = 4", "Diferenca prvega zaporedja je koeficient pri n."),
        ("!2.1  a<sub>25</sub> − a<sub>23</sub> = 2d<sub>a</sub> = 8", "Med a₂₃ in a₂₅ sta dva koraka."),
        ("b<sub>n</sub> = " + U("99", "2") + " + (n − 1) · " + U("1", "2") + " = " + U("1", "2") + "n + 49", "Splošni člen aritmetičnega zaporedja: bₙ = b₁ + (n − 1)d."),
        ("4n + " + U("7", "2") + " = " + U("1", "2") + "n + 49  ⇒  " + U("7", "2") + "n = " + U("91", "2"), ""),
        ("!2.2  n = 13", ""),
    ],
)

p2b3 = naloga(
    "B3", "vektorji_ravnina_prostor", 6,
    r"V prostoru so dani vektorji \(\vec{a} = (3, -2, 1)\), \(\vec{b} = (2, -1, 4)\) in \(\vec{c} = (1 - x, 2, -2)\)."
    r"<br>3.1. Na stotinko stopinje natančno izračunajte kot med vektorjema \(\vec{a}\) in \(\vec{b}\). (4 točke)"
    r"<br>3.2. Izračunajte \(x\), da bo vektor \(\vec{a}\) pravokoten na vektor \(\vec{c}\). (2 točki)",
    r"3.1. \(\varphi \approx 45{,}58^\circ\) &nbsp; 3.2. \(x = -1\)",
    [
        (V("a") + " · " + V("b") + " = 6 + 2 + 4 = 12", "Skalarni produkt: vsota produktov istoležnih komponent."),
        ("|" + V("a") + "| = " + K("14") + ",  |" + V("b") + "| = " + K("21"), "Dolžina vektorja: koren vsote kvadratov komponent."),
        ("cos φ = " + U("12", K("14") + " · " + K("21")) + " ≈ 0,6999", "Kot med vektorjema."),
        ("!3.1  φ ≈ 45,58°", ""),
        (V("a") + " · " + V("c") + " = 3(1 − x) − 4 − 2 = −3x − 3 = 0", "Pravokotna vektorja imata skalarni produkt 0."),
        ("!3.2  x = −1", ""),
    ],
)

p2b4 = naloga(
    "B4", "diferencialni_racun", 7,
    r"Naj bosta \(p_1\) in \(p_2\) tangenti na graf funkcije \(f(x) = x^3 - 4x\). Tangenta \(p_1\) se dotika grafa pri \(x = 0\), "
    r"tangenta \(p_2\) pa pri \(x = 2\). Izračunajte presečišče premic \(p_1\) in \(p_2\).",
    r"\(P\left(\dfrac{4}{3}, -\dfrac{16}{3}\right)\)",
    [
        ("f′(x) = 3x<sup>2</sup> − 4", "Smerni koeficient tangente je vrednost odvoda v dotikališču."),
        ("k<sub>1</sub> = f′(0) = −4,  T<sub>1</sub>(0, 0)  ⇒  p<sub>1</sub>: y = −4x", "f(0) = 0."),
        ("k<sub>2</sub> = f′(2) = 8,  T<sub>2</sub>(2, 0)  ⇒  p<sub>2</sub>: y = 8x − 16", "f(2) = 8 − 8 = 0; y − 0 = 8(x − 2)."),
        ("−4x = 8x − 16  ⇒  x = " + U("4", "3") + ",  y = −" + U("16", "3"), "Presečišče: izenačimo desni strani enačb tangent."),
        ("!P(" + U("4", "3") + ", −" + U("16", "3") + ")", ""),
    ],
)

p2b5 = naloga(
    "B5", "algebrski_izrazi_enacbe_neenacbe", 6,
    r"V cvetličarni Marjetica izdelujejo šopke z različnim rezanim cvetjem. Cena lilije v cvetličarni je \(3{,}20\) €, cena vrtnice "
    r"\(3{,}00\) € in cena gerbere \(2{,}70\) €. Cena izdelave šopka je odvisna od števila rož v šopku in znaša \(1{,}10\) €, če je "
    r"v šopku manj kot 15 rož, in \(1{,}00\) €, če kupimo šopek s 15 ali več rožami. Aleš je kupil šopek s 13 rožami, sestavljen le iz "
    r"lilij in vrtnic. Koliko lilij in koliko vrtnic je bilo v šopku, če je zanj plačal enako, kot bi plačal za šopek s 15 gerberami?",
    "V šopku je bilo 7 lilij in 6 vrtnic.",
    [
        ("15 · 2,70 + 1,00 = 41,50 €", "Cena šopka s 15 gerberami (pri 15 rožah je izdelava 1,00 €)."),
        ("x + y = 13", "x je število lilij, y število vrtnic."),
        ("3,20x + 3,00y + 1,10 = 41,50", "Šopek s 13 rožami: izdelava 1,10 €."),
        ("3,20x + 3,00(13 − x) = 40,40  ⇒  0,20x = 1,40", "Vstavimo y = 13 − x."),
        ("x = 7,  y = 6", ""),
        ("!7 lilij in 6 vrtnic", "Preverimo: 22,40 + 18,00 + 1,10 = 41,50 €."),
    ],
)

p2b6 = naloga(
    "B6", ["verjetnostni_racun", "kombinatorika"], 7,
    r"Na avtobusu je 36 deklet. 22 deklet ima oblečeno rumeno majico, preostala dekleta pa so v modri majici."
    r"<br>6.1. Na avtobusu naključno izberemo tri dekleta. Izračunajte verjetnost dogodka \(A\), da je med njimi vsaj eno dekle v rumeni majici. (3 točke)"
    r"<br>6.2. Iz avtobusa izstopi \(n\) deklet v rumeni majici in vanj vstopi \(n\) deklet v modri majici. Nato med dekleti na avtobusu "
    r"naključno izberemo dve dekleti. Verjetnost, da sta obe oblečeni v rumeno majico, je enaka \(\dfrac{3}{18}\). Izračunajte \(n\). (4 točke)",
    r"6.1. \(P(A) = \dfrac{242}{255} \approx 0{,}949\) &nbsp; 6.2. \(n = 7\)",
    [
        "## 6.1",
        ("(36 nad 3) = 7140,  (14 nad 3) = 364", "Vseh izbir treh deklet je C(36, 3). Nasprotni dogodek: vse tri so v modri majici (14 deklet)."),
        ("!P(A) = 1 − " + U("364", "7140") + " = " + U("242", "255") + " ≈ 0,949", "Verjetnost nasprotnega dogodka odštejemo od 1."),
        "## 6.2",
        ("rumenih: 22 − n, vseh: 36", "Skupno število deklet se ne spremeni."),
        (U("(22 − n)(21 − n)", "36 · 35") + " = " + U("3", "18") + " = " + U("1", "6"), "Prvo dekle je rumeno z verjetnostjo (22 − n)/36, drugo nato (21 − n)/35."),
        ("(22 − n)(21 − n) = 210  ⇒  n<sup>2</sup> − 43n + 252 = 0", ""),
        ("n<sub>1</sub> = 7,  n<sub>2</sub> = 36", "Rešitev 36 ni smiselna, saj je rumenih deklet le 22."),
        ("!n = 7", ""),
    ],
)

# ------------------------------------------------------------------- C) strukturirane naloge (višja raven)
def _piramida():
    d = ['<polygon points="20,215 210,250 340,180 160,140" fill="none" stroke="currentColor" stroke-dasharray="4 3"/>',
         '<line x1="20" y1="215" x2="210" y2="250" stroke="currentColor"/><line x1="210" y1="250" x2="340" y2="180" stroke="currentColor"/>',
         '<line x1="20" y1="215" x2="190" y2="20" stroke="currentColor"/><line x1="210" y1="250" x2="190" y2="20" stroke="currentColor"/>',
         '<line x1="340" y1="180" x2="190" y2="20" stroke="currentColor"/><line x1="160" y1="140" x2="190" y2="20" stroke="currentColor" stroke-dasharray="4 3"/>',
         '<rect x="120" y="85" width="90" height="90" fill="none" stroke="currentColor" stroke-width="1.6"/>',
         '<polygon points="120,85 160,62 250,62 210,85" fill="none" stroke="currentColor" stroke-width="1.6"/>',
         '<line x1="250" y1="62" x2="250" y2="152" stroke="currentColor" stroke-width="1.6"/><line x1="210" y1="175" x2="250" y2="152" stroke="currentColor" stroke-width="1.6"/>',
         '<line x1="120" y1="175" x2="160" y2="152" stroke="currentColor" stroke-dasharray="4 3"/><line x1="160" y1="152" x2="250" y2="152" stroke="currentColor" stroke-dasharray="4 3"/>',
         '<line x1="160" y1="62" x2="160" y2="152" stroke="currentColor" stroke-dasharray="4 3"/>',
         '<text x="160" y="192" font-size="12" font-style="italic" fill="currentColor">a</text>',
         '<text x="234" y="176" font-size="12" font-style="italic" fill="currentColor">a</text>',
         '<text x="256" y="110" font-size="12" font-style="italic" fill="currentColor">a</text>']
    return svg(360, 260, "".join(d), "Kocka v pravilni štiristrani piramidi")


vr2c1 = naloga(
    "C1", "geometrijski_liki_telesa", 10,
    r"Dana je kocka z robom \(a\)."
    r"<br>1.1. Kocki včrtamo in očrtamo kroglo. Izračunajte razmerje med površino včrtane krogle in površino očrtane krogle. (3 točke)"
    r"<br>1.2. Kocki včrtamo največji mogoči pokončni stožec z osnovno ploskvijo na osnovni ploskvi kocke. Na stopinjo natančno "
    r"izračunajte središčni kot krožnega izseka, ki ga dobimo, ko razgrnemo plašč stožca v ravnino. (4 točke)"
    r"<br>1.3. Naj bo \(a = 1\). Kocki očrtamo pravilno štiristrano piramido, kot kaže slika. Kot med stranskim robom piramide in "
    r"osnovno ploskvijo piramide je enak \(\alpha = 30^\circ\). Natančno izračunajte osnovni rob piramide. (3 točke)" + _piramida(),
    r"1.1. \(P_v : P_o = 1 : 3\) &nbsp; 1.2. \(\approx 161^\circ\) &nbsp; 1.3. \(1 + \sqrt{6}\)",
    [
        "## 1.1",
        ("r<sub>v</sub> = " + U("a", "2") + ",  r<sub>o</sub> = " + U("a" + K("3"), "2"), "Včrtana krogla se dotika ploskev (premer = rob), očrtana gre skozi oglišča (premer = telesna diagonala a√3)."),
        ("!P<sub>v</sub> : P<sub>o</sub> = r<sub>v</sub><sup>2</sup> : r<sub>o</sub><sup>2</sup> = " + U("a<sup>2</sup>", "4") + " : " + U("3a<sup>2</sup>", "4") + " = 1 : 3", "Površina krogle je 4πr², zato je razmerje površin razmerje kvadratov polmerov."),
        "## 1.2",
        ("r = " + U("a", "2") + ",  v = a,  s = " + K("a<sup>2</sup> + " + U("a<sup>2</sup>", "4")) + " = " + U("a" + K("5"), "2"), "Osnovna ploskev je krog, včrtan kvadratu; višina je rob kocke. Stranico s dobimo s Pitagorovim izrekom."),
        ("φ = 360° · " + U("r", "s") + " = 360° · " + U("1", K("5")), "Dolžina loka izseka (polmer s) je enaka obsegu osnovne ploskve 2πr."),
        ("!φ ≈ 161°", ""),
        "## 1.3",
        ("tan 30° = " + U("1", U("x" + K("2"), "2") + " − " + U(K("2"), "2")), "Diagonalni presek: zgornje oglišče kocke (višina 1, oddaljenost √2/2 od osi) leži na stranskem robu, ki se začne v oglišču osnove na oddaljenosti x√2/2."),
        (U("x" + K("2"), "2") + " − " + U(K("2"), "2") + " = " + K("3"), "tan 30° = 1/√3."),
        ("!x = 1 + " + K("6"), "Pomnožimo z 2 in delimo z √2: x√2 = 2√3 + √2, torej x = √6 + 1."),
    ],
)


def _c2_risba(X, Y):
    t = [f'<polygon points="{X(-1):.1f},{Y(0):.1f} {X(9):.1f},{Y(0):.1f} {X(9):.1f},{Y(6):.1f} {X(-1):.1f},{Y(6):.1f}" fill="none" stroke="currentColor" stroke-width="1.4"/>']
    import math as m
    a, b = m.sqrt(40), m.sqrt(24)
    pts = " ".join(f"{X(4 + a * m.cos(s)):.1f},{Y(3 + b * m.sin(s)):.1f}" for s in [i * 2 * m.pi / 200 for i in range(201)])
    t.append(f'<polyline points="{pts}" fill="none" stroke="{MODRA}" stroke-width="2"/>')
    t += [tocka(X, Y, 0, 3, "F₁", 4, -5), tocka(X, Y, 8, 3, "F₂", 4, -5), tocka(X, Y, 4, 3, "S", 4, -5)]
    return "".join(t)


vr2c2 = naloga(
    "C2", ["stoznice", "integralski_racun"], 10,
    r"Naj bo \(d > 0\). Točke \(A(-1, 0)\), \(B(d, 0)\), \(C(d, 6)\) in \(D(-1, 6)\) so oglišča pravokotnika \(ABCD\)."
    r"<br>2.1. Parabola \(y^2 = -4(x - d)\) ima teme v oglišču \(B\). Lik, ki ga parabola oklepa z obema koordinatnima osema v prvem "
    r"kvadrantu, zavrtimo za \(360^\circ\) okrog abscisne osi. Prostornina nastale vrtenine je \(8\pi\). Izračunajte \(d\). (4 točke)"
    r"<br>2.2. Naj bo \(d = 9\). Zapišite enačbo elipse, ki je očrtana pravokotniku \(ABCD\) in ima eno od gorišč na ordinatni osi. (6 točk)",
    r"2.1. \(d = 2\) &nbsp; 2.2. \(\dfrac{(x - 4)^2}{40} + \dfrac{(y - 3)^2}{24} = 1\) oziroma \(3x^2 + 5y^2 - 24x - 30y - 27 = 0\)",
    [
        "## 2.1",
        ("V = π" + INT("d", "0") + " y<sup>2</sup> dx = π" + INT("d", "0") + " −4(x − d) dx", "Prostornina vrtenine okrog osi x; lik leži med x = 0 in temenom x = d."),
        ("= −4π (" + U("x<sup>2</sup>", "2") + " − dx)" + MEJA("d", "0") + " = −4π(" + U("d<sup>2</sup>", "2") + " − d<sup>2</sup>) = 2πd<sup>2</sup>", ""),
        ("2πd<sup>2</sup> = 8π  ⇒  d<sup>2</sup> = 4", ""),
        ("!d = 2", "Upoštevamo d > 0."),
        "## 2.2",
        ("S(4, 3),  e = 4", "Središče elipse je središče pravokotnika (−1 … 9, 0 … 6). Gorišče na osi y je F₁(0, 3), zato je e = 4."),
        (U("(x − 4)<sup>2</sup>", "a<sup>2</sup>") + " + " + U("(y − 3)<sup>2</sup>", "b<sup>2</sup>") + " = 1,  a<sup>2</sup> − b<sup>2</sup> = 16", "Gorišči ležita na vodoravni premici, zato je velika os vodoravna: e² = a² − b²."),
        (U("25", "a<sup>2</sup>") + " + " + U("9", "b<sup>2</sup>") + " = 1", "Elipsa gre skozi oglišče C(9, 6): x − 4 = 5, y − 3 = 3."),
        (U("25", "b<sup>2</sup> + 16") + " + " + U("9", "b<sup>2</sup>") + " = 1  ⇒  b<sup>4</sup> − 18b<sup>2</sup> − 144 = 0  ⇒  b<sup>2</sup> = 24", "Vstavimo a² = b² + 16 in odpravimo ulomke; negativna rešitev −6 ne pride v poštev."),
        ("!" + U("(x − 4)<sup>2</sup>", "40") + " + " + U("(y − 3)<sup>2</sup>", "24") + " = 1", "a² = 24 + 16 = 40."),
        ("@slika", mreza((-3, 11), (-3, 9), _c2_risba, sirina=300)),
    ],
)

# =================================================================== POLE
POLE = [
    ("osnovna", 1, [p1a1, p1a2, p1a3, p1a4, p1a5, p1a6, p1a7, p1a8, p1b1, p1b2, p1b3, p1b4, p1b5, p1b6]),
    ("osnovna", 2, [p2a1, p2a2, p2a3, p2a4, p2a5, p2a6, p2a7, p2a8, p2b1, p2b2, p2b3, p2b4, p2b5, p2b6]),
    ("visja", 1, [p1b1, p1b2, p1b3, p1b4, p1b5, p1b6, vr1c1, vr1c2]),
    ("visja", 2, [p2b1, p2b2, p2b3, p2b4, p2b5, p2b6, vr2c1, vr2c2]),
]
