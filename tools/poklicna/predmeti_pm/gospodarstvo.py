# Gospodarstvo kot drugi predmet poklicne mature (ekonomski tehnik), po predmetnem izpitnem
# katalogu: 1. del pisnega izpita 35 točk, 2. del 35 točk, ustni izpit 30 točk (vprašanja 5, 10, 15).
from predmeti_pm import P, D, T

PREDMET = dict(
    ime="Gospodarstvo",
    rod="gospodarstva",
    osnova="ekonomija",
    opis="Gospodarstvo kot drugi predmet poklicne mature za ekonomske tehnike: ustanavljanje podjetij, vodenje in organizacija, poslovanje (pogodbe, plačilni promet, nabava, prodaja), trženje, kazalniki uspešnosti, gospodarske dejavnosti, tržno gospodarstvo in mednarodno okolje.",
    kartica="Drugi predmet za ekonomske tehnike: podjetje, vodenje, poslovanje, trženje, kazalniki in gospodarstvo v EU.",
    sklopi={
        1: ("Podjetje in podjetništvo", "Ustanavljanje, pravnoorganizacijske oblike, vodenje in organizacija."),
        2: ("Poslovanje podjetja", "Pogodbe, plačilni promet, nabava, prodaja, trženje in uspešnost."),
        3: ("Gospodarstvo in okolje", "Gospodarske dejavnosti, tržno gospodarstvo, EU in trajnostni razvoj."),
    },
    meta=[("1", "Izpitna pola"), ("35 + 35", "Točk pisno"), ("30", "Točk ustno"), ("2.", "Predmet PM")],
    izpit=[
        "Gospodarstvo je <strong>drugi predmet</strong> poklicne mature v programu <strong>ekonomski tehnik</strong>. Izpit ima pisni (70 točk) in ustni del (30 točk).",
        "Pisna pola ima <strong>1. del</strong> (35 točk) s krajšimi nalogami in <strong>2. del</strong> (35 točk) s strukturiranimi nalogami ob poslovnem primeru: izračuni (kalkulacije, kazalniki), izpolnjevanje listin, utemeljitve. Dovoljeno je žepno računalo.",
        "<strong>Ustni izpit</strong>: izpitni listek s tremi vprašanji, vrednimi 5, 10 in 15 točk.",
    ],
    pole_opis="Vadbene pole v zgradbi poklicne mature: 1. del (35 točk) in 2. del s strukturiranimi nalogami ob poslovnem primeru (35 točk).",
    katalog=("Predmetni izpitni katalog za poklicno maturo, gospodarstvo", "https://www.ric.si/poklicna-matura/predmeti/drugi-predmet/"),
    dodatek=" Dovoljeno je žepno računalo.",
)

POGLAVJA = [
    P(1, "gos_ustanavljanje", "Ustanavljanje podjetja", "Podjetnik, poslovna ideja, poslovni načrt, s.p., d.o.o., d.d., d.n.o., k.d., postopek ustanovitve.",
      "Od poslovne ideje do registriranega podjetja.",
      ["pozna lastnosti podjetnika in vire poslovnih idej,", "pozna vsebino poslovnega načrta,", "primerja pravnoorganizacijske oblike in opiše postopek ustanovitve (SPOT, AJPES)."],
      "1. in 2. del pole, ustni izpit.",
      ["S.p. pripišeš omejeno odgovornost (odgovarja z vsem premoženjem).", "Za d.o.o. navedeš napačen najnižji osnovni kapital (7500 €).", "Poslovni načrt brez finančnega dela."],
      [D("Podjetnik in poslovni načrt", "Ideja, priložnost, načrt.", """
**Podjetnik** prevzema tveganje, je inovativen, samostojen, vztrajen. Viri idej: hobiji, težave kupcev, tujina, nove tehnologije.

## Poslovni načrt

- povzetek, predstavitev podjetja in ponudbe,
- analiza trga, kupcev in konkurence (SWOT),
- trženjski načrt (4P),
- načrt proizvodnje ali storitev, kadrov, organizacije,
- **finančni načrt**: investicije, viri financiranja, načrtovani prihodki, stroški, izid, denarni tok, prelomna točka.""",
         T("SWOT analiza", "Mlada frizerka odpira salon. Naredi SWOT.", "»SWOT«, »prednosti«, »priložnosti«.", "SWOT",
           ("Notranje prednosti in slabosti.", "S: znanje, nove ideje; W: malo kapitala, brez stalnih strank."),
           ("Zunanje priložnosti.", "O: novo naselje, spletno naročanje."),
           ("Zunanje nevarnosti.", "T: konkurenca, rast najemnin."))),
       D("Pravnoorganizacijske oblike", "Samostojni podjetnik in družbe.", """
| Oblika | Ustanovitelji | Kapital | Odgovornost |
| s.p. | ena fizična oseba | ni predpisan | z vsem premoženjem |
| d.o.o. | 1 ali več | najmanj 7500 € | z vložkom (omejeno) |
| d.d. | 1 ali več | najmanj 25 000 €, delnice | omejeno |
| d.n.o. | vsaj 2 | ni predpisan | neomejeno, solidarno |
| k.d. | komplementar in komanditist | | komplementar neomejeno, komanditist z vložkom |

Postopek: izbira imena in dejavnosti (SKD), akt o ustanovitvi, vplačilo kapitala, vpis v **sodni/poslovni register (AJPES)** prek točke **SPOT**, davčna številka, odprtje računa.""",
         T("Izberi obliko", "Dva prijatelja z 10 000 € želita omejiti tveganje. Katera oblika?", "»izberi obliko«.", "d.o.o.",
           ("Pogoji.", "Dva ustanovitelja, omejena odgovornost."),
           ("Kapital.", "10 000 € ≥ 7500 €."),
           ("Izbira.", "d.o.o.; vsak vplača vsaj 50 € osnovnega vložka.")))]),

    P(1, "gos_vodenje_organizacija", "Vodenje in organizacija", "Management, funkcije vodenja, stili vodenja, motivacija, organizacijska struktura, kadri.",
      "Kako podjetje deluje kot celota in kako ga vodimo.",
      ["pozna funkcije managementa (planiranje, organiziranje, vodenje, kontrola),", "primerja stile vodenja in teorije motivacije,", "nariše in razloži organizacijske strukture ter kadrovsko funkcijo."],
      "1. del pole in ustni izpit.",
      ["Vodenje zamenjaš z upravljanjem (lastniki).", "Maslowove potrebe razvrstiš napačno.", "Funkcijska in divizijska struktura zamenjani."],
      [D("Management in vodenje", "Funkcije, stili, motivacija.", """
**Upravljanje** izvajajo lastniki (skupščina), **vodenje** managerji. Funkcije managementa: **planiranje** (cilji, strategija), **organiziranje**, **vodenje ljudi**, **kontrola**.

| Stil vodenja | Lastnost |
| avtokratski | vodja odloča sam, hitro, manj motivacije |
| demokratični | sodelovanje zaposlenih |
| laissez-faire | svoboda, malo usmerjanja |

**Maslowova piramida**: fiziološke potrebe → varnost → pripadnost → spoštovanje → samouresničitev. **Herzberg**: higieniki (plača, pogoji) preprečijo nezadovoljstvo, motivatorji (priznanje, odgovornost) motivirajo.""",
         T("Izberi motivacijo", "Zaposleni so dobro plačani, a nemotivirani. Kaj predlagaš?", "»motivacija«.", "Herzberg",
           ("Teorija.", "Herzberg: plača je higienik."),
           ("Motivatorji.", "Priznanje, odgovornost, napredovanje, zanimivo delo."),
           ("Ukrep.", "Pohvale, projekti, izobraževanje."))),
       D("Organizacija in kadri", "Strukture, kadrovska funkcija.", """
| Struktura | Opis | Primer |
| linijska | en nadrejeni, jasni ukazi | majhno podjetje |
| funkcijska | po funkcijah (nabava, prodaja, finance) | srednje podjetje |
| divizijska | po izdelkih ali trgih | velik koncern |
| matrična | funkcije + projekti | razvojna podjetja |

**Kadrovska funkcija**: načrtovanje, pridobivanje (razpis, izbira), uvajanje, izobraževanje, ocenjevanje, nagrajevanje. Pogodba o zaposlitvi (določen/nedoločen čas), plača: bruto, prispevki, dohodnina, neto.""",
         T("Nariši strukturo", "Podjetje ima direktorja, oddelke nabave, proizvodnje, prodaje in financ. Katera struktura?", "»organizacijska struktura«.", "funkcijska struktura",
           ("Delitev.", "Po poslovnih funkcijah."),
           ("Struktura.", "Funkcijska."),
           ("Shema.", "Direktor na vrhu, pod njim štirje vodje oddelkov.")))]),

    P(2, "gos_pogodbe_placila", "Prodajna pogodba in plačilni promet", "Sklenitev pogodbe, povpraševanje, ponudba, naročilo, kršitve, plačilni instrumenti, DDV na računu.",
      "Poslovanje med podjetji poteka s pogodbami in listinami.",
      ["opiše sklepanje prodajne pogodbe in poslovne listine,", "pozna kršitve pogodbe (zamuda, napake) in reklamacije,", "pozna plačilne instrumente in izračuna znesek računa z rabatom, skontom in DDV."],
      "2. del pole (listine, izračun računa).",
      ["Skonto odšteješ pred rabatom.", "DDV računaš od zneska pred popustom.", "Povpraševanje zamenjaš s ponudbo (ponudba zavezuje)."],
      [D("Prodajna pogodba", "Od povpraševanja do dobave.", """
Potek: **povpraševanje** (ne zavezuje) → **ponudba** (zavezuje ponudnika v roku) → **naročilo** (sprejem ponudbe) → **potrditev** → dobava z **dobavnico** → **račun** → plačilo.

Bistvene sestavine: predmet, količina, cena, plačilni in dobavni pogoji (pariteta, npr. EXW, DAP), rok. **Kršitve**: zamuda z dobavo ali plačilom, stvarne napake (reklamacija v zakonskem roku), pravne napake. Zavarovanje plačila: avans, menica, bančna garancija.""",
         T("Pravilno zaporedje listin", "Razvrsti: račun, ponudba, naročilo, dobavnica, povpraševanje.", "»zaporedje«, »listine«.", "listine",
           ("Pobuda kupca.", "Povpraševanje."),
           ("Zaveza in sprejem.", "Ponudba → naročilo."),
           ("Izvedba.", "Dobavnica → račun."))),
       D("Račun in plačila", "Rabat, skonto, DDV, plačilni instrumenti.", """
> **Vrstni red:** vrednost (cena × količina) − **rabat** = osnova za DDV; + **DDV** (22 % ali 9,5 %) = znesek za plačilo; ob plačilu v roku **skonto** (popust za hitro plačilo).

Plačilni instrumenti: gotovina, nakazilo (UPN QR), kartice (debetne, kreditne), trajnik, direktna obremenitev (SEPA), e-račun, mobilna plačila.""",
         T("Izračunaj račun", "100 kosov po 12 €, rabat 10 %, DDV 22 %, skonto 2 % ob plačilu v 8 dneh. Znesek ob plačilu v 5 dneh?", "»znesek za plačilo«, »rabat«, »skonto«.", "račun; DDV",
           ("Vrednost in rabat.", "1200 − 120 = 1080 €."),
           ("DDV.", "1080 · 1,22 = 1317,60 €."),
           ("Skonto.", "1317,60 · 0,98 = 1291,25 €.")))]),

    P(2, "gos_nabava_prodaja", "Nabava, zaloge in prodaja", "Nabavni proces, optimalno naročilo, zaloge, kalkulacija prodajne cene, prodajne poti.",
      "Nabava in prodaja povezujeta podjetje s trgom.",
      ["opiše nabavni proces in izbiro dobavitelja,", "izračuna optimalno količino naročila in pozna vodenje zalog,", "izračuna prodajno ceno s kalkulacijo in pozna prodajne poti."],
      "2. del pole (kalkulacija) in ustni izpit.",
      ["Maržo računaš od prodajne namesto od nabavne cene (ali obratno, glej navodilo).", "Odvisne stroške nabave izpustiš iz nabavne cene.", "Zaloge vrednotiš brez metode (FIFO, povprečne cene)."],
      [D("Nabava in zaloge", "Nabavni proces, optimalno naročilo.", """
Nabavni proces: ugotovitev potreb → raziskava trga → izbira dobavitelja (cena, kakovost, rok, zanesljivost) → naročilo → prevzem → kontrola računa → plačilo.

> **Optimalna količina naročila** (Wilson): Q = √(2 · L · S_n / S_z), L = letna poraba, S_n = stroški enega naročila, S_z = stroški skladiščenja na enoto.

Zaloge: minimalna (varnostna), maksimalna, naročilna točka. Vrednotenje porabe: FIFO, drseče povprečne cene.""",
         T("Optimalno naročilo", "Letna poraba 4000 kosov, stroški naročila 50 €, skladiščenje 1 € na kos letno. Optimalna količina?", "»optimalna količina«.", "Wilson",
           ("Formula.", "Q = √(2 · 4000 · 50 / 1)."),
           ("Izračun.", "Q = √400 000 ≈ 632 kosov."),
           ("Število naročil.", "4000/632 ≈ 6 naročil na leto."))),
       D("Kalkulacija prodajne cene", "Nabavna cena, marža, DDV.", """
> **Nabavna vrednost** = fakturna vrednost − popusti + odvisni stroški (prevoz, carina). **Prodajna cena brez DDV** = nabavna cena + marža. **Maloprodajna cena** = prodajna cena + DDV.

Pri proizvodnji: **lastna cena** = neposredni material + neposredno delo + splošni stroški; prodajna cena = lastna cena + dobiček.

Prodajne poti: neposredna (proizvajalec → kupec, splet), posredna (prek trgovine na debelo in drobno).""",
         T("Maloprodajna cena", "Nabavna cena 40 €, marža 25 %, DDV 22 %. Maloprodajna cena?", "»kalkulacija«, »marža«.", "kalkulacija; marža",
           ("Marža.", "40 · 0,25 = 10 €."),
           ("Prodajna cena brez DDV.", "50 €."),
           ("Z DDV.", "50 · 1,22 = 61 €.")))]),

    P(2, "gos_trzenje", "Trženje", "Raziskava trga, segmentacija, trženjski splet 4P, izdelek, cena, tržne poti, promocija, digitalno trženje.",
      "Trženje zagotovi, da podjetje ponudi, kar kupci želijo, in o tem obvesti trg.",
      ["opiše raziskavo trga in segmentacijo,", "uporabi trženjski splet (izdelek, cena, tržne poti, tržno komuniciranje),", "pozna življenjski cikel izdelka in orodja digitalnega trženja."],
      "1. in 2. del pole, ustni izpit.",
      ["Oglaševanje enačiš s trženjem.", "Življenjski cikel brez faze zrelosti in upada.", "Ciljni segment ni opredeljen."],
      [D("Trg in segmentacija", "Raziskava, ciljni trg.", """
**Raziskava trga**: primarni podatki (anketa, intervju, opazovanje) in sekundarni (statistika, poročila). **Segmentacija**: delitev trga po geografskih, demografskih, psiholoških in vedenjskih merilih → izbira **ciljnega segmenta** → **pozicioniranje**.

**Življenjski cikel izdelka**: uvajanje (visoki stroški promocije), rast, zrelost (največja prodaja, konkurenca), upad.""",
         T("Določi ciljni segment", "Nova energijska ploščica z beljakovinami. Določi ciljni segment.", "»ciljni trg«, »segment«.", "segmentacija",
           ("Demografsko.", "18–35 let."),
           ("Vedenjsko.", "Športniki, rekreativci."),
           ("Pozicioniranje.", "Zdrav prigrizek po vadbi."))),
       D("Trženjski splet 4P", "Izdelek, cena, tržne poti, promocija.", """
| P | Odločitve |
| izdelek (product) | kakovost, blagovna znamka, embalaža, storitve |
| cena (price) | stroškovna, konkurenčna, psihološka (9,99), posnemanje smetane, prodorna |
| tržne poti (place) | neposredna, posredna, spletna prodaja, logistika |
| tržno komuniciranje (promotion) | oglaševanje, pospeševanje prodaje, odnosi z javnostmi, osebna prodaja, neposredno trženje |

**Digitalno trženje**: spletna stran, SEO, družbena omrežja, vplivneži, e-pošta, plačljivi oglasi; merjenje (klikanost, konverzija).""",
         T("Strategija cene", "Novi pametni telefon vrhunske znamke. Katera cenovna strategija?", "»cena«, »strategija«.", "cena",
           ("Izdelek.", "Inovativen, prestižen."),
           ("Strategija.", "Posnemanje smetane: visoka začetna cena."),
           ("Kasneje.", "Postopno nižanje za širši trg.")))]),

    P(2, "gos_uspesnost", "Uspešnost poslovanja", "Prihodki, stroški, poslovni izid, bilanca stanja, kazalniki gospodarnosti, donosnosti, produktivnosti, prelomna točka.",
      "S kazalniki merimo, ali podjetje posluje uspešno.",
      ["izračuna poslovni izid iz prihodkov in odhodkov,", "pozna sestavine bilance stanja in izkaza poslovnega izida,", "izračuna in razloži kazalnike (gospodarnost, donosnost, produktivnost) in prelomno točko."],
      "2. del pole (izračuni) in ustni izpit.",
      ["Gospodarnost izraziš v % namesto kot koeficient (ali obratno, glej navodilo).", "Donosnost kapitala računaš s prihodki namesto z dobičkom.", "Pri prelomni točki zamenjaš stalne in spremenljive stroške."],
      [D("Kazalniki", "Gospodarnost, donosnost, produktivnost.", """
| Kazalnik | Formula | Pomen |
| gospodarnost | prihodki / odhodki | > 1 pomeni dobiček |
| donosnost kapitala (ROE) | čisti dobiček / kapital · 100 % | koliko zasluži kapital |
| donosnost prihodkov | dobiček / prihodki · 100 % | dobiček na 1 € prihodka |
| produktivnost | količina / število zaposlenih (ali ur) | učinkovitost dela |

**Bilanca stanja**: sredstva (dolgoročna, kratkoročna) = obveznosti do virov (kapital, dolgovi). **Izkaz poslovnega izida**: prihodki − odhodki = dobiček (izguba); davek od dohodka pravnih oseb 22 %.""",
         T("Izračunaj kazalnike", "Prihodki 500 000 €, odhodki 450 000 €, kapital 200 000 €, davek 22 %. Gospodarnost in ROE?", "»gospodarnost«, »donosnost«.", "kazalniki",
           ("Gospodarnost.", "500 000 / 450 000 = 1,11."),
           ("Čisti dobiček.", "50 000 · 0,78 = 39 000 €."),
           ("ROE.", "39 000 / 200 000 = 19,5 %."))),
       D("Prelomna točka", "Stalni in spremenljivi stroški.", """
**Stalni stroški** (najemnina, amortizacija) se ne spreminjajo s količino; **spremenljivi** (material) rastejo s količino.

> **Prelomna točka:** Q = stalni stroški / (cena − spremenljivi stroški na enoto). Pri tej količini je dobiček 0.

**Amortizacija** (enakomerna): letni znesek = nabavna vrednost / doba koristnosti.""",
         T("Prelomna točka", "Stalni stroški 30 000 €, cena 50 €, spremenljivi stroški 30 € na kos. Prelomna količina?", "»prelomna točka«.", "prelomna točka",
           ("Prispevek na enoto.", "50 − 30 = 20 €."),
           ("Količina.", "30 000 / 20 = 1500 kosov."),
           ("Razlaga.", "Od 1501. kosa naprej dobiček.")))]),

    P(3, "gos_dejavnosti_trg", "Gospodarske dejavnosti in tržno gospodarstvo", "Sektorji, potrebe in dobrine, ponudba in povpraševanje, cena, konkurenca, vloga države, BDP, inflacija, brezposelnost.",
      "Podjetje deluje v gospodarstvu, ki ga oblikujejo trg in država.",
      ["razvrsti dejavnosti v primarni, sekundarni, terciarni in kvartarni sektor,", "razloži ponudbo, povpraševanje in ravnotežno ceno ter oblike trga,", "pozna makroekonomske kazalnike (BDP, inflacija, brezposelnost) in vlogo države."],
      "1. del pole in ustni izpit.",
      ["Povpraševanje in količino povpraševanja zamenjaš (premik krivulje proti premik po krivulji).", "Inflacijo zamenjaš z rastjo BDP.", "Turizem uvrstiš v sekundarni sektor."],
      [D("Trg in cena", "Ponudba, povpraševanje, konkurenca.", """
**Povpraševanje** pada z rastjo cene, **ponudba** raste. Kjer se krivulji sekata, je **ravnotežna cena**. Presežek ponudbe → cena pade; presežek povpraševanja → cena raste.

| Oblika trga | Ponudniki | Primer |
| popolna konkurenca | veliko, enaki izdelki | tržnica sadja |
| monopolistična konkurenca | veliko, različni izdelki | frizerji, restavracije |
| oligopol | nekaj velikih | mobilni operaterji |
| monopol | en | omrežje elektrike |

Sektorji: primarni (kmetijstvo, rudarstvo), sekundarni (industrija, gradbeništvo), terciarni (storitve, trgovina, turizem), kvartarni (znanje, IKT, raziskave).""",
         T("Premik ravnovesja", "Slaba letina jabolk. Kaj se zgodi s ceno?", "»ponudba«, »cena«.", "ponudba; povpraševanje",
           ("Kaj se spremeni.", "Ponudba se zmanjša (krivulja levo)."),
           ("Posledica.", "Pri stari ceni presežek povpraševanja."),
           ("Nova ravnovesna točka.", "Višja cena, manjša količina."))),
       D("Makroekonomija in država", "BDP, inflacija, brezposelnost, proračun.", """
- **BDP**: vrednost vseh končnih izdelkov in storitev v državi v letu; BDP na prebivalca za primerjave,
- **inflacija**: rast splošne ravni cen (indeks cen življenjskih potrebščin); hiperinflacija, deflacija,
- **brezposelnost**: stopnja = brezposelni / aktivno prebivalstvo,
- **država**: proračun (davki: DDV, dohodnina, davek od dobička; izdatki), denarna politika (ECB, obrestne mere), socialna varnost, zakonodaja.""",
         T("Stopnja brezposelnosti", "Aktivnih je 1 000 000, brezposelnih 50 000. Stopnja?", "»stopnja brezposelnosti«.", "brezposelnost",
           ("Formula.", "brezposelni / aktivni."),
           ("Izračun.", "50 000 / 1 000 000 = 5 %."),
           ("Razlaga.", "Vsak 20. aktivni je brez dela.")))]),

    P(3, "gos_mednarodno_eu", "Mednarodno okolje, EU in trajnostni razvoj", "Mednarodna menjava, plačilna bilanca, devizni tečaj, EU in evro, globalizacija, trajnostni razvoj, družbena odgovornost.",
      "Slovenska podjetja poslujejo na skupnem evropskem in svetovnem trgu.",
      ["pozna razloge za mednarodno menjavo, izvoz, uvoz in plačilno bilanco,", "pozna institucije in svoboščine EU ter evro,", "razloži trajnostni razvoj in družbeno odgovornost podjetij."],
      "1. del pole in ustni izpit.",
      ["Uvoz in izvoz zamenjaš pri trgovinskem presežku.", "Evropski svet zamenjaš s Svetom Evrope.", "Trajnostni razvoj omejiš na ekologijo (tudi družbeni in ekonomski steber)."],
      [D("Mednarodna menjava in EU", "Izvoz, uvoz, skupni trg.", """
Razlogi za menjavo: različni naravni pogoji, specializacija, ekonomija obsega. **Trgovinska bilanca**: izvoz − uvoz blaga. **Devizni tečaj**: cena tuje valute; šibkejši evro olajša izvoz.

**EU**: 4 svoboščine notranjega trga – prost pretok blaga, storitev, kapitala in ljudi. Institucije: Evropski parlament, Svet EU, Evropska komisija, Sodišče EU, ECB. Evro v Sloveniji od 2007. Carinska unija: carine le na meji EU.""",
         T("Vpliv tečaja", "Evro oslabi proti dolarju. Kako to vpliva na slovenskega izvoznika v ZDA?", "»devizni tečaj«.", "tečaj; izvoz",
           ("Sprememba.", "Za 1 $ dobi več evrov."),
           ("Konkurenčnost.", "Izdelki so v $ cenejši."),
           ("Posledica.", "Izvoz se olajša, uvoz podraži.")))
       , D("Trajnostni razvoj", "Okolje, družba, gospodarstvo.", """
**Trajnostni razvoj** zadovolji potrebe sedanjih generacij, ne da bi ogrozil prihodnje: ekonomski, okoljski in družbeni steber. Cilji trajnostnega razvoja OZN (17 ciljev).

**Družbena odgovornost podjetij**: skrb za zaposlene, okolje (manj odpadkov, obnovljiva energija, krožno gospodarstvo), lokalno skupnost, poštenost do kupcev in dobaviteljev. Okoljski standardi (ISO 14001), znak EU Ecolabel.""",
         T("Ukrepi družbene odgovornosti", "Predlagaj tri ukrepe družbene odgovornosti za pekarno.", "»družbena odgovornost«.", "trajnost",
           ("Okolje.", "Ostanke kruha doniraš, embalaža iz papirja."),
           ("Zaposleni.", "Prilagodljiv delovni čas, izobraževanje."),
           ("Skupnost.", "Lokalne surovine, sponzorstvo šolskih prireditev.")))]),
]
