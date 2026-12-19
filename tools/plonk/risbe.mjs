// Ustvari risbe za plonk listke: api/data/plonk/risbe/<ime>.svg.
// Zagon: node tools/plonk/risbe.mjs  (nato node tools/plonk/plonk.mjs)
// V viru plonk listka risbo vstaviš z vrstico »@ <ime> :: napis«.
// Barve in temno temo da snov.css (razredi .s-*), zato SVG nima lastnih barv.
import { writeFileSync, mkdirSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const izhod = join(dirname(fileURLToPath(import.meta.url)), "..", "..", "api", "data", "plonk", "risbe");
mkdirSync(izhod, { recursive: true });
const r1 = (n) => Math.round(n * 10) / 10;

// Koordinatni sistem: svet [x0, x1] × [y0, y1], u px na enoto, rob okoli.
function platno(id, { x0, x1, y0, y1, u, rob = 14, osi = true }) {
  const w = r1((x1 - x0) * u + 2 * rob), h = r1((y1 - y0) * u + 2 * rob);
  const X = (x) => r1(rob + (x - x0) * u), Y = (y) => r1(rob + (y1 - y) * u);
  const deli = [];
  const d = (s) => deli.push(s);
  if (osi) {
    d(`<line class="s-os" x1="${X(x0)}" y1="${Y(0)}" x2="${X(x1) + 6}" y2="${Y(0)}" marker-end="url(#${id}-p)"/>`);
    d(`<line class="s-os" x1="${X(0)}" y1="${Y(y0)}" x2="${X(0)}" y2="${Y(y1) - 6}" marker-end="url(#${id}-p)"/>`);
    d(`<text class="s-os-txt" x="${X(x1) + 2}" y="${Y(0) - 7}" text-anchor="end">x</text>`);
    d(`<text class="s-os-txt" x="${X(0) + 7}" y="${Y(y1) + 4}">y</text>`);
  }
  const api = {
    X, Y, d,
    krivulja(t0, t1, f, cls = "s-k1", n = 160) {
      const t = [];
      for (let i = 0; i <= n; i++) {
        const [x, y] = f(t0 + ((t1 - t0) * i) / n);
        t.push(`${X(x)},${Y(y)}`);
      }
      d(`<path class="${cls}" d="M${t.join("L")}"/>`);
    },
    crta(a, b, cls = "s-pom") { d(`<line class="${cls}" x1="${X(a[0])}" y1="${Y(a[1])}" x2="${X(b[0])}" y2="${Y(b[1])}"/>`); },
    tocka(p, cls = "s-tocka") { d(`<circle class="${cls}" cx="${X(p[0])}" cy="${Y(p[1])}" r="3.6"/>`); },
    // napis ob točki p, zamik v px (dx, dy), sidro start/middle/end
    napis(p, besedilo, cls = "s-txt-b", dx = 0, dy = 0, sidro = "middle") {
      d(`<text class="${cls}" x="${r1(X(p[0]) + dx)}" y="${r1(Y(p[1]) + dy)}" text-anchor="${sidro}">${besedilo}</text>`);
    },
    // oznaka pravega kota v točki p med smerema s1 in s2 (enotska vektorja v svetu)
    pravi(p, s1, s2, vel = 9) {
      const a = [X(p[0]) + s1[0] * vel, Y(p[1]) - s1[1] * vel];
      const c = [X(p[0]) + s2[0] * vel, Y(p[1]) - s2[1] * vel];
      const b = [a[0] + s2[0] * vel, a[1] - s2[1] * vel];
      d(`<path class="s-pom" style="stroke-dasharray:none" d="M${r1(a[0])},${r1(a[1])}L${r1(b[0])},${r1(b[1])}L${r1(c[0])},${r1(c[1])}"/>`);
    },
    svg(oznaka) {
      return `<svg viewBox="0 0 ${w} ${h}" width="${w}" height="${h}" role="img" aria-label="${oznaka}" xmlns="http://www.w3.org/2000/svg">
<defs><marker id="${id}-p" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#5B6178"/></marker></defs>
${deli.join("\n")}
</svg>
`;
    },
  };
  return api;
}

const risbe = {};

// Krožnica (x − p)² + (y − q)² = r²: središče S(p, q), polmer r
risbe.stoznice_kroznica = () => {
  const p = 3, q = 2, r = 2;
  const c = platno("pr-kr", { x0: -0.8, x1: 5.8, y0: -0.55, y1: 4.6, u: 32 });
  c.crta([p, q], [p, 0]); c.crta([p, q], [0, q]);
  c.krivulja(0, 2 * Math.PI, (t) => [p + r * Math.cos(t), q + r * Math.sin(t)]);
  const T = [p + r * Math.cos(0.8), q + r * Math.sin(0.8)];
  c.crta([p, q], T, "s-k2");
  c.tocka([p, q]); c.tocka(T);
  c.napis([p, q], "S(p, q)", "s-txt-b", 0, 16);
  c.napis(T, "T(x, y)", "s-txt-b", 8, -6, "start");
  c.napis([(p + T[0]) / 2, (q + T[1]) / 2], "r", "s-txt-k2", -8, -4);
  c.napis([p, 0], "p", "s-txt-k1", 0, 15);
  c.napis([0, q], "q", "s-txt-k1", -8, 4, "end");
  return c.svg("Krožnica s središčem S(p, q) in polmerom r");
};

// Elipsa x²/a² + y²/b² = 1, a = 5, b = 3, e = 4
risbe.stoznice_elipsa = () => {
  const a = 5, b = 3, e = 4;
  const c = platno("pr-el", { x0: -6, x1: 6.2, y0: -3.6, y1: 3.8, u: 23 });
  c.krivulja(0, 2 * Math.PI, (t) => [a * Math.cos(t), b * Math.sin(t)]);
  const t = -2.1, T = [a * Math.cos(t), b * Math.sin(t)];
  c.crta([-e, 0], T, "s-k3"); c.crta([e, 0], T, "s-k3");
  c.crta([0, 0], [0, b], "s-k4"); c.crta([e, 0], [0, b], "s-k1");
  c.pravi([0, 0], [1, 0], [0, 1]);
  for (const P of [[-a, 0], [a, 0], [0, b], [0, -b], T]) c.tocka(P);
  c.tocka([-e, 0], "s-tocka-2"); c.tocka([e, 0], "s-tocka-2");
  c.napis([-a, 0], "A₁", "s-txt-b", -6, -6, "end");
  c.napis([a, 0], "A₂", "s-txt-b", 6, -6, "start");
  c.napis([0, b], "B₂", "s-txt-b", -6, -6, "end");
  c.napis([0, -b], "B₁", "s-txt-b", 6, 14, "start");
  c.napis([-e, 0], "F₁", "s-txt-k2", 0, -8);
  c.napis([e, 0], "F₂", "s-txt-k2", 0, 16);
  c.napis(T, "T", "s-txt-b", -8, 10, "end");
  c.napis([2.8, 0], "e", "s-txt-k2", 0, -5);
  c.napis([0, b / 2], "b", "s-txt-k4", 7, 4, "start");
  c.napis([e / 2, b / 2], "a", "s-txt-k1", 6, -4, "start");
  c.napis([(T[0] - e) / 2, T[1] / 2], "r₁", "s-txt-k3", -10, 4, "end");
  c.napis([(T[0] + e) / 2, T[1] / 2], "r₂", "s-txt-k3", 6, 14, "start");
  return c.svg("Elipsa s temeni, goriščema in polosema");
};

// Hiperbola x²/a² − y²/b² = 1, a = 4, b = 3, e = 5
risbe.stoznice_hiperbola = () => {
  const a = 4, b = 3, e = 5;
  const c = platno("pr-hi", { x0: -7.2, x1: 7.4, y0: -5.4, y1: 5.4, u: 19 });
  c.d(`<polygon class="s-pom" points="${c.X(-a)},${c.Y(b)} ${c.X(a)},${c.Y(b)} ${c.X(a)},${c.Y(-b)} ${c.X(-a)},${c.Y(-b)}"/>`);
  c.crta([-7.2, -7.2 * b / a], [7.2, 7.2 * b / a], "s-asim");
  c.crta([-7.2, 7.2 * b / a], [7.2, -7.2 * b / a], "s-asim");
  const v = 1.45;
  c.krivulja(-v, v, (t) => [a * Math.cosh(t), b * Math.sinh(t)]);
  c.krivulja(-v, v, (t) => [-a * Math.cosh(t), b * Math.sinh(t)]);
  c.crta([0, 0], [a, 0], "s-k1"); c.crta([a, 0], [a, b], "s-k4");
  for (const P of [[-a, 0], [a, 0]]) c.tocka(P);
  c.tocka([-e, 0], "s-tocka-2"); c.tocka([e, 0], "s-tocka-2");
  c.napis([-a, 0], "A₁", "s-txt-b", 7, -6, "start");
  c.napis([a, 0], "A₂", "s-txt-b", -7, -6, "end");
  c.napis([-e, 0], "F₁", "s-txt-k2", 0, 16);
  c.napis([e, 0], "F₂", "s-txt-k2", 0, 16);
  c.napis([a / 2, 0], "a", "s-txt-k1", 0, 15);
  c.napis([a, b / 2], "b", "s-txt-k4", -6, 4, "end");
  c.napis([a / 2, b / 2], "e", "s-txt-k2", -4, -6, "end");
  c.napis([5.6, 5.6 * b / a], "y = (b/a)·x", "s-txt-k2", -4, -4, "end");
  return c.svg("Hiperbola s temenoma, goriščema in asimptotama");
};

// Parabola y² = 2px, p = 4: gorišče G(p/2, 0), vodnica x = −p/2, d(T, G) = d(T, v)
risbe.stoznice_parabola = () => {
  const p = 4, f = p / 2;
  const c = platno("pr-pa", { x0: -5.5, x1: 6.8, y0: -5.2, y1: 5.6, u: 19 });
  c.crta([-f, -5.2], [-f, 5.6], "s-k2");
  c.krivulja(-5.1, 5.1, (y) => [(y * y) / (2 * p), y]);
  const T = [3.6 * 3.6 / (2 * p), 3.6], V = [-f, T[1]];
  c.crta([f, 0], T, "s-k3"); c.crta(V, T, "s-k3");
  c.pravi(V, [1, 0], [0, -1], 7);
  c.tocka([0, 0]); c.tocka(T); c.tocka([f, 0], "s-tocka-2");
  c.napis([0, 0], "O", "s-txt-b", -6, 15, "end");
  c.napis(T, "T", "s-txt-b", -4, -8, "end");
  c.napis([f, 0], "G(p/2, 0)", "s-txt-k2", 4, 16, "start");
  c.napis([-f, -4.4], "vodnica", "s-txt-k2", -5, 0, "end");
  c.napis([-f, -4.4], "x = −p/2", "s-txt-k2", -5, 14, "end");
  c.napis([(V[0] + T[0]) / 2, T[1]], "d", "s-txt-k3", 0, -6);
  c.napis([(f + T[0]) / 2, T[1] / 2], "d", "s-txt-k3", 8, 4, "start");
  c.napis([f / 2, 0], "p/2", "s-txt-muted", 0, -6);
  return c.svg("Parabola s temenom, goriščem in vodnico");
};

// Krožnica (geometrija): središče, polmer, tetiva, središčni in obodni kot, tangenta ⊥ polmer
risbe.geometrija_kroznica = () => {
  const r = 3;
  const c = platno("pr-kg", { x0: -3.8, x1: 5.6, y0: -3.8, y1: 3.8, u: 26, osi: false });
  const P = (k) => [r * Math.cos((k * Math.PI) / 180), r * Math.sin((k * Math.PI) / 180)];
  const A = P(220), B = P(320), C = P(110), D = P(20), S = [0, 0];
  c.krivulja(0, 2 * Math.PI, (t) => [r * Math.cos(t), r * Math.sin(t)]);
  c.crta(A, B, "s-k4");
  c.crta(S, A, "s-pom"); c.crta(S, B, "s-pom");
  c.crta(C, A, "s-k3"); c.crta(C, B, "s-k3");
  // tangenta v D
  const sm = [-Math.sin(Math.PI / 9), Math.cos(Math.PI / 9)];
  c.crta([D[0] - 2.6 * sm[0], D[1] - 2.6 * sm[1]], [D[0] + 2.2 * sm[0], D[1] + 2.2 * sm[1]], "s-k2");
  c.crta(S, D, "s-crta");
  c.pravi(D, [-Math.cos(Math.PI / 9), -Math.sin(Math.PI / 9)], sm, 8);
  // loka kotov
  const lok = (V, a0, a1, rr, cls) => {
    const t = (k) => [c.X(V[0]) + rr * Math.cos((k * Math.PI) / 180), c.Y(V[1]) - rr * Math.sin((k * Math.PI) / 180)];
    const [x0, y0] = t(a0), [x1, y1] = t(a1);
    c.d(`<path class="${cls}" d="M${c.X(V[0])},${c.Y(V[1])}L${r1(x0)},${r1(y0)}A${rr},${rr} 0 0 1 ${r1(x1)},${r1(y1)}Z"/>`);
  };
  const smer = (V, W) => (Math.atan2(W[1] - V[1], W[0] - V[0]) * 180) / Math.PI;
  lok(S, smer(S, A), smer(S, B) - 360, 16, "s-kot");
  lok(C, smer(C, A), smer(C, B), 24, "s-kot-2");
  for (const T of [A, B, C, D, S]) c.tocka(T);
  c.napis(S, "S", "s-txt-b", -8, -4, "end");
  c.napis(A, "A", "s-txt-b", -6, 12, "end");
  c.napis(B, "B", "s-txt-b", 6, 12, "start");
  c.napis(C, "C", "s-txt-b", -4, -8, "end");
  c.napis(D, "D", "s-txt-b", 8, 14, "start");
  c.napis([D[0] / 2, D[1] / 2], "r", "s-txt-b", 0, -6);
  c.napis(S, "2α", "s-txt-k4", 0, 30);
  c.napis(C, "α", "s-txt-k3", 2, 36);
  c.napis([(A[0] + B[0]) / 2, A[1]], "tetiva", "s-txt-k4", 0, 15);
  c.napis([D[0] + 2.2 * sm[0], D[1] + 2.2 * sm[1]], "tangenta", "s-txt-k2", 8, 4, "start");
  return c.svg("Krožnica s središčem, polmerom, tetivo, središčnim in obodnim kotom ter tangento");
};

risbe.diferencialni_tangenta = () => {
  const f = (x) => (x ** 3 - 3 * x) / 2, fd = (x) => (3 * x * x - 3) / 2;
  const c = platno("pr-dt", { x0: -2.2, x1: 4.0, y0: -1.7, y1: 1.7, u: 36 });
  c.krivulja(-2.05, 2.2, (x) => [x, f(x)]);
  const x0 = 1.4, T = [x0, f(x0)], k = fd(x0);
  const tg = (x) => T[1] + k * (x - x0), nr = (x) => T[1] - (x - x0) / k;
  c.crta([0.85, tg(0.85)], [2.15, tg(2.15)], "s-k2");
  c.crta([0.7, nr(0.7)], [2.5, nr(2.5)], "s-k3");
  const sm = [1 / Math.hypot(1, k), k / Math.hypot(1, k)], nm = [sm[1], -sm[0]];
  c.pravi(T, sm, nm, 7);
  const dx = 0.55;
  c.crta(T, [x0 + dx, T[1]], "s-pom"); c.crta([x0 + dx, T[1]], [x0 + dx, tg(x0 + dx)], "s-pom");
  c.napis([x0 + dx / 2, T[1]], "Δx", "s-txt-b", 0, 13);
  c.napis([x0 + dx, (T[1] + tg(x0 + dx)) / 2], "k·Δx", "s-txt-k2", 5, 4, "start");
  c.crta([-1.6, 1], [-0.4, 1], "s-asim"); c.crta([0.4, -1], [1.6, -1], "s-asim");
  c.tocka([-1, 1]); c.tocka([1, -1]); c.tocka(T);
  c.napis([-1, 1], "max", "s-txt-b", 0, -9);
  c.napis([1, -1], "min", "s-txt-b", -6, 16);
  c.napis(T, "T", "s-txt-b", -7, -6, "end");
  c.napis([2.15, tg(2.15)], "tangenta", "s-txt-k2", 6, 4, "start");
  c.napis([2.5, nr(2.5)], "normala", "s-txt-k3", 6, 4, "start");
  return c.svg("Graf funkcije s tangento in normalo v točki T, naklonom k ter vodoravnima tangentama v maksimumu in minimumu");
};

risbe.funkcije_transformacije = () => {
  const c = platno("pr-ft", { x0: -3.2, x1: 7.2, y0: -0.6, y1: 4.6, u: 26 });
  c.krivulja(-2.05, 2.05, (x) => [x, x * x], "s-k3");
  c.krivulja(0.1, 3.95, (x) => [x, (x - 2) ** 2 + 1], "s-k1");
  c.tocka([0, 0], "s-tocka-2"); c.tocka([2, 1]);
  c.crta([0.15, 0.08], [1.85, 0.92], "s-k2");
  c.napis([1, 0.5], "+2, +1", "s-txt-k2", 4, 16, "start");
  c.napis([-1.5, 2.25], "y = x²", "s-txt-k3", -6, 4, "end");
  c.napis([3.2, 2.44], "y = (x − 2)² + 1", "s-txt-k1", 8, 4, "start");
  c.napis([2, 1], "T(2, 1)", "s-txt-b", 8, 14, "start");
  return c.svg("Graf y = x² in premaknjen graf y = (x − 2)² + 1: desno za 2, gor za 1");
};

risbe.linearna_premica = () => {
  const c = platno("pr-lp", { x0: -1.4, x1: 6.2, y0: -2.6, y1: 3.4, u: 26 });
  const f = (x) => (2 / 3) * x - 1;
  c.crta([-1.3, f(-1.3)], [5.4, f(5.4)], "s-k1");
  c.crta([0, -1], [3, -1], "s-pom"); c.crta([3, -1], [3, 1], "s-pom");
  c.tocka([0, -1]); c.tocka([1.5, 0], "s-tocka-2"); c.tocka([3, 1]);
  c.napis([1.5, -1], "3", "s-txt-b", 0, 14);
  c.napis([3, 0], "2", "s-txt-b", 7, 4, "start");
  c.napis([0, -1], "n = −1", "s-txt-k2", -6, 4, "end");
  c.napis([1.5, 0], "ničla", "s-txt-k2", -4, -8, "end");
  c.napis([5.4, f(5.4)], "y = ⅔x − 1", "s-txt-k1", -4, -8, "end");
  c.napis([3, 0], "k = 2/3", "s-txt-b", 22, 20, "start");
  return c.svg("Premica y = 2/3 x − 1: začetna vrednost n = −1, smerni trikotnik 3 desno in 2 gor, ničla 1,5");
};

risbe.kvadratna_parabola = () => {
  const c = platno("pr-kp", { x0: -1.2, x1: 6.4, y0: -1.8, y1: 3.8, u: 26 });
  const f = (x) => x * x - 4 * x + 3;
  c.crta([2, -1.6], [2, 3.6], "s-asim");
  c.krivulja(-0.25, 4.25, (x) => [x, f(x)]);
  c.tocka([2, -1]); c.tocka([1, 0], "s-tocka-2"); c.tocka([3, 0], "s-tocka-2"); c.tocka([0, 3]);
  c.napis([2, -1], "T(p, q)", "s-txt-b", 8, 12, "start");
  c.napis([1, 0], "x₁", "s-txt-k2", -6, -7, "end");
  c.napis([3, 0], "x₂", "s-txt-k2", 6, -7, "start");
  c.napis([0, 3], "c", "s-txt-b", -7, 4, "end");
  c.napis([2, 3.6], "x = p", "s-txt-b", 6, 10, "start");
  c.napis([4.25, f(4.25)], "a > 0", "s-txt-k1", 8, 10, "start");
  return c.svg("Parabola y = x² − 4x + 3 s temenom T(p, q), ničlama x₁ in x₂, začetno vrednostjo c in osjo simetrije x = p");
};

risbe.potencna_grafi = () => {
  const c = platno("pr-pg", { x0: -2.6, x1: 4.2, y0: -2.4, y1: 2.6, u: 30 });
  c.crta([-2.4, 1], [2.4, 1], "s-pom");
  c.krivulja(-1.55, 1.55, (x) => [x, x * x], "s-k1");
  c.krivulja(-1.33, 1.33, (x) => [x, x ** 3], "s-k2");
  c.krivulja(0.4, 2.4, (x) => [x, 1 / x], "s-k3");
  c.krivulja(-2.4, -0.4, (x) => [x, 1 / x], "s-k3");
  c.tocka([1, 1]); c.tocka([-1, 1]); c.tocka([-1, -1]);
  c.napis([1.55, 2.4], "x²", "s-txt-k1", 6, 6, "start");
  c.napis([-1.33, -2.35], "x³", "s-txt-k2", -6, 8, "end");
  c.napis([2.4, 1 / 2.4], "x⁻¹", "s-txt-k3", 6, 4, "start");
  return c.svg("Grafi y = x² (soda), y = x³ (liha) in y = 1/x (asimptoti sta osi); vsi gredo skozi (1, 1)");
};

risbe.korenska_grafi = () => {
  const c = platno("pr-kg2", { x0: -2.4, x1: 5.6, y0: -2.4, y1: 2.8, u: 26 });
  c.crta([-2.2, -2.2], [2.6, 2.6], "s-pom");
  c.krivulja(0, 2.4, (x) => [x * x, x], "s-k1");
  c.krivulja(0, 1.6, (x) => [x, x * x], "s-k3");
  c.krivulja(-2.2, 2.2, (t) => [t ** 3 / 4, Math.cbrt(t ** 3 / 4)], "s-k2");
  c.tocka([0, 0]); c.tocka([4, 2]);
  c.napis([4, 2], "√x", "s-txt-k1", 6, 16, "start");
  c.napis([1.6, 2.56], "x²", "s-txt-k3", 6, 4, "start");
  c.napis([-2.66, -1.39], "∛x", "s-txt-k2", 0, 16, "start");
  c.napis([2.6, 2.6], "y = x", "s-txt-b", 4, 0, "start");
  c.napis([4, 2], "(4, 2)", "s-txt-b", 6, -6, "start");
  return c.svg("Graf √x je zrcalna slika x² (x ≥ 0) čez premico y = x; ∛x je definiran za vse x");
};

risbe.eksponentna_grafi = () => {
  const c = platno("pr-eg", { x0: -3.4, x1: 3.6, y0: -1.0, y1: 4.6, u: 26 });
  c.crta([-3.2, 0], [3.4, 0], "s-asim");
  c.krivulja(-3.2, 2.1, (x) => [x, 2 ** x], "s-k1");
  c.krivulja(-2.1, 3.2, (x) => [x, 0.5 ** x], "s-k2");
  c.tocka([0, 1]); c.tocka([1, 2]); c.tocka([-1, 2]);
  c.napis([2.05, 4.1], "2ˣ", "s-txt-k1", 6, 4, "start");
  c.napis([-2.05, 4.1], "(½)ˣ", "s-txt-k2", -6, 4, "end");
  c.napis([0, 1], "(0, 1)", "s-txt-b", 16, 4, "start");
  c.napis([1, 2], "(1, a)", "s-txt-b", 8, 4, "start");
  c.napis([3.4, 0], "y = 0", "s-txt-k2", -2, 14, "end");
  return c.svg("Grafa 2^x (narašča) in (1/2)^x (pada) gresta skozi (0, 1), asimptota y = 0");
};

risbe.logaritemska_grafi = () => {
  const c = platno("pr-lg", { x0: -1.6, x1: 6.0, y0: -2.8, y1: 2.8, u: 26 });
  c.crta([0, -2.6], [0, 2.6], "s-asim");
  c.krivulja(0.16, 5.6, (x) => [x, Math.log2(x)], "s-k1");
  c.krivulja(0.16, 5.6, (x) => [x, -Math.log2(x)], "s-k2");
  c.tocka([1, 0]); c.tocka([2, 1]); c.tocka([2, -1]);
  c.napis([5.6, Math.log2(5.6)], "log₂x", "s-txt-k1", -2, -8, "end");
  c.napis([5.6, -Math.log2(5.6)], "log½x", "s-txt-k2", -2, 16, "end");
  c.napis([1, 0], "(1, 0)", "s-txt-b", 26, 16, "start");
  c.napis([2, 1], "(a, 1)", "s-txt-b", 6, 12, "start");
  c.napis([0, -1.8], "x = 0", "s-txt-k2", -5, 4, "end");
  return c.svg("Grafa log₂x (narašča) in log½x (pada) gresta skozi (1, 0), asimptota x = 0");
};

risbe.polinomska_nicle = () => {
  const c = platno("pr-pn", { x0: -2.8, x1: 5.2, y0: -2.8, y1: 1.6, u: 24 });
  c.krivulja(-2.15, 2.55, (x) => [x, (x + 1) ** 2 * (x - 2) / 2], "s-k1");
  c.tocka([-1, 0]); c.tocka([2, 0]); c.tocka([0, -1], "s-tocka-2");
  c.napis([-1, 0], "dvojna: dotik", "s-txt-k1", 0, -10, "middle");
  c.napis([2, 0], "enojna: seka", "s-txt-k1", 10, 16, "start");
  c.napis([0, -1], "p(0)", "s-txt-k2", -7, 5, "end");
  return c.svg("Graf (x + 1)²(x − 2)/2: v dvojni ničli se dotakne osi, v enojni jo seka");
};

risbe.racionalna_graf = () => {
  const c = platno("pr-rg", { x0: -4.6, x1: 6.4, y0: -3.2, y1: 4.6, u: 22 });
  c.crta([2, -3.0], [2, 4.4], "s-asim");
  c.crta([-4.4, 1], [6.2, 1], "s-asim");
  c.krivulja(-4.4, 1.62, (x) => [x, (x + 1) / (x - 2)], "s-k1");
  c.krivulja(2.43, 6.2, (x) => [x, (x + 1) / (x - 2)], "s-k1");
  c.tocka([-1, 0]); c.tocka([0, -0.5]);
  c.napis([-1, 0], "ničla", "s-txt-k1", -6, 16, "end");
  c.napis([0, -0.5], "f(0)", "s-txt-k1", 10, 4, "start");
  c.napis([2, 4.4], "pol x = 2", "s-txt-k2", 6, 10, "start");
  c.napis([6.2, 1], "y = 1", "s-txt-k2", -14, 14, "end");
  return c.svg("Graf (x + 1)/(x − 2): ničla −1, pol 2, vodoravna asimptota y = 1");
};

risbe.kotne_enotska = () => {
  const c = platno("pr-ke", { x0: -1.9, x1: 1.9, y0: -1.35, y1: 1.45, u: 70 });
  const r = Math.sqrt(3) / 2;
  c.krivulja(0, 2 * Math.PI, (t) => [Math.cos(t), Math.sin(t)], "s-k1");
  c.crta([-1.5, 0.5], [1.5, 0.5], "s-asim");
  c.crta([0, 0], [r, 0.5], "s-k3");
  c.crta([0, 0], [-r, 0.5], "s-k3");
  c.tocka([r, 0.5]); c.tocka([-r, 0.5]);
  c.napis([r, 0.5], "π/6", "s-txt-k3", 6, -6, "start");
  c.napis([-r, 0.5], "5π/6", "s-txt-k3", -6, -6, "end");
  c.napis([1.5, 0.5], "y = ½", "s-txt-k2", 0, 14, "end");
  c.napis([1, 0], "1", "s-txt-b", 4, 14, "start");
  return c.svg("Enotska krožnica: sin x = 1/2 ima v eni periodi rešitvi π/6 in 5π/6");
};

risbe.geometrija_kocka = () => {
  const c = platno("pr-gk", { x0: -0.6, x1: 4.4, y0: -0.6, y1: 3.4, u: 46, osi: false });
  const o = [1.1, 0.75];
  const P = (x, y, z) => [x + o[0] * y, z + o[1] * y];
  const A = P(0, 0, 0), B = P(2, 0, 0), C = P(2, 1.4, 0), D = P(0, 1.4, 0);
  const E = P(0, 0, 2), F = P(2, 0, 2), G = P(2, 1.4, 2), H = P(0, 1.4, 2);
  for (const [a, b] of [[A, B], [B, C], [E, F], [F, G], [G, H], [H, E], [A, E], [B, F], [C, G]]) c.crta(a, b, "s-k1");
  for (const [a, b] of [[A, D], [D, C], [D, H]]) c.crta(a, b, "s-pom");
  c.crta(A, C, "s-k3");
  c.crta(A, G, "s-k2");
  for (const [p, t, dx, dy] of [[A, "A", -6, 14], [B, "B", 4, 14], [C, "C", 6, 12], [D, "D", -10, -4], [E, "E", -12, 0], [F, "F", -6, -6], [G, "G", 6, -4], [H, "H", -6, -6]]) c.napis(p, t, "s-txt-b", dx, dy, dx < 0 ? "end" : "start");
  c.napis([1.55, 0.62], "φ", "s-txt-k2", 0, 0, "start");
  c.napis([2.4, 1.9], "a√3", "s-txt-k2", 0, 0, "start");
  return c.svg("Kocka: prostorska diagonala AG oklepa z osnovno ploskvijo kot φ, projekcija je AC");
};

risbe.liki_vrtenina = () => {
  const c = platno("pr-lv", { x0: -4.2, x1: 5.2, y0: -1.6, y1: 5.0, u: 26, osi: false });
  c.crta([0, -1.2], [0, 4.8], "s-pom");
  c.krivulja(0, Math.PI, (t) => [3 * Math.cos(t), 0.6 * Math.sin(t)], "s-pom");
  c.krivulja(Math.PI, 2 * Math.PI, (t) => [3 * Math.cos(t), 0.6 * Math.sin(t)], "s-k1");
  c.crta([-3, 0], [0, 4], "s-k1");
  c.crta([0, 0], [3, 0], "s-k2");
  c.crta([3, 0], [0, 4], "s-k2");
  c.crta([0, 0], [0, 4], "s-k2");
  c.pravi([0, 0], [1, 0], [0, 1]);
  c.napis([1.5, 0], "r", "s-txt-k2", 0, 16, "middle");
  c.napis([0, 2], "v", "s-txt-k2", -8, 4, "end");
  c.napis([1.5, 2], "s", "s-txt-k2", 8, 0, "start");
  c.napis([0, 4.8], "os", "s-txt-b", 6, 6, "start");
  return c.svg("Pravokotni trikotnik, zavrten okoli katete v, da stožec s polmerom r in stranico s");
};

risbe.integral_med_krivuljama = () => {
  const c = platno("pr-im", { x0: -2.6, x1: 4.6, y0: -0.8, y1: 4.8, u: 30 });
  for (let x = -0.9; x < 2; x += 0.2) c.crta([x, x * x], [x, x + 2], "s-pom");
  c.crta([-1, 0], [-1, 1], "s-asim"); c.crta([2, 0], [2, 4], "s-asim");
  c.krivulja(-2.15, 2.15, (x) => [x, x * x], "s-k1");
  c.krivulja(-2.4, 2.6, (x) => [x, x + 2], "s-k2");
  c.tocka([-1, 1]); c.tocka([2, 4]);
  c.napis([-2.15, 4.6], "y = x²", "s-txt-k1", 8, 6, "start");
  c.napis([2.6, 4.6], "y = x + 2", "s-txt-k2", 4, 6, "start");
  c.napis([-1, 0], "−1", "s-txt-b", 0, 16, "middle");
  c.napis([2, 0], "2", "s-txt-b", 0, 16, "middle");
  return c.svg("Lik med premico y = x + 2 (zgoraj) in parabolo y = x² med presečiščema −1 in 2");
};

risbe.kombinatorika_pascal = () => {
  const c = platno("pr-kp", { x0: -6.4, x1: 6.4, y0: -0.6, y1: 6.2, u: 24, osi: false });
  const C = (n, k) => { let r = 1; for (let i = 1; i <= k; i++) r = (r * (n - i + 1)) / i; return r; };
  for (let n = 0; n <= 5; n++) {
    c.napis([-6.2, 5.4 - n], `n = ${n}`, "s-txt-b", 0, 4, "start");
    for (let k = 0; k <= n; k++) {
      const p = [k * 1.6 - n * 0.8 + 0.6, 5.4 - n];
      const hi = (n === 4 && (k === 1 || k === 2)) || (n === 5 && k === 2);
      c.napis(p, String(C(n, k)), hi ? (n === 5 ? "s-txt-k2" : "s-txt-k1") : "s-txt-b", 0, 4, "middle");
    }
  }
  c.crta([-1.6 + 0.6 + 0.2, 1.25], [-0.8 + 0.6 - 0.1, 0.75], "s-k1");
  c.crta([0 + 0.6 - 0.2, 1.25], [-0.8 + 0.6 + 0.1, 0.75], "s-k1");
  return c.svg("Pascalov trikotnik: vsako število je vsota dveh nad njim, npr. 4 + 6 = 10");
};

risbe.mnozice_venn = () => {
  const c = platno("pr-mv", { x0: -4.6, x1: 4.6, y0: -2.8, y1: 2.8, u: 26, osi: false });
  c.crta([-4.2, -2.4], [4.2, -2.4], "s-k4"); c.crta([4.2, -2.4], [4.2, 2.4], "s-k4");
  c.crta([4.2, 2.4], [-4.2, 2.4], "s-k4"); c.crta([-4.2, 2.4], [-4.2, -2.4], "s-k4");
  c.krivulja(0, 2 * Math.PI, (t) => [-1 + 1.9 * Math.cos(t), 1.9 * Math.sin(t)], "s-k1");
  c.krivulja(0, 2 * Math.PI, (t) => [1 + 1.9 * Math.cos(t), 1.9 * Math.sin(t)], "s-k2");
  c.napis([-2.9, 1.7], "A", "s-txt-k1", 0, 0, "middle");
  c.napis([2.9, 1.7], "B", "s-txt-k2", 0, 0, "middle");
  c.napis([-3.9, 2.0], "U", "s-txt-b", 0, 4, "start");
  c.napis([-1.9, 0], "A∖B", "s-txt-k1", 0, 4, "middle");
  c.napis([0, 0], "A∩B", "s-txt-b", 0, 4, "middle");
  c.napis([1.9, 0], "B∖A", "s-txt-k2", 0, 4, "middle");
  c.napis([3.4, -1.9], "(A∪B)ᶜ", "s-txt-b", 0, 4, "middle");
  return c.svg("Vennov diagram dveh množic: štiri območja A∖B, A∩B, B∖A in (A∪B)ᶜ");
};

risbe.logika_implikacija = () => {
  const c = platno("pr-li", { x0: -4.6, x1: 4.6, y0: -2.6, y1: 2.6, u: 26, osi: false });
  c.krivulja(0, 2 * Math.PI, (t) => [0.4 + 2.3 * Math.cos(t), 2.3 * Math.sin(t)], "s-k2");
  c.krivulja(0, 2 * Math.PI, (t) => [-0.4 + 1.1 * Math.cos(t), 1.1 * Math.sin(t)], "s-k1");
  c.napis([-0.4, 0], "A", "s-txt-k1", 0, 4, "middle");
  c.napis([1.8, 0], "B", "s-txt-k2", 0, 4, "middle");
  c.napis([-3.0, 1.9], "A ⇒ B", "s-txt-b", 0, 4, "middle");
  c.napis([-3.0, -1.9], "A ⊆ B", "s-txt-b", 0, 4, "middle");
  return c.svg("Implikacija A ⇒ B: kjer velja A, velja tudi B (A leži v B)");
};

risbe.iracionalna_enacba = () => {
  const c = platno("pr-ie", { x0: -2.6, x1: 4.4, y0: -2.6, y1: 3.0, u: 26 });
  c.krivulja(-2.2, 2.6, (x) => [x, x], "s-k2");
  c.krivulja(0, 1, (t) => [-2 + 6 * t * t, Math.sqrt(6) * t], "s-k1");
  c.krivulja(0, 1, (t) => [-2 + 6 * t * t, -Math.sqrt(6) * t], "s-pom");
  c.tocka([2, 2], "s-k3"); c.tocka([-1, -1]);
  c.napis([4.2, 2.5], "√(x+2)", "s-txt-k1", 0, -6, "end");
  c.napis([2.6, 2.6], "y = x", "s-txt-k2", -6, 0, "end");
  c.napis([2, 2], "x = 2", "s-txt-k3", 6, 14, "start");
  c.napis([0.25, -0.9], "x = −1 odpade", "s-txt-b", 0, 4, "start");
  return c.svg("√(x+2) = x: kvadriranje doda presečišče s −√(x+2), zato preizkus");
};

risbe.koord_trikotnik = () => {
  const c = platno("pr-kt", { x0: -0.8, x1: 6.6, y0: -0.8, y1: 5.8, u: 24 });
  const A = [1, 1], B = [5, 2], C = [2, 5], S = [3, 1.5], T = [8 / 3, 8 / 3];
  c.crta(A, B, "s-k1"); c.crta(B, C, "s-k1"); c.crta(C, A, "s-k1");
  c.crta(C, S, "s-pom");
  c.crta(A, [5, 1], "s-pom"); c.crta([5, 1], B, "s-pom");
  c.tocka(A); c.tocka(B); c.tocka(C); c.tocka(S, "s-k2"); c.tocka(T, "s-k3");
  c.napis(A, "A(1, 1)", "s-txt-b", -4, 16, "middle");
  c.napis(B, "B(5, 2)", "s-txt-b", 6, -4, "start");
  c.napis(C, "C(2, 5)", "s-txt-b", 6, -2, "start");
  c.napis(S, "S", "s-txt-k2", 4, -6, "start");
  c.napis(T, "T", "s-txt-k3", 8, 0, "start");
  c.napis([3, 1], "Δx = 4", "s-txt-b", 0, 14, "middle");
  c.napis([5, 1.5], "Δy = 1", "s-txt-b", 6, 4, "start");
  return c.svg("Δx, Δy za razdaljo; S razpolovišče AB, T težišče na težiščnici CS (CT : TS = 2 : 1)");
};

risbe.statistika_skatla = () => {
  const c = platno("pr-sb", { x0: -0.6, x1: 13.4, y0: -1.6, y1: 2.0, u: 32, osi: false });
  c.crta([0, -0.6], [13, -0.6], "s-pom");
  for (const x of [0, 2, 4, 6, 8, 10, 12]) { c.crta([x, -0.5], [x, -0.7], "s-pom"); c.napis([x, -0.6], String(x), "s-txt-b", 0, 16, "middle"); }
  c.crta([1, 0.6], [3.5, 0.6], "s-k1"); c.crta([9, 0.6], [12, 0.6], "s-k1");
  c.crta([1, 0.3], [1, 0.9], "s-k1"); c.crta([12, 0.3], [12, 0.9], "s-k1");
  c.crta([3.5, 0], [9, 0], "s-k1"); c.crta([9, 0], [9, 1.2], "s-k1");
  c.crta([9, 1.2], [3.5, 1.2], "s-k1"); c.crta([3.5, 1.2], [3.5, 0], "s-k1");
  c.crta([6.5, 0], [6.5, 1.2], "s-k2");
  c.napis([1, 0.9], "min", "s-txt-b", 0, -4, "middle");
  c.napis([3.5, 1.2], "Q₁", "s-txt-k1", 0, -4, "middle");
  c.napis([6.5, 1.2], "Me", "s-txt-k2", 0, -4, "middle");
  c.napis([9, 1.2], "Q₃", "s-txt-k1", 0, -4, "middle");
  c.napis([12, 0.9], "max", "s-txt-b", 0, -4, "middle");
  return c.svg("Škatla z brki za 1, 3, 4, 6, 7, 8, 10, 12: škatla = srednja polovica podatkov");
};

risbe.kompleksna_ravnina = () => {
  const c = platno("pr-kr", { x0: -4.4, x1: 6.6, y0: -3.0, y1: 3.0, u: 24 });
  const z = [3, 2];
  c.crta([0, 0], z, "s-k1"); c.crta(z, [3, -2], "s-pom"); c.crta([0, 0], [-3, -2], "s-pom");
  c.tocka(z, "s-k1"); c.tocka([3, -2], "s-k2"); c.tocka([-3, -2], "s-k3");
  c.napis(z, "z = 3 + 2i", "s-txt-k1", 6, -4, "start");
  c.napis([3, -2], "z̄ = 3 − 2i", "s-txt-k2", 6, 14, "start");
  c.napis([-3, -2], "−z", "s-txt-k3", -6, 14, "end");
  c.napis([1.5, 1], "|z|", "s-txt-k1", -4, -4, "end");
  return c.svg("z̄ zrcali čez realno os, −z čez izhodišče; |z| = razdalja od 0");
};

risbe.vektorji_vsota = () => {
  const c = platno("pr-vs", { x0: -0.6, x1: 6.4, y0: -0.6, y1: 4.6, u: 26, osi: false });
  const vek = (a, b, cls) => c.d(`<line class="${cls}" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-vs-q)"/>`);
  c.d(`<defs><marker id="pr-vs-q" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#5B6178"/></marker></defs>`);
  c.crta([4, 1], [5, 4], "s-pom"); c.crta([1, 3], [5, 4], "s-pom");
  vek([0, 0], [4, 1], "s-k1"); vek([0, 0], [1, 3], "s-k2");
  vek([0, 0], [5, 4], "s-k3"); vek([1, 3], [4, 1], "s-k4");
  c.napis([2, 0.5], "a", "s-txt-k1", 4, 16, "middle");
  c.napis([0.5, 1.5], "b", "s-txt-k2", -8, 0, "end");
  c.napis([3.4, 2.72], "a + b", "s-txt-k3", -4, -6, "end");
  c.napis([4, 1], "a − b", "s-txt-k4", 10, 2, "start");
  return c.svg("Paralelogramsko pravilo: a + b je diagonala iz skupnega začetka, a − b kaže od konca b do konca a");
};

risbe.normalna_porazdelitev = () => {
  const c = platno("pr-np", { x0: -3.6, x1: 3.6, y0: -1.0, y1: 1.5, u: 58, osi: false });
  const f = (x) => 3.4 * Math.exp(-x * x / 2) / Math.sqrt(2 * Math.PI);
  c.crta([-3.5, 0], [3.5, 0], "s-pom");
  for (const k of [-2, -1, 1, 2]) c.crta([k, 0], [k, f(k)], "s-pom");
  c.crta([0, 0], [0, f(0)], "s-k2");
  c.krivulja(-3.4, 3.4, (x) => [x, f(x)], "s-k1");
  const oz = ["μ−2σ", "μ−σ", "μ", "μ+σ", "μ+2σ"];
  [-2, -1, 0, 1, 2].forEach((k, i) => c.napis([k, 0], oz[i], k === 0 ? "s-txt-k2" : "s-txt-b", 0, 15, "middle"));
  c.crta([-1, -0.5], [1, -0.5], "s-k3"); c.napis([1, -0.5], "68 %", "s-txt-k3", 6, 4, "start");
  c.crta([-2, -0.8], [2, -0.8], "s-k4"); c.napis([2, -0.8], "95 %", "s-txt-k4", 6, 4, "start");
  return c.svg("Normalna porazdelitev: v μ ± σ je 68 %, v μ ± 2σ 95 % podatkov");
};

risbe.zaporedje_limita = () => {
  const c = platno("pr-zl", { x0: -0.6, x1: 14.2, y0: -0.4, y1: 3.0, u: 30 });
  c.crta([0, 2], [12.4, 2], "s-asim");
  c.crta([0, 2.5], [12.4, 2.5], "s-pom"); c.crta([0, 1.5], [12.4, 1.5], "s-pom");
  for (let n = 1; n <= 12; n++) c.tocka([n, 2 - 3 / (n + 1)], n > 5 ? "s-k3" : "s-k1");
  c.napis([12.4, 2], "a", "s-txt-k2", 6, 4, "start");
  c.napis([12.4, 2.5], "a + ε", "s-txt-b", 6, 4, "start");
  c.napis([12.4, 1.5], "a − ε", "s-txt-b", 6, 4, "start");
  c.napis([1, 0.5], "a₁", "s-txt-k1", 8, 4, "start");
  return c.svg("aₙ = 2 − 3/(n+1): od 6. člena naprej so vsi členi v pasu (a − ε, a + ε)");
};

risbe.trapez_visina = () => {
  const c = platno("pr-tv", { x0: -0.6, x1: 10.6, y0: -1.0, y1: 4.0, u: 24, osi: false });
  const A = [0, 0], B = [10, 0], C = [7, 3], D = [3, 3];
  c.crta(A, B, "s-k1"); c.crta(B, C, "s-k1"); c.crta(C, D, "s-k1"); c.crta(D, A, "s-k1");
  c.crta(D, [3, 0], "s-k2"); c.crta(A, C, "s-k3");
  c.pravi([3, 0], [1, 0], [0, 1]);
  c.napis([5, 0], "a", "s-txt-k1", 0, 16, "middle");
  c.napis([5, 3], "c", "s-txt-k1", 0, -6, "middle");
  c.napis([1.5, 1.5], "b", "s-txt-k1", -8, 0, "end");
  c.napis([3, 2.3], "v", "s-txt-k2", -5, 4, "end");
  c.napis([1.5, 0], "(a − c)/2", "s-txt-b", 0, 16, "middle");
  c.napis([6.2, 2.1], "d", "s-txt-k3", 0, -6, "middle");
  return c.svg("Enakokraki trapez: višina odreže (a − c)/2, nato Pitagora za v in diagonalo d");
};

risbe.kvadrat_dvoclenika = () => {
  const c = platno("pr-kd", { x0: -0.8, x1: 6.0, y0: -0.8, y1: 5.4, u: 26, osi: false });
  const a = 3.2, b = 1.8, t = a + b;
  c.crta([0, 0], [t, 0], "s-k1"); c.crta([t, 0], [t, t], "s-k1"); c.crta([t, t], [0, t], "s-k1"); c.crta([0, t], [0, 0], "s-k1");
  c.crta([a, 0], [a, t], "s-pom"); c.crta([0, b], [t, b], "s-pom");
  c.napis([a / 2, b + a / 2], "a²", "s-txt-k1", 0, 5, "middle");
  c.napis([a + b / 2, b / 2], "b²", "s-txt-k2", 0, 5, "middle");
  c.napis([a + b / 2, b + a / 2], "ab", "s-txt-k3", 0, 5, "middle");
  c.napis([a / 2, b / 2], "ab", "s-txt-k3", 0, 5, "middle");
  c.napis([a / 2, t], "a", "s-txt-b", 0, -5, "middle");
  c.napis([a + b / 2, t], "b", "s-txt-b", 0, -5, "middle");
  c.napis([0, b + a / 2], "a", "s-txt-b", -6, 4, "end");
  c.napis([0, b / 2], "b", "s-txt-b", -6, 4, "end");
  return c.svg("(a + b)² = a² + 2ab + b²: kvadrat s stranico a + b razpade na štiri dele");
};

risbe.kombinatorika_drevo = () => {
  const c = platno("pr-kdr", { x0: -0.6, x1: 9.4, y0: -0.4, y1: 6.4, u: 24, osi: false });
  const O = [0, 3];
  const P = [[3, 4.6], [3, 1.4]];
  c.tocka(O);
  P.forEach((p, i) => {
    c.crta(O, p, "s-k1"); c.tocka(p, "s-k1"); c.napis(p, ["P₁", "P₂"][i], "s-txt-k1", 0, -8, "middle");
    [1, 0, -1].forEach((d, j) => {
      const q = [6, p[1] + d * 0.8];
      c.crta(p, q, "s-k2"); c.tocka(q, "s-k2");
      c.napis(q, `G${j + 1}`, "s-txt-k2", 6, 4, "start");
    });
  });
  c.napis([4.5, 6.2], "2 · 3 = 6 poti", "s-txt-b", 0, 4, "middle");
  return c.svg("Drevo možnosti: 2 predjedi in 3 glavne jedi dajo 2 · 3 = 6 kosil");
};

risbe.enotska_sin_cos = () => {
  const c = platno("pr-esc", { x0: -1.5, x1: 2.4, y0: -1.3, y1: 1.4, u: 70 });
  const a = Math.PI / 3, T = [Math.cos(a), Math.sin(a)];
  c.krivulja(0, 2 * Math.PI, (t) => [Math.cos(t), Math.sin(t)], "s-k1");
  c.crta([0, 0], T, "s-k1");
  c.crta([T[0], 0], T, "s-k2"); c.crta([0, 0], [T[0], 0], "s-k3");
  c.krivulja(0, a, (t) => [0.22 * Math.cos(t), 0.22 * Math.sin(t)], "s-pom");
  c.tocka(T, "s-k1");
  c.napis(T, "T(cos α, sin α)", "s-txt-k1", 8, 2, "start");
  c.napis([1.1, 1.2], "I: vse +", "s-txt-b", 0, 0, "middle");
  c.napis([T[0], T[1] / 2], "sin α", "s-txt-k2", 5, 4, "start");
  c.napis([T[0] / 2, 0], "cos α", "s-txt-k3", 0, 15, "middle");
  c.napis([0.28, 0.14], "α", "s-txt-b", 0, 4, "start");
  c.napis([0.25, 0.6], "1", "s-txt-k1", -4, 0, "end");
  c.napis([-1.1, 0.95], "II: sin +", "s-txt-b", 0, 0, "middle");
  c.napis([-1.1, -1.05], "III: tan +", "s-txt-b", 0, 0, "middle");
  c.napis([1.1, -1.05], "IV: cos +", "s-txt-b", 0, 0, "middle");
  return c.svg("Enotska krožnica: cos α je abscisa, sin α ordinata točke T; predznaki po kvadrantih");
};

risbe.krog_izsek_odsek = () => {
  const c = platno("pr-kio", { x0: -1.4, x1: 4.2, y0: -1.6, y1: 1.4, u: 56, osi: false });
  const a = Math.PI / 3, r = 1.1;
  c.krivulja(0, 2 * Math.PI, (t) => [r * Math.cos(t), r * Math.sin(t)], "s-pom");
  c.crta([0, 0], [r, 0], "s-k1"); c.crta([0, 0], [r * Math.cos(a), r * Math.sin(a)], "s-k1");
  c.krivulja(0, a, (t) => [r * Math.cos(t), r * Math.sin(t)], "s-k1");
  c.krivulja(0, a, (t) => [0.25 * Math.cos(t), 0.25 * Math.sin(t)], "s-pom");
  c.napis([0.3, 0.12], "α", "s-txt-b", 0, 4, "start");
  c.napis([0.55, 0], "r", "s-txt-k1", 0, 15, "middle");
  c.napis([0, -r], "izsek", "s-txt-k1", 0, 16, "middle");
  const X = 2.9;
  c.krivulja(0, 2 * Math.PI, (t) => [X + r * Math.cos(t), r * Math.sin(t)], "s-pom");
  c.crta([X, 0], [X + r, 0], "s-pom"); c.crta([X, 0], [X + r * Math.cos(a), r * Math.sin(a)], "s-pom");
  c.crta([X + r, 0], [X + r * Math.cos(a), r * Math.sin(a)], "s-k2");
  c.krivulja(0, a, (t) => [X + r * Math.cos(t), r * Math.sin(t)], "s-k2");
  c.napis([X, -r], "odsek = izsek − trikotnik", "s-txt-k2", 0, 16, "middle");
  return c.svg("Krožni izsek omejujeta polmera in lok; odsek je izsek brez trikotnika");
};

risbe.piramida_trikotniki = () => {
  const c = platno("pr-pt", { x0: -1.0, x1: 9.4, y0: -1.0, y1: 6.6, u: 24, osi: false });
  const A = [0, 0], B = [6, 0], C = [8.4, 2], D = [2.4, 2], S = [4.2, 1], V = [4.2, 6], M = [7.2, 1];
  c.crta(A, D, "s-pom"); c.crta(D, C, "s-pom"); c.crta(D, V, "s-pom");
  c.crta(A, B, "s-k1"); c.crta(B, C, "s-k1"); c.crta(A, V, "s-k1"); c.crta(B, V, "s-k1"); c.crta(C, V, "s-k1");
  c.crta(S, V, "s-k2"); c.crta(S, M, "s-k2"); c.crta(M, V, "s-k3"); c.crta(S, A, "s-k3");
  c.pravi(S, [1, 0], [0, 1]);
  c.tocka(S); c.tocka(V);
  c.napis([4.2, 3.6], "v", "s-txt-k2", -6, 4, "end");
  c.napis([5.7, 1], "a/2", "s-txt-k2", 0, 15, "middle");
  c.napis([5.7, 3.5], "v<tspan baseline-shift=\"sub\" font-size=\"70%\">s</tspan>", "s-txt-k3", 8, 0, "start");
  c.napis([2.1, 0.5], "d/2", "s-txt-k3", -4, -6, "end");
  c.napis([2.1, 3], "s", "s-txt-k1", -8, 0, "end");
  c.napis([3, 0], "a", "s-txt-k1", 0, 16, "middle");
  return c.svg("Pravilna piramida: Pitagora v trikotnikih (v, a/2, v<sub>s</sub>) in (v, d/2, s)");
};

risbe.statistika_histogram = () => {
  const c = platno("pr-sh", { x0: -2.6, x1: 23.5, y0: -2.6, y1: 14.2, u: 13, osi: false });
  const f = [3, 7, 12, 6, 2], sx = 0.4;
  c.crta([0, 0], [21.5, 0], "s-os"); c.crta([0, 0], [0, 13.5], "s-os");
  f.forEach((fi, i) => {
    const a = i * 10 * sx, b = (i + 1) * 10 * sx;
    c.d(`<rect class="${i === 2 ? "s-k2" : "s-k1"}" x="${c.X(a)}" y="${c.Y(fi)}" width="${c.X(b) - c.X(a)}" height="${c.Y(0) - c.Y(fi)}" fill-opacity="0.18"/>`);
    c.napis([(a + b) / 2, fi], String(fi), "s-txt-b", 0, -4, "middle");
  });
  for (let k = 0; k <= 5; k++) c.napis([k * 10 * sx, 0], String(k * 10), "s-txt-b", 0, 13, "middle");
  c.napis([21.5, 0], "točke", "s-txt-b", 0, 26, "end");
  c.napis([0, 13.5], "f", "s-txt-b", -6, 4, "end");
  c.napis([10, 12], "modalni razred [20, 30)", "s-txt-k2", 0, -18, "middle");
  return c.svg("Histogram: razredi na osi x, frekvence kot višine stolpcev; stolpci se dotikajo");
};

risbe.razcep_drevo = () => {
  const c = platno("pr-rd", { x0: -1.2, x1: 7.6, y0: -0.6, y1: 6.6, u: 26, osi: false });
  const vr = [[360, 2], [180, 2], [90, 2], [45, 3], [15, 3], [5, null]];
  vr.forEach(([n, p], i) => {
    const x = i * 1.1 + 1, y = 6 - i * 1.15;
    c.napis([x, y], String(n), p ? "s-txt-k1" : "s-txt-k2", 0, 5, "middle");
    if (p) {
      c.crta([x - 0.15, y - 0.25], [x - 0.75, y - 0.85], "s-pom");
      c.crta([x + 0.15, y - 0.25], [x + 0.95, y - 0.85], "s-pom");
      c.napis([x - 0.9, y - 1.15], String(p), "s-txt-k2", 0, 5, "middle");
    }
  });
  return c.svg("Drevo razcepa: 360 = 2³ · 3² · 5 (vedno deli z najmanjšim prafaktorjem)");
};

risbe.pravokotni_trikotnik = () => {
  const c = platno("pr-ptr", { x0: -0.8, x1: 8.8, y0: -1.6, y1: 4.6, u: 26, osi: false });
  const A = [0, 0], B = [8, 0], D = [4.5, 0], C = [4.5, Math.sqrt(4.5 * 3.5)];
  c.crta(A, B, "s-k1"); c.crta(B, C, "s-k1"); c.crta(C, A, "s-k1");
  c.crta(C, D, "s-k2");
  c.pravi(D, [1, 0], [0, 1]);
  const u1 = [(A[0] - C[0]), (A[1] - C[1])], u2 = [(B[0] - C[0]), (B[1] - C[1])];
  const n1 = Math.hypot(...u1), n2 = Math.hypot(...u2);
  c.pravi(C, [u1[0] / n1, u1[1] / n1], [u2[0] / n2, u2[1] / n2]);
  c.napis(A, "A", "s-txt-b", -6, 14, "end"); c.napis(B, "B", "s-txt-b", 6, 14, "start"); c.napis(C, "C", "s-txt-b", 0, -8, "middle");
  c.napis([2.25, C[1] / 2], "b", "s-txt-k1", -8, 0, "end");
  c.napis([6.25, C[1] / 2], "a", "s-txt-k1", 8, 0, "start");
  c.napis([4.5, C[1] / 2], "v", "s-txt-k2", 5, 4, "start");
  c.napis([2.25, 0], "q", "s-txt-k3", 0, 15, "middle");
  c.napis([6.25, 0], "p", "s-txt-k3", 0, 15, "middle");
  c.napis([4, 0], "c = p + q", "s-txt-b", 0, 32, "middle");
  c.napis(A, "α", "s-txt-b", 26, -5, "start");
  c.napis(B, "β", "s-txt-b", -26, -5, "end");
  return c.svg("Pravokotni trikotnik: sin α = a/c, cos α = b/c, tan α = a/b; a² = c·p, b² = c·q, v² = p·q");
};

risbe.odstotki_trak = () => {
  const c = platno("pr-ot", { x0: -0.6, x1: 10.8, y0: -1.6, y1: 2.6, u: 26, osi: false });
  const W = 10, h = 1, d = 0.15 * W;
  c.d(`<rect class="s-k1" x="${c.X(0)}" y="${c.Y(h)}" width="${c.X(W) - c.X(0)}" height="${c.Y(0) - c.Y(h)}" fill="none"/>`);
  c.d(`<rect class="s-k2" x="${c.X(0)}" y="${c.Y(h)}" width="${c.X(d) - c.X(0)}" height="${c.Y(0) - c.Y(h)}" fill="none"/>`);
  for (let k = 1; k < 10; k++) c.crta([k, 0], [k, h], "s-pom");
  c.napis([d / 2, h], "d = 12", "s-txt-k2", 0, -6, "middle");
  c.napis([W / 2 + 1, h], "osnova c = 80", "s-txt-k1", 0, -6, "middle");
  c.napis([d / 2, 0], "15 %", "s-txt-k2", 0, 15, "middle");
  c.napis([W, 0], "100 %", "s-txt-k1", 0, 15, "end");
  c.napis([5, 0], "vsak razdelek 10 %", "s-txt-b", 0, 34, "middle");
  return c.svg("Delež d je p % osnove c: d = p/100 · c, p = d/c · 100 %");
};

risbe.zaporedje_ag = () => {
  const c = platno("pr-zag", { x0: -0.8, x1: 9.6, y0: -1.0, y1: 9.0, u: 22, osi: false });
  c.crta([0, 0], [7, 0], "s-os"); c.crta([0, 0], [0, 8.7], "s-os");
  c.napis([7, 0], "n", "s-txt-b", 0, 15, "end"); c.napis([0, 8.7], "a<tspan baseline-shift=\"sub\" font-size=\"70%\">n</tspan>", "s-txt-b", -6, 6, "end");
  for (let n = 1; n <= 6; n++) {
    c.napis([n, 0], String(n), "s-txt-b", 0, 14, "middle");
    c.tocka([n, 1.5 + 1.1 * (n - 1)], "s-tocka"); c.tocka([n, 0.25 * Math.pow(2, n - 1)], "s-tocka-2");
  }
  c.crta([1, 1.5], [6, 7], "s-pom");
  c.napis([4, 4.8], "aritmetično: +d", "s-txt-k1", 10, 12, "start");
  c.napis([6, 8], "geometrijsko: ·q", "s-txt-k2", -10, 4, "end");
  return c.svg("Aritmetično zaporedje leži na premici (enaki koraki d), geometrijsko raste vedno hitreje (faktor q)");
};

risbe.satelit_tir = () => {
  const c = platno("pr-st", { x0: -4.4, x1: 6.2, y0: -3.6, y1: 3.8, u: 24, osi: false });
  const kr = (r, cls) => c.d(`<circle class="${cls}" cx="${c.X(0)}" cy="${c.Y(0)}" r="${r * 24}" fill="none"/>`);
  kr(1.6, "s-k1"); kr(3.2, "s-pom");
  c.d(`<defs><marker id="pr-st-q" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#5B6178"/></marker></defs>`);
  const vek = (a, b, cls) => c.d(`<line class="${cls}" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-st-q)"/>`);
  const S = [3.2, 0];
  c.tocka([0, 0]); c.tocka(S, "s-tocka-2");
  c.crta([0, 0], [0, -1.6], "s-k1"); c.napis([0, -0.8], "R", "s-txt-k1", 6, 4, "start");
  c.crta([0, -1.6], [0, -3.2], "s-k2"); c.napis([0, -2.4], "h", "s-txt-k2", 6, 4, "start");
  c.crta([0, 0], [-2.26, 2.26], "s-k3"); c.napis([-1.6, 1.6], "r = R + h", "s-txt-k3", -10, -6, "end");
  vek(S, [3.2, 2.2], "s-k2"); c.napis([3.2, 2.2], "v", "s-txt-k2", 8, 4, "start");
  vek(S, [2.0, 0], "s-k3"); c.napis([2.3, 0], "F<tspan baseline-shift=\"sub\" font-size=\"70%\">g</tspan>", "s-txt-k3", 0, 16, "middle");
  c.napis([0, 0], "M", "s-txt-b", -8, -6, "end");
  c.napis(S, "m", "s-txt-b", 8, 16, "start");
  return c.svg("Krožni tir: gravitacijska sila kaže v središče in je radialna sila, hitrost je tangentna");
};

risbe.atom_nivoji = () => {
  const c = platno("pr-an", { x0: -4.6, x1: 8.8, y0: -14.6, y1: 1.4, u: 14, osi: false });
  c.d(`<defs><marker id="pr-an-q" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#5B6178"/></marker></defs>`);
  const vek = (a, b, cls) => c.d(`<line class="${cls}" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-an-q)"/>`);
  const nv = [[1, -13.6], [2, -3.40], [3, -1.51]];
  c.crta([0, 0], [5, 0], "s-pom"); c.napis([5, 0], "n = ∞", "s-txt-b", 4, 4, "start"); c.napis([0, 0], "0 eV", "s-txt-b", -4, 4, "end");
  nv.forEach(([n, W]) => { c.crta([0, W], [5, W], "s-k1"); c.napis([5, W], "n = " + n, "s-txt-k1", 4, 4, "start"); });
  c.napis([0, -13.6], "−13,6 eV", "s-txt-b", -4, 4, "end");
  c.napis([0, -3.40], "−3,40 eV", "s-txt-b", -4, 8, "end");
  c.napis([0, -1.51], "−1,51", "s-txt-b", -4, 6, "end");
  vek([1, -1.51], [1, -3.40], "s-k2"); c.napis([1, -2.4], "656 nm", "s-txt-k2", 4, 4, "start");
  vek([3.2, -3.40], [3.2, -13.6], "s-k3"); c.napis([3.2, -8.5], "122 nm", "s-txt-k3", 4, 4, "start");
  vek([4.4, -13.6], [4.4, 0], "s-pom"); c.napis([4.4, -5], "13,6 eV", "s-txt-b", 4, 4, "start");
  return c.svg("Energijski nivoji vodika: navzdol atom izseva foton, navzgor ga absorbira; hν = W<sub>n</sub> − W<sub>m</sub>");
};

risbe.razpadni_zakon = () => {
  const c = platno("pr-rz", { x0: -1.4, x1: 9.2, y0: -1.2, y1: 5.0, u: 26, osi: false });
  c.crta([0, 0], [8.6, 0], "s-os"); c.crta([0, 0], [0, 4.7], "s-os");
  c.napis([8.6, 0], "t", "s-txt-b", 0, 15, "end"); c.napis([0, 4.7], "N", "s-txt-b", -6, 6, "end");
  const N0 = 4, T = 2;
  c.krivulja(0, 8.4, (t) => [t, N0 * Math.pow(2, -t / T)]);
  const lab = ["N₀", "N₀/2", "N₀/4", "N₀/8"];
  for (let k = 0; k <= 3; k++) {
    const t = k * T, y = N0 / Math.pow(2, k);
    if (k > 0) { c.crta([t, 0], [t, y], "s-pom"); c.crta([0, y], [t, y], "s-pom"); c.napis([t, 0], (k > 1 ? k : "") + "t½", "s-txt-k2", 0, 15, "middle"); }
    c.tocka([t, y]); c.napis([0, y], lab[k], "s-txt-b", -5, 4, "end");
  }
  return c.svg("Razpadni zakon: v vsakem razpolovnem času ostane polovica jeder (in polovična aktivnost)");
};

risbe.delo_ploscina = () => {
  const c = platno("pr-dp", { x0: -1.2, x1: 9.4, y0: -1.2, y1: 5.2, u: 24, osi: false });
  c.crta([0, 0], [8.8, 0], "s-os"); c.crta([0, 0], [0, 4.9], "s-os");
  c.napis([8.8, 0], "raztezek", "s-txt-b", 0, 15, "end"); c.napis([0, 4.9], "F", "s-txt-b", -6, 6, "end");
  c.d(`<path class="s-k2" d="M${c.X(0)},${c.Y(0)} L${c.X(6)},${c.Y(0)} L${c.X(6)},${c.Y(4)} Z" fill-opacity="0.15"/>`);
  c.crta([0, 0], [7.5, 5], "s-k1");
  c.crta([0, 4], [6, 4], "s-pom");
  c.napis([6, 0], "x", "s-txt-b", 0, 15, "middle");
  c.napis([0, 4], "kx", "s-txt-b", -5, 4, "end");
  c.napis([4.2, 1.1], "A = kx²/2", "s-txt-k2", 0, 4, "middle");
  c.napis([7.5, 5], "F = kx", "s-txt-k1", -6, 0, "end");
  return c.svg("Delo spremenljive sile je ploščina pod grafom F(x); pri vzmeti je to trikotnik");
};

risbe.ploscni_kondenzator = () => {
  const c = platno("pr-pk", { x0: -2.4, x1: 9.0, y0: -1.4, y1: 5.0, u: 24, osi: false });
  c.d(`<defs><marker id="pr-pk-q" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#5B6178"/></marker></defs>`);
  const vek = (a, b, cls) => c.d(`<line class="${cls}" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-pk-q)"/>`);
  c.d(`<rect class="s-k3" x="${c.X(0)}" y="${c.Y(0)}" width="${c.X(6) - c.X(0)}" height="5" fill="none"/>`);
  c.d(`<rect class="s-k1" x="${c.X(0)}" y="${c.Y(4)}" width="${c.X(6) - c.X(0)}" height="5" fill="none"/>`);
  c.napis([0, 4], "+", "s-txt-k1", -8, 6, "end"); c.napis([0, 0], "−", "s-txt-k3", -8, 6, "end");
  for (const x of [1, 2.5, 4, 5.5]) vek([x, 3.8], [x, 0.4], "s-pom");
  c.napis([1.75, 2.1], "E", "s-txt-b", 0, 4, "middle");
  c.crta([7, 0], [7, 4], "s-k2"); c.napis([7, 2], "d", "s-txt-k2", 6, 4, "start");
  c.tocka([4.75, 1.6], "s-tocka-2"); vek([4.75, 1.6], [4.75, 3.0], "s-k2");
  c.napis([4.75, 1.6], "e⁻", "s-txt-k2", 8, 12, "start");
  c.napis([4.75, 3.0], "F", "s-txt-k2", 8, 4, "start");
  c.napis([3, 4], "U = E·d", "s-txt-b", 0, -10, "middle");
  return c.svg("Homogeno polje med ploščama kaže od + proti −; sila na elektron kaže nasproti polju");
};

risbe.vezje_mesano = () => {
  const c = platno("pr-vm", { x0: -1.0, x1: 10.0, y0: -1.2, y1: 5.2, u: 24, osi: false });
  const up = (x, y, w, h, t) => { c.d(`<rect class="s-k1" x="${c.X(x)}" y="${c.Y(y + h / 2)}" width="${w * 24}" height="${h * 24}" fill="#fff"/>`); c.napis([x + w / 2, y], t, "s-txt-k1", 0, 4, "middle"); };
  c.crta([0, 0], [0, 1.9], "s-k3"); c.crta([0, 2.3], [0, 4], "s-k3"); c.crta([0, 4], [9, 4], "s-k3"); c.crta([9, 4], [9, 0], "s-k3");
  c.crta([0, 0], [4, 0], "s-k3"); c.crta([4, 0], [4, 1.2], "s-k3"); c.crta([4, 0], [4, -0.0], "s-k3");
  c.crta([4, 1.2], [9, 1.2], "s-k3"); c.crta([4, -0.6], [9, -0.6], "s-k3"); c.crta([4, 1.2], [4, -0.6], "s-k3"); c.crta([9, 1.2], [9, -0.6], "s-k3");
  up(1.8, 4, 2.0, 0.8, "R₁");
  up(5.5, 1.2, 2.0, 0.8, "R₂"); up(5.5, -0.6, 2.0, 0.8, "R₃");
  c.d(`<line class="s-k2" x1="${c.X(-0.3)}" y1="${c.Y(2.3)}" x2="${c.X(0.3)}" y2="${c.Y(2.3)}"/>`);
  c.d(`<line class="s-k2" x1="${c.X(-0.15)}" y1="${c.Y(1.9)}" x2="${c.X(0.15)}" y2="${c.Y(1.9)}"/>`);
  c.napis([0, 2.1], "U", "s-txt-k2", -10, 4, "end");
  c.napis([6.2, 2.5], "R₂₃ = R₂R₃/(R₂+R₃)", "s-txt-b", 0, 4, "middle");
  return c.svg("Sestavljeno vezje: najprej nadomesti vzporedni del, nato prištej zaporedni upor; R = R₁ + R₂₃");
};

risbe.graf_strmina = () => {
  const c = platno("pr-gs", { x0: -1.2, x1: 10.8, y0: -1.2, y1: 7.4, u: 22, osi: false });
  c.crta([0, 0], [8, 0], "s-os"); c.crta([0, 0], [0, 7.1], "s-os");
  c.napis([8, 0], "F [N]", "s-txt-b", 0, 15, "end"); c.napis([0, 7.1], "x [cm]", "s-txt-b", 6, 4, "start");
  const pts = [[1, 0.9], [2, 2.1], [3, 2.9], [4, 4.2], [5, 4.9], [6, 6.1]];
  pts.forEach((p) => c.tocka(p, "s-tocka-2"));
  c.crta([0, 0], [7, 7], "s-k1");
  c.crta([2, 2], [6, 2], "s-k2"); c.crta([6, 2], [6, 6], "s-k2");
  c.napis([4, 2], "ΔF = 4,0 N", "s-txt-k2", 0, 16, "middle");
  c.napis([6, 4], "Δx = 4,0 cm", "s-txt-k2", 6, 4, "start");
  c.napis([2, 2], "", "s-txt-b");
  return c.svg("Strmina = Δx/ΔF iz dveh oddaljenih točk na premici (ne merskih točk), z enotami");
};

risbe.trk_2d = () => {
  const c = platno("pr-t2", { x0: -1.0, x1: 9.6, y0: -1.0, y1: 6.0, u: 24, osi: false });
  c.d(`<defs><marker id="pr-t2-q" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#5B6178"/></marker></defs>`);
  const vek = (a, b, cls) => c.d(`<line class="${cls}" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-t2-q)"/>`);
  vek([0, 0], [6.4, 0], "s-k1"); vek([6.4, 0], [6.4, 4.8], "s-k3"); vek([0, 0], [6.4, 4.8], "s-k2");
  c.napis([3.2, 0], "G₁ = m₁v₁", "s-txt-k1", 0, 16, "middle");
  c.napis([6.4, 2.4], "G₂ = m₂v₂", "s-txt-k3", 6, 4, "start");
  c.napis([3.2, 2.4], "G = (m₁ + m₂)v", "s-txt-k2", -8, -6, "end");
  c.napis([0, 0], "φ", "s-txt-b", 30, -6, "start");
  return c.svg("Trk v dveh smereh: gibalni količini seštej kot vektorja; G = √(G₁² + G₂²), tan φ = G₂/G₁");
};

risbe.indukcija_palica = () => {
  const c = platno("pr-ip", { x0: -1.0, x1: 10.0, y0: -1.2, y1: 5.2, u: 24, osi: false });
  c.d(`<defs><marker id="pr-ip-q" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#5B6178"/></marker></defs>`);
  const vek = (a, b, cls) => c.d(`<line class="${cls}" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-ip-q)"/>`);
  for (const x of [1.2, 2.4, 3.6, 4.6, 6.4, 7.6]) for (const y of [0.9, 3.1]) c.napis([x, y], "×", "s-txt-b", 0, 4, "middle");
  for (const x of [1.2, 2.4, 3.6]) c.napis([x, 2], "×", "s-txt-b", 0, 4, "middle");
  c.crta([0, 0], [8.5, 0], "s-k1"); c.crta([0, 4], [8.5, 4], "s-k1");
  c.crta([0, 0], [0, 4], "s-k1");
  c.crta([5.4, -0.3], [5.4, 4.3], "s-k2");
  vek([5.4, 2], [7.4, 2], "s-k3");
  c.napis([7.4, 2], "v", "s-txt-k3", 6, 4, "start");
  c.napis([5.4, 4.3], "l", "s-txt-k2", 6, 4, "start");
  vek([0, 1.2], [0, 2.8], "s-k3");
  c.napis([0, 2], "Iᵢ", "s-txt-k3", -6, 4, "end");
  c.napis([8.5, 4], "B (v list)", "s-txt-b", 0, -8, "end");
  return c.svg("Palica drsi po tirnicah v polju B: Uᵢ = Blv, Iᵢ = Uᵢ/R; smer toka po Lenzu nasprotuje spremembi pretoka");
};

risbe.krozenje_naboja = () => {
  const c = platno("pr-kn", { x0: -4.4, x1: 6.0, y0: -3.6, y1: 3.6, u: 24, osi: false });
  c.d(`<defs><marker id="pr-kn-q" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#5B6178"/></marker></defs>`);
  const vek = (a, b, cls) => c.d(`<line class="${cls}" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-kn-q)"/>`);
  for (const [x, y] of [[-3.6, 2.8], [-3.6, -2.8], [3.6, 2.8], [3.6, -2.8], [-3.6, 0], [0, 3.2], [0, -3.2]]) c.napis([x, y], "×", "s-txt-b", 0, 4, "middle");
  c.krivulja(0, 2 * Math.PI, (t) => [2.5 * Math.cos(t), 2.5 * Math.sin(t)]);
  c.tocka([0, 0], "s-tocka-2");
  c.crta([0, 0], [-1.77, -1.77], "s-k1");
  c.napis([-0.88, -0.88], "r", "s-txt-k1", -6, -4, "end");
  c.tocka([2.5, 0], "s-tocka");
  vek([2.5, 0], [2.5, 2.2], "s-k3");
  c.napis([2.5, 2.2], "v", "s-txt-k3", 8, 4, "start");
  vek([2.5, 0], [1.0, 0], "s-k2");
  c.napis([2.5, 0], "F = evB", "s-txt-k2", 10, 18, "start");
  c.napis([5.8, 3.2], "B (v list)", "s-txt-b", 0, 4, "end");
  return c.svg("Pozitiven delec kroži v polju B: magnetna sila je centripetalna, evB = mv²/r, zato r = mv/(eB)");
};

risbe.skripec_vozicek = () => {
  const c = platno("pr-sv", { x0: -0.6, x1: 11.0, y0: -4.6, y1: 3.0, u: 24, osi: false });
  c.d(`<defs><marker id="pr-sv-q" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#5B6178"/></marker></defs>`);
  const vek = (a, b, cls) => c.d(`<line class="${cls}" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-sv-q)"/>`);
  c.crta([0, 0], [7.6, 0], "s-k1"); c.crta([7.6, 0], [7.6, -4.4], "s-k1");
  c.krivulja(0, 2 * Math.PI, (t) => [7.6 + 0.5 * Math.cos(t), 0.5 + 0.5 * Math.sin(t)]);
  c.d(`<rect class="s-k2" fill="none" x="${c.X(1.0)}" y="${c.Y(1.4)}" width="${2.8 * 24}" height="${1.2 * 24}"/>`);
  c.napis([2.4, 0.7], "m₁", "s-txt-k2", 0, 5, "middle");
  c.crta([3.8, 0.8], [7.6, 0.8], "s-k3"); c.crta([8.1, 0.5], [8.1, -1.6], "s-k3");
  c.d(`<rect class="s-k2" fill="none" x="${c.X(7.5)}" y="${c.Y(-1.6)}" width="${1.2 * 24}" height="${1.2 * 24}"/>`);
  c.napis([8.1, -2.2], "m₂", "s-txt-k2", 0, 5, "middle");
  vek([3.8, 1.9], [5.6, 1.9], "s-k3"); c.napis([5.6, 1.9], "F", "s-txt-k3", 6, 5, "start");
  vek([8.9, -1.8], [8.9, -0.6], "s-k3"); c.napis([8.9, -0.6], "F", "s-txt-k3", 6, 5, "start");
  vek([8.9, -2.6], [8.9, -4.2], "s-k2"); c.napis([8.9, -3.6], "m₂g", "s-txt-k2", 6, 5, "start");
  return c.svg("Voziček in utež na vrvici čez škripec: sistem poganja teža uteži; vrvica vleče voziček s silo F = m₁a");
};

risbe.nihanje_graf = () => {
  const c = platno("pr-ng", { x0: -2.4, x1: 11.4, y0: -3.6, y1: 3.8, u: 22, osi: false });
  c.d(`<defs><marker id="pr-ng-q" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#5B6178"/></marker></defs>`);
  const vek = (a, b, cls) => c.d(`<line class="${cls}" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-ng-q)"/>`);
  c.crta([0, 0], [10.6, 0], "s-os"); c.crta([0, -3.2], [0, 3.4], "s-os");
  c.napis([10.6, 0], "t", "s-txt-b", 0, 15, "end"); c.napis([0, 3.4], "x", "s-txt-b", 6, 4, "start");
  c.krivulja(0, 10, (t) => [t, 2.5 * Math.sin((2 * Math.PI * t) / 4)]);
  c.crta([-0.6, 2.5], [1, 2.5], "s-k2");
  vek([-0.5, 0], [-0.5, 2.4], "s-k2"); c.napis([-0.5, 1.2], "x₀", "s-txt-k2", -6, 4, "end");
  c.crta([1, 2.5], [1, 3.2], "s-k3"); c.crta([5, 2.5], [5, 3.2], "s-k3");
  vek([1, 3.0], [5, 3.0], "s-k3"); c.napis([3, 3.0], "t₀", "s-txt-k3", 0, -6, "middle");
  c.tocka([2, 0], "s-tocka"); c.napis([2, 0], "v največja", "s-txt-b", -4, 16, "end");
  c.tocka([7, -2.5], "s-tocka-2"); c.napis([7, -2.5], "a največji, v = 0", "s-txt-b", 8, 14, "start");
  return c.svg("x = x₀ sin ωt: amplituda x₀ od ravnovesne lege, nihajni čas t₀ od vrha do vrha");
};

risbe.segrevanje_led = () => {
  const c = platno("pr-sl", { x0: -1.6, x1: 11.6, y0: -2.2, y1: 6.2, u: 22, osi: false });
  c.crta([0, 0], [11, 0], "s-os"); c.crta([0, -1.8], [0, 5.8], "s-os");
  c.napis([11, 0], "Q", "s-txt-b", 0, 15, "end"); c.napis([0, 5.8], "T", "s-txt-b", 6, 4, "start");
  const p = [[0, -1.2], [0.8, 0], [4.2, 0], [5.6, 3.6], [10.2, 3.6], [10.8, 4.6]];
  for (let i = 0; i < p.length - 1; i++) c.crta(p[i], p[i + 1], i % 2 ? "s-k2" : "s-k1");
  c.napis([0, 0], "0 °C", "s-txt-b", -4, 4, "end"); c.napis([0, 3.6], "100 °C", "s-txt-b", -4, 4, "end");
  c.crta([0, 3.6], [5.6, 3.6], "s-os");
  c.napis([0.4, -0.6], "c(led) m ΔT", "s-txt-k1", 8, 10, "start");
  c.napis([2.5, 0], "taljenje qₜm", "s-txt-k2", 0, -6, "middle");
  c.napis([4.9, 1.8], "cm ΔT", "s-txt-k1", 8, 4, "start");
  c.napis([7.9, 3.6], "izparevanje qᵢm", "s-txt-k2", 0, -6, "middle");
  return c.svg("Segrevanje ledu do pare: na vodoravnih delih se T ne spreminja, toplota gre v fazni prehod");
};

risbe.vodoravni_met = () => {
  const c = platno("pr-vm", { x0: -1.6, x1: 10.8, y0: -1.4, y1: 6.4, u: 22, osi: false });
  c.d(`<defs><marker id="pr-vm-q" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#5B6178"/></marker></defs>`);
  const vek = (a, b, cls) => c.d(`<line class="${cls}" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-vm-q)"/>`);
  c.crta([-1.2, 5], [0, 5], "s-os"); c.crta([0, 5], [0, 0], "s-os"); c.crta([-1.2, 0], [10.4, 0], "s-os");
  c.krivulja(0, 7, (x) => [x, 5 - (5 * x * x) / 49]);
  c.tocka([0, 5], "s-tocka");
  vek([0, 5], [2.0, 5], "s-k3"); c.napis([2.0, 5], "v₀", "s-txt-k3", 4, -6, "start");
  const P = [4.2, 5 - (5 * 4.2 * 4.2) / 49];
  c.tocka(P, "s-tocka-2");
  vek(P, [P[0] + 2.0, P[1]], "s-k3"); c.napis([P[0] + 2.0, P[1]], "vₓ = v₀", "s-txt-k3", 6, 5, "start");
  vek(P, [P[0], P[1] - 2.4], "s-k2"); c.napis([P[0], P[1] - 2.4], "vᵧ = gt", "s-txt-k2", -6, 10, "end");
  vek(P, [P[0] + 2.0, P[1] - 2.4], "s-k1"); c.napis([P[0] + 2.0, P[1] - 2.4], "v", "s-txt-k1", 12, 2, "start");
  c.napis([0, 2.5], "h", "s-txt-b", -6, 4, "end");
  c.napis([3.5, 0], "D = v₀t", "s-txt-b", 0, 16, "middle");
  return c.svg("Vodoravni met: vodoravno enakomerno, navpično prosti pad; t = √(2h/g)");
};

risbe.klanec_sile = () => {
  const c = platno("pr-ks", { x0: -0.6, x1: 11.4, y0: -0.8, y1: 7.0, u: 22, osi: false });
  c.d(`<defs><marker id="pr-ks-q" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#5B6178"/></marker></defs>`);
  const vek = (a, b, cls) => c.d(`<line class="${cls}" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-ks-q)"/>`);
  const a = Math.PI / 6, ca = Math.cos(a), sa = Math.sin(a);
  c.crta([0, 0], [9.5, 0], "s-k1"); c.crta([9.5, 0], [9.5, 9.5 * Math.tan(a)], "s-k1"); c.crta([0, 0], [9.5, 9.5 * Math.tan(a)], "s-k1");
  c.krivulja(0, a, (t) => [1.6 * Math.cos(t), 1.6 * Math.sin(t)]);
  c.napis([1.6, 0.4], "α", "s-txt-b", 6, 2, "start");
  const T = [5.0 * ca - 0.5 * sa, 5.0 * sa + 0.5 * ca];
  const kv = [[-0.7, 0], [0.7, 0], [0.7, 1.0], [-0.7, 1.0]].map(([u, v]) => [5.0 * ca + u * ca - v * sa, 5.0 * sa + u * sa + v * ca]);
  c.d(`<polygon class="s-k2" fill="none" points="${kv.map(([x, y]) => `${c.X(x)},${c.Y(y)}`).join(" ")}"/>`);
  vek(T, [T[0], T[1] - 3.0], "s-k2"); c.napis([T[0], T[1] - 3.0], "Fg", "s-txt-k2", 4, 14, "start");
  vek(T, [T[0] - 3.0 * sa * ca, T[1] - 3.0 * sa * sa], "s-k3"); c.napis([T[0] - 3.0 * sa * ca, T[1] - 3.0 * sa * sa], "Fg sin α", "s-txt-k3", -6, 4, "end");
  vek(T, [T[0] + 3.0 * ca * sa, T[1] - 3.0 * ca * ca], "s-k3"); c.napis([T[0] + 3.0 * ca * sa, T[1] - 3.0 * ca * ca], "Fg cos α", "s-txt-k3", 6, 10, "start");
  vek(T, [T[0] - 2.6 * sa, T[1] + 2.6 * ca], "s-k1"); c.napis([T[0] - 2.6 * sa, T[1] + 2.6 * ca], "Fn", "s-txt-k1", -6, 0, "end");
  return c.svg("Telo na klancu: teža razpade na Fg sin α vzdolž klanca in Fg cos α pravokotno nanj; Fn = Fg cos α");
};

risbe.u_cev = () => {
  const c = platno("pr-uc", { x0: -1.0, x1: 10.6, y0: -0.9, y1: 7.8, u: 22, osi: false });
  const u = 22, L = 1.6, R = 6.6, yb = 2.6, r = 2.5, w = 0.6;
  const pot = (rr, y1, y2) => `M${c.X(L - (rr - r))},${c.Y(y1)} L${c.X(L - (rr - r))},${c.Y(yb)} A${rr * u},${rr * u} 0 0 0 ${c.X(R + (rr - r))},${c.Y(yb)} L${c.X(R + (rr - r))},${c.Y(y2)}`;
  c.d(`<path fill="none" stroke="#4C8FE9" stroke-opacity="0.35" stroke-width="${2 * w * u}" d="${pot(r, 4.0, 6.0)}"/>`);
  c.d(`<line stroke="#E9B44C" stroke-opacity="0.5" stroke-width="${2 * w * u}" x1="${c.X(L)}" y1="${c.Y(4.0)}" x2="${c.X(L)}" y2="${c.Y(7.0)}"/>`);
  c.d(`<path class="s-k1" fill="none" d="${pot(r + w, 7.6, 7.6)}"/>`);
  c.d(`<path class="s-k1" fill="none" d="${pot(r - w, 7.6, 7.6)}"/>`);
  c.crta([0.2, 4.0], [8.0, 4.0], "s-k2");
  c.napis([8.0, 4.0], "meja", "s-txt-k2", 4, 4, "start");
  c.crta([0.4, 4.0], [0.4, 7.0], "s-k3"); c.napis([0.4, 5.5], "h₁", "s-txt-k3", -4, 4, "end");
  c.crta([7.8, 4.0], [7.8, 6.0], "s-k3"); c.napis([7.8, 5.0], "h₂", "s-txt-k3", 6, 4, "start");
  c.napis([L, 5.5], "ρ₁", "s-txt-b", 0, 4, "middle");
  c.napis([R, 5.0], "ρ₂", "s-txt-b", 0, 4, "middle");
  return c.svg("U-cev: na ravnini skozi mejo sta tlaka enaka, ρ₁h₁ = ρ₂h₂; lažja tekočina sega višje");
};

risbe.pv_diagram = () => {
  const c = platno("pr-pv", { x0: -1.4, x1: 11.4, y0: -1.2, y1: 6.6, u: 22, osi: false });
  c.d(`<defs><marker id="pr-pv-q" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#5B6178"/></marker></defs>`);
  const vek = (a, b, cls) => c.d(`<line class="${cls}" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-pv-q)"/>`);
  c.crta([0, 0], [10.4, 0], "s-os"); c.crta([0, 0], [0, 6.2], "s-os");
  c.napis([10.4, 0], "V", "s-txt-b", 0, 15, "end"); c.napis([0, 6.2], "p", "s-txt-b", 6, 4, "start");
  c.krivulja(1.6, 10, (v) => [v, 8 / v]);
  c.napis([3.0, 8 / 3.0], "izoterma", "s-txt-k1", 8, 2, "start");
  const A = [2, 4], B = [8, 4], C = [8, 1];
  vek(A, B, "s-k2"); vek(B, C, "s-k3");
  c.tocka(A, "s-tocka"); c.tocka(B, "s-tocka"); c.tocka(C, "s-tocka");
  c.napis(A, "A", "s-txt-b", -6, -6, "end"); c.napis(B, "B", "s-txt-b", 6, -6, "start"); c.napis(C, "C", "s-txt-b", 6, 14, "start");
  c.napis([5, 4], "izobara (p stalen)", "s-txt-k2", 0, -8, "middle");
  c.napis([8, 2.5], "izohora", "s-txt-k3", 8, 4, "start");
  return c.svg("Diagram p–V: izobara vodoravna, izohora navpična, izoterma hiperbola pV = konst.; A in C na isti izotermi");
};

risbe.stojece_valovanje = () => {
  const c = platno("pr-sv2", { x0: -2.6, x1: 10.0, y0: -3.2, y1: 3.4, u: 22, osi: false });
  c.d(`<defs><marker id="pr-sv2-q" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#5B6178"/></marker></defs>`);
  const l = 9;
  c.crta([0, -1.8], [0, 1.8], "s-os"); c.crta([l, -1.8], [l, 1.8], "s-os");
  c.krivulja(0, l, (x) => [x, 1.5 * Math.sin((3 * Math.PI * x) / l)]);
  c.krivulja(0, l, (x) => [x, -1.5 * Math.sin((3 * Math.PI * x) / l)], "s-k2");
  for (let k = 0; k <= 3; k++) c.tocka([(k * l) / 3, 0], "s-tocka-2");
  c.napis([0, 0], "vozel", "s-txt-b", -8, 4, "end");
  c.napis([l / 6, 1.5], "hrbet", "s-txt-b", 0, -6, "middle");
  c.d(`<line class="s-k3" x1="${c.X(l / 3)}" y1="${c.Y(-2.4)}" x2="${c.X((2 * l) / 3)}" y2="${c.Y(-2.4)}" marker-start="url(#pr-sv2-q)" marker-end="url(#pr-sv2-q)"/>`);
  c.napis([l / 2, -2.4], "λ/2", "s-txt-k3", 0, 16, "middle");
  c.napis([l / 2, 2.6], "l = 3 · λ/2", "s-txt-b", 0, 0, "middle");
  return c.svg("Stoječe valovanje na struni (3. lastno nihanje): vozla λ/2 narazen, na krajiščih vozla");
};

risbe.leca_slika = () => {
  const c = platno("pr-ls", { x0: -7.4, x1: 9.4, y0: -3.6, y1: 3.4, u: 20, osi: false });
  c.d(`<defs><marker id="pr-ls-q" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#5B6178"/></marker></defs>`);
  const vek = (a, b, cls) => c.d(`<line class="${cls}" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-ls-q)"/>`);
  const f = 2.5, a = 4.5, P = 1.6, b = (a * f) / (a - f), S = (-P * b) / a;
  c.crta([-7.2, 0], [9.2, 0], "s-os");
  c.d(`<line class="s-k1" x1="${c.X(0)}" y1="${c.Y(-3.2)}" x2="${c.X(0)}" y2="${c.Y(3.2)}" marker-start="url(#pr-ls-q)" marker-end="url(#pr-ls-q)"/>`);
  c.tocka([-f, 0], "s-tocka-2"); c.tocka([f, 0], "s-tocka-2");
  c.napis([-f, 0], "F", "s-txt-b", 0, 16, "middle"); c.napis([f, 0], "F′", "s-txt-b", 0, 16, "middle");
  vek([-a, 0], [-a, P], "s-k2"); c.napis([-a, P], "P", "s-txt-k2", -6, 0, "end");
  vek([b, 0], [b, S], "s-k2"); c.napis([b, S], "S", "s-txt-k2", 6, 8, "start");
  c.crta([-a, P], [0, P], "s-k3"); c.crta([0, P], [b, S], "s-k3");
  c.crta([-a, P], [b, S], "s-k3");
  c.napis([-3.6, 0], "a", "s-txt-b", 0, 16, "middle");
  c.napis([4.4, 0], "b", "s-txt-b", 0, -6, "middle");
  return c.svg("Zbiralna leča: vzporedni žarek gre skozi F′, žarek skozi središče naravnost; 1/f = 1/a + 1/b");
};

risbe.alkalijske_talisca = () => {
  const c = platno("pr-at", { x0: -1.6, x1: 11.6, y0: -1.4, y1: 7.0, u: 20, osi: false });
  c.d(`<defs><marker id="pr-at-q" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#5B6178"/></marker></defs>`);
  const vek = (a, b, cls) => c.d(`<line class="${cls}" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-at-q)"/>`);
  const el = [["Li", 181], ["Na", 98], ["K", 64], ["Rb", 39], ["Cs", 28]];
  c.crta([0, 0], [10.2, 0], "s-os");
  el.forEach(([z, t], i) => {
    const x = 0.8 + i * 1.9, h = t / 32;
    c.d(`<rect class="s-k1" fill="#3B5BDB" fill-opacity="0.18" x="${c.X(x)}" y="${c.Y(h)}" width="${1.2 * 20}" height="${h * 20}"/>`);
    c.napis([x + 0.6, 0], z, "s-txt-b", 0, 16, "middle");
    c.napis([x + 0.6, h], `${t} °C`, "s-txt-k1", 0, -5, "middle");
  });
  vek([1.4, 6.4], [9.8, 6.4], "s-k2");
  c.napis([5.6, 6.4], "reaktivnost narašča", "s-txt-k2", 0, -6, "middle");
  return c.svg("Alkalijske kovine: navzdol po skupini atom raste, tališče pada, reaktivnost z vodo narašča");
};

risbe.ps_trendi = () => {
  const c = platno("pr-pt", { x0: -1.4, x1: 11.4, y0: -2.2, y1: 6.0, u: 26, osi: false });
  c.d(`<defs><marker id="pr-pt-q" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#5B6178"/></marker></defs>`);
  const vek = (a, b, cls) => c.d(`<line class="${cls}" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-pt-q)"/>`);
  const celica = (x, y, t) => { c.d(`<rect class="s-os" fill="none" x="${c.X(x)}" y="${c.Y(y + 1)}" width="26" height="26"/>`); if (t) c.napis([x + 0.5, y + 0.5], t, "s-txt-b", 0, 4, "middle"); };
  for (let r = 0; r < 4; r++) { celica(0, 3 - r, ["Li", "Na", "K", "Rb"][r]); celica(1, 3 - r, ["Be", "Mg", "Ca", "Sr"][r]); }
  for (let r = 0; r < 4; r++) for (let k = 0; k < 6; k++) celica(3 + k, 3 - r, r === 0 ? ["B", "C", "N", "O", "F", "Ne"][k] : r === 1 ? ["Al", "Si", "P", "S", "Cl", "Ar"][k] : "");
  vek([1.2, 4.6], [8.2, 4.6], "s-k2"); c.napis([4.7, 4.6], "Eᵢ, EN naraščata", "s-txt-k2", 0, -6, "middle");
  vek([10.0, -0.2], [10.0, 3.8], "s-k2");
  vek([8.2, -1.0], [1.2, -1.0], "s-k1"); c.napis([4.7, -1.0], "polmer narašča", "s-txt-k1", 0, 16, "middle");
  vek([-0.6, 3.8], [-0.6, -0.2], "s-k1");
  return c.svg("Trendi v periodnem sistemu: polmer narašča levo in navzdol, ionizacijska energija in elektronegativnost desno in navzgor (F)");
};

risbe.peptidna_vez = () => {
  const c = platno("pr-pv2", { x0: -0.4, x1: 16.4, y0: -2.2, y1: 3.0, u: 20, osi: false });
  const t = (x, y, s, cls = "s-txt-b") => c.napis([x, y], s, cls, 0, 5, "middle");
  t(0.6, 0, "H₂N"); c.crta([1.3, 0], [1.9, 0], "s-k1");
  t(2.4, 0, "CH"); c.crta([2.4, -0.4], [2.4, -1.1], "s-k1"); t(2.4, -1.5, "R₁");
  c.crta([2.9, 0], [3.5, 0], "s-k1");
  t(4.0, 0, "C", "s-txt-k2"); c.crta([3.9, 0.4], [3.9, 1.3], "s-k2"); c.crta([4.1, 0.4], [4.1, 1.3], "s-k2"); t(4.0, 1.7, "O", "s-txt-k2");
  c.crta([4.4, 0], [5.0, 0], "s-k2");
  t(5.5, 0, "N", "s-txt-k2"); c.crta([5.5, -0.4], [5.5, -1.1], "s-k2"); t(5.5, -1.5, "H", "s-txt-k2");
  c.crta([5.9, 0], [6.5, 0], "s-k1");
  t(7.0, 0, "CH"); c.crta([7.0, -0.4], [7.0, -1.1], "s-k1"); t(7.0, -1.5, "R₂");
  c.crta([7.5, 0], [8.1, 0], "s-k1"); t(9.0, 0, "COOH");
  c.d(`<rect fill="none" stroke="#C2410C" stroke-dasharray="4 3" x="${c.X(3.5)}" y="${c.Y(2.3)}" width="${2.6 * 20}" height="${4.3 * 20}" rx="6"/>`);
  t(4.8, 2.6, "peptidna vez", "s-txt-k2");
  t(13.4, 0.6, "N-konec levo,");
  t(13.4, -0.6, "C-konec desno");
  return c.svg("Dipeptid: peptidna vez –CO–NH– nastane iz COOH prve in NH₂ druge aminokisline, izstopi voda");
};

risbe.kisline_postopki = () => {
  const c = platno("pr-kp", { x0: -0.4, x1: 21.4, y0: -3.6, y1: 3.6, u: 18, osi: false });
  c.d(`<defs><marker id="pr-kp-q" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#5B6178"/></marker></defs>`);
  const vek = (a, b, cls) => c.d(`<line class="${cls}" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-kp-q)"/>`);
  const d = 6.6;
  const vrsta = (y, snovi, gor, dol, cls) => {
    snovi.forEach((t, i) => c.napis([1.2 + i * d, y], t, cls, 0, 5, "middle"));
    gor.forEach((t, i) => { vek([2.6 + i * d, y], [6.4 + i * d, y], "s-os"); c.napis([4.5 + i * d, y], t, "s-txt-b", 0, -7, "middle"); if (dol[i]) c.napis([4.5 + i * d, y], dol[i], "s-txt-b", 0, 16, "middle"); });
  };
  vrsta(1.8, ["S", "SO₂", "SO₃", "H₂SO₄"], ["+ O₂", "+ O₂, V₂O₅", "v H₂SO₄"], ["", "450 °C", "+ H₂O"], "s-txt-k2");
  vrsta(-2.0, ["NH₃", "NO", "NO₂", "HNO₃"], ["+ O₂, Pt", "+ O₂", "+ H₂O, O₂"], ["", "", ""], "s-txt-k1");
  return c.svg("Kontaktni (zgoraj) in Ostwaldov postopek (spodaj): 1 atom S → 1 H₂SO₄, 1 atom N → 1 HNO₃");
};

risbe.halogenoalkan_reakcije = () => {
  const c = platno("pr-hr", { x0: -0.4, x1: 17.0, y0: -4.0, y1: 4.0, u: 18, osi: false });
  c.d(`<defs><marker id="pr-hr-q" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#5B6178"/></marker></defs>`);
  const vek = (a, b, cls) => c.d(`<line class="${cls}" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-hr-q)"/>`);
  c.napis([2.6, 0], "CH₃CH₂Br", "s-txt-b", 0, 5, "middle");
  vek([5.0, 0.4], [10.4, 2.8], "s-k1"); vek([5.0, 0], [10.4, 0], "s-k3"); vek([5.0, -0.4], [10.4, -2.8], "s-k2");
  c.napis([13.8, 2.8], "CH₃CH₂OH", "s-txt-k1", 0, 5, "middle");
  c.napis([13.8, 0], "CH₃CH₂NH₂", "s-txt-k3", 0, 5, "middle");
  c.napis([13.8, -2.8], "CH₂=CH₂", "s-txt-k2", 0, 5, "middle");
  c.napis([7.0, 2.2], "NaOH (aq)", "s-txt-k1", -4, -2, "end");
  c.napis([7.7, 0], "NH₃", "s-txt-k3", 0, -6, "middle");
  c.napis([7.0, -2.2], "KOH v etanolu, Δ", "s-txt-k2", -4, 12, "end");
  return c.svg("Halogenoalkan: v vodni raztopini baze substitucija (alkohol), z amoniakom amin, z bazo v etanolu eliminacija (alken)");
};

risbe.energijski_diagram_kat = () => {
  const c = platno("pr-ek", { x0: -1.4, x1: 12.4, y0: -0.8, y1: 7.0, u: 20, osi: false });
  c.d(`<defs><marker id="pr-ek-q" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#5B6178"/></marker></defs>`);
  const dvo = (a, b, cls) => c.d(`<line class="${cls}" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-start="url(#pr-ek-q)" marker-end="url(#pr-ek-q)"/>`);
  c.crta([0, 0], [11.6, 0], "s-os"); c.crta([0, 0], [0, 6.6], "s-os");
  c.napis([0, 6.6], "H", "s-txt-b", 6, 4, "start"); c.napis([11.6, 0], "potek reakcije", "s-txt-b", 0, 15, "end");
  const R = 3.0, P = 1.2;
  const krivulja = (vrh, cls) => c.krivulja(0, 1, (t) => [1 + 9.6 * t, t < 0.5 ? R + (vrh - R) * Math.sin(Math.PI * t) ** 2 : P + (vrh - P) * Math.sin(Math.PI * t) ** 2], cls);
  krivulja(6.0, "s-k1"); krivulja(4.4, "s-k2");
  c.napis([5.8, 6.0], "brez katalizatorja", "s-txt-k1", 8, -4, "start");
  c.napis([5.8, 4.4], "s katalizatorjem", "s-txt-k2", 8, -2, "start");
  dvo([2.2, R], [2.2, 6.0], "s-k1"); c.napis([2.2, 4.5], "Eₐ", "s-txt-k1", -5, 4, "end");
  dvo([3.6, R], [3.6, 4.4], "s-k2"); c.napis([3.6, 3.7], "Eₐ′", "s-txt-k2", 5, 4, "start");
  dvo([10.8, R], [10.8, P], "s-k3"); c.napis([10.8, 2.1], "ΔH", "s-txt-k3", 5, 4, "start");
  c.crta([1, R], [10.8, R], "s-os");
  return c.svg("Katalizator zniža aktivacijsko energijo, ΔH ostane enaka (eksotermna reakcija)");
};

risbe.ekso_endo = () => {
  const c = platno("pr-ee", { x0: -1.2, x1: 25.4, y0: -1.2, y1: 6.8, u: 14, osi: false });
  c.d(`<defs><marker id="pr-ee-q" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#5B6178"/></marker></defs>`);
  const pus = (a, b, cls) => c.d(`<line class="${cls}" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-ee-q)"/>`);
  const panel = (x, R, P, vrh, naslov, dh) => {
    c.crta([x, 0], [x + 9.4, 0], "s-os"); c.crta([x, 0], [x, 6.2], "s-os");
    c.napis([x, 6.2], "H", "s-txt-b", 5, 4, "start");
    c.crta([x, R], [x + 8.9, R], "s-os"); c.crta([x, P], [x + 8.9, P], "s-os");
    c.krivulja(0, 1, (t) => [x + 0.5 + 7.2 * t, t < 0.5 ? R + (vrh - R) * Math.sin(Math.PI * t) ** 2 : P + (vrh - P) * Math.sin(Math.PI * t) ** 2], "s-k1");
    c.napis([x, R], "R", "s-txt-b", -4, 4, "end");
    c.napis([x, P], "P", "s-txt-b", -4, 4, "end");
    pus([x + 8.6, R], [x + 8.6, P], "s-k3");
    c.napis([x + 8.6, (R + P) / 2], dh, "s-txt-k3", 4, 4, "start");
    c.napis([x + 4.7, 0], naslov, "s-txt-b", 0, 15, "middle");
  };
  panel(0, 3.4, 1.2, 5.6, "eksotermna: P pod R", "ΔH &lt; 0");
  panel(13.4, 1.2, 3.4, 5.6, "endotermna: P nad R", "ΔH &gt; 0");
  return c.svg("Eksotermna sprošča toploto, endotermna jo porablja");
};

risbe.oblike_molekul = () => {
  const c = platno("pr-om", { x0: -1.9, x1: 21.2, y0: -3.0, y1: 2.0, u: 17, osi: false });
  const L = 1.15;
  const smer = (st) => [Math.cos((st * Math.PI) / 180), Math.sin((st * Math.PI) / 180)];
  const par = (o, st) => {
    const [ux, uy] = smer(st);
    for (const z of [-0.15, 0.15]) c.d(`<circle cx="${c.X(o[0] + 0.72 * ux - z * uy)}" cy="${c.Y(o[1] + 0.72 * uy + z * ux)}" r="2.3" fill="#5B6178"/>`);
  };
  const vez = (o, st, cls = "s-k1") => { const [ux, uy] = smer(st); const k = [o[0] + L * ux, o[1] + L * uy]; c.crta(o, k, cls); c.tocka(k, "s-tocka-2"); return k; };
  const plosca = (x, formula, ime, kot) => {
    c.napis([x, -1.65], formula, "s-txt-b", 0, 4, "middle");
    c.napis([x, -2.35], ime, "s-txt-k2", 0, 4, "middle");
    c.napis([x, -3.0], kot, "s-txt-k3", 0, 4, "middle");
  };
  let o = [0, 0.1]; vez(o, 180); vez(o, 0); c.tocka(o, "s-tocka"); plosca(0, "CO₂", "linearna", "180°");
  o = [4.8, 0.1]; vez(o, 90); vez(o, 210); vez(o, 330); c.tocka(o, "s-tocka"); plosca(4.8, "BF₃", "trikotna", "120°");
  o = [9.6, 0.1]; vez(o, 90); vez(o, 205); vez(o, 335); vez(o, 285, "s-pom"); c.tocka(o, "s-tocka"); plosca(9.6, "CH₄", "tetraedrična", "109,5°");
  o = [14.4, 0.1]; par(o, 90); vez(o, 205); vez(o, 335); vez(o, 285, "s-pom"); c.tocka(o, "s-tocka"); plosca(14.4, "NH₃", "piramidalna", "107°");
  o = [19.2, 0.1]; par(o, 55); par(o, 125); vez(o, 218); vez(o, 322); c.tocka(o, "s-tocka"); plosca(19.2, "H₂O", "kotna", "104,5°");
  return c.svg("Elektronski pari se odbijajo; prosti par (••) stisne kot med vezmi");
};

risbe.ravnotezje_c_t = () => {
  const c = platno("pr-rv", { x0: -1.4, x1: 13.2, y0: -1.2, y1: 6.6, u: 20, osi: false });
  c.crta([0, 0], [12.4, 0], "s-os"); c.crta([0, 0], [0, 6.2], "s-os");
  c.napis([0, 6.2], "c", "s-txt-b", 6, 4, "start"); c.napis([12.4, 0], "t", "s-txt-b", 0, 15, "end");
  const te = 6.0;
  const pad = (t) => Math.exp(-t / 1.4);
  c.krivulja(0, 12, (t) => [t, 1.1 + 3.9 * pad(t)], "s-k1");
  c.krivulja(0, 12, (t) => [t, 3.9 * 2 * (1 - pad(t)) * 0.62], "s-k2");
  c.napis([0, 5.0], "H₂, I₂", "s-txt-k1", -4, 4, "end");
  c.napis([12, 1.1], "H₂, I₂", "s-txt-k1", 0, -6, "end");
  c.napis([12, 4.84], "HI", "s-txt-k2", 0, -6, "end");
  c.crta([te, 0], [te, 5.9], "s-pom");
  c.napis([te, 5.9], "ravnotežje", "s-txt-k3", 4, 4, "start");
  c.napis([te / 2, 0], "c se spreminjajo", "s-txt-b", 0, 15, "middle");
  c.napis([(te + 12) / 2, 0], "c stalne", "s-txt-b", 0, 15, "middle");
  return c.svg("H₂ + I₂ ⇌ 2HI: koncentracije postanejo stalne, ne enake");
};

risbe.oksidacija_alkoholov = () => {
  const c = platno("pr-oa", { x0: 0, x1: 20, y0: 0.2, y1: 7.6, u: 18, osi: false });
  c.d(`<defs><marker id="pr-oa-q" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#5B6178"/></marker></defs>`);
  const pus = (a, b, cls = "s-k3") => c.d(`<line class="${cls}" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-oa-q)"/>`);
  const vr = [[5.6, "primarni", "R–CH₂OH", "aldehid R–CHO", "kislina R–COOH"], [3.4, "sekundarni", "R₂CH–OH", "keton R–CO–R", ""], [1.2, "terciarni", "R₃C–OH", "ni oksidacije", ""]];
  for (const [y, ime, f, p1, p2] of vr) {
    c.napis([0.2, y], ime, "s-txt-k2", 0, -9, "start");
    c.napis([0.2, y], f, "s-txt-b", 0, 8, "start");
    if (p1 === "ni oksidacije") { c.napis([8.8, y], "✗  " + p1, "s-txt-k1", 0, 4, "start"); continue; }
    pus([5.4, y], [8.4, y]); c.napis([8.6, y], p1, "s-txt-b", 0, 4, "start");
    if (p2) { pus([14.6, y], [16.2, y]); c.napis([16.3, y], "R–COOH", "s-txt-b", 0, 4, "start"); c.napis([16.3, y], "kislina", "s-txt-k2", 0, -10, "start"); }
  }
  c.napis([6.9, 7.0], "[O]: K₂Cr₂O₇ / H⁺", "s-txt-k3", 0, 4, "middle");
  return c.svg("Oranžen dikromat pozeleni (Cr³⁺) pri primarnem in sekundarnem alkoholu");
};

risbe.avogadro_posode = () => {
  const c = platno("pr-av", { x0: -0.4, x1: 18.4, y0: -2.2, y1: 5.6, u: 18, osi: false });
  const pos = [[0.6, 2.2], [2.5, 3.0], [3.2, 1.4], [0.9, 4.2], [3.3, 4.3], [1.6, 0.8]];
  const atom = (p, r, barva) => c.d(`<circle cx="${c.X(p[0])}" cy="${c.Y(p[1])}" r="${r}" fill="${barva}"/>`);
  const posoda = (x, ime, M, oblika) => {
    c.d(`<rect x="${c.X(x)}" y="${c.Y(5.0)}" width="${4.6 * 18}" height="${5.0 * 18}" rx="6" fill="none" stroke="#5B6178" stroke-width="1.6"/>`);
    for (const [px, py] of pos) oblika([x + 0.3 + px, py]);
    c.napis([x + 2.3, 0], ime, "s-txt-b", 0, 16, "middle");
    c.napis([x + 2.3, 0], M, "s-txt-k2", 0, 32, "middle");
  };
  posoda(0, "He", "M = 4 g/mol", (p) => atom(p, 4, "#94A0B8"));
  posoda(6.8, "N₂", "M = 28 g/mol", (p) => { atom([p[0] - 0.22, p[1]], 4.5, "#4F46E5"); atom([p[0] + 0.22, p[1]], 4.5, "#4F46E5"); });
  posoda(13.6, "CO₂", "M = 44 g/mol", (p) => { atom([p[0] - 0.42, p[1]], 4.5, "#DC2626"); atom(p, 5, "#334155"); atom([p[0] + 0.42, p[1]], 4.5, "#DC2626"); });
  return c.svg("Enaki p, T, V: enako število molekul, masa sorazmerna z M");
};

risbe.destilacija_nafte = () => {
  const c = platno("pr-dn", { x0: -5.4, x1: 15.6, y0: -0.6, y1: 10.4, u: 17, osi: false });
  c.d(`<defs><marker id="pr-dn-q" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#5B6178"/></marker></defs>`);
  const pus = (a, b, cls = "s-k3") => c.d(`<line class="${cls}" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-dn-q)"/>`);
  c.d(`<rect x="${c.X(0)}" y="${c.Y(10)}" width="${3 * 17}" height="${10 * 17}" rx="8" fill="none" stroke="#5B6178" stroke-width="1.8"/>`);
  const fr = [[9.0, "plin (C1–C4)", "< 40 °C"], [7.4, "bencin (C5–C10)", "40–180 °C"], [5.8, "kerozin (C10–C16)", "180–250 °C"], [4.2, "dizel (C16–C20)", "250–350 °C"], [2.6, "mazalna olja (C20–C40)", "350–500 °C"], [0.9, "ostanek: bitumen", "> 500 °C"]];
  for (const [y, ime, t] of fr) {
    if (y > 1) c.crta([0, y - 0.55], [3, y - 0.55], "s-pom");
    pus([3, y], [4.4, y]);
    c.napis([4.6, y], ime, "s-txt-b", 0, 4, "start");
    c.napis([-0.3, y], t.replace("<", "&lt;").replace(">", "&gt;"), "s-txt-k3", 0, 4, "end");
  }
  c.napis([1.5, 10], "hladneje", "s-txt-k1", 0, -6, "middle");
  c.napis([1.5, 0], "vroče (≈ 400 °C)", "s-txt-k2", 0, 15, "middle");
  return c.svg("Krajše molekule: nižje vrelišče, izhajajo višje v koloni");
};

risbe.galvanski_clen = () => {
  const c = platno("pr-gc", { x0: -0.6, x1: 16.6, y0: -1.4, y1: 9.4, u: 18, osi: false });
  c.d(`<defs><marker id="pr-gc-q" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#5B6178"/></marker></defs>`);
  const pus = (a, b, cls = "s-k3") => c.d(`<line class="${cls}" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-gc-q)"/>`);
  const casa = (x) => {
    c.d(`<path d="M${c.X(x)},${c.Y(5)} L${c.X(x)},${c.Y(0)} L${c.X(x + 5)},${c.Y(0)} L${c.X(x + 5)},${c.Y(5)}" fill="none" stroke="#5B6178" stroke-width="1.6"/>`);
    c.crta([x, 3.6], [x + 5, 3.6], "s-pom");
  };
  casa(0); casa(11);
  c.d(`<rect x="${c.X(2.2)}" y="${c.Y(6.4)}" width="${0.6 * 18}" height="${5.4 * 18}" fill="#94A0B8"/>`);
  c.d(`<rect x="${c.X(13.2)}" y="${c.Y(6.4)}" width="${0.6 * 18}" height="${5.4 * 18}" fill="#B87333"/>`);
  c.d(`<path d="M${c.X(4.0)},${c.Y(2.4)} L${c.X(4.0)},${c.Y(6.2)} L${c.X(12.0)},${c.Y(6.2)} L${c.X(12.0)},${c.Y(2.4)}" fill="none" stroke="#C2410C" stroke-width="7" stroke-opacity="0.35"/>`);
  c.napis([8, 6.2], "elektrolitski ključ", "s-txt-b", 0, 18, "middle");
  c.crta([2.5, 6.4], [2.5, 8.4], "s-os"); c.crta([2.5, 8.4], [13.5, 8.4], "s-os"); c.crta([13.5, 8.4], [13.5, 6.4], "s-os");
  c.d(`<circle cx="${c.X(8)}" cy="${c.Y(8.4)}" r="11" fill="#fff" stroke="#5B6178" stroke-width="1.6"/>`);
  c.napis([8, 8.4], "V", "s-txt-b", 0, 5, "middle");
  pus([4.2, 8.9], [6.6, 8.9]); c.napis([5.4, 8.9], "e⁻", "s-txt-k3", 0, -5, "middle");
  c.napis([1.1, 1.4], "Zn²⁺", "s-txt-b", 0, 4, "middle");
  c.napis([14.9, 1.4], "Cu²⁺", "s-txt-b", 0, 4, "middle");
  c.napis([2.5, 0], "anoda (−) Zn", "s-txt-k1", 0, 15, "middle");
  c.napis([2.5, 0], "oksidacija", "s-txt-k1", 0, 30, "middle");
  c.napis([13.5, 0], "katoda (+) Cu", "s-txt-k2", 0, 15, "middle");
  c.napis([13.5, 0], "redukcija", "s-txt-k2", 0, 30, "middle");
  return c.svg("Daniellov člen: E = 0,34 − (−0,76) = 1,10 V");
};

risbe.cepitev_vezi = () => {
  const c = platno("pr-cv", { x0: 0, x1: 20, y0: 0, y1: 7.6, u: 18, osi: false });
  c.d(`<defs><marker id="pr-cv-q" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#5B6178"/></marker><marker id="pr-cv-h" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5" stroke="#C2410C" stroke-width="2" fill="none"/></marker><marker id="pr-cv-p" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#C2410C"/></marker></defs>`);
  const lok = (a, b, h, m) => c.d(`<path d="M${c.X(a[0])},${c.Y(a[1])} Q${c.X((a[0] + b[0]) / 2)},${c.Y(a[1] + h)} ${c.X(b[0])},${c.Y(b[1])}" fill="none" stroke="#C2410C" stroke-width="1.6" marker-end="url(#${m})"/>`);
  const pus = (a, b) => c.d(`<line class="s-os" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-cv-q)"/>`);
  const vrsta = (y, ime, desno, opis) => {
    c.napis([0.3, y + 1.9], ime, "s-txt-k2", 0, 4, "start");
    c.napis([1.4, y], "A", "s-txt-b", 0, 5, "middle"); c.napis([2.6, y], "••", "s-txt-b", 0, 3, "middle"); c.napis([3.8, y], "B", "s-txt-b", 0, 5, "middle");
    pus([5.2, y], [7.6, y]);
    c.napis([8.2, y], desno, "s-txt-b", 0, 5, "start");
    c.napis([13.0, y], opis, "s-txt-k3", 0, 5, "start");
  };
  vrsta(5.0, "homolitska (svetloba, nepolarna vez)", "A•  +  •B", "→ radikala");
  lok([2.4, 5.3], [1.6, 5.4], 0.9, "pr-cv-h"); lok([2.8, 5.3], [3.6, 5.4], 0.9, "pr-cv-h");
  vrsta(1.4, "heterolitska (polarna vez)", "A⁺  +  :B⁻", "→ iona");
  lok([2.6, 1.7], [3.7, 1.8], 0.9, "pr-cv-p");
  return c.svg("Pri heterolitski cepitvi dobi par bolj elektronegativen atom");
};

risbe.cis_trans = () => {
  const c = platno("pr-ct", { x0: -0.8, x1: 19.4, y0: -2.4, y1: 3.6, u: 18, osi: false });
  const mol = (x, zgoraj) => {
    const A = [x + 2.6, 1.5], B = [x + 4.6, 1.5];
    c.crta(A, B, "s-k1"); c.crta([A[0] + 0.15, 1.2], [B[0] - 0.15, 1.2], "s-k1");
    const s = 0.9, h = 1.5;
    const sub = (C, dx, dy, txt, cls) => { const k = [C[0] + dx * s, C[1] + dy * h]; c.crta(C, [C[0] + dx * s * 0.7, C[1] + dy * h * 0.7], "s-os"); c.napis(k, txt, cls, 0, 5, "middle"); };
    sub(A, -1, 1, "CH₃", "s-txt-k2"); sub(A, -1, -1, "H", "s-txt-b");
    if (zgoraj) { sub(B, 1, 1, "CH₃", "s-txt-k2"); sub(B, 1, -1, "H", "s-txt-b"); }
    else { sub(B, 1, 1, "H", "s-txt-b"); sub(B, 1, -1, "CH₃", "s-txt-k2"); }
    c.napis([x + 3.6, -1.1], zgoraj ? "cis-but-2-en" : "trans-but-2-en", "s-txt-k3", 0, 5, "middle");
    c.napis([x + 3.6, -1.1], zgoraj ? "skupini na isti strani" : "skupini na nasprotnih straneh", "s-txt-b", 0, 21, "middle");
  };
  mol(0, true); mol(10.8, false);
  return c.svg("Vrtenje okoli dvojne vezi ni mogoče: dva različna izomera");
};

risbe.pse_bloki = () => {
  const c = platno("pr-pb", { x0: -0.6, x1: 18.6, y0: -3.6, y1: 8.0, u: 18, osi: false });
  const blok = (x, y, w, h, barva, ime) => {
    c.d(`<rect x="${c.X(x)}" y="${c.Y(y + h)}" width="${w * 18}" height="${h * 18}" fill="${barva}" fill-opacity="0.22" stroke="${barva}" stroke-width="1.4"/>`);
    c.napis([x + w / 2, y + h / 2], ime, "s-txt-b", 0, 5, "middle");
  };
  blok(0, 0, 2, 6, "#4F46E5", "s");
  c.d(`<rect x="${c.X(0)}" y="${c.Y(7)}" width="18" height="18" fill="#4F46E5" fill-opacity="0.22" stroke="#4F46E5" stroke-width="1.4"/>`);
  c.d(`<rect x="${c.X(17)}" y="${c.Y(7)}" width="18" height="18" fill="#DC2626" fill-opacity="0.22" stroke="#DC2626" stroke-width="1.4"/>`);
  blok(2, 0, 10, 4, "#C2410C", "d (prehodni)");
  blok(12, 0, 6, 6, "#DC2626", ""); c.napis([12.6, 0.8], "p", "s-txt-b", 0, 5, "middle");
  blok(2, -3.0, 14, 2, "#0F766E", "f (lantanoidi, aktinoidi)");
  c.d(`<path d="M${c.X(13)},${c.Y(6)} L${c.X(13)},${c.Y(5)} L${c.X(14)},${c.Y(5)} L${c.X(14)},${c.Y(4)} L${c.X(15)},${c.Y(4)} L${c.X(15)},${c.Y(3)} L${c.X(16)},${c.Y(3)} L${c.X(16)},${c.Y(2)} L${c.X(17)},${c.Y(2)} L${c.X(17)},${c.Y(1)}" fill="none" stroke="#111827" stroke-width="2.2"/>`);
  c.napis([6.2, 5.8], "kovine (levo)", "s-txt-k1", 0, 4, "middle");
  c.napis([17.2, 5.0], "nekovine", "s-txt-k2", 0, 4, "middle");
  c.napis([9.0, -0.5], "bazični oksidi  →  amfoterni  →  kislinski oksidi", "s-txt-k3", 0, 4, "middle");
  return c.svg("Stopničasta črta loči kovine od nekovin; ob njej so polkovine");
};

risbe.polimeri_mreze = () => {
  const c = platno("pr-pm", { x0: -0.4, x1: 18.4, y0: -1.8, y1: 5.0, u: 18, osi: false });
  const verige = (x, fazni) => {
    const ys = [0.6, 1.8, 3.0, 4.2];
    ys.forEach((y0, i) => c.krivulja(0, 5, (t) => [x + t, y0 + 0.25 * Math.sin(2.2 * t + fazni[i])], "s-k1"));
    return ys;
  };
  const most = (x, y0, y1, fz) => {
    const a = y0 + 0.25 * Math.sin(2.2 * (x.t) + fz[0]), b = y1 + 0.25 * Math.sin(2.2 * (x.t) + fz[1]);
    c.crta([x.x + x.t, a], [x.x + x.t, b], "s-k2");
  };
  const fz = [0, 1.3, 2.6, 0.7];
  const ys1 = verige(0, fz); const ys2 = verige(6.5, fz); const ys3 = verige(13, fz);
  for (const t of [1.2, 3.6]) most({ x: 6.5, t }, ys2[1], ys2[2], [fz[1], fz[2]]);
  for (const [t, i] of [[0.7, 0], [2.0, 1], [3.1, 2], [4.3, 0], [1.4, 2], [3.8, 1], [2.6, 0], [4.6, 2]]) most({ x: 13, t }, ys3[i], ys3[i + 1], [fz[i], fz[i + 1]]);
  c.napis([2.5, -0.2], "termoplast", "s-txt-b", 0, 12, "middle"); c.napis([2.5, -0.2], "linearne verige", "s-txt-k3", 0, 27, "middle");
  c.napis([9.0, -0.2], "elastomer", "s-txt-b", 0, 12, "middle"); c.napis([9.0, -0.2], "redki mostički", "s-txt-k3", 0, 27, "middle");
  c.napis([15.5, -0.2], "duroplast", "s-txt-b", 0, 12, "middle"); c.napis([15.5, -0.2], "gosto zamrežen", "s-txt-k3", 0, 27, "middle");
  return c.svg("Termoplast se pri segrevanju zmehča, duroplast razpade");
};

risbe.titracijska_krivulja = () => {
  const c = platno("pr-tk", { x0: -3.4, x1: 42, y0: -2.2, y1: 14.6, u: 8.4, osi: false });
  c.crta([0, 0], [40, 0], "s-os"); c.crta([0, 0], [0, 14], "s-os");
  for (const p of [0, 7, 14]) { c.crta([-0.6, p], [0, p], "s-os"); c.napis([0, p], String(p), "s-txt-b", -6, 4, "end"); }
  for (const v of [0, 25]) { c.crta([v, -0.3], [v, 0], "s-os"); c.napis([v, 0], String(v), "s-txt-b", 0, 14, "middle"); }
  c.napis([0, 14], "pH", "s-txt-b", 6, 4, "start"); c.napis([40, 0], "V(NaOH) / mL", "s-txt-b", 0, 14, "end");
  c.d(`<rect x="${c.X(0)}" y="${c.Y(10)}" width="${40 * 8.4}" height="${1.8 * 8.4}" fill="#DB2777" fill-opacity="0.13"/>`);
  c.napis([1, 9.1], "fenolftalein 8,2–10", "s-txt-k2", 0, 4, "start");
  const pH = (v) => {
    const ca = 0.1, cb = 0.1, Va = 25, Ka = 1.8e-5;
    const na = ca * Va, nb = cb * v, V = Va + v;
    if (v < 0.01) return -Math.log10(Math.sqrt(Ka * ca));
    if (nb < na - 1e-4) return -Math.log10(Ka * (na - nb) / nb);
    if (nb > na + 1e-4) return 14 + Math.log10((nb - na) / V);
    return 8.7;
  };
  c.krivulja(0, 24.85, (v) => [v, pH(v)], "s-k1");
  c.krivulja(25.15, 40, (v) => [v, pH(v)], "s-k1");
  c.crta([24.85, pH(24.85)], [25.15, pH(25.15)], "s-k1");
  c.crta([25, 0], [25, 8.7], "s-pom");
  c.tocka([25, 8.7], "s-tocka-2");
  c.napis([25, 8.7], "ekv. točka (pH ≈ 8,7)", "s-txt-k3", 8, 26, "start");
  return c.svg("CH₃COOH z NaOH: ekvivalentna točka je bazična");
};

risbe.topnostne_krivulje = () => {
  const c = platno("pr-tp", { x0: -14, x1: 104, y0: -12, y1: 92, u: 2.6, osi: false });
  const q = (t, g) => [t, g * 0.5];
  c.crta(q(0, 0), q(85, 0), "s-os"); c.crta(q(0, 0), q(0, 175), "s-os");
  for (const t of [0, 20, 40, 60, 80]) { c.crta(q(t, -5), q(t, 0), "s-os"); c.napis(q(t, 0), String(t), "s-txt-b", 0, 14, "middle"); }
  for (const g of [0, 50, 100, 150]) { c.crta(q(-2, g), q(0, g), "s-os"); c.napis(q(0, g), String(g), "s-txt-b", -5, 4, "end"); }
  c.napis(q(0, 175), "g / 100 g vode", "s-txt-b", 6, 4, "start"); c.napis(q(85, 0), "t / °C", "s-txt-b", 0, 28, "end");
  const interp = (pts) => (t) => { for (let i = 0; i < pts.length - 1; i++) { const [a, fa] = pts[i], [b, fb] = pts[i + 1]; if (t <= b) { const u = (t - a) / (b - a); const m0 = i > 0 ? (fb - pts[i - 1][1]) / (b - pts[i - 1][0]) : (fb - fa) / (b - a); const m1 = i < pts.length - 2 ? (pts[i + 2][1] - fa) / (pts[i + 2][0] - a) : (fb - fa) / (b - a); const h = b - a; const u2 = u * u, u3 = u2 * u; return q(t, (2 * u3 - 3 * u2 + 1) * fa + (u3 - 2 * u2 + u) * h * m0 + (-2 * u3 + 3 * u2) * fb + (u3 - u2) * h * m1); } } return q(t, pts[pts.length - 1][1]); };
  const kno3 = [[0, 13.3], [10, 20.9], [20, 31.6], [30, 45.8], [40, 63.9], [50, 85.5], [60, 110], [70, 138], [80, 169]];
  const kcl = [[0, 28], [20, 34], [40, 40], [60, 45.5], [80, 51]];
  const nacl = [[0, 35.7], [20, 36], [40, 36.6], [60, 37.3], [80, 38.4]];
  c.krivulja(0, 80, interp(kno3), "s-k1"); c.krivulja(0, 80, interp(kcl), "s-k2"); c.krivulja(0, 80, interp(nacl), "s-k3");
  c.napis(q(80, 169), "KNO₃", "s-txt-k1", 6, 4, "start");
  c.napis(q(80, 51), "KCl", "s-txt-k2", 6, 0, "start");
  c.napis(q(80, 38.4), "NaCl", "s-txt-k3", 6, 10, "start");
  c.crta(q(20, 0), q(20, 31.6), "s-pom"); c.crta(q(60, 0), q(60, 110), "s-pom");
  c.tocka(q(20, 31.6), "s-tocka-2"); c.tocka(q(60, 110), "s-tocka-2");
  c.napis(q(60, 110), "110 g", "s-txt-b", -6, -4, "end");
  c.napis(q(20, 31.6), "31,6", "s-txt-b", -4, -8, "end");
  return c.svg("Ohladimo 60 → 20 °C: izloči se 110 − 31,6 = 78,4 g KNO₃");
};

risbe.titracija_pribor = () => {
  const c = platno("pr-ti", { x0: -1, x1: 19, y0: -0.6, y1: 12.4, u: 17, osi: false });
  const S = (pts, extra = "") => c.d(`<path d="${pts.map((p, i) => (i ? "L" : "M") + c.X(p[0]) + "," + c.Y(p[1])).join(" ")}" fill="none" stroke="#5B6178" stroke-width="1.6" ${extra}/>`);
  c.crta([1.0, 0], [1.0, 12], "s-os"); c.crta([0, 0], [6, 0], "s-os");
  S([[1.0, 9.0], [3.6, 9.0]]);
  S([[3.6, 12], [3.6, 5.2], [4.0, 4.6], [4.4, 5.2], [4.4, 12]]);
  c.d(`<rect x="${c.X(3.6)}" y="${c.Y(11.2)}" width="${0.8 * 17}" height="${5.4 * 17}" fill="#4F46E5" fill-opacity="0.18"/>`);
  for (let y = 6.2; y < 11.6; y += 0.6) c.crta([3.6, y], [3.85, y], "s-os");
  c.crta([3.7, 4.9], [4.6, 4.9], "s-os");
  S([[3.4, 3.4], [3.4, 2.4], [2.2, 0.1], [5.8, 0.1], [4.6, 2.4], [4.6, 3.4]]);
  c.d(`<path d="M${c.X(2.5)},${c.Y(0.7)} L${c.X(5.5)},${c.Y(0.7)} L${c.X(5.8)},${c.Y(0.1)} L${c.X(2.2)},${c.Y(0.1)} Z" fill="#DB2777" fill-opacity="0.25"/>`);
  const oz = (p, q, t) => { c.crta(p, q, "s-pom"); c.napis(q, t, "s-txt-b", 4, 4, "start"); };
  oz([4.4, 10], [7.0, 10], "bireta: titrant, poraba V");
  oz([4.6, 4.9], [7.0, 6.0], "petelin: po kapljicah");
  oz([5.0, 2.0], [7.0, 3.2], "erlenmajerica: vzorec + indikator");
  oz([5.5, 0.5], [7.0, 1.0], "preskok barve: ekv. točka");
  return c.svg("Titracija: n(titrant) = c · V");
};

risbe.fazni_diagram_vode = () => {
  const c = platno("pr-fd", { x0: -2.6, x1: 15.4, y0: -1.8, y1: 9.4, u: 18, osi: false });
  c.crta([0, 0], [14, 0], "s-os"); c.crta([0, 0], [0, 9], "s-os");
  c.napis([0, 9], "p", "s-txt-b", 6, 4, "start"); c.napis([14, 0], "T", "s-txt-b", 0, 15, "end");
  const TT = [4.0, 1.6], KT = [12.5, 7.6];
  c.krivulja(0, 1, (t) => [0.6 + (TT[0] - 0.6) * t, 0.2 + (TT[1] - 0.2) * t ** 1.6], "s-k1");
  c.krivulja(0, 1, (t) => [TT[0] - 0.5 * t, TT[1] + 7.0 * t], "s-k1");
  c.krivulja(0, 1, (t) => [TT[0] + (KT[0] - TT[0]) * t, TT[1] + (KT[1] - TT[1]) * t ** 1.7], "s-k1");
  c.tocka(TT, "s-tocka-2"); c.tocka(KT, "s-tocka-2");
  c.napis(TT, "trojna točka", "s-txt-k2", 8, 14, "start");
  c.napis(KT, "kritična točka", "s-txt-k2", -6, -8, "end");
  c.napis([1.8, 3.4], "led", "s-txt-b", 0, 4, "middle");
  c.napis([6.6, 6.0], "voda", "s-txt-b", 0, 4, "middle");
  c.napis([11.0, 2.0], "para", "s-txt-b", 0, 4, "middle");
  c.crta([0, 5.0], [14, 5.0], "s-pom"); c.napis([0, 5.0], "101 kPa", "s-txt-k3", -4, 4, "end");
  c.napis([3.76, 0], "0 °C", "s-txt-k3", 0, 15, "middle"); c.napis([10.1, 0], "100 °C", "s-txt-k3", 0, 15, "middle");
  c.crta([3.76, 0], [3.76, 5.0], "s-pom"); c.crta([10.1, 0], [10.1, 5.0], "s-pom");
  return c.svg("Črta taljenja vode je nagnjena v levo: pod tlakom se led tali");
};

risbe.krizno_pravilo = () => {
  const c = platno("pr-kp", { x0: 0, x1: 20, y0: 0, y1: 6.4, u: 18, osi: false });
  c.d(`<defs><marker id="pr-kp-q" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#C2410C"/></marker></defs>`);
  const pus = (a, b) => c.d(`<line class="s-k3" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-kp-q)"/>`);
  c.d(`<text class="s-txt-b" x="${c.X(1.6)}" y="${c.Y(4.4)}" style="font-size:20px">Al</text><text class="s-txt-k2" x="${c.X(3.2)}" y="${c.Y(5.0)}" style="font-size:14px">3+</text>`);
  c.d(`<text class="s-txt-b" x="${c.X(6.0)}" y="${c.Y(4.4)}" style="font-size:20px">O</text><text class="s-txt-k2" x="${c.X(7.2)}" y="${c.Y(5.0)}" style="font-size:14px">2−</text>`);
  pus([3.7, 4.5], [7.45, 1.15]); pus([7.5, 4.5], [3.45, 1.15]);
  c.d(`<text class="s-txt-b" x="${c.X(1.6)}" y="${c.Y(1.0)}" style="font-size:20px">Al</text><text class="s-txt-k2" x="${c.X(3.2)}" y="${c.Y(0.6)}" style="font-size:14px">2</text>`);
  c.d(`<text class="s-txt-b" x="${c.X(6.0)}" y="${c.Y(1.0)}" style="font-size:20px">O</text><text class="s-txt-k2" x="${c.X(7.2)}" y="${c.Y(0.6)}" style="font-size:14px">3</text>`);
  c.napis([10, 4.4], "naboj enega iona", "s-txt-b", 0, 0, "start");
  c.napis([10, 3.4], "postane indeks drugega", "s-txt-b", 0, 0, "start");
  c.napis([10, 1.6], "2·(+3) + 3·(−2) = 0", "s-txt-k3", 0, 0, "start");
  c.napis([10, 0.6], "okrajšaj: Ca²⁺ O²⁻ → CaO", "s-txt-k3", 0, 0, "start");
  return c.svg("Formula ionske spojine: vsota nabojev je 0");
};

risbe.stehiometrija_pot = () => {
  const c = platno("pr-sp", { x0: 0, x1: 20, y0: 0, y1: 8.4, u: 18, osi: false });
  c.d(`<defs><marker id="pr-sp-q" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#5B6178"/></marker></defs>`);
  const dvo = (a, b) => c.d(`<line class="s-os" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-start="url(#pr-sp-q)" marker-end="url(#pr-sp-q)"/>`);
  const skatla = (p, t, cls) => { c.d(`<rect x="${c.X(p[0] - 1.6)}" y="${c.Y(p[1] + 0.7)}" width="${3.2 * 18}" height="${1.4 * 18}" rx="6" fill="#fff" stroke="#5B6178" stroke-width="1.4"/>`); c.napis(p, t, cls, 0, 5, "middle"); };
  const A = [7.0, 4.2], B = [13.0, 4.2];
  skatla(A, "n(A)", "s-txt-k1"); skatla(B, "n(B)", "s-txt-k1");
  dvo([8.7, 4.2], [11.3, 4.2]); c.napis([10, 4.2], "koeficienti", "s-txt-k3", 0, -17, "middle");
  const levo = [[1.6, 7.4, "m(A)", "÷ M"], [1.6, 4.2, "V(A)", "÷ 22,4 L/mol"], [1.6, 1.0, "N(A)", "÷ N_A"]];
  for (const [x, y, t, o] of levo) { skatla([x, y], t, "s-txt-b"); dvo([x + 1.7, y], [A[0] - 1.7, A[1] + (y - A[1]) * 0.25]); }
  const desno = [[18.4, 7.4, "m(B)"], [18.4, 4.2, "V(B)"], [18.4, 1.0, "N(B)"]];
  for (const [x, y, t] of desno) { skatla([x, y], t, "s-txt-b"); dvo([B[0] + 1.7, B[1] + (y - B[1]) * 0.25], [x - 1.7, y]); }
  c.napis([4.9, 6.5], "÷ M", "s-txt-k2", 0, 0, "start");
  c.napis([4.3, 4.2], "÷ Vₘ", "s-txt-k2", 0, -6, "middle");
  c.napis([4.9, 1.9], "÷ Nₐ", "s-txt-k2", 0, 6, "start");
  c.napis([15.1, 6.5], "· M", "s-txt-k2", 0, 0, "end");
  c.napis([15.7, 4.2], "· Vₘ", "s-txt-k2", 0, -6, "middle");
  c.napis([15.1, 1.9], "· Nₐ", "s-txt-k2", 0, 6, "end");
  return c.svg("Vedno prek množine: m → n(A) → n(B) → m, V ali N (V pri n. p.: 22,4 L/mol)");
};

risbe.mesalni_kriz = () => {
  const c = platno("pr-mk", { x0: 0, x1: 20, y0: 0, y1: 8, u: 18, osi: false });
  const skatla = (p, t, cls, w = 3.8) => { c.d(`<rect x="${c.X(p[0] - w / 2)}" y="${c.Y(p[1] + 0.7)}" width="${w * 18}" height="${1.4 * 18}" rx="6" fill="#fff" stroke="#5B6178" stroke-width="1.4"/>`); c.napis(p, t, cls, 0, 5, "middle"); };
  c.crta([4.2, 6.3], [15.2, 1.7], "s-os"); c.crta([4.2, 1.7], [15.2, 6.3], "s-os");
  skatla([2.2, 6.6], "w₁ = 30 %", "s-txt-k1");
  skatla([2.2, 1.4], "w₂ = 10 %", "s-txt-k2");
  skatla([10, 4], "w = 25 %", "s-txt-b");
  skatla([17.4, 6.6], "25 − 10 = 15", "s-txt-k1", 5);
  skatla([17.4, 1.4], "30 − 25 = 5", "s-txt-k2", 5);
  c.napis([10, 7.6], "razlike beri navzkriž", "s-txt-k3", 0, 0, "middle");
  c.napis([10, 0.3], "m₁ : m₂ = 15 : 5 = 3 : 1", "s-txt-b", 0, 0, "middle");
  return c.svg("Pravilo križa: masno razmerje raztopin za mešanje (voda ima w = 0 %)");
};

risbe.linearni_trend = () => {
  const c = platno("pr-lt", { x0: -0.9, x1: 9.6, y0: -1.6, y1: 9.4, u: 24, osi: false });
  const q = (t, y) => [t, (y - 20) * 0.45];
  c.crta(q(0, 20), q(9, 20), "s-os"); c.crta(q(0, 20), q(0, 40), "s-os");
  for (let t = 1; t <= 7; t++) { c.crta(q(t, 19.5), q(t, 20), "s-os"); c.napis(q(t, 20), String(t - 4), "s-txt-k2", 0, 14, "middle"); }
  for (const y of [20, 30, 40]) { c.crta(q(-0.15, y), q(0, y), "s-os"); c.napis(q(0, y), String(y), "s-txt-b", -5, 4, "end"); }
  c.napis(q(9, 20), "T", "s-txt-k2", 0, 14, "end"); c.napis(q(0, 40), "y", "s-txt-b", 6, 4, "start");
  const y = [23, 27, 25, 32, 33, 28, 35];
  c.krivulja(0.5, 8.6, (t) => q(t, 29 + 1.643 * (t - 4)), "s-k1");
  y.forEach((v, i) => { c.crta(q(i + 1, v), q(i + 1, 29 + 1.643 * (i - 3)), "s-pom"); c.tocka(q(i + 1, v), "s-tocka-2"); });
  c.tocka(q(4, 29));
  c.napis(q(4, 29), "â = ȳ", "s-txt-k1", 8, 16, "start");
  c.napis(q(8.6, 29 + 1.643 * 4.6), "y = 29 + 1,64T", "s-txt-k1", -4, -8, "end");
  return c.svg("Trend gre skozi (0, ȳ); naklon b̂ je sprememba na eno obdobje");
};

risbe.binomska_stolpci = () => {
  const c = platno("pr-bs", { x0: -1.4, x1: 12.2, y0: -1.3, y1: 7.6, u: 22, osi: false });
  const p = [0.028, 0.121, 0.233, 0.267, 0.2, 0.103, 0.037, 0.009, 0.001, 0, 0];
  const v = (y) => y * 24;
  c.crta([-0.6, 0], [11.8, 0], "s-os"); c.crta([-0.6, 0], [-0.6, 7.2], "s-os");
  for (const y of [0.1, 0.2]) { c.crta([-0.75, v(y)], [-0.6, v(y)], "s-os"); c.napis([-0.6, v(y)], String(y).replace(".", ","), "s-txt-b", -5, 4, "end"); }
  p.forEach((q, k) => {
    if (q > 0) c.d(`<rect x="${c.X(k - 0.35)}" y="${c.Y(v(q))}" width="${0.7 * 22}" height="${c.Y(0) - c.Y(v(q))}" fill="${k <= 2 ? "#DC2626" : "#4F46E5"}" fill-opacity="0.35" stroke="${k <= 2 ? "#DC2626" : "#4F46E5"}"/>`);
    c.napis([k, 0], String(k), "s-txt-b", 0, 14, "middle");
  });
  c.crta([3, 0], [3, 7.2], "s-pom");
  c.napis([3, 7.2], "M = np = 3", "s-txt-k1", 6, 6, "start");
  c.napis([1, v(0.233)], "P(X ≤ 2)", "s-txt-k2", 0, -24, "middle");
  c.napis([11.8, 0], "k", "s-txt-b", 0, 14, "end");
  return c.svg("B(10; 0,3): višina stolpca je P(X = k), vsota vseh je 1");
};

risbe.tabela_2x2 = () => {
  const c = platno("pr-t2", { x0: 0, x1: 16, y0: 0, y1: 7.2, u: 20, osi: false });
  const celica = (x, y, t, cls, w = 3) => { c.d(`<rect x="${c.X(x)}" y="${c.Y(y + 1.6)}" width="${w * 20}" height="${1.6 * 20}" fill="#fff" stroke="#5B6178" stroke-width="1.2"/>`); c.napis([x + w / 2, y + 0.8], t, cls, 0, 5, "middle"); };
  celica(3, 4, "f₁₁", "s-txt-k1"); celica(6, 4, "f₁₂", "s-txt-k2"); celica(9, 4, "f₁•", "s-txt-b");
  celica(3, 2.4, "f₂₁", "s-txt-k2"); celica(6, 2.4, "f₂₂", "s-txt-k1"); celica(9, 2.4, "f₂•", "s-txt-b");
  celica(3, 0.8, "f•₁", "s-txt-b"); celica(6, 0.8, "f•₂", "s-txt-b"); celica(9, 0.8, "n", "s-txt-b");
  c.napis([4.5, 6.1], "Y₁", "s-txt-b", 0, 0, "middle"); c.napis([7.5, 6.1], "Y₂", "s-txt-b", 0, 0, "middle"); c.napis([10.5, 6.1], "Σ", "s-txt-b", 0, 0, "middle");
  c.napis([2.6, 4.8], "X₁", "s-txt-b", 0, 5, "end"); c.napis([2.6, 3.2], "X₂", "s-txt-b", 0, 5, "end"); c.napis([2.6, 1.6], "Σ", "s-txt-b", 0, 5, "end");
  c.crta([5.1, 4.55], [6.9, 3.45], "s-k1"); c.crta([6.9, 4.55], [5.1, 3.45], "s-k2");
  c.napis([12.4, 4.8], "f₁₁f₂₂", "s-txt-k1", 0, 5, "start");
  c.napis([12.4, 3.2], "− f₁₂f₂₁", "s-txt-k2", 0, 5, "start");
  c.napis([12.4, 1.6], "χ² ≥ 3,841", "s-txt-b", 0, 5, "start");
  return c.svg("Navzkrižna produkta v števcu, štiri robne vsote v imenovalcu");
};

risbe.korelacija_oblaki = () => {
  const c = platno("pr-ko", { x0: 0, x1: 21, y0: -1.4, y1: 6.4, u: 21, osi: false });
  const pts = [[0.3, 0.2], [0.8, 0.5], [1.4, 0.3], [1.9, 0.9], [2.4, 0.6], [3.0, 1.0], [3.4, 0.7], [3.9, 1.2], [0.6, 0.9], [2.7, 0.4], [1.1, 0.7], [3.6, 0.9]];
  const okvir = (x, t, f, cls) => {
    c.crta([x, 0], [x + 6, 0], "s-os"); c.crta([x, 0], [x, 5.4], "s-os");
    for (const [a, b] of pts) { const [u, v] = f(a, b); c.tocka([x + 0.5 + u * 1.25, 0.4 + v * 1.1], "s-tocka-2"); }
    c.napis([x + 3, 0], t, cls, 0, 18, "middle");
  };
  okvir(0.3, "r ≈ 0,9", (a, b) => [a, a + (b - 0.65) * 1.3], "s-txt-k1");
  okvir(7.4, "r ≈ −0,9", (a, b) => [a, 4 - a + (b - 0.65) * 1.3], "s-txt-k2");
  okvir(14.5, "r ≈ 0", (a, b) => [a, ((a * 7.3 + b * 13.1) % 4.2)], "s-txt-b");
  return c.svg("Smer oblaka da predznak r, ožina oblaka pa moč povezanosti");
};

risbe.interval_zaupanja = () => {
  const c = platno("pr-iz", { x0: -4.2, x1: 4.2, y0: -1.5, y1: 4.6, u: 34, osi: false });
  const g = (x) => 4 * Math.exp(-x * x / 2);
  const z = 1.96;
  c.crta([-4, 0], [4, 0], "s-os");
  const obm = (a, b, barva) => { const t = []; for (let i = 0; i <= 40; i++) { const x = a + (b - a) * i / 40; t.push(`${c.X(x)},${c.Y(g(x))}`); } c.d(`<path d="M${c.X(a)},${c.Y(0)}L${t.join("L")}L${c.X(b)},${c.Y(0)}Z" fill="${barva}" fill-opacity="0.22" stroke="none"/>`); };
  obm(-z, z, "#4F46E5"); obm(-4, -z, "#DC2626"); obm(z, 4, "#DC2626");
  c.krivulja(-4, 4, (x) => [x, g(x)], "s-k1");
  c.crta([0, 0], [0, 4], "s-pom");
  c.napis([0, 1.6], "1 − α", "s-txt-k1", 0, 0, "middle");
  c.napis([-2.6, 0.5], "α/2", "s-txt-k2", 0, 0, "middle"); c.napis([2.6, 0.5], "α/2", "s-txt-k2", 0, 0, "middle");
  c.crta([-z, 0], [-z, -0.25], "s-os"); c.crta([z, 0], [z, -0.25], "s-os");
  c.napis([0, 0], "x̄", "s-txt-b", 0, 16, "middle");
  c.napis([-z, 0], "x̄ − TS", "s-txt-b", 0, 16, "middle"); c.napis([z, 0], "x̄ + TS", "s-txt-b", 0, 16, "middle");
  c.napis([0, 0], "TS = z · s/√n  (n < 30: t)", "s-txt-k1", 0, 38, "middle");
  return c.svg("Interval zaupanja: osrednja ploščina 1 − α, v vsakem repu α/2");
};

risbe.histogram_mere = () => {
  const c = platno("pr-hm", { x0: -12, x1: 112, y0: -9, y1: 33, u: 3.8, osi: false });
  const f = [10, 19, 25, 21, 5];
  c.crta([0, 0], [104, 0], "s-os"); c.crta([0, 0], [0, 30], "s-os");
  f.forEach((v, i) => c.d(`<rect x="${c.X(i * 20)}" y="${c.Y(v)}" width="${20 * 3.8}" height="${c.Y(0) - c.Y(v)}" fill="#4F46E5" fill-opacity="0.2" stroke="#4F46E5"/>`));
  for (let x = 0; x <= 100; x += 20) c.napis([x, 0], String(x), "s-txt-b", 0, 14, "middle");
  for (const y of [10, 20]) { c.crta([-1.5, y], [0, y], "s-os"); c.napis([0, y], String(y), "s-txt-b", -5, 4, "end"); }
  c.crta([40, 19], [60, 25], "s-pom"); c.crta([40, 25], [60, 21], "s-pom");
  const crta = (x, t, cls, dy) => { c.crta([x, 0], [x, 29], cls === "s-txt-k1" ? "s-k1" : cls === "s-txt-k2" ? "s-k2" : "s-k3"); c.napis([x, 29], t, cls, 0, dy, "middle"); };
  crta(52, "Mo = 52", "s-txt-k1", -4);
  crta(48.8, "Me = 48,8", "s-txt-k2", -16);
  c.napis([104, 0], "točke", "s-txt-b", 0, 28, "end"); c.napis([0, 30], "f", "s-txt-b", 6, 4, "start");
  c.napis([80, 23], "x̄ = 48", "s-txt-b", 0, 0, "start");
  return c.svg("Modus je pri križišču črt v najvišjem stolpcu, mediana deli ploščino na pol");
};

risbe.drevo_verjetnosti = () => {
  const c = platno("pr-dv", { x0: 0, x1: 22, y0: -0.4, y1: 8.4, u: 20, osi: false });
  const P = [1, 4], H1 = [7, 6.6], H2 = [7, 1.4];
  const A1 = [13.5, 7.6], N1 = [13.5, 5.6], A2 = [13.5, 2.4], N2 = [13.5, 0.4];
  c.crta(P, H1, "s-k1"); c.crta(P, H2, "s-k1");
  c.crta(H1, A1, "s-k2"); c.crta(H1, N1, "s-pom"); c.crta(H2, A2, "s-k2"); c.crta(H2, N2, "s-pom");
  c.tocka(P);
  c.napis(H1, "H₁", "s-txt-b", 4, -8, "middle"); c.napis(H2, "H₂", "s-txt-b", 4, 16, "middle");
  c.napis([4, 5.6], "0,6", "s-txt-k1", -6, 0, "end"); c.napis([4, 2.4], "0,4", "s-txt-k1", -6, 10, "end");
  c.napis([10.2, 7.4], "0,02", "s-txt-k2", 0, -4, "middle"); c.napis([10.2, 2.2], "0,05", "s-txt-k2", 0, -6, "middle");
  c.napis(A1, "A: 0,6 · 0,02 = 0,012", "s-txt-k2", 6, 5, "start");
  c.napis(N1, "Ā", "s-txt-b", 6, 5, "start");
  c.napis(A2, "A: 0,4 · 0,05 = 0,020", "s-txt-k2", 6, 5, "start");
  c.napis(N2, "Ā", "s-txt-b", 6, 5, "start");
  return c.svg("P(A) = 0,012 + 0,020 = 0,032; P(H₂ | A) = 0,020 / 0,032 = 0,625");
};

risbe.regresija_ostanki = () => {
  const c = platno("pr-ro", { x0: -0.8, x1: 9.6, y0: -0.9, y1: 10.2, u: 21, osi: false });
  c.crta([0, 0], [6.6, 0], "s-os"); c.crta([0, 0], [0, 9.8], "s-os");
  for (let x = 1; x <= 5; x++) c.napis([x, 0], String(x), "s-txt-b", 0, 14, "middle");
  for (const y of [2, 4, 6, 8]) { c.crta([-0.12, y], [0, y], "s-os"); c.napis([0, y], String(y), "s-txt-b", -5, 4, "end"); }
  const y = [3, 5, 6, 8, 8];
  c.krivulja(0, 5.8, (x) => [x, 2.1 + 1.3 * x], "s-k1");
  y.forEach((v, i) => { const x = i + 1; c.crta([x, v], [x, 2.1 + 1.3 * x], "s-k2"); c.tocka([x, v], "s-tocka-2"); });
  c.tocka([3, 6]);
  c.napis([3, 6], "(x̄, ȳ)", "s-txt-k1", -8, -6, "end");
  c.napis([5, 8], "εᵢ", "s-txt-k2", 8, 12, "start");
  c.napis([5.8, 2.1 + 1.3 * 5.8], "ŷ = 2,1 + 1,3x", "s-txt-k1", 8, 6, "start");
  c.napis([0, 2.1], "â", "s-txt-k1", 8, 4, "start");
  return c.svg("Premica gre skozi (x̄, ȳ) in minimizira vsoto kvadratov ostankov εᵢ");
};

risbe.kriticno_obmocje = () => {
  const c = platno("pr-ko2", { x0: -4.2, x1: 4.2, y0: -1.6, y1: 4.8, u: 34, osi: false });
  const g = (x) => 4 * Math.exp(-x * x / 2);
  const z = 1.645;
  c.crta([-4, 0], [4, 0], "s-os");
  const t = []; for (let i = 0; i <= 40; i++) { const x = z + (4 - z) * i / 40; t.push(`${c.X(x)},${c.Y(g(x))}`); }
  c.d(`<path d="M${c.X(z)},${c.Y(0)}L${t.join("L")}L${c.X(4)},${c.Y(0)}Z" fill="#DC2626" fill-opacity="0.3" stroke="none"/>`);
  c.krivulja(-4, 4, (x) => [x, g(x)], "s-k1");
  c.crta([z, 0], [z, 3.4], "s-k2");
  c.napis([z, 3.4], "zα = 1,645", "s-txt-k2", 4, -6, "start");
  c.napis([2.6, 0.6], "α", "s-txt-k2", 0, 0, "middle");
  c.napis([-2.4, 2.8], "H₀ ne zavrnemo", "s-txt-k1", 0, 0, "middle");
  c.napis([3.1, 0], "zavrnemo H₀", "s-txt-k2", 0, 16, "middle");
  c.napis([0, 0], "0", "s-txt-b", 0, 16, "middle");
  c.tocka([2.61, 0]); c.napis([2.61, 0], "z = 2,61", "s-txt-b", 0, 34, "middle");
  return c.svg("Desnostranski test (H₁: μ > μ₀): kritično območje je desni rep s ploščino α");
};

risbe.merske_lestvice = () => {
  const c = platno("pr-ml", { x0: 0, x1: 25.6, y0: 0, y1: 7.6, u: 19, osi: false });
  const sk = (p, t, cls, w) => { c.d(`<rect x="${c.X(p[0] - w / 2)}" y="${c.Y(p[1] + 0.65)}" width="${w * 19}" height="${1.3 * 19}" rx="6" fill="#fff" stroke="#5B6178" stroke-width="1.3"/>`); c.napis(p, t, cls, 0, 5, "middle"); };
  const q = [[3.2, 6.4, "vrstni red?"], [10.4, 6.4, "enake razlike?"], [17.6, 6.4, "prava ničla?"]];
  const k = [[3.2, 1.2, "nominalna"], [10.4, 1.2, "ordinalna"], [17.6, 1.2, "intervalna"], [22.8, 3.8, "razmernostna"]];
  c.crta([5.4, 6.4], [7.5, 6.4], "s-k1"); c.crta([13.3, 6.4], [15.4, 6.4], "s-k1"); c.crta([19.8, 6.1], [22.0, 4.45], "s-k1");
  for (const [x] of q) c.crta([x, 5.75], [x, 1.85], "s-k2");
  q.forEach(([x, y, t]) => sk([x, y], t, "s-txt-b", x === 10.4 ? 5.8 : 4.4));
  k.forEach(([x, y, t], i) => sk([x, y], t, i === 3 ? "s-txt-k1" : "s-txt-k2", i === 3 ? 5.2 : 4.2));
  c.napis([6.45, 6.4], "da", "s-txt-k1", 0, -6, "middle"); c.napis([14.35, 6.4], "da", "s-txt-k1", 0, -6, "middle"); c.napis([21.0, 5.4], "da", "s-txt-k1", 8, 0, "start");
  for (const [x] of q) c.napis([x, 3.8], "ne", "s-txt-k2", 6, 4, "start");
  return c.svg("Merske lestvice: odgovarjaj na vprašanja od leve proti desni");
};

risbe.normalna_sigma = () => {
  const c = platno("pr-ns", { x0: -3.8, x1: 3.8, y0: -1.3, y1: 4.6, u: 46, osi: false });
  const g = (x) => 4 * Math.exp(-x * x / 2);
  c.crta([-3.7, 0], [3.7, 0], "s-os");
  const obm = (a, b, barva, o) => { const t = []; for (let i = 0; i <= 40; i++) { const x = a + (b - a) * i / 40; t.push(`${c.X(x)},${c.Y(g(x))}`); } c.d(`<path d="M${c.X(a)},${c.Y(0)}L${t.join("L")}L${c.X(b)},${c.Y(0)}Z" fill="${barva}" fill-opacity="${o}" stroke="none"/>`); };
  obm(-2, 2, "#4F46E5", 0.12); obm(-1, 1, "#4F46E5", 0.22);
  c.krivulja(-3.7, 3.7, (x) => [x, g(x)], "s-k1");
  for (const k of [-2, -1, 0, 1, 2]) c.crta([k, 0], [k, g(k)], "s-pom");
  const oz = ["μ−2σ", "μ−σ", "μ", "μ+σ", "μ+2σ"];
  [-2, -1, 0, 1, 2].forEach((k, i) => c.napis([k, 0], oz[i], "s-txt-b", 0, 15, "middle"));
  c.napis([0, 1.4], "68 %", "s-txt-k1", 0, 0, "middle");
  c.napis([-1.5, 0.35], "95 %", "s-txt-k1", 0, 0, "middle");
  c.napis([0, 0], "z = (x − μ) / σ", "s-txt-k2", 0, 34, "middle");
  return c.svg("Pravilo 68–95: znotraj μ ± σ je 68 %, znotraj μ ± 2σ pa 95 % vrednosti");
};

risbe.rastna_krivulja = () => {
  const c = platno("pr-rk", { x0: -0.8, x1: 12.4, y0: -1.4, y1: 6.2, u: 34, osi: false });
  c.crta([0, 0], [12, 0], "s-os"); c.crta([0, 0], [0, 5.8], "s-os");
  const f = (t) => t < 2.6 ? 0.5 + 0.04 * t : t < 6 ? 0.6 + 4 / (1 + Math.exp(-2.6 * (t - 4.3))) - 0.0 : t < 9 ? 4.55 : 4.55 - 0.55 * (t - 9);
  const t = []; for (let i = 0; i <= 120; i++) { const x = i / 10; t.push(`${c.X(x)},${c.Y(f(x))}`); }
  c.d(`<path d="M${t.join("L")}" fill="none" class="s-k1"/>`);
  for (const x of [2.6, 6, 9]) c.crta([x, 0], [x, 5.4], "s-pom");
  c.napis([1.3, 5.1], "lag", "s-txt-k2", 0, 0, "middle"); c.napis([1.3, 4.6], "prilagajanje", "s-txt-b", 0, 0, "middle");
  c.napis([4.3, 5.1], "eksponentna", "s-txt-k2", 0, 0, "middle"); c.napis([4.3, 4.6], "N = N₀·2ⁿ", "s-txt-b", 0, 0, "middle");
  c.napis([7.5, 5.1], "stacionarna", "s-txt-k2", 0, 0, "middle"); c.napis([7.5, 3.9], "rojstva = smrti", "s-txt-b", 0, 0, "middle");
  c.napis([10.5, 5.1], "odmiranje", "s-txt-k2", 0, 0, "middle"); c.napis([10.3, 2.0], "zmanjka hrane", "s-txt-b", 0, 0, "middle");
  c.napis([12, 0], "čas", "s-txt-b", 0, 16, "end");
  c.napis([0, 5.8], "log N", "s-txt-b", 6, 4, "start");
  return c.svg("Rastna krivulja bakterij v zaprti posodi: štiri faze");
};

risbe.osmoza_krompir = () => {
  const c = platno("pr-ok", { x0: -1.6, x1: 7.4, y0: -5.4, y1: 5.2, u: 30, osi: false });
  c.crta([0, 0], [7, 0], "s-os"); c.crta([0, -5], [0, 4.8], "s-os");
  const d = [[0, 8], [2, 2], [4, -4], [6, -9]].map(([x, y]) => [x, y / 2]);
  for (let i = 0; i < 3; i++) c.crta(d[i], d[i + 1], "s-k1");
  d.forEach((p) => c.tocka(p));
  [0, 2, 4, 6].forEach((x) => { c.crta([x, -0.12], [x, 0.12], "s-os"); });
  c.napis([2, 0], "0,2", "s-txt-b", 0, 18, "middle"); c.napis([4, 0], "0,4", "s-txt-b", 0, 18, "middle"); c.napis([6, 0], "0,6", "s-txt-b", 0, -8, "middle");
  c.tocka([2.7, 0], "s-tocka-2");
  c.crta([2.7, 0], [2.7, -2.4], "s-pom");
  c.napis([2.7, -2.4], "izotonična ≈ 0,27 mol/L", "s-txt-k2", 0, 16, "middle");
  c.napis([0.3, 4.4], "Δm / %", "s-txt-b", 4, 0, "start");
  c.napis([7, 0], "c", "s-txt-b", 0, -8, "end");
  c.napis([1.5, 3.4], "voda vstopa", "s-txt-k1", 0, 0, "start");
  c.napis([4.6, -1.0], "voda izstopa", "s-txt-k1", 0, 0, "start");
  return c.svg("Koščki krompirja v raztopinah saharoze: presečišče z osjo x je koncentracija celic");
};

risbe.dna_cikel = () => {
  const c = platno("pr-dc", { x0: -1.4, x1: 16.6, y0: -1.6, y1: 5.4, u: 26, osi: false });
  c.crta([0, 0], [16.2, 0], "s-os"); c.crta([0, 0], [0, 5], "s-os");
  for (const y of [1, 2, 4]) { c.crta([-0.12, y], [0.12, y], "s-os"); c.napis([0, y], ["", "c", "2c", "", "4c"][y], "s-txt-b", -6, 4, "end"); }
  const m = [[0, 2], [1.5, 2], [2.8, 4], [5.6, 4], [5.6, 2], [7.4, 2]];
  c.d(`<path d="M${m.map(([x, y]) => c.X(x) + "," + c.Y(y)).join("L")}" fill="none" class="s-k1"/>`);
  const z = [[8.6, 2], [10, 2], [11.3, 4], [13.2, 4], [13.2, 2], [14.6, 2], [14.6, 1], [16, 1]];
  c.d(`<path d="M${z.map(([x, y]) => c.X(x) + "," + c.Y(y)).join("L")}" fill="none" class="s-k2"/>`);
  c.crta([8, 0], [8, 4.8], "s-pom");
  c.napis([0.75, 2], "G1", "s-txt-b", 0, -6, "middle"); c.napis([2.15, 3], "S", "s-txt-b", -8, 0, "end");
  c.napis([4.2, 4], "G2 + mitoza", "s-txt-b", 0, -6, "middle"); c.napis([6.5, 2], "hčeri", "s-txt-b", 0, -6, "middle");
  c.napis([12.25, 4], "mejoza I", "s-txt-b", 0, -6, "middle"); c.napis([13.9, 2], "II", "s-txt-b", 0, -6, "middle");
  c.napis([15.3, 1], "gamete", "s-txt-b", 0, 16, "middle");
  c.napis([3.7, 0], "MITOZA", "s-txt-k1", 0, 18, "middle"); c.napis([12.3, 0], "MEJOZA", "s-txt-k2", 0, 18, "middle");
  c.napis([0, 5], "DNA", "s-txt-b", 6, 4, "start");
  return c.svg("Količina DNA: mitoza 2c → 4c → 2c, mejoza 2c → 4c → 2c → c");
};

risbe.rodovnik = () => {
  const c = platno("pr-rod", { x0: -0.6, x1: 11.8, y0: -1.2, y1: 5.6, u: 30, osi: false });
  const r = 0.42;
  const kv = (p, poln) => c.d(`<rect x="${c.X(p[0] - r)}" y="${c.Y(p[1] + r)}" width="${2 * r * 30}" height="${2 * r * 30}" fill="${poln ? "#4F46E5" : "#fff"}" stroke="#1F2440" stroke-width="1.5"/>`);
  const kr = (p, poln, pol) => c.d(`<circle cx="${c.X(p[0])}" cy="${c.Y(p[1])}" r="${r * 30}" fill="${poln ? "#4F46E5" : "#fff"}" stroke="#1F2440" stroke-width="1.5"/>` + (pol ? `<circle cx="${c.X(p[0])}" cy="${c.Y(p[1])}" r="${r * 12}" fill="#4F46E5"/>` : ""));
  c.crta([2 + r, 4.4], [4 - r, 4.4], "s-os"); c.crta([3, 4.4], [3, 3.4], "s-os"); c.crta([1.5, 3.4], [4.5, 3.4], "s-os");
  for (const x of [1.5, 3, 4.5]) c.crta([x, 3.4], [x, 2.6 + r], "s-os");
  kv([2, 4.4], false); kr([4, 4.4], false);
  kv([1.5, 2.6], false); kr([3, 2.6], true); kv([4.5, 2.6], false);
  c.napis([0.6, 4.4], "I", "s-txt-b", 0, 5, "middle"); c.napis([0.6, 2.6], "II", "s-txt-b", 0, 5, "middle");
  c.napis([2, 4.4], "Aa", "s-txt-k2", 0, -18, "middle"); c.napis([4, 4.4], "Aa", "s-txt-k2", 0, -18, "middle");
  c.napis([3, 2.6], "aa", "s-txt-k2", 0, 30, "middle");
  c.napis([3, 0.6], "zdrava starša, bolan otrok", "s-txt-k1", 0, 0, "middle");
  c.napis([3, 0.6], "→ recesivno", "s-txt-k1", 0, 18, "middle");
  kv([8, 4.6], false); c.napis([8.7, 4.6], "moški", "s-txt-b", 0, 5, "start");
  kr([8, 3.5], false); c.napis([8.7, 3.5], "ženska", "s-txt-b", 0, 5, "start");
  kv([8, 2.4], true); c.napis([8.7, 2.4], "bolan", "s-txt-b", 0, 5, "start");
  kr([8, 1.3], false, true); c.napis([8.7, 1.3], "prenašalka (X)", "s-txt-b", 0, 5, "start");
  return c.svg("Rodovnik: zapolnjen znak je bolan; bolna hči zdravega očeta izključi X-vezano recesivno");
};

risbe.spirogram = () => {
  const c = platno("pr-sp", { x0: -1.6, x1: 18.4, y0: -0.8, y1: 6.6, u: 28, osi: false });
  c.crta([0, 0], [15, 0], "s-os"); c.crta([0, 0], [0, 6.2], "s-os");
  const f = (t) => t < 6 ? 2.75 + 0.25 * Math.sin(t * Math.PI) : t < 8 ? (t < 7 ? 2.75 + 2.75 * Math.sin((t - 6) * Math.PI / 2) : 5.5 - 4.6 * Math.sin((t - 7) * Math.PI / 2)) : t < 9 ? 0.9 + 1.85 * Math.sin((t - 8) * Math.PI / 2) : 2.75 + 0.25 * Math.sin((t - 9) * Math.PI);
  const t = []; for (let i = 0; i <= 600; i++) { const x = i / 50; t.push(`${c.X(x)},${c.Y(f(x))}`); }
  c.d(`<path d="M${t.join("L")}" fill="none" class="s-k1"/>`);
  const pus = (x, a, b, txt, cls) => { c.crta([x, a], [x, b], cls); c.crta([x - 0.15, a], [x + 0.15, a], cls); c.crta([x - 0.15, b], [x + 0.15, b], cls); c.napis([x, (a + b) / 2], txt, cls.replace("s-", "s-txt-"), 6, 4, "start"); };
  pus(1.5, 2.5, 3, "", "s-k2"); c.napis([1.5, 3], "dihalni volumen 0,5 L", "s-txt-k2", -8, -14, "start");
  c.crta([7, 5.5], [13, 5.5], "s-pom"); c.crta([8, 0.9], [13, 0.9], "s-pom");
  pus(12.6, 0.9, 5.5, "vitalna kapaciteta", "s-k2");
  c.napis([0, 6.2], "V / L", "s-txt-b", 6, 4, "start"); c.napis([15, 0], "t", "s-txt-b", 0, -8, "end");
  c.napis([7, 5.5], "največji vdih", "s-txt-b", 0, -8, "middle"); c.napis([8, 0.9], "največji izdih", "s-txt-b", 0, 16, "middle");
  c.napis([3, 0], "Vmin = VD · f", "s-txt-k1", 0, -14, "middle");
  return c.svg("Spirogram: dihalni volumen pri mirnem dihanju, vitalna kapaciteta med največjim vdihom in izdihom");
};

risbe.omejujoci_dejavnik = () => {
  const c = platno("pr-od", { x0: -1.4, x1: 13.6, y0: -1.6, y1: 6.2, u: 28, osi: false });
  c.crta([0, 0], [12, 0], "s-os"); c.crta([0, 0], [0, 5.8], "s-os");
  const k = (pl) => (x) => [x, pl * Math.tanh(x * 1.1 / pl)];
  c.krivulja(0, 11, k(4.8), "s-k1"); c.krivulja(0, 11, k(2.6), "s-k2");
  c.napis([11, 4.8], "0,1 % CO₂", "s-txt-k1", 0, -8, "end"); c.napis([11, 2.6], "0,04 % CO₂", "s-txt-k2", 0, -8, "end");
  c.crta([2.2, 0], [2.2, 5.2], "s-pom");
  c.napis([1.1, 0], "omejuje", "s-txt-b", 0, 16, "middle"); c.napis([1.1, 0], "svetloba", "s-txt-b", 0, 31, "middle");
  c.napis([8, 1.7], "plato: omejuje CO₂", "s-txt-k2", 0, 0, "middle");
  c.napis([0, 5.8], "hitrost fotosinteze", "s-txt-b", 6, 4, "start"); c.napis([12, 0], "jakost svetlobe", "s-txt-b", 0, 16, "end");
  return c.svg("Omejujoči dejavnik: kjer krivulja narašča, omejuje dejavnik na osi x; na platoju drug dejavnik");
};

risbe.energijska_piramida = () => {
  const c = platno("pr-ep", { x0: -0.4, x1: 17.4, y0: -0.4, y1: 6.4, u: 26, osi: false });
  const st = [["proizvajalci", "10 000 kJ", 12], ["rastlinojedci", "1000 kJ", 8.4], ["plenilci 1. reda", "100 kJ", 5], ["plenilci 2. reda", "10 kJ", 2.2]];
  const bar = ["#DCFCE7", "#FEF9C3", "#FFEDD5", "#FEE2E2"];
  st.forEach(([ime, e, w], i) => { const y = i * 1.5; c.d(`<rect x="${c.X(6.5 - w / 2)}" y="${c.Y(y + 1.3)}" width="${w * 26}" height="${1.3 * 26}" fill="${bar[i]}" stroke="#5B6178" stroke-width="1.2"/>`); c.napis([6.5, y + 0.65], e, "s-txt-b", 0, 5, "middle"); c.napis([13, y + 0.65], ime, "s-txt-b", 0, 5, "start"); });
  for (let i = 1; i < 4; i++) c.napis([6.5 - st[i][2] / 2 - 0.3, i * 1.5 + 0.65], "10 % ↑", "s-txt-k1", 0, 5, "end");
  c.napis([6.5, 6.3], "izgube: dihanje (toplota), iztrebki, odmrlo", "s-txt-k2", 0, 0, "middle");
  return c.svg("Energijska piramida: na višjo stopnjo preide približno 10 % energije");
};

risbe.encim_temperatura = () => {
  const c = platno("pr-et", { x0: -1.6, x1: 14.4, y0: -1.4, y1: 5.8, u: 28, osi: false });
  c.crta([0, 0], [13.6, 0], "s-os"); c.crta([0, 0], [0, 5.4], "s-os");
  const f = (x) => x <= 8 ? 4.4 * Math.pow(x / 8, 1.6) : 4.4 * Math.exp(-Math.pow((x - 8) / 1.6, 2));
  c.krivulja(0.2, 12, (x) => [x, f(x)], "s-k1");
  c.crta([8, 0], [8, 4.4], "s-pom"); c.tocka([8, 4.4]);
  c.napis([8, 4.4], "optimum (~37–40 °C)", "s-txt-k1", 0, -10, "middle");
  c.napis([3.6, 2.6], "več trkov E + S", "s-txt-b", 0, 0, "end");
  c.napis([10, 2.6], "denaturacija", "s-txt-k2", 4, 0, "start"); c.napis([10, 2.6], "(nepovratno)", "s-txt-k2", 4, 16, "start");
  c.napis([0, 5.4], "hitrost", "s-txt-b", 6, 4, "start"); c.napis([13.6, 0], "T", "s-txt-b", 0, -8, "end");
  return c.svg("Vpliv temperature na encim: do optimuma hitrost narašča, nad njim encim denaturira");
};

risbe.tipi_izbora = () => {
  const c = platno("pr-ti", { x0: -0.4, x1: 18.4, y0: -1.6, y1: 5.0, u: 26, osi: false });
  const g = (m, s, a) => (x) => a * Math.exp(-Math.pow((x - m) / s, 2) / 2);
  const panel = (x0, ime, nov) => {
    c.crta([x0, 0], [x0 + 5.4, 0], "s-os");
    c.krivulja(x0 + 0.1, x0 + 5.3, (x) => [x, g(x0 + 2.7, 0.9, 2.6)(x)], "s-pom");
    c.krivulja(x0 + 0.1, x0 + 5.3, (x) => [x, nov(x - x0)], "s-k1");
    c.napis([x0 + 2.7, 0], ime, "s-txt-k2", 0, 18, "middle");
  };
  panel(0, "stabilizacijski", (x) => g(2.7, 0.55, 3.6)(x));
  panel(6.3, "usmerjevalni", (x) => g(3.5, 0.85, 2.6)(x));
  panel(12.6, "razcepni", (x) => g(1.4, 0.55, 2.2)(x) + g(4.0, 0.55, 2.2)(x));
  c.napis([2.7, 4.3], "prednost: povprečni", "s-txt-b", 0, -8, "middle");
  c.napis([9, 4.3], "prednost: ena skrajnost", "s-txt-b", 0, -8, "middle");
  c.napis([15.3, 4.3], "prednost: obe skrajnosti", "s-txt-b", 0, -8, "middle");
  return c.svg("Tipi naravnega izbora: siva krivulja pred izborom, modra po njem");
};

risbe.menstrualni_cikel = () => {
  const c = platno("pr-mc", { x0: -1.2, x1: 30.4, y0: -2.0, y1: 6.4, u: 17, osi: false });
  c.crta([0, 0], [28.6, 0], "s-os");
  const gs = (m, s, a) => (x) => a * Math.exp(-Math.pow((x - m) / s, 2) / 2);
  const lh = (x) => 0.5 + gs(14, 0.8, 4.8)(x);
  const fsh = (x) => 0.9 + gs(3, 2.5, 0.6)(x) + gs(14, 0.9, 1.6)(x);
  const est = (x) => 0.4 + gs(12.5, 2.0, 2.6)(x) + gs(21, 3.0, 1.2)(x);
  const pro = (x) => 0.2 + gs(21, 3.0, 3.2)(x);
  c.krivulja(0, 28, (x) => [x, lh(x)], "s-k2"); c.krivulja(0, 28, (x) => [x, fsh(x)], "s-k3");
  c.krivulja(0, 28, (x) => [x, est(x)], "s-k1"); c.d(`<path d="M${Array.from({ length: 141 }, (_, i) => { const x = i / 5; return c.X(x) + "," + c.Y(pro(x)); }).join("L")}" fill="none" stroke="#7C3AED" stroke-width="2" stroke-dasharray="6 3"/>`);
  c.crta([14, 0], [14, 6], "s-pom");
  c.napis([14, 6], "ovulacija", "s-txt-b", 0, -4, "middle");
  c.napis([15, 5], "LH", "s-txt-k2", 4, 0, "start"); c.napis([9.5, 2.9], "estrogen", "s-txt-k1", 0, 0, "end");
  c.d(`<text x="${c.X(21)}" y="${c.Y(3.4) - 6}" text-anchor="middle" fill="#7C3AED" font-weight="600" font-size="13">progesteron</text>`); c.napis([3, 1.5], "FSH", "s-txt-k3", 0, -6, "middle");
  for (const d of [0, 7, 14, 21, 28]) c.napis([d, 0], String(d), "s-txt-b", 0, 15, "middle");
  c.napis([0, 0], "menstruacija", "s-txt-b", -4, 30, "start"); c.napis([10, 0], "folikel zori", "s-txt-b", 0, 30, "middle"); c.napis([21, 0], "rumeno telesce", "s-txt-b", 0, 30, "middle");
  return c.svg("Hormoni menstruacijskega cikla: vrh LH sproži ovulacijo, progesteron rumenega telesca vzdržuje sluznico");
};

risbe.hemoglobin_krivulja = () => {
  const c = platno("pr-hb", { x0: -2.0, x1: 16.0, y0: -1.6, y1: 6.2, u: 26, osi: false });
  c.crta([0, 0], [15.2, 0], "s-os"); c.crta([0, 0], [0, 5.8], "s-os");
  const S = (p50) => (x) => { const n = 2.7; return 5 * Math.pow(x, n) / (Math.pow(x, n) + Math.pow(p50, n)); };
  c.krivulja(0, 14, (x) => [x, S(3.6)(x)], "s-k1"); c.krivulja(0, 14, (x) => [x, S(5)(x)], "s-k2");
  for (const [x, t] of [[5, "mišica 5 kPa"], [13, "pljuča 13 kPa"]]) { c.crta([x, 0], [x, 5.1], "s-pom"); c.napis([x, 0], t, "s-txt-b", 0, 16, "middle"); }
  c.crta([0, 5], [-0.15, 5], "s-os"); c.napis([0, 5], "100 %", "s-txt-b", -6, 4, "end");
  c.napis([0, 2.5], "50 %", "s-txt-b", -6, 4, "end"); c.crta([0, 2.5], [-0.15, 2.5], "s-os");
  c.napis([3.1, 3.8], "mirovanje", "s-txt-k1", 0, 0, "end");
  c.napis([6.2, 1.6], "napor: več CO₂, nižji pH", "s-txt-k2", 0, 0, "start");
  c.napis([6.2, 1.6], "→ premik desno", "s-txt-k2", 0, 16, "start");
  c.napis([0, 5.8], "nasičenost Hb", "s-txt-b", 6, 4, "start"); c.napis([15.2, 0], "pO₂", "s-txt-b", 0, -8, "end");
  return c.svg("Disociacijska krivulja hemoglobina in Bohrov učinek");
};

risbe.prepis_prevod = () => {
  const c = platno("pr-pp", { x0: -4.6, x1: 15.4, y0: -1.0, y1: 6.6, u: 26, osi: false });
  const vr = (y, ime, baze, cls) => { c.napis([-0.4, y], ime, "s-txt-b", 0, 5, "end"); baze.split("").forEach((b, i) => { c.d(`<rect x="${c.X(i + 0.08)}" y="${c.Y(y + 0.42)}" width="${0.84 * 26}" height="${0.84 * 26}" rx="3" fill="#fff" stroke="#5B6178" stroke-width="1"/>`); c.napis([i + 0.5, y], b, cls, 0, 5, "middle"); }); };
  vr(6, "DNA kodirajoča 5'", "ATGCCTAAGTGA", "s-txt-b");
  vr(4.9, "DNA matrična 3'", "TACGGATTCACT", "s-txt-b");
  vr(3.2, "mRNA 5'", "AUGCCUAAGUGA", "s-txt-k1");
  for (let k = 0; k <= 4; k++) c.crta([3 * k, 2.6], [3 * k, 3.75], "s-k2");
  const ak = ["Met", "Pro", "Lys", "stop"];
  ak.forEach((a, k) => c.napis([3 * k + 1.5, 1.6], a, "s-txt-k2", 0, 5, "middle"));
  c.napis([-0.4, 1.6], "beljakovina", "s-txt-b", 0, 5, "end");
  c.napis([12.3, 4.05], "↓ prepis", "s-txt-k1", 0, 5, "start"); c.napis([12.3, 2.4], "↓ prevod", "s-txt-k2", 0, 5, "start");
  c.napis([6, 0.6], "kodon = 3 baze = 1 aminokislina", "s-txt-b", 0, 5, "middle"); c.napis([6, 0.6], "antikodoni tRNA: UAC, GGA, UUC", "s-txt-b", 0, 22, "middle");
  return c.svg("Prepis in prevod: mRNA je komplementarna matrični verigi, enaka kodirajoči (U namesto T)");
};

risbe.plenilec_plen = () => {
  const c = platno("pr-plp", { x0: -1.4, x1: 21.0, y0: -1.2, y1: 6.4, u: 26, osi: false });
  c.crta([0, 0], [16.2, 0], "s-os"); c.crta([0, 0], [0, 5.6], "s-os");
  c.krivulja(0, 16, (x) => [x, 2.9 + 2.0 * Math.sin(x * 0.85)], "s-k1");
  c.krivulja(0, 16, (x) => [x, 1.6 + 0.9 * Math.sin(x * 0.85 - 1.3)], "s-k2");
  const v1 = Math.PI / 2 / 0.85, v2 = (Math.PI / 2 + 1.3) / 0.85;
  c.crta([v1, 4.9], [v1, 0], "s-pom"); c.crta([v2, 2.5], [v2, 0], "s-pom");
  c.napis([(v1 + v2) / 2, 0], "zamik", "s-txt-b", 0, 16, "middle");
  c.napis([16, 2.9 + 2.0 * Math.sin(16 * 0.85)], "plen (zajci)", "s-txt-k1", 6, 5, "start");
  c.napis([16, 1.6 + 0.9 * Math.sin(16 * 0.85 - 1.3)], "plenilci (risi)", "s-txt-k2", 6, 5, "start");
  c.napis([0, 5.6], "število", "s-txt-b", 6, 4, "start"); c.napis([16.2, 0], "čas", "s-txt-b", 0, 16, "end");
  return c.svg("Plenilec in plen: vrh plenilcev zaostaja za vrhom plena, plena je več");
};

risbe.prerez_lista = () => {
  const c = platno("pr-pl", { x0: -0.4, x1: 19.4, y0: -0.6, y1: 7.6, u: 24, osi: false });
  const U = 24;
  const cel = (x, y, w, h, fill, rx) => c.d(`<rect x="${c.X(x)}" y="${c.Y(y + h)}" width="${w * U}" height="${h * U}" rx="${rx || 3}" fill="${fill}" stroke="#5B6178" stroke-width="1"/>`);
  c.d(`<rect x="${c.X(0)}" y="${c.Y(7.3)}" width="${11 * U}" height="${0.3 * U}" fill="#FDE68A" stroke="none"/>`);
  for (let i = 0; i < 11; i++) cel(i, 6.1, 1, 0.9, "#F8FAFC", 2);
  for (let i = 0; i < 14; i++) { cel(i * 0.78 + 0.05, 3.9, 0.68, 2.1, "#BBF7D0", 6); for (const dy of [0.5, 1.1, 1.7]) c.d(`<circle cx="${c.X(i * 0.78 + 0.39)}" cy="${c.Y(3.9 + dy)}" r="3" fill="#16A34A"/>`); }
  const gob = [[0.6, 2.9], [2.0, 3.2], [3.4, 2.7], [7.6, 2.9], [9.0, 3.2], [10.3, 2.7], [1.2, 1.8], [8.3, 1.8], [9.8, 1.7]];
  gob.forEach(([x, y]) => c.d(`<ellipse cx="${c.X(x)}" cy="${c.Y(y)}" rx="${0.55 * U}" ry="${0.4 * U}" fill="#DCFCE7" stroke="#5B6178" stroke-width="1"/>`));
  c.d(`<circle cx="${c.X(5.5)}" cy="${c.Y(2.5)}" r="${1.1 * U}" fill="#FEF3C7" stroke="#5B6178" stroke-width="1.2"/>`);
  c.d(`<path d="M${c.X(4.4)},${c.Y(2.5)} A${1.1 * U},${1.1 * U} 0 0 1 ${c.X(6.6)},${c.Y(2.5)} Z" fill="#BFDBFE" stroke="none"/>`);
  for (let i = 0; i < 11; i++) if (i < 4 || i > 6) cel(i, 0.4, 1, 0.8, "#F8FAFC", 2);
  cel(4.05, 0.4, 1.3, 0.8, "#BBF7D0", 10); cel(5.65, 0.4, 1.3, 0.8, "#BBF7D0", 10);
  const oz = [[7.15, "kutikula"], [6.55, "zgornja povrhnjica"], [4.95, "stebričasto tkivo"], [2.9, "gobasto tkivo, presledki"], [0.8, "spodnja povrhnjica z režo"]];
  oz.forEach(([y, t]) => { c.crta([11.1, y], [11.8, y], "s-pom"); c.napis([11.9, y], t, "s-txt-b", 0, 5, "start"); });
  c.napis([5.5, 2.95], "ksilem", "s-txt-k1", 0, 4, "middle"); c.napis([5.5, 1.95], "floem", "s-txt-k2", 0, 4, "middle");
  c.napis([5.5, 0.4], "reža ↑", "s-txt-k2", 0, 18, "middle");
  return c.svg("Prerez lista: kloroplasti največ v stebričastem tkivu, reže spodaj");
};

risbe.kromatogram = () => {
  const c = platno("pr-kr", { x0: -6.4, x1: 15.4, y0: -0.8, y1: 12.2, u: 20, osi: false });
  c.d(`<rect x="${c.X(1)}" y="${c.Y(11.5)}" width="${4 * 20}" height="${11 * 20}" fill="#FFFDF5" stroke="#5B6178" stroke-width="1.3"/>`);
  c.d(`<rect x="${c.X(1)}" y="${c.Y(1)}" width="${4 * 20}" height="${0.5 * 20}" fill="#BFDBFE" opacity="0.6"/>`);
  c.crta([1, 1.5], [5, 1.5], "s-pom"); c.crta([1, 11.5 - 0.5], [5, 11.5 - 0.5], "s-k1");
  const lise = [[0.95, "#EAB308", "karoteni 0,95"], [0.7, "#CA8A04", "ksantofili 0,7"], [0.45, "#15803D", "klorofil a 0,45"], [0.35, "#65A30D", "klorofil b 0,35"]];
  lise.forEach(([y, b, t]) => { const yy = 1.5 + y * 9.5; c.d(`<ellipse cx="${c.X(3)}" cy="${c.Y(yy)}" rx="14" ry="6" fill="${b}"/>`); c.crta([5.2, yy], [6, yy], "s-pom"); c.napis([6.1, yy], t, "s-txt-b", 0, 5, "start"); });
  c.napis([1, 1.5], "start (svinčnik)", "s-txt-b", -4, 5, "end");
  c.napis([1, 11], "fronta topila", "s-txt-k1", -4, 5, "end");
  c.napis([3, 1], "topilo", "s-txt-b", 0, 16, "middle");
  c.napis([11, 3.0], "Rf = razdalja lise", "s-txt-k2", 0, 0, "middle"); c.napis([11, 3.0], "/ razdalja topila", "s-txt-k2", 0, 17, "middle");
  return c.svg("Kromatogram barvil lista: Rf je vedno med 0 in 1");
};

risbe.akcijski_potencial = () => {
  const c = platno("pr-ap", { x0: -3.4, x1: 16.4, y0: -9.6, y1: 4.8, u: 22, osi: false });
  const Y = (mv) => mv / 10;
  c.crta([0, Y(-90)], [0, Y(45)], "s-os"); c.crta([0, Y(0)], [15.2, Y(0)], "s-pom");
  for (const mv of [40, 0, -55, -70]) { c.crta([-0.15, Y(mv)], [0.15, Y(mv)], "s-os"); c.napis([0, Y(mv)], mv + " mV", "s-txt-b", -6, 4, "end"); }
  c.crta([0, Y(-55)], [15.2, Y(-55)], "s-pom");
  const f = (t) => t < 3 ? -70 : t < 4 ? -70 + 15 * (t - 3) : t < 5 ? -55 + 95 * Math.sin((t - 4) * Math.PI / 2) : t < 7 ? 40 - 120 * (t - 5) / 2 : t < 9 ? -80 + 10 * (t - 7) / 2 : -70;
  c.krivulja(0.1, 15.0, (t) => [t, Y(f(t - 1.6))], "s-k1");
  c.napis([5.9, Y(10)], "Na⁺ noter", "s-txt-k2", -6, 0, "end"); c.napis([5.9, Y(-5)], "depolarizacija", "s-txt-b", -6, 16, "end");
  c.napis([7.8, Y(10)], "K⁺ ven", "s-txt-k2", 6, 0, "start"); c.napis([7.8, Y(-5)], "repolarizacija", "s-txt-b", 6, 16, "start");
  c.napis([10.2, Y(-80)], "hiperpolarizacija", "s-txt-b", 0, 18, "middle");
  c.napis([15.2, Y(-55)], "prag", "s-txt-k1", 0, -6, "end");
  c.napis([2.2, Y(-70)], "mirovni", "s-txt-b", 0, -8, "middle");
  return c.svg("Akcijski potencial: vse ali nič; jakost dražljaja = frekvenca impulzov");
};

risbe.kladogram = () => {
  const c = platno("pr-kl", { x0: -0.6, x1: 17.0, y0: -0.8, y1: 8.2, u: 26, osi: false });
  const T = (f) => [0.5 + 13 * f, 0.5 + 7 * f];
  c.crta(T(0), T(1), "s-k1");
  const ime = ["minoga", "ostriž", "žaba", "kuščar"], tip = [2, 4.8, 7.6, 10.4];
  const vozl = [0.16, 0.36, 0.56, 0.76];
  ime.forEach((n, i) => { c.crta(T(vozl[i]), [tip[i], 7.5], "s-k1"); c.napis([tip[i], 7.5], n, "s-txt-b", 0, -8, "middle"); });
  c.napis(T(1), "mačka", "s-txt-b", 0, -8, "middle");
  const zn = ["čeljusti", "štiri okončine", "amnijsko jajce", "dlaka"];
  zn.forEach((z, i) => { const f = (vozl[i] + (i < 3 ? vozl[i + 1] : 1)) / 2; const p = T(f); c.crta([p[0] - 0.25, p[1] + 0.3], [p[0] + 0.25, p[1] - 0.3], "s-k2"); c.napis(p, z, "s-txt-k2", 10, 12, "start"); });
  c.napis(T(0), "skupni prednik", "s-txt-b", 0, 18, "start");
  return c.svg("Kladogram vretenčarjev: lastnost imajo vse veje nad oznako; mlajše vozlišče pomeni večjo sorodnost");
};


risbe.povrsina_prostornina = () => {
  const c = platno("pr-pv", { x0: -0.4, x1: 17.6, y0: -2.2, y1: 4.6, u: 26, osi: false });
  const kocka = (x, a, pv) => {
    const d = a * 0.35;
    c.d(`<path d="M${c.X(x)},${c.Y(a)} L${c.X(x + d)},${c.Y(a + d)} L${c.X(x + a + d)},${c.Y(a + d)} L${c.X(x + a)},${c.Y(a)} Z" fill="#E0E7FF" stroke="#5B6178" stroke-width="1.2"/>`);
    c.d(`<path d="M${c.X(x + a)},${c.Y(0)} L${c.X(x + a + d)},${c.Y(d)} L${c.X(x + a + d)},${c.Y(a + d)} L${c.X(x + a)},${c.Y(a)} Z" fill="#C7D2FE" stroke="#5B6178" stroke-width="1.2"/>`);
    c.d(`<rect x="${c.X(x)}" y="${c.Y(a)}" width="${a * 26}" height="${a * 26}" fill="#EEF2FF" stroke="#5B6178" stroke-width="1.2"/>`);
    c.napis([x + a / 2, 0], `a = ${a} cm`, "s-txt-b", 0, 16, "middle");
    c.napis([x + a / 2, 0], `P/V = ${pv} cm⁻¹`, "s-txt-k2", 0, 34, "middle");
  };
  kocka(1.2, 1, 6); kocka(5.2, 2, 3); kocka(10, 3, 2);
  c.napis([15.4, 2.4], "P = 6a²", "s-txt-k1", 0, 0, "start"); c.napis([15.4, 2.4], "V = a³", "s-txt-k1", 0, 18, "start");
  return c.svg("Večji organizem ali celica ima manjše razmerje površina : prostornina");
};

risbe.diagram_poteka_simboli = () => {
  const c = platno("pr-dps", { x0: 0, x1: 20, y0: -0.6, y1: 3.2, u: 24, osi: false });
  const U = 24;
  c.d(`<rect x="${c.X(0.3)}" y="${c.Y(2.6)}" width="${3.4 * U}" height="${1.2 * U}" rx="${0.6 * U}" fill="#fff" stroke="#5B6178" stroke-width="1.3"/>`);
  c.napis([2, 2], "začetek", "s-txt-b", 0, 5, "middle"); c.napis([2, 0.6], "začetek, konec", "s-txt-k1", 0, 5, "middle");
  c.d(`<polygon points="${c.X(4.9)},${c.Y(2.6)} ${c.X(8.3)},${c.Y(2.6)} ${c.X(7.9)},${c.Y(1.4)} ${c.X(4.5)},${c.Y(1.4)}" fill="#fff" stroke="#5B6178" stroke-width="1.3"/>`);
  c.napis([6.4, 2], "vnesi x", "s-txt-b", 0, 5, "middle"); c.napis([6.4, 0.6], "vhod, izhod", "s-txt-k1", 0, 5, "middle");
  c.d(`<rect x="${c.X(9.2)}" y="${c.Y(2.6)}" width="${3.4 * U}" height="${1.2 * U}" rx="3" fill="#fff" stroke="#5B6178" stroke-width="1.3"/>`);
  c.napis([10.9, 2], "s = s + x", "s-txt-b", 0, 5, "middle"); c.napis([10.9, 0.6], "obdelava", "s-txt-k1", 0, 5, "middle");
  c.d(`<polygon points="${c.X(15.4)},${c.Y(2.9)} ${c.X(17.4)},${c.Y(2)} ${c.X(15.4)},${c.Y(1.1)} ${c.X(13.4)},${c.Y(2)}" fill="#FEF3C7" stroke="#5B6178" stroke-width="1.3"/>`);
  c.napis([15.4, 2], "x > 0 ?", "s-txt-b", 0, 5, "middle"); c.napis([15.4, 0.6], "odločitev", "s-txt-k1", 0, 5, "middle");
  c.crta([17.6, 2], [19.6, 2], "s-k2"); c.napis([18.6, 2], "tok", "s-txt-k1", 0, -8, "middle"); c.napis([18.6, 0.6], "puščica", "s-txt-k1", 0, 5, "middle");
  return c.svg("Simboli diagrama poteka");
};

risbe.er_mn = () => {
  const c = platno("pr-ermn", { x0: 0, x1: 20, y0: -0.4, y1: 3.0, u: 24, osi: false });
  const U = 24;
  const ent = (x, t, k) => { c.d(`<rect x="${c.X(x)}" y="${c.Y(2.4)}" width="${4.4 * U}" height="${1.4 * U}" rx="3" fill="#fff" stroke="#5B6178" stroke-width="1.3"/>`); c.napis([x + 2.2, 1.7], t, "s-txt-b", 0, 5, "middle"); c.napis([x + 2.2, 0.6], k, "s-txt-k1", 0, 5, "middle"); };
  ent(0.2, "Dijak", "PK IdDijaka"); ent(7.8, "Vpis", "FK IdDijaka, FK IdKrožka"); ent(15.4, "Krožek", "PK IdKrožka");
  c.crta([4.6, 1.7], [7.8, 1.7], "s-k2"); c.crta([12.2, 1.7], [15.4, 1.7], "s-k2");
  c.napis([4.6, 1.7], "1", "s-txt-k2", 6, -6, "start"); c.napis([7.8, 1.7], "N", "s-txt-k2", -6, -6, "end");
  c.napis([12.2, 1.7], "N", "s-txt-k2", 6, -6, "start"); c.napis([15.4, 1.7], "1", "s-txt-k2", -6, -6, "end");
  return c.svg("Razmerje M : N razrešimo z vmesno entiteto: tuja ključa sta na strani N");
};

risbe.von_neumann = () => {
  const c = platno("pr-vn", { x0: 0, x1: 20, y0: -0.4, y1: 6.2, u: 24, osi: false });
  const U = 24;
  const sk = (x, y, w, h, t, f, cls) => { c.d(`<rect x="${c.X(x)}" y="${c.Y(y + h)}" width="${w * U}" height="${h * U}" rx="4" fill="${f}" stroke="#5B6178" stroke-width="1.3"/>`); c.napis([x + w / 2, y + h / 2], t, cls || "s-txt-b", 0, 5, "middle"); };
  c.d(`<rect x="${c.X(4.4)}" y="${c.Y(5.9)}" width="${11.2 * U}" height="${2.9 * U}" rx="6" fill="#EEF2FF" stroke="#4F46E5" stroke-width="1.5"/>`);
  c.napis([10, 5.9], "CPE", "s-txt-k1", 0, -6, "middle");
  sk(4.8, 3.4, 5.0, 1.6, "krmilna enota", "#fff"); sk(10.2, 3.4, 5.0, 1.6, "ALE + registri", "#fff");
  sk(0.0, 3.4, 3.8, 1.6, "vhod", "#F0FDF4"); sk(16.2, 3.4, 3.8, 1.6, "izhod", "#FEF2F2");
  sk(4.4, 0.2, 11.2, 1.6, "pomnilnik: program + podatki", "#FFFBEB");
  c.crta([3.8, 4.2], [4.4, 4.2], "s-k2"); c.crta([15.6, 4.2], [16.2, 4.2], "s-k2");
  c.crta([7.3, 3.0], [7.3, 1.8], "s-k2"); c.crta([12.7, 3.0], [12.7, 1.8], "s-k2");
  c.napis([10, 2.4], "vodila", "s-txt-k2", 0, 5, "middle");
  return c.svg("Von Neumannov model: program in podatki sta v istem pomnilniku");
};

risbe.topologije = () => {
  const c = platno("pr-top", { x0: 0, x1: 20, y0: -0.8, y1: 4.6, u: 24, osi: false });
  const r = (p, cls) => c.d(`<rect x="${c.X(p[0] - 0.35)}" y="${c.Y(p[1] + 0.3)}" width="${0.7 * 24}" height="${0.6 * 24}" rx="2" fill="#fff" stroke="#5B6178" stroke-width="1.2"/>`);
  const sred = [3, 2.2];
  const okoli = [[1, 3.8], [5, 3.8], [1, 0.6], [5, 0.6], [3, 4.1]];
  okoli.forEach((p) => { c.crta(sred, p, "s-k1"); r(p); });
  c.d(`<rect x="${c.X(2.4)}" y="${c.Y(2.6)}" width="${1.2 * 24}" height="${0.8 * 24}" rx="3" fill="#FEF3C7" stroke="#5B6178" stroke-width="1.2"/>`);
  c.napis(sred, "stikalo", "s-txt-b", 0, 4, "middle"); c.napis([3, 0], "zvezda", "s-txt-k2", 0, 18, "middle");
  c.crta([7.6, 2.2], [12.4, 2.2], "s-k1");
  for (const x of [8.2, 9.4, 10.6, 11.8]) { c.crta([x, 2.2], [x, 3.2], "s-k1"); r([x, 3.5]); }
  c.napis([10, 0], "vodilo", "s-txt-k2", 0, 18, "middle");
  const ob = [[17, 3.8], [18.8, 2.2], [17, 0.6], [15.2, 2.2]];
  for (let i = 0; i < 4; i++) c.crta(ob[i], ob[(i + 1) % 4], "s-k1");
  ob.forEach((p) => r(p));
  c.napis([17, 0], "obroč", "s-txt-k2", 0, 18, "middle");
  return c.svg("Topologije: zvezda (okvara stikala ustavi vse), vodilo (malo kabla), obroč");
};

risbe.model_komuniciranja = () => {
  const c = platno("pr-mk", { x0: 0, x1: 20, y0: -0.8, y1: 3.8, u: 24, osi: false });
  const U = 24;
  const sk = (x, t, f) => { c.d(`<rect x="${c.X(x)}" y="${c.Y(2.4)}" width="${4.2 * U}" height="${1.4 * U}" rx="4" fill="${f}" stroke="#5B6178" stroke-width="1.3"/>`); c.napis([x + 2.1, 1.7], t, "s-txt-b", 0, 5, "middle"); };
  sk(0.2, "pošiljatelj", "#EEF2FF"); sk(7.9, "kanal", "#FFFBEB"); sk(15.6, "prejemnik", "#F0FDF4");
  c.crta([4.4, 1.7], [7.9, 1.7], "s-k1"); c.crta([12.1, 1.7], [15.6, 1.7], "s-k1");
  c.napis([6.15, 1.7], "sporočilo", "s-txt-k1", 0, -8, "middle");
  c.napis([10, 3.2], "šum ↓", "s-txt-k2", 0, 0, "middle");
  c.d(`<path d="M${c.X(17.7)},${c.Y(1.0)} L${c.X(17.7)},${c.Y(0)} L${c.X(2.3)},${c.Y(0)} L${c.X(2.3)},${c.Y(1.0)}" fill="none" stroke="#16A34A" stroke-width="1.6" stroke-dasharray="5 3"/>`);
  c.napis([10, 0], "povratna zveza (dvosmerno)", "s-txt-b", 0, 16, "middle");
  return c.svg("Model komuniciranja: šum moti prenos, povratna zveza pove, ali je sporočilo prišlo");
};

risbe.drevo_kode = () => {
  const c = platno("pr-dk", { x0: 0, x1: 20, y0: -0.4, y1: 5.4, u: 24, osi: false });
  const voz = (p) => c.tocka(p);
  const list = (p, t) => { c.tocka(p, "s-tocka-2"); c.napis(p, t, "s-txt-k2", 0, 18, "middle"); };
  const R = [3, 5], n1 = [6, 3.8], n2 = [9, 2.6], n3 = [12, 1.4];
  c.crta(R, [1.5, 3.8], "s-k1"); c.crta(R, n1, "s-k1"); c.crta(n1, [4.5, 2.6], "s-k1"); c.crta(n1, n2, "s-k1");
  c.crta(n2, [7.5, 1.4], "s-k1"); c.crta(n2, n3, "s-k1"); c.crta(n3, [10.5, 0.2], "s-k1"); c.crta(n3, [13.5, 0.2], "s-k1");
  [R, n1, n2, n3].forEach(voz);
  list([1.5, 3.8], "A = 0"); list([4.5, 2.6], "B = 10"); list([7.5, 1.4], "C = 110"); list([10.5, 0.2], "D = 1110"); list([13.5, 0.2], "E = 1111");
  c.napis([2.2, 4.4], "0", "s-txt-b", -6, 0, "end"); c.napis([4.5, 4.4], "1", "s-txt-b", 6, 0, "start");
  c.napis([14.5, 4.2], "znaki so le v listih", "s-txt-k1", 0, 0, "start"); c.napis([14.5, 4.2], "→ nobena koda ni", "s-txt-k1", 0, 18, "start"); c.napis([14.5, 4.2], "predpona druge", "s-txt-k1", 0, 36, "start");
  return c.svg("Koda s predpono kot drevo: levo 0, desno 1; najpogostejši znak ima najkrajšo kodo");
};

risbe.raster_vektor = () => {
  const c = platno("pr-rv", { x0: 0, x1: 20, y0: -1.0, y1: 6.0, u: 24, osi: false });
  const U = 24, n = 10, a = 0.5, x0 = 1, y0 = 0.4, cx = 2.5, cy = 2.5, R = 2.1;
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) {
    const px = (i + 0.5) * a, py = (j + 0.5) * a, in_ = Math.hypot(px - cx, py - cy) <= R;
    c.d(`<rect x="${c.X(x0 + i * a)}" y="${c.Y(y0 + (j + 1) * a)}" width="${a * U}" height="${a * U}" fill="${in_ ? "#4F46E5" : "#fff"}" stroke="#CBD5E1" stroke-width="0.6"/>`);
  }
  c.napis([x0 + 2.5, 0.4], "rastrska: mreža točk", "s-txt-b", 0, 16, "middle");
  c.napis([x0 + 2.5, 0.4], "povečava → nazobčano", "s-txt-k2", 0, 32, "middle");
  c.d(`<circle cx="${c.X(10.5)}" cy="${c.Y(2.9)}" r="${2.1 * U}" fill="#4F46E5"/>`);
  c.napis([10.5, 0.4], "vektorska: krog (x, y, r)", "s-txt-b", 0, 16, "middle");
  c.napis([10.5, 0.4], "povečava → ostro", "s-txt-k1", 0, 32, "middle");
  c.napis([14.4, 4.4], "V = š · v · b", "s-txt-k2", 0, 0, "start");
  c.napis([14.4, 4.4], "(bitov)", "s-txt-b", 0, 18, "start");
  c.napis([14.4, 2.4], "raster: JPG, PNG", "s-txt-b", 0, 0, "start"); c.napis([14.4, 2.4], "vektor: SVG, PDF", "s-txt-b", 0, 18, "start");
  return c.svg("Rastrska in vektorska slika");
};

risbe.klimogram = () => {
  const c = platno("pr-klim", { x0: -2.2, x1: 14.6, y0: -2.0, y1: 8.6, u: 28, osi: false });
  const T = [-0.3, 1.4, 5.8, 10.6, 15.3, 19.1, 21.1, 20.6, 15.6, 11.0, 5.6, 0.9];
  const P = [70, 70, 80, 100, 110, 140, 115, 130, 145, 140, 135, 105];
  const M = ["J", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"];
  const ty = (t) => t / 4, py = (p) => p / 20;
  c.crta([0, 0], [12, 0], "s-os"); c.crta([0, ty(-4)], [0, 8], "s-os"); c.crta([12, ty(-4)], [12, 8], "s-os");
  for (const t of [0, 10, 20, 30]) { c.crta([-0.15, ty(t)], [0, ty(t)], "s-os"); c.napis([0, ty(t)], `${t}`, "s-txt-k2", -5, 4, "end"); }
  for (const p of [0, 50, 100, 150]) { c.crta([12, py(p)], [12.15, py(p)], "s-os"); c.napis([12, py(p)], `${p}`, "s-txt-k1", 5, 4, "start"); }
  c.napis([0, 8], "°C", "s-txt-k2", -5, 4, "end"); c.napis([12, 8], "mm", "s-txt-k1", 5, 4, "start");
  P.forEach((p, i) => c.d(`<rect x="${c.X(i + 0.15)}" y="${c.Y(py(p))}" width="${0.7 * 28}" height="${py(p) * 28}" fill="#C7D2FE" stroke="#4F46E5" stroke-width="0.8"/>`));
  M.forEach((m, i) => c.napis([i + 0.5, ty(-4)], m, "s-txt-b", 0, 14, "middle"));
  for (let i = 0; i < 11; i++) c.crta([i + 0.5, ty(T[i])], [i + 1.5, ty(T[i + 1])], "s-k2");
  T.forEach((t, i) => c.tocka([i + 0.5, ty(t)], "s-tocka-2"));
  c.napis([6.5, ty(21.1)], "jul 21 °C", "s-txt-k2", 0, -10, "middle");
  c.napis([0.5, ty(-0.3)], "jan ≈ 0 °C", "s-txt-k2", 4, 16, "start");
  return c.svg("Klimogram (Ljubljana, okvirno): stolpci padavine, črta temperatura; zmernocelinsko podnebje");
};

risbe.starostne_piramide = () => {
  const c = platno("pr-pir", { x0: 0, x1: 20, y0: -1.6, y1: 6.2, u: 24, osi: false });
  const U = 24;
  const pir = (cx, sirine, ime, opis) => {
    const h = 5.4 / sirine.length;
    sirine.forEach((w, i) => {
      const y = i * h;
      c.d(`<rect x="${c.X(cx - w)}" y="${c.Y(y + h)}" width="${w * U}" height="${h * U - 1}" fill="#C7D2FE" stroke="#4F46E5" stroke-width="0.6"/>`);
      c.d(`<rect x="${c.X(cx)}" y="${c.Y(y + h)}" width="${w * U}" height="${h * U - 1}" fill="#FECACA" stroke="#DC2626" stroke-width="0.6"/>`);
    });
    c.crta([cx, 0], [cx, 5.5], "s-os");
    c.napis([cx, 0], ime, "s-txt-b", 0, 16, "middle");
    c.napis([cx, 0], opis, "s-txt-k1", 0, 32, "middle");
  };
  pir(3.2, [2.9, 2.5, 2.1, 1.7, 1.35, 1.0, 0.7, 0.45, 0.25], "piramida", "mlado, rast");
  pir(10, [2.0, 2.0, 1.95, 1.9, 1.85, 1.75, 1.5, 1.1, 0.6], "zvon", "ustaljeno");
  pir(16.8, [1.3, 1.45, 1.6, 1.8, 2.0, 2.1, 1.9, 1.5, 0.9], "žara", "staro, upad");
  c.napis([0.2, 5.5], "starost", "s-txt-k2", 0, -4, "start");
  c.napis([18.8, 5.5], "M | Ž", "s-txt-k2", 0, -4, "end");
  return c.svg("Starostne piramide: osnova = rodnost, vrh = življenjska doba");
};

risbe.temperaturni_obrat = () => {
  const c = platno("pr-to", { x0: 0, x1: 20, y0: -0.2, y1: 6.4, u: 24, osi: false });
  const rel = (x) => 0.4 + 5.2 * Math.pow(Math.abs(x - 10) / 10, 1.6);
  const pas = (y0, y1, barva) => {
    const pts = [];
    for (let x = 0; x <= 20.001; x += 0.1) { const g = rel(x); if (g < y1) pts.push([x, Math.max(g, y0)]); }
    const sp = pts.map((p) => `${c.X(p[0])},${c.Y(p[1])}`).join(" ");
    const xa = pts[0][0], xb = pts[pts.length - 1][0];
    c.d(`<polygon points="${sp} ${c.X(xb)},${c.Y(y1)} ${c.X(xa)},${c.Y(y1)}" fill="${barva}"/>`);
  };
  pas(0, 1.5, "#E5E7EB"); pas(1.5, 3.0, "#FEF3C7");
  const tla = []; for (let x = 0; x <= 20.001; x += 0.1) tla.push(`${c.X(x)},${c.Y(rel(x))}`);
  c.d(`<polygon points="${tla.join(" ")} ${c.X(20)},${c.Y(-0.2)} ${c.X(0)},${c.Y(-0.2)}" fill="#D9F99D" opacity="0.5"/>`);
  c.krivulja(0, 20, (x) => [x, rel(x)], "s-k3");
  c.napis([10, 1.0], "megla, mraz: −5 °C", "s-txt-b", 0, 5, "middle");
  c.napis([10, 2.25], "termalni pas: +3 °C", "s-txt-k2", 0, 5, "middle");
  c.napis([10, 4.4], "nad pasom hladneje: 0 °C", "s-txt-k1", 0, 5, "middle");
  c.napis([13.6, 2.25], "sadovnjaki", "s-txt-k2", 0, 5, "start");
  return c.svg("Temperaturni obrat v kotlini: hladen zrak na dnu, topleje na pobočjih");
};

risbe.oceansko_celinsko = () => {
  const c = platno("pr-oc", { x0: -2.2, x1: 15.4, y0: -2.2, y1: 6.2, u: 27, osi: false });
  const L = [5.5, 5.8, 7.6, 9.9, 13.1, 16.2, 18.5, 18.2, 15.6, 12.1, 8.3, 5.9];
  const V = [-2, -1, 3, 9, 14.5, 17.5, 19.5, 18.7, 14, 8.5, 3.3, -0.8];
  const M = ["J", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"];
  const ty = (t) => t / 4;
  c.crta([0, ty(-4)], [0, ty(24)], "s-os"); c.crta([0, 0], [12, 0], "s-pom");
  for (const t of [0, 10, 20]) c.napis([0, ty(t)], `${t}`, "s-txt-b", -5, 4, "end");
  c.napis([0, ty(24)], "°C", "s-txt-b", -5, 4, "end");
  M.forEach((m, i) => c.napis([i + 0.5, ty(-4)], m, "s-txt-b", 0, 14, "middle"));
  for (let i = 0; i < 11; i++) { c.crta([i + 0.5, ty(L[i])], [i + 1.5, ty(L[i + 1])], "s-k1"); c.crta([i + 0.5, ty(V[i])], [i + 1.5, ty(V[i + 1])], "s-k2"); }
  c.napis([12, ty(5.9)], "London: 13 °C", "s-txt-k1", 4, 4, "start");
  c.napis([12, ty(-0.8)], "Varšava: 21,5 °C", "s-txt-k2", 4, 8, "start");
  c.crta([6.5, ty(L[0])], [6.5, ty(L[6])], "s-k1"); c.napis([6.5, ty(11)], "amplituda", "s-txt-k1", 6, 4, "start");
  return c.svg("Proti vzhodu se amplituda veča: oceansko → celinsko podnebje");
};

risbe.monsun = () => {
  const c = platno("pr-mon", { x0: 0, x1: 20, y0: -0.8, y1: 4.6, u: 24, osi: false });
  const U = 24;
  const panel = (x, naslov, kopno, morje, levo) => {
    c.d(`<rect x="${c.X(x)}" y="${c.Y(1.2)}" width="${4.6 * U}" height="${1.2 * U}" fill="#D9F99D" stroke="#65A30D" stroke-width="1"/>`);
    c.d(`<rect x="${c.X(x + 4.6)}" y="${c.Y(1.2)}" width="${4.6 * U}" height="${1.2 * U}" fill="#BFDBFE" stroke="#2563EB" stroke-width="1"/>`);
    c.napis([x + 2.3, 0.6], "kopno", "s-txt-b", 0, 5, "middle"); c.napis([x + 6.9, 0.6], "morje", "s-txt-b", 0, 5, "middle");
    c.napis([x + 2.3, 1.9], kopno, "s-txt-k2", 0, 5, "middle"); c.napis([x + 6.9, 1.9], morje, "s-txt-k1", 0, 5, "middle");
    const y = 3.0;
    if (levo) { c.crta([x + 7.6, y], [x + 1.6, y], "s-k2"); c.d(`<path d="M${c.X(x + 1.6)},${c.Y(y)} l9,-5 l0,10 Z" fill="#DC2626"/>`); }
    else { c.crta([x + 1.6, y], [x + 7.6, y], "s-k1"); c.d(`<path d="M${c.X(x + 7.6)},${c.Y(y)} l-9,-5 l0,10 Z" fill="#2563EB"/>`); }
    c.napis([x + 4.6, 3.9], naslov, "s-txt-b", 0, 5, "middle");
  };
  panel(0.4, "poletje: vlažen veter, dež", "N (toplo)", "V", true);
  panel(10.4, "zima: suh veter, suša", "V (mrzlo)", "N", false);
  return c.svg("Monsun: veter piha od visokega (V) k nizkemu (N) tlaku");
};

risbe.yerkes_dodson = () => {
  const c = platno("pr-yd", { x0: -1.4, x1: 18.6, y0: -1.6, y1: 5.4, u: 24, osi: false });
  c.crta([0, 0], [17, 0], "s-os"); c.crta([0, 0], [0, 5], "s-os");
  c.napis([17, 0], "vzburjenje", "s-txt-b", 0, 18, "end"); c.napis([0, 5], "uspešnost", "s-txt-b", 6, 4, "start");
  c.krivulja(0.5, 16.5, (x) => [x, 0.4 + 4.1 * Math.exp(-Math.pow((x - 8.5) / 4.2, 2))], "s-k1");
  c.tocka([8.5, 4.5], "s-tocka");
  c.napis([8.5, 4.5], "srednje: najbolje", "s-txt-k1", 0, -10, "middle");
  c.napis([2.2, 2.0], "dolgčas", "s-txt-k2", 0, -6, "middle");
  c.napis([15.0, 2.0], "panika, blokada", "s-txt-k2", 0, -6, "middle");
  return c.svg("Yerkes–Dodson: pri težki nalogi je optimum nižji");
};

risbe.porazdelitev_iq = () => {
  const c = platno("pr-iq", { x0: 47, x1: 153, y0: -7, y1: 30, u: 4.6, osi: false });
  const f = (x) => 26 * Math.exp(-Math.pow((x - 100) / 15, 2) / 2);
  const sl = (a, b, barva) => { const p = []; for (let x = a; x <= b + 0.01; x += 1) p.push(`${c.X(x)},${c.Y(f(x))}`); c.d(`<polygon points="${c.X(a)},${c.Y(0)} ${p.join(" ")} ${c.X(b)},${c.Y(0)}" fill="${barva}"/>`); };
  sl(70, 130, "#E0E7FF"); sl(85, 115, "#C7D2FE");
  c.krivulja(52, 148, (x) => [x, f(x)], "s-k1");
  c.crta([50, 0], [150, 0], "s-os");
  for (const x of [55, 70, 85, 100, 115, 130, 145]) { c.crta([x, 0], [x, -0.8], "s-os"); c.napis([x, 0], `${x}`, "s-txt-b", 0, 16, "middle"); }
  c.napis([100, 9], "68 %", "s-txt-k1", 0, 5, "middle");
  c.napis([77.5, 3], "95 %", "s-txt-k1", 0, 5, "middle");
  c.napis([142, 10], "nadarjeni", "s-txt-k2", 0, -4, "middle");
  return c.svg("IQ: M = 100, SD = 15; 68 % med 85 in 115, 95 % med 70 in 130");
};

risbe.asertivnost = () => {
  const c = platno("pr-as", { x0: 0, x1: 20, y0: -1.2, y1: 3.8, u: 24, osi: false });
  const U = 24;
  const sk = (x, t, pr, f, cls) => {
    c.d(`<rect x="${c.X(x)}" y="${c.Y(3.2)}" width="${6 * U}" height="${1.3 * U}" rx="5" fill="${f}" stroke="#5B6178" stroke-width="1.2"/>`);
    c.napis([x + 3, 2.55], t, "s-txt-b", 0, 5, "middle");
    c.napis([x + 3, 1.3], pr, cls, 0, 5, "middle");
  };
  sk(0.2, "pasivno", "jaz izgubim", "#F3F4F6", "s-txt-b");
  sk(7, "asertivno", "oba dobiva", "#DCFCE7", "s-txt-k1");
  sk(13.8, "agresivno", "ti izgubiš", "#FEE2E2", "s-txt-k2");
  c.crta([0.2, 0.4], [19.8, 0.4], "s-pom");
  c.napis([10, 0.4], "»Jezi me, ko … Prosim, …« (jaz-sporočilo)", "s-txt-b", 0, 20, "middle");
  return c.svg("Asertivnost: jasno in spoštljivo zagovarjam sebe, ne napadam drugega");
};

risbe.eksperiment = () => {
  const c = platno("pr-eks", { x0: 0, x1: 20, y0: -0.6, y1: 5.0, u: 24, osi: false });
  const U = 24;
  const sk = (x, y, w, t, f, cls) => { c.d(`<rect x="${c.X(x)}" y="${c.Y(y + 1.2)}" width="${w * U}" height="${1.2 * U}" rx="4" fill="${f}" stroke="#5B6178" stroke-width="1.2"/>`); c.napis([x + w / 2, y + 0.6], t, cls || "s-txt-b", 0, 5, "middle"); };
  sk(0.2, 1.8, 4.2, "udeleženci", "#F3F4F6");
  sk(5.8, 3.4, 7.0, "eksperimentalna: NS", "#E0E7FF"); sk(5.8, 0.2, 7.0, "kontrolna: brez", "#F3F4F6");
  sk(14.6, 3.4, 5.2, "merimo OS", "#FEF3C7"); sk(14.6, 0.2, 5.2, "merimo OS", "#FEF3C7");
  c.crta([4.4, 2.4], [5.8, 4.0], "s-k1"); c.crta([4.4, 2.4], [5.8, 0.8], "s-k1");
  c.napis([2.3, 1.8], "naključno", "s-txt-k1", 0, 16, "middle");
  c.crta([12.8, 4.0], [14.6, 4.0], "s-k1"); c.crta([12.8, 0.8], [14.6, 0.8], "s-k1");
  c.napis([17.2, 2.4], "primerjava", "s-txt-k2", 0, 5, "middle");
  return c.svg("Eksperiment: skupini se razlikujeta le v NS, zato razlika v OS kaže vzrok");
};

risbe.ohranitev_tekocine = () => {
  const c = platno("pr-oht", { x0: 0, x1: 20, y0: -1.4, y1: 4.6, u: 24, osi: false });
  const U = 24;
  const kozarec = (x, w, h, voda) => {
    c.d(`<rect x="${c.X(x)}" y="${c.Y(voda)}" width="${w * U}" height="${voda * U}" fill="#BFDBFE"/>`);
    c.d(`<path d="M${c.X(x)},${c.Y(h)} L${c.X(x)},${c.Y(0)} L${c.X(x + w)},${c.Y(0)} L${c.X(x + w)},${c.Y(h)}" fill="none" stroke="#5B6178" stroke-width="1.6"/>`);
  };
  kozarec(1.0, 2.4, 2.6, 1.6); kozarec(4.4, 2.4, 2.6, 1.6);
  c.napis([3.9, 0], "A = B", "s-txt-b", 0, 18, "middle");
  c.crta([8, 1.4], [10.6, 1.4], "s-k1"); c.d(`<path d="M${c.X(10.6)},${c.Y(1.4)} l-9,-5 l0,10 Z" fill="#2563EB"/>`);
  c.napis([9.3, 1.4], "prelijemo B", "s-txt-k1", 0, -10, "middle");
  kozarec(11.6, 2.4, 2.6, 1.6); kozarec(15.4, 1.2, 4.2, 3.2);
  c.napis([12.8, 0], "A", "s-txt-b", 0, 18, "middle"); c.napis([16.0, 0], "B", "s-txt-b", 0, 18, "middle");
  c.napis([15.0, 3.6], "pod 7 let: »tu je več« →", "s-txt-k2", -4, 4, "end");
  return c.svg("Ohranitev količine: predoperativni otrok gleda le višino (centracija)");
};

risbe.maslow = () => {
  const c = platno("pr-mas", { x0: 0, x1: 20, y0: -0.3, y1: 5.4, u: 24, osi: false });
  const ravni = [["fiziološke: hrana, spanje", "#FEE2E2"], ["varnost", "#FFEDD5"], ["pripadnost", "#FEF9C3"], ["spoštovanje", "#DCFCE7"], ["samouresničevanje", "#E0E7FF"]];
  const h = 1.0, cx = 7.4;
  ravni.forEach(([t, f], i) => {
    const y0 = i * h, y1 = y0 + h, w0 = 7 * (1 - y0 / 7.5), w1 = 7 * (1 - y1 / 7.5);
    c.d(`<polygon points="${c.X(cx - w0)},${c.Y(y0)} ${c.X(cx + w0)},${c.Y(y0)} ${c.X(cx + w1)},${c.Y(y1)} ${c.X(cx - w1)},${c.Y(y1)}" fill="${f}" stroke="#5B6178" stroke-width="1"/>`);
    c.napis([cx, y0 + 0.5], t, "s-txt-b", 0, 5, "middle");
  });
  c.crta([15.2, 0.2], [15.2, 4.8], "s-k1"); c.d(`<path d="M${c.X(15.2)},${c.Y(4.8)} l-5,9 l10,0 Z" fill="#2563EB"/>`);
  c.napis([15.2, 4.4], "rast", "s-txt-k1", 8, 4, "start");
  c.napis([15.2, 0.6], "pomanjkanje", "s-txt-k2", 8, 4, "start");
  return c.svg("Maslow: višje potrebe pridejo do izraza, ko so nižje zadovoljene");
};

risbe.korelacija = () => {
  const c = platno("pr-kor", { x0: 0, x1: 20, y0: -1.4, y1: 5.0, u: 24, osi: false });
  let seme = 7;
  const rnd = () => { seme = (seme * 9301 + 49297) % 233280; return seme / 233280 - 0.5; };
  const panel = (x, r, ime) => {
    c.crta([x, 0], [x + 5.4, 0], "s-os"); c.crta([x, 0], [x, 4.6], "s-os");
    for (let i = 0; i < 18; i++) {
      const t = 0.3 + (i / 17) * 4.8;
      const y = r > 0 ? 0.4 + t * 0.8 : r < 0 ? 4.2 - t * 0.8 : 2.3;
      const sum = Math.abs(r) > 0 ? 1.9 : 3.8;
      c.tocka([x + t, Math.max(0.2, Math.min(4.4, y + rnd() * sum))], "s-tocka");
    }
    c.napis([x + 2.7, 0], ime, "s-txt-b", 0, 18, "middle");
  };
  panel(0.4, 1, "r ≈ +0,8"); panel(7.3, 0, "r ≈ 0"); panel(14.2, -1, "r ≈ −0,8");
  return c.svg("Korelacija: predznak = smer, absolutna vrednost = jakost");
};

risbe.smeri_psihologije = () => {
  const c = platno("pr-smeri", { x0: 1866, x1: 1974, y0: -3, y1: 25, u: 4.5, osi: false });
  c.crta([1872, 0], [1970, 0], "s-os");
  const d = [[1879, "Wundt, laboratorij (1879)", 6, "start"], [1900, "psihoanaliza (1900)", 16, "middle"], [1912, "geštalt (1912)", 21, "end"], [1913, "behaviorizem (1913)", 11, "start"], [1950, "humanistična (1950)", 16, "middle"], [1960, "kognitivna (1960)", 6, "end"]];
  d.forEach(([l, t, y, an]) => {
    c.crta([l, 0], [l, y - 1.2], "s-pom"); c.tocka([l, 0], "s-tocka");
    c.napis([l, y], t, "s-txt-k1", an === "start" ? -6 : an === "end" ? 6 : 0, 5, an);
  });
  for (const l of [1880, 1920, 1960]) c.napis([l, 0], `${l}`, "s-txt-b", 0, 16, "middle");
  return c.svg("Razvoj psihologije: od introspekcije do kognitivne smeri");
};

risbe.likertova_lestvica = () => {
  const c = platno("pr-lik", { x0: 0, x1: 20, y0: -1.4, y1: 2.6, u: 24, osi: false });
  const U = 24;
  c.napis([0.2, 2.1], "»Rad hodim v šolo.«", "s-txt-b", 0, 5, "start");
  const opisi = ["sploh ne", "ne", "niti niti", "da", "popolnoma"];
  for (let i = 0; i < 5; i++) {
    const x = 2 + i * 4;
    c.d(`<circle cx="${c.X(x)}" cy="${c.Y(0.8)}" r="10" fill="${i === 3 ? "#C7D2FE" : "#fff"}" stroke="#4F46E5" stroke-width="1.5"/>`);
    c.napis([x, 0.8], `${i + 1}`, i === 3 ? "s-txt-b" : "s-txt-k1", 0, 5, "middle");
    c.napis([x, 0], opisi[i], "s-txt-b", 0, 8, "middle");
  }
  return c.svg("Ocenjevalna (Likertova) lestvica: stopnja strinjanja 1–5");
};

risbe.erikson = () => {
  const c = platno("pr-eri", { x0: 0, x1: 20, y0: -0.2, y1: 7.4, u: 24, osi: false });
  const U = 24;
  const st = [["0–1", "zaupanje – nezaupanje"], ["1–3", "avtonomija – sram, dvom"], ["3–6", "iniciativnost – krivda"], ["6–12", "delavnost – manjvrednost"], ["12–18", "identiteta – zmedenost vlog"], ["18–40", "intimnost – izolacija"], ["40–65", "generativnost – stagnacija"], ["65+", "integriteta – obup"]];
  st.forEach(([a, k], i) => {
    const y = 6.4 - i * 0.9;
    const f = i === 4 ? "#E0E7FF" : i % 2 ? "#F9FAFB" : "#fff";
    c.d(`<rect x="${c.X(1)}" y="${c.Y(y + 0.9)}" width="${18 * U}" height="${0.9 * U}" fill="${f}" stroke="#E5E7EB"/>`);
    c.napis([1.3, y + 0.45], `${i + 1}.`, "s-txt-k2", 0, 5, "start");
    c.napis([2.6, y + 0.45], `${a} let`, "s-txt-k1", 0, 5, "start");
    c.napis([7, y + 0.45], k, "s-txt-b", 0, 5, "start");
  });
  return c.svg("Erikson: v vsakem obdobju psihosocialna kriza (pozitivni – negativni pol)");
};

risbe.vzgojni_stili = () => {
  const c = platno("pr-vs", { x0: -2.6, x1: 17.4, y0: -1.6, y1: 6.2, u: 24, osi: false });
  const U = 24;
  const kv = (x, y, t, f) => { c.d(`<rect x="${c.X(x)}" y="${c.Y(y + 2.6)}" width="${6.6 * U}" height="${2.6 * U}" fill="${f}" stroke="#5B6178" stroke-width="1"/>`); c.napis([x + 3.3, y + 1.3], t, "s-txt-b", 0, 5, "middle"); };
  kv(1, 2.8, "avtoritarni", "#FEE2E2"); kv(7.6, 2.8, "avtoritativni ✓", "#DCFCE7");
  kv(1, 0.2, "brezbrižni", "#F3F4F6"); kv(7.6, 0.2, "permisivni", "#FEF9C3");
  c.napis([7.6, 0.2], "toplina →", "s-txt-k1", 0, 18, "middle");
  c.napis([1, 2.8], "zahteve ↑", "s-txt-k2", -6, 5, "end");
  c.napis([4.3, 0.2], "nizka", "s-txt-k1", 0, 18, "middle"); c.napis([10.9, 0.2], "visoka", "s-txt-k1", 0, 18, "middle");
  return c.svg("Vzgojni stili: toplina × zahteve");
};

risbe.kohlberg = () => {
  const c = platno("pr-kb", { x0: 0, x1: 20, y0: -1.0, y1: 4.0, u: 24, osi: false });
  const U = 24;
  const st = [["predkonvencionalna", "kazen, korist", "#FEE2E2", 0.2], ["konvencionalna", "drugi, zakon", "#FEF9C3", 1.4], ["postkonvencionalna", "načela, pravice", "#DCFCE7", 2.6]];
  st.forEach(([t, o, f, y], i) => {
    const x = 0.4 + i * 6.4;
    c.d(`<rect x="${c.X(x)}" y="${c.Y(y + 1.2)}" width="${6.2 * U}" height="${1.2 * U}" rx="3" fill="${f}" stroke="#5B6178" stroke-width="1"/>`);
    c.napis([x + 3.1, y + 0.6], t, "s-txt-b", 0, 5, "middle");
    c.napis([x + 3.1, y], o, "s-txt-k1", 0, 16, "middle");
  });
  return c.svg("Kohlberg: zakaj je prav, ne kaj je prav, določa raven");
};

risbe.eysenck_temperament = () => {
  const c = platno("pr-ey", { x0: -10, x1: 10, y0: -5.6, y1: 5.6, u: 22, osi: false });
  c.crta([-7, 0], [7, 0], "s-os"); c.crta([0, -4.6], [0, 4.6], "s-os");
  c.d(`<circle cx="${c.X(0)}" cy="${c.Y(0)}" r="${4.2 * 22}" fill="none" stroke="#9CA3AF" stroke-dasharray="4 3"/>`);
  c.napis([0, 4.6], "čustveno nestabilen", "s-txt-k2", 0, -6, "middle");
  c.napis([0, -4.6], "stabilen", "s-txt-k2", 0, 16, "middle");
  c.napis([-7, 0], "introvert", "s-txt-k1", -4, 4, "end"); c.napis([7, 0], "ekstravert", "s-txt-k1", 4, 4, "start");
  c.napis([-2.4, 2.2], "melanholik", "s-txt-b", 0, 5, "middle"); c.napis([2.4, 2.2], "kolerik", "s-txt-b", 0, 5, "middle");
  c.napis([-2.4, -2.2], "flegmatik", "s-txt-b", 0, 5, "middle"); c.napis([2.4, -2.2], "sangvinik", "s-txt-b", 0, 5, "middle");
  return c.svg("Hipokratovi tipi na Eysenckovih dimenzijah");
};

risbe.ledena_gora = () => {
  const c = platno("pr-lg", { x0: 0, x1: 20, y0: -4.6, y1: 2.6, u: 24, osi: false });
  const U = 24;
  c.d(`<rect x="${c.X(0)}" y="${c.Y(0)}" width="${20 * U}" height="${4.6 * U}" fill="#DBEAFE" opacity="0.6"/>`);
  c.d(`<polygon points="${c.X(6.2)},${c.Y(0)} ${c.X(7.8)},${c.Y(2.2)} ${c.X(9.4)},${c.Y(2.4)} ${c.X(10.6)},${c.Y(0)}" fill="#fff" stroke="#5B6178" stroke-width="1.2"/>`);
  c.d(`<polygon points="${c.X(6.2)},${c.Y(0)} ${c.X(4.2)},${c.Y(-2.4)} ${c.X(6.4)},${c.Y(-4.2)} ${c.X(11.4)},${c.Y(-4.2)} ${c.X(13.2)},${c.Y(-2.0)} ${c.X(10.6)},${c.Y(0)}" fill="#F3F4F6" stroke="#5B6178" stroke-width="1.2"/>`);
  c.crta([0, 0], [20, 0], "s-k1");
  c.napis([8.4, 1.0], "jaz", "s-txt-b", 0, 5, "middle");
  c.napis([8.4, -1.4], "nadjaz", "s-txt-b", 0, 5, "middle");
  c.napis([8.4, -3.1], "ono", "s-txt-b", 0, 5, "middle");
  c.napis([13.6, 1.0], "zavestno", "s-txt-k1", 0, 5, "start");
  c.napis([13.8, -2.0], "nezavedno", "s-txt-k1", 0, 5, "start");
  c.napis([0.4, 1.0], "realnost", "s-txt-k2", 0, 5, "start"); c.napis([0.4, -1.4], "vest", "s-txt-k2", 0, 5, "start"); c.napis([0.4, -3.1], "nagoni, ugodje", "s-txt-k2", 0, 5, "start");
  return c.svg("Freud: večji del osebnosti je nezaveden");
};

risbe.ebbinghaus = () => {
  const c = platno("pr-ebb", { x0: -1.6, x1: 18.4, y0: -1.4, y1: 5.4, u: 24, osi: false });
  c.crta([0, 0], [17, 0], "s-os"); c.crta([0, 0], [0, 5], "s-os");
  c.napis([0, 4.6], "100 %", "s-txt-b", -4, 4, "end"); c.napis([0, 0], "0", "s-txt-b", -4, 4, "end");
  c.napis([17, 0], "čas (dnevi)", "s-txt-b", 0, 18, "end");
  c.krivulja(0, 16.5, (t) => [t, 4.6 * (0.22 + 0.78 * Math.exp(-t / 1.6))], "s-k2");
  const f = (t, k) => 4.6 * (0.22 + 0.78 * Math.exp(-t / k));
  c.krivulja(3, 8, (t) => [t, f(t - 3, 3.6)], "s-k1"); c.crta([3, f(3, 1.6)], [3, 4.6], "s-k1");
  c.krivulja(8, 16.5, (t) => [t, Math.max(f(t - 8, 9), 0)], "s-k1"); c.crta([8, f(5, 3.6)], [8, 4.6], "s-k1");
  c.napis([12, f(10, 1.6)], "brez ponavljanja", "s-txt-k2", 0, 16, "middle");
  c.napis([12, 4.0], "s ponavljanjem", "s-txt-k1", 0, -6, "middle");
  return c.svg("Ebbinghaus: največ pozabimo takoj; ponavljanje upočasni pozabljanje");
};

risbe.muller_lyer = () => {
  const c = platno("pr-ml", { x0: 0, x1: 20, y0: -1.0, y1: 3.4, u: 24, osi: false });
  const puscica = (x0, x1, y, ven) => {
    c.crta([x0, y], [x1, y], "s-k1");
    const d = ven ? 0.8 : -0.8;
    c.crta([x0, y], [x0 + d, y + 0.7], "s-k1"); c.crta([x0, y], [x0 + d, y - 0.7], "s-k1");
    c.crta([x1, y], [x1 - d, y + 0.7], "s-k1"); c.crta([x1, y], [x1 - d, y - 0.7], "s-k1");
  };
  puscica(1.5, 8.5, 2.2, true); puscica(11.5, 18.5, 2.2, false);
  c.napis([5, 0.9], "zdi se krajša", "s-txt-k2", 0, 5, "middle"); c.napis([15, 0.9], "zdi se daljša", "s-txt-k2", 0, 5, "middle");
  c.napis([10, 0], "obe črti sta enako dolgi", "s-txt-b", 0, 5, "middle");
  return c.svg("Müller-Lyerjeva iluzija: dražljaj obstaja, zaznava je napačna");
};

risbe.aktivno_prebivalstvo = () => {
  const c = platno("pr-akt", { x0: 0, x1: 20, y0: -0.4, y1: 5.0, u: 24, osi: false });
  const U = 24;
  const sk = (x, y, w, t, f) => { c.d(`<rect x="${c.X(x)}" y="${c.Y(y + 1.1)}" width="${w * U}" height="${1.1 * U}" rx="4" fill="${f}" stroke="#5B6178" stroke-width="1.1"/>`); c.napis([x + w / 2, y + 0.55], t, "s-txt-b", 0, 5, "middle"); };
  sk(5, 3.6, 10, "delovno sposobno prebivalstvo", "#F3F4F6");
  sk(1, 1.8, 8, "aktivni", "#E0E7FF"); sk(11, 1.8, 8, "neaktivni (dijaki, upokojenci)", "#fff");
  sk(0.2, 0, 4.6, "delovno aktivni", "#DCFCE7"); sk(5.2, 0, 4.6, "brezposelni", "#FEE2E2");
  c.crta([10, 3.6], [5, 2.9], "s-pom"); c.crta([10, 3.6], [15, 2.9], "s-pom");
  c.crta([5, 1.8], [2.5, 1.1], "s-pom"); c.crta([5, 1.8], [7.5, 1.1], "s-pom");
  c.napis([15, 0.55], "stopnja = brezposelni : aktivni · 100", "s-txt-k2", 0, 5, "middle");
  return c.svg("Stopnja brezposelnosti se računa od aktivnih, ne od vseh prebivalcev");
};

risbe.sistemi_slojevitosti = () => {
  const c = platno("pr-sis", { x0: 0, x1: 20, y0: -1.4, y1: 3.4, u: 24, osi: false });
  const U = 24;
  const sk = (x, t, o, f) => { c.d(`<rect x="${c.X(x)}" y="${c.Y(2.8)}" width="${5.6 * U}" height="${1.3 * U}" rx="4" fill="${f}" stroke="#5B6178" stroke-width="1.1"/>`); c.napis([x + 2.8, 2.15], t, "s-txt-b", 0, 5, "middle"); c.napis([x + 2.8, 1.0], o, "s-txt-k1", 0, 5, "middle"); };
  sk(0.4, "kaste", "vera, rojstvo", "#FEE2E2"); sk(7.2, "stanovi", "zakon, rojstvo", "#FEF9C3"); sk(14, "razredi", "dohodek, lastnina", "#DCFCE7");
  c.crta([0.6, -0.9], [19.4, -0.9], "s-k2"); c.d(`<path d="M${c.X(19.4)},${c.Y(-0.9)} l-9,-5 l0,10 Z" fill="#DC2626"/>`);
  c.napis([10, -0.9], "zaprto → odprto, pripisano → pridobljeno", "s-txt-k2", 0, -8, "middle");
  return c.svg("Sistemi slojevitosti od zaprtih do odprtih");
};

risbe.oblike_druzin = () => {
  const c = platno("pr-odr", { x0: 0, x1: 20, y0: -1.8, y1: 3.6, u: 24, osi: false });
  const oseba = (x, y, f) => c.d(`<circle cx="${c.X(x)}" cy="${c.Y(y)}" r="7" fill="${f}" stroke="#5B6178" stroke-width="1"/>`);
  const M = "#BFDBFE", Z = "#FBCFE8", O = "#FEF3C7", P = "#BBF7D0";
  const par = (x, y, a, b) => { c.crta([x - 0.6, y], [x + 0.6, y], "s-pom"); oseba(x - 0.6, y, a); oseba(x + 0.6, y, b); };
  par(2.5, 2.4, M, Z); c.crta([2.5, 2.4], [2.5, 1.5], "s-pom"); oseba(1.9, 1.1, O); oseba(3.1, 1.1, O);
  c.napis([2.5, 0.1], "jedrna", "s-txt-b", 0, 5, "middle");
  par(7.5, 3.0, M, Z); c.crta([7.5, 3.0], [7.5, 2.4], "s-pom"); par(7.5, 2.0, M, Z); c.crta([7.5, 2.0], [7.5, 1.4], "s-pom"); oseba(7.5, 1.0, O);
  c.napis([7.5, 0.1], "razširjena", "s-txt-b", 0, 5, "middle");
  oseba(12.5, 2.4, Z); c.crta([12.5, 2.4], [12.5, 1.5], "s-pom"); oseba(11.9, 1.1, O); oseba(13.1, 1.1, O);
  c.napis([12.5, 0.1], "enostarševska", "s-txt-b", 0, 5, "middle");
  par(17.5, 2.4, M, Z); c.crta([17.5, 2.4], [17.5, 1.5], "s-pom"); oseba(16.9, 1.1, P); oseba(18.1, 1.1, O);
  c.napis([17.5, 0.1], "reorganizirana", "s-txt-b", 0, 5, "middle");
  oseba(5.2, -1.1, P); c.napis([5.6, -1.1], "otrok iz prejšnje zveze", "s-txt-k3", 0, 5, "start");
  oseba(13.0, -1.1, O); c.napis([13.4, -1.1], "skupni otrok", "s-txt-b", 0, 5, "start");
  return c.svg("Oblike družin");
};

risbe.agensi_socializacije = () => {
  const c = platno("pr-ags", { x0: -10, x1: 10, y0: -4.6, y1: 4.6, u: 24, osi: false });
  const U = 24;
  const kr = (r, f) => c.d(`<circle cx="${c.X(0)}" cy="${c.Y(0)}" r="${r * U}" fill="${f}" stroke="#5B6178" stroke-width="1"/>`);
  kr(4.3, "#F3F4F6"); kr(3.1, "#FEF9C3"); kr(1.9, "#DCFCE7"); kr(0.8, "#E0E7FF");
  c.napis([0, 0], "jaz", "s-txt-b", 0, 5, "middle");
  c.napis([0, 1.35], "družina", "s-txt-b", 0, 5, "middle");
  c.napis([0, 2.5], "šola, vrstniki", "s-txt-b", 0, 5, "middle");
  c.napis([0, 3.7], "mediji, delo", "s-txt-b", 0, 5, "middle");
  c.napis([4.6, -2.2], "primarna", "s-txt-k1", 0, 5, "start"); c.crta([1.5, -1.1], [4.4, -2.2], "s-pom");
  c.napis([4.6, -3.4], "sekundarna", "s-txt-k2", 0, 5, "start"); c.crta([2.6, -2.2], [4.4, -3.4], "s-pom");
  return c.svg("Agensi socializacije: od primarne (družina) do sekundarne");
};

risbe.rodnost_slovenija = () => {
  const c = platno("pr-rod", { x0: 1972, x1: 2030, y0: -3, y1: 19, u: 8.4, osi: false });
  const pts = [[1980, 2.1], [1990, 1.46], [2000, 1.26], [2003, 1.2], [2008, 1.53], [2010, 1.57], [2016, 1.58], [2022, 1.55]];
  const sy = (v) => (v - 0.9) * 12;
  c.crta([1976, 0], [2026, 0], "s-os"); c.crta([1976, 0], [1976, 17], "s-os");
  c.crta([1976, sy(2.1)], [2026, sy(2.1)], "s-pom"); c.napis([2026, sy(2.1)], "2,1 obnavljanje", "s-txt-k2", 0, -6, "end");
  for (let i = 0; i < pts.length - 1; i++) c.crta([pts[i][0], sy(pts[i][1])], [pts[i + 1][0], sy(pts[i + 1][1])], "s-k1");
  pts.forEach((p) => c.tocka([p[0], sy(p[1])], "s-tocka"));
  for (const l of [1980, 2000, 2020]) c.napis([l, 0], `${l}`, "s-txt-b", 0, 16, "middle");
  c.napis([2003, sy(1.2)], "1,2", "s-txt-k1", 0, 18, "middle"); c.napis([2022, sy(1.55)], "≈ 1,5", "s-txt-k1", 0, -10, "middle");
  return c.svg("Celotna stopnja rodnosti v Sloveniji (okvirno): ves čas pod ravnjo obnavljanja");
};

risbe.moralna_panika = () => {
  const c = platno("pr-mp", { x0: -10, x1: 10, y0: -4.4, y1: 4.4, u: 24, osi: false });
  const U = 24;
  const koraki = ["dogodek", "mediji pretiravajo", "ljudski hudiči", "moralni podjetniki", "strožji ukrepi", "več pozornosti"];
  const r = 3.2;
  c.d(`<ellipse cx="${c.X(0)}" cy="${c.Y(0)}" rx="${1.6 * 3.2 * 24}" ry="${3.2 * 24}" fill="none" stroke="#9CA3AF" stroke-dasharray="5 4"/>`);
  koraki.forEach((t, i) => {
    const a = Math.PI / 2 - i * (2 * Math.PI / koraki.length);
    const x = 1.6 * r * Math.cos(a), y = r * Math.sin(a);
    c.d(`<rect x="${c.X(x - 2.5)}" y="${c.Y(y + 0.5)}" width="${5 * U}" height="${1.0 * U}" rx="10" fill="${i === 0 ? "#FEF3C7" : "#fff"}" stroke="#5B6178" stroke-width="1"/>`);
    c.napis([x, y], t, "s-txt-b", 0, 5, "middle");
  });
  c.napis([0, 0], "↻ deviantna spirala", "s-txt-k2", 0, 5, "middle");
  return c.svg("Moralna panika (Cohen): odziv se sam krepi");
};

risbe.merton = () => {
  const c = platno("pr-mer", { x0: 0, x1: 20, y0: -0.4, y1: 7.0, u: 24, osi: false });
  const U = 24;
  const vr = [["prilagoditev", "cilji", "sredstva", "#F3F4F6"], ["konformnost", "+", "+", "#fff"], ["inovacija", "+", "−", "#fff"], ["ritualizem", "−", "+", "#fff"], ["umik", "−", "−", "#fff"], ["upor", "± nova", "± nova", "#fff"]];
  vr.forEach(([a, b, d, f], i) => {
    const y = 5.6 - i * 1.1;
    c.d(`<rect x="${c.X(2)}" y="${c.Y(y + 1.1)}" width="${16 * U}" height="${1.1 * U}" fill="${f}" stroke="#E5E7EB"/>`);
    const cls = i === 0 ? "s-txt-k2" : "s-txt-b";
    c.napis([2.4, y + 0.55], a, cls, 0, 5, "start");
    c.napis([11, y + 0.55], b, i === 0 ? cls : b.startsWith("+") ? "s-txt-k3" : "s-txt-k2", 0, 5, "middle");
    c.napis([15.5, y + 0.55], d, i === 0 ? cls : d.startsWith("+") ? "s-txt-k3" : "s-txt-k2", 0, 5, "middle");
  });
  return c.svg("Merton: odklonskost iz neskladja med cilji in sredstvi");
};

risbe.delitev_oblasti = () => {
  const c = platno("pr-do", { x0: 0, x1: 20, y0: -0.6, y1: 4.4, u: 24, osi: false });
  const U = 24;
  const sk = (x, t, o, f) => { c.d(`<rect x="${c.X(x)}" y="${c.Y(1.8)}" width="${5.8 * U}" height="${1.4 * U}" rx="4" fill="${f}" stroke="#5B6178" stroke-width="1.1"/>`); c.napis([x + 2.9, 1.1], t, "s-txt-b", 0, 5, "middle"); c.napis([x + 2.9, 0.4], o, "s-txt-k1", 0, 12, "middle"); };
  c.d(`<rect x="${c.X(6)}" y="${c.Y(4.2)}" width="${8 * U}" height="${1.1 * U}" rx="4" fill="#FEF3C7" stroke="#5B6178" stroke-width="1.1"/>`);
  c.napis([10, 3.65], "ljudstvo (volitve)", "s-txt-b", 0, 5, "middle");
  sk(0.4, "zakonodajna", "DZ, DS", "#E0E7FF"); sk(7.1, "izvršilna", "vlada", "#DCFCE7"); sk(13.8, "sodna", "sodišča", "#FEE2E2");
  c.crta([7, 3.1], [3.3, 1.8], "s-pom");
  c.crta([6.2, 1.1], [7.1, 1.1], "s-k2"); c.crta([12.9, 1.1], [13.8, 1.1], "s-k2");
  return c.svg("Delitev oblasti: veje se nadzorujejo med seboj");
};

risbe.perspektive = () => {
  const c = platno("pr-per", { x0: 0, x1: 20, y0: -0.4, y1: 5.2, u: 24, osi: false });
  const U = 24;
  const vr = [["perspektiva", "družba je …", "avtorji", "#F3F4F6"], ["funkcionalizem", "sistem v ravnovesju", "Durkheim, Parsons", "#fff"], ["konfliktna", "boj za moč in vire", "Marx", "#fff"], ["interakcionizem", "pomeni v interakciji", "Mead, Goffman", "#fff"]];
  vr.forEach(([a, b, d, f], i) => {
    const y = 3.8 - i * 1.15;
    c.d(`<rect x="${c.X(0.4)}" y="${c.Y(y + 1.15)}" width="${19.2 * U}" height="${1.15 * U}" fill="${f}" stroke="#E5E7EB"/>`);
    const cls = i === 0 ? "s-txt-k2" : "s-txt-b";
    c.napis([0.8, y + 0.57], a, cls, 0, 5, "start");
    c.napis([7.2, y + 0.57], b, i === 0 ? cls : "s-txt-k1", 0, 5, "start");
    c.napis([14.4, y + 0.57], d, cls, 0, 5, "start");
  });
  return c.svg("Teoretske perspektive v sociologiji");
};

risbe.stratificirani_vzorec = () => {
  const c = platno("pr-sv", { x0: 0, x1: 20, y0: -1.2, y1: 4.2, u: 24, osi: false });
  const U = 24;
  const pl = [["gimn.", 0.35, "#E0E7FF"], ["strok.", 0.45, "#DCFCE7"], ["pokl.", 0.20, "#FEF3C7"]];
  let x = 0.2;
  pl.forEach(([t, d, f]) => { const w = 8 * d; c.d(`<rect x="${c.X(x)}" y="${c.Y(3.6)}" width="${w * U}" height="${1.4 * U}" fill="${f}" stroke="#5B6178"/>`); const p = `${Math.round(d * 100)} %`; if (d < 0.3) { c.napis([x + w / 2, 2.9], t, "s-txt-b", 0, -2, "middle"); c.napis([x + w / 2, 2.9], p, "s-txt-b", 0, 12, "middle"); } else c.napis([x + w / 2, 2.9], `${t} ${p}`, "s-txt-b", 0, 5, "middle"); x += w; });
  c.napis([4.2, 3.6], "populacija", "s-txt-k2", 0, -6, "middle");
  x = 11.6;
  pl.forEach(([t, d, f]) => { const w = 8 * d; c.d(`<rect x="${c.X(x)}" y="${c.Y(3.6)}" width="${w * U}" height="${1.4 * U}" fill="${f}" stroke="#5B6178"/>`); c.napis([x + w / 2, 2.9], `${Math.round(d * 400)}`, "s-txt-b", 0, 5, "middle"); x += w; });
  c.napis([15.6, 3.6], "vzorec 400", "s-txt-k2", 0, -6, "middle");
  c.crta([8.5, 2.9], [11.3, 2.9], "s-k1"); c.d(`<path d="M${c.X(11.3)},${c.Y(2.9)} l-9,-5 l0,10 Z" fill="#2563EB"/>`);
  c.napis([10, 0.9], "vsaka plast v vzorcu v enakem deležu kot v populaciji", "s-txt-k1", 0, 5, "middle");
  c.napis([10, 0], "35 % · 400 = 140; 45 % · 400 = 180; 20 % · 400 = 80", "s-txt-b", 0, 5, "middle");
  return c.svg("Stratificirani vzorec");
};

risbe.verske_organizacije = () => {
  const c = platno("pr-vo", { x0: 0, x1: 20, y0: -0.6, y1: 5.8, u: 24, osi: false });
  const U = 24;
  c.crta([1, 1.2], [19, 1.2], "s-k1"); c.d(`<path d="M${c.X(19)},${c.Y(1.2)} l-9,-5 l0,10 Z" fill="#2563EB"/>`);
  c.napis([1, 1.2], "sprejema družbo", "s-txt-k1", 0, 18, "start");
  c.napis([19, 1.2], "zavrača družbo", "s-txt-k1", 0, 18, "end");
  const t = [["cerkev", 3.2, 4.4, 2.4, "#E0E7FF", "z rojstvom"], ["denominacija", 8.0, 4.0, 1.8, "#DCFCE7", "prostovoljno"], ["sekta", 12.4, 2.6, 1.3, "#FEF3C7", "zahtevno"], ["kult", 16.6, 2.6, 1.0, "#FCE7F3", "ohlapno, vodja"]];
  t.forEach(([ime, x, w, h, f, cl]) => {
    c.d(`<rect x="${c.X(x - w / 2)}" y="${c.Y(1.6 + h)}" width="${w * U}" height="${h * U}" rx="4" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x, 1.6 + h / 2], ime, "s-txt-b", 0, 5, "middle");
    c.napis([x, 1.6 + h], cl, "s-txt-k3", 0, -6, "middle");
  });
  c.napis([10, 5.3], "članstvo nad pravokotnikom; velikost = število članov", "s-txt-k2", 0, 5, "middle");
  return c.svg("Vrste verskih organizacij");
};

risbe.reprodukcija_neenakosti = () => {
  const c = platno("pr-rn", { x0: 0, x1: 20, y0: 0, y1: 6.4, u: 24, osi: false });
  const U = 24;
  const box = (x, y, w, t1, t2, f) => {
    c.d(`<rect x="${c.X(x - w / 2)}" y="${c.Y(y + 0.7)}" width="${w * U}" height="${1.4 * U}" rx="5" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x, y], t1, "s-txt-b", 0, -1, "middle"); c.napis([x, y], t2, "s-txt-k3", 0, 13, "middle");
  };
  const pus = (a, b) => {
    c.crta(a, b, "s-k1");
    const dx = c.X(b[0]) - c.X(a[0]), dy = c.Y(b[1]) - c.Y(a[1]), L = Math.hypot(dx, dy), ux = dx / L, uy = dy / L;
    const X = c.X(b[0]), Y = c.Y(b[1]);
    c.d(`<path d="M${X},${Y} L${X - 9 * ux - 5 * uy},${Y - 9 * uy + 5 * ux} L${X - 9 * ux + 5 * uy},${Y - 9 * uy - 5 * ux} Z" fill="#2563EB"/>`);
  };
  box(4, 5, 6.4, "poreklo staršev", "izobrazba, dohodek", "#E0E7FF");
  box(16, 5, 6.4, "kulturni kapital", "jezik, knjige, navade", "#DCFCE7");
  box(16, 1.4, 6.4, "šolski uspeh", "ocene, vpis na študij", "#FEF3C7");
  box(4, 1.4, 6.4, "poklic in sloj otroka", "isti položaj kot starši", "#FCE7F3");
  pus([7.3, 5], [12.7, 5]); pus([16, 4.3], [16, 2.15]); pus([12.7, 1.4], [7.3, 1.4]); pus([4, 2.1], [4, 4.25]);
  c.napis([10, 3.2], "šola reproducira neenakosti", "s-txt-k2", 0, 0, "middle");
  c.napis([10, 3.2], "(Bourdieu)", "s-txt-k2", 0, 14, "middle");
  return c.svg("Reprodukcija neenakosti v šoli");
};

risbe.dejavniki_zdravja = () => {
  const c = platno("pr-dz", { x0: 0, x1: 20, y0: -0.4, y1: 8.6, u: 24, osi: false });
  const U = 24, cx = 10, cy = 0.4;
  const pl = [[8.6, "#E0E7FF", "družbeno-ekonomske in okoljske razmere"], [6.9, "#DCFCE7", "delo, stanovanje, šolanje, zdravstvo"], [5.2, "#FEF3C7", "družina, prijatelji, skupnost"], [3.5, "#FCE7F3", "življenjski slog: kajenje, gibanje"]];
  pl.forEach(([r, f]) => c.d(`<path d="M${c.X(cx - r)},${c.Y(cy)} A${r * U},${r * U} 0 0 1 ${c.X(cx + r)},${c.Y(cy)} Z" fill="${f}" stroke="#5B6178"/>`));
  c.d(`<path d="M${c.X(cx - 1.8)},${c.Y(cy)} A${1.8 * U},${1.8 * U} 0 0 1 ${c.X(cx + 1.8)},${c.Y(cy)} Z" fill="#fff" stroke="#5B6178"/>`);
  pl.forEach(([r, f, t], i) => c.napis([cx, cy + r - 0.85], t, "s-txt-b", 0, 5, "middle"));
  c.napis([cx, cy + 0.9], "starost, spol,", "s-txt-k3", 0, 0, "middle");
  c.napis([cx, cy + 0.9], "geni", "s-txt-k3", 0, 13, "middle");
  c.crta([0.4, cy], [19.6, cy], "s-k1");
  c.napis([cx, cy], "Dahlgren in Whitehead: zdravje je tudi družbeno", "s-txt-k2", 0, 16, "middle");
  return c.svg("Dejavniki zdravja");
};

risbe.trajnostni_razvoj = () => {
  const c = platno("pr-tr", { x0: 0, x1: 20, y0: 0, y1: 8.4, u: 24, osi: false });
  const U = 24, r = 2.6;
  const k = [[8.4, 5.2, "#22C55E", "okoljski", "podnebje, viri", 6.3, 6.9], [11.6, 5.2, "#2563EB", "gospodarski", "delo, dohodek", 13.7, 6.9], [10, 2.6, "#F59E0B", "družbeni", "enakost, zdravje", 10, 0.9]];
  k.forEach(([x, y, f]) => c.d(`<circle cx="${c.X(x)}" cy="${c.Y(y)}" r="${r * U}" fill="${f}" fill-opacity="0.18" stroke="${f}" stroke-width="1.5"/>`));
  k.forEach(([x, y, f, t1, t2, lx, ly]) => { c.napis([lx, ly], t1, "s-txt-b", 0, 0, "middle"); c.napis([lx, ly], t2, "s-txt-k3", 0, 13, "middle"); });
  c.napis([10, 4.4], "trajnostno", "s-txt-k2", 0, 5, "middle");
  c.napis([10, 6.2], "sprejemljivo", "s-txt-k3", 0, 5, "middle");
  c.napis([8.1, 3.6], "znosno", "s-txt-k3", 0, 5, "middle");
  c.napis([11.9, 3.6], "pravično", "s-txt-k3", 0, 5, "middle");
  c.napis([17, 4.2], "Brundtland, 1987:", "s-txt-k1", 0, 0, "middle");
  c.napis([17, 4.2], "potrebe zdaj, ne na", "s-txt-k1", 0, 14, "middle");
  c.napis([17, 4.2], "račun prihodnjih", "s-txt-k1", 0, 28, "middle");
  return c.svg("Trije stebri trajnostnega razvoja");
};

risbe.vrlina_sredina = () => {
  const c = platno("pr-vs", { x0: 0, x1: 20, y0: 0, y1: 7.2, u: 24, osi: false });
  const vr = [["strahopetnost", "pogum", "predrznost", 5.6], ["skopost", "darežljivost", "zapravljivost", 3.6], ["hlinjena skromnost", "resnicoljubnost", "bahavost", 1.6]];
  c.napis([2.6, 6.8], "premalo", "s-txt-k2", 0, 5, "middle");
  c.napis([10, 6.8], "vrlina = sredina", "s-txt-k1", 0, 5, "middle");
  c.napis([17.4, 6.8], "preveč", "s-txt-k2", 0, 5, "middle");
  vr.forEach(([a, v, b, y]) => {
    c.crta([1, y], [19, y], "s-k1");
    [[2.6, a, "s-txt-k2"], [10, v, "s-txt-k1"], [17.4, b, "s-txt-k2"]].forEach(([x, t, cl]) => {
      c.d(`<circle cx="${c.X(x)}" cy="${c.Y(y)}" r="4" fill="${x === 10 ? "#2563EB" : "#DC2626"}"/>`);
      c.napis([x, y], t, cl === "s-txt-k1" ? "s-txt-b" : "s-txt-b", 0, -9, "middle");
    });
  });
  c.napis([10, 0.6], "sredina glede na nas: kadar je treba, do kogar je treba, kakor je treba", "s-txt-k3", 0, 5, "middle");
  return c.svg("Vrlina kot sredina med skrajnostma");
};

risbe.stopnje_dvoma = () => {
  const c = platno("pr-sd", { x0: 0, x1: 20, y0: -0.7, y1: 7.6, u: 24, osi: false });
  const U = 24;
  const st = [["1. čuti", "oddaljene, majhne stvari", "#FEE2E2", 18.4], ["2. sanje", "lastno telo, svet okoli mene", "#FEF3C7", 15.6], ["3. zli duh", "matematika, 2 + 3 = 5", "#E0E7FF", 12.8], ["cogito", "»jaz sem, jaz obstajam«", "#DCFCE7", 10.4]];
  st.forEach(([t, d, f, w], i) => {
    const y = 6.6 - i * 1.8;
    c.d(`<rect x="${c.X(10 - w / 2)}" y="${c.Y(y + 0.7)}" width="${w * U}" height="${1.4 * U}" rx="4" fill="${f}" stroke="#5B6178"/>`);
    c.napis([10, y], t, "s-txt-b", 0, -1, "middle");
    c.napis([10, y], (i < 3 ? "pade: " : "ostane: ") + d, i < 3 ? "s-txt-k2" : "s-txt-k3", 0, 13, "middle");
  });
  c.napis([10, -0.25], "dvom je metodičen: išče trden temelj", "s-txt-k1", 0, 5, "middle");
  return c.svg("Stopnje metodičnega dvoma");
};

risbe.problem_zla = () => {
  const c = platno("pr-pz", { x0: 0, x1: 20, y0: 0, y1: 8, u: 24, osi: false });
  const A = [10, 7.1], B = [4.2, 1.4], C = [15.8, 1.4];
  c.d(`<path d="M${c.X(A[0])},${c.Y(A[1])} L${c.X(B[0])},${c.Y(B[1])} L${c.X(C[0])},${c.Y(C[1])} Z" fill="#E0E7FF" fill-opacity="0.5" stroke="#5B6178"/>`);
  [[A, "vsemogočen", "lahko prepreči zlo", -22], [B, "vseveden", "ve za zlo", 18], [C, "dober", "hoče preprečiti zlo", 18]].forEach(([p, t, d, o]) => {
    c.d(`<circle cx="${c.X(p[0])}" cy="${c.Y(p[1])}" r="5" fill="#2563EB"/>`);
    c.napis(p, t, "s-txt-b", 0, o, "middle"); c.napis(p, d, "s-txt-k3", 0, o + 14, "middle");
  });
  c.napis([10, 3.6], "zlo obstaja", "s-txt-k2", 0, 0, "middle");
  c.napis([10, 3.6], "→ ena od lastnosti odpade?", "s-txt-k2", 0, 15, "middle");
  c.napis([0.3, 7.4], "teodiceja:", "s-txt-k1", 0, 0, "start");
  c.napis([0.3, 7.4], "svobodna volja", "s-txt-k1", 0, 14, "start");
  c.napis([0.3, 7.4], "(Avguštin), zorenje", "s-txt-k1", 0, 28, "start");
  c.napis([0.3, 7.4], "duše (Hick)", "s-txt-k1", 0, 42, "start");
  return c.svg("Problem zla");
};

risbe.zgradba_eseja = () => {
  const c = platno("pr-ze", { x0: 0, x1: 20, y0: 0, y1: 8.2, u: 24, osi: false });
  const U = 24;
  const b = (x, y, w, h, f, t1, t2) => {
    c.d(`<rect x="${c.X(x)}" y="${c.Y(y + h)}" width="${w * U}" height="${h * U}" rx="4" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x + w / 2, y + h / 2], t1, "s-txt-b", 0, -1, "middle"); c.napis([x + w / 2, y + h / 2], t2, "s-txt-k3", 0, 13, "middle");
  };
  b(0.4, 6.4, 19.2, 1.4, "#E0E7FF", "uvod (~10 %)", "razčleni pojme, postavi problem, napovej pot");
  b(0.4, 2.4, 6.2, 3.1, "#DCFCE7", "prvi pogled", "avtor, argument");
  b(6.9, 2.4, 6.2, 3.1, "#FEF3C7", "drugi pogled", "avtor, argument");
  b(13.4, 2.4, 6.2, 3.1, "#FCE7F3", "premislek", "izhodišča, posledice");
  c.napis([10, 5.95], "jedro (~75 %): vsak pogled s primerom", "s-txt-k1", 0, 5, "middle");
  b(0.4, 0.4, 19.2, 1.6, "#E0E7FF", "sklep (~15 %)", "lastno stališče, ki izhaja iz jedra");
  return c.svg("Zgradba filozofskega eseja");
};

risbe.potek_komentarja = () => {
  const c = platno("pr-pk", { x0: 0, x1: 20, y0: 0, y1: 5.2, u: 24, osi: false });
  const U = 24;
  const k = [["1. umestitev", "pred, po"], ["2. problem", "iz navodila"], ["3. podvprašanja", "pojem, argument"], ["4. povezava", "z delom"], ["5. dialog", "ugovor, stališče"], ["6. sklep", "≥ 600 besed"]];
  k.forEach(([t, d], i) => {
    const x = 0.3 + (i % 3) * 6.6, y = i < 3 ? 3.2 : 0.6;
    c.d(`<rect x="${c.X(x)}" y="${c.Y(y + 1.4)}" width="${5.6 * U}" height="${1.4 * U}" rx="4" fill="${i === 2 ? "#FEF3C7" : "#E0E7FF"}" stroke="#5B6178"/>`);
    c.napis([x + 2.8, y + 0.7], t, "s-txt-b", 0, -1, "middle"); c.napis([x + 2.8, y + 0.7], d, "s-txt-k3", 0, 13, "middle");
    if (i % 3 < 2) { c.crta([x + 5.65, y + 0.7], [x + 6.55, y + 0.7], "s-k1"); c.d(`<path d="M${c.X(x + 6.55)},${c.Y(y + 0.7)} l-8,-4 l0,8 Z" fill="#2563EB"/>`); }
  });
  c.crta([16.8, 3.15], [3.1, 2.05], "s-k1"); c.d(`<path d="M${c.X(3.1)},${c.Y(2.05)} l7,-6 l1,8 Z" fill="#2563EB"/>`);
  return c.svg("Potek komentarja besedila");
};

risbe.dve_morali = () => {
  const c = platno("pr-dm", { x0: 0, x1: 20, y0: 0, y1: 6.8, u: 24, osi: false });
  const U = 24;
  const st = (x, f, nas, a, b, op) => {
    c.d(`<rect x="${c.X(x)}" y="${c.Y(6.4)}" width="${9 * U}" height="${5.6 * U}" rx="5" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x + 4.5, 5.8], nas, "s-txt-b", 0, 5, "middle");
    c.napis([x + 4.5, 4.4], a, "s-txt-k1", 0, 5, "middle");
    c.crta([x + 4.5, 3.95], [x + 4.5, 2.95], "s-k1"); c.d(`<path d="M${c.X(x + 4.5)},${c.Y(2.85)} l-4,-8 l8,0 Z" fill="#2563EB"/>`);
    c.napis([x + 4.5, 2.3], b, "s-txt-k2", 0, 5, "middle");
    c.napis([x + 4.5, 1.3], op, "s-txt-k3", 0, 5, "middle");
  };
  st(0.4, "#DCFCE7", "gosposka morala", "1. »dobro« = jaz, plemenito", "2. »slabo« = navadno", "pritrditev, aktivna");
  st(10.6, "#FEE2E2", "suženjska morala", "1. »zlo« = močni drugi", "2. »dobro« = mi, ponižni", "zanikanje, ressentiment");
  return c.svg("Dve morali (1. razprava)");
};

risbe.daljica = () => {
  const c = platno("pr-dl", { x0: 0, x1: 20, y0: 0, y1: 6, u: 24, osi: false });
  const U = 24;
  const seg = [[0.6, 3.0, "eikasia", "sence", "#FEE2E2"], [3.0, 7.8, "pistis", "stvari", "#FEF3C7"], [7.8, 12.6, "dianoia", "matematika", "#DCFCE7"], [12.6, 19.4, "noesis", "ideje, Dobro", "#E0E7FF"]];
  seg.forEach(([a, b, t, d, f]) => {
    c.d(`<rect x="${c.X(a)}" y="${c.Y(3.4)}" width="${(b - a) * U}" height="${0.6 * U}" fill="${f}" stroke="#5B6178"/>`);
    c.napis([(a + b) / 2, 3.4], t, "s-txt-b", 0, -8, "middle");
    c.napis([(a + b) / 2, 2.8], d, "s-txt-k3", 0, 14, "middle");
  });
  c.crta([7.8, 4.5], [7.8, 1.6], "s-k2");
  c.napis([4.2, 5.3], "čutni svet: mnenje (doxa)", "s-txt-k2", 0, 5, "middle");
  c.napis([13.6, 5.3], "umni svet: védenje (episteme)", "s-txt-k1", 0, 5, "middle");
  c.napis([10, 0.6], "vsak višji del je jasnejši in bolj resničen", "s-txt-k3", 0, 5, "middle");
  return c.svg("Prispodoba o daljici (VI. knjiga)");
};

risbe.druzbena_pogodba = () => {
  const c = platno("pr-dp", { x0: 0, x1: 20, y0: 0, y1: 7.4, u: 24, osi: false });
  const U = 24, X = [6.2, 11.6, 16.9];
  ["naravno stanje", "zakaj pogodba", "oblast"].forEach((t, i) => c.napis([X[i], 6.8], t, "s-txt-k1", 0, 5, "middle"));
  [[8.4, 9.3], [13.8, 14.6]].forEach(([a1, b1]) => { c.crta([a1, 6.8], [b1, 6.8], "s-k1"); c.d(`<path d="M${c.X(b1)},${c.Y(6.8)} l-7,-4 l0,8 Z" fill="#2563EB"/>`); });
  const r = [["Hobbes", "vojna vseh", "varnost", "absolutni suveren", "#FEE2E2"], ["Locke", "naravne pravice", "sodnik za spore", "omejena, upor", "#DCFCE7"], ["Rousseau", "svobodni divjak", "neenakost", "obča volja", "#E0E7FF"]];
  r.forEach(([a, n, z, o, f], i) => {
    const y = 4.9 - i * 2;
    c.d(`<rect x="${c.X(0.2)}" y="${c.Y(y + 0.8)}" width="${19.6 * U}" height="${1.6 * U}" rx="4" fill="${f}" stroke="#5B6178"/>`);
    c.napis([0.6, y], a, "s-txt-k2", 0, 5, "start");
    [n, z, o].forEach((t, j) => c.napis([X[j], y], t, "s-txt-b", 0, 5, "middle"));
  });
  return c.svg("Družbena pogodba");
};

risbe.koraki_seminarske = () => {
  const c = platno("pr-ks", { x0: 0, x1: 20, y0: -0.6, y1: 5.2, u: 24, osi: false });
  const U = 24;
  const k = [["1. tema", "iz kataloga"], ["2. problem", "vprašanje, ne opis"], ["3. viri", "knjige, članki"], ["4. načrt", "kazalo, mentor"], ["5. pisanje", "argumenti, citati"], ["6. pregled", "viri, pravopis"]];
  k.forEach(([t, d], i) => {
    const x = 0.3 + (i % 3) * 6.6, y = i < 3 ? 3.2 : 0.6;
    c.d(`<rect x="${c.X(x)}" y="${c.Y(y + 1.4)}" width="${5.6 * U}" height="${1.4 * U}" rx="4" fill="${i === 1 ? "#FEF3C7" : "#E0E7FF"}" stroke="#5B6178"/>`);
    c.napis([x + 2.8, y + 0.7], t, "s-txt-b", 0, -1, "middle"); c.napis([x + 2.8, y + 0.7], d, "s-txt-k3", 0, 13, "middle");
    if (i % 3 < 2) { c.crta([x + 5.65, y + 0.7], [x + 6.55, y + 0.7], "s-k1"); c.d(`<path d="M${c.X(x + 6.55)},${c.Y(y + 0.7)} l-8,-4 l0,8 Z" fill="#2563EB"/>`); }
  });
  c.crta([16.8, 3.15], [3.1, 2.05], "s-k1"); c.d(`<path d="M${c.X(3.1)},${c.Y(2.05)} l7,-6 l1,8 Z" fill="#2563EB"/>`);
  c.napis([10, -0.15], "uvod · jedro · sklep · literatura; vsak citat z virom", "s-txt-k1", 0, 5, "middle");
  return c.svg("Koraki seminarske naloge");
};

risbe.veljavnost_resnicnost = () => {
  const c = platno("pr-vr", { x0: 0, x1: 20, y0: 0, y1: 7.6, u: 24, osi: false });
  const U = 24;
  c.napis([10.6, 7.1], "premise resnične", "s-txt-k1", 0, 5, "middle");
  c.napis([16.4, 7.1], "premisa neresnična", "s-txt-k1", 0, 5, "middle");
  c.napis([3.7, 5.1], "veljavna oblika", "s-txt-k1", 0, 5, "middle");
  c.napis([3.7, 2.1], "neveljavna oblika", "s-txt-k1", 0, 5, "middle");
  const cel = [[7.7, 3.9, "#DCFCE7", "trden argument", "sklep nujno resničen"], [13.5, 3.9, "#FEF3C7", "veljaven, ne trden", "sklep morda napačen"], [7.7, 0.9, "#FEE2E2", "neveljaven", "sklep ne sledi"], [13.5, 0.9, "#FEE2E2", "neveljaven", "nič ne dokaže"]];
  cel.forEach(([x, y, f, t, d]) => {
    c.d(`<rect x="${c.X(x)}" y="${c.Y(y + 2.4)}" width="${5.8 * U}" height="${2.4 * U}" rx="4" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x + 2.9, y + 1.2], t, "s-txt-b", 0, -1, "middle"); c.napis([x + 2.9, y + 1.2], d, "s-txt-k3", 0, 13, "middle");
  });
  c.napis([0.3, 0.3], "veljavnost = oblika", "s-txt-k3", 0, 5, "start");
  c.napis([0.3, 0.3], "resničnost = vsebina", "s-txt-k3", 0, -10, "start");
  return c.svg("Veljavnost in resničnost argumenta");
};

risbe.tri_etike = () => {
  const c = platno("pr-te", { x0: 0, x1: 20, y0: 0, y1: 7.2, u: 24, osi: false });
  const U = 24;
  c.d(`<rect x="${c.X(7.4)}" y="${c.Y(4.4)}" width="${5.2 * U}" height="${1.6 * U}" rx="6" fill="#F3F4F6" stroke="#5B6178"/>`);
  c.napis([10, 3.6], "dejanje", "s-txt-b", 0, 5, "middle");
  const b = [[0.2, 5.2, "#E0E7FF", "Kant: namen", "dolžnost, imperativ", [6.4, 5.6], [7.6, 4.4]], [13.6, 5.2, "#DCFCE7", "utilitarizem", "posledice, korist", [13.6, 5.6], [12.4, 4.4]], [6.9, 0.2, "#FEF3C7", "Aristotel: značaj", "vrline, navada", [10, 2.0], [10, 2.8]]];
  b.forEach(([x, y, f, t, d, a1, a2]) => {
    c.d(`<rect x="${c.X(x)}" y="${c.Y(y + 1.8)}" width="${6.2 * U}" height="${1.8 * U}" rx="4" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x + 3.1, y + 0.9], t, "s-txt-b", 0, -1, "middle"); c.napis([x + 3.1, y + 0.9], d, "s-txt-k3", 0, 13, "middle");
    c.crta(a1, a2, "s-k1");
  });
  return c.svg("Kaj presojajo tri etike");
};

risbe.vednost_jtb = () => {
  const c = platno("pr-jtb", { x0: 0, x1: 20, y0: 0, y1: 8.2, u: 24, osi: false });
  const U = 24, r = 2.6;
  const k = [[8.4, 5.0, "#2563EB", "prepričanje", 5.6, 7.3], [11.6, 5.0, "#22C55E", "resnično", 14.4, 7.3], [10, 2.5, "#F59E0B", "upravičeno", 10, 0.6]];
  k.forEach(([x, y, f]) => c.d(`<circle cx="${c.X(x)}" cy="${c.Y(y)}" r="${r * U}" fill="${f}" fill-opacity="0.18" stroke="${f}" stroke-width="1.5"/>`));
  k.forEach(([x, y, f, t, lx, ly]) => c.napis([lx, ly], t, "s-txt-b", 0, 5, "middle"));
  c.napis([10, 4.2], "vednost", "s-txt-k2", 0, 5, "middle");
  c.napis([10, 5.9], "srečno ugibanje", "s-txt-k3", 0, 5, "middle");
  c.napis([17.2, 3.4], "Platon, Theaitetos", "s-txt-k1", 0, 0, "middle");
  c.napis([17.2, 3.4], "Gettier: vsi trije", "s-txt-k1", 0, 15, "middle");
  c.napis([17.2, 3.4], "pogoji ne zadoščajo", "s-txt-k1", 0, 30, "middle");
  return c.svg("Vednost kot upravičeno resnično prepričanje");
};

risbe.svobodna_volja = () => {
  const c = platno("pr-sv2", { x0: 0, x1: 20, y0: 0, y1: 6.4, u: 24, osi: false });
  const U = 24;
  const b = [[0.3, "#FEE2E2", "trdi determinizem", "vse je določeno,", "svobode ni (Spinoza)"], [6.9, "#FEF3C7", "kompatibilizem", "vse je določeno,", "a svoboda je (Hume)"], [13.5, "#DCFCE7", "libertarizem", "ni vse določeno,", "svoboda je (Sartre)"]];
  b.forEach(([x, f, t, d1, d2]) => {
    c.d(`<rect x="${c.X(x)}" y="${c.Y(5.6)}" width="${6.2 * U}" height="${2.6 * U}" rx="5" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x + 3.1, 4.9], t, "s-txt-b", 0, 5, "middle");
    c.napis([x + 3.1, 3.9], d1, "s-txt-k3", 0, 5, "middle"); c.napis([x + 3.1, 3.9], d2, "s-txt-k3", 0, 19, "middle");
  });
  c.crta([0.6, 1.6], [19.4, 1.6], "s-k1");
  c.d(`<path d="M${c.X(19.4)},${c.Y(1.6)} l-9,-5 l0,10 Z" fill="#2563EB"/>`);
  c.napis([0.6, 1.6], "determinizem drži", "s-txt-k1", 0, 18, "start");
  c.napis([19.4, 1.6], "svobodna volja", "s-txt-k1", 0, 18, "end");
  return c.svg("Svobodna volja in determinizem");
};

risbe.casovni_trak_19 = () => {
  const c = platno("pr-ct19", { x0: 0, x1: 20, y0: -3.4, y1: 4.6, u: 24, osi: false });
  const sx = (l) => 0.6 + (l - 1770) / 150 * 18.8;
  const d = [[1776, "neodvisnost ZDA", 1], [1789, "franc. revolucija", -1], [1804, "Napoleon cesar", 2], [1815, "dunajski kongres", -2], [1848, "pomlad narodov", 1], [1861, "Italija", -1], [1867, "dualizem", 3], [1871, "Nemčija", -2], [1878, "berlinski kongres", 2], [1885, "delitev Afrike", -1], [1914, "1. sv. vojna", 1]];
  c.crta([0.3, 0], [19.7, 0], "s-k1");
  d.forEach(([l, t, s]) => {
    const x = sx(l), y = s * 1.15;
    c.crta([x, 0], [x, y], "s-pom");
    c.tocka([x, 0]);
    const an = l === 1776 ? "start" : l === 1914 ? "end" : "middle", dx = l === 1776 ? -6 : l === 1914 ? 6 : 0;
    c.napis([x, y], `${l}`, "s-txt-k2", dx, s > 0 ? -16 : 12, an);
    c.napis([x, y], t, "s-txt-b", dx, s > 0 ? -3 : 25, an);
  });
  return c.svg("Časovni trak 1776–1914");
};

risbe.bloki_hladna_vojna = () => {
  const c = platno("pr-bhv", { x0: 0, x1: 20, y0: 0, y1: 6.4, u: 24, osi: false });
  const U = 24;
  const b = [[0.3, "#E0E7FF", "zahodni blok", ["ZDA", "NATO 1949", "Marshallov načrt", "kapitalizem"]], [7.0, "#FEF3C7", "neuvrščeni", ["Jugoslavija, Indija,", "Egipt", "Beograd 1961", "ne bloki"]], [13.7, "#FEE2E2", "vzhodni blok", ["ZSSR", "Varšavski pakt 1955", "SEV 1949", "komunizem"]]];
  b.forEach(([x, f, t, v]) => {
    c.d(`<rect x="${c.X(x)}" y="${c.Y(6.0)}" width="${6.0 * U}" height="${4.8 * U}" rx="5" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x + 3, 5.4], t, "s-txt-b", 0, 5, "middle");
    v.forEach((r, i) => c.napis([x + 3, 4.4 - i * 0.8], r, "s-txt-k3", 0, 5, "middle"));
  });
  c.napis([10, 0.55], "železna zavesa · berlinski zid 1961–1989 · kubanska kriza 1962", "s-txt-k2", 0, 5, "middle");
  return c.svg("Blokovska delitev v hladni vojni");
};

risbe.fevdalna_piramida = () => {
  const c = platno("pr-fp", { x0: 0, x1: 20, y0: 0, y1: 7.2, u: 24, osi: false });
  const r = [[6.6, 5.4, "#E0E7FF", "vladar (kralj, cesar)"], [5.2, 7.2, "#DBEAFE", "visoko plemstvo, škofje"], [3.8, 9.0, "#FEF3C7", "nižje plemstvo, vitezi"], [2.4, 10.8, "#FEE2E2", "podložniki (kmetje)"]];
  r.forEach(([y, w, f, t]) => {
    const h = 1.2, x = 7.2 - w / 2;
    c.d(`<rect x="${c.X(x)}" y="${c.Y(y)}" width="${w * 24}" height="${h * 24}" rx="4" fill="${f}" stroke="#5B6178"/>`);
    c.napis([7.2, y - 0.5], t, "s-txt-k3", 0, 5, "middle");
  });
  c.d(`<line class="s-k1" x1="${c.X(13.0)}" y1="${c.Y(6.2)}" x2="${c.X(13.0)}" y2="${c.Y(2.8)}" marker-end="url(#pr-fp-p)"/>`);
  c.napis([14.3, 5.6], "↓ fevd (zemlja)", "s-txt-k1", 0, 5, "start");
    c.d(`<line class="s-k2" x1="${c.X(13.8)}" y1="${c.Y(2.8)}" x2="${c.X(13.8)}" y2="${c.Y(6.2)}" marker-end="url(#pr-fp-p)"/>`);
  c.napis([14.3, 4.4], "↑ zvestoba,", "s-txt-k2", 0, 5, "start");
  c.napis([14.3, 3.7], "  vojaška služba", "s-txt-k2", 0, 5, "start");
  c.napis([10, 0.55], "senior da fevd → vazal prisego · kmet: tlaka, dajatve, desetina", "s-txt-k4", 0, 5, "middle");
  return c.svg("Fevdalna družba");
};

risbe.rimske_province_slo = () => {
  const c = platno("pr-rps", { x0: 0, x1: 20, y0: 0, y1: 7.4, u: 24, osi: false });
  const U = 24;
  const b = [[0.3, 6.2, "#E0E7FF", "Italija (X. regija)"], [6.7, 6.2, "#FEF3C7", "Norik"], [13.1, 6.6, "#DCFCE7", "Panonija"]];
  b.forEach(([x, w, f, t]) => {
    c.d(`<rect x="${c.X(x)}" y="${c.Y(6.9)}" width="${w * U}" height="${5.6 * U}" rx="5" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x + w / 2, 6.25], t, "s-txt-b", 0, 5, "middle");
  });
  const m = [[2.2, 2.2, "Akvileja"], [4.6, 4.2, "Emona"], [9.4, 3.6, "Celeja"], [15.6, 4.6, "Poetovio"], [17.4, 2.4, "Neviodunum"]];
  const pot = [[2.2, 2.2], [4.6, 4.2], [9.4, 3.6], [15.6, 4.6], [18.8, 5.6]];
  c.d(`<polyline points="${pot.map(([x, y]) => c.X(x) + "," + c.Y(y)).join(" ")}" fill="none" stroke="#B45309" stroke-width="2" stroke-dasharray="6 4" marker-end="url(#pr-rps-p)"/>`);
  m.forEach(([x, y, t]) => { c.tocka([x, y]); c.napis([x, y], t, "s-txt-k3", 0, -8, "middle"); });
  c.napis([10, 0.55], "Jantarna pot: Akvileja → Emona → Celeja → Poetovio → Baltik", "s-txt-k4", 0, 5, "middle");
  return c.svg("Rimske upravne enote na Slovenskem");
};

risbe.trzno_ravnovesje = () => {
  const c = platno("pr-trr", { x0: -2.4, x1: 15, y0: -0.8, y1: 10, u: 20, osi: false });
  c.d(`<line class="s-os" x1="${c.X(0)}" y1="${c.Y(0)}" x2="${c.X(10.4)}" y2="${c.Y(0)}" marker-end="url(#pr-trr-p)"/>`);
  c.d(`<line class="s-os" x1="${c.X(0)}" y1="${c.Y(0)}" x2="${c.X(0)}" y2="${c.Y(9.8)}" marker-end="url(#pr-trr-p)"/>`);
  c.napis([10.4, 0], "Q", "s-os-txt", 0, 16, "end");
  c.napis([0, 9.8], "P", "s-os-txt", -8, 8, "end");
  c.crta([1, 9], [9, 1], "s-k2"); c.napis([9, 1], "D", "s-txt-k2", 8, 4, "start");
  c.crta([1, 1], [9, 9], "s-k1"); c.napis([9, 9], "S", "s-txt-k1", 8, 4, "start");
  c.crta([0, 5], [5, 5]); c.crta([5, 0], [5, 5]);
  c.tocka([5, 5]); c.napis([5, 5], "E", "s-txt-b", 0, -10, "middle");
  c.napis([0, 5], "P*", "s-txt-b", -6, 5, "end"); c.napis([5, 0], "Q*", "s-txt-b", 0, 16, "middle");
  c.crta([0, 3], [9.2, 3], "s-k4"); c.napis([0, 3], "P max", "s-txt-k4", -6, 5, "end");
  c.tocka([3, 3]); c.tocka([7, 3]);
  c.crta([3, 3], [3, 0]); c.crta([7, 3], [7, 0]);
  c.d(`<line class="s-k3" x1="${c.X(3)}" y1="${c.Y(2.3)}" x2="${c.X(7)}" y2="${c.Y(2.3)}" marker-start="url(#pr-trr-p)" marker-end="url(#pr-trr-p)"/>`);
  c.napis([5, 1.3], "primanjkljaj", "s-txt-k3", 0, 5, "middle");
  c.napis([3, 0], "Q<tspan baseline-shift=\"sub\" font-size=\"75%\">S</tspan>", "s-txt-muted", 0, 16, "middle"); c.napis([7, 0], "Q<tspan baseline-shift=\"sub\" font-size=\"75%\">D</tspan>", "s-txt-muted", 0, 16, "middle");
  c.napis([10.6, 8], "D = S → E", "s-txt-b", 0, 0, "start");
  c.napis([10.6, 6.8], "P nad P*:", "s-txt-k1", 0, 0, "start");
  c.napis([10.6, 6.0], "presežek", "s-txt-k1", 0, 0, "start");
  c.napis([10.6, 4.8], "P pod P*:", "s-txt-k4", 0, 0, "start");
  c.napis([10.6, 4.0], "primanjkljaj", "s-txt-k4", 0, 0, "start");
  return c.svg("Tržno ravnovesje in najvišja cena");
};

risbe.miselni_vzorec_env = () => {
  const c = platno("pr-mve", { x0: 0, x1: 20, y0: 0, y1: 7.6, u: 24, osi: false });
  const U = 24, S = [10, 3.9];
  const v = [[3.2, 6.6, "reduce waste", "s-txt-k1"], [16.8, 6.6, "renewable energy", "s-txt-k2"], [2.6, 3.9, "recycle", "s-txt-k3"], [17.4, 3.9, "climate change", "s-txt-k4"], [3.2, 1.2, "carbon footprint", "s-txt-k2"], [16.8, 1.2, "sustainable", "s-txt-k1"], [10, 7.1, "pollution", "s-txt-k3"], [10, 0.6, "endangered species", "s-txt-k4"]];
  v.forEach(([x, y]) => c.crta(S, [x, y]));
  v.forEach(([x, y, t, k]) => {
    const w = t.length * 0.36 + 0.8;
    c.d(`<rect x="${c.X(x - w / 2)}" y="${c.Y(y + 0.42)}" width="${w * U}" height="${0.84 * U}" rx="9" fill="#FFFFFF" stroke="#C9CCD6"/>`);
    c.napis([x, y], t, k, 0, 5, "middle");
  });
  c.d(`<rect x="${c.X(7.6)}" y="${c.Y(4.5)}" width="${4.8 * U}" height="${1.2 * U}" rx="12" fill="#E0E7FF" stroke="#5B6178"/>`);
  c.napis(S, "environment", "s-txt-b", 0, 5, "middle");
  return c.svg("Miselni vzorec besedišča: okolje");
};

risbe.zgradba_besede = () => {
  const c = platno("pr-zb", { x0: 0, x1: 20, y0: 0, y1: 6.4, u: 24, osi: false });
  const U = 24;
  const d = [[1.6, 3.0, "#FEE2E2", "un", "predpona", "pomen (ne-)", "s-txt-k2"], [5.4, 4.8, "#E0E7FF", "comfort", "koren", "osnovni pomen", "s-txt-k1"], [11.4, 3.4, "#FEF3C7", "able", "pripona", "besedna vrsta", "s-txt-k4"]];
  d.forEach(([x, w, f, t, a, b, k]) => {
    c.d(`<rect x="${c.X(x)}" y="${c.Y(5.8)}" width="${w * U}" height="${1.6 * U}" rx="6" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x + w / 2, 5.0], t, "s-txt-b", 0, 5, "middle");
    c.napis([x + w / 2, 3.6], a, k, 0, 5, "middle");
    c.napis([x + w / 2, 2.9], b, "s-txt-muted", 0, 5, "middle");
  });
  c.napis([5.0, 5.0], "+", "s-txt-b", 0, 5, "middle"); c.napis([10.8, 5.0], "+", "s-txt-b", 0, 5, "middle");
  c.napis([15.2, 5.0], "= uncomfortable", "s-txt-b", 0, 5, "start");
  c.napis([10, 1.4], "comfort (sam.) · comfortable (prid.) · comfortably (prisl.) · discomfort (sam.)", "s-txt-k3", 0, 5, "middle");
  c.napis([10, 0.5], "besedna družina: isti koren, različne pripone", "s-txt-muted", 0, 5, "middle");
  return c.svg("Zgradba besede: predpona, koren, pripona");
};

risbe.tfng_odlocitev = () => {
  const c = platno("pr-tfng", { x0: 0, x1: 20, y0: 0, y1: 6.6, u: 24, osi: false });
  const U = 24;
  const box = (x, y, w, f, t, k) => {
    c.d(`<rect x="${c.X(x - w / 2)}" y="${c.Y(y + 0.55)}" width="${w * U}" height="${1.1 * U}" rx="6" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x, y], t, k, 0, 5, "middle");
  };
  const pus = (a, b) => c.d(`<line class="s-pom" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-tfng-p)"/>`);
  box(10, 5.8, 9.0, "#F1F5F9", "trditev: podčrtaj ključne besede", "s-txt-b");
  box(10, 3.9, 9.0, "#F1F5F9", "poišči mesto v besedilu", "s-txt-b");
  pus([10, 5.2], [10, 4.5]);
  [[3.4, "#DCFCE7", "isto (parafraza)", "T", "s-txt-k3"], [10, "#FEE2E2", "nasprotno", "F", "s-txt-k2"], [16.6, "#FEF3C7", "ni podatka", "NG", "s-txt-k4"]].forEach(([x, f, t, o, k]) => {
    pus([10, 3.3], [x, 2.2]);
    box(x, 1.6, 5.4, f, t + " → " + o, k);
  });
  c.napis([10, 0.35], "NG: ne sklepaj iz lastnega znanja", "s-txt-muted", 0, 5, "middle");
  return c.svg("True, false ali not given");
};

risbe.at_on_in = () => {
  const c = platno("pr-aoi", { x0: 0, x1: 20, y0: 0, y1: 6.4, u: 24, osi: false });
  const U = 24;
  const r = [[5.0, 3.0, "#FEE2E2", "AT", "ura, točka: at 5, at noon", "at the station, at home"], [3.4, 5.6, "#FEF3C7", "ON", "dan, datum: on Monday, on 3 May", "on the wall, on the bus"], [1.8, 8.2, "#E0E7FF", "IN", "mesec, leto, del dneva: in May, in 2025", "in the box, in London"]];
  r.forEach(([y, w, f, t, a, b]) => {
    const x = 4.6 - w / 2;
    c.d(`<rect x="${c.X(x)}" y="${c.Y(y)}" width="${w * U}" height="${1.4 * U}" rx="4" fill="${f}" stroke="#5B6178"/>`);
    c.napis([4.6, y - 0.7], t, "s-txt-b", 0, 5, "middle");
    c.napis([9.2, y - 0.4], a, "s-txt-k1", 0, 5, "start");
    c.napis([9.2, y - 1.05], b, "s-txt-k3", 0, 5, "start");
  });
  c.napis([4.6, 5.8], "natančno", "s-txt-muted", 0, 5, "middle");
  c.napis([4.6, 0.0], "široko", "s-txt-muted", 0, 5, "middle");
  c.napis([9.2, 5.8], "čas", "s-txt-k1", 0, 5, "start"); c.napis([11.0, 5.8], "kraj", "s-txt-k3", 0, 5, "start");
  return c.svg("Predlogi at, on, in");
};

risbe.zgradba_eseja_en = () => {
  const c = platno("pr-zee", { x0: 0, x1: 20, y0: 0, y1: 8.0, u: 24, osi: false });
  const U = 24;
  const r = [[7.8, "#E0E7FF", "Introduction", "uvod + teza", "In my opinion, …"], [6.3, "#F1F5F9", "Body 1", "topic sentence + primer", "Firstly, …"], [4.8, "#F1F5F9", "Body 2", "topic sentence + primer", "Moreover, …"], [3.3, "#FEF3C7", "Body 3", "protiargument", "Admittedly, … However, …"], [1.8, "#DCFCE7", "Conclusion", "povzetek, brez novih idej", "All things considered, …"]];
  r.forEach(([y, f, t, a, b]) => {
    c.d(`<rect x="${c.X(0.3)}" y="${c.Y(y)}" width="${19.4 * U}" height="${1.25 * U}" rx="5" fill="${f}" stroke="#5B6178"/>`);
    c.napis([0.8, y - 0.62], t, "s-txt-b", 0, 5, "start");
    c.napis([5.4, y - 0.62], a, "s-txt-k3", 0, 5, "start");
    c.napis([19.2, y - 0.62], b, "s-txt-k1", 0, 5, "end");
  });
  c.napis([10, 0.15], "OR 220–250 besed · VR esej o delu 250–300 besed", "s-txt-muted", 0, 2, "middle");
  return c.svg("Zgradba eseja v angleščini");
};

risbe.casovni_trak_casi = () => {
  const c = platno("pr-ctc", { x0: 0, x1: 20, y0: 0, y1: 7.2, u: 24, osi: false });
  const N = 12;
  c.d(`<line class="s-os" x1="${c.X(0.4)}" y1="${c.Y(1.6)}" x2="${c.X(19.6)}" y2="${c.Y(1.6)}" marker-end="url(#pr-ctc-p)"/>`);
  c.crta([N, 1.2], [N, 7.0], "s-pom");
  c.napis([N, 1.6], "NOW", "s-txt-b", 0, 18, "middle");
  c.napis([1.4, 1.6], "past", "s-txt-muted", 0, 18, "middle"); c.napis([18.0, 1.6], "future", "s-txt-muted", 0, 18, "middle");
  c.tocka([3.4, 1.6], "s-tocka"); c.tocka([7.0, 1.6], "s-tocka");
  c.crta([3.4, 1.6], [3.4, 4.7], "s-k4"); c.napis([3.4, 5.6], "past perfect", "s-txt-k4", 0, -6, "middle");
  c.napis([3.4, 5.6], "had left", "s-txt-muted", 0, 12, "middle");
  c.crta([7.0, 1.6], [7.0, 3.1], "s-k2"); c.napis([7.0, 4.0], "past simple", "s-txt-k2", 0, -6, "middle");
  c.napis([7.0, 4.0], "arrived", "s-txt-muted", 0, 12, "middle");
  c.d(`<path class="s-k1" d="M${c.X(8.6)},${c.Y(1.6)} Q${c.X(10.3)},${c.Y(3.4)} ${c.X(N)},${c.Y(1.6)}" fill="none"/>`);
  c.napis([10.0, 3.2], "present perfect", "s-txt-k1", 0, -4, "middle");
  c.napis([10.0, 3.2], "have lived (since)", "s-txt-muted", 0, 12, "middle");
  c.tocka([16.6, 1.6], "s-tocka");
  c.d(`<path class="s-k3" d="M${c.X(13.0)},${c.Y(1.6)} Q${c.X(14.8)},${c.Y(3.2)} ${c.X(16.6)},${c.Y(1.6)}" fill="none"/>`);
  c.napis([16.6, 4.4], "future perfect", "s-txt-k3", 0, -6, "middle");
  c.napis([16.6, 4.4], "by 2030 will have …", "s-txt-muted", 0, 12, "middle");
  return c.svg("Glagolski časi na časovnem traku");
};

risbe.delezi_izpita_ang = () => {
  const c = platno("pr-dia", { x0: 0, x1: 20, y0: 0, y1: 4.4, u: 24, osi: false });
  const U = 24, k = 19.4 / 100;
  const d = [[20, "#E0E7FF", "1A", "branje"], [15, "#DBEAFE", "1B", "raba jezika"], [15, "#DCFCE7", "2", "slušno"], [10, "#FEF3C7", "3A", "krajši"], [20, "#FDE68A", "3B", "daljši"], [20, "#FEE2E2", "ustni", "izpit"]];
  let x = 0.3;
  d.forEach(([p, f, t, o]) => {
    const w = p * k;
    c.d(`<rect x="${c.X(x)}" y="${c.Y(3.8)}" width="${w * U}" height="${1.8 * U}" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x + w / 2, 3.2], t, "s-txt-b", 0, 5, "middle");
    c.napis([x + w / 2, 2.45], p + " %", "s-txt-k1", 0, 5, "middle");
    c.napis([x + w / 2, 1.3], o, "s-txt-muted", 0, 5, "middle");
    x += w;
  });
  c.napis([10, 0.35], "pisni del 80 % · ustni del 20 %", "s-txt-k3", 0, 5, "middle");
  return c.svg("Deleži delov izpita iz angleščine");
};

risbe.register_pisma = () => {
  const c = platno("pr-rp", { x0: 0, x1: 20, y0: 0, y1: 6.6, u: 24, osi: false });
  const U = 24;
  c.d(`<rect x="${c.X(0.3)}" y="${c.Y(6.3)}" width="${11.2 * U}" height="${6.0 * U}" rx="6" fill="#E0E7FF" stroke="#5B6178"/>`);
  c.d(`<rect x="${c.X(11.9)}" y="${c.Y(6.3)}" width="${7.8 * U}" height="${6.0 * U}" rx="6" fill="#FEF3C7" stroke="#5B6178"/>`);
  c.napis([5.9, 5.6], "formalno", "s-txt-b", 0, 5, "middle"); c.napis([15.8, 5.6], "neformalno", "s-txt-b", 0, 5, "middle");
  const L = [["Dear Sir or Madam, / Dear Mr Lee,", "Hi Tom, / Dear Kate,"], ["I am writing to …", "Thanks for your email!"], ["do not, I would like", "don't, I'd love to"], ["I look forward to hearing from you.", "Can't wait to see you!"], ["Yours faithfully / sincerely,", "Best wishes, / Love,"]];
  L.forEach(([a, b], i) => {
    c.napis([0.8, 4.6 - i * 0.9], a, "s-txt-k1", 0, 5, "start");
    c.napis([12.4, 4.6 - i * 0.9], b, "s-txt-k4", 0, 5, "start");
  });
  return c.svg("Formalno in neformalno pismo");
};

risbe.lestvica_gotovosti = () => {
  const c = platno("pr-lg", { x0: 0, x1: 20, y0: 0, y1: 5.6, u: 24, osi: false });
  const U = 24;
  c.d(`<defs><linearGradient id="pr-lg-g" x1="0" x2="1"><stop offset="0" stop-color="#FEE2E2"/><stop offset="0.5" stop-color="#FEF3C7"/><stop offset="1" stop-color="#DCFCE7"/></linearGradient></defs>`);
  c.d(`<rect x="${c.X(0.6)}" y="${c.Y(4.6)}" width="${18.8 * U}" height="${1.0 * U}" rx="6" fill="url(#pr-lg-g)" stroke="#5B6178"/>`);
  c.napis([0.6, 4.6], "0 %", "s-txt-muted", 0, -6, "start"); c.napis([19.4, 4.6], "100 %", "s-txt-muted", 0, -6, "end");
  const t = [[1.8, "can't", "s-txt-k2"], [6.8, "might / may / could", "s-txt-k4"], [13.0, "should", "s-txt-k3"], [18.2, "must", "s-txt-k1"]];
  t.forEach(([x, w, k]) => { c.tocka([x, 4.1]); c.napis([x, 3.0], w, k, 0, 8, "middle"); });
  c.napis([10, 1.7], "sedanjost: must be · preteklost: must have been", "s-txt-b", 0, 5, "middle");
  c.napis([10, 0.7], "He can't have seen us. · She might have missed the bus.", "s-txt-muted", 0, 5, "middle");
  return c.svg("Lestvica gotovosti modalnih glagolov");
};

risbe.veznik_predlog = () => {
  const c = platno("pr-vp", { x0: 0, x1: 20, y0: 0, y1: 6.2, u: 24, osi: false });
  const U = 24;
  const r = [[5.9, "#E0E7FF", "vzrok", "because + stavek", "because of + samostalnik"], [4.4, "#FEF3C7", "dopustnost", "although + stavek", "despite / in spite of + -ing, sam."], [2.9, "#DCFCE7", "namen", "so that + stavek", "to / in order to + glagol"], [1.4, "#FEE2E2", "čas", "while + stavek", "during + samostalnik"]];
  c.napis([6.6, 6.0], "veznik", "s-txt-k1", 0, 5, "middle"); c.napis([14.6, 6.0], "predlog / nedoločnik", "s-txt-k4", 0, 5, "middle");
  r.forEach(([y, f, t, a, b]) => {
    c.d(`<rect x="${c.X(0.3)}" y="${c.Y(y - 0.2)}" width="${19.4 * U}" height="${1.2 * U}" rx="5" fill="${f}" stroke="#5B6178"/>`);
    c.napis([0.7, y - 0.8], t, "s-txt-b", 0, 5, "start");
    c.napis([6.6, y - 0.8], a, "s-txt-k1", 0, 5, "middle");
    c.napis([14.6, y - 0.8], b, "s-txt-k4", 0, 5, "middle");
  });
  return c.svg("Veznik ali predlog");
};

risbe.deli_slike = () => {
  const c = platno("pr-ds", { x0: 0, x1: 20, y0: 0, y1: 7.0, u: 24, osi: false });
  const U = 24;
  c.d(`<rect x="${c.X(0.5)}" y="${c.Y(6.8)}" width="${12 * U}" height="${6.6 * U}" rx="4" fill="#F8FAFC" stroke="#5B6178" stroke-width="2"/>`);
  c.crta([4.5, 6.8], [4.5, 0.2]); c.crta([8.5, 6.8], [8.5, 0.2]);
  c.crta([0.5, 4.6], [12.5, 4.6]); c.crta([0.5, 2.4], [12.5, 2.4]);
  c.napis([6.5, 5.7], "in the background", "s-txt-k1", 0, 5, "middle");
  c.napis([6.5, 3.5], "in the middle", "s-txt-k3", 0, 5, "middle");
  c.napis([6.5, 1.3], "in the foreground", "s-txt-k2", 0, 5, "middle");
  c.napis([2.5, 3.5], "on the left", "s-txt-k4", 0, 5, "middle");
  c.napis([10.5, 3.5], "on the right", "s-txt-k4", 0, 5, "middle");
  const v = ["1 kraj", "The picture shows …", "2 ljudje, dejanja", "They are -ing …", "3 ugibanje", "might, seem, look as if", "4 tema in mnenje", "In my opinion …"];
  v.forEach((t, i) => c.napis([13.2, 6.4 - i * 0.8], t, i % 2 ? "s-txt-muted" : "s-txt-b", 0, 5, "start"));
  return c.svg("Deli slike in vrstni red opisa");
};

risbe.vrste_esejev = () => {
  const c = platno("pr-ve", { x0: 0, x1: 20, y0: 0, y1: 5.6, u: 24, osi: false });
  const U = 24, Z = "#DCFCE7", P = "#FEE2E2", N = "#E0E7FF";
  const r = [[5.3, "enostranski", [[N, "uvod"], [Z, "za"], [Z, "za"], [Z, "za"], [N, "zaklj."]], "I fully agree"], [3.8, "uravnotežen", [[N, "uvod"], [Z, "za"], [P, "proti"], [Z, "mnenje"], [N, "zaklj."]], "On balance"], [2.3, "nestrinjanje", [[N, "uvod"], [P, "proti"], [P, "proti"], [Z, "priznanje"], [N, "zaklj."]], "I disagree"]];
  r.forEach(([y, t, d, f]) => {
    c.napis([0.3, y - 0.6], t, "s-txt-b", 0, 5, "start");
    d.forEach(([b, o], i) => {
      const x = 3.9 + i * 2.5;
      c.d(`<rect x="${c.X(x)}" y="${c.Y(y)}" width="${2.4 * U}" height="${1.2 * U}" rx="4" fill="${b}" stroke="#5B6178"/>`);
      c.napis([x + 1.2, y - 0.6], o, "s-txt-k3", 0, 5, "middle");
    });
    c.napis([16.6, y - 0.6], f, "s-txt-k1", 0, 5, "start");
  });
  c.napis([10, 0.25], "vsak odstavek: argument + razlaga + primer", "s-txt-muted", 0, 5, "middle");
  return c.svg("Tri vrste esejev po odstavkih");
};

risbe.pogojniki_mreza = () => {
  const c = platno("pr-pm", { x0: 0, x1: 20, y0: 0, y1: 6.4, u: 24, osi: false });
  const U = 24, x0 = 3.6, w = 5.4;
  ["preteklost", "sedanjost", "prihodnost"].forEach((t, i) => c.napis([x0 + w * i + w / 2, 6.0], t, "s-txt-b", 0, 5, "middle"));
  c.napis([0.3, 4.3], "resnično", "s-txt-b", 0, 5, "start"); c.napis([0.3, 1.9], "neresnično", "s-txt-b", 0, 5, "start");
  const cel = [[0, 1, "#F1F5F9", "if + past, past", "(navada v preteklosti)"], [1, 1, "#DCFCE7", "0: if + present,", "present"], [2, 1, "#DCFCE7", "1: if + present,", "will + V"], [0, 0, "#FEE2E2", "3: if + had V3,", "would have V3"], [1, 0, "#FEF3C7", "2: if + past,", "would + V"], [2, 0, "#FEF3C7", "2: If I won …,", "I would …"]];
  cel.forEach(([i, j, f, a, b]) => {
    const x = x0 + w * i, y = j ? 5.4 : 3.0;
    c.d(`<rect x="${c.X(x)}" y="${c.Y(y)}" width="${w * U}" height="${2.2 * U}" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x + w / 2, y - 0.85], a, "s-txt-k1", 0, 5, "middle");
    c.napis([x + w / 2, y - 1.55], b, "s-txt-k1", 0, 5, "middle");
  });
  c.napis([10, 0.25], "mešani: had V3 (preteklost) → would + V (zdaj)", "s-txt-k4", 0, 5, "middle");
  return c.svg("Pogojniki po času in resničnosti");
};

risbe.osascomp = () => {
  const c = platno("pr-osa", { x0: 0, x1: 20, y0: 0, y1: 4.6, u: 24, osi: false });
  const U = 24, w = 2.35;
  const d = [["mnenje", "lovely", "#FEE2E2"], ["velikost", "small", "#FEF3C7"], ["starost", "old", "#FDE68A"], ["oblika", "round", "#DCFCE7"], ["barva", "red", "#D1FAE5"], ["izvor", "Italian", "#DBEAFE"], ["snov", "wooden", "#E0E7FF"], ["", "table", "#F1F5F9"]];
  d.forEach(([a, b, f], i) => {
    const x = 0.3 + i * (w + 0.1);
    c.d(`<rect x="${c.X(x)}" y="${c.Y(3.6)}" width="${w * U}" height="${1.6 * U}" rx="5" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x + w / 2, 2.8], b, i === 7 ? "s-txt-b" : "s-txt-k1", 0, 5, "middle");
    c.napis([x + w / 2, 4.1], a, "s-txt-muted", 0, 5, "middle");
  });
  c.napis([10, 1.1], "a lovely small old round red Italian wooden table", "s-txt-b", 0, 5, "middle");
  c.napis([10, 0.3], "mnenje vedno prvo, snov tik pred samostalnikom", "s-txt-muted", 0, 5, "middle");
  return c.svg("Vrstni red pridevnikov");
};

risbe.inverzija = () => {
  const c = platno("pr-inv", { x0: 0, x1: 20, y0: 0, y1: 5.4, u: 24, osi: false });
  const U = 24;
  const box = (x, y, w, f, t, k) => { c.d(`<rect x="${c.X(x)}" y="${c.Y(y)}" width="${w * U}" height="${1.2 * U}" rx="5" fill="${f}" stroke="#5B6178"/>`); c.napis([x + w / 2, y - 0.6], t, k, 0, 5, "middle"); };
  c.napis([0.3, 4.4], "navadno:", "s-txt-muted", 0, 5, "start");
  box(3.6, 5.0, 2.0, "#E0E7FF", "I", "s-txt-b"); box(5.8, 5.0, 2.4, "#FEF3C7", "had", "s-txt-k4"); box(8.4, 5.0, 6.6, "#F1F5F9", "never seen such a place.", "s-txt-b");
  c.napis([0.3, 2.2], "inverzija:", "s-txt-muted", 0, 5, "start");
  box(3.6, 2.8, 2.6, "#FEE2E2", "Never", "s-txt-k2"); box(6.4, 2.8, 2.4, "#FEF3C7", "had", "s-txt-k4"); box(9.0, 2.8, 2.0, "#E0E7FF", "I", "s-txt-b"); box(11.2, 2.8, 5.6, "#F1F5F9", "seen such a place.", "s-txt-b");
  c.d(`<path class="s-k4" d="M${c.X(7.0)},${c.Y(3.8)} L${c.X(7.6)},${c.Y(2.8)}" fill="none" marker-end="url(#pr-inv-p)"/>`);
  c.napis([10, 0.6], "Never / Rarely / Not only / Hardly … + pomožni glagol + osebek", "s-txt-k3", 0, 5, "middle");
  return c.svg("Inverzija po nikalnem prislovu");
};

risbe.potek_poslusanja = () => {
  const c = platno("pr-pp", { x0: 0, x1: 20, y0: 0, y1: 4.4, u: 24, osi: false });
  const U = 24;
  const k = [["preberi", "vprašanja", "#E0E7FF"], ["napovej", "tip podatka", "#F1F5F9"], ["1. krog", "zapiši vse", "#FEF3C7"], ["2. krog", "izberi pravo", "#DCFCE7"], ["preveri", "črkovanje", "#FEE2E2"]];
  k.forEach(([a, b, f], i) => {
    const x = 0.2 + i * 4.0;
    c.d(`<rect x="${c.X(x)}" y="${c.Y(3.9)}" width="${3.5 * U}" height="${2.0 * U}" rx="6" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x + 1.75, 3.15], a, "s-txt-b", 0, 5, "middle");
    c.napis([x + 1.75, 2.4], b, "s-txt-muted", 0, 5, "middle");
    if (i < 4) c.d(`<line class="s-pom" x1="${c.X(x + 3.5)}" y1="${c.Y(2.9)}" x2="${c.X(x + 3.95)}" y2="${c.Y(2.9)}" marker-end="url(#pr-pp-p)"/>`);
  });
  c.napis([10, 0.9], "past: »Not on Monday, actually on Tuesday« → velja popravek", "s-txt-k2", 0, 5, "middle");
  c.napis([10, 0.2], "odgovor je pogosto sopomenka besede iz vprašanja", "s-txt-muted", 0, 5, "middle");
  return c.svg("Potek slušnega razumevanja");
};

risbe.pomik_casov = () => {
  const c = platno("pr-pc", { x0: 0, x1: 20, y0: 0, y1: 6.4, u: 24, osi: false });
  const U = 24;
  c.napis([4.6, 6.0], "premi govor", "s-txt-muted", 0, 5, "middle"); c.napis([15.4, 6.0], "poročani govor", "s-txt-muted", 0, 5, "middle");
  const r = [["am / is", "was"], ["am working", "was working"], ["have lost / lost", "had lost"], ["will", "would"], ["can", "could"]];
  r.forEach(([a, b], i) => {
    const y = 5.1 - i * 0.95;
    c.d(`<rect x="${c.X(1.0)}" y="${c.Y(y + 0.4)}" width="${7.2 * U}" height="${0.8 * U}" rx="5" fill="#E0E7FF" stroke="#5B6178"/>`);
    c.d(`<rect x="${c.X(11.8)}" y="${c.Y(y + 0.4)}" width="${7.2 * U}" height="${0.8 * U}" rx="5" fill="#FEF3C7" stroke="#5B6178"/>`);
    c.napis([4.6, y], a, "s-txt-k1", 0, 5, "middle"); c.napis([15.4, y], b, "s-txt-k4", 0, 5, "middle");
    c.d(`<line class="s-pom" x1="${c.X(8.4)}" y1="${c.Y(y)}" x2="${c.X(11.6)}" y2="${c.Y(y)}" marker-end="url(#pr-pc-p)"/>`);
  });
  c.napis([10, 0.2], "today → that day · tomorrow → the next day · here → there", "s-txt-k3", 0, 5, "middle");
  return c.svg("Pomik časov v poročanem govoru");
};

risbe.razsirjen_odgovor = () => {
  const c = platno("pr-ro", { x0: 0, x1: 20, y0: 0, y1: 4.2, u: 24, osi: false });
  const U = 24;
  const k = [["odgovor", "Yes, I do …", "#E0E7FF"], ["razlog", "because …", "#FEF3C7"], ["primer", "For example, …", "#DCFCE7"], ["vprašanje", "What about you?", "#FEE2E2"]];
  k.forEach(([a, b, f], i) => {
    const x = 0.2 + i * 5.0;
    c.d(`<rect x="${c.X(x)}" y="${c.Y(3.8)}" width="${4.4 * U}" height="${2.0 * U}" rx="6" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x + 2.2, 3.05], a, "s-txt-b", 0, 5, "middle");
    c.napis([x + 2.2, 2.3], b, "s-txt-k1", 0, 5, "middle");
    if (i < 3) c.d(`<line class="s-pom" x1="${c.X(x + 4.45)}" y1="${c.Y(2.8)}" x2="${c.X(x + 4.95)}" y2="${c.Y(2.8)}" marker-end="url(#pr-ro-p)"/>`);
  });
  c.napis([10, 0.9], "samo »Yes.« ali »No.« ne prinese točk", "s-txt-k2", 0, 5, "middle");
  c.napis([10, 0.2], "1 slika ali besedilo · 2 pogovor o temi · 3 besedilo", "s-txt-muted", 0, 5, "middle");
  return c.svg("Razširjen odgovor na ustnem izpitu");
};

risbe.vrzel_povezave = () => {
  const c = platno("pr-vpz", { x0: 0, x1: 20, y0: 0, y1: 5.0, u: 24, osi: false });
  const U = 24;
  const box = (x, w, f, t, k) => { c.d(`<rect x="${c.X(x)}" y="${c.Y(4.4)}" width="${w * U}" height="${1.4 * U}" rx="6" fill="${f}" stroke="#5B6178"/>`); c.napis([x + w / 2, 3.7], t, k, 0, 5, "middle"); };
  box(0.3, 5.6, "#F1F5F9", "poved pred vrzeljo", "s-txt-b");
  box(7.0, 6.0, "#FEF3C7", "VRZEL", "s-txt-k4");
  box(14.1, 5.6, "#F1F5F9", "poved za vrzeljo", "s-txt-b");
  c.d(`<path class="s-k1" d="M${c.X(9.0)},${c.Y(3.0)} Q${c.X(6.5)},${c.Y(1.8)} ${c.X(3.4)},${c.Y(2.9)}" fill="none" marker-end="url(#pr-vpz-p)"/>`);
  c.d(`<path class="s-k2" d="M${c.X(11.0)},${c.Y(3.0)} Q${c.X(13.5)},${c.Y(1.8)} ${c.X(16.6)},${c.Y(2.9)}" fill="none" marker-end="url(#pr-vpz-p)"/>`);
  c.napis([4.6, 1.5], "nazaj: this, he, such, also", "s-txt-k1", 0, 5, "middle");
  c.napis([15.4, 1.5], "naprej: however, then, but", "s-txt-k2", 0, 5, "middle");
  c.napis([10, 0.4], "prava poved se poveže v obe smeri; ena poved je odveč", "s-txt-muted", 0, 5, "middle");
  return c.svg("Gapped text: povezava nazaj in naprej");
};

risbe.besedni_red_vprasanj = () => {
  const c = platno("pr-brv", { x0: 0, x1: 20, y0: 0, y1: 6.0, u: 24, osi: false });
  const U = 24;
  const barve = { W: "#FEE2E2", A: "#FEF3C7", S: "#E0E7FF", V: "#DCFCE7", O: "#F1F5F9" };
  const r = [[5.4, "vprašanje", [["W", "Where"], ["A", "do"], ["S", "you"], ["V", "live?"]]], [3.8, "po osebku", [["W", "Who"], ["V", "called"], ["O", "you?"]]], [2.2, "posredno", [["O", "Tell me"], ["W", "where"], ["S", "you"], ["V", "live."]]]];
  r.forEach(([y, t, d]) => {
    c.napis([0.3, y - 0.6], t, "s-txt-b", 0, 5, "start");
    let x = 4.4;
    d.forEach(([k, w]) => {
      const sir = Math.max(2.2, w.length * 0.42 + 0.6);
      c.d(`<rect x="${c.X(x)}" y="${c.Y(y)}" width="${sir * U}" height="${1.2 * U}" rx="5" fill="${barve[k]}" stroke="#5B6178"/>`);
      c.napis([x + sir / 2, y - 0.6], w, "s-txt-k1", 0, 5, "middle");
      x += sir + 0.2;
    });
  });
  c.napis([16.0, 5.1], "pomožnik", "s-txt-k4", 0, 5, "start"); c.napis([16.0, 4.4], "pred osebkom", "s-txt-k4", 0, 5, "start");
  c.napis([16.0, 2.9], "brez do,", "s-txt-k2", 0, 5, "start"); c.napis([16.0, 2.2], "trdilni red", "s-txt-k2", 0, 5, "start");
  c.napis([10, 0.25], "W = vprašalnica · pomožnik · osebek · glagol", "s-txt-muted", 0, 5, "middle");
  return c.svg("Besedni red v vprašanjih");
};

risbe.satzklammer = () => {
  const c = platno("pr-skl", { x0: 0, x1: 20, y0: -0.5, y1: 6.0, u: 24, osi: false });
  const U = 24;
  const st = [[0.3, 3.6, "#F1F5F9", "1. mesto"], [4.0, 2.8, "#FEE2E2", "2. mesto"], [6.9, 8.4, "#E0E7FF", "srednje polje"], [15.4, 4.3, "#FEF3C7", "konec"]];
  st.forEach(([x, w, f, t]) => {
    c.d(`<rect x="${c.X(x)}" y="${c.Y(5.6)}" width="${w * U}" height="${4.6 * U}" rx="5" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x + w / 2, 5.0], t, "s-txt-b", 0, 5, "middle");
  });
  const r = [["Heute", "gehe", "ich ins Kino.", ""], ["Ich", "habe", "das Buch", "gelesen."], ["Morgen", "muss", "ich früh", "aufstehen."], ["", "…, weil", "ich krank", "bin."]];
  r.forEach(([a, b, m, k], i) => {
    const y = 4.0 - i * 0.85;
    c.napis([2.1, y], a, "s-txt-k3", 0, 5, "middle"); c.napis([5.4, y], b, "s-txt-k2", 0, 5, "middle");
    c.napis([11.1, y], m, "s-txt-k1", 0, 5, "middle"); c.napis([17.55, y], k, "s-txt-k4", 0, 5, "middle");
  });
  c.d(`<path class="s-k2" d="M${c.X(5.4)},${c.Y(1.0)} Q${c.X(11.4)},${c.Y(0.3)} ${c.X(17.4)},${c.Y(1.0)}" fill="none"/>`);
  c.napis([11.4, -0.15], "stavčni okvir", "s-txt-k2", 0, 5, "middle");
  return c.svg("Stavčni okvir v nemščini");
};

risbe.kompozitum = () => {
  const c = platno("pr-kmp", { x0: 0, x1: 20, y0: 0, y1: 5.0, u: 24, osi: false });
  const U = 24;
  const box = (x, w, f, a, b) => { c.d(`<rect x="${c.X(x)}" y="${c.Y(4.6)}" width="${w * U}" height="${1.8 * U}" rx="6" fill="${f}" stroke="#5B6178"/>`); c.napis([x + w / 2, 4.0], a, "s-txt-b", 0, 5, "middle"); c.napis([x + w / 2, 3.25], b, "s-txt-muted", 0, 5, "middle"); };
  box(0.3, 4.4, "#F1F5F9", "das Haus", "določilnica");
  c.napis([5.2, 3.7], "+", "s-txt-b", 0, 5, "middle");
  box(5.8, 4.4, "#FEE2E2", "die Tür", "osnova → spol");
  c.napis([10.7, 3.7], "=", "s-txt-b", 0, 5, "middle");
  box(11.3, 6.4, "#FEE2E2", "die Haustür", "spol od zadnje besede");
  c.napis([0.3, 1.8], "pripone in spol:", "s-txt-b", 0, 5, "start");
  c.napis([6.0, 1.8], "-ung, -heit, -keit → die", "s-txt-k2", 0, 5, "start");
  c.napis([6.0, 1.0], "-chen, -lein → das", "s-txt-k3", 0, 5, "start");
  c.napis([6.0, 0.2], "-er (oseba), -ling → der", "s-txt-k1", 0, 5, "start");
  return c.svg("Zloženka in spol");
};

risbe.partizip2 = () => {
  const c = platno("pr-p2", { x0: 0, x1: 20, y0: 0, y1: 5.8, u: 24, osi: false });
  const U = 24;
  const r = [["šibki", "ge- … -t", "machen → gemacht", "#E0E7FF"], ["močni", "ge- … -en", "fahren → gefahren", "#FEF3C7"], ["ločljivi", "pred. + ge- + …", "aufstehen → aufgestanden", "#DCFCE7"], ["be-, ver-, er-, -ieren", "brez ge-", "besuchen → besucht", "#FEE2E2"]];
  r.forEach(([a, b, d, f], i) => {
    const y = 5.5 - i * 1.15;
    c.d(`<rect x="${c.X(0.3)}" y="${c.Y(y)}" width="${19.4 * U}" height="${1.0 * U}" rx="5" fill="${f}" stroke="#5B6178"/>`);
    c.napis([0.7, y - 0.5], a, "s-txt-b", 0, 5, "start");
    c.napis([8.2, y - 0.5], b, "s-txt-k2", 0, 5, "middle");
    c.napis([15.0, y - 0.5], d, "s-txt-k1", 0, 5, "middle");
  });
  c.napis([10, 0.5], "sein: premikanje, sprememba stanja (gefahren, eingeschlafen) · drugo: haben", "s-txt-k3", 0, 5, "middle");
  return c.svg("Tvorba Partizipa II");
};

risbe.delezi_izpita_de = () => {
  const c = platno("pr-did", { x0: 0, x1: 20, y0: 0, y1: 4.4, u: 24, osi: false });
  const U = 24, k = 19.4 / 100;
  const d = [[20, "#E0E7FF", "1A", "Lesen"], [15, "#DBEAFE", "1B", "Sprachb."], [15, "#DCFCE7", "2", "Hören"], [10, "#FEF3C7", "3A", "krajši"], [20, "#FDE68A", "3B", "daljši"], [20, "#FEE2E2", "ustni", "izpit"]];
  let x = 0.3;
  d.forEach(([p, f, t, o]) => {
    const w = p * k;
    c.d(`<rect x="${c.X(x)}" y="${c.Y(3.8)}" width="${w * U}" height="${1.8 * U}" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x + w / 2, 3.2], t, "s-txt-b", 0, 5, "middle");
    c.napis([x + w / 2, 2.45], p + " %", "s-txt-k1", 0, 5, "middle");
    c.napis([x + w / 2, 1.3], o, "s-txt-muted", 0, 5, "middle");
    x += w;
  });
  c.napis([10, 0.35], "pisni del 80 % · ustni del 20 %", "s-txt-k3", 0, 5, "middle");
  return c.svg("Deleži delov izpita iz nemščine");
};

risbe.konjunktiv2 = () => {
  const c = platno("pr-k2", { x0: 0, x1: 20, y0: 0, y1: 5.4, u: 24, osi: false });
  const U = 24;
  c.napis([6.0, 5.0], "zdaj", "s-txt-b", 0, 5, "middle"); c.napis([15.0, 5.0], "preteklost", "s-txt-b", 0, 5, "middle");
  c.d(`<rect x="${c.X(1.4)}" y="${c.Y(4.4)}" width="${9.2 * U}" height="${3.6 * U}" rx="6" fill="#E0E7FF" stroke="#5B6178"/>`);
  c.d(`<rect x="${c.X(10.6)}" y="${c.Y(4.4)}" width="${8.8 * U}" height="${3.6 * U}" rx="6" fill="#FEF3C7" stroke="#5B6178"/>`);
  c.napis([6.0, 3.7], "würde + nedoločnik", "s-txt-k1", 0, 5, "middle");
  c.napis([6.0, 2.9], "wäre, hätte, könnte", "s-txt-k1", 0, 5, "middle");
  c.napis([6.0, 1.7], "Wenn ich Zeit hätte, …", "s-txt-muted", 0, 5, "middle");
  c.napis([15.0, 3.7], "hätte / wäre + Part. II", "s-txt-k4", 0, 5, "middle");
  c.napis([15.0, 2.9], "hätte gelernt, wäre gekommen", "s-txt-k4", 0, 5, "middle");
  c.napis([15.0, 1.7], "Wenn ich Zeit gehabt hätte, …", "s-txt-muted", 0, 5, "middle");
  c.napis([10, 0.25], "Wenn-stavek: glagol na koncu · glavni stavek se začne z glagolom", "s-txt-k3", 0, 5, "middle");
  return c.svg("Konjunktiv II zdaj in v preteklosti");
};

risbe.relativpronomen = () => {
  const c = platno("pr-rel", { x0: 0, x1: 20, y0: 0, y1: 5.6, u: 24, osi: false });
  const U = 24, w = 3.6, h = 0.95;
  const st = ["", "moški", "ženski", "srednji", "množina"];
  const vr = [["Nom.", "der", "die", "das", "die"], ["Akk.", "den", "die", "das", "die"], ["Dat.", "dem", "der", "dem", "denen"], ["Gen.", "dessen", "deren", "dessen", "deren"]];
  st.forEach((t, i) => c.napis([0.6 + i * w + w / 2, 5.0], t, "s-txt-b", 0, 5, "middle"));
  vr.forEach((r, j) => {
    const y = 4.6 - j * h;
    r.forEach((t, i) => {
      const x = 0.6 + i * w;
      const pos = i > 0 && ((j >= 2 && i === 4) || j === 3);
      c.d(`<rect x="${c.X(x)}" y="${c.Y(y)}" width="${w * U}" height="${h * U}" fill="${i === 0 ? "#F1F5F9" : pos ? "#FEE2E2" : "#FFFFFF"}" stroke="#C9CCD6"/>`);
      c.napis([x + w / 2, y - h / 2], t, i === 0 ? "s-txt-b" : pos ? "s-txt-k2" : "s-txt-k1", 0, 5, "middle");
    });
  });
  c.napis([10, 0.25], "spol in število po samostalniku, sklon po vlogi v odvisniku", "s-txt-muted", 0, 5, "middle");
  return c.svg("Oziralni zaimki v nemščini");
};

risbe.register_brief = () => {
  const c = platno("pr-rbr", { x0: 0, x1: 20, y0: 0, y1: 6.6, u: 24, osi: false });
  const U = 24;
  c.d(`<rect x="${c.X(0.3)}" y="${c.Y(6.3)}" width="${11.2 * U}" height="${6.0 * U}" rx="6" fill="#E0E7FF" stroke="#5B6178"/>`);
  c.d(`<rect x="${c.X(11.9)}" y="${c.Y(6.3)}" width="${7.8 * U}" height="${6.0 * U}" rx="6" fill="#FEF3C7" stroke="#5B6178"/>`);
  c.napis([5.9, 5.6], "formalno (Sie)", "s-txt-b", 0, 5, "middle"); c.napis([15.8, 5.6], "neformalno (du)", "s-txt-b", 0, 5, "middle");
  const L = [["Sehr geehrte Damen und Herren,", "Liebe Anna, / Lieber Tom,"], ["ich schreibe Ihnen, weil …", "danke für deine Mail!"], ["Könnten Sie mir bitte …", "Kannst du …?"], ["Ich freue mich auf Ihre Antwort.", "Schreib mir bald!"], ["Mit freundlichen Grüßen", "Viele Grüße / Liebe Grüße"]];
  L.forEach(([a, b], i) => {
    c.napis([0.8, 4.6 - i * 0.9], a, "s-txt-k1", 0, 5, "start");
    c.napis([12.4, 4.6 - i * 0.9], b, "s-txt-k4", 0, 5, "start");
  });
  return c.svg("Formalno in neformalno pismo v nemščini");
};

risbe.wechselpraepositionen = () => {
  const c = platno("pr-wp", { x0: 0, x1: 20, y0: 0, y1: 7.0, u: 24, osi: false });
  const U = 24;
  c.d(`<rect x="${c.X(4.0)}" y="${c.Y(4.4)}" width="${4.0 * U}" height="${2.8 * U}" fill="#E0E7FF" stroke="#5B6178" stroke-width="2"/>`);
  c.napis([6.6, 1.9], "die Kiste", "s-txt-muted", 0, 5, "middle");
  const t = [[6.0, 6.2, "über", 0, -8, "middle"], [6.0, 4.4, "auf", 0, -8, "middle"], [5.0, 2.8, "in", 0, -8, "middle"], [6.0, 0.9, "unter", 0, 16, "middle"], [8.0, 3.0, "an", 7, 5, "start"], [10.0, 3.0, "neben", 0, -8, "middle"], [2.0, 3.0, "neben", 0, -8, "middle"]];
  t.forEach(([x, y, w, dx, dy, a]) => { c.tocka([x, y]); c.napis([x, y], w, "s-txt-k2", dx, dy, a); });
  c.napis([12.2, 6.0], "Wo? → dajalnik (mirovanje)", "s-txt-k1", 0, 5, "start");
  c.napis([12.2, 5.2], "Das Buch liegt auf dem Tisch.", "s-txt-muted", 0, 5, "start");
  c.napis([12.2, 3.8], "Wohin? → tožilnik (smer)", "s-txt-k4", 0, 5, "start");
  c.napis([12.2, 3.0], "Ich lege das Buch auf den Tisch.", "s-txt-muted", 0, 5, "start");
  c.napis([12.2, 1.6], "še: hinter, vor, zwischen", "s-txt-k3", 0, 5, "start");
  return c.svg("Dvojni predlogi");
};

risbe.sibka_sklanjatev = () => {
  const c = platno("pr-ssk", { x0: 0, x1: 20, y0: 0, y1: 5.8, u: 24, osi: false });
  const U = 24, w = 2.6, h = 0.95;
  const st = ["", "m.", "ž.", "s.", "mn."];
  const vr = [["Nom.", "-e", "-e", "-e", "-en"], ["Akk.", "-en", "-e", "-e", "-en"], ["Dat.", "-en", "-en", "-en", "-en"], ["Gen.", "-en", "-en", "-en", "-en"]];
  st.forEach((t, i) => c.napis([0.3 + i * w + w / 2, 5.3], t, "s-txt-b", 0, 5, "middle"));
  vr.forEach((r, j) => {
    const y = 4.9 - j * h;
    r.forEach((t, i) => {
      const x = 0.3 + i * w, e = t === "-e";
      c.d(`<rect x="${c.X(x)}" y="${c.Y(y)}" width="${w * U}" height="${h * U}" fill="${i === 0 ? "#F1F5F9" : e ? "#FEF3C7" : "#FFFFFF"}" stroke="#C9CCD6"/>`);
      c.napis([x + w / 2, y - h / 2], t, i === 0 ? "s-txt-b" : e ? "s-txt-k4" : "s-txt-k1", 0, 5, "middle");
    });
  });
  c.napis([13.6, 4.4], "za der / die / das:", "s-txt-b", 0, 5, "start");
  c.napis([13.6, 3.6], "5 × -e (rumeno),", "s-txt-k4", 0, 5, "start");
  c.napis([13.6, 2.9], "vse drugo -en", "s-txt-k1", 0, 5, "start");
  c.napis([13.6, 1.8], "ein: m. -er, s. -es", "s-txt-k3", 0, 5, "start");
  c.napis([13.6, 1.1], "brez člena: kot člen", "s-txt-k3", 0, 5, "start");
  return c.svg("Šibka pridevniška sklanjatev");
};

risbe.richtig_falsch = () => {
  const c = platno("pr-rf", { x0: 0, x1: 20, y0: 0, y1: 6.6, u: 24, osi: false });
  const U = 24;
  const box = (x, y, w, f, t, k) => {
    c.d(`<rect x="${c.X(x - w / 2)}" y="${c.Y(y + 0.55)}" width="${w * U}" height="${1.1 * U}" rx="6" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x, y], t, k, 0, 5, "middle");
  };
  const pus = (a, b) => c.d(`<line class="s-pom" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-rf-p)"/>`);
  box(10, 5.8, 9.0, "#F1F5F9", "trditev: podčrtaj ključne besede", "s-txt-b");
  box(10, 3.9, 9.0, "#F1F5F9", "poišči mesto v besedilu", "s-txt-b");
  pus([10, 5.2], [10, 4.5]);
  [[5.0, "#DCFCE7", "vse se ujema", "richtig", "s-txt-k3"], [15.0, "#FEE2E2", "ena podrobnost ne", "falsch", "s-txt-k2"]].forEach(([x, f, t, o, k]) => {
    pus([10, 3.3], [x, 2.2]);
    box(x, 1.6, 9.0, f, t + " → " + o, k);
  });
  c.napis([10, 0.35], "pazi na podrobnosti: čas, kraj, število, nikalnice", "s-txt-muted", 0, 5, "middle");
  return c.svg("Richtig ali falsch");
};

risbe.clen_skloni = () => {
  const c = platno("pr-cls", { x0: 0, x1: 20, y0: 0, y1: 5.8, u: 24, osi: false });
  const U = 24, w = 2.9, h = 0.95;
  const st = ["", "m.", "ž.", "s.", "mn."];
  const vr = [["Nom.", "der", "die", "das", "die"], ["Akk.", "den", "die", "das", "die"], ["Dat.", "dem", "der", "dem", "den …n"], ["Gen.", "des …s", "der", "des …s", "der"]];
  const sprem = { "1,1": 1, "2,1": 1, "2,2": 1, "2,3": 1, "2,4": 1, "3,1": 1, "3,2": 1, "3,3": 1, "3,4": 1 };
  st.forEach((t, i) => c.napis([0.3 + i * w + w / 2, 5.3], t, "s-txt-b", 0, 5, "middle"));
  vr.forEach((r, j) => {
    const y = 4.9 - j * h;
    r.forEach((t, i) => {
      const x = 0.3 + i * w, sp = sprem[j + "," + i];
      c.d(`<rect x="${c.X(x)}" y="${c.Y(y)}" width="${w * U}" height="${h * U}" fill="${i === 0 ? "#F1F5F9" : sp ? "#FEE2E2" : "#FFFFFF"}" stroke="#C9CCD6"/>`);
      c.napis([x + w / 2, y - h / 2], t, i === 0 ? "s-txt-b" : sp ? "s-txt-k2" : "s-txt-k1", 0, 5, "middle");
    });
  });
  c.napis([15.2, 4.4], "Akk.: spremeni", "s-txt-b", 0, 5, "start");
  c.napis([15.2, 3.7], "se le moški", "s-txt-b", 0, 5, "start");
  c.napis([15.2, 2.6], "Dat. mn.: -n", "s-txt-k2", 0, 5, "start");
  c.napis([15.2, 1.9], "mit den Kindern", "s-txt-muted", 0, 5, "start");
  c.napis([15.2, 0.9], "ein: kot der", "s-txt-k3", 0, 5, "start");
  return c.svg("Sklanjatev določnega člena");
};

risbe.passiv_casi = () => {
  const c = platno("pr-pas", { x0: 0, x1: 20, y0: 0, y1: 6.4, u: 24, osi: false });
  const U = 24;
  const r = [["Präsens", "Das Haus wird gebaut."], ["Präteritum", "Das Haus wurde gebaut."], ["Perfekt", "Das Haus ist gebaut worden."], ["Plusquamperfekt", "Das Haus war gebaut worden."], ["z modalnim", "Das Haus muss gebaut werden."]];
  r.forEach(([a, b], i) => {
    const y = 6.2 - i * 1.1;
    c.d(`<rect x="${c.X(0.3)}" y="${c.Y(y)}" width="${19.4 * U}" height="${0.95 * U}" rx="5" fill="${i % 2 ? "#F1F5F9" : "#E0E7FF"}" stroke="#C9CCD6"/>`);
    c.napis([0.7, y - 0.48], a, "s-txt-b", 0, 5, "start");
    c.napis([7.0, y - 0.48], b, "s-txt-k1", 0, 5, "start");
  });
  c.napis([10, 0.25], "werden + Partizip II · v perfektu »worden«, ne »geworden«", "s-txt-k2", 0, 5, "middle");
  return c.svg("Trpnik po časih");
};

risbe.bild_teile = () => {
  const c = platno("pr-bt", { x0: 0, x1: 20, y0: 0, y1: 7.0, u: 24, osi: false });
  const U = 24;
  c.d(`<rect x="${c.X(0.5)}" y="${c.Y(6.8)}" width="${10.4 * U}" height="${6.6 * U}" rx="4" fill="#F8FAFC" stroke="#5B6178" stroke-width="2"/>`);
  c.crta([4.0, 6.8], [4.0, 0.2]); c.crta([7.4, 6.8], [7.4, 0.2]);
  c.crta([0.5, 4.6], [10.9, 4.6]); c.crta([0.5, 2.4], [10.9, 2.4]);
  c.napis([5.7, 5.7], "im Hintergrund", "s-txt-k1", 0, 5, "middle");
  c.napis([5.7, 3.5], "in der Mitte", "s-txt-k3", 0, 5, "middle");
  c.napis([5.7, 1.3], "im Vordergrund", "s-txt-k2", 0, 5, "middle");
  c.napis([2.25, 3.5], "links", "s-txt-k4", 0, 5, "middle");
  c.napis([9.15, 3.5], "rechts", "s-txt-k4", 0, 5, "middle");
  const v = ["1 kraj", "Auf dem Bild sieht man …", "2 ljudje, dejanja", "Die Leute …", "3 ugibanje", "Vielleicht …, Es scheint …", "4 tema in mnenje", "Meiner Meinung nach …"];
  v.forEach((t, i) => c.napis([11.5, 6.4 - i * 0.8], t, i % 2 ? "s-txt-muted" : "s-txt-b", 0, 5, "start"));
  return c.svg("Deli slike in vrstni red opisa v nemščini");
};

risbe.famiglia_parole = () => {
  const c = platno("pr-fp-it", { x0: 0, x1: 20, y0: 0, y1: 5.6, u: 24, osi: false });
  const U = 24, S = [3.0, 2.8];
  c.d(`<rect x="${c.X(0.6)}" y="${c.Y(3.5)}" width="${4.8 * U}" height="${1.4 * U}" rx="10" fill="#E0E7FF" stroke="#5B6178"/>`);
  c.napis([3.0, 2.8], "inquin-", "s-txt-b", 0, 5, "middle");
  const v = [[5.0, "inquinare", "glagol", "s-txt-k1"], [3.9, "l'inquinamento", "samostalnik (-mento)", "s-txt-k2"], [2.8, "inquinato", "pridevnik (-ato)", "s-txt-k3"], [1.7, "l'inquinante", "povzročitelj (-ante)", "s-txt-k4"], [0.6, "disinquinare", "nasprotje (dis-)", "s-txt-k2"]];
  v.forEach(([y, w, o, k]) => {
    c.crta([5.4, 2.8], [8.0, y], "s-pom");
    c.napis([8.3, y], w, k, 0, 5, "start");
    c.napis([13.2, y], o, "s-txt-muted", 0, 5, "start");
  });
  return c.svg("Besedna družina v italijanščini");
};

risbe.preposizioni_articolate = () => {
  const c = platno("pr-pa", { x0: 0, x1: 20, y0: 0, y1: 6.6, u: 24, osi: false });
  const U = 24, w = 2.45, h = 0.92;
  const gl = ["", "il", "lo", "l'", "la", "i", "gli", "le"];
  const vr = [["di", "del", "dello", "dell'", "della", "dei", "degli", "delle"], ["a", "al", "allo", "all'", "alla", "ai", "agli", "alle"], ["da", "dal", "dallo", "dall'", "dalla", "dai", "dagli", "dalle"], ["in", "nel", "nello", "nell'", "nella", "nei", "negli", "nelle"], ["su", "sul", "sullo", "sull'", "sulla", "sui", "sugli", "sulle"]];
  gl.forEach((t, i) => {
    const x = 0.3 + i * w;
    c.d(`<rect x="${c.X(x)}" y="${c.Y(6.4)}" width="${w * U}" height="${h * U}" fill="#F1F5F9" stroke="#C9CCD6"/>`);
    c.napis([x + w / 2, 6.4 - h / 2], t, "s-txt-b", 0, 5, "middle");
  });
  vr.forEach((r, j) => {
    const y = 6.4 - (j + 1) * h;
    r.forEach((t, i) => {
      const x = 0.3 + i * w;
      c.d(`<rect x="${c.X(x)}" y="${c.Y(y)}" width="${w * U}" height="${h * U}" fill="${i === 0 ? "#F1F5F9" : "#FFFFFF"}" stroke="#C9CCD6"/>`);
      c.napis([x + w / 2, y - h / 2], t, i === 0 ? "s-txt-b" : "s-txt-k1", 0, 5, "middle");
    });
  });
  c.napis([10, 0.2], "con, per, tra/fra se ne združujejo: con il, per la", "s-txt-muted", 0, 5, "middle");
  return c.svg("Členkovani predlogi");
};

risbe.periodo_ipotetico = () => {
  const c = platno("pr-pi", { x0: 0, x1: 20, y0: 0, y1: 5.6, u: 24, osi: false });
  const U = 24;
  c.napis([7.6, 5.2], "se + …", "s-txt-b", 0, 5, "middle"); c.napis([15.0, 5.2], "posledica", "s-txt-b", 0, 5, "middle");
  const r = [["1 realno", "presente", "presente / futuro", "#DCFCE7"], ["2 možno", "cong. imperfetto", "condizionale", "#FEF3C7"], ["3 nemogoče", "cong. trapassato", "cond. passato", "#FEE2E2"]];
  r.forEach(([a, b, d, f], i) => {
    const y = 4.6 - i * 1.4;
    c.d(`<rect x="${c.X(0.3)}" y="${c.Y(y)}" width="${19.4 * U}" height="${1.15 * U}" rx="5" fill="${f}" stroke="#5B6178"/>`);
    c.napis([0.7, y - 0.58], a, "s-txt-b", 0, 5, "start");
    c.napis([7.6, y - 0.58], b, "s-txt-k1", 0, 5, "middle");
    c.napis([15.0, y - 0.58], d, "s-txt-k2", 0, 5, "middle");
  });
  c.napis([10, 0.25], "Se avessi tempo, viaggerei. · po »se« nikoli condizionale", "s-txt-muted", 0, 5, "middle");
  return c.svg("Periodo ipotetico");
};

risbe.futuro_condizionale = () => {
  const c = platno("pr-fc", { x0: 0, x1: 20, y0: 0, y1: 6.6, u: 24, osi: false });
  const U = 24;
  c.d(`<rect x="${c.X(0.3)}" y="${c.Y(6.3)}" width="${4.6 * U}" height="${1.1 * U}" rx="8" fill="#E0E7FF" stroke="#5B6178"/>`);
  c.napis([2.6, 5.75], "parler-", "s-txt-b", 0, 5, "middle");
  c.napis([2.6, 4.7], "parlare → parler-", "s-txt-muted", 0, 5, "middle");
  c.napis([2.6, 4.0], "leggere → legger-", "s-txt-muted", 0, 5, "middle");
  c.napis([2.6, 3.3], "dormire → dormir-", "s-txt-muted", 0, 5, "middle");
  c.napis([2.6, 2.2], "essere → sar-", "s-txt-k2", 0, 5, "middle");
  c.napis([2.6, 1.5], "avere → avr-", "s-txt-k2", 0, 5, "middle");
  c.napis([10.0, 6.0], "futuro", "s-txt-b", 0, 5, "middle"); c.napis([16.0, 6.0], "condizionale", "s-txt-b", 0, 5, "middle");
  const o = ["io", "tu", "lui/lei", "noi", "voi", "loro"], f = ["-ò", "-ai", "-à", "-emo", "-ete", "-anno"], k = ["-ei", "-esti", "-ebbe", "-emmo", "-este", "-ebbero"];
  o.forEach((t, i) => {
    const y = 5.1 - i * 0.82;
    c.napis([6.6, y], t, "s-txt-muted", 0, 5, "start");
    c.napis([10.0, y], `parler<tspan text-decoration="underline">${f[i].slice(1)}</tspan>`, "s-txt-k1", 0, 5, "middle");
    c.napis([16.0, y], `parler<tspan text-decoration="underline">${k[i].slice(1)}</tspan>`, "s-txt-k4", 0, 5, "middle");
  });
  return c.svg("Futuro in condizionale iz iste osnove");
};

risbe.delezi_izpita_it = () => {
  const c = platno("pr-dii", { x0: 0, x1: 20, y0: 0, y1: 4.4, u: 24, osi: false });
  const U = 24, k = 19.4 / 100;
  const d = [[20, "#E0E7FF", "1A", "lettura"], [15, "#DBEAFE", "1B", "uso lingua"], [15, "#DCFCE7", "2", "ascolto"], [10, "#FEF3C7", "3A", "krajši"], [20, "#FDE68A", "3B", "daljši"], [20, "#FEE2E2", "ustni", "izpit"]];
  let x = 0.3;
  d.forEach(([p, f, t, o]) => {
    const w = p * k;
    c.d(`<rect x="${c.X(x)}" y="${c.Y(3.8)}" width="${w * U}" height="${1.8 * U}" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x + w / 2, 3.2], t, "s-txt-b", 0, 5, "middle");
    c.napis([x + w / 2, 2.45], p + " %", "s-txt-k1", 0, 5, "middle");
    c.napis([x + w / 2, 1.3], o, "s-txt-muted", 0, 5, "middle");
    x += w;
  });
  c.napis([10, 0.35], "pisni del 80 % · ustni del 20 %", "s-txt-k3", 0, 5, "middle");
  return c.svg("Deleži delov izpita iz italijanščine");
};

risbe.imperfetto_passato = () => {
  const c = platno("pr-ipp", { x0: 0, x1: 20, y0: 0, y1: 5.2, u: 24, osi: false });
  const U = 24;
  c.d(`<line class="s-os" x1="${c.X(0.4)}" y1="${c.Y(1.6)}" x2="${c.X(19.6)}" y2="${c.Y(1.6)}" marker-end="url(#pr-ipp-p)"/>`);
  c.d(`<rect x="${c.X(2.0)}" y="${c.Y(3.6)}" width="${12.0 * U}" height="${1.2 * U}" rx="6" fill="#E0E7FF" stroke="#5B6178"/>`);
  c.napis([7.4, 3.0], "imperfetto: Leggevo … (ozadje, traja)", "s-txt-k1", 0, 5, "middle");
  c.crta([12.8, 4.6], [12.8, 1.6], "s-k2"); c.tocka([12.8, 1.6]);
  c.napis([12.0, 4.6], "passato prossimo: … è suonato il telefono.", "s-txt-k2", 0, -6, "middle");
  c.napis([10.0, 0.5], "ozadje, opis, navada → imperfetto · enkraten dogodek → passato prossimo", "s-txt-muted", 0, 5, "middle");
  return c.svg("Imperfetto in passato prossimo");
};

risbe.registro_lettera = () => {
  const c = platno("pr-rli", { x0: 0, x1: 20, y0: 0, y1: 6.6, u: 24, osi: false });
  const U = 24;
  c.d(`<rect x="${c.X(0.3)}" y="${c.Y(6.3)}" width="${11.2 * U}" height="${6.0 * U}" rx="6" fill="#E0E7FF" stroke="#5B6178"/>`);
  c.d(`<rect x="${c.X(11.9)}" y="${c.Y(6.3)}" width="${7.8 * U}" height="${6.0 * U}" rx="6" fill="#FEF3C7" stroke="#5B6178"/>`);
  c.napis([5.9, 5.6], "formalno (Lei)", "s-txt-b", 0, 5, "middle"); c.napis([15.8, 5.6], "neformalno (tu)", "s-txt-b", 0, 5, "middle");
  const L = [["Gentile Signora, / Gentili signori,", "Cara Anna, / Caro Marco,"], ["Le scrivo per …", "Grazie per la tua mail!"], ["Potrebbe dirmi …?", "Mi puoi dire …?"], ["In attesa di una Sua risposta,", "Scrivimi presto!"], ["Distinti saluti / Cordiali saluti", "Un abbraccio / A presto"]];
  L.forEach(([a, b], i) => {
    c.napis([0.8, 4.6 - i * 0.9], a, "s-txt-k1", 0, 5, "start");
    c.napis([12.4, 4.6 - i * 0.9], b, "s-txt-k4", 0, 5, "start");
  });
  return c.svg("Formalno in neformalno pismo v italijanščini");
};

risbe.presente_koncnice = () => {
  const c = platno("pr-pk", { x0: 0, x1: 20, y0: 0, y1: 6.6, u: 24, osi: false });
  const U = 24, w = 3.75, h = 0.85;
  const gl = ["", "parl-are", "legg-ere", "dorm-ire", "fin-ire"];
  const vr = [["io", "-o", "-o", "-o", "-isco"], ["tu", "-i", "-i", "-i", "-isci"], ["lui/lei", "-a", "-e", "-e", "-isce"], ["noi", "-iamo", "-iamo", "-iamo", "-iamo"], ["voi", "-ate", "-ete", "-ite", "-ite"], ["loro", "-ano", "-ono", "-ono", "-iscono"]];
  gl.forEach((t, i) => {
    const x = 0.3 + i * w;
    c.d(`<rect x="${c.X(x)}" y="${c.Y(6.4)}" width="${w * U}" height="${h * U}" fill="#F1F5F9" stroke="#C9CCD6"/>`);
    c.napis([x + w / 2, 6.4 - h / 2], t, "s-txt-b", 0, 5, "middle");
  });
  vr.forEach((r, j) => {
    const y = 6.4 - (j + 1) * h;
    r.forEach((t, i) => {
      const x = 0.3 + i * w, isc = t.startsWith("-isc");
      c.d(`<rect x="${c.X(x)}" y="${c.Y(y)}" width="${w * U}" height="${h * U}" fill="${i === 0 ? "#F1F5F9" : isc ? "#FEF3C7" : "#FFFFFF"}" stroke="#C9CCD6"/>`);
      c.napis([x + w / 2, y - h / 2], t, i === 0 ? "s-txt-b" : isc ? "s-txt-k4" : "s-txt-k1", 0, 5, "middle");
    });
  });
  return c.svg("Končnice sedanjika");
};

risbe.vero_falso = () => {
  const c = platno("pr-vf", { x0: 0, x1: 20, y0: 0, y1: 6.6, u: 24, osi: false });
  const U = 24;
  const box = (x, y, w, f, t, k) => {
    c.d(`<rect x="${c.X(x - w / 2)}" y="${c.Y(y + 0.55)}" width="${w * U}" height="${1.1 * U}" rx="6" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x, y], t, k, 0, 5, "middle");
  };
  const pus = (a, b) => c.d(`<line class="s-pom" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-vf-p)"/>`);
  box(10, 5.8, 9.0, "#F1F5F9", "trditev: podčrtaj ključne besede", "s-txt-b");
  box(10, 3.9, 9.0, "#F1F5F9", "poišči mesto v besedilu", "s-txt-b");
  pus([10, 5.2], [10, 4.5]);
  [[5.0, "#DCFCE7", "vse se ujema", "vero (V)", "s-txt-k3"], [15.0, "#FEE2E2", "ena podrobnost ne", "falso (F)", "s-txt-k2"]].forEach(([x, f, t, o, k]) => {
    pus([10, 3.3], [x, 2.2]);
    box(x, 1.6, 9.0, f, t + " → " + o, k);
  });
  c.napis([10, 0.35], "pazi na podrobnosti: čas, kraj, število, nikalnice", "s-txt-muted", 0, 5, "middle");
  return c.svg("Vero ali falso");
};

risbe.plurale_it = () => {
  const c = platno("pr-plit", { x0: 0, x1: 20, y0: 0, y1: 6.2, u: 24, osi: false });
  const U = 24;
  const r = [["-o", "-i", "il libro → i libri", "#E0E7FF"], ["-a (ž.)", "-e", "la casa → le case", "#FEE2E2"], ["-a (m.)", "-i", "il problema → i problemi", "#FEF3C7"], ["-e", "-i", "il fiore → i fiori", "#DCFCE7"], ["-ca, -ga", "-che, -ghe", "l'amica → le amiche", "#F1F5F9"], ["tujka, -à", "enako", "il bar → i bar, la città → le città", "#F1F5F9"]];
  r.forEach(([a, b, d, f], i) => {
    const y = 6.0 - i * 0.98;
    c.d(`<rect x="${c.X(0.3)}" y="${c.Y(y)}" width="${3.4 * U}" height="${0.82 * U}" rx="5" fill="${f}" stroke="#5B6178"/>`);
    c.napis([2.0, y - 0.41], a, "s-txt-b", 0, 5, "middle");
    c.d(`<line class="s-pom" x1="${c.X(3.8)}" y1="${c.Y(y - 0.41)}" x2="${c.X(5.0)}" y2="${c.Y(y - 0.41)}" marker-end="url(#pr-plit-p)"/>`);
    c.d(`<rect x="${c.X(5.1)}" y="${c.Y(y)}" width="${3.3 * U}" height="${0.82 * U}" rx="5" fill="${f}" stroke="#5B6178"/>`);
    c.napis([6.75, y - 0.41], b, "s-txt-k2", 0, 5, "middle");
    c.napis([8.9, y - 0.41], d, "s-txt-k1", 0, 5, "start");
  });
  return c.svg("Množina samostalnikov");
};

risbe.gioco_di_ruolo = () => {
  const c = platno("pr-gdr", { x0: 0, x1: 20, y0: 0, y1: 4.4, u: 24, osi: false });
  const U = 24;
  const k = [["pozdrav", "Buongiorno", "#E0E7FF"], ["namen", "La chiamo …", "#FEF3C7"], ["podatki", "dove, quando", "#DCFCE7"], ["odziv", "Sì, certo", "#FEE2E2"], ["slovo", "Arrivederci", "#F1F5F9"]];
  k.forEach(([a, b, f], i) => {
    const x = 0.2 + i * 4.0;
    c.d(`<rect x="${c.X(x)}" y="${c.Y(3.9)}" width="${3.5 * U}" height="${2.0 * U}" rx="6" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x + 1.75, 3.15], a, "s-txt-b", 0, 5, "middle");
    c.napis([x + 1.75, 2.4], b, "s-txt-k1", 0, 5, "middle");
    if (i < 4) c.d(`<line class="s-pom" x1="${c.X(x + 3.5)}" y1="${c.Y(2.9)}" x2="${c.X(x + 3.95)}" y2="${c.Y(2.9)}" marker-end="url(#pr-gdr-p)"/>`);
  });
  c.napis([10, 0.9], "profesor, uradnik, hotel → Lei · prijatelj → tu", "s-txt-k3", 0, 5, "middle");
  c.napis([10, 0.2], "vljudno: Vorrei …, Potrebbe …?", "s-txt-muted", 0, 5, "middle");
  return c.svg("Potek igre vlog");
};

risbe.pronomi_combinati = () => {
  const c = platno("pr-pc-it", { x0: 0, x1: 20, y0: 0.4, y1: 6.8, u: 24, osi: false });
  const U = 24, w = 3.2, h = 0.85;
  const gl = ["", "lo", "la", "li", "le", "ne"];
  const vr = [["mi", "me lo", "me la", "me li", "me le", "me ne"], ["ti", "te lo", "te la", "te li", "te le", "te ne"], ["gli / le", "glielo", "gliela", "glieli", "gliele", "gliene"], ["ci", "ce lo", "ce la", "ce li", "ce le", "ce ne"], ["vi", "ve lo", "ve la", "ve li", "ve le", "ve ne"]];
  gl.forEach((t, i) => {
    const x = 0.6 + i * w;
    c.d(`<rect x="${c.X(x)}" y="${c.Y(6.5)}" width="${w * U}" height="${h * U}" fill="#F1F5F9" stroke="#C9CCD6"/>`);
    c.napis([x + w / 2, 6.5 - h / 2], t, "s-txt-b", 0, 5, "middle");
  });
  vr.forEach((r, j) => {
    const y = 6.5 - (j + 1) * h;
    r.forEach((t, i) => {
      const x = 0.6 + i * w, gl2 = j === 2 && i > 0;
      c.d(`<rect x="${c.X(x)}" y="${c.Y(y)}" width="${w * U}" height="${h * U}" fill="${i === 0 ? "#F1F5F9" : gl2 ? "#FEF3C7" : "#FFFFFF"}" stroke="#C9CCD6"/>`);
      c.napis([x + w / 2, y - h / 2], t, i === 0 ? "s-txt-b" : gl2 ? "s-txt-k4" : "s-txt-k1", 0, 5, "middle");
    });
  });
  c.napis([10, 1.0], "dajalnik spredaj (mi → me), gli/le + lo = glielo (ena beseda)", "s-txt-muted", 0, 5, "middle");
  return c.svg("Sestavljeni zaimki");
};

risbe.maison_etre = () => {
  const c = platno("pr-me", { x0: 0, x1: 20, y0: 0, y1: 7.4, u: 24, osi: false });
  const U = 24;
  c.d(`<path d="M${c.X(0.6)},${c.Y(5.2)} L${c.X(6.6)},${c.Y(7.2)} L${c.X(12.6)},${c.Y(5.2)} Z" fill="#FEE2E2" stroke="#5B6178"/>`);
  c.napis([6.6, 5.8], "être", "s-txt-k2", 0, 5, "middle");
  c.d(`<rect x="${c.X(1.0)}" y="${c.Y(5.2)}" width="${11.2 * U}" height="${4.9 * U}" fill="#FFFFFF" stroke="#5B6178"/>`);
  const p = [["aller", "venir"], ["arriver", "partir"], ["entrer", "sortir"], ["monter", "descendre"], ["naître", "mourir"], ["rester, tomber", "retourner"]];
  p.forEach(([a, b], i) => {
    const y = 4.6 - i * 0.75;
    c.napis([4.3, y], a, "s-txt-k1", 0, 5, "middle");
    c.napis([6.6, y], "↔", "s-txt-muted", 0, 5, "middle");
    c.napis([8.9, y], b, "s-txt-k1", 0, 5, "middle");
  });
  c.napis([13.2, 5.0], "+ vsi povratni", "s-txt-b", 0, 5, "start");
  c.napis([13.2, 4.2], "(se lever, s'asseoir)", "s-txt-muted", 0, 5, "start");
  c.napis([13.2, 3.0], "ujemanje z osebkom:", "s-txt-b", 0, 5, "start");
  c.napis([13.2, 2.2], "elle est partie", "s-txt-k2", 0, 5, "start");
  c.napis([13.2, 1.4], "ils sont venus", "s-txt-k2", 0, 5, "start");
  c.napis([13.2, 0.6], "vsi drugi: avoir", "s-txt-k3", 0, 5, "start");
  return c.svg("Glagoli z être");
};

risbe.oraciones_si = () => {
  const c = platno("pr-osi", { x0: 0, x1: 20, y0: 0, y1: 5.6, u: 24, osi: false });
  const U = 24;
  c.napis([7.6, 5.2], "si + …", "s-txt-b", 0, 5, "middle"); c.napis([15.0, 5.2], "posledica", "s-txt-b", 0, 5, "middle");
  const r = [["1 realno", "presente", "futuro / presente", "#DCFCE7"], ["2 možno", "imperfecto subj.", "condicional", "#FEF3C7"], ["3 nemogoče", "pluscuamp. subj.", "condicional compuesto", "#FEE2E2"]];
  r.forEach(([a, b, d, f], i) => {
    const y = 4.6 - i * 1.4;
    c.d(`<rect x="${c.X(0.3)}" y="${c.Y(y)}" width="${19.4 * U}" height="${1.15 * U}" rx="5" fill="${f}" stroke="#5B6178"/>`);
    c.napis([0.7, y - 0.58], a, "s-txt-b", 0, 5, "start");
    c.napis([7.6, y - 0.58], b, "s-txt-k1", 0, 5, "middle");
    c.napis([15.0, y - 0.58], d, "s-txt-k2", 0, 5, "middle");
  });
  c.napis([10, 0.25], "Si tuviera dinero, viajaría. · po »si« ni futuro ne condicional", "s-txt-muted", 0, 5, "middle");
  return c.svg("Pogojni stavki s si");
};

risbe.delezi_izpita_es = () => {
  const c = platno("pr-die", { x0: 0, x1: 20, y0: 0, y1: 4.4, u: 24, osi: false });
  const U = 24, k = 19.4 / 100;
  const d = [[20, "#E0E7FF", "1A", "lectura"], [15, "#DBEAFE", "1B", "uso lengua"], [15, "#DCFCE7", "2", "auditiva"], [10, "#FEF3C7", "3A", "krajši"], [20, "#FDE68A", "3B", "daljši"], [20, "#FEE2E2", "ustni", "izpit"]];
  let x = 0.3;
  d.forEach(([p, f, t, o]) => {
    const w = p * k;
    c.d(`<rect x="${c.X(x)}" y="${c.Y(3.8)}" width="${w * U}" height="${1.8 * U}" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x + w / 2, 3.2], t, "s-txt-b", 0, 5, "middle");
    c.napis([x + w / 2, 2.45], p + " %", "s-txt-k1", 0, 5, "middle");
    c.napis([x + w / 2, 1.3], o, "s-txt-muted", 0, 5, "middle");
    x += w;
  });
  c.napis([10, 0.35], "pisni del 80 % · ustni del 20 %", "s-txt-k3", 0, 5, "middle");
  return c.svg("Deleži delov izpita iz španščine");
};

risbe.registro_carta = () => {
  const c = platno("pr-rce", { x0: 0, x1: 20, y0: 0, y1: 6.6, u: 24, osi: false });
  const U = 24;
  c.d(`<rect x="${c.X(0.3)}" y="${c.Y(6.3)}" width="${11.2 * U}" height="${6.0 * U}" rx="6" fill="#E0E7FF" stroke="#5B6178"/>`);
  c.d(`<rect x="${c.X(11.9)}" y="${c.Y(6.3)}" width="${7.8 * U}" height="${6.0 * U}" rx="6" fill="#FEF3C7" stroke="#5B6178"/>`);
  c.napis([5.9, 5.6], "formalno (usted)", "s-txt-b", 0, 5, "middle"); c.napis([15.8, 5.6], "neformalno (tú)", "s-txt-b", 0, 5, "middle");
  const L = [["Estimados señores: / Estimada señora:", "Querida Ana: / Querido Juan:"], ["Me dirijo a ustedes porque …", "¡Gracias por tu correo!"], ["Les agradecería que …", "¿Puedes …?"], ["Quedo a la espera de su respuesta.", "¡Escríbeme pronto!"], ["Atentamente / Un cordial saludo", "Un abrazo / Besos"]];
  L.forEach(([a, b], i) => {
    c.napis([0.8, 4.6 - i * 0.9], a, "s-txt-k1", 0, 5, "start");
    c.napis([12.4, 4.6 - i * 0.9], b, "s-txt-k4", 0, 5, "start");
  });
  return c.svg("Formalno in neformalno pismo v španščini");
};

risbe.por_para = () => {
  const c = platno("pr-pp-es", { x0: 0, x1: 20, y0: 0, y1: 6.0, u: 24, osi: false });
  const U = 24;
  c.d(`<rect x="${c.X(8.2)}" y="${c.Y(3.6)}" width="${3.6 * U}" height="${1.6 * U}" rx="8" fill="#F1F5F9" stroke="#5B6178"/>`);
  c.napis([10, 2.8], "dejanje", "s-txt-b", 0, 5, "middle");
  c.d(`<line class="s-k2" x1="${c.X(2.2)}" y1="${c.Y(2.8)}" x2="${c.X(8.1)}" y2="${c.Y(2.8)}" marker-end="url(#pr-pp-es-p)"/>`);
  c.d(`<line class="s-k1" x1="${c.X(11.9)}" y1="${c.Y(2.8)}" x2="${c.X(17.8)}" y2="${c.Y(2.8)}" marker-end="url(#pr-pp-es-p)"/>`);
  c.napis([5.1, 2.8], "POR", "s-txt-k2", 0, -8, "middle"); c.napis([14.9, 2.8], "PARA", "s-txt-k1", 0, -8, "middle");
  c.napis([5.1, 5.4], "od kod pride: vzrok, pot,", "s-txt-k2", 0, 5, "middle");
  c.napis([5.1, 4.7], "zamenjava, čas, sredstvo", "s-txt-k2", 0, 5, "middle");
  c.napis([14.9, 5.4], "kam gre: namen, cilj,", "s-txt-k1", 0, 5, "middle");
  c.napis([14.9, 4.7], "prejemnik, rok", "s-txt-k1", 0, 5, "middle");
  c.napis([5.1, 1.4], "Gracias por todo.", "s-txt-muted", 0, 5, "middle"); c.napis([5.1, 0.6], "Paso por el parque.", "s-txt-muted", 0, 5, "middle");
  c.napis([14.9, 1.4], "Es para ti.", "s-txt-muted", 0, 5, "middle"); c.napis([14.9, 0.6], "Estudio para aprobar.", "s-txt-muted", 0, 5, "middle");
  return c.svg("Por in para");
};

risbe.verbos_bota = () => {
  const c = platno("pr-vb", { x0: 0, x1: 20, y0: 0, y1: 5.2, u: 24, osi: false });
  const U = 24, w = 4.2, h = 1.3;
  const t = [[["yo", "puedo"], ["nosotros", "podemos"]], [["tú", "puedes"], ["vosotros", "podéis"]], [["él/ella", "puede"], ["ellos", "pueden"]]];
  c.d(`<path d="M${c.X(0.6)},${c.Y(4.9)} L${c.X(0.6 + w)},${c.Y(4.9)} L${c.X(0.6 + w)},${c.Y(4.9 - 2 * h)} L${c.X(0.6 + 2 * w)},${c.Y(4.9 - 2 * h)} L${c.X(0.6 + 2 * w)},${c.Y(4.9 - 3 * h)} L${c.X(0.6)},${c.Y(4.9 - 3 * h)} Z" fill="#FEF3C7" stroke="#B45309" stroke-width="2.5"/>`);
  t.forEach((r, j) => r.forEach(([o, f], i) => {
    const x = 0.6 + i * w, y = 4.9 - j * h;
    c.d(`<rect x="${c.X(x)}" y="${c.Y(y)}" width="${w * U}" height="${h * U}" fill="none" stroke="#C9CCD6"/>`);
    c.napis([x + w / 2, y - 0.45], o, "s-txt-muted", 0, 5, "middle");
    c.napis([x + w / 2, y - 0.95], f, (j === 2 || i === 0) ? "s-txt-k4" : "s-txt-k1", 0, 5, "middle");
  }));
  c.napis([10.0, 4.4], "»čevelj«: menjava samoglasnika", "s-txt-k4", 0, 5, "start");
  c.napis([10.0, 3.6], "o → ue: poder, dormir, jugar (u)", "s-txt-b", 0, 5, "start");
  c.napis([10.0, 2.9], "e → ie: querer, preferir", "s-txt-b", 0, 5, "start");
  c.napis([10.0, 2.2], "e → i: pedir, repetir", "s-txt-b", 0, 5, "start");
  c.napis([10.0, 1.2], "nosotros, vosotros: brez menjave", "s-txt-k1", 0, 5, "start");
  return c.svg("Glagoli z menjavo samoglasnika");
};

risbe.pasado_trak = () => {
  const c = platno("pr-pst", { x0: 0, x1: 20, y0: 0, y1: 7.0, u: 24, osi: false });
  const U = 24, N = 16.5;
  c.d(`<line class="s-os" x1="${c.X(0.4)}" y1="${c.Y(1.6)}" x2="${c.X(19.6)}" y2="${c.Y(1.6)}" marker-end="url(#pr-pst-p)"/>`);
  c.crta([N, 1.2], [N, 6.8], "s-pom");
  c.napis([N, 1.6], "HOY", "s-txt-b", 0, 18, "middle");
  c.crta([3.0, 1.6], [3.0, 4.6], "s-k2"); c.crta([8.5, 1.6], [8.5, 4.6], "s-k1");
  c.d(`<rect x="${c.X(1.0)}" y="${c.Y(2.6)}" width="${10.0 * U}" height="${0.7 * U}" rx="4" fill="#FEF3C7" stroke="#D97706"/>`);
  c.napis([6.0, 2.25], "imperfecto: ozadje, navada", "s-txt-k4", 0, 5, "middle");
  c.tocka([3.0, 1.6], "s-tocka"); 
  c.napis([3.0, 5.0], "pluscuamperfecto", "s-txt-k2", 0, -4, "middle"); c.napis([3.0, 5.0], "ya había salido", "s-txt-muted", 0, 12, "middle");
  c.tocka([8.5, 1.6], "s-tocka"); 
  c.napis([8.5, 5.0], "indefinido: dogodek", "s-txt-k1", 0, -4, "middle"); c.napis([8.5, 5.0], "sonó el teléfono", "s-txt-muted", 0, 12, "middle");
  c.d(`<path class="s-k3" d="M${c.X(13.0)},${c.Y(1.6)} Q${c.X(14.75)},${c.Y(3.4)} ${c.X(N)},${c.Y(1.6)}" fill="none"/>`);
  c.napis([14.4, 4.3], "perfecto", "s-txt-k3", 0, -4, "middle"); c.napis([14.4, 4.3], "hoy he comido", "s-txt-muted", 0, 12, "middle");
  return c.svg("Pretekli časi v španščini na časovnem traku");
};

risbe.verdadero_falso = () => {
  const c = platno("pr-vdf", { x0: 0, x1: 20, y0: 0, y1: 6.6, u: 24, osi: false });
  const U = 24;
  const box = (x, y, w, f, t, k) => {
    c.d(`<rect x="${c.X(x - w / 2)}" y="${c.Y(y + 0.55)}" width="${w * U}" height="${1.1 * U}" rx="6" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x, y], t, k, 0, 5, "middle");
  };
  const pus = (a, b) => c.d(`<line class="s-pom" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-vdf-p)"/>`);
  box(10, 5.8, 9.0, "#F1F5F9", "trditev: podčrtaj ključne besede", "s-txt-b");
  box(10, 3.9, 9.0, "#F1F5F9", "poišči mesto v besedilu", "s-txt-b");
  pus([10, 5.2], [10, 4.5]);
  [[5.0, "#DCFCE7", "vse se ujema", "verdadero (V)", "s-txt-k3"], [15.0, "#FEE2E2", "ena podrobnost ne", "falso (F)", "s-txt-k2"]].forEach(([x, f, t, o, k]) => {
    pus([10, 3.3], [x, 2.2]);
    box(x, 1.6, 9.0, f, t + " → " + o, k);
  });
  c.napis([10, 0.35], "pazi na podrobnosti: čas, kraj, število, nikalnice", "s-txt-muted", 0, 5, "middle");
  return c.svg("Verdadero ali falso");
};

risbe.ser_estar = () => {
  const c = platno("pr-se", { x0: 0, x1: 20, y0: 0, y1: 6.8, u: 24, osi: false });
  const U = 24;
  c.d(`<rect x="${c.X(0.3)}" y="${c.Y(6.5)}" width="${9.5 * U}" height="${4.6 * U}" rx="6" fill="#E0E7FF" stroke="#5B6178"/>`);
  c.d(`<rect x="${c.X(10.2)}" y="${c.Y(6.5)}" width="${9.5 * U}" height="${4.6 * U}" rx="6" fill="#FEF3C7" stroke="#5B6178"/>`);
  c.napis([5.05, 5.8], "SER: kaj kdo je", "s-txt-b", 0, 5, "middle"); c.napis([14.95, 5.8], "ESTAR: kje, kako je zdaj", "s-txt-b", 0, 5, "middle");
  const L = [["poklic, identiteta: es médico", "lega: está en casa"], ["izvor: es de Madrid", "stanje: está cansado"], ["lastnost: es alto", "rezultat: está abierta"], ["ura, dogodek: son las tres", "estar + gerundio"]];
  L.forEach(([a, b], i) => {
    c.napis([0.7, 4.9 - i * 0.85], a, "s-txt-k1", 0, 5, "start");
    c.napis([10.6, 4.9 - i * 0.85], b, "s-txt-k4", 0, 5, "start");
  });
  c.napis([10, 1.1], "es listo = pameten · está listo = pripravljen", "s-txt-k2", 0, 5, "middle");
  c.napis([10, 0.35], "hay + nedoločeno (hay un banco) · estar + določeno (el banco está)", "s-txt-muted", 0, 5, "middle");
  return c.svg("Ser ali estar");
};

risbe.subjuntivo_odlocitev = () => {
  const c = platno("pr-sbj", { x0: 0, x1: 20, y0: 0, y1: 6.6, u: 24, osi: false });
  const U = 24;
  const box = (x, y, w, f, t, k) => {
    c.d(`<rect x="${c.X(x - w / 2)}" y="${c.Y(y + 0.55)}" width="${w * U}" height="${1.1 * U}" rx="6" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x, y], t, k, 0, 5, "middle");
  };
  const pus = (a, b) => c.d(`<line class="s-pom" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-sbj-p)"/>`);
  box(10, 5.8, 11.0, "#F1F5F9", "glagol / veznik + que, cuando, para que", "s-txt-b");
  [[3.4, "#DCFCE7", "trditev, gotovost", "indikativ", "s-txt-k3"], [10, "#FEF3C7", "želja, čustvo, dvom", "subjuntivo", "s-txt-k4"], [16.6, "#E0E7FF", "isti osebek", "nedoločnik", "s-txt-k1"]].forEach(([x, f, t, o, k]) => {
    pus([10, 5.2], [x, 4.1]);
    box(x, 3.5, 6.2, f, t, "s-txt-b");
    c.napis([x, 2.4], "→ " + o, k, 0, 5, "middle");
  });
  c.napis([3.4, 1.5], "creo que es", "s-txt-muted", 0, 5, "middle");
  c.napis([10, 1.5], "quiero que vengas", "s-txt-muted", 0, 5, "middle");
  c.napis([16.6, 1.5], "quiero venir", "s-txt-muted", 0, 5, "middle");
  c.napis([10, 0.4], "tudi: no creo que, cuando + prihodnost, para que, ojalá", "s-txt-k2", 0, 5, "middle");
  return c.svg("Indikativ, subjuntivo ali nedoločnik");
};

risbe.partes_imagen = () => {
  const c = platno("pr-pim", { x0: 0, x1: 20, y0: 0, y1: 7.0, u: 24, osi: false });
  const U = 24;
  c.d(`<rect x="${c.X(0.5)}" y="${c.Y(6.8)}" width="${10.4 * U}" height="${6.6 * U}" rx="4" fill="#F8FAFC" stroke="#5B6178" stroke-width="2"/>`);
  c.crta([4.0, 6.8], [4.0, 0.2]); c.crta([7.4, 6.8], [7.4, 0.2]);
  c.crta([0.5, 4.6], [10.9, 4.6]); c.crta([0.5, 2.4], [10.9, 2.4]);
  c.napis([5.7, 5.7], "al fondo", "s-txt-k1", 0, 5, "middle");
  c.napis([5.7, 3.5], "en el centro", "s-txt-k3", 0, 5, "middle");
  c.napis([5.7, 1.3], "en primer plano", "s-txt-k2", 0, 5, "middle");
  c.napis([2.25, 3.85], "a la", "s-txt-k4", 0, 5, "middle"); c.napis([2.25, 3.15], "izquierda", "s-txt-k4", 0, 5, "middle");
  c.napis([9.15, 3.85], "a la", "s-txt-k4", 0, 5, "middle"); c.napis([9.15, 3.15], "derecha", "s-txt-k4", 0, 5, "middle");
  const v = ["1 kraj", "En la imagen se ve …", "2 ljudje, dejanja", "Una mujer está + gerundio", "3 ugibanje", "Parece que …, Quizás …", "4 tema in mnenje", "En mi opinión …"];
  v.forEach((t, i) => c.napis([11.5, 6.4 - i * 0.8], t, i % 2 ? "s-txt-muted" : "s-txt-b", 0, 5, "start"));
  return c.svg("Deli slike in vrstni red opisa v španščini");
};

risbe.orden_pronombres = () => {
  const c = platno("pr-opr", { x0: 0, x1: 20, y0: 0, y1: 6.4, u: 24, osi: false });
  const U = 24;
  const box = (x, y, w, h, f, n, s, k) => {
    c.d(`<rect x="${c.X(x)}" y="${c.Y(y)}" width="${w * U}" height="${h * U}" rx="6" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x + w / 2, y - 0.55], n, "s-txt-b", 0, 5, "middle");
    s.forEach((t, i) => c.napis([x + w / 2, y - 1.35 - i * 0.7], t, k, 0, 5, "middle"));
  };
  box(0.4, 6.1, 6.2, 3.3, "#E0E7FF", "1 komu? (posredni)", ["me, te, nos, os", "le, les → se"], "s-txt-k1");
  box(7.0, 6.1, 5.6, 3.3, "#FEF3C7", "2 kaj? (neposredni)", ["lo, la", "los, las"], "s-txt-k4");
  box(13.0, 6.1, 6.6, 3.3, "#DCFCE7", "3 spregani glagol", ["doy", "he dado"], "s-txt-k3");
  c.napis([10, 1.9], "Se lo doy.  No nos la digas.", "s-txt-b", 0, 5, "middle");
  c.napis([10, 1.0], "pripni: nedoločnik, gerundij, trdilni velelnik", "s-txt-k2", 0, 5, "middle");
  c.napis([10, 0.3], "dárselo · preparándosela · cómpraselo (naglas!)", "s-txt-muted", 0, 5, "middle");
  return c.svg("Vrstni red predmetnih zaimkov");
};

risbe.antigona_spor = () => {
  const c = platno("pr-ant", { x0: 0, x1: 20, y0: 0, y1: 6.6, u: 24, osi: false });
  const U = 24;
  const box = (x, y, w, f, a, b, k) => {
    c.d(`<rect x="${c.X(x - w / 2)}" y="${c.Y(y + 0.9)}" width="${w * U}" height="${1.8 * U}" rx="6" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x, y + 0.3], a, "s-txt-b", 0, 5, "middle"); c.napis([x, y - 0.4], b, k, 0, 5, "middle");
  };
  const pus = (a, b, k) => c.d(`<line class="${k}" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-ant-p)"/>`);
  box(10, 5.4, 7.0, "#F1F5F9", "Polinejk (izdajalec)", "mrtev pred Tebami", "s-txt-muted");
  box(3.6, 2.8, 6.8, "#DCFCE7", "ANTIGONA", "božji zakon: pokop", "s-txt-k3");
  box(16.4, 2.8, 6.8, "#E0E7FF", "KREON", "državni zakon: prepoved", "s-txt-k1");
  pus([7.4, 4.6], [5.0, 3.8], "s-k3"); pus([12.6, 4.6], [15.0, 3.8], "s-k1");
  c.d(`<line class="s-k2" x1="${c.X(7.2)}" y1="${c.Y(2.8)}" x2="${c.X(12.8)}" y2="${c.Y(2.8)}" stroke-dasharray="5 4"/>`);
  c.napis([10, 2.8], "spor", "s-txt-k2", 0, -6, "middle");
  c.napis([10, 0.9], "tragična krivda → propad (Antigona, Hajmon, Evridika) → katarza", "s-txt-k2", 0, 5, "middle");
  c.napis([10, 0.2], "tragedija: zasnova, zaplet, vrh, razplet, razsnova", "s-txt-muted", 0, 5, "middle");
  return c.svg("Spor v Sofoklejevi Antigoni");
};

risbe.uradni_dopis = () => {
  const c = platno("pr-ud", { x0: 0, x1: 20, y0: 0, y1: 7.4, u: 24, osi: false });
  const U = 24;
  c.d(`<rect x="${c.X(0.4)}" y="${c.Y(7.2)}" width="${10.2 * U}" height="${7.0 * U}" rx="3" fill="#FFFFFF" stroke="#5B6178" stroke-width="1.5"/>`);
  const v = [[0.9, 6.6, "start", "Ana Kos, Gubčeva 3, Celje", 1], [10.1, 5.9, "end", "Celje, 4. 3. 2027", 2], [0.9, 5.2, "start", "Gimnazija Celje, ravnatelj", 3], [0.9, 4.4, "start", "Zadeva: Prošnja za …", 4], [0.9, 3.7, "start", "Spoštovani!", 5], [0.9, 3.0, "start", "kaj, zakaj, kaj prosim …", 6], [0.9, 1.6, "start", "Lep pozdrav,", 7], [10.1, 1.0, "end", "Ana Kos (podpis)", 8], [0.9, 0.5, "start", "Priloga: …", 9]];
  v.forEach(([x, y, a, t, n]) => c.napis([x, y], t, n === 4 || n === 6 ? "s-txt-b" : "s-txt-k1", 0, 5, a));
  c.d(`<line class="s-pom" x1="${c.X(0.9)}" y1="${c.Y(2.4)}" x2="${c.X(9.6)}" y2="${c.Y(2.4)}"/>`);
  const o = ["1 sporočevalec", "2 kraj in datum (desno)", "3 naslovnik", "4 zadeva", "5 nagovor", "6 jedro: dejstva, prošnja", "7 pozdrav", "8 podpis", "9 priloge"];
  o.forEach((t, i) => c.napis([11.2, 6.7 - i * 0.74], t, i === 3 || i === 5 ? "s-txt-k2" : "s-txt-muted", 0, 5, "start"));
  return c.svg("Zgradba uradnega dopisa");
};

risbe.pomenska_razmerja = () => {
  const c = platno("pr-pr", { x0: 0, x1: 20, y0: 0, y1: 6.8, u: 24, osi: false });
  const U = 24;
  const box = (x, y, w, f, t, k) => {
    c.d(`<rect x="${c.X(x - w / 2)}" y="${c.Y(y + 0.5)}" width="${w * U}" height="${1.0 * U}" rx="6" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x, y], t, k, 0, 5, "middle");
  };
  const pus = (a, b) => c.d(`<line class="s-pom" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-pr-p)"/>`);
  box(5.2, 6.0, 6.4, "#E0E7FF", "sadje (nadpomenka)", "s-txt-b");
  [[1.8, "jabolko"], [5.2, "hruška"], [8.6, "sliva"]].forEach(([x, t]) => { pus([5.2, 5.5], [x, 4.3]); box(x, 3.8, 3.0, "#FFFFFF", t, "s-txt-k1"); });
  c.napis([5.2, 2.7], "podpomenke (sopodpomenke)", "s-txt-muted", 0, 5, "middle");
  box(15.0, 6.0, 8.6, "#DCFCE7", "lep = čeden (sopomenki)", "s-txt-k3");
  box(15.0, 4.6, 8.6, "#FEE2E2", "vroč ↔ mrzel (protipomenki)", "s-txt-k2");
  box(15.0, 3.2, 8.6, "#FEF3C7", "kos: ptica / del (istoglasnici)", "s-txt-k4");
  c.napis([10, 1.6], "večpomenka: pomeni povezani (krilo ptice, letala, oblačila)", "s-txt-b", 0, 5, "middle");
  c.napis([10, 0.7], "istoglasnica: enaka oblika, nepovezan pomen", "s-txt-muted", 0, 5, "middle");
  return c.svg("Pomenska razmerja med besedami");
};

risbe.zgradba_eseja_slo = () => {
  const c = platno("pr-zes", { x0: 0, x1: 20, y0: 0, y1: 8.0, u: 24, osi: false });
  const U = 24;
  const r = [[7.8, "#E0E7FF", "Uvod", "tema, oba dela, teza", "»Oba junaka …«"], [6.3, "#F1F5F9", "Jedro 1", "vprašanje 1–2 + zgled", "»Antigona se upre …«"], [4.8, "#F1F5F9", "Jedro 2", "primerjava po merilih", "»Za razliko od …«"], [3.3, "#FEF3C7", "Jedro 3", "presoja: trditev + razlog", "»Upor je zmaga, ker …«"], [1.8, "#DCFCE7", "Sklep", "aktualizacija, povzetek", "»Tudi danes …«"]];
  r.forEach(([y, f, t, a, b]) => {
    c.d(`<rect x="${c.X(0.3)}" y="${c.Y(y)}" width="${19.4 * U}" height="${1.25 * U}" rx="5" fill="${f}" stroke="#5B6178"/>`);
    c.napis([0.8, y - 0.62], t, "s-txt-b", 0, 5, "start");
    c.napis([5.4, y - 0.62], a, "s-txt-k3", 0, 5, "start");
    c.napis([19.2, y - 0.62], b, "s-txt-k1", 0, 5, "end");
  });
  c.napis([10, 0.15], "vsaj 700 besed · 120 minut: načrt 15, pisanje 90, pregled 15", "s-txt-muted", 0, 2, "middle");
  return c.svg("Zgradba šolskega eseja");
};

risbe.albatros = () => {
  const c = platno("pr-alb", { x0: 0, x1: 20, y0: 0, y1: 6.4, u: 24, osi: false });
  const U = 24;
  const box = (x, y, w, f, a, b, k) => {
    c.d(`<rect x="${c.X(x - w / 2)}" y="${c.Y(y + 0.9)}" width="${w * U}" height="${1.8 * U}" rx="6" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x, y + 0.3], a, "s-txt-b", 0, 5, "middle"); c.napis([x, y - 0.4], b, k, 0, 5, "middle");
  };
  const pus = (a, b) => c.d(`<line class="s-pom" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-alb-p)"/>`);
  box(4.6, 5.0, 8.4, "#E0E7FF", "albatros v zraku", "vladar neba, svoboden", "s-txt-k1");
  box(4.6, 2.2, 8.4, "#FEE2E2", "albatros na krovu", "neroden, mornarji ga mučijo", "s-txt-k2");
  pus([4.6, 4.1], [4.6, 3.1]);
  box(15.4, 5.0, 8.4, "#DCFCE7", "pesnik v svetu duha", "vzvišen, ustvarja", "s-txt-k3");
  box(15.4, 2.2, 8.4, "#FEF3C7", "pesnik med ljudmi", "nerazumljen, zasmehovan", "s-txt-k4");
  pus([15.4, 4.1], [15.4, 3.1]);
  c.napis([10, 5.0], "=", "s-txt-b", 0, 5, "middle"); c.napis([10, 2.2], "=", "s-txt-b", 0, 5, "middle");
  c.napis([10, 0.4], "simbol: stvar nakaže, ne opiše (Baudelaire, Rože zla)", "s-txt-muted", 0, 5, "middle");
  return c.svg("Simbol v Baudelairovem Albatrosu");
};

risbe.onjegin_zrcalo = () => {
  const c = platno("pr-onj", { x0: 0, x1: 20, y0: 0, y1: 6.2, u: 24, osi: false });
  const U = 24;
  const box = (x, y, w, f, a, b, k) => {
    c.d(`<rect x="${c.X(x - w / 2)}" y="${c.Y(y + 0.9)}" width="${w * U}" height="${1.8 * U}" rx="6" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x, y + 0.3], a, "s-txt-b", 0, 5, "middle"); c.napis([x, y - 0.4], b, k, 0, 5, "middle");
  };
  const pus = (a, b, k) => c.d(`<line class="${k}" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-onj-p)"/>`);
  c.napis([4.6, 5.8], "začetek: na podeželju", "s-txt-muted", 0, 5, "middle"); c.napis([15.4, 5.8], "konec: v Peterburgu", "s-txt-muted", 0, 5, "middle");
  box(4.6, 4.3, 8.4, "#FEF3C7", "Tatjana piše pismo", "izpove ljubezen", "s-txt-k4");
  box(4.6, 1.7, 8.4, "#E0E7FF", "Onjegin jo zavrne", "pridiga o zakonu", "s-txt-k1");
  pus([4.6, 3.4], [4.6, 2.6], "s-pom");
  box(15.4, 4.3, 8.4, "#E0E7FF", "Onjegin piše pismo", "zdaj ljubi on", "s-txt-k1");
  box(15.4, 1.7, 8.4, "#FEF3C7", "Tatjana ga zavrne", "ostane zvesta možu", "s-txt-k4");
  pus([15.4, 3.4], [15.4, 2.6], "s-pom");
  c.d(`<line class="s-k2" x1="${c.X(10)}" y1="${c.Y(5.4)}" x2="${c.X(10)}" y2="${c.Y(0.6)}" stroke-dasharray="5 4"/>`);
  c.napis([10, 0.25], "zrcalna zgradba · odvečni človek", "s-txt-k2", 0, 5, "middle");
  return c.svg("Zrcalna zgradba Jevgenija Onjegina");
};

risbe.glasovi_drevo = () => {
  const c = platno("pr-gd", { x0: 0, x1: 20, y0: 0, y1: 7.0, u: 24, osi: false });
  const U = 24;
  const box = (x, y, w, f, t, k) => {
    c.d(`<rect x="${c.X(x - w / 2)}" y="${c.Y(y + 0.5)}" width="${w * U}" height="${1.0 * U}" rx="6" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x, y], t, k, 0, 5, "middle");
  };
  const pus = (a, b) => c.d(`<line class="s-pom" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-gd-p)"/>`);
  box(10, 6.3, 4.6, "#F1F5F9", "glasovi", "s-txt-b");
  pus([10, 5.8], [4.2, 5.0]); pus([10, 5.8], [14.0, 5.0]);
  box(4.2, 4.5, 7.4, "#FEF3C7", "samoglasniki (8)", "s-txt-k4");
  c.napis([4.2, 3.5], "i, é, ê, a, ó, ô, u, ə", "s-txt-k4", 0, 5, "middle");
  box(14.0, 4.5, 6.0, "#E0E7FF", "soglasniki", "s-txt-k1");
  pus([14.0, 4.0], [11.3, 3.0]); pus([14.0, 4.0], [16.8, 3.0]);
  box(11.3, 2.5, 4.8, "#DCFCE7", "zvočniki", "s-txt-k3");
  c.napis([11.3, 1.5], "m, n, r, l, v, j", "s-txt-k3", 0, 5, "middle");
  box(16.8, 2.5, 5.6, "#FEE2E2", "nezvočniki", "s-txt-k2");
  c.napis([16.8, 1.5], "b–p, d–t, g–k", "s-txt-k2", 0, 5, "middle"); c.napis([16.8, 0.8], "z–s, ž–š, dž–č", "s-txt-k2", 0, 5, "middle");
  c.napis([0.3, 2.3], "nezveneči:", "s-txt-muted", 0, 5, "start"); c.napis([0.3, 1.6], "»pTiČKa SuŠeC Fant Hoče«", "s-txt-muted", 0, 5, "start");
  c.napis([0.3, 0.6], "sladko [slatko]", "s-txt-muted", 0, 5, "start");
  return c.svg("Razvrstitev glasov");
};

risbe.sporazumevalni_model = () => {
  const c = platno("pr-spm", { x0: 0, x1: 20, y0: 0, y1: 5.6, u: 24, osi: false });
  const U = 24;
  c.d(`<rect x="${c.X(0.2)}" y="${c.Y(5.4)}" width="${19.6 * U}" height="${5.2 * U}" rx="8" fill="#F8FAFC" stroke="#C9CCD6" stroke-dasharray="5 4"/>`);
  c.napis([0.6, 4.9], "okoliščine: kraj, čas, odnos, namen", "s-txt-muted", 0, 5, "start");
  const box = (x, y, w, f, a, b, k) => {
    c.d(`<rect x="${c.X(x - w / 2)}" y="${c.Y(y + 0.8)}" width="${w * U}" height="${1.6 * U}" rx="6" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x, y + 0.25], a, "s-txt-b", 0, 5, "middle"); c.napis([x, y - 0.4], b, k, 0, 5, "middle");
  };
  box(3.4, 3.0, 5.4, "#E0E7FF", "sporočevalec", "tvori", "s-txt-k1");
  box(10, 3.0, 5.4, "#FEF3C7", "besedilo", "prenosnik", "s-txt-k4");
  box(16.6, 3.0, 5.4, "#DCFCE7", "naslovnik", "sprejme", "s-txt-k3");
  const pus = (a, b, k) => c.d(`<line class="${k}" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-spm-p)"/>`);
  pus([6.1, 3.0], [7.3, 3.0], "s-pom"); pus([12.7, 3.0], [13.9, 3.0], "s-pom");
  c.d(`<path class="s-k2" d="M${c.X(16.6)},${c.Y(2.2)} Q${c.X(10)},${c.Y(0.2)} ${c.X(3.4)},${c.Y(2.2)}" fill="none" stroke-dasharray="5 4" marker-end="url(#pr-spm-p)"/>`);
  c.napis([10, 0.45], "dvogovorno: vlogi se zamenjata", "s-txt-k2", 0, 5, "middle");
  return c.svg("Sporazumevalni dejavniki");
};

risbe.zvrsti_lestvica = () => {
  const c = platno("pr-zvl", { x0: 0, x1: 20, y0: 0, y1: 6.6, u: 24, osi: false });
  const U = 24;
  const r = [[5.8, 17.0, "#E0E7FF", "knjižni zborni", "Ali boš prišel jutri?", "s-txt-k1"], [4.5, 15.6, "#DBEAFE", "knjižni pogovorni", "A boš prišel jutri?", "s-txt-k1"], [3.2, 14.2, "#FEF3C7", "pokrajinski pogovorni", "A boš pršu jutr?", "s-txt-k4"], [1.9, 12.8, "#FEE2E2", "narečje", "krajevno omejeno", "s-txt-k2"]];
  r.forEach(([y, w, f, a, b, k]) => {
    c.d(`<rect x="${c.X(0.3)}" y="${c.Y(y)}" width="${w * U}" height="${1.1 * U}" rx="5" fill="${f}" stroke="#5B6178"/>`);
    c.napis([0.7, y - 0.55], a, "s-txt-b", 0, 5, "start");
    c.napis([w - 0.1, y - 0.55], b, k, 0, 5, "end");
  });
  c.d(`<line class="s-pom" x1="${c.X(18.9)}" y1="${c.Y(1.0)}" x2="${c.X(18.9)}" y2="${c.Y(5.6)}" marker-end="url(#pr-zvl-p)"/>`);
  c.napis([18.9, 5.8], "javno", "s-txt-muted", 0, -2, "middle");
  c.napis([18.9, 0.8], "domače", "s-txt-muted", 0, 8, "middle");
  c.napis([0.3, 0.3], "ob strani: sleng, žargon, argo (interesne govorice)", "s-txt-muted", 0, 5, "start");
  return c.svg("Zvrsti od uradnega do domačega");
};

risbe.tri_enote = () => {
  const c = platno("pr-te", { x0: 0, x1: 20, y0: 0, y1: 5.4, u: 24, osi: false });
  const U = 24;
  const r = [[3.4, "#E0E7FF", "KRAJ", "en prostor", "Trojzen (Fedra)", "s-txt-k1"], [10, "#FEF3C7", "ČAS", "največ en dan", "24 ur", "s-txt-k4"], [16.6, "#DCFCE7", "DEJANJE", "ena zgodba", "brez stranskih", "s-txt-k3"]];
  r.forEach(([x, f, a, b, d, k]) => {
    c.d(`<rect x="${c.X(x - 3.0)}" y="${c.Y(5.1)}" width="${6.0 * U}" height="${3.2 * U}" rx="8" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x, 4.3], a, "s-txt-b", 0, 5, "middle");
    c.napis([x, 3.4], b, k, 0, 5, "middle");
    c.napis([x, 2.6], d, "s-txt-muted", 0, 5, "middle");
  });
  c.napis([10, 1.2], "klasicistična drama: 5 dejanj, verz, razum nad strastjo", "s-txt-k2", 0, 5, "middle");
  c.napis([10, 0.4], "vzor: Aristotel in antična tragedija", "s-txt-muted", 0, 5, "middle");
  return c.svg("Pravilo treh enot");
};

risbe.lepa_vida = () => {
  const c = platno("pr-lv", { x0: 0, x1: 20, y0: 0, y1: 5.2, u: 24, osi: false });
  const U = 24;
  const box = (x, f, a, b, d, k) => {
    c.d(`<rect x="${c.X(x - 2.9)}" y="${c.Y(4.9)}" width="${5.8 * U}" height="${2.8 * U}" rx="6" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x, 4.2], a, "s-txt-b", 0, 5, "middle"); c.napis([x, 3.4], b, k, 0, 5, "middle"); c.napis([x, 2.7], d, "s-txt-muted", 0, 5, "middle");
  };
  const pus = (a, b) => c.d(`<line class="s-pom" x1="${c.X(a)}" y1="${c.Y(3.5)}" x2="${c.X(b)}" y2="${c.Y(3.5)}" marker-end="url(#pr-lv-p)"/>`);
  box(3.1, "#DCFCE7", "doma", "bolan otrok, star mož", "pere ob morju", "s-txt-k3");
  box(10, "#FEF3C7", "zamorec", "obljubi zdravilo", "odpelje jo z ladjo", "s-txt-k4");
  box(16.9, "#FEE2E2", "Španija", "dojilja na dvoru", "sonce: doma žalost", "s-txt-k2");
  pus(6.1, 7.0); pus(13.0, 13.9);
  c.napis([10, 1.3], "hrepenenje po boljšem → izguba doma → hrepenenje nazaj", "s-txt-k1", 0, 5, "middle");
  c.napis([10, 0.45], "ženska balada · ljudska pesem v več kot 20 različicah", "s-txt-muted", 0, 5, "middle");
  return c.svg("Zgodba Lepe Vide");
};

risbe.trak_1848_1899 = () => {
  const X = (l) => 0.6 + (l - 1846) * (18.6 / 50);
  const c2 = platno("pr-t48", { x0: 0, x1: 20, y0: 0, y1: 6.0, u: 24, osi: false });
  const Y0 = 3.2;
  c2.d(`<line class="s-os" x1="${c2.X(0.3)}" y1="${c2.Y(Y0)}" x2="${c2.X(19.7)}" y2="${c2.Y(Y0)}" marker-end="url(#pr-t48-p)"/>`);
  const d = [[1848, "pomlad narodov", 1, 1, "start", "s-txt-k2"], [1858, "Krpan, Popotovanje", -1, 1, "middle", "s-txt-k1"], [1866, "Deseti brat", 1, 1, "middle", "s-txt-k3"], [1882, "Gregorčič: Poezije", -1, 1, "end", "s-txt-k1"], [1890, "Aškerc: Balade in romance", 1, 1, "end", "s-txt-k4"], [1893, "Kersnik: Jara gospoda", -1, 2, "end", "s-txt-k3"]];
  d.forEach(([l, t, s, n, a, k]) => {
    const x = X(l), h = n === 1 ? 0.9 : 2.1;
    c2.tocka([x, Y0], "s-tocka");
    c2.crta([x, Y0], [x, Y0 + s * h], "s-pom");
    c2.napis([x, Y0 + s * (h + 0.4)], String(l), "s-txt-b", 0, 5, a);
    c2.napis([x, Y0 + s * (h + 1.05)], t, k, 0, 5, a);
  });
  return c2.svg("Ključna dela med romantiko in realizmom");
};

risbe.besedne_vrste = () => {
  const c = platno("pr-bv", { x0: 0, x1: 20, y0: 0, y1: 6.4, u: 24, osi: false });
  const U = 24;
  const box = (x, y, w, f, t, k) => {
    c.d(`<rect x="${c.X(x - w / 2)}" y="${c.Y(y + 0.45)}" width="${w * U}" height="${0.9 * U}" rx="5" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x, y], t, k, 0, 5, "middle");
  };
  const pus = (a, b) => c.d(`<line class="s-pom" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-bv-p)"/>`);
  box(10, 5.8, 5.6, "#F1F5F9", "besedne vrste", "s-txt-b");
  pus([10, 5.35], [5.0, 4.7]); pus([10, 5.35], [15.0, 4.7]);
  box(5.0, 4.2, 9.0, "#E0E7FF", "pregibne (spreminjajo obliko)", "s-txt-k1");
  box(15.0, 4.2, 9.0, "#FEF3C7", "nepregibne", "s-txt-k4");
  const L = [["samostalnik", "kdo? kaj?"], ["pridevnik", "kakšen? kateri? čigav?"], ["zaimek", "namesto imena"], ["števnik", "koliko? kateri po vrsti?"], ["glagol", "kaj dela?"]];
  L.forEach(([a, b], i) => { c.napis([0.8, 3.2 - i * 0.62], a, "s-txt-b", 0, 5, "start"); c.napis([4.4, 3.2 - i * 0.62], b, "s-txt-muted", 0, 5, "start"); });
  const N = [["prislov", "kje? kdaj? kako?"], ["predlog", "pred samostalnikom"], ["veznik", "povezuje stavke"], ["členek", "odnos, poudarek"], ["medmet", "čustvo, posnemanje"]];
  N.forEach(([a, b], i) => { c.napis([10.8, 3.2 - i * 0.62], a, "s-txt-b", 0, 5, "start"); c.napis([14.0, 3.2 - i * 0.62], b, "s-txt-muted", 0, 5, "start"); });
  return c.svg("Besedne vrste");
};

risbe.okvirna_pripoved = () => {
  const c = platno("pr-okp", { x0: 0, x1: 20, y0: 0, y1: 6.0, u: 24, osi: false });
  const U = 24;
  c.d(`<rect x="${c.X(0.3)}" y="${c.Y(5.8)}" width="${12.6 * U}" height="${5.6 * U}" rx="8" fill="#E0E7FF" stroke="#5B6178"/>`);
  c.napis([0.7, 5.25], "okvir: Šeherezada in kralj Šahrijar", "s-txt-b", 0, 5, "start");
  c.napis([0.7, 4.55], "vsako noč zgodba, da preživi do jutra", "s-txt-k1", 0, 5, "start");
  [[1.0, "Aladin"], [4.9, "Ali Baba"], [8.8, "Sindbad"]].forEach(([x, t]) => {
    c.d(`<rect x="${c.X(x)}" y="${c.Y(3.7)}" width="${3.5 * U}" height="${2.6 * U}" rx="6" fill="#FEF3C7" stroke="#5B6178"/>`);
    c.napis([x + 1.75, 2.9], t, "s-txt-k4", 0, 5, "middle");
    c.napis([x + 1.75, 2.0], "vložena", "s-txt-muted", 0, 5, "middle"); c.napis([x + 1.75, 1.45], "zgodba", "s-txt-muted", 0, 5, "middle");
  });
  c.napis([13.5, 4.6], "okvirna pripoved:", "s-txt-b", 0, 5, "start");
  c.napis([13.5, 3.8], "zgodba, ki povezuje", "s-txt-muted", 0, 5, "start");
  c.napis([13.5, 3.2], "druge zgodbe", "s-txt-muted", 0, 5, "start");
  c.napis([13.5, 2.2], "tudi: Dekameron", "s-txt-k2", 0, 5, "start");
  c.napis([13.5, 1.6], "(Boccaccio)", "s-txt-muted", 0, 5, "start");
  return c.svg("Okvirna pripoved v Tisoč in eni noči");
};

risbe.premi_govor = () => {
  const c = platno("pr-pg", { x0: 0, x1: 20, y0: 0, y1: 5.6, u: 24, osi: false });
  const U = 24;
  const vr = [[4.9, "1 spremni stavek spredaj", "Mama je rekla: »Pridi domov.«"], [3.5, "2 spremni stavek zadaj", "»Pridi domov,« je rekla mama."], [2.1, "3 spremni stavek vmes", "»Pridi,« je rekla mama, »večerja je gotova.«"]];
  vr.forEach(([y, a, b], i) => {
    c.d(`<rect x="${c.X(0.3)}" y="${c.Y(y + 0.55)}" width="${19.4 * U}" height="${1.1 * U}" rx="5" fill="${["#E0E7FF", "#FEF3C7", "#DCFCE7"][i]}" stroke="#5B6178"/>`);
    c.napis([0.7, y], a, "s-txt-b", 0, 5, "start");
    c.napis([19.3, y], b, ["s-txt-k1", "s-txt-k4", "s-txt-k3"][i], 0, 5, "end");
  });
  c.napis([10, 0.8], "?, ! ostaneta v narekovaju: »Kje si?« je vprašala.", "s-txt-k2", 0, 5, "middle");
  c.napis([10, 0.15], "piko za govorom spremeni v vejico, spremni stavek z malo", "s-txt-muted", 0, 5, "middle");
  return c.svg("Zapis premega govora");
};

risbe.sonetni_venec = () => {
  const c = platno("pr-sv", { x0: 0, x1: 20, y0: 0, y1: 7.0, u: 24, osi: false });
  const cx = 5.2, cy = 3.5, R = 2.9;
  c.d(`<circle cx="${c.X(cx)}" cy="${c.Y(cy)}" r="${R * 24}" fill="none" stroke="#C9CCD6" stroke-dasharray="4 4"/>`);
  for (let i = 0; i < 14; i++) {
    const a = Math.PI / 2 - i * 2 * Math.PI / 14, x = cx + R * Math.cos(a), y = cy + R * Math.sin(a);
    c.d(`<circle cx="${c.X(x)}" cy="${c.Y(y)}" r="11" fill="#E0E7FF" stroke="#5B6178"/>`);
    c.napis([x, y], String(i + 1), "s-txt-k1", 0, 4, "middle");
  }
  c.d(`<circle cx="${c.X(cx)}" cy="${c.Y(cy)}" r="36" fill="#FEF3C7" stroke="#5B6178"/>`);
  c.napis([cx, cy], "15", "s-txt-b", 0, -2, "middle"); c.napis([cx, cy], "magistrale", "s-txt-k4", 0, 11, "middle");
  const L = [["14 sonetov v krogu:", "s-txt-b"], ["zadnji verz soneta = prvi verz", "s-txt-muted"], ["naslednjega (14. → 1.)", "s-txt-muted"], ["magistrale: prvi verzi 1.–14.", "s-txt-k4"], ["akrostih: PRIMICOVI JULJI", "s-txt-k2"], ["teme: ljubezen, domovina, poezija", "s-txt-k1"]];
  L.forEach(([t, k], i) => c.napis([9.6, 6.2 - i * 0.95], t, k, 0, 5, "start"));
  return c.svg("Zgradba Sonetnega venca");
};

risbe.zoisov_krog = () => {
  const c = platno("pr-zk", { x0: 0, x1: 20, y0: 0, y1: 6.4, u: 24, osi: false });
  const U = 24;
  const box = (x, y, w, f, a, b, k) => {
    c.d(`<rect x="${c.X(x - w / 2)}" y="${c.Y(y + 0.8)}" width="${w * U}" height="${1.6 * U}" rx="6" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x, y + 0.25], a, "s-txt-b", 0, 5, "middle"); c.napis([x, y - 0.4], b, k, 0, 5, "middle");
  };
  const crt = (a, b) => c.d(`<line class="s-pom" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}"/>`);
  box(10, 5.2, 7.4, "#FEF3C7", "Žiga Zois", "mecen, knjižnica, palača", "s-txt-k4");
  crt([10, 4.4], [3.4, 2.9]); crt([10, 4.4], [10, 2.9]); crt([10, 4.4], [16.6, 2.9]);
  box(3.4, 2.1, 6.2, "#E0E7FF", "Vodnik", "Pesme za pokušino", "s-txt-k1");
  box(10, 2.1, 6.2, "#DCFCE7", "Linhart", "Županova Micka", "s-txt-k3");
  box(16.6, 2.1, 6.2, "#FEE2E2", "Kopitar", "slovnica 1808", "s-txt-k2");
  c.napis([10, 0.35], "pred tem Pohlinov krog: Pisanice (1779–1781)", "s-txt-muted", 0, 5, "middle");
  return c.svg("Zoisov krog");
};

risbe.raskolnikov_pot = () => {
  const c = platno("pr-rsk", { x0: 0, x1: 20, y0: 0, y1: 4.8, u: 24, osi: false });
  const U = 24;
  const st = [["teorija", "»izjemni«|ljudje", "#F1F5F9"], ["zločin", "umor|oderuhinje", "#FEE2E2"], ["krivda", "vročica,|strah", "#FEF3C7"], ["priznanje", "spodbuda|Sonje", "#E0E7FF"], ["odrešitev", "Sibirija,|ljubezen", "#DCFCE7"]];
  st.forEach(([a, b, f], i) => {
    const x = 0.3 + i * 3.95;
    c.d(`<rect x="${c.X(x)}" y="${c.Y(4.4)}" width="${3.4 * U}" height="${2.3 * U}" rx="6" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x + 1.7, 3.75], a, "s-txt-b", 0, 5, "middle"); b.split("|").forEach((s, j) => c.napis([x + 1.7, 3.05 - j * 0.6], s, "s-txt-muted", 0, 5, "middle"));
    if (i < 4) c.d(`<line class="s-pom" x1="${c.X(x + 3.45)}" y1="${c.Y(3.4)}" x2="${c.X(x + 3.9)}" y2="${c.Y(3.4)}" marker-end="url(#pr-rsk-p)"/>`);
  });
  c.napis([10, 1.3], "psihološki roman: notranji boj je pomembnejši od zločina", "s-txt-k1", 0, 5, "middle");
  c.napis([10, 0.5], "kazen ni zapor, ampak vest", "s-txt-k2", 0, 5, "middle");
  return c.svg("Raskolnikova pot v Zločinu in kazni");
};

risbe.trak_reformacija = () => {
  const c = platno("pr-trf", { x0: 0, x1: 20, y0: 0, y1: 5.6, u: 24, osi: false });
  c.d(`<line class="s-os" x1="${c.X(2.6)}" y1="${c.Y(5.4)}" x2="${c.X(2.6)}" y2="${c.Y(0.9)}" marker-end="url(#pr-trf-p)"/>`);
  const d = [[1550, "Trubar: Katekizem, Abecednik", "prvi slovenski knjigi", "s-txt-k1"], [1555, "Trubar: Ta evangelij sv. Matevža", "prvi del Biblije", "s-txt-k1"], [1582, "Trubar: Ta celi novi testament", "", "s-txt-k3"], [1584, "Dalmatin: Biblija", "Bohorič: Zimske urice (slovnica)", "s-txt-k2"]];
  d.forEach(([l, t, s, k], i) => {
    const y = 4.9 - i * 1.15;
    c.tocka([2.6, y], "s-tocka");
    c.napis([2.2, y], String(l), "s-txt-b", 0, 5, "end");
    c.napis([3.1, y], t, k, 0, 5, "start");
    if (s) c.napis([12.4, y], s, "s-txt-muted", 0, 5, "start");
  });
  c.napis([10, 0.3], "reformacija: knjige v ljudskem jeziku, začetek knjižne slovenščine", "s-txt-muted", 0, 5, "middle");
  return c.svg("Ključne knjige slovenske reformacije");
};

risbe.sonet_zgradba = () => {
  const c = platno("pr-son", { x0: 0, x1: 20, y0: 0, y1: 6.6, u: 24, osi: false });
  const U = 24;
  const k = [[6.3, 4, "kvartina", "abba", "#E0E7FF", "s-txt-k1"], [4.6, 4, "kvartina", "abba", "#E0E7FF", "s-txt-k1"], [2.9, 3, "tercina", "cdc", "#FEF3C7", "s-txt-k4"], [1.45, 3, "tercina", "dcd", "#FEF3C7", "s-txt-k4"]];
  k.forEach(([y, n, a, r, f, kl]) => {
    const h = n * 0.33;
    c.d(`<rect x="${c.X(0.3)}" y="${c.Y(y)}" width="${8.6 * U}" height="${h * U}" rx="4" fill="${f}" stroke="#5B6178"/>`);
    for (let i = 0; i < n; i++) c.crta([0.8, y - 0.17 - i * 0.33], [6.4, y - 0.17 - i * 0.33], "s-pom");
    c.napis([7.0, y - h / 2], r, kl, 0, 5, "start");
    c.napis([9.4, y - h / 2], a, "s-txt-b", 0, 5, "start");
  });
  c.napis([13.2, 5.6], "14 verzov (4 + 4 + 3 + 3)", "s-txt-b", 0, 5, "start");
  c.napis([13.2, 4.6], "kvartini: zasnova", "s-txt-k1", 0, 5, "start");
  c.napis([13.2, 3.8], "tercini: razrešitev", "s-txt-k4", 0, 5, "start");
  c.napis([13.2, 2.8], "Petrarca → Prešeren", "s-txt-k2", 0, 5, "start");
  c.napis([13.2, 2.0], "jamb, 11-zložnica", "s-txt-muted", 0, 5, "start");
  return c.svg("Zgradba soneta");
};

risbe.s_struktura = () => {
  const c = platno("pr-ss", { x0: 0, x1: 20, y0: 0, y1: 5.6, u: 24, osi: false });
  const U = 24;
  const box = (x, y, t, f, k) => {
    c.d(`<rect x="${c.X(x - 1.1)}" y="${c.Y(y + 0.45)}" width="${2.2 * U}" height="${0.9 * U}" rx="5" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x, y], t, k, 0, 5, "middle");
  };
  box(3.0, 4.6, "S2", "#E0E7FF", "s-txt-b"); box(7.0, 4.6, "S3", "#E0E7FF", "s-txt-b");
  box(3.0, 2.6, "S1", "#FEF3C7", "s-txt-b"); box(7.0, 2.6, "S4", "#FEF3C7", "s-txt-b");
  const pus = (a, b, k) => c.d(`<line class="${k}" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-ss-p)"/>`);
  c.d(`<line class="s-k3" x1="${c.X(4.1)}" y1="${c.Y(4.6)}" x2="${c.X(5.9)}" y2="${c.Y(4.6)}"/>`);
  c.napis([5.0, 4.6], "+", "s-txt-k3", 0, -6, "middle");
  pus([3.0, 3.05], [3.0, 4.1], "s-k1"); pus([7.0, 3.05], [7.0, 4.1], "s-k1");
  c.napis([5.0, 1.4], "S1 → S2 + S3 ← S4", "s-txt-b", 0, 5, "middle");
  c.napis([10.2, 4.8], "nadredni zgoraj, priredje: +", "s-txt-k3", 0, 5, "start");
  c.napis([10.2, 4.0], "odvisnik spodaj, puščica gor", "s-txt-k1", 0, 5, "start");
  c.napis([10.2, 3.2], "vrsta odvisnika: vprašanje iz", "s-txt-muted", 0, 5, "start");
  c.napis([10.2, 2.6], "nadrednega stavka (kdo? kaj?", "s-txt-muted", 0, 5, "start");
  c.napis([10.2, 2.0], "kdaj? zakaj? kateri?)", "s-txt-muted", 0, 5, "start");
  c.napis([10, 0.4], "Ko je zazvonilo, smo vstali in odšli, ker je bil odmor.", "s-txt-k2", 0, 5, "middle");
  return c.svg("S-struktura povedi");
};

risbe.smole_antigona = () => {
  const c = platno("pr-sma", { x0: 0, x1: 20, y0: 0, y1: 6.4, u: 24, osi: false });
  const cx = 6.0, cy = 3.3;
  c.d(`<circle cx="${c.X(cx)}" cy="${c.Y(cy)}" r="40" fill="#FFFFFF" stroke="#D97706" stroke-width="2" stroke-dasharray="6 4"/>`);
  c.napis([cx, cy], "Antigona", "s-txt-k4", 0, -2, "middle"); c.napis([cx, cy], "(je ni na odru)", "s-txt-muted", 0, 12, "middle");
  const os = ["Kreon", "Ismena", "Hajmon", "Teiresias", "paž", "stražarji"];
  os.forEach((t, i) => {
    const a = Math.PI / 2 - i * 2 * Math.PI / 6, x = cx + 4.2 * Math.cos(a), y = cy + 2.6 * Math.sin(a);
    c.d(`<line class="s-pom" x1="${c.X(cx + 1.75 * Math.cos(a))}" y1="${c.Y(cy + 1.75 * Math.sin(a))}" x2="${c.X(x - 0.9 * Math.cos(a))}" y2="${c.Y(y - 0.5 * Math.sin(a))}" stroke-dasharray="3 3"/>`);
    c.napis([x, y], t, i === 0 ? "s-txt-k2" : "s-txt-k1", 0, 5, "middle");
  });
  c.napis([12.2, 5.2], "o njej le govorijo drugi", "s-txt-b", 0, 5, "start");
  c.napis([12.2, 4.3], "Antigona = ideal, dejanje", "s-txt-k4", 0, 5, "start");
  c.napis([12.2, 3.6], "po vesti", "s-txt-k4", 0, 5, "start");
  c.napis([12.2, 2.6], "Sofoklej: božji ↔ državni", "s-txt-muted", 0, 5, "start");
  c.napis([12.2, 1.9], "Smole (1960): smisel dejanja", "s-txt-muted", 0, 5, "start");
  return c.svg("Smoletova Antigona: odsotna junakinja");
};

risbe.kacur_pot = () => {
  const c = platno("pr-kac", { x0: 0, x1: 20, y0: 0, y1: 6.0, u: 24, osi: false });
  const U = 24;
  const st = [[0.3, 5.6, "Zapolje", "poln idealov", "#DCFCE7", "s-txt-k3"], [6.8, 4.0, "Blatni Dol", "kazen, nesrečen zakon", "#FEF3C7", "s-txt-k4"], [13.3, 2.4, "Laz", "star, pije, brez idealov", "#FEE2E2", "s-txt-k2"]];
  st.forEach(([x, y, a, b, f, k], i) => {
    c.d(`<rect x="${c.X(x)}" y="${c.Y(y)}" width="${6.4 * U}" height="${1.6 * U}" rx="6" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x + 3.2, y - 0.5], a, "s-txt-b", 0, 5, "middle"); c.napis([x + 3.2, y - 1.15], b, k, 0, 5, "middle");
    if (i < 2) c.d(`<line class="s-pom" x1="${c.X(x + 6.4)}" y1="${c.Y(y - 0.8)}" x2="${c.X(x + 6.9)}" y2="${c.Y(y - 1.8)}" marker-end="url(#pr-kac-p)"/>`);
  });
  c.napis([0.3, 1.6], "Martin Kačur – življenjepis idealista:", "s-txt-b", 0, 5, "start");
  c.napis([0.3, 0.9], "idealist propade v hlapčevskem okolju", "s-txt-k1", 0, 5, "start");
  c.napis([0.3, 0.25], "nasprotje: Ferjan, karierist, napreduje", "s-txt-muted", 0, 5, "start");
  return c.svg("Kačurjeva pot navzdol");
};

risbe.alamut_prevara = () => {
  const c = platno("pr-ala", { x0: 0, x1: 20, y0: 0, y1: 6.4, u: 24, osi: false });
  const U = 24;
  const box = (x, y, w, f, a, b, k) => {
    c.d(`<rect x="${c.X(x - w / 2)}" y="${c.Y(y + 0.8)}" width="${w * U}" height="${1.6 * U}" rx="6" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x, y + 0.25], a, "s-txt-b", 0, 5, "middle"); c.napis([x, y - 0.4], b, k, 0, 5, "middle");
  };
  const pus = (a, b, k) => c.d(`<line class="${k}" x1="${c.X(a[0])}" y1="${c.Y(a[1])}" x2="${c.X(b[0])}" y2="${c.Y(b[1])}" marker-end="url(#pr-ala-p)"/>`);
  box(3.4, 5.0, 6.4, "#FEE2E2", "Hasan ibn Saba", "vodja, manipulator", "s-txt-k2");
  box(10.0, 5.0, 5.6, "#FEF3C7", "»raj«", "vrtovi, Halima", "s-txt-k4");
  box(16.6, 5.0, 6.2, "#E0E7FF", "fedajini", "Ibn Tahir", "s-txt-k1");
  pus([6.6, 5.0], [7.2, 5.0], "s-pom"); pus([12.8, 5.0], [13.5, 5.0], "s-pom");
  c.napis([6.9, 6.15], "mamilo", "s-txt-muted", 0, 5, "middle");
  box(16.6, 2.0, 6.2, "#DCFCE7", "spoznanje", "vezir razkrije prevaro", "s-txt-k3");
  pus([16.6, 4.2], [16.6, 2.8], "s-pom");
  c.d(`<path class="s-k2" d="M${c.X(13.5)},${c.Y(2.0)} Q${c.X(8.0)},${c.Y(1.0)} ${c.X(3.4)},${c.Y(4.2)}" fill="none" stroke-dasharray="5 4" marker-end="url(#pr-ala-p)"/>`);
  c.napis([9.0, 1.1], "vrne se, da bi ga ubil", "s-txt-k2", 0, 5, "middle");
  c.napis([10, 0.3], "»Nič ni resnično, vse je dovoljeno.« · oblast nad verujočimi", "s-txt-muted", 0, 5, "middle");
  return c.svg("Hasanova prevara v Alamutu");
};

risbe.smeri_po_1945 = () => {
  const c = platno("pr-s45", { x0: 0, x1: 20, y0: 0, y1: 4.6, u: 24, osi: false });
  const U = 24;
  const st = [["socialistični", "realizem", "kolektiv, obnova", "#FEE2E2", "s-txt-k2"], ["intimizem", "1953", "Pesmi štirih", "#FEF3C7", "s-txt-k4"], ["modernizem", "1960-a", "Zajc, Šalamun", "#E0E7FF", "s-txt-k1"], ["postmo-", "dernizem", "Jesih, Novak", "#DCFCE7", "s-txt-k3"]];
  st.forEach(([a, b, d, f, k], i) => {
    const x = 0.3 + i * 4.95;
    c.d(`<rect x="${c.X(x)}" y="${c.Y(4.3)}" width="${4.4 * U}" height="${2.6 * U}" rx="6" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x + 2.2, 3.65], a, "s-txt-b", 0, 5, "middle"); c.napis([x + 2.2, 3.0], b, "s-txt-b", 0, 5, "middle");
    c.napis([x + 2.2, 2.2], d, k, 0, 5, "middle");
    if (i < 3) c.d(`<line class="s-pom" x1="${c.X(x + 4.45)}" y1="${c.Y(3.0)}" x2="${c.X(x + 4.9)}" y2="${c.Y(3.0)}" marker-end="url(#pr-s45-p)"/>`);
  });
  c.napis([10, 0.8], "od skupnosti k posamezniku, nato k igri z jezikom (ludizem)", "s-txt-muted", 0, 5, "middle");
  return c.svg("Smeri slovenske poezije po 1945");
};

risbe.razclemba_odlomka = () => {
  const c = platno("pr-rzo", { x0: 0, x1: 20, y0: 0, y1: 5.8, u: 24, osi: false });
  const U = 24;
  c.d(`<rect x="${c.X(7.0)}" y="${c.Y(3.7)}" width="${6.0 * U}" height="${1.6 * U}" rx="8" fill="#FEF3C7" stroke="#5B6178"/>`);
  c.napis([10, 3.15], "odlomek", "s-txt-b", 0, 5, "middle"); c.napis([10, 2.5], "+ navedek", "s-txt-k4", 0, 5, "middle");
  const v = [[2.6, 5.0, "tema, motivi"], [17.4, 5.0, "pripovedovalec"], [2.6, 2.9, "prostor, čas"], [17.4, 2.9, "osebe"], [2.6, 0.8, "slog, jezik"], [17.4, 0.8, "celo delo"]];
  v.forEach(([x, y, t], i) => {
    c.d(`<rect x="${c.X(x - 2.4)}" y="${c.Y(y + 0.45)}" width="${4.8 * U}" height="${0.9 * U}" rx="5" fill="${i === 5 ? "#FEE2E2" : "#E0E7FF"}" stroke="#5B6178"/>`);
    c.napis([x, y], t, i === 5 ? "s-txt-k2" : "s-txt-k1", 0, 5, "middle");
    const tx = x < 10 ? 7.0 : 13.0, ty = Math.min(3.6, Math.max(2.2, y));
    c.d(`<line class="s-pom" x1="${c.X(x < 10 ? x + 2.4 : x - 2.4)}" y1="${c.Y(y)}" x2="${c.X(tx)}" y2="${c.Y(ty)}" stroke-dasharray="3 3"/>`);
  });
  c.napis([10, 5.3], "vsaka trditev: zgled iz odlomka", "s-txt-muted", 0, 5, "middle");
  return c.svg("Razčlemba odlomka sodobne proze");
};

risbe.dante_pot = () => {
  const c = platno("pr-dan", { x0: 0, x1: 20, y0: 0, y1: 6.8, u: 24, osi: false });
  const U = 24;
  const st = [[0.4, "PEKEL", "9 krogov, lijak", "#FEE2E2", "s-txt-k2"], [7.0, "VICE", "gora očiščevanja", "#FEF3C7", "s-txt-k4"], [13.6, "NEBESA", "sfere, Bog", "#DCFCE7", "s-txt-k3"]];
  st.forEach(([x, a, b, f, k], i) => {
    const y = 2.8 + i * 1.3;
    c.d(`<rect x="${c.X(x)}" y="${c.Y(y + 1.0)}" width="${6.0 * U}" height="${2.0 * U}" rx="6" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x + 3.0, y + 0.4], a, "s-txt-b", 0, 5, "middle"); c.napis([x + 3.0, y - 0.35], b, k, 0, 5, "middle");
    if (i < 2) c.d(`<line class="s-pom" x1="${c.X(x + 6.05)}" y1="${c.Y(y)}" x2="${c.X(x + 6.55)}" y2="${c.Y(y + 1.0)}" marker-end="url(#pr-dan-p)"/>`);
  });
  c.d(`<line class="s-k1" x1="${c.X(0.4)}" y1="${c.Y(0.9)}" x2="${c.X(13.0)}" y2="${c.Y(0.9)}"/>`);
  c.napis([6.7, 0.9], "vodnik Vergil (razum)", "s-txt-k1", 0, -6, "middle");
  c.d(`<line class="s-k3" x1="${c.X(13.6)}" y1="${c.Y(0.9)}" x2="${c.X(19.6)}" y2="${c.Y(0.9)}"/>`);
  c.napis([16.6, 0.9], "Beatrice (vera)", "s-txt-k3", 0, -6, "middle");
  c.napis([10, 0.25], "alegorija poti duše k Bogu · 100 spevov v tercinah", "s-txt-muted", 0, 5, "middle");
  return c.svg("Dantejeva pot v Božanski komediji");
};

risbe.godot_krog = () => {
  const c = platno("pr-god", { x0: 0, x1: 20, y0: 0, y1: 5.6, u: 24, osi: false });
  const U = 24;
  const box = (x, a, b) => {
    c.d(`<rect x="${c.X(x - 3.4)}" y="${c.Y(4.6)}" width="${6.8 * U}" height="${2.2 * U}" rx="6" fill="#E0E7FF" stroke="#5B6178"/>`);
    c.napis([x, 4.0], a, "s-txt-b", 0, 5, "middle"); c.napis([x, 3.2], b, "s-txt-k1", 0, 5, "middle");
  };
  box(4.4, "1. dejanje", "čakata, Pozzo, deček");
  box(15.6, "2. dejanje", "skoraj enako ponovljeno");
  c.d(`<line class="s-pom" x1="${c.X(7.9)}" y1="${c.Y(3.5)}" x2="${c.X(12.1)}" y2="${c.Y(3.5)}" marker-end="url(#pr-god-p)"/>`);
  c.napis([10, 3.5], "naslednji dan", "s-txt-muted", 0, -8, "middle");
  c.d(`<path class="s-k2" d="M${c.X(15.6)},${c.Y(2.3)} Q${c.X(10)},${c.Y(0.9)} ${c.X(4.4)},${c.Y(2.3)}" fill="none" stroke-dasharray="5 4" marker-end="url(#pr-god-p)"/>`);
  c.napis([10, 0.4], "Godot ne pride: krog brez konca", "s-txt-k2", 0, 5, "middle");
  c.napis([10, 5.2], "Vladimir in Estragon: »Gremo.« (ne premakneta se)", "s-txt-b", 0, 5, "middle");
  return c.svg("Krožna zgradba Čakajoč Godota");
};

risbe.preobrazba_deli = () => {
  const c = platno("pr-pre", { x0: 0, x1: 20, y0: 0, y1: 5.0, u: 24, osi: false });
  const U = 24;
  const st = [["1. del", "zbudi se kot hrošč", "skrb: služba", "#E0E7FF"], ["2. del", "sestra ga hrani", "oče: jabolko v hrbet", "#FEF3C7"], ["3. del", "sestra ga zavrne", "umre, olajšanje", "#FEE2E2"]];
  st.forEach(([a, b, d, f], i) => {
    const x = 0.3 + i * 6.6;
    c.d(`<rect x="${c.X(x)}" y="${c.Y(4.7)}" width="${6.0 * U}" height="${2.6 * U}" rx="6" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x + 3.0, 4.05], a, "s-txt-b", 0, 5, "middle"); c.napis([x + 3.0, 3.3], b, "s-txt-k1", 0, 5, "middle"); c.napis([x + 3.0, 2.6], d, "s-txt-muted", 0, 5, "middle");
    if (i < 2) c.d(`<line class="s-pom" x1="${c.X(x + 6.05)}" y1="${c.Y(3.4)}" x2="${c.X(x + 6.55)}" y2="${c.Y(3.4)}" marker-end="url(#pr-pre-p)"/>`);
  });
  c.d(`<line class="s-k2" x1="${c.X(0.3)}" y1="${c.Y(1.7)}" x2="${c.X(19.5)}" y2="${c.Y(1.7)}" marker-end="url(#pr-pre-p)"/>`);
  c.napis([10, 1.7], "družina vse bolj odtujena, Gregor vse bolj sam", "s-txt-k2", 0, 16, "middle");
  c.napis([10, 0.2], "preobrazba = podoba odtujenosti sodobnega človeka", "s-txt-muted", 0, 5, "middle");
  return c.svg("Trije deli Kafkove Preobrazbe");
};

risbe.dramski_trikotnik = () => {
  const c = platno("pr-drt", { x0: 0, x1: 20, y0: 0, y1: 6.8, u: 24, osi: false });
  const P = [[1.5, 1.9], [6.0, 3.3], [10.0, 4.8], [14.0, 3.3], [18.5, 1.9]];
  c.d(`<polyline points="${P.map(([x, y]) => c.X(x) + "," + c.Y(y)).join(" ")}" fill="none" class="s-k1" stroke-width="2"/>`);
  const L = [["zasnova", "osebe, okolje", 1.5, 1.2, "middle"], ["zaplet", "spor se začne", 5.4, 4.7, "end"], ["vrh", "odločilni trenutek", 10.0, 6.3, "middle"], ["razplet", "posledice", 14.6, 4.7, "start"], ["razsnova", "konec", 18.5, 1.2, "middle"]];
  P.forEach((p) => c.tocka(p, "s-tocka"));
  L.forEach(([a, b, x, y, an]) => {
    c.napis([x, y], a, "s-txt-b", 0, 5, an);
    c.napis([x, y - 0.6], b, "s-txt-muted", 0, 5, an);
  });
  c.napis([10, 0.3], "klasična drama: 5 dejanj (Antigona, Hamlet)", "s-txt-k2", 0, 5, "middle");
  return c.svg("Dramski trikotnik");
};

risbe.obrnjena_piramida = () => {
  const c = platno("pr-obp", { x0: 0, x1: 20, y0: 0, y1: 5.4, u: 24, osi: false });
  const P = [[0.4, 5.1], [11.6, 5.1], [6.0, 0.3]];
  c.d(`<polygon points="${P.map(([x, y]) => c.X(x) + "," + c.Y(y)).join(" ")}" fill="#E0E7FF" stroke="#5B6178"/>`);
  c.crta([1.95, 3.8], [10.05, 3.8], "s-pom"); c.crta([3.5, 2.4], [8.5, 2.4], "s-pom");
  c.napis([6.0, 4.45], "naslov + bistvo", "s-txt-b", 0, 5, "middle");
  c.napis([6.0, 3.1], "podrobnosti", "s-txt-k1", 0, 5, "middle");
  c.napis([6.0, 1.7], "ozadje", "s-txt-muted", 0, 5, "middle");
  c.napis([12.4, 4.45], "kdo? kaj? kje? kdaj?", "s-txt-k2", 0, 5, "start");
  c.napis([12.4, 3.1], "kako? zakaj? navedek", "s-txt-k1", 0, 5, "start");
  c.napis([12.4, 1.7], "manj pomembno", "s-txt-muted", 0, 5, "start");
  c.napis([12.4, 0.6], "vest: brez mnenja", "s-txt-k4", 0, 5, "start");
  return c.svg("Obrnjena piramida novice");
};

risbe.delezi_izpita_slo_pm = () => {
  const c = platno("pr-dsp", { x0: 0, x1: 20, y0: 0, y1: 4.4, u: 24, osi: false });
  const U = 24, k = 19.4 / 100;
  const d = [[40, "#E0E7FF", "IP 1", "razčlemba + tvorba"], [30, "#FEF3C7", "IP 2", "interpretacija"], [30, "#FEE2E2", "ustni", "izpit"]];
  let x = 0.3;
  d.forEach(([p, f, t, o]) => {
    const w = p * k;
    c.d(`<rect x="${c.X(x)}" y="${c.Y(3.8)}" width="${w * U}" height="${1.8 * U}" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x + w / 2, 3.2], t, "s-txt-b", 0, 5, "middle");
    c.napis([x + w / 2, 2.45], p + " %", "s-txt-k1", 0, 5, "middle");
    c.napis([x + w / 2, 1.3], o, "s-txt-muted", 0, 5, "middle");
    x += w;
  });
  c.napis([10, 0.35], "pisni del 70 % (120 minut) · ustni del 30 %", "s-txt-k3", 0, 5, "middle");
  return c.svg("Deleži delov poklicne mature iz slovenščine");
};

risbe.faze_sporocanja = () => {
  const c = platno("pr-fsp", { x0: 0, x1: 20, y0: 0, y1: 4.6, u: 24, osi: false });
  const U = 24;
  const st = [["1 načrtuj", "komu, zakaj", "obkroži točke", "#E0E7FF"], ["2 uredi", "ključne besede", "uvod, jedro, sklep", "#FEF3C7"], ["3 ubesedi", "knjižni jezik", "vikanje, izrazi", "#DCFCE7"], ["4 preveri", "vse točke", "obseg, pravopis", "#FEE2E2"]];
  st.forEach(([a, b, d, f], i) => {
    const x = 0.3 + i * 4.95;
    c.d(`<rect x="${c.X(x)}" y="${c.Y(4.3)}" width="${4.4 * U}" height="${2.4 * U}" rx="6" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x + 2.2, 3.65], a, "s-txt-b", 0, 5, "middle"); c.napis([x + 2.2, 2.95], b, "s-txt-k1", 0, 5, "middle"); c.napis([x + 2.2, 2.35], d, "s-txt-muted", 0, 5, "middle");
    if (i < 3) c.d(`<line class="s-pom" x1="${c.X(x + 4.45)}" y1="${c.Y(3.1)}" x2="${c.X(x + 4.9)}" y2="${c.Y(3.1)}" marker-end="url(#pr-fsp-p)"/>`);
  });
  c.napis([10, 0.9], "največ točk izgubiš z manjkajočo vsebinsko točko", "s-txt-k2", 0, 5, "middle");
  return c.svg("Faze sporočanja pri tvorbi besedila");
};

risbe.delezi_izpita_ang_pm = () => {
  const c = platno("pr-dap", { x0: 0, x1: 20, y0: 0, y1: 4.4, u: 24, osi: false });
  const U = 24, k = 19.4 / 100;
  const d = [[25, "#E0E7FF", "pola 1", "branje"], [15, "#DCFCE7", "pola 2", "slušno"], [10, "#FEF3C7", "3A", "krajši"], [20, "#FDE68A", "3B", "daljši"], [30, "#FEE2E2", "ustni", "izpit"]];
  let x = 0.3;
  d.forEach(([p, f, t, o]) => {
    const w = p * k;
    c.d(`<rect x="${c.X(x)}" y="${c.Y(3.8)}" width="${w * U}" height="${1.8 * U}" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x + w / 2, 3.2], t, "s-txt-b", 0, 5, "middle");
    c.napis([x + w / 2, 2.45], p + " t.", "s-txt-k1", 0, 5, "middle");
    c.napis([x + w / 2, 1.3], o, "s-txt-muted", 0, 5, "middle");
    x += w;
  });
  c.napis([10, 0.35], "100 točk: pisno 70 · ustno 30 · slovar dovoljen", "s-txt-k3", 0, 5, "middle");
  return c.svg("Točke delov poklicne mature iz angleščine");
};

risbe.kratko_sporocilo = () => {
  const c = platno("pr-ksp", { x0: 0, x1: 20, y0: 0, y1: 6.4, u: 24, osi: false });
  const U = 24;
  c.d(`<rect x="${c.X(0.3)}" y="${c.Y(6.1)}" width="${10.6 * U}" height="${5.8 * U}" rx="6" fill="#FFFFFF" stroke="#5B6178" stroke-width="1.5"/>`);
  const v = [[5.4, "Hi Jack,", "s-txt-k1"], [4.6, "① You can stay at our house.", "s-txt-b"], [3.8, "② We could go hiking.", "s-txt-b"], [3.0, "③ Bring good shoes.", "s-txt-b"], [2.0, "Can't wait to see you!", "s-txt-muted"], [1.2, "Write soon, Ana", "s-txt-k1"]];
  v.forEach(([y, t, k]) => c.napis([0.8, y], t, k, 0, 5, "start"));
  const o = [["nagovor (šteje!)", "s-txt-k1"], ["iztočnica = 1–2 povedi", "s-txt-b"], ["vse iztočnice: ✔ ✔ ✔", "s-txt-k3"], ["uvod, zaključek", "s-txt-muted"], ["pozdrav, ime", "s-txt-k1"], ["50–70 besed, 15 min", "s-txt-k2"]];
  o.forEach(([t, k], i) => c.napis([11.6, 5.4 - i * 0.85], t, k, 0, 5, "start"));
  return c.svg("Zgradba krajšega sestavka");
};

risbe.opis_naprave = () => {
  const c = platno("pr-opn", { x0: 0, x1: 20, y0: 0, y1: 5.0, u: 24, osi: false });
  const U = 24;
  const st = [["1 namen", "This is a …", "It is used for …", "#E0E7FF"], ["2 deli", "It consists of …", "It is made of …", "#FEF3C7"], ["3 postopek", "First … Then …", "Finally …", "#DCFCE7"]];
  st.forEach(([a, b, d, f], i) => {
    const x = 0.3 + i * 6.6;
    c.d(`<rect x="${c.X(x)}" y="${c.Y(4.7)}" width="${6.0 * U}" height="${2.6 * U}" rx="6" fill="${f}" stroke="#5B6178"/>`);
    c.napis([x + 3.0, 4.05], a, "s-txt-b", 0, 5, "middle"); c.napis([x + 3.0, 3.3], b, "s-txt-k1", 0, 5, "middle"); c.napis([x + 3.0, 2.6], d, "s-txt-k1", 0, 5, "middle");
    if (i < 2) c.d(`<line class="s-pom" x1="${c.X(x + 6.05)}" y1="${c.Y(3.4)}" x2="${c.X(x + 6.55)}" y2="${c.Y(3.4)}" marker-end="url(#pr-opn-p)"/>`);
  });
  c.napis([10, 1.2], "postopek v trpniku: The parts are cleaned and dried.", "s-txt-k2", 0, 5, "middle");
  c.napis([10, 0.4], "pravila: must / mustn't / should", "s-txt-muted", 0, 5, "middle");
  return c.svg("Opis naprave ali postopka");
};

risbe.klaviatura_intervali = () => {
  const c = platno("pr-kla", { x0: 0, x1: 24, y0: 0, y1: 7.6, u: 24, osi: false });
  const U = 24, W = 1.95, x0 = 0.6, yt = 6.2, h = 4.4;
  const bele = ["c", "d", "e", "f", "g", "a", "h", "c¹"];
  bele.forEach((n, i) => {
    const pob = i === 0 || i === 2;
    c.d(`<rect x="${c.X(x0 + i * W)}" y="${c.Y(yt)}" width="${W * U}" height="${h * U}" fill="${pob ? "#FEF3C7" : "#FFFFFF"}" stroke="#5B6178"/>`);
    c.napis([x0 + i * W + W / 2, yt - h + 0.35], n, "s-txt-b", 0, 0, "middle");
  });
  [[0, "cis"], [1, "dis"], [3, "fis"], [4, "gis"], [5, "ais/b"]].forEach(([i, n]) => {
    const x = x0 + (i + 1) * W - 0.65;
    c.d(`<rect x="${c.X(x)}" y="${c.Y(yt)}" width="${1.3 * U}" height="${2.7 * U}" fill="#2B2F3E"/>`);
  });
  // poltona brez črne tipke
  [[2, "e–f"], [6, "h–c"]].forEach(([i]) => {
    const x = x0 + (i + 1) * W;
    c.napis([x, yt - h - 0.55], "pol", "s-txt-k2", 0, 0, "middle");
  });
  // velika terca c–e
  const a = x0 + W / 2, b = x0 + 2 * W + W / 2;
  c.d(`<path class="s-k1" fill="none" d="M${c.X(a)},${c.Y(yt + 0.1)} Q${c.X((a + b) / 2)},${c.Y(yt + 1.3)} ${c.X(b)},${c.Y(yt + 0.1)}"/>`);
  c.napis([(a + b) / 2, yt + 0.85], "c–e: 3 stopnje, 4 poltoni = velika terca", "s-txt-k1", 0, 0, "start");
  // trozvoki desno
  const tx = 20.6;
  c.napis([tx, 6.4], "durov: V3 + m3", "s-txt-b", 0, 0, "middle");
  c.napis([tx, 5.8], "c–e–g", "s-txt-k1", 0, 0, "middle");
  c.napis([tx, 4.9], "molov: m3 + V3", "s-txt-b", 0, 0, "middle");
  c.napis([tx, 4.3], "a–c–e", "s-txt-k2", 0, 0, "middle");
  c.napis([tx, 3.3], "zmanjšani: m3 + m3", "s-txt-b", 0, 0, "middle");
  c.napis([tx, 2.5], "zvečani: V3 + V3", "s-txt-b", 0, 0, "middle");
  c.napis([tx, 1.5], "V3 = 4 poltoni", "s-txt-muted", 0, 0, "middle");
  c.napis([tx, 0.8], "m3 = 3 poltoni", "s-txt-muted", 0, 0, "middle");
  return c.svg("Klaviatura z intervali in trozvoki");
};

risbe.lok_romanika_gotika = () => {
  const c = platno("pr-lok", { x0: 0, x1: 20, y0: 0, y1: 9, u: 24, osi: false });
  const U = 24;
  // romanski: debel zid, polkrožni lok, majhno okno
  c.d(`<rect x="${c.X(1)}" y="${c.Y(6.6)}" width="${7.4 * U}" height="${5.6 * U}" fill="#FEF3C7" stroke="#5B6178"/>`);
  c.d(`<path fill="#FFFFFF" stroke="#5B6178" d="M${c.X(3)},${c.Y(1)} L${c.X(3)},${c.Y(3.6)} A${1.7 * U},${1.7 * U} 0 0 1 ${c.X(6.4)},${c.Y(3.6)} L${c.X(6.4)},${c.Y(1)} Z"/>`);
  c.d(`<rect x="${c.X(4.4)}" y="${c.Y(6.3)}" width="${0.6 * U}" height="${0.6 * U}" fill="#E0E7FF" stroke="#5B6178"/>`);
  c.napis([4.7, 7.5], "romanika", "s-txt-b", 0, 0, "middle");
  c.napis([4.7, 2.4], "polkrožni lok", "s-txt-k1", 0, 0, "middle");
  c.napis([4.7, 0.25], "debel zid, majhno okno", "s-txt-muted", 0, 0, "middle");
  // gotski: šilasti lok, oporniki, veliko okno
  const m = 14.7;
  c.d(`<path fill="#E0E7FF" stroke="#5B6178" d="M${c.X(m - 2)},${c.Y(1)} L${c.X(m - 2)},${c.Y(4)} Q${c.X(m - 1.6)},${c.Y(6.2)} ${c.X(m)},${c.Y(7)} Q${c.X(m + 1.6)},${c.Y(6.2)} ${c.X(m + 2)},${c.Y(4)} L${c.X(m + 2)},${c.Y(1)} Z"/>`);
  c.d(`<circle cx="${c.X(m)}" cy="${c.Y(5.1)}" r="${0.7 * U}" fill="#FFFFFF" stroke="#5B6178"/>`);
  c.crta([m, 1], [m, 4.4], "s-pom");
  [-1, 1].forEach((sg) => c.d(`<path fill="#FEF3C7" stroke="#5B6178" d="M${c.X(m + sg * 2)},${c.Y(1)} L${c.X(m + sg * 2)},${c.Y(5.6)} L${c.X(m + sg * 3.3)},${c.Y(1)} Z"/>`));
  c.napis([m, 7.5], "gotika", "s-txt-b", 0, 0, "middle");
  c.napis([m, 5.1], "rozeta", "s-txt-muted", 0, 4, "middle");
  c.napis([m + 0.5, 6.4], "šilasti lok", "s-txt-k2", 0, 0, "start");
  c.napis([m + 3.4, 2.0], "opornik", "s-txt-k1", 0, 0, "start");
  c.napis([m, 0.25], "visoko, svetlo, velika okna", "s-txt-muted", 0, 0, "middle");
  return c.svg("Romanski in gotski lok");
};

for (const [ime, f] of Object.entries(risbe)) writeFileSync(join(izhod, `${ime}.svg`), f());
console.log(`Ustvarjenih risb: ${Object.keys(risbe).length}`);
