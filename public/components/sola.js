// public/components/sola.js
// Skupna izbira šole za registracijo (prijava.html) in Uredi podatke (profil.html):
// - vrsta šole: neznano / gimnazija / srednja strokovna šola
// - pri gimnaziji spustni seznam gimnazij (ali »Druga gimnazija« in ročni vpis)
// - leto mature se privzeto izračuna iz letnika (dokler ga uporabnik ne spremeni sam)
// Obrazec mora imeti polja tipSole (radio), sola (input), solaIzbira (select), letnik
// (select) in po želji letoMature (select).
(() => {
  // Gimnazije (splošne, klasične, strokovne in umetniške) po Sloveniji
  const GIMNAZIJE = [
    "I. gimnazija v Celju",
    "II. gimnazija Maribor",
    "III. gimnazija Maribor",
    "Prva gimnazija Maribor",
    "Dvojezična srednja šola Lendava",
    "Elektrotehniško-računalniška strokovna šola in gimnazija Ljubljana (Vegova)",
    "Gimnazija Bežigrad",
    "Gimnazija Brežice",
    "Gimnazija Celje - Center",
    "Gimnazija Franca Miklošiča Ljutomer",
    "Gimnazija Gian Rinaldo Carli Koper",
    "Gimnazija in srednja šola Kočevje",
    "Gimnazija in srednja šola Rudolfa Maistra Kamnik",
    "Gimnazija Jesenice",
    "Gimnazija Jožeta Plečnika Ljubljana",
    "Gimnazija Jurija Vege Idrija",
    "Gimnazija Koper",
    "Gimnazija Kranj",
    "Gimnazija Ledina",
    "Gimnazija Moste",
    "Gimnazija Murska Sobota",
    "Gimnazija Nova Gorica",
    "Gimnazija Novo mesto",
    "Gimnazija Ormož",
    "Gimnazija Piran",
    "Gimnazija Poljane",
    "Gimnazija Ptuj",
    "Gimnazija Radovljica",
    "Gimnazija Ravne na Koroškem",
    "Gimnazija Slovenj Gradec",
    "Gimnazija Šentvid",
    "Gimnazija Šiška",
    "Gimnazija Škofja Loka",
    "Gimnazija Tolmin",
    "Gimnazija Vič",
    "Gimnazija Želimlje",
    "Konservatorij za glasbo in balet Ljubljana",
    "Konservatorij za glasbo in balet Maribor",
    "Srednja ekonomska šola in gimnazija Maribor",
    "Srednja šola Črnomelj",
    "Srednja šola Domžale",
    "Srednja šola Ilirska Bistrica",
    "Srednja šola Josipa Jurčiča Ivančna Gorica",
    "Srednja šola Slovenska Bistrica",
    "Srednja šola Srečka Kosovela Sežana",
    "Srednja šola Veno Pilon Ajdovščina",
    "Srednja vzgojiteljska šola, gimnazija in umetniška gimnazija Ljubljana",
    "Škofijska gimnazija Antona Martina Slomška Maribor",
    "Škofijska gimnazija Vipava",
    "Škofijska klasična gimnazija Ljubljana",
    "Šolski center Celje, Gimnazija Lava",
    "Šolski center Ljubljana, Gimnazija Antona Aškerca",
    "Šolski center Postojna, Gimnazija",
    "Šolski center Slovenske Konjice - Zreče, Gimnazija",
    "Šolski center Velenje, Gimnazija",
    "Waldorfska šola Ljubljana",
  ].sort(new Intl.Collator("sl").compare);
  const DRUGA = "__druga";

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

  function vezi(form) {
    const izbira = form.solaIzbira;
    const vpis = form.sola;
    const izbiraPolje = izbira.closest(".prijava-polje");
    const vpisPolje = vpis.closest(".prijava-polje");

    izbira.replaceChildren(new Option("Izberi gimnazijo", ""));
    for (const g of GIMNAZIJE) izbira.add(new Option(g, g));
    izbira.add(new Option("Druga gimnazija (vpiši ime)", DRUGA));

    const tip = () => form.querySelector('[name="tipSole"]:checked')?.value ?? "neznano";
    const osvezi = () => {
      const gimnazija = tip() === "gimnazija";
      izbiraPolje.hidden = !gimnazija;
      vpisPolje.hidden = gimnazija && izbira.value !== DRUGA;
    };
    // izbira iz shranjenega imena šole
    const nastaviIzShranjenega = () => {
      const ime = vpis.value.trim();
      izbira.value = GIMNAZIJE.includes(ime) ? ime : ime ? DRUGA : "";
      osvezi();
    };

    izbira.addEventListener("change", () => {
      if (izbira.value === DRUGA) {
        if (GIMNAZIJE.includes(vpis.value)) vpis.value = "";
        osvezi();
        vpis.focus();
      } else {
        vpis.value = izbira.value;
        osvezi();
      }
    });
    form.querySelectorAll('[name="tipSole"]').forEach((r) =>
      r.addEventListener("change", () => {
        // gimnazija s seznama ne velja za srednjo strokovno šolo
        if (tip() !== "gimnazija" && GIMNAZIJE.includes(vpis.value)) vpis.value = "";
        nastaviIzShranjenega();
      })
    );
    nastaviIzShranjenega();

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

    return { osvezi: nastaviIzShranjenega };
  }

  window.ucilnicaSola = { GIMNAZIJE, letoMatureZaLetnik, vezi };
})();
