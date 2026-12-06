# python3 tools/matura/uradne/nemscina/gradi.py
# Prave pole RIC iz nemščine (splošna matura, osnovna in višja raven) z rešitvami in razlagami
# → api/data/uradne/nemscina.json
#
# Vsak izpitni rok je v svoji datoteki r<leto>_<rok>.py. Kot pri angleščini izhodiščnih besedil ne objavljamo
# (imajo svoje avtorje): pri nalogi je vir, kratek opis in povezava na uradno polo. RIC pri nemščini objavlja tudi
# posnetke za slušno razumevanje, zato pri poli 2 dodamo predvajalnik s povezavo na posnetek RIC.
#
# Datoteka določi:
#   LETO, ROK, DATUM
#   RIC = {"OR": {1: url, 2: url, 3: url}, "VR": {...}, "ocenjevanje": url, "posnetek": url ali None}
#   VIRI = {"naslov besedila": ("vir", "kratek opis v slovenščini")}
#   OR = {1: {"A": [...], "B": [...]}, 2: {"A": [...], "B": [...]}, 3: [PIS(...), AUF(...)]}, VR = {...}
#   TOCKE = {("OR", 1): 43, ...}                    za preverjanje vsot
#   CAS = {("OR", 1): "80 minut", ...}             neobvezno (starejše pole)
#
# Gradniki nalog (postavka je vedno nabor, zadnji element je razlaga v slovenščini):
#   RF(naslov, postavke, primer)          richtig/falsch; postavka (trditev, "R" | "F", razlaga), primer (trditev, "R")
#   ERG(naslov, postavke, primer)         dopolnjevanje povedi; postavka (poved z ___, rešitev, razlaga)
#   FR(naslov, postavke, primer)          kratki odgovori; postavka (vprašanje, rešitev, razlaga); postavka z možnostmi
#                                         (vprašanje, [možnosti], črka, razlaga) za mešane naloge (kratki odgovori in izbirni tip)
#   MC(naslov, postavke, primer)          izbirni tip; postavka (vprašanje, [možnosti], črka, razlaga)
#   ZU(naslov, moznosti, postavke, primer)  povezovanje; moznosti {črka: besedilo}, postavka (besedilo, črka, razlaga)
#   LU(naslov, postavke, primer)          vrzeli brez danih besed; postavka (rešitev, razlaga), primer rešitev
#   WB(naslov, postavke, primer)          besedotvorje / oblike; postavka (beseda v oklepaju, rešitev, razlaga), primer (beseda, rešitev)
#   LMC(naslov, postavke, primer)         vrzeli z izbiro; postavka ([možnosti], črka, razlaga), primer ([možnosti], črka)
#   UM(naslov, postavke, primer)          preoblikovanje (2 točki); postavka (izhodiščna poved, nova poved z ___, rešitev, razlaga)
#   PIS(oblika, besedilo, alineje, besede, koraki, tocke)       pola 3A
#   AUF(navodilo, teme, besede, koraki, tocke, delo=None)       pola 3B (delo: književno delo na višji ravni)
# Vsak gradnik sprejme še navodilo="…" (nemško navodilo s pole, če se razlikuje od privzetega), poglavja=[...] in
# tocke_na=… (točke ene postavke). Rešitve z več možnostmi: "a / b". Oznake: **krepko**, //ležeče//.
import glob
import html
import json
import os
import re
import runpy

TU = os.path.dirname(os.path.abspath(__file__))
KOREN = os.path.join(TU, "..", "..", "..", "..")
IZHOD = os.path.join(KOREN, "api", "data", "uradne", "nemscina.json")

VIR = ("Prava pola splošne mature ({opis}). Avtor nalog je Državni izpitni center (RIC), ki ima nanje vse avtorske "
       "pravice; objavljeno z dovoljenjem RIC. Rešitve so po uradnih navodilih za ocenjevanje, razlage so delo "
       "Učilnica.com.")
NASLOVI_POL = {1: "bralno razumevanje ter poznavanje in raba jezika", 2: "slušno razumevanje", 3: "pisno sporočanje"}
DELI = {1: {"A": "A) BRALNO RAZUMEVANJE", "B": "B) POZNAVANJE IN RABA JEZIKA"},
        2: {"A": "TEIL A", "B": "TEIL B"},
        3: {"A": "A) PISNI SESTAVEK (V ENI OD STALNIH SPOROČANJSKIH OBLIK)", "B": "B) DALJŠI PISNI SESTAVEK"}}
RAVNI = {"OR": "osnovna", "VR": "visja"}
ROK_RED = {"spomladanski": 0, "jesenski": 1}
SNOV = "/views/nemscina/snov/{p}/{p}_razlaga.html"
NASLOVI_SNOVI = {
    "razumevanje_de": "Bralno in slušno razumevanje", "skloni_cleni_de": "Členi in skloni", "predlogi_de": "Predlogi in skloni",
    "odvisniki_de": "Zložene povedi in odvisniki", "glagolski_casi_de": "Glagoli in časi", "besedni_red_de": "Besedni red",
    "pridevniska_sklanjatev_de": "Pridevniki, zaimki in števniki", "konjunktiv_de": "Konjunktiv II in pogojni stavki",
    "trpnik_de": "Trpnik in deležniki", "besedotvorje_de": "Besedotvorje in besedišče", "pisno_sporocanje_de": "Pisno sporočanje",
}

NAVODILA = {
    "rf": "Markieren Sie in der Tabelle, ob die Behauptungen richtig (R) oder falsch (F) sind. Die richtigen Informationen finden Sie nur im Text.",
    "erg": "Ergänzen Sie sinngemäß. Die richtigen Informationen finden Sie nur im Text.",
    "fr": "Beantworten Sie kurz die Fragen. Die richtigen Informationen finden Sie nur im Text.",
    "mc": "Kreuzen Sie die richtige Antwort an. Die richtigen Informationen finden Sie nur im Text.",
    "zu": "Ordnen Sie zu. Die richtigen Informationen finden Sie nur im Text.",
    "lu": "Lesen Sie den Text und ergänzen Sie sinngemäß.",
    "wb": "Lesen Sie den Text und ergänzen Sie die Lücken, indem Sie die Wörter in Klammern sinngemäß ändern.",
    "lmc": "Lesen Sie den Text und kreuzen Sie die richtige Lösung an.",
    "um": "Formen Sie die Sätze um, ohne dass sich der Sinn ändert.",
}
NAVODILA_HOER = {
    "rf": "Hören Sie den Text und markieren Sie, ob die Behauptungen richtig (R) oder falsch (F) sind.",
    "erg": "Hören Sie den Text und ergänzen Sie sinngemäß.",
    "fr": "Hören Sie den Text und beantworten Sie kurz die Fragen.",
    "mc": "Hören Sie den Text und kreuzen Sie die richtige Antwort an.",
    "zu": "Hören Sie den Text und ordnen Sie zu.",
}
VRSTE = {
    "rf": "Richtig oder falsch", "erg": "Ergänzen", "fr": "Kurze Antworten", "mc": "Mehrfachauswahl", "zu": "Zuordnen",
    "lu": "Lückentext", "wb": "Wortbildung", "lmc": "Lückentext mit Auswahl", "um": "Umformung",
}
# Privzeta poglavja (prvo določi povezavo »Snov«)
POGLAVJA = {
    "rf": ["razumevanje_de"], "erg": ["razumevanje_de"], "fr": ["razumevanje_de"], "mc": ["razumevanje_de"], "zu": ["razumevanje_de"],
    "lu": ["skloni_cleni_de", "predlogi_de", "odvisniki_de"],
    "wb": ["besedotvorje_de", "pridevniska_sklanjatev_de", "glagolski_casi_de"],
    "lmc": ["predlogi_de", "skloni_cleni_de", "besedotvorje_de"],
    "um": ["odvisniki_de", "trpnik_de", "konjunktiv_de"],
}
TOCNO = {"rf", "mc", "zu", "lmc", "lu", "wb"}

STRATEGIJA = {
    "rf": ["**Kaj zahteva naloga**: za vsako trditev odločiti, ali se ujema z besedilom (R) ali mu nasprotuje oziroma ga popači (F).",
           "**Postopek**: v besedilu poišči mesto, kjer je govora o isti stvari, in primerjaj pomen, ne posameznih besed. Pazi na števila, "
           "zanikanja (nicht, kein, nie) in na besede, kot so »nur«, »alle«, »immer«, »schon«.",
           "**Past**: trditev pogosto uporabi besede iz besedila, a zamenja osebo, čas ali vzrok."],
    "erg": ["**Kaj zahteva naloga**: povedi dopolniti z nekaj besedami tako, da se vsebinsko ujemajo z besedilom.",
            "**Postopek**: preberi poved pred vrzeljo in za njo, ugotovi, katera beseda manjka (samostalnik, glagol, število), in jo poišči v "
            "besedilu. Pogosto je treba prilagoditi sklon ali obliko, da se poved slovnično sklene.",
            "**Ocenjevanje**: pri bralnem in slušnem razumevanju štejejo vsebinsko pravilni odgovori, tudi z manjšimi jezikovnimi napakami."],
    "fr": ["**Kaj zahteva naloga**: kratek odgovor (nekaj besed) na vprašanje; cele povedi niso potrebne.",
           "**Postopek**: podčrtaj vprašalnico (wer, wann, warum, wie, was) in poišči v besedilu mesto, ki nanjo odgovori. Pri »warum« "
           "odgovori z »weil …« ali »wegen …«.",
           "**Ocenjevanje**: odgovor je pravilen, če je vsebinsko točen; delni odgovor dobi 0 točk."],
    "mc": ["**Kaj zahteva naloga**: izbrati edino možnost, ki se vsebinsko ujema z besedilom ali posnetkom.",
           "**Postopek**: najprej preberi vprašanje in vse možnosti, nato v besedilu poišči ustrezno mesto. Izloči možnosti, ki so napačne ali "
           "jih besedilo sploh ne omenja.",
           "**Past**: napačne možnosti pogosto vsebujejo besede iz besedila, a v drugem pomenu."],
    "zu": ["**Kaj zahteva naloga**: povezati dele (naslove, povedi, osebe) z ustreznim delom besedila ali posnetka; nekatere možnosti so odveč.",
           "**Postopek**: preberi vse možnosti, nato vsak odstavek posebej in poišči ključne besede ali sopomenke. Najprej poveži gotove pare, "
           "potem preostale."],
    "lu": ["**Kaj zahteva naloga**: v vsako vrzel vpisati eno besedo, ki slovnično in pomensko ustreza (člen, predlog, veznik, zaimek, "
           "pomožni ali modalni glagol).",
           "**Postopek**: preberi celo poved, ugotovi, kaj manjka (sklon za predlogom, veznik pred odvisnikom z glagolom na koncu, člen pred "
           "samostalnikom), in preveri, ali se poved z vpisano besedo slovnično sklene.",
           "**Ocenjevanje**: pri rabi jezika mora biti rešitev zapisana popolnoma pravilno (tudi velika začetnica in umlavt)."],
    "wb": ["**Kaj zahteva naloga**: besedo v oklepaju spremeniti tako, da ustreza vrzeli (druga besedna vrsta, sklanjatev, stopnjevanje, "
           "glagolska oblika).",
           "**Postopek**: ugotovi, katera besedna vrsta manjka (pred samostalnikom pridevnik, za členom samostalnik, ob glagolu prislov), "
           "nato pa še obliko: sklon, število, končnico pridevnika ali glagolski čas.",
           "**Ocenjevanje**: zapis mora biti popolnoma pravilen, tudi končnica in velika začetnica samostalnika."],
    "lmc": ["**Kaj zahteva naloga**: za vsako vrzel izbrati možnost, ki slovnično in pomensko ustreza.",
            "**Postopek**: preberi celo poved; preveri sklon, ki ga zahteva predlog ali glagol, vezavo glagola (z ustreznim predlogom) in "
            "pomen v sobesedilu."],
    "um": ["**Kaj zahteva naloga**: poved preoblikovati tako, da se pomen ne spremeni; začetek nove povedi je dan.",
           "**Postopek**: ugotovi, katera struktura se spremeni (odvisnik namesto predložne zveze, trpnik namesto tvornika, konjunktiv, "
           "glagolsko-imenska zveza), in pazi na besedni red: v odvisniku je osebna glagolska oblika na koncu.",
           "**Ocenjevanje**: rešitev je vredna 2 točki; za eno napako se odšteje 1 točka."],
}

_trenutno = {}


def oblikuj(s):
    if s is None:
        return ""
    d = html.escape(str(s), quote=False)
    d = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", d)
    d = re.sub(r"__(.+?)__", r"<u>\1</u>", d)
    d = re.sub(r"(?<!:)//(.+?)//", r"<em>\1</em>", d)
    return d.replace("\n", "<br>")


def odstavki(s):
    return "".join(f"<p>{oblikuj(o.strip())}</p>" for o in str(s).strip().split("\n\n") if o.strip())


# ---------------------------------------------------------------- gradniki
def _n(vrsta, naslov, postavke, primer=None, navodilo=None, poglavja=None, tocke_na=1, **k):
    return {"vrsta": vrsta, "naslov": naslov, "postavke": postavke, "primer": primer, "navodilo": navodilo,
            "poglavja": poglavja, "tocke_na": tocke_na, **k}


def RF(naslov, postavke, primer=None, **k):
    return _n("rf", naslov, postavke, primer, **k)


def ERG(naslov, postavke, primer=None, **k):
    return _n("erg", naslov, postavke, primer, **k)


def FR(naslov, postavke, primer=None, **k):
    return _n("fr", naslov, postavke, primer, **k)


def MC(naslov, postavke, primer=None, **k):
    return _n("mc", naslov, postavke, primer, **k)


def ZU(naslov, moznosti, postavke, primer=None, **k):
    return _n("zu", naslov, postavke, primer, moznosti=moznosti, **k)


def LU(naslov, postavke, primer=None, **k):
    return _n("lu", naslov, postavke, primer, **k)


def WB(naslov, postavke, primer=None, **k):
    return _n("wb", naslov, postavke, primer, **k)


def LMC(naslov, postavke, primer=None, **k):
    return _n("lmc", naslov, postavke, primer, **k)


def UM(naslov, postavke, primer=None, **k):
    k.setdefault("tocke_na", 2)
    return _n("um", naslov, postavke, primer, **k)


def PIS(oblika, besedilo, alineje, besede, koraki, tocke):
    return {"vrsta": "pis", "oblika": oblika, "besedilo": besedilo, "alineje": alineje, "besede": besede, "koraki": koraki,
            "tocke": tocke}


def AUF(navodilo, teme, besede, koraki, tocke, delo=None):
    return {"vrsta": "auf", "navodilo": navodilo, "teme": teme, "besede": besede, "koraki": koraki, "tocke": tocke, "delo": delo}


GRADNIKI = {"RF": RF, "ERG": ERG, "FR": FR, "MC": MC, "ZU": ZU, "LU": LU, "WB": WB, "LMC": LMC, "UM": UM, "PIS": PIS, "AUF": AUF}


# ---------------------------------------------------------------- izris
def navodilo_html(s):
    return f'<p class="ang-navodilo" lang="de"><strong>{oblikuj(s)}</strong></p>'


def besedilo_ric(naslov):
    """Namesto besedila: vir, opis in povezava na uradno polo."""
    vir = _trenutno["viri"].get(naslov)
    assert vir, f"{_trenutno['pot']}: ni podatkov o besedilu {naslov!r} (VIRI)"
    pdf = _trenutno["pdf"]
    pov = f' <a href="{pdf}" target="_blank" rel="noopener">Odpri uradno polo RIC (PDF)</a>.' if pdf else ""
    return ('<div class="ang-besedilo ang-besedilo-ric">'
            f'<h4 class="ang-naslov" lang="de">{oblikuj(naslov)}</h4>'
            f'<p class="ang-vir" lang="de">{oblikuj(vir[0])}</p>'
            f'<p>{oblikuj(vir[1])}</p>'
            '<p>Izhodiščno besedilo ima svojega avtorja, zato ga tu ne objavljamo. Preberi ga v uradni poli in '
            f'nalogo reši tam; spodaj so postavke, rešitve in razlage.{pov}</p></div>')


def posnetek_ric(naslov):
    vir = _trenutno["viri"].get(naslov)
    assert vir, f"{_trenutno['pot']}: ni podatkov o posnetku {naslov!r} (VIRI)"
    url = _trenutno["posnetek"]
    if url:
        predvajalnik = (f'<audio controls preload="none" src="{url}" style="width:100%"></audio>'
                        f'<p class="ang-posnetek-opis">Posnetek je objavil RIC (<a href="{url}" target="_blank" rel="noopener">odpri '
                        'posnetek</a>); na njem so vsa besedila tega roka zaporedoma. Na izpitu vsako besedilo slišiš dvakrat.</p>')
    else:
        predvajalnik = '<p class="ang-posnetek-opis">Posnetka za ta rok RIC ne objavlja; postavke lahko preletiš in preveriš rešitve.</p>'
    return ('<div class="ang-posnetek">'
            f'<h4 class="ang-naslov" lang="de">{oblikuj(naslov)}</h4>'
            f'<p class="ang-vir" lang="de">{oblikuj(vir[0])}</p><p>{oblikuj(vir[1])}</p>{predvajalnik}</div>')


def _moz(m):
    return "".join(f'<span class="ang-moznost"><b>{c}</b> {oblikuj(t)}</span>' for c, t in zip("ABCDEFGH", m))


def _li_primer(vsebina):
    return f'<li class="ang-primer"><span class="ang-st">0.</span><span>{vsebina}</span></li>'


def _li(i, vsebina):
    return f'<li><span class="ang-st">{i}.</span><span>{vsebina}</span></li>'


def strategija_html(v):
    return ('<div class="mn-zakaj"><h5>Kako rešiš to nalogo</h5><ul>'
            + "".join(f"<li>{oblikuj(a)}</li>" for a in STRATEGIJA[v]) + "</ul>"
            "<p>Spodaj je pri vsaki postavki rešitev in razlaga: kje v besedilu ali posnetku je odgovor oziroma katero pravilo velja.</p></div>")


def rokopis_postavk(odgovori, razlage, oznake=None):
    deli = []
    for i, (o, r) in enumerate(zip(odgovori, razlage), 1):
        o = re.sub(r"</?strong>", "", o)
        deli.append(f'<div class="rk-korak"><div class="rk-v">{i}. <span class="rk-odg" lang="de">{oblikuj(o)}</span></div>'
                    f'<div class="rk-kom">{oblikuj(r)}</div></div>')
    return '<div class="rokopis">' + "".join(deli) + "</div>"


def rokopis(koraki):
    deli = []
    for k in koraki:
        if isinstance(k, str):
            if k.startswith("##"):
                deli.append(f'<div class="rk-korak rk-naslov"><div class="rk-v">{oblikuj(k[2:].strip())}</div></div>')
            else:
                deli.append(f'<div class="rk-kom rk-sam">{oblikuj(k)}</div>')
            continue
        v, kom = k[0], k[1] if len(k) > 1 else ""
        deli.append(f'<div class="rk-korak"><div class="rk-v">{oblikuj(v)}</div><div class="rk-kom">{oblikuj(kom)}</div></div>')
    return '<div class="rokopis">' + "".join(deli) + "</div>"


def izdelaj(n, st, pola):
    v = n["vrsta"]
    hoer = pola == 2
    zgoraj = [navodilo_html(n["navodilo"] or (NAVODILA_HOER.get(v) if hoer else None) or NAVODILA[v])]
    zgoraj.append(posnetek_ric(n["naslov"]) if hoer else besedilo_ric(n["naslov"]))
    odgovori, razlage, li = [], [], []
    pr = n["primer"]
    p = n["postavke"]
    if v == "rf":
        if pr:
            li.append(_li_primer(f'{oblikuj(pr[0])} <em class="ang-primer-odg">({pr[1]})</em>'))
        for i, (q, o, r) in enumerate(p, 1):
            assert o in ("R", "F", "R / F"), f"{n['naslov']}: {o}"
            li.append(_li(i, f'{oblikuj(q)} <span class="ang-tf">R / F</span>'))
            odgovori.append(o)
            razlage.append(r)
    elif v in ("erg", "fr"):
        if pr:
            li.append(_li_primer(f'{oblikuj(pr[0])}<br><em class="ang-primer-odg">{oblikuj(pr[1])}</em>'))
        for i, post in enumerate(p, 1):
            if len(post) == 4:  # mešana naloga: postavka z možnostmi (vprašanje, [možnosti], črka, razlaga)
                q, m, o, r = post
                li.append(_li(i, f"{oblikuj(q)}<br>{_moz(m)}"))
            else:
                q, o, r = post
                li.append(_li(i, oblikuj(q)))
            odgovori.append(o)
            razlage.append(r)
    elif v == "mc":
        if pr:
            li.append(_li_primer(f'{oblikuj(pr[0])}<br>{_moz(pr[1])}<br><em class="ang-primer-odg">Lösung: {pr[2]}</em>'))
        for i, (q, m, c, r) in enumerate(p, 1):
            assert c in "ABCDEFGH"[:len(m)], f"{n['naslov']}: {c}"
            li.append(_li(i, f"{oblikuj(q)}<br>{_moz(m)}"))
            odgovori.append(c)
            razlage.append(r)
    elif v == "zu":
        moz = "".join(f'<li><span class="ang-crka">{c}</span><span lang="de">{oblikuj(t)}</span></li>' for c, t in n["moznosti"].items())
        zgoraj.append(f'<ol class="ang-deli">{moz}</ol>')
        if pr:
            li.append(_li_primer(f'{oblikuj(pr[0])} <em class="ang-primer-odg">({pr[1]})</em>'))
        for i, (q, c, r) in enumerate(p, 1):
            assert c in n["moznosti"], f"{n['naslov']}: {c}"
            li.append(_li(i, oblikuj(q)))
            odgovori.append(c)
            razlage.append(r)
    elif v == "lu":
        if pr:
            li.append(_li_primer(f'<em class="ang-primer-odg">{oblikuj(pr)}</em>'))
        for i, (o, r) in enumerate(p, 1):
            li.append(_li(i, '<span class="ang-vrzel">______</span>'))
            odgovori.append(o)
            razlage.append(r)
    elif v == "wb":
        if pr:
            li.append(_li_primer(f'({oblikuj(pr[0])}) → <em class="ang-primer-odg">{oblikuj(pr[1])}</em>'))
        for i, (b, o, r) in enumerate(p, 1):
            li.append(_li(i, f'<span class="ang-vrzel">______</span> <span class="ang-beseda">({oblikuj(b)})</span>'))
            odgovori.append(o)
            razlage.append(r)
    elif v == "lmc":
        if pr:
            li.append(_li_primer(f'{_moz(pr[0])}<br><em class="ang-primer-odg">Lösung: {pr[1]}</em>'))
        for i, (m, c, r) in enumerate(p, 1):
            assert c in "ABCD"[:len(m)], f"{n['naslov']}: {c}"
            li.append(_li(i, _moz(m)))
            odgovori.append(c)
            razlage.append(r)
    elif v == "um":
        if pr:
            li.append(_li_primer(f'{oblikuj(pr[0])}<br>{oblikuj(pr[1])}'))
        for i, (a, b, o, r) in enumerate(p, 1):
            li.append(_li(i, f"{oblikuj(a)}<br>{oblikuj(b)}"))
            odgovori.append(o)
            razlage.append(r)
    else:
        raise ValueError(v)
    razred = "ang-vprasanja ang-mc" if v in ("mc", "lmc") else "ang-vprasanja"
    zgoraj.append(f'<ol class="{razred}" lang="de">{"".join(li)}</ol>')
    poglavja = n["poglavja"] or POGLAVJA[v]
    izid = {
        "oznaka": f"Aufgabe {st}: {VRSTE[v]}",
        "poglavje": poglavja,
        "snov": SNOV.format(p=poglavja[0]),
        "snovNaslov": NASLOVI_SNOVI[poglavja[0]],
        "tocke": len(odgovori) * n["tocke_na"],
        "besedilo": "".join(zgoraj),
        "rezultat": "<br>".join(f"<strong>{i}.</strong> {oblikuj(o)}" for i, o in enumerate(odgovori, 1)),
        "razlaga": strategija_html(v) + rokopis_postavk(odgovori, razlage),
    }
    if v in TOCNO:
        izid["preverjanje"] = "tocno"
    return izid


MERILA_A = ["**Sporočilna ustreznost** (3 točke): namen in učinek na bralca, značilnosti besedilne vrste (nagovor, pozdrav, register).",
            "**Vsebina** (5 točk): vse iztočnice so razvite in utemeljene; prekratek sestavek dobi pri vsebini največ 3 točke.",
            "**Besedišče** (5 točk) in **jezikovna pravilnost** (5 točk): raznolike besede in zahtevnejše strukture z malo napakami."]
MERILA_B = ["**Vsebina** (5 točk): ustrezna, skladna z naslovom in podprta s prepričljivimi argumenti in primeri.",
            "**Zgradba** (4 točke): uvod, jedro v odstavkih in sklep; misli si sledijo logično in so povezane.",
            "**Besedišče** in **jezikovna pravilnost**: raznolike besede, zahtevnejše strukture (odvisniki, trpnik, konjunktiv) z malo napakami.",
            "Prekratek sestavek izgubi točke pri vsebini; preštej besede."]


def izdelaj_pisanje(n, del_):
    v = n["vrsta"]
    if v == "pis":
        b = [f'<p class="pola-naslov-naloge" lang="de"><strong>{oblikuj(n["oblika"])}</strong></p>',
             f'<div lang="de">{odstavki(n["besedilo"])}</div>']
        if n["alineje"]:
            b.append('<ul lang="de">' + "".join(f"<li>{oblikuj(a)}</li>" for a in n["alineje"]) + "</ul>")
        oznaka = f'{del_}) {n["oblika"]} ({n["besede"]} Wörter)'
        merila = MERILA_A
        rezultat = (f'{oblikuj(n["oblika"])} ({n["besede"]} besed), v katerem razviješ vse iztočnice'
                    + (": " + "; ".join(oblikuj(a.strip(" ,.").removeprefix("und ")) for a in n["alineje"]) if n["alineje"] else "") + ".")
    else:
        b = []
        if n["delo"]:
            b.append(f'<p class="ang-delo" lang="de"><strong>{oblikuj(n["delo"])}</strong></p>')
        b.append(f'<p lang="de"><strong>{oblikuj(n["navodilo"])}</strong></p>')
        b.append('<ol lang="de">' + "".join(f"<li>{oblikuj(t)}</li>" for t in n["teme"]) + "</ol>")
        b.append(f'<p>Obseg: {n["besede"]} besed.</p>')
        oznaka = f'{del_}) Aufsatz ({n["besede"]} Wörter)' if not n["delo"] else f'{del_}) Aufsatz zur Literatur ({n["besede"]} Wörter)'
        merila = MERILA_B
        rezultat = (f'Sestavek na eno od tem ({n["besede"]} besed) z jasnim stališčem, argumenti in primeri'
                    + (f' iz dela {oblikuj(n["delo"])}' if n["delo"] else "") + ".")
    razlaga = ('<div class="mn-zakaj"><h5>Kako se ocenjuje</h5><ul>' + "".join(f"<li>{oblikuj(m)}</li>" for m in merila) + "</ul></div>"
               + '<h5 class="pis-podnaslov">Načrt po korakih</h5>' + rokopis(n["koraki"]))
    return {
        "oznaka": oznaka,
        "poglavje": ["pisno_sporocanje_de"],
        "snov": SNOV.format(p="pisno_sporocanje_de"),
        "snovNaslov": NASLOVI_SNOVI["pisno_sporocanje_de"],
        "tocke": n["tocke"],
        "tip": "esej",
        "besedilo": "".join(b),
        "rezultat": rezultat,
        "razlaga": razlaga,
    }


def zgradi(pot):
    ns = runpy.run_path(pot, init_globals=dict(GRADNIKI))
    leto, rok, datum = ns["LETO"], ns["ROK"], ns["DATUM"]
    ric = ns["RIC"]
    _trenutno.update(pot=pot, viri=ns.get("VIRI", {}), posnetek=ric.get("posnetek"))
    pole = []
    for kljuc, raven in RAVNI.items():
        if kljuc not in ns:
            continue
        for st in (1, 2, 3):
            _trenutno["pdf"] = ric.get(kljuc, {}).get(st)
            deli = dict(DELI[st])
            if st == 3:
                naloge = [{"id": f"{d}1", **izdelaj_pisanje(n, d)} for d, n in zip("AB", ns[kljuc][3])]
                if ns[kljuc][3][1].get("delo"):
                    deli["B"] = "B) PISNI SESTAVEK NA TEMO IZ KNJIŽEVNOSTI"
            else:
                naloge = []
                for d, seznam in ns[kljuc][st].items():
                    for i, n in enumerate(seznam, 1):
                        naloge.append({"id": f"{d}{i}", **izdelaj(n, i, st)})
            vsota = sum(n["tocke"] for n in naloge)
            pricakovano = ns.get("TOCKE", {}).get((kljuc, st))
            assert pricakovano is None or vsota == pricakovano, f"{pot} {kljuc} pola {st}: {vsota} točk namesto {pricakovano}"
            if st == 1:
                cas, opis = "60 minut (35 + 25)", f"Dva dela, A (bralno razumevanje) in B (poznavanje in raba jezika), {vsota} točk."
            elif st == 2:
                cas, opis = "približno 20 minut", f"Dve besedili, vsako slišiš dvakrat, {vsota} točk."
            else:
                cas, opis = "90 minut (30 + 60)", f"Dva pisna sestavka, {vsota} točk."
            cas = ns.get("CAS", {}).get((kljuc, st), cas)
            opis_roka = f"{rok} rok {leto}, {raven} raven"
            pole.append({
                "id": f"ric-nemscina-{raven}-{leto}-{rok}-{st}",
                "predmet": "nemscina", "raven": raven, "leto": leto, "rok": rok, "izvedba": 1,
                "stevilka": st, "datum": datum,
                "naslov": f"Nemščina, {raven} raven, {rok} rok {leto}, izpitna pola {st}: {NASLOVI_POL[st]}",
                "navodilo": f"{cas}. {opis}",
                "pdf": ric.get(kljuc, {}).get(st), "ocenjevanje": ric.get("ocenjevanje"),
                "vir": VIR.format(opis=f"{opis_roka}, izpitna pola {st}")
                       + (" Izhodiščnih besedil ne objavljamo; so v uradni poli." if st == 1 else "")
                       + (" Posnetek je objavil RIC." if st == 2 and ric.get("posnetek") else ""),
                "deli": {k: v for k, v in deli.items() if any(n["id"].startswith(k) for n in naloge)},
                "naloge": naloge,
            })
    return pole


def main():
    pole = []
    for pot in sorted(glob.glob(os.path.join(TU, "r*.py"))):
        pole += zgradi(pot)
    pole.sort(key=lambda p: (-p["leto"], ROK_RED[p["rok"]], p["raven"] != "osnovna", p["stevilka"]))
    podvojeni = sorted({p["id"] for p in pole if sum(q["id"] == p["id"] for q in pole) > 1})
    assert not podvojeni, f"podvojeni id-ji: {podvojeni}"
    os.makedirs(os.path.dirname(IZHOD), exist_ok=True)
    with open(IZHOD, "w", encoding="utf-8") as f:
        json.dump(pole, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(f"{len(pole)} pol, {sum(len(p['naloge']) for p in pole)} nalog → {os.path.relpath(IZHOD, KOREN)}")


if __name__ == "__main__":
    main()
