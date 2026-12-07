# Spomladanski rok 2006, prave pole RIC: M061-401-1-1 (osnovna), M061-402-1-1 in M061-402-1-2 (višja)
# Stara oblika mature: obe ravni imata enako izpitno polo 1 (12 nalog, 80 točk), višja raven še polo 2 (3 obvezne naloge, 40 točk).
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M061-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, naloga, mreza, krivulja, parametricna, tocka, tabela, svg, MODRA, RDECA
from slike import crta, krivulja_omejena, trig_graf

LETO, ROK = 2006, "spomladanski"
RIC = {
    "osnovna1": "https://www.ric.si/mma/m061-401-1-1/2006061313443805/?m=1193218471",
    "visja1": "https://www.ric.si/mma/m061-402-1-1/2006061313472142/?m=1193218566",
    "visja2": "https://www.ric.si/mma/m061-402-1-2/2006061313494747/?m=1193218636",
    "ocenjevanje": "https://www.ric.si/mma/m061-401-1-3/2006061313464373/?m=1193218544",
}
NAVODILO = {("visja", 2): "90 minut, 3 strukturirane naloge, 40 točk. Vse naloge so obvezne. Računalo je dovoljeno."}
FUN = "/views/matematika/snov/funkcije/"

# =================================================================== IZPITNA POLA 1 (obe ravni)
p1n1 = naloga(
    "1", "funkcije", 7,
    r"Rešite enačbe:"
    r"<br>a) \(4^x = \dfrac{1}{2}\)"
    r"<br>b) \(\log_4 x = \dfrac{1}{2}\)"
    r"<br>c) \(\cos x = \dfrac{1}{2}\)",
    r"a) \(x = -\frac{1}{2}\) &nbsp; b) \(x = 2\) &nbsp; c) \(x = \pm\frac{\pi}{3} + 2k\pi\), \(k \in \mathbb{Z}\)",
    [
        ("a)  2<sup>2x</sup> = 2<sup>−1</sup>  ⇒  2x = −1", "Obe strani zapišemo kot potenci z osnovo 2."),
        ("!x = −" + U("1", "2"), ""),
        ("b)  x = 4<sup>1/2</sup>", "Definicija logaritma."),
        ("!x = 2", ""),
        ("!c)  x = ±" + U("π", "3") + " + 2kπ,  k ∈ ℤ", "arccos ½ = π/3; kosinus je soda funkcija s periodo 2π."),
    ],
)

p1n2 = naloga(
    "2", "zaporedja_vrste", 7,
    r"V spodnjih treh vrsticah imamo zapisane člene treh aritmetičnih zaporedij. V prazne okvirčke zapišite manjkajoče člene teh zaporedij. Na koncu vsake vrstice zapišite diferenco \(d\) zaporedja te vrstice."
    + tabela(["", "", "", "", "", "d"], [["2", "5", "8", "11", "▢", "▢"], ["−5", "▢", "3", "7", "11", "▢"], ["11", "▢", "1", "▢", "−9", "▢"]]),
    r"2, 5, 8, 11, 14 (\(d = 3\)); −5, −1, 3, 7, 11 (\(d = 4\)); 11, 6, 1, −4, −9 (\(d = -5\))",
    [
        ("!2, 5, 8, 11, 14,  d = 3", ""),
        ("!−5, −1, 3, 7, 11,  d = 4", "Razlika sosednjih znanih členov 7 − 3 = 4."),
        ("2d = 1 − 11 = −10  ⇒  d = −5", "Med 11 in 1 sta dva koraka."),
        ("!11, 6, 1, −4, −9,  d = −5", ""),
    ],
)


def _p1n3(X, Y):
    f = lambda x: (2 * x - 1) / (x + 2)
    return (crta(X, Y, -2, -6, -2, 8, RDECA, True) + crta(X, Y, -8, 2, 5, 2, RDECA, True)
            + krivulja_omejena(X, Y, f, -8, -2.05, -6, 8, MODRA) + krivulja_omejena(X, Y, f, -1.95, 5, -6, 8, MODRA)
            + tocka(X, Y, 0.5, 0, "", 0, 0) + tocka(X, Y, 0, -0.5, "", 0, 0))


p1n3 = naloga(
    "3", "funkcije", 6,
    r"Narišite graf funkcije \(f(x) = \dfrac{2x - 1}{x + 2}\). Zapišite ničlo, pol, vodoravno asimptoto in presečišče grafa z ordinatno osjo.",
    r"ničla \(\frac{1}{2}\), pol \(x = -2\), asimptota \(y = 2\), \(N\left(0, -\frac{1}{2}\right)\)",
    [
        ("!ničla: 2x − 1 = 0  ⇒  x = " + U("1", "2"), ""),
        ("!pol: x = −2", ""),
        ("!vodoravna asimptota: y = 2", "Števec in imenovalec sta iste stopnje: y = 2/1."),
        ("!f(0) = −" + U("1", "2") + ":  N(0, −" + U("1", "2") + ")", ""),
        ("@slika", mreza((-8, 5), (-6, 8), _p1n3, sirina=280)),
    ],
)

p1n4 = naloga(
    "4", "integralski_racun", 7,
    r"Izračunajte določeni integral \(\displaystyle\int_0^{\pi/6} (6\cos x + 1)\,dx\). Zapišite točen rezultat.",
    r"\(3 + \dfrac{\pi}{6}\)",
    [
        (INT("π/6", "0") + "(6 cos x + 1) dx = [6 sin x + x]<sub>0</sub><sup>π/6</sup>", ""),
        ("= 6 · " + U("1", "2") + " + " + U("π", "6") + " − 0", ""),
        ("!= 3 + " + U("π", "6"), ""),
    ],
)


def _p1n5(X, Y):
    return crta(X, Y, 0, 0, -2, -4, MODRA) + tocka(X, Y, -2, -4, "z = −2 − 4i", 6, 4)


p1n5 = naloga(
    "5", "stevilske_mnozice", 8,
    r"Narišite število \(z = 10\,\mathrm{i}^{2006}(1 - 2\mathrm{i})^{-1}\) v kompleksni ravnini.",
    r"\(z = -2 - 4\mathrm{i}\)",
    [
        ("i<sup>2006</sup> = i<sup>4 · 501 + 2</sup> = i<sup>2</sup> = −1", "Potence števila i se ponavljajo s periodo 4."),
        ("(1 − 2i)<sup>−1</sup> = " + U("1", "1 − 2i") + " = " + U("1 + 2i", "5"), "Razširimo s konjugirano vrednostjo."),
        ("z = −10 · " + U("1 + 2i", "5") + " = −2(1 + 2i)", ""),
        ("!z = −2 − 4i", ""),
        ("@slika", mreza((-4, 2), (-5, 1), _p1n5, sirina=200)),
    ],
)

p1n6 = naloga(
    "6", "diferencialni_racun", 8,
    r"Zapišite enačbi tistih dveh tangent na graf funkcije \(f(x) = x^3 - x\), ki sta vzporedni premici \(2x - y - 3 = 0\).",
    r"\(y = 2x - 2\) in \(y = 2x + 2\)",
    [
        ("k<sub>t</sub> = 2", "Premica y = 2x − 3 ima smerni koeficient 2."),
        ("f′(x) = 3x<sup>2</sup> − 1 = 2  ⇒  x = ±1", ""),
        ("f(1) = 0,  f(−1) = 0", "Dotikališči sta (1, 0) in (−1, 0)."),
        ("!y = 2x − 2  in  y = 2x + 2", ""),
    ],
)

p1n7 = naloga(
    "7", "algebrski_izrazi_enacbe_neenacbe", 5,
    r"Marko je v cvetličarni za nakup 7 vrtnic in 3 orhidej plačal 4700 SIT. Sandi je v isti cvetličarni za nakup 3 vrtnic in 5 orhidej plačal 4800 SIT. Koliko stane ena vrtnica in koliko ena orhideja?",
    r"vrtnica 350 SIT, orhideja 750 SIT",
    [
        ("7x + 3y = 4700,  3x + 5y = 4800", "x je cena vrtnice, y cena orhideje."),
        ("35x + 15y = 23500,  9x + 15y = 14400  ⇒  26x = 9100", "Prvo enačbo pomnožimo s 5, drugo s 3 in ju odštejemo."),
        ("x = 350,  y = " + U("4700 − 2450", "3") + " = 750", ""),
        ("!Vrtnica stane 350 SIT, orhideja 750 SIT.", ""),
    ],
)

_slika8 = svg(300, 210,
              '<path d="M 40 20 L 200 20 A 80 80 0 0 1 200 180 A 160 160 0 0 0 40 20 Z" fill="currentColor" fill-opacity="0.25" stroke="none"/>'
              '<rect x="40" y="20" width="160" height="160" fill="none" stroke="currentColor" stroke-width="1.6"/>'
              '<path d="M 40 20 A 160 160 0 0 1 200 180" fill="none" stroke="currentColor" stroke-width="1.6"/>'
              '<path d="M 200 20 A 80 80 0 0 1 200 180" fill="none" stroke="currentColor" stroke-width="1.6"/>'
              '<circle cx="200" cy="100" r="3" fill="currentColor"/>'
              '<text x="26" y="196" font-size="13" fill="currentColor">A</text><text x="204" y="196" font-size="13" fill="currentColor">B</text>'
              '<text x="204" y="16" font-size="13" fill="currentColor">C</text><text x="26" y="16" font-size="13" fill="currentColor">D</text>'
              '<text x="206" y="96" font-size="13" fill="currentColor">E</text>',
              "Kvadrat ABCD z osenčenim likom med četrtinskim lokom s središčem A in polkrožnim lokom s središčem E")

p1n8 = naloga(
    "8", "geometrijski_liki_telesa", 6,
    r"Stranica \(a\) kvadrata \(ABCD\) meri 4 enote. Narisana sta dva krožna loka (glejte sliko). En krožni lok ima središče v točki \(A\), drugi pa v razpolovišču \(E\) stranice \(BC\). Izračunajte natančno ploščino osenčenega lika na sliki." + _slika8,
    r"\(S = 16 - 2\pi\)",
    [
        ("r<sub>1</sub> = a = 4,  r<sub>2</sub> = " + U("a", "2") + " = 2", ""),
        ("S = a<sup>2</sup> − " + U("πr<sub>1</sub><sup>2</sup>", "4") + " + " + U("πr<sub>2</sub><sup>2</sup>", "2"), "Del kvadrata zunaj četrtine kroga s središčem A, skupaj s polkrogom nad stranico BC."),
        ("S = 16 − 4π + 2π", ""),
        ("!S = 16 − 2π ≈ 9,72", ""),
    ],
)

p1n9 = naloga(
    "9", "verjetnostni_racun", 5,
    r"Črke imena HUBERT naključno razporedimo v ravno vrsto, vsako črko uporabimo natanko enkrat. Izračunajte verjetnost dogodkov:"
    r"<br>\(A\) – sestavljena beseda se začne s črko T in"
    r"<br>\(B\) – sestavili smo besedo TREBUH.",
    r"\(P(A) = \frac{1}{6}\), \(P(B) = \frac{1}{720}\)",
    [
        ("n = 6! = 720", "Vse črke so različne."),
        ("!P(A) = " + U("5!", "6!") + " = " + U("1", "6"), "T je fiksna na prvem mestu, ostalih 5 črk razporedimo poljubno."),
        ("!P(B) = " + U("1", "720"), "Ugoden je en sam razpored."),
    ],
)


def _p1n10(X, Y):
    pts = " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in [(0, 0), (0, 1), (1, 1), (2, 2), (2, 0)])
    return (f'<polygon points="{pts}" fill="currentColor" fill-opacity="0.2" stroke="none"/>'
            + crta(X, Y, -3, 1, 1, 1, MODRA, False, 2) + crta(X, Y, 1, 1, 4, 4, MODRA, False, 2)
            + f'<circle cx="{X(1):.1f}" cy="{Y(1):.1f}" r="3" fill="{MODRA}"/>' + crta(X, Y, 2, 0, 2, 2, "currentColor", True))


p1n10 = naloga(
    "10", "integralski_racun", 8,
    r"Funkcija \(f\) je dana s predpisom \(f(x) = \begin{cases} 1; & x \le 1 \\ x; & x > 1 \end{cases}\). Narišite graf in izračunajte ploščino lika med grafom in abscisno osjo na intervalu \([0, 2]\).",
    r"\(S = \frac{5}{2}\)",
    [
        ("@slika", mreza((-3, 4), (-1, 4), _p1n10, sirina=240)),
        ("S = " + INT("1", "0") + "1 dx + " + INT("2", "1") + "x dx", "Lik razdelimo pri x = 1: kvadrat 1 × 1 in trapez."),
        ("= 1 + [" + U("x<sup>2</sup>", "2") + "]<sub>1</sub><sup>2</sup> = 1 + " + U("3", "2"), ""),
        ("!S = " + U("5", "2"), ""),
    ],
)

p1n11 = naloga(
    "11", "vektorji_ravnina_prostor", 6,
    r"Dana sta vektorja \(\vec{a} = (2, -1, 3)\) in \(\vec{b} = (1, -2, 5)\). Izračunajte njun skalarni produkt. Izračunajte vektor \(\vec{x} = 2\vec{a} - \vec{b}\). Izračunajte točno vrednost dolžine vektorja \(\vec{x}\).",
    r"\(\vec{a} \cdot \vec{b} = 19\), \(\vec{x} = (3, 0, 1)\), \(|\vec{x}| = \sqrt{10}\)",
    [
        ("!<b>a</b> · <b>b</b> = 2 + 2 + 15 = 19", ""),
        ("!<b>x</b> = (4, −2, 6) − (1, −2, 5) = (3, 0, 1)", ""),
        ("!|<b>x</b>| = " + K("9 + 0 + 1") + " = " + K("10"), ""),
    ],
)

p1n12 = naloga(
    "12", "funkcije", 7,
    r"Kvadratna funkcija ima vodilni koeficient \(a = 1\), eno od ničel \(x_1 = 3\) in ekstremno vrednost za \(x = 1\). Zapišite to funkcijo.",
    r"\(f(x) = x^2 - 2x - 3\)",
    [
        ("f(x) = (x − 1)<sup>2</sup> + d", "Teme leži pri x = 1."),
        ("f(3) = 4 + d = 0  ⇒  d = −4", ""),
        ("!f(x) = (x − 1)<sup>2</sup> − 4 = x<sup>2</sup> − 2x − 3", "Enako: (x − 3)(x + 1), druga ničla je simetrična glede na x = 1."),
    ],
)

POLA1 = [p1n1, p1n2, p1n3, p1n4, p1n5, p1n6, p1n7, p1n8, p1n9, p1n10, p1n11, p1n12]


# =================================================================== IZPITNA POLA 2 (višja raven, tri obvezne naloge)
def _vr1(X, Y):
    return (parametricna(X, Y, lambda t: 1 + 5 * math.cos(t), lambda t: 5 * math.sin(t), 0, 2 * math.pi, RDECA)
            + parametricna(X, Y, lambda t: 1 + math.sqrt(18) * math.cos(t), lambda t: 4 + 3 * math.sin(t), 0, 2 * math.pi)
            + tocka(X, Y, -2, 4, "A", -14, -4) + tocka(X, Y, 4, 4, "B", 4, -4) + tocka(X, Y, 5, 3, "C", 5, 12)
            + tocka(X, Y, 1, 0, "S", 4, 14))


vr2n1 = naloga(
    "1", ["vektorji_ravnina_prostor", "stoznice"], 14,
    r"V pravokotnem koordinatnem sistemu v ravnini so dane točke \(A(-2, 4)\), \(B(4, 4)\) in \(C(5, 3)\)."
    r"<br>a) Izračunajte kot med daljicama \(OB\) in \(AC\). (Točka \(O\) je izhodišče koordinatnega sistema.) Rezultat zaokrožite na kotno minuto. (3 točke)"
    r"<br>b) Zapišite enačbo krožnice, ki poteka skozi točke \(A\), \(B\) in \(C\). Koliko meri polmer te krožnice? (5 točk)"
    r"<br>c) Zapišite enačbo tiste elipse z goriščema \(A\) in \(B\), ki poteka skozi točko \(C\). Elipso narišite v koordinatni sistem. (6 točk)",
    r"a) \(\varphi \approx 53^\circ 8'\) &nbsp; b) \((x - 1)^2 + y^2 = 25\), \(r = 5\) &nbsp; c) \(\frac{(x - 1)^2}{18} + \frac{(y - 4)^2}{9} = 1\)",
    [
        "## a)",
        ("OB = (4, 4),  AC = (7, −1)", ""),
        ("cos φ = " + U("28 − 4", "4" + K("2") + " · 5" + K("2")) + " = " + U("24", "40") + " = 0,6", ""),
        ("!φ ≈ 53°8′", ""),
        "## b)",
        ("p = " + U("−2 + 4", "2") + " = 1", "Središče leži na simetrali daljice AB, to je na premici x = 1."),
        ("(1 − 4)<sup>2</sup> + (q − 4)<sup>2</sup> = (1 − 5)<sup>2</sup> + (q − 3)<sup>2</sup>  ⇒  q = 0", "Središče je enako oddaljeno od B in C."),
        ("!(x − 1)<sup>2</sup> + y<sup>2</sup> = 25,  r = 5", ""),
        "## c)",
        ("središče (1, 4),  e = 3", "Središče elipse je razpolovišče AB, e je polovica razdalje |AB| = 6."),
        (U("16", "a<sup>2</sup>") + " + " + U("1", "b<sup>2</sup>") + " = 1,  a<sup>2</sup> − b<sup>2</sup> = 9", "Vstavimo točko C in upoštevamo zvezo med polosema."),
        ("b<sup>4</sup> − 8b<sup>2</sup> − 9 = 0  ⇒  b<sup>2</sup> = 9,  a<sup>2</sup> = 18", ""),
        ("!" + U("(x − 1)<sup>2</sup>", "18") + " + " + U("(y − 4)<sup>2</sup>", "9") + " = 1", ""),
        ("@slika", mreza((-5, 7), (-6, 8), _vr1, sirina=280)),
        (None, "Modra je elipsa, rdeča krožnica iz b)."),
    ],
)


def _vr2(X, Y):
    r2 = math.sqrt(2)
    return (parametricna(X, Y, lambda t: 2 * math.cos(t), lambda t: 2 * math.sin(t), 0, 2 * math.pi, "currentColor")
            + crta(X, Y, -3, -4, -3, 4, "currentColor", True) + crta(X, Y, 3, -4, 3, 4, "currentColor", True)
            + crta(X, Y, r2, r2, 3, 3, MODRA, False, 3) + crta(X, Y, -3, -3, -r2, -r2, MODRA, False, 3)
            + "".join(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="3.5" fill="white" stroke="{MODRA}" stroke-width="1.5"/>' for x, y in [(r2, r2), (3, 3), (-r2, -r2), (-3, -3)]))


vr2n2 = naloga(
    "2", "stevilske_mnozice", 13,
    r"Rešite naslednje naloge iz kompleksnih števil."
    r"<br>a) V kompleksni ravnini so dane množice \(\mathcal{A} = \{z;\ |z| \le 2\}\), \(\mathcal{B} = \{z;\ \operatorname{Im} z = \operatorname{Re} z\}\) in \(\mathcal{C} = \{z;\ |\operatorname{Re} z| < 3\}\). Narišite množico \((\mathcal{B} \cap \mathcal{C}) \setminus \mathcal{A}\). (4 točke)"
    r"<br>b) Izračunajte realni števili \(a\) in \(b\), tako da bo \((-3 + a\mathrm{i}) \cdot (b + 3\mathrm{i}) = -30 + 15\mathrm{i}\). (4 točke)"
    r"<br>c) Dokažite, da kompleksno število \(z = \sqrt{\log_2 a - 3} + \mathrm{i}\log\left(a^2 - 13a + 44\right)\) ni realno, če je \(a \in \mathbb{R}\). Za katero realno število \(a\) je \(\operatorname{Re} z = 0\)? (5 točk)",
    r"a) dve daljici na premici \(y = x\) brez krajišč: \(\sqrt{2} < |x| < 3\) &nbsp; b) \(a = 6, b = 4\) ali \(a = 4, b = 6\) &nbsp; c) \(a = 8\)",
    [
        "## a)",
        (None, "𝓐 je krog s polmerom 2, 𝓑 premica y = x, 𝓒 pas med navpičnima premicama x = −3 in x = 3 (brez robov)."),
        ("@slika", mreza((-4, 4), (-4, 4), _vr2, sirina=230)),
        ("!Na premici y = x ostaneta daljici s " + K("2") + " < |x| < 3 (brez krajišč).", "Točka (x, x) ima |z| = |x|√2, ki mora biti večja od 2."),
        "## b)",
        ("(−3 + ai)(b + 3i) = (−3b − 3a) + (ab − 9)i", ""),
        ("−3(a + b) = −30,  ab − 9 = 15  ⇒  a + b = 10,  ab = 24", ""),
        ("!a = 6, b = 4  ali  a = 4, b = 6", "Števili sta rešitvi enačbe t² − 10t + 24 = 0."),
        "## c)",
        ("log<sub>2</sub> a − 3 ≥ 0  ⇒  a ≥ 8", "Da je realni del definiran kot realno število."),
        ("Im z = 0  ⇒  a<sup>2</sup> − 13a + 44 = 1  ⇒  a<sup>2</sup> − 13a + 43 = 0", ""),
        ("D = 169 − 172 < 0", "Enačba nima realnih rešitev, zato je Im z ≠ 0 in z ni realno."),
        ("Re z = 0  ⇒  log<sub>2</sub> a = 3", ""),
        ("!a = 8", ""),
    ],
)

vr2n3 = naloga(
    "3", ["funkcije", "diferencialni_racun", "integralski_racun"], 13,
    r"Dani sta funkciji \(f(x) = \sin 2x\) in \(g(x) = \sin x\)."
    r"<br>a) Narišite grafa funkcij na intervalu \([0, \pi]\). Izračunajte presečišče teh grafov na \((0, \pi)\). (4 točke)"
    r"<br>b) Izračunajte kot, pod katerim se sekata grafa funkcij \(f\) in \(g\) na intervalu \((0, \pi)\). (4 točke)"
    r"<br>c) Izračunajte ploščino lika, ki ga oklepata grafa funkcij \(f\) in \(g\) na intervalu \((0, \pi)\). (3 točke)"
    r"<br>d) Za katera od 0 različna realna števila \(a\) se krivulji \(y = a\sin 2x\) in \(y = \sin x\) sekata na intervalu \((0, \pi)\)? (2 točki)",
    r"a) \(P\left(\frac{\pi}{3}, \frac{\sqrt{3}}{2}\right)\) &nbsp; b) \(\varphi = \arctan 3 \approx 71{,}57^\circ\) &nbsp; c) \(S = \frac{5}{2}\) &nbsp; d) \(|a| > \frac{1}{2}\)",
    [
        "## a)",
        ("@slika", trig_graf([(lambda x: math.sin(2 * x), MODRA), (lambda x: math.sin(x), RDECA)], (0, 2), (-1.3, 1.3), sirina=360, visina=200)),
        (None, "Modra je f(x) = sin 2x, rdeča g(x) = sin x."),
        ("2 sin x cos x = sin x  ⇒  cos x = " + U("1", "2"), "Na (0, π) je sin x ≠ 0, zato smemo deliti."),
        ("!P(" + U("π", "3") + ", " + U(K("3"), "2") + ")", ""),
        "## b)",
        ("k<sub>1</sub> = f′(" + U("π", "3") + ") = 2 cos " + U("2π", "3") + " = −1,  k<sub>2</sub> = g′(" + U("π", "3") + ") = cos " + U("π", "3") + " = " + U("1", "2"), ""),
        ("tan φ = |" + U("k<sub>2</sub> − k<sub>1</sub>", "1 + k<sub>1</sub>k<sub>2</sub>") + "| = " + U("3/2", "1/2") + " = 3", ""),
        ("!φ ≈ 71,57°", ""),
        "## c)",
        ("S = " + INT("π/3", "0") + "(sin 2x − sin x) dx + " + INT("π", "π/3") + "(sin x − sin 2x) dx", "Do presečišča je zgoraj f, nato g."),
        ("= [−" + U("cos 2x", "2") + " + cos x]<sub>0</sub><sup>π/3</sup> + [−cos x + " + U("cos 2x", "2") + "]<sub>π/3</sub><sup>π</sup> = " + U("1", "4") + " + " + U("9", "4"), ""),
        ("!S = " + U("5", "2"), ""),
        "## d)",
        ("2a sin x cos x = sin x  ⇒  cos x = " + U("1", "2a"), ""),
        ("!−1 < " + U("1", "2a") + " < 1  ⇒  |a| > " + U("1", "2"), "Na (0, π) zavzame cos x vse vrednosti iz (−1, 1)."),
    ],
)

POLE = [
    ("osnovna", 1, POLA1),
    ("visja", 1, POLA1),
    ("visja", 2, [vr2n1, vr2n2, vr2n3]),
]
