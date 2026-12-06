"""Doda prostore za video (YouTube) sklopom razlag poklicne mature, ki nimajo videa splošne mature.

Sklopi, prevzeti iz razlag splošne mature, že nosijo prostor z videom splošne mature.
Za lastne sklope poklicne mature (ključ poklicna_<predmet>/<slug>/sklop-N v public/videi/youtube.json
ali lokalni video public/videi/poklicna_<predmet>/<slug>/sklop-N-{svetla,temna}.mp4)
doda prostor pod glavo sklopa; obstoječih ne spreminja.

python3 tools/poklicna/videi_pm.py <pot do razlaga.html> poklicna_kemija/<slug>
"""
import os
import re
import sys

KOREN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
sys.path.insert(0, os.path.join(KOREN, "tools", "videi"))
from youtube import preberi, zapisi, lokalni, prostor  # noqa: E402


def vstavi(html_path, pot):
    html = open(html_path, encoding="utf-8").read()
    n = 0
    idji = preberi()

    def zamenjaj(m):
        nonlocal n
        if m.group(2):
            return m.group(0)
        kljuc = f"{pot}/{m.group(1)}"
        if kljuc not in idji and not lokalni(kljuc):
            return m.group(0)
        idji.setdefault(kljuc, "")
        n += 1
        return m.group(0) + "\n          " + prostor(kljuc)

    html = re.sub(r'<section class="sklop[^"]*" id="(sklop-[\w-]+)">\s*<header class="sklop-header">.*?</header>(?=(\s*<div class="sklop-video"[ >])?)',
                  zamenjaj, html, flags=re.S)
    open(html_path, "w", encoding="utf-8").write(html)
    zapisi(idji)
    return n


if __name__ == "__main__":
    print(f"{sys.argv[1]}: {vstavi(sys.argv[1], sys.argv[2])} videov")
