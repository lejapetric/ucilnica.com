// public/components/branje.js
// Tedenska priprava: na strani z razlago meri, koliko je prijavljen dijak predelal posamezen sklop.
// Šteje čas, ko je zavihek odprt, dijak je v zadnji minuti premaknil miško, drsal ali tipkal in je
// sklop na sredini zaslona, ter čas predvajanega videa sklopa (preskakovanje ne šteje).
// Prirastke pošilja strežniku (/api/priprava/branje) vsakih 15 s in ob zapiranju strani.
// Strežnik odloči, kdaj je sklop predelan, in omeji prirastke na čas, ki je res minil.
// Naloži ga components.js samo na straneh /views/<predmet>/snov/<slug>/<slug>_razlaga.html.
(() => {
  const m = location.pathname.match(/^\/views\/([^/]+)\/snov\/([^/]+)\/\2_razlaga\.html$/);
  if (!m) return;
  const [, predmet, slug] = m;
  const POSILJAJ_MS = 15_000;
  const NEAKTIVEN_PO_MS = 60_000;

  let stanje = null; // zadnji odgovor strežnika
  const prirastki = new Map(); // id sklopa → { cas, video, trajanje }
  let zadnjaAktivnost = Date.now();
  let okvir, oznake = new Map();
  document.addEventListener("piflar-ploscice", () => izrisi());

  const sklopi = () => [...document.querySelectorAll(".view section.sklop[id]")];
  const prirastek = (id) => {
    if (!prirastki.has(id)) prirastki.set(id, { cas: 0, video: 0, trajanje: 0 });
    return prirastki.get(id);
  };

  function el(tag, className, text) {
    const e = document.createElement(tag);
    if (className) e.className = className;
    if (text !== undefined) e.textContent = text;
    return e;
  }

  // ---------------- merjenje ----------------
  function aktiven() {
    return document.visibilityState === "visible" && Date.now() - zadnjaAktivnost < NEAKTIVEN_PO_MS;
  }

  // Sklop, ki pokriva vodoravno črto pri 40 % višine zaslona
  function sklopNaZaslonu() {
    const crta = window.innerHeight * 0.4;
    return sklopi().find((s) => {
      const r = s.getBoundingClientRect();
      return r.top <= crta && r.bottom >= crta;
    });
  }

  function vsakoSekundo() {
    if (!stanje || !aktiven()) return;
    const s = sklopNaZaslonu();
    if (!s || !stanje.sklopi.some((x) => x.id === s.id)) return;
    prirastek(s.id).cas += 1;
    osveziOznako(s.id);
  }

  function spremljajVideo(video) {
    const sklop = video.closest("section.sklop[id]");
    if (!sklop) return;
    let zadnji = video.currentTime;
    video.addEventListener("seeking", () => (zadnji = video.currentTime));
    video.addEventListener("play", () => (zadnji = video.currentTime));
    video.addEventListener("timeupdate", () => {
      const d = video.currentTime - zadnji;
      zadnji = video.currentTime;
      if (video.paused || !(d > 0) || d > 2.5 || !stanje) return; // skok (preskakovanje) ne šteje
      const p = prirastek(sklop.id);
      p.video += d;
      if (Number.isFinite(video.duration)) p.trajanje = Math.max(p.trajanje, video.duration);
      zadnjaAktivnost = Date.now(); // gledanje videa je aktivnost
      osveziOznako(sklop.id);
    });
  }

  // ---------------- strežnik ----------------
  async function poslji(zapiranje = false) {
    if (!stanje || !prirastki.size) return;
    const sklopiPorocila = [...prirastki].map(([id, p]) => ({ id, cas: p.cas, video: Math.round(p.video * 10) / 10, trajanje: Math.round(p.trajanje) }));
    prirastki.clear();
    try {
      const res = await fetch("/api/priprava/branje", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ predmet, slug, sklopi: sklopiPorocila }),
        keepalive: zapiranje,
      });
      if (res.ok && !zapiranje) {
        stanje = await res.json();
        izrisi();
      }
    } catch {
      /* brez povezave: prirastki se izgubijo, kar je bolje kot dvojno štetje */
    }
  }

  // ---------------- prikaz ----------------
  function delez(s) {
    const p = prirastki.get(s.id);
    const cas = s.cas + (p?.cas ?? 0);
    const trajanje = Math.max(s.trajanje, p?.trajanje ?? 0);
    const gledano = s.gledano + (p?.video ?? 0);
    const izVidea = s.video && trajanje >= 10 ? gledano / (0.8 * trajanje) : 0;
    return Math.min(1, Math.max(cas / s.minCas, izVidea));
  }

  function osveziOznako(id) {
    const s = stanje?.sklopi.find((x) => x.id === id);
    const o = oznake.get(id);
    if (!s || !o) return;
    const d = s.predelan ? 1 : delez(s);
    o.hidden = d === 0;
    o.classList.toggle("branje-oznaka--predelano", s.predelan);
    o.textContent = s.predelan ? "✓ Predelano" : d >= 1 ? "✓ Predelano (shranjujem …)" : `Predelano ${Math.floor(d * 100)} %`;
  }

  // Napredek se izriše v kvadratek »Sprotno učenje« pod tablo (components.js, initPloscice),
  // ki ga dobijo samo naročniki; oznake »Predelano« ob sklopih vidi vsak prijavljen dijak.
  function izrisi() {
    if (!stanje?.skupaj) return;
    if (!oznake.size) {
      for (const s of sklopi()) {
        if (!stanje.sklopi.some((x) => x.id === s.id)) continue;
        const o = el("span", "branje-oznaka");
        o.hidden = true;
        (s.querySelector(".sklop-header") ?? s).append(o);
        oznake.set(s.id, o);
      }
    }
    for (const id of oznake.keys()) osveziOznako(id);
    okvir ??= document.querySelector(".snov-ploscica--napredek");
    if (!okvir) return; // kvadratka še ni (ali dijak nima naročnine)
    const { predelani, potrebno, skupaj, predelano } = stanje;
    okvir.classList.toggle("snov-ploscica--predelano", predelano);
    okvir.title =
      `Za predelano razlago potrebuješ ${potrebno} od ${skupaj} sklopov. Sklop šteje, ko ga v miru prebereš ` +
      "(stran je odprta in sklop je na zaslonu) ali pogledaš vsaj 80 % njegovega videa.";
    let obroc = okvir.querySelector(".snov-ploscica-obroc");
    if (!obroc) {
      obroc = el("span", "snov-ploscica-obroc");
      obroc.setAttribute("role", "progressbar");
      obroc.setAttribute("aria-valuemin", "0");
      obroc.setAttribute("aria-label", "Predelani sklopi");
      obroc.innerHTML =
        '<svg viewBox="0 0 36 36" aria-hidden="true"><circle cx="18" cy="18" r="15"></circle><circle class="polnilo" cx="18" cy="18" r="15" pathLength="100"></circle></svg><b></b>';
      okvir.querySelector(".snov-ploscica-ime").before(obroc);
    }
    obroc.setAttribute("aria-valuemax", String(potrebno));
    obroc.setAttribute("aria-valuenow", String(Math.min(predelani, potrebno)));
    obroc.querySelector(".polnilo").style.strokeDasharray = `${Math.min(100, (predelani / potrebno) * 100)} 100`;
    obroc.querySelector("b").textContent = `${predelani}/${skupaj}`;
    okvir.querySelector(".snov-ploscica-opis").textContent = predelano ? "✓ razlaga je predelana" : `predelanih sklopov`;
  }

  // ---------------- zagon ----------------
  async function zagon() {
    if (!(await window.piflarJaz?.())) return; // gost: nič ne merimo
    let res;
    try {
      res = await fetch(`/api/priprava/branje?predmet=${encodeURIComponent(predmet)}&slug=${encodeURIComponent(slug)}`);
    } catch {
      return;
    }
    if (!res.ok) return; // gost ali snov brez razlage: nič ne merimo
    stanje = await res.json();
    izrisi();

    for (const dogodek of ["scroll", "wheel", "mousemove", "keydown", "pointerdown", "touchstart"])
      window.addEventListener(dogodek, () => (zadnjaAktivnost = Date.now()), { passive: true });
    document.querySelectorAll(".view section.sklop video").forEach(spremljajVideo);
    // videi z YouTuba se ustvarijo šele ob kliku (components.js, napolniVideo)
    document.addEventListener("piflar-video", (e) => spremljajVideo(e.detail));
    setInterval(vsakoSekundo, 1000);
    setInterval(() => poslji(), POSILJAJ_MS);
    document.addEventListener("visibilitychange", () => {
      if (document.visibilityState === "hidden") poslji(true);
    });
    window.addEventListener("pagehide", () => poslji(true));
  }

  zagon();
})();
