# python3 tools/matura/uradne/spanscina/gradi.py
# Prave pole RIC iz španščine (splošna matura, 281 osnovna in 282 višja raven) z rešitvami po navodilih za
# ocenjevanje → api/data/uradne/spanscina.json
#
# Objavljeni sta izpitni poli 1 (A: bralno razumevanje, B: poznavanje in raba jezika) in 2 (slušno razumevanje).
# Izhodiščnih besedil ne objavljamo (imajo svoje avtorje): pri nalogi so navodilo s pole, povezava na uradno polo in
# pri slušnem razumevanju posnetek RIC. Pisno sporočanje (pola 3) ocenjujejo po merilih brez enoznačnih rešitev,
# zato ga tu ni.
#
# Datoteke r<leto>_<rok>.py (generator ugen/sgen) določijo LETO, ROK, DATUM,
#   RIC = {"OR": {1: url, 2: url, 3: url}, "VR": {...}, "ocenjevanje": url, "posnetek": url ali ""}
#   KLJUC = {("OR", 1): [ {"oznaka", "del", "naslov", "tocke", "navodilo", "vprasanja", "opomba",
#                           "items": [(št., točke, rešitev, dodatno navodilo)]} ], ("OR", 2): [...], ("VR", ...)}
import glob
import html
import json
import os
import re
import runpy

TU = os.path.dirname(os.path.abspath(__file__))
KOREN = os.path.join(TU, "..", "..", "..", "..")
IZHOD = os.path.join(KOREN, "api", "data", "uradne", "spanscina.json")
RAVNI = {"OR": "osnovna", "VR": "visja"}
ROK_RED = {"spomladanski": 0, "jesenski": 1}
NASLOVI_POL = {1: "bralno razumevanje ter poznavanje in raba jezika", 2: "slušno razumevanje"}
DELI = {1: {"A": "A) BRALNO RAZUMEVANJE", "B": "B) POZNAVANJE IN RABA JEZIKA"}, 2: {"P": "SLUŠNO RAZUMEVANJE"}}
VIR = ("Prava pola splošne mature ({opis}). Avtor nalog je Državni izpitni center (RIC), ki ima nanje vse avtorske "
       "pravice; objavljeno z dovoljenjem RIC. Rešitve so po uradnih navodilih za ocenjevanje. Izhodiščnih besedil ne "
       "objavljamo; so v uradni poli.")


def esc(s):
    return html.escape(str(s), quote=False)


def tocke(t):
    return f"{t} točka" if t == 1 else (f"{t} točki" if t == 2 else (f"{t} točke" if t in (3, 4) else f"{t} točk"))


def poglavja(e, st):
    if st == 2 or e["del"] != "B":
        return ["razumevanje_es"]
    nav = (e.get("navodilo", "") + " " + e.get("naslov", "")).lower()
    odg = " ".join(i[2] for i in e["items"]).lower()
    p = []
    if re.search(r"\bser\b|\bestar\b|\bhay\b", nav):
        p.append("ser_estar_es")
    if re.search(r"verbo|tiempo|forma adecuada|forma correcta|conjug", nav):
        if re.search(r"\b\w+(ara|aras|áramos|aran|iera|ieras|iéramos|ieran|ase|iese|e mos)\b", odg) or "subjuntivo" in nav:
            p.append("subjuntivo_es")
        if re.search(r"\b\w+(é|ó|aba|ía|aron|ieron|ado|ido)\b", odg):
            p.append("pretekli_casi_es")
        if re.search(r"\b\w+(aré|erá|irá|ría|rías|ríamos|rían)\b", odg):
            p.append("futuro_condicional_es")
        if not p:
            p.append("presente_es")
    if re.search(r"preposici|\bpor\b.*\bpara\b", nav):
        p.append("por_para_es")
    if re.search(r"pronombre|artículo|adjetivo|sustantivo|palabra|palabras|recuadro|vocabulario", nav) or not p:
        p.append("zaimki_es")
    return p[:2]


def naloga(e, i, st, ric, raven):
    pdf = ric.get(raven, {}).get(st) or ric.get("ocenjevanje")
    oz = f"{e['oznaka']}" + (f": {e['naslov']}" if e["naslov"] else "")
    deli = [f'<p class="pola-naslov-naloge"><strong>{esc(oz)}</strong></p>']
    if e.get("navodilo"):
        deli.append(f'<p lang="es"><em>{esc(e["navodilo"])}</em></p>')
    if st == 2:
        url = ric.get("posnetek")
        if url:
            deli.append(f'<div class="ang-posnetek"><audio controls preload="none" src="{esc(url)}" style="width:100%"></audio>'
                        f'<p class="ang-posnetek-opis">Posnetek je objavil RIC (<a href="{esc(url)}" target="_blank" rel="noopener">'
                        'odpri posnetek</a>); na njem so vsa besedila tega roka zaporedoma. Na izpitu vsako besedilo slišiš dvakrat.</p></div>')
        else:
            deli.append('<p class="ang-posnetek-opis">Posnetka za ta rok RIC ne objavlja; postavke in rešitve lahko vseeno preveriš.</p>')
    deli.append(f'<p class="mn-opis-slike"><em>Besedilo in postavke so v <a href="{esc(pdf)}" target="_blank" '
                'rel="noopener">uradni poli</a>; nalogo reši tam in rešitve preveri spodaj.</em></p>')
    if e.get("vprasanja"):
        deli.append("".join(f'<p class="pola-vprasanje" lang="es"><strong>{n}.</strong> {esc(v)}</p>'
                            for n, v in sorted(e["vprasanja"].items()) if n > 0))
    vsota = e["tocke"] if (e["tocke"] and any(t is None for _, t, _, _ in e["items"])) else (sum(t or 0 for _, t, _, _ in e["items"]) or (e["tocke"] or 0))
    rez = "<br>".join(f"<strong>{n}.</strong> <span lang=\"es\">{esc(a)}</span>" for n, t, a, d in e["items"])
    koraki = []
    for n, t, a, d in e["items"]:
        koraki.append(f'<div class="rk-korak"><div class="rk-v"><strong>{n}.</strong> <span class="rk-odg" lang="es">{esc(a)}</span>'
                      + (f' <small>({tocke(t)})</small>' if t else "") + '</div>'
                      + (f'<div class="rk-kom">{esc(d)}</div>' if d else '<div class="rk-kom"></div>') + '</div>')
    if e.get("opomba"):
        koraki.append(f'<div class="rk-kom rk-sam">{esc(e["opomba"])}</div>')
    koraki.append('<div class="rk-kom rk-sam">Ocenjevalci upoštevajo tudi druge smiselno pravilne rešitve, ki niso navedene; '
                  'če je pravilen le del rešitve, je 0 točk.</div>')
    d = e["del"] if st == 1 and e["del"] in ("A", "B") else ("P" if st == 2 else "A")
    return {"id": f"{d}{i}", "oznaka": e["oznaka"], "poglavje": poglavja(e, st), "tocke": vsota,
            "besedilo": "".join(deli), "rezultat": rez, "razlaga": '<div class="rokopis">' + "".join(koraki) + "</div>"}


def zgradi(pot):
    ns = runpy.run_path(pot)
    leto, rok, datum, ric = ns["LETO"], ns["ROK"], ns["DATUM"], ns["RIC"]
    pole = []
    for kl, raven in RAVNI.items():
        for st in (1, 2):
            exs = ns["KLJUC"].get((kl, st))
            if not exs:
                continue
            naloge, stevci = [], {}
            for e in exs:
                d = e["del"] if st == 1 and e["del"] in ("A", "B") else ("P" if st == 2 else "A")
                stevci[d] = stevci.get(d, 0) + 1
                naloge.append(naloga(e, stevci[d], st, ric, kl))
            vsota = sum(n["tocke"] for n in naloge)
            opis_roka = f"{rok} rok {leto}, {raven if raven == 'osnovna' else 'višja'} raven"
            pole.append({
                "id": f"ric-spanscina-{raven}-{leto}-{rok}-{st}", "predmet": "spanscina", "raven": raven,
                "leto": leto, "rok": rok, "izvedba": 1, "stevilka": st, "datum": datum,
                "naslov": f"Španščina, {'osnovna' if raven == 'osnovna' else 'višja'} raven, {rok} rok {leto}, izpitna pola {st}: {NASLOVI_POL[st]}",
                "navodilo": (f"Dva dela, A (bralno razumevanje) in B (poznavanje in raba jezika), {vsota} točk." if st == 1
                             else f"Vsako besedilo slišiš dvakrat, {vsota} točk."),
                "pdf": ric.get(kl, {}).get(st) or ric.get("ocenjevanje"), "ocenjevanje": ric.get("ocenjevanje"),
                "vir": VIR.format(opis=f"španščina, {opis_roka}, izpitna pola {st}"),
                "deli": {k: v for k, v in DELI[st].items() if any(n["id"].startswith(k) for n in naloge)},
                "naloge": naloge,
            })
    return pole


def main():
    pole = []
    for pot in sorted(glob.glob(os.path.join(TU, "r*.py"))):
        pole += zgradi(pot)
    pole.sort(key=lambda p: (-p["leto"], ROK_RED[p["rok"]], p["raven"] != "osnovna", p["stevilka"]))
    assert len({p["id"] for p in pole}) == len(pole)
    with open(IZHOD, "w", encoding="utf-8") as f:
        json.dump(pole, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(f"{len(pole)} pol, {sum(len(p['naloge']) for p in pole)} nalog → {os.path.relpath(IZHOD, KOREN)}")


if __name__ == "__main__":
    main()
