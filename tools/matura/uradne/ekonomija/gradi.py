# python3 tools/matura/uradne/ekonomija/gradi.py
# Prave pole RIC iz ekonomije (splošna matura) z rešitvami in razlagami → api/data/uradne/ekonomija.json
#
# Vsak rok je v svoji datoteki r<leto>_<rok>.py z LETO, ROK, DATUM, MINUT = (pola 1, pola 2), TOCKE = (pola 1, pola 2),
# NAVODILO = {1: "...", 2: "..."} po potrebi nadomesti samodejno navodilo pole (npr. pola z izbirnimi nalogami).
# RIC = {"pola1": url, "pola2": url, "ocenjevanje": url[, "ocenjevanje2": url]} ter POLA1 in POLA2 (seznama nalog).
# Gradniki:
#   N([poglavja], uvod, [P(...), ...], naslov="", slika=None)   naloga z enim ali več vprašanji
#   P(tocke, besedilo, rezultat, razlaga, slika)                 vprašanje; P(None, besedilo) je besedilo med vprašanji
#   izb(["...", "..."])                                          izbire A, B, C ... (naloge izbirnega tipa, obkroževanje)
#   tabela(glava, vrstice), opis("...")                          preglednica; opis slike iz uradne pole
#   povezi(levo, desno), da_ne([trditve])                        povezovanje pojmov; trditve DA/NE
#   OP, PP, EL, PS, TS, BDP, INF, DEN, POL, MM, EU              kratice poglavij (glej KRATICE)
# Naloga z enim samim vprašanjem nima podštevilke (npr. »3.«), sicer so vprašanja oštevilčena (»3.1.«, »3.2.«).
# Besedila nalog so prepisana z uradnih pol, rešitve po navodilih za ocenjevanje RIC, razlage so naše.
import glob
import importlib.util
import json
import os
import re
import runpy

TU = os.path.dirname(os.path.abspath(__file__))
MATURA = os.path.join(TU, "..", "..")
KOREN = os.path.join(MATURA, "..", "..")
IZHOD = os.path.join(KOREN, "api", "data", "uradne", "ekonomija.json")
ROK_RED = {"predmaturitetni": -1, "spomladanski": 0, "jesenski": 1}

_spec = importlib.util.spec_from_file_location("fizika_gradi_ekn", os.path.join(MATURA, "fizika", "gradi.py"))
g = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(g)
g.PRAVILA = {}

VIR = ("Prava pola splošne mature ({opis}). Avtor nalog je Državni izpitni center (RIC), ki ima nanje vse avtorske "
       "pravice; objavljeno z dovoljenjem RIC. Slike iz uradne pole so nadomeščene z našimi preglednicami ali opisi. "
       "Rešitve in razlage so delo Učilnica.com.")


def P(tocke_, besedilo, rezultat=None, razlaga=None, slika=None):
    if tocke_ is None:
        return {"t": None, "b": besedilo, "r": None, "k": [], "s": slika}
    koraki = [("!" + rezultat, razlaga if isinstance(razlaga, str) else "")]
    if isinstance(razlaga, list):
        koraki += [(None, k) if isinstance(k, str) else k for k in razlaga]
    return {"t": tocke_, "b": besedilo, "r": rezultat, "k": koraki, "s": slika}


def N(poglavja, uvod, deli, naslov="", slika=None):
    return {"poglavja": poglavja, "uvod": uvod, "deli": deli, "naslov": naslov, "slika": slika}


def izb(izbire, crke="ABCDEFGH"):
    li = "".join(f'<li><span class="izbira-crka">{c}</span><span>{g.oblikuj(t)}</span></li>' for c, t in zip(crke, izbire))
    return f'<ol class="pola-izbire">{li}</ol>'


def I(st, poglavja, besedilo, izbire, pravilna, slika=""):
    """Naloga izbirnega tipa (1 točka); razlaga je v slovarju RAZ1 (ali RAZ2) pod številko naloge st."""
    i = "ABCDEFGH".index(pravilna)
    d = P(1, g.oblikuj(besedilo) + slika + izb(izbire), f"{pravilna} ({izbire[i].rstrip('.')})", "")
    return {"poglavja": poglavja, "uvod": "", "deli": [d], "naslov": "", "slika": None, "raz": st}


def opis(besedilo):
    return f'<p class="mn-opis-slike"><em>Slika v uradni poli:</em> {besedilo}</p>'


def _naloga(st, n, poglavja):
    for p in n["poglavja"]:
        assert p in poglavja, f"naloga {st}: neznano poglavje {p}"
    vprasanja = [d for d in n["deli"] if d["t"] is not None]
    eno = len(vprasanja) == 1
    besedilo = [f'<p class="pola-naslov-naloge"><strong>{n["naslov"]}</strong></p>'] if n["naslov"] else []
    if n["uvod"]:
        besedilo.append(f"<p>{g.oblikuj(n['uvod'])}</p>")
    if n["slika"]:
        besedilo.append(n["slika"])
    rezultati, koraki, skupaj, k = [], [], 0, 0
    ze = set()
    for d in n["deli"]:
        if d["t"] is None:
            if d["b"]:
                besedilo.append(d["b"] if d["b"].startswith("<") else f"<p>{g.oblikuj(d['b'])}</p>")
            if d["s"]:
                besedilo.append(d["s"])
            continue
        k += 1
        skupaj += d["t"]
        oznaka = f"{st}." if eno else f"{st}.{k}."
        tekst = g.oblikuj(d["b"])
        m = re.search(r'<(ol|table|p) ', tekst)
        tekst, ostalo = (tekst[:m.start()], tekst[m.start():]) if m else (tekst, "")
        besedilo.append(f'<p class="pola-vprasanje"><strong>{oznaka}</strong> {tekst} <em>({g.tocke(d["t"])})</em></p>{ostalo}')
        if d["s"]:
            besedilo.append(d["s"])
        rezultati.append(f"<strong>{oznaka}</strong> {g.oblikuj(d['r'])}")
        koraki.append(f'<div class="rk-korak rk-naslov"><div class="rk-v">{oznaka}</div></div>')
        koraki += g.rokopis(d["k"], ze)
    return {
        "id": str(st),
        "poglavje": n["poglavja"],
        "tocke": skupaj,
        "besedilo": "".join(besedilo),
        "rezultat": "<br>".join(rezultati),
        "razlaga": '<div class="rokopis">' + "".join(koraki) + "</div>",
    }


KRATICE = {"OP": "osnovni_ekonomski_pojmi", "PP": "povprasevanje_ponudba", "EL": "elasticnost", "PS": "podjetje_stroski",
           "TS": "trzne_strukture", "BDP": "bdp_rast", "INF": "inflacija_brezposelnost", "DEN": "denar_banke",
           "POL": "ekonomska_politika", "MM": "mednarodna_menjava", "EU": "evropska_unija_ekonomija"}


def poveži(levo, desno, crke="ABCDEFGH"):
    """Naloga povezovanja: levi stolpec s črkami, desni stolpec s črtami za vpis črke."""
    return g.tabela(["Pojem", "Primer oziroma opis"],
                    [[f"{c} {l}" if l else "", "___ " + d if d else ""]
                     for c, l, d in zip(crke, levo + [""] * (len(desno) - len(levo)), desno + [""] * (len(levo) - len(desno)))])


def da_ne(trditve):
    """Trditve, pri katerih dijak vpiše DA ali NE."""
    return "".join(f"<p>___ {g.oblikuj(t)}</p>" for t in trditve)


def zgradi(pot, poglavja):
    ns = runpy.run_path(pot, init_globals={"N": N, "P": P, "I": I, "izb": izb, "tabela": g.tabela, "opis": opis,
                                           "povezi": poveži, "da_ne": da_ne, **KRATICE})
    leto, rok, datum, ric, tocke = ns["LETO"], ns["ROK"], ns["DATUM"], ns["RIC"], ns["TOCKE"]
    opis_roka = f"{rok} rok {leto}"
    pole = []
    for st, kljuc in ((1, "POLA1"), (2, "POLA2")):
        raz = ns.get(f"RAZ{st}", {})
        for i, n in enumerate(ns[kljuc]):
            if "raz" in n:
                assert n["raz"] == i + 1 and n["raz"] in raz, f"{pot}: pola {st}, naloga {i + 1} nima razlage"
                d = n["deli"][0]
                d["k"][0] = (d["k"][0][0], raz[n["raz"]])
        naloge = [_naloga(i + 1, n, poglavja) for i, n in enumerate(ns[kljuc])]
        t = sum(n["tocke"] for n in naloge)
        assert t == tocke[st - 1], f"{pot}: pola {st} ima {t} točk, pričakovano {tocke[st - 1]}"
        ocen = ric.get(f"ocenjevanje{st}") or ric.get("ocenjevanje")
        pole.append({
            "id": f"ric-ekonomija-{leto}-{rok}-{st}", "predmet": "ekonomija", "raven": "enotna", "leto": leto, "rok": rok,
            "izvedba": 1, "stevilka": st, "datum": datum, "pdf": ric.get(f"pola{st}"), "ocenjevanje": ocen,
            "naslov": f"Ekonomija, {opis_roka}, izpitna pola {st}",
            "navodilo": ns.get("NAVODILO", {}).get(st) or f"{ns['MINUT'][st - 1]} minut, {len(naloge)} nalog, {t} točk. Dovoljeno je računalo.",
            "vir": VIR.format(opis=f"ekonomija, {opis_roka}, izpitna pola {st}"), "naloge": naloge,
        })
    return pole


if __name__ == "__main__":
    with open(os.path.join(KOREN, "api", "data", "snovi.json"), encoding="utf-8") as f:
        poglavja = {s["slug"] for s in json.load(f) if s["predmet"] == "ekonomija"}
    pole = []
    for pot in sorted(glob.glob(os.path.join(TU, "r*.py"))):
        pole += zgradi(pot, poglavja)
    pole.sort(key=lambda p: (-p["leto"], ROK_RED[p["rok"]], p["stevilka"]))
    assert len({p["id"] for p in pole}) == len(pole)
    with open(IZHOD, "w", encoding="utf-8") as f:
        json.dump(pole, f, ensure_ascii=False, indent=1)
    print(f"{len(pole)} pol, {sum(len(p['naloge']) for p in pole)} nalog → {os.path.relpath(IZHOD, KOREN)}")
