# Spomladanski rok 2022, prave pole RIC: M221-401-1-1, M221-401-1-2 (osnovna), M221-402-1-1, M221-402-1-2 (višja)
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M221-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, MEJA, SISTEM, LIM, naloga, tabela, mreza, krivulja, tocka, svg, MODRA, RDECA
from slike import poligon, krivulja_omejena, crta

LETO, ROK = 2022, "spomladanski"
FUN = "/views/matematika/snov/funkcije/"
S2 = K("2")
S3 = K("3")


# =================================================================== IZPITNA POLA 1 (brez računala)
p1a1 = naloga(
    "A1", "stevilske_mnozice", 2,
    r"V preglednici obkrožite pravilna odgovora. Število 202120212021 je deljivo:"
    + tabela(["", "", ""], [["s 3", "DA", "NE"], ["s 4", "DA", "NE"]]),
    "s 3: DA, s 4: NE",
    [
        ("!s 3: DA", "Vsota števk je 3 · (2 + 0 + 2 + 1) = 15, kar je deljivo s 3."),
        ("!s 4: NE", "Število je deljivo s 4, če je deljivo s 4 dvomestno število iz zadnjih dveh števk: 21 ni."),
    ],
)


def _lik():
    s, o = 60, 20
    P = lambda x, y: f"{o + x * s},{o + y * s}"
    pot = (f"M{P(0, 1)} A{s},{s} 0 0 1 {P(1, 0)} L{P(2, 0)} A{s},{s} 0 0 1 {P(3, 1)} L{P(3, 2)} "
           f"A{s},{s} 0 0 0 {P(2, 3)} L{P(1, 3)} A{s},{s} 0 0 0 {P(0, 2)} Z")
    d = [f'<rect x="{o}" y="{o}" width="{3 * s}" height="{3 * s}" fill="none" stroke="currentColor" stroke-opacity="0.6"/>',
         f'<path d="{pot}" fill="currentColor" fill-opacity="0.18" stroke="currentColor" stroke-width="1.8"/>']
    for i in (1, 2):
        d.append(f'<line x1="{o + i * s}" y1="{o}" x2="{o + i * s}" y2="{o + 3 * s}" stroke="currentColor" stroke-opacity="0.6"/>')
        d.append(f'<line x1="{o}" y1="{o + i * s}" x2="{o + 3 * s}" y2="{o + i * s}" stroke="currentColor" stroke-opacity="0.6"/>')
    d.append(f'<text x="{o + 1.5 * s}" y="{o - 6}" font-size="12" font-style="italic" text-anchor="middle" fill="currentColor">a</text>')
    d.append(f'<text x="{o + 3 * s + 8}" y="{o + 1.55 * s}" font-size="12" font-style="italic" fill="currentColor">a</text>')
    d.append(f'<line x1="{o + s}" y1="{o + s}" x2="{o + s - s * 0.707:.1f}" y2="{o + s - s * 0.707:.1f}" stroke="currentColor"/>'
             f'<text x="{o + 0.6 * s}" y="{o + 0.62 * s}" font-size="12" font-style="italic" fill="currentColor">a</text>')
    return svg(3 * s + 50, 3 * s + 40, "".join(d), "Osenčeni lik iz kvadratov in krožnih lokov")


p1a2 = naloga(
    "A2", "geometrijski_liki_telesa", 2,
    r"Izračunajte obseg osenčenega lika na sliki. Štirikotniki so kvadrati z dolžino stranic \(a\), krivočrtne stranice so loki krožnice s polmerom \(a\)." + _lik(),
    r"\(o = 4a + 2\pi a\)",
    [
        ("ravni del roba: 4 · a", "Po ena stranica srednjega kvadrata na vsaki strani."),
        ("loki: 4 · " + U("2πa", "4") + " = 2πa", "Vsak lok je četrtina krožnice s polmerom a."),
        ("!o = 4a + 2πa", ""),
    ],
)


def _p1a3(X, Y):
    return krivulja(X, Y, lambda x: x * x + 2 * x - 3, -4.2, 2.2) + tocka(X, Y, -3, 0, "−3", -16, -4) + tocka(X, Y, 1, 0, "1", 4, -4) + tocka(X, Y, -1, -4, "T(−1, −4)", 6, 4) + tocka(X, Y, 0, -3, "", 0, 0)


p1a3 = naloga(
    "A3", "funkcije", 3,
    r"Narišite graf kvadratne funkcije s predpisom \(f(x) = x^2 + 2x - 3\).",
    r"parabola z ničlama \(-3\) in \(1\) ter temenom \(T(-1, -4)\)",
    [
        ("x<sup>2</sup> + 2x − 3 = (x + 3)(x − 1)", "Ničli −3 in 1."),
        ("T(−1, −4)", "Abscisa temena je sredina ničel; f(−1) = 1 − 2 − 3 = −4."),
        ("@slika", mreza((-5, 3), (-5, 4), _p1a3, sirina=240)),
    ],
    snov=FUN + "kvadratna_razlaga.html",
)


def _trikotnik():
    return poligon([(20, 100), (300, 100), (300, 20)],
                   [(160, 116, "a"), (304, 64, "b"), (150, 50, "c"), (276, 44, "α"), (70, 96, "β")], sirina=330, visina=120)


p1a4 = naloga(
    "A4", "geometrija_ravnina_prostor", 3,
    r"Dan je pravokotni trikotnik s hipotenuzo \(c = 10\) in kateto \(b = 3\)." + _trikotnik()
    + r"Izračunajte \(a\), \(\sin\beta\) in \(\alpha\) ter rezultate zapišite v preglednico.",
    r"\(a = \sqrt{91} \approx 9{,}54\), \(\sin\beta = \dfrac{3}{10}\), \(\alpha \approx 72{,}54°\)",
    [
        ("!a = " + K("10<sup>2</sup> − 3<sup>2</sup>") + " = " + K("91") + " ≈ 9,54", "Pitagorov izrek."),
        ("!sin β = " + U("b", "c") + " = " + U("3", "10"), "Nasprotna kateta proti hipotenuzi; b leži nasproti β."),
        ("!cos α = " + U("3", "10") + "  ⇒  α ≈ 72,54° = 72° 33′", "b je priležna kateta kota α."),
    ],
)

p1a5 = naloga(
    "A5", "funkcije", 3,
    r"Brez računala rešite enačbo \(2^{x+1} = 4\sqrt{2}\).",
    r"\(x = \dfrac{3}{2}\)",
    [
        ("4" + S2 + " = 2<sup>2</sup> · 2<sup>1/2</sup> = 2<sup>5/2</sup>", ""),
        ("x + 1 = " + U("5", "2"), "Izenačimo eksponenta."),
        ("!x = " + U("3", "2"), ""),
    ],
    snov=FUN + "eksponentna_razlaga.html",
)

p1a6 = naloga(
    "A6", "funkcije", 2,
    r"Rešite enačbo \(\cos\left(x - \dfrac{\pi}{3}\right) = 0\).",
    r"\(x = \dfrac{5\pi}{6} + k\pi\), \(k \in \mathbb{Z}\)",
    [
        ("x − " + U("π", "3") + " = " + U("π", "2") + " + kπ", "Kosinus je 0 pri π/2 + kπ."),
        ("!x = " + U("5π", "6") + " + kπ,  k ∈ ℤ", ""),
    ],
    snov=FUN + "kotne_razlaga.html",
)


def _p1a7(X, Y):
    return tocka(X, Y, 3, -1, "z", 5, 4) + tocka(X, Y, 3, 1, "z̄", 5, -2)


p1a7 = naloga(
    "A7", "stevilske_mnozice", 2,
    r"Dano je kompleksno število \(z = 3 - \mathrm{i}\). Narišite \(z\) in \(\bar{z}\).",
    r"\(z\) je točka \((3, -1)\), \(\bar{z} = 3 + \mathrm{i}\) je točka \((3, 1)\)",
    [
        ("z̄ = 3 + i", "Konjugirano število je zrcalna slika čez realno os."),
        ("@slika", mreza((-2, 5), (-3, 3), _p1a7, sirina=240)),
    ],
)

p1a8 = naloga(
    "A8", "funkcije", 3,
    r"Izračunajte limite: \(\lim\limits_{x \to 0} \dfrac{(x - 1)(2x + 1)}{x^2 - 1}\), \(\lim\limits_{x \to 1} \dfrac{(x - 1)(2x + 1)}{x^2 - 1}\), "
    r"\(\lim\limits_{x \to \infty} \dfrac{(x - 1)(2x + 1)}{x^2 - 1}\).",
    r"\(1\), \(\dfrac{3}{2}\), \(2\)",
    [
        ("!x → 0: " + U("(−1) · 1", "−1") + " = 1", "Funkcija je pri 0 zvezna: vstavimo."),
        (U("(x − 1)(2x + 1)", "(x − 1)(x + 1)") + " = " + U("2x + 1", "x + 1"), "Pri x → 1 dobimo 0/0; krajšamo faktor x − 1."),
        ("!x → 1: " + U("3", "2"), ""),
        ("!x → ∞: 2", "Števec in imenovalec imata stopnjo 2: kvocient vodilnih koeficientov 2/1."),
    ],
    snov=FUN + "racionalna_razlaga.html",
)


def _p1b1(X, Y):
    return (crta(X, Y, -2, -9, -2, 12, RDECA, True, 1) + crta(X, Y, -9, 3, 9, 3, RDECA, True, 1)
            + krivulja_omejena(X, Y, lambda x: 3 * (x - 2) / (x + 2), -9, 9, -9, 12)
            + tocka(X, Y, 2, 0, "2", 3, 14) + tocka(X, Y, 0, -3, "−3", 4, 12))


p1b1 = naloga(
    "B1", "funkcije", 7,
    r"Na sliki je narisan graf racionalne funkcije \(f: \mathbb{R} \setminus \{-2\} \to \mathbb{R} \setminus \{3\}\). V spodnji preglednici vpišite rešitve v desni stolpec."
    + mreza((-9, 9), (-9, 12), _p1b1, sirina=320)
    + tabela(["", "Rešitev"], [["Ničla funkcije \\(f\\)", ""], ["Enačba vodoravne asimptote funkcije \\(f\\)", ""], ["Enačba navpične asimptote funkcije \\(f\\)", ""],
                               ["Začetna vrednost funkcije \\(f\\), \\(f(0)\\)", ""], ["Interval, na katerem je funkcija \\(f\\) negativna", ""],
                               ["Intervala, na katerih je funkcija \\(f\\) naraščajoča", ""], ["Količnik pri deljenju števca z imenovalcem v funkcijskem predpisu \\(f(x)\\)", ""]]),
    r"ničla \(2\); \(y = 3\); \(x = -2\); \(f(0) = -3\); \((-2, 2)\); \((-\infty, -2)\) in \((-2, \infty)\); količnik \(3\)",
    [
        ("!ničla: x = 2", "Presečišče grafa z osjo x."),
        ("!vodoravna asimptota: y = 3,  navpična asimptota: x = −2", "Razberemo iz slike (in iz zaloge vrednosti ℝ \\ {3})."),
        ("!f(0) = −3", "Presečišče z osjo y."),
        ("!f < 0 na (−2, 2)", "Tam je graf pod osjo x."),
        ("!f narašča na (−∞, −2) in na (−2, ∞)", "Obe veji grafa naraščata."),
        ("!količnik: 3", "Pri deljenju števca z imenovalcem enake stopnje je količnik vodoravna asimptota. Predpis je f(x) = 3(x − 2)/(x + 2)."),
    ],
    snov=FUN + "racionalna_razlaga.html",
)

p1b2 = naloga(
    "B2", "funkcije", 5,
    r"Brez računala rešite enačbo \(2\log\sqrt{x} + \log 4 = \log(9x - 2)\).",
    r"\(x = \dfrac{2}{5}\)",
    [
        ("2 log " + K("x") + " = log x", "log aⁿ = n log a; (√x)² = x."),
        ("log(4x) = log(9x − 2)", "Vsota logaritmov je logaritem produkta."),
        ("4x = 9x − 2  ⇒  x = " + U("2", "5"), ""),
        ("!x = " + U("2", "5"), "Preizkus: x > 0 in 9x − 2 = 8/5 > 0."),
    ],
    snov=FUN + "logaritemska_razlaga.html",
)

p1b3 = naloga(
    "B3", "algebrski_izrazi_enacbe_neenacbe", 6,
    r"Lastovke so odletele na jug v treh jatah. Število ptic v jatah je v razmerju \(3 : 10 : 17\). V največji jati je 72 ptic več kakor v obeh manjših jatah skupaj. "
    r"Koliko lastovk je v vsaki posamezni jati?",
    r"54, 180 in 306",
    [
        ("x = 3k,  y = 10k,  z = 17k", "Razmerje zapišemo s skupnim faktorjem k."),
        ("3k + 10k + 72 = 17k", ""),
        ("k = 18", ""),
        ("!V jatah je 54, 180 in 306 lastovk.", ""),
    ],
)

p1b4 = naloga(
    "B4", "integralski_racun", 6,
    r"Brez računala izračunajte točno vrednost določenega integrala \(\displaystyle\int_0^{\frac{\pi}{2}} (\sin x + 3\cos x - x)\,\mathrm{d}x\).",
    r"\(4 - \dfrac{\pi^2}{8}\)",
    [
        ("∫ (sin x + 3 cos x − x) dx = −cos x + 3 sin x − " + U("x<sup>2</sup>", "2"), ""),
        ("[…]" + MEJA("π/2", "0") + " = (0 + 3 − " + U("π<sup>2</sup>", "8") + ") − (−1 + 0 − 0)", "cos(π/2) = 0, sin(π/2) = 1, cos 0 = 1."),
        ("!= 4 − " + U("π<sup>2</sup>", "8"), ""),
    ],
    snov="/views/matematika/snov/integralski_racun/integralski_racun_razlaga.html",
)

p1b5 = naloga(
    "B5", "kombinatorika,verjetnostni_racun,zaporedja_vrste", 8,
    r"Dana je množica \(M = \{n \in \mathbb{N};\ 1 \le n \le 5000\}\). Iz množice \(M\) naključno izberemo eno število. Izračunajte verjetnost dogodka \(A\), da smo izbrali "
    r"večkratnik števila 20. Iz množice \(M\) naključno izberemo dve različni števili. Izračunajte verjetnost dogodka \(B\), da sta obe števili sodi. Koliko števil iz "
    r"množice \(M\) ima pri deljenju s 15 ostanek 3? Odgovor utemeljite.",
    r"\(P(A) = \dfrac{1}{20}\), \(P(B) = \dfrac{2499}{9998} \approx 0{,}25\), takih števil je 334",
    [
        ("večkratnikov 20: 5000 : 20 = 250", ""),
        ("!P(A) = " + U("250", "5000") + " = " + U("1", "20"), ""),
        ("P(B) = " + U("(2500 nad 2)", "(5000 nad 2)") + " = " + U("2500 · 2499", "5000 · 4999"), "Sodih števil je 2500; izbiramo dve hkrati."),
        ("!P(B) = " + U("2499", "9998") + " ≈ 0,250", ""),
        ("3, 18, 33, …,  a<sub>n</sub> = 3 + 15(n − 1) ≤ 5000", "Števila z ostankom 3 tvorijo aritmetično zaporedje z d = 15."),
        ("n − 1 ≤ 333,1  ⇒  n ≤ 334", ""),
        ("!Takih števil je 334.", "Zadnje je 3 + 15 · 333 = 4998."),
    ],
)

p1b6 = naloga(
    "B6", "funkcije", 8,
    r"Diskriminanta kvadratne funkcije \(f\) s predpisom \(f(x) = ax^2 + bx + c\) je enaka 4, \(f(1) = 0\) in \(f(0) = 1\). Zapišite predpis funkcije \(f\). Zapišite obe rešitvi.",
    r"\(f_1(x) = -x^2 + 1\), \(f_2(x) = 3x^2 - 4x + 1\)",
    [
        (SISTEM("b<sup>2</sup> − 4ac = 4", "a + b + c = 0", "c = 1"), ""),
        ("a = −1 − b  ⇒  b<sup>2</sup> + 4 + 4b = 4", ""),
        ("b(b + 4) = 0  ⇒  b = 0 ali b = −4", ""),
        ("!f<sub>1</sub>(x) = −x<sup>2</sup> + 1,  f<sub>2</sub>(x) = 3x<sup>2</sup> − 4x + 1", "a = −1 oz. a = 3."),
    ],
    snov=FUN + "kvadratna_razlaga.html",
)


# ------------------------------------------------------------------- C) višja raven, pola 1
def _reuleaux(X, Y):
    v = math.sqrt(3)
    r = 0.75
    lok = lambda cx, t0, t1: [(cx + 2 * math.cos(t0 + (t1 - t0) * i / 60), 2 * math.sin(t0 + (t1 - t0) * i / 60)) for i in range(61)]
    obris = lok(-1, 0, math.pi / 3) + lok(1, 2 * math.pi / 3, math.pi)
    rr = X(r) - X(0)
    kr = f"M{X(0) - rr:.1f},{Y(r):.1f} a{rr:.1f},{rr:.1f} 0 1 0 {2 * rr:.1f},0 a{rr:.1f},{rr:.1f} 0 1 0 {-2 * rr:.1f},0 Z"
    pot = "M" + " L".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in obris) + " Z " + kr
    d = f'<path d="{pot}" fill="currentColor" fill-opacity="0.25" fill-rule="evenodd" stroke="currentColor" stroke-width="1.6"/>'
    tx, ty = -1 + 2 * 0.8, 2 * 0.6  # T leži na poltraku AS: smer (1, 3/4)
    d += crta(X, Y, -1, 0, tx, ty) + crta(X, Y, 0, 0, 0, v, "currentColor", True, 1)
    for x, y, t, dx, dy in [(-1, 0, "A", -14, -4), (1, 0, "B", 4, -4), (0, v, "C", 5, -4), (0, 0, "O", 4, 14), (0, r, "S", 5, 4), (tx, ty, "T", 5, -4)]:
        d += tocka(X, Y, x, y, t, dx, dy)
    return d


vr1c1 = naloga(
    "C1", "geometrijski_liki_telesa", 10,
    r"Krivočrtni trikotnik na sliki dobimo tako, da nad daljico \(AB\) z dolžino 2 narišemo krožna loka s središčema v ogliščih \(A\) in \(B\) ter polmerom 2. "
    r"Loka se sekata v točki \(C\). Krivočrtnemu trikotniku je včrtan krog s središčem \(S\) in polmerom \(r\), ki se dotika daljice \(AB\) v točki \(O\) in loka \(BC\) "
    r"v točki \(T\). Osenčeno je območje med krivočrtnim trikotnikom in krogom."
    + mreza((-1.5, 1.5), (-0.3, 2), _reuleaux, sirina=300)
    + r"1.1. Izračunajte polmer včrtanega kroga \(r\) in višino \(v = |OC|\), kjer je \(O\) razpolovišče stranice \(AB\). (4 točke)"
    r"<br>1.2. Izračunajte obseg izseka \(ABC\), kjer sta \(AB\) in \(AC\) daljici, \(BC\) pa lok. (2 točki)"
    r"<br>1.3. Izračunajte ploščino osenčenega območja. (4 točke)",
    r"1.1. \(r = \dfrac{3}{4}\), \(v = \sqrt{3}\) &nbsp; 1.2. \(o = 4 + \dfrac{2\pi}{3} \approx 6{,}09\) &nbsp; 1.3. \(S = \dfrac{37\pi}{48} - \sqrt{3} \approx 0{,}690\)",
    [
        "## 1.1",
        ("|AS| = 2 − r", "Krog se loka s središčem A dotika od znotraj, zato je T na premici AS in |AT| = 2."),
        ("|AS|<sup>2</sup> = 1 + r<sup>2</sup>", "Pitagorov izrek v trikotniku AOS (|AO| = 1, |OS| = r)."),
        ("(2 − r)<sup>2</sup> = 1 + r<sup>2</sup>  ⇒  4 − 4r = 1", ""),
        ("!r = " + U("3", "4"), ""),
        ("!v = " + K("2<sup>2</sup> − 1<sup>2</sup>") + " = " + S3, "Trikotnik ABC je enakostraničen s stranico 2."),
        "## 1.2",
        ("lok BC = " + U("1", "6") + " · 2π · 2 = " + U("2π", "3"), "Središčni kot pri A je 60°."),
        ("!o = 2 + 2 + " + U("2π", "3") + " ≈ 6,09", ""),
        "## 1.3",
        ("S<sub>tri</sub> = 2 · " + U("π · 2<sup>2</sup>", "6") + " − " + U("2<sup>2</sup>" + S3, "4") + " = " + U("4π", "3") + " − " + S3, "Krivočrtni trikotnik je unija dveh krožnih izsekov s 60°, ki se prekrivata v trikotniku ABC."),
        ("S<sub>krog</sub> = π · " + U("9", "16") + " = " + U("9π", "16"), ""),
        ("!S = " + U("4π", "3") + " − " + S3 + " − " + U("9π", "16") + " = " + U("37π", "48") + " − " + S3 + " ≈ 0,690", ""),
    ],
)

vr1c2 = naloga(
    "C2", "funkcije,diferencialni_racun,stevilske_mnozice", 10,
    r"Dana je funkcija \(f: (-\infty, 4) \to \mathbb{R}\) s predpisom \(f(x) = \log(8 - 2x)\). Enačba tangente na graf odvedljive funkcije \(g: \mathbb{R} \to \mathbb{R}\) "
    r"v točki z absciso \(x_0 = -1\) je \(y = 2x - 1\). Odvoda funkcij \(f\) in \(g\) označimo z \(f'\) in \(g'\)."
    r"<br>2.1. Izračunajte \(f(-1)\), \(f'(-1)\), \(g(-1)\) in \(g'(-1)\). (5 točk)"
    r"<br>2.2. Naj bo \(\mathrm{i}\) imaginarna enota. Poiščite vsa realna števila \(x\), za katera velja \(\left|f(x) + \sqrt{3} \cdot \mathrm{i}\right|^2 = "
    r"\left|\sqrt{7} - 3\mathrm{i}^{27}\right| \cdot f(x)\). (5 točk)",
    r"2.1. \(f(-1) = 1\), \(f'(-1) = -\dfrac{1}{5\ln 10} \approx -0{,}0869\), \(g(-1) = -3\), \(g'(-1) = 2\) &nbsp; 2.2. \(x_1 = -1\), \(x_2 = -496\)",
    [
        "## 2.1",
        ("!f(−1) = log 10 = 1", ""),
        ("f′(x) = " + U("−2", "(8 − 2x) ln 10"), "(log u)′ = u′/(u ln 10)."),
        ("!f′(−1) = " + U("−2", "10 ln 10") + " = −" + U("1", "5 ln 10") + " ≈ −0,0869", ""),
        ("!g(−1) = 2 · (−1) − 1 = −3,  g′(−1) = 2", "Dotikališče leži na tangenti; odvod je smerni koeficient tangente."),
        "## 2.2",
        ("|f(x) + " + S3 + "i|<sup>2</sup> = f(x)<sup>2</sup> + 3", "|a + bi|² = a² + b²."),
        ("i<sup>27</sup> = i<sup>3</sup> = −i  ⇒  |" + K("7") + " + 3i| = " + K("7 + 9") + " = 4", ""),
        ("f<sup>2</sup> − 4f + 3 = 0  ⇒  f(x) = 1 ali f(x) = 3", ""),
        ("log(8 − 2x) = 1  ⇒  8 − 2x = 10;  log(8 − 2x) = 3  ⇒  8 − 2x = 1000", ""),
        ("!x<sub>1</sub> = −1,  x<sub>2</sub> = −496", "Obe rešitvi sta v definicijskem območju (−∞, 4)."),
    ],
    snov=FUN + "logaritemska_razlaga.html",
)

# =================================================================== IZPITNA POLA 2 (z računalom)
p2a1 = naloga(
    "A1", "mnozice", 3,
    r"Dani sta množici \(\mathcal{A} = \{a, b, c\}\) in \(\mathcal{B} = \{b, d, e, f\}\). Z naštevanjem elementov zapišite množice \(\mathcal{A} \cup \mathcal{B}\), "
    r"\(\mathcal{A} \cap \mathcal{B}\) in \(\mathcal{A} \setminus \mathcal{B}\).",
    r"\(\{a, b, c, d, e, f\}\), \(\{b\}\), \(\{a, c\}\)",
    [
        ("!A ∪ B = {a, b, c, d, e, f}", ""),
        ("!A ∩ B = {b}", ""),
        ("!A \\ B = {a, c}", "Elementi A, ki niso v B."),
    ],
)

p2a2 = naloga(
    "A2", "zaporedja_vrste", 2,
    r"Spodaj so zapisani členi aritmetičnega zaporedja: 5, 8, 11, ☐, … V prazna okvirčka zapišite manjkajoči člen in diferenco \(d\) zaporedja.",
    r"\(14\), \(d = 3\)",
    [
        ("!d = 8 − 5 = 3", ""),
        ("!manjkajoči člen: 11 + 3 = 14", ""),
    ],
)

p2a3 = naloga(
    "A3", "statistika", 2,
    r"Povprečna višina prve peterke košarkarske ekipe je 190 cm. Koliko je visok center, če sta krilna igralca visoka 190 cm, branilca pa 185 cm in 180 cm?",
    r"205 cm",
    [
        ("190 + 190 + 185 + 180 + x = 5 · 190 = 950", "Vsota višin je povprečje, pomnoženo s številom igralcev."),
        ("!x = 950 − 745 = 205 cm", ""),
    ],
)

p2a4 = naloga(
    "A4", "stevilske_mnozice", 2,
    r"Po pocenitvi za 20 % stane izdelek 11,20 EUR. Kolikšna je bila cena pred pocenitvijo?",
    r"14,00 EUR",
    [
        ("0,8x = 11,20", "Po pocenitvi za 20 % ostane 80 % cene."),
        ("!x = 14,00 EUR", ""),
    ],
)

p2a5 = naloga(
    "A5", "funkcije", 3,
    r"Izračunajte kot \(\alpha\) med premicama z enačbama \(y = 3x + 2\) in \(y = -x + 2021\).",
    r"\(\alpha = \arctan 2 \approx 63{,}43° = 63°\,26'\)",
    [
        ("k<sub>1</sub> = 3,  k<sub>2</sub> = −1", ""),
        ("tan α = |" + U("k<sub>2</sub> − k<sub>1</sub>", "1 + k<sub>1</sub>k<sub>2</sub>") + "| = |" + U("−4", "−2") + "| = 2", ""),
        ("!α ≈ 63,43° = 63° 26′", ""),
    ],
    snov=FUN + "linearna_razlaga.html",
)

p2a6 = naloga(
    "A6", "stoznice", 2,
    r"Zapišite enačbi asimptot hiperbole z enačbo \(\dfrac{x^2}{16} - \dfrac{y^2}{9} = 1\).",
    r"\(y = \pm\dfrac{3}{4}x\)",
    [
        ("a = 4,  b = 3", ""),
        ("!y = ±" + U("b", "a") + "x = ±" + U("3", "4") + "x", ""),
    ],
)

p2a7 = naloga(
    "A7", "geometrijski_liki_telesa", 3,
    r"Dolžine stranic trikotnika \(ABC\) merijo 12,5 cm, 6 cm in 7,5 cm. Dolžina najdaljše stranice podobnega trikotnika \(A'B'C'\) meri 30 cm. "
    r"Izračunajte obseg trikotnika \(A'B'C'\).",
    r"\(62{,}4\) cm",
    [
        ("k = " + U("30", "12,5") + " = 2,4", "Razmerje podobnosti: najdaljša stranica proti najdaljši."),
        ("o = 12,5 + 6 + 7,5 = 26 cm", ""),
        ("!o′ = 2,4 · 26 = 62,4 cm", "Obseg se poveča z istim faktorjem."),
    ],
)

p2a8 = naloga(
    "A8", "integralski_racun", 3,
    r"Naj bo \(f\) integrabilna funkcija in naj bo \(\displaystyle\int_0^1 f(x)\,\mathrm{d}x = 2\) in \(\displaystyle\int_0^{10} f(x)\,\mathrm{d}x = 9\). "
    r"Izračunajte integrala \(\displaystyle\int_0^1 (2 \cdot f(x))\,\mathrm{d}x\) in \(\displaystyle\int_1^{10} f(x)\,\mathrm{d}x\).",
    r"\(4\) in \(7\)",
    [
        ("!" + INT("1", "0") + " 2f(x) dx = 2 · 2 = 4", "Konstanto izpostavimo pred integral."),
        ("!" + INT("10", "1") + " f dx = " + INT("10", "0") + " f dx − " + INT("1", "0") + " f dx = 9 − 2 = 7", ""),
    ],
)


def _p2b1(X, Y):
    return krivulja(X, Y, lambda x: -x / 2 + 5, -2, 12) + tocka(X, Y, 0, 5, "A(0, 5)", 5, -4) + tocka(X, Y, 10, 0, "B(10, 0)", -10, -8)


p2b1 = naloga(
    "B1", "funkcije", 6,
    r"V danem koordinatnem sistemu označite točki \(A(0, 5)\) in \(B(10, 0)\) ter skozi njiju narišite premico. Napišite enačbo te premice in izračunajte kot "
    r"\(\angle ABO\) (\(O\) je izhodišče koordinatnega sistema). Rezultat zaokrožite na kotne minute.",
    r"\(y = -\dfrac{1}{2}x + 5\), \(\angle ABO \approx 26°\,34'\)",
    [
        ("@slika", mreza((-2, 12), (-2, 7), _p2b1, sirina=320)),
        ("k = " + U("0 − 5", "10 − 0") + " = −" + U("1", "2") + ",  n = 5", ""),
        ("!y = −" + U("1", "2") + "x + 5", "Ali v segmentni obliki x/10 + y/5 = 1."),
        ("tan ∠ABO = " + U("|OA|", "|OB|") + " = " + U("5", "10"), "Trikotnik ABO je pravokoten s pravim kotom pri O."),
        ("!∠ABO ≈ 26,57° = 26° 34′", ""),
    ],
    snov=FUN + "linearna_razlaga.html",
)

p2b2 = naloga(
    "B2", "geometrija_ravnina_prostor", 7,
    r"Dan je trikotnik \(ABC\) s podatki \(\alpha = 30°\), \(\beta = 50°\) in \(a = 7\) cm. Na milimeter natančno izračunajte dolžino stranice \(b\). "
    r"Nato izračunajte še ploščino trikotnika na \(\mathrm{cm}^2\) natančno.",
    r"\(b \approx 10{,}7\) cm \(= 107\) mm, \(S \approx 37\ \mathrm{cm}^2\)",
    [
        ("!b = " + U("a sin β", "sin α") + " = " + U("7 · sin 50°", "sin 30°") + " ≈ 10,7 cm", "Sinusni izrek."),
        ("γ = 180° − 30° − 50° = 100°", ""),
        ("!S = " + U("ab sin γ", "2") + " ≈ " + U("7 · 10,72 · sin 100°", "2") + " ≈ 37 cm<sup>2</sup>", ""),
    ],
)


def _ura():
    cx, cy, r = 110, 105, 85
    d = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="currentColor" stroke-width="1.6"/>']
    for h in range(1, 13):
        a = math.radians(90 - 30 * h)
        d.append(f'<text x="{cx + 0.78 * r * math.cos(a):.1f}" y="{cy - 0.78 * r * math.sin(a) + 4:.1f}" font-size="12" text-anchor="middle" fill="currentColor">{h}</text>')
    for m in range(60):
        a = math.radians(90 - 6 * m)
        k = 0.9 if m % 5 == 0 else 0.95
        d.append(f'<line x1="{cx + k * r * math.cos(a):.1f}" y1="{cy - k * r * math.sin(a):.1f}" x2="{cx + r * math.cos(a):.1f}" y2="{cy - r * math.sin(a):.1f}" stroke="currentColor"/>')
    for kot, dol, deb in [(90 - 300, 0.62, 3), (90 - 55, 0.42, 5)]:
        a = math.radians(kot)
        d.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + dol * r * math.cos(a):.1f}" y2="{cy - dol * r * math.sin(a):.1f}" stroke="currentColor" stroke-width="{deb}" stroke-linecap="round"/>')
    return svg(220, 210, "".join(d), "Ura ob 13.50")


p2b3 = naloga(
    "B3", "geometrijski_liki_telesa", 7,
    r"Ura ima minutni kazalec, dolg 9 cm, in urni kazalec, dolg 6 cm. Zapišite odgovore na spodnja tri vprašanja." + _ura()
    + tabela(["Vprašanje", "Odgovor"], [["Kolikšno pot naredi konica minutnega kazalca v eni uri?", ""], ["Kolikšno pot naredi konica urnega kazalca v eni uri?", ""],
                                        ["Kolikšen kot (manjši od 180°) oklepata kazalca ob 13. uri 50 minut? Odgovor utemeljite.", ""]]),
    r"\(18\pi \approx 56{,}5\) cm; \(\pi \approx 3{,}14\) cm; \(115°\)",
    [
        ("!minutni kazalec: 2π · 9 = 18π ≈ 56,5 cm", "V eni uri opiše cel krog."),
        ("!urni kazalec: " + U("2π · 6", "12") + " = π ≈ 3,14 cm", "V eni uri opiše dvanajstino kroga."),
        ("minutni: 50 · 6° = 300°,  urni: 30° + 50 · 0,5° = 55°", "Kota merimo od številke 12. Minutni kazalec se premakne za 6° na minuto, urni za 0,5° na minuto."),
        ("!300° − 55° = 245°  ⇒  360° − 245° = 115°", "Iščemo manjši kot."),
    ],
)

p2b4 = naloga(
    "B4", "vektorji_ravnina_prostor", 5,
    r"Dani so vektorji \(\vec{a} = (2, -1, 3)\), \(\vec{b} = (-1, 2, 4)\) in \(\vec{c} = \left(-1, \dfrac{1}{2}, -\dfrac{3}{2}\right)\). Izračunajte vektorja "
    r"\(\vec{d} = \vec{a} - 3\vec{b}\) in \(\vec{e} = \vec{a} + 2\vec{c}\). Ali sta vektorja \(\vec{a}\) in \(\vec{b}\) pravokotna? Ali sta vektorja \(\vec{a}\) in \(\vec{c}\) "
    r"vzporedna? Ali tvorijo vektorji \(\vec{a}\), \(\vec{b}\) in \(\vec{c}\) bazo prostora? Vse tri odgovore utemeljite.",
    r"\(\vec{d} = (5, -7, -9)\), \(\vec{e} = (0, 0, 0)\); ne, \(\vec{a} \cdot \vec{b} = 8\); da, \(\vec{a} = -2\vec{c}\); ne",
    [
        ("!d = (2 + 3, −1 − 6, 3 − 12) = (5, −7, −9)", ""),
        ("!e = (2 − 2, −1 + 1, 3 − 3) = (0, 0, 0)", ""),
        ("!a · b = −2 − 2 + 12 = 8 ≠ 0: nista pravokotna", ""),
        ("!a = −2c: sta vzporedna", "Iz e = a + 2c = 0 sledi a = −2c."),
        ("!Ne tvorijo baze prostora.", "Vektorja a in c sta vzporedna, zato so vektorji linearno odvisni."),
    ],
)

p2b5 = naloga(
    "B5", "funkcije", 7,
    r"Rešite enačbo \(\sin^2 x - \sin x = \cos^2 x\).",
    r"\(x = \dfrac{\pi}{2} + 2k\pi\), \(x = -\dfrac{\pi}{6} + 2k\pi\), \(x = \dfrac{7\pi}{6} + 2k\pi\), \(k \in \mathbb{Z}\)",
    [
        ("sin<sup>2</sup> x − sin x = 1 − sin<sup>2</sup> x", "cos²x = 1 − sin²x."),
        ("2sin<sup>2</sup> x − sin x − 1 = 0  ⇒  (2 sin x + 1)(sin x − 1) = 0", "Kvadratna enačba za t = sin x."),
        ("!sin x = 1:  x = " + U("π", "2") + " + 2kπ", ""),
        ("!sin x = −" + U("1", "2") + ":  x = −" + U("π", "6") + " + 2kπ  ali  x = " + U("7π", "6") + " + 2kπ,  k ∈ ℤ", ""),
    ],
    snov=FUN + "kotne_razlaga.html",
)

p2b6 = naloga(
    "B6", "zaporedja_vrste", 8,
    r"V geometrijskem zaporedju je tretji člen enak 40, šesti pa 320. Ali je število 81900 člen danega zaporedja? Odgovor utemeljite. Koliko začetnih členov tega "
    r"zaporedja moramo sešteti, da dobimo vsoto 20470?",
    r"81900 ni člen zaporedja; sešteti moramo 11 členov.",
    [
        ("q<sup>3</sup> = " + U("320", "40") + " = 8  ⇒  q = 2,  a<sub>1</sub> = " + U("40", "4") + " = 10", "a₆ = a₃q³."),
        ("10 · 2<sup>n−1</sup> = 81900  ⇒  2<sup>n−1</sup> = 8190", ""),
        ("!81900 ni člen zaporedja, ker 8190 ni potenca števila 2.", "2¹² = 4096, 2¹³ = 8192; n ≈ 13,9997 ni naravno število."),
        ("S<sub>n</sub> = 10(2<sup>n</sup> − 1) = 20470  ⇒  2<sup>n</sup> = 2048", "Vsota prvih n členov geometrijskega zaporedja."),
        ("!n = 11", ""),
    ],
)


# ------------------------------------------------------------------- C) višja raven, pola 2
def _h(X, Y, z_resitvijo=False):
    d = krivulja_omejena(X, Y, lambda x: (2 - math.exp(x)) ** 2, -6, 2, -1, 7)
    if z_resitvijo:
        d += (crta(X, Y, -6, 4, 3, 4, RDECA, True, 1) + tocka(X, Y, math.log(2), 0, "ln 2", 2, 14) + tocka(X, Y, 0, 1, "", 0, 0)
              + tocka(X, Y, 2 * math.log(2), 4, "(2 ln 2, 4)", 6, 4) + crta(X, Y, -1, 3, 0.5, 0, MODRA, True, 1.5))
    return d


vr2c1 = naloga(
    "C1", "funkcije,diferencialni_racun", 10,
    r"Na sliki je graf funkcije \(h: \mathbb{R} \to \mathbb{R}\) s predpisom \(h(x) = (2 - \mathrm{e}^x)^2\)."
    + mreza((-6, 3), (-1, 7), lambda X, Y: _h(X, Y), sirina=300, oznake=False)
    + r"1.1. Izračunajte ničlo, začetno vrednost, \(\lim\limits_{x \to -\infty} h(x)\) in zapišite enačbo vodoravne asimptote. Na sliki označite točki \((1, 0)\) in \((0, 1)\). (5 točk)"
    r"<br>1.2. Izračunajte absciso presečišča grafa funkcije \(h\) in premice z enačbo \(y = 4\). (2 točki)"
    r"<br>1.3. Izračunajte in zapišite enačbo tangente na graf funkcije \(h\) v točki z absciso 0. (3 točke)",
    r"1.1. ničla \(\ln 2\), \(h(0) = 1\), limita \(4\), asimptota \(y = 4\) &nbsp; 1.2. \(x = 2\ln 2\) &nbsp; 1.3. \(y = -2x + 1\)",
    [
        "## 1.1",
        ("!2 − e<sup>x</sup> = 0  ⇒  x = ln 2", ""),
        ("!h(0) = (2 − 1)<sup>2</sup> = 1", ""),
        ("!" + LIM("x → −∞") + " h(x) = (2 − 0)<sup>2</sup> = 4,  asimptota y = 4", "e^x → 0, ko gre x proti −∞."),
        ("@slika", mreza((-6, 3), (-1, 7), lambda X, Y: _h(X, Y, True), sirina=300)),
        "## 1.2",
        ("(2 − e<sup>x</sup>)<sup>2</sup> = 4  ⇒  2 − e<sup>x</sup> = ±2", ""),
        ("e<sup>x</sup> = 4 (e<sup>x</sup> = 0 nima rešitve)", ""),
        ("!x = ln 4 = 2 ln 2", ""),
        "## 1.3",
        ("h′(x) = 2(2 − e<sup>x</sup>)(−e<sup>x</sup>) = 2e<sup>2x</sup> − 4e<sup>x</sup>", "Odvod posredne funkcije."),
        ("k = h′(0) = 2 − 4 = −2,  h(0) = 1", ""),
        ("!y = −2x + 1", "Tangenta skozi (0, 1) s smernim koeficientom −2 (na sliki modra črtkana)."),
    ],
    snov=FUN + "eksponentna_razlaga.html",
)

vr2c2 = naloga(
    "C2", "pravokotni_koordinatni_sistem_ravnina,stoznice", 10,
    r"V ravnini je dana množica točk \(\{A_n(n, 2n - 2);\ n \in \mathbb{N}\}\). Koordinatno izhodišče označimo z \(O\)."
    r"<br>2.1. Izračunajte razdaljo med točkama \(A_1\) in \(A_2\). (3 točke)"
    r"<br>2.2. Izračunajte dolžino višine na stranico \(A_1A_2\) v trikotniku \(A_1A_2O\). (2 točki)"
    r"<br>2.3. Koliko točk iz množice \(\{A_n;\ n \in \mathbb{N}\}\) leži v krogu s središčem \(S(100, 100)\) in polmerom \(r = 100\)? (5 točk)",
    r"2.1. \(\sqrt{5}\) &nbsp; 2.2. \(v = \dfrac{2\sqrt{5}}{5}\) &nbsp; 2.3. 80 točk",
    [
        "## 2.1",
        ("A<sub>1</sub>(1, 0),  A<sub>2</sub>(2, 2)", ""),
        ("!d(A<sub>1</sub>, A<sub>2</sub>) = " + K("1 + 4") + " = " + K("5"), ""),
        "## 2.2",
        ("S = " + U("1", "2") + "|1 · 2 − 2 · 0| = 1", "Ploščina trikotnika z ogliščem v izhodišču."),
        ("!v = " + U("2S", "|A<sub>1</sub>A<sub>2</sub>|") + " = " + U("2", K("5")) + " = " + U("2" + K("5"), "5"), ""),
        "## 2.3",
        ("(n − 100)<sup>2</sup> + (2n − 102)<sup>2</sup> < 100<sup>2</sup>", "Točka leži v krogu, če je od središča oddaljena manj kot r."),
        ("5n<sup>2</sup> − 608n + 10404 < 0", ""),
        ("n<sub>1</sub> ≈ 20,60,  n<sub>2</sub> ≈ 101,00", "Ničli kvadratne funkcije; neenačba velja med njima."),
        ("!n = 21, 22, …, 100: 80 točk", ""),
    ],
)

# =================================================================== POLE
POLE = [
    ("osnovna", 1, [p1a1, p1a2, p1a3, p1a4, p1a5, p1a6, p1a7, p1a8, p1b1, p1b2, p1b3, p1b4, p1b5, p1b6]),
    ("osnovna", 2, [p2a1, p2a2, p2a3, p2a4, p2a5, p2a6, p2a7, p2a8, p2b1, p2b2, p2b3, p2b4, p2b5, p2b6]),
    ("visja", 1, [p1b1, p1b2, p1b3, p1b4, p1b5, p1b6, vr1c1, vr1c2]),
    ("visja", 2, [p2b1, p2b2, p2b3, p2b4, p2b5, p2b6, vr2c1, vr2c2]),
]
