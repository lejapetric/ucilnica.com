# Farmacija, poklicna matura, jesenski rok 2025 (P252-F401-1-1). Naloge RIC, rešitve po navodilih za ocenjevanje
# P252-F401-1-3; razlage so naše. Strukturni formuli pri 8. nalogi sta opisani z besedilom.
LETO, ROK = 2025, "jesenski"
DATUM = "torek, 26. avgust 2025"
MINUT = 90
TOCKE = (34,)
PRIPOMOCKI = "Dovoljeni sta numerično žepno računalo in priloga s periodnim sistemom. Pri vsaki nalogi mora biti jasno predstavljena pot do rezultata, rezultat mora imeti enoto."
RIC = {
    "pola": "https://www.ric.si/mma/P252-F401-1-1.pdf/2026040909045334/?m=1775718293",
    "ocenjevanje": "https://www.ric.si/mma/P252-F401-1-3.pdf/2026040909045377/?m=1775718293",
}

NALOGE = [
    K("far_racunstvo", 4,
      "Recept je za izdelavo desetih praškov proti gripi: Rp./ Paracetamolum 1,0; Propyphenazonum 0,5; Chinini hydrochloridum 0,3; Coffeinum 0,2; M. f. plv.; "
      "Div. in dos. aequal. No X (decem); D. s.: 1 prašek ob bolečinah. Izračunajte količine sestavin za petintrideset praškov.",
      "3,5 g paracetamola, 1,75 g propifenazona, 1,05 g kininijevega klorida in 0,7 g kofeina",
      [(None, "»Div. in dos. aequal. No X« pomeni, da je napisana količina za vseh 10 praškov skupaj (razdeli na enake dele)."),
       (None, "Za 35 praškov pomnožimo z 35 : 10 = 3,5: 1,0 · 3,5 = 3,5 g; 0,5 · 3,5 = 1,75 g; 0,3 · 3,5 = 1,05 g; 0,2 · 3,5 = 0,7 g")]),
    K("far_racunstvo", 5,
      "Izdelati moramo 30,0 g hidrofilne kreme s koncentracijo metoksalena 0,0006 %. Uporabimo 0,006-% triturirano mazilo z metoksalenom, ki ga vgradimo v mazilno podlago "
      "s sestavo: osnovna krema 40,0 g; propilenglikol 10,0 g; prečiščena voda do 100,0 g. Koliko gramov trituriranega mazila, osnovne kreme, propilenglikola in vode potrebujete?",
      "3,0 g trituriranega mazila, 10,8 g osnovne kreme, 2,7 g propilenglikola in 13,5 g prečiščene vode",
      [(None, "metoksalen: 30,0 g · 0,000006 = 0,00018 g; triturirano mazilo: 0,00018 g : 0,00006 = 3,0 g"),
       (None, "podlage je 30,0 − 3,0 = 27,0 g: osnovna krema 27,0 · 0,40 = 10,8 g, propilenglikol 27,0 · 0,10 = 2,7 g, voda 27,0 · 0,50 = 13,5 g")]),
    S("Etanol za kamilično tinkturo", ["far_racunstvo"], "Za pripravo kamilične tinkture moramo pripraviti 250,0 mL 70-% V/V etanola.", [
        P(None, tabela(["% V/V etanol", "% m/m etanol", "gostota (kg/m³)"], [["96,0", "93,84", "807,42"], ["70,0", "62,39", "885,56"]])),
        P(1, "Koliko tehta 250,0 mL 70-% V/V etanola? Rezultat izrazite v gramih.", "221,39 g", [(None, "m = 250,0 mL · 0,88556 g/mL = 221,39 g")]),
        P(3, "Koliko gramov 96-% V/V etanola in koliko gramov vode potrebujemo? Napišite odgovor.", "147,19 g 96-% etanola in 74,20 g vode",
          [(None, "čisti etanol: 221,39 g · 0,6239 = 138,13 g"), (None, "96-% etanol: 138,13 g : 0,9384 = 147,19 g"), (None, "voda: 221,39 − 147,19 = 74,20 g")]),
    ]),
    S("Dimenhidrinat", ["far_racunstvo", "far_otc_prebavila_dihala"],
      "Tablete vsebujejo 50 mg dimenhidrinata. Odrasli in otroci nad 12 let: začetni odmerek 1 tableta, potem 1 do 2 tableti trikrat na dan, ne več kot 8 tablet na dan. "
      "Otroci od 6 do 12 let: ½ do 1 tableta trikrat na dan, ne več kot 3 tablete na dan.", [
        P(1, "Največ koliko miligramov učinkovine lahko zaužije odrasla oseba naenkrat?", "100 mg", [(None, "2 tableti · 50 mg = 100 mg")]),
        P(1, "Koliko miligramov učinkovine na dan zaužije oseba po receptu: Rp./ dimenhidrinat tbl. 50 mg; D. scat. No. I; D. s.: 3-x/dan 2 tableti?", "300 mg",
          [(None, "3 · 2 · 50 mg = 300 mg")]),
        P(1, "Ali lahko 6 let staremu otroku izdamo zdravilo po tem receptu? Utemeljite.", "Ne, ker lahko zaužije največ 50 mg naenkrat oziroma 150 mg na dan.",
          [(None, "Recept predpisuje 100 mg naenkrat in 300 mg na dan.")]),
        P(1, "Največ koliko miligramov učinkovine na dan lahko zaužije 11 let star otrok?", "150 mg", [(None, "3 tablete · 50 mg = 150 mg")]),
    ]),
    S("Deksametazon iz ampul", ["far_racunstvo", "far_farmacevtske_oblike"],
      "Rp./ Dexamethasoni solutio 1 mg/mL 40,0 mL; M. f. susp.; D. lag. No. III (tres); D. s.: 1-x/dan 1 žlička. Učinkovine nimamo, zato uporabimo ampule: ena ampula vsebuje 1 mL raztopine "
      "z 4 mg/mL deksametazona. Podlaga je enostavni sirup.", [
        P(2, "Koliko ampul potrebujemo za izdelavo zdravila?", "30 ampul",
          [(None, "deksametazon: 3 · 40,0 mL · 1 mg/mL = 120 mg; ampule: 120 mg : 4 mg = 30"), (None, "Pravilen izračun za eno stekleničko (10 ampul) prinese 1 točko.")]),
        P(2, "Koliko gramov enostavnega sirupa potrebujemo? 1 mL raztopine iz ampul tehta 1,0 g, 1 mL pripravljene suspenzije tehta 1,225 g.", "117,0 g",
          [(None, "masa zdravila: 120 mL · 1,225 g/mL = 147,0 g"), (None, "sirup: 147,0 g − 30 · 1,0 g = 117,0 g (za eno stekleničko 39,0 g)")]),
    ]),
    S("Omeprazol", ["far_analiza"],
      "Substanca je ustrezna, če vsebuje od 99,0 do 101,0 % omeprazola (C₁₇H₁₉N₃O₃S, ena kislinska skupina). 0,2506 g vzorca raztopimo v vodi in etanolu ter titriramo z 0,1 M NaOH (f = 0,9927); porabimo 7,25 mL.", [
        P(1, "Zapišite množinsko razmerje med reaktantoma.", "n(omeprazol) : n(NaOH) = 1 : 1", "Ena kislinska skupina odda en proton enemu OH⁻."),
        P(2, "Izračunajte masni odstotek omeprazola v vzorcu.", "99,20 %",
          [(None, "n(NaOH) = 7,25 mL · 0,1 M · 0,9927 = 0,7197 mmol"), (None, "m = 0,7197 mmol · 345,42 mg/mmol = 248,59 mg = 0,24859 g"),
           (None, "w = 0,24859 : 0,2506 = 99,20 %")]),
        P(1, "Ali vzorec ustreza farmakopeji? Utemeljite.", "Da, 99,20 % je med 99,0 in 101,0 %.", ""),
    ]),
    S("Aluminijev klorid v tekočini proti potenju", ["far_analiza"],
      "0,500 g vzorca redčimo do 25 mL. 20 mL raztopine dodamo 25 mL 0,1 M EDTA in uravnamo pH. Presežek EDTA titriramo z 0,1 M ZnSO₄ (f = 1,0098) in porabimo 21,74 mL; "
      "za slepi preizkus porabimo 24,90 mL ZnSO₄.", [
        P(1, "Napišite razmerje med reaktanti pri obeh reakcijah.", "n(AlCl₃ · 6H₂O) : n(EDTA) = 1 : 1 in n(ZnSO₄) : n(EDTA) = 1 : 1",
          "EDTA tvori z vsakim kovinskim ionom kompleks 1 : 1, ne glede na naboj iona."),
        P(2, "Koliko miligramov AlCl₃ · 6H₂O je v vzorcu?", "96,30 mg",
          [(None, "razlika s slepim preizkusom: 24,90 − 21,74 = 3,16 mL; n = 3,16 · 0,1 · 1,0098 = 0,3191 mmol (v 20 mL)"),
           (None, "v 25 mL: 0,3191 · 25 : 20 = 0,3989 mmol; m = 0,3989 mmol · 241,43 mg/mmol = 96,30 mg"),
           (None, "Brez upoštevanja slepega preizkusa (91,95 mg) priznajo 1 točko.")]),
        P(2, "Izračunajte masni delež AlCl₃ · 6H₂O v tekočini.", "19,26 %", [(None, "w = 96,30 mg : 500 mg = 19,26 %")]),
    ]),
    S("Diklofenak, gravimetrija", ["far_analiza"],
      "Diklofenak (C₁₄H₁₁Cl₂NO₂) določamo z obarjanjem z bakrovim acetatom. Na sliki (opis) je struktura oborine: bakrov ion, na katerega sta vezana dva diklofenakatna aniona.", [
        P(1, "Določite množinsko razmerje med diklofenakom in produktom.", "n(diklofenak) : n(produkt) = 2 : 1", ""),
        P(1, "Izračunajte gravimetrični faktor. M(produkta) = 687,826 g/mol.", "F_g = 0,8611", [(None, "F_g = 2 · 296,15 : 687,826 = 0,8611")]),
        P(2, "Povprečna masa tablet je 0,1058 g. 0,8592 g tabletne mase raztopimo, učinkovino oborimo in produkt stehtamo: 0,4527 g. Koliko miligramov diklofenaka je v eni tableti?", "48,00 mg",
          [(None, "v vzorcu: 0,4527 g · 0,8611 = 0,38982 g"), (None, "v tableti: 0,38982 g · 0,1058 : 0,8592 = 0,04800 g = 48,00 mg")]),
    ]),
]
