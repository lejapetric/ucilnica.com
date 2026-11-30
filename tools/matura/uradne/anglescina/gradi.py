# python3 tools/matura/uradne/anglescina/gradi.py
# Prave pole RIC iz angleščine (splošna matura, osnovna in višja raven) z rešitvami in razlagami
# → api/data/uradne/anglescina.json
#
# Vsak izpitni dan je v svoji datoteki r<leto>_<rok>[_<izvedba>].py. Gradniki (SA, SC, MC, MATCH, GAPS, GF, REC, TF,
# LSC, LNOTE, PIS, ESEJ, LIT) in izris so isti kot pri vadbenih polah (tools/matura/anglescina/gradi.py), le da
# izhodiščnih besedil in posnetkov ne objavljamo:
#   - bralna besedila in besedila pri rabi jezika imajo svoje avtorje, zato namesto besedila podamo VIRI[naslov]
#     (vir, opis, strani) in povezavo na uradno polo; besedilo naloge je None,
#   - pri GF in GAPS se število vrzeli preveri iz odgovorov (vrzeli = len(odgovori) - 1 pri GF),
#   - posnetkov RIC ne objavlja, zato REC(naslov, uvod, None) in pri postavkah le rešitve po navodilih RIC.
# Datoteka določi:
#   LETO, ROK, IZVEDBA (privzeto 1), DATUM
#   RIC = {"OR": {1: url, 2: url, 3: url}, "VR": {1: url, 2: url, 3: url}, "ocenjevanje": url}
#   VIRI = {"naslov naloge": ("vir", "kratek opis")}       podatki o izhodiščnih besedilih
#   OR = {1: [...], 2: [...], 3: [...]}, VR = {...}        naloge (kot pri vadbenih polah)
#   TOCKE = {("OR", 1): 50, ("VR", 1): 50, ...}           neobvezno, za preverjanje vsot
#   CAS = {("OR", 1): "80 minut (40 + 40)", ...}          neobvezno, čas reševanja starejših pol
#   DELI = {("OR", 3): {"A": "A) VODENI SPIS"}, ...}      neobvezno, naslovi delov starejših pol
#   Pri pisanju (pola 3) lahko naloga nosi "tocke", npr. {**PIS(...), "tocke": 17}.
#   TFNG(naslov, postavke, primer): bralna naloga TRUE / FALSE / NOT GIVEN (pole 2008 in starejše); postavka
#   (trditev, "T" | "F" | "NG", razlaga), primer (trditev, odgovor).
import glob
import html
import importlib.util
import json
import os

TU = os.path.dirname(os.path.abspath(__file__))
KOREN = os.path.join(TU, "..", "..", "..", "..")
IZHOD = os.path.join(KOREN, "api", "data", "uradne", "anglescina.json")
_spec = importlib.util.spec_from_file_location("anglescina_vadba", os.path.join(TU, "..", "..", "anglescina", "gradi.py"))
ag = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ag)

VIR = ("Prava pola splošne mature ({opis}). Avtor nalog je Državni izpitni center (RIC), ki ima nanje vse avtorske "
       "pravice; objavljeno z dovoljenjem RIC. Rešitve so po uradnih navodilih za ocenjevanje, razlage so delo "
       "Učilnica.com.")
NASLOVI_POL = {1: "bralno razumevanje ter poznavanje in raba jezika", 2: "slušno razumevanje", 3: "pisno sporočanje"}
RAVNI = {"OR": "osnovna", "VR": "visja"}
ROK_RED = {"spomladanski": 0, "jesenski": 1}

_trenutno = {}


def TFNG(naslov, postavke, primer):
    """Bralno razumevanje TRUE / FALSE / NOT GIVEN (starejše pole); izrisano kot izbirni tip s tremi možnostmi."""
    moz = ["TRUE", "FALSE", "NOT GIVEN"]
    polno = {"T": "TRUE", "F": "FALSE", "NG": "NOT GIVEN"}
    return {**ag.MC(naslov, None, [(q, moz, polno[o], r) for q, o, r in postavke], (primer[0], moz, polno[primer[1]])),
            "tfng": True}


def _besedilo(naslov, _besedilo_):
    """Namesto besedila: podatki o viru in povezava na uradno polo."""
    vir = _trenutno["viri"].get(naslov)
    assert vir, f"{_trenutno['pot']}: ni podatkov o besedilu {naslov!r} (VIRI)"
    izvor, opis = vir[0], vir[1]
    pdf = _trenutno["pdf"]
    pov = f' <a href="{pdf}" target="_blank" rel="noopener">Odpri uradno polo RIC (PDF)</a>.' if pdf else ""
    return ('<div class="ang-besedilo ang-besedilo-ric">'
            f'<h4 class="ang-naslov">{ag.oblikuj(naslov)}</h4>'
            f'<p class="ang-vir">{ag.oblikuj(izvor)}</p>'
            f'<p lang="sl">{ag.oblikuj(opis)}</p>'
            '<p lang="sl">Izhodiščno besedilo ima svojega avtorja, zato ga tu ne objavljamo. Preberi ga v uradni poli in '
            f'nalogo reši tam; spodaj so postavke, rešitve in razlage.{pov}</p></div>')


def _posnetek(rec, _oznaka):
    return (f'<p class="ang-navodilo">{ag.oblikuj(rec["uvod"])} You will hear the recording twice. Now read the task.</p>'
            '<p class="ang-posnetek-opis" lang="sl">Posnetka RIC ne objavlja, zato ga tu ni. Postavke lahko preletiš in '
            'preveriš rešitve; za vajo slušnega razumevanja uporabi vadbene pole.</p>'
            f'<h4 class="ang-naslov">{ag.oblikuj(rec["naslov"])}</h4>')


ag.besedilo_bralno = _besedilo
ag.posnetek_html = _posnetek


def _ogrodje(n):
    """Besedilo za preverjanje števila vrzeli v izrisu vadbenih pol."""
    if n["vrsta"] in ("gf", "wf", "vb"):
        return " ".join(f"_{i}_" for i in range(len(n["odgovori"])))
    if n["vrsta"] == "gaps":
        return " ".join(f"[{i}]" for i in range(len(n["odgovori"]) + 1))
    return ""


def zgradi(pot):
    ns = __import__("runpy").run_path(pot, init_globals=dict(ag.GRADNIKI, TFNG=TFNG))
    leto, rok, izvedba, datum = ns["LETO"], ns["ROK"], ns.get("IZVEDBA", 1), ns["DATUM"]
    ric = ns["RIC"]
    _trenutno.update(pot=pot, viri=ns.get("VIRI", {}))
    pole = []
    for kljuc, raven in RAVNI.items():
        if kljuc not in ns:
            continue
        for st in (1, 2, 3):
            seznam = ns[kljuc][st]
            _trenutno["pdf"] = ric.get(kljuc, {}).get(st)
            if st == 3:
                naloge = []
                for d, n in zip("AB", seznam):
                    izid = ag.izdelaj_pisanje(n, raven)
                    if n.get("tocke"):  # starejše pole: npr. vodeni spis za 17 točk
                        izid["tocke"] = n["tocke"]
                    if d == "A" and izid["oznaka"].startswith("B)"):  # starejše pole VR: esej je v delu A
                        izid["oznaka"] = "A)" + izid["oznaka"][2:]
                    naloge.append({"id": f"{d}1", **izid})
            else:
                naloge, stevci = [], {}
                for n in seznam:
                    if n.get("besedilo") is None and "besedilo" in n:
                        n["besedilo"] = _ogrodje(n)
                    if n["vrsta"] == "match":
                        n["uvod"] = n.get("uvod") or ""
                    d = "A" if (st == 1 and n["vrsta"] in ("sa", "sc", "mc", "match", "gaps")) or (st == 2 and not naloge) else "B"
                    stevci[d] = stevci.get(d, 0) + 1
                    izid = ag.izdelaj(n, stevci[d], raven)
                    if n.get("besede") == "":  # navodilo brez omejitve števila besed
                        izid["besedilo"] = izid["besedilo"].replace(
                            " Use 1–5 words for each answer. All contracted forms with the exception of can’t count as two words.", "")
                    elif n.get("besede") == "ONE":  # starejše pole: ena beseda
                        izid["besedilo"] = izid["besedilo"].replace("Use 1–5 words for each answer.", "Use ONE word only for each gap.")
                    if n.get("tfng"):
                        izid["oznaka"] = izid["oznaka"].replace("Multiple choice questions", "True / False / Not given")
                        izid["besedilo"] = izid["besedilo"].replace(
                            "Read the text below and choose the correct answer (A, B, C or D). There is an example at the beginning (0).",
                            "Read the text below and decide whether the statements are TRUE, FALSE or NOT GIVEN. "
                            "There is an example at the beginning (0).")
                        z = izid["razlaga"]
                        a, b = z.find("<ul>") + 4, z.find("</ul>")
                        izid["razlaga"] = z[:a] + (
                            "<li><strong>Kaj zahteva naloga</strong>: za vsako trditev odločiti, ali se z besedilom ujema (TRUE), "
                            "mu nasprotuje (FALSE) ali besedilo o tem ne pove ničesar (NOT GIVEN).</li>"
                            "<li><strong>Postopek</strong>: v besedilu poišči mesto, kjer je govora o isti stvari, in primerjaj pomen, "
                            "ne posameznih besed.</li><li><strong>Zakaj je odgovor pravilen</strong>: FALSE pomeni, da besedilo trdi "
                            "nasprotno; NOT GIVEN pa, da podatka ni, čeprav se tema omenja. Ne sklepaj iz lastnega znanja.</li>") + z[b:]
                    elif n.get("besede"):  # npr. slušno razumevanje VR: 1–3 besede
                        izid["besedilo"] = izid["besedilo"].replace("Use 1–5 words", f"Use {n['besede']} words")
                    naloge.append({"id": f"{d}{stevci[d]}", **izid})
            vsota = sum(n["tocke"] for n in naloge)
            # Nalogo, ki jo je RIC iz objavljene pole odstranil zaradi avtorskih pravic, izpustimo, a jo štejemo v točke pole.
            odstranjeno = ns.get("ODSTRANJENO", {}).get((kljuc, st), [])
            vsota += sum(t for _, t in odstranjeno)
            pricakovano = ns.get("TOCKE", {}).get((kljuc, st))
            assert pricakovano is None or vsota == pricakovano, f"{pot} {kljuc} pola {st}: {vsota} točk namesto {pricakovano}"
            if st == 1:
                cas, opis = "60 minut (35 + 25)", f"Dva dela, A in B, {vsota} točk, vsaka pravilna rešitev je vredna 1 točko."
            elif st == 2:
                cas, opis = "do 20 minut", f"Dva posnetka, vsakega poslušaš dvakrat, {vsota} točk."
            else:
                cas = "90 minut"
                opis = f"Dva pisna sestavka, {vsota} točk."
            cas = ns.get("CAS", {}).get((kljuc, st), cas)  # starejše pole: drugačen čas reševanja
            opis_roka = f"{rok} rok {leto}{', ' + str(izvedba) + '. izpitni dan' if izvedba > 1 else ''}, {raven} raven"
            deli = dict(ag.DELI[st])
            if st == 3 and raven == "visja":
                deli["B"] = "B) PISNI SESTAVEK NA TEMO IZ KNJIŽEVNOSTI"
            deli.update(ns.get("DELI", {}).get((kljuc, st), {}))  # starejše pole: drugačni naslovi delov
            pole.append({
                "id": f"ric-anglescina-{raven}-{leto}-{rok}{'-' + str(izvedba) if izvedba > 1 else ''}-{st}",
                "predmet": "anglescina", "raven": raven, "leto": leto, "rok": rok, "izvedba": izvedba,
                "stevilka": st, "datum": datum,
                "naslov": f"Angleščina, {raven} raven, {rok} rok {leto}{', ' + str(izvedba) + '. dan' if izvedba > 1 else ''}, "
                          f"izpitna pola {st}: {NASLOVI_POL[st]}",
                "navodilo": f"{cas}. {opis}",
                "pdf": ric.get(kljuc, {}).get(st), "ocenjevanje": ric.get("ocenjevanje"),
                "vir": VIR.format(opis=f"{opis_roka}, izpitna pola {st}")
                       + (" Izhodiščnih besedil ne objavljamo; so v uradni poli." if st == 1 else "")
                       + (" Posnetkov RIC ne objavlja." if st == 2 else "")
                       + "".join(f" Naloge »{ime}« ({t} točk) ni v objavljeni poli, ker jo je RIC odstranil zaradi avtorskih pravic."
                                 for ime, t in odstranjeno),
                "deli": deli,
                "naloge": naloge,
            })
    return pole


def main():
    pole = []
    for pot in sorted(glob.glob(os.path.join(TU, "r*.py"))):
        pole += zgradi(pot)
    pole.sort(key=lambda p: (-p["leto"], ROK_RED[p["rok"]], p["izvedba"], p["raven"] != "osnovna", p["stevilka"]))
    podvojeni = sorted({p["id"] for p in pole if sum(q["id"] == p["id"] for q in pole) > 1})
    assert not podvojeni, f"podvojeni id-ji (manjka IZVEDBA = 2?): {podvojeni}"
    os.makedirs(os.path.dirname(IZHOD), exist_ok=True)
    with open(IZHOD, "w", encoding="utf-8") as f:
        json.dump(pole, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(f"{len(pole)} pol, {sum(len(p['naloge']) for p in pole)} nalog → {os.path.relpath(IZHOD, KOREN)}")


if __name__ == "__main__":
    main()
