# python3 tools/matura/uradne/informatika/gradi.py
# Prave pole RIC iz informatike (splošna matura) z rešitvami in razlagami → api/data/uradne/informatika.json
#
# Vsak rok je v svoji datoteki r<leto>_<rok>[_2].py z LETO, ROK, [IZVEDBA], DATUM, RIC (povezave na PDF),
# POLA1 (15 nalog, 36 točk) in POLA2 (6 strukturiranih nalog, 44 točk).
# Gradniki so isti kot pri vadbenih polah (tools/matura/informatika/gradi.py):
#   N([teme], uvod, [P(...), ...], slika)       P(tocke, besedilo, rezultat ali [koraki], [koraki], slika)
#   korak: (rokopis, komentar), ("@koda", program, komentar), ("@slika", html), "## podnaslov"; "!" označi odgovor
#   koda, tabela, preglednica, izbire, signal, omrezje, luci, slike_v_vrsti, diagram, entitete, R
#   opis("...")                                  opis slike iz uradne pole (slik tujih avtorjev ne objavljamo)
# Besedila nalog so prepisana z uradnih pol, rešitve po navodilih za ocenjevanje RIC, razlage so naše.
import glob
import importlib.util
import json
import os
import runpy

TU = os.path.dirname(os.path.abspath(__file__))
MATURA = os.path.join(TU, "..", "..")
KOREN = os.path.join(MATURA, "..", "..")
IZHOD = os.path.join(KOREN, "api", "data", "uradne", "informatika.json")
ROK_RED = {"predmaturitetni": -1, "spomladanski": 0, "jesenski": 1}

_spec = importlib.util.spec_from_file_location("informatika_gradi", os.path.join(MATURA, "informatika", "gradi.py"))
g = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(g)

VIR = ("Prava pola splošne mature ({opis}). Avtor nalog je Državni izpitni center (RIC), ki ima nanje vse avtorske "
       "pravice; objavljeno z dovoljenjem RIC. Slike tujih avtorjev iz uradne pole so nadomeščene z našimi risbami ali "
       "opisi. Rešitve in razlage so delo Učilnica.com.")
PRIPOMOCKI = "Dovoljeno je računalo."


def opis(besedilo):
    return f'<p class="mn-opis-slike"><em>Slika v uradni poli:</em> {g.oblikuj(besedilo)}</p>'


def zgradi(pot):
    ns = runpy.run_path(pot, init_globals={**g.GRADNIKI, "opis": opis})
    leto, rok, izvedba, datum, ric = ns["LETO"], ns["ROK"], ns.get("IZVEDBA", 1), ns["DATUM"], ns["RIC"]
    pripona = "" if izvedba == 1 else f"-{izvedba}"
    opis_roka = f"{rok} rok {leto}" + (f", {izvedba}. izpitni dan" if izvedba > 1 else "")
    skupno = {"predmet": "informatika", "raven": "enotna", "leto": leto, "rok": rok, "izvedba": izvedba, "datum": datum,
              "ocenjevanje": ric.get("ocenjevanje")}
    pole = []
    for st, naloge, n_nalog, tock, opis_pole in ((1, ns["POLA1"], 15, 36, "15 nalog"), (2, ns["POLA2"], 6, 44, "6 strukturiranih nalog")):
        assert len(naloge) == n_nalog, f"{pot}: pola {st} ima {len(naloge)} nalog"
        izdelane = [{"id": str(i + 1), **g.naloga(i + 1, n)} for i, n in enumerate(naloge)]
        vsota = sum(n["tocke"] for n in izdelane)
        assert vsota == tock, f"{pot}: pola {st} ima {vsota} točk namesto {tock} ({[n['tocke'] for n in izdelane]})"
        pole.append({
            "id": f"ric-informatika-{leto}-{rok}{pripona}-{st}", **skupno, "stevilka": st, "pdf": ric.get(st),
            "naslov": f"Informatika, {opis_roka}, izpitna pola {st}",
            "navodilo": f"90 minut, {opis_pole}, {tock} točk. {PRIPOMOCKI}",
            "vir": VIR.format(opis=f"informatika, {opis_roka}, izpitna pola {st}"),
            "naloge": izdelane,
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
