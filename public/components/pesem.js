/* Pesem z razčlembo (.pesem--os): pesem na sredini, razlaga 1. kitice desno,
   2. levo … poravnana s kitico; če se razlagi na isti strani prekrivata, se
   spodnja pomakne niže. Na ozkem zaslonu se razlaga odpre ob kliku na kitico. */
(function () {
  var RAZMIK = 28;      // med pesmijo in razlago (px)
  var NAJMANJ = 260;    // najmanjša širina razlage ob strani (px)

  function poveži(pesem) {
    var telo = pesem.querySelector(".pesem-telo");
    var kitice = Array.prototype.slice.call(pesem.querySelectorAll(".pesem-telo > .kitica"));
    if (!telo || !kitice.length) return;

    kitice.forEach(function (k, i) {
      k.classList.add(i % 2 ? "kitica--L" : "kitica--D");
      var r = k.querySelector(".kitica-razclemba");
      if (!r) return;
      var g = document.createElement("button");
      g.type = "button"; g.className = "kitica-gumb"; g.textContent = "Razlaga";
      g.setAttribute("aria-expanded", "false");
      k.insertBefore(g, r);
      function preklopi() {
        if (!pesem.classList.contains("pesem--spust")) return;
        var odprta = k.classList.toggle("je-odprta");
        g.setAttribute("aria-expanded", odprta ? "true" : "false");
      }
      g.addEventListener("click", preklopi);
      k.querySelector(".kitica-besedilo").addEventListener("click", preklopi);
      k.addEventListener("mouseenter", function () { aktiviraj(k); });
    });

    function aktiviraj(akt) {
      kitice.forEach(function (k) { k.classList.toggle("je-aktivna", k === akt); });
    }

    function razporedi() {
      pesem.classList.remove("pesem--strani", "pesem--spust");
      telo.style.minHeight = "";
      kitice.forEach(function (k) {
        var r = k.querySelector(".kitica-razclemba");
        if (r) { r.style.top = r.style.left = r.style.right = r.style.width = ""; }
      });
      // razlage najprej umakni iz toka, da ne vplivajo na širino pesmi
      pesem.classList.add("pesem--strani");
      var sirinaTelo = telo.clientWidth;
      var pesemSirina = kitice[0].offsetWidth;
      var stran = Math.floor((sirinaTelo - pesemSirina) / 2) - RAZMIK;
      if (stran < NAJMANJ) {
        pesem.classList.remove("pesem--strani");
        pesem.classList.add("pesem--spust");
        return;
      }
      telo.style.setProperty("--os-razmik", RAZMIK + "px");
      var dno = { L: 0, D: 0 }, najnizje = 0;
      kitice.forEach(function (k, i) {
        var r = k.querySelector(".kitica-razclemba");
        if (!r) return;
        var s = i % 2 ? "L" : "D";
        r.style.width = stran + "px";
        if (s === "D") r.style.left = (sirinaTelo + pesemSirina) / 2 + RAZMIK + "px";
        else r.style.right = (sirinaTelo + pesemSirina) / 2 + RAZMIK + "px";
        var vrh = Math.max(k.offsetTop, dno[s] + 12);
        r.style.top = vrh + "px";
        dno[s] = vrh + r.offsetHeight;
        najnizje = Math.max(najnizje, dno[s]);
      });
      if (najnizje > telo.offsetHeight) telo.style.minHeight = najnizje + "px";
    }

    razporedi();
    var cakaj;
    window.addEventListener("resize", function () { clearTimeout(cakaj); cakaj = setTimeout(razporedi, 120); });
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(razporedi);
  }

  function zaženi() { document.querySelectorAll(".pesem--os").forEach(poveži); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", zaženi);
  else zaženi();
})();
