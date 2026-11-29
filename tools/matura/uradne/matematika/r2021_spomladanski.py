# Spomladanski rok 2021, prave pole RIC: M211-401-1-1, M211-401-1-2 (osnovna), M211-402-1-1, M211-402-1-2 (višja)
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M211-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, MEJA, LIM, BINOM, SISTEM, naloga, tabela, mreza, krivulja, parametricna, tocka, svg, MODRA, RDECA
from slike import krivulja_omejena, crta, puscica, kot_lok, stevilska_premica

LETO, ROK = 2021, "spomladanski"
RIC = {
    "osnovna1": "https://www.ric.si/mma/m211-401-1-1-pdf/2021101409035762/?m=1634195037",
    "osnovna2": "https://www.ric.si/mma/m211-401-1-2-pdf/2021101409035714/?m=1634195037",
    "visja1": "https://www.ric.si/mma/m211-402-1-1-pdf/2021101409035733/?m=1634195037",
    "visja2": "https://www.ric.si/mma/m211-402-1-2-pdf/2021101409035701/?m=1634195037",
    "ocenjevanje": "https://www.ric.si/mma/m211-401-1-3-pdf/2021101409035704/?m=1634195037",
}
FUN = "/views/matematika/snov/funkcije/"
S3 = K("3")


def _t(x, y, s, size=12, italic=True, anchor="start"):
    st = ' font-style="italic"' if italic else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}"{st} text-anchor="{anchor}" fill="currentColor">{s}</text>'


def _l(a, b, w=1.5, dash=False):
    d = ' stroke-dasharray="5 4"' if dash else ""
    return f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="currentColor" stroke-width="{w}"{d}/>'


# =================================================================== IZPITNA POLA 1 (brez računala)
p1a1 = naloga(
    "A1", "stevilske_mnozice", 3,
    r"V spodnji preglednici ob trditvi obkrožite DA, če je trditev resnična (pravilna), in NE, če je trditev neresnična (nepravilna). Glejte rešeni primer v prvi vrstici."
    + tabela(["Trditev", "Resničnost trditve"], [[r"Število \(\sqrt{2}\) je racionalno.", "NE"], [r"Število \(\sqrt{4}\) je naravno.", ""],
                                                [r"Število \(-3\) je celo.", ""], [r"Število \(\pi\) je racionalno.", ""]]),
    r"DA, DA, NE",
    [
        ("!" + K("4") + " = 2 ∈ ℕ: DA", ""),
        ("!−3 ∈ ℤ: DA", "Cela števila so naravna števila, nič in nasprotna naravnim."),
        ("!π ∉ ℚ: NE", "π je iracionalno število, ne moremo ga zapisati kot ulomek."),
    ],
)

p1a2 = naloga(
    "A2", "funkcije", 3,
    r"Točki \(A(1, 1)\) in \(B(3, -1)\) ležita na premici \(p\). Na premici sta tudi točki \(C\) in \(D\). Zapišite enačbo premice \(p\) in izračunajte manjkajoči koordinati točk \(C(-1, y)\) in \(D(x, 0)\).",
    r"\(y = -x + 2\); \(C(-1, 3)\), \(D(2, 0)\)",
    [
        ("k = " + U("−1 − 1", "3 − 1") + " = −1", "Smerni koeficient iz dveh točk."),
        ("!y − 1 = −(x − 1)  ⇒  y = −x + 2", ""),
        ("!y = −(−1) + 2 = 3,  C(−1, 3)", ""),
        ("!0 = −x + 2  ⇒  x = 2,  D(2, 0)", ""),
    ],
    snov=FUN + "linearna_razlaga.html",
)


def _tangenta():
    cx, cy, r = 130, 132, 78
    P = lambda a: (cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a)))
    B, T, S = P(-15), P(125), (cx, cy)
    d = (math.sin(math.radians(125)), math.cos(math.radians(125)))  # smer tangente (koordinate slike)
    p1, p2 = (T[0] - 70 * d[0], T[1] - 70 * d[1]), (T[0] + 95 * d[0], T[1] + 95 * d[1])
    vrh = p1 if p1[1] < p2[1] else p2
    return svg(270, 230, f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="currentColor" stroke-width="1.5"/>'
               + _l(p1, p2) + _l(T, B) + _l(S, B)
               + f'<circle cx="{S[0]}" cy="{S[1]}" r="2.5" fill="currentColor"/><circle cx="{T[0]:.1f}" cy="{T[1]:.1f}" r="2.5" fill="currentColor"/><circle cx="{B[0]:.1f}" cy="{B[1]:.1f}" r="2.5" fill="currentColor"/>'
               + kot_lok(T, vrh, B, 22) + kot_lok(B, T, S, 30)
               + _t(T[0] - 16, T[1] - 4, "T") + _t(B[0] + 5, B[1] + 4, "B") + _t(S[0] - 4, S[1] + 16, "S")
               + _t(T[0] + 22, T[1] - 2, "β", 12) + _t(B[0] - 48, B[1] - 2, "40°", 11, False)
               + _t(vrh[0] - 14, vrh[1] + 6, "p") + _t(cx + 62, cy + 70, "k"), "Krožnica s tangento")


p1a3 = naloga(
    "A3", "geometrijski_liki_telesa", 2,
    r"Premica \(p\) na sliki je tangenta na krožnico \(k\). Izračunajte velikost kota \(\beta\)." + _tangenta(),
    r"\(\beta = 50°\)",
    [
        ("∠STB = ∠SBT = 40°", "Trikotnik SBT je enakokrak, ker sta |ST| = |SB| polmera."),
        ("p ⊥ ST", "Tangenta je pravokotna na polmer v dotikališču."),
        ("!β = 90° − 40° = 50°", ""),
    ],
)


def _p1a4(X, Y):
    return (puscica(X, Y, 0, 0, 2, 1, "z", 2.15, 0.7) + puscica(X, Y, 0, 0, -1, 2, "w", -1.5, 2.1)
            + puscica(X, Y, 0, 0, 1, 3, "z + w", 1.15, 3.1, RDECA))


p1a4 = naloga(
    "A4", "stevilske_mnozice", 2,
    r"Naj bosta \(z = 2 + \mathrm{i}\) in \(w = -1 + 2\mathrm{i}\). V kompleksni ravnini predstavite števila \(z\), \(w\) in \(z + w\).",
    r"\(z + w = 1 + 3\mathrm{i}\)",
    [
        ("z + w = (2 − 1) + (1 + 2)i = 1 + 3i", "Seštejemo realna in imaginarna dela."),
        ("@slika", mreza((-3, 4), (-1, 4), _p1a4, sirina=240)),
    ],
)

p1a5 = naloga(
    "A5", "algebrski_izrazi_enacbe_neenacbe", 2,
    r"Rešite enačbo \(|x - 3| = 11\).",
    r"\(x_1 = 14\), \(x_2 = -8\)",
    [
        ("x − 3 = 11  ali  x − 3 = −11", "Absolutna vrednost je 11, ko je izraz 11 ali −11."),
        ("!x<sub>1</sub> = 14,  x<sub>2</sub> = −8", ""),
    ],
)

p1a6 = naloga(
    "A6", "geometrijski_liki_telesa", 3,
    r"V pravokotnem trikotniku merita kateti 11 in 17. Koliko meri višina na hipotenuzo \(v_c\)?",
    r"\(v_c = \dfrac{187}{\sqrt{410}} \approx 9{,}235\)",
    [
        ("c = " + K("11<sup>2</sup> + 17<sup>2</sup>") + " = " + K("410"), "Pitagorov izrek."),
        ("v<sub>c</sub> · c = a · b", "Dvakratna ploščina, izražena na dva načina."),
        ("!v<sub>c</sub> = " + U("187", K("410")) + " ≈ 9,235", ""),
    ],
)

p1a7 = naloga(
    "A7", "diferencialni_racun", 3,
    r"Izračunajte odvod funkcije s predpisom \(f(x) = 5x^2 - 2021x + \cos x\).",
    r"\(f'(x) = 10x - 2021 - \sin x\)",
    [
        ("!f′(x) = 10x − 2021 − sin x", "Odvajamo vsak člen posebej; (cos x)′ = −sin x."),
    ],
)


def _lik_loki():
    o, s = 20, 50
    q = lambda i, j: (o + i * s, o + j * s)
    d = [f'<path d="M{o + s},{o + s} L{o},{o + s} A{s},{s} 0 0 1 {o + s},{o} Z" fill="currentColor" fill-opacity="0.2"/>',
         f'<path d="M{o + 2 * s},{o + s} L{o + 2 * s},{o} A{s},{s} 0 0 1 {o + 3 * s},{o + s} Z" fill="currentColor" fill-opacity="0.2"/>',
         f'<rect x="{o + s}" y="{o}" width="{s}" height="{s}" fill="currentColor" fill-opacity="0.2"/>',
         f'<rect x="{o}" y="{o + s}" width="{3 * s}" height="{s}" fill="currentColor" fill-opacity="0.2"/>',
         f'<rect x="{o + s}" y="{o + 2 * s}" width="{s}" height="{s}" fill="currentColor" fill-opacity="0.2"/>',
         f'<path d="M{o},{o + 2 * s} L{o + s},{o + 2 * s} L{o + s},{o + 3 * s} A{s},{s} 0 0 0 {o},{o + 2 * s} Z" fill="currentColor" fill-opacity="0.2"/>',
         f'<path d="M{o + 2 * s},{o + 2 * s} L{o + 3 * s},{o + 2 * s} A{s},{s} 0 0 0 {o + 2 * s},{o + 3 * s} Z" fill="currentColor" fill-opacity="0.2"/>',
         f'<rect x="{o}" y="{o}" width="{3 * s}" height="{3 * s}" fill="none" stroke="currentColor" stroke-width="1"/>']
    for i in (1, 2):
        d.append(_l(q(i, 0), q(i, 3), 0.8) + _l(q(0, i), q(3, i), 0.8))
    for path in (f"M{o},{o + s} A{s},{s} 0 0 1 {o + s},{o}", f"M{o + 2 * s},{o} A{s},{s} 0 0 1 {o + 3 * s},{o + s}",
                 f"M{o + s},{o + 3 * s} A{s},{s} 0 0 0 {o},{o + 2 * s}", f"M{o + 3 * s},{o + 2 * s} A{s},{s} 0 0 0 {o + 2 * s},{o + 3 * s}"):
        d.append(f'<path d="{path}" fill="none" stroke="currentColor" stroke-width="1.6"/>')
    d.append(_t(o + 1.5 * s, o - 5, "a", 12, True, "middle") + _t(o + 3 * s + 6, o + 1.6 * s, "a"))
    return svg(200, 200, "".join(d), "Lik iz kvadratov in krožnih izsekov")


p1a8 = naloga(
    "A8", "geometrijski_liki_telesa", 2,
    r"Izračunajte ploščino lika na sliki. Krivočrtne stranice so loki kroga s polmerom \(a\)." + _lik_loki(),
    r"\(S = 7a^2\)",
    [
        ("S<sub>1</sub> = " + U("πa<sup>2</sup>", "4"), "Zgoraj levo in desno sta četrtini kroga."),
        ("S<sub>2</sub> = a<sup>2</sup> − " + U("πa<sup>2</sup>", "4"), "Spodaj levo in desno je kvadrat brez četrtine kroga."),
        ("S<sub>1</sub> + S<sub>2</sub> = a<sup>2</sup>", "Skupaj dasta en cel kvadrat."),
        ("!S = 5a<sup>2</sup> + 2(S<sub>1</sub> + S<sub>2</sub>) = 7a<sup>2</sup>", "Pet celih kvadratov in dva para."),
    ],
)

p1b1 = naloga(
    "B1", "funkcije", 6,
    r"Brez uporabe računala rešite enačbi \(7^{x-2} = \sqrt{7}\) in \(\log_7\left(\sqrt{11} - x\right) + \log_7\left(\sqrt{11} + x\right) = 1\).",
    r"\(x = \dfrac{5}{2}\); \(x_1 = -2\), \(x_2 = 2\)",
    [
        ("7<sup>x−2</sup> = 7<sup>1/2</sup>  ⇒  x − 2 = " + U("1", "2"), "Izenačimo eksponenta pri enaki osnovi."),
        ("!x = " + U("5", "2"), ""),
        ("log<sub>7</sub>((" + K("11") + " − x)(" + K("11") + " + x)) = 1", "Vsota logaritmov je logaritem produkta."),
        ("11 − x<sup>2</sup> = 7", "Definicija logaritma."),
        ("!x<sub>1</sub> = −2,  x<sub>2</sub> = 2", "Obe rešitvi ustrezata, ker sta oba argumenta pozitivna (" + K("11") + " > 2)."),
    ],
    snov=FUN + "logaritemska_razlaga.html",
)


def _p1b2(X, Y):
    return (krivulja(X, Y, lambda x: 1, -1, 5) + krivulja(X, Y, lambda x: x + 2, -5, -1)
            + f'<circle cx="{X(-1):.1f}" cy="{Y(1):.1f}" r="3.5" fill="none" stroke="{MODRA}" stroke-width="2"/>'
            + f'<circle cx="{X(-1):.1f}" cy="{Y(1):.1f}" r="3" fill="{MODRA}"/>'
            + krivulja(X, Y, lambda x: x, -4, 4, RDECA) + tocka(X, Y, 1, 1, "", 0, 0)
            + f'<text x="{X(1.4):.1f}" y="{Y(3.5):.1f}" font-size="12" fill="{RDECA}">y = x</text>'
            + f'<text x="{X(3.5):.1f}" y="{Y(1.3):.1f}" font-size="12" font-style="italic" fill="{MODRA}">f</text>')


p1b2 = naloga(
    "B2", "funkcije", 5,
    r"Dana je funkcija \(f\) s predpisom \(f(x) = \begin{cases} 1; & x > -1 \\ x + 2; & x \le -1 \end{cases}\). "
    r"V ravnino, opremljeno s koordinatnim sistemom, narišite graf funkcije \(f\). V isti koordinatni sistem narišite premico z enačbo \(y = x\). "
    r"V koliko točkah seka premica z enačbo \(y = x\) graf funkcije \(f\)? Poiščite vsa realna števila \(k\), za katera seka premica z enačbo \(y = k \cdot x\) graf funkcije \(f\) natanko dvakrat. Pomagajte si z grafom.",
    r"Sekata se v eni točki, \((1, 1)\); \(k \in (0, 1)\)",
    [
        ("@slika", mreza((-5, 5), (-3, 4), _p1b2, sirina=300)),
        (None, "Za x ≤ −1 je graf poltrak premice y = x + 2 s krajiščem (−1, 1), za x > −1 je vodoraven poltrak y = 1."),
        ("!ena presečišče: (1, 1)", "Premica y = x je vzporedna poltraku y = x + 2, zato ga ne seka."),
        ("kx = 1  ⇒  x = " + U("1", "k") + " > −1", "Presečišče z vodoravnim delom: k > 0 ali k < −1."),
        ("kx = x + 2  ⇒  x = " + U("2", "k − 1") + " ≤ −1", "Presečišče s poševnim delom: −1 ≤ k < 1."),
        ("!k ∈ (0, 1)", "Obe presečišči hkrati: premica skozi izhodišče je položnejša od y = x in narašča."),
    ],
    snov=FUN + "linearna_razlaga.html",
)


def _elipsa(resitev=False):
    def r(X, Y):
        s = (parametricna(X, Y, lambda t: 5 * math.cos(t), lambda t: 2 * math.sin(t), 0, 2 * math.pi)
             + tocka(X, Y, -5, 0, "A(−5, 0)", -50, -6) + tocka(X, Y, 5, 0, "B(5, 0)", 4, 14)
             + tocka(X, Y, 0, 2, "D(0, 2)", 6, -8) + tocka(X, Y, 0, -2, "C(0, −2)", 5, 14))
        if resitev:
            f = math.sqrt(21)
            s += (tocka(X, Y, -f, 0, "F₁", -6, 14) + tocka(X, Y, f, 0, "F₂", -6, 14)
                  + f'<circle cx="{X(5):.1f}" cy="{Y(0):.1f}" r="{X(10) - X(5):.1f}" fill="none" stroke="{RDECA}" stroke-width="2"/>')
        return s
    return mreza((-7, 11) if resitev else (-7, 8), (-5, 5) if resitev else (-3, 4), r, sirina=420 if resitev else 350)


p1b3 = naloga(
    "B3", "stoznice", 8,
    r"Slika prikazuje elipso s temeni \(A\), \(B\), \(C\) in \(D\). Zapišite gorišči te elipse. Zapišite tudi enačbo krožnice, ki ima središče v točki \(B\) in poteka skozi izhodišče koordinatnega sistema." + _elipsa(),
    r"\(F_1(-\sqrt{21}, 0)\), \(F_2(\sqrt{21}, 0)\); \((x - 5)^2 + y^2 = 25\)",
    [
        ("a = 5,  b = 2", "Polosi preberemo s temen."),
        ("e = " + K("a<sup>2</sup> − b<sup>2</sup>") + " = " + K("21"), "Linearna ekscentričnost."),
        ("!F<sub>1</sub>(−" + K("21") + ", 0),  F<sub>2</sub>(" + K("21") + ", 0)", "Gorišči ležita na veliki osi (os x)."),
        ("S(5, 0),  r = |SO| = 5", "Polmer je razdalja od B do izhodišča."),
        ("!(x − 5)<sup>2</sup> + y<sup>2</sup> = 25", ""),
        ("@slika", _elipsa(True)),
    ],
)

p1b4 = naloga(
    "B4", "zaporedja_vrste", 7,
    r"V aritmetičnem zaporedju s splošnim členom \(a_n\) velja: \(a_2 + a_4 = 26\) in \(a_3 + a_5 = 34\). Izračunajte vsoto prvih 50 členov tega zaporedja.",
    r"\(s_{50} = 5150\)",
    [
        (SISTEM("2a<sub>1</sub> + 4d = 26", "2a<sub>1</sub> + 6d = 34"), "a<sub>n</sub> = a<sub>1</sub> + (n − 1)d."),
        ("2d = 8  ⇒  d = 4,  a<sub>1</sub> = 5", "Odštejemo enačbi."),
        ("s<sub>50</sub> = " + U("50", "2") + "(2 · 5 + 49 · 4)", "s<sub>n</sub> = n/2 (2a<sub>1</sub> + (n − 1)d)."),
        ("!s<sub>50</sub> = 25 · 206 = 5150", ""),
    ],
)

p1b5 = naloga(
    "B5", "funkcije", 7,
    r"Zapišite predpis kvadratne funkcije, ki ima pri \(x = 1\) ekstremno vrednost 4 in ničlo \(x_1 = 3\).",
    r"\(f(x) = -(x - 1)^2 + 4 = -x^2 + 2x + 3\)",
    [
        ("f(x) = a(x − 1)<sup>2</sup> + 4", "Temenska oblika s temenom T(1, 4)."),
        ("f(3) = 4a + 4 = 0  ⇒  a = −1", "Upoštevamo ničlo."),
        ("!f(x) = −(x − 1)<sup>2</sup> + 4 = −x<sup>2</sup> + 2x + 3", "Druga ničla je simetrična glede na x = 1: x<sub>2</sub> = −1."),
    ],
    snov=FUN + "kvadratna_razlaga.html",
)

p1b6 = naloga(
    "B6", "integralski_racun", 7,
    r"Za funkcijo \(f\) velja \(f(0) = 2021\) in \(f'(x) = \mathrm{e}^{-x} + 3x^2\) za vsak \(x \in \mathbb{R}\). Zapišite predpis funkcije \(f\). Izračunajte tudi \(f'(1)\).",
    r"\(f(x) = -\mathrm{e}^{-x} + x^3 + 2022\); \(f'(1) = 3 + \mathrm{e}^{-1} \approx 3{,}3679\)",
    [
        ("f(x) = " + INT("", "") + " (e<sup>−x</sup> + 3x<sup>2</sup>) dx = −e<sup>−x</sup> + x<sup>3</sup> + C", "Funkcija je nedoločeni integral svojega odvoda."),
        ("f(0) = −1 + C = 2021  ⇒  C = 2022", ""),
        ("!f(x) = −e<sup>−x</sup> + x<sup>3</sup> + 2022", ""),
        ("!f′(1) = e<sup>−1</sup> + 3 ≈ 3,3679", ""),
    ],
)


def _vr1c1(X, Y):
    f = lambda x: -x * x / 2 + 3 * x - 1
    n = 60
    gor = " ".join(f"{X(4 * i / n):.1f},{Y(f(4 * i / n)):.1f}" for i in range(n + 1))
    return (f'<polygon points="{gor}" fill="{MODRA}" fill-opacity="0.2" stroke="none"/>'
            + krivulja(X, Y, f, -1, 7) + krivulja(X, Y, lambda x: x - 1, -1, 6, RDECA)
            + tocka(X, Y, 4, 3, "P(4, 3)", 6, 4) + tocka(X, Y, 0, -1, "", 0, 0))


vr1c1 = naloga(
    "C1", "diferencialni_racun", 10,
    r"Naj bo funkcija \(f\colon \mathbb{R} \to \mathbb{R}\) podana s predpisom \(f(x) = -\dfrac{1}{2}x^2 + 3x - 1\)."
    r"<br>1.1. Zapišite enačbo normale na graf funkcije \(f\), ki je vzporedna premici z enačbo \(x - y - 3 = 0\). (4 točke)"
    r"<br>1.2. Izračunajte ploščino omejenega območja, ki ga omejujeta graf funkcije \(f\) in premica z enačbo \(x - y - 1 = 0\). (4 točke)"
    r"<br>1.3. Naj bo \(g\colon [2, \infty) \to \left(-\infty, \dfrac{7}{2}\right]\) funkcija s predpisom \(g(x) = -\dfrac{1}{2}x^2 + 3x - 1\). Ali je funkcija \(g\) surjektivna? Odgovor utemeljite. (2 točki)",
    r"1.1. \(y = x - 1\) &nbsp; 1.2. \(S = \dfrac{16}{3}\) &nbsp; 1.3. Da.",
    [
        "## 1.1",
        ("k<sub>n</sub> = 1  ⇒  k<sub>t</sub> = −1", "Normala ima smerni koeficient premice y = x − 3, tangenta je nanjo pravokotna."),
        ("f′(x) = −x + 3 = −1  ⇒  x = 4,  f(4) = 3", "Dotikališče P(4, 3)."),
        ("!y − 3 = x − 4  ⇒  y = x − 1", ""),
        "## 1.2",
        ("−" + U("1", "2") + "x<sup>2</sup> + 3x − 1 = x − 1  ⇒  x(2 − " + U("x", "2") + ") = 0", "Premica je y = x − 1 (prav normala iz 1.1)."),
        ("x<sub>1</sub> = 0,  x<sub>2</sub> = 4", ""),
        ("S = " + INT("4", "0") + " (−" + U("1", "2") + "x<sup>2</sup> + 2x) dx = (−" + U("x<sup>3</sup>", "6") + " + x<sup>2</sup>)" + MEJA("4", "0"), "Na [0, 4] je parabola nad premico."),
        ("!S = −" + U("64", "6") + " + 16 = " + U("16", "3"), ""),
        ("@slika", mreza((-1, 7), (-2, 5), _vr1c1, sirina=300)),
        "## 1.3",
        ("T(3, " + U("7", "2") + ")", "Teme parabole: p = 3 leži v definicijskem območju [2, ∞)."),
        ("!Da: Z<sub>g</sub> = (−∞, " + U("7", "2") + "] je enaka kodomeni.", "Na [2, ∞) funkcija doseže maksimum 7/2 in pada proti −∞."),
    ],
)


def _vr1c2(X, Y):
    r3 = math.sqrt(3)
    return (f'<circle cx="{X(1):.1f}" cy="{Y(0):.1f}" r="{X(3) - X(1):.1f}" fill="none" stroke="{MODRA}" stroke-width="2"/>'
            + crta(X, Y, 2, -3.5, 2, 3.5, RDECA, debelina=2)
            + f'<polygon points="{X(0):.1f},{Y(r3):.1f} {X(2):.1f},{Y(r3):.1f} {X(2):.1f},{Y(-r3):.1f} {X(0):.1f},{Y(-r3):.1f}" fill="currentColor" fill-opacity="0.15" stroke="currentColor"/>'
            + tocka(X, Y, 2, r3, "2 + √3 i", 5, -4) + tocka(X, Y, 2, -r3, "2 − √3 i", 5, 14)
            + f'<text x="{X(-1.4):.1f}" y="{Y(1.8):.1f}" font-size="13" font-style="italic" fill="{MODRA}">A</text>'
            + f'<text x="{X(2.2):.1f}" y="{Y(2.5):.1f}" font-size="13" font-style="italic" fill="{RDECA}">B</text>')


vr1c2 = naloga(
    "C2", "stevilske_mnozice", 10,
    r"Dane so množice \(A = \{z \in \mathbb{C};\ |z - 1| = 2\}\), \(B = \{z \in \mathbb{C};\ \mathrm{Re}(z) = 2\}\) in \(C = \{z \in \mathbb{C};\ z^2 + \bar{z}^2 = 2\}\)."
    r"<br>2.1. Narišite množici \(A\) in \(B\) v kompleksni ravnini, opremljeni s koordinatnim sistemom, ter izračunajte ploščino pravokotnika, katerega ena stranica leži na imaginarni osi, dve izmed njegovih oglišč pa sta elementa množice \(A \cap B\). (5 točk)"
    r"<br>2.2. Dokažite, da je krivulja, ki jo predstavlja množica \(C\), hiperbola. (2 točki)"
    r"<br>2.3. Izračunajte, v kateri točki na krivulji z enačbo \(x^2 - y^2 = 1\) ima tangenta na dano krivuljo enačbo \(y = -\sqrt{2}x + 1\). (3 točke)",
    r"2.1. \(S = 4\sqrt{3}\) &nbsp; 2.2. \(x^2 - y^2 = 1\) &nbsp; 2.3. \(T(\sqrt{2}, -1)\)",
    [
        "## 2.1",
        ("A: (x − 1)<sup>2</sup> + y<sup>2</sup> = 4,  B: x = 2", "A je krožnica s središčem 1 in polmerom 2, B navpična premica."),
        ("@slika", mreza((-2, 4), (-3, 3), _vr1c2, sirina=260)),
        ("1 + y<sup>2</sup> = 4  ⇒  y = ±" + S3, "Presečišči 2 ± √3 i."),
        ("!S = 2 · 2" + S3 + " = 4" + S3, "Pravokotnik ima širino 2 (od imaginarne osi do x = 2) in višino 2√3."),
        "## 2.2",
        ("z = x + iy:  z<sup>2</sup> + z̄<sup>2</sup> = 2(x<sup>2</sup> − y<sup>2</sup>)", "Imaginarna dela se odštejeta."),
        ("!x<sup>2</sup> − y<sup>2</sup> = 1", "To je enačba (enakoosne) hiperbole."),
        "## 2.3",
        ("2x − 2yy′ = 0  ⇒  y′ = " + U("x", "y") + " = −" + K("2"), "Odvajamo implicitno; smerni koeficient tangente je −√2."),
        ("x = −" + K("2") + "y,  y = −" + K("2") + "x + 1  ⇒  y = 2y + 1", "Dotikališče leži na tangenti."),
        ("!y = −1,  x = " + K("2") + ",  T(" + K("2") + ", −1)", "Preverimo: 2 − 1 = 1."),
    ],
)

# =================================================================== IZPITNA POLA 2 (z računalom)
p2a1 = naloga(
    "A1", "algebrski_izrazi_enacbe_neenacbe", 2,
    r"Rešite neenačbo \(5 + \dfrac{x - 3}{2} < 3x - 4\).",
    r"\(x > 3\)",
    [
        ("10 + x − 3 < 6x − 8", "Pomnožimo z 2."),
        ("−5x < −15", ""),
        ("!x > 3", "Pri deljenju z negativnim številom se znak obrne."),
    ],
)

p2a2 = naloga(
    "A2", "algebrski_izrazi_enacbe_neenacbe", 2,
    r"Na kolesarski tekmi je odstopilo 20 % tekmovalcev. Skozi cilj jih je pripeljalo 72. Koliko je bilo vseh tekmovalcev?",
    r"90",
    [
        ("0,8 x = 72", "Na cilj je prišlo 80 % tekmovalcev."),
        ("!x = 90", ""),
    ],
)


def _stirikotnik():
    A, B, C, D = (70, 175), (250, 175), (205, 25), (20, 90)
    return svg(280, 195, f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]} {D[0]},{D[1]}" fill="none" stroke="currentColor" stroke-width="1.5"/>'
               + _l(A, C) + kot_lok(A, B, C, 24) + kot_lok(A, C, D, 20) + kot_lok(C, D, A, 30) + kot_lok(D, A, C, 18) + kot_lok(B, C, A, 24)
               + _t(A[0] - 12, A[1] + 14, "A") + _t(B[0] + 4, B[1] + 14, "B") + _t(C[0] + 2, C[1] - 6, "C") + _t(D[0] - 14, D[1] - 4, "D")
               + _t(A[0] + 28, A[1] - 8, "50°", 11, False) + _t(A[0] - 2, A[1] - 26, "φ") + _t(C[0] - 48, C[1] + 24, "30°", 11, False)
               + _t(D[0] + 14, D[1] + 22, "74°", 11, False) + _t(B[0] - 30, B[1] - 12, "β"), "Štirikotnik ABCD z diagonalo AC")


p2a3 = naloga(
    "A3", "geometrijski_liki_telesa", 3,
    r"Na sliki je štirikotnik \(ABCD\). Izračunajte velikosti kotov \(\varphi\) in \(\beta\), če je \(|AC| = |AB|\). (Slika je narisana na novo in ni v merilu.)" + _stirikotnik(),
    r"\(\varphi = 76°\), \(\beta = 65°\)",
    [
        ("!φ = 180° − 74° − 30° = 76°", "Vsota kotov v trikotniku ACD."),
        ("∠ACB = β", "Trikotnik ABC je enakokrak z vrhom A."),
        ("!β = " + U("180° − 50°", "2") + " = 65°", ""),
    ],
)

p2a4 = naloga(
    "A4", "statistika", 3,
    r"Meritve temperature so zapisane v spodnji preglednici. Izračunajte povprečno temperaturo. Rezultat zaokrožite na dve decimalki."
    + tabela(["Meritev", "Pogostost"], [["16 °C", "1-krat"], ["18 °C", "1-krat"], ["19 °C", "6-krat"], ["20 °C", "11-krat"], ["21 °C", "8-krat"], ["23 °C", "3-krat"], ["24 °C", "1-krat"]]),
    r"\(\bar{x} \approx 20{,}29\ °\mathrm{C}\)",
    [
        ("N = 1 + 1 + 6 + 11 + 8 + 3 + 1 = 31", "Število vseh meritev."),
        ("16 + 18 + 114 + 220 + 168 + 69 + 24 = 629", "Vsota vseh meritev (vrednost krat pogostost)."),
        ("!x̄ = " + U("629", "31") + " ≈ 20,29 °C", ""),
    ],
)

p2a5 = naloga(
    "A5", "stevilske_mnozice", 2,
    r"Izračunajte število, ki da pri deljenju z 11 količnik 3 in ostanek 7.",
    r"40",
    [
        ("x = 11 · 3 + 7", "Osnovni izrek o deljenju: deljenec = delitelj · količnik + ostanek."),
        ("!x = 40", ""),
    ],
)

p2a6 = naloga(
    "A6", "geometrijski_liki_telesa", 3,
    r"Dan je trikotnik \(ABC\) z dolžinami stranic \(|BC| = a = 8\) cm, \(|AC| = b = 9\) cm in \(|AB| = c = 10\) cm. Izračunajte velikost notranjega kota v oglišču \(B\). Rezultat zaokrožite na minuto.",
    r"\(\beta \approx 58°45'\)",
    [
        ("b<sup>2</sup> = a<sup>2</sup> + c<sup>2</sup> − 2ac cos β", "Kosinusni izrek."),
        ("cos β = " + U("64 + 100 − 81", "160") + " = " + U("83", "160"), ""),
        ("!β ≈ 58°45′", ""),
    ],
)

p2a7 = naloga(
    "A7", "zaporedja_vrste", 2,
    r"Spodaj so zapisani prvi trije členi geometrijskega zaporedja s prvim členom \(a_1 = 27\). V okvirčka zapišite četrti člen in količnik \(q\) danega zaporedja: 27, 9, 3, \(\square\); \(q = \square\).",
    r"četrti člen 1, \(q = \dfrac{1}{3}\)",
    [
        ("!q = " + U("9", "27") + " = " + U("1", "3"), ""),
        ("!a<sub>4</sub> = 3 · " + U("1", "3") + " = 1", ""),
    ],
)


def _p2a8(X, Y):
    return krivulja_omejena(X, Y, lambda x: -2 * x * (x - 1.25) ** 2, -0.6, 2.2, -3.2, 3.2)


p2a8 = naloga(
    "A8", "funkcije", 3,
    r"Na sliki je graf polinoma \(p\colon \mathbb{R} \to \mathbb{R}\). V spodnji preglednici so zapisane trditve. Na desni strani preglednice obkrožite DA, če je trditev resnična, ali NE, če je trditev neresnična. (Graf je narisan na novo.)"
    + mreza((-2, 3), (-3, 3), _p2a8, sirina=200)
    + tabela(["Trditev", "DA / NE"], [[r"Vodilni koeficient polinoma \(p\) je pozitiven.", ""], ["Stopnja polinoma je liho število.", ""],
                                      [r"\(\displaystyle\int_0^2 p(x)\,\mathrm{d}x\) je pozitivno število.", ""]]),
    r"NE, DA, NE",
    [
        ("!vodilni koeficient pozitiven: NE", "Za velike x gre graf proti −∞."),
        ("!stopnja liha: DA", "Na levi gre graf proti +∞, na desni proti −∞: konca grafa gresta v nasprotni smeri."),
        ("!" + INT("2", "0") + " p(x) dx > 0: NE", "Na [0, 2] je graf pod osjo x (ali se je le dotakne), zato je integral negativen."),
    ],
    snov=FUN + "polinomska_razlaga.html",
)

p2b1 = naloga(
    "B1", "mnozice", 5,
    r"Dani sta množici \(A = (-1, 3]\) in \(B = \{x \in \mathbb{R};\ x < 2\}\). Ponazorite množici \(A\) in \(B\) na številski premici. "
    r"Vsaka množica v levem stolpcu preglednice je enaka enemu izmed intervalov v desnem stolpcu. Intervali v desnem stolpcu so označeni s številkami od 1 do 5. "
    r"V za to namenjen prostor v preglednici vpišite številko intervala, ki je enak množici v levem stolpcu preglednice (prva vrstica je že pravilno izpolnjena)."
    + tabela(["Množica", "Številka", "Intervali"], [[r"\(B\)", "5", r"1: \([2, 3]\)"], [r"\(A \cap B\)", "", r"2: \([2, \infty)\)"], [r"\(A \cup B\)", "", r"3: \((-1, 2)\)"],
                                                  [r"\(A \setminus B\)", "", r"4: \((-\infty, 3]\)"], ["", "", r"5: \((-\infty, 2)\)"]]),
    r"\(A \cap B\): 3, \(A \cup B\): 4, \(A \setminus B\): 1",
    [
        (None, "Množica A:"),
        ("@slika", stevilska_premica([(-1, 3, False, True, MODRA)])),
        (None, "Množica B:"),
        ("@slika", stevilska_premica([(None, 2, False, False, RDECA)])),
        ("!A ∩ B = (−1, 2): 3", "Skupni del obeh množic."),
        ("!A ∪ B = (−∞, 3]: 4", ""),
        ("!A \\ B = [2, 3]: 1", "Elementi A, ki niso manjši od 2."),
    ],
)


def _p2b2(X, Y, resitev=False):
    s = (puscica(X, Y, 0, 0, 4, 2, "a⃗", 3.0, 1.85) + puscica(X, Y, 0, 0, 0, 3, "b⃗", 0.15, 2.7)
         + crta(X, Y, 0, 2, 4, 2, crtkano=True) + crta(X, Y, 4, 0, 4, 2, crtkano=True))
    if resitev:
        s += (puscica(X, Y, 2, 1, 2, -2, "−b⃗", 2.15, -0.9, "currentColor", True)
              + puscica(X, Y, 0, 0, 2, -2, "c⃗", 0.6, -1.6, RDECA))
    return s


p2b2 = naloga(
    "B2", "vektorji_ravnina_prostor", 8,
    r"V ravnini, opremljeni s koordinatnim sistemom, sta narisana vektorja \(\vec{a}\) in \(\vec{b}\). Narišite vektor \(\vec{c} = \dfrac{1}{2}\vec{a} - \vec{b}\). "
    r"Kolikšni sta dolžini vektorjev \(\vec{a}\) in \(\vec{b}\)? Koliko meri kot \(\varphi\) med \(\vec{a}\) in \(\vec{b}\)? Rezultat zaokrožite na stotinko stopinje."
    + mreza((-1, 5), (-3, 4), _p2b2, sirina=230),
    r"\(\vec{c} = (2, -2)\); \(|\vec{a}| = \sqrt{20} = 2\sqrt{5}\), \(|\vec{b}| = 3\); \(\varphi \approx 63{,}43°\)",
    [
        ("a⃗ = (4, 2),  b⃗ = (0, 3)", "Koordinate preberemo s slike."),
        ("c⃗ = (2, 1) − (0, 3) = (2, −2)", ""),
        ("@slika", mreza((-1, 5), (-3, 4), lambda X, Y: _p2b2(X, Y, True), sirina=230)),
        ("!|a⃗| = " + K("16 + 4") + " = " + K("20") + ",  |b⃗| = 3", ""),
        ("cos φ = " + U("a⃗ · b⃗", "|a⃗| |b⃗|") + " = " + U("6", "3" + K("20")), "Lahko tudi: b⃗ leži na osi y, a⃗ z osjo x oklepa kot s tan = 1/2, zato je tan φ = 2."),
        ("!φ ≈ 63,43°", ""),
    ],
)


def _p2b3(X, Y):
    return (crta(X, Y, -6, -1, 4, -1, RDECA, crtkano=True)
            + krivulja_omejena(X, Y, lambda x: 3 * 2 ** x - 1, -6, 3, -2, 7)
            + tocka(X, Y, 0, 2, "2", 5, -2) + tocka(X, Y, -math.log2(3), 0, "", 0, 0)
            + f'<text x="{X(-5.8):.1f}" y="{Y(-1.4):.1f}" font-size="11" fill="{RDECA}">y = −1</text>')


p2b3 = naloga(
    "B3", "funkcije", 6,
    r"Dana je funkcija \(f\) s predpisom \(f(x) = 3 \cdot 2^x - 1\). V ravnino, opremljeno s koordinatnim sistemom, narišite graf funkcije \(f\) in zapišite enačbo asimptote grafa. "
    r"Če graf funkcije \(f\) prezrcalimo čez simetralo lihih kvadrantov, dobimo graf funkcije \(g\). Zapišite predpis funkcije \(g\).",
    r"Asimptota \(y = -1\); \(g(x) = \log_2 \dfrac{x + 1}{3}\)",
    [
        ("f(0) = 2,  ničla: 2<sup>x</sup> = " + U("1", "3") + "  ⇒  x = −log<sub>2</sub> 3 ≈ −1,58", ""),
        ("@slika", mreza((-6, 4), (-2, 7), _p2b3, sirina=280)),
        ("!y = −1", "Za x → −∞ gre 2<sup>x</sup> proti 0."),
        ("x = 3 · 2<sup>y</sup> − 1", "Zrcaljenje čez y = x: zamenjamo x in y (inverzna funkcija)."),
        ("2<sup>y</sup> = " + U("x + 1", "3"), ""),
        ("!g(x) = log<sub>2</sub> " + U("x + 1", "3"), "Definicija logaritma."),
    ],
    snov=FUN + "eksponentna_razlaga.html",
)

p2b4 = naloga(
    "B4", "verjetnostni_racun", 8,
    r"V posodi je 18 kroglic. Polovica jih je belih, tretjina je modrih, preostale so rdeče. Naključno izberemo eno kroglico. Kolikšna je verjetnost dogodka \(A\), da je izbrana rdeča kroglica? "
    r"Naključno izberemo dve kroglici. Kolikšna je verjetnost dogodka \(B\), da sta obe kroglici beli? Naključno izberemo tri kroglice. Kolikšna je verjetnost dogodka \(C\), da so izbrane kroglice treh različnih barv?",
    r"\(P(A) = \dfrac{1}{6} \approx 0{,}167\), \(P(B) = \dfrac{4}{17} \approx 0{,}235\), \(P(C) = \dfrac{27}{136} \approx 0{,}199\)",
    [
        ("9 belih, 6 modrih, 3 rdeče", ""),
        ("!P(A) = " + U("3", "18") + " = " + U("1", "6") + " ≈ 0,167", ""),
        ("!P(B) = " + U(BINOM("9", "2"), BINOM("18", "2")) + " = " + U("36", "153") + " = " + U("4", "17") + " ≈ 0,235", "Ugodne so izbire dveh izmed devetih belih."),
        ("!P(C) = " + U("9 · 6 · 3", BINOM("18", "3")) + " = " + U("162", "816") + " = " + U("27", "136") + " ≈ 0,199", "Iz vsake barve izberemo eno kroglico."),
    ],
)

p2b5 = naloga(
    "B5", "funkcije", 6,
    r"Rešite enačbo \(\cos x + \cos 2x = 0\).",
    r"\(x = \dfrac{\pi}{3} + 2k\pi\), \(x = -\dfrac{\pi}{3} + 2k\pi\), \(x = \pi + 2k\pi\); \(k \in \mathbb{Z}\)",
    [
        ("cos x + 2cos<sup>2</sup> x − 1 = 0", "cos 2x = cos²x − sin²x = 2cos²x − 1."),
        ("(2cos x − 1)(cos x + 1) = 0", "Kvadratna enačba za cos x."),
        ("!cos x = " + U("1", "2") + ":  x = ±" + U("π", "3") + " + 2kπ", ""),
        ("!cos x = −1:  x = π + 2kπ,  k ∈ ℤ", ""),
    ],
    snov=FUN + "kotne_razlaga.html",
)

p2b6 = naloga(
    "B6", "diferencialni_racun", 7,
    r"Dani sta funkciji \(f\) in \(g\) s predpisoma \(f(x) = 2x^3\) in \(g(x) = x^2 + 1\). Dokažite, da se grafa funkcij \(f\) in \(g\) sekata samo v točki z absciso \(x = 1\). "
    r"Izračunajte kot, pod katerim se sekata grafa funkcij \(f\) in \(g\). Kot zaokrožite na minuto.",
    r"\(\varphi \approx 17°6'\)",
    [
        ("2x<sup>3</sup> − x<sup>2</sup> − 1 = 0", "Izenačimo predpisa."),
        ("(x − 1)(2x<sup>2</sup> + x + 1) = 0", "x = 1 je rešitev; delimo s Hornerjevim algoritmom."),
        ("D = 1 − 8 = −7 < 0", "Kvadratni faktor nima realnih ničel, zato je x = 1 edino presečišče."),
        ("k<sub>1</sub> = f′(1) = 6,  k<sub>2</sub> = g′(1) = 2", "Kot med grafoma je kot med tangentama v presečišču."),
        ("tan φ = |" + U("k<sub>1</sub> − k<sub>2</sub>", "1 + k<sub>1</sub>k<sub>2</sub>") + "| = " + U("4", "13"), ""),
        ("!φ ≈ 17°6′", ""),
    ],
)

vr2c1 = naloga(
    "C1", "zaporedja_vrste", 10,
    r"Rešite naslednje naloge iz obrestnoobrestnega računa. Rezultate zaokrožite na stotinko evrov. V vseh nalogah gre za obrestno obrestovanje z letnim pripisom obresti in letno obrestno mero 1,5 %."
    r"<br>1.1. V začetku leta 2000 smo imeli na računu 580 €. Koliko smo imeli na računu 11 let kasneje, če medtem nismo opravili nobenega dviga in nobenega pologa? (3 točke)"
    r"<br>1.2. Pet let zapored smo na začetku vsakega leta v banko vložili 180 €. Koliko je znašala skupna privarčevana vsota šest let po zadnji vlogi? (3 točke)"
    r"<br>1.3. V začetku leta 2009 smo najeli posojilo v višini 18000 €. Odplačali smo ga z dvanajstimi enakimi letnimi obroki, prvič konec leta 2009. Kolikšen je bil obrok? (4 točke)",
    r"1.1. 683,21 € &nbsp; 1.2. 1014,07 € &nbsp; 1.3. 1650,24 €",
    [
        ("r = 1,015", "Obrestovalni faktor."),
        "## 1.1",
        ("!G = 580 · 1,015<sup>11</sup> ≈ 683,21 €", "G = G<sub>0</sub> r<sup>n</sup>."),
        "## 1.2",
        ("G<sub>5</sub> = 180 · " + U("r<sup>5</sup> − 1", "r − 1"), "Vrednost petih vlog na dan zadnje vloge (geometrijska vrsta)."),
        ("!G = G<sub>5</sub> · r<sup>6</sup> ≈ 1014,07 €", "Nato se šest let obrestuje."),
        "## 1.3",
        ("18000 · r<sup>12</sup> = a · " + U("r<sup>12</sup> − 1", "r − 1"), "Dolg čez 12 let je enak vrednosti vseh dvanajstih obrokov na koncu 12. leta."),
        ("!a = " + U("18000 · r<sup>12</sup>(r − 1)", "r<sup>12</sup> − 1") + " ≈ 1650,24 €", ""),
    ],
)


def _vr2c2(X, Y):
    return (crta(X, Y, -5, 1, 5, 1, RDECA, crtkano=True)
            + krivulja(X, Y, lambda x: 1 / (1 + math.exp(x)), -5, 5) + tocka(X, Y, 0, 0.5, "½", 5, -4))


vr2c2 = naloga(
    "C2", "diferencialni_racun", 10,
    r"Dana je funkcija \(g\colon \mathbb{R} \to \mathbb{R}\) s predpisom \(g(x) = \dfrac{1}{1 + \mathrm{e}^x}\) in trikrat odvedljiva funkcija \(f\), za katero velja \(f(1) = 2021\), \(f'(1) = 0\) in \(f''(1) = -2021\)."
    r"<br>2.1. Izračunajte \(\lim\limits_{x\to\infty} g(x)\) in \(\lim\limits_{x\to-\infty} g(x)\). Dokažite, da je funkcija \(g\) padajoča, in narišite njen graf. (5 točk)"
    r"<br>2.2. Iz družine funkcij \(\{G\colon \mathbb{R} \to \mathbb{R};\ G'(x) = g'(x)\) za vsak \(x \in \mathbb{R}\}\) določite tisto, za katero velja \(G(\ln 3) = 1\). (3 točke)"
    r"<br>2.3. Ali ima funkcija \(f\) v točki \(x = 1\) lokalni minimum? Odgovor utemeljite. (2 točki)",
    r"2.1. \(0\) in \(1\) &nbsp; 2.2. \(G(x) = \dfrac{1}{1 + \mathrm{e}^x} + \dfrac{3}{4}\) &nbsp; 2.3. Ne, v \(x = 1\) ima lokalni maksimum.",
    [
        "## 2.1",
        ("!" + LIM("x→∞") + " g(x) = 0,  " + LIM("x→−∞") + " g(x) = 1", "e<sup>x</sup> gre proti ∞ oziroma proti 0."),
        ("g′(x) = −" + U("e<sup>x</sup>", "(1 + e<sup>x</sup>)<sup>2</sup>") + " < 0", "Odvod je negativen za vsak x, zato je g padajoča."),
        ("@slika", mreza((-5, 5), (-1, 2), _vr2c2, sirina=320, visina=110)),
        "## 2.2",
        ("G(x) = g(x) + C", "Funkciji z enakim odvodom se razlikujeta za konstanto."),
        (U("1", "1 + 3") + " + C = 1  ⇒  C = " + U("3", "4"), "e<sup>ln 3</sup> = 3."),
        ("!G(x) = " + U("1", "1 + e<sup>x</sup>") + " + " + U("3", "4"), ""),
        "## 2.3",
        ("!Ne.", "f′(1) = 0 in f″(1) < 0, zato ima f v x = 1 lokalni maksimum, ne minimuma."),
    ],
)

# =================================================================== POLE
POLE = [
    ("osnovna", 1, [p1a1, p1a2, p1a3, p1a4, p1a5, p1a6, p1a7, p1a8, p1b1, p1b2, p1b3, p1b4, p1b5, p1b6]),
    ("osnovna", 2, [p2a1, p2a2, p2a3, p2a4, p2a5, p2a6, p2a7, p2a8, p2b1, p2b2, p2b3, p2b4, p2b5, p2b6]),
    ("visja", 1, [p1b1, p1b2, p1b3, p1b4, p1b5, p1b6, vr1c1, vr1c2]),
    ("visja", 2, [p2b1, p2b2, p2b3, p2b4, p2b5, p2b6, vr2c1, vr2c2]),
]
