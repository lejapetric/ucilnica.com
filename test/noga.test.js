// Noga: povezave na strani O nas, Kontakt, Pogoji uporabe, Zasebnost in Piškotki.
// Strani morajo obstajati in ne smejo vsebovati nadomestnih besedil (npr. »[e-naslov]«),
// ker so bile pravne strani zaradi tega že enkrat umaknjene.
import { test, before, after } from "node:test";
import assert from "node:assert/strict";

process.env.JWT_SECRET = "testna-skrivnost";
const { default: app } = await import("../app.js");

let server, url;
before(async () => {
  server = app.listen(0);
  await new Promise((r) => server.once("listening", r));
  url = `http://localhost:${server.address().port}`;
});
after(() => server.close());

const STRANI = ["/o-nas.html", "/kontakt.html", "/pogoji.html", "/zasebnost.html", "/piskotki.html"];

test("noga vodi na vse strani z informacijami", async () => {
  const noga = await (await fetch(url + "/components/footer.html")).text();
  for (const pot of STRANI) assert.ok(noga.includes(`href="${pot}"`), pot);
});

test("strani iz noge obstajajo in nimajo nadomestnih besedil", async () => {
  for (const pot of STRANI) {
    const res = await fetch(url + pot);
    assert.equal(res.status, 200, pot);
    const html = await res.text();
    assert.ok(!/\[[^\]<>"]*(ime|naslov|e-naslov|ponudnik)[^\]<>"]*\]/i.test(html), `${pot}: oglati oklepaji`);
    assert.ok(!/example\.(com|org)|Ime Priimek|Ulica 1\b/i.test(html), `${pot}: zgledni podatki`);
    assert.ok(/mailto:[^"@]+@[^"]+"/.test(html) || pot === "/piskotki.html", `${pot}: manjka e-naslov`);
  }
});
