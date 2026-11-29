# Farmacija kot drugi predmet poklicne mature (farmacevtski tehnik), po predmetnem izpitnem
# katalogu: 1. del pisnega izpita 30 točk, 2. del 40 točk, ustni izpit 30 točk.
from predmeti_pm import P, D, T

PREDMET = dict(
    ime="Farmacija",
    rod="farmacije",
    osnova="kemija",
    opis="Farmacija kot drugi predmet poklicne mature za farmacevtske tehnike: oblikovanje zdravil s farmacevtskim računstvom, analiza zdravil, zdravila brez recepta po organskih sistemih ter rastlinske droge in naravne spojine.",
    kartica="Drugi predmet za farmacevtske tehnike: izdelava in analiza zdravil, zdravila brez recepta, rastlinske droge.",
    sklopi={
        1: ("Oblikovanje zdravil", "Farmacevtske oblike, izdelava, farmacevtsko računstvo in odmerjanje."),
        2: ("Analiza zdravil", "Volumetrija, gravimetrija in kakovost zdravil."),
        3: ("Zdravila brez recepta", "Samozdravljenje po organskih sistemih in svetovanje v lekarni."),
        4: ("Rastlinske droge in naravne spojine", "Droge, učinkovine, vitamini in minerali."),
    },
    meta=[("1", "Izpitna pola"), ("30 + 40", "Točk pisno"), ("30", "Točk ustno"), ("2.", "Predmet PM")],
    izpit=[
        "Farmacija je <strong>drugi predmet</strong> poklicne mature v programu <strong>farmacevtski tehnik</strong>. Izpit ima pisni (70 točk) in ustni del (30 točk).",
        "Pisna pola ima <strong>1. del</strong> (30 točk) z nalogami izbirnega in kratkega tipa ter <strong>2. del</strong> (40 točk) s strukturiranimi nalogami: farmacevtski računi, izdelava, analiza, svetovanje ob primeru. Dovoljeno je žepno računalo.",
        "<strong>Ustni izpit</strong>: tri vprašanja, pogosto ob primeru iz lekarne (pacient, recept, izdelek).",
    ],
    pole_opis="Vadbene pole v zgradbi poklicne mature: 1. del (30 točk) in 2. del s strukturiranimi nalogami (40 točk).",
    katalog=("Predmetni izpitni katalog za poklicno maturo, farmacija", "https://www.ric.si/poklicna-matura/predmeti/drugi-predmet/"),
    dodatek=" Dovoljeno je žepno računalo.",
)

POGLAVJA = [
    P(1, "far_farmacevtske_oblike", "Farmacevtske oblike in izdelava zdravil", "Trdne, poltrdne in tekoče oblike, pomožne snovi, magistralna izdelava, Ph. Eur.",
      "Kako iz učinkovine nastane zdravilo, primerno za uporabo.",
      ["loči farmacevtske oblike in poti uporabe,", "pozna pomožne snovi in njihovo vlogo,", "opiše izdelavo mazil, krem, raztopin, suspenzij, praškov in svečk ter dobro proizvodno prakso."],
      "1. in 2. del pole, ustni izpit ob izdelku.",
      ["Mazilo in kremo zamenjaš (krema ima vodo, emulzija).", "Suspenzijo pred uporabo ne pretreseš.", "Ne upoštevaš sterilnosti pri očesnih kapljicah."],
      [D("Farmacevtske oblike", "Trdne, poltrdne, tekoče, sterilne.", """
| Skupina | Oblike |
| trdne | praški, zrnca, tablete (obložene, gastrorezistentne, s podaljšanim sproščanjem), kapsule, svečke |
| poltrdne | mazila (brez vode), kreme (emulzije V/O ali O/V), geli, paste |
| tekoče | raztopine, sirupi, kapljice, suspenzije, emulzije |
| sterilne | injekcije, infuzije, očesne kapljice in mazila |

**Pomožne snovi**: polnila (laktoza), veziva, razgrajevala, drsila (Mg stearat), konzervansi, antioksidanti, emulgatorji, korigensi okusa. Kakovost določa **Evropska farmakopeja (Ph. Eur.)**.""",
         T("Izberi farmacevtsko obliko", "Otroku, ki ne pogoltne tablet, je treba dati paracetamol. Katera oblika?", "»izberi obliko«.", "farmacevtska oblika",
           ("Pacient.", "Otrok, ne pogoltne."),
           ("Možnosti.", "Sirup ali suspenzija, svečke."),
           ("Utemelji.", "Odmerek po telesni masi z merilno brizgo; svečke ob bruhanju."))),
       D("Magistralna izdelava", "Mazila, raztopine, praški.", """
- **raztopina**: raztapljanje (segrevanje, mešanje), filtracija, polnjenje,
- **mazilo**: učinkovino zdrobimo in **razmešamo** v delu podlage (levigacija), nato dodamo preostanek; geometrično redčenje za majhne količine,
- **krema**: oljno in vodno fazo segrejemo na ~70 °C, vodno vlijemo v oljno z emulgatorjem, mešamo do ohladitve,
- **praški**: drobljenje, sejanje, mešanje, deljenje na odmerke,
- označevanje: ime, sestava, datum izdelave, rok uporabnosti, način shranjevanja, opozorila.""",
         T("Izdelaj mazilo", "Izdelaj 50 g 10 % cinkovega mazila. Opiši postopek.", "»izdelaj«, »mazilo«.", "magistralna izdelava",
           ("Izračun.", "5 g ZnO in 45 g podlage."),
           ("Levigacija.", "ZnO zdrobi in razmešaj z delom podlage v gladko pasto."),
           ("Dodaj ostanek in označi.", "Postopno primešaj, napolni lonček, etiketa.")))]),

    P(1, "far_racunstvo", "Farmacevtsko računstvo in odmerjanje", "Deleži, redčenje, razredčevanje etanola, mešalni križ, izotonija, odmerki po masi in površini.",
      "Natančen račun je pogoj za varno zdravilo; računske naloge so v obeh delih pole.",
      ["računa masne, volumske in masno-volumske deleže,", "redči raztopine in etanol (mešalni križ, alkoholne tabele),", "izračuna odmerek po telesni masi in preveri največji enkratni in dnevni odmerek."],
      "2. del pole (računske naloge).",
      ["Masni in volumski delež etanola zamenjaš.", "Pri redčenju seštevaš odstotke.", "Odmerek v mg/kg pomnožiš z napačno maso ali pozabiš na število odmerkov na dan."],
      [D("Deleži in redčenje", "w, φ, mešalni križ.", """
> **Masni delež:** w = m(snov)/m(raztopina); **redčenje:** c₁ · V₁ = c₂ · V₂ (ali m₁w₁ = m₂w₂).

**Mešalni križ**: za mešanje dveh koncentracij (w₁ > w > w₂) so deli prve raztopine = w − w₂ in deli druge = w₁ − w.

**Etanol**: volumski delež (% V/V) ni enak masnemu (% m/m) – zaradi kontrakcije pri mešanju uporabljamo **alkoholne tabele**. 96 % etanol redčimo s prečiščeno vodo.""",
         T("Mešalni križ", "Iz 90 % in 30 % etanola (V/V) pripravi 70 % etanol. V kakšnem razmerju zmešaš?", "»zmešaj«, »pripravi«.", "mešalni križ",
           ("Razlike.", "90 % → 70 − 30 = 40 delov; 30 % → 90 − 70 = 20 delov."),
           ("Razmerje.", "40 : 20 = 2 : 1."),
           ("Za 300 mL.", "200 mL 90 % + 100 mL 30 % (približno, zaradi kontrakcije preveri z alkoholometrom)."))),
       D("Odmerjanje", "mg/kg, maksimalni odmerki, kapljice.", """
> **Odmerek:** D = odmerek na kg · telesna masa. Dnevni odmerek = enkratni · število odmerkov.

- preveri **največji enkratni** in **dnevni odmerek** (Ph. Eur., SmPC),
- otroci: po telesni masi ali površini telesa,
- tekočine: volumen = odmerek / koncentracija (npr. sirup 120 mg/5 mL),
- kapljice: približno 20 kapljic = 1 mL (odvisno od kapalke).""",
         T("Odmerek za otroka", "Otrok 18 kg, paracetamol 15 mg/kg na odmerek, sirup 120 mg/5 mL. Koliko mL na odmerek?", "»odmerek«, »sirup«.", "odmerjanje",
           ("Odmerek.", "15 · 18 = 270 mg."),
           ("Volumen.", "270 / 120 · 5 = 11,25 mL."),
           ("Preveri dnevni odmerek.", "Največ 4-krat na dan, presledek 4–6 h (60 mg/kg/dan).")))]),

    P(2, "far_analiza", "Analiza zdravil", "Kakovost, identifikacija, volumetrija (titracije), gravimetrija, fizikalne metode.",
      "Kontrola kakovosti potrjuje istovetnost, čistost in vsebnost učinkovine.",
      ["pozna parametre kakovosti zdravila in vlogo farmakopeje,", "izvede in izračuna volumetrično določitev (nevtralizacijska, redoks, obarjalna, kompleksometrična titracija),", "izračuna rezultat gravimetrične določitve in pozna fizikalne metode (tališče, gostota, lomni količnik, pH)."],
      "2. del pole (izračuni titracij) in ustni izpit.",
      ["Pri titraciji ne upoštevaš stehiometričnega razmerja reakcije.", "Faktor titranta izpustiš.", "Masni delež izračunaš brez pretvorbe mL v L."],
      [D("Volumetrija", "Titracije.", """
| Titracija | Reakcija | Primer |
| nevtralizacijska | kislina + baza | določitev acetilsalicilne kisline z NaOH |
| redoks | oksidacija/redukcija | permanganometrija, jodometrija |
| obarjalna | nastane oborina | argentometrija (Cl⁻ z AgNO₃) |
| kompleksometrična | kompleks z EDTA | Ca²⁺, Mg²⁺, Zn²⁺ |

> **Izračun:** n(titrant) = c · V · f; iz enačbe reakcije n(učinkovina); m = n · M; w = m/m(vzorca).

Ekvivalentna točka: indikator (fenolftalein, metiloranž) ali potenciometrično.""",
         T("Vsebnost iz titracije", "Za 0,500 g vzorca porabimo 25,0 mL 0,1 M NaOH (f = 1,000). Učinkovina reagira 1 : 1, M = 180 g/mol. Masni delež?", "»vsebnost«, »titracija«.", "volumetrija",
           ("Množina NaOH.", "n = 0,1 · 0,025 = 0,0025 mol."),
           ("Masa učinkovine.", "m = 0,0025 · 180 = 0,450 g."),
           ("Delež.", "w = 0,450/0,500 = 90 %."))),
       D("Gravimetrija in fizikalne metode", "Tehtanje, sušenje, žarenje.", """
**Gravimetrija**: učinkovino ali nečistoto oborimo, filtriramo, posušimo ali žarimo do konstantne mase in stehtamo. Gravimetrični faktor pretvori maso oborine v maso iskane snovi: F = M(iskana)/M(oborina) · razmerje.

Fizikalne metode: **tališče** (čistost), **gostota** (piknometer), **lomni količnik** (refraktometer), **optična sučnost** (polarimeter), **pH**, UV-VIS spektrofotometrija (absorbanca, Beer-Lambertov zakon A = ε c l), kromatografija (TLC, HPLC).""",
         T("Izguba pri sušenju", "Vzorec 2,000 g po sušenju tehta 1,960 g. Izguba pri sušenju? Ustreza zahtevi ≤ 2,5 %?", "»izguba pri sušenju«.", "gravimetrija",
           ("Masa vode.", "0,040 g."),
           ("Odstotek.", "0,040/2,000 = 2,0 %."),
           ("Sklep.", "Ustreza (≤ 2,5 %).")))]),

    P(3, "far_otc_prebavila_dihala", "Zdravila brez recepta: dihala, prebavila, bolečina", "Prehlad, kašelj, alergije, bolečina in vročina, zgaga, driska, zaprtje, svetovanje.",
      "Samozdravljenje pogostih težav in prepoznavanje, kdaj je potreben zdravnik.",
      ["pozna skupine zdravil brez recepta za dihala, prebavila in bolečino,", "svetuje o uporabi, odmerjanju, interakcijah in neželenih učinkih,", "prepozna opozorilne znake za napotitev k zdravniku."],
      "2. del (primer iz lekarne) in ustni izpit.",
      ["Ibuprofen svetuješ pacientu z razjedo ali na antikoagulantih.", "Pri suhem dražečem kašlju svetuješ ekspektorans.", "Ne vprašaš po drugih zdravilih in stanjih (nosečnost)."],
      [D("Bolečina, vročina, dihala", "Analgetiki, antipiretiki, zdravila za prehlad.", """
| Težava | Skupina | Primeri | Pozor |
| bolečina, vročina | analgetiki, antipiretiki | paracetamol, ibuprofen, acetilsalicilna kislina | paracetamol: jetra; NSAR: želodec, ledvice; ASK ne otrokom (Reyev sindrom) |
| zamašen nos | dekongestivi | ksilometazolin | največ 5–7 dni |
| suh kašelj | antitusiki | dekstrometorfan, butamirat | ne skupaj z ekspektoransi |
| moker kašelj | ekspektoransi, mukolitiki | acetilcistein, bršljan | |
| alergija | antihistaminiki | loratadin, cetirizin | zaspanost (starejši) |

**Napotitev k zdravniku**: visoka vročina več kot 3 dni, težko dihanje, bolečina v prsih, dojenčki, kronični bolniki.""",
         T("Svetovanje ob kašlju", "Pacient ima suh, dražeč kašelj ponoči, 3 dni. Kaj svetuješ?", "»svetuj«, »kašelj«.", "kašelj; svetovanje",
           ("Vprašanja.", "Trajanje, vročina, kajenje, druga zdravila, nosečnost."),
           ("Izbira.", "Antitusik zvečer (dekstrometorfan), pastile, topli napitki."),
           ("Opozorilo.", "Če traja več kot 2 tedna ali je kri – k zdravniku."))),
       D("Prebavila", "Zgaga, driska, zaprtje, napenjanje.", """
| Težava | Zdravila | Nasvet |
| zgaga | antacidi, alginati, zaviralci protonske črpalke (kratkotrajno) | manjši obroki, ne leži po jedi |
| driska | rehidracijske soli, loperamid, probiotiki | tekočina! pri otrocih in krvi k zdravniku |
| zaprtje | balastne snovi, osmotski (makrogol, laktuloza), stimulativni (bisakodil, kratko) | vlaknine, gibanje, voda |
| napenjanje | simetikon, komarček | |

Interakcije: antacidi zmanjšajo absorpcijo drugih zdravil – presledek 2 uri.""",
         T("Driska pri otroku", "Mama prosi za zdravilo proti driski za 3-letnika. Kako ravnaš?", "»driska«, »otrok«.", "driska; otrok",
           ("Ocena.", "Trajanje, vročina, kri v blatu, pitje, mokre plenice."),
           ("Svetovanje.", "Oralna rehidracijska raztopina, probiotik; loperamid ne pri majhnih otrocih."),
           ("Napotitev.", "Znaki dehidracije, kri, visoka vročina → zdravnik.")))]),

    P(3, "far_otc_koza_drugo", "Zdravila brez recepta: koža, oči, sečila in drugo", "Kožne težave, rane, glivice, uši, oči, sečila, nespečnost, opuščanje kajenja.",
      "Pogoste težave, s katerimi pacienti pridejo v lekarno brez recepta.",
      ["pozna zdravila za kožne težave (akne, ekcem, glivice, herpes, opekline, piki),", "svetuje pri težavah z očmi, sečili, spanjem in pri opuščanju kajenja,", "pozna posebnosti pri nosečnicah, doječih materah, otrocih in starejših."],
      "2. del (primer) in ustni izpit.",
      ["Kortikosteroidno kremo svetuješ za glivično okužbo.", "Pri vnetju sečil pri moškem ne napotiš k zdravniku.", "Nikotinske nadomestke odsvetuješ brez razloga."],
      [D("Koža in sluznice", "Lokalna zdravila.", """
| Težava | Zdravila |
| glivice (atletsko stopalo) | klotrimazol, terbinafin; suha stopala |
| herpes ustnic | aciklovir krema ob prvih znakih |
| akne | benzoil peroksid, salicilna kislina |
| opekline, rane | dekspantenol, srebrovi obliži; hlajenje z vodo |
| piki, srbenje | antihistaminski gel, hidrokortizon 0,5–1 % kratko |
| uši | permetrin, dimetikon; česanje z gostim glavnikom |
| suhe oči | umetne solze (brez konzervansov) |""",
         T("Svetovanje ob glivicah", "Pacient ima srbečo, luščečo se kožo med prsti. Kaj svetuješ?", "»glivice«, »stopala«.", "glivice",
           ("Prepoznaj.", "Atletsko stopalo (tinea pedis)."),
           ("Zdravilo.", "Terbinafin ali klotrimazol 2–4 tedne, še teden po izginotju."),
           ("Higiena.", "Suha stopala, bombažne nogavice, japonke v kopališču."))),
       D("Posebne skupine in svetovanje", "Nosečnost, otroci, starejši, interakcije.", """
- **nosečnost**: le zdravila z dokazano varnostjo (paracetamol); izogibaj se NSAR v 3. trimesečju,
- **otroci**: odmerjanje po masi, primerne oblike, nekatera zdravila prepovedana (ASK, kodein),
- **starejši**: več zdravil hkrati (polifarmacija), interakcije, zaspanost in padci,
- **interakcije**: šentjanževka zmanjša učinek kontracepcije in antikoagulantov; grenivka; alkohol s pomirjevali,
- **opuščanje kajenja**: nikotinski obliži, žvečilni gumi, pastile; vedenjska podpora.""",
         T("Preveri interakcijo", "Pacientka jemlje kontracepcijske tablete in želi šentjanževko za slabo razpoloženje.", "»interakcija«.", "interakcija",
           ("Prepoznaj.", "Šentjanževka inducira encime CYP3A4."),
           ("Posledica.", "Manjša učinkovitost kontracepcije."),
           ("Nasvet.", "Odsvetuj ali dodatna zaščita; pogovor z zdravnikom pri dolgotrajni potrtosti.")))]),

    P(4, "far_rastlinske_droge", "Rastlinske droge in naravne spojine", "Droge, učinkovine (eterična olja, glikozidi, alkaloidi, čreslovine), čaji, vitamini in minerali.",
      "Zdravilne rastline in prehranska dopolnila so pomemben del lekarniške ponudbe.",
      ["pozna pojem droge, vrste učinkovin in pripravo čajev (infuz, dekokt, macerat),", "pozna pomembne zdravilne rastline po organskih sistemih,", "pozna vitamine in minerale, njihovo vlogo, pomanjkanje in preveliko uživanje."],
      "1. in 2. del pole, ustni izpit ob drogi.",
      ["Lubje pripraviš kot infuz (potreben dekokt).", "Vitamine A in D jemlješ brez omejitev (topni v maščobah se kopičijo).", "Zamenjaš kamilico (protivnetna) in meto (prebava)."],
      [D("Droge in priprava", "Učinkovine, čaji.", """
**Droga** je posušen del rastline (list – folium, cvet – flos, korenina – radix, lubje – cortex, plod – fructus, zel – herba).

| Učinkovine | Delovanje | Rastline |
| eterična olja | protivnetno, izkašljevanje, prebava | kamilica, meta, timijan, komarček |
| čreslovine | adstringentno (driska, vnetja ust) | žajbelj, hrastovo lubje |
| sluzi | blažijo dražeč kašelj | islandski lišaj, slez |
| glikozidi | srčni, odvajalni (antrakinoni) | naprstec (le Rx), krhlika |
| alkaloidi | močni učinki | kofein, morfin (Rx) |
| flavonoidi | žilna zaščita | ognjič, glog |

Priprava čaja: **infuz** (prelijemo z vrelo vodo, 5–10 min; listi, cvetovi), **dekokt** (kuhamo; lubje, korenine), **macerat** (hladna voda; sluzi).""",
         T("Svetuj čaj", "Pacient ima napenjanje po obroku. Kateri čaj in kako ga pripravi?", "»čaj«, »priprava«.", "droga; čaj",
           ("Izbira.", "Komarček, kumina, meta (karminativi)."),
           ("Priprava.", "Plodove zdrobi, 1 čajna žlička na skodelico, infuz 10 min pokrito."),
           ("Uporaba.", "2–3 skodelice na dan po obroku."))),
       D("Vitamini in minerali", "Vloga, pomanjkanje, previdnost.", """
| Vitamin / mineral | Vloga | Pomanjkanje |
| A (v maščobah topen) | vid, koža | nočna slepota |
| D | kosti, kalcij | rahitis, osteoporoza |
| E | antioksidant | redko |
| K | strjevanje krvi | krvavitve |
| B₁₂, folna kislina | kri, živčevje; folna kislina pred zanositvijo | anemija, okvare nevralne cevi |
| C | imunost, kolagen | skorbut |
| železo | hemoglobin | anemija |
| magnezij | mišice, živci | krči |

V maščobah topni (A, D, E, K) se kopičijo – nevarnost prevelikega odmerjanja. Železo jemlji ločeno od mleka in antacidov.""",
         T("Svetuj ob pomanjkanju železa", "Kako svetuješ jemanje železovih tablet?", "»železo«, »svetuj«.", "minerali",
           ("Kdaj.", "Na prazen želodec, z vitaminom C (sok) za boljšo absorpcijo."),
           ("Česa ne.", "Ne s kavo, čajem, mlekom, antacidi (2 uri razmika)."),
           ("Neželeno.", "Temno blato, zaprtje, slabost.")))]),
]
