// public/components/oglasi.js
// Oglasi (Google AdSense) za goste in uporabnike brez plačanega paketa. Naloži ga components.js.
//   računalnik (≥ 1440 px): levo dva navpična oglasa (drugi lepljiv), desno lepljiv oglas, na straneh s
//                           kazalom pa oglas pod kazalom (velikost glede na dolžino kazala); nič ne prekriva besedila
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

  function brezOglasovPovezava() {
    var a = document.createElement("a");
    a.className = "oglas-brez";
    a.href = "/narocnina.html";
    a.textContent = "Brez oglasov s paketom";
    return a;
  }

  // Ena enota z oznako »Oglas«
  function blok(n, sirina, visina, razred) {
    var b = document.createElement("div");
    b.className = "oglas-blok" + (razred ? " " + razred : "");
    var ins = enota(n, n.reze.stran, sirina, visina);
    b.append(oznaka(), ins);
    return { el: b, ins: ins };
  }

  // Levo: dva oglasa drug pod drugim; prvi se pomika s stranjo, drugi ostane prilepljen pod glavo
  function levo(n, glavni) {
    var pas = document.createElement("aside");
    pas.className = "oglas-stran oglas-stran--levo";
    pas.setAttribute("aria-label", "Oglas");
    var prvi = blok(n, 160, 600);
    var drugi = blok(n, 160, 600, "oglas-blok--lepljiv");
    drugi.el.appendChild(brezOglasovPovezava());
    pas.append(prvi.el, drugi.el);
    glavni.appendChild(pas);
    prikazi(prvi.ins);
    prikazi(drugi.ins);
  }

  // Desno brez kazala: en lepljiv oglas v svojem pasu
  function desno(n) {
    var pas = document.createElement("aside");
    pas.className = "oglas-stran oglas-stran--desno";
    pas.setAttribute("aria-label", "Oglas");
    var b = blok(n, 160, 600);
    b.el.appendChild(brezOglasovPovezava());
    pas.appendChild(b.el);
    document.body.appendChild(pas);
    prikazi(b.ins);
  }

  // Desno s kazalom: oglas pod kazalom; velikost je odvisna od prostora, ki ga kazalo pusti
  var VELIKOSTI_POD_KAZALOM = [[160, 600], [240, 400], [250, 250], [200, 200]];
  function podKazalom(n, kazalo) {
    var glava = parseFloat(getComputedStyle(document.documentElement).getPropertyValue("--header-height")) || 60;
    // 16 zgoraj, 24 spodaj, 16 razmik, 22 oznaka
    var prostor = window.innerHeight - glava - 16 - 24 - 16 - 22 - kazalo.scrollHeight;
    var izbira = VELIKOSTI_POD_KAZALOM[2];
    for (var i = 0; i < VELIKOSTI_POD_KAZALOM.length; i++) {
      if (VELIKOSTI_POD_KAZALOM[i][1] <= prostor) {
        izbira = VELIKOSTI_POD_KAZALOM[i];
        break;
      }
    }
    var stolpec = document.createElement("div");
    stolpec.className = "kazalo-stolpec";
    kazalo.before(stolpec);
    var b = blok(n, izbira[0], izbira[1], "oglas-pod-kazalom");
    b.el.appendChild(brezOglasovPovezava());
    stolpec.append(kazalo, b.el);
    // kazalo se skrajša (in pomika), če ga dijak razpre čez prostor nad oglasom
    document.documentElement.style.setProperty("--oglas-kazalo-visina", izbira[1] + 22 + 16 + 20 + "px");
    prikazi(b.ins);
  }

  function obStraneh(n) {
    if (!n.predogled && !n.reze.stran) return;
    var glavni = document.getElementById("mainContent");
    if (!glavni) return;
    var kazalo = document.getElementById("stranKazalo");
    document.body.classList.add("oglasi-ob-straneh");
    levo(n, glavni);
    if (kazalo) {
      document.body.classList.add("oglasi-s-kazalom");
      podKazalom(n, kazalo);
    } else desno(n);
    // vsebina je zdaj ožja: polica na naslovnici in drugi deli, ki merijo širino, se razporedijo znova
    window.dispatchEvent(new Event("resize"));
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
