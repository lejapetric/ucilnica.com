# Spomladanski rok 2005, prave pole RIC: M051-401-1-1 (osnovna), M051-402-1-1 in M051-402-1-2 (višja)
# Stara oblika mature: obe ravni imata enako izpitno polo 1 (12 nalog, 80 točk), višja raven še polo 2 (3 obvezne naloge, 40 točk).
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M051-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, naloga, mreza, krivulja, parametricna, tocka, MODRA, RDECA
from slike import crta, krivulja_omejena, poligon

LETO, ROK = 2005, "spomladanski"
RIC = {
    "osnovna1": "https://www.ric.si/mma/m051-401-1-1/2007110507490926/?m=1194245349",
    "visja1": "https://www.ric.si/mma/m051-402-1-1/2007110507510670/?m=1194245553",
    "visja2": "https://www.ric.si/mma/m051-402-1-2/2007110507520190/?m=1194245521",
    "ocenjevanje": "https://www.ric.si/mma/m051-401-1-3/2007110507495450/?m=1194245394",
}
NAVODILO = {("visja", 2): "90 minut, 3 strukturirane naloge, 40 točk. Vse naloge so obvezne. Računalo je dovoljeno."}
FUN = "/views/matematika/snov/funkcije/"

# =================================================================== IZPITNA POLA 1 (obe ravni)
p1n1 = naloga(
    "1", "funkcije", 7,
    r"Zapišite enačbo premice \(p\), ki poteka skozi točko \(A(1, 0)\) in je vzporedna premici \(2x + y = 4\). Zapišite presečišče premice \(p\) z ordinatno osjo.",
    r"\(y = -2x + 2\), \(P(0, 2)\)",
    [
        ("y = −2x + 4  ⇒  k = −2", "Vzporedni premici imata enak smerni koeficient."),
        ("y = −2(x − 1)", "Premica skozi A(1, 0)."),
        ("!p: y = −2x + 2", ""),
        ("!P(0, 2)", ""),
    ],
)

p1n2 = naloga(
    "2", "geometrijski_liki_telesa", 6,
    r"V pravokotnem trikotniku \(ABC\) (pravi kot je pri oglišču \(C\)) merita stranici \(a = 3\ \mathrm{cm}\) in \(c = 6\ \mathrm{cm}\). Natančno izračunajte dolžino stranice \(b\) in velikosti kotov \(\alpha\) in \(\beta\). Narišite skico.",
    r"\(b = 3\sqrt{3}\ \mathrm{cm}\), \(\alpha = 30^\circ\), \(\beta = 60^\circ\)",
    [
        ("@slika", poligon([(20, 130), (200, 130), (200, 26)], [(6, 142, "A"), (204, 142, "C"), (204, 22, "B"), (100, 146, "b"), (206, 82, "a = 3"), (90, 70, "c = 6"), (44, 124, "α"), (186, 50, "β")], sirina=250, visina=155)),
        ("b = " + K("c<sup>2</sup> − a<sup>2</sup>") + " = " + K("27"), "Pitagorov izrek, c je hipotenuza."),
        ("!b = 3" + K("3") + " cm", ""),
        ("sin α = " + U("a", "c") + " = " + U("1", "2"), ""),
        ("!α = 30°,  β = 60°", ""),
    ],
)

p1n3 = naloga(
    "3", "zaporedja_vrste", 6,
    r"Dano je aritmetično zaporedje \(1, 7, 13, \ldots\) Izračunajte, katero število je tisoči člen tega zaporedja in kolikšna je vsota prvih tisoč členov tega zaporedja.",
    r"\(a_{1000} = 5995\), \(s_{1000} = 2998000\)",
    [
        ("a<sub>1</sub> = 1,  d = 6", ""),
        ("!a<sub>1000</sub> = 1 + 999 · 6 = 5995", ""),
        ("!s<sub>1000</sub> = " + U("1000", "2") + "(1 + 5995) = 2998000", ""),
    ],
)

p1n4 = naloga(
    "4", "funkcije", 5,
    r"Pokažite, da velja enakost \(\dfrac{\sin x(\cos 2x + 1)}{\cos x \sin 2x} = 1\) za vsak \(x \ne \dfrac{k\pi}{2}\), \(k \in \mathbb{Z}\).",
    r"Enakost velja.",
    [
        ("cos 2x + 1 = cos<sup>2</sup> x − sin<sup>2</sup> x + sin<sup>2</sup> x + cos<sup>2</sup> x = 2 cos<sup>2</sup> x", ""),
        ("sin 2x = 2 sin x cos x", ""),
        (U("sin x · 2 cos<sup>2</sup> x", "cos x · 2 sin x cos x") + " = 1", "Pri x ≠ kπ/2 sta sin x in cos x različna od 0, zato smemo krajšati."),
        ("!Leva stran je enaka 1.", ""),
    ],
)

p1n5 = naloga(
    "5", "algebrski_izrazi_enacbe_neenacbe", 5,
    r"Gobar ima v košari lisičke, jurčke in sirovke. Tri četrtine števila vseh gob je lisičk, dvajset odstotkov je jurčkov, sirovki pa sta dve. Koliko gob ima gobar v košari?",
    r"40 gob",
    [
        (U("3", "4") + "x + " + U("1", "5") + "x + 2 = x", ""),
        (U("19", "20") + "x + 2 = x  ⇒  " + U("x", "20") + " = 2", "Lisičk in jurčkov je skupaj 95 %, sirovki sta 5 %."),
        ("!x = 40 gob", ""),
    ],
)

p1n6 = naloga(
    "6", "algebrski_izrazi_enacbe_neenacbe", 8,
    r"Rešite kvadratno enačbo \(x^2 - ax + a = 0\) za \(a = -2\). Rešitvi poenostavite. Zapišite točni rešitvi. Pri katerih vrednostih parametra \(a \in \mathbb{R}\) ima enačba \(x^2 - ax + a = 0\) eno samo rešitev?",
    r"\(x_{1,2} = -1 \pm \sqrt{3}\); \(a = 0\) ali \(a = 4\)",
    [
        ("x<sup>2</sup> + 2x − 2 = 0", ""),
        ("x<sub>1,2</sub> = " + U("−2 ± " + K("12"), "2") + " = " + U("−2 ± 2" + K("3"), "2"), ""),
        ("!x<sub>1,2</sub> = −1 ± " + K("3"), ""),
        ("D = a<sup>2</sup> − 4a = a(a − 4) = 0", "Ena sama (dvojna) rešitev pomeni D = 0."),
        ("!a = 0  ali  a = 4", ""),
    ],
)

p1n7 = naloga(
    "7", "stevilske_mnozice", 7,
    r"Katero kompleksno število \(z\) zadošča enačbi \((1 - \mathrm{i})z = 3 + 4\mathrm{i}\)? Zapišite \(\operatorname{Re} z\) in \(\operatorname{Im} z\) ter izračunajte \(|z|\). Vrednost \(|z|\) delno korenite.",
    r"\(z = -\frac{1}{2} + \frac{7}{2}\mathrm{i}\), \(|z| = \frac{5\sqrt{2}}{2}\)",
    [
        ("z = " + U("3 + 4i", "1 − i") + " = " + U("(3 + 4i)(1 + i)", "2") + " = " + U("3 + 7i + 4i<sup>2</sup>", "2"), "Razširimo s konjugirano vrednostjo imenovalca."),
        ("!z = −" + U("1", "2") + " + " + U("7", "2") + "i:  Re z = −" + U("1", "2") + ",  Im z = " + U("7", "2"), ""),
        ("|z| = " + K(U("1", "4") + " + " + U("49", "4")) + " = " + K(U("50", "4")), ""),
        ("!|z| = " + U("5" + K("2"), "2"), ""),
    ],
)

p1n8 = naloga(
    "8", "vektorji_ravnina_prostor", 8,
    r"V pravokotnem koordinatnem sistemu so dane točke \(A(2, 1)\), \(B(-2, 3)\) in \(C(3, -2)\). Zapišite vektorja \(\overrightarrow{AB}\) in \(\overrightarrow{AC}\) s komponentami, izračunajte njun skalarni produkt in kot, ki ga oklepata.",
    r"\(\overrightarrow{AB} = (-4, 2)\), \(\overrightarrow{AC} = (1, -3)\), \(\overrightarrow{AB} \cdot \overrightarrow{AC} = -10\), \(\varphi = 135^\circ\)",
    [
        ("!AB = (−4, 2),  AC = (1, −3)", ""),
        ("!AB · AC = −4 − 6 = −10", ""),
        ("|AB| = " + K("20") + ",  |AC| = " + K("10"), ""),
        ("cos φ = " + U("−10", K("200")) + " = −" + U(K("2"), "2"), ""),
        ("!φ = 135°", ""),
    ],
)


def _p1n9(X, Y):
    r3 = math.sqrt(3)
    return (parametricna(X, Y, lambda t: 2 * math.cos(t), lambda t: math.sin(t), 0, 2 * math.pi)
            + tocka(X, Y, 0, 1, "T", 5, -5) + tocka(X, Y, r3, 0, "F", -4, 14) + tocka(X, Y, -r3, 0, "", 0, 0))


p1n9 = naloga(
    "9", "stoznice", 7,
    r"Zapišite enačbo elipse, ki ima središče v izhodišču koordinatnega sistema, eno od temen \(T(0, 1)\) in eno od gorišč \(F(\sqrt{3}, 0)\). Narišite to elipso v dani koordinatni sistem.",
    r"\(\dfrac{x^2}{4} + y^2 = 1\)",
    [
        ("b = 1,  e = " + K("3"), "Teme na osi y da malo polos, gorišče na osi x linearno ekscentričnost."),
        ("a<sup>2</sup> = b<sup>2</sup> + e<sup>2</sup> = 4  ⇒  a = 2", ""),
        ("!" + U("x<sup>2</sup>", "4") + " + y<sup>2</sup> = 1", ""),
        ("@slika", mreza((-3, 3), (-2, 2), _p1n9, sirina=240)),
    ],
)

p1n10 = naloga(
    "10", "funkcije", 7,
    r"Poenostavite izraz \(\log_2 a + \log_2 4a - \log_2\sqrt{2} - \log_2 2a^2\), pri čemer je \(a > 0\).",
    r"\(\dfrac{1}{2}\)",
    [
        ("log<sub>2</sub> " + U("a · 4a", K("2") + " · 2a<sup>2</sup>") + " = log<sub>2</sub> " + U("2", K("2")), "Vsota logaritmov je logaritem produkta, razlika logaritem kvocienta."),
        ("= log<sub>2</sub> " + K("2") + " = " + U("1", "2") + " log<sub>2</sub> 2", ""),
        ("!= " + U("1", "2"), ""),
    ],
)

p1n11 = naloga(
    "11", "verjetnostni_racun", 6,
    r"V skupini je 10 deklet in 10 fantov. Od teh imajo 3 dekleta in 8 fantov vozniško dovoljenje. Naključno izberemo 1 fanta in 1 dekle. Izračunajte verjetnost, da ima vsaj eden od njiju vozniško dovoljenje.",
    r"\(P = 0{,}86\)",
    [
        ("n = 10 · 10 = 100", ""),
        ("P(nihče nima dovoljenja) = " + U("2 · 7", "100") + " = " + U("14", "100"), "Fant brez dovoljenja (2 možnosti) in dekle brez dovoljenja (7 možnosti)."),
        ("!P = 1 − " + U("14", "100") + " = " + U("86", "100") + " = 0,86", "Nasprotni dogodek."),
    ],
)

p1n12 = naloga(
    "12", "diferencialni_racun", 8,
    r"Izračunajte presečišče krivulj \(y = \dfrac{2x^2 - 8}{x + 3}\) in \(y = 2x - 1\) ter kot med njima.",
    r"\(T(-1, -3)\), kot \(90^\circ\)",
    [
        ("2x<sup>2</sup> − 8 = (2x − 1)(x + 3) = 2x<sup>2</sup> + 5x − 3  ⇒  x = −1", ""),
        ("!T(−1, −3)", ""),
        ("y′ = " + U("4x(x + 3) − (2x<sup>2</sup> − 8)", "(x + 3)<sup>2</sup>") + " = " + U("2x<sup>2</sup> + 12x + 8", "(x + 3)<sup>2</sup>"), "Odvod kvocienta."),
        ("k<sub>1</sub> = y′(−1) = " + U("−2", "4") + " = −" + U("1", "2") + ",  k<sub>2</sub> = 2", ""),
        ("!k<sub>1</sub> · k<sub>2</sub> = −1  ⇒  kot med krivuljama je 90°", ""),
    ],
)

POLA1 = [p1n1, p1n2, p1n3, p1n4, p1n5, p1n6, p1n7, p1n8, p1n9, p1n10, p1n11, p1n12]


# =================================================================== IZPITNA POLA 2 (višja raven, tri obvezne naloge)
def _vr1(X, Y):
    x0 = math.log(2) / 2
    pts = [(x0 * i / 30, 2 * math.exp(-x0 * i / 30)) for i in range(31)] + [(x0 - x0 * i / 30, math.exp(x0 - x0 * i / 30)) for i in range(31)]
    pot = "M " + " L ".join(f"{X(x):.1f} {Y(y):.1f}" for x, y in pts) + " Z"
    return (f'<path d="{pot}" fill="currentColor" fill-opacity="0.25" stroke="none"/>'
            + krivulja_omejena(X, Y, math.exp, -3, 3, -1, 6, MODRA) + krivulja_omejena(X, Y, lambda x: 2 * math.exp(-x), -3, 3, -1, 6, RDECA)
            + tocka(X, Y, 0, 1, "", 0, 0) + tocka(X, Y, 0, 2, "", 0, 0) + tocka(X, Y, x0, math.sqrt(2), "P", 4, -6))


vr2n1 = naloga(
    "1", ["funkcije", "diferencialni_racun", "integralski_racun"], 15,
    r"Imamo funkciji \(f(x) = \mathrm{e}^x\) in \(g(x) = 2\mathrm{e}^{-x}\)."
    r"<br>a) V dani koordinatni sistem skicirajte grafa funkcij \(f\) in \(g\). Izračunajte kot med grafom funkcije \(g\) in ordinatno osjo. Rezultat zaokrožite na kotne minute. (6 točk)"
    r"<br>b) Izračunajte točni koordinati presečišča grafov funkcij \(f\) in \(g\). (3 točke)"
    r"<br>c) Naj bo \(L\) lik, ki ga v prvem kvadrantu omejujejo grafa funkcij \(f\) in \(g\) ter ordinatna os. Pokažite, da je ploščina lika \(L\) enaka \(3 - 2\sqrt{2}\). (3 točke)"
    r"<br>d) Poiščite inverzno funkcijo \(g^{-1}\) funkcije \(g\). Pokažite, da je \((g^{-1} \circ f)(x) = g^{-1}(f(x)) = \ln 2 - x\). (3 točke)",
    r"a) \(26^\circ 34'\) (oziroma \(153^\circ 26'\)) &nbsp; b) \(P\left(\ln\sqrt{2}, \sqrt{2}\right)\) &nbsp; d) \(g^{-1}(x) = \ln 2 - \ln x\)",
    [
        "## a)",
        ("@slika", mreza((-3, 3), (-1, 6), _vr1, sirina=220)),
        (None, "Modra je f(x) = eˣ, rdeča g(x) = 2e⁻ˣ; obe imata vodoravno asimptoto y = 0, os y sekata v 1 oziroma 2."),
        ("g′(x) = −2e<sup>−x</sup>  ⇒  k = g′(0) = −2", ""),
        ("tan α = 2  ⇒  α ≈ 63°26′", "Ostri kot tangente z osjo x."),
        ("!φ = 90° − 63°26′ = 26°34′", "Kot z osjo y je komplementaren; topi kot je 153°26′."),
        "## b)",
        ("e<sup>x</sup> = 2e<sup>−x</sup>  ⇒  e<sup>2x</sup> = 2  ⇒  x = " + U("ln 2", "2") + " = ln " + K("2"), ""),
        ("!P(ln " + K("2") + ", " + K("2") + ")", ""),
        "## c)",
        ("S = " + INT("ln √2", "0") + "(2e<sup>−x</sup> − e<sup>x</sup>) dx = [−2e<sup>−x</sup> − e<sup>x</sup>]<sub>0</sub><sup>ln √2</sup>", "Na tem intervalu je graf g nad grafom f."),
        ("= (−" + U("2", K("2")) + " − " + K("2") + ") − (−2 − 1)", ""),
        ("!S = 3 − 2" + K("2"), ""),
        "## d)",
        ("y = 2e<sup>−x</sup>  ⇒  −x = ln " + U("y", "2") + "  ⇒  x = ln 2 − ln y", ""),
        ("!g<sup>−1</sup>(x) = ln 2 − ln x,  x > 0", ""),
        ("!g<sup>−1</sup>(f(x)) = ln 2 − ln e<sup>x</sup> = ln 2 − x", ""),
    ],
)

vr2n2 = naloga(
    "2", "vektorji_ravnina_prostor", 12,
    r"V pravokotnem koordinatnem sistemu v prostoru imamo točke \(A(3, t, -5)\), \(B(2t, 4, -1)\) in \(C(6, 8, 7)\). Krajevne vektorje teh točk označimo \(\vec{a} = \vec{r}_A\), \(\vec{b} = \vec{r}_B\) in \(\vec{c} = \vec{r}_C\)."
    r"<br>a) Za kateri vrednosti realnega števila \(t\) je dolžina vektorja \(\vec{d} = \vec{a} + \vec{b}\) enaka 11? (4 točke)"
    r"<br>b) Izračunajte realno število \(t\) tako, da bo trikotnik \(ABC\) pravokoten s pravim kotom pri oglišču \(C\). (4 točke)"
    r"<br>c) Naj bo \(t = 2\). Pokažite, da ležijo v tem primeru vektorji \(\vec{a}\), \(\vec{b}\) in \(\vec{c}\) v isti ravnini. (4 točke)",
    r"a) \(t = 2\) ali \(t = -6\) &nbsp; b) \(t = \frac{73}{5} = 14{,}6\) &nbsp; c) \(\vec{c} = -2\vec{a} + 3\vec{b}\)",
    [
        "## a)",
        ("<b>d</b> = (3 + 2t, t + 4, −6)", ""),
        ("(3 + 2t)<sup>2</sup> + (t + 4)<sup>2</sup> + 36 = 121  ⇒  5t<sup>2</sup> + 20t − 60 = 0", ""),
        ("t<sup>2</sup> + 4t − 12 = (t + 6)(t − 2) = 0", ""),
        ("!t = 2  ali  t = −6", ""),
        "## b)",
        ("CA = (−3, t − 8, −12),  CB = (2t − 6, −4, −8)", ""),
        ("CA · CB = −6t + 18 − 4t + 32 + 96 = 146 − 10t = 0", "Pravi kot pri C: skalarni produkt je 0."),
        ("!t = 14,6", ""),
        "## c)",
        ("<b>a</b> = (3, 2, −5),  <b>b</b> = (4, 4, −1),  <b>c</b> = (6, 8, 7)", ""),
        ("m<b>a</b> + n<b>b</b> = <b>c</b>:  3m + 4n = 6,  2m + 4n = 8", "Iščemo c kot linearno kombinacijo a in b."),
        ("m = −2,  n = 3;  preizkus: −5 · (−2) − 1 · 3 = 7", "Tudi tretja enačba je izpolnjena."),
        ("!<b>c</b> = −2<b>a</b> + 3<b>b</b>, zato ležijo vektorji v isti ravnini.", ""),
    ],
)

_c = (110, 110)
_krog = ('<circle cx="110" cy="110" r="80" fill="none" stroke="currentColor" stroke-width="1.5"/>'
         + f'<path d="M {110 - 80 * math.sin(math.pi / 3):.1f} {110 - 40:.1f} A 80 80 0 0 1 {110 + 80 * math.sin(math.pi / 3):.1f} {110 - 40:.1f} Z" fill="currentColor" fill-opacity="0.2" stroke="none"/>'
         + f'<line x1="{110 - 69.3:.1f}" y1="70" x2="{110 + 69.3:.1f}" y2="70" stroke="{RDECA}" stroke-width="1.6"/>'
         + f'<line x1="30" y1="110" x2="190" y2="110" stroke="currentColor" stroke-dasharray="4 3"/>'
         + f'<line x1="110" y1="110" x2="{110 - 69.3:.1f}" y2="70" stroke="currentColor"/><line x1="110" y1="110" x2="{110 + 69.3:.1f}" y2="70" stroke="currentColor"/>'
         + '<circle cx="110" cy="110" r="3" fill="currentColor"/>'
         + f'<text x="{110 - 69.3 - 14:.1f}" y="66" font-size="12" fill="currentColor">M</text><text x="{110 + 69.3 + 4:.1f}" y="66" font-size="12" fill="currentColor">N</text>'
         + '<text x="106" y="126" font-size="12" fill="currentColor">S</text><text x="100" y="98" font-size="11" fill="currentColor">φ</text>')

from lib import svg as _svg

vr2n3 = naloga(
    "3", "geometrijski_liki_telesa", 13,
    r"V krogu s središčem \(S\) in polmerom \(2\ \mathrm{cm}\) je tetiva \(MN\) dolga \(2\sqrt{3}\ \mathrm{cm}\)."
    r"<br>a) Izračunajte središčni kot \(\varphi = \angle MSN\). (2 točki)"
    r"<br>b) Izračunajte ploščino trapeza, ki ima za osnovnici tetivo \(MN\) in premer kroga. Zapišite točen rezultat. (2 točki)"
    r"<br>c) Koliko odstotkov ploščine kroga predstavlja ploščina manjšega od krožnih odsekov, ki ju določa tetiva \(MN\)? (4 točke)"
    r"<br>d) Točka \(P\) naj bo tretje oglišče trikotnika \(MNP\), včrtanega danemu krogu, pri čemer je kot \(\angle MPN\) ostri kot, dolžini stranic \(MP\) in \(NP\) pa sta v razmerju \(2 : 1\). Izračunajte velikost kota \(\angle MPN\) in dolžini stranic \(MP\) in \(NP\). (5 točk)",
    r"a) \(\varphi = 120^\circ\) &nbsp; b) \(S = (2 + \sqrt{3})\ \mathrm{cm^2}\) &nbsp; c) približno 19,6 % &nbsp; d) \(\angle MPN = 60^\circ\), \(|MP| = 4\ \mathrm{cm}\), \(|NP| = 2\ \mathrm{cm}\)",
    [
        "## a)",
        ("@slika", _svg(220, 200, _krog, "Krog s tetivo MN in osenčenim manjšim krožnim odsekom")),
        ("sin " + U("φ", "2") + " = " + U("|MN|/2", "r") + " = " + U(K("3"), "2"), "Višina iz S razpolovi tetivo in središčni kot."),
        ("!φ = 120°", ""),
        "## b)",
        ("v = " + K("r<sup>2</sup> − 3") + " = 1 cm", "Oddaljenost tetive od središča."),
        ("!S = " + U("4 + 2" + K("3"), "2") + " · 1 = (2 + " + K("3") + ") cm<sup>2</sup>", "Osnovnici sta premer 4 cm in tetiva 2√3 cm."),
        "## c)",
        ("S<sub>kroga</sub> = 4π ≈ 12,57 cm<sup>2</sup>", ""),
        ("S<sub>odseka</sub> = " + U("r<sup>2</sup>π φ", "360°") + " − " + U("|MN| · v", "2") + " = " + U("4π", "3") + " − " + K("3") + " ≈ 2,46 cm<sup>2</sup>", "Izsek minus trikotnik MSN."),
        ("!" + U("2,46", "12,57") + " ≈ 19,6 %", ""),
        "## d)",
        ("!∠MPN = " + U("φ", "2") + " = 60°", "Obodni kot nad tetivo je polovica središčnega; ostri kot je na večjem loku."),
        ("|MN|<sup>2</sup> = (2x)<sup>2</sup> + x<sup>2</sup> − 2 · 2x · x · cos 60° = 3x<sup>2</sup>", "Kosinusni izrek, |NP| = x, |MP| = 2x."),
        ("3x<sup>2</sup> = 12  ⇒  x = 2", ""),
        ("!|MP| = 4 cm,  |NP| = 2 cm", ""),
    ],
)

POLE = [
    ("osnovna", 1, POLA1),
    ("visja", 1, POLA1),
    ("visja", 2, [vr2n1, vr2n2, vr2n3]),
]
