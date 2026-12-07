# Farmacija, poklicna matura, jesenski rok 2023 (P232-F401-1-1). Naloge RIC, rešitve po navodilih za ocenjevanje
# P232-F401-1-3; razlage so naše. Strukturna formula acetilsalicilne kisline pri 6. nalogi je opisana z besedilom.
LETO, ROK = 2023, "jesenski"
DATUM = "sreda, 30. avgust 2023"
MINUT = 90
TOCKE = (34,)
PRIPOMOCKI = "Dovoljeni sta numerično žepno računalo in priloga s periodnim sistemom. Pri vsaki nalogi mora biti jasno predstavljena pot do rezultata, rezultat mora imeti enoto."
RIC = {
    "pola": "https://www.ric.si/mma/P232-F401-1-1.pdf/20240403133136/?m=1712143896",
    "ocenjevanje": "https://www.ric.si/mma/P232-F401-1-3.pdf/20240403133137/?m=1712143896",
}

NALOGE = [
    K("far_racunstvo", 4,
      "Sestava raztopine antiseptika za 100 g: Boratis solutio glycerolica 20 per centum: Borax 20,0 g; Glycerolum, Aqua purificata aa ad 100,00 g. "
      "Koliko posameznih sestavin potrebujemo po receptu: Rp./ Boratis solutio glycerolica 20 per centum 140,0; D. Lag. No. II (duo)?",
      "56,0 g boraksa, 112,0 g glicerola in 112,0 g prečiščene vode",
      [(None, "izdelamo 2 · 140,0 = 280,0 g; boraks: 280,0 · 0,20 = 56,0 g"), (None, "preostalih 224,0 g razdelimo na enaka dela (aa ad): 112,0 g glicerola in 112,0 g vode"),
       (None, "Pravilne količine za eno stekleničko prinesejo 2 točki.")]),
    S("Gel s kapsaicinom", ["far_racunstvo", "far_farmacevtske_oblike"], "", [
        P(2, "Koliko gramov kapsaicina in etanola potrebujemo za 40,0 g 1-% recepturne olajšave?", "0,4 g kapsaicina in 39,6 g etanola", [(None, "40,0 · 0,01 = 0,4 g; 40,0 − 0,4 = 39,6 g")]),
        P(3, "Kapsaicin nadomestimo z 1-% recepturno olajšavo. Koliko olajšave in sestavin gela potrebujemo za: Kapsaicin 0,02 g; hidroksietilcelulozni gel ad 100,00 g? "
             "Sestava 100 g gela: hidroksietilceluloza 2,5 g; glicerol (85-%) 10,0 g; prečiščena voda 87,5 g.",
          "2,0 g recepturne olajšave, 2,45 g hidroksietilceluloze, 9,8 g glicerola in 85,75 g vode",
          [(None, "olajšava: 0,02 : 0,01 = 2,0 g; gela je 100,0 − 2,0 = 98,0 g"), (None, "98,0 · 0,025 = 2,45 g; 98,0 · 0,10 = 9,8 g; 98,0 · 0,875 = 85,75 g")]),
    ]),
    S("Redčenje 96-% etanola", ["far_racunstvo"], "700 g 96-% (V/V) etanola razredčimo s prečiščeno vodo (1000 kg/m³) do 40-% (V/V) etanola.", [
        P(None, tabela(["% V/V etanol", "% m/m etanol", "gostota (kg/m³)"], [["96,0", "93,84", "807,42"], ["40,0", "33,30", "948,05"]])),
        P(1, "Koliko mililitrov vode moramo dodati?", "1272,61 mL",
          [(None, "čisti etanol: 700 · 0,9384 = 656,88 g; 40-% etanol: 656,88 : 0,3330 = 1972,61 g"), (None, "voda: 1972,61 − 700 = 1272,61 g = 1272,61 mL")]),
        P(1, "Koliko mililitrov 40-% etanola dobimo?", "2080,70 mL", [(None, "1972,61 g : 0,94805 g/mL = 2080,70 mL")]),
        P(1, "Za koliko mililitrov se je zmanjšala prostornina v primerjavi z idealnim mešanjem?", "za 58,87 mL",
          [(None, "96-% etanol: 700 g : 0,80742 g/mL = 866,96 mL; idealno 866,96 + 1272,61 = 2139,57 mL"), (None, "2139,57 − 2080,70 = 58,87 mL")]),
        P(1, "Napišite odgovore na vsa vprašanja.", "Dodati moramo 1272,61 mL vode, dobimo 2080,70 mL 40-% etanola, prostornina se zmanjša za 58,87 mL.", ""),
    ]),
    S("Odmerek po Augsbergerju", ["far_racunstvo"],
      "8-letni otrok ima recept: Rp./ Sirup 100 mg/5 mL 200,0 mL; Da lag. No. I; D. s.: 3-x/dan 1 žlička in pol (žlička meri 5 mL). "
      "Največji odmerek za odraslega je 300 mg enkratno in 1000 mg na dan. Augsbergerjevi formuli: d = (4 · leta + 20) · D : 100 in d = (1,5 · teža + 10) · D : 100.", [
        P(1, "Izračunajte dejanski enkratni in dnevni odmerek.", "enkratni 150 mg, dnevni 450 mg", [(None, "1,5 žličke = 7,5 mL = 150 mg; 3 · 150 = 450 mg")]),
        P(1, "Izračunajte največji enkratni in dnevni odmerek za otroka.", "enkratni 156 mg, dnevni 520 mg",
          [(None, "Poznamo starost, zato uporabimo formulo s starostjo: (4 · 8 + 20) : 100 = 0,52"), (None, "0,52 · 300 = 156 mg; 0,52 · 1000 = 520 mg")]),
        P(1, "Ali smemo izdati zdravilo? Utemeljite.", "Da, ker sta dejanska odmerka (150 mg in 450 mg) nižja od največjih (156 mg in 520 mg).", ""),
        P(1, "Za koliko dni zadošča zdravilo?", "za 9 dni (8,9 dneva)", [(None, "dnevno 22,5 mL; 200 : 22,5 = 8,9 dneva")]),
    ]),
    S("Ciprofloksacin iz tablet", ["far_racunstvo", "far_farmacevtske_oblike"],
      "Rp./ ciprofloksacin susp. 50 mg/mL 30,0 mL; M. f. susp.; D. lag. No. II (duo); D. s.: 2-x/dan 1 žlička. Uporabimo tablete s 500 mg ciprofloksacina (masa 795 mg), "
      "podlaga je zmes Ora Sweet® in Ora Plus® 1 : 1.", [
        P(2, "Koliko tablet potrebujemo?", "6 tablet", [(None, "2 · 30,0 mL · 50 mg/mL = 3000 mg; 3000 : 500 = 6 tablet (za eno stekleničko 3 tablete, 1 točka)")]),
        P(2, "Koliko gramov zmesi Ora Sweet® in Ora Plus® potrebujemo? 1 mL suspenzije tehta 1,1635 g.", "65,04 g (po 32,52 g vsakega)",
          [(None, "masa suspenzije: 60 mL · 1,1635 = 69,81 g; tablete: 6 · 0,795 = 4,77 g; podlaga: 69,81 − 4,77 = 65,04 g")]),
    ]),
    S("Acetilsalicilna kislina v tableti", ["far_analiza"],
      "Povprečna tableta tehta 0,2548 g. 0,2389 g uprašene zmesi raztopimo v etanolu in titriramo z 0,05 M NaOH (f = 0,9596); porabimo 11,4 mL, pri slepem poskusu 0,55 mL. "
      "Acetilsalicilna kislina (C₉H₈O₄, na sliki strukturna formula) ima eno karboksilno skupino.", [
        P(1, "Zapišite in uredite reakcijo.", "C₉H₈O₄ + NaOH → C₉H₇O₄Na + H₂O", "Nevtralizira se karboksilna skupina, razmerje 1 : 1."),
        P(3, "Koliko miligramov učinkovine je v tableti?", "100,03 mg",
          [(None, "n = (11,4 − 0,55) · 0,05 · 0,9596 = 0,5206 mmol; m = 0,5206 · 180,16 = 93,79 mg v vzorcu"),
           (None, "v tableti: 93,79 · 0,2548 : 0,2389 = 100,03 mg"), (None, "Brez slepega poskusa (105,10 mg) priznajo 2 točki.")]),
    ]),
    S("Magnezij v magnezijevem stearatu", ["far_analiza"],
      "0,5 g vzorca raztopimo pri pH 10, dodamo 30 mL 0,1 M EDTA in eriokrom črno T. Presežek EDTA titriramo z 0,1 M ZnSO₄ (f = 0,9854) in porabimo 21,88 mL; slepi poskus porabi 30,78 mL. "
      "Vzorec ustreza, če vsebuje 4,0 do 5,0 % magnezija.", [
        P(2, "Zapišite množinski razmerji pri obeh reakcijah.", "n(Mg) : n(EDTA) = 1 : 1 in n(ZnSO₄) : n(EDTA) = 1 : 1", ""),
        P(2, "Koliko miligramov magnezija vsebuje vzorec?", "21,32 mg",
          [(None, "n(Mg) = (30,78 − 21,88) · 0,1 · 0,9854 = 0,8770 mmol"), (None, "m = 0,8770 · 24,31 = 21,32 mg"),
           (None, "Brez slepega poskusa (20,52 mg) priznajo 1 točko.")]),
        P(1, "Ali vzorec ustreza farmakopeji?", "Da, vsebuje 4,26 % magnezija, kar je med 4,0 in 5,0 %.", [(None, "21,32 mg : 500 mg = 4,26 %")]),
    ]),
    S("Kalcijev glukonat v infuziji", ["far_analiza"],
      "5 mL infuzijske raztopine kalcijevega glukonata (C₁₂H₂₂CaO₁₄) obarjamo z amonijevim oksalatom in žarimo do CaO. Prazen lonček tehta 11,5008 g, z žarino 11,5649 g. Gostota raztopine je 1 g/mL.", [
        P(1, "Izračunajte gravimetrični faktor.", "F_g = 7,6743", [(None, "F_g = M(C₁₂H₂₂CaO₁₄) : M(CaO) = 430,37 : 56,08 = 7,6743")]),
        P(3, "Koliko odstotkov kalcijevega glukonata vsebuje raztopina?", "9,84 %",
          [(None, "m(CaO) = 11,5649 − 11,5008 = 0,0641 g; m(glukonata) = 0,0641 · 7,6743 = 0,49192 g"), (None, "w = 0,49192 g : 5 g = 9,84 %")]),
    ]),
]
