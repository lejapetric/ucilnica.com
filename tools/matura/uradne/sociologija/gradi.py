# python3 tools/matura/uradne/sociologija/gradi.py [r2025_spomladanski.py ...]
# Prave pole RIC iz sociologije (splošna matura, šifra 521) z rešitvami in razlagami → api/data/uradne/sociologija.json
#
# Do leta 2011 (STARA = True v datoteki roka) je bila pola 1 esejska (5 vprašanj, 120 minut), pola 2 pa 4 tematski sklopi
# po 17,5 točke (TOCKE_NALOGE). Drugi izpitni dan jesenskega roka je v r<leto>_jesenski_2.py (IZVEDBA = 2).
# Zgradba izpita (od 2012 enaka): izpitna pola 1 (90 minut) ima 4 strukturirane naloge po 20 točk, kandidat izbere 2
# (40 točk); izpitna pola 2 (120 minut) ima 5 esejskih nalog po 20 točk, kandidat izbere 2 (40 točk, 300 do 500 besed).
#
# Vsak rok je v svoji datoteki r<leto>_<rok>.py z LETO, ROK, DATUM, RIC = {"pola1", "pola2", "ocenjevanje"} ter
#   POLA1 = [N([poglavja], "naslov", [V(...), Q(...), T(...), ...]), ...]   4 strukturirane naloge
#   V(st, besedilo, izvor="", opis="")   vir (izhodiščno besedilo); prazna vrstica loči odstavke, "|" loči stolpce
#                                         preglednice; opis je opis grafa ali slike iz uradne pole
#   T(besedilo)                           besedilo med vprašanji
#   Q(tocke, besedilo, kljuc, dodatno="", izbire=None)
#                                         vprašanje; kljuc je seznam vrstic iz navodil za ocenjevanje (»(1) …« pomeni
#                                         točke, »• …« alinejo), dodatno so dodatna navodila RIC; izbire so A, B, C, D;
#                                         po je besedilo za izbirami (npr. »Utemeljite.«)
#   ESEJI = [E([poglavja], besedilo, kljuc), ...]                            5 esejskih nalog
#   RAZ1 = {"1.1": "...", ...}, RAZE = {1: "...", ...}                       naše razlage
#   PG, IK, DN, OS, IZ, RA, ZD, DR, SO, RE, OD, MK, ZE, DP                    kratice poglavij (glej KRATICE)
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
IZHOD = os.path.join(KOREN, "api", "data", "uradne", "sociologija.json")
ROK_RED = {"predmaturitetni": -1, "spomladanski": 0, "jesenski": 1}

_spec = importlib.util.spec_from_file_location("fizika_gradi_soc", os.path.join(MATURA, "fizika", "gradi.py"))
g = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(g)
g.PRAVILA = {}

VIR = ("Prava pola splošne mature ({opis}). Avtor nalog je Državni izpitni center (RIC), ki ima nanje vse avtorske "
       "pravice; objavljeno z dovoljenjem RIC. Viri so navedeni pri vsakem izhodiščnem besedilu, grafi iz uradne pole so "
       "opisani. Rešitve so povzete po navodilih za ocenjevanje RIC, razlage so delo Učilnica.com.")

KRATICE = {"PG": "posameznik_druzba", "IK": "identiteta_kultura", "DN": "druzbene_neenakosti",
           "OS": "odlocanje_v_skupnosti", "IZ": "izzivi_sodobnega_sveta", "RA": "raziskovanje", "ZD": "zdravje_telo",
           "DR": "druzina", "SO": "solanje", "RE": "religija", "OD": "odklonskost", "MK": "mediji_komunikacije",
           "ZE": "znanost_ekologija", "DP": "delo_prosti_cas"}

NAVODILO1 = ("90 minut, 4 strukturirane naloge po 20 točk. Izberi in reši 2 (40 točk). Rešitve so povzete po navodilih "
             "za ocenjevanje RIC; kjer piše »npr.« ali »…«, je pravilen tudi vsak drug ustrezen odgovor.")
NAVODILO2 = ("120 minut, 5 esejskih nalog po 20 točk. Izberi 2 in napiši vsak esej v obsegu od 300 do 500 besed "
             "(40 točk). Pri rešitvi so vsebinska navodila za ocenjevanje RIC in naš načrt eseja.")
SHEMA = [
    ("0–5", "ni sociološkega uvida ali odgovor ne ustreza nalogi; le nekaj splošnih, zdravorazumskih ugotovitev, brez sociološke terminologije"),
    ("6–9", "problem je delno opredeljen, nekatera dejstva so ustrezna, več trditev je napačnih ali neargumentiranih, zaključki so le delni"),
    ("10–13", "problem je opredeljen, dejstva so delno ustrezna in sociološko relevantna, zaključki so delno argumentirani"),
    ("14–17", "problem je jasno opredeljen, ugotovitve so ustrezne, zaključki so argumentirani, uporabljeni so sociološki pojmi in (če naloga zahteva) teorije"),
    ("18–20", "vse našteto, podatki so med seboj povezani in celovito argumentirani, problem je umeščen v širši družbeni okvir"),
]


def _t(s):
    return g.oblikuj(html.escape(s.replace("\uf0bf", "•"), quote=False))


def V(st, besedilo, izvor="", opis=""):
    return {"tip": "vir", "st": st, "b": besedilo, "izvor": izvor, "opis": opis}


def T(besedilo):
    return {"tip": "txt", "b": besedilo}


def Q(tocke_, besedilo, kljuc, dodatno="", izbire=None, po=""):
    return {"tip": "q", "t": tocke_, "b": besedilo, "kljuc": kljuc, "dodatno": dodatno, "izbire": izbire, "po": po}


def N(poglavja, naslov, bloki):
    return {"poglavja": poglavja, "naslov": naslov, "bloki": bloki}


def E(poglavja, besedilo, kljuc):
    return {"poglavja": poglavja, "b": besedilo, "kljuc": kljuc}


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


def _vir(b):
    deli = [f"<p><strong>Vir {b['st']}</strong></p>"] if b["st"] else []
    if b["opis"]:
        deli.append(f'<p class="mn-opis-slike"><em>Graf ali slika v uradni poli:</em> {_t(b["opis"])}</p>')
    if b["b"]:
        deli.append(_odstavki(b["b"]))
    if b["izvor"]:
        deli.append(f'<p class="so-vir-izvor">({_t(b["izvor"].strip("()"))})</p>')
    return '<blockquote class="so-vir">' + "".join(deli) + "</blockquote>"


def tocke(t):
    if isinstance(t, float) and not t.is_integer():
        return f"{t:g}".replace(".", ",") + " točke"
    return g.tocke(int(t))


def _kljuc(kljuc):
    vrstice = []
    for k in kljuc:
        m = re.match(r"^\((\d+)\)\s*(.*)$", k)
        if m:
            vrstice.append(f"<em>{tocke(int(m[1]))}:</em> {_t(m[2])}")
        else:
            vrstice.append(_t(k))
    return "<br>".join(vrstice)


def _tocke_kljuca(kljuc):
    return sum(int(m[1]) for k in kljuc if (m := re.match(r"^\((\d+)\)", k)))


def strukturirana(st, n, poglavja, raz, ime, vsota=20):
    besedilo = [f'<p class="pola-naslov-naloge"><strong>{_t(n["naslov"])}</strong></p>']
    rezultati, koraki, skupaj, k = [], [], 0, 0
    for b in n["bloki"]:
        if b["tip"] == "vir":
            besedilo.append(_vir(b))
            continue
        if b["tip"] == "txt":
            besedilo.append(_odstavki(b["b"]))
            continue
        k += 1
        oznaka = f"{st}.{k}."
        kljuc = f"{st}.{k}"
        tk = _tocke_kljuca(b["kljuc"])
        assert tk in (0, b["t"]), f"{ime}: {oznaka} ima {b['t']} točk, ključ {tk}"
        skupaj += b["t"]
        prvi, _, ostalo = b["b"].strip().partition("\n\n")
        besedilo.append(f'<p class="pola-vprasanje"><strong>{oznaka}</strong> {_odstavki(prvi)[3:-4]} '
                        f'<em>({tocke(b["t"])})</em></p>' + (_odstavki(ostalo) if ostalo else ""))
        if b["izbire"]:
            li = "".join(f'<li><span class="izbira-crka">{c}</span><span>{_t(t)}</span></li>'
                         for c, t in zip("ABCDEF", b["izbire"]))
            besedilo.append(f'<ol class="pola-izbire">{li}</ol>')
            if b["po"]:
                besedilo.append(f'<p class="pola-vprasanje">{_odstavki(b["po"])[3:-4]}</p>')
        if b["izbire"] and len(b["kljuc"]) == 1 and re.fullmatch(r"[A-F](, [A-F])*", b["kljuc"][0]):
            crke = re.findall(r"[A-F]", b["kljuc"][0])
            rez = b["kljuc"][0]
            opis_izb = "; ".join(f"{c} ({_t(b['izbire']['ABCDEF'.index(c)].rstrip('.'))})" for c in crke)
            rezultati.append(f"<strong>{oznaka}</strong> {rez}")
            prikaz = opis_izb
        else:
            rezultati.append(f"<strong>{oznaka}</strong> {_kljuc(b['kljuc'])}")
            prikaz = _kljuc(b["kljuc"])
        r = raz.get(kljuc)
        assert r, f"{ime}: {oznaka} nima razlage"
        koraki.append(f'<div class="rk-korak rk-naslov"><div class="rk-v">{oznaka}</div></div>')
        koraki.append(f'<div class="rk-korak"><div class="rk-v"><span class="rk-odg">{prikaz}</span></div>'
                      f'<div class="rk-kom">{_t(r)}</div></div>')
        if b["dodatno"]:
            koraki.append(f'<div class="rk-kom rk-sam">Navodila RIC: {_t(b["dodatno"])}</div>')
    assert abs(skupaj - vsota) < 1e-9, f"{ime}: naloga {st} ima {skupaj} točk"
    return {"id": str(st), "oznaka": f"Naloga {st}", "poglavje": n["poglavja"], "tocke": skupaj,
            "besedilo": "".join(besedilo), "rezultat": "<br>".join(rezultati),
            "razlaga": '<div class="rokopis">' + "".join(koraki) + "</div>"}


def esej(st, n, raz, ime):
    r = raz.get(st)
    assert r, f"{ime}: esej {st} nima razlage"
    kljuc = _kljuc(n["kljuc"])
    koraki = ['<div class="rk-korak rk-naslov"><div class="rk-v">Kaj mora vsebovati esej (navodila RIC)</div></div>',
              f'<div class="rk-korak"><div class="rk-v"><span class="rk-odg">{kljuc}</span></div><div class="rk-kom"></div></div>',
              '<div class="rk-korak rk-naslov"><div class="rk-v">Načrt eseja</div></div>']
    koraki += [f'<div class="rk-kom rk-sam">{_t(x)}</div>' for x in (r if isinstance(r, list) else [r])]
    koraki.append('<div class="rk-korak rk-naslov"><div class="rk-v">Točkovanje (splošna shema RIC)</div></div>')
    koraki.append('<div class="rk-kom rk-sam">' + "<br>".join(f"{t} točk: {o}" for t, o in SHEMA) +
                  ". Za neustrezen jezik in zgradbo lahko ocenjevalec odšteje največ 5 točk.</div>")
    return {"id": str(st), "oznaka": f"Esej {st}", "tip": "esej", "poglavje": n["poglavja"], "tocke": 20,
            "besedilo": _odstavki(n["b"]), "rezultat": kljuc,
            "razlaga": '<div class="rokopis">' + "".join(koraki) + "</div>"}


def _preveri_poglavja(p, poglavja, kje):
    assert p, f"{kje}: brez poglavja"
    for x in p:
        assert x in poglavja, f"{kje}: neznano poglavje {x}"
    return p


def zgradi(pot, poglavja):
    ns = runpy.run_path(pot, init_globals={"N": N, "V": V, "T": T, "Q": Q, "E": E, **KRATICE})
    leto, rok, datum, ric = ns["LETO"], ns["ROK"], ns["DATUM"], ns["RIC"]
    ime = os.path.basename(pot)
    assert len(ns["POLA1"]) == 4 and len(ns["ESEJI"]) == 5, ime
    izvedba = ns.get("IZVEDBA", 1)  # jeseni sta pogosto dva izpitna dneva (r<leto>_jesenski_2.py ima IZVEDBA = 2)
    pripona = "" if izvedba == 1 else f"-{izvedba}"
    opis_roka = f"{rok} rok {leto}" + (f", {izvedba}. izpitni dan" if izvedba > 1 else "")
    stara = ns.get("STARA", False)  # do 2011: pola 1 so eseji (120 minut), pola 2 strukturirane naloge (90 minut)
    naloge1 = []
    for i, n in enumerate(ns["POLA1"], 1):
        _preveri_poglavja(n["poglavja"], poglavja, f"{ime} naloga {i}")
        naloge1.append(strukturirana(i, n, poglavja, ns["RAZ1"], ime, ns.get("TOCKE_NALOGE", 20)))
    naloge2 = []
    for i, n in enumerate(ns["ESEJI"], 1):
        _preveri_poglavja(n["poglavja"], poglavja, f"{ime} esej {i}")
        naloge2.append(esej(i, n, ns["RAZE"], ime))
    pole = []
    if stara:
        tn = ns.get("TOCKE_NALOGE", 20)
        nav1 = (f"90 minut, 4 tematski sklopi (strukturirana vprašanja) po {tocke(tn)}. Izberi in reši 2. Rešitve so "
                "povzete po navodilih za ocenjevanje RIC; kjer piše »npr.« ali »itd.«, je pravilen tudi vsak drug ustrezen odgovor.")
        nav2 = ("120 minut, 5 esejskih vprašanj po 20 točk. Izberi 2 in napiši vsak esej v obsegu od 300 do 350 besed "
                "(40 točk). Pri rešitvi so vsebinska navodila za ocenjevanje RIC in naš načrt eseja.")
        zaporedje = ((1, naloge2, nav2), (2, naloge1, nav1))
    else:
        zaporedje = ((1, naloge1, NAVODILO1), (2, naloge2, NAVODILO2))
    for st, naloge, navodilo in zaporedje:
        pole.append({
            "id": f"ric-sociologija-{leto}-{rok}{pripona}-{st}", "predmet": "sociologija", "raven": "enotna", "leto": leto,
            "rok": rok, "izvedba": izvedba, "stevilka": st, "datum": datum, "pdf": ric[f"pola{st}"],
            "ocenjevanje": ric["ocenjevanje"], "naslov": f"Sociologija, {opis_roka}, izpitna pola {st}",
            "navodilo": navodilo, "vir": VIR.format(opis=f"sociologija, {opis_roka}, izpitna pola {st}"),
            "naloge": naloge,
        })
    return pole


if __name__ == "__main__":
    with open(os.path.join(KOREN, "api", "data", "snovi.json"), encoding="utf-8") as f:
        poglavja = {s["slug"] for s in json.load(f) if s["predmet"] == "sociologija"}
    if sys.argv[1:]:  # samo preveri izbrane roke, npr. gradi.py r2025_spomladanski.py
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
