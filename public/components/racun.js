// public/components/racun.js
// Strani Uredi podatke (profil.html) in Nastavitve (nastavitve.html).
// Stran izbere atribut data-stran na <script>.
(() => {
  const stran = document.currentScript?.dataset.stran;
  const TEMA_KLJUC = "piflar-tema-izbira";
  const VELIKOST_SLIKE = 256; // px, slika se pomanjša v brskalniku
  // Barve predmetov (enake kot knjige na polici, components/polica.js)
  const BARVE_PREDMETOV = {
    matematika: "#D2343F", slovenscina: "#B5782B", anglescina: "#1F3A68", fizika: "#1E4FB8",
    kemija: "#0B7285", biologija: "#2E7D4F", informatika: "#2458D3", geografija: "#1F6A8A",
    zgodovina: "#8A5A21", nemscina: "#B8261C", francoscina: "#24418F", italijanscina: "#A84A27",
    spanscina: "#1C56A3", psihologija: "#6A4CA8", sociologija: "#0E6F68", filozofija: "#3A4A6B",
    ekonomija: "#16704A", glasba: "#7A1F3D", umetnostna_zgodovina: "#9A4317",
    statistika: "#D2343F",
  };

  const poslji = (metoda, pot, telo) =>
    fetch(pot, {
      method: metoda,
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(telo),
    }).catch(() => null);

  const sporoci = (el, besedilo, uspeh = false) => {
    el.textContent = besedilo;
    el.classList.toggle("uspeh", uspeh);
  };

  async function jaz() {
    const res = await fetch("/api/jaz").catch(() => null);
    if (res?.ok) return res.json();
    location.replace(`/prijava.html?naprej=${encodeURIComponent(location.pathname)}`);
    return null;
  }

  const obvestiGlavo = (u) => window.dispatchEvent(new CustomEvent("piflar:uporabnik", { detail: u }));

  // Slika → kvadrat 256 × 256 (obreže na sredini) → JPEG data URL
  function pomanjsaj(datoteka) {
    return new Promise((ok, napaka) => {
      const url = URL.createObjectURL(datoteka);
      const img = new Image();
      img.onload = () => {
        const stranica = Math.min(img.width, img.height);
        const platno = document.createElement("canvas");
        platno.width = platno.height = VELIKOST_SLIKE;
        platno
          .getContext("2d")
          .drawImage(img, (img.width - stranica) / 2, (img.height - stranica) / 2, stranica, stranica, 0, 0, VELIKOST_SLIKE, VELIKOST_SLIKE);
        URL.revokeObjectURL(url);
        ok(platno.toDataURL("image/jpeg", 0.85));
      };
      img.onerror = () => {
        URL.revokeObjectURL(url);
        napaka(new Error("Slike ni mogoče prebrati."));
      };
      img.src = url;
    });
  }

  // ============================================================
  // UREDI PODATKE
  // ============================================================
  async function profil() {
    const u = await jaz();
    if (!u) return;
    const form = document.getElementById("profil");
    const sporocilo = document.getElementById("sporocilo");
    const predogled = document.getElementById("slikaPredogled");
    let slika = u.slika ?? null;

    const leto = new Date().getFullYear();
    const letoMature = document.getElementById("letoMature");
    for (let l = leto; l <= leto + 4; l++) letoMature.add(new Option(String(l), String(l)));
    if (u.letoMature && ![...letoMature.options].some((o) => o.value === String(u.letoMature)))
      letoMature.add(new Option(String(u.letoMature), String(u.letoMature)));

    const izrisiSliko = () => {
      predogled.replaceChildren(window.piflarAvatar({ ...u, uporabniskoIme: form.uporabniskoIme.value.trim() || u.uporabniskoIme, slika }, "avatar--profil"));
      document.getElementById("slikaOdstrani").hidden = !slika;
    };

    form.uporabniskoIme.value = u.uporabniskoIme ?? "";
    form.email.value = u.email;
    form.sola.value = u.sola ?? "";
    form.letnik.value = u.letnik ?? "";
    form.letoMature.value = u.letoMature ?? "";
    // brez izbrane vrste šole = neznano
    const izbranTip = form.querySelector(`[name="tipSole"][value="${u.tipSole}"]`);
    if (izbranTip) izbranTip.checked = true;
    const tipSole = () => form.querySelector('[name="tipSole"]:checked')?.value ?? "neznano";
    // gimnazija s seznama, leto mature iz letnika (components/sola.js)
    window.ucilnicaSola?.vezi(form);
    form.querySelector(`[name="ravenMatematike"][value="${u.ravenMatematike ?? ""}"]`).checked = true;

    // Moji predmeti: seznam predmetov splošne ali poklicne mature (po vrsti šole; če
    // vrsta šole ni znana, oba), imena vzamemo s kart na naslovnici, da je seznam
    // vedno enak kot tam. Vsak predmet je ploščica v barvi predmeta (kot na polici).
    const izbrani = new Set(u.predmeti ?? []);
    const izbira = document.getElementById("predmetiIzbira");
    const stevec = document.getElementById("predmetiStevec");
    let vsiPredmeti = [];
    const vidniPredmeti = () => {
      const tip = tipSole();
      if (tip === "neznano") return vsiPredmeti;
      return vsiPredmeti.filter((p) => p.slug.startsWith("poklicna_") === (tip === "srednja_strokovna"));
    };
    const osveziStevec = () => {
      const n = vidniPredmeti().filter((p) => izbrani.has(p.slug)).length;
      stevec.textContent = n ? `Izbranih: ${n}` : "";
    };
    const ploscica = (p) => {
      const label = document.createElement("label");
      label.className = "racun-predmet";
      label.style.setProperty("--predmet", BARVE_PREDMETOV[p.slug.replace(/^poklicna_/, "")] ?? "var(--primary)");
      const cb = Object.assign(document.createElement("input"), { type: "checkbox", value: p.slug, checked: izbrani.has(p.slug) });
      cb.addEventListener("change", () => {
        cb.checked ? izbrani.add(p.slug) : izbrani.delete(p.slug);
        osveziStevec();
      });
      const znak = document.createElement("span");
      znak.className = "racun-predmet-znak";
      znak.setAttribute("aria-hidden", "true");
      znak.textContent = p.ime.slice(0, 2);
      const ime = document.createElement("span");
      ime.className = "racun-predmet-ime";
      ime.textContent = p.ime;
      const kljukica = document.createElement("span");
      kljukica.className = "racun-predmet-kljukica";
      kljukica.setAttribute("aria-hidden", "true");
      label.append(cb, znak, ime, kljukica);
      return label;
    };
    const izrisiPredmete = () => {
      const nasi = vidniPredmeti();
      const skupine = [
        ["Splošna matura", nasi.filter((p) => !p.slug.startsWith("poklicna_"))],
        ["Poklicna matura", nasi.filter((p) => p.slug.startsWith("poklicna_"))],
      ].filter(([, s]) => s.length);
      izbira.replaceChildren(
        ...skupine.flatMap(([naslov, seznam]) => {
          const mreza = document.createElement("div");
          mreza.className = "racun-predmeti-mreza";
          mreza.append(...seznam.map(ploscica));
          if (skupine.length === 1) return [mreza];
          const h = document.createElement("h3");
          h.className = "racun-predmeti-skupina";
          h.textContent = naslov;
          return [h, mreza];
        })
      );
      if (!nasi.length) izbira.textContent = "Seznama predmetov ni bilo mogoče naložiti.";
      osveziStevec();
    };
    try {
      const html = await (await fetch("/")).text();
      const doc = new DOMParser().parseFromString(html, "text/html");
      vsiPredmeti = [...doc.querySelectorAll("#predmeti a.chapter-card")]
        .map((a) => ({ slug: a.getAttribute("href")?.match(/^\/views\/([a-z_]+)\/\1\.html$/)?.[1], ime: a.querySelector("h3")?.textContent.trim() }))
        .filter((p) => p.slug && p.ime);
    } catch {
      /* brez seznama: izbira ostane prazna */
    }
    form.querySelectorAll('[name="tipSole"]').forEach((r) => r.addEventListener("change", izrisiPredmete));
    izrisiPredmete();
    // Glava na tabli: ime in oznake (šola, letnik, matura) iz shranjenih podatkov
    const RAVNI = { osnovna: "osnovna", visja: "višja" };
    const izrisiGlavo = () => {
      const ime = form.uporabniskoIme.value.trim();
      document.getElementById("profilIme").textContent = ime || "Uredi podatke";
      const oznake = [
        u.sola,
        u.letnik && `${u.letnik}. letnik`,
        u.letoMature && `Matura ${u.letoMature}`,
        RAVNI[u.ravenMatematike] && `Matematika: ${RAVNI[u.ravenMatematike]}`,
      ].filter(Boolean);
      document.getElementById("profilOznake").replaceChildren(
        ...oznake.map((o) => Object.assign(document.createElement("li"), { textContent: o }))
      );
    };

    form.uporabniskoIme.addEventListener("input", () => (izrisiSliko(), izrisiGlavo()));
    const preveriIme = window.piflarPreveriIme(form.uporabniskoIme);
    izrisiSliko();
    izrisiGlavo();
    document.getElementById("slikaGumbi").hidden = false;
    form.hidden = false;
    // povezava »Uredi izbiro« z naslovnice (/profil.html#predmeti): obrazec je bil skrit
    if (location.hash === "#predmeti") document.getElementById("predmeti").scrollIntoView({ block: "start" });

    document.getElementById("slikaVnos").addEventListener("change", async (e) => {
      const datoteka = e.target.files?.[0];
      e.target.value = "";
      if (!datoteka) return;
      try {
        slika = await pomanjsaj(datoteka);
        izrisiSliko();
        sporoci(sporocilo, "Slika bo shranjena, ko klikneš Shrani spremembe.", true);
      } catch (err) {
        sporoci(sporocilo, err.message);
      }
    });
    document.getElementById("slikaOdstrani").addEventListener("click", () => {
      slika = null;
      izrisiSliko();
    });

    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      const ui = form.uporabniskoIme.value.trim();
      if (ui.length < 3 || ui.length > 30 || !/^[\p{L}\p{N}._-]+$/u.test(ui))
        return sporoci(sporocilo, "Uporabniško ime mora imeti 3–30 znakov: črke, številke, pike, vezaje ali podčrtaje (brez presledkov).");
      if (!(await preveriIme())) return sporoci(sporocilo, "To uporabniško ime je že zasedeno. Izberi drugo.");
      const res = await poslji("PATCH", "/api/jaz", {
        uporabniskoIme: ui,
        sola: form.sola.value,
        tipSole: tipSole(),
        letnik: form.letnik.value,
        letoMature: form.letoMature.value,
        ravenMatematike: form.ravenMatematike.value,
        // predmeti druge mature (npr. po menjavi šole) se ne shranijo; če seznama
        // ni bilo mogoče naložiti, shranjene izbire ne spreminjamo
        ...(vsiPredmeti.length && {
          predmeti: [...izbrani].filter((p) => vidniPredmeti().some((x) => x.slug === p)),
        }),
        slika,
      });
      const telo = await res?.json().catch(() => null);
      if (!res?.ok) return sporoci(sporocilo, telo?.message || "Shranjevanje ni uspelo.");
      Object.assign(u, telo);
      izrisiGlavo();
      obvestiGlavo(telo);
      sporoci(sporocilo, "Shranjeno.", true);
    });
  }

  // ============================================================
  // NASTAVITVE
  // ============================================================
  async function nastavitve() {
    const u = await jaz();
    if (!u) return;
    document.getElementById("nastavitve").hidden = false;

    // Tema: shrani se v brskalnik; "Kot sistem" (privzeto) izbriše izbiro
    let shranjena = null;
    try {
      shranjena = localStorage.getItem(TEMA_KLJUC);
    } catch { /* zasebno okno */ }
    document.querySelector(`[name="tema"][value="${shranjena ?? "sistem"}"]`).checked = true;
    document.querySelectorAll('[name="tema"]').forEach((r) =>
      r.addEventListener("change", () => {
        const sistemska = window.matchMedia?.("(prefers-color-scheme: dark)").matches ? "dark" : "light";
        try {
          if (r.value === "sistem") localStorage.removeItem(TEMA_KLJUC);
          else localStorage.setItem(TEMA_KLJUC, r.value);
        } catch { /* zasebno okno */ }
        window.nastaviTemo?.(r.value === "sistem" ? sistemska : r.value);
      })
    );

    // Obvestila: shranijo se takoj ob preklopu
    const obvSporocilo = document.getElementById("obvestilaSporocilo");
    for (const ime of ["opomniki", "novice"]) {
      const stikalo = document.querySelector(`[name="${ime}"]`);
      stikalo.checked = Boolean(u.nastavitve?.[ime]);
      stikalo.addEventListener("change", async () => {
        const res = await poslji("PATCH", "/api/jaz", { nastavitve: { [ime]: stikalo.checked } });
        if (res?.ok) sporoci(obvSporocilo, "Shranjeno.", true);
        else {
          stikalo.checked = !stikalo.checked;
          sporoci(obvSporocilo, "Shranjevanje ni uspelo.");
        }
      });
    }

    const geslo = document.getElementById("geslo");
    const gSporocilo = document.getElementById("gesloSporocilo");
    geslo.addEventListener("submit", async (e) => {
      e.preventDefault();
      const novo = geslo.novo.value;
      if (novo.length < 8 || !/\p{Lu}/u.test(novo) || !/\d/.test(novo))
        return sporoci(gSporocilo, "Novo geslo mora imeti vsaj 8 znakov, 1 veliko tiskano črko in 1 številko.");
      if (novo !== geslo.novo2.value) return sporoci(gSporocilo, "Novi gesli se ne ujemata.");
      const res = await poslji("POST", "/api/jaz/geslo", { staro: geslo.staro.value, novo });
      const telo = await res?.json().catch(() => null);
      if (!res?.ok) return sporoci(gSporocilo, telo?.message || "Sprememba ni uspela.");
      geslo.reset();
      sporoci(gSporocilo, "Geslo je spremenjeno.", true);
    });

    const izbris = document.getElementById("izbris");
    const iSporocilo = document.getElementById("izbrisSporocilo");
    izbris.addEventListener("submit", async (e) => {
      e.preventDefault();
      if (!izbris.geslo.value) return sporoci(iSporocilo, "Vpiši geslo.");
      if (!confirm("Res želiš izbrisati račun? Tega ni mogoče razveljaviti.")) return;
      const res = await poslji("DELETE", "/api/jaz", { geslo: izbris.geslo.value });
      if (res?.ok) {
        location.href = "/";
        return;
      }
      const telo = await res?.json().catch(() => null);
      sporoci(iSporocilo, telo?.message || "Izbris ni uspel.");
    });
  }

  if (stran === "profil") profil();
  else if (stran === "nastavitve") nastavitve();
})();
