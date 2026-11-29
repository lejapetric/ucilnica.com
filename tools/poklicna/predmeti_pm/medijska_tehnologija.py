# Medijska in grafična tehnologija kot drugi predmet poklicne mature (medijski tehnik, grafični
# tehnik), po predmetnem izpitnem katalogu: 1. del pisnega izpita 20 točk, 2. del 50 točk,
# ustni izpit 30 točk.
from predmeti_pm import P, D, T

PREDMET = dict(
    ime="Medijska in grafična tehnologija",
    rod="medijske in grafične tehnologije",
    osnova="umetnostna_zgodovina",
    opis="Medijska in grafična tehnologija kot drugi predmet poklicne mature za medijske in grafične tehnike: komuniciranje in mediji, svetloba, barva in zvok, tehnološki proces, tipografija, formati, vektorska in bitna grafika, prelom, splet in avdiovizualna produkcija.",
    kartica="Drugi predmet za medijske in grafične tehnike: barve, tipografija, grafika, prelom, tisk, splet in video.",
    sklopi={
        1: ("Mediji, svetloba, barva in zvok", "Komuniciranje, mediji, barvni modeli in zvok."),
        2: ("Grafična priprava", "Tipografija, formati, vektorska in bitna grafika, rastriranje, prelom."),
        3: ("Produkcija", "Tehnološki proces, tisk, kalkulacija, splet in avdiovizualna produkcija."),
    },
    meta=[("1", "Izpitna pola"), ("20 + 50", "Točk pisno"), ("30", "Točk ustno"), ("2.", "Predmet PM")],
    izpit=[
        "Medijska in grafična tehnologija je <strong>drugi predmet</strong> poklicne mature v programih <strong>medijski tehnik</strong> in <strong>grafični tehnik</strong>. Izpit ima pisni (70 točk) in ustni del (30 točk).",
        "Pisna pola ima <strong>1. del</strong> (20 točk) s krajšimi nalogami in <strong>2. del</strong> (50 točk) s strukturiranimi nalogami: izračuni (ločljivost, velikost datotek, formati, kalkulacija), tipografske in barvne odločitve, potek izdelave. Dovoljeno je žepno računalo.",
        "<strong>Ustni izpit</strong>: tri vprašanja, pogosto ob tiskovini, spletni strani ali videu.",
    ],
    pole_opis="Vadbene pole v zgradbi poklicne mature: 1. del (20 točk) in 2. del s strukturiranimi nalogami (50 točk).",
    katalog=("Predmetni izpitni katalog za poklicno maturo, medijska in grafična tehnologija", "https://www.ric.si/poklicna-matura/predmeti/drugi-predmet/"),
    dodatek=" Dovoljeno je žepno računalo.",
)

POGLAVJA = [
    P(1, "med_komuniciranje", "Komuniciranje in mediji", "Komunikacijski model, vrste medijev, množični mediji, digitalni mediji, avtorske pravice.",
      "Mediji so kanali, po katerih sporočila dosežejo občinstvo.",
      ["opiše komunikacijski model in vrste komuniciranja,", "razvrsti medije (tiskani, elektronski, digitalni) in pozna njihove lastnosti,", "pozna avtorske pravice in licence (Creative Commons)."],
      "1. del pole in ustni izpit.",
      ["Sliko s spleta uporabiš brez preverjanja licence.", "Ciljne publike ne opredeliš.", "Lastniške in odprte licence zamenjaš."],
      [D("Komunikacija in mediji", "Model, vrste.", """
**Komunikacijski model**: pošiljatelj – kodiranje – sporočilo – kanal (medij) – dekodiranje – prejemnik – povratna informacija; šum moti prenos.

| Medij | Lastnosti |
| tiskani (časopis, revija, plakat, knjiga) | trajen, otipljiv, omejen doseg |
| radio, televizija | hiter, množičen, enosmeren |
| splet, družbena omrežja | interaktiven, ciljno usmerjen, merljiv |
| zunanji (jumbo plakati, digitalni zasloni) | lokacijski |""",
         T("Izberi medij", "Lokalni festival za mlade. Katere medije predlagaš?", "»izberi medij«, »ciljna publika«.", "mediji",
           ("Ciljna publika.", "15–25 let."),
           ("Mediji.", "Instagram, TikTok, plakati v šolah."),
           ("Utemelji.", "Mladi so na družbenih omrežjih, nizki stroški, merljivo."))),
       D("Avtorske pravice", "Zaščita del, licence.", """
Avtorsko delo je zaščiteno z nastankom (brez registracije), **moralne** pravice (priznanje avtorstva) in **materialne** (reproduciranje, distribucija) – v Sloveniji 70 let po smrti avtorja.

**Creative Commons**: BY (navedi avtorja), SA (deli pod enakimi pogoji), NC (nekomercialno), ND (brez predelav); CC0 = javna last. Pri komercialnem delu: plačljive banke fotografij, lastno gradivo, pisna dovoljenja.""",
         T("Preveri licenco", "Fotografija ima licenco CC BY-NC. Jo smeš uporabiti v plačanem oglasu?", "»licenca«.", "Creative Commons",
           ("BY.", "Navedeš avtorja."),
           ("NC.", "Prepovedana komercialna raba."),
           ("Odgovor.", "Ne; poišči drugo fotografijo ali dovoljenje avtorja.")))]),

    P(1, "med_barva_zvok", "Svetloba, barva in zvok", "Svetloba in vid, aditivno in subtraktivno mešanje, RGB, CMYK, barvni prostori, upravljanje barv, zvok in digitalizacija.",
      "Barva in zvok sta osnovni gradnik medijskih izdelkov.",
      ["razloži aditivno in subtraktivno mešanje barv ter modele RGB, CMYK, HSB, Lab,", "pozna upravljanje barv (ICC profili, kalibracija, gamut) in Pantone,", "pozna lastnosti zvoka in digitalni zapis (vzorčenje, bitna globina, formati)."],
      "1. in 2. del pole.",
      ["Tiskovino pripraviš v RGB.", "Bitno hitrost zamenjaš s frekvenco vzorčenja.", "Črno besedilo v štirih barvah (bogata črna) za drobno pisavo."],
      [D("Barve", "RGB, CMYK, upravljanje barv.", """
| Model | Mešanje | Uporaba |
| RGB | aditivno (svetloba), R+G+B = bela | zasloni, splet, video |
| CMYK | subtraktivno (pigmenti), C+M+Y ≈ črna, K za globino | tisk |
| HSB/HSL | ton, nasičenost, svetlost | izbira barv |
| Lab | neodvisen od naprave | pretvorbe med prostori |
| Pantone (spot) | posebne barve | celostne podobe |

**Gamut**: obseg barv, ki jih naprava prikaže; RGB je širši od CMYK. **Upravljanje barv**: kalibracija monitorja, **ICC profili** (npr. FOGRA39 za premazni papir), soft proof.""",
         T("Priprava barv za tisk", "Logotip je narejen v RGB z živo zeleno. Kaj narediš pred tiskom?", "»tisk«, »barvni prostor«.", "CMYK; gamut",
           ("Težava.", "Živa RGB zelena je zunaj CMYK gamuta."),
           ("Rešitev.", "Pretvorba v CMYK s pravim ICC profilom, preverba (soft proof)."),
           ("Alternativa.", "Pantone barva kot dodatna (spot) barva."))),
       D("Zvok", "Valovanje, digitalizacija.", """
Zvok je mehansko valovanje: **frekvenca** [Hz] določa višino (sluh 20 Hz–20 kHz), **amplituda** glasnost [dB].

> **Velikost nestisnjenega zvoka:** frekvenca vzorčenja · bitna globina · število kanalov · čas. Primer CD: 44,1 kHz, 16 bit, stereo.

Formati: WAV, AIFF (nestisnjeni), FLAC (brez izgub), MP3, AAC (z izgubami). **Bitna hitrost** [kbit/s] pri stisnjenih formatih.""",
         T("Velikost zvočne datoteke", "3 minute stereo, 44,1 kHz, 16 bit. Velikost v MB?", "»velikost«, »zvok«.", "digitalni zvok",
           ("Biti na sekundo.", "44 100 · 16 · 2 = 1 411 200 bit/s."),
           ("Čas.", "· 180 s = 254 016 000 bit."),
           ("V MB.", "/8 = 31,75 MB.")))]),

    P(2, "med_tipografija", "Tipografija", "Črka, pisave, klasifikacija, tipografske mere, kerning, razmik vrstic, poravnave, berljivost, hierarhija.",
      "Tipografija oblikuje besedilo tako, da je berljivo in nosi sporočilo.",
      ["pozna dele črke in klasifikacijo pisav (antikva, groteska, egiptovska, rokopisne),", "uporablja tipografske mere (pika, cicero, em) in razmike (kerning, tracking, leading),", "izbere pisave in poravnave za berljivost in hierarhijo."],
      "1. in 2. del pole, ustni izpit.",
      ["Za dolga besedila v tisku izbereš dekorativno pisavo.", "Obojestranska poravnava v ozkih stolpcih (luknje).", "Preveč različnih pisav na eni strani."],
      [D("Pisave in mere", "Klasifikacija, enote.", """
Deli črke: osnovnica, x-višina, nadpisnica (ascender), podpisnica (descender), serif, poteza.

| Skupina | Značilnost | Primer |
| antikva (serifna) | serifi, kontrast potez | Times, Garamond |
| groteska (brez serifov) | enakomerne poteze | Helvetica, Arial |
| egiptovska | močni pravokotni serifi | Rockwell |
| rokopisne, dekorativne | za naslove | |

Mere: **tipografska pika** (DTP pt = 0,3528 mm), 12 pt = 1 pica; em = velikost pisave. **Kerning** (par črk), **tracking** (cela beseda/odstavek), **leading** (razmik vrstic, ~120 % velikosti).""",
         T("Pretvori enote", "Pisava 10 pt, razmik vrstic 12 pt. Koliko vrstic gre v stolpec visok 180 mm?", "»vrstice«, »pika«.", "tipografske mere",
           ("Razmik v mm.", "12 · 0,3528 = 4,23 mm."),
           ("Število vrstic.", "180/4,23 ≈ 42,5."),
           ("Rezultat.", "42 vrstic."))),
       D("Berljivost in hierarhija", "Poravnave, dolžina vrstice.", """
- **dolžina vrstice** 45–75 znakov za udobno branje,
- poravnava: leva (najbolj berljiva), obojestranska (z deljenjem besed), sredinska (kratki naslovi), desna (izjemoma),
- **hierarhija**: naslov, podnaslov, telo, opombe – razlika v velikosti, debelini, barvi,
- kontrast besedila in ozadja, manj kot 3 družine pisav,
- vdovice in sirote (osamljene vrstice) odpravi.""",
         T("Izboljšaj stran", "Letak ima 5 pisav in obojestransko poravnan ozek stolpec z luknjami. Kaj spremeniš?", "»berljivost«.", "tipografija",
           ("Pisave.", "Največ dve (naslov in telo)."),
           ("Poravnava.", "Levo poravnano ali širši stolpec z deljenjem."),
           ("Hierarhija.", "Jasne velikosti in razmiki.")))]),

    P(2, "med_grafika_formati", "Formati, vektorska in bitna grafika", "Formati papirja A, B, C, ločljivost, vektorska in bitna slika, datotečni formati, stiskanje, rastriranje.",
      "Pravilni formati in ločljivost zagotovijo kakovosten izdelek.",
      ["pozna standardne formate papirja in izračuna mere,", "loči vektorsko in bitno grafiko ter izračuna ločljivost in velikost datoteke,", "pozna datotečne formate, stiskanje in rastriranje v tisku (lpi, kot rastra)."],
      "2. del pole (izračuni) in ustni izpit.",
      ["Za tisk uporabiš sliko 72 ppi.", "Logotip shraniš kot JPG namesto vektorsko.", "Ppi in lpi zamenjana."],
      [D("Formati in ločljivost", "A-vrsta, ppi.", """
**Formati A**: A0 = 1 m² (841 × 1189 mm), vsak naslednji je polovica: A4 = 210 × 297 mm, A5 = 148 × 210 mm, A3 = 297 × 420 mm. Razmerje stranic 1 : √2. B (večji, plakati), C (kuverte, C5 za A5/prepognjen A4).

> **Potrebni piksli** = velikost [inch] · ločljivost [ppi]; 1 inch = 2,54 cm. Tisk 300 ppi, splet glede na zaslon.

**Bitna (rastrska)** slika: mreža pikslov, izgubi kakovost pri povečavi (JPG, PNG, TIFF). **Vektorska**: matematični opis, poljubno povečljiva (SVG, AI, EPS, PDF) – logotipi, ikone.""",
         T("Ločljivost za tisk", "Fotografija bo natisnjena v velikosti 15 × 10 cm pri 300 ppi. Koliko pikslov potrebuješ?", "»ločljivost«, »tisk«.", "ppi",
           ("V inčih.", "15/2,54 = 5,91; 10/2,54 = 3,94."),
           ("Piksli.", "5,91 · 300 ≈ 1772; 3,94 · 300 ≈ 1181."),
           ("Rezultat.", "Vsaj 1772 × 1181 px."))),
       D("Datoteke in rastriranje", "Formati, stiskanje, raster.", """
| Format | Lastnost |
| JPG | izgubno stiskanje, fotografije |
| PNG | brez izgub, prosojnost, splet |
| TIFF | brez izgub, tisk |
| SVG | vektor za splet |
| PDF/X | standard za oddajo v tisk |

**Rastriranje**: tiskarski stroj ne more tiskati sivin, zato tone razdeli v rastrske pike. **Linijatura** [lpi]: časopis 85–100, revije 150, umetniški tisk 175+. Pravilo: ppi ≈ 2 · lpi. AM raster (spremenljiva velikost pik), FM (stohastični). Koti rastra CMYK različni (npr. 15°, 75°, 0°, 45°), da ni moire.""",
         T("Velikost datoteke", "Slika 3000 × 2000 px, 24-bitna RGB, nestisnjena. Velikost v MB?", "»velikost datoteke«.", "bitna slika",
           ("Piksli.", "6 000 000."),
           ("Bajti.", "· 3 = 18 000 000 B."),
           ("MB.", "≈ 17,2 MiB (18 MB).")))]),

    P(2, "med_prelom", "Prelom in priprava za tisk", "Oblikovna mreža, robovi, stolpci, matrice strani, slogi, porezava, oddaja PDF, preflight.",
      "Prelom združi besedilo in slike v strani, pripravljene za tisk ali digitalno objavo.",
      ["uporablja oblikovno mrežo, robove, stolpce in matrične strani,", "uporablja odstavčne in znakovne sloge,", "pripravi dokument za tisk (porezava, rezalne oznake, PDF/X, preflight)."],
      "2. del pole in ustni izpit.",
      ["Pozabiš 3 mm porezave pri slikah do roba.", "Besedilo preblizu roba reza.", "Slike povezane v nizki ločljivosti."],
      [D("Oblikovanje strani", "Mreža, matrice, slogi.", """
- **oblikovna mreža**: stolpci, medstolpčni razmik, osnovnična mreža za poravnavo vrstic,
- **robovi**: notranji (pri vezavi), zunanji, zgornji, spodnji,
- **matrične strani**: ponavljajoči se elementi (glava, številka strani),
- **slogi** odstavkov in znakov za doslednost,
- belina, poravnava elementov, bralna pot (Z, F vzorec).""",
         T("Načrtuj revijo", "Postavi mrežo za revijo A4.", "»oblikovna mreža«.", "prelom",
           ("Robovi.", "Notranji 15 mm, zunanji 12 mm, zgoraj 15, spodaj 20 mm."),
           ("Stolpci.", "3 stolpci, razmik 5 mm."),
           ("Matrica.", "Številka strani in naslov rubrike na matrični strani."))),
       D("Priprava za tisk", "Porezava, PDF, preflight.", """
- **porezava (bleed)** 3 mm čez rob za elemente do roba,
- **varni rob** 3–5 mm znotraj reza za besedilo,
- rezalne oznake, barvna kontrolna lestvica,
- slike CMYK, 300 ppi, pisave vgrajene,
- izvoz **PDF/X-1a** ali **PDF/X-4**,
- **preflight**: preverjanje ločljivosti, barv, pisav, porezave pred oddajo.""",
         T("Pripravi letak", "Letak A5 s fotografijo do roba. Mere dokumenta s porezavo?", "»porezava«.", "porezava",
           ("Format.", "148 × 210 mm."),
           ("Porezava.", "+3 mm na vsaki strani."),
           ("Rezultat.", "154 × 216 mm.")))]),

    P(3, "med_tehnoloski_proces", "Tehnološki proces, tisk in kalkulacija", "Faze izdelave, tiskarske tehnike (ofset, digitalni, sito, flekso, globoki), papir, dodelava, kalkulacija, trženje.",
      "Od naročila do končne tiskovine in njene cene.",
      ["opiše faze grafičnega procesa (priprava, tisk, dodelava),", "primerja tiskarske tehnike in izbere ustrezno,", "pozna papir (gramatura, smer vlaken), dodelavo in izdela preprosto kalkulacijo."],
      "2. del pole (izbira tehnike, kalkulacija) in ustni izpit.",
      ["Za 50 izvodov izbereš ofset (dragi pripravljalni stroški).", "Gramaturo zamenjaš z debelino.", "Kalkulacija brez stalnih stroškov priprave."],
      [D("Tiskarske tehnike", "Ofset, digitalni, sito, flekso, globoki.", """
| Tehnika | Načelo | Uporaba |
| ofset | ploski tisk, posredno prek gumijastega valja | naklade od ~1000, knjige, revije |
| digitalni | brez tiskovne forme | majhne naklade, personalizacija |
| sitotisk | barva skozi sito | tekstil, steklo |
| fleksotisk | visoki tisk, prožna forma | embalaža |
| globoki tisk | barva v vdolbinah | velike naklade revij, embalaža |

Papir: **gramatura** [g/m²], premazni/nepremazni, smer vlaken (pregib vzporedno z vlakni). Dodelava: rezanje, zgibanje, vezava (spenjanje, lepljenje, šivanje), plastificiranje, lak, izsekovanje.""",
         T("Izberi tehniko", "Naročnik želi 200 vizitk z imeni različnih zaposlenih. Katera tehnika?", "»izberi tehniko«.", "tisk",
           ("Naklada.", "Majhna."),
           ("Posebnost.", "Različna imena (personalizacija)."),
           ("Izbira.", "Digitalni tisk."))),
       D("Kalkulacija", "Stalni in spremenljivi stroški.", """
> **Cena naklade** = stalni stroški (priprava, plošče, nastavitev) + spremenljivi (papir, barva, tisk na pol) · količina. **Cena na izvod** = cena naklade / naklada.

Pri ofsetu stalni stroški veliki, spremenljivi majhni → z naklado cena na izvod hitro pada. Pri digitalnem obratno. **Prelomna naklada**: kjer sta skupna stroška enaka.""",
         T("Prelomna naklada", "Ofset: 300 € priprava + 0,05 € na izvod; digitalni: 0,35 € na izvod. Pri kateri nakladi sta enaka?", "»primerjaj«, »naklada«.", "kalkulacija",
           ("Enačba.", "300 + 0,05 n = 0,35 n."),
           ("Rešitev.", "300 = 0,30 n → n = 1000."),
           ("Sklep.", "Nad 1000 izvodov je cenejši ofset.")))]),

    P(3, "med_splet_av", "Splet in avdiovizualna produkcija", "HTML, CSS, CMS, odzivno oblikovanje, UX, SEO, video (ločljivost, fps, kodeki), snemanje, montaža.",
      "Digitalni mediji: spletne strani in video.",
      ["pozna zgradbo spletne strani (HTML, CSS), CMS sisteme in odzivno oblikovanje,", "pozna načela uporabniške izkušnje, dostopnosti in SEO,", "pozna video parametre (ločljivost, fps, razmerje, kodeki, bitna hitrost) in faze AV produkcije."],
      "1. in 2. del pole, ustni izpit.",
      ["Slike za splet v polni ločljivosti (počasno nalaganje).", "Fps zamenjaš z ločljivostjo.", "Snemanje brez scenarija in snemalne knjige."],
      [D("Splet", "HTML, CSS, CMS, UX.", """
- **HTML** določa vsebino in zgradbo, **CSS** videz, **JavaScript** interaktivnost,
- **CMS** (WordPress, Joomla): urejanje vsebin brez programiranja, predloge, vtičniki,
- **odzivno oblikovanje**: mobile first, prilagodljive mreže, medijske poizvedbe,
- **UX/UI**: jasna navigacija, hitro nalaganje, kontrast, dostopnost (alt besedila),
- **SEO**: naslovi, opisi, ključne besede, hitrost, kakovostna vsebina,
- slike za splet: WebP/JPG, stisnjene, ustrezne velikosti.""",
         T("Pripravi sliko za splet", "Fotografija 6000 × 4000 px (8 MB) za spletno galerijo. Kaj narediš?", "»optimizacija«, »splet«.", "splet",
           ("Velikost.", "Pomanjšaj na ~1920 px širine."),
           ("Format in stiskanje.", "WebP ali JPG kakovost ~80 %, sRGB."),
           ("Dostopnost.", "Alt besedilo, smiselno ime datoteke."))),
       D("Avdiovizualna produkcija", "Video in faze dela.", """
Faze: **predprodukcija** (ideja, scenarij, snemalna knjiga – storyboard, lokacije, ekipa), **produkcija** (snemanje: kadri, plani, svetloba, zvok), **postprodukcija** (montaža, barvna korekcija, zvok, podnapisi, izvoz).

| Parameter | Primer |
| ločljivost | Full HD 1920 × 1080, 4K 3840 × 2160 |
| hitrost sličic | 25 fps (PAL), 30, 50/60 za počasne posnetke |
| razmerje | 16 : 9, 9 : 16 (vertikalno za družbena omrežja) |
| kodek, vsebnik | H.264/H.265 v MP4 |

Plani: splošni, celi, ameriški, srednji, bližnji, detajl. Pravilo tretjin, 180-stopinjsko pravilo.""",
         T("Načrtuj video", "Načrtuj 60-sekundni promocijski video za šolo za Instagram.", "»načrtuj«, »video«.", "AV produkcija",
           ("Predprodukcija.", "Ideja, scenarij, storyboard, dovoljenja oseb."),
           ("Parametri.", "9 : 16, 1080 × 1920, 30 fps, H.264."),
           ("Postprodukcija.", "Montaža, glasba z licenco, podnapisi.")))]),
]
