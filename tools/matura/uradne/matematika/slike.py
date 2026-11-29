# Slike k pravim polam matematike (narisane na novo kot SVG, podatki so z uradnih pol RIC).
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "matematika-arhiv"))
from lib import svg, krivulja, tocka, mreza, MODRA, RDECA  # noqa: E402,F401

PI_OZN = {-6: "−3π", -5: "−5π/2", -4: "−2π", -3: "−3π/2", -2: "−π", -1: "−π/2", 1: "π/2", 2: "π", 3: "3π/2", 4: "2π", 5: "5π/2", 6: "3π"}


def trig_graf(funkcije, xr, yr, korak_pol=1, sirina=480, visina=210, prazen=False, opis="Graf funkcije", risbe=None):
    """Koordinatni sistem z oznakami π/2 na abscisi. xr v enotah π/2, yr v enotah. funkcije: [(f, barva)], f(x) z x v radianih."""
    x0, x1 = xr
    y0, y1 = yr
    L, T, W, H = 14, 10, sirina - 28, visina - 24
    X = lambda t: L + (t - x0) / (x1 - x0) * W  # t v enotah π/2
    Y = lambda y: T + (y1 - y) / (y1 - y0) * H
    d = []
    for i in range(math.ceil(x0), math.floor(x1) + 1, korak_pol):
        d.append(f'<line x1="{X(i):.1f}" y1="{T}" x2="{X(i):.1f}" y2="{T + H}" stroke="currentColor" stroke-opacity="0.15" stroke-dasharray="4 3"/>')
        if i:
            d.append(f'<text x="{X(i):.1f}" y="{Y(0) + 14:.1f}" font-size="10" text-anchor="middle" fill="currentColor">{PI_OZN.get(i, "")}</text>')
    for j in range(math.ceil(y0), math.floor(y1) + 1):
        d.append(f'<line x1="{L}" y1="{Y(j):.1f}" x2="{L + W}" y2="{Y(j):.1f}" stroke="currentColor" stroke-opacity="0.15" stroke-dasharray="4 3"/>')
    d.append(f'<line x1="{L}" y1="{Y(0):.1f}" x2="{L + W}" y2="{Y(0):.1f}" stroke="currentColor" stroke-opacity="0.8"/>')
    d.append(f'<line x1="{X(0):.1f}" y1="{T}" x2="{X(0):.1f}" y2="{T + H}" stroke="currentColor" stroke-opacity="0.8"/>')
    d.append(f'<text x="{X(0) - 5:.1f}" y="{Y(1) + 4:.1f}" font-size="10" text-anchor="end" fill="currentColor">1</text>')
    d.append(f'<text x="{X(0) - 5:.1f}" y="{Y(0) + 13:.1f}" font-size="10" text-anchor="end" fill="currentColor">0</text>')
    d.append(f'<text x="{L + W - 2}" y="{Y(0) - 5:.1f}" font-size="12" text-anchor="end" fill="currentColor">x</text>')
    d.append(f'<text x="{X(0) + 5:.1f}" y="{T + 10}" font-size="12" fill="currentColor">y</text>')
    if not prazen:
        for f, barva in funkcije:
            d.append(krivulja(X, Y, lambda t: f(t * math.pi / 2), x0, x1, barva, 600))
    if risbe:
        d.append(risbe(X, Y))
    return svg(sirina, visina, "".join(d), opis)


def venn(elementi_a, elementi_ab, elementi_b, zunaj):
    """Vennov diagram dveh množic v univerzalni množici. elementi: [(x, y, napis)]."""
    d = ['<rect x="4" y="4" width="332" height="196" fill="none" stroke="currentColor"/>',
         '<circle cx="130" cy="104" r="78" fill="none" stroke="currentColor"/>',
         '<circle cx="210" cy="104" r="78" fill="none" stroke="currentColor"/>',
         '<text x="44" y="42" font-size="15" font-style="italic" fill="currentColor">𝒜</text>',
         '<text x="282" y="42" font-size="15" font-style="italic" fill="currentColor">ℬ</text>',
         '<text x="312" y="24" font-size="15" font-style="italic" fill="currentColor">𝒰</text>']
    for x, y, s in elementi_a + elementi_ab + elementi_b + zunaj:
        d.append(f'<text x="{x}" y="{y}" font-size="15" text-anchor="middle" fill="currentColor">{s}</text>')
    return svg(340, 204, "".join(d), "Vennov diagram")


def poligon(tocke, napisi=(), sirina=300, visina=240, polnilo=False, crtkano=()):
    """Lik iz točk v koordinatah slike (0..sirina, 0..visina)."""
    pts = " ".join(f"{x},{y}" for x, y in tocke)
    fill = 'fill="currentColor" fill-opacity="0.12"' if polnilo else 'fill="none"'
    d = [f'<polygon points="{pts}" {fill} stroke="currentColor" stroke-width="1.6"/>']
    for (x1, y1, x2, y2) in crtkano:
        d.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="currentColor" stroke-dasharray="5 4"/>')
    for x, y in tocke:
        d.append(f'<circle cx="{x}" cy="{y}" r="2.5" fill="currentColor"/>')
    for x, y, s in napisi:
        d.append(f'<text x="{x}" y="{y}" font-size="13" fill="currentColor">{s}</text>')
    return svg(sirina, visina, "".join(d), "Slika k nalogi")
