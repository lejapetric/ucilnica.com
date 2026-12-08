# python3 tools/matura/uradne/italijanscina/gradi.py
# Prave pole RIC iz italijanščine kot tujega jezika (splošna matura, 221 osnovna in 222 višja raven) z rešitvami in
# razlagami → api/data/uradne/italijanscina.json
#
# Vsak izpitni rok je v svoji datoteki r<leto>_<rok>.py (po vzoru nemščine). Izhodiščnih besedil ne objavljamo (imajo
# svoje avtorje): pri nalogi je vir, kratek opis in povezava na uradno polo. Pri rabi jezika je ob vsaki vrzeli kratek
# odlomek povedi, da je postavka razumljiva tudi brez pole. Pri poli 2 je predvajalnik s posnetkom RIC.
#
# Datoteka določi:
#   LETO, ROK, DATUM
#   RIC = {"OR": {1: url, 2: url, 3: url}, "VR": {...}, "ocenjevanje": url, "posnetek": url ali None}
#   VIRI = {"naslov besedila": ("vir", "kratek opis v slovenščini")}
#   OR = {1: {"A": [...], "B": [...]}, 2: {"A": [...], "B": [...]}, 3: [PIS(...), TEMA(...)]}, VR = {...}
#   TOCKE = {("OR", 1): 53, ...}                    za preverjanje vsot
#   CAS = {("OR", 1): "80 minut", ...}             neobvezno
#
# Gradniki nalog (zadnji element postavke je vedno razlaga v slovenščini):
#   VF(naslov, postavke)            vero/falso; postavka (trditev, "V" | "F", razlaga)
#   SC(naslov, postavke)            izbirni tip; postavka (vprašanje, [možnosti], črka, razlaga)
#   RB(naslov, postavke)            kratki odgovori / dopolnjevanje povedi; postavka (vprašanje, rešitev, razlaga)
#   MIS(naslov, postavke)           mešana naloga: postavke vseh treh oblik zgoraj (V/F, izbirni tip, kratki odgovor)
#   AB(naslov, moznosti, postavke)  povezovanje; moznosti {črka: besedilo}, postavka (besedilo, črka, razlaga)
#   GL(naslov, postavke)            glagolske oblike; postavka (odlomek z ___ in (glagol), rešitev, razlaga)
#   VRZ(naslov, postavke, vrsta=…)  vrzeli z eno besedo; postavka (odlomek z ___, rešitev, razlaga);
#                                   vrsta: "zaimki", "cleni", "besede", "lessico" (ista osnova), "contrari", "sinonimi"
#   LMC(naslov, postavke)           vrzeli z izbiro; postavka (odlomek z ___, [možnosti], črka, razlaga)
#   TR(naslov, postavke)            preoblikovanje povedi; postavka (izhodišče, rešitev, razlaga); naslov je lahko None
#   PIS(oblika, besedilo, alineje, besede, koraki, tocke)              pola 3A
#   TEMA(navodilo, teme, besede, koraki, tocke, delo=None)              pola 3B (delo: književno delo na višji ravni)
# Vsak gradnik sprejme še navodilo="…" (italijansko navodilo s pole), poglavja=[...], tocke_na=… ali tocke=[...]
# (točke posamezne postavke). Niz, ki se začne z "##", je med postavkami podnaslov (npr. 3.1, 3.2). Rešitve z več
# možnostmi: "a / b". Oznake: **krepko**, //ležeče//.
import glob
import html
import json
import os
import re
import runpy

TU = os.path.dirname(os.path.abspath(__file__))
KOREN = os.path.join(TU, "..", "..", "..", "..")
IZHOD = os.path.join(KOREN, "api", "data", "uradne", "italijanscina.json")

VIR = ("Prava pola splošne mature ({opis}). Avtor nalog je Državni izpitni center (RIC), ki ima nanje vse avtorske "
       "pravice; objavljeno z dovoljenjem RIC. Rešitve so po uradnih navodilih za ocenjevanje, razlage so delo "
       "Učilnica.com.")
NASLOVI_POL = {1: "bralno razumevanje ter poznavanje in raba jezika", 2: "slušno razumevanje", 3: "pisno sporočanje"}
DELI = {1: {"A": "A) BRALNO RAZUMEVANJE", "B": "B) POZNAVANJE IN RABA JEZIKA"},
        2: {"A": "PARTE A", "B": "PARTE B"},
        3: {"A": "A) PISNI SESTAVEK (V ENI OD STALNIH SPOROČANJSKIH OBLIK)", "B": "B) DALJŠI PISNI SESTAVEK"}}
RAVNI = {"OR": "osnovna", "VR": "visja"}
ROK_RED = {"spomladanski": 0, "jesenski": 1}
SNOV = "/views/italijanscina/snov/{p}/{p}_razlaga.html"
NASLOVI_SNOVI = {
    "cleni_predlogi_it": "Členi in členkovani predlogi",
    "samostalnik_pridevnik_it": "Samostalnik, pridevnik in stopnjevanje",
    "presente_it": "Sedanjik (presente)",
    "passato_prossimo_it": "Passato prossimo, imperfetto in drugi pretekli časi",
    "zaimki_it": "Zaimki in velelnik",
    "futuro_condizionale_it": "Prihodnjik in pogojnik",
    "congiuntivo_it": "Congiuntivo in pogojni stavki",
    "besedisce_it": "Besedišče, besedotvorje in prevod",
    "razumevanje_it": "Bralno in slušno razumevanje",
    "pisno_sporocanje_it": "Pisno sporočanje",
}

NAVODILA = {
    "vf": "Segnate se l’affermazione è vera (V) o falsa (F).",
    "sc": "Cerchiate la risposta giusta.",
    "rb": "Rispondete brevemente alle domande.",
    "mis": "Segnate se l’affermazione è vera (V) o falsa (F), cerchiate la risposta giusta oppure rispondete con una risposta breve.",
    "ab": "Abbinate.",
    "gl": "Completate il testo con le forme adeguate dei verbi tra parentesi.",
    "zaimki": "Completate ogni spazio vuoto con una sola parola mancante (pronome o aggettivo).",
    "cleni": "Completate ogni spazio vuoto con una sola parola mancante (articolo o preposizione).",
    "besede": "Completate ogni spazio vuoto con una sola parola mancante.",
    "lessico": "Completate il testo con le parole che hanno la stessa base lessicale delle parole tra parentesi.",
    "contrari": "Completate il testo con i contrari delle parole tra parentesi inserendo una sola parola in ogni spazio vuoto.",
    "sinonimi": "Sostituite le parole sottolineate con un sinonimo.",
    "lmc": "Cerchiate la risposta giusta.",
    "tr": "Trasformate le frasi secondo le istruzioni.",
}
NAVODILA_ASCOLTO = {
    "vf": "Ascoltate la registrazione e segnate se l’affermazione è vera (V) o falsa (F).",
    "sc": "Ascoltate la registrazione e cerchiate la risposta giusta.",
    "rb": "Ascoltate la registrazione e completate le frasi.",
    "mis": "Ascoltate la registrazione. Cerchiate la risposta giusta, segnate se l’affermazione è vera (V) o falsa (F) oppure completate la frase.",
    "ab": "Ascoltate la registrazione e abbinate.",
}
VRSTE = {
    "vf": "Vero o falso", "sc": "Scelta multipla", "rb": "Risposte brevi", "mis": "Vero o falso, scelta multipla e risposte brevi",
    "ab": "Abbinamento", "gl": "Forme verbali", "zaimki": "Pronomi e aggettivi", "cleni": "Articoli e preposizioni",
    "besede": "Completamento", "lessico": "Formazione delle parole", "contrari": "Contrari", "sinonimi": "Sinonimi",
    "lmc": "Completamento a scelta multipla", "tr": "Trasformazioni",
}
RAZUMEVANJE = {"vf", "sc", "rb", "mis", "ab"}
# Privzeta poglavja (prvo določi povezavo »Snov«)
POGLAVJA = {
    "vf": ["razumevanje_it"], "sc": ["razumevanje_it"], "rb": ["razumevanje_it"], "mis": ["razumevanje_it"], "ab": ["razumevanje_it"],
    "gl": ["passato_prossimo_it", "congiuntivo_it", "futuro_condizionale_it"],
    "zaimki": ["zaimki_it"],
    "cleni": ["cleni_predlogi_it"],
    "besede": ["cleni_predlogi_it", "zaimki_it", "besedisce_it"],
    "lessico": ["besedisce_it", "samostalnik_pridevnik_it"],
    "contrari": ["besedisce_it"],
    "sinonimi": ["besedisce_it"],
    "lmc": ["besedisce_it", "cleni_predlogi_it"],
    "tr": ["zaimki_it", "congiuntivo_it", "samostalnik_pridevnik_it"],
}
TOCNO = {"vf", "sc", "ab", "lmc", "gl", "zaimki", "cleni", "besede", "lessico", "contrari"}

STRATEGIJA = {
    "vf": ["**Kaj zahteva naloga**: za vsako trditev odločiti, ali se ujema z besedilom (V, vero) ali mu nasprotuje oziroma ga popači (F, falso).",
           "**Postopek**: v besedilu poišči mesto, kjer je govora o isti stvari, in primerjaj pomen, ne posameznih besed. Pazi na števila, "
           "zanikanja (non, mai, nessuno) in besede, kot so »solo«, »tutti«, »sempre«, »già«.",
           "**Past**: trditev pogosto uporabi besede iz besedila, a zamenja osebo, čas ali vzrok."],
    "sc": ["**Kaj zahteva naloga**: izbrati edino možnost, ki se vsebinsko ujema z besedilom ali posnetkom.",
           "**Postopek**: najprej preberi vprašanje in vse možnosti, nato v besedilu poišči ustrezno mesto. Izloči možnosti, ki so napačne ali "
           "jih besedilo sploh ne omenja.",
           "**Past**: napačne možnosti pogosto vsebujejo besede iz besedila, a v drugem pomenu."],
    "rb": ["**Kaj zahteva naloga**: kratek odgovor (beseda, število ali nekaj besed), ki vsebinsko ustreza besedilu ali posnetku.",
           "**Postopek**: podčrtaj vprašalnico (chi, quando, dove, perché, quanto) ali besedo pred vrzeljo in poišči mesto, ki nanjo odgovori. "
           "Če naloga zahteva števke (//scrivete in cifre//), piši števke.",
           "**Ocenjevanje**: šteje vsebinska pravilnost; manjše jezikovne napake ne odbijejo točke, napačen ali nepopoln podatek pa jo."],
    "mis": ["**Kaj zahteva naloga**: naloga združuje tri oblike: trditve vero/falso, izbirni tip in kratke odgovore oziroma dopolnjevanje.",
            "**Postopek**: postavke si sledijo v istem vrstnem redu kot besedilo ali posnetek. Pri V/F primerjaj pomen trditve z mestom v besedilu, "
            "pri izbirnem tipu izloči možnosti, ki jih besedilo ne podpira, pri kratkem odgovoru napiši samo podatek, ki ga vprašanje zahteva.",
            "**Past**: pri V/F trditev pogosto ponovi besede iz besedila, a zamenja osebo, število ali vzrok."],
    "ab": ["**Kaj zahteva naloga**: povezati dele (opise, naslove, osebe, povedi) z ustreznim delom besedila; nekatere možnosti so odveč.",
           "**Postopek**: preberi vse možnosti, nato vsak odstavek posebej in poišči ključne besede ali sopomenke. Najprej poveži gotove pare, "
           "potem preostale. Če naloga dovoli, da se postavka ne nanaša na noben opis, jo označi z X."],
    "gl": ["**Kaj zahteva naloga**: glagol v oklepaju postaviti v pravilno obliko: čas, naklon, osebo in število ter pri sestavljenih časih "
           "pravi pomožni glagol (avere ali essere) in ujemanje deležnika.",
           "**Postopek**: najprej poišči osebek (kdo dela). Nato preveri časovni okvir (zgodba v preteklosti: passato prossimo za dogodke, "
           "imperfetto za opis, trapassato za predpreteklost), naklon (congiuntivo po glagolih mnenja, želje in po veznikih, kot so //prima che//, "
           "//benché//, //affinché//; condizionale v posledici neresničnega pogoja) in obliko (tvornik ali trpnik).",
           "**Ocenjevanje**: rešitev mora biti zapisana popolnoma pravilno, tudi končnica deležnika in naglas."],
    "zaimki": ["**Kaj zahteva naloga**: v vsako vrzel vpisati en zaimek ali pridevnik (osebni, povratni, svojilni, oziralni, kazalni, //ci//, //ne//).",
               "**Postopek**: ugotovi, na kaj se zaimek nanaša (spol, število) in kakšno vlogo ima v povedi: predmet brez predloga (//lo, la, li, le//), "
               "predmet s predlogom //a// (//gli, le//), povratni zaimek ob povratnem glagolu, //ne// za del celote ali //di + …//, //ci// za kraj.",
               "**Ocenjevanje**: zapis mora biti popolnoma pravilen; ena črka (npr. //gli// namesto //le//) pomeni 0 točk."],
    "cleni": ["**Kaj zahteva naloga**: v vsako vrzel vpisati člen (določni ali nedoločni) ali predlog, po potrebi skrčen s členom (//del, nella, sui//).",
              "**Postopek**: poglej samostalnik za vrzeljo (spol, število, začetni glas: //lo/gli// pred s + soglasnik, z, gn, ps; //l’// pred samoglasnikom) "
              "in besedo pred vrzeljo (glagol ali samostalnik, ki zahteva določen predlog, npr. //dire di//, //riuscire a//).",
              "**Ocenjevanje**: zapis mora biti popolnoma pravilen, tudi opuščaj."],
    "besede": ["**Kaj zahteva naloga**: v vsako vrzel vpisati eno manjkajočo besedo (člen, predlog, zaimek, veznik, prislov).",
               "**Postopek**: preberi celo poved in ugotovi, katera besedna vrsta manjka; nato preveri ujemanje v spolu in številu ter vezavo glagola.",
               "**Ocenjevanje**: zapis mora biti popolnoma pravilen."],
    "lessico": ["**Kaj zahteva naloga**: iz besede v oklepaju tvoriti besedo z isto osnovo, ki ustreza vrzeli (samostalnik, pridevnik, prislov, glagol).",
                "**Postopek**: ugotovi, katera besedna vrsta manjka (za členom samostalnik, ob samostalniku pridevnik, ob glagolu prislov), nato še "
                "spol in število: pridevnik se ujema s samostalnikom, ki ga določa.",
                "**Ocenjevanje**: zapis mora biti popolnoma pravilen, tudi končnica."],
    "contrari": ["**Kaj zahteva naloga**: namesto besede v oklepaju vpisati njeno protipomenko v obliki, ki ustreza povedi.",
                 "**Postopek**: najprej poišči protipomenko (pogosto s predpono //dis-, in-, s-//), nato jo prilagodi v spolu, številu ali glagolski obliki.",
                 "**Ocenjevanje**: zapis mora biti pravilen; kjer RIC dopušča več protipomenk, so navedene."],
    "sinonimi": ["**Kaj zahteva naloga**: podčrtano besedo zamenjati s sopomenko, ki v povedi ohrani pomen.",
                 "**Postopek**: preberi celo poved, določi pomen v sobesedilu in poišči besedo iste besedne vrste in oblike."],
    "lmc": ["**Kaj zahteva naloga**: za vsako vrzel izbrati možnost, ki slovnično in pomensko ustreza.",
            "**Postopek**: preberi celo poved; preveri vezavo glagola, ujemanje in pomen v sobesedilu."],
    "tr": ["**Kaj zahteva naloga**: poved preoblikovati po navodilu (oziralni zaimek, veznik, množina, premi ali odvisni govor, trpnik …), "
           "ne da bi se spremenil pomen.",
           "**Postopek**: ugotovi, katera struktura se spremeni, in pri tem prilagodi vse odvisne dele: zaimke, svojilne pridevnike, ujemanje "
           "pridevnikov in deležnikov ter glagolske oblike.",
           "**Ocenjevanje**: pri postavkah za 2 točki se za vsako napako odšteje 1 točka."],
}

_trenutno = {}


def oblikuj(s):
    if s is None:
        return ""
    d = html.escape(str(s), quote=False)
    d = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", d)
    d = re.sub(r"(?<![_\w])__(?!_)(.+?)(?<!_)__(?![_\w])", r"<u>\1</u>", d)
    d = re.sub(r"(?<!:)//(.+?)//", r"<em>\1</em>", d)
    d = d.replace("___", '<span class="ang-vrzel">______</span>')
    return d.replace("\n", "<br>")


def odstavki(s):
    return "".join(f"<p>{oblikuj(o.strip())}</p>" for o in str(s).strip().split("\n\n") if o.strip())


# ---------------------------------------------------------------- gradniki
def _n(vrsta, naslov, postavke, navodilo=None, poglavja=None, tocke_na=1, tocke=None, **k):
    return {"vrsta": vrsta, "naslov": naslov, "postavke": postavke, "navodilo": navodilo, "poglavja": poglavja,
            "tocke_na": tocke_na, "tocke_post": tocke, **k}


def VF(naslov, postavke, **k):
    return _n("vf", naslov, postavke, **k)


def SC(naslov, postavke, **k):
    return _n("sc", naslov, postavke, **k)


def RB(naslov, postavke, **k):
    return _n("rb", naslov, postavke, **k)


def MIS(naslov, postavke, **k):
    return _n("mis", naslov, postavke, **k)


def AB(naslov, moznosti, postavke, **k):
    return _n("ab", naslov, postavke, moznosti=moznosti, **k)


def GL(naslov, postavke, **k):
    return _n("gl", naslov, postavke, **k)


def VRZ(naslov, postavke, vrsta="besede", **k):
    assert vrsta in ("zaimki", "cleni", "besede", "lessico", "contrari", "sinonimi"), vrsta
    return _n(vrsta, naslov, postavke, **k)


def LMC(naslov, postavke, **k):
    return _n("lmc", naslov, postavke, **k)


def TR(naslov, postavke, **k):
    return _n("tr", naslov, postavke, **k)


def PIS(oblika, besedilo, alineje, besede, koraki, tocke):
    return {"vrsta": "pis", "oblika": oblika, "besedilo": besedilo, "alineje": alineje, "besede": besede, "koraki": koraki,
            "tocke": tocke}


def TEMA(navodilo, teme, besede, koraki, tocke, delo=None):
    return {"vrsta": "tema", "navodilo": navodilo, "teme": teme, "besede": besede, "koraki": koraki, "tocke": tocke, "delo": delo}


GRADNIKI = {"VF": VF, "SC": SC, "RB": RB, "MIS": MIS, "AB": AB, "GL": GL, "VRZ": VRZ, "LMC": LMC, "TR": TR, "PIS": PIS, "TEMA": TEMA}


# ---------------------------------------------------------------- izris
def navodilo_html(s):
    return f'<p class="ang-navodilo" lang="it"><strong>{oblikuj(s)}</strong></p>'


def besedilo_ric(naslov):
    """Namesto besedila: vir, opis in povezava na uradno polo."""
    vir = _trenutno["viri"].get(naslov)
    assert vir, f"{_trenutno['pot']}: ni podatkov o besedilu {naslov!r} (VIRI)"
    pdf = _trenutno["pdf"]
    pov = f' <a href="{pdf}" target="_blank" rel="noopener">Odpri uradno polo RIC (PDF)</a>.' if pdf else ""
    return ('<div class="ang-besedilo ang-besedilo-ric">'
            f'<h4 class="ang-naslov" lang="it">{oblikuj(naslov)}</h4>'
            f'<p class="ang-vir" lang="it">{oblikuj(vir[0])}</p>'
            f'<p>{oblikuj(vir[1])}</p>'
            '<p>Izhodiščno besedilo ima svojega avtorja, zato ga tu ne objavljamo v celoti. Preberi ga v uradni poli in '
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
            f'<h4 class="ang-naslov" lang="it">{oblikuj(naslov)}</h4>'
            f'<p class="ang-vir" lang="it">{oblikuj(vir[0])}</p><p>{oblikuj(vir[1])}</p>{predvajalnik}</div>')


def _moz(m):
    return "".join(f'<span class="ang-moznost"><b>{c}</b> {oblikuj(t)}</span>' for c, t in zip("ABCDEFGH", m))


def _li(i, vsebina):
    return f'<li><span class="ang-st">{i}.</span><span>{vsebina}</span></li>'


def strategija_html(vrste):
    alineje = []
    for v in vrste:
        alineje += STRATEGIJA[v]
    return ('<div class="mn-zakaj"><h5>Kako rešiš to nalogo</h5><ul>'
            + "".join(f"<li>{oblikuj(a)}</li>" for a in alineje) + "</ul>"
            "<p>Spodaj je pri vsaki postavki rešitev in razlaga: kje v besedilu ali posnetku je odgovor oziroma katero pravilo velja.</p></div>")


def rokopis_postavk(odgovori, razlage):
    deli = []
    for i, (o, r) in enumerate(zip(odgovori, razlage), 1):
        deli.append(f'<div class="rk-korak"><div class="rk-v">{i}. <span class="rk-odg" lang="it">{oblikuj(o)}</span></div>'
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


def _oblika_postavke(v, post):
    """Za razumevanje: vrne 'vf', 'sc' ali 'rb' glede na obliko postavke."""
    if len(post) == 4:
        return "sc"
    if v == "vf" or (v == "mis" and post[1] in ("V", "F")):
        return "vf"
    return "rb"


def izdelaj(n, st, pola):
    v = n["vrsta"]
    ascolto = pola == 2
    zgoraj = [navodilo_html(n["navodilo"] or (NAVODILA_ASCOLTO.get(v) if ascolto else None) or NAVODILA[v])]
    if n["naslov"]:
        zgoraj.append(posnetek_ric(n["naslov"]) if ascolto else besedilo_ric(n["naslov"]))
    odgovori, razlage, li = [], [], []
    oblike = set()
    i = 0
    if v == "ab":
        moz = "".join(f'<li><span class="ang-crka">{c}</span><span lang="it">{oblikuj(t)}</span></li>' for c, t in n["moznosti"].items())
        zgoraj.append(f'<ol class="ang-deli">{moz}</ol>')
    for post in n["postavke"]:
        if isinstance(post, str):
            assert post.startswith("##"), post
            li.append(f'<li class="ang-podnaslov"><strong>{oblikuj(post[2:].strip())}</strong></li>')
            continue
        i += 1
        if v in RAZUMEVANJE and v != "ab":
            ob = _oblika_postavke(v, post)
            oblike.add(ob)
            if ob == "sc":
                q, m, c, r = post
                assert all(x in "ABCDEFGH"[:len(m)] for x in c.split(", ")), f"{n['naslov']}: {c}"
                li.append(_li(i, f"{oblikuj(q)}<br>{_moz(m)}"))
            elif ob == "vf":
                q, c, r = post
                assert c in ("V", "F"), f"{n['naslov']}: {c}"
                li.append(_li(i, f'{oblikuj(q)} <span class="ang-tf">V / F</span>'))
            else:
                q, c, r = post
                li.append(_li(i, oblikuj(q)))
        elif v == "ab":
            q, c, r = post
            assert c in n["moznosti"] or c == "X", f"{n['naslov']}: {c}"
            li.append(_li(i, oblikuj(q)))
        elif v == "lmc":
            q, m, c, r = post
            assert c in "ABCD"[:len(m)], f"{n['naslov']}: {c}"
            li.append(_li(i, f"{oblikuj(q)}<br>{_moz(m)}"))
        else:  # gl, vrzeli, tr
            q, c, r = post
            li.append(_li(i, oblikuj(q)))
        odgovori.append(c)
        razlage.append(r)
    razred = "ang-vprasanja ang-mc" if v in ("sc", "lmc") else "ang-vprasanja"
    zgoraj.append(f'<ol class="{razred}" lang="it">{"".join(li)}</ol>')
    poglavja = n["poglavja"] or POGLAVJA[v]
    if n["tocke_post"]:
        assert len(n["tocke_post"]) == len(odgovori), f"{n['naslov']}: tocke {len(n['tocke_post'])} != {len(odgovori)}"
        tocke = sum(n["tocke_post"])
    else:
        tocke = len(odgovori) * n["tocke_na"]
    if v == "mis":
        strategija = [o for o in ("vf", "sc", "rb") if o in oblike]
        oznaka_vrste = ", ".join({"vf": "vero o falso", "sc": "scelta multipla", "rb": "risposte brevi"}[o] for o in strategija)
        oznaka_vrste = oznaka_vrste[0].upper() + oznaka_vrste[1:]
        if len(strategija) == 1:
            strategija = strategija
    else:
        strategija = [v]
        oznaka_vrste = VRSTE[v]
    izid = {
        "oznaka": f"Prova n. {st}: {oznaka_vrste}",
        "poglavje": poglavja,
        "snov": SNOV.format(p=poglavja[0]),
        "snovNaslov": NASLOVI_SNOVI[poglavja[0]],
        "tocke": tocke,
        "besedilo": "".join(zgoraj),
        "rezultat": "<br>".join(f"<strong>{i}.</strong> {oblikuj(o)}" for i, o in enumerate(odgovori, 1)),
        "razlaga": strategija_html(strategija) + rokopis_postavk(odgovori, razlage),
    }
    if v in TOCNO or (v == "mis" and "rb" not in oblike):
        izid["preverjanje"] = "tocno"
    return izid


MERILA_A = ["**Sporočilna ustreznost in vsebina**: vse iztočnice so razvite, besedilo ustreza besedilni vrsti (nagovor, pozdrav, register: "
            "//tu// prijatelju, //Lei// uradni osebi) in namenu.",
            "**Besedišče**: raznolike, natančne besede, primerne temi; brez ponavljanja.",
            "**Jezikovna pravilnost**: časi, ujemanje, zaimki, predlogi; zahtevnejše strukture (congiuntivo, condizionale) z malo napakami.",
            "Prekratek sestavek izgubi točke pri vsebini; preštej besede."]
MERILA_B = ["**Vsebina**: ustrezna, skladna z naslovom in podprta s prepričljivimi argumenti in primeri.",
            "**Zgradba**: uvod, jedro v odstavkih in sklep; misli si sledijo logično in so povezane (//innanzitutto, inoltre, tuttavia, "
            "infine, in conclusione//).",
            "**Besedišče** in **jezikovna pravilnost**: raznolike besede in zahtevnejše strukture (odvisniki, congiuntivo, pogojni stavki) z malo napakami.",
            "Prekratek sestavek izgubi točke pri vsebini; preštej besede."]
MERILA_B_VR = ["**Vsebina**: odgovor na zastavljeno vprašanje o književnem delu, podprt s konkretnimi dogodki in osebami iz dela; "
               "brez splošnega pisanja o avtorju in delu.",
               "**Zgradba**: uvod z jasno tezo, jedro v odstavkih z dokazi iz dela, sklep.",
               "**Besedišče** in **jezikovna pravilnost**: natančne besede za opis oseb, čustev in dogajanja; zahtevnejše strukture z malo napakami.",
               "Prekratek sestavek izgubi točke pri vsebini; preštej besede."]


def izdelaj_pisanje(n, del_):
    v = n["vrsta"]
    if v == "pis":
        b = []
        if n["oblika"]:
            b.append(f'<p class="pola-naslov-naloge" lang="it"><strong>{oblikuj(n["oblika"])}</strong></p>')
        b.append(f'<div lang="it">{odstavki(n["besedilo"])}</div>')
        if n["alineje"]:
            b.append('<ul lang="it">' + "".join(f"<li>{oblikuj(a)}</li>" for a in n["alineje"]) + "</ul>")
        b.append(f'<p>Obseg: {n["besede"]} besed.</p>')
        oznaka = f'{del_}) {n["oblika"] or "Pisni sestavek"} ({n["besede"]} parole)'
        merila = MERILA_A
        rezultat = (f'{oblikuj(n["oblika"] or "Sestavek")} ({n["besede"]} besed), v katerem razviješ vse iztočnice'
                    + (": " + "; ".join(oblikuj(a.strip(" ,.;")) for a in n["alineje"]) if n["alineje"] else "") + ".")
    else:
        b = []
        if n["delo"]:
            b.append(f'<p class="ang-delo" lang="it"><strong>{oblikuj(n["delo"])}</strong></p>')
        b.append(f'<div lang="it">{odstavki(n["navodilo"])}</div>')
        if n["teme"]:
            b.append('<ol lang="it">' + "".join(f"<li>{oblikuj(t)}</li>" for t in n["teme"]) + "</ol>")
        b.append(f'<p>Obseg: {n["besede"]} besed.</p>')
        oznaka = f'{del_}) Tema ({n["besede"]} parole)' if not n["delo"] else f'{del_}) Tema letteraria ({n["besede"]} parole)'
        merila = MERILA_B_VR if n["delo"] else MERILA_B
        rezultat = (f'Sestavek ({n["besede"]} besed) z jasnim stališčem, argumenti in primeri'
                    + (f' iz dela {oblikuj(n["delo"])}' if n["delo"] else "") + ".")
    razlaga = ('<div class="mn-zakaj"><h5>Kako se ocenjuje</h5><ul>' + "".join(f"<li>{oblikuj(m)}</li>" for m in merila) + "</ul></div>"
               + '<h5 class="pis-podnaslov">Načrt po korakih</h5>' + rokopis(n["koraki"]))
    return {
        "oznaka": oznaka,
        "poglavje": ["pisno_sporocanje_it"],
        "snov": SNOV.format(p="pisno_sporocanje_it"),
        "snovNaslov": NASLOVI_SNOVI["pisno_sporocanje_it"],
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
                cas, opis = "približno 20 minut", f"Dva dela, A in B, vsako besedilo slišiš dvakrat, {vsota} točk."
            else:
                cas, opis = "90 minut (30 + 60)", f"Dva pisna sestavka, {vsota} točk."
            cas = ns.get("CAS", {}).get((kljuc, st), cas)
            opis_roka = f"{rok} rok {leto}, {raven} raven"
            pole.append({
                "id": f"ric-italijanscina-{raven}-{leto}-{rok}-{st}",
                "predmet": "italijanscina", "raven": raven, "leto": leto, "rok": rok, "izvedba": 1,
                "stevilka": st, "datum": datum,
                "naslov": f"Italijanščina, {raven} raven, {rok} rok {leto}, izpitna pola {st}: {NASLOVI_POL[st]}",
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
