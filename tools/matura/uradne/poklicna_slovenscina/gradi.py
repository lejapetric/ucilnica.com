# python3 tools/matura/uradne/poklicna_slovenscina/gradi.py
# Prave pole RIC iz slovenščine (poklicna matura) z rešitvami in razlagami → api/data/uradne/poklicna_slovenscina.json
#
# Vsak rok je v svoji datoteki r<leto>_<rok>.py. Gradniki naloge izpitne pole 1 (N, P, tabela, izbire, slovar,
# citat) so isti kot pri splošni maturi (tools/matura/slovenscina/gradi.py, tam je opis oznak). Datoteka roka določi:
#   LETO, ROK, DATUM
#   RIC = {1: url, 2: url, "ocenjevanje": url}       uradni PDF-ji (pola 1, pola 2, navodila za ocenjevanje)
#   PRILOGA = (naslov, avtor in datum, vir, opis)     izhodiščno besedilo pole 1 (besedila ne objavljamo)
#   POLA1 = [N(...), ...]                              naloge pole 1 (60 točk), zadnja je tvorba (teme "odprta")
#   PRIMER_TVORBA = """…"""                         zgledno besedilo tvorbe iz navodil za ocenjevanje RIC (neobvezno)
#   POLA2 = [I(...), I(...)]                           vodena in samostojna interpretacija (izbere se ena)
#
#   I(vrsta, delo, opis, vir, navodila, koraki, rezultat, poglavje)
#       vrsta "vodena" ali "samostojna"; delo "Avtor: NASLOV (odlomek)"; opis = kratek povzetek odlomka (odlomka ne
#       objavljamo); navodila = seznam alinej (vodena) ali besedilo (samostojna), prepisano z uradne pole;
#       koraki = načrt (kot pri esejih); rezultat = povzetek meril RIC; poglavje = snov književnosti.
#
# Izhodiščna besedila imajo svoje avtorje, zato jih ne objavljamo, ampak kažemo na uradno polo RIC. Kratki navedki
# v nalogah so del nalog RIC.
import glob
import importlib.util
import json
import os
import re
import runpy
import sys

TU = os.path.dirname(os.path.abspath(__file__))
KOREN = os.path.join(TU, "..", "..", "..", "..")
IZHOD = os.path.join(KOREN, "api", "data", "uradne", "poklicna_slovenscina.json")
_spec = importlib.util.spec_from_file_location("slovenscina_vadba", os.path.join(TU, "..", "..", "slovenscina", "gradi.py"))
sg = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sg)

SLUG = "poklicna_slovenscina"
sys.path.insert(0, os.path.join(KOREN, "tools", "poklicna"))
from snovi import SNOVI  # noqa: E402

NASLOVI = {slug: naslov for _, slug, naslov, _ in SNOVI[SLUG]}
ROK_RED = {"spomladanski": 0, "jesenski": 1, "zimski": 2}
VIR = ("Prava pola poklicne mature (slovenščina, {rok} rok {leto}, izpitna pola {st}). Avtor nalog je Državni izpitni center "
       "(RIC), ki ima nanje vse avtorske pravice; objavljeno z dovoljenjem RIC. Rešitve so po uradnih navodilih za ocenjevanje, "
       "razlage in načrti so delo Učilnica.com.")
MERILA2 = {
    "vodena": ("Točkovanje RIC (30 točk): opredelitev zvrsti 2, povzetek odlomka 4, razlaga problema po vprašanjih iz navodil "
               "(3 × 2), utemeljitev s citatom 2, povzetek ugotovitev 2, mnenje o problemu v odlomku 2, presoja problema na splošno 2, "
               "primer iz življenja 2, logična členitev 2, slovnična in pravopisna pravilnost ter slogovna ustreznost 3 × 2. "
               "Pod 400 besed je za zgradbo največ 1 točka."),
    "samostojna": ("Točkovanje RIC (30 točk): opredelitev zvrsti 2, povzetek odlomka 4, izbira problema ali prvine 3 (vse točke "
                   "le za osrednji problem odlomka), razlaga 3, utemeljitev s citatom ali primerom iz odlomka 2, povzetek ugotovitev 2, "
                   "mnenje o problemu v odlomku 2, presoja na splošno 2, primer iz življenja ali drugega dela 2, logična členitev 2, "
                   "slovnična in pravopisna pravilnost ter slogovna ustreznost 3 × 2. Pod 400 besed je za zgradbo največ 1 točka."),
}


def I(vrsta, delo, opis, vir, navodila, koraki, rezultat, poglavje):
    assert vrsta in ("vodena", "samostojna"), vrsta
    return {"vrsta": vrsta, "delo": delo, "opis": opis, "vir": vir, "navodila": navodila, "koraki": koraki,
            "rezultat": rezultat, "poglavje": poglavje}


GRADNIKI = {**sg.GRADNIKI, "I": I}


def pm_poglavja(teme):
    """Teme splošne mature → snovi poklicne mature."""
    if "odprta" in teme:
        return ["tvorba_besedila"]
    t = set(teme)
    out = []
    for tema in teme:
        p = sg.TEME[tema][0]
        if p == "besedilo":
            q = "uradna_javna_besedila" if "uradna" in t else "publicisticna_strokovna" if t & {"publicisticna", "strokovna"} else "razclemba_besedila"
        elif p == "jezik_sporazumevanje":
            q = "razclemba_besedila"
        elif p == "besedje":
            q = "besedje_pm"
        elif p in ("skladnja", "oblikoslovje"):
            q = "skladnja_pm"
        elif p in ("pravopis", "glasoslovje_pravorecje"):
            q = "pravopis_slog_pm"
        elif p == "jezikovne_zvrsti":
            q = "pravopis_slog_pm" if t & {"knjizni", "neknjizni", "funkcijske", "interesne"} else "jezik_v_druzbi"
        else:
            q = "razclemba_besedila"
        if q not in out:
            out.append(q)
    return out


def snov(p):
    return f"/views/{SLUG}/snov/{p}/{p}_razlaga.html", NASLOVI[p]


def priloga_html(p, pdf):
    naslov, avtor, vir, opis = p
    return ('<div class="sl-priloga">'
            '<p class="sl-priloga-oznaka">Priloga k izpitni poli 1</p>'
            f'<h3 class="sl-priloga-naslov">{sg.oblikuj(naslov)}</h3>'
            f'<p class="sl-priloga-avtor">{sg.oblikuj(avtor)}</p>'
            f'<p class="sl-priloga-vir">{sg.oblikuj(vir)}</p>'
            f'<p>{sg.oblikuj(opis)}</p>'
            '<p>Izhodiščno besedilo ima svojega avtorja, zato ga tu ne objavljamo. Preberi ga v uradni poli (priloga na '
            'perforiranem listu) in nato reši naloge.</p>'
            f'<p><a href="{pdf}" target="_blank" rel="noopener">Odpri uradno polo RIC (PDF)</a>.</p></div>')


def interpretacija(st, n, pdf, merila=None):
    vodena = n["vrsta"] == "vodena"
    if vodena:
        navodila = "<ul>" + "".join(f"<li>{sg.oblikuj(a)}</li>" for a in n["navodila"]) + "</ul>"
    else:
        navodila = sg.odstavki(n["navodila"])
    besedilo = (f'<p class="pola-naslov-naloge"><strong>{"VODENA" if vodena else "SAMOSTOJNA"} INTERPRETACIJA</strong></p>'
                f'<p class="sl-delo">{sg.oblikuj(n["delo"])}</p>'
                f'<p class="sl-odlomki">{sg.oblikuj(n["opis"])} <em>({sg.oblikuj(n["vir"])})</em> Odlomek ima svojega avtorja, '
                f'zato ga tu ne objavljamo; natisnjen je v uradni poli. <a href="{pdf}" target="_blank" rel="noopener">Odpri uradno polo RIC (PDF)</a>.</p>'
                f'<p><strong>NAVODILA</strong></p>{navodila}'
                f'<p>{(merila or MERILA2)[n["vrsta"]]}</p>')
    url, naslov = snov(n["poglavje"])
    return {"poglavje": ["interpretacija_pm", n["poglavje"]], "snov": url, "snovNaslov": naslov, "tocke": 30, "tip": "esej",
            "oznaka": f"{st}. {'Vodena' if vodena else 'Samostojna'} interpretacija",
            "besedilo": besedilo, "rezultat": sg.oblikuj(n["rezultat"]),
            "razlaga": '<h5 class="pis-podnaslov">Načrt interpretacije po korakih</h5><div class="rokopis">' + "".join(sg.rokopis(n["koraki"])) + "</div>"}


def zgradi(pot):
    ns = runpy.run_path(pot, init_globals=GRADNIKI)
    leto, rok, ric = ns["LETO"], ns["ROK"], ns["RIC"]
    skupno = {"predmet": SLUG, "raven": "enotna", "leto": leto, "rok": rok, "izvedba": 1, "datum": ns["DATUM"],
              "ocenjevanje": ric.get("ocenjevanje")}
    naloge1 = []
    for i, n in enumerate(ns["POLA1"], 1):
        primer = ns.get("PRIMER_TVORBA") if "odprta" in n["teme"] else None
        x = sg.naloga(i, n, primer=primer)
        pogl = pm_poglavja(n["teme"])
        url, naslov = snov(pogl[0])
        x.update(poglavje=pogl, snov=url, snovNaslov=naslov)
        x.pop("tema", None)
        naloge1.append({"id": str(i), **x})
    vsota = sum(n["tocke"] for n in naloge1)
    assert vsota == 60, f"{pot}: pola 1 ima {vsota} točk"
    assert "odprta" in ns["POLA1"][-1]["teme"], f"{pot}: zadnja naloga pole 1 ni tvorba"
    tvorba = naloge1[-1]["tocke"]
    pole = [{
        "id": f"ric-{SLUG}-{leto}-{rok}-1", **skupno, "stevilka": 1, "pdf": ric.get(1),
        "naslov": f"Slovenščina, poklicna matura, {rok} rok {leto}, izpitna pola 1: razčlemba neumetnostnega besedila",
        "navodilo": f"60 minut, {len(naloge1)} nalog, 60 točk. Naloge se nanašajo na izhodiščno besedilo v prilogi; zadnja naloga je "
                    f"tvorba krajšega neumetnostnega besedila ({tvorba} točk). Dovoljen pripomoček: nalivno pero ali kemični svinčnik.",
        "vir": VIR.format(rok=rok, leto=leto, st=1) + " Izhodiščnega besedila ne objavljamo; je v uradni poli.",
        "priloga": priloga_html(ns["PRILOGA"], ric.get(1)),
        "naloge": naloge1,
    }]
    naloge2 = [{"id": str(i), **interpretacija(i, n, ric.get(2), ns.get("MERILA2"))} for i, n in enumerate(ns["POLA2"], 1)]
    assert [n["vrsta"] for n in ns["POLA2"]] == ["vodena", "samostojna"], f"{pot}: pola 2"
    pole.append({
        "id": f"ric-{SLUG}-{leto}-{rok}-2", **skupno, "stevilka": 2, "pdf": ric.get(2),
        "naslov": f"Slovenščina, poklicna matura, {rok} rok {leto}, izpitna pola 2: interpretacija (odlomka) umetnostnega besedila",
        "navodilo": "60 minut, 30 točk. Izberete en odlomek in napišete eno interpretacijo, vodeno (1.) ali samostojno (2.), "
                    "najmanj 400 besed. Dovoljen pripomoček: nalivno pero ali kemični svinčnik.",
        "vir": VIR.format(rok=rok, leto=leto, st=2) + " Literarnih odlomkov ne objavljamo; so v uradni poli.",
        "naloge": naloge2,
    })
    return pole


def main():
    pole = []
    for pot in sorted(glob.glob(os.path.join(TU, "r*.py"))):
        pole += zgradi(pot)
    pole.sort(key=lambda p: (-p["leto"], ROK_RED[p["rok"]], p["stevilka"]))
    os.makedirs(os.path.dirname(IZHOD), exist_ok=True)
    with open(IZHOD, "w", encoding="utf-8") as f:
        json.dump(pole, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(f"{len(pole)} pol, {sum(len(p['naloge']) for p in pole)} nalog → {os.path.relpath(IZHOD, KOREN)}")


if __name__ == "__main__":
    main()
