# Jesenski rok 2021, poklicna matura, prava pola RIC P212-C101-1-1; rešitve po navodilih P212-C101-1-3.
import math
from pm_slike import stolpicni
from lib import U, naloga, tabela, mreza, krivulja, tocka, svg, MODRA, RDECA
from slike import krivulja_omejena, crta

LETO, ROK = 2021, "jesenski"
DATUM = "sreda, 25. avgust 2021"
RIC = {"pola": "https://www.ric.si/mma/P212-C101-1-1.pdf/2022040609310437/?m=1649230264",
       "ocenjevanje": "https://www.ric.si/mma/P212-C101-1-3.pdf/2022040609310451/?m=1649230264"}


def _slika3():
    X = lambda x: 30 + (x + 1) * 60
    d = [f'<line x1="10" y1="100" x2="340" y2="100" stroke="currentColor"/>']
    for i in range(-1, 5):
        d.append(f'<line x1="{X(i)}" y1="96" x2="{X(i)}" y2="104" stroke="currentColor"/><text x="{X(i)}" y="118" font-size="11" text-anchor="middle" fill="currentColor">{str(i).replace("-", "−")}</text>')
    r = math.sqrt(10) * 60
    d += [f'<line x1="{X(0)}" y1="100" x2="{X(3)}" y2="40" stroke="currentColor"/>', f'<line x1="{X(3)}" y1="100" x2="{X(3)}" y2="40" stroke="currentColor"/>',
          f'<path d="M{X(3)},40 A{r:.1f},{r:.1f} 0 0 1 {X(0) + r:.1f},100" fill="none" stroke="{MODRA}" stroke-width="1.5"/>',
          f'<text x="{X(3) + 4}" y="36" font-size="12" font-style="italic" fill="currentColor">D</text>',
          f'<text x="{X(0) + r + 4:.1f}" y="94" font-size="12" font-style="italic" fill="currentColor">C</text>',
          f'<text x="{X(0) - 4}" y="94" font-size="12" font-style="italic" text-anchor="end" fill="currentColor">O</text>',
          f'<text x="{X(3) - 6}" y="74" font-size="11" text-anchor="end" fill="currentColor">1</text>']
    return svg(350, 125, "".join(d), "Slika 3: pravokotni trikotnik s katetama 3 in 1; lok s središčem v O prenese hipotenuzo OD na številsko premico v točko C.")


def _cetrtina():
    s, o = 18, 20
    P = lambda x, y: (o + x * s, o + (10 - y) * s)
    (ax, ay), (bx, by), (cx, cy) = P(0, 0), P(10, 0), P(0, 10)
    d = [f'<path d="M{ax},{ay} L{bx},{by} A{10 * s},{10 * s} 0 0 0 {cx},{cy} Z" fill="{MODRA}" fill-opacity="0.35" stroke="currentColor"/>',
         f'<path d="M{ax},{ay} A{5 * s},{5 * s} 0 0 1 {bx},{by} Z" fill="#fff" stroke="currentColor"/>',
         f'<text x="{(ax + bx) / 2}" y="{ay + 14}" font-size="11" text-anchor="middle" fill="currentColor">r₁ = 5 cm (premer polkroga je polmer četrtine)</text>',
         f'<text x="{ax - 4}" y="{(ay + cy) / 2}" font-size="11" text-anchor="end" fill="currentColor">r</text>']
    return svg(240, 225, "".join(d), "Četrtina kroga s polmerom 10 cm; na enem polmeru je kot na premeru včrtan polkrog s polmerom 5 cm. Osenčen je preostali del četrtine.")


_f7 = lambda x: (x - 3) / (x + 2)
_f11 = lambda x: 2 / 9 * (x + 1) * (x - 5)

NALOGE = [
    naloga("A1", "izrazi_potence", 4,
           r"Ali je enakost pravilna (DA) ali ne (NE)?<br>a) \(\left(\left(x^2\right)^3\right)^4 = x^{24}\)<br>b) \(x^7 + x^8 = x^{15}\)<br>c) \(x \cdot x \cdot x \cdot x = 4x\)<br>d) \(x^3 + 3x^3 = 4x^3\)",
           r"a) DA &nbsp; b) NE &nbsp; c) NE &nbsp; d) DA",
           [("!a) DA", "Eksponente pri potenciranju potence množimo: 2 · 3 · 4 = 24."), ("!b) NE", "Potenc z različnima eksponentoma ne seštejemo v eno potenco."),
            ("!c) NE", "x · x · x · x = x⁴."), ("!d) DA", "Seštejemo podobna člena.")]),
    naloga("A2", "realna_stevila_koreni", 4,
           r"Točke \(A\), \(B\) in \(C\) ponazarjajo realna števila na številski premici.<br>Slika 1: z delitvijo na pomožnem poltraku je daljica od \(0\) do \(1\) razdeljena na \(5\) enakih delov; \(A\) je četrta delilna točka od \(0\).<br>Slika 2: daljica od \(-2\) do \(-1\) je razdeljena na \(3\) enake dele; \(B\) je delilna točka, ki je bližje \(-1\).<br>Slika 3:" + _slika3()
           + r"Napišite, natančno katera števila ponazarjajo točke \(A\), \(B\) in \(C\).",
           r"\(A = \dfrac{4}{5}\), \(B = -\dfrac{4}{3}\), \(C = \sqrt{10}\)",
           [("!A = " + U("4", "5"), ""), ("!B = −1 − " + U("1", "3") + " = −" + U("4", "3"), ""),
            ("|OD| = √(3<sup>2</sup> + 1<sup>2</sup>) = √10", "Pitagorov izrek."), ("!C = √10", "Lok prenese dolžino OD na premico.")]),
    naloga("A3", "ulomki_odstotki", 4,
           r"Zapišite številski izraz in izračunajte njegovo vrednost: »Nasprotna vrednost razlike števil \(5\) in \(3\), pomnožena s kvadratom števila \(-2\).«",
           r"\(-(5 - 3) \cdot (-2)^2 = -8\)",
           [("−(5 − 3) · (−2)<sup>2</sup>", ""), ("!= −2 · 4 = −8", "")]),
    naloga("A4", "obsegi_ploscine", 4,
           r"V četrtino kroga s polmerom \(r = 10\ \mathrm{cm}\) je včrtan polkrog s polmerom \(r_1 = 5\ \mathrm{cm}\). Izračunajte ploščino osenčenega dela." + _cetrtina(),
           r"\(S = \dfrac{25\pi}{2} \doteq 39{,}27\ \mathrm{cm}^2\)",
           [("S<sub>1</sub> = " + U("π · 5²", "2") + " = " + U("25π", "2"), "Polkrog."), ("S<sub>2</sub> = " + U("π · 10²", "4") + " = 25π", "Četrtina kroga."),
            ("!S = 25π − " + U("25π", "2") + " = " + U("25π", "2") + " ≐ 39,27 cm<sup>2</sup>", "")]),
    naloga("A5", "zaporedja_pm", 4,
           r"Pet zaporednih lihih števil ima vsoto \(85\). Izračunajte jih.",
           r"\(13, 15, 17, 19, 21\)",
           [("(2n + 1) + (2n + 3) + … + (2n + 9) = 10n + 25 = 85", ""), ("n = 6", ""), ("!13, 15, 17, 19, 21", "Srednje število je 85 : 5 = 17.")]),
    naloga("A6", "eksponentna_logaritemska", 4,
           r"Rešite enačbo \(4 + 3\log(2x) = 16\).",
           r"\(x = 5000\)",
           [("3 log(2x) = 12  ⇒  log(2x) = 4", ""), ("2x = 10<sup>4</sup>", ""), ("!x = 5000", "")]),
    naloga("A7", "polinomi_racionalna", 4,
           r"V koordinatnem sistemu je graf racionalne funkcije \(f(x) = \dfrac{x + a}{x + b}\)."
           + mreza((-10.5, 6.5), (-8.5, 9.5), lambda X, Y: krivulja_omejena(X, Y, _f7, -10.5, -2.01, -8.5, 9.5) + krivulja_omejena(X, Y, _f7, -1.99, 6.5, -8.5, 9.5), sirina=300)
           + r"Zapišite ničlo, pol, enačbo vodoravne asimptote in vsa realna števila \(x\), za katera je \(f(x)\) negativna.",
           r"ničla \(x = 3\), pol \(x = -2\), \(y = 1\), \(-2 < x < 3\)",
           [("!ničla x = 3", "Graf seka os x pri 3."), ("!pol x = −2", ""), ("!y = 1", "Razmerje vodilnih koeficientov 1 : 1."),
            ("!−2 < x < 3", "Tam je graf pod osjo x. (f(x) = (x − 3)/(x + 2).)")]),
    naloga("A8", "kombinatorika_verjetnost", 5,
           r"Mednarodnega tabora se udeležuje devet dijakinj: šest iz Slovenije in tri iz tujine. V koči so tri dvoposteljne sobe A, B, C in ena triposteljna soba D.<br>8.1. Na koliko načinov lahko izmed šestih slovenskih dijakinj izberemo tri, ki bodo spale v sobi D? (2)<br>8.2. Na koliko načinov se lahko dijakinje razporedijo v štiri sobe, tako da bo v vsaki dvoposteljni sobi ena slovenska in ena tuja dijakinja? (3)",
           r"8.1. \(20\) &nbsp; 8.2. \(720\)",
           [("!C(6, 3) = 20", "Kombinacije, vrstni red ni pomemben."),
            ("3! = 6", "Tuje dijakinje razporedimo po sobah A, B, C."), ("6 · 5 · 4 = 120", "Slovenka v sobo A, B in C; ostale tri gredo v D."),
            ("!6 · 120 = 720", "")]),
    naloga("A9", "eksponentna_logaritemska", 5,
           r"Na jezeru so opazili zlato rjavo planktonsko algo. Funkcija \(P(t) = 13 \cdot 2^t\) opisuje površino alg (v m²) v odvisnosti od časa \(t\) (v tednih). Izpolnite preglednico za \(t = 1, 2, 3, 4, 5\) in skicirajte graf. Najmanj koliko tednov so alge potrebovale, da so prekrile več kot \(200\ \mathrm{m}^2\)?",
           r"\(26, 52, 104, 208, 416\); najmanj \(4\) tedne",
           [("@slika", tabela(["t", "1", "2", "3", "4", "5"], [["P (m²)", "26", "52", "104", "208", "416"]])),
            ("@slika", mreza((-0.5, 5.5), (-0.5, 5), lambda X, Y: krivulja(X, Y, lambda t: 0.13 * 2 ** t, 0, 5.2) + "".join(tocka(X, Y, t, 0.13 * 2 ** t) for t in range(1, 6)), sirina=240)),
            (None, "Na navpični osi je ena enota 100 m²."),
            ("!Najmanj 4 tedne.", "P(3) = 104 < 200, P(4) = 208 > 200.")]),
    naloga("A10", "odvod_pm", 6,
           r"Funkcija \(f\) je dana s predpisom \(f(x) = \dfrac{1}{8}x^4 - \dfrac{4}{3}x^3 + 3x^2 - \dfrac{43}{24}\). Rešite enačbo \(f'(x) = 0\).",
           r"\(x_1 = 0\), \(x_2 = 2\), \(x_3 = 6\)",
           [("f′(x) = " + U("1", "2") + "x<sup>3</sup> − 4x<sup>2</sup> + 6x", ""), (U("1", "2") + "x(x<sup>2</sup> − 8x + 12) = 0", ""),
            ("!x<sub>1</sub> = 0, x<sub>2</sub> = 2, x<sub>3</sub> = 6", "x² − 8x + 12 = (x − 2)(x − 6).")]),
    naloga("A11", "kvadratna_funkcija", 6,
           r"Zapišite ničli funkcije \(f(x) = \dfrac{2}{9}(x + 1)(x - 5)\) in izračunajte koordinati temena. Narišite graf.",
           r"\(x_1 = -1\), \(x_2 = 5\), \(T(2, -2)\)",
           [("!x<sub>1</sub> = −1, x<sub>2</sub> = 5", ""), ("p = (−1 + 5)/2 = 2", "Teme leži sredi med ničlama."),
            ("!q = f(2) = " + U("2", "9") + " · 3 · (−3) = −2", "T(2, −2)."),
            ("@slika", mreza((-4.5, 8.5), (-4.5, 6.5), lambda X, Y: krivulja_omejena(X, Y, _f11, -4.5, 8.5, -4.5, 6.5) + tocka(X, Y, 2, -2, "T"), sirina=280))]),
    naloga("B1", ["ulomki_odstotki", "statistika_pm"], 10,
           r"Povprečna mesečna bruto plača v Sloveniji leta 2018 je bila \(1778\) evrov. Ženske so zaslužile v povprečju \(3{,}88\ \%\) manj od povprečja, moški pa \(3{,}26\ \%\) več (vir: SURS).<br>1.1. Izračunajte povprečno mesečno bruto plačo žensk in moških ter rezultat predstavite s stolpčnim diagramom. (6 točk)<br>1.2. Za koliko odstotkov je bila plača moških višja od plače žensk? (4 točke)",
           r"1.1. ženske \(1709{,}01\) EUR, moški \(1835{,}96\) EUR &nbsp; 1.2. za \(7{,}43\ \%\)",
           ["## 1.1", ("!1778 · (1 − 0,0388) ≐ 1709,01 EUR", "Ženske."), ("!1778 · 1,0326 ≐ 1835,96 EUR", "Moški."),
            ("@slika", stolpicni(["ženske", "moški"], [1709.01, 1835.96], "plača (EUR)", 2000, 200, sirina=260)),
            "## 1.2", ("1835,96 − 1709,01 = 126,95", ""), ("!126,95/1709,01 ≐ 0,0743 = 7,43 %", "Primerjamo s plačo žensk (osnova).")]),
    naloga("B2", "povrsine_prostornine", 10,
           r"Nik ima posodo v obliki valja, visoko \(20\ \mathrm{cm}\), s premerom osnovne ploskve \(18\ \mathrm{cm}\).<br>2.1. Izračunajte ploščino osnovne ploskve in površino posode brez pokrova. Površino zaokrožite na štiri mesta natančno. (6 točk)<br>2.2. Nik je v posodo nalil \(1\) liter mleka. Kako visoko je segala gladina? (4 točke)",
           r"2.1. \(S \doteq 254{,}47\ \mathrm{cm}^2\), \(P \doteq 1385\ \mathrm{cm}^2\) &nbsp; 2.2. \(\doteq 3{,}93\ \mathrm{cm}\)",
           ["## 2.1", ("r = 9 cm", ""), ("!S = 81π ≐ 254,47 cm<sup>2</sup>", ""), ("S<sub>pl</sub> = 2π · 9 · 20 = 360π ≐ 1130,97 cm<sup>2</sup>", ""),
            ("P = 81π + 360π = 441π ≐ 1385,44 cm<sup>2</sup>", "Ena osnovna ploskev in plašč."), ("!P ≐ 1385 cm<sup>2</sup>", "Na štiri mesta."),
            "## 2.2", ("1 ℓ = 1000 cm<sup>3</sup> = 81π · v", ""), ("!v = 1000/(81π) ≐ 3,93 cm", "")]),
    naloga("B3", ["linearna_funkcija", "trikotnik_kotne"], 10,
           r"Na sliki sta premica \(p\) in premica \(q\colon y = -\dfrac{1}{4}x - 2\)."
           + mreza((-3.5, 9.5), (-6.5, 6.5), lambda X, Y: krivulja_omejena(X, Y, lambda x: 3 - 1.5 * x, -3.5, 9.5, -6.5, 6.5) + krivulja(X, Y, lambda x: -x / 4 - 2, -3.5, 9.5, RDECA)
                   + f'<text x="{X(-2.6)}" y="{Y(5.6)}" font-size="12" font-style="italic" fill="currentColor">p</text><text x="{X(8.5)}" y="{Y(-3.8)}" font-size="12" font-style="italic" fill="currentColor">q</text>', sirina=300)
           + r"3.1. Zapišite odsekovno obliko enačbe premice \(p\). (3 točke)<br>3.2. Narišite premico \(r\colon y = -x + 4\) in izračunajte kot med premicama \(r\) in \(q\). (7 točk)",
           r"3.1. \(\dfrac{x}{2} + \dfrac{y}{3} = 1\) &nbsp; 3.2. \(\varphi \doteq 30{,}96^\circ\)",
           ["## 3.1", ("m = 2, n = 3", "Premica p seka os x pri 2 in os y pri 3."), ("!" + U("x", "2") + " + " + U("y", "3") + " = 1", ""),
            "## 3.2", ("@slika", mreza((-3.5, 9.5), (-6.5, 6.5), lambda X, Y: krivulja(X, Y, lambda x: -x / 4 - 2, -3.5, 9.5, RDECA) + krivulja_omejena(X, Y, lambda x: -x + 4, -3.5, 9.5, -6.5, 6.5), sirina=300)),
            ("k<sub>1</sub> = −1, k<sub>2</sub> = −" + U("1", "4"), ""),
            ("tan φ = |" + U("k₂ − k₁", "1 + k₁k₂") + "| = " + U("3/4", "5/4") + " = " + U("3", "5"), ""), ("!φ ≐ 30,96°", "= 30° 58′.")]),
]
