# Skupni gradnik pravih pol RIC za drugi (strokovni) predmet poklicne mature: farmacija, zdravstvena nega,
# vzgoja predšolskega otroka. Vsak predmet ima mapo tools/matura/uradne/poklicna_<predmet>/ z gradi.py, ki pokliče
# main(predmet, ime), in z datotekami r<leto>_<rok>.py (rok: spomladanski, jesenski, zimski).
#
# Datoteka roka ima LETO, ROK, DATUM, MINUT, RIC ({"pola": url, "ocenjevanje": url} ali {"pola1", "pola2", "ocenjevanje"})
# in naloge v eni od oblik:
#   DEL1 + DEL2        ena izpitna pola z dvema deloma (zdravstvena nega in vzgoja predšolskega otroka od 2020)
#   NALOGE             ena izpitna pola brez delov (farmacija: računske naloge)
#   POLA1 + POLA2      dve izpitni poli (do leta 2019)
# in TOCKE: skupno število točk vsakega dela ali pole (npr. (35, 35)), ki ga gradnik preveri.
#
# Gradniki (kot pri biologiji):
#   M(poglavje, vprasanje, [A, B, C, D], "B", razlaga, slika)       naloga izbirnega tipa s štirimi izbirami (1 točka)
#   K(poglavje, tocke, vprasanje, rezultat, razlaga, slika)          kratka naloga (1. del): ena naloga z enim odgovorom
#   S(naslov, [poglavja], uvod, [P(tocke, besedilo, rezultat, razlaga), ...], slika)   strukturirana naloga
#   P(None, besedilo)                                                besedilo ali preglednica med vprašanji
#   tabela(glava, vrstice), opis("...") za opis slike iz uradne pole, tab_izbire(glava, vrstice)
# Besedila nalog so prepisana z uradnih pol, rešitve po navodilih za ocenjevanje RIC, razlage so naše.
import glob
import importlib.util
import json
import os
import runpy

MATURA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
KOREN = os.path.join(MATURA, "..", "..")
ROK_RED = {"spomladanski": 0, "jesenski": 1, "zimski": 2}


def _nalozi(ime, pot):
    spec = importlib.util.spec_from_file_location(ime, pot)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


g = _nalozi("fizika_gradi_pm", os.path.join(MATURA, "fizika", "gradi.py"))
slike = _nalozi("biologija_slike_pm", os.path.join(MATURA, "biologija", "slike.py"))
g.PRAVILA = {}

VIR = ("Prava pola poklicne mature ({opis}). Avtor nalog je Državni izpitni center (RIC), ki ima nanje vse avtorske "
       "pravice; objavljeno z dovoljenjem RIC. Slike tujih avtorjev iz uradne pole so nadomeščene z opisi. "
       "Rešitve in razlage so delo Učilnica.com.")


def _koraki(k):
    if k is None or k == "":
        return []
    return [(None, k)] if isinstance(k, str) else list(k)


def M(poglavje, vprasanje, izbire, pravilna, razlaga="", slika=None):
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


def K(poglavje, tocke_, vprasanje, rezultat, razlaga="", slika=None):
    """Kratka naloga 1. dela (dopolnjevanje, povezovanje, kratek odgovor): eno vprašanje z enim odgovorom."""
    return g.S("", [poglavje], "", [P(tocke_, vprasanje, rezultat, razlaga, slika)])


def tab_izbire(glava, vrstice):
    return ["; ".join(f"<em>{h}</em>: {v}" for h, v in zip(glava, vr)) for vr in vrstice]


def opis(besedilo):
    return f'<p class="mn-opis-slike"><em>Slika v uradni poli:</em> {besedilo}</p>'


def _naloga(n, oznaka, poglavja):
    if "_M" in n:
        out = g.izbirna(n)
    else:
        g.TOCKE_STRUKTURIRANE = sum(d["t"] for d in n["deli"] if d["t"] is not None)
        out = g.strukturirana(int(oznaka.lstrip("AB")), n)
    pogl = out["poglavje"] if isinstance(out["poglavje"], list) else [out["poglavje"]]
    for p in pogl:
        assert p in poglavja, f"naloga {oznaka}: neznano poglavje {p}"
    return {"id": oznaka, **out}


def zgradi(pot, predmet, ime, poglavja):
    ns = runpy.run_path(pot, init_globals={"M": M, "S": S, "P": P, "K": K, "tabela": g.tabela, "graf": g.graf, "opis": opis,
                                           "tab_izbire": tab_izbire,
                                           **{k: v for k, v in vars(slike).items() if not k.startswith("_") and callable(v)}})
    leto, rok, datum, ric, tocke = ns["LETO"], ns["ROK"], ns["DATUM"], ns["RIC"], ns["TOCKE"]
    opis_roka = f"{rok} rok {leto}"
    skupno = {"predmet": predmet, "raven": "enotna", "leto": leto, "rok": rok, "izvedba": 1, "datum": datum,
              "ocenjevanje": ric.get("ocenjevanje")}
    vir = VIR.format(opis=f"{ime.lower()}, {opis_roka}")
    if "DEL1" in ns:
        d1 = [_naloga(n, f"A{i + 1}", poglavja) for i, n in enumerate(ns["DEL1"])]
        d2 = [_naloga(n, f"B{i + 1}", poglavja) for i, n in enumerate(ns["DEL2"])]
        t1, t2 = sum(n["tocke"] for n in d1), sum(n["tocke"] for n in d2)
        assert (t1, t2) == tuple(tocke), f"{pot}: točke {t1} + {t2}, pričakovano {tocke}"
        return [{
            "id": f"ric-{predmet}-{leto}-{rok}", **skupno, "stevilka": None, "pdf": ric.get("pola"),
            "naslov": f"{ime}, poklicna matura, {opis_roka}",
            "navodilo": f"{ns['MINUT']} minut, {t1 + t2} točk. 1. del: {len(d1)} nalog ({t1} točk). 2. del: {len(d2)} strukturiranih nalog ({t2} točk).",
            "vir": vir,
            "deli": {"A": f"1. DEL ({len(d1)} nalog, {t1} točk)", "B": f"2. DEL ({len(d2)} strukturiranih nalog, {t2} točk)"},
            "naloge": d1 + d2,
        }]
    if "NALOGE" in ns:
        naloge = [_naloga(n, str(i + 1), poglavja) for i, n in enumerate(ns["NALOGE"])]
        t = sum(n["tocke"] for n in naloge)
        assert t == tocke[0], f"{pot}: {t} točk, pričakovano {tocke[0]}"
        return [{
            "id": f"ric-{predmet}-{leto}-{rok}", **skupno, "stevilka": None, "pdf": ric.get("pola"),
            "naslov": f"{ime}, poklicna matura, {opis_roka}",
            "navodilo": f"{ns['MINUT']} minut, {len(naloge)} nalog, {t} točk. {ns.get('PRIPOMOCKI', '')}".strip(),
            "vir": vir, "naloge": naloge,
        }]
    pole = []
    for st, kljuc in ((1, "POLA1"), (2, "POLA2")):
        naloge = [_naloga(n, str(i + 1), poglavja) for i, n in enumerate(ns[kljuc])]
        t = sum(n["tocke"] for n in naloge)
        assert t == tocke[st - 1], f"{pot}: pola {st} ima {t} točk, pričakovano {tocke[st - 1]}"
        pole.append({
            "id": f"ric-{predmet}-{leto}-{rok}-{st}", **skupno, "stevilka": st, "pdf": ric.get(f"pola{st}"),
            "naslov": f"{ime}, poklicna matura, {opis_roka}, izpitna pola {st}",
            "navodilo": f"{ns['MINUT'][st - 1]} minut, {len(naloge)} nalog, {t} točk.",
            "vir": VIR.format(opis=f"{ime.lower()}, {opis_roka}, izpitna pola {st}"), "naloge": naloge,
        })
    return pole


def main(predmet, ime, mapa):
    import sys
    sys.path.insert(0, os.path.join(KOREN, "tools", "poklicna"))
    from snovi import SNOVI
    poglavja = {slug for _, slug, _, _ in SNOVI[predmet]}
    izhod = os.path.join(KOREN, "api", "data", "uradne", f"{predmet}.json")
    pole = []
    for pot in sorted(glob.glob(os.path.join(mapa, "r*.py"))):
        pole += zgradi(pot, predmet, ime, poglavja)
    pole.sort(key=lambda p: (-p["leto"], ROK_RED[p["rok"]], p["stevilka"] or 0))
    assert len({p["id"] for p in pole}) == len(pole)
    with open(izhod, "w", encoding="utf-8") as f:
        json.dump(pole, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(f"{len(pole)} pol, {sum(len(p['naloge']) for p in pole)} nalog → {os.path.relpath(izhod, KOREN)}")
