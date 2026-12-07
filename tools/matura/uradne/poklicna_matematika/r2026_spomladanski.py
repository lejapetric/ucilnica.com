# Spomladanski rok 2026, poklicna matura, prava pola RIC P261-C101-1-1; rešitve preverjene z navodili P261-C101-1-2.
import math
from lib import U, K, naloga, tabela, mreza, krivulja, tocka, MODRA, RDECA
from slike import trig_graf, krivulja_omejena, crta

LETO, ROK = 2026, "spomladanski"
DATUM = "sobota, 6. junij 2026"
RIC = {"pola": "https://www.ric.si/mma/P261-C101-1-1.pdf/2026100609045866/?m=1791270298",
       "ocenjevanje": "https://www.ric.si/mma/P261-C101-1-2.pdf/2026100609045885/?m=1791270298"}

_p5 = lambda x: -(x + 2) * (x + 1) * (x - 1) ** 2
_f10 = lambda x: (2 * x - 6) / (x + 2)
_pb1 = lambda x: 2 * (x - 1) ** 2 * (x + 1) * (x - 3)


def _g10(X, Y):
    return (crta(X, Y, -2, -9, -2, 9, crtkano=True) + crta(X, Y, -10, 2, 6, 2, crtkano=True)
            + krivulja_omejena(X, Y, _f10, -10, -2.01, -9, 9) + krivulja_omejena(X, Y, _f10, -1.99, 6, -9, 9)
            + tocka(X, Y, 3, 0, "3") + tocka(X, Y, 0, -3, "−3"))


def _gb1(X, Y):
    return krivulja_omejena(X, Y, _pb1, -1.6, 3.4, -12, 8) + tocka(X, Y, -1, 0) + tocka(X, Y, 1, 0) + tocka(X, Y, 3, 0) + tocka(X, Y, 0, -6, "−6")


NALOGE = [
    naloga("A1", "realna_stevila_koreni", 4,
           r"Števila \(\dfrac{7}{5}\), \(7^{-1}\), \(\dfrac{0}{7}\) in \(7^{1 - 2\cdot 0{,}15}\) zapišite v decimalnem zapisu in jih nato uredite po velikosti od najmanjšega do največjega.",
           r"\(\dfrac{7}{5} = 1{,}4\), \(7^{-1} \doteq 0{,}143\), \(\dfrac{0}{7} = 0\), \(7^{0{,}7} \doteq 3{,}905\); \(\dfrac{0}{7} < 7^{-1} < \dfrac{7}{5} < 7^{1-2\cdot0{,}15}\)",
           [("7/5 = 1,4", "Ulomek je deljenje: 7 : 5."),
            ("7<sup>−1</sup> = 1/7 ≐ 0,143", "Negativni eksponent pomeni obratno vrednost."),
            ("0/7 = 0", "Ničla, deljena z neničelnim številom, je 0."),
            ("7<sup>1 − 0,3</sup> = 7<sup>0,7</sup> ≐ 3,905", "Najprej izračunamo eksponent, nato potenco z računalom."),
            ("!0 < 0,143 < 1,4 < 3,905", "Decimalna števila primerjamo po velikosti.")]),
    naloga("A2", "stevila_deljivost", 4,
           r"Izračunajte največje trimestno naravno število, ki da pri deljenju s \(17\) ostanek \(7\).",
           r"\(993\)",
           [("a = 17k + 7", "Osnovni izrek o deljenju: deljenec = delitelj · količnik + ostanek."),
            ("17k + 7 ≤ 999  ⇒  k ≤ 58,2", "Število mora biti trimestno."),
            ("k = 58", "Vzamemo največje celo število k."),
            ("!a = 17 · 58 + 7 = 993", "")]),
    naloga("A3", "obsegi_ploscine", 4,
           r"Kvadratu s stranico dolžine \(a = 6\ \mathrm{cm}\) je včrtan krog. Izračunajte obseg kvadrata ter obseg in ploščino kroga.",
           r"\(o_1 = 24\ \mathrm{cm}\), \(o_2 = 6\pi\ \mathrm{cm} \doteq 18{,}85\ \mathrm{cm}\), \(S = 9\pi\ \mathrm{cm}^2 \doteq 28{,}27\ \mathrm{cm}^2\)",
           [("!o<sub>1</sub> = 4a = 24 cm", "Obseg kvadrata."),
            ("r = a/2 = 3 cm", "Premer včrtanega kroga je enak stranici kvadrata."),
            ("!o<sub>2</sub> = 2πr = 6π cm ≐ 18,85 cm", ""),
            ("!S = πr<sup>2</sup> = 9π cm<sup>2</sup> ≐ 28,27 cm<sup>2</sup>", "")]),
    naloga("A4", "kvadratna_funkcija", 4,
           r"Zapišite kvadratno funkcijo \(f(x) = 4x^2 + 4x - 3\) v temenski obliki.",
           r"\(f(x) = 4\left(x + \dfrac{1}{2}\right)^2 - 4\)",
           [("p = −b/(2a) = −4/8 = −" + U("1", "2"), "Abscisa temena."),
            ("D = b<sup>2</sup> − 4ac = 16 + 48 = 64", "Diskriminanta."),
            ("q = −D/(4a) = −64/16 = −4", "Ordinata temena."),
            ("!f(x) = 4(x + " + U("1", "2") + ")<sup>2</sup> − 4", "Temenska oblika f(x) = a(x − p)² + q.")]),
    naloga("A5", "polinomi_racionalna", 4,
           r"Na sliki je graf polinomske funkcije \(p(x) = a_4x^4 + a_3x^3 + a_2x^2 + a_1x + a_0\), pri čemer so \(a_0, \ldots, a_4 \in \mathbb{R}\) in \(a_4 \neq 0\). "
           r"Graf seka abscisno os v točkah \(x = -2\) in \(x = -1\), v točki \(x = 1\) se je dotika, ordinatno os seka v \(-2\)."
           + mreza((-3.5, 3.5), (-4.5, 3.5), lambda X, Y: krivulja(X, Y, _p5, -2.45, 1.75), sirina=300)
           + r"V prazna mesta vstavite ustrezne znake \(=, >, <\): \(a_4 \ \square\ 0\), \(a_0 \ \square\ 0\), \(p'(1) \ \square\ 0\). Zapišite interval, na katerem je \(p(x) > 0\).",
           r"\(a_4 < 0\), \(a_0 < 0\), \(p'(1) = 0\), \(x \in (-2, -1)\)",
           [("!a<sub>4</sub> < 0", "Na obeh koncih gre graf navzdol, zato je vodilni koeficient negativen."),
            ("!a<sub>0</sub> < 0", "a₀ = p(0) je začetna vrednost; graf seka os y pod izhodiščem."),
            ("!p′(1) = 0", "V x = 1 ima graf lokalni ekstrem (dotika se osi x), tangenta je vodoravna."),
            ("!x ∈ (−2, −1)", "Graf je nad osjo x le med ničlama −2 in −1.")]),
    naloga("A6", "izrazi_potence", 4,
           r"Poenostavite izraze in izberite pravilno rešitev." + tabela(["Izraz", "Rešitve"], [
               [r"\(a^2 \cdot a^4 : a^{-2}\)", r"\(a^4\), \(a^8\) (rešen primer), \(a^{-3}\)"],
               [r"\((2x - 1)^2\)", r"\(4x^2 - 2x + 1\), \(4x^2 + 1\), \(4x^2 - 4x + 1\)"],
               [r"\(\sqrt{x \cdot \sqrt[3]{y^2}}\)", r"\(\sqrt[6]{x^3y^2}\), \(\sqrt[3]{xy^2}\), \(\sqrt[6]{xy^2}\)"],
               [r"\(\dfrac{\sin 2x}{\sin x}\)", r"\(2\), \(2\cos x\), \(\sin x\)"],
               [r"\(2(x - 3) - (x + 1)\)", r"\(x - 5\), \(x - 2\), \(x - 7\)"]]),
           r"\(4x^2 - 4x + 1\), \(\sqrt[6]{x^3y^2}\), \(2\cos x\), \(x - 7\)",
           [("!(2x − 1)<sup>2</sup> = 4x<sup>2</sup> − 4x + 1", "Kvadrat razlike (a − b)² = a² − 2ab + b²."),
            ("√(x · y<sup>2/3</sup>) = x<sup>1/2</sup> y<sup>1/3</sup> = x<sup>3/6</sup> y<sup>2/6</sup>", "Korene zapišemo s potencami z ulomljenimi eksponenti."),
            ("!= <sup>6</sup>√(x<sup>3</sup>y<sup>2</sup>)", ""),
            ("!sin 2x / sin x = 2 sin x cos x / sin x = 2 cos x", "Sinus dvojnega kota."),
            ("!2x − 6 − x − 1 = x − 7", "Odpravimo oklepaja; pazimo na minus pred drugim.")]),
    naloga("A7", "kotne_funkcije_pm", 4,
           r"Narišite graf funkcije \(f(x) = \sin x\) na intervalu \([-2\pi, 2\pi]\) in izračunajte natančno vrednost funkcije \(f\) za \(x = -\dfrac{3\pi}{4}\).",
           r"graf sinusoide, \(f\left(-\dfrac{3\pi}{4}\right) = -\dfrac{\sqrt{2}}{2}\)",
           [("@slika", trig_graf([(math.sin, MODRA)], (-4, 4), (-2, 2))),
            (None, "Ničle so v kπ, maksimum 1 v π/2 + 2kπ, minimum −1 v −π/2 + 2kπ."),
            ("sin(−3π/4) = −sin(3π/4) = −sin(π/4)", "Sinus je liha funkcija; sin(π − x) = sin x."),
            ("!f(−3π/4) = −√2/2", "")]),
    naloga("A8", "ulomki_odstotki", 5,
           r"Trije prijatelji, Andrej, Janez in Matevž, so na tekmovanju prejeli denarno nagrado. Nagrado so si razdelili v razmerju \(5 : 6 : 9\). Andrej je prejel najmanj, Matevž pa največ denarja. Matevž je prejel \(216\) EUR več kot Andrej. Andrej in Janez sta skupaj prejela \(594\) EUR. Kolikšna je bila vrednost celotne nagrade?",
           r"Vrednost celotne nagrade je bila \(1080\) EUR.",
           [("a = 5t, j = 6t, m = 9t", "Razmerje zapišemo z enim neznanim deležem t."),
            ("9t = 5t + 216  ⇒  t = 54", "Matevž ima 216 EUR več kot Andrej (preverimo: 5t + 6t = 594 da tudi t = 54)."),
            ("a = 270 EUR, j = 324 EUR, m = 486 EUR", ""),
            ("!270 + 324 + 486 = 1080 EUR", "Vrednost celotne nagrade je bila 1080 EUR.")]),
    naloga("A9", "povrsine_prostornine", 5,
           r"Dolžina osnovnega roba pravilne štiristrane prizme je \(17\ \mathrm{cm}\), vsota dolžin vseh robov te prizme je \(228\ \mathrm{cm}\). Izračunajte ploščino plašča pravilne štiristrane prizme.",
           r"\(S_{pl} = 1564\ \mathrm{cm}^2\)",
           [("8a + 4v = 228", "Prizma ima 8 osnovnih robov (dve kvadratni osnovni ploskvi) in 4 stranske robove dolžine v."),
            ("136 + 4v = 228  ⇒  v = 23 cm", ""),
            ("!S<sub>pl</sub> = 4av = 4 · 17 · 23 = 1564 cm<sup>2</sup>", "Plašč sestavljajo štirje skladni pravokotniki a × v.")]),
    naloga("A10", "polinomi_racionalna", 6,
           r"Zapišite ničlo, pol in začetno vrednost funkcije \(f(x) = \dfrac{2x - 6}{x + 2}\), zapišite enačbo vodoravne asimptote grafa funkcije \(f\) ter narišite graf funkcije \(f\).",
           r"ničla \(x = 3\), pol \(x = -2\), \(f(0) = -3\), asimptota \(y = 2\)",
           [("!2x − 6 = 0  ⇒  x = 3", "Ničla: števec je nič."),
            ("!x + 2 = 0  ⇒  x = −2", "Pol: imenovalec je nič."),
            ("!f(0) = −6/2 = −3", "Začetna vrednost."),
            ("!y = 2/1 = 2", "Števec in imenovalec sta iste stopnje: asimptota je količnik vodilnih koeficientov."),
            ("@slika", mreza((-10, 6), (-9, 9), _g10, sirina=320))]),
    naloga("A11", "trikotnik_kotne", 6,
           r"V paralelogramu \(ABCD\) sta dani dolžini stranic \(|AB| = a = 7\ \mathrm{cm}\) in \(|AD| = b = 4\ \mathrm{cm}\), kot pri oglišču \(A\) pa je velik \(60^\circ\). Narišite skico paralelograma \(ABCD\). Izračunajte ploščino paralelograma \(ABCD\), velikost kota pri oglišču \(B\) in dolžino diagonale \(|AC| = e\).",
           r"\(S \doteq 24{,}25\ \mathrm{cm}^2\), \(\beta = 120^\circ\), \(e = \sqrt{93}\ \mathrm{cm} \doteq 9{,}64\ \mathrm{cm}\)",
           [("!S = ab sin α = 7 · 4 · sin 60° ≐ 24,25 cm<sup>2</sup>", "Ploščina paralelograma."),
            ("!β = 180° − 60° = 120°", "Sosednja kota paralelograma sta suplementarna."),
            ("e<sup>2</sup> = a<sup>2</sup> + b<sup>2</sup> − 2ab cos β = 49 + 16 + 28 = 93", "Kosinusni izrek v trikotniku ABC; cos 120° = −1/2."),
            ("!e = √93 cm ≐ 9,64 cm", "")]),
    naloga("B1", "polinomi_racionalna", 10,
           r"Dana je polinomska funkcija \(p(x) = 2(x - 1)^2(x + 1)(x - 3)\).<br>1.1. Izpišite ničle in začetno vrednost funkcije \(p\) ter narišite graf funkcije \(p\). (4 točke)<br>"
           r"1.2. Dana polinomska funkcija ima v splošni obliki predpis \(p(x) = 2x^4 - 8x^3 + 4x^2 + 8x - 6\). Izračunajte odvod funkcije \(p\) in zapišite enačbo tangente na graf funkcije \(p\) v točki \(T(2, y_0)\). (6 točk)",
           r"1.1. \(x_{1,2} = 1\) (dvojna), \(x_3 = -1\), \(x_4 = 3\), \(p(0) = -6\) &nbsp; 1.2. \(p'(x) = 8x^3 - 24x^2 + 8x + 8\), \(y = -8x + 10\)",
           ["## 1.1",
            ("!x<sub>1,2</sub> = 1, x<sub>3</sub> = −1, x<sub>4</sub> = 3", "Ničle preberemo iz faktorjev; 1 je dvojna ničla (graf se osi dotakne)."),
            ("!p(0) = 2 · 1 · 1 · (−3) = −6", ""),
            ("@slika", mreza((-2, 4), (-12, 8), _gb1, sirina=280, korak=1)),
            "## 1.2",
            ("!p′(x) = 8x<sup>3</sup> − 24x<sup>2</sup> + 8x + 8", "Odvajamo člen za členom: (xⁿ)′ = nxⁿ⁻¹."),
            ("k = p′(2) = 64 − 96 + 16 + 8 = −8", "Smerni koeficient tangente je odvod v točki dotika."),
            ("y<sub>0</sub> = p(2) = 2 · 1 · 3 · (−1) = −6", ""),
            ("−6 = −8 · 2 + n  ⇒  n = 10", "Točka T(2, −6) leži na tangenti y = kx + n."),
            ("!y = −8x + 10", "")]),
    naloga("B2", ["statistika_pm", "kombinatorika_verjetnost"], 10,
           r"Učitelj matematike je pred pisanjem testa med dijaki izvedel anketo o številu rešenih nalog. Podatke je razdelil v pet frekvenčnih razredov in jih predstavil v preglednici, pri tem pa je namenoma izpustil nekaj podatkov."
           + tabela(["Razred", "Število rešenih nalog", "Število dijakov", "Relativna frekvenca", "Sredina razreda"],
                    [["1.", "0–4", "12", "", ""], ["2.", "5–9", "", "", ""], ["3.", "10–14", "15", "0,25", ""], ["4.", "15–19", "9", "", "17"], ["5.", "20–24", "6", "", ""]])
           + r"2.1. Izračunajte število vseh dijakov, dopolnite preglednico in iz grupiranih podatkov izračunajte povprečno število rešenih nalog. (7 točk)<br>"
           r"2.2. Učitelj bo hkrati vprašal tri dijake. Izračunajte verjetnost, da bo vprašal tri dijake, ki so rešili deset ali več nalog. (3 točke)",
           r"2.1. \(N = 60\), \(\bar{x} = 10{,}25\) &nbsp; 2.2. \(P = \dfrac{7}{59} \doteq 0{,}12\)",
           ["## 2.1",
            ("15 dijakov = 25 % = 1/4 vseh", "Relativna frekvenca 3. razreda."),
            ("!N = 4 · 15 = 60", ""),
            ("f<sub>2</sub> = 60 − 12 − 15 − 9 − 6 = 18", "Manjkajoče število dijakov 2. razreda."),
            ("@slika", tabela(["Razred", "Število dijakov", "Relativna frekvenca", "Sredina razreda"],
                              [["0–4", "12", "0,2", "2"], ["5–9", "18", "0,3", "7"], ["10–14", "15", "0,25", "12"], ["15–19", "9", "0,15", "17"], ["20–24", "6", "0,1", "22"]])),
            (None, "Relativna frekvenca je f/N, sredina razreda pa povprečje mej (npr. (0 + 4)/2 = 2)."),
            ("x̄ = (12 · 2 + 18 · 7 + 15 · 12 + 9 · 17 + 6 · 22)/60 = 615/60", "Povprečje grupiranih podatkov s sredinami razredov."),
            ("!x̄ = 10,25", ""),
            "## 2.2",
            ("n = C(60, 3) = 34 220", "Vse izbire treh dijakov izmed 60 (vrstni red ni pomemben)."),
            ("m = C(30, 3) = 4060", "Deset ali več nalog je rešilo 15 + 9 + 6 = 30 dijakov."),
            ("!P = 4060/34 220 = 7/59 ≐ 0,12", "")]),
    naloga("B3", ["eksponentna_logaritemska", "zaporedja_pm"], 10,
           r"Gašper je na listke zapisal tri enačbe: \(\log_2 x = 6\), \(2x(3x - 2) + 13 = 13\) in \(5 \cdot 4^{x - 5} = 20\).<br>3.1. Rešite enačbe, ki jih je Gašper zapisal na listke. (6 točk)<br>"
           r"3.2. Gašper je števila z desne strani enačb zapisal od najmanjšega do največjega: \(6, 13, 20\). Ugotovil je, da so zapisana števila prvi trije členi neskončnega aritmetičnega zaporedja. Zapišite splošni člen in izračunajte vsoto prvih \(140\) členov tega zaporedja. (4 točke)",
           r"3.1. \(x = 64\); \(x = 0\) ali \(x = \dfrac{2}{3}\); \(x = 6\) &nbsp; 3.2. \(a_n = 7n - 1\), \(S_{140} = 68\,950\)",
           ["## 3.1",
            ("2<sup>6</sup> = x", "Definicija logaritma."),
            ("!x = 64", ""),
            ("6x<sup>2</sup> − 4x = 0  ⇒  2x(3x − 2) = 0", "Odštejemo 13 in izpostavimo."),
            ("!x = 0 ali x = 2/3", ""),
            ("4<sup>x − 5</sup> = 4 = 4<sup>1</sup>", "Delimo s 5 in zapišemo z isto osnovo."),
            ("!x − 5 = 1  ⇒  x = 6", ""),
            "## 3.2",
            ("d = 13 − 6 = 7", "Diferenca."),
            ("!a<sub>n</sub> = 6 + (n − 1) · 7 = 7n − 1", ""),
            ("!S<sub>140</sub> = 140/2 · (2 · 6 + 139 · 7) = 70 · 985 = 68 950", "Vsota prvih n členov aritmetičnega zaporedja.")]),
]
