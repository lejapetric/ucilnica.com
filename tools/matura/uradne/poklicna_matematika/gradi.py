# python3 tools/matura/uradne/poklicna_matematika/gradi.py
# Prave pole RIC iz matematike (poklicna matura) z rešitvami in postopki → api/data/uradne/poklicna_matematika.json
#
# Vsak rok je v svoji datoteki r<leto>_<rok>.py: LETO, ROK, DATUM, RIC {"pola", "ocenjevanje"} in NALOGE
# (1. del: A1 … A11, skupaj 50 točk; 2. del: B1 … B3 po 10 točk, kandidat izbere dve).
# Besedila nalog so prepisana z uradnih pol, rešitve preverjene z navodili za ocenjevanje RIC, postopki in razlage so naši.
import glob
import importlib.util
import json
import os
import sys

TU = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(TU, "..", "..", "matematika-arhiv"))
sys.path.insert(0, os.path.join(TU, "..", "matematika"))
KOREN = os.path.join(TU, "..", "..", "..", "..")
IZHOD = os.path.join(KOREN, "api", "data", "uradne", "poklicna_matematika.json")
ROK_RED = {"spomladanski": 0, "jesenski": 1, "zimski": 2}
VIR = ("Prava pola poklicne mature ({rok} rok {leto}). Avtor nalog je Državni izpitni center (RIC), ki ima nanje vse "
       "avtorske pravice; objavljeno z dovoljenjem RIC. Rešitve, postopki in razlage so delo Učilnica.com.")
NAVODILO = ("120 minut, 70 točk. 1. del: 11 nalog (50 točk). 2. del: izberi in reši 2 od 3 nalog (20 točk). "
            "Dovoljeni so računalo, geometrijsko orodje in priložene formule.")


def main():
    pole = []
    for pot in sorted(glob.glob(os.path.join(TU, "r*.py"))):
        spec = importlib.util.spec_from_file_location(os.path.basename(pot)[:-3], pot)
        r = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(r)
        a = [n for n in r.NALOGE if n["id"].startswith("A")]
        b = [n for n in r.NALOGE if n["id"].startswith("B")]
        assert len(a) == 11 and sum(n["tocke"] for n in a) == 50, (r.LETO, r.ROK, len(a), sum(n["tocke"] for n in a))
        assert len(b) == 3 and all(n["tocke"] == 10 for n in b), (r.LETO, r.ROK, [n["tocke"] for n in b])
        pole.append({
            "id": f"ric-poklicna_matematika-{r.LETO}-{r.ROK}",
            "predmet": "poklicna_matematika", "raven": "enotna", "leto": r.LETO, "rok": r.ROK, "stevilka": 1,
            "datum": r.DATUM,
            "naslov": f"Matematika, poklicna matura, {r.ROK} rok {r.LETO}",
            "navodilo": getattr(r, "NAVODILO", NAVODILO),
            "pdf": r.RIC["pola"], "ocenjevanje": r.RIC["ocenjevanje"],
            "vir": VIR.format(rok=r.ROK, leto=r.LETO),
            "deli": {"A": "1. DEL (11 nalog, 50 točk)", "B": "2. DEL (izberi in reši 2 od 3 nalog, 20 točk)"},
            "naloge": json.loads(json.dumps(r.NALOGE)),
        })
    pole.sort(key=lambda p: (-p["leto"], ROK_RED[p["rok"]]))
    assert len({p["id"] for p in pole}) == len(pole)
    with open(IZHOD, "w", encoding="utf-8") as f:
        json.dump(pole, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"{len(pole)} pol, {sum(len(p['naloge']) for p in pole)} nalog → {os.path.relpath(IZHOD, KOREN)}")


if __name__ == "__main__":
    main()
