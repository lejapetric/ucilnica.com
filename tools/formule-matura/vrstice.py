import sys,re,html
from xml.etree import ElementTree as ET
t=open(sys.argv[1],encoding='utf8').read()
t=re.sub(r'<!DOCTYPE[^>]*>','',t); t=t.replace('xmlns="http://www.w3.org/1999/xhtml"','')
t=re.sub(r'<meta[^>]*>','',t)
root=ET.fromstring(t)
for pi,page in enumerate(root.iter('page')):
    W=float(page.get('width'));H=float(page.get('height'))
    print('PAGE',pi,W,H)
    for line in page.iter('line'):
        ws=[w.text for w in line.iter('word')]
        s=' '.join(x for x in ws if x)
        if 'Scientia' in s or 'sivo' in s: continue
        print(f"{float(line.get('xMin')):.0f} {float(line.get('yMin')):.0f} {float(line.get('xMax')):.0f} {float(line.get('yMax')):.0f} | {s[:70]}")
