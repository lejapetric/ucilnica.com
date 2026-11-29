# Kozmetika kot drugi predmet poklicne mature (kozmetični tehnik), po predmetnem izpitnem
# katalogu: 1. del pisnega izpita 25 točk, 2. del 45 točk, ustni izpit 30 točk (vprašanja 15, 10, 5).
from predmeti_pm import P, D, T

PREDMET = dict(
    ime="Kozmetika",
    rod="kozmetike",
    osnova="kemija",
    opis="Kozmetika kot drugi predmet poklicne mature za kozmetične tehnike: kozmetični izdelki (sestava, oblike, INCI, zakonodaja), koža in kožne bolezni, somatologija in splošna kozmetologija.",
    kartica="Drugi predmet za kozmetične tehnike: kozmetični izdelki, koža in bolezni kože, somatologija, kozmetologija.",
    sklopi={
        1: ("Kozmetični izdelki", "Sestavine, tehnološke oblike, stabilnost, INCI in zakonodaja."),
        2: ("Koža in kožne bolezni", "Zgradba in funkcije kože, tipi kože, spremembe in bolezni."),
        3: ("Somatologija in kozmetologija", "Telo, nega obraza in telesa, kozmetični postopki."),
    },
    meta=[("1", "Izpitna pola"), ("25 + 45", "Točk pisno"), ("30", "Točk ustno"), ("2.", "Predmet PM")],
    izpit=[
        "Kozmetika je <strong>drugi predmet</strong> poklicne mature v programu <strong>kozmetični tehnik</strong>. Izpit ima pisni (70 točk) in ustni del (30 točk).",
        "Pisna pola ima <strong>1. del</strong> (25 točk) s krajšimi nalogami in <strong>2. del</strong> (45 točk) s strukturiranimi nalogami ob primeru stranke, izdelka ali postopka.",
        "<strong>Ustni izpit</strong>: izpitni listek s tremi vprašanji, vrednimi 15, 10 in 5 točk.",
    ],
    pole_opis="Vadbene pole v zgradbi poklicne mature: 1. del (25 točk) in 2. del s strukturiranimi nalogami (45 točk).",
    katalog=("Predmetni izpitni katalog za poklicno maturo, kozmetika", "https://www.ric.si/poklicna-matura/predmeti/drugi-predmet/"),
)

POGLAVJA = [
    P(1, "koz_izdelki_sestava", "Sestava in oblike kozmetičnih izdelkov", "Osnovne in aktivne sestavine, emulzije, geli, raztopine, praški, priprava in stabilnost.",
      "Kozmetični izdelek je zmes sestavin v primerni obliki; razumevanje sestave je osnova za izbiro in svetovanje.",
      ["loči nosilne, aktivne in pomožne sestavine,", "pozna tehnološke oblike (emulzije O/V in V/O, geli, raztopine, suspenzije, praški, mila) in njihovo pripravo,", "pozna vzroke nestabilnosti in konzerviranje."],
      "1. in 2. del pole, ustni izpit.",
      ["Emulzijo O/V opišeš kot mastno (je lahka, z vodo kot zunanjo fazo).", "Pozabiš na konzervans v izdelkih z vodo.", "Ločitev faz pripišeš mikroorganizmom."],
      [D("Sestavine", "Nosilne, aktivne, pomožne.", """
| Skupina | Primeri | Naloga |
| voda, alkoholi | aqua, ethanol, glycerin | topilo, vlaženje |
| lipidi | olja, masla, voski, silikoni | mehčanje (emolienti), zaščita |
| emulgatorji, tenzidi | lecitin, natrijev lavril sulfat | povezujejo vodo in olje, čistijo |
| zgoščevala | ksantan, karbomer | gostota |
| aktivne | hialuronska kislina, retinol, niacinamid, AHA, UV filtri | učinek na kožo |
| konzervansi, antioksidanti | fenoksietanol, tokoferol | obstojnost |
| dišave, barvila | parfum, CI … | čutni vtis |""",
         T("Razvrsti sestavine", "Iz seznama »aqua, glycerin, caprylic triglyceride, cetearyl alcohol, sodium hyaluronate, phenoxyethanol, parfum« določi vlogo sestavin.", "»vloga sestavin«.", "sestavine",
           ("Topila in vlažila.", "aqua, glycerin."),
           ("Emolient in emulgator/zgoščevalo.", "caprylic triglyceride; cetearyl alcohol."),
           ("Aktivna, konzervans, dišava.", "sodium hyaluronate; phenoxyethanol; parfum."))),
       D("Tehnološke oblike in stabilnost", "Emulzije, geli, priprava.", """
- **emulzija O/V** (olje v vodi): lahka, se hitro vpije, za mastno in normalno kožo,
- **emulzija V/O** (voda v olju): bogata, zaščitna, za suho kožo in zimo,
- **gel**: brez maščob, hladi, za mastno kožo,
- **raztopine**: tonik, micelarna voda; **suspenzije**: ličila; **praški**: puder,
- priprava emulzije: segrejemo obe fazi na ~70–75 °C, združimo ob mešanju (homogenizacija), ohlajamo, pod 40 °C dodamo občutljive sestavine.

Nestabilnost: ločitev faz, kosmičenje, sprememba barve in vonja (oksidacija), okužba z mikroorganizmi. **Rok uporabnosti po odprtju** (PAO, simbol odprte posodice, npr. 12M).""",
         T("Izberi obliko", "Stranka z mastno kožo poleti išče vlažilni izdelek. Katera oblika?", "»izberi izdelek«.", "emulzija; gel",
           ("Tip kože in čas.", "Mastna, poletje."),
           ("Oblika.", "Gel ali lahka emulzija O/V."),
           ("Sestavine.", "Hialuronska kislina, niacinamid, brez težkih olj (nekomedogeno).")))]),

    P(1, "koz_inci_zakonodaja", "Označevanje, INCI in zakonodaja", "Uredba EU o kozmetičnih izdelkih, odgovorna oseba, INCI, alergeni, označevanje, varnost.",
      "Kozmetični izdelki morajo biti varni in pravilno označeni po evropski uredbi.",
      ["pozna definicijo kozmetičnega izdelka in razliko od zdravila,", "bere INCI seznam in pozna pravila označevanja,", "pozna obveznosti odgovorne osebe, varnostno oceno in prijavo neželenih učinkov."],
      "1. del pole in ustni izpit ob embalaži.",
      ["Kozmetičnemu izdelku pripišeš zdravljenje bolezni.", "INCI bereš, kot da je vrstni red naključen (po padajoči količini nad 1 %).", "Pozabiš na alergene dišav."],
      [D("Zakonodaja", "Uredba (ES) št. 1223/2009.", """
**Kozmetični izdelek** se nanaša na zunanje dele telesa, zobe in ustno sluznico z namenom čiščenja, odišavljenja, spreminjanja videza, zaščite in ohranjanja v dobrem stanju. **Ne zdravi** bolezni.

- vsak izdelek ima **odgovorno osebo** v EU in **poročilo o varnosti**,
- prijava v portal **CPNP**,
- seznami: prepovedane snovi, omejene snovi, dovoljena barvila, konzervansi, UV filtri,
- prepoved testiranja na živalih,
- resni neželeni učinki se prijavijo pristojnemu organu.""",
         T("Kozmetika ali zdravilo", "Je krema s trditvijo »zdravi luskavico« kozmetični izdelek?", "»razmejitev«.", "kozmetika; zdravilo",
           ("Namen.", "Zdravljenje bolezni."),
           ("Uredba.", "Kozmetični izdelek ne sme zdraviti."),
           ("Sklep.", "Ne, to bi bilo zdravilo; trditev ni dovoljena."))),
       D("Označevanje in INCI", "Kaj mora pisati na embalaži.", """
| Obvezen podatek | Opomba |
| ime in naslov odgovorne osebe | |
| nazivna vsebina | g ali mL |
| rok trajanja ali PAO | »uporabno do« pri trajnosti pod 30 mesecev |
| posebni previdnostni ukrepi | npr. ne v oči |
| številka serije | |
| namen | če ni razviden |
| seznam sestavin (INCI) | po padajoči masi; pod 1 % poljubno; barvila CI na koncu |

**Alergeni dišav** (npr. limonene, linalool) se navedejo, če presežejo 0,001 % v izdelkih, ki ostanejo na koži, oz. 0,01 % pri izpiralnih.""",
         T("Preberi INCI", "Kaj iz INCI »Aqua, Glycerin, …, Linalool, CI 77891« izveš?", "»INCI«, »preberi«.", "INCI",
           ("Vrstni red.", "Voda je glavna sestavina."),
           ("Alergen.", "Linalool – pomembno za alergike."),
           ("Barvilo.", "CI 77891 = titanov dioksid (bel pigment).")))]),

    P(1, "koz_vrste_izdelkov", "Vrste kozmetičnih izdelkov", "Čistila, tonik, vlažilni in hranilni izdelki, pilingi, maske, zaščita pred soncem, dekorativna kozmetika, izdelki za telo.",
      "Izbira izdelka glede na tip kože in namen.",
      ["pozna izdelke za čiščenje, nego in zaščito obraza in telesa,", "razloži delovanje sončne zaščite (UVA, UVB, SPF, filtri),", "izbere izdelke za posamezni tip kože."],
      "2. del pole (primer stranke) in ustni izpit.",
      ["SPF opisuje tudi zaščito pred UVA (oznaka UVA v krogu).", "Mehanski piling pri aknah z vnetji.", "Suhi koži svetuješ alkoholni tonik."],
      [D("Čiščenje in nega", "Izdelki po namenu.", """
| Namen | Izdelki |
| čiščenje | čistilno mleko, gel, micelarna voda, olje za odstranjevanje ličil |
| tonizacija | tonik (brez alkohola za suho kožo) |
| piling | mehanski (zrnca), kemični (AHA, BHA), encimski |
| nega | vlažilne (humektanti), hranilne (lipidi), proti staranju (retinol, peptidi, vitamin C) |
| maske | vlažilne, glinene (mastna koža), pomirjevalne |
| telo | gel za prhanje, losjon, deodorant/antiperspirant, depilacijski izdelki |
| dekorativa | puder, rdečilo, šminka, maskara, laki za nohte |""",
         T("Nega za suho kožo", "Predlagaj dnevno rutino za suho kožo.", "»rutina«, »suha koža«.", "nega",
           ("Čiščenje.", "Blago mleko ali krema, mlačna voda."),
           ("Tonik in nega.", "Tonik brez alkohola, bogata krema V/O s ceramidi."),
           ("Zaščita.", "SPF 30 podnevi."))),
       D("Zaščita pred soncem", "UVA, UVB, filtri.", """
- **UVB** (280–315 nm): opekline, rak kože; merilo je **SPF**,
- **UVA** (315–400 nm): staranje, pigmentacija; zaščita označena z **UVA v krogu** (vsaj 1/3 SPF),
- filtri: **kemični/organski** (absorbirajo) in **fizikalni/mineralni** (ZnO, TiO₂, odbijajo in absorbirajo),
- nanos 2 mg/cm² (za obraz približno žlička), obnavljanje na 2 uri in po kopanju; otroci do 1 leta ne na sonce.""",
         T("Pojasni SPF", "Stranka vpraša, kaj pomeni SPF 30.", "»SPF«.", "SPF; UVB",
           ("Pomen.", "Zaščita pred UVB: koža pordi 30-krat kasneje kot brez zaščite (v laboratorijskih pogojih)."),
           ("Delež zaščite.", "Zadrži ~97 % UVB."),
           ("Nasvet.", "Dovolj nanosa, obnavljanje, UVA oznaka.")))]),

    P(2, "koz_koza", "Zgradba in funkcije kože", "Povrhnjica, usnjica, podkožje, žleze, lasje in nohti, funkcije, tipi kože.",
      "Poznavanje kože je osnova vsake kozmetične obravnave.",
      ["opiše plasti kože in njihove celice,", "našteje in razloži funkcije kože,", "prepozna tipe kože (normalna, suha, mastna, mešana, občutljiva) in stanja (dehidrirana, starajoča)."],
      "1. in 2. del pole, ustni izpit.",
      ["Melanocite umestiš v usnjico (so v bazalni plasti povrhnjice).", "Suho in dehidrirano kožo zamenjaš (lipidi proti vodi).", "Lojnice povežeš z znojenjem."],
      [D("Plasti kože", "Epidermis, dermis, hipodermis.", """
| Plast | Zgradba | Značilnosti |
| povrhnjica (epidermis) | bazalna, trnasta, zrnata, (svetla), roževinasta plast | keratinociti, melanociti, Langerhansove celice; obnova ~28 dni |
| usnjica (dermis) | papilarna in mrežasta plast | kolagen, elastin, fibroblasti, žile, živci, žleze, lasni mešički |
| podkožje (hipodermis) | maščobno tkivo | toplotna izolacija, zaloga energije, blaženje |

Žleze: **lojnice** (loj, ob lasnih mešičkih), **znojnice** ekrine (hlajenje) in apokrine (pazduhe). Kislinski plašč kože pH ~5,5.""",
         T("Opiši pot pigmenta", "Zakaj koža na soncu porjavi?", "»porjavitev«, »melanin«.", "melanin",
           ("Celice.", "Melanociti v bazalni plasti."),
           ("Proces.", "UV spodbudi nastanek melanina, prenos v keratinocite."),
           ("Namen.", "Zaščita jedra celic pred UV."))),
       D("Funkcije in tipi kože", "Zaščita, termoregulacija, tipi.", """
Funkcije: zaščita (mehanska, kemična, UV, mikroorganizmi), termoregulacija, čutila, izločanje, sinteza vitamina D, zaloga.

| Tip | Znaki | Nega |
| normalna | gladka, rožnata, drobne pore | ohranjanje |
| suha | malo loja, napeta, luščenje | lipidi, V/O |
| mastna | sijaj, razširjene pore, komedoni | čiščenje, lahke O/V, gel |
| mešana | T-cona mastna, lica normalna/suha | različna nega con |
| občutljiva | rdečica, pekoč občutek | brez dišav, pomirjevalne snovi |""",
         T("Določi tip kože", "Stranka ima svetleče čelo in nos, lica pa so napeta. Tip kože in nega?", "»tip kože«.", "tip kože",
           ("Znaki.", "T-cona mastna, lica suha."),
           ("Tip.", "Mešana koža."),
           ("Nega.", "Gel na T-cono, bogatejša krema na lica.")))]),

    P(2, "koz_kozne_bolezni", "Spremembe in bolezni kože", "Eflorescence, akne, rozacea, ekcem, luskavica, okužbe, pigmentne spremembe, nevusi.",
      "Kozmetik mora prepoznati spremembe, ki sodijo k zdravniku, in kontraindikacije za postopke.",
      ["poimenuje primarne in sekundarne eflorescence,", "pozna akne, rozacejo, ekcem, luskavico, glivične, bakterijske in virusne okužbe,", "prepozna sumljiva znamenja (ABCDE) in kontraindikacije za kozmetično obravnavo."],
      "1. in 2. del pole, ustni izpit.",
      ["Obravnavaš kožo z virusno okužbo (herpes, bradavice) brez zaščite in napotitve.", "Rozacejo zdraviš kot akne z agresivnim pilingom.", "Pri sumljivem znamenju ne napotiš k dermatologu."],
      [D("Eflorescence in akne", "Opis sprememb.", """
| Primarne | Sekundarne |
| makula (lisa) | luska |
| papula (vozlič) | krasta |
| pustula (gnojni mehurček) | erozija, ulkus |
| vezikula, bula (mehurček) | brazgotina |
| urtika (koprivnica) | lihenifikacija |

**Akne**: povečano izločanje loja, zamašitev (komedoni odprti in zaprti), bakterija C. acnes, vnetje (papule, pustule, ciste). Nega: blago čiščenje, BHA, nekomedogeni izdelki; hude oblike k dermatologu.""",
         T("Opiši spremembo", "Na licu so rdeči vozliči in gnojni mehurčki ter črne pike. Opiši in svetuj.", "»opiši«, »akne«.", "eflorescence; akne",
           ("Eflorescence.", "Papule, pustule, odprti komedoni."),
           ("Stanje.", "Vnetne akne."),
           ("Ukrep.", "Blaga nega, brez stiskanja vnetij; pri hujši obliki dermatolog."))),
       D("Druge bolezni in kontraindikacije", "Kdaj ne obravnavamo.", """
- **rozacea**: rdečica, razširjene žilice; izogibaj se vročini, alkoholu, agresivnim pilingom,
- **atopijski ekcem**: suha, srbeča koža; emolienti,
- **luskavica**: ostro omejene rdeče lehe s srebrnimi luskami, ni nalezljiva,
- **okužbe**: impetigo (bakterijska), herpes, bradavice (virusne), tinea (glivična) – **kontraindikacija**, nalezljivo,
- **znamenja ABCDE**: Asimetrija, Robovi nepravilni, Barva neenakomerna, Diameter > 6 mm, Evolucija (spreminjanje) → dermatolog.""",
         T("Kontraindikacija", "Stranka ima ob prihodu na obrazno nego svež herpes. Kako ravnaš?", "»kontraindikacija«.", "herpes; kontraindikacija",
           ("Prepoznaj.", "Virusna, nalezljiva okužba."),
           ("Odločitev.", "Nege obraza ne izvedeš (ali izpustiš področje, odvisno od navodil), termin prestaviš."),
           ("Higiena in nasvet.", "Razkuževanje, nasvet za lekarno ali zdravnika.")))]),

    P(3, "koz_somatologija", "Somatologija", "Celica, tkiva, kosti in mišice obraza, krvni in limfni obtok, živčevje, hormoni.",
      "Poznavanje telesa je potrebno za masažo, limfno drenažo in razumevanje sprememb kože.",
      ["pozna celico, tkiva in organske sisteme,", "pozna kosti in mišice glave in vratu ter smeri masaže,", "razloži krvni in limfni obtok ter vpliv hormonov na kožo."],
      "1. del pole in ustni izpit.",
      ["Limfno drenažo izvajaš proti bezgavkam napačno (smer je proti bezgavkam).", "Zamenjaš mimične in žvečne mišice.", "Hormonske spremembe (puberteta, nosečnost) ne povežeš s kožo."],
      [D("Gibala in mišice obraza", "Kosti, mimične mišice.", """
Kosti obraza: čelnica, nosnici, ličnici, zgornja in spodnja čeljustnica. **Mimične mišice** so pritrjene v kožo in ustvarjajo izraze ter gube:

| Mišica | Gib | Guba |
| čelna (frontalis) | dvig obrvi | vodoravne čelne gube |
| krožna očesna (orbicularis oculi) | zapiranje oči | »vranje nožice« |
| mrščilka obrvi (corrugator) | mrščenje | navpične gube med obrvmi |
| krožna ustna (orbicularis oris) | stiskanje ustnic | gube nad ustnico |
| velika ličnična (zygomaticus) | smeh | nazolabialna guba |

Žvečne mišice (masseter, temporalis) premikajo spodnjo čeljust.""",
         T("Poveži mišico in gubo", "Katera mišica povzroča navpične gube med obrvmi?", "»mišica«, »guba«.", "mimične mišice",
           ("Gib.", "Mrščenje obrvi."),
           ("Mišica.", "Mrščilka obrvi (corrugator supercilii)."),
           ("Masaža.", "Gladilni gibi navzgor in navzven."))),
       D("Obtok, živčevje, hormoni", "Krvni in limfni sistem.", """
- **krvni obtok**: srce, arterije, kapilare (prehrana kože), vene; rdečica ob razširitvi žil,
- **limfni sistem**: limfne žile in bezgavke (vrat, pod čeljustjo, za ušesi); limfna drenaža z rahlimi gibi **v smeri proti bezgavkam**, zmanjšuje otekline,
- **živčevje**: obrazni živec (mimika), trovejni živec (občutki),
- **hormoni**: androgeni povečajo izločanje loja (akne v puberteti), estrogeni vplivajo na vlažnost in elastičnost, v nosečnosti pigmentacije (melazma), menopavza – tanjša, suha koža.""",
         T("Limfna drenaža obraza", "Opiši smer gibov pri limfni drenaži obraza.", "»limfna drenaža«.", "limfa",
           ("Začetek.", "Najprej sprostiš bezgavke na vratu (nad ključnico)."),
           ("Smer.", "Od sredine obraza navzven in navzdol proti bezgavkam."),
           ("Tehnika.", "Rahli, ritmični, krožni pritiski, brez drsenja.")))]),

    P(3, "koz_kozmetologija", "Splošna kozmetologija", "Higiena in razkuževanje, analiza kože, obrazna nega, masaža, depilacija, nega rok in nog, aparaturna kozmetika.",
      "Kozmetični postopki od sprejema stranke do svetovanja za domačo nego.",
      ["pozna higienske zahteve, razkuževanje in sterilizacijo pripomočkov,", "izvede analizo kože in načrtuje obrazno nego,", "pozna masažne prijeme, metode depilacije, nego rok in nog ter aparaturne postopke."],
      "2. del pole (načrt nege) in ustni izpit.",
      ["Pripomočke samo pobrišeš (potrebno razkuževanje ali sterilizacija).", "Pri depilaciji z voskom vlečeš v smeri rasti dlak.", "Aparaturni postopek brez preverjanja kontraindikacij (srčni spodbujevalnik)."],
      [D("Higiena in obrazna nega", "Potek nege.", """
**Higiena**: umivanje in razkuževanje rok, rokavice, enkratni pripomočki, razkuževanje površin, **sterilizacija** kovinskih instrumentov (avtoklav), zaščita pred okužbami s krvjo (HIV, hepatitis).

## Potek obrazne nege

- anamneza in **analiza kože** (lupa, Woodova lučka),
- odstranjevanje ličil in čiščenje, tonik,
- piling, para ali obkladek, čiščenje komedonov,
- masaža (gladenje – effleurage, gnetenje – petrissage, trkanje, vibracije),
- maska po tipu kože, nega, zaščita,
- svetovanje za domačo nego.""",
         T("Načrtuj nego", "Stranka 45 let, normalna do suha koža, drobne gube. Načrtuj obrazno nego.", "»načrtuj nego«.", "obrazna nega",
           ("Analiza.", "Starajoča se, rahlo suha koža."),
           ("Postopek.", "Blago čiščenje, encimski piling, masaža, vlažilna/lifting maska."),
           ("Domača nega.", "Serum s hialuronsko kislino, krema s peptidi, SPF."))),
       D("Telo, roke in noge, aparature", "Depilacija, manikura, pedikura, aparati.", """
| Postopek | Ključno |
| depilacija z voskom | nanos v smeri rasti, odstranitev **proti smeri rasti** |
| sladkorna pasta | odstranitev v smeri rasti |
| manikura, pedikura | namakanje, obtikanje kožice, oblikovanje nohtov (na nogah ravno), razkuževanje |
| aparati | galvanski tok (iontoforeza), visokofrekvenčni tok, ultrazvok, mikrodermabrazija |

**Kontraindikacije za aparature**: srčni spodbujevalnik, nosečnost, kovinski vsadki, epilepsija, odprte rane, okužbe.""",
         T("Pedikura pri sladkornem bolniku", "Na kaj paziš pri pedikuri pri stranki s sladkorno boleznijo?", "»diabetično stopalo«.", "pedikura",
           ("Tveganje.", "Slabša prekrvavitev in občutljivost, počasno celjenje."),
           ("Ukrepi.", "Brez rezil in ostrih instrumentov, previdno pilenje, pregled ran."),
           ("Napotitev.", "Rane ali vnetja → zdravnik ali medicinska pedikura.")))]),
]
