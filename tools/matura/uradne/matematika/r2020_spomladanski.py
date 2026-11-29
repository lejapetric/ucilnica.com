# Spomladanski rok 2020, prave pole RIC: M201-401-1-1 (osnovna), M201-402-1-1 in M201-402-1-2 (višja)
# Do leta 2020 sta imeli obe ravni enako izpitno polo 1 (12 nalog, 80 točk), višja raven še polo 2 (4 naloge, 40 točk).
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M201-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, MEJA, LIM, SISTEM, naloga, tabela, mreza, krivulja, tocka, svg, MODRA, RDECA
from slike import krivulja_omejena, crta, puscica, kot_lok

LETO, ROK = 2020, "spomladanski"
RIC = {
    "osnovna1": "https://www.ric.si/mma/m201-401-1-1/2020101314532042/?m=1602593600",
    "visja1": "https://www.ric.si/mma/m201-402-1-1/2020101314532249/?m=1602593602",
    "visja2": "https://www.ric.si/mma/m201-402-1-2/2020101314532360/?m=1602593603",
    "ocenjevanje": "https://www.ric.si/mma/m201-401-1-3/2020101314532171/?m=1602593601",
}
FUN = "/views/matematika/snov/funkcije/"


def _t(x, y, s, size=12, italic=True, anchor="start"):
    st = ' font-style="italic"' if italic else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}"{st} text-anchor="{anchor}" fill="currentColor">{s}</text>'


def _l(a, b, w=1.5, dash=False):
    d = ' stroke-dasharray="5 4"' if dash else ""
    return f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="currentColor" stroke-width="{w}"{d}/>'


# =================================================================== IZPITNA POLA 1 (obe ravni)
def _grafi():
    fun = [("A", lambda x: 2 * x + 1), ("B", lambda x: -x * x), ("C", lambda x: x ** 3), ("D", lambda x: 1 / x), ("E", lambda x: 1 / (x * x)),
           ("F", lambda x: math.log2(x) if x > 0 else None), ("G", lambda x: 2 ** x), ("H", lambda x: math.sqrt(x) if x >= 0 else None),
           ("I", lambda x: 1.5 * math.sin(x))]
    deli = []
    for c, f in fun:
        g = mreza((-3, 3), (-3, 3), lambda X, Y, f=f: krivulja_omejena(X, Y, f, -3, 3, -3, 3), sirina=130)
        deli.append(f'<div style="display:inline-block;margin:0 6px 6px 0;vertical-align:top"><b>{c}</b>{g}</div>')
    return '<div style="margin:0.5rem 0">' + "".join(deli) + "</div>"


p1n1 = naloga(
    "1", "funkcije", 6,
    r"V preglednici so podane funkcije. K vsaki funkciji zapišite črko grafa, ki ji ustreza (glejte rešeni primer). (Grafi so narisani na novo.)"
    + tabela(["Funkcija", "Graf"], [[r"\(f\colon \mathbb{R}_0^+ \to \mathbb{R},\ f(x) = \sqrt{x}\)", "H"], [r"\(f\colon \mathbb{R} - \{0\} \to \mathbb{R},\ f(x) = x^{-1}\)", ""],
                                   [r"\(f\colon \mathbb{R} \to \mathbb{R},\ f(x) = -x^2\)", ""], [r"\(f\colon \mathbb{R} \to \mathbb{R},\ f(x) = 2^x\)", ""],
                                   [r"\(f\colon \mathbb{R} - \{0\} \to \mathbb{R},\ f(x) = x^{-2}\)", ""], [r"\(f\colon \mathbb{R}^+ \to \mathbb{R},\ f(x) = \log_2 x\)", ""],
                                   [r"\(f\colon \mathbb{R} \to \mathbb{R},\ f(x) = x^3\)", ""]])
    + _grafi(),
    r"\(x^{-1}\): D, \(-x^2\): B, \(2^x\): G, \(x^{-2}\): E, \(\log_2 x\): F, \(x^3\): C",
    [
        ("!x<sup>−1</sup> = " + U("1", "x") + ": D", "Hiperbola v 1. in 3. kvadrantu."),
        ("!−x<sup>2</sup>: B", "Parabola, obrnjena navzdol, s temenom v izhodišču."),
        ("!2<sup>x</sup>: G", "Eksponentna funkcija gre skozi (0, 1)."),
        ("!x<sup>−2</sup> = " + U("1", "x<sup>2</sup>") + ": E", "Soda funkcija, vedno pozitivna."),
        ("!log<sub>2</sub> x: F", "Gre skozi (1, 0), definirana le za x > 0."),
        ("!x<sup>3</sup>: C", "Liha potenčna funkcija."),
    ],
)

p1n2 = naloga(
    "2", "algebrski_izrazi_enacbe_neenacbe", 5,
    r"Vsota dveh števil je enaka 5661. Drugo število je za 22 % vrednosti prvega števila večje od prvega števila. Izračunajte obe števili.",
    r"2550 in 3111",
    [
        (SISTEM("x + y = 5661", "y = 1,22x"), ""),
        ("2,22x = 5661", ""),
        ("!x = 2550,  y = 3111", ""),
    ],
)


def _pravokotnik():
    s = 30
    A, B, C, D = (20, 140), (20 + 6 * s, 140), (20 + 6 * s, 140 - 4 * s), (20, 140 - 4 * s)
    T, P = (B[0], 140 - 2 * s), (20 + 3 * s, D[1])
    return svg(230, 160, f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]} {D[0]},{D[1]}" fill="none" stroke="currentColor" stroke-width="1.5"/>'
               + _l(A, T) + _l(A, P) + kot_lok(A, T, P, 40) + kot_lok(A, B, T, 60) + kot_lok(A, P, D, 26)
               + _t(A[0] - 12, A[1] + 12, "A") + _t(B[0] + 4, B[1] + 12, "B") + _t(C[0] + 4, C[1], "C") + _t(D[0] - 12, D[1], "D")
               + _t(T[0] + 4, T[1] + 4, "T") + _t(P[0] - 4, P[1] - 4, "P") + _t(A[0] + 42, A[1] - 22, "φ") + _t(A[0] + 64, A[1] - 6, "φ₁") + _t(A[0] + 10, A[1] - 40, "φ₂"),
               "Pravokotnik ABCD s poltrakoma AT in AP")


p1n3 = naloga(
    "3", "geometrijski_liki_telesa", 5,
    r"Skicirajte pravokotnik \(ABCD\) in poltraka s skupnim izhodiščem v oglišču \(A\), ki razpolavljata vsak po eno od stranic \(BC\) in \(CD\). Izračunajte kot \(\varphi\) med danima poltrakoma, če je \(|AB| = 6\) cm in \(|AD| = 4\) cm.",
    r"\(\varphi = \arctan\dfrac{9}{13} \approx 34{,}70° = 34°42'\)",
    [
        ("@slika", _pravokotnik()),
        ("tan φ<sub>1</sub> = " + U("2", "6") + " = " + U("1", "3"), "T je razpolovišče BC, |BT| = 2."),
        ("tan(φ<sub>1</sub> + φ) = " + U("4", "3"), "P je razpolovišče CD, |DP| = 3, kot PAB ima tangens 4/3."),
        ("tan φ = " + U("4/3 − 1/3", "1 + 4/9") + " = " + U("9", "13"), "Tangens razlike kotov (kot med premicama)."),
        ("!φ ≈ 34,70° = 34°42′", ""),
    ],
)


def _p1n4(X, Y):
    return (krivulja(X, Y, lambda x: -2 * x * x - 4 * x, -3.3, 1.3) + tocka(X, Y, -1, 2, "T(−1, 2)", 6, -4)
            + tocka(X, Y, -2, 0, "−2", -16, 14) + tocka(X, Y, 0, 0))


p1n4 = naloga(
    "4", "funkcije", 8,
    r"Dana je kvadratna funkcija \(f\) s predpisom \(f(x) = -2x^2 - 4x\). Izračunajte ničli dane funkcije, izračunajte teme in narišite graf. Zapišite vse vrednosti \(x\), za katere je \(f(x) > 0\). "
    r"Na katerem intervalu je funkcija naraščajoča? Zapišite največji tak interval. Rešite enačbo \(f(x) = -10\). Nalogo rešite brez računala.",
    r"Ničli \(0\) in \(-2\), \(T(-1, 2)\); \(f(x) > 0\) za \(x \in (-2, 0)\); narašča na \((-\infty, -1]\); \(x_{1,2} = -1 \pm \sqrt{6}\)",
    [
        ("−2x(x + 2) = 0", ""),
        ("!x<sub>1</sub> = 0,  x<sub>2</sub> = −2", ""),
        ("!p = −1,  q = f(−1) = 2,  T(−1, 2)", "Teme leži na sredini med ničlama."),
        ("@slika", mreza((-4, 2), (-3, 3), _p1n4, sirina=220)),
        ("!f(x) > 0 za x ∈ (−2, 0)", "Med ničlama je parabola nad osjo x."),
        ("!narašča na (−∞, −1]", "Parabola je obrnjena navzdol, narašča levo od temena."),
        ("−2x<sup>2</sup> − 4x + 10 = 0  ⇒  x<sup>2</sup> + 2x − 5 = 0", ""),
        ("!x<sub>1,2</sub> = −1 ± " + K("6"), ""),
    ],
    snov=FUN + "kvadratna_razlaga.html",
)

p1n5 = naloga(
    "5", "funkcije", 6,
    r"Brez uporabe računala rešite enačbi:<br>5.1. \(9^{x-3} = 3\sqrt{3}\) (3 točke)<br>5.2. \(\log_{\frac{1}{5}}(3x - 2) = -2\) (3 točke)",
    r"5.1. \(x = \dfrac{15}{4}\) &nbsp; 5.2. \(x = 9\)",
    [
        "## 5.1",
        ("3<sup>2x−6</sup> = 3<sup>3/2</sup>", "Obe strani zapišemo kot potenci s osnovo 3."),
        ("2x − 6 = " + U("3", "2"), ""),
        ("!x = " + U("15", "4"), ""),
        "## 5.2",
        ("3x − 2 = (" + U("1", "5") + ")<sup>−2</sup> = 25", "Definicija logaritma."),
        ("!x = 9", ""),
    ],
    snov=FUN + "logaritemska_razlaga.html",
)


def _kvadrat_tp():
    o, s = 30, 130
    A, B, C, D = (o, o + s), (o + s, o + s), (o + s, o), (o, o)
    T, P = (o + s, o + s - s / 4), (o + s / 2, o)
    return svg(200, 180, f'<rect x="{o}" y="{o}" width="{s}" height="{s}" fill="none" stroke="currentColor" stroke-width="1.5"/>'
               + _l(A, T, 1.8) + _l(A, P, 1.8)
               + f'<circle cx="{T[0]}" cy="{T[1]:.1f}" r="2.5" fill="currentColor"/><circle cx="{P[0]}" cy="{P[1]}" r="2.5" fill="currentColor"/>'
               + _t(A[0] - 12, A[1] + 12, "A") + _t(B[0] + 4, B[1] + 12, "B") + _t(C[0] + 4, C[1], "C") + _t(D[0] - 12, D[1], "D")
               + _t(T[0] + 5, T[1] + 4, "T") + _t(P[0] - 4, P[1] - 5, "P"), "Kvadrat s točkama T in P")


p1n6 = naloga(
    "6", "vektorji_ravnina_prostor", 7,
    r"V kvadratu z oglišči \(A\), \(B\), \(C\), \(D\) in stranico dolžine \(a\) je točka \(P\) razpolovišče stranice \(CD\). Točka \(T\) leži na stranici \(BC\) tako, da je \(|BT| : |TC| = 1 : 3\). Narišite skico. "
    r"Z vektorjema \(\vec{a} = \overrightarrow{AB}\) in \(\vec{b} = \overrightarrow{AD}\) izrazite vektorja \(\overrightarrow{AT}\) in \(\overrightarrow{AP}\). Preverite, da je skalarni produkt vektorjev \(\overrightarrow{AT}\) in \(\overrightarrow{AP}\) enak \(\dfrac{3}{4}a^2\).",
    r"\(\overrightarrow{AT} = \vec{a} + \dfrac{1}{4}\vec{b}\), \(\overrightarrow{AP} = \vec{b} + \dfrac{1}{2}\vec{a}\)",
    [
        ("@slika", _kvadrat_tp()),
        ("!AT⃗ = a⃗ + " + U("1", "4") + "b⃗", "BC⃗ = b⃗, BT je četrtina BC."),
        ("!AP⃗ = b⃗ + " + U("1", "2") + "a⃗", "DC⃗ = a⃗, P je razpolovišče."),
        ("AT⃗ · AP⃗ = " + U("1", "2") + "a⃗·a⃗ + " + U("9", "8") + "a⃗·b⃗ + " + U("1", "4") + "b⃗·b⃗", "Distributivnost skalarnega produkta."),
        ("a⃗·a⃗ = b⃗·b⃗ = a<sup>2</sup>,  a⃗·b⃗ = 0", "Stranici kvadrata sta pravokotni."),
        ("!AT⃗ · AP⃗ = " + U("1", "2") + "a<sup>2</sup> + " + U("1", "4") + "a<sup>2</sup> = " + U("3", "4") + "a<sup>2</sup>", ""),
    ],
)

p1n7 = naloga(
    "7", "funkcije", 6,
    r"Naj bo \(a \in \mathbb{Z}\). Vrednost izraza \((1 - \sin x)^2 + \cos^2 x - 2\) je enaka vrednosti izraza \(a \cdot \sin x\) za vsak \(x \in \mathbb{R}\). Izračunajte \(a\). Za katere \(x \in \mathbb{R}\) je vrednost tega izraza enaka 1?",
    r"\(a = -2\); \(x = -\dfrac{\pi}{6} + 2k\pi\) ali \(x = \dfrac{7\pi}{6} + 2k\pi\), \(k \in \mathbb{Z}\)",
    [
        ("1 − 2 sin x + sin<sup>2</sup> x + cos<sup>2</sup> x − 2 = −2 sin x", "sin²x + cos²x = 1."),
        ("!a = −2", ""),
        ("−2 sin x = 1  ⇒  sin x = −" + U("1", "2"), ""),
        ("!x = −" + U("π", "6") + " + 2kπ  ali  x = " + U("7π", "6") + " + 2kπ,  k ∈ ℤ", ""),
    ],
    snov=FUN + "kotne_razlaga.html",
)


def _p1n8(X, Y, resitev=False):
    s = ""
    if resitev:
        n = 40
        lok = " ".join(f"{X(2 * math.cos(math.pi + t * math.pi / 2 / n)):.1f},{Y(2 * math.sin(math.pi + t * math.pi / 2 / n)):.1f}" for t in range(n + 1))
        s += f'<polygon points="{lok}" fill="{MODRA}" fill-opacity="0.25" stroke="none"/>'
    return (s + f'<circle cx="{X(0):.1f}" cy="{Y(0):.1f}" r="{X(2) - X(0):.1f}" fill="none" stroke="{MODRA}" stroke-width="2"/>'
            + krivulja(X, Y, lambda x: -x - 2, -4, 1, RDECA)
            + _t(X(-3.6), Y(1.8), "p") + _t(X(1.5), Y(2.0), "K"))


p1n8 = naloga(
    "8", "stoznice", 7,
    r"Na sliki sta narisani krožnica \(K\) in premica \(p\)." + mreza((-4, 3), (-3, 3), _p1n8, sirina=240)
    + r"8.1. Zapišite enačbi narisanih krivulj. (3 točke)<br>8.2. Izračunajte ploščino manjšega krožnega odseka, ki ga omejujeta premica \(p\) in krožnica \(K\). (4 točke)",
    r"8.1. \(x^2 + y^2 = 4\), \(y = -x - 2\) &nbsp; 8.2. \(S = \pi - 2\)",
    [
        "## 8.1",
        ("!K: x<sup>2</sup> + y<sup>2</sup> = 4", "Središče v izhodišču, polmer 2."),
        ("!p: y = −x − 2", "Premica gre skozi (−2, 0) in (0, −2)."),
        "## 8.2",
        ("S = S<sub>izseka</sub> − S<sub>trikotnika</sub> = " + U("πr<sup>2</sup>", "4") + " − " + U("r<sup>2</sup>", "2"), "Središčni kot odseka je 90°."),
        ("!S = π − 2 ≈ 1,14", ""),
        ("@slika", mreza((-4, 3), (-3, 3), lambda X, Y: _p1n8(X, Y, True), sirina=240)),
    ],
)

p1n9 = naloga(
    "9", ["diferencialni_racun", "integralski_racun"], 6,
    r"Funkcija \(f\colon \mathbb{R} - \{0\} \to \mathbb{R}\) ima predpis \(f(x) = \dfrac{1}{x^2} - 2\cos x + \mathrm{e}^{3x}\)."
    r"<br>9.1. Izračunajte odvod funkcije \(f\). (3 točke)<br>9.2. Izračunajte nedoločeni integral funkcije \(f\). (3 točke)",
    r"9.1. \(f'(x) = -\dfrac{2}{x^3} + 2\sin x + 3\mathrm{e}^{3x}\) &nbsp; 9.2. \(\displaystyle\int f(x)\,\mathrm{d}x = -\dfrac{1}{x} - 2\sin x + \dfrac{\mathrm{e}^{3x}}{3} + C\)",
    [
        "## 9.1",
        ("!f′(x) = −" + U("2", "x<sup>3</sup>") + " + 2 sin x + 3e<sup>3x</sup>", "(x<sup>−2</sup>)′ = −2x<sup>−3</sup>; odvod posredne funkcije pri e<sup>3x</sup>."),
        "## 9.2",
        ("!" + INT("", "") + " f(x) dx = −" + U("1", "x") + " − 2 sin x + " + U("e<sup>3x</sup>", "3") + " + C", "Konstanta je lahko na x < 0 in x > 0 različna."),
    ],
)

p1n10 = naloga(
    "10", "zaporedja_vrste", 8,
    r"Dana so zaporedja s splošnimi členi \(a_n = \dfrac{3n}{2n + 1}\), \(b_n = 2^n + 1\) in \(c_n = 3^{-n}\)."
    r"<br>10.1. Dokažite, da je zaporedje s splošnim členom \(a_n\) omejeno. (3 točke)"
    r"<br>10.2. Dokažite, da je zaporedje s splošnim členom \(b_n\) naraščajoče. (3 točke)"
    r"<br>10.3. Izračunajte \(\lim\limits_{n\to\infty} a_n\) in \(\lim\limits_{n\to\infty} c_n\). (2 točki)",
    r"10.1. \(0 < a_n < \dfrac{3}{2}\) &nbsp; 10.2. \(b_{n+1} - b_n = 2^n > 0\) &nbsp; 10.3. \(\dfrac{3}{2}\) in 0",
    [
        "## 10.1",
        ("a<sub>n</sub> > 0", "Števec in imenovalec sta pozitivna (spodnja meja 0)."),
        ("!a<sub>n</sub> = " + U("3n", "2n + 1") + " < " + U("3n + 3/2", "2n + 1") + " = " + U("3", "2"), "Zgornja meja 3/2, zato je zaporedje omejeno."),
        "## 10.2",
        ("!b<sub>n+1</sub> − b<sub>n</sub> = 2<sup>n+1</sup> − 2<sup>n</sup> = 2<sup>n</sup> > 0", "Vsak naslednji člen je večji."),
        "## 10.3",
        ("!" + LIM("n→∞") + " a<sub>n</sub> = " + U("3", "2") + ",  " + LIM("n→∞") + " c<sub>n</sub> = 0", "c<sub>n</sub> = (1/3)<sup>n</sup>, |q| < 1."),
    ],
)

p1n11 = naloga(
    "11", "verjetnostni_racun", 8,
    r"Dane so števke 1, 2, 3, 4 in 7."
    r"<br>11.1. Iz danih števk naključno sestavimo trimestno število, pri katerem se števke lahko ponavljajo. Kolikšna je verjetnost, da sestavimo število, ki je deljivo s 4? (4 točke)"
    r"<br>11.2. Iz danih števk naključno sestavimo trimestno število, pri katerem se števke ne smejo ponavljati. Kolikšna je verjetnost, da sestavimo število, ki je deljivo s 3? (4 točke)",
    r"11.1. \(\dfrac{1}{5}\) &nbsp; 11.2. \(\dfrac{2}{5}\)",
    [
        "## 11.1",
        ("n = 5<sup>3</sup> = 125", "Variacije s ponavljanjem."),
        ("12, 24, 32, 44, 72", "Število je deljivo s 4, ko je zadnji dvomestni del deljiv s 4."),
        ("m = 5 · 5 = 25", "Stotice so poljubne."),
        ("!P = " + U("25", "125") + " = " + U("1", "5"), ""),
        "## 11.2",
        ("n = 5 · 4 · 3 = 60", "Variacije brez ponavljanja."),
        ("{1, 2, 3}, {2, 3, 4}, {2, 3, 7}, {1, 4, 7}", "Deljivo s 3, ko je vsota števk deljiva s 3."),
        ("m = 4 · 3! = 24", ""),
        ("!P = " + U("24", "60") + " = " + U("2", "5"), ""),
    ],
)

p1n12 = naloga(
    "12", "geometrijski_liki_telesa", 8,
    r"V pravilni štiristrani piramidi je stranska višina \(v_1\) za 4 cm daljša od višine piramide \(v\). Izračunajte dolžino osnovnega roba piramide, če meri njena prostornina \(22\ \mathrm{cm}^3\). Nalogo rešite brez uporabe računala.",
    r"\(a = 2\sqrt{22}\) cm",
    [
        ("v<sub>1</sub><sup>2</sup> = v<sup>2</sup> + (" + U("a", "2") + ")<sup>2</sup>,  v<sub>1</sub> = v + 4", "Pravokotni trikotnik iz višine, stranske višine in polovice osnovnega roba."),
        ("8v + 16 = " + U("a<sup>2</sup>", "4") + "  ⇒  a<sup>2</sup> = 32v + 64", ""),
        (U("1", "3") + "a<sup>2</sup> v = 22  ⇒  (32v + 64)v = 66", "Prostornina piramide."),
        ("16v<sup>2</sup> + 32v − 33 = 0  ⇒  v = " + U("3", "4") + " cm", "Pozitivna rešitev: v = (−32 + 56)/32."),
        ("!a<sup>2</sup> = 24 + 64 = 88,  a = 2" + K("22") + " cm", ""),
    ],
)

POLA1 = [p1n1, p1n2, p1n3, p1n4, p1n5, p1n6, p1n7, p1n8, p1n9, p1n10, p1n11, p1n12]

# =================================================================== IZPITNA POLA 2 (višja raven)


def _vr1(X, Y):
    f = lambda x: (x * x - 9) / (x + 1)
    return (crta(X, Y, -1, -9, -1, 9, "currentColor", crtkano=True) + krivulja(X, Y, lambda x: x - 1, -8, 8, RDECA)
            + krivulja_omejena(X, Y, f, -8, 8, -9, 9) + tocka(X, Y, -3, 0, "−3", -14, 14) + tocka(X, Y, 3, 0, "3", 4, 14)
            + f'<text x="{X(1.2):.1f}" y="{Y(7):.1f}" font-size="11" fill="{RDECA}">y = x − 1</text>')


vr2n1 = naloga(
    "1", "funkcije", 14,
    r"Naloga 1 je obvezna. Dana je funkcija \(f\) s predpisom \(f(x) = \dfrac{x^2 - 9}{x + 1}\)."
    r"<br>1.1. Zapišite ničli in pol funkcije \(f\). Zapišite enačbo poševne asimptote grafa funkcije \(f\) in graf narišite. (4 točke)"
    r"<br>1.2. Izračunajte, pod kolikšnim kotom graf funkcije \(f\) seka ordinatno os. (3 točke)"
    r"<br>1.3. Zapišite enačbo normale na graf funkcije \(f\) v točki \(T(x_0, -4)\), \(x_0 > 0\). (3 točke)"
    r"<br>1.4. Izračunajte nedoločeni integral funkcije \(h\), dane s predpisom \(h(x) = \dfrac{1}{f(x)}\). (4 točke)",
    r"1.1. ničli \(\pm 3\), pol \(-1\), asimptota \(y = x - 1\) &nbsp; 1.2. \(\varphi = 90° - \arctan 9 \approx 6{,}34°\) &nbsp; 1.3. \(y = -\dfrac{1}{3}x - \dfrac{11}{3}\) "
    r"&nbsp; 1.4. \(\dfrac{1}{3}\ln|x + 3| + \dfrac{2}{3}\ln|x - 3| + C\)",
    [
        "## 1.1",
        ("!ničli x = ±3,  pol x = −1", ""),
        ("(x<sup>2</sup> − 9) : (x + 1) = x − 1, ostanek −8", "Deljenje polinomov."),
        ("!y = x − 1", "Poševna asimptota je količnik."),
        ("@slika", mreza((-8, 8), (-9, 9), _vr1, sirina=300, korak=1, oznake=True)),
        "## 1.2",
        ("f′(x) = " + U("2x(x + 1) − (x<sup>2</sup> − 9)", "(x + 1)<sup>2</sup>") + " = " + U("x<sup>2</sup> + 2x + 9", "(x + 1)<sup>2</sup>"), ""),
        ("f′(0) = 9", "Smerni koeficient tangente v presečišču z osjo y."),
        ("!φ = 90° − arctan 9 ≈ 6,34°", "Kot z ordinatno osjo dopolnjuje naklonski kot do 90°."),
        "## 1.3",
        ("x<sup>2</sup> − 9 = −4(x + 1)  ⇒  x<sup>2</sup> + 4x − 5 = 0", ""),
        ("x<sub>0</sub> = 1,  f′(1) = " + U("12", "4") + " = 3", "Druga rešitev −5 ni pozitivna."),
        ("k<sub>n</sub> = −" + U("1", "3"), "Normala je pravokotna na tangento."),
        ("!y = −" + U("1", "3") + "x − " + U("11", "3"), "y + 4 = −(x − 1)/3."),
        "## 1.4",
        ("h(x) = " + U("x + 1", "x<sup>2</sup> − 9") + " = " + U("A", "x + 3") + " + " + U("B", "x − 3"), "Razcep na parcialne ulomke."),
        ("x + 1 = A(x − 3) + B(x + 3)  ⇒  A = " + U("1", "3") + ",  B = " + U("2", "3"), "Vstavimo x = −3 in x = 3."),
        ("!" + INT("", "") + " h(x) dx = " + U("1", "3") + " ln|x + 3| + " + U("2", "3") + " ln|x − 3| + C", ""),
    ],
    snov=FUN + "racionalna_razlaga.html",
)


def _vr2(X, Y):
    n = 60
    lok = " ".join(f"{X(2 * math.cos(3 * math.pi / 4 + t * 3 * math.pi / 2 / n)):.1f},{Y(1 + 2 * math.sin(3 * math.pi / 4 + t * 3 * math.pi / 2 / n)):.1f}" for t in range(n + 1))
    return (f'<polygon points="{X(0):.1f},{Y(1):.1f} {lok}" fill="{MODRA}" fill-opacity="0.2" stroke="none"/>'
            + f'<circle cx="{X(0):.1f}" cy="{Y(1):.1f}" r="{X(2) - X(0):.1f}" fill="none" stroke="{MODRA}" stroke-width="2"/>'
            + krivulja(X, Y, lambda x: abs(x) + 1, -3, 3, RDECA) + tocka(X, Y, 0, 1, "S(0, 1)", 6, 12)
            + f'<text x="{X(-0.5):.1f}" y="{Y(3.8):.1f}" font-size="13" font-style="italic" fill="{RDECA}">F</text>'
            + f'<text x="{X(-2.6):.1f}" y="{Y(-0.6):.1f}" font-size="13" font-style="italic" fill="{MODRA}">E − F</text>')


vr2n2 = naloga(
    "2", "mnozice", 14,
    r"Naloga 2 je obvezna. Rešite naslednje naloge."
    r"<br>2.1. Dani sta množici \(A = \{x \in \mathbb{Q};\ |x - 2| - 2x = 1\}\) in \(B = \left\{n \in \mathbb{N};\ \dbinom{n+2}{n} = \dfrac{n!}{(n-2)!} + 4\right\}\). Zapišite množice \(A\), \(B\) in \(A \times B\), tako da naštejete njihove elemente. (5 točk)"
    r"<br>2.2. Vsako izmed množic \(C = \{x \in \mathbb{R};\ |2x - 5| \le 2\}\), \(D = \left\{x \in \mathbb{R};\ \dfrac{x}{x - 2} \ge 2\right\}\) in \(C \cap D\) zapišite kot interval. (4 točke)"
    r"<br>2.3. V kompleksni ravnini narišite množici \(E = \{z \in \mathbb{C};\ |z|^2 + |z - 2\mathrm{i}|^2 \le 10\}\) in \(F = \{z \in \mathbb{C};\ |\mathrm{Re}\,z| + 1 < \mathrm{Im}\,z\}\). Dokažite, da je ploščina območja \(E - F\) enaka \(3\pi\). (5 točk)",
    r"2.1. \(A = \left\{\dfrac{1}{3}\right\}\), \(B = \{2, 3\}\), \(A \times B = \left\{\left(\dfrac{1}{3}, 2\right), \left(\dfrac{1}{3}, 3\right)\right\}\) &nbsp; "
    r"2.2. \(C = \left[\dfrac{3}{2}, \dfrac{7}{2}\right]\), \(D = (2, 4]\), \(C \cap D = \left(2, \dfrac{7}{2}\right]\)",
    [
        "## 2.1",
        ("x ≥ 2: x − 2 − 2x = 1 ⇒ x = −3", "Ni rešitev, ker −3 < 2."),
        ("x < 2: 2 − x − 2x = 1 ⇒ x = " + U("1", "3"), ""),
        ("!A = {" + U("1", "3") + "}", ""),
        (U("(n + 2)(n + 1)", "2") + " = n(n − 1) + 4  ⇒  n<sup>2</sup> − 5n + 6 = 0", "Izrazimo binomski koeficient in ulomek s fakultetami."),
        ("!B = {2, 3}", "Obe rešitvi sta naravni in n ≥ 2."),
        ("!A × B = {(" + U("1", "3") + ", 2), (" + U("1", "3") + ", 3)}", ""),
        "## 2.2",
        ("!−2 ≤ 2x − 5 ≤ 2  ⇒  C = [" + U("3", "2") + ", " + U("7", "2") + "]", ""),
        (U("x", "x − 2") + " − 2 ≥ 0  ⇒  " + U("4 − x", "x − 2") + " ≥ 0", "Ne množimo z x − 2, ker ne poznamo predznaka."),
        ("!D = (2, 4]", ""),
        ("!C ∩ D = (2, " + U("7", "2") + "]", ""),
        "## 2.3",
        ("x<sup>2</sup> + y<sup>2</sup> + x<sup>2</sup> + (y − 2)<sup>2</sup> ≤ 10  ⇒  x<sup>2</sup> + (y − 1)<sup>2</sup> ≤ 4", "E je krog s središčem (0, 1) in polmerom 2."),
        ("F: y > |x| + 1", "Območje nad grafom y = |x| + 1, ki ima vrh v središču kroga in kraka pod kotom 45°."),
        ("@slika", mreza((-3, 3), (-1.5, 4), _vr2, sirina=240)),
        ("!S(E − F) = " + U("3", "4") + " · π · 2<sup>2</sup> = 3π", "F odreže četrtino kroga (pravi kot med krakoma)."),
    ],
)

vr2n3 = naloga(
    "3", ["diferencialni_racun", "integralski_racun"], 12,
    r"Naloga 3 je izbirna (izberete nalogo 3 ali 4). Naj bo dana funkcija \(f\colon \mathbb{R} \to \mathbb{R}\) s predpisom \(f(x) = x\sin x\)."
    r"<br>3.1. Dokažite, da je funkcija \(f\) soda. (1 točka)"
    r"<br>3.2. Izračunajte limito \(\lim\limits_{x\to 0} \dfrac{x \cdot f'(x)}{f(x)}\). (4 točke)"
    r"<br>3.3. Izračunajte \(\displaystyle\int f(x)\,\mathrm{d}x\). (3 točke)"
    r"<br>3.4. Za vsako naravno število \(n\) naj \(S_n\) označuje ploščino lika, ki ga graf funkcije \(f\) omejuje z abscisno osjo med dvema sosednjima ničlama \(x_n = n\pi\) in \(x_{n+1} = (n + 1)\pi\). "
    r"Dokažite, da je za vsak \(n \in \mathbb{N}\) ploščina \(S_n = (2n + 1)\pi\). (4 točke)",
    r"3.2. 2 &nbsp; 3.3. \(-x\cos x + \sin x + C\)",
    [
        "## 3.1",
        ("!f(−x) = (−x) sin(−x) = x sin x = f(x)", "Sinus je lih."),
        "## 3.2",
        ("f′(x) = sin x + x cos x", ""),
        (U("x f′(x)", "f(x)") + " = " + U("x(sin x + x cos x)", "x sin x") + " = 1 + " + U("x", "sin x") + " cos x", ""),
        ("!" + LIM("x→0") + " = 1 + 1 · 1 = 2", LIM("x→0") + " x / sin x = 1."),
        "## 3.3",
        ("u = x,  dv = sin x dx  ⇒  du = dx,  v = −cos x", "Integracija po delih."),
        ("!" + INT("", "") + " x sin x dx = −x cos x + " + INT("", "") + " cos x dx = −x cos x + sin x + C", ""),
        "## 3.4",
        ("S<sub>n</sub> = |" + INT("(n+1)π", "nπ") + " x sin x dx| = |(−x cos x + sin x)" + MEJA("(n+1)π", "nπ") + "|", ""),
        ("= |−(n + 1)π cos((n + 1)π) + nπ cos(nπ)|", "sin(kπ) = 0."),
        ("= |(−1)<sup>n</sup>((n + 1)π + nπ)|", "cos((n + 1)π) = −cos(nπ) = −(−1)<sup>n</sup>."),
        ("!S<sub>n</sub> = (2n + 1)π", ""),
    ],
)

vr2n4 = naloga(
    "4", "zaporedja_vrste", 12,
    r"Naloga 4 je izbirna (izberete nalogo 3 ali 4). Naj bo funkcija \(f\) dana s predpisom \(f(x) = \displaystyle\sum_{k=0}^{100} x^k = 1 + x + x^2 + x^3 + \ldots + x^{100}\)."
    r"<br>4.1. Izračunajte \(f(1)\) in \(f\left(\dfrac{1}{2}\right)\). (3 točke)"
    r"<br>4.2. Brez uporabe računala izračunajte \(\displaystyle\int_0^1 (x - 1)f(x)\,\mathrm{d}x\). (3 točke)"
    r"<br>4.3. Naj bo \(f_n(x) = \displaystyle\sum_{k=0}^{n} x^k = 1 + x + x^2 + \ldots + x^n\) za vsak \(n \in \mathbb{N}\). Izračunajte \(\lim\limits_{n\to\infty} f_n\left(\dfrac{1}{4}\right)\). (2 točki)"
    r"<br>4.4. Z matematično (popolno) indukcijo dokažite, da za vsak \(n \in \mathbb{N}\) velja \(f_n(-1) = 0\), če je \(n\) liho število, in \(f_n(-1) = 1\), če je \(n\) sodo število. (4 točke)",
    r"4.1. \(f(1) = 101\), \(f\left(\dfrac{1}{2}\right) = 2 - \dfrac{1}{2^{100}}\) &nbsp; 4.2. \(-\dfrac{101}{102}\) &nbsp; 4.3. \(\dfrac{4}{3}\)",
    [
        "## 4.1",
        ("!f(1) = 101", "101 sumandov, vsak enak 1."),
        ("!f(" + U("1", "2") + ") = " + U("1 − (1/2)<sup>101</sup>", "1 − 1/2") + " = 2 − " + U("1", "2<sup>100</sup>"), "Vsota prvih 101 členov geometrijskega zaporedja."),
        "## 4.2",
        ("(x − 1) f(x) = x<sup>101</sup> − 1", "Teleskopski produkt (ali formula za vsoto geometrijskega zaporedja)."),
        ("!" + INT("1", "0") + " (x<sup>101</sup> − 1) dx = " + U("1", "102") + " − 1 = −" + U("101", "102"), ""),
        "## 4.3",
        ("!" + LIM("n→∞") + " f<sub>n</sub>(" + U("1", "4") + ") = 1 + " + U("1", "4") + " + " + U("1", "16") + " + … = " + U("1", "1 − 1/4") + " = " + U("4", "3"), "Geometrijska vrsta s q = 1/4."),
        "## 4.4",
        ("f<sub>1</sub>(−1) = 1 − 1 = 0,  f<sub>2</sub>(−1) = 1 − 1 + 1 = 1", "Baza indukcije."),
        ("f<sub>n+1</sub>(−1) = f<sub>n</sub>(−1) + (−1)<sup>n+1</sup>", "Indukcijski korak."),
        ("n lih: f<sub>n+1</sub>(−1) = 0 + 1 = 1;  n sod: f<sub>n+1</sub>(−1) = 1 − 1 = 0", "Po indukcijski predpostavki; n + 1 je nasprotne parnosti."),
        ("!Trditev velja za vse n ∈ ℕ.", ""),
    ],
)

# =================================================================== POLE
POLE = [
    ("osnovna", 1, POLA1),
    ("visja", 1, POLA1),
    ("visja", 2, [vr2n1, vr2n2, vr2n3, vr2n4]),
]
