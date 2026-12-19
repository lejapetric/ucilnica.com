// public/components/components.js
// Skupni del vseh strani: header, sidebar, footer, MathJax, fiksni header,
// temni način in iskanje po snovi.

const MATHJAX_URL = "https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-mml-chtml.js";
const MOBILE_BREAKPOINT = 768;
const HIDE_HEADER_AFTER = 80; // px
const TEMA_KLJUC = "piflar-tema-izbira";

// Prijavljen uporabnik ali null za gosta. Na strani se vpraša samo enkrat (glava, kvadratki,
// naslovnica, napredek pri nalogah), gost pa ne dobi napake 401 v konzoli.
let jazObljuba = null;
function piflarJaz() {
  jazObljuba ??= fetch("/api/jaz?gost=1")
    .then((r) => (r.ok ? r.json() : null))
    .catch(() => null);
  return jazObljuba;
}
window.piflarJaz = piflarJaz;

// Množica obstoječih plonk listkov (/api/plonk), da strani ne ugibajo z zahtevami, ki vrnejo 404
let plonkObljuba = null;
function piflarPlonk() {
  plonkObljuba ??= fetch("/api/plonk")
    .then((r) => (r.ok ? r.json() : []))
    .then((s) => new Set(s))
    .catch(() => new Set());
  return plonkObljuba;
}
window.piflarPlonk = piflarPlonk;

// ============================================================
// 0. TEMA — začetno temo nastavi tema.js v <head> (pred izrisom). Privzeto velja
//    nastavitev sistema; svetli ali temni način se izbere s stikalom v glavi
//    (#temaPreklop) ali v Nastavitvah (racun.js kliče nastaviTemo). Obe zapišeta
//    izbiro pod isti ključ.
// ============================================================
function nastaviTemo(tema) {
  document.documentElement.dataset.theme = tema;
  const gumb = document.getElementById("temaPreklop");
  if (!gumb) return;
  const temna = tema === "dark";
  gumb.setAttribute("aria-pressed", String(temna));
  gumb.setAttribute("aria-label", temna ? "Vklopi svetli način" : "Vklopi temni način");
  gumb.title = temna ? "Svetli način" : "Temni način";
}

function shranjenaTema() {
  try {
    const t = localStorage.getItem(TEMA_KLJUC);
    return t === "dark" || t === "light" ? t : null;
  } catch {
    return null; // zasebno okno
  }
}

function initTema() {
  nastaviTemo(document.documentElement.dataset.theme);
  document.getElementById("temaPreklop")?.addEventListener("click", () => {
    const nova = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
    nastaviTemo(nova);
    try {
      localStorage.setItem(TEMA_KLJUC, nova);
    } catch {
      /* zasebno okno: tema velja do osvežitve */
    }
  });
  // Brez lastne izbire stran sledi sistemu tudi, ko se ta preklopi (npr. zvečer).
  const mq = window.matchMedia?.("(prefers-color-scheme: dark)");
  mq?.addEventListener?.("change", (e) => {
    if (!shranjenaTema()) nastaviTemo(e.matches ? "dark" : "light");
  });
}

// ============================================================
// 1. MATHJAX — naloži se samo na straneh, ki vsebujejo formule
//    (ali imajo data-math, ker formule naložijo kasneje, npr. naloge)
// ============================================================
// Formula v besedilu (ne v svoji vrstici), ki je širša od odstavka, bi na telefonu raztegnila
// stran čez rob zaslona. Taka dobi razred mjx-siroka (snov.css, style.css): svojo vrstico z drsnikom.
function oznaciSirokeFormule() {
  document.querySelectorAll('mjx-container:not([display="true"])').forEach((f) => {
    // okvir je najbližji blokovni element (vrstični, npr. <span> ali <p> z display: inline, ima širino 0)
    let okvir = f.parentElement;
    while (okvir && okvir.parentElement && getComputedStyle(okvir).display.startsWith("inline")) okvir = okvir.parentElement;
    if (!okvir) return;
    f.classList.remove("mjx-siroka");
    if (f.getBoundingClientRect().width > okvir.clientWidth + 1) f.classList.add("mjx-siroka");
  });
}
let casSirokih;
window.addEventListener("resize", () => {
  clearTimeout(casSirokih);
  casSirokih = setTimeout(oznaciSirokeFormule, 200);
});

function loadMathJax() {
  const text = document.body.textContent;
  const hasMath = text.includes("\\(") || text.includes("\\[") || text.includes("$$");
  if (!hasMath && !document.querySelector("[data-math]")) return;

  // Konfiguracija mora obstajati, preden se skripta naloži.
  window.MathJax = {
    tex: {
      inlineMath: [["\\(", "\\)"]],
      displayMath: [["$$", "$$"], ["\\[", "\\]"]],
      processEscapes: true,
      processEnvironments: true,
    },
    options: {
      skipHtmlTags: ["script", "noscript", "style", "textarea", "pre", "code"],
    },
    startup: {
      // po vsakem izrisu (tudi nalog, ki se naložijo pozneje) označi preširoke formule v besedilu
      ready() {
        window.MathJax.startup.defaultReady();
        const izrisi = window.MathJax.typesetPromise;
        window.MathJax.typesetPromise = (...args) => izrisi(...args).then((r) => (oznaciSirokeFormule(), r));
        window.MathJax.startup.promise.then(oznaciSirokeFormule);
      },
    },
  };

  const script = document.createElement("script");
  script.src = MATHJAX_URL;
  script.async = true;
  script.onerror = () => console.error("MathJax se ni naložil:", MATHJAX_URL);
  document.head.appendChild(script);
}

// ============================================================
// VIDEO RAZLAGE Z YOUTUBA
// ============================================================
// Videi so na YouTubu. Na strani je le prostor zanje: <div class="sklop-video" data-yt="<ključ>" hidden>.
// ID-je vpišeš v /videi/youtube.json: "ključ": "ID" (ali povezava na video) za oba načina,
// ali { "svetla": "ID", "temna": "ID" }, če imaš različici z belo in zeleno tablo.
// Dokler ključ nima ID-ja, prostor ostane skrit. Video se naloži šele ob kliku (sprva le sličica),
// zato stran ostane hitra. Predvajanje sporoči dogodek "piflar-video" (branje.js meri ogled).
let youtubeIdji;
function naloziYoutubeIdje() {
  youtubeIdji ??= fetch("/videi/youtube.json")
    .then((r) => (r.ok ? r.json() : {}))
    .catch(() => ({}));
  return youtubeIdji;
}

function youtubeId(vrednost) {
  const s = String(vrednost ?? "").trim();
  if (/^[\w-]{11}$/.test(s)) return s;
  const m = s.match(/(?:youtu\.be\/|[?&]v=|\/(?:embed|shorts|live)\/)([\w-]{11})/);
  return m ? m[1] : null;
}

// { svetla, temna } ali null, če video še ni na YouTubu
function idjaVidea(vnos) {
  if (vnos && typeof vnos === "object") {
    const svetla = youtubeId(vnos.svetla) ?? youtubeId(vnos.temna);
    const temna = youtubeId(vnos.temna) ?? svetla;
    return svetla ? { svetla, temna } : null;
  }
  const id = youtubeId(vnos);
  return id ? { svetla: id, temna: id } : null;
}

let youtubeApi;
function naloziYoutubeApi() {
  youtubeApi ??= new Promise((resolve, reject) => {
    if (window.YT?.Player) return resolve(window.YT);
    const prej = window.onYouTubeIframeAPIReady;
    window.onYouTubeIframeAPIReady = () => {
      prej?.();
      resolve(window.YT);
    };
    const s = document.createElement("script");
    s.src = "https://www.youtube.com/iframe_api";
    s.onerror = reject;
    document.head.appendChild(s);
  });
  return youtubeApi;
}

// Predvajalnik z lastnostmi, kot jih ima <video> (currentTime, duration, paused) in dogodki play,
// seeking in timeupdate, da ga branje.js meri enako kot prej video na strani
function predvajalnik(ovoj, mesto, id) {
  const vir = new EventTarget();
  vir.currentTime = 0;
  vir.duration = NaN;
  vir.paused = true;
  vir.closest = (izbirnik) => ovoj.closest(izbirnik);
  let stevec;
  const osvezi = (p) => {
    const t = p.getCurrentTime?.() ?? 0;
    if (Math.abs(t - vir.currentTime) > 2.5) vir.dispatchEvent(new Event("seeking"));
    vir.currentTime = t;
    vir.duration = p.getDuration?.() || NaN;
  };
  const ustvari = () => new window.YT.Player(mesto, {
    host: "https://www.youtube-nocookie.com",
    videoId: id,
    playerVars: { autoplay: 1, rel: 0, playsinline: 1, modestbranding: 1 },
    events: {
      onStateChange: (e) => {
        const p = e.target;
        osvezi(p);
        const igra = e.data === window.YT.PlayerState.PLAYING;
        if (igra && vir.paused) vir.dispatchEvent(new Event("play"));
        vir.paused = !igra;
        clearInterval(stevec);
        if (igra)
          stevec = setInterval(() => {
            osvezi(p);
            vir.dispatchEvent(new Event("timeupdate"));
          }, 1000);
      },
    },
  });
  naloziYoutubeApi()
    .then(() => {
      ustvari();
      document.dispatchEvent(new CustomEvent("piflar-video", { detail: vir }));
    })
    .catch(() => {
      // API se ni naložil (npr. blokator): navaden okvir, le brez merjenja ogleda
      const okvir = document.createElement("iframe");
      okvir.src = `https://www.youtube-nocookie.com/embed/${id}?autoplay=1&rel=0&playsinline=1`;
      okvir.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen";
      okvir.allowFullscreen = true;
      okvir.title = "Video razlaga";
      mesto.replaceWith(okvir);
    });
}

function slicicaVidea(ovoj, id, tema) {
  const gumb = document.createElement("button");
  gumb.type = "button";
  gumb.className = `yt-video video-${tema}`;
  gumb.setAttribute("aria-label", "Predvajaj video razlago");
  const slika = document.createElement("img");
  slika.src = `https://i.ytimg.com/vi/${id}/hqdefault.jpg`;
  slika.alt = "";
  slika.loading = "lazy";
  slika.decoding = "async";
  const ikona = document.createElement("span");
  ikona.className = "yt-video-gumb";
  ikona.setAttribute("aria-hidden", "true");
  gumb.append(slika, ikona);
  gumb.addEventListener("click", () => {
    const mesto = document.createElement("div");
    const okvir = document.createElement("div");
    okvir.className = `yt-video yt-video--predvaja video-${tema}`;
    okvir.append(mesto);
    gumb.replaceWith(okvir);
    predvajalnik(ovoj, mesto, id);
  });
  return gumb;
}

// Napolni en prostor za video; oznaka je napis nad videom
async function napolniVideo(ovoj, oznaka = "Video razlaga") {
  const idji = idjaVidea((await naloziYoutubeIdje())[ovoj.dataset.yt]);
  if (!idji) return;
  const napis = document.createElement("span");
  napis.className = "sklop-video-oznaka";
  napis.textContent = oznaka;
  if (idji.svetla === idji.temna) ovoj.replaceChildren(napis, slicicaVidea(ovoj, idji.svetla, "obe"));
  else ovoj.replaceChildren(napis, slicicaVidea(ovoj, idji.svetla, "svetla"), slicicaVidea(ovoj, idji.temna, "temna"));
  ovoj.hidden = false;
}

// Matematika: listek »Pazi« (predmeti/matematika.css) stoji ob besedilu, na katerega se nanaša:
// za postopkom ob zadnjem koraku, za odstavkom ob tem odstavku (besedilo ga obteka).
function initPaziListki() {
  if (document.documentElement.dataset.predmet !== "matematika") return;
  for (const pazi of document.querySelectorAll(".view .pazi")) {
    // rdeč listek samo za »Pazi:«, nasveti (»Nasvet za maturo:«, »Hitrejša pot:« …) so modri
    const oznaka = pazi.querySelector(":scope > strong:first-child")?.textContent.trim() ?? "";
    if (!/^Pazi\b/i.test(oznaka)) pazi.classList.add("pazi--nasvet");
    let prej = pazi.previousElementSibling;
    // seznam v razlagi (ne koraki naloge): listek gre ob odstavek nad seznamom
    if (prej?.matches("ul") && prej.previousElementSibling?.matches("p")) prej = prej.previousElementSibling;
    if (prej?.matches("ol, ul") && prej.lastElementChild?.matches("li")) {
      prej.lastElementChild.classList.add("ima-pazi");
      prej.lastElementChild.prepend(pazi);
      pazi.classList.add("pazi--ob");
    } else if (prej?.matches("p") && getComputedStyle(pazi.parentElement).display === "block") {
      prej.before(pazi);
      pazi.classList.add("pazi--ob");
      pazi.parentElement.classList.add("ima-pazi"); // okvir objame listek
    }
  }
}

function initVidei() {
  const prostori = document.querySelectorAll(".sklop-video[data-yt]");
  if (prostori.length) prostori.forEach((p) => napolniVideo(p));
}

// ============================================================
// 2. KOMPONENTE (header, sidebar, footer)
// ============================================================
// tema.js v <head> zahteve začne že med branjem strani (window.piflarKomponente)
async function naloziKomponento(ime) {
  const zacetna = window.piflarKomponente?.[ime];
  if (zacetna) return zacetna;
  const url = `/components/${ime}.html`;
  const res = await fetch(url);
  if (!res.ok) throw new Error(`${url} → ${res.status}`);
  return res.text();
}

async function loadComponent(ime) {
  const el = document.getElementById(ime);
  if (!el) return;
  try {
    el.innerHTML = await naloziKomponento(ime);
  } catch (err) {
    console.error("Napaka pri nalaganju komponente:", err);
  }
}

// ============================================================
// 3. SIDEBAR (odpri/zapri, podmeniji, aktivna povezava)
// ============================================================
// Pod Maturo vsakega predmeta doda »Vaja za maturo« (vadbene pole po letih in po snovi),
// za skupino »Maturitetne naloge po snovi«. Sidebar.html tako ostane enak za vse predmete.
function dodajVajoVMeni(sidebar) {
  const puscica =
    '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="9 18 15 12 9 6"></polyline></svg>';
  for (const meni of sidebar.querySelectorAll('.nav-sub[id$="-matura"]')) {
    const predmet = meni.id.slice(0, -"-matura".length);
    if (!/^[a-z_]+$/.test(predmet) || document.getElementById(`${predmet}-matura-vaja`)) continue;
    const poSnovi = meni.querySelector(`a[href="/views/${predmet}/matura/po_snovi/po_snovi.html"]`)?.closest(".nav-sub-sub-group");
    if (!poSnovi) continue;
    const vaja = `/views/${predmet}/matura/vaja`;
    const skupina = document.createElement("div");
    skupina.className = "nav-sub-sub-group";
    skupina.innerHTML = `
      <div class="nav-sub-sub-header">
        <a href="${vaja}/pole/pole.html" class="label">Vaja za maturo</a>
        <button type="button" class="dropdown-toggle" aria-expanded="false" data-target="${predmet}-matura-vaja" aria-label="Razširi vajo za maturo">${puscica}</button>
      </div>
      <div class="nav-sub-sub-list" id="${predmet}-matura-vaja">
        <a href="${vaja}/pole/pole.html">Vadbene pole</a>
        <a href="${vaja}/po_snovi/po_snovi.html">Vadbene naloge po snovi</a>
      </div>`;
    poSnovi.after(skupina);
  }
}

function initSidebar() {
  const sidebar = document.getElementById("sidebar");
  const mainContent = document.getElementById("mainContent");
  const menuBtn = document.getElementById("openSidebar");
  if (!sidebar) return;
  dodajVajoVMeni(sidebar);

  const overlay = document.createElement("div");
  overlay.className = "overlay";
  document.body.appendChild(overlay);

  function setOpen(open) {
    sidebar.classList.toggle("open", open);
    mainContent?.classList.toggle("shifted", open);
    overlay.classList.toggle("visible", open);
    menuBtn?.setAttribute("aria-expanded", String(open));
  }

  menuBtn?.addEventListener("click", () => setOpen(!sidebar.classList.contains("open")));
  document.getElementById("closeSidebar")?.addEventListener("click", () => setOpen(false));
  overlay.addEventListener("click", () => setOpen(false));
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") setOpen(false);
  });

  // En poslušalec za vse klike v sidebarju
  sidebar.addEventListener("click", (e) => {
    const toggle = e.target.closest(".dropdown-toggle");
    if (toggle) {
      const target = document.getElementById(toggle.dataset.target);
      if (!target) return;
      const isOpen = target.classList.toggle("open");
      toggle.classList.toggle("open", isOpen);
      toggle.setAttribute("aria-expanded", String(isOpen));
      return;
    }
    if (e.target.closest("a") && window.innerWidth <= MOBILE_BREAKPOINT) setOpen(false);
  });

  // Označi aktivno povezavo in odpri vse menije nad njo
  // (strani matura z ?leto= ali ?poglavje= imajo vsaka svojo povezavo)
  const currentPath = window.location.pathname;
  const links = [...sidebar.querySelectorAll(".sidebar-nav a")];
  const active =
    links.find((link) => link.getAttribute("href") === currentPath + window.location.search) ??
    links.find((link) => link.getAttribute("href") === currentPath);
  if (!active) return;

  active.classList.add("active");
  for (let el = active.parentElement; el && el !== sidebar; el = el.parentElement) {
    if (!el.id) continue;
    const toggle = sidebar.querySelector(`.dropdown-toggle[data-target="${el.id}"]`);
    if (!toggle) continue;
    el.classList.add("open");
    toggle.classList.add("open");
    toggle.setAttribute("aria-expanded", "true");
  }
}

// ============================================================
// 4. FIKSNI HEADER — skrij ob drsenju navzdol, pokaži ob drsenju navzgor
// ============================================================
function initHeader() {
  const header = document.getElementById("siteHeader");
  if (!header) return;

  const dateEl = document.getElementById("currentDate");
  if (dateEl) {
    dateEl.textContent = new Date().toLocaleDateString("sl-SI", {
      day: "numeric",
      month: "long",
      year: "numeric",
    });
  }

  let lastScrollY = window.scrollY;
  const onScroll = () => {
    const y = window.scrollY;
    header.classList.toggle("header--scrolled", y > 0);
    if (y <= 0 || y < lastScrollY) header.classList.remove("header--hidden");
    else if (y > HIDE_HEADER_AFTER) header.classList.add("header--hidden");
    lastScrollY = y;
  };
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();
}

// ============================================================
// 5. PRIJAVLJEN UPORABNIK V HEADERJU — krogec z inicialkami ali sliko
//    in spustni meni (podatki, naročnina, moje naloge, uredi podatke, nastavitve, odjava)
// ============================================================
const NAZIVI_PAKETOV = { osnovni: "Osnovni", premium: "Premium" };
const NAZIVI_SOL = { gimnazija: "Gimnazija", srednja_strokovna: "Srednja strokovna šola" };

// Prikazno ime: uporabniško ime (starejši računi brez njega: ime in priimek)
function prikaznoIme(u) {
  return u.uporabniskoIme || [u.ime, u.priimek].filter(Boolean).join(" ");
}
window.piflarIme = prikaznoIme;

// Sprotno preverjanje uporabniškega imena (registracija, Uredi podatke): med tipkanjem
// vpraša strežnik, ali je ime prosto, in to izpiše pod poljem (<small data-ime-stanje>).
// Vrne funkcijo, ki ob oddaji obrazca počaka na odgovor in vrne true, če je ime prosto.
const UPORABNISKO_IME = /^[\p{L}\p{N}._-]{3,30}$/u;
function preveriUporabniskoIme(vnos) {
  const stanje = vnos.closest(".prijava-polje")?.querySelector("[data-ime-stanje]");
  const navodilo = stanje?.textContent ?? "";
  let zadnje = null; // { ime, obljuba }
  let casovnik;
  const pokazi = (besedilo, razred) => {
    if (!stanje) return;
    stanje.textContent = besedilo;
    stanje.classList.toggle("ime-prosto", razred === "prosto");
    stanje.classList.toggle("ime-zasedeno", razred === "zasedeno");
  };
  const preveri = () => {
    const ime = vnos.value.trim();
    if (zadnje?.ime === ime) return zadnje.obljuba;
    let obljuba;
    if (!ime) obljuba = Promise.resolve({ prosto: false, napaka: null });
    else if (!UPORABNISKO_IME.test(ime))
      obljuba = Promise.resolve({
        prosto: false,
        napaka: ime.length < 3 || ime.length > 30 ? "Uporabniško ime mora imeti od 3 do 30 znakov." : "Dovoljene so črke, številke, pike, vezaji in podčrtaji (brez presledkov).",
      });
    else
      obljuba = fetch(`/api/uporabnisko-ime?ime=${encodeURIComponent(ime)}`)
        .then((r) => (r.ok ? r.json() : { prosto: true, nepreverjeno: true }))
        .catch(() => ({ prosto: true, nepreverjeno: true })); // brez povezave odloči strežnik ob oddaji
    zadnje = { ime, obljuba };
    obljuba.then((o) => {
      if (vnos.value.trim() !== ime) return;
      if (!ime) pokazi(navodilo);
      else if (o.prosto) pokazi(o.nepreverjeno ? navodilo : "✓ Uporabniško ime je prosto.", o.nepreverjeno ? null : "prosto");
      else pokazi(o.napaka || "To uporabniško ime je že zasedeno.", "zasedeno");
    });
    return obljuba;
  };
  vnos.addEventListener("input", () => {
    clearTimeout(casovnik);
    casovnik = setTimeout(preveri, 350);
  });
  vnos.addEventListener("blur", preveri);
  return async () => (await preveri()).prosto;
}
window.piflarPreveriIme = preveriUporabniskoIme;

// Inicialke iz uporabniškega imena: prva črka in prva naslednja velika črka
// ("LejaPetrič" → LP, "bor.kos" → BK), sicer iz imena in priimka
function inicialke(u) {
  const ui = (u.uporabniskoIme ?? "").trim();
  if (ui) {
    const besede = ui.match(/\p{Lu}?[\p{Ll}\p{N}]*/gu)?.filter(Boolean) ?? [];
    const deli = besede.length > 1 ? besede : ui.split(/[._-]+/).filter(Boolean);
    return ((deli[0]?.charAt(0) ?? "") + (deli[1]?.charAt(0) ?? "")).toUpperCase() || "?";
  }
  const crka = (s) => (s ?? "").trim().charAt(0).toUpperCase();
  return crka(u.ime) + crka(u.priimek) || "?";
}

// Krogec s sliko ali inicialkami; uporabljata ga glava in stran Uredi podatke
function avatar(u, razred = "") {
  const el = document.createElement("span");
  el.className = `avatar ${razred}`.trim();
  el.setAttribute("aria-hidden", "true");
  if (u.slika) {
    const img = document.createElement("img");
    img.src = u.slika;
    img.alt = "";
    el.appendChild(img);
  } else {
    el.textContent = inicialke(u);
  }
  return el;
}
window.piflarAvatar = avatar;

// Plačan paket, ki še velja, sicer null
function veljavenPaket(u) {
  if (!NAZIVI_PAKETOV[u.paket]) return null;
  if (u.paketVelja && new Date(u.paketVelja) <= new Date()) return null;
  return {
    naziv: NAZIVI_PAKETOV[u.paket],
    velja: u.paketVelja ? new Date(u.paketVelja).toLocaleDateString("sl-SI") : null,
  };
}

const IKONE_MENIJA = {
  profil: '<path d="M20 21a8 8 0 0 0-16 0"></path><circle cx="12" cy="8" r="4"></circle>',
  priprava: '<rect x="3" y="4" width="18" height="18" rx="2"></rect><path d="M16 2v4"></path><path d="M8 2v4"></path><path d="M3 10h18"></path><path d="M9 16l2 2 4-4"></path>',
  naloge: '<path d="M9 11l3 3 8-8"></path><path d="M20 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"></path>',
  nastavitve: '<circle cx="12" cy="12" r="3"></circle><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"></path>',
  narocnina: '<path d="M12 2l3 6.5 7 .9-5.1 4.8 1.3 7L12 17.8 5.8 21.2l1.3-7L2 9.4l7-.9z"></path>',
  admin: '<path d="M12 2l8 3v6c0 5-3.4 9.3-8 11-4.6-1.7-8-6-8-11V5z"></path><path d="M9 12l2 2 4-4"></path>',
  odjava: '<path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"></path><path d="M16 17l5-5-5-5"></path><path d="M21 12H9"></path>',
};
const ikona = (ime) =>
  `<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${IKONE_MENIJA[ime]}</svg>`;

async function initUporabnik() {
  const el = document.getElementById("uporabnik");
  if (!el) return;
  const u = await piflarJaz();
  if (!u) return uskladiZUporabnikom(null); // gost: ostane povezava "Prijava"
  izrisiUporabnika(el, u);
  uskladiZUporabnikom(u);
  // Stran Uredi podatke ob shranjevanju osveži krogec v glavi, maturo in predmete
  window.addEventListener("piflar:uporabnik", (e) => {
    izrisiUporabnika(el, e.detail);
    uskladiZUporabnikom(e.detail);
  });
}

function izrisiUporabnika(el, u) {
  document.getElementById("headerNarocnina")?.setAttribute("hidden", "");
  const polnoIme = prikaznoIme(u);

  const gumb = document.createElement("button");
  gumb.type = "button";
  gumb.className = "uporabnik-gumb";
  gumb.setAttribute("aria-haspopup", "menu");
  gumb.setAttribute("aria-expanded", "false");
  gumb.setAttribute("aria-controls", "uporabnikMeni");
  gumb.setAttribute("aria-label", `Račun: ${polnoIme}`);
  gumb.appendChild(avatar(u));

  const meni = document.createElement("div");
  meni.id = "uporabnikMeni";
  meni.className = "uporabnik-meni";
  meni.hidden = true;

  const glava = document.createElement("div");
  glava.className = "uporabnik-meni-glava";
  glava.appendChild(avatar(u, "avatar--velik"));
  const podatki = document.createElement("div");
  podatki.className = "uporabnik-meni-podatki";
  const imeEl = document.createElement("strong");
  imeEl.textContent = polnoIme;
  const emailEl = document.createElement("span");
  emailEl.textContent = u.email;
  podatki.append(imeEl, emailEl);
  const sola = [NAZIVI_SOL[u.tipSole], u.letnik && `${u.letnik}. letnik`].filter(Boolean).join(" · ");
  if (sola) {
    const solaEl = document.createElement("span");
    solaEl.className = "uporabnik-meni-sola";
    solaEl.textContent = sola;
    podatki.appendChild(solaEl);
  }
  glava.appendChild(podatki);
  meni.appendChild(glava);

  const paket = veljavenPaket(u);
  if (paket) {
    const p = document.createElement("div");
    p.className = "uporabnik-meni-paket";
    p.innerHTML = ikona("narocnina");
    const t = document.createElement("span");
    t.textContent = `Paket ${paket.naziv}` + (paket.velja ? `, velja do ${paket.velja}` : "");
    p.appendChild(t);
    meni.appendChild(p);
  }

  const seznam = document.createElement("nav");
  seznam.className = "uporabnik-meni-seznam";
  seznam.innerHTML = `
    <a href="/priprava.html" class="uporabnik-meni-vrstica" role="menuitem">${ikona("priprava")}Sprotno učenje</a>
    <a href="/napredek.html" class="uporabnik-meni-vrstica" role="menuitem">${ikona("naloge")}Moje naloge</a>
    <a href="/profil.html" class="uporabnik-meni-vrstica" role="menuitem">${ikona("profil")}Uredi podatke</a>
    <a href="/nastavitve.html" class="uporabnik-meni-vrstica" role="menuitem">${ikona("nastavitve")}Nastavitve</a>
    ${u.admin ? `<a href="/admin.html" class="uporabnik-meni-vrstica" role="menuitem">${ikona("admin")}Admin</a>` : ""}
    <a href="/narocnina.html" class="btn btn-primary uporabnik-meni-narocnina" role="menuitem">${ikona("narocnina")}${paket ? "Spremeni naročnino" : "Naročnina in paketi"}</a>
    <button type="button" class="uporabnik-meni-vrstica uporabnik-meni-odjava" role="menuitem">${ikona("odjava")}Odjava</button>`;
  meni.appendChild(seznam);

  function odpri(odprt) {
    meni.hidden = !odprt;
    gumb.setAttribute("aria-expanded", String(odprt));
    if (odprt) meni.querySelector("a")?.focus({ preventScroll: true });
  }
  gumb.addEventListener("click", (e) => {
    e.stopPropagation();
    odpri(meni.hidden);
  });
  document.addEventListener("click", (e) => {
    if (!meni.hidden && !el.contains(e.target)) odpri(false);
  });
  el.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && !meni.hidden) {
      odpri(false);
      gumb.focus();
    }
  });
  seznam.querySelector(".uporabnik-meni-odjava").addEventListener("click", async () => {
    await fetch("/api/odjava", { method: "POST" }).catch(() => null);
    window.location.href = "/";
  });

  el.replaceChildren(gumb, meni);
}

// ============================================================
// 6. ISKANJE PO SNOVI — predlogi pod iskalnikom v glavi
// ============================================================
// Zlaganje črk mora biti enako kot v api/utils/iskanje.js: male črke,
// brez strešic, enaka dolžina niza.
const STRESICE = { č: "c", ć: "c", š: "s", ž: "z", đ: "d" };
function zlozi(niz) {
  let out = "";
  for (const c of niz) {
    const m = c.toLowerCase();
    const z = m.length === c.length ? m : c;
    out += STRESICE[z] ?? z;
  }
  return out;
}

function iskalniIzraz(q) {
  const deli = zlozi(q.trim()).split(/\s+/).filter(Boolean).map((d) => d.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"));
  return deli.length ? new RegExp(deli.join("\\s+"), "g") : null;
}

// Odlomek z obarvano iskano besedo; besedilo gre v textContent, zato HTML iz
// vsebine ne more vstopiti v stran.
function odlomek(z, razred = "") {
  const p = document.createElement("span");
  p.className = `iskanje-odlomek ${razred}`.trim();
  const mark = document.createElement("mark");
  mark.textContent = z.zadetek;
  p.append(z.pred, mark, z.po);
  return p;
}

function initIskanje() {
  const form = document.getElementById("iskalnik");
  const vnos = document.getElementById("iskalnikVnos");
  const seznam = document.getElementById("iskalnikPredlogi");
  const odpri = document.getElementById("iskalnikOdpri");
  const header = document.getElementById("siteHeader");
  if (!form || !vnos || !seznam) return;

  const zacetni = new URLSearchParams(location.search).get(location.pathname === "/iskanje.html" ? "q" : "isci");
  if (zacetni) vnos.value = zacetni;
  // Smo na strani zadetkov ali na strani, odprti iz zadetka (?isci=): X v iskalniku
  // vrne na stran, kjer se je iskanje začelo.
  const vIskanju = Boolean(zacetni);
  function zapomniIzhodisce() {
    if (vIskanju) return; // izhodišče je že shranjeno ob prvem iskanju
    try {
      sessionStorage.setItem(IZHODISCE_KLJUC, location.pathname + location.search + location.hash);
    } catch {
      /* zasebno okno */
    }
  }

  let zadnji = "", casovnik = null, aktivni = -1, kontroler = null;

  const elementi = () => [...seznam.querySelectorAll("[role=option]")];
  function zapri() {
    seznam.hidden = true;
    vnos.setAttribute("aria-expanded", "false");
    vnos.removeAttribute("aria-activedescendant");
    aktivni = -1;
  }
  function oznaci(i) {
    const el = elementi();
    if (!el.length) return;
    aktivni = (i + el.length) % el.length;
    el.forEach((e, j) => e.classList.toggle("aktiven", j === aktivni));
    vnos.setAttribute("aria-activedescendant", el[aktivni].id);
    el[aktivni].scrollIntoView({ block: "nearest" });
  }

  function prikazi(q, podatki) {
    seznam.replaceChildren();
    if (!podatki.zadetki.length) {
      const prazno = document.createElement("div");
      prazno.className = "iskalnik-prazno";
      prazno.textContent = `Ni zadetkov za »${q}«.`;
      seznam.append(prazno);
    }
    podatki.zadetki.forEach((z, i) => {
      const a = document.createElement("a");
      a.href = z.povezava;
      a.id = `iskalnikPredlog${i}`;
      a.className = "iskalnik-predlog";
      a.setAttribute("role", "option");
      const kje = document.createElement("span");
      kje.className = "iskalnik-kje";
      kje.textContent = [z.poglavje, z.razdelek].filter(Boolean).join(" › ");
      a.append(odlomek(z), kje);
      seznam.append(a);
    });
    if (podatki.skupaj > 0) {
      const vsi = document.createElement("a");
      vsi.href = `/iskanje.html?q=${encodeURIComponent(q)}`;
      vsi.id = "iskalnikVsi";
      vsi.className = "iskalnik-vsi";
      vsi.setAttribute("role", "option");
      vsi.textContent = `Prikaži vse zadetke (${podatki.skupaj})`;
      seznam.append(vsi);
    }
    seznam.hidden = false;
    vnos.setAttribute("aria-expanded", "true");
    aktivni = -1;
  }

  async function poisci() {
    const q = vnos.value.trim();
    if (q === zadnji) return;
    zadnji = q;
    if (q.length < 2) return zapri();
    kontroler?.abort();
    kontroler = new AbortController();
    try {
      const res = await fetch(`/api/iskanje?predlogi=1&omejitev=8&q=${encodeURIComponent(q)}`, { signal: kontroler.signal });
      if (!res.ok) throw new Error(`iskanje → ${res.status}`);
      if (vnos.value.trim() === q) prikazi(q, await res.json());
    } catch (err) {
      if (err.name !== "AbortError") console.error("Napaka pri iskanju:", err);
    }
  }

  vnos.addEventListener("input", () => {
    clearTimeout(casovnik);
    casovnik = setTimeout(poisci, 250);
  });
  vnos.addEventListener("focus", () => {
    if (seznam.childElementCount && vnos.value.trim().length >= 2) {
      seznam.hidden = false;
      vnos.setAttribute("aria-expanded", "true");
    }
  });
  vnos.addEventListener("keydown", (e) => {
    if (e.key === "ArrowDown" || e.key === "ArrowUp") {
      if (seznam.hidden) return;
      e.preventDefault();
      oznaci(aktivni + (e.key === "ArrowDown" ? 1 : -1));
    } else if (e.key === "Enter" && aktivni >= 0 && !seznam.hidden) {
      e.preventDefault();
      elementi()[aktivni].click();
    } else if (e.key === "Escape") {
      zapri();
    }
  });
  form.addEventListener("submit", (e) => {
    if (vnos.value.trim().length < 2) e.preventDefault();
    else zapomniIzhodisce();
  });
  // klik na predlog (tudi Enter na izbranem predlogu)
  seznam.addEventListener("click", (e) => {
    if (e.target.closest("a[href]")) zapomniIzhodisce();
  });
  // X v iskalnem polju (dogodek "search" s praznim poljem)
  vnos.addEventListener("search", () => {
    if (vnos.value) return;
    zadnji = "";
    zapri();
    if (vIskanju) nazajIzIskanja();
    else if (header?.classList.contains("header--iskanje")) nastaviMobilno(false);
  });
  document.addEventListener("click", (e) => {
    if (!form.contains(e.target) && !odpri?.contains(e.target)) {
      zapri();
      if (header?.classList.contains("header--iskanje") && !vnos.value) nastaviMobilno(false);
    }
  });

  // Na ozkem zaslonu je iskalnik skrit za gumbom z lupo.
  function nastaviMobilno(odprt) {
    header?.classList.toggle("header--iskanje", odprt);
    odpri?.setAttribute("aria-expanded", String(odprt));
    if (odprt) vnos.focus();
    else zapri();
  }
  odpri?.addEventListener("click", () => nastaviMobilno(!header?.classList.contains("header--iskanje")));
}

// Stran, s katere je uporabnik začel iskati (zapiše jo initIskanje).
const IZHODISCE_KLJUC = "ucilnica-pred-iskanjem";
function nazajIzIskanja() {
  let cilj = null;
  try {
    cilj = sessionStorage.getItem(IZHODISCE_KLJUC);
    sessionStorage.removeItem(IZHODISCE_KLJUC);
  } catch {
    /* zasebno okno */
  }
  // samo poti na tej strani (brez //drug-streznik)
  if (!cilj || !/^\/(?!\/)/.test(cilj)) {
    cilj = location.pathname === "/iskanje.html" ? "/" : location.pathname;
  }
  location.href = cilj;
}

// ============================================================
// 7. OBARVANJE ISKANE BESEDE NA CILJNI STRANI (?isci=…&k=…#sidro)
// ============================================================
const BREZ_ISKANJA = "svg, script, style, nav, template, noscript, textarea, mjx-container";

// List s formulami v HTML: formula, širša od lista, se pomanjša, da je vidna v celoti
// (brez drsenja). Ob spremembi širine okna se izračuna znova.
function lfPrilagodi() {
  const formule = document.querySelectorAll(".lf-papir-html .lf-f");
  if (!formule.length) return;
  const izracunaj = () => formule.forEach((f) => {
    f.style.fontSize = "";
    const vnos = f.closest(".lf-vnos");
    if (!vnos || !f.offsetWidth) return;
    const slog = getComputedStyle(vnos);
    const prostor = vnos.clientWidth - parseFloat(slog.paddingLeft) - parseFloat(slog.paddingRight) - 8;
    if (f.offsetWidth > prostor) f.style.fontSize = `${Math.floor((prostor / f.offsetWidth) * 100)}%`;
  });
  poMathJaxu().then(() => {
    izracunaj();
    let cas;
    window.addEventListener("resize", () => { clearTimeout(cas); cas = setTimeout(izracunaj, 150); });
    // ob preklopu ravni postane vidna druga plošča
    document.querySelectorAll('.lf-raven input').forEach((i) => i.addEventListener("change", izracunaj));
  });
}

function poMathJaxu() {
  return new Promise((resolve) => {
    if (!window.MathJax) return resolve();
    let poskusi = 0;
    const cakaj = () => {
      const obljuba = window.MathJax?.startup?.promise;
      if (obljuba) return obljuba.then(resolve, resolve);
      if (++poskusi > 100) return resolve(); // MathJax se ni naložil: obarvamo vseeno
      setTimeout(cakaj, 100);
    };
    cakaj();
  });
}

// Besedilna vozlišča v enakem vrstnem redu in z enakimi izjemami, kot jih
// upošteva indeks na strežniku (brez formul, slik in kazala).
function besedilnaVozlisca(koren) {
  const sprehod = document.createTreeWalker(koren, NodeFilter.SHOW_TEXT, {
    acceptNode: (n) => (n.parentElement?.closest(BREZ_ISKANJA) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT),
  });
  const vozlisca = [];
  while (sprehod.nextNode()) vozlisca.push(sprehod.currentNode);
  return vozlisca;
}

async function oznaciIskanje() {
  const parametri = new URLSearchParams(location.search);
  const q = parametri.get("isci");
  const re = q && iskalniIzraz(q);
  const view = document.querySelector(".view");
  if (!re || !view) return;
  await poMathJaxu();

  const vozlisca = besedilnaVozlisca(view);
  const zacetki = [];
  let besedilo = "";
  for (const v of vozlisca) {
    zacetki.push(besedilo.length);
    besedilo += v.data;
  }
  const zlozeno = zlozi(besedilo);

  // Vsak zadetek razdelimo na kose po besedilnih vozliščih.
  const zadetki = [];
  let m;
  while ((m = re.exec(zlozeno))) {
    if (!m[0].length) { re.lastIndex++; continue; }
    const od = m.index, do_ = od + m[0].length, kosi = [];
    for (let i = 0; i < vozlisca.length; i++) {
      const a = zacetki[i], b = a + vozlisca[i].data.length;
      if (b <= od) continue;
      if (a >= do_) break;
      kosi.push({ vozlisce: vozlisca[i], od: Math.max(od, a) - a, do: Math.min(do_, b) - a });
    }
    zadetki.push(kosi);
  }
  if (!zadetki.length) return;

  // Izbrani zadetek: k-ti v razdelku iz sidra (ali na vsej strani).
  const sidro = decodeURIComponent(location.hash.slice(1));
  const koren = (sidro && document.getElementById(sidro)) || view;
  const vKorenu = zadetki.filter((kosi) => koren.contains(kosi[0].vozlisce));
  const izbrani = vKorenu[Number(parametri.get("k")) || 0] ?? vKorenu[0] ?? zadetki[0];

  let prvaOznaka = null;
  for (let i = zadetki.length - 1; i >= 0; i--) {
    const kosi = zadetki[i];
    for (let j = kosi.length - 1; j >= 0; j--) {
      const { vozlisce, od, do: d } = kosi[j];
      if (d < vozlisce.data.length) vozlisce.splitText(d);
      const sredina = od > 0 ? vozlisce.splitText(od) : vozlisce;
      const mark = document.createElement("mark");
      mark.className = "iskanje-oznaka";
      if (kosi === izbrani) {
        mark.classList.add("iskanje-oznaka--izbrana");
        prvaOznaka = mark;
      }
      sredina.replaceWith(mark);
      mark.append(sredina);
    }
  }
  prvaOznaka?.scrollIntoView({ block: "center" });
}

// ============================================================
// 8. KAZALO STRANI — lepljivo kazalo poglavij in podpoglavij na
//    straneh z razlago snovi (desni rob; na ozkem zaslonu gumb)
// ============================================================
const KAZALO_SPLOSNI = /^(razlaga|tipi nalog( v tem sklopu)?)$/i;
const KAZALO_IZPUSTI = /^(naslednje|prejšnje) poglavje$/i;

function naslovBesedilo(h) {
  // Brez oznak (PZ, VR …) in brez formul, ki jih MathJax še ni izrisal.
  const kopija = h.cloneNode(true);
  kopija.querySelectorAll("[class^='badge'], [class*=' badge'], script").forEach((el) => el.remove());
  return kopija.textContent.replace(/\s+/g, " ").trim();
}

function sidroZa(h, predpona, zasedena) {
  if (h.id) return h.id;
  const osnova =
    predpona +
    "-" +
    (zlozi(naslovBesedilo(h)).replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "").slice(0, 48) || "razdelek");
  let id = osnova;
  for (let i = 2; zasedena.has(id) || document.getElementById(id); i++) id = `${osnova}-${i}`;
  zasedena.add(id);
  h.id = id;
  return id;
}

// Zgradi drevo: [{ naslov, sidro, el, otroci: [{ naslov, sidro, el, otroci }] }]
function drevoKazala(view) {
  const zasedena = new Set();
  const poglavja = [];
  const h2ji = [...view.querySelectorAll("h2")].filter(
    (h) => !h.closest("nav, .kazalo") && !KAZALO_IZPUSTI.test(naslovBesedilo(h))
  );

  const formule = view.querySelector(".matura-formule > h3");
  if (formule && (!h2ji.length || formule.compareDocumentPosition(h2ji[0]) & Node.DOCUMENT_POSITION_FOLLOWING)) {
    poglavja.push({ naslov: naslovBesedilo(formule), sidro: sidroZa(formule, "uvod", zasedena), el: formule, otroci: [] });
  }

  h2ji.forEach((h2, i) => {
    const okvir = h2.closest("section, .sklop, .subsection") ?? h2.parentElement;
    const cilj = okvir.id ? okvir : h2;
    const sidro = cilj.id || sidroZa(h2, "razdelek", zasedena);
    const naslednji = h2ji[i + 1];
    const otroci = [];
    let starsh3 = null; // zadnji h3, ki je v kazalu (h4 pod njim gredo en nivo nižje)
    for (const h of okvir.querySelectorAll("h3, h4")) {
      if (h.closest("nav, .kazalo, .tip-primeri, .resitev, details, .pesem--os")) continue;
      if (!(h2.compareDocumentPosition(h) & Node.DOCUMENT_POSITION_FOLLOWING)) continue;
      if (naslednji && !(naslednji.compareDocumentPosition(h) & Node.DOCUMENT_POSITION_PRECEDING)) break;
      const naslov = naslovBesedilo(h);
      if (!naslov) continue;
      if (h.tagName === "H3") {
        if (/^razlaga$/i.test(naslov)) {
          starsh3 = null; // h4 pod »Razlaga« so podpoglavja
          continue;
        }
        const tip = KAZALO_SPLOSNI.test(naslov);
        starsh3 = { naslov: tip ? "Tipi nalog" : naslov, sidro: sidroZa(h, sidro, zasedena), el: h, otroci: [] };
        otroci.push(starsh3);
      } else if (starsh3) {
        starsh3.otroci.push({ naslov, sidro: sidroZa(h, sidro, zasedena), el: h, otroci: [] });
      } else {
        otroci.push({ naslov, sidro: sidroZa(h, sidro, zasedena), el: h, otroci: [] });
      }
    }
    poglavja.push({ naslov: naslovBesedilo(h2), sidro, el: cilj, otroci });
  });
  return poglavja;
}

// Drevo preberemo, preden MathJax izriše formule, da naslovi v kazalu
// obdržijo LaTeX, ki ga MathJax nato izriše še v kazalu.
function pripraviKazaloStrani() {
  if (!/\/snov\/[^/]+\/[^/]+_razlaga\.html$/.test(location.pathname)) return null;
  const view = document.querySelector(".view");
  if (!view?.parentElement) return null;
  const poglavja = drevoKazala(view);
  return poglavja.length >= 2 ? poglavja : null;
}

function initKazaloStrani(poglavja) {
  const vsebnik = document.querySelector(".view")?.parentElement;
  if (!poglavja || !vsebnik) return;

  const aside = document.createElement("aside");
  aside.className = "stran-kazalo";
  aside.id = "stranKazalo";
  aside.setAttribute("aria-label", "Kazalo strani");

  const glava = document.createElement("div");
  glava.className = "stran-kazalo-glava";
  const naslov = document.createElement("a");
  naslov.href = "#";
  naslov.className = "stran-kazalo-naslov";
  naslov.textContent = "Na tej strani";
  naslov.addEventListener("click", (e) => {
    e.preventDefault();
    history.replaceState(null, "", location.pathname + location.search);
    window.scrollTo({ top: 0 });
    zapriPredal();
  });
  const zapri = document.createElement("button");
  zapri.type = "button";
  zapri.className = "stran-kazalo-zapri";
  zapri.setAttribute("aria-label", "Zapri kazalo");
  zapri.textContent = "×";
  glava.append(naslov, zapri);

  const povezave = new Map(); // sidro → <a>
  const elementi = []; // [el, sidro, poglavje-li] v vrstnem redu na strani

  function seznam(vozlisca, nivo, poglavjeLi) {
    const ol = document.createElement("ol");
    ol.className = `stran-kazalo-nivo${nivo}`;
    for (const v of vozlisca) {
      const li = document.createElement("li");
      const a = document.createElement("a");
      a.href = `#${v.sidro}`;
      a.textContent = v.naslov;
      povezave.set(v.sidro, a);
      const pli = poglavjeLi ?? li;
      elementi.push([v.el, v.sidro, pli]);
      if (nivo === 1 && v.otroci.length) {
        const vrstica = document.createElement("div");
        vrstica.className = "stran-kazalo-vrstica";
        const gumb = document.createElement("button");
        gumb.type = "button";
        gumb.className = "stran-kazalo-razsiri";
        gumb.setAttribute("aria-expanded", "false");
        gumb.setAttribute("aria-label", `Pokaži podpoglavja: ${v.naslov}`);
        gumb.innerHTML =
          '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="9 18 15 12 9 6"></polyline></svg>';
        gumb.addEventListener("click", () => {
          const odprt = !li.classList.contains("odprto");
          li.classList.toggle("odprto", odprt);
          gumb.setAttribute("aria-expanded", String(odprt));
        });
        vrstica.append(a, gumb);
        li.append(vrstica, seznam(v.otroci, 2, li));
      } else {
        li.append(a);
        if (v.otroci.length) li.append(seznam(v.otroci, nivo + 1, pli));
      }
      ol.append(li);
    }
    return ol;
  }

  const drevo = seznam(poglavja, 1, null);
  aside.append(glava, drevo);
  vsebnik.classList.add("view-container--kazalo");
  vsebnik.append(aside);

  // Gumb za ozke zaslone: kazalo se odpre kot predal z desne
  const odpri = document.createElement("button");
  odpri.type = "button";
  odpri.className = "stran-kazalo-odpri";
  odpri.setAttribute("aria-controls", "stranKazalo");
  odpri.setAttribute("aria-expanded", "false");
  odpri.innerHTML =
    '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><line x1="8" y1="6" x2="21" y2="6"></line><line x1="8" y1="12" x2="21" y2="12"></line><line x1="8" y1="18" x2="21" y2="18"></line><line x1="3" y1="6" x2="3.01" y2="6"></line><line x1="3" y1="12" x2="3.01" y2="12"></line><line x1="3" y1="18" x2="3.01" y2="18"></line></svg><span>Kazalo</span>';
  document.body.append(odpri);

  function zapriPredal() {
    aside.classList.remove("predal-odprt");
    odpri.setAttribute("aria-expanded", "false");
  }
  odpri.addEventListener("click", () => {
    const odprt = aside.classList.toggle("predal-odprt");
    odpri.setAttribute("aria-expanded", String(odprt));
    if (odprt) povezave.get(aktivno)?.scrollIntoView({ block: "center" });
  });
  zapri.addEventListener("click", zapriPredal);
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") zapriPredal();
  });
  document.addEventListener("click", (e) => {
    if (aside.classList.contains("predal-odprt") && !aside.contains(e.target) && !odpri.contains(e.target)) zapriPredal();
  });
  drevo.addEventListener("click", (e) => {
    if (e.target.closest("a")) zapriPredal();
  });

  // Aktivni razdelek: zadnji naslov, ki je že nad tretjino zaslona
  let aktivno = null;
  let odprtoSamodejno = null;
  function osvezi() {
    const meja = window.innerHeight / 3;
    let trenutni = elementi[0];
    for (const e of elementi) {
      if (e[0].getBoundingClientRect().top <= meja) trenutni = e;
      else break;
    }
    if (!trenutni || trenutni[1] === aktivno) return;
    povezave.get(aktivno)?.classList.remove("aktivno");
    povezave.get(aktivno)?.removeAttribute("aria-current");
    aktivno = trenutni[1];
    const a = povezave.get(aktivno);
    a.classList.add("aktivno");
    a.setAttribute("aria-current", "location");

    drevo.querySelectorAll(".trenutno").forEach((li) => li.classList.remove("trenutno"));
    const li = trenutni[2];
    li.classList.add("trenutno");
    if (odprtoSamodejno && odprtoSamodejno !== li && odprtoSamodejno.dataset.rocno !== "1") {
      odprtoSamodejno.classList.remove("odprto");
      odprtoSamodejno.querySelector(".stran-kazalo-razsiri")?.setAttribute("aria-expanded", "false");
    }
    if (li.querySelector(".stran-kazalo-razsiri") && !li.classList.contains("odprto")) {
      li.classList.add("odprto");
      li.querySelector(".stran-kazalo-razsiri").setAttribute("aria-expanded", "true");
      odprtoSamodejno = li;
    }

    // Aktivna povezava naj ostane vidna v kazalu (brez premikanja strani)
    const okvir = aside.getBoundingClientRect();
    const r = a.getBoundingClientRect();
    if (r.top < okvir.top + 40 || r.bottom > okvir.bottom - 16) {
      aside.scrollTop += r.top - okvir.top - okvir.height / 3;
    }
  }
  drevo.addEventListener("click", (e) => {
    const gumb = e.target.closest(".stran-kazalo-razsiri");
    if (gumb) gumb.closest("li").dataset.rocno = gumb.closest("li").classList.contains("odprto") ? "1" : "";
  });

  let caka = false;
  window.addEventListener(
    "scroll",
    () => {
      if (caka) return;
      caka = true;
      requestAnimationFrame(() => {
        caka = false;
        osvezi();
      });
    },
    { passive: true }
  );
  window.addEventListener("resize", osvezi, { passive: true });
  osvezi();

  // Formule v naslovih (\( … \)) izriše MathJax še v kazalu.
  if (drevo.textContent.includes("\\(")) {
    poMathJaxu().then(() => window.MathJax?.typesetPromise?.([drevo]).catch(() => {}));
  }
}

// ============================================================
// STRAN Z RAZLAGO: PLONK LISTEK NA TABLI IN KVADRATKI POD NJO
// ============================================================
// Na strani z razlago (/views/<predmet>/snov/<slug>/<slug>_razlaga.html):
// - plonk listek (<slug>_plonk.html, ustvari tools/plonk/plonk.mjs) je samolepilni listek
//   na tabli, enak kot »Plonk listki« na strani predmeta (polica.js, tabla.css .tabla-listek);
// - pod tablo so kvadratki: Naloge za vajo, Matura (prave pole RIC, matura/po_snovi),
//   Testna matura (vadbene pole, matura/vaja/po_snovi) in Sprotno učenje. Kvadratek z nalogami
//   se pokaže le, če snov naloge ima. Sprotno učenje: naročnik vidi napredek (izriše ga
//   branje.js), prijavljen brez naročnine povabilo k naročnini, gost povabilo k prijavi.
async function initPloscice() {
  const m = location.pathname.match(/^(\/views\/([^/]+)\/snov\/([^/]+)\/\3)_razlaga\.html$/);
  const glava = document.querySelector(".view .page-header");
  if (!m || !glava) return;
  const [, osnova, predmet, slug] = m;
  const stevilo = (url) =>
    fetch(url)
      .then((r) => (r.ok ? r.json() : {}))
      .then((d) => d[slug] ?? 0)
      .catch(() => 0);
  const [vaje, uradna, vadbena, plonk, uporabnik] = await Promise.all([
    stevilo(`/api/naloge/stevilo?predmet=${encodeURIComponent(predmet)}`),
    stevilo(`/api/matura/stevilo?predmet=${encodeURIComponent(predmet)}&vrsta=uradna`),
    stevilo(`/api/matura/stevilo?predmet=${encodeURIComponent(predmet)}&vrsta=vadbena`),
    piflarPlonk().then((s) => s.has(`${osnova}_plonk.html`)),
    piflarJaz(),
  ]);
  const naslov = glava.querySelector("h1")?.textContent.trim() ?? "";
  const tabla = document.documentElement.dataset.videz === "tabla";

  // Plonk listek: na tabli samolepilni listek, v osnovnem videzu kvadratek
  if (plonk && tabla) {
    const a = document.createElement("a");
    a.className = "tabla-listek tabla-listek--snov";
    a.href = `${osnova}_plonk.html`;
    a.setAttribute("aria-label", `Plonk listek: ${naslov || "vsa snov"} na enem listu A4`);
    a.innerHTML = "<strong>Plonk listek</strong><span>Vsa snov na enem listu A4</span><em>Odpri →</em>";
    glava.classList.add("ima-listek");
    glava.appendChild(a);
  }

  const ploscice = document.createElement("nav");
  ploscice.className = "snov-ploscice";
  ploscice.setAttribute("aria-label", "Vaja in napredek");
  const dodaj = ({ vrsta, href, st, ime, kratko, opis, ikona }) => {
    const a = document.createElement("a");
    a.className = `snov-ploscica snov-ploscica--${vrsta}`;
    a.href = href;
    a.innerHTML = `<span class="snov-ploscica-ikona" aria-hidden="true">${ikona}</span><span class="snov-ploscica-puscica" aria-hidden="true">→</span>`;
    if (st !== undefined) {
      const b = document.createElement("span");
      b.className = "snov-ploscica-st";
      b.textContent = st;
      a.append(b);
    }
    const i = document.createElement("strong");
    i.className = "snov-ploscica-ime";
    i.innerHTML = `<span class="snov-ploscica-dolgo"></span><span class="snov-ploscica-kratko" aria-hidden="true"></span>`;
    i.firstChild.textContent = ime;
    i.lastChild.textContent = kratko ?? ime;
    const o = document.createElement("small");
    o.className = "snov-ploscica-opis";
    o.textContent = opis;
    a.append(i, o);
    ploscice.append(a);
    return a;
  };
  if (vaje)
    dodaj({
      vrsta: "vaje",
      href: `${osnova}_naloge.html`,
      st: vaje,
      ime: "Naloge za vajo",
      kratko: "Vaje",
      opis: "od lahkih do zelo težkih",
      ikona: "✎",
    });
  if (uradna)
    dodaj({
      vrsta: "matura",
      href: `/views/${predmet}/matura/po_snovi/naloge.html?poglavje=${encodeURIComponent(slug)}`,
      st: uradna,
      ime: "Matura",
      opis: "naloge iz preteklih pol",
      ikona: "M",
    });
  if (vadbena)
    dodaj({
      vrsta: "testna",
      href: `/views/${predmet}/matura/vaja/po_snovi/naloge.html?poglavje=${encodeURIComponent(slug)}`,
      st: vadbena,
      ime: "Testna matura",
      kratko: "Testna",
      opis: "naloge na vadbenih polah",
      ikona: "T",
    });
  if (plonk && !tabla)
    dodaj({ vrsta: "plonk", href: `${osnova}_plonk.html`, ime: "Plonk listek", kratko: "Plonk", opis: "vsa snov na listu A4", ikona: "✦" });

  // Sprotno učenje
  const narocnik = uporabnik && veljavenPaket(uporabnik);
  const napredek = dodaj({
    vrsta: narocnik ? "napredek" : "povabilo",
    href: narocnik ? "/priprava.html" : uporabnik ? "/narocnina.html" : `/prijava.html`,
    ime: "Sprotno učenje",
    kratko: "Napredek",
    opis: narocnik
      ? "predelaj razlago"
      : uporabnik
        ? "Z naročnino spremljaš, koliko snovi si že predelal(a)."
        : "Prijavi se in spremljaj, koliko snovi si že predelal(a).",
    ikona: "📈",
  });
  if (!narocnik) {
    const g = document.createElement("span");
    g.className = "snov-ploscica-gumb";
    g.textContent = uporabnik ? "Naroči se →" : "Prijava →";
    napredek.append(g);
  }
  if (!ploscice.children.length) return;
  glava.after(ploscice);
  // branje.js izriše napredek v kvadratek, ko ga najde
  document.dispatchEvent(new CustomEvent("piflar-ploscice", { detail: { narocnik: !!narocnik } }));
}

// ============================================================
// ČASOVNI TRAKOVI (components/casovni-trak.js), samo na straneh z .ct
// ============================================================
function initCasovniTrak() {
  if (!document.querySelector(".ct")) return;
  const s = document.createElement("script");
  s.src = "/components/casovni-trak.js";
  s.defer = true;
  document.body.appendChild(s);
}

// ============================================================
// PESMI Z RAZČLEMBO (components/pesem.js), samo na straneh s .pesem--os
// ============================================================
function initPesmi() {
  if (!document.querySelector(".pesem--os") || document.querySelector('script[src="/components/pesem.js"]')) return;
  const s = document.createElement("script");
  s.src = "/components/pesem.js";
  s.defer = true;
  document.body.appendChild(s);
}

// ============================================================
// TEDENSKA PRIPRAVA: merjenje predelane razlage (components/branje.js)
// ============================================================
function initBranje() {
  if (!/^\/views\/[^/]+\/snov\/([^/]+)\/\1_razlaga\.html$/.test(location.pathname)) return;
  // za »Nadaljuj, kjer si ostal(a)« na naslovnici (components/domov.js)
  try {
    const naslov = document.querySelector(".view h1")?.textContent.replace(/\s+/g, " ").trim();
    const predmet = document.querySelector(".view .page-eyebrow")?.textContent.split("·")[0].trim();
    if (naslov) localStorage.setItem("ucilnica-zadnja-snov", JSON.stringify({ url: location.pathname, naslov, predmet }));
  } catch {
    /* zasebno okno */
  }
  const s = document.createElement("script");
  s.src = "/components/branje.js";
  s.defer = true;
  document.body.appendChild(s);
}

// ============================================================
// STIKALO SPLOŠNA / POKLICNA MATURA
// Stikala (.matura-stikalo) so v meniju, v glavi in na naslovnici. Izbira se
// zapiše v <html data-matura> in localStorage; CSS skrije vsebino druge mature
// ([data-matura-del]). Na vseh drugih straneh preklop odpre naslovnico izbrane mature.
// ============================================================
const MATURA_KLJUC = "ucilnica-matura";
const jeNaslovnica = () => location.pathname === "/" || location.pathname === "/index.html";

function nastaviMaturo(matura) {
  document.documentElement.dataset.matura = matura;
  try {
    localStorage.setItem(MATURA_KLJUC, matura);
  } catch {
    /* zasebno okno */
  }
  document.querySelectorAll(".matura-stikalo [data-izberi]").forEach((b) => {
    const izbran = b.dataset.izberi === matura;
    b.setAttribute("aria-checked", String(izbran));
    b.tabIndex = izbran ? 0 : -1;
  });
  window.dispatchEvent(new CustomEvent("ucilnica:matura", { detail: matura }));
}

function initMaturaStikalo() {
  nastaviMaturo(document.documentElement.dataset.matura === "poklicna" ? "poklicna" : "splosna");
  document.addEventListener("click", (e) => {
    const b = e.target.closest(".matura-stikalo [data-izberi]");
    if (!b) return;
    const matura = b.dataset.izberi;
    if (matura === document.documentElement.dataset.matura) return;
    nastaviMaturo(matura);
    // Na naslovnici se vsebina zamenja na mestu; z vseh drugih strani (predmet,
    // iskanje, profil …) gremo na naslovnico izbrane mature.
    if (!jeNaslovnica()) location.href = "/";
  });
  // puščici levo/desno premakneta izbiro (radio skupina)
  document.addEventListener("keydown", (e) => {
    const b = e.target.closest?.(".matura-stikalo [data-izberi]");
    if (!b || !["ArrowLeft", "ArrowRight"].includes(e.key)) return;
    e.preventDefault();
    const drugi = b.parentElement.querySelector(`[data-izberi]:not([data-izberi="${b.dataset.izberi}"])`);
    drugi?.focus();
    drugi?.click();
  });
}

// ============================================================
// PODATKI IZ PROFILA NA STRANI
// - vrsta šole izbere maturo: srednja strokovna → poklicna, gimnazija → splošna
//   (ob vsakem obisku strani, tj. novi seji brskalnika, in ko se vrsta šole v profilu
//   spremeni; vmes lahko uporabnik maturo prosto preklaplja s stikalom). Če vrsta
//   šole ni znana (neznano), velja zadnja izbira stikala.
// - izbrani predmeti se pokažejo na vrhu naslovnice (razdelek Moji predmeti).
//   Seznam se hrani tudi v brskalniku, da se razdelek izriše takoj, preden
//   polica.js iz kart naredi knjige (glej konec datoteke).
// ============================================================
const MOJI_PREDMETI_KLJUC = "ucilnica-moji-predmeti";
const MATURA_PROFIL_KLJUC = "ucilnica-matura-profil";
// sessionStorage: vrsta šole, za katero je bila matura v tej seji že nastavljena
const MATURA_SEJA_KLJUC = "ucilnica-matura-seja";

function preberiShranjeno(kljuc) {
  try {
    return localStorage.getItem(kljuc);
  } catch {
    return null;
  }
}
function zapisiShranjeno(kljuc, vrednost) {
  try {
    if (vrednost === null) localStorage.removeItem(kljuc);
    else localStorage.setItem(kljuc, vrednost);
  } catch {
    /* zasebno okno */
  }
}

function shranjeniPredmeti() {
  try {
    const p = JSON.parse(preberiShranjeno(MOJI_PREDMETI_KLJUC) || "[]");
    return Array.isArray(p) ? p.filter((x) => typeof x === "string") : [];
  } catch {
    return [];
  }
}

function uskladiZUporabnikom(u) {
  // izbrani predmeti
  const predmeti = u?.predmeti ?? [];
  if (JSON.stringify(predmeti) !== JSON.stringify(shranjeniPredmeti())) {
    zapisiShranjeno(MOJI_PREDMETI_KLJUC, predmeti.length ? JSON.stringify(predmeti) : null);
    if (jeNaslovnica()) izrisiMojePredmete(predmeti, true);
  }
  if (!u) {
    zapisiShranjeno(MATURA_PROFIL_KLJUC, null);
    return;
  }

  // vrsta šole → matura (tema.js jo nastavi že pred izrisom, če vrsto šole pozna)
  const tip = u.tipSole || "neznano";
  zapisiShranjeno(MATURA_PROFIL_KLJUC, tip);
  if (tip !== "gimnazija" && tip !== "srednja_strokovna") return;
  let seja = null;
  try {
    seja = sessionStorage.getItem(MATURA_SEJA_KLJUC);
    sessionStorage.setItem(MATURA_SEJA_KLJUC, tip);
  } catch {
    /* zasebno okno */
  }
  if (seja === tip) return;
  const matura = tip === "srednja_strokovna" ? "poklicna" : "splosna";
  // na strani predmeta matura sledi strani; izbira velja od naslednje splošne strani naprej
  if (/^\/views\//.test(location.pathname)) zapisiShranjeno(MATURA_KLJUC, matura);
  else nastaviMaturo(matura);
}

// Karte predmetov z naslovnice (slug → karta), prebrane pred polico
let predlogeKart = null;
function preberiPredlogeKart() {
  if (predlogeKart) return predlogeKart;
  predlogeKart = new Map();
  for (const a of document.querySelectorAll("#predmeti a.chapter-card")) {
    const m = a.getAttribute("href")?.match(/^\/views\/([a-z_]+)\/\1\.html$/);
    if (m) predlogeKart.set(m[1], a.cloneNode(true));
  }
  return predlogeKart;
}

function izrisiMojePredmete(predmeti, poPolici = false) {
  const karte = preberiPredlogeKart();
  document.getElementById("mojiPredmeti")?.remove();
  const izbrani = predmeti.filter((p) => karte.has(p));
  if (!izbrani.length) return;
  const vsiPredmeti = document.getElementById("predmeti");
  if (!vsiPredmeti) return;

  const odsek = document.createElement("section");
  odsek.className = "section moji-predmeti";
  odsek.id = "mojiPredmeti";
  odsek.setAttribute("aria-labelledby", "mojiPredmetiNaslov");
  const notranji = document.createElement("div");
  notranji.className = "section-inner";
  const glava = document.createElement("div");
  glava.className = "section-head";
  const h2 = document.createElement("h2");
  h2.id = "mojiPredmetiNaslov";
  h2.textContent = "Moji predmeti";
  const opis = document.createElement("p");
  const uredi = document.createElement("a");
  uredi.href = "/profil.html#predmeti";
  uredi.textContent = "Uredi izbiro";
  opis.append("Predmeti, ki si jih izbral(a) v profilu. ", uredi);
  glava.append(h2, opis);
  notranji.append(glava);

  for (const matura of ["splosna", "poklicna"]) {
    const del = document.createElement("div");
    del.dataset.maturaDel = matura;
    const moji = izbrani.filter((p) => p.startsWith("poklicna_") === (matura === "poklicna"));
    if (moji.length) {
      const seznam = document.createElement("div");
      seznam.className = "chapters";
      seznam.append(...moji.map((p) => karte.get(p).cloneNode(true)));
      del.append(seznam);
    } else {
      const prazno = document.createElement("p");
      prazno.className = "moji-predmeti-prazno";
      prazno.append(
        `Za ${matura === "poklicna" ? "poklicno" : "splošno"} maturo še nisi izbral(a) predmetov. `,
        Object.assign(document.createElement("a"), { href: "/profil.html#predmeti", textContent: "Izberi jih v profilu." })
      );
      del.append(prazno);
    }
    notranji.append(del);
  }
  odsek.append(notranji);
  vsiPredmeti.before(odsek);
  // videz »Tabla in polica«: polica je že postavljena, zato knjige za ta razdelek dodamo posebej
  if (poPolici) window.piflarPolica?.naslovnica(odsek);
}

// ============================================================
// PRIKAZ GESLA — gumb z očesom v vsakem polju za geslo (prijava,
// registracija, potrditev e-naslova, sprememba gesla, izbris računa)
// ============================================================
const IKONA_OKO =
  '<svg class="geslo-oko-odprto" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"></path><circle cx="12" cy="12" r="3"></circle></svg>' +
  '<svg class="geslo-oko-zaprto" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M17.9 17.9A10.4 10.4 0 0 1 12 19c-6.4 0-10-7-10-7a18.5 18.5 0 0 1 5.1-5.9"></path><path d="M9.9 5.2A9.4 9.4 0 0 1 12 5c6.4 0 10 7 10 7a18.6 18.6 0 0 1-2.2 3.2"></path><path d="M14.1 14.1a3 3 0 1 1-4.2-4.2"></path><line x1="2" y1="2" x2="22" y2="22"></line></svg>';

function initPrikazGesla(koren = document) {
  for (const vnos of koren.querySelectorAll('input[type="password"]')) {
    if (vnos.closest(".geslo-ovoj")) continue;
    const ovoj = document.createElement("span");
    ovoj.className = "geslo-ovoj";
    vnos.replaceWith(ovoj);
    const gumb = document.createElement("button");
    gumb.type = "button";
    gumb.className = "geslo-oko";
    gumb.innerHTML = IKONA_OKO;
    const nastavi = (viden) => {
      vnos.type = viden ? "text" : "password";
      gumb.setAttribute("aria-pressed", String(viden));
      gumb.setAttribute("aria-label", viden ? "Skrij geslo" : "Pokaži geslo");
      gumb.title = viden ? "Skrij geslo" : "Pokaži geslo";
    };
    nastavi(false);
    // klik ne sme vzeti fokusa polju (na telefonu bi se tipkovnica skrila)
    gumb.addEventListener("mousedown", (e) => e.preventDefault());
    gumb.addEventListener("click", () => nastavi(vnos.type === "password"));
    // po ponastavitvi obrazca (npr. uspešna sprememba gesla) je geslo spet skrito
    vnos.form?.addEventListener("reset", () => nastavi(false));
    ovoj.append(vnos, gumb);
  }
}

// ============================================================
// OBISK: strežniku sporoči, da je stran res prikazana (za štetje obiskovalcev na admin strani).
// Roboti JavaScripta navadno ne izvedejo, avtomatizirani brskalniki (navigator.webdriver) se ne štejejo.
// Pošlje se samo pot strani in od kod je obiskovalec prišel (brez piškotkov).
// ============================================================
function sporociObisk() {
  if (navigator.webdriver) return;
  const poslji = () => {
    const telo = JSON.stringify({ pot: location.pathname, vir: document.referrer || "" });
    const blob = new Blob([telo], { type: "application/json" });
    if (!navigator.sendBeacon?.("/api/obisk", blob))
      fetch("/api/obisk", { method: "POST", headers: { "Content-Type": "application/json" }, body: telo, keepalive: true }).catch(() => {});
  };
  // Stran, ki jo brskalnik naloži vnaprej ali v ozadju, se šteje šele, ko jo obiskovalec res odpre
  if (document.visibilityState === "visible") poslji();
  else {
    const ob = () => {
      if (document.visibilityState !== "visible") return;
      document.removeEventListener("visibilitychange", ob);
      poslji();
    };
    document.addEventListener("visibilitychange", ob);
  }
}

// ============================================================
// OGLASI — components/oglasi.js (strežnik pove, ali naj se pokažejo; plačniki jih ne vidijo)
// ============================================================
function naloziOglase() {
  const s = document.createElement("script");
  s.src = "/components/oglasi.js";
  s.async = true;
  document.body.appendChild(s);
}

// ============================================================
// ČAS NA STRANI: koliko časa je obiskovalec res na strani (za admin stran).
// Šteje se samo, ko je zavihek viden in je obiskovalec v zadnjih 5 minutah premaknil miško,
// pritisnil tipko ali se pomaknil po strani (stran, odprta čez noč, se ne šteje).
// Nabran čas se pošlje vsako minuto in ob zaprtju ali skritju zavihka (samo število sekund).
// ============================================================
function merjenjeCasa() {
  if (navigator.webdriver) return;
  const NEDEJAVEN_MS = 5 * 60 * 1000;
  const TIK_MS = 5000;
  let dejavnost = Date.now();
  let tik = Date.now();
  let vidna = document.visibilityState === "visible";
  let nabrano = 0; // ms

  const zabelezi = () => {
    const zdaj = Date.now();
    // med dvema tikoma največ 2 tika (spanje računalnika ali zamrznjen zavihek se ne šteje)
    if (vidna && zdaj - dejavnost < NEDEJAVEN_MS) nabrano += Math.min(zdaj - tik, 2 * TIK_MS);
    tik = zdaj;
  };
  const poslji = () => {
    zabelezi();
    const sekunde = Math.round(nabrano / 1000);
    if (sekunde < 1) return;
    nabrano -= sekunde * 1000;
    const telo = JSON.stringify({ sekunde });
    const blob = new Blob([telo], { type: "application/json" });
    if (!navigator.sendBeacon?.("/api/obisk/cas", blob))
      fetch("/api/obisk/cas", { method: "POST", headers: { "Content-Type": "application/json" }, body: telo, keepalive: true }).catch(() => {});
  };

  const aktiven = () => {
    dejavnost = Date.now();
  };
  for (const dogodek of ["pointerdown", "pointermove", "keydown", "scroll", "wheel", "touchstart"])
    addEventListener(dogodek, aktiven, { passive: true, capture: true });
  document.addEventListener("visibilitychange", () => {
    if (document.visibilityState === "visible") {
      tik = Date.now();
      dejavnost = Date.now();
      vidna = true;
    } else {
      poslji(); // šteje še čas do skritja
      vidna = false;
    }
  });
  addEventListener("pagehide", poslji);
  setInterval(zabelezi, TIK_MS);
  setInterval(poslji, 60 * 1000);
}

// ============================================================
// ZAGON
// ============================================================
async function init() {
  sporociObisk();
  merjenjeCasa();
  const kazalo = pripraviKazaloStrani();
  loadMathJax();
  lfPrilagodi();
  initPaziListki();
  initVidei();

  await Promise.all([
    loadComponent("header"),
    loadComponent("sidebar"),
    loadComponent("footer"),
  ]);

  initHeader();
  initSidebar();
  naloziOglase();
  initMaturaStikalo();
  initUporabnik();
  initTema();
  initPrikazGesla();
  initIskanje();
  initKazaloStrani(kazalo);
  initPloscice();
  initBranje();
  initCasovniTrak();
  initPesmi();
  oznaciIskanje();
}

// Naslovnica: Moji predmeti iz brskalnika takoj (skripta je na koncu <body>, karte že
// obstajajo), da jih polica.js, ki teče pred DOMContentLoaded, zloži na polico.
if (jeNaslovnica() && document.getElementById("predmeti")) {
  preberiPredlogeKart();
  izrisiMojePredmete(shranjeniPredmeti());
}

if (document.readyState === "loading") {
  document.addEventListener("DOMContentLoaded", init);
} else {
  init();
}
