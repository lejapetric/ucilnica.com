# Frizerstvo kot drugi predmet poklicne mature (tehnik frizer), po predmetnem izpitnem katalogu:
# 1. del pisnega izpita 25 točk, 2. del 45 točk, ustni izpit 30 točk.
from predmeti_pm import P, D, T

PREDMET = dict(
    ime="Frizerstvo",
    rod="frizerstva",
    osnova="kemija",
    opis="Frizerstvo kot drugi predmet poklicne mature: trihologija in analiza las, koža lasišča, frizerski preparati in nega, barvna teorija in barvanje, razbarvanje ter trajno preoblikovanje las.",
    kartica="Drugi predmet za frizerje: zgradba in analiza las, lasišče, preparati, barvanje in trajno preoblikovanje.",
    sklopi={
        1: ("Las in lasišče", "Trihologija, analiza las, koža in spremembe lasišča."),
        2: ("Preparati in nega", "Šamponi, balzami, profesionalna nega in oblikovalni izdelki."),
        3: ("Kemični postopki", "Barvna teorija, barvanje, razbarvanje in trajno preoblikovanje."),
    },
    meta=[("1", "Izpitna pola"), ("25 + 45", "Točk pisno"), ("30", "Točk ustno"), ("2.", "Predmet PM")],
    izpit=[
        "Frizerstvo je <strong>drugi predmet</strong> poklicne mature v programu <strong>frizer – tehnik</strong>. Izpit ima pisni (70 točk) in ustni del (30 točk).",
        "Pisna pola ima <strong>1. del</strong> (25 točk) s krajšimi nalogami in <strong>2. del</strong> (45 točk) s strukturiranimi nalogami ob primeru stranke: analiza, izbira preparata, izračun mešanice, postopek.",
        "<strong>Ustni izpit</strong>: tri vprašanja, pogosto ob primeru stranke, barvni karti ali preparatu.",
    ],
    pole_opis="Vadbene pole v zgradbi poklicne mature: 1. del (25 točk) in 2. del s strukturiranimi nalogami (45 točk).",
    katalog=("Predmetni izpitni katalog za poklicno maturo, frizerstvo", "https://www.ric.si/poklicna-matura/predmeti/drugi-predmet/"),
)

POGLAVJA = [
    P(1, "fri_trihologija", "Trihologija in analiza las", "Zgradba lasu in lasnega mešička, keratin in vezi, rast las, lastnosti, analiza las.",
      "Las je iz keratina; razumevanje njegove zgradbe pojasni vse kemične postopke.",
      ["opiše zgradbo lasu (povrhnjica, skorja, stržen) in lasnega mešička,", "pozna keratin in vezi (cistinske, vodikove, solne),", "pozna rastne faze in izvede analizo las (struktura, poroznost, elastičnost, gostota)."],
      "1. in 2. del pole, ustni izpit.",
      ["Pigment umestiš v povrhnjico (je v skorji).", "Vodikove vezi pripišeš trajni (pretrgajo se že z vodo).", "Poroznih las ne upoštevaš pri izbiri preparata."],
      [D("Zgradba lasu", "Kutikula, korteks, medula.", """
| Del | Zgradba | Pomen |
| povrhnjica (kutikula) | prekrivajoče se luskice | zaščita, sijaj; alkalni preparati jo odprejo |
| skorja (korteks) | keratinska vlakna, pigment (melanin) | elastičnost, barva, trdnost |
| stržen (medula) | sredica | ni vedno prisotna |

**Keratin** je beljakovina z veliko cisteina. Vezi: **disulfidne (cistinske)** – najmočnejše, spremenimo jih s trajno; **vodikove** – pretrga jih voda (fen frizura); **solne** – odvisne od pH.

Lasni mešiček, lasna čebulica s papilo (prehrana), lojnica, mišica dvigalka. **Rastne faze**: anagen (rast, 2–6 let), katagen (prehod), telogen (mirovanje, izpad).""",
         T("Pojasni postopek z vezmi", "Zakaj fen frizura po pranju izgine, trajna pa ne?", "»vezi«, »trajno«.", "keratin; vezi",
           ("Fen frizura.", "Spremeni le vodikove vezi."),
           ("Voda.", "Vodikove vezi se ob vlaženju vrnejo."),
           ("Trajna.", "Spremeni disulfidne vezi, ki jih voda ne pretrga."))),
       D("Analiza las", "Pred vsakim postopkom.", """
| Lastnost | Preverjanje | Pomen |
| debelina (struktura) | tanki, srednji, debeli | čas delovanja, moč preparata |
| poroznost | gladkost pri potegu, vpijanje | porozni hitreje vpijejo, neenakomerna barva |
| elastičnost | nateg mokrega lasu | poškodovani se trgajo |
| gostota | število las na cm² | količina preparata |
| naravna barva, delež sivih | barvna karta | izbira barve |
| predhodni postopki | anamneza | barvanje, razbarvanje, henna |

Test na trak (prameni) in test občutljivosti kože 48 ur pred barvanjem.""",
         T("Izvedi analizo", "Stranka želi trajno. Lasje so razbarvani, pri vlaženju se raztegnejo in ne vrnejo. Kaj ugotoviš?", "»analiza«, »elastičnost«.", "analiza las",
           ("Elastičnost.", "Slaba – poškodovana skorja."),
           ("Poroznost.", "Velika (razbarvani)."),
           ("Odločitev.", "Trajne ne priporočiš ali le blag preparat za poškodovane lase po testu pramena; najprej nega.")))]),

    P(1, "fri_lasisce", "Koža lasišča in spremembe", "Zgradba kože, tipi lasišča, prhljaj, mastno lasišče, izpadanje las, bolezni in kontraindikacije.",
      "Frizer pregleda lasišče in prepozna stanja, ki zahtevajo nego ali zdravnika.",
      ["opiše zgradbo kože lasišča in njene funkcije,", "prepozna suho in mastno lasišče, prhljaj in vrste izpadanja las,", "prepozna nalezljive bolezni in kontraindikacije (uši, glivice, odprte rane)."],
      "1. del pole in ustni izpit.",
      ["Uši obravnavaš v salonu (kontraindikacija, napotitev).", "Androgeno alopecijo zamenjaš z alopecijo areato.", "Mastno lasišče pereš z agresivnim šamponom vsak dan (reaktivno izločanje)."],
      [D("Lasišče in težave", "Tipi lasišča, prhljaj, izpadanje.", """
| Stanje | Znaki | Nega |
| suho lasišče | srbenje, drobni suhi prhljaj | blagi šampon, vlažilni tonik |
| mastno (seboreja) | mastni lasje kmalu po pranju | uravnalni šampon, mlačna voda |
| prhljaj | luske; mastni rumenkasti ali suhi beli | šampon s cinkovim piritionom, piroktonolaminom |
| androgena alopecija | redčenje na temenu/zalizih | k dermatologu |
| alopecia areata | okrogle plešave lise | k dermatologu |
| difuzno izpadanje | po bolezni, stresu, porodu | prehrana, čas |""",
         T("Svetuj pri prhljaju", "Stranka ima rumenkaste mastne luske in srbenje. Kaj svetuješ?", "»prhljaj«.", "prhljaj",
           ("Prepoznaj.", "Mastni prhljaj (seboroični)."),
           ("Nega.", "Šampon proti prhljaju 2–3-krat tedensko, nanos 3–5 min."),
           ("Napotitev.", "Rdečica, vnetje ali brez izboljšanja → dermatolog."))),
       D("Bolezni in kontraindikacije", "Kdaj ne strižemo ali barvamo.", """
- **naglavne uši** (gnide ob lasišču): nalezljivo – storitve ne opraviš, razkužiš pripomočke, svetuješ lekarno,
- **glivične okužbe** (tinea capitis), **impetigo**: k zdravniku,
- **luskavica lasišča**: ni nalezljiva, previdnost s kemičnimi postopki,
- **odprte rane, vnetja, alergija na barvo** (PPD): kontraindikacija za barvanje,
- higiena: razkuževanje glavnikov in škarij, čiste brisače, enkratni ogrinjali.""",
         T("Ugotoviš gnide", "Med striženjem otroka opaziš gnide. Kako ravnaš?", "»uši«, »higiena«.", "uši; kontraindikacija",
           ("Ukrep.", "Diskretno prekini storitev, obvesti starša."),
           ("Higiena.", "Razkuži pripomočke, opere/zamenjaj tekstil, očisti stol."),
           ("Nasvet.", "Sredstvo iz lekarne, česanje z gostim glavnikom, ponovitev po 7–10 dneh.")))]),

    P(2, "fri_preparati_nega", "Frizerski preparati in profesionalna nega", "Šamponi, tenzidi, pH, balzami, maske, nega po postopkih, oblikovalni izdelki.",
      "Izbira preparata glede na stanje las in lasišča.",
      ["pozna sestavo šamponov (tenzidi) in pomen pH,", "izbere ustrezno nego (balzam, maska, ampule) za poškodovane, porozne, barvane lase,", "pozna oblikovalne izdelke (pena, gel, vosek, lak) in toplotno zaščito."],
      "1. in 2. del pole.",
      ["Alkalni šampon po barvanju (potreben kisel pH, ki zapre kutikulo).", "Balzam nanašaš na lasišče mastnih las.", "Ne uporabiš toplotne zaščite pri likalniku."],
      [D("Šamponi in pH", "Čiščenje.", """
**Tenzidi** zmanjšajo površinsko napetost in vežejo umazanijo: anionski (močno čistijo, pena), amfoterni (blagi, otroški), neionski (blagi), kationski (v balzamih – nevtralizirajo statično elektriko).

| pH | Učinek na las |
| kisel (4,5–5,5) | kutikula zaprta, sijaj; po barvanju, trajni |
| nevtralen (7) | |
| alkalen (8–10) | kutikula se odpre, nabrekanje; barve, trajna, razbarvanje |

Vrste šamponov: za normalne, mastne, suhe, barvane lase, proti prhljaju, globinsko čistilni (pred postopki).""",
         T("Izberi šampon po barvanju", "Kateri šampon uporabiš takoj po barvanju in zakaj?", "»pH«, »po barvanju«.", "pH; šampon",
           ("Stanje las.", "Alkalni, kutikula odprta."),
           ("Izbira.", "Kisel šampon za barvane lase in kisel balzam."),
           ("Učinek.", "Zapre kutikulo, ustavi oksidacijo, obstojnejša barva."))),
       D("Nega in oblikovanje", "Balzami, maske, styling.", """
- **balzam**: kationske snovi, silikoni – gladi, olajša česanje,
- **maska / kura**: globlje deluje (beljakovine, keratin, olja), toplota pospeši,
- **ampule, serumi**: koncentrirane učinkovine (za lasišče ali konice),
- **oblikovalni**: pena (volumen), gel (oblika, sijaj), vosek/pasta (tekstura), lak (utrditev), toplotna zaščita pred fenom in likalnikom,
- poškodovanim lasem: manj toplote, rezanje konic, redna nega.""",
         T("Načrt nege", "Lasje so suhi, krhki, s cepljenimi konicami. Predlagaj nego.", "»nega«, »poškodovani lasje«.", "nega",
           ("Salon.", "Rezanje konic, maska z beljakovinami in toploto."),
           ("Doma.", "Blag šampon, balzam, tedenska maska, serum za konice."),
           ("Zaščita.", "Toplotna zaščita, manj likanja.")))]),

    P(3, "fri_barvna_teorija", "Barvna teorija in barvne karte", "Osnovne in mešane barve, barvni krog, nevtralizacija, odtenki, globina barve, barvne karte.",
      "Pravilen izbor barve temelji na barvnem krogu in številskem sistemu barvnih kart.",
      ["pozna barvni krog, osnovne, sekundarne in komplementarne barve,", "uporablja številski sistem globine (1–10) in odtenkov,", "nevtralizira neželene odtenke s komplementarno barvo."],
      "2. del pole (izbira barve) in ustni izpit.",
      ["Rumenkast odtenek nevtraliziraš z modro (pravilno vijolična).", "Globino barve zamenjaš z odtenkom.", "Ne upoštevaš pigmenta posvetlitve pri posvetljevanju."],
      [D("Barvni krog in nevtralizacija", "Osnovne in komplementarne barve.", """
Osnovne barve: **rumena, rdeča, modra**. Sekundarne: oranžna (rumena + rdeča), vijolična (rdeča + modra), zelena (rumena + modra).

| Neželen odtenek | Nevtraliziraš z |
| rumen | vijoličnim |
| oranžen | modrim |
| rdeč | zelenim |

Komplementarni barvi ležita na nasprotnih straneh barvnega kroga in se zmešata v nevtralno (rjavo/sivo).""",
         T("Nevtraliziraj odtenek", "Po razbarvanju so lasje rumenkasti, stranka želi hladno platinasto. Kaj uporabiš?", "»nevtraliziraj«.", "komplementarna barva",
           ("Neželen odtenek.", "Rumen."),
           ("Komplementarna barva.", "Vijolična."),
           ("Izdelek.", "Toner/šampon z vijoličnim pigmentom (npr. 10.2 ali 10.12).")))
       , D("Barvne karte", "Globina in odtenki.", """
Oznaka **7.43**: številka pred piko je **globina** (svetlost), številki za piko sta **odtenka** (glavni, stranski).

| Globina | Barva |
| 1 | črna |
| 3 | temno rjava |
| 5 | svetlo rjava |
| 7 | srednje blond |
| 9 | zelo svetlo blond |
| 10 | najsvetlejši blond |

Odtenki (pogost sistem): .0 naravni, .1 pepelnat (modro-vijolični), .2 biserni/vijolični, .3 zlati, .4 bakreni, .5 mahagonij, .6 rdeči, .7 rjavi/matirani. Pigmenti posvetlitve: globina 1–4 rdeče, 5–7 oranžno, 8–10 rumeno.""",
         T("Preberi oznako", "Kaj pomeni oznaka 6.34?", "»barvna karta«.", "globina; odtenek",
           ("Globina.", "6 = temno blond."),
           ("Glavni odtenek.", ".3 zlat."),
           ("Stranski odtenek.", ".4 bakren → toplo temno blond z zlatim in bakrenim tonom.")))]),

    P(3, "fri_barvanje", "Barvanje in razbarvanje", "Vrste barv, oksidacijske barve, vodikov peroksid, mešalna razmerja, pokrivanje sivih las, razbarvanje.",
      "Kemija barvanja: oksidacija pigmentov v skorji las in posvetlitev z vodikovim peroksidom.",
      ["loči začasne, poltrajne, preliv (demi) in trajne oksidacijske barve,", "izbere koncentracijo H₂O₂ in izračuna mešalna razmerja,", "opiše postopek barvanja, pokrivanja sivih las in razbarvanja ter varnost."],
      "2. del pole (izračun in postopek) in ustni izpit.",
      ["12 % H₂O₂ za temnejšo barvo (zadošča 3–6 %).", "Barvo pri prvem barvanju nanašaš od lasišča (toplota lasišča – najprej dolžine).", "Pozabiš na test občutljivosti 48 ur prej."],
      [D("Vrste barv in H₂O₂", "Oksidacija.", """
| Vrsta | Delovanje | Obstojnost |
| začasne | pigment na povrhnjici | do pranja |
| poltrajne (direktne) | delno v skorjo, brez oksidanta | 6–8 pranj |
| preliv (demi-permanent) | z nizkim oksidantom, brez amoniaka | 20–25 pranj |
| trajne oksidacijske | amoniak odpre kutikulo, H₂O₂ oksidira predstopnje barvil v velike molekule v skorji | trajno |

| H₂O₂ | Uporaba |
| 3 % (10 vol) | temneje ali ton v ton, preliv |
| 6 % (20 vol) | do 1 tona svetleje, pokrivanje sivih |
| 9 % (30 vol) | 2–3 tone svetleje |
| 12 % (40 vol) | 3–4 tone, posebne svetlilne barve |""",
         T("Pripravi mešanico", "Za barvanje dolžin potrebuješ 60 g barve v razmerju 1 : 1,5 z oksidantom. Koliko barve in oksidanta?", "»mešalno razmerje«.", "mešalno razmerje",
           ("Deli.", "1 + 1,5 = 2,5 delov."),
           ("En del.", "60 / 2,5 = 24 g."),
           ("Količini.", "24 g barve in 36 g oksidanta."))),
       D("Postopek in razbarvanje", "Prvo barvanje, izrastek, razbarvanje.", """
- **test občutljivosti** 48 ur prej, zaščitne rokavice, zaščita kože ob lasni liniji,
- **prvo barvanje svetleje**: najprej dolžine in konice, nazadnje 1–2 cm ob lasišču (toplota lasišča pospeši),
- **izrastek**: barva le na izrastek, zadnjih 5–10 min razčešemo po dolžinah,
- **sivi lasje** (nad 50 %): naravni odtenek (.0) in 6 % oksidant,
- **razbarvanje**: prašek ali krema za posvetlitev + H₂O₂, oksidira melanin; sledi tonizacija; poškoduje kutikulo → nega z nizkim pH; ne na henno in kovinske barve.""",
         T("Barvanje izrastka", "Stranka ima 2 cm izrastka in barvane dolžine 7.3. Opiši postopek.", "»izrastek«.", "barvanje",
           ("Priprava.", "Ista barva 7.3, 6 % H₂O₂, rokavice."),
           ("Nanos.", "Samo na izrastek, čas po navodilih."),
           ("Dolžine.", "Zadnjih nekaj minut razčešeš ali preliv; spiranje, kisel šampon in balzam.")))]),

    P(3, "fri_trajno_preoblikovanje", "Trajno preoblikovanje las", "Kemija trajne (cistin, cistein, redukcija, oksidacija), vrste preparatov, postopek, ravnanje las.",
      "Trajna spremeni obliko lasu s pretrganjem in ponovno vezavo disulfidnih vezi.",
      ["razloži redoks potek trajne (cistin → cistein → cistin),", "izbere preparat (alkalni, kisli, za barvane in poškodovane lase) in velikost navijalk,", "opiše postopek trajne in trajnega ravnanja ter napake."],
      "2. del pole in ustni izpit.",
      ["Fiksir (oksidant) nanašaš pred spiranjem preparata.", "Pretesno navijanje in elastike na lasu (zlomi).", "Trajne in barvanja ne ločiš za nekaj dni."],
      [D("Kemija trajne", "Redukcija in oksidacija.", """
1. **Redukcija**: preparat (tioglikolna kislina in amoniak, alkalen) pretrga disulfidne vezi: **cistin → cistein**; lasje se zmehčajo in prilagodijo obliki navijalke.
2. **Spiranje** preparata.
3. **Oksidacija (fiksiranje)**: H₂O₂ (1–3 %) ali bromat ponovno poveže vezi v novi obliki: **cistein → cistin**.

| Preparat | Za lase |
| alkalni (pH 8–9,5) | normalni, močni |
| blagi/kisli (pH 6–7) | barvani, občutljivi, poškodovani |

Test kodra (test curl): odvijemo navijalko in preverimo obliko S.""",
         T("Razloži redoks", "Zakaj je fiksiranje obvezno?", "»fiksiranje«, »oksidacija«.", "trajna; redoks",
           ("Po redukciji.", "Vezi so pretrgane, oblika ni stabilna."),
           ("Fiksir.", "Oksidira cistein nazaj v cistin."),
           ("Brez tega.", "Lasje izgubijo obliko in so poškodovani."))),
       D("Postopek in napake", "Navijanje, čas, ravnanje.", """
- analiza in test pramena, šampon brez balzama,
- razdelitev, **navijanje** z enakomerno napetostjo, papirčki na konicah, velikost navijalke določa velikost kodra,
- nanos preparata, čas po testu kodra, spiranje,
- fiksir, spiranje, kisla nega, 48 ur brez pranja,
- **trajno ravnanje**: isti kemični princip, lase zgladimo (krtača, likalnik po navodilih).

| Napaka | Vzrok |
| prešibek koder | prevelike navijalke, prekratek čas, šibek preparat |
| prekodrano, suho | predolgo delovanje, premočan preparat |
| zlomljeni lasje | elastika na lasu, pretesno |""",
         T("Odpravi napako", "Po trajni so lasje prekodrani in krhki. Vzrok in ukrep?", "»napaka«, »trajna«.", "trajna; napaka",
           ("Vzrok.", "Predolgo delovanje ali premočan preparat za tip las."),
           ("Ukrep.", "Intenzivna nega, rezanje poškodovanih konic, brez kemičnih postopkov nekaj tednov."),
           ("Preprečevanje.", "Analiza, test pramena, pravilna izbira preparata.")))]),
]
