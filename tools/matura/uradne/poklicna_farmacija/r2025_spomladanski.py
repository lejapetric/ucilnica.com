# Farmacija, poklicna matura, spomladanski rok 2025 (P251-F401-1-1). Naloge RIC, rešitve po navodilih za
# ocenjevanje P251-F401-1-3; razlage so naše.
LETO, ROK = 2025, "spomladanski"
DATUM = "petek, 6. junij 2025"
MINUT = 90
TOCKE = (34,)
PRIPOMOCKI = "Dovoljeni sta numerično žepno računalo in priloga s periodnim sistemom. Pri vsaki nalogi mora biti jasno predstavljena pot do rezultata, rezultat mora imeti enoto."
RIC = {
    "pola": "https://www.ric.si/mma/P251-F401-1-1.pdf/2025101007152206/?m=1760073322",
    "ocenjevanje": "https://www.ric.si/mma/P251-F401-1-3.pdf/2025101007152234/?m=1760073322",
}

NALOGE = [
    S("Raztopina klindamicina", ["far_racunstvo", "far_farmacevtske_oblike"],
      "Recept: Rp./ Clindamycini sol. 1-% 30,0 g; M. f. sol.; D. t. lag. No. II (duo); D. s.: 2-krat na dan nanesti na akne. "
      "Klindamicin raztapljamo v zmesi s sestavo: propilenglikol 20,0 g, etanol 96-% (V/V) 35,0 g, prečiščena voda ad 100,0 g.", [
        P(4, "Koliko gramov klindamicina, propilenglikola, 96-% (V/V) etanola in prečiščene vode potrebujete za izdelavo zdravila po receptu?",
          "0,6 g klindamicina, 11,88 g propilenglikola, 20,79 g 96-% etanola in 26,73 g prečiščene vode",
          [(None, "D. t. lag. No. II pomeni dve steklenički po 30,0 g, torej izdelamo 60,0 g raztopine."),
           (None, "klindamicin: 60,0 g · 0,01 = 0,6 g; topila je 60,0 − 0,6 = 59,4 g"),
           (None, "Topilo ima sestavo 20 : 35 : 45 (voda je do 100 g): propilenglikol 59,4 · 0,20 = 11,88 g, etanol 59,4 · 0,35 = 20,79 g, voda 59,4 · 0,45 = 26,73 g."),
           (None, "Za pravilne količine za eno stekleničko (0,3 g; 5,94 g; 10,40 g; 13,37 g) priznajo 2 točki.")]),
    ]),
    S("Ustna voda s timolom", ["far_racunstvo"], "", [
        P(2, "Koliko gramov timola in koliko gramov 20-odstotnega etanola potrebujete za 20,0 g 2,5-odstotne etanolne raztopine timola?",
          "0,5 g timola in 19,5 g 20-% etanola", [(None, "timol: 20,0 g · 0,025 = 0,5 g; etanol: 20,0 − 0,5 = 19,5 g")]),
        P(3, "Koliko gramov 2,5-odstotne raztopine timola potrebujete za 60 g 0,05-odstotne ustne vode (glede na timol)? Preostalo topilo je 20-odstotni etanol. Koliko etanola potrebujete?",
          "1,2 g 2,5-% raztopine timola in 58,8 g 20-% etanola",
          [(None, "timol v ustni vodi: 60 g · 0,0005 = 0,03 g"), (None, "raztopina: 0,03 g : 0,025 = 1,2 g"), (None, "etanol: 60 − 1,2 = 58,8 g")]),
    ]),
    S("Redčenje etanola", ["far_racunstvo"],
      "Raztopina za redčenje: Natrii benzoas 1,0 g; Ethanolum 70 % (V/V) 5,0 mL; Aqua ad iniectabile 1000,0 mL; Acidum hydrochloridum concentratum q. s. "
      "Namesto 70-% V/V etanola uporabimo 96-% V/V etanol.", [
        P(None, tabela(["% V/V etanol", "% m/m etanol", "gostota (kg/m³)"], [["96,0", "93,84", "807,42"], ["70,0", "62,39", "885,56"], ["0,0", "0,00", "998,20"]])),
        P(1, "Kolikšna je masa 96-% V/V etanola, ki ga potrebujemo? Rezultat zapišite v gramih.", "2,94 g",
          [(None, "masa 5,0 mL 70-% etanola: 5,0 mL · 0,88556 g/mL = 4,428 g"), (None, "čistega etanola: 4,428 g · 0,6239 = 2,763 g"),
           (None, "96-% etanola (93,84 % m/m): 2,763 g : 0,9384 = 2,94 g")]),
        P(1, "Kolikšen volumen 96-% V/V etanola moramo uporabiti? Rezultat zapišite v mililitrih.", "3,65 mL", [(None, "V = m/ρ = 2,944 g : 0,80742 g/mL = 3,65 mL")]),
        P(1, "Za koliko gramov moramo povečati maso vode, ker smo uporabili bolj koncentriran etanol?", "za 1,49 g",
          [(None, "Masa 70-% etanola (4,43 g) minus masa 96-% etanola (2,94 g) je voda, ki jo moramo dodati posebej: 1,49 g.")]),
        P(1, "Kolikšna je skupna masa vode za injekcije? Rezultat zapišite v gramih.", "999,69 g",
          [(None, "1000,0 mL vode: 1000 mL · 0,99820 g/mL = 998,20 g"), (None, "skupaj: 998,20 g + 1,49 g = 999,69 g")]),
    ]),
    S("Odmerjanje cetirizina", ["far_racunstvo"],
      "Peroralna raztopina vsebuje 1 mg cetirizinijevega klorida v 1 mL. Steklenica ima 120 mL, priložena je 5-mL merilna žlička z oznako pri 2,5 mL. "
      "Odmerjanje: otroci od 2 do 6 let 2,5 mg dvakrat na dan; od 6 do 12 let 5 mg dvakrat na dan; starejši od 12 let 10 mg enkrat na dan.", [
        P(1, "Koliko mililitrov raztopine na dan lahko zaužije 10 let star otrok?", "10 mL", [(None, "5 mg dvakrat na dan = 10 mg = 10 mL")]),
        P(None, "Recept: Rp./ Cetirizinijev klorid raztopina 1 mg/1 mL; D. lag. No. II (duo); D. s.: 2-krat na dan 1 žlička."),
        P(1, "Koliko miligramov učinkovine na dan zaužije otrok po tem receptu?", "10 mg", [(None, "1 žlička = 5 mL = 5 mg; dvakrat na dan 10 mg")]),
        P(1, "Ali lahko zdravilo po tem receptu jemlje 5 let star otrok? Utemeljite.", "Ne, ker lahko zaužije največ 5 mg (5 mL) na dan.", [(None, "2,5 mg dvakrat na dan = 5 mg; recept predpisuje 10 mg.")]),
        P(1, "Za koliko dni zadošča zdravilo po receptu?", "za 24 dni", [(None, "dve steklenici: 240 mL : 10 mL na dan = 24 dni")]),
    ]),
    S("Suspenzija levotiroksina", ["far_racunstvo", "far_farmacevtske_oblike"],
      "Recept: Rp./ Levotiroksin susp. 0,020 mg/mL 30 mL; M. f. sol. No. III (tres); D. S.: 1,5 mL na 12 ur. Suspenzijo izdelamo iz zdrobljenih tablet in vehikla "
      "Ora Sweet® in Ora Plus® (1 : 1). 1 mL suspenzije tehta 1,1635 g. Tableta vsebuje 0,1 mg levotiroksina in tehta 50,0 mg.", [
        P(1, "Koliko miligramov učinkovine potrebujemo za predpisano suspenzijo?", "1,8 mg", [(None, "3 · 30 mL = 90 mL; 90 mL · 0,020 mg/mL = 1,8 mg")]),
        P(1, "Koliko tablet potrebujemo?", "18 tablet", [(None, "1,8 mg : 0,1 mg = 18")]),
        P(1, "Koliko vehikla moramo dodati zdrobljenim tabletam? Rezultat zapišite v gramih.", "103,82 g (po 51,91 g Ora Sweet in Ora Plus)",
          [(None, "masa suspenzije: 90 mL · 1,1635 g/mL = 104,715 g"), (None, "masa tablet: 18 · 0,050 g = 0,9 g"), (None, "vehikel: 104,715 − 0,9 = 103,82 g")]),
        P(1, "Za koliko dni terapije zadostuje zdravilo?", "za 30 dni", [(None, "1,5 mL na 12 ur = 3 mL na dan; 90 mL : 3 mL = 30 dni"),
                                                                  (None, "Za vse štiri količine za eno stekleničko (0,6 mg, 6 tablet, 34,61 g, 10 dni) priznajo skupaj 2 točki.")]),
    ]),
    S("Standardizacija srebrovega nitrata", ["far_analiza"],
      "0,1 M raztopino AgNO₃ standardiziramo z 0,1242 g NaCl, raztopljenega v 20 mL vode, ob indikatorju fluorescein-Na. Do nastanka rdeče oborine porabimo 19,40 mL titranta.", [
        P(1, "Zapišite in uredite kemijsko reakcijo.", "NaCl + AgNO₃ → AgCl + NaNO₃", ""),
        P(2, "Izračunajte volumetrični faktor raztopine AgNO₃.", "f = 1,0955",
          [(None, "n(NaCl) = 0,1242 g : 58,44 g/mol = 2,125 mmol"), (None, "teoretični volumen 0,1 M AgNO₃: 2,125 mmol : 0,1 mol/L = 21,25 mL"),
           (None, "f = V(teor.) : V(porabljen) = 21,25 : 19,40 = 1,0955")]),
        P(1, "Ali faktor ustreza farmakopejskim zahtevam? Navedite meje.", "Da, faktor 1,0955 je znotraj meja od 0,9000 do 1,1000.", ""),
    ]),
    S("Cink v prehranskem dopolnilu", ["far_analiza"],
      "Vsebina petih kapsul s cinkovim kloridom tehta 2,8003 g. Natehtamo 1,9275 g vzorca, raztopimo v 100 mL vode in dodamo 20 mL 0,1 M EDTA (f = 1,0765). "
      "Presežek retitriramo z 0,1 M MgSO₄ (f = 0,9873) in porabimo 12,3 mL. Največja dovoljena dnevna količina cinka je 15 mg (v eni kapsuli).", [
        P(1, "Zapišite in uredite reakcijo med cinkovim ionom in EDTA.", "H₂Y²⁻ + Zn²⁺ → ZnY²⁻ + 2H⁺", "Reakcija mora biti v ionski obliki in urejena."),
        P(1, "Zapišite in uredite reakcijo, ki poteče med titracijo.", "H₂Y²⁻ + Mg²⁺ → MgY²⁻ + 2H⁺", "Pravilni morajo biti naboji."),
        P(2, "Izračunajte maso cinka v eni kapsuli.", "17,83 mg",
          [(None, "dodana EDTA: 20 mL · 1,0765 = 21,53 mL 0,1 M; porabljen MgSO₄: 12,3 mL · 0,9873 = 12,14 mL"),
           (None, "z Zn je zreagiralo 21,53 − 12,14 = 9,39 mL 0,1 M EDTA = 0,9386 mmol"), (None, "m(Zn v vzorcu) = 0,9386 mmol · 65,38 mg/mmol = 61,37 mg"),
           (None, "ena kapsula: 2,8003 g : 5 = 0,5601 g; m(Zn) = 61,37 mg · 0,5601 : 1,9275 = 17,83 mg")]),
        P(1, "Ali kapsula ustreza predpisom o vsebnosti cinka? Utemeljite.", "Ne, vsebuje 17,83 mg cinka, kar je več od dovoljenih 15 mg.", ""),
    ]),
    S("Kalcij v multivitaminu", ["far_analiza"],
      "Dve tableti raztopimo v 250 mL vode, odpipetiramo 50 mL in dodamo oksalno kislino. Kalcijev oksalat filtriramo, speremo in žarimo do CaO. "
      "Prazen lonček tehta 26,6002 g, lonček z oborino 27,0134 g.", [
        P(1, "Izračunajte gravimetrični faktor.", "f = 0,7147", [(None, "f = M(Ca) : M(CaO) = 40,08 : 56,08 = 0,7147")]),
        P(3, "Koliko miligramov kalcija vsebuje ena tableta?", "738,28 mg",
          [(None, "m(CaO) = 27,0134 − 26,6002 = 0,4132 g; m(Ca v 50 mL) = 0,4132 · 0,7147 = 0,29531 g"),
           (None, "v 250 mL: 0,29531 · 5 = 1,47656 g (dve tableti)"), (None, "ena tableta: 1476,56 mg : 2 = 738,28 mg"),
           (None, "Rezultat mora biti v miligramih.")]),
    ]),
]
