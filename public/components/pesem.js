/* Pesem z razčlembo (.pesem--os).
   Široki zaslon (.pesem--strani): pesem levo (ostane na mestu), razlage desno;
   poudarjena je kitica, katere razlago bereš; klik na kitico pomakne do razlage.
   Ozki zaslon (.pesem--spust): pod vsako kitico gumb, ki odpre njeno razlago.
   Brez JS so razlage pod kiticami. */
(function () {
  var MEJA = 900; // širina .pesem-telo (px), pod katero so razlage v spustnem meniju

  function poveži(pesem) {
    var telo = pesem.querySelector(".pesem-telo");
    var besedilo = pesem.querySelector(".pesem-besedilo");
    var kitice = Array.prototype.slice.call(pesem.querySelectorAll(".pesem-besedilo > .kitica"));
    if (!telo || !besedilo || !kitice.length) return;

    var desno = document.createElement("div");
    desno.className = "pesem-razlage";
    var deli = kitice.map(function (k, i) {
      var r = k.querySelector(".kitica-razclemba");
      var ovoj = document.createElement("div");
      ovoj.className = "kitica-razclemba-ovoj";
      var g = document.createElement("button");
      g.type = "button";
      g.className = "kitica-gumb";
      g.setAttribute("aria-expanded", "false");
      g.innerHTML = '<span>Razlaga</span><span class="kitica-gumb-st">' + (i + 1) + '. kitica</span><span class="kitica-gumb-puscica" aria-hidden="true"></span>';
      if (r) { k.insertBefore(ovoj, r); ovoj.appendChild(r); k.insertBefore(g, ovoj); }
      g.addEventListener("click", function () { preklopi(k, g); });
      k.querySelector(".kitica-besedilo").addEventListener("click", function () {
        if (pesem.classList.contains("pesem--spust")) preklopi(k, g);
        else if (r) { r.scrollIntoView({ behavior: "smooth", block: "start" }); aktiviraj(i); }
      });
      return { k: k, r: r, ovoj: ovoj };
    });

    function preklopi(k, g) {
      var odprta = k.classList.toggle("je-odprta");
      g.setAttribute("aria-expanded", odprta ? "true" : "false");
    }

    function aktiviraj(i) {
      deli.forEach(function (d, j) {
        d.k.classList.toggle("je-aktivna", i === j);
        if (d.r) d.r.classList.toggle("je-aktivna", i === j);
      });
      var kit = deli[i].k;
      if (pesem.classList.contains("pesem--strani") && besedilo.scrollHeight > besedilo.clientHeight + 4) {
        besedilo.scrollTo({ top: kit.offsetTop - 16, behavior: "smooth" });
      }
    }

    function razporedi() {
      var siroko = telo.clientWidth >= MEJA;
      if (siroko && !pesem.classList.contains("pesem--strani")) {
        pesem.classList.remove("pesem--spust");
        pesem.classList.add("pesem--strani");
        deli.forEach(function (d) { if (d.r) desno.appendChild(d.r); });
        telo.appendChild(desno);
        aktiviraj(0);
      } else if (!siroko && !pesem.classList.contains("pesem--spust")) {
        pesem.classList.remove("pesem--strani");
        pesem.classList.add("pesem--spust");
        deli.forEach(function (d) { if (d.r) { d.r.classList.remove("je-aktivna"); d.ovoj.appendChild(d.r); } d.k.classList.remove("je-aktivna"); });
        if (desno.parentNode) desno.parentNode.removeChild(desno);
      }
    }
    // poudari kitico, katere razlaga je v zgornjem delu zaslona
    window.addEventListener("scroll", function () {
      if (!pesem.classList.contains("pesem--strani")) return;
      var meja = window.innerHeight * 0.4, izbran = 0;
      deli.forEach(function (d, j) { if (d.r && d.r.getBoundingClientRect().top < meja) izbran = j; });
      if (!deli[izbran].k.classList.contains("je-aktivna")) aktiviraj(izbran);
    }, { passive: true });

    razporedi();
    var cakaj;
    window.addEventListener("resize", function () { clearTimeout(cakaj); cakaj = setTimeout(razporedi, 120); });
  }

  function zaženi() { document.querySelectorAll(".pesem--os").forEach(poveži); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", zaženi);
  else zaženi();
})();
