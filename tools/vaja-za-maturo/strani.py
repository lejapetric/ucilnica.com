# python3 tools/vaja-za-maturo/strani.py [predmet ...]
#
# Matura ima pri vsakem predmetu tri dele:
#   matura/pole/          Maturitetne pole: prave pole RIC z rešitvami in postopki (api/data/uradne/<predmet>.json)
#   matura/po_snovi/      Maturitetne naloge po snovi: naloge pravih pol, razvrščene po snovi
#   matura/vaja/pole/     Vaja za maturo: vadbene pole Učilnica.com (malo spremenjene naloge prejšnjih let),
#   matura/vaja/po_snovi/   po letih in po snovi (api/data/matura*.json)
#
# Skripta iz strani matura/pole in matura/po_snovi ustvari strani matura/vaja/... (data-vrsta="vadbena")
# in na straneh pravih pol ter na matura.html doda opis in povezavo na vajo. Lahko se zažene večkrat:
# strani vaje vedno ustvari na novo, strani pravih pol pa spremeni le enkrat (oznaka vaja-za-maturo).
# Brez argumentov obdela vse predmete, ki imajo matura/pole/pole.html.
import os
import re
import sys

KOREN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
VIEWS = os.path.join(KOREN, "public", "views")
STRANI = ["pole/pole.html", "pole/leto.html", "po_snovi/po_snovi.html", "po_snovi/naloge.html"]
OZNAKA = "<!-- vaja-za-maturo -->"

AVTORSTVO_URADNE = (
    '<strong>Avtorstvo:</strong> Maturitetne pole in naloge izdaja Državni izpitni center (RIC), ki ima nanje vse '
    'avtorske pravice. Objavljamo jih z dovoljenjem RIC; izvirne pole in navodila za ocenjevanje so na '
    '<a href="https://www.ric.si/" target="_blank" rel="noopener">ric.si</a>. '
    "Rešitve, postopki in razlage so delo Učilnica.com."
)


AVTORSTVO_VAJE = (
    "<strong>Avtorstvo:</strong> Vadbene pole so delo Učilnica.com: zgradba, vrsta nalog in točkovanje sledijo "
    "polam preteklih matur, naloge, besedila, podatki, rešitve in postopki so spremenjeni ali naši. Prave pole izdaja "
    'Državni izpitni center (RIC), ki ima nanje vse avtorske pravice (<a href="https://www.ric.si/" target="_blank" '
    'rel="noopener">ric.si</a>).'
)


def beri(pot):
    with open(pot, encoding="utf-8") as f:
        return f.read()


def pisi(pot, besedilo):
    os.makedirs(os.path.dirname(pot), exist_ok=True)
    with open(pot, "w", encoding="utf-8") as f:
        f.write(besedilo)


def pas_vaja(predmet):
    return (
        f'{OZNAKA}\n        <div class="note-band">\n          <p>\n'
        "            <strong>Vaja za maturo:</strong> vadbene pole Učilnica.com. Naloge so iz preteklih matur, a malo "
        "spremenjene (druga števila, besedila in podatki), zato jih lahko rešiš še enkrat, ko prave pole že poznaš. "
        f'Prave pole so pod <a href="/views/{predmet}/matura/pole/pole.html">Maturitetne pole</a>.\n'
        "          </p>\n        </div>\n"
    )


def pas_uradne(predmet):
    return (
        f'{OZNAKA}\n        <div class="note-band">\n          <p>\n'
        "            <strong>Prave maturitetne pole:</strong> izvirne naloge Državnega izpitnega centra (RIC) z rešitvami "
        "in postopki. Za dodatno vajo so pod "
        f'<a href="/views/{predmet}/matura/vaja/pole/pole.html">Vaja za maturo</a> vadbene pole z malo spremenjenimi nalogami.\n'
        "          </p>\n        </div>\n"
    )


def stran_vaje(predmet, html):
    html = html.replace(f"/views/{predmet}/matura/pole/", f"/views/{predmet}/matura/vaja/pole/")
    html = html.replace(f"/views/{predmet}/matura/po_snovi/", f"/views/{predmet}/matura/vaja/po_snovi/")
    html = re.sub(r'(<div id="matura"[^>]*?)\s*data-vrsta="[a-z]+"', r"\1", html)
    html = re.sub(r'(<div id="matura"[^>]*data-predmet="[a-z_]+")', r'\1 data-vrsta="vadbena"', html)
    html = re.sub(r'(<span class="page-eyebrow">[^<]*?) · Matura', r"\1 · Matura · Vaja za maturo", html, count=1)
    html = html.replace("· Maturitetne pole</span>", "· Vadbene pole</span>")
    html = html.replace("· Maturitetne naloge po snovi</span>", "· Vadbene naloge po snovi</span>")
    html = re.sub(r"<strong>Avtorstvo:</strong>.*?(?=\s*</p>)", AVTORSTVO_VAJE, html, count=1, flags=re.S)
    html = html.replace("<h1>Maturitetne pole</h1>", "<h1>Vadbene pole</h1>")
    html = html.replace("<h1>Vse maturitetne pole</h1>", "<h1>Vse vadbene pole</h1>")
    html = html.replace("<h1>Maturitetne naloge po snovi</h1>", "<h1>Vadbene naloge po snovi</h1>")
    html = re.sub(r"<title>([^<|]*?)\s*\|", lambda m: f"<title>{m.group(1)} (vaja za maturo) |", html, count=1)
    html = html.replace(OZNAKA, "")
    # Pas o vaji takoj pod glavo strani (pas pravih pol, če je bil v izvirniku, odstranimo)
    html = re.sub(r'\s*<div class="note-band">\s*<p>\s*<strong>Prave maturitetne pole:</strong>.*?</div>\n', "\n", html, flags=re.S)
    html = html.replace("</header>\n", "</header>\n\n        " + pas_vaja(predmet), 1)
    return html


def stran_uradnih(predmet, html):
    if OZNAKA in html:
        return html
    html = re.sub(
        r"<strong>Avtorstvo:</strong>.*?(?=\s*</p>)", AVTORSTVO_URADNE, html, count=1, flags=re.S
    )
    html = html.replace("<p>Vadbene pole po letih.", "<p>Prave pole RIC po letih.")
    return html.replace("</header>\n", "</header>\n\n        " + pas_uradne(predmet), 1)


def kartica_vaje(predmet):
    return (
        f"            {OZNAKA}\n"
        '            <div class="info-card">\n'
        "              <h3>Vaja za maturo</h3>\n"
        "              <p>\n"
        "                Vadbene pole Učilnica.com: naloge prejšnjih let, malo spremenjene, da lahko vadiš še naprej.\n"
        "                Razdeljene so po polah in po snovi, z rešitvami in postopki.\n"
        "              </p>\n"
        "              <ul>\n"
        f'                <li><a href="/views/{predmet}/matura/vaja/pole/pole.html">Vadbene pole po letih</a></li>\n'
        f'                <li><a href="/views/{predmet}/matura/vaja/po_snovi/po_snovi.html">Vadbene naloge po snovi</a></li>\n'
        "              </ul>\n"
        "            </div>\n"
    )


def matura_html(predmet, html):
    if OZNAKA in html:
        return html
    # Kartica »Vaja za maturo« za kartico »Maturitetne naloge po snovi«
    m = re.search(r'(<div class="info-card">\s*<h3>Maturitetne naloge po snovi</h3>.*?</div>\n)', html, flags=re.S)
    if not m:
        print(f"  {predmet}: matura.html nima kartice »Maturitetne naloge po snovi«, kartico vaje dodaj ročno")
        return html
    html = html[: m.end()] + "\n" + kartica_vaje(predmet) + html[m.end():]
    html = re.sub(
        r"(<h3>Maturitetne pole</h3>\s*<p>)\s*Vadbene pole v zgradbi poklicne mature",
        r"\1Prave pole poklicne mature (RIC) z rešitvami in postopki",
        html,
    )
    html = html.replace("Pole na Učilnica.com so vadbene: zgradba, vrsta nalog in točkovanje sledijo uradnim polam, besedila in rešitve so naši.",
                        "Pod Maturitetne pole so prave pole RIC (objavljene z dovoljenjem RIC), pod Vaja za maturo pa vadbene pole Učilnica.com.")
    return html


def obdelaj(predmet):
    osnova = os.path.join(VIEWS, predmet, "matura")
    if not os.path.exists(os.path.join(osnova, "pole", "pole.html")):
        print(f"  {predmet}: ni strani matura/pole, preskočim")
        return
    for stran in STRANI:
        izvor = os.path.join(osnova, stran)
        if not os.path.exists(izvor):
            continue
        html = beri(izvor)
        pisi(os.path.join(osnova, "vaja", stran), stran_vaje(predmet, html))
        pisi(izvor, stran_uradnih(predmet, html))
    pot = os.path.join(osnova, "matura.html")
    if os.path.exists(pot):
        pisi(pot, matura_html(predmet, beri(pot)))
    print(f"  {predmet}: OK")


if __name__ == "__main__":
    predmeti = sys.argv[1:] or sorted(
        p for p in os.listdir(VIEWS) if os.path.exists(os.path.join(VIEWS, p, "matura", "pole", "pole.html"))
    )
    for p in predmeti:
        obdelaj(p)
