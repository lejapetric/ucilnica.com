# Spomladanski rok 2007, prave pole RIC: M071-401-1-1 (osnovna), M071-402-1-1 in M071-402-1-2 (višja)
# Stara oblika mature: obe ravni imata enako izpitno polo 1 (12 nalog, 80 točk), višja raven še polo 2 (3 obvezne naloge, 40 točk).
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M071-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, naloga, mreza, krivulja, parametricna, tocka, tabela, MODRA, RDECA
from slike import crta, krivulja_omejena

LETO, ROK = 2007, "spomladanski"
RIC = {
    "osnovna1": "https://www.ric.si/mma/m071-401-1-1/2007110907224767/?m=1194589367",
    "visja1": "https://www.ric.si/mma/m071-402-1-1/2007110907233934/?m=1194589419",
    "visja2": "https://www.ric.si/mma/m071-402-1-2/2007110907240882/?m=1194589448",
    "ocenjevanje": "https://www.ric.si/mma/m071-401-1-3/2007110907231563/?m=1194589395",
}
NAVODILO = {("visja", 2): "90 minut, 3 strukturirane naloge, 40 točk. Vse naloge so obvezne. Računalo je dovoljeno."}
FUN = "/views/matematika/snov/funkcije/"

# =================================================================== IZPITNA POLA 1 (obe ravni)
_DEL = [1, 2, 3, 4, 5, 6, 9, 10, 25, 100]

p1n1 = naloga(
    "1", "stevilske_mnozice", 5,
    r"Ali je število 12345678900 deljivo z naslednjimi števili? Obkrožite DA ali NE."
    + tabela(["Število je deljivo z", "DA", "NE"], [[str(d), "", ""] for d in _DEL]),
    r"Število je deljivo z vsemi naštetimi števili (povsod DA).",
    [
        ("vsota števk: 1 + 2 + 3 + 4 + 5 + 6 + 7 + 8 + 9 + 0 + 0 = 45", "45 je deljivo z 9, torej tudi s 3."),
        ("zadnji dve števki: 00", "Število je deljivo s 100, zato tudi z 2, 4, 5, 10 in 25."),
        ("deljivo z 2 in s 3  ⇒  deljivo s 6", ""),
        ("!Povsod DA: 1, 2, 3, 4, 5, 6, 9, 10, 25 in 100.", ""),
    ],
)


def _p1n2(X, Y):
    pts = " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in [(0, 3), (0, -3), (3, -3)])
    return (f'<polygon points="{pts}" fill="currentColor" fill-opacity="0.15" stroke="none"/>'
            + crta(X, Y, -3, -3, 5, -3, RDECA) + krivulja_omejena(X, Y, lambda x: -2 * x + 3, -3, 5, -4, 5, MODRA)
            + tocka(X, Y, 3, -3, "P(3, −3)", 4, 14) + tocka(X, Y, 0, 3, "", 0, 0) + tocka(X, Y, 0, -3, "", 0, 0))


p1n2 = naloga(
    "2", "funkcije", 6,
    r"Narišite premici z enačbama \(y = -3\) in \(y = -2x + 3\) ter izračunajte ploščino trikotnika, ki ga premici oklepata z ordinatno osjo.",
    r"\(S = 9\)",
    [
        ("@slika", mreza((-3, 5), (-4, 5), _p1n2, sirina=230)),
        ("−2x + 3 = −3  ⇒  x = 3:  P(3, −3)", "Presečišče premic."),
        ("Oglišča: (0, 3), (0, −3), (3, −3)", "Premici sekata os y v točkah 3 in −3."),
        ("!S = " + U("6 · 3", "2") + " = 9", "Osnovnica na osi y meri 6, višina je oddaljenost P od osi y."),
    ],
)

p1n3 = naloga(
    "3", "stevilske_mnozice", 8,
    r"Dani sta kompleksni števili \(z_1 = 3 + 4\mathrm{i}\) in \(z_2 = 1 - \mathrm{i}\). Izračunajte \(z_1 + z_2\), \(z_1^2\), \(\overline{z_1} \cdot z_2\) in \(|z_1|\).",
    r"\(4 + 3\mathrm{i}\), \(-7 + 24\mathrm{i}\), \(-1 - 7\mathrm{i}\), \(5\)",
    [
        ("!z<sub>1</sub> + z<sub>2</sub> = 4 + 3i", ""),
        ("!z<sub>1</sub><sup>2</sup> = 9 + 24i + 16i<sup>2</sup> = −7 + 24i", ""),
        ("z̄<sub>1</sub> = 3 − 4i", ""),
        ("!z̄<sub>1</sub> · z<sub>2</sub> = (3 − 4i)(1 − i) = 3 − 3i − 4i + 4i<sup>2</sup> = −1 − 7i", ""),
        ("!|z<sub>1</sub>| = " + K("9 + 16") + " = 5", ""),
    ],
)

p1n4 = naloga(
    "4", "geometrijski_liki_telesa", 6,
    r"Izračunajte najmanjšo višino v trikotniku s stranicami \(a = 6{,}5\ \mathrm{cm}\), \(b = 7\ \mathrm{cm}\) in \(c = 7{,}5\ \mathrm{cm}\).",
    r"\(v_c = 5{,}6\ \mathrm{cm}\)",
    [
        (None, "Ploščina je ista ne glede na izbrano stranico, zato je najmanjša višina na najdaljšo stranico c."),
        ("s = " + U("6,5 + 7 + 7,5", "2") + " = 10,5", ""),
        ("p = " + K("10,5 · 4 · 3,5 · 3") + " = " + K("441") + " = 21 cm<sup>2</sup>", "Heronov obrazec."),
        ("!v<sub>c</sub> = " + U("2p", "c") + " = " + U("42", "7,5") + " = 5,6 cm", ""),
    ],
)

p1n5 = naloga(
    "5", "funkcije", 5,
    r"Rešite enačbo \(2^{x + 3} - 3 \cdot 2^{x + 1} = \dfrac{1}{32}\).",
    r"\(x = -6\)",
    [
        ("2<sup>x+1</sup>(2<sup>2</sup> − 3) = " + U("1", "32"), "Izpostavimo skupni faktor 2ˣ⁺¹."),
        ("2<sup>x+1</sup> = 2<sup>−5</sup>  ⇒  x + 1 = −5", ""),
        ("!x = −6", ""),
    ],
)

p1n6 = naloga(
    "6", "verjetnostni_racun", 6,
    r"Iz števk 1, 2, 3, 4, 7, 9 sestavljamo trimestna števila z različnimi števkami."
    r"<br>a) Koliko števil lahko sestavimo?"
    r"<br>b) Koliko lihih števil lahko sestavimo?"
    r"<br>c) Koliko števil, večjih od 300 in manjših od 500, lahko sestavimo?",
    r"a) 120 &nbsp; b) 80 &nbsp; c) 40",
    [
        ("!a)  6 · 5 · 4 = 120", "Variacije brez ponavljanja tretjega razreda iz šestih elementov."),
        ("!b)  4 · 5 · 4 = 80", "Zadnja števka je liha (1, 3, 7 ali 9), nato izberemo prvo in srednjo."),
        ("!c)  2 · 5 · 4 = 40", "Prva števka je 3 ali 4."),
    ],
)


def _p1n7(X, Y):
    pts = " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in [(0, 0), (7, 0), (3, 3)])
    return (f'<polygon points="{pts}" fill="none" stroke="{MODRA}" stroke-width="1.6"/>'
            + tocka(X, Y, 0, 0, "A", -12, 14) + tocka(X, Y, 7, 0, "B", 4, 14) + tocka(X, Y, 3, 3, "C", 4, -5))


p1n7 = naloga(
    "7", "vektorji_ravnina_prostor", 7,
    r"Točke \(A(0, 0)\), \(B(7, 0)\), \(C(3, 3)\) so oglišča trikotnika. Narišite točke v koordinatni sistem. Izračunajte dolžino stranice \(a = |BC|\), velikost kota \(\beta = \angle ABC\) in skalarni produkt \(\overrightarrow{AB} \cdot \overrightarrow{AC}\). Dolžino stranice in skalarni produkt izračunajte natančno, kot pa zaokrožite na minute.",
    r"\(a = 5\), \(\beta \approx 36^\circ 52'\), \(\overrightarrow{AB} \cdot \overrightarrow{AC} = 21\)",
    [
        ("@slika", mreza((-1, 8), (-1, 4), _p1n7, sirina=260)),
        ("!a = " + K("4<sup>2</sup> + 3<sup>2</sup>") + " = 5", ""),
        ("tan β = " + U("3", "4"), "Višina iz C meri 3, njeno nožišče (3, 0) je od B oddaljeno 4."),
        ("!β ≈ 36°52′", ""),
        ("!AB · AC = (7, 0) · (3, 3) = 21", ""),
    ],
)

p1n8 = naloga(
    "8", "diferencialni_racun", 8,
    r"Krivulja z enačbo \(y = \dfrac{4}{x}\) ima dve tangenti z naklonskim kotom \(135^\circ\). Zapišite enačbi teh tangent.",
    r"\(y = -x + 4\) in \(y = -x - 4\)",
    [
        ("k<sub>t</sub> = tan 135° = −1", ""),
        ("y′ = −" + U("4", "x<sup>2</sup>") + " = −1  ⇒  x<sup>2</sup> = 4  ⇒  x = ±2", ""),
        ("D<sub>1</sub>(2, 2),  D<sub>2</sub>(−2, −2)", "Dotikališči."),
        ("!y = −x + 4  in  y = −x − 4", "Premici s k = −1 skozi D₁ oziroma D₂."),
    ],
)

p1n9 = naloga(
    "9", "integralski_racun", 8,
    r"Izračunajte abscisi presečišč grafov funkcij \(f(x) = 2x^2 + x\) in \(g(x) = x^2 + x + 1\) ter ploščino lika, ki ga grafa omejujeta.",
    r"\(x_{1,2} = \pm 1\), \(S = \frac{4}{3}\)",
    [
        ("2x<sup>2</sup> + x = x<sup>2</sup> + x + 1  ⇒  x<sup>2</sup> = 1", ""),
        ("!x<sub>1,2</sub> = ±1", ""),
        ("S = " + INT("1", "−1") + "(g(x) − f(x)) dx = " + INT("1", "−1") + "(1 − x<sup>2</sup>) dx", "Na intervalu [−1, 1] je g nad f."),
        ("= [x − " + U("x<sup>3</sup>", "3") + "]<sub>−1</sub><sup>1</sup> = " + U("2", "3") + " + " + U("2", "3"), ""),
        ("!S = " + U("4", "3"), ""),
    ],
)

p1n10 = naloga(
    "10", "funkcije", 6,
    r"Naj bo \(\sin 2x \ne 0\). Poenostavite izraz \(\dfrac{\sin\left(\frac{\pi}{2} - x\right) - \cos^3 x}{\sin 2x}\) in ga zapišite kot enočlenik.",
    r"\(\dfrac{\sin x}{2}\)",
    [
        (U("cos x − cos<sup>3</sup> x", "2 sin x cos x"), "sin(π/2 − x) = cos x, sin 2x = 2 sin x cos x."),
        (U("cos x (1 − cos<sup>2</sup> x)", "2 sin x cos x") + " = " + U("sin<sup>2</sup> x", "2 sin x"), ""),
        ("!" + U("sin x", "2"), ""),
    ],
)

p1n11 = naloga(
    "11", "zaporedja_vrste", 8,
    r"Izračunajte prvi člen in količnik naraščajočega geometrijskega zaporedja, če je \(a_2 + a_3 = 12\) in \(a_4 - a_3 = 18\). Zapišite prve štiri člene tega geometrijskega zaporedja.",
    r"\(a_1 = 1\), \(q = 3\); 1, 3, 9, 27",
    [
        ("a<sub>1</sub>q(1 + q) = 12,  a<sub>1</sub>q<sup>2</sup>(q − 1) = 18", ""),
        (U("q(q − 1)", "1 + q") + " = " + U("3", "2") + "  ⇒  2q<sup>2</sup> − 5q − 3 = 0", "Drugo enačbo delimo s prvo."),
        ("q = 3  ali  q = −" + U("1", "2"), ""),
        ("!q = 3,  a<sub>1</sub> = " + U("12", "3 · 4") + " = 1", "Zaporedje s q = −1/2 ni naraščajoče."),
        ("!1, 3, 9, 27", ""),
    ],
)


def _p1n12(X, Y):
    f = lambda x: (x + 1) / (x * x + 2 * x - 3)
    return (crta(X, Y, -3, -5, -3, 5, RDECA, True) + crta(X, Y, 1, -5, 1, 5, RDECA, True)
            + krivulja_omejena(X, Y, f, -7, -3.02, -5, 5, MODRA) + krivulja_omejena(X, Y, f, -2.98, 0.98, -5, 5, MODRA)
            + krivulja_omejena(X, Y, f, 1.02, 5, -5, 5, MODRA) + tocka(X, Y, -1, 0, "", 0, 0) + tocka(X, Y, 0, -1 / 3, "", 0, 0))


p1n12 = naloga(
    "12", "funkcije", 7,
    r"Narišite graf funkcije \(f(x) = \dfrac{x + 1}{x^2 + 2x - 3}\) (brez uporabe odvoda). Zapišite presečišči grafa s koordinatnima osema, pola in enačbo vodoravne asimptote.",
    r"\((-1, 0)\), \(\left(0, -\frac{1}{3}\right)\); pola \(x = -3\) in \(x = 1\); asimptota \(y = 0\)",
    [
        ("f(x) = " + U("x + 1", "(x + 3)(x − 1)"), ""),
        ("!ničla: (−1, 0),  začetna vrednost: (0, −" + U("1", "3") + ")", ""),
        ("!pola: x = −3,  x = 1", "Oba pola sta liha (enkratna), zato graf ob njiju spremeni predznak."),
        ("!vodoravna asimptota: y = 0", "Stopnja števca je manjša od stopnje imenovalca."),
        ("@slika", mreza((-7, 5), (-5, 5), _p1n12, sirina=300)),
    ],
)

POLA1 = [p1n1, p1n2, p1n3, p1n4, p1n5, p1n6, p1n7, p1n8, p1n9, p1n10, p1n11, p1n12]


# =================================================================== IZPITNA POLA 2 (višja raven, tri obvezne naloge)
def _vr1(X, Y):
    pts = " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in [(-4, 0), (2, 0), (4, 4), (-6, 4)])
    return (f'<polygon points="{pts}" fill="currentColor" fill-opacity="0.12" stroke="{RDECA}" stroke-width="1.4"/>'
            + parametricna(X, Y, lambda t: -1 + 5 * math.cos(t), lambda t: 4 + 5 * math.sin(t), 0, 2 * math.pi)
            + crta(X, Y, -2.25, 9, 0.25, -1, "currentColor", True) + crta(X, Y, -1, 4, -1, 9, "currentColor", True)
            + tocka(X, Y, -4, 0, "A", -12, 14) + tocka(X, Y, 2, 0, "B", 4, 14) + tocka(X, Y, -1, 4, "S", 5, 12)
            + tocka(X, Y, 4, 4, "E", 5, -4) + tocka(X, Y, -6, 4, "F", -14, -4) + tocka(X, Y, -1, 9, "C′", 5, 12)
            + tocka(X, Y, -5, 1, "C₁", -18, -2) + tocka(X, Y, 3, 1, "C₂", 5, -2) + tocka(X, Y, -1, -1, "C₃", 5, 12))


vr2n1 = naloga(
    "1", ["stoznice", "geometrijski_liki_telesa"], 15,
    r"Krožnica \(K\) poteka skozi točki \(A(-4, 0)\) in \(B(2, 0)\), njeno središče pa leži na premici \(y = -4x\)."
    r"<br>a) Zapišite središče, polmer in enačbo krožnice \(K\). Pomagajte si s skico. (4 točke)"
    r"<br>b) Poiščite vse točke \(C(x, y)\) na krožnici \(K\), za katere je ploščina trikotnika \(ABC\) enaka 3. (4 točke)"
    r"<br>c) Krožnici \(K\) naj bo včrtan trapez \(ABEF\) z osnovnico \(AB\). Oglišče \(E\) naj leži v prvem kvadrantu na premici \(y = x\). Zapišite oglišči \(E\) in \(F\) ter izračunajte ploščino trapeza \(ABEF\). (5 točk)"
    r"<br>d) Med vsemi trikotniki, ki so včrtani krožnici \(K\) in imajo eno stranico \(AB\), izberite trikotnik z največjo ploščino. Zapišite njegovo oglišče \(C'\). (2 točki)",
    r"a) \(S(-1, 4)\), \(r = 5\), \((x + 1)^2 + (y - 4)^2 = 25\) &nbsp; b) \(C_1(-5, 1)\), \(C_2(3, 1)\), \(C_3(-1, -1)\) &nbsp; c) \(E(4, 4)\), \(F(-6, 4)\), \(S_{ABEF} = 32\) &nbsp; d) \(C'(-1, 9)\)",
    [
        "## a)",
        ("p = " + U("−4 + 2", "2") + " = −1", "Središče leži na simetrali daljice AB, to je na premici x = −1."),
        ("q = −4 · (−1) = 4", "Središče leži tudi na premici y = −4x."),
        ("!S(−1, 4),  r = " + K("3<sup>2</sup> + 4<sup>2</sup>") + " = 5", "r = |SB|."),
        ("!(x + 1)<sup>2</sup> + (y − 4)<sup>2</sup> = 25", ""),
        ("@slika", mreza((-7, 5), (-2, 10), _vr1, sirina=300)),
        "## b)",
        (U("|AB| · |y|", "2") + " = " + U("6|y|", "2") + " = 3  ⇒  y = ±1", "Višina na AB je oddaljenost točke C od osi x."),
        ("y = 1:  (x + 1)<sup>2</sup> + 9 = 25  ⇒  x = −1 ± 4", ""),
        ("y = −1:  (x + 1)<sup>2</sup> + 25 = 25  ⇒  x = −1", "Premica y = −1 se krožnice le dotakne."),
        ("!C<sub>1</sub>(−5, 1),  C<sub>2</sub>(3, 1),  C<sub>3</sub>(−1, −1)", ""),
        "## c)",
        ("(x + 1)<sup>2</sup> + (x − 4)<sup>2</sup> = 25  ⇒  x<sup>2</sup> − 3x − 4 = 0  ⇒  x = 4", "Vstavimo y = x; rešitev x = −1 ni v prvem kvadrantu."),
        ("!E(4, 4),  F(−6, 4)", "F je zrcalna slika E čez simetralo x = −1, saj je trapez enakokrak."),
        ("!S = " + U("6 + 10", "2") + " · 4 = 32", "Osnovnici merita 6 in 10, višina 4."),
        "## d)",
        ("!C′(−1, 9)", "Ploščina je največja, ko je C najbolj oddaljena od AB: na simetrali x = −1, nad središčem za r = 5."),
    ],
)

vr2n2 = naloga(
    "2", ["zaporedja_vrste", "diferencialni_racun"], 13,
    r"Rešite naslednje tri naloge iz aritmetičnih zaporedij."
    r"<br>a) Izračunajte \(x\) in \(y\), če so \(9\), \(x\), \(y\) in \(1\) zaporedni členi aritmetičnega zaporedja. (3 točke)"
    r"<br>b) Izračunajte \(n\), če velja \(\log 3 + \log 9 + \log 27 + \ldots + \log 3^{99} = \log 3^n\). (4 točke)"
    r"<br>c) Vsota prvih petih členov nekega aritmetičnega zaporedja je 25. Med takimi zaporedji izberite tistega, ki ima vsoto kvadratov prvih treh členov najmanjšo, in zapišite njegovih prvih pet členov. (6 točk)",
    r"a) \(x = \frac{19}{3}\), \(y = \frac{11}{3}\) &nbsp; b) \(n = 4950\) &nbsp; c) \(-1, 2, 5, 8, 11\)",
    [
        "## a)",
        ("1 = 9 + 3d  ⇒  d = −" + U("8", "3"), ""),
        ("!x = " + U("19", "3") + ",  y = " + U("11", "3"), ""),
        "## b)",
        ("log 3 + 2 log 3 + 3 log 3 + … + 99 log 3 = (1 + 2 + … + 99) log 3", "log 3ᵏ = k log 3."),
        ("1 + 2 + … + 99 = " + U("99 · 100", "2") + " = 4950", ""),
        ("!n = 4950", ""),
        "## c)",
        ("S<sub>5</sub> = 5a<sub>1</sub> + 10d = 25  ⇒  a<sub>1</sub> = 5 − 2d", ""),
        ("S(d) = (5 − 2d)<sup>2</sup> + (5 − d)<sup>2</sup> + 5<sup>2</sup>", "Tretji člen a₁ + 2d je vedno 5."),
        ("S′(d) = −4(5 − 2d) − 2(5 − d) = 10d − 30 = 0  ⇒  d = 3", "S je kvadratna funkcija s pozitivnim vodilnim koeficientom, zato je to minimum."),
        ("a<sub>1</sub> = −1", ""),
        ("!−1, 2, 5, 8, 11", ""),
    ],
)

vr2n3 = naloga(
    "3", "funkcije", 12,
    r"Dana je funkcija \(f(x) = \cos x\)."
    r"<br>a) Izračunajte ničle funkcije \(f_1(x) = f(2x) + 1\). (2 točki)"
    r"<br>b) Za katera števila \(x \in \mathbb{R}\) funkcija \(f_2(x) = \dfrac{1}{4(f(x))^2 - 1}\) ni definirana? (3 točke)"
    r"<br>c) Izberite števili \(a > 0\) in \(b\) tako, da bo interval \([-4, 2]\) zaloga vrednosti funkcije \(f_3(x) = af(x) + b\). (2 točki)"
    r"<br>d) Rešite enačbo \(2(f(x))^2 + f\left(\frac{\pi}{2} - 2x\right) = 2f(2x)\). (5 točk)",
    r"a) \(x = \frac{\pi}{2} + k\pi\) &nbsp; b) \(x = \pm\frac{\pi}{3} + 2k\pi\), \(x = \pm\frac{2\pi}{3} + 2k\pi\) &nbsp; c) \(a = 3\), \(b = -1\) &nbsp; d) \(x = k\pi\), \(x = -\frac{\pi}{4} + k\pi\), \(k \in \mathbb{Z}\)",
    [
        "## a)",
        ("cos 2x + 1 = 0  ⇒  2x = π + 2kπ", ""),
        ("!x = " + U("π", "2") + " + kπ,  k ∈ ℤ", ""),
        "## b)",
        ("4 cos<sup>2</sup> x − 1 = 0  ⇒  cos x = ±" + U("1", "2"), "Imenovalec ne sme biti 0."),
        ("!x = ±" + U("π", "3") + " + 2kπ  in  x = ±" + U("2π", "3") + " + 2kπ,  k ∈ ℤ", "Krajše: x = ±π/3 + kπ."),
        "## c)",
        ("Z<sub>f₃</sub> = [−a + b, a + b] = [−4, 2]", "Ker je a > 0, cos x pa zavzame vse vrednosti na [−1, 1]."),
        ("!a = 3,  b = −1", ""),
        "## d)",
        ("2 cos<sup>2</sup> x + sin 2x = 2(cos<sup>2</sup> x − sin<sup>2</sup> x)", "cos(π/2 − 2x) = sin 2x in cos 2x = cos² x − sin² x."),
        ("2 sin<sup>2</sup> x + 2 sin x cos x = 0  ⇒  sin x (sin x + cos x) = 0", ""),
        ("sin x = 0  ali  tan x = −1", ""),
        ("!x = kπ  ali  x = −" + U("π", "4") + " + kπ,  k ∈ ℤ", ""),
    ],
)

POLE = [
    ("osnovna", 1, POLA1),
    ("visja", 1, POLA1),
    ("visja", 2, [vr2n1, vr2n2, vr2n3]),
]
