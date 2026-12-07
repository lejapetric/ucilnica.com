# Farmacija, poklicna matura, spomladanski rok 2024 (P241-F401-1-1). Naloge RIC, rešitve po navodilih za ocenjevanje
# P241-F401-1-3; razlage so naše. Strukturna formula citronske kisline pri 6. nalogi je opisana z besedilom.
LETO, ROK = 2024, "spomladanski"
DATUM = "četrtek, 6. junij 2024"
MINUT = 90
TOCKE = (34,)
PRIPOMOCKI = "Dovoljeni sta numerično žepno računalo in priloga s periodnim sistemom. Pri vsaki nalogi mora biti jasno predstavljena pot do rezultata, rezultat mora imeti enoto."
RIC = {
    "pola": "https://www.ric.si/mma/P241-F401-1-1.pdf/2024100320272542/?m=1727980045",
    "ocenjevanje": "https://www.ric.si/mma/P241-F401-1-3.pdf/2024100320272575/?m=1727980045",
}

NALOGE = [
    K("far_racunstvo", 4,
      "Pripraviti morate 2,5-% dermalno suspenzijo z ihtamolom. Podlaga brez ihtamola ima sestavo: Zinci oxydum, Talcum aa 20,0 g; Glycerolum 85 per centum 30,0 g; Aqua ad iniectabilia ad 100,0 g. "
      "Koliko gramov ihtamola, cinkovega oksida, smukca, 85-% glicerola in vode potrebujete za 30,0 g suspenzije?",
      "0,75 g ihtamola, po 5,85 g cinkovega oksida in smukca, 8,78 g 85-% glicerola in 8,78 g vode",
      [(None, "ihtamol: 30,0 · 0,025 = 0,75 g; podlage je 30,0 − 0,75 = 29,25 g"),
       (None, "cinkov oksid in smukec: po 29,25 · 0,20 = 5,85 g; glicerol: 29,25 · 0,30 = 8,775 g; voda: 29,25 − 2 · 5,85 − 8,775 = 8,775 g")]),
    S("Mazilo z etinilestradiolom", ["far_racunstvo", "far_farmacevtske_oblike"], "Etinilestradiol imamo v obliki 0,1-% mazila triturata v hladilnem mazilu.", [
        P(2, "Koliko gramov učinkovine in hladilnega mazila potrebujemo za 30,0 g triturata?", "0,03 g etinilestradiola in 29,97 g hladilnega mazila",
          [(None, "30,0 · 0,001 = 0,03 g; 30,0 − 0,03 = 29,97 g")]),
        P(3, "Koliko gramov triturata in hladilnega mazila potrebujete za: Rp./ Ethinylestradiolum 0,0002; Unguentum emolliens ad 20,0; M. f. ung.?",
          "0,20 g triturata in 19,80 g hladilnega mazila", [(None, "triturat: 0,0002 g : 0,001 = 0,20 g; hladilno mazilo: 20,0 − 0,20 = 19,80 g")]),
    ]),
    S("Redčenje 70-% etanola", ["far_racunstvo"], "500 mL 70-% (V/V) etanola razredčimo s prečiščeno vodo (1000 kg/m³) do 50-% (V/V) etanola.", [
        P(None, tabela(["% V/V etanol", "% m/m etanol", "gostota (kg/m³)"], [["70,0", "62,39", "885,56"], ["50,0", "42,43", "930,14"]])),
        P(1, "Kolikšna je masa 500 mL 70-% etanola?", "442,78 g", [(None, "500 · 0,88556 = 442,78 g")]),
        P(1, "Koliko mililitrov vode moramo dodati?", "208,29 mL",
          [(None, "čisti etanol: 442,78 · 0,6239 = 276,25 g; 50-% etanol: 276,25 : 0,4243 = 651,07 g"), (None, "voda: 651,07 − 442,78 = 208,29 g = 208,29 mL")]),
        P(1, "Koliko gramov 50-% etanola dobimo?", "651,07 g", ""),
        P(1, "Napišite odgovore na vsa vprašanja.", "Masa 70-% etanola je 442,78 g, dodati moramo 208,29 mL vode in dobimo 651,07 g 50-% etanola.", ""),
    ]),
    S("Ibuprofen za otroke", ["far_racunstvo", "far_otc_prebavila_dihala"],
      "Peroralna suspenzija vsebuje 20 mg/mL ibuprofena, steklenička ima 100 mL. Običajni dnevni odmerek pri otrocih je 20 mg/kg telesne mase, razdeljen v 4 odmerke.", [
        P(1, "Koliko miligramov ibuprofena v enem odmerku prejme 24 kg težak otrok?", "120 mg", [(None, "20 mg/kg · 24 kg = 480 mg na dan; 480 : 4 = 120 mg")]),
        P(1, "Koliko mililitrov suspenzije mora zaužiti z enkratnim odmerkom?", "6 mL", [(None, "120 mg : 20 mg/mL = 6 mL")]),
        P(1, "Po cepljenju je priporočeni odmerek 2,5 mL. Koliko miligramov ibuprofena prejme otrok?", "50 mg", [(None, "2,5 mL · 20 mg/mL = 50 mg")]),
        P(1, "Za koliko dni zadostuje steklenička otroku s 30 kg?", "za 3,3 dneva (3 dni)", [(None, "30 · 20 = 600 mg = 30 mL na dan; 100 mL : 30 mL = 3,3 dneva")]),
    ]),
    S("Acetazolamid iz tablet", ["far_racunstvo", "far_farmacevtske_oblike"],
      "Rp./ acetazolamid 25,0 mg/mL 100,0 mL; D. lag. No. II (duo); D. s.: 2-x/dan 1 žlička. Uporabimo tablete za odrasle z 250,0 mg učinkovine (masa tablete 588,0 mg), ki jih zdrobimo in suspendiramo v podlagi.", [
        P(1, "Koliko učinkovine potrebujemo?", "5000 mg (5,0 g)", [(None, "2 · 100,0 mL · 25,0 mg/mL = 5000 mg")]),
        P(1, "Koliko tablet za odrasle potrebujemo?", "20 tablet", [(None, "5000 : 250 = 20")]),
        P(1, "Koliko gramov suspenzijske podlage potrebujemo, če 50,0 mL zdravila tehta 57,5 g?", "218,24 g",
          [(None, "200 mL zdravila: 4 · 57,5 = 230,0 g; tablete: 20 · 0,588 = 11,76 g; podlaga: 230,0 − 11,76 = 218,24 g")]),
        P(1, "Žlička ima 5,0 mL. Za koliko dni zadostuje zdravilo?", "za 20 dni",
          [(None, "dnevno 2 · 5,0 = 10 mL; 200 : 10 = 20 dni"), (None, "Pravilen izračun cele naloge za eno stekleničko prinese 2 točki.")]),
    ]),
    S("Citronska kislina", ["far_analiza"],
      "0,550 g vzorca raztopimo v 50 mL vode in titriramo z 1,0 M NaOH (f = 1,0120) ob fenolftaleinu; porabimo 8,33 mL. "
      "Citronska kislina (C₆H₈O₇, na sliki strukturna formula) ima tri karboksilne skupine.", [
        P(1, "Zapišite in uredite reakcijo, ki poteče med titracijo.", "C₆H₈O₇ + 3NaOH → Na₃C₆H₅O₇ + 3H₂O", "Vse tri karboksilne skupine reagirajo, razmerje je 1 : 3."),
        P(1, "Koliko miligramov citronske kisline vsebuje vzorec?", "539,87 mg",
          [(None, "n(NaOH) = 8,33 · 1,0 · 1,0120 = 8,430 mmol; n(kisline) = 8,430 : 3 = 2,810 mmol"), (None, "m = 2,810 mmol · 192,12 mg/mmol = 539,87 mg")]),
        P(2, "Ali vzorec ustreza farmakopeji (99,5 do 100,5 %)? Utemeljite z izračunom.", "Ne: vsebuje 98,16 % (meje 547,25 do 552,75 mg), kar je manj od 99,5 %.",
          [(None, "w = 539,87 : 550 = 98,16 %")]),
    ]),
    S("Efedrin", ["far_analiza"],
      "Substanca je ustrezna, če vsebuje od 99,0 do 101,0 % efedrina (C₁₀H₁₅NO, ena bazična skupina). 0,2099 g vzorca raztopimo v etanolu, dodamo 20,00 mL 0,1 M HCl (f = 1,0240) "
      "in presežek titriramo z 0,1 M NaOH (f = 0,9981) ob metilrdečem; porabimo 7,7 mL.", [
        P(1, "Zapišite množinsko razmerje med efedrinom in HCl.", "n(efedrin) : n(HCl) = 1 : 1", ""),
        P(1, "Zapišite reakcijo, ki poteče med titracijo.", "HCl + NaOH → NaCl + H₂O", ""),
        P(2, "Izračunajte masni odstotek efedrina v vzorcu.", "100,72 %",
          [(None, "efedrin: 20,00 · 0,1 · 1,0240 − 7,7 · 0,1 · 0,9981 = 2,0480 − 0,7685 = 1,2795 mmol"), (None, "m = 1,2795 · 165,23 = 211,41 mg; w = 211,41 : 209,9 = 100,72 %")]),
        P(1, "Ali vzorec ustreza farmakopeji?", "Da, 100,72 % je med 99,0 in 101,0 %.", ""),
    ]),
    S("Natrijev diklofenakat, gravimetrija", ["far_analiza"],
      "Povprečna tableta tehta 324,0 mg. 0,8450 g tabletne mase raztopimo v vroči vodi, prefiltriramo in dodamo bakrov(II) acetat. Natrijev diklofenakat (C₁₄H₁₀Cl₂NO₂Na) z bakrovimi ioni "
      "tvori oborino Cu(C₁₄H₁₀Cl₂NO₂)₂ v razmerju 2 : 1. Masa oborine je 271,3 mg.", [
        P(1, "Izračunajte gravimetrični faktor.", "F_g = 0,9731", [(None, "F_g = 2 · 318,13 : 653,83 = 0,9731")]),
        P(1, "Izračunajte maso natrijevega diklofenakata v vzorcu (v mg).", "264,00 mg", [(None, "271,3 · 0,9731 = 264,00 mg")]),
        P(2, "Koliko miligramov natrijevega diklofenakata je v eni tableti?", "101,23 mg", [(None, "264,00 · 324,0 : 845,0 = 101,23 mg")]),
    ]),
]
