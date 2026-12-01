# Zimski rok 2024 (februar 2025), poklicna matura, prava pola RIC P243-C101-1-1; rešitve po navodilih P243-C101-1-3.
from lib import U, naloga, tabela, mreza, krivulja, tocka, svg, MODRA, RDECA
from slike import krivulja_omejena

LETO, ROK = 2024, "zimski"
DATUM = "četrtek, 6. februar 2025"
RIC = {"pola": "https://www.ric.si/mma/P243-C101-1-1.pdf/2025040611133009/?m=1743930810",
       "ocenjevanje": "https://www.ric.si/mma/P243-C101-1-3.pdf/2025040611132912/?m=1743930809"}


def skatla(mn, q1, me, q3, mx, od, do, sirina=440):
    X = lambda v: 15 + (v - od) / (do - od) * (sirina - 30)
    d = [f'<line x1="{X(od)}" y1="70" x2="{X(do)}" y2="70" stroke="currentColor"/>']
    for v in range(od, do + 1):
        d.append(f'<line x1="{X(v):.1f}" y1="66" x2="{X(v):.1f}" y2="74" stroke="currentColor"/>')
        d.append(f'<text x="{X(v):.1f}" y="86" font-size="8" text-anchor="middle" fill="currentColor">{v}</text>')
    d.append(f'<line x1="{X(mn):.1f}" y1="30" x2="{X(q1):.1f}" y2="30" stroke="currentColor"/><line x1="{X(q3):.1f}" y1="30" x2="{X(mx):.1f}" y2="30" stroke="currentColor"/>')
    d.append(f'<line x1="{X(mn):.1f}" y1="20" x2="{X(mn):.1f}" y2="40" stroke="currentColor"/><line x1="{X(mx):.1f}" y1="20" x2="{X(mx):.1f}" y2="40" stroke="currentColor"/>')
    d.append(f'<rect x="{X(q1):.1f}" y="15" width="{X(q3) - X(q1):.1f}" height="30" fill="{MODRA}" fill-opacity="0.2" stroke="currentColor"/>')
    d.append(f'<line x1="{X(me):.1f}" y1="15" x2="{X(me):.1f}" y2="45" stroke="currentColor" stroke-width="1.5"/>')
    return svg(sirina, 95, "".join(d), "Škatla z brki")


_fb1 = lambda x: -x * x + 2 * x + 3

NALOGE = [
    naloga("A1", "statistika_pm", 4,
           r"Pisnega ocenjevanja znanja iz matematike se je udeležilo \(28\) dijakov. Razporeditev točk je učitelj prikazal s škatlo z brki." + skatla(8, 16, 23, 25, 30, 4, 33)
           + r"Zapišite najmanjše in največje število doseženih točk, mediano in variacijski razmik.",
           r"najmanj \(8\), največ \(30\), \(Me = 23\), variacijski razmik \(22\)",
           [("!min = 8, max = 30", "Konca brkov."), ("!Me = 23", "Črta v škatli."), ("!R = 30 − 8 = 22", "Variacijski razmik je razlika med največjo in najmanjšo vrednostjo.")]),
    naloga("A2", "kombinatorika_verjetnost", 4,
           r"Običajni komplet ima \(52\) kart: štiri barve (križ, karo, srce, pik), v vsaki karte \(2, 3, \ldots, 10\), J, Q, K in A. Iz kompleta naključno izvlečemo eno karto. Izračunajte verjetnost dogodka \(A\), da izvlečemo asa. Na poseben kup položimo vse srčeve karte. Iz tega kupa naključno izvlečemo eno karto. Izračunajte verjetnost dogodka \(B\), da izvlečemo asa.",
           r"\(P(A) = \dfrac{1}{13}\), \(P(B) = \dfrac{1}{13}\)",
           [("!P(A) = 4/52 = 1/13", "Asi so štirje."), ("!P(B) = 1/13", "Srčevih kart je 13, med njimi en as.")]),
    naloga("A3", "stevila_deljivost", 4,
           r"Zapišite vsa trimestna naravna števila oblike \(\overline{6x1}\) (\(x\) je števka na mestu desetic), ki so manjša od \(641\). Izračunajte vsoto števk največjega od teh števil.",
           r"\(601, 611, 621, 631\); vsota števk \(10\)",
           [("!601, 611, 621, 631", "Števka desetic je lahko 0, 1, 2 ali 3 (641 ni manjše od 641)."), ("!6 + 3 + 1 = 10", "")]),
    naloga("A4", "eksponentna_logaritemska", 4,
           r"Zapišite realne rešitve enačb: \(3x - 1 = 0\), \(x^3 - 1 = 0\), \(3^x - 1 = 0\), \(\log_3 x - 1 = 0\).",
           r"\(x = \dfrac{1}{3}\), \(x = 1\), \(x = 0\), \(x = 3\)",
           [("!3x = 1  ⇒  x = " + U("1", "3"), ""), ("!x<sup>3</sup> = 1  ⇒  x = 1", "Edina realna rešitev."),
            ("!3<sup>x</sup> = 1 = 3<sup>0</sup>  ⇒  x = 0", ""), ("!log<sub>3</sub> x = 1  ⇒  x = 3", "")]),
    naloga("A5", "zaporedja_pm", 4,
           r"Dano je aritmetično zaporedje s splošnim členom \(a_n = 54 - 7n\). Izračunajte prvi in štirideseti člen tega zaporedja. Izračunajte tudi vsoto prvih \(40\) členov.",
           r"\(a_1 = 47\), \(a_{40} = -226\), \(s_{40} = -3580\)",
           [("!a<sub>1</sub> = 47", ""), ("!a<sub>40</sub> = 54 − 280 = −226", ""), ("!s<sub>40</sub> = 40/2 · (47 − 226) = −3580", "")]),
    naloga("A6", "polinomi_racionalna", 4,
           r"Dana sta polinoma \(p(x) = x^3 - 2\) in \(q(x) = x + 2\). Izračunajte količnik \(k\) in ostanek \(o\) pri deljenju polinoma \(p\) s polinomom \(q\).",
           r"\(k(x) = x^2 - 2x + 4\), \(o = -10\)",
           [("@slika", tabela(["", "1", "0", "0", "−2"], [["−2", "", "−2", "4", "−8"], ["", "1", "−2", "4", "−10"]])),
            (None, "Hornerjev algoritem z ničlo delitelja x = −2; manjkajoče potence zapišemo z 0."),
            ("!k(x) = x<sup>2</sup> − 2x + 4", ""), ("!o = −10", "")]),
    naloga("A7", "izrazi_potence", 4,
           r"Dan je izraz \(A = 3x^3 - 3x^2 - 6x\). Natančno izračunajte vrednost izraza \(A\) za \(x = \sqrt{3}\). Izraz \(A\) razstavite.",
           r"\(A(\sqrt{3}) = 3\sqrt{3} - 9\), \(A = 3x(x - 2)(x + 1)\)",
           [("3 · 3√3 − 3 · 3 − 6√3", "(√3)³ = 3√3, (√3)² = 3."), ("!= 3√3 − 9", ""),
            ("3x(x<sup>2</sup> − x − 2)", "Izpostavimo 3x."), ("!A = 3x(x − 2)(x + 1)", "Vietovo pravilo.")]),
    naloga("A8", "ulomki_odstotki", 5,
           r"V proizvodnji mlečnih izdelkov so zmanjšali plastenke, v katere polnijo jogurt, z \(0{,}8\ \ell\) na \(0{,}6\ \ell\). Ceno napolnjene plastenke so znižali z \(1{,}96\) EUR na \(1{,}62\) EUR. Za koliko EUR se je pri tem spremenila cena \(1\ \ell\) jogurta?",
           r"Cena \(1\ \ell\) jogurta se je zvišala za \(0{,}25\) EUR.",
           [("1,96 : 0,8 = 2,45 EUR", "Prej."), ("1,62 : 0,6 = 2,70 EUR", "Zdaj."), ("!2,70 − 2,45 = 0,25 EUR", "Cena litra se je zvišala za 0,25 EUR.")]),
    naloga("A9", "obsegi_ploscine", 5,
           r"Ploščina trapeza \(ABCD\) je \(20\ \mathrm{cm}^2\), višina trapeza je \(7\ \mathrm{cm}\), ploščina trikotnika \(ABD\) pa je \(14\ \mathrm{cm}^2\). Izračunajte dolžino osnovnic \(a\) in \(c\) trapeza.",
           r"\(a = 4\ \mathrm{cm}\), \(c = \dfrac{12}{7}\ \mathrm{cm} \doteq 1{,}71\ \mathrm{cm}\)",
           [(None, "Trikotnik ABD ima osnovnico a = |AB| in enako višino kot trapez."),
            ("!a · 7/2 = 14  ⇒  a = 4 cm", ""), ("(4 + c)/2 · 7 = 20  ⇒  4 + c = 40/7", "Ploščina trapeza."), ("!c = " + U("12", "7") + " cm ≐ 1,71 cm", "")]),
    naloga("A10", "polinomi_racionalna", 6,
           r"Dana je racionalna funkcija \(f(x) = \dfrac{(x + 2)(x^2 + 1)}{x^3 - 3}\). Izračunajte presečišči grafa funkcije \(f\) s koordinatnima osema.",
           r"\(P_y\left(0, -\dfrac{2}{3}\right)\), \(P_x(-2, 0)\)",
           [("f(0) = 2 · 1/(−3) = −" + U("2", "3"), ""), ("!P<sub>y</sub>(0, −" + U("2", "3") + ")", ""),
            ("(x + 2)(x<sup>2</sup> + 1) = 0", "Ničle so ničle števca; x² + 1 nima realnih ničel."), ("!P<sub>x</sub>(−2, 0)", "")]),
    naloga("A11", "linearna_funkcija", 6,
           r"Tim bi rad izračunal priporočeni najvišji srčni utrip. Prvi postopek: od števila \(220\) odštejemo naša leta. Drugi postopek: od števila \(202\) odštejemo zmnožek števila \(0{,}55\) in naših let. Izračunajte Timov priporočeni najvišji srčni utrip pri starosti \(20\) let po obeh postopkih. Izračunajte, pri kateri starosti je priporočeni najvišji srčni utrip enak ne glede na postopek.",
           r"\(200\) in \(191\); pri \(40\) letih",
           [("!220 − 20 = 200", ""), ("!202 − 0,55 · 20 = 191", ""), ("220 − x = 202 − 0,55x  ⇒  18 = 0,45x", ""), ("!x = 40 let", "")]),
    naloga("B1", ["kvadratna_funkcija", "odvod_pm"], 10,
           r"Na sliki je graf funkcije \(f(x) = -x^2 + 2x + c\), ki poteka skozi točko \(A(2, 3)\)."
           + mreza((-4.5, 4.5), (-2.5, 5.5), lambda X, Y: krivulja(X, Y, _fb1, -1.6, 3.6) + tocka(X, Y, 2, 3, "A(2, 3)"), sirina=260)
           + r"1.1. Zapišite vrednost konstante \(c\), koordinati temena, največji interval, na katerem \(f\) narašča, in vsa realna števila \(x\), za katera je \(f\) pozitivna. (4 točke)<br>1.2. Napišite enačbo tangente na graf funkcije \(f\) v točki \(A\). (6 točk)",
           r"1.1. \(c = 3\), \(T(1, 4)\), \((-\infty, 1]\), \(x \in (-1, 3)\) &nbsp; 1.2. \(y = -2x + 7\)",
           ["## 1.1", ("!−4 + 4 + c = 3  ⇒  c = 3", "Točka A leži na grafu."), ("!T(1, 4)", "p = −b/(2a) = 1, q = f(1) = 4."),
            ("!(−∞, 1]", "Parabola je obrnjena navzdol, narašča levo od temena."), ("!x ∈ (−1, 3)", "Ničli −1 in 3; med njima je graf nad osjo x."),
            "## 1.2", ("f′(x) = −2x + 2", ""), ("k = f′(2) = −2", ""), ("3 = −2 · 2 + n  ⇒  n = 7", ""), ("!y = −2x + 7", "")]),
    naloga("B2", ["trikotnik_kotne", "povrsine_prostornine"], 10,
           r"Dan je pravokotni trikotnik s katetama dolžine \(8\ \mathrm{cm}\) in \(15\ \mathrm{cm}\).<br>2.1. Izračunajte dolžino hipotenuze in velikost najmanjšega kota danega trikotnika v stopinjah in minutah. (5 točk)<br>2.2. Dani trikotnik zavrtimo za \(360^\circ\) okrog daljše katete. Narišite skico nastale vrtenine. Izračunajte prostornino in površino vrtenine. (5 točk)",
           r"2.1. \(17\ \mathrm{cm}\), \(28^\circ 4'\) &nbsp; 2.2. stožec, \(V = 320\pi\ \mathrm{cm}^3 \doteq 1005{,}3\ \mathrm{cm}^3\), \(P = 200\pi\ \mathrm{cm}^2 \doteq 628{,}3\ \mathrm{cm}^2\)",
           ["## 2.1", ("!c = √(64 + 225) = 17 cm", ""), ("tan φ = 8/15", "Najmanjši kot leži nasproti najkrajše stranice."), ("!φ ≐ 28,07° = 28° 4′", "0,07° · 60 ≐ 4′."),
            "## 2.2", (None, "Nastane stožec z višino v = 15 cm, polmerom r = 8 cm in stranico s = 17 cm."),
            ("!V = πr<sup>2</sup>v/3 = π · 64 · 15/3 = 320π ≐ 1005,3 cm<sup>3</sup>", ""),
            ("!P = πr<sup>2</sup> + πrs = 64π + 136π = 200π ≐ 628,3 cm<sup>2</sup>", "")]),
    naloga("B3", ["zaporedja_pm", "eksponentna_logaritemska"], 10,
           r"Dano je naraščajoče zaporedje s splošnim členom \(a_n = \log_3\left(3^{n - 2}\right)\).<br>3.1. Izračunajte prve štiri člene zaporedja in narišite graf zaporedja. Ali je zaporedje navzdol omejeno? Če je, zapišite spodnjo mejo. (6 točk)<br>3.2. Kateri člen zaporedja je enak \(12\)? (4 točke)",
           r"3.1. \(-1, 0, 1, 2\); navzdol omejeno, \(m = -1\) &nbsp; 3.2. \(a_{14} = 12\)",
           ["## 3.1", ("a<sub>n</sub> = n − 2", "log₃ 3ᵏ = k."), ("!a<sub>1</sub> = −1, a<sub>2</sub> = 0, a<sub>3</sub> = 1, a<sub>4</sub> = 2", ""),
            ("@slika", mreza((-0.5, 5.5), (-2, 4), lambda X, Y: "".join(tocka(X, Y, n, n - 2) for n in range(1, 6)), sirina=220)),
            ("!Zaporedje je navzdol omejeno, m = −1.", "Naraščajoče zaporedje je navzdol omejeno s prvim členom."),
            "## 3.2", ("n − 2 = 12", ""), ("!n = 14", "Štirinajsti člen je enak 12.")]),
]
