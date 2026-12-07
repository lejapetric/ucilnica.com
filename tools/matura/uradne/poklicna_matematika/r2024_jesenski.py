# Jesenski rok 2024, poklicna matura, prava pola RIC P242-C101-1-1; rešitve po navodilih P242-C101-1-3.
from lib import U, naloga, tabela, mreza, krivulja, tocka, svg, MODRA, RDECA
from slike import krivulja_omejena, crta

LETO, ROK = 2024, "jesenski"
DATUM = "ponedeljek, 26. avgust 2024"
RIC = {"pola": "https://www.ric.si/mma/P242-C101-1-1.pdf/2025040611105136/?m=1743930651",
       "ocenjevanje": "https://www.ric.si/mma/P242-C101-1-3.pdf/2025040611105141/?m=1743930651"}


def tlorisi(telesa, a=18):
    """telesa: seznam (napis, vrstice), vrstica je niz znakov G (siva), W (bela), ' ' (prazno)."""
    d, x0 = [], 10
    visina = max(len(v) for _, v in telesa) * a + 30
    for napis, vrstice in telesa:
        sir = max(len(v) for v in vrstice)
        d.append(f'<text x="{x0 + sir * a / 2}" y="12" font-size="10" text-anchor="middle" fill="currentColor">{napis}</text>')
        y0 = visina - len(vrstice) * a - 4
        for i, v in enumerate(vrstice):
            for j, c in enumerate(v):
                if c == " ":
                    continue
                barva = "#9a9a9a" if c == "G" else "#ffffff"
                d.append(f'<rect x="{x0 + j * a}" y="{y0 + i * a}" width="{a}" height="{a}" fill="{barva}" stroke="#333"/>')
        x0 += sir * a + 40
    return svg(x0 - 30, visina, "".join(d), "Tlorisi prvih treh teles: bele kocke so obdane s sivimi.")


_f6 = lambda x: 6 / (x - 3)
_fb1 = lambda x: -2 * x ** 3 + 2 * x ** 2 + 2 * x - 2

NALOGE = [
    naloga("A1", ["stevila_deljivost", "izrazi_potence"], 4,
           r"1.1. Izračunajte največji skupni delitelj števil \(192\) in \(288\). (2)<br>1.2. Zapišite najmanjši skupni večkratnik izrazov \(2x^6y^3w\) in \(6x^3y\). (2)",
           r"1.1. \(D(192, 288) = 96\) &nbsp; 1.2. \(v = 6x^6y^3w\)",
           ["## 1.1", ("192 = 2<sup>6</sup> · 3, 288 = 2<sup>5</sup> · 3<sup>2</sup>", "Praštevilski razcep."),
            ("!D(192, 288) = 2<sup>5</sup> · 3 = 96", "Skupni faktorji z manjšimi potencami."),
            "## 1.2", ("!v = 6x<sup>6</sup>y<sup>3</sup>w", "v(2, 6) = 6; vsako spremenljivko vzamemo z največjo potenco.")]),
    naloga("A2", ["realna_stevila_koreni", "linearna_funkcija", "statistika_pm"], 4,
           r"Izpolnite preglednico.<br>a) Zapišite števili, ki sta na številski premici od \(-3\) oddaljeni \(5\) enot.<br>b) Zapišite eno točko \(T(x, y)\), ki leži na premici z enačbo \(x = -4\).<br>c) Zapišite ničlo funkcije \(f(x) = 3x - 3\).<br>d) Zapišite aritmetično sredino števil \(-1\) in \(5\).",
           r"a) \(-8\) in \(2\) &nbsp; b) npr. \(T(-4, 1)\) &nbsp; c) \(x = 1\) &nbsp; d) \(2\)",
           [("!a) −3 − 5 = −8, −3 + 5 = 2", ""), ("!b) T(−4, 1)", "Vsaka točka z absciso −4, ordinata je poljubna."),
            ("!c) 3x − 3 = 0  ⇒  x = 1", ""), ("!d) (−1 + 5)/2 = 2", "")]),
    naloga("A3", "ulomki_odstotki", 4,
           r"Kokošje jajce vsebuje \(58\ \%\) beljaka in \(30\ \%\) rumenjaka, preostalo je lupina. Eno jajce tehta \(64\ \mathrm{g}\). Ker je jajčna lupina bogata s kalcijevim karbonatom, se zmleta lupina uporablja na vrtovih kot naravno gnojilo. Najmanj koliko jajc smo uporabili, če nam je ostalo \(153\ \mathrm{g}\) lupine?",
           r"Najmanj \(20\) jajc.",
           [("100 % − 58 % − 30 % = 12 %", "Delež lupine."), ("0,12 · 64 = 7,68 g", "Lupina enega jajca."),
            ("153 : 7,68 ≐ 19,9", ""), ("!Najmanj 20 jajc.", "19 jajc bi dalo le 145,92 g lupine.")]),
    naloga("A4", "trikotnik_kotne", 4,
           r"V enakokrakem trikotniku \(ABC\) je velikost notranjega kota ob osnovnici pri oglišču \(A\) enaka \(\alpha = 25^\circ 37'\). Zapišite oziroma izračunajte velikost preostalih dveh notranjih kotov trikotnika \(ABC\) ter velikost zunanjega kota pri oglišču \(C\).",
           r"\(\beta = 25^\circ 37'\), \(\gamma = 128^\circ 46'\), \(\gamma' = 51^\circ 14'\)",
           [("!β = α = 25° 37′", "Kota ob osnovnici sta enaka."), ("!γ = 180° − 51° 14′ = 128° 46′", ""),
            ("!γ′ = 180° − γ = 51° 14′", "Zunanji kot je sokot notranjega (enak je tudi α + β).")]),
    naloga("A5", "eksponentna_logaritemska", 4,
           r"Izračunajte absciso presečišča grafa funkcije \(f(x) = \left(\dfrac{1}{2}\right)^x\) in premice z enačbo \(y = 8\sqrt{2}\).",
           r"\(x = -\dfrac{7}{2}\)",
           [("(1/2)<sup>x</sup> = 8√2", ""), ("2<sup>−x</sup> = 2<sup>3</sup> · 2<sup>1/2</sup> = 2<sup>7/2</sup>", "Obe strani zapišemo kot potenci z osnovo 2."),
            ("−x = " + U("7", "2"), "Enačimo eksponenta."), ("!x = −" + U("7", "2"), "")]),
    naloga("A6", "polinomi_racionalna", 4,
           r"Dana je racionalna funkcija \(f(x) = \dfrac{6}{x - 3}\). Zapišite začetno vrednost in pol funkcije \(f\) ter narišite njen graf.",
           r"\(f(0) = -2\), pol \(x = 3\)",
           [("!f(0) = 6/(−3) = −2", "Začetna vrednost."), ("!x = 3", "Pol je ničla imenovalca."),
            (None, "Vodoravna asimptota je y = 0 (stopnja števca je manjša od stopnje imenovalca)."),
            ("@slika", mreza((-4.5, 9.5), (-7, 7), lambda X, Y: krivulja_omejena(X, Y, _f6, -4.5, 2.99, -7, 7)
                             + krivulja_omejena(X, Y, _f6, 3.01, 9.5, -7, 7) + crta(X, Y, 3, -7, 3, 7, crtkano=True)
                             + tocka(X, Y, 0, -2, "(0, −2)"), sirina=300))]),
    naloga("A7", "kotne_funkcije_pm", 4,
           r"Poenostavite izraz \(4\sin(x + 30^\circ) - 2\sqrt{3}\sin x\).",
           r"\(2\cos x\)",
           [("sin(x + 30°) = sin x cos 30° + cos x sin 30°", "Adicijski izrek."),
            ("= " + U("√3", "2") + " sin x + " + U("1", "2") + " cos x", ""),
            ("4 · (...) = 2√3 sin x + 2 cos x", ""), ("!2√3 sin x + 2 cos x − 2√3 sin x = 2 cos x", "")]),
    naloga("A8", ["obsegi_ploscine", "kvadratna_funkcija"], 5,
           r"V deltoidu \(ABCD\) je diagonala \(f\) za \(12\ \mathrm{cm}\) daljša od diagonale \(e\). Ploščina deltoida je \(742{,}5\ \mathrm{cm}^2\). Izračunajte dolžini diagonal \(e\) in \(f\).",
           r"\(e = 33\ \mathrm{cm}\), \(f = 45\ \mathrm{cm}\)",
           [("e · f / 2 = 742,5,  f = e + 12", ""), ("e(e + 12) = 1485", ""), ("e<sup>2</sup> + 12e − 1485 = 0", ""),
            ("(e − 33)(e + 45) = 0", "Negativna rešitev ni dolžina."), ("!e = 33 cm, f = 45 cm", "")]),
    naloga("A9", "eksponentna_logaritemska", 5,
           r"Rešite enačbo \(\log(8x) + \log x - \log(6x) = 1\).",
           r"\(x = \dfrac{15}{2}\)",
           [("log " + U("8x · x", "6x") + " = 1", "Pravili za vsoto in razliko logaritmov (x > 0)."), ("log " + U("4x", "3") + " = 1", ""),
            (U("4x", "3") + " = 10<sup>1</sup>", "Definicija logaritma."), ("!x = " + U("15", "2"), "Rešitev ustreza pogoju x > 0.")]),
    naloga("A10", "polinomi_racionalna", 6,
           r"Poenostavite izraz \(\dfrac{a + 3}{a^2 - a - 6} : \left(\dfrac{1}{a - 2} + \dfrac{1}{a^2 - 4}\right)\).",
           r"\(\dfrac{a - 2}{a - 3}\)",
           [("a<sup>2</sup> − a − 6 = (a − 3)(a + 2)", ""), ("a<sup>2</sup> − 4 = (a − 2)(a + 2)", ""),
            (U("1", "a − 2") + " + " + U("1", "(a − 2)(a + 2)") + " = " + U("a + 3", "(a − 2)(a + 2)"), ""),
            (U("a + 3", "(a − 3)(a + 2)") + " · " + U("(a − 2)(a + 2)", "a + 3"), "Deljenje je množenje z obratno vrednostjo."),
            ("!= " + U("a − 2", "a − 3"), "")]),
    naloga("A11", "linearna_funkcija", 6,
           r"Preglednica prikazuje količino komunalnih odpadkov, ki jih prebivalec Slovenije pridela v enem letu (vir: SURS)."
           + tabela(["Leto", "2014", "2015", "2016", "2017", "2018", "2019"], [["kg/prebivalca na leto", "433", "451", "465", "478", "495", "509"]])
           + r"Na grafu v poli sta označeni točki \(A\) (leto 2014) in \(B\) (leto 2019). Zapišite predpis linearne funkcije \(f(x) = kx + n\), katere graf poteka skozi točki \(A\) in \(B\). Koliko odpadkov bi pridelal prebivalec Slovenije v letu 2050, če bi količina odpadkov naraščala v skladu s tem modelom?",
           r"\(f(x) = 15{,}2x - 30179{,}8\); leta 2050 približno \(980{,}2\ \mathrm{kg}\)",
           [("A(2014, 433), B(2019, 509)", ""), ("k = (509 − 433)/(2019 − 2014) = 15,2", ""),
            ("509 = 15,2 · 2019 + n  ⇒  n = −30179,8", ""), ("!f(x) = 15,2x − 30179,8", ""),
            ("!f(2050) = 980,2 kg", "Po tem modelu bi prebivalec leta 2050 pridelal 980,2 kg odpadkov.")]),
    naloga("B1", ["polinomi_racionalna", "odvod_pm"], 10,
           r"Na sliki je graf funkcije \(f(x) = -2x^3 + 2x^2 + 2x - 2\)."
           + mreza((-3.5, 3.5), (-4.5, 4.5), lambda X, Y: krivulja_omejena(X, Y, _fb1, -3.5, 3.5, -4.5, 4.5), sirina=260)
           + r"1.1. Zapišite ničli funkcije \(f\) in za vsako ničlo zapišite, ali je sode ali lihe stopnje. Zapišite interval, na katerem je \(f(x) > 0\). (3 točke)<br>1.2. Izračunajte odvod funkcije \(f\) in izračunajte, pri kateri vrednosti spremenljivke \(x\) doseže funkcija \(f\) lokalni minimum. (7 točk)",
           r"1.1. \(x = 1\) (sode stopnje), \(x = -1\) (lihe stopnje); \((-\infty, -1)\) &nbsp; 1.2. \(f'(x) = -6x^2 + 4x + 2\); minimum pri \(x = -\dfrac{1}{3}\)",
           ["## 1.1", ("f(x) = −2(x − 1)<sup>2</sup>(x + 1)", "Razstavimo: −2(x³ − x² − x + 1) = −2(x − 1)²(x + 1)."),
            ("!x = 1 sode stopnje, x = −1 lihe stopnje", "Pri x = 1 se graf osi le dotakne."),
            ("!f(x) > 0 za x ∈ (−∞, −1)", "Vodilni koeficient je negativen."),
            "## 1.2", ("!f′(x) = −6x<sup>2</sup> + 4x + 2", ""), ("−6x<sup>2</sup> + 4x + 2 = 0  ⇒  3x<sup>2</sup> − 2x − 1 = 0", "Stacionarne točke."),
            ("x<sub>1</sub> = 1, x<sub>2</sub> = −" + U("1", "3"), ""),
            ("!x = −" + U("1", "3"), "Tam se f′ spremeni iz negativnega v pozitivno (pri x = 1 je lokalni maksimum).")]),
    naloga("B2", ["povrsine_prostornine", "zaporedja_pm"], 10,
           r"Iz kock z robom dolžine \(1\ \mathrm{cm}\) (bele in sive) sestavljamo geometrijska telesa, visoka eno kocko. Prvo telo ima na sredini belo kocko, ki jo obdaja \(8\) sivih kock. Vsako naslednje telo sestavimo tako, da dodamo dve beli kocki in nato telo iz belih kock obdamo s sivimi kockami. Na sliki so tlorisi nastalih teles."
           + tlorisi([("1. telo", ["GGG", "GWG", "GGG"]),
                      ("2. telo", ["GGG ", "GWGG", "GWWG", "GGGG"]),
                      ("3. telo", ["GGG  ", "GWG  ", "GWGGG", "GWWWG", "GGGGG"])])
           + r"2.1. Izračunajte prostornino in površino tretjega telesa na sliki. (4 točke)<br>2.2. Število sivih kock, ki jih potrebujemo za posamezno telo, sestavlja aritmetično zaporedje. Izpolnite preglednico (število sivih kock za 1., 2., 3. in 4. telo), zapišite diferenco \(d\) in splošni člen \(a_n\). Koliko sivih kock potrebujemo za 20. telo? (6 točk)",
           r"2.1. \(V = 21\ \mathrm{cm}^3\), \(P = 62\ \mathrm{cm}^2\) &nbsp; 2.2. \(8, 12, 16, 20\); \(d = 4\), \(a_n = 4n + 4\), \(a_{20} = 84\)",
           ["## 2.1", (None, "Tretje telo ima 5 belih in 16 sivih kock, skupaj 21 kock; je prizma z višino 1 cm."),
            ("!V = 21 · 1 cm<sup>3</sup> = 21 cm<sup>3</sup>", ""),
            ("S = 21 cm<sup>2</sup>, obseg tlorisa o = 20 cm", "Obseg preštejemo po robu tlorisa."),
            ("!P = 2S + o · v = 42 + 20 = 62 cm<sup>2</sup>", ""),
            "## 2.2", ("!8, 12, 16, 20", "Prešteti sive kvadratke v tlorisih; vsako telo ima 4 sive kocke več."),
            ("!d = 4", ""), ("!a<sub>n</sub> = 8 + (n − 1) · 4 = 4n + 4", ""),
            ("!a<sub>20</sub> = 84", "Za 20. telo potrebujemo 84 sivih kock.")]),
    naloga("B3", "kombinatorika_verjetnost", 10,
           r"Jošt je z računalniškim programom zapisal vsa štirimestna števila, ki se zapišejo s števkami od \(1\) do \(5\), pri čemer se nobena števka v zapisu števila ne ponovi.<br>3.1. Izračunajte, koliko števil je bilo izpisanih in koliko izmed njih je lihih. (4 točke)<br>3.2. Izmed vseh izpisanih števil je Jošt naključno izbral dve števili. Izračunajte verjetnost, da sta obe števili večji od \(5400\). (6 točk)",
           r"3.1. \(120\) števil, od tega \(72\) lihih &nbsp; 3.2. \(P = \dfrac{15}{7140} \doteq 0{,}0021\)",
           ["## 3.1", ("!5 · 4 · 3 · 2 = 120", "Variacije brez ponavljanja V₅⁴."),
            ("!3 · 4 · 3 · 2 = 72", "Zadnja števka je 1, 3 ali 5; ostala mesta zapolnimo s preostalimi štirimi števkami."),
            "## 3.2", ("n = C(120, 2) = 7140", "Vsi izbori dveh števil."),
            ("5412, 5413, 5421, 5423, 5431, 5432", "Števila, večja od 5400, se začnejo s 54; ostali dve mesti: 3 · 2 = 6 možnosti."),
            ("m = C(6, 2) = 15", ""), ("!P = 15/7140 ≐ 0,0021", "")]),
]
