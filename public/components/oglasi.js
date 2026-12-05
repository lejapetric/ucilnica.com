// public/components/oglasi.js
// Oglasi (Google AdSense) za goste in uporabnike brez plačanega paketa. Naloži ga components.js.
//   računalnik (≥ 1440 px): navpičen oglas ob vsaki strani vsebine (lepljiv, v svojem pasu, ne prekriva besedila)
//   telefon (< 768 px):     pas z oglasom spodaj, ki ga dijak lahko zapre
//   pojavna okna:           Googlove vinjete med stranmi (vklop v AdSense → Samodejni oglasi)
// Strežnik (GET /api/oglasi) pove, ali naj se oglasi pokažejo; brez nastavitev v .env jih ni.
(function () {
  // Na teh straneh ni oglasov (prijava, plačilo, nastavitve, pravne strani …)
  var BREZ_OGLASOV = /^\/(prijava|narocnina|nastavitve|profil|admin|potrdi|piskotki|zasebnost|pogoji|kolofon|404)\.html$/;
  var SIROKO = "(min-width: 1440px)";
  var OZKO = "(max-width: 767px)";

  if (BREZ_OGLASOV.test(location.pathname) || window.piflarOglasi) return;
  window.piflarOglasi = true;

  function naloziAdsense(client) {
    var s = document.createElement("script");
    s.async = true;
    s.crossOrigin = "anonymous";
    s.src = "https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=" + encodeURIComponent(client);
    document.head.appendChild(s);
  }

  // Ena oglasna enota: pravi oglas (ins.adsbygoogle) ali siva škatla v predogledu
  function enota(n, reza, sirina, visina) {
    if (n.predogled) {
      var p = document.createElement("div");
      p.className = "oglas-predogled";
      p.style.width = sirina + "px";
      p.style.height = visina + "px";
      p.textContent = "Oglas " + sirina + " × " + visina;
      return p;
    }
    var ins = document.createElement("ins");
    ins.className = "adsbygoogle";
    ins.style.display = "inline-block";
    ins.style.width = sirina + "px";
    ins.style.height = visina + "px";
    ins.setAttribute("data-ad-client", n.client);
    ins.setAttribute("data-ad-slot", reza);
    return ins;
  }

  function prikazi(ins) {
    if (ins.tagName !== "INS") return;
    try {
      (window.adsbygoogle = window.adsbygoogle || []).push({});
    } catch (e) {
      /* blokator oglasov */
    }
  }

  function oznaka() {
    var o = document.createElement("span");
    o.className = "oglas-oznaka";
    o.textContent = "Oglas";
    return o;
  }

  function obStraneh(n) {
    if (!n.predogled && !n.reze.stran) return;
    document.body.classList.add("oglasi-ob-straneh");
    ["levo", "desno"].forEach(function (stran) {
      var pas = document.createElement("aside");
      pas.className = "oglas-stran oglas-stran--" + stran;
      pas.setAttribute("aria-label", "Oglas");
      var ins = enota(n, n.reze.stran, 160, 600);
      var brez = document.createElement("a");
      brez.className = "oglas-brez";
      brez.href = "/narocnina.html";
      brez.textContent = "Brez oglasov s paketom";
      pas.append(oznaka(), ins, brez);
      document.body.appendChild(pas);
      prikazi(ins);
    });
  }

  function spodaj(n) {
    if (!n.predogled && !n.reze.spodaj) return;
    var pas = document.createElement("aside");
    pas.className = "oglas-spodaj";
    pas.setAttribute("aria-label", "Oglas");
    var ins = enota(n, n.reze.spodaj, 320, 50);
    var zapri = document.createElement("button");
    zapri.type = "button";
    zapri.className = "oglas-zapri";
    zapri.setAttribute("aria-label", "Zapri oglas");
    zapri.textContent = "×";
    zapri.addEventListener("click", function () {
      pas.remove();
      document.body.classList.remove("oglas-spodaj-odprt");
    });
    pas.append(ins, zapri);
    document.body.appendChild(pas);
    document.body.classList.add("oglas-spodaj-odprt");
    prikazi(ins);
  }

  // Povezava v nogi, s katero dijak kadarkoli spremeni soglasje za piškotke (Googlovo okno)
  function nastavitvePiskotkov() {
    var noga = document.querySelector(".footer-pravno");
    if (!noga || noga.querySelector(".oglas-soglasje")) return;
    var gumb = document.createElement("button");
    gumb.type = "button";
    gumb.className = "oglas-soglasje";
    gumb.textContent = "Nastavitve piškotkov";
    gumb.addEventListener("click", function () {
      window.googlefc = window.googlefc || {};
      window.googlefc.callbackQueue = window.googlefc.callbackQueue || [];
      window.googlefc.callbackQueue.push(function () {
        window.googlefc.showRevocationMessage();
      });
    });
    noga.appendChild(gumb);
  }

  fetch("/api/oglasi", { credentials: "same-origin" })
    .then(function (res) {
      return res.ok ? res.json() : { prikazi: false };
    })
    .catch(function () {
      return { prikazi: false };
    })
    .then(function (n) {
      if (!n.prikazi) return;
      if (n.client) {
        naloziAdsense(n.client);
        nastavitvePiskotkov();
      }
      if (window.matchMedia(SIROKO).matches) obStraneh(n);
      else if (window.matchMedia(OZKO).matches) spodaj(n);
    });
})();
