# python3 tools/matura/uradne/filozofija/gradi.py [r2025_spomladanski.py ...]
# Prave pole RIC iz filozofije (splošna matura, šifra 531) z navodili za ocenjevanje → api/data/uradne/filozofija.json
#
# Zgradba pisnega izpita: ena pola je komentar besedila (izmed 4 odlomkov – v starejših rokih 5 do 7 – kandidat izbere
# enega in napiše razlagalni esej, najmanj 600 besed, 22 točk), druga je filozofski esej (izmed 15 naslovov iz petih
# tematskih sklopov izbere enega, najmanj 600 besed, 22 točk). Do leta 2011 je bil esej v poli 1, komentar v poli 2.
#
# Vsak rok je v svoji datoteki r<leto>_<rok>[_2].py z LETO, ROK, (IZVEDBA), DATUM, RIC = {"pola1", "pola2",
# "ocenjevanje"}, ESEJ_POLA (1 ali 2), NAVODILO_ESEJ, NAVODILO_KOMENTAR ter
#   KOMENTARJI = [K([poglavja], "avtor", "delo", "odlomek in navodila", "navodila RIC za ocenjevanje"), ...]
#   ESEJI = [E([poglavja], "tematski sklop", "naslov eseja", "navodila RIC za ocenjevanje"), ...]   15 naslovov
# Besedila so prepisana z uradnih pol, navodila za ocenjevanje so RIC-ova; načrt reševanja je naš.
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
IZHOD = os.path.join(KOREN, "api", "data", "uradne", "filozofija.json")
ROK_RED = {"predmaturitetni": -1, "spomladanski": 0, "jesenski": 1}

_spec = importlib.util.spec_from_file_location("fizika_gradi_fil", os.path.join(MATURA, "fizika", "gradi.py"))
g = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(g)
g.PRAVILA = {}

VIR = ("Prava pola splošne mature ({opis}). Avtor nalog je Državni izpitni center (RIC), ki ima nanje vse avtorske "
       "pravice; objavljeno z dovoljenjem RIC. Odlomki so navedeni z viri iz uradne pole. Navodila za ocenjevanje so "
       "RIC-ova, načrt reševanja je delo Učilnica.com.")

NAVODILO_K = ("90 minut. Izmed {n} odlomkov izberi enega in napiši komentar v obliki razlagalnega eseja, dolg najmanj "
              "600 besed (22 točk). Pri vsakem odlomku so navodila RIC za ocenjevanje in naš načrt komentarja.")
NAVODILO_E = ("90 minut. Izmed 15 naslovov izberi enega in napiši filozofski esej, dolg najmanj 600 besed (22 točk). "
              "Pri vsakem naslovu so navodila RIC za ocenjevanje in naš načrt eseja.")

SHEMA_K = [
    ("0–10", "odgovor ne zadošča: nerelevanten, fragmentaren, kandidat dela ne pozna ali pozna le drobce"),
    ("11–13", "zadostno: esejistični tip, a problem odlomka razume površno, na vprašanja iz navodil odgovori le deloma"),
    ("14–16", "dobro, a omejeno: dobra zgradba, odgovori na podvprašanja, delo pozna, a analizo pojmov nadomešča povzemanje"),
    ("17–19", "prav dobro: obširni odgovori, jasna razlaga in argumentacija, temeljni pojmi so opredeljeni"),
    ("20–22", "odlično: koherentna izpeljava, analiza pojmov in pojmovna mreža, pregled nad celim delom, dialog z avtorjem"),
]
SHEMA_E = [
    ("0–10", "odgovor ne zadošča: fragmentaren, zdravorazumski, brez poznavanja filozofske problematike"),
    ("11–13", "zadostno: esejistična zgradba, a problem razume poenostavljeno, pojmov ne analizira, argumentacija je skromna"),
    ("14–16", "dobro, a omejeno: najmanj 600 besed, dobra zgradba, več pogledov na problem, a pojmi so uporabljeni kot samoumevni"),
    ("17–19", "prav dobro: problem dobro razume, analiza pojmov in argumentacija prevladujeta nad povzemanjem"),
    ("20–22", "odlično: poglobljena analiza pojmov, koherentna argumentacija s protiargumenti, jasen uvod in sklep"),
]

FILOZOFI = ("Tales Anaksimander Anaksimen Heraklit Parmenid Zenon Demokrit Pitagora Protagora Sokrat Platon Aristotel "
            "Epikur Epiktet Seneka Plotin Avguštin Anzelm Tomaž Akvinski Ockham Spinoza Leibniz Descartes Locke Berkeley "
            "Hume Hobbes Rousseau Montesquieu Voltaire Kant Fichte Schelling Hegel Feuerbach Marx Engels Kierkegaard "
            "Schopenhauer Nietzsche Mill Bentham Comte Husserl Heidegger Sartre Camus Beauvoir Wittgenstein Russell Frege "
            "Moore Popper Kuhn Feyerabend Carnap Quine Rawls Nozick Habermas Adorno Horkheimer Arendt Foucault Derrida "
            "Levinas Ricoeur Gadamer Dewey James Peirce Rorty Pascal Machiavelli More Bacon Galilei Spinozo Sandel Taylor "
            "MacIntyre Singer Nagel Searle Dennett Moore Ayer Lyotard Baudrillard Freud Lacan Žižek Kripke Putnam "
            "Plantinga Paley Swinburne Mackie Leibnizov Hayek Smith Pirron Sekst Gettier Rawlsov Ross Hare Scheler "
            "Bergson Weil Jaspers Buber Otto Eliade Durkheim Weber").split()


def _t(s):
    return g.oblikuj(html.escape(s.replace("\uf0bf", "•"), quote=False))


def K(poglavja, avtor, delo, besedilo, kljuc):
    return {"poglavja": poglavja, "avtor": avtor, "delo": delo, "b": besedilo, "kljuc": kljuc}


def E(poglavja, sklop, naslov, kljuc):
    return {"poglavja": poglavja, "sklop": sklop, "b": naslov, "kljuc": kljuc}


def _odstavki(besedilo, citat=False):
    out = []
    for o in besedilo.split("\n"):
        o = o.strip()
        if not o:
            continue
        if re.match(r"^NAVODIL[AO] ZA PISANJE KOMENTARJA", o):
            o = re.sub(r"^(NAVODIL[AO] ZA PISANJE KOMENTARJA( BESEDILA)?)\s*", "", o)
            out.append('<p class="pola-vprasanje"><strong>Navodila za pisanje komentarja</strong></p>')
            if o:
                out.append(f"<p>{_t(o)}</p>")
        elif o.startswith("(Vir") or re.match(r"^\(\d", o):
            out.append(f'<p class="so-vir-izvor">{_t(o)}</p>')
        elif o.startswith("Prevod "):
            out.append(f"<p><em>{_t(o)}</em></p>")
        elif o.startswith("–") or o.startswith("- "):
            out.append(f'<p class="pola-vprasanje">{_t(o)}</p>')
        else:
            out.append(f"<p>{_t(o)}</p>")
    return "".join(out)


def _besedilo_komentarja(b):
    """odlomek(-e) v citat, navodila za pisanje kot vprašanja"""
    deli, cur, v_navodilih = [], [], False
    for o in b.split("\n"):
        jeNav = bool(re.match(r"^NAVODIL[AO] ZA PISANJE KOMENTARJA", o.strip()))
        if jeNav or (v_navodilih and o.startswith("Prevod ")):
            if cur:
                deli.append(("nav" if v_navodilih else "odl", cur))
            cur, v_navodilih = [o], jeNav
            continue
        cur.append(o)
    if cur:
        deli.append(("nav" if v_navodilih else "odl", cur))
    html_ = []
    for vrsta, vr in deli:
        if vrsta == "odl":
            html_.append('<blockquote class="so-vir">' + _odstavki("\n".join(vr)) + "</blockquote>")
        else:
            html_.append(_odstavki("\n".join(vr)))
    return "".join(html_)


def _vprasanja(b):
    vr = b.split("\n")
    prevodi = [i for i, o in enumerate(vr) if o.startswith("Prevod ")]
    if len(prevodi) > 1:
        vr = vr[:prevodi[1]]
    vpr = [o.strip("–- ").strip() for o in vr if o.strip().startswith("–")]
    seen = []
    for v in vpr:
        if v not in seen:
            seen.append(v)
    return seen


def _filozofi(kljuc):
    najdeni = []
    for w in re.findall(r"\b[A-ZČŠŽ][a-zčšžé]+", kljuc):
        osn = re.sub(r"(ov[aeiou]?|ev[aeiou]?|in[aeiou]?|em|om|u|a|e|i)$", "", w)
        for f in FILOZOFI:
            if w == f or (len(osn) >= 4 and f.startswith(osn) and abs(len(f) - len(osn)) <= 2):
                if f not in najdeni:
                    najdeni.append(f)
    return najdeni


def _korak_naslov(t):
    return f'<div class="rk-korak rk-naslov"><div class="rk-v">{t}</div></div>'


def _kljuc_html(kljuc):
    return _t(kljuc) if kljuc else ("RIC za ta naslov ni objavil posebnih vsebinskih navodil (ali jih v uradnem "
                                    "dokumentu ni), zato velja splošna ocenjevalna shema.")


def komentar(st, n, poglavja, ime):
    naslov = f"{n['avtor']}: {n['delo']}"
    besedilo = f'<p class="pola-naslov-naloge"><strong>{st}. {_t(naslov)}</strong></p>' + _besedilo_komentarja(n["b"])
    vpr = _vprasanja(n["b"])
    koraki = [_korak_naslov("Kaj pričakujejo ocenjevalci (navodila RIC)"),
              f'<div class="rk-korak"><div class="rk-v"><span class="rk-odg">{_kljuc_html(n["kljuc"])}</span></div><div class="rk-kom"></div></div>',
              _korak_naslov("Načrt komentarja")]
    plan = [f"Uvod: umesti odlomek v delo {n['delo']} ({n['avtor']}) – iz katerega dela knjige je in kateri problem odpira. "
            "Odlomka ne obnavljaj."]
    if vpr:
        plan.append("Jedro: odgovori na vsa vprašanja iz navodil, vsakemu nameni svoj odstavek: " +
                    " ".join(f"({i}) {v}" for i, v in enumerate(vpr, 1)))
    else:
        plan.append("Jedro: razloži problem, ki ga obravnava odlomek, in avtorjevo rešitev; poudarjene pojme natančno "
                    "opredeli in jih poveži s pojmovno mrežo celotnega dela.")
    plan.append("Kontekst: poveži odlomek z drugimi deli knjige (glej navodila RIC zgoraj), uporabi avtorjeve pojme.")
    plan.append("Sklep: kratko oceni avtorjevo stališče in, če zmoreš, vstopi z njim v dialog (ugovor, primerjava z "
                "drugim filozofom). Najmanj 600 besed.")
    koraki += [f'<div class="rk-kom rk-sam">{_t(x)}</div>' for x in plan]
    koraki.append(_korak_naslov("Točkovanje (splošna shema RIC, 0–22 točk)"))
    koraki.append('<div class="rk-kom rk-sam">' + "<br>".join(f"{t} točk – {o}" for t, o in SHEMA_K) + "</div>")
    return {"id": str(st), "oznaka": f"Odlomek {st}", "tip": "esej", "poglavje": poglavja, "tocke": 22,
            "besedilo": besedilo, "rezultat": _kljuc_html(n["kljuc"]),
            "razlaga": '<div class="rokopis">' + "".join(koraki) + "</div>"}


def esej(st, n, poglavja, ime):
    besedilo = (f'<p class="pola-naslov-naloge"><strong>{_t(n["sklop"])}</strong></p>' if n["sklop"] else "") + \
        f'<p class="pola-vprasanje"><strong>{st}.</strong> {_t(n["b"])}</p>'
    fil = _filozofi(n["kljuc"])
    trditev = re.sub(r"^Razpravljajte o trditvi:\s*", "", n["b"])
    koraki = [_korak_naslov("Kaj pričakujejo ocenjevalci (navodila RIC)"),
              f'<div class="rk-korak"><div class="rk-v"><span class="rk-odg">{_kljuc_html(n["kljuc"])}</span></div><div class="rk-kom"></div></div>',
              _korak_naslov("Načrt eseja")]
    plan = [f"Uvod: z lastnimi besedami predstavi problem, ki ga odpira trditev »{trditev}«, in napovej, katere "
            "poglede boš primerjal.",
            "Analiza pojmov: opredeli ključne pojme iz trditve in pokaži, da niso samoumevni (različni pomeni, meje rabe).",
            ("Pogledi: predstavi vsaj dva nasprotna pogleda" +
             (f"; v navodilih RIC so omenjeni {', '.join(fil)}." if fil else ", kot jih nakazujejo navodila RIC zgoraj.")),
            "Argumentacija: vsak pogled utemelji z argumenti in konkretnimi primeri, dodaj protiargumente in premisli "
            "izhodišča posameznega pogleda.",
            "Sklep: izpelji lastno, utemeljeno stališče do trditve. Najmanj 600 besed."]
    koraki += [f'<div class="rk-kom rk-sam">{_t(x)}</div>' for x in plan]
    koraki.append(_korak_naslov("Točkovanje (splošna shema RIC, 0–22 točk)"))
    koraki.append('<div class="rk-kom rk-sam">' + "<br>".join(f"{t} točk – {o}" for t, o in SHEMA_E) + "</div>")
    return {"id": str(st), "oznaka": f"Esej {st}", "tip": "esej", "poglavje": poglavja, "tocke": 22,
            "besedilo": besedilo, "rezultat": _kljuc_html(n["kljuc"]),
            "razlaga": '<div class="rokopis">' + "".join(koraki) + "</div>"}


def _preveri(p, poglavja, kje):
    assert p, f"{kje}: brez poglavja"
    for x in p:
        assert x in poglavja, f"{kje}: neznano poglavje {x}"
    return p


def zgradi(pot, poglavja):
    ns = runpy.run_path(pot, init_globals={"K": K, "E": E})
    leto, rok, datum, ric = ns["LETO"], ns["ROK"], ns["DATUM"], ns["RIC"]
    izvedba = ns.get("IZVEDBA", 1)
    pripona = "" if izvedba == 1 else f"-{izvedba}"
    ime = os.path.basename(pot)
    assert len(ns["ESEJI"]) == 15 and 3 <= len(ns["KOMENTARJI"]) <= 8, ime
    opis_roka = f"{rok} rok {leto}" + (f", {izvedba}. izpitni dan" if izvedba > 1 else "")
    nk = [komentar(i, n, _preveri(n["poglavja"], poglavja, f"{ime} odlomek {i}"), ime)
          for i, n in enumerate(ns["KOMENTARJI"], 1)]
    ne = [esej(i, n, _preveri(n["poglavja"], poglavja, f"{ime} esej {i}"), ime) for i, n in enumerate(ns["ESEJI"], 1)]
    ep = ns["ESEJ_POLA"]
    pole = []
    for st in (1, 2):
        je_esej = st == ep
        naloge = ne if je_esej else nk
        navodilo = NAVODILO_E if je_esej else NAVODILO_K.format(n=len(nk))
        pole.append({
            "id": f"ric-filozofija-{leto}-{rok}{pripona}-{st}", "predmet": "filozofija", "raven": "enotna",
            "leto": leto, "rok": rok, "izvedba": izvedba, "stevilka": st, "datum": datum, "pdf": ric[f"pola{st}"],
            "ocenjevanje": ric["ocenjevanje"],
            "naslov": f"Filozofija, {opis_roka}, izpitna pola {st} ({'esej' if je_esej else 'komentar besedila'})",
            "navodilo": navodilo, "vir": VIR.format(opis=f"filozofija, {opis_roka}, izpitna pola {st}"),
            "naloge": naloge,
        })
    return pole


if __name__ == "__main__":
    with open(os.path.join(KOREN, "api", "data", "snovi.json"), encoding="utf-8") as f:
        poglavja = {s["slug"] for s in json.load(f) if s["predmet"] == "filozofija"}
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
