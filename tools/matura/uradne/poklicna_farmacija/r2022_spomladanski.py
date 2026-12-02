# Farmacija, poklicna matura, spomladanski rok 2022 (P221-F401-1-1). Naloge RIC, rešitve po navodilih za ocenjevanje
# P221-F401-1-3; razlage so naše. Strukturna formula pri 7. nalogi je opisana z besedilom.
LETO, ROK = 2022, "spomladanski"
DATUM = "četrtek, 9. junij 2022"
MINUT = 90
TOCKE = (34,)
PRIPOMOCKI = "Dovoljeni sta numerično žepno računalo in priloga s periodnim sistemom. Pri vsaki nalogi mora biti jasno predstavljena pot do rezultata, rezultat mora imeti enoto."
RIC = {
    "pola": "https://www.ric.si/mma/P221-F401-1-1.pdf/2022101107541660/?m=1665467656",
    "ocenjevanje": "https://www.ric.si/mma/P221-F401-1-3.pdf/2022101107541423/?m=1665467654",
}

NALOGE = [
    S("Mazilo s salicilno kislino", ["far_racunstvo", "far_farmacevtske_oblike"],
      "Rp./ Salicilna kislina, Etanol 96-%, Makrogol 400 aa 10,0; Izopropilni miristat, Olivno olje aa ad 100,0; Misce fiat unguentum; Da tales scatulas No. III (tres)", [
        P(3, "Koliko gramov posameznih sestavin potrebujete?", "po 30,0 g salicilne kisline, etanola in makrogola 400 ter po 105,0 g izopropilnega miristata in olivnega olja",
          [(None, "en lonček: po 10,0 g prvih treh sestavin, ostanek 70,0 g razdelimo na dva enaka dela (po 35,0 g)"), (None, "trije lončki: 3 · 10,0 = 30,0 g in 3 · 35,0 = 105,0 g"),
           (None, "Pravilno samo za en lonček prinese 2 točki.")]),
        P(1, "Koliko odstotkov salicilne kisline vsebuje mazilo?", "10 %", [(None, "10,0 g v 100,0 g")]),
    ]),
    S("Redčenje mazila z betametazonom", ["far_racunstvo", "far_farmacevtske_oblike"], "", [
        P(2, "Industrijsko mazilo z betametazonom ima jakost 0,5 mg/1 g. Koliko odstotkov učinkovine vsebuje?", "0,05 %", [(None, "0,5 mg : 1000 mg = 0,0005 = 0,05 %")]),
        P(3, "Predpisanih je 150 g mazila z 0,01 % betametazona. Industrijsko mazilo redčimo z mazilom z lanolinskimi alkoholi z vodo, ki ga sestavljata enaka dela vode in mazila z lanolinskimi alkoholi. "
             "Koliko industrijskega mazila, mazila z lanolinskimi alkoholi in vode potrebujete?", "30 g industrijskega mazila, 60 g mazila z lanolinskimi alkoholi in 60 g vode",
          [(None, "betametazon: 150 · 0,0001 = 0,015 g; industrijsko mazilo: 0,015 : 0,0005 = 30,00 g"), (None, "ostanek 120 g: 60,00 g vode in 60,00 g mazila z lanolinskimi alkoholi")]),
    ]),
    K("far_racunstvo", 4,
      "Pripraviti morate 500 mL 70-% (V/V) etanola, na voljo pa imate le 300 mL 96-% (V/V) etanola in vodo (1000 kg/m³). Ali bo 300 mL 96-% etanola zadoščalo? Utemeljite. "
      "Tabela: 96 % V/V = 93,84 % m/m, 807,42 kg/m³; 70 % V/V = 62,39 % m/m, 885,56 kg/m³.",
      "Ne zadošča: potrebujemo 294,38 g (364,54 mL) 96-% etanola, imamo pa le 242,23 g (300 mL).",
      [(None, "70-% etanol: 500 mL · 0,88556 = 442,78 g; čistega etanola 442,78 · 0,6239 = 276,25 g"),
       (None, "potreben 96-% etanol: 276,25 : 0,9384 = 294,38 g = 364,54 mL; imamo 300 mL · 0,80742 = 242,23 g"),
       (None, "Drug način: iz 242,23 g dobimo le 364,34 g (411,4 mL) 70-% etanola.")]),
    S("Paracetamol za otroka", ["far_racunstvo", "far_otc_prebavila_dihala"],
      "8-letni otrok (34 kg) ima recept: Rp./ Sirup paracetamol 250 mg/5 mL 100 mL; D. s.: 4-x/dan 1 žlička (5 mL). Največji dnevni odmerek za otroke je 60 mg/kg, največji enkratni za 8-letnika 500 mg.", [
        P(2, "Izračunajte dejanski enkratni in dnevni odmerek.", "enkratni 250 mg, dnevni 1000 mg", [(None, "1 žlička = 250 mg; 4 · 250 = 1000 mg")]),
        P(1, "Primerjajte ju z največjima odmerkoma.", "250 mg < 500 mg in 1000 mg < 2040 mg", [(None, "največji dnevni: 60 · 34 = 2040 mg")]),
        P(1, "Ali zdravilo lahko izdamo?", "Da, ker sta dejanska odmerka nižja od največjih dovoljenih.", ""),
    ]),
    S("Praški z metoprololom", ["far_racunstvo", "far_farmacevtske_oblike"],
      "Recept za 1 leto starega otroka: Rp./ Metoprolol tartrat plv. a 0,004; D. tal. dos. No. XXV; S.: 2-x/dan 1 prašek. Uporabimo tablete za odrasle s 50,0 mg (masa 150 mg); prašek naj ima 0,1 g.", [
        P(1, "Koliko miligramov učinkovine morajo vsebovati vsi praški?", "100 mg", [(None, "25 · 4 mg = 100 mg")]),
        P(1, "Koliko tablet potrebujete?", "2 tableti", [(None, "100 : 50 = 2")]),
        P(1, "Koliko laktoze potrebujete?", "2,2 g", [(None, "25 · 0,1 g = 2,5 g; tablete 2 · 0,150 = 0,3 g; laktoza 2,2 g")]),
        P(1, "Za koliko dni zadoščajo praški?", "za 12,5 dneva (12 dni)", [(None, "25 : 2 = 12,5")]),
    ]),
    S("Srebrov nitrat v kapljicah za oko", ["far_analiza"],
      "Vsebino 20 enoodmernih vsebnikov (po 0,5 mL) razredčimo do 50 mL, nakisamo s HNO₃ in titriramo z 0,1 M NH₄SCN (f = 0,9447) ob FeNH₄(SO₄)₂ do rdeče barve; porabimo 6,25 mL.", [
        P(1, "Zapišite reakcijo pri titraciji.", "AgNO₃ + NH₄SCN → AgSCN + NH₄NO₃", ""),
        P(2, "Izračunajte maso AgNO₃ v enem vsebniku (v mg).", "5,02 mg",
          [(None, "n = 6,25 · 0,1 · 0,9447 = 0,5904 mmol; m = 0,5904 · 169,87 = 100,30 mg v 20 vsebnikih"), (None, "100,30 : 20 = 5,02 mg")]),
        P(1, "Koliko odstotkov AgNO₃ vsebuje raztopina (gostota kot voda)?", "1,00 %", [(None, "5,02 mg v 0,5 g = 500 mg: 1,00 %")]),
    ]),
    S("Kofein v tabletah", ["far_analiza"],
      "Tablete vsebujejo 65,00 mg kofeina (C₈H₁₀N₄O₂), povprečna tableta tehta 652,00 mg. 1,64 g tabletne mase s H₂SO₄ in 20,00 mL 0,1 M joda (f = 1,0102) tvori oborino kofein · HI · I₄ "
      "(reakcija: kofein + 2I₂ + KI → kofein · HI · I₄ + KHSO₄). Presežni jod titriramo z 0,10 M Na₂S₂O₃ (f = 1,0023) ob škrobu; porabimo 5,86 mL.", [
        P(1, "Zapišite množinsko razmerje med kofeinom in jodom.", "n(kofein) : n(I₂) = 1 : 2", ""),
        P(1, "Uredite reakcijo pri titraciji in zapišite razmerje: I₂ + Na₂S₂O₃ → NaI + Na₂S₄O₆.", "I₂ + 2Na₂S₂O₃ → 2NaI + Na₂S₄O₆; n(I₂) : n(Na₂S₂O₃) = 1 : 2", ""),
        P(2, "Izračunajte maso kofeina v eni tableti.", "66,66 mg",
          [(None, "I₂ dodan: 20,00 · 0,1 · 1,0102 = 2,0204 mmol; presežek: 5,86 · 0,1 · 1,0023 : 2 = 0,2937 mmol"),
           (None, "s kofeinom: 1,7267 mmol I₂ → 0,8634 mmol kofeina; m = 0,8634 · 194,19 = 167,68 mg"), (None, "v tableti: 167,68 · 652,00 : 1640 = 66,66 mg")]),
        P(1, "Ali tablete ustrezajo pri dovoljenem 5-% odstopanju?", "Da, meje so 61,75 do 68,25 mg in 66,66 mg je v intervalu.", ""),
    ]),
    S("Magnezij v šumečih tabletah", ["far_analiza"],
      "Povprečna šumeča tableta tehta 2,4101 g. 1,8007 g zmesi raztopimo v HCl v 50-mL bučki. 20 mL vzorca obarjamo z 8-hidroksikinolinom; nastane MgC₁₈H₁₂N₂O₂ z maso 1,1832 g.", [
        P(1, "Izračunajte gravimetrični faktor.", "F_g = 0,0778", [(None, "F_g = M(Mg) : M(MgC₁₈H₁₂N₂O₂) = 24,31 : 312,6 = 0,0778")]),
        P(3, "Koliko miligramov magnezija vsebuje ena tableta?", "308,01 mg",
          [(None, "v 20 mL: 1,1832 · 0,0778 = 92,05 mg"), (None, "v 50 mL: 92,05 · 2,5 = 230,1 mg; v tableti: 230,1 · 2,4101 : 1,8007 = 308,01 mg"),
           (None, "Zaradi zaokroževanja F_g je pravilno od 307,88 do 308,01 mg.")]),
    ]),
]
