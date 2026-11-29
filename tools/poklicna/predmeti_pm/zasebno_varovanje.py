# Zasebno varovanje kot drugi predmet poklicne mature (tehnik varovanja), po predmetnem izpitnem
# katalogu: pisni izpit (1. del 30 točk naloge kratkih odgovorov, 2. del 40 točk strukturirane
# naloge ob primeru) 70 %, ustni izpit 30 %.
from predmeti_pm import P, D, T

PREDMET = dict(
    ime="Zasebno varovanje",
    rod="zasebnega varovanja",
    osnova="sociologija",
    opis="Zasebno varovanje kot drugi predmet poklicne mature za tehnike varovanja: nacionalna varnost in zasebno varovanje, pooblastila varnostnika, kazniva dejanja, komuniciranje in poročanje, tehnično varovanje, varnost in zdravje pri delu, prva pomoč ter varstvo pred požarom.",
    kartica="Drugi predmet za tehnike varovanja: pooblastila varnostnika, kazniva dejanja, tehnično varovanje, požarna varnost, prva pomoč.",
    sklopi={
        1: ("Varovanje ljudi in premoženja", "Nacionalna varnost, zakonodaja, pooblastila, kazniva dejanja."),
        2: ("Komuniciranje in tehnično varovanje", "Etika, poročanje, alarmni sistemi, video nadzor, kontrola pristopa."),
        3: ("Varnost in zaščita", "Varnost in zdravje pri delu, prva pomoč, varstvo pred požarom."),
    },
    meta=[("2", "Dela pisnega izpita"), ("70 %", "Pisno"), ("30 %", "Ustno"), ("2.", "Predmet PM")],
    izpit=[
        "Zasebno varovanje je <strong>drugi predmet</strong> poklicne mature v programu <strong>tehnik varovanja</strong>. Pisni izpit šteje <strong>70 %</strong>, ustni <strong>30 %</strong>.",
        "Pisni izpit ima <strong>dva dela</strong>: 1. del (30 točk) naloge kratkih odgovorov iz vseh področij, 2. del (40 točk) strukturirane naloge ob opisu varnostnega dogodka (pravna podlaga, ukrepi, poročilo).",
        "<strong>Ustni izpit</strong> (30 %): vprašanja ob primeru iz prakse varovanja, pogosto s pravilno uporabo pooblastil in postopkom.",
    ],
    pole_opis="Vadbene pole v zgradbi poklicne mature: naloge kratkih odgovorov in strukturirane naloge ob varnostnem dogodku.",
    katalog=("Predmetni izpitni katalog za poklicno maturo, zasebno varovanje", "https://www.ric.si/poklicna-matura/predmeti/drugi-predmet/"),
    dodatek="",
)

POGLAVJA = [
    P(1, "zav_varnost", "Nacionalna varnost in zasebno varovanje", "Sistem nacionalne varnosti, mesto zasebnega varovanja, Zakon o zasebnem varovanju, oblike varovanja, licence in nadzor.",
      "Zasebno varovanje dopolnjuje policijo, a ima ožja pooblastila.",
      ["pozna podsisteme nacionalne varnosti in mesto zasebnega varovanja v njem,", "pozna oblike zasebnega varovanja in pogoje za opravljanje dela,", "loči naloge policije in varnostnika."],
      "1. in 2. del pisnega izpita, ustni izpit.",
      ["Varnostniku pripišeš policijska pooblastila (npr. hišno preiskavo).", "Pozabiš, da delo opravlja le ob veljavni licenci družbe in službeni izkaznici.", "Interno varovanje zamenjaš z zasebnim varovanjem kot storitvijo."],
      [D("Sistem nacionalne varnosti", "Kje je zasebno varovanje.", """
Podsistemi **nacionalne varnosti**: obrambni (Slovenska vojska), notranja varnost (policija), zaščita in reševanje, obveščevalno-varnostni, **zasebna varnost** (zasebno varovanje, detektivska dejavnost, občinsko redarstvo).

Zakonska podlaga: **Zakon o zasebnem varovanju (ZZasV-1)**, nadzor izvaja ministrstvo za notranje zadeve in policija; zbornica za zasebno varovanje.

Oblike: **varovanje ljudi in premoženja** (fizično), **varovanje prireditev** (redarska služba), **varovanje z varnostno-nadzornim centrom**, **prevoz in prenos gotovine**, **načrtovanje sistemov tehničnega varovanja**, **varovanje oseb (telesno varovanje)**.""",
         T("Loči pristojnost", "Na varovanem objektu varnostnik opazi vlomilca, ki pobegne. Kdo preiskuje kaznivo dejanje?", "»pristojnost«.", "policija; varnostnik",
           ("Varnostnik.", "Zavaruje kraj, obvesti policijo, zapiše opažanja."),
           ("Policija.", "Preiskuje kaznivo dejanje in išče storilca.")))
       , D("Pogoji za delo varnostnika", "Usposobljenost, izkaznica, ravni.", """
- **varnostnik**: polnoletnost, državljanstvo EU, ustrezna izobrazba, nacionalna poklicna kvalifikacija, zdravstvena zmožnost, ni bil obsojen za določena kazniva dejanja,
- **službena izkaznica** in **predpisana uniforma** z znakom družbe,
- druge ravni in vloge: **varnostnik nadzornik**, **varnostni menedžer**, **telesni stražar** (varovanje oseb), **receptor**, **operater v varnostno-nadzornem centru**,
- družba potrebuje **licenco** za posamezno obliko varovanja.""",
         T("Preveri pogoje", "Kandidat ima 17 let in se želi zaposliti kot varnostnik. Ali lahko?", "»pogoji«.", "pogoji; varnostnik",
           ("Pogoj.", "Polnoletnost."),
           ("Sklep.", "Ne; počakati mora na 18 let in pridobiti NPK.")))]),

    P(1, "zav_pooblastila", "Pooblastila varnostnika", "Opozorilo, ustna odredba, ugotavljanje istovetnosti, površinski pregled, zadržanje osebe, uporaba fizične sile, sredstev za vklepanje in plinskega razpršilca.",
      "Pravilna in sorazmerna uporaba pooblastil je najpogostejša snov izpita.",
      ["pozna pooblastila varnostnika po zakonu,", "pozna pogoje in postopek za vsako pooblastilo,", "uporablja načelo sorazmernosti in poroča o uporabi."],
      "predvsem 2. del pisnega izpita in ustni izpit.",
      ["Osebo zadržiš dlje, kot je treba do prihoda policije.", "Fizično silo uporabiš brez predhodnega opozorila, čeprav je bilo možno.", "Pregled prtljage opraviš proti volji osebe."],
      [D("Pooblastila", "Kaj sme varnostnik.", """
| Pooblastilo | Kdaj |
| opozorilo, ustna odredba | ob kršitvi reda na varovanem območju |
| ugotavljanje istovetnosti | ob vstopu ali kršitvi (osebni dokument) |
| varnostni (površinski) pregled oseb, vozil, prtljage | ob vstopu na varovano območje, s privolitvijo |
| preprečitev vstopa ali zahteva po odhodu | ko oseba ne izpolnjuje pogojev ali krši red |
| zadržanje osebe | zaloti pri kaznivem dejanju, ki se preganja po uradni dolžnosti, do prihoda policije |
| fizična sila, sredstva za vklepanje in vezanje, plinski razpršilec | samoobramba, prepreči napad ali beg zadržane osebe |

> **Načelo sorazmernosti**: izbere se najmilejše sredstvo, ki še doseže namen; po uporabi sile pisno poročilo in obvestilo policiji.""",
         T("Izberi pooblastilo", "V trgovini varnostnik zaloti osebo, ki skrije v jakno parfum in gre mimo blagajne. Kaj stori?", "»postopek«, »pooblastilo«.", "zadržanje; sorazmernost",
           ("Ustavitev.", "Osebo ustavi, se predstavi, pove razlog."),
           ("Zadržanje.", "Če gre za kaznivo dejanje tatvine, osebo zadrži in takoj obvesti policijo."),
           ("Poročilo.", "Zapiše dogodek, predmet izroči policiji.")))
       , D("Uporaba sile in poročanje", "Postopek po uporabi.", """
Sila je dopustna samo, kadar oseba **napada** varnostnika ali drugega, se **upira zadržanju** ali poskuša **pobegniti**. Prej mora praviloma **opozoriti**. Prepovedano je ponižujoče ravnanje.

Po uporabi: **prva pomoč** poškodovanemu, **obvestilo policiji**, **pisno poročilo** (kdo, kdaj, kje, zakaj, katero sredstvo, posledice, priče) nadzorniku in v predpisanem roku.""",
         T("Napiši poročilo", "Varnostnik je uporabil plinski razpršilec proti osebi, ki ga je napadla z nožem. Kaj mora vsebovati poročilo?", "»poročilo«.", "poročilo; uporaba sile",
           ("Okoliščine.", "Čas, kraj, potek napada, opozorilo."),
           ("Sredstvo in posledice.", "Plinski razpršilec, poškodbe, prva pomoč."),
           ("Obveščanje.", "Policija, nadzornik, priče.")))]),

    P(1, "zav_kazniva_dejanja", "Kazniva dejanja in prekrški", "Razlika med kaznivim dejanjem in prekrškom, silobran in skrajna sila, kazniva dejanja zoper premoženje, ravnanje na kraju dejanja.",
      "Varnostnik mora vedeti, kdaj gre za kaznivo dejanje in kako zavaruje kraj.",
      ["loči kaznivo dejanje, prekršek in kršitev reda,", "pozna silobran in skrajno silo,", "pozna ravnanje na kraju kaznivega dejanja."],
      "1. in 2. del pisnega izpita, ustni izpit.",
      ["Tatvino zamenjaš z ropom (rop vključuje silo ali grožnjo).", "Kraj dejanja pospravljaš pred prihodom policije.", "Silobran uporabiš, ko je napad že končan."],
      [D("Vrste dejanj", "Kazensko pravo za varnostnika.", """
- **kaznivo dejanje**: v **Kazenskem zakoniku (KZ-1)**, preganja ga tožilstvo, kazen zapor ali denarna kazen,
- **prekršek**: v zakonih o prekrških (javni red in mir), globa,
- **silobran**: nujna obramba pred **istočasnim** protipravnim napadom, sorazmerna,
- **skrajna sila**: odvrnitev nevarnosti, ki je ni mogoče odvrniti drugače, povzročeno zlo ni večje od grozečega.

| Dejanje | Bistvo |
| tatvina | odvzem tuje premične stvari |
| velika tatvina | z vlomom, vdorom, več oseb, večja vrednost |
| rop | odvzem s silo ali grožnjo |
| roparska tatvina | sila po tatvini, da obdrži stvar |
| poškodovanje tuje stvari | uničenje, poškodovanje |""",
         T("Opredeli dejanje", "Oseba vzame torbico s police in, ko jo varnostnik ustavi, ga odrine in steče. Katero dejanje?", "»opredeli«.", "roparska tatvina",
           ("Najprej.", "Tatvina."),
           ("Nato.", "Sila, da obdrži stvar."),
           ("Sklep.", "Roparska tatvina.")))
       , D("Kraj dejanja", "Zavarovanje in obveščanje.", """
1. oceni varnost, pomagaj poškodovanim (112),
2. obvesti policijo (113) in nadzornika,
3. **zavaruj kraj**: nikogar ne spuščaj, nič ne premikaj, označi sledi,
4. zapiši priče, opis storilca (spol, starost, višina, oblačila, posebnosti, smer bega, vozilo),
5. ob prihodu policije predaj podatke in zapiši poročilo.""",
         T("Opis storilca", "Kako zapišeš opis storilca, ki je pobegnil?", "»opis osebe«.", "opis; storilec",
           ("Od splošnega.", "Spol, starost, višina, postava."),
           ("K posebnemu.", "Oblačila, lasje, posebna znamenja."),
           ("Beg.", "Smer, način, vozilo in registrska tablica.")))]),

    P(2, "zav_komuniciranje", "Komuniciranje, etika in evidence", "Profesionalno komuniciranje, reševanje konfliktov, etični kodeks, varstvo osebnih podatkov, evidence in poročila.",
      "Večino konfliktov varnostnik razreši z besedo, ne s silo.",
      ["uporablja tehnike profesionalnega in pomirjujočega komuniciranja,", "pozna etični kodeks in varstvo osebnih podatkov,", "vodi predpisane evidence in piše poročila."],
      "1. in 2. del pisnega izpita, ustni izpit.",
      ["V konfliktu dvigneš glas in stopiš preblizu.", "Posnetke video nadzora pokažeš znancu.", "V poročilo zapišeš mnenje namesto dejstev."],
      [D("Komuniciranje in konflikti", "Deeskalacija.", """
- **verbalno**: mirno, jasno, vljudno, kratki stavki, ime osebe, ponudi izbiro,
- **neverbalno**: varna razdalja (vsaj ena roka), odprta drža, očesni stik, roke vidne,
- **deeskalacija**: poslušaj, pokaži razumevanje, ne obtožuj, loči osebo od občinstva, kliči pomoč pravočasno,
- **etika**: zakonitost, nepristranskost, spoštovanje dostojanstva, molčečnost.""",
         T("Pomiri osebo", "Obiskovalec glasno protestira, ker ne sme vstopiti s prtljago. Kako ravnaš?", "»komuniciranje«.", "deeskalacija",
           ("Pristop.", "Mirno, varna razdalja, predstavitev."),
           ("Razlaga.", "Pojasniš pravilo in ponudiš garderobo."),
           ("Izbira.", "Odda prtljago ali ne vstopi.")))
       , D("Evidence in osebni podatki", "Kaj se zapisuje.", """
Evidence po ZZasV-1: evidenca **varovanih objektov**, **dogodkov**, **uporabe pooblastil**, **ugotavljanja istovetnosti**, **posnetkov video nadzora**. Hranijo se predpisani čas, nato se uničijo.

**Varstvo osebnih podatkov** (ZVOP-2, GDPR): podatke zbiramo le za namen, ki ga dovoljuje zakon; **video nadzor** mora biti označen z obvestilom (kdo izvaja, kontakt); posnetke hranimo omejen čas.

**Poročilo**: dejstva (kdo, kaj, kdaj, kje, kako, zakaj), kronološko, brez lastnih ocen.""",
         T("Popravi zapis", "V poročilu piše: »Pijani tip je bil nesramen.« Popravi.", "»dejstva«.", "poročilo; dejstva",
           ("Dejstva.", "Moški, okoli 40 let, je ob 22.15 vpil in zavrnil odhod."),
           ("Opažanja.", "Zaznati je bilo vonj po alkoholu, opotekal se je.")))]),

    P(2, "zav_tehnicno", "Tehnično varovanje", "Mehanska zaščita, protivlomni alarmni sistemi, video nadzor, kontrola pristopa, varnostno-nadzorni center in intervencija.",
      "Tehnika varnostniku razširi oči in ušesa.",
      ["pozna sestavne dele protivlomnega sistema in vrste javljalnikov,", "pozna video nadzorni sistem in kontrolo pristopa,", "pozna postopek ob alarmu v varnostno-nadzornem centru."],
      "1. in 2. del pisnega izpita, ustni izpit.",
      ["PIR javljalnik postaviš proti oknu na sonce (lažni alarmi).", "Ob alarmu takoj vstopiš sam v objekt.", "Mehansko zaščito izpustiš, čeprav je prva ovira."],
      [D("Alarmni sistemi", "Protivlomni sistem.", """
Sestava: **centrala**, **tipkovnica**, **javljalniki**, **sirena**, **komunikator** (prenos v VNC), napajanje z akumulatorjem.

| Javljalnik | Deluje na |
| pasivni infrardeči (PIR) | spremembo toplotnega sevanja |
| mikrovalovni, dvojni (PIR + MW) | odboj valov, manj lažnih alarmov |
| magnetni kontakt | odprtje vrat ali okna |
| javljalnik loma stekla | zvok loma |
| potresni (seizmični) | vibracije trezorja |
| tipka za napad (panik) | ročna sprožitev |

Plasti varovanja: **zunanji obod** (ograja), **lupina** objekta (vrata, okna), **notranjost** (prostor), **objekt varovanja** (trezor).""",
         T("Izberi javljalnik", "Kateri javljalnik uporabiš za okno v trgovini, da sproži alarm pred vstopom?", "»javljalnik«.", "javljalniki",
           ("Odprtje.", "Magnetni kontakt."),
           ("Razbitje.", "Javljalnik loma stekla."),
           ("Sklep.", "Kombinacija obeh varuje lupino.")))
       , D("Video nadzor, pristop in VNC", "Kamere, kartice, intervencija.", """
- **video nadzor**: kamere (fiksne, PTZ, IR za noč), snemalnik (NVR), monitorji; vidno obvestilo,
- **kontrola pristopa**: kartica, koda, biometrija; zapornica, turniket, evidenca prehodov,
- **VNC** (varnostno-nadzorni center): sprejme alarm, preveri (video, klic uporabniku), pošlje **intervencijo**, obvesti policijo.

Postopek intervencije: prihod, obhod od zunaj, ugotovitev znakov vloma, **ne vstopi sam ob znakih vloma**, obvesti VNC in policijo, zavaruj objekt.""",
         T("Ukrepaj ob alarmu", "Intervent pride ob alarmu in opazi razbito okno. Kaj stori?", "»intervencija«.", "intervencija; VNC",
           ("Ugotovitev.", "Znaki vloma."),
           ("Ukrep.", "Ne vstopi; obvesti VNC in policijo, opazuje izhode."),
           ("Nato.", "Ob prihodu policije sodeluje, zapiše poročilo.")))]),

    P(3, "zav_vzd_prva_pomoc", "Varnost in zdravje pri delu, prva pomoč", "Nevarnosti pri delu varnostnika, osebna varovalna oprema, ocena in ukrepi prve pomoči, temeljni postopki oživljanja, AED.",
      "Varnostnik je pogosto prvi na kraju nesreče.",
      ["pozna nevarnosti pri delu in osebno varovalno opremo,", "izvaja temeljne postopke oživljanja z AED,", "pozna prvo pomoč ob krvavitvah, zlomih, opeklinah in nezavesti."],
      "1. in 2. del pisnega izpita, ustni izpit.",
      ["Pozabiš na lastno varnost pred pomočjo.", "Nezavestnega, ki diha, pustiš na hrbtu.", "Pri oživljanju stisneš prsni koš premalo globoko."],
      [D("Temeljni postopki oživljanja", "TPO z AED.", """
1. **varnost** na kraju, 2. **odzivnost** (glasno ogovori, strese ramena), 3. **dihanje** (glej, poslušaj, čuti do 10 s),
4. ne diha normalno: **112** in prinesi **AED**,
5. **30 stisov** prsnega koša (5–6 cm, 100–120/min) : **2 vpiha**,
6. AED: sledi navodilom, med analizo se ne dotikaj.

Nezavesten, ki **diha**: **stabilni bočni položaj**, nadzor dihanja, 112.

| Stanje | Ukrep |
| močna krvavitev | neposreden pritisk, kompresijska obveza, po potrebi Esmarchova preveza |
| zlom | imobilizacija v najdenem položaju |
| opeklina | hlajenje z mlačno vodo 10–20 min |
| šok | položaj na hrbtu, pokrij, 112 |""",
         T("Ukrepaj ob kolapsu", "Obiskovalec se zgrudi in ne diha normalno. Opiši postopek.", "»oživljanje«.", "TPO; AED",
           ("Ocena.", "Varnost, odzivnost, dihanje."),
           ("Klic.", "112, prinesi AED."),
           ("Oživljanje.", "30 : 2 do prihoda AED in reševalcev.")))
       , D("Varnost pri delu", "Nevarnosti in zaščita.", """
Zakon o varnosti in zdravju pri delu: **izjava o varnosti z oceno tveganja**, usposabljanje, zdravniški pregledi.

Nevarnosti: napad, nočno delo in utrujenost, stres, mraz in vročina, promet, nalezljive bolezni (ostri predmeti, kri).

**Osebna varovalna oprema**: zaščitni jopič (balistični, proti vbodom), rokavice proti vbodom, odsevni jopič, zaščitna obutev, maska in rokavice za prvo pomoč.""",
         T("Izberi opremo", "Varnostnik pregleduje prtljago na koncertu. Katero zaščito potrebuje?", "»osebna varovalna oprema«.", "OVO",
           ("Ostri predmeti.", "Rokavice proti vbodom."),
           ("Vidnost.", "Odsevni jopič."),
           ("Napad.", "Po oceni tveganja zaščitni jopič.")))]),

    P(3, "zav_pozar", "Varstvo pred požarom", "Gorenje in požarni trikotnik, razredi požarov, gasilniki, ravnanje ob požaru, evakuacija, požarni red.",
      "Požarna varnost je del vsakodnevnega obhoda.",
      ["pozna pogoje za gorenje in načine gašenja,", "izbere pravi gasilnik za razred požara,", "pozna ravnanje ob požaru in evakuacijo."],
      "1. in 2. del pisnega izpita, ustni izpit.",
      ["Električno napravo pod napetostjo gasiš z vodo.", "Gorečo mast v ponvi gasiš z vodo.", "Ob evakuaciji uporabiš dvigalo."],
      [D("Gorenje in gasilniki", "Trikotnik in razredi.", """
**Požarni trikotnik**: gorljiva snov, kisik, toplota (+ verižna reakcija). Gašenje: **ohlajanje**, **dušenje**, **odstranjevanje** gorljive snovi, **prekinitev** reakcije.

| Razred | Gorivo | Gasilo |
| A | trdne snovi (les, papir) | voda, prah ABC, pena |
| B | tekočine (bencin, olje) | pena, prah, CO<sub>2</sub> |
| C | plini | prah (najprej zapri dovod) |
| D | kovine | posebni prah |
| F | jedilna olja in masti | gasilnik F, pokrov |

Električne naprave: **CO<sub>2</sub>** ali prah, na varni razdalji.""",
         T("Izberi gasilnik", "V strežniški sobi gori računalnik. S čim gasiš?", "»gasilno sredstvo«.", "gasilniki; elektrika",
           ("Vir.", "Električna naprava."),
           ("Izbira.", "CO<sub>2</sub>, ki ne pušča ostankov in ne prevaja."),
           ("Najprej.", "Izklopi napajanje, če je varno.")))
       , D("Ravnanje ob požaru in evakuacija", "Požarni red.", """
1. **alarm**: ročni javljalnik, klic **112**,
2. **gasi** začetni požar, če je varno,
3. **evakuacija** po označenih poteh, brez dvigala, zapiraj vrata, pomagaj gibalno oviranim,
4. **zbirno mesto**, štetje oseb, poročilo gasilcem.

**Požarni red** določa organizacijo, poti, odgovorne osebe; varnostnik pri obhodu preverja proste evakuacijske poti, gasilnike, zaprta požarna vrata, javljalnike.""",
         T("Vodi evakuacijo", "Med obhodom zazvoni požarni alarm v trgovskem centru. Kaj storiš?", "»evakuacija«.", "evakuacija; požarni red",
           ("Preveri.", "Prek centrale lokacijo, potrdi požar."),
           ("Klic in evakuacija.", "112, usmerjaš ljudi k izhodom, brez dvigal."),
           ("Zbirno mesto.", "Štetje, predaja informacij gasilcem.")))]),
]
