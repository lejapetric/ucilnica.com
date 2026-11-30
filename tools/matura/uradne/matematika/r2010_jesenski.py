# Jesenski rok 2010, prave pole RIC: M102-401-1-1 (osnovna), M102-402-1-1 in M102-402-1-2 (višja)
# Stara oblika mature: obe ravni imata enako izpitno polo 1 (12 nalog, 80 točk), višja raven še polo 2 (3 obvezne naloge, 40 točk).
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M102-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, BINOM, naloga, mreza, krivulja, parametricna, tocka, tabela, svg, MODRA, RDECA
from slike import crta, krivulja_omejena, stevilska_premica

LETO, ROK = 2010, "jesenski"
RIC = {
    "osnovna1": "https://www.ric.si/mma/m102-401-1-1/2011101314095636/?m=1318507796",
    "visja1": "https://www.ric.si/mma/m102-402-1-1/2011101314110306/?m=1318507863",
    "visja2": "https://www.ric.si/mma/m102-402-1-2/2011101314112485/?m=1318507884",
    "ocenjevanje": "https://www.ric.si/mma/m102-401-1-3/2011101314102676/?m=1318507834",
}
NAVODILO = {("visja", 2): "90 minut, 3 strukturirane naloge, 40 točk. Vse naloge so obvezne. Računalo je dovoljeno."}
FUN = "/views/matematika/snov/funkcije/"

# =================================================================== IZPITNA POLA 1 (obe ravni)
p1n1 = naloga(
    "1", "mnozice", 8,
    r"Dane so množice \(A = \{1, 2\}\), \(B = \{1, 3, 4, 5\}\) in \(C = \{2, 4, 5\}\). Zapišite množice \(A \cup B\), \(A \cap B\), \(A \setminus B\), \(B \setminus A\), \((A \cap C) \cup B\), \((A \cup B) \setminus (A \cap B)\) in \(A \times C\) tako, da navedete njihove elemente.",
    r"\(\{1, 2, 3, 4, 5\}\), \(\{1\}\), \(\{2\}\), \(\{3, 4, 5\}\), \(\{1, 2, 3, 4, 5\}\), \(\{2, 3, 4, 5\}\), \(\{(1, 2), (1, 4), (1, 5), (2, 2), (2, 4), (2, 5)\}\)",
    [
        ("!A ∪ B = {1, 2, 3, 4, 5}", ""),
        ("!A ∩ B = {1}", ""),
        ("!A \\ B = {2},  B \\ A = {3, 4, 5}", ""),
        ("!(A ∩ C) ∪ B = {2} ∪ B = {1, 2, 3, 4, 5}", ""),
        ("!(A ∪ B) \\ (A ∩ B) = {2, 3, 4, 5}", ""),
        ("!A × C = {(1, 2), (1, 4), (1, 5), (2, 2), (2, 4), (2, 5)}", "Urejeni pari: prva komponenta iz A, druga iz C."),
    ],
)

p1n2 = naloga(
    "2", "algebrski_izrazi_enacbe_neenacbe", 6,
    r"Rešite neenačbo \((2x - 3)^2 - 2x \ge (2x - 3)(2x + 3) - 10\). Množico rešitev zapišite kot interval in jo ponazorite na številski premici.",
    r"\(x \in (-\infty, 2]\)",
    [
        ("4x<sup>2</sup> − 12x + 9 − 2x ≥ 4x<sup>2</sup> − 9 − 10", ""),
        ("−14x ≥ −28", ""),
        ("!x ≤ 2,  x ∈ (−∞, 2]", "Pri deljenju z negativnim številom se znak obrne."),
        ("@slika", stevilska_premica([(None, 2, False, True, MODRA)], -2, 4)),
    ],
)

_C3 = (136, 25)
_slika3 = svg(250, 165,
              f'<polygon points="60,130 170,130 {_C3[0]},{_C3[1]}" fill="none" stroke="currentColor" stroke-width="1.6"/>'
              f'<line x1="{_C3[0]}" y1="{_C3[1]}" x2="225" y2="{_C3[1]}" stroke="currentColor" stroke-width="1.4"/>'
              '<line x1="40" y1="157" x2="60" y2="130" stroke="currentColor" stroke-width="1"/>'
              f'<line x1="{_C3[0]}" y1="{_C3[1]}" x2="150" y2="6" stroke="currentColor" stroke-width="1"/>'
              '<text x="46" y="128" font-size="13" fill="currentColor">A</text><text x="172" y="146" font-size="13" fill="currentColor">B</text>'
              f'<text x="{_C3[0] - 16}" y="{_C3[1] - 4}" font-size="13" fill="currentColor">C</text><text x="224" y="{_C3[1] - 5}" font-size="13" fill="currentColor">E</text>'
              '<text x="70" y="124" font-size="11" fill="currentColor">α</text><text x="154" y="124" font-size="11" fill="currentColor">β</text>'
              f'<text x="{_C3[0] - 10}" y="{_C3[1] + 20}" font-size="11" fill="currentColor">γ</text><text x="{_C3[0] + 8}" y="{_C3[1] + 18}" font-size="11" fill="currentColor">δ</text>'
              f'<text x="{_C3[0] + 10}" y="{_C3[1] - 5}" font-size="11" fill="currentColor">ε</text><text x="54" y="152" font-size="11" fill="currentColor">126°</text>',
              "Enakokraki trikotnik ABC")

p1n3 = naloga(
    "3", "geometrijski_liki_telesa", 5,
    r"Trikotnik \(ABC\) na skici je enakokrak (\(|AB| = |BC|\)). Zunanji kot pri oglišču \(A\) meri \(126^\circ\). Daljica \(CE\) je vzporedna stranici \(AB\). V razpredelnico vpišite velikosti kotov \(\alpha\), \(\beta\), \(\gamma\), \(\delta\) in \(\varepsilon\)."
    + _slika3 + tabela([r"\(\alpha\)", r"\(\beta\)", r"\(\gamma\)", r"\(\delta\)", r"\(\varepsilon\)"], [["", "", "", "", ""]]),
    r"\(\alpha = 54^\circ\), \(\beta = 72^\circ\), \(\gamma = 54^\circ\), \(\delta = 72^\circ\), \(\varepsilon = 54^\circ\)",
    [
        ("!α = 180° − 126° = 54°", "Notranji in zunanji kot sta sokota."),
        ("!γ = α = 54°", "|AB| = |BC|, zato sta kota ob osnovnici AC enaka."),
        ("!β = 180° − 2 · 54° = 72°", ""),
        ("!δ = β = 72°", "CE ∥ AB: izmenična kota ob prečnici BC."),
        ("!ε = α = 54°", "CE ∥ AB: kota z vzporednimi kraki ob prečnici AC."),
    ],
)

p1n4 = naloga(
    "4", "stevilske_mnozice", 6,
    r"Dano je kompleksno število \(z = 12 + 5\mathrm{i}\). Izračunajte število \(z^2 - \mathrm{i}\overline{z} + 2|z|\).",
    r"\(140 + 108\mathrm{i}\)",
    [
        ("z<sup>2</sup> = 144 + 120i + 25i<sup>2</sup> = 119 + 120i", ""),
        ("−i z̄ = −i(12 − 5i) = −12i + 5i<sup>2</sup> = −5 − 12i", ""),
        ("2|z| = 2" + K("144 + 25") + " = 26", ""),
        ("!z<sup>2</sup> − i z̄ + 2|z| = 140 + 108i", ""),
    ],
)


def _p1n5(X, Y):
    return (krivulja_omejena(X, Y, lambda x: 3 ** x - 1, -8, 2.3, -9, 9) + crta(X, Y, -8, -1, 8, -1, RDECA, crtkano=True, debelina=1)
            + tocka(X, Y, -1, -2 / 3, "T₁", -8, 16) + tocka(X, Y, 2, 8, "T₂(2, 8)", 6, 4) + tocka(X, Y, 0, 0, "", 0, 0))


p1n5 = naloga(
    "5", "funkcije", 8,
    r"Narišite graf funkcije \(f(x) = 3^x - 1\) in njeno asimptoto. Zapišite ničlo funkcije \(f\) in enačbo asimptote. Točki \(T_1(-1, y_1)\) in \(T_2(x_2, 8)\) ležita na grafu funkcije \(f\). Izračunajte neznani koordinati \(y_1\) in \(x_2\).",
    r"ničla \(x = 0\), asimptota \(y = -1\), \(y_1 = -\dfrac{2}{3}\), \(x_2 = 2\)",
    [
        ("@slika", mreza((-8, 8), (-9, 9), _p1n5, sirina=300)),
        ("!ničla x = 0,  asimptota y = −1", "3ˣ = 1 pri x = 0; graf y = 3ˣ premaknemo za 1 navzdol."),
        ("!y<sub>1</sub> = 3<sup>−1</sup> − 1 = −" + U("2", "3"), ""),
        ("3<sup>x<sub>2</sub></sup> − 1 = 8  ⇒  3<sup>x<sub>2</sub></sup> = 9", ""),
        ("!x<sub>2</sub> = 2", ""),
    ],
    snov=FUN + "eksponentna_razlaga.html",
)

p1n6 = naloga(
    "6", "stoznice", 6,
    r"Premica z enačbo \(2x - 5y - 10 = 0\) seka os \(x\) v točki \(S\). Zapišite enačbo tiste krožnice s središčem \(S\), ki poteka skozi točko \(T(0, 1)\).",
    r"\((x - 5)^2 + y^2 = 26\)",
    [
        ("y = 0:  2x = 10  ⇒  S(5, 0)", ""),
        ("r<sup>2</sup> = |ST|<sup>2</sup> = 25 + 1 = 26", ""),
        ("!(x − 5)<sup>2</sup> + y<sup>2</sup> = 26", ""),
    ],
)

p1n7 = naloga(
    "7", "diferencialni_racun", 7,
    r"Izračunajte abscisi stacionarnih točk funkcije \(f(x) = \dfrac{2x^3}{3} - \dfrac{x^2}{2} - x + 5\).",
    r"\(x_1 = 1\), \(x_2 = -\dfrac{1}{2}\)",
    [
        ("f′(x) = 2x<sup>2</sup> − x − 1", ""),
        ("2x<sup>2</sup> − x − 1 = (2x + 1)(x − 1) = 0", "V stacionarni točki je odvod enak 0."),
        ("!x<sub>1</sub> = 1,  x<sub>2</sub> = −" + U("1", "2"), ""),
    ],
)

p1n8 = naloga(
    "8", "verjetnostni_racun", 7,
    r"Prodajalec ima v vrečki 15 srečk: 5 dobitnih in 10 praznih. Kupimo 4 naključno izbrane srečke. Izračunajte verjetnost dogodkov:"
    r"<br>A – vsaj ena kupljena srečka bo dobitna,<br>B – dve kupljeni srečki bosta dobitni, dve pa ne.",
    r"\(P(A) = \dfrac{11}{13} \approx 0{,}846\), \(P(B) = \dfrac{30}{91} \approx 0{,}330\)",
    [
        ("n = " + BINOM("15", "4") + " = 1365", ""),
        ("P(A′) = " + U(BINOM("10", "4"), "1365") + " = " + U("210", "1365") + " = " + U("2", "13"), "Nasprotni dogodek: vse štiri so prazne."),
        ("!P(A) = 1 − " + U("2", "13") + " = " + U("11", "13"), ""),
        ("!P(B) = " + U(BINOM("5", "2") + " · " + BINOM("10", "2"), "1365") + " = " + U("450", "1365") + " = " + U("30", "91"), ""),
    ],
)

p1n9 = naloga(
    "9", "funkcije", 7,
    r"Rešite enačbo \(\cos\left(\dfrac{\pi}{2} - x\right) + \sin x - 1 = 0\).",
    r"\(x = \dfrac{\pi}{6} + 2k\pi\), \(x = \dfrac{5\pi}{6} + 2k\pi\), \(k \in \mathbb{Z}\)",
    [
        ("cos(" + U("π", "2") + " − x) = sin x", "Zveza med kotnimi funkcijami komplementarnih kotov."),
        ("2 sin x = 1  ⇒  sin x = " + U("1", "2"), ""),
        ("!x = " + U("π", "6") + " + 2kπ,  x = " + U("5π", "6") + " + 2kπ,  k ∈ ℤ", ""),
    ],
    snov=FUN + "kotne_razlaga.html",
)

p1n10 = naloga(
    "10", "vektorji_ravnina_prostor", 8,
    r"Imamo vektorja \(\vec{a} = (t, -2, 6)\) in \(\vec{b} = (-3, t, -10)\). Za katero realno število \(t\) sta vektorja \(\vec{a}\) in \(\vec{b}\) pravokotna? Za kateri realni števili \(t\) je dolžina vektorja \(\vec{a}\) enaka 7?",
    r"pravokotna za \(t = -12\); \(|\vec{a}| = 7\) za \(t = \pm 3\)",
    [
        ("a · b = −3t − 2t − 60 = 0", "Pravokotna vektorja imata skalarni produkt 0."),
        ("!t = −12", ""),
        ("t<sup>2</sup> + 4 + 36 = 49  ⇒  t<sup>2</sup> = 9", ""),
        ("!t = 3  ali  t = −3", ""),
    ],
)

p1n11 = naloga(
    "11", "zaporedja_vrste", 7,
    r"Vsota prvih treh členov aritmetičnega zaporedja je \(\dfrac{21}{2}\), vsota prvega in petega člena pa 10. Izračunajte prvi člen in razliko (diferenco) tega zaporedja. Koliko je vsota prvih sto členov tega zaporedja?",
    r"\(a_1 = 2\), \(d = \dfrac{3}{2}\), \(s_{100} = 7625\)",
    [
        ("3a<sub>1</sub> + 3d = " + U("21", "2") + ",  2a<sub>1</sub> + 4d = 10", ""),
        ("a<sub>1</sub> + d = " + U("7", "2") + ",  a<sub>1</sub> + 2d = 5", ""),
        ("!a<sub>1</sub> = 2,  d = " + U("3", "2"), ""),
        ("s<sub>100</sub> = " + U("100", "2") + "(2 · 2 + 99 · " + U("3", "2") + ") = 50 · 152,5", ""),
        ("!s<sub>100</sub> = 7625", ""),
    ],
)

p1n12 = naloga(
    "12", "integralski_racun", 5,
    r"Pokažite, da je \(\displaystyle\int \frac{1}{\sin^2 x \cos^2 x}\,\mathrm{d}x = \tan x - \cot x + C\).",
    r"dokaz",
    [
        (U("1", "sin<sup>2</sup> x cos<sup>2</sup> x") + " = " + U("sin<sup>2</sup> x + cos<sup>2</sup> x", "sin<sup>2</sup> x cos<sup>2</sup> x") + " = " + U("1", "cos<sup>2</sup> x") + " + " + U("1", "sin<sup>2</sup> x"), "Števec zapišemo kot sin² x + cos² x = 1."),
        ("∫ " + U("dx", "cos<sup>2</sup> x") + " + ∫ " + U("dx", "sin<sup>2</sup> x") + " = tan x − cot x + C", "(tan x)′ = 1/cos² x, (cot x)′ = −1/sin² x."),
        ("!∫ " + U("dx", "sin<sup>2</sup> x cos<sup>2</sup> x") + " = tan x − cot x + C", "Lahko tudi preverimo z odvajanjem desne strani."),
    ],
)

POLA1 = [p1n1, p1n2, p1n3, p1n4, p1n5, p1n6, p1n7, p1n8, p1n9, p1n10, p1n11, p1n12]

# =================================================================== IZPITNA POLA 2 (višja raven, tri obvezne naloge)
vr2n1 = naloga(
    "1", ["zaporedja_vrste", "funkcije"], 14,
    r"Dana je geometrijska vrsta \(4^x + 4^{2x} + 4^{3x} + \ldots\)"
    r"<br>a) Za katera realna števila \(x\) vrsta konvergira? (3 točke)"
    r"<br>b) Izračunajte \(x\), da bo vsota vrste enaka dvakratniku prvega člena. (3 točke)"
    r"<br>c) Izračunajte \(x\) tako, da bo kvadrat prvega člena vrste enak sedemkratniku petega člena. Rezultat zaokrožite na pet mest. (3 točke)"
    r"<br>d) Za \(x = -1\) zapišite vsoto \(s_n\) prvih \(n\) členov vrste. Najmanj koliko členov vrste moramo sešteti, da se bo vsota \(s_n\) od vsote neskončne vrste razlikovala za manj kot \(10^{-10}\)? (5 točk)",
    r"a) \(x < 0\) &nbsp; b) \(x = -\frac{1}{2}\) &nbsp; c) \(x = -\frac{\log 7}{3\log 4} \approx -0{,}46789\) &nbsp; d) \(s_n = \frac{1}{3}(1 - 4^{-n})\), najmanj 16 členov",
    [
        "## a)",
        ("a<sub>1</sub> = 4<sup>x</sup>,  q = 4<sup>x</sup>", ""),
        ("|q| < 1  ⇒  4<sup>x</sup> < 1", "4ˣ je vedno pozitiven."),
        ("!x < 0", ""),
        "## b)",
        (U("a<sub>1</sub>", "1 − q") + " = 2a<sub>1</sub>  ⇒  q = " + U("1", "2"), ""),
        ("4<sup>x</sup> = 2<sup>−1</sup>  ⇒  2<sup>2x</sup> = 2<sup>−1</sup>", ""),
        ("!x = −" + U("1", "2"), ""),
        "## c)",
        ("(4<sup>x</sup>)<sup>2</sup> = 7 · 4<sup>5x</sup>  ⇒  4<sup>−3x</sup> = 7", "Peti člen je 4^(5x)."),
        ("!x = −" + U("log 7", "3 log 4") + " ≈ −0,46789", ""),
        "## d)",
        ("a<sub>1</sub> = q = " + U("1", "4") + ",  s = " + U("1/4", "3/4") + " = " + U("1", "3"), ""),
        ("!s<sub>n</sub> = " + U("1", "4") + " · " + U("1 − 4<sup>−n</sup>", "1 − 1/4") + " = " + U("1", "3") + "(1 − 4<sup>−n</sup>)", ""),
        ("s − s<sub>n</sub> = " + U("4<sup>−n</sup>", "3") + " < 10<sup>−10</sup>  ⇒  n > " + U("10 − log 3", "log 4") + " ≈ 15,8", ""),
        ("!n ≥ 16", "Sešteti moramo najmanj 16 členov."),
    ],
    snov=FUN + "eksponentna_razlaga.html",
)

vr2n2 = naloga(
    "2", ["funkcije", "diferencialni_racun", "stevilske_mnozice"], 14,
    r"Dan je polinom \(p(x) = 4x^3 + ax^2 + bx + 3\); \(a, b \in \mathbb{R}\)."
    r"<br>a) Za \(a = 0\) in \(b = -7\) izračunajte ničle polinoma. Določite definicijsko območje za funkcijo \(f(x) = \sqrt{4x^3 - 7x + 3}\). (6 točk)"
    r"<br>b) Izračunajte \(a\) in \(b\), če je ena od ničel polinoma \(p\) število \(1 - \mathrm{i}\sqrt{2}\). (4 točke)"
    r"<br>c) Izračunajte \(a\) in \(b\), če je tangenta na graf polinoma \(p\) v točki \(T(1, 6)\) vzporedna premici \(2x - y + 5 = 0\). (4 točke)",
    r"a) \(1\), \(\frac{1}{2}\), \(-\frac{3}{2}\); \(D_f = \left[-\frac{3}{2}, \frac{1}{2}\right] \cup [1, \infty)\) &nbsp; b) \(a = -7\), \(b = 10\) &nbsp; c) \(a = -9\), \(b = 8\)",
    [
        "## a)",
        ("4x<sup>3</sup> − 7x + 3 = (x − 1)(4x<sup>2</sup> + 4x − 3) = (x − 1)(2x − 1)(2x + 3)", "Uganemo ničlo x = 1 in delimo s Hornerjevim algoritmom."),
        ("!x<sub>1</sub> = 1,  x<sub>2</sub> = " + U("1", "2") + ",  x<sub>3</sub> = −" + U("3", "2"), ""),
        ("4x<sup>3</sup> − 7x + 3 ≥ 0", "Izraz pod korenom ne sme biti negativen; polinom s pozitivnim vodilnim koeficientom je nenegativen med prvima ničlama in desno od največje."),
        ("!D<sub>f</sub> = [−" + U("3", "2") + ", " + U("1", "2") + "] ∪ [1, ∞)", ""),
        "## b)",
        ("druga ničla 1 + i" + K("2") + ":  (x − 1)<sup>2</sup> + 2 = x<sup>2</sup> − 2x + 3", "Polinom z realnimi koeficienti ima tudi konjugirano ničlo."),
        ("p(x) = (x<sup>2</sup> − 2x + 3)(4x + 1) = 4x<sup>3</sup> − 7x<sup>2</sup> + 10x + 3", "Vodilni koeficient je 4, prosti člen 3."),
        ("!a = −7,  b = 10", ""),
        "## c)",
        ("p(1) = 4 + a + b + 3 = 6  ⇒  a + b = −1", "T leži na grafu."),
        ("p′(1) = 12 + 2a + b = 2  ⇒  2a + b = −10", "Premica y = 2x + 5 ima smerni koeficient 2."),
        ("!a = −9,  b = 8", ""),
    ],
    snov=FUN + "polinomska_razlaga.html",
)


def _vr3(X, Y):
    return (parametricna(X, Y, lambda t: 1 + t * t / 12, lambda t: 2 + t, -6, 6)
            + parametricna(X, Y, lambda t: 1 + 5 * math.cos(t), lambda t: 2 + 5 * math.sin(t), 0, 2 * math.pi, barva="currentColor")
            + parametricna(X, Y, lambda u: math.cosh(u), lambda u: 2 + math.sqrt(3) * math.sinh(u), -1.6, 1.6, barva="#2a9d4b")
            + parametricna(X, Y, lambda u: -math.cosh(u), lambda u: 2 + math.sqrt(3) * math.sinh(u), -1.6, 1.6, barva="#2a9d4b")
            + crta(X, Y, -2, -4, -2, 8, RDECA, debelina=1.2) + tocka(X, Y, 1, 2, "T", 4, -5) + tocka(X, Y, 4 / 3, 0, "P", 4, 14)
            + tocka(X, Y, -2, 2, "F₁", -18, -5) + tocka(X, Y, -2, 6, "", 0, 0) + tocka(X, Y, -2, -2, "", 0, 0))


vr2n3 = naloga(
    "3", "stoznice", 12,
    r"Parabola ima teme \(T(1, 2)\) in premico vodnico z enačbo \(x = -2\)."
    r"<br>a) Zapišite enačbo dane parabole in poiščite njeno presečišče z abscisno osjo. (4 točke)"
    r"<br>b) Zapišite enačbo tiste krožnice s središčem v temenu dane parabole, ki od premice vodnice dane parabole odreže tetivo dolžine 8. (3 točke)"
    r"<br>c) Pokažite, da eno od gorišč hiperbole z enačbo \(3x^2 - y^2 + 4y - 7 = 0\) leži na premici vodnici dane parabole. (5 točk)",
    r"a) \((y - 2)^2 = 12(x - 1)\), \(P\left(\frac{4}{3}, 0\right)\) &nbsp; b) \((x - 1)^2 + (y - 2)^2 = 25\) &nbsp; c) gorišče \(F_1(-2, 2)\)",
    [
        "## a)",
        (U("p", "2") + " = 1 − (−2) = 3  ⇒  p = 6", "Razdalja temena od vodnice je p/2."),
        ("!(y − 2)<sup>2</sup> = 12(x − 1)", "Parabola je odprta v desno."),
        ("y = 0:  4 = 12(x − 1)", ""),
        ("!P(" + U("4", "3") + ", 0)", ""),
        "## b)",
        ("r<sup>2</sup> = 3<sup>2</sup> + 4<sup>2</sup> = 25", "Oddaljenost središča od vodnice je 3, polovica tetive 4."),
        ("!(x − 1)<sup>2</sup> + (y − 2)<sup>2</sup> = 25", ""),
        "## c)",
        ("3x<sup>2</sup> − (y − 2)<sup>2</sup> = 3  ⇒  x<sup>2</sup> − " + U("(y − 2)<sup>2</sup>", "3") + " = 1", "Dopolnimo do popolnega kvadrata."),
        ("S(0, 2),  a = 1,  b = " + K("3") + ",  e = " + K("1 + 3") + " = 2", ""),
        ("!F<sub>1</sub>(−2, 2) leži na premici x = −2.", ""),
        ("@slika", mreza((-5, 7), (-4, 8), _vr3, sirina=280)),
    ],
)

POLE = [
    ("osnovna", 1, POLA1),
    ("visja", 1, POLA1),
    ("visja", 2, [vr2n1, vr2n2, vr2n3]),
]
