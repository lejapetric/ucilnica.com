# python3 tools/matura/uradne/fizika/gradi.py
# Prave pole RIC iz fizike (splošna matura) z rešitvami in razlagami → api/data/uradne/fizika.json
#
# Vsak rok je v svoji datoteki r<leto>_<rok>[_2].py z LETO, ROK, [IZVEDBA], DATUM, RIC (povezave na PDF),
# POLA1 (35 nalog izbirnega tipa) in POLA2 (6 strukturiranih nalog po 15 točk, kandidat izbere 3).
# Starejši roki imajo drugačno zgradbo (zgradba() spodaj): 2004–2011 pola 1 s 40 nalogami, pola 2 s 5 nalogami,
# kandidat jih izbere 4 (105 minut). Rok jo lahko nastavi tudi sam z N1, N2, TOCKE2, IZBERI, CAS2.
# Gradniki so isti kot pri vadbenih polah (tools/matura/fizika/gradi.py), le odgovori se ne premešajo:
#   M(poglavje, vprasanje, [A, B, C, D], "C", razlaga, slika)
#   S(naslov, [poglavja], uvod, [P(...), ...], slika)            P(tocke, besedilo, rezultat, razlaga, slika)
#   opis("...")                                                  opis slike iz uradne pole (slik tujih avtorjev ne objavljamo)
# Razlaga je niz ali seznam korakov (rokopis, komentar[, pravilo]); ("@slika", svg) vstavi sliko med korake.
# Besedila nalog so prepisana z uradnih pol, rešitve po navodilih za ocenjevanje RIC, razlage so naše.
import glob
import importlib.util
import json
import os
import runpy

TU = os.path.dirname(os.path.abspath(__file__))
MATURA = os.path.join(TU, "..", "..")
KOREN = os.path.join(MATURA, "..", "..")
IZHOD = os.path.join(KOREN, "api", "data", "uradne", "fizika.json")
ROK_RED = {"predmaturitetni": -1, "spomladanski": 0, "jesenski": 1}


def _nalozi(ime, pot):
    spec = importlib.util.spec_from_file_location(ime, pot)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


g = _nalozi("fizika_gradi", os.path.join(MATURA, "fizika", "gradi.py"))
slike = _nalozi("biologija_slike", os.path.join(MATURA, "biologija", "slike.py"))

POGLAVJA = {
    "fizikalne_kolicine_enote", "premo_krivo_gibanje", "sila_navor", "newtonovi_zakoni_gravitacija", "gibalna_kolicina",
    "delo_energija", "tekocine", "temperatura", "notranja_energija_toplota", "elektricni_naboj_polje", "elektricni_tok",
    "magnetno_polje", "indukcija", "nihanje", "valovanje", "svetloba_optika", "atom", "atomsko_jedro", "astronomija",
}

VIR = ("Prava pola splošne mature ({opis}). Avtor nalog je Državni izpitni center (RIC), ki ima nanje vse avtorske "
       "pravice; objavljeno z dovoljenjem RIC. Slike tujih avtorjev iz uradne pole so nadomeščene z našimi risbami ali "
       "opisi. Rešitve in razlage so delo Učilnica.com.")
PRIPOMOCKI = "Dovoljena sta računalo in priloga s konstantami in enačbami."


def _koraki(k):
    if k is None or k == "":
        return []
    if isinstance(k, str):
        return [(None, k)]
    out = []
    for t in k:
        if t[0] == "@slika":
            out.append(t)
        else:
            out.append((t[0], t[1] if t[1] is not None else "", *t[2:]))
    return out


def M(poglavje, vprasanje, izbire, pravilna, razlaga, slika=None):
    assert poglavje in POGLAVJA, poglavje
    return g.M(poglavje, vprasanje, izbire, pravilna, _koraki(razlaga), slika)


def P(tocke_, besedilo, rezultat=None, razlaga=None, slika=None):
    if tocke_ is None:
        return g.P(None, besedilo, slika=slika)
    koraki = _koraki(razlaga) + [("!" + rezultat, "")]
    return g.P(tocke_, besedilo, rezultat, koraki, slika)


def S(naslov, poglavja, uvod, deli, slika=None):
    for p in poglavja:
        assert p in POGLAVJA, p
    return g.S(naslov, poglavja, uvod, deli, slika)


def tab_izbire(glava, vrstice):
    """Izbire, ki so v uradni poli v preglednici: vsaka izbira je vrstica, stolpci so poimenovani z glavo."""
    return ["; ".join(f"<em>{h}</em>: {v}" for h, v in zip(glava, vr)) for vr in vrstice]


def opis(besedilo):
    return f'<p class="mn-opis-slike"><em>Slika v uradni poli:</em> {g.oblikuj(besedilo)}</p>'


def zgradba(leto):
    """Zgradba izpita po letih: do 2011 pola 1 s 40 nalogami in 5 strukturiranih nalog (izberi 4, 105 minut)."""
    if leto <= 2011:
        return {"N1": 40, "N2": 5, "TOCKE2": 10, "IZBERI": 4, "CAS2": 105}
    return {"N1": 35, "N2": 6, "TOCKE2": 15, "IZBERI": 3, "CAS2": 90}


def zgradi(pot):
    ns = runpy.run_path(pot, init_globals={"M": M, "S": S, "P": P, "tab_izbire": tab_izbire, "opis": opis,
                                           "tabela": g.tabela, "graf": g.graf,
                                           **{k: v for k, v in vars(slike).items() if not k.startswith("_") and callable(v)}})
    leto, rok, izvedba, datum, ric = ns["LETO"], ns["ROK"], ns.get("IZVEDBA", 1), ns["DATUM"], ns["RIC"]
    pripona = "" if izvedba == 1 else f"-{izvedba}"
    opis_roka = f"{rok} rok {leto}" + (f", {izvedba}. izpitni dan" if izvedba > 1 else "")
    skupno = {"predmet": "fizika", "raven": "enotna", "leto": leto, "rok": rok, "izvedba": izvedba, "datum": datum,
              "ocenjevanje": ric.get("ocenjevanje")}
    pola1, pola2 = ns["POLA1"], ns["POLA2"]
    z = {**zgradba(leto), **{k: ns[k] for k in ("N1", "N2", "TOCKE2", "IZBERI", "CAS2") if k in ns}}
    n1, n2, t2, izberi, cas2 = z["N1"], z["N2"], z["TOCKE2"], z["IZBERI"], z["CAS2"]
    assert len(pola1) == n1, f"{pot}: pola 1 ima {len(pola1)} nalog (pričakovanih {n1})"
    assert len(pola2) == n2, f"{pot}: pola 2 ima {len(pola2)} nalog (pričakovanih {n2})"
    g.TOCKE_STRUKTURIRANE = t2
    return [{
        "id": f"ric-fizika-{leto}-{rok}{pripona}-1", **skupno, "stevilka": 1, "pdf": ric.get(1),
        "naslov": f"Fizika, {opis_roka}, izpitna pola 1",
        "navodilo": f"90 minut, {n1} nalog izbirnega tipa, vsaka je vredna 1 točko ({n1} točk). {PRIPOMOCKI}",
        "vir": VIR.format(opis=f"fizika, {opis_roka}, izpitna pola 1"),
        "naloge": [{"id": str(i + 1), **g.izbirna(n)} for i, n in enumerate(pola1)],
    }, {
        "id": f"ric-fizika-{leto}-{rok}{pripona}-2", **skupno, "stevilka": 2, "pdf": ric.get(2),
        "naslov": f"Fizika, {opis_roka}, izpitna pola 2",
        "navodilo": f"{cas2} minut, {n2} strukturiranih nalog po {t2} točk, izberite in rešite "
                    f"{izberi} ({izberi * t2} točk). {PRIPOMOCKI}",
        "vir": VIR.format(opis=f"fizika, {opis_roka}, izpitna pola 2"),
        "naloge": [{"id": str(i + 1), **g.strukturirana(i + 1, s)} for i, s in enumerate(pola2)],
    }]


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
