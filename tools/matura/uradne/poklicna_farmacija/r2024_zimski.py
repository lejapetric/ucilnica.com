# Farmacija, poklicna matura, zimski rok 2024 (P243-F401-1-1, 4. februar 2025). Naloge RIC, rešitve po navodilih
# za ocenjevanje P243-F401-1-3; razlage so naše.
LETO, ROK = 2024, "zimski"
DATUM = "torek, 4. februar 2025"
MINUT = 90
TOCKE = (34,)
PRIPOMOCKI = "Dovoljeni sta numerično žepno računalo in priloga s periodnim sistemom. Pri vsaki nalogi mora biti jasno predstavljena pot do rezultata, rezultat mora imeti enoto."
RIC = {
    "pola": "https://www.ric.si/mma/P243-F401-1-1.pdf/2025040611133070/?m=1743930810",
    "ocenjevanje": "https://www.ric.si/mma/P243-F401-1-3.pdf/2025040611133024/?m=1743930810",
}

NALOGE = [
    K("far_racunstvo", 4,
      "Zdravnik je predpisal dermalno suspenzijo z žveplom: Rp./ Sulfur ad usum externum, Glycerolum aa 10,0; Zinci oxidum, Talcum aa 20,0; Aqua ad iniectabilia ad 100,00; "
      "M. f. susp.; Da tales scatulas No. II (duo). Koliko gramov posameznih sestavin potrebujemo?",
      "po 20,0 g žvepla in glicerola, po 40,0 g cinkovega oksida in smukca ter 80,0 g vode",
      [(None, "»aa« pomeni enako količino vsake od naštetih sestavin; recept je za en lonček (100,0 g), izdelamo dva."),
       (None, "žveplo in glicerol po 2 · 10,0 = 20,0 g; cinkov oksid in smukec po 2 · 20,0 = 40,0 g"),
       (None, "voda do 200,0 g: 200,0 − 20,0 − 20,0 − 40,0 − 40,0 = 80,0 g"),
       (None, "Če kandidat vse izračuna samo za en lonček, dobi 2 točki.")]),
    S("Mazilo s triamcinolonacetonidom", ["far_racunstvo", "far_farmacevtske_oblike"],
      "V lekarni imamo 10-% triturirani prašek s triamcinolonacetonidom v riževem škrobu.", [
        P(2, "Koliko miligramov triamcinolonacetonida in koliko miligramov riževega škroba vsebuje 1,5 g triturata?", "150 mg triamcinolonacetonida in 1350 mg riževega škroba",
          [(None, "1500 mg · 0,10 = 150 mg; 1500 − 150 = 1350 mg"), (None, "Za rezultat v gramih priznajo 1 točko.")]),
        P(3, "Izdelati moramo 20,0 g mazila: v hidrofilno emulzijo suspendiramo triturat. Predpis za 100,0 g: triamcinolonacetonid 0,025 g, hidrofilna emulzija do 100,00 g. "
             "Koliko gramov triturata in koliko emulzije potrebujemo?", "0,05 g triturata in 19,95 g hidrofilne emulzije",
          [(None, "učinkovina v 20,0 g: 0,025 · 0,2 = 0,005 g; triturat: 0,005 : 0,10 = 0,05 g"), (None, "emulzija: 20,0 − 0,05 = 19,95 g")]),
    ]),
    S("Mešanje etanola", ["far_racunstvo"],
      "Za tinkturo potrebujemo 65-% V/V etanol. Na voljo imamo 200 mL 40-% V/V in 300 mL 96-% V/V etanola.", [
        P(None, tabela(["% V/V etanol", "% m/m etanol", "gostota (kg/m³)"], [["96,0", "93,84", "807,42"], ["65,0", "57,15", "897,65"], ["40,0", "33,30", "948,05"]])),
        P(2, "Kakšen bo m/m odstotek etanola, če zmešamo obe količini? Ali je koncentracija ustrezna?", "67,26 %; ni ustrezna, ker je višja od potrebnih 57,15 % m/m",
          [(None, "40-%: m = 200 · 0,94805 = 189,61 g, etanola 189,61 · 0,3330 = 63,14 g"),
           (None, "96-%: m = 300 · 0,80742 = 242,23 g, etanola 242,23 · 0,9384 = 227,31 g"),
           (None, "w = (63,14 + 227,31) : (189,61 + 242,23) = 290,45 : 431,84 = 67,26 %")]),
        P(2, "Koliko gramov prečiščene vode moramo doliti, da bo koncentracija ustrezna?", "76,38 g",
          [(None, "končna raztopina: 290,45 g : 0,5715 = 508,21 g"), (None, "voda: 508,21 − 431,84 = 76,38 g")]),
    ]),
    S("Butamirat za otroka", ["far_racunstvo", "far_otc_prebavila_dihala"],
      "10-letni otrok (32 kg) je dobil recept: Rp./ butamirat 7,5 mg/5 mL sirupa; D. lag. No. II (duo); D. s.: 3-x/dan 3 žličke. Steklenička ima 200 mL, žlička 5 mL. "
      "Običajni odmerki (enkratni / dnevni): odrasli 22,5 / 90 mg; otroci nad 12 let 22,5 / 67,5 mg; nad 9 let 15 / 45 mg; od 6 do 9 let 15 / 45 mg; od 3 do 6 let 7,5 / 22,5 mg.", [
        P(1, "Za koliko dni bi zadostovala predpisana količina?", "za 8 dni (8,88 dneva)", [(None, "dnevno 3 · 3 · 5 mL = 45 mL; 400 mL : 45 mL = 8,88 dneva")]),
        P(1, "Izračunajte dejanski enkratni odmerek.", "22,5 mg", [(None, "3 žličke = 15 mL; 15 mL · 7,5 mg/5 mL = 22,5 mg")]),
        P(1, "Izračunajte dejanski dnevni odmerek.", "67,5 mg", [(None, "3 · 22,5 mg = 67,5 mg")]),
        P(1, "Ali lahko izdamo zdravilo? Utemeljite s primerjavo odmerkov.", "Ne: 22,5 mg > 15 mg in 67,5 mg > 45 mg, oba odmerka sta presežena.",
          "Za otroka nad 9 let veljata 15 mg enkratno in 45 mg na dan."),
    ]),
    S("Praški s propranololom", ["far_racunstvo", "far_farmacevtske_oblike"],
      "Recept za 10 kg težkega otroka: Rp./ propranololijev klorid a 0,01; D. tal. dos. No. L (quinquaginta); S.: 2-x/dan 1 prašek. Uporabimo tablete za odrasle s 40,0 mg učinkovine, "
      "masa tablete je 0,132 g. Prašek naj ima maso 0,1 g (dopolnimo z laktozo). Tablete imajo križno zarezo.", [
        P(1, "Koliko gramov propranololijevega klorida morajo vsebovati vsi praški?", "0,5 g", [(None, "50 · 0,01 g = 0,5 g")]),
        P(1, "Koliko tablet potrebujemo?", "12,5 tablete", [(None, "500 mg : 40,0 mg = 12,5 (križna zareza omogoča polovico)")]),
        P(1, "Koliko gramov laktoze potrebujemo?", "3,35 g", [(None, "vsi praški: 50 · 0,1 g = 5,0 g; tablete: 12,5 · 0,132 g = 1,65 g; laktoza: 5,0 − 1,65 = 3,35 g")]),
        P(1, "Za koliko dni zadoščajo praški?", "za 25 dni", [(None, "50 praškov : 2 na dan = 25 dni")]),
    ]),
    S("Kodeinijev fosfat v tabletah", ["far_analiza"],
      "Tablete vsebujejo kodeinijev fosfat (C₁₈H₂₄NO₇P) v obliki seskvihidrata (C₁₈H₂₄NO₇P · 1½ H₂O). Povprečna tableta tehta 83,56 mg. 0,7576 g uprašenih tablet raztopimo v brezvodni ocetni kislini "
      "in dioksanu ter titriramo z 0,1 M HClO₄ (f = 1,0022) ob kristal vijoličnem; porabimo 6,83 mL. Kodeinijev fosfat reagira z eno bazično skupino.", [
        P(1, "Zapišite množinsko razmerje med reaktantoma.", "n(kodeinijev fosfat) : n(HClO₄) = 1 : 1", "Titracija v nevodnem mediju: perklorova kislina protonira bazični dušik."),
        P(3, "Koliko miligramov kodeinijevega fosfata vsebuje ena tableta?", "30,00 mg",
          [(None, "n = 6,83 mL · 0,1 M · 1,0022 = 0,6845 mmol; M(C₁₈H₂₄NO₇P) = 397,37 g/mol; m = 271,99 mg v vzorcu"),
           (None, "v tableti: 271,99 mg · 83,56 : 757,6 = 30,00 mg"),
           (None, "Izračun za seskvihidrat (32,04 mg) prinese 1 točko; odgovor v gramih ne prinese točke za odgovor.")]),
    ]),
    S("Antacid", ["far_analiza", "far_otc_prebavila_dihala"],
      "Povprečna tableta antacida tehta 532,0 mg. 150,0 mg tabletne mase dodamo 25,0 mL 0,1 M HCl (f = 1,0247), vremo 5 minut in presežno HCl titriramo z 0,1 M NaOH (f = 1,0032); porabimo 12,78 mL.", [
        P(1, "Zapišite reakcijo, ki poteče med titracijo.", "HCl + NaOH → NaCl + H₂O", ""),
        P(1, "Izračunajte množino kisline, ki jo nevtralizira vzorec (v mmol).", "1,28 mmol",
          [(None, "dodana HCl: 25,0 · 0,1 · 1,0247 = 2,562 mmol; NaOH: 12,78 · 0,1 · 1,0032 = 1,282 mmol; razlika 1,28 mmol")]),
        P(1, "Izračunajte množino kisline, ki jo nevtralizira ena tableta (v mmol).", "4,54 mmol", [(None, "1,2797 mmol · 532,0 : 150,0 = 4,54 mmol")]),
        P(2, "Koliko mililitrov želodčnega soka s 0,03 mol/L HCl bi nevtralizirali dve tableti?", "302,57 mL", [(None, "V = 2 · 4,539 mmol : 0,03 mol/L = 302,57 mL")]),
    ]),
    S("Promazin, gravimetrija", ["far_analiza"],
      "V tabletah določamo promazin (C₁₇H₂₀N₂S). 8 tablet uprašimo in raztopimo, žveplo oborimo kot BaSO₄ in sušimo do konstantne mase. Prazen žarilni lonček tehta 31,0557 g, z oborino 31,2009 g.", [
        P(1, "Izračunajte gravimetrični faktor.", "F_g = 1,2188", [(None, "en atom S na molekulo: F_g = M(C₁₇H₂₀N₂S) : M(BaSO₄) = 284,42 : 233,39 = 1,2188")]),
        P(3, "Koliko miligramov promazina vsebuje ena tableta?", "22,12 mg",
          [(None, "m(BaSO₄) = 31,2009 − 31,0557 = 0,1452 g"), (None, "promazin v 8 tabletah: 0,1452 g · 1,2188 = 0,17696 g"),
           (None, "v tableti: 0,17696 g : 8 = 22,12 mg")]),
    ]),
]
