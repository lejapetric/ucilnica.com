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
# do leta 2020: ena pola za obe ravni (12 kratkih nalog, 80 točk), na višji ravni še pola 2 (4 naloge, 3. ali 4. izbirna)
NAVODILO_DO_2020 = {
    ("osnovna", 1): "120 minut, 12 kratkih nalog, 80 točk. Računalo je dovoljeno.",
    ("visja", 1): "90 minut, 12 kratkih nalog, 80 točk. Računalo je dovoljeno.",
    ("visja", 2): "90 minut, 4 strukturirane naloge, 40 točk. Prvi dve nalogi sta obvezni, med 3. in 4. izberete eno. Računalo je dovoljeno.",
}


def tocke_pole(leto, raven, st, naloge):
    t = [n["tocke"] for n in naloge]
    if leto <= 2020 and st == 2:
        assert len(t) in (3, 4), (leto, raven, st, len(t))
        if len(t) == 3:  # starejši roki: tri obvezne strukturirane naloge
            return sum(t)
        return t[0] + t[1] + max(t[2], t[3])
    return sum(t)


def main():
    vadbene = {p["id"]: p for p in json.load(open(VADBENE, encoding="utf-8"))}
    pole = []
    for pot in sorted(glob.glob(os.path.join(TU, "r*.py"))):
        spec = importlib.util.spec_from_file_location(os.path.basename(pot)[:-3], pot)
        r = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(r)
        for raven, st, naloge in r.POLE:
            tocke = tocke_pole(r.LETO, raven, st, naloge)
            pricakovano = getattr(r, "TOCKE", {}).get((raven, st), 60 if r.LETO > 2020 else (80 if st == 1 else 40))
            assert tocke == pricakovano, (r.LETO, r.ROK, raven, st, tocke)
            vzor = vadbene.get(f"matematika-{raven}-{r.LETO}-{r.ROK}-{st}", {})  # povezave na PDF RIC
            ime = "osnovna" if raven == "osnovna" else "višja"
            pole.append({
                "id": f"ric-matematika-{raven}-{r.LETO}-{r.ROK}-{st}",
                "predmet": "matematika", "raven": raven, "leto": r.LETO, "rok": r.ROK, "stevilka": st,
                "naslov": f"Matematika, {ime} raven, {r.ROK} rok {r.LETO}, izpitna pola {st}",
                "navodilo": getattr(r, "NAVODILO", {}).get((raven, st)) or (NAVODILO if r.LETO > 2020 else NAVODILO_DO_2020)[(raven, st)],
                # povezave iz vadbene pole istega roka, sicer iz slovarja RIC v datoteki roka
                "pdf": vzor.get("pdf") or getattr(r, "RIC", {}).get(f"{raven}{st}"),
                # RIC lahko za posamezno polo navede svoje navodilo (ali None, če ga RIC ni objavil)
                "ocenjevanje": (getattr(r, "RIC", {})[f"ocenjevanje_{raven}{st}"] if f"ocenjevanje_{raven}{st}" in getattr(r, "RIC", {})
                                else vzor.get("ocenjevanje") or getattr(r, "RIC", {}).get("ocenjevanje")),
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
