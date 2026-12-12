// Skupni generator parov (x, y) za korelacijo in regresijo pri predmetu Statistika.
import { vsota, povp } from "./statistika-lib.mjs";

export const PARI = [
  ["Ure učenja", "Točke na izpitu", 2, 20, 30, 2.5, 6],
  ["Starost avtomobila (leta)", "Cena (tisoč €)", 1, 12, 25, -1.6, 2],
  ["Temperatura (°C)", "Prodani sladoledi", 14, 34, -40, 6, 15],
  ["Izdatki za oglaševanje (tisoč €)", "Prodaja (tisoč €)", 2, 15, 40, 4, 8],
  ["Površina stanovanja (m²)", "Najemnina (€)", 30, 110, 150, 7, 60],
  ["Število vaj", "Napake na testu", 1, 12, 20, -1.3, 2.5],
  ["Višina (cm)", "Teža (kg)", 155, 195, -90, 0.9, 6],
];

export function par(r, n, sum = 1) {
  const [ix, iy, xa, xb, a, b, s] = r.izberi(PARI);
  const x = [];
  // pri majhnem razponu se vrednosti x lahko ponovijo (kot pri resničnih podatkih)
  const vec = n > xb - xa + 1, xs = new Set();
  while (x.length < n) { const v = r.int(xa, xb); if (vec || !xs.has(v)) (xs.add(v), x.push(v)); }
  const y = x.map((v) => Math.round(a + b * v + (r.int(-100, 100) / 100) * s * sum * 1.7));
  return statistike(x, y, ix, iy);
}
export function statistike(x, y, ix = "X", iy = "Y") {
  const n = x.length, mx = povp(x), my = povp(y);
  const Sxx = vsota(x.map((v) => (v - mx) ** 2)), Syy = vsota(y.map((v) => (v - my) ** 2)), Sxy = vsota(x.map((v, i) => (v - mx) * (y[i] - my)));
  const r = Sxy / Math.sqrt(Sxx * Syy), b = Sxy / Sxx, a = my - b * mx;
  return { x, y, n, mx, my, Sxx, Syy, Sxy, r, b, a, ix, iy };
}
export const tabelaXY = (d) => `<table class="st-stat-tabela"><tr><th>${d.ix}</th>${d.x.map((v) => `<td>${v}</td>`).join("")}</tr><tr><th>${d.iy}</th>${d.y.map((v) => `<td>${v}</td>`).join("")}</tr></table>`;
