# python3 tools/matura/uradne/kemija/gradi.py
# Prave pole RIC iz kemije (splošna matura) z rešitvami in razlagami → api/data/uradne/kemija.json
#
# Vsak rok je v svoji datoteki r<leto>_<rok>[_2].py z LETO, ROK, [IZVEDBA], DATUM, RIC (povezave na PDF),
# POLA1 (35 nalog izbirnega tipa) in POLA2 (15 strukturiranih nalog po 3 točke).
# Gradniki so isti kot pri vadbenih polah (tools/matura/kemija/gradi.py), le odgovori se ne premešajo:
#   M(poglavje, vprasanje, [A, B, C, D], "C", razlaga, slika)   izbire = tab_izbire(glava, vrstice), če so v preglednici
#   S([poglavja], uvod, [P(...), ...], slika)                    P(tocke, besedilo, rezultat, razlaga, slika)
#   opis("...")                                                  opis slike iz uradne pole (slik tujih avtorjev ne objavljamo)
# Kemijske formule pišemo med $ … $ ($H2SO4$, $SO4^2-$). Razlaga je niz ali seznam korakov (rokopis, komentar).
# Besedila nalog so prepisana z uradnih pol, rešitve po navodilih za ocenjevanje RIC, razlage so naše.
import glob
import importlib.util
import json
import os
import runpy

TU = os.path.dirname(os.path.abspath(__file__))
MATURA = os.path.join(TU, "..", "..")
KOREN = os.path.join(MATURA, "..", "..")
IZHOD = os.path.join(KOREN, "api", "data", "uradne", "kemija.json")
ROK_RED = {"predmaturitetni": -1, "spomladanski": 0, "jesenski": 1}


def _nalozi(ime, pot):
    spec = importlib.util.spec_from_file_location(ime, pot)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


kem = _nalozi("kemija_gradi", os.path.join(MATURA, "kemija", "gradi.py"))
g = kem.g  # fizikalni gradniki s kemijskim oblikovanjem formul
slike = _nalozi("biologija_slike", os.path.join(MATURA, "biologija", "slike.py"))

POGLAVJA = {
    "varno_eksperimentalno_delo", "delci_snovi", "periodni_sistem_elementov", "kemijske_vezi", "mnozina_snovi",
    "raztopine", "kemijska_reakcija", "hitrost_reakcij", "kemijsko_ravnotezje", "ravnotezja_v_vodnih_raztopinah",
    "oksidacija_redukcija", "alkalijske_kovine_halogeni", "elementi_spojine_tehnologije", "organske_spojine_zgradba",
    "ogljikovodiki", "halogenirani_ogljikovodiki", "kisikove_spojine", "dusikove_spojine", "organske_reakcije", "polimeri",
}

VIR = ("Prava pola splošne mature ({opis}). Avtor nalog je Državni izpitni center (RIC), ki ima nanje vse avtorske "
       "pravice; objavljeno z dovoljenjem RIC. Slike tujih avtorjev iz uradne pole so nadomeščene z našimi risbami ali "
       "opisi. Rešitve in razlage so delo Učilnica.com.")
PRIPOMOCKI = "Dovoljena sta računalo in priloga s periodnim sistemom."


def _koraki(k):
    if k is None or k == "":
        return []
    if isinstance(k, str):
        return [(None, k)]
    return [(a, b if b is not None else "") if isinstance(a, (str, type(None))) and a != "@slika" else (a, b) for a, b in k]


def M(poglavje, vprasanje, izbire, pravilna, razlaga, slika=None):
    assert poglavje in POGLAVJA, poglavje
    return g.M(poglavje, vprasanje, izbire, pravilna, _koraki(razlaga), slika)


def P(tocke_, besedilo, rezultat=None, razlaga=None, slika=None):
    if tocke_ is None:
        return g.P(None, besedilo, slika=slika)
    koraki = [("!" + rezultat, razlaga if isinstance(razlaga, str) else "")]
    if isinstance(razlaga, list):
        koraki = _koraki(razlaga) + [("!" + rezultat, "")]
    return g.P(tocke_, besedilo, rezultat, koraki, slika)


def S(poglavja, uvod, deli, slika=None):
    for p in poglavja:
        assert p in POGLAVJA, p
    return g.S("", poglavja, uvod, deli, slika)


def tab_izbire(glava, vrstice):
    """Izbire, ki so v uradni poli v preglednici: vsaka izbira je vrstica, stolpci so poimenovani z glavo."""
    return ["; ".join(f"<em>{h}</em>: {v}" for h, v in zip(glava, vr)) for vr in vrstice]


def opis(besedilo):
    return f'<p class="mn-opis-slike"><em>Slika v uradni poli:</em> {g.oblikuj(besedilo)}</p>'


def tabela(glava, vrstice):
    return g.tabela([g.oblikuj(h) for h in glava], [[g.oblikuj(str(c)) for c in v] for v in vrstice])


def zgradi(pot):
    ns = runpy.run_path(pot, init_globals={"M": M, "S": S, "P": P, "tab_izbire": tab_izbire, "opis": opis,
                                           "tabela": tabela, "graf": g.graf,
                                           **{k: v for k, v in vars(slike).items() if not k.startswith("_") and callable(v)}})
    leto, rok, izvedba, datum, ric = ns["LETO"], ns["ROK"], ns.get("IZVEDBA", 1), ns["DATUM"], ns["RIC"]
    pripona = "" if izvedba == 1 else f"-{izvedba}"
    opis_roka = f"{rok} rok {leto}" + (f", {izvedba}. izpitni dan" if izvedba > 1 else "")
    skupno = {"predmet": "kemija", "raven": "enotna", "leto": leto, "rok": rok, "izvedba": izvedba, "datum": datum,
              "ocenjevanje": ric.get("ocenjevanje")}
    pola1, pola2 = ns["POLA1"], ns["POLA2"]
    assert len(pola1) == 35, f"{pot}: pola 1 ima {len(pola1)} nalog"
    assert len(pola2) == 15, f"{pot}: pola 2 ima {len(pola2)} nalog"
    vsota = sum(d["t"] for s in pola2 for d in s["deli"] if d["t"] is not None)
    assert vsota == 45, f"{pot}: pola 2 ima {vsota} točk"
    return [{
        "id": f"ric-kemija-{leto}-{rok}{pripona}-1", **skupno, "stevilka": 1, "pdf": ric.get(1),
        "naslov": f"Kemija, {opis_roka}, izpitna pola 1",
        "navodilo": f"90 minut, 35 nalog izbirnega tipa, vsaka je vredna 1 točko (35 točk). {PRIPOMOCKI}",
        "vir": VIR.format(opis=f"kemija, {opis_roka}, izpitna pola 1"),
        "naloge": [{"id": str(i + 1), **g.izbirna(n)} for i, n in enumerate(pola1)],
    }, {
        "id": f"ric-kemija-{leto}-{rok}{pripona}-2", **skupno, "stevilka": 2, "pdf": ric.get(2),
        "naslov": f"Kemija, {opis_roka}, izpitna pola 2",
        "navodilo": f"90 minut, 15 strukturiranih nalog po 3 točke (45 točk). {PRIPOMOCKI}",
        "vir": VIR.format(opis=f"kemija, {opis_roka}, izpitna pola 2"),
        "naloge": [_strukturirana(i + 1, s) for i, s in enumerate(pola2)],
    }]


def _strukturirana(st, s):
    """Večina nalog pole 2 ima 3 točke, posamezne pa 2 ali 4 (skupaj 45)."""
    g.TOCKE_STRUKTURIRANE = sum(d["t"] for d in s["deli"] if d["t"] is not None)
    return {"id": str(st), **g.strukturirana(st, s)}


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
