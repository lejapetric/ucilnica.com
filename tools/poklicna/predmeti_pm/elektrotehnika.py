# Elektrotehnika kot drugi predmet poklicne mature (elektrotehnik), po predmetnem izpitnem
# katalogu: 1. del pisnega izpita 30 točk, 2. del 40 točk, ustni izpit 30 točk.
from predmeti_pm import P, D, T

PREDMET = dict(
    ime="Elektrotehnika",
    rod="elektrotehnike",
    osnova="fizika",
    opis="Elektrotehnika kot drugi predmet poklicne mature za elektrotehnike: enosmerna in izmenična vezja, digitalna tehnika, elektronska vezja in električne inštalacije.",
    kartica="Drugi predmet za elektrotehnike: enosmerna in izmenična vezja, digitalna tehnika, elektronika in inštalacije.",
    sklopi={
        1: ("Osnove elektrotehnike", "Enosmerna in izmenična vezja, trifazni sistem, transformator."),
        2: ("Digitalna tehnika", "Številski sistemi, logične funkcije, sekvenčna vezja in PLK."),
        3: ("Elektronska vezja", "Usmerniki, stabilizatorji, tranzistor in operacijski ojačevalnik."),
        4: ("Električne inštalacije", "Dokumentacija, zaščitni ukrepi, dimenzioniranje vodnikov, razsvetljava."),
    },
    meta=[("1", "Izpitna pola"), ("2", "Dela pole"), ("70 + 30", "Točk (pisno + ustno)"), ("2.", "Predmet PM")],
    izpit=[
        "Elektrotehnika je <strong>drugi predmet</strong> poklicne mature v programu <strong>elektrotehnik</strong>. Izpit ima pisni (70 točk) in ustni del (30 točk).",
        "Pisna izpitna pola ima <strong>1. del</strong> (30 točk) s krajšimi nalogami iz vseh sklopov in <strong>2. del</strong> (40 točk) s strukturiranimi računskimi in konstrukcijskimi nalogami. Dovoljeni so žepno računalo, geometrijsko orodje in priloženi obrazci.",
        "<strong>Ustni izpit</strong>: izpitni listek s tremi vprašanji iz različnih sklopov, pogosto ob shemi ali sestavnem delu.",
    ],
    pole_opis="Vadbene pole v zgradbi poklicne mature: 1. del s krajšimi nalogami (30 točk) in 2. del s strukturiranimi nalogami (40 točk).",
    katalog=("Predmetni izpitni katalog za poklicno maturo, elektrotehnika", "https://www.ric.si/poklicna-matura/predmeti/drugi-predmet/"),
    dodatek=" Dovoljeno je žepno računalo.",
)

POGLAVJA = [
    P(1, "elt_enosmerna_vezja", "Enosmerna vezja", "Ohmov zakon, Kirchhoffova zakona, zaporedna in vzporedna vezava, delilnik, moč in energija.",
      "Osnovni zakoni električnih vezij, na katerih stoji vsa elektrotehnika.",
      ["uporablja Ohmov in Kirchhoffova zakona,", "izračuna nadomestno upornost, tokove in napetosti v zaporedni, vzporedni in mešani vezavi,", "izračuna moč, energijo, izkoristek in upornost vodnika."],
      "računske naloge v 1. in 2. delu pole.",
      ["Vzporedno vezavo seštevaš kot zaporedno.", "Pozabiš pretvoriti mA, kΩ, mm².", "Napačna smer toka pri Kirchhoffovem zakonu, predznak ni dosleden."],
      [D("Zakoni vezij", "Ohm, Kirchhoff, vezave uporov.", """
> **Ohmov zakon:** U = R · I. **Moč:** P = U · I = I² · R = U²/R. **Energija:** W = P · t (kWh = 3,6 MJ).

**1. Kirchhoffov zakon** (vozlišče): vsota tokov v vozlišče = vsota tokov iz vozlišča. **2. Kirchhoffov zakon** (zanka): vsota napetosti v zaključeni zanki je nič.

| Vezava | Upornost | Tok in napetost |
| zaporedna | R = R₁ + R₂ + … | isti tok, napetosti se seštejejo |
| vzporedna | 1/R = 1/R₁ + 1/R₂ + …; za dva: R = R₁R₂/(R₁+R₂) | ista napetost, tokovi se seštejejo |

**Delilnik napetosti**: U₂ = U · R₂/(R₁ + R₂). **Delilnik toka**: I₁ = I · R₂/(R₁ + R₂).

**Upornost vodnika**: R = ρ · l / A (baker ρ = 0,0175 Ω mm²/m); s temperaturo: R = R₂₀ (1 + α Δϑ).""",
         T("Mešana vezava", "R₁ = 10 Ω je zaporedno z vzporedno vezavo R₂ = 30 Ω in R₃ = 60 Ω, U = 30 V. Izračunaj tok vira in napetost na R₂.",
           "»nadomestna upornost«, »izračunaj tokove«.", "vezava uporov; Ohmov zakon",
           ("Združi vzporedni del.", "R₂₃ = 30·60/90 = 20 Ω."),
           ("Seštej zaporedno.", "R = 10 + 20 = 30 Ω."),
           ("Tok vira po Ohmu.", "I = 30/30 = 1 A."),
           ("Napetost na vzporednem delu.", "U₂ = 1 · 20 = 20 V."))),
       D("Realni vir, moč in izkoristek", "Notranja upornost, prilagoditev, izkoristek.", """
Realni vir ima gonilno napetost E in notranjo upornost Rₙ: U = E − I · Rₙ. **Kratek stik**: I_k = E/Rₙ. **Največja moč** na bremenu, ko je R_b = Rₙ (prilagoditev), izkoristek je takrat 50 %.

> **Izkoristek:** η = P_izh / P_vh; izgube P_izg = P_vh − P_izh.

Viri zaporedno: napetosti se seštejejo; vzporedno (enaki): tok se poveča, napetost ostane.""",
         T("Napetost realnega vira", "Akumulator E = 12,6 V, Rₙ = 0,05 Ω daje tok 40 A. Kolikšna je napetost na sponkah in moč izgub?",
           "»notranja upornost«, »napetost na sponkah«.", "realni vir; izgube",
           ("Padec na notranji upornosti.", "ΔU = 40 · 0,05 = 2 V."),
           ("Napetost na sponkah.", "U = 12,6 − 2 = 10,6 V."),
           ("Izgube.", "P = I² Rₙ = 1600 · 0,05 = 80 W.")))]),

    P(1, "elt_elektricno_magnetno_polje", "Električno in magnetno polje", "Kondenzator, kapacitivnost, magnetno polje toka, indukcija, tuljava, sila na vodnik.",
      "Polji, na katerih temeljijo kondenzatorji, tuljave, motorji in transformatorji.",
      ["izračuna kapacitivnost, naboj in energijo kondenzatorja ter vezave kondenzatorjev,", "opiše magnetno polje toka in silo na vodnik,", "razloži zakon indukcije in samoindukcijo."],
      "1. del pole in ustni izpit.",
      ["Kondenzatorje vežeš kot upore (vzporedno se kapacitivnosti seštejejo).", "Zamenjaš pravilo desne roke za smer polja in silo.", "Pozabiš, da se inducira le pri spremembi fluksa."],
      [D("Električno polje in kondenzator", "Q = C · U.", """
> **Kapacitivnost:** C = Q/U = ε₀ εᵣ A / d; **energija:** W = ½ C U².

| Vezava | Kapacitivnost |
| vzporedna | C = C₁ + C₂ |
| zaporedna | 1/C = 1/C₁ + 1/C₂ (isti naboj) |

Polnjenje prek upora: časovna konstanta **τ = R · C**; po 5τ je kondenzator praktično poln.""",
         T("Vezava kondenzatorjev", "C₁ = 4 µF in C₂ = 12 µF zaporedno na 32 V. Izračunaj skupno C, naboj in napetost na C₁.", "»zaporedno«, »naboj«.", "kondenzator; vezava",
           ("Skupna kapacitivnost.", "C = 4·12/16 = 3 µF."),
           ("Naboj.", "Q = 3 µF · 32 V = 96 µC."),
           ("Napetost na C₁.", "U₁ = 96/4 = 24 V."))),
       D("Magnetno polje in indukcija", "B, Φ, sila, inducirana napetost.", """
Okoli vodnika s tokom je magnetno polje (pravilo desne roke). Gostota **B** [T], fluks **Φ = B · A** [Wb]. Tuljava: H = N·I/l, B = µ₀ µᵣ H.

- **sila na vodnik**: F = B · I · l (načelo motorja),
- **zakon indukcije**: u = −N · ΔΦ/Δt (načelo generatorja in transformatorja); Lenzovo pravilo: inducirani tok nasprotuje spremembi,
- **induktivnost**: L = N Φ / I [H]; energija W = ½ L I²; samoindukcija u = −L · Δi/Δt.""",
         T("Inducirana napetost", "Tuljava z 200 ovoji, fluks se v 0,02 s spremeni za 4 mWb. Inducirana napetost?", "»inducirana napetost«, »sprememba fluksa«.", "indukcija",
           ("Zapiši zakon.", "u = N ΔΦ/Δt."),
           ("Vstavi v osnovnih enotah.", "200 · 0,004 / 0,02."),
           ("Rezultat.", "u = 40 V.")))]),

    P(1, "elt_izmenicna_vezja", "Izmenična vezja", "Sinusna veličina, kazalci, R, L, C v izmeničnem vezju, impedanca, moči, kompenzacija, resonanca.",
      "Izmenični tok je osnova energetike; računamo s kazalci in impedanco.",
      ["opiše sinusno veličino (amplituda, efektivna vrednost, frekvenca, faza),", "izračuna reaktance, impedanco in tok v RL, RC in RLC vezju,", "izračuna delovno, jalovo in navidezno moč, faktor moči, kompenzacijo in resonančno frekvenco."],
      "2. del pole: strukturirane računske naloge s kazalčnim diagramom.",
      ["Upore in reaktance seštevaš aritmetično namesto geometrično.", "Uporabljaš temensko namesto efektivne vrednosti.", "Pri kompenzaciji pozabiš, da se delovna moč ne spremeni."],
      [D("Sinusne veličine in impedanca", "Kazalci, X_L, X_C, Z.", """
u = Û sin(ωt + φ), ω = 2πf. **Efektivna vrednost**: U = Û/√2 (omrežje 230 V, Û ≈ 325 V, 50 Hz).

| Element | Reaktanca | Fazni zamik toka |
| upor R | R | tok v fazi z napetostjo |
| tuljava L | X_L = ωL | tok zaostaja za 90° |
| kondenzator C | X_C = 1/(ωC) | tok prehiteva za 90° |

> **Zaporedno RLC:** Z = √(R² + (X_L − X_C)²), I = U/Z, tg φ = (X_L − X_C)/R.

**Resonanca**: X_L = X_C, f₀ = 1/(2π√(LC)); zaporedno: Z = R najmanjša, tok največji.""",
         T("Zaporedno RL vezje", "R = 30 Ω in L = 127 mH zaporedno na 230 V, 50 Hz. Izračunaj X_L, Z, I in φ.", "»impedanca«, »fazni kot«.", "impedanca; RL",
           ("Reaktanca.", "X_L = 2π · 50 · 0,127 ≈ 40 Ω."),
           ("Impedanca.", "Z = √(30² + 40²) = 50 Ω."),
           ("Tok.", "I = 230/50 = 4,6 A."),
           ("Fazni kot.", "tg φ = 40/30 → φ ≈ 53°, cos φ = 0,6."))),
       D("Moči in kompenzacija", "P, Q, S, cos φ, trifazni sistem.", """
> **P = U I cos φ** [W], **Q = U I sin φ** [var], **S = U I** [VA], S² = P² + Q².

**Kompenzacija**: induktivnim bremenom (motorji) vzporedno dodamo kondenzatorje, da zmanjšamo jalovo moč in tok iz omrežja: Q_C = P (tg φ₁ − tg φ₂), C = Q_C/(ωU²).

**Trifazni sistem**: medfazna napetost 400 V = √3 · 230 V. Vezava zvezda (Y) ali trikot (Δ); moč P = √3 U_m I cos φ.""",
         T("Kompenzacija jalove moči", "Motor P = 2 kW, cos φ₁ = 0,6 na 230 V, 50 Hz. Kolikšen kondenzator dvigne cos φ na 0,95?", "»kompenzacija«, »faktor moči«.", "kompenzacija; cos φ",
           ("Kota.", "tg φ₁ = 1,333; tg φ₂ = 0,329."),
           ("Potrebna jalova moč.", "Q_C = 2000 · (1,333 − 0,329) ≈ 2008 var."),
           ("Kapacitivnost.", "C = 2008/(314 · 230²) ≈ 121 µF.")))]),

    P(1, "elt_transformator_stroji", "Transformator in električni stroji", "Prestava, izgube, preizkus prostega teka in kratkega stika, motorji, prehodni pojav.",
      "Transformator in stroji so del sklopa izmeničnih vezij v katalogu.",
      ["izračuna prestavo napetosti in tokov ter moč transformatorja,", "pozna izgube v železu in bakru ter izkoristek,", "pozna asinhronski motor, vrtilno polje in slip ter prehodni pojav RC in RL."],
      "1. in 2. del pole, ustni izpit ob napisni tablici.",
      ["Prestavo tokov obrneš narobe.", "Slip računaš z vrtljaji rotorja namesto sinhronih.", "Prehodni pojav brez časovne konstante."],
      [D("Transformator", "Prestava, izgube, izkoristek.", """
> **Prestava:** U₁/U₂ = N₁/N₂ = I₂/I₁ (idealni transformator, S₁ = S₂).

- **izgube v železu** (histereza, vrtinčni tokovi) dobimo s preizkusom **prostega teka**, so stalne,
- **izgube v bakru** (I² R navitij) dobimo s preizkusom **kratkega stika**, rastejo s kvadratom obremenitve,
- **izkoristek** η = P₂/(P₂ + P_Fe + P_Cu), največji, ko sta izgubi enaki,
- vrste: energetski, merilni, ločilni (varnost), avtotransformator.""",
         T("Prestava transformatorja", "Transformator 230/24 V, N₁ = 920 ovojev, na sekundarju 4 A. Izračunaj N₂ in I₁.", "»prestava«, »število ovojev«.", "transformator",
           ("Prestava.", "p = 230/24 ≈ 9,58."),
           ("Ovoji.", "N₂ = 920/9,58 = 96."),
           ("Primarni tok.", "I₁ = 4/9,58 ≈ 0,42 A."))),
       D("Motorji in prehodni pojav", "Asinhronski motor, slip, polnjenje kondenzatorja.", """
Trifazni tok ustvari **vrtilno magnetno polje**: n_s = 60 f / p (p = število polovih parov; 2-polni motor 3000 min⁻¹). Rotor asinhronskega motorja se vrti nekoliko počasneje: **slip** s = (n_s − n)/n_s. Zagon zvezda-trikot zmanjša zagonski tok.

**Prehodni pojav**: pri vklopu RC vezja u_C = U(1 − e^(−t/τ)), τ = RC; pri RL vezju i = (U/R)(1 − e^(−t/τ)), τ = L/R. Po 5τ je pojav končan.""",
         T("Slip motorja", "Štiripolni motor na 50 Hz ima 1440 min⁻¹. Izračunaj slip.", "»slip«, »sinhronski vrtljaji«.", "asinhronski motor",
           ("Polovi pari.", "4 poli → p = 2."),
           ("Sinhronski vrtljaji.", "n_s = 60 · 50 / 2 = 1500 min⁻¹."),
           ("Slip.", "s = (1500 − 1440)/1500 = 0,04 = 4 %.")))]),

    P(2, "elt_digitalna_tehnika", "Številski sistemi in logične funkcije", "Dvojiški, šestnajstiški sistem, BCD, logična vrata, Boolova algebra, Karnaughov diagram.",
      "Osnove digitalne tehnike: zapis števil in kombinacijska vezja.",
      ["pretvarja števila med desetiškim, dvojiškim in šestnajstiškim sistemom,", "zapiše pravilnostno tabelo in logično funkcijo ter jo poenostavi,", "nariše vezje z logičnimi vrati (IN, ALI, NE, NIN, NALI, XOR)."],
      "1. del pole in 2. del z načrtovanjem kombinacijskega vezja.",
      ["Pri pretvorbi prebereš ostanke v napačnem vrstnem redu.", "Karnaughovo zanko narišeš z 3 ali 6 polji.", "Zamenjaš NIN in NALI."],
      [D("Številski sistemi", "Dvojiški, šestnajstiški, BCD.", """
| Desetiško | Dvojiško | Šestnajstiško |
| 10 | 1010 | A |
| 15 | 1111 | F |
| 200 | 1100 1000 | C8 |

- iz desetiškega v dvojiško: deli z 2, ostanke beri **od spodaj navzgor**,
- dvojiško → šestnajstiško: skupine po 4 bite od desne,
- **BCD**: vsaka desetiška števka posebej v 4 bitih (25 → 0010 0101),
- negativna števila: dvojiški komplement (obrni bite + 1).""",
         T("Pretvori število", "Pretvori 45 v dvojiški in šestnajstiški zapis.", "»pretvori«, »binarno«.", "številski sistem",
           ("Deli z 2 in zapisuj ostanke.", "45→1, 22→0, 11→1, 5→1, 2→0, 1→1."),
           ("Beri od spodaj.", "101101₂."),
           ("Skupine po 4.", "0010 1101 → 2D₁₆."))),
       D("Logične funkcije", "Vrata, Boolova algebra, Karnaugh.", """
| Vrata | Funkcija | Izhod 1, ko … |
| IN (AND) | Y = A·B | sta oba vhoda 1 |
| ALI (OR) | Y = A+B | je vsaj en vhod 1 |
| NE (NOT) | Y = A̅ | je vhod 0 |
| NIN (NAND) | Y = (A·B)̅ | ni oba 1 |
| NALI (NOR) | Y = (A+B)̅ | sta oba 0 |
| XOR | Y = A⊕B | sta vhoda različna |

**De Morgan**: (A·B)̅ = A̅ + B̅, (A+B)̅ = A̅ · B̅. **Karnaughov diagram**: sosednje enice združuj v zanke po 1, 2, 4, 8 (potence 2), čim večje; vsaka zanka da en člen.""",
         T("Od tabele do vezja", "Vezje z vhodi A, B, C da 1, ko sta vsaj dva vhoda 1. Zapiši in poenostavi funkcijo.", "»pravilnostna tabela«, »poenostavi«.", "logična funkcija; Karnaugh",
           ("Tabela: enice pri 011, 101, 110, 111.", "4 vrstice z Y = 1."),
           ("Karnaughov diagram, tri zanke po 2.", "AB, AC, BC."),
           ("Funkcija in vezje.", "Y = AB + AC + BC: trije IN in en ALI.")))]),

    P(2, "elt_sekvencna_plk", "Sekvenčna vezja in krmilniki", "Flip-flopi, števci, registri, programirljivi logični krmilnik (PLK).",
      "Vezja s pomnjenjem in krmiljenje procesov s PLK.",
      ["pozna RS, D, JK in T flip-flop ter njihove tabele,", "opiše števce in pomikalne registre,", "zgradi in razloži preprost program za PLK (lestvični diagram, samodržanje, časovnik)."],
      "1. in 2. del pole, ustni izpit.",
      ["Pri RS flip-flopu pozabiš na prepovedano stanje.", "Pri samodržanju ni izklopne tipke kot mirovnega kontakta.", "Zamenjaš vhodne in izhodne naslove PLK."],
      [D("Flip-flopi in števci", "Pomnilni elementi.", """
| Flip-flop | Lastnost |
| RS | S postavi 1, R postavi 0; S = R = 1 prepovedano |
| D | ob uri prepiše vhod D na izhod Q |
| JK | kot RS, pri J = K = 1 preklopi (toggle) |
| T | ob vsakem impulzu preklopi: delilnik frekvence z 2 |

**Števec** iz n flip-flopov šteje do 2ⁿ − 1 (asinhroni ali sinhroni, navzgor ali navzdol). **Pomikalni register** pomika bite ob vsakem taktu (serijsko ↔ vzporedno).""",
         T("Koliko flip-flopov za števec", "Koliko flip-flopov potrebuješ za števec do 100?", "»števec«, »število flip-flopov«.", "števec",
           ("Poišči najmanjši n, da 2ⁿ > 100.", "2⁶ = 64, 2⁷ = 128."),
           ("Odgovor.", "7 flip-flopov."))),
       D("Programirljivi logični krmilnik", "PLK, lestvični diagram, samodržanje.", """
PLK ciklično **prebere vhode**, **izvede program** in **zapiše izhode** (cikel nekaj ms). Vhodi: tipke, končna stikala, senzorji; izhodi: kontaktorji, ventili, signalke.

- **samodržanje**: tipka VKLOP (delovni kontakt) vzporedno s kontaktom izhoda, zaporedno tipka IZKLOP (mirovni kontakt),
- **časovniki**: z zakasnitvijo vklopa (TON) ali izklopa (TOF),
- **števci**: CTU, CTD,
- jeziki: lestvični diagram (LAD), funkcijski bločni (FBD), strukturirani tekst (ST).""",
         T("Samodržanje motorja", "Nariši lestvični diagram za vklop motorja s tipko S1 in izklop s tipko S0.", "»samodržanje«, »lestvični diagram«.", "PLK; samodržanje",
           ("Vhodi in izhod.", "I0.0 = S0 (mirovni), I0.1 = S1, Q0.0 = motor."),
           ("Vzporedno S1 in Q0.0.", "Ko spustiš S1, kontakt Q0.0 drži tok."),
           ("Zaporedno S0.", "Pritisk S0 prekine vejo, motor se ustavi.")))]),

    P(3, "elt_elektronska_vezja", "Elektronska vezja", "Dioda, usmerniki, stabilizator, tranzistor kot stikalo in ojačevalnik, operacijski ojačevalnik.",
      "Elektronski sestavni deli in osnovna vezja napajalnikov in ojačevalnikov.",
      ["opiše diodo, Zenerjevo diodo, LED in usmerniške vezave,", "izračuna stabilizator z Zenerjevo diodo in predupor LED,", "razloži tranzistor kot stikalo in ojačevalnik ter izračuna ojačenje vezij z operacijskim ojačevalnikom."],
      "1. in 2. del pole (izračuni vezij).",
      ["Pozabiš na padec napetosti na diodi (0,7 V, LED okoli 2 V).", "Zamenjaš invertirajoči in neinvertirajoči ojačevalnik.", "Pri tranzistorju kot stikalu ne preveriš nasičenja."],
      [D("Diode in napajalniki", "Usmernik, gladilni kondenzator, stabilizator.", """
| Vezje | Lastnost |
| polvalni usmernik | ena dioda, prevaja polovico periode |
| polnovalni (Graetzov mostič) | 4 diode, obe polperiodi; Û_izh = Û − 2·0,7 V |
| gladilni kondenzator | zmanjša valovitost |
| Zenerjeva dioda | v zaporni smeri drži stalno napetost U_Z |

> **Predupor LED:** R = (U − U_LED)/I_LED. **Zenerjev stabilizator:** R = (U_vh − U_Z)/(I_Z + I_b).""",
         T("Predupor za LED", "LED (2 V, 20 mA) na 12 V. Izračunaj predupor in njegovo moč.", "»predupor«, »LED«.", "dioda; upor",
           ("Napetost na uporu.", "12 − 2 = 10 V."),
           ("Upornost.", "R = 10/0,02 = 500 Ω (izberi 510 Ω)."),
           ("Moč.", "P = 10 · 0,02 = 0,2 W → upor 0,25 W."))),
       D("Tranzistor in operacijski ojačevalnik", "Stikalo, ojačevalnik, OP.", """
**Bipolarni tranzistor** (NPN): I_C = β · I_B; **kot stikalo**: dovolj velik I_B, da je v nasičenju (U_CE ≈ 0,2 V). **MOSFET** krmilimo z napetostjo na vratih.

| Vezava OP | Ojačenje |
| invertirajoči | A = −R_f / R₁ |
| neinvertirajoči | A = 1 + R_f / R₁ |
| napetostni sledilnik | A = 1 |
| primerjalnik | izhod v nasičenje glede na to, kateri vhod je večji |""",
         T("Ojačenje OP", "Invertirajoči ojačevalnik: R₁ = 10 kΩ, R_f = 47 kΩ, U_vh = 0,2 V. U_izh?", "»operacijski ojačevalnik«, »ojačenje«.", "OP; ojačenje",
           ("Vezava.", "Invertirajoča."),
           ("Ojačenje.", "A = −47/10 = −4,7."),
           ("Izhod.", "U_izh = −4,7 · 0,2 = −0,94 V.")))]),

    P(4, "elt_instalacije_zascita", "Električne inštalacije in zaščita", "Tehnična dokumentacija, sistemi TN, TT, IT, zaščita pred električnim udarom, varovalke, RCD, meritve.",
      "Varna izvedba inštalacij po tehnični smernici in standardih.",
      ["bere in riše inštalacijske načrte in simbole,", "opiše sisteme TN-C, TN-S, TN-C-S, TT in IT ter zaščitne ukrepe,", "izbere varovalke, inštalacijske odklopnike in zaščitna stikala RCD ter pozna meritve inštalacij."],
      "1. in 2. del pole, ustni izpit ob shemi.",
      ["Zamenjaš zaščitni (PE) in nevtralni vodnik (N).", "RCD 30 mA ni namenjen zaščiti pred preobremenitvijo.", "Napačne barve vodnikov (PE rumeno-zelen, N moder)."],
      [D("Sistemi in zaščitni ukrepi", "TN, TT, IT, RCD.", """
| Sistem | Ozemljitev vira | Ozemljitev ohišij |
| TN-C | ozemljeno zvezdišče | PEN skupen vodnik |
| TN-S | ozemljeno zvezdišče | ločena N in PE |
| TT | ozemljeno zvezdišče | lastno ozemljilo porabnika |
| IT | izoliran ali prek impedance | ozemljena ohišja |

**Zaščita pred električnim udarom**: osnovna (izolacija, ohišja, pregrade) in ob okvari (samodejni odklop napajanja, dvojna izolacija, mala napetost SELV/PELV, ločilni transformator). **RCD** (zaščitno stikalo na diferenčni tok) izklopi pri uhajavem toku, npr. 30 mA za dodatno zaščito.

Barve: L rjava/črna/siva, N modra, PE rumeno-zelena.""",
         T("Izberi zaščitni ukrep", "V kopalnici bo vtičnica. Katera zaščita je obvezna in zakaj?", "»zaščita pred udarom«, »RCD«.", "zaščita; RCD",
           ("Prostor s povečano nevarnostjo.", "Vlaga, stik z vodo."),
           ("Ukrep.", "RCD z I_Δn ≤ 30 mA, zaščitni vodnik, izenačitev potencialov."),
           ("Utemelji.", "Ob okvari izklopi, preden tok ogrozi življenje."))),
       D("Dimenzioniranje in razsvetljava", "Prerez vodnika, padec napetosti, svetila.", """
Prerez izberemo po **trajno dovoljenem toku** (način polaganja, temperatura) in po **padcu napetosti** (običajno do 3 % za razsvetljavo, 5 % za druge porabnike).

> **Enofazno:** ΔU = 2 · l · I · cos φ / (γ · A); **trifazno:** ΔU = √3 · l · I · cos φ / (γ · A), γ_Cu = 56 m/(Ω mm²).

Zaščitna naprava: I_b ≤ I_n ≤ I_z (tok bremena ≤ nazivni tok varovalke ≤ dovoljeni tok vodnika).

**Razsvetljava**: svetlobni tok Φ [lm], osvetljenost E = Φ/A [lx], svetilnost [cd]; LED ima visok svetlobni izkoristek (lm/W).""",
         T("Padec napetosti", "Enofazni porabnik 16 A, cos φ = 1, vod 30 m, Cu 2,5 mm². Padec napetosti v %?", "»padec napetosti«, »prerez«.", "padec napetosti",
           ("Formula.", "ΔU = 2 · 30 · 16 / (56 · 2,5)."),
           ("Izračun.", "ΔU ≈ 6,86 V."),
           ("V odstotkih.", "6,86/230 ≈ 3 %: na meji, za daljši vod izberi 4 mm².")))]),
]
