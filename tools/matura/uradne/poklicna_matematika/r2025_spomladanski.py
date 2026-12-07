# Spomladanski rok 2025, poklicna matura, prava pola RIC P251-C101-1-1; rešitve po navodilih P251-C101-1-3.
from lib import U, naloga, tabela, mreza, krivulja, tocka, svg, MODRA, RDECA
from slike import krivulja_omejena, crta, poligon

LETO, ROK = 2025, "spomladanski"
DATUM = "sobota, 7. junij 2025"
RIC = {"pola": "https://www.ric.si/mma/P251-C101-1-1.pdf/2025101007152227/?m=1760073322",
       "ocenjevanje": "https://www.ric.si/mma/P251-C101-1-3.pdf/2025101007152274/?m=1760073322"}


def _pravokotnik():
    X = lambda x: 20 + x * 11
    Y = lambda y: 120 - y * 11
    pts = [(0, 0), (8, 0), (24, 6), (24, 9), (8, 9), (0, 6)]
    poly = " ".join(f"{X(x)},{Y(y)}" for x, y in pts)
    d = f'<rect x="{X(0)}" y="{Y(9)}" width="{24 * 11}" height="{9 * 11}" fill="none" stroke="currentColor" stroke-width="1.5"/>'
    d += f'<polygon points="{poly}" fill="{MODRA}" fill-opacity="0.25" stroke="currentColor"/>'
    for x, y in [(8, 0), (16, 0), (8, 9), (16, 9), (0, 3), (0, 6), (24, 3), (24, 6)]:
        d += f'<circle cx="{X(x)}" cy="{Y(y)}" r="3" fill="currentColor"/>'
    return svg(310, 135, d, "Pravokotnik 24 cm × 9 cm z osenčenim šestkotnikom")


_f11 = lambda x: 3 ** (x + 1) - 1
_g11 = lambda x: (1 / 3) ** (x - 3) - 1
_fb3 = lambda x: 4 / (1 - x * x)

NALOGE = [
    naloga("A1", "izrazi_potence", 4,
           r"Naj bosta \(a\) in \(b\) pozitivni realni števili. Ali so trditve pravilne (DA) ali napačne (NE)?<br>"
           r"a) \(\left(2 + \dfrac{1}{2}\right)^{-1} = \dfrac{1}{2} + 2\)<br>b) \(\dfrac{3}{a} + \dfrac{4}{b} = \dfrac{7}{a + b}\)<br>c) \(\sqrt{a^2 + b^2} = a + b\)<br>d) \(\sqrt[3]{\sqrt[4]{a}} = \sqrt[7]{a}\)",
           r"vse štiri trditve so napačne (NE)",
           [("!a) NE", "(5/2)⁻¹ = 2/5, potenca −1 da obratno vrednost celotne vsote, ne posameznih členov."),
            ("!b) NE", "Ulomke seštevamo na skupni imenovalec: (3b + 4a)/(ab)."),
            ("!c) NE", "Koren vsote ni vsota korenov; (a + b)² = a² + 2ab + b²."),
            ("!d) NE", "Korenska eksponenta se množita: ∛(⁴√a) = ¹²√a.")]),
    naloga("A2", "linearna_funkcija", 4,
           r"Izračunajte, v kateri točki se sekata premici, dani z enačbama \(y = -2x + 7\) in \(x - 2y - 6 = 0\).",
           r"\(P(4, -1)\)",
           [("x − 2(−2x + 7) − 6 = 0", "Vstavimo y iz prve enačbe v drugo."), ("5x − 20 = 0  ⇒  x = 4", ""),
            ("y = −8 + 7 = −1", ""), ("!P(4, −1)", "")]),
    naloga("A3", "ulomki_odstotki", 4,
           r"V posodi je \(0{,}6\ \mathrm{kg}\) raztopine, ki vsebuje \(8\ \%\) soli. Izračunajte količino soli v raztopini. Nika bo v posodo dolila destilirano vodo, tako da se bo količina raztopine v posodi povečala za \(5\ \%\). Izračunajte, koliko odstotkov soli bo v raztopini potem.",
           r"\(0{,}048\ \mathrm{kg}\) soli, \(7{,}6\ \%\)",
           [("!0,08 · 0,6 = 0,048 kg", ""), ("0,6 · 1,05 = 0,63 kg", "Masa raztopine po dolivanju; soli je še vedno enako."),
            ("!0,048/0,63 ≐ 0,076 = 7,6 %", "")]),
    naloga("A4", "kvadratna_funkcija", 4,
           r"Vesna je na list papirja napisala naravno število. Če od kvadrata tega števila odštejemo \(20\), dobimo osemkratnik števila, ki ga je napisala Vesna. Katero naravno število je napisala Vesna?",
           r"Vesna je napisala število \(10\).",
           [("x<sup>2</sup> − 20 = 8x", ""), ("x<sup>2</sup> − 8x − 20 = (x − 10)(x + 2) = 0", ""),
            ("!x = 10", "Število −2 ni naravno. Vesna je napisala število 10.")]),
    naloga("A5", "obsegi_ploscine", 4,
           r"Na sliki je skica pravokotnika z dolžino stranic \(24\ \mathrm{cm}\) in \(9\ \mathrm{cm}\). Vsaka stranica tega pravokotnika je z dvema točkama razdeljena na tri enake dele. Izračunajte ploščino osenčenega dela pravokotnika." + _pravokotnik(),
           r"\(S = 156\ \mathrm{cm}^2\)",
           [("S = 24 · 9 = 216 cm<sup>2</sup>", "Ploščina pravokotnika."),
            ("S<sub>1</sub> = 8 · 3/2 = 12 cm<sup>2</sup>", "Neosenčen trikotnik levo zgoraj ima kateti 24/3 = 8 cm in 9/3 = 3 cm."),
            ("S<sub>2</sub> = 16 · 6/2 = 48 cm<sup>2</sup>", "Neosenčen trikotnik desno spodaj ima kateti 16 cm in 6 cm."),
            ("!S<sub>3</sub> = 216 − 12 − 48 = 156 cm<sup>2</sup>", "")]),
    naloga("A6", "zaporedja_pm", 4,
           r"Dano je zaporedje s splošnim členom \(a_n = n \cdot (-1)^n\). Zapišite prve štiri člene zaporedja. Izračunajte vsoto prvih petih členov zaporedja. Izračunajte vrednost izraza \(2a_4 - a_{99}\).",
           r"\(-1, 2, -3, 4\); \(s_5 = -3\); \(2a_4 - a_{99} = 107\)",
           [("!−1, 2, −3, 4", "Lihi členi so negativni, sodi pozitivni."), ("!−1 + 2 − 3 + 4 − 5 = −3", ""),
            ("a<sub>99</sub> = −99", ""), ("!2 · 4 − (−99) = 107", "")]),
    naloga("A7", "trikotnik_kotne", 4,
           r"Primož in Sonja stojita na večjem travniku, tako da je razdalja med njima \(350\ \mathrm{m}\), in opazujeta balon na vroči zrak, ki leti nad travnikom (med njima). Primož (točka \(P\)) opazuje balon \(B\) pod kotom \(52^\circ\), Sonja (točka \(S\)) pa pod kotom \(34^\circ\). Izračunajte oddaljenost balona od Sonje v trenutku opazovanja."
           + poligon([(20, 150), (260, 150), (103, 44)], [(8, 166, "P"), (262, 166, "S"), (98, 36, "B"), (48, 146, "52°"), (212, 146, "34°"), (130, 166, "350 m")], sirina=290, visina=175),
           r"\(|BS| \doteq 276{,}5\ \mathrm{m}\)",
           [("∠B = 180° − 52° − 34° = 94°", "Vsota kotov v trikotniku."),
            ("|BS|/sin 52° = 350/sin 94°", "Sinusni izrek: stranica BS leži nasproti kota pri P."),
            ("!|BS| = 350 · sin 52°/sin 94° ≐ 276,5 m", "")]),
    naloga("A8", "odvod_pm", 5,
           r"Izračunajte odvode funkcij: \(f_1(x) = \dfrac{1}{x^3}\), \(f_2(x) = \sqrt[3]{x}\), \(f_3(x) = \ln(3x)\), \(f_4(x) = \sin x \cdot e^x\).",
           r"\(f_1'(x) = -3x^{-4}\), \(f_2'(x) = \dfrac{1}{3}x^{-2/3}\), \(f_3'(x) = \dfrac{1}{x}\), \(f_4'(x) = e^x(\cos x + \sin x)\)",
           [("!f<sub>1</sub>′(x) = (x<sup>−3</sup>)′ = −3x<sup>−4</sup>", ""), ("!f<sub>2</sub>′(x) = (x<sup>1/3</sup>)′ = " + U("1", "3") + "x<sup>−2/3</sup>", ""),
            ("!f<sub>3</sub>′(x) = " + U("1", "3x") + " · 3 = " + U("1", "x"), "Odvod sestavljene funkcije."),
            ("!f<sub>4</sub>′(x) = cos x · e<sup>x</sup> + sin x · e<sup>x</sup>", "Odvod produkta.")]),
    naloga("A9", "odvod_pm", 5,
           r"Izračunajte, pod kolikšnim kotom seka graf polinoma \(p(x) = x^3 - 3x^2 + 2x - 6\) abscisno os.",
           r"\(\varphi \doteq 84{,}8^\circ\)",
           [("p(x) = x<sup>2</sup>(x − 3) + 2(x − 3) = (x − 3)(x<sup>2</sup> + 2)", "Razstavljanje v parih; x² + 2 nima realnih ničel."),
            ("x = 3", "Edina ničla."), ("p′(x) = 3x<sup>2</sup> − 6x + 2", ""), ("k = p′(3) = 11", ""), ("!φ = arctan 11 ≐ 84,8°", "")]),
    naloga("A10", "stevila_deljivost", 6,
           r"Miha dela v sadovnjaku, kjer so pravkar kupili traktorsko prikolico z nosilnostjo \(5\ \mathrm{t}\), dolgo \(d = 5040\ \mathrm{mm}\), široko \(\check{s} = 2160\ \mathrm{mm}\) in visoko \(v = 1200\ \mathrm{mm}\). Odločil se je, da bo izdelal enake zaboje za jabolka, ki bodo visoki \(400\ \mathrm{mm}\), dno zaboja pa bo imelo obliko največjega možnega kvadrata, tako da bo dno prikolice mogoče povsem prekriti z izdelanimi zaboji. Izračunajte dolžino stranice dna zaboja. Najmanj koliko zabojev lahko Miha naloži na prikolico, da bo dno prikolice povsem zapolnjeno?",
           r"\(a = 720\ \mathrm{mm}\); najmanj \(21\) zabojev",
           [("5040 = 2<sup>4</sup> · 3<sup>2</sup> · 5 · 7, 2160 = 2<sup>4</sup> · 3<sup>3</sup> · 5", "Stranica kvadrata mora deliti dolžino in širino."),
            ("!a = D(5040, 2160) = 720 mm", "Največji skupni delitelj."),
            ("5040 : 720 = 7, 2160 : 720 = 3", "Po dolžini gre 7 zabojev, po širini 3."), ("!7 · 3 = 21 zabojev", "")]),
    naloga("A11", "eksponentna_logaritemska", 6,
           r"Na sliki je graf eksponentne funkcije \(f(x) = 3^{x + 1} - 1\). Zapišite presečišči grafa funkcije \(f\) z abscisno in ordinatno osjo. Izračunajte presečišče grafov funkcij \(f\) in \(g(x) = \left(\dfrac{1}{3}\right)^{x - 3} - 1\)."
           + mreza((-7.5, 3.5), (-2.5, 9.5), lambda X, Y: krivulja_omejena(X, Y, _f11, -7.5, 1.4, -2.5, 9.5), sirina=280),
           r"\(M(-1, 0)\), \(N(0, 2)\), \(P(1, 8)\)",
           [("!M(−1, 0)", "3^(x + 1) = 1 = 3⁰ ⇒ x = −1."), ("!N(0, 2)", "f(0) = 3 − 1 = 2."),
            ("3<sup>x + 1</sup> = 3<sup>−(x − 3)</sup> = 3<sup>3 − x</sup>", "1/3 = 3⁻¹."), ("x + 1 = 3 − x  ⇒  x = 1", ""),
            ("!P(1, 8)", "f(1) = 9 − 1 = 8.")]),
    naloga("B1", ["linearna_funkcija", "geometrija_ravnine"], 10,
           r"V pravokotnem koordinatnem sistemu sta dani točki \(B(5, 0)\) in \(C(2, 2)\).<br>1.1. Napišite enačbo premice skozi točki \(B\) in \(C\) ter izračunajte presečišče te premice z ordinatno osjo. (5 točk)<br>"
           r"1.2. Točki \(B\) in \(C\) prezrcalite čez ordinatno os v točki \(A\) in \(D\), tako da nastane enakokraki trapez \(ABCD\). Izračunajte obseg in ploščino trapeza \(ABCD\). (5 točk)",
           r"1.1. \(y = -\dfrac{2}{3}x + \dfrac{10}{3}\), \(P\left(0, \dfrac{10}{3}\right)\) &nbsp; 1.2. \(o = 14 + 2\sqrt{13} \doteq 21{,}21\), \(S = 14\)",
           ["## 1.1", ("k = (2 − 0)/(2 − 5) = −" + U("2", "3"), ""), ("0 = −" + U("2", "3") + " · 5 + n  ⇒  n = " + U("10", "3"), ""),
            ("!y = −" + U("2", "3") + "x + " + U("10", "3"), ""), ("!P(0, " + U("10", "3") + ")", ""),
            "## 1.2", ("A(−5, 0), D(−2, 2)", "Zrcaljenje čez os y spremeni predznak abscise."),
            ("@slika", mreza((-6, 6), (-1, 4), lambda X, Y: f'<polygon points="{X(-5)},{Y(0)} {X(5)},{Y(0)} {X(2)},{Y(2)} {X(-2)},{Y(2)}" fill="{MODRA}" fill-opacity="0.2" stroke="{MODRA}"/>'
                                + tocka(X, Y, -5, 0, "A", -4, 14) + tocka(X, Y, 5, 0, "B", -4, 14) + tocka(X, Y, 2, 2, "C") + tocka(X, Y, -2, 2, "D", -14), sirina=300)),
            ("a = |AB| = 10, c = |CD| = 4, b = |BC| = √(9 + 4) = √13", ""),
            ("!o = 10 + 4 + 2√13 ≐ 21,21", ""), ("!S = (10 + 4)/2 · 2 = 14", "Višina trapeza je 2.")]),
    naloga("B2", ["statistika_pm", "kombinatorika_verjetnost"], 10,
           r"V Sloveniji so kategorizirani športniki razvrščeni v 134 športnih panog.<br>2.1. V preglednici je predstavljeno število kategoriziranih športnikov za leto 2019 (prirejeno po OKS-ZŠZ). Izračunajte manjkajoče podatke. (4 točke)"
           + tabela(["Športno področje", "Število športnikov", "Relativna frekvenca"],
                    [["Vodni športi", "795", "0,113"], ["Zimski športi", "", "0,101"], ["Borilni športi in športi z orožjem", "785", "0,112"], ["Športi z žogo", "2438", "0,347"],
                     ["Atletika in gimnastika", "922", "0,131"], ["Športi z loparjem", "", "0,042"], ["Avto-moto športi in letalstvo", "164", "0,023"], ["Kolesarjenje", "", ""],
                     ["Drugi športi", "734", "0,104"], ["Skupaj", "7026", "1"]])
           + r"2.2. Na prireditvi bo sodelovalo \(12\) kategoriziranih športnikov. Ob koncu jih bo \(8\) na voljo za fotografiranje z obiskovalci. Izračunajte, koliko različnih skupin po \(8\) športnikov lahko oblikujejo. Od \(12\) športnikov se trije ukvarjajo z zimskimi športi, štirje s športi z žogo, dva z vodnimi športi in trije s kolesarjenjem. Izračunajte verjetnost, da so vsi štirje športniki, ki se ne bodo fotografirali, z različnih športnih področij. (6 točk)",
           r"2.1. zimski športi \(707\); športi z loparjem \(295\); kolesarjenje \(186\) in \(0{,}027\) &nbsp; 2.2. \(495\) skupin, \(P = \dfrac{72}{495} \doteq 0{,}15\)",
           ["## 2.1", ("!zimski športi: 0,101 · 7026 ≐ 707", "V uradni preglednici je podano število 707, manjka relativna frekvenca 707/7026 ≐ 0,101; mi smo prikazali obratno, rezultat je isti."),
            ("!športi z loparjem: 0,042 · 7026 ≐ 295", ""),
            ("!kolesarjenje: 7026 − (795 + 707 + 785 + 2438 + 922 + 295 + 164 + 734) = 186", ""),
            ("!186/7026 ≐ 0,027", ""),
            "## 2.2", ("!C(12, 8) = 495", "Skupine brez upoštevanja vrstnega reda."),
            ("n = C(12, 4) = 495", "Izbira štirih, ki se ne fotografirajo."),
            ("m = 3 · 4 · 2 · 3 = 72", "Po en športnik iz vsakega od štirih področij."), ("!P = 72/495 ≐ 0,15", "")]),
    naloga("B3", "polinomi_racionalna", 10,
           r"Dani sta funkciji \(f(x) = \dfrac{4}{1 - x^2}\) in \(g(x) = -2x^2\).<br>3.1. Izračunajte začetno vrednost funkcije \(f\). Zapišite enačbi navpičnih asimptot in narišite graf funkcije \(f\). (6 točk)<br>3.2. Izračunajte abscisi presečišč grafov funkcij \(f\) in \(g\). (4 točke)",
           r"3.1. \(f(0) = 4\), \(x = 1\), \(x = -1\) &nbsp; 3.2. \(x_{1,2} = \pm\sqrt{2}\)",
           ["## 3.1", ("!f(0) = 4", ""), ("!x = 1, x = −1", "Ničle imenovalca (števec tam ni nič)."),
            ("@slika", mreza((-4, 4), (-7, 7), lambda X, Y: "".join(krivulja_omejena(X, Y, _fb3, a, b, -7, 7) for a, b in [(-4, -1.01), (-0.99, 0.99), (1.01, 4)])
                                + crta(X, Y, -1, -7, -1, 7, crtkano=True) + crta(X, Y, 1, -7, 1, 7, crtkano=True), sirina=240)),
            "## 3.2", ("4/(1 − x<sup>2</sup>) = −2x<sup>2</sup>  ⇒  4 = −2x<sup>2</sup> + 2x<sup>4</sup>", ""),
            ("x<sup>4</sup> − x<sup>2</sup> − 2 = (x<sup>2</sup> − 2)(x<sup>2</sup> + 1) = 0", "Bikvadratna enačba."), ("!x<sub>1,2</sub> = ±√2", "")]),
]
