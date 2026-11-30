// api/utils/seo.js
// Za iskalnike (Google): robots.txt, sitemap.xml, kanonični naslov strani in strukturirani podatki
// naslovnice. Javni naslov strani je JAVNI_URL (npr. https://učilnica.com), da ob menjavi domene
// ni treba popravljati datotek. Brez JAVNI_URL se uporabi naslov, na katerega je prišla zahteva.
import { readdirSync, readFileSync } from "node:fs";
import { join, relative, sep } from "node:path";
import { domainToASCII } from "node:url";

// Ime strani, kot naj ga Google pokaže v zadetkih, in zapisi, po katerih ljudje iščejo
export const IME_STRANI = "Učilnica.com";
export const DRUGA_IMENA = ["Ucilnica.com", "Učilnica", "Ucilnica", "ucilnica.com", "učilnica.com"];
export const OPIS_STRANI =
  "Priprava na maturo iz vseh predmetov splošne gimnazije in poklicne mature: razlage snovi po maturitetnem katalogu, tipi nalog z rešitvami po korakih in maturitetne pole.";

// Javni naslov brez končne poševnice, domena v obliki, ki jo razumejo iskalniki (punycode)
export function javniNaslov(req) {
  const nastavljen = process.env.JAVNI_URL?.trim();
  if (nastavljen) {
    try {
      const u = new URL(nastavljen);
      return `${u.protocol}//${domainToASCII(u.hostname) || u.hostname}${u.port ? ":" + u.port : ""}`;
    } catch {
      /* napačen JAVNI_URL: uporabi naslov zahteve */
    }
  }
  const protokol = req.get("x-forwarded-proto")?.split(",")[0].trim() || req.protocol;
  return `${protokol}://${req.get("host")}`;
}

// Kanonični naslov strani: /index.html → /, sicer pot brez poizvedbe
export function kanonicnaPot(pot) {
  if (pot === "/index.html") return "/";
  return pot.replace(/\/index\.html$/, "/");
}

// Strani, ki sodijo v zemljevid strani: vse .html razen delov strani (components/),
// strani z noindex (prijava, profil …) in 404
const IZPUSTI_MAPE = new Set(["components"]);
const IZPUSTI_STRANI = new Set(["404.html"]);

export function straniZaZemljevid(publicDir) {
  const strani = [];
  (function preglej(mapa) {
    for (const vnos of readdirSync(mapa, { withFileTypes: true })) {
      const pot = join(mapa, vnos.name);
      if (vnos.isDirectory()) {
        if (mapa === publicDir && IZPUSTI_MAPE.has(vnos.name)) continue;
        preglej(pot);
      } else if (vnos.name.endsWith(".html") && !IZPUSTI_STRANI.has(vnos.name)) {
        const html = readFileSync(pot, "utf8");
        if (/<meta[^>]+name=["']robots["'][^>]*noindex/i.test(html)) continue;
        strani.push(kanonicnaPot("/" + relative(publicDir, pot).split(sep).join("/")));
      }
    }
  })(publicDir);
  // naslovnica prva, nato strani predmetov pred podstranmi
  return strani.sort((a, b) => a.split("/").length - b.split("/").length || a.localeCompare(b));
}

const xmlUbezi = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

export function sitemapXml(osnova, strani) {
  const vrstice = strani.map((pot) => {
    // poti so lahko s šumniki ali presledki: v sitemapu morajo biti kodirane
    const loc = xmlUbezi(osnova + encodeURI(pot));
    const prioriteta = pot === "/" ? "1.0" : pot.split("/").length <= 4 ? "0.8" : "0.6";
    return `  <url><loc>${loc}</loc><priority>${prioriteta}</priority></url>`;
  });
  return `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${vrstice.join("\n")}\n</urlset>\n`;
}

export function robotsTxt(osnova) {
  return [
    "# Učilnica.com",
    "User-agent: *",
    "Allow: /",
    // API vrača podatke za strani, ne strani same; Googlebot ga lahko kliče pri izrisu, zato ni prepovedan.
    "",
    `Sitemap: ${osnova}/sitemap.xml`,
    "",
  ].join("\n");
}

// Strukturirani podatki za naslovnico: ime strani (WebSite → ime v zadetkih Googla, tudi
// ucilnica brez strešice) in organizacija (logotip)
export function strukturiraniPodatki(osnova) {
  const podatki = [
    {
      "@context": "https://schema.org",
      "@type": "WebSite",
      "@id": `${osnova}/#website`,
      name: IME_STRANI,
      alternateName: DRUGA_IMENA,
      url: `${osnova}/`,
      inLanguage: "sl-SI",
      description: OPIS_STRANI,
    },
    {
      "@context": "https://schema.org",
      "@type": "EducationalOrganization",
      "@id": `${osnova}/#organizacija`,
      name: IME_STRANI,
      alternateName: DRUGA_IMENA,
      url: `${osnova}/`,
      logo: `${osnova}/favicon-512.png`,
    },
  ];
  // </ v JSON bi zaprl <script>
  return podatki
    .map((p) => `<script type="application/ld+json">${JSON.stringify(p).replace(/</g, "\\u003c")}</script>`)
    .join("\n    ");
}

// Naslovnica z vstavljenimi absolutnimi naslovi (og:url, og:image, JSON-LD)
export function naslovnicaHtml(html, osnova) {
  const glava =
    `<link rel="canonical" href="${osnova}/">\n    ` +
    `<meta property="og:url" content="${osnova}/">\n    ` +
    `<meta property="og:image" content="${osnova}/favicon-512.png">\n    ` +
    strukturiraniPodatki(osnova) +
    "\n</head>";
  return html.replace("</head>", glava);
}
