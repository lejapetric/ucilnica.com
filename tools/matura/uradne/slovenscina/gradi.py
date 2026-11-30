# python3 tools/matura/uradne/slovenscina/gradi.py
# Prave pole RIC iz slovenščine (splošna matura) z rešitvami in razlagami → api/data/uradne/slovenscina.json
#
# Vsak rok je v svoji datoteki r<leto>_<rok>.py. Gradniki (N, P, E, tabela, citat, slovar …) so isti kot pri
# vadbenih polah (tools/matura/slovenscina/gradi.py, tam je opis oznak). Datoteka roka določi:
#   LETO, ROK, DATUM1, DATUM2
#   RIC = {"pola1": url, "pola2": url, "ocenjevanje1": url, "ocenjevanje2": url}   uradni PDF-ji
#         (2004: priloge so ločeni PDF-ji, zato še "priloga1" in "priloga2"; PRILOGA strani je tedaj None)
#   ESEJI = [E(...), E(...)]                 naslovi in navodila esejev (prepisani z uradne pole 1)
#   ODLOMKI = "…"                            kratek opis izhodiščnih odlomkov v poli 1 (samih odlomkov ne objavljamo)
#   PRILOGA = (naslov, avtor, vir, strani)   podatki o izhodiščnem besedilu pole 2 (besedila ne objavljamo)
#   POLA2 = [N(...), ...]                    naloge pole 2 (prepisane z uradne pole), rešitve po navodilih RIC
#   PRIMER_ODPRTA = """…"""               zgledno besedilo odprte naloge iz navodil za ocenjevanje RIC (oblika kot PRIMERI["odprta"])
#   DODATNA = N(...) ali None                neobvezna dodatna naloga (od leta 2025)
#   TOCKE2 = 90 (privzeto)
#   MINUTE1 = 120 (privzeto), OBSEG1 = "od 700 do 1000 besed"   za starejše roke (do 2011 150 minut, 700–1000 besed)
#
# Izhodiščna besedila (članki, literarni odlomki) imajo svoje avtorje, zato jih ne objavljamo, ampak kažemo na
# uradno polo RIC. Kratki navedki v samih nalogah so del nalog RIC.
import glob
import importlib.util
import json
import os

TU = os.path.dirname(os.path.abspath(__file__))
KOREN = os.path.join(TU, "..", "..", "..", "..")
IZHOD = os.path.join(KOREN, "api", "data", "uradne", "slovenscina.json")
_spec = importlib.util.spec_from_file_location("slovenscina_vadba", os.path.join(TU, "..", "..", "slovenscina", "gradi.py"))
sg = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sg)

ROK_RED = {"spomladanski": 0, "jesenski": 1}
VIR = ("Prava pola splošne mature ({rok} rok {leto}, izpitna pola {st}). Avtor nalog je Državni izpitni center (RIC), "
       "ki ima nanje vse avtorske pravice; objavljeno z dovoljenjem RIC. Rešitve so preverjene z uradnimi navodili za "
       "ocenjevanje, razlage in načrti so delo Učilnica.com.")


def priloga_html(p, pdf, oznaka):
    naslov, avtor, vir, strani = p
    povezava = (f'<p><a href="{pdf}" target="_blank" rel="noopener">Odpri uradno {"polo" if strani else "prilogo"} RIC (PDF)</a>'
                f'{f", izhodiščno besedilo je na straneh {strani}" if strani else ""}.</p>') if pdf else ""
    return ('<div class="sl-priloga">'
            f'<p class="sl-priloga-oznaka">Priloga k izpitni poli 2 ({oznaka})</p>'
            f'<h3 class="sl-priloga-naslov">{sg.oblikuj(naslov)}</h3>'
            f'<p class="sl-priloga-avtor">{sg.oblikuj(avtor)}</p>'
            f'<p class="sl-priloga-vir">{sg.oblikuj(vir)}</p>'
            '<p>Izhodiščno besedilo ima svojega avtorja, zato ga tu ne objavljamo. Preberi ga v uradni poli in nato '
            'reši naloge; odstavki so v uradni poli oštevilčeni, naloge se sklicujejo nanje.</p>'
            f'{povezava}</div>')


def zgradi(pot):
    ns = __import__("runpy").run_path(pot, init_globals=sg.GRADNIKI)
    leto, rok = ns["LETO"], ns["ROK"]
    ric = ns.get("RIC", {})
    besede = 700 if leto <= 2020 else 600
    kod = f"M{leto % 100:02d}{1 if rok == 'spomladanski' else 2}-103-1"
    skupno = {"predmet": "slovenscina", "raven": "enotna", "leto": leto, "rok": rok}
    # pola 1: eseji
    naloge1, razp = [], [e for e in ns["ESEJI"] if e["vrsta"] == "razpravljalni"]
    for e in ns["ESEJI"]:
        e["besede"] = e.get("besede") or besede
        st = "2" if e["vrsta"] == "interpretativni" else ("1" if len(razp) == 1 else f"1{'ab'[razp.index(e)]}")
        n = sg.esej(e, leto)
        if ns.get("OBSEG1"):
            n["besedilo"] = n["besedilo"].replace(f"najmanj {e['besede']} besed", ns["OBSEG1"])
        if ns.get("ODLOMKI"):
            n["besedilo"] = n["besedilo"].replace('<p class="sl-delo">', f'<p class="sl-odlomki">{sg.oblikuj(ns["ODLOMKI"])}</p><p class="sl-delo">', 1) \
                if 'class="sl-delo"' in n["besedilo"] else n["besedilo"] + f'<p class="sl-odlomki">{sg.oblikuj(ns["ODLOMKI"])}</p>'
        naloge1.append({"id": st, **n})
    assert any(n["id"] == "2" for n in naloge1), f"{pot}: ni interpretativnega eseja"
    izbira = "dveh razpravljalnih tem in interpretativnega eseja" if len(razp) > 1 else "razpravljalnega in interpretativnega eseja"
    pole = [{
        "id": f"ric-slovenscina-{leto}-{rok}-1", **skupno, "stevilka": 1, "datum": ns["DATUM1"],
        "naslov": f"Slovenščina, {rok} rok {leto}, izpitna pola 1: šolski esej",
        "navodilo": f"{ns.get('MINUTE1', 120)} minut, šolski esej ({ns.get('OBSEG1', f'najmanj {besede} besed')}), 50 točk. Izberete enega od {izbira}.",
        "pdf": ric.get("pola1"), "ocenjevanje": ric.get("ocenjevanje1"),
        "vir": VIR.format(rok=rok, leto=leto, st=1) + " Izhodiščnih literarnih odlomkov ne objavljamo; so v uradni poli in v izdaji dela.",
        "naloge": naloge1,
    }]
    # pola 2: razčlemba
    naloge2 = [{"id": str(i + 1), **sg.naloga(i + 1, n, primer=ns.get("PRIMER_ODPRTA") if "odprta" in n["teme"] else None)}
               for i, n in enumerate(ns["POLA2"])]
    vsota, tock2 = sum(n["tocke"] for n in naloge2), ns.get("TOCKE2", 90)
    assert vsota == tock2, f"{pot}: pola 2 ima {vsota} točk namesto {tock2}"
    if ns.get("DODATNA"):
        d = sg.naloga("D", ns["DODATNA"])
        d["besedilo"] = '<p class="pola-naslov-naloge"><strong>NEOBVEZNA DODATNA NALOGA</strong> (dodatne točke)</p>' + d["besedilo"]
        naloge2.append({"id": "D", "neobvezna": True, **d})
    pole.append({
        "id": f"ric-slovenscina-{leto}-{rok}-2", **skupno, "stevilka": 2, "datum": ns["DATUM2"],
        "naslov": f"Slovenščina, {rok} rok {leto}, izpitna pola 2: razčlemba izhodiščnega besedila",
        "navodilo": f"90 minut, {len(ns['POLA2'])} nalog{' in neobvezna dodatna naloga' if ns.get('DODATNA') else ''}, {tock2} točk.",
        "pdf": ric.get("pola2"), "ocenjevanje": ric.get("ocenjevanje2"),
        "vir": VIR.format(rok=rok, leto=leto, st=2),
        "priloga": priloga_html(ns["PRILOGA"], ric.get("priloga2") or ric.get("pola2"), f"{kod}-2"),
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
