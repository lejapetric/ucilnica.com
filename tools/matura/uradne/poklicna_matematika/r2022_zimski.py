# Zimski rok 2022 (februar 2023), poklicna matura, prava pola RIC P223-C101-1-1; rešitve po navodilih P223-C101-1-3.
from pm_slike import stolpicni
from lib import U, naloga, tabela, mreza, krivulja, tocka, svg, MODRA, RDECA
from slike import krivulja_omejena, crta, poligon, stevilska_premica

LETO, ROK = 2022, "zimski"
DATUM = "torek, 14. februar 2023"
RIC = {"pola": "https://www.ric.si/mma/P223-C101-1-1.pdf/2023040412413399/?m=1680604893",
       "ocenjevanje": "https://www.ric.si/mma/P223-C101-1-3.pdf/2023040412413456/?m=1680604894"}

_KRAJI = {"A": (20, 108), "B": (85, 55), "C": (80, 120), "D": (80, 200), "E": (135, 20), "F": (155, 68), "G": (142, 103), "H": (130, 145),
          "I": (132, 202), "J": (122, 250), "K": (200, 20), "L": (190, 128), "M": (172, 250), "N": (265, 23), "O": (235, 86), "P": (248, 212), "R": (290, 78)}
_POVEZAVE = ["AB", "AC", "AD", "BE", "BF", "EK", "FK", "KN", "KO", "NR", "OR", "CG", "CH", "GL", "HL", "LP", "DI", "DJ", "IM", "JM", "MP", "PR"]


def _zemljevid():
    d = []
    for a, b in _POVEZAVE:
        (x1, y1), (x2, y2) = _KRAJI[a], _KRAJI[b]
        d.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{MODRA}" stroke-width="1.5"/>')
    for k, (x, y) in _KRAJI.items():
        d.append(f'<circle cx="{x}" cy="{y}" r="2.5" fill="currentColor"/><text x="{x}" y="{y - 6}" font-size="11" text-anchor="middle" fill="currentColor">{k}</text>')
    return svg(310, 265, "".join(d), "Zemljevid poti med kraji od A do R.")


def _grafi():
    opcije = [("A", lambda x: (x + 1) * (x - 2) ** 2 / 4), ("B", lambda x: -(x + 1) * (x - 2) ** 2 / 4),
              ("C", lambda x: (x + 1) ** 2 * (x - 2) / 4), ("D", lambda x: -(x + 1) ** 2 * (x - 2) / 4)]
    out = []
    for c, f in opcije:
        out.append(f'<div style="display:inline-block;margin:4px;text-align:center"><b>{c}</b><br>'
                   + mreza((-4.5, 4.5), (-4.5, 4.5), lambda X, Y, f=f: krivulja_omejena(X, Y, f, -4.5, 4.5, -4.5, 4.5), sirina=170) + "</div>")
    return "<div>" + "".join(out) + "</div>"


def _domine():
    d = []
    for i in range(4):
        x = 20 + i * 70
        d.append(f'<rect x="{x}" y="20" width="10" height="70" fill="{MODRA}" fill-opacity="0.35" stroke="currentColor"/>')
    t = lambda x, y, s: f'<text x="{x}" y="{y}" font-size="11" text-anchor="middle" fill="currentColor">{s}</text>'
    d += [t(25, 108, "0,5 cm"), t(65, 108, "3 cm"), t(135, 108, "3 cm"), t(330, 60, "…"), f'<text x="20" y="14" font-size="11" fill="currentColor">višina 4,5 cm, širina 2 cm</text>']
    d.append('<line x1="30" y1="96" x2="90" y2="96" stroke="currentColor" stroke-dasharray="3 2"/><line x1="100" y1="96" x2="160" y2="96" stroke="currentColor" stroke-dasharray="3 2"/>')
    return svg(360, 115, "".join(d), "Domine v vrsti: vsaka je debela 0,5 cm, med sosednjima je 3 cm razmika.")


_ob13 = [19, 12, 9, 10, 10, 13, 16]

NALOGE = [
    naloga("A1", "ulomki_odstotki", 4,
           r"Brez uporabe računala izračunajte vrednost izraza \(6 \cdot \left(\dfrac{1}{3} - \dfrac{7}{12}\right)^{-1} + \left|\dfrac{2}{5} - 3\right|\).",
           r"\(-21\dfrac{2}{5} = -\dfrac{107}{5}\)",
           [(U("1", "3") + " − " + U("7", "12") + " = " + U("4 − 7", "12") + " = −" + U("1", "4"), ""), ("(−" + U("1", "4") + ")<sup>−1</sup> = −4", ""),
            ("|" + U("2", "5") + " − 3| = " + U("13", "5"), ""), ("!6 · (−4) + " + U("13", "5") + " = −24 + " + U("13", "5") + " = −" + U("107", "5"), "= −21 2/5.")]),
    naloga("A2", "realna_stevila_koreni", 4,
           r"Na številski premici predstavite množici \(A = [-2, 3)\) in \(B = \{x \in \mathbb{R};\ 2 < x < 5\}\).",
           r"\(A\): od \(-2\) (vključno) do \(3\) (izključno); \(B\): od \(2\) do \(5\), obe krajišči izključeni",
           [("@slika", stevilska_premica([(-2, 3, True, False, MODRA)], od=-3, do=6)), (None, "A: polna pika pri −2, prazna pri 3."),
            ("@slika", stevilska_premica([(2, 5, False, False, RDECA)], od=-3, do=6)), (None, "B: odprt interval (2, 5), prazni piki.")]),
    naloga("A3", "linearna_funkcija", 4,
           r"Na sliki sta premica \(p\) in točka \(A\). Zapišite enačbo premice \(q\), ki je vzporedna premici \(p\) in poteka skozi \(A\)."
           + mreza((-4.5, 4.5), (-3.5, 4.5), lambda X, Y: krivulja(X, Y, lambda x: 2 * x + 2, -2.75, 1.25) + tocka(X, Y, 3, 1, "A"), sirina=240),
           r"\(y = 2x - 5\)",
           [("k = (2 − 0)/(0 − (−1)) = 2", "Premica p poteka skozi (−1, 0) in (0, 2)."), ("y = 2x + n", "Vzporedni premici imata enak smerni koeficient."),
            ("1 = 2 · 3 + n  ⇒  n = −5", "Točka A(3, 1)."), ("!y = 2x − 5", "")]),
    naloga("A4", ["zaporedja_pm", "ulomki_odstotki"], 4,
           r"Anže je v banki vezal \(11500\) EUR za \(4\) leta. Banka uporablja letno obrestno mero \(1{,}25\ \%\), letni pripis obresti in obrestno obrestovanje. Kolikšne obresti bo dobil po \(4\) letih?",
           r"\(585{,}87\) EUR",
           [("r = 1,0125", ""), ("G<sub>4</sub> = 11500 · 1,0125<sup>4</sup> ≐ 12085,87 EUR", ""), ("!12085,87 − 11500 = 585,87 EUR", "")]),
    naloga("A5", "geometrija_ravnine", 4,
           r"Dan je trikotnik \(ABC\) s podatki \(c = 6\ \mathrm{cm}\), \(v_c = 4\ \mathrm{cm}\) in \(\beta = 30^\circ\). Narišite skico in načrtajte trikotnik. Kot \(\beta\) konstruirajte s šestilom in ravnilom.",
           r"Konstrukcija: \(c\), kot \(30^\circ\) v \(B\), vzporednica na razdalji \(4\ \mathrm{cm}\); \(C\) je presečišče.",
           [(None, "1. Narišemo stranico AB = 6 cm."),
            (None, "2. V B konstruiramo kot 60° (enakostranični trikotnik s šestilom) in ga razpolovimo: dobimo 30°."),
            (None, "3. Narišemo vzporednico k AB na razdalji v<sub>c</sub> = 4 cm."),
            (None, "4. Krak kota β seka vzporednico v oglišču C."),
            ("@slika", poligon([(70, 150), (250, 150), (42, 30)], napisi=[(60, 165, "A"), (252, 165, "B"), (34, 26, "C"), (160, 165, "c = 6 cm"), (210, 142, "30°"), (10, 95, "v = 4")],
                               sirina=290, visina=180, crtkano=[(42, 30, 42, 150), (42, 150, 70, 150)])),
            ("!Trikotnik ABC", "Kot pri A je top, zato višina v<sub>c</sub> pade zunaj stranice c.")]),
    naloga("A6", "zaporedja_pm", 4,
           r"Vsota prvih osmih členov geometrijskega zaporedja s količnikom \(3\) je \(1640\). Izračunajte prvi in drugi člen.",
           r"\(a_1 = \dfrac{1}{2}\), \(a_2 = \dfrac{3}{2}\)",
           [("1640 = a<sub>1</sub> · " + U("3⁸ − 1", "3 − 1") + " = a<sub>1</sub> · 3280", ""), ("!a<sub>1</sub> = " + U("1", "2"), ""), ("!a<sub>2</sub> = " + U("3", "2"), "")]),
    naloga("A7", "kombinatorika_verjetnost", 4,
           r"Iz kraja \(A\) v kraj \(R\) lahko pridemo na različne načine, pri čemer skozi vsak kraj potujemo le enkrat (glejte sliko)." + _zemljevid()
           + r"7.1. Zapišite vse možne poti iz \(A\) v \(R\) (primer zapisa: ABEKNR). (2)<br>7.2. Izračunajte verjetnost, da pri potovanju iz \(A\) v \(R\) potujemo skozi kraj \(K\). (2)",
           r"7.1. ABEKNR, ABEKOR, ABFKNR, ABFKOR, ACGLPR, ACHLPR, ADIMPR, ADJMPR &nbsp; 7.2. \(P = \dfrac{1}{2}\)",
           [("!ABEKNR, ABEKOR, ABFKNR, ABFKOR", "Skozi B: 2 · 2 poti."), ("!ACGLPR, ACHLPR, ADIMPR, ADJMPR", "Skozi C in D: po 2 poti."),
            ("!P = 4/8 = " + U("1", "2"), "Skozi K vodijo 4 od 8 poti.")]),
    naloga("A8", "polinomi_racionalna", 5,
           r"Polinom \(p\) ima ničli \(2\) in \(-1\) ter negativen vodilni koeficient. Ničla \(2\) je prve stopnje, ničla \(-1\) pa druge.<br>8.1. Izberite graf polinoma \(p\). (1)" + _grafi()
           + r"8.2. Graf polinoma \(p\) poteka skozi \(T(5, -27)\). Zapišite predpis polinoma \(p\). (4)",
           r"8.1. D &nbsp; 8.2. \(p(x) = -\dfrac{1}{4}(x - 2)(x + 1)^2\)",
           [("!D", "Pri −1 se graf osi dotakne, pri 2 jo seka; za velike x gre graf navzdol."),
            ("p(x) = a(x − 2)(x + 1)<sup>2</sup>", ""), ("−27 = a · 3 · 36  ⇒  a = −" + U("1", "4"), ""),
            ("!p(x) = −" + U("1", "4") + "(x − 2)(x + 1)<sup>2</sup>", "")]),
    naloga("A9", "linearna_funkcija", 5,
           r"Vsota prvega števila in dvakratnika drugega števila je \(111\). Drugo število je za \(27\) manjše od prvega. Izračunajte števili.",
           r"\(55\) in \(28\)",
           [("x + 2y = 111, y = x − 27", ""), ("x + 2x − 54 = 111  ⇒  3x = 165", ""), ("!x = 55, y = 28", "")]),
    naloga("A10", "eksponentna_logaritemska", 6,
           r"Rešite enačbo \(\log(2x + 5) + \log x = \log 3\).",
           r"\(x = \dfrac{1}{2}\)",
           [("(2x + 5) · x = 3", "Vsota logaritmov."), ("2x<sup>2</sup> + 5x − 3 = 0", ""), ("x<sub>1</sub> = " + U("1", "2") + ", x<sub>2</sub> = −3", ""),
            ("!x = " + U("1", "2"), "Za x = −3 logaritma nista definirana.")]),
    naloga("A11", ["kotne_funkcije_pm", "odvod_pm"], 6,
           r"Dana je funkcija \(f(x) = 2\sin x\).<br>11.1. Izračunajte \(f(7\pi)\). (1)<br>11.2. Zapišite enačbo tangente na graf funkcije \(f\) v točki \(A(-\pi, 0)\). (5)",
           r"11.1. \(0\) &nbsp; 11.2. \(y = -2x - 2\pi\)",
           [("!f(7π) = 2 sin 7π = 0", ""), ("f′(x) = 2 cos x", ""), ("k = 2 cos(−π) = −2", ""),
            ("0 = −2 · (−π) + n  ⇒  n = −2π", ""), ("!y = −2x − 2π", "")]),
    naloga("B1", "polinomi_racionalna", 10,
           r"Dana je funkcija \(f(x) = \dfrac{x - 1}{x}\).<br>1.1. Zapišite ničlo, pol, definicijsko območje in enačbo vodoravne asimptote. Narišite graf. (6 točk)<br>1.2. Izračunajte abscisi presečišč grafov \(f\) in \(g(x) = \dfrac{2x - 2}{x^2}\). (4 točke)",
           r"1.1. ničla \(1\), pol \(0\), \(D_f = \mathbb{R} \setminus \{0\}\), \(y = 1\) &nbsp; 1.2. \(x_1 = 1\), \(x_2 = 2\)",
           ["## 1.1", ("!ničla x = 1, pol x = 0", ""), ("!D<sub>f</sub> = ℝ − {0}, asimptota y = 1", ""),
            ("@slika", mreza((-4.5, 4.5), (-4.5, 4.5), lambda X, Y: krivulja_omejena(X, Y, lambda x: (x - 1) / x, -4.5, -0.01, -4.5, 4.5)
                             + krivulja_omejena(X, Y, lambda x: (x - 1) / x, 0.01, 4.5, -4.5, 4.5) + crta(X, Y, -4.5, 1, 4.5, 1, crtkano=True), sirina=240)),
            "## 1.2", (U("x − 1", "x") + " = " + U("2x − 2", "x²"), ""), ("x(x − 1) = 2x − 2  ⇒  x<sup>2</sup> − 3x + 2 = 0", "Pomnožimo z x² (x ≠ 0)."),
            ("!x<sub>1</sub> = 1, x<sub>2</sub> = 2", "")]),
    naloga("B2", ["povrsine_prostornine", "ulomki_odstotki"], 10,
           r"Petra je v ravno vrsto postavila \(450\) domin. Vsaka domina meri \(2\ \mathrm{cm} \times 4{,}5\ \mathrm{cm} \times 0{,}5\ \mathrm{cm}\), med sosednjima dominama je razmik \(3\ \mathrm{cm}\)." + _domine()
           + r"2.1. Koliko metrov je dolga vrsta? (4 točke)<br>2.2. Petra je vse domine pospravila v škatlo, tako da so zapolnile celotno notranjost. Izračunajte prostornino ene domine in prostornino škatle. Kolikšen odstotek prostornine škatle predstavlja ena domina? (6 točk)",
           r"2.1. \(15{,}72\ \mathrm{m}\) &nbsp; 2.2. \(4{,}5\ \mathrm{cm}^3\), \(2025\ \mathrm{cm}^3\), \(0{,}2\ \%\)",
           ["## 2.1", ("450 · 0,5 = 225 cm", "Debelina vseh domin."), ("449 · 3 = 1347 cm", "Med 450 dominami je 449 razmikov."),
            ("!225 + 1347 = 1572 cm = 15,72 m", ""),
            "## 2.2", ("!V<sub>1</sub> = 2 · 4,5 · 0,5 = 4,5 cm<sup>3</sup>", ""), ("!V = 450 · 4,5 = 2025 cm<sup>3</sup>", ""),
            ("!4,5/2025 ≐ 0,002 = 0,2 %", "")]),
    naloga("B3", "statistika_pm", 10,
           r"V preglednici so nekatere izmerjene temperature (v °C) minuli teden v Mrzli vasi; prazna polja manjkajo."
           + tabela(["Dan", "7.00", "13.00", "19.00"], [["Ponedeljek", "10", "19", "13"], ["Torek", "6", "12", ""], ["Sreda", "3", "9", "7"],
                                                      ["Četrtek", "4", "10", ""], ["Petek", "5", "10", "9"], ["Sobota", "", "13", "9"], ["Nedelja", "9", "16", "12"]])
           + r"3.1. Izračunajte aritmetično sredino, mediano in modus temperature ob 13.00. (4 točke)<br>3.2. Dopolnite preglednico tako, da bo aritmetična sredina temperatur v soboto \(10\ ^\circ\mathrm{C}\) in modus temperatur ob 19.00 \(7\ ^\circ\mathrm{C}\). Narišite stolpčni prikaz temperatur ob 13.00. (6 točk)",
           r"3.1. \(\bar{x} \doteq 12{,}7\ ^\circ\mathrm{C}\), \(Me = 12\ ^\circ\mathrm{C}\), \(Mo = 10\ ^\circ\mathrm{C}\) &nbsp; 3.2. sobota 7.00: \(8\); torek in četrtek 19.00: \(7\)",
           ["## 3.1", ("!x̄ = 89/7 ≐ 12,7 °C", ""), ("9, 10, 10, 12, 13, 16, 19", "Urejene vrednosti."), ("!Me = 12 °C, Mo = 10 °C", ""),
            "## 3.2", ("(x + 13 + 9)/3 = 10  ⇒  !x = 8", "Sobota ob 7.00."),
            ("!torek 19.00: 7, četrtek 19.00: 7", "Tako se 7 pojavi trikrat, več kot katera koli druga vrednost."),
            ("@slika", stolpicni(["pon", "tor", "sre", "čet", "pet", "sob", "ned"], _ob13, "°C ob 13.00", 20, 2))]),
]
