# Spomladanski rok 2023, poklicna matura, prava pola RIC P231-C101-1-1; rešitve po navodilih P231-C101-1-3.
from pm_slike import krozni
from lib import U, naloga, tabela, mreza, krivulja, tocka, svg, MODRA, RDECA
from slike import krivulja_omejena, crta, poligon

LETO, ROK = 2023, "spomladanski"
DATUM = "sobota, 3. junij 2023"
RIC = {"pola": "https://www.ric.si/mma/P231-C101-1-1.pdf/20231010112520/?m=1696929920",
       "ocenjevanje": "https://www.ric.si/mma/P231-C101-1-3.pdf/20231010112530/?m=1696929930"}


def _premice():
    t = lambda x, y, s, it=True: f'<text x="{x}" y="{y}" font-size="12" {"font-style=\"italic\"" if it else ""} fill="currentColor">{s}</text>'
    L = lambda x1, y1, x2, y2: f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="currentColor" stroke-width="1.3"/>'
    d = [L(130, 10, 130, 255), L(190, 10, 190, 255), L(20, 50, 340, 50), L(78.6, 251, 277.9, 13.8),
         t(115, 22, "p"), t(196, 22, "q"), t(60, 44, "r"), t(290, 30, "p ∥ q", False), t(290, 48, "p ⊥ r", False),
         t(134, 172, "40°", False), t(116, 222, "α"), t(176, 70, "β"), t(230, 66, "γ"), t(197, 140, "δ")]
    return svg(360, 260, "".join(d), "Vzporedni premici p in q, premica r je pravokotna na p, poševna premica seka p pod kotom 40°.")


_odp = [("Embalaža", 301889), ("Ločeno zbrane frakcije", 301990), ("Odpadki z vrtov in parkov", 100905), ("Drugi komunalni odpadki", 347383)]

NALOGE = [
    naloga("A1", "ulomki_odstotki", 4,
           r"Brez uporabe računala izračunajte vrednost izraza \(\left(\dfrac{1}{2} + \dfrac{4}{3}\right)^{-1} - \left|-\dfrac{1}{2}\right|\).",
           r"\(\dfrac{1}{22}\)",
           [(U("1", "2") + " + " + U("4", "3") + " = " + U("11", "6"), ""), ("(" + U("11", "6") + ")<sup>−1</sup> = " + U("6", "11"), ""),
            ("|−" + U("1", "2") + "| = " + U("1", "2"), ""), ("!" + U("6", "11") + " − " + U("1", "2") + " = " + U("12 − 11", "22") + " = " + U("1", "22"), "")]),
    naloga("A2", "geometrija_ravnine", 4,
           r"Zapišite velikost kotov \(\alpha\), \(\beta\), \(\gamma\) in \(\delta\), označenih na sliki (\(p \parallel q\), \(p \perp r\))." + _premice(),
           r"\(\alpha = 40^\circ\), \(\beta = 90^\circ\), \(\gamma = 50^\circ\), \(\delta = 140^\circ\)",
           [("!α = 40°", "Sovršna kota."), ("!β = 90°", "q ∥ p in p ⊥ r, zato q ⊥ r."),
            ("!γ = 90° − 40° = 50°", "Poševnica oklepa s p kot 40°, s premico r, ki je pravokotna na p, pa 90° − 40° = 50°."),
            ("!δ = 180° − 40° = 140°", "Sokot kota 40° ob premici q.")]),
    naloga("A3", "ulomki_odstotki", 4,
           r"Testiranja okuženosti z virusom ZYX se je udeležilo \(6425\) ljudi. Pri \(28\ \%\) testiranih je bil test pozitiven, pri preostalih negativen. Test je bil napačno pozitiven v \(8\) primerih, napačno negativen pa v enem primeru. Koliko ljudi je bilo okuženih?",
           r"\(1792\)",
           [("0,28 · 6425 = 1799", "Pozitivni testi."), ("1799 − 8 = 1791", "Okuženi med pozitivnimi."),
            ("!1791 + 1 = 1792", "Dodamo okuženega z negativnim testom.")]),
    naloga("A4", "linearna_funkcija", 4,
           r"Rešite neenačbo \(\dfrac{2x - 1}{3} - 1 \ge \dfrac{x + 8}{4}\) in rešitev zapišite z intervalom.",
           r"\(x \in [8, \infty)\)",
           [("4(2x − 1) − 12 ≥ 3(x + 8)", "Pomnožimo z 12."), ("8x − 16 ≥ 3x + 24", ""), ("5x ≥ 40  ⇒  x ≥ 8", ""), ("!x ∈ [8, ∞)", "")]),
    naloga("A5", "trikotnik_kotne", 4,
           r"V pravokotnem trikotniku \(ABC\) s hipotenuzo \(c\) je \(b = 12{,}8\ \mathrm{cm}\) in \(\alpha = 13^\circ 42'\). Izračunajte dolžini preostalih dveh stranic.",
           r"\(a \doteq 3{,}1\ \mathrm{cm}\), \(c \doteq 13{,}2\ \mathrm{cm}\)",
           [("tan α = a/b", "a je nasprotna, b priležna kateta kota α."), ("!a = 12,8 · tan 13° 42′ ≐ 3,1 cm", ""),
            ("cos α = b/c", ""), ("!c = 12,8 / cos 13° 42′ ≐ 13,2 cm", "")]),
    naloga("A6", "stevila_deljivost", 4,
           r"Izračunajte največji skupni delitelj števil \(1476\), \(2173\) in \(3977\).",
           r"\(41\)",
           [("1476 = 2<sup>2</sup> · 3<sup>2</sup> · 41", ""), ("2173 = 41 · 53", ""), ("3977 = 41 · 97", ""), ("!D = 41", "")]),
    naloga("A7", "kombinatorika_verjetnost", 4,
           r"Ključavnica za kolo ima štirimestno kodo; na vsakem mestu je lahko katera koli števka od \(0\) do \(9\). Nika je kolo zaklenila s kodo, ki ima na prvem in četrtem mestu enaki števki. Izračunajte verjetnost, da Nikino kodo uganemo s prvim poskusom.",
           r"\(P = \dfrac{1}{1000}\)",
           [("n = 10 · 10 · 10 · 1 = 1000", "Četrta števka je določena s prvo."), ("m = 1", ""), ("!P = " + U("1", "1000"), "")]),
    naloga("A8", "statistika_pm", 5,
           r"V preglednici je količina komunalnih odpadkov v tonah v letih 2019 in 2020 (vir: SURS). Za koliko odstotkov se je skupna količina leta 2020 zmanjšala glede na 2019? Narišite krožni diagram deležev posameznih vrst odpadkov v letu 2020."
           + tabela(["", "2019", "2020"], [["Skupaj", "1098485", "1052167"], ["Embalaža (vključno z ločeno zbrano)", "318125", "301889"],
                                         ["Ločeno zbrane frakcije", "321802", "301990"], ["Odpadki z vrtov in iz parkov", "97436", "100905"], ["Drugi komunalni odpadki", "361122", "347383"]]),
           r"za približno \(4{,}2\ \%\); koti \(103{,}3^\circ\), \(103{,}3^\circ\), \(34{,}5^\circ\), \(118{,}9^\circ\)",
           [("1098485 − 1052167 = 46318", ""), ("!46318 / 1098485 ≐ 0,042 = 4,2 %", ""),
            ("28,69 %, 28,70 %, 9,59 %, 33,02 %", "Deleži v letu 2020 (delimo s 1052167)."),
            ("103,3°, 103,3°, 34,5°, 118,9°", "Delež · 360°."), ("@slika", krozni(_odp))]),
    naloga("A9", "povrsine_prostornine", 5,
           r"Izračunajte površino kvadra, ki ima dolžine robov v razmerju \(3 : 2 : 5\) in prostornino \(1920\ \mathrm{cm}^3\).",
           r"\(P = 992\ \mathrm{cm}^2\)",
           [("a = 3t, b = 2t, c = 5t", ""), ("30t<sup>3</sup> = 1920  ⇒  t<sup>3</sup> = 64  ⇒  t = 4", ""),
            ("a = 12 cm, b = 8 cm, c = 20 cm", ""), ("!P = 2(96 + 240 + 160) = 992 cm<sup>2</sup>", "")]),
    naloga("A10", "eksponentna_logaritemska", 6,
           r"Rešite enačbo \(2\log_2 x - \log_2 3x^2 + \log_2 x = 1\).",
           r"\(x = 6\)",
           [("log<sub>2</sub> " + U("x² · x", "3x²") + " = 1", "Pravila za logaritme (x > 0)."), ("log<sub>2</sub> " + U("x", "3") + " = 1", ""),
            (U("x", "3") + " = 2", ""), ("!x = 6", "")]),
    naloga("A11", "kvadratna_funkcija", 6,
           r"Dani sta parabola \(p\colon y = (x - 3)^2\) in premica \(q\colon y - 2 = 0\). Narišite ju in natančno izračunajte abscisi njunih presečišč.",
           r"\(x_1 = 3 + \sqrt{2}\), \(x_2 = 3 - \sqrt{2}\)",
           [("@slika", mreza((-1.5, 7.5), (-1.5, 6.5), lambda X, Y: krivulja_omejena(X, Y, lambda x: (x - 3) ** 2, -1.5, 7.5, -1.5, 6.5)
                             + crta(X, Y, -1.5, 2, 7.5, 2, barva=RDECA), sirina=280)),
            ("(x − 3)<sup>2</sup> = 2", ""), ("x − 3 = ±√2", ""), ("!x<sub>1</sub> = 3 + √2, x<sub>2</sub> = 3 − √2", "")]),
    naloga("B1", ["polinomi_racionalna", "odvod_pm"], 10,
           r"Dana je funkcija \(f(x) = \dfrac{x^2 - 1}{4x^2 - 1}\).<br>1.1. Za vsako lastnost izberite pravilno izjavo A ali B. Ničli: A \(x_{1,2} = 1\), B \(x_1 = 1, x_2 = -1\). Pola: A \(x_{1,2} = \dfrac{1}{4}\), B \(x_1 = -\dfrac{1}{2}, x_2 = \dfrac{1}{2}\). Začetna vrednost: A \(f(0) = 1\), B \(f(0) = -1\). Vodoravna asimptota: A \(y = 1\), B \(y = \dfrac{1}{4}\). (4 točke)<br>1.2. Izračunajte odvod funkcije \(f\) in z njim utemeljite, ali \(f\) v \(x = 1\) narašča ali pada. (6 točk)",
           r"1.1. B, B, A, B &nbsp; 1.2. \(f'(x) = \dfrac{6x}{(4x^2 - 1)^2}\), \(f'(1) = \dfrac{2}{3} > 0\): narašča",
           ["## 1.1", ("!ničli: B", "x² − 1 = 0 ⇒ x = ±1."), ("!pola: B", "4x² − 1 = 0 ⇒ x = ±1/2."),
            ("!začetna vrednost: A", "f(0) = −1/(−1) = 1."), ("!asimptota: B", "Razmerje vodilnih koeficientov 1/4."),
            "## 1.2", ("f′(x) = " + U("2x(4x² − 1) − (x² − 1) · 8x", "(4x² − 1)²"), "Odvod kvocienta."),
            ("!f′(x) = " + U("6x", "(4x² − 1)²"), ""), ("f′(1) = " + U("6", "9") + " = " + U("2", "3"), ""),
            ("!Funkcija v x = 1 narašča.", "f′(1) > 0.")]),
    naloga("B2", "zaporedja_pm", 10,
           r"Trikotnik \(ABC\) ima obseg \(222\ \mathrm{cm}\), njegova najkrajša stranica je dolga \(54\ \mathrm{cm}\).<br>2.1. Izračunajte dolžine stranic, če tvorijo geometrijsko zaporedje. (6 točk)<br>2.2. Trikotnik \(A'B'C'\) z obsegom \(555\ \mathrm{cm}\) je podoben trikotniku \(ABC\). Izračunajte dolžino njegove najkrajše stranice. (4 točke)",
           r"2.1. \(54\ \mathrm{cm}\), \(72\ \mathrm{cm}\), \(96\ \mathrm{cm}\) &nbsp; 2.2. \(135\ \mathrm{cm}\)",
           ["## 2.1", ("54 + 54q + 54q<sup>2</sup> = 222", ""), ("54q<sup>2</sup> + 54q − 168 = 0  ⇒  9q<sup>2</sup> + 9q − 28 = 0", "Delimo s 6."),
            ("q<sub>1</sub> = " + U("4", "3") + ", q<sub>2</sub> = −" + U("7", "3"), "Dolžine so pozitivne, zato q = 4/3."),
            ("!54 cm, 72 cm, 96 cm", ""),
            "## 2.2", ("k = 555/222 = " + U("5", "2"), "Razmerje obsegov je koeficient podobnosti."), ("!54 · " + U("5", "2") + " = 135 cm", "")]),
    naloga("B3", ["linearna_funkcija", "obsegi_ploscine"], 10,
           r"V koordinatnem sistemu je narisana daljica \(AB\)."
           + mreza((-4.5, 4.5), (-5.5, 5.5), lambda X, Y: crta(X, Y, 0, 4, -2, 1, barva=MODRA) + tocka(X, Y, 0, 4, "A") + tocka(X, Y, -2, 1, "B"), sirina=220)
           + r"3.1. Zapišite koordinati točk \(A\) in \(B\). Izračunajte dolžino daljice \(AB\) in koordinati njenega razpolovišča. (6 točk)<br>3.2. Točki \(A\) in \(B\) prezrcalite čez abscisno os v \(A'\) in \(B'\), da nastane trapez \(A'ABB'\). Izračunajte ploščino trapeza. (4 točke)",
           r"3.1. \(A(0, 4)\), \(B(-2, 1)\), \(|AB| = \sqrt{13} \doteq 3{,}61\), \(R\left(-1, \dfrac{5}{2}\right)\) &nbsp; 3.2. \(S = 10\)",
           ["## 3.1", ("!A(0, 4), B(−2, 1)", ""), ("!|AB| = √((−2)<sup>2</sup> + (−3)<sup>2</sup>) = √13 ≐ 3,61", ""),
            ("!R(−1, " + U("5", "2") + ")", "Povprečje koordinat."),
            "## 3.2", ("A′(0, −4), B′(−2, −1)", "Zrcaljenje čez os x spremeni predznak ordinate."),
            ("@slika", mreza((-4.5, 4.5), (-5.5, 5.5), lambda X, Y: f'<polygon points="{X(0)},{Y(4)} {X(-2)},{Y(1)} {X(-2)},{Y(-1)} {X(0)},{Y(-4)}" fill="{MODRA}" fill-opacity="0.2" stroke="currentColor"/>'
                             + tocka(X, Y, 0, 4, "A") + tocka(X, Y, -2, 1, "B") + tocka(X, Y, -2, -1, "B′") + tocka(X, Y, 0, -4, "A′"), sirina=220)),
            ("a = |A′A| = 8, c = |B′B| = 2, v = 2", "Osnovnici sta navpični, višina je razdalja med njima."),
            ("!S = " + U("8 + 2", "2") + " · 2 = 10", "")]),
]
