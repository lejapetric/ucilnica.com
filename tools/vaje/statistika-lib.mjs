// tools/vaje/statistika-lib.mjs
// Pomočniki za naloge predmeta Statistika (fakulteta): tabela Φ(z), kritične vrednosti t, χ²
// in Spearmanovega koeficienta (iste vrednosti kot v tabelah na /views/statistika/formule.html),
// izračuni po pravilih predmeta (vzorčna varianca z n − 1, kvantil posamičnih podatkov …).
import { zaokrozi } from "./lib.mjs";

// ---------- normalna porazdelitev ----------
// erf po Abramowitz–Stegun 7.1.26 (napaka < 1,5 · 10⁻⁷, dovolj za tabelo na 4 decimalke)
function erf(x) {
  const s = Math.sign(x);
  x = Math.abs(x);
  const t = 1 / (1 + 0.3275911 * x);
  const y = 1 - ((((1.061405429 * t - 1.453152027) * t + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-x * x);
  return s * y;
}
export const cdf = (z) => 0.5 * (1 + erf(z / Math.SQRT2));
// Φ(z) = P(0 ≤ Z ≤ z) kot v tabeli: z zaokrožen na dve decimalki, rezultat na štiri
export const Phi = (z) => {
  const a = zaokrozi(Math.abs(z), 2);
  const v = a >= 3.9 ? 0.5 : zaokrozi(cdf(a) - 0.5, 4);
  return z < 0 ? -v : v;
};
// P(Z < z) in P(Z > z) po tabeli
export const levo = (z) => zaokrozi(0.5 + Phi(z), 4);
export const desno = (z) => zaokrozi(0.5 - Phi(z), 4);
// z iz ploščine med 0 in z (najbližja vrednost v tabeli); običajne vrednosti kot v vrstici ∞ tabele t
const ZSTD = { 0.4: 1.282, 0.45: 1.645, 0.475: 1.96, 0.49: 2.326, 0.495: 2.576 };
export function zIz(ploscina) {
  const k = zaokrozi(ploscina, 4);
  if (ZSTD[k]) return ZSTD[k];
  let best = 0, razlika = 1;
  for (let i = 0; i <= 390; i++) {
    const d = Math.abs(Phi(i / 100) - k);
    if (d < razlika - 1e-12) (razlika = d), (best = i / 100);
  }
  return best;
}
// z_{α/2} za stopnjo zaupanja (0,9 → 1,645 …) in z_α
export const zZaupanje = (stopnja) => zIz(stopnja / 2);
export const zAlfa = (alfa) => zIz(0.5 - alfa);

// ---------- t porazdelitev (tabela predmeta: df 1–29 in ∞) ----------
const TA = [0.1, 0.05, 0.025, 0.01, 0.005];
const TT = {
  1: [3.078, 6.314, 12.706, 31.821, 63.657], 2: [1.886, 2.92, 4.303, 6.965, 9.925], 3: [1.638, 2.353, 3.182, 4.541, 5.841],
  4: [1.533, 2.132, 2.776, 3.747, 4.604], 5: [1.476, 2.015, 2.571, 3.365, 4.032], 6: [1.44, 1.943, 2.447, 3.143, 3.707],
  7: [1.415, 1.895, 2.365, 2.998, 3.499], 8: [1.397, 1.86, 2.306, 2.896, 3.355], 9: [1.383, 1.833, 2.262, 2.821, 3.25],
  10: [1.372, 1.812, 2.228, 2.764, 3.169], 11: [1.363, 1.796, 2.201, 2.718, 3.106], 12: [1.356, 1.782, 2.179, 2.681, 3.055],
  13: [1.35, 1.771, 2.16, 2.65, 3.012], 14: [1.345, 1.761, 2.145, 2.624, 2.977], 15: [1.341, 1.753, 2.131, 2.602, 2.947],
  16: [1.337, 1.746, 2.12, 2.583, 2.921], 17: [1.333, 1.74, 2.11, 2.567, 2.898], 18: [1.33, 1.734, 2.101, 2.552, 2.878],
  19: [1.328, 1.729, 2.093, 2.539, 2.861], 20: [1.325, 1.725, 2.086, 2.528, 2.845], 21: [1.323, 1.721, 2.08, 2.518, 2.831],
  22: [1.321, 1.717, 2.074, 2.508, 2.819], 23: [1.319, 1.714, 2.069, 2.5, 2.807], 24: [1.318, 1.711, 2.064, 2.492, 2.797],
  25: [1.316, 1.708, 2.06, 2.485, 2.787], 26: [1.315, 1.706, 2.056, 2.479, 2.779], 27: [1.314, 1.703, 2.052, 2.473, 2.771],
  28: [1.313, 1.701, 2.048, 2.467, 2.763], 29: [1.311, 1.699, 2.045, 2.462, 2.756],
};
const TINF = [1.282, 1.645, 1.96, 2.326, 2.576];
export function tKrit(alfa, df) {
  const i = TA.findIndex((a) => Math.abs(a - alfa) < 1e-9);
  if (i < 0) throw new Error(`t: ni stolpca za α = ${alfa}`);
  return (TT[df] ?? TINF)[i];
}
// χ² z eno prostostno stopnjo (kontingenčna tabela 2 × 2)
export const CHI1 = { 0.1: 2.706, 0.05: 3.841, 0.025: 5.024, 0.01: 6.635, 0.005: 7.879 };
// Spearman (Zar 1972): n → [dvostranski .05, dvostranski .01, enostranski .05, enostranski .01]
export const SPEARMAN = {
  5: [1, null, 0.9, 1], 6: [0.886, 1, 0.829, 0.943], 7: [0.786, 0.929, 0.714, 0.893], 8: [0.738, 0.881, 0.643, 0.833],
  9: [0.7, 0.833, 0.6, 0.783], 10: [0.648, 0.794, 0.564, 0.745], 11: [0.618, 0.755, 0.536, 0.709], 12: [0.587, 0.727, 0.503, 0.671],
  13: [0.56, 0.703, 0.484, 0.648], 14: [0.538, 0.675, 0.464, 0.622], 15: [0.521, 0.654, 0.443, 0.604],
};

// ---------- opisna statistika po pravilih predmeta ----------
export const vsota = (a) => a.reduce((s, x) => s + x, 0);
export const povp = (a) => vsota(a) / a.length;
export const var1 = (a) => { const m = povp(a); return vsota(a.map((x) => (x - m) ** 2)) / (a.length - 1); };
export const uredi = (a) => [...a].sort((x, y) => x - y);
export const mediana = (a) => { const b = uredi(a), n = b.length; return n % 2 ? b[(n - 1) / 2] : (b[n / 2 - 1] + b[n / 2]) / 2; };
// kvantil posamičnih podatkov: np celo → povprečje x(np) in x(np+1), sicer x(⌈np⌉)
export function kvantil(a, p) {
  const b = uredi(a), np = a.length * p;
  if (Math.abs(np - Math.round(np)) < 1e-9) { const k = Math.round(np); return { x: (b[k - 1] + b[k]) / 2, np, celo: true, k }; }
  const k = Math.ceil(np);
  return { x: b[k - 1], np, celo: false, k };
}
export const niz = (a) => a.map((x) => String(x).replace(".", ",")).join("; ");
export const vejica = (x) => String(x).replace(".", ",");
// binomski koeficient
export function C(n, k) {
  if (k < 0 || k > n) return 0;
  let r = 1;
  for (let i = 1; i <= k; i++) r = (r * (n - k + i)) / i;
  return Math.round(r);
}
export const fakulteta = (n) => (n <= 1 ? 1 : n * fakulteta(n - 1));
