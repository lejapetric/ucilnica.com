# Skupne risbe za poklicno maturo iz matematike.
from lib import svg, MODRA


def stolpicni(kategorije, vrednosti, os_y, ymax, korak, sirina=420, visina=230):
    L, B, T = 40, 36, 14
    W, H = sirina - L - 10, visina - B - T
    d = [f'<line x1="{L}" y1="{T}" x2="{L}" y2="{T + H}" stroke="currentColor"/>', f'<line x1="{L}" y1="{T + H}" x2="{L + W}" y2="{T + H}" stroke="currentColor"/>']
    for v in range(0, ymax + 1, korak):
        y = T + H - v / ymax * H
        d.append(f'<line x1="{L - 3}" y1="{y:.1f}" x2="{L + W}" y2="{y:.1f}" stroke="currentColor" stroke-opacity="0.12"/>')
        d.append(f'<text x="{L - 6}" y="{y + 3.5:.1f}" font-size="10" text-anchor="end" fill="currentColor">{v}</text>')
    s = W / len(kategorije)
    for i, (k, v) in enumerate(zip(kategorije, vrednosti)):
        x = L + i * s + s * 0.2
        h = v / ymax * H
        d.append(f'<rect x="{x:.1f}" y="{T + H - h:.1f}" width="{s * 0.6:.1f}" height="{h:.1f}" fill="{MODRA}" fill-opacity="0.75"/>')
        d.append(f'<text x="{x + s * 0.3:.1f}" y="{T + H + 14}" font-size="10" text-anchor="middle" fill="currentColor">{k}</text>')
    d.append(f'<text x="{L + 4}" y="{T - 3}" font-size="10" fill="currentColor">{os_y}</text>')
    return svg(sirina, visina, "".join(d), "Stolpčni diagram")


def krozni(deli, r=80, barve=("#4a6fd1", "#e07b39", "#4caf7a", "#b04fb0", "#c9b037", "#888888")):
    """Krožni diagram; deli: [(napis, vrednost)]."""
    import math
    vsota = sum(v for _, v in deli)
    cx, cy = r + 10, r + 10
    d, kot = [], -90.0
    for i, (napis, v) in enumerate(deli):
        k = v / vsota * 360
        a1, a2 = math.radians(kot), math.radians(kot + k)
        x1, y1 = cx + r * math.cos(a1), cy + r * math.sin(a1)
        x2, y2 = cx + r * math.cos(a2), cy + r * math.sin(a2)
        d.append(f'<path d="M{cx},{cy} L{x1:.1f},{y1:.1f} A{r},{r} 0 {1 if k > 180 else 0} 1 {x2:.1f},{y2:.1f} Z" fill="{barve[i % len(barve)]}" fill-opacity="0.8" stroke="#fff"/>')
        d.append(f'<rect x="{2 * r + 30}" y="{14 + i * 20}" width="12" height="12" fill="{barve[i % len(barve)]}" fill-opacity="0.8"/>')
        d.append(f'<text x="{2 * r + 48}" y="{24 + i * 20}" font-size="11" fill="currentColor">{napis} ({k:.1f}°)</text>')
        kot += k
    return svg(2 * r + 300, max(2 * r + 20, 30 + 20 * len(deli)), "".join(d), "Krožni diagram")
