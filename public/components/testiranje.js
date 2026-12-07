// public/components/testiranje.js
// Admin stran Testiranje (admin-testiranje.html): seznam vseh strani in pol s kljukico »preverjeno«.
// Stanje pride s strežnika (GET /api/admin/testiranje): ne | ok | znova (vsebina se je po kljukici spremenila).
// Vsa besedila gredo v textContent (nikoli v innerHTML).
(() => {
  const $ = (id) => document.getElementById(id);
  const NA_STRAN = 150;
  let postavke = [];
  let skupine = [];
  let prikazanih = NA_STRAN;

  function el(oznaka, lastnosti = {}, ...otroci) {
    const e = document.createElement(oznaka);
    for (const [k, v] of Object.entries(lastnosti)) {
      if (k in e) e[k] = v;
      else e.setAttribute(k, v);
    }
    for (const o of otroci.flat()) if (o !== null && o !== undefined && o !== false) e.append(o);
    return e;
  }

  async function api(metoda, pot, telo) {
    const res = await fetch("/api/admin/testiranje" + pot, {
      method: metoda,
      headers: telo ? { "Content-Type": "application/json" } : {},
      body: telo ? JSON.stringify(telo) : undefined,
    }).catch(() => null);
    if (!res) throw new Error("Ni povezave s strežnikom.");
    if (res.status === 401) {
      location.replace(`/prijava.html?naprej=${encodeURIComponent(location.pathname)}`);
      throw new Error("Prijavi se.");
    }
    const podatki = await res.json().catch(() => ({}));
    if (!res.ok) throw Object.assign(new Error(podatki.message || "Napaka."), { status: res.status });
    return podatki;
  }

  const datum = (d) => (d ? new Date(d).toLocaleDateString("sl-SI") : "");
  const brezStresic = (s) => s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "");
  const filter = () => Object.fromEntries(new FormData($("testFilter")));

  function izbrane() {
    const f = filter();
    const q = brezStresic((f.q ?? "").trim());
    return postavke
      .filter((p) => (!f.predmet || p.predmet === f.predmet) && (!f.skupina || p.skupina === f.skupina) && (!f.stanje || p.stanje === f.stanje))
      .filter((p) => !q || brezStresic(`${p.naslov} ${p.ime} ${p.skupina} ${p.url}`).includes(q))
      .sort((a, b) =>
        (a.stanje === "znova" ? 0 : 1) - (b.stanje === "znova" ? 0 : 1) ||
        a.ime.localeCompare(b.ime, "sl") ||
        skupine.indexOf(a.skupina) - skupine.indexOf(b.skupina) ||
        a.red - b.red ||
        a.naslov.localeCompare(b.naslov, "sl", { numeric: true })
      );
  }

  function ploscica(naslov, vrednost, razred = "") {
    return el("div", { className: `admin-ploscica ${razred}` },
      el("span", { className: "admin-ploscica-naslov" }, naslov),
      el("span", { className: "admin-ploscica-vrednost" }, vrednost));
  }

  function izrisiPovzetek() {
    const st = (s) => postavke.filter((p) => p.stanje === s).length;
    const ok = st("ok");
    $("testPloscice").replaceChildren(
      ploscica("Preverjeno", ok.toLocaleString("sl-SI")),
      ploscica("Preveri znova", st("znova").toLocaleString("sl-SI"), st("znova") ? "test-ploscica--znova" : ""),
      ploscica("Še nepregledano", st("ne").toLocaleString("sl-SI")),
      ploscica("Opravljeno", `${postavke.length ? Math.round((100 * ok) / postavke.length) : 0} %`)
    );
    const po = new Map();
    for (const p of postavke) {
      if (!po.has(p.predmet)) po.set(p.predmet, { ime: p.ime, vseh: 0, ok: 0, znova: 0 });
      const v = po.get(p.predmet);
      v.vseh++;
      if (p.stanje === "ok") v.ok++;
      if (p.stanje === "znova") v.znova++;
    }
    $("testPredmeti").replaceChildren(
      ...[...po.values()].sort((a, b) => a.ime.localeCompare(b.ime, "sl")).map((v) => {
        const odst = Math.round((100 * v.ok) / v.vseh);
        const trak = el("span", { className: "test-trak" }, el("i", { style: `width:${odst}%` }));
        return el("tr", {},
          el("td", {}, v.ime),
          el("td", { className: "test-st" }, trak, `${odst} %`),
          el("td", { className: "test-st" }, String(v.ok)),
          el("td", { className: "test-st" + (v.znova ? " test-znova-besedilo" : "") }, String(v.znova)),
          el("td", { className: "test-st" }, String(v.vseh)));
      })
    );
  }

  function stanje(p) {
    const td = el("td", { className: "test-stanje" });
    if (p.stanje === "znova") {
      td.append(el("span", { className: "test-oznaka test-oznaka--znova" }, "Preveri znova"),
        ` spremenjeno po ${datum(p.cas)} `);
      const gumb = el("button", { type: "button", className: "btn btn-secondary test-gumb" }, "Znova preverjeno");
      gumb.addEventListener("click", () => oznaci(p, true));
      td.append(gumb);
    } else if (p.stanje === "ok") {
      td.append(el("span", { className: "test-oznaka test-oznaka--ok" }, `Preverjeno ${datum(p.cas)}`));
    }
    return td;
  }

  function izrisiSeznam() {
    const vse = izbrane();
    $("testStevec").textContent = `Prikazanih ${Math.min(prikazanih, vse.length).toLocaleString("sl-SI")} od ${vse.length.toLocaleString("sl-SI")}. Najprej so tiste, ki jih je treba preveriti znova.`;
    $("testVrstice").replaceChildren(
      ...vse.slice(0, prikazanih).map((p) => {
        const kljukica = el("input", { type: "checkbox", className: "test-kljukica", checked: p.stanje === "ok" });
        kljukica.setAttribute("aria-label", `Preverjeno: ${p.naslov}`);
        kljukica.addEventListener("change", () => oznaci(p, kljukica.checked));
        return el("tr", { className: `test-vrstica--${p.stanje}` },
          el("td", {}, kljukica),
          el("td", {}, el("a", { href: p.url, target: "_blank", rel: "noopener" }, p.naslov)),
          el("td", {}, p.ime),
          el("td", {}, p.skupina),
          stanje(p));
      })
    );
    $("testVec").hidden = vse.length <= prikazanih;
  }

  async function oznaci(p, preverjeno) {
    $("testNapaka").textContent = "";
    try {
      const odg = await api("PUT", `/${p.id}`, { preverjeno });
      Object.assign(p, { stanje: odg.stanje, cas: odg.cas, admin: odg.admin });
    } catch (e) {
      $("testNapaka").textContent = `Kljukica se ni shranila: ${e.message}`;
    }
    izrisiSeznam();
    izrisiPovzetek();
  }

  async function nalozi() {
    try {
      const podatki = await api("GET", "");
      postavke = podatki.postavke;
      skupine = podatki.skupine;
    } catch (e) {
      $("testNapaka").textContent =
        e.status === 404 ? "Testiranje je vklopljeno samo na razvojni različici strani in samo za admine." : e.message;
      return;
    }
    const predmeti = [...new Map(postavke.map((p) => [p.predmet, p.ime]))].sort((a, b) => a[1].localeCompare(b[1], "sl"));
    const f = $("testFilter");
    f.predmet.append(...predmeti.map(([v, ime]) => new Option(ime, v)));
    f.skupina.append(...skupine.filter((s) => postavke.some((p) => p.skupina === s)).map((s) => new Option(s, s)));
    const iz = new URLSearchParams(location.search);
    for (const k of ["predmet", "skupina", "stanje", "q"]) if (iz.get(k)) f[k].value = iz.get(k);
    $("testiranje").hidden = false;
    izrisiPovzetek();
    izrisiSeznam();
  }

  $("testFilter").addEventListener("input", () => {
    prikazanih = NA_STRAN;
    const iz = new URLSearchParams(Object.entries(filter()).filter(([, v]) => v));
    history.replaceState(null, "", iz.size ? `?${iz}` : location.pathname);
    izrisiSeznam();
  });
  $("testFilter").addEventListener("submit", (e) => e.preventDefault());
  $("testVec").addEventListener("click", () => {
    prikazanih += 300;
    izrisiSeznam();
  });

  nalozi();
})();
