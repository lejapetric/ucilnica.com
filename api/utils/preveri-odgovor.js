// api/utils/preveri-odgovor.js
// Primerja dijakov odgovor (niz iz obrazca) s pravilnim odgovorom naloge.
//
// Tipi odgovorov v naloge.json:
//   { "tip": "stevilo", "vrednost": 7, "toleranca": 0.01, "enota": "J" }   toleranca in enota nista obvezni
//   { "tip": "mnozica", "elementi": ["4", "5"] }              vrstni red ni pomemben
//   { "tip": "besedilo", "sprejemljivi": ["x = 4", "4"] }      presledki, velike črke in pika na koncu niso pomembni
//   { "tip": "izbira", "pravilna": "B" }                       možnosti so v naloga.moznosti (A, B, C …)
//
// Splošno pravilo: dijak, ki prepiše rešitev, kot jo stran prikaže (naloga.rezultat), ima vedno prav.

const MINUS = /[−–—]/g;
const NADPISANI = { "⁰": "0", "¹": "1", "²": "2", "³": "3", "⁴": "4", "⁵": "5", "⁶": "6", "⁷": "7", "⁸": "8", "⁹": "9", "⁻": "-" };

// Enotna oblika vnosa: minus, nadpisani znaki (cm³ → cm^3, 10⁻⁵ → 10^-5), presledki
export function poenotiVnos(niz) {
  return String(niz ?? "")
    .replace(MINUS, "-")
    .replace(/[⁻]?[⁰¹²³⁴⁵⁶⁷⁸⁹]+|⁻/g, (m) => "^" + [...m].map((c) => NADPISANI[c]).join(""))
    .replace(/[   ]/g, " ")
    .trim();
}

// ---------- računanje izraza: 3,5 · 10^-5, -8√6, 100π, (2/3)^2, √(2)/2 ----------

function izracunaj(izraz) {
  const s = izraz;
  let i = 0;
  const vrh = () => s[i];
  const vsota = () => {
    let x = produkt();
    while (vrh() === "+" || vrh() === "-") x = s[i++] === "+" ? x + produkt() : x - produkt();
    return x;
  };
  const produkt = () => {
    let x = enisko();
    for (;;) {
      const c = vrh();
      if (c === "*" || c === "/") {
        i++;
        const y = enisko();
        x = c === "*" ? x * y : x / y;
      } else if (c !== undefined && /[\d.(π√]/.test(c)) {
        x *= enisko(); // implicitno množenje: 8√6, 100π, 2(3)
      } else return x;
    }
  };
  const enisko = () => {
    if (vrh() === "-") return i++, -enisko();
    if (vrh() === "+") return i++, enisko();
    return potenca();
  };
  const potenca = () => {
    const x = osnova();
    if (vrh() === "^") {
      i++;
      return x ** enisko();
    }
    return x;
  };
  const osnova = () => {
    const c = vrh();
    if (c === "(") {
      i++;
      const x = vsota();
      if (s[i++] !== ")") throw new Error("oklepaj");
      return x;
    }
    if (c === "π") return i++, Math.PI;
    if (c === "√") {
      i++;
      return Math.sqrt(potenca());
    }
    const m = s.slice(i).match(/^\d+(?:\.\d+)?|^\.\d+/);
    if (!m) throw new Error("število");
    i += m[0].length;
    return Number(m[0]);
  };
  const x = vsota();
  if (i !== s.length) throw new Error("ostanek");
  return x;
}

// Razdeli vnos na številski izraz in enoto: "144,76 kJ" → { izraz: "144.76", enota: "kJ" }
const RE_ENOTA = /^[A-Za-zčšžČŠŽµμΩ°%‰€$][A-Za-zčšžČŠŽµμΩ°%‰€/·.\-^\d()\s]*$/;
export function razdeliVnos(niz) {
  let s = poenotiVnos(niz);
  // "x = 4", "x_1 = 4", "n = 7", "S = 12 cm²"
  s = s.replace(/^[A-Za-zα-ωΑ-Ω](?:_?\{?\w+\}?)?(?:\([^()]*\))?\s*(?:=|≈|≐)\s*(?=[-+\d.,(π√])/, "");
  s = s.replace(/^(?:≈|≐|=)\s*/, "").replace(/(\d)\s*[xX]\s*10\s*\^/g, "$1·10^");
  // stopinje in minute: 112°18' → 112 + 18/60
  const kot = s.match(/^([+-]?\d+(?:[.,]\d+)?)\s*°\s*(\d+(?:[.,]\d+)?)\s*['′](?:\s*(\d+(?:[.,]\d+)?)\s*["″])?$/);
  if (kot) {
    const [d, m, sek] = [kot[1], kot[2], kot[3] ?? "0"].map((x) => Number(x.replace(",", ".")));
    return { vrednost: Math.sign(d || 1) * (Math.abs(d) + m / 60 + sek / 3600), enota: "°" };
  }
  // število sega do prve črke, ki ni π ali eksponent (7,9e-5)
  const m = s.match(/^((?:[\d\s.,+\-*/·×:^()π√]|(?<=\d)[eE](?=[+-]?\d))+)(.*)$/);
  if (!m) return null;
  let izraz = m[1].trim();
  const enota = m[2].trim().replace(/\.$/, "");
  if (enota && !RE_ENOTA.test(enota)) return null;
  // več števil hkrati (»4 ali 8«, »4 or 8«) ni en odgovor: dijak bi lahko ugibal
  if (enota) {
    const brezPotenc = enota.replace(/\^\(?-?\d+\)?/g, "");
    if (/\d/.test(brezPotenc) || /(?:^|[^a-zčšž])(?:ali|oz|or|in|and|ter)(?![a-zčšž])/i.test(brezPotenc)) return null;
  }
  // presledek med skupinami števk je ločilo tisočic (45 360, 10 776,18), drugje se presledki zbrišejo
  izraz = izraz.replace(/(\d)\s+(?=\d{3}(?!\d))/g, "$1");
  if (/\d\s+\d/.test(izraz)) return null;
  izraz = izraz.replace(/\s+/g, "");
  izraz = izraz
    .replace(/(\d),(\d)/g, "$1.$2")
    .replace(/[·×]/g, "*")
    .replace(/:/g, "/")
    .replace(/(\d)[eE]([+-]?\d+)/g, "$1*10^($2)");
  if (/,/.test(izraz)) return null;
  try {
    const vrednost = izracunaj(izraz);
    return Number.isFinite(vrednost) ? { vrednost, enota } : null;
  } catch {
    return null;
  }
}

// "3,5" -> 3.5, "-1/2" -> -0.5, "7,9·10^-5", "7,9e-5", "2,5 m", "x = 4", "45 360", "100π", "-8√6"; NaN, če niz ni število
export function parseStevilo(niz) {
  const r = razdeliVnos(niz);
  return r ? r.vrednost : NaN;
}

// ---------- enote ----------

const PREDPONE = { G: 1e9, M: 1e6, k: 1e3, h: 1e2, d: 1e-1, c: 1e-2, m: 1e-3, µ: 1e-6, μ: 1e-6, u: 1e-6, n: 1e-9 };
const brezPresledkov = (e) => poenotiVnos(e).replace(/\s+/g, "").replace(/²/g, "^2").replace(/³/g, "^3");

// Faktor, s katerim pomnožimo vrednost v enoti »iz«, da dobimo vrednost v enoti »v«; null, če nista sorodni
// "kJ" → "J": 1000;  "mm^3" → "cm^3": 0,001;  "kPa" → "Pa": 1000
export function faktorEnote(iz, v) {
  const a = brezPresledkov(iz);
  const b = brezPresledkov(v);
  if (!a || !b) return null;
  if (a === b) return 1;
  const potencaA = a.match(/\^(\d)$/)?.[1];
  const potencaB = b.match(/\^(\d)$/)?.[1];
  if (potencaA !== potencaB) return null;
  const n = Number(potencaA ?? 1);
  const osnovaA = a.replace(/\^\d$/, "");
  const osnovaB = b.replace(/\^\d$/, "");
  const vrednostPredpone = (enota, osnova) => {
    if (enota === osnova) return 1;
    if (enota.length === osnova.length + 1 && enota.endsWith(osnova)) return PREDPONE[enota[0]] ?? null;
    return null;
  };
  // obe enoti imata isto osnovo (npr. m): kJ/J, cm/mm, MJ/kJ
  for (const osnova of ["m", "g", "J", "W", "N", "Pa", "V", "A", "L", "s", "Hz", "eV", "C", "F", "T", "Ω", "mol", "l"]) {
    const pa = vrednostPredpone(osnovaA, osnova);
    const pb = vrednostPredpone(osnovaB, osnova);
    if (pa !== null && pb !== null) return (pa / pb) ** n;
  }
  return null;
}

// ---------- prikazani rezultat kot navaden niz ----------

// HTML in LaTeX v navaden niz: "\(-8\sqrt{6}\)" → "-8√6", "\(112°\,18'\)" → "112° 18'"
export function vBesedilo(html) {
  let s = String(html ?? "")
    .replace(/<span class="ul"><span>([^<]*)<\/span><span>([^<]*)<\/span><\/span>/g, "($1)/($2)")
    .replace(/<sup>([^<]*)<\/sup>/g, "^$1")
    .replace(/<sub>([^<]*)<\/sub>/g, "_$1")
    .replace(/<[^>]+>/g, "")
    .replace(/&nbsp;/g, " ")
    .replace(/&lt;/g, "<")
    .replace(/&gt;/g, ">")
    .replace(/&amp;/g, "&")
    .replace(/\\[()[\]]/g, "")
    .replace(/\\left|\\right/g, "")
    .replace(/\{,\}/g, ",");
  // gnezdeni \frac in \sqrt: ponavljaj od znotraj navzven
  for (let k = 0; k < 5; k++) {
    s = s
      .replace(/\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}/g, "($1)/($2)")
      .replace(/\\sqrt\[([^\]]*)\]\{([^{}]*)\}/g, "($2)^(1/$1)")
      .replace(/\\sqrt\{([^{}]*)\}/g, (_, x) => (/^\w+$/.test(x) ? `√${x}` : `√(${x})`));
  }
  return s
    .replace(/\\cdot|\\times/g, "·")
    .replace(/\\approx/g, "≈")
    .replace(/\\pm/g, "±")
    .replace(/\\pi/g, "π")
    .replace(/\^\\circ|\\circ|\\degree/g, "°")
    .replace(/\\le(?:q)?\b/g, "≤")
    .replace(/\\ge(?:q)?\b/g, "≥")
    .replace(/\\infty/g, "∞")
    .replace(/\\,|\\;|\\!|\\ |~/g, " ")
    .replace(/\^\{([^{}]*)\}/g, "^$1")
    .replace(/_\{([^{}]*)\}/g, "_$1")
    .replace(/\\(?:mathrm|text|mathbf|operatorname)\{([^{}]*)\}/g, "$1")
    .replace(/\\([a-zA-Z]+)/g, "$1")
    .replace(MINUS, "-")
    .replace(/\s+/g, " ")
    .trim();
}

const normaliziraj = (niz) =>
  poenotiVnos(niz)
    .toLowerCase()
    .replace(/[’‘ʼ`´′]/g, "'")
    .replace(/[″“”„]/g, '"')
    .replace(/[×*]/g, "·")
    .replace(/\s+/g, "")
    .replace(/[.!]+$/, "");

// Ali je vnos enak rezultatu, kot ga prikaže stran (tudi brez »x =« na začetku)
export function enakPrikazanemu(vnos, rezultat) {
  if (!rezultat) return false;
  const v = normaliziraj(vnos);
  if (!v) return false;
  const r = normaliziraj(vBesedilo(rezultat));
  if (!r) return false;
  if (v === r) return true;
  const brezImena = (x) => x.replace(/^[a-zα-ω](?:_?\w+)?(?:\([^()]*\))?(?:=|≈)/, "");
  return brezImena(v) === brezImena(r);
}

// ---------- množice in več rešitev ----------

// "{4, 5}", "4; 5", "4 5", "±4", "x1 = -4, x2 = 4" → ["4", "5"] …
function parseMnozica(niz) {
  let s = poenotiVnos(niz).replace(/^\{|\}$/g, "").trim();
  if (s === "") return [];
  // ločilo je vejica ali podpičje; brez njiju presledek (»4 5«) ali »in«/»ali«
  const deli = /[;,]/.test(s) ? s.split(/\s*[;,]\s*|\s+(?:in|ali)\s+/) : s.split(/\s+(?:in|ali)\s+|\s+(?![=])(?<![=]\s*)/);
  return deli
    .map((d) => d.trim().replace(/^[A-Za-z](?:_?\w+)?\s*=\s*/, ""))
    .filter(Boolean)
    .flatMap((d) => (d.startsWith("±") ? [d.slice(1), "-" + d.slice(1)] : [d]));
}
// Element kot primerljiva oblika: števila po vrednosti (0,5 = 1/2), ostalo kot besedilo
const kljucElementa = (e) => {
  const x = parseStevilo(e);
  return Number.isFinite(x) ? `#${Math.round(x * 1e9) / 1e9}` : normaliziraj(e);
};

// ---------- preverjanje ----------

// naloga (neobvezno) dá prikazani rezultat; z njim se sprejme prepis rešitve in enota rezultata
export function preveriOdgovor(odgovor, vnos, naloga = {}) {
  if (odgovor.tip !== "izbira" && enakPrikazanemu(vnos, naloga.rezultat)) return true;
  switch (odgovor.tip) {
    case "stevilo": {
      const r = razdeliVnos(vnos);
      if (!r) return false;
      const toleranca = odgovor.toleranca ?? 1e-9;
      const ustreza = (x) => Number.isFinite(x) && Math.abs(x - odgovor.vrednost) <= toleranca;
      // vnos v enoti naloge ali brez enote
      const enotaNaloge = odgovor.enota ?? "";
      if (r.enota && enotaNaloge) {
        const f = faktorEnote(r.enota, enotaNaloge);
        if (f !== null && ustreza(r.vrednost * f)) return true;
      } else if (ustreza(r.vrednost)) return true;
      // vrednost, kot jo stran prikaže (zaokrožena, morda v drugi enoti): »1,3 s«, »144,76 kJ«, »5,62 · 10^-3 mol/(L s)«
      const prikaz = razdeliVnos(vBesedilo(naloga.rezultat ?? ""));
      if (prikaz && Number.isFinite(prikaz.vrednost)) {
        let x = r.vrednost;
        if (r.enota && prikaz.enota) {
          const f = faktorEnote(r.enota, prikaz.enota);
          if (f === null) return false;
          x *= f;
        }
        if (Math.abs(x - prikaz.vrednost) <= 1e-9 * Math.max(1, Math.abs(prikaz.vrednost))) return true;
        // brez enote, rezultat pa je v drugi enoti kot naloga (144,76 → kJ → J)
        if (!r.enota && prikaz.enota && enotaNaloge) {
          const f = faktorEnote(prikaz.enota, enotaNaloge);
          if (f !== null && f !== 1 && ustreza(r.vrednost * f)) return true;
        }
      }
      return false;
    }
    case "mnozica": {
      const vneseni = new Set(parseMnozica(vnos).map(kljucElementa));
      const pravilni = new Set(odgovor.elementi.map(kljucElementa));
      return vneseni.size === pravilni.size && [...pravilni].every((e) => vneseni.has(e));
    }
    case "besedilo": {
      const v = normaliziraj(vnos);
      return odgovor.sprejemljivi.map(normaliziraj).includes(v);
    }
    case "izbira":
      return String(vnos).trim().toUpperCase().replace(/[).]$/, "") === odgovor.pravilna;
    default:
      throw new Error(`Neznan tip odgovora: ${odgovor.tip}`);
  }
}
