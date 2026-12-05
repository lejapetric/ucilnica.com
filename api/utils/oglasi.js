// api/utils/oglasi.js
// Oglasi Google AdSense. Vse nastavitve so v .env, zato se brez njih na strani ne pokaže nič:
//   ADSENSE_CLIENT        id založnika, npr. ca-pub-1234567890123456 (AdSense → Račun → Podatki o računu)
//   ADSENSE_REZA_STRAN    id oglasne enote ob straneh (računalnik), npr. 1234567890
//   ADSENSE_REZA_SPODAJ   id oglasne enote spodaj (telefon)
//   OGLASI_PREDOGLED=1    sive škatle namesto pravih oglasov (za preizkus postavitve, brez AdSense)
//
// Pojavna okna (vinjete med stranmi) in soglasje za piškotke ureja Google sam, ko je skripta naložena:
// vklopiš jih v AdSense (Oglasi → Samodejni oglasi → Vinjete; Zasebnost in sporočanje → Evropski predpisi).
// Oglasov ne vidijo plačniki paketa, ki še velja.

const CLIENT_VZOREC = /^ca-pub-\d{10,20}$/;
const REZA_VZOREC = /^\d{5,20}$/;

export function nastavitveOglasov(env = process.env) {
  const client = CLIENT_VZOREC.test(env.ADSENSE_CLIENT ?? "") ? env.ADSENSE_CLIENT : null;
  const reza = (v) => (REZA_VZOREC.test(v ?? "") ? v : null);
  return {
    client,
    reze: { stran: reza(env.ADSENSE_REZA_STRAN), spodaj: reza(env.ADSENSE_REZA_SPODAJ) },
    predogled: !client && env.OGLASI_PREDOGLED === "1",
  };
}

export const oglasiVklopljeni = (env = process.env) => {
  const n = nastavitveOglasov(env);
  return Boolean(n.client || n.predogled);
};

// Plačnik paketa, ki še velja, oglasov ne vidi
export function brezOglasov(uporabnik, zdaj = new Date()) {
  if (!uporabnik || !["osnovni", "premium"].includes(uporabnik.paket)) return false;
  return !uporabnik.paketVelja || new Date(uporabnik.paketVelja) >= zdaj;
}

// GET /api/oglasi: ali naj stran pokaže oglase in katere
export function odgovorOglasi(uporabnik, env = process.env, zdaj = new Date()) {
  const n = nastavitveOglasov(env);
  if (!(n.client || n.predogled) || brezOglasov(uporabnik, zdaj)) return { prikazi: false };
  return { prikazi: true, ...n };
}

// /ads.txt: Google z njim preveri, da je stran res tvoja (brez id-ja prazno)
export function adsTxt(env = process.env) {
  const { client } = nastavitveOglasov(env);
  if (!client) return "";
  return `google.com, ${client.replace(/^ca-/, "")}, DIRECT, f08c47fec0942fa0\n`;
}

// Domene, ki jih AdSense in Googlovo okno za soglasje potrebujeta v CSP
export const CSP_OGLASI = {
  script: [
    "https://pagead2.googlesyndication.com",
    "https://*.googlesyndication.com",
    "https://*.adtrafficquality.google",
    "https://*.google.com",
    "https://*.gstatic.com",
    "https://*.doubleclick.net",
    "https://*.googletagservices.com",
  ],
  frame: ["https://*.googlesyndication.com", "https://*.doubleclick.net", "https://*.google.com", "https://*.adtrafficquality.google"],
  connect: [
    "https://*.googlesyndication.com",
    "https://*.google.com",
    "https://*.doubleclick.net",
    "https://*.adtrafficquality.google",
    "https://*.googleadservices.com",
  ],
  img: ["https:"],
  style: ["https://*.gstatic.com"],
};
