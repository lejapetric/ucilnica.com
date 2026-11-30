# Zimski rok 2021 (februar 2022), poklicna matura, prava pola RIC P213-C101-1-1; rešitve po navodilih P213-C101-1-3.
import math
from lib import U, naloga, tabela, mreza, krivulja, tocka, svg, MODRA, RDECA
from slike import krivulja_omejena, crta, poligon

LETO, ROK = 2021, "zimski"
DATUM = "sreda, 2. februar 2022"
RIC = {"pola": "https://www.ric.si/mma/P213-C101-1-1.pdf/2022040612531738/?m=1649242397",
       "ocenjevanje": "https://www.ric.si/mma/P213-C101-1-3.pdf/2022040612531718/?m=1649242397"}

_temp = [("2010", "−1,8"), ("2011", "0,1"), ("2012", "−0,4"), ("2013", "−0,7"), ("2014", "0"), ("2015", "0,5"), ("2016", "−0,4"), ("2017", "−0,2"), ("2018", "0,1"), ("2019", "0,2")]


def _palcke():
    d, x = [], 20
    for n in (1, 2, 3):
        w = n * 40
        d.append(f'<rect x="{x}" y="20" width="{w}" height="10" rx="3" fill="{MODRA}" fill-opacity="{0.3 + 0.2 * n}" stroke="currentColor"/>'
                 f'<text x="{x + w / 2}" y="46" font-size="11" text-anchor="middle" fill="currentColor">{n} cm</text>')
        x += w + 2
    return svg(x + 20, 55, "".join(d), "Niz iz palčk dolžin 1 cm, 2 cm in 3 cm.")


def _mreza_piramide():
    d = [f'<rect x="110" y="90" width="160" height="120" fill="{MODRA}" fill-opacity="0.15" stroke="currentColor"/>',
         f'<polygon points="110,90 270,90 190,-58" fill="none" stroke="currentColor"/>'.replace("-58", "0"),
         f'<polygon points="110,210 270,210 190,300" fill="none" stroke="currentColor"/>',
         f'<polygon points="110,90 110,210 20,150" fill="none" stroke="currentColor"/>',
         f'<polygon points="270,90 270,210 360,150" fill="none" stroke="currentColor"/>',
         '<line x1="190" y1="210" x2="190" y2="300" stroke="currentColor" stroke-dasharray="4 3"/>',
         '<line x1="270" y1="150" x2="360" y2="150" stroke="currentColor" stroke-dasharray="4 3"/>',
         '<text x="190" y="226" font-size="12" text-anchor="middle" fill="currentColor">a = 20 cm</text>',
         '<text x="262" y="154" font-size="12" text-anchor="end" fill="currentColor">b = 15 cm</text>',
         '<text x="196" y="265" font-size="12" fill="currentColor">v₁</text>', '<text x="310" y="144" font-size="12" fill="currentColor">v₂</text>']
    return svg(380, 310, "".join(d), "Mreža piramide s pravokotno osnovno ploskvijo in štirimi trikotniki.")


NALOGE = [
    naloga("A1", "statistika_pm", 4,
           r"V preglednici je povprečna letna temperatura na Kredarici od leta 2010 do 2019. Izračunajte aritmetično sredino in mediano. Kolikokrat v drugi polovici obdobja je bila temperatura nad mediano?"
           + tabela(["Leto"] + [l for l, _ in _temp], [["T [°C]"] + [t for _, t in _temp]]),
           r"\(\bar{x} = -0{,}26\ ^\circ\mathrm{C}\), \(Me = -0{,}1\ ^\circ\mathrm{C}\); \(3\)-krat",
           [("!x̄ = −2,6/10 = −0,26 °C", "Vsota vseh desetih vrednosti je −2,6."),
            ("−1,8; −0,7; −0,4; −0,4; −0,2; 0; 0,1; 0,1; 0,2; 0,5", "Urejene vrednosti."),
            ("!Me = (−0,2 + 0)/2 = −0,1 °C", "Povprečje 5. in 6. vrednosti."),
            ("!3-krat", "2015–2019: nad −0,1 so 0,5; 0,1 in 0,2.")]),
    naloga("A2", "polinomi_racionalna", 4,
           r"Poenostavite izraz \(\dfrac{a^2 - 3a}{(a - 3)(a + 3)} : \dfrac{a}{a^2 - 2a - 15}\) za vrednosti \(a\), za katere je definiran.",
           r"\(a - 5\)",
           [("a<sup>2</sup> − 3a = a(a − 3)", ""), ("a<sup>2</sup> − 2a − 15 = (a − 5)(a + 3)", ""),
            (U("a(a − 3)", "(a − 3)(a + 3)") + " · " + U("(a − 5)(a + 3)", "a"), ""), ("!= a − 5", "")]),
    naloga("A3", "linearna_funkcija", 4,
           r"Zapišite koordinati središča daljice \(AB\) na sliki in izračunajte njeno dolžino."
           + mreza((-3.5, 4.5), (-0.5, 6.5), lambda X, Y: crta(X, Y, -2, 1, 3, 5, barva=MODRA) + tocka(X, Y, -2, 1, "A") + tocka(X, Y, 3, 5, "B"), sirina=240),
           r"\(S\left(\dfrac{1}{2}, 3\right)\), \(|AB| = \sqrt{41}\)",
           [("A(−2, 1), B(3, 5)", ""), ("!S(" + U("1", "2") + ", 3)", "Povprečje koordinat."),
            ("!|AB| = √(5<sup>2</sup> + 4<sup>2</sup>) = √41 ≐ 6,40", "")]),
    naloga("A4", ["kvadratna_funkcija", "odvod_pm"], 4,
           r"Na sliki je graf funkcije \(f(x) = ax^2 + bx + c\)."
           + mreza((-4.5, 4.5), (-4.5, 4.5), lambda X, Y: krivulja_omejena(X, Y, lambda x: -(x + 3) * (x - 1), -4.5, 4.5, -4.5, 4.5), sirina=220)
           + r"Izberite pravilno možnost.<br>4.1. Diskriminanta: A \(D < 0\), B \(D = 0\), C \(D > 0\).<br>4.2. Vodilni koeficient: A \(a < 0\), B \(a = 0\), C \(a > 0\).<br>4.3. Odvod pri \(x = -10\): A \(f'(-10) < 0\), B \(f'(-10) = 0\), C \(f'(-10) > 0\).<br>4.4. Funkcija je pozitivna na intervalu: A \((-\infty, -1)\), B \((-3, 1)\), C \([-3, 1]\).",
           r"4.1. C &nbsp; 4.2. A &nbsp; 4.3. C &nbsp; 4.4. B",
           [("!4.1. C", "Dve ničli (−3 in 1)."), ("!4.2. A", "Parabola je obrnjena navzdol."),
            ("!4.3. C", "Levo od temena funkcija narašča."), ("!4.4. B", "Med ničlama, krajišči nista vključeni.")]),
    naloga("A5", "linearna_funkcija", 4,
           r"Narišite množico točk \((x, y)\), za katere velja \(-\dfrac{1}{2} < x \le 2\) in \(1 \le y\).",
           r"navpičen pas med \(x = -\dfrac{1}{2}\) (črtkano) in \(x = 2\) (polno), nad premico \(y = 1\)",
           [("@slika", mreza((-2.5, 3.5), (-1.5, 4.5), lambda X, Y: f'<rect x="{X(-0.5)}" y="{Y(4.5)}" width="{X(2) - X(-0.5)}" height="{Y(1) - Y(4.5)}" fill="{MODRA}" fill-opacity="0.3"/>'
                             + crta(X, Y, -0.5, 1, -0.5, 4.5, barva=MODRA, crtkano=True) + crta(X, Y, 2, 1, 2, 4.5, barva=MODRA) + crta(X, Y, -0.5, 1, 2, 1, barva=MODRA), sirina=240)),
            (None, "Meja x = −1/2 ni vključena (črtkana), meji x = 2 in y = 1 sta vključeni.")]),
    naloga("A6", "zaporedja_pm", 4,
           r"Izračunajte količnik geometrijskega zaporedja, katerega drugi člen je \(2\) in tretji \(\dfrac{2}{3}\). Izračunajte tudi prvi in šesti člen.",
           r"\(q = \dfrac{1}{3}\), \(a_1 = 6\), \(a_6 = \dfrac{2}{81}\)",
           [("!q = a<sub>3</sub>/a<sub>2</sub> = " + U("1", "3"), ""), ("!a<sub>1</sub> = a<sub>2</sub>/q = 6", ""), ("!a<sub>6</sub> = 6 · (" + U("1", "3") + ")<sup>5</sup> = " + U("2", "81"), "")]),
    naloga("A7", ["kotne_funkcije_pm", "odvod_pm"], 4,
           r"Dana je funkcija \(f(x) = 2\sin x - \tan x\). Izračunajte \(f'\left(\dfrac{\pi}{3}\right)\).",
           r"\(-3\)",
           [("f′(x) = 2 cos x − " + U("1", "cos²x"), ""), ("f′(π/3) = 2 · " + U("1", "2") + " − " + U("1", "1/4"), ""), ("!= 1 − 4 = −3", "")]),
    naloga("A8", "ulomki_odstotki", 5,
           r"Polona je za zajtrk pojedla \(100\ \mathrm{g}\) ovsenih kosmičev s sadjem. Razmerje med kosmiči in sadjem je bilo \(5 : 2\). Polovica sadja so bile brusnice, polovica rozine. Koliko gramov rozin je pojedla?",
           r"približno \(14{,}3\ \mathrm{g}\)",
           [(U("2", "7") + " · 100 = " + U("200", "7") + " g", "Sadje."), ("!" + U("1", "2") + " · " + U("200", "7") + " = " + U("100", "7") + " ≐ 14,3 g", "Rozine.")]),
    naloga("A9", "polinomi_racionalna", 5,
           r"Rešite enačbo \(x^3 - x^2 - 2x + 2 = 0\). Zapišite točne rešitve.",
           r"\(x_1 = 1\), \(x_{2,3} = \pm\sqrt{2}\)",
           [("x<sup>2</sup>(x − 1) − 2(x − 1) = (x − 1)(x<sup>2</sup> − 2)", "Razstavljanje z združevanjem."),
            ("!x<sub>1</sub> = 1, x<sub>2</sub> = √2, x<sub>3</sub> = −√2", "")]),
    naloga("A10", "stevila_deljivost", 6,
           r"Dani sta števili \(a = 1113\) in \(b = 4263\).<br>10.1. Zapišite praštevilska razcepa. (2)<br>10.2. Zapišite vse pozitivne delitelje števila \(a\) in vse praštevilske delitelje števila \(b\). (2)<br>10.3. Izračunajte največji skupni delitelj in najmanjši skupni večkratnik. (2)",
           r"10.1. \(a = 3 \cdot 7 \cdot 53\), \(b = 3 \cdot 7^2 \cdot 29\) &nbsp; 10.2. \(1, 3, 7, 21, 53, 159, 371, 1113\); \(3, 7, 29\) &nbsp; 10.3. \(D = 21\), \(v = 225939\)",
           [("!a = 3 · 7 · 53, b = 3 · 7<sup>2</sup> · 29", ""), ("!1, 3, 7, 21, 53, 159, 371, 1113", "Vsi produkti praštevil iz razcepa."),
            ("!3, 7, 29", ""), ("!D(a, b) = 3 · 7 = 21", ""), ("!v(a, b) = 3 · 7<sup>2</sup> · 29 · 53 = 225939", "")]),
    naloga("A11", ["trikotnik_kotne", "geometrija_ravnine"], 6,
           r"Pravokotni trikotnik \(ABC\) ima pravi kot v oglišču \(A\), \(|AB| = 6\ \mathrm{cm}\) in \(|AC| = 15\ \mathrm{cm}\). Daljica \(DE\) je vzporedna stranici \(AB\) in dolga \(4\ \mathrm{cm}\) (\(D\) leži na \(AC\), \(E\) na \(BC\))."
           + poligon([(40, 190), (130, 190), (40, 15)], napisi=[(28, 204, "A"), (132, 204, "B"), (30, 14, "C"), (28, 75, "D"), (106, 75, "E")], sirina=180, visina=210, crtkano=[(40, 73.3, 100, 73.3)])
           + r"Kako imenujemo štirikotnik \(ABED\)? Izračunajte \(|DC|\) in velikost kota \(CBA\).",
           r"trapez; \(|DC| = 10\ \mathrm{cm}\), \(\beta \doteq 68{,}20^\circ\)",
           [("!trapez", "AB ∥ DE."), ("6 : 4 = 15 : |DC|", "Trikotnika ABC in DEC sta podobna."), ("!|DC| = 10 cm", ""),
            ("tan β = 15/6", ""), ("!β ≐ 68,20° = 68° 12′", "")]),
    naloga("B1", ["zaporedja_pm", "kombinatorika_verjetnost"], 10,
           r"Nik ima \(10\) palčk dolžin \(1, 2, \ldots, 10\ \mathrm{cm}\). Sestavlja nize, tako da polaga palčke drugo za drugo v ravno vrsto. Slika prikazuje niz iz treh najkrajših palčk." + _palcke()
           + r"1.1. Izračunajte dolžino niza iz petih najkrajših palčk in dolžino niza iz vseh \(10\) palčk. (4 točke)<br>1.2. Nik je položil vseh \(10\) palčk v naključnem vrstnem redu. Koliko je vseh možnosti? Izračunajte verjetnost, da na začetku niza ležijo tri najkrajše palčke tako kot na sliki. (6 točk)",
           r"1.1. \(15\ \mathrm{cm}\), \(55\ \mathrm{cm}\) &nbsp; 1.2. \(10! = 3628800\); \(P = \dfrac{1}{720}\)",
           ["## 1.1", ("!1 + 2 + 3 + 4 + 5 = 15 cm", ""), ("!1 + 2 + … + 10 = 55 cm", "Vsota aritmetičnega zaporedja: 10 · 11/2."),
            "## 1.2", ("!n = 10! = 3628800", ""), ("m = 7! = 5040", "Prva tri mesta so določena, preostalih 7 palčk razporedimo poljubno."),
            ("!P = 7!/10! = " + U("1", "720"), "")]),
    naloga("B2", "eksponentna_logaritemska", 10,
           r"Dani sta funkciji \(f(x) = \left(\dfrac{1}{3}\right)^x\) in \(g(x) = \log_3 x\).<br>2.1. Izračunajte \(f(-2) - \dfrac{1}{4} \cdot g(9)\). (4 točke)<br>2.2. Zapišite začetno vrednost funkcije \(f\) in ničlo funkcije \(g\). Narišite grafa obeh funkcij. (6 točk)",
           r"2.1. \(\dfrac{17}{2}\) &nbsp; 2.2. \(f(0) = 1\), ničla \(g\): \(x = 1\)",
           ["## 2.1", ("f(−2) = 3<sup>2</sup> = 9, g(9) = 2", ""), ("!9 − " + U("1", "4") + " · 2 = " + U("17", "2"), ""),
            "## 2.2", ("!f(0) = 1", ""), ("!x = 1", "log₃ 1 = 0."),
            ("@slika", mreza((-3.5, 5.5), (-3.5, 5.5), lambda X, Y: krivulja_omejena(X, Y, lambda x: 3 ** (-x), -3.5, 5.5, -3.5, 5.5)
                             + krivulja_omejena(X, Y, lambda x: math.log(x, 3), 0.01, 5.5, -3.5, 5.5, barva=RDECA), sirina=260)),
            (None, "Modro: f(x) = (1/3)ˣ, rdeče: g(x) = log₃ x.")]),
    naloga("B3", "povrsine_prostornine", 10,
           r"V podjetju Njami so piškote pakirali v škatle oblike piramide. Osnovna ploskev je pravokotnik s stranicama \(a = 20\ \mathrm{cm}\) in \(b = 15\ \mathrm{cm}\). Stranski višini sta \(v_1 = 18{,}47\ \mathrm{cm}\) (na stranico \(a\)) in \(v_2 = 19{,}62\ \mathrm{cm}\) (na stranico \(b\))." + _mreza_piramide()
           + r"3.1. Izračunajte površino piramide. (4 točke)<br>3.2. Piškoti zasedejo \(60\ \%\) prostornine škatle. Izračunajte prostornino, ki jo zavzamejo piškoti. (6 točk)",
           r"3.1. \(P \doteq 963{,}7\ \mathrm{cm}^2\) &nbsp; 3.2. \(\doteq 1012{,}8\ \mathrm{cm}^3\)",
           ["## 3.1", ("S = 20 · 15 = 300 cm<sup>2</sup>", ""), ("S<sub>1</sub> = 20 · 18,47/2 = 184,7 cm<sup>2</sup>", ""), ("S<sub>2</sub> = 15 · 19,62/2 = 147,15 cm<sup>2</sup>", ""),
            ("!P = 300 + 2 · 184,7 + 2 · 147,15 = 963,7 cm<sup>2</sup>", ""),
            "## 3.2", ("v = √(19,62<sup>2</sup> − 10<sup>2</sup>) ≐ 16,88 cm", "Stranska višina v₂, višina piramide in polovica stranice a tvorijo pravokotni trikotnik."),
            ("V = " + U("1", "3") + " · 300 · 16,88 ≐ 1688 cm<sup>3</sup>", ""), ("!0,6 · 1688 ≐ 1012,8 cm<sup>3</sup>", "")]),
]
