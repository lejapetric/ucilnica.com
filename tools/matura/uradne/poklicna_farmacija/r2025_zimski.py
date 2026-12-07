# Farmacija, poklicna matura, zimski rok 2025 (P253-F401-1-1, 3. februar 2026). Naloge RIC, rešitve po navodilih
# za ocenjevanje P253-F401-1-3; razlage so naše.
LETO, ROK = 2025, "zimski"
DATUM = "torek, 3. februar 2026"
MINUT = 90
TOCKE = (34,)
PRIPOMOCKI = "Dovoljeni sta numerično žepno računalo in priloga s periodnim sistemom. Pri vsaki nalogi mora biti jasno predstavljena pot do rezultata, rezultat mora imeti enoto."
RIC = {
    "pola": "https://www.ric.si/mma/P253-F401-1-1.pdf/2026041007492772/?m=1775800167",
    "ocenjevanje": "https://www.ric.si/mma/P253-F401-1-3.pdf/2026041007521274/?m=1775800332",
}

NALOGE = [
    S("Kapljice za uho", ["far_racunstvo", "far_farmacevtske_oblike"],
      "Recept za analgetične kapljice za uho: Ethacridini lactas monohydricus 0,04 g; Lidocaini hydrochloridum 2,0 g; Propylenglycolum 5,0 g; Glycerolum (85-per centum) 92,96 g.", [
        P(2, "Koliko gramov posameznih sestavin potrebujete za izdelavo 15,0 g kapljic?",
          "0,006 g etakridinijevega laktata monohidrata, 0,3 g lidokainijevega klorida, 0,75 g propilenglikola in 13,944 g 85-% glicerola",
          [(None, "Recept je za 100,0 g (0,04 + 2,0 + 5,0 + 92,96 = 100,0 g), za 15,0 g vse količine pomnožimo s 0,15."),
           (None, "0,04 · 0,15 = 0,006 g; 2,0 · 0,15 = 0,3 g; 5,0 · 0,15 = 0,75 g; 92,96 · 0,15 = 13,944 g"),
           (None, "Za štiri pravilne količine 2 točki, za dve ali tri 1 točka.")]),
        P(2, "Koliko gramov 100-odstotnega glicerola in koliko vode potrebujete za pripravo ustrezne količine 85-odstotnega glicerola?",
          "11,85 g 100-% glicerola in 2,09 g vode",
          [(None, "glicerol: 13,944 g · 0,85 = 11,85 g"), (None, "voda: 13,944 − 11,85 = 2,09 g")]),
    ]),
    S("Mazilna podlaga s korigensom okusa", ["far_racunstvo", "far_farmacevtske_oblike"], "", [
        P(2, "Koliko gramov korigensa okusa in koliko gramov zmesi makrogola potrebujete za izdelavo 25,0 g 5-odstotne recepturne olajšave?",
          "1,25 g korigensa okusa in 23,75 g zmesi makrogola", [(None, "korigens: 25,0 g · 0,05 = 1,25 g; makrogol: 25,0 − 1,25 = 23,75 g")]),
        P(3, "Mazilna podlaga za oralne farmacevtske oblike ima sestavo: korigens okusa 0,4 g; makrogol 400 in makrogol 4000 aa ad 100,00 g. "
             "Korigens vgradite v obliki 5-odstotne recepturne olajšave. Koliko gramov recepturne olajšave, makrogola 400 in makrogola 4000 potrebujete za 50,0 g podlage?",
          "4,0 g recepturne olajšave korigensa, 23,0 g makrogola 400 in 23,0 g makrogola 4000",
          [(None, "korigens v 50,0 g podlage: 0,4 g · 0,5 = 0,2 g"), (None, "recepturna olajšava: 0,2 g : 0,05 = 4,0 g (v njej je že 3,8 g makrogola)"),
           (None, "preostanek 50,0 − 4,0 = 46,0 g razdelimo na enaka dela (aa): 23,0 g makrogola 400 in 23,0 g makrogola 4000"),
           (None, "Za pravilne količine za 100 g podlage (8,0 g; 46,0 g; 46,0 g) priznajo 1 točko.")]),
    ]),
    S("Priprava 70-% etanola", ["far_racunstvo"],
      "Pripraviti moramo 50 stekleničk po 250 mL 70-% V/V etanola. Na voljo imamo 96-% V/V etanol in prečiščeno vodo z gostoto 1 g/mL.", [
        P(None, tabela(["% V/V etanol", "% m/m etanol", "gostota (kg/m³)"], [["96,0", "93,84", "807,42"], ["70,0", "62,39", "885,56"]])),
        P(1, "Koliko gramov 70-% V/V etanola moramo pripraviti?", "11 069,50 g",
          [(None, "V = 50 · 250 mL = 12 500 mL; m = 12 500 mL · 0,88556 g/mL = 11 069,50 g")]),
        P(1, "Koliko gramov 96-% V/V etanola potrebujemo?", "7359,61 g",
          [(None, "čisti etanol: 11 069,50 g · 0,6239 = 6906,26 g"), (None, "96-% etanol (93,84 % m/m): 6906,26 g : 0,9384 = 7359,61 g")]),
        P(1, "Koliko mililitrov 96-% V/V etanola potrebujemo? Rezultat zaokrožite na celo število.", "9115 mL",
          [(None, "V = m/ρ = 7359,61 g : 0,80742 g/mL = 9115 mL")]),
        P(1, "Koliko mililitrov vode moramo dodati? Rezultat zaokrožite na celo število.", "3710 mL",
          [(None, "m(vode) = 11 069,50 − 7359,61 = 3709,89 g, kar je pri gostoti 1 g/mL 3710 mL"),
           (None, "Volumnov ne smemo seštevati (kontrakcija), zato računamo z masami. Za pravilne količine za eno stekleničko priznajo za celo nalogo 2 točki.")]),
    ]),
    S("Furosemid za otroka", ["far_racunstvo"],
      "Otroku, ki je star 3 leta in tehta 18 kg, je zdravnik predpisal: Rp./ Furosemid sirup 2,0 mg/mL 50,0 mL; M. f. sol. No. III (tres); D. S.: 5 mL sirupa na 6 ur. "
      "Odmerjanje furosemida: od 1 meseca do 11 let najvišji enkratni odmerek 2,0 mg/kg telesne teže, najvišji dnevni 80 mg; od 12 do 17 let 2,0 mg/kg in 120 mg.", [
        P(1, "Izračunajte dejanski enkratni in dejanski dnevni odmerek.", "enkratni 10 mg, dnevni 40 mg",
          [(None, "5 mL · 2,0 mg/mL = 10 mg; na 6 ur pomeni 4-krat na dan: 4 · 10 mg = 40 mg")]),
        P(1, "Napišite maksimalni enkratni in maksimalni dnevni odmerek za tega otroka.", "enkratni 36 mg, dnevni 80 mg",
          [(None, "2,0 mg/kg · 18 kg = 36 mg; dnevni največ 80 mg (starost 1 mesec do 11 let)")]),
        P(2, "Ali zdravilo lahko izdamo? Utemeljite s primerjavo odmerkov.", "Da: 10 mg < 36 mg in 40 mg < 80 mg, dejanska odmerka sta nižja od največjih dovoljenih.", ""),
    ]),
    S("Svečke proti hemoroidom", ["far_racunstvo", "far_farmacevtske_oblike"],
      "Svečke izdelujemo z vlivanjem v trdo mast. Faktorji izpodrivanja: cinkov oksid 0,85, bizmutov subgalat 0,75, lidokain 0,80, efedrin 0,65, tanin 0,70. "
      "Zaradi izgube pri vlivanju vzamemo vseh sestavin za 2 svečki več. Rp./ cinkov oksid 0,175; bizmutov subgalat 0,275; lidokain 0,060; efedrin 0,015; tanin 0,010; trda mast q. s.; M. f. supp.; D. tal. dos. No. XX (viginti)", [
        P(2, "Koliko gramov posameznih zdravilnih učinkovin potrebujemo?",
          "3,85 g cinkovega oksida, 6,05 g bizmutovega subgalata, 1,32 g lidokaina, 0,33 g efedrina in 0,22 g tanina",
          [(None, "20 + 2 = 22 svečk; vsako količino na svečko pomnožimo z 22 (npr. 0,175 g · 22 = 3,85 g)."),
           (None, "Za vseh pet količin 2 točki, za tri ali štiri 1 točka.")]),
        P(2, "Koliko gramov podlage za svečke potrebujemo? Masa svečke samo iz podlage je 2,15 g.", "38,07 g podlage",
          [(None, "samo podlaga za 22 svečk: 22 · 2,15 g = 47,30 g"),
           (None, "učinkovine izpodrinejo podlago: 3,85 · 0,85 + 6,05 · 0,75 + 1,32 · 0,80 + 0,33 · 0,65 + 0,22 · 0,70 = 3,27 + 4,54 + 1,06 + 0,21 + 0,15 = 9,23 g"),
           (None, "podlaga: 47,30 − 9,23 = 38,07 g (prizna se tudi 38,1 g)")]),
    ]),
    S("Acetilcistein v šumečih tabletah", ["far_analiza"],
      "Šumeče tablete vsebujejo acetilcistein (C₅H₉NO₃S). Povprečna masa tablete je 2,4296 g. Tablete uprašimo in pripravimo dve paralelki, ki ju titriramo z 0,05 M raztopino I₂ (f = 0,9901). "
      "Prvi vzorec: 0,9292 g, porabimo 14,3 mL; drugi vzorec: 1,0191 g, porabimo 15,6 mL. Acetilcistein pri reakciji z jodom odda 1 elektron.", [
        P(1, "Zapišite množinsko razmerje med reaktantoma.", "n(acetilcistein) : n(I₂) = 2 : 1",
          "I₂ sprejme 2 elektrona, vsaka molekula acetilcisteina odda enega, zato z eno molekulo joda reagirata dve molekuli acetilcisteina."),
        P(1, "Izračunajte maso zdravilne učinkovine v posameznem vzorcu.", "231,05 mg v prvem in 252,06 mg v drugem vzorcu",
          [(None, "M(C₅H₉NO₃S) = 163,19 g/mol"), (None, "1. vzorec: n(I₂) = 14,3 mL · 0,05 M · 0,9901 = 0,7079 mmol; n(ZU) = 1,4158 mmol; m = 231,05 mg"),
           (None, "2. vzorec: n(I₂) = 15,6 · 0,05 · 0,9901 = 0,7723 mmol; n(ZU) = 1,5446 mmol; m = 252,06 mg")]),
        P(2, "Koliko miligramov acetilcisteina je v povprečju v eni šumeči tableti?", "602,53 mg",
          [(None, "1. vzorec: 231,05 mg · 2,4296 : 0,9292 = 604,14 mg"), (None, "2. vzorec: 252,06 mg · 2,4296 : 1,0191 = 600,93 mg"),
           (None, "povprečje: (604,14 + 600,93) : 2 = 602,53 mg (prizna se samo odgovor v miligramih)")]),
    ]),
    S("Pefloksacin v tabletah", ["far_analiza"],
      "Tableta vsebuje 400,0 mg pefloksacina (C₁₇H₂₀FN₃O₃) v obliki pefloksacin mesilata dihidrata (C₁₈H₂₄FN₃O₆S · 2H₂O). Povprečna masa tablete je 590,0 mg. "
      "720,0 mg tabletne mase raztopimo v 100-mL bučki, prefiltriramo in za analizo odvzamemo 50 mL. Dodamo 20,0 mL 0,05 M NaOH, presežek titriramo z 0,05 M HCl (f = 1,0061) in porabimo 5,26 mL. "
      "Pefloksacin reagira z NaOH v razmerju 1 : 1.", [
        P(1, "Zapišite reakcijo, ki poteče med titracijo.", "NaOH + HCl → NaCl + H₂O", "Titriramo presežek NaOH (retitracija)."),
        P(1, "Izračunajte maso pefloksacin mesilata dihidrata v 50,0 mL vzorca (v mg).", "342,32 mg",
          [(None, "n(NaOH) = 20,0 mL · 0,05 M = 1,000 mmol; n(HCl) = 5,26 · 0,05 · 1,0061 = 0,2646 mmol"),
           (None, "z učinkovino je zreagiralo 1,000 − 0,2646 = 0,7354 mmol NaOH"),
           (None, "M(C₁₈H₂₄FN₃O₆S · 2H₂O) = 465,49 g/mol; m = 0,7354 mmol · 465,49 mg/mmol = 342,32 mg")]),
        P(1, "Izračunajte maso pefloksacin mesilata dihidrata v tableti (v mg).", "561,03 mg",
          [(None, "v 100 mL (720,0 mg tabletne mase) je 2 · 342,32 = 684,64 mg"), (None, "v tableti (590,0 mg): 684,64 · 590,0 : 720,0 = 561,03 mg")]),
        P(1, "Izračunajte maso pefloksacina v eni tableti (v mg).", "401,78 mg",
          [(None, "M(C₁₇H₂₀FN₃O₃) = 333,36 g/mol; m = 561,03 mg · 333,36 : 465,49 = 401,78 mg")]),
        P(1, "Dovoljeno odstopanje od deklarirane vsebnosti je 1 %. Ali je količina učinkovine ustrezna? Izračunajte interval in utemeljite.",
          "Interval je od 396,0 mg do 404,0 mg; 401,78 mg je v intervalu, zato tablete ustrezajo.", [(None, "400,0 mg ± 1 % = 400,0 ± 4,0 mg")]),
    ]),
    S("Magnezij v šumečih tabletah", ["far_analiza"],
      "Povprečna šumeča tableta tehta 2,4101 g. 1,8007 g zdrobljene zmesi raztopimo v HCl v 50-mL bučki. 20 mL vzorca obarjamo in žarimo do Mg₂P₂O₇; masa produkta je 0,4183 g.", [
        P(1, "Izračunajte gravimetrični faktor.", "F_g = 0,2185", [(None, "F_g = 2 · M(Mg) : M(Mg₂P₂O₇) = 2 · 24,31 : 222,56 = 0,2185")]),
        P(3, "Koliko miligramov magnezija vsebuje ena šumeča tableta?", "305,83 mg",
          [(None, "v 20 mL: 0,4183 g · 0,2185 = 0,09140 g = 91,40 mg"), (None, "v 50 mL (vzorec 1,8007 g): 91,40 · 50 : 20 = 228,50 mg"),
           (None, "v tableti: 228,50 mg · 2,4101 : 1,8007 = 305,83 mg (odgovor v gramih se ne prizna)")]),
    ]),
]
