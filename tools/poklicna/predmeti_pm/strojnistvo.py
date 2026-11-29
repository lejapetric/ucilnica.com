# Strojništvo kot drugi predmet poklicne mature (strojni tehnik), po predmetnem izpitnem katalogu:
# izpitna pola 1 (30 točk, 30 minut), izpitna pola 2 (40 točk, 90 minut), ustni izpit 30 točk.
from predmeti_pm import P, D, T

PREDMET = dict(
    ime="Strojništvo",
    rod="strojništva",
    osnova="fizika",
    opis="Strojništvo kot drugi predmet poklicne mature za strojne tehnike: tehnična dokumentacija, trdnost in dimenzioniranje strojnih delov, termodinamika ter obdelava z odrezovanjem in merjenje.",
    kartica="Drugi predmet za strojne tehnike: tehnična dokumentacija, trdnost, strojni elementi, termodinamika in obdelava.",
    sklopi={
        1: ("Tehnična dokumentacija", "Projekcije, prerezi, kotiranje, tolerance, ujemi in hrapavost."),
        2: ("Mehanika in strojni elementi", "Statika, trdnost, vezni elementi, gredi, ležaji in gonila."),
        3: ("Termodinamika in energetika", "Plinski zakoni, krožni procesi, prenos toplote, energijski viri."),
        4: ("Obdelava in merjenje", "Odrezovanje, rezalni parametri, CNC in merilna tehnika."),
    },
    meta=[("2", "Izpitni poli"), ("30 + 90", "Minut"), ("70 + 30", "Točk (pisno + ustno)"), ("2.", "Predmet PM")],
    izpit=[
        "Strojništvo je <strong>drugi predmet</strong> poklicne mature v programu <strong>strojni tehnik</strong>. Izpit ima pisni (70 točk) in ustni del (30 točk).",
        "<strong>Izpitna pola 1</strong> (30 minut, 30 točk): krajše naloge izbirnega in kratkega tipa. <strong>Izpitna pola 2</strong> (90 minut, 40 točk): strukturirane naloge z risbo, izračuni trdnosti, termodinamike in tehnologije. Dovoljeni so žepno računalo, geometrijsko orodje in strojniški priročnik po navodilih RIC.",
        "<strong>Ustni izpit</strong>: tri vprašanja, pogosto ob risbi, strojnem delu ali merilu.",
    ],
    pole_opis="Vadbene pole v zgradbi poklicne mature: izpitna pola 1 s krajšimi nalogami (30 točk) in izpitna pola 2 s strukturiranimi nalogami (40 točk).",
    katalog=("Predmetni izpitni katalog za poklicno maturo, strojništvo", "https://www.ric.si/poklicna-matura/predmeti/drugi-predmet/"),
    dodatek=" Dovoljena sta žepno računalo in strojniški priročnik.",
)

POGLAVJA = [
    P(1, "str_tehnicna_dokumentacija", "Tehnična dokumentacija", "Pravokotna projekcija, pogledi, prerezi, kotiranje, tolerance, ujemi, hrapavost, sestavne risbe.",
      "Tehnična risba je jezik strojnika; na izpitu jo bereš in dopolnjuješ.",
      ["nariše in bere poglede v pravokotni projekciji ter prereze,", "pravilno kotira in označi tolerance, ujeme in hrapavost,", "bere sestavne risbe in kosovnice."],
      "obe poli (dopolnjevanje risb) in ustni izpit.",
      ["Tloris narišeš nad narisom (evropska metoda: pod).", "Kotiraš skrite robove ali podvajaš kote.", "Ujem razbereš napačno iz tolerančnih polj."],
      [D("Pogledi in prerezi", "Projekcija, šrafura, posebni prerezi.", """
**Evropska projekcija (E)**: naris je glavni pogled; tloris je **pod** narisom, levi stranski ris **desno** od narisa. Vidni robovi debela polna črta, skriti tanka črtkana, osi tanka črta-pika.

| Prerez | Uporaba |
| polni prerez | notranjost simetričnega kosa |
| polovični prerez | simetrični deli: pol pogled, pol prerez |
| delni prerez | majhen del (izvrtina) |
| zasukani/izvlečeni prerez | profil rebra, gredi |

V vzdolžnem prerezu **ne šrafiramo** gredi, vijakov, zatičev, kroglic, reber.""",
         T("Določi manjkajoči pogled", "Dana sta naris in tloris prizme z izvrtino. Nariši stranski ris.", "»nariši manjkajoči pogled«.", "projekcija",
           ("Prenesi višine iz narisa.", "Vodoravne pomožne črte."),
           ("Prenesi globine iz tlorisa.", "S pomočjo črte pod 45°."),
           ("Nariši vidne in skrite robove.", "Izvrtina kot črtkana, os kot črta-pika."))),
       D("Kotiranje, tolerance, hrapavost", "Mere in kakovost površin.", """
Kotiramo **funkcionalne mere**, vsako samo enkrat, od baznih ploskev. Znaki: Ø premer, R polmer, □ kvadrat, M navoj (M12 × 1,5).

**Toleranca** T = ES − EI (izvrtina) ali es − ei (gred). Sistem enotne izvrtine: H (EI = 0). Ujemi: ohlapni (H7/f7), prehodni (H7/k6), tesni (H7/p6).

**Hrapavost** Ra: 0,8 µm brušeno, 3,2 µm fino struženo, 12,5 µm grobo. **Geometrijske tolerance**: ravnost, okroglost, vzporednost, pravokotnost, soosnost.""",
         T("Mejne mere ujema", "Ø40 H7 (+0,025/0) in gred Ø40 f7 (−0,025/−0,050). Zračnosti?", "»zračnost«, »ujem«.", "toleranca; ujem",
           ("Mejne mere.", "Izvrtina 40,000–40,025; gred 39,950–39,975."),
           ("Z_max.", "40,025 − 39,950 = 0,075 mm."),
           ("Z_min.", "40,000 − 39,975 = 0,025 mm → ohlapni.")))]),

    P(2, "str_statika_trdnost", "Statika in trdnost", "Sile, momenti, ravnotežje, napetosti: nateg, tlak, strig, upogib, torzija, varnost.",
      "Preden del dimenzioniramo, izračunamo sile in napetosti v njem.",
      ["sestavlja sile in računa reakcije v podporah z ravnotežnimi enačbami,", "izračuna napetosti pri osnovnih obremenitvah in jih primerja z dopustnimi,", "pozna Hookov zakon in diagram napetost–raztezek."],
      "izpitna pola 2 (računske naloge).",
      ["Momente računaš brez pravokotne ročice.", "Mešaš enote (N/mm² = MPa).", "Upogibni odpornostni moment kroga W = πd³/32 zamenjaš s polarnim (πd³/16)."],
      [D("Ravnotežje sil", "Reakcije podpor.", """
> **Ravnotežje:** ΣF_x = 0, ΣF_y = 0, ΣM = 0. **Moment:** M = F · r (r = pravokotna ročica).

Nosilec na dveh podporah: z momentno enačbo okoli ene podpore izračunaš reakcijo v drugi, nato iz ΣF_y še prvo.""",
         T("Reakcije nosilca", "Nosilec dolžine 4 m na podporah A in B, sila 6 kN na razdalji 1 m od A. Reakciji?", "»reakcije«, »nosilec«.", "ravnotežje",
           ("Momenti okoli A.", "F_B · 4 − 6 · 1 = 0 → F_B = 1,5 kN."),
           ("Vsota sil.", "F_A = 6 − 1,5 = 4,5 kN."),
           ("Preveri z momenti okoli B.", "4,5 · 4 = 6 · 3 ✓."))),
       D("Napetosti", "σ, τ, dopustna napetost.", """
| Obremenitev | Napetost | Opomba |
| nateg / tlak | σ = F/A | |
| strig | τ = F/A | zatiči, kovice (paziti na število strižnih ploskev) |
| upogib | σ = M_u/W, W_krog = πd³/32 | |
| torzija | τ = M_t/W_p, W_p = πd³/16 | gredi |

**Hookov zakon**: σ = E · ε (jeklo E ≈ 210 000 N/mm²). Iz natezne preizkušnje: meja tečenja R_e, natezna trdnost R_m. **Dopustna napetost** σ_dop = R_e/ν (ν = varnost).""",
         T("Premer natezne palice", "Palica iz S235 (R_e = 235 N/mm²), sila 40 kN, varnost 2. Najmanjši premer?", "»dimenzioniraj«, »premer«.", "nateg; dimenzioniranje",
           ("Dopustna napetost.", "σ_dop = 235/2 = 117,5 N/mm²."),
           ("Potrebna površina.", "A = 40 000/117,5 = 340 mm²."),
           ("Premer.", "d = √(4A/π) = 20,8 mm → izberi 22 mm.")))]),

    P(2, "str_strojni_elementi", "Strojni elementi", "Vijačne zveze, zatiči, peresa, gredi, ležaji, sklopke, zobniška in jermenska gonila.",
      "Dimenzioniranje in izbira standardnih strojnih delov.",
      ["izračuna vijak na nateg in pozna oznake trdnostnih razredov (8.8),", "dimenzionira gred na torzijo in izbere kotalni ležaj,", "izračuna prestavo in osnovne mere zobniškega gonila."],
      "izpitna pola 2 in ustni izpit.",
      ["Pri vijaku računaš s premerom namesto z napetostnim prerezom A_s.", "Modul zobnika zamenjaš z razdaljo med zobmi.", "Moč gredi brez ω (P = M·ω)."],
      [D("Vijaki in gredi", "Trdnostni razred, torzija.", """
Oznaka **8.8**: R_m = 8 · 100 = 800 N/mm², R_e = 0,8 · 800 = 640 N/mm². Vijak računamo na nateg z napetostnim prerezom A_s (M10: 58 mm², M12: 84,3 mm²).

> **Gred:** M_t = P/ω = 9550 · P[kW]/n [Nm]; τ = M_t/W_p ≤ τ_dop; d ≥ ∛(16 M_t / (π τ_dop)).

Ležaji: kotalni (kroglični, valjčni, stožčasti, igličasti) in drsni. Izbira po obremenitvi (dinamična nosilnost C) in vrtljajih.""",
         T("Premer gredi", "Gred prenaša 7,5 kW pri 300 min⁻¹, τ_dop = 40 N/mm². Premer?", "»gred«, »torzija«.", "gred; torzija",
           ("Torzijski moment.", "M_t = 9550 · 7,5/300 = 238,75 Nm = 238 750 Nmm."),
           ("Premer.", "d = ∛(16 · 238 750 / (π · 40)) ≈ 31,2 mm."),
           ("Izbira.", "d = 32 mm (oslabitev z utorom → 35 mm)."))),
       D("Gonila", "Zobniki, jermeni, verige.", """
> **Zobnik:** d = m · z, d_a = m (z + 2), d_f = m (z − 2,5), korak p = π m; osna razdalja a = (d₁ + d₂)/2. **Prestava** i = z₂/z₁ = n₁/n₂.

Vrste: čelni (ravni, poševni), stožčasti (osi se sekata), polžni (velika prestava, samozapornost), planetni. Jermeni: klinasti, zobati (brez zdrsa), ploščati. Verige za velike sile pri majhnih hitrostih.""",
         T("Mere zobniškega para", "m = 3 mm, z₁ = 20, z₂ = 60. Izračunaj premera, osno razdaljo in prestavo.", "»modul«, »osna razdalja«.", "zobnik",
           ("Razdelna premera.", "d₁ = 60 mm, d₂ = 180 mm."),
           ("Osna razdalja.", "a = (60 + 180)/2 = 120 mm."),
           ("Prestava.", "i = 60/20 = 3.")))]),

    P(3, "str_termodinamika", "Termodinamika", "Plinski zakoni, stanja plina, p-V diagram, prvi in drugi zakon, krožni procesi, izkoristek.",
      "Termodinamika opisuje pretvarjanje toplote v delo v motorjih, kompresorjih in hladilnih napravah.",
      ["uporablja splošno plinsko enačbo in posebne spremembe stanja,", "riše in bere p-V diagram ter izračuna delo,", "razloži krožne procese (Carnot, Otto, Diesel, Rankine) in izkoristek ter hladilni proces."],
      "izpitna pola 2 (izračuni) in ustni izpit.",
      ["Temperaturo vstaviš v °C namesto v K.", "Izohoro zamenjaš z izobaro.", "Izkoristek Carnota računaš s °C."],
      [D("Plinski zakoni", "Spremembe stanja idealnega plina.", """
> **Splošna plinska enačba:** p · V = m · R · T; p₁V₁/T₁ = p₂V₂/T₂ (T v K, T = t + 273).

| Sprememba | Konstantno | Zakon | Delo |
| izotermna | T | pV = konst. (Boyle) | W = p₁V₁ ln(V₂/V₁) |
| izobarna | p | V/T = konst. | W = p (V₂ − V₁) |
| izohorna | V | p/T = konst. | W = 0 |
| adiabatna | brez izmenjave toplote | pV^κ = konst. (κ zraka = 1,4) | |

**Prvi zakon**: Q = ΔU + W. Specifična toplota: Q = m c ΔT.""",
         T("Izohorno segrevanje", "Jeklenka 20 L, zrak 150 bar pri 20 °C se segreje na 50 °C. Tlak?", "»tlak po segrevanju«, »zaprta posoda«.", "izohora",
           ("Sprememba.", "V = konst. → p/T = konst."),
           ("Temperature v K.", "293 K → 323 K."),
           ("Tlak.", "p₂ = 150 · 323/293 ≈ 165 bar."))),
       D("Krožni procesi", "Carnot, Otto, Diesel, parni proces, hladilni proces.", """
> **Izkoristek Carnota:** η_C = 1 − T_h/T_v (najvišji možen med dvema temperaturama).

- **Otto**: 2 adiabati + 2 izohori, η = 1 − 1/ε^(κ−1),
- **Diesel**: dovajanje toplote pri p = konst.,
- **Rankine (parni)**: kotel, turbina, kondenzator, črpalka (termoelektrarne),
- **hladilni proces / toplotna črpalka**: kompresor, kondenzator, ekspanzijski ventil, uparjalnik; grelno število COP = Q_v/W.""",
         T("Carnotov izkoristek", "Toplotni stroj dela med 500 °C in 30 °C. Največji izkoristek?", "»izkoristek«, »Carnot«.", "Carnot",
           ("Temperature v K.", "773 K in 303 K."),
           ("Izkoristek.", "η = 1 − 303/773 ≈ 0,61."),
           ("Razlaga.", "Realni stroji imajo manj zaradi izgub.")))]),

    P(3, "str_prenos_toplote_energija", "Prenos toplote in energijski viri", "Prevod, konvekcija, sevanje, toplotna izolacija, goriva, obnovljivi viri, kotli in toplotne črpalke.",
      "Kako toplota prehaja skozi stene in kako pridobivamo energijo.",
      ["loči prevod, konvekcijo in sevanje ter izračuna toplotni tok skozi steno,", "pozna toplotno izolacijo in toplotne izgube stavb,", "pozna fosilne in obnovljive energijske vire ter naprave za njihovo pretvorbo."],
      "obe poli in ustni izpit.",
      ["Debelino vstaviš v cm namesto v m.", "U-vrednost zamenjaš s toplotno prevodnostjo λ.", "Biomaso uvrstiš med fosilna goriva."],
      [D("Prenos toplote", "Prevod, konvekcija, sevanje.", """
> **Prevod skozi steno:** Φ = λ · A · ΔT / d [W]; za večslojno steno s toplotno prehodnostjo U: Φ = U · A · ΔT.

- **prevod**: v trdnih snoveh (λ bakra 380, jekla 50, opeke 0,8, izolacije 0,04 W/mK),
- **konvekcija**: s tokom tekočine ali plina (radiator, hladilnik motorja),
- **sevanje**: elektromagnetno, brez snovi (sonce, infrardeči grelec),
- **toplotni izmenjevalniki**: istosmerni in protitočni (učinkovitejši).""",
         T("Toplotne izgube stene", "Stena 12 m², U = 0,25 W/m²K, notri 20 °C, zunaj −10 °C. Toplotni tok?", "»toplotne izgube«, »U«.", "prenos toplote",
           ("Razlika temperatur.", "ΔT = 30 K."),
           ("Toplotni tok.", "Φ = 0,25 · 12 · 30 = 90 W."),
           ("Energija v enem dnevu.", "90 W · 24 h = 2,16 kWh."))),
       D("Energijski viri", "Fosilni in obnovljivi viri.", """
| Vir | Pretvorba | Opomba |
| premog, nafta, plin | zgorevanje → toplota → para/motor | CO₂, omejene zaloge |
| jedrska energija | cepitev urana → para | brez CO₂, odpadki |
| voda | hidroelektrarna, turbine (Kaplan, Francis, Pelton) | |
| veter | vetrna turbina | spremenljivo |
| sonce | sončni kolektorji (toplota), fotovoltaika (elektrika) | |
| biomasa | kotli na pelete, sekance | obnovljiv, CO₂ nevtralen |
| okolje | toplotna črpalka (zrak, voda, zemlja) | COP 3–5 |

**Kurilnost** goriva H_i [MJ/kg]: Q = m · H_i.""",
         T("Toplota iz goriva", "Koliko toplote da 50 kg peletov s H_i = 17 MJ/kg pri izkoristku kotla 90 %?", "»kurilnost«, »izkoristek kotla«.", "gorivo",
           ("Toplota goriva.", "Q = 50 · 17 = 850 MJ."),
           ("Koristna toplota.", "0,9 · 850 = 765 MJ."),
           ("V kWh.", "765/3,6 ≈ 212 kWh.")))]),

    P(4, "str_obdelava_merjenje", "Obdelava z odrezovanjem in merjenje", "Struženje, frezanje, vrtanje, brušenje, rezalni parametri, orodja, CNC, merila in kontrola.",
      "Tehnologija izdelave in kontrola izdelkov.",
      ["pozna postopke odrezovanja, stroje in orodja,", "izračuna rezalno hitrost, vrtljaje, podajanje in strojni čas,", "pozna merila (pomično merilo, mikrometer, merilna ura, kalibri) in napake merjenja."],
      "obe poli in ustni izpit (merilo, orodje).",
      ["Pri mikrometru pozabiš na pol milimetra na skali.", "Vrtljaje računaš s premerom v m.", "Mejni kaliber: »ne gre« stran mora iti."],
      [D("Postopki in rezalni parametri", "v_c, n, f, strojni čas.", """
> **Vrtljaji:** n = 1000 · v_c / (π · d); **hitrost podajanja:** v_f = f · n (struženje) ali v_f = f_z · z · n (frezanje); **strojni čas:** t = L / v_f.

Orodja: hitrorezno jeklo (HSS), karbidne trdine (HM), keramika, CBN, diamant. Rezalna tekočina hladi in maže. Obdelovalnost odvisna od materiala (aluminij velike v_c, nerjavno jeklo manjše).""",
         T("Strojni čas struženja", "Vzdolžno struženje Ø60 mm, L = 120 mm, v_c = 150 m/min, f = 0,25 mm/vrt. Čas enega prehoda?", "»strojni čas«.", "rezalni parametri",
           ("Vrtljaji.", "n = 1000 · 150/(π · 60) ≈ 796 min⁻¹."),
           ("Podajanje.", "v_f = 0,25 · 796 ≈ 199 mm/min."),
           ("Čas.", "t = 120/199 ≈ 0,6 min."))),
       D("Merjenje in kontrola", "Merila, kalibri, napake.", """
| Merilo | Natančnost | Uporaba |
| pomično merilo (nonij) | 0,05 ali 0,02 mm | zunanje, notranje mere, globina |
| mikrometer | 0,01 mm | natančne zunanje mere |
| merilna ura | 0,01 mm | odstopanja, opletanje |
| mejni kalibri | da/ne | serijska kontrola (»gre« / »ne gre«) |
| koordinatni merilni stroj | µm | kompleksni deli |

Napake merjenja: sistematične (nepravilna ničla, temperatura – merimo pri 20 °C) in naključne (paralaksa, sila merjenja). Odčitek mikrometra: skala na tulcu + bobnič × 0,01 mm.""",
         T("Odčitaj mikrometer", "Na tulcu je vidno 12,5 mm, bobnič kaže 23. Mera?", "»odčitaj«, »mikrometer«.", "mikrometer",
           ("Tulec.", "12,5 mm (vidna je polovična črtica)."),
           ("Bobnič.", "23 · 0,01 = 0,23 mm."),
           ("Skupaj.", "12,73 mm.")))]),
]
