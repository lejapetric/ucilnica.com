// public/components/tema.js
// Naloži se v <head> pred izrisom: nastavi temo, videz predmeta in maturo na <html>,
// da stran ne utripne, in takoj začne nalagati glavo, meni in nogo.
// Stikala v glavi upravlja components.js.
(function () {
  var html = document.documentElement;
  var pot = location.pathname;

  function preberi(kljuc) {
    try {
      return localStorage.getItem(kljuc);
    } catch (e) {
      return null; // zasebno okno
    }
  }
  function shrani(kljuc, vrednost) {
    try {
      localStorage.setItem(kljuc, vrednost);
    } catch (e) {
      /* zasebno okno */
    }
  }

  // Glava, meni in noga: zahteve se začnejo že zdaj, vzporedno z branjem strani,
  // components.js pa jih le vstavi (prej so se začele šele po koncu strani).
  window.piflarKomponente = {};
  ["header", "sidebar", "footer"].forEach(function (ime) {
    window.piflarKomponente[ime] = fetch("/components/" + ime + ".html").then(function (res) {
      if (!res.ok) throw new Error("/components/" + ime + ".html → " + res.status);
      return res.text();
    });
    // napako obravnava components.js; tu le preprečimo opozorilo o neobravnavani napaki
    window.piflarKomponente[ime].catch(function () {});
  });

  // Temni ali svetli način: privzeto po nastavitvi sistema; drugo izbiro je mogoče
  // shraniti le v Nastavitvah (ključ piflar-tema-izbira). Stari ključ piflar-tema je
  // zapisovalo stikalo v glavi, ki ga ni več, zato ga pobrišemo (spet velja sistem).
  try {
    localStorage.removeItem("piflar-tema");
  } catch (e) {
    /* zasebno okno */
  }
  var tema = preberi("piflar-tema-izbira");
  if (tema !== "dark" && tema !== "light") {
    tema = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
  }
  html.dataset.theme = tema;

  // Videz po predmetih: na straneh pod /views/<predmet>/ doda slog predmeta
  // (style/predmeti/). Naslovnica in ostale splošne strani ostanejo osnovne.
  // document.write, da se slog naloži pred izrisom (brez utripa).
  function slogPredmeta(predmet) {
    html.dataset.predmet = predmet;
    document.write(
      '<link rel="stylesheet" href="/style/predmeti/osnova.css">' +
        '<link rel="stylesheet" href="/style/predmeti/' + predmet + '.css">'
    );
  }
  var m = pot.match(
    /^\/views\/(biologija|fizika|geografija|informatika|kemija|matematika|slovenscina|zgodovina|anglescina|nemscina|francoscina|italijanscina|spanscina|psihologija|sociologija|filozofija|ekonomija|glasba|umetnostna_zgodovina)\//
  );
  if (m) slogPredmeta(m[1]);
  // Statistika (za fakulteto, zaenkrat pod gimnazijo) si videz izposodi pri matematiki;
  // data-slug ohrani ime predmeta za polico (polica.js) in barvo/znak (PM_OSNOVA spodaj).
  if (/^\/views\/statistika\//.test(pot)) {
    html.dataset.slug = "statistika";
    slogPredmeta("matematika");
  }

  // Splošna ali poklicna matura: na straneh predmeta velja matura predmeta
  // (poklicna_<predmet>), drugje zadnja izbira (stikalo v meniju, glavi in na
  // naslovnici), privzeto splošna. Predmeti poklicne mature imajo videz
  // osnovnega predmeta (data-predmet), pot pa je /views/poklicna_<predmet>/
  // (data-slug).
  // Predmeti poklicne mature brez para na splošni maturi (strokovni predmeti) si videz
  // izposodijo pri sorodnem predmetu. Seznam zapiše tools/poklicna/strani.py.
  var PM_OSNOVA = {
    /* PM_OSNOVA */
    madzarscina: "slovenscina",
    avtomehatronika: "fizika",
    elektrotehnika: "fizika",
    farmacija: "kemija",
    frizerstvo: "kemija",
    gastronomija_turisticne: "geografija",
    gastronomija_turizem: "ekonomija",
    gospodarstvo: "ekonomija",
    graditev_objektov: "matematika",
    kmetijstvo: "biologija",
    kozmetika: "kemija",
    logistika: "geografija",
    medijska_tehnologija: "umetnostna_zgodovina",
    mehatronika: "fizika",
    naravovarstvo: "biologija",
    aranzerstvo: "umetnostna_zgodovina",
    racunalnistvo: "informatika",
    strojnistvo: "fizika",
    veterinarstvo: "biologija",
    predsolska_vzgoja: "psihologija",
    zasebno_varovanje: "sociologija",
    zdravstvena_nega: "biologija",
    zivilstvo: "kemija",
    /* /PM_OSNOVA */
  };
  PM_OSNOVA.statistika = "matematika"; // ni poklicni predmet; videz matematike
  window.piflarPmOsnova = PM_OSNOVA;
  var pm = pot.match(/^\/views\/poklicna_([a-z_]+)\//);
  var matura = null;
  if (pm) {
    matura = "poklicna";
    html.dataset.slug = "poklicna_" + pm[1];
    if (!html.dataset.predmet) slogPredmeta(PM_OSNOVA[pm[1]] || pm[1]);
  } else if (/^\/views\/[a-z_]+\//.test(pot)) {
    matura = "splosna";
  }
  if (matura) shrani("ucilnica-matura", matura);
  else {
    matura = preberi("ucilnica-matura");
    // Prijavljen uporabnik z znano vrsto šole: ob prvi strani obiska (seja brskalnika)
    // se odpre njegova matura; vmes jo lahko prosto preklaplja (components.js).
    var tip = preberi("ucilnica-matura-profil");
    var seja = null;
    try {
      seja = sessionStorage.getItem("ucilnica-matura-seja");
    } catch (e) {
      /* zasebno okno */
    }
    if (seja !== tip && (tip === "gimnazija" || tip === "srednja_strokovna"))
      matura = tip === "srednja_strokovna" ? "poklicna" : "splosna";
  }
  html.dataset.matura = matura === "poklicna" ? "poklicna" : "splosna";

  // Videz »Tabla in polica« (preizkus): privzeto vklopljen. Primerjava s
  // starim videzom: ?videz=osnovni (izbira se zapomni), nazaj z ?videz=tabla.
  var q = null;
  try {
    q = new URLSearchParams(location.search).get("videz");
  } catch (e) {
    /* star brskalnik */
  }
  if (q === "osnovni" || q === "tabla") shrani("piflar-videz", q);
  var videz = preberi("piflar-videz") === "osnovni" ? "osnovni" : "tabla";
  html.dataset.videz = videz;
  if (videz !== "tabla") return;
  document.write(
    '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700;800&family=Itim&family=Barlow+Condensed:wght@600;700;800&display=swap">' +
      '<link rel="stylesheet" href="/style/tabla.css">' +
      '<script src="/components/polica.js" defer></scr' + 'ipt>'
  );
})();

// Predogled novih videzov (začasno, dokler ne izberemo enega): /predogled/.
// ?videz=1 … 10 vklopi videz za ta zavihek, ?videz=0 ga izklopi.
// Brez parametra se stran izriše v sedanjem slogu.
(function () {
  var videz = null;
  try {
    var m = location.search.match(/[?&]videz=(\d+)/);
    if (m) {
      videz = m[1];
      if (videz === "0") sessionStorage.removeItem("piflar-videz");
      else sessionStorage.setItem("piflar-videz", videz);
    } else {
      videz = sessionStorage.getItem("piflar-videz");
    }
  } catch (e) {
    /* zasebno okno */
  }
  if (!videz || !/^([1-9]|10)$/.test(videz)) return;
  var html = document.documentElement;
  html.dataset.videz = videz;
  ["osnova", "videz-" + videz].forEach(function (ime) {
    var link = document.createElement("link");
    link.rel = "stylesheet";
    link.href = "/predogled/videzi/" + ime + ".css";
    document.head.appendChild(link);
  });
  if (window.top !== window) return; // v primerjalni strani brez značke
  document.addEventListener("DOMContentLoaded", function () {
    var a = document.createElement("a");
    a.className = "videz-znacka";
    a.href = location.pathname + "?videz=0";
    a.title = "Izklopi predogled in se vrni na sedanji videz";
    a.textContent = "Predogled videza " + videz + " · izklopi";
    document.body.appendChild(a);
  });
})();
