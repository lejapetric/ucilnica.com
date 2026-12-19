// public/components/admin.js
// Admin stran (admin.html): statistika obiskov in uporabnikov, seznam uporabnikov, urejanje,
// blokiranje, odjava z vseh naprav, izbris in dnevnik sprememb.
// Vsa besedila uporabnikov gredo v textContent (nikoli v innerHTML).
(() => {
  const $ = (id) => document.getElementById(id);
  const napaka = $("adminNapaka");

  // el("td", { className: "x" }, "besedilo", drugElement)
  function el(oznaka, lastnosti = {}, ...otroci) {
    const e = document.createElement(oznaka);
    for (const [k, v] of Object.entries(lastnosti)) {
      if (k === "dataset") Object.assign(e.dataset, v);
      else if (k in e) e[k] = v;
      else e.setAttribute(k, v);
    }
    for (const o of otroci.flat()) if (o !== null && o !== undefined && o !== false) e.append(o);
    return e;
  }

  async function api(metoda, pot, telo) {
    const res = await fetch("/api/admin" + pot, {
      method: metoda,
      headers: telo ? { "Content-Type": "application/json" } : {},
      body: telo ? JSON.stringify(telo) : undefined,
    }).catch(() => null);
    if (!res) throw new Error("Ni povezave s strežnikom.");
    if (res.status === 401) {
      location.replace(`/prijava.html?naprej=${encodeURIComponent(location.pathname)}`);
      throw new Error("Prijavi se.");
    }
    if (res.status === 204) return null;
    const podatki = await res.json().catch(() => ({}));
    if (!res.ok) throw Object.assign(new Error(podatki.message || "Napaka."), { status: res.status, podatki });
    return podatki;
  }

  const stevilo = (n) => Number(n ?? 0).toLocaleString("sl-SI");
  // Trajanje iz sekund: "45 s", "12 min", "3 h 5 min", "2 d 4 h"
  function trajanje(sekunde) {
    const s = Math.max(0, Math.round(Number(sekunde) || 0));
    if (s < 60) return s ? `${s} s` : "0 min";
    const min = Math.floor(s / 60);
    if (min < 60) return `${min} min`;
    const ur = Math.floor(min / 60);
    if (ur < 48) return `${ur} h${min % 60 ? ` ${min % 60} min` : ""}`;
    return `${stevilo(Math.floor(ur / 24))} d${ur % 24 ? ` ${ur % 24} h` : ""}`;
  }
  const povprecje = (sekunde, n) => (n ? trajanje(sekunde / n) : "—");
  const datum = (d) => (d ? new Date(d).toLocaleDateString("sl-SI") : "—");
  const kratekDan = (d) => {
    const [, m, dd] = d.split("-");
    return `${Number(dd)}. ${Number(m)}.`;
  };
  function relativno(d) {
    if (!d) return "nikoli";
    const min = Math.round((Date.now() - new Date(d)) / 60000);
    if (min < 15) return "pravkar";
    if (min < 60) return `pred ${min} min`;
    const ur = Math.round(min / 60);
    if (ur < 24) return `pred ${ur} h`;
    const dni = Math.round(ur / 24);
    if (dni < 30) return dni === 1 ? "včeraj" : `pred ${dni} dnevi`;
    return datum(d);
  }
  const NAZIVI_PAKETOV = { brezplacno: "Brezplačno", osnovni: "Osnovni", premium: "Premium" };
  // uporabniško ime; starejši računi brez njega: ime in priimek
  const prikaznoIme = (u) => u.uporabniskoIme || [u.ime, u.priimek].filter(Boolean).join(" ") || "—";
  const NAZIVI_SOL = { gimnazija: "Gimnazija", srednja_strokovna: "Srednja strokovna" };
  const NAZIVI_AKCIJ = { uredi: "Urejanje", blokiraj: "Blokiranje", odblokiraj: "Odblokiranje", odjavi: "Odjava z naprav", izbrisi: "Izbris" };
  const paketVelja = (u) => u.paket !== "brezplacno" && (!u.paketVelja || new Date(u.paketVelja) >= new Date());

  function oznake(u) {
    const sez = [];
    if (u.admin) sez.push(["Admin", "admin"]);
    if (u.blokiran) sez.push(["Blokiran", "blokiran"]);
    if (!u.emailPotrjen) sez.push(["Nepotrjen", "nepotrjen"]);
    if (paketVelja(u)) sez.push([NAZIVI_PAKETOV[u.paket], "paket"]);
    if (!sez.length) sez.push(["Aktiven", "ok"]);
    return sez.map(([besedilo, vrsta]) => el("span", { className: `admin-oznaka admin-oznaka--${vrsta}` }, besedilo));
  }

  // Država po slovensko ("SI" → "Slovenija")
  const imenaDrzav = (() => {
    try {
      return new Intl.DisplayNames(["sl"], { type: "region" });
    } catch {
      return null;
    }
  })();
  const drzava = (k) => (k ? (imenaDrzav?.of(k) ?? k) : "");
  const lokacijaBesedilo = (z) => [z.mesto, drzava(z.drzava)].filter(Boolean).join(", ") || "neznano";
  const NAPRAVE = { racunalnik: "računalnik", telefon: "telefon", tablica: "tablica" };
  const napravaBesedilo = (z) => [z.brskalnik, z.sistem, NAPRAVE[z.naprava]].filter((x) => x && x !== "drugo").join(" · ") || "—";
  const casBesedilo = (d) => new Date(d).toLocaleString("sl-SI", { day: "numeric", month: "numeric", hour: "2-digit", minute: "2-digit" });
  const NAZIVI_DOGODKOV = { ogled: "Ogled", prijava: "Prijava", registracija: "Registracija" };

  // ============================================================
  // STATISTIKA
  // ============================================================
  function ploscica(naslov, vrednost, opis) {
    return el("div", { className: "admin-ploscica" },
      el("span", { className: "admin-ploscica-naslov" }, naslov),
      el("strong", { className: "admin-ploscica-vrednost" }, vrednost),
      opis ? el("span", { className: "admin-ploscica-opis" }, opis) : null);
  }

  function izrisiStatistiko(s) {
    const u = s.uporabniki;
    $("statDan").textContent = datum(s.danes.dan);
    $("ploscice").replaceChildren(
      ploscica("Obiskovalci danes", stevilo(s.danes.obiskovalci), `${stevilo(s.danes.ogledi)} odprtih strani`),
      ploscica("Roboti danes", stevilo(s.danes.roboti), "brez JavaScripta, niso šteti med obiskovalce"),
      ploscica("Prijavljeni danes", stevilo(u.aktivniDanes), `${stevilo(s.danes.registracije)} novih registracij`),
      ploscica("Obiskovalci, 7 dni", stevilo(s.zadnjih7.obiskovalci), `${stevilo(s.zadnjih7.ogledi)} odprtih strani`),
      ploscica("Čas na strani danes", trajanje(s.cas.danes),
        `vsi skupaj · ${trajanje(s.danes.casPrijavljeni)} prijavljeni · povprečno ${povprecje(s.cas.danes, s.danes.obiskovalci)} na obiskovalca`),
      ploscica("Čas na strani, 7 dni", trajanje(s.cas.zadnjih7), `30 dni: ${trajanje(s.cas.zadnjih30)}`),
      ploscica("Čas na strani skupaj", trajanje(s.cas.skupaj),
        `${trajanje(s.cas.skupajPrijavljeni)} prijavljeni${s.cas.od ? ` · merjeno od ${datum(s.cas.od)}` : ""}`),
      ploscica("Vsi uporabniki", stevilo(u.skupaj), `${stevilo(u.potrjeni)} potrjenih, ${stevilo(u.nepotrjeni)} nepotrjenih`),
      ploscica("Aktivni uporabniki", stevilo(u.aktivni7), `v 7 dneh · ${stevilo(u.aktivni30)} v 30 dneh`),
      ploscica("Novi uporabniki", stevilo(u.novi7), `v 7 dneh · ${stevilo(u.novi30)} v 30 dneh`),
      ploscica("Plačan paket", stevilo(u.osnovni + u.premium), `${stevilo(u.osnovni)} osnovni, ${stevilo(u.premium)} premium`),
      ploscica("Blokirani", stevilo(u.blokirani))
    );
    izrisiGraf(s.poDnevih);
  }

  // Stolpčni graf obiskovalcev po dnevih (en niz, zato brez legende); podrobnosti v namigu in tabeli
  function izrisiGraf(dnevi) {
    const graf = $("graf");
    const najvec = Math.max(1, ...dnevi.map((d) => d.obiskovalci));
    const korak = najvec <= 5 ? 1 : Math.ceil(najvec / 4 / 5) * 5;
    const vrh = Math.max(najvec, korak * Math.ceil(najvec / korak));
    const mreza = el("div", { className: "admin-graf-mreza", "aria-hidden": "true" });
    for (let v = vrh; v >= 0; v -= korak)
      mreza.append(el("div", { className: "admin-graf-crta", style: `bottom:${(v / vrh) * 100}%` }, el("span", {}, stevilo(v))));
    const stolpci = el("div", { className: "admin-graf-stolpci" });
    dnevi.forEach((d, i) => {
      const opis = `${datum(d.dan)}: ${stevilo(d.obiskovalci)} obiskovalcev (${stevilo(d.prijavljeni)} prijavljenih), ${stevilo(d.ogledi)} odprtih strani, ${trajanje(d.cas)} na strani, ${stevilo(d.registracije)} registracij`;
      stolpci.append(
        el("div", { className: "admin-graf-stolpec", tabIndex: 0, title: opis, "aria-label": opis },
          el("div", { className: "admin-graf-vrednost", style: `height:${(d.obiskovalci / vrh) * 100}%` }),
          el("span", { className: "admin-graf-dan" }, i % 5 === dnevi.length % 5 || i === dnevi.length - 1 ? kratekDan(d.dan) : ""))
      );
    });
    graf.setAttribute("aria-label", `Obiskovalci po dnevih, največ ${stevilo(najvec)} na dan`);
    graf.replaceChildren(mreza, stolpci);

    $("grafTabela").replaceChildren(
      el("thead", {}, el("tr", {}, ["Dan", "Obiskovalci", "Prijavljeni", "Odprte strani", "Čas na strani", "Registracije"].map((t) => el("th", {}, t)))),
      el("tbody", {}, [...dnevi].reverse().map((d) =>
        el("tr", {}, el("td", {}, datum(d.dan)), el("td", {}, stevilo(d.obiskovalci)), el("td", {}, stevilo(d.prijavljeni)), el("td", {}, stevilo(d.ogledi)), el("td", {}, trajanje(d.cas)), el("td", {}, stevilo(d.registracije)))))
    );
  }


  // ============================================================
  // OD KOD SO OBISKOVALCI (povzetek)
  // ============================================================
  function seznamIzvora(naslov, vrstice, besedilo) {
    return el("div", { className: "admin-izvor-stolpec" },
      el("h3", {}, naslov),
      vrstice?.length
        ? el("ol", {}, vrstice.map((v) =>
            el("li", {}, el("span", { className: "admin-izvor-ime" }, besedilo(v.kljuc)),
              el("span", { className: "admin-izvor-st", title: `${stevilo(v.obiskovalci)} obiskovalcev, ${stevilo(v.ogledi)} ogledov` }, stevilo(v.obiskovalci)))))
        : el("p", { className: "admin-prazno" }, "Še ni podatkov."));
  }

  async function naloziIzvor() {
    const dni = document.querySelector('input[name="obdobje"]:checked')?.value ?? "1";
    const p = await api("GET", `/ogledi/povzetek?dni=${dni}`);
    $("izvor").replaceChildren(
      seznamIzvora("Prišli iz", p.viri, (k) => k || "neposredno (vpisan naslov, zaznamek)"),
      seznamIzvora("Mesta", p.mesta, (k) => {
        const [mesto, d] = String(k).split("|");
        return [mesto, drzava(d)].filter(Boolean).join(", ") || "neznano";
      }),
      seznamIzvora("Države", p.drzave, (k) => drzava(k) || "neznano"),
      seznamIzvora("Strani", p.strani, (k) => k || "—"),
      seznamIzvora("Naprave", p.naprave, (k) => NAPRAVE[k] ?? k ?? "—"),
      seznamIzvora("Brskalniki", p.brskalniki, (k) => k || "—"),
      seznamIzvora("IP z največ obiskovalci", p.ip, (k) => k || "—")
    );
  }
  document.querySelectorAll('input[name="obdobje"]').forEach((r) => r.addEventListener("change", () => naloziIzvor().catch(prikaziNapako)));

  // ============================================================
  // DNEVNIK OBISKOV
  // ============================================================
  const obiskiFilter = $("obiskiFilter");
  const obiskiStanje = { stran: 1, strani: 1, uporabnik: "", obiskovalec: "", opis: "" };

  async function naloziObiske() {
    const q = new URLSearchParams({
      dogodek: obiskiFilter.dogodek.value,
      kdo: obiskiFilter.kdo.value,
      ip: obiskiFilter.ip.value.trim(),
      uporabnik: obiskiStanje.uporabnik,
      obiskovalec: obiskiStanje.obiskovalec,
      stran: obiskiStanje.stran,
    });
    const d = await api("GET", `/ogledi?${q}`);
    obiskiStanje.strani = d.strani;
    $("obiskiSkupaj").textContent = `(${stevilo(d.skupaj)}${obiskiStanje.opis ? `, ${obiskiStanje.opis}` : ""})`;
    $("obiskiStran").textContent = `Stran ${d.stran} od ${d.strani}`;
    $("obiskiPrejsnja").disabled = d.stran <= 1;
    $("obiskiNaslednja").disabled = d.stran >= d.strani;
    $("obiskiPonastavi").hidden = !(obiskiStanje.uporabnik || obiskiStanje.obiskovalec || obiskiFilter.ip.value.trim());
    $("obiski").replaceChildren(
      ...(d.zapisi.length
        ? d.zapisi.map((z) => {
            const kdo = z.oseba
              ? el("button", { type: "button", className: "admin-povezava", dataset: { uporabnik: z.oseba.id, opis: z.oseba.ime } }, z.oseba.ime || z.oseba.email)
              : el("button", { type: "button", className: "admin-povezava admin-povezava--tiho", dataset: { obiskovalec: z.obiskovalec ?? "", opis: "en gost" }, title: "Obiski tega gosta danes" }, `gost ${String(z.obiskovalec ?? "").slice(2, 7)}`);
            const kaj = z.dogodek === "ogled"
              ? el("span", { className: "admin-pot", title: z.pot ?? "" }, z.pot ?? "—")
              : el("span", { className: `admin-oznaka admin-oznaka--${z.dogodek === "prijava" ? "paket" : "ok"}` }, NAZIVI_DOGODKOV[z.dogodek]);
            return el("tr", {},
              el("td", { className: "admin-cas" }, casBesedilo(z.cas)),
              el("td", {}, kdo),
              el("td", {}, kaj),
              el("td", {}, lokacijaBesedilo(z)),
              el("td", {}, napravaBesedilo(z)),
              el("td", { className: "admin-email", title: z.vir ?? "" }, z.vir ?? (z.dogodek === "ogled" ? "neposredno" : "")),
              el("td", {}, z.ip ? el("button", { type: "button", className: "admin-povezava admin-povezava--tiho", dataset: { ip: z.ip } }, z.ip) : "—"));
          })
        : [el("tr", {}, el("td", { colSpan: 7, className: "admin-prazno" }, "Ni obiskov."))])
    );
  }

  const ponovnoObiske = () => {
    obiskiStanje.stran = 1;
    naloziObiske().catch(prikaziNapako);
  };
  let zakasnitevObiskov;
  obiskiFilter.addEventListener("input", () => {
    clearTimeout(zakasnitevObiskov);
    zakasnitevObiskov = setTimeout(ponovnoObiske, 300);
  });
  obiskiFilter.addEventListener("submit", (e) => e.preventDefault());
  $("obiskiPrejsnja").addEventListener("click", () => {
    obiskiStanje.stran = Math.max(1, obiskiStanje.stran - 1);
    naloziObiske().catch(prikaziNapako);
  });
  $("obiskiNaslednja").addEventListener("click", () => {
    obiskiStanje.stran = Math.min(obiskiStanje.strani, obiskiStanje.stran + 1);
    naloziObiske().catch(prikaziNapako);
  });
  function filtrirajObiske({ uporabnik = "", obiskovalec = "", ip = "", opis = "" }) {
    Object.assign(obiskiStanje, { uporabnik, obiskovalec, opis });
    obiskiFilter.ip.value = ip;
    ponovnoObiske();
    $("obiskiNaslov").scrollIntoView({ behavior: "smooth", block: "start" });
  }
  $("obiski").addEventListener("click", (e) => {
    const b = e.target.closest("button");
    if (!b) return;
    if (b.dataset.ip) filtrirajObiske({ ip: b.dataset.ip });
    else if (b.dataset.uporabnik) filtrirajObiske({ uporabnik: b.dataset.uporabnik, opis: b.dataset.opis });
    else if (b.dataset.obiskovalec) filtrirajObiske({ obiskovalec: b.dataset.obiskovalec, opis: b.dataset.opis });
  });
  $("obiskiPonastavi").addEventListener("click", () => filtrirajObiske({}));

  // ============================================================
  // SEZNAM UPORABNIKOV
  // ============================================================
  const iskanje = $("iskanje");
  let stran = 1;
  let strani = 1;

  async function naloziUporabnike() {
    const q = new URLSearchParams({ q: iskanje.q.value.trim(), filter: iskanje.filter.value, razvrsti: iskanje.razvrsti.value, stran });
    const s = await api("GET", `/uporabniki?${q}`);
    strani = s.strani;
    $("uporabnikiSkupaj").textContent = `(${stevilo(s.skupaj)})`;
    $("stran").textContent = `Stran ${s.stran} od ${s.strani}`;
    $("prejsnja").disabled = s.stran <= 1;
    $("naslednja").disabled = s.stran >= s.strani;
    $("uporabniki").replaceChildren(
      ...(s.uporabniki.length
        ? s.uporabniki.map((u) => {
            const ime = prikaznoIme(u);
            const vrstica = el("tr", { tabIndex: 0, dataset: { id: u._id } },
              el("td", {}, el("strong", {}, ime)),
              el("td", { className: "admin-email" }, u.email),
              el("td", {}, [NAZIVI_SOL[u.tipSole], u.letnik && `${u.letnik}. l.`].filter(Boolean).join(", ") || "—"),
              el("td", {}, paketVelja(u) ? NAZIVI_PAKETOV[u.paket] : "—"),
              el("td", {}, relativno(u.zadnjiObisk)),
              el("td", {}, trajanje(u.casNaStrani)),
              el("td", {}, datum(u.createdAt)),
              el("td", {}, el("span", { className: "admin-oznake-vrstica" }, oznake(u))));
            return vrstica;
          })
        : [el("tr", {}, el("td", { colSpan: 8, className: "admin-prazno" }, "Ni uporabnikov, ki bi ustrezali iskanju."))])
    );
  }

  let zakasnitev;
  iskanje.addEventListener("input", () => {
    clearTimeout(zakasnitev);
    zakasnitev = setTimeout(() => {
      stran = 1;
      naloziUporabnike().catch(prikaziNapako);
    }, 250);
  });
  iskanje.addEventListener("submit", (e) => e.preventDefault());
  $("prejsnja").addEventListener("click", () => {
    stran = Math.max(1, stran - 1);
    naloziUporabnike().catch(prikaziNapako);
  });
  $("naslednja").addEventListener("click", () => {
    stran = Math.min(strani, stran + 1);
    naloziUporabnike().catch(prikaziNapako);
  });
  const odpriIzVrstice = (e) => {
    const tr = e.target.closest("tr[data-id]");
    if (tr) odpriUporabnika(tr.dataset.id).catch(prikaziNapako);
  };
  $("uporabniki").addEventListener("click", odpriIzVrstice);
  $("uporabniki").addEventListener("keydown", (e) => {
    if (e.key === "Enter" || e.key === " ") {
      e.preventDefault();
      odpriIzVrstice(e);
    }
  });

  // ============================================================
  // PODROBNOSTI, UREJANJE IN DOSTOP
  // ============================================================
  const okno = $("adminOkno");
  const form = $("urejanje");
  let izbran = null;

  const sporoci = (id, besedilo, uspeh = false) => {
    $(id).textContent = besedilo;
    $(id).classList.toggle("uspeh", uspeh);
  };

  function izpolniOkno(u) {
    izbran = u;
    $("oknoNaslov").textContent = prikaznoIme(u);
    $("oknoEmail").textContent = u.email;
    $("oknoOznake").replaceChildren(...oznake(u).map((o) => el("li", {}, o)));
    const dej = u.dejavnost ?? {};
    const vrstice = [
      ["Registracija", datum(u.createdAt)],
      ["Zadnji obisk", relativno(u.zadnjiObisk)],
      ["Dni z obiskom (30 dni)", stevilo(dej.dniObiska30)],
      ["Odprte strani (30 dni)", stevilo(dej.ogledi30)],
      ["Čas na strani danes", trajanje(dej.casDanes)],
      ["Čas na strani (30 dni)", trajanje(dej.cas30)],
      ["Čas na strani skupaj", trajanje(dej.casSkupaj)],
      ["Naloge (rešene / vse)", `${stevilo(dej.resene)} / ${stevilo(dej.naloge)}`],
      ["Ustna vprašanja", stevilo(dej.ustni)],
      ["Stripe", u.stripe ? "ima kupca" : "—"],
    ];
    if (u.blokiran) vrstice.push(["Blokiran", `${datum(u.blokiranOb)}${u.blokiranRazlog ? `: ${u.blokiranRazlog}` : ""}`]);
    $("oknoDejavnost").replaceChildren(...vrstice.flatMap(([k, v]) => [el("dt", {}, k), el("dd", {}, v)]));
    if (u.prijave) {
      $("oknoPrijave").hidden = false;
      $("oknoPrijaveSeznam").replaceChildren(
        ...(u.prijave.length
          ? u.prijave.map((p) =>
              el("li", {},
                el("strong", {}, casBesedilo(p.cas)),
                ` ${p.dogodek === "registracija" ? "(potrditev registracije) " : ""}· ${lokacijaBesedilo(p)} · ${napravaBesedilo(p)} · ${p.ip ?? ""}`))
          : [el("li", {}, "V zadnjih 30 dneh se ni prijavil(a).")])
      );
    }

    const r = u.podatkiZaRacun;
    $("oknoPlacila").hidden = !r && !u.placila?.length;
    $("oknoPlacnik").textContent = r
      ? [r.ime, r.podjetje, r.davcna && `davčna ${r.davcna}`, r.email, `${r.ulica}, ${r.posta} ${r.kraj}, ${r.drzava}`,
         r.soglasjeOb && `soglasje ${datum(r.soglasjeOb)}`].filter(Boolean).join(" · ")
      : "Podatkov za račun še ni vpisal(a).";
    $("oknoPlacilaSeznam").replaceChildren(
      ...(u.placila ?? []).map((p) =>
        el("li", {},
          el("strong", {}, datum(p.datum)),
          ` ${NAZIVI_PAKETOV[p.paket] ?? p.paket} (${p.obdobje}) · `,
          new Intl.NumberFormat("sl-SI", { style: "currency", currency: (p.valuta || "eur").toUpperCase() }).format(p.znesek ?? 0),
          ...(p.racun?.startsWith("https://") ? [" · ", el("a", { href: p.racun, target: "_blank", rel: "noopener" }, "račun")] : [])))
    );

    for (const k of ["uporabniskoIme", "sola", "tipSole", "letnik", "letoMature", "ravenMatematike", "paket"])
      form[k].value = u[k] ?? (k === "tipSole" ? "neznano" : k === "paket" ? "brezplacno" : "");
    form.paketVelja.value = u.paketVelja ? new Date(u.paketVelja).toISOString().slice(0, 10) : "";
    $("potrdiEmail").hidden = u.emailPotrjen;

    const zasciten = u.admin || u._id === jaz?._id;
    $("zasciten").hidden = !zasciten;
    $("blokiranje").hidden = zasciten && !u.blokiran;
    $("izbris").hidden = zasciten;
    $("blokiraj").hidden = u.blokiran || zasciten;
    $("odjavi").hidden = zasciten;
    $("razlog").closest("label").hidden = u.blokiran || zasciten;
    $("odblokiraj").hidden = !u.blokiran;
  }

  async function odpriUporabnika(id) {
    const u = await api("GET", `/uporabniki/${encodeURIComponent(id)}`);
    for (const id of ["urejanjeSporocilo", "dostopSporocilo", "izbrisSporocilo"]) sporoci(id, "");
    $("razlog").value = "";
    $("izbris").reset();
    izpolniOkno(u);
    if (!okno.open) okno.showModal();
  }

  const osvezi = async () => {
    await Promise.all([naloziUporabnike(), naloziDnevnik()]).catch(prikaziNapako);
  };

  $("oknoObiski").addEventListener("click", () => {
    okno.close();
    filtrirajObiske({ uporabnik: izbran._id, opis: prikaznoIme(izbran) });
  });

  okno.addEventListener("click", (e) => {
    if (e.target === okno || e.target.closest("[data-zapri]")) okno.close();
  });

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const telo = {};
    for (const k of ["uporabniskoIme", "sola", "tipSole", "letnik", "letoMature", "ravenMatematike", "paket", "paketVelja"])
      telo[k] = form[k].value.trim();
    try {
      const u = await api("PATCH", `/uporabniki/${izbran._id}`, telo);
      izpolniOkno({ ...izbran, ...u });
      sporoci("urejanjeSporocilo", "Shranjeno.", true);
      osvezi();
    } catch (err) {
      sporoci("urejanjeSporocilo", err.message);
    }
  });

  $("potrdiEmail").addEventListener("click", async () => {
    try {
      const u = await api("PATCH", `/uporabniki/${izbran._id}`, { emailPotrjen: true });
      izpolniOkno({ ...izbran, ...u });
      sporoci("urejanjeSporocilo", "E-naslov je potrjen.", true);
      osvezi();
    } catch (err) {
      sporoci("urejanjeSporocilo", err.message);
    }
  });

  async function dostop(akcija, telo, sporocilo) {
    try {
      const odg = await api("POST", `/uporabniki/${izbran._id}/${akcija}`, telo);
      if (odg?._id) izpolniOkno({ ...izbran, ...odg });
      sporoci("dostopSporocilo", sporocilo, true);
      osvezi();
    } catch (err) {
      sporoci("dostopSporocilo", err.message);
    }
  }
  $("blokiraj").addEventListener("click", () =>
    dostop("blokiraj", { razlog: $("razlog").value }, "Uporabnik je blokiran in odjavljen z vseh naprav."));
  $("odblokiraj").addEventListener("click", () => dostop("odblokiraj", {}, "Uporabnik je odblokiran."));
  $("odjavi").addEventListener("click", () => dostop("odjavi", {}, "Uporabnik je odjavljen z vseh naprav."));

  $("izbris").addEventListener("submit", async (e) => {
    e.preventDefault();
    const email = e.target.email.value.trim();
    const izbrisi = (kljubPaketu) => api("DELETE", `/uporabniki/${izbran._id}`, { email, kljubPaketu });
    try {
      try {
        await izbrisi(false);
      } catch (err) {
        if (!err.podatki?.paket || !$("izbrisSporocilo").dataset.paket) throw err;
        await izbrisi(true);
      }
      okno.close();
      osvezi();
      naloziStatistiko();
    } catch (err) {
      // Plačan paket: prvi klik opozori, drugi klik izbriše
      if (err.podatki?.paket) $("izbrisSporocilo").dataset.paket = "1";
      sporoci("izbrisSporocilo", err.podatki?.paket ? `${err.message} Klikni še enkrat za izbris.` : err.message);
    }
  });
  okno.addEventListener("close", () => delete $("izbrisSporocilo").dataset.paket);

  // ============================================================
  // DNEVNIK
  // ============================================================
  async function naloziDnevnik() {
    const d = await api("GET", "/dnevnik");
    $("dnevnik").replaceChildren(
      ...(d.zapisi.length
        ? d.zapisi.map((z) =>
            el("tr", {},
              el("td", {}, new Date(z.cas).toLocaleString("sl-SI", { dateStyle: "short", timeStyle: "short" })),
              el("td", { className: "admin-email" }, z.admin),
              el("td", {}, NAZIVI_AKCIJ[z.akcija] ?? z.akcija),
              el("td", { className: "admin-email" }, z.email ?? "—"),
              el("td", {}, z.podrobnosti || "")))
        : [el("tr", {}, el("td", { colSpan: 5, className: "admin-prazno" }, "Še ni sprememb."))])
    );
  }

  // ============================================================
  // ZAGON
  // ============================================================
  function prikaziNapako(err) {
    napaka.textContent = err.status === 404 ? "Ta stran ne obstaja ali nimaš dostopa." : err.message;
  }

  const naloziStatistiko = () => api("GET", "/statistika").then(izrisiStatistiko).catch(prikaziNapako);

  let jaz = null;
  (async () => {
    try {
      const [s, j] = await Promise.all([api("GET", "/statistika"), fetch("/api/jaz").then((r) => (r.ok ? r.json() : null))]);
      jaz = j;
      izrisiStatistiko(s);
      $("admin").hidden = false;
      // Povezava na testiranje strani in pol (samo razvojna različica)
      api("GET", "/testiranje/omogoceno").then((t) => ($("povezavaTestiranje").hidden = !t?.omogoceno)).catch(() => {});
      await Promise.all([naloziUporabnike(), naloziDnevnik(), naloziIzvor(), naloziObiske()]);
    } catch (err) {
      prikaziNapako(err);
    }
  })();
})();
