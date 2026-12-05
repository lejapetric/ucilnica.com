/* Pesem z razčlembo ob strani (.pesem--os): poudari kitico, katere razlago
   bereš, klik na kitico odpre njeno razlago. */
(function () {
  function poveži(pesem) {
    var kitice = pesem.querySelectorAll(".pesem-besedilo .kitica-besedilo");
    var razlage = pesem.querySelectorAll(".pesem-razlage .kitica-razclemba");
    if (!kitice.length || !razlage.length) return;
    function aktiviraj(k) {
      kitice.forEach(function (el) { el.classList.toggle("je-aktivna", el.dataset.k === k); });
      razlage.forEach(function (el) { el.classList.toggle("je-aktivna", el.dataset.k === k); });
      pesem.querySelectorAll(".pesem-izbira button").forEach(function (g) { g.setAttribute("aria-pressed", g.dataset.k === k ? "true" : "false"); });
      // če pesem ne gre cela na zaslon, jo premakni do poudarjene kitice
      var okvir = pesem.querySelector(".pesem-besedilo");
      var kit = pesem.querySelector('.pesem-besedilo .kitica-besedilo[data-k="' + k + '"]');
      if (okvir && kit && okvir.scrollHeight > okvir.clientHeight + 4) {
        okvir.scrollTo({ top: kit.offsetTop - 16, behavior: "smooth" });
      }
    }
    var panel = pesem.classList.contains("pesem--panel");
    if (panel) {
      var izbira = document.createElement("div");
      izbira.className = "pesem-izbira";
      kitice.forEach(function (el) {
        var g = document.createElement("button");
        g.type = "button"; g.textContent = el.dataset.k + ". kitica"; g.dataset.k = el.dataset.k;
        g.addEventListener("click", function () { aktiviraj(el.dataset.k); });
        izbira.appendChild(g);
      });
      pesem.querySelector(".pesem-razlage").prepend(izbira);
      aktiviraj(kitice[0].dataset.k);
    }
    kitice.forEach(function (el) {
      el.addEventListener("click", function () {
        if (panel) { aktiviraj(el.dataset.k); return; }
        var r = pesem.querySelector('.kitica-razclemba[data-k="' + el.dataset.k + '"]');
        if (r) r.scrollIntoView({ behavior: "smooth", block: "start" });
        aktiviraj(el.dataset.k);
      });
    });
    if (panel || pesem.classList.contains("pesem--spodaj") || !("IntersectionObserver" in window)) return;
    var vidne = {};
    var io = new IntersectionObserver(function (vnosi) {
      vnosi.forEach(function (v) { vidne[v.target.dataset.k] = v.isIntersecting; });
      for (var i = 0; i < razlage.length; i++) {
        if (vidne[razlage[i].dataset.k]) { aktiviraj(razlage[i].dataset.k); return; }
      }
    }, { rootMargin: "-35% 0px -45% 0px" });
    razlage.forEach(function (r) { io.observe(r); });
  }
  function zaženi() { document.querySelectorAll(".pesem--os").forEach(poveži); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", zaženi);
  else zaženi();
})();
