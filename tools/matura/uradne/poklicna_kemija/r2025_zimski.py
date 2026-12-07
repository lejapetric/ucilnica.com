# Zimski rok 2025 (februar 2026), poklicna matura, kemija, prave pole RIC P253-F101-1-1 in P253-F101-1-2;
# rešitve po navodilih za ocenjevanje P253-F101-1-3.
LETO, ROK, DATUM = 2025, "zimski", "torek, 3. februar 2026"
RIC = {"pola1": "https://www.ric.si/mma/P253-F101-1-1.pdf/2026041007492715/?m=1775800167",
       "pola2": "https://www.ric.si/mma/P253-F101-1-2.pdf/2026041007492771/?m=1775800167",
       "ocenjevanje": "https://www.ric.si/mma/P253-F101-1-3.pdf/2026041007492775/?m=1775800167"}

_shema11 = tabela(["Reakcija", "Produkt"], [
    ["$Ca(s) + O2(g)$ →", "A(s)"], ["A(s) + $H2O$ →", "B(s)"], ["B(s) + $HCl$ →", "Č(s) + $H2O(l)$"],
    ["A(s) + $CO2$ →", "C(s)"], ["C(s) →(1000 °C)", "D(s) + $CO2(g)$"], ["A(s) + C (ogljik) →", "E(s)"], ["E(s) + $H2O$ →", "F(g) + $Ca(OH)2(s)$"]])

POLA1 = [
    M("atom_periodni_sistem", "V atomu kateregakoli elementa je enako število",
      ["protonov, nevtronov in elektronov.", "protonov in elektronov.", "protonov in nevtronov.", "nevtronov in elektronov."], "B",
      [(None, "Atom je električno nevtralen, zato je protonov toliko kot elektronov. Nevtronov je lahko drugače.", "zgradba_atoma")]),
    M("vezi_zgradba_molekul", "Katera od naštetih snovi vsebuje kovalentne in ionske vezi?",
      ["Diamant.", "Metanamin.", "Amonijev nitrat.", "Magnezijev sulfid."], "C",
      [(None, "Med ionoma $NH4^+$ in $NO3^-$ je ionska vez, znotraj vsakega iona pa so kovalentne vezi.", "vez")]),
    M("vezi_zgradba_molekul", "Kateri od navedenih kristalov ima najnižje tališče?", ["Grafit.", "Litijev bromid.", "Baker.", "Fruktoza."], "D",
      [(None, "Fruktoza tvori molekulske kristale (šibke medmolekulske vezi), ostali so kovalentni, ionski oziroma kovinski kristali.", "kristali")]),
    M("atom_periodni_sistem", "Kako imenujemo elemente VI. (16.) skupine periodnega sistema?",
      ["Alkalijske kovine.", "Halkogeni.", "Halogeni.", "Zemljoalkalijske kovine."], "B",
      [(None, "Halkogeni so O, S, Se, Te; halogeni so v 17. skupini.", "pse")]),
    M("ogljikovodiki_pm", "Izberite pravilno ime spojine $(CH3)2C=C(CH2CH3)CH2CH2CH3$ (v poli je skeletna formula).",
      ["2-metil-3-pentilpent-2-en.", "4-metil-3-pentilpent-3-en.", "2-metil-3-etilheks-2-en.", "3-etil-2-metilheks-2-en."], "D",
      [(None, "Najdaljša veriga z dvojno vezjo ima 6 C-atomov, dvojna vez se začne pri C-2. Substituente navedemo po abecedi: etil pred metil.", "iupac")]),
    M("halogenirani_kisikove", "V katerem primeru so spojine razporejene po naraščajoči pH vrednosti (raztopine enakih koncentracij)?",
      ["Anilin, amonijak, dietilamin.", "Amonijak, anilin, dietilamin.", "Dietilamin, amonijak, anilin.", "Amonijak, dietilamin, anilin."], "A",
      [(None, "Anilin je najšibkejša baza (obroč odteguje elektronski par dušika), sekundarni alkilamin je močnejša baza od amoniaka.", "Kb")]),
    M("kovine_pm", "Katera trditev pravilno opiše zgradbo koordinacijske spojine $K4[Fe(CN)6]$?",
      ["Naboj koordinacijskega iona 4+, centralni ion $Fe^2+$, ligandi $CN^-$.", "Naboj koordinacijskega iona 4−, centralni ion $K^+$, ligandi $CN^-$.",
       "Naboj koordinacijskega iona 6−, centralni ion $Fe^3+$, ligandi $K^+$.", "Naboj koordinacijskega iona 4−, centralni ion $Fe^2+$, ligandi $CN^-$."], "D",
      [("x + 6 · (−1) = −4 ⇒ x = +2", "Štirje ioni $K^+$ uravnotežijo naboj 4− koordinacijskega iona.")]),
    M("mnozina_stehiometrija", "En mol spojine $CuSO4 · 5H2O$ sestavlja",
      ["pet molekul vode.", "manjša množina bakrovih(II) kakor sulfatnih(VI) ionov.", "6,02 · 10^23 bakrovih(II) ionov.", "enaindvajset atomov."], "C",
      [(None, "V enem molu je en mol ionov $Cu^2+$, to je N_A delcev.", "NA")]),
    M("reakcije_energija", "Kaj od naštetega je fizikalna sprememba?", ["Taljenje ledu.", "Kisanje vina.", "Fotosinteza.", "Gorenje propana."], "A",
      [(None, "Pri taljenju se spremeni le agregatno stanje, nova snov ne nastane.")]),
    M("agregatna_stanja", "Pri kakšni spremembi temperature in tlaka se prostornina neke množine plina vedno zmanjša?",
      ["Zmanjšamo tlak in znižamo temperaturo.", "Zmanjšamo tlak in zvišamo temperaturo.", "Povečamo tlak in znižamo temperaturo.", "Tlak in temperatura ne vplivata na prostornino plina."], "C",
      [("V = [[nRT|p]]", "Prostornina je sorazmerna s T in obratno sorazmerna s p.", "pV=nRT")]),
]

POLA2 = [
    S("", ["atom_periodni_sistem"], "V naravi sta dve stabilni obliki atomov broma: ^{79}Br in ^{81}Br.", [
        P(1, "Po čem se razlikujeta atoma broma in kako ju imenujemo?", "po številu nevtronov (masnem številu); izotopa",
          [("!po številu nevtronov; izotopa", "Oba imata 35 protonov.", "zgradba_atoma")]),
        P(1, "Atom ^{79}Br sprejme en elektron. Zapišite elektronsko konfiguracijo nastalega delca.", "1s^2 2s^2 2p^6 3s^2 3p^6 4s^2 3d^10 4p^6",
          [("!1s^2 2s^2 2p^6 3s^2 3p^6 4s^2 3d^10 4p^6", "Ion $Br^-$ ima 36 elektronov ([Kr]).", "konfiguracija")]),
    ]),
    S("", ["vezi_zgradba_molekul"], "Dopolnite podatke o spojini $PCl3$.", [
        P(2, "Strukturna formula z veznimi in neveznimi elektronskimi pari, oblika molekule in število neveznih elektronskih parov.", "piramidalna; 10 neveznih parov",
          [("P s tremi enojnimi vezmi na Cl in enim neveznim parom; vsak Cl ima tri nevezne pare", "", "vsepr"),
           ("!oblika: trikotna piramida", "Štiri elektronske skupine, ena je nevezna."), ("!nevezni pari: 1 + 3 · 3 = 10", "")]),
    ]),
    S("", ["halogenirani_kisikove", "ogljikovodiki_pm"], "Napišite formulo ali ime spojine (racionalna ali skeletna formula).", [
        P(2, "$HCOOCH3$ · 2-hidroksibutandiojska kislina · $CH3–CH=CH–CH3$ (v poli skeletna formula z metilnima skupinama na isti strani dvojne vezi) · toluen",
          "metil metanoat; $HOOC–CH(OH)–CH2–COOH$; cis-but-2-en; $C6H5–CH3$",
          [("!$HCOOCH3$: metil metanoat", "", "funkcionalne"), ("!$HOOC–CH(OH)–CH2–COOH$", "Štiri C-atomi, dve karboksilni skupini, OH na C-2."),
           ("!cis-but-2-en", ""), ("!toluen: $C6H5–CH3$", "Metilbenzen.")]),
    ]),
    S("", ["ogljikovodiki_pm", "halogenirani_kisikove"], "Reakcijske sheme štirih organskih reakcij:<br>A benzen →($HNO3$ / $H2SO4$) nitrobenzen<br>"
      "B $CH3–CO–CH3$ →($LiAlH4$) $CH3–CH(OH)–CH3$<br>C ciklopentanol →(Δ / $H2SO4$) ciklopenten<br>D $CH3–CHBr–CH3$ →($CH3ONa$) $CH3–CH(OCH3)–CH3$", [
        P(2, "Opredelite tip (mehanizem) vsake reakcije.", "A S_E, B redukcija, C eliminacija, D S_N",
          [("!A: elektrofilna substitucija", "", "substitucija"), ("!B: redukcija", "Keton se reducira v sekundarni alkohol."),
           ("!C: eliminacija", "Odcepi se voda, nastane dvojna vez.", "eliminacija"), ("!D: nukleofilna substitucija", "Metoksidni ion zamenja bromid.")]),
    ]),
    S("", ["kisline_baze_pm"], "Indikator metiloranž dodamo k brezbarvnima raztopinama A in B. Raztopina A se obarva rdeče, raztopina B rumeno. Izberite pravilno navedbo.", [
        P(2, "Raztopina A ima pH večji/manjši od 7. pH raztopine B je v bazičnem/kislem/nevtralnem območju. pH raztopine B je večji/manjši od pH raztopine A. "
             "V raztopini A je koncentracija hidroksidnih ionov večja/manjša/enaka kakor v B.", "manjši; bazičnem; večji; manjša",
          [("!manjši; bazičnem; večji; manjša", "Metiloranž je rdeč v kislem in rumen v bazičnem (pri pH nad približno 4,4). Po odgovoru RIC je B bazična.")]),
    ]),
    S("", ["raztopine_pm", "racunanje_raztopine"], "Topnost pri 20 °C: $MgSO4$ 25,5 g/100 g vode, $Al2(SO4)3$ 36,4 g/100 g vode.", [
        P(1, "Koliko magnezijevega sulfata je treba raztopiti v 230 g vode za nasičeno raztopino?", "58,7 g",
          [("!m = 230 g · [[25,5 g|100 g]] = 58,7 g", "", "topnost")]),
        P(1, "Koliko odstotna je nasičena raztopina aluminijevega sulfata?", "26,7 %",
          [("!w = [[36,4 g|136,4 g]] = 26,7 %", "Masa raztopine je 100 g vode + 36,4 g soli.", "w")]),
    ]),
    S("", ["kovine_pm", "mnozina_stehiometrija"], "Košček natrija vržemo v vodo. Eden od produktov je plin.", [
        P(1, "Zapišite urejeno enačbo reakcije.", "$2Na + 2H2O → 2NaOH + H2$", [("!$2Na + 2H2O → 2NaOH + H2$", "", "alkalijske")]),
        P(1, "Koliko g natrija je reagiralo, če je nastalo 150 mL plina pri 20 °C in 101,3 kPa?", "0,287 g",
          [("n($H2$) = [[101,3 kPa · 0,150 L|8,314 J/(mol K) · 293 K]] = 6,23 · 10^-3 mol", "", "pV=nRT"),
           ("n($Na$) = 2n($H2$) = 1,25 · 10^-2 mol", "", "stehiometrija"), ("!m = 1,25 · 10^-2 mol · 22,99 g/mol = 0,287 g", "")]),
    ]),
    S("", ["mnozina_stehiometrija"], "Kolikšna je masa železa v 20 kg železove rude, ki vsebuje 79,0 % železovega(II) karbonata, $FeCO3$?", [
        P(2, "Račun.", "7,62 kg",
          [("m($FeCO3$) = 0,790 · 20 kg = 15,8 kg", "", "w"), ("w(Fe) = [[55,85|115,86]] = 0,482", "Masni delež železa v $FeCO3$.", "Mr"),
           ("!m(Fe) = 15,8 kg · 0,482 = 7,62 kg", "")]),
    ]),
    S("", ["zrak_voda_nekovine"], "Dopolnite povedi o žveplu in njegovih spojinah.", [
        P(2, "Elementarno žveplo je ___ barve. Pri gorenju žvepla nastaja plin ___. Radij atoma žvepla je ___ od radija sulfidnega iona. V raztopini žveplove kisline se metiloranž obarva ___.",
          "rumene; $SO2$; manjši; rdeče",
          [("!rumene; $SO2$ (žveplov dioksid); manjši; rdeče", "Anion ima več elektronov kot atom, zato je večji; kislina obarva metiloranž rdeče.")]),
    ]),
    S("", ["biomolekule_pm"], "Dana je formula testosterona." + opis("steroidno ogrodje iz štirih zlitih obročev; na prvem obroču je ketonska skupina C=O ob dvojni vezi, na petčlenskem obroču pa hidroksilna skupina –OH; ob obročih sta dve metilni skupini."), [
        P(1, "V katero skupino lipidov uvrščamo testosteron?", "neumiljivi lipidi (steroidi)",
          [("!steroidi, neumiljivi lipidi", "Nima estrskih vezi, zato ga ne moremo umiliti.", "biomolekule")]),
        P(1, "Zapišite imeni obeh kisikovih funkcionalnih skupin v testosteronu.", "karbonilna in hidroksilna skupina",
          [("!karbonilna (ketonska) in hidroksilna skupina", "", "funkcionalne")]),
    ]),
    S("", ["kovine_pm", "zrak_voda_nekovine"], "Oglejte si shemo pretvorb kalcijevih spojin in zapišite urejene enačbe oziroma odgovore." + _shema11, [
        P(1, "Zapišite urejeno enačbo nastanka produkta A.", "$2Ca(s) + O2(g) → 2CaO(s)$", [("!$2Ca(s) + O2(g) → 2CaO(s)$", "A je kalcijev oksid.")]),
        P(1, "Zapišite urejeno enačbo B(s) + $HCl(aq)$.", "$Ca(OH)2(s) + 2HCl(aq) → CaCl2(aq) + 2H2O(l)$",
          [("!$Ca(OH)2(s) + 2HCl(aq) → CaCl2(aq) + 2H2O(l)$", "B je kalcijev hidroksid (CaO + voda).", "nevtralizacija")]),
        P(1, "Zapišite urejeno enačbo reakcije spojine E z vodo.", "$CaC2(s) + 2H2O(l) → C2H2(g) + Ca(OH)2(s)$",
          [("!$CaC2(s) + 2H2O(l) → C2H2(g) + Ca(OH)2(s)$", "E je kalcijev karbid, F je etin (acetilen).")]),
        P(1, "Kako lahko dokažemo nastali plin F?", "plin ujamemo v milni mehurček in ga prižgemo",
          [("!Etin ujamemo v milni mehurček, približamo gorečo trsko in mehurček poči (zagori).", "")]),
        P(1, "V kakšni obliki najpogosteje najdemo produkt C v naravi?", "apnenec", [("!apnenec", "C je kalcijev karbonat $CaCO3$.")]),
        P(1, "V kakšni obliki smo v preteklosti najpogosteje našli produkt C v šoli?", "kreda", [("!kreda", "")]),
    ]),
    S("", ["hitrost_ravnotezje", "racunanje_raztopine"], "V posodo s prostornino 4 L damo 1,45 · 10^23 molekul vodikovega jodida. Vzpostavi se ravnotežje $2HI(g) ⇌ H2(g) + I2(g)$.", [
        P(3, "Izračunajte ravnotežne koncentracije plinov, če je v ravnotežju v posodi 1,92 · 10^22 molekul $I2$.", "c($HI$) = 0,0443 M, c($H2$) = c($I2$) = 0,00797 M",
          [("n($HI$)_0 = [[1,45 · 10^23|6,022 · 10^23 mol^-1]] = 0,241 mol, n($I2$) = 0,0319 mol", "", "NA"),
           ("n($H2$) = n($I2$) = 0,0319 mol; porabi se 2 · 0,0319 = 0,0638 mol $HI$", "", "stehiometrija"),
           ("!c($HI$) = [[0,177 mol|4 L]] = 0,0443 mol/L", ""), ("!c($H2$) = c($I2$) = [[0,0319 mol|4 L]] = 0,00797 mol/L", "")]),
        P(2, "Zapišite izraz za konstanto ravnotežja in izračunajte njeno vrednost.", "K_c = [H_2][I_2]/[HI]^2 = 0,0324",
          [("!K_c = [[ [$H2$][$I2$] | [$HI$]^2 ]]", "", "K"), ("!K_c = [[0,00797^2|0,0443^2]] = 0,0324", "")]),
        P(1, "Kako se spremeni ravnotežje, če povišamo tlak?", "ne spremeni se",
          [("!Tlak ne vpliva na ravnotežje.", "Na obeh straneh sta 2 mol plina.", "lechatelier")]),
    ]),
    S("", ["redoks_elektrokemija", "anorganska_nomenklatura"], "Redoks reakcije.", [
        P(2, "Drži ali ne drži? Največje oksidacijsko število žvepla je +6. Oksidant se v redoks reakciji oksidira. Po žici, ki povezuje elektrodi galvanskega člena, tečejo ioni. Katoda je pri elektrolizi negativna, anoda pozitivna elektroda.",
          "drži; ne drži; ne drži; drži",
          [("!drži; ne drži; ne drži; drži", "Oksidant se reducira; po žici tečejo elektroni, ioni potujejo po elektrolitu in solnem mostu.", "redoks")]),
        P(1, "V kateri spojini ima dušik najvišje oksidacijsko število? A $NO2$ B $HNO2$ C $N2O5$ D $NH3$", "C",
          [("!C", "$N2O5$: +5; $NO2$: +4; $HNO2$: +3; $NH3$: −3.", "oks_stevilo")]),
        P(2, "Del redoks vrste: $Ca^2+/Ca$, $Al^3+/Al$, $Zn^2+/Zn$, $2H^+/H2$, $Ag^+/Ag$, $Au^+/Au$. Kateri element je najboljši reducent? Katere kovine reagirajo z razredčeno $HCl$? Kateri plin nastane? Ali reakcija med Ag in $Zn(NO3)2$ poteče?",
          "Ca; Ca, Al, Zn; $H2$; ne",
          [("!Ca; Ca, Al, Zn; $H2$; ne", "Kovine pred vodikom ga izpodrinejo iz kislin; Ag je plemenitejši od Zn, zato ga ne more izpodriniti.")]),
        P(1, "Galvanski člen iz aluminijevega in srebrovega polčlena (E° = −1,66 V in 0,80 V). Zapišite skupno enačbo z agregatnimi stanji.", "$Al(s) + 3Ag^+(aq) → Al^3+(aq) + 3Ag(s)$",
          [("!$Al(s) + 3Ag^+(aq) → Al^3+(aq) + 3Ag(s)$", "Aluminij (nižji potencial) se oksidira.", "clen")]),
    ]),
    S("", ["ogljikovodiki_pm", "halogenirani_kisikove"], "Reakcijska shema: A →($CH3Cl$ / $AlCl3$) toluen →($Br2$ / svetloba) B →($NaOH$ / $H2O$) C →($K2Cr2O7$ / $H^+$) D →($CH3OH$ / $H^+$) E", [
        P(5, "Napišite racionalno ali skeletno formulo spojin A, B, C, D in E.", "A benzen, B $C6H5CH2Br$, C $C6H5CH2OH$, D $C6H5COOH$, E $C6H5COOCH3$",
          [("!A: $C6H6$ (benzen)", "Alkiliranje po Friedel-Craftsu da toluen."), ("!B: $C6H5–CH2Br$", "Radikalska substitucija na stranski verigi."),
           ("!C: $C6H5–CH2OH$", "Hidroksid zamenja brom."), ("!D: $C6H5–COOH$", "Primarni alkohol se oksidira do karboksilne kisline.", "oksidacija_org"),
           ("!E: $C6H5–COO–CH3$", "Metil benzoat.")]),
        P(1, "Napišite mehanizem reakcije nastanka spojine E.", "estrenje", [("!estrenje (kondenzacija kisline in alkohola)", "", "esterifikacija")]),
    ]),
    S("", ["ogljikovodiki_pm", "reakcije_energija"], "Ogljikovodiki.", [
        P(1, "Napišite racionalno formulo položajnega izomera spojine pent-2-en.", "$CH2=CH–CH2–CH2–CH3$",
          [("!$CH2=CH–CH2–CH2–CH3$ (pent-1-en)", "Dvojna vez je na drugem mestu.", "izomerija")]),
        P(1, "Izberite pravilno trditev o benzenu. A Je tekočina prijetnega vonja, dobro topna v polarnih topilih.<br>B Pri nitriranju nastane anilin.<br>C V molekuli so vsi ogljikovi atomi sp^2 hibridizirani.<br>D V benzenu so tri π in šest σ vezi.", "C",
          [("!C", "Benzen je nepolaren, nitriranje da nitrobenzen, σ vezi je 12 (6 C–C in 6 C–H).")]),
        P(1, "Razvrstite po naraščajočem vrelišču: A etan, B 2-metilbutan, C pentan, D oktan, E 2,2-dimetilpropan.", "A < E < B < C < D",
          [("!A < E < B < C < D", "Daljša veriga, višje vrelišče; pri enakem številu C-atomov bolj razvejana molekula vre pri nižji temperaturi.", "medmolekulske")]),
        P(1, "Določite število primarnih, sekundarnih, terciarnih in kvartarnih ogljikovih atomov v 2,3,3-trimetilheksanu.", "p 5, s 2, t 1, q 1",
          [("$CH3–CH(CH3)–C(CH3)2–CH2–CH2–CH3$", ""), ("!p = 5, s = 2, t = 1, q = 1", "C-2 je terciarni, C-3 kvartarni, C-4 in C-5 sekundarna.")]),
        P(2, "Pri popolnem gorenju 1 mol alkana nastane 5 mol $CO2$. Napišite molekulsko formulo in enačbo gorenja z agregatnimi stanji.", "$C5H12$; $C5H12(l) + 8O2(g) → 5CO2(g) + 6H2O(g)$",
          [("!$C5H12$", "C_nH_{2n+2} z n = 5."), ("!$C5H12(l) + 8O2(g) → 5CO2(g) + 6H2O(g)$", "", "zgorevanje")]),
    ]),
]
