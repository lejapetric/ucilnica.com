# python3 tools/matura/uradne/biologija/gradi.py
# Prave pole RIC iz biologije (splošna matura) z rešitvami in razlagami → api/data/uradne/biologija.json
#
# Vsak rok je v svoji datoteki r<leto>_<rok>[_2].py z LETO, ROK, [IZVEDBA], DATUM, RIC (povezave na PDF),
# POLA1 (40 nalog izbirnega tipa) in POLA2 (7 strukturiranih nalog po 10 točk; del A 1–5, del B 6–7).
# Starejše pole imajo drugačno zgradbo (glej OBLIKE): 2012–2015 44 izbirnih nalog in 7 strukturiranih po 9 točk
# (izbereš 4), 2004–2011 40 izbirnih nalog in 9 strukturiranih (izbereš 5, 120 minut; od 2008 po 8 točk).
# Gradniki so isti kot pri vadbenih polah (tools/matura/biologija/gradi.py), le odgovori se ne premešajo:
#   M(poglavje, vprasanje, [A, B, C, D], "C", razlaga, slika)   izbire = tab_izbire(glava, vrstice), če so v preglednici
#   S(naslov, [poglavja], uvod, [P(...), ...], slika)            P(tocke, besedilo, rezultat, razlaga, slika)
#   opis("...")                                                  opis slike iz uradne pole (slik tujih avtorjev ne objavljamo)
#   rodovnik_ric(osebe, poroke, otroci)                          rodovnik z oznakami in genotipi
#   drevo(("A", (("B", "C"), "D")), stevilke=True)              kladogram iz gnezdenih parov (vozlišča oštevilčena)
# Besedila nalog so prepisana z uradnih pol, rešitve po navodilih za ocenjevanje RIC, razlage so naše.
import glob
import html
import importlib.util
import json
import os
import runpy

TU = os.path.dirname(os.path.abspath(__file__))
MATURA = os.path.join(TU, "..", "..")
KOREN = os.path.join(MATURA, "..", "..")
IZHOD = os.path.join(KOREN, "api", "data", "uradne", "biologija.json")
ROK_RED = {"predmaturitetni": -1, "spomladanski": 0, "jesenski": 1}


def _nalozi(ime, pot):
    spec = importlib.util.spec_from_file_location(ime, pot)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


g = _nalozi("fizika_gradi", os.path.join(MATURA, "fizika", "gradi.py"))
slike = _nalozi("biologija_slike", os.path.join(MATURA, "biologija", "slike.py"))
g.PRAVILA = {}
g.TOCKE_STRUKTURIRANE = 10

VIR = ("Prava pola splošne mature ({opis}). Avtor nalog je Državni izpitni center (RIC), ki ima nanje vse avtorske "
       "pravice; objavljeno z dovoljenjem RIC. Slike tujih avtorjev iz uradne pole so nadomeščene z našimi risbami ali "
       "opisi. Rešitve in razlage so delo Učilnica.com.")


def _koraki(k):
    if k is None or k == "":
        return []
    return [(None, k)] if isinstance(k, str) else list(k)


def M(poglavje, vprasanje, izbire, pravilna, razlaga, slika=None):
    return g.M(poglavje, vprasanje, izbire, pravilna, _koraki(razlaga), slika)


def P(tocke_, besedilo, rezultat=None, razlaga=None, slika=None):
    if tocke_ is None:
        return g.P(None, besedilo, slika=slika)
    koraki = [("!" + rezultat, razlaga if isinstance(razlaga, str) else "")]
    if isinstance(razlaga, list):
        koraki += razlaga
    return g.P(tocke_, besedilo, rezultat, koraki, slika)


def S(naslov, poglavja, uvod, deli, slika=None):
    return g.S(naslov, poglavja, uvod, deli, slika)


def tab_izbire(glava, vrstice):
    """Izbire, ki so v uradni poli v preglednici: vsaka izbira je vrstica, stolpci so poimenovani z glavo."""
    return ["; ".join(f"<em>{h}</em>: {v}" for h, v in zip(glava, vr)) for vr in vrstice]


def opis(besedilo):
    return f'<p class="mn-opis-slike"><em>Slika v uradni poli:</em> {besedilo}</p>'


_AK = {"F": "fenilalanin", "L": "levcin", "I": "izolevcin", "M": "metionin", "V": "valin", "S": "serin", "P": "prolin",
       "T": "treonin", "A": "alanin", "Y": "tirozin", "*": "stop", "H": "histidin", "Q": "glutamin", "N": "asparagin",
       "K": "lizin", "D": "asparaginska kislina", "E": "glutaminska kislina", "C": "cistein", "W": "triptofan", "R": "arginin",
       "G": "glicin"}
_KOD = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"


def genski_kod():
    """Preglednica genskega koda (kodoni mRNA), 16 vrstic po 4 kodone."""
    b = "UCAG"
    vrstice = []
    for i in b:
        for k in b:
            vrstice.append([f"{i}{j}{k} {_AK[_KOD[16 * b.index(i) + 4 * b.index(j) + b.index(k)]]}" for j in b])
    return g.tabela(["U na 2. mestu", "C na 2. mestu", "A na 2. mestu", "G na 2. mestu"], vrstice)


_RIM = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"]


def rodovnik_ric(osebe, poroke, otroci, napis=None, razmik=34):
    """osebe: [("II/4", x, "m"/"z"/"?", bolan, "genotip")], x v enotah razmika.
    poroke: [("I/1", "I/2")]; otroci: [(("I/1", "I/2"), ["II/2", "II/3"])]."""
    r, dy, L, T = 10, 62, 40, 24
    poz = {}
    for o, x, *_ in osebe:
        gen = _RIM.index(o.split("/")[0])
        poz[o] = (L + x * razmik, T + gen * dy)
    sir = max(x for x, _ in poz.values()) + 40
    vis = max(y for _, y in poz.values()) + 36
    d = []
    for gen in sorted({y for _, y in poz.values()}):
        d.append(slike._besedilo(14, gen + 4, _RIM[(gen - T) // dy], "s-txt-k1", "middle", 12))
    for a, b in poroke:
        (x1, y), (x2, _) = poz[a], poz[b]
        d.append(f'<line class="s-crta" x1="{min(x1, x2) + r}" y1="{y}" x2="{max(x1, x2) - r}" y2="{y}"/>')
    for (a, b), ot in otroci:
        sx, y = (poz[a][0] + poz[b][0]) / 2, poz[a][1]
        yb = y + dy / 2
        d.append(f'<line class="s-crta" x1="{sx}" y1="{y}" x2="{sx}" y2="{yb}"/>')
        xs = [poz[k][0] for k in ot]
        d.append(f'<line class="s-crta" x1="{min(xs + [sx])}" y1="{yb}" x2="{max(xs + [sx])}" y2="{yb}"/>')
        for k in ot:
            d.append(f'<line class="s-crta" x1="{poz[k][0]}" y1="{yb}" x2="{poz[k][0]}" y2="{poz[k][1] - r}"/>')
    for o, x, spol, bolan, genotip in osebe:
        X, Y = poz[o]
        polno = 'fill="#4F46E5"' if bolan else 'class="s-prazna"'
        if spol == "m":
            d.append(f'<rect {polno} x="{X - r}" y="{Y - r}" width="{2 * r}" height="{2 * r}"/>')
        elif spol == "z":
            d.append(f'<circle {polno} cx="{X}" cy="{Y}" r="{r}"/>')
        else:
            d.append(f'<path {polno} d="M{X},{Y - r - 2} L{X + r + 2},{Y} L{X},{Y + r + 2} L{X - r - 2},{Y} z"/>')
            d.append(slike._besedilo(X, Y + 4, "?", "s-txt-b", "middle", 10))
        if genotip and spol != "?":
            d.append(slike._besedilo(X, Y + 4, genotip, "s-txt-b" if not bolan else "s-txt-muted", "middle", 9))
        d.append(slike._besedilo(X, Y + r + 13, o.split("/")[1], "s-txt-muted", "middle", 10))
    return slike.fig(slike._svg(sir, vis, "Rodovnik", "".join(d)), napis)


def drevo(koren, napis=None, stevilke=True, dx=46, dy=24):
    """Pravokotni kladogram: listi so nizi, notranja vozlišča terke. Notranja vozlišča so oštevilčena od korena navzdol."""
    listi = []

    def globina(v):
        return 0 if isinstance(v, str) else 1 + max(globina(c) for c in v)
    G = globina(koren)
    d, st = [], [0]
    xl = 20 + G * dx

    def risi(v, gl):
        if isinstance(v, str):
            y = 20 + len(listi) * dy
            listi.append(v)
            d.append(slike._besedilo(xl + 6, y + 4, v, "s-txt-b", "start", 11))
            return xl, y
        st[0] += 1
        moja = st[0]
        x = 20 + gl * dx
        pts = [risi(c, gl + 1) for c in v]
        ys = [p[1] for p in pts]
        y = (min(ys) + max(ys)) / 2
        d.append(f'<line class="s-crta" x1="{x}" y1="{min(ys)}" x2="{x}" y2="{max(ys)}"/>')
        for cx, cy in pts:
            d.append(f'<line class="s-crta" x1="{x}" y1="{cy}" x2="{cx}" y2="{cy}"/>')
        if stevilke:
            d.append(f'<circle cx="{x}" cy="{y}" r="8" class="s-prazna"/>')
            d.append(slike._besedilo(x, y + 4, moja, "s-txt-b", "middle", 9))
        return x, y
    x0, y0 = risi(koren, 0)
    d.insert(0, f'<line class="s-crta" x1="{x0 - 14}" y1="{y0}" x2="{x0}" y2="{y0}"/>')
    sir = xl + 12 + max(len(t) for t in listi) * 7
    return slike.fig(slike._svg(sir + 10, 20 + len(listi) * dy, "Filogenetsko drevo", "".join(d)), napis)


# Zgradba pol po letih: (od leta, nalog v poli 1, nalog v poli 2, izbereš, točk na nalogo pole 2 ali None, minut pole 2)
OBLIKE = [
    (2016, 40, 7, None, 10, 90),
    (2012, 44, 7, 4, 9, 90),
    (2008, 40, 9, 5, 8, 120),
    (2004, 40, 9, 5, None, 120),
]


def oblika(leto):
    return next(o for o in OBLIKE if leto >= o[0])


def zgradi(pot):
    ns = runpy.run_path(pot, init_globals={
        "M": M, "S": S, "P": P, "tab_izbire": tab_izbire, "drevo": drevo, "genski_kod": genski_kod, "opis": opis, "rodovnik_ric": rodovnik_ric,
        "tabela": g.tabela, "graf": g.graf,
        **{k: v for k, v in vars(slike).items() if not k.startswith("_") and callable(v)}})
    leto, rok, izvedba, datum, ric = ns["LETO"], ns["ROK"], ns.get("IZVEDBA", 1), ns["DATUM"], ns["RIC"]
    pripona = "" if izvedba == 1 else f"-{izvedba}"
    opis_roka = f"{rok} rok {leto}" + (f", {izvedba}. izpitni dan" if izvedba > 1 else "")
    skupno = {"predmet": "biologija", "raven": "enotna", "leto": leto, "rok": rok, "izvedba": izvedba, "datum": datum,
              "ocenjevanje": ric.get("ocenjevanje")}
    pole = []
    _, n1, n2, izberi, tocke2, cas2 = oblika(leto)
    pola1 = ns["POLA1"]
    assert len(pola1) == n1, f"{pot}: pola 1 ima {len(pola1)} nalog"
    pole.append({
        "id": f"ric-biologija-{leto}-{rok}{pripona}-1", **skupno, "stevilka": 1, "pdf": ric.get(1),
        "naslov": f"Biologija, {opis_roka}, izpitna pola 1",
        "navodilo": f"90 minut, {n1} nalog izbirnega tipa, vsaka je vredna 1 točko ({n1} točk). Dovoljeno je računalo.",
        "vir": VIR.format(opis=f"biologija, {opis_roka}, izpitna pola 1"),
        "naloge": [{"id": str(i + 1), **g.izbirna(n)} for i, n in enumerate(pola1)],
    })
    pola2 = ns["POLA2"]
    assert len(pola2) == n2, f"{pot}: pola 2 ima {len(pola2)} nalog"
    naloge = []
    for i, s in enumerate(pola2):
        if izberi is None:
            s = dict(s, naslov=f"{'Del A' if i < 5 else 'Del B'} · {s['naslov']}")
        else:
            s = dict(s, naslov=f"{_RIM[i]}. {s['naslov']}")
        g.TOCKE_STRUKTURIRANE = tocke2 if tocke2 else sum(d["t"] or 0 for d in s["deli"])
        naloge.append({"id": str(i + 1), **g.strukturirana(i + 1, s)})
    if izberi is None:
        navodilo2 = ("90 minut, 7 strukturiranih nalog po 10 točk. V delu A (naloge 1–5) izberi in reši 3, "
                     "v delu B (nalogi 6 in 7) izberi in reši 1 (40 točk). Dovoljeno je računalo.")
    elif tocke2:
        navodilo2 = (f"{cas2} minut, {n2} strukturiranih nalog po {tocke2} točk. Izberi in reši {izberi} "
                     f"({izberi * tocke2} točk). Dovoljeno je računalo.")
    else:
        navodilo2 = f"{cas2} minut, {n2} strukturiranih nalog. Izberi in reši {izberi}. Dovoljeno je računalo."
    pole.append({
        "id": f"ric-biologija-{leto}-{rok}{pripona}-2", **skupno, "stevilka": 2, "pdf": ric.get(2),
        "naslov": f"Biologija, {opis_roka}, izpitna pola 2",
        "navodilo": navodilo2,
        "vir": VIR.format(opis=f"biologija, {opis_roka}, izpitna pola 2"),
        "naloge": naloge,
    })
    return pole


def main():
    pole = []
    for pot in sorted(glob.glob(os.path.join(TU, "r*.py"))):
        pole += zgradi(pot)
    pole.sort(key=lambda p: (-p["leto"], ROK_RED[p["rok"]], p["izvedba"], p["stevilka"]))
    podvojeni = sorted({p["id"] for p in pole if sum(q["id"] == p["id"] for q in pole) > 1})
    assert not podvojeni, f"podvojeni id-ji (manjka IZVEDBA = 2?): {podvojeni}"
    os.makedirs(os.path.dirname(IZHOD), exist_ok=True)
    with open(IZHOD, "w", encoding="utf-8") as f:
        json.dump(pole, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(f"{len(pole)} pol, {sum(len(p['naloge']) for p in pole)} nalog → {os.path.relpath(IZHOD, KOREN)}")


if __name__ == "__main__":
    main()
