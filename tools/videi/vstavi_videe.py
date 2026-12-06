"""Vstavi prostore za video razlage (YouTube) v strani z razlago snovi.

Za vsak sklop (<section class="sklop" id="sklop-N">), ki ima ključ <pot>/sklop-N v
public/videi/youtube.json ali lokalni video public/videi/<pot>/sklop-N-{svetla,temna}.mp4, doda
prostor takoj pod glavo sklopa; nov ključ zapiše v youtube.json (brez ID-ja, dokler ga ne naložiš).
Video se na strani pokaže, ko ima ključ ID. Skripto lahko poganjaš večkrat: obstoječe prostore zamenja.

python3 tools/videi/vstavi_videe.py public/views/matematika/snov/vektorji_ravnina_prostor/vektorji_ravnina_prostor_razlaga.html matematika/vektorji_ravnina_prostor
"""
import re, sys
from youtube import preberi, zapisi, lokalni, prostor

html_path, pot = sys.argv[1], sys.argv[2]
html = open(html_path, encoding='utf-8').read()
idji = preberi()

# odstrani stare predvajalnike in prostore
html = re.sub(r'\n?\s*<div class="sklop-video"[^>]*>.*?</div><!-- /sklop-video -->', '', html, flags=re.S)

n = 0
def vstavi(m):
    global n
    kljuc = f'{pot}/{m.group(1)}'
    if kljuc not in idji and not lokalni(kljuc):
        return m.group(0)
    idji.setdefault(kljuc, '')
    n += 1
    return m.group(0) + '\n          ' + prostor(kljuc)

html = re.sub(r'<section class="sklop[^"]*" id="(sklop-[\w-]+)">\s*<header class="sklop-header">.*?</header>', vstavi, html, flags=re.S)
open(html_path, 'w', encoding='utf-8').write(html)
zapisi(idji)
print(f'{html_path}: {n} videov')
