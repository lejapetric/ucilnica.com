# Farmacija, poklicna matura, zimski rok 2021 (P213-F401-1-1, 3. februar 2022). Naloge RIC, rešitve po navodilih
# za ocenjevanje P213-F401-1-3; razlage so naše.
LETO, ROK = 2021, "zimski"
DATUM = "četrtek, 3. februar 2022"
MINUT = 90
TOCKE = (34,)
PRIPOMOCKI = "Dovoljeni sta numerično žepno računalo in priloga s periodnim sistemom. Pri vsaki nalogi mora biti jasno predstavljena pot do rezultata, rezultat mora imeti enoto."
RIC = {
    "pola": "https://www.ric.si/mma/P213-F401-1-1.pdf/2022040612531761/?m=1649242397",
    "ocenjevanje": "https://www.ric.si/mma/P213-F401-1-3.pdf/2022040612531711/?m=1649242397",
}

NALOGE = [
    K("far_racunstvo", 4,
      "Koliko gramov posameznih sestavin potrebujete za kapljice: Rp./ Morphini hydrochloridum 0,4; Sirupus simplex 2,6; Aqua ad iniectabilia ad 20,0; M. f. sol.; Da tales laguenas No. III (tres)?",
      "1,2 g morfinijevega klorida, 7,8 g enostavnega sirupa in 51 g vode",
      [(None, "tri stekleničke: 3 · 0,4 = 1,2 g; 3 · 2,6 = 7,8 g; voda 3 · 20,0 − 1,2 − 7,8 = 51 g"), (None, "Pravilno samo za eno stekleničko prinese 2 točki.")]),
    S("Recepturna olajšava klorheksidina", ["far_racunstvo"],
      "Recepturno olajšavo klorheksidinijevega diglukonata smo izdelali iz 20-% raztopine: Chlorhexidini digluconatis solutio 20 per centum 0,53; Aqua ad iniectabilia ad 10,00.", [
        P(3, "Koliko gramov klorheksidinijevega diglukonata in koliko vode za injekcije je v 10 g te olajšave?", "0,11 g (0,106 g) klorheksidinijevega diglukonata in 9,89 g vode",
          [(None, "klorheksidin: 0,53 · 0,20 = 0,106 g; voda: 10,00 − 0,106 = 9,894 g (v 20-% raztopini je že nekaj vode)")]),
        P(2, "Koliko gramov olajšave potrebujete za 20 g zdravila: Natrii iodidum 0,100; Kalii iodidum 0,100; Acidum ascorbicum 0,010; Natrii chloridum 0,016; Chlorhexidini digluconatis 0,001; "
             "Aqua ad iniectabilia ad 10,000?", "0,18 g (prizna se tudi 0,19 g)",
          [(None, "klorheksidin v 20 g: 2 · 0,001 = 0,002 g"), (None, "olajšava vsebuje 0,11 g v 10 g (1,1 %): 0,002 : 0,011 = 0,18 g")]),
    ]),
    K("far_racunstvo", 4,
      "Koliko % (m/m) etanol dobite, če pomešate 50,0 mL 96,0-% (V/V) etanola (93,84 % m/m, 0,80742 g/mL) in 50,0 mL vode (1,0 g/mL)? Koliko gramov raztopine nastane in koliko je v njej absolutnega etanola?",
      "41,92-% (m/m) etanol; 90,37 g raztopine z 37,88 g absolutnega etanola",
      [(None, "96-% etanol: 50,0 · 0,80742 = 40,37 g; etanola 40,37 · 0,9384 = 37,88 g"), (None, "raztopina: 40,37 + 50,0 = 90,37 g; w = 37,88 : 90,37 = 41,92 %")]),
    S("Karbamazepin za otroka", ["far_racunstvo"],
      "Rp./ Karbamazepin sirup 50 mg/mL 50 mL; M. f. sol.; D. S.: ½ žličke na dan (žlička meri 5 mL). Največji dnevni odmerek za otroka je 100 mg.", [
        P(2, "Ali smete izdelati to zdravilo? Utemeljite.", "Ne: ½ žličke (2,5 mL) vsebuje 125 mg, kar presega 100 mg na dan.", [(None, "2,5 mL · 50 mg/mL = 125 mg")]),
        P(1, "Največ koliko mililitrov sme otrok zaužiti na dan?", "2 mL", [(None, "100 mg : 50 mg/mL = 2 mL")]),
        P(1, "V kolikšni koncentraciji bi morali izdelati zdravilo, da bi otrok smel jemati ½ žličke na dan?", "40 mg/mL", [(None, "100 mg : 2,5 mL = 40 mg/mL")]),
    ]),
    S("Praški iz tablet za odrasle", ["far_racunstvo", "far_farmacevtske_oblike"],
      "Recept za 5 let starega otroka: Rp./ Medicamenti tbl. a 0,04; D. scat. No. III (tres); S.: 2-x/dan 1 tableta. V škatlici je 20 tablet. Tablete za odrasle imajo 0,3 g učinkovine in tehtajo povprečno 0,45 g; "
      "prašek naj ima 0,1 g.", [
        P(1, "Koliko praškov morate izdelati?", "60 praškov", [(None, "3 škatlice · 20 = 60")]),
        P(1, "Koliko učinkovine morajo vsebovati vsi praški?", "2,4 g", [(None, "60 · 0,04 g = 2,4 g")]),
        P(1, "Koliko tablet za odrasle potrebujete?", "8 tablet", [(None, "2,4 : 0,3 = 8")]),
        P(1, "Koliko laktoze potrebujete?", "2,4 g", [(None, "60 · 0,1 = 6,0 g; tablete 8 · 0,45 = 3,6 g; laktoza 2,4 g")]),
    ]),
    S("Acetilsalicilna kislina v tabletah", ["far_analiza"],
      "Povprečna tableta tehta 0,59943 g. 0,51432 g tabletne mase ekstrahiramo z etanolom, prefiltriramo in titriramo z 0,1 M NaOH (f = 0,9738) ob fenolftaleinu; porabimo 25,15 mL, slepi poskus 0,60 mL. "
      "Acetilsalicilna kislina (C₉H₈O₄) ima eno kislinsko skupino.", [
        P(1, "Napišite in uredite reakcijo (s strukturnimi ali skeletnimi formulami).", "CH₃COO–C₆H₄–COOH + NaOH → CH₃COO–C₆H₄–COONa + H₂O",
          "Nevtralizira se karboksilna skupina, estrska ostane nespremenjena."),
        P(1, "Izračunajte maso acetilsalicilne kisline v vzorcu.", "430,71 mg", [(None, "n = (25,15 − 0,60) · 0,1 · 0,9738 = 2,3907 mmol; m = 2,3907 · 180,16 = 430,71 mg")]),
        P(2, "Koliko miligramov acetilsalicilne kisline je v eni tableti?", "501,99 mg", [(None, "430,71 · 0,59943 : 0,51432 = 501,99 mg")]),
    ]),
    S("Aluminijev acetotartrat v gelu", ["far_analiza"],
      "20,4 g gela z aluminijevim acetotartratom (C₆H₇AlO₈) dodamo 20 mL 0,05 M EDTA. Presežek EDTA titriramo z 0,1 M ZnSO₄ (f = 1,0082) in porabimo 5,74 mL; slepi poskus porabi 10,1 mL ZnSO₄.", [
        P(2, "Zapišite množinski razmerji pri obeh reakcijah.", "n(Al-acetotartrat) : n(EDTA) = 1 : 1 in n(ZnSO₄) : n(EDTA) = 1 : 1", ""),
        P(3, "Koliko miligramov aluminijevega acetotartrata vsebuje 1 g gela?", "5,04 mg",
          [(None, "n = (10,1 − 5,74) · 0,1 · 1,0082 = 0,4396 mmol; m = 0,4396 · 234,1 = 102,90 mg"), (None, "102,90 : 20,4 = 5,04 mg/g"),
           (None, "Brez slepega poskusa (4,83 mg/g) priznajo 2 točki.")]),
    ]),
    S("Sulfasalazin, gravimetrija", ["far_analiza"],
      "Uprašimo 3 tablete (povprečna masa 0,6415 g). 1,8729 g tabletne mase raztopimo in žveplo iz sulfasalazina (C₁₈H₁₄N₄O₅S) oborimo kot BaSO₄. Prazen lonček tehta 24,3557 g, z oborino 25,2111 g.", [
        P(1, "Izračunajte gravimetrični faktor.", "F_g = 1,7072", [(None, "F_g = M(C₁₈H₁₄N₄O₅S) : M(BaSO₄) = 398,4 : 233,39 = 1,7072")]),
        P(3, "Koliko miligramov sulfasalazina vsebuje ena tableta?", "500,19 mg",
          [(None, "m(BaSO₄) = 25,2111 − 24,3557 = 0,8554 g; sulfasalazin: 0,8554 · 1,7072 = 1,46034 g"), (None, "v tableti: 1,46034 · 0,6415 : 1,8729 = 0,50019 g = 500,19 mg")]),
    ]),
]
