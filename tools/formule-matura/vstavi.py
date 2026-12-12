#!/usr/bin/env python3
"""List s formulami na maturi na vrhu strani snovi (matematika, fizika).

Na vsako stran z razlago snovi (views/<predmet>/snov/.../<slug>_razlaga.html) takoj pod
glavo vstavi blok s sliko uradnega lista s formulami iz izpitne pole RIC. Formule, ki jih
dijak rabi pri tej snovi, so označene z nežnim markerjem. Če so vse na eni strani lista,
se pokaže samo ta stran, sicer obe. Pri matematiki ima blok stikalo osnovna / višja raven.

Slike strani so v public/images/formule-matura/ (iz pol z ukazom pdftoppm -r 144, obrezane
na `OBREZ`). Koordinate so v točkah PDF (595 × 842), kot jih izpiše `vrstice.py`
(pdftotext -bbox-layout). Ponovni zagon blok zamenja (med oznakama LIST-FORMUL).

Zagon:  python3 tools/formule-matura/vstavi.py
"""
import pathlib
import re

import list_html

# Snovi, kjer je list s formulami prepisan v HTML (list_html.py) in ne slika strani.
HTML_SNOVI = {"osnove_logike"}

KOREN = pathlib.Path(__file__).resolve().parents[2]
VIEWS = KOREN / "public" / "views"
ZACETEK, KONEC = "<!-- LIST-FORMUL -->", "<!-- /LIST-FORMUL -->"

# obrez strani (x0, y0, x1, y1 v točkah PDF)
OBREZ = {
    "or-03": (55, 68, 550, 772),
    "vr-03": (55, 68, 550, 760),
    "vr-04": (50, 68, 545, 710),
    "fiz-03": (55, 68, 550, 765),
    "fiz-04": (50, 68, 545, 785),
}

PDF = {
    "or": "https://www.ric.si/mma/M261-401-1-1.pdf/2026100708353389/?m=1791354933",
    "vr": "https://www.ric.si/mma/M261-402-1-1.pdf/2026100708353374/?m=1791354933",
    "fiz": "https://www.ric.si/mma/M251-411-1-1.pdf/2025101311090309/?m=1760346543",
}

# ---------------------------------------------------------------- matematika
# Vnos na listu: od naslova »(…)« do naslova naslednjega vnosa.
def _vnosi(stran, naslovi, konec, x0=68, x1=530):
    out = {}
    for i, (kljuc, y) in enumerate(naslovi):
        y_konec = naslovi[i + 1][1] if i + 1 < len(naslovi) else konec
        out[kljuc] = [(stran, x0, y - 3, x1, y_konec - 3)]
    return out

MAT_OR = _vnosi("or-03", [
    ("kubi", 93), ("evklid", 111), ("polmera", 157), ("heron", 218), ("ploscina", 259),
    ("krogla", 307), ("adicijski", 327), ("polovicni", 411), ("elipsa", 479),
    ("hiperbola", 520), ("parabola", 561), ("aritm", 611), ("geom", 636), ("limiti", 689),
    ("odklon", 715),
], 765)
MAT_VR = {}
MAT_VR.update(_vnosi("vr-03", [
    ("kubi", 99), ("evklid", 167), ("polmera", 215), ("heron", 281), ("ploscina", 323),
    ("krogla", 371), ("razdalja", 393), ("logaritem", 467), ("adicijski", 490),
    ("polovicni", 575), ("faktorizacija", 640),
], 736))
MAT_VR.update(_vnosi("vr-04", [
    ("razclenitev", 78), ("elipsa", 180), ("hiperbola", 224), ("parabola", 274),
    ("aritm", 327), ("geom", 354), ("limiti", 410), ("nedolocen", 441),
    ("po_delih", 487), ("volumen", 528), ("bernoulli", 587), ("odklon", 651),
], 702))

MAT_SNOV = {
    "algebrski_izrazi_enacbe_neenacbe": ["kubi"],
    "diferencialni_racun": ["limiti"],
    "funkcije": ["limiti"],
    "eksponentna": [],
    "korenska": [],
    "kotne": ["adicijski", "polovicni", "faktorizacija", "razclenitev"],
    "kvadratna": [],
    "linearna": ["razdalja"],
    "logaritemska": ["logaritem"],
    "polinomska": ["kubi"],
    "potencna": [],
    "racionalna": [],
    "geometrija_ravnina_prostor": ["evklid", "polmera"],
    "geometrijski_liki_telesa": ["heron", "polmera", "krogla"],
    "integralski_racun": ["nedolocen", "po_delih", "volumen"],
    "kombinatorika": [],
    "mnozice": [],
    "osnove_logike": [],
    "potence_koreni": ["kubi"],
    "pravokotni_koordinatni_sistem_ravnina": ["ploscina", "razdalja"],
    "statistika": ["odklon"],
    "stevilske_mnozice": [],
    "stoznice": ["elipsa", "hiperbola", "parabola"],
    "vektorji_ravnina_prostor": [],
    "verjetnostni_racun": ["bernoulli"],
    "zaporedja_vrste": ["aritm", "geom", "limiti"],
}

# ---------------------------------------------------------------- fizika
def _konst(y):
    return [("fiz-03", 70, y - 3, 440, y + 15)]

F = {}
for k, y in [("rz", 101), ("g", 119), ("c", 137), ("e0", 155), ("NA", 173), ("R", 191),
             ("G", 209), ("eps0", 227), ("mu0", 245), ("k", 263), ("h", 281), ("sigma", 299),
             ("mu", 317), ("muc2", 335), ("me", 354), ("mp", 372), ("mn", 390)]:
    F[k] = _konst(y)
F["konstante"] = [("fiz-03", 70, 98, 480, 406)]

def _p(stran, x0, x1, vrstice):
    for k, y0, y1 in vrstice:
        F[k] = [(stran, x0, y0, x1, y1)]

# 1. stran: Gibanje, Sila, Energija
_p("fiz-03", 68, 180, [("x_vt", 450, 471), ("s_vt", 471, 494), ("x_at", 494, 525),
                       ("v_at", 525, 547), ("v2", 547, 569), ("nu", 569, 602),
                       ("v_o", 602, 635), ("a_r", 635, 669)])
_p("fiz-03", 248, 315, [("g_r", 453, 487), ("F_G", 487, 521), ("kepler", 521, 556),
                        ("F_kx", 556, 577), ("F_pS", 577, 598), ("F_tr", 598, 619),
                        ("F_vzgon", 619, 641), ("F_ma", 641, 664), ("G_mv", 664, 688),
                        ("sunek", 688, 709), ("navor", 709, 731), ("dp", 731, 752)])
_p("fiz-03", 405, 528, [("energija", 452, 632)])
F["A_pV"] = [("fiz-03", 405, 633, 470, 653)]
# 2. stran: Elektrika, Magnetizem, Nihanje in valovanje
_p("fiz-04", 68, 150, [("I", 96, 122), ("coulomb", 122, 156), ("F_eE", 156, 174),
                       ("U_Es", 174, 203), ("E_plosca", 203, 232), ("e_CU", 232, 250),
                       ("C", 250, 280), ("W_e", 280, 308), ("U_RI", 308, 327),
                       ("R_upor", 327, 355), ("U_ef", 355, 386), ("P_UI", 386, 403)])
_p("fiz-04", 243, 312, [("F_IlB", 95, 114), ("F_IlBsin", 114, 134), ("F_evB", 134, 154),
                        ("B_zica", 154, 185), ("B_tuljava", 185, 211), ("M_NISB", 211, 230),
                        ("fluks", 230, 250), ("U_lvB", 250, 269), ("U_gen", 269, 290),
                        ("U_ind", 290, 316), ("L", 316, 343), ("W_m", 343, 370),
                        ("transf", 370, 400)])
_p("fiz-04", 408, 500, [("omega", 95, 114), ("x_nih", 114, 133), ("v_nih", 133, 153),
                        ("a_nih", 153, 175), ("t0_vzmet", 175, 204), ("t0_nihalo", 204, 233),
                        ("t0_LC", 233, 255), ("c_lnu", 255, 273), ("uklon", 273, 293),
                        ("j_tocka", 293, 322), ("doppler1", 322, 350), ("doppler2", 350, 387),
                        ("c_vrv", 387, 417), ("mach", 417, 444)])
# Toplota, Optika, Moderna fizika
_p("fiz-04", 66, 200, [("n_mol", 497, 526), ("pV", 526, 545), ("dl", 545, 564),
                       ("dV", 564, 583), ("en_zakon", 583, 602), ("Q_cm", 602, 621),
                       ("Q_qm", 621, 639), ("Wk_kT", 639, 668), ("P_Qt", 668, 695),
                       ("P_prev", 695, 722), ("j_PS", 722, 747), ("j_sT4", 747, 768)])
F["toplota"] = [("fiz-04", 66, 476, 200, 768)]
F["optika"] = [("fiz-04", 243, 476, 315, 612)]
_p("fiz-04", 408, 505, [("Wf_h", 497, 517), ("Wf_Ai", 517, 536), ("Wf_dWn", 536, 556),
                        ("dmc2", 556, 576), ("razpad", 576, 604), ("lambda", 604, 632),
                        ("aktivnost", 632, 651)])

FIZ_SNOV = {
    "astronomija": ["rz", "g", "c", "G", "sigma", "nu", "v_o", "a_r", "g_r", "F_G", "kepler",
                    "j_tocka", "doppler1", "doppler2", "j_sT4"],
    "atom": ["c", "e0", "h", "me", "c_lnu", "Wf_h", "Wf_Ai", "Wf_dWn"],
    "atomsko_jedro": ["c", "mu", "muc2", "me", "mp", "mn", "dmc2", "razpad", "lambda",
                      "aktivnost"],
    "delo_energija": ["g", "energija"],
    "elektricni_naboj_polje": ["e0", "eps0", "coulomb", "F_eE", "U_Es", "E_plosca", "e_CU",
                               "C", "W_e"],
    "elektricni_tok": ["e0", "I", "U_RI", "R_upor", "U_ef", "P_UI"],
    "fizikalne_kolicine_enote": ["konstante"],
    "gibalna_kolicina": ["F_ma", "G_mv", "sunek"],
    "indukcija": ["fluks", "U_lvB", "U_gen", "U_ind", "L", "W_m", "transf"],
    "magnetno_polje": ["e0", "mu0", "F_IlB", "F_IlBsin", "F_evB", "B_zica", "B_tuljava",
                       "M_NISB"],
    "newtonovi_zakoni_gravitacija": ["rz", "g", "G", "a_r", "g_r", "F_G", "kepler", "F_kx",
                                     "F_tr", "F_ma"],
    "nihanje": ["F_kx", "omega", "x_nih", "v_nih", "a_nih", "t0_vzmet", "t0_nihalo", "t0_LC"],
    "notranja_energija_toplota": ["NA", "R", "k", "sigma", "A_pV", "toplota"],
    "premo_krivo_gibanje": ["g", "x_vt", "s_vt", "x_at", "v_at", "v2", "nu", "v_o", "a_r"],
    "sila_navor": ["g", "F_kx", "F_tr", "F_ma", "navor"],
    "svetloba_optika": ["c", "c_lnu", "uklon", "optika"],
    "tekocine": ["g", "F_pS", "F_vzgon", "dp"],
    "temperatura": ["NA", "R", "k", "n_mol", "pV", "dl", "dV", "Wk_kT"],
    "valovanje": ["c", "c_lnu", "uklon", "j_tocka", "doppler1", "doppler2", "c_vrv", "mach"],
}

# ---------------------------------------------------------------- izris
def _oznake(okvirji):
    """Okvirje po straneh zloži in sosednje v istem stolpcu združi v en poteg."""
    po_straneh = {}
    for s, x0, y0, x1, y1 in okvirji:
        po_straneh.setdefault(s, []).append([x0, y0, x1, y1])
    for s, lst in po_straneh.items():
        lst.sort(key=lambda b: (b[0], b[1]))
        zdruzeni = []
        for b in lst:
            z = zdruzeni[-1] if zdruzeni else None
            if z and abs(z[0] - b[0]) < 2 and b[1] - z[3] < 4:
                z[2] = max(z[2], b[2])
                z[3] = max(z[3], b[3])
            else:
                zdruzeni.append(b)
        po_straneh[s] = zdruzeni
    return po_straneh


def _stran(slika, okvirji, napis, alt):
    x0, y0, x1, y1 = OBREZ[slika]
    w, h = x1 - x0, y1 - y0
    spani = "".join(
        f'<span class="lf-oznaka" style="left:{(a - x0) / w * 100:.2f}%;top:{(b - y0) / h * 100:.2f}%;'
        f'width:{(c - a) / w * 100:.2f}%;height:{(d - b) / h * 100:.2f}%"></span>'
        for a, b, c, d in okvirji
    )
    src = f"/images/formule-matura/{slika}.webp"
    return (
        f'<figure class="lf-stran"><a class="lf-papir" href="{src}" target="_blank" rel="noopener">'
        f'<img src="{src}" alt="{alt}" loading="lazy">{spani}</a>'
        f"<figcaption>{napis}</figcaption></figure>"
    )


def _plosca(strani_lista, vnosi, kljuci, ime, razred=""):
    okvirji = [o for k in kljuci for o in vnosi.get(k, [])]
    oz = _oznake(okvirji)
    if not oz:
        return (
            f'<div class="lf-plosca{razred}"><p class="lf-prazno">Na listu za {ime} za to snov ni '
            f"formul, zato si jih moraš zapomniti. Cel list: "
            + ", ".join(f'<a href="/images/formule-matura/{s}.webp" target="_blank" rel="noopener">'
                        f"{i + 1}. stran</a>" if len(strani_lista) > 1 else
                        f'<a href="/images/formule-matura/{s}.webp" target="_blank" rel="noopener">odpri</a>'
                        for i, s in enumerate(strani_lista))
            + ".</p></div>"
        )
    n = len(strani_lista)
    figure = []
    for i, s in enumerate(strani_lista):
        if s not in oz:
            continue
        if n == 1:
            napis = f"{ime[0].upper() + ime[1:]} · list ima 1 stran"
        elif len(oz) == 1:
            drugo = 2 - i
            napis = f"{i + 1}. stran od {n} (na {drugo}. strani za to snov ni ničesar)"
        else:
            napis = f"{i + 1}. stran od {n}"
        figure.append(_stran(s, oz[s], napis, f"List s formulami na maturi, {ime}, {i + 1}. stran"))
    ena = " lf-ena" if len(figure) == 1 else ""
    return f'<div class="lf-plosca{razred}"><div class="lf-strani{ena}">{"".join(figure)}</div></div>'


def blok_matematika(kljuci, html=False):
    if html:
        plosca_or = list_html.plosca(list_html.OR, kljuci, "osnovno raven", " lf-plosca-or")
        plosca_vr = list_html.plosca(list_html.VR, kljuci, "višjo raven", " lf-plosca-vr")
        opis = ('Ta list dobiš priložen izpitni poli. Z <span class="lf-legenda"><span class="lf-vzorec">'
                '</span>označenimi</span> formulami rešuješ spodnje naloge.')
    else:
        plosca_or = _plosca(["or-03"], MAT_OR, kljuci, "osnovno raven", " lf-plosca-or")
        plosca_vr = _plosca(["vr-03", "vr-04"], MAT_VR, kljuci, "višjo raven", " lf-plosca-vr")
        opis = ('Ta list dobiš priložen izpitni poli. <span class="lf-legenda"><span class="lf-vzorec">'
                '</span>Označene</span> formule uporabljaš v tej snovi.')
    return f"""{ZACETEK}
        <section class="list-formul" aria-labelledby="lf-naslov">
          <div class="lf-glava">
            <div>
              <h2 id="lf-naslov">List s formulami na maturi</h2>
              <p>{opis}</p>
            </div>
            <div class="lf-raven" role="radiogroup" aria-label="Raven">
              <input type="radio" name="lf-raven" id="lf-or" checked><label for="lf-or">Osnovna raven</label>
              <input type="radio" name="lf-raven" id="lf-vr"><label for="lf-vr">Višja raven</label>
            </div>
          </div>
          {plosca_or}
          {plosca_vr}
          <p class="lf-vir">Vir: izpitni poli Matematika, spomladanski rok 2026, © Državni izpitni center (RIC). PDF: <a href="{PDF['or']}" target="_blank" rel="noopener">osnovna raven</a>, <a href="{PDF['vr']}" target="_blank" rel="noopener">višja raven</a></p>
        </section>
        {KONEC}"""


def blok_fizika(kljuci):
    plosca = _plosca(["fiz-03", "fiz-04"], F, kljuci, "fiziko")
    return f"""{ZACETEK}
        <section class="list-formul" aria-labelledby="lf-naslov">
          <div class="lf-glava">
            <div>
              <h2 id="lf-naslov">Konstante in enačbe na maturi</h2>
              <p>Ta list dobiš priložen izpitni poli. <span class="lf-legenda"><span class="lf-vzorec"></span>Označene</span> konstante in enačbe uporabljaš v tej snovi.</p>
            </div>
          </div>
          {plosca}
          <p class="lf-vir">Vir: izpitna pola Fizika, spomladanski rok 2025, © Državni izpitni center (RIC). <a href="{PDF['fiz']}" target="_blank" rel="noopener">Odpri PDF</a></p>
        </section>
        {KONEC}"""


def vstavi(pot, blok):
    t = pot.read_text(encoding="utf8")
    if ZACETEK in t:
        t = re.sub(re.escape(ZACETEK) + r".*?" + re.escape(KONEC), lambda _: blok, t, flags=re.S)
    else:
        i = t.index('<header class="page-header">')
        j = t.index("</header>", i) + len("</header>")
        t = t[:j] + "\n\n        " + blok + t[j:]
    # stara slika lista v bloku »Formule na maturi« ni več potrebna
    t = re.sub(r'\s*<div class="matura-slika">\s*<img[^>]*>\s*(?:<span class="caption">.*?</span>\s*)?</div>',
               "", t, flags=re.S)
    pot.write_text(t, encoding="utf8")


def main():
    for slug, kljuci in MAT_SNOV.items():
        poti = list((VIEWS / "matematika" / "snov").glob(f"**/{slug}_razlaga.html"))
        assert len(poti) == 1, (slug, poti)
        for k in kljuci:
            assert k in MAT_OR or k in MAT_VR, (slug, k)
        vstavi(poti[0], blok_matematika(kljuci, slug in HTML_SNOVI))
    for slug, kljuci in FIZ_SNOV.items():
        pot = VIEWS / "fizika" / "snov" / slug / f"{slug}_razlaga.html"
        for k in kljuci:
            assert k in F, (slug, k)
        vstavi(pot, blok_fizika(kljuci))
    print(f"{len(MAT_SNOV)} strani matematike, {len(FIZ_SNOV)} strani fizike")


if __name__ == "__main__":
    main()
