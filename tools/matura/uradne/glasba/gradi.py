# python3 tools/matura/uradne/glasba/gradi.py
# Prave pole RIC iz glasbe (splošna matura), izpitna pola B (do 2011 »splošni glasbeni test«, od 2012 modul petje ali
# inštrument, šifra 591) z rešitvami po navodilih za ocenjevanje → api/data/uradne/glasba.json
#
# Pola B ima tri glasbene primere (posnetke) z vprašanji iz glasbene zgodovine, oblik in teorije ter narek.
# Notnih zapisov (narekov, harmonskih analiz) ne prepisujemo: pri takih nalogah je povezava na uradno polo in navodila.
# Posnetke je objavil RIC; na strani so vsi posnetki tega roka (tudi za druge module, če jih je RIC objavil skupaj).
# Pol A (glasbeni stavek), C (jazz in zabavna glasba) in D (balet) tu ni.
#
# Datoteke r<leto>_<rok>.py (generator tools: ggen.py) določijo LETO, ROK, DATUM,
#   RIC = {"pola": url, "ocenjevanje": url, "posnetki": [url, ...]}
#   PRIMERI = [{"naslov": "skladatelj: delo", "naloge": [{"n", "t", "vpr", "k": [(točke, rešitev, dodatno)]}]}]
import glob
import html
import json
import os
import re
import runpy

TU = os.path.dirname(os.path.abspath(__file__))
KOREN = os.path.join(TU, "..", "..", "..", "..")
IZHOD = os.path.join(KOREN, "api", "data", "uradne", "glasba.json")
ROK_RED = {"spomladanski": 0, "jesenski": 1}
VIR = ("Prava pola splošne mature ({opis}). Avtor nalog je Državni izpitni center (RIC), ki ima nanje vse avtorske "
       "pravice; objavljeno z dovoljenjem RIC. Posnetki so RIC-ovi. Rešitve so po uradnih navodilih za ocenjevanje.")

OBDOBJA = [
    ("srednji_vek_renesansa_glasba", r"gregorijan|gallus|palestrina|lasso|josquin|madrigal|renesan|srednj|trubadur|ars nova|dufay|machaut|petelin"),
    ("barok_glasba", r"bach|händel|handel|haendel|vivaldi|monteverdi|scarlatti|corelli|barok|purcell|telemann|rameau|lully|pergolesi|tartini|couperin|schütz|buxtehude|dolar"),
    ("klasicizem_glasba", r"mozart|haydn|beethoven|klasicizem|klasicistič|gluck|dunajsk|boccherini|clementi|novak, |zupan"),
    ("romantika_glasba", r"schubert|schumann|chopin|liszt|wagner|verdi|puccini|brahms|čajkovsk|smetana|dvořák|dvorak|romanti|grieg|sibelius|franck|mendelssohn|berlioz|mahler|foerster|ipavec|bizet|rossini|bellini|donizetti|musorgsk|rimski|bruckner|saint-sa|fauré|strauss|weber|paganini|gerbič|hajdrih|vilhar|jenko|leoncavallo|mascagni"),
    ("glasba_20_stoletje", r"debussy|ravel|stravinsk|schönberg|schoenberg|bartók|bartok|šostakovič|prokofjev|gershwin|britten|20\. stoletj|impresion|ekspresion|messiaen|cage|orff|lutosław|penderecki|hindemith|berg|webern|poulenc|satie|milhaud|honegger|kogoj|osterc|lajovic|škerjanc|bravničar|ramovš|lebič|petrić|arnič|šivic|kozina|merkù|janáček|janaček|villa-lobos|copland|glass|reich|pärt|ligeti"),
]
TEME = [
    ("slovenska_glasba", r"sloven|gallus|tartini|foerster|ipavec|arnič|kogoj|lajovic|osterc|škerjanc|bravničar|ramovš|petrić|lebič|vilhar|gerbič|jenko|hajdrih|zupan|novak, |dolar|šivic|kozina|merkù|ljubljan|filharmonič"),
    ("intervali_lestvice_akordi", r"akord|lestvic|interval|kadenc|funkcij|tonalitet|harmonsk|stopnj|obrat|dominant|modulacij|kvintakord|septakord"),
    ("glasbene_oblike", r"sonat|simfonij|koncert|rondo|fug|variacij|oblik|suit|oper[aei]|kantat|oratorij|motet|maš[aei]|samospev|uvertur|simfonična pesnitev|menuet|scherzo|ekspozicij|reprize|izpeljav"),
    ("glasbila_zasedbe", r"glasbil|orkester|orkestr|zasedb|instrument|godal|pihal|trobil|orgl|čembal|kvartet|kvintet|tolkal|zbor"),
    ("glasbeni_elementi", r"narek|takt|ritem|ritm|notn|metrum|ključ|tempo|dinamik|agogik|sinkop|triol|zapišite note"),
]


def esc(s):
    return html.escape(str(s), quote=False)


def tocke(t):
    return f"{t} točka" if t == 1 else (f"{t} točki" if t == 2 else (f"{t} točke" if t in (3, 4) else f"{t} točk"))


def poglavja(primer, n):
    ves = (primer + " " + n["vpr"] + " " + " ".join(k[1] for k in n["k"])).lower()
    vpr = n["vpr"].lower()
    out = []
    obd = [(len(re.findall(v, primer.lower())) * 5 + len(re.findall(v, ves)), s) for s, v in OBDOBJA]
    obd.sort(reverse=True)
    tem = [(len(re.findall(v, vpr)) * 3 + len(re.findall(v, ves)), s) for s, v in TEME]
    tem.sort(reverse=True)
    if tem and tem[0][0] >= 3:
        out.append(tem[0][1])
    if obd and obd[0][0] > 0:
        out.append(obd[0][1])
    if len(out) < 2 and len(tem) > 1 and tem[1][0] >= 3 and tem[1][1] not in out:
        out.append(tem[1][1])
    return out[:2] or ["glasbene_oblike"]


def posnetki_html(ric):
    url = ric.get("posnetki") or []
    if not url:
        return '<p class="ang-posnetek-opis">Posnetkov za ta rok RIC ne objavlja; vprašanja in rešitve lahko vseeno preveriš.</p>'
    vrst = "".join(f'<p class="ang-posnetek-opis">Posnetek {i}</p><audio controls preload="none" src="{esc(u)}" style="width:100%"></audio>'
                   for i, u in enumerate(url, 1))
    return (f'<details class="ang-posnetek"><summary>Posnetki tega roka ({len(url)})</summary>' + vrst +
            '<p class="ang-posnetek-opis">Posnetke je objavil RIC; posnetek 1 so navodila, glasbeni primeri sledijo po vrsti '
            '(pri nekaterih rokih so med njimi tudi posnetki drugih modulov).</p></details>')


def naloga(n, primer, ric, prva):
    deli = []
    if prva is not None:
        deli.append(f'<p class="pola-naslov-naloge"><strong>{esc(prva)}. glasbeni primer'
                    + (f": {esc(primer)}" if primer else "") + '</strong></p>')
    vpr = re.sub(r"(_{3,}\s*)+", "______ ", n["vpr"]).strip() or "Vprašanje je v uradni poli (notni zapis ali slikovno gradivo)."
    deli.append(f'<p class="pola-vprasanje"><strong>{n["n"]}.</strong> {esc(vpr)} <em>({tocke(n["t"])})</em></p>')
    if re.search(r"narek|notn|takt|partitur|podpišite|analizirajte", vpr.lower()):
        deli.append(f'<p class="mn-opis-slike"><em>Notni zapis je v <a href="{esc(ric["pola"])}" target="_blank" rel="noopener">'
                    'uradni poli</a>.</em></p>')
    rez, koraki = [], []
    for t, a, d in n["k"]:
        txt = a or "Rešitev je v notnem zapisu v uradnih navodilih za ocenjevanje."
        rez.append(esc(txt))
        koraki.append(f'<div class="rk-korak"><div class="rk-v"><span class="rk-odg">{esc(txt)}</span>'
                      + (f' <small>({tocke(t)})</small>' if t else "") + '</div>'
                      + (f'<div class="rk-kom">{esc(d)}</div>' if d else '<div class="rk-kom"></div>') + '</div>')
    return {"id": str(n["n"]), "oznaka": f"Naloga {n['n']}", "poglavje": poglavja(primer, n), "tocke": n["t"],
            "besedilo": "".join(deli), "rezultat": "<br>".join(rez),
            "razlaga": '<div class="rokopis">' + "".join(koraki) + "</div>"}


def zgradi(pot):
    ns = runpy.run_path(pot)
    leto, rok, datum, ric = ns["LETO"], ns["ROK"], ns["DATUM"], ns["RIC"]
    naloge = []
    for i, p in enumerate(ns["PRIMERI"], 1):
        for j, n in enumerate(p["naloge"]):
            x = naloga(n, p["naslov"], ric, i if j == 0 else None)
            if not naloge:
                x["besedilo"] = posnetki_html(ric) + x["besedilo"]
            naloge.append(x)
    vsota = sum(n["tocke"] for n in naloge)
    opis_roka = f"{rok} rok {leto}"
    return [{
        "id": f"ric-glasba-{leto}-{rok}-B", "predmet": "glasba", "raven": "enotna", "leto": leto, "rok": rok,
        "izvedba": 1, "stevilka": 1, "datum": datum, "pdf": ric["pola"], "ocenjevanje": ric["ocenjevanje"],
        "naslov": f"Glasba, {opis_roka}, izpitna pola B" + (" (splošni glasbeni test)" if leto <= 2011 else " (modul petje ali inštrument)"),
        "navodilo": f"135 minut, {vsota} točk. Trije glasbeni primeri s posnetki; vsak primer lahko poslušaš večkrat.",
        "vir": VIR.format(opis=f"glasba, {opis_roka}, izpitna pola B"), "naloge": naloge,
    }]


def main():
    pole = []
    for pot in sorted(glob.glob(os.path.join(TU, "r*.py"))):
        pole += zgradi(pot)
    pole.sort(key=lambda p: (-p["leto"], ROK_RED[p["rok"]]))
    assert len({p["id"] for p in pole}) == len(pole)
    with open(IZHOD, "w", encoding="utf-8") as f:
        json.dump(pole, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(f"{len(pole)} pol, {sum(len(p['naloge']) for p in pole)} nalog → {os.path.relpath(IZHOD, KOREN)}")


if __name__ == "__main__":
    main()
