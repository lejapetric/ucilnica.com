// public/components/domov.js
// Naslovnica: razdelek pod polico. Gost vidi tri korake in gumb za registracijo,
// prijavljen pa svojo pripravo: odštevanje do mature in snov tega tedna (le, če ima
// nastavljeno Sprotno učenje), zadnjo odprto razlago in naloge, ki mu še ne gredo.
(() => {
  const $ = (id) => document.getElementById(id);
  const DAN = 86_400_000;

  // slovenska dvojina in množina: 1 dan, 2 dneva, 3 dnevi, 5 dni
  const sklon = (n, [ena, dve, tri, pet]) => {
    const d = n % 100;
    return d === 1 ? ena : d === 2 ? dve : d === 3 || d === 4 ? tri : pet;
  };

  const json = (pot) =>
    fetch(pot)
      .then((r) => (r.ok ? r.json() : null))
      .catch(() => null);

  function nadaljuj() {
    let z = null;
    try {
      z = JSON.parse(localStorage.getItem("ucilnica-zadnja-snov") || "null");
    } catch {
      /* zasebno okno ali pokvarjen zapis */
    }
    if (!z || typeof z.url !== "string" || !/^\/views\//.test(z.url) || !z.naslov) return;
    $("domovNadaljuj").href = z.url;
    $("domovZadnjaSnov").textContent = z.naslov;
    $("domovZadnjiPredmet").textContent = z.predmet || "";
    $("domovNadaljuj").hidden = false;
  }

  function priprava(p) {
    if (!p?.nastavitve) {
      $("domovNastavi").hidden = false;
      return;
    }
    const datum = p.matura?.zacetek || p.nastavitve.datumMature;
    if (!datum) {
      $("domovNastavi").hidden = false;
      return;
    }
    const danes = new Date(`${p.danes || new Date().toISOString().slice(0, 10)}T00:00:00`);
    const dan = new Date(`${datum}T00:00:00`);
    const dni = Math.max(0, Math.round((dan - danes) / DAN));
    $("domovDni").textContent = String(dni);
    $("domovDniBeseda").textContent = sklon(dni, ["dan", "dneva", "dnevi", "dni"]);
    $("domovDatum").textContent = `do mature (${dan.toLocaleDateString("sl-SI", { day: "numeric", month: "long", year: "numeric" })})`;

    const snovi = p.teden?.snovi ?? [];
    const teden = $("domovTeden");
    if (snovi.length) {
      const opravljene = snovi.filter((s) => s.opravljena).length;
      const naslov = document.createElement("span");
      naslov.className = "domov-teden-naslov";
      naslov.textContent = `Ta teden: ${opravljene}/${snovi.length} snovi`;
      const ul = document.createElement("ul");
      for (const s of snovi) {
        const li = document.createElement("li");
        li.textContent = s.naslov;
        if (s.opravljena) li.className = "opravljena";
        ul.append(li);
      }
      teden.replaceChildren(naslov, ul);
    }
    $("domovOdstevanje").hidden = false;
  }

  function naloge(seznam) {
    const n = Array.isArray(seznam) ? seznam.length : 0;
    if (!n) return;
    $("domovNeuspesne").textContent = String(n);
    $("domovNalogBeseda").textContent = sklon(n, ["naloga", "nalogi", "naloge", "nalog"]);
    $("domovNaloge").querySelector(".domov-opis").textContent =
      `ti še ${sklon(n, ["ne gre", "ne gresta", "ne gredo", "ne gre"])}. Poskusi znova.`;
    $("domovNaloge").hidden = false;
  }

  // 47 → "47", 492 → "490+", 27396 → "27.000+"
  const zaokrozi = (n) => {
    if (n < 100) return String(n);
    const korak = 10 ** (String(n).length - 2);
    const z = Math.floor(n / korak) * korak;
    return String(z).replace(/\B(?=(\d{3})+$)/g, ".") + (z < n ? "+" : "");
  };

  async function stevilke() {
    const s = await json("/api/stevilke");
    const vrsta = $("domovStevilke");
    if (!s || !vrsta) return;
    for (const el of vrsta.querySelectorAll("[data-stevilka]")) {
      const n = Number(s[el.dataset.stevilka]);
      if (!n) return; // brez vseh številk vrstice raje ne pokažemo
      el.textContent = zaokrozi(n);
    }
    vrsta.hidden = false;
  }

  async function zacni() {
    if (!$("tvojaPriprava")) return;
    const u = await (window.piflarJaz ? window.piflarJaz() : json("/api/jaz?gost=1"));
    if (!u) return stevilke(); // gost: trije koraki in številke
    document.querySelector('[data-domov="gost"]').hidden = true;
    document.querySelector('[data-domov="prijavljen"]').hidden = false;
    const ime = u.uporabniskoIme || u.ime;
    $("domovNaslov").textContent = ime ? `Tvoja priprava, ${ime}` : "Tvoja priprava";
    $("domovPodnaslov").textContent = "Kje si ostal(a) in kaj te čaka ta teden.";
    nadaljuj();
    const [p, n] = await Promise.all([json("/api/priprava"), json("/api/napredek?stanje=neuspesno")]);
    priprava(p);
    naloge(n);
  }

  zacni();
})();
