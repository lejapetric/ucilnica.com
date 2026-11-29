# Spomladanski rok 2019, prave pole RIC: M191-401-1-1 (osnovna), M191-402-1-1 in M191-402-1-2 (višja)
# Stara oblika mature: obe ravni imata enako izpitno polo 1 (12 nalog, 80 točk), višja raven še polo 2 (4 naloge, 40 točk).
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M191-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, MEJA, LIM, BINOM, SISTEM, naloga, tabela, mreza, krivulja, parametricna, tocka, svg, MODRA, RDECA
from slike import krivulja_omejena, crta, puscica, trig_graf

LETO, ROK = 2019, "spomladanski"
RIC = {
    "osnovna1": "https://www.ric.si/mma/m191-401-1-1/2019100912543968/?m=1570618479",
    "visja1": "https://www.ric.si/mma/m191-402-1-1/2019100912544135/?m=1570618481",
    "visja2": "https://www.ric.si/mma/m191-402-1-2/2019100912544280/?m=1570618482",
    "ocenjevanje": "https://www.ric.si/mma/m191-401-1-3/2019100912544001/?m=1570618480",
}
FUN = "/views/matematika/snov/funkcije/"
S2 = K("2")
S3 = K("3")

# =================================================================== IZPITNA POLA 1 (obe ravni)
p1n1 = naloga(
    "1", "stevilske_mnozice", 8,
    r"Rešite naloge, zapisane v levem stolpcu preglednice. Rešitve zapišite v desni stolpec preglednice. Glejte rešeni primer."
    + tabela(["Naloga", "Rešitev"], [[r"Zapišite zalogo vrednosti funkcije s predpisom \(f(x) = x^2 + 3\).", r"\(Z_f = [3, \infty)\)"],
                                     ["Določite najmanjši skupni večkratnik števil 20 in 30.", r"\(v(20, 30) = \)"],
                                     [r"Rešite enačbo \(|x| = 5\).", r"\(x_1 = \), \(x_2 = \)"],
                                     [r"Določite razdaljo med točkama \(A(-1, 1)\) in \(B(3, 1)\) v ravnini \(\mathbb{R}^2\).", r"\(d(A, B) = \)"],
                                     [r"Določite največjo množico \(D_f\), za katero je funkcija s predpisom \(f(x) = \sqrt{x - 2}\) definirana.", r"\(D_f = \)"],
                                     [r"Zapišite realni del kompleksnega števila \(z = \mathrm{i}^6 + \mathrm{i}^7\).", r"\(\mathrm{Re}(z) = \)"]]),
    r"60; \(\pm 5\); 4; \([2, \infty)\); \(-1\)",
    [
        ("!v(20, 30) = 60", "20 = 2² · 5, 30 = 2 · 3 · 5; vzamemo vse prafaktorje z največjimi potencami."),
        ("!x<sub>1</sub> = 5,  x<sub>2</sub> = −5", ""),
        ("!d(A, B) = 3 − (−1) = 4", "Točki imata enako ordinato."),
        ("!D<sub>f</sub> = [2, ∞)", "Pod korenom mora biti x − 2 ≥ 0."),
        ("i<sup>6</sup> + i<sup>7</sup> = −1 − i", "i² = −1, i⁴ = 1."),
        ("!Re(z) = −1", ""),
    ],
)

p1n2 = naloga(
    "2", "statistika", 5,
    r"Smučarski skakalec Peter je na treningu v prvih štirih skokih dosegel naslednje daljave: 95 m, 101 m, 93 m in 95 m."
    r"<br>2.1. Izračunajte povprečno dolžino njegovih skokov. (2)<br>2.2. Koliko metrov mora skočiti v petem skoku, da bo povprečje povečal na 98 m? (3)",
    r"2.1. 96 m &nbsp; 2.2. 106 m",
    [
        "## 2.1",
        ("!x̄ = " + U("95 + 101 + 93 + 95", "4") + " = " + U("384", "4") + " = 96 m", ""),
        "## 2.2",
        (U("384 + x", "5") + " = 98", ""),
        ("!x = 490 − 384 = 106 m", ""),
    ],
)

p1n3 = naloga(
    "3", "funkcije", 6,
    r"Rešite enačbi:<br>3.1. \(2^{x+3} \cdot 2^{x+5} = 32\) (3)<br>3.2. \(2^{x+3} + 2^{x+5} = 5\) (3)",
    r"3.1. \(x = -\dfrac{3}{2}\) &nbsp; 3.2. \(x = -3\)",
    [
        "## 3.1",
        ("2<sup>2x+8</sup> = 2<sup>5</sup>", "Pri množenju potenc z enako osnovo eksponente seštejemo."),
        ("!2x + 8 = 5  ⇒  x = −" + U("3", "2"), ""),
        "## 3.2",
        ("2<sup>x+3</sup>(1 + 2<sup>2</sup>) = 5", "Izpostavimo skupni faktor."),
        ("2<sup>x+3</sup> = 1 = 2<sup>0</sup>", ""),
        ("!x = −3", ""),
    ],
    snov=FUN + "eksponentna_razlaga.html",
)


def _p1n4(X, Y, resitev=False):
    s = tocka(X, Y, -1, 1, "A", -14, -4) + tocka(X, Y, 1, 1, "B", 5, -4) + tocka(X, Y, 0, -3, "C", 5, 12)
    if resitev:
        s += puscica(X, Y, 0, -3, -1, 1, "a⃗", -1.2, -1.2) + puscica(X, Y, 0, -3, 1, 1, "b⃗", 0.7, -1.2, RDECA)
    return s


p1n4 = naloga(
    "4", "vektorji_ravnina_prostor", 8,
    r"Na sliki, na kateri so točke \(A(-1, 1)\), \(B(1, 1)\) in \(C(0, -3)\), narišite vektorja \(\vec{a} = \overrightarrow{CA}\) in \(\vec{b} = \overrightarrow{CB}\). "
    r"Vektorja \(\vec{a}\) in \(\vec{b}\) zapišite s koordinatami (komponentami) in izračunajte skalarni produkt \(\vec{a} \cdot \vec{b}\). Kot \(\alpha\), ki ga oklepata vektorja \(\vec{a}\) in \(\vec{b}\), zaokrožite v stopinjah na dve decimalki."
    + mreza((-3, 3), (-4, 2), _p1n4, sirina=200),
    r"\(\vec{a} = (-1, 4)\), \(\vec{b} = (1, 4)\), \(\vec{a} \cdot \vec{b} = 15\), \(\alpha \approx 28{,}07°\)",
    [
        ("@slika", mreza((-3, 3), (-4, 2), lambda X, Y: _p1n4(X, Y, True), sirina=200)),
        ("!a⃗ = A − C = (−1, 4),  b⃗ = B − C = (1, 4)", ""),
        ("!a⃗ · b⃗ = −1 + 16 = 15", ""),
        ("|a⃗| = |b⃗| = " + K("17"), ""),
        ("cos α = " + U("15", "17"), ""),
        ("!α ≈ 28,07°", ""),
    ],
)


def _p1n5(X, Y):
    r = math.sqrt(13)
    n = 50
    a0, a1 = math.atan2(-3, -2), math.atan2(3, -2)  # lok med O in A (levo)
    levo = " ".join(f"{X(2 + r * math.cos(a1 + (a0 + 2 * math.pi - a1) * i / n)):.1f},{Y(3 + r * math.sin(a1 + (a0 + 2 * math.pi - a1) * i / n)):.1f}" for i in range(n + 1))
    b0, b1 = math.atan2(-3, -2), math.atan2(-3, 2)  # lok med O in B (spodaj)
    spodaj = " ".join(f"{X(2 + r * math.cos(b0 + (b1 - b0) * i / n)):.1f},{Y(3 + r * math.sin(b0 + (b1 - b0) * i / n)):.1f}" for i in range(n + 1))
    return (f'<polygon points="{levo}" fill="currentColor" fill-opacity="0.25" stroke="none"/>'
            f'<polygon points="{spodaj}" fill="currentColor" fill-opacity="0.25" stroke="none"/>'
            f'<circle cx="{X(2):.1f}" cy="{Y(3):.1f}" r="{X(2 + r) - X(2):.1f}" fill="none" stroke="{MODRA}" stroke-width="2"/>'
            + krivulja(X, Y, lambda x: -1.5 * x + 6, -0.7, 5.3, RDECA)
            + tocka(X, Y, 0, 6, "A", 6, -2) + tocka(X, Y, 4, 0, "B", 4, -6)
            + f'<text x="{X(4.8):.1f}" y="{Y(-1.6):.1f}" font-size="13" font-style="italic" fill="{RDECA}">p</text>'
            + f'<text x="{X(5.2):.1f}" y="{Y(5):.1f}" font-size="13" font-style="italic" fill="{MODRA}">k</text>')


p1n5 = naloga(
    "5", "stoznice", 8,
    r"Na sliki sta narisani premica \(p\) in krožnica \(k\). Premica \(p\) poteka skozi točki \(A\) in \(B\), premer krožnice \(k\) je daljica \(AB\). (Slika je narisana na novo.)"
    + mreza((-2, 6), (-1.5, 7), _p1n5, sirina=260)
    + r"5.1. Zapišite enačbo premice \(p\). (2)<br>5.2. Zapišite enačbo krožnice \(k\). (3)<br>5.3. Izračunajte vsoto ploščin osenčenih odsekov na sliki. Nalogo rešite brez uporabe računala. (3)",
    r"5.1. \(y = -\dfrac{3}{2}x + 6\) &nbsp; 5.2. \((x - 2)^2 + (y - 3)^2 = 13\) &nbsp; 5.3. \(S = \dfrac{13\pi}{2} - 12\)",
    [
        "## 5.1",
        ("A(0, 6),  B(4, 0)", "Točki preberemo s slike."),
        ("!y = −" + U("3", "2") + "x + 6", "k = −6/4, n = 6."),
        "## 5.2",
        ("S(2, 3),  r = " + U("|AB|", "2") + " = " + U(K("52"), "2") + " = " + K("13"), "Središče je razpolovišče premera."),
        ("!(x − 2)<sup>2</sup> + (y − 3)<sup>2</sup> = 13", ""),
        "## 5.3",
        ("S<sub>polkroga</sub> = " + U("13π", "2"), "Trikotnik OAB je pravokoten in leži v polkrogu nad premerom AB."),
        ("S<sub>OAB</sub> = " + U("4 · 6", "2") + " = 12", ""),
        ("!S = " + U("13π", "2") + " − 12", "Osenčena odseka sta polkrog brez trikotnika."),
    ],
)

p1n6 = naloga(
    "6", "geometrijski_liki_telesa", 6,
    r"V trikotniku \(ABC\) stranica \(AB\) meri 6 cm. Kot \(\alpha = \angle BAC\) meri 70° in kot \(\gamma = \angle ACB\) meri 30°. Izračunajte dolžino stranice \(AC\) in ploščino trikotnika \(ABC\). Rezultata zaokrožite na dve decimalki.",
    r"\(|AC| \approx 11{,}82\) cm, \(S \approx 33{,}31\ \mathrm{cm}^2\)",
    [
        ("β = 180° − 70° − 30° = 80°", ""),
        ("b = " + U("c sin β", "sin γ") + " = " + U("6 sin 80°", "sin 30°"), "Sinusni izrek."),
        ("!|AC| ≈ 11,82 cm", ""),
        ("!S = " + U("1", "2") + " b c sin α ≈ 33,31 cm<sup>2</sup>", ""),
    ],
)


def _p1n7(X, Y):
    return (crta(X, Y, -5, 1, 5, 1, RDECA, crtkano=True) + krivulja_omejena(X, Y, lambda x: (x - 2) / x, -5, 5, -5, 6)
            + tocka(X, Y, 2, 0, "2", -4, 14))


p1n7 = naloga(
    "7", "funkcije", 8,
    r"Racionalna funkcija \(f\) ima predpis \(f(x) = \dfrac{x - 2}{x}\)."
    r"<br>7.1. Zapišite enačbi asimptot grafa funkcije \(f\) in narišite njen graf. (3)<br>7.2. Izračunajte odvod funkcije \(f\). (2)<br>7.3. Izračunajte nedoločeni integral funkcije \(f\). (3)",
    r"7.1. \(x = 0\), \(y = 1\) &nbsp; 7.2. \(f'(x) = \dfrac{2}{x^2}\) &nbsp; 7.3. \(x - 2\ln|x| + C\)",
    [
        "## 7.1",
        ("!navpična asimptota x = 0,  vodoravna y = 1", "f(x) = 1 − 2/x."),
        ("@slika", mreza((-5, 5), (-5, 6), _p1n7, sirina=260)),
        "## 7.2",
        ("!f′(x) = (1 − 2x<sup>−1</sup>)′ = " + U("2", "x<sup>2</sup>"), ""),
        "## 7.3",
        ("!" + INT("", "") + " (1 − " + U("2", "x") + ") dx = x − 2 ln|x| + C", ""),
    ],
    snov=FUN + "racionalna_razlaga.html",
)


def _sin_tocke(X, Y):
    return tocka(X, Y, 1, 5, "(π/2, 5)", 4, -4) + tocka(X, Y, -1, 1, "(−π/2, 1)", -20, 14)


p1n8 = naloga(
    "8", "funkcije", 7,
    r"Rešite naslednji nalogi:<br>8.1. Na sliki je del grafa funkcije \(f\colon \mathbb{R} \to \mathbb{R}\) s predpisom \(f(x) = A\sin x + C\), kjer sta \(A, C \in \mathbb{R}\). "
    r"Funkcija \(f\) ima lokalni maksimum \(M = 5\) in lokalni minimum \(m = 1\). Določite števili \(A\) in \(C\). (2)"
    + trig_graf([(lambda x: 2 * math.sin(x) + 3, MODRA)], (-6, 4), (-0.5, 6), sirina=420, visina=180, risbe=_sin_tocke)
    + r"8.2. Dana je funkcija \(g\colon \mathbb{R} \to \mathbb{R}\) s predpisom \(g(x) = -2\sin x + 1\). Izračunajte vsa presečišča grafa funkcije \(g\) in premice z enačbo \(y = 2\). (5)",
    r"8.1. \(A = 2\), \(C = 3\) &nbsp; 8.2. \(\left(-\dfrac{\pi}{6} + 2k\pi, 2\right)\), \(\left(\dfrac{7\pi}{6} + 2k\pi, 2\right)\), \(k \in \mathbb{Z}\)",
    [
        "## 8.1",
        ("C = " + U("5 + 1", "2") + " = 3,  |A| = " + U("5 − 1", "2") + " = 2", "Sredina in polovica razlike med maksimumom in minimumom."),
        ("!A = 2,  C = 3", "Pri π/2 je maksimum, zato je A pozitiven."),
        "## 8.2",
        ("−2 sin x + 1 = 2  ⇒  sin x = −" + U("1", "2"), ""),
        ("!(−" + U("π", "6") + " + 2kπ, 2),  (" + U("7π", "6") + " + 2kπ, 2),  k ∈ ℤ", ""),
    ],
    snov=FUN + "kotne_razlaga.html",
)

p1n9 = naloga(
    "9", "verjetnostni_racun", 7,
    r"V vreči je 50 listkov, izmed katerih jih 40 prinaša nagrade, preostalih 10 pa ne."
    r"<br>9.1. Iz vreče naključno izvlečemo en listek. Izračunajte verjetnost dogodka \(A\), da izbrani listek prinese nagrado. (1)"
    r"<br>9.2. Iz vreče naključno hkrati izvlečemo dva listka. Izračunajte verjetnost dogodka \(B\), da oba izbrana listka prinašata nagrado. (3)"
    r"<br>9.3. Iz vreče naključno hkrati izvlečemo tri listke. Izračunajte verjetnost dogodka \(C\), da vsaj en izbrani listek prinese nagrado. (3)",
    r"9.1. \(\dfrac{4}{5}\) &nbsp; 9.2. \(\dfrac{156}{245} \approx 0{,}637\) &nbsp; 9.3. \(\dfrac{487}{490}\)",
    [
        ("!P(A) = " + U("40", "50") + " = " + U("4", "5"), ""),
        ("!P(B) = " + U(BINOM("40", "2"), BINOM("50", "2")) + " = " + U("780", "1225") + " = " + U("156", "245"), ""),
        ("P(C′) = " + U(BINOM("10", "3"), BINOM("50", "3")) + " = " + U("120", "19600") + " = " + U("3", "490"), "Nasprotni dogodek: noben listek ne prinese nagrade."),
        ("!P(C) = 1 − " + U("3", "490") + " = " + U("487", "490"), ""),
    ],
)

p1n10 = naloga(
    "10", "zaporedja_vrste", 5,
    r"Gospa Marija je 12.500 € vložila v banko, ki uporablja obrestno obrestovanje in 1,5 % letno obrestno mero. Banka pripiše obresti ob koncu vsakega iztečenega leta varčevanja. "
    r"Pri nalogi upoštevajte, da banka ne spreminja svojih pogojev in da Marija ne dviga denarja naslednja 4 leta."
    r"<br>10.1. Koliko evrov obresti so Mariji pripisali po prvem letu varčevanja? (2)<br>10.2. Koliko denarja je imela Marija na banki po štirih letih varčevanja? (3)",
    r"10.1. 187,50 € &nbsp; 10.2. 13.267,04 €",
    [
        ("!o = 12500 · 0,015 = 187,50 €", ""),
        ("!G = 12500 · 1,015<sup>4</sup> ≈ 13.267,04 €", "Vsako leto se glavnica pomnoži z obrestovalnim faktorjem 1,015."),
    ],
)

p1n11 = naloga(
    "11", "funkcije", 6,
    r"Zapišite število 2019 kot vsoto dveh realnih števil \(x\) in \(y\) tako, da bo vrednost izraza \(xy - 6x - 9y + 56\) največja.",
    r"\(2019 = 1011 + 1008\) (\(x = 1011\), \(y = 1008\))",
    [
        ("y = 2019 − x", ""),
        ("f(x) = x(2019 − x) − 6x − 9(2019 − x) + 56 = −x<sup>2</sup> + 2022x − 18115", "Kvadratna funkcija z negativnim vodilnim koeficientom ima maksimum v temenu."),
        ("p = " + U("2022", "2") + " = 1011", ""),
        ("!x = 1011,  y = 1008", ""),
    ],
    snov=FUN + "kvadratna_razlaga.html",
)

p1n12 = naloga(
    "12", "algebrski_izrazi_enacbe_neenacbe", 6,
    r"Na smučišču Mrzli vrh lahko smučarji kupijo celodnevno vozovnico za odrasle ali celodnevno vozovnico za otroke do 18. leta, ki je za 40 % cenejša od celodnevne vozovnice za odrasle. "
    r"Predšolskim otrokom lahko starši plačajo celodnevni smučarski tečaj pod vodstvom strokovnih vaditeljev. Cena vozovnice je v tem primeru všteta v ceno tečaja. "
    r"Člani družine Novak se odpravijo na celodnevno smučanje na Mrzli vrh. Oče, mama in petnajstletni Maks kupijo celodnevne vozovnice, petletna dvojčka Ana in Tim pa dan preživita z vaditelji na smučarskem tečaju. To družino Novak stane 261 €. "
    r"Tudi člani družine Drolc se odpravijo na celodnevno smučanje na Mrzli vrh. Oče, mama, desetletna Maja in trinajstletni Bor kupijo celodnevne vozovnice, štiriletna Julija pa preživi dan z vaditelji na smučarskem tečaju. To družino Drolc stane 197 €. "
    r"Kolikšna je cena celodnevne vozovnice za odrasle in kolikšna je cena celodnevnega tečaja za enega otroka?",
    r"Vozovnica za odrasle stane 35 €, tečaj 85 €.",
    [
        ("x … vozovnica za odrasle,  0,6x … otroška,  t … tečaj", ""),
        (SISTEM("2x + 0,6x + 2t = 261", "2x + 2 · 0,6x + t = 197"), ""),
        ("t = 197 − 3,2x  ⇒  2,6x + 394 − 6,4x = 261", "Iz druge enačbe izrazimo t."),
        ("!x = 35 €,  t = 85 €", ""),
    ],
)

POLA1 = [p1n1, p1n2, p1n3, p1n4, p1n5, p1n6, p1n7, p1n8, p1n9, p1n10, p1n11, p1n12]

# =================================================================== IZPITNA POLA 2 (višja raven)


def _vr1(X, Y):
    n = 40
    b = [(1, 0)] + [(math.cosh(t), math.sinh(t)) for t in [math.asinh(1) * i / n for i in range(1, n + 1)]]
    obm = (f"{X(1 / math.sqrt(2)):.1f},{Y(0):.1f} " + " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in b)
           + f" {X(math.sqrt(2)):.1f},{Y(1):.1f}")
    return (f'<polygon points="{obm}" fill="{MODRA}" fill-opacity="0.25" stroke="none"/>'
            + parametricna(X, Y, math.cosh, math.sinh, -1.8, 1.8) + parametricna(X, Y, lambda t: -math.cosh(t), math.sinh, -1.8, 1.8)
            + krivulja(X, Y, lambda x: math.sqrt(2) * x - 1, -1, 3.2, RDECA) + crta(X, Y, -3, -3, 3.5, 3.5, "currentColor", crtkano=True)
            + tocka(X, Y, math.sqrt(2), 1, "D₁", 6, 8) + tocka(X, Y, math.sqrt(2) + 1, math.sqrt(2) + 1, "P", 6, 4)
            + tocka(X, Y, -math.sqrt(2), 0, "F₁", -6, 14) + tocka(X, Y, math.sqrt(2), 0, "F₂", 2, 14)
            + f'<circle cx="{X(0):.1f}" cy="{Y(2):.1f}" r="{X(math.sqrt(6)) - X(0):.1f}" fill="none" stroke="currentColor" stroke-opacity="0.6"/>')


vr2n1 = naloga(
    "1", "stoznice", 14,
    r"Naloga 1 je obvezna. Nalogo rešite brez uporabe računala. Dana je hiperbola z enačbo \(x^2 - y^2 = 1\)."
    r"<br>1.1. Izračunajte enačbi tangent na dano hiperbolo v točkah \(D_1(\sqrt{2}, 1)\) in \(D_2(\sqrt{2}, -1)\). (3 točke)"
    r"<br>1.2. Tangenta \(t\) z enačbo \(y = \sqrt{2} \cdot x - 1\) seka asimptoto z enačbo \(y = x\) dane hiperbole v točki \(P\). Naj bosta \(F_1\) in \(F_2\) gorišči dane hiperbole. "
    r"Izračunajte točke \(P\), \(F_1\) in \(F_2\) ter zapišite enačbo krožnice skozi te tri točke. (7 točk)"
    r"<br>1.3. Območje, ki ga omejujeta tangenta \(t\) z enačbo \(y = \sqrt{2} \cdot x - 1\), dana hiperbola in abscisna os, zavrtimo okoli abscisne osi za 360°. Izračunajte volumen nastalega rotacijskega telesa. (4 točke)",
    r"1.1. \(y = \sqrt{2}x - 1\), \(y = -\sqrt{2}x + 1\) &nbsp; 1.2. \(P(\sqrt{2} + 1, \sqrt{2} + 1)\), \(F_{1,2}(\pm\sqrt{2}, 0)\), \(x^2 + (y - 2)^2 = 6\) &nbsp; 1.3. \(V = \dfrac{\pi(3\sqrt{2} - 4)}{6}\)",
    [
        "## 1.1",
        ("2x − 2yy′ = 0  ⇒  y′ = " + U("x", "y"), "Implicitno odvajanje."),
        ("!D<sub>1</sub>: k = " + S2 + ",  y = " + S2 + "x − 1", ""),
        ("!D<sub>2</sub>: k = −" + S2 + ",  y = −" + S2 + "x + 1", ""),
        "## 1.2",
        (S2 + "x − 1 = x  ⇒  x = " + U("1", S2 + " − 1") + " = " + S2 + " + 1", "Racionaliziramo imenovalec."),
        ("!P(" + S2 + " + 1, " + S2 + " + 1)", ""),
        ("e<sup>2</sup> = a<sup>2</sup> + b<sup>2</sup> = 2  ⇒  F<sub>1,2</sub>(±" + S2 + ", 0)", ""),
        ("S(0, q):  2 + q<sup>2</sup> = 2(" + S2 + " + 1)<sup>2</sup> − 2(" + S2 + " + 1)q + q<sup>2</sup>", "Središče leži na simetrali F₁F₂ (os y); enako oddaljeno od F₂ in P."),
        ("q = 2,  r<sup>2</sup> = 2 + 4 = 6", ""),
        ("!x<sup>2</sup> + (y − 2)<sup>2</sup> = 6", ""),
        ("@slika", mreza((-3, 4), (-2, 5), _vr1, sirina=280)),
        "## 1.3",
        ("t seka os x pri x = " + U("1", S2) + ",  hiperbola pri x = 1", ""),
        ("V<sub>1</sub> = " + U("π · 1<sup>2</sup> · (" + S2 + " − 1/" + S2 + ")", "3") + " = " + U("π" + S2, "6"), "Stožec, ki nastane z vrtenjem tangente od osi x do D₁."),
        ("V<sub>2</sub> = π" + INT(S2, "1") + " (x<sup>2</sup> − 1) dx = " + U("π(2 − " + S2 + ")", "3"), "Od stožca odštejemo telo pod hiperbolo."),
        ("!V = V<sub>1</sub> − V<sub>2</sub> = " + U("π(3" + S2 + " − 4)", "6"), ""),
    ],
)


def _predor():
    cx, cy, r = 110, 110, 90
    P = lambda a: (cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a)))
    C, D, A, B = P(35), P(145), P(215), P(325)
    d = [f'<path d="M{D[0]:.1f},{D[1]:.1f} A{r},{r} 0 0 1 {C[0]:.1f},{C[1]:.1f} L{B[0]:.1f},{B[1]:.1f} L{A[0]:.1f},{A[1]:.1f} Z" fill="currentColor" fill-opacity="0.25" stroke="none"/>',
         f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="currentColor" stroke-width="1.5"/>',
         f'<polygon points="{A[0]:.1f},{A[1]:.1f} {B[0]:.1f},{B[1]:.1f} {C[0]:.1f},{C[1]:.1f} {D[0]:.1f},{D[1]:.1f}" fill="none" stroke="currentColor" stroke-width="1.5"/>',
         f'<polyline points="{D[0]:.1f},{D[1]:.1f} {cx},{cy} {C[0]:.1f},{C[1]:.1f}" fill="none" stroke="currentColor"/>',
         f'<circle cx="{cx}" cy="{cy}" r="2.5" fill="currentColor"/>',
         f'<text x="{cx - 4}" y="{cy + 16}" font-size="12" font-style="italic" fill="currentColor">S</text>',
         f'<text x="{cx - 4}" y="{cy - 14}" font-size="12" font-style="italic" fill="currentColor">φ</text>',
         f'<text x="{D[0] - 14:.1f}" y="{D[1]:.1f}" font-size="12" font-style="italic" fill="currentColor">D</text>',
         f'<text x="{C[0] + 4:.1f}" y="{C[1]:.1f}" font-size="12" font-style="italic" fill="currentColor">C</text>',
         f'<text x="{A[0] - 14:.1f}" y="{A[1] + 6:.1f}" font-size="12" font-style="italic" fill="currentColor">A</text>',
         f'<text x="{B[0] + 4:.1f}" y="{B[1] + 6:.1f}" font-size="12" font-style="italic" fill="currentColor">B</text>']
    return svg(220, 220, "".join(d), "Krog z včrtanim pravokotnikom in osenčenim odsekom")


vr2n2 = naloga(
    "2", "geometrijski_liki_telesa", 14,
    r"Naloga 2 je obvezna. Dana je krožnica s polmerom 6 in središčem \(S\). Točke \(A\), \(B\), \(C\) in \(D\) rišemo na krožnico tako, da sta kota \(\angle BAD\) in \(\angle ABC\) prava kota (glejte sliko na eno izmed možnih narisanih situacij). "
    r"Velikost kota \(\angle CSD\) je odvisna od izbire položajev točk \(A\), \(B\), \(C\) in \(D\) na krožnici." + _predor()
    + r"2.1. Dokažite, da je za poljubne tako narisane točke \(A\), \(B\), \(C\) in \(D\) ploščina osenčenega območja v odvisnosti od velikosti kota \(\varphi = \angle CSD\) enaka \(S(\varphi) = 54\sin\varphi + 18\varphi\), če je kot \(\varphi\) izražen v radianih. (4 točke)"
    r"<br>2.2. Za kateri topi kot \(\varphi = \angle CSD\) je ploščina osenčenega območja največja? Kot zaokrožite na desetinko stopinje. (4 točke)"
    r"<br>2.3. Zgornja slika prikazuje tudi prerez predora z ravnino, ki je pravokotna na smer vožnje. Krožnica na sliki ima polmer 6 m, širina predora je \(|AB| = 6\) m, njegova dolžina pa je 120 m. "
    r"Ukrivljen strop in stene predora bodo prepleskali. V ta namen so kupili 400 ℓ barve. Ali bo barve dovolj, če za \(40\ \mathrm{m}^2\) porabijo natanko 5 ℓ barve? Zapišite odgovor in ga utemeljite. (6 točk)",
    r"2.2. \(\varphi \approx 109{,}5°\) &nbsp; 2.3. Ne: površina je \(240\pi + 1440\sqrt{3} \approx 3248\ \mathrm{m}^2\), za kar potrebujejo približno 406 ℓ barve.",
    [
        "## 2.1",
        ("ABCD je pravokotnik", "Prava kota pri A in B sta obodna kota nad premeroma BD in AC, zato se diagonali sekata v S."),
        ("S<sub>ABCD</sub> = 4 · " + U("1", "2") + " r<sup>2</sup> sin φ = 2r<sup>2</sup> sin φ", "Štirje trikotniki s skupnim vrhom S; sin(π − φ) = sin φ."),
        ("S<sub>odseka</sub> = " + U("1", "2") + "r<sup>2</sup>φ − " + U("1", "2") + "r<sup>2</sup> sin φ", "Izsek nad DC brez trikotnika DSC."),
        ("!S(φ) = " + U("3", "2") + "r<sup>2</sup> sin φ + " + U("1", "2") + "r<sup>2</sup>φ = 54 sin φ + 18φ", "r = 6."),
        "## 2.2",
        ("S′(φ) = 54 cos φ + 18 = 0  ⇒  cos φ = −" + U("1", "3"), ""),
        ("!φ ≈ 109,5°", "S″(φ) = −54 sin φ < 0, zato je to maksimum."),
        "## 2.3",
        ("∠CSD = ∠ASB = 60°", "Trikotnik ASB je enakostraničen (|AB| = r = 6)."),
        ("lok DC = r · " + U("π", "3") + " = 2π m,  |BC| = 6" + S3 + " m", "Kot BSC meri 120°, |BC| = 2r sin 60°."),
        ("P = 120 · (2π + 12" + S3 + ") = 240π + 1440" + S3 + " ≈ 3248 m<sup>2</sup>", "Strop (lok) in dve steni, krat dolžina predora."),
        ("!" + U("3248", "40") + " · 5 ≈ 406 ℓ > 400 ℓ: barve ne bo dovolj.", ""),
    ],
)


def _vr3(X, Y):
    return krivulja_omejena(X, Y, lambda x: 2 ** (-x / 2), -4, 4, -1, 5) + tocka(X, Y, -1, math.sqrt(2), "P(−1, √2)", -70, -4) + tocka(X, Y, 0, 1)


vr2n3 = naloga(
    "3", "funkcije", 12,
    r"Naloga 3 je izbirna (izberete nalogo 3 ali 4). Naj bo dana funkcija \(f\colon \mathbb{R} \to \mathbb{R}\) s predpisom \(f(x) = 2^{-\frac{x}{2}}\)."
    r"<br>3.1. Narišite graf funkcije \(f\). (1 točka)"
    r"<br>3.2. Izračunajte enačbo normale na graf funkcije \(f\) v presečišču grafa funkcije \(f\) in premice z enačbo \(y = \sqrt{2}\). Nalogo rešite brez uporabe računala. (5 točk)"
    r"<br>3.3. Zapišite predpis inverzne funkcije \(f^{-1}\) funkcije \(f\). Izračunajte še \(f\left(\dfrac{1}{2}\right)\), \(f^{-1}\left(\dfrac{1}{2}\right)\), \(f(1)\) in \(f^{-1}(1)\) ter dokažite, da ima enačba \(f(x) = f^{-1}(x)\) na intervalu \(\left[\dfrac{1}{2}, 1\right]\) vsaj eno rešitev. (4 točke)"
    r"<br>3.4. Izračunajte limito \(\lim\limits_{h\to 0} \dfrac{f(-1 + h) - f(-1)}{h}\). (2 točki)",
    r"3.2. \(y - \sqrt{2} = \dfrac{\sqrt{2}}{\ln 2}(x + 1)\) &nbsp; 3.3. \(f^{-1}(x) = -2\log_2 x\); \(f\left(\tfrac{1}{2}\right) = \dfrac{1}{\sqrt[4]{2}}\), \(f^{-1}\left(\tfrac{1}{2}\right) = 2\), \(f(1) = \dfrac{\sqrt{2}}{2}\), \(f^{-1}(1) = 0\) &nbsp; 3.4. \(-\dfrac{\sqrt{2}\ln 2}{2}\)",
    [
        "## 3.1",
        ("@slika", mreza((-4, 4), (-1, 5), _vr3, sirina=240)),
        (None, "Padajoča eksponentna funkcija z osnovo 1/√2, ki gre skozi (0, 1)."),
        "## 3.2",
        ("2<sup>−x/2</sup> = 2<sup>1/2</sup>  ⇒  x = −1,  P(−1, " + S2 + ")", ""),
        ("f′(x) = −" + U("ln 2", "2") + " · 2<sup>−x/2</sup>,  f′(−1) = −" + U(S2 + " ln 2", "2"), ""),
        ("k<sub>n</sub> = " + U("2", S2 + " ln 2") + " = " + U(S2, "ln 2"), "Normala je pravokotna na tangento."),
        ("!y − " + S2 + " = " + U(S2, "ln 2") + "(x + 1)", ""),
        "## 3.3",
        ("y = 2<sup>−x/2</sup>  ⇒  x = −2 log<sub>2</sub> y", ""),
        ("!f<sup>−1</sup>(x) = −2 log<sub>2</sub> x", ""),
        ("!f(" + U("1", "2") + ") = 2<sup>−1/4</sup> ≈ 0,84,  f<sup>−1</sup>(" + U("1", "2") + ") = 2,  f(1) = " + U(S2, "2") + ",  f<sup>−1</sup>(1) = 0", ""),
        ("f − f<sup>−1</sup>: pri 1/2 negativna, pri 1 pozitivna", "Razlika zveznih funkcij spremeni predznak, zato ima na [1/2, 1] ničlo."),
        "## 3.4",
        ("!" + LIM("h→0") + " " + U("f(−1 + h) − f(−1)", "h") + " = f′(−1) = −" + U(S2 + " ln 2", "2"), "To je definicija odvoda v točki −1."),
    ],
    snov=FUN + "eksponentna_razlaga.html",
)

vr2n4 = naloga(
    "4", "zaporedja_vrste", 12,
    r"Naloga 4 je izbirna (izberete nalogo 3 ali 4). Za poljubno realno število \(x\) definiramo geometrijsko zaporedje, katerega prvi člen je enak \(x\), drugi člen pa je enak \(x^3 - 4x\)."
    r"<br>4.1. Poiščite vsa realna števila \(x\), za katera je drugi člen enak 15. Nalogo rešite brez uporabe računala. (2 točki)"
    r"<br>4.2. Poiščite vsa realna števila \(x\), za katera je pripadajoča geometrijska vrsta konvergentna. Nalogo rešite brez uporabe računala. (7 točk)"
    r"<br>4.3. Naj bo \(x = \dfrac{11}{5}\) in naj ima pripadajoče geometrijsko zaporedje splošni člen \(a_n\). Poiščite najmanjše naravno število \(n\), za katerega je razlika \(\displaystyle\sum_{i=1}^{\infty} a_i - \sum_{i=1}^{n} a_i\) manjša od \(\dfrac{1}{100}\). (3 točke)",
    r"4.1. \(x = 3\) &nbsp; 4.2. \(x \in (-\sqrt{5}, -\sqrt{3}) \cup (\sqrt{3}, \sqrt{5}) \cup \{0\}\) &nbsp; 4.3. \(n = 42\)",
    [
        "## 4.1",
        ("x<sup>3</sup> − 4x − 15 = (x − 3)(x<sup>2</sup> + 3x + 5) = 0", "x = 3 uganemo, nato delimo s Hornerjem."),
        ("!x = 3", "Kvadratni faktor ima D = 9 − 20 < 0."),
        "## 4.2",
        ("q = " + U("x<sup>3</sup> − 4x", "x") + " = x<sup>2</sup> − 4  (x ≠ 0)", ""),
        ("|x<sup>2</sup> − 4| < 1  ⇒  3 < x<sup>2</sup> < 5", "Geometrijska vrsta konvergira pri |q| < 1."),
        ("!x ∈ (−" + K("5") + ", −" + S3 + ") ∪ (" + S3 + ", " + K("5") + ") ∪ {0}", "Pri x = 0 so vsi členi enaki 0, zato vrsta konvergira (k vsoti 0)."),
        "## 4.3",
        ("q = " + U("121", "25") + " − 4 = " + U("21", "25"), ""),
        ("Σ − s<sub>n</sub> = " + U("a<sub>1</sub> q<sup>n</sup>", "1 − q") + " = " + U("55", "4") + " · (" + U("21", "25") + ")<sup>n</sup> < " + U("1", "100"), "Ostanek vrste."),
        ("n > " + U("ln 1375", "ln(25/21)") + " ≈ 41,45", ""),
        ("!n = 42", ""),
    ],
)

POLE = [
    ("osnovna", 1, POLA1),
    ("visja", 1, POLA1),
    ("visja", 2, [vr2n1, vr2n2, vr2n3, vr2n4]),
]
