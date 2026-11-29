# Naravovarstvo kot drugi predmet poklicne mature (naravovarstveni tehnik), po predmetnem izpitnem
# katalogu in poročilu DPK 2026: pisni izpit 40 % (izpitna pola 1: 20 točk, 30 minut; izpitna
# pola 2: 4 naloge po 5 točk, 90 minut), ustni izpit 60 %.
from predmeti_pm import P, D, T

PREDMET = dict(
    ime="Naravovarstvo",
    rod="naravovarstva",
    osnova="biologija",
    opis="Naravovarstvo kot drugi predmet poklicne mature za naravovarstvene tehnike: ekosistemi in dejavnosti v prostoru, ekoremediacije, varstvo naravnih vrednot, ekološke analize in monitoring ter gospodarjenje z naravnimi viri, energijo in ostanki.",
    kartica="Drugi predmet za naravovarstvene tehnike: ekosistemi, ekoremediacije, naravne vrednote, monitoring, viri in odpadki.",
    sklopi={
        1: ("Ekosistemi in ekoremediacije (EDE)", "Ekosistemi, dejavnosti v prostoru in ekoremediacijske tehnologije."),
        2: ("Varstvo naravnih vrednot (VNV)", "Zakonodaja, zavarovana območja, Natura 2000, vrste in habitati."),
        3: ("Ekološke analize in monitoring (EAM)", "Vzorčenje, analize vode, tal in zraka, bioindikatorji."),
        4: ("Gospodarjenje z viri in ostanki (GNO)", "Naravni viri, obnovljiva energija, odpadki in krožno gospodarstvo."),
    },
    meta=[("2", "Izpitni poli"), ("40 %", "Pisno"), ("60 %", "Ustno"), ("2.", "Predmet PM")],
    izpit=[
        "Naravovarstvo je <strong>drugi predmet</strong> poklicne mature v programu <strong>naravovarstveni tehnik</strong>. Pisni izpit šteje <strong>40 %</strong>, ustni <strong>60 %</strong>.",
        "<strong>Izpitna pola 1</strong> (30 minut, 20 točk): krajše naloge iz vseh štirih modulov. <strong>Izpitna pola 2</strong> (90 minut): 4 strukturirane naloge po 5 točk ob primeru iz narave (analiza podatkov, načrt ukrepov, izračun). Dovoljeno je žepno računalo.",
        "<strong>Ustni izpit</strong> (60 %): vprašanja iz modulov EDE, VNV, EAM in GNO, pogosto s praktičnim delom (prepoznavanje vrst, razlaga meritev).",
    ],
    pole_opis="Vadbene pole v zgradbi poklicne mature: izpitna pola 1 (20 točk) in izpitna pola 2 s štirimi strukturiranimi nalogami.",
    katalog=("Predmetni izpitni katalog za poklicno maturo, naravovarstvo", "https://www.ric.si/poklicna-matura/predmeti/drugi-predmet/"),
    dodatek=" Dovoljeno je žepno računalo.",
)

POGLAVJA = [
    P(1, "nar_ekosistemi", "Ekosistemi in dejavnosti v prostoru", "Zgradba ekosistema, prehranjevalne verige, kroženje snovi, sukcesija, kopenski in vodni ekosistemi Slovenije, vplivi dejavnosti.",
      "Razumevanje delovanja ekosistemov je osnova za njihovo varovanje.",
      ["opiše zgradbo ekosistema, prehranjevalne verige in splete ter pretok energije,", "pozna kroženje ogljika, dušika in vode ter sukcesijo,", "pozna glavne ekosisteme Slovenije in vplive kmetijstva, gozdarstva, prometa, turizma in urbanizacije."],
      "obe poli in ustni izpit.",
      ["Energija kroži (snovi krožijo, energija teče).", "Razkrojevalce izpustiš iz verige.", "Sukcesijo zamenjaš z motnjo."],
      [D("Delovanje ekosistema", "Biotski in abiotski dejavniki, energija.", """
**Ekosistem** = biotop (abiotski dejavniki: svetloba, temperatura, voda, tla) + biocenoza (organizmi). Vloge: **proizvajalci** (rastline, fotosinteza), **porabniki** (rastlinojedi, mesojedi), **razkrojevalci** (glive, bakterije).

Energija teče skozi verigo, na vsakem trofičnem nivoju se ~90 % izgubi kot toplota (**pravilo 10 %**) → ekološka piramida. Snovi (C, N, P, voda) **krožijo**.

**Sukcesija**: zaporedna sprememba združbe (opuščen travnik → grmišče → gozd); klimaks.""",
         T("Pretok energije", "Proizvajalci vežejo 10 000 kJ. Koliko energije je na voljo mesojedcem 2. reda?", "»pravilo 10 %«.", "energija v ekosistemu",
           ("Rastlinojedci.", "10 % → 1000 kJ."),
           ("Mesojedci 1. reda.", "100 kJ."),
           ("Mesojedci 2. reda.", "10 kJ."))),
       D("Ekosistemi Slovenije in vplivi", "Gozd, travišča, vode, mokrišča, kras.", """
| Ekosistem | Posebnosti |
| gozd (~58 % površine) | bukovi gozdovi, sonaravno gospodarjenje |
| suha in vlažna travišča | velika pestrost, ogroža zaraščanje in intenzifikacija |
| vode in mokrišča | reke, jezera, barja (Ljubljansko barje), Cerkniško jezero |
| kras in podzemlje | jame, endemiti (človeška ribica), občutljivo za onesnaženje |
| morje in obala | Sečoveljske soline, Strunjan |

Vplivi dejavnosti: kmetijstvo (gnojila, melioracije), gozdarstvo (poseki), promet (fragmentacija habitatov, povozi), turizem (vznemirjanje), urbanizacija (pozidava), hidroelektrarne (pregrade).""",
         T("Oceni vpliv posega", "Ob reki načrtujejo hidroelektrarno. Kakšni so vplivi na ekosistem?", "»vpliv posega«.", "vplivi; vodni ekosistem",
           ("Pretok in morfologija.", "Zajezitev, spremenjen pretok in temperatura."),
           ("Organizmi.", "Ovira za selitev rib, izguba prodišč."),
           ("Omilitev.", "Ribja steza, ekološko sprejemljiv pretok, nadomestni habitati.")))]),

    P(1, "nar_ekoremediacije", "Ekoremediacije", "Rastlinske čistilne naprave, fitoremediacija, sonaravna ureditev vodotokov, vegetacijski pasovi, sanacija degradiranih območij.",
      "Ekoremediacije s pomočjo naravnih procesov čistijo in obnavljajo okolje.",
      ["razloži pojem ekoremediacije in njene prednosti,", "opiše rastlinsko čistilno napravo in fitoremediacijo,", "pozna sonaravne ureditve vodotokov, obrežne pasove in sanacije."],
      "obe poli in ustni izpit.",
      ["Rastlinska čistilna naprava brez predčiščenja (usedalnik).", "Fitoremediacijo uporabiš za nerazgradljive snovi brez odstranitve biomase.", "Regulacija struge z betonom kot sonaravna ureditev."],
      [D("Ekoremediacijske tehnologije", "RČN, fitoremediacija.", """
**Ekoremediacije** (ERM) uporabljajo naravne sisteme (rastline, mikroorganizme, tla) za zmanjšanje onesnaženja in obnovo.

- **rastlinska čistilna naprava (RČN)**: mehansko predčiščenje (usedalnik) → gredi s peskom in rastlinami (trstičje) → mikroorganizmi ob koreninah razgradijo organske snovi; vertikalni in horizontalni tok,
- **fitoremediacija**: rastline odvzemajo (fitoekstrakcija), razgrajujejo ali stabilizirajo onesnažila (težke kovine, nafta),
- **vegetacijski pasovi**: zadržijo hranila in delce pred vodotokom, protivetrni pasovi,
- **sanacija** odlagališč in kopov: prekrivanje, ozelenitev.""",
         T("Načrtuj RČN", "Za planinsko kočo predlagaj čiščenje odpadne vode.", "»čiščenje odpadne vode«.", "RČN",
           ("Predčiščenje.", "Tričlenski usedalnik."),
           ("Čiščenje.", "Vertikalna greda s trstičjem."),
           ("Prednosti.", "Brez elektrike, nizki stroški, vklopljeno v krajino.")))
       , D("Sonaravna ureditev voda", "Vodotoki, obrežja.", """
Sonaravne ureditve ohranjajo naravno dinamiko: vijugasta struga, prodišča, tolmuni in brzice, obrežna vegetacija (vrbe, jelše) utrjuje bregove, senči vodo, nudi habitat. **Lesene in kamnite** zaščite namesto betona, **poplavne ravnice** in razlivne površine namesto visokih nasipov, odstranitev pregrad ali ribje steze.""",
         T("Predlagaj ureditev", "Breg potoka se ruši. Predlagaj sonaravno sanacijo.", "»sonaravno«.", "vodotoki",
           ("Ocena.", "Erozija zunanjega brega v okljuku."),
           ("Ukrep.", "Kamnita zložba v vznožju, vrbovi potaknjenci, popleti."),
           ("Učinek.", "Korenine utrdijo breg, habitat za ribe in ptice.")))]),

    P(2, "nar_naravne_vrednote", "Varstvo naravnih vrednot", "Zakon o ohranjanju narave, naravne vrednote, zavarovana območja, Natura 2000, ekološko pomembna območja, ZRSVN.",
      "Pravni in strokovni okvir varovanja narave v Sloveniji.",
      ["pozna Zakon o ohranjanju narave in vrste zavarovanih območij,", "loči naravne vrednote, zavarovana območja, Naturo 2000 in EPO,", "pozna naloge Zavoda RS za varstvo narave in naravovarstvenega nadzornika."],
      "obe poli in ustni izpit.",
      ["Naravni rezervat in narodni park zamenjaš (narodni park je veliko območje).", "Natura 2000 enačiš s prepovedjo vseh dejavnosti.", "Naravovarstvenemu nadzorniku pripišeš policijska pooblastila."],
      [D("Zavarovana območja", "Vrste in primeri.", """
| Vrsta | Značilnost | Primer |
| narodni park | veliko območje, izjemni ekosistemi | Triglavski narodni park (edini) |
| regijski park | večje območje s poselitvijo | Škocjanske jame, Kozjanski park, Notranjski park |
| krajinski park | kulturna krajina | Sečoveljske soline, Logarska dolina, Goričko |
| naravni rezervat | manjše območje, strogo varstvo | Škocjanski zatok |
| naravni spomenik | posamezna vrednota | slap, drevo, jama |

**Natura 2000**: evropsko omrežje območij po direktivi o pticah in direktivi o habitatih (v Sloveniji ~37 % ozemlja); dejavnosti so dovoljene, če ne ogrožajo vrst in habitatov (presoja sprejemljivosti). **EPO** – ekološko pomembna območja.""",
         T("Umesti območje", "Kakšna je razlika med Triglavskim narodnim parkom in območjem Natura 2000?", "»primerjaj«.", "zavarovana območja",
           ("TNP.", "Zavarovano z zakonom, upravljavec Javni zavod TNP, varstveni režimi."),
           ("Natura 2000.", "Evropsko omrežje, varstvo izbranih vrst in habitatov."),
           ("Prekrivanje.", "TNP je tudi območje Natura 2000.")))
       , D("Naravne vrednote in nadzor", "Vrednote, ZRSVN, nadzor.", """
**Naravne vrednote**: geološke (jame, kamnine, fosili), hidrološke (izviri, slapovi), botanične, zoološke, drevesne, ekosistemske, geomorfološke. Državnega ali lokalnega pomena.

**ZRSVN** (Zavod RS za varstvo narave): strokovne podlage, naravovarstvene smernice in mnenja za posege. **Naravovarstveni nadzornik**: nadzor v zavarovanih območjih, opozarjanje, ugotavljanje kršitev, ukrep po Zakonu o prekrških. **Inšpekcija** za okolje in naravo.""",
         T("Postopek pri posegu", "Investitor želi graditi v območju Natura 2000. Kako poteka postopek?", "»poseg«, »presoja«.", "presoja sprejemljivosti",
           ("Smernice.", "ZRSVN izda naravovarstvene smernice."),
           ("Presoja.", "Presoja sprejemljivosti vplivov na varovane vrste in habitate."),
           ("Odločitev.", "Soglasje z omilitvenimi ukrepi ali zavrnitev.")))]),

    P(2, "nar_vrste_habitati", "Ogrožene vrste in habitatni tipi", "Biodiverziteta, rdeči seznam, zavarovane vrste, invazivne tujerodne vrste, varstvo habitatov, prepoznavanje vrst.",
      "Ohranjanje biotske raznovrstnosti na ravni vrst in habitatov.",
      ["razloži biotsko raznovrstnost in vzroke za njeno upadanje,", "pozna zavarovane in ogrožene vrste Slovenije ter rdeči seznam,", "prepozna invazivne tujerodne vrste in ukrepe proti njim."],
      "obe poli in ustni izpit (prepoznavanje vrst).",
      ["Japonski dresnik kosiš in ostanke odložiš v naravo (širjenje).", "Endemit zamenjaš z invazivno vrsto.", "Zavarovano rastlino nabiraš za herbarij."],
      [D("Biodiverziteta in ogrožene vrste", "Raven genov, vrst, ekosistemov.", """
**Biotska raznovrstnost**: genska, vrstna, ekosistemska. Slovenija ima veliko pestrost na majhni površini (stik alpskega, panonskega, dinarskega in sredozemskega sveta) in veliko **endemitov** (človeška ribica, kranjski jeglič …).

Vzroki upadanja: izguba in razdrobljenost habitatov, intenzivno kmetijstvo, onesnaževanje, invazivne vrste, podnebne spremembe, prekomerna raba.

Primeri ogroženih vrst: rjavi medved (zavarovan, upravljanje populacije), ris, kosec, veliki pupek, močvirska sklednica, lepi čeveljc, Blagajev volčin.""",
         T("Ukrepi za vrsto", "Kosec upada zaradi zgodnje košnje. Predlagaj ukrepe.", "»varstvo vrste«.", "ogrožene vrste",
           ("Vzrok.", "Košnja med gnezdenjem uniči gnezda."),
           ("Ukrep.", "Pozna košnja (po 1. avgustu), košnja od sredine navzven."),
           ("Spodbuda.", "Plačila KOPOP za kmete.")))
       , D("Invazivne tujerodne vrste", "Prepoznavanje in ukrepi.", """
**Tujerodne invazivne vrste** se hitro širijo in izpodrivajo domorodne: japonski dresnik, žlezava nedotika, kanadska in orjaška zlata rozga, pelinolistna žvrklja (ambrozija – alergije), robinija, ailant, rdečevratka (želva), signalni rak.

Ukrepi: preprečevanje vnosa, zgodnje odkrivanje, odstranjevanje (puljenje pred semenenjem, večkratna košnja), pravilno ravnanje z ostanki (sežig, kompostarna), ozaveščanje.""",
         T("Odstrani invazivko", "Na obrežju je sestoj žlezave nedotike. Kako jo odstraniš?", "»invazivna vrsta«.", "invazivne vrste",
           ("Čas.", "Pred cvetenjem (junij–julij)."),
           ("Način.", "Puljenje s koreninami (enoletnica)."),
           ("Ostanki in nadzor.", "Posušiti ali v biorazgradljive odpadke; spremljanje naslednje leto.")))]),

    P(3, "nar_monitoring", "Ekološke analize in monitoring", "Vzorčenje, analiza vode (pH, kisik, nitrati, BPK), saprobni indeks, analiza tal in zraka, bioindikatorji, popis vrst, GIS.",
      "Spremljanje stanja okolja z meritvami in živimi kazalniki.",
      ["načrtuje vzorčenje in pravilno ravna z vzorci,", "izvede in razloži osnovne analize vode, tal in zraka,", "uporablja bioindikatorje (makroinvertebrati, lišaji) in metode popisa vrst."],
      "izpitna pola 2 (razlaga meritev) in ustni izpit.",
      ["Vzorec vode za kisik stoji v odprti posodi.", "Nizek BPK razložiš kot onesnaženost.", "Pri popisu ne zapišeš lokacije in datuma."],
      [D("Analize vode", "Fizikalno-kemijski in biološki parametri.", """
| Parameter | Pomen |
| temperatura | vpliva na kisik in organizme |
| pH | čiste vode 6,5–8,5 |
| raztopljeni kisik | nizek = organsko onesnaženje |
| BPK₅ | biokemijska potreba po kisiku: večji = več razgradljive organske snovi |
| nitrati, fosfati | gnojila, odpadne vode → evtrofikacija |
| prevodnost | raztopljene soli |

**Biološka ocena**: makroinvertebrati (ličinke enodnevnic, vrbnic, mladoletnic = čista voda; maloščetinci, ličinke trzač = onesnažena) → **saprobni indeks** (1 čista – 4 zelo onesnažena).""",
         T("Razloži meritve", "Pod iztokom: kisik 4 mg/L, BPK₅ 12 mg/L, ni vrbnic, veliko maloščetincev. Kaj sklepaš?", "»razloži meritve«.", "analiza vode",
           ("Kisik in BPK.", "Nizek kisik, visok BPK → organsko onesnaženje."),
           ("Bioindikatorji.", "Odsotnost občutljivih, prevlada odpornih."),
           ("Sklep in ukrep.", "Onesnaženje z odpadno vodo, preveri iztok, inšpekcija.")))
       , D("Tla, zrak in popisi", "Bioindikatorji, popisne metode.", """
**Tla**: pH, humus, hranila, težke kovine, talni organizmi (deževniki). **Zrak**: delci PM₁₀, ozon, NO₂; **lišaji** kot bioindikatorji (grmičasti le v čistem zraku, skorjasti tudi v onesnaženem).

Popisi vrst: transekt, kvadrat, štetje gnezdečih ptic, pasti, kamere, sledovi; zapis lokacije (GPS), datuma, metode. Podatke vnašamo v **GIS** in podatkovne baze (npr. Center za kartografijo favne in flore).""",
         T("Lišaji kot kazalnik", "V mestu najdeš le skorjaste lišaje, v gozdu tudi grmičaste. Kaj to pomeni?", "»bioindikator«.", "lišaji",
           ("Opažanje.", "Grmičasti so v mestu odsotni."),
           ("Razlaga.", "Občutljivi na SO₂ in NOx."),
           ("Sklep.", "Zrak v mestu je bolj onesnažen.")))]),

    P(4, "nar_viri_energija", "Naravni viri in energija", "Obnovljivi in neobnovljivi viri, voda, tla, gozd, energija sonca, vetra, vode, biomase, učinkovita raba energije.",
      "Gospodarjenje z naravnimi viri tako, da ostanejo tudi prihodnjim generacijam.",
      ["loči obnovljive in neobnovljive vire ter pozna njihovo rabo v Sloveniji,", "primerja obnovljive vire energije in njihove vplive na naravo,", "predlaga ukrepe za učinkovito rabo energije in vode."],
      "obe poli in ustni izpit.",
      ["Vsak obnovljiv vir je brez vpliva na naravo.", "Biomasa brez trajnostnega gozdarjenja.", "Prihranek energije zamenjaš s proizvodnjo."],
      [D("Obnovljivi viri energije", "Prednosti in vplivi.", """
| Vir | Prednost | Vpliv na naravo |
| sonce (fotovoltaika, kolektorji) | ni emisij pri obratovanju | raba prostora (bolje na strehah) |
| veter | velik potencial na izpostavljenih legah | ptice, netopirji, krajina |
| voda | stalna proizvodnja | pregrade, ribe, pretok |
| biomasa (les) | lokalna, CO₂ nevtralna ob trajnostnem gospodarjenju | prašni delci pri zgorevanju |
| geotermalna, toplotne črpalke | stalna | |

Učinkovita raba: izolacija stavb, LED, varčne naprave, javni prevoz, toplotne črpalke.""",
         T("Primerjaj vira", "Občina izbira med vetrnico na grebenu in sončno elektrarno na strehah. Primerjaj z vidika narave.", "»primerjaj«, »vpliv«.", "obnovljivi viri",
           ("Vetrnica.", "Vpliv na ptice in netopirje, krajino, dostopne poti."),
           ("Sončna na strehah.", "Ni dodatne rabe prostora."),
           ("Predlog.", "Sončna elektrarna na strehah; za vetrnico presoja vplivov.")))
       , D("Voda, tla in gozd", "Raba in varovanje virov.", """
- **voda**: pitna voda večinoma iz podtalnice in kraških izvirov → vodovarstvena območja, prepoved onesnaževanja, varčna raba, ponovna raba deževnice,
- **tla**: pozidava in erozija, varovanje kmetijskih zemljišč, sanacija onesnaženih,
- **gozd**: sonaravno gospodarjenje (posek ne presega prirastka, naravna obnova, mrtvi les za biodiverziteto), varovalni gozdovi.""",
         T("Varstvo vodnega vira", "Ob vodnjaku pitne vode želi kmet gnojiti z gnojevko. Kaj velja?", "»vodovarstveno območje«.", "voda",
           ("Območje.", "Najožje vodovarstveno območje."),
           ("Pravilo.", "Gnojenje z živinskimi gnojili je omejeno ali prepovedano."),
           ("Utemeljitev.", "Nitrati in mikroorganizmi lahko onesnažijo podtalnico.")))]),

    P(4, "nar_odpadki", "Odpadki in krožno gospodarstvo", "Hierarhija ravnanja z odpadki, ločeno zbiranje, kompostiranje, recikliranje, nevarni odpadki, odlagališča, krožno gospodarstvo.",
      "Odpadki so vir, če z njimi pravilno ravnamo.",
      ["pozna hierarhijo ravnanja z odpadki in ločeno zbiranje,", "opiše kompostiranje, recikliranje in sežig z energetsko izrabo,", "pozna nevarne odpadke, sanacijo divjih odlagališč in načela krožnega gospodarstva."],
      "obe poli in ustni izpit.",
      ["Recikliranje postaviš pred preprečevanje.", "Baterije v mešane komunalne odpadke.", "Kompost brez zraka (gnije, smrdi)."],
      [D("Ravnanje z odpadki", "Hierarhija, ločevanje, kompost.", """
## Hierarhija

- **preprečevanje** nastajanja,
- **priprava za ponovno uporabo**,
- **recikliranje**,
- druga predelava (energetska izraba),
- **odstranjevanje** (odlaganje) kot zadnja možnost.

Ločeno zbiranje: papir, embalaža, steklo, biološki odpadki, kosovni, nevarni (baterije, zdravila, barve, olja) v zbirnem centru. **Kompostiranje**: aerobna razgradnja, razmerje C : N ~ 30 : 1 (zeleno + rjavo), vlaga, prezračevanje.""",
         T("Razvrsti odpadke", "Kam sodijo: jogurtov lonček, olupki, baterija, kozarec za vlaganje?", "»ločevanje«.", "ločeno zbiranje",
           ("Embalaža.", "Jogurtov lonček (izpraznjen) v embalažo."),
           ("Bio.", "Olupki v biološke ali kompost."),
           ("Steklo in nevarni.", "Kozarec v steklo; baterija v zbiralnik nevarnih odpadkov.")))
       , D("Krožno gospodarstvo", "Od linearnega h krožnemu.", """
**Linearno**: vzemi – naredi – zavrzi. **Krožno**: izdelki in materiali čim dlje v uporabi: oblikovanje za popravljivost, souporaba, popravila, ponovna uporaba, recikliranje, industrijska simbioza (odpadek enega je surovina drugega).

**Divja odlagališča**: popis (register), odstranitev, sanacija terena, preprečevanje (nadzor, ozaveščanje). Odlagališča: tesnjenje dna, zajem izcedne vode in plina.""",
         T("Predlagaj krožni ukrep", "Predlagaj krožne ukrepe za šolsko menzo.", "»krožno gospodarstvo«.", "krožno gospodarstvo",
           ("Preprečevanje.", "Natančno planiranje obrokov, manjše porcije s ponovitvijo."),
           ("Ponovna uporaba.", "Večkratni kozarci in pribor."),
           ("Predelava.", "Ostanke v bioplinarno ali kompost.")))]),
]
