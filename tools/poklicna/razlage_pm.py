# python3 tools/poklicna/razlage_pm.py [predmet ...]
# Strani z razlago za predmete poklicne mature iz predmeti_pm/ (italijanščina in madžarščina kot
# prvi predmet ter drugi, strokovni predmeti). Vse vsebine so lastne (predmeti nimajo para na splošni
# maturi): vsako podpoglavje D() postane lasten sklop, sestavi ga razlage_mat.zgradi.
import html
import os
import re
import sys

from razlage_slo import sklop, tip
import razlage_mat as rm
from predmeti_pm import vsi

KOREN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")


def vrstica(t):
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    return t


def besedilo(t):
    """Preprost zapis (glej predmeti_pm/__init__.py) v HTML teorije sklopa."""
    out = []
    for blok in re.split(r"\n\s*\n", t.strip("\n")):
        vrstice = [v.strip() for v in blok.strip().split("\n")]
        if vrstice[0].startswith("## "):
            out.append(f"            <h4>{vrstica(vrstice[0][3:])}</h4>")
            vrstice = vrstice[1:]
            if not vrstice:
                continue
        if all(v.startswith("- ") for v in vrstice):
            li = "".join(f"\n              <li>{vrstica(v[2:])}</li>" for v in vrstice)
            out.append(f"            <ul>{li}\n            </ul>")
        elif all(v.startswith("|") for v in vrstice):
            celice = [[c.strip() for c in v.strip("|").split("|")] for v in vrstice]
            glava = "".join(f"<th>{vrstica(c)}</th>" for c in celice[0])
            telo = "".join("\n                  <tr>" + "".join(f"<td>{vrstica(c)}</td>" for c in r) + "</tr>" for r in celice[1:])
            out.append(f"""            <div class="tabela-wrap">
              <table class="tabela">
                <thead><tr>{glava}</tr></thead>
                <tbody>{telo}
                </tbody>
              </table>
            </div>""")
        elif vrstice[0].startswith("> "):
            out.append(f'            <div class="pazi">{vrstica(" ".join(v.lstrip("> ") for v in vrstice))}</div>')
        else:
            out.append(f"            <p>{vrstica(' '.join(vrstice))}</p>")
    return "\n".join(out)


def sklop_pm(d):
    naslov, podnaslov, teorija, tipi = d
    # tipi so oštevilčeni znotraj sklopa (1, 2 …), zgradi jih preštevilči po vsej strani
    t = "".join(tip(j, n, vrstica(naloga), vrstica(prep), kl, [(vrstica(a), vrstica(b)) for a, b in ko])
                for j, (n, naloga, prep, kl, ko) in enumerate(tipi, 1))
    return sklop(naslov, podnaslov, besedilo(teorija), t)


def brez_vaj(pot):
    """Predmeti s samo snovjo še nimajo nalog in pol: brez razdelka »Vadi naprej«."""
    s = open(pot, encoding="utf-8").read()
    s = re.sub(r'\n        <section class="subsection">\s*<div class="subsection-head">\s*<h2>Vadi naprej</h2>.*?</section>\n', "\n", s, flags=re.S)
    with open(pot, "w", encoding="utf-8") as f:
        f.write(s)


def zgradi_predmet(slug, cfg, poglavja):
    rm.IZHOD = os.path.join(KOREN, "public", "views", slug, "snov")
    rm.PREDMET, rm.SLUG, rm.IZ = cfg["ime"], slug, f"iz {cfg['rod']}"
    rm.DODATEK = cfg.get("dodatek", "")
    rm.POGLAVJA = {p.slug: dict(uvod=p.uvod, sklopi=[("@", sklop_pm(d)) for d in p.deli],
                                cilji=p.cilji, izpit=p.izpit, napake=p.napake) for p in poglavja}
    skupaj = [0, 0]
    for i, p in enumerate(poglavja, 1):
        s, t = rm.zgradi(p.slug, f"4.{i}", html.escape(p.naslov, quote=False), p.opis)
        brez_vaj(os.path.join(rm.IZHOD, p.slug, f"{p.slug}_razlaga.html"))
        skupaj[0] += s
        skupaj[1] += t
    print(f"{slug}: {len(poglavja)} poglavij, {skupaj[0]} podpoglavij, {skupaj[1]} tipov")


if __name__ == "__main__":
    izbrani = set(sys.argv[1:])
    for slug, cfg, poglavja in vsi():
        if not izbrani or slug in izbrani or slug.removeprefix("poklicna_") in izbrani:
            zgradi_predmet(slug, cfg, poglavja)
