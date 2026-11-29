# Spomladanski rok 2024, prave pole RIC: M241-401-1-1, M241-401-1-2 (osnovna), M241-402-1-1, M241-402-1-2 (višja)
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M241-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, MEJA, naloga, tabela, mreza, krivulja, tocka, svg, MODRA, RDECA
from slike import trig_graf, poligon

LETO, ROK = 2024, "spomladanski"
FUN = "/views/matematika/snov/funkcije/"
S2 = K("2")
S3 = K("3")

# =================================================================== IZPITNA POLA 1 (brez računala)
p1a1 = naloga(
    "A1", "algebrski_izrazi_enacbe_neenacbe", 2,
    r"Rešite neenačbo \(2x + 3 < 5x - 7\).",
    r"\(x > \dfrac{10}{3}\)",
    [
        ("2x − 5x < −7 − 3  ⇒  −3x < −10", "Neznanke na levo, števila na desno."),
        ("!x > " + U("10", "3"), "Pri deljenju z negativnim številom (−3) se znak neenakosti obrne."),
    ],
)

p1a2 = naloga(
    "A2", "stevilske_mnozice", 2,
    r"Število \(20{,}\overline{23}\) zapišite v obliki ulomka.",
    r"\(\dfrac{2003}{99}\)",
    [
        ("x = 20,2323…  ⇒  100x = 2023,2323…", "Perioda ima dve števki, zato množimo s 100."),
        ("100x − x = 2023 − 20  ⇒  99x = 2003", "Odštejemo, da se periodični del izniči."),
        ("!x = " + U("2003", "99"), ""),
    ],
)

p1a3 = naloga(
    "A3", "stevilske_mnozice", 3,
    r"Izračunajte \(\mathrm{i}^{13} + |2 - \mathrm{i}|\).",
    r"\(\sqrt{5} + \mathrm{i}\)",
    [
        ("i<sup>13</sup> = i<sup>12</sup> · i = (i<sup>4</sup>)<sup>3</sup> · i = i", "Potence števila i se ponavljajo s periodo 4: i⁴ = 1."),
        ("|2 − i| = " + K("2<sup>2</sup> + (−1)<sup>2</sup>") + " = " + K("5"), "|a + bi| = √(a² + b²)."),
        ("!i<sup>13</sup> + |2 − i| = " + K("5") + " + i", ""),
    ],
)

p1a4 = naloga(
    "A4", "funkcije", 2,
    r"Rešite enačbo \(2^{x + 3} = 2^{6x - 3}\).",
    r"\(x = \dfrac{6}{5}\)",
    [
        ("x + 3 = 6x − 3", "Osnovi sta enaki, zato izenačimo eksponenta."),
        ("!−5x = −6  ⇒  x = " + U("6", "5"), ""),
    ],
    snov=FUN + "eksponentna_razlaga.html",
)

p1a5 = naloga(
    "A5", "funkcije", 3,
    r"Zapišite ničlo, pol in enačbo vodoravne asimptote racionalne funkcije \(f(x) = \dfrac{2x - 1}{3x + 4}\).",
    r"ničla \(x = \dfrac{1}{2}\), pol \(x = -\dfrac{4}{3}\), asimptota \(y = \dfrac{2}{3}\)",
    [
        ("!ničla: 2x − 1 = 0  ⇒  x = " + U("1", "2"), "Ničla je ničla števca."),
        ("!pol: 3x + 4 = 0  ⇒  x = −" + U("4", "3"), "Pol je ničla imenovalca (števec tam ni 0)."),
        ("!asimptota: y = " + U("2", "3"), "Števec in imenovalec imata enako stopnjo: y je kvocient vodilnih koeficientov."),
    ],
    snov=FUN + "racionalna_razlaga.html",
)

p1a6 = naloga(
    "A6", "stoznice", 2,
    r"Zapišite enačbo krožnice, ki ima središče v točki \((2, -3)\) in se dotika abscisne osi.",
    r"\((x - 2)^2 + (y + 3)^2 = 9\)",
    [
        ("r = |−3| = 3", "Krožnica se dotika osi x, zato je polmer enak oddaljenosti središča od osi x."),
        ("!(x − 2)<sup>2</sup> + (y + 3)<sup>2</sup> = 9", "(x − p)² + (y − q)² = r²."),
    ],
)

p1a7 = naloga(
    "A7", "kombinatorika", 3,
    r"V športnem klubu so trije fantje in štiri dekleta. Izbrati moramo ekipo z dvema fantoma in dvema dekletoma. Na koliko načinov lahko to storimo?",
    r"\(18\)",
    [
        ("fanta: (3 nad 2) = 3", "Izbor brez vrstnega reda: kombinacije."),
        ("dekleti: (4 nad 2) = 6", ""),
        ("!3 · 6 = 18", "Pravilo produkta: izbiri sta neodvisni."),
    ],
)

p1a8 = naloga(
    "A8", "integralski_racun", 3,
    r"Izračunajte \(\displaystyle\int \left(3x^2 + \sqrt{x} + \sin x\right) \mathrm{d}x\).",
    r"\(x^3 + \dfrac{2}{3}\sqrt{x^3} - \cos x + C\)",
    [
        ("∫ 3x<sup>2</sup> dx = x<sup>3</sup>", "∫ xⁿ dx = xⁿ⁺¹/(n + 1)."),
        ("∫ x<sup>1/2</sup> dx = " + U("x<sup>3/2</sup>", "3/2") + " = " + U("2", "3") + K("x<sup>3</sup>"), "√x = x^(1/2)."),
        ("∫ sin x dx = −cos x", ""),
        ("!x<sup>3</sup> + " + U("2", "3") + K("x<sup>3</sup>") + " − cos x + C", ""),
    ],
    snov="/views/matematika/snov/integralski_racun/integralski_racun_razlaga.html",
)

p1b1 = naloga(
    "B1", "funkcije", 8,
    r"Dana je funkcija s predpisom \(f(x) = -3x + 5\). Izračunajte \(f\left(-\dfrac{1}{2}\right)\). Izračunajte, za kateri \(x\) je vrednost te funkcije "
    r"\(\dfrac{11}{2}\). Za katere \(x\) so vrednosti funkcije negativne?",
    r"\(f\left(-\dfrac{1}{2}\right) = \dfrac{13}{2}\), \(x = -\dfrac{1}{6}\), \(f(x) < 0\) za \(x > \dfrac{5}{3}\)",
    [
        ("!f(−" + U("1", "2") + ") = " + U("3", "2") + " + 5 = " + U("13", "2"), "Vstavimo x = −1/2."),
        ("−3x + 5 = " + U("11", "2") + "  ⇒  −3x = " + U("1", "2"), ""),
        ("!x = −" + U("1", "6"), ""),
        ("−3x + 5 < 0  ⇒  −3x < −5", ""),
        ("!x > " + U("5", "3"), "Deljenje z −3 obrne znak neenakosti."),
    ],
    snov=FUN + "linearna_razlaga.html",
)

p1b2 = naloga(
    "B2", "geometrijski_liki_telesa", 6,
    r"Krogu s polmerom 3 včrtamo pravilni šestkotnik. Natančno izračunajte obseg in ploščino šestkotnika.",
    r"\(o = 18\), \(S = \dfrac{27\sqrt{3}}{2}\)",
    [
        ("a = r = 3", "Pravilni šestkotnik je sestavljen iz šestih enakostraničnih trikotnikov s stranico r."),
        ("!o = 6a = 18", ""),
        ("S<sub>△</sub> = " + U("a<sup>2</sup>" + S3, "4") + " = " + U("9" + S3, "4"), "Ploščina enakostraničnega trikotnika."),
        ("!S = 6 · " + U("9" + S3, "4") + " = " + U("27" + S3, "2"), ""),
    ],
)

p1b3 = naloga(
    "B3", "algebrski_izrazi_enacbe_neenacbe", 6,
    r"Razstavite izraze: \(x^2 - 49\), \(2x^2 - 2x - 12\), \(x^3 + 3x^2 - 4\).",
    r"\((x - 7)(x + 7)\), \(2(x - 3)(x + 2)\), \((x - 1)(x + 2)^2\)",
    [
        ("!x<sup>2</sup> − 49 = (x − 7)(x + 7)", "Razlika kvadratov."),
        ("2x<sup>2</sup> − 2x − 12 = 2(x<sup>2</sup> − x − 6)", "Izpostavimo 2."),
        ("!= 2(x − 3)(x + 2)", "Vietovo pravilo: produkt −6, vsota −1."),
        ("x = 1: 1 + 3 − 4 = 0", "Ničlo poiščemo med delitelji prostega člena (±1, ±2, ±4)."),
        ("(x<sup>3</sup> + 3x<sup>2</sup> − 4) : (x − 1) = x<sup>2</sup> + 4x + 4", "Hornerjev algoritem ali deljenje polinomov."),
        ("!x<sup>3</sup> + 3x<sup>2</sup> − 4 = (x − 1)(x + 2)<sup>2</sup>", "x² + 4x + 4 je popolni kvadrat."),
    ],
    snov=FUN + "polinomska_razlaga.html",
)

p1b4 = naloga(
    "B4", "stoznice", 7,
    r"Elipsa s središčem v izhodišču koordinatnega sistema ima dve temeni \(T_1(2, 0)\) in \(T_2(-2, 0)\) ter poteka skozi točko "
    r"\(A\left(\sqrt{3}, \dfrac{\sqrt{2}}{2}\right)\). Zapišite njeno enačbo in drugi dve temeni.",
    r"\(\dfrac{x^2}{4} + \dfrac{y^2}{2} = 1\), \(T_3(0, -\sqrt{2})\), \(T_4(0, \sqrt{2})\)",
    [
        (U("x<sup>2</sup>", "a<sup>2</sup>") + " + " + U("y<sup>2</sup>", "b<sup>2</sup>") + " = 1,  a = 2", "Temeni na osi x sta (±a, 0)."),
        (U("3", "4") + " + " + U("1/2", "b<sup>2</sup>") + " = 1", "Koordinati točke A vstavimo v enačbo."),
        (U("1", "2b<sup>2</sup>") + " = " + U("1", "4") + "  ⇒  b<sup>2</sup> = 2", ""),
        ("!" + U("x<sup>2</sup>", "4") + " + " + U("y<sup>2</sup>", "2") + " = 1", ""),
        ("!T<sub>3</sub>(0, −" + S2 + "),  T<sub>4</sub>(0, " + S2 + ")", "Temeni na osi y sta (0, ±b)."),
    ],
)

p1b5 = naloga(
    "B5", "diferencialni_racun", 7,
    r"Naj bo \(f(x) = a \cdot \mathrm{e}^x + b\). Tangenta na graf funkcije \(f\) v točki z absciso \(x = 0\) ima enačbo \(y = 2x + 1\). "
    r"Izračunajte vrednosti realnih števil \(a\) in \(b\).",
    r"\(a = 2\), \(b = -1\)",
    [
        ("f(0) = 2 · 0 + 1 = 1", "Dotikališče leži na tangenti, zato ima ordinato 1."),
        ("f(0) = a + b = 1", "e⁰ = 1."),
        ("f′(x) = a · e<sup>x</sup>,  f′(0) = a = 2", "Odvod v dotikališču je smerni koeficient tangente."),
        ("!a = 2,  b = −1", ""),
    ],
    snov=FUN + "eksponentna_razlaga.html",
)

p1b6 = naloga(
    "B6", "funkcije", 6,
    r"Določite definicijsko območje in zalogo vrednosti funkcije \(f(x) = \log_2\left(x^2 + x - 6\right)\).",
    r"\(D_f = (-\infty, -3) \cup (2, \infty)\), \(Z_f = \mathbb{R}\)",
    [
        ("x<sup>2</sup> + x − 6 > 0", "Logaritem je definiran le za pozitivne argumente."),
        ("(x + 3)(x − 2) > 0", "Ničli −3 in 2; parabola je odprta navzgor, zato je pozitivna zunaj ničel."),
        ("!D<sub>f</sub> = (−∞, −3) ∪ (2, ∞)", ""),
        ("!Z<sub>f</sub> = ℝ", "Argument zavzame vse pozitivne vrednosti, logaritem pa zato vse realne."),
    ],
    snov=FUN + "logaritemska_razlaga.html",
)


# ------------------------------------------------------------------- C) višja raven, pola 1
def _mnozica_a(X, Y):
    return (f'<rect x="{X(-2):.1f}" y="{Y(3):.1f}" width="{X(2) - X(-2):.1f}" height="{Y(1) - Y(3):.1f}" fill="{MODRA}" fill-opacity="0.25" stroke="{MODRA}" stroke-width="2"/>'
            + tocka(X, Y, 0, 2, "w", 5, -4) + tocka(X, Y, 0, -2, "w̄", 5, 12) + tocka(X, Y, 2, 3, "2 + 3i", 4, -4) + tocka(X, Y, -2, 3, "−2 + 3i", -44, -4))


def _mnozica_b(X, Y):
    return (f'<circle cx="{X(5):.1f}" cy="{Y(5):.1f}" r="{X(5 + math.sqrt(2)) - X(5):.1f}" fill="{MODRA}" fill-opacity="0.25" stroke="{MODRA}" stroke-width="2"/>'
            + f'<line x1="{X(0):.1f}" y1="{Y(0):.1f}" x2="{X(5):.1f}" y2="{Y(5):.1f}" stroke="{RDECA}" stroke-dasharray="4 3"/>'
            + tocka(X, Y, 5, 5, "u", 5, -4) + tocka(X, Y, 4, 4, "4 + 4i", -44, 4))


vr1c1 = naloga(
    "C1", "stevilske_mnozice", 10,
    r"Rešite spodnji nalogi."
    r"<br>1.1. V kompleksni ravnini narišite množico \(\mathcal{A}\) vseh kompleksnih števil \(z\), ki zadoščajo pogojema \(-2 \le \mathrm{Re}\,z \le 2\) in "
    r"\(1 \le \mathrm{Im}\,z \le 3\). Zapišite \(w\) in \(\bar{w}\), kjer je točka \(w\) težišče lika, ki ga določa množica \(\mathcal{A}\). "
    r"Katera je največja vrednost \(|z|\), ki jo lahko zavzame število \(z \in \mathcal{A}\)? Pri katerih \(z \in \mathcal{A}\) je dosežena ta vrednost? (4 točke)"
    r"<br>1.2. V kompleksni ravnini narišite množico \(\mathcal{B}\) vseh kompleksnih števil \(z\), ki zadoščajo pogoju \(|z - 5 - 5\mathrm{i}| \le \sqrt{2}\). "
    r"Izračunajte \(|u|\), kjer je \(u\) središče množice \(\mathcal{B}\). Katera je najmanjša vrednost \(|z|\), ki jo lahko zavzame število \(z \in \mathcal{B}\)? "
    r"Pri katerih \(z \in \mathcal{B}\) je dosežena ta vrednost? (6 točk)",
    r"1.1. pravokotnik; \(w = 2\mathrm{i}\), \(\bar{w} = -2\mathrm{i}\), največja \(|z| = \sqrt{13}\) pri \(z = \pm 2 + 3\mathrm{i}\) &nbsp; "
    r"1.2. krog s središčem \(5 + 5\mathrm{i}\) in polmerom \(\sqrt{2}\); \(|u| = 5\sqrt{2}\), najmanjša \(|z| = 4\sqrt{2}\) pri \(z = 4 + 4\mathrm{i}\)",
    [
        "## 1.1",
        ("@slika", mreza((-4, 4), (-3, 4), _mnozica_a, sirina=280)),
        (None, "Množica A je pravokotnik z oglišči −2 + i, 2 + i, 2 + 3i, −2 + 3i."),
        ("!w = 2i,  w̄ = −2i", "Težišče pravokotnika je presečišče diagonal: Re = 0, Im = (1 + 3)/2 = 2."),
        ("|z| je največja v ogliščih, ki sta najdlje od 0", "|z| je razdalja točke z od izhodišča."),
        ("!|z|<sub>max</sub> = " + K("2<sup>2</sup> + 3<sup>2</sup>") + " = " + K("13") + "  pri  z = 2 + 3i in z = −2 + 3i", ""),
        "## 1.2",
        ("@slika", mreza((-1, 7), (-1, 7), _mnozica_b, sirina=260)),
        (None, "|z − (5 + 5i)| ≤ √2: točke, ki so od 5 + 5i oddaljene največ √2, torej krog s polmerom √2."),
        ("!u = 5 + 5i,  |u| = " + K("50") + " = 5" + S2, ""),
        ("!|z|<sub>min</sub> = 5" + S2 + " − " + S2 + " = 4" + S2, "Najbližja točka kroga leži na daljici od 0 do u, za polmer pred središčem."),
        ("!z = " + U("4", "5") + "u = 4 + 4i", "Točka na isti premici skozi izhodišče, z absolutno vrednostjo 4√2."),
    ],
)


def _c2f(x):
    return (x ** 3 - 2 * x) / (x ** 2 - 4)


def _c2_graf(X, Y):
    d = [f'<line x1="{X(-2):.1f}" y1="{Y(6):.1f}" x2="{X(-2):.1f}" y2="{Y(-6):.1f}" stroke="{RDECA}" stroke-dasharray="5 4"/>',
         f'<line x1="{X(2):.1f}" y1="{Y(6):.1f}" x2="{X(2):.1f}" y2="{Y(-6):.1f}" stroke="{RDECA}" stroke-dasharray="5 4"/>',
         f'<line x1="{X(-6):.1f}" y1="{Y(-6):.1f}" x2="{X(6):.1f}" y2="{Y(6):.1f}" stroke="{RDECA}" stroke-dasharray="5 4"/>']
    for a, b in [(-6, -2.0001), (-1.9999, 1.9999), (2.0001, 6)]:
        tocke = [a + (b - a) * i / 600 for i in range(601)]
        tocke = [x for x in tocke if abs(_c2f(x)) <= 6]
        d.append(krivulja(X, Y, _c2f, tocke[0], tocke[-1]))
    r = math.sqrt(2)
    return "".join(d) + tocka(X, Y, -r, 0) + tocka(X, Y, r, 0) + tocka(X, Y, 0, 0)


vr1c2 = naloga(
    "C2", "funkcije", 10,
    r"Funkcija \(f\) je dana s predpisom \(f(x) = \dfrac{x^3 - 2x}{x^2 - 4}\)."
    r"<br>2.1. Poiščite definicijsko območje funkcije \(f\). Izračunajte ničle in enačbo poševne asimptote ter skicirajte njen graf (pri tem ni treba uporabljati odvoda). (6 točk)"
    r"<br>2.2. Zapišite predpis funkcije \(f\) v obliki \(f(x) = p(x) + \dfrac{q(x)}{x^2 - 4}\), kjer sta \(p\) in \(q\) linearni funkciji. (1 točka)"
    r"<br>2.3. Izračunajte ploščino lika, ki leži v prvem kvadrantu in ga omejujeta graf funkcije \(f\) in abscisna os. (3 točke)",
    r"2.1. \(D_f = \mathbb{R} \setminus \{-2, 2\}\), ničle \(-\sqrt{2}, 0, \sqrt{2}\), asimptota \(y = x\) &nbsp; "
    r"2.2. \(f(x) = x + \dfrac{2x}{x^2 - 4}\) &nbsp; 2.3. \(S = 1 - \ln 2\)",
    [
        "## 2.1",
        ("!D<sub>f</sub> = ℝ \\ {−2, 2}", "Imenovalec x² − 4 ne sme biti 0."),
        ("x<sup>3</sup> − 2x = x(x<sup>2</sup> − 2) = 0", ""),
        ("!ničle: −" + S2 + ",  0,  " + S2, ""),
        ("!poševna asimptota: y = x", "Stopnja števca je za 1 večja od stopnje imenovalca; asimptota je celi del kvocienta (glej 2.2)."),
        ("@slika", mreza((-6, 6), (-6, 6), _c2_graf, sirina=300)),
        (None, "Pola x = ±2 sta lihe stopnje, zato funkcija tam spremeni predznak. Graf je simetričen glede na izhodišče (f je liha)."),
        "## 2.2",
        ("(x<sup>3</sup> − 2x) : (x<sup>2</sup> − 4) = x,  ostanek 2x", "x · (x² − 4) = x³ − 4x; (x³ − 2x) − (x³ − 4x) = 2x."),
        ("!f(x) = x + " + U("2x", "x<sup>2</sup> − 4"), ""),
        "## 2.3",
        ("S = " + INT(S2, "0") + " (x + " + U("2x", "x<sup>2</sup> − 4") + ") dx", "Na (0, √2) sta števec in imenovalec negativna, zato je f ≥ 0."),
        ("= [" + U("x<sup>2</sup>", "2") + " + ln|x<sup>2</sup> − 4|]" + MEJA(S2, "0"), "Uvedba nove spremenljivke t = x² − 4, dt = 2x dx."),
        ("= 1 + ln 2 − ln 4", ""),
        ("!S = 1 − ln 2 ≈ 0,307", ""),
    ],
    snov=FUN + "racionalna_razlaga.html",
)

# =================================================================== IZPITNA POLA 2 (z računalom)
p2a1 = naloga(
    "A1", "zaporedja_vrste", 2,
    r"Trije zaporedni členi aritmetičnega zaporedja so \(11\), \(x\) in \(7\). Izračunajte \(x\).",
    r"\(x = 9\)",
    [
        ("x − 11 = 7 − x", "V aritmetičnem zaporedju je razlika sosednjih členov stalna."),
        ("!2x = 18  ⇒  x = 9", ""),
    ],
)

p2a2 = naloga(
    "A2", "algebrski_izrazi_enacbe_neenacbe", 2,
    r"Rešite enačbo \(|x + 7| = 9\).",
    r"\(x_1 = 2\), \(x_2 = -16\)",
    [
        ("x + 7 = 9  ali  x + 7 = −9", "Absolutna vrednost je 9, če je izraz 9 ali −9."),
        ("!x<sub>1</sub> = 2,  x<sub>2</sub> = −16", ""),
    ],
)

p2a3 = naloga(
    "A3", "potence_koreni", 2,
    r"Zapišite izraz \(\dfrac{a^2 \cdot \sqrt{a}}{\left(\frac{1}{a}\right)^2}\) v obliki \(a^k\), kjer je \(k \in \mathbb{Q}\).",
    r"\(a^{\frac{9}{2}}\)",
    [
        ("a<sup>2</sup> · a<sup>1/2</sup> = a<sup>5/2</sup>,  (" + U("1", "a") + ")<sup>2</sup> = a<sup>−2</sup>", "√a = a^(1/2), 1/a = a⁻¹."),
        ("!" + U("a<sup>5/2</sup>", "a<sup>−2</sup>") + " = a<sup>9/2</sup>", "Pri deljenju eksponenta odštejemo: 5/2 − (−2) = 9/2."),
    ],
)

p2a4 = naloga(
    "A4", "stevilske_mnozice", 3,
    r"Za koliko odstotkov moramo povečati število 8, da dobimo 40 % števila 25?",
    r"za \(25\) %",
    [
        ("0,40 · 25 = 10", ""),
        ("8 · x = 10  ⇒  x = 1,25", "Faktor povečanja."),
        ("!Število 8 moramo povečati za 25 %.", "1,25 = 100 % + 25 %."),
    ],
)


def _trikotnik():
    return poligon([(20, 110), (215, 22), (330, 135)],
                   [(4, 114, "C"), (212, 14, "B"), (334, 150, "A"), (285, 120, "40°"), (190, 48, "110°"), (280, 72, "x"), (170, 140, "5")],
                   sirina=360, visina=160)


p2a5 = naloga(
    "A5", "geometrija_ravnina_prostor", 3,
    r"Izračunajte neznano stranico \(x\) v trikotniku \(ABC\). Na sliki je \(\angle ABC = 110°\), \(\angle BAC = 40°\), \(|AC| = 5\) in \(x = |AB|\)." + _trikotnik(),
    r"\(x \approx 2{,}66\)",
    [
        ("γ = 180° − 110° − 40° = 30°", "Vsota notranjih kotov trikotnika je 180°; stranica x leži nasproti kota γ pri C."),
        (U("x", "sin 30°") + " = " + U("5", "sin 110°"), "Sinusni izrek."),
        ("!x = " + U("5 · sin 30°", "sin 110°") + " ≈ 2,66", ""),
    ],
)


def _kocka():
    d = ['<polygon points="40,210 140,210 190,170 90,170" fill="currentColor" fill-opacity="0" stroke="none"/>',
         '<polygon points="40,210 140,210 90,170 40,110" fill="currentColor" fill-opacity="0.18" stroke="none"/>']
    vidne = [(40, 210, 140, 210), (140, 210, 140, 110), (140, 110, 40, 110), (40, 110, 40, 210), (140, 210, 190, 170), (190, 170, 190, 70),
             (190, 70, 90, 70), (90, 70, 40, 110), (190, 70, 140, 110), (40, 110, 140, 210), (40, 110, 90, 170), (90, 170, 140, 210)]
    skrite = [(40, 210, 90, 170), (90, 170, 190, 170), (90, 170, 90, 70)]
    for x1, y1, x2, y2 in vidne:
        d.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="currentColor" stroke-width="1.5"/>')
    for x1, y1, x2, y2 in skrite:
        d.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="currentColor" stroke-dasharray="4 3"/>')
    for x, y, t in [(26, 224, "A"), (144, 224, "B"), (196, 180, "C"), (96, 166, "D"), (24, 108, "E"), (146, 106, "F"), (196, 68, "G"), (78, 64, "H")]:
        d.append(f'<text x="{x}" y="{y}" font-size="13" font-style="italic" fill="currentColor">{t}</text>')
    return svg(230, 235, "".join(d), "Kocka s piramido ABDE")


p2a6 = naloga(
    "A6", "geometrijski_liki_telesa", 2,
    r"Rob kocke \(ABCDEFGH\) meri 5. Izračunajte prostornino piramide \(ABDE\)." + _kocka(),
    r"\(V = \dfrac{125}{6} \approx 20{,}83\)",
    [
        ("O = " + U("a<sup>2</sup>", "2") + " = " + U("25", "2"), "Osnovna ploskev ABD je polovica kvadrata ABCD."),
        ("v = |AE| = 5", "Višina je rob AE, ki je pravokoten na osnovno ploskev."),
        ("!V = " + U("O · v", "3") + " = " + U("125", "6") + " ≈ 20,83", ""),
    ],
)


def _skatli():
    X = lambda t: 20 + (t - 20) * 7.6
    d = []
    for y, (mn, q1, me, q3, mx), ime in [(40, (22, 28, 44, 54, 62), "starost nagrajenih igralk"), (115, (32, 39, 42.5, 50, 59), "starost nagrajenih igralcev")]:
        d.append(f'<text x="8" y="{y - 24}" font-size="12" fill="currentColor">{ime}</text>')
        d.append(f'<line x1="{X(mn)}" y1="{y}" x2="{X(q1)}" y2="{y}" stroke="currentColor"/><line x1="{X(q3)}" y1="{y}" x2="{X(mx)}" y2="{y}" stroke="currentColor"/>')
        d.append(f'<rect x="{X(q1)}" y="{y - 10}" width="{X(q3) - X(q1)}" height="20" fill="currentColor" fill-opacity="0.12" stroke="currentColor"/>')
        for v in (mn, mx):
            d.append(f'<line x1="{X(v)}" y1="{y - 7}" x2="{X(v)}" y2="{y + 7}" stroke="currentColor"/>')
        d.append(f'<line x1="{X(me)}" y1="{y - 10}" x2="{X(me)}" y2="{y + 10}" stroke="currentColor"/>')
        for v in (mn, q1, me, q3, mx):
            d.append(f'<text x="{X(v)}" y="{y - 13}" font-size="11" text-anchor="middle" fill="currentColor">{str(v).replace(".", ",")}</text>')
    return svg(370, 135, "".join(d), "Škatli z brki")


p2a7 = naloga(
    "A7", "statistika", 3,
    r"Škatli z brki prikazujeta razporeditev starosti desetih igralk in desetih igralcev ob prejemu nagrade oskar za glavno vlogo med letoma 2010 in 2019."
    + _skatli() + r"V tabeli označite pravilnost navedenih trditev."
    + tabela(["Trditev", "da / ne"], [["Polovica moških nagrajencev je bila starejša od 50 let.", ""],
                                      ["Mediana starosti ženskih nagrajenk je manjša od mediane starosti moških nagrajencev.", ""],
                                      ["Vsaj 5 nagrajenih igralk je bilo ob prejemu nagrade mlajših od 54 let.", ""]]),
    "ne, ne, da",
    [
        ("!ne", "Pri moških je 50 let zgornji kvartil: starejša od 50 let je le četrtina, ne polovica."),
        ("!ne", "Mediana pri igralkah je 44, pri igralcih 42,5; 44 > 42,5."),
        ("!da", "54 je zgornji kvartil pri igralkah: mlajših ali starih do 54 let so približno tri četrtine, to je vsaj 5 od 10."),
    ],
)

p2a8 = naloga(
    "A8", "verjetnostni_racun", 3,
    r"Hkrati vržemo dve igralni kocki. Kolikšna je verjetnost, da bo vsaj na eni padla šestica?",
    r"\(P = \dfrac{11}{36} \approx 0{,}306\)",
    [
        ("vseh izidov: 6 · 6 = 36", ""),
        ("P(nobena šestica) = " + U("5 · 5", "36") + " = " + U("25", "36"), "Nasprotni dogodek: na nobeni kocki ni šestice."),
        ("!P = 1 − " + U("25", "36") + " = " + U("11", "36") + " ≈ 0,306", ""),
    ],
)

p2b1 = naloga(
    "B1", "funkcije", 6,
    r"Dani sta kvadratna funkcija \(f(x) = -2x^2 + 3x - 4\) in linearna funkcija \(g(x) = 2x - 4\). Izračunajte presečišči njunih grafov.",
    r"\(T_1(0, -4)\), \(T_2\left(\dfrac{1}{2}, -3\right)\)",
    [
        ("−2x<sup>2</sup> + 3x − 4 = 2x − 4", "V presečišču sta funkcijski vrednosti enaki."),
        ("−2x<sup>2</sup> + x = 0  ⇒  x(−2x + 1) = 0", ""),
        ("x<sub>1</sub> = 0,  x<sub>2</sub> = " + U("1", "2"), ""),
        ("!T<sub>1</sub>(0, −4),  T<sub>2</sub>(" + U("1", "2") + ", −3)", "Ordinati izračunamo z g: g(0) = −4, g(1/2) = −3."),
    ],
    snov=FUN + "kvadratna_razlaga.html",
)

p2b2 = naloga(
    "B2", "mnozice,osnove_logike", 7,
    r"Dopolnite preglednico 1 tako, da k izjavi zapišete 1, če je izjava resnična, in 0, če je izjava neresnična. Glejte prvo vrstico."
    + tabela(["Izjava", "Resničnost"], [["Praštevil je neskončno mnogo.", "1"], [r"\((\mathcal{A} \setminus \mathcal{B}) \subseteq \mathcal{A}\)", ""],
                                        [r"Za disjunktni končni množici \(\mathcal{A}\) in \(\mathcal{B}\) velja \(m(\mathcal{A} \cup \mathcal{B}) = m(\mathcal{A}) + m(\mathcal{B})\), kjer je z \(m(\mathcal{A})\) označena moč množice \(\mathcal{A}\).", ""],
                                        ["Elementi potenčne množice so množice.", ""], [r"Za kartezični produkt velja \(\mathcal{A} \times \mathcal{B} = \mathcal{B} \times \mathcal{A}\).", ""]])
    + r"Naj bo izjava \(F\) resnična (1), izjava \(G\) pa neresnična (0). Dopolnite preglednico 2 tako, da k sestavljeni izjavi zapišete 1, če je sestavljena izjava "
    r"resnična, in 0, če je sestavljena izjava neresnična. Glejte prvi vrstici."
    + tabela(["Izjava", "Resničnost"], [[r"\(F\)", "1"], [r"\(G\)", "0"], [r"\(F \wedge G\)", ""], [r"\(F \vee G\)", ""], [r"\((F \wedge G) \Rightarrow (F \vee G)\)", ""]]),
    r"preglednica 1: 1, 1, 1, 0; preglednica 2: \(F \wedge G\): 0, \(F \vee G\): 1, \((F \wedge G) \Rightarrow (F \vee G)\): 1",
    [
        "## Preglednica 1",
        ("!(A \\ B) ⊆ A: 1", "A \\ B vsebuje le elemente iz A."),
        ("!m(A ∪ B) = m(A) + m(B): 1", "Disjunktni množici nimata skupnih elementov, zato nobenega ne štejemo dvakrat."),
        ("!elementi potenčne množice so množice: 1", "Potenčna množica je množica vseh podmnožic."),
        ("!A × B = B × A: 0", "Urejeni pari (a, b) in (b, a) sta v splošnem različna."),
        "## Preglednica 2",
        ("!F ∧ G: 0", "Konjunkcija je resnična le, če sta resnični obe izjavi."),
        ("!F ∨ G: 1", "Disjunkcija je resnična, če je resnična vsaj ena izjava."),
        ("!(F ∧ G) ⇒ (F ∨ G): 1", "Implikacija z neresnično predpostavko (0 ⇒ 1) je resnična."),
    ],
)

p2b3 = naloga(
    "B3", "algebrski_izrazi_enacbe_neenacbe", 5,
    r"Alja in Brina skupaj tehtata 99 kg, Brina in Zoja skupaj pa 107 kg. Če na tehtnico skupaj stopita Alja in Zoja, ta pokaže 110 kg. "
    r"Koliko tehta vsaka od deklet? Zapišite odgovor.",
    r"Alja tehta 51 kg, Brina 48 kg in Zoja 59 kg.",
    [
        ("a + b = 99,  b + z = 107,  a + z = 110", "Sistem treh enačb s tremi neznankami."),
        ("2(a + b + z) = 316  ⇒  a + b + z = 158", "Seštejemo vse tri enačbe."),
        ("z = 158 − 99 = 59,  a = 158 − 107 = 51,  b = 158 − 110 = 48", ""),
        ("!Alja tehta 51 kg, Brina 48 kg in Zoja 59 kg.", ""),
    ],
)


def _sinus_tocke(X, Y):
    return tocka(X, Y, 1, 5, "(π/2, 5)", 6, -6) + tocka(X, Y, -1, 1, "(−π/2, 1)", -62, -4)


p2b4 = naloga(
    "B4", "funkcije", 7,
    r"Rešite naslednji dve nalogi."
    r"<br>4.1. Na sliki je del grafa funkcije \(f: \mathbb{R} \to \mathbb{R}\) s predpisom \(f(x) = A \sin x + C\), kjer sta \(A, C \in \mathbb{R}\). "
    r"Funkcija \(f\) ima lokalni maksimum \(M = 5\) in lokalni minimum \(m = 1\). Določite števili \(A\) in \(C\). (2 točki)"
    + trig_graf([(lambda x: 2 * math.sin(x) + 3, MODRA)], (-5.5, 5.5), (-1, 6), sirina=480, visina=200, risbe=_sinus_tocke)
    + r"4.2. Dana je funkcija \(g: \mathbb{R} \to \mathbb{R}\) s predpisom \(g(x) = -2\sin x + 1\). Izračunajte vsa presečišča grafa funkcije \(g\) in premice "
    r"z enačbo \(y = 2\). (5 točk)",
    r"4.1. \(A = 2\), \(C = 3\) &nbsp; 4.2. \(\left(-\dfrac{\pi}{6} + 2k\pi, 2\right)\) in \(\left(\dfrac{7\pi}{6} + 2k\pi, 2\right)\), \(k \in \mathbb{Z}\)",
    [
        "## 4.1",
        ("C = " + U("M + m", "2") + " = 3,  |A| = " + U("M − m", "2") + " = 2", "Graf niha okoli C z amplitudo |A|."),
        ("!A = 2,  C = 3", "f(π/2) = A + C = 5, zato je A pozitiven."),
        "## 4.2",
        ("−2 sin x + 1 = 2  ⇒  sin x = −" + U("1", "2"), ""),
        ("x = −" + U("π", "6") + " + 2kπ  ali  x = " + U("7π", "6") + " + 2kπ", "Na enotski krožnici ima sinus vrednost −1/2 v 4. in 3. kvadrantu."),
        ("!T(−" + U("π", "6") + " + 2kπ, 2),  T(" + U("7π", "6") + " + 2kπ, 2),  k ∈ ℤ", ""),
    ],
    snov=FUN + "kotne_razlaga.html",
)

p2b5 = naloga(
    "B5", "vektorji_ravnina_prostor", 7,
    r"V koordinatnem sistemu imamo točki \(A(5, 1)\) in \(B(2, 3)\). Zapišite vektor \(\overrightarrow{AB}\) s koordinatama (komponentama). "
    r"Izračunajte koordinati točke \(C\) na simetrali lihih kvadrantov, da bo veljalo \(\overrightarrow{AB} \perp \overrightarrow{AC}\).",
    r"\(\overrightarrow{AB} = (-3, 2)\), \(C(13, 13)\)",
    [
        ("!AB = (2 − 5, 3 − 1) = (−3, 2)", "Vektor AB = r_B − r_A."),
        ("C(x, x),  AC = (x − 5, x − 1)", "Na simetrali lihih kvadrantov (y = x) imata točki enaki koordinati."),
        ("AB · AC = −3(x − 5) + 2(x − 1) = 0", "Pravokotna vektorja imata skalarni produkt 0."),
        ("−x + 13 = 0  ⇒  x = 13", ""),
        ("!C(13, 13)", ""),
    ],
)


def _geom_tocke(X, Y):
    return "".join(tocka(X, Y, n, -(-1.5) ** (n - 1)) for n in range(1, 6))


p2b6 = naloga(
    "B6", "zaporedja_vrste", 8,
    r"V koordinatnem sistemu je narisan graf neskončnega geometrijskega zaporedja s splošnim členom \(a_n\) (prvih pet členov)."
    + mreza((-1, 7), (-6, 5), _geom_tocke, sirina=260)
    + r"Zapišite prva dva člena zaporedja. Izračunajte peti člen zaporedja. Izračunajte najmanjše naravno število \(n\), za katerega je vsota "
    r"\(S_n = a_1 + a_2 + \ldots + a_n\) večja od 500000.",
    r"\(a_1 = -1\), \(a_2 = \dfrac{3}{2}\), \(a_5 = -\dfrac{81}{16}\), \(n = 36\)",
    [
        ("!a<sub>1</sub> = −1,  a<sub>2</sub> = " + U("3", "2"), "Odčitamo s slike."),
        ("q = " + U("a<sub>2</sub>", "a<sub>1</sub>") + " = −" + U("3", "2"), ""),
        ("!a<sub>5</sub> = a<sub>1</sub>q<sup>4</sup> = −" + U("81", "16") + " = −5,0625", "aₙ = a₁qⁿ⁻¹."),
        ("S<sub>n</sub> = a<sub>1</sub>" + U("q<sup>n</sup> − 1", "q − 1") + " = " + U("2", "5") + "((−" + U("3", "2") + ")<sup>n</sup> − 1) > 500000", "Vsota prvih n členov geometrijskega zaporedja."),
        ("(−" + U("3", "2") + ")<sup>n</sup> > 1250001", "Pri lihem n je leva stran negativna, zato mora biti n sod."),
        ("n > " + U("log 1250001", "log 1,5") + " ≈ 34,62", "Logaritmiramo (3/2)ⁿ > 1250001."),
        ("!n = 36", "Najmanjše sodo naravno število, večje od 34,62."),
    ],
)


# ------------------------------------------------------------------- C) višja raven, pola 2
def _pogledi():
    u = 19
    siva = 'fill="currentColor" fill-opacity="0.15" stroke="currentColor" stroke-width="1.6"'
    d = []

    def mrezica(px, py, nx, ny, smer=1):
        for i in range(nx + 1):
            x = px + smer * i * u
            d.append(f'<line x1="{x}" y1="{py}" x2="{x}" y2="{py - ny * u}" stroke="currentColor" stroke-opacity="0.12"/>')
        for j in range(ny + 1):
            d.append(f'<line x1="{px}" y1="{py - j * u}" x2="{px + smer * nx * u}" y2="{py - j * u}" stroke="currentColor" stroke-opacity="0.12"/>')
        d.append(f'<line x1="{px}" y1="{py}" x2="{px + smer * nx * u}" y2="{py}" stroke="currentColor" stroke-opacity="0.8"/>')
        d.append(f'<line x1="{px}" y1="{py}" x2="{px}" y2="{py - ny * u}" stroke="currentColor" stroke-opacity="0.8"/>')

    def t(x, y, s, sz=12, it=True):
        d.append(f'<text x="{x}" y="{y}" font-size="{sz}" {"font-style=\"italic\" " if it else ""}fill="currentColor">{s}</text>')

    def pika(x, y):
        d.append(f'<circle cx="{x}" cy="{y}" r="3" fill="currentColor"/>')

    # slika 2: od strani (x, z)
    ox, oz = 30, 190
    P = lambda x, z: (ox + x * u, oz - z * u)
    mrezica(ox, oz, 9, 8)
    d.append(f'<rect x="{P(1, 6)[0]}" y="{P(1, 6)[1]}" width="{7 * u}" height="{5 * u}" {siva}/>')
    d.append(f'<rect x="{P(1, 7)[0]}" y="{P(1, 7)[1]}" width="{3 * u}" height="{u}" {siva}/>')
    d.append(f'<line x1="{P(1, 4)[0]}" y1="{P(1, 4)[1]}" x2="{P(8, 4)[0]}" y2="{P(8, 4)[1]}" stroke="currentColor" stroke-width="1.6"/>')
    for (x, z), s, dx, dy in [((2.5, 7), "A", -4, -6), ((4, 4), "B", -4, -7), ((1, 6), "C", -14, -4)]:
        pika(*P(x, z))
        t(P(x, z)[0] + dx, P(x, z)[1] + dy, s)
    t(ox - 12, oz + 14, "0", 11, False); t(P(1, 0)[0] - 3, oz + 14, "1", 11, False); t(ox - 12, P(0, 1)[1] + 4, "1", 11, False)
    t(P(9, 0)[0] - 8, oz + 14, "x"); t(ox - 14, P(0, 8)[1] + 8, "z")
    t(ox + 30, oz + 32, "Slika 2: skica od strani", 11, False)

    # slika 3: od spredaj (y, z), os y kaže v levo
    oy, oz3 = 440, 190
    F = lambda y, z: (oy - y * u, oz3 - z * u)
    mrezica(oy, oz3, 9, 8, -1)
    d.append(f'<rect x="{F(7, 7)[0]}" y="{F(7, 7)[1]}" width="{3 * u}" height="{6 * u}" {siva}/>')
    hisa = [F(4, 1), F(4, 4), F(2.5, 6), F(1, 4), F(1, 1)]
    d.append(f'<polygon points="{" ".join(f"{a},{b}" for a, b in hisa)}" {siva}/>')
    for (y, z), s, dx, dy in [((4, 7), "A", -4, -6), ((5.5, 6), "C", -16, -2)]:
        pika(*F(y, z))
        t(F(y, z)[0] + dx, F(y, z)[1] + dy, s)
    t(F(6.6, 1)[0], F(6.6, 1)[1] - 6, "silos", 10, False)
    t(F(3.8, 1)[0], F(3.8, 1)[1] - 6, "poslopje", 10, False)
    t(F(3.2, 6.8)[0], F(3.2, 6.8)[1], "sleme", 10, False)
    t(oy + 4, oz3 + 14, "0", 11, False); t(F(1, 0)[0] - 3, oz3 + 14, "1", 11, False); t(oy + 4, F(0, 1)[1] + 4, "1", 11, False)
    t(F(9, 0)[0] + 2, oz3 + 14, "y"); t(oy + 4, F(0, 8)[1] + 8, "z")
    t(F(8.5, 0)[0], oz3 + 32, "Slika 3: skica od spredaj", 11, False)

    # slika 1: z vrha (x, y)
    ox1, oy1 = 30, 420
    T = lambda x, y: (ox1 + x * u, oy1 - y * u)
    mrezica(ox1, oy1, 9, 8)
    d.append(f'<rect x="{T(1, 4)[0]}" y="{T(1, 4)[1]}" width="{7 * u}" height="{3 * u}" {siva}/>')
    d.append(f'<line x1="{T(1, 2.5)[0]}" y1="{T(1, 2.5)[1]}" x2="{T(8, 2.5)[0]}" y2="{T(8, 2.5)[1]}" stroke="currentColor" stroke-width="1.6"/>')
    d.append(f'<circle cx="{T(2.5, 5.5)[0]}" cy="{T(2.5, 5.5)[1]}" r="{1.5 * u}" fill="none" stroke="currentColor" stroke-width="1.6"/>')
    for (x, y), s, dx, dy in [((2.5, 4), "A", -4, -6), ((4, 1), "B", -4, -6)]:
        pika(*T(x, y))
        t(T(x, y)[0] + dx, T(x, y)[1] + dy, s)
    t(ox1 - 12, oy1 + 14, "0", 11, False); t(T(1, 0)[0] - 3, oy1 + 14, "1", 11, False); t(ox1 - 12, T(0, 1)[1] + 4, "1", 11, False)
    t(T(9, 0)[0] - 8, oy1 + 14, "x"); t(ox1 - 14, T(0, 8)[1] + 8, "y")
    t(ox1 + 30, oy1 + 32, "Slika 1: skica z vrha", 11, False)
    return svg(470, 460, "".join(d), "Skice gospodarskega poslopja s silosom od strani, od spredaj in z vrha")


vr2c1 = naloga(
    "C1", "vektorji_ravnina_prostor,geometrijski_liki_telesa", 10,
    r"Matjaž je domače gospodarsko poslopje in silos brez strehe slikal s fotoaparatom na dronu z vrha, nato pa še od spredaj in od strani. "
    r"Na podlagi pridobljenih slik je naredil skico modela gospodarskega poslopja s silosom v treh ravninskih koordinatnih sistemih, in sicer skico z vrha "
    r"(ravnina \(xy\) – slika 1), od spredaj (ravnina \(yz\) – slika 3) in od strani (ravnina \(xz\) – slika 2). (Slike so narisane na novo; "
    r"en kvadratek meri pol enote.)" + _pogledi()
    + r"1.1. Zapišite koordinate točk \(B\) in \(C\), če veste, da ima točka \(A\) koordinate \(A\left(\dfrac{5}{2}, 4, 7\right)\). (2 točki)"
    r"<br>1.2. Matjaž mora zaradi dezinfekcije prebeliti notranjost silosa. Izračunajte površino notranjih sten in tal silosa. Zunanje mere silosa razberite "
    r"iz podanih skic, njegove stene in tla pa so debeli 0,1. (3 točke)"
    r"<br>1.3. Izračunajte naklon strehe gospodarskega poslopja. (2 točki)"
    r"<br>1.4. Vrana poleti iz točke \(A\) na silosu v točko \(T\) na slemenu gospodarskega poslopja. Pri tem opravi pot "
    r"\(\overrightarrow{AT} = \vec{s} = \left(x_0, -\dfrac{3}{2}, -1\right)\). Kakšne vrednosti lahko zavzame prva koordinata (komponenta) \(x_0\) vektorja \(\vec{s}\)? (3 točke)",
    r"1.1. \(B(4, 1, 4)\), \(C\left(1, \dfrac{11}{2}, 6\right)\) &nbsp; 1.2. \(P = \dfrac{462\pi}{25} \approx 58{,}06\) &nbsp; "
    r"1.3. \(\alpha \approx 53{,}13° = 53°\,8'\) &nbsp; 1.4. \(x_0 \in \left[-\dfrac{3}{2}, \dfrac{11}{2}\right]\)",
    [
        "## 1.1",
        ("B: x = 4 (slika 2 in 1), y = 1 (slika 1), z = 4 (slika 2)", "Vsako koordinato odčitamo na skici, kjer je vidna; ena enota sta dva kvadratka."),
        ("!B(4, 1, 4)", ""),
        ("C: x = 1 (slika 2), y = " + U("11", "2") + " (slika 3), z = 6", ""),
        ("!C(1, " + U("11", "2") + ", 6)", ""),
        "## 1.2",
        ("zunaj: premer 3 (od x = 1 do x = 4), višina 6 (od z = 1 do z = 7)", "Silos je valj; mere odčitamo na sliki 1 in sliki 3."),
        ("znotraj: r = 1,5 − 0,1 = 1,4,  v = 6 − 0,1 = 5,9", "Stene zmanjšajo polmer, tla pa višino; strehe ni."),
        ("P = 2πrv + πr<sup>2</sup> = 2π · 1,4 · 5,9 + π · 1,4<sup>2</sup>", "Plašč in tla (krog)."),
        ("!P = " + U("462π", "25") + " ≈ 58,06", ""),
        "## 1.3",
        ("tan α = " + U("2", "1,5") + " = " + U("4", "3"), "Na sliki 3 se streha od kapi (z = 4) dvigne do slemena (z = 6) na vodoravni razdalji 1,5."),
        ("!α ≈ 53,13° = 53° 8′", ""),
        "## 1.4",
        ("T = A + s = (" + U("5", "2") + " + x<sub>0</sub>, " + U("5", "2") + ", 6)", "Krajevni vektor točke T je r_A + s."),
        ("sleme: y = " + U("5", "2") + ",  z = 6,  1 ≤ x ≤ 8", "Slemenu ustreza črta na sliki 1 (y = 2,5) in vrh na sliki 3 (z = 6)."),
        ("1 ≤ " + U("5", "2") + " + x<sub>0</sub> ≤ 8", ""),
        ("!x<sub>0</sub> ∈ [−" + U("3", "2") + ", " + U("11", "2") + "]", ""),
    ],
)

vr2c2 = naloga(
    "C2", "kombinatorika,verjetnostni_racun", 10,
    r"Mečemo nepošten starinski kovanec, ki z verjetnostjo 0,4 pokaže grb."
    r"<br>2.1. Kovanec vržemo šestkrat zapored. Kolikšni sta verjetnosti naslednjih dogodkov? \(A\): Natanko petkrat v šestih metih se pokaže grb. "
    r"\(B\): Vsaj dvakrat v šestih metih se pokaže grb. (4 točke)"
    r"<br>2.2. Peter in Rok izmenično mečeta ta kovanec. Začne Peter. Zmaga tisti, ki prvi vrže grb. Izračunajte verjetnosti dogodkov. "
    r"\(R_1\): Rok zmaga s svojim prvim metom. \(P_1\): Peter zmaga s svojim prvim metom. \(P_2\): Peter zmaga s svojim drugim metom. "
    r"\(P_3\): Peter zmaga s svojim tretjim metom. Kolikšna je verjetnost, da Peter (tekmovalec, ki meče prvi) zmaga v tej igri? (6 točk)",
    r"2.1. \(P(A) \approx 0{,}0369\), \(P(B) \approx 0{,}767\) &nbsp; 2.2. \(P(R_1) = 0{,}24\), \(P(P_1) = 0{,}4\), \(P(P_2) = 0{,}144\), "
    r"\(P(P_3) \approx 0{,}0518\); Peter zmaga z verjetnostjo \(\dfrac{5}{8} = 0{,}625\)",
    [
        "## 2.1",
        ("P(A) = (6 nad 5) · 0,4<sup>5</sup> · 0,6", "Bernoullijeva formula: n = 6, k = 5, p = 0,4."),
        ("!P(A) = " + U("576", "15625") + " ≈ 0,0369", ""),
        ("P(B) = 1 − 0,6<sup>6</sup> − 6 · 0,4 · 0,6<sup>5</sup>", "Nasprotni dogodek: grb se pokaže nič- ali enkrat."),
        ("!P(B) = " + U("2396", "3125") + " ≈ 0,767", ""),
        "## 2.2",
        ("!P(R<sub>1</sub>) = 0,6 · 0,4 = 0,24", "Peter prvič ne vrže grba, Rok ga vrže."),
        ("!P(P<sub>1</sub>) = 0,4", ""),
        ("!P(P<sub>2</sub>) = 0,6<sup>2</sup> · 0,4 = 0,144", "Pred Petrovim drugim metom sta bila dva neuspešna meta."),
        ("!P(P<sub>3</sub>) = 0,6<sup>4</sup> · 0,4 ≈ 0,0518", ""),
        ("P = 0,4 + 0,4 · 0,36 + 0,4 · 0,36<sup>2</sup> + …", "Peter zmaga v 1., 3., 5. … metu: neskončna geometrijska vrsta s q = 0,36."),
        ("!P = " + U("0,4", "1 − 0,36") + " = " + U("5", "8") + " = 0,625", ""),
    ],
)

# =================================================================== POLE
POLE = [
    ("osnovna", 1, [p1a1, p1a2, p1a3, p1a4, p1a5, p1a6, p1a7, p1a8, p1b1, p1b2, p1b3, p1b4, p1b5, p1b6]),
    ("osnovna", 2, [p2a1, p2a2, p2a3, p2a4, p2a5, p2a6, p2a7, p2a8, p2b1, p2b2, p2b3, p2b4, p2b5, p2b6]),
    ("visja", 1, [p1b1, p1b2, p1b3, p1b4, p1b5, p1b6, vr1c1, vr1c2]),
    ("visja", 2, [p2b1, p2b2, p2b3, p2b4, p2b5, p2b6, vr2c1, vr2c2]),
]
