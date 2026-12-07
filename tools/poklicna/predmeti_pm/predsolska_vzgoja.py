# Vzgoja predšolskega otroka kot drugi predmet poklicne mature (predšolska vzgoja), po predmetnem
# izpitnem katalogu: ena izpitna pola (100 minut; 1. del naloge kratkih odgovorov, 2. del
# strukturirane naloge ob primeru iz vrtca), pisni del 70 %, ustni izpit 30 %.
from predmeti_pm import P, D, T

PREDMET = dict(
    ime="Vzgoja predšolskega otroka",
    rod="vzgoje predšolskega otroka",
    osnova="psihologija",
    opis="Vzgoja predšolskega otroka kot drugi predmet poklicne mature za program predšolska vzgoja: pedagogika in pedagoški pristopi, razvoj in učenje predšolskega otroka, Kurikulum za vrtce in načrtovanje dejavnosti ter varno in zdravo okolje v vrtcu.",
    kartica="Drugi predmet za predšolsko vzgojo: pedagoški pristopi, razvoj otroka, Kurikulum za vrtce, varnost in zdravje.",
    sklopi={
        1: ("Pedagogika in razvoj", "Pedagoški pristopi, razvoj in učenje predšolskega otroka."),
        2: ("Delo v oddelku", "Kurikulum za vrtce, načrtovanje, igra, področja dejavnosti."),
        3: ("Varno in zdravo okolje", "Prehrana, higiena, nega, varnost in prva pomoč."),
    },
    meta=[("1", "Izpitna pola"), ("100 min", "Pisno"), ("30 %", "Ustno"), ("2.", "Predmet PM")],
    izpit=[
        "Vzgoja predšolskega otroka je <strong>drugi predmet</strong> poklicne mature v programu <strong>predšolska vzgoja</strong>. Pisni izpit traja <strong>100 minut</strong> in šteje <strong>70 %</strong>, ustni izpit <strong>30 %</strong>.",
        "Izpitna pola ima <strong>dva dela</strong>: v 1. delu (30 točk) so naloge kratkih odgovorov iz vseh štirih modulov, v 2. delu (40 točk) strukturirane naloge ob primeru iz vrtca (opis situacije, načrt dejavnosti, odziv vzgojitelja).",
        "<strong>Ustni izpit</strong> (30 %): vprašanja iz pedagogike, razvoja, kurikula in varnega okolja, pogosto ob opisu situacije ali otroškem izdelku.",
    ],
    pole_opis="Vadbene pole v zgradbi poklicne mature: naloge kratkih odgovorov in strukturirane naloge ob primeru iz vrtca.",
    katalog=("Predmetni izpitni katalog za poklicno maturo, vzgoja predšolskega otroka", "https://www.ric.si/poklicna-matura/predmeti/drugi-predmet/"),
    dodatek="",
)

POGLAVJA = [
    P(1, "pvo_pedagogika", "Pedagogika in pedagoški pristopi", "Vzgoja in izobraževanje, cilji in načela vzgoje, vzgojni stili, pedagoški pristopi (Montessori, Reggio Emilia, Waldorf, Korak za korakom).",
      "Pedagogika odgovori na vprašanje, kako in zakaj vzgajamo.",
      ["razlikuje vzgojo, izobraževanje in socializacijo,", "pozna vzgojne stile in njihov vpliv na otroka,", "primerja alternativne pedagoške pristope v predšolski vzgoji."],
      "1. in 2. del pole ter ustni izpit.",
      ["Avtoritativni stil zamenjaš z avtoritarnim.", "Montessori pripišeš poudarek na umetnosti in projektih (to je Reggio Emilia).", "Prikriti kurikulum ima za napako (je del vsakdana in ga je treba ozavestiti)."],
      [D("Vzgoja in vzgojni stili", "Pojmi, cilji, stili.", """
- **vzgoja**: namerno oblikovanje osebnosti (vrednote, navade, odnosi),
- **izobraževanje**: pridobivanje znanja in spretnosti,
- **socializacija**: vraščanje v družbo; primarna (družina) in sekundarna (vrtec, šola, vrstniki),
- **prikriti kurikulum**: nenačrtovani vplivi (odnosi, pravila, prostor, govor odraslih).

| Stil | Toplina | Zahteve in meje | Posledica pri otroku |
| avtoritativni | visoka | jasne, razložene | samostojnost, samozavest |
| avtoritarni | nizka | stroge, brez razlage | ubogljivost, strah, manj pobude |
| permisivni | visoka | malo ali nič | slaba samokontrola |
| zanemarjajoči | nizka | nič | težave v odnosih in vedenju |""",
         T("Prepoznaj vzgojni stil", "Vzgojiteljica reče: »Igrače pospravimo, ker jih bomo jutri spet iskali. Kdo mi pomaga?« Kateri stil je to?", "»vzgojni stil«.", "avtoritativni; stil",
           ("Zahteva.", "Jasna (pospravimo)."),
           ("Razlaga in toplina.", "Pove razlog in povabi k sodelovanju."),
           ("Sklep.", "Avtoritativni (demokratični) stil.")))
       , D("Pedagoški pristopi", "Alternativni in sodobni koncepti.", """
| Pristop | Utemeljitelj | Bistvo |
| Montessori | Maria Montessori | pripravljeno okolje, didaktični material, samostojno delo, mešane starostne skupine |
| Reggio Emilia | Loris Malaguzzi | projektno delo, »sto jezikov otroka«, dokumentiranje, atelje |
| Waldorf | Rudolf Steiner | ritem dneva in leta, naravni materiali, posnemanje, pravljice |
| Korak za korakom | Children's Resources International | centri dejavnosti, vključevanje staršev, individualizacija |
| Kurikulum za vrtce | slovenski nacionalni dokument | načela, cilji, šest področij dejavnosti |

> Skupno sodobnim pristopom: otrok je aktiven, učimo se z igro in izkušnjo, vzgojitelj je spodbujevalec.""",
         T("Poveži pristop", "V vrtcu otroci več tednov raziskujejo sence, vzgojiteljica fotografira in zapisuje njihove izjave. Kateri pristop?", "»pristop«, »koncept«.", "Reggio Emilia; dokumentiranje",
           ("Ključni znaki.", "Projekt po otrokovem interesu, dokumentiranje."),
           ("Sklep.", "Reggio Emilia.")))]),

    P(1, "pvo_razvoj", "Razvoj predšolskega otroka", "Telesni in gibalni razvoj, spoznavni razvoj po Piagetu, govor, čustveni in socialni razvoj, navezanost.",
      "Vzgojitelj mora vedeti, kaj otrok v določeni starosti zmore.",
      ["pozna mejnike telesnega, gibalnega in govornega razvoja,", "pozna Piagetove stopnje in značilnosti predoperativnega mišljenja,", "pozna vrste navezanosti in pomen uvajanja v vrtec."],
      "1. in 2. del pole ter ustni izpit.",
      ["Egocentrizem razumeš kot sebičnost (je nezmožnost zavzeti tuje stališče).", "Starostne mejnike vzameš kot strogo pravilo (razvoj je individualen).", "Konzervacijo pričakuješ pri štiriletniku."],
      [D("Telesni, gibalni in govorni razvoj", "Mejniki.", """
| Starost | Gibanje | Govor |
| ~1 leto | prvi samostojni koraki, pincetni prijem | prve besede |
| ~2 leti | teče, brca žogo, nalaga kocke | stavki iz dveh besed, ~200–300 besed |
| ~3 leta | vozi tricikel, hodi po stopnicah izmenično | preprosti stavki, vprašanja »zakaj« |
| 4–5 let | poskakuje po eni nogi, reže s škarjami | pripoveduje, rabi preteklik in prihodnjik |
| ~6 let | vozi kolo, piše tiskane črke | večina glasov pravilno, ~2500 besed |

> Razvoj poteka od glave proti nogam (**cefalokavdalno**) in od trupa navzven (**proksimodistalno**).""",
         T("Oceni razvoj", "Dveletnik reče »mama papa« in »avto gre«. Je to primerno?", "»primerno starosti«.", "mejniki; govor",
           ("Mejnik.", "Pri dveh letih dvobesedni stavki."),
           ("Sklep.", "Primerno; spodbujamo s pogovorom in razširjanjem njegovih izjav.")))
       , D("Spoznavni, čustveni in socialni razvoj", "Piaget, Erikson, navezanost.", """
**Piaget**: zaznavno-gibalna stopnja (0–2 leti, stalnost predmeta), **predoperativna** (2–7 let): simbolna igra, egocentrizem, animizem, centracija, ni še konzervacije.

**Erikson**: zaupanje/nezaupanje (0–1), avtonomija/sram (1–3), iniciativnost/krivda (3–6).

**Navezanost** (Bowlby, Ainsworth): varna, izogibajoča, ambivalentna, dezorganizirana. Ob **uvajanju** v vrtec postopno podaljševanje bivanja, prisotnost starša, stalna vzgojiteljica, predmet iz doma.

**Igra po socialni ravni** (Parten): samostojna, vzporedna, asociativna, sodelovalna.""",
         T("Pojasni otrokovo izjavo", "Štiriletnica reče: »Luna gre z nami domov, ker nas ima rada.« Kaj pokaže izjava?", "»značilnost mišljenja«.", "animizem; predoperativna",
           ("Značilnost.", "Neživemu pripiše živa čustva – animizem."),
           ("Stopnja.", "Predoperativna stopnja po Piagetu.")))]),

    P(2, "pvo_kurikulum", "Kurikulum za vrtce in načrtovanje", "Cilji in načela Kurikula za vrtce, področja dejavnosti, dnevna rutina, načrtovanje, izvedba in evalvacija dejavnosti.",
      "Kurikulum za vrtce je osnova za vse delo v oddelku.",
      ["pozna cilje in načela Kurikula za vrtce,", "pozna šest področij dejavnosti in jih povezuje,", "zna napisati načrt dejavnosti s cilji, metodami in evalvacijo."],
      "predvsem 2. del pole.",
      ["Cilj zapišeš kot dejavnost vzgojitelja (»pokažem slike«) namesto otroka (»otrok spoznava …«).", "Pozabiš evalvacijo.", "Vsa področja obravnavaš ločeno namesto povezano."],
      [D("Kurikulum za vrtce", "Cilji, načela, področja.", """
Kurikulum za vrtce (1999) je nacionalni dokument. **Področja dejavnosti**: gibanje, jezik, umetnost, družba, narava, matematika. Prepletajo jih **kurikularne povezave**: zdravje, varnost, prometna, moralna vzgoja.

Izbrana **načela**: demokratičnost in pluralizem, odprtost kurikula, enakih možnosti in upoštevanja razlik, izbire in drugačnosti, uravnoteženosti, sodelovanja s starši, aktivnega učenja, kritične refleksije, razvojno-procesnega pristopa.

**Dnevna rutina**: prihod, zajtrk, dejavnosti, igra zunaj, kosilo, počitek, popoldanska igra, odhod – tudi rutina je učna priložnost (samostojnost, higiena).""",
         T("Poveži dejavnost s področjem", "Otroci ob sprehodu nabirajo liste, jih razvrščajo po velikosti in narišejo drevo. Katera področja so povezana?", "»področja dejavnosti«.", "področja; povezovanje",
           ("Opazovanje listov.", "Narava."),
           ("Razvrščanje.", "Matematika."),
           ("Risanje.", "Umetnost; sprehod je tudi gibanje.")))
       , D("Načrtovanje dejavnosti", "Od cilja do evalvacije.", """
Načrt dejavnosti vsebuje: **starost in oddelek**, **področje**, **globalne in operativne cilje** (z vidika otroka), **metode** (pogovor, demonstracija, igra, izkustveno učenje), **oblike** (skupinska, v manjših skupinah, individualna), **sredstva**, **potek** (uvodni, osrednji, zaključni del) in **evalvacijo** (kaj je uspelo, kaj spremeniti).

> Cilj vedno zapišemo z vidika otroka: »Otrok spoznava …«, »Otrok razvija …«, »Otrok doživlja …«.""",
         T("Zapiši operativni cilj", "Dejavnost: poslušanje pravljice o Mojci Pokrajculji. Zapiši dva cilja.", "»cilj«, »načrt«.", "cilji; načrtovanje",
           ("Jezik.", "Otrok posluša pravljico in obnovi njeno dogajanje."),
           ("Družba.", "Otrok spoznava pomen deljenja in pomoči drugim.")))]),

    P(2, "pvo_igra", "Igra in področja dejavnosti", "Vrste igre, vloga odraslega v igri, gibanje, jezik in predopismenjevanje, umetnost, narava, matematika.",
      "Igra je temeljna dejavnost predšolskega otroka.",
      ["pozna vrste igre in njen pomen za razvoj,", "pozna vlogo vzgojitelja v igri,", "zna izbrati dejavnosti za posamezno področje in starost."],
      "1. in 2. del pole ter ustni izpit.",
      ["V simbolno igro vzgojitelj vstopa vsiljivo in jo usmerja.", "Za 2-letnike izbereš pravila igre (primerne so za starejše).", "Branje in pisanje uči kot v šoli (v vrtcu je predopismenjevanje)."],
      [D("Vrste igre", "Funkcijska, simbolna, konstrukcijska, s pravili.", """
| Vrsta igre | Opis | Primer |
| funkcijska (gibalna) | ponavljanje gibov, raziskovanje | metanje, plazenje |
| simbolna (domišljijska) | »kot da«, vloge | igra trgovine, zdravnika |
| konstrukcijska | gradnja, ustvarjanje | kocke, lego, pesek |
| igra s pravili | dogovorjena pravila | Človek, ne jezi se; skrivalnice |

Vloga vzgojitelja: pripravi **okolje in čas** (kotički), opazuje, se vključi kot soigralec na povabilo, bogati igro z idejami, ne prekinja brez razloga.""",
         T("Določi vrsto igre", "Petletnika iz škatel zgradita raketo in nato »letita na Luno«. Kateri vrsti igre?", "»vrsta igre«.", "konstrukcijska; simbolna",
           ("Gradnja rakete.", "Konstrukcijska igra."),
           ("Let na Luno.", "Simbolna igra.")))
       , D("Dejavnosti po področjih", "Primeri za starostne skupine.", """
- **gibanje**: naravne oblike gibanja, poligon, plesne igre, sankanje,
- **jezik**: pravljice, pesmice, rime, slikanice, igre z glasovi, lutke (**predopismenjevanje**: glasovno zavedanje, zapis imena),
- **umetnost**: likovna (risanje, slikanje, kiparjenje), glasbena (petje, ritmi, Orffovi instrumenti), plesna, dramska,
- **družba**: družina, praznik, poklici, pravila v skupini,
- **narava**: opazovanje, poskusi, vrt, letni časi, živali,
- **matematika**: razvrščanje, prirejanje, štetje, oblike, merjenje s telesom.""",
         T("Izberi dejavnost", "Predlagaj glasbeno dejavnost za triletnike na temo jeseni.", "»predlagaj dejavnost«.", "umetnost; glasba",
           ("Vsebina.", "Pesmica o jesenskem listju z gibi."),
           ("Instrumenti.", "Šumenje listja posnemajo z ropotuljicami (Orffovi instrumenti)."),
           ("Cilj.", "Otrok poje, ritmično spremlja in doživlja jesen.")))]),

    P(3, "pvo_zdravje", "Varno in zdravo okolje", "Prehrana otroka, higiena in nega, počitek, preprečevanje okužb, varnost v prostoru in na igrišču, prva pomoč.",
      "Varnost in zdravje sta pogoj za vse druge dejavnosti v vrtcu.",
      ["pozna načela zdrave prehrane in higiene predšolskega otroka,", "pozna pogoste nalezljive bolezni in ukrepe v vrtcu,", "pozna nevarnosti v vrtcu in ukrepe prve pomoči."],
      "1. in 2. del pole ter ustni izpit.",
      ["Pri dušenju s tujkom otroka obrneš na glavo in stresaš.", "Vročinske krče zdraviš s polivanjem z mrzlo vodo.", "Pri ugrizu klopa ga zaliješ z oljem."],
      [D("Prehrana, higiena in bolezni", "Zdravje otroka.", """
- **prehrana**: 4–5 obrokov, raznolikost, sadje in zelenjava, voda kot glavna pijača, brez sladkih pijač; alergije in diete po zdravniškem potrdilu,
- **higiena**: umivanje rok (pred jedjo, po stranišču, po igri zunaj), umivanje zob, nega plenic, osebna oblačila,
- **počitek**: po kosilu; mlajši potrebujejo spanje, starejši mirno dejavnost.

| Bolezen | Znaki | Ukrep v vrtcu |
| norice | mehurčki, srbenje | doma do zasušitve |
| driska, bruhanje | pogosto tekoče blato, bruhanje | doma vsaj 48 ur po zadnjih znakih |
| uši | srbenje glave, gnide | obvestilo staršem, razuševanje |
| vročina | > 38 °C | starše pokličemo, otrok gre domov |""",
         T("Ukrep ob bolezni", "Otrok med igro postane zaspan, je vroč na otip, toplomer pokaže 38,7 °C. Kaj narediš?", "»ukrep«.", "vročina; ukrep",
           ("Ločitev.", "Otroka umakneš v miren prostor, nadzor."),
           ("Obvestilo.", "Pokličeš starše, otrok gre domov."),
           ("Zapis.", "Zabeležiš čas in meritev.")))
       , D("Varnost in prva pomoč", "Preventiva in ukrepanje.", """
**Preventiva**: varna igrala in podlaga, zaščita vtičnic in robov, nadzor pri vodi, pravila v prostoru in na sprehodu (rumene majice, par), čistila in zdravila zaklenjena.

| Stanje | Prva pomoč |
| tujek v dihalih (zavesten otrok) | 5 udarcev med lopatici, nato 5 stisov trebuha (pri dojenčku prsni stisi) |
| vročinski krči | zaščiti pred poškodbo, ne vtikaj ničesar v usta, ohlajaj, 112 ob prvem krču |
| krvavitev iz nosu | glava rahlo naprej, stisni nosnici 10 min |
| opeklina | hladi z mlačno vodo 10–20 min |
| ugriz klopa | odstrani s pinceto, razkuži, zapiši datum |""",
         T("Ukrepaj ob dušenju", "Triletnik med kosilom se zakašlja, ne more govoriti in postaja moder. Kaj narediš?", "»prva pomoč«, »dušenje«.", "tujek; prva pomoč",
           ("Ocena.", "Popolna zapora dihalne poti."),
           ("Ukrep.", "5 udarcev med lopatici, nato 5 stisov trebuha; izmenjuj."),
           ("Klic.", "Nekdo kliče 112; ob nezavesti začni oživljanje.")))]),
]
