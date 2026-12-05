# Farmacija, poklicna matura, zimski rok 2023 (P233-F401-1-1, 2. februar 2024). Naloge RIC, rešitve po navodilih
# za ocenjevanje P233-F401-1-3; razlage so naše.
LETO, ROK = 2023, "zimski"
DATUM = "petek, 2. februar 2024"
MINUT = 90
TOCKE = (34,)
PRIPOMOCKI = "Dovoljeni sta numerično žepno računalo in priloga s periodnim sistemom. Pri vsaki nalogi mora biti jasno predstavljena pot do rezultata, rezultat mora imeti enoto."
RIC = {
    "pola": "https://www.ric.si/mma/P233-F401-1-1.pdf/20240407130356/?m=1712487836",
    "ocenjevanje": "https://www.ric.si/mma/P233-F401-1-3.pdf/20240407130357/?m=1712487836",
}

NALOGE = [
    S("Fosfatni praški", ["far_racunstvo"], "", [
        P(1, "Na voljo imamo 2,00 g kalijevega dihidrogenfosfata. Kolikšno maso praškaste zmesi (Kalii dihydrogenophosphas 0,625 g; Dinatrii phosphas dihydricus 0,375 g) lahko pripravimo?", "3,20 g",
          [(None, "KH₂PO₄ je 0,625 g od 1,000 g zmesi; 2,00 g : 0,625 = 3,20 g zmesi")]),
        P(3, "Koliko posameznih sestavin potrebujemo po predpisu: Rp./ Kalii dihydrogenophosphas 0,1875; Dinatrii phosphas dihydricus ad 0,30; M. f. plv.; D. tal. dos. No. XX (viginti)?",
          "3,75 g kalijevega dihidrogenfosfata in 2,25 g dinatrijevega fosfata dihidrata",
          [(None, "D. tal. dos. pomeni, da je napisano za en prašek; izdelamo 20 praškov."), (None, "20 · 0,1875 = 3,75 g; 20 · (0,30 − 0,1875) = 2,25 g")]),
    ]),
    S("Krema z eritromicinom", ["far_racunstvo", "far_farmacevtske_oblike"], "", [
        P(2, "Koliko gramov eritromicina in vode potrebujete za 12,0 g 15-% recepturne olajšave?", "1,8 g eritromicina in 10,2 g vode", [(None, "12,0 · 0,15 = 1,8 g; 12,0 − 1,8 = 10,2 g")]),
        P(3, "Eritromicin nadomestite s 15-% recepturno olajšavo z vodo. Koliko posameznih sestavin potrebujete za: Erythromycin 1,2 g; Basic creme 50,0 g; Acidum citricum 0,04 g; "
             "Propylenglycol 10,0 g; Aqua ad iniectabilia ad 100,0 g?",
          "8 g recepturne olajšave eritromicina, 50,0 g osnovne kreme, 0,04 g citronske kisline, 10,0 g propilenglikola in 31,96 g vode",
          [(None, "olajšava: 1,2 g : 0,15 = 8,0 g (vsebuje že 6,8 g vode)"), (None, "voda: 100,0 − 8,0 − 50,0 − 0,04 − 10,0 = 31,96 g")]),
    ]),
    S("Etanol za rastlinski izvleček", ["far_racunstvo"], "Potrebujemo 70-% (V/V) etanol, na voljo je 1,00 L 96-% (V/V) etanola.", [
        P(None, tabela(["% V/V etanol", "% m/m etanol", "gostota (kg/m³)"], [["96,0", "93,84", "807,42"], ["70,0", "62,39", "885,56"]])),
        P(1, "Kolikšno maso 70-% etanola lahko izdelamo?", "1214,43 g",
          [(None, "96-% etanol: 1000 mL · 0,80742 = 807,42 g; čistega etanola 807,42 · 0,9384 = 757,68 g"), (None, "70-%: 757,68 : 0,6239 = 1214,43 g")]),
        P(1, "Kolikšen volumen 70-% etanola dobimo?", "1371,37 mL", [(None, "1214,43 g : 0,88556 g/mL = 1371,37 mL")]),
        P(2, "Koliko mililitrov vode moramo dodati (1,00 g/mL)?", "407,01 mL",
          [(None, "1214,43 − 807,42 = 407,01 g = 407,01 mL"), (None, "Volumni se ne seštevajo: 1000 mL + 407 mL da samo 1371 mL (kontrakcija).")]),
    ]),
    S("Sirup z butamiratom", ["far_racunstvo", "far_otc_prebavila_dihala"],
      "5 mL sirupa vsebuje 7,5 mg butamiratijevega citrata, steklenička ima 200 mL. Zdravilo se ne sme jemati dlje kot en teden. Odmerki: otroci od 3 do 6 let 5 mL 3-krat na dan; "
      "od 6 do 12 let 10 mL 3-krat na dan; mladostniki nad 12 let 15 mL 3-krat na dan; odrasli 15 mL 4-krat na dan.", [
        P(1, "Koliko miligramov učinkovine na dan zaužije 10 let star otrok?", "45 mg", [(None, "3 · 10 mL = 30 mL; 30 mL · 7,5 mg/5 mL = 45 mg")]),
        P(1, "Kolikšen je dnevni odmerek po receptu: 3-x/dan 1 žlička (5 mL)?", "22,5 mg", [(None, "3 · 7,5 mg = 22,5 mg")]),
        P(1, "Ali lahko 2 leti staremu otroku izdamo zdravilo po tem receptu?", "Ne, navodila veljajo samo za otroke, starejše od 3 let.", ""),
        P(1, "Koliko sirupa ostane, če ga odrasla oseba jemlje 3 dni po navodilih?", "20 mL", [(None, "3 dni · 4 · 15 mL = 180 mL; 200 − 180 = 20 mL")]),
    ]),
    K("far_racunstvo", 4,
      "Koliko gramov metronidazola in trde masti potrebujete za vaginalne globule: Rp./ Metronidazol 500 mg; Adeps solidus q. s.; M. f. glob. vag.; D. t. dos. No. X (decem)? "
      "Globule vlivamo, globula brez učinkovine tehta 3,1 g, faktor izpodrivanja metronidazola je 0,68, pri vlivanju je 30 % izgub.",
      "13 globul: 6,50 g metronidazola in 35,88 g trde masti",
      [(None, "10 globul + 30 % = 13 globul"), (None, "metronidazol: 13 · 0,500 g = 6,50 g"),
       (None, "trda mast: 13 · 3,1 g − 6,50 g · 0,68 = 40,30 − 4,42 = 35,88 g")]),
    S("Meflokin v tabletah", ["far_analiza"],
      "Tablete vsebujejo meflokinijev klorid (C₁₇H₁₇ClF₆N₂O, ena bazična skupina). Povprečna tableta tehta 0,3481 g. 0,5791 g tabletne zmesi raztopimo v brezvodni mravljični kislini z acetanhidridom "
      "in titriramo z 0,1 M HClO₄ (f = 0,9853); porabimo 10,3 mL. Slepi poskus porabi 0,15 mL.", [
        P(1, "Zapišite množinsko razmerje med reaktantoma.", "n(meflokinijev klorid) : n(HClO₄) = 1 : 1", ""),
        P(3, "Koliko miligramov učinkovine je v tableti?", "249,34 mg",
          [(None, "n = (10,3 − 0,15) · 0,1 · 0,9853 = 1,0001 mmol; M = 414,77 g/mol; v vzorcu 414,81 mg"),
           (None, "v tableti: 414,81 · 0,3481 : 0,5791 = 249,34 mg"), (None, "Brez slepega poskusa (253,03 mg) priznajo 2 točki.")]),
    ]),
    S("Kalcijev karbonat v kapsulah", ["far_analiza"],
      "Povprečna vsebina kapsule je 0,7193 g. 0,5675 g vzorca dodamo 25 mL 0,5 M HCl, po reakciji preostalo HCl titriramo z 0,5 M NaOH (f = 1,0118) in porabimo 8,35 mL.", [
        P(1, "Zapišite reakcijo pri raztapljanju vzorca s HCl.", "CaCO₃ + 2HCl → CaCl₂ + H₂O + CO₂", "Produkt H₂CO₃ se ne prizna, ker razpade."),
        P(1, "Zapišite reakcijo, ki poteče med titracijo.", "HCl + NaOH → NaCl + H₂O", ""),
        P(3, "Koliko gramov učinkovine je v eni kapsuli?", "0,52494 g",
          [(None, "HCl: 25 · 0,5 = 12,50 mmol; NaOH: 8,35 · 0,5 · 1,0118 = 4,224 mmol; s CaCO₃ je reagiralo 8,276 mmol HCl"),
           (None, "n(CaCO₃) = 8,276 : 2 = 4,138 mmol; m = 4,138 · 100,09 = 414,16 mg v vzorcu"),
           (None, "v kapsuli: 414,16 mg · 0,7193 : 0,5675 = 524,94 mg = 0,52494 g")]),
    ]),
    S("Koncentrat kalijevega klorida", ["far_analiza"],
      "Ampula vsebuje 10 mL koncentrata KCl. Polovico ampule obarjamo z AgNO₃, AgCl sušimo pri 110 °C. Prazen lonček tehta 25,708 g, z oborino 27,140 g.", [
        P(1, "Izračunajte gravimetrični faktor.", "F_g = 0,5201", [(None, "F_g = M(KCl) : M(AgCl) = 74,55 : 143,35 = 0,5201")]),
        P(3, "Izračunajte masno koncentracijo KCl v koncentratu (v mg/mL).", "148,96 mg/mL",
          [(None, "m(AgCl) = 27,140 − 25,708 = 1,432 g; m(KCl) = 1,432 · 0,5201 = 0,74478 g v 5 mL"), (None, "γ = 744,78 mg : 5 mL = 148,96 mg/mL")]),
    ]),
]
