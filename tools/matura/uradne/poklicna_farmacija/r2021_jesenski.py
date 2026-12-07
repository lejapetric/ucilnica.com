# Farmacija, poklicna matura, jesenski rok 2021 (P212-F401-1-1). Naloge RIC, rešitve po navodilih za ocenjevanje
# P212-F401-1-3; razlage so naše.
LETO, ROK = 2021, "jesenski"
DATUM = "torek, 31. avgust 2021"
MINUT = 90
TOCKE = (34,)
PRIPOMOCKI = "Dovoljeni sta numerično žepno računalo in priloga s periodnim sistemom. Pri vsaki nalogi mora biti jasno predstavljena pot do rezultata, rezultat mora imeti enoto."
RIC = {
    "pola": "https://www.ric.si/mma/P212-F401-1-1.pdf/2022040609310447/?m=1649230264",
    "ocenjevanje": "https://www.ric.si/mma/P212-F401-1-3.pdf/2022040609310482/?m=1649230264",
}

NALOGE = [
    K("far_racunstvo", 4,
      "100,0 g razkužila vsebuje 65,0 g izopropilnega alkohola v prečiščeni vodi. Dodamo benzalkonijev klorid tako, da je njegov končni masni odstotek 0,03 %. "
      "Koliko gramov vode, izopropilnega alkohola in benzalkonijevega klorida potrebujete za 2,5 kg razkužila?",
      "1625,00 g izopropanola, 0,75 g benzalkonijevega klorida in 874,25 g vode",
      [(None, "izopropanol: 2500 · 0,65 = 1625,00 g; benzalkonijev klorid: 2500 · 0,0003 = 0,75 g"), (None, "voda: 2500 − 1625,00 − 0,75 = 874,25 g")]),
    S("Triturirani prašek", ["far_racunstvo", "far_farmacevtske_oblike"], "", [
        P(2, "Koliko gramov učinkovine in laktoze potrebujete za 6,0 g 20-% trituriranega praška?", "1,2 g učinkovine in 4,8 g laktoze", [(None, "6,0 · 0,20 = 1,2 g; 6,0 − 1,2 = 4,8 g")]),
        P(3, "Koliko triturata in ostalih sestavin potrebujete za: Rp./ Medicamenti 0,015; Chinini hydrochloridum 0,03; Lactosi q. s.; M. f. plv.; Da tales doses No. XXX? En prašek ima 0,3 g.",
          "2,25 g triturata, 0,9 g kininijevega klorida in 5,85 g laktoze",
          [(None, "učinkovina: 30 · 0,015 = 0,45 g → 0,45 : 0,20 = 2,25 g triturata; kinin: 30 · 0,03 = 0,9 g"),
           (None, "vsi praški: 30 · 0,3 = 9,0 g; laktoza: 9,0 − 2,25 − 0,9 = 5,85 g")]),
    ]),
    S("Priprava 70-% etanola", ["far_racunstvo"], "Potrebujemo 200 g 70-% (V/V) etanola.", [
        P(None, tabela(["% V/V etanol", "% m/m etanol", "gostota (kg/m³)"], [["96,0", "93,84", "807,42"], ["70,0", "62,39", "885,56"]])),
        P(2, "Koliko gramov vode in 96-% etanola potrebujete?", "67,03 g vode in 132,97 g 96-% etanola",
          [(None, "čisti etanol: 200 · 0,6239 = 124,78 g; 96-%: 124,78 : 0,9384 = 132,97 g; voda: 200 − 132,97 = 67,03 g")]),
        P(2, "Kolikšen je volumen nastale zmesi?", "225,85 mL", [(None, "200 g : 0,88556 g/mL = 225,85 mL")]),
    ]),
    S("Amoksicilin za dojenčka", ["far_racunstvo"],
      "Običajni odmerek amoksicilina za otroke pod 40 kg je 40 do 90 mg/kg na dan v dveh ali treh odmerkih; največji je 100 mg/kg na dan.", [
        P(1, "Kakšni so običajni odmerki za otroka s 6 kg?", "240 do 540 mg na dan", [(None, "6 · 40 = 240 mg; 6 · 90 = 540 mg")]),
        P(1, "Kakšen je dejanski odmerek po receptu: amoksicilin sirup 250 mg/5 mL; 3-x/dan 1 žlička (5 mL)?", "750 mg na dan (250 mg enkratno)", [(None, "3 · 250 mg = 750 mg")]),
        P(1, "Ali lahko 6 kg težkemu otroku izdamo zdravilo?", "Ne, 750 mg presega največji odmerek 600 mg na dan.", [(None, "6 · 100 = 600 mg; primerjati moramo s 600 mg, ne s 540 mg")]),
        P(1, "Koliko odmerkov je v 100 mL?", "20 odmerkov", [(None, "100 : 5 = 20")]),
    ]),
    S("Enalapril iz tablet", ["far_racunstvo", "far_farmacevtske_oblike"],
      "Rp./ Enalaprili suspensio 2 mg/mL 40,0 mL; M. f. susp.; D. s.: 1-x/dan 1 žlička. Uporabimo tablete z 20 mg enalaprila (masa 185 mg), podlaga je Ora Sweet® in Ora Plus® 1 : 1.", [
        P(2, "Koliko tablet potrebujete?", "4 tablete", [(None, "40,0 · 2 = 80 mg; 80 : 20 = 4")]),
        P(2, "Koliko gramov Ora Sweet® in Ora Plus® potrebujete? 1 mL suspenzije tehta 1,1635 g.", "22,9 g Ora Sweet® in 22,9 g Ora Plus®",
          [(None, "suspenzija: 40,0 · 1,1635 = 46,54 g; tablete 4 · 0,185 = 0,74 g; podlaga 45,80 g, po 22,9 g vsake")]),
    ]),
    S("Ambroksol, nevodna titracija", ["far_analiza"],
      "5 tablet z ambroksolom (C₁₃H₁₈Br₂N₂O) uprašimo in v bučki dopolnimo z etilendiaminom do 25 mL. 20 mL titriramo z 0,05 M tetrabutilamonijevim hidroksidom (f = 0,9903); porabimo 6,4 mL. "
      "Ambroksol ima eno kislinsko skupino.", [
        P(1, "Zapišite množinsko razmerje med reaktantoma.", "n(ambroksol) : n(C₁₆H₃₆NOH) = 1 : 1", ""),
        P(3, "Koliko miligramov ambroksola je v tableti?", "29,95 mg",
          [(None, "n = 6,4 · 0,05 · 0,9903 = 0,3169 mmol; m = 0,3169 · 378,1 = 119,82 mg v 20 mL"), (None, "v 25 mL: 119,82 · 25 : 20 = 149,77 mg; v tableti 149,77 : 5 = 29,95 mg")]),
    ]),
    S("Kalcijev glukonat v injekciji", ["far_analiza"],
      "2,00 mL injekcijske raztopine kalcijevega glukonata (C₁₂H₂₂O₁₄Ca · H₂O) razredčimo, dodamo 15,00 mL 0,1 M EDTA (f = 1,0009), naalkalimo do pH 12 in preostalo EDTA titriramo z 0,1 M MgSO₄ "
      "(f = 1,0873); porabimo 9,92 mL.", [
        P(1, "Zapišite in uredite reakcijo med Ca²⁺ in EDTA.", "Ca²⁺ + H₂Y²⁻ → CaY²⁻ + 2H⁺", "Reakcija mora biti v ionski obliki."),
        P(1, "Koliko mg kalcijevega glukonata je v vzorcu?", "189,55 mg",
          [(None, "EDTA: 15,00 · 0,1 · 1,0009 = 1,5014 mmol; MgSO₄: 9,92 · 0,1 · 1,0873 = 1,0786 mmol; razlika 0,4228 mmol"), (None, "m = 0,4228 · 448,4 = 189,55 mg")]),
        P(1, "Koliko molov kalcija je v ampuli z 10 mL?", "0,0021135 mol", [(None, "0,4227 mmol · 5 = 2,1135 mmol")]),
        P(2, "Koliko miligramov kalcija je v ampuli?", "84,71 mg", [(None, "2,1135 mmol · 40,08 = 84,71 mg")]),
    ]),
    S("Magnezijev citrat, gravimetrija", ["far_analiza"],
      "Šumeča tableta z magnezijevim citratom (C₆H₆MgO₇) tehta 2,3791 g. 0,565 g tabletne mase raztopimo, obarjamo in žarimo do Mg₂P₂O₇; masa žarine je 0,2174 g.", [
        P(2, "Izračunajte gravimetrični faktor.", "razmerje 2 : 1; F_g = 1,9268", [(None, "F_g = 2 · 214,4 : 222,55 = 1,9268")]),
        P(2, "Koliko gramov magnezijevega citrata je v tableti?", "1,7639 g",
          [(None, "v vzorcu: 0,2174 · 1,9268 = 0,41889 g"), (None, "v tableti: 0,41889 · 2,3791 : 0,565 = 1,7639 g")]),
    ]),
]
