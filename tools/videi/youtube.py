"""Seznam videov na YouTubu: public/videi/youtube.json (ključ → YouTube ID ali povezava; "" = še ni naložen).

Ključ je pot videa brez končnice in teme, npr. "slovenscina/srednji_vek/sklop-1" ali
"matematika/matura/<pola>/A1". Nove videe (render.js + compose.py) ustvariš lokalno v public/videi/
(git jih ne shranjuje), jih naložiš na YouTube in ID vpišeš k ključu.
"""
import json
import os
import re

KOREN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
POT = os.path.join(KOREN, "public", "videi", "youtube.json")
_nar = lambda k: [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", k)]


def preberi():
    try:
        return json.load(open(POT, encoding="utf-8"))
    except FileNotFoundError:
        return {}


def zapisi(idji):
    with open(POT, "w", encoding="utf-8") as f:
        json.dump({k: idji[k] for k in sorted(idji, key=_nar)}, f, ensure_ascii=False, indent=1)
        f.write("\n")


def lokalni(kljuc):
    """Ali sta lokalno (po renderju) obe različici videa."""
    return all(os.path.exists(os.path.join(KOREN, "public", "videi", f"{kljuc}-{t}.mp4")) for t in ("svetla", "temna"))


def prostor(kljuc):
    """Prostor za video na strani z razlago (napolni ga components.js)."""
    return f'<div class="sklop-video" data-yt="{kljuc}" hidden></div><!-- /sklop-video -->'
