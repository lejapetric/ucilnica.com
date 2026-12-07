// Iskalniki: robots.txt, sitemap.xml, kanonični naslov in strukturirani podatki naslovnice
import { test, before, after } from "node:test";
import assert from "node:assert/strict";

process.env.JWT_SECRET = "testna-skrivnost";
process.env.JAVNI_URL = "https://učilnica.com";
const { default: app } = await import("../app.js");

let server, url;
before(async () => {
  server = app.listen(0);
  await new Promise((r) => server.once("listening", r));
  url = `http://localhost:${server.address().port}`;
});
after(() => server.close());

const DOMENA = "https://xn--uilnica-j6a.com";

test("robots.txt dovoli vse in pokaže na sitemap", async () => {
  const res = await fetch(url + "/robots.txt");
  assert.equal(res.status, 200);
  const besedilo = await res.text();
  assert.match(besedilo, /User-agent: \*\nAllow: \//);
  assert.ok(besedilo.includes(`Sitemap: ${DOMENA}/sitemap.xml`));
});

test("sitemap.xml ima javne strani, ne pa zasebnih in delov strani", async () => {
  const res = await fetch(url + "/sitemap.xml");
  assert.equal(res.status, 200);
  assert.match(res.headers.get("content-type"), /xml/);
  const xml = await res.text();
  assert.ok(xml.includes(`<loc>${DOMENA}/</loc>`));
  assert.ok(xml.includes(`<loc>${DOMENA}/views/matematika/matematika.html</loc>`));
  for (const zasebna of ["/prijava.html", "/profil.html", "/404.html", "/components/", "/index.html"]) {
    assert.ok(!xml.includes(DOMENA + zasebna + "<"), zasebna);
  }
  assert.ok(!xml.includes("/components/"));
});

test("naslovnica ima kanonični naslov in ime strani v obeh zapisih", async () => {
  for (const pot of ["/", "/index.html"]) {
    const html = await (await fetch(url + pot)).text();
    assert.ok(html.includes(`<link rel="canonical" href="${DOMENA}/">`), pot);
    const ld = [...html.matchAll(/<script type="application\/ld\+json">(.*?)<\/script>/g)].map((m) => JSON.parse(m[1]));
    const spletna = ld.find((p) => p["@type"] === "WebSite");
    assert.equal(spletna.name, "Učilnica.com");
    assert.ok(spletna.alternateName.includes("Ucilnica.com"));
    assert.equal(spletna.url, `${DOMENA}/`);
  }
});

test("strani imajo kanonični naslov v glavi odgovora, deli strani pa ne", async () => {
  const res = await fetch(url + "/views/matematika/matematika.html?x=1");
  assert.equal(res.headers.get("link"), `<${DOMENA}/views/matematika/matematika.html>; rel="canonical"`);
  const del = await fetch(url + "/components/footer.html");
  assert.equal(del.headers.get("link"), null);
});

test("favicon je na voljo", async () => {
  for (const pot of ["/favicon.ico", "/favicon.svg", "/favicon-512.png"]) {
    assert.equal((await fetch(url + pot)).status, 200, pot);
  }
});
