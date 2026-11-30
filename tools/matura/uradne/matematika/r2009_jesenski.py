# Jesenski rok 2009, prave pole RIC: M092-401-1-1 (osnovna), M092-402-1-1 in M092-402-1-2 (višja)
# Stara oblika mature: obe ravni imata enako izpitno polo 1 (12 nalog, 80 točk), višja raven še polo 2 (3 obvezne naloge, 40 točk).
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M092-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, naloga, mreza, krivulja, tocka, tabela, MODRA, RDECA
from slike import crta, krivulja_omejena, poligon, trig_graf

LETO, ROK = 2009, "jesenski"
RIC = {
    "osnovna1": "https://www.ric.si/mma/m092-401-1-1/2010100113555890/?m=1285934158",
    "visja1": "https://www.ric.si/mma/m092-402-1-1/2010100113571609/?m=1285934236",
    "visja2": "https://www.ric.si/mma/m092-402-1-2/2010100113573790/?m=1285934257",
    "ocenjevanje": "https://www.ric.si/mma/m092-401-1-3/2010100113562635/?m=1285934187",
}
NAVODILO = {("visja", 2): "90 minut, 3 strukturirane naloge, 40 točk. Vse naloge so obvezne. Računalo je dovoljeno."}
FUN = "/views/matematika/snov/funkcije/"


# =================================================================== IZPITNA POLA 1 (obe ravni)
def _p1n1(X, Y):
    return crta(X, Y, 0, 0, 5, 5, MODRA) + tocka(X, Y, 5, 5, "z = 5 + 5i", -30, -8)


p1n1 = naloga(
    "1", "stevilske_mnozice", 6,
    r"Zapišite kompleksno število \(z = (2 - \mathrm{i})(1 + 3\mathrm{i})\) v obliki \(a + b\mathrm{i}\), \(a, b \in \mathbb{R}\). Število \(z\) narišite v kompleksni ravnini in izračunajte \(|z|\). Rezultat delno korenite.",
    r"\(z = 5 + 5\mathrm{i}\), \(|z| = 5\sqrt{2}\)",
    [
        ("z = 2 + 6i − i − 3i<sup>2</sup> = 2 + 5i + 3", "Množimo vsak člen z vsakim in upoštevamo i² = −1."),
        ("!z = 5 + 5i", ""),
        ("@slika", mreza((-1, 7), (-1, 7), _p1n1, sirina=200)),
        ("|z| = " + K("5<sup>2</sup> + 5<sup>2</sup>") + " = " + K("50"), ""),
        ("!|z| = 5" + K("2"), ""),
    ],
)

p1n2 = naloga(
    "2", "funkcije", 6,
    r"Rešite enačbo \(\log(x + 15) + \log x = 2\).",
    r"\(x = 5\)",
    [
        ("log(x(x + 15)) = 2  ⇒  x(x + 15) = 100", "Vsota logaritmov je logaritem produkta; log 100 = 2."),
        ("x<sup>2</sup> + 15x − 100 = 0  ⇒  (x + 20)(x − 5) = 0", ""),
        ("x<sub>1</sub> = −20,  x<sub>2</sub> = 5", ""),
        ("!x = 5", "Pri x = −20 logaritem ni definiran, zato ta rešitev odpade."),
    ],
)

p1n3 = naloga(
    "3", "funkcije", 7,
    r"Dan je polinom \(p(x) = 10x^3 - 19x^2 + ax + 4\). Določite realno število \(a\) tako, da bo število 2 ničla tega polinoma. Nato poiščite še preostali ničli polinoma \(p\).",
    r"\(a = -4\); preostali ničli \(-\frac{1}{2}\) in \(\frac{2}{5}\)",
    [
        ("p(2) = 80 − 76 + 2a + 4 = 2a + 8 = 0", ""),
        ("!a = −4", ""),
        ("p(x) = (x − 2)(10x<sup>2</sup> + x − 2)", "Delimo s (x − 2) ali uporabimo Hornerjev algoritem."),
        ("10x<sup>2</sup> + x − 2 = 0  ⇒  x = " + U("−1 ± 9", "20"), ""),
        ("!x<sub>2</sub> = " + U("2", "5") + ",  x<sub>3</sub> = −" + U("1", "2"), ""),
    ],
)


def _p1n4(X, Y):
    return krivulja(X, Y, lambda x: 2 * x - 2, -0.5, 2.5, MODRA) + tocka(X, Y, 0.5, -1, "A", 6, 4)


p1n4 = naloga(
    "4", "funkcije", 7,
    r"V dani koordinatni sistem narišite premico z enačbo \(y = 2x - 2\). Na premici narišite točko \(A\) z ordinato \(-1\). Zapišite absciso točke \(A\) in izračunajte, koliko je točka \(A\) oddaljena od izhodišča koordinatnega sistema. Rezultat naj bo točen.",
    r"\(x_A = \frac{1}{2}\), \(d(O, A) = \frac{\sqrt{5}}{2}\)",
    [
        ("@slika", mreza((-3, 4), (-3, 3), _p1n4, sirina=210)),
        ("2x − 2 = −1  ⇒  x = " + U("1", "2"), ""),
        ("!A(" + U("1", "2") + ", −1)", ""),
        ("d = " + K(U("1", "4") + " + 1") + " = " + K(U("5", "4")), "Razdalja med O(0, 0) in A."),
        ("!d = " + U(K("5"), "2"), ""),
    ],
)

p1n5 = naloga(
    "5", "geometrijski_liki_telesa", 6,
    r"V enakokrakem trikotniku meri višina na osnovnico \(v_c = 5\ \mathrm{cm}\), kot \(\alpha\) ob osnovnici pa \(52^\circ\). Izračunajte dolžini osnovnice in kraka ter ploščino tega trikotnika. Rezultate zaokrožite na 3 mesta.",
    r"\(a \approx 6{,}35\ \mathrm{cm}\), \(c \approx 7{,}81\ \mathrm{cm}\), \(S \approx 19{,}5\ \mathrm{cm^2}\)",
    [
        ("@slika", poligon([(20, 120), (220, 120), (120, 20)], [(6, 132, "A"), (224, 132, "B"), (116, 14, "C"), (126, 80, "v"), (40, 114, "52°"), (150, 64, "a")], sirina=240, visina=140, crtkano=[(120, 20, 120, 120)])),
        ("sin α = " + U("v<sub>c</sub>", "a") + "  ⇒  a = " + U("5", "sin 52°"), "Višina razdeli trikotnik na dva pravokotna."),
        ("!krak a ≈ 6,35 cm", ""),
        (U("c", "2") + " = " + U("v<sub>c</sub>", "tan α") + " ≈ 3,906 cm", ""),
        ("!osnovnica c ≈ 7,81 cm", ""),
        ("!S = " + U("c · v<sub>c</sub>", "2") + " ≈ 19,5 cm<sup>2</sup>", ""),
    ],
)

p1n6 = naloga(
    "6", "algebrski_izrazi_enacbe_neenacbe", 6,
    r"Poenostavite izraz \(\dfrac{3}{x - 2} - \dfrac{1}{x + 2} - 4(x^2 - 4)^{-1}\); \(x \ne -2\), \(x \ne 2\).",
    r"\(\dfrac{2}{x - 2}\)",
    [
        ("4(x<sup>2</sup> − 4)<sup>−1</sup> = " + U("4", "(x − 2)(x + 2)"), "Skupni imenovalec je (x − 2)(x + 2)."),
        (U("3(x + 2) − (x − 2) − 4", "(x − 2)(x + 2)") + " = " + U("2x + 4", "(x − 2)(x + 2)"), ""),
        (U("2(x + 2)", "(x − 2)(x + 2)"), ""),
        ("!" + U("2", "x − 2"), ""),
    ],
)

p1n7 = naloga(
    "7", "funkcije", 8,
    r"Izračunajte ničle funkcije \(f(x) = 2\cos x - 1\) in narišite njen graf.",
    r"\(x = \pm\frac{\pi}{3} + 2k\pi\), \(k \in \mathbb{Z}\)",
    [
        ("2 cos x − 1 = 0  ⇒  cos x = " + U("1", "2"), ""),
        ("!x = ±" + U("π", "3") + " + 2kπ,  k ∈ ℤ", "Kosinus je enak ½ pri π/3 in pri −π/3, nato s periodo 2π."),
        ("@slika", trig_graf([(lambda x: 2 * math.cos(x) - 1, MODRA)], (-4, 5), (-3.5, 1.5), sirina=440, visina=190)),
        (None, "Graf funkcije 2 cos x premaknemo za 1 navzdol: največja vrednost je 1, najmanjša −3."),
    ],
)

_kvadrat = poligon([(30, 20), (150, 20), (150, 140), (30, 140)], [(14, 16, "C"), (86, 14, "M"), (156, 16, "D"), (14, 152, "A"), (156, 152, "B")], sirina=180, visina=165)
_kvadrat = _kvadrat.replace("</svg>", '<circle cx="90" cy="20" r="3" fill="currentColor"/></svg>')

p1n8 = naloga(
    "8", "vektorji_ravnina_prostor", 5,
    r"V kvadratu \(ABCD\) s stranico \(a\) je točka \(M\) razpolovišče stranice \(CD\). Izračunajte spodnje skalarne produkte. Rezultate vpišite v preglednico."
    + _kvadrat
    + tabela([r"\(\overrightarrow{AB} \cdot \overrightarrow{AD}\)", r"\(\overrightarrow{AB} \cdot \overrightarrow{AB}\)", r"\(\overrightarrow{AB} \cdot \overrightarrow{CD}\)", r"\(\overrightarrow{AB} \cdot \overrightarrow{AC}\)", r"\(\overrightarrow{AB} \cdot \overrightarrow{AM}\)"], [["", "", "", "", ""]]),
    r"\(a^2\), \(a^2\), \(a^2\), \(0\), \(\frac{a^2}{2}\)",
    [
        (None, "Oglišča beremo s slike, kot so narisana na uradni poli: C je levo zgoraj, D desno zgoraj. Postavimo A(0, 0), B(a, 0), C(0, a), D(a, a), M(a/2, a)."),
        ("!AB · AD = (a, 0) · (a, a) = a<sup>2</sup>", ""),
        ("!AB · AB = |AB|<sup>2</sup> = a<sup>2</sup>", ""),
        ("!AB · CD = (a, 0) · (a, 0) = a<sup>2</sup>", "CD je vzporeden z AB in enako usmerjen."),
        ("!AB · AC = (a, 0) · (0, a) = 0", "Vektorja sta pravokotna."),
        ("!AB · AM = (a, 0) · (" + U("a", "2") + ", a) = " + U("a<sup>2</sup>", "2"), ""),
        (None, "Navodila za ocenjevanje priznajo tudi rešitve za običajno poimenovanje kvadrata (D levo zgoraj): 0, a², −a², a², a²/2."),
    ],
)

p1n9 = naloga(
    "9", "diferencialni_racun", 8,
    r"Izračunajte presečišči parabole in premice z enačbama \(y = x^2 - x - 2\) in \(y = x + 1\). Izračunajte še kot, pod katerim se premica in parabola sekata v prvem kvadrantu. Rezultat zaokrožite na stotinko stopinje natančno.",
    r"\(T_1(3, 4)\), \(T_2(-1, 0)\); \(\varphi \approx 33{,}69^\circ\)",
    [
        ("x<sup>2</sup> − x − 2 = x + 1  ⇒  x<sup>2</sup> − 2x − 3 = 0  ⇒  (x − 3)(x + 1) = 0", ""),
        ("!T<sub>1</sub>(3, 4),  T<sub>2</sub>(−1, 0)", ""),
        ("k<sub>1</sub> = 1,  y′ = 2x − 1  ⇒  k<sub>2</sub> = y′(3) = 5", "V prvem kvadrantu je presečišče T₁; kot med krivuljama je kot med tangentama."),
        ("tan φ = |" + U("k<sub>2</sub> − k<sub>1</sub>", "1 + k<sub>1</sub>k<sub>2</sub>") + "| = " + U("4", "6") + " = " + U("2", "3"), ""),
        ("!φ ≈ 33,69°", ""),
    ],
)


def _p1n10(X, Y):
    pts = [(-1 + 2 * i / 60, 1 - (-1 + 2 * i / 60) ** 2) for i in range(61)] + [(1 - 2 * i / 60, (1 - 2 * i / 60) ** 2 - 1) for i in range(61)]
    pot = "M " + " L ".join(f"{X(x):.1f} {Y(y):.1f}" for x, y in pts) + " Z"
    return (f'<path d="{pot}" fill="currentColor" fill-opacity="0.2" stroke="none"/>'
            + krivulja_omejena(X, Y, lambda x: 1 - x * x, -2.4, 2.4, -3, 3, MODRA) + krivulja_omejena(X, Y, lambda x: x * x - 1, -2.4, 2.4, -3, 3, RDECA))


p1n10 = naloga(
    "10", "integralski_racun", 8,
    r"Narišite grafa kvadratnih funkcij \(f(x) = -x^2 + 1\) in \(g(x) = x^2 - 1\) v dani koordinatni sistem. Izračunajte ploščino lika, ki ga omejujeta grafa obeh funkcij.",
    r"\(S = \dfrac{8}{3}\)",
    [
        ("@slika", mreza((-3, 3), (-3, 3), _p1n10, sirina=220)),
        (None, "Modra je f, rdeča g. Grafa se sekata v točkah (−1, 0) in (1, 0)."),
        ("S = " + INT("1", "−1") + "((−x<sup>2</sup> + 1) − (x<sup>2</sup> − 1)) dx = " + INT("1", "−1") + "(2 − 2x<sup>2</sup>) dx", ""),
        ("= [2x − " + U("2x<sup>3</sup>", "3") + "]<sub>−1</sub><sup>1</sup> = " + U("4", "3") + " − (−" + U("4", "3") + ")", ""),
        ("!S = " + U("8", "3"), ""),
    ],
)

p1n11 = naloga(
    "11", "zaporedja_vrste", 8,
    r"Izračunajte prve tri člene zaporedja s splošnim členom \(a_n = \dfrac{n + 1}{2n}\). Kateri člen v tem zaporedju je enak \(0{,}50125\)? Dokažite, da je zaporedje padajoče.",
    r"\(a_1 = 1\), \(a_2 = \frac{3}{4}\), \(a_3 = \frac{2}{3}\); \(a_{400} = 0{,}50125\)",
    [
        ("!a<sub>1</sub> = 1,  a<sub>2</sub> = " + U("3", "4") + ",  a<sub>3</sub> = " + U("4", "6") + " = " + U("2", "3"), ""),
        (U("n + 1", "2n") + " = 0,50125  ⇒  n + 1 = 1,0025n  ⇒  0,0025n = 1", ""),
        ("!n = 400:  a<sub>400</sub> = 0,50125", ""),
        ("a<sub>n</sub> − a<sub>n+1</sub> = " + U("n + 1", "2n") + " − " + U("n + 2", "2(n + 1)") + " = " + U("(n + 1)<sup>2</sup> − n(n + 2)", "2n(n + 1)") + " = " + U("1", "2n(n + 1)"), ""),
        ("!a<sub>n</sub> − a<sub>n+1</sub> > 0  za vse n ∈ ℕ,  zato je zaporedje padajoče.", ""),
    ],
)

p1n12 = naloga(
    "12", "verjetnostni_racun", 5,
    r"Učitelj bo med 12 dijakov (med njimi so tudi Drago, Jaka in Milan, drugi imajo drugačna imena) naključno razdelil teste dveh vrst: 6 dijakov bo pisalo test A, 6 dijakov test B. Kolikšna je verjetnost, da bodo vsi trije (Drago, Jaka in Milan) pisali test A? Kolikšna je verjetnost, da bo vsaj eden od omenjene trojice pisal test B?",
    r"\(P(\text{vsi trije A}) = \frac{1}{11}\), \(P(\text{vsaj eden B}) = \frac{10}{11}\)",
    [
        ("n = " + "(<sup>12</sup><sub>6</sub>)" + " = 924", "Število vseh izbir šestih dijakov za test A."),
        ("m = " + "(<sup>9</sup><sub>3</sub>)" + " = 84", "Trojica je v skupini A, med preostalimi devetimi izberemo še tri."),
        ("!P(A) = " + U("84", "924") + " = " + U("1", "11"), "Enako: " + "6/12 · 5/11 · 4/10 = 1/11."),
        ("!P(B) = 1 − P(A) = " + U("10", "11"), "Vsaj eden piše B je nasprotni dogodek dogodka, da vsi trije pišejo A."),
    ],
)

POLA1 = [p1n1, p1n2, p1n3, p1n4, p1n5, p1n6, p1n7, p1n8, p1n9, p1n10, p1n11, p1n12]


# =================================================================== IZPITNA POLA 2 (višja raven, tri obvezne naloge)
_s = 30
_trapez = poligon([(20, 140), (20 + 7 * _s, 140), (20 + 5 * _s, 140 - 2 * math.sqrt(3) * _s), (20 + 2 * _s, 140 - 2 * math.sqrt(3) * _s)],
                  [(6, 154, "A"), (20 + 7 * _s + 4, 154, "B"), (20 + 5 * _s + 4, 26, "C"), (20 + 2 * _s - 14, 26, "D"),
                   (20 + 3.5 * _s - 4, 154, "a"), (20 + 3.5 * _s - 4, 28, "c"), (20 + 2 * _s + 4, 90, "v"), (24, 90, "b")],
                  sirina=250, visina=165,
                  crtkano=[(20, 140, 20 + 5 * _s, 140 - 2 * math.sqrt(3) * _s), (20 + 7 * _s, 140, 20 + 2 * _s, 140 - 2 * math.sqrt(3) * _s),
                           (20 + 2 * _s, 140, 20 + 2 * _s, 140 - 2 * math.sqrt(3) * _s)])

_v = 2 * math.sqrt(3) * 24
_telo = poligon([(20, 120 - _v), (188, 120 - _v), (140, 120), (188, 120 + _v), (20, 120 + _v), (68, 120)],
                [(96, 114, "c"), (100, 120 - _v - 4, "a"), (40, 100, "b"), (6, 124, "o")], sirina=210, visina=240, polnilo=True,
                crtkano=[(4, 120, 204, 120)])

vr2n1 = naloga(
    "1", "geometrijski_liki_telesa", 14,
    r"V enakokrakem trapezu \(ABCD\) merita osnovnici \(|AB| = a = 7\), \(|CD| = c = 3\), diagonali pa \(e = f = \sqrt{37}\)."
    r"<br>a) Izračunajte višino \(v\) in krak \(b\) v trapezu \(ABCD\) (napišite točna rezultata). (5 točk)"
    r"<br>b) Izračunajte kot med diagonalama trapeza \(ABCD\) (rezultat zaokrožite na stotinko stopinje). (3 točke)"
    r"<br>c) Trapez \(ABCD\) zavrtimo okoli krajše osnovnice \(c\). Izračunajte površino in prostornino tako nastalega rotacijskega telesa (zapišite točna rezultata). (6 točk)",
    r"a) \(v = 2\sqrt{3}\), \(b = 4\) &nbsp; b) \(\omega \approx 69{,}43^\circ\) (oziroma \(110{,}57^\circ\)) &nbsp; c) \(P = 44\sqrt{3}\,\pi\), \(V = 68\pi\)",
    [
        "## a)",
        ("@slika", _trapez),
        ("h = " + U("a − c", "2") + " = 2", "h je pravokotna projekcija kraka na osnovnico."),
        ("v<sup>2</sup> = e<sup>2</sup> − (c + h)<sup>2</sup> = 37 − 25 = 12", "Diagonala AC, višina iz C in odsek c + h na AB tvorijo pravokotni trikotnik."),
        ("!v = 2" + K("3"), ""),
        ("!b = " + K("h<sup>2</sup> + v<sup>2</sup>") + " = " + K("4 + 12") + " = 4", ""),
        "## b)",
        ("tan φ = " + U("v", "c + h") + " = " + U("2" + K("3"), "5"), "φ je kot med diagonalo in osnovnico AB; zaradi simetrije je kot med diagonalama ω = 2φ."),
        ("φ ≈ 34,72°", ""),
        ("!ω = 2φ ≈ 69,43°  (sokot 110,57°)", ""),
        "## c)",
        ("@slika", _telo),
        (None, "Daljša osnovnica opiše plašč valja s polmerom v in višino a. Na obeh koncih je valj vdolben s stožcema s polmerom v, višino h in plaščnico b."),
        ("P = 2πva + 2 · πvb = 2π · 2" + K("3") + " · 7 + 2π · 2" + K("3") + " · 4", "Osnovni ploskvi valja nista del površine, nadomestita ju plašča stožcev."),
        ("!P = 44" + K("3") + " π", ""),
        ("V = πv<sup>2</sup>a − 2 · " + U("πv<sup>2</sup>h", "3") + " = 84π − 16π", ""),
        ("!V = 68π", ""),
    ],
)


def _vr2(X, Y):
    x0 = math.log2(3) - 3
    return (crta(X, Y, -6, -3, 2, -3, RDECA, True) + krivulja_omejena(X, Y, lambda x: 2 ** (x + 3) - 3, -6, 2, -4, 7, MODRA)
            + tocka(X, Y, 0, 5, "5", 5, 4) + tocka(X, Y, x0, 0, "log₂3 − 3", -64, -6))


vr2n2 = naloga(
    "2", "funkcije", 13,
    r"Dana je funkcija \(f(x) = 2^x\)."
    r"<br>a) Rešite enačbo \(f(2x) + 8 = \dfrac{9}{4} f(x + 2)\). (4 točke)"
    r"<br>b) Naj bo \(g(x) = f(x + 3) - 3\). Izračunajte presečišči grafa funkcije \(g\) s koordinatnima osema. Narišite graf funkcije \(g\). (4 točke)"
    r"<br>c) Naj bo \(f^{-1}\) inverzna funkcija k funkciji \(f\). Rešite enačbo \(2f^{-1}(-x) - f^{-1}(x + 4) = 1\). (5 točk)",
    r"a) \(x_1 = 0\), \(x_2 = 3\) &nbsp; b) \((\log_2 3 - 3, 0)\), \((0, 5)\) &nbsp; c) \(x = -2\)",
    [
        "## a)",
        ("2<sup>2x</sup> + 8 = " + U("9", "4") + " · 2<sup>x+2</sup> = 9 · 2<sup>x</sup>", ""),
        ("(2<sup>x</sup>)<sup>2</sup> − 9 · 2<sup>x</sup> + 8 = 0  ⇒  (2<sup>x</sup> − 1)(2<sup>x</sup> − 8) = 0", "Uvedemo novo neznanko t = 2ˣ."),
        ("!x<sub>1</sub> = 0,  x<sub>2</sub> = 3", ""),
        "## b)",
        ("g(x) = 2<sup>x+3</sup> − 3", ""),
        ("!g(0) = 8 − 3 = 5:  T<sub>y</sub>(0, 5)", ""),
        ("2<sup>x+3</sup> = 3  ⇒  x + 3 = log<sub>2</sub> 3", ""),
        ("!T<sub>x</sub>(log<sub>2</sub> 3 − 3, 0) ≈ (−1,42, 0)", ""),
        ("@slika", mreza((-6, 3), (-4, 7), _vr2, sirina=240)),
        (None, "Vodoravna asimptota grafa je premica y = −3."),
        "## c)",
        ("f<sup>−1</sup>(x) = log<sub>2</sub> x", ""),
        ("2 log<sub>2</sub>(−x) − log<sub>2</sub>(x + 4) = 1  ⇒  " + U("x<sup>2</sup>", "x + 4") + " = 2", "Definirano mora biti −x > 0 in x + 4 > 0, torej −4 < x < 0."),
        ("x<sup>2</sup> − 2x − 8 = 0  ⇒  x = 4  ali  x = −2", ""),
        ("!x = −2", "Rešitev 4 izločimo, ker log₂(−4) ne obstaja."),
    ],
)


def _vr3(X, Y):
    return (krivulja_omejena(X, Y, lambda x: -x ** 3 + 3 * x * x - 4, -1.5, 3.5, -6, 2, MODRA)
            + krivulja_omejena(X, Y, lambda x: -(x - 2) ** 2, -1.5, 4.5, -6, 2, RDECA)
            + tocka(X, Y, 0, -4, "A", 6, 4) + tocka(X, Y, 2, 0, "B", 4, -6))


vr2n3 = naloga(
    "3", ["funkcije", "diferencialni_racun", "integralski_racun", "stoznice"], 13,
    r"V koordinatnem sistemu sta dani točki \(A(0, -4)\) in \(B(2, 0)\)."
    r"<br>a) Določite koeficienta \(a\) in \(b\) tako, da bo graf polinoma \(p(x) = -x^3 + ax^2 + b\) potekal skozi točki \(A\) in \(B\). Nato izračunajte stacionarni točki tega polinoma. (5 točk)"
    r"<br>b) Zapišite kvadratno funkcijo, ki poteka skozi točko \(A\) in se v točki \(B\) dotika osi \(x\). Izračunajte ploščino lika, ki ga omejujejo graf kvadratne funkcije in obe koordinatni osi. (5 točk)"
    r"<br>c) Zapišite enačbo krožnice, ki poteka skozi točko \(A\) in se v točki \(B\) dotika osi \(x\). (3 točke)",
    r"a) \(a = 3\), \(b = -4\); stacionarni točki \((0, -4)\) in \((2, 0)\) &nbsp; b) \(y = -(x - 2)^2\), \(S = \frac{8}{3}\) &nbsp; c) \((x - 2)^2 + \left(y + \frac{5}{2}\right)^2 = \frac{25}{4}\)",
    [
        "## a)",
        ("p(0) = b = −4,  p(2) = −8 + 4a − 4 = 0", ""),
        ("!a = 3,  b = −4", ""),
        ("p′(x) = −3x<sup>2</sup> + 6x = −3x(x − 2) = 0", ""),
        ("!stacionarni točki A(0, −4) in B(2, 0)", "Obe dani točki sta torej stacionarni."),
        "## b)",
        ("y = k(x − 2)<sup>2</sup>,  −4 = 4k  ⇒  k = −1", "Dotikališče z osjo x je teme parabole."),
        ("!y = −(x − 2)<sup>2</sup> = −x<sup>2</sup> + 4x − 4", ""),
        ("@slika", mreza((-2, 5), (-6, 2), _vr3, sirina=220)),
        ("S = −" + INT("2", "0") + "(−x<sup>2</sup> + 4x − 4) dx = −[−" + U("x<sup>3</sup>", "3") + " + 2x<sup>2</sup> − 4x]<sub>0</sub><sup>2</sup>", "Lik leži pod osjo x, zato integralu spremenimo predznak."),
        ("!S = " + U("8", "3"), ""),
        "## c)",
        ("S(2, q),  r = |q|", "Središče leži na pravokotnici na os x skozi B."),
        ("(0 − 2)<sup>2</sup> + (−4 − q)<sup>2</sup> = q<sup>2</sup>  ⇒  20 + 8q = 0  ⇒  q = −" + U("5", "2"), ""),
        ("!(x − 2)<sup>2</sup> + (y + " + U("5", "2") + ")<sup>2</sup> = " + U("25", "4"), ""),
    ],
)

POLE = [
    ("osnovna", 1, POLA1),
    ("visja", 1, POLA1),
    ("visja", 2, [vr2n1, vr2n2, vr2n3]),
]
