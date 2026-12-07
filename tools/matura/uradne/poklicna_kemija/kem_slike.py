# Preproste kemijske risbe za prave pole poklicne mature iz kemije (naše risbe namesto slik iz uradnih pol).
import math

_T = 'font-family="inherit" fill="currentColor"'


def _svg(w, h, telo, opis):
    return (f'<svg class="mn-slika" viewBox="0 0 {w} {h}" width="{w}" style="max-width:100%;height:auto" role="img" '
            f'aria-label="{opis}"><title>{opis}</title>{telo}</svg>')


def molekula(atomi, vezi, opis="Strukturna formula", rob=16):
    """atomi: [(x, y, oznaka)] (oznaka "" je ogljikov atom v skeletni formuli), vezi: [(i, j)] ali [(i, j, red)]."""
    xs = [a[0] for a in atomi]
    ys = [a[1] for a in atomi]
    x0, y0 = min(xs) - rob, min(ys) - rob
    w, h = max(xs) - x0 + rob, max(ys) - y0 + rob
    d = []
    for v in vezi:
        i, j, red = (*v, 1)[:3]
        (x1, y1, a), (x2, y2, b) = atomi[i][:3], atomi[j][:3]
        dx, dy = x2 - x1, y2 - y1
        L = math.hypot(dx, dy) or 1
        ux, uy = dx / L, dy / L
        s1 = 9 if a else 0
        s2 = 9 if b else 0
        ax, ay, bx, by = x1 + ux * s1, y1 + uy * s1, x2 - ux * s2, y2 - uy * s2
        px, py = -uy * 3.2, ux * 3.2
        zamiki = {1: [0], 2: [-1, 1], 3: [-1.6, 0, 1.6]}[red]
        for z in zamiki:
            d.append(f'<line x1="{ax + px * z - x0:.1f}" y1="{ay + py * z - y0:.1f}" x2="{bx + px * z - x0:.1f}" y2="{by + py * z - y0:.1f}" stroke="currentColor" stroke-width="1.4"/>')
    for x, y, a, *_ in atomi:
        if a:
            d.append(f'<text x="{x - x0:.1f}" y="{y - y0 + 4.5:.1f}" font-size="13" text-anchor="middle" {_T}>{a}</text>')
    return _svg(round(w), round(h), "".join(d), opis)


def veriga(n, zacetek=(0, 0), korak=26, gor=True):
    """Koordinate cikcak verige z n ogljikovimi atomi (za skeletne formule)."""
    x, y = zacetek
    return [(x + i * korak, y + (0 if (i % 2 == 0) == gor else -15)) for i in range(n)]


def fischer(vrh, vrstice, dno, opis="Fischerjeva projekcijska formula"):
    """vrh, dno: skupini na koncu verige; vrstice: [(levo, desno)] za kiralne ogljikove atome."""
    h = 40 + 34 * len(vrstice) + 30
    d = [f'<text x="90" y="20" font-size="13" text-anchor="middle" {_T}>{vrh}</text>']
    y = 34
    d.append(f'<line x1="90" y1="26" x2="90" y2="{34 + 34 * len(vrstice)}" stroke="currentColor" stroke-width="1.4"/>')
    for l, r in vrstice:
        y += 17
        d.append(f'<line x1="52" y1="{y}" x2="128" y2="{y}" stroke="currentColor" stroke-width="1.4"/>')
        d.append(f'<text x="48" y="{y + 4.5}" font-size="13" text-anchor="end" {_T}>{l}</text>')
        d.append(f'<text x="132" y="{y + 4.5}" font-size="13" text-anchor="start" {_T}>{r}</text>')
        y += 17
    d.append(f'<text x="90" y="{y + 18}" font-size="13" text-anchor="middle" {_T}>{dno}</text>')
    return _svg(200, h, "".join(d), opis)


def shema(levo, pogoji="", desno="?", pod=""):
    """Reakcijska shema v eni vrstici; levo/desno sta besedilo ali SVG, pogoji so nad puščico."""
    puscica = (f'<span style="display:inline-flex;flex-direction:column;align-items:center;margin:0 .6em;font-size:.85em">'
               f'<span>{pogoji}</span><span style="font-size:1.6em;line-height:.8">⟶</span><span>{pod}</span></span>')
    return f'<div class="kem-shema" style="display:flex;align-items:center;flex-wrap:wrap;margin:.5em 0">{levo}{puscica}{desno}</div>'


def celica(oznake=True, opis="Elektrolitska celica"):
    """Elektrolitska celica: 1 elektroda na negativnem polu, 2 vir napetosti, 3 elektroda na pozitivnem polu, 4 elektrolit."""
    d = [f'<rect x="40" y="70" width="200" height="120" rx="6" fill="#4F46E5" fill-opacity="0.08" stroke="currentColor"/>',
         f'<rect x="40" y="95" width="200" height="95" fill="#4F46E5" fill-opacity="0.15"/>',
         f'<rect x="90" y="85" width="18" height="80" fill="#888"/>', f'<rect x="172" y="85" width="18" height="80" fill="#888"/>',
         f'<rect x="85" y="12" width="110" height="34" fill="none" stroke="currentColor"/>',
         f'<text x="105" y="35" font-size="16" text-anchor="middle" {_T}>−</text><text x="175" y="35" font-size="16" text-anchor="middle" {_T}>+</text>',
         '<line x1="99" y1="46" x2="99" y2="85" stroke="currentColor"/><line x1="181" y1="46" x2="181" y2="85" stroke="currentColor"/>']
    if oznake:
        d += [f'<line x1="70" y1="120" x2="90" y2="120" stroke="currentColor"/><text x="62" y="124" font-size="12" text-anchor="end" {_T}>1</text>',
              f'<line x1="195" y1="22" x2="215" y2="22" stroke="currentColor"/><text x="220" y="26" font-size="12" {_T}>2</text>',
              f'<line x1="190" y1="115" x2="250" y2="115" stroke="currentColor"/><text x="255" y="119" font-size="12" {_T}>3</text>',
              f'<line x1="215" y1="160" x2="250" y2="160" stroke="currentColor"/><text x="255" y="164" font-size="12" {_T}>4</text>']
    return _svg(280, 200, "".join(d), opis)
