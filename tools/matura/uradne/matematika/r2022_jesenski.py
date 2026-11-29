# Jesenski rok 2022, prave pole RIC: M222-401-1-1, M222-401-1-2 (osnovna), M222-402-1-1, M222-402-1-2 (višja)
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M222-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, MEJA, SISTEM, naloga, tabela, mreza, krivulja, tocka, svg, MODRA, RDECA
from slike import trig_graf, krivulja_omejena, crta, lok

LETO, ROK = 2022, "jesenski"
FUN = "/views/matematika/snov/funkcije/"
S2 = K("2")
S3 = K("3")


def _presek(a, b, c, d):
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = a, b, c, d
    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
    return x1 + t * (x2 - x1), y1 + t * (y2 - y1)


def _kot(c, p1, p2, r=18):
    """Lok kota z vrhom c med poltrakoma proti p1 in p2 (koordinate slike, os y navzdol)."""
    a1 = math.degrees(math.atan2(c[1] - p1[1], p1[0] - c[0]))
    a2 = math.degrees(math.atan2(c[1] - p2[1], p2[0] - c[0]))
    if (a2 - a1) % 360 > 180:
        a1, a2 = a2, a1
    return lok(c[0], c[1], r, a1, a2)


def ravninska(crte, pike=(), napisi=(), koti=(), sirina=220, visina=200, ox=0, oy=0, krogi=(), opis="Slika k nalogi"):
    """Skica iz daljic v koordinatah slike; ox, oy premakneta vse točke."""
    P = lambda p: (p[0] - ox, p[1] - oy)
    d = []
    for cx, cy, r in krogi:
        d.append(f'<circle cx="{cx - ox}" cy="{cy - oy}" r="{r}" fill="none" stroke="currentColor" stroke-width="1.5"/>')
    for a, b in crte:
        a, b = P(a), P(b)
        d.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="currentColor" stroke-width="1.5"/>')
    for c, p1, p2, *r in koti:
        d.append(_kot(P(c), P(p1), P(p2), r[0] if r else 18))
    for p in pike:
        p = P(p)
        d.append(f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="2.5" fill="currentColor"/>')
    for x, y, t in napisi:
        d.append(f'<text x="{x - ox}" y="{y - oy}" font-size="12" font-style="italic" fill="currentColor">{t}</text>')
    return svg(sirina, visina, "".join(d), opis)


# =================================================================== IZPITNA POLA 1 (brez računala)
p1a1 = naloga(
    "A1", "funkcije", 2,
    r"Zapišite enačbo premice na sliki." + mreza((-4, 4), (-2, 4), lambda X, Y: krivulja(X, Y, lambda x: x + 2, -4, 2) + tocka(X, Y, -2, 0, "−2", -16, 14) + tocka(X, Y, 0, 2, "2", -12, -2), sirina=240),
    r"\(y = x + 2\)",
    [
        ("n = 2", "Premica seka os y pri 2."),
        ("k = " + U("2 − 0", "0 − (−2)") + " = 1", "Smerni koeficient iz točk (−2, 0) in (0, 2)."),
        ("!y = x + 2", ""),
    ],
    snov=FUN + "linearna_razlaga.html",
)

p1a2 = naloga(
    "A2", "geometrijski_liki_telesa", 2,
    r"Razmerje prostornin dveh kock je enako \(V_1 : V_2 = 1 : 2\). Dopolnite razmerje njunih robov \(a_1 : a_2 = 1 : \square\).",
    r"\(a_1 : a_2 = 1 : \sqrt[3]{2}\)",
    [
        (U("a<sub>1</sub><sup>3</sup>", "a<sub>2</sub><sup>3</sup>") + " = " + U("1", "2"), "V = a³."),
        ("!a<sub>1</sub> : a<sub>2</sub> = 1 : " + K("2", 3), "Korenimo s tretjim korenom."),
    ],
)

p1a3 = naloga(
    "A3", "funkcije", 2,
    r"Dana je eksponentna funkcija \(f\) s predpisom \(f(x) = a^x\). Izračunajte osnovo \(a\), če je \(f(-1{,}5) = \dfrac{1}{8}\).",
    r"\(a = 4\)",
    [
        ("a<sup>−3/2</sup> = " + U("1", "8") + "  ⇒  a<sup>3/2</sup> = 8", ""),
        ("!a = 8<sup>2/3</sup> = 4", ""),
    ],
    snov=FUN + "eksponentna_razlaga.html",
)

p1a4 = naloga(
    "A4", "stoznice", 3,
    r"Izračunajte obseg kroga, ki ga omejuje krožnica z enačbo \(x^2 + y^2 - 2x + 2y = 7\). Rezultat naj bo točen.",
    r"\(o = 6\pi\)",
    [
        ("(x − 1)<sup>2</sup> + (y + 1)<sup>2</sup> = 7 + 1 + 1 = 9", "Dopolnimo do popolnih kvadratov."),
        ("r = 3", ""),
        ("!o = 2πr = 6π", ""),
    ],
)

p1a5 = naloga(
    "A5", "zaporedja_vrste", 3,
    r"Števila \(\dfrac{27}{4}\), 9 in 12 so trije zaporedni členi geometrijskega zaporedja. Izračunajte količnik in zapišite še naslednja dva člena.",
    r"\(q = \dfrac{4}{3}\); \(16\), \(\dfrac{64}{3}\)",
    [
        ("!q = " + U("12", "9") + " = " + U("4", "3"), ""),
        ("!12 · " + U("4", "3") + " = 16,  16 · " + U("4", "3") + " = " + U("64", "3"), ""),
    ],
)


def _p1a6(X, Y):
    return tocka(X, Y, 4, -2, "2z = 4 − 2i", -20, 14) + tocka(X, Y, 2, 1, "z̄ = 2 + i", 5, -4)


p1a6 = naloga(
    "A6", "stevilske_mnozice", 2,
    r"Naj bo \(z = 2 - \mathrm{i}\). Narišite \(2z\) in \(\bar{z}\).",
    r"\(2z = 4 - 2\mathrm{i}\), \(\bar{z} = 2 + \mathrm{i}\)",
    [
        ("2z = 4 − 2i,  z̄ = 2 + i", ""),
        ("@slika", mreza((-2, 6), (-3, 3), _p1a6, sirina=260)),
    ],
)

p1a7 = naloga(
    "A7", "stevilske_mnozice", 3,
    r"Vsota kompleksnih števil \(z\) in \(w\) je enaka \(4 + 2\mathrm{i}\). Razlika \(z - w = 2 + \mathrm{i}\). Izračunajte \(z\) in \(w\).",
    r"\(z = 3 + \dfrac{3}{2}\mathrm{i}\), \(w = 1 + \dfrac{1}{2}\mathrm{i}\)",
    [
        ("2z = (4 + 2i) + (2 + i) = 6 + 3i", "Seštejemo enačbi."),
        ("!z = 3 + " + U("3", "2") + "i", ""),
        ("!w = (4 + 2i) − z = 1 + " + U("1", "2") + "i", ""),
    ],
)

p1a8 = naloga(
    "A8", "diferencialni_racun", 3,
    r"Izračunajte odvod funkcije s predpisom \(f(x) = \dfrac{1}{4}(1 - x)^2 - \cos x\).",
    r"\(f'(x) = \dfrac{1}{2}(x - 1) + \sin x\)",
    [
        ("(" + U("1", "4") + "(1 − x)<sup>2</sup>)′ = " + U("1", "4") + " · 2(1 − x) · (−1)", "Odvod posredne funkcije."),
        ("(−cos x)′ = sin x", ""),
        ("!f′(x) = " + U("1", "2") + "(x − 1) + sin x", ""),
    ],
)

p1b1 = naloga(
    "B1", "stevilske_mnozice", 7,
    r"Dano je število 12345678900123456789001234567890012345678900. V spodnji preglednici ob vsaki trditvi obkrožite DA, če je trditev o danem številu resnična "
    r"(pravilna), ali NE, če je trditev neresnična (nepravilna)."
    + tabela(["Trditev", "DA / NE"], [[f"Število je deljivo {k}.", ""] for k in ["s 3", "s 4", "s 5", "s 6", "z 8", "z 9", "s 25"]]),
    "3: DA, 4: DA, 5: DA, 6: DA, 8: NE, 9: DA, 25: DA",
    [
        ("vsota števk: 4 · 45 = 180", "Število je štirikrat zapisan blok 1234567890 0; vsota števk bloka je 45."),
        ("!s 3: DA,  z 9: DA", "180 je deljivo s 3 in z 9."),
        ("!s 4: DA,  s 25: DA,  s 5: DA", "Zadnji dve števki sta 00."),
        ("!s 6: DA", "Število je sodo in deljivo s 3."),
        ("!z 8: NE", "Zadnje tri števke 900 niso deljive z 8."),
    ],
)

_F1 = dict(p=((195, 237), (362, 193)), q=((230, 360), (388, 316)), l1=((217, 203), (348, 350)), l2=((292, 203), (231, 372)))


def _vzporednici():
    p, q, l1, l2 = _F1["p"], _F1["q"], _F1["l1"], _F1["l2"]
    a, b = _presek(*l1, *p), _presek(*l1, *l2)
    c, e = _presek(*l1, *q), _presek(*l2, *q)
    return ravninska([p, q, l1, l2], koti=[(a, l1[0], p[1], 16), (b, l2[1], l1[1]), (c, l1[0], q[0]), (e, l2[0], q[1])],
                     napisi=[(196, 213, "63°"), (195, 255, "p"), (370, 316, "q"), (268, 288, "β"), (316, 330, "α"), (248, 344, "55°")],
                     sirina=210, visina=195, ox=185, oy=185, opis="Vzporedni premici p in q ter dve prečni premici")


def _osemkotnik():
    V = dict(E=(665, 230), D=(717, 243), C=(740, 282), B=(731, 330), A=(687, 357), H=(637, 347), G=(613, 305), F=(624, 256))
    zap = "ABCDEFGH"
    crte = [(V[zap[i]], V[zap[(i + 1) % 8]]) for i in range(8)] + [((567, 292), (690, 215))]
    nap = [(V[k][0] + dx, V[k][1] + dy, k) for k, (dx, dy) in zip(zap, [(-4, 16), (6, 6), (6, 4), (4, -6), (-4, -8), (-12, -6), (-14, 6), (-10, 10)])]
    return ravninska(crte, pike=list(V.values()), napisi=nap + [(632, 272, "γ"), (604, 276, "δ")],
                     koti=[(V["F"], V["G"], V["E"], 16), (V["F"], (567, 292), V["G"], 12)], sirina=200, visina=180, ox=555, oy=205, opis="Pravilni osemkotnik")


def _krog_ab():
    A, B, C, S = (215, 684), (358, 731), (256, 638), (285, 708)
    return ravninska([(A, C), (C, B), (A, B)], pike=[A, B, C, S], napisi=[(202, 688, "A"), (362, 738, "B"), (244, 632, "C"), (280, 724, "S"), (256, 660, "ε")],
                     koti=[(C, A, B, 16)], krogi=[(285, 708, 76)], sirina=180, visina=175, ox=195, oy=622, opis="Krožnica s premerom AB")


def _krog_ac():
    A, B, C, S = (608, 763), (712, 762), (712, 652), (660, 708)
    return ravninska([(A, C), (C, B), (S, B)], pike=[A, B, C, S], napisi=[(596, 774, "A"), (716, 776, "B"), (716, 646, "C"), (646, 704, "S"), (700, 676, "φ"), (650, 734, "ω"), (684, 734, "44°")],
                     koti=[(C, A, B, 20), (S, A, B, 16), (B, S, C, 20)], krogi=[(660, 708, 76)], sirina=180, visina=175, ox=575, oy=622, opis="Krožnica s premerom AC")


p1b2 = naloga(
    "B2", "geometrija_ravnina_prostor,geometrijski_liki_telesa", 7,
    r"Izračunajte neznane kote \(\alpha\), \(\beta\), \(\gamma\), \(\delta\), \(\varepsilon\), \(\varphi\) in \(\omega\) na spodnjih slikah."
    r"<br>Premici \(p\) in \(q\) na sliki sta vzporedni." + _vzporednici()
    + r"Lik \(ABCDEFGH\) na sliki je pravilni 8-kotnik." + _osemkotnik()
    + r"Krožnica na sliki ima središče \(S\) in premer \(AB\)." + _krog_ab()
    + r"Krožnica na sliki ima središče \(S\) in premer \(AC\)." + _krog_ac(),
    r"\(\alpha = 63°\), \(\beta = 62°\), \(\gamma = 135°\), \(\delta = 45°\), \(\varepsilon = 90°\), \(\varphi = 44°\), \(\omega = 88°\)",
    [
        ("!α = 63°", "Kota s kraki na vzporednih premicah p in q (istoležna kota)."),
        ("!β = 180° − 63° − 55° = 62°", "Vsota kotov v trikotniku."),
        ("!γ = " + U("(8 − 2) · 180°", "8") + " = 135°", "Notranji kot pravilnega n-kotnika: (n − 2) · 180°/n."),
        ("!δ = 180° − 135° = 45°", "Sokot notranjega kota."),
        ("!ε = 90°", "Talesov izrek: obodni kot nad premerom je pravi."),
        ("!φ = 44°", "|SB| = |SC| = r, zato je trikotnik SBC enakokrak in kota ob osnovnici BC sta enaka."),
        ("!ω = 2 · 44° = 88°", "Zunanji kot trikotnika SBC pri S je vsota nepriležnih notranjih kotov (ali: središčni kot je dvakratnik obodnega)."),
    ],
)


def _poligon_kosev(X, Y):
    pts = [(0, 0), (1, 9), (2, 15), (3, 12), (4, 6), (5, 18), (6, 0)]
    return f'<polyline points="{" ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in pts)}" fill="none" stroke="{MODRA}" stroke-width="2"/>' + "".join(tocka(X, Y, x, y, str(y) if 0 < x < 6 else "", -4, -6) for x, y in pts)


p1b3 = naloga(
    "B3", "statistika", 6,
    r"Marko in Žiga igrata košarko. Marko je odigral pet tekem, Žiga pa tri. Število košev, ki jih je na odigranih tekmah dosegel Marko, je prikazano s frekvenčnim "
    r"poligonom (na osi x so tekme, na osi y število košev):" + mreza((-0.5, 6.5), (-1, 19), _poligon_kosev, sirina=260, visina=300)
    + r"Število košev, ki jih je dosegel Žiga, pa je prikazano s tabelo:" + tabela(["Tekma", "Število košev"], [["1. tekma", r"\(x\)"], ["2. tekma", "9"], ["3. tekma", "17"]])
    + r"Koliko košev je dosegel Žiga na prvi tekmi, če sta imela oba enako povprečje na tekmo?",
    r"\(x = 10\)",
    [
        ("x̄<sub>Marko</sub> = " + U("9 + 15 + 12 + 6 + 18", "5") + " = " + U("60", "5") + " = 12", "Iz poligona preberemo koše na tekmah 1 do 5."),
        (U("x + 9 + 17", "3") + " = 12", ""),
        ("!x = 36 − 26 = 10", ""),
    ],
)


def _hiperbola(X, Y):
    e = math.sqrt(20)
    return (krivulja_omejena(X, Y, lambda x: 2 * math.sqrt(x * x / 16 - 1) if abs(x) >= 4 else None, -9, 9, -5, 5)
            + krivulja_omejena(X, Y, lambda x: -2 * math.sqrt(x * x / 16 - 1) if abs(x) >= 4 else None, -9, 9, -5, 5)
            + tocka(X, Y, -e, 0, "F₁", -6, -6) + tocka(X, Y, 4, 0, "B", -14, -6))


p1b4 = naloga(
    "B4", "stoznice", 8,
    r"Hiperbola na sliki ima gorišče v točki \(F_1(-\sqrt{20}, 0)\), teme pa v točki \(B(4, 0)\). Napišite enačbo hiperbole in enačbi njenih asimptot."
    + mreza((-9, 9), (-5, 5), _hiperbola, sirina=340),
    r"\(\dfrac{x^2}{16} - \dfrac{y^2}{4} = 1\), \(y = \pm\dfrac{1}{2}x\)",
    [
        ("e = " + K("20") + ",  a = 4", "Središče je v izhodišču; gorišča in temeni so na osi x."),
        ("b<sup>2</sup> = e<sup>2</sup> − a<sup>2</sup> = 20 − 16 = 4,  b = 2", "Pri hiperboli velja e² = a² + b²."),
        ("!" + U("x<sup>2</sup>", "16") + " − " + U("y<sup>2</sup>", "4") + " = 1", ""),
        ("!y = ±" + U("b", "a") + "x = ±" + U("1", "2") + "x", ""),
    ],
)


def _g(f, oznaka=""):
    return mreza((-3, 4), (-3, 4), lambda X, Y: krivulja_omejena(X, Y, f, -3, 4, -3, 4), sirina=130)


_FUNKCIJE = [lambda x: 2 * x + 1, lambda x: -x + 3, lambda x: x * x - 2, lambda x: (x - 2) ** 2 + 1, lambda x: 0.5 * (x - 2) ** 3 + 2, lambda x: x * (x + 1) * (x - 2)]
_ODVODI = {"A": lambda x: -1, "B": lambda x: 3 * x * x - 2 * x - 2, "C": lambda x: 2, "D": lambda x: 2 * x - 4, "E": lambda x: 1.5 * (x - 2) ** 2, "F": lambda x: 2 * x}

p1b5 = naloga(
    "B5", "funkcije,diferencialni_racun", 5,
    r"Spodaj so narisani grafi funkcij \(\mathbb{R} \to \mathbb{R}\). Za vsak graf funkcije v levem stolpcu izberite tisto črko iz desnega stolpca, pri kateri je narisan "
    r"graf pripadajočega odvoda. Glejte rešeni primer (prva vrstica: C). (Grafi so narisani na novo.)"
    + tabela(["Graf funkcije", "Črka", "", "Graf odvoda"],
             [[_g(f), "C" if i == 0 else "", k, _g(_ODVODI[k])] for i, (f, k) in enumerate(zip(_FUNKCIJE, "ABCDEF"))]),
    "2. A, 3. F, 4. D, 5. E, 6. B",
    [
        ("!padajoča premica → A", "Odvod linearne funkcije je konstanta, enaka smernemu koeficientu (negativna)."),
        ("!parabola s temenom na osi y → F", "Odvod kvadratne funkcije je linearna funkcija z ničlo v abscisi temena (tu x = 0)."),
        ("!parabola s temenom pri x = 2 → D", "Odvod ima ničlo pri x = 2 in je naraščajoča premica (parabola je odprta navzgor)."),
        ("!kubična funkcija z vodoravnim prevojem → E", "Funkcija nikjer ne pada, zato je odvod povsod ≥ 0; v stacionarni točki je 0: parabola, ki se dotika osi x."),
        ("!kubična funkcija z maksimumom in minimumom → B", "Odvod ima dve ničli (v ekstremih) in je med njima negativen: parabola, odprta navzgor."),
    ],
)

p1b6 = naloga(
    "B6", "funkcije,stevilske_mnozice", 7,
    r"Preverite, da je število 2 dvojna ničla polinoma \(p(x) = x^4 - 2x^3 + 6x^2 - 32x + 40\). Poiščite še preostali dve (kompleksni) rešitvi enačbe \(p(x) = 0\). "
    r"Nalogo rešite brez uporabe računala.",
    r"\(x_{3,4} = -1 \pm 3\mathrm{i}\)",
    [
        ("p(2) = 16 − 16 + 24 − 64 + 40 = 0", ""),
        ("p(x) : (x − 2)<sup>2</sup> = x<sup>2</sup> + 2x + 10,  ostanek 0", "Dvakrat Hornerjev algoritem pri 2 (ali deljenje z x² − 4x + 4)."),
        ("!2 je dvojna ničla.", ""),
        ("x<sup>2</sup> + 2x + 10 = 0  ⇒  x = " + U("−2 ± " + K("−36"), "2"), ""),
        ("!x<sub>3,4</sub> = −1 ± 3i", ""),
    ],
    snov=FUN + "polinomska_razlaga.html",
)

# ------------------------------------------------------------------- C) višja raven, pola 1
vr1c1 = naloga(
    "C1", "zaporedja_vrste,algebrski_izrazi_enacbe_neenacbe", 10,
    r"V množici celih števil rešite spodnje enačbe."
    r"<br>1.1. \(1 + n\Big(1 + n\big(1 + n(1 + n(1 + n))\big)\Big) = \dfrac{63}{n - 1}\) (4 točke)"
    r"<br>1.2. \(1 + 2 + 2^2 + 2^3 + 2^4 + \cdots + 2^n = 2^{n+1} + 32 - n\) (3 točke)"
    r"<br>1.3. \(111\,111\,111\,114^2 - 111\,111\,111\,112^2 = 4n\) (3 točke)",
    r"1.1. \(n = 2\), \(n = -2\) &nbsp; 1.2. \(n = 33\) &nbsp; 1.3. \(n = 111\,111\,111\,113\)",
    [
        "## 1.1",
        ("1 + n + n<sup>2</sup> + n<sup>3</sup> + n<sup>4</sup> + n<sup>5</sup> = " + U("n<sup>6</sup> − 1", "n − 1"), "Odpravimo oklepaje; vsota geometrijskega zaporedja s q = n (n ≠ 1)."),
        ("n<sup>6</sup> − 1 = 63  ⇒  n<sup>6</sup> = 64", ""),
        ("!n = 2,  n = −2", "Iščemo cela števila."),
        "## 1.2",
        ("1 + 2 + … + 2<sup>n</sup> = 2<sup>n+1</sup> − 1", "Vsota n + 1 členov geometrijskega zaporedja s q = 2."),
        ("2<sup>n+1</sup> − 1 = 2<sup>n+1</sup> + 32 − n", ""),
        ("!n = 33", ""),
        "## 1.3",
        ("a = 111 111 111 113:  (a + 1)<sup>2</sup> − (a − 1)<sup>2</sup> = 4a", "Razlika kvadratov."),
        ("!n = 111 111 111 113", ""),
    ],
)


def _koreni(X, Y):
    v = math.sqrt(3) / 2
    return (f'<circle cx="{X(0):.1f}" cy="{Y(0):.1f}" r="{X(1) - X(0):.1f}" fill="none" stroke="currentColor" stroke-opacity="0.5" stroke-dasharray="4 3"/>'
            + tocka(X, Y, -0.5, v, "z₁", -18, -4) + tocka(X, Y, -0.5, -v, "z₂", -18, 14) + tocka(X, Y, 1, 0, "z₃", 4, -6))


vr1c2 = naloga(
    "C2", "stevilske_mnozice", 10,
    r"Nalogo rešite brez uporabe računala. Dana je množica kompleksnih števil \(A = \{z_1, z_2, z_3\}\), \(z_1 = -\dfrac{1}{2} + \dfrac{\sqrt{3}\mathrm{i}}{2}\), "
    r"\(z_2 = -\dfrac{1}{2} - \dfrac{\sqrt{3}\mathrm{i}}{2}\) in \(z_3 = 1\)."
    r"<br>2.1. Skicirajte števila \(z_1\), \(z_2\) in \(z_3\) v kompleksni ravnini ter dokažite, da ležijo na isti krožnici s središčem \((0, 0)\). (4 točke)"
    r"<br>2.2. Preverite, da velja trditev: produkt poljubnih dveh elementov množice \(A\) je element množice \(A\). (4 točke)"
    r"<br>2.3. Naj bo \(B = \{z_1, z_2, z_3, -z_1, -z_2, -z_3\}\). Preverite, da velja \(z_1 + z_2 = -z_3\), \(z_2 + z_3 = -z_1\) in \(z_3 + z_1 = -z_2\). Ali velja "
    r"trditev: vsota poljubno mnogo sumandov, ki so vsi elementi množice \(B\), je tudi element množice \(B\)? Odgovor utemeljite. (2 točki)",
    r"2.1. \(|z_1| = |z_2| = |z_3| = 1\) &nbsp; 2.2. \(z_1z_2 = 1\), \(z_1^2 = z_2\), \(z_2^2 = z_1\), \(z \cdot z_3 = z\) &nbsp; 2.3. ne, npr. \(z_3 + z_3 = 2 \notin B\)",
    [
        "## 2.1",
        ("@slika", mreza((-2, 2), (-1.5, 1.5), _koreni, sirina=240, korak=0.5)),
        ("|z<sub>1</sub>| = |z<sub>2</sub>| = " + K(U("1", "4") + " + " + U("3", "4")) + " = 1,  |z<sub>3</sub>| = 1", ""),
        ("!Vsa tri števila so od izhodišča oddaljena 1, zato ležijo na enotski krožnici.", ""),
        "## 2.2",
        ("!z · z<sub>3</sub> = z ∈ A", "Množenje z 1."),
        ("!z<sub>1</sub>z<sub>2</sub> = (−" + U("1", "2") + ")<sup>2</sup> − (" + U(S3 + "i", "2") + ")<sup>2</sup> = " + U("1", "4") + " + " + U("3", "4") + " = 1 = z<sub>3</sub>", "Razlika kvadratov; i² = −1."),
        ("!z<sub>1</sub><sup>2</sup> = " + U("1", "4") + " − " + U(S3 + "i", "2") + " − " + U("3", "4") + " = z<sub>2</sub>,  z<sub>2</sub><sup>2</sup> = z<sub>1</sub>", ""),
        "## 2.3",
        ("z<sub>1</sub> + z<sub>2</sub> = −1 = −z<sub>3</sub>,  z<sub>2</sub> + z<sub>3</sub> = " + U("1", "2") + " − " + U(S3 + "i", "2") + " = −z<sub>1</sub>,  z<sub>3</sub> + z<sub>1</sub> = −z<sub>2</sub>", ""),
        ("!Ne velja: z<sub>3</sub> + z<sub>3</sub> = 2 ∉ B.", "Vsi elementi B imajo absolutno vrednost 1, |2| = 2."),
    ],
)


# =================================================================== IZPITNA POLA 2 (z računalom)
p2a1 = naloga(
    "A1", "mnozice", 2,
    r"Naj bo množica \(\mathcal{A} = \{1, 2, 3, 4, 5, 6, 7, 8, 9\}\), \(\mathcal{S}\) množica sodih števil in \(\mathcal{P}\) množica praštevil. Zapišite množici "
    r"\(\mathcal{C} = \mathcal{A} \setminus \mathcal{S}\) in \(\mathcal{D} = \mathcal{S} \cap \mathcal{P}\), tako da naštejete njune elemente.",
    r"\(\mathcal{C} = \{1, 3, 5, 7, 9\}\), \(\mathcal{D} = \{2\}\)",
    [
        ("!C = {1, 3, 5, 7, 9}", "Iz A odstranimo soda števila."),
        ("!D = {2}", "2 je edino sodo praštevilo."),
    ],
)

p2a2 = naloga(
    "A2", "geometrija_ravnina_prostor", 3,
    r"V pravokotnem trikotniku je ena od katet dvakrat daljša od druge katete. Izračunajte obseg pravokotnega trikotnika, če je dolžina krajše katete enaka 3.",
    r"\(o = 9 + 3\sqrt{5} \approx 15{,}71\)",
    [
        ("a = 3,  b = 6", ""),
        ("c = " + K("9 + 36") + " = 3" + K("5"), "Pitagorov izrek."),
        ("!o = 9 + 3" + K("5") + " ≈ 15,71", ""),
    ],
)


def _izsek():
    s = 160
    ox, oy = 30, 190
    a = 0.5
    bx, by = ox + s * math.cos(a), oy - s * math.sin(a)
    d = [f'<line x1="{ox - 10}" y1="{oy}" x2="{ox + s + 40}" y2="{oy}" stroke="currentColor" stroke-opacity="0.7"/>',
         f'<line x1="{ox}" y1="{oy + 10}" x2="{ox}" y2="{oy - s - 10}" stroke="currentColor" stroke-opacity="0.7"/>',
         f'<path d="M{ox + s},{oy} A{s},{s} 0 0 0 {bx:.1f},{by:.1f}" fill="none" stroke="currentColor" stroke-width="2"/>',
         f'<line x1="{ox}" y1="{oy}" x2="{bx:.1f}" y2="{by:.1f}" stroke="currentColor" stroke-width="2"/>',
         f'<line x1="{ox}" y1="{oy}" x2="{ox + s}" y2="{oy}" stroke="currentColor" stroke-width="2"/>',
         lok(ox, oy, 50, 0, math.degrees(a)),
         f'<circle cx="{ox}" cy="{oy}" r="3" fill="currentColor"/><circle cx="{ox + s}" cy="{oy}" r="3" fill="currentColor"/><circle cx="{bx:.1f}" cy="{by:.1f}" r="3" fill="currentColor"/>',
         f'<text x="{ox - 4}" y="{oy + 16}" font-size="12" fill="currentColor">O(0, 0)</text>',
         f'<text x="{ox + s - 4}" y="{oy + 16}" font-size="12" fill="currentColor">A(1, 0)</text>',
         f'<text x="{bx + 4:.1f}" y="{by - 4:.1f}" font-size="12" fill="currentColor">B</text>',
         f'<text x="{ox + 58}" y="{oy - 10}" font-size="12" font-style="italic" fill="currentColor">α</text>']
    return svg(250, 215, "".join(d), "Krožni izsek OAB")


p2a3 = naloga(
    "A3", "geometrijski_liki_telesa", 3,
    r"Velikost kota \(\alpha\) na sliki je pol radiana. Izračunajte obseg krožnega izseka \(OAB\). Nato zapišite velikost kota \(\alpha\) še v stopinjah in minutah." + _izsek(),
    r"\(o = 2{,}5\), \(\alpha \approx 28°\,39'\)",
    [
        ("l = r · α = 1 · 0,5 = 0,5", "Dolžina loka: polmer krat kot v radianih."),
        ("!o = 1 + 1 + 0,5 = 2,5", ""),
        ("!α = 0,5 · " + U("180°", "π") + " ≈ 28,648° ≈ 28° 39′", ""),
    ],
)

p2a4 = naloga(
    "A4", "stevilske_mnozice", 2,
    r"Če naravno število \(n\) delimo z 8, dobimo količnik 3 in ostanek 7. Izračunajte \(n\).",
    r"\(n = 31\)",
    [
        ("!n = 8 · 3 + 7 = 31", "Osnovni izrek o deljenju: n = k · d + o."),
    ],
)

p2a5 = naloga(
    "A5", "stevilske_mnozice", 2,
    r"Na šoli je 250 maturantov. Matematiko na višji ravni je izbralo 33 maturantov. Koliko odstotkov maturantov bo opravljalo maturitetni izpit na osnovni ravni?",
    r"\(86{,}8\) %",
    [
        ("250 − 33 = 217", ""),
        ("!" + U("217", "250") + " = 0,868 = 86,8 %", ""),
    ],
)

p2a6 = naloga(
    "A6", "funkcije", 3,
    r"Naj bo točka \(A\) presečišče premice z enačbo \(y = \dfrac{1}{2}x + 2021\) z ordinatno osjo, točka \(B\) pa presečišče te premice z abscisno osjo. "
    r"Izračunajte \(A\) in \(B\).",
    r"\(A(0, 2021)\), \(B(-4042, 0)\)",
    [
        ("!A(0, 2021)", "x = 0."),
        (U("1", "2") + "x + 2021 = 0  ⇒  x = −4042", "y = 0."),
        ("!B(−4042, 0)", ""),
    ],
    snov=FUN + "linearna_razlaga.html",
)

p2a7 = naloga(
    "A7", "geometrijski_liki_telesa", 3,
    r"Valj s prostornino \(100\ \mathrm{cm}^3\) ima za osnovno ploskev krog s polmerom 2 cm. Izračunajte višino valja. Rezultat zaokrožite na 3 decimalke.",
    r"\(v \approx 7{,}958\) cm",
    [
        ("V = πr<sup>2</sup>v  ⇒  v = " + U("100", "4π"), ""),
        ("!v ≈ 7,958 cm", ""),
    ],
)

p2a8 = naloga(
    "A8", "integralski_racun", 2,
    r"Izračunajte nedoločeni integral \(\displaystyle\int (x^2 - 2x)\,\mathrm{d}x\).",
    r"\(\dfrac{x^3}{3} - x^2 + C\)",
    [
        ("!∫ (x<sup>2</sup> − 2x) dx = " + U("x<sup>3</sup>", "3") + " − x<sup>2</sup> + C", ""),
    ],
    snov="/views/matematika/snov/integralski_racun/integralski_racun_razlaga.html",
)


def _p2b1(X, Y):
    return krivulja(X, Y, lambda x: -2 * x * x - 4 * x, -3.2, 1.2) + tocka(X, Y, -2, 0, "−2", -18, 14) + tocka(X, Y, 0, 0) + tocka(X, Y, -1, 2, "T(−1, 2)", 6, -4)


p2b1 = naloga(
    "B1", "funkcije,diferencialni_racun", 8,
    r"Dana je kvadratna funkcija \(f\) s predpisom \(f(x) = -2x^2 - 4x\). Izračunajte ničli funkcije \(f\), teme njenega grafa in graf narišite. Izračunajte smerni "
    r"koeficient tangente na graf funkcije \(f\) v točki \(A(2, y_0)\).",
    r"ničli \(0\) in \(-2\), \(T(-1, 2)\), \(k_t = -12\)",
    [
        ("−2x(x + 2) = 0", ""),
        ("!x<sub>1</sub> = 0,  x<sub>2</sub> = −2", ""),
        ("!T(−1, 2)", "p = −b/(2a) = −1; f(−1) = −2 + 4 = 2."),
        ("@slika", mreza((-4, 2), (-5, 3), _p2b1, sirina=220)),
        ("f′(x) = −4x − 4", ""),
        ("!k<sub>t</sub> = f′(2) = −12", "Smerni koeficient tangente je vrednost odvoda."),
    ],
    snov=FUN + "kvadratna_razlaga.html",
)

p2b2 = naloga(
    "B2", "algebrski_izrazi_enacbe_neenacbe", 7,
    r"Na tržnici smo kupili 6,8 kg jabolk najvišje kakovosti in 3,2 kg jabolk običajne kakovosti. Plačali smo 16,02 €. Jabolka najvišje kakovosti so za 10 % dražja od "
    r"jabolk običajne kakovosti. Koliko stane kilogram jabolk najvišje kakovosti in koliko kilogram jabolk običajne kakovosti? Zapišite odgovor.",
    r"običajna 1,50 €/kg, najvišja kakovost 1,65 €/kg",
    [
        ("x: cena običajnih,  y = 1,1x", ""),
        ("3,2x + 6,8 · 1,1x = 16,02", ""),
        ("10,68x = 16,02  ⇒  x = 1,5", ""),
        ("!Kilogram običajnih jabolk stane 1,50 €, kilogram jabolk najvišje kakovosti pa 1,65 €.", ""),
    ],
)

p2b3 = naloga(
    "B3", "vektorji_ravnina_prostor", 6,
    r"V prostoru sta dani točki \(A(1, 2, 3)\) in \(B(2, 3, 4)\) ter vektor \(\vec{c} = (1, -2, 1)\). Zapišite vektor \(\overrightarrow{AB}\) s koordinatami (komponentami). "
    r"Izračunajte točno dolžino vektorja \(\vec{c}\) in računsko dokažite, da sta vektorja \(\overrightarrow{AB}\) in \(\vec{c}\) pravokotna.",
    r"\(\overrightarrow{AB} = (1, 1, 1)\), \(|\vec{c}| = \sqrt{6}\), \(\overrightarrow{AB} \cdot \vec{c} = 0\)",
    [
        ("!AB = (2 − 1, 3 − 2, 4 − 3) = (1, 1, 1)", ""),
        ("!|c| = " + K("1 + 4 + 1") + " = " + K("6"), ""),
        ("!AB · c = 1 − 2 + 1 = 0, zato sta pravokotna.", ""),
    ],
)

p2b4 = naloga(
    "B4", "funkcije", 7,
    r"Dani sta funkciji \(f, g: \mathbb{R} \to \mathbb{R}\) s predpisoma \(f(x) = \sin(2x)\) in \(g(x) = \cos x\). V koordinatni sistem narišite graf funkcije \(f\). "
    r"Izračunajte abscise presečišč grafov funkcij \(f\) in \(g\).",
    r"\(x = \dfrac{\pi}{2} + k\pi\), \(x = \dfrac{\pi}{6} + 2k\pi\), \(x = \dfrac{5\pi}{6} + 2k\pi\), \(k \in \mathbb{Z}\)",
    [
        ("@slika", trig_graf([(lambda x: math.sin(2 * x), MODRA), (math.cos, RDECA)], (-3, 3), (-1.5, 1.5), sirina=420, visina=170)),
        (None, "Graf sin 2x (modro) ima periodo π in amplitudo 1. Rdeče je graf cos x."),
        ("2 sin x cos x = cos x  ⇒  cos x (2 sin x − 1) = 0", "Sinus dvojnega kota."),
        ("!cos x = 0:  x = " + U("π", "2") + " + kπ", ""),
        ("!sin x = " + U("1", "2") + ":  x = " + U("π", "6") + " + 2kπ,  x = " + U("5π", "6") + " + 2kπ,  k ∈ ℤ", ""),
    ],
    snov=FUN + "kotne_razlaga.html",
)

p2b5 = naloga(
    "B5", "zaporedja_vrste", 6,
    r"Dano je aritmetično zaporedje s splošnim členom \(a_n = 2n - 2\). Izračunajte vsoto \(\displaystyle\sum_{n=1}^{100} a_n = a_1 + a_2 + \ldots + a_{100}\). "
    r"Dokažite, da je zaporedje, ki je dano s splošnim členom \(b_n = 2^{a_n}\), geometrijsko.",
    r"\(9900\); \(\dfrac{b_{n+1}}{b_n} = 4\)",
    [
        ("a<sub>1</sub> = 0,  d = 2,  a<sub>100</sub> = 198", ""),
        ("!S<sub>100</sub> = " + U("100", "2") + "(0 + 198) = 9900", "Sₙ = n(a₁ + aₙ)/2."),
        (U("b<sub>n+1</sub>", "b<sub>n</sub>") + " = 2<sup>a<sub>n+1</sub> − a<sub>n</sub></sup> = 2<sup>2</sup>", ""),
        ("!Količnik je za vsak n enak 4, zato je zaporedje geometrijsko.", ""),
    ],
)

p2b6 = naloga(
    "B6", "kombinatorika,verjetnostni_racun", 6,
    r"Na zabavi je bilo 16 ljudi: 4 poročeni pari, 5 samskih moških in 3 samske ženske. Za družabno igro naključno izberemo 2 osebi. Izračunajte verjetnosti dogodkov: "
    r"\(A\) – izbrani osebi sta zakonski par, \(B\) – izbrani osebi sta samski in različnega spola.",
    r"\(P(A) = \dfrac{1}{30}\), \(P(B) = \dfrac{1}{8}\)",
    [
        ("vsi izidi: (16 nad 2) = 120", ""),
        ("!P(A) = " + U("4", "120") + " = " + U("1", "30") + " ≈ 0,033", "Ugodni so 4 pari."),
        ("!P(B) = " + U("5 · 3", "120") + " = " + U("1", "8"), "En samski moški in ena samska ženska."),
    ],
)


# ------------------------------------------------------------------- C) višja raven, pola 2
def _f_g(X, Y):
    return (krivulja_omejena(X, Y, lambda x: x ** 3, -3, 3, -3, 5) + krivulja_omejena(X, Y, lambda x: x ** -2 if x else None, -4, 4, -3, 5, RDECA)
            + tocka(X, Y, 1, 1, "(1, 1)", 6, -2))


vr2c1 = naloga(
    "C1", "funkcije,diferencialni_racun,integralski_racun", 10,
    r"Dani sta funkciji s predpisoma \(f(x) = x^3\) in \(g(x) = x^{-2}\)."
    r"<br>1.1. V koordinatni sistem narišite grafa funkcij \(f\) in \(g\). (2 točki)"
    r"<br>1.2. Izračunajte odvoda funkcij \(f\) in \(g\) ter kot med grafoma v presečišču. (4 točke)"
    r"<br>1.3. Natančno izračunajte število \(b\), \(b > 1\), za katero je ploščina lika, omejenega z grafoma funkcij \(f\) in \(g\), abscisno osjo in premico z enačbo "
    r"\(x = b\), enaka \(\dfrac{9}{8}\). (4 točke)",
    r"1.2. \(f'(x) = 3x^2\), \(g'(x) = -2x^{-3}\), kot \(45°\) &nbsp; 1.3. \(b = 8\)",
    [
        "## 1.1",
        ("@slika", mreza((-4, 4), (-3, 5), _f_g, sirina=280)),
        (None, "f (modro) je kubična funkcija; g (rdeče) je soda, ima pol x = 0 in vodoravno asimptoto y = 0."),
        "## 1.2",
        ("!f′(x) = 3x<sup>2</sup>,  g′(x) = −2x<sup>−3</sup>", ""),
        ("x<sup>3</sup> = x<sup>−2</sup>  ⇒  x<sup>5</sup> = 1  ⇒  P(1, 1)", "Presečišče."),
        ("k<sub>1</sub> = 3,  k<sub>2</sub> = −2", ""),
        ("tan φ = |" + U("−2 − 3", "1 + 3 · (−2)") + "| = 1", ""),
        ("!φ = 45°", ""),
        "## 1.3",
        ("S = " + INT("1", "0") + " x<sup>3</sup> dx + " + INT("b", "1") + " x<sup>−2</sup> dx", "Do x = 1 lik omejuje graf f, od 1 do b pa graf g."),
        ("= " + U("1", "4") + " + 1 − " + U("1", "b") + " = " + U("9", "8"), ""),
        ("!" + U("1", "b") + " = " + U("1", "8") + "  ⇒  b = 8", ""),
    ],
)


def _piramida():
    d = []
    # prerez A
    s = 0.9
    P = lambda x, y: (20 + x * s, 140 - y * s)  # x v metrih / 1, y v metrih (merilo 0,9 px/m)
    c = 121.705
    h2 = 56.746
    d.append(f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in [P(0, 0), P(190, 0), P(190 - 34.147, 47), P(95, 47 + h2), P(34.147, 47)])}" '
             f'fill="currentColor" fill-opacity="0.15" stroke="currentColor" stroke-width="1.6"/>')
    a1, b1 = P(34.147, 47)
    a2, b2 = P(190, 47)
    d.append(f'<line x1="{a1:.1f}" y1="{b1:.1f}" x2="{a2 + 20:.1f}" y2="{b2:.1f}" stroke="currentColor" stroke-dasharray="4 3"/>')
    d.append(f'<text x="{P(150, 20)[0]:.1f}" y="{P(150, 20)[1]:.1f}" font-size="12" fill="currentColor">54°</text>')
    d.append(f'<text x="{P(115, 60)[0]:.1f}" y="{P(115, 60)[1]:.1f}" font-size="12" fill="currentColor">43°</text>')
    d.append(f'<text x="{P(196, 20)[0]:.1f}" y="{P(196, 20)[1]:.1f}" font-size="12" fill="currentColor">47 m</text>')
    d.append(f'<text x="{P(80, -14)[0]:.1f}" y="{P(80, -14)[1]:.1f}" font-size="12" fill="currentColor">190 m</text>')
    d.append('<text x="20" y="14" font-size="12" fill="currentColor">Prerez A (navpični prerez skozi vrh, vzporeden s stranico osnove)</text>')
    # tloris
    o, m = 260, 0.75
    d.append(f'<rect x="{o}" y="30" width="{190 * m}" height="{190 * m}" fill="none" stroke="currentColor" stroke-width="1.6"/>')
    z = 34.147 * m
    d.append(f'<rect x="{o + z:.1f}" y="{30 + z:.1f}" width="{c * m:.1f}" height="{c * m:.1f}" fill="none" stroke="currentColor"/>')
    d.append(f'<line x1="{o}" y1="30" x2="{o + 190 * m}" y2="{30 + 190 * m}" stroke="currentColor"/><line x1="{o + 190 * m}" y1="30" x2="{o}" y2="{30 + 190 * m}" stroke="currentColor"/>')
    d.append(f'<text x="{o + 40}" y="{30 + 190 * m + 16}" font-size="12" fill="currentColor">Tloris piramide</text>')
    return svg(420, 200, "".join(d), "Zlomljena piramida: prerez in tloris")


vr2c2 = naloga(
    "C2", "geometrijski_liki_telesa", 10,
    r"Zlomljena piramida je staroegipčanska piramida v kraljevi nekropoli v Dahšurju, približno 40 km južno od Kaira. Stranska ploskev spodnjega dela piramide ima "
    r"naklon 54°, vršni del nad višino 47 m pa je bolj položen in ima naklon 43°, kar daje piramidi nenavaden zlomljen videz. Dolžina stranice osnovnega kvadrata je "
    r"190 m. Glejte sliko. (Slika je narisana na novo.)" + _piramida()
    + r"2.1. Izračunajte višino zlomljene piramide. (3 točke)"
    r"<br>2.2. Izračunajte prostornino zlomljene piramide. (3 točke)"
    r"<br>2.3. Zunanjost piramide je bila obložena z belim marmorjem. Koliko \(\mathrm{m}^2\) belega marmorja bi potrebovali za restavracijo piramide? (4 točke)"
    r"<br>Višino zapišite do metra natančno, prostornino in površino marmorja pa na štiri mesta natančno.",
    r"2.1. \(v \approx 104\) m &nbsp; 2.2. \(V \approx 1{,}440 \cdot 10^6\ \mathrm{m}^3\) &nbsp; 2.3. \(P \approx 5{,}647 \cdot 10^4\ \mathrm{m}^2\)",
    [
        "## 2.1",
        ("x = " + U("47", "tan 54°") + " ≈ 34,15 m", "Za toliko se stranska ploskev na vsaki strani pomakne navznoter do višine 47 m."),
        ("c = 190 − 2x ≈ 121,71 m", "Stranica kvadrata na višini 47 m."),
        ("v<sub>2</sub> = " + U("c", "2") + " · tan 43° ≈ 56,75 m", "Višina zgornje piramide."),
        ("!v = 47 + 56,75 ≈ 104 m", ""),
        "## 2.2",
        ("V<sub>1</sub> = " + U("47", "3") + "(190<sup>2</sup> + 190c + c<sup>2</sup>) ≈ 1,1597 · 10<sup>6</sup> m<sup>3</sup>", "Spodnji del je prisekana piramida."),
        ("V<sub>2</sub> = " + U("c<sup>2</sup> v<sub>2</sub>", "3") + " ≈ 2,802 · 10<sup>5</sup> m<sup>3</sup>", ""),
        ("!V ≈ 1,440 · 10<sup>6</sup> m<sup>3</sup>", ""),
        "## 2.3",
        ("h<sub>1</sub> = " + U("47", "sin 54°") + " ≈ 58,10 m,  h<sub>2</sub> = " + U("v<sub>2</sub>", "sin 43°") + " ≈ 83,21 m", "Višini stranskih ploskev (trapeza in trikotnika)."),
        ("P = 4(" + U("190 + c", "2") + " h<sub>1</sub> + " + U("c h<sub>2</sub>", "2") + ")", "Obložen je samo plašč (štirje trapezi in štirje trikotniki)."),
        ("!P ≈ 5,647 · 10<sup>4</sup> m<sup>2</sup>", ""),
    ],
)

# =================================================================== POLE
POLE = [
    ("osnovna", 1, [p1a1, p1a2, p1a3, p1a4, p1a5, p1a6, p1a7, p1a8, p1b1, p1b2, p1b3, p1b4, p1b5, p1b6]),
    ("osnovna", 2, [p2a1, p2a2, p2a3, p2a4, p2a5, p2a6, p2a7, p2a8, p2b1, p2b2, p2b3, p2b4, p2b5, p2b6]),
    ("visja", 1, [p1b1, p1b2, p1b3, p1b4, p1b5, p1b6, vr1c1, vr1c2]),
    ("visja", 2, [p2b1, p2b2, p2b3, p2b4, p2b5, p2b6, vr2c1, vr2c2]),
]
