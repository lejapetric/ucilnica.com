# python3 tools/matura/uradne/matematika/gradi.py && node tools/matura/dodaj-pravila.mjs api/data/uradne/matematika.json
# Prave pole RIC iz matematike (splošna matura) z rešitvami in postopki → api/data/uradne/matematika.json
#
# Vsak rok je v svoji datoteki r<leto>_<rok>.py s seznamom POLE: (raven, številka pole, naloge).
# Besedila nalog so prepisana z uradnih pol, rešitve preverjene z navodili za ocenjevanje RIC, postopki in razlage so naši.
# Na strani so pod Maturitetne pole in Maturitetne naloge po snovi; vadbene pole (matura.json) so pod Vaja za maturo.
import glob
import importlib.util
import json
import os
import sys

TU = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, TU)
sys.path.insert(0, os.path.join(TU, "..", "..", "matematika-arhiv"))
KOREN = os.path.join(TU, "..", "..", "..", "..")
IZHOD = os.path.join(KOREN, "api", "data", "uradne", "matematika.json")
VADBENE = os.path.join(KOREN, "api", "data", "matura.json")
ROK_RED = {"predmaturitetni": -1, "spomladanski": 0, "jesenski": 1}
VIR = ("Prava pola splošne mature ({rok} rok {leto}, {raven} raven, izpitna pola {st}). Avtor nalog je Državni izpitni "
       "center (RIC), ki ima nanje vse avtorske pravice; objavljeno z dovoljenjem RIC. Rešitve, postopki in razlage so delo Učilnica.com.")
NAVODILO = {
    ("osnovna", 1): "90 minut (del A 30 minut, del B 60 minut), 60 točk. Računalo ni dovoljeno.",
    ("osnovna", 2): "90 minut (del A 30 minut, del B 60 minut), 60 točk. Računalo je dovoljeno.",
    ("visja", 1): "90 minut (del B 45 minut, del C 45 minut), 60 točk. Računalo ni dovoljeno.",
    ("visja", 2): "90 minut (del B 45 minut, del C 45 minut), 60 točk. Računalo je dovoljeno.",
}


def main():
    vadbene = {p["id"]: p for p in json.load(open(VADBENE, encoding="utf-8"))}
    pole = []
    for pot in sorted(glob.glob(os.path.join(TU, "r*.py"))):
        spec = importlib.util.spec_from_file_location(os.path.basename(pot)[:-3], pot)
        r = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(r)
        for raven, st, naloge in r.POLE:
            tocke = sum(n["tocke"] for n in naloge)
            assert tocke == 60, (r.LETO, r.ROK, raven, st, tocke)
            vzor = vadbene.get(f"matematika-{raven}-{r.LETO}-{r.ROK}-{st}", {})  # povezave na PDF RIC
            ime = "osnovna" if raven == "osnovna" else "višja"
            pole.append({
                "id": f"ric-matematika-{raven}-{r.LETO}-{r.ROK}-{st}",
                "predmet": "matematika", "raven": raven, "leto": r.LETO, "rok": r.ROK, "stevilka": st,
                "naslov": f"Matematika, {ime} raven, {r.ROK} rok {r.LETO}, izpitna pola {st}",
                "navodilo": NAVODILO[(raven, st)],
                # povezave iz vadbene pole istega roka, sicer iz slovarja RIC v datoteki roka
                "pdf": vzor.get("pdf") or getattr(r, "RIC", {}).get(f"{raven}{st}"),
                "ocenjevanje": vzor.get("ocenjevanje") or getattr(r, "RIC", {}).get("ocenjevanje"),
                "vir": VIR.format(rok=r.ROK, leto=r.LETO, raven=ime, st=st),
                "naloge": json.loads(json.dumps(naloge)),
            })
    pole.sort(key=lambda p: (-p["leto"], ROK_RED[p["rok"]], p["raven"], p["stevilka"]))
    os.makedirs(os.path.dirname(IZHOD), exist_ok=True)
    with open(IZHOD, "w", encoding="utf-8") as f:
        json.dump(pole, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"{len(pole)} pol → {os.path.relpath(IZHOD, KOREN)}")


if __name__ == "__main__":
    main()
