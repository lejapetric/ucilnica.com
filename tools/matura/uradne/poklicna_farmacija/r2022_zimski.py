# Farmacija, poklicna matura, zimski rok 2022 (P223-F401-1-1, 15. februar 2023). Naloge RIC, rešitve po navodilih
# za ocenjevanje P223-F401-1-3; razlage so naše.
LETO, ROK = 2022, "zimski"
DATUM = "sreda, 15. februar 2023"
MINUT = 90
TOCKE = (34,)
PRIPOMOCKI = "Dovoljeni sta numerično žepno računalo in priloga s periodnim sistemom. Pri vsaki nalogi mora biti jasno predstavljena pot do rezultata, rezultat mora imeti enoto."
RIC = {
    "pola": "https://www.ric.si/mma/P223-F401-1-1.pdf/2023040412413459/?m=1680604894",
    "ocenjevanje": "https://www.ric.si/mma/P223-F401-1-3.pdf/2023040412413429/?m=1680604894",
}

NALOGE = [
    K("far_racunstvo", 4,
      "Kolikšno količino posameznih sestavin potrebujemo za 250 g zdravila po receptu: Sulfur ad usum externum, Paraffinum liquidum aa 10,0 g; Vaselinum album ad 100,0 g?",
      "25,0 g žvepla, 25,0 g tekočega parafina in 200,0 g belega vazelina",
      [(None, "faktor 250 : 100 = 2,5; žveplo in parafin po 10,0 · 2,5 = 25,0 g"), (None, "vazelin: 250 − 25,0 − 25,0 = 200,0 g")]),
    S("Raztopina s tremi učinkovinami", ["far_racunstvo"], "", [
        P(2, "Koliko gramov učinkovine in vode potrebujete za 20,0 g 15-% recepturne olajšave?", "3 g učinkovine in 17 g vode", [(None, "20,0 · 0,15 = 3,0 g; 20,0 − 3,0 = 17,0 g")]),
        P(3, "Imate 15-% recepturne olajšave učinkovin A, B in C. Koliko gramov olajšav in vode potrebujete za 350 g raztopine po receptu: Rp./ Medicamenti A 0,5; Medicamenti B, Medicamenti C aa 2,5; "
             "Aquae purificatae ad 100,0?", "11,67 g olajšave A, po 58,33 g olajšave B in C ter 221,67 g vode",
          [(None, "A: 350 · 0,005 = 1,75 g → 1,75 : 0,15 = 11,67 g olajšave"), (None, "B in C: 350 · 0,025 = 8,75 g → 58,33 g olajšave vsake"),
           (None, "voda: 350 − 11,67 − 2 · 58,33 = 221,67 g")]),
    ]),
    K("far_racunstvo", 4,
      "Koliko mL 96-% (V/V) in koliko mL 70-% (V/V) etanola potrebujete za 1,5 L 84-% (V/V) etanola? Tabela: 96,0 % V/V = 93,84 % m/m, 807,42 kg/m³; 84,0 % V/V = 78,20 % m/m, 847,82 kg/m³; "
      "70,0 % V/V = 62,39 % m/m, 885,56 kg/m³.",
      "791,78 mL 96-% etanola in 714,16 mL 70-% etanola",
      [(None, "84-% etanol: 1500 mL · 0,84782 = 1271,73 g, v njem 1271,73 · 0,7820 = 994,49 g čistega etanola"),
       (None, "masa 96-% x: 0,9384 x + 0,6239 (1271,73 − x) = 994,49 → x = 639,30 g; 70-%: 632,43 g (mešalni križ da enak rezultat)"),
       (None, "V(96-%) = 639,30 : 0,80742 = 791,78 mL; V(70-%) = 632,43 : 0,88556 = 714,16 mL")]),
    K("far_racunstvo", 4,
      "Izračunajte dovoljena in dejanska odmerka (enkratni in dnevni) za 6 let starega otroka. Največji odmerek za odraslega je 120 mg enkratno in 240 mg na dan. Žlička meri 5 mL. "
      "Augsbergerjeva formula: d = (4 · leta + 20) · D : 100. Rp./ Sirup 100 mg/5 mL 150,0 mL; Da lag. No. I; D. s.: 3-x/dan ½ žličke. Ali smemo izdati zdravilo?",
      "dovoljeno 52,8 mg enkratno in 105,6 mg na dan; dejansko 50 mg in 150 mg; ne smemo ga izdati, ker je dnevni odmerek prekoračen",
      [(None, "(4 · 6 + 20) : 100 = 0,44; 0,44 · 120 = 52,8 mg; 0,44 · 240 = 105,6 mg"), (None, "½ žličke = 2,5 mL = 50 mg; 3 · 50 = 150 mg > 105,6 mg")]),
    K("far_racunstvo", 4,
      "Svečke vlivamo: Rp./ Medicamenti A 0,2; Medicamenti B 0,3; Adeps solidus q. s.; M. f. supp.; Dentur tales doses No. XL. Masa prazne svečke je 1,80 g, faktor izpodrivanja za A je 0,75, za B 0,80, "
      "pri vlivanju izgubimo 5 % mase. Koliko učinkovin in podlage potrebujemo?",
      "8,40 g učinkovine A, 12,60 g učinkovine B in 59,22 g trde masti",
      [(None, "brez izgub: A 40 · 0,2 = 8,0 g; B 40 · 0,3 = 12,0 g; mast 40 · 1,80 − (8,0 · 0,75 + 12,0 · 0,80) = 72,0 − 15,6 = 56,40 g"),
       (None, "s 5 % izgub pomnožimo z 1,05: 8,40 g, 12,60 g, 59,22 g"), (None, "Brez izgub priznajo 2 točki.")]),
    S("Kalcijev klorid heksahidrat", ["far_analiza"],
      "0,200 g vzorca raztopimo v 100 mL vode, dodamo NaOH in indikator ter titriramo z 0,1 M EDTA (f = 1,0075); porabimo 9,47 mL. Farmakopeja zahteva 97,0 do 103,0 % CaCl₂ · 6H₂O.", [
        P(1, "Napišite in uredite reakcijo pri titraciji.", "Ca²⁺ + H₂Y²⁻ → CaY²⁻ + 2H⁺", "Brez nabojev se ne prizna."),
        P(2, "Izračunajte masni odstotek CaCl₂ · 6H₂O v vzorcu.", "104,51 %",
          [(None, "n = 9,47 · 0,1 · 1,0075 = 0,9541 mmol; m = 0,9541 · 219,08 = 209,02 mg"), (None, "w = 209,02 : 200 = 104,51 %")]),
        P(1, "Ali vzorec ustreza farmakopeji?", "Ne, ker vsebnost presega 103,0 %.", "Previsoka vsebnost pri hidratu navadno pomeni, da je izgubil del kristalne vode."),
    ]),
    S("Natrijev saharinat", ["far_analiza"],
      "Natrijev saharinat (C₇H₄NNaO₃S) ustreza, če ga vsebuje 99,0 do 101,0 %. 0,2856 g vzorca raztopimo v vodi, dodamo 25,0 mL 0,1 M AgNO₃, presežek titriramo z 0,1 M KSCN (f = 0,9916) "
      "in porabimo 11,57 mL; slepi preizkus porabi 25,34 mL KSCN. Saharinat reagira z AgNO₃ v razmerju 1 : 1.", [
        P(1, "Napišite reakcijo med AgNO₃ in KSCN.", "AgNO₃ + KSCN → AgSCN + KNO₃", ""),
        P(3, "Koliko miligramov natrijevega saharinata vsebuje vzorec?", "280,15 mg",
          [(None, "n = (25,34 − 11,57) · 0,1 · 0,9916 = 1,3654 mmol"), (None, "m = 1,3654 · 205,17 = 280,15 mg (odgovor mora biti v mg)")]),
        P(1, "Ali vzorec ustreza farmakopeji?", "Ne, vsebuje 98,10 %, kar je manj od 99,0 %.", [(None, "280,15 : 285,6 = 98,10 %")]),
    ]),
    S("Cinkov oksid v pasti", ["far_analiza"],
      "4,9302 g cinkove paste raztopimo v HCl, netopne snovi odfiltriramo in cink oborimo z 8-hidroksikinolinom kot ZnC₁₈H₁₂N₂O₂. Masa produkta je 5,2909 g.", [
        P(1, "Izračunajte gravimetrični faktor.", "F_g = 0,2302", [(None, "F_g = M(ZnO) : M(ZnC₁₈H₁₂N₂O₂) = 81,38 : 353,7 = 0,2302")]),
        P(3, "Koliko miligramov cinkovega oksida vsebuje 1 g paste?", "247,04 mg",
          [(None, "m(ZnO) = 5,2909 · 0,2302 = 1,21797 g"), (None, "na 1 g paste: 1,21797 : 4,9302 = 0,24704 g = 247,04 mg")]),
    ]),
]
