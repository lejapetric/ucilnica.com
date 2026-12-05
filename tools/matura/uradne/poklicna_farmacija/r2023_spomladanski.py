# Farmacija, poklicna matura, spomladanski rok 2023 (P231-F401-1-1). Naloge RIC, rešitve po navodilih za ocenjevanje
# P231-F401-1-3; razlage so naše.
LETO, ROK = 2023, "spomladanski"
DATUM = "četrtek, 8. junij 2023"
MINUT = 90
TOCKE = (34,)
PRIPOMOCKI = "Dovoljeni sta numerično žepno računalo in priloga s periodnim sistemom. Pri vsaki nalogi mora biti jasno predstavljena pot do rezultata, rezultat mora imeti enoto."
RIC = {
    "pola": "https://www.ric.si/mma/P231-F401-1-1.pdf/20231011081751/?m=1697005071",
    "ocenjevanje": "https://www.ric.si/mma/P231-F401-1-3.pdf/20231011081803/?m=1697005083",
}

NALOGE = [
    K("far_racunstvo", 4,
      "Izdelati moramo 15,0 g 2-% mazila z lidokainom za ustno sluznico. Podlaga brez lidokaina: korigens okusa 0,41; makrogol 400 in makrogol 4000 aa ad 100,00. "
      "Koliko gramov posameznih sestavin potrebujete?",
      "0,30 g lidokaina, 0,06 g korigensa okusa, 7,32 g makrogola 400 in 7,32 g makrogola 4000",
      [(None, "lidokain: 15,0 · 0,02 = 0,30 g; podlage je 14,7 g (ne 15 g)"), (None, "korigens: 14,7 · 0,0041 = 0,06 g"),
       (None, "makrogola: (14,7 − 0,06) : 2 = 7,32 g vsakega")]),
    S("Kapljice s konzervansom", ["far_racunstvo", "far_farmacevtske_oblike"], "", [
        P(2, "Koliko konzervansa in vode potrebujemo za 50 g 0,1-% recepturne olajšave konzervansa?", "0,05 g konzervansa in 49,95 g vode", [(None, "50 · 0,001 = 0,05 g; 50 − 0,05 = 49,95 g")]),
        P(3, "Pripraviti moramo 10 mL kapljic z 0,03 % učinkovine in 0,015 % konzervansa (gostota kot voda). Za oba imamo 0,1-% recepturni olajšavi. "
             "Koliko gramov vsake olajšave in koliko vode potrebujemo?", "3,0 g olajšave učinkovine, 1,5 g olajšave konzervansa in 5,5 g vode",
          [(None, "10 mL = 10 g; učinkovina 0,003 g → 0,003 : 0,001 = 3,0 g olajšave; konzervans 0,0015 g → 1,5 g olajšave"), (None, "voda: 10 − 3,0 − 1,5 = 5,5 g")]),
    ]),
    S("Etanolna raztopina mentola", ["far_racunstvo"], "Za 1-% etanolno raztopino mentola potrebujemo 99,0 g 70-% (V/V) etanola, ki ga pripravimo iz koncentriranega (96-%) etanola.", [
        P(None, tabela(["% V/V etanol", "% m/m etanol", "gostota (kg/m³)"], [["96,0", "93,84", "807,42"], ["70,0", "62,39", "885,56"]])),
        P(2, "Koliko gramov koncentriranega etanola in vode potrebujemo?", "65,82 g 96-% etanola in 33,18 g vode",
          [(None, "čisti etanol: 99,0 · 0,6239 = 61,77 g; 96-%: 61,77 : 0,9384 = 65,82 g; voda: 99,0 − 65,82 = 33,18 g")]),
        P(2, "Ali bi za raztopino mentola zadoščala 100-mL steklenička? Gostota raztopine je 0,887 g/mL.", "Ne: 100 g raztopine ima 112,74 mL, kar je več kot 100 mL.",
          [(None, "raztopina: 99,0 g etanola + 1,0 g mentola = 100 g; V = 100 : 0,887 = 112,74 mL"), (None, "Z 99,0 g (111,61 mL) in pravilno utemeljitvijo 1 točka.")]),
    ]),
    S("Sulfametoksazol s trimetoprimom", ["far_racunstvo"], "Tableta vsebuje 400 mg sulfametoksazola in 80 mg trimetoprima, škatlica ima 20 tablet.", [
        P(1, "Koliko miligramov učinkovin na dan lahko zaužije otrok s 27 kg, če je priporočeno 30 mg sulfametoksazola in 6 mg trimetoprima na kilogram na dan?",
          "810 mg sulfametoksazola in 162 mg trimetoprima", [(None, "27 · 30 = 810 mg; 27 · 6 = 162 mg")]),
        P(1, "Koliko tablet naenkrat zaužije ta otrok pri dveh odmerkih na dan? Zaokrožite na celo število.", "1 tableto", [(None, "810 : 2 = 405 mg sulfametoksazola ≈ 1 tableta")]),
        P(1, "Za koliko dni zadoščajo tablete po receptu: D. scat. No. II (duo); D. s.: 2 tableti/12 ur?", "za 10 dni", [(None, "40 tablet : 4 na dan = 10 dni")]),
        P(1, "Pri pljučnici je odmerek do 100 mg sulfametoksazola in 20 mg trimetoprima na kilogram na dan v štirih odmerkih. Koliko tablet naenkrat zaužije pacient s 70 kg?", "4 tablete",
          [(None, "70 · 100 = 7000 mg na dan; 7000 : 4 = 1750 mg; 1750 : 400 = 4,4 ≈ 4 tablete")]),
    ]),
    S("Svečke z naproksenom", ["far_racunstvo", "far_farmacevtske_oblike"], "Svečke vlivamo. 100 g naproksena izpodrine 82 g trde masti, pri vlivanju izgubimo 5 % mase.", [
        P(1, "Izračunajte faktor izpodrivanja za naproksen.", "0,82", [(None, "82 g : 100 g = 0,82")]),
        P(3, "Rp./ Naproxenum 0,125; Adeps solidus q. s.; M. f. supp.; D. tal. dos. No. XX. Masa prazne svečke je 2,1 g. Izračunajte količino učinkovine in podlage.",
          "2,63 g naproksena in 41,95 g trde masti",
          [(None, "brez izgub: naproksen 20 · 0,125 = 2,50 g; trda mast 20 · 2,1 − 2,50 · 0,82 = 42,00 − 2,05 = 39,95 g"),
           (None, "s 5 % izgub: 2,50 · 1,05 = 2,63 g; 39,95 · 1,05 = 41,95 g"), (None, "Brez izgub priznajo 2 točki od 3.")]),
    ]),
    S("Esomeprazol v tabletah", ["far_analiza"],
      "Tablete vsebujejo 40 mg magnezijevega esomeprazolata trihidrata ((C₁₇H₁₈N₃O₃S)₂Mg · 3H₂O). Povprečna tableta tehta 65,34 mg. 300,0 mg tabletne mase raztopimo v metanolu in titriramo z 0,01 M EDTA "
      "(f = 1,0247); porabimo 27,4 mL, slepi poskus porabi 4,22 mL.", [
        P(1, "V kakšnem razmerju reagira magnezijev esomeprazolat trihidrat z EDTA?", "1 : 1", "EDTA veže en ion Mg²⁺, ki ga ima vsaka formulska enota."),
        P(1, "Izračunajte maso učinkovine v vzorcu.", "182,22 mg",
          [(None, "n = (27,4 − 4,22) · 0,01 · 1,0247 = 0,2375 mmol; M = 767,2 g/mol; m = 182,22 mg")]),
        P(1, "Izračunajte maso učinkovine v tableti.", "39,69 mg", [(None, "182,22 · 65,34 : 300,0 = 39,69 mg")]),
        P(1, "Ali je količina ustrezna pri dovoljenem 5-% odstopanju? Utemeljite z intervalom.", "Interval je 38 do 42 mg; 39,69 mg je v intervalu, tablete ustrezajo.", ""),
    ]),
    S("Fenilefrin v zrncih", ["far_analiza"],
      "Zrnca vsebujejo paracetamol in fenilefrinijev klorid (C₉H₁₃NO₂ · HCl). Vsebini petih vrečic dodamo 20 mL 0,1 M AgNO₃, preostali AgNO₃ titriramo z 0,1 M KSCN (f = 0,9939) in porabimo 17,1 mL.", [
        P(1, "Zapišite množinsko razmerje med fenilefrinijevim kloridom in AgNO₃.", "1 : 1", "Klorid obori en Ag⁺ (AgCl)."),
        P(1, "Zapišite reakcijo, ki poteče med titracijo.", "KSCN + AgNO₃ → KNO₃ + AgSCN", ""),
        P(2, "Koliko miligramov fenilefrinijevega klorida je v eni vrečici?", "12,24 mg",
          [(None, "AgNO₃: 2,000 mmol; KSCN: 17,1 · 0,1 · 0,9939 = 1,6996 mmol; s kloridom 0,3004 mmol"),
           (None, "m = 0,3004 · 203,67 = 61,19 mg v petih vrečicah; v eni 12,24 mg")]),
        P(1, "Kolikim miligramom fenilefrina (C₉H₁₃NO₂) to ustreza?", "10,05 mg", [(None, "12,24 · 167,21 : 203,67 = 10,05 mg")]),
    ]),
    S("Natrijev diklofenakat, gravimetrija", ["far_analiza"],
      "Tablete imajo deklarirano 50 mg natrijevega diklofenakata (C₁₄H₁₀Cl₂NO₂Na); povprečna tableta tehta 120,34 mg. 122,45 mg praška raztopimo, prefiltriramo in dodamo bakrov(II) acetat; "
      "nastane bakrov(II) diklofenakat (M = 653,85 g/mol). Posušen filtrirni papir tehta 1,1076 g, s kompleksom 1,1653 g.", [
        P(1, "Izračunajte gravimetrični faktor (razmerje natrijev diklofenakat : bakrov diklofenakat = 2 : 1).", "F_g = 0,9731", [(None, "2 · 318,13 : 653,85 = 0,9731")]),
        P(2, "Koliko natrijevega diklofenakata vsebuje povprečna tableta?", "55,18 mg",
          [(None, "kompleks: 1,1653 − 1,1076 = 0,0577 g; v vzorcu 57,7 · 0,9731 = 56,15 mg"), (None, "v tableti: 56,15 · 120,34 : 122,45 = 55,18 mg")]),
        P(1, "Ali tablete ustrezajo (meja ±10 %)?", "Ne, ker vsebujejo več kot 55,00 mg na tableto.", [(None, "dovoljeno 45,00 do 55,00 mg")]),
    ]),
]
