# Zimski rok 2025 (februar 2026), poklicna matura, prava pola RIC P253-C101-1-1; rešitve po navodilih P253-C101-1-3.
from lib import U, naloga, tabela, mreza, krivulja, tocka, svg, MODRA, RDECA
from slike import crta

LETO, ROK = 2025, "zimski"
DATUM = "četrtek, 5. februar 2026"
RIC = {"pola": "https://www.ric.si/mma/P253-C101-1-1.pdf/2026041007492744/?m=1775800167",
       "ocenjevanje": "https://www.ric.si/mma/P253-C101-1-3.pdf/2026041007492723/?m=1775800167"}


def _kot_svg():
    t = lambda x, y, s, it=True: f'<text x="{x}" y="{y}" font-size="13" fill="currentColor"{" font-style=\"italic\"" if it else ""}>{s}</text>'
    L = lambda x1, y1, x2, y2: f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="currentColor" stroke-width="1.5"/>'
    return svg(340, 190, L(10, 60, 330, 60) + L(10, 150, 330, 150) + L(20, 184, 240, 0) + L(167, 60, 243, 150)
               + t(315, 52, "p") + t(315, 142, "q") + t(78, 145, "40°", False) + t(150, 48, "ε") + t(178, 80, "δ") + t(222, 143, "β") + t(250, 143, "γ")
               + f'<circle cx="243" cy="150" r="2.5" fill="currentColor"/>', "Vzporednici p in q, prečnica in pravokotnica nanjo")


def _g11(X, Y, z_y4=False):
    s = krivulja(X, Y, lambda x: 1.5 * x + 7, -6, 2) + tocka(X, Y, 0, 7, "A(0, 7)") + tocka(X, Y, -2, 4, "B(−2, 4)", dx=-48)
    if z_y4:
        s += krivulja(X, Y, lambda x: 4, -6, 4, RDECA)
    return s


_f = lambda x: 2 * x * x - 4 * x - 6

NALOGE = [
    naloga("A1", "realna_stevila_koreni", 4,
           r"Racionalizirajte imenovalec \(\dfrac{10}{\sqrt{2}}\) in natančno izračunajte vrednost izraza \(\dfrac{10}{\sqrt{2}} + \left(\sqrt{2} - 3\right)^2 + \left(\sqrt{2} + 3\right)^0\).",
           r"\(\dfrac{10}{\sqrt{2}} = 5\sqrt{2}\), vrednost izraza je \(12 - \sqrt{2}\)",
           [("!10/√2 = 10√2/2 = 5√2", "Ulomek razširimo z √2."),
            ("(√2 − 3)<sup>2</sup> = 2 − 6√2 + 9 = 11 − 6√2", "Kvadrat razlike."),
            ("(√2 + 3)<sup>0</sup> = 1", "Vsako neničelno število na potenco 0 je 1."),
            ("!5√2 + 11 − 6√2 + 1 = 12 − √2", "")]),
    naloga("A2", "geometrija_ravnine", 4,
           r"Premici \(p\) in \(q\) na sliki sta vzporedni. Izračunajte velikosti neznanih kotov \(\beta\), \(\gamma\), \(\delta\) in \(\varepsilon\). (Prečnica oklepa s premico \(q\) kot \(40^\circ\); daljica, ki poteka od prečnice na \(p\) do \(q\), je na prečnico pravokotna.)" + _kot_svg(),
           r"\(\beta = 50^\circ\), \(\gamma = 130^\circ\), \(\delta = 50^\circ\), \(\varepsilon = 140^\circ\)",
           [("!ε = 180° − 40° = 140°", "Prečnica oklepa s p enak kot 40° kot s q (kota z vzporednima krakoma); ε je njegov sokot."),
            ("!δ = 180° − 90° − 40° = 50°", "Ob p se zvrstijo 40°, pravi kot in δ, skupaj iztegnjeni kot."),
            ("!β = 50°", "β in δ sta izmenična kota ob vzporednicah."),
            ("!γ = 180° − 50° = 130°", "Sokot kota β.")]),
    naloga("A3", "polinomi_racionalna", 4,
           r"Na sliki sta graf polinomske funkcije \(p(x) = x^4 + x^3 - x^2 + 1\) in točka \(A(x_0, y_0)\) na padajočem delu grafa levo od \(x = -1\)."
           + mreza((-3.5, 3.5), (-2.5, 5.5), lambda X, Y: krivulja(X, Y, lambda x: x**4 + x**3 - x * x + 1, -1.95, 1.25) + tocka(X, Y, -1.6, 1.6**4 - 1.6**3 - 1.6**2 + 1, "A"), sirina=280)
           + r"Ali so trditve pravilne (DA) ali napačne (NE)?<br>a) Zaloga vrednosti funkcije \(p\) je množica \(\mathbb{R}\).<br>b) Prosti člen funkcije \(p\) je \(1\).<br>c) Za točko \(A(x_0, y_0)\) velja \(p'(x_0) > 0\).<br>d) Na intervalu \((1, 2)\) funkcija \(p\) narašča.",
           r"a) NE, b) DA, c) NE, d) DA",
           [("!a) NE", "Polinom sode stopnje s pozitivnim vodilnim koeficientom ima navzdol omejeno zalogo vrednosti."),
            ("!b) DA", "Prosti člen je člen brez x: 1."),
            ("!c) NE", "V točki A graf pada, zato je odvod negativen."),
            ("!d) DA", "Desno od x = 0 graf (po lokalnem minimumu) narašča.")]),
    naloga("A4", "kombinatorika_verjetnost", 4,
           r"Lenart je zapisal trimestno naravno število. Izračunajte verjetnost, da je zapisano število deljivo s \(5\). Upoštevajte, da se nobeno število ne začne z \(0\).",
           r"\(P = \dfrac{180}{900} = \dfrac{1}{5}\)",
           [("n = 9 · 10 · 10 = 900", "Prva števka 1–9, ostali dve 0–9."),
            ("m = 9 · 10 · 2 = 180", "Število je deljivo s 5, če se konča z 0 ali 5."),
            ("!P = 180/900 = 1/5", "")]),
    naloga("A5", "statistika_pm", 4,
           r"Nika je med pripravami na tekmovanje v smučarskih skokih opravila štiri skoke. Dolžine skokov so prikazane na stolpčnem diagramu v uradni poli: \(94\ \mathrm{m}\), \(100\ \mathrm{m}\), \(94\ \mathrm{m}\) in \(96\ \mathrm{m}\). Koliko metrov bi morala Nika skočiti v petem skoku, da bi bila aritmetična sredina dolžin vseh petih skokov \(98\ \mathrm{m}\)?",
           r"V petem skoku bi morala skočiti \(106\ \mathrm{m}\).",
           [("(94 + 100 + 94 + 96 + x)/5 = 98", "Aritmetična sredina petih skokov."),
            ("384 + x = 490", ""),
            ("!x = 106 m", "V petem skoku bi morala skočiti 106 m.")]),
    naloga("A6", "eksponentna_logaritemska", 4,
           r"Rešite enačbo \(\log 10 + \log(x + 1) = 0\).",
           r"\(x = -\dfrac{9}{10}\)",
           [("1 + log(x + 1) = 0", "log 10 = 1 (desetiški logaritem)."),
            ("log(x + 1) = −1  ⇒  x + 1 = 10<sup>−1</sup>", "Definicija logaritma."),
            ("!x = −" + U("9", "10"), "Preverimo: x + 1 = 0,1 > 0.")]),
    naloga("A7", "stevila_deljivost", 4,
           r"Venera obkroži Sonce v \(225\) dneh, Mars pa v \(687\) dneh. V nekem trenutku je Venera neposredno med Marsom in Soncem. Izračunajte, čez koliko dni bo Venera ponovno neposredno med Marsom in Soncem.",
           r"čez \(51\,525\) dni",
           [("225 = 3<sup>2</sup> · 5<sup>2</sup>, 687 = 3 · 229", "Razcep na prafaktorje."),
            (None, "Planeta morata hkrati opraviti cele obhode, zato iščemo najmanjši skupni večkratnik (tako predvideva naloga)."),
            ("!v(225, 687) = 3<sup>2</sup> · 5<sup>2</sup> · 229 = 51 525 dni", "")]),
    naloga("A8", "ulomki_odstotki", 5,
           r"Goste na poroki so prosili, da izberejo enega izmed treh menijev. Prvi meni so si izbrale \(\dfrac{3}{7}\) gostov, drugi meni si je izbrala \(\dfrac{1}{3}\) gostov, preostalih \(20\) gostov pa si je izbralo tretji meni. Izračunajte, koliko je bilo vseh gostov in koliko odstotkov gostov je izbralo tretji meni.",
           r"\(84\) gostov, \(23{,}8\ \%\)",
           [(U("3", "7") + "x + " + U("1", "3") + "x + 20 = x", ""),
            ("9x + 7x + 420 = 21x  ⇒  5x = 420", "Pomnožimo z 21."),
            ("!x = 84", ""),
            ("!20/84 ≐ 0,238 = 23,8 %", "")]),
    naloga("A9", "linearna_funkcija", 5,
           r"Rešite sistem enačb: \(3x + y + z = 2\), \(6x - y + 3z = -3\), \(9x - 2y - 5z = 4\).",
           r"\(x = \dfrac{1}{3}\), \(y = 2\), \(z = -1\)",
           [("9x + 4z = −1", "Seštejemo 1. in 2. enačbo (izločimo y)."),
            ("15x − 3z = 8", "Prvo enačbo pomnožimo z 2 in prištejemo tretji."),
            ("60x − 12z = 32 in 27x + 12z = −3  ⇒  87x = 29", "Izločimo z."),
            ("!x = " + U("1", "3"), ""),
            ("!z = (−1 − 3)/4 = −1", "Iz 9x + 4z = −1."),
            ("!y = 2 − 3x − z = 2 − 1 + 1 = 2", "")]),
    naloga("A10", "trikotnik_kotne", 6,
           r"V rombu \(ABCD\) sta dani dolžini diagonal \(|AC| = e = 10\ \mathrm{cm}\) in \(|BD| = f = 8\ \mathrm{cm}\). Izračunajte ploščino in dolžino stranice romba ter velikost kota, ki ga diagonala \(e\) oklepa s stranico romba.",
           r"\(S = 40\ \mathrm{cm}^2\), \(a = \sqrt{41}\ \mathrm{cm} \doteq 6{,}40\ \mathrm{cm}\), \(\varphi \doteq 38{,}7^\circ\)",
           [("!S = ef/2 = 40 cm<sup>2</sup>", ""),
            ("!a = √(5<sup>2</sup> + 4<sup>2</sup>) = √41 cm ≐ 6,40 cm", "Diagonali romba se razpolavljata pod pravim kotom; Pitagorov izrek."),
            ("tan φ = (f/2)/(e/2) = 4/5", "Pravokotni trikotnik s katetama e/2 in f/2."),
            ("!φ ≐ 38,7°", "")]),
    naloga("A11", "linearna_funkcija", 6,
           r"V koordinatnem sistemu je narisana premica \(p\) skozi točki \(A(0, 7)\) in \(B(-2, 4)\). Zapišite njeno enačbo. Narišite premico \(y = 4\) in izračunajte ploščino trikotnika, ki ga omejujejo ordinatna os ter premici \(p\) in \(y = 4\)."
           + mreza((-6.5, 4.5), (-2.5, 10.5), _g11, sirina=260),
           r"\(p\colon y = \dfrac{3}{2}x + 7\), \(S = 3\) (kvadratne enote)",
           [("n = 7", "Začetna vrednost: premica seka os y v A(0, 7)."),
            ("k = (4 − 7)/(−2 − 0) = 3/2", "Smerni koeficient."),
            ("!y = " + U("3", "2") + "x + 7", ""),
            ("@slika", mreza((-6.5, 4.5), (-2.5, 10.5), lambda X, Y: _g11(X, Y, True), sirina=260)),
            (None, "Oglišča trikotnika: A(0, 7), B(−2, 4) in (0, 4); kateti merita 3 in 2."),
            ("!S = 2 · 3/2 = 3", "")]),
    naloga("B1", ["kvadratna_funkcija", "odvod_pm"], 10,
           r"Dana je kvadratna funkcija \(f(x) = 2x^2 - 4x - 6\).<br>1.1. Izračunajte ničli in začetno vrednost funkcije \(f\) ter teme grafa funkcije \(f\). Narišite graf funkcije \(f\). (6 točk)<br>"
           r"1.2. Izračunajte odvod funkcije \(f\) in nato izračunajte, za katero vrednost \(x\) je naklonski kot tangente na graf funkcije \(f\) enak \(45^\circ\). (4 točke)",
           r"1.1. \(x_1 = -1\), \(x_2 = 3\), \(f(0) = -6\), \(T(1, -8)\) &nbsp; 1.2. \(f'(x) = 4x - 4\), \(x = \dfrac{5}{4}\)",
           ["## 1.1",
            ("2(x<sup>2</sup> − 2x − 3) = 2(x + 1)(x − 3)", ""),
            ("!x<sub>1</sub> = −1, x<sub>2</sub> = 3", ""),
            ("!f(0) = −6", ""),
            ("p = −b/(2a) = 1, q = f(1) = −8", ""),
            ("!T(1, −8)", ""),
            ("@slika", mreza((-3, 5), (-9, 6), lambda X, Y: krivulja(X, Y, _f, -1.8, 3.8) + tocka(X, Y, 1, -8, "T") + tocka(X, Y, 0, -6), sirina=240)),
            "## 1.2",
            ("!f′(x) = 4x − 4", ""),
            ("k = tan 45° = 1", "Smerni koeficient tangente je tangens naklonskega kota."),
            ("4x − 4 = 1", ""),
            ("!x = " + U("5", "4"), "")]),
    naloga("B2", "zaporedja_pm", 10,
           r"Anže je na list papirja zapisal dve števili: \(5\) in \(15\).<br>2.1. Zapisani števili sta prva dva člena geometrijskega zaporedja \(5, 15, \ldots\) Izračunajte količnik in vsoto prvih desetih členov tega zaporedja. Z računom utemeljite, da je število \(295\,245\) člen tega zaporedja. (6 točk)<br>"
           r"2.2. Anže je med števili \(5\) in \(15\) vrinil sedem števil, tako da vseh \(9\) števil tvori aritmetično zaporedje. Zapišite vrinjena števila. (4 točke)",
           r"2.1. \(q = 3\), \(S_{10} = 147\,620\), \(295\,245 = a_{11}\) &nbsp; 2.2. \(6{,}25;\ 7{,}5;\ 8{,}75;\ 10;\ 11{,}25;\ 12{,}5;\ 13{,}75\)",
           ["## 2.1",
            ("!q = 15/5 = 3", ""),
            ("!S<sub>10</sub> = 5 · (3<sup>10</sup> − 1)/(3 − 1) = 147 620", "Vsota geometrijskega zaporedja."),
            ("5 · 3<sup>n − 1</sup> = 295 245  ⇒  3<sup>n − 1</sup> = 59 049 = 3<sup>10</sup>", ""),
            ("!n = 11", "Število je 11. člen zaporedja."),
            "## 2.2",
            ("a<sub>1</sub> = 5, a<sub>9</sub> = 15 = 5 + 8d", ""),
            ("d = 10/8 = 1,25", ""),
            ("!6,25; 7,5; 8,75; 10; 11,25; 12,5; 13,75", "")]),
    naloga("B3", "povrsine_prostornine", 10,
           r"Kozarec ima obliko valja z višino \(12\ \mathrm{cm}\) in polmerom \(4\ \mathrm{cm}\).<br>3.1. Izračunajte prostornino vode v kozarcu, če je kozarec napolnjen do \(\dfrac{2}{3}\) višine. Rezultat zapišite v decilitrih. (4 točke)<br>"
           r"3.2. V kozarec spustimo železno kocko, ki se v celoti potopi. Izračunajte dolžino roba kocke, če se gladina vode dvigne za \(3\ \mathrm{cm}\). Izračunajte maso kocke po formuli \(m = \rho \cdot V\), če je gostota železa \(\rho = 7800\ \mathrm{kg/m^3}\). (6 točk)",
           r"3.1. \(V \doteq 402{,}1\ \mathrm{cm}^3 \doteq 4\ \mathrm{dl}\) &nbsp; 3.2. \(a \doteq 5{,}3\ \mathrm{cm}\), \(m \doteq 1{,}2\ \mathrm{kg}\)",
           ["## 3.1",
            ("v<sub>1</sub> = 2/3 · 12 = 8 cm", ""),
            ("V<sub>1</sub> = πr<sup>2</sup>v<sub>1</sub> = π · 16 · 8 ≐ 402,1 cm<sup>3</sup>", ""),
            ("!V<sub>1</sub> ≐ 4 dl", "1 dl = 100 cm³."),
            "## 3.2",
            ("V<sub>2</sub> = π · 16 · 3 ≐ 150,8 cm<sup>3</sup>", "Prostornina dvignjene vode je enaka prostornini kocke."),
            ("a<sup>3</sup> = 150,8  ⇒  a ≐ 5,3 cm", ""),
            ("m = 7800 kg/m<sup>3</sup> · 150,8 · 10<sup>−6</sup> m<sup>3</sup>", "1 cm³ = 10⁻⁶ m³."),
            ("!m ≐ 1,2 kg", "")]),
]
