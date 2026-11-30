# Jesenski rok 2025, poklicna matura, prava pola RIC P252-C101-1-1; rešitve po navodilih P252-C101-1-3.
import math
from lib import U, naloga, tabela, mreza, krivulja, tocka, svg, MODRA, RDECA
from slike import krivulja_omejena, crta

LETO, ROK = 2025, "jesenski"
DATUM = "ponedeljek, 25. avgust 2025"
RIC = {"pola": "https://www.ric.si/mma/P252-C101-1-1.pdf/2026040909045294/?m=1775718292",
       "ocenjevanje": "https://www.ric.si/mma/P252-C101-1-3.pdf/2026040909045241/?m=1775718292"}


def stolpicni(kategorije, vrednosti, os_y, ymax, korak, sirina=420, visina=230):
    L, B, T = 40, 36, 14
    W, H = sirina - L - 10, visina - B - T
    d = [f'<line x1="{L}" y1="{T}" x2="{L}" y2="{T + H}" stroke="currentColor"/>', f'<line x1="{L}" y1="{T + H}" x2="{L + W}" y2="{T + H}" stroke="currentColor"/>']
    for v in range(0, ymax + 1, korak):
        y = T + H - v / ymax * H
        d.append(f'<line x1="{L - 3}" y1="{y:.1f}" x2="{L + W}" y2="{y:.1f}" stroke="currentColor" stroke-opacity="0.12"/>')
        d.append(f'<text x="{L - 6}" y="{y + 3.5:.1f}" font-size="10" text-anchor="end" fill="currentColor">{v}</text>')
    s = W / len(kategorije)
    for i, (k, v) in enumerate(zip(kategorije, vrednosti)):
        x = L + i * s + s * 0.2
        h = v / ymax * H
        d.append(f'<rect x="{x:.1f}" y="{T + H - h:.1f}" width="{s * 0.6:.1f}" height="{h:.1f}" fill="{MODRA}" fill-opacity="0.75"/>')
        d.append(f'<text x="{x + s * 0.3:.1f}" y="{T + H + 14}" font-size="10" text-anchor="middle" fill="currentColor">{k}</text>')
    d.append(f'<text x="{L + 4}" y="{T - 3}" font-size="10" fill="currentColor">{os_y}</text>')
    return svg(sirina, visina, "".join(d), "Stolpčni diagram")


def _lik(X, Y):
    p = f'M{X(-7):.1f},{Y(0):.1f} L{X(0):.1f},{Y(0):.1f} A{X(2) - X(0):.1f},{Y(0) - Y(2):.1f} 0 0 0 {X(0):.1f},{Y(4):.1f} L{X(-7):.1f},{Y(4):.1f} Z'
    return f'<path d="{p}" fill="{MODRA}" fill-opacity="0.2" stroke="currentColor"/>'


_g = [("3<sup>x</sup> − 2", lambda x: 3 ** x - 2, -4, 1.9), ("", lambda x: 2 * x - 1, -1.5, 2.5),
      ("", lambda x: x ** 4 - 4 * x * x, -2.2, 2.2), ("", lambda x: math.log(x, 3), 0.02, 4)]
_f9 = lambda x: 1 / (x * x)
_fb1 = lambda x: x ** 3 - 2 * x * x - 3 * x

NALOGE = [
    naloga("A1", "izrazi_potence", 4,
           r"Dan je izraz \(A = 4x + y - 3(x + y)\). Izraz poenostavite. Brez uporabe računala izračunajte vrednost izraza za \(x = 2^{-1}\) in \(y = 0{,}1\).",
           r"\(A = x - 2y\), \(A = \dfrac{3}{10}\)",
           [("4x + y − 3x − 3y", "Odpravimo oklepaj."), ("!A = x − 2y", ""),
            ("A = " + U("1", "2") + " − 2 · " + U("1", "10") + " = " + U("5", "10") + " − " + U("2", "10"), "2⁻¹ = 1/2, 0,1 = 1/10."),
            ("!A = " + U("3", "10"), "")]),
    naloga("A2", "obsegi_ploscine", 4,
           r"Izračunajte ploščino osenčenega lika na sliki, ki ga sestavljata pravokotnik in polkrog. Rezultat zaokrožite na 3 mesta natančno."
           + mreza((-8.5, 3.5), (-2.5, 5.5), _lik, sirina=330),
           r"\(S = 28 + 2\pi \doteq 34{,}3\)",
           [("S<sub>1</sub> = 7 · 4 = 28", "Pravokotnik meri 7 × 4 enote."),
            ("S<sub>2</sub> = " + U("1", "2") + "π · 2<sup>2</sup> = 2π", "Polkrog ima premer 4, polmer 2."),
            ("!S = 28 + 2π ≐ 34,3", "Tri mesta natančno (tri veljavne števke).")]),
    naloga("A3", "linearna_funkcija", 4,
           r"Andrej je marca in aprila opravljal študentsko delo v dveh podjetjih, in sicer v podjetju Luna in podjetju Sonce. V marcu je opravil \(12\) ur v podjetju Luna in \(8\) ur v podjetju Sonce in skupaj zaslužil \(159{,}20\) EUR. V aprilu je opravil \(6\) ur v podjetju Luna in \(14\) ur v podjetju Sonce in skupaj zaslužil \(170{,}60\) EUR. Koliko je Andrej zaslužil za eno uro dela v podjetju Sonce?",
           r"Za eno uro dela v podjetju Sonce je zaslužil \(9{,}10\) EUR.",
           [("12x + 8y = 159,20;  6x + 14y = 170,60", "x je urna postavka v podjetju Luna, y v podjetju Sonce."),
            ("12x + 28y = 341,20", "Drugo enačbo pomnožimo z 2."),
            ("20y = 182  ⇒  y = 9,10", "Odštejemo prvo enačbo."),
            ("!y = 9,10 EUR", "Andrej je za eno uro dela v podjetju Sonce zaslužil 9,10 EUR (v podjetju Luna 7,20 EUR).")]),
    naloga("A4", "eksponentna_logaritemska", 4,
           r"Grafom funkcij izberite ustrezen predpis in ustrezno poimenovanje. Predpisi: \(f_1(x) = 3^x - 2\), \(f_2(x) = \dfrac{x^2 - 1}{x^2 - 4}\), \(f_3(x) = x^2 - 3x - 4\), \(f_4(x) = \log_3 x\), \(f_5(x) = 2x - 1\), \(f_6(x) = x^3 + x^2 - 6x\), \(f_7(x) = x^4 - 4x^2\). Poimenovanja: linearna funkcija, kvadratna funkcija, polinom tretje stopnje, polinom četrte stopnje, racionalna funkcija, eksponentna funkcija, logaritemska funkcija."
           + "".join(f"<p>Graf {i + 1}:</p>" + mreza((-4.5, 4.5), (-4.5, 6.5) if i == 0 else (-4.5, 4.5),
                                                    (lambda f, a, b: lambda X, Y: krivulja_omejena(X, Y, f, a, b, -4.5, 6.5))(f, a, b), sirina=220)
                     for i, (_, f, a, b) in enumerate(_g)),
           r"graf 1: \(f_1\), eksponentna; graf 2: \(f_5\), linearna; graf 3: \(f_7\), polinom četrte stopnje; graf 4: \(f_4\), logaritemska",
           [("!graf 1: f<sub>1</sub>(x) = 3<sup>x</sup> − 2, eksponentna funkcija", "Vodoravna asimptota y = −2, graf hitro narašča."),
            ("!graf 2: f<sub>5</sub>(x) = 2x − 1, linearna funkcija", "Premica z začetno vrednostjo −1 in naklonom 2."),
            ("!graf 3: f<sub>7</sub>(x) = x<sup>4</sup> − 4x<sup>2</sup>, polinom četrte stopnje", "Ničle −2, 0 (dvojna) in 2."),
            ("!graf 4: f<sub>4</sub>(x) = log<sub>3</sub> x, logaritemska funkcija", "Definirana le za x > 0, ničla v x = 1.")]),
    naloga("A5", "ulomki_odstotki", 4,
           r"Mark načrtuje nakup nove vrtne garniture Terasa, sestavljene iz mize in šestih stolov. Maja je bila cena te vrtne garniture \(720\) EUR. Junija so v isti trgovini prodajali vse vrtne garniture s \(25\ \%\) popustom. Julija so vrtno garnituro Terasa še dodatno znižali za \(27\) EUR. Izračunajte, za koliko odstotkov je bila cena vrtne garniture po julijskem dodatnem znižanju nižja od cene maja.",
           r"za \(28{,}75\ \%\)",
           [("720 · 0,75 = 540 EUR", "Cena po junijskem popustu."), ("540 − 27 = 513 EUR", "Cena julija."),
            ("720 − 513 = 207 EUR", "Skupno znižanje."), ("!207/720 = 0,2875 = 28,75 %", "Znižanje primerjamo z osnovno (majsko) ceno.")]),
    naloga("A6", "statistika_pm", 4,
           r"V preglednici je za pet slovenskih občin prikazano, kolikšno je bilo število študentov na \(1000\) prebivalcev v študijskem letu 2021/22 (vir: SURS)."
           + tabela(["Občina", "Število študentov na 1000 prebivalcev"], [["Vodice", "49"], ["Ljubljana", "36"], ["Kranjska Gora", "20"], ["Piran", "26"], ["Novo mesto", "41"]])
           + r"Podatke v preglednici predstavite s stolpčnim diagramom. Izračunajte povprečno število študentov na \(1000\) prebivalcev v navedenih petih občinah skupaj.",
           r"stolpčni diagram, \(\bar{x} = 34{,}4\)",
           [("@slika", stolpicni(["Vodice", "Ljubljana", "Kr. Gora", "Piran", "Novo mesto"], [49, 36, 20, 26, 41], "študentov na 1000 prebivalcev", 60, 10)),
            (None, "Diagram mora imeti označene osi in ustrezno merilo."),
            ("!x̄ = (49 + 36 + 20 + 26 + 41)/5 = 172/5 = 34,4", "")]),
    naloga("A7", "kombinatorika_verjetnost", 4,
           r"Prodajalka ima \(6\) različnih šamponov in \(3\) različne balzame za nego las. Izračunajte, na koliko načinov jih lahko zloži v vrsto na polici, če: nima omejitev; morajo šamponi stati skupaj.",
           r"\(9! = 362\,880\); \(6! \cdot 4! = 17\,280\)",
           [("!9! = 362 880", "Permutacije devetih različnih predmetov."),
            ("4! = 24", "Šampone obravnavamo kot en blok: blok in 3 balzami so 4 enote."),
            ("6! = 720", "Šampone znotraj bloka razporedimo na 6! načinov."),
            ("!6! · 4! = 17 280", "Pravilo produkta.")]),
    naloga("A8", "zaporedja_pm", 5,
           r"Izračunajte število \(x\), tako da bodo \(x + 3\), \(14\) in \(28\) prvi trije zaporedni členi neskončnega geometrijskega zaporedja. Zapišite količnik ter prvi in splošni člen zaporedja.",
           r"\(x = 4\), \(q = 2\), \(a_1 = 7\), \(a_n = 7 \cdot 2^{n-1}\)",
           [("14/(x + 3) = 28/14 = 2", "Količnik sosednjih členov je stalen."), ("!x = 4", "x + 3 = 7."), ("!q = 2, a<sub>1</sub> = 7", ""),
            ("!a<sub>n</sub> = 7 · 2<sup>n − 1</sup>", "")]),
    naloga("A9", "polinomi_racionalna", 5,
           r"Dana je funkcija \(f(x) = \dfrac{1}{x^2}\). Narišite graf funkcije \(f\) in izračunajte abscisi presečišč grafa funkcije \(f\) s premico \(y = 9\).",
           r"\(x_1 = \dfrac{1}{3}\), \(x_2 = -\dfrac{1}{3}\)",
           [("@slika", mreza((-4, 4), (-1, 10), lambda X, Y: krivulja_omejena(X, Y, _f9, -4, -0.05, -1, 10) + krivulja_omejena(X, Y, _f9, 0.05, 4, -1, 10)
                                + krivulja(X, Y, lambda x: 9, -4, 4, RDECA), sirina=240)),
            (None, "Graf ima pol druge stopnje v x = 0 (obe veji gresta navzgor) in vodoravno asimptoto y = 0."),
            ("1/x<sup>2</sup> = 9  ⇒  x<sup>2</sup> = 1/9", ""),
            ("!x<sub>1</sub> = " + U("1", "3") + ", x<sub>2</sub> = −" + U("1", "3"), "")]),
    naloga("A10", "kotne_funkcije_pm", 6,
           r"Natančno izračunajte \(\sin\left(\alpha - \dfrac{\pi}{6}\right)\), če je \(\sin\alpha = \dfrac{3}{5}\) in je \(\alpha\) topi kot.",
           r"\(\sin\left(\alpha - \dfrac{\pi}{6}\right) = \dfrac{3\sqrt{3} + 4}{10}\)",
           [("cos α = −√(1 − 9/25) = −4/5", "Pri topem kotu je kosinus negativen."),
            ("sin(α − π/6) = sin α cos(π/6) − cos α sin(π/6)", "Adicijski izrek."),
            ("= 3/5 · √3/2 + 4/5 · 1/2", "cos(π/6) = √3/2, sin(π/6) = 1/2."),
            ("!= (3√3 + 4)/10", "")]),
    naloga("A11", "eksponentna_logaritemska", 6,
           r"Rešite enačbo \(\log_5 x + \log_5(x - 1) = \log_5(10 + 2x)\).",
           r"\(x = 5\)",
           [("log<sub>5</sub>(x(x − 1)) = log<sub>5</sub>(10 + 2x)", "Vsota logaritmov je logaritem produkta."),
            ("x<sup>2</sup> − x = 10 + 2x  ⇒  x<sup>2</sup> − 3x − 10 = 0", "Logaritmanda sta enaka."),
            ("(x − 5)(x + 2) = 0", ""), ("!x = 5", "x = −2 ni rešitev, ker logaritem negativnega števila ni definiran.")]),
    naloga("B1", ["polinomi_racionalna", "odvod_pm"], 10,
           r"Dana je funkcija \(f(x) = x^3 - 2x^2 - 3x\).<br>1.1. Izračunajte ničle funkcije \(f\) in narišite njen graf. (5 točk)<br>1.2. Izračunajte odvod funkcije \(f\) in kot, pod katerim graf funkcije \(f\) seka abscisno os v točki s pozitivno absciso. (5 točk)",
           r"1.1. \(x_1 = 0\), \(x_2 = 3\), \(x_3 = -1\) &nbsp; 1.2. \(f'(x) = 3x^2 - 4x - 3\), \(\alpha \doteq 85{,}24^\circ\)",
           ["## 1.1", ("x(x<sup>2</sup> − 2x − 3) = x(x − 3)(x + 1)", "Izpostavimo x in razcepimo kvadratni trinom."),
            ("!x<sub>1</sub> = 0, x<sub>2</sub> = 3, x<sub>3</sub> = −1", ""),
            ("@slika", mreza((-2, 4), (-7, 4), lambda X, Y: krivulja_omejena(X, Y, _fb1, -1.6, 3.6, -7, 4), sirina=220)),
            "## 1.2", ("!f′(x) = 3x<sup>2</sup> − 4x − 3", ""), ("k = f′(3) = 27 − 12 − 3 = 12", "Naklon tangente v ničli x = 3."),
            ("tan α = 12", "Kot med grafom in osjo x je naklonski kot tangente."), ("!α ≐ 85,24°", "")]),
    naloga("B2", ["povrsine_prostornine", "zaporedja_pm"], 10,
           r"Streha na hiši ima obliko pravilne štiristrane piramide. Dolžina osnovnega roba piramide je \(11\ \mathrm{m}\), višina piramide pa je \(5\ \mathrm{m}\).<br>2.1. Narišite skico strehe in izračunajte površino strehe. (5 točk)<br>"
           r"2.2. Krovec bo streho prekril s strešniki v \(20\) vzporednih vrstah. Krovec je za prvo vrsto pripravil \(160\) strešnikov, za vsako naslednjo vrsto pa \(8\) strešnikov manj kot za predhodno vrsto. Izračunajte, koliko strešnikov je krovec pripravil za prekritje druge vrste, koliko za prekritje zadnje vrste in koliko za celotno streho. (5 točk)",
           r"2.1. \(P \doteq 163{,}53\ \mathrm{m}^2\) &nbsp; 2.2. \(152\), \(8\), \(1680\) strešnikov",
           ["## 2.1", (None, "Streha je plašč piramide (štirje enakokraki trikotniki); osnovne ploskve ne štejemo."),
            ("v<sub>a</sub> = √(v<sup>2</sup> + (a/2)<sup>2</sup>) = √(25 + 30,25) ≐ 7,433 m", "Pitagorov izrek v trikotniku iz višine piramide, polovice roba in stranske višine."),
            ("!P = 4 · a · v<sub>a</sub>/2 ≐ 163,53 m<sup>2</sup>", ""),
            "## 2.2", ("a<sub>1</sub> = 160, d = −8", "Aritmetično zaporedje."), ("!a<sub>2</sub> = 152", ""),
            ("!a<sub>20</sub> = 160 + 19 · (−8) = 8", ""), ("!s<sub>20</sub> = 20/2 · (2 · 160 + 19 · (−8)) = 1680", "")]),
    naloga("B3", ["zaporedja_pm", "eksponentna_logaritemska"], 10,
           r"Miha je na banki odprl račun in nanj položil \(6000\) EUR.<br>3.1. Banka uporablja za depozite letno obrestno mero \(2{,}3\ \%\), letni pripis obresti in obrestno obrestovanje. Izračunajte, koliko bo imel Miha na banki po petih letih. Po koliko letih se bo pri istih pogojih glavnica povečala na \(6279\) EUR? (6 točk)<br>"
           r"3.2. Izračunajte, najmanj koliko bi morala biti letna obrestna mera v banki, da bi Miha po štirih letih samo z obrestmi od pologa \(6000\) EUR lahko kupil tablico za \(700\) EUR. (4 točke)",
           r"3.1. \(G_5 \doteq 6722{,}48\) EUR, po dveh letih &nbsp; 3.2. \(p \doteq 2{,}8\ \%\)",
           ["## 3.1", ("r = 1 + 2,3/100 = 1,023", "Obrestovalni faktor."), ("!G<sub>5</sub> = 6000 · 1,023<sup>5</sup> ≐ 6722,48 EUR", ""),
            ("1,023<sup>n</sup> = 6279/6000", ""), ("n = log(6279/6000)/log 1,023 ≐ 2", "Logaritmiramo."),
            ("!po dveh letih", ""),
            "## 3.2", ("G<sub>4</sub> = 6000 + 700 = 6700 EUR", "Obresti morajo znašati vsaj 700 EUR."),
            ("(1 + p/100)<sup>4</sup> = 6700/6000", ""), ("1 + p/100 = ⁴√1,1167 ≐ 1,0280", ""), ("!p ≐ 2,8 %", "")]),
]
