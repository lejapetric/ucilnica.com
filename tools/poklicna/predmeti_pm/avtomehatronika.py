# Avtomehatronika kot drugi predmet poklicne mature (avtoserviser, tehnik avtomehatronike),
# po predmetnem izpitnem katalogu in poročilu DPK 2026: izpitna pola 1 (30 nalog po 1 točko),
# izpitna pola 2 (7 strukturiranih nalog, 40 točk), ustni izpit.
from predmeti_pm import P, D, T

PREDMET = dict(
    ime="Avtomehatronika",
    rod="avtomehatronike",
    osnova="fizika",
    opis="Avtomehatronika kot drugi predmet poklicne mature: pogonski agregati, podvozja, električni in elektronski sistemi vozil ter vzdrževanje in popravilo karoserij.",
    kartica="Drugi predmet za tehnike avtomehatronike: motorji, podvozje, elektrika in elektronika vozil, karoserija.",
    sklopi={
        1: ("Pogonski agregati", "Motorji z notranjim zgorevanjem, tvorba zmesi, hibridni in električni pogon."),
        2: ("Podvozja motornih vozil", "Prenos moči, zavore, krmilje, vzmetenje, kolesa in pnevmatike."),
        3: ("Električni in elektronski sistemi", "Akumulator, alternator, zaganjalnik, senzorji, vodila CAN, diagnostika."),
        4: ("Karoserija in vzdrževanje", "Karoserija, varnostni sistemi, popravila, vzdrževanje in varno delo."),
    },
    meta=[("2", "Izpitni poli"), ("30 + 40", "Točk pisno"), ("30", "Točk ustno"), ("2.", "Predmet PM")],
    izpit=[
        "Avtomehatronika je <strong>drugi predmet</strong> poklicne mature v programu <strong>tehnik avtomehatronike</strong>. Izpit ima pisni (70 %) in ustni del (30 %).",
        "<strong>Izpitna pola 1</strong>: 30 nalog izbirnega in kratkega tipa po 1 točko iz vseh modulov. <strong>Izpitna pola 2</strong>: 7 strukturiranih nalog (skupaj 40 točk) z izračuni, shemami in opisi postopkov. Dovoljena sta žepno računalo in geometrijsko orodje.",
        "<strong>Ustni izpit</strong>: izpitni listek s tremi vprašanji, pogosto ob sestavnem delu, shemi ali diagnostičnem izpisu.",
    ],
    pole_opis="Vadbene pole v zgradbi poklicne mature: izpitna pola 1 s 30 nalogami in izpitna pola 2 s sedmimi strukturiranimi nalogami.",
    katalog=("Predmetni izpitni katalog za poklicno maturo, avtomehatronika", "https://www.ric.si/poklicna-matura/predmeti/drugi-predmet/"),
    dodatek=" Dovoljeno je žepno računalo.",
)

POGLAVJA = [
    P(1, "avm_motor_delovanje", "Delovanje motorja z notranjim zgorevanjem", "Štiritaktni bencinski in dizelski motor, kompresijsko razmerje, moč in navor, krmiljenje ventilov.",
      "Kako motor iz goriva naredi mehansko delo in s katerimi podatki ga opišemo.",
      ["opiše štiri takte bencinskega in dizelskega motorja ter razlike,", "izračuna delovno prostornino, kompresijsko razmerje, moč in navor,", "pozna dele motorja in krmiljenje ventilov (odmična gred, jermen, veriga)."],
      "pola 1 in strukturirane naloge pole 2 (izračuni).",
      ["Zamenjaš delovno in skupno prostornino valja.", "Moč iz navora računaš brez kotne hitrosti (n v min⁻¹ pretvori).", "Pri dizlu omenjaš svečko za vžig."],
      [D("Štiritaktni motor", "Sesanje, kompresija, delovni takt, izpuh.", """
| Takt | Bencinski motor (Otto) | Dizelski motor |
| 1. sesanje | sesa zmes ali zrak (neposredni vbrizg) | sesa samo zrak |
| 2. kompresija | ε ≈ 10–13 | ε ≈ 16–20, zrak se segreje nad 600 °C |
| 3. delovni takt | vžig s svečko | samovžig vbrizganega goriva |
| 4. izpuh | izpušni ventil odprt | izpušni ventil odprt |

Ena delovna doba = 2 vrtljaja ročične gredi. Deli: blok, glava, bat z obročki, ojnica, ročična gred, vztrajnik, odmična gred, ventili.

> **Delovna prostornina:** V_h = π d²/4 · s; skupna V_H = i · V_h. **Kompresijsko razmerje:** ε = (V_h + V_c)/V_c.""",
         T("Kompresijsko razmerje", "Vrtina 80 mm, gib 90 mm, kompresijski prostor 50 cm³. Izračunaj V_h in ε.", "»kompresijsko razmerje«, »delovna prostornina«.", "ε; prostornina",
           ("Delovna prostornina.", "V_h = π · 8²/4 · 9 = 452 cm³."),
           ("Kompresijsko razmerje.", "ε = (452 + 50)/50 ≈ 10,0."),
           ("Preveri smiselnost.", "Ustreza bencinskemu motorju."))),
       D("Moč, navor in poraba", "Karakteristika motorja.", """
> **Moč:** P = M · ω = M · 2π n / 60 (n v min⁻¹). P[kW] = M[Nm] · n / 9550.

Največji navor je pri nižjih vrtljajih kot največja moč. **Specifična poraba** goriva [g/kWh] je najmanjša v območju največjega navora. Izkoristek bencinskega motorja okoli 30–35 %, dizelskega do 40–45 %.""",
         T("Moč iz navora", "Motor ima pri 4000 min⁻¹ navor 250 Nm. Kolikšna je moč?", "»moč«, »navor«, »vrtljaji«.", "moč; navor",
           ("Formula.", "P = M · n / 9550."),
           ("Izračun.", "P = 250 · 4000 / 9550 ≈ 105 kW."),
           ("V KM.", "≈ 143 KM (1 kW = 1,36 KM).")))]),

    P(1, "avm_tvorba_zmesi", "Tvorba zmesi, vžig in izpušni plini", "Vbrizg bencina in dizla, lambda, vžigalni sistem, katalizator, DPF, SCR, EGR.",
      "Priprava zmesi, vžig in čiščenje izpušnih plinov so temelj sodobne motorne elektronike.",
      ["opiše posredni in neposredni vbrizg bencina ter common rail,", "razloži razmernik zraka λ in delovanje lambda sonde,", "pozna sestavine izpušnih plinov in sisteme za njihovo zmanjšanje."],
      "pola 1, pola 2 in ustni izpit ob diagnostičnih podatkih.",
      ["λ > 1 imenuješ bogata zmes (je revna).", "Tristezni katalizator deluje le okoli λ = 1.", "DPF zamenjaš s SCR."],
      [D("Vbrizg in razmernik zraka", "λ, sonda, common rail.", """
Stehiometrično razmerje bencina: 14,7 kg zraka na 1 kg goriva → **λ = 1**. λ < 1 bogata zmes (več goriva), λ > 1 revna.

- **posredni vbrizg** v sesalni kanal, **neposredni** (GDI) v valj, višji tlak,
- **common rail** (dizel): skupni tlačni vod do 2500 bar, elektromagnetni ali piezo injektorji, več vbrizgov na takt,
- **lambda sonda** pred katalizatorjem meri kisik v izpuhu; krmilnik popravlja količino goriva (zaprta zanka),
- vžig: tuljava na vsaki svečki, kot predvžiga glede na vrtljaje in obremenitev, senzor detonacij.""",
         T("Razloži odčitek lambde", "Diagnostika kaže λ = 0,85 v prostem teku. Kaj to pomeni in kje iščeš napako?", "»lambda«, »bogata zmes«.", "lambda; diagnostika",
           ("Razloži vrednost.", "λ < 1: bogata zmes, preveč goriva."),
           ("Možni vzroki.", "Puščajoč injektor, previsok tlak goriva, napačen signal senzorja temperature ali MAF."),
           ("Postopek.", "Odčitaj napake, preveri tlak, senzorje, injektorje."))),
       D("Izpušni plini", "CO, HC, NOx, trdni delci.", """
| Snov | Nastane | Zmanjšanje |
| CO | nepopolno zgorevanje (bogata zmes) | oksidacijski/tristezni katalizator |
| HC | neizgorelo gorivo | katalizator |
| NOx | visoka temperatura zgorevanja | tristezni katalizator (bencin), EGR, SCR z AdBlue (dizel) |
| trdni delci (saje) | dizel, neposredni vbrizg | filter trdnih delcev (DPF/GPF), regeneracija |
| CO₂ | vsako zgorevanje ogljikovodikov | le manjša poraba |""",
         T("Izberi sistem za NOx", "Kako dizelski motor zmanjša emisije NOx?", "»NOx«, »dizel«.", "NOx; SCR; EGR",
           ("Vzrok.", "Visoke temperature in presežek kisika."),
           ("Ukrep v motorju.", "EGR: del izpušnih plinov nazaj v sesanje, nižja temperatura."),
           ("Ukrep v izpuhu.", "SCR: vbrizg sečnine (AdBlue), NOx → N₂ + H₂O.")))]),

    P(1, "avm_hibridni_elektricni", "Hibridni in električni pogon", "Vrste hibridov, visokonapetostni sistem, baterije, rekuperacija, varno delo z VN.",
      "Električni pogoni so vse pogostejši; katalog zahteva poznavanje sistemov in varnega dela.",
      ["loči blage, polne in priključne hibride ter električna vozila,", "pozna zgradbo VN sistema: baterija, pretvornik, elektromotor, polnjenje,", "pozna postopek breznapetostnega stanja pri VN vozilih."],
      "pola 1 in ustni izpit.",
      ["Delo na VN sistemu brez usposobljenosti in izklopa.", "Zamenjaš AC in DC polnjenje.", "Rekuperacijo opišeš kot polnjenje iz motorja z notranjim zgorevanjem."],
      [D("Vrste pogonov", "Hibridi in BEV.", """
| Vrsta | Lastnost |
| blagi hibrid (MHEV, 48 V) | starter-generator pomaga, ne vozi samo električno |
| polni hibrid (HEV) | kratke razdalje samo električno, baterija se polni med vožnjo |
| priključni hibrid (PHEV) | večja baterija, polnjenje iz omrežja |
| električno vozilo (BEV) | samo elektromotor in baterija |

**Rekuperacija**: pri zaviranju elektromotor deluje kot generator in polni baterijo. **Polnjenje**: AC (vgrajeni polnilnik, do 22 kW), DC hitro (polnilnica, 50–350 kW).""",
         T("Primerjaj pogona", "Primerjaj HEV in PHEV.", "»primerjaj«, »hibrid«.", "hibrid",
           ("Baterija.", "HEV majhna, PHEV večja (10–20 kWh)."),
           ("Polnjenje.", "HEV le med vožnjo, PHEV tudi iz omrežja."),
           ("Električni doseg.", "HEV nekaj km, PHEV 40–80 km."))),
       D("Varno delo z visoko napetostjo", "VN nad 60 V DC / 30 V AC.", """
Visokonapetostni vodniki so **oranžni**. Delo sme opravljati samo usposobljena oseba.

## Breznapetostno stanje (5 pravil)

- izklopi (vžig, servisni konektor, odklopnik),
- zavaruj pred ponovnim vklopom (ključ stran, ključavnica, opozorilna tabla),
- ugotovi breznapetostno stanje z ustreznim merilnikom,
- ozemlji in kratko sklopi (kjer je predpisano),
- zavaruj sosednje dele pod napetostjo.

Osebna zaščitna oprema: izolirane rokavice (razred 0), zaščita obraza, izolirano orodje.""",
         T("Postopek pred popravilom VN", "Na električnem vozilu moraš zamenjati klimatski kompresor (VN). Opiši postopek.", "»visoka napetost«, »varno delo«.", "VN; breznapetostno stanje",
           ("Priprava.", "Usposobljenost, zaščitna oprema, tehnična navodila proizvajalca."),
           ("Izklop in zavarovanje.", "Servisni konektor ven, ključ stran, oznaka."),
           ("Preverjanje.", "Počakaj na izpraznitev kondenzatorjev, izmeri 0 V."),
           ("Delo in ponovni zagon.", "Po popravilu meritev izolacije, nato vklop.")))]),

    P(2, "avm_prenos_moci", "Prenos moči", "Sklopka, menjalnik, prestavna razmerja, diferencial, pogonske gredi, štirikolesni pogon.",
      "Pogonski sklop prenese navor motorja na kolesa.",
      ["opiše enokolutno torno sklopko in dvomasni vztrajnik,", "izračuna prestavno razmerje in navor na kolesih,", "opiše ročni, avtomatski in menjalnik z dvojno sklopko ter diferencial."],
      "pola 1 in računske naloge pole 2.",
      ["Pri prestavi zamenjaš števila zob gonilnega in gnanega zobnika.", "Pozabiš na končno prestavo diferenciala.", "Diferencial opišeš kot zaporo."],
      [D("Sklopka in menjalnik", "Prestavno razmerje.", """
> **Prestavno razmerje:** i = z₂/z₁ = n₁/n₂; **navor:** M₂ = M₁ · i · η. Skupna prestava: i = i_menj · i_dif.

- **sklopka** loči motor od menjalnika: lamela, potisna plošča, izklopni ležaj (mehansko ali hidravlično),
- **ročni menjalnik**: sinhronizatorji izenačijo vrtljaje,
- **avtomatski**: hidrodinamični pretvornik navora + planetni gonili,
- **DSG** (dvojna sklopka): sode in lihe prestave na ločenih gredeh, menjava brez prekinitve,
- **CVT**: brezstopenjsko z jermenom in stožčastima ploščama.""",
         T("Navor na kolesih", "Motor 200 Nm, 1. prestava i = 3,6, diferencial i = 4,1, η = 0,9. Navor na pogonskih kolesih?", "»skupna prestava«, »navor na kolesih«.", "prestava; navor",
           ("Skupna prestava.", "i = 3,6 · 4,1 = 14,76."),
           ("Navor.", "M = 200 · 14,76 · 0,9 ≈ 2657 Nm."),
           ("Razloži.", "Skupaj na obeh kolesih; vrtljaji koles so 14,76-krat manjši."))),
       D("Diferencial in pogon 4 × 4", "Izravnava vrtljajev.", """
**Diferencial** omogoča, da se zunanje kolo v ovinku vrti hitreje od notranjega; navor razdeli enako. Ko eno kolo izgubi oprijem, se vrti samo ono → **zapora diferenciala** ali elektronska (prek zavor, EDS).

Štirikolesni pogon: stalni (sredinski diferencial, Torsen) ali vklopni (lamelna sklopka, Haldex). **Pogonske gredi** imajo homokinetične zgibe (enakomerna hitrost pri kotu).""",
         T("Okvara diferenciala", "Pri zavijanju na parkirišču se sliši ropotanje s sprednje osi. Kaj preveriš?", "»zvok«, »ovinek«, »pogonska gred«.", "homokinetični zgib",
           ("Poveži simptom z delom.", "Ropotanje pri polnem zasuku = zunanji homokinetični zgib."),
           ("Preveri manšeto.", "Strgana manšeta → umazanija, obraba."),
           ("Ukrep.", "Zamenjava zgiba ali gredi, nova mast in manšeta.")))]),

    P(2, "avm_zavore_krmilje", "Zavore, krmilje in vzmetenje", "Hidravlične zavore, ABS, ESP, servo krmilje, geometrija koles, blažilniki, pnevmatike.",
      "Sistemi podvozja, ki določajo varnost in vodljivost vozila.",
      ["opiše hidravlični zavorni sistem, zavorno tekočino in izračuna zavorno silo,", "razloži ABS, ESP in elektromehanski servo volan,", "pozna geometrijo koles (usmerjenost, nagib, zatik), vzmetenje in oznako pnevmatike."],
      "pola 1, pola 2 in ustni izpit.",
      ["Zavorne tekočine ne menjaš zaradi vpijanja vode.", "Zamenjaš nagib in usmerjenost kolesa.", "Oznako pnevmatike bereš napačno (širina v mm, razmerje v %)."],
      [D("Zavorni sistem", "Pascalov zakon, ABS, ESP.", """
> **Hidravlika:** p = F/A; tlak je v sistemu povsod enak, sila na batu kolesa F₂ = p · A₂.

Glavni zavorni valj (tandem, dva kroga), servo ojačevalnik (podtlak ali električna črpalka), kolutne in bobnaste zavore. **Zavorna tekočina** (DOT 4) je higroskopna: voda zniža vrelišče → menjava na 2 leti.

- **ABS**: senzorji vrtljajev koles; ko kolo blokira, modulator zniža tlak → vozilo ostane vodljivo,
- **ESP**: senzorji zasuka volana, zasučne hitrosti, prečnega pospeška; posamično zavira kolesa proti zanašanju.""",
         T("Sila na zavornem batu", "V glavnem valju (A₁ = 3 cm²) je sila 600 N. Kolikšna je sila na batu zavornega sedla A₂ = 15 cm²?", "»tlak«, »zavorna sila«.", "hidravlika",
           ("Tlak.", "p = 600/3 = 200 N/cm² = 20 bar."),
           ("Sila na batu.", "F₂ = 200 · 15 = 3000 N."),
           ("Razloži.", "Večja površina → večja sila, krajši gib."))),
       D("Krmilje, vzmetenje in pnevmatike", "Geometrija, blažilniki, oznake.", """
| Pojem | Pomen |
| usmerjenost (toe) | koti koles v tlorisu, vpliva na obrabo pnevmatik |
| nagib kolesa (camber) | nagib glede na navpičnico |
| zatik (caster) | povratek volana v sredino |

Vzmetenje: vzmeti (vijačne, listnate, zračne), **blažilniki** dušijo nihanje, stabilizator zmanjša nagibanje.

**Oznaka pnevmatike** 205/55 R16 91V: širina 205 mm, višina boka 55 % širine, radialna, premer platišča 16", indeks nosilnosti 91 (615 kg), hitrostni indeks V (240 km/h). Najmanjša globina profila 1,6 mm (zimske 3 mm).""",
         T("Preberi oznako pnevmatike", "Razloži 225/45 R17 94W.", "»oznaka pnevmatike«.", "pnevmatika",
           ("Širina in profil.", "225 mm, višina boka 45 % = 101 mm."),
           ("Konstrukcija in platišče.", "R radialna, 17 palcev."),
           ("Indeksa.", "94 = 670 kg na kolo, W = 270 km/h.")))]),

    P(3, "avm_elektrika_vozila", "Električni sistem vozila", "Akumulator, alternator, zaganjalnik, električne sheme, merjenje z multimetrom.",
      "Napajanje vozila in osnovne električne meritve.",
      ["opiše svinčev in AGM/EFB akumulator ter oznake (Ah, A CCA),", "razloži delovanje alternatorja z regulatorjem in zaganjalnika,", "bere električne sheme in meri napetost, tok, upornost ter padec napetosti."],
      "pola 1, pola 2 (izračuni in sheme) in ustni izpit.",
      ["Tok meriš vzporedno (uničiš varovalko merilnika).", "Pri odklopu akumulatorja najprej odklopiš plus.", "Ne meriš padca napetosti pod obremenitvijo."],
      [D("Akumulator, alternator, zaganjalnik", "Napajalni sistem 12 V.", """
- **akumulator** 12 V: 6 celic po 2,1 V; kapaciteta [Ah], zagonski tok [A, EN]; polnjen 12,6–12,8 V, pod 12,2 V izpraznjen; v vozilih s start-stop AGM ali EFB,
- **alternator**: trifazni generator z diodnim mostičem, regulator drži 13,8–14,6 V,
- **zaganjalnik**: enosmerni motor s elektromagnetnim stikalom in zobnikom v vztrajnik (velik tok, 100–300 A),
- odklop akumulatorja: najprej **minus**, priklop najprej **plus**.""",
         T("Diagnoza praznjenja akumulatorja", "Akumulator je zjutraj prazen. Kako preveriš mirovni tok?", "»mirovni tok«, »praznjenje«.", "akumulator; meritev",
           ("Vozilo v mirovanje.", "Zakleni, počakaj, da se krmilniki uspavajo (do 30 min)."),
           ("Ampermeter zaporedno na minus pol.", "Dovoljeno do okoli 50 mA."),
           ("Iskanje porabnika.", "Izvleci varovalke eno po eno in opazuj tok."))),
       D("Meritve in sheme", "Ohmov zakon v vozilu.", """
> **Ohmov zakon:** U = R · I, **moč** P = U · I.

| Meritev | Kako |
| napetost | vzporedno, vezje pod napetostjo |
| tok | zaporedno ali tokovne klešče |
| upornost | brez napetosti, element odklopljen |
| padec napetosti | na vodu ali kontaktu pod obremenitvijo; nad 0,5 V pomeni slab kontakt |

Oznake sponk (DIN 72552): 30 stalni plus, 15 plus po vžigu, 31 masa, 50 zaganjalnik.""",
         T("Upornost žarnice", "Žarnica 55 W, 12 V. Tok in upornost?", "»izračunaj tok«, »upornost«.", "Ohmov zakon; moč",
           ("Tok.", "I = 55/12 ≈ 4,6 A."),
           ("Upornost v obratovanju.", "R = 12/4,6 ≈ 2,6 Ω."),
           ("Opomba.", "Hladna nitka ima manjšo upornost.")))]),

    P(3, "avm_elektronika_diagnostika", "Senzorji, aktuatorji, vodila in diagnostika", "Senzorji in aktuatorji, krmilnik, CAN, LIN, OBD, branje napak, osciloskop.",
      "Sodobno vozilo vodijo krmilniki, povezani z vodili; serviser dela z diagnostiko.",
      ["opiše delovanje pogostih senzorjev (Hall, induktivni, NTC, MAF, tlačni) in aktuatorjev,", "razloži prenos podatkov po CAN in LIN,", "zna izvesti diagnostiko: branje in brisanje napak, dejanske vrednosti, osciloskop."],
      "pola 1, pola 2 in ustni izpit ob diagnostičnem izpisu.",
      ["Kodo napake zamenjaš z okvarjenim delom (koda kaže na tokokrog).", "Brišeš napake pred zapisom in preizkusno vožnjo.", "CAN-High in CAN-Low zamenjaš pri meritvi."],
      [D("Senzorji in aktuatorji", "Vhodi in izhodi krmilnika.", """
| Senzor | Načelo | Uporaba |
| induktivni | izmenična napetost ob zobnatem kolesu | vrtljaji ročične gredi, ABS (starejši) |
| Hallov | digitalni signal ob magnetu | odmična gred, ABS |
| NTC | upornost pada s temperaturo | temperatura hladilne tekočine, zraka |
| MAF (vroča folija) | ohlajanje grelca | masa sesanega zraka |
| piezo | napetost ob tlaku/vibraciji | senzor detonacij |

Aktuatorji: injektorji, elektromagnetni ventili, koračni motorji, releji, dušilna loputa. Krmilnik dela po načelu **vhod – obdelava – izhod** (EVA).""",
         T("Preveri NTC senzor", "Kako preveriš senzor temperature hladilne tekočine?", "»NTC«, »preveri senzor«.", "NTC; meritev",
           ("Dejanska vrednost v diagnostiki.", "Hladen motor ≈ zunanja temperatura."),
           ("Meritev upornosti pri dveh temperaturah.", "20 °C ≈ 2,5 kΩ, 80 °C ≈ 0,3 kΩ (podatki proizvajalca)."),
           ("Preveri vodnike in vtič.", "Padec napetosti, korozija."))),
       D("Vodila in diagnostika", "CAN, LIN, OBD.", """
**CAN** (Controller Area Network): dva prepletena vodnika CAN-H in CAN-L, diferenčni signal, zaključna upora 120 Ω (skupaj 60 Ω), hitrost do 500 kbit/s. **LIN**: en vodnik, počasen, za udobje (stikala, ogledala). **FlexRay, Ethernet**: hitri sistemi.

**OBD** (On-Board Diagnosis): 16-polna vtičnica, standardizirane kode P0xxx (pogon), Cxxxx (podvozje), Bxxxx (karoserija), Uxxxx (omrežje). Postopek: odčitaj napake in zamrznjene podatke → preveri dejanske vrednosti → meritve (multimeter, osciloskop) → popravilo → brisanje → preizkusna vožnja.""",
         T("Preveri CAN vodilo", "Več krmilnikov ne komunicira. Kako preveriš CAN vodilo?", "»CAN«, »ni komunikacije«.", "CAN; meritev",
           ("Upornost med CAN-H in CAN-L (vozilo izklopljeno).", "Pričakovano 60 Ω; 120 Ω = manjka zaključni upor."),
           ("Napetosti proti masi.", "CAN-H ≈ 2,6 V, CAN-L ≈ 2,4 V v mirovanju."),
           ("Osciloskop.", "Zrcalna signala; iskanje kratkega stika ali prekinitve.")))]),

    P(4, "avm_karoserija_vzdrzevanje", "Karoserija, varnost in vzdrževanje", "Samonosna karoserija, deformacijske cone, pasivna varnost, popravila, servisni intervali, varstvo pri delu in okolje.",
      "Popravilo in vzdrževanje karoserije ter varno delo v delavnici.",
      ["opiše samonosno karoserijo, materiale in deformacijske cone,", "pozna sisteme pasivne varnosti (varnostni pas, zračne blazine) in varno ravnanje z njimi,", "pozna postopke popravil, merjenja karoserije, vzdrževanja in ravnanja z odpadki."],
      "pola 1, pola 2 in ustni izpit.",
      ["Delo na zračnih blazinah brez odklopa akumulatorja in čakanja.", "Varjenje visokotrdnih jekel kot navadnih.", "Odpadna olja in tekočine v kanalizacijo."],
      [D("Karoserija in pasivna varnost", "Materiali, cone, zadrževalni sistemi.", """
**Samonosna karoserija**: varnostna celica potnikov iz visokotrdnih jekel (bor), spredaj in zadaj **deformacijske cone**, ki ob trku absorbirajo energijo. Materiali: jeklo, aluminij, plastika, kompoziti.

**Pasivna varnost**: varnostni pas z zatezalnikom in omejevalnikom sile, zračne blazine (čelne, stranske, zavese), vzglavniki, ISOFIX. Aktivna: ABS, ESP, asistenčni sistemi.

> **Pred delom na zračnih blazinah:** odklopi akumulator in počakaj (pogosto 1–15 min), da se kondenzator v krmilniku izprazni. Sprožilnik shranjuj s simbolom navzgor.""",
         T("Popravilo po trku", "Vozilo ima poškodovan sprednji vzdolžni nosilec. Kako poteka popravilo?", "»popravilo karoserije«, »merjenje«.", "karoserija; popravilo",
           ("Izmeri karoserijo.", "Merilni sistem, primerjava z merami proizvajalca."),
           ("Ravnanje ali zamenjava.", "Visokotrdnih delov ne ravnaš in ne segrevaš: zamenjaš po navodilih."),
           ("Spajanje in zaščita.", "Točkasto/MIG varjenje ali lepljenje, protikorozijska zaščita."))),
       D("Vzdrževanje in varno delo", "Servis, okolje, varstvo pri delu.", """
- **redni servis**: olje in filtri, zavore, pnevmatike, luči, tekočine, jermen po intervalu proizvajalca,
- **varstvo pri delu**: dvigala (podporna mesta), varovanje vozila, zaščitna oprema, prezračevanje (izpušni plini, CO), požarna varnost (gorivo),
- **okolje**: odpadna olja, filtri, akumulatorji, hladilna sredstva (klima, F-plini) so **nevarni odpadki** – ločeno zbiranje in evidenca.""",
         T("Menjava motornega olja", "Opiši postopek menjave olja in filtra.", "»menjava olja«, »servis«.", "servis; olje",
           ("Priprava.", "Topel motor, vozilo na dvigalu, prestrezna posoda."),
           ("Izpust in filter.", "Izvij čep, zamenjaj filter in tesnilo, privij čep z navorom."),
           ("Polnjenje in kontrola.", "Olje po specifikaciji (npr. 5W-30), nivo, ponastavi servisni interval, odpadno olje v zbiralnik.")))]),
]
