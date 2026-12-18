# python3 tools/matura/uradne/geografija/gradi.py [r2026_spomladanski.py ...]
# Prave pole RIC iz geografije (splošna matura) z rešitvami in razlagami → api/data/uradne/geografija.json
#
# Zgradba izpita: izpitna pola 1 (90 minut, obča geografija ter regionalna geografija sveta in Evrope) in
# izpitna pola 2 (90 minut, obča geografija in geografija Slovenije), vsaka po 50 točk. Naloge so kratke
# (večinoma po 2 točki) in razdeljene na razdelke (Obča, Svet 1, Evropa 1, Slovenija – pokrajine 1 …).
#
# Vsak rok je v svoji datoteki r<leto>_<rok>.py z LETO, ROK, DATUM, RIC = {"pola1", "pola2", "ocenjevanje"},
# POLA1 in POLA2 = [R("Obča", [Q(...), ...]), R("Svet 1", [...]), ...] ter razlagami RAZ1 in RAZ2 = {1: "...", ...}.
#   Q(poglavje, tocke, besedilo, kljuc, dodatno="", slika="", izbire=None, po="")
#     poglavje  kratica poglavja (OBCA, SVET, EVR, SLO, POK) ali seznam kratic
#     besedilo  besedilo naloge; prazna vrstica začne nov odstavek, vrstice z »|« so preglednica
#     kljuc     vrstice iz navodil za ocenjevanje; »(n) …« da n točk, »• …« je ena od možnih rešitev
#     dodatno   dodatna navodila RIC za točkovanje (npr. »Za popolno pojasnitev 2 točki, za samo opis 1 točka.«)
#     slika     opis slike iz uradne pole (slik tujih avtorjev ne objavljamo, zato jih opišemo)
#     izbire    možnosti A, B, C … (pri obkroževanju)
# Besedila nalog so prepisana z uradnih pol, rešitve po navodilih za ocenjevanje RIC, razlage so naše.
import glob
import html
import importlib.util
import json
import os
import re
import runpy
import sys

TU = os.path.dirname(os.path.abspath(__file__))
MATURA = os.path.join(TU, "..", "..")
KOREN = os.path.join(MATURA, "..", "..")
IZHOD = os.path.join(KOREN, "api", "data", "uradne", "geografija.json")
ROK_RED = {"predmaturitetni": -1, "spomladanski": 0, "jesenski": 1}

_spec = importlib.util.spec_from_file_location("fizika_gradi_geo", os.path.join(MATURA, "fizika", "gradi.py"))
g = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(g)
g.PRAVILA = {}

VIR = ("Prava pola splošne mature ({opis}). Avtor nalog je Državni izpitni center (RIC), ki ima nanje vse avtorske "
       "pravice; objavljeno z dovoljenjem RIC. Slike, zemljevidi in grafi iz uradne pole so nadomeščeni z opisi. "
       "Rešitve so povzete po navodilih za ocenjevanje RIC, razlage so delo Učilnica.com.")

KRATICE = {"OBCA": "obca_geografija", "SVET": "regionalna_geografija_sveta", "EVR": "regionalna_geografija_evrope",
           "SLO": "geografija_slovenije", "POK": "slovenske_pokrajine"}

NASLOVI = {1: "Obča geografija – Regionalna geografija sveta in Evrope", 2: "Obča geografija – Geografija Slovenije"}
NASLOVI_STARI = {1: "Obča geografija – Izbrane regije", 2: "Geografija Slovenije"}
NAVODILO = ("{cas} minut, {n} nalog, skupaj {v} točk. Kandidat prinese nalivno pero ali kemični svinčnik, izpitni poli je "
            "priložena barvna priloga. Rešitve so povzete po navodilih za ocenjevanje RIC; kjer je "
            "naštetih več možnosti (»ena od«, »dve od«), je dovolj toliko pravilnih, kot jih zahteva naloga, in "
            "pravilen je tudi vsak drug smiseln odgovor, ki ustreza merilom.")
SPLOSNO = ("Slovenska imena morajo biti zapisana popolnoma pravilno, pri tujih imenih se dopušča zamenjava ali "
           "izpustitev ene črke. Pri vprašanjih višje ravni (pojasnite, analizirajte, ovrednotite) zadošča en "
           "element rešitve v smiselni besedni zvezi.")


def _t(s):
    return g.oblikuj(html.escape(s, quote=False))


def Q(poglavje, tocke_, besedilo, kljuc, dodatno="", slika="", izbire=None, po=""):
    return {"pog": poglavje if isinstance(poglavje, list) else [poglavje], "t": tocke_, "b": besedilo,
            "kljuc": kljuc, "dodatno": dodatno, "slika": slika, "izbire": izbire, "po": po}


def R(naslov, naloge):
    return {"naslov": naslov, "naloge": naloge}


def _odstavki(besedilo):
    out = []
    for odst in re.split(r"\n\s*\n", besedilo.strip()):
        vrstice = [v.strip() for v in odst.split("\n") if v.strip()]
        if vrstice and all("|" in v for v in vrstice):
            celice = [[c.strip() for c in v.split("|")] for v in vrstice]
            out.append(g.tabela(celice[0], celice[1:]))
        else:
            out.append("<p>" + "<br>".join(_t(v) for v in vrstice) + "</p>")
    return "".join(out)


def _kljuc(kljuc):
    vrstice = []
    for k in kljuc:
        m = re.match(r"^\((\d+)\)\s*(.*)$", k)
        vrstice.append(f"<em>{g.tocke(int(m[1]))}:</em> {_t(m[2])}" if m else _t(k))
    return "<br>".join(vrstice)


def _tocke_kljuca(kljuc):
    return sum(int(m[1]) for k in kljuc if (m := re.match(r"^\((\d+)\)", k)))


def naloga(st, razdelek, n, raz, ime):
    tk = _tocke_kljuca(n["kljuc"])
    assert tk == n["t"], f"{ime}: naloga {st} ima {n['t']} točk, ključ {tk}"
    r = raz.get(st)
    assert r, f"{ime}: naloga {st} nima razlage"
    prvi, _, ostalo = n["b"].strip().partition("\n\n")
    besedilo = [f'<p class="pola-naslov-naloge"><strong>{_t(razdelek)}</strong></p>']
    if n["slika"]:
        besedilo.append(f'<p class="mn-opis-slike"><em>Slika v uradni poli:</em> {_t(n["slika"])}</p>')
    besedilo.append(f'<p class="pola-vprasanje">{_odstavki(prvi)[3:-4]}</p>' + (_odstavki(ostalo) if ostalo else ""))
    if n["izbire"]:
        li = "".join(f'<li><span class="izbira-crka">{c}</span><span>{_t(t)}</span></li>'
                     for c, t in zip("ABCDEFGH", n["izbire"]))
        besedilo.append(f'<ol class="pola-izbire">{li}</ol>')
        if n["po"]:
            besedilo.append(_odstavki(n["po"]))
    kljuc = _kljuc(n["kljuc"])
    koraki = [f'<div class="rk-korak"><div class="rk-v"><span class="rk-odg">{kljuc}</span></div>'
              f'<div class="rk-kom">{_t(r)}</div></div>']
    if n["dodatno"]:
        koraki.append(f'<div class="rk-kom rk-sam">Navodila RIC: {_t(n["dodatno"])}</div>')
    return {"id": str(st), "oznaka": f"Naloga {st}", "poglavje": [KRATICE[p] for p in n["pog"]], "tocke": n["t"],
            "besedilo": "".join(besedilo), "rezultat": kljuc,
            "razlaga": '<div class="rokopis">' + "".join(koraki) + "</div>"}


def zgradi(pot, poglavja):
    ns = runpy.run_path(pot, init_globals={"Q": Q, "R": R, **{k: k for k in KRATICE}})
    leto, rok, datum, ric = ns["LETO"], ns["ROK"], ns["DATUM"], ns["RIC"]
    izvedba = ns.get("IZVEDBA", 1)  # jeseni sta pogosto dva izpitna dneva (r<leto>_jesenski_2.py ima IZVEDBA = 2)
    pripona = "" if izvedba == 1 else f"-{izvedba}"
    ime = os.path.basename(pot)
    opis_roka = f"{rok} rok {leto}" + (f", {izvedba}. izpitni dan" if izvedba > 1 else "")
    pole = []
    for st in (1, 2):
        naloge, i = [], 0
        for razdelek in ns[f"POLA{st}"]:
            for n in razdelek["naloge"]:
                i += 1
                for p in n["pog"]:
                    assert KRATICE[p] in poglavja, f"{ime}: neznano poglavje {p}"
                naloge.append(naloga(i, razdelek["naslov"], n, ns[f"RAZ{st}"], f"{ime} pola {st}"))
        vsota = sum(n["tocke"] for n in naloge)
        assert vsota == 50 or leto < 2012, f"{ime}: pola {st} ima {vsota} točk"
        assert set(ns[f"RAZ{st}"]) == set(range(1, i + 1)), f"{ime}: razlage pole {st} se ne ujemajo z nalogami"
        pole.append({
            "id": f"ric-geografija-{leto}-{rok}{pripona}-{st}", "predmet": "geografija", "raven": "enotna",
            "leto": leto, "rok": rok, "izvedba": izvedba, "stevilka": st, "datum": datum, "pdf": ric[f"pola{st}"],
            "ocenjevanje": ric["ocenjevanje"],
            "naslov": f"Geografija, {opis_roka}, izpitna pola {st}",
            "navodilo": f"{(NASLOVI if leto >= 2012 else NASLOVI_STARI)[st]}. " + NAVODILO.format(n=i, v=vsota, cas=90 if leto >= 2012 else (100 if st == 1 else 80)) + " " + SPLOSNO,
            "vir": VIR.format(opis=f"geografija, {opis_roka}, izpitna pola {st}"),
            "naloge": naloge,
        })
    return pole


if __name__ == "__main__":
    with open(os.path.join(KOREN, "api", "data", "snovi.json"), encoding="utf-8") as f:
        poglavja = {s["slug"] for s in json.load(f) if s["predmet"] == "geografija"}
    if sys.argv[1:]:  # samo preveri izbrane roke, npr. gradi.py r2026_spomladanski.py
        for ime in sys.argv[1:]:
            print(ime, sum(len(p["naloge"]) for p in zgradi(os.path.join(TU, ime), poglavja)), "nalog")
        sys.exit()
    pole = []
    for pot in sorted(glob.glob(os.path.join(TU, "r*.py"))):
        pole += zgradi(pot, poglavja)
    pole.sort(key=lambda p: (-p["leto"], ROK_RED[p["rok"]], p["izvedba"], p["stevilka"]))
    assert len({p["id"] for p in pole}) == len(pole)
    with open(IZHOD, "w", encoding="utf-8") as f:
        json.dump(pole, f, ensure_ascii=False, indent=1)
    print(f"{len(pole)} pol, {sum(len(p['naloge']) for p in pole)} nalog → {os.path.relpath(IZHOD, KOREN)}")
