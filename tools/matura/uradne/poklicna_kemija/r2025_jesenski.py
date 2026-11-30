# Jesenski rok 2025, poklicna matura, kemija, prave pole RIC P252-F101-1-1 in P252-F101-1-2;
# rešitve po navodilih za ocenjevanje P252-F101-1-3.
LETO, ROK, DATUM = 2025, "jesenski", "torek, 26. avgust 2025"
RIC = {"pola1": "https://www.ric.si/mma/P252-F101-1-1.pdf/2026040909045289/?m=1775718292",
       "pola2": "https://www.ric.si/mma/P252-F101-1-2.pdf/2026040909045230/?m=1775718292",
       "ocenjevanje": "https://www.ric.si/mma/P252-F101-1-3.pdf/2026040909045356/?m=1775718293"}

POLA1 = [
    M("atom_periodni_sistem", "Kateri atom ima največ nevtronov?", ["^{79}Se", "^{80}Br", "^{84}Kr", "^{73}Ge"], "C",
      [("n^0 = A − Z", "", "zgradba_atoma"), (None, "Se: 79 − 34 = 45, Br: 80 − 35 = 45, Kr: 84 − 36 = 48, Ge: 73 − 32 = 41.")]),
    M("atom_periodni_sistem", "Katera razporeditev elektronov po orbitalah je enaka razporeditvi v ionu $Br^-$?",
      ["[Ar]", "[Ar] 4s^2 4p^5", "[Ar] 4s^2 3d^10 4p^5", "[Kr]"], "D",
      [(None, "Brom ima 35 elektronov, ion $Br^-$ pa 36, kar je konfiguracija kriptona.", "konfiguracija")]),
    M("vezi_zgradba_molekul", "V kateri snovi so gradniki linearne molekule?", ["$C2H2$", "$H2O$", "$CCl4$", "$NH3$"], "A",
      [(None, "Etin H–C≡C–H je linearen; voda je kotna, $CCl4$ tetraedrična, $NH3$ trikotna piramida.", "vsepr")]),
    M("halogenirani_kisikove", "Izberite pravilno ime spojine $C6H5–CO–O–CH2CH3$ po nomenklaturi IUPAC (v poli je narisana skeletna formula: benzenov obroč je vezan na karbonilni ogljikov atom estrske skupine, na kisik pa je vezana etilna skupina).",
      ["Benzil etanoat.", "Fenil metil keton.", "Etil benzoat.", "Fenil etanoat."], "C",
      [(None, "Ester benzojske kisline ($C6H5COOH$) in etanola; ime: alkilni del + ime aniona kisline.", "esterifikacija")]),
    M("ogljikovodiki_pm", "Katera spojina je pomembna sestavina gospodinjskega plina v jeklenki?", ["$CH4$", "$C3H8$", "$C8H18$", "$C18H38$"], "B",
      [(None, "Plin v jeklenkah je utekočinjena zmes propana in butana.")]),
    M("ogljikovodiki_pm", "Kateri tip organske kemijske reakcije je značilen za nenasičene ogljikovodike?",
      ["Elektrofilna substitucija.", "Nukleofilna substitucija.", "Elektrofilna adicija.", "Nukleofilna adicija."], "C",
      [(None, "Dvojna in trojna vez sta bogati z elektroni in privlačita elektrofile.", "adicija")]),
    M("kisline_baze_pm", "Katera izmed soli reagira v vodni raztopini bazično?",
      ["Kalijev sulfat(VI).", "Natrijev nitrat(V).", "Kalijev cianid.", "Železov(III) klorid."], "C",
      [(None, "$CN^-$ je konjugirana baza šibke kisline $HCN$ in sprejema protone od vode; $FeCl3$ je kisel, ostali soli sta nevtralni.", "hidroliza_soli")]),
    M("ogljikovodiki_pm", "V katerem paru sta spojini izomera?",
      ["Etanol in etanal.", "Metil etanoat in propanojska kislina.", "Ciklobutanol in butan-1-ol.", "Pent-1-en in pent-1-in."], "B",
      [(None, "Oba imata formulo $C3H6O2$ (funkcionalna izomerija). V ostalih parih se formuli razlikujeta v številu vodikovih atomov.", "izomerija")]),
    M("kisline_baze_pm", "Kolikšna je koncentracija hidroksidnih ionov v raztopini s pH = 3,0?",
      ["1,0 · 10^-13 mol/L", "1,0 · 10^-7 mol/L", "1,0 · 10^-11 mol/L", "1,0 · 10^-3 mol/L"], "C",
      [("pOH = 14 − 3,0 = 11,0", "", "pH"), ("[$OH^-$] = 10^-11 mol/L", "")]),
    M("zrak_voda_nekovine", "Kateri plin nastaja kot eden od produktov reakcije $Cu + H2SO4 →$ (koncentrirana kislina)?",
      ["$H2$", "$O2$", "$SO2$", "$CuO$"], "C",
      [("$Cu + 2H2SO4 → CuSO4 + SO2 + 2H2O$", "Baker je plemenitejši od vodika; oksidira ga koncentrirana žveplova kislina, ki se reducira do $SO2$.", "redoks")]),
]

POLA2 = [
    S("", ["zmesi_laboratorij"], "Na reagenčni steklenici so trije piktogrami za nevarnost: jedko (kapljice, ki razjedajo roko in površino), "
      "klicaj (akutna nevarnost, draženje) in nevarno za okolje (mrtvo drevo in riba).", [
        P(1, "Katera snov je v reagenčni steklenici? A $NH3(aq)$ B $CH3COOH(aq)$ C $CH3CH2OH(aq)$ D $NaCl(aq)$", "A",
          [("!A", "Vodna raztopina amoniaka je jedka, draži dihala in je strupena za vodne organizme.", "varnost")]),
        P(1, "Katere nevarnosti ni na prikazanih piktogramih? A Nevarno za okolje. B Jedko. C Strupeno. D Akutna nevarnost.", "C",
          [("!C", "Za strupenost je piktogram z mrtvaško glavo, ki ga na steklenici ni.")]),
    ]),
    S("", ["anorganska_nomenklatura"], "Napišite formulo ali ime spojine.", [
        P(2, "kalcijev hidrogenkarbonat · klorova(V) kislina · $Na3N$ · $Fe2O3$", "$Ca(HCO3)2$; $HClO3$; natrijev nitrid; železov(III) oksid",
          [("!$Ca(HCO3)2$", "$Ca^2+$ in dva iona $HCO3^-$."), ("!$HClO3$", "Klor ima oksidacijsko število +5.", "oks_stevilo"),
           ("!$Na3N$: natrijev nitrid", ""), ("!$Fe2O3$: železov(III) oksid", "")]),
    ]),
    S("", ["vezi_zgradba_molekul"], "Izmed molekul a $NH3$, b $CO2$, c $N2$ in d $HF$ izberite polarne. A a, c B a, d C a, b, c D a, c, d", [
        P(2, "Izberite kombinacijo pravilnih trditev.", "B",
          [(None, "$NH3$ (trikotna piramida) in $HF$ sta polarni; $CO2$ je linearen in nepolaren, $N2$ ima nepolarno vez.", "polarnost"), ("!B (a, d)", "")]),
    ]),
    S("", ["anorganska_nomenklatura", "kovine_pm"], "Na voljo so oksidi: A ogljikov monoksid, B barijev oksid, C žveplov(VI) oksid, D litijev oksid, E klorov(III) oksid.", [
        P(1, "Katera oksida dajeta pri reakciji z vodo hidroksid?", "B in D (barijev in litijev oksid)",
          [("!B, D", "Oksidi kovin so bazični.")]),
        P(1, "Zapišite enačbo nastanka hidroksida iz enega od oksidov z agregatnimi stanji.", "$BaO(s) + H2O(l) → Ba(OH)2(aq)$",
          [("!$BaO(s) + H2O(l) → Ba(OH)2(aq)$", "Ali $Li2O(s) + H2O(l) → 2LiOH(aq)$.")]),
    ]),
    S("", ["reakcije_energija"], "Popolno gorenje propana.", [
        P(1, "Zapišite urejeno enačbo reakcije z agregatnimi stanji.", "$C3H8(g) + 5O2(g) → 3CO2(g) + 4H2O(g)$",
          [("!$C3H8(g) + 5O2(g) → 3CO2(g) + 4H2O(g)$", "", "zgorevanje")]),
        P(1, "Izračunajte standardno reakcijsko entalpijo; ΔH_{tv}°($C3H8$) = −104 kJ/mol, ΔH_{tv}°($CO2$) = −394 kJ/mol, ΔH_{tv}°($H2O$(g)) = −242 kJ/mol.", "ΔH_r° = −2046 kJ",
          [("ΔH_r° = 3(−394) + 4(−242) − (−104)", "Produkti minus reaktanti; za $O2$ je 0.", "hess"), ("!ΔH_r° = −2046 kJ", "")]),
    ]),
    S("", ["agregatna_stanja", "racunanje_raztopine"], "Vzorec plina s prostornino 2 dm^3 stisnemo na 0,7 dm^3. Pred stiskanjem je bil tlak 0,95 · 10^5 Pa. Kolikšen je tlak po stiskanju, če se temperatura ne spreminja?", [
        P(2, "Račun.", "p_2 = 2,71 · 10^5 Pa = 271,4 kPa",
          [("p_1V_1 = p_2V_2", "Boylov zakon (T stalna).", "pV=nRT"), ("!p_2 = [[0,95 · 10^5 Pa · 2 dm^3|0,7 dm^3]] = 2,71 · 10^5 Pa = 271,4 kPa", "")]),
    ]),
    S("", ["halogenirani_kisikove", "vezi_zgradba_molekul"], "Razvrstite spojine po naraščajočem vrelišču: A butan-1-ol, B butanojska kislina, C but-2-en, D butanal.", [
        P(2, "Odgovor.", "C < D < A < B",
          [(None, "But-2-en ima le disperzijske sile, butanal dipolne, butan-1-ol vodikove vezi, kislina pa tvori dimere z dvema vodikovima vezema.", "medmolekulske"),
           ("!but-2-en < butanal < butan-1-ol < butanojska kislina", "")]),
    ]),
    S("", ["redoks_elektrokemija"], "Elementi so v vrstnem redu redoks vrste: Li, K, Cs, Ca, Na, Mg, Al, Mn, Zn, Cr, Fe, Co, Ni, Pb, H_2, Cu, Ag, Hg, Pt, Au. "
      "Katere reakcije ne potečejo?<br>a $Zn + CuSO4 → ZnSO4 + Cu$<br>b $Hg + CaCl2 → HgCl2 + Ca$<br>c $2Ag + CuSO4 → Ag2SO4 + Cu$<br>d $2Al + 3PbCl2 → 2AlCl3 + 3Pb$<br>A a, b B a, d C b, c D c, d", [
        P(2, "Izberite kombinacijo.", "C",
          [(None, "Kovina izpodriva iz soli le tiste kovine, ki so v vrsti desno od nje. Hg je desno od Ca, Ag desno od Cu, zato b in c ne potečeta.", "redoks"), ("!C (b, c)", "")]),
    ]),
    S("", ["mnozina_stehiometrija"], "V posodi je zmes 18,0 g kisika in 2,00 g vodika, ki reagirata.", [
        P(1, "Koliko gramov vode je nastalo?", "17,87 g",
          [("$2H2 + O2 → 2H2O$", ""), ("n($H2$) = [[2,00 g|2,016 g/mol]] = 0,992 mol, n($O2$) = [[18,0 g|32,00 g/mol]] = 0,5625 mol", "", "n=m/M"),
           ("Za 0,5625 mol $O2$ bi rabili 1,125 mol $H2$, zato je vodik omejujoči reaktant.", "", "omejujoci"),
           ("!m($H2O$) = 0,992 mol · 18,02 g/mol = 17,87 g", "")]),
        P(1, "Kateri reaktant je v prebitku in koliko ga je v prebitku?", "kisik, 2,13 g",
          [("porabi se 0,496 mol $O2$ = 15,87 g", ""), ("!kisik, 18,0 g − 15,87 g = 2,13 g", "")]),
    ]),
    S("", ["biomolekule_pm"], "Trditve: a Celuloza je polisaharid. b Amini so močne baze. c Steroide lahko umilimo. d Dipeptid nastane pri povezovanju dveh molekul aminokislin.<br>A a, b B b, c C c, d D a, d", [
        P(2, "Izberite kombinacijo pravilnih trditev.", "D",
          [(None, "Amini so šibke baze; steroidi niso estri, zato jih ne moremo umiliti.", "biomolekule"), ("!D (a, d)", "")]),
    ]),
    S("", ["racunanje_raztopine"], "V štirih čašah so trden $NaCl$ in raztopine $NaCl$: A m($NaCl$) = 3,5 g; B w = 4,0 %, V = 50 mL, ρ = 1,025 g/mL; C c = 0,20 mol/L, V = 50 mL; D γ = 25 g/L, V = 100 mL.", [
        P(2, "Kolikšno maso vode bi morali naliti v čašo A, da bi dobili raztopino z enakim masnim deležem kot v čaši B?", "84 g",
          [("m(raztopina) = [[3,5 g|0,040]] = 87,5 g", "", "w"), ("!m($H2O$) = 87,5 g − 3,5 g = 84 g", "")]),
        P(2, "Kakšna je množinska koncentracija $NaCl$ v čaši D?", "0,43 mol/L",
          [("!c = [[γ|M]] = [[25 g/L|58,44 g/mol]] = 0,428 mol/L", "", "gama")]),
        P(2, "Kolikšno je število natrijevih ionov v čaši C?", "6,0 · 10^21",
          [("n = 0,20 mol/L · 0,050 L = 0,010 mol", "", "c=n/V"), ("!N($Na^+$) = 0,010 mol · 6,022 · 10^23 mol^-1 = 6,0 · 10^21", "", "NA")]),
    ]),
    S("", ["ogljikovodiki_pm", "halogenirani_kisikove"], "Reakcijska shema: benzen →($CH3Br$ / $AlBr3$) A →($I2$, svetloba) B →($NH3$, Δ) C.", [
        P(3, "Napišite racionalno ali skeletno formulo spojin A, B in C.", "A $C6H5–CH3$, B $C6H5–CH2I$, C $C6H5–CH2–NH2$",
          [("!A: $C6H5–CH3$ (toluen)", "Alkiliranje benzena."), ("!B: $C6H5–CH2I$", "Halogen ob svetlobi zamenja vodik na stranski verigi."),
           ("!C: $C6H5–CH2–NH2$", "Amoniak zamenja jod.")]),
        P(3, "Opredelite tip (mehanizem) vseh treh reakcij.", "S_E, S_R, S_N",
          [("!nastanek A: elektrofilna substitucija (S_E)", "", "substitucija"), ("!nastanek B: radikalska substitucija (S_R)", ""), ("!nastanek C: nukleofilna substitucija (S_N)", "")]),
    ]),
    S("", ["kisline_baze_pm"], "Dana je 0,2400 M raztopina amoniaka, K_b = 1,8 · 10^-5.", [
        P(2, "Napišite enačbo protolize z agregatnimi stanji in izračunajte stopnjo protolize.", "$NH3(aq) + H2O(l) ⇌ NH4^+(aq) + OH^-(aq)$; α = 0,00866",
          [("!$NH3(aq) + H2O(l) ⇌ NH4^+(aq) + OH^-(aq)$", "", "protolit"), ("!α = √(K_b/c) = √(1,8 · 10^-5 / 0,2400) = 0,00866 = 0,87 %", "", "Kb")]),
        P(2, "Izračunajte koncentracijo hidroksidnih in oksonijevih ionov.", "[$OH^-$] = 2,08 · 10^-3 M, [$H3O^+$] = 4,81 · 10^-12 M",
          [("![$OH^-$] = α · c = 2,08 · 10^-3 mol/L", ""), ("![$H3O^+$] = [[10^-14|2,08 · 10^-3]] = 4,81 · 10^-12 mol/L", "", "Kw")]),
        P(2, "Izračunajte pH in pOH.", "pOH = 2,68, pH = 11,32",
          [("!pOH = −log(2,08 · 10^-3) = 2,68", ""), ("!pH = 14 − 2,68 = 11,32", "", "pH")]),
    ]),
    S("", ["redoks_elektrokemija"], "Galvanski člen je sestavljen iz cinkovega in bakrovega polčlena: E°($Zn/Zn^2+$) = −0,76 V, E°($Cu/Cu^+$) = 0,52 V.", [
        P(1, "Kateri polčlen se reducira in kateri oksidira?", "reducira se bakrov, oksidira se cinkov",
          [("!bakrov polčlen se reducira, cinkov se oksidira", "Višji potencial ima baker.", "clen")]),
        P(1, "Napišite enačbi reakcij na elektrodah z agregatnimi stanji.", "katoda: $Cu^+(aq) + e^- → Cu(s)$; anoda: $Zn(s) → Zn^2+(aq) + 2e^-$",
          [("!katoda: $Cu^+(aq) + e^- → Cu(s)$", ""), ("!anoda: $Zn(s) → Zn^2+(aq) + 2e^-$", "")]),
        P(1, "Napišite celotno enačbo reakcije.", "$2Cu^+(aq) + Zn(s) → 2Cu(s) + Zn^2+(aq)$",
          [("!$2Cu^+(aq) + Zn(s) → 2Cu(s) + Zn^2+(aq)$", "Število elektronov izenačimo.")]),
        P(1, "Katera elektroda se tanjša in katera debeli?", "cinkova se tanjša, bakrova debeli",
          [("!cinkova se tanjša, bakrova se debeli", "")]),
        P(1, "Izračunajte standardno napetost člena.", "1,28 V",
          [("!E° = 0,52 V − (−0,76 V) = 1,28 V", "E°(katoda) − E°(anoda).")]),
        P(1, "Napišite simbolni zapis galvanskega člena z agregatnimi stanji.", "$Zn(s) | Zn^2+(aq) || Cu^+(aq) | Cu(s)$",
          [("!$Zn(s) | Zn^2+(aq) || Cu^+(aq) | Cu(s)$", "Anoda levo, katoda desno.")]),
    ]),
    S("", ["hitrost_ravnotezje", "racunanje_raztopine"], "Metan v homogeni ravnotežni reakciji reagira z vodno paro, nastaneta ogljikov monoksid in vodik. V posodi s prostornino 4 L sta pri 170 °C na začetku 2 mol metana in 1 mol vodne pare; porabi se 40 % začetne množine metana.", [
        P(1, "Zapišite enačbo reakcije z agregatnimi stanji.", "$CH4(g) + H2O(g) ⇌ CO(g) + 3H2(g)$",
          [("!$CH4(g) + H2O(g) ⇌ CO(g) + 3H2(g)$", "")]),
        P(4, "Določite ravnotežne koncentracije snovi.", "0,3 M; 0,05 M; 0,2 M; 0,6 M",
          [("porabi se 0,8 mol $CH4$ in 0,8 mol $H2O$; nastane 0,8 mol $CO$ in 2,4 mol $H2$", "", "stehiometrija"),
           ("!c($CH4$) = 1,2 mol / 4 L = 0,3 M", ""), ("!c($H2O$) = 0,2 mol / 4 L = 0,05 M", ""), ("!c($CO$) = 0,2 M", ""), ("!c($H2$) = 2,4 mol / 4 L = 0,6 M", "")]),
        P(1, "Izračunajte konstanto ravnotežja.", "K_c ≐ 2,88",
          [("!K_c = [[0,2 · 0,6^3|0,3 · 0,05]] = 2,88", "", "K")]),
    ]),
]
