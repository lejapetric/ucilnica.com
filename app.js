// app.js
// Express aplikacija brez zagona strežnika (zažene jo server.js, testi jo uvozijo).
import express from "express";
import compression from "compression";
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";

import apiRouter from "./api/routes/api.js";
import ctrlPlacila from "./api/controllers/placila.js";
import errorHandler from "./api/middleware/error-handler.js";
import { varnostneGlave, preveriIzvor } from "./api/middleware/varnost.js";
import { belezObiske } from "./api/utils/obiski.js";
import { adsTxt } from "./api/utils/oglasi.js";
import { javniNaslov, kanonicnaPot, naslovnicaHtml, robotsTxt, sitemapXml, straniZaZemljevid } from "./api/utils/seo.js";

const isProduction = process.env.NODE_ENV === "production";
const publicDir = fileURLToPath(new URL("./public", import.meta.url));

const app = express();
app.disable("x-powered-by");
// Railway je pred aplikacijo en posrednik (proxy): req.ip je tako pravi IP obiskovalca (za omejitev
// poskusov prijave), req.secure pa pove, ali je obiskovalec prišel prek HTTPS.
app.set("trust proxy", Number(process.env.TRUST_PROXY ?? 1));

// Varnostne glave na vseh odgovorih (CSP, prepoved tujih okvirjev, HSTS …)
app.use(varnostneGlave);

// Stiskanje odgovorov (gzip/brotli): HTML, CSS, JS in JSON so 4- do 10-krat manjši (meni sidebar.html
// 174 kB → okoli 15 kB). Slike in videi so že stisnjeni, zato jih filter izpusti.
app.use(compression());

// Štetje obiskov strani za admin stran (samo odprte strani HTML, brez robotov)
app.use(belezObiske);

// Stripe webhook potrebuje surovo telo za preverjanje podpisa, zato je pred express.json()
app.post("/api/placila/webhook", express.raw({ type: "application/json" }), ctrlPlacila.webhook);

// API
// 200 kB: profilna slika (pomanjšana v brskalniku) pride kot data URL
// preveriIzvor: zahteve, ki kaj spremenijo, sprejme samo s te strani (zaščita pred CSRF)
app.use("/api", preveriIzvor, express.json({ limit: "200kb" }), apiRouter);

// Za iskalnike: robots.txt, sitemap.xml (vse javne strani, preberejo se ob zagonu) in naslovnica
// z absolutnimi naslovi (kanonični naslov, Open Graph, strukturirani podatki). Domena je iz JAVNI_URL.
// Naročnina je lahko izklopljena (stran preusmeri na naslovnico): takrat je ni v zemljevidu
const straniZemljevida = straniZaZemljevid(publicDir).filter((pot) => process.env.NAROCNINA === "1" || pot !== "/narocnina.html");
const naslovnica = readFileSync(new URL("./public/index.html", import.meta.url), "utf8");
app.get("/robots.txt", (req, res) => {
  res.type("text/plain").send(robotsTxt(javniNaslov(req)));
});
// ads.txt za Google AdSense (prazen, dokler ADSENSE_CLIENT ni nastavljen)
app.get("/ads.txt", (req, res) => {
  res.type("text/plain").send(adsTxt());
});
app.get("/sitemap.xml", (req, res) => {
  res.type("application/xml").send(sitemapXml(javniNaslov(req), straniZemljevida));
});
app.get(["/", "/index.html"], (req, res) => {
  res.setHeader("Cache-Control", "no-cache");
  res.type("html").send(naslovnicaHtml(naslovnica, javniNaslov(req)));
});

// Naročnina je začasno izklopljena (NAROCNINA=1 jo vklopi): stran Naročnina preusmeri na naslovnico
app.get(["/narocnina.html", "/components/narocnina.js"], (req, res, next) => {
  if (process.env.NAROCNINA === "1") return next();
  res.redirect(302, "/");
});

// Statične datoteke iz public/. Strani, skripte, slogi in podatki (HTML, JS, CSS, JSON) se
// spreminjajo z vsako objavo, zato jih brskalnik vsakič preveri (no-cache z ETag, 304, če se niso
// spremenili). Sicer bi po objavi še en dan kazal star meni in stare skripte. Slike in pisave
// predpomni 1 dan.
const VEDNO_PREVERI = /\.(html|js|mjs|css|json)$/;
app.use(express.static(publicDir, {
  maxAge: isProduction ? "1d" : 0,
  setHeaders(res, pot) {
    if (VEDNO_PREVERI.test(pot)) res.setHeader("Cache-Control", "no-cache");
    // Kanonični naslov strani (Google ga upošteva tudi v glavi odgovora): ena različica brez ?…
    // (deli strani v components/ niso strani, zato jih izpusti)
    const { req } = res;
    if (pot.endsWith(".html") && !req.path.startsWith("/components/")) {
      res.setHeader("Link", `<${javniNaslov(req) + encodeURI(kanonicnaPot(decodeURIComponent(req.path)))}>; rel="canonical"`);
    }
  },
}));

// Vse ostalo: stran ne obstaja
app.use((req, res) => {
  res.status(404).sendFile("404.html", { root: publicDir });
});

app.use(errorHandler);

export default app;
