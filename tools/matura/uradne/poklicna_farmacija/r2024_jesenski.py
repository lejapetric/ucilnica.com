# Farmacija, poklicna matura, jesenski rok 2024 (P242-F401-1-1). Naloge RIC, rešitve po navodilih za ocenjevanje
# P242-F401-1-3; razlage so naše.
LETO, ROK = 2024, "jesenski"
DATUM = "četrtek, 29. avgust 2024"
MINUT = 90
TOCKE = (34,)
PRIPOMOCKI = "Dovoljeni sta numerično žepno računalo in priloga s periodnim sistemom. Pri vsaki nalogi mora biti jasno predstavljena pot do rezultata, rezultat mora imeti enoto."
RIC = {
    "pola": "https://www.ric.si/mma/P242-F401-1-1.pdf/2025040611105267/?m=1743930652",
    "ocenjevanje": "https://www.ric.si/mma/P242-F401-1-3.pdf/2025040611105253/?m=1743930652",
}

NALOGE = [
    K("far_racunstvo", 4,
      "Raztopina vitamina B6 (25 mg/mL) ima sestavo: Pyridoxini hydrochloridum 0,75 g; Aqua ad iniectabilia 6,0 g; Sirupus simplex ad 39,0 g. 1 mL raztopine tehta 1,3 g. "
      "Koliko posameznih sestavin potrebujemo po receptu: Rp./ Pyridoxini solutio 25 mg/mL 200,0; D. lag. No. II (duo); D. s.: 1-x/dan 2 žlički?",
      "7,69 g piridoksinijevega klorida, 61,54 g vode in 330,77 g enostavnega sirupa",
      [(None, "Izdelamo 2 · 200,0 g = 400,0 g raztopine; predpis je za 39,0 g, faktor je 400,0 : 39,0 = 10,256."),
       (None, "piridoksin: 0,75 · 10,256 = 7,69 g; voda: 6,0 · 10,256 = 61,54 g; sirup: (39,0 − 6,75) · 10,256 = 330,77 g"),
       (None, "Pravilne količine za eno stekleničko prinesejo 2 točki.")]),
    S("Kapljice za oko z atropinom", ["far_racunstvo", "far_farmacevtske_oblike"], "", [
        P(2, "Koliko gramov atropinijevega sulfata in vode potrebujemo za 15,0 g 1-% recepturne olajšave?", "0,15 g atropinijevega sulfata in 14,85 g vode",
          [(None, "15,0 · 0,01 = 0,15 g; 15,0 − 0,15 = 14,85 g")]),
        P(3, "Koliko gramov 1-% recepturne olajšave in vode potrebujemo za 10,0 g 0,025-% kapljic za oko?", "0,25 g recepturne olajšave in 9,75 g vode",
          [(None, "atropin: 10,0 · 0,00025 = 0,0025 g; olajšava: 0,0025 : 0,01 = 0,25 g; voda: 10,0 − 0,25 = 9,75 g")]),
    ]),
    S("Redčenje etanola", ["far_racunstvo"], "Za tinkturo potrebujemo 60-% V/V etanol. Na voljo imamo 200 mL 96-% V/V etanola in vodo (1 g/mL).", [
        P(None, tabela(["% V/V etanol", "% m/m etanol", "gostota (kg/m³)"], [["96,0", "93,84", "807,42"], ["60,0", "52,09", "909,11"]])),
        P(1, "Koliko gramov 96-% etanola imamo na voljo?", "161,48 g", [(None, "200 mL · 0,80742 g/mL = 161,48 g")]),
        P(1, "Koliko gramov vode moramo dodati, da dobimo 60-% V/V etanol?", "129,43 g",
          [(None, "čisti etanol: 161,48 · 0,9384 = 151,53 g; 60-% etanol: 151,53 : 0,5209 = 290,91 g"), (None, "voda: 290,91 − 161,48 = 129,43 g")]),
        P(1, "Koliko mililitrov 60-% etanola lahko pripravimo?", "320,00 mL", [(None, "V = 290,91 g : 0,90911 g/mL = 320,00 mL")]),
        P(1, "Napišite odgovore na vsa vprašanja.", "Imamo 161,48 g 96-% etanola, dodati moramo 129,43 g vode in dobimo 320,00 mL 60-% etanola.", ""),
    ]),
    S("Oseltamivir za otroka", ["far_racunstvo"],
      "12-letni otrok (42 kg) ima recept: Rp./ Oseltamiviri suspensio 15 mg/mL 200,0 mL; M. f. susp.; D. s.: 1-x/dan 1 žlička (5,0 mL). "
      "Priporočeno za 41 kg ali več: enkratni odmerek 5 mL, pri zdravljenju 5 mL 2-x/dan, pri preprečevanju okužbe 5 mL 1-x/dan.", [
        P(None, tabela(["telesna masa", "enkratni odmerek", "dnevno pri zdravljenju", "dnevno pri preprečevanju"],
                       [["15 kg ali manj", "2 mL", "2 mL 2-x/dan", "2 mL 1-x/dan"], ["16–23 kg", "3 mL", "3 mL 2-x/dan", "3 mL 1-x/dan"],
                        ["24–40 kg", "4 mL", "4 mL 2-x/dan", "4 mL 1-x/dan"], ["41 kg ali več", "5 mL", "5 mL 2-x/dan", "5 mL 1-x/dan"]])),
        P(1, "Izračunajte dejanski enkratni in dnevni odmerek učinkovine po receptu.", "enkratni 75,0 mg, dnevni 75,0 mg", [(None, "5,0 mL · 15 mg/mL = 75,0 mg, enkrat na dan")]),
        P(2, "Ali predpisana odmerka presegata priporočena za zdravljenje? Utemeljite.", "Ne: enkratni 75 mg = 75 mg, dnevni 75 mg < 150 mg.",
          [(None, "priporočeno za zdravljenje: enkratno 5 mL = 75 mg, dnevno 10 mL = 150 mg")]),
        P(1, "Ali je predpisani dnevni odmerek ustrezen za zdravljenje virusne okužbe?", "Ne, za zdravljenje je prenizek (ustreza odmerku za preprečevanje).", ""),
    ]),
    S("Svečke proti hemoroidom", ["far_racunstvo", "far_farmacevtske_oblike"],
      "Faktorji izpodrivanja za našo podlago: cinkov oksid 0,15, bizmutov subgalat 0,25, lidokain 0,42. Svečke vlivamo; zaradi izgub vzamemo sestavin za 3 svečke več. "
      "Rp./ cinkov oksid 0,30; bizmutov subgalat 0,10; lidokain 0,10; podlaga q. s.; M. f. supp.; D. tal. dos. No. XXX (triginta)", [
        P(2, "Koliko gramov posameznih učinkovin potrebujemo?", "9,9 g cinkovega oksida, 3,3 g bizmutovega subgalata in 3,3 g lidokaina", [(None, "30 + 3 = 33 svečk: 33 · 0,30 = 9,9 g; 33 · 0,10 = 3,3 g")]),
        P(2, "Koliko gramov podlage potrebujemo, če je masa svečke brez učinkovin 2,3 g?", "72,20 g",
          [(None, "33 · 2,3 = 75,90 g"), (None, "izpodrinjeno: 9,9 · 0,15 + 3,3 · 0,25 + 3,3 · 0,42 = 1,485 + 0,825 + 1,386 = 3,70 g"), (None, "75,90 − 3,70 = 72,20 g")]),
    ]),
    S("Telmisartan v tabletah", ["far_analiza"],
      "Tablete morajo vsebovati 80,0 mg telmisartana (C₃₃H₃₀N₄O₂, ena kislinska skupina). Povprečna tableta tehta 232,7 mg. 644,2 mg tabletne mase raztopimo do 100,0 mL, prefiltriramo in 20,0 mL alikvot "
      "titriramo z 0,01 M NaOH (f = 1,0031) ob fenolftaleinu. Porabimo 8,5 mL, 8,7 mL in 8,9 mL.", [
        P(2, "Izračunajte maso učinkovine v analiziranem vzorcu (v mg).", "224,55 mg",
          [(None, "povprečni volumen 8,7 mL; n = 8,7 · 0,01 · 1,0031 = 0,08727 mmol; M = 514,62 g/mol; v alikvotu 44,91 mg"), (None, "v 100 mL: 5 · 44,91 = 224,55 mg")]),
        P(1, "Koliko miligramov učinkovine je v eni tableti?", "81,11 mg", [(None, "224,55 · 232,7 : 644,2 = 81,11 mg")]),
        P(1, "Dovoljeno odstopanje je 5 %. Izračunajte interval in utemeljite, ali tablete ustrezajo.", "Interval je 76,00 do 84,00 mg; 81,11 mg je v intervalu, tablete ustrezajo.", ""),
    ]),
    S("Efedrin", ["far_analiza"],
      "Substanca je ustrezna, če vsebuje od 99,0 do 101,0 % efedrina (C₁₀H₁₅NO, ena bazična skupina). 0,2099 g vzorca raztopimo v etanolu, dodamo 20,00 mL 0,1 M HCl (f = 1,0240) "
      "in presežek titriramo z 0,1 M NaOH (f = 0,9981) ob metilrdečem; porabimo 7,7 mL.", [
        P(1, "Zapišite množinsko razmerje med efedrinom in HCl.", "n(efedrin) : n(HCl) = 1 : 1", ""),
        P(1, "Zapišite reakcijo, ki poteče med titracijo.", "HCl + NaOH → NaCl + H₂O", "Titriramo presežek kisline (povratna titracija)."),
        P(2, "Izračunajte masni odstotek efedrina v vzorcu.", "100,72 %",
          [(None, "HCl: 20,00 · 0,1 · 1,0240 = 2,0480 mmol; NaOH: 7,7 · 0,1 · 0,9981 = 0,7685 mmol"),
           (None, "efedrin: 2,0480 − 0,7685 = 1,2795 mmol; m = 1,2795 · 165,23 = 211,41 mg; w = 211,41 : 209,9 = 100,72 %")]),
        P(1, "Ali vzorec ustreza farmakopeji?", "Da, 100,72 % je med 99,0 in 101,0 %.", ""),
    ]),
    S("Magnezijev citrat", ["far_analiza"],
      "Zrnca vsebujejo magnezijev citrat Mg₃(C₆H₅O₇)₂. Vsebino ene vrečke raztopimo, magnezij oborimo z (NH₄)₂HPO₄ in žarimo do Mg₂P₂O₇; masa produkta je 1,79224 g.", [
        P(2, "Izračunajte gravimetrični faktor med magnezijevim citratom in magnezijevim pirofosfatom.", "n(Mg-citrat) : n(Mg₂P₂O₇) = 2 : 3; F_g = 1,3513",
          [(None, "dve molekuli citrata imata 6 Mg, toliko kot trije Mg₂P₂O₇"), (None, "F_g = 2 · 451,11 : (3 · 222,55) = 1,3513")]),
        P(1, "Koliko gramov magnezijevega citrata je v enem odmerku?", "2,42192 g", [(None, "1,79224 g · 1,3513 = 2,4219 g")]),
        P(1, "Koliko miligramov magnezija je v enem odmerku?", "391,53 mg", [(None, "m(Mg) = 1,79224 g · 2 · 24,31 : 222,55 = 0,39153 g = 391,53 mg")]),
    ]),
]
