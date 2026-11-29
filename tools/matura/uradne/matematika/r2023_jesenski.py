# Jesenski rok 2023, prave pole RIC: M232-401-1-1, M232-401-1-2 (osnovna), M232-402-1-1, M232-402-1-2 (višja)
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M232-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, MEJA, SISTEM, naloga, tabela, mreza, krivulja, tocka, svg, MODRA, RDECA
from slike import trig_graf, poligon, krivulja_omejena, crta

LETO, ROK = 2023, "jesenski"
FUN = "/views/matematika/snov/funkcije/"
S2 = K("2")
S3 = K("3")

# =================================================================== IZPITNA POLA 1 (brez računala)
p1a1 = naloga(
    "A1", "mnozice", 2,
    r"V levem stolpcu preglednice je opis množice. V desni stolpec preglednice vpišite njeno moč."
    + tabela(["Opis množice", "Moč množice"], [[r"Množica \(\mathcal{A}\) je množica vseh sodih naravnih števil, manjših od 7.", ""],
                                              [r"Množica \(\mathcal{B}\) je množica vseh diagonal v pravilnem petkotniku.", ""]]),
    r"\(m(\mathcal{A}) = 3\), \(m(\mathcal{B}) = 5\)",
    [
        ("!A = {2, 4, 6},  m(A) = 3", "Moč množice je število njenih elementov."),
        ("!m(B) = " + U("5 · (5 − 3)", "2") + " = 5", "Število diagonal n-kotnika je n(n − 3)/2."),
    ],
)

p1a2 = naloga(
    "A2", "algebrski_izrazi_enacbe_neenacbe", 3,
    r"Rešite enačbo \(3|x + 3| = 2|x + 3| + 8\).",
    r"\(x_1 = -11\), \(x_2 = 5\)",
    [
        ("|x + 3| = 8", "Izraz |x + 3| obravnavamo kot neznanko: 3t = 2t + 8."),
        ("x + 3 = 8  ali  x + 3 = −8", ""),
        ("!x<sub>1</sub> = −11,  x<sub>2</sub> = 5", ""),
    ],
)

p1a3 = naloga(
    "A3", "statistika", 3,
    r"V skupini je 6 fantov in 3 deklice. Povprečna starost fantov je 10 let, povprečna starost deklic pa 7 let. Kolikšna je povprečna starost te skupine otrok?",
    r"9 let",
    [
        ("vsota starosti: 6 · 10 + 3 · 7 = 81", "Iz povprečja dobimo vsoto: povprečje · število."),
        ("!x̄ = " + U("81", "9") + " = 9 let", ""),
    ],
)

p1a4 = naloga(
    "A4", "funkcije", 3,
    r"Naj bo \(\alpha\) oster kot in naj velja \(\sin\alpha = \dfrac{1}{4}\). Izračunajte \(\cos\alpha\) in \(\tan\alpha\).",
    r"\(\cos\alpha = \dfrac{\sqrt{15}}{4}\), \(\tan\alpha = \dfrac{\sqrt{15}}{15}\)",
    [
        ("cos<sup>2</sup> α = 1 − " + U("1", "16") + " = " + U("15", "16"), "sin²α + cos²α = 1."),
        ("!cos α = " + U(K("15"), "4"), "Za oster kot je kosinus pozitiven."),
        ("!tan α = " + U("sin α", "cos α") + " = " + U("1", K("15")) + " = " + U(K("15"), "15"), ""),
    ],
    snov=FUN + "kotne_razlaga.html",
)

p1a5 = naloga(
    "A5", "funkcije", 2,
    r"Zapišite teme kvadratne funkcije \(f(x) = 4x^2 - 4x + 4\).",
    r"\(T\left(\dfrac{1}{2}, 3\right)\)",
    [
        ("p = −" + U("b", "2a") + " = " + U("4", "8") + " = " + U("1", "2"), ""),
        ("!q = f(" + U("1", "2") + ") = 1 − 2 + 4 = 3,  T(" + U("1", "2") + ", 3)", ""),
    ],
    snov=FUN + "kvadratna_razlaga.html",
)

p1a6 = naloga(
    "A6", "funkcije", 2,
    r"Rešite enačbo \(\log_x 32 = 5\).",
    r"\(x = 2\)",
    [
        ("x<sup>5</sup> = 32", "Definicija logaritma."),
        ("!x = 2", "Osnova logaritma mora biti pozitivna in različna od 1."),
    ],
    snov=FUN + "logaritemska_razlaga.html",
)

p1a7 = naloga(
    "A7", "diferencialni_racun", 2,
    r"Izračunajte odvod funkcije \(f(x) = \ln(2x + 5)\).",
    r"\(f'(x) = \dfrac{2}{2x + 5}\)",
    [
        ("!f′(x) = " + U("1", "2x + 5") + " · 2 = " + U("2", "2x + 5"), "Odvod posredne funkcije: (ln u)′ = u′/u."),
    ],
)

p1a8 = naloga(
    "A8", "stevilske_mnozice", 3,
    r"V srednjem stolpcu tabele napišite znak \(<\), \(>\) ali \(=\) tako, da bo v posamezni vrstici izjava pravilna."
    + tabela(["", "Znak", ""], [[r"\(1 + \dfrac{1}{4}\)", "", r"\(2 - \dfrac{4}{5}\)"], [r"\(\sin 120°\)", "", r"\(\sin 150°\)"],
                                [r"\(\dbinom{7}{3}\)", "", r"\(\dbinom{7}{4}\)"]]),
    r"\(>\), \(>\), \(=\)",
    [
        ("!" + U("5", "4") + " = 1,25 > 1,2 = " + U("6", "5"), ""),
        ("!sin 120° = " + U(S3, "2") + " > " + U("1", "2") + " = sin 150°", ""),
        ("!(7 nad 3) = (7 nad 4) = 35", "Simetrija binomskih simbolov: (n nad k) = (n nad n − k)."),
    ],
)

p1b1 = naloga(
    "B1", "vektorji_ravnina_prostor", 8,
    r"Dani so vektorji \(\vec{a} = (4, -3, 1)\), \(\vec{b} = (-2, 5, 3)\) in \(\vec{c} = (x, 2, 4)\)."
    r"<br>1.1. Izračunajte \(2\vec{a} + \vec{b}\). (2 točki)"
    r"<br>1.2. Izračunajte \(\vec{a} \cdot \vec{b}\). (2 točki)"
    r"<br>1.3. Izračunajte dolžino vektorja \(\vec{b}\). (2 točki)"
    r"<br>1.4. Določite \(x\) tako, da bosta vektorja \(\vec{a}\) in \(\vec{c}\) pravokotna. (2 točki)",
    r"1.1. \((6, -1, 5)\) &nbsp; 1.2. \(-20\) &nbsp; 1.3. \(\sqrt{38}\) &nbsp; 1.4. \(x = \dfrac{1}{2}\)",
    [
        "## 1.1",
        ("!2a + b = (8, −6, 2) + (−2, 5, 3) = (6, −1, 5)", ""),
        "## 1.2",
        ("!a · b = −8 − 15 + 3 = −20", "Vsota produktov istoležnih komponent."),
        "## 1.3",
        ("!|b| = " + K("4 + 25 + 9") + " = " + K("38"), ""),
        "## 1.4",
        ("a · c = 4x − 6 + 4 = 0", "Pravokotna vektorja imata skalarni produkt 0."),
        ("!x = " + U("1", "2"), ""),
    ],
)

p1b2 = naloga(
    "B2", "stevilske_mnozice", 7,
    r"V preglednici določite pravilnost (resničnost) ali nepravilnost (neresničnost) izjav tako, da v posamezni vrstici obkrožite DA, če je izjava pravilna, ali NE, "
    r"če izjava ni pravilna."
    + tabela(["Izjava", "DA / NE"], [[r"\(\mathrm{i}^2 = -1\)", ""], [r"\(|3 - 4\mathrm{i}| = 25\)", ""], [r"\(\overline{3 - 4\mathrm{i}} = 3 + 4\mathrm{i}\)", ""],
                                     [r"\(\mathrm{i}^{2022} = -1\)", ""], [r"\(\mathrm{Im}(3 - 4\mathrm{i}) = -4\mathrm{i}\)", ""], [r"\(\mathrm{Re}(3 - 4\mathrm{i}) = 3\)", ""],
                                     [r"\(25(3 - 4\mathrm{i})^{-1} = 3 + 4\mathrm{i}\)", ""]]),
    "DA, NE, DA, DA, NE, DA, DA",
    [
        ("!i<sup>2</sup> = −1: DA", "Definicija imaginarne enote."),
        ("!|3 − 4i| = " + K("9 + 16") + " = 5: NE", ""),
        ("!konjugirano število 3 + 4i: DA", ""),
        ("!i<sup>2022</sup> = i<sup>2</sup> = −1: DA", "2022 = 4 · 505 + 2."),
        ("!Im(3 − 4i) = −4 (realno število): NE", "Imaginarni del je realno število, brez i."),
        ("!Re(3 − 4i) = 3: DA", ""),
        ("!" + U("25", "3 − 4i") + " = " + U("25(3 + 4i)", "25") + " = 3 + 4i: DA", "Razširimo s konjugirano vrednostjo."),
    ],
)

p1b3 = naloga(
    "B3", "potence_koreni", 5,
    r"Naj bosta \(a\) in \(b\) poljubni realni števili, \(a > 0\) in \(b \ne 0\). Vsak izraz v levem stolpcu preglednice je enak enemu izrazu v desnem stolpcu. "
    r"Izrazi v desnem stolpcu so označeni s črkami od A do L. V preglednici v za to namenjen prostor vpišite črko izraza, ki je enak izrazu v levem stolpcu "
    r"preglednice (prva vrstica je že izpolnjena)."
    + tabela(["Izraz", "Črka"], [[r"\(a^0\)", "L"], [r"\((ab^2)^2\)", ""], [r"\((a + b^2)^2\)", ""], [r"\((ab^2) : (ab)^3\)", ""],
                                 [r"\(\sqrt{a} \cdot \sqrt[3]{ab}\)", ""], [r"\(\sqrt{b^2}\)", ""]])
    + r"(A) \(ab^4\) &nbsp; (B) \(b\) &nbsp; (C) \(|b|\) &nbsp; (D) \(a^2b^4\) &nbsp; (E) \(a^{-2}b^{-1}\) &nbsp; (F) \(a^{\frac{5}{6}}b^{\frac{1}{3}}\) &nbsp; "
    r"(G) \(a^2 + 2ab^2 + b^4\) &nbsp; (H) \(\sqrt[5]{a^5b^5}\) &nbsp; (I) \(a^2 + b^4\) &nbsp; (J) \(a^{-3}b^{-1}\) &nbsp; (K) \(-1\) &nbsp; (L) \(1\)",
    "D, G, E, F, C",
    [
        ("!(ab<sup>2</sup>)<sup>2</sup> = a<sup>2</sup>b<sup>4</sup>: D", "Potenciramo vsak faktor."),
        ("!(a + b<sup>2</sup>)<sup>2</sup> = a<sup>2</sup> + 2ab<sup>2</sup> + b<sup>4</sup>: G", "Kvadrat vsote."),
        ("!" + U("ab<sup>2</sup>", "a<sup>3</sup>b<sup>3</sup>") + " = a<sup>−2</sup>b<sup>−1</sup>: E", "Pri deljenju eksponente odštejemo."),
        ("!a<sup>1/2</sup> · a<sup>1/3</sup>b<sup>1/3</sup> = a<sup>5/6</sup>b<sup>1/3</sup>: F", "1/2 + 1/3 = 5/6."),
        ("!" + K("b<sup>2</sup>") + " = |b|: C", "Kvadratni koren je nenegativen, b pa je lahko negativen."),
    ],
)

p1b4 = naloga(
    "B4", "funkcije", 7,
    r"Rešite enačbo \(\log(15 - x) + \log(-x) = 2\).",
    r"\(x = -5\)",
    [
        ("pogoja: 15 − x > 0 in −x > 0  ⇒  x < 0", "Logaritem je definiran le za pozitivne argumente."),
        ("log((15 − x)(−x)) = 2 = log 100", "Vsota logaritmov je logaritem produkta."),
        ("(15 − x)(−x) = 100  ⇒  x<sup>2</sup> − 15x − 100 = 0", ""),
        ("(x − 20)(x + 5) = 0", ""),
        ("!x = −5", "x = 20 ne ustreza pogoju x < 0."),
    ],
    snov=FUN + "logaritemska_razlaga.html",
)

p1b5 = naloga(
    "B5", "funkcije", 6,
    r"Dana je funkcija s predpisom \(f(x) = \dfrac{2 - x}{x + 2}\). Zapišite definicijsko območje funkcije \(f\). Zapišite enačbo vodoravne asimptote funkcije \(f\). "
    r"Poiščite predpis inverzne funkcije \(f^{-1}\). Zapišite zalogo vrednosti funkcije \(f\).",
    r"\(D_f = \mathbb{R} \setminus \{-2\}\), \(y = -1\), \(f^{-1}(x) = \dfrac{2 - 2x}{x + 1}\), \(Z_f = \mathbb{R} \setminus \{-1\}\)",
    [
        ("!D<sub>f</sub> = ℝ \\ {−2}", "Imenovalec ne sme biti 0."),
        ("!y = −1", "Enaki stopnji: kvocient vodilnih koeficientov −1/1."),
        ("y = " + U("2 − x", "x + 2") + "  ⇒  xy + 2y = 2 − x  ⇒  x(y + 1) = 2 − 2y", "Izrazimo x."),
        ("!f<sup>−1</sup>(x) = " + U("2 − 2x", "x + 1"), "Zamenjamo x in y."),
        ("!Z<sub>f</sub> = D<sub>f<sup>−1</sup></sub> = ℝ \\ {−1}", "Zaloga vrednosti f je definicijsko območje inverzne funkcije."),
    ],
    snov=FUN + "racionalna_razlaga.html",
)


def _p1b6(X, Y):
    a = 1
    return (f'<polygon points="{" ".join(f"{X(x / 40):.1f},{Y(math.exp(x / 40)):.1f}" for x in range(41))} {X(0):.1f},{Y(math.e):.1f}" fill="{MODRA}" fill-opacity="0.2" stroke="none"/>'
            + krivulja(X, Y, lambda x: math.exp(a * x), -3, 1.6) + crta(X, Y, -3, math.e, 3, math.e, RDECA, False, 2)
            + tocka(X, Y, 0, 1, "", 0, 0) + tocka(X, Y, 1, math.e, "(1/a, e)", 6, -6)
            + f'<text x="{X(3) - 20:.1f}" y="{Y(math.e) + 14:.1f}" font-size="11" fill="{RDECA}">y = e</text>')


p1b6 = naloga(
    "B6", "integralski_racun", 7,
    r"Naj bo \(a\) pozitivno realno število. V istem koordinatnem sistemu skicirajte graf funkcije \(f(x) = \mathrm{e}^{ax}\) in premico \(y = \mathrm{e}\). "
    r"Izračunajte ploščino lika, ki ga omejujejo graf funkcije \(f\), premica \(y = \mathrm{e}\) in ordinatna os.",
    r"\(S = \dfrac{1}{a}\)",
    [
        ("@slika", mreza((-3, 3), (-1, 4), _p1b6, sirina=280)),
        (None, "Skica za a = 1: naraščajoča eksponentna funkcija skozi (0, 1)."),
        ("e<sup>ax</sup> = e  ⇒  x = " + U("1", "a"), "Presečišče grafa in premice."),
        ("S = " + INT("1/a", "0") + " (e − e<sup>ax</sup>) dx = [ex − " + U("1", "a") + "e<sup>ax</sup>]" + MEJA("1/a", "0"), "Premica je nad grafom."),
        ("= " + U("e", "a") + " − " + U("e", "a") + " + " + U("1", "a"), ""),
        ("!S = " + U("1", "a"), ""),
    ],
)

# ------------------------------------------------------------------- C) višja raven, pola 1
vr1c1 = naloga(
    "C1", "diferencialni_racun", 11,
    r"Dana je funkcija \(f(x) = x \cdot \mathrm{e}^{2x}\)."
    r"<br>1.1. Poiščite prvi odvod dane funkcije \(f'(x)\) in pokažite, da je drugi odvod \(f''(x) = 2\mathrm{e}^{2x}(2x + 2)\). (2 točki)"
    r"<br>1.2. Zapišite vrednosti realnih števil \(a\), \(b\), \(c\) in \(d\), da bodo za funkcijo \(f\) veljale naslednje trditve: število stacionarnih točk funkcije "
    r"\(f\) je \(a\); \(f\) narašča na intervalu \([b, \infty)\) in pada na \((-\infty, b]\); \(f\) je konkavna na intervalu \((-\infty, c]\) in konveksna na "
    r"\([c, \infty)\); \(\lim\limits_{x \to -\infty} f(x) = d\). (4 točke)"
    r"<br>1.3. Naj bo \(f'''(x)\) tretji odvod funkcije \(f\) (odvod drugega odvoda) in \(f^{(4)}(x)\) njen četrti odvod. Poiščite \(f'''(x)\) in pokažite, da je "
    r"\(f^{(4)}(x) = 8\mathrm{e}^{2x}(2x + 4)\). (2 točki)"
    r"<br>1.4. Postavite domnevo za \(n\)-ti odvod funkcije \(f^{(n)}(x)\) in jo dokažite s popolno indukcijo. (3 točke)",
    r"1.1. \(f'(x) = \mathrm{e}^{2x}(2x + 1)\) &nbsp; 1.2. \(a = 1\), \(b = -\dfrac{1}{2}\), \(c = -1\), \(d = 0\) &nbsp; "
    r"1.3. \(f'''(x) = 4\mathrm{e}^{2x}(2x + 3)\) &nbsp; 1.4. \(f^{(n)}(x) = 2^{n-1}\mathrm{e}^{2x}(2x + n)\)",
    [
        "## 1.1",
        ("!f′(x) = e<sup>2x</sup> + 2xe<sup>2x</sup> = e<sup>2x</sup>(2x + 1)", "Odvod produkta; (e^(2x))′ = 2e^(2x)."),
        ("f″(x) = 2e<sup>2x</sup>(2x + 1) + 2e<sup>2x</sup>", ""),
        ("!= 2e<sup>2x</sup>(2x + 2)", ""),
        "## 1.2",
        ("f′(x) = 0  ⇔  x = −" + U("1", "2"), "e^(2x) > 0 za vsak x."),
        ("!a = 1,  b = −" + U("1", "2"), "Odvod je negativen levo od −1/2 in pozitiven desno."),
        ("!c = −1", "f″ = 0 pri x = −1; levo je f″ < 0 (konkavna), desno f″ > 0 (konveksna)."),
        ("!d = " + "lim x e<sup>2x</sup> = 0", "Eksponentna funkcija pada proti 0 hitreje, kot x raste po absolutni vrednosti."),
        "## 1.3",
        ("!f‴(x) = 4e<sup>2x</sup>(2x + 2) + 4e<sup>2x</sup> = 4e<sup>2x</sup>(2x + 3)", ""),
        ("!f<sup>(4)</sup>(x) = 8e<sup>2x</sup>(2x + 3) + 8e<sup>2x</sup> = 8e<sup>2x</sup>(2x + 4)", ""),
        "## 1.4",
        ("!domneva: f<sup>(n)</sup>(x) = 2<sup>n−1</sup>e<sup>2x</sup>(2x + n)", "Vzorec: 1, 2, 4, 8 pred e^(2x) in prištevek 1, 2, 3, 4."),
        ("n = 1: 2<sup>0</sup>e<sup>2x</sup>(2x + 1) = f′(x) ✓", "Baza indukcije."),
        ("f<sup>(n+1)</sup>(x) = 2<sup>n−1</sup>(2e<sup>2x</sup>(2x + n) + 2e<sup>2x</sup>)", "Indukcijski korak: odvajamo predpostavko za n."),
        ("!= 2<sup>n</sup>e<sup>2x</sup>(2x + n + 1)", "To je domneva za n + 1, zato velja za vsa naravna števila."),
    ],
)


def _arcsin(X, Y):
    return (krivulja(X, Y, lambda x: -math.pi / 4 + math.asin(max(-1, min(1, x))), -1, 1)
            + tocka(X, Y, -1, -3 * math.pi / 4, "(−1, −3π/4)", -70, 4) + tocka(X, Y, 1, math.pi / 4, "(1, π/4)", 6, -2)
            + tocka(X, Y, math.sqrt(2) / 2, 0, "√2/2", 2, 14))


vr1c2 = naloga(
    "C2", "funkcije", 9,
    r"Dani sta funkciji \(f(x) = -\dfrac{\pi}{4} + \arcsin x\) in \(g(x) = \cos x\)."
    r"<br>2.1. Narišite graf funkcije \(f\) v dani koordinatni sistem. (3 točke)"
    r"<br>2.2. Izračunajte \((f \circ g)\left(\dfrac{\pi}{20}\right)\). (2 točki)"
    r"<br>2.3. Rešite enačbo \(g(x) - g(2x) + g(3x) = 1\). (4 točke)",
    r"2.1. \(D_f = [-1, 1]\), \(Z_f = \left[-\dfrac{3\pi}{4}, \dfrac{\pi}{4}\right]\) &nbsp; 2.2. \(\dfrac{\pi}{5}\) &nbsp; "
    r"2.3. \(x = \dfrac{\pi}{2} + k\pi\), \(x = 2k\pi\), \(x = \pm\dfrac{2\pi}{3} + 2k\pi\), \(k \in \mathbb{Z}\)",
    [
        "## 2.1",
        ("D<sub>f</sub> = [−1, 1],  Z<sub>f</sub> = [−" + U("3π", "4") + ", " + U("π", "4") + "]", "Graf arcsin x premaknemo za π/4 navzdol."),
        ("@slika", mreza((-3, 3), (-3, 2), _arcsin, sirina=300)),
        "## 2.2",
        ("cos " + U("π", "20") + " = sin(" + U("π", "2") + " − " + U("π", "20") + ") = sin " + U("9π", "20"), "cos x = sin(π/2 − x)."),
        ("arcsin(sin " + U("9π", "20") + ") = " + U("9π", "20"), "9π/20 leži v [−π/2, π/2]."),
        ("!(f ∘ g)(" + U("π", "20") + ") = −" + U("π", "4") + " + " + U("9π", "20") + " = " + U("π", "5"), ""),
        "## 2.3",
        ("cos x + cos 3x = 2 cos 2x cos x", "Formula za vsoto kosinusov."),
        ("2 cos 2x cos x − cos 2x − 1 = 0", ""),
        ("(2cos<sup>2</sup> x − 1)(2 cos x − 1) − 1 = 4cos<sup>3</sup> x − 2cos<sup>2</sup> x − 2 cos x = 0", "cos 2x = 2cos²x − 1."),
        ("2 cos x (2 cos x + 1)(cos x − 1) = 0", ""),
        ("!cos x = 0:  x = " + U("π", "2") + " + kπ", ""),
        ("!cos x = −" + U("1", "2") + ":  x = ±" + U("2π", "3") + " + 2kπ", ""),
        ("!cos x = 1:  x = 2kπ,  k ∈ ℤ", ""),
    ],
    snov=FUN + "kotne_razlaga.html",
)

# =================================================================== IZPITNA POLA 2 (z računalom)
p2a1 = naloga(
    "A1", "algebrski_izrazi_enacbe_neenacbe", 3,
    r"Razčlenite izraza: \((2a - 3)^2\) in \((a + 2)^3\).",
    r"\(4a^2 - 12a + 9\), \(a^3 + 6a^2 + 12a + 8\)",
    [
        ("!(2a − 3)<sup>2</sup> = 4a<sup>2</sup> − 12a + 9", "(x − y)² = x² − 2xy + y²."),
        ("!(a + 2)<sup>3</sup> = a<sup>3</sup> + 6a<sup>2</sup> + 12a + 8", "(x + y)³ = x³ + 3x²y + 3xy² + y³."),
    ],
)

p2a2 = naloga(
    "A2", "geometrijski_liki_telesa", 2,
    r"Prostornina stožca meri 64. Izračunajte polmer stožca, če je njegova višina 4.",
    r"\(r = \sqrt{\dfrac{48}{\pi}} \approx 3{,}91\)",
    [
        (U("πr<sup>2</sup> · 4", "3") + " = 64  ⇒  r<sup>2</sup> = " + U("48", "π"), "V = πr²v/3."),
        ("!r = " + K(U("48", "π")) + " ≈ 3,91", ""),
    ],
)

p2a3 = naloga(
    "A3", "funkcije", 3,
    r"Dan je polinom \(p(x) = 3(x - 1)^3(x + 2)^2\). V preglednici zapišite lastnosti polinoma. Glejte prvo vrstico."
    + tabela(["Lastnost", ""], [["ničla lihe stopnje", r"\(x = 1\)"], ["vodilni člen polinoma", ""], ["stopnja polinoma", ""], ["začetna vrednost polinoma", ""]]),
    r"vodilni člen \(3x^5\), stopnja 5, začetna vrednost \(-12\)",
    [
        ("!vodilni člen: 3 · x<sup>3</sup> · x<sup>2</sup> = 3x<sup>5</sup>", "Zmnožimo vodilne člene faktorjev."),
        ("!stopnja: 5", ""),
        ("!p(0) = 3 · (−1)<sup>3</sup> · 2<sup>2</sup> = −12", ""),
    ],
    snov=FUN + "polinomska_razlaga.html",
)

p2a4 = naloga(
    "A4", "diferencialni_racun", 2,
    r"Izračunajte natančno vrednost smernega koeficienta premice \(y = kx + 2\), ki je vzporedna s tangento na graf funkcije \(f(x) = x^3 + 2x^2 + 4\) v točki z absciso "
    r"\(x_0 = -2{,}1\).",
    r"\(k = 4{,}83\)",
    [
        ("f′(x) = 3x<sup>2</sup> + 4x", "Vzporedni premici imata enak smerni koeficient; tangenta ima k = f′(x₀)."),
        ("!k = f′(−2,1) = 13,23 − 8,4 = 4,83", ""),
    ],
)

p2a5 = naloga(
    "A5", "algebrski_izrazi_enacbe_neenacbe", 2,
    r"Izrazite \(G_0\) iz formule \(G_n = G_0 + \dfrac{G_0 \cdot p \cdot n}{100}\).",
    r"\(G_0 = \dfrac{100\,G_n}{100 + pn}\)",
    [
        ("G<sub>n</sub> = G<sub>0</sub>(1 + " + U("pn", "100") + ")", "Izpostavimo G₀."),
        ("!G<sub>0</sub> = " + U("G<sub>n</sub>", "1 + " + U("pn", "100")) + " = " + U("100G<sub>n</sub>", "100 + pn"), ""),
    ],
)

p2a6 = naloga(
    "A6", "geometrijski_liki_telesa", 3,
    r"V rombu \(ABCD\) merita stranica 10 in višina 7. Izračunajte velikosti kotov ob osnovnici.",
    r"\(\alpha \approx 44{,}43° = 44°\,25'\,37''\), \(\beta \approx 135{,}57° = 135°\,34'\,23''\)",
    [
        ("sin α = " + U("v", "a") + " = " + U("7", "10"), "Višina, stranica in del osnovnice tvorijo pravokotni trikotnik."),
        ("!α ≈ 44,43° = 44° 25′ 37″", ""),
        ("!β = 180° − α ≈ 135,57° = 135° 34′ 23″", "Sosednja kota v paralelogramu se dopolnjujeta do 180°."),
    ],
)

p2a7 = naloga(
    "A7", "funkcije", 3,
    r"Zapišite definicijsko območje vsake od funkcij v preglednici. Glejte prvi rešen primer."
    + tabela(["Funkcija", "Definicijsko območje"], [[r"\(f_1(x) = \log_3(x - 2)\)", r"\((2, \infty)\)"], [r"\(f_2(x) = 3x - 2\)", ""], [r"\(f_3(x) = x^{-1}\)", ""],
                                                   [r"\(f_4(x) = \sqrt{x - 1}\)", ""]]),
    r"\(\mathbb{R}\), \(\mathbb{R} \setminus \{0\}\), \([1, \infty)\)",
    [
        ("!D<sub>f<sub>2</sub></sub> = ℝ", "Linearna funkcija je definirana povsod."),
        ("!D<sub>f<sub>3</sub></sub> = ℝ \\ {0}", "x⁻¹ = 1/x."),
        ("!D<sub>f<sub>4</sub></sub> = [1, ∞)", "x − 1 ≥ 0."),
    ],
)

p2a8 = naloga(
    "A8", "algebrski_izrazi_enacbe_neenacbe", 2,
    r"Dana je kvadratna enačba \(3x^2 + mx - 4 = 0\). Izračunajte vrednost parametra \(m\), da bo vsota rešitev enačbe enaka 2.",
    r"\(m = -6\)",
    [
        ("x<sub>1</sub> + x<sub>2</sub> = −" + U("b", "a") + " = −" + U("m", "3") + " = 2", "Vietovo pravilo."),
        ("!m = −6", ""),
    ],
)

p2b1 = naloga(
    "B1", "stoznice", 7,
    r"V ravnini sta dani točki \(A(1, 5)\) in \(B(3, 1)\)."
    r"<br>1.1. Izračunajte razdaljo med točkama \(A\) in \(B\). (2 točki)"
    r"<br>1.2. Zapišite enačbo krožnice, če sta točki \(A\) in \(B\) krajišči njenega premera. Izračunajte ploščino dobljenega kroga. Rezultat zaokrožite na tri decimalke. (5 točk)",
    r"1.1. \(2\sqrt{5} \approx 4{,}472\) &nbsp; 1.2. \((x - 2)^2 + (y - 3)^2 = 5\), \(S = 5\pi \approx 15{,}708\)",
    [
        "## 1.1",
        ("!d(A, B) = " + K("2<sup>2</sup> + 4<sup>2</sup>") + " = 2" + K("5") + " ≈ 4,472", ""),
        "## 1.2",
        ("S(2, 3),  r = " + K("5"), "Središče je razpolovišče daljice AB, polmer polovica njene dolžine."),
        ("!(x − 2)<sup>2</sup> + (y − 3)<sup>2</sup> = 5", ""),
        ("!S = πr<sup>2</sup> = 5π ≈ 15,708", ""),
    ],
)

p2b2 = naloga(
    "B2", "funkcije,diferencialni_racun,integralski_racun", 8,
    r"Funkcija \(f\) je dana s predpisom \(f(x) = 2\sin x - 1\)."
    r"<br>2.1. V danem koordinatnem sistemu narišite graf funkcije \(f\). (3 točke)"
    r"<br>2.2. Izračunajte odvod \(f'(x)\). (2 točki)"
    r"<br>2.3. Izračunajte nedoločeni integral \(\displaystyle\int f(x)\,\mathrm{d}x\). (3 točke)",
    r"2.2. \(f'(x) = 2\cos x\) &nbsp; 2.3. \(-2\cos x - x + C\)",
    [
        "## 2.1",
        ("@slika", trig_graf([(lambda x: 2 * math.sin(x) - 1, MODRA)], (-5, 5), (-3, 2), sirina=460, visina=170)),
        (None, "Graf sinusa raztegnemo s faktorjem 2 in premaknemo za 1 navzdol. Ničle: π/6 + 2kπ in 5π/6 + 2kπ; maksimum 1 pri π/2, minimum −3 pri 3π/2."),
        "## 2.2",
        ("!f′(x) = 2 cos x", ""),
        "## 2.3",
        ("!∫ (2 sin x − 1) dx = −2 cos x − x + C", ""),
    ],
    snov=FUN + "kotne_razlaga.html",
)


def _trapez():
    return poligon([(30, 160), (330, 160), (190, 30), (30, 30)],
                   [(22, 178, "A"), (332, 178, "B"), (190, 22, "C"), (22, 24, "D"), (170, 178, "32"), (8, 100, "15"), (292, 150, "50°")],
                   sirina=360, visina=190)


p2b3 = naloga(
    "B3", "geometrijski_liki_telesa", 7,
    r"Na sliki je trapez \(ABCD\), ki ima za notranja kota pri ogliščih \(A\) in \(D\) pravi kot, kot \(\angle ABC = 50°\), stranica \(a = |AB|\) je dolga 32 enot, "
    r"stranica \(d = |AD|\) pa 15 enot. (Slika ni narisana v merilu.)" + _trapez()
    + r"Izračunajte dolžino stranice \(b = |BC|\), ploščino trapeza in dolžino diagonale \(e = |AC|\). Rezultate zaokrožite na eno decimalko.",
    r"\(b \approx 19{,}6\), \(S \approx 385{,}6\), \(e \approx 24{,}5\)",
    [
        ("!b = " + U("15", "sin 50°") + " ≈ 19,6", "Višina iz C (dolga 15) in krak b tvorita pravokotni trikotnik s kotom 50° pri B."),
        ("c = 32 − " + U("15", "tan 50°") + " ≈ 19,41", "Od osnovnice a odštejemo projekcijo kraka b."),
        ("!S = " + U("a + c", "2") + " · d ≈ 385,6", ""),
        ("!e = " + K("c<sup>2</sup> + d<sup>2</sup>") + " ≈ 24,5", "Trikotnik ACD je pravokoten s pravim kotom pri D."),
    ],
)

p2b4 = naloga(
    "B4", "zaporedja_vrste", 5,
    r"V preglednici so zapisani po štirje začetni členi štirih zaporedij. Natanko eno od njih je aritmetično in natanko eno je geometrijsko zaporedje. Za vsako zaporedje "
    r"v desnem stolpcu napišite, ali je zaporedje aritmetično (A), geometrijsko (G) ali nič od tega (N). (Glejte primer v prvi vrstici.)"
    + tabela(["Zaporedje", "A / G / N"], [[r"\(\dfrac{1}{2}, \dfrac{2}{3}, \dfrac{3}{4}, \dfrac{4}{5}, \ldots\)", "N"], [r"\(11, 111, 1111, 11111, \ldots\)", ""],
                                         [r"\(2, \dfrac{3}{2}, \dfrac{9}{8}, \dfrac{27}{32}, \ldots\)", ""], [r"\(4, -1, -6, -11, \ldots\)", ""]])
    + r"Za geometrijsko zaporedje v preglednici izračunajte vsoto vseh (neskončno mnogo) členov.",
    r"N, G, A; vsota \(8\)",
    [
        ("!11, 111, 1111, …: N", "Razlike (100, 1000, …) niso enake, tudi količniki ne."),
        ("!2, " + U("3", "2") + ", " + U("9", "8") + ", …: G,  q = " + U("3", "4"), ""),
        ("!4, −1, −6, −11, …: A,  d = −5", ""),
        ("!S = " + U("a<sub>1</sub>", "1 − q") + " = " + U("2", "1/4") + " = 8", "Geometrijska vrsta konvergira, ker je |q| < 1."),
    ],
)

p2b5 = naloga(
    "B5", "kombinatorika,verjetnostni_racun", 8,
    r"V razredu z 28 učenci je 12 deklet in 16 fantov. Trem fantom je ime Anže."
    r"<br>5.1. Učitelj bo za spraševanje naključno izbral enega učenca (dekle ali fanta) v razredu. Izračunajte verjetnost dogodka \(A\), da bo naključno vprašanemu "
    r"učencu ime Anže. (1 točka)"
    r"<br>5.2. Učitelj bo za spraševanje naključno izbral dva fanta v razredu. Izračunajte verjetnost dogodka \(B\), da bo natanko enemu od njih ime Anže. (3 točke)"
    r"<br>5.3. Učitelj bo za spraševanje naključno izbral tri učence v razredu. Izračunajte verjetnost dogodka \(C\), da bosta v naključno izbrani trojici zastopana oba "
    r"spola. (4 točke)",
    r"5.1. \(\dfrac{3}{28} \approx 0{,}107\) &nbsp; 5.2. \(\dfrac{13}{40} = 0{,}325\) &nbsp; 5.3. \(\dfrac{16}{21} \approx 0{,}762\)",
    [
        "## 5.1",
        ("!P(A) = " + U("3", "28") + " ≈ 0,107", ""),
        "## 5.2",
        ("vsi izidi: (16 nad 2) = 120,  ugodni: 3 · 13 = 39", "En Anže (3 možnosti) in en fant, ki ni Anže (13 možnosti)."),
        ("!P(B) = " + U("39", "120") + " = " + U("13", "40") + " = 0,325", ""),
        "## 5.3",
        ("vsi izidi: (28 nad 3) = 3276", ""),
        ("ugodni: 12 · (16 nad 2) + (12 nad 2) · 16 = 1440 + 1056 = 2496", "Eno dekle in dva fanta ali dve dekleti in en fant."),
        ("!P(C) = " + U("2496", "3276") + " = " + U("16", "21") + " ≈ 0,762", ""),
    ],
)


def _krogi():
    R, r = 3, 6 * math.sqrt(3) - 9
    s, cx, cy = 45, 150, 145
    d = [f'<circle cx="{cx}" cy="{cy}" r="{R * s}" fill="none" stroke="currentColor" stroke-width="1.6"/>']
    sred = []
    for k in range(3):
        a = math.radians(90 + 120 * k)
        x, y = cx + (R - r) * s * math.cos(a), cy - (R - r) * s * math.sin(a)
        sred.append((x, y))
        d.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * s:.1f}" fill="none" stroke="currentColor" stroke-width="1.4"/><circle cx="{x:.1f}" cy="{y:.1f}" r="2.5" fill="currentColor"/>')
    d.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in sred)}" fill="none" stroke="currentColor" stroke-width="0.8"/>')
    d.append(f'<circle cx="{cx}" cy="{cy}" r="3" fill="currentColor"/>')
    return svg(300, 290, "".join(d), "Trije manjši krogi v velikem krogu")


p2b6 = naloga(
    "B6", "geometrijski_liki_telesa", 5,
    r"V krog s polmerom \(R\) vrišemo tri manjše kroge s polmerom \(r\) (glejte skico). Izračunajte polmer \(r\) manjšega kroga, če je \(R\) enak 3. Rezultat naj bo točen."
    + _krogi(),
    r"\(r = 3\left(2\sqrt{3} - 3\right) = 6\sqrt{3} - 9\)",
    [
        ("Središča manjših krogov tvorijo enakostranični trikotnik s stranico 2r.", "Sosednja manjša kroga se dotikata."),
        ("R − r = " + U("2", "3") + "v = " + U("2", "3") + " · " + U("2r" + S3, "2") + " = " + U("2r" + S3, "3"), "Središče velikega kroga je težišče trikotnika; težišče deli težiščnico v razmerju 2 : 1."),
        ("R = r(1 + " + U("2" + S3, "3") + ")  ⇒  r = " + U("3R", "3 + 2" + S3), ""),
        ("!r = " + U("9", "3 + 2" + S3) + " = " + U("9(2" + S3 + " − 3)", "12 − 9") + " = 3(2" + S3 + " − 3)", "Racionaliziramo imenovalec."),
    ],
)


# ------------------------------------------------------------------- C) višja raven, pola 2
def _kroznica_hiperbola(X, Y):
    return (f'<circle cx="{X(0):.1f}" cy="{Y(0):.1f}" r="{X(5) - X(0):.1f}" fill="none" stroke="{MODRA}" stroke-width="2"/>'
            + krivulja_omejena(X, Y, lambda x: 12 / x if x else None, -7, 7, -7, 7, RDECA)
            + tocka(X, Y, 4, 3, "D(4, 3)", 5, 4) + tocka(X, Y, 3, 4, "C(3, 4)", 5, -4)
            + tocka(X, Y, -4, -3, "A(−4, −3)", -62, 4) + tocka(X, Y, -3, -4, "B(−3, −4)", -26, 16))


vr2c1 = naloga(
    "C1", "stoznice,diferencialni_racun,integralski_racun", 11,
    r"Dani sta krivulji z enačbama \(x^2 + y^2 = 25\) in \(xy = 12\)."
    r"<br>1.1. Izračunajte presečišča krivulj in krivulji narišite v dani koordinatni sistem. (4 točke)"
    r"<br>1.2. Izračunajte kot, pod katerim se krivulji sekata v točki \(P(x_1, 3)\). (4 točke)"
    r"<br>1.3. Izračunajte prostornino vrtenine, ki nastane, ko krivuljo \(xy = 12\) zavrtimo okrog abscisne osi za 360° na intervalu \([4, 6]\). (3 točke)",
    r"1.1. \((4, 3)\), \((3, 4)\), \((-4, -3)\), \((-3, -4)\) &nbsp; 1.2. \(\varphi \approx 16{,}26°\) &nbsp; 1.3. \(V = 12\pi \approx 37{,}70\)",
    [
        "## 1.1",
        ("y = " + U("12", "x") + "  ⇒  x<sup>2</sup> + " + U("144", "x<sup>2</sup>") + " = 25", ""),
        ("x<sup>4</sup> − 25x<sup>2</sup> + 144 = 0  ⇒  x<sup>2</sup> = 16 ali x<sup>2</sup> = 9", "Bikvadratna enačba: t = x²."),
        ("!(4, 3), (−4, −3), (3, 4), (−3, −4)", ""),
        ("@slika", mreza((-7, 7), (-7, 7), _kroznica_hiperbola, sirina=300)),
        "## 1.2",
        ("P(4, 3)", "Na hiperboli: x = 12/3 = 4."),
        ("krožnica: 2x + 2yy′ = 0  ⇒  k<sub>1</sub> = −" + U("x", "y") + " = −" + U("4", "3"), "Implicitno odvajanje."),
        ("hiperbola: y = " + U("12", "x") + ",  y′ = −" + U("12", "x<sup>2</sup>") + "  ⇒  k<sub>2</sub> = −" + U("3", "4"), ""),
        ("tan φ = |" + U("k<sub>2</sub> − k<sub>1</sub>", "1 + k<sub>1</sub>k<sub>2</sub>") + "| = " + U("7/12", "2") + " = " + U("7", "24"), "Kot med krivuljama je kot med tangentama."),
        ("!φ ≈ 16,26°", ""),
        "## 1.3",
        ("V = π" + INT("6", "4") + " " + U("144", "x<sup>2</sup>") + " dx = 144π[−" + U("1", "x") + "]" + MEJA("6", "4"), ""),
        ("!V = 144π(" + U("1", "4") + " − " + U("1", "6") + ") = 12π ≈ 37,70", ""),
    ],
)

vr2c2 = naloga(
    "C2", "funkcije", 9,
    r"Naj bo \(p\) polinom tretje stopnje, za katerega velja \(p(-1) = -6\), \(p(0) = -2\), \(p(1) = -2\) in \(p(2) = 0\)."
    r"<br>2.1. Izračunajte koeficiente polinoma. (5 točk)"
    r"<br>2.2. Dokažite, da ima enačba \(p(x) = -1\) vsaj eno rešitev na intervalu \([1, 2]\). (2 točki)"
    r"<br>2.3. Z metodo bisekcije poiščite interval dolžine največ \(1/8\), na katerem leži rešitev enačbe \(p(x) + 1 = 0\). (2 točki)",
    r"2.1. \(p(x) = x^3 - 2x^2 + x - 2\) &nbsp; 2.3. \(\left[\dfrac{7}{4}, \dfrac{15}{8}\right]\)",
    [
        "## 2.1",
        ("p(x) = ax<sup>3</sup> + bx<sup>2</sup> + cx + d,  d = p(0) = −2", ""),
        (SISTEM("a + b + c = 0", "−a + b − c = −4", "8a + 4b + 2c = 2"), "p(1) = −2, p(−1) = −6, p(2) = 0."),
        ("2b = −4  ⇒  b = −2,  a + c = 2", "Seštejemo prvi dve enačbi."),
        ("8a + 2c = 10  ⇒  a = 1,  c = 1", ""),
        ("!p(x) = x<sup>3</sup> − 2x<sup>2</sup> + x − 2", ""),
        "## 2.2",
        ("f(x) = p(x) + 1:  f(1) = −1 < 0,  f(2) = 1 > 0", ""),
        ("!f je zvezna in na krajiščih intervala [1, 2] spremeni predznak, zato ima tam vsaj eno ničlo.", "Izrek o ničli zvezne funkcije (Bolzanov izrek)."),
        "## 2.3",
        ("f(" + U("3", "2") + ") = −" + U("5", "8") + " < 0  ⇒  [" + U("3", "2") + ", 2]", "Interval razpolovimo in obdržimo polovico, na kateri f spremeni predznak."),
        ("f(" + U("7", "4") + ") = −" + U("1", "64") + " < 0  ⇒  [" + U("7", "4") + ", 2]", ""),
        ("f(" + U("15", "8") + ") ≈ 0,44 > 0  ⇒  [" + U("7", "4") + ", " + U("15", "8") + "]", ""),
        ("![" + U("7", "4") + ", " + U("15", "8") + "]", "Dolžina intervala je 1/8."),
    ],
    snov=FUN + "polinomska_razlaga.html",
)

# =================================================================== POLE
POLE = [
    ("osnovna", 1, [p1a1, p1a2, p1a3, p1a4, p1a5, p1a6, p1a7, p1a8, p1b1, p1b2, p1b3, p1b4, p1b5, p1b6]),
    ("osnovna", 2, [p2a1, p2a2, p2a3, p2a4, p2a5, p2a6, p2a7, p2a8, p2b1, p2b2, p2b3, p2b4, p2b5, p2b6]),
    ("visja", 1, [p1b1, p1b2, p1b3, p1b4, p1b5, p1b6, vr1c1, vr1c2]),
    ("visja", 2, [p2b1, p2b2, p2b3, p2b4, p2b5, p2b6, vr2c1, vr2c2]),
]
