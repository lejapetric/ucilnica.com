# Jesenski rok 2007, prave pole RIC: M072-401-1-1 (osnovna), M072-402-1-1 in M072-402-1-2 (višja)
# Stara oblika mature: obe ravni imata enako izpitno polo 1 (12 nalog, 80 točk), višja raven še polo 2 (3 obvezne naloge, 40 točk).
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M072-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, naloga, mreza, krivulja, parametricna, tocka, MODRA, RDECA
from slike import crta, krivulja_omejena

LETO, ROK = 2007, "jesenski"
RIC = {
    "osnovna1": "https://www.ric.si/mma/m072-401-1-1/2008100910005843/?m=1223539258",
    "visja1": "https://www.ric.si/mma/m072-402-1-1/2008100910024573/?m=1223539365",
    "visja2": "https://www.ric.si/mma/m072-402-1-2/2008100910033155/?m=1223539467",
    "ocenjevanje": "https://www.ric.si/mma/m072-401-1-3/2008100910014749/?m=1223539307",
}
NAVODILO = {("visja", 2): "90 minut, 3 strukturirane naloge, 40 točk. Vse naloge so obvezne. Računalo je dovoljeno."}
FUN = "/views/matematika/snov/funkcije/"


# =================================================================== IZPITNA POLA 1 (obe ravni)
def _p1n1(X, Y):
    pts = " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in [(1, -1), (3, -1), (3, 2), (1, 2)])
    return (f'<polygon points="{pts}" fill="currentColor" fill-opacity="0.2" stroke="none"/>'
            + crta(X, Y, 1, -2, 1, 3, MODRA) + crta(X, Y, 3, -2, 3, 3, MODRA) + crta(X, Y, -1, -1, 5, -1, RDECA) + crta(X, Y, -1, 2, 5, 2, RDECA))


p1n1 = naloga(
    "1", ["mnozice", "funkcije"], 7,
    r"V koordinatni sistem narišite množico točk \(T(x, y)\), ki ustreza pogojema \(1 \le x \le 3\) in \(-1 \le y \le 2\). Osenčite nastali lik in izračunajte njegovo ploščino.",
    r"pravokotnik \(2 \times 3\), \(S = 6\)",
    [
        (None, "Pogoj 1 ≤ x ≤ 3 je pas med navpičnima premicama x = 1 in x = 3 (modri), pogoj −1 ≤ y ≤ 2 pas med vodoravnima premicama y = −1 in y = 2 (rdeči). Iskana množica je presek obeh pasov."),
        ("@slika", mreza((-1, 5), (-2, 3), _p1n1, sirina=230)),
        ("!S = 2 · 3 = 6", "Pravokotnik je širok 2 in visok 3."),
    ],
)

p1n2 = naloga(
    "2", "geometrijski_liki_telesa", 6,
    r"V enakokrakem trikotniku \(ABC\) so dolžine stranic \(c = |AB| = 4\ \mathrm{cm}\), \(a = |BC| = |AC| = 6\ \mathrm{cm}\). Izračunajte ploščino trikotnika in kot \(\beta = \angle ABC\). Zapišite natančno vrednost ploščine, kot \(\beta\) pa zaokrožite na stotinko stopinje.",
    r"\(S = 8\sqrt{2}\ \mathrm{cm^2}\), \(\beta \approx 70{,}53^\circ\)",
    [
        ("v<sub>c</sub> = " + K("6<sup>2</sup> − 2<sup>2</sup>") + " = " + K("32") + " = 4" + K("2") + " cm", "Višina na osnovnico jo razpolovi."),
        ("!S = " + U("c · v<sub>c</sub>", "2") + " = 8" + K("2") + " cm<sup>2</sup>", ""),
        ("cos β = " + U("c/2", "a") + " = " + U("2", "6") + " = " + U("1", "3"), ""),
        ("!β ≈ 70,53°", ""),
    ],
)

p1n3 = naloga(
    "3", "diferencialni_racun", 8,
    r"Izračunajte odvode funkcij: \(f(x) = \sqrt[3]{x}\), \(g(x) = x^2 \sin x\), \(h(x) = \dfrac{1 + x}{1 - x}\). Odvod funkcije \(h(x)\) poenostavite.",
    r"\(f'(x) = \frac{1}{3}x^{-2/3}\), \(g'(x) = 2x\sin x + x^2\cos x\), \(h'(x) = \frac{2}{(1 - x)^2}\)",
    [
        ("f(x) = x<sup>1/3</sup>", ""),
        ("!f′(x) = " + U("1", "3") + "x<sup>−2/3</sup> = " + U("1", "3" + K("x<sup>2</sup>", "3")), ""),
        ("!g′(x) = 2x sin x + x<sup>2</sup> cos x", "Odvod produkta."),
        ("h′(x) = " + U("(1 − x) − (1 + x)(−1)", "(1 − x)<sup>2</sup>"), "Odvod kvocienta."),
        ("!h′(x) = " + U("2", "(1 − x)<sup>2</sup>"), ""),
    ],
)


def _p1n4(X, Y):
    return crta(X, Y, 0, 0, 2, -3, MODRA) + tocka(X, Y, 2, -3, "z = 2 − 3i", 6, 4)


p1n4 = naloga(
    "4", "stevilske_mnozice", 7,
    r"V kompleksni ravnini narišite sliko kompleksnega števila \(z = 2 - 3\mathrm{i}\). Koliko je absolutna vrednost tega kompleksnega števila? Izračunajte \(z^2\) in \(\dfrac{1}{z}\).",
    r"\(|z| = \sqrt{13}\), \(z^2 = -5 - 12\mathrm{i}\), \(\frac{1}{z} = \frac{2}{13} + \frac{3}{13}\mathrm{i}\)",
    [
        ("@slika", mreza((-1, 5), (-4, 1), _p1n4, sirina=220)),
        ("!|z| = " + K("4 + 9") + " = " + K("13"), ""),
        ("!z<sup>2</sup> = 4 − 12i + 9i<sup>2</sup> = −5 − 12i", ""),
        (U("1", "z") + " = " + U("2 + 3i", "(2 − 3i)(2 + 3i)"), "Razširimo s konjugirano vrednostjo."),
        ("!" + U("1", "z") + " = " + U("2 + 3i", "13") + " = " + U("2", "13") + " + " + U("3", "13") + "i", ""),
    ],
)

p1n5 = naloga(
    "5", "funkcije", 6,
    r"Graf kvadratne funkcije \(f(x) = ax^2 + bx + c\) poteka skozi točke \(A(-1, 0)\), \(B(0, 1)\) in \(C(1, 5)\). Izračunajte števila \(a\), \(b\) in \(c\) ter zapišite predpis funkcije \(f\).",
    r"\(f(x) = \frac{3}{2}x^2 + \frac{5}{2}x + 1\)",
    [
        ("a − b + c = 0,  c = 1,  a + b + c = 5", "Vstavimo koordinate vseh treh točk."),
        ("a − b = −1,  a + b = 4", ""),
        ("!a = " + U("3", "2") + ",  b = " + U("5", "2") + ",  c = 1", ""),
        ("!f(x) = " + U("3", "2") + "x<sup>2</sup> + " + U("5", "2") + "x + 1", ""),
    ],
)


def _p1n6(X, Y):
    return (crta(X, Y, -2.5, -5, 2.5, 5, RDECA, True) + crta(X, Y, -2.5, 5, 2.5, -5, RDECA, True)
            + parametricna(X, Y, lambda t: math.cosh(t), lambda t: 2 * math.sinh(t), -1.65, 1.65)
            + parametricna(X, Y, lambda t: -math.cosh(t), lambda t: 2 * math.sinh(t), -1.65, 1.65)
            + krivulja_omejena(X, Y, lambda x: x + 1, -4, 4, -5, 5, "currentColor")
            + tocka(X, Y, 5 / 3, 8 / 3, "P₁", 6, 0) + tocka(X, Y, -1, 0, "P₂", -18, -6))


p1n6 = naloga(
    "6", "stoznice", 8,
    r"V dani koordinatni sistem narišite hiperbolo \(4x^2 - y^2 = 4\) (narišite tudi asimptoti). Izračunajte in zapišite presečišči hiperbole in premice \(y = x + 1\).",
    r"\(P_1\left(\frac{5}{3}, \frac{8}{3}\right)\), \(P_2(-1, 0)\)",
    [
        (U("x<sup>2</sup>", "1") + " − " + U("y<sup>2</sup>", "4") + " = 1:  a = 1,  b = 2", "Temeni (±1, 0), asimptoti y = ±2x."),
        ("@slika", mreza((-4, 4), (-5, 5), _p1n6, sirina=240)),
        ("4x<sup>2</sup> − (x + 1)<sup>2</sup> = 4  ⇒  3x<sup>2</sup> − 2x − 5 = 0", ""),
        ("x<sub>1</sub> = " + U("5", "3") + ",  x<sub>2</sub> = −1", ""),
        ("!P<sub>1</sub>(" + U("5", "3") + ", " + U("8", "3") + "),  P<sub>2</sub>(−1, 0)", ""),
    ],
)

p1n7 = naloga(
    "7", "funkcije", 5,
    r"Rešite enačbo \(\log_x(x + 30) = 2\).",
    r"\(x = 6\)",
    [
        ("x<sup>2</sup> = x + 30", "Definicija logaritma."),
        ("x<sup>2</sup> − x − 30 = (x − 6)(x + 5) = 0", ""),
        ("!x = 6", "Osnova logaritma mora biti pozitivna in različna od 1, zato x = −5 odpade."),
    ],
)

p1n8 = naloga(
    "8", "zaporedja_vrste", 8,
    r"V aritmetičnem zaporedju \(a_1, a_2, 2, a_4, 8, \ldots\) izračunajte \(a_1\), \(a_2\), \(a_4\), \(a_{671}\) in vsoto prvih 671 členov.",
    r"\(a_1 = -4\), \(a_2 = -1\), \(a_4 = 5\), \(a_{671} = 2006\), \(s_{671} = 671671\)",
    [
        ("a<sub>5</sub> − a<sub>3</sub> = 2d = 6  ⇒  d = 3", ""),
        ("!a<sub>1</sub> = −4,  a<sub>2</sub> = −1,  a<sub>4</sub> = 5", ""),
        ("!a<sub>671</sub> = −4 + 670 · 3 = 2006", ""),
        ("!s<sub>671</sub> = " + U("671", "2") + "(−4 + 2006) = 671 · 1001 = 671671", ""),
    ],
)

p1n9 = naloga(
    "9", "funkcije", 5,
    r"Pokažite, da je za vsak \(x\) vrednost izraza \(\sin 2x + 2\sin^2\left(x - \frac{\pi}{4}\right)\) enaka 1.",
    r"Vrednost izraza je 1.",
    [
        ("sin(x − " + U("π", "4") + ") = " + U(K("2"), "2") + "(sin x − cos x)", "Adicijski izrek, sin π/4 = cos π/4 = √2/2."),
        ("2 sin<sup>2</sup>(x − " + U("π", "4") + ") = (sin x − cos x)<sup>2</sup> = 1 − 2 sin x cos x", "sin² x + cos² x = 1."),
        ("!sin 2x + 1 − 2 sin x cos x = 1", "sin 2x = 2 sin x cos x."),
    ],
)

p1n10 = naloga(
    "10", "verjetnostni_racun", 6,
    r"V posodi so 4 modre in 6 rumenih kroglic. Iz posode na slepo izvlečemo 2 kroglici. Izračunajte verjetnost, da sta tako dobljeni kroglici iste barve.",
    r"\(P = \frac{7}{15}\)",
    [
        ("n = (<sup>10</sup><sub>2</sub>) = 45", ""),
        ("m = (<sup>4</sup><sub>2</sub>) + (<sup>6</sup><sub>2</sub>) = 6 + 15 = 21", "Dve modri ali dve rumeni."),
        ("!P = " + U("21", "45") + " = " + U("7", "15"), ""),
    ],
)

p1n11 = naloga(
    "11", "vektorji_ravnina_prostor", 8,
    r"Dan je vektor \(\vec{a} = (-2, 1)\). Izračunajte točno dolžino vektorja \(\vec{a}\). Zapišite komponenti vektorja \(\vec{b}\), če je \(|\vec{b}| = 2\sqrt{5}\) in \(\vec{a} \cdot \vec{b} = -10\).",
    r"\(|\vec{a}| = \sqrt{5}\), \(\vec{b} = (4, -2)\)",
    [
        ("!|<b>a</b>| = " + K("4 + 1") + " = " + K("5"), ""),
        ("−10 = " + K("5") + " · 2" + K("5") + " · cos φ = 10 cos φ  ⇒  cos φ = −1", ""),
        ("φ = 180°:  <b>b</b> = −2<b>a</b>", "Vektor b je nasprotno usmerjen in dvakrat daljši."),
        ("!<b>b</b> = (4, −2)", ""),
    ],
)

p1n12 = naloga(
    "12", "stevilske_mnozice", 6,
    r"Število \(a = 1{,}\overline{24}\) zapišite v obliki okrajšanega ulomka. Za dano število \(a\) izračunajte vrednost izraza \((1 - a^{-1})^{-1}\). Rezultat zapišite v obliki okrajšanega ulomka. Nalogo rešite brez uporabe žepnega računala.",
    r"\(a = \frac{41}{33}\), \((1 - a^{-1})^{-1} = \frac{41}{8}\)",
    [
        ("100a − a = 124,2424… − 1,2424… = 123", "Perioda ima dve števki, zato množimo s 100."),
        ("!a = " + U("123", "99") + " = " + U("41", "33"), ""),
        ("1 − a<sup>−1</sup> = 1 − " + U("33", "41") + " = " + U("8", "41"), ""),
        ("!(1 − a<sup>−1</sup>)<sup>−1</sup> = " + U("41", "8"), ""),
    ],
)

POLA1 = [p1n1, p1n2, p1n3, p1n4, p1n5, p1n6, p1n7, p1n8, p1n9, p1n10, p1n11, p1n12]


# =================================================================== IZPITNA POLA 2 (višja raven, tri obvezne naloge)
def _vr1(X, Y):
    r2 = math.sqrt(2)
    return (krivulja_omejena(X, Y, lambda x: x / 4 - x * x / 8, -1, 3, -1.6, 1.6, MODRA)
            + krivulja_omejena(X, Y, lambda x: (x ** 4 - 4 * x * x) / 4, -2.6, 2.6, -1.6, 1.6, RDECA)
            + tocka(X, Y, 1, 1 / 8, "T", -4, -8) + tocka(X, Y, r2, -1, "", 0, 0) + tocka(X, Y, -r2, -1, "", 0, 0) + tocka(X, Y, 2, 0, "P", 4, -6))


vr2n1 = naloga(
    "1", ["funkcije", "diferencialni_racun", "integralski_racun"], 16,
    r"Dani sta funkciji \(f(x) = \dfrac{a}{16}x - \dfrac{a}{32}x^2\) in \(g(x) = \dfrac{x^4}{a} - \dfrac{4x^2}{a}\), \(a \in \mathbb{R}^+\)."
    r"<br>a) Naj bo \(a = 4\). Izračunajte ekstreme in ničle funkcij \(f\) in \(g\) ter narišite njuna grafa v isti koordinatni sistem. (7 točk)"
    r"<br>b) Dokažite, da se grafa funkcij \(f\) in \(g\) v točki \(P(2, 0)\) sekata pod pravim kotom za vsak \(a \in \mathbb{R}^+\). (3 točke)"
    r"<br>c) Dokažite, da je ploščina lika, ki ga oklepata grafa funkcij na intervalu \((0, 2)\), enaka \(\dfrac{a}{24} + \dfrac{64}{15a}\). (3 točke)"
    r"<br>d) Pri katerem \(a\) je ploščina lika med grafoma funkcij \(f\) in \(g\) minimalna? (3 točke)",
    r"a) \(f\): ničli 0 in 2, maksimum \(T\left(1, \frac{1}{8}\right)\); \(g\): ničle 0, \(\pm 2\), maksimum \((0, 0)\), minimuma \((\pm\sqrt{2}, -1)\) &nbsp; d) \(a = 16\sqrt{\frac{2}{5}} = \frac{16\sqrt{10}}{5} \approx 10{,}12\)",
    [
        "## a)",
        ("f(x) = " + U("x", "4") + " − " + U("x<sup>2</sup>", "8") + " = " + U("x(2 − x)", "8"), ""),
        ("!f: ničli 0 in 2,  maksimum T(1, " + U("1", "8") + ")", "Teme parabole leži na sredini med ničlama."),
        ("g(x) = " + U("x<sup>4</sup> − 4x<sup>2</sup>", "4") + " = " + U("x<sup>2</sup>(x<sup>2</sup> − 4)", "4"), ""),
        ("g′(x) = x<sup>3</sup> − 2x = x(x<sup>2</sup> − 2)", ""),
        ("!g: ničle 0 (dvojna), ±2;  maksimum T<sub>1</sub>(0, 0),  minimuma T<sub>2,3</sub>(±" + K("2") + ", −1)", ""),
        ("@slika", mreza((-3, 3), (-1.6, 1.6), _vr1, sirina=300, visina=200, korak=0.5)),
        (None, "Modra je f, rdeča g."),
        "## b)",
        ("f′(x) = " + U("a", "16") + " − " + U("a", "16") + "x  ⇒  f′(2) = −" + U("a", "16"), ""),
        ("g′(x) = " + U("4x<sup>3</sup> − 8x", "a") + "  ⇒  g′(2) = " + U("16", "a"), "Obe funkciji imata v x = 2 ničlo, zato se grafa res sekata v P."),
        ("!f′(2) · g′(2) = −1", "Smerna koeficienta tangent sta si nasprotna in obratna, zato sta tangenti pravokotni."),
        "## c)",
        ("S = " + INT("2", "0") + "(f(x) − g(x)) dx", "Na (0, 2) je f ≥ 0 ≥ g."),
        ("= [" + U("a", "32") + "x<sup>2</sup> − " + U("a", "96") + "x<sup>3</sup> − " + U("x<sup>5</sup>", "5a") + " + " + U("4x<sup>3</sup>", "3a") + "]<sub>0</sub><sup>2</sup> = " + U("a", "8") + " − " + U("a", "12") + " − " + U("32", "5a") + " + " + U("32", "3a"), ""),
        ("!S = " + U("a", "24") + " + " + U("64", "15a"), ""),
        "## d)",
        ("S′(a) = " + U("1", "24") + " − " + U("64", "15a<sup>2</sup>") + " = 0  ⇒  a<sup>2</sup> = " + U("512", "5"), ""),
        ("!a = 16" + K(U("2", "5")) + " = " + U("16" + K("10"), "5") + " ≈ 10,12", "S′ spremeni predznak z − na +, zato je to minimum."),
    ],
)

vr2n2 = naloga(
    "2", "zaporedja_vrste", 13,
    r"Naj bo \(a_1, 1, a_3, \frac{1}{4}, \ldots\) geometrijsko zaporedje s samimi pozitivnimi členi."
    r"<br>a) Izračunajte člena \(a_1\) in \(a_3\) ter zapišite splošni člen tega zaporedja. (3 točke)"
    r"<br>b) Izračunajte, med katerima zaporednima členoma zaporedja je število \(10^{-9}\). Napišite odgovor. (4 točke)"
    r"<br>c) Dokažite, da je vsota \(\sum_{k=1}^{50} a_{2k} = a_2 + a_4 + a_6 + \ldots + a_{100}\) enaka \(\frac{4}{3}\left(1 - 2^{-100}\right)\). (3 točke)"
    r"<br>d) Izračunajte vsoto vrste \(\sum_{k=1}^{\infty} a_k^3 = a_1^3 + a_2^3 + a_3^3 + \ldots\). (3 točke)",
    r"a) \(a_1 = 2\), \(a_3 = \frac{1}{2}\), \(a_n = \frac{1}{2^{n-2}}\) &nbsp; b) med 31. in 32. členom &nbsp; d) \(\frac{64}{7}\)",
    [
        "## a)",
        ("q<sup>2</sup> = " + U("a<sub>4</sub>", "a<sub>2</sub>") + " = " + U("1", "4") + "  ⇒  q = " + U("1", "2"), "Členi so pozitivni, zato q > 0."),
        ("!a<sub>1</sub> = 2,  a<sub>3</sub> = " + U("1", "2") + ",  a<sub>n</sub> = 2 · (" + U("1", "2") + ")<sup>n−1</sup> = " + U("1", "2<sup>n−2</sup>"), ""),
        "## b)",
        (U("1", "2<sup>n−2</sup>") + " = 10<sup>−9</sup>  ⇒  n = 2 + 9 log<sub>2</sub> 10 ≈ 31,9", ""),
        ("!Število 10<sup>−9</sup> leži med 31. in 32. členom zaporedja.", "a₃₁ = 2⁻²⁹ ≈ 1,9 · 10⁻⁹, a₃₂ = 2⁻³⁰ ≈ 9,3 · 10⁻¹⁰."),
        "## c)",
        ("a<sub>2</sub> = 1,  q′ = q<sup>2</sup> = " + U("1", "4") + ",  50 členov", "Sodi členi tvorijo geometrijsko zaporedje."),
        ("s = 1 · " + U("1 − (1/4)<sup>50</sup>", "1 − 1/4") + " = " + U("4", "3") + "(1 − 2<sup>−100</sup>)", ""),
        ("!Enakost velja.", "(1/4)⁵⁰ = 2⁻¹⁰⁰."),
        "## d)",
        ("a<sub>1</sub><sup>3</sup> = 8,  q<sup>3</sup> = " + U("1", "8"), "Kubi členov tvorijo geometrijsko vrsto."),
        ("!s = " + U("8", "1 − 1/8") + " = " + U("64", "7"), ""),
    ],
)

vr2n3 = naloga(
    "3", "verjetnostni_racun", 11,
    r"Košarkarsko moštvo sestavlja 12 igralcev: 5 branilcev, 4 krilni igralci in 3 centri. Enemu izmed branilcev je ime Sašo in enemu izmed centrov Primož. Preostali igralci imajo drugačna imena."
    r"<br>a) Na koliko načinov se lahko vsi igralci postavijo v vrsto, če mora Sašo stati v vrsti prvi in če morajo centri stati skupaj (drugih omejitev ni)? (3 točke)"
    r"<br>b) Na koliko načinov lahko trener sestavi prvo peterko, če morajo biti v njej 2 branilca, 2 krilna igralca in 1 center? (2 točki)"
    r"<br>c) Na treningu bo trener razvrstil igralce naključno v tri skupine s po 4 igralci: prva skupina bo vadila proste mete, druga skupina igro v obrambi, tretja skupina igro v napadu. Izračunajte verjetnost dogodkov:"
    r"<br>\(A\) – Sašo in Primož bosta vadila igro v obrambi,"
    r"<br>\(B\) – Sašo bo vadil proste mete, Primož pa igro v napadu. (6 točk)",
    r"a) 2177280 &nbsp; b) 180 &nbsp; c) \(P(A) = \frac{1}{11}\), \(P(B) = \frac{4}{33}\)",
    [
        "## a)",
        ("9! · 3! = 362880 · 6", "Sašo je fiksen na prvem mestu. Tri centre zlepimo v en blok: razvrščamo 8 ostalih igralcev in blok (9 enot), znotraj bloka pa centre na 3! načinov."),
        ("!2177280", ""),
        "## b)",
        ("!(<sup>5</sup><sub>2</sub>) · (<sup>4</sup><sub>2</sub>) · (<sup>3</sup><sub>1</sub>) = 10 · 6 · 3 = 180", ""),
        "## c)",
        ("P(A) = " + U("4", "12") + " · " + U("3", "11"), "Sašo pride v obrambo z verjetnostjo 4/12, nato je v obrambi še 3 od 11 preostalih mest."),
        ("!P(A) = " + U("1", "11"), ""),
        ("P(B) = " + U("4", "12") + " · " + U("4", "11"), "Sašo med proste mete, nato Primož na eno od 4 mest v napadu med 11 preostalimi."),
        ("!P(B) = " + U("4", "33"), "Enako dobimo s štetjem: 3150/34650 in 4200/34650."),
    ],
)

POLE = [
    ("osnovna", 1, POLA1),
    ("visja", 1, POLA1),
    ("visja", 2, [vr2n1, vr2n2, vr2n3]),
]
