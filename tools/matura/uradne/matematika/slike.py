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


def krivulja_omejena(X, Y, f, a, b, ymin, ymax, barva=MODRA, n=600):
    """Graf funkcije na [a, b], ki ga odreže tam, kjer f ni definirana ali je zunaj [ymin, ymax] (poli)."""
    deli, cur = [], []
    for i in range(n + 1):
        x = a + (b - a) * i / n
        try:
            y = f(x)
        except (ZeroDivisionError, ValueError):
            y = None
        if y is None or not (ymin <= y <= ymax):
            if len(cur) > 1:
                deli.append(cur)
            cur = []
        else:
            cur.append(f"{X(x):.1f},{Y(y):.1f}")
    if len(cur) > 1:
        deli.append(cur)
    return "".join(f'<polyline points="{" ".join(c)}" fill="none" stroke="{barva}" stroke-width="2"/>' for c in deli)


def crta(X, Y, x1, y1, x2, y2, barva="currentColor", crtkano=False, debelina=1.5):
    dash = ' stroke-dasharray="5 4"' if crtkano else ""
    return f'<line x1="{X(x1):.1f}" y1="{Y(y1):.1f}" x2="{X(x2):.1f}" y2="{Y(y2):.1f}" stroke="{barva}" stroke-width="{debelina}"{dash}/>'


def lok(cx, cy, r, a1, a2):
    """Lok kota v koordinatah slike (os y navzdol); a1, a2 v stopinjah, merjeno matematično (v nasprotni smeri urinega kazalca)."""
    x1, y1 = cx + r * math.cos(math.radians(a1)), cy - r * math.sin(math.radians(a1))
    x2, y2 = cx + r * math.cos(math.radians(a2)), cy - r * math.sin(math.radians(a2))
    velik = 1 if (a2 - a1) % 360 > 180 else 0
    return f'<path d="M{x1:.1f},{y1:.1f} A{r},{r} 0 {velik} 0 {x2:.1f},{y2:.1f}" fill="none" stroke="currentColor"/>'


def puscica(X, Y, x1, y1, x2, y2, napis="", nx=None, ny=None, barva=MODRA, crtkano=False):
    """Vektor od (x1, y1) do (x2, y2) v koordinatah mreže, z ostjo in oznako pri (nx, ny)."""
    a, b, c, d = X(x1), Y(y1), X(x2), Y(y2)
    kot = math.atan2(d - b, c - a)
    k1 = (c - 9 * math.cos(kot - 0.4), d - 9 * math.sin(kot - 0.4))
    k2 = (c - 9 * math.cos(kot + 0.4), d - 9 * math.sin(kot + 0.4))
    dash = ' stroke-dasharray="5 4"' if crtkano else ""
    t = (f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="{barva}" stroke-width="2"{dash}/>'
         f'<polygon points="{c:.1f},{d:.1f} {k1[0]:.1f},{k1[1]:.1f} {k2[0]:.1f},{k2[1]:.1f}" fill="{barva}"/>')
    if napis:
        t += f'<text x="{X(nx):.1f}" y="{Y(ny):.1f}" font-size="13" font-style="italic" fill="currentColor">{napis}</text>'
    return t


def kot_lok(c, p1, p2, r=18):
    """Lok kota z vrhom c med poltrakoma proti p1 in p2 (koordinate slike, os y navzdol), manjši od 180°."""
    a1 = math.degrees(math.atan2(c[1] - p1[1], p1[0] - c[0]))
    a2 = math.degrees(math.atan2(c[1] - p2[1], p2[0] - c[0]))
    if (a2 - a1) % 360 > 180:
        a1, a2 = a2, a1
    return lok(c[0], c[1], r, a1, a2)


def stevilska_premica(intervali, od=-3, do=7, sirina=360):
    """Številska premica; intervali: [(a, b, zaprt_a, zaprt_b, barva)], a ali b je lahko None (neskončno)."""
    L, R, y = 20, sirina - 20, 30
    X = lambda x: L + (x - od) / (do - od) * (R - L)
    d = [f'<line x1="{L - 10}" y1="{y}" x2="{R + 10}" y2="{y}" stroke="currentColor"/>']
    for i in range(od, do + 1):
        d.append(f'<line x1="{X(i):.1f}" y1="{y - 4}" x2="{X(i):.1f}" y2="{y + 4}" stroke="currentColor"/>'
                 f'<text x="{X(i):.1f}" y="{y + 18}" font-size="11" text-anchor="middle" fill="currentColor">{str(i).replace("-", "−")}</text>')
    for a, b, za, zb, barva in intervali:
        xa = (X(a) + (0 if za else 4)) if a is not None else L - 10
        xb = (X(b) - (0 if zb else 4)) if b is not None else R + 10
        d.append(f'<line x1="{xa:.1f}" y1="{y}" x2="{xb:.1f}" y2="{y}" stroke="{barva}" stroke-width="4"/>')
        for v, z in ((a, za), (b, zb)):
            if v is not None:
                d.append(f'<circle cx="{X(v):.1f}" cy="{y}" r="4" fill="{barva if z else "none"}" stroke="{barva}" stroke-width="2"/>')
    return svg(sirina, 50, "".join(d), "Številska premica")
