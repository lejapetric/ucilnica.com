# Spomladanski rok 2025, prave pole RIC: M251-401-1-1, M251-401-1-2 (osnovna), M251-402-1-1, M251-402-1-2 (višja)
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M251-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, V, LIM, INT, MEJA, SISTEM, naloga, tabela, mreza, krivulja, tocka, svg, MODRA, RDECA
from slike import poligon

LETO, ROK = 2025, "spomladanski"
FUN = "/views/matematika/snov/funkcije/"
S3 = K("3")

# =================================================================== IZPITNA POLA 1 (brez računala)
p1a1 = naloga(
    "A1", "potence_koreni", 2,
    r"Izraz \(\dfrac{\left(a^3\right)^2}{a^8}\) zapišite v obliki \(a^m\), kjer je \(m\) celo število.",
    r"\(a^{-2}\)",
    [
        ("(a<sup>3</sup>)<sup>2</sup> = a<sup>6</sup>", "Potenco potenciramo tako, da eksponenta zmnožimo."),
        ("!" + U("a<sup>6</sup>", "a<sup>8</sup>") + " = a<sup>6 − 8</sup> = a<sup>−2</sup>", "Potenci z enako osnovo delimo tako, da eksponenta odštejemo."),
    ],
)

p1a2 = naloga(
    "A2", "funkcije", 2,
    r"Rešite enačbo \(2 \cdot \left(\dfrac{1}{3}\right)^x = 54\).",
    r"\(x = -3\)",
    [
        ("(" + U("1", "3") + ")<sup>x</sup> = 27", "Delimo z 2."),
        ("3<sup>−x</sup> = 3<sup>3</sup>", "1/3 = 3⁻¹ in 27 = 3³: obe strani zapišemo s potenco z osnovo 3."),
        ("!−x = 3  ⇒  x = −3", "Izenačimo eksponenta."),
    ],
    snov=FUN + "eksponentna_razlaga.html",
)


def _kompleksna(X, Y):
    return (f'<line x1="{X(0):.1f}" y1="{Y(0):.1f}" x2="{X(-2):.1f}" y2="{Y(1):.1f}" stroke="{MODRA}" stroke-width="2"/>'
            + tocka(X, Y, -2, 1, "w = −2 + i", -10, -8))


p1a3 = naloga(
    "A3", "stevilske_mnozice", 3,
    r"Naj bo \(z = 4 - \mathrm{i}\). Z računom pokažite, da je število \(w = \dfrac{1}{4}\bar{z} - \dfrac{3}{4}z\) enako "
    r"\(w = -2 + \mathrm{i}\). Število \(w\) predstavite v kompleksni ravnini.",
    r"\(w = \dfrac{4 + \mathrm{i}}{4} - \dfrac{3(4 - \mathrm{i})}{4} = -2 + \mathrm{i}\); točka \((-2, 1)\) v kompleksni ravnini",
    [
        ("z̄ = 4 + i", "Konjugirano število: imaginarnemu delu spremenimo predznak."),
        ("w = " + U("4 + i", "4") + " − " + U("3(4 − i)", "4") + " = " + U("4 + i − 12 + 3i", "4"), "Vstavimo in razširimo na skupni imenovalec."),
        ("!w = " + U("−8 + 4i", "4") + " = −2 + i", ""),
        ("@slika", mreza((-4, 3), (-2, 3), _kompleksna, sirina=240)),
        (None, "Realni del −2 nanesemo na realno (vodoravno) os, imaginarni del 1 na imaginarno (navpično) os."),
    ],
)

p1a4 = naloga(
    "A4", "stoznice", 3,
    r"Izračunajte abscisi presečišč premice \(y = 2x\) in krožnice \(x^2 + y^2 = 5\).",
    r"\(x_1 = 1\), \(x_2 = -1\)",
    [
        ("x<sup>2</sup> + (2x)<sup>2</sup> = 5", "Presečišča: y iz enačbe premice vstavimo v enačbo krožnice."),
        ("5x<sup>2</sup> = 5  ⇒  x<sup>2</sup> = 1", ""),
        ("!x<sub>1</sub> = 1,  x<sub>2</sub> = −1", ""),
    ],
)

p1a5 = naloga(
    "A5", "geometrija_ravnina_prostor", 2,
    r"Na skici je štirikotnik \(ABCD\) s kotom \(70^\circ\) pri oglišču \(A\) in \(101^\circ\) pri oglišču \(C\). "
    r"Izračunajte kota \(\beta\) (pri \(B\)) in \(\gamma\) (pri \(D\)), če je \(\gamma = 2\beta\)."
    + poligon([(20, 150), (240, 150), (200, 50), (80, 15)],
              [(4, 165, "A"), (244, 165, "B"), (206, 44, "C"), (70, 12, "D"), (40, 140, "70°"), (172, 70, "101°"), (215, 138, "β"), (88, 34, "γ")],
              sirina=270, visina=175),
    r"\(\beta = 63^\circ\), \(\gamma = 126^\circ\)",
    [
        ("70° + β + 101° + 2β = 360°", "Vsota notranjih kotov štirikotnika je 360°."),
        ("3β = 189°", ""),
        ("!β = 63°,  γ = 126°", ""),
    ],
)

p1a6 = naloga(
    "A6", "integralski_racun", 3,
    r"Izračunajte nedoločeni integral \(\displaystyle\int \left(4 + x^2 + \sin x\right) \mathrm{d}x\).",
    r"\(4x + \dfrac{x^3}{3} - \cos x + C\)",
    [
        ("∫ 4 dx = 4x,  ∫ x<sup>2</sup> dx = " + U("x<sup>3</sup>", "3") + ",  ∫ sin x dx = −cos x", "Integral vsote je vsota integralov; za potence ∫xⁿdx = xⁿ⁺¹/(n + 1)."),
        ("!4x + " + U("x<sup>3</sup>", "3") + " − cos x + C", "Ne pozabimo na konstanto C."),
    ],
)

p1a7 = naloga(
    "A7", "geometrijski_liki_telesa", 3,
    r"Izračunajte površino enakostraničnega valja s polmerom osnovne ploskve \(r = 3\).",
    r"\(P = 54\pi\)",
    [
        ("v = 2r = 6", "Enakostranični valj: osni presek je kvadrat, višina je enaka premeru."),
        ("P = 2πr<sup>2</sup> + 2πrv = 18π + 36π", "Površina valja: dve osnovni ploskvi in plašč."),
        ("!P = 54π", ""),
    ],
)


def _p1a8(X, Y):
    pts = [(0, 3), (4, 4), (5, 2), (2, 0)]
    return f'<polygon points="{" ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in pts)}" fill="currentColor" fill-opacity="0.25" stroke="currentColor" stroke-width="1.6"/>'


p1a8 = naloga(
    "A8", ["pravokotni_koordinatni_sistem_ravnina", "geometrijski_liki_telesa"], 2,
    r"Izračunajte ploščino osenčenega lika na sliki." + mreza((0, 6), (0, 5), _p1a8, sirina=240),
    r"\(S = 11\)",
    [
        ("A(0, 3), B(4, 4), C(5, 2), D(2, 0)", "Z mreže odčitamo oglišča."),
        ("S<sub>pravokotnika</sub> = 5 · 4 = 20", "Lik dopolnimo do pravokotnika 0 ≤ x ≤ 5, 0 ≤ y ≤ 4."),
        ("S<sub>trikotnikov</sub> = " + U("4 · 1", "2") + " + " + U("1 · 2", "2") + " + " + U("3 · 2", "2") + " + " + U("2 · 3", "2") + " = 2 + 1 + 3 + 3 = 9",
         "Od pravokotnika odštejemo štiri pravokotne trikotnike v vogalih."),
        ("!S = 20 − 9 = 11", ""),
    ],
)

# ------------------------------------------------------------------- B) krajše strukturirane naloge
p1b1 = naloga(
    "B1", "mnozice", 7,
    r"Naj bo \(\mathcal{A}\) množica vseh praštevil, manjših od 20, \(\mathcal{B}\) množica vseh deliteljev števila 12 in "
    r"\(\mathcal{C}\) množica vseh večkratnikov števila 3, manjših od 20. Zapišite množice \(\mathcal{A}\), \(\mathcal{B}\), "
    r"\(\mathcal{C}\), \(\mathcal{A} \cap \mathcal{B}\) in \(\mathcal{B} \cup \mathcal{C}\).",
    r"\(\mathcal{A} = \{2, 3, 5, 7, 11, 13, 17, 19\}\), \(\mathcal{B} = \{1, 2, 3, 4, 6, 12\}\), \(\mathcal{C} = \{3, 6, 9, 12, 15, 18\}\), "
    r"\(\mathcal{A} \cap \mathcal{B} = \{2, 3\}\), \(\mathcal{B} \cup \mathcal{C} = \{1, 2, 3, 4, 6, 9, 12, 15, 18\}\)",
    [
        ("!𝒜 = {2, 3, 5, 7, 11, 13, 17, 19}", "Praštevila imajo natanko dva delitelja; 1 ni praštevilo."),
        ("!ℬ = {1, 2, 3, 4, 6, 12}", "Med delitelje štejemo tudi 1 in 12."),
        ("!𝒞 = {3, 6, 9, 12, 15, 18}", "Večkratniki 3, manjši od 20 (pozitivni)."),
        ("!𝒜 ∩ ℬ = {2, 3}", "Skupni elementi."),
        ("!ℬ ∪ 𝒞 = {1, 2, 3, 4, 6, 9, 12, 15, 18}", "Vsi elementi iz ℬ ali 𝒞, vsak le enkrat."),
    ],
)

p1b2 = naloga(
    "B2", "algebrski_izrazi_enacbe_neenacbe", 7,
    r"Izračunajte diskriminante in poiščite vse rešitve kvadratnih enačb. Rezultate zapišite v preglednico."
    + tabela(["Enačba", "Diskriminanta", "Rešitve enačbe"],
             [[r"\(x^2 - 6x + 9 = 0\)", "", ""], [r"\(x^2 - 3x - 10 = 0\)", "", ""], [r"\(x^2 - 6x + 10 = 0\)", "", ""]]),
    r"\(D_1 = 0\), \(x_{1,2} = 3\); \(D_2 = 49\), \(x_1 = 5\), \(x_2 = -2\); \(D_3 = -4\), \(x_{1,2} = 3 \pm \mathrm{i}\)",
    [
        ("D = b<sup>2</sup> − 4ac", "Diskriminanta; rešitve so x = (−b ± √D)/(2a)."),
        ("!D<sub>1</sub> = 36 − 36 = 0,  x<sub>1,2</sub> = 3", "D = 0: ena dvojna rešitev, (x − 3)² = 0."),
        ("!D<sub>2</sub> = 9 + 40 = 49,  x<sub>1,2</sub> = " + U("3 ± 7", "2") + ":  x<sub>1</sub> = 5,  x<sub>2</sub> = −2", ""),
        ("!D<sub>3</sub> = 36 − 40 = −4,  x<sub>1,2</sub> = " + U("6 ± 2i", "2") + " = 3 ± i", "D < 0: rešitvi sta konjugirani kompleksni števili, √−4 = 2i."),
    ],
)


def _p1b3():
    cx, cy, r = 150, 120, 95
    ax, ay = cx - r * math.sqrt(3) / 2, cy - r / 2
    bx, by = cx + r / 2, cy + r * math.sqrt(3) / 2
    d = [f'<line x1="20" y1="{cy}" x2="290" y2="{cy}" stroke="currentColor"/><line x1="{cx}" y1="12" x2="{cx}" y2="232" stroke="currentColor"/>',
         f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="currentColor" stroke-width="1.5"/>',
         f'<polygon points="{cx},{cy} {ax:.1f},{ay:.1f} {ax:.1f},{cy}" fill="currentColor" fill-opacity="0.15" stroke="currentColor"/>',
         f'<line x1="{cx}" y1="{cy}" x2="{bx:.1f}" y2="{by:.1f}" stroke="currentColor"/>',
         f'<text x="{ax - 64:.1f}" y="{ay - 4:.1f}" font-size="11" fill="currentColor">A(−√3/2, 1/2)</text>',
         f'<text x="{ax - 4:.1f}" y="{cy - 6}" font-size="11" fill="currentColor">A′</text>',
         f'<text x="{cx + 4}" y="{cy - 6}" font-size="11" fill="currentColor">C(0, 0)</text>',
         f'<text x="{cx + 12}" y="{cy + 20}" font-size="11" fill="currentColor">α = 60°</text>',
         f'<text x="{bx + 4:.1f}" y="{by + 4:.1f}" font-size="11" fill="currentColor">B(x₁, y₁)</text>',
         f'<text x="{cx + r + 4}" y="{cy + 14}" font-size="10" fill="currentColor">1</text>',
         f'<text x="{cx - r - 12}" y="{cy + 14}" font-size="10" fill="currentColor">−1</text>']
    return svg(300, 240, "".join(d), "Enotska krožnica s točkama A in B")


p1b3 = naloga(
    "B3", ["geometrijski_liki_telesa", "funkcije"], 5,
    r"Na sliki je narisana krožnica s središčem v izhodišču koordinatnega sistema in polmerom 1. Točki \(A\) in \(B\) ležita na "
    r"krožnici, točka \(A'\) je pravokotna projekcija točke \(A\) na abscisno os, točka \(C\) pa izhodišče koordinatnega sistema."
    + _p1b3() + r"Izračunajte natančni vrednosti neznanih koordinat \(x_1\) in \(y_1\) točke \(B\) na sliki. (2 točki)"
    r"<br>Natančno izračunajte obseg in ploščino trikotnika \(\triangle CAA'\). (3 točke)",
    r"\(x_1 = \dfrac{1}{2}\), \(y_1 = -\dfrac{\sqrt{3}}{2}\); \(o = \dfrac{3 + \sqrt{3}}{2}\), \(S = \dfrac{\sqrt{3}}{8}\)",
    [
        ("!x<sub>1</sub> = cos 60° = " + U("1", "2") + ",  y<sub>1</sub> = −sin 60° = −" + U(S3, "2"), "Točka na enotski krožnici ima koordinati (cos φ, sin φ); B leži 60° pod abscisno osjo, zato je y₁ negativna."),
        ("|CA′| = " + U(S3, "2") + ",  |AA′| = " + U("1", "2") + ",  |CA| = 1", "Dolžini katet sta absolutni vrednosti koordinat točke A, hipotenuza je polmer."),
        ("!o = " + U(S3, "2") + " + " + U("1", "2") + " + 1 = " + U("3 + " + S3, "2"), ""),
        ("!S = " + U("1", "2") + " · " + U(S3, "2") + " · " + U("1", "2") + " = " + U(S3, "8"), "Ploščina pravokotnega trikotnika: polovica produkta katet."),
    ],
)

p1b4 = naloga(
    "B4", "funkcije", 6,
    r"Naj bosta \(a = \log_5 2\) in \(b = \log_5 3\). Logaritme \(\log_5 6\), \(\log_5 2\sqrt{3}\) in \(\log_5 0{,}\overline{3}\) izrazite z \(a\) in \(b\).",
    r"\(\log_5 6 = a + b\), \(\log_5 2\sqrt{3} = a + \dfrac{b}{2}\), \(\log_5 0{,}\overline{3} = -b\)",
    [
        ("!log<sub>5</sub> 6 = log<sub>5</sub> (2 · 3) = a + b", "Logaritem produkta je vsota logaritmov."),
        ("!log<sub>5</sub> 2" + S3 + " = log<sub>5</sub> 2 + " + U("1", "2") + " log<sub>5</sub> 3 = a + " + U("b", "2"), "√3 = 3^(1/2); logaritem potence: eksponent gre pred logaritem."),
        ("!log<sub>5</sub> 0,<span style=\"text-decoration:overline\">3</span> = log<sub>5</sub> " + U("1", "3") + " = log<sub>5</sub> 3<sup>−1</sup> = −b", "0,333… = 1/3."),
    ],
    snov=FUN + "logaritemska_razlaga.html",
)

p1b5 = naloga(
    "B5", "diferencialni_racun", 7,
    r"Dana je funkcija \(f(x) = \dfrac{x^2}{x - 2}\). Izračunajte stacionarni točki funkcije \(f\). Zapišite enačbo tangente na "
    r"graf funkcije \(f\) v točki z absciso \(-2\).",
    r"stacionarni točki \(T_1(0, 0)\) in \(T_2(4, 8)\); tangenta \(y = \dfrac{3}{4}x + \dfrac{1}{2}\)",
    [
        ("f′(x) = " + U("2x(x − 2) − x<sup>2</sup>", "(x − 2)<sup>2</sup>") + " = " + U("x<sup>2</sup> − 4x", "(x − 2)<sup>2</sup>"), "Odvod količnika: (u′v − uv′)/v²."),
        ("x<sup>2</sup> − 4x = x(x − 4) = 0", "Stacionarne točke: f′(x) = 0 (števec je 0)."),
        ("!T<sub>1</sub>(0, 0),  T<sub>2</sub>(4, 8)", "f(0) = 0, f(4) = 16/2 = 8."),
        ("f(−2) = " + U("4", "−4") + " = −1,  k = f′(−2) = " + U("4 + 8", "16") + " = " + U("3", "4"), "Dotikališče T(−2, −1) in smerni koeficient tangente."),
        ("y + 1 = " + U("3", "4") + "(x + 2)", "Enačba premice skozi točko s smernim koeficientom k."),
        ("!y = " + U("3", "4") + "x + " + U("1", "2"), ""),
    ],
)

p1b6 = naloga(
    "B6", "stoznice", 8,
    r"Premica z enačbo \(y = 2x\) je asimptota hiperbole s središčem v točki \(S(0, 0)\). Gorišči hiperbole ležita na abscisni osi, "
    r"točka \(A\left(\sqrt{6}, 2\sqrt{3}\right)\) pa leži na hiperboli. Zapišite enačbo hiperbole."
    r"<br>Dano hiperbolo prezrcalimo preko simetrale lihih kvadrantov. Zapišite enačbo prezrcaljene hiperbole.",
    r"\(\dfrac{x^2}{3} - \dfrac{y^2}{12} = 1\); prezrcaljena: \(\dfrac{y^2}{3} - \dfrac{x^2}{12} = 1\) oziroma \(\dfrac{x^2}{12} - \dfrac{y^2}{3} = -1\)",
    [
        (U("x<sup>2</sup>", "a<sup>2</sup>") + " − " + U("y<sup>2</sup>", "b<sup>2</sup>") + " = 1,  " + U("b", "a") + " = 2", "Gorišči na osi x; asimptoti sta y = ±(b/a)x."),
        (U("6", "a<sup>2</sup>") + " − " + U("12", "4a<sup>2</sup>") + " = 1", "Vstavimo b² = 4a² in koordinati točke A."),
        (U("3", "a<sup>2</sup>") + " = 1  ⇒  a<sup>2</sup> = 3,  b<sup>2</sup> = 12", ""),
        ("!" + U("x<sup>2</sup>", "3") + " − " + U("y<sup>2</sup>", "12") + " = 1", ""),
        ("!" + U("y<sup>2</sup>", "3") + " − " + U("x<sup>2</sup>", "12") + " = 1", "Zrcaljenje čez simetralo lihih kvadrantov (y = x) zamenja x in y."),
    ],
)

# ------------------------------------------------------------------- C) višja raven, pola 1
def _sestkotnik():
    s = 70
    ogl = [(0, 0), (s, 0), (s * 1.5, -s * math.sqrt(3) / 2), (s, -s * math.sqrt(3)), (0, -s * math.sqrt(3)), (-s / 2, -s * math.sqrt(3) / 2)]
    ox, oy = 90, 150
    p = [(ox + x, oy + y) for x, y in ogl]
    d = [f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in p)}" fill="none" stroke="currentColor" stroke-width="1.5"/>',
         f'<line x1="{p[0][0]}" y1="{p[0][1]}" x2="{p[1][0]}" y2="{p[1][1]}" stroke="{MODRA}" stroke-width="2.5"/>',
         f'<line x1="{p[1][0]}" y1="{p[1][1]}" x2="{p[2][0]:.1f}" y2="{p[2][1]:.1f}" stroke="{MODRA}" stroke-width="2.5"/>']
    for (x, y), n, dx, dy in zip(p, "ABCDEF", [-10, 4, 6, 4, -12, -14], [14, 14, 4, -4, -4, 4]):
        d.append(f'<text x="{x + dx:.1f}" y="{y + dy:.1f}" font-size="13" font-style="italic" fill="currentColor">{n}</text>')
    tx, ty = (p[3][0] + p[4][0]) / 2, p[3][1]
    d.append(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="2.5" fill="currentColor"/><text x="{tx - 4:.1f}" y="{ty - 6:.1f}" font-size="13" font-style="italic" fill="currentColor">T</text>')
    d.append(f'<text x="{ox + 30}" y="{oy - 6}" font-size="13" fill="{MODRA}"><tspan font-style="italic" font-weight="bold">a</tspan></text><text x="{ox + 94}" y="{oy - 24}" font-size="13" fill="{MODRA}"><tspan font-style="italic" font-weight="bold">b</tspan></text>')
    return svg(260, 175, "".join(d), "Pravilni šestkotnik ABCDEF z vektorjema a in b")


vr1c1 = naloga(
    "C1", "vektorji_ravnina_prostor", 10,
    r"Na sliki sta narisana vektorja \(\vec{a} = \overrightarrow{AB}\) in \(\vec{b} = \overrightarrow{BC}\). Lik \(ABCDEF\) je pravilni "
    r"šestkotnik s stranicami dolžine ena. Točka \(T\) je razpolovišče daljice \(DE\)." + _sestkotnik()
    + r"1.1. Izrazite vektorja \(\overrightarrow{AC}\) in \(\overrightarrow{BT}\) kot linearni kombinaciji vektorjev \(\vec{a}\) in \(\vec{b}\) "
    r"ter izračunajte dolžino daljice \(|BT|\). (2 točki)"
    r"<br>1.2. Daljici \(AC\) in \(BT\) se sekata v točki \(U\). Izračunajte razmerje \(|AU| : |UC|\). (4 točke)"
    r"<br>1.3. Naj bosta \(\vec{u} = \vec{a} + \vec{b}\) in \(\vec{w} = 2\vec{b} - \dfrac{3}{2}\vec{a}\). Vektor \(\dfrac{7}{2}\vec{a} - \dfrac{7}{2}\vec{b}\) "
    r"izrazite kot linearno kombinacijo vektorjev \(\vec{u}\) in \(\vec{w}\). (4 točke)",
    r"1.1. \(\overrightarrow{AC} = \vec{a} + \vec{b}\), \(\overrightarrow{BT} = 2\vec{b} - \dfrac{3}{2}\vec{a}\), \(|BT| = \dfrac{\sqrt{13}}{2}\) &nbsp; "
    r"1.2. \(4 : 3\) &nbsp; 1.3. \(\dfrac{1}{2}\vec{u} - 2\vec{w}\)",
    [
        "## 1.1",
        ("!" + V("AC") + " = " + V("a") + " + " + V("b"), "Pot od A do C gre čez B."),
        (V("AD") + " = 2" + V("b") + ",  " + V("ED") + " = " + V("a"), "V pravilnem šestkotniku je glavna diagonala AD vzporedna z BC in dvakrat daljša; ED je vzporeden z AB."),
        ("!" + V("BT") + " = −" + V("a") + " + 2" + V("b") + " − " + U("1", "2") + V("a") + " = 2" + V("b") + " − " + U("3", "2") + V("a"), "BT = BA + AD + DT, DT = −½ED."),
        (V("a") + " · " + V("b") + " = 1 · 1 · cos 60° = " + U("1", "2"), "Zunanji kot šestkotnika je 60°, zato je kot med a in b enak 60°."),
        ("|" + V("BT") + "|<sup>2</sup> = 4 + " + U("9", "4") + " − 2 · 2 · " + U("3", "2") + " · " + U("1", "2") + " = " + U("13", "4"), "|BT|² = BT · BT, razširimo po distributivnosti."),
        ("!|BT| = " + U(K("13"), "2"), ""),
        "## 1.2",
        ("m(" + V("a") + " + " + V("b") + ") = " + V("a") + " + n(2" + V("b") + " − " + U("3", "2") + V("a") + ")", "AU = m·AC in AU = AB + BU = a + n·BT."),
        (SISTEM("m = 1 − " + U("3", "2") + "n", "m = 2n"), "a in b sta nekolinearna, zato primerjamo koeficiente."),
        ("n = " + U("2", "7") + ",  m = " + U("4", "7"), ""),
        ("!|AU| : |UC| = " + U("4", "7") + " : " + U("3", "7") + " = 4 : 3", ""),
        "## 1.3",
        (U("7", "2") + V("a") + " − " + U("7", "2") + V("b") + " = λ(" + V("a") + " + " + V("b") + ") + μ(2" + V("b") + " − " + U("3", "2") + V("a") + ")", ""),
        (SISTEM("λ − " + U("3", "2") + "μ = " + U("7", "2"), "λ + 2μ = −" + U("7", "2")), "Primerjamo koeficiente pri a in pri b."),
        ("μ = −2,  λ = " + U("1", "2"), "Enačbi odštejemo: −(7/2)μ = 7."),
        ("!" + U("7", "2") + V("a") + " − " + U("7", "2") + V("b") + " = " + U("1", "2") + V("u") + " − 2" + V("w"), ""),
    ],
)


def _c2f(x):
    if 0 <= x < 4:
        return -math.sqrt(max(0.0, -x * x + 4 * x))
    if 4 <= x < 5:
        return 3 * x - 12
    if 5 <= x <= 6:
        return -3 * x + 18
    return None


def _c2_graf(X, Y):
    return (krivulja(X, Y, lambda x: _c2f(x), 0, 3.999, n=400) + krivulja(X, Y, lambda x: _c2f(x), 4, 6)
            + tocka(X, Y, 0, 0) + tocka(X, Y, 4, 0) + tocka(X, Y, 5, 3) + tocka(X, Y, 6, 0))


vr1c2 = naloga(
    "C2", ["funkcije", "diferencialni_racun", "integralski_racun"], 10,
    r"Funkcija \(f\) je podana s predpisom \(f(x) = \begin{cases} -\sqrt{-x^2 + 4x}; & 0 \le x < 4 \\ 3x - 12; & 4 \le x < 5 \\ -3x + 18; & 5 \le x \le 6 \end{cases}\). "
    r"V spodnjem koordinatnem sistemu je narisan njen graf." + mreza((-1, 7), (-3, 4), _c2_graf, sirina=300)
    + r"2.1. V preglednico zapišite ustrezne vrednosti (prva vrstica je že izpolnjena). (7 točk)"
    + tabela(["Izraz", "Vrednost"], [[r"\(\int_0^6 f(x)\,\mathrm{d}x\)", r"\(-2\pi + 3\)"], [r"\(f\left(\frac{1}{2}\right)\)", ""], [r"\(f\left(\frac{11}{2}\right)\)", ""],
                                    [r"\(f'(1)\)", ""], [r"\(f'\left(\frac{11}{2}\right)\)", ""], [r"\(f''\left(\frac{9}{2}\right)\)", ""],
                                    [r"\(\int_0^2 f(x)\,\mathrm{d}x\)", ""], [r"\(\int_4^6 f(x)\,\mathrm{d}x\)", ""]])
    + r"2.2. Naj bo \(g: \mathbb{R} \to [-2, 3]\) periodična funkcija z osnovno periodo 6, ki je na intervalu \([0, 6]\) enaka funkciji \(f\). "
    r"Izračunajte \(\displaystyle\int_{-2022}^{2022} g(x)\,\mathrm{d}x\). Ali je funkcija \(g\) soda? Utemeljite. Zapišite intervale, na katerih je funkcija \(g\) padajoča. (3 točke)",
    r"2.1. \(f\left(\frac{1}{2}\right) = -\frac{\sqrt{7}}{2}\), \(f\left(\frac{11}{2}\right) = \frac{3}{2}\), \(f'(1) = -\frac{\sqrt{3}}{3}\), "
    r"\(f'\left(\frac{11}{2}\right) = -3\), \(f''\left(\frac{9}{2}\right) = 0\), \(\int_0^2 f = -\pi\), \(\int_4^6 f = 3\) &nbsp; "
    r"2.2. \(674(3 - 2\pi)\); \(g\) ni soda (npr. \(g(-2) = 0\), \(g(2) = -2\)); padajoča na \([5 + 6k, 8 + 6k]\), \(k \in \mathbb{Z}\)",
    [
        "## 2.1",
        ("!f(" + U("1", "2") + ") = −" + K("−" + U("1", "4") + " + 2") + " = −" + U(K("7"), "2"), "1/2 je v prvem delu predpisa."),
        ("!f(" + U("11", "2") + ") = −" + U("33", "2") + " + 18 = " + U("3", "2"), "11/2 je v tretjem delu."),
        ("f′(x) = −" + U("−2x + 4", "2" + K("−x<sup>2</sup> + 4x")), "Odvod korena: (√u)′ = u′/(2√u)."),
        ("!f′(1) = −" + U("2", "2" + S3) + " = −" + U(S3, "3"), ""),
        ("!f′(" + U("11", "2") + ") = −3", "Smerni koeficient premice v tretjem delu."),
        ("!f″(" + U("9", "2") + ") = 0", "Na (4, 5) je f premica, drugi odvod premice je 0."),
        ("!" + INT("2", "0") + " f(x) dx = −π", "Graf na [0, 4] je spodnja polkrožnica s središčem (2, 0) in polmerom 2; na [0, 2] je četrtina kroga s ploščino π, pod osjo x."),
        ("!" + INT("6", "4") + " f(x) dx = " + U("2 · 3", "2") + " = 3", "Trikotnik nad osjo x z osnovnico 2 in višino 3."),
        "## 2.2",
        ("4044 = 674 · 6", "Interval [−2022, 2022] je dolg 4044, kar je 674 osnovnih period."),
        ("!" + INT("2022", "−2022") + " g(x) dx = 674 · (3 − 2π)", "Integral čez vsako celo periodo je enak integralu na [0, 6]."),
        ("!g(−2) = g(4) = 0 ≠ g(2) = −2  ⇒  g ni soda", "Soda funkcija bi morala imeti g(−x) = g(x)."),
        ("!padajoča na [5 + 6k, 8 + 6k], k ∈ ℤ", "f pada na [5, 6] in na [0, 2]; zaradi periodičnosti se ta dela stakneta v [5, 8]."),
    ],
)

# =================================================================== IZPITNA POLA 2 (z računalom)
p2a1 = naloga(
    "A1", "funkcije", 2,
    r"Določite tako realno število \(n\), da bo premica \(y = -\dfrac{1}{2}x + n\) sekala abscisno os pri 5.",
    r"\(n = \dfrac{5}{2}\)",
    [
        ("0 = −" + U("1", "2") + " · 5 + n", "Premica gre skozi točko (5, 0)."),
        ("!n = " + U("5", "2"), ""),
    ],
    snov=FUN + "linearna_razlaga.html",
)

p2a2 = naloga(
    "A2", "stevilske_mnozice", 3,
    r"Novakovi imajo vrt pravokotne oblike, dolg 10 m in širok 8 m. Vrt bodo po dolžini povečali za 12 %, po širini pa zmanjšali "
    r"za 8 %. Kakšne bodo dimenzije novega vrta? Za koliko kvadratnih metrov se bo spremenila površina njihovega vrta?",
    r"nova dolžina \(11{,}2\) m, nova širina \(7{,}36\) m, površina se poveča za \(2{,}432\ \mathrm{m}^2\)",
    [
        ("!10 · 1,12 = 11,2 m", "Povečanje za 12 %: pomnožimo z 1,12."),
        ("!8 · 0,92 = 7,36 m", "Zmanjšanje za 8 %: pomnožimo z 0,92."),
        ("11,2 · 7,36 = 82,432 m<sup>2</sup>,  10 · 8 = 80 m<sup>2</sup>", ""),
        ("!82,432 − 80 = 2,432 m<sup>2</sup>", "Površina se poveča za 2,432 m²."),
    ],
)

p2a3 = naloga(
    "A3", "statistika", 2,
    r"V avtomobilskem salonu so v prvih štirih mesecih leta prodali povprečno 5,5 avtomobila na mesec, do konca leta pa še 62 avtomobilov. "
    r"Izračunajte, kolikšno je bilo mesečno povprečje prodanih avtomobilov v tem salonu.",
    "Mesečno povprečje je bilo 7 avtomobilov.",
    [
        ("4 · 5,5 = 22", "V prvih štirih mesecih so prodali 22 avtomobilov."),
        (U("22 + 62", "12") + " = " + U("84", "12"), "Povprečje za vse leto: vsi prodani avtomobili, deljeno z 12 meseci."),
        ("!= 7", ""),
    ],
)


def _kubicna(X, Y):
    p = lambda x: 1.6 * (x + 0.9) * (x - 0.8) * (x - 1.25)
    return krivulja(X, Y, p, -1.4, 2.0)


p2a4 = naloga(
    "A4", "funkcije", 3,
    r"Na sliki je graf polinoma tretje stopnje. Odgovorite na zastavljena vprašanja tako, da obkrožite črko pred pravilnim odgovorom."
    + mreza((-2, 3), (-4, 5), _kubicna, sirina=200)
    + r"Koliko ničel ima polinom? A Nič. B Eno. C Dve. D Tri.<br>Kakšen je predznak vodilnega koeficienta? A Pozitiven. B Negativen."
    r"<br>Koliko stacionarnih točk ima? A Nič. B Eno. C Dve. D Tri.",
    "D (tri ničle), A (pozitiven), C (dve stacionarni točki)",
    [
        ("!D: tri ničle", "Graf seka abscisno os trikrat (dvakrat blizu x = 1, kjer se spusti tik pod os)."),
        ("!A: pozitiven", "Za velike x gre graf proti +∞."),
        ("!C: dve stacionarni točki", "Lokalni maksimum levo od osi y in lokalni minimum pri x ≈ 1."),
    ],
    snov=FUN + "polinomska_razlaga.html",
)

p2a5 = naloga(
    "A5", "kombinatorika", 2,
    r"Na koliko različnih načinov lahko v razredu s 24 dijaki izberemo tričlansko delegacijo?",
    r"\(2024\)",
    [
        ("(24 nad 3) = " + U("24 · 23 · 22", "3 · 2 · 1"), "Vrstni red v delegaciji ni pomemben: kombinacije brez ponavljanja."),
        ("!= 2024", ""),
    ],
)

p2a6 = naloga(
    "A6", "diferencialni_racun", 3,
    r"Zapišite odvode funkcij: \(f(x) = -3x^2\), \(g(x) = \cos x\), \(h(x) = 2\mathrm{e}^x\).",
    r"\(f'(x) = -6x\), \(g'(x) = -\sin x\), \(h'(x) = 2\mathrm{e}^x\)",
    [
        ("!f′(x) = −6x", "(xⁿ)′ = n·xⁿ⁻¹, konstanta ostane."),
        ("!g′(x) = −sin x", ""),
        ("!h′(x) = 2e<sup>x</sup>", "Odvod eˣ je eˣ."),
    ],
)

p2a7 = naloga(
    "A7", ["geometrijski_liki_telesa", "funkcije"], 3,
    r"Na stotinko stopinje natančno izračunajte največji kot enakokrakega trikotnika \(\triangle ABC\) z osnovnico "
    r"\(c = |AB| = 10\) cm in krakoma \(a = |AC| = |BC| = 7\) cm.",
    r"\(\gamma \approx 91{,}17^\circ\)",
    [
        (None, "Največji kot leži nasproti najdaljše stranice c, to je kot γ pri C."),
        ("cos γ = " + U("a<sup>2</sup> + b<sup>2</sup> − c<sup>2</sup>", "2ab") + " = " + U("49 + 49 − 100", "98") + " = −" + U("1", "49"), "Kosinusni izrek."),
        ("!γ ≈ 91,17°", ""),
    ],
)

p2a8 = naloga(
    "A8", "zaporedja_vrste", 2,
    r"V geometrijskem zaporedju sta \(a_1 = 4\) in \(a_4 = \dfrac{15}{4}\). Izračunajte količnik zaporedja.",
    r"\(q = \sqrt[3]{\dfrac{15}{16}} = \dfrac{\sqrt[3]{60}}{4} \approx 0{,}979\)",
    [
        ("a<sub>4</sub> = a<sub>1</sub>q<sup>3</sup>  ⇒  4q<sup>3</sup> = " + U("15", "4"), "Splošni člen geometrijskega zaporedja: aₙ = a₁qⁿ⁻¹."),
        ("q<sup>3</sup> = " + U("15", "16"), ""),
        ("!q = " + K(U("15", "16"), 3) + " ≈ 0,979", ""),
    ],
)


def _p2b1(X, Y):
    return (krivulja(X, Y, lambda x: -3, -2, 6) + krivulja(X, Y, lambda x: -2 * x + 3, -1, 4.5, RDECA)
            + f'<polygon points="{X(0):.1f},{Y(3):.1f} {X(0):.1f},{Y(-3):.1f} {X(3):.1f},{Y(-3):.1f}" fill="currentColor" fill-opacity="0.15"/>'
            + tocka(X, Y, 3, -3, "P(3, −3)", 4, 14))


p2b1 = naloga(
    "B1", ["funkcije", "pravokotni_koordinatni_sistem_ravnina"], 6,
    r"Narišite premici z enačbama \(y = -3\) in \(y = -2x + 3\) ter izračunajte ploščino trikotnika, ki ga premici oklepata z ordinatno osjo.",
    r"presečišče \(P(3, -3)\), \(S = 9\)",
    [
        ("@slika", mreza((-2, 6), (-5, 5), _p2b1, sirina=250)),
        (None, "y = −3 je vodoravna premica. Premica y = −2x + 3 gre skozi (0, 3) in pada za 2 na vsak korak v desno."),
        ("−3 = −2x + 3  ⇒  x = 3", "Presečišče premic: P(3, −3)."),
        ("osnovnica na osi y: od −3 do 3 = 6,  višina = 3", "Oglišča trikotnika so (0, 3), (0, −3) in P(3, −3); višina je razdalja P od osi y."),
        ("!S = " + U("6 · 3", "2") + " = 9", ""),
    ],
    snov=FUN + "linearna_razlaga.html",
)


def _p2b2_slika(z_resitvijo=False):
    ox, oy, e = 205, 150, 22  # e = ena enota
    bx, by = ox + 4 * e * math.cos(math.radians(120)), oy - 4 * e * math.sin(math.radians(120))
    d = [f'<line x1="{ox}" y1="{oy}" x2="{ox + 4 * e}" y2="{oy}" stroke="currentColor" stroke-width="1.8"/>',
         f'<line x1="{ox}" y1="{oy}" x2="{bx:.1f}" y2="{by:.1f}" stroke="currentColor" stroke-width="1.8"/>',
         f'<text x="{ox + 4 * e - 6}" y="{oy + 16}" font-size="13" fill="currentColor"><tspan font-style="italic" font-weight="bold">a</tspan></text>',
         f'<text x="{bx - 16:.1f}" y="{by:.1f}" font-size="13" fill="currentColor"><tspan font-style="italic" font-weight="bold">b</tspan></text>',
         f'<text x="{ox + 6}" y="{oy - 8}" font-size="11" fill="currentColor">120°</text>']
    if z_resitvijo:
        # c = −2a + ½b: najprej −2a, nato ½b
        x1, y1 = ox - 8 * e, oy
        x2, y2 = x1 + 2 * e * math.cos(math.radians(120)), y1 - 2 * e * math.sin(math.radians(120))
        d += [f'<line x1="{ox}" y1="{oy}" x2="{x1}" y2="{y1}" stroke="{RDECA}" stroke-dasharray="5 3"/>',
              f'<line x1="{x1}" y1="{y1}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{RDECA}" stroke-dasharray="5 3"/>',
              f'<line x1="{ox}" y1="{oy}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{MODRA}" stroke-width="2.2"/>',
              f'<text x="{x1 + 50}" y="{oy + 16}" font-size="12" fill="{RDECA}">−2a</text>',
              f'<text x="{x2 - 4:.1f}" y="{y2 - 6:.1f}" font-size="12" fill="{RDECA}">½b</text>',
              f'<text x="{(ox + x2) / 2:.1f}" y="{(oy + y2) / 2 - 6:.1f}" font-size="13" fill="{MODRA}"><tspan font-style="italic" font-weight="bold">c</tspan></text>']
    return svg(310, 175, "".join(d), "Vektorja a in b s kotom 120°")


p2b2 = naloga(
    "B2", "vektorji_ravnina_prostor", 8,
    r"Vektorja \(\vec{a}\) in \(\vec{b}\) na spodnji sliki sta dolga 4 enote, kot med njima pa je \(120^\circ\). Skicirajte vektor "
    r"\(\vec{c} = -2\vec{a} + \dfrac{1}{2}\vec{b}\) ter izračunajte skalarna produkta \(\vec{a} \cdot \vec{b}\) in \(\vec{a} \cdot \vec{c}\)." + _p2b2_slika(),
    r"\(\vec{a} \cdot \vec{b} = -8\), \(\vec{a} \cdot \vec{c} = -36\)",
    [
        ("@slika", _p2b2_slika(True)),
        (None, "Vektor c dobimo tako, da od začetka nanesemo −2a (dvakrat daljši, nasprotne smeri), nato ½b (polovica b)."),
        ("!" + V("a") + " · " + V("b") + " = 4 · 4 · cos 120° = 16 · (−" + U("1", "2") + ") = −8", "Skalarni produkt: |a||b|cos φ."),
        (V("a") + " · " + V("c") + " = −2 " + V("a") + " · " + V("a") + " + " + U("1", "2") + " " + V("a") + " · " + V("b"), "Distributivnost skalarnega produkta."),
        ("!= −2 · 16 + " + U("1", "2") + " · (−8) = −36", V("a") + " · " + V("a") + " = |a|² = 16."),
    ],
)

p2b3 = naloga(
    "B3", "verjetnostni_racun", 8,
    r"Dvakrat zapored vržemo pošteno igralno kocko. Izračunajte verjetnosti dogodkov:"
    r"<br>\(A\) – obakrat je padla šestica,<br>\(B\) – vsaj enkrat je padla šestica,<br>\(C\) – po obeh metih je vsota pik največ 5.",
    r"\(P(A) = \dfrac{1}{36}\), \(P(B) = \dfrac{11}{36}\), \(P(C) = \dfrac{5}{18}\)",
    [
        ("n = 6 · 6 = 36", "Vsi enako verjetni izidi (urejeni pari)."),
        ("!P(A) = " + U("1", "36"), "Ugoden je le izid (6, 6)."),
        ("P(B) = 1 − P(B′) = 1 − " + U("25", "36"), "Nasprotni dogodek: nobena šestica, 5 · 5 = 25 izidov."),
        ("!P(B) = " + U("11", "36"), ""),
        ("(1, 1–4), (2, 1–3), (3, 1–2), (4, 1): 4 + 3 + 2 + 1 = 10", "Preštejemo izide z vsoto največ 5."),
        ("!P(C) = " + U("10", "36") + " = " + U("5", "18"), ""),
    ],
)

p2b4 = naloga(
    "B4", ["zaporedja_vrste", "geometrijski_liki_telesa"], 6,
    r"Stranice trikotnika \(ABC\) tvorijo aritmetično zaporedje z diferenco 3. Izračunajte in zapišite dolžine stranic trikotnika "
    r"\(ABC\), če je njegov obseg enak 30. Na minuto natančno izračunajte še velikost največjega kota trikotnika \(ABC\).",
    r"dolžine stranic \(7\), \(10\) in \(13\); največji kot \(\approx 98^\circ 13'\)",
    [
        ("(a − 3) + a + (a + 3) = 30  ⇒  a = 10", "Stranice so a − 3, a, a + 3."),
        ("!7, 10, 13", ""),
        ("cos γ = " + U("7<sup>2</sup> + 10<sup>2</sup> − 13<sup>2</sup>", "2 · 7 · 10") + " = −" + U("20", "140") + " = −" + U("1", "7"), "Največji kot leži nasproti najdaljše stranice; kosinusni izrek."),
        ("!γ ≈ 98,21° ≈ 98° 13′", "0,213° · 60 ≈ 13′."),
    ],
)

p2b5 = naloga(
    "B5", "funkcije", 5,
    r"Vsaka od funkcij v preglednici ima natanko eno od naštetih lastnosti (soda, liha, naraščajoča, padajoča). Obkrožite jo. "
    r"Primer v prvi vrstici je rešen: \(f(x) = x^2 \sin x\) je liha."
    + tabela(["Funkcijski predpis", "Lastnost"], [[r"\(g(x) = 2^{-x}\)", ""], [r"\(h(x) = \cos x\)", ""], [r"\(t(x) = \log_2 x\)", ""],
                                                  [r"\(u(x) = |x| - 1\)", ""], [r"\(v(x) = x + \cos x\)", ""]]),
    r"\(g\): padajoča, \(h\): soda, \(t\): naraščajoča, \(u\): soda, \(v\): naraščajoča",
    [
        ("!g(x) = 2<sup>−x</sup> = (" + U("1", "2") + ")<sup>x</sup>: padajoča", "Eksponentna funkcija z osnovo med 0 in 1."),
        ("!h(x) = cos x: soda", "cos(−x) = cos x."),
        ("!t(x) = log<sub>2</sub> x: naraščajoča", "Osnova 2 > 1."),
        ("!u(x) = |x| − 1: soda", "|−x| = |x|."),
        ("!v(x) = x + cos x: naraščajoča", "v′(x) = 1 − sin x ≥ 0."),
    ],
)


def _p2b6(X, Y):
    f = lambda x: x ** 3 + 0.5
    pod = " ".join(f"{X(x / 40):.1f},{Y(f(x / 40)):.1f}" for x in range(41))
    return (f'<rect x="{X(0):.1f}" y="{Y(1.5):.1f}" width="{X(1) - X(0):.1f}" height="{Y(0) - Y(1.5):.1f}" fill="currentColor" fill-opacity="0.35"/>'
            + f'<polygon points="{X(0):.1f},{Y(0):.1f} {pod} {X(1):.1f},{Y(0):.1f}" fill="currentColor" fill-opacity="0.2"/>'
            + krivulja(X, Y, f, -1.4, 1.3)
            + f'<text x="{X(0.15):.1f}" y="{Y(1.2):.1f}" font-size="12" fill="currentColor">A</text>'
            + f'<text x="{X(0.7):.1f}" y="{Y(0.15):.1f}" font-size="12" fill="currentColor">B</text>')


p2b6 = naloga(
    "B6", "integralski_racun", 7,
    r"V koordinatnem sistemu je narisana krivulja z enačbo \(y = x^3 + a\). Označeni območji \(A\) in \(B\) v pravokotniku imata enako "
    r"ploščino. Izračunajte \(a\)." + mreza((-2, 2), (-2, 3), _p2b6, sirina=200),
    r"\(a = \dfrac{1}{2}\)",
    [
        ("S<sub>pravokotnika</sub> = 1 · (1 + a)", "Zgornje desno oglišče leži na krivulji: y(1) = 1 + a."),
        ("S<sub>B</sub> = " + INT("1", "0") + " (x<sup>3</sup> + a) dx = (" + U("x<sup>4</sup>", "4") + " + ax)" + MEJA("1", "0") + " = " + U("1", "4") + " + a", "Ploščina pod krivuljo na [0, 1]."),
        (U("1", "4") + " + a = " + U("1 + a", "2"), "A in B imata enako ploščino, zato je B polovica pravokotnika."),
        ("!a = " + U("1", "2"), ""),
    ],
)

# ------------------------------------------------------------------- C) višja raven, pola 2
vr2c1 = naloga(
    "C1", "zaporedja_vrste", 10,
    r"Dani sta zaporedji s splošnima členoma \(a_n = \sqrt{4n^2 - n}\) in \(b_n = 2n\)."
    r"<br>1.1. Koliko členov zaporedja s splošnim členom \(c_n = \dfrac{1}{a_n}\) je večjih od 0,01? (3 točke)"
    r"<br>1.2. Izračunajte limito zaporedja s splošnim členom \(d_n = a_n - b_n\). (3 točke)"
    r"<br>1.3. Dokažite, da je zaporedje s splošnim členom \(g_n = \dfrac{b_n}{a_n^2}\) padajoče. Določite natančno spodnjo in natančno zgornjo mejo tega zaporedja. (4 točke)",
    r"1.1. 50 členov &nbsp; 1.2. \(-\dfrac{1}{4}\) &nbsp; 1.3. \(g_n = \dfrac{2}{4n - 1}\) je padajoče; natančna spodnja meja \(0\), natančna zgornja meja \(\dfrac{2}{3}\)",
    [
        "## 1.1",
        (U("1", K("4n<sup>2</sup> − n")) + " > 0,01  ⇔  4n<sup>2</sup> − n < 10000", "Obe strani sta pozitivni: obrnemo in kvadriramo."),
        ("n < " + U("1 + " + K("160001"), "8") + " ≈ 50,125", "Pozitivna ničla kvadratne funkcije 4n² − n − 10000."),
        ("!50 členov (n = 1, …, 50)", ""),
        "## 1.2",
        ("d<sub>n</sub> = " + U("(4n<sup>2</sup> − n) − 4n<sup>2</sup>", K("4n<sup>2</sup> − n") + " + 2n") + " = " + U("−n", K("4n<sup>2</sup> − n") + " + 2n"), "Racionaliziramo: pomnožimo in delimo z √(4n² − n) + 2n."),
        ("= " + U("−1", K("4 − " + U("1", "n")) + " + 2"), "Delimo števec in imenovalec z n."),
        ("!" + LIM("n→∞") + " d<sub>n</sub> = " + U("−1", "2 + 2") + " = −" + U("1", "4"), ""),
        "## 1.3",
        ("g<sub>n</sub> = " + U("2n", "4n<sup>2</sup> − n") + " = " + U("2", "4n − 1"), "Okrajšamo z n."),
        ("g<sub>n+1</sub> − g<sub>n</sub> = " + U("2", "4n + 3") + " − " + U("2", "4n − 1") + " = " + U("−8", "(4n + 3)(4n − 1)") + " < 0", "Razlika zaporednih členov je negativna, zato je zaporedje padajoče."),
        ("!M = g<sub>1</sub> = " + U("2", "3"), "Pri padajočem zaporedju je natančna zgornja meja prvi člen."),
        ("!m = " + LIM("n→∞") + " g<sub>n</sub> = 0", "Natančna spodnja meja je limita."),
    ],
)


def _igrisce():
    d = ['<rect x="80" y="20" width="200" height="110" fill="currentColor" fill-opacity="0.3" stroke="currentColor" stroke-width="1.5"/>',
         '<path d="M80,20 A55,55 0 0 0 80,130" fill="none" stroke="currentColor" stroke-width="1.5"/>',
         '<path d="M280,20 A55,55 0 0 1 280,130" fill="none" stroke="currentColor" stroke-width="1.5"/>',
         '<text x="70" y="146" font-size="12" fill="currentColor">A</text><text x="282" y="146" font-size="12" fill="currentColor">B</text>',
         '<text x="282" y="14" font-size="12" fill="currentColor">C</text><text x="70" y="14" font-size="12" fill="currentColor">D</text>']
    return svg(360, 150, "".join(d), "Športno igrišče: pravokotnik s polkrogoma")


vr2c2 = naloga(
    "C2", ["algebrski_izrazi_enacbe_neenacbe", "diferencialni_racun"], 10,
    r"Rešite spodnji (neodvisni) nalogi."
    r"<br>2.1. Na igrišču z obsegom 400 m začneta tekača hkrati teči iz iste točke ob zunanjem robu igrišča. Prvi teče v pozitivno smer s "
    r"konstantno hitrostjo \(v_1 = 2\ \mathrm{m\,s^{-1}}\), drugi pa v negativno smer s konstantno hitrostjo \(v_2 = 3\ \mathrm{m\,s^{-1}}\). "
    r"Kolikokrat se bosta srečala tekača, če tečeta 10 minut? (4 točke)"
    r"<br>2.2. Načrtujemo gradnjo športnega igrišča, ki ima obliko, kot je prikazana na sliki. Ploščina osrednjega dela igrišča, pravokotnika "
    r"\(ABCD\), meri \(6000\ \mathrm{m}^2\), krajši stranici pravokotnika pa zaključujeta polkroga. Kolikšna mora biti dolžina ravnega dela "
    r"igrišča \(x = |AB|\) in kolikšen polmer krožnih lokov \(r = \dfrac{|AD|}{2}\), da bo tekač, ko preteče en krog ob zunanjem robu "
    r"igrišča, pretekel najkrajšo možno razdaljo? (6 točk)" + _igrisce(),
    r"2.1. 7-krat &nbsp; 2.2. \(r = \sqrt{\dfrac{3000}{\pi}} \approx 30{,}90\) m, \(x = \sqrt{3000\pi} \approx 97{,}08\) m",
    [
        "## 2.1",
        ("v<sub>1</sub> + v<sub>2</sub> = 5 m/s", "Tečeta drug proti drugemu: skupaj vsako sekundo pretečeta 5 m."),
        ("t = " + U("400", "5") + " = 80 s", "Srečata se vsakič, ko skupaj pretečeta cel krog (400 m)."),
        (U("600", "80") + " = 7,5", "10 minut je 600 s."),
        ("!7-krat", "Polovično srečanje se še ne zgodi."),
        "## 2.2",
        ("2r · x = 6000  ⇒  x = " + U("3000", "r"), "Ploščina pravokotnika: |AB| · |AD| = x · 2r."),
        ("o(r) = 2x + 2πr = " + U("6000", "r") + " + 2πr", "Pot tekača: dve ravni stranici in dva polkroga (en cel krog)."),
        ("o′(r) = −" + U("6000", "r<sup>2</sup>") + " + 2π = 0", "Najmanjšo vrednost iščemo z odvodom."),
        ("!r = " + K(U("3000", "π")) + " ≈ 30,90 m", "o″(r) = 12000/r³ > 0, zato je to minimum."),
        ("!x = " + U("3000", "r") + " = " + K("3000π") + " ≈ 97,08 m", ""),
    ],
)

# =================================================================== POLE
POLE = [
    ("osnovna", 1, [p1a1, p1a2, p1a3, p1a4, p1a5, p1a6, p1a7, p1a8, p1b1, p1b2, p1b3, p1b4, p1b5, p1b6]),
    ("osnovna", 2, [p2a1, p2a2, p2a3, p2a4, p2a5, p2a6, p2a7, p2a8, p2b1, p2b2, p2b3, p2b4, p2b5, p2b6]),
    ("visja", 1, [p1b1, p1b2, p1b3, p1b4, p1b5, p1b6, vr1c1, vr1c2]),
    ("visja", 2, [p2b1, p2b2, p2b3, p2b4, p2b5, p2b6, vr2c1, vr2c2]),
]
