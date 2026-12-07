# python3 tools/matura/uradne/poklicna_anglescina/gradi.py
# Prave pole RIC iz angleščine (poklicna matura, 3. predmet) z rešitvami in razlagami
# → api/data/uradne/poklicna_anglescina.json
#
# Vsak rok je v svoji datoteki r<leto>_<rok>.py. Datoteka določi:
#   LETO, ROK, DATUM
#   RIC = {1: url, 2: url, 3: url, "ocenjevanje": url}   (do leta 2023 le 1 in 2)
#   VIRI = {"naslov besedila": ("vir", "kratek opis")}    izhodiščnih besedil ne objavljamo (avtorske pravice)
#   BRANJE = [N(...), ...]        izpitna pola 1: bralno razumevanje
#   POSLUSANJE = [N(...), ...]    od leta 2024 izpitna pola 2: slušno razumevanje (posnetkov RIC ne objavlja)
#   PISANJE = [PIS("A", ...), PIS("B", ...)]   pisno sporočanje (od 2024 pola 3, prej pola 2)
#
#   N(vrsta, naslov, navodilo, postavke, primer=None, deli=None, uvod="")
#     vrsta: tf (pravilno/napačno), def (beseda za definicijo), sa (kratki odgovori), mc (izbirni tip),
#            match (povezovanje), gaps (dopolnjevanje z deli povedi), order (urejanje), gf (ena beseda v vrzel),
#            lsa / lgf / ltf / lmc (enako pri poslušanju)
#     postavke: (vprašanje, odgovor, razlaga); pri mc (vprašanje, [A, B, C, D], črka, razlaga)
#     primer: (vprašanje, odgovor); deli: {črka: besedilo} (deli povedi, odstavki, govorci)
#   PIS(del_, oblika, besedilo, alineje, besede, tocke, rezultat, koraki, primer, slika=None)
# Postavke so oštevilčene zaporedno po vsej poli (kot v uradni poli).
import glob
import html
import importlib.util
import json
import os
import re
import runpy
import sys

TU = os.path.dirname(os.path.abspath(__file__))
KOREN = os.path.join(TU, "..", "..", "..", "..")
IZHOD = os.path.join(KOREN, "api", "data", "uradne", "poklicna_anglescina.json")
_spec = importlib.util.spec_from_file_location("anglescina_vadba", os.path.join(TU, "..", "..", "anglescina", "gradi.py"))
ag = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ag)
vodniki = ag.vodniki
oblikuj = ag.oblikuj

SLUG = "poklicna_anglescina"
sys.path.insert(0, os.path.join(KOREN, "tools", "poklicna"))
from snovi import SNOVI  # noqa: E402

NASLOVI_SNOVI = {slug: naslov for _, slug, naslov, _ in SNOVI[SLUG]}
SKLOP_SNOVI = {slug: s for s, slug, _, _ in SNOVI[SLUG]}
VIR = ("Prava pola poklicne mature ({opis}). Avtor nalog je Državni izpitni center (RIC), ki ima nanje vse avtorske pravice; "
       "objavljeno z dovoljenjem RIC. Rešitve so po uradnih navodilih za ocenjevanje, razlage so delo Učilnica.com.")
ROK_RED = {"predmaturitetni": -1, "spomladanski": 0, "jesenski": 1, "zimski": 2}

IMENA = {"tf": "Pravilno/Napačno", "def": "Iskanje besed", "sa": "Kratki odgovori", "mc": "Izbirni tip", "match": "Povezovanje",
         "gaps": "Dopolnjevanje", "order": "Urejanje", "gf": "Dopolnjevanje",
         "lsa": "Kratki odgovori", "lgf": "Dopolnjevanje", "ltf": "Pravilno/Napačno", "lmc": "Izbirni tip"}
TOCNO = {"tf", "mc", "match", "gaps", "order", "ltf", "lmc"}
STRATEGIJE = {
    "tf": ["Najprej preberi vse trditve in podčrtaj ključne besede (imena, letnice, števila).",
           "V besedilu poišči mesto, ki govori o isti stvari, in primerjaj pomen, ne posameznih besed.",
           "Pazi na besede, kot so only, always, first, still, definitive: ena sama beseda lahko trditev naredi napačno."],
    "def": ["Definicija pove besedno vrsto: »putting on« zahteva obliko na -ing, »signals« množino, »relaxed« pridevnik.",
            "Išči samo v označenem odstavku in besedo prepiši natančno tako, kot je v besedilu.",
            "Napiši eno samo besedo; daljši odgovor je 0 točk."],
    "sa": ["Vprašanja si sledijo v istem vrstnem redu kot besedilo.",
           "Odgovori kratko (nekaj besed), lahko z besedami iz besedila; slovnične napake se ne štejejo, če je pomen jasen.",
           "Napiši en odgovor: če dodaš še napačnega, dobiš 0 točk."],
    "mc": ["Preberi vprašanje in poišči ustrezno mesto v besedilu, šele nato preberi možnosti.",
           "Izloči možnosti, ki jih besedilo ne omenja ali jim nasprotuje.",
           "Pravilna možnost pove isto kot besedilo, a običajno z drugimi besedami."],
    "match": ["Preberi trditve in v vsaki podčrtaj ključno idejo.",
              "Odstavek ali govorec lahko ustreza več trditvam; ne izločaj ga, ko ga enkrat uporabiš.",
              "Odloči se po pomenu celega odstavka, ne po eni skupni besedi."],
    "gaps": ["Preberi besedilo pred vrzeljo in za njo: del mora slovnično in pomensko nadaljevati poved.",
             "Pazi na veznike, zaimke in glagolske oblike, ki povežejo del z besedilom.",
             "Vsak del uporabiš enkrat; odvečni deli ne sodijo nikamor."],
    "order": ["Najprej poišči začetek in konec besedila.",
              "Odstavke povezujejo časovni potek, zaimki (he, this, that) in besede, kot so later, finally, then.",
              "Preveri, ali se zgodba v izbranem vrstnem redu smiselno bere."],
    "gf": ["V vsako vrzel zapiši eno besedo, ki se ujema po pomenu in slovnici.",
           "Pri poslušanju je beseda iz posnetka; pazi na pravilen zapis in obliko (ednina, množina, besedna vrsta)."],
    "lsa": ["Pred poslušanjem preberi vprašanja in ugani, kakšen podatek iščeš (kraj, število, razlog).",
            "Vprašanja si sledijo v istem vrstnem redu kot posnetek; pri prvem poslušanju zapiši ključne besede, pri drugem preveri.",
            "Odgovori kratko; slovnične napake se ne štejejo, če je pomen jasen."],
    "ltf": ["Pred poslušanjem preberi trditve.", "Odloči se po pomenu, ne po posameznih besedah, ki jih slišiš."],
    "lmc": ["Pred poslušanjem preberi vprašanja in možnosti.", "Izloči možnosti, ki jih posnetek ne podpira."],
}
STRATEGIJE["lgf"] = STRATEGIJE["gf"]

_trenutno = {}


def N(vrsta, naslov, navodilo, postavke, primer=None, deli=None, uvod=""):
    return {"vrsta": vrsta, "naslov": naslov, "navodilo": navodilo, "postavke": postavke, "primer": primer, "deli": deli, "uvod": uvod}


def PIS(del_, oblika, besedilo, alineje, besede, tocke, rezultat, koraki, primer, slika=None):
    return {"vrsta": "pis", "del": del_, "oblika": oblika, "besedilo": besedilo, "alineje": alineje, "besede": besede,
            "tocke": tocke, "rezultat": rezultat, "koraki": koraki, "primer": primer, "slika": slika}


def _snov(p):
    return f"/views/{SLUG}/snov/{p}/{p}_razlaga.html"


def _besedilo(naslov):
    vir = _trenutno["viri"].get(naslov)
    assert vir, f"{_trenutno['pot']}: ni podatkov o besedilu {naslov!r} (VIRI)"
    pdf = _trenutno["pdf"]
    pov = f' <a href="{pdf}" target="_blank" rel="noopener">Odpri uradno polo RIC (PDF)</a>.' if pdf else ""
    return ('<div class="ang-besedilo ang-besedilo-ric">'
            f'<h4 class="ang-naslov">{oblikuj(naslov)}</h4>'
            f'<p class="ang-vir">{oblikuj(vir[0])}</p>'
            f'<p lang="sl">{oblikuj(vir[1])}</p>'
            '<p lang="sl">Izhodiščno besedilo ima svojega avtorja, zato ga tu ne objavljamo. Preberi ga v uradni poli in '
            f'nalogo reši tam; spodaj so postavke, rešitve in razlage.{pov}</p></div>')


def _posnetek(n):
    return (f'<p class="ang-navodilo">{oblikuj(n["uvod"])}</p>'
            '<p class="ang-posnetek-opis" lang="sl">Posnetka RIC ne objavlja, zato ga tu ni. Postavke lahko preletiš in '
            'preveriš rešitve; za vajo slušnega razumevanja uporabi vadbene pole.</p>'
            f'<h4 class="ang-naslov">{oblikuj(n["naslov"])}</h4>')


def _vrzeli(q):
    """__9__ in ___ v vprašanju izrišemo kot vrzel (oblikuj bi __…__ podčrtal)."""
    q = re.sub(r"__(\d+)__", r"(\1) ……", q or "")
    return re.sub(r"(\(\d+\) )?_{3,}", lambda m: (m.group(1) or "") + "……", q)


def _moznosti(m):
    return "".join(f'<span class="ang-moznost"><b>{c}</b> {oblikuj(t)}</span>' for c, t in zip("ABCD", m))


def naloga(n, st, zacetek):
    v = n["vrsta"]
    poslusanje = v.startswith("l")
    zgoraj = [_posnetek(n) if poslusanje else _besedilo(n["naslov"])]
    zgoraj.append(f'<p class="ang-navodilo"><strong>{oblikuj(n["navodilo"])}</strong></p>')
    if n["deli"]:
        li = "".join(f'<li><span class="ang-crka">{c}</span><span>{oblikuj(t)}</span></li>' for c, t in n["deli"].items())
        zgoraj.append(f'<ol class="ang-deli">{li}</ol>')
    li, odgovori, razlage = [], [], []
    if n["primer"]:
        q, o = n["primer"]
        q = _vrzeli(q)
        li.append(f'<li class="ang-primer"><span class="ang-st">0.</span><span>{oblikuj(q)}'
                  f'{"<br>" if q else ""}<em class="ang-primer-odg">{oblikuj(o)}</em></span></li>')
    for i, p in enumerate(n["postavke"]):
        st_ = zacetek + i
        if v in ("mc", "lmc"):
            q, m, o, r = p
            q = _vrzeli(q)
            telo = f"{oblikuj(q)}<br>{_moznosti(m)}"
        else:
            q, o, r = p
            q = _vrzeli(q)
            telo = oblikuj(q) + (' <span class="ang-tf">T / F</span>' if v in ("tf", "ltf") else "")
        li.append(f'<li><span class="ang-st">{st_}.</span><span>{telo}</span></li>')
        odgovori.append(o)
        razlage.append(r)
    zgoraj.append(f'<ol class="ang-vprasanja{" ang-mc" if v in ("mc", "lmc") else ""}">{"".join(li)}</ol>')
    stevilke = range(zacetek, zacetek + len(odgovori))
    rokopis = "".join(f'<div class="rk-korak"><div class="rk-v">{s}. <span class="rk-odg">{oblikuj(o)}</span></div>'
                      f'<div class="rk-kom">{oblikuj(r)}</div></div>' for s, o, r in zip(stevilke, odgovori, razlage))
    strategija = ('<div class="mn-zakaj"><h5>Kako rešiš to nalogo in zakaj so rešitve take</h5><ul>'
                  + "".join(f"<li>{oblikuj(a)}</li>" for a in STRATEGIJE[v]) + "</ul>"
                  "<p>Spodaj je pri vsaki postavki rešitev po navodilih RIC in razlaga, kje v besedilu ali posnetku je odgovor.</p></div>")
    poglavje = "slusno_razumevanje_pm" if poslusanje else "bralno_razumevanje_pm"
    poglavja = [poglavje] + (["besedisce_pm"] if v in ("def", "gf", "lgf") else [])
    izid = {
        "oznaka": f"{st}. naloga: {IMENA[v]}" if not poslusanje else f"Del {'AB'[st - 1]}: {IMENA[v]}",
        "poglavje": poglavja, "snov": _snov(poglavje), "snovNaslov": NASLOVI_SNOVI[poglavje],
        "tocke": len(odgovori),
        "besedilo": "".join(zgoraj),
        "rezultat": "<br>".join(f"<strong>{s}.</strong> {oblikuj(o)}" for s, o in zip(stevilke, odgovori)),
        "razlaga": strategija + '<div class="rokopis">' + rokopis + "</div>",
    }
    if v in TOCNO:
        izid["preverjanje"] = "tocno"
    return izid


VODNIKI = {r"e-mail|elektronsk|e-sporočil": ("E-mail", "Kako napišeš e-sporočilo"), r"\bpism": ("Letter", "Kako napišeš pismo"),
           r"\bčlan": ("Article", "Kako napišeš članek"), r"^poročil|\bporočil": ("Report", "Kako napišeš poročilo")}


def pisanje(n):
    poglavje = "krajsi_sestavek_pm" if n["del"] == "A" else "daljsi_sestavek_pm"
    b = [f'<p class="pola-naslov-naloge"><strong>{oblikuj(n["oblika"])}</strong></p>', ag.odstavki(n["besedilo"])]
    if n["alineje"]:
        b.append("<ul>" + "".join(f"<li>{oblikuj(a)}</li>" for a in n["alineje"]) + "</ul>")
    if n["slika"]:
        b.append(f'<p class="ang-vir" lang="sl"><em>Slika v uradni poli:</em> {oblikuj(n["slika"])}</p>')
    zahteve = [f'{n["oblika"]} ({n["besede"]} besed)'] + [a.strip(" ,.−-") for a in n["alineje"]]
    razlaga = [ag.kontrolni_seznam_ang(zahteve)]
    vod = next((VODNIKI[k] for k in VODNIKI if re.search(k, n["oblika"].lower())), None)
    if vod:
        razlaga.append(ag.vodnik_html(vod[1], vodniki.VODNIKI_PISANJE[vod[0]], odprt=False))
    razlaga.append(ag.vodnik_html("Ocenjevanje in postopek pisanja", vodniki.PISANJE_SKUPNO, odprt=False))
    razlaga += ['<h5 class="pis-podnaslov">Načrt po korakih</h5>', ag.rokopis(n["koraki"])]
    if n["primer"]:
        razlaga.append(ag.primer_html(n["primer"], *ag.razpon(n["besede"])))
    return {
        "oznaka": f'{n["del"]}) {n["oblika"]} ({n["besede"]} besed)',
        "poglavje": [poglavje], "snov": _snov(poglavje), "snovNaslov": NASLOVI_SNOVI[poglavje],
        "tocke": n["tocke"], "tip": "esej",
        "besedilo": "".join(b), "rezultat": oblikuj(n["rezultat"]), "razlaga": "".join(razlaga),
    }


def zgradi(pot):
    ns = runpy.run_path(pot, init_globals={"N": N, "PIS": PIS})
    leto, rok, datum, ric = ns["LETO"], ns["ROK"], ns["DATUM"], ns["RIC"]
    _trenutno.update(pot=pot, viri=ns.get("VIRI", {}))
    nova = "POSLUSANJE" in ns
    ime_roka = "predmaturitetni preizkus" if rok == "predmaturitetni" else f"{rok} rok"
    skupno = {"predmet": SLUG, "raven": "enotna", "leto": leto, "rok": rok, "izvedba": 1, "datum": datum,
              "ocenjevanje": ric.get("ocenjevanje")}
    pole = []

    def dodaj(st, naslov, navodilo, deli, naloge, opomba=""):
        pole.append({"id": f"ric-{SLUG}-{leto}-{rok}-{st}", **skupno, "stevilka": st, "pdf": ric.get(st),
                     "naslov": f"Angleščina, poklicna matura, {ime_roka} {leto}, izpitna pola {st}: {naslov}",
                     "navodilo": navodilo, "vir": VIR.format(opis=f"angleščina, {ime_roka} {leto}, izpitna pola {st}") + opomba,
                     "deli": deli, "naloge": naloge})

    _trenutno["pdf"] = ric.get(1)
    naloge, st = [], 1
    for i, n in enumerate(ns["BRANJE"], 1):
        naloge.append({"id": f"A{i}", **naloga(n, i, st)})
        st += naloge[-1]["tocke"]
    t = st - 1
    assert t == (25 if nova else 30), f"{pot}: bralno razumevanje ima {t} točk"
    cas = "50 minut" if nova else "60 minut"
    dodaj(1, "bralno razumevanje", f"{cas}, {t} točk. {len(naloge)} naloge, vsaka pravilna rešitev je vredna 1 točko. Dovoljena sta enojezični in dvojezični slovar.",
          {"A": "BRALNO RAZUMEVANJE"}, naloge, " Izhodiščnih besedil ne objavljamo; so v uradni poli.")
    if nova:
        _trenutno["pdf"] = ric.get(2)
        naloge, st = [], 1
        for i, n in enumerate(ns["POSLUSANJE"], 1):
            naloge.append({"id": f"{'AB'[i - 1]}1", **naloga(n, i, st)})
            st += naloge[-1]["tocke"]
        assert st - 1 == 15, f"{pot}: slušno razumevanje ima {st - 1} točk"
        dodaj(2, "slušno razumevanje", "Do 20 minut, 15 točk. Dva posnetka, vsakega poslušaš dvakrat.",
              {"A": "DEL A", "B": "DEL B"}, naloge, " Posnetkov RIC ne objavlja.")
    pis = [{"id": f"{n['del']}1", **pisanje(n)} for n in ns["PISANJE"]]
    assert [n["tocke"] for n in pis] == [10, 20], f"{pot}: pisanje"
    sp = pis[0]["oznaka"].split("(")[-1].rstrip(")"), pis[1]["oznaka"].split("(")[-1].rstrip(")")
    dodaj(3 if nova else 2, "pisno sporočanje",
          f"{'50 minut (15 + 35)' if nova else '60 minut (20 + 40)'}, 30 točk. A) krajši pisni sestavek ({sp[0]}, 10 točk), "
          f"B) daljši pisni sestavek ({sp[1]}, 20 točk). Dovoljena sta enojezični in dvojezični slovar.",
          {"A": "A) KRAJŠI PISNI SESTAVEK", "B": "B) DALJŠI PISNI SESTAVEK"}, pis)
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
