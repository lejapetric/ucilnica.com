"""Nalogam v api/data/matura*.json doda polje "video" (ključ v public/videi/youtube.json), če ima
<predmet>/matura/<pola>/<naloga> ključ v youtube.json ali lokalni video
public/videi/<predmet>/matura/<pola>/<naloga>-{svetla,temna}.mp4. Nov ključ zapiše v youtube.json.

python3 tools/videi/vstavi_matura.py api/data/matura.json
"""
import json, sys
from youtube import preberi, zapisi, lokalni

pot = sys.argv[1]
pole = json.load(open(pot, encoding='utf-8'))
idji = preberi()
n = 0
for p in pole:
    for x in p['naloge']:
        kljuc = f"{p['predmet']}/matura/{p['id']}/{x['id']}"
        if kljuc in idji or lokalni(kljuc):
            idji.setdefault(kljuc, '')
            x['video'] = kljuc; n += 1
        else:
            x.pop('video', None)
open(pot, 'w', encoding='utf-8').write(json.dumps(pole, ensure_ascii=False, indent=2) + '\n')
zapisi(idji)
print(f'{pot}: {n} nalog z videom')
