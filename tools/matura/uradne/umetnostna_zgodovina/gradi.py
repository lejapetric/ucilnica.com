# python3 tools/matura/uradne/umetnostna_zgodovina/gradi.py [r2025_spomladanski.py ...]
# Prave pole RIC iz umetnostne zgodovine (splošna matura, šifra 561) z rešitvami po navodilih za ocenjevanje
# → api/data/uradne/umetnostna_zgodovina.json
#
# Zgradba izpita
#   od 2012: dve izpitni poli po 90 minut in 80 točk; del A ima 5 polodprtih nalog po 15 točk (kandidat jih reši 4),
#            del B 3 odprte naloge po 20 točk (predstavitev umetnine, kandidat izbere eno).
#   do 2011: ena izpitna pola z 9 strukturiranimi nalogami (kandidat jih reši 7), podvprašanja A)–F).
# Slike so v barvni prilogi uradne pole (avtorske pravice imajo lastniki slik), zato jih ne objavljamo: pri vsaki
# nalogi je povezava na uradno polo.
#
# Vsak rok je v svoji datoteki r<leto>_<rok>[_2].py z LETO, ROK, (IZVEDBA), DATUM, RIC, OBLIKA ("nova"/"stara") in
#   POLE = [[{"n", "naslov", "uvod", "konec", "skupni", "subs": [{"oz", "t", "b", "k": [(točke, rešitev, dodatno)]}]}]]
# Naloge in rešitve so prepisane z uradnih dokumentov RIC (generator tools: ugen.py), poglavja določi ta skripta.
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
IZHOD = os.path.join(KOREN, "api", "data", "uradne", "umetnostna_zgodovina.json")
ROK_RED = {"predmaturitetni": -1, "spomladanski": 0, "jesenski": 1}

_spec = importlib.util.spec_from_file_location("fizika_gradi_uzg", os.path.join(MATURA, "fizika", "gradi.py"))
g = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(g)
g.PRAVILA = {}

VIR = ("Prava pola splošne mature ({opis}). Avtor nalog je Državni izpitni center (RIC), ki ima nanje vse avtorske "
       "pravice; objavljeno z dovoljenjem RIC. Slike so v barvni prilogi uradne pole. Rešitve so povzete po navodilih "
       "za ocenjevanje RIC.")
NAV_NOVA = ("90 minut (60 + 30), 80 točk. Del A: 5 nalog po 15 točk, izberi in reši 4. Del B: 3 naloge po 20 točk "
            "(predstavitev umetnine v 200 do 350 besedah), izberi eno. Slike so v barvni prilogi uradne pole.")
NAV_STARA = ("Izmed 9 strukturiranih nalog izberi in reši 7. Slike so v barvni prilogi uradne pole.")

POGLAVJA = [
    ("prazgodovina_stari_orient", r"prazgodovin|paleolit|neolit|megalit|egip|mezopotam|sumer|asir|babilon|piramid|faraon|kovinsk"),
    ("antika_umetnost", r"grš|grk|antik|antičn|rims|rimlj|helenist|helenizem|kontrapost|stebrn|akropol|partenon|etrušč|arhajsk"),
    ("zgodnjekrscanska_romanika", r"krščan|bizant|romansk|romanik|bazilik|mozaik|ikon[ae]|karoling|otonsk|katakomb"),
    ("gotika_umetnost", r"gotik|gotsk|katedral|giott|vitraž|mednarodni slog"),
    ("renesansa_umetnost", r"renesan|leonard|michelang|rafael|brunelleschi|donatell|dürer|botticell|tizian|manieriz"),
    ("barok_umetnost", r"barok|rokok|bernini|borromini|caravagg|rubens|rembrandt|velázquez|vermeer"),
    ("klasicizem_romantika_umetnost", r"klasicizem|klasicistič|romantik|romantičn|delacroix|goya|historizem|canova|david"),
    ("realizem_impresionizem", r"realizem|realist|impresion|monet|manet|courbet|cézanne|van gogh|gauguin|grohar|jakopič|sternen|jama"),
    ("moderna_umetnost", r"secesij|ekspresion|kubiz|futuriz|fovizem|fovist|abstrak|nadrealiz|plečnik|bauhaus|avantgard|picasso|matisse|kandinsk|modern"),
    ("sodobna_umetnost", r"1945|pop art|konceptual|instalacij|\boho\b|irwin|sodobn|druge polovice 20|performans|minimaliz"),
    ("umetnost_na_slovenskem", r"slovensk|ljubljan|emon[aei]|na slovenskem|ptuj|celj|maribor|koper|piran"),
    ("analiza_umetnine", r"ikonografij|žanr|kompozicij|likovn[aeiou] prvin|tehnik[aeo]"),
]


def _t(s):
    return g.oblikuj(html.escape(str(s).replace("\uf0bf", "•"), quote=False))


def poglavja_za(n, del_b):
    besedilo = (n["naslov"] + " " + n["uvod"] + " " + " ".join(s["b"] + " " + " ".join(k[1] for k in s["k"]) for s in n["subs"])).lower()
    naslov = n["naslov"].lower()
    tock = []
    for slug, vzorec in POGLAVJA:
        sc = 3 * len(re.findall(vzorec, naslov)) + len(re.findall(vzorec, besedilo))
        if sc:
            tock.append((sc, slug))
    tock.sort(reverse=True)
    izbrana = [s for sc, s in tock[:2] if sc >= max(2, tock[0][0] // 3)] if tock else []
    if del_b and "analiza_umetnine" not in izbrana:
        izbrana.append("analiza_umetnine")
    return izbrana or ["analiza_umetnine"]


def _kljuc_vrstice(k):
    vr = []
    for t, res, dod in k:
        vr.append((f"<em>{g.tocke(t)}:</em> " if t else "") + _t(res) + (f" <small>({_t(dod)})</small>" if dod else ""))
    return "<br>".join(vr)


def naloga(n, pola_url, stara, ime):
    del_b = (not stara) and n["n"] >= 6
    nasl = f"{n['n']}. naloga" + (f": {n['naslov']}" if n["naslov"] else "")
    deli = [f'<p class="pola-naslov-naloge"><strong>{_t(nasl)}</strong></p>']
    if n["uvod"]:
        deli.append(f"<p>{_t(n['uvod'])}</p>")
    deli.append(f'<p class="mn-opis-slike"><em>Slike so v barvni prilogi <a href="{html.escape(pola_url)}" '
                f'target="_blank" rel="noopener">uradne pole</a>.</em></p>')
    rezultati, koraki, skupaj = [], [], 0
    for s in n["subs"]:
        oz = f"{s['oz']}." if not stara else f"{s['oz']})"
        if del_b:
            oz = f"{n['n']}.{s['oz']}"
        skupaj += s["t"]
        deli.append(f'<p class="pola-vprasanje"><strong>{_t(oz)}</strong> {_t(s["b"])} <em>({g.tocke(s["t"])})</em></p>')
        kl = _kljuc_vrstice(s["k"]) if s["k"] else "V navodilih za ocenjevanje ni posebne rešitve (oceni se po splošnih merilih)."
        rezultati.append(f"<strong>{_t(oz)}</strong> {kl}")
        koraki.append(f'<div class="rk-korak rk-naslov"><div class="rk-v">{_t(oz)}</div></div>')
        koraki.append(f'<div class="rk-korak"><div class="rk-v"><span class="rk-odg">{kl}</span></div><div class="rk-kom"></div></div>')
    if n.get("konec"):
        deli.append(f"<p><em>{_t(n['konec'])}</em></p>")
    if del_b:
        koraki.append('<div class="rk-kom rk-sam">Pri predstavitvi umetnine piši v povezanih povedih in v zaporedju '
                      'elementov iz navodila; rešitve RIC so vzorčne, priznajo se tudi drugi strokovno ustrezni podatki.</div>')
    return {"id": str(n["n"]), "oznaka": f"Naloga {n['n']}", "poglavje": poglavja_za(n, del_b), "tocke": skupaj,
            "besedilo": "".join(deli), "rezultat": "<br>".join(rezultati),
            "razlaga": '<div class="rokopis">' + "".join(koraki) + "</div>"}


def zgradi(pot, poglavja):
    ns = runpy.run_path(pot)
    leto, rok, datum, ric = ns["LETO"], ns["ROK"], ns["DATUM"], ns["RIC"]
    izvedba = ns.get("IZVEDBA", 1)
    pripona = "" if izvedba == 1 else f"-{izvedba}"
    stara = ns["OBLIKA"] == "stara"
    ime = os.path.basename(pot)
    opis_roka = f"{rok} rok {leto}" + (f", {izvedba}. izpitni dan" if izvedba > 1 else "")
    pole = []
    for st, nal in enumerate(ns["POLE"], 1):
        url = ric[f"pola{st}"]
        naloge = [naloga(n, url, stara, ime) for n in nal]
        for x in naloge:
            for p in x["poglavje"]:
                assert p in poglavja, f"{ime}: {p}"
        assert len(naloge) == (9 if stara else 8), f"{ime}: pola {st} ima {len(naloge)} nalog"
        pole.append({
            "id": f"ric-umetnostna_zgodovina-{leto}-{rok}{pripona}-{st}", "predmet": "umetnostna_zgodovina",
            "raven": "enotna", "leto": leto, "rok": rok, "izvedba": izvedba, "stevilka": st, "datum": datum,
            "pdf": url, "ocenjevanje": ric["ocenjevanje"],
            "naslov": f"Umetnostna zgodovina, {opis_roka}" + (f", izpitna pola {st}" if len(ns["POLE"]) > 1 else ", izpitna pola"),
            "navodilo": NAV_STARA if stara else NAV_NOVA,
            "vir": VIR.format(opis=f"umetnostna zgodovina, {opis_roka}, izpitna pola {st}"),
            "naloge": naloge,
        })
    return pole


if __name__ == "__main__":
    with open(os.path.join(KOREN, "api", "data", "snovi.json"), encoding="utf-8") as f:
        poglavja = {s["slug"] for s in json.load(f) if s["predmet"] == "umetnostna_zgodovina"}
    if sys.argv[1:]:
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
