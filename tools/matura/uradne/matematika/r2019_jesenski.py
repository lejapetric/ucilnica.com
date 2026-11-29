# Jesenski rok 2019, prave pole RIC: M192-401-1-1 (osnovna), M192-402-1-1 in M192-402-1-2 (višja)
# Stara oblika mature: obe ravni imata enako izpitno polo 1 (12 nalog, 80 točk), višja raven še polo 2 (4 naloge, 40 točk).
# Besedila nalog so prepisana z uradnih pol, rešitve so preverjene z navodili za ocenjevanje (M192-401-1-3),
# postopki in razlage so naši.
import math
from lib import U, K, INT, MEJA, LIM, BINOM, SISTEM, naloga, tabela, mreza, krivulja, parametricna, tocka, svg, osi_merilo, MODRA, RDECA
from slike import krivulja_omejena, crta

LETO, ROK = 2019, "jesenski"
RIC = {
}
FUN = "/views/matematika/snov/funkcije/"
S2 = K("2")
S3 = K("3")

# =================================================================== IZPITNA POLA 1 (obe ravni)
p1n1 = naloga(
    "1", "stevilske_mnozice", 8,
    r"Rešite naloge, zapisane v levem stolpcu preglednice. Rešitve zapišite v desni stolpec preglednice. Glejte rešeni primer."
    + tabela(["Naloga", "Rešitev"], [[r"Zapišite zalogo vrednosti funkcije \(f\colon \mathbb{R} \to \mathbb{R}\) s predpisom \(f(x) = x^2 + 1\).", r"\(Z_f = [1, \infty)\)"],
                                     [r"Zapišite največji skupni delitelj števil \(2^5\) in \(5^2\).", r"\(D(2^5, 5^2) = \)"],
                                     [r"Zapišite interval \(I\), ki je množica rešitev neenačbe \(|x| \le 3\).", r"\(I = \)"],
                                     [r"Zapišite razpolovišče daljice \(AB\) s krajiščema \(A(2, -1)\) in \(B(3, 3)\).", r"\(S(\ ,\ )\)"],
                                     [r"Zapišite enačbo krožnice v ravnini s središčem \(S(-1, 3)\) in polmerom \(r = 2\).", ""],
                                     [r"Rešite enačbo \(3^{x-1} = 1\).", r"\(x = \)"],
                                     [r"Rešite enačbo \(\sin x = -1\).", ""]]),
    r"1; \([-3, 3]\); \(S\left(\dfrac{5}{2}, 1\right)\); \((x + 1)^2 + (y - 3)^2 = 4\); \(x = 1\); \(x = -\dfrac{\pi}{2} + 2k\pi\)",
    [
        ("!D(2<sup>5</sup>, 5<sup>2</sup>) = 1", "Števili nimata skupnih prafaktorjev."),
        ("!I = [−3, 3]", ""),
        ("!S(" + U("2 + 3", "2") + ", " + U("−1 + 3", "2") + ") = S(" + U("5", "2") + ", 1)", ""),
        ("!(x + 1)<sup>2</sup> + (y − 3)<sup>2</sup> = 4", ""),
        ("!3<sup>x−1</sup> = 3<sup>0</sup>  ⇒  x = 1", ""),
        ("!x = −" + U("π", "2") + " + 2kπ,  k ∈ ℤ", ""),
    ],
)


def _p1n2(X, Y):
    return (crta(X, Y, -2, -3, -2, 3, RDECA, debelina=2) + tocka(X, Y, 2, 1, "z₁", 5, -4)
            + f'<text x="{X(-1.8):.1f}" y="{Y(2.5):.1f}" font-size="13" font-style="italic" fill="{RDECA}">M</text>')


p1n2 = naloga(
    "2", "stevilske_mnozice", 8,
    r"Dano je kompleksno število \(z_1 = 2 + \mathrm{i}\)."
    r"<br>2.1. Narišite kompleksno število \(z_1\) v kompleksni ravnini in izračunajte njegovo absolutno vrednost. V kompleksni ravnini narišite še množico \(M = \{z \in \mathbb{C};\ \mathrm{Re}\,z = -2\}\). (4)"
    r"<br>2.2. Izračunajte kompleksno število \(w\), tako da velja \(\overline{z_1} + w = 10 - 17\mathrm{i}\). Število \(w\) zapišite v obliki \(w = a + b\mathrm{i}\), kjer sta \(a, b \in \mathbb{R}\). (4)",
    r"2.1. \(|z_1| = \sqrt{5}\) &nbsp; 2.2. \(w = 8 - 16\mathrm{i}\)",
    [
        "## 2.1",
        ("@slika", mreza((-3, 3), (-3, 3), _p1n2, sirina=200)),
        ("!|z<sub>1</sub>| = " + K("4 + 1") + " = " + K("5"), ""),
        (None, "Množica M je navpična premica x = −2."),
        "## 2.2",
        ("z̄<sub>1</sub> = 2 − i", ""),
        ("!w = 10 − 17i − (2 − i) = 8 − 16i", ""),
    ],
)

p1n3 = naloga(
    "3", "funkcije", 5,
    r"Rešite enačbo \(\log_3 x = 1 - \log_3(x - 2)\).",
    r"\(x = 3\)",
    [
        ("log<sub>3</sub>(x(x − 2)) = 1", "Logaritma prenesemo na isto stran; vsota logaritmov je logaritem produkta."),
        ("x<sup>2</sup> − 2x − 3 = 0  ⇒  x<sub>1</sub> = 3,  x<sub>2</sub> = −1", ""),
        ("!x = 3", "−1 ni v definicijskem območju (x > 2)."),
    ],
    snov=FUN + "logaritemska_razlaga.html",
)

p1n4 = naloga(
    "4", "zaporedja_vrste", 6,
    r"Tretji člen aritmetičnega zaporedja je enak 8, peti člen pa 15. Izračunajte razliko (diferenco), prvi člen in vsoto prvih 100 členov danega zaporedja.",
    r"\(d = 3{,}5\), \(a_1 = 1\), \(s_{100} = 17425\)",
    [
        ("2d = 15 − 8  ⇒  d = 3,5", ""),
        ("!a<sub>1</sub> = 8 − 2 · 3,5 = 1", ""),
        ("!s<sub>100</sub> = 50(2 + 99 · 3,5) = 17425", ""),
    ],
)

_bazen = osi_merilo((0, 75), (0, 2.2), 5, 0.2, "t", "h", sirina=400, visina=260,
                    risbe=lambda X, Y: f'<line x1="{X(0):.1f}" y1="{Y(0.5):.1f}" x2="{X(75):.1f}" y2="{Y(2):.1f}" stroke="{MODRA}" stroke-width="2"/>')

p1n5 = naloga(
    "5", "funkcije", 5,
    r"Bazen začnemo polniti z vodo. Ob začetku polnjenja je voda v bazenu že segala do določene višine. Višina vode se povečuje linearno s časom. Na sliki je graf funkcije \(f\), ki prikazuje spreminjanje višine \(h\) vode v bazenu v odvisnosti od časa \(t\). "
    r"Odgovorite na spodnja vprašanja. Višino vode merimo v metrih, čas pa v minutah." + _bazen
    + r"5.1. Kolikšna je bila višina vode v bazenu ob začetku polnjenja? (1)<br>5.2. Kolikšna je bila višina vode v bazenu eno uro po začetku polnjenja? (1)"
    r"<br>5.3. Za koliko se je povečala višina vode v bazenu vsakih 15 minut? (1)<br>5.4. Zapišite predpis funkcije \(f\). (2)",
    r"5.1. 0,5 m &nbsp; 5.2. 1,7 m &nbsp; 5.3. 0,3 m &nbsp; 5.4. \(f(t) = 0{,}02t + 0{,}5\)",
    [
        ("!f(0) = 0,5 m", "Graf seka os h pri 0,5."),
        ("!f(60) = 1,7 m", ""),
        ("k = " + U("2 − 0,5", "75") + " = 0,02 m na minuto", "Smerni koeficient."),
        ("!15 · 0,02 = 0,3 m", ""),
        ("!f(t) = 0,02t + 0,5", ""),
    ],
    snov=FUN + "linearna_razlaga.html",
)

p1n6 = naloga(
    "6", "vektorji_ravnina_prostor", 7,
    r"Naj bosta \(\vec{i} = (1, 0)\) in \(\vec{j} = (0, 1)\) vektorja v ravnini \(\mathbb{R}^2\)."
    r"<br>6.1. Določite \(t \in \mathbb{R}\) tako, da bosta vektorja \(\vec{u} = t \cdot \vec{i} + \vec{j}\) in \(\vec{v} = 2 \cdot \vec{i} - \vec{j}\) pravokotna. (3)"
    r"<br>6.2. Določite vse \(s \in \mathbb{R}\) tako, da bosta vektorja \(\vec{u} = s \cdot \vec{i} + \vec{j}\) in \(\vec{v} = 2 \cdot \vec{i} + s \cdot \vec{j}\) vzporedna. (4)",
    r"6.1. \(t = \dfrac{1}{2}\) &nbsp; 6.2. \(s = \pm\sqrt{2}\)",
    [
        "## 6.1",
        ("u⃗ · v⃗ = (t, 1) · (2, −1) = 2t − 1 = 0", "Pravokotna vektorja imata skalarni produkt 0."),
        ("!t = " + U("1", "2"), ""),
        "## 6.2",
        ("(s, 1) = k(2, s)  ⇒  s = 2k,  1 = ks", "Vzporedna vektorja sta večkratnika."),
        ("s<sup>2</sup> = 2", ""),
        ("!s = ±" + S2, ""),
    ],
)


def _p1n7(X, Y):
    return (crta(X, Y, 0, 1, 1, 1, crtkano=True) + crta(X, Y, 1, 0, 1, 1, crtkano=True)
            + crta(X, Y, -1, 0, -1, -1, crtkano=True) + crta(X, Y, -1, -1, 0, -1, crtkano=True)
            + krivulja(X, Y, lambda x: 2 * x / (1 + x * x), -5, 5) + tocka(X, Y, 1, 1) + tocka(X, Y, -1, -1)
            + f'<text x="{X(3):.1f}" y="{Y(0.9):.1f}" font-size="13" font-style="italic" fill="{MODRA}">f</text>')


p1n7 = naloga(
    "7", "funkcije", 8,
    r"Na sliki je del grafa lihe funkcije \(f\colon \mathbb{R} \to \mathbb{R}\). Funkcija \(g\colon \mathbb{R} \to \mathbb{R}\) je podana s predpisom \(g(x) = 2x + 1\). (Graf je narisan na novo.)"
    + mreza((-5, 5), (-1.5, 1.5), _p1n7, sirina=320, visina=130)
    + r"7.1. Zapišite funkcijske vrednosti: \(f(-1)\), \(g^{-1}(-2)\), \(f(g(0))\). (4)"
    r"<br>7.2. Izračunajte \(\displaystyle\int_{-2}^{2} f(x)\,\mathrm{d}x\) in \(\displaystyle\int_{-1}^{3} g(x)\,\mathrm{d}x\). (4)",
    r"7.1. \(f(-1) = -1\), \(g^{-1}(-2) = -\dfrac{3}{2}\), \(f(g(0)) = 1\) &nbsp; 7.2. 0 in 12",
    [
        "## 7.1",
        ("!f(−1) = −f(1) = −1", "f je liha; f(1) = 1 preberemo z grafa."),
        ("2x + 1 = −2  ⇒  x = −" + U("3", "2"), ""),
        ("!g<sup>−1</sup>(−2) = −" + U("3", "2"), ""),
        ("!f(g(0)) = f(1) = 1", ""),
        "## 7.2",
        ("!" + INT("2", "−2") + " f(x) dx = 0", "Integral lihe funkcije na simetričnem intervalu."),
        ("!" + INT("3", "−1") + " (2x + 1) dx = (x<sup>2</sup> + x)" + MEJA("3", "−1") + " = 12 − 0 = 12", ""),
    ],
)


def _p1n8(X, Y):
    r = 1 / math.sqrt(2)
    return (krivulja(X, Y, lambda x: x ** 4 - x * x, -1.35, 1.35) + tocka(X, Y, -1, 0, "−1", -14, 14) + tocka(X, Y, 1, 0, "", 0, 0)
            + tocka(X, Y, -r, -0.25) + tocka(X, Y, r, -0.25, "(√2/2, −1/4)", 4, 14))


p1n8 = naloga(
    "8", "diferencialni_racun", 7,
    r"Naj bo dana funkcija \(f\) s predpisom \(f(x) = x^4 - x^2\)."
    r"<br>8.1. Izračunajte vse ničle funkcije \(f\). (2)<br>8.2. Izračunajte odvod \(f'\). (1)<br>8.3. Izračunajte vse lokalne ekstreme funkcije \(f\). (3)<br>8.4. Narišite graf funkcije \(f\). (1)",
    r"8.1. \(-1, 0, 1\) &nbsp; 8.2. \(f'(x) = 4x^3 - 2x\) &nbsp; 8.3. minimuma \(-\dfrac{1}{4}\) pri \(x = \pm\dfrac{\sqrt{2}}{2}\), maksimum 0 pri \(x = 0\)",
    [
        "## 8.1",
        ("!x<sup>2</sup>(x − 1)(x + 1) = 0:  x = −1, 0, 1", "x = 0 je dvojna ničla."),
        "## 8.2",
        ("!f′(x) = 4x<sup>3</sup> − 2x", ""),
        "## 8.3",
        ("2x(2x<sup>2</sup> − 1) = 0  ⇒  x = 0, ±" + U(S2, "2"), "Stacionarne točke."),
        ("!f(±" + U(S2, "2") + ") = " + U("1", "4") + " − " + U("1", "2") + " = −" + U("1", "4") + " (minimuma),  f(0) = 0 (maksimum)", ""),
        "## 8.4",
        ("@slika", mreza((-2, 2), (-1, 2), _p1n8, sirina=260)),
    ],
    snov=FUN + "polinomska_razlaga.html",
)


def _p1n9(X, Y):
    return (parametricna(X, Y, lambda t: 3 + 5 * math.cos(t), lambda t: -1 + 3 * math.sin(t), 0, 2 * math.pi)
            + tocka(X, Y, -2, -1, "A", -14, -4) + tocka(X, Y, 8, -1, "C", 5, -4) + tocka(X, Y, 3, -4, "B", 5, 14) + tocka(X, Y, 3, 2, "D", 5, -4))


p1n9 = naloga(
    "9", "stoznice", 7,
    r"V ravnini je narisana elipsa s temeni \(A(-2, -1)\), \(B(3, -4)\), \(C(8, -1)\) in \(D(3, 2)\)." + mreza((-3, 9), (-5, 3), _p1n9, sirina=330)
    + r"9.1. Zapišite enačbo narisane elipse. (4)<br>9.2. Koliko je levo gorišče elipse oddaljeno od koordinatnega izhodišča? Nalogo rešite brez uporabe računala. (3)",
    r"9.1. \(\dfrac{(x - 3)^2}{25} + \dfrac{(y + 1)^2}{9} = 1\) &nbsp; 9.2. \(\sqrt{2}\)",
    [
        "## 9.1",
        ("S(3, −1),  a = 5,  b = 3", "Središče je razpolovišče AC; polosi sta polovici AC in BD."),
        ("!" + U("(x − 3)<sup>2</sup>", "25") + " + " + U("(y + 1)<sup>2</sup>", "9") + " = 1", ""),
        "## 9.2",
        ("e = " + K("25 − 9") + " = 4", ""),
        ("G(3 − 4, −1) = G(−1, −1)", "Levo gorišče."),
        ("!d(G, O) = " + K("1 + 1") + " = " + S2, ""),
    ],
)

p1n10 = naloga(
    "10", "verjetnostni_racun", 7,
    r"Imamo 6 igralnih kock: rumeno, zeleno, modro, rdečo, belo in črno. Izračunajte verjetnosti dogodkov \(A\), \(B\), \(C\) in \(D\)."
    r"<br>10.1. Naključno izberemo eno izmed teh šestih igralnih kock. Dogodek \(A\) – Bela kocka ni izbrana. (1)"
    r"<br>10.2. Naključno izberemo dve izmed teh šestih igralnih kock. Dogodek \(B\) – Izbrani sta črna in bela kocka. (3)"
    r"<br>10.3. Vržemo modro igralno kocko. Dogodek \(C\) – Pade število, ki je manjše od 3. (1)"
    r"<br>10.4. Vržemo rumeno in zeleno igralno kocko. Dogodek \(D\) – Padeta dve petici. (2)",
    r"\(P(A) = \dfrac{5}{6}\), \(P(B) = \dfrac{1}{15}\), \(P(C) = \dfrac{1}{3}\), \(P(D) = \dfrac{1}{36}\)",
    [
        ("!P(A) = " + U("5", "6"), ""),
        ("!P(B) = " + U("1", BINOM("6", "2")) + " = " + U("1", "15"), "Vseh parov kock je 15, ugoden je en sam."),
        ("!P(C) = " + U("2", "6") + " = " + U("1", "3"), "Padeta lahko 1 ali 2."),
        ("!P(D) = " + U("1", "6") + " · " + U("1", "6") + " = " + U("1", "36"), "Meta sta neodvisna."),
    ],
)

p1n11 = naloga(
    "11", "diferencialni_racun", 5,
    r"Izračunajte limito \(\lim\limits_{x\to 0} \dfrac{\sin(x + \pi) + 3x}{4x}\).",
    r"\(\dfrac{1}{2}\)",
    [
        ("sin(x + π) = −sin x", ""),
        (U("−sin x + 3x", "4x") + " = −" + U("1", "4") + " · " + U("sin x", "x") + " + " + U("3", "4"), ""),
        ("!" + LIM("x→0") + " = −" + U("1", "4") + " + " + U("3", "4") + " = " + U("1", "2"), LIM("x→0") + " sin x / x = 1."),
    ],
)


def _kvadrat_krogi():
    o, s = 20, 160
    m = s / 2
    r = s / 8
    d = [f'<path d="M{o},{o} A{m},{m} 0 0 0 {o + s},{o} Z" fill="currentColor" fill-opacity="0.25" stroke="currentColor" stroke-width="1.5"/>',
         f'<path d="M{o},{o + s} A{m},{m} 0 0 1 {o + s},{o + s} Z" fill="currentColor" fill-opacity="0.25" stroke="currentColor" stroke-width="1.5"/>',
         f'<circle cx="{o + r}" cy="{o + m}" r="{r}" fill="currentColor" fill-opacity="0.25" stroke="currentColor" stroke-width="1.5"/>',
         f'<circle cx="{o + s - r}" cy="{o + m}" r="{r}" fill="currentColor" fill-opacity="0.25" stroke="currentColor" stroke-width="1.5"/>',
         f'<rect x="{o}" y="{o}" width="{s}" height="{s}" fill="none" stroke="currentColor" stroke-width="1.5"/>',
         f'<text x="{o + m}" y="{o + s + 16}" font-size="12" text-anchor="middle" fill="currentColor">2</text>',
         f'<text x="{o + s + 8}" y="{o + m + 4}" font-size="12" fill="currentColor">2</text>']
    return svg(205, 205, "".join(d), "Kvadrat s polkrogoma in krogoma")


p1n12 = naloga(
    "12", "geometrijski_liki_telesa", 7,
    r"Izračunajte vsoto ploščin vseh osenčenih likov v kvadratu s stranico dolžine 2. Nalogo rešite brez uporabe računala. Osenčeni liki so dve polovici kroga s premerom 2 in dva kroga. "
    r"Kroga se dotikata obeh polkrogov in stranice kvadrata." + _kvadrat_krogi(),
    r"\(S = \dfrac{9\pi}{8}\)",
    [
        ("S<sub>1</sub> = " + U("π · 1<sup>2</sup>", "2") + " = " + U("π", "2"), "Polkrog s polmerom 1."),
        ("(1 + r)<sup>2</sup> = 1<sup>2</sup> + (1 − r)<sup>2</sup>", "Središče malega kroga je od stranice oddaljeno r, od središča polkroga pa 1 + r (dotik)."),
        ("4r = 1  ⇒  r = " + U("1", "4") + ",  S<sub>2</sub> = " + U("π", "16"), ""),
        ("!S = 2 · " + U("π", "2") + " + 2 · " + U("π", "16") + " = " + U("9π", "8"), ""),
    ],
)

POLA1 = [p1n1, p1n2, p1n3, p1n4, p1n5, p1n6, p1n7, p1n8, p1n9, p1n10, p1n11, p1n12]

# =================================================================== IZPITNA POLA 2 (višja raven)
vr2n1 = naloga(
    "1", "funkcije", 13,
    r"Naloga 1 je obvezna. Nalogo rešite brez uporabe računala. Dana je funkcija \(f\colon \mathbb{R} - \left\{\dfrac{\pi}{2} + k\pi,\ k \in \mathbb{Z}\right\} \to \mathbb{R}\) s predpisom \(f(x) = \tan x - \sin(2x)\)."
    r"<br>1.1. Dokažite, da je \(f\) periodična funkcija s periodo \(\pi\). Izračunajte vse ničle funkcije \(f\). (5 točk)"
    r"<br>1.2. V točki \(T\left(\dfrac{\pi}{3}, y_0\right)\) položimo tangento na graf funkcije \(f\). Izračunajte njeno enačbo. (4 točke)"
    r"<br>1.3. Poiščite tisto funkcijo \(F\colon \left(\dfrac{\pi}{2}, \dfrac{3\pi}{2}\right) \to \mathbb{R}\), za katero velja, da je \(F' = f\) in \(F(\pi) = 1\). (4 točke)",
    r"1.1. ničle \(x = k\pi\), \(x = \pm\dfrac{\pi}{4} + k\pi\), \(k \in \mathbb{Z}\) &nbsp; 1.2. \(y = 5x - \dfrac{5\pi}{3} + \dfrac{\sqrt{3}}{2}\) &nbsp; 1.3. \(F(x) = -\ln|\cos x| + \dfrac{\cos 2x}{2} + \dfrac{1}{2}\)",
    [
        "## 1.1",
        ("f(x + π) = tan(x + π) − sin(2x + 2π) = tan x − sin 2x = f(x)", "Tangens ima periodo π, sin 2x tudi."),
        ("f(x) = " + U("sin x", "cos x") + " − 2 sin x cos x = " + U("sin x (1 − 2cos<sup>2</sup> x)", "cos x"), ""),
        ("sin x = 0  ⇒  x = kπ", ""),
        ("cos<sup>2</sup> x = " + U("1", "2") + "  ⇒  x = ±" + U("π", "4") + " + kπ", ""),
        ("!x ∈ {kπ, ±" + U("π", "4") + " + kπ; k ∈ ℤ}", ""),
        "## 1.2",
        ("y<sub>0</sub> = " + S3 + " − " + U(S3, "2") + " = " + U(S3, "2"), ""),
        ("f′(x) = " + U("1", "cos<sup>2</sup> x") + " − 2 cos 2x,  f′(" + U("π", "3") + ") = 4 + 1 = 5", ""),
        ("!y = 5x − " + U("5π", "3") + " + " + U(S3, "2"), ""),
        "## 1.3",
        ("F(x) = −ln|cos x| + " + U("cos 2x", "2") + " + C", INT("", "") + " tan x dx = −ln|cos x|."),
        ("F(π) = 0 + " + U("1", "2") + " + C = 1  ⇒  C = " + U("1", "2"), ""),
        ("!F(x) = −ln|cos x| + " + U("cos 2x", "2") + " + " + U("1", "2"), "Na (π/2, 3π/2) je |cos x| = −cos x."),
    ],
    snov=FUN + "kotne_razlaga.html",
)


def _trapez():
    s = 9
    A, B = (20, 100), (20 + 20 * s, 100)
    D, C = (20 + 6 * s, 100 - 8 * s), (20 + 14 * s, 100 - 8 * s)
    d = [f'<polygon points="{A[0]},{A[1]} {B[0]},{B[1]} {C[0]},{C[1]} {D[0]},{D[1]}" fill="none" stroke="currentColor" stroke-width="1.5"/>',
         f'<line x1="{D[0]}" y1="{D[1]}" x2="{D[0]}" y2="{A[1]}" stroke="currentColor" stroke-dasharray="4 3"/>',
         f'<text x="{A[0] - 12}" y="{A[1] + 4}" font-size="12" font-style="italic" fill="currentColor">A</text>',
         f'<text x="{B[0] + 4}" y="{B[1] + 4}" font-size="12" font-style="italic" fill="currentColor">B</text>',
         f'<text x="{C[0] + 4}" y="{C[1]}" font-size="12" font-style="italic" fill="currentColor">C</text>',
         f'<text x="{D[0] - 12}" y="{D[1]}" font-size="12" font-style="italic" fill="currentColor">D</text>',
         f'<text x="{D[0] + 4}" y="{(D[1] + A[1]) / 2 + 4}" font-size="11" fill="currentColor">v = 8</text>',
         f'<text x="{(A[0] + D[0]) / 2 - 8}" y="{A[1] + 14}" font-size="11" fill="currentColor">6</text>']
    return svg(220, 118, "".join(d), "Enakokraki trapez")


vr2n2 = naloga(
    "2", "geometrijski_liki_telesa", 14,
    r"Naloga 2 je obvezna. Dan je enakokraki trapez \(ABCD\) s podatki \(a = |AB| = 20\) cm, \(b = |BC| = 10\) cm, \(c = |CD| = 8\) cm, \(d = |AD| = 10\) cm."
    r"<br>2.1. Dokažite, da meri višina trapeza 8 cm. Izračunajte prostornino pokončne prizme z višino 3 cm, ki ima za osnovno ploskev trapez \(ABCD\). (4 točke)"
    r"<br>2.2. Izračunajte ploščino trapeza \(A_1B_1C_1D_1\), ki ga dobimo s središčnim raztegom trapeza \(ABCD\). Razteg ima središče v točki \(A\) in faktor \(\sqrt{2}\). (2 točki)"
    r"<br>2.3. Trapez \(ABCD\) zavrtimo okrog njegove simetrale za 180°. Izračunajte površino in prostornino nastale vrtenine. (8 točk)",
    r"2.1. \(V = 336\ \mathrm{cm}^3\) &nbsp; 2.2. \(224\ \mathrm{cm}^2\) &nbsp; 2.3. \(P = 256\pi\ \mathrm{cm}^2\), \(V = 416\pi\ \mathrm{cm}^3\)",
    [
        "## 2.1",
        ("@slika", _trapez()),
        ("x = " + U("20 − 8", "2") + " = 6 cm,  v = " + K("10<sup>2</sup> − 6<sup>2</sup>") + " = 8 cm", "Pravokotni trikotnik s krakom kot hipotenuzo."),
        ("S = " + U("20 + 8", "2") + " · 8 = 112 cm<sup>2</sup>", ""),
        ("!V = 112 · 3 = 336 cm<sup>3</sup>", ""),
        "## 2.2",
        ("!S<sub>1</sub> = (" + S2 + ")<sup>2</sup> · 112 = 224 cm<sup>2</sup>", "Pri raztegu s faktorjem k se ploščina pomnoži s k²."),
        "## 2.3",
        ("r<sub>1</sub> = 10 cm,  r<sub>2</sub> = 4 cm,  v = 8 cm,  s = 10 cm", "Vrtenina je prisekan stožec."),
        ("!V = " + U("πv", "3") + "(r<sub>1</sub><sup>2</sup> + r<sub>1</sub>r<sub>2</sub> + r<sub>2</sub><sup>2</sup>) = " + U("8π", "3") + " · 156 = 416π cm<sup>3</sup>", ""),
        ("!P = π(r<sub>1</sub><sup>2</sup> + r<sub>2</sub><sup>2</sup>) + π(r<sub>1</sub> + r<sub>2</sub>)s = 116π + 140π = 256π cm<sup>2</sup>", ""),
    ],
)

vr2n3 = naloga(
    "3", "stevilske_mnozice", 13,
    r"Naloga 3 je izbirna (izberete nalogo 3 ali 4). Naj bosta \(a, b \in \mathbb{N}\) in naj bodo dana naravna števila "
    r"\(n_1 = 2^a \cdot 3^b \cdot 5^b \cdot 7^b\), \(n_2 = 2^b \cdot 3^a \cdot 5^b \cdot 7^b\), \(n_3 = 2^b \cdot 3^b \cdot 5^a \cdot 7^b\), \(n_4 = 2^b \cdot 3^b \cdot 5^b \cdot 7^a\)."
    r"<br>3.1. Za dana para števil \(a\) in \(b\) razvrstite števila \(n_1\), \(n_2\), \(n_3\) in \(n_4\) po velikosti od najmanjšega do največjega: \(a = 2019\) in \(b = 2018\); \(a = 2018\) in \(b = 2019\). (4 točke)"
    r"<br>3.2. Dokažite, da števili \(n_1\) in \(n_2\) nista niti praštevili niti tuji si števili. (2 točki)"
    r"<br>3.3. V odvisnosti od parametrov \(a\) in \(b\) (za primere \(a > b\), \(a = b\) ali \(a < b\)) zapišite število \(\dfrac{n_1}{n_2}\) kot okrajšan ulomek. (3 točke)"
    r"<br>3.4. V odvisnosti od \(a\) in \(b\) izračunajte največji skupni delitelj in najmanjši skupni večkratnik števil \(n_1\), \(n_2\), \(n_3\) in \(n_4\). (4 točke)",
    r"3.1. \(n_1 < n_2 < n_3 < n_4\); \(n_4 < n_3 < n_2 < n_1\) &nbsp; 3.3. \(1\), \(\dfrac{2^{a-b}}{3^{a-b}}\), \(\dfrac{3^{b-a}}{2^{b-a}}\) &nbsp; 3.4. \(D = 210^{\min(a, b)}\), \(v = 210^{\max(a, b)}\)",
    [
        "## 3.1",
        ("a = 2019, b = 2018:  n<sub>1</sub> = 2x, n<sub>2</sub> = 3x, n<sub>3</sub> = 5x, n<sub>4</sub> = 7x", "x = 2<sup>2018</sup> · 3<sup>2018</sup> · 5<sup>2018</sup> · 7<sup>2018</sup>."),
        ("!n<sub>1</sub> < n<sub>2</sub> < n<sub>3</sub> < n<sub>4</sub>", ""),
        ("a = 2018, b = 2019:  n<sub>1</sub> = " + U("y", "2") + ", n<sub>2</sub> = " + U("y", "3") + ", n<sub>3</sub> = " + U("y", "5") + ", n<sub>4</sub> = " + U("y", "7"), "y = 2<sup>2019</sup> · 3<sup>2019</sup> · 5<sup>2019</sup> · 7<sup>2019</sup>."),
        ("!n<sub>4</sub> < n<sub>3</sub> < n<sub>2</sub> < n<sub>1</sub>", ""),
        "## 3.2",
        ("!Obe števili sta sodi in večji od 2.", "Zato nista praštevili, skupni delitelj 2 pa pomeni, da si nista tuji."),
        "## 3.3",
        (U("n<sub>1</sub>", "n<sub>2</sub>") + " = " + U("2<sup>a</sup> 3<sup>b</sup>", "2<sup>b</sup> 3<sup>a</sup>"), "Potenci 5 in 7 se pokrajšata."),
        ("!a = b: 1;  a > b: " + U("2<sup>a−b</sup>", "3<sup>a−b</sup>") + ";  a < b: " + U("3<sup>b−a</sup>", "2<sup>b−a</sup>"), ""),
        "## 3.4",
        ("!D = (2 · 3 · 5 · 7)<sup>min(a, b)</sup>,  v = (2 · 3 · 5 · 7)<sup>max(a, b)</sup>", "Vsak prafaktor ima v enem številu eksponent a, v ostalih b."),
    ],
)


def _vr4a(X, Y):
    return "".join(tocka(X, Y, n, n * n / 4) for n in range(1, 5))


def _vr4b(X, Y):
    s = ""
    for n in range(1, 5):
        s += (crta(X, Y, n, -1, n, 2, MODRA, debelina=3) + f'<circle cx="{X(n):.1f}" cy="{Y(-1):.1f}" r="3" fill="{MODRA}"/>'
              + f'<circle cx="{X(n):.1f}" cy="{Y(2):.1f}" r="3" fill="none" stroke="{MODRA}" stroke-width="1.5"/>')
    return s


def _vr4c(X, Y):
    return "".join(tocka(X, Y, n, 1) for n in range(1, 5))


vr2n4 = naloga(
    "4", "zaporedja_vrste", 13,
    r"Naloga 4 je izbirna (izberete nalogo 3 ali 4). Rešite naslednje naloge o zaporedjih, funkcijah iz \(\mathbb{N}\) v \(\mathbb{R}\)."
    r"<br>4.1. Naj bo dana funkcija \(f\colon \mathbb{N} \to \mathbb{R}\) s predpisom \(f(n) = \dfrac{1}{4}n^2\). Narišite graf funkcije \(f\). Ali je \(f\) bijektivna funkcija? Odgovor utemeljite. (3 točke)"
    r"<br>4.2. V ravnini \(\mathbb{R}^2\) narišite množici \(A = \mathbb{N} \times [-1, 2)\) in \(B = \mathbb{N} \times \{1\}\). Ali je množica \(A\) graf neke funkcije \(f\colon \mathbb{N} \to \mathbb{R}\)? Ali je množica \(B\) graf neke funkcije \(f\colon \mathbb{N} \to \mathbb{R}\)? Odgovor utemeljite. (4 točke)"
    r"<br>4.3. Naj bo dana funkcija \(f\colon \mathbb{N} \to \mathbb{R}\) s predpisom \(f(n) = \dfrac{n}{n^2 + 1}\). Dokažite, da je \(f\) padajoča in omejena funkcija. (4 točke)"
    r"<br>4.4. Naj bo dana funkcija \(f\colon \mathbb{N} \to \mathbb{R}\) s predpisom \(f(n) = \sqrt{n}\). Izračunajte limito \(\lim\limits_{n\to\infty} \left(f(n^2 + n) - f(n^2)\right)\). (2 točki)",
    r"4.1. Ni bijektivna. &nbsp; 4.2. \(A\) ni graf funkcije, \(B\) je. &nbsp; 4.4. \(\dfrac{1}{2}\)",
    [
        "## 4.1",
        ("@slika", mreza((-1, 5), (-1, 5), _vr4a, sirina=180)),
        ("!f ni bijektivna", "Graf so posamezne točke; nobeno naravno število se ne preslika npr. v 3, zato f ni surjektivna."),
        "## 4.2",
        ("@slika", mreza((-1, 5), (-2, 3), _vr4b, sirina=180) + mreza((-1, 5), (-2, 3), _vr4c, sirina=180)),
        ("!A ni graf funkcije", "Npr. (1, 0) in (1, 1) sta v A: število 1 bi imelo več slik."),
        ("!B je graf funkcije f(n) = 1", "Vsako naravno število ima natanko eno sliko."),
        "## 4.3",
        ("f(n + 1) ≤ f(n)  ⇔  (n + 1)(n<sup>2</sup> + 1) ≤ n((n + 1)<sup>2</sup> + 1)  ⇔  1 ≤ n<sup>2</sup> + n", "Neenakost velja za vsak n ∈ ℕ, zato je f padajoča."),
        ("!0 < f(n) ≤ f(1) = " + U("1", "2"), "Funkcija je pozitivna in padajoča, zato je omejena."),
        "## 4.4",
        (K("n<sup>2</sup> + n") + " − n = " + U("n", K("n<sup>2</sup> + n") + " + n") + " = " + U("1", K("1 + 1/n") + " + 1"), "Razširimo s konjugiranim izrazom."),
        ("!" + LIM("n→∞") + " = " + U("1", "2"), ""),
    ],
)

POLE = [
    ("osnovna", 1, POLA1),
    ("visja", 1, POLA1),
    ("visja", 2, [vr2n1, vr2n2, vr2n3, vr2n4]),
]
