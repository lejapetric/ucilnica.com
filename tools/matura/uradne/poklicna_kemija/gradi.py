# python3 tools/matura/uradne/poklicna_kemija/gradi.py
# Prave pole RIC iz kemije (poklicna matura, 2. predmet, kemijski tehnik) z rešitvami in razlagami
# → api/data/uradne/poklicna_kemija.json
#
# Vsak rok je v svoji datoteki r<leto>_<rok>.py z LETO, ROK, DATUM, RIC ({"pola1", "pola2", "ocenjevanje"} ali
# {"pola", "ocenjevanje"}) in nalogami:
#   do leta 2025: POLA1 (10 nalog izbirnega tipa) in POLA2 (15 strukturiranih nalog, 50 točk),
#   od leta 2026: DEL1 (20 nalog izbirnega tipa) in DEL2 (15 strukturiranih nalog, 50 točk) v eni izpitni poli.
# Gradniki so isti kot pri kemiji na splošni maturi (tools/matura/kemija/gradi.py):
#   M(poglavje, vprasanje, [A, B, C, D], "C", [koraki])       formule med $ … $ ($H2SO4$, $SO4^2-$)
#   S("", [poglavja], uvod, [P(tocke, besedilo, rezultat, [koraki]), ...], slika)
# Slike tujih avtorjev iz uradnih pol nadomestimo z našimi risbami (kem_slike.py) ali opisi.
# Besedila nalog so prepisana z uradnih pol, rešitve po navodilih za ocenjevanje RIC, razlage so naše.
import glob
import importlib.util
import json
import os
import runpy
import sys

TU = os.path.dirname(os.path.abspath(__file__))
MATURA = os.path.join(TU, "..", "..")
KOREN = os.path.join(MATURA, "..", "..")
IZHOD = os.path.join(KOREN, "api", "data", "uradne", "poklicna_kemija.json")
ROK_RED = {"predmaturitetni": -1, "spomladanski": 0, "jesenski": 1, "zimski": 2}
sys.path.insert(0, TU)


def _nalozi(ime, pot):
    spec = importlib.util.spec_from_file_location(ime, pot)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


kem = _nalozi("kemija_gradi", os.path.join(MATURA, "kemija", "gradi.py"))
g = kem.g
import kem_slike  # noqa: E402

VIR = ("Prava pola poklicne mature ({opis}). Avtor nalog je Državni izpitni center (RIC), ki ima nanje vse avtorske "
       "pravice; objavljeno z dovoljenjem RIC. Slike tujih avtorjev iz uradne pole so nadomeščene z našimi risbami ali "
       "opisi. Rešitve in razlage so delo Učilnica.com.")
PRIPOMOCKI = "Dovoljeni so žepno računalo (v 2. delu oziroma izpitni poli 2) in priloga s periodnim sistemom."


def opis(besedilo):
    return f'<p class="mn-opis-slike"><em>Slika v uradni poli:</em> {besedilo}</p>'


def _strukturirane(naloge, predpona=""):
    out = []
    for i, s in enumerate(naloge):
        g.TOCKE_STRUKTURIRANE = sum(d["t"] for d in s["deli"] if d["t"] is not None)
        out.append({"id": f"{predpona}{i + 1}", **g.strukturirana(i + 1, s)})
    return out


def zgradi(pot):
    ns = runpy.run_path(pot, init_globals={"M": g.M, "S": g.S, "P": g.P, "tabela": g.tabela, "opis": opis,
                                           **{k: v for k, v in vars(kem_slike).items() if not k.startswith("_") and callable(v)}})
    leto, rok, datum, ric = ns["LETO"], ns["ROK"], ns["DATUM"], ns["RIC"]
    ime_roka = "predmaturitetni preizkus" if rok == "predmaturitetni" else f"{rok} rok"
    opis_roka = f"{ime_roka} {leto}"
    skupno = {"predmet": "poklicna_kemija", "raven": "enotna", "leto": leto, "rok": rok, "izvedba": 1, "datum": datum,
              "ocenjevanje": ric.get("ocenjevanje")}
    if "DEL1" in ns:
        d1, d2 = ns["DEL1"], ns["DEL2"]
        assert len(d1) == 20, f"{pot}: 1. del ima {len(d1)} nalog"
        naloge = [{"id": f"A{i + 1}", **g.izbirna(n)} for i, n in enumerate(d1)] + _strukturirane(d2, "B")
        assert sum(n["tocke"] for n in naloge[20:]) == 50, f"{pot}: 2. del ni 50 točk"
        return [{
            "id": f"ric-poklicna_kemija-{leto}-{rok}", **skupno, "stevilka": None, "pdf": ric.get("pola"),
            "naslov": f"Kemija, poklicna matura, {opis_roka}",
            "navodilo": "120 minut, 70 točk. 1. del: 20 nalog izbirnega tipa (20 točk). 2. del: 15 nalog (50 točk). " + PRIPOMOCKI,
            "vir": VIR.format(opis=f"kemija, {opis_roka}"),
            "deli": {"A": "1. DEL (20 nalog izbirnega tipa, 20 točk)", "B": "2. DEL (15 nalog, 50 točk)"},
            "naloge": naloge,
        }]
    p1, p2 = ns["POLA1"], ns["POLA2"]
    assert len(p1) == 10, f"{pot}: pola 1 ima {len(p1)} nalog"
    assert len(p2) == 15, f"{pot}: pola 2 ima {len(p2)} nalog"
    naloge2 = _strukturirane(p2)
    assert sum(n["tocke"] for n in naloge2) == 50, f"{pot}: pola 2 ima {sum(n['tocke'] for n in naloge2)} točk"
    return [{
        "id": f"ric-poklicna_kemija-{leto}-{rok}-1", **skupno, "stevilka": 1, "pdf": ric.get("pola1"),
        "naslov": f"Kemija, poklicna matura, {opis_roka}, izpitna pola 1",
        "navodilo": "20 minut, 10 nalog izbirnega tipa, vsaka je vredna 1 točko. Dovoljena je priloga s periodnim sistemom.",
        "vir": VIR.format(opis=f"kemija, {opis_roka}, izpitna pola 1"),
        "naloge": [{"id": str(i + 1), **g.izbirna(n)} for i, n in enumerate(p1)],
    }, {
        "id": f"ric-poklicna_kemija-{leto}-{rok}-2", **skupno, "stevilka": 2, "pdf": ric.get("pola2"),
        "naslov": f"Kemija, poklicna matura, {opis_roka}, izpitna pola 2",
        "navodilo": "100 minut, 15 nalog, 50 točk. Dovoljena sta žepno računalo in priloga s periodnim sistemom in konstantami.",
        "vir": VIR.format(opis=f"kemija, {opis_roka}, izpitna pola 2"),
        "naloge": naloge2,
    }]


def main():
    pole = []
    for pot in sorted(glob.glob(os.path.join(TU, "r*.py"))):
        pole += zgradi(pot)
    pole.sort(key=lambda p: (-p["leto"], ROK_RED[p["rok"]], p["stevilka"] or 0))
    assert len({p["id"] for p in pole}) == len(pole)
    with open(IZHOD, "w", encoding="utf-8") as f:
        json.dump(pole, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(f"{len(pole)} pol, {sum(len(p['naloge']) for p in pole)} nalog → {os.path.relpath(IZHOD, KOREN)}")


if __name__ == "__main__":
    main()
