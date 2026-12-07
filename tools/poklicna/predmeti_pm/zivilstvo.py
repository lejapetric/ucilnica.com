# Živilstvo in prehrana kot drugi predmet poklicne mature (živilsko-prehranski tehnik), po predmetnem
# izpitnem katalogu: pisni izpit 40 % (izpitna pola 1: 15 točk nalog kratkih odgovorov; izpitna
# pola 2: 5 strukturiranih nalog po 5 točk), ustni izpit 60 %.
from predmeti_pm import P, D, T

PREDMET = dict(
    ime="Živilstvo in prehrana",
    rod="živilstva in prehrane",
    osnova="kemija",
    opis="Živilstvo in prehrana kot drugi predmet poklicne mature za živilsko-prehranske tehnike: predelava žit, pekarstvo, slaščičarstvo in testenine, predelava sadja in zelenjave, pivovarstvo, predelava mesa, mleka in jajc ter prehrana in dietetika.",
    kartica="Drugi predmet za živilsko-prehranske tehnike: žita in pekarstvo, sadje, pivo, meso, mleko in sir, prehrana in dietetika.",
    sklopi={
        1: ("Živila rastlinskega izvora", "Žita, pekarstvo, slaščičarstvo, testenine, sadje in zelenjava, pivovarstvo."),
        2: ("Živila živalskega izvora", "Meso in mesni izdelki, mleko in mlečni izdelki, jajca."),
        3: ("Prehrana in dietetika", "Hranilne snovi, energijske potrebe, prehranska priporočila, diete, varnost živil."),
    },
    meta=[("2", "Izpitni poli"), ("40 %", "Pisno"), ("60 %", "Ustno"), ("2.", "Predmet PM")],
    izpit=[
        "Živilstvo in prehrana je <strong>drugi predmet</strong> poklicne mature v programu <strong>živilsko-prehranski tehnik</strong>. Pisni izpit šteje <strong>40 %</strong>, ustni <strong>60 %</strong>.",
        "<strong>Izpitna pola 1</strong> (15 točk): naloge kratkih odgovorov iz vseh področij. <strong>Izpitna pola 2</strong> (25 točk): 5 strukturiranih nalog po 5 točk ob tehnološkem postopku ali jedilniku (sestava, izračun, kakovost, napake). Dovoljeno je žepno računalo.",
        "<strong>Ustni izpit</strong> (60 %): vprašanja iz tehnologij predelave živil rastlinskega in živalskega izvora ter prehrane, pogosto ob vzorcu izdelka ali shemi postopka.",
    ],
    pole_opis="Vadbene pole v zgradbi poklicne mature: izpitna pola 1 z nalogami kratkih odgovorov in izpitna pola 2 s petimi strukturiranimi nalogami.",
    katalog=("Predmetni izpitni katalog za poklicno maturo, živilstvo in prehrana", "https://www.ric.si/poklicna-matura/predmeti/drugi-predmet/"),
    dodatek=" Dovoljeno je žepno računalo.",
)

POGLAVJA = [
    P(1, "ziv_zita", "Žita, mlinarstvo in pekarstvo", "Zgradba žitnega zrna, mletje in tipi moke, testo, kvas in kislo testo, postopek peke kruha, napake kruha.",
      "Kruh je osnovni izdelek, na katerem se pokaže vsa tehnologija testa.",
      ["pozna zgradbo žitnega zrna in tipe moke,", "pozna vlogo sestavin testa in fermentacijo,", "pozna faze proizvodnje kruha in vzroke napak."],
      "obe poli in ustni izpit.",
      ["Tip moke razumeš kot delež beljakovin (je pepel v mg/100 g suhe snovi).", "Sol dodaš neposredno h kvasu.", "Prenizko temperaturo peči zamenjaš s premalo vzhajanja."],
      [D("Žitno zrno in moka", "Zgradba in tipi.", """
Zgradba zrna: **ovojnice in aleuronska plast** (vlaknine, minerali, vitamini B), **endosperm** (škrob, beljakovine – gluten), **kalček** (maščobe, vitamin E).

| Tip moke (pšenica) | Pomen |
| T-400, T-500 | bela moka, malo pepela |
| T-850 | polbela moka |
| T-1100 | črna moka |
| polnozrnata | celo zrno |

> Tip moke = vsebnost pepela v mg na 100 g suhe snovi moke (T-500 ≈ 0,5 % pepela).

**Gluten** nastane iz gliadina in glutenina ob vodi in gnetenju; daje testu raztegljivost in zadrži CO<sub>2</sub>.""",
         T("Pojasni tip moke", "Kaj pomeni oznaka T-850 in zakaj ima taka moka temnejšo barvo?", "»tip moke«.", "tip moke; pepel",
           ("Pomen.", "Okoli 850 mg pepela na 100 g suhe snovi."),
           ("Barva.", "Več delcev ovojnic in aleuronske plasti.")))
       , D("Proizvodnja kruha", "Faze in napake.", """
Faze: **priprava surovin** → **zamesitev** (moka, voda, kvas, sol) → **fermentacija** testa → **delitev, okroglo oblikovanje, vmesno vzhajanje** → **oblikovanje** → **končno vzhajanje** (30–35 °C, vlaga 75–85 %) → **peka** (200–250 °C, para) → **hlajenje**.

**Kvas** (<em>Saccharomyces cerevisiae</em>) fermentira sladkorje v CO<sub>2</sub> in etanol. **Kislo testo**: mlečnokislinske bakterije – za ržen kruh.

| Napaka | Vzrok |
| ploščat kruh | preveč vzhajan, šibka moka |
| razpokana skorja | premalo vzhajan, premalo pare |
| bleda skorja | prenizka temperatura, premalo sladkorja |
| lepljiva sredica | premalo pečen, moka iz porjavelega zrna |""",
         T("Ugotovi napako", "Hlebec je ploščat in razlezen. Kaj je šlo narobe?", "»napaka kruha«.", "napake kruha",
           ("Vzhajanje.", "Predolgo končno vzhajanje."),
           ("Moka.", "Šibek gluten."),
           ("Popravek.", "Krajše vzhajanje ali močnejša moka.")))]),

    P(1, "ziv_slascice", "Slaščičarstvo in testenine", "Vrste slaščičarskih tes (kvašeno, krhko, biskvitno, vlečeno, listnato, kuhano), kreme, testenine iz trde pšenice.",
      "Vsako testo ima svojo metodo rahljanja.",
      ["pozna vrste tes in način rahljanja,", "pozna razmerja sestavin osnovnih tes,", "pozna proizvodnjo testenin."],
      "obe poli in ustni izpit.",
      ["Krhko testo dolgo gneteš (postane žilavo).", "Listnato testo zamenjaš z vlečenim.", "Testenine iz mehke pšenice imaš za boljše."],
      [D("Slaščičarska testa", "Rahljanje.", """
| Testo | Rahljanje | Izdelek |
| kvašeno | biološko (kvas) | potica, krofi |
| krhko (1 : 2 : 3) | brez ali kemijsko | piškoti, tortni podi |
| biskvitno | mehansko (stepen zrak) | tortni biskvit, rulade |
| listnato | fizikalno (para med plastmi maščobe) | rogljički, kremšnite |
| vlečeno | brez rahljanja, raztegnjeno | štrudelj |
| kuhano | fizikalno (para) | ekleri, kroketi |

> Krhko testo 1 : 2 : 3 = sladkor : maščoba : moka.""",
         T("Izračunaj krhko testo", "Za krhko testo imaš 600 g moke. Koliko sladkorja in maščobe?", "»razmerje«.", "krhko testo; razmerje",
           ("Razmerje.", "1 : 2 : 3; 600 g = 3 deli, 1 del = 200 g."),
           ("Rezultat.", "200 g sladkorja, 400 g maščobe.")))
       , D("Testenine", "Surovine in postopek.", """
Surovina: **pšenični zdrob trde pšenice** (<em>Triticum durum</em>) – rumena barva, močan gluten, testenine ne razpadejo. Lahko z jajci (jajčne testenine).

Postopek: mešanje zdroba in vode (≈ 30 % vlage) → **ekstrudiranje** skozi matrice ali valjanje → rezanje → **sušenje** (do ≈ 12 % vlage) → hlajenje → pakiranje. Sveže testenine: pasterizacija, pakiranje v zaščitni atmosferi.""",
         T("Pojasni surovino", "Zakaj so testenine iz trde pšenice bolj obstojne pri kuhanju?", "»trda pšenica«.", "testenine; durum",
           ("Gluten.", "Močan in čvrst."),
           ("Sklep.", "Testenine ohranijo obliko in ne lepijo.")))]),

    P(1, "ziv_sadje", "Sadje, zelenjava in pijače", "Kemijska sestava, postopki konzerviranja (toplota, mraz, sušenje, kis, sladkor), sokovi in nektarji, marmelade in džemi.",
      "Konzerviranje podaljša obstojnost sezonskih živil.",
      ["pozna sestavo sadja in zelenjave ter vzroke kvarjenja,", "pozna fizikalne, kemijske in biološke metode konzerviranja,", "loči sok, nektar in sokovno pijačo ter džem, marmelado in žele."],
      "obe poli in ustni izpit.",
      ["Pasterizacijo zamenjaš s sterilizacijo.", "Nektar imaš za 100 % sok.", "Pri zelenjavi pred zamrzovanjem pozabiš blanširanje."],
      [D("Konzerviranje", "Metode.", """
| Metoda | Princip | Primer |
| pasterizacija | < 100 °C, uniči vegetativne oblike | sokovi, kompoti (kislo sadje) |
| sterilizacija | > 100 °C (121 °C), uniči spore | zelenjava v pločevinkah |
| blanširanje | kratko segrevanje, inaktivira encime | zelenjava pred zamrzovanjem |
| zamrzovanje | –18 °C in nižje | zelenjava, sadje |
| sušenje | zniža a<sub>w</sub> | suho sadje |
| kis, sladkor, sol | zniža pH ali a<sub>w</sub> | kumarice, džem |
| mlečnokislinsko vrenje | biološko | kislo zelje, repa |""",
         T("Izberi postopek", "Kako konzerviraš stročji fižol v kozarcih in zakaj?", "»postopek«.", "sterilizacija",
           ("Lastnost.", "Nizko kisla zelenjava (pH > 4,5) – nevarnost <em>Clostridium botulinum</em>."),
           ("Postopek.", "Sterilizacija pri 121 °C (ali dodatek kisa).")))
       , D("Sokovi in mazi", "Opredelitve.", """
- **sadni sok**: 100 % sadni del, brez dodanega sladkorja,
- **sok iz koncentrata**: rekonstituiran z vodo,
- **nektar**: 25–50 % sadnega dela (odvisno od sadja), dodana voda in sladkor,
- **sadna pijača**: manjši delež sadja.

**Džem**: kosi ali pire sadja, sladkor, pektin; **marmelada**: iz agrumov (po predpisih EU); **žele**: iz soka. Želiranje potrebuje **pektin, kislino (pH ≈ 3) in sladkor (≈ 60–65 %)**.""",
         T("Loči izdelka", "Na embalaži piše »sadni delež najmanj 50 %«. Je to sok ali nektar?", "»sok ali nektar«.", "nektar",
           ("Pravilo.", "Sok ima 100 % sadnega dela."),
           ("Sklep.", "Nektar.")))]),

    P(1, "ziv_pivo", "Pivovarstvo in fermentirane pijače", "Surovine za pivo, sladenje ječmena, drozganje, kuhanje s hmeljem, fermentacija, zorenje; vino in kis na kratko.",
      "Pivo je primer, kjer biokemija vodi vsak korak.",
      ["pozna surovine in postopek varjenja piva,", "pozna vlogo slada in hmelja,", "loči zgornje in spodnje vrenje."],
      "obe poli in ustni izpit.",
      ["Hmelj dodaš pred drozganjem.", "Ale zamenjaš z lagerjem.", "Slad imaš za surov ječmen."],
      [D("Postopek varjenja", "Od ječmena do piva.", """
1. **sladenje**: namakanje, kaljenje (nastanejo encimi amilaze), sušenje → slad,
2. **mletje** slada,
3. **drozganje**: slad + voda, postopno segrevanje (≈ 45–78 °C), škrob → sladkorji,
4. **cejenje** → pivina (sladica),
5. **kuhanje s hmeljem** (grenčica, aroma, obstojnost, beljakovine se izločijo),
6. hlajenje, **fermentacija** s kvasom,
7. **zorenje** (naknadno vrenje), filtracija, polnjenje, pasterizacija.

| Vrenje | Kvasovka | Temperatura | Primer |
| zgornje | <em>S. cerevisiae</em> | 15–25 °C | ale, pšenično pivo |
| spodnje | <em>S. pastorianus</em> | 6–12 °C | lager, pils |""",
         T("Pojasni vlogo", "Zakaj ječmen pred varjenjem sladimo?", "»sladenje«.", "slad; amilaze",
           ("Encimi.", "Med kaljenjem nastanejo amilaze."),
           ("Pomen.", "Pri drozganju razgradijo škrob v fermentabilne sladkorje.")))
       , D("Vino in kis", "Primerjava.", """
- **vino**: trgatev → pecljanje, drozganje → **maceracija** (rdeča vina) → stiskanje → alkoholna fermentacija (<em>S. cerevisiae</em>) → pretakanje → zorenje; SO<sub>2</sub> za zaščito,
- **kis**: ocetnokislinske bakterije (<em>Acetobacter</em>) oksidirajo etanol v ocetno kislino ob dostopu zraka.

> C<sub>6</sub>H<sub>12</sub>O<sub>6</sub> → 2 C<sub>2</sub>H<sub>5</sub>OH + 2 CO<sub>2</sub>""",
         T("Loči vrenje", "Odprta steklenica vina se po tednu skisa. Kaj se je zgodilo?", "»kis«.", "ocetnokislinsko vrenje",
           ("Mikroorganizmi.", "Ocetnokislinske bakterije ob zraku."),
           ("Sprememba.", "Etanol → ocetna kislina.")))]),

    P(2, "ziv_meso", "Meso in mesni izdelki", "Sestava mesa, posmrtne spremembe, PSE in DFD meso, klobase, razsoljevanje in prekajevanje, sušeni izdelki.",
      "Meso se po zakolu spreminja; od tega je odvisna kakovost izdelka.",
      ["pozna sestavo mesa in posmrtne spremembe,", "pozna napake mesa PSE in DFD,", "pozna postopke razsoljevanja, prekajevanja in proizvodnje klobas."],
      "obe poli in ustni izpit.",
      ["Meso predelaš takoj po zakolu, ko je v mrtvaški otrplosti.", "Nitritno sol zamenjaš z navadno.", "PSE meso imaš za primerno za sušenje šunke."],
      [D("Sestava in posmrtne spremembe", "Zorenje mesa.", """
Sestava: voda (≈ 70–75 %), beljakovine (≈ 20 %), maščobe, minerali, vitamini B, železo.

Posmrtne spremembe: **mrtvaška otrplost** (rigor mortis) → **zorenje** (encimi mehčajo meso, pH pade na ≈ 5,5) → **razkroj** (kvarjenje).

| Napaka | Opis | Vzrok |
| PSE (pale, soft, exudative) | bledo, mehko, izceja vodo | hiter padec pH, stres pred zakolom (prašiči) |
| DFD (dark, firm, dry) | temno, čvrsto, suho, slabša obstojnost | dolgotrajen stres, malo glikogena (govedo) |""",
         T("Prepoznaj napako", "Svinjsko meso je bledo, mehko in v posodi izceja tekočino. Kaj je to in zakaj?", "»napaka mesa«.", "PSE",
           ("Napaka.", "PSE meso."),
           ("Vzrok.", "Akutni stres pred zakolom, hiter padec pH."),
           ("Uporaba.", "Ni primerno za sušenje; za mešane izdelke.")))
       , D("Mesni izdelki", "Klobase, razsol, dim.", """
- **razsoljevanje**: nitritna sol (NaCl + NaNO<sub>2</sub>) – rdeča barva, aroma, zaščita pred <em>C. botulinum</em>,
- **prekajevanje**: hladno (do 25 °C, za trajne izdelke), toplo, vroče (60–90 °C); dim deluje antimikrobno in antioksidativno,
- **klobase**: **obarjene** (hrenovke – nadev, kuter, obarjanje pri 75–80 °C), **kuhane** (krvavice, jetrne), **surove** (svežje), **fermentirane trajne** (salame – zorenje, sušenje, zniža a<sub>w</sub>),
- **sušeni izdelki**: pršut (soljenje, sušenje, zorenje več kot 12 mesecev).""",
         T("Razvrsti izdelek", "Kranjska klobasa je izdelana iz grobo mletega mesa, nadevana, prekajena in obarjena. Kateri skupini pripada?", "»skupina klobas«.", "obarjene klobase",
           ("Toplotna obdelava.", "Obarjanje."),
           ("Sklep.", "Obarjena (prekajena) klobasa.")))]),

    P(2, "ziv_mleko", "Mleko, mlečni izdelki in jajca", "Sestava mleka, toplotna obdelava (pasterizacija, UHT), homogenizacija, fermentirani izdelki, sir, maslo; sestava in kakovost jajc.",
      "Mleko je zelo pokvarljivo, zato je obdelava ključna.",
      ["pozna sestavo mleka in postopke obdelave,", "pozna proizvodnjo jogurta, sira in masla,", "pozna zgradbo, kakovostne razrede in svežino jajc."],
      "obe poli in ustni izpit.",
      ["UHT zamenjaš s pasterizacijo.", "Sir dobiš z mlečnokislinskimi bakterijami brez sirila (velja le za kislinsko koagulacijo, npr. skuto).", "Jajce, ki v vodi plava, imaš za sveže."],
      [D("Mleko in obdelava", "Sestava in toplotni postopki.", """
Kravje mleko: voda ≈ 87 %, laktoza ≈ 4,7 %, maščoba ≈ 3,5–4 %, beljakovine ≈ 3,3 % (kazein ≈ 80 %, sirotkine beljakovine), minerali (kalcij).

| Postopek | Režim | Obstojnost |
| pasterizacija (HTST) | 72–75 °C, 15–20 s | nekaj dni v hladilniku |
| visoka pasterizacija | > 85 °C | do nekaj tednov (ESL) |
| UHT | 135–150 °C, 2–4 s, aseptično polnjenje | mesece pri sobni temperaturi |

**Homogenizacija**: razbitje maščobnih kroglic pod tlakom – smetana se ne izloči.""",
         T("Primerjaj mleko", "Zakaj je UHT mleko obstojno več mesecev, sveže pasterizirano pa nekaj dni?", "»obstojnost«.", "UHT; pasterizacija",
           ("UHT.", "Uniči tudi spore, aseptično polnjenje."),
           ("Pasterizacija.", "Uniči le patogene in večino vegetativnih oblik.")))
       , D("Izdelki in jajca", "Jogurt, sir, maslo, jajca.", """
- **jogurt**: mleko, toplotna obdelava, inokulacija (<em>Streptococcus thermophilus</em>, <em>Lactobacillus bulgaricus</em>), fermentacija 42–45 °C, hlajenje,
- **sir**: mleko → **sirilo** (koagulacija kazeina) → rezanje gruše → dogrevanje → stiskanje → soljenje → **zorenje**; sirotka je stranski proizvod,
- **maslo**: smetana → zorenje → pinjenje → pranje, gnetenje (≥ 80 % maščobe), pinjenec stranski proizvod,
- **jajca**: lupina, beljak, rumenjak, zračni mehurček (raste s starostjo); razreda **A** (sveža) in **B**; oznaka 0–3 način reje (0 ekološka, 1 prosta, 2 hlevska, 3 baterijska v obogatenih kletkah).""",
         T("Preveri svežino", "Jajce v vodi stoji pokonci, s topim koncem navzgor. Je sveže?", "»svežina jajca«.", "jajca; svežina",
           ("Zračni mehurček.", "Povečan."),
           ("Sklep.", "Ni več povsem sveže; uporabi takoj in termično obdelaj.")))]),

    P(3, "ziv_prehrana", "Prehrana in dietetika", "Hranilne snovi, energijska vrednost, priporočila zdrave prehrane, sestava jedilnika, diete, alergeni, HACCP.",
      "Živilski tehnik mora znati oceniti živilo in obrok tudi s prehranskega vidika.",
      ["pozna hranilne snovi in njihovo energijsko vrednost,", "sestavi uravnotežen obrok po priporočilih,", "pozna osnovne diete, alergene in načela HACCP."],
      "obe poli in ustni izpit.",
      ["Energijo iz maščob računaš s 4 kcal/g namesto 9.", "Pri celiakiji dovoliš pirino moko (vsebuje gluten).", "Kritično kontrolno točko zamenjaš s splošnim higienskim ukrepom."],
      [D("Hranilne snovi in energija", "Izračun energijske vrednosti.", """
| Hranilna snov | kJ/g | kcal/g |
| ogljikovi hidrati | 17 | 4 |
| beljakovine | 17 | 4 |
| maščobe | 37 | 9 |
| alkohol | 29 | 7 |

Priporočila: OH 50–55 %, maščobe 30 % (do 35 %), beljakovine 10–15 % energije; vlaknine ≥ 30 g/dan; **prehranski krožnik**: polovica zelenjava in sadje, četrtina škrobna živila, četrtina beljakovinska živila.

**Mikrohranila**: vitamini (topni v maščobah A, D, E, K; v vodi B, C) in minerali (Ca, Fe, I, Mg, Zn).""",
         T("Izračunaj energijo", "100 g izdelka vsebuje 60 g OH, 8 g beljakovin, 10 g maščob. Koliko kcal?", "»energijska vrednost«.", "energija; izračun",
           ("OH in beljakovine.", "(60 + 8) × 4 = 272 kcal."),
           ("Maščobe.", "10 × 9 = 90 kcal."),
           ("Skupaj.", "362 kcal na 100 g.")))
       , D("Diete in varnost živil", "Diete, alergeni, HACCP.", """
| Dieta | Bistvo |
| brezglutenska (celiakija) | brez pšenice, pire, ječmena, rži; dovoljeni riž, koruza, ajda, proso |
| sladkorna bolezen | redni obroki, živila z nizkim glikemičnim indeksom |
| brez laktoze | brezlaktozni izdelki, trdi siri |
| manj soli (hipertenzija) | < 5 g soli na dan |

Na embalaži mora biti označenih **14 alergenov** (žita z glutenom, mleko, jajca, ribe, raki, mehkužci, oreški, arašidi, soja, zelena, gorčica, sezam, volčji bob, SO<sub>2</sub>).

**HACCP**: analiza tveganj, določitev **kritičnih kontrolnih točk** (npr. temperatura pasterizacije), mejne vrednosti, spremljanje, korektivni ukrepi, preverjanje, dokumentacija.""",
         T("Določi KKT", "Pri proizvodnji pasteriziranega mleka katera faza je kritična kontrolna točka in zakaj?", "»KKT«.", "HACCP; KKT",
           ("Faza.", "Pasterizacija."),
           ("Mejna vrednost.", "72 °C, 15 s; spremljanje termografa."),
           ("Korektivni ukrep.", "Ob odstopanju preusmeritev mleka v ponovno pasterizacijo.")))]),
]
