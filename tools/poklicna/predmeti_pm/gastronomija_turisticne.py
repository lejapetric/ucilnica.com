# Gastronomija in turistične storitve kot drugi predmet poklicne mature (gastronomsko-turistični
# tehnik), po predmetnem izpitnem katalogu: 1. del pisnega izpita 30 točk, 2. del 40 točk,
# ustni izpit 30 točk.
from predmeti_pm import P, D, T

PREDMET = dict(
    ime="Gastronomija in turistične storitve",
    rod="gastronomije in turističnih storitev",
    osnova="geografija",
    opis="Gastronomija in turistične storitve kot drugi predmet poklicne mature za gastronomsko-turistične tehnike: receptorska dela, menuji in prehrana, živila in pijače, uspešnost poslovanja in kalkulacije, podjetništvo ter kulinarična in kulturna dediščina v turizmu.",
    kartica="Drugi predmet za gastronomsko-turistične tehnike: recepcija, menuji, živila, pijače, kalkulacije, dediščina v turizmu.",
    sklopi={
        1: ("Turistične storitve", "Receptorska dela, nastanitev in turistični proizvod."),
        2: ("Gastronomija", "Menuji, prehrana, živila in pijače."),
        3: ("Poslovanje", "Stroški, kalkulacije, kazalniki in podjetništvo."),
        4: ("Dediščina v turizmu", "Slovenska kulinarika, vina, zaščiteni pridelki in kulturna dediščina."),
    },
    meta=[("1", "Izpitna pola"), ("30 + 40", "Točk pisno"), ("30", "Točk ustno"), ("2.", "Predmet PM")],
    izpit=[
        "Gastronomija in turistične storitve je <strong>drugi predmet</strong> poklicne mature v programu <strong>gastronomsko-turistični tehnik</strong>. Izpit ima pisni (70 točk) in ustni del (30 točk).",
        "Pisna pola ima <strong>1. del</strong> (30 točk) s krajšimi nalogami in <strong>2. del</strong> (40 točk) s strukturiranimi nalogami ob primeru: rezervacija, sestava menija, kalkulacija, kazalniki, ponudba s poudarkom na dediščini. Dovoljeno je žepno računalo.",
        "<strong>Ustni izpit</strong>: tri vprašanja, pogosto ob situaciji iz hotela, restavracije ali turistične agencije.",
    ],
    pole_opis="Vadbene pole v zgradbi poklicne mature: 1. del (30 točk) in 2. del s strukturiranimi nalogami (40 točk).",
    katalog=("Predmetni izpitni katalog za poklicno maturo, gastronomija in turistične storitve", "https://www.ric.si/poklicna-matura/predmeti/drugi-predmet/"),
    dodatek=" Dovoljeno je žepno računalo.",
)

POGLAVJA = [
    P(1, "gts_recepcija", "Receptorska dela", "Rezervacije, prijava in odjava gostov, prijava v register, zasedenost, cene sob, pritožbe.",
      "Recepcija je prvi in zadnji stik gosta s hotelom.",
      ["pozna vrste rezervacij, garancije in odpovedi,", "izvede prijavo in odjavo gosta (check-in, check-out), prijavo v register gostov in obračun turistične takse,", "izračuna zasedenost, ADR in RevPAR ter ravna s pritožbami."],
      "2. del pole (izračuni, postopki) in ustni izpit.",
      ["Zasedenost postelj računaš s sobami.", "Pozabiš prijaviti gosta v register (eTurizem) v roku.", "Ob pritožbi se izgovarjaš namesto, da poslušaš in ponudiš rešitev."],
      [D("Rezervacije, prijava, odjava", "Potek bivanja gosta.", """
**Rezervacije**: individualne, skupinske, prek spletnih posrednikov (booking platforme), garantirane (s kreditno kartico, avansom) in negarantirane; **overbooking**; pogoji odpovedi.

- **check-in**: identifikacija, prijava v register gostov (eTurizem), ključ, informacije o hotelu,
- med bivanjem: storitve, sporočila, budnice, prtljaga,
- **check-out**: račun (nočitve, storitve, turistična taksa), plačilo, slovo, povratne informacije.

Storitve po obsegu: nočitev z zajtrkom (BB), polpenzion (HB), polni penzion (FB), all inclusive.""",
         T("Obračun bivanja", "Par 3 noči v dvoposteljni sobi, 90 € na sobo na noč z zajtrkom, turistična taksa 2,50 € na osebo na noč. Znesek?", "»račun«, »turistična taksa«.", "obračun",
           ("Nočitve.", "3 · 90 = 270 €."),
           ("Taksa.", "2 osebi · 3 noči · 2,50 = 15 €."),
           ("Skupaj.", "285 €."))),
       D("Kazalniki nastanitve in pritožbe", "Zasedenost, ADR, RevPAR.", """
> **Zasedenost sob** = prodane sobe / razpoložljive sobe · 100 %. **ADR** (povprečna cena sobe) = prihodek od sob / prodane sobe. **RevPAR** = prihodek od sob / razpoložljive sobe = ADR · zasedenost.

**Pritožbe** (metoda LAST): **L**isten (poslušaj), **A**pologize (opraviči se), **S**olve (reši), **T**hank (zahvali se). Zapiši pritožbo, obvesti odgovorne, preveri izid.""",
         T("Izračun zasedenosti", "Hotel ima 80 sob, prodanih 60, prihodek od sob 5400 €. Zasedenost, ADR, RevPAR?", "»zasedenost«, »ADR«.", "kazalniki nastanitve",
           ("Zasedenost.", "60/80 = 75 %."),
           ("ADR.", "5400/60 = 90 €."),
           ("RevPAR.", "5400/80 = 67,50 €.")))]),

    P(2, "gts_menuji_prehrana", "Menuji in prehrana", "Sestava menija, zaporedje jedi, jedilni list, zdrava prehrana, posebne diete, alergeni.",
      "Sestava uravnoteženega menija, ki ustreza gostu in priložnosti.",
      ["sestavi meni po pravilih zaporedja in usklajenosti jedi,", "upošteva načela zdrave prehrane in prehranske potrebe skupin,", "pozna posebne diete in označevanje 14 alergenov."],
      "2. del pole (sestava menija) in ustni izpit.",
      ["Ponavljaš isto živilo ali pripravo v več hodih.", "Ne označiš alergenov.", "Vegetarijanski meni z mesno juho."],
      [D("Sestava menija", "Hodi in pravila.", """
Zaporedje (klasični meni): **hladna predjed → juha → topla predjed → glavna jed s prilogo in zelenjavo → sir → sladica**; danes pogosto skrajšano (predjed, juha, glavna jed, sladica).

Pravila: ne ponavljaj živila, barve, načina priprave ali omake; od lažjega k težjemu; upoštevaj letni čas, priložnost, gosta in ceno; jasni nazivi jedi.

**Jedilni list** (stalna ponudba, à la carte) in **dnevni meni**.""",
         T("Sestavi meni", "Sestavi štirihodni jesenski meni za poslovno kosilo.", "»sestavi meni«.", "meni",
           ("Predjed in juha.", "Carpaccio iz pečene buče; gobova kremna juha."),
           ("Glavna jed.", "Pečena svinjska ribica, ajdova kaša, glazirano korenje."),
           ("Sladica in preverba.", "Jabolčni zavitek; ni ponavljanja živil in priprav."))),
       D("Zdrava prehrana in diete", "Hranila, piramida, alergeni.", """
Hranila: **beljakovine** (gradnja), **ogljikovi hidrati** (energija), **maščobe** (energija, vitamini A, D, E, K), vitamini, minerali, voda, vlaknine. Energijska vrednost: 1 g beljakovin ali OH = 17 kJ (4 kcal), 1 g maščob = 37 kJ (9 kcal).

Diete: vegetarijanska, veganska, brezglutenska (celiakija), brez laktoze, diabetična, lahka dieta.

**14 alergenov** (uredba EU): žita z glutenom, raki, jajca, ribe, arašidi, soja, mleko, oreščki, listna zelena, gorčično seme, sezam, žveplov dioksid in sulfiti, volčji bob, mehkužci.""",
         T("Prilagodi meni", "Gost ima celiakijo. Kako prilagodiš meni s pšenično juho z rezanci in panirano ribo?", "»celiakija«, »prilagodi«.", "dieta; alergeni",
           ("Prepoznaj.", "Brez glutena (pšenica, ječmen, rž, oves)."),
           ("Zamenjave.", "Juha z rižem ali brez vložka; riba na žaru ali v brezglutenski panadi."),
           ("Kuhinja.", "Ločena oprema in olje (navzkrižna kontaminacija).")))]),

    P(2, "gts_zivila_pijace", "Živila in pijače", "Sestava živil, živila živalskega in rastlinskega izvora, shranjevanje, kava, čaj, pivo, žgane pijače, postrežba vina.",
      "Poznavanje živil in pijač je osnova kakovostne ponudbe.",
      ["pozna sestavo in kakovost glavnih skupin živil ter pravilno shranjevanje,", "pozna vrste brezalkoholnih in alkoholnih pijač,", "pozna temperature in postrežbo pijač ter usklajevanje vina z jedmi."],
      "1. in 2. del pole, ustni izpit.",
      ["Rdeče vino serviraš ledeno hladno ali pretoplo (16–18 °C).", "Penino odpreš s pokom (strežba tiho).", "Kuhano in surovo meso shranjuješ skupaj."],
      [D("Živila", "Skupine, sestava, shranjevanje.", """
| Skupina | Pomembno |
| meso, ribe | beljakovine; hladna veriga 0–4 °C, ribe na ledu |
| mleko in izdelki | kalcij; pasterizacija, UHT |
| jajca | svežina (preizkus v vodi), oznaka 0–3 (način reje) |
| žita | škrob, vlaknine; moka tip 500, 850, polnozrnata |
| sadje, zelenjava | vitamini, vlaknine; sezonsko |
| maščobe | olja, maslo; točka dimljenja |

Shranjevanje: hladilnik 0–5 °C, zamrzovalnik −18 °C, FIFO, ločeno surovo in toplotno obdelano.""",
         T("Pravilno shranjevanje", "Prevzameš svežo ribo in mleto meso. Kako ju shraniš?", "»shranjevanje«, »prevzem«.", "hladna veriga",
           ("Kontrola ob prevzemu.", "Temperatura, vonj, embalaža, rok."),
           ("Shranjevanje.", "Riba na ledu v hladilnici 0–2 °C, mleto meso do 2 °C."),
           ("Poraba.", "Isti ali naslednji dan, FIFO."))),
       D("Pijače", "Brezalkoholne in alkoholne, postrežba.", """
| Pijača | Temperatura postrežbe |
| penina | 6–8 °C |
| belo vino | 8–12 °C |
| rdeče vino | 16–18 °C |
| pivo | 6–8 °C (lager), temna 10–12 °C |

Vino: belo k ribam in belemu mesu, rdeče k rdečemu mesu in divjačini, sladko k sladicam; regija k regiji. Kava: espresso (25–30 mL, 25 s), kapučino, makiato. Čaj: črni (vrela voda, 3–5 min), zeleni (70–80 °C). Žgane pijače: sadjevec, brinjevec, viljamovka, konjak, viski.""",
         T("Priporoči vino", "Gost naroči postrv na žaru. Katero slovensko vino priporočiš in kako ga postrežeš?", "»priporoči vino«.", "vino; jed",
           ("Uskladitev.", "Lahka riba → suho belo vino."),
           ("Predlog.", "Sauvignon ali rebula."),
           ("Postrežba.", "10 °C, pokažeš etiketo, poskus gostitelju, nato natočiš.")))]),

    P(3, "gts_poslovanje", "Uspešnost poslovanja in kalkulacije", "Stroški, amortizacija, bilanca, izkaz poslovnega izida, kazalniki, kalkulacija cene jedi, normativ, DDV.",
      "Gostinski obrat mora pokriti stroške in ustvariti dobiček.",
      ["loči stalne in spremenljive stroške ter izračuna amortizacijo,", "pozna bilanco stanja in izkaz poslovnega izida ter izračuna kazalnike,", "izračuna prodajno ceno jedi in pijače s kalkulacijo in DDV."],
      "2. del pole (kalkulacije) in ustni izpit.",
      ["DDV za hrano in pijačo zamenjan (hrana 9,5 %, alkohol 22 %).", "Normativ za 10 oseb ne preračunaš na porcijo.", "Amortizacijo prišteješ kot izdatek ob nakupu."],
      [D("Kalkulacija cene jedi", "Normativ, nabavna vrednost, faktor, DDV.", """
**Normativ** je recept s količinami za določeno število porcij. Nabavna vrednost porcije = vsota (količina · cena) / število porcij.

> **Prodajna cena brez DDV** = nabavna vrednost · faktor (ali + marža); **prodajna cena z DDV** = cena · (1 + stopnja DDV).

DDV v gostinstvu: priprava in postrežba hrane 9,5 %, alkoholne pijače 22 % (preveri veljavne stopnje).""",
         T("Cena porcije", "Material za 10 porcij stane 32 €, faktor 3,2, DDV 9,5 %. Cena porcije z DDV?", "»kalkulacija«, »faktor«.", "kalkulacija",
           ("Nabavna vrednost porcije.", "32/10 = 3,20 €."),
           ("Cena brez DDV.", "3,20 · 3,2 = 10,24 €."),
           ("Z DDV.", "10,24 · 1,095 ≈ 11,21 € → 11,20 €."))),
       D("Stroški in kazalniki", "Amortizacija, poslovni izid, kazalniki.", """
- **stalni stroški**: najemnina, amortizacija, plače (osnovne); **spremenljivi**: živila, pijače, energija za pripravo,
- **amortizacija** (enakomerna): nabavna vrednost / doba koristnosti (npr. pečica 10 000 € / 5 let = 2000 € na leto),
- **bilanca stanja**: sredstva = obveznosti do virov; **izkaz poslovnega izida**: prihodki − odhodki,
- kazalniki: gospodarnost = prihodki/odhodki, donosnost = dobiček/prihodki, produktivnost = prihodki/zaposleni, zasedenost sedežev, povprečni račun.""",
         T("Gospodarnost restavracije", "Prihodki 240 000 €, odhodki 216 000 €. Gospodarnost in donosnost prihodkov?", "»gospodarnost«.", "kazalniki",
           ("Gospodarnost.", "240 000/216 000 = 1,11."),
           ("Dobiček.", "24 000 €."),
           ("Donosnost prihodkov.", "24 000/240 000 = 10 %.")))]),

    P(3, "gts_podjetnistvo", "Podjetništvo v gostinstvu in turizmu", "Poslovna ideja, poslovni načrt, oblike podjetij, ustanovitev, kategorizacija, trženje turističnega proizvoda.",
      "Kako odpreti gostinski ali turistični obrat in ga tržiti.",
      ["pripravi osnovo poslovnega načrta za gostinski obrat,", "pozna pravnoorganizacijske oblike in pogoje za opravljanje gostinske dejavnosti,", "pozna kategorizacijo nastanitev in trženje turističnega proizvoda."],
      "2. del pole in ustni izpit.",
      ["Pozabiš na minimalne tehnične pogoje in HACCP.", "Kategorizacijo zamenjaš z oceno gostov na spletu.", "Turistični proizvod omejiš na nočitev."],
      [D("Ustanovitev gostinskega obrata", "Pogoji in oblike.", """
- oblika: s.p., d.o.o., dopolnilna dejavnost na kmetiji (turistična kmetija),
- pogoji: registracija dejavnosti, **minimalni tehnični pogoji**, odgovorna oseba z ustrezno izobrazbo, HACCP, obratovalni čas, registracija obrata pri inšpekciji (UVHVVR),
- vrste obratov: restavracija, gostilna, kavarna, okrepčevalnica, bar, hotel, penzion, kamp, apartmaji,
- **kategorizacija** nastanitev z zvezdicami (hoteli 1–5) ali jabolki (turistične kmetije).""",
         T("Pogoji za odprtje", "Kaj potrebuješ, da odpreš kavarno kot s.p.?", "»pogoji«, »registracija«.", "ustanovitev",
           ("Registracija.", "Vpis s.p. prek SPOT, dejavnost strežbe pijač."),
           ("Prostor.", "Minimalni tehnični pogoji, uporabno dovoljenje."),
           ("Higiena in obratovanje.", "HACCP načrt, registracija pri UVHVVR, obratovalni čas, davčna blagajna."))),
       D("Turistični proizvod in trženje", "Ponudba, trženjski splet, digitalni kanali.", """
**Turistični proizvod** je paket: prevoz, nastanitev, prehrana, doživetja, informacije. Lastnosti storitev: neotipljivost, sočasnost proizvodnje in porabe, minljivost (prazna soba danes ne bo prodana jutri), heterogenost.

Trženje: 4P (+ ljudje, proces, fizični dokazi), sezonske cene, paketi, spletne platforme, družbena omrežja, ocene gostov, Slovenska turistična organizacija (I feel Slovenia), zelena shema slovenskega turizma.""",
         T("Sestavi paket", "Sestavi vikend paket za par v Posočju.", "»turistični paket«.", "turistični proizvod",
           ("Nastanitev in prehrana.", "2 noči s polpenzionom, večerja s soško postrvjo."),
           ("Doživetja.", "Rafting na Soči, ogled Kobariškega muzeja."),
           ("Cena in trženje.", "Cena na osebo, objava na spletu in družbenih omrežjih.")))]),

    P(4, "gts_kulinaricna_dediscina", "Slovenska kulinarična dediščina in vina", "Gastronomske regije, tradicionalne jedi, zaščiteni kmetijski pridelki, vinorodne dežele, sorte.",
      "Slovenska kulinarika in vina so jedro gastronomskega turizma.",
      ["pozna gastronomske regije in značilne jedi,", "pozna sheme kakovosti (ZOP, ZGO, ZTP) in primere zaščitenih živil,", "pozna vinorodne dežele, okoliše in značilne sorte vina."],
      "1. in 2. del pole, ustni izpit.",
      ["Teran pripišeš Podravju (Kras).", "Zamenjaš oznake ZOP in ZGO.", "Prekmursko gibanico uvrstiš na Gorenjsko."],
      [D("Gastronomske regije in jedi", "Značilne jedi.", """
| Regija | Značilne jedi |
| Gorenjska | kranjska klobasa, ajdovi žganci, sir trnič |
| Prekmurje | prekmurska gibanica, bograč, dödöli |
| Primorska, Kras | kraški pršut, jota, frika, mineštra, ribe |
| Štajerska | štajerska kisla juha, bučno olje, gibanica |
| Dolenjska | matevž, cviček, potica |
| Notranjska | jota, divjačina |
| Koroška | koroški krapi |

**Zaščitene oznake EU**: ZOP (zaščitena označba porekla: vse faze na območju – npr. ekstra deviško oljčno olje Slovenske Istre, kraški med, piranska sol), ZGO (zaščitena geografska označba – npr. kranjska klobasa, štajersko prekmursko bučno olje, kraški pršut), ZTP (zajamčena tradicionalna posebnost – npr. prekmurska gibanica, idrijski žlikrofi).""",
         T("Predstavi zaščiteno živilo", "Predstavi kranjsko klobaso gostom iz tujine.", "»predstavi«, »zaščiteno«.", "dediščina; ZGO",
           ("Poreklo.", "Gorenjska, znana od 19. stoletja."),
           ("Sestava in priprava.", "Svinjina, slanina, sol, poper, česen; dimljena, kuhana pod vreliščem."),
           ("Zaščita in postrežba.", "ZGO EU; s kislim zeljem, gorčico, hrenom in kruhom."))),
       D("Vinorodne dežele", "Primorska, Podravje, Posavje.", """
| Dežela | Okoliši | Značilna vina |
| Primorska | Goriška brda, Vipavska dolina, Kras, Slovenska Istra | rebula, malvazija, teran PTP, zelen, pinela, refošk, merlot |
| Podravje | Štajerska Slovenija, Prekmurje | laški rizling, šipon, sauvignon, renski rizling, traminec, ledeno in predikatna vina |
| Posavje | Dolenjska, Bizeljsko-Sremič, Bela krajina | cviček PTP, metliška črnina PTP, modra frankinja |

Kakovostne stopnje: deželno vino PGO, kakovostno vino ZGP, vrhunsko vino ZGP, predikati (pozna trgatev, izbor, jagodni izbor, suhi jagodni izbor, ledeno vino). Posebna tradicionalna poimenovanja (PTP): teran, cviček, metliška črnina, belokranjec.""",
         T("Umesti vino", "Iz katere dežele je cviček in kaj je zanj značilno?", "»vinorodna dežela«.", "vino",
           ("Dežela in okoliš.", "Posavje, Dolenjska."),
           ("Sestava.", "Zvrst rdečih in belih sort (žametovka, modra frankinja, kraljevina …)."),
           ("Lastnosti.", "Svetlo rdeče, nizek alkohol, prijetna kislina; PTP.")))]),

    P(4, "gts_dediscina_turizem", "Kulturna in naravna dediščina v turizmu", "Kulturna dediščina, UNESCO, muzeji, prireditve, naravna dediščina, interpretacija dediščine, trajnostni turizem.",
      "Dediščina je pomemben motiv za obisk in dodana vrednost turistične ponudbe.",
      ["loči materialno in nesnovno kulturno dediščino ter naravno dediščino,", "pozna slovenske znamenitosti, UNESCO dediščino in prireditve,", "zna vključiti dediščino v turistični program in razloži trajnostni turizem."],
      "2. del pole in ustni izpit.",
      ["Škocjanske jame uvrstiš na seznam nesnovne dediščine (so naravna dediščina UNESCO).", "Dediščino samo naštevaš brez doživetja.", "Ne upoštevaš nosilne zmogljivosti destinacije."],
      [D("Dediščina Slovenije", "Kulturna, nesnovna, naravna.", """
| Vrsta | Primeri |
| UNESCO svetovna dediščina | Škocjanske jame, Idrija (živo srebro), kolišča na Ljubljanskem barju, Plečnikova Ljubljana, bukovi gozdovi |
| nesnovna UNESCO | škofjeloški pasijon, obhodi kurentov, klekljanje čipk, suhozidna gradnja, čebelarstvo (svetovni dan čebel) |
| naravna | Triglavski narodni park, Postojnska jama, Soča, Cerkniško jezero, Sečoveljske soline |
| muzeji in gradovi | Kobariški muzej, Predjamski grad, Blejski grad |
| prireditve | Kurentovanje, Lent, Kravji bal |""",
         T("Predstavi znamenitost", "Predstavi kurentovanje skupini turistov.", "»predstavi«, »običaj«.", "nesnovna dediščina",
           ("Kje in kdaj.", "Ptuj in okolica, pustni čas."),
           ("Pomen.", "Kurent preganja zimo in prinaša pomlad."),
           ("Doživetje.", "Ogled povorke, izdelava maske, degustacija krofov.")))
       , D("Dediščina v turističnem programu", "Interpretacija in trajnost.", """
**Interpretacija dediščine**: zgodba namesto suhih podatkov, vključevanje vseh čutil, aktivno sodelovanje (delavnice), lokalni vodniki.

**Trajnostni turizem**: varuje okolje in kulturo, koristi lokalni skupnosti, razporeja obiske čez leto in prostor (nosilna zmogljivost), spodbuja lokalno hrano in javni prevoz. Zelena shema slovenskega turizma (znak Slovenia Green).""",
         T("Trajnostni program", "Predlagaj trajnosten enodnevni izlet na Cerkniško jezero.", "»trajnostno«, »program«.", "trajnostni turizem",
           ("Prevoz.", "Vlak do Rakeka, kolesa."),
           ("Doživetje.", "Vodeni ogled presihajočega jezera, muzej Jezerski hram."),
           ("Lokalno.", "Kosilo na turistični kmetiji, nakup lokalnih izdelkov.")))]),
]
