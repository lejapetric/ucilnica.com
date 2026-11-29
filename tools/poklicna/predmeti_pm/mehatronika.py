# Mehatronika kot drugi predmet poklicne mature (tehnik mehatronike), po predmetnem izpitnem
# katalogu: 1. del pisnega izpita 30 točk, 2. del 40 točk, ustni izpit 30 točk.
from predmeti_pm import P, D, T

PREDMET = dict(
    ime="Mehatronika",
    rod="mehatronike",
    osnova="fizika",
    opis="Mehatronika kot drugi predmet poklicne mature za tehnike mehatronike: tehnična dokumentacija, strojni elementi, CNC, elektrotehnika in stroji, pnevmatika in hidravlika, krmilniki, regulacije in robotika.",
    kartica="Drugi predmet za tehnike mehatronike: strojni elementi, CNC, elektrotehnika, pnevmatika, PLK, regulacije in roboti.",
    sklopi={
        1: ("Strojništvo v mehatroniki", "Tehnična dokumentacija, strojni elementi in CNC obdelava."),
        2: ("Elektrotehnika in pogoni", "Električna vezja, električni stroji, pnevmatika in hidravlika."),
        3: ("Krmiljenje in avtomatizacija", "PLK, senzorji, HMI, regulacije, robotika in vzdrževanje."),
    },
    meta=[("1", "Izpitna pola"), ("30 + 40", "Točk pisno"), ("30", "Točk ustno"), ("2.", "Predmet PM")],
    izpit=[
        "Mehatronika je <strong>drugi predmet</strong> poklicne mature v programu <strong>tehnik mehatronike</strong>. Izpit ima pisni (70 točk) in ustni del (30 točk).",
        "Pisna pola ima <strong>1. del</strong> (30 točk) s krajšimi nalogami iz vseh področij in <strong>2. del</strong> (40 točk) s strukturiranimi nalogami: izračuni, sheme (električne, pnevmatske), krmilni programi. Dovoljena sta žepno računalo in geometrijsko orodje.",
        "<strong>Ustni izpit</strong>: tri vprašanja z izpitnega listka, pogosto ob shemi, elementu ali programu.",
    ],
    pole_opis="Vadbene pole v zgradbi poklicne mature: 1. del s krajšimi nalogami (30 točk) in 2. del s strukturiranimi nalogami (40 točk).",
    katalog=("Predmetni izpitni katalog za poklicno maturo, mehatronika", "https://www.ric.si/poklicna-matura/predmeti/drugi-predmet/"),
    dodatek=" Dovoljeno je žepno računalo.",
)

POGLAVJA = [
    P(1, "meh_dokumentacija_elementi", "Tehnična dokumentacija in strojni elementi", "Projekcije, prerezi, kotiranje, tolerance in ujemi, vijaki, ležaji, gredi, gonila.",
      "Branje risb in izbira strojnih elementov sta osnova vsake mehatronske naprave.",
      ["bere in riše pravokotne projekcije, prereze in kotirane risbe,", "razloži tolerance, ujeme in hrapavost,", "pozna vezne in prenosne elemente: vijake, zatiče, ležaje, gredi, zobnike, jermene."],
      "1. del pole in ustni izpit ob risbi.",
      ["Ujem H7/g6 imenuješ prehodni (je ohlapni).", "Pri prerezu šrafiraš tudi gred in vijake, ki jih ne režemo vzdolžno.", "Prestavno razmerje obrneš."],
      [D("Tehnična risba, tolerance in ujemi", "Projekcije, kote, ISO tolerance.", """
**Pravokotna projekcija** (evropski način): naris, tloris pod narisom, stranski ris desno od narisa. Prerez pokaže notranjost; šrafura pod 45°.

**Toleranca** = zgornja − spodnja mejna mera. Zapis ISO: Ø30 H7 (črka = lega tolerančnega polja, številka = kakovost).

| Ujem | Lastnost | Primer |
| ohlapni | vedno zračnost | H7/g6 (drsni ležaj) |
| prehodni | zračnost ali presek | H7/k6 (zobnik na gredi s peresom) |
| tesni | vedno presek | H7/s6 (stiskanje) |

Hrapavost Ra [µm]: manjša številka = gladkejša površina.""",
         T("Izračunaj zračnost ujema", "Izvrtina Ø20 +0,021/0, gred Ø20 −0,007/−0,020. Največja in najmanjša zračnost?", "»zračnost«, »ujem«.", "toleranca; ujem",
           ("Mejne mere.", "Izvrtina 20,000–20,021; gred 19,980–19,993."),
           ("Največja zračnost.", "20,021 − 19,980 = 0,041 mm."),
           ("Najmanjša zračnost.", "20,000 − 19,993 = 0,007 mm → ohlapni ujem."))),
       D("Strojni elementi", "Vezni, nosilni in prenosni elementi.", """
| Skupina | Elementi |
| razstavljive zveze | vijaki in matice (M10 × 1,5), zatiči, mozniki, peresa, utori |
| nerazstavljive | zvari, kovice, lepljenje, stiskanje |
| nosilni | gredi, osi, kotalni in drsni ležaji |
| prenosni | zobniki, jermeni, verige, sklopke |

> **Prestavno razmerje:** i = n₁/n₂ = z₂/z₁ = d₂/d₁. **Obodna hitrost:** v = π d n / 60.

Vijak se računa na nateg: σ = F/A_s ≤ σ_dop. Kotalni ležaji: kroglični (radialne sile, hitri), valjčni (večje sile), stožčasti (radialne + aksialne).""",
         T("Prestava zobniškega gonila", "Pogonski zobnik z₁ = 18, gnani z₂ = 54, n₁ = 1440 min⁻¹. Izračunaj i in n₂.", "»prestavno razmerje«.", "gonilo; prestava",
           ("Prestava.", "i = 54/18 = 3."),
           ("Vrtljaji gnanega.", "n₂ = 1440/3 = 480 min⁻¹."),
           ("Navor (brez izgub).", "Navor se poveča trikrat.")))]),

    P(1, "meh_cnc", "Obdelava in CNC", "Postopki odrezovanja, rezalni parametri, zgradba CNC stroja, koordinatni sistem, G- in M-koda.",
      "Računalniško krmiljeni obdelovalni stroji so tipična mehatronska naprava.",
      ["pozna postopke struženja, frezanja, vrtanja in brušenja,", "izračuna rezalno hitrost in vrtljaje,", "razloži koordinatni sistem in ničelne točke ter napiše preprost CNC program."],
      "1. in 2. del pole (program, izračun) in ustni izpit.",
      ["Pri G02/G03 zamenjaš smer krožnega giba.", "Rezalno hitrost vstaviš v m/min, premer v mm brez pretvorbe.", "Pozabiš na korekcijo radija orodja."],
      [D("Rezalni parametri in stroj", "v_c, n, f, a_p.", """
> **Rezalna hitrost:** v_c = π · d · n / 1000 [m/min] → n = 1000 · v_c / (π · d).

CNC stroj: krmilje, servo motorji z merilnimi sistemi (enkoderji, linearna merila), kroglično navojno vreteno, menjalnik orodja. **Ničelne točke**: M (strojna), W (obdelovanca), R (referenčna). Osi: Z v smeri vretena, X, Y pravokotno.""",
         T("Vrtljaji pri struženju", "Struženje Ø50 mm z v_c = 180 m/min. Vrtljaji?", "»vrtljaji«, »rezalna hitrost«.", "rezalni parametri",
           ("Formula.", "n = 1000 · 180 / (π · 50)."),
           ("Izračun.", "n ≈ 1146 min⁻¹."),
           ("Nastavitev.", "Na stroju G96 (konstantna v_c) ali G97 S1150."))),
       D("CNC programiranje", "G- in M-funkcije.", """
| Ukaz | Pomen |
| G00 | hitri gib (brez rezanja) |
| G01 | linearna interpolacija s podajanjem F |
| G02 / G03 | krožna interpolacija v smeri / proti smeri urinega kazalca |
| G90 / G91 | absolutne / inkrementalne mere |
| G41 / G42 / G40 | korekcija radija levo / desno / izklop |
| M03 / M05 | vreteno desno / stop |
| M06 | menjava orodja |
| M30 | konec programa |

Programski stavek: N10 G01 X40 Z−20 F0.2.""",
         T("Napiši odsek programa", "Frezaj ravno pot od (0,0) do (50,0) s podajanjem 200 mm/min na globini Z−2.", "»program«, »G01«.", "CNC; G-koda",
           ("Hitri pomik nad začetek.", "G00 X0 Y0 Z2"),
           ("Pogrezanje.", "G01 Z−2 F100"),
           ("Rezanje in umik.", "G01 X50 F200 / G00 Z50")))]),

    P(2, "meh_elektrotehnika_stroji", "Elektrotehnika in električni stroji", "Ohmov zakon, izmenični in trifazni tok, motorji, frekvenčni pretvornik, koračni in servo motor.",
      "Električni del mehatronskih naprav: napajanje in pogoni.",
      ["računa enosmerna in izmenična vezja ter moči,", "pozna enosmerne, asinhronske, koračne in servo motorje,", "razloži krmiljenje vrtljajev s frekvenčnim pretvornikom in vezavo zvezda/trikot."],
      "1. in 2. del pole.",
      ["Moči trifaznega motorja ne računaš s √3.", "Koračnemu motorju pripišeš povratno zanko.", "Vezava zvezda/trikot zamenjana pri napetosti 400 V."],
      [D("Vezja in moč", "Ohm, Kirchhoff, izmenični tok.", """
> U = R · I; P = U · I; izmenično P = U I cos φ; trifazno P = √3 · U · I · cos φ.

Omrežje: 230 V fazna, 400 V medfazna, 50 Hz. Nadomestna upornost: zaporedno R = R₁ + R₂, vzporedno 1/R = 1/R₁ + 1/R₂.""",
         T("Tok trifaznega motorja", "Motor 4 kW, 400 V, cos φ = 0,82, η = 0,87. Tok iz omrežja?", "»trifazni«, »tok motorja«.", "trifazna moč",
           ("Vhodna moč.", "P₁ = 4000/0,87 ≈ 4598 W."),
           ("Tok.", "I = 4598/(√3 · 400 · 0,82) ≈ 8,1 A."),
           ("Zaščita.", "Motorsko zaščitno stikalo nastavljeno na nazivni tok s tablice."))),
       D("Električni stroji", "Motorji v mehatroniki.", """
| Motor | Lastnost | Uporaba |
| enosmerni | enostavno krmiljenje vrtljajev z napetostjo | majhni pogoni |
| asinhronski | robusten, n ≈ n_s = 60f/p, slip | črpalke, transporterji |
| koračni | premik v korakih, odprta zanka | 3D tiskalniki, pozicioniranje |
| servo | povratna zanka (enkoder), natančen | CNC, roboti |

**Frekvenčni pretvornik** spreminja frekvenco in napetost (U/f) → zvezno krmiljenje vrtljajev, mehak zagon. **Zvezda-trikot** zagon zmanjša zagonski tok na tretjino.""",
         T("Izberi motor", "Za natančno pozicioniranje osi CNC stroja izberi motor in utemelji.", "»izberi pogon«.", "servo motor",
           ("Zahteva.", "Natančnost, dinamika, ponovljivost."),
           ("Izbira.", "Servo motor z enkoderjem."),
           ("Utemeljitev.", "Zaprta zanka popravi odstopanje, koračni lahko izgubi korak.")))]),

    P(2, "meh_pnevmatika_hidravlika", "Pnevmatika in hidravlika", "Priprava zraka, valji, ventili, sheme, elektropnevmatika, hidravlični sistemi, izračun sil.",
      "Fluidna tehnika poganja prijemala, stiskalnice in transportne sisteme.",
      ["pozna pripravo stisnjenega zraka in pnevmatske elemente,", "bere in riše pnevmatske in elektropnevmatske sheme (označevanje ventilov 5/2, 3/2),", "izračuna silo valja in pozna hidravlične elemente."],
      "1. in 2. del pole (shema, izračun).",
      ["Ventil 5/2 opišeš kot 2 priključka in 5 položajev.", "Pri sili ob povratnem gibu pozabiš odšteti površino bata batnice.", "Pnevmatika in hidravlika zamenjana pri tlakih (6 bar proti 100+ bar)."],
      [D("Pnevmatski elementi in sheme", "Ventili, valji, krmiljenje.", """
Priprava zraka: kompresor, sušilnik, rezervoar, **pripravna grupa** (filter, regulator tlaka, manometer, oljevalnik). Delovni tlak ~6 bar.

**Ventil x/y**: x = število priključkov, y = število položajev. Oznake priključkov: 1 tlak, 2 in 4 delovna, 3 in 5 odzračevanje, 12/14 krmilna.

- enosmerni valj (vzmet), dvosmerni valj,
- dušilno-protipovratni ventil za hitrost giba,
- logični ventili: dvotlačni (IN), izmenični (ALI),
- **elektropnevmatika**: elektromagnetni ventil (Y1), končna stikala/senzorji (B1, B2), krmiljenje z releji ali PLK.""",
         T("Pnevmatska shema s pogojem", "Valj naj gre ven samo, ko sta pritisnjeni obe tipki. Kako?", "»obe tipki«, »varnostni vklop«.", "pnevmatika; IN",
           ("Logična funkcija.", "IN."),
           ("Element.", "Dvotlačni ventil (ali zaporedna 3/2 ventila)."),
           ("Shema.", "Izhod dvotlačnega ventila krmili 5/2 ventil, ta dvosmerni valj."))),
       D("Sile in hidravlika", "F = p · A.", """
> **Sila valja:** F = p · A · η; pri izvleku A = π D²/4, pri uvleku A = π (D² − d²)/4. 1 bar = 10⁵ Pa = 10 N/cm².

Hidravlika: tlaki 100–300 bar, velike sile, hidravlično olje, črpalka, varnostni ventil (omejevalnik tlaka), potni ventili, valji, hidromotorji. **Prostorninski pretok** Q = A · v.""",
         T("Sila pnevmatskega valja", "Valj D = 50 mm, d = 20 mm, p = 6 bar, η = 0,9. Sila pri izvleku in uvleku?", "»sila valja«.", "sila; tlak",
           ("Površina bata.", "A = π · 5²/4 = 19,6 cm²."),
           ("Izvlek.", "F = 60 N/cm² · 19,6 · 0,9 ≈ 1060 N."),
           ("Uvlek.", "A = π(5² − 2²)/4 = 16,5 cm² → F ≈ 890 N.")))]),

    P(3, "meh_plk_senzorji", "Krmilniki, senzorji in HMI", "Zgradba PLK, programski jeziki, logične operacije, časovniki, števci, senzorji, HMI in industrijska omrežja.",
      "Krmiljenje mehatronskih sistemov s programirljivimi krmilniki.",
      ["pozna zgradbo in cikel PLK ter naslavljanje vhodov in izhodov,", "napiše program z logičnimi operacijami, samodržanjem, časovniki in števci,", "izbere ustrezen senzor (induktivni, kapacitivni, optični, ultrazvočni) in pozna HMI."],
      "2. del pole (program) in ustni izpit.",
      ["Induktivni senzor naj zazna plastiko (zazna le kovine).", "Izklopna tipka kot delovni kontakt.", "Časovnik TON zamenjaš s TOF."],
      [D("PLK in programiranje", "LAD, FBD, ST, GRAFCET.", """
Cikel PLK: **branje vhodov → izvajanje programa → pisanje izhodov**. Programski jeziki (IEC 61131-3): lestvični (LAD), funkcijski bločni (FBD), strukturirani tekst (ST), sekvenčni (SFC/GRAFCET).

- samodržanje (Set/Reset ali vzporedni kontakt),
- TON: izhod se vklopi s zakasnitvijo; TOF: izklopi z zakasnitvijo,
- CTU/CTD: štetje kosov,
- **GRAFCET**: koraki in prehodi za zaporedna krmiljenja.""",
         T("Zaporedje dveh valjev", "Valj A gre ven, nato B ven, nato oba nazaj (A+ B+ A− B−). Opiši GRAFCET.", "»zaporedje«, »GRAFCET«.", "GRAFCET; zaporedje",
           ("Koraki.", "0 začetek, 1 A+, 2 B+, 3 A−, 4 B−."),
           ("Prehodi.", "START, a1 (A zunaj), b1, a0, b0."),
           ("Izhodi.", "Y1 v koraku 1–2, Y2 v koraku 2–3 (glede na ventile)."))),
       D("Senzorji in HMI", "Izbira senzorja, analogni signali, vmesnik.", """
| Senzor | Zazna | Opomba |
| induktivni | kovine | kratek doseg, robusten |
| kapacitivni | vse snovi, tudi tekočine | nastavljiva občutljivost |
| optični (odbojni, enosmerni) | predmete | večji doseg |
| ultrazvočni | razdaljo | neodvisen od barve |
| enkoder | kot, pot | inkrementalni/absolutni |

Analogni signali: **4–20 mA** (odporen na motnje, zazna prekinitev), 0–10 V. Izhodi senzorjev PNP (preklopi na +) ali NPN. **HMI**: zaslon na dotik za upravljanje in prikaz procesa; industrijska omrežja: Profinet, Profibus, Modbus, IO-Link.""",
         T("Izberi senzor", "Na tekočem traku je treba šteti plastične steklenice. Kateri senzor?", "»izberi senzor«.", "senzor",
           ("Material.", "Plastika → induktivni ne."),
           ("Možnosti.", "Optični enosmerni ali kapacitivni."),
           ("Izbira.", "Optični (prozornost: odbojni s polarizacijskim filtrom).")))]),

    P(3, "meh_regulacije_robotika", "Regulacije, robotika in vzdrževanje", "Krmiljenje in regulacija, regulacijska zanka, P, I, D, roboti, varnost, vzdrževanje.",
      "Kako sistem sam drži želeno vrednost in kako delujejo industrijski roboti.",
      ["loči odprto krmiljenje in zaprto regulacijsko zanko,", "razloži P, PI in PID regulator in odziv sistema,", "pozna zgradbo in vrste robotov, koordinatne sisteme, varnost in vrste vzdrževanja."],
      "1. del pole in ustni izpit.",
      ["Krmiljenje in regulacijo zamenjaš (regulacija ima povratno vezavo).", "P regulator naj odpravi pogrešek v ustaljenem stanju (to naredi I del).", "Robotsko celico vklopiš brez varnostne ograje."],
      [D("Regulacija", "Regulacijska zanka, regulatorji.", """
**Krmiljenje**: odprta veriga, brez povratne informacije. **Regulacija**: zaprta zanka: merilni člen izmeri **regulirano veličino**, primerja jo z **želeno vrednostjo**, **regulator** iz pogreška določi **postavno veličino**.

| Regulator | Učinek |
| P | hiter odziv, ostane pogrešek |
| I | odpravi pogrešek, počasnejši, lahko niha |
| D | odziv na hitrost spremembe, duši |
| PID | kombinacija: hitro, natančno, stabilno |

Dvopoložajni regulator (termostat): vklop/izklop s histerezo.""",
         T("Opiši regulacijsko zanko", "Opiši regulacijo temperature v peči.", "»regulacijska zanka«.", "regulacija",
           ("Regulirana veličina in senzor.", "Temperatura, termočlen ali Pt100."),
           ("Regulator in pogrešek.", "Želeno 200 °C, izmerjeno 190 °C, pogrešek 10 °C → PID."),
           ("Postavni člen.", "Moč grelca prek tiristorskega regulatorja."))),
       D("Robotika in vzdrževanje", "Roboti, varnost, TPM.", """
Industrijski robot: manipulator (osi, zglobi), krmilnik, učna enota, prijemalo (mehansko, vakuumsko, magnetno). Vrste: **zglobni** (6 osi), **SCARA**, **kartezični**, **delta**; sodelujoči roboti (coboti).

Koordinatni sistemi: svetovni, bazni, orodja (TCP). Varnost: ograja, svetlobne zavese, varnostna stikala, zasilni izklop, zmanjšana hitrost pri učenju.

Vzdrževanje: **korektivno** (po okvari), **preventivno** (po intervalu), **prediktivno** (po stanju: vibracije, temperatura), TPM.""",
         T("Načrtuj vzdrževanje", "Kako bi uvedel prediktivno vzdrževanje na ležaju motorja?", "»vzdrževanje«, »prediktivno«.", "vzdrževanje",
           ("Merjena veličina.", "Vibracije in temperatura ležaja."),
           ("Meja in alarm.", "Trend nad mejo → nalog za zamenjavo."),
           ("Prednost.", "Zamenjava pred okvaro, brez nepotrebnih menjav.")))]),
]
