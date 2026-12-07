// public/components/narocnina.js
const PAKETI = { brezplacno: "Brezplačni", osnovni: "Osnovni", premium: "Premium" };
const PRIPONE = { mesecno: "/ mesec", letno: "/ leto", solsko: "za 10 mesecev" };
const OBDOBJA = { mesecno: "mesečna naročnina", letno: "letna naročnina", solsko: "enkratno plačilo za 10 mesecev" };

const obvestilo = document.getElementById("obvestilo");
let cenik = null;
let obdobje = "mesecno";
let izbranPaket = null;
let prijavljen = false;
const obrazec = document.getElementById("podatkiZaRacun");

function pokaziObvestilo(besedilo, napaka = false) {
  obvestilo.textContent = besedilo;
  obvestilo.classList.toggle("napaka", napaka);
  obvestilo.hidden = false;
}

const formatCena = ({ znesek, valuta }) =>
  new Intl.NumberFormat("sl-SI", { style: "currency", currency: valuta.toUpperCase() }).format(znesek);

function izrisi() {
  // Obdobja brez nastavljene cene skrijemo (npr. če letne naročnine ni v Stripe)
  if (cenik) {
    const imaCeno = (o) => Object.values(cenik).some((p) => p?.[o]);
    document.querySelectorAll(".narocnina-obdobje").forEach((b) => (b.hidden = !imaCeno(b.dataset.obdobje)));
    if (!imaCeno(obdobje)) obdobje = Object.keys(PRIPONE).find(imaCeno) ?? obdobje;
  }
  document.querySelectorAll(".narocnina-obdobje").forEach((b) => {
    const izbran = b.dataset.obdobje === obdobje;
    b.classList.toggle("izbran", izbran);
    b.setAttribute("aria-checked", String(izbran));
  });
  document.querySelectorAll(".narocnina-paket").forEach((karta) => {
    const cena = cenik?.[karta.dataset.paket]?.[obdobje];
    karta.querySelector("[data-cena]").textContent = cena
      ? `${formatCena(cena)} ${PRIPONE[obdobje]}`
      : "—";
    karta.querySelector("[data-kupi]").disabled = !cena;
  });
}

// Izbira paketa odpre obrazec s podatki za račun; plačilo se začne šele po oddaji obrazca
function kupi(paket) {
  if (!prijavljen) {
    location.href = "/prijava.html?naprej=/narocnina.html";
    return;
  }
  izbranPaket = paket;
  const cena = cenik?.[paket]?.[obdobje];
  document.getElementById("izbranPaket").textContent =
    `${PAKETI[paket]}, ${OBDOBJA[obdobje]}${cena ? `: ${formatCena(cena)}` : ""}`;
  obrazec.hidden = false;
  obrazec.scrollIntoView({ behavior: "smooth", block: "start" });
  (obrazec.ime.value ? obrazec.ulica : obrazec.ime).focus({ preventScroll: true });
}

async function naPlacilo(e) {
  e.preventDefault();
  const napaka = document.getElementById("podatkiNapaka");
  napaka.textContent = "";
  const neveljavno = [...obrazec.elements].find((el) => el.willValidate && !el.checkValidity());
  if (neveljavno) {
    napaka.textContent = neveljavno.type === "checkbox" ? "Za nakup potrdi obe soglasji." : "Izpolni vsa obvezna polja.";
    neveljavno.focus();
    return;
  }
  const podatki = Object.fromEntries(
    ["ime", "email", "ulica", "posta", "kraj", "drzava", "podjetje", "davcna"].map((k) => [k, obrazec[k].value])
  );
  podatki.pogoji = obrazec.pogoji.checked;
  podatki.odstop = obrazec.odstop.checked;

  const gumb = obrazec.querySelector("[type=submit]");
  gumb.disabled = true;
  const res = await fetch("/api/placila/checkout", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ paket: izbranPaket, obdobje, podatki }),
  }).catch(() => null);
  if (res?.status === 401) {
    location.href = "/prijava.html?naprej=/narocnina.html";
    return;
  }
  const data = await res?.json().catch(() => null);
  if (res?.ok && data?.url) {
    location.href = data.url;
    return;
  }
  gumb.disabled = false;
  napaka.textContent = data?.message || "Plačila trenutno ni mogoče začeti.";
}

async function naloziPodatke() {
  const res = await fetch("/api/placila/podatki").catch(() => null);
  if (!res?.ok) return;
  const { podatki, drzave, placila } = await res.json();
  obrazec.drzava.replaceChildren(
    ...Object.entries(drzave).map(([k, ime]) => new Option(ime, k))
  );
  for (const [k, v] of Object.entries(podatki ?? {})) if (obrazec[k] && v) obrazec[k].value = v;
  if (podatki?.podjetje || podatki?.davcna) obrazec.querySelector(".narocnina-podjetje").open = true;

  if (placila?.length) {
    document.getElementById("mojaPlacilaSeznam").replaceChildren(
      ...placila.map((p) => {
        const li = document.createElement("li");
        li.textContent = `${new Date(p.datum).toLocaleDateString("sl-SI")} · ${PAKETI[p.paket] ?? p.paket}, ` +
          `${OBDOBJA[p.obdobje] ?? p.obdobje} · ${formatCena({ znesek: p.znesek, valuta: p.valuta || "eur" })}`;
        if (p.racun?.startsWith("https://")) {
          const a = Object.assign(document.createElement("a"), { href: p.racun, target: "_blank", rel: "noopener", textContent: "račun" });
          li.append(" · ", a);
        }
        return li;
      })
    );
    document.getElementById("mojaPlacila").hidden = false;
  }
}

async function init() {
  if (new URLSearchParams(location.search).has("uspeh"))
    pokaziObvestilo("Hvala! Plačilo je uspelo. Dostop se odklene v nekaj sekundah.");

  document.querySelectorAll(".narocnina-obdobje").forEach((b) =>
    b.addEventListener("click", () => {
      obdobje = b.dataset.obdobje;
      obrazec.hidden = true;
      izrisi();
    })
  );
  document.querySelectorAll(".narocnina-paket").forEach((karta) =>
    karta.querySelector("[data-kupi]").addEventListener("click", () => kupi(karta.dataset.paket))
  );
  obrazec.addEventListener("submit", naPlacilo);
  document.getElementById("podatkiNazaj").addEventListener("click", () => {
    obrazec.hidden = true;
    document.querySelector(".narocnina-paketi").scrollIntoView({ behavior: "smooth" });
  });
  document.getElementById("portal").addEventListener("click", async () => {
    const res = await fetch("/api/placila/portal", { method: "POST" }).catch(() => null);
    const data = await res?.json().catch(() => null);
    if (res?.ok) location.href = data.url;
    else pokaziObvestilo(data?.message || "Upravljanje naročnine trenutno ni na voljo.", true);
  });

  const [cenikRes, jazRes] = await Promise.all([
    fetch("/api/placila/cenik").catch(() => null),
    fetch("/api/jaz").catch(() => null),
  ]);
  if (cenikRes?.ok) cenik = await cenikRes.json();
  else if (!obvestilo.textContent) pokaziObvestilo("Plačila bodo kmalu na voljo.");

  if (jazRes?.ok) {
    prijavljen = true;
    naloziPodatke();
    const jaz = await jazRes.json();
    const velja = jaz.paketVelja && new Date(jaz.paketVelja) > new Date();
    if (jaz.paket !== "brezplacno" && velja) {
      document.getElementById("mojPaketBesedilo").textContent =
        `Tvoj paket: ${PAKETI[jaz.paket]}, velja do ${new Date(jaz.paketVelja).toLocaleDateString("sl-SI")}.`;
      document.getElementById("mojPaket").hidden = false;
    }
  }
  izrisi();
}

init();
