# Farmacija, poklicna matura, jesenski rok 2022 (P222-F401-1-1). Naloge RIC, rešitve po navodilih za ocenjevanje
# P222-F401-1-3; razlage so naše.
LETO, ROK = 2022, "jesenski"
DATUM = "sreda, 31. avgust 2022"
MINUT = 90
TOCKE = (34,)
PRIPOMOCKI = "Dovoljeni sta numerično žepno računalo in priloga s periodnim sistemom. Pri vsaki nalogi mora biti jasno predstavljena pot do rezultata, rezultat mora imeti enoto."
RIC = {
    "pola": "https://www.ric.si/mma/P222-F401-1-1.pdf/2023040412410806/?m=1680604868",
    "ocenjevanje": "https://www.ric.si/mma/P222-F401-1-3.pdf/2023040412410840/?m=1680604868",
}

NALOGE = [
    K("far_racunstvo", 4,
      "Rp./ Erythromycini sol. 4-% 150,0 g; M. f. sol.; D. t. lag. No. I. Eritromicin raztapljamo v zmesi: etanol 96-% (V/V) 45,0 g, prečiščena voda ad 100,0 g. "
      "Stabilnost povečamo z 0,3 % brezvodne citronske kisline. Koliko gramov eritromicina, citronske kisline in obeh topil potrebujete?",
      "6,0 g eritromicina, 0,45 g brezvodne citronske kisline, 64,60 g 96-% etanola in 78,95 g prečiščene vode",
      [(None, "eritromicin: 150,0 · 0,04 = 6,0 g; citronska kislina: 150,0 · 0,003 = 0,45 g"),
       (None, "topila: 150,0 − 6,45 = 143,55 g; etanol 143,55 · 0,45 = 64,60 g; voda 143,55 − 64,60 = 78,95 g")]),
    S("Mazilo s tretinoinom", ["far_racunstvo", "far_farmacevtske_oblike"],
      "Receptura 2-% mazila s tretinoinom: tretinoin 2,0 g; butilhidroksitoluen 0,04 g; beli vazelin do 100,0 g.", [
        P(3, "Butilhidroksitoluen vgradite z 10-% recepturno olajšavo. Koliko tretinoina, olajšave in vazelina potrebujete za 150,00 g mazila?",
          "3,0 g tretinoina, 0,60 g recepturne olajšave butilhidroksitoluena in 146,40 g belega vazelina",
          [(None, "tretinoin: 2,0 · 1,5 = 3,0 g; BHT: 0,04 · 1,5 = 0,06 g → 0,06 : 0,10 = 0,60 g olajšave"), (None, "vazelin: 150,00 − 3,0 − 0,60 = 146,40 g")]),
        P(2, "Koliko 2-% mazila s tretinoinom potrebujemo za: Rp./ Tretinoin 0,025; Vaselinum album ad 100,0?", "1,25 g", [(None, "0,025 g : 0,02 = 1,25 g mazila")]),
    ]),
    S("Etanolna raztopina joda", ["far_racunstvo"],
      "Recept: Iodum 2,5 g; Kalii iodidum 2,5 g; Aqua purificata 28,5 g; Aethanolum (90-% V/V) 66,5 g. Namesto 90-% etanola uporabimo 96-% etanol in vodo.", [
        P(None, tabela(["% V/V etanol", "% m/m etanol", "gostota (g/mL)"], [["96,0", "93,84", "0,80742"], ["90,0", "85,66", "0,82918"]])),
        P(1, "Koliko gramov 96-% etanola potrebujete namesto 90-%?", "60,70 g", [(None, "čisti etanol: 66,5 · 0,8566 = 56,96 g; 56,96 : 0,9384 = 60,70 g")]),
        P(1, "Kolikim mililitrom ustreza ta masa?", "75,18 mL", [(None, "60,70 : 0,80742 = 75,18 mL")]),
        P(1, "Koliko gramov vode potrebujete za recept?", "34,3 g", [(None, "28,5 g + (66,5 − 60,70) g = 34,3 g")]),
        P(1, "Napišite odgovore na vsa vprašanja.", "Potrebujemo 60,70 g (75,18 mL) 96-% etanola in 34,3 g vode.", ""),
    ]),
    S("Loratadin", ["far_racunstvo", "far_otc_prebavila_dihala"],
      "5 mL sirupa vsebuje 5,0 mg loratadina, steklenička ima 120 mL. Odrasli in otroci nad 12 let: 10 mL enkrat na dan. Otroci od 2 do 12 let: nad 30 kg 10 mL, 30 kg in manj 5 mL enkrat na dan. "
      "Ne za otroke, mlajše od 2 let.", [
        P(1, "Koliko miligramov na dan lahko zaužije 8 let star otrok s 23 kg?", "5 mg", [(None, "30 kg in manj: 5 mL = 5 mg")]),
        P(1, "Kolikšen je dnevni odmerek po receptu: 1-x/dan 1,5 žličke (žlička 5 mL)?", "7,5 mg", [(None, "7,5 mL = 7,5 mg")]),
        P(1, "Ali lahko 3 leta staremu otroku s 14 kg izdamo zdravilo po tem receptu?", "Ne, ker 7,5 mg na dan presega dovoljenih 5,0 mg na dan.", ""),
        P(1, "Koliko odmerkov je v steklenički, če sirup jemlje 14-letnik po receptu?", "16 odmerkov", [(None, "120 mL : 7,5 mL = 16")]),
    ]),
    S("Praški s klonazepamom", ["far_racunstvo", "far_farmacevtske_oblike"],
      "Recept za 1 leto starega otroka: Rp./ klonazepam tbl. a 0,5 mg; D. tal. scat. No. II (duo); S.: 3-x/dan 1 tableta. Škatlica ima 50 tablet. Izdelamo praške (0,1 g) iz tablet za odrasle z 2,0 mg "
      "učinkovine (masa tablete 230 mg).", [
        P(1, "Koliko miligramov učinkovine morajo vsebovati vsi praški?", "50 mg", [(None, "2 · 50 = 100 praškov · 0,5 mg = 50 mg")]),
        P(1, "Koliko tablet za odrasle potrebujete?", "25 tablet", [(None, "50 : 2,0 = 25")]),
        P(1, "Koliko gramov laktoze potrebujete?", "4,25 g", [(None, "100 · 0,1 g = 10,0 g; tablete 25 · 0,230 = 5,75 g; laktoza 10,0 − 5,75 = 4,25 g")]),
        P(1, "Za koliko dni zadoščajo praški?", "za 33,3 dneva", [(None, "100 : 3 = 33,3")]),
    ]),
    S("Norfloksacin", ["far_analiza"],
      "Povprečna tableta tehta 0,6928 g. 0,5082 g uprašene zmesi raztopimo v brezvodni ocetni kislini in titriramo z 0,1 M HClO₄ (f = 1,0084); porabimo 9,2 mL, slepi poskus 0,2 mL. "
      "Norfloksacin (C₁₆H₁₈FN₃O₃) reagira z eno bazično skupino.", [
        P(1, "Zapišite množinsko razmerje med reaktantoma.", "n(norfloksacin) : n(HClO₄) = 1 : 1", ""),
        P(3, "Koliko miligramov učinkovine je v tableti?", "395,09 mg",
          [(None, "n = (9,2 − 0,2) · 0,1 · 1,0084 = 0,9076 mmol; m = 0,9076 · 319,33 = 289,81 mg"), (None, "v tableti: 289,81 · 0,6928 : 0,5082 = 395,09 mg"),
           (None, "Brez slepega poskusa (403,87 mg) priznajo 2 točki.")]),
    ]),
    S("Magnezijev hidroksid", ["far_analiza"],
      "Vzorec ustreza, če vsebuje 95,0 do 100,5 % Mg(OH)₂. 0,1507 g vzorca raztopimo v 50 mL 0,1 M HCl (f = 1,0760), presežek titriramo z 0,1 M NaOH (f = 0,9670) ob metiloranžu; porabimo 6,43 mL.", [
        P(1, "Zapišite in uredite reakcijo pri raztapljanju Mg(OH)₂ v HCl.", "Mg(OH)₂ + 2HCl → MgCl₂ + 2H₂O", ""),
        P(1, "Zapišite reakcijo pri titraciji.", "HCl + NaOH → NaCl + H₂O", ""),
        P(2, "Koliko miligramov Mg(OH)₂ vsebuje vzorec?", "138,75 mg",
          [(None, "HCl: 50 · 0,1 · 1,0760 = 5,380 mmol; NaOH: 6,43 · 0,1 · 0,9670 = 0,622 mmol; z Mg(OH)₂ 4,758 mmol HCl"),
           (None, "n(Mg(OH)₂) = 4,758 : 2 = 2,379 mmol; m = 2,379 · 58,32 = 138,75 mg")]),
        P(1, "Ali vzorec ustreza farmakopeji?", "Ne, vsebuje 92,08 %, kar je manj od 95,0 %.", ""),
    ]),
    S("Saharin v tabletah", ["far_analiza"],
      "Vzorec 5 tablet tehta 1,204 g. Žveplo v saharinu (C₇H₅NO₃S) oksidiramo do SO₄²⁻ in oborimo z Ba(NO₃)₂; masa BaSO₄ je 0,5341 g.", [
        P(1, "Izračunajte gravimetrični faktor.", "F_g = 0,7850", [(None, "F_g = M(C₇H₅NO₃S) : M(BaSO₄) = 183,18 : 233,39 = 0,7850")]),
        P(1, "Izračunajte maso saharina v eni tableti.", "83,85 mg", [(None, "0,5341 · 0,7850 = 0,41927 g v 5 tabletah; 83,85 mg v eni")]),
        P(1, "Deklarirano je 35 % saharina v tableti, dovoljeno odstopanje 5 %. Izračunajte dovoljeni razpon mas.", "80,07 do 88,49 mg",
          [(None, "tableta: 1,204 : 5 = 0,2408 g; 35 % = 84,28 mg; ±5 %: 80,07 do 88,49 mg")]),
        P(1, "Ali je količina saharina v mejah?", "Da, 83,85 mg je znotraj dovoljenega intervala.", ""),
    ]),
]
