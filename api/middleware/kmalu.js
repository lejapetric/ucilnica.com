// api/middleware/kmalu.js
// Samo na veji production: dokler vsebina ni objavljena, je na voljo le naslovnica
// s pravnimi stranmi. Vse ostale strani pokažejo »Kmalu na voljo«, API za vsebino
// pa vrne 503. Uporabi ga server.js (testi uvozijo app.js brez tega filtra).
// Ko želiš objaviti vso vsebino, odstrani to datoteko in vrstico v server.js.
import { fileURLToPath } from "node:url";

const publicDir = fileURLToPath(new URL("../../public", import.meta.url));

const DOVOLJENE_STRANI = new Set([
  "/", "/index.html", "/404.html", "/kmalu.html",
  "/kolofon.html", "/pogoji.html", "/zasebnost.html", "/piskotki.html",
]);
// Skupni deli strani (glava, meni, noga, slogi, skripte)
const DOVOLJENE_MAPE = ["/components/", "/style/"];
// API, ki ga potrebuje glava (preveri prijavo); vse ostalo je zaprto
const DOVOLJEN_API = new Set(["/api/jaz", "/api/odjava"]);

export default function kmalu(req, res, next) {
  const pot = decodeURIComponent(req.path);
  if (pot.startsWith("/api/")) {
    if (DOVOLJEN_API.has(pot)) return next();
    return res.status(503).json({ message: "Vsebina bo kmalu na voljo." });
  }
  if (DOVOLJENE_STRANI.has(pot)) return next();
  if (DOVOLJENE_MAPE.some((m) => pot.startsWith(m))) return next();
  // datoteke v korenu (npr. favicon, robots.txt), ki niso strani
  if (/^\/[^/]+\.(ico|png|svg|txt|webmanifest|xml)$/.test(pot)) return next();
  res.status(200).set("Cache-Control", "no-cache").sendFile("kmalu.html", { root: publicDir });
}
