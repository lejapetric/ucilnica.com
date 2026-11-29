# Jesenski rok 2024, prave pole RIC: M242-401-1-1, M242-401-1-2 (osnovna), M242-402-1-1, M242-402-1-2 (višja)
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M242-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, MEJA, SISTEM, naloga, tabela, mreza, krivulja, parametricna, tocka, svg, MODRA, RDECA
from slike import trig_graf, poligon, krivulja_omejena, crta, lok

LETO, ROK = 2024, "jesenski"
FUN = "/views/matematika/snov/funkcije/"
S2 = K("2")
S3 = K("3")

# =================================================================== IZPITNA POLA 1 (brez računala)
p1a1 = naloga(
    "A1", "pravokotni_koordinatni_sistem_ravnina", 2,
    r"V ravnini je dana točka \(T(-1, 2)\) (gl. sliko). Točko \(A\) dobimo tako, da točko \(T\) prezrcalimo čez abscisno os, točko \(B\) pa tako, "
    r"da točko \(T\) prezrcalimo čez ordinatno os. Zapišite točki \(A\) in \(B\) s koordinatami."
    + mreza((-4, 5), (-4, 5), lambda X, Y: tocka(X, Y, -1, 2, "T", -12, -5), sirina=260),
    r"\(A(-1, -2)\), \(B(1, 2)\)",
    [
        ("!A(−1, −2)", "Pri zrcaljenju čez os x ordinata spremeni predznak."),
        ("!B(1, 2)", "Pri zrcaljenju čez os y abscisa spremeni predznak."),
    ],
)

p1a2 = naloga(
    "A2", "stevilske_mnozice", 2,
    r"Katero je največje dvomestno naravno število, ki da pri deljenju s 13 ostanek 5?",
    r"\(96\)",
    [
        ("a = 13k + 5", "Osnovni izrek o deljenju."),
        ("13k + 5 ≤ 99  ⇒  k ≤ 7", "13 · 7 = 91, 13 · 8 = 104."),
        ("!a = 13 · 7 + 5 = 96", ""),
    ],
)

p1a3 = naloga(
    "A3", "algebrski_izrazi_enacbe_neenacbe", 3,
    r"Rešite sistem enačb: \(2x - y = 3\), \(-x + 3y = -19\).",
    r"\(x = -2\), \(y = -7\)",
    [
        ("y = 2x − 3", "Iz prve enačbe izrazimo y."),
        ("−x + 3(2x − 3) = −19  ⇒  5x = −10", "Vstavimo v drugo enačbo."),
        ("!x = −2,  y = −7", ""),
    ],
)

p1a4 = naloga(
    "A4", "funkcije", 3,
    r"Rešite enačbo \(2^{-5x - 1} = 64\).",
    r"\(x = -\dfrac{7}{5}\)",
    [
        ("64 = 2<sup>6</sup>", "Obe strani zapišemo kot potenci z osnovo 2."),
        ("−5x − 1 = 6", "Izenačimo eksponenta."),
        ("!x = −" + U("7", "5"), ""),
    ],
    snov=FUN + "eksponentna_razlaga.html",
)

p1a5 = naloga(
    "A5", "algebrski_izrazi_enacbe_neenacbe", 2,
    r"Dan je algebrski izraz \(A = x - 2x\sqrt{y^3 - 4}\). Izračunajte \(A\), če je \(x = 3\) in \(y = 2\).",
    r"\(A = -9\)",
    [
        ("A = 3 − 2 · 3 · " + K("8 − 4"), "Vstavimo x = 3, y = 2."),
        ("!A = 3 − 6 · 2 = −9", ""),
    ],
)

p1a6 = naloga(
    "A6", "stevilske_mnozice", 3,
    r"V množici kompleksnih števil rešite enačbo \(x^2 - 2x + 2 = 0\).",
    r"\(x_1 = 1 + \mathrm{i}\), \(x_2 = 1 - \mathrm{i}\)",
    [
        ("D = 4 − 8 = −4", "Diskriminanta je negativna, rešitvi sta konjugirani kompleksni števili."),
        ("x = " + U("2 ± " + K("−4"), "2") + " = " + U("2 ± 2i", "2"), "√(−4) = 2i."),
        ("!x<sub>1</sub> = 1 + i,  x<sub>2</sub> = 1 − i", ""),
    ],
)

p1a7 = naloga(
    "A7", "algebrski_izrazi_enacbe_neenacbe", 2,
    r"Teniški dvoboj se je začel ob 15.45 in se končal isti dan ob 19.05. Koliko ur in koliko minut je trajal dvoboj? Zapišite odgovor.",
    r"3 ure in 20 minut",
    [
        ("15.45 → 18.45: 3 ure", ""),
        ("18.45 → 19.05: 20 minut", ""),
        ("!Dvoboj je trajal 3 ure in 20 minut.", ""),
    ],
)


def _p1a8f(x):
    return (3 * x + 5) * (x - 3) / ((x + 2) * (x - 2))


def _p1a8(X, Y):
    return (crta(X, Y, -2, -4, -2, 8, RDECA, True, 1) + crta(X, Y, 2, -4, 2, 8, RDECA, True, 1) + crta(X, Y, -8, 3, 8, 3, RDECA, True, 1)
            + krivulja_omejena(X, Y, _p1a8f, -8, 8, -4, 8)
            + tocka(X, Y, 3, 0, "A", 4, -6) + tocka(X, Y, -5 / 3, 0, "B", -12, -6) + tocka(X, Y, 0, 15 / 4, "C", -12, -4))


p1a8 = naloga(
    "A8", "funkcije", 3,
    r"Točke \(A\), \(B\) in \(C\) ležijo na grafu funkcije \(f(x) = \dfrac{(3x + 5)(x - 3)}{(x + 2)(x - 2)}\). Graf funkcije \(f\) je na spodnji sliki. "
    r"Zapišite manjkajoče koordinate točk \(A(x_1, 0)\), \(B(x_2, 0)\) in \(C(0, y_1)\)." + mreza((-8, 8), (-4, 8), _p1a8, sirina=340),
    r"\(x_1 = 3\), \(x_2 = -\dfrac{5}{3}\), \(y_1 = \dfrac{15}{4}\)",
    [
        ("ničli: 3x + 5 = 0 ali x − 3 = 0", "A in B ležita na osi x, torej sta ničli funkcije (ničli števca)."),
        ("!x<sub>1</sub> = 3,  x<sub>2</sub> = −" + U("5", "3"), "Na sliki je A desno od pola x = 2, B pa med poloma."),
        ("!y<sub>1</sub> = f(0) = " + U("5 · (−3)", "2 · (−2)") + " = " + U("15", "4"), "C je presečišče z osjo y."),
    ],
    snov=FUN + "racionalna_razlaga.html",
)

p1b1 = naloga(
    "B1", "zaporedja_vrste", 7,
    r"V spodnjih treh vrsticah so zapisani členi treh aritmetičnih zaporedij. V prazne okvirčke zapišite manjkajoče člene teh zaporedij. "
    r"Na koncu vsake vrstice zapišite diferenco \(d\) zaporedja te vrstice."
    + tabela(["Zaporedje", "\\(d\\)"], [["2, 5, 8, 11, ☐, …", "☐"], ["−5, ☐, 3, 7, 11, …", "☐"], ["11, ☐, 1, ☐, −9, …", "☐"]]),
    r"2, 5, 8, 11, 14, … \(d = 3\); −5, −1, 3, 7, 11, … \(d = 4\); 11, 6, 1, −4, −9, … \(d = -5\)",
    [
        ("!2, 5, 8, 11, 14, …  d = 3", "Diferenca je razlika sosednjih členov: 5 − 2 = 3."),
        ("!−5, −1, 3, 7, 11, …  d = 4", "7 − 3 = 4."),
        ("2d = 1 − 11 = −10", "Med 11 in 1 sta dva koraka."),
        ("!11, 6, 1, −4, −9, …  d = −5", ""),
    ],
)

p1b2 = naloga(
    "B2", "algebrski_izrazi_enacbe_neenacbe", 7,
    r"Izraza \(x^4 + 2x^3 - 3x^2 - 6x\) in \(x^4 + 5x^2 - 36\) v realnem razstavite na nerazcepne faktorje.",
    r"\(x(x + 2)(x - \sqrt{3})(x + \sqrt{3})\), \((x^2 + 9)(x - 2)(x + 2)\)",
    [
        ("x<sup>4</sup> + 2x<sup>3</sup> − 3x<sup>2</sup> − 6x = x(x<sup>3</sup> + 2x<sup>2</sup> − 3x − 6)", "Izpostavimo x."),
        ("= x(x<sup>2</sup>(x + 2) − 3(x + 2)) = x(x + 2)(x<sup>2</sup> − 3)", "Združevanje členov po dva."),
        ("!= x(x + 2)(x − " + S3 + ")(x + " + S3 + ")", "x² − 3 je v realnem razlika kvadratov."),
        ("x<sup>4</sup> + 5x<sup>2</sup> − 36 = (x<sup>2</sup> + 9)(x<sup>2</sup> − 4)", "Vietovo pravilo za t = x²: produkt −36, vsota 5."),
        ("!= (x<sup>2</sup> + 9)(x − 2)(x + 2)", "x² + 9 v realnem ni razcepen (nima realnih ničel)."),
    ],
)


def _p1b3(X, Y):
    lg = lambda x: math.log2(x) if x > 0 else None
    return (crta(X, Y, 0, -3, 0, 6, RDECA, True, 1)
            + krivulja_omejena(X, Y, lambda x: lg(x) + 1, 0.01, 10, -3, 6)
            + krivulja_omejena(X, Y, lambda x: -lg(x) + 7, 0.5, 10, -3, 6, RDECA)
            + tocka(X, Y, 0.5, 0, "½", -12, 14) + tocka(X, Y, 8, 4, "P(8, 4)", -20, -8))


p1b3 = naloga(
    "B3", "funkcije", 7,
    r"Dani sta funkciji \(f(x) = \log_2 x + 1\) in \(g(x) = -\log_2 x + 7\). Izračunajte presečišče grafa funkcije \(f\) z abscisno osjo in narišite graf "
    r"funkcije \(f\). Izračunajte presečišče grafov funkcij \(f\) in \(g\).",
    r"\(\left(\dfrac{1}{2}, 0\right)\), \(P(8, 4)\)",
    [
        ("log<sub>2</sub> x + 1 = 0  ⇒  log<sub>2</sub> x = −1", ""),
        ("!x = 2<sup>−1</sup> = " + U("1", "2") + ":  (" + U("1", "2") + ", 0)", "Definicija logaritma."),
        ("@slika", mreza((-1, 10), (-3, 6), _p1b3, sirina=330)),
        (None, "Graf f (modro) je graf log₂ x, premaknjen za 1 navzgor; navpična asimptota je os y. Rdeče je graf g."),
        ("log<sub>2</sub> x + 1 = −log<sub>2</sub> x + 7  ⇒  2 log<sub>2</sub> x = 6", "V presečišču sta vrednosti enaki."),
        ("log<sub>2</sub> x = 3  ⇒  x = 8,  f(8) = 4", ""),
        ("!P(8, 4)", ""),
    ],
    snov=FUN + "logaritemska_razlaga.html",
)

p1b4 = naloga(
    "B4", "vektorji_ravnina_prostor", 5,
    r"Naj bosta \(\vec{a}\) in \(\vec{b}\) enotska vektorja v ravnini, ki oklepata kot \(\varphi = \dfrac{\pi}{3}\). Pokažite, da sta vektorja "
    r"\(\vec{a} + 2\vec{b}\) in \(5\vec{a} - 4\vec{b}\) pravokotna.",
    r"\((\vec{a} + 2\vec{b}) \cdot (5\vec{a} - 4\vec{b}) = 0\), zato sta vektorja pravokotna.",
    [
        ("a · a = b · b = 1", "Enotska vektorja: |a| = |b| = 1."),
        ("a · b = 1 · 1 · cos " + U("π", "3") + " = " + U("1", "2"), "Skalarni produkt: |a||b| cos φ."),
        ("(a + 2b) · (5a − 4b) = 5a · a − 4a · b + 10a · b − 8b · b", "Distributivnost skalarnega produkta."),
        ("= 5 + 6 · " + U("1", "2") + " − 8 = 0", ""),
        ("!Skalarni produkt je 0, zato sta vektorja pravokotna.", ""),
    ],
)

p1b5 = naloga(
    "B5", "funkcije", 8,
    r"Dana je funkcija \(f(x) = 2\sin x - 1\). Izračunajte ničle funkcije in narišite njen graf v dani koordinatni sistem.",
    r"\(x_1 = \dfrac{\pi}{6} + 2k\pi\), \(x_2 = \dfrac{5\pi}{6} + 2k\pi\), \(k \in \mathbb{Z}\)",
    [
        ("2 sin x − 1 = 0  ⇒  sin x = " + U("1", "2"), ""),
        ("!x<sub>1</sub> = " + U("π", "6") + " + 2kπ,  x<sub>2</sub> = " + U("5π", "6") + " + 2kπ,  k ∈ ℤ", "Sinus ima vrednost 1/2 v 1. in 2. kvadrantu."),
        ("@slika", trig_graf([(lambda x: 2 * math.sin(x) - 1, MODRA)], (-5, 5), (-3, 2), sirina=460, visina=170)),
        (None, "Graf sinusa raztegnemo v smeri osi y s faktorjem 2 (amplituda 2) in premaknemo za 1 navzdol: zaloga vrednosti [−3, 1]."),
    ],
    snov=FUN + "kotne_razlaga.html",
)


def _obok(X, Y):
    return (f'<rect x="{X(-1.5):.1f}" y="{Y(1.75):.1f}" width="{X(1.5) - X(-1.5):.1f}" height="{Y(0) - Y(1.75):.1f}" fill="currentColor" fill-opacity="0.15" stroke="currentColor"/>'
            + krivulja(X, Y, lambda x: 4 - x * x, -2.1, 2.1) + tocka(X, Y, -2, 0, "−2", -6, 14) + tocka(X, Y, 2, 0, "2", -2, 14) + tocka(X, Y, 0, 4, "4", 5, -4))


p1b6 = naloga(
    "B6", "funkcije", 6,
    r"Obok ima obliko kvadratne parabole. Visok je 4 m, pa tudi njegova širina ob dnu meri 4 m. Koliko največ lahko meri v višino zaboj s "
    r"pravokotnim prerezom in širino 3 m, da ga bomo lahko potisnili pod obokom? Glejte sliko." + mreza((-3, 3), (-1, 5), _obok, sirina=240, oznake=False),
    r"največ \(1{,}75\) m",
    [
        ("f(x) = a(x − 2)(x + 2),  f(0) = −4a = 4  ⇒  a = −1", "Ničli parabole sta ±2, teme je (0, 4)."),
        ("!f(x) = 4 − x<sup>2</sup>", ""),
        ("f(" + U("3", "2") + ") = 4 − " + U("9", "4") + " = " + U("7", "4"), "Zaboj širine 3 m sega od x = −3/2 do x = 3/2; omeji ga višina oboka na robu."),
        ("!Zaboj je lahko visok največ 1,75 m.", ""),
    ],
    snov=FUN + "kvadratna_razlaga.html",
)


# ------------------------------------------------------------------- C) višja raven, pola 1
def _hiperbola(X, Y, z_likom=False):
    d = ""
    if z_likom:
        pts = [(4 / 5, 0), (4, 4)] + [(-1 + 3 * math.cosh(t), 3 * math.sinh(t)) for t in [math.asinh(4 / 3) * (1 - i / 60) for i in range(61)]]
        d += f'<polygon points="{" ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in pts)}" fill="{MODRA}" fill-opacity="0.25" stroke="none"/>'
    d += parametricna(X, Y, lambda t: -1 + 3 * math.cosh(t), lambda t: 3 * math.sinh(t), -1.6, 1.6)
    d += parametricna(X, Y, lambda t: -1 - 3 * math.cosh(t), lambda t: 3 * math.sinh(t), -1.6, 1.6)
    d += crta(X, Y, -8, -7, 6, 7, "currentColor", True, 1) + crta(X, Y, -8, 7, 6, -7, "currentColor", True, 1)
    d += tocka(X, Y, 2, 0, "2", 4, 14) + tocka(X, Y, -4, 0, "−4", -18, 14)
    if z_likom:
        d += crta(X, Y, -2, -3.5, 6.4, 7, RDECA) + tocka(X, Y, 4, 4, "(4, 4)", 6, 4) + tocka(X, Y, 0.8, 0, "", 0, 0)
    return d


vr1c1 = naloga(
    "C1", "stoznice,integralski_racun", 10,
    r"Dani sta hiperbola \(\mathcal{H}: x^2 - y^2 + 2x - 8 = 0\) in premica \(p: 5x - 4y - 4 = 0\)."
    r"<br>1.1. Narišite hiperbolo \(\mathcal{H}\) v dani koordinatni sistem. (2 točki)"
    r"<br>1.2. Dokažite, da je premica \(p\) tangenta hiperbole \(\mathcal{H}\), in zapišite absciso dotikališča. (3 točke)"
    r"<br>1.3. Natančno izračunajte prostornino vrtenine, ki jo dobimo, ko lik, omejen s hiperbolo \(\mathcal{H}\), premico \(p\) in abscisno osjo, "
    r"zavrtimo okrog abscisne osi za 360°. Narišite skico. (5 točk)",
    r"1.1. \(\dfrac{(x + 1)^2}{9} - \dfrac{y^2}{9} = 1\) &nbsp; 1.2. enačba ima eno (dvojno) rešitev, dotikališče pri \(x = 4\) &nbsp; "
    r"1.3. \(V = \dfrac{12\pi}{5}\)",
    [
        "## 1.1",
        ("(x + 1)<sup>2</sup> − y<sup>2</sup> = 9  ⇒  " + U("(x + 1)<sup>2</sup>", "9") + " − " + U("y<sup>2</sup>", "9") + " = 1", "Dopolnimo do popolnega kvadrata."),
        (None, "Središče (−1, 0), a = b = 3, temeni (2, 0) in (−4, 0), asimptoti y = ±(x + 1)."),
        ("@slika", mreza((-8, 6), (-6, 6), _hiperbola, sirina=320)),
        "## 1.2",
        ("y = " + U("5x − 4", "4"), "Iz enačbe premice izrazimo y."),
        ("x<sup>2</sup> − " + U("(5x − 4)<sup>2</sup>", "16") + " + 2x − 8 = 0  ⇒  −9x<sup>2</sup> + 72x − 144 = 0", "Vstavimo v enačbo hiperbole in pomnožimo s 16."),
        ("x<sup>2</sup> − 8x + 16 = (x − 4)<sup>2</sup> = 0", ""),
        ("!Enačba ima natanko eno (dvojno) rešitev x = 4, zato je p tangenta; dotikališče (4, 4).", "Premica, ki ni vzporedna asimptoti, ima s hiperbolo eno skupno točko natanko tedaj, ko se je dotika."),
        "## 1.3",
        ("@slika", mreza((-8, 6), (-6, 6), lambda X, Y: _hiperbola(X, Y, True), sirina=320)),
        ("V = V<sub>stožca</sub> − π" + INT("4", "2") + " y<sup>2</sup> dx", "Lik pod premico od x = 4/5 do 4 je trikotnik (vrtenina je stožec); odštejemo del pod hiperbolo od temena x = 2 do 4."),
        ("V<sub>stožca</sub> = " + U("π · 4<sup>2</sup> · " + U("16", "5"), "3") + " = " + U("256π", "15"), "Premica seka os x pri x = 4/5: r = 4, v = 4 − 4/5 = 16/5."),
        (INT("4", "2") + " (x<sup>2</sup> + 2x − 8) dx = [" + U("x<sup>3</sup>", "3") + " + x<sup>2</sup> − 8x]" + MEJA("4", "2") + " = " + U("44", "3"), "Na hiperboli je y² = (x + 1)² − 9."),
        ("!V = " + U("256π", "15") + " − " + U("44π", "3") + " = " + U("12π", "5"), ""),
    ],
)

vr1c2 = naloga(
    "C2", "funkcije,diferencialni_racun,integralski_racun", 10,
    r"Zapišite predpis kvadratne funkcije \(f\), ki ima naslednje lastnosti: funkcija \(f\) ima dve različni realni ničli \(x_1\) in \(x_2 = -x_1\); "
    r"funkcija \(f\) je konkavna; tangenta na graf funkcije \(f\) v enem izmed presečišč grafa z abscisno osjo je vzporedna simetrali lihih kvadrantov in "
    r"ploščina lika, ki ga omejujeta graf funkcije in abscisna os, je enaka \(\dfrac{3}{2}\).",
    r"\(f(x) = -\dfrac{1}{3}x^2 + \dfrac{3}{4}\)",
    [
        ("f(x) = a(x − x<sub>1</sub>)(x + x<sub>1</sub>) = a(x<sup>2</sup> − x<sub>1</sub><sup>2</sup>),  a < 0,  x<sub>1</sub> > 0", "Ničli sta nasprotni števili; konkavna parabola ima a < 0."),
        ("f′(x) = 2ax", ""),
        ("f′(−x<sub>1</sub>) = −2ax<sub>1</sub> = 1", "Smerni koeficient simetrale lihih kvadrantov je 1; pri a < 0 je naklon pozitiven v levi ničli."),
        ("S = " + INT("x<sub>1</sub>", "−x<sub>1</sub>") + " a(x<sup>2</sup> − x<sub>1</sub><sup>2</sup>) dx = −" + U("4", "3") + "ax<sub>1</sub><sup>3</sup> = " + U("3", "2"), "Graf je med ničlama nad osjo x."),
        ("a = −" + U("1", "2x<sub>1</sub>") + "  ⇒  " + U("2", "3") + "x<sub>1</sub><sup>2</sup> = " + U("3", "2"), "Vstavimo a iz pogoja za tangento."),
        ("x<sub>1</sub> = " + U("3", "2") + ",  a = −" + U("1", "3"), ""),
        ("!f(x) = −" + U("1", "3") + "x<sup>2</sup> + " + U("3", "4"), "a · (−x₁²) = −1/3 · (−9/4) = 3/4."),
    ],
    snov=FUN + "kvadratna_razlaga.html",
)

# =================================================================== IZPITNA POLA 2 (z računalom)
p2a1 = naloga(
    "A1", "zaporedja_vrste", 2,
    r"Dano je zaporedje s splošnim členom \(a_n = \dfrac{6 - 2n}{3n + 1}\). Izračunajte prve štiri člene tega zaporedja.",
    r"\(a_1 = 1\), \(a_2 = \dfrac{2}{7}\), \(a_3 = 0\), \(a_4 = -\dfrac{2}{13}\)",
    [
        ("a<sub>1</sub> = " + U("4", "4") + ",  a<sub>2</sub> = " + U("2", "7") + ",  a<sub>3</sub> = " + U("0", "10") + ",  a<sub>4</sub> = " + U("−2", "13"), "Vstavimo n = 1, 2, 3, 4."),
        ("!1,  " + U("2", "7") + ",  0,  −" + U("2", "13"), ""),
    ],
)


def _koti():
    s = 0.62
    P = lambda x, y: (round((x - 150) * s, 1), round((y - 255) * s, 1))
    d = []
    for (x1, y1), (x2, y2) in [((165, 453), (600, 453)), ((165, 453), (528, 272)), ((180, 293), (558, 595)), ((284, 271), (639, 553)), ((508, 605), (618, 470))]:
        a, b = P(x1, y1), P(x2, y2)
        d.append(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="currentColor" stroke-width="1.5"/>')
    for (cx, cy), r, a1, a2 in [((165, 453), 55, 0, 26.5), ((297.5, 387), 50, 206.5, 321.4), ((378.9, 346.6), 45, 206.5, 321.5), ((513.2, 453), 50, 141.5, 180), ((513.2, 453), 75, 0, 141.5)]:
        c = P(cx, cy)
        d.append(lok(c[0], c[1], r * s, a1, a2))
    for x, y, t in [(197, 447, "α"), (268, 420, "92°"), (366, 372, "γ"), (453, 447, "β"), (488, 436, "130°")]:
        c = P(x, y)
        d.append(f'<text x="{c[0]}" y="{c[1]}" font-size="12" fill="currentColor">{t}</text>')
    # oznaki pravega kota
    u1 = (110 / math.hypot(110, 135), -135 / math.hypot(110, 135))
    def presek(a, b, c, e):
        (x1, y1), (x2, y2), (x3, y3), (x4, y4) = a, b, c, e
        den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
        t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
        return x1 + t * (x2 - x1), y1 + t * (y2 - y1)
    pravokotna = ((508, 605), (618, 470))
    for premica in [((180, 293), (558, 595)), ((284, 271), (639, 553))]:
        px, py = presek(*pravokotna, *premica)
        (ax, ay), (bx, by) = premica
        n = math.hypot(bx - ax, by - ay)
        u2 = ((ax - bx) / n, (ay - by) / n)
        k = 11
        pts = [P(px + k * u1[0], py + k * u1[1]), P(px + k * (u1[0] + u2[0]), py + k * (u1[1] + u2[1])), P(px + k * u2[0], py + k * u2[1])]
        d.append(f'<polyline points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="none" stroke="currentColor"/>')
    return svg(310, 230, "".join(d), "Premice in koti")


p2a2 = naloga(
    "A2", "geometrija_ravnina_prostor", 3,
    r"Zapišite vrednosti kotov \(\alpha\), \(\beta\) in \(\gamma\). (Premici, ki sta pravokotni na isto premico, sta vzporedni.)" + _koti(),
    r"\(\alpha = 38°\), \(\beta = 50°\), \(\gamma = 92°\)",
    [
        ("!β = 180° − 130° = 50°", "Sokota se dopolnjujeta do 180°."),
        ("!α = 180° − 92° − 50° = 38°", "Premici sta pravokotni na isto premico, zato sta vzporedni; β je zato tudi kot pri levi poševni premici (kota s kraki na vzporednih premicah). Vsota kotov v trikotniku je 180°."),
        ("!γ = 92°", "γ in 92° sta kota s kraki na vzporednih premicah (istoležna kota)."),
    ],
)

p2a3 = naloga(
    "A3", "geometrijski_liki_telesa", 2,
    r"Prostornina kocke je enaka \(32{,}768\ \mathrm{cm}^3\). Izračunajte dolžino roba kocke.",
    r"\(a = 3{,}2\) cm",
    [
        ("V = a<sup>3</sup>  ⇒  a = " + K("32,768", 3), ""),
        ("!a = 3,2 cm", ""),
    ],
)

p2a4 = naloga(
    "A4", "statistika", 2,
    r"Pri desetih zaporednih metih igralne kocke je padlo naslednje število pik: 4, 3, 1, 3, 5, 6, 4, 3, 2, 6. Zapišite aritmetično sredino in mediano števila pik.",
    r"aritmetična sredina \(3{,}7\), mediana \(3{,}5\)",
    [
        ("!x̄ = " + U("37", "10") + " = 3,7", "Vsota vseh podatkov, deljena s številom podatkov."),
        ("1, 2, 3, 3, 3, 4, 4, 5, 6, 6", "Podatke uredimo po velikosti."),
        ("!Me = " + U("3 + 4", "2") + " = 3,5", "Pri sodem številu podatkov je mediana povprečje srednjih dveh."),
    ],
)

p2a5 = naloga(
    "A5", "geometrija_ravnina_prostor", 3,
    r"V trikotniku \(ABC\) merita kota \(\angle BAC = 31°\) in \(\angle ABC = 45°\), stranica pa meri \(b = 5\) cm. Izračunajte stranico \(a = |BC|\) tega "
    r"trikotnika. Rezultat zapišite na dve decimalki.",
    r"\(a \approx 3{,}64\) cm",
    [
        (U("a", "sin α") + " = " + U("b", "sin β"), "Sinusni izrek; a leži nasproti α, b nasproti β."),
        ("!a = " + U("5 · sin 31°", "sin 45°") + " ≈ 3,64 cm", ""),
    ],
)

p2a6 = naloga(
    "A6", "verjetnostni_racun", 2,
    r"V škatli imamo 5 belih in 7 modrih kroglic. Naključno izberemo eno kroglico. Izračunajte verjetnost dogodka \(A\), da smo izbrali modro kroglico.",
    r"\(P(A) = \dfrac{7}{12}\)",
    [
        ("!P(A) = " + U("7", "12"), "Ugodni izidi (modre) / vsi izidi (vse kroglice)."),
    ],
)

p2a7 = naloga(
    "A7", "geometrijski_liki_telesa", 3,
    r"Osnovna robova kvadra merita \(a = 5\) in \(b = 12\), višina kvadra pa je enaka \(v = 84\). Izračunajte dolžino diagonale osnovne ploskve in dolžino "
    r"telesne diagonale kvadra.",
    r"\(d_o = 13\), \(D = 85\)",
    [
        ("!d<sub>o</sub> = " + K("5<sup>2</sup> + 12<sup>2</sup>") + " = 13", "Pitagorov izrek v osnovni ploskvi."),
        ("!D = " + K("13<sup>2</sup> + 84<sup>2</sup>") + " = " + K("7225") + " = 85", "Pitagorov izrek v diagonalnem preseku."),
    ],
)

p2a8 = naloga(
    "A8", "funkcije", 3,
    r"Izračunajte konstanto \(a \in \mathbb{R}\) tako, da bo število \(x_1 = -1\) ničla polinoma \(p(x) = 3x^3 + ax^2 + 15x + 10\).",
    r"\(a = 8\)",
    [
        ("p(−1) = −3 + a − 15 + 10 = 0", "Ničla: vrednost polinoma je 0."),
        ("!a = 8", ""),
    ],
    snov=FUN + "polinomska_razlaga.html",
)

p2b1 = naloga(
    "B1", "mnozice", 7,
    r"Dani sta množici \(\mathcal{A} = \{4, 5, 6\}\) in \(\mathcal{B} = \{1, 2, 5, 10\}\) ter univerzalna množica \(\mathbb{N}_{10} = \{1, 2, 3, 4, 5, 6, 7, 8, 9, 10\}\). "
    r"Zapišite množice tako, da naštejete njihove elemente: \(\mathcal{A} \cap \mathcal{B}\), \(\mathcal{B}^C\), \(\mathcal{A} - \mathcal{B}\), \(\mathcal{P}(\mathcal{A})\). "
    r"Množici \(\mathcal{A}\) in \(\mathcal{B}\) lahko zapišemo tudi drugače. Določite naravna števila \(a\), \(b\) in \(c\), da bo veljalo: "
    r"\(\mathcal{A} = \{n \in \mathbb{N};\ a < n \le b\}\) in \(\mathcal{B} = \{n \in \mathbb{N};\ n \mid c\}\).",
    r"\(\mathcal{A} \cap \mathcal{B} = \{5\}\), \(\mathcal{B}^C = \{3, 4, 6, 7, 8, 9\}\), \(\mathcal{A} - \mathcal{B} = \{4, 6\}\), "
    r"\(\mathcal{P}(\mathcal{A}) = \{\emptyset, \{4\}, \{5\}, \{6\}, \{4, 5\}, \{4, 6\}, \{5, 6\}, \{4, 5, 6\}\}\); \(a = 3\), \(b = 6\), \(c = 10\)",
    [
        ("!A ∩ B = {5}", "Skupni elementi."),
        ("!B<sup>C</sup> = {3, 4, 6, 7, 8, 9}", "Elementi univerzalne množice, ki niso v B."),
        ("!A − B = {4, 6}", "Elementi A, ki niso v B."),
        ("!P(A) = {∅, {4}, {5}, {6}, {4, 5}, {4, 6}, {5, 6}, {4, 5, 6}}", "Potenčna množica: vse podmnožice, 2³ = 8 elementov."),
        ("!a = 3,  b = 6", "3 < n ≤ 6 da n = 4, 5, 6."),
        ("!c = 10", "B so vsi delitelji števila 10."),
    ],
)

p2b2 = naloga(
    "B2", "stevilske_mnozice", 5,
    r"Srečko je kupil 10 delnic podjetja RASTKO, d. d. Po tednu dni se je vrednost delnic znižala za 20 %, naslednji teden pa še za 5 %, na vrednost 38 EUR "
    r"za delnico. Po kakšni ceni je Srečko kupil delnice? Koliko je plačal zanje? Za koliko odstotkov so se v dveh tednih pocenile delnice?",
    r"po 50 EUR, skupaj 500 EUR; pocenile so se za 24 %",
    [
        ("x · 0,8 · 0,95 = 38", "Znižanje za 20 % pomeni množenje z 0,8, za 5 % pa z 0,95."),
        ("!x = " + U("38", "0,76") + " = 50 EUR", ""),
        ("!10 · 50 = 500 EUR", ""),
        ("0,8 · 0,95 = 0,76 = 76 %", ""),
        ("!Delnice so se pocenile za 24 %.", "100 % − 76 % = 24 %."),
    ],
)

p2b3 = naloga(
    "B3", "geometrijski_liki_telesa", 7,
    r"V enakokrakem trapezu merita osnovnici 30 cm in 16 cm, kraka pa 25 cm. Izračunajte višino trapeza, ploščino trapeza in velikost kota \(\alpha\) med daljšo "
    r"osnovnico in krakom. Velikost kota zaokrožite na stotinko stopinje. Narišite skico.",
    r"\(v = 24\) cm, \(S = 552\ \mathrm{cm}^2\), \(\alpha \approx 73{,}74°\)",
    [
        ("@slika", poligon([(20, 150), (320, 150), (250, 20), (90, 20)], [(160, 168, "30 cm"), (150, 14, "16 cm"), (18, 85, "25 cm"), (292, 85, "25 cm"), (96, 92, "v"), (40, 144, "α")],
                           sirina=340, visina=175, crtkano=[(90, 20, 90, 150)])),
        (U("a − c", "2") + " = " + U("30 − 16", "2") + " = 7 cm", "Višina odreže na daljši osnovnici pravokotni trikotnik s kateto (a − c)/2."),
        ("!v = " + K("25<sup>2</sup> − 7<sup>2</sup>") + " = 24 cm", "Pitagorov izrek."),
        ("!S = " + U("a + c", "2") + " · v = 23 · 24 = 552 cm<sup>2</sup>", ""),
        ("!cos α = " + U("7", "25") + "  ⇒  α ≈ 73,74°", ""),
    ],
)


def _premica(X, Y):
    return krivulja(X, Y, lambda x: x / 2 + 1, -3, 5)


def _kroznica(X, Y):
    return f'<circle cx="{X(2):.1f}" cy="{Y(2):.1f}" r="{X(2) - X(0):.1f}" fill="none" stroke="{MODRA}" stroke-width="2"/>' + tocka(X, Y, 2, 2)


def _elipsa(X, Y):
    return f'<ellipse cx="{X(0):.1f}" cy="{Y(0):.1f}" rx="{X(2) - X(0):.1f}" ry="{Y(0) - Y(1):.1f}" fill="none" stroke="{MODRA}" stroke-width="2"/>'


p2b4 = naloga(
    "B4", "stoznice,funkcije", 7,
    r"Spodaj so narisane premica, krožnica in elipsa. Zapišite njihove enačbe."
    + mreza((-3, 5), (-2, 4), _premica, sirina=240) + mreza((-2, 6), (-1, 5), _kroznica, sirina=240) + mreza((-3, 5), (-2, 2), _elipsa, sirina=240),
    r"premica \(y = \dfrac{1}{2}x + 1\), krožnica \((x - 2)^2 + (y - 2)^2 = 4\), elipsa \(\dfrac{x^2}{4} + y^2 = 1\)",
    [
        ("!premica: y = " + U("1", "2") + "x + 1", "Začetna vrednost 1 (presečišče z osjo y); premica se dvigne za 1, ko gremo za 2 v desno."),
        ("!krožnica: (x − 2)<sup>2</sup> + (y − 2)<sup>2</sup> = 4", "Središče (2, 2), krožnica se dotika obeh osi, zato je r = 2."),
        ("!elipsa: " + U("x<sup>2</sup>", "4") + " + y<sup>2</sup> = 1", "Temena (±2, 0) in (0, ±1): a = 2, b = 1."),
    ],
)

p2b5 = naloga(
    "B5", "kombinatorika", 6,
    r"Iz števk 1, 2, 3, 4, 7, 9 sestavljamo trimestna števila z različnimi števkami. Koliko števil lahko sestavimo? Koliko lihih števil lahko sestavimo? "
    r"Koliko števil, večjih od 300 in manjših od 500, lahko sestavimo?",
    r"\(120\), \(80\), \(40\)",
    [
        ("!6 · 5 · 4 = 120", "Variacije brez ponavljanja: 6 števk za stotice, 5 za desetice, 4 za enice."),
        ("!4 · 5 · 4 = 80", "Liho število: enice so 1, 3, 7 ali 9 (4 možnosti); nato 5 možnosti za stotice in 4 za desetice."),
        ("!2 · 5 · 4 = 40", "Med 300 in 500: stotice so 3 ali 4."),
    ],
)

p2b6 = naloga(
    "B6", "integralski_racun,diferencialni_racun", 8,
    r"Dana je funkcija \(f\) s predpisom \(f(x) = \sqrt{x} + a\), \(a \in \mathbb{R}\)."
    r"<br>6.1. Za \(a = 3\) izračunajte odvod in nedoločeni integral funkcije \(f\). (4 točke)"
    r"<br>6.2. Določite \(a > 0\) tako, da bodo graf funkcije, abscisna os ter premici \(x = 1\) in \(x = 4\) omejevali lik s ploščino \(S = 6\). (4 točke)",
    r"6.1. \(f'(x) = \dfrac{1}{2\sqrt{x}}\), \(\displaystyle\int f(x)\,\mathrm{d}x = \dfrac{2}{3}x\sqrt{x} + 3x + C\) &nbsp; 6.2. \(a = \dfrac{4}{9}\)",
    [
        "## 6.1",
        ("!f′(x) = " + U("1", "2" + K("x")), "(x^(1/2))′ = ½ x^(−1/2); odvod konstante je 0."),
        ("!∫ f(x) dx = " + U("2", "3") + "x" + K("x") + " + 3x + C", "∫ x^(1/2) dx = (2/3) x^(3/2)."),
        "## 6.2",
        ("S = " + INT("4", "1") + " (" + K("x") + " + a) dx = [" + U("2", "3") + "x" + K("x") + " + ax]" + MEJA("4", "1"), "Za a > 0 je graf nad osjo x."),
        ("= " + U("16", "3") + " + 4a − " + U("2", "3") + " − a = " + U("14", "3") + " + 3a = 6", ""),
        ("!a = " + U("4", "9"), ""),
    ],
)


# ------------------------------------------------------------------- C) višja raven, pola 2
def _krog():
    cx, cy, r = 170, 150, 115
    P = lambda kot: (cx + r * math.cos(math.radians(kot)), cy - r * math.sin(math.radians(kot)))
    d = [f'<line x1="{cx - r - 20}" y1="{cy}" x2="{cx + r + 25}" y2="{cy}" stroke="currentColor" stroke-opacity="0.7"/>',
         f'<line x1="{cx}" y1="{cy + r + 15}" x2="{cx}" y2="{cy - r - 18}" stroke="currentColor" stroke-opacity="0.7"/>',
         f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="currentColor" stroke-width="1.5"/>']
    B, C, D, E = P(150), P(198), P(270), P(-30)
    for a, b in [(B, E), (B, D), ((cx, cy), C)]:
        d.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="currentColor" stroke-width="1.5"/>')
    d += [lok(cx, cy, 26, 0, 150), lok(cx, cy, 18, 150, 198), lok(cx, cy, 34, 198, 270)]
    for (x, y), t, dx, dy in [(P(0), "A", 4, -6), (B, "B", -14, -4), (C, "C", -14, 6), (D, "D", 6, 14), (E, "E(x₁, y₁)", 6, 6)]:
        d.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="currentColor"/><text x="{x + dx:.1f}" y="{y + dy:.1f}" font-size="12" font-style="italic" fill="currentColor">{t}</text>')
    for x, y, t in [(cx + 12, cy - 30, "α"), (cx - 32, cy - 4, "β"), (cx - 26, cy + 30, "γ"), (cx + 4, cy + 14, "O"), (cx + r + 3, cy + 14, "1"), (cx - r - 16, cy + 14, "−1"),
                    (cx + 5, cy - r - 4, "1"), (cx + r + 16, cy - 4, "x"), (cx + 14, cy - r - 8, "y")]:
        d.append(f'<text x="{x}" y="{y}" font-size="12" fill="currentColor">{t}</text>')
    return svg(340, 300, "".join(d), "Krožnica s središčnimi koti")


vr2c1 = naloga(
    "C1", "geometrijski_liki_telesa,funkcije", 10,
    r"Na sliki je narisana krožnica s središčem v izhodišču koordinatnega sistema in s polmerom 1. Točke \(A\), \(B\), \(C\), \(D\) in \(E\) ležijo na dani "
    r"krožnici, točka \(O\) pa je izhodišče koordinatnega sistema. Daljica \(EB\) je premer. Velikosti središčnih kotov so \(\angle AOB = \alpha = 150°\), "
    r"\(\angle BOC = \beta = 2x\) in \(\angle COD = \gamma = x^2 - 21x\)." + _krog()
    + r"1.1. Izračunajte natančni vrednosti koordinat \(x_1\) in \(y_1\) točke \(E\) na sliki. (1 točka)"
    r"<br>1.2. Izračunajte velikosti središčnih kotov \(\beta\) in \(\gamma\). (3 točke)"
    r"<br>1.3. Trikotnik \(\triangle BDO\) zavrtimo za 360° okrog osnovnice \(BD\). Natančno izračunajte prostornino in površino nastalega rotacijskega telesa. (6 točk)",
    r"1.1. \(x_1 = \dfrac{\sqrt{3}}{2}\), \(y_1 = -\dfrac{1}{2}\) &nbsp; 1.2. \(\beta = 48°\), \(\gamma = 72°\) &nbsp; "
    r"1.3. \(V = \dfrac{\sqrt{3}\,\pi}{12}\), \(P = \pi\)",
    [
        "## 1.1",
        ("E leži pri kotu 150° − 180° = −30°", "E je diametralno nasprotna točki B."),
        ("!E(" + U(S3, "2") + ", −" + U("1", "2") + ")", "Točka na enotski krožnici: (cos φ, sin φ)."),
        "## 1.2",
        ("α + β + γ = 270°  ⇒  2x + x<sup>2</sup> − 21x = 120°", "D je pri kotu 270° (točka (0, −1))."),
        ("x<sup>2</sup> − 19x − 120 = 0  ⇒  (x − 24)(x + 5) = 0", ""),
        ("x = 24", "x = −5 da negativen kot β, zato ga zavržemo."),
        ("!β = 48°,  γ = 576 − 504 = 72°", ""),
        "## 1.3",
        ("∠BOD = β + γ = 120°,  |OB| = |OD| = 1", "Trikotnik BDO je enakokrak."),
        ("r = 1 · cos 60° = " + U("1", "2") + ",  v = 1 · sin 60° = " + U(S3, "2"), "Nastaneta dva enaka stožca s skupno osnovno ploskvijo; r je razdalja O od BD, v polovica |BD|."),
        ("!V = 2 · " + U("π r<sup>2</sup> v", "3") + " = 2 · " + U("π · " + U("1", "4") + " · " + U(S3, "2"), "3") + " = " + U(S3 + " π", "12"), ""),
        ("!P = 2 · π r s = 2 · π · " + U("1", "2") + " · 1 = π", "Površina sta dva plašča; stranica stožca je s = |OB| = 1."),
    ],
)

vr2c2 = naloga(
    "C2", "algebrski_izrazi_enacbe_neenacbe,zaporedja_vrste", 10,
    r"Rešite spodnji nalogi."
    r"<br>2.1. Povprečna mesečna žepnina Ane, Lana in Bora je 40 €. Če bi imela Ana 40 % manjšo žepnino, Bor pa 50 % večjo žepnino, se povprečna žepnina "
    r"vseh treh otrok ne bi spremenila. Če bi Ana porabila 10 % svoje žepnine, Lan 30 % svoje žepnine in Bor 20 % svoje žepnine, bi imela Ana 8 € manj, "
    r"kot bi imela Lan in Bor skupaj. Koliko žepnine ima vsak otrok? (4 točke)"
    r"<br>2.2. Žepnine Lare, Vida in Anje tvorijo geometrijsko zaporedje z vsoto 190 €. Larina žepnina je najmanjša, Anjina pa največja. Če bi Lari in Vidu "
    r"zmanjšali žepnino vsakemu za 10 €, Anji pa za 20 €, bi njihove žepnine tvorile aritmetično zaporedje. Koliko žepnine ima posamezen otrok? (6 točk)",
    r"2.1. Ana 50 €, Lan 30 €, Bor 40 € &nbsp; 2.2. Lara 40 €, Vid 60 €, Anja 90 €",
    [
        "## 2.1",
        (SISTEM("x + y + z = 120", "0,6x + y + 1,5z = 120", "0,9x = 0,7y + 0,8z − 8"), "x, y, z so žepnine Ane, Lana in Bora; povprečje 40 € pomeni vsoto 120 €."),
        ("0,4x = 0,5z  ⇒  z = 0,8x", "Odštejemo prvi dve enačbi."),
        ("y = 120 − 1,8x,  0,9x = 84 − 1,26x + 0,64x − 8", "Vstavimo v prvo in tretjo enačbo."),
        ("1,52x = 76  ⇒  x = 50", ""),
        ("!Ana ima 50 €, Lan 30 € in Bor 40 €.", ""),
        "## 2.2",
        ("a + aq + aq<sup>2</sup> = 190", "Žepnine a, aq, aq² (geometrijsko zaporedje)."),
        ("2(aq − 10) = (a − 10) + (aq<sup>2</sup> − 20)", "Srednji člen aritmetičnega zaporedja je povprečje sosednjih."),
        ("a(q − 1)<sup>2</sup> = 10", "Uredimo."),
        (U("1 + q + q<sup>2</sup>", "(q − 1)<sup>2</sup>") + " = 19  ⇒  6q<sup>2</sup> − 13q + 6 = 0", "Delimo enačbi."),
        ("q = " + U("3", "2") + " (q = " + U("2", "3") + " zavrnemo)", "Lara ima najmanj, Anja največ, zato je zaporedje naraščajoče: q > 1."),
        ("a = " + U("10", "(1/2)<sup>2</sup>") + " = 40", ""),
        ("!Lara ima 40 €, Vid 60 € in Anja 90 €.", "Preizkus: 30, 50, 70 je aritmetično zaporedje."),
    ],
)

# =================================================================== POLE
POLE = [
    ("osnovna", 1, [p1a1, p1a2, p1a3, p1a4, p1a5, p1a6, p1a7, p1a8, p1b1, p1b2, p1b3, p1b4, p1b5, p1b6]),
    ("osnovna", 2, [p2a1, p2a2, p2a3, p2a4, p2a5, p2a6, p2a7, p2a8, p2b1, p2b2, p2b3, p2b4, p2b5, p2b6]),
    ("visja", 1, [p1b1, p1b2, p1b3, p1b4, p1b5, p1b6, vr1c1, vr1c2]),
    ("visja", 2, [p2b1, p2b2, p2b3, p2b4, p2b5, p2b6, vr2c1, vr2c2]),
]
