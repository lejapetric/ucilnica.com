# Spomladanski rok 2023, prave pole RIC: M231-401-1-1, M231-401-1-2 (osnovna), M231-402-1-1, M231-402-1-2 (višja)
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M231-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, MEJA, SISTEM, naloga, tabela, mreza, krivulja, tocka, svg, MODRA, RDECA
from slike import poligon, krivulja_omejena, crta

LETO, ROK = 2023, "spomladanski"
FUN = "/views/matematika/snov/funkcije/"
S2 = K("2")
S3 = K("3")


def puscica(X, Y, x1, y1, x2, y2, barva="currentColor", napis="", dx=4, dy=-4):
    """Vektor kot daljica s puščico (narisano z dvema kratkima črtama)."""
    ax, ay, bx, by = X(x1), Y(y1), X(x2), Y(y2)
    kot = math.atan2(by - ay, bx - ax)
    k = 9
    p1 = (bx - k * math.cos(kot - 0.4), by - k * math.sin(kot - 0.4))
    p2 = (bx - k * math.cos(kot + 0.4), by - k * math.sin(kot + 0.4))
    s = (f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{barva}" stroke-width="2"/>'
         f'<polygon points="{bx:.1f},{by:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{barva}"/>')
    if napis:
        s += f'<text x="{bx + dx:.1f}" y="{by + dy:.1f}" font-size="13" font-weight="bold" font-style="italic" fill="{barva}">{napis}</text>'
    return s


# =================================================================== IZPITNA POLA 1 (brez računala)
p1a1 = naloga(
    "A1", "mnozice", 2,
    r"Dani sta množici \(\mathcal{A} = \{1, 2, 3\}\) in \(\mathcal{B} = \{3, 4, 6\}\). Z naštevanjem elementov zapišite množici \(\mathcal{A} \cup \mathcal{B}\) "
    r"in \(\mathcal{A} \cap \mathcal{B}\).",
    r"\(\mathcal{A} \cup \mathcal{B} = \{1, 2, 3, 4, 6\}\), \(\mathcal{A} \cap \mathcal{B} = \{3\}\)",
    [
        ("!A ∪ B = {1, 2, 3, 4, 6}", "Unija: elementi, ki so v vsaj eni množici."),
        ("!A ∩ B = {3}", "Presek: skupni elementi."),
    ],
)

p1a2 = naloga(
    "A2", "stevilske_mnozice", 3,
    r"Izračunajte \(\dfrac{1}{2 + \mathrm{i}}\) in rezultat zapišite v obliki \(a + b\mathrm{i}\), \(a, b \in \mathbb{R}\).",
    r"\(\dfrac{2}{5} - \dfrac{1}{5}\mathrm{i}\)",
    [
        (U("1", "2 + i") + " · " + U("2 − i", "2 − i") + " = " + U("2 − i", "4 − i<sup>2</sup>"), "Ulomek razširimo s konjugirano vrednostjo imenovalca."),
        ("!= " + U("2 − i", "5") + " = " + U("2", "5") + " − " + U("1", "5") + "i", "i² = −1."),
    ],
)

p1a3 = naloga(
    "A3", "algebrski_izrazi_enacbe_neenacbe", 2,
    r"Preoblikujte besedilo v matematični (algebrski) zapis: Od kvadrata vsote števil \(a\) in \(b\) odštejemo petkratnik kvadrata števila \(c\).",
    r"\((a + b)^2 - 5c^2\)",
    [
        ("kvadrat vsote: (a + b)<sup>2</sup>", ""),
        ("petkratnik kvadrata: 5c<sup>2</sup>", ""),
        ("!(a + b)<sup>2</sup> − 5c<sup>2</sup>", ""),
    ],
)

p1a4 = naloga(
    "A4", "potence_koreni", 3,
    r"Poenostavite ulomek \(\dfrac{3^{x+1} - 2 \cdot 3^x - 3^{x-1}}{4 \cdot 3^{x-1}}\).",
    r"\(\dfrac{1}{2}\)",
    [
        ("3<sup>x+1</sup> − 2 · 3<sup>x</sup> − 3<sup>x−1</sup> = 3<sup>x−1</sup>(3<sup>2</sup> − 2 · 3 − 1)", "Izpostavimo potenco z najmanjšim eksponentom."),
        ("= 3<sup>x−1</sup> · 2", ""),
        ("!" + U("2 · 3<sup>x−1</sup>", "4 · 3<sup>x−1</sup>") + " = " + U("1", "2"), "Krajšamo."),
    ],
)


def _lik(X, Y):
    pts = [(1, 0), (6, 0), (6, 2), (3, 4), (1, 2)]
    d = f'<polygon points="{" ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in pts)}" fill="currentColor" fill-opacity="0.2" stroke="currentColor" stroke-width="1.6"/>'
    for (x, y), t, dx, dy in zip(pts, "ABCDE", [-12, 4, 4, 4, -12], [-4, -4, -4, -6, -4]):
        d += tocka(X, Y, x, y, t, dx, dy)
    return d


p1a5 = naloga(
    "A5", "geometrijski_liki_telesa", 3,
    r"Izračunajte ploščino lika \(ABCDE\) na sliki." + mreza((-1, 7), (-1, 5), _lik, sirina=260),
    r"\(S = 15\)",
    [
        ("S<sub>ABCE</sub> = 5 · 2 = 10", "Lik razdelimo na pravokotnik ABCE in trikotnik ECD (A(1, 0), B(6, 0), C(6, 2), D(3, 4), E(1, 2))."),
        ("S<sub>CDE</sub> = " + U("5 · 2", "2") + " = 5", "Osnovnica EC = 5, višina iz D je 4 − 2 = 2."),
        ("!S = 15", ""),
    ],
)

p1a6 = naloga(
    "A6", "funkcije", 3,
    r"Izračunajte vrednost izraza \(8\left(\log_2 32 + 2^{-3}\right)\).",
    r"\(41\)",
    [
        ("log<sub>2</sub> 32 = 5,  2<sup>−3</sup> = " + U("1", "8"), "2⁵ = 32."),
        ("!8 · (5 + " + U("1", "8") + ") = 40 + 1 = 41", ""),
    ],
    snov=FUN + "logaritemska_razlaga.html",
)

p1a7 = naloga(
    "A7", "integralski_racun", 1,
    r"Izračunajte \(\displaystyle\int_0^1 f(x)\,\mathrm{d}x\), če je \(\displaystyle\int_0^5 f(x)\,\mathrm{d}x = 6\) in \(\displaystyle\int_1^5 f(x)\,\mathrm{d}x = 4\).",
    r"\(2\)",
    [
        ("!" + INT("1", "0") + " f dx = " + INT("5", "0") + " f dx − " + INT("5", "1") + " f dx = 6 − 4 = 2", "Aditivnost določenega integrala glede na meje."),
    ],
    snov="/views/matematika/snov/integralski_racun/integralski_racun_razlaga.html",
)

p1a8 = naloga(
    "A8", "stevilske_mnozice", 3,
    r"Rešite kvadratno enačbo \(x^2 + 2x + 2 = 0\) v kompleksnem.",
    r"\(x_1 = -1 + \mathrm{i}\), \(x_2 = -1 - \mathrm{i}\)",
    [
        ("D = 4 − 8 = −4", ""),
        ("x = " + U("−2 ± 2i", "2"), "√(−4) = 2i."),
        ("!x<sub>1</sub> = −1 + i,  x<sub>2</sub> = −1 − i", ""),
    ],
)


def _premici(X, Y):
    pts = [(0, -3), (0, 3), (3, -3)]
    return (f'<polygon points="{" ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in pts)}" fill="{MODRA}" fill-opacity="0.2" stroke="none"/>'
            + crta(X, Y, -2, -3, 6, -3, RDECA, False, 2) + krivulja(X, Y, lambda x: -2 * x + 3, -1, 4)
            + tocka(X, Y, 3, -3, "P(3, −3)", 4, 14) + tocka(X, Y, 0, 3, "3", 5, -4))


p1b1 = naloga(
    "B1", "funkcije", 6,
    r"Narišite premici z enačbama \(y = -3\) in \(y = -2x + 3\) ter izračunajte ploščino trikotnika, ki ga premici oklepata z ordinatno osjo.",
    r"\(S = 9\)",
    [
        ("@slika", mreza((-2, 6), (-5, 6), _premici, sirina=260)),
        (None, "y = −3 je vodoravna premica; y = −2x + 3 seka os y pri 3 in pada za 2 na enoto v desno."),
        ("−2x + 3 = −3  ⇒  x = 3,  P(3, −3)", "Presečišče premic."),
        ("osnovnica na osi y: 3 − (−3) = 6,  višina: 3", "Oglišča trikotnika so (0, 3), (0, −3) in P(3, −3)."),
        ("!S = " + U("6 · 3", "2") + " = 9", ""),
    ],
    snov=FUN + "linearna_razlaga.html",
)

p1b2 = naloga(
    "B2", "funkcije", 6,
    r"Izračunajte osnovo \(a\) logaritemske funkcije \(f(x) = \log_a x\), katere graf poteka skozi točko \(A\left(\dfrac{1}{8}, -\dfrac{3}{2}\right)\).",
    r"\(a = 4\)",
    [
        ("log<sub>a</sub> " + U("1", "8") + " = −" + U("3", "2"), "Koordinati točke vstavimo v predpis."),
        ("a<sup>−3/2</sup> = " + U("1", "8") + "  ⇒  a<sup>3/2</sup> = 8", "Definicija logaritma."),
        ("!a = 8<sup>2/3</sup> = 4", "Obe strani potenciramo na 2/3."),
    ],
    snov=FUN + "logaritemska_razlaga.html",
)


def _p1b3f(x):
    return (x * x - 2 * x - 3) / (x * x - 4)


def _p1b3(X, Y):
    return (crta(X, Y, -2, -6, -2, 6, RDECA, True, 1) + crta(X, Y, 2, -6, 2, 6, RDECA, True, 1) + crta(X, Y, -7, 1, 7, 1, RDECA, True, 1)
            + krivulja_omejena(X, Y, _p1b3f, -7, 7, -6, 6)
            + tocka(X, Y, -1, 0, "−1", -14, 14) + tocka(X, Y, 3, 0, "3", 2, 14) + tocka(X, Y, 0, 0.75, "¾", 4, -4))


p1b3 = naloga(
    "B3", "funkcije", 8,
    r"Izračunajte ničle, pole, začetno vrednost in asimptoto funkcije \(f(x) = \dfrac{x^2 - 2x - 3}{x^2 - 4}\) ter narišite njen graf. "
    r"(Opomba: pri reševanju naloge ni treba računati odvoda funkcije.)",
    r"ničli \(3\) in \(-1\), pola \(\pm 2\), \(f(0) = \dfrac{3}{4}\), asimptota \(y = 1\)",
    [
        ("x<sup>2</sup> − 2x − 3 = (x − 3)(x + 1)", ""),
        ("!ničli: x<sub>1</sub> = 3,  x<sub>2</sub> = −1", "Ničle števca."),
        ("!pola: x = 2,  x = −2", "Ničle imenovalca x² − 4 = (x − 2)(x + 2)."),
        ("!f(0) = " + U("−3", "−4") + " = " + U("3", "4"), "Začetna vrednost je presečišče z osjo y."),
        ("!asimptota: y = 1", "Števec in imenovalec imata enako stopnjo: kvocient vodilnih koeficientov 1/1."),
        ("@slika", mreza((-7, 7), (-6, 6), _p1b3, sirina=320)),
        (None, "Vsi ničli in pola so enostavni, zato funkcija v vsakem od njih spremeni predznak."),
    ],
    snov=FUN + "racionalna_razlaga.html",
)

p1b4 = naloga(
    "B4", "funkcije", 6,
    r"Naj bo \(\cos x = \dfrac{1}{3}\) in \(\dfrac{3\pi}{2} < x < 2\pi\). Izračunajte natančni vrednosti izrazov \(\sin x\) in \(\cos\left(x + \dfrac{\pi}{4}\right)\).",
    r"\(\sin x = -\dfrac{2\sqrt{2}}{3}\), \(\cos\left(x + \dfrac{\pi}{4}\right) = \dfrac{4 + \sqrt{2}}{6}\)",
    [
        ("sin<sup>2</sup> x = 1 − " + U("1", "9") + " = " + U("8", "9"), "sin²x + cos²x = 1."),
        ("!sin x = −" + U("2" + S2, "3"), "V 4. kvadrantu je sinus negativen."),
        ("cos(x + " + U("π", "4") + ") = cos x cos " + U("π", "4") + " − sin x sin " + U("π", "4"), "Adicijski izrek."),
        ("= " + U(S2, "2") + "(" + U("1", "3") + " + " + U("2" + S2, "3") + ")", "cos π/4 = sin π/4 = √2/2."),
        ("!= " + U(S2, "6") + " + " + U("4", "6") + " = " + U("4 + " + S2, "6"), ""),
    ],
    snov=FUN + "kotne_razlaga.html",
)

p1b5 = naloga(
    "B5", "funkcije", 7,
    r"Preverite, da je število \(-1\) dvojna ničla polinoma \(p(x) = 2x^4 + 7x^3 + 6x^2 - x - 2\). Poiščite še preostali dve ničli.",
    r"\(-1\) je dvojna ničla; \(x_3 = -2\), \(x_4 = \dfrac{1}{2}\)",
    [
        ("(x + 1)<sup>2</sup> = x<sup>2</sup> + 2x + 1", "Če je −1 dvojna ničla, je p deljiv z (x + 1)²."),
        ("p(x) : (x<sup>2</sup> + 2x + 1) = 2x<sup>2</sup> + 3x − 2,  ostanek 0", "Deljenje polinomov (ali dvakrat Hornerjev algoritem pri −1)."),
        ("!Ostanek je 0, zato je −1 dvojna ničla.", ""),
        ("2x<sup>2</sup> + 3x − 2 = (2x − 1)(x + 2) = 0", ""),
        ("!x<sub>3</sub> = −2,  x<sub>4</sub> = " + U("1", "2"), ""),
    ],
    snov=FUN + "polinomska_razlaga.html",
)


def _pravokotnik(X, Y):
    r = math.sqrt(2)
    return (f'<rect x="{X(0):.1f}" y="{Y(4):.1f}" width="{X(r) - X(0):.1f}" height="{Y(0) - Y(4):.1f}" fill="currentColor" fill-opacity="0.2" stroke="currentColor"/>'
            + krivulja(X, Y, lambda x: 6 - x * x, -2.7, 2.7) + tocka(X, Y, 0, 0, "O", -12, 14) + tocka(X, Y, r, 0, "A", 3, 14)
            + tocka(X, Y, r, 4, "T", 5, -4) + tocka(X, Y, 0, 4, "D", -12, -4))


p1b6 = naloga(
    "B6", "diferencialni_racun", 7,
    r"Točka \(T\) leži v prvem kvadrantu na grafu funkcije \(f(x) = 6 - x^2\) tako, da je ploščina pravokotnika \(OATD\) maksimalna. Glejte sliko. "
    r"Izračunajte ploščino pravokotnika \(OATD\)." + mreza((-3, 3), (-1, 7), _pravokotnik, sirina=230, oznake=False),
    r"\(S = 4\sqrt{2}\)",
    [
        ("S(x) = x · f(x) = 6x − x<sup>3</sup>,  0 < x < " + K("6"), "T(x, f(x)): stranici pravokotnika sta x in f(x)."),
        ("S′(x) = 6 − 3x<sup>2</sup> = 0  ⇒  x = " + S2, "Ekstrem: odvod je 0."),
        ("f(" + S2 + ") = 6 − 2 = 4", "S′ spremeni predznak iz + v −, zato je to maksimum."),
        ("!S = " + S2 + " · 4 = 4" + S2, ""),
    ],
)


# ------------------------------------------------------------------- C) višja raven, pola 1
def _sestkotnik(X, Y):
    pts = [(5 * math.cos(math.radians(60 * k)), 5 * math.sin(math.radians(60 * k))) for k in range(6)]
    d = f'<circle cx="{X(0):.1f}" cy="{Y(0):.1f}" r="{X(5) - X(0):.1f}" fill="none" stroke="currentColor" stroke-opacity="0.5"/>'
    d += f'<polygon points="{" ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in pts)}" fill="{MODRA}" fill-opacity="0.15" stroke="{MODRA}" stroke-width="2"/>'
    for k, (x, y) in enumerate(pts):
        d += tocka(X, Y, x, y, f"w{k + 1}".replace("w", "w<tspan font-size='8' dy='3'>") + "</tspan>", 5 if x >= 0 else -24, -4 if y >= 0 else 14)
    return d


def _presek(X, Y):
    return (f'<circle cx="{X(0):.1f}" cy="{Y(0):.1f}" r="{X(5) - X(0):.1f}" fill="none" stroke="{MODRA}" stroke-width="2"/>'
            + f'<circle cx="{X(1):.1f}" cy="{Y(1):.1f}" r="{X(5) - X(0):.1f}" fill="none" stroke="{RDECA}" stroke-width="2"/>'
            + tocka(X, Y, 4, -3, "4 − 3i", 5, 12) + tocka(X, Y, -3, 4, "−3 + 4i", -50, -6))


vr1c1 = naloga(
    "C1", "stevilske_mnozice", 11,
    r"V kompleksni ravnini je dana množica kompleksnih števil \(K = \{x + y\mathrm{i};\ x^2 + y^2 = 25;\ x, y \in \mathbb{R}\}\)."
    r"<br>1.1. Izračunajte oglišča pravilnega šestkotnika \(w_j\), \(1 \le j \le 6\), ki so elementi množice \(K\), če je \(w_1 = 5\). (3 točke)"
    r"<br>1.2. Izračunajte presek množic \(K\) in \(L\), kjer je \(L = \{z \in \mathbb{C};\ |z - 1 - \mathrm{i}| = 5\}\). (4 točke)"
    r"<br>1.3. Rešite enačbo \(2 + 5\mathrm{i} - |z| = (9 - z)\mathrm{i}\), kjer je \(z \in \mathbb{C}\). (4 točke)",
    r"1.1. \(5\), \(\dfrac{5}{2} \pm \dfrac{5\sqrt{3}}{2}\mathrm{i}\), \(-\dfrac{5}{2} \pm \dfrac{5\sqrt{3}}{2}\mathrm{i}\), \(-5\) &nbsp; "
    r"1.2. \(K \cap L = \{4 - 3\mathrm{i}, -3 + 4\mathrm{i}\}\) &nbsp; 1.3. \(z = 4 - 3\mathrm{i}\)",
    [
        "## 1.1",
        (None, "K je krožnica s središčem 0 in polmerom 5. Oglišča pravilnega šestkotnika so na njej razmaknjena za 60°."),
        ("w<sub>k</sub> = 5(cos 60°(k − 1) + i sin 60°(k − 1))", ""),
        ("!w<sub>1</sub> = 5,  w<sub>2</sub> = " + U("5", "2") + " + " + U("5" + S3, "2") + "i,  w<sub>3</sub> = −" + U("5", "2") + " + " + U("5" + S3, "2") + "i", "cos 60° = 1/2, sin 60° = √3/2."),
        ("!w<sub>4</sub> = −5,  w<sub>5</sub> = −" + U("5", "2") + " − " + U("5" + S3, "2") + "i,  w<sub>6</sub> = " + U("5", "2") + " − " + U("5" + S3, "2") + "i", ""),
        ("@slika", mreza((-6, 6), (-6, 6), _sestkotnik, sirina=280)),
        "## 1.2",
        ("L: (x − 1)<sup>2</sup> + (y − 1)<sup>2</sup> = 25", "L je krožnica s središčem 1 + i in polmerom 5."),
        ("x<sup>2</sup> + y<sup>2</sup> = 25  −  (x − 1)<sup>2</sup> − (y − 1)<sup>2</sup> = 25  ⇒  x + y = 1", "Odštejemo enačbi krožnic."),
        ("x<sup>2</sup> + (1 − x)<sup>2</sup> = 25  ⇒  x<sup>2</sup> − x − 12 = 0", ""),
        ("x = 4, y = −3  ali  x = −3, y = 4", ""),
        ("!K ∩ L = {4 − 3i, −3 + 4i}", ""),
        ("@slika", mreza((-6, 7), (-6, 7), _presek, sirina=280)),
        "## 1.3",
        ("z = x + iy:  (9 − x − iy)i = y + (9 − x)i", "i · (−iy) = y."),
        (SISTEM("2 − " + K("x<sup>2</sup> + y<sup>2</sup>") + " = y", "5 = 9 − x"), "Izenačimo realna in imaginarna dela."),
        ("x = 4,  " + K("16 + y<sup>2</sup>") + " = 2 − y  ⇒  16 + y<sup>2</sup> = 4 − 4y + y<sup>2</sup>", "Kvadriramo (pogoj 2 − y ≥ 0)."),
        ("y = −3", "Preizkus: 2 − 5 = −3 ✓."),
        ("!z = 4 − 3i", ""),
    ],
)

vr1c2 = naloga(
    "C2", "vektorji_ravnina_prostor", 9,
    r"Rešite naslednji neodvisni nalogi."
    r"<br>2.1. V prostoru \(\mathbb{R}^3\) so dani vektorji: \(\vec{a} = (3, -2, 1)\), \(\vec{b} = (-1, 3, 0)\), \(\vec{c} = (2, 0, 3)\) in \(\vec{d} = (2, -3, -6)\). "
    r"Izrazite vektor \(\vec{d}\) kot linearno kombinacijo vektorjev \(\vec{a}\), \(\vec{b}\) in \(\vec{c}\). (5 točk)"
    r"<br>2.2. Za katere vrednosti \(x\) je skalarni produkt vektorjev \(\vec{a} = (mx, -1, x)\) in \(\vec{b} = (m, m, -1)\) enak 1? Obravnavajte vse rešitve glede na "
    r"parameter \(m \in \mathbb{R}\). (4 točke)",
    r"2.1. \(\vec{d} = 3\vec{a} + \vec{b} - 3\vec{c}\) &nbsp; 2.2. za \(m \ne \pm 1\): \(x = \dfrac{1}{m - 1}\); za \(m = 1\) ni rešitve; za \(m = -1\) je vsak \(x \in \mathbb{R}\) rešitev",
    [
        "## 2.1",
        ("d = k a + m b + n c", ""),
        (SISTEM("3k − m + 2n = 2", "−2k + 3m = −3", "k + 3n = −6"), "Primerjamo komponente."),
        ("m = " + U("2k − 3", "3") + ",  n = " + U("−6 − k", "3"), "Iz 2. in 3. enačbe izrazimo m in n."),
        ("3k − " + U("2k − 3", "3") + " + " + U("2(−6 − k)", "3") + " = 2  ⇒  9k − 2k + 3 − 12 − 2k = 6  ⇒  k = 3", "Vstavimo v 1. enačbo in pomnožimo s 3."),
        ("m = 1,  n = −3", ""),
        ("!d = 3a + b − 3c", "Preizkus: (9 − 1 − 6, −6 + 3 + 0, 3 + 0 − 9) = (2, −3, −6)."),
        "## 2.2",
        ("a · b = m<sup>2</sup>x − m − x = 1", "Skalarni produkt po komponentah."),
        ("x(m<sup>2</sup> − 1) = m + 1", ""),
        ("!m ≠ ±1:  x = " + U("m + 1", "(m − 1)(m + 1)") + " = " + U("1", "m − 1"), ""),
        ("!m = 1:  0 = 2, ni rešitve", ""),
        ("!m = −1:  0 = 0, vsak x ∈ ℝ je rešitev", ""),
    ],
)

# =================================================================== IZPITNA POLA 2 (z računalom)
p2a1 = naloga(
    "A1", "zaporedja_vrste", 2,
    r"Dano je aritmetično zaporedje s splošnim členom \(a_n = 17n - 2023\), \(n \in \mathbb{N}\). Zapišite diferenco in izračunajte \(a_{100}\).",
    r"\(d = 17\), \(a_{100} = -323\)",
    [
        ("!d = 17", "Splošni člen aritmetičnega zaporedja je aₙ = dn + konstanta; d je koeficient pred n."),
        ("!a<sub>100</sub> = 1700 − 2023 = −323", ""),
    ],
)

p2a2 = naloga(
    "A2", "statistika", 3,
    r"Dijaki oddelkov 1A, 1B in 1C so ob isti uri pisali enako matematično pisno nalogo. Podatki o povprečnih ocenah in številu dijakov v oddelkih so zbrani v preglednici."
    + tabela(["Oddelek", "Povprečna ocena oddelka", "Število dijakov v oddelku"], [["1A", "2,8", "25"], ["1B", "3,3", "30"], ["1C", "3,5", "22"]])
    + r"Na desetinko natančno izračunajte povprečno oceno dijakov vseh treh oddelkov pri tej pisni nalogi.",
    r"\(\approx 3{,}2\)",
    [
        ("vsota ocen: 25 · 2,8 + 30 · 3,3 + 22 · 3,5 = 70 + 99 + 77 = 246", "Tehtano povprečje: povprečje oddelka pomnožimo s številom dijakov."),
        ("število dijakov: 25 + 30 + 22 = 77", ""),
        ("!x̄ = " + U("246", "77") + " ≈ 3,2", ""),
    ],
)


def _vektorja(z_resitvijo):
    def r(X, Y):
        s = puscica(X, Y, 0, 0, 3, 3, "currentColor", "a", -16, 4) + puscica(X, Y, 0, 0, -2, 1, "currentColor", "b", -4, -6)
        if z_resitvijo:
            s += puscica(X, Y, 0, 0, 1, 4, MODRA, "u", 4, 2) + puscica(X, Y, 0, 0, 5, -1, RDECA, "v", 2, 14)
        return s
    return mreza((-5, 6), (-6, 6), r, sirina=280)


p2a3 = naloga(
    "A3", "vektorji_ravnina_prostor", 2,
    r"Narišite vektorja \(\vec{u} = \vec{a} + \vec{b}\) in \(\vec{v} = -2\vec{b} + \dfrac{1}{3}\vec{a}\)." + _vektorja(False),
    r"\(\vec{u} = (1, 4)\), \(\vec{v} = (5, -1)\)",
    [
        ("a = (3, 3),  b = (−2, 1)", "Komponenti odčitamo s slike."),
        ("!u = a + b = (1, 4)", ""),
        ("!v = −2b + " + U("1", "3") + "a = (4, −2) + (1, 1) = (5, −1)", ""),
        ("@slika", _vektorja(True)),
    ],
)

p2a4 = naloga(
    "A4", "algebrski_izrazi_enacbe_neenacbe,funkcije", 3,
    r"Poenostavite izraze v prvem stolpcu preglednice in izberite rešitev v drugem stolpcu. Glejte rešeni primer v prvi vrstici."
    + tabela(["Izraz", "Rešitev"], [[r"\(2\cos^2 x - 2\sin^2 x\)", r"\(2\cos x\) / \(\boxed{2\cos 2x}\) / \(2\sin x\)"],
                                   [r"\(\dfrac{\sin 2x}{\sin x}\)", r"\(2\cos x\) / \(2\) / \(2\sin x\)"],
                                   [r"\(\dfrac{x - 2}{x^2 - 4}\)", r"\(x - 4\) / \(\dfrac{1}{x - 2}\) / \(\dfrac{1}{x + 2}\)"],
                                   [r"\(\dfrac{n!}{(n - 2)!}\)", r"\(\left(\dfrac{n}{n - 2}\right)!\) / \(n^2\) / \(n(n - 1)\)"]]),
    r"\(2\cos x\), \(\dfrac{1}{x + 2}\), \(n(n - 1)\)",
    [
        ("!" + U("sin 2x", "sin x") + " = " + U("2 sin x cos x", "sin x") + " = 2 cos x", "Sinus dvojnega kota."),
        ("!" + U("x − 2", "(x − 2)(x + 2)") + " = " + U("1", "x + 2"), "Razlika kvadratov v imenovalcu."),
        ("!" + U("n!", "(n − 2)!") + " = " + U("n(n − 1)(n − 2)!", "(n − 2)!") + " = n(n − 1)", ""),
    ],
)


def _parabola(X, Y):
    return krivulja(X, Y, lambda x: x * x - 2 * x - 3, -2.2, 4.2) + tocka(X, Y, -1, 0, "−1", -16, -4) + tocka(X, Y, 3, 0, "3", 4, -4) + tocka(X, Y, 0, -3, "−3", -18, 4) + tocka(X, Y, 1, -4, "", 0, 0)


p2a5 = naloga(
    "A5", "funkcije", 3,
    r"Parabola na sliki je graf kvadratne funkcije \(f(x) = ax^2 + bx + c\). Koeficienti funkcije so \(a = \square\), \(b = -2\), \(c = \square\). "
    r"Teme parabole je točka \(T(\square, \square)\)." + mreza((-3, 5), (-5, 5), _parabola, sirina=230),
    r"\(a = 1\), \(c = -3\), \(T(1, -4)\)",
    [
        ("!c = f(0) = −3", "Začetna vrednost: presečišče z osjo y."),
        ("f(x) = a(x + 1)(x − 3) = a(x<sup>2</sup> − 2x − 3)", "Ničli −1 in 3 odčitamo s slike."),
        ("!a = 1", "Ker je b = −2a = −2."),
        ("!T(1, −4)", "Abscisa temena je sredina ničel; f(1) = 1 − 2 − 3 = −4."),
    ],
    snov=FUN + "kvadratna_razlaga.html",
)

p2a6 = naloga(
    "A6", "kombinatorika", 2,
    r"Na koliko različnih načinov se lahko postavi v vrsto za kosilo 5 odraslih in 3 otroci, če naj stojijo otroci skupaj?",
    r"\(4320\)",
    [
        ("6! = 720", "Otroke združimo v en »blok«: razvrščamo 5 odraslih in blok, torej 6 enot."),
        ("3! = 6", "Otroci se znotraj bloka lahko razvrstijo na 3! načinov."),
        ("!6! · 3! = 4320", ""),
    ],
)

p2a7 = naloga(
    "A7", "geometrijski_liki_telesa", 3,
    r"Valj s prostornino \(V = 10\ \mathrm{dm}^3\) ima višino 9 cm. Koliko milimetrov meri polmer osnovne ploskve valja?",
    r"\(r \approx 188{,}1\) mm",
    [
        ("V = 10 dm<sup>3</sup> = 10 000 000 mm<sup>3</sup>,  v = 90 mm", "Pretvorimo v milimetre: 1 dm³ = 10⁶ mm³."),
        ("V = πr<sup>2</sup>v  ⇒  r = " + K(U("V", "πv")), ""),
        ("!r = " + K(U("10<sup>7</sup>", "90π")) + " ≈ 188,1 mm", ""),
    ],
)

p2a8 = naloga(
    "A8", "geometrija_ravnina_prostor", 2,
    r"Dan je trikotnik \(ABC\) s podatki \(c = 7\), \(a = 8\) in \(\beta = 60°\). Izračunajte ploščino trikotnika \(ABC\).",
    r"\(S = 14\sqrt{3} \approx 24{,}25\)",
    [
        ("S = " + U("ac sin β", "2"), "Kot β leži med stranicama a in c."),
        ("!S = " + U("8 · 7 · " + U(S3, "2"), "2") + " = 14" + S3 + " ≈ 24,25", ""),
    ],
)

p2b1 = naloga(
    "B1", "integralski_racun,diferencialni_racun", 8,
    r"V spodnji tabeli je v srednjem stolpcu zapisan predpis funkcije \(f\), v prvem stolpcu njen nedoločeni integral, v tretjem pa njen odvod. Dopolnite tabelo. "
    r"V prvi vrstici je zapisan primer."
    + tabela([r"\(\int f(x)\,\mathrm{d}x\)", r"\(f(x)\)", r"\(f'(x)\)"],
             [[r"\(\frac{1}{3}x^3 + C\)", r"\(x^2\)", r"\(2x\)"], ["", r"\(7x + 4\)", ""], ["", r"\(\sin x\)", ""], ["", r"\(\mathrm{e}^{5x}\)", ""], ["", r"\(\dfrac{1}{x}\)", ""]]),
    r"\(\frac{7}{2}x^2 + 4x + C\), \(7\); \(-\cos x + C\), \(\cos x\); \(\frac{1}{5}\mathrm{e}^{5x} + C\), \(5\mathrm{e}^{5x}\); \(\ln|x| + C\), \(-\dfrac{1}{x^2}\)",
    [
        ("!7x + 4:  ∫ = " + U("7", "2") + "x<sup>2</sup> + 4x + C,  f′ = 7", ""),
        ("!sin x:  ∫ = −cos x + C,  f′ = cos x", ""),
        ("!e<sup>5x</sup>:  ∫ = " + U("1", "5") + "e<sup>5x</sup> + C,  f′ = 5e<sup>5x</sup>", "Pri odvajanju notranji odvod 5 pomnožimo, pri integriranju z njim delimo."),
        ("!" + U("1", "x") + ":  ∫ = ln|x| + C,  f′ = −" + U("1", "x<sup>2</sup>"), "1/x = x⁻¹, odvod −x⁻²."),
    ],
)

p2b2 = naloga(
    "B2", "stoznice", 7,
    r"Gorišči elipse sta v točkah \(F_1(-4, 0)\) in \(F_2(4, 0)\), eno izmed temen pa je v točki \(A(0, -3)\)."
    r"<br>2.1. Zapišite enačbo elipse. (5 točk)"
    r"<br>2.2. Zapišite enačbo krožnice s središčem v točki \(F_1\), ki poteka skozi točko \(A\). (2 točki)",
    r"2.1. \(\dfrac{x^2}{25} + \dfrac{y^2}{9} = 1\) &nbsp; 2.2. \((x + 4)^2 + y^2 = 25\)",
    [
        "## 2.1",
        ("e = 4,  b = 3", "Goriščna razdalja je oddaljenost gorišča od središča (0, 0); teme na osi y da malo polos."),
        ("a<sup>2</sup> = b<sup>2</sup> + e<sup>2</sup> = 9 + 16 = 25", ""),
        ("!" + U("x<sup>2</sup>", "25") + " + " + U("y<sup>2</sup>", "9") + " = 1", ""),
        "## 2.2",
        ("r = |F<sub>1</sub>A| = " + K("4<sup>2</sup> + 3<sup>2</sup>") + " = 5", "Opomba: |F₁A| = a velja za vsako elipso."),
        ("!(x + 4)<sup>2</sup> + y<sup>2</sup> = 25", ""),
    ],
)

p2b3 = naloga(
    "B3", "algebrski_izrazi_enacbe_neenacbe", 6,
    r"Pred dvema letoma je bila mama petkrat starejša od sina, čez osem let pa bo mamina starost \(\dfrac{5}{2}\) starosti sina. Kolikšni sta starosti mame in sina danes? "
    r"Zapišite odgovor.",
    r"Mama je stara 32 let, sin pa 8 let.",
    [
        (SISTEM("x − 2 = 5(y − 2)", "x + 8 = " + U("5", "2") + "(y + 8)"), "x je današnja starost mame, y sina."),
        ("x = 5y − 8", "Iz prve enačbe."),
        ("5y − 8 + 8 = " + U("5", "2") + "y + 20  ⇒  " + U("5", "2") + "y = 20", ""),
        ("y = 8,  x = 32", ""),
        ("!Mama je danes stara 32 let, sin pa 8 let.", ""),
    ],
)

p2b4 = naloga(
    "B4", "kombinatorika,verjetnostni_racun", 5,
    r"V razredu z 28 dijaki je 20 deklet in 8 fantov."
    r"<br>4.1. V ponedeljek bo profesor naključno izbral enega od njih in ocenil njegovo znanje. Izračunajte verjetnost, da bo izbrani dijak fant. (2 točki)"
    r"<br>4.2. V sredo bosta naključno izbrana dva. Izračunajte verjetnost, da bosta to dekleti. (3 točke)",
    r"4.1. \(\dfrac{2}{7} \approx 0{,}286\) &nbsp; 4.2. \(\dfrac{95}{189} \approx 0{,}503\)",
    [
        "## 4.1",
        ("!P = " + U("8", "28") + " = " + U("2", "7") + " ≈ 0,286", ""),
        "## 4.2",
        ("vsi izidi: (28 nad 2) = 378,  ugodni: (20 nad 2) = 190", "Izbiramo dva dijaka hkrati: kombinacije."),
        ("!P = " + U("190", "378") + " = " + U("95", "189") + " ≈ 0,503", ""),
    ],
)

p2b5 = naloga(
    "B5", "zaporedja_vrste", 7,
    r"V geometrijskem zaporedju s količnikom 2 je vsota prvih dvanajstih členov enaka 28665. Zapišite splošni člen tega zaporedja. Koliko členov zaporedja je manjših "
    r"od 3829? Zapišite odgovor.",
    r"\(a_n = 7 \cdot 2^{n-1}\); manjših od 3829 je prvih 10 členov.",
    [
        ("S<sub>12</sub> = a<sub>1</sub> · " + U("2<sup>12</sup> − 1", "2 − 1") + " = 4095a<sub>1</sub> = 28665", "Vsota prvih n členov geometrijskega zaporedja."),
        ("a<sub>1</sub> = 7", ""),
        ("!a<sub>n</sub> = 7 · 2<sup>n−1</sup>", ""),
        ("7 · 2<sup>n−1</sup> < 3829  ⇒  2<sup>n−1</sup> < 547", ""),
        ("n − 1 < " + U("log 547", "log 2") + " ≈ 9,095  ⇒  n ≤ 10", "2⁹ = 512 < 547 < 1024 = 2¹⁰."),
        ("!Prvih 10 členov zaporedja je manjših od 3829.", ""),
    ],
)


def _stolp():
    d = ['<polygon points="60,250 66,250 64,150 63,30 62,150" fill="currentColor" fill-opacity="0.3"/>',
         '<line x1="63" y1="250" x2="63" y2="22" stroke="currentColor" stroke-width="1.5"/>',
         '<line x1="63" y1="250" x2="330" y2="250" stroke="currentColor" stroke-width="1.5"/>',
         '<line x1="330" y1="250" x2="63" y2="102" stroke="currentColor" stroke-width="1.5"/>',
         '<line x1="330" y1="250" x2="63" y2="22" stroke="currentColor" stroke-width="1.5"/>']
    for x, y, t, dx, dy in [(63, 250, "A", -14, 14), (330, 250, "B", 4, 14), (63, 102, "C", -16, 4), (63, 22, "D", -16, 0)]:
        d.append(f'<circle cx="{x}" cy="{y}" r="3" fill="currentColor"/><text x="{x + dx}" y="{y + dy}" font-size="13" font-style="italic" fill="currentColor">{t}</text>')
    return svg(350, 270, "".join(d), "Stolp CN Tower")


p2b6 = naloga(
    "B6", "geometrija_ravnina_prostor", 7,
    r"Slika prikazuje stolp CN Tower v Torontu. (Slika je poenostavljena.)" + _stolp()
    + r"Vrhnji del stolpa meri \(|CD| = 224{,}5\) m. Stolp opazujemo iz točke \(B\), ki leži v ravnini nožišča stolpa tako, da je kot \(\angle ABC = 29°\), "
    r"kot \(\angle ABD\) pa 43°. Izračunajte višino stolpa. Rezultat zapišite na desetinko metra natančno.",
    r"\(|AD| \approx 553{,}5\) m",
    [
        ("y = |AB|,  x = |AC|", ""),
        ("tan 29° = " + U("x", "y") + ",  tan 43° = " + U("x + 224,5", "y"), "Pravokotna trikotnika ABC in ABD."),
        ("y(tan 43° − tan 29°) = 224,5  ⇒  y = " + U("224,5", "tan 43° − tan 29°") + " ≈ 593,59 m", "Odštejemo enačbi, pomnoženi z y."),
        ("!|AD| = y · tan 43° ≈ 553,5 m", ""),
    ],
)


# ------------------------------------------------------------------- C) višja raven, pola 2
def _arctan(X, Y):
    p = math.pi / 2
    return (crta(X, Y, -7, p, 7, p, RDECA, True, 1) + crta(X, Y, -7, -p, 7, -p, RDECA, True, 1)
            + krivulja(X, Y, math.atan, -7, 7) + f'<text x="{X(-6.5):.1f}" y="{Y(p) - 4:.1f}" font-size="11" fill="currentColor">π/2</text>'
            + f'<text x="{X(-6.5):.1f}" y="{Y(-p) + 13:.1f}" font-size="11" fill="currentColor">−π/2</text>')


vr2c1 = naloga(
    "C1", "funkcije,diferencialni_racun,integralski_racun", 10,
    r"Dani sta funkciji \(f\) in \(g\) s predpisoma \(f(x) = \dfrac{\sin x}{\cos x - 1}\) in \(g(x) = \arctan x\)."
    r"<br>1.1. Narišite graf funkcije \(g\). (2 točki)"
    r"<br>1.2. Dokažite, da je odvod funkcije \(h(x) = g(f(x))\) konstanta. (4 točke)"
    r"<br>1.3. Z metodo »per partes« izračunajte \(\displaystyle\int g(x)\,\mathrm{d}x\). Zapišite natančno vrednost določenega integrala \(\displaystyle\int_0^1 g(x)\,\mathrm{d}x\). (4 točke)",
    r"1.1. graf z ničlo 0 in vodoravnima asimptotama \(y = \pm\dfrac{\pi}{2}\) &nbsp; 1.2. \(h'(x) = \dfrac{1}{2}\) &nbsp; "
    r"1.3. \(x \arctan x - \dfrac{1}{2}\ln(1 + x^2) + C\); \(\dfrac{\pi}{4} - \dfrac{1}{2}\ln 2\)",
    [
        "## 1.1",
        ("@slika", mreza((-7, 7), (-2.5, 2.5), _arctan, sirina=360)),
        (None, "arctan je naraščajoča liha funkcija z ničlo 0, Z = (−π/2, π/2) in vodoravnima asimptotama y = ±π/2."),
        "## 1.2",
        ("h(x) = arctan " + U("sin x", "cos x − 1"), ""),
        ("f′(x) = " + U("cos x(cos x − 1) + sin<sup>2</sup> x", "(cos x − 1)<sup>2</sup>") + " = " + U("1 − cos x", "(cos x − 1)<sup>2</sup>") + " = " + U("1", "1 − cos x"), "Odvod količnika; sin²x + cos²x = 1."),
        ("1 + f<sup>2</sup> = " + U("(cos x − 1)<sup>2</sup> + sin<sup>2</sup> x", "(cos x − 1)<sup>2</sup>") + " = " + U("2(1 − cos x)", "(1 − cos x)<sup>2</sup>"), ""),
        ("h′(x) = " + U("1", "1 + f<sup>2</sup>") + " · f′ = " + U("(1 − cos x)<sup>2</sup>", "2(1 − cos x)") + " · " + U("1", "1 − cos x"), "(arctan u)′ = u′/(1 + u²)."),
        ("!h′(x) = " + U("1", "2"), "Odvod je konstanta."),
        "## 1.3",
        ("u = arctan x,  dv = dx  ⇒  du = " + U("dx", "1 + x<sup>2</sup>") + ",  v = x", "Per partes: ∫u dv = uv − ∫v du."),
        ("∫ arctan x dx = x arctan x − ∫ " + U("x", "1 + x<sup>2</sup>") + " dx", ""),
        ("!= x arctan x − " + U("1", "2") + " ln(1 + x<sup>2</sup>) + C", "Nova spremenljivka t = 1 + x², dt = 2x dx."),
        ("!" + INT("1", "0") + " arctan x dx = " + U("π", "4") + " − " + U("1", "2") + " ln 2", "arctan 1 = π/4, ln 1 = 0."),
    ],
)

vr2c2 = naloga(
    "C2", "funkcije", 10,
    r"Funkciji \(f\) in \(g\) sta dani s predpisoma \(f(x) = \sqrt{5x + 1}\) in \(g(x) = \ln\left(-x^2 + x + 6\right)\)."
    r"<br>2.1. Določite definicijsko območje in zalogo vrednosti inverzne funkcije \(f^{-1}\) ter zapišite njen predpis. (3 točke)"
    r"<br>2.2. Rešite enačbo \((f(x))^2 = \mathrm{e}^{g(x)}\). (3 točke)"
    r"<br>2.3. Naj bo \(D_h = (-2, c)\), \(c > -2\), definicijsko območje funkcije \(h(x) = \ln\left(-x^2 + bx + 8\right)\), \(b \in \mathbb{R}\). Izračunajte \(b\) in \(c\). (4 točke)",
    r"2.1. \(D_{f^{-1}} = [0, \infty)\), \(Z_{f^{-1}} = \left[-\dfrac{1}{5}, \infty\right)\), \(f^{-1}(x) = \dfrac{x^2 - 1}{5}\) &nbsp; 2.2. \(x = 1\) &nbsp; "
    r"2.3. \(b = 2\), \(c = 4\)",
    [
        "## 2.1",
        ("D<sub>f</sub> = [−" + U("1", "5") + ", ∞),  Z<sub>f</sub> = [0, ∞)", "Koren je definiran za 5x + 1 ≥ 0."),
        ("!D<sub>f<sup>−1</sup></sub> = [0, ∞),  Z<sub>f<sup>−1</sup></sub> = [−" + U("1", "5") + ", ∞)", "Inverzna funkcija zamenja definicijsko območje in zalogo vrednosti."),
        ("y = " + K("5x + 1") + "  ⇒  y<sup>2</sup> = 5x + 1  ⇒  x = " + U("y<sup>2</sup> − 1", "5"), ""),
        ("!f<sup>−1</sup>(x) = " + U("x<sup>2</sup> − 1", "5") + ",  x ≥ 0", ""),
        "## 2.2",
        ("5x + 1 = −x<sup>2</sup> + x + 6", "e^(ln u) = u."),
        ("x<sup>2</sup> + 4x − 5 = 0  ⇒  x = 1 ali x = −5", ""),
        ("!x = 1", "x = −5 ni v definicijskem območju (5x + 1 < 0 in −x² + x + 6 < 0)."),
        "## 2.3",
        ("−x<sup>2</sup> + bx + 8 > 0 natanko za x ∈ (−2, c)", "Parabola je odprta navzdol: pozitivna je med ničlama, ki sta −2 in c."),
        ("−4 − 2b + 8 = 0  ⇒  b = 2", "−2 je ničla."),
        ("−x<sup>2</sup> + 2x + 8 = −(x − 4)(x + 2)", ""),
        ("!b = 2,  c = 4", ""),
    ],
    snov=FUN + "logaritemska_razlaga.html",
)

# =================================================================== POLE
POLE = [
    ("osnovna", 1, [p1a1, p1a2, p1a3, p1a4, p1a5, p1a6, p1a7, p1a8, p1b1, p1b2, p1b3, p1b4, p1b5, p1b6]),
    ("osnovna", 2, [p2a1, p2a2, p2a3, p2a4, p2a5, p2a6, p2a7, p2a8, p2b1, p2b2, p2b3, p2b4, p2b5, p2b6]),
    ("visja", 1, [p1b1, p1b2, p1b3, p1b4, p1b5, p1b6, vr1c1, vr1c2]),
    ("visja", 2, [p2b1, p2b2, p2b3, p2b4, p2b5, p2b6, vr2c1, vr2c2]),
]
