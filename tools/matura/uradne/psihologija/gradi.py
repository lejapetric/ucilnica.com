# python3 tools/matura/uradne/psihologija/gradi.py
# Prave pole RIC iz psihologije (splošna matura) z rešitvami in razlagami → api/data/uradne/psihologija.json
#
# Zgradba izpita (od 2012 enaka): izpitna pola 1 (90 minut) ima 4 strukturirane naloge po 12 točk, kandidat izbere 3
# (36 točk); izpitna pola 2 (120 minut) ima del A s 14 nalogami izbirnega tipa (14 točk) in del B s 4 strukturiranimi
# eseji po 15 točk, kandidat izbere 2 (30 točk).
#
# Vsak rok je v svoji datoteki r<leto>_<rok>.py z LETO, ROK, DATUM, RIC = {"pola1", "pola2", "ocenjevanje"} ter
#   POLA1 = [N(uvod, [P(...), P(...), P(...)]), ...]          strukturirane naloge
#   P(tocke, besedilo, kljuc, tockovnik)                       vprašanje; kljuc je seznam odstavkov iz navodil za
#                                                              ocenjevanje, tockovnik seznam (opis, točke)
#   IZBIRNE = [I(besedilo, [A, B, C, D], "C"), ...]           del A pole 2
#   ESEJI = [E(besedilo, [(sestavina, kljuc, tockovnik), ...]), ...]   del B pole 2
#   POG1 = {1: [CUS], ...}, POGA = {1: [MET], ...}, POGB = {1: [PR], ...}   poglavja nalog (kratice v KRATICE)
#   RAZ1 = {"1.1": "...", ...}, RAZA = {1: "...", ...}, RAZB = {1: "...", ...}   naše razlage
# Besedila nalog so prepisana z uradnih pol, rešitve po navodilih za ocenjevanje RIC, razlage so naše.
import glob
import html
import importlib.util
import json
import os
import re
import runpy

TU = os.path.dirname(os.path.abspath(__file__))
MATURA = os.path.join(TU, "..", "..")
KOREN = os.path.join(MATURA, "..", "..")
IZHOD = os.path.join(KOREN, "api", "data", "uradne", "psihologija.json")
ROK_RED = {"predmaturitetni": -1, "spomladanski": 0, "jesenski": 1}

_spec = importlib.util.spec_from_file_location("fizika_gradi_psi", os.path.join(MATURA, "fizika", "gradi.py"))
g = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(g)
g.PRAVILA = {}

VIR = ("Prava pola splošne mature ({opis}). Avtor nalog je Državni izpitni center (RIC), ki ima nanje vse avtorske "
       "pravice; objavljeno z dovoljenjem RIC. Rešitve so povzete po navodilih za ocenjevanje RIC, razlage so delo "
       "Učilnica.com.")

KRATICE = {"PR": "predmet_razvoj", "MET": "metode", "RT": "raziskovalne_tehnike", "OP": "obdelava_podatkov",
           "CUS": "custva", "MOT": "motivacija", "ZAZ": "zaznavanje", "UC": "ucenje", "MIS": "misljenje",
           "SO": "struktura_osebnosti", "INT": "inteligentnost", "RO": "razvoj_osebnosti", "TO": "teorije_osebnosti",
           "SOC": "socializacija_skupine", "MO": "medosebni_odnosi", "SV": "stalisca_vrednote"}

DELI = {"A": "A) Naloge izbirnega tipa", "B": "B) Strukturirani eseji"}
NAVODILO1 = ("90 minut, 4 strukturirane naloge po 12 točk. Izberi in reši 3 (36 točk). Pri vsakem vprašanju je "
             "rešitev povzeta po navodilih za ocenjevanje; vsak drug smiseln odgovor, ki ustreza merilom, je tudi pravilen.")
NAVODILO2 = ("120 minut (priporočeno 20 minut za del A in 100 minut za del B). Del A: 14 nalog izbirnega tipa, vsaka "
             "1 točka. Del B: 4 strukturirani eseji po 15 točk, izberi in napiši 2 (30 točk). Skupaj 44 točk.")


def _t(s):
    return g.oblikuj(html.escape(s, quote=False))


def P(tocke_, besedilo, kljuc, tockovnik):
    return {"t": tocke_, "b": besedilo, "kljuc": kljuc, "tockovnik": tockovnik}


def N(uvod, deli):
    return {"uvod": uvod, "deli": deli}


def I(besedilo, izbire, pravilna):
    return {"b": besedilo, "izbire": izbire, "pravilna": pravilna}


def E(besedilo, sestavine):
    return {"b": besedilo, "sestavine": sestavine}


def _kljuc_html(kljuc):
    return "<br>".join(_t(k) for k in kljuc)


def _tockovnik(tockovnik):
    return "Točkovanje po navodilih RIC: " + "; ".join(f"{t} t. – {_t(o)}" for o, t in tockovnik) + "."


def _koraki(razlaga):
    if not razlaga:
        return []
    if isinstance(razlaga, str):
        return [f'<div class="rk-kom rk-sam">{_t(razlaga)}</div>']
    return [f'<div class="rk-kom rk-sam">{_t(r)}</div>' for r in razlaga]


def _korak_odg(vsebina, kom=""):
    return (f'<div class="rk-korak"><div class="rk-v"><span class="rk-odg">{vsebina}</span></div>'
            f'<div class="rk-kom">{_t(kom)}</div></div>')


def _naslov(besedilo):
    return f'<div class="rk-korak rk-naslov"><div class="rk-v">{_t(besedilo)}</div></div>'


def _max(tockovnik):
    return max(int(re.split(r"[–-]", t)[-1]) for _, t in tockovnik)


def strukturirana(st, n, poglavja, raz):
    besedilo = [f"<p>{_t(n['uvod'])}</p>"] if n["uvod"] else []
    rezultati, koraki, skupaj = [], [], 0
    for k, d in enumerate(n["deli"], 1):
        oznaka = f"{st}.{k}."
        assert d["t"] == _max(d["tockovnik"]), f"naloga {oznaka}: {d['t']} točk, točkovnik do {_max(d['tockovnik'])}"
        skupaj += d["t"]
        besedilo.append(f'<p class="pola-vprasanje"><strong>{oznaka}</strong> {_t(d["b"])} <em>({g.tocke(d["t"])})</em></p>')
        rezultati.append(f"<strong>{oznaka}</strong> {_kljuc_html(d['kljuc'])}")
        tip = raz.get(f"{st}.{k}")
        assert tip, f"naloga {oznaka} nima razlage"
        koraki.append(_naslov(oznaka))
        koraki.append(_korak_odg(_kljuc_html(d["kljuc"]), tip))
        koraki.append(f'<div class="rk-kom rk-sam">{_tockovnik(d["tockovnik"])}</div>')
    return {"id": str(st), "poglavje": poglavja, "tocke": skupaj, "besedilo": "".join(besedilo),
            "rezultat": "<br>".join(rezultati), "razlaga": '<div class="rokopis">' + "".join(koraki) + "</div>"}


def izbirna(st, n, poglavja, raz):
    assert len(n["izbire"]) == 4 and n["pravilna"] in "ABCD", f"naloga A{st}"
    i = "ABCD".index(n["pravilna"])
    li = "".join(f'<li><span class="izbira-crka">{c}</span><span>{_t(t)}</span></li>' for c, t in zip("ABCD", n["izbire"]))
    pravilna = n["izbire"][i].rstrip(".")
    assert raz, f"naloga A{st} nima razlage"
    koraki = [_korak_odg(f"{n['pravilna']} ({_t(pravilna)})", raz if isinstance(raz, str) else "")]
    if isinstance(raz, list):
        koraki[0] = _korak_odg(f"{n['pravilna']} ({_t(pravilna)})", raz[0])
        koraki += _koraki(raz[1:])
    return {"id": f"A{st}", "oznaka": f"Naloga {st}", "tip": "izbirna", "poglavje": poglavja, "tocke": 1,
            "besedilo": f"<p>{_t(n['b'])}</p>" + f'<ol class="pola-izbire">{li}</ol>',
            "rezultat": f"<strong>{n['pravilna']}</strong> ({_t(pravilna)})",
            "razlaga": '<div class="rokopis">' + "".join(koraki) + "</div>"}


SESTAVINE = {"ZNANJE": "Znanje", "RAZUMEVANJE IN UPORABA": "Razumevanje in uporaba",
             "SINTEZA IN VREDNOTENJE": "Sinteza in vrednotenje"}


def esej(st, n, poglavja, raz):
    assert raz, f"esej {st} nima razlage"
    rezultati, koraki, skupaj = [], _koraki(raz), 0
    for ime, kljuc, tockovnik in n["sestavine"]:
        t = _max(tockovnik)
        skupaj += t
        ime = SESTAVINE.get(ime, ime)
        rezultati.append(f"<strong>{ime} ({g.tocke(t)}):</strong> {_kljuc_html(kljuc)}")
        koraki.append(_naslov(f"{ime} ({g.tocke(t)})"))
        koraki.append(_korak_odg(_kljuc_html(kljuc)))
        koraki.append(f'<div class="rk-kom rk-sam">{_tockovnik(tockovnik)}</div>')
    assert skupaj == 14, f"esej {st}: sestavine imajo {skupaj} točk"
    koraki.append(_naslov("Zgradba in jezik (1 točka)"))
    koraki.append('<div class="rk-kom rk-sam">Dodatno točko dobiš za celoten esej, če je zgradba jasna (uvod, jedro, '
                  'zaključek), misli so povezane v celoto in jezik je pravilen, po merilih iz predmetnega izpitnega '
                  'kataloga.</div>')
    rezultati.append("<strong>Zgradba in jezik (1 točka):</strong> povezano, smiselno zgrajeno besedilo v pravilnem jeziku.")
    return {"id": f"B{st}", "oznaka": f"Esej {st}", "tip": "esej", "poglavje": poglavja, "tocke": skupaj + 1,
            "besedilo": f"<p>{_t(n['b'])}</p>", "rezultat": "<br>".join(rezultati),
            "razlaga": '<div class="rokopis">' + "".join(koraki) + "</div>"}


def _poglavja(pog, kljuc, poglavja, kje):
    p = pog.get(kljuc)
    assert p, f"{kje}: naloga {kljuc} nima poglavja"
    for x in p:
        assert x in poglavja, f"{kje}: neznano poglavje {x}"
    return p


def zgradi(pot, poglavja):
    ns = runpy.run_path(pot, init_globals={"N": N, "P": P, "I": I, "E": E, **KRATICE})
    leto, rok, datum, ric = ns["LETO"], ns["ROK"], ns["DATUM"], ns["RIC"]
    ime = os.path.basename(pot)
    assert len(ns["POLA1"]) == 4 and len(ns["IZBIRNE"]) == 14 and len(ns["ESEJI"]) == 4, ime
    opis_roka = f"{rok} rok {leto}"
    naloge1 = [strukturirana(i, n, _poglavja(ns["POG1"], i, poglavja, ime), ns["RAZ1"]) for i, n in enumerate(ns["POLA1"], 1)]
    assert all(n["tocke"] == 12 for n in naloge1), f"{ime}: strukturirane naloge niso po 12 točk"
    naloge2 = [izbirna(i, n, _poglavja(ns["POGA"], i, poglavja, ime), ns["RAZA"].get(i)) for i, n in enumerate(ns["IZBIRNE"], 1)]
    naloge2 += [esej(i, n, _poglavja(ns["POGB"], i, poglavja, ime), ns["RAZB"].get(i)) for i, n in enumerate(ns["ESEJI"], 1)]
    pole = []
    for st, naloge, navodilo in ((1, naloge1, NAVODILO1), (2, naloge2, NAVODILO2)):
        pola = {
            "id": f"ric-psihologija-{leto}-{rok}-{st}", "predmet": "psihologija", "raven": "enotna", "leto": leto,
            "rok": rok, "izvedba": 1, "stevilka": st, "datum": datum, "pdf": ric[f"pola{st}"],
            "ocenjevanje": ric["ocenjevanje"], "naslov": f"Psihologija, {opis_roka}, izpitna pola {st}",
            "navodilo": navodilo, "vir": VIR.format(opis=f"psihologija, {opis_roka}, izpitna pola {st}"),
            "naloge": naloge,
        }
        if st == 2:
            pola["deli"] = DELI
        pole.append(pola)
    return pole


if __name__ == "__main__":
    import sys
    with open(os.path.join(KOREN, "api", "data", "snovi.json"), encoding="utf-8") as f:
        poglavja = {s["slug"] for s in json.load(f) if s["predmet"] == "psihologija"}
    pole = []
    if sys.argv[1:]:  # samo preveri izbrane roke, npr. gradi.py r2025_spomladanski.py
        for ime in sys.argv[1:]:
            print(ime, sum(len(p["naloge"]) for p in zgradi(os.path.join(TU, ime), poglavja)), "nalog")
        sys.exit()
    for pot in sorted(glob.glob(os.path.join(TU, "r*.py"))):
        pole += zgradi(pot, poglavja)
    pole.sort(key=lambda p: (-p["leto"], ROK_RED[p["rok"]], p["stevilka"]))
    assert len({p["id"] for p in pole}) == len(pole)
    with open(IZHOD, "w", encoding="utf-8") as f:
        json.dump(pole, f, ensure_ascii=False, indent=1)
    print(f"{len(pole)} pol, {sum(len(p['naloge']) for p in pole)} nalog → {os.path.relpath(IZHOD, KOREN)}")
