# python3 tools/matura/uradne/francoscina/gradi.py
# Prave pole RIC iz francoščine (splošna matura, osnovna 261 in višja raven 262) z rešitvami in razlagami
# → api/data/uradne/francoscina.json
#
# Vsak izpitni rok je v svoji datoteki r<leto>_<rok>.py. Kot pri nemščini in angleščini izhodiščnih besedil ne
# objavljamo (imajo svoje avtorje): pri nalogi je vir, kratek opis in povezava na uradno polo. RIC pri francoščini
# objavlja posnetke za slušno razumevanje, zato pri poli 2 dodamo predvajalnik s povezavo na posnetek RIC.
#
# Datoteka določi:
#   LETO, ROK, DATUM
#   RIC = {"OR": {1: url, 2: url, 3: url}, "VR": {...}, "ocenjevanje": url, "posnetek": url ali None}
#   VIRI = {"naslov besedila": ("vir", "kratek opis v slovenščini")}
#   OR = {1: {"A": [...], "B": [...]}, 2: {"A": [...], "B": [...]}, 3: [PIS(...), COMP(...)]}, VR = {...}
#        (roki, v katerih višje ravni ni bilo, VR ne določijo; pola 2 je bila pri starejših rokih skupna, glej SKUPNA2)
#   TOCKE = {("OR", 1): 45, ...}                    za preverjanje vsot
#   CAS = {("OR", 1): "80 minut", ...}             neobvezno (starejše pole)
#
# Gradniki nalog (postavka je vedno nabor, zadnji element je razlaga v slovenščini):
#   VF(naslov, postavke, primer)          vrai/faux; postavka (trditev, "V" | "F", razlaga), primer (trditev, "V")
#   CPL(naslov, postavke, primer)         dopolnjevanje povedi; postavka (poved z ___, rešitev, razlaga)
#   REP(naslov, postavke, primer)         kratki odgovori; postavka (vprašanje, rešitev, razlaga); postavka z možnostmi
#                                         (vprašanje, [možnosti], črka, razlaga) za mešane naloge
#   QCM(naslov, postavke, primer)         izbirni tip; postavka (vprašanje, [možnosti], črka, razlaga)
#   REL(naslov, moznosti, postavke, primer)  povezovanje; moznosti {črka: besedilo}, postavka (besedilo, črka, razlaga)
#   TL(naslov, postavke, primer)          vrzeli brez danih besed; postavka (rešitev, razlaga), primer rešitev
#   MOT(naslov, postavke, primer)         oblike besed v oklepaju (glagoli, besedotvorje); postavka (beseda, rešitev, razlaga)
#   TLC(naslov, postavke, primer)         vrzeli z izbiro; postavka ([možnosti], črka, razlaga), primer ([možnosti], črka)
#   TR(naslov, postavke, primer)          preoblikovanje; postavka (izhodiščna poved, nova poved z ___, rešitev, razlaga)
#   FAU(naslov, postavke)                 iskanje napak; postavka (vrstica, napačno, popravek, razlaga)
#   PIS(oblika, besedilo, alineje, besede, koraki, tocke)       pola 3A
#   COMP(navodilo, teme, besede, koraki, tocke, delo=None)      pola 3B (delo: književno delo na višji ravni)
# Vsak gradnik sprejme še navodilo="…" (francosko navodilo s pole), poglavja=[...] in tocke_na=… (točke ene postavke).
# Rešitve z več možnostmi: "a / b". Oznake: **krepko**, //ležeče//.
import glob
import html
import json
import os
import re
import runpy

TU = os.path.dirname(os.path.abspath(__file__))
KOREN = os.path.join(TU, "..", "..", "..", "..")
IZHOD = os.path.join(KOREN, "api", "data", "uradne", "francoscina.json")
SNOV_MAPA = os.path.join(KOREN, "public", "views", "francoscina", "snov")

VIR = ("Prava pola splošne mature ({opis}). Avtor nalog je Državni izpitni center (RIC), ki ima nanje vse avtorske "
       "pravice; objavljeno z dovoljenjem RIC. Rešitve so po uradnih navodilih za ocenjevanje, razlage so delo "
       "Učilnica.com.")
NASLOVI_POL = {1: "bralno razumevanje ter poznavanje in raba jezika", 2: "slušno razumevanje", 3: "pisno sporočanje"}
DELI = {1: {"A": "A) BRALNO RAZUMEVANJE", "B": "B) POZNAVANJE IN RABA JEZIKA"},
        2: {"A": "PARTIE A", "B": "PARTIE B"},
        3: {"A": "A) PISNI SESTAVEK (V ENI OD STALNIH SPOROČANJSKIH OBLIK)", "B": "B) DALJŠI PISNI SESTAVEK"}}
RAVNI = {"OR": "osnovna", "VR": "visja"}
ROK_RED = {"spomladanski": 0, "jesenski": 1}
NASLOVI_SNOVI = {
    "cleni_fr": "Členi in samostalniki", "sedanjik_fr": "Sedanjik in glagolske skupine", "passe_compose_fr": "Passé composé",
    "imparfait_fr": "Imparfait in plus-que-parfait", "prihodnjik_pogojnik_fr": "Prihodnjik in pogojnik",
    "zaimki_fr": "Osebni zaimki", "subjonctif_fr": "Subjonctif", "besedisce_fr": "Besedišče, predlogi in vezniki",
    "razumevanje_fr": "Bralno in slušno razumevanje", "pisno_sporocanje_fr": "Pisno sporočanje",
}


def snov_url(p):
    """Povezava na stran snovi: razlaga, če obstaja, sicer naloge."""
    for konec in ("razlaga", "naloge"):
        if os.path.exists(os.path.join(SNOV_MAPA, p, f"{p}_{konec}.html")):
            return f"/views/francoscina/snov/{p}/{p}_{konec}.html"
    raise AssertionError(f"ni strani snovi za {p}")


NAVODILA = {
    "vf": "Indiquez si les affirmations suivantes sont vraies (V) ou fausses (F).",
    "cpl": "Complétez les phrases selon le texte.",
    "rep": "Répondez aux questions.",
    "qcm": "Cochez la bonne réponse.",
    "rel": "Reliez les éléments correspondants. Attention: il y a plus de réponses que de questions.",
    "tl": "Lisez le texte et complétez les espaces vides par un seul mot.",
    "mot": "Complétez le texte avec la forme correcte des mots entre parenthèses.",
    "tlc": "Lisez le texte et choisissez la bonne réponse.",
    "tr": "Transformez les phrases sans changer leur sens.",
    "fau": "Dans le texte ci-dessous il y a des fautes (ni d’orthographe ni de ponctuation). Repérez-les et corrigez-les.",
}
NAVODILA_ECOUTE = {
    "vf": "Écoutez attentivement l’enregistrement et indiquez si les affirmations suivantes sont vraies (V) ou fausses (F).",
    "cpl": "Écoutez attentivement l’enregistrement et complétez les phrases.",
    "rep": "Écoutez attentivement l’enregistrement et répondez aux questions.",
    "qcm": "Écoutez attentivement l’enregistrement et cochez la bonne réponse.",
    "rel": "Écoutez attentivement l’enregistrement et reliez les éléments correspondants.",
}
VRSTE = {
    "vf": "Vrai ou faux", "cpl": "Compléter les phrases", "rep": "Réponses courtes", "qcm": "Choix multiple", "rel": "Relier",
    "tl": "Texte lacunaire", "mot": "Formes des mots", "tlc": "Texte lacunaire à choix", "tr": "Transformation", "fau": "Correction des fautes",
}
# Privzeta poglavja (prvo določi povezavo »Snov«)
POGLAVJA = {
    "vf": ["razumevanje_fr"], "cpl": ["razumevanje_fr"], "rep": ["razumevanje_fr"], "qcm": ["razumevanje_fr"], "rel": ["razumevanje_fr"],
    "tl": ["besedisce_fr", "cleni_fr", "zaimki_fr"],
    "mot": ["passe_compose_fr", "sedanjik_fr", "imparfait_fr"],
    "tlc": ["besedisce_fr", "zaimki_fr"],
    "tr": ["zaimki_fr", "subjonctif_fr", "prihodnjik_pogojnik_fr"],
    "fau": ["besedisce_fr", "cleni_fr", "passe_compose_fr"],
}
TOCNO = {"vf", "qcm", "rel", "tlc", "tl", "mot", "fau"}

STRATEGIJA = {
    "vf": ["**Kaj zahteva naloga**: za vsako trditev odločiti, ali se ujema z besedilom (V, vrai) ali mu nasprotuje oziroma ga popači (F, faux).",
           "**Postopek**: v besedilu poišči mesto, kjer je govora o isti stvari, in primerjaj pomen, ne posameznih besed. Pazi na števila, "
           "zanikanja (ne … pas, ne … jamais, ne … plus) in na besede, kot so »seulement«, »tous«, »toujours«, »déjà«.",
           "**Past**: trditev pogosto uporabi besede iz besedila, a zamenja osebo, čas ali vzrok."],
    "cpl": ["**Kaj zahteva naloga**: povedi dopolniti z nekaj besedami tako, da se vsebinsko ujemajo z besedilom.",
            "**Postopek**: preberi poved pred vrzeljo in za njo, ugotovi, kaj manjka (samostalnik, glagol, število), in to poišči v "
            "besedilu ali posnetku.",
            "**Ocenjevanje**: pri razumevanju štejejo vsebinsko pravilni odgovori, tudi z manjšimi jezikovnimi napakami."],
    "rep": ["**Kaj zahteva naloga**: kratek odgovor (nekaj besed) na vprašanje; cele povedi niso potrebne.",
            "**Postopek**: podčrtaj vprašalnico (qui, quand, où, pourquoi, comment, combien, que) in poišči v besedilu mesto, ki nanjo "
            "odgovori. Pri »pourquoi« odgovori s »parce que …« ali »pour …«.",
            "**Ocenjevanje**: odgovor je pravilen, če je vsebinsko točen; delni odgovor dobi 0 točk."],
    "qcm": ["**Kaj zahteva naloga**: izbrati edino možnost, ki se vsebinsko ujema z besedilom ali posnetkom.",
            "**Postopek**: najprej preberi vprašanje in vse možnosti, nato v besedilu poišči ustrezno mesto. Izloči možnosti, ki so napačne ali "
            "jih besedilo sploh ne omenja.",
            "**Past**: napačne možnosti pogosto vsebujejo besede iz besedila, a v drugem pomenu."],
    "rel": ["**Kaj zahteva naloga**: povezati dele (vprašanja in odgovore, naslove in odstavke, osebe in izjave); nekatere možnosti so odveč.",
            "**Postopek**: preberi vse možnosti, nato vsak del posebej in poišči ključne besede ali sopomenke. Najprej poveži gotove pare, "
            "potem preostale."],
    "tl": ["**Kaj zahteva naloga**: v vsako vrzel vpisati eno besedo, ki slovnično in pomensko ustreza (člen, predlog, veznik, zaimek, "
           "pomožni glagol).",
           "**Postopek**: preberi celo poved, ugotovi, kaj manjka (člen pred samostalnikom, predlog za glagolom, oziralni zaimek qui/que/dont/où, "
           "veznik), in preveri, ali se poved z vpisano besedo slovnično sklene.",
           "**Ocenjevanje**: pri rabi jezika mora biti rešitev zapisana popolnoma pravilno (tudi naglasna znamenja)."],
    "mot": ["**Kaj zahteva naloga**: besedo v oklepaju zapisati v pravilni obliki: glagol v ustreznem času in naklonu (présent, passé composé, "
            "imparfait, futur, conditionnel, subjonctif) ali pa drugo besedno vrsto (samostalnik, pridevnik, prislov).",
            "**Postopek**: poišči osebek in časovne namige (hier, autrefois, demain, si, il faut que), nato določi čas in obliko. Pri pridevnikih "
            "pazi na spol in število, pri passé composé z être na ujemanje deležnika.",
            "**Ocenjevanje**: zapis mora biti popolnoma pravilen, tudi končnica in naglasna znamenja."],
    "tlc": ["**Kaj zahteva naloga**: za vsako vrzel izbrati možnost, ki slovnično in pomensko ustreza.",
            "**Postopek**: preberi celo poved; preveri vezavo glagola (s predlogom à ali de), spol in število samostalnika, rabo zaimka in "
            "pomen v sobesedilu."],
    "tr": ["**Kaj zahteva naloga**: poved preoblikovati tako, da se pomen ne spremeni; začetek nove povedi je dan.",
           "**Postopek**: ugotovi, katera struktura se spremeni (zaimek namesto samostalnika, trpnik namesto tvornika, odvisnik namesto "
           "nedoločnika, subjonctif za izrazi volje in nujnosti), in pazi na ujemanje.",
           "**Ocenjevanje**: rešitev mora biti slovnično popolnoma pravilna."],
    "fau": ["**Kaj zahteva naloga**: v označenih vrsticah najti po eno slovnično ali besedno napako (ne pravopisne in ne ločil) in jo popraviti.",
            "**Postopek**: vsako označeno vrstico preberi počasi in preveri spol in število (člen, pridevnik, deležnik), pomožni glagol, "
            "zaimek (ki se nanaša na kaj?), predlog in obliko glagola za predlogom ali pomožnikom.",
            "**Ocenjevanje**: vsak neustrezen popravek odšteje točko (do 0), zato ne popravljaj na slepo."],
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


def VF(naslov, postavke, primer=None, **k):
    return _n("vf", naslov, postavke, primer, **k)


def CPL(naslov, postavke, primer=None, **k):
    return _n("cpl", naslov, postavke, primer, **k)


def REP(naslov, postavke, primer=None, **k):
    return _n("rep", naslov, postavke, primer, **k)


def QCM(naslov, postavke, primer=None, **k):
    return _n("qcm", naslov, postavke, primer, **k)


def REL(naslov, moznosti, postavke, primer=None, **k):
    return _n("rel", naslov, postavke, primer, moznosti=moznosti, **k)


def TL(naslov, postavke, primer=None, **k):
    return _n("tl", naslov, postavke, primer, **k)


def MOT(naslov, postavke, primer=None, **k):
    return _n("mot", naslov, postavke, primer, **k)


def TLC(naslov, postavke, primer=None, **k):
    return _n("tlc", naslov, postavke, primer, **k)


def TR(naslov, postavke, primer=None, **k):
    return _n("tr", naslov, postavke, primer, **k)


def FAU(naslov, postavke, primer=None, **k):
    return _n("fau", naslov, postavke, primer, **k)


def PIS(oblika, besedilo, alineje, besede, koraki, tocke):
    return {"vrsta": "pis", "oblika": oblika, "besedilo": besedilo, "alineje": alineje, "besede": besede, "koraki": koraki,
            "tocke": tocke}


def COMP(navodilo, teme, besede, koraki, tocke, delo=None):
    return {"vrsta": "comp", "navodilo": navodilo, "teme": teme, "besede": besede, "koraki": koraki, "tocke": tocke, "delo": delo}


GRADNIKI = {"VF": VF, "CPL": CPL, "REP": REP, "QCM": QCM, "REL": REL, "TL": TL, "MOT": MOT, "TLC": TLC, "TR": TR, "FAU": FAU,
            "PIS": PIS, "COMP": COMP}


# ---------------------------------------------------------------- izris
def navodilo_html(s):
    return f'<p class="ang-navodilo" lang="fr"><strong>{oblikuj(s)}</strong></p>'


def besedilo_ric(naslov):
    """Namesto besedila: vir, opis in povezava na uradno polo."""
    vir = _trenutno["viri"].get(naslov)
    assert vir, f"{_trenutno['pot']}: ni podatkov o besedilu {naslov!r} (VIRI)"
    pdf = _trenutno["pdf"]
    pov = f' <a href="{pdf}" target="_blank" rel="noopener">Odpri uradno polo RIC (PDF)</a>.' if pdf else ""
    return ('<div class="ang-besedilo ang-besedilo-ric">'
            f'<h4 class="ang-naslov" lang="fr">{oblikuj(naslov)}</h4>'
            f'<p class="ang-vir" lang="fr">{oblikuj(vir[0])}</p>'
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
            f'<h4 class="ang-naslov" lang="fr">{oblikuj(naslov)}</h4>'
            f'<p class="ang-vir" lang="fr">{oblikuj(vir[0])}</p><p>{oblikuj(vir[1])}</p>{predvajalnik}</div>')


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


def rokopis_postavk(odgovori, razlage):
    deli = []
    for i, (o, r) in enumerate(zip(odgovori, razlage), 1):
        deli.append(f'<div class="rk-korak"><div class="rk-v">{i}. <span class="rk-odg" lang="fr">{oblikuj(o)}</span></div>'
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
    ecoute = pola == 2
    zgoraj = [navodilo_html(n["navodilo"] or (NAVODILA_ECOUTE.get(v) if ecoute else None) or NAVODILA[v])]
    zgoraj.append(posnetek_ric(n["naslov"]) if ecoute else besedilo_ric(n["naslov"]))
    odgovori, razlage, li = [], [], []
    pr = n["primer"]
    p = n["postavke"]
    if v == "vf":
        if pr:
            li.append(_li_primer(f'{oblikuj(pr[0])} <em class="ang-primer-odg">({pr[1]})</em>'))
        for i, (q, o, r) in enumerate(p, 1):
            assert o in ("V", "F"), f"{n['naslov']}: {o}"
            li.append(_li(i, f'{oblikuj(q)} <span class="ang-tf">V / F</span>'))
            odgovori.append(o)
            razlage.append(r)
    elif v in ("cpl", "rep"):
        if pr:
            li.append(_li_primer(f'{oblikuj(pr[0])}<br><em class="ang-primer-odg">{oblikuj(pr[1])}</em>'))
        for i, post in enumerate(p, 1):
            if len(post) == 4:  # mešana naloga: postavka z možnostmi (vprašanje, [možnosti], črka, razlaga)
                q, m, o, r = post
                assert o in "ABCDEFGH"[:len(m)], f"{n['naslov']}: {o}"
                li.append(_li(i, f"{oblikuj(q)}<br>{_moz(m)}"))
            else:
                q, o, r = post
                li.append(_li(i, oblikuj(q)))
            odgovori.append(o)
            razlage.append(r)
    elif v == "qcm":
        if pr:
            li.append(_li_primer(f'{oblikuj(pr[0])}<br>{_moz(pr[1])}<br><em class="ang-primer-odg">Réponse: {pr[2]}</em>'))
        for i, (q, m, c, r) in enumerate(p, 1):
            assert c in "ABCDEFGH"[:len(m)], f"{n['naslov']}: {c}"
            li.append(_li(i, f"{oblikuj(q)}<br>{_moz(m)}"))
            odgovori.append(c)
            razlage.append(r)
    elif v == "rel":
        moz = "".join(f'<li><span class="ang-crka">{c}</span><span lang="fr">{oblikuj(t)}</span></li>' for c, t in n["moznosti"].items())
        zgoraj.append(f'<ol class="ang-deli">{moz}</ol>')
        if pr:
            li.append(_li_primer(f'{oblikuj(pr[0])} <em class="ang-primer-odg">({pr[1]})</em>'))
        for i, (q, c, r) in enumerate(p, 1):
            assert all(x.strip() in n["moznosti"] for x in c.split("/")), f"{n['naslov']}: {c}"
            li.append(_li(i, oblikuj(q)))
            odgovori.append(c)
            razlage.append(r)
    elif v == "tl":
        if pr:
            li.append(_li_primer(f'<em class="ang-primer-odg">{oblikuj(pr)}</em>'))
        for i, (o, r) in enumerate(p, 1):
            li.append(_li(i, '<span class="ang-vrzel">______</span>'))
            odgovori.append(o)
            razlage.append(r)
    elif v == "mot":
        if pr:
            li.append(_li_primer(f'({oblikuj(pr[0])}) → <em class="ang-primer-odg">{oblikuj(pr[1])}</em>'))
        for i, (b, o, r) in enumerate(p, 1):
            li.append(_li(i, f'<span class="ang-vrzel">______</span> <span class="ang-beseda">({oblikuj(b)})</span>'))
            odgovori.append(o)
            razlage.append(r)
    elif v == "tlc":
        if pr:
            li.append(_li_primer(f'{_moz(pr[0])}<br><em class="ang-primer-odg">Réponse: {pr[1]}</em>'))
        for i, (m, c, r) in enumerate(p, 1):
            assert c in "ABCD"[:len(m)], f"{n['naslov']}: {c}"
            li.append(_li(i, _moz(m)))
            odgovori.append(c)
            razlage.append(r)
    elif v == "fau":
        for i, (vr, nap, o, r) in enumerate(p, 1):
            li.append(_li(i, f'{vr}. vrstica: <span class="ang-vrzel">______</span>'))
            odgovori.append(o)
            razlage.append(f"Napačno: //{nap}//. {r}")
    elif v == "tr":
        if pr:
            li.append(_li_primer(f'{oblikuj(pr[0])}<br>{oblikuj(pr[1])}'))
        for i, t in enumerate(p, 1):
            a, b, o, r = t if len(t) == 4 else (t[0], "« ______ »", *t[1:])
            li.append(_li(i, f"{oblikuj(a)}<br>{oblikuj(b)}"))
            odgovori.append(o)
            razlage.append(r)
    else:
        raise ValueError(v)
    razred = "ang-vprasanja ang-mc" if v in ("qcm", "tlc") else "ang-vprasanja"
    zgoraj.append(f'<ol class="{razred}" lang="fr">{"".join(li)}</ol>')
    poglavja = n["poglavja"] or POGLAVJA[v]
    for pg in poglavja:
        assert pg in NASLOVI_SNOVI, f"{n['naslov']}: neznano poglavje {pg}"
    izid = {
        "oznaka": f"Exercice {st}: {VRSTE[v]}",
        "poglavje": poglavja,
        "snov": snov_url(poglavja[0]),
        "snovNaslov": NASLOVI_SNOVI[poglavja[0]],
        "tocke": len(odgovori) * n["tocke_na"],
        "besedilo": "".join(zgoraj),
        "rezultat": "<br>".join(f"<strong>{i}.</strong> {oblikuj(o)}" for i, o in enumerate(odgovori, 1)),
        "razlaga": strategija_html(v) + rokopis_postavk(odgovori, razlage),
    }
    if v in TOCNO:
        izid["preverjanje"] = "tocno"
    return izid


MERILA_A = ["**Vsebina in sporočilna ustreznost**: vse iztočnice so razvite, besedilo ustreza besedilni vrsti (nagovor, pozdrav, "
            "zadeva pri e-sporočilu, ustrezen register: tikanje prijatelju, vikanje uradni osebi).",
            "**Besedišče**: raznolike in natančne besede, brez ponavljanja.",
            "**Jezikovna pravilnost**: časi (passé composé, imparfait, futur), ujemanje, členi in zaimki z malo napakami.",
            "Prekratek sestavek izgubi točke pri vsebini; preštej besede."]
MERILA_B = ["**Vsebina**: ustrezna, skladna z naslovom in podprta s prepričljivimi argumenti in primeri.",
            "**Zgradba**: uvod, jedro v odstavkih in sklep; misli si sledijo logično in so povezane (d’abord, ensuite, cependant, enfin, "
            "en conclusion).",
            "**Besedišče** in **jezikovna pravilnost**: raznolike besede in zahtevnejše strukture (subjonctif, conditionnel, oziralni zaimki) "
            "z malo napakami.",
            "Prekratek sestavek izgubi točke pri vsebini; preštej besede."]


def izdelaj_pisanje(n, del_):
    v = n["vrsta"]
    if v == "pis":
        b = [f'<p class="pola-naslov-naloge" lang="fr"><strong>{oblikuj(n["oblika"])}</strong></p>',
             f'<div lang="fr">{odstavki(n["besedilo"])}</div>']
        if n["alineje"]:
            b.append('<ul lang="fr">' + "".join(f"<li>{oblikuj(a)}</li>" for a in n["alineje"]) + "</ul>")
        oznaka = f'{del_}) {n["oblika"]} ({n["besede"]} mots)'
        merila = MERILA_A
        rezultat = (f'{oblikuj(n["oblika"])} ({n["besede"]} besed), v katerem razviješ vse iztočnice'
                    + (": " + "; ".join(oblikuj(a.strip(" ,.;")) for a in n["alineje"]) if n["alineje"] else "") + ".")
    else:
        b = []
        if n["delo"]:
            b.append(f'<p class="ang-delo" lang="fr"><strong>{oblikuj(n["delo"])}</strong></p>')
        b.append(f'<p lang="fr"><strong>{oblikuj(n["navodilo"])}</strong></p>')
        if n["teme"]:
            b.append('<ol lang="fr">' + "".join(f"<li>{oblikuj(t)}</li>" for t in n["teme"]) + "</ol>")
        b.append(f'<p>Obseg: {n["besede"]} besed.</p>')
        oznaka = (f'{del_}) Composition ({n["besede"]} mots)' if not n["delo"]
                  else f'{del_}) Composition sur une œuvre littéraire ({n["besede"]} mots)')
        merila = MERILA_B
        rezultat = ((f'Sestavek na eno od tem ({n["besede"]} besed)' if len(n["teme"]) > 1 else f'Sestavek ({n["besede"]} besed)')
                    + ' z jasnim stališčem, argumenti in primeri'
                    + (f' iz dela {oblikuj(n["delo"])}' if n["delo"] else "") + ".")
    razlaga = ('<div class="mn-zakaj"><h5>Kako se ocenjuje</h5><ul>' + "".join(f"<li>{oblikuj(m)}</li>" for m in merila) + "</ul></div>"
               + '<h5 class="pis-podnaslov">Načrt po korakih</h5>' + rokopis(n["koraki"]))
    return {
        "oznaka": oznaka,
        "poglavje": ["pisno_sporocanje_fr"],
        "snov": snov_url("pisno_sporocanje_fr"),
        "snovNaslov": NASLOVI_SNOVI["pisno_sporocanje_fr"],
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
                "id": f"ric-francoscina-{raven}-{leto}-{rok}-{st}",
                "predmet": "francoscina", "raven": raven, "leto": leto, "rok": rok, "izvedba": 1,
                "stevilka": st, "datum": datum,
                "naslov": f"Francoščina, {raven} raven, {rok} rok {leto}, izpitna pola {st}: {NASLOVI_POL[st]}",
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
