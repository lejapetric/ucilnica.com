// public/components/sola.js
// Skupna izbira šole za registracijo (prijava.html) in Uredi podatke (profil.html):
// - vrsta šole: gimnazija ali srednja strokovna šola; privzeto ni izbrana nobena
//   (= neznano), s ponovnim klikom se izbira odstrani
// - ime šole: polje z iskanjem po vseh srednjih šolah v Sloveniji (spustni seznam
//   se med tipkanjem zoži); če šole ni na seznamu, ostane vpisano besedilo
// - leto mature se privzeto izračuna iz letnika (dokler ga uporabnik ne spremeni sam)
// Obrazec mora imeti polja tipSole (radio), sola (input) in letnik (select), po
// želji letoMature (select).
(() => {
  // Srednje šole in zavodi s srednješolskimi programi (Ministrstvo za vzgojo in
  // izobraževanje, seznam javnih in zasebnih srednjih šol). V oklepaju je dodano,
  // kar pomaga pri iskanju.
  const SOLE = [
    "Srednja šola za gostinstvo in turizem Radenci",
    "Dvojezična srednja šola Lendava",
    "Gimnazija Franca Miklošiča Ljutomer",
    "Srednja zdravstvena šola Murska Sobota",
    "Biotehniška šola Rakičan",
    "Ekonomska šola Murska Sobota",
    "Gimnazija Murska Sobota",
    "Srednja poklicna in tehniška šola Murska Sobota",
    "Gimnazija in srednja kemijska šola Ruše",
    "III. gimnazija Maribor",
    "Izobraževalni center Piramida Maribor",
    "Biotehniška šola Maribor",
    "Srednja ekonomska šola in gimnazija Maribor",
    "Prva gimnazija Maribor",
    "Srednja šola za oblikovanje Maribor",
    "Srednja trgovska šola Maribor",
    "Srednja šola za gostinstvo in turizem Maribor",
    "Srednja zdravstvena in kozmetična šola Maribor",
    "II. gimnazija Maribor",
    "Srednja gradbena šola in gimnazija Maribor",
    "Konservatorij za glasbo in balet Maribor",
    "Prometna šola Maribor",
    "Srednja elektro-računalniška šola Maribor",
    "Tehniški šolski center Maribor",
    "Lesarska šola Maribor",
    "Šolski center Ptuj",
    "Gimnazija Ptuj",
    "Srednja šola Slovenska Bistrica",
    "Gimnazija Ormož",
    "Šolski center Slovenj Gradec",
    "Šolski center Ravne na Koroškem",
    "Šolski center Slovenske Konjice - Zreče",
    "Šolski center Rogaška Slatina",
    "Šolski center Velenje",
    "Gimnazija Celje - Center",
    "Šolski center Celje",
    "Ekonomska šola Celje",
    "Šola za hortikulturo in vizualne umetnosti Celje",
    "Srednja zdravstvena šola Celje",
    "I. gimnazija v Celju",
    "Srednja šola za gostinstvo in turizem Celje",
    "Šolski center Šentjur",
    "Srednja šola Zagorje",
    "Gimnazija in ekonomska srednja šola Trbovlje",
    "Srednja tehniška in poklicna šola Trbovlje",
    "Gimnazija Litija",
    "Ekonomska in trgovska šola Brežice",
    "Gimnazija Brežice",
    "Šolski center Krško - Sevnica",
    "Srednja šola Črnomelj",
    "Grm Novo mesto - center biotehnike in turizma",
    "Ekonomska šola Novo mesto",
    "Šolski center Novo mesto",
    "Gimnazija Novo mesto",
    "Srednja šola Domžale",
    "Srednja šola Josipa Jurčiča Ivančna Gorica",
    "Gimnazija in srednja šola Rudolfa Maistra Kamnik",
    "Gimnazija in srednja šola Kočevje",
    "Šolski center za pošto, ekonomijo in telekomunikacije Ljubljana",
    "Gimnazija Bežigrad",
    "Srednja gradbena, geodetska in okoljevarstvena šola Ljubljana",
    "Elektrotehniško-računalniška strokovna šola in gimnazija Ljubljana (Vegova)",
    "Srednja ekonomska šola Ljubljana",
    "Ekonomska šola Ljubljana",
    "Gimnazija Ledina",
    "Gimnazija Moste",
    "Gimnazija Vič",
    "Biotehniški izobraževalni center Ljubljana",
    "Srednja šola za gastronomijo in turizem Ljubljana",
    "Srednja vzgojiteljska šola, gimnazija in umetniška gimnazija Ljubljana",
    "Srednja šola za farmacijo, kozmetiko in zdravstvo Ljubljana",
    "Gimnazija Šentvid",
    "Šolski center Ljubljana (Gimnazija Antona Aškerca)",
    "Srednja upravno - administrativna šola Ljubljana",
    "Srednja šola za oblikovanje in fotografijo Ljubljana",
    "Srednja trgovska šola Ljubljana",
    "Srednja medijska in grafična šola Ljubljana",
    "Konservatorij za glasbo in balet Ljubljana",
    "Strokovni izobraževalni center Ljubljana",
    "Srednja frizerska šola Ljubljana",
    "Srednja zdravstvena šola Ljubljana",
    "Gimnazija Jožeta Plečnika Ljubljana",
    "Gimnazija Poljane",
    "Srednja šola tehniških strok Šiška",
    "Gimnazija Šiška",
    "Šolski center Postojna",
    "Srednja gozdarska in lesarska šola Postojna",
    "Srednja gostinska in turistična šola Radovljica",
    "Gimnazija Škofja Loka",
    "Šolski center Škofja Loka",
    "Ekonomska gimnazija in srednja šola Radovljica",
    "Gimnazija Jesenice",
    "Srednja šola Jesenice",
    "Gimnazija Kranj",
    "Šolski center Kranj",
    "Gimnazija Franceta Prešerna Kranj",
    "Biotehniški center Naklo",
    "Srednja šola Veno Pilon Ajdovščina",
    "Gimnazija Tolmin",
    "Gimnazija Jurija Vege Idrija",
    "Šolski center Nova Gorica",
    "Gimnazija Nova Gorica",
    "Šolski center Srečka Kosovela Sežana",
    "Srednja šola Pietro Coppo Izola",
    "Srednja tehniška šola Koper",
    "Gimnazija Koper",
    "Gimnazija Gian Rinaldo Carli Koper",
    "Srednja ekonomsko - poslovna šola Koper",
    "Srednja šola Izola",
    "Gimnazija Antonio Sema Piran",
    "Gimnazija, elektro in pomorska šola Piran",
    "ERUDIO izobraževalni center",
    "Škofijska gimnazija Vipava",
    "Zavod Antona Martina Slomška Maribor (Škofijska gimnazija)",
    "Zavod sv. Frančiška Saleškega, Gimnazija Želimlje",
    "Zavod sv. Stanislava (Škofijska klasična gimnazija Ljubljana)",
    "Waldorfska šola Ljubljana",
    "Center za izobraževanje, rehabilitacijo in usposabljanje Kamnik",
    "Vzgojni zavod Planina",
    "Vzgojno-izobraževalni zavod Višnja Gora",
    "Zavod za gluhe in naglušne Ljubljana",
    "Center IRIS - Center za izobraževanje, rehabilitacijo, inkluzijo in svetovanje za slepe",
    "Zavod za vzgojo in izobraževanje Logatec",
  ].sort(new Intl.Collator("sl").compare);

  // iskanje brez šumnikov in velikih črk: "bezigrad" najde Bežigrad
  const normaliziraj = (s) => s.toLocaleLowerCase("sl").normalize("NFD").replace(/[\u0300-\u036f]/g, "");
  const KLJUCI = new Map(SOLE.map((s) => [s, normaliziraj(s)]));

  // Konec tega šolskega leta (od julija naprej šteje že naslednje šolsko leto)
  function konecSolskegaLeta(zdaj = new Date()) {
    return zdaj.getMonth() >= 6 ? zdaj.getFullYear() + 1 : zdaj.getFullYear();
  }
  // 4. letnik piše maturo ob koncu tega šolskega leta, 3. letnik leto kasneje …
  function letoMatureZaLetnik(letnik, zdaj = new Date()) {
    const l = Number(letnik);
    if (!Number.isInteger(l) || l < 1 || l > 4) return null;
    return konecSolskegaLeta(zdaj) + (4 - l);
  }

  let stevec = 0;

  // Polje z iskanjem (combobox): vnos + seznam zadetkov pod njim
  function iskalnik(vnos, tip) {
    const id = `solaSeznam${++stevec}`;
    const ovoj = document.createElement("div");
    ovoj.className = "sola-iskalnik";
    vnos.replaceWith(ovoj);
    const seznam = document.createElement("ul");
    seznam.id = id;
    seznam.className = "sola-seznam";
    seznam.setAttribute("role", "listbox");
    seznam.hidden = true;
    ovoj.append(vnos, seznam);
    Object.assign(vnos, { autocomplete: "off", spellcheck: false });
    vnos.setAttribute("role", "combobox");
    vnos.setAttribute("aria-autocomplete", "list");
    vnos.setAttribute("aria-expanded", "false");
    vnos.setAttribute("aria-controls", id);

    let zadetki = [];
    let aktiven = -1;
    const zapri = () => {
      seznam.hidden = true;
      vnos.setAttribute("aria-expanded", "false");
      vnos.removeAttribute("aria-activedescendant");
      aktiven = -1;
    };
    const oznaci = (i) => {
      aktiven = i;
      seznam.querySelectorAll("li").forEach((li, j) => li.setAttribute("aria-selected", String(j === i)));
      const li = seznam.children[i];
      if (li) {
        vnos.setAttribute("aria-activedescendant", li.id);
        li.scrollIntoView({ block: "nearest" });
      }
    };
    const izberi = (ime) => {
      vnos.value = ime;
      zapri();
      vnos.dispatchEvent(new Event("change", { bubbles: true }));
    };
    const odpri = () => {
      const besede = normaliziraj(vnos.value).split(/\s+/).filter(Boolean);
      zadetki = SOLE.filter((s) => besede.every((b) => KLJUCI.get(s).includes(b)));
      // gimnazijcem najprej gimnazije
      if (tip() === "gimnazija") {
        const gim = (s) => (KLJUCI.get(s).includes("gimnazij") ? 0 : 1);
        zadetki = [...zadetki].sort((a, b) => gim(a) - gim(b));
      }
      seznam.replaceChildren(
        ...(zadetki.length
          ? zadetki.map((s, i) => {
              const li = document.createElement("li");
              li.id = `${id}-${i}`;
              li.setAttribute("role", "option");
              li.textContent = s;
              li.addEventListener("pointerdown", (e) => {
                e.preventDefault(); // vnos ostane v fokusu
                izberi(s);
              });
              // seznam je v <label>: klik ne sme znova odpreti seznama prek vnosa
              li.addEventListener("click", (e) => e.preventDefault());
              return li;
            })
          : [Object.assign(document.createElement("li"), { className: "sola-seznam-prazno", textContent: "Šole ni na seznamu. Vpisano ime se bo shranilo." })])
      );
      seznam.hidden = false;
      vnos.setAttribute("aria-expanded", "true");
      aktiven = -1;
    };

    vnos.addEventListener("focus", odpri);
    vnos.addEventListener("click", () => seznam.hidden && odpri());
    vnos.addEventListener("input", odpri);
    vnos.addEventListener("blur", zapri);
    vnos.addEventListener("keydown", (e) => {
      if (e.key === "ArrowDown" || e.key === "ArrowUp") {
        e.preventDefault();
        if (seznam.hidden) odpri();
        if (!zadetki.length) return;
        const n = zadetki.length;
        oznaci(e.key === "ArrowDown" ? (aktiven + 1) % n : (aktiven - 1 + n) % n);
      } else if (e.key === "Enter" && !seznam.hidden && aktiven >= 0) {
        e.preventDefault();
        izberi(zadetki[aktiven]);
      } else if (e.key === "Escape" && !seznam.hidden) {
        e.preventDefault();
        zapri();
      }
    });
  }

  function vezi(form) {
    const radii = [...form.querySelectorAll('[name="tipSole"]')];
    const tip = () => radii.find((r) => r.checked)?.value ?? "neznano";

    // izbrano vrsto šole lahko odznačiš s ponovnim klikom (nobena = neznano)
    for (const r of radii) {
      let bil = false;
      r.addEventListener("pointerdown", () => (bil = r.checked));
      r.closest("label")?.addEventListener("pointerdown", () => (bil = r.checked));
      r.addEventListener("click", () => {
        if (bil) {
          r.checked = false;
          r.dispatchEvent(new Event("change", { bubbles: true }));
        }
        bil = false;
      });
    }

    iskalnik(form.sola, tip);

    // Leto mature iz letnika
    const leto = form.letoMature;
    if (leto) {
      const opomba = document.getElementById("letoMatureOpomba");
      let rocno = false;
      const nastaviLeto = (l) => {
        if (![...leto.options].some((o) => o.value === String(l))) leto.add(new Option(String(l), String(l)));
        leto.value = String(l);
      };
      const izracunaj = () => {
        const l = letoMatureZaLetnik(form.letnik.value);
        if (l && !rocno) nastaviLeto(l);
        if (opomba) opomba.hidden = !l || leto.value !== String(l);
      };
      // shranjeno leto, ki se ne ujema z izračunom, je uporabnik izbral sam
      const izracunano = letoMatureZaLetnik(form.letnik.value);
      rocno = Boolean(leto.value) && izracunano !== null && leto.value !== String(izracunano);
      form.letnik.addEventListener("change", izracunaj);
      leto.addEventListener("change", () => {
        const l = letoMatureZaLetnik(form.letnik.value);
        rocno = Boolean(leto.value) && String(l) !== leto.value;
        izracunaj();
      });
      izracunaj();
    }

    return { tip };
  }

  window.ucilnicaSola = { SOLE, letoMatureZaLetnik, vezi };
})();
