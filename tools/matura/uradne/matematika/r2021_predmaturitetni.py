# Predmaturitetni preizkus 2021 (8. marec 2021), prave pole RIC: M210-401-1-1, M210-401-1-2 (osnovna), M210-402-1-1, M210-402-1-2 (višja)
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M210-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, MEJA, BINOM, SISTEM, naloga, tabela, mreza, krivulja, tocka, svg, MODRA, RDECA
from slike import krivulja_omejena, crta, kot_lok

LETO, ROK = 2021, "predmaturitetni"
RIC = {
    "osnovna1": "https://www.ric.si/mma/m210-401-1-1-pdf/2021033016281003/?m=1617114490",
    "osnovna2": "https://www.ric.si/mma/m210-401-1-2-pdf/2021033016281077/?m=1617114490",
    "visja1": "https://www.ric.si/mma/m210-402-1-1-pdf/2021033016281087/?m=1617114490",
    "visja2": "https://www.ric.si/mma/m210-402-1-2-pdf/2021033016281034/?m=1617114490",
    "ocenjevanje": "https://www.ric.si/mma/m210-401-1-3-pdf/2021033016281060/?m=1617114490",
}
FUN = "/views/matematika/snov/funkcije/"
S3 = K("3")


def _t(x, y, s, size=12, italic=True, anchor="start"):
    st = ' font-style="italic"' if italic else ""
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}"{st} text-anchor="{anchor}" fill="currentColor">{s}</text>'


# =================================================================== IZPITNA POLA 1 (brez računala)
p1a1 = naloga(
    "A1", "algebrski_izrazi_enacbe_neenacbe", 2,
    r"Rešite enačbo \(|x - 1| = 2\).",
    r"\(x_1 = -1\), \(x_2 = 3\)",
    [
        ("x − 1 = 2  ali  x − 1 = −2", ""),
        ("!x<sub>1</sub> = −1,  x<sub>2</sub> = 3", ""),
    ],
)

p1a2 = naloga(
    "A2", "mnozice", 3,
    r"Naj bo \(A = \{1, 2, \sqrt{4}, \ln(\mathrm{e})\}\). V spodnji preglednici obkrožite DA, če je trditev resnična (pravilna), in NE, če je trditev neresnična (nepravilna). Glejte rešeni primer v prvi vrstici."
    + tabela(["Trditev", "Resničnost trditve"], [[r"\(-2 \in A\)", "NE"], [r"\(A \subseteq \mathbb{N}\)", ""], [r"Moč množice \(A\) je 2.", ""], [r"\(A \cap (0, 2] = A\)", ""]]),
    r"DA, DA, DA",
    [
        ("A = {1, 2}", K("4") + " = 2 in ln e = 1 sta že v množici; elementa se ne ponavljata."),
        ("!A ⊆ ℕ: DA", ""),
        ("!m(A) = 2: DA", ""),
        ("!A ∩ (0, 2] = A: DA", "Oba elementa ležita v intervalu (0, 2]."),
    ],
)

p1a3 = naloga(
    "A3", "vektorji_ravnina_prostor", 2,
    r"Dana sta vektorja \(\vec{a} = (3, 4, x)\) in \(\vec{b} = (-2, 1, 7)\). Izračunajte realno število \(x\) tako, da bo \(\vec{a} \cdot \vec{b} = 20\).",
    r"\(x = \dfrac{22}{7}\)",
    [
        ("−6 + 4 + 7x = 20", "Skalarni produkt v koordinatah."),
        ("!x = " + U("22", "7"), ""),
    ],
)

p1a4 = naloga(
    "A4", "funkcije", 3,
    r"Rešite enačbo \(\cos x = -1\).",
    r"\(x = \pi + 2k\pi,\ k \in \mathbb{Z}\)",
    [
        ("!x = π + 2kπ,  k ∈ ℤ", "Na enotski krožnici je kosinus −1 le v točki (−1, 0)."),
    ],
    snov=FUN + "kotne_razlaga.html",
)

p1a5 = naloga(
    "A5", "zaporedja_vrste", 2,
    r"Izračunajte limito zaporedja s splošnim členom \(a_n = \dfrac{3n - 1}{2n + 5}\).",
    r"\(\dfrac{3}{2}\)",
    [
        ("a<sub>n</sub> = " + U("3 − 1/n", "2 + 5/n"), "Števec in imenovalec delimo z n."),
        ("!lim a<sub>n</sub> = " + U("3", "2"), "1/n in 5/n gresta proti 0."),
    ],
)

p1a6 = naloga(
    "A6", "funkcije", 2,
    r"Naj bo \(f(x) = 1 + x\) in \(g(x) = x^2 + 2\). Izračunajte \(f(g(1))\) in \((g \circ f)(1)\).",
    r"\(f(g(1)) = 4\), \((g \circ f)(1) = 6\)",
    [
        ("!f(g(1)) = f(3) = 4", ""),
        ("!(g ∘ f)(1) = g(f(1)) = g(2) = 6", ""),
    ],
)

p1a7 = naloga(
    "A7", "integralski_racun", 3,
    r"Izračunajte nedoločeni integral funkcije s predpisom \(f(x) = -x^3 + \sin x + \mathrm{e}^x\).",
    r"\(-\dfrac{x^4}{4} - \cos x + \mathrm{e}^x + C\)",
    [
        ("!" + INT("", "") + " f(x) dx = −" + U("x<sup>4</sup>", "4") + " − cos x + e<sup>x</sup> + C", "Integriramo vsak člen posebej."),
    ],
)

p1a8 = naloga(
    "A8", "algebrski_izrazi_enacbe_neenacbe", 3,
    r"Trije kosci v treh urah pokosijo tretjino travnika. Koliko travnika pokosi pet koscev v petih urah?",
    r"\(\dfrac{25}{27}\) travnika",
    [
        ("1 kosec v 1 uri: " + U("1", "3 · 3 · 3") + " = " + U("1", "27"), "Delo je sorazmerno s številom koscev in s časom."),
        ("!5 · 5 · " + U("1", "27") + " = " + U("25", "27"), "To je približno 92,6 % travnika."),
    ],
)

p1b1 = naloga(
    "B1", "funkcije", 6,
    r"Naj bo \(n\) realno število in \(f\colon \mathbb{R} \to \mathbb{R}\) funkcija s predpisom \(f(x) = -2x + n\). Če je \(n = -5\), izračunajte \(f(-7)\) in ničlo funkcije \(f\). "
    r"Izračunajte \(n\), če je \(f(3) = 5\). Izračunajte \(n\), če je \(f^{-1}(2) = 4\), pri čemer je \(f^{-1}\) inverzna funkcija funkcije \(f\).",
    r"\(f(-7) = 9\), ničla \(x = -\dfrac{5}{2}\); \(n = 11\); \(n = 10\)",
    [
        ("!f(−7) = 14 − 5 = 9", "n = −5."),
        ("!−2x − 5 = 0  ⇒  x = −" + U("5", "2"), ""),
        ("−6 + n = 5", ""),
        ("!n = 11", ""),
        ("f<sup>−1</sup>(2) = 4  ⇔  f(4) = 2", "Inverzna funkcija zamenja vlogi x in y."),
        ("!−8 + n = 2  ⇒  n = 10", ""),
    ],
    snov=FUN + "linearna_razlaga.html",
)

p1b2 = naloga(
    "B2", "stoznice", 7,
    r"Dana je krožnica z enačbo \(x^2 + y^2 - 24x + 6y + 128 = 0\). Izračunajte središče \(S\) in polmer \(r\) dane krožnice. Koliko je dolga najdaljša tetiva dane krožnice? "
    r"Na krožnici narišemo točki \(A\) in \(B\), ki sta ena od druge oddaljeni za 5 enot. Koliko stopinj meri ostri kot \(\angle ASB\)?",
    r"\(S(12, -3)\), \(r = 5\); najdaljša tetiva 10; \(\angle ASB = 60°\)",
    [
        ("(x − 12)<sup>2</sup> + (y + 3)<sup>2</sup> = 144 + 9 − 128 = 25", "Dopolnimo do popolnih kvadratov."),
        ("!S(12, −3),  r = 5", ""),
        ("!2r = 10", "Najdaljša tetiva je premer."),
        ("|SA| = |SB| = |AB| = 5", "Trikotnik ASB je enakostraničen."),
        ("!∠ASB = 60°", ""),
    ],
)


def _p1b3(X, Y, resitev=False):
    g = lambda x: 28 / (6 * x - 7)
    s = (crta(X, Y, 7 / 6, -5, 7 / 6, 6, "currentColor", crtkano=True)
         + krivulja(X, Y, lambda x: x + 1, -5, 5, RDECA) + krivulja_omejena(X, Y, g, -5, 5, -5, 6)
         + tocka(X, Y, -7 / 3, -4 / 3, "A", -14, 14) + tocka(X, Y, 2.5, 3.5, "B", 6, 4)
         + f'<text x="{X(4.3):.1f}" y="{Y(4.6):.1f}" font-size="13" font-style="italic" fill="{RDECA}">f</text>'
         + f'<text x="{X(4.3):.1f}" y="{Y(1.6):.1f}" font-size="13" font-style="italic" fill="{MODRA}">g</text>')
    if resitev:
        s += (crta(X, Y, -7 / 3, -4 / 3, -7 / 3, 0, RDECA, crtkano=True, debelina=2)
              + crta(X, Y, 7 / 6, 3.5, 2.5, 3.5, RDECA, crtkano=True, debelina=2))
    return s


p1b3 = naloga(
    "B3", "funkcije", 8,
    r"V ravnini, opremljeni s koordinatnim sistemom, sta narisana grafa funkcij \(f\) in \(g\) s predpisoma \(f(x) = x + 1\) in \(g(x) = \dfrac{28}{6x - 7}\) ter njuni presečišči \(A\) in \(B\)."
    + mreza((-5, 5), (-5, 6), _p1b3, sirina=280)
    + r"Izračunajte koordinate točk \(A\) in \(B\). Koordinate zapišite v obliki okrajšanih ulomkov. Koliko je presečišče \(A\) oddaljeno od vodoravne asimptote grafa funkcije \(g\)? "
    r"Koliko je presečišče \(B\) oddaljeno od navpične asimptote grafa funkcije \(g\)?",
    r"\(A\left(-\dfrac{7}{3}, -\dfrac{4}{3}\right)\), \(B\left(\dfrac{5}{2}, \dfrac{7}{2}\right)\); obe razdalji sta \(\dfrac{4}{3}\).",
    [
        ("(x + 1)(6x − 7) = 28", "Izenačimo predpisa."),
        ("6x<sup>2</sup> − x − 35 = 0", ""),
        ("x = " + U("1 ± 29", "12") + "  ⇒  x<sub>1</sub> = −" + U("7", "3") + ",  x<sub>2</sub> = " + U("5", "2"), "D = 1 + 840 = 841 = 29²."),
        ("!A(−" + U("7", "3") + ", −" + U("4", "3") + "),  B(" + U("5", "2") + ", " + U("7", "2") + ")", "y = x + 1."),
        ("y = 0", "Vodoravna asimptota racionalne funkcije g (stopnja števca je manjša od stopnje imenovalca)."),
        ("!d(A) = " + U("4", "3"), "Razdalja od osi x je absolutna vrednost ordinate."),
        ("x = " + U("7", "6"), "Navpična asimptota je pri ničli imenovalca."),
        ("!d(B) = " + U("5", "2") + " − " + U("7", "6") + " = " + U("4", "3"), ""),
        ("@slika", mreza((-5, 5), (-5, 6), lambda X, Y: _p1b3(X, Y, True), sirina=280)),
    ],
    snov=FUN + "racionalna_razlaga.html",
)

p1b4 = naloga(
    "B4", "stevilske_mnozice", 7,
    r"Naj bo \(w = 2 - 5\mathrm{i}\) kompleksno število. Izračunajte vsoto \(v = \mathrm{Im}\,w + \mathrm{Re}\,w\) in produkt \(p = \mathrm{Im}\,w \cdot \mathrm{Re}\,w\). "
    r"Izračunajte kompleksno število \(z\), za katero velja: \(4\,\mathrm{Re}\,z + 3\,\mathrm{Im}\,z = 1\) in \(5\,\mathrm{Re}\,z - 6\,\mathrm{Im}\,z = \dfrac{9}{2}\).",
    r"\(v = -3\), \(p = -10\); \(z = \dfrac{1}{2} - \dfrac{1}{3}\mathrm{i}\)",
    [
        ("Re w = 2,  Im w = −5", "Imaginarni del je realno število (brez i)."),
        ("!v = −3,  p = −10", ""),
        (SISTEM("4x + 3y = 1", "5x − 6y = " + U("9", "2")), "z = x + iy."),
        ("13x = " + U("13", "2") + "  ⇒  x = " + U("1", "2") + ",  y = −" + U("1", "3"), "Prvo enačbo pomnožimo z 2 in enačbi seštejemo."),
        ("!z = " + U("1", "2") + " − " + U("1", "3") + "i", ""),
    ],
)

p1b5 = naloga(
    "B5", "integralski_racun", 6,
    r"Za funkcijo \(f\colon \mathbb{R} \to \mathbb{R}\) velja, da je \(f(1) = 1\) in \(f'(x) = 2x - 1\) za vsak \(x \in \mathbb{R}\). Zapišite predpis funkcije \(f\).",
    r"\(f(x) = x^2 - x + 1\)",
    [
        ("f(x) = " + INT("", "") + " (2x − 1) dx = x<sup>2</sup> − x + C", ""),
        ("f(1) = C = 1", ""),
        ("!f(x) = x<sup>2</sup> − x + 1", ""),
    ],
)

p1b6 = naloga(
    "B6", "geometrijski_liki_telesa", 6,
    r"Imamo dve prazni cisterni, ki imata obliko valja in stojita na osnovnih ploskvah. Prva cisterna ima obliko pokončnega valja s polmerom 3 dm. Vanjo nalijemo 120 litrov jabolčnega soka in jo tako napolnimo do dveh tretjin. "
    r"Izračunajte višino cisterne. Rezultat zaokrožite na desetinko decimetra. Druga cisterna ima obliko enakostraničnega valja (osni presek je kvadrat). Vanjo nalijemo 120 litrov jabolčnega soka in jo tako napolnimo do vrha. "
    r"Izračunajte polmer cisterne. Rezultat zaokrožite na desetinko decimetra.",
    r"\(v \approx 6{,}4\ \mathrm{dm}\); \(r \approx 2{,}7\ \mathrm{dm}\)",
    [
        ("V = " + U("3", "2") + " · 120 = 180 dm<sup>3</sup>", "120 ℓ = 120 dm³ sta dve tretjini prostornine."),
        ("!v = " + U("180", "9π") + " ≈ 6,4 dm", "V = πr²v."),
        ("v = 2r  ⇒  V = 2πr<sup>3</sup> = 120", "Enakostranični valj: višina je enaka premeru."),
        ("!r = " + K(U("60", "π"), 3) + " ≈ 2,7 dm", ""),
    ],
)

vr1c1 = naloga(
    "C1", "funkcije", 11,
    r"Dana je funkcija \(f\colon \mathbb{R} \to \mathbb{R}\) s predpisom \(f(x) = \sin x + \sqrt{3}\cos x\)."
    r"<br>1.1. Izračunajte vse ničle, stacionarne točke ter minimalno in maksimalno vrednost funkcije \(f\). (6 točk)"
    r"<br>1.2. Dokažite, da je \(f(x) = 2 \cdot \sin\left(x + \dfrac{\pi}{3}\right)\) za vsak \(x \in \mathbb{R}\). (2 točki)"
    r"<br>1.3. Izračunajte realno število \(a \in \left(0, \dfrac{2\pi}{3}\right)\), tako da bo ploščina območja med grafom funkcije \(f\), abscisno osjo ter premicama \(x = 0\) in \(x = a\) enaka \(\sqrt{2} + 1\). (3 točke)",
    r"1.1. ničle \(x = -\dfrac{\pi}{3} + k\pi\), stacionarne točke \(x = \dfrac{\pi}{6} + k\pi\), \(k \in \mathbb{Z}\); maksimum 2, minimum \(-2\) &nbsp; 1.3. \(a = \dfrac{5\pi}{12}\)",
    [
        "## 1.1",
        ("sin x + " + S3 + " cos x = 0  ⇒  tan x = −" + S3, "Delimo s cos x (cos x = 0 ni rešitev)."),
        ("!x = −" + U("π", "3") + " + kπ,  k ∈ ℤ", ""),
        ("f′(x) = cos x − " + S3 + " sin x = 0  ⇒  tan x = " + U("1", S3), ""),
        ("!x = " + U("π", "6") + " + kπ,  k ∈ ℤ", ""),
        ("!f<sub>max</sub> = f(" + U("π", "6") + ") = " + U("1", "2") + " + " + U("3", "2") + " = 2,  f<sub>min</sub> = −2", "V stacionarnih točkah izmenično max in min."),
        "## 1.2",
        ("2 sin(x + " + U("π", "3") + ") = 2(sin x cos " + U("π", "3") + " + cos x sin " + U("π", "3") + ")", "Adicijski izrek."),
        ("!= 2(" + U("1", "2") + " sin x + " + U(S3, "2") + " cos x) = sin x + " + S3 + " cos x", ""),
        "## 1.3",
        (INT("a", "0") + " 2 sin(x + " + U("π", "3") + ") dx = −2 cos(x + " + U("π", "3") + ")" + MEJA("a", "0") + " = 1 − 2 cos(a + " + U("π", "3") + ")", "Na (0, 2π/3) je f pozitivna, zato je ploščina enaka integralu."),
        ("1 − 2 cos(a + " + U("π", "3") + ") = " + K("2") + " + 1  ⇒  cos(a + " + U("π", "3") + ") = −" + U(K("2"), "2"), ""),
        ("a + " + U("π", "3") + " = " + U("3π", "4"), "a + π/3 leži v (π/3, π)."),
        ("!a = " + U("5π", "12"), ""),
    ],
    snov=FUN + "kotne_razlaga.html",
)

vr1c2 = naloga(
    "C2", "vektorji_ravnina_prostor", 9,
    r"V prostoru \(\mathbb{R}^3\) so dane točke \(A(\sqrt{5}, 0, 0)\), \(B(0, 2, 0)\) in \(C(0, 0, \sqrt{11})\). Točka \(O(0, 0, 0)\) je izhodišče koordinatnega sistema."
    r"<br>2.1. Izračunajte dolžine stranic trikotnika \(\triangle ABC\). (2 točki)"
    r"<br>2.2. Izračunajte ploščino trikotnika \(\triangle ABC\). (4 točke)"
    r"<br>2.3. Točke \(O\), \(A\), \(B\) in \(C\) so oglišča tristrane piramide. Površina te piramide je sestavljena iz treh pravokotnih trikotnikov in trikotnika \(\triangle ABC\). "
    r"Dokažite, da je vsota kvadratov ploščin vseh treh pravokotnih trikotnikov enaka kvadratu ploščine trikotnika \(\triangle ABC\). (3 točke)",
    r"2.1. \(|AB| = 3\), \(|AC| = 4\), \(|BC| = \sqrt{15}\) &nbsp; 2.2. \(S = \dfrac{\sqrt{119}}{2}\)",
    [
        "## 2.1",
        ("!|AB| = " + K("5 + 4") + " = 3,  |AC| = " + K("5 + 11") + " = 4,  |BC| = " + K("4 + 11") + " = " + K("15"), "Razdalja med točkama v prostoru."),
        "## 2.2",
        ("cos α = " + U("9 + 16 − 15", "2 · 3 · 4") + " = " + U("5", "12"), "Kosinusni izrek za kot pri A (lahko tudi Heronov obrazec)."),
        ("sin α = " + K("1 − " + U("25", "144")) + " = " + U(K("119"), "12"), ""),
        ("!S = " + U("1", "2") + " · 3 · 4 · " + U(K("119"), "12") + " = " + U(K("119"), "2"), ""),
        "## 2.3",
        ("S<sub>OAB</sub> = " + U(K("5") + " · 2", "2") + " = " + K("5") + ",  S<sub>OBC</sub> = " + U("2" + K("11"), "2") + " = " + K("11") + ",  S<sub>OAC</sub> = " + U(K("55"), "2"), "Robovi pri O so pravokotni, zato so to pravokotni trikotniki s katetama na oseh."),
        ("5 + 11 + " + U("55", "4") + " = " + U("119", "4"), "Vsota kvadratov ploščin."),
        ("!S<sub>ABC</sub><sup>2</sup> = " + U("119", "4"), "Enako, kar smo želeli dokazati."),
    ],
)

# =================================================================== IZPITNA POLA 2 (z računalom)
p2a1 = naloga(
    "A1", "funkcije", 2,
    r"Dana je kvadratna funkcija \(f\) s predpisom \(f(x) = \dfrac{1}{2}(x - 2)^2 - 8\). Zapišite teme.",
    r"\(T(2, -8)\)",
    [("!T(2, −8)", "Temenska oblika f(x) = a(x − p)² + q ima teme T(p, q).")],
    snov=FUN + "kvadratna_razlaga.html",
)

p2a2 = naloga(
    "A2", "funkcije", 3,
    r"Izračunajte kot, ki ga premica z enačbo \(2x - 3y - 6 = 0\) oklepa z abscisno osjo. Rezultat zaokrožite na stotinko stopinje.",
    r"\(\varphi \approx 33{,}69°\)",
    [
        ("y = " + U("2", "3") + "x − 2,  k = " + U("2", "3"), ""),
        ("!tan φ = " + U("2", "3") + "  ⇒  φ ≈ 33,69°", "Smerni koeficient je tangens naklonskega kota."),
    ],
    snov=FUN + "linearna_razlaga.html",
)

p2a3 = naloga(
    "A3", "geometrijski_liki_telesa", 2,
    r"Piramida s prostornino \(100\ \mathrm{cm}^3\) ima za osnovno ploskev kvadrat z osnovnico dolžine 10 cm. Izračunajte višino piramide.",
    r"\(v = 3\ \mathrm{cm}\)",
    [
        (U("1", "3") + " · 10<sup>2</sup> · v = 100", "V = a²v/3."),
        ("!v = 3 cm", ""),
    ],
)

p2a4 = naloga(
    "A4", "funkcije", 2,
    r"Dana je eksponentna funkcija \(f\) s predpisom \(f(x) = a^x\). Izračunajte osnovo \(a > 0\), če vemo, da je \(f\left(-\dfrac{2}{3}\right) = 0{,}25\).",
    r"\(a = 8\)",
    [
        ("a<sup>−2/3</sup> = " + U("1", "4") + "  ⇒  a<sup>2/3</sup> = 4", ""),
        ("!a = 4<sup>3/2</sup> = 8", ""),
    ],
    snov=FUN + "eksponentna_razlaga.html",
)

p2a5 = naloga(
    "A5", "funkcije", 3,
    r"Zapišite polinom \(p\) z vodilnim koeficientom 2 in enostavnimi ničlami \(x_1 = 1\), \(x_2 = 2\) in \(x_3 = 3\). Izračunajte \(p(4)\). "
    r"(Opomba RIC: v besedilu je pomotoma izpadel podatek, da gre za polinom 3. stopnje.)",
    r"\(p(x) = 2(x - 1)(x - 2)(x - 3)\), \(p(4) = 12\)",
    [
        ("!p(x) = 2(x − 1)(x − 2)(x − 3)", "Ničelna oblika polinoma."),
        ("!p(4) = 2 · 3 · 2 · 1 = 12", ""),
    ],
    snov=FUN + "polinomska_razlaga.html",
)


def _trikotnika():
    A, B, C = (20, 150), (130, 150), (95, 20)
    D, E, F = (200, 150), (282, 150), (253, 72)
    d = [f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]}" fill="none" stroke="currentColor" stroke-width="1.5"/>',
         f'<polygon points="{D[0]},{D[1]} {E[0]},{E[1]} {F[0]},{F[1]}" fill="none" stroke="currentColor" stroke-width="1.5"/>',
         kot_lok(A, B, C, 18), kot_lok(B, C, A, 18), kot_lok(D, E, F, 16), kot_lok(F, D, E, 16),
         _t(A[0] - 12, A[1] + 4, "A"), _t(B[0] + 4, B[1] + 4, "B"), _t(C[0] - 4, C[1] - 6, "C"),
         _t(D[0] - 14, D[1] + 4, "D"), _t(E[0] + 4, E[1] + 4, "E"), _t(F[0] - 4, F[1] - 6, "F"),
         _t(A[0] + 20, A[1] - 4, "57°", 11, False), _t(B[0] - 42, B[1] - 4, "68°", 11, False),
         _t(D[0] + 18, D[1] - 4, "57°", 11, False), _t(F[0] - 12, F[1] + 30, "55°", 11, False),
         _t((D[0] + E[0]) / 2, D[1] + 16, "3 cm", 11, False, "middle")]
    return svg(300, 172, "".join(d), "Trikotnika ABC in DEF")


p2a6 = naloga(
    "A6", "geometrijski_liki_telesa", 2,
    r"Na sliki sta narisana trikotnika \(ABC\) in \(DEF\) z označenimi velikostmi nekaterih dolžin stranic in nekaterih notranjih kotov. Trikotnik \(ABC\) je večji od trikotnika \(DEF\), razmerje njunih ploščin je enako \(\dfrac{16}{9}\). "
    r"Izračunajte dolžino stranice \(AB\)." + _trikotnika(),
    r"\(|AB| = 4\ \mathrm{cm}\)",
    [
        ("γ = 180° − 57° − 68° = 55°,  ∠E = 180° − 57° − 55° = 68°", "Trikotnika imata enake kote, zato sta podobna; AB ustreza DE."),
        ("k = " + K(U("16", "9")) + " = " + U("4", "3"), "Ploščini sta v razmerju k²."),
        ("!|AB| = " + U("4", "3") + " · 3 = 4 cm", ""),
    ],
)


def _trapez():
    D, C, B, A = (40, 20), (210, 20), (210, 150), (40, 75)
    d = [f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]} {D[0]},{D[1]}" fill="none" stroke="currentColor" stroke-width="1.5"/>',
         f'<polyline points="{D[0]},{D[1] + 7} {D[0] + 7},{D[1] + 7} {D[0] + 7},{D[1]}" fill="none" stroke="currentColor"/>',
         f'<polyline points="{C[0] - 7},{C[1]} {C[0] - 7},{C[1] + 7} {C[0]},{C[1] + 7}" fill="none" stroke="currentColor"/>',
         _t(D[0] - 14, D[1] + 2, "D"), _t(C[0] + 4, C[1] + 2, "C"), _t(B[0] + 4, B[1] + 6, "B"), _t(A[0] - 14, A[1] + 4, "A"),
         _t(125, 14, "a", 12, True, "middle"), _t(D[0] - 12, 50, "b"), _t(C[0] + 6, 90, "c")]
    return svg(240, 165, "".join(d), "Pravokotni trapez")


p2a7 = naloga(
    "A7", "geometrijski_liki_telesa", 3,
    r"S pomočjo \(a\), \(b\) in \(c\) izrazite obseg in ploščino trapeza na sliki." + _trapez(),
    r"\(o = a + b + c + \sqrt{a^2 + (c - b)^2}\), \(S = \dfrac{(b + c)\,a}{2}\)",
    [
        ("|AB| = " + K("a<sup>2</sup> + (c − b)<sup>2</sup>"), "Pitagorov izrek v pravokotnem trikotniku s katetama a in c − b."),
        ("!o = a + b + c + " + K("a<sup>2</sup> + (c − b)<sup>2</sup>"), ""),
        ("!S = " + U("b + c", "2") + " · a", "Vzporedni osnovnici sta b in c, višina je a."),
    ],
)

p2a8 = naloga(
    "A8", "zaporedja_vrste", 3,
    r"Števila \(x - 4\), \(x + 3\) in \(2x + 6\) so trije zaporedni členi geometrijskega zaporedja. Izračunajte realno število \(x\).",
    r"\(x = 11\)",
    [
        ("(x + 3)<sup>2</sup> = (x − 4)(2x + 6) = 2(x − 4)(x + 3)", "Kvadrat srednjega člena je produkt sosednjih."),
        ("x + 3 = 2(x − 4)", "Delimo z x + 3 (pri x = −3 bi bila drugi in tretji člen 0, kar ni geometrijsko zaporedje)."),
        ("!x = 11", "Členi 7, 14, 28."),
    ],
)

p2b1 = naloga(
    "B1", "stevilske_mnozice", 8,
    r"Za poljubni naravni števili \(m\) in \(n\) označimo z \(D(m, n)\) največji skupni delitelj teh dveh števil in z \(v(m, n)\) njun najmanjši skupni večkratnik. Razcepite števila 45, 48 in 60 na prafaktorje. "
    r"Izračunajte \(\left(\dfrac{D(45, 48)}{D(48, 60)} - \dfrac{D(11, 23)}{v(4, 10)}\right) \cdot v(5, 20)\).",
    r"\(45 = 3^2 \cdot 5\), \(48 = 2^4 \cdot 3\), \(60 = 2^2 \cdot 3 \cdot 5\); vrednost izraza je 4.",
    [
        ("!45 = 3<sup>2</sup> · 5,  48 = 2<sup>4</sup> · 3,  60 = 2<sup>2</sup> · 3 · 5", ""),
        ("D(45, 48) = 3,  D(48, 60) = 12,  D(11, 23) = 1", "Skupni prafaktorji z najmanjšimi potencami; 11 in 23 sta praštevili."),
        ("v(4, 10) = 20,  v(5, 20) = 20", ""),
        ("(" + U("3", "12") + " − " + U("1", "20") + ") · 20 = 5 − 1", ""),
        ("!= 4", ""),
    ],
)

p2b2 = naloga(
    "B2", "algebrski_izrazi_enacbe_neenacbe", 5,
    r"Poraba avtomobila je 6 litrov goriva na 100 kilometrov, kombi pa z litrom goriva prevozi 12 kilometrov. Koliko več goriva od avtomobila je porabil kombi, če sta obe vozili prevozili po 350 kilometrov? Rezultat zaokrožite na tisočine litra.",
    r"Kombi je porabil približno 8,167 litra več.",
    [
        ("avto: 3,5 · 6 = 21 ℓ", "350 km je 3,5-krat po 100 km."),
        ("kombi: " + U("350", "12") + " ≈ 29,167 ℓ", ""),
        ("!29,167 − 21 ≈ 8,167 ℓ", ""),
    ],
)

p2b3 = naloga(
    "B3", "zaporedja_vrste", 6,
    r"V aritmetičnem zaporedju je drugi člen enak 39, peti pa 30. Izračunajte diferenco, prvi člen in 37. člen danega zaporedja. Izračunajte vsoto prvih 50 členov danega zaporedja.",
    r"\(d = -3\), \(a_1 = 42\), \(a_{37} = -66\), \(s_{50} = -1575\)",
    [
        ("3d = a<sub>5</sub> − a<sub>2</sub> = −9", ""),
        ("!d = −3,  a<sub>1</sub> = 42", ""),
        ("!a<sub>37</sub> = 42 + 36 · (−3) = −66", ""),
        ("!s<sub>50</sub> = " + U("50", "2") + "(84 + 49 · (−3)) = 25 · (−63) = −1575", ""),
    ],
)

p2b4 = naloga(
    "B4", "verjetnostni_racun", 8,
    r"V razredu z 28 učenci je 12 deklet in 16 fantov. Trem fantom je ime Anže. Učitelj bo za spraševanje naključno izbral enega od učencev (dekle ali fanta) tega razreda. Izračunajte verjetnost dogodka \(A\), da bo naključno vprašanemu ime Anže. "
    r"Učitelj bo za spraševanje naključno izbral dva od fantov tega razreda. Izračunajte verjetnost dogodka \(B\), da bo natanko enemu ime Anže. "
    r"Učitelj bo za spraševanje naključno izbral tri učence tega razreda. Izračunajte verjetnost dogodka \(C\), da bosta v naključno izbrani trojki zastopana oba spola.",
    r"\(P(A) = \dfrac{3}{28} \approx 0{,}1071\), \(P(B) = \dfrac{13}{40} = 0{,}325\), \(P(C) = \dfrac{16}{21} \approx 0{,}7619\)",
    [
        ("!P(A) = " + U("3", "28") + " ≈ 0,1071", ""),
        ("!P(B) = " + U("3 · 13", BINOM("16", "2")) + " = " + U("39", "120") + " = " + U("13", "40"), "Enega izmed treh Anžetov in enega izmed 13 drugih fantov."),
        ("P(C′) = " + U(BINOM("12", "3") + " + " + BINOM("16", "3"), BINOM("28", "3")) + " = " + U("220 + 560", "3276") + " = " + U("5", "21"), "Nasprotni dogodek: vsi trije istega spola."),
        ("!P(C) = 1 − " + U("5", "21") + " = " + U("16", "21") + " ≈ 0,7619", ""),
    ],
)

p2b5 = naloga(
    "B5", "geometrijski_liki_telesa", 5,
    r"V trikotniku \(ABC\) je dolžina stranice \(AB\) enaka \(c = |AB| = 2\) cm, dolžina stranice \(AC\) je enaka \(b = |AC| = \sqrt{2}\) cm in velikost kota \(\angle ABC\) je enaka \(\beta = 30°\). "
    r"Izračunajte dolžino stranice \(BC\). Zapišite obe rešitvi. Rezultat zaokrožite na stotinko centimetra.",
    r"\(a_1 = \sqrt{3} + 1 \approx 2{,}73\) cm, \(a_2 = \sqrt{3} - 1 \approx 0{,}73\) cm",
    [
        ("b<sup>2</sup> = a<sup>2</sup> + c<sup>2</sup> − 2ac cos β", "Kosinusni izrek za kot β."),
        ("2 = a<sup>2</sup> + 4 − 2" + S3 + " a  ⇒  a<sup>2</sup> − 2" + S3 + " a + 2 = 0", "cos 30° = √3/2."),
        ("!a = " + S3 + " ± 1:  a<sub>1</sub> ≈ 2,73 cm,  a<sub>2</sub> ≈ 0,73 cm", "Dve rešitvi: kot pri C je lahko 45° ali 135°."),
    ],
)


def _p2b6(X, Y):
    return (crta(X, Y, -4, -2, 3, -2, RDECA, crtkano=True)
            + krivulja_omejena(X, Y, lambda x: 4 ** x - 2, -4, 2, -3, 5)
            + tocka(X, Y, 0.5, 0, "½", 6, -6) + tocka(X, Y, 0, -1, "−1", 5, 12)
            + f'<text x="{X(-3.9):.1f}" y="{Y(-2.4):.1f}" font-size="11" fill="{RDECA}">y = −2</text>')


p2b6 = naloga(
    "B6", "funkcije", 8,
    r"Dana je funkcija \(f\colon \mathbb{R} \to \mathbb{R}\) s predpisom \(f(x) = 4^x - 2\). Izračunajte ničlo in začetno vrednost funkcije \(f\), zapišite enačbo vodoravne asimptote grafa funkcije \(f\) in graf narišite. "
    r"Izračunajte, pod kolikšnim kotom graf funkcije \(f\) seka abscisno os. Kot zaokrožite na minuto.",
    r"ničla \(x = \dfrac{1}{2}\), \(f(0) = -1\), asimptota \(y = -2\); \(\alpha \approx 70°10'\)",
    [
        ("!4<sup>x</sup> = 2  ⇒  x = " + U("1", "2"), ""),
        ("!f(0) = 1 − 2 = −1,  asimptota y = −2", ""),
        ("@slika", mreza((-4, 3), (-3, 5), _p2b6, sirina=240)),
        ("f′(x) = 4<sup>x</sup> ln 4,  f′(" + U("1", "2") + ") = 2 ln 4", "Smerni koeficient tangente v ničli."),
        ("!tan α = 2 ln 4  ⇒  α ≈ 70°10′", ""),
    ],
    snov=FUN + "eksponentna_razlaga.html",
)

vr2c1 = naloga(
    "C1", "stevilske_mnozice", 10,
    r"Rešite naslednje naloge."
    r"<br>1.1. Z Evklidovim algoritmom poiščite največji skupni delitelj števil \(a = 27839\) in \(b = 58685\). (2 točki)"
    r"<br>1.2. Naj bo \(n\) poljubno naravno število. Koliko deliteljev ima število \(c = 24^{n+2} \cdot 6^{n-1}\) v množici naravnih števil? (3 točke)"
    r"<br>1.3. Izračunajte \(S = \displaystyle\sum_{i=1}^{n} (2i - 1)\). Rezultat dokažite z matematično indukcijo. (5 točk)",
    r"1.1. \(D(a, b) = 97\) &nbsp; 1.2. \((4n + 6)(2n + 2)\) &nbsp; 1.3. \(S = n^2\)",
    [
        "## 1.1",
        ("58685 = 2 · 27839 + 3007", "Večje število delimo z manjšim, nato delitelj z ostankom."),
        ("27839 = 9 · 3007 + 776", ""),
        ("3007 = 3 · 776 + 679", ""),
        ("776 = 1 · 679 + 97", ""),
        ("679 = 7 · 97 + 0", ""),
        ("!D(a, b) = 97", "Zadnji neničelni ostanek."),
        "## 1.2",
        ("c = (2<sup>3</sup> · 3)<sup>n+2</sup> (2 · 3)<sup>n−1</sup> = 2<sup>4n+5</sup> · 3<sup>2n+1</sup>", "Razcep na prafaktorje."),
        ("!(4n + 6)(2n + 2) deliteljev", "Število deliteljev je produkt (eksponent + 1)."),
        "## 1.3",
        ("!S = 1 + 3 + … + (2n − 1) = n<sup>2</sup>", "Vsota aritmetičnega zaporedja: n/2 · (1 + 2n − 1)."),
        ("n = 1: 1 = 1<sup>2</sup>", "Baza indukcije."),
        ("Σ<sub>i=1</sub><sup>n+1</sup> (2i − 1) = n<sup>2</sup> + 2n + 1 = (n + 1)<sup>2</sup>", "Indukcijski korak: uporabimo predpostavko za n in prištejemo (n + 1)-vi člen."),
    ],
)

vr2c2 = naloga(
    "C2", "verjetnostni_racun", 10,
    r"Dana je množica premic \(M = \{p;\ p\) ima enačbo \(y = kx + n,\ k \in \mathbb{Z},\ n \in \mathbb{Z},\ |k| \le 3,\ |n| \le 3\}\)."
    r"<br>2.1. Iz množice \(M\) naključno izberemo eno premico. Izračunajte verjetnosti dogodkov: \(A\) – izbrana premica seka abscisno os v natanko eni točki \(T(-1, 0)\); "
    r"\(B\) – naklonski kot izbrane premice je \(\arctan 2\); \(C\) – izbrana premica in koordinatni osi omejujejo trikotnik s ploščino \(S = 2\). (6 točk)"
    r"<br>2.2. Iz množice \(M\) naključno izberemo eno premico. Ta poskus ponovimo dvanajstkrat. Izračunajte verjetnost dogodka \(E\) – natanko osemkrat smo izbrali premico, ki je vzporedna simetrali sodih kvadrantov. (4 točke)",
    r"2.1. \(P(A) = \dfrac{6}{49}\), \(P(B) = \dfrac{1}{7}\), \(P(C) = \dfrac{4}{49}\) &nbsp; 2.2. \(P(E) = \dbinom{12}{8}\dfrac{6^4}{7^{12}} \approx 0{,}00004635\)",
    [
        ("|M| = 7 · 7 = 49", "k in n izbiramo med −3, …, 3."),
        "## 2.1",
        ("0 = −k + n  ⇒  n = k ≠ 0", "Premica gre skozi (−1, 0) in ni os x (k ≠ 0)."),
        ("!P(A) = " + U("6", "49"), ""),
        ("!k = 2:  P(B) = " + U("7", "49") + " = " + U("1", "7"), "Smerni koeficient je tangens naklonskega kota; n je poljuben."),
        ("S = " + U("1", "2") + " · |n| · " + U("|n|", "|k|") + " = " + U("n<sup>2</sup>", "2|k|") + " = 2  ⇒  n<sup>2</sup> = 4|k|", "Odseka na oseh sta n in −n/k."),
        ("|n| = 2, |k| = 1", "Druge možnosti z |k|, |n| ≤ 3 ni: 4 premice."),
        ("!P(C) = " + U("4", "49"), ""),
        "## 2.2",
        ("p = " + U("7", "49") + " = " + U("1", "7"), "Vzporedne simetrali sodih kvadrantov y = −x imajo k = −1."),
        ("!P(E) = " + BINOM("12", "8") + " (" + U("1", "7") + ")<sup>8</sup> (" + U("6", "7") + ")<sup>4</sup> = " + U("495 · 6<sup>4</sup>", "7<sup>12</sup>") + " ≈ 0,00004635", "Bernoullijevo zaporedje poskusov."),
    ],
)

# =================================================================== POLE
POLE = [
    ("osnovna", 1, [p1a1, p1a2, p1a3, p1a4, p1a5, p1a6, p1a7, p1a8, p1b1, p1b2, p1b3, p1b4, p1b5, p1b6]),
    ("osnovna", 2, [p2a1, p2a2, p2a3, p2a4, p2a5, p2a6, p2a7, p2a8, p2b1, p2b2, p2b3, p2b4, p2b5, p2b6]),
    ("visja", 1, [p1b1, p1b2, p1b3, p1b4, p1b5, p1b6, vr1c1, vr1c2]),
    ("visja", 2, [p2b1, p2b2, p2b3, p2b4, p2b5, p2b6, vr2c1, vr2c2]),
]
