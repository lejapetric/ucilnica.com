# Jesenski rok 2020, prave pole RIC: M202-401-1-1 (osnovna), M202-402-1-1 in M202-402-1-2 (višja)
# Stara oblika mature: obe ravni imata enako izpitno polo 1 (12 nalog, 80 točk), višja raven še polo 2 (4 naloge, 40 točk).
# Več nalog je RIC kasneje ponovil na predmaturitetnem preizkusu 2021, slika k nalogi 8 je zato skupna.
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M202-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, MEJA, BINOM, naloga, tabela, mreza, krivulja, tocka, svg, MODRA, RDECA
from slike import krivulja_omejena, crta, trig_graf
from r2021_predmaturitetni import _p1b3 as _grafa_fg

LETO, ROK = 2020, "jesenski"
RIC = {
    "osnovna1": "https://www.ric.si/mma/m202-401-1-1-pdf/2021042913072175/?m=1619694441",
    "visja1": "https://www.ric.si/mma/m202-402-1-1-pdf/2021042913072222/?m=1619694442",
    "visja2": "https://www.ric.si/mma/m202-402-1-2-pdf/2021042913072214/?m=1619694442",
    "ocenjevanje": "https://www.ric.si/mma/m202-401-1-3-pdf/2021042913072272/?m=1619694442",
}
FUN = "/views/matematika/snov/funkcije/"
S3 = K("3")

# =================================================================== IZPITNA POLA 1 (obe ravni)
p1n1 = naloga(
    "1", "stevilske_mnozice", 7,
    r"Rešite naloge, zapisane v levem stolpcu preglednice. Rešitve zapišite v desni stolpec. Glejte rešeni primer."
    + tabela(["Naloga", "Rešitev"], [[r"Zapišite zalogo vrednosti funkcije s predpisom \(f(x) = 3^x\).", r"\(Z_f = (0, \infty)\)"],
                                     [r"Število \(a = \sqrt[3]{\sqrt{5}}\) zapišite v obliki \(a = \sqrt[n]{5}\).", r"\(a = \)"],
                                     [r"V množici \(\mathbb{C}\) rešite enačbo \(x^2 + 9 = 0\).", r"\(x_1 = \), \(x_2 = \)"],
                                     [r"Izračunajte skalarni produkt vektorjev \(\vec{a} = (-1, 3, 2)\) in \(\vec{b} = (2, 1, 5)\).", r"\(\vec{a} \cdot \vec{b} = \)"],
                                     [r"Rešite enačbo \(\cos x = -1\).", ""],
                                     [r"Določite limito zaporedja s splošnim členom \(a_n = \dfrac{3n - 1}{2n + 5}\).", r"\(\lim\limits_{n\to\infty} a_n = \)"]]),
    r"\(a = \sqrt[6]{5}\); \(x_{1,2} = \pm 3\mathrm{i}\); \(\vec{a} \cdot \vec{b} = 11\); \(x = \pi + 2k\pi,\ k \in \mathbb{Z}\); \(\lim a_n = \dfrac{3}{2}\)",
    [
        ("!a = 5<sup>1/6</sup> = " + K("5", 6), "Korena se množita: tretji koren drugega korena je šesti koren."),
        ("!x<sup>2</sup> = −9  ⇒  x<sub>1</sub> = 3i,  x<sub>2</sub> = −3i", ""),
        ("!a⃗ · b⃗ = −2 + 3 + 10 = 11", ""),
        ("!x = π + 2kπ,  k ∈ ℤ", ""),
        ("!lim a<sub>n</sub> = " + U("3", "2"), "Količnik vodilnih koeficientov."),
    ],
)

p1n2 = naloga(
    "2", "funkcije", 7,
    r"Naj bo \(n\) realno število in \(f\colon \mathbb{R} \to \mathbb{R}\) funkcija s predpisom \(f(x) = -2x + n\)."
    r"<br>2.1. Če je \(n = -5\), izračunajte \(f(-7)\) in ničlo funkcije \(f\). (3)"
    r"<br>2.2. Izračunajte \(n\), če je \(f(3) = 5\). (2)"
    r"<br>2.3. Izračunajte \(n\), če je \(f^{-1}(2) = 4\), pri čemer je \(f^{-1}\) inverzna funkcija funkcije \(f\). (2)",
    r"2.1. \(f(-7) = 9\), ničla \(x = -\dfrac{5}{2}\) &nbsp; 2.2. \(n = 11\) &nbsp; 2.3. \(n = 10\)",
    [
        "## 2.1",
        ("!f(−7) = 14 − 5 = 9", ""),
        ("!−2x − 5 = 0  ⇒  x = −" + U("5", "2"), ""),
        "## 2.2",
        ("!−6 + n = 5  ⇒  n = 11", ""),
        "## 2.3",
        ("f<sup>−1</sup>(2) = 4  ⇔  f(4) = 2", "Inverzna funkcija zamenja vlogi x in y."),
        ("!−8 + n = 2  ⇒  n = 10", ""),
    ],
    snov=FUN + "linearna_razlaga.html",
)

p1n3 = naloga(
    "3", "algebrski_izrazi_enacbe_neenacbe", 5,
    r"Poraba avtomobila je 6 litrov goriva na 100 kilometrov, kombi pa z litrom goriva prevozi 12 kilometrov. Koliko več goriva od avtomobila je porabil kombi, če sta obe vozili prevozili po 350 kilometrov? Rezultat zaokrožite na tisočine litra.",
    r"Približno 8,167 litra več.",
    [
        ("avto: 3,5 · 6 = 21 ℓ", ""),
        ("kombi: " + U("350", "12") + " ≈ 29,167 ℓ", ""),
        ("!29,167 − 21 ≈ 8,167 ℓ", ""),
    ],
)

p1n4 = naloga(
    "4", "zaporedja_vrste", 6,
    r"V aritmetičnem zaporedju je drugi člen enak 39, peti pa 30."
    r"<br>4.1. Izračunajte diferenco, prvi člen in 37. člen danega zaporedja. (4)<br>4.2. Izračunajte vsoto prvih 50 členov danega zaporedja. (2)",
    r"4.1. \(d = -3\), \(a_1 = 42\), \(a_{37} = -66\) &nbsp; 4.2. \(s_{50} = -1575\)",
    [
        "## 4.1",
        ("3d = 30 − 39 = −9", "a₅ = a₂ + 3d."),
        ("!d = −3,  a<sub>1</sub> = 42,  a<sub>37</sub> = 42 − 108 = −66", ""),
        "## 4.2",
        ("!s<sub>50</sub> = 25(84 + 49 · (−3)) = −1575", "s<sub>n</sub> = n/2 (2a<sub>1</sub> + (n − 1)d)."),
    ],
)

p1n5 = naloga(
    "5", "verjetnostni_racun", 8,
    r"V posodi je 18 kroglic. Polovica je belih, tretjina je modrih, preostale so rdeče."
    r"<br>5.1. Naključno izberemo eno kroglico. Kolikšna je verjetnost dogodka \(A\), da je izbrana rdeča kroglica? (2)"
    r"<br>5.2. Naključno hkrati izberemo dve kroglici. Kolikšna je verjetnost dogodka \(B\), da sta obe kroglici beli? (3)"
    r"<br>5.3. Naključno hkrati izberemo tri kroglice. Kolikšna je verjetnost dogodka \(C\), da so izbrane kroglice treh različnih barv? (3)",
    r"5.1. \(\dfrac{1}{6}\) &nbsp; 5.2. \(\dfrac{4}{17}\) &nbsp; 5.3. \(\dfrac{27}{136}\)",
    [
        ("9 belih, 6 modrih, 3 rdeče", ""),
        ("!P(A) = " + U("3", "18") + " = " + U("1", "6"), ""),
        ("!P(B) = " + U(BINOM("9", "2"), BINOM("18", "2")) + " = " + U("36", "153") + " = " + U("4", "17"), ""),
        ("!P(C) = " + U("9 · 6 · 3", BINOM("18", "3")) + " = " + U("162", "816") + " = " + U("27", "136"), "Iz vsake barve ena kroglica."),
    ],
)

p1n6 = naloga(
    "6", "geometrijski_liki_telesa", 5,
    r"V trikotniku \(ABC\) je dolžina stranice \(AB\) enaka \(c = |AB| = 2\) cm, dolžina stranice \(AC\) je enaka \(b = |AC| = \sqrt{2}\) cm in velikost kota \(\angle ABC\) je enaka \(\beta = 30°\). "
    r"Izračunajte dolžino stranice \(BC\). Zapišite obe rešitvi. Rezultat zaokrožite na stotinko centimetra.",
    r"\(a_1 = \sqrt{3} + 1 \approx 2{,}73\) cm, \(a_2 = \sqrt{3} - 1 \approx 0{,}73\) cm",
    [
        ("b<sup>2</sup> = a<sup>2</sup> + c<sup>2</sup> − 2ac cos β", "Kosinusni izrek."),
        ("a<sup>2</sup> − 2" + S3 + " a + 2 = 0", ""),
        ("!a = " + S3 + " ± 1:  2,73 cm ali 0,73 cm", "Kot pri C je lahko 45° ali 135°."),
    ],
)

p1n7 = naloga(
    "7", "stoznice", 7,
    r"Dana je krožnica z enačbo \(x^2 + y^2 - 24x + 6y + 128 = 0\)."
    r"<br>7.1. Izračunajte središče \(S\) in polmer \(r\) dane krožnice. (4)<br>7.2. Koliko je dolga najdaljša tetiva dane krožnice? (1)"
    r"<br>7.3. Na krožnici narišemo točki \(A\) in \(B\), ki sta ena od druge oddaljeni za 5 enot. Koliko stopinj meri ostri kot \(\angle ASB\)? (2)",
    r"7.1. \(S(12, -3)\), \(r = 5\) &nbsp; 7.2. 10 &nbsp; 7.3. 60°",
    [
        ("(x − 12)<sup>2</sup> + (y + 3)<sup>2</sup> = 144 + 9 − 128 = 25", "Dopolnimo do popolnih kvadratov."),
        ("!S(12, −3),  r = 5", ""),
        ("!2r = 10", "Najdaljša tetiva je premer."),
        ("!∠ASB = 60°", "Trikotnik ASB ima vse stranice dolge 5 (enakostraničen)."),
    ],
)

p1n8 = naloga(
    "8", "funkcije", 8,
    r"V ravnini, opremljeni s koordinatnim sistemom, sta narisana grafa funkcij \(f\) in \(g\) s predpisoma \(f(x) = x + 1\) in \(g(x) = \dfrac{28}{6x - 7}\) ter njuni presečišči \(A\) in \(B\)."
    + mreza((-5, 5), (-5, 6), _grafa_fg, sirina=280)
    + r"8.1. Izračunajte koordinate točk \(A\) in \(B\). Koordinate zapišite v obliki okrajšanih ulomkov. (4)"
    r"<br>8.2. Koliko je presečišče \(A\) oddaljeno od vodoravne asimptote grafa funkcije \(g\)? (2)"
    r"<br>8.3. Koliko je presečišče \(B\) oddaljeno od navpične asimptote grafa funkcije \(g\)? (2)",
    r"8.1. \(A\left(-\dfrac{7}{3}, -\dfrac{4}{3}\right)\), \(B\left(\dfrac{5}{2}, \dfrac{7}{2}\right)\) &nbsp; 8.2. \(\dfrac{4}{3}\) &nbsp; 8.3. \(\dfrac{4}{3}\)",
    [
        "## 8.1",
        ("(x + 1)(6x − 7) = 28  ⇒  6x<sup>2</sup> − x − 35 = 0", ""),
        ("x = " + U("1 ± 29", "12"), ""),
        ("!A(−" + U("7", "3") + ", −" + U("4", "3") + "),  B(" + U("5", "2") + ", " + U("7", "2") + ")", ""),
        "## 8.2",
        ("!vodoravna asimptota y = 0,  d = " + U("4", "3"), ""),
        "## 8.3",
        ("!navpična asimptota x = " + U("7", "6") + ",  d = " + U("5", "2") + " − " + U("7", "6") + " = " + U("4", "3"), ""),
    ],
    snov=FUN + "racionalna_razlaga.html",
)


def _p1n9(X, Y):
    return (crta(X, Y, -4, -2, 3, -2, RDECA, crtkano=True) + krivulja_omejena(X, Y, lambda x: 4 ** x - 2, -4, 2, -3, 5)
            + tocka(X, Y, 0.5, 0, "½", 6, -6) + tocka(X, Y, 0, -1, "−1", 5, 12)
            + f'<text x="{X(-3.9):.1f}" y="{Y(-2.4):.1f}" font-size="11" fill="{RDECA}">y = −2</text>')


p1n9 = naloga(
    "9", "funkcije", 8,
    r"Dana je funkcija \(f\colon \mathbb{R} \to \mathbb{R}\) s predpisom \(f(x) = 4^x - 2\)."
    r"<br>9.1. Izračunajte ničlo in začetno vrednost funkcije \(f\), zapišite enačbo vodoravne asimptote grafa funkcije \(f\) in graf narišite. (4)"
    r"<br>9.2. Izračunajte, pod kolikšnim kotom graf funkcije \(f\) seka abscisno os. Kot zaokrožite na minuto. (4)",
    r"9.1. ničla \(\dfrac{1}{2}\), \(f(0) = -1\), asimptota \(y = -2\) &nbsp; 9.2. \(\alpha \approx 70°10'\)",
    [
        "## 9.1",
        ("!x = " + U("1", "2") + ",  f(0) = −1,  y = −2", "4<sup>x</sup> = 2."),
        ("@slika", mreza((-4, 3), (-3, 5), _p1n9, sirina=240)),
        "## 9.2",
        ("f′(" + U("1", "2") + ") = 4<sup>1/2</sup> ln 4 = 2 ln 4", ""),
        ("!α = arctan(2 ln 4) ≈ 70°10′", ""),
    ],
    snov=FUN + "eksponentna_razlaga.html",
)

p1n10 = naloga(
    "10", "stevilske_mnozice", 7,
    r"Za vsako naravno število \(n\) je \(z_n = \mathrm{i}^n\) kompleksno število, pri čemer je i imaginarna enota."
    r"<br>10.1. Izračunajte \(z_1\), \(z_2\), \(z_3\) in \(z_4\). (2)<br>10.2. Izračunajte \(z_{2019} + \overline{z_{2020}}\). (4)"
    r"<br>10.3. Poiščite vsa naravna števila \(n\), za katera je \(z_n\) realno število. (1)",
    r"10.1. \(\mathrm{i}, -1, -\mathrm{i}, 1\) &nbsp; 10.2. \(1 - \mathrm{i}\) &nbsp; 10.3. \(n\) je sodo število.",
    [
        "## 10.1",
        ("!z<sub>1</sub> = i,  z<sub>2</sub> = −1,  z<sub>3</sub> = −i,  z<sub>4</sub> = 1", "Potence i se ponavljajo s periodo 4."),
        "## 10.2",
        ("z<sub>2019</sub> = i<sup>4·504+3</sup> = −i,  z<sub>2020</sub> = 1,  z̄<sub>2020</sub> = 1", ""),
        ("!z<sub>2019</sub> + z̄<sub>2020</sub> = 1 − i", ""),
        "## 10.3",
        ("!n sod", "i<sup>n</sup> je ±1 natanko pri sodih n."),
    ],
)

p1n11 = naloga(
    "11", "integralski_racun", 6,
    r"Za funkcijo \(f\colon \mathbb{R} \to \mathbb{R}\) velja, da je \(f(1) = 1\) in \(f'(x) = 2x - 1\) za vsak \(x \in \mathbb{R}\). Zapišite predpis funkcije \(f\).",
    r"\(f(x) = x^2 - x + 1\)",
    [
        ("f(x) = " + INT("", "") + " (2x − 1) dx = x<sup>2</sup> − x + C", ""),
        ("!f(1) = C = 1,  f(x) = x<sup>2</sup> − x + 1", ""),
    ],
)


def _zogi():
    s = 4  # piksli na cm
    A, B = (75, 150), (75 + 10 * math.sqrt(3) * s, 150)
    d = [f'<line x1="10" y1="150" x2="240" y2="150" stroke="currentColor" stroke-width="1.5"/>',
         f'<circle cx="{A[0]}" cy="{150 - 15 * s}" r="{15 * s}" fill="none" stroke="currentColor" stroke-width="1.5"/>',
         f'<circle cx="{B[0]:.1f}" cy="{150 - 5 * s}" r="{5 * s}" fill="none" stroke="currentColor" stroke-width="1.5"/>',
         f'<line x1="{A[0]}" y1="{150 - 15 * s}" x2="{B[0]:.1f}" y2="{150 - 5 * s}" stroke="{RDECA}" stroke-dasharray="4 3"/>',
         f'<line x1="{A[0]}" y1="{150 - 5 * s}" x2="{B[0]:.1f}" y2="{150 - 5 * s}" stroke="{RDECA}" stroke-dasharray="4 3"/>',
         f'<line x1="{A[0]}" y1="{150 - 15 * s}" x2="{A[0]}" y2="150" stroke="{RDECA}" stroke-dasharray="4 3"/>',
         f'<circle cx="{A[0]}" cy="150" r="2.5" fill="currentColor"/><circle cx="{B[0]:.1f}" cy="150" r="2.5" fill="currentColor"/>',
         f'<text x="{A[0] - 4}" y="166" font-size="12" font-style="italic" fill="currentColor">A</text>',
         f'<text x="{B[0] - 4:.1f}" y="166" font-size="12" font-style="italic" fill="currentColor">B</text>',
         f'<text x="{A[0] + 30}" y="{150 - 11 * s}" font-size="11" fill="{RDECA}">20</text>',
         f'<text x="{A[0] - 18}" y="{150 - 9 * s}" font-size="11" fill="{RDECA}">10</text>']
    return svg(250, 172, "".join(d), "Dve žogi na mizi")


p1n12 = naloga(
    "12", "geometrijski_liki_telesa", 6,
    r"Na mizi stojita majhna in velika žoga tako, da se dotikata. Obe imata obliko krogle. Velika žoga ima polmer 15 cm in se mize dotika v točki \(A\). Majhna žoga ima polmer 5 cm in se mize dotika v točki \(B\). Nalogo rešite brez uporabe računala."
    r"<br>12.1. Izračunajte prostornino velike žoge. (2)<br>12.2. Kolikšna je razdalja med točkama \(A\) in \(B\)? (4)",
    r"12.1. \(V = 4500\pi\ \mathrm{cm}^3\) &nbsp; 12.2. \(|AB| = 10\sqrt{3}\) cm",
    [
        "## 12.1",
        ("!V = " + U("4", "3") + "π · 15<sup>3</sup> = 4500π cm<sup>3</sup>", ""),
        "## 12.2",
        ("@slika", _zogi()),
        ("|S<sub>1</sub>S<sub>2</sub>| = 15 + 5 = 20", "Krogli se dotikata, razdalja središč je vsota polmerov."),
        ("višinska razlika središč: 15 − 5 = 10", ""),
        ("!|AB| = " + K("20<sup>2</sup> − 10<sup>2</sup>") + " = " + K("300") + " = 10" + S3 + " cm", "Pitagorov izrek; |AB| je vodoravna razdalja med središčema."),
    ],
)

POLA1 = [p1n1, p1n2, p1n3, p1n4, p1n5, p1n6, p1n7, p1n8, p1n9, p1n10, p1n11, p1n12]

# =================================================================== IZPITNA POLA 2 (višja raven)


def _graf_sin(X, Y):
    return (tocka(X, Y, -2 / 3, 0, "", 0, 0) + tocka(X, Y, 4 / 3, 0, "", 0, 0)
            + tocka(X, Y, 1 / 3, 2, "(π/6, 2)", 4, -4) + tocka(X, Y, 7 / 3, -2, "(7π/6, −2)", 4, 14))


vr2n1 = naloga(
    "1", "funkcije", 14,
    r"Naloga 1 je obvezna. Nalogo rešite brez uporabe računala. Dana je funkcija \(f\colon \mathbb{R} \to \mathbb{R}\) s predpisom \(f(x) = \sin x + \sqrt{3}\cos x\)."
    r"<br>1.1. Izračunajte vse ničle, stacionarne točke ter minimalno in maksimalno vrednost funkcije \(f\). (7 točk)"
    r"<br>1.2. Dokažite, da je \(f(x) = 2 \cdot \sin\left(x + \dfrac{\pi}{3}\right)\) za vsak \(x \in \mathbb{R}\). (2 točki)"
    r"<br>1.3. Narišite graf funkcije \(f\). (2 točki)"
    r"<br>1.4. Izračunajte realno število \(a \in \left(0, \dfrac{2\pi}{3}\right)\), tako da bo ploščina območja med grafom funkcije \(f\), abscisno osjo ter premicama \(x = 0\) in \(x = a\) enaka \(\sqrt{2} + 1\). (3 točke)",
    r"1.1. ničle \(-\dfrac{\pi}{3} + k\pi\), stacionarne točke \(\dfrac{\pi}{6} + k\pi\), \(k \in \mathbb{Z}\); maksimum 2, minimum \(-2\) &nbsp; 1.4. \(a = \dfrac{5\pi}{12}\)",
    [
        "## 1.1",
        ("tan x = −" + S3 + "  ⇒  x = −" + U("π", "3") + " + kπ", "Ničle."),
        ("f′(x) = cos x − " + S3 + " sin x = 0  ⇒  tan x = " + U("1", S3), ""),
        ("!stacionarne točke x = " + U("π", "6") + " + kπ;  f<sub>max</sub> = 2,  f<sub>min</sub> = −2", "f(π/6) = 1/2 + 3/2 = 2."),
        "## 1.2",
        ("!2 sin(x + " + U("π", "3") + ") = 2(" + U("1", "2") + " sin x + " + U(S3, "2") + " cos x) = sin x + " + S3 + " cos x", "Adicijski izrek."),
        "## 1.3",
        ("@slika", trig_graf([(lambda x: 2 * math.sin(x + math.pi / 3), MODRA)], (-3, 5), (-2.5, 2.5), sirina=440, visina=170, risbe=_graf_sin)),
        (None, "Graf funkcije sin x raztegnemo za faktor 2 v smeri osi y in premaknemo za π/3 v levo."),
        "## 1.4",
        (INT("a", "0") + " 2 sin(x + " + U("π", "3") + ") dx = 1 − 2 cos(a + " + U("π", "3") + ") = " + K("2") + " + 1", ""),
        ("cos(a + " + U("π", "3") + ") = −" + U(K("2"), "2") + "  ⇒  a + " + U("π", "3") + " = " + U("3π", "4"), ""),
        ("!a = " + U("5π", "12"), ""),
    ],
    snov=FUN + "kotne_razlaga.html",
)

vr2n2 = naloga(
    "2", "algebrski_izrazi_enacbe_neenacbe", 13,
    r"Naloga 2 je obvezna. Rešite naslednje neenačbe:"
    r"<br>2.1. \((x - 1)^3 - (x - 2)^2 - (x - 3) < (x + 1)^3\) (4 točke)"
    r"<br>2.2. \(\dfrac{x}{x - 6} < \dfrac{7}{x + 3} + \dfrac{38}{x^2 - 3x - 18}\) (4 točke)"
    r"<br>2.3. \(2\sin\left(x + \dfrac{\pi}{4}\right) + 1 > 0\) (5 točk)",
    r"2.1. \(x \in \mathbb{R}\) &nbsp; 2.2. \(x \in (-3, 2) \cup (2, 6)\) &nbsp; 2.3. \(x \in \left(-\dfrac{5\pi}{12} + 2k\pi, \dfrac{11\pi}{12} + 2k\pi\right),\ k \in \mathbb{Z}\)",
    [
        "## 2.1",
        ("x<sup>3</sup> − 4x<sup>2</sup> + 6x − 2 < x<sup>3</sup> + 3x<sup>2</sup> + 3x + 1", "Kubiramo in kvadriramo."),
        ("7x<sup>2</sup> − 3x + 3 > 0", ""),
        ("D = 9 − 84 < 0", "Parabola z negativno diskriminanto in pozitivnim vodilnim koeficientom je vedno nad osjo."),
        ("!x ∈ ℝ", ""),
        "## 2.2",
        ("x<sup>2</sup> − 3x − 18 = (x − 6)(x + 3)", ""),
        (U("x(x + 3) − 7(x − 6) − 38", "(x − 6)(x + 3)") + " = " + U("(x − 2)<sup>2</sup>", "(x − 6)(x + 3)") + " < 0", "Vse člene prenesemo na levo in seštejemo."),
        ("!x ∈ (−3, 2) ∪ (2, 6)", "Števec je nenegativen (0 pri x = 2), imenovalec negativen med poloma −3 in 6."),
        "## 2.3",
        ("sin(x + " + U("π", "4") + ") > −" + U("1", "2"), ""),
        ("−" + U("π", "6") + " + 2kπ < x + " + U("π", "4") + " < " + U("7π", "6") + " + 2kπ", "Na enotski krožnici: sinus je večji od −1/2 med −π/6 in 7π/6."),
        ("!x ∈ (−" + U("5π", "12") + " + 2kπ, " + U("11π", "12") + " + 2kπ),  k ∈ ℤ", ""),
    ],
)

vr2n3 = naloga(
    "3", "stevilske_mnozice", 13,
    r"Naloga 3 je izbirna (izberete nalogo 3 ali 4). Rešite naslednje naloge iz teorije števil."
    r"<br>3.1. Z Evklidovim algoritmom poiščite največji skupni delitelj števil \(a = 27839\) in \(b = 58685\). (2 točki)"
    r"<br>3.2. Naj bo \(n\) poljubno naravno število. Koliko deliteljev ima število \(c = 24^{n+2} \cdot 6^{n-1}\) v množici naravnih števil? (3 točke)"
    r"<br>3.3. Koliko števil iz množice \(M = \{n \in \mathbb{N};\ n \le 2700\}\) je tujih številu 2700? (5 točk)"
    r"<br>3.4. S popolno (matematično) indukcijo dokažite, da je vsota \(\displaystyle\sum_{k=1}^{n} \dfrac{1}{2k(k + 1)}\) enaka \(\dfrac{n}{2n + 2}\) za vsako naravno število \(n\). (3 točke)",
    r"3.1. 97 &nbsp; 3.2. \((4n + 6)(2n + 2)\) &nbsp; 3.3. 720",
    [
        "## 3.1",
        ("58685 = 2 · 27839 + 3007,  27839 = 9 · 3007 + 776", ""),
        ("3007 = 3 · 776 + 679,  776 = 679 + 97,  679 = 7 · 97", ""),
        ("!D(a, b) = 97", "Zadnji neničelni ostanek."),
        "## 3.2",
        ("c = 2<sup>4n+5</sup> · 3<sup>2n+1</sup>", "24 = 2³ · 3, 6 = 2 · 3."),
        ("!(4n + 6)(2n + 2) deliteljev", ""),
        "## 3.3",
        ("2700 = 2<sup>2</sup> · 3<sup>3</sup> · 5<sup>2</sup>", "Tuja so števila, ki niso deljiva z 2, 3 ali 5."),
        ("m(A ∪ B ∪ C) = 1350 + 900 + 540 − 450 − 270 − 180 + 90 = 1980", "Načelo vključitev in izključitev za večkratnike 2, 3 in 5."),
        ("!2700 − 1980 = 720", ""),
        "## 3.4",
        ("n = 1: " + U("1", "4") + " = " + U("1", "2 · 1 + 2"), "Baza indukcije."),
        (U("n", "2n + 2") + " + " + U("1", "2(n + 1)(n + 2)") + " = " + U("n(n + 2) + 1", "2(n + 1)(n + 2)") + " = " + U("(n + 1)<sup>2</sup>", "2(n + 1)(n + 2)"), "Indukcijski korak: prištejemo (n + 1)-vi člen."),
        ("!= " + U("n + 1", "2(n + 1) + 2"), "Trditev velja tudi za n + 1."),
    ],
)

vr2n4 = naloga(
    "4", "verjetnostni_racun", 13,
    r"Naloga 4 je izbirna (izberete nalogo 3 ali 4). Dana je množica premic \(M = \{p;\ p\) ima enačbo \(y = kx + n,\ k \in \mathbb{Z},\ n \in \mathbb{Z},\ |k| \le 3,\ |n| \le 3\}\)."
    r"<br>4.1. Iz množice \(M\) naključno izberemo eno premico. Izračunajte verjetnosti dogodkov: \(A\) – izbrana premica seka abscisno os v natanko eni točki \(T(-1, 0)\); "
    r"\(B\) – naklonski kot izbrane premice je \(\arctan 2\); \(C\) – izbrana premica in koordinatni osi omejujejo trikotnik s ploščino \(S = 2\). (6 točk)"
    r"<br>4.2. Iz množice \(M\) naključno hkrati izberemo štiri premice. Izračunajte verjetnost dogodka \(D\) – izbrane premice omejujejo lik, ki je paralelogram. (3 točke)"
    r"<br>4.3. Iz množice \(M\) naključno izberemo eno premico. Ta poskus ponovimo dvanajstkrat. Izračunajte verjetnost dogodka \(E\) – natanko osemkrat smo izbrali premico, ki je vzporedna simetrali sodih kvadrantov. (4 točke)",
    r"4.1. \(\dfrac{6}{49}\), \(\dfrac{1}{7}\), \(\dfrac{4}{49}\) &nbsp; 4.2. \(\dfrac{9261}{211876} \approx 0{,}04371\) &nbsp; 4.3. \(\approx 0{,}00004635\)",
    [
        ("|M| = 49", "7 možnosti za k in 7 za n."),
        "## 4.1",
        ("!P(A) = " + U("6", "49"), "n = k ≠ 0."),
        ("!P(B) = " + U("7", "49") + " = " + U("1", "7"), "k = 2."),
        ("!P(C) = " + U("4", "49"), "n² = 4|k| da le |k| = 1, |n| = 2."),
        "## 4.2",
        ("m = " + BINOM("7", "2") + " · " + BINOM("7", "2") + " · " + BINOM("7", "2") + " = 21 · 21 · 21 = 9261", "Izberemo dva različna smerna koeficienta in pri vsakem dve vzporedni premici."),
        ("!P(D) = " + U("9261", BINOM("49", "4")) + " = " + U("9261", "211876") + " ≈ 0,04371", ""),
        "## 4.3",
        ("p = " + U("1", "7"), "Vzporedne y = −x imajo k = −1."),
        ("!P(E) = " + BINOM("12", "8") + " (" + U("1", "7") + ")<sup>8</sup> (" + U("6", "7") + ")<sup>4</sup> ≈ 0,00004635", "Bernoullijeva formula."),
    ],
)

POLE = [
    ("osnovna", 1, POLA1),
    ("visja", 1, POLA1),
    ("visja", 2, [vr2n1, vr2n2, vr2n3, vr2n4]),
]
