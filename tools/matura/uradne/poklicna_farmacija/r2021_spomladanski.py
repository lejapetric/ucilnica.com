# Farmacija, poklicna matura, spomladanski rok 2021 (P211-F401-1-1), prvi rok s farmacijo kot drugim predmetom.
# Naloge RIC, rešitve po navodilih za ocenjevanje P211-F401-1-3; razlage so naše.
LETO, ROK = 2021, "spomladanski"
DATUM = "četrtek, 10. junij 2021"
MINUT = 90
TOCKE = (34,)
PRIPOMOCKI = "Dovoljeni sta numerično žepno računalo in priloga s periodnim sistemom. Pri vsaki nalogi mora biti jasno predstavljena pot do rezultata, rezultat mora imeti enoto."
RIC = {
    "pola": "https://www.ric.si/mma/p211-f401-1-1-pdf/2021101409222810/?m=1634196148",
    "ocenjevanje": "https://www.ric.si/mma/p211-f401-1-3-pdf/2021101409222823/?m=1634196148",
}

NALOGE = [
    S("Koncentracija suspenzije", ["far_racunstvo"], "", [
        P(2, "V kateri masni koncentraciji bi izdelali suspenzijo, če je enkratni odmerek 250 mg in pacient jemlje 3-x na dan po 1 žličko (5 mL)?", "50 mg/mL (0,05 g/mL)",
          [(None, "en odmerek je ena žlička: 250 mg v 5 mL = 50 mg/mL")]),
        P(2, "Koliko gramov učinkovine bi potrebovali za 300 mL suspenzije s koncentracijo 0,07 g/mL?", "21 g", [(None, "300 mL · 0,07 g/mL = 21 g")]),
    ]),
    S("Praški z metildigoksinom", ["far_racunstvo", "far_farmacevtske_oblike"], "", [
        P(2, "Koliko gramov metildigoksina in laktoze potrebujete za 30,0 g 1-% trituriranega praška?", "0,3 g metildigoksina in 29,7 g laktoze", [(None, "30,0 · 0,01 = 0,3 g; 30,0 − 0,3 = 29,7 g")]),
        P(3, "Koliko triturata in laktoze potrebujete za: Rp./ Methyldigoxini 0,00015; Lactosi q. s.; M. f. plv.; Da tales doses No. XXX? En prašek ima 0,2 g.", "0,45 g triturata in 5,55 g laktoze",
          [(None, "metildigoksin: 30 · 0,00015 = 0,0045 g → 0,0045 : 0,01 = 0,45 g triturata"), (None, "vsi praški: 30 · 0,2 = 6,0 g; laktoza 6,0 − 0,45 = 5,55 g"),
           (None, "Zelo majhne odmerke močnih učinkovin vgrajujemo s triturati, da jih lahko natančno odtehtamo.")]),
    ]),
    S("Etanolna raztopina kafre", ["far_racunstvo"],
      "Recept: Camphora 10,0 g; Aethanolum 90-% (V/V) 70,0 g; Aqua purificata 20,0 g. Namesto 90-% etanola uporabite 96-% etanol.", [
        P(None, tabela(["% V/V etanol", "% m/m etanol", "gostota (g/mL)"], [["96,0", "93,84", "0,80742"], ["90,0", "85,66", "0,82918"]])),
        P(1, "Koliko gramov 96-% etanola potrebujete?", "63,90 g", [(None, "čisti etanol: 70,0 · 0,8566 = 59,96 g; 59,96 : 0,9384 = 63,90 g")]),
        P(1, "Kolikim mililitrom ustreza ta masa?", "79,14 mL", [(None, "63,90 : 0,80742 = 79,14 mL")]),
        P(1, "Koliko gramov vode potrebujete?", "26,10 g", [(None, "20,0 + (70,0 − 63,90) = 26,10 g")]),
        P(1, "Napišite odgovore na vsa vprašanja.", "Potrebujemo 63,90 g (79,14 mL) 96-% etanola in 26,10 g vode.", ""),
    ]),
    S("Odmerki praškov", ["far_racunstvo"],
      "Otroku je predpisano: Rp./ Medicamenti 0,3; Lactosi q. s.; M. f. plv.; Da tales doses No. XX; D. s.: 3-x/dan 1 prašek. Največji enkratni odmerek za otroka je 0,40 g, največji dnevni 0,80 g.", [
        P(2, "Izračunajte enkratni in dnevni odmerek.", "enkratni 0,30 g, dnevni 0,90 g", [(None, "en prašek 0,3 g; 3 · 0,3 = 0,9 g")]),
        P(1, "Primerjajte ju z največjima odmerkoma.", "Enkratni ustreza (0,30 g < 0,40 g), dnevni ne (0,90 g > 0,80 g).", ""),
        P(1, "Ali zdravilo lahko izdamo?", "Ne, ker dejanski dnevni odmerek presega največji dnevni odmerek.", ""),
    ]),
    S("Praški z metilfenobarbitalom", ["far_racunstvo", "far_farmacevtske_oblike"],
      "Recept za 7 let starega otroka: Rp./ Metilfenobarbital tbl. a 0,03; D. scat. No. II (duo); S.: 3-x/dan 2 tableti. V škatlici je 30 tablet. Tablete za odrasle imajo 0,2 g učinkovine in tehtajo 0,34 g. "
      "Vsak prašek naj vsebuje toliko učinkovine kot 2 tableti za otroke, masa praška naj bo 0,1 g.", [
        P(1, "Koliko praškov morate izdelati?", "30 praškov", [(None, "2 · 30 = 60 tablet; po 2 tableti v prašku: 30 praškov")]),
        P(1, "Koliko učinkovine morajo vsebovati vsi praški?", "1,8 g", [(None, "60 · 0,03 g = 1,8 g")]),
        P(1, "Koliko tablet za odrasle potrebujete?", "9 tablet", [(None, "1,8 : 0,2 = 9")]),
        P(1, "Koliko laktoze potrebujete? Utemeljite.", "nič (0 g), ker imajo zdrobljene tablete že dovolj veliko maso",
          [(None, "9 · 0,34 = 3,06 g je več kot 30 · 0,1 = 3,0 g")]),
    ]),
    S("Salicilna kislina v vazelinu", ["far_analiza"],
      "Določamo salicilno kislino (C₇H₆O₃, ena kislinska skupina) v 5-% salicilnem vazelinu. 3,062 g vzorca ekstrahiramo z etanolom, dodamo vodo in titriramo z 0,1 M NaOH (f = 0,9856) ob fenolftaleinu; porabimo 11,12 mL.", [
        P(1, "Zapišite množinsko razmerje med salicilno kislino in NaOH.", "n(salicilna kislina) : n(NaOH) = 1 : 1", "Fenolna skupina je prešibka kislina, titriramo le karboksilno."),
        P(2, "Izračunajte masni odstotek salicilne kisline v mazilu.", "4,94 %",
          [(None, "n = 11,12 · 0,1 · 0,9856 = 1,0960 mmol; m = 1,0960 · 138,12 = 151,38 mg"), (None, "w = 151,38 : 3062 = 4,94 %")]),
        P(1, "Dovoljeno odstopanje je 5 %. Izračunajte meje in utemeljite, ali mazilo ustreza.", "Meje so 4,75 do 5,25 %; 4,94 % je v mejah, mazilo ustreza.", ""),
    ]),
    S("Standardna raztopina sulfata", ["far_analiza"],
      "Standardna raztopina naj vsebuje 0,1 g SO₄²⁻/L (100 ppm). K 50 mL dodamo 5 mL 0,1 M BaCl₂, oborino odfiltriramo in presežek BaCl₂ titriramo z 0,05 M EDTA (f = 0,9790); porabimo 9,18 mL.", [
        P(1, "Zapišite reakcijo obarjanja sulfatnih ionov.", "SO₄²⁻ + BaCl₂ → BaSO₄ + 2Cl⁻", "Brez nabojev se ne prizna."),
        P(1, "Zapišite reakcijo pri titraciji.", "Ba²⁺ + H₂Y²⁻ → BaY²⁻ + 2H⁺", ""),
        P(2, "Izračunajte masno koncentracijo sulfata, tudi v ppm.", "0,0973 g/L = 97,3 ppm",
          [(None, "BaCl₂: 0,5000 mmol; EDTA: 9,18 · 0,05 · 0,9790 = 0,4494 mmol; sulfata 0,0506 mmol"), (None, "m = 0,0506 · 96,06 = 4,865 mg v 50 mL → 0,0973 g/L")]),
        P(1, "Ali raztopina ustreza zahtevi 95,0 do 105,0 ppm?", "Da, 97,3 ppm je v mejah.", ""),
    ]),
    S("Kalcij v šumečih tabletah", ["far_analiza"],
      "20 tablet tehta 61,4173 g. 0,7994 g zdrobljene mase raztopimo in kalcij oborimo z amonijevim oksalatom. Masa posušenega kalcijevega oksalata je 249,97 mg.", [
        P(1, "Napišite in uredite reakcijo: Ca²⁺ + (NH₄)₂C₂O₄ →", "Ca²⁺ + (NH₄)₂C₂O₄ → CaC₂O₄ + 2NH₄⁺", ""),
        P(1, "Izračunajte gravimetrični faktor.", "F_g = 0,3129", [(None, "F_g = M(Ca) : M(CaC₂O₄) = 40,08 : 128,10 = 0,3129")]),
        P(2, "Izračunajte vsebnost kalcija v eni tableti (v mg).", "300,44 mg",
          [(None, "v vzorcu: 249,97 · 0,3129 = 78,21 mg; tableta tehta 61,4173 : 20 = 3,0709 g"), (None, "78,21 · 3,0709 : 0,7994 = 300,44 mg")]),
    ]),
]
