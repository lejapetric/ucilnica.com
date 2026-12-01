# Spomladanski rok 2022, poklicna matura, prava pola RIC P221-C101-1-1; rešitve po navodilih P221-C101-1-3.
import math
from pm_slike import krozni
from lib import U, naloga, tabela, mreza, krivulja, tocka, svg, MODRA, RDECA
from slike import krivulja_omejena, crta, trig_graf

LETO, ROK = 2022, "spomladanski"
DATUM = "sobota, 4. junij 2022"
RIC = {"pola": "https://www.ric.si/mma/P221-C101-1-1.pdf/2022101107541580/?m=1665467655",
       "ocenjevanje": "https://www.ric.si/mma/P221-C101-1-3.pdf/2022101107541441/?m=1665467654"}

_sin = lambda x: -3 * math.sin(x)
_graf6 = trig_graf([(_sin, MODRA)], (-2, 2), (-4, 4), sirina=360, visina=220, opis="Graf funkcije f(x) = −3 sin x na [−π, π]",
                   risbe=lambda X, Y: tocka(X, Y, -4 / 3, 3 * math.sqrt(3) / 2, "A") + tocka(X, Y, 1, -3, "B"))


def _krog(X, Y, polovica=False):
    r = X(3) - X(0)
    s = f'<circle cx="{X(3)}" cy="{Y(3)}" r="{r}" fill="none" stroke="currentColor" stroke-width="1.5"/>'
    if polovica:
        s += f'<path d="M{X(3)},{Y(6)} A{r},{r} 0 0 1 {X(3)},{Y(0)} Z" fill="{MODRA}" fill-opacity="0.35" stroke="{MODRA}" stroke-width="2"/>'
    return s


def _list(prizma=False):
    d = []
    t = lambda x, y, s: f'<text x="{x}" y="{y}" font-size="11" text-anchor="middle" fill="currentColor">{s}</text>'
    if not prizma:
        d += [f'<rect x="20" y="20" width="240" height="60" fill="{MODRA}" fill-opacity="0.15" stroke="currentColor"/>', t(140, 95, "8 cm"), t(272, 54, "2 cm")]
        return svg(300, 105, "".join(d), "Pravokoten list papirja 2 cm × 8 cm.")
    d += [f'<rect x="20" y="60" width="240" height="60" fill="{MODRA}" fill-opacity="0.15" stroke="currentColor"/>',
          '<line x1="80" y1="60" x2="80" y2="120" stroke="currentColor" stroke-dasharray="4 3"/><line x1="170" y1="60" x2="170" y2="120" stroke="currentColor" stroke-dasharray="4 3"/>',
          f'<polygon points="20,60 80,60 50,-25" transform="translate(0,0)" fill="{MODRA}" fill-opacity="0.15" stroke="currentColor"/>',
          f'<polygon points="20,120 80,120 50,205" fill="{MODRA}" fill-opacity="0.15" stroke="currentColor"/>',
          t(140, 135, "8 cm"), t(50, 55, "2 cm"), t(272, 94, "2 cm")]
    return f'<div style="margin-top:10px">{svg(300, 210, "<g transform=\"translate(0,0)\">" + "".join(d).replace("50,-25", "50,5") + "</g>", "Mreža tristrane prizme: pravokotnik 2 cm × 8 cm in dva enakokraka trikotnika z osnovnico 2 cm.")}</div>'


NALOGE = [
    naloga("A1", "izrazi_potence", 4,
           r"Poenostavite izraz \(-11a + 2 \cdot 5^3 - (-1)^{101} \cdot (4 + 3 \cdot 2a)\).",
           r"\(-5a + 254\)",
           [("2 · 5<sup>3</sup> = 250", ""), ("−(−1)<sup>101</sup> = 1", "Liha potenca −1 je −1."),
            ("−11a + 250 + 4 + 6a", ""), ("!= −5a + 254", "")]),
    naloga("A2", ["stevila_deljivost", "trikotnik_kotne", "eksponentna_logaritemska"], 4,
           r"Izpolnite preglednico.<br>a) Zapišite praštevilski delitelj števila \(8\).<br>b) Zapišite obratno število števila \(12\).<br>c) V pravokotnem trikotniku meri en ostri kot \(37^\circ\). Zapišite velikost drugega ostrega kota.<br>d) Z računalom izračunajte približno rešitev enačbe \(\log_3 \dfrac{1}{54} = x\).",
           r"a) \(2\) &nbsp; b) \(\dfrac{1}{12}\) &nbsp; c) \(53^\circ\) &nbsp; d) \(x \doteq -3{,}631\)",
           [("!a) 2", "8 = 2³."), ("!b) " + U("1", "12"), ""), ("!c) 90° − 37° = 53°", ""),
            ("!d) x = log(1/54)/log 3 ≐ −3,631", "Prehod na desetiški logaritem.")]),
    naloga("A3", "kvadratna_funkcija", 4,
           r"Zapišite predpis kvadratne funkcije \(f\), ki ima prosti člen \(12\) ter ničli \(2\) in \(-3\).",
           r"\(f(x) = -2(x - 2)(x + 3)\)",
           [("f(x) = a(x − 2)(x + 3)", "Ničelna oblika."), ("f(0) = −6a = 12  ⇒  a = −2", ""), ("!f(x) = −2(x − 2)(x + 3)", "= −2x² − 2x + 12.")]),
    naloga("A4", "ulomki_odstotki", 4,
           r"V garažni hiši je \(720\) parkirnih mest. Od tega je \(334\) mest namenjenih stanovalcem starega mestnega jedra, preostala pa naključnim obiskovalcem. Koliko mest je namenjenih naključnim obiskovalcem in koliko odstotkov vseh mest je to?",
           r"\(386\) mest, \(53{,}6\ \%\)",
           [("!720 − 334 = 386", ""), ("!386/720 ≐ 0,536 = 53,6 %", "")]),
    naloga("A5", "polinomi_racionalna", 4,
           r"Zapišite količnik in ostanek pri deljenju polinoma \(p(x) = -3x^4 + 2x^3 - 4x + 1\) s polinomom \(q(x) = x + 2\).",
           r"\(k(x) = -3x^3 + 8x^2 - 16x + 28\), \(o = -55\)",
           [("@slika", tabela(["", "−3", "2", "0", "−4", "1"], [["−2", "", "6", "−16", "32", "−56"], ["", "−3", "8", "−16", "28", "−55"]])),
            (None, "Hornerjev algoritem z x = −2; manjkajočo potenco x² zapišemo z 0."),
            ("!k(x) = −3x<sup>3</sup> + 8x<sup>2</sup> − 16x + 28", ""), ("!o = −55", "")]),
    naloga("A6", "kotne_funkcije_pm", 4,
           r"Na sliki je graf funkcije \(f(x) = -3\sin x\) na intervalu \([-\pi, \pi]\) ter točki \(A\left(-\dfrac{2\pi}{3}, y_0\right)\) in \(B(x_0, -3)\) na grafu." + _graf6
           + r"Zapišite ordinato točke \(A\), absciso točke \(B\), interval, na katerem je \(f\) pozitivna, in največji interval, na katerem \(f\) pada.",
           r"\(y_0 = \dfrac{3\sqrt{3}}{2}\), \(x_0 = \dfrac{\pi}{2}\), \(x \in (-\pi, 0)\), \(x \in \left[-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right]\)",
           [("!y<sub>0</sub> = −3 sin(−" + U("2π", "3") + ") = " + U("3√3", "2"), ""), ("!x<sub>0</sub> = " + U("π", "2"), "−3 sin x = −3 ⇒ sin x = 1."),
            ("!x ∈ (−π, 0)", "Tam je sin x negativen."), ("!x ∈ [−" + U("π", "2") + ", " + U("π", "2") + "]", "Od maksimuma do minimuma.")]),
    naloga("A7", "eksponentna_logaritemska", 4,
           r"Rešite enačbo \(2^{x + 4} - 2^{x + 1} = 7^{x + 2}\).",
           r"\(x = -1\)",
           [("2<sup>x+1</sup>(2<sup>3</sup> − 1) = 7<sup>x+2</sup>", "Izpostavimo 2ˣ⁺¹."), ("2<sup>x+1</sup> · 7 = 7<sup>x+2</sup>  ⇒  2<sup>x+1</sup> = 7<sup>x+1</sup>", ""),
            ("(2/7)<sup>x+1</sup> = 1  ⇒  x + 1 = 0", ""), ("!x = −1", "")]),
    naloga("A8", "obsegi_ploscine", 5,
           r"V koordinatnem sistemu je narisan krog s polmerom \(3\ \mathrm{cm}\) (glejte sliko). Osenčite lik, ki je presek kroga in množice točk \(T(x, y)\) z \(x \ge 3\). Izračunajte obseg nastalega lika."
           + mreza((-2.5, 6.5), (-2.5, 6.5), lambda X, Y: _krog(X, Y), sirina=240),
           r"\(o = (6 + 3\pi)\ \mathrm{cm}\)",
           [("@slika", mreza((-2.5, 6.5), (-2.5, 6.5), lambda X, Y: _krog(X, Y, True), sirina=240)),
            (None, "Središče kroga je S(3, 3); premica x = 3 ga razdeli na dva polkroga."),
            ("l = " + U("2π · 3", "2") + " = 3π cm", "Polovica obsega kroga."), ("d = 6 cm", "Premer."), ("!o = (6 + 3π) cm ≐ 15,4 cm", "")]),
    naloga("A9", "odvod_pm", 5,
           r"Izračunajte stacionarno točko funkcije \(f(x) = 2\ln x - 9x\).",
           r"\(x = \dfrac{2}{9}\), \(T\left(\dfrac{2}{9}, 2\ln\dfrac{2}{9} - 2\right)\)",
           [("f′(x) = " + U("2", "x") + " − 9", ""), (U("2", "x") + " − 9 = 0", ""), ("!x = " + U("2", "9"), ""),
            ("!T(" + U("2", "9") + ", 2 ln " + U("2", "9") + " − 2) ≐ T(0,22; −5,01)", "Ordinata: f(2/9) = 2 ln(2/9) − 2.")]),
    naloga("A10", "linearna_funkcija", 6,
           r"V koordinatnem sistemu sta narisani premici \(x + 2y - 2 = 0\) in \(5x - 4y + 18 = 0\). Točka \(P\) je njuno presečišče, točka \(M\) pa presečišče druge premice z abscisno osjo. Izračunajte koordinati točke \(P\) in absciso točke \(M\)."
           + mreza((-5.5, 3.5), (-1.5, 4.5), lambda X, Y: krivulja(X, Y, lambda x: 1 - x / 2, -5.5, 3.5) + krivulja_omejena(X, Y, lambda x: (5 * x + 18) / 4, -5.5, 3.5, -1.5, 4.5, barva=RDECA)
                   + tocka(X, Y, -2, 2, "P") + tocka(X, Y, -3.6, 0, "M"), sirina=280),
           r"\(P(-2, 2)\), \(x_M = -\dfrac{18}{5}\)",
           [("x = 2 − 2y  ⇒  5(2 − 2y) − 4y + 18 = 0", ""), ("28 − 14y = 0  ⇒  y = 2, x = −2", ""), ("!P(−2, 2)", ""),
            ("5x + 18 = 0", "Točka M na drugi premici ima y = 0."), ("!x<sub>M</sub> = −" + U("18", "5"), "")]),
    naloga("A11", "zaporedja_pm", 6,
           r"Zaporedje \(a_n\) je aritmetično, \(b_n\) pa geometrijsko, pri čemer je \(a_1 = b_1 = 4\) in \(a_2 = b_2 = 6\). Skicirajte prvih pet členov obeh zaporedij. Za koliko se razlikujeta peta člena?",
           r"\(b_5 - a_5 = 20{,}25 - 12 = 8{,}25\)",
           [("d = 2, q = " + U("3", "2"), ""), ("a<sub>n</sub>: 4, 6, 8, 10, 12", ""), ("b<sub>n</sub>: 4, 6, 9, 13,5, 20,25", ""),
            ("@slika", mreza((-0.5, 6), (-1, 22), lambda X, Y: "".join(tocka(X, Y, n, 2 + 2 * n) for n in range(1, 6))
                             + "".join(f'<circle cx="{X(n):.1f}" cy="{Y(4 * 1.5 ** (n - 1)):.1f}" r="4" fill="{RDECA}"/>' for n in range(1, 6)), sirina=260, visina=300)),
            (None, "Temne točke: aritmetično, rdeče: geometrijsko zaporedje."),
            ("!b<sub>5</sub> − a<sub>5</sub> = 20,25 − 12 = 8,25", "")]),
    naloga("B1", "polinomi_racionalna", 10,
           r"Dana je funkcija \(f(x) = \dfrac{2}{(x - 1)^2}\).<br>1.1. Zapišite pol in presečišče grafa z ordinatno osjo. Narišite graf. (4 točke)<br>1.2. Narišite še premico \(y = \dfrac{1}{2}\) in izračunajte abscisi njenih presečišč z grafom funkcije \(f\). (6 točk)",
           r"1.1. pol \(x = 1\), \(P(0, 2)\) &nbsp; 1.2. \(x_1 = -1\), \(x_2 = 3\)",
           ["## 1.1", ("!pol x = 1 (sode stopnje)", ""), ("!P(0, 2)", "f(0) = 2/1."),
            ("@slika", mreza((-3.5, 5.5), (-2.5, 4.5), lambda X, Y: krivulja_omejena(X, Y, lambda x: 2 / (x - 1) ** 2, -3.5, 0.99, -2.5, 4.5)
                             + krivulja_omejena(X, Y, lambda x: 2 / (x - 1) ** 2, 1.01, 5.5, -2.5, 4.5) + crta(X, Y, 1, -2.5, 1, 4.5, crtkano=True)
                             + crta(X, Y, -3.5, 0.5, 5.5, 0.5, barva=RDECA), sirina=260)),
            "## 1.2", (U("2", "(x − 1)²") + " = " + U("1", "2") + "  ⇒  (x − 1)<sup>2</sup> = 4", ""), ("x<sup>2</sup> − 2x − 3 = 0", ""),
            ("!x<sub>1</sub> = −1, x<sub>2</sub> = 3", "")]),
    naloga("B2", ["statistika_pm", "kombinatorika_verjetnost"], 10,
           r"Preglednica prikazuje število prenočitev turistov v letu 2019 glede na vrsto turistične občine (vir: SURS)."
           + tabela(["", "Domači turisti", "Tuji turisti"], [["Zdraviliške občine", "1736577", "1708442"], ["Gorske občine", "892733", "3743298"],
                                                            ["Obmorske občine", "1152267", "1863800"], ["Mestne občine", "259260", "3012303"], ["Druge občine", "363728", "1042923"]])
           + r"2.1. Narišite dva krožna diagrama deležev prenočitev domačih in tujih turistov: enega za gorske, drugega za obmorske občine. V katerih občinah je bil delež tujih turistov večji? (7 točk)<br>2.2. Kolikšna je verjetnost, da je turist, ki je prenočil v zdraviliški občini, tujec? (3 točke)",
           r"2.1. gorske: \(19\ \%\) domačih, \(81\ \%\) tujih; obmorske: \(38\ \%\) domačih, \(62\ \%\) tujih; večji v gorskih &nbsp; 2.2. \(P \doteq 0{,}496\)",
           ["## 2.1", ("892733 / 4636031 ≐ 0,19 = 19 %", "Gorske: delež domačih; kot ≐ 68°."),
            ("@slika", krozni([("Gorske – domači", 892733), ("Gorske – tuji", 3743298)], r=60)),
            ("1152267 / 3016067 ≐ 0,38 = 38 %", "Obmorske: delež domačih; kot ≐ 137°."),
            ("@slika", krozni([("Obmorske – domači", 1152267), ("Obmorske – tuji", 1863800)], r=60)),
            ("!Večji delež tujih turistov je bil v gorskih občinah.", "81 % > 62 %."),
            "## 2.2", ("n = 1736577 + 1708442 = 3445019", ""), ("!P = 1708442/3445019 ≐ 0,496", "")]),
    naloga("B3", "povrsine_prostornine", 10,
           r"Tadej ima list papirja v obliki pravokotnika s stranicama \(2\ \mathrm{cm}\) in \(8\ \mathrm{cm}\)." + _list()
           + r"3.1. List je zvil v plašč valja, tako da je staknil krajši stranici. Izračunajte polmer in prostornino modela valja. (4 točke)<br>3.2. Listu je dodal dva enakokraka trikotnika z osnovnico \(2\ \mathrm{cm}\), tako da je nastala mreža tristrane prizme." + _list(True)
           + r"Izračunajte dolžino kraka trikotnika in površino prizme. (6 točk)",
           r"3.1. \(r \doteq 1{,}27\ \mathrm{cm}\), \(V \doteq 10{,}19\ \mathrm{cm}^3\) &nbsp; 3.2. krak \(3\ \mathrm{cm}\), \(P = 16 + 4\sqrt{2} \doteq 21{,}66\ \mathrm{cm}^2\)",
           ["## 3.1", ("!2πr = 8  ⇒  r = " + U("8", "2π") + " ≐ 1,27 cm", "Daljša stranica postane obseg osnovne ploskve, višina je 2 cm."),
            ("!V = πr<sup>2</sup> · 2 ≐ 10,19 cm<sup>3</sup>", ""),
            "## 3.2", ("!2 + 2b = 8  ⇒  b = 3 cm", "Stranica 8 cm je obseg trikotnika (osnovnica 2 cm in dva kraka)."),
            ("v = √(3<sup>2</sup> − 1<sup>2</sup>) = 2√2 cm", "Višina na osnovnico."), ("S = 2 · 2√2 / 2 = 2√2 cm<sup>2</sup>", ""),
            ("S<sub>pl</sub> = 8 · 2 = 16 cm<sup>2</sup>", ""), ("!P = 2 · 2√2 + 16 = 16 + 4√2 ≐ 21,66 cm<sup>2</sup>", "")]),
]
