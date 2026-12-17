# Geografija, jesenski rok 2020, 1. izpitni dan (M202-501-1-1, M202-501-1-2, navodila M202-501-1-3)
LETO = 2020
ROK = "jesenski"
DATUM = "27. avgust 2020"
RIC = {
    "pola1": "https://www.ric.si/mma/m202-501-1-1-pdf/2021042913072406/?m=1619694444",
    "pola2": "https://www.ric.si/mma/m202-501-1-2-pdf/2021042913072481/?m=1619694444",
    "ocenjevanje": "https://www.ric.si/mma/m202-501-1-3-pdf/2021042913072492/?m=1619694444",
}

POJ2 = "Za popolno pojasnitev 2 točki, za samo opis 1 točka."
POJ1 = "Za popolno pojasnitev 1 točka, za samo opis 0 točk."
DVE2 = "Za dve pojasnitvi 2 točki, za eno pojasnitev ali dva opisa 1 točka."
DA2 = "Če kandidat poleg dveh pravilnih rešitev napiše še en DA, 1 točka. Če napiše več DA, 0 točk."

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 1: Obča geografija – Regionalna geografija sveta in Evrope
# ---------------------------------------------------------------------------------------------------------------
POLA1 = [
    R("Obča", [
        Q(OBCA, 2, """Razložite dva različna vpliva reliefa na razlike v podnebju.

1 ______
2 ______""",
          ["(2) dve od: Z nadmorsko višino padajo temperature. / Z nadmorsko višino pada zračni tlak. / Prisojna pobočja so "
           "toplejša. / Osojna pobočja so hladnejša. / Na privetrnih pobočjih je večja količina padavin. / Na zavetrnih "
           "pobočjih je manj padavin / je sušnejše. / Vpliva na različno količino padavin. / Gorovje spremeni smer "
           "vetrov. / V kotlinah / dolinah / kraških globelih se pojavlja temperaturni obrat. / Z višjo nadmorsko višino "
           "narašča količina padavin."],
          dodatno="Iz razlage mora biti razviden vpliv reliefa na temperature, tlak ali padavine."),
        Q(OBCA, 2, """Obkrožite DA, če je trditev pravilna, ali NE, če je napačna. Svojo odločitev utemeljite.

Na Indokitajskem polotoku je julija in avgusta običajno veliko suhih, sončnih dni. DA NE
Utemeljitev: ______""",
          ["(1) NE",
           "(1) ena od: Vpliv poletnega monsuna. / Vetrovi / monsuni iz oceana bodo prinašali vlažen zrak / padavine. / Je "
           "pod vplivom vlažnih vetrov / vetrov iz oceana."]),
        Q(OBCA, 2, """Glede na sliko 1, na kateri so s črkami A, B, C in D označena območja stalnega visokega in nizkega zračnega tlaka na severni polobli, napišite DA na črti pred pravilnima trditvama.

______ V pasu, označenem s črko D, zaradi visokih temperatur prevladuje spuščanje zraka.
______ V pasu, označenem s črko A, je območje polarne fronte.
______ V območju med pasovoma, označenima s črkama B in C, je prevladujoča smer vetrov od jugozahoda proti severovzhodu.
______ V pasu, označenem s črko B, je zaradi stekanja hladnega in toplega zraka nizka količina padavin.
______ Prevladujoči vetrovi, ki pihajo med pasovoma, označenima s črkama C in D, vplivajo na višjo količino padavin na vzhodu celin.""",
          ["(2) DA pri tretji trditvi (med B in C vetrovi od jugozahoda proti severovzhodu) in pri peti trditvi (vetrovi "
           "med C in D – več padavin na vzhodu celin)"],
          dodatno=DA2,
          slika="Slika 1: shema severne poloble s pasovi tlaka: A ob tečaju, B okoli 60° (polarna fronta), C okoli 30° "
                "(subtropski visoki tlak), D ob ekvatorju."),
        Q(OBCA, 2, "Na sliki 3 je s kvadrati označenih pet območij na Zemlji. V dva ustrezna kvadrata vpišite črki "
                   "klimogramov na sliki 2, ki prikazujeta podnebne značilnosti posameznega območja.",
          ["(2) B v kvadratu na severovzhodu Sibirije; A v kvadratu na vzhodu Avstralije"],
          slika="Slika 2: klimogram A (883 mm) – topel vse leto, januar okoli 25 °C, julij okoli 13 °C, več padavin "
                "maja–avgusta (južna polobla); klimogram B (190 mm) – januar okoli −40 °C, julij okoli 20 °C, malo "
                "padavin. Slika 3: zemljevid sveta s petimi kvadrati: zahod Severne Amerike, osrednja Azija, severovzhodna "
                "Sibirija, Južna Amerika (Argentina) in vzhod Avstralije."),
        Q(OBCA, 2, "V krajše, vsebinsko smiselno besedilo povežite vse navedene pojme: vremenska fronta, kondenzacija, "
                   "zračni pritisk, adiabatno ohlajanje.",
          ["(2) ena od:",
           "• V vremenski fronti se stekata topli in hladni zrak. Topli zrak je lažji, zato se ob hladnem dviga. Nastane "
           "območje nizkega zračnega tlaka. Pri dvigovanju se zrak adiabatno ohlaja, zato pride do kondenzacije.",
           "• Območje nizkega zračnega tlaka, kjer se stekata toplejši in hladnejši zrak, imenujemo vremenska fronta. Ker "
           "se v njej zrak dviguje, se spremeni zračni tlak. Pri dvigovanju se zrak ohlaja, zato pride do kondenzacije …"],
          dodatno="Za smiselno uporabljene štiri pojme 2 točki, za tri ali dva 1 točka."),
    ]),
    R("Svet 1", [
        Q(SVET, 1, "Imenujte tip naravnega rastlinstva, ki ga prikazuje slika 11 v barvni prilogi.",
          ["(1) savansko rastlinstvo / savana"],
          slika="Slika 11 (barvna priloga): fotografija visoke suhe trave s posameznimi drevesi in žirafo (Uganda)."),
        Q(SVET, 2, """Na sliki 12 v barvni prilogi je prikazana razširjenost prsti po svetu. Imenujte tipa prsti na območjih, označenih s črkama A in B.

A: ______
B: ______""",
          ["(1) A, ena od: rdečkasto rumene prsti / rdeče in rumene prsti / prsti vročih in vlažnih predelov / feralsoli / "
           "rdeče (feralitne) / tropske rdeče prsti",
           "(1) B, ena od: podzoli / sive sprane prsti"],
          slika="Slika 12 (barvna priloga): zemljevid skupin prsti sveta; A je v osrednji Afriki (Kongo), B v severni "
                "Rusiji (Sibirija)."),
        Q(SVET, 2, """V preglednici s črko X označite pravilni trditvi.

______ Vodovje je najpomembnejši pedogenetski dejavnik.
______ Tropske rdeče prsti so slabo rodovitne.
______ Oljka je značilna sredozemska rastlina.
______ Človekov vpliv na krčenje tropskega deževnega gozda je zanemarljiv.""",
          ["(2) X pri: »Tropske rdeče prsti so slabo rodovitne.« in »Oljka je značilna sredozemska rastlina.«"]),
        Q(SVET, 3, """Opišite dve značilnosti tundrskega rastlinstva in imenujte podnebni element, ki odločilno vpliva na to rastlinstvo.

Značilnost:
1 ______
2 ______
Podnebni element: ______""",
          ["(2) dve od: mahovi in lišaji; pritlikavo grmičevje; ni gozda; v subpolarnem pasu; rastlinstvo prilagojeno na "
           "nizke temperature / vlažne razmere; prevladujejo hladnoljubne rastline; živopisne cvetnice; kratka "
           "vegetacijska doba; kratek čas razmnoževanja …",
           "(1) temperatura"]),
        Q(SVET, 2, "Z vzrokom in posledico pojasnite vpliv človeka na širjenje puščav v Sahelu.",
          ["(2) ena od:",
           "• Zaradi čezmernega krčenja rastlinstva se to ne more obnavljati / je manjše zadrževanje vode.",
           "• Zaradi pretirane / neustrezne obdelave tal vetrna erozija odnaša prst.",
           "• Podnebne spremembe povzročajo vse daljše suše / propad rastlinstva.",
           "• Zaradi vse višjih temperatur in suš se rastje umika puščavi.",
           "• Zaradi vse hujših suš se rastlinstvo ne more obnavljati.",
           "• Zaradi čezmerne paše se rastlinstvo ne more obnavljati …"],
          dodatno=POJ2),
    ]),
    R("Svet 2", [
        Q(SVET, 2, """Glede na sliko 13 v barvni prilogi, ki prikazuje BDP v ameriških dolarjih na prebivalca po državah sveta za leto 2011, imenujte eno izmed držav Latinske Amerike, ki ima najvišji BDP na prebivalca. Obkrožite enega izmed navedenih kriterijev, ki ni zajet pri izračunu indeksa človekovega razvoja.

Država: ______
KRITERIJI: delež pismenih · stopnja izobrazbe · število avtomobilov na 1000 prebivalcev · pričakovana življenjska doba""",
          ["(1) ena od: Venezuela / Urugvaj / Čile / Francoska Gvajana",
           "(1) število avtomobilov na 1000 prebivalcev"],
          slika="Slika 13 (barvna priloga): zemljevid BDP na prebivalca 2011 (od pod 400 do nad 51 200 USD); v Latinski "
                "Ameriki so najtemnejše (12 800–25 600 USD) Venezuela, Čile, Urugvaj in Francoska Gvajana."),
        Q(SVET, 2, """Sliki 4 in 5 prikazujeta proizvodnjo in zaloge nafte v svetu. Napišite številko tiste slike, ki prikazuje zaloge nafte v svetu, in obkrožite državo z največjo proizvodnjo nafte v Aziji.

Številka slike: ______
DRŽAVE: Afganistan · Izrael · Saudova Arabija · Turčija · Egipt""",
          ["(1) slika 4", "(1) Saudova Arabija"],
          slika="Slika 4: tortni diagram – Bližnji vzhod 64 %, Afrika 9 %, Srednja in Južna Amerika 9 %, Severna Amerika "
                "8 %, SND 6 %, drugo 4 %, Evropa 2 %. Slika 5: Bližnji vzhod 31 %, Severna Amerika 19 %, drugo 11 %, SND "
                "10 %, Evropa 10 %, Afrika 10 %, Srednja in Južna Amerika 9 %."),
        Q(SVET, 2, """Slika 14 v barvni prilogi prikazuje eno od novih industrijskih območij v ZDA. Opišite družbeni dejavnik, ki je vplival na nastanek teh območij, in imenujte eno industrijsko panogo, ki je značilna za ta območja.

Opis: ______
Industrijska panoga: ______""",
          ["(1) ena od: bližina univerz; razvoj znanja; razvoj tehnologije; uporaba novih energetskih virov (nafta, "
           "zemeljski plin); urejena infrastruktura (prometna, telekomunikacijska); izobražena delovna sila; vlaganje "
           "kapitala",
           "(1) ena od: industrija računalniške opreme / računalniška / telekomunikacijska / IKT / oglaševalska / letalska "
           "/ vesoljska / industrija medicinske opreme / elektronska / biotehnologija / nanotehnologija"],
          slika="Slika 14 (barvna priloga): satelitski posnetek Silicijeve doline z logotipi podjetij Google, AMD, Intel, "
                "Cisco, Adobe, HP, Apple, eBay in Facebook."),
        Q(SVET, 2, """Slika 6 prikazuje spreminjanje deleža v izvozu najpomembnejšega kubanskega prehrambnega proizvoda v letih 1955, 1990 in 2005. Imenujte ta proizvod in razložite vzrok za upad izvoza tega proizvoda po letu 1990.

Prehrambni proizvod: ______
Razlaga: ______""",
          ["(1) ena od: sladkor / sladkorni trs",
           "(1) ena od: razpad Sovjetske zveze; izguba trga; padec cene sladkorja; ZDA še vedno ni umaknila blokade "
           "trgovanja (embarga)"],
          dodatno="Rešitve »tobak« ne upoštevamo.",
          slika="Slika 6: tortni diagrami izvoza kubanskega proizvoda: 1955 4,7 mil. t (ZDA 55 %, zahodne industrijske "
                "države 35 %); 1990 6,7 mil. t (Sovjetska zveza 53 %, druge članice SEV, Kitajska); 2005 1,9 mil. t "
                "(Rusija 45 %, Kitajska, zahodne države)."),
        Q(SVET, 2, """Avstralija in nekatere države v Afriki so pomembne svetovne izvoznice rud. Pojasnite različna vpliva družbenih razmer na značilnosti rudarstva v Avstraliji in Afriki.

Pojasnitev (Avstralija): ______
Pojasnitev (Afrika): ______""",
          ["(1) Avstralija, ena od: Zaradi neustrezne prometne infrastrukture na posameznih območjih nekaterih rud še ne "
           "izkoriščajo. / Zaradi gospodarske razvitosti / urejene infrastrukture izkoriščajo rudnike v notranjosti. / "
           "Zaradi gospodarske razvitosti je izkop rud mehaniziran …",
           "(1) Afrika, ena od: Zaradi kolonialne preteklosti je rudarstvo odvisno od tujega kapitala / znanja / "
           "multinacionalk. / Zaradi slabše razvitosti je rudarstvo slabše mehanizirano / je več nesreč. / Zaradi "
           "politične nestabilnosti / vojn so tuje družbe preusmerile dejavnost drugam / se je izvoz zmanjšal. / Zaradi "
           "pomanjkljive infrastrukture je izvoz otežen. / Zaradi nihanja cen rud prihaja do izkoriščanja delovne sile / "
           "korupcije / kriminala …"],
          dodatno="Za dve popolni različni pojasnitvi 2 točki, za eno popolno pojasnitev ali dva opisa 1 točka."),
    ]),
    R("Evropa 1", [
        Q(EVR, 2, """Na sliki 15 v barvni prilogi so s številkami od 1 do 5 označena gorovja Evrope. Izpišite številko tistega gorovja, ki je najstarejšega nastanka, in imenujte gorovje, označeno s številko 1.

Številka gorovja: ______
Ime gorovja: ______""",
          ["(1) 3", "(1) Pireneji"],
          slika="Slika 15 (barvna priloga): reliefna karta Evrope; gorovja: 1 med Španijo in Francijo, 2 v južni Franciji, "
                "3 na Škotskem, 4 v Srednji Evropi, 5 v Karpatih. Območja: A v Romuniji (Karpati), B v Panonski "
                "nižini, C v Bolgariji, D ob jadranski obali (Dinarsko gorstvo), E v osrednji Angliji."),
        Q(EVR, 2, """Napišite DA na črti pred dvema pravilnima trditvama.

______ Pribaltske države ležijo na Baltskem ščitu.
______ Ruska plošča je bila ledeniško preoblikovana v terciarju.
______ Ural je območje, bogato z rudami.
______ Nemško-poljsko nižavje prekrivajo morski in rečni sedimenti ter ledeniški nanosi.""",
          ["(2) DA pri: »Ural je območje, bogato z rudami.« in »Nemško-poljsko nižavje prekrivajo morski in rečni "
           "sedimenti ter ledeniški nanosi.«"],
          dodatno=DA2),
        Q(EVR, 2, """Nad slike 7, 8 in 9 s številkami od 1 do 3 zapišite pravilno časovno zaporedje nastajanja prikazane ledeniške reliefne oblike in jo imenujte.

Slika 7: ______  Slika 8: ______  Slika 9: ______
Reliefna oblika: ______""",
          ["(1) slika 7: 3, slika 8: 1, slika 9: 2", "(1) fjord"],
          slika="Sliki 7–9: blokdiagrami doline ob morju: slika 7 – U-dolina, ki jo je zalilo morje; slika 8 – rečna "
                "V-dolina v gorah; slika 9 – dolina, zapolnjena z ledenikom."),
        Q(EVR, 2, """Na sliki 15 v barvni prilogi so s črkami A, B, C in D označena območja Evrope. K opisu v preglednici pripišite črko tistega območja, za katero opis velja.

Opis | Črka
Nastalo je v obdobju alpidske orogeneze. Bližnja obala poteka vzporedno s slemenitvijo goratega zaledja. | ______
Nastalo je v terciarju s tektonskim ugrezanjem. Po območju teče reka Tisa. | ______""",
          ["(1) D", "(1) B"]),
        Q(EVR, 2, "Pojasnite vpliv geološkega nastanka na zgodnjo industrializacijo območja, ki je na sliki 15 v barvni "
                  "prilogi označeno s črko E.",
          ["(2) ena od:",
           "• Ker je območje starejšega nastanka, je bogato z rudami / energijskimi viri.",
           "• Ker je območje nastalo v kaledonski orogenezi / starejšem paleozoiku / paleozoiku, je bogato z železovo "
           "rudo / (črnim) premogom.",
           "• Zaradi pestre geološke zgradbe je območje bogato z rudami.",
           "• Zaradi nalaganja organskih snovi nastane premog."],
          dodatno=POJ2),
    ]),
    R("Evropa 2", [
        Q(EVR, 2, "Med naštetimi državami obkrožite dve z najslabšimi naravnimi pogoji za kmetijstvo.\n\nPoljska · "
                  "Velika Britanija · Finska · Češka · Črna gora",
          ["(1) Finska", "(1) Črna gora"]),
        Q(EVR, 2, """Glede na sliko 10 napišite eno izmed kmetijskih panog, s katerimi Nizozemska ne dosega stoodstotne samooskrbe, in opišite naravni vzrok za to.

Kmetijska panoga: ______
Opis: ______""",
          ["(1) ena od: poljedelstvo / sadjarstvo",
           "(1) ena od: večja vlažnost; kisle prsti; nižje temperature (poleti) / prevlažna poletja; silikatna matična "
           "podlaga"],
          slika="Slika 10: stopnja samooskrbe na Nizozemskem: pšenica 55 %, druge žitarice 11 %, sadje 42 %; krompir "
                "225 %, sladkor 196 %, zelenjava 238 %, maslo 352 %, sir 264 %, govedina 160 %, svinjina 280 %, "
                "perutnina 202 %, jajca 356 %."),
        Q(EVR, 2, """Napišite DA pred pravilnima trditvama o kmetijstvu Vzhodne Evrope.

______ Po propadu socializma je v državah Vzhodne Evrope začel naraščati pomen zasebnega kmetijstva.
______ Z nacionalizacijo kmetijskih površin so nastale majhne posesti.
______ Zaradi reorganizacije in privatizacije kmetijstva se je po letu 1990 kmetijska proizvodnja zmanjšala.
______ Intenzivnost kmetijstva v vzhodnoevropskih državah je v primerjavi z zahodnoevropskimi večja.""",
          ["(2) DA pri prvi in tretji trditvi"],
          dodatno=DA2),
        Q(EVR, 2, "Pojasnite pozitiven vpliv prevladujočega podnebja v Južni Evropi na kmetijstvo.",
          ["(2) ena od:",
           "• Zaradi višjih zimskih temperatur je razvito gojenje oljk, agrumov in vinske trte / manjša nevarnost pozeb.",
           "• Višje zimske temperature omogočajo gojenje zgodnje zelenjave.",
           "• Višje zimske temperature omogočajo zgodnjo setev žit in žetev pred poletno sušo.",
           "• Višje zimske temperature omogočajo pašo vse leto.",
           "• Višje temperature omogočajo več letin.",
           "• Zaradi jasnih in sončnih dni so pridelki kakovostnejši.",
           "• Zaradi milih zim je količina pridelka večja …"],
          dodatno=POJ2),
        Q(EVR, 2, "Pojasnite vpliv litoralizacije na kmetijstvo v notranjosti Grčije.",
          ["(2) ena od:",
           "• Zaradi odseljevanja na priobalna območja se kmetijstvo v notranjosti opušča / površine se zaraščajo.",
           "• Zaradi odseljevanja mladih na obalo v notranjosti ostaja starejše kmečko prebivalstvo.",
           "• Starejše kmečko prebivalstvo se ne zanima za intenzivne oblike kmetijstva / prevladuje samooskrbno / "
           "ekstenzivno kmetijstvo.",
           "• Na podeželju se ohranja tradicionalno kmetijstvo / gojenje oljk / paša drobnice.",
           "• Zaradi pozidave obale so nastale nove obdelovalne površine v zaledju.",
           "• V zaledju obale se je razvilo tržno / intenzivno kmetijstvo."],
          dodatno=POJ2),
    ]),
]

RAZ1 = {
    1: "Z višino temperatura pada (okoli 0,6 °C na 100 m) in zračni tlak se zniža. Na privetrnih pobočjih je več "
       "padavin, na zavetrnih manj, prisojna pobočja so toplejša od osojnih.",
    2: "Julija in avgusta nad Indokitajskim polotokom piha poletni monsun z oceana, ki prinaša vlažen zrak in obilno "
       "deževje – trditev je napačna.",
    3: "Med subtropskim visokim tlakom (C) in polarno fronto (B) pihajo zahodni vetrovi od jugozahoda proti "
       "severovzhodu. Pasati med C in D na vzhodnih obalah celin prinašajo vlago z morja. Ob ekvatorju (D) se zrak "
       "dviga, ne spušča.",
    4: "Klimogram B z zimami do −40 °C in le 190 mm padavin je iz severovzhodne Sibirije. Klimogram A s toplimi "
       "januarji je z južne poloble – vzhodna Avstralija.",
    5: "Primer: V vremenski fronti se srečata topel in hladen zrak; topli se dviga, zato je zračni tlak nizek. Pri "
       "dviganju se adiabatno ohlaja, vodna para se kondenzira v oblake in padavine.",
    6: "Visoka suha trava s posameznimi drevesi (akacije) in žirafo je savana.",
    7: "V vlažnih tropih Afrike (A) so rdečkasto rumene prsti (feralsoli), v tajgi severne Rusije (B) pa podzoli.",
    8: "Tropske rdeče prsti so revne s hranili, ker jih dež izpira; oljka je značilna sredozemska rastlina. Najpomembnejši "
       "pedogenetski dejavnik je podnebje, človek pa močno krči deževni gozd.",
    9: "V tundri rastejo mahovi, lišaji in pritlikavo grmičevje, gozda ni, vegetacijska doba je kratka. Odloča "
       "temperatura – poletja so prekratka in prehladna za drevesa.",
    10: "Ker raste prebivalstvo, ljudje čezmerno pasejo živino in sekajo grmovje za kurjavo. Tla ostanejo gola, veter "
        "odnaša prst in puščava se širi (dezertifikacija).",
    11: "Najvišji BDP v Latinski Ameriki imajo npr. Čile, Urugvaj in Venezuela. Indeks človekovega razvoja upošteva "
        "pričakovano življenjsko dobo, izobrazbo in dohodek, ne pa števila avtomobilov.",
    12: "Zaloge (slika 4) so izrazito zgoščene na Bližnjem vzhodu (64 %), proizvodnja je bolj razpršena. Največ nafte v "
        "Aziji načrpa Saudova Arabija.",
    13: "Silicijeva dolina je zrasla ob univerzah (Stanford) z izobraženo delovno silo in tveganim kapitalom; tu je "
        "računalniška in telekomunikacijska industrija.",
    14: "Kuba je izvažala predvsem sladkor, večinoma v Sovjetsko zvezo. Po njenem razpadu je izgubila glavni trg, "
        "embargo ZDA pa je ostal – izvoz je močno upadel.",
    15: "Avstralija je razvita: rudniki so sodobni in mehanizirani, ovira je le infrastruktura v notranjosti. V Afriki "
        "rudarstvo nadzirajo tuje družbe, ovirajo ga nestabilnost, slaba infrastruktura in izkoriščanje delavcev.",
    16: "Najstarejše je kaledonsko gorovje na Škotskem (3). Gorovje 1 med Španijo in Francijo so Pireneji.",
    17: "Ural je bogat z rudami, Nemško-poljsko nižavje pa prekrivajo morski, rečni in ledeniški nanosi. Pribaltske "
        "države niso na Baltskem ščitu, Rusko ploščo pa so ledeniki preoblikovali v pleistocenu.",
    18: "Najprej je reka izdolbla V-dolino (slika 8), nato jo je zapolnil ledenik (slika 9), po njegovem umiku pa jo je "
        "zalilo morje (slika 7) – fjord.",
    19: "Dinarsko gorstvo (D) je alpidsko, dalmatinska obala poteka vzporedno s slemeni. Panonska kotlina (B) se je "
        "ugreznila v terciarju, po njej teče Tisa.",
    20: "Osrednja Anglija (E) ima stare paleozojske kamnine z ležišči črnega premoga in železove rude, zato se je tu "
        "zgodaj razvila industrija.",
    21: "Finska ima hladno podnebje, kratko vegetacijsko dobo in revne prsti, Črna gora pa je gorata in kraška.",
    22: "Nizozemska ni samooskrbna z žiti in sadjem: podnebje je prevlažno, poletja hladna, prsti pogosto kisle in "
        "mokrotne, zato je bolj usmerjena v živinorejo.",
    23: "Po padcu socializma je raslo zasebno kmetijstvo, ob privatizaciji pa je proizvodnja sprva padla. "
        "Nacionalizacija je ustvarila velika državna posestva, intenzivnost pa je manjša kot na zahodu.",
    24: "Mile zime omogočajo gojenje oljk, agrumov in vinske trte, zgodnjo zelenjavo in pašo vse leto, veliko sonca "
        "pa daje kakovostne pridelke.",
    25: "Mladi se selijo na obalo, kjer so delovna mesta v turizmu, zato v notranjosti ostanejo starejši kmetje: "
        "kmetijstvo je ekstenzivno, polja se zaraščajo.",
}

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 2: Obča geografija – Geografija Slovenije
# ---------------------------------------------------------------------------------------------------------------
POLA2 = [
    R("Obča", [
        Q(OBCA, 2, """K navedeni državi in območju napišite prevladujočo vrsto turizma.

Vatikan: ______
Sredozemska obala poleti: ______""",
          ["(1) Vatikan, ena od: verski / romarski / kulturni turizem",
           "(1) Sredozemska obala, ena od: poletni / obalni / kopališki / obmorski turizem"]),
        Q(OBCA, 2, """Na sliki 9 v barvni prilogi je predstavljen delež turističnih prihodov med svetovnimi območji v obdobju 1950–2016. Opišite dva razloga za velik porast deleža turističnih prihodov v Azijo in Oceanijo vse od konca 70-ih let prejšnjega stoletja.

1 ______
2 ______""",
          ["(2) dve od: uspešen / hitrejši gospodarski razvoj; razvoj turističnih zmogljivosti; izboljšana prometna "
           "dostopnost; dvig kupne moči; obdobje brez vojn; politična stabilnost; večja promocija turizma; cenejši "
           "čarterski poleti; dvig kupne moči v razvitih delih sveta …"],
          slika="Slika 9 (barvna priloga): ploskovni graf deležev turističnih prihodov 1950–2016: Evropa z okoli 65 % na "
                "okoli 50 %, Azija in Oceanija z okoli 1 % na okoli 25 %."),
        Q(OBCA, 2, """V desnem stolpcu so s črkami označene trditve o različnih vrstah prometa. Pred vsako vrsto prometa v levem stolpcu vpišite ustrezno črko.

A Omogoča poceni prevoz ogromnih količin tovora med celinami.
B Omogoča hiter prevoz na večje razdalje.
C Omogoča prevoz od vrat do vrat.
D Je pomenil novo, najpomembnejšo obliko prometa v drugi polovici 19. stoletja.

______ Letalski promet
______ Cestni promet
______ Ladijski promet
______ Železniški promet""",
          ["(2) letalski: B; cestni: C; ladijski: A; železniški: D"],
          dodatno="Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka."),
        Q(OBCA, 2, """Slika 10 v barvni prilogi prikazuje gorsko pokrajino z jezerom. Opišite tri negativne učinke, ki bi jih turizem lahko povzročil v tem okolju.

1 ______
2 ______
3 ______""",
          ["(2) tri od: pretirana pozidava; onesnažena voda; uničenje živalstva in rastlinstva (v vodi); svetlobno "
           "onesnaževanje; erozija zaradi pretirane gradnje; obremenjevanje z odpadki; onesnaževanje s hrupom; več "
           "prometnega obremenjevanja …"],
          dodatno="Za tri pravilne rešitve 2 točki, za dve 1 točka.",
          slika="Slika 10 (barvna priloga): fotografija prozornega gorskega jezera (Jasna pri Kranjski Gori) z gozdom in "
                "visokimi gorami v ozadju."),
        Q(OBCA, 2, """Pojasnite eno pozitivno in eno negativno posledico razvoja pristanišč na gospodarske dejavnosti v okolici.

Pozitivna posledica: ______
Negativna posledica: ______""",
          ["(1) pozitivna posledica, ena od: Večje pristanišče zahteva več delovne sile, kar pomeni večjo zaposlenost. / "
           "Lokalna skupnost ima večji prihodek od dajatev. / Rast pristanišča zahteva boljšo prometno infrastrukturo, "
           "kar je ugodno za druge dejavnosti. / Možnost razvoja turizma (potniške ladje). / Industrija ob pristaniščih "
           "je konkurenčnejša zaradi nižjih prevoznih stroškov …",
           "(1) negativna posledica, ena od: Rast pristanišča jemlje prostor drugim dejavnostim (kmetijstvo, turizem …). / "
           "Velika pristanišča niso privlačna za kopališki turizem. / Kakovost zemljišč ob pristanišču ni ustrezna za "
           "številne dejavnosti. / Hrup in svetlobno onesnaževanje odganjata turiste. / Onesnaženo morje omejuje "
           "turizem …"],
          dodatno="Za popolni pojasnitvi 2 točki, za eno popolno pojasnitev ali dva opisa 1 točka."),
    ]),
    R("Slovenija 1", [
        Q(SLO, 2, """Na sliki 1 je obkroženo sotočje Drave, Meže in Mislinje. Na enak način obkrožite sotočje rek Selške in Poljanske Sore. Imenujte hidrološki pojem, ki ga označuje prekinjena črta na sliki 1.

Hidrološki pojem: ______""",
          ["(1) Obkroženo sotočje Selške in Poljanske Sore pri Škofji Loki.", "(1) ena od: razvodnica / razvodje"],
          slika="Slika 1: zemljevid rečne mreže Slovenije; obkroženo je sotočje pri Dravogradu, rdeča prekinjena črta "
                "poteka po zahodni Sloveniji od severa proti jugu (meja med jadranskim in črnomorskim povodjem); A je v "
                "vzhodni Sloveniji ob Savi."),
        Q(SLO, 2, """Opišite pozitivno vlogo mokrišč v pokrajini in imenujte največje mokrišče v Ljubljanski kotlini.

Opis: ______
Ime mokrišča: ______""",
          ["(1) ena od: zmanjšujejo hudourniško naravo rek; upočasnijo vodni odtok; zadržujejo vodo; omogočajo razgradnjo "
           "škodljivih snovi v vodi; so »ledvice« pokrajine / čistijo vodo; uravnavajo nihanje pretoka; ohranjajo "
           "biotsko pestrost; zmanjšujejo možnost poplav",
           "(1) Ljubljansko barje"]),
        Q(SLO, 2, "Obkrožite črki pred pravilnima trditvama o lastnostih slovenskega morja.",
          ["(1) A", "(1) B"],
          izbire=["Razlika med plimo in oseko navadno ni večja od 60 cm.",
                  "Temperaturna nihanja površinskega sloja morja so čez leto zelo velika.",
                  "Morski tok, ki se premika od jugovzhoda vzdolž italijanske obale, se v Tržaškem zalivu upočasni.",
                  "Slanost morja je pod svetovnim povprečjem."]),
        Q(SLO, 2, """Slike 2, 3 in 4 prikazujejo vodne pretoke treh slovenskih rek. Napišite številko slike, ki prikazuje vodni pretok reke na območju, ki je na sliki 1 v nalogi 6 označeno s črko A. Pojasnite vzrok za najnižji ali najvišji vodni pretok reke, ki ga prikazuje slika 2.

Številka slike: ______
Pojasnitev: ______""",
          ["(1) slika 3",
           "(1) ena od: Najnižji pretok je pozimi / februarja, ker je večina padavin v obliki snega / je snežni zadržek "
           "(retinenca) / zaradi nizkih temperatur. / Najvišji pretok je maja / junija / pozno spomladi zaradi taljenja "
           "snega v visokogorju. / Zaradi jesenskega viška padavin / submediteranskega padavinskega režima je pretok "
           "novembra visok."],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 1 točka, za samo opis 0 točk.",
          slika="Slike 2–4: hidrogrami (m³/s). Slika 2 (do okoli 15): nizko februarja, višek maja–junija in novembra. Slika "
                "3 (do okoli 75): visoko spomladi in jeseni (višek novembra–decembra), najnižje avgusta. Slika 4 (do okoli "
                "550): višek maja–junija, najnižje januarja."),
        Q(SLO, 2, "Slika 11 v barvni prilogi prikazuje presihajoče jezero v Sloveniji. Z opisom vzroka in posledice "
                  "pojasnite nastanek takih jezer.",
          ["(2) ena od:",
           "• Velika količina vode v kraškem podzemlju ne more odtekati, temveč se izlije po površju.",
           "• Razpoke v apnenčastem površju omogočajo dvig vode iz notranjosti.",
           "• Večja količina padavin zapolni kraško podzemlje in voda se skozi požiralnike, ponore, estavele izlije po "
           "površju.",
           "• Podzemno doteka več vode, kot so jo kraška tla sposobna sprejeti, in se izlije po površju.",
           "• Dotok vode je večji od odtoka skozi ponore, zato se voda izlije po površju.",
           "• Zaradi omejene prepustnosti podzemeljskih kanalov v apnencu voda zastaja na površju."],
          dodatno=POJ2,
          slika="Slika 11 (barvna priloga): fotografija modrega jezera sredi gozdnate kraške pokrajine (Pivška presihajoča "
                "jezera)."),
    ]),
    R("Slovenija 2", [
        Q(SLO, 2, """Posamezni trditvi v preglednici pripišite pojem, ki jo najbolj natančno opisuje. Izbirajte med naštetimi: imigranti, ekonomski migranti, zdomci, begunci.

Trditev | Pojem
Ljudje, ki so prišli v Slovenijo zaradi političnega, verskega in rasnega preganjanja ali naravne nesreče. | ______
Ljudje, ki so se iz gospodarskih vzrokov začasno izselili iz Slovenije. | ______""",
          ["(1) begunci", "(1) zdomci"]),
        Q(SLO, 1, "Obkrožite črko pred pravilno trditvijo.",
          ["(1) B"],
          izbire=["Število prebivalcev Slovenije je zadnjih deset let naraščalo izključno zaradi pozitivnega migracijskega "
                  "salda.",
                  "Povprečno število živorojenih otrok na žensko v rodni dobi v Sloveniji ne zagotavlja ohranjanja števila "
                  "prebivalstva.",
                  "Za središča treh največjih slovenskih mest je trenutno značilna največja rast števila prebivalcev v "
                  "državi."]),
        Q(SLO, 2, """Slika 12 v barvni prilogi prikazuje rodnost in umrljivost prebivalstva v Sloveniji med letoma 1930 in 2012. Napišite, katerega leta je bil naravni prirastek najnižji in približno število živorojenih leta 2000, ko je imela Slovenija 2 milijona prebivalcev.

Leto najnižjega naravnega prirastka: ______
Število živorojenih leta 2000: ______""",
          ["(1) 2003", "(1) med 17 000 in 19 000"],
          slika="Slika 12 (barvna priloga): stolpčni graf živorojenih in umrlih na 1000 prebivalcev za leta 1930–2012. "
                "Živorojeni: 1930 okoli 28 ‰, upad do okoli 9 ‰ leta 2000 in 8,8 ‰ leta 2003, nato rahel dvig na okoli "
                "11 ‰. Umrli: 1930 okoli 15 ‰, pozneje okoli 9–10 ‰ (2003 okoli 9,7 ‰)."),
        Q(SLO, 3, """Slika 5 prikazuje število priseljenih v Slovenijo in število odseljenih iz Slovenije po izbranih državah leta 2013. S črkami so označene Hrvaška, Italija in Avstrija. Izpišite črko, ki prikazuje Avstrijo, in pojasnite vzrok za razlike med priseljenimi in odseljenimi na primeru Bosne in Hercegovine.

Avstrija je prikazana s črko ______.
Pojasnitev: ______""",
          ["(1) A",
           "(2) ena od: Iz BiH se jih je več priselilo, ker je slabše gospodarsko razvita / ker je Slovenija bolj razvita. "
           "/ Iz BiH se seli veliko prebivalstva, ker imajo v Sloveniji veliko sorodnikov / zaradi tradicije / ker lažje "
           "dobijo zaposlitev / ker poznajo način življenja …"],
          dodatno="Pri pojasnitvi: za popolno pojasnitev 2 točki, za samo opis 1 točka.",
          slika="Slika 5: stolpčni graf priseljenih in odseljenih 2013 po državah. A: odseljeni okoli 1658, priseljeni "
                "okoli 319; Nemčija: odseljeni 1898, priseljeni 595; B: okoli 485 in 633; C: okoli 1420 in 1356; Bosna "
                "in Hercegovina: odseljeni 1657, priseljeni 3961."),
        Q(SLO, 2, """Pojasnite dva vzroka za nizko rodnost v Sloveniji.

1 ______
2 ______""",
          ["(2) dve od:",
           "• Zaradi načrtovanja družine se odločajo za otroke pozneje / za manj otrok.",
           "• Zaradi nižjega naravnega prirastka v preteklosti je manj žensk v rodni dobi.",
           "• Zaradi želje po redni zaposlitvi / izobrazbi je višja starost žensk ob rojstvu prvega otroka.",
           "• Zaradi zahtevnejših poklicev / kariere / večje zaposlenosti žensk se odločajo za manj otrok.",
           "• Zaradi višjega življenjskega standarda / želje po lagodnejšem življenju se odločajo za manj otrok.",
           "• Zaradi negotovih ekonomskih / zaposlitvenih / stanovanjskih razmer se odločajo za manj otrok.",
           "• Zaradi daljšanja življenjske dobe / več starejših je manjše število rojenih na 1000 prebivalcev.",
           "• Zaradi dostopnosti kontracepcije / pravice do splava / težav z neplodnostjo se rodi manj otrok."],
          dodatno=DVE2),
    ]),
    R("Slovenija – pokrajine 1", [
        Q(POK, 1, "Med navedenimi naselji obkrožite tisto, ki ne spada v Severovzhodno predalpsko hribovje.\n\nŠoštanj · "
                  "Velenje · Laško · Ravne na Koroškem · Slovenj Gradec",
          ["(1) Laško"]),
        Q(POK, 2, """Napišite DA na črti pred pravilnima trditvama o Ljubljanski kotlini.

______ Na karbonatnih nanosih Kranjsko-Sorškega polja in Ljubljanskega polja so se razvile evtrične rjave prsti.
______ Najstarejše konglomeratne terase so zelo primerne za poljedelstvo.
______ Ljubljanska kotlina je nastala s tektonskim ugrezanjem v terciarju, obdobju, iz katerega je tudi večina sedimentnih kamnin.
______ V tektonsko najmlajšem delu kotline so debele plasti peska, ilovice in gline.""",
          ["(2) DA pri prvi in četrti trditvi"],
          dodatno=DA2),
        Q(POK, 2, """Imenujte rečni (pretočni) režim, ki je prikazan na sliki 6, in obkrožite pokrajino v Predalpskih pokrajinah, po kateri teče reka s takim rečnim režimom.

Rečni (pretočni) režim: ______
POKRAJINE: Zgornja Savinjska dolina · Velenjska kotlina · Dravska dolina · Celjska kotlina""",
          ["(1) ena od: snežni / nivalni", "(1) Dravska dolina"],
          slika="Slika 6: hidrogram (m³/s): pozimi okoli 95, višek maja (okoli 255), nato postopen upad do okoli 110 "
                "decembra."),
        Q(POK, 1, "Imenujte tip podeželskega naselja na sliki 7.",
          ["(1) zaselek"],
          slika="Slika 7: fotografija manjše skupine nekaj hiš s cerkvijo na vzpetini, obdane s travniki."),
        Q(POK, 2, "Pojasnite pozitiven vpliv dobre prometne povezanosti na eno izmed družbenih sestav prebivalstva na "
                  "podeželju.",
          ["(2) ena od:",
           "• Prebivalstvo se lažje zaposluje v drugih krajih, zato je pestrejša zaposlitvena / dejavnostna sestava.",
           "• Zaposlovanje zunaj kraja bivanja povečuje dnevne migracije.",
           "• Prebivalstvo ni zaposleno samo v kmetijstvu, ampak v različnih sektorjih.",
           "• Mladi ostajajo na podeželju, kar prispeva k višji izobrazbeni sestavi.",
           "• Na podeželju je več (zaposlenega) aktivnega prebivalstva.",
           "• Zaradi manjšega odseljevanja se ohranja rodnost / naravni prirastek …"],
          dodatno=POJ2),
        Q(POK, 2, "Glede na sliko 13 v barvni prilogi, ki prikazuje prerez skozi Posavsko hribovje, pojasnite vpliv "
                  "kamninske zgradbe na gostejšo poselitev območja, ki je na sliki 13 v barvni prilogi označeno s črko A.",
          ["(2) ena od:",
           "• Zaradi mehkejših / manj odpornih / paleozojskih kamnin je površje uravnano / manj strmo / nižjih "
           "nadmorskih višin.",
           "• Zaradi neprepustnih kamnin je dostopnost do vode lažja.",
           "• Zaradi stika neprepustnih kamnin s prepustnimi so nastali kraški izviri / dostop do pitne vode."],
          dodatno=POJ2,
          slika="Slika 13 (barvna priloga): blokdiagram Posavskega hribovja: dolina s potokom med slemeni, A na položnem, "
                "obdelanem in poseljenem pobočju; ob strani sivi apnenčasti greben."),
    ]),
    R("Slovenija – pokrajine 2", [
        Q(POK, 2, """Imenujte mesto, ki je na sliki 8 označeno s črko A, in reko, ki je označena s črko B.

A (mesto): ______
B (reka): ______""",
          ["(1) A: Ptuj", "(1) B: Dravinja"],
          slika="Slika 8: zemljevid Obpanonskih pokrajin s številkami 1–5 (1 ob Krki pri Novem mestu, 2 med Celjem in "
                "Sotlo, 3 Dravsko-Ptujsko polje, 4 Slovenske gorice, 5 Pomurje ob Muri); A je mesto ob Dravi južno od "
                "Maribora, B reka med Celjem in Ptujem."),
        Q(POK, 2, """Trditvi opisujeta značilnosti dveh obpanonskih pokrajin. K vsaki trditvi pripišite številko pokrajine s slike 8 v nalogi 22, ki jo trditev opisuje.

______ Reka, ki teče po pokrajini, ima edinstven rečni ekosistem z razvejenimi rečnimi rokavi, mrtvicami in poplavnimi gozdovi.
______ Nekoč mokrotna dna dolin dveh največjih rek, ki sta razrezali terciarno gričevje, so po obsežnih melioracijah (posegi za izboljšanje kakovosti kmetijskih zemljišč) spremenili v njivske površine.""",
          ["(1) 5", "(1) 4"]),
        Q(POK, 2, """Ravnine in gričevja v Obpanonskih pokrajinah se med seboj močno razlikujejo. Preglednico dopolnite tako, da pri ravninah imenujete prevladujočo sedimentno kamnino, ki jih gradi, pri gričevjih pa prevladujočo zemljiško kategorijo (rabo tal) na osojnih pobočjih.

| Sedimentna kamnina | Zemljiška kategorija (raba tal) na osojnih pobočjih
Gričevja | | ______
Ravnine | ______ | """,
          ["(1) gričevja: gozd", "(1) ravnine, ena od: prod / pesek / prod in pesek"]),
        Q(POK, 2, """Imenujte vrsto turizma, ki se je razvil v Rogaški Slatini, ter navedite naravni vzrok za njegov razvoj.

Vrsta turizma: ______
Vzrok za razvoj: ______""",
          ["(1) ena od: zdraviliški / termalni / kopališki (turizem)",
           "(1) ena od: izviri tople / termalne / mineralne / zdravilne vode; termalni / mineralni vrelci; tektonske "
           "prelomnice; geotermalna voda"]),
        Q(POK, 2, "Pojasnite vzrok za slabšo turistično razvitost Haloz.",
          ["(2) ena od:",
           "• Zaradi slabše prometne dostopnosti / periferne lege je turistična obiskanost slabša.",
           "• Zaradi pomanjkanja kapitala je manj prenočitvenih zmogljivosti / nižja infrastrukturna opremljenost / manj "
           "vlaganj v obnovo kmetij / dopolnilne dejavnosti.",
           "• Zaradi tradicije / večjega deleža starejšega prebivalstva je manj vlog za nepovratna sredstva / se težje "
           "odločajo za turizem na kmetiji.",
           "• Zaradi odhajanja mladih / nižje izobrazbe / manjše zainteresiranosti je pridobljenih manj posojil / sredstev "
           "EU …"],
          dodatno=POJ2),
    ]),
]

RAZ2 = {
    1: "V Vatikan ljudje prihajajo iz verskih in kulturnih razlogov, na sredozemsko obalo poleti pa zaradi kopanja "
       "(kopališki turizem).",
    2: "Azijske države so se hitro gospodarsko razvile in politično umirile, zgradile so hotele in letališča, cenejši "
       "leti pa so jih približali turistom iz razvitega sveta.",
    3: "Letalo je hitro na velike razdalje (B), cesta omogoča prevoz od vrat do vrat (C), ladja poceni prevaža ogromne "
       "tovore (A), železnica je bila glavna novost 19. stoletja (D).",
    4: "Množični turizem bi ob jezeru prinesel pozidavo, onesnaženje vode, odpadke, hrup in promet ter uničil rastlinje "
       "in živali.",
    5: "Pristanišče prinaša delovna mesta in privabi industrijo zaradi cenejšega prevoza. Hkrati zavzame prostor, "
       "onesnažuje morje in odganja kopališki turizem.",
    6: "Selška in Poljanska Sora se stekata v Škofji Loki. Rdeča črta je razvodnica (med jadranskim in črnomorskim "
       "povodjem).",
    7: "Mokrišča zadržujejo vodo, blažijo poplave in čistijo vodo. Največje mokrišče v Ljubljanski kotlini je "
       "Ljubljansko barje.",
    8: "Razlika med plimo in oseko je navadno do 60 cm (A), temperatura morja niha od okoli 8 do 26 °C (B). Slanost je "
       "nad svetovnim povprečjem, tok ob italijanski obali pa teče proti severozahodu.",
    9: "Na vzhodu ob Savi (A) ima reka dežno-snežni režim z viškoma spomladi in jeseni (slika 3). Na sliki 2 je pozimi "
       "najnižji pretok, ker sneg ostaja v gorah, spomladi pa se tali.",
    10: "Ob obilnih padavinah se kraško podzemlje napolni, voda priteka hitreje, kot jo ponori lahko odvedejo, zato se "
        "dvigne na površje in nastane jezero; ko odteče, jezero presahne.",
    11: "Ljudje, ki bežijo pred preganjanjem ali nesrečo, so begunci. Tisti, ki začasno delajo v tujini, so zdomci.",
    12: "Rodnost v Sloveniji je okoli 1,6 otroka na žensko, za ohranjanje števila prebivalcev bi potrebovali 2,1 (B). "
        "Prebivalstvo raste predvsem, ne pa izključno zaradi priseljevanja, središča velikih mest pa se praznijo.",
    13: "Najnižji naravni prirastek je bil leta 2003, ko je bila rodnost najnižja (okoli 8,8 ‰). Leta 2000: 2 000 000 "
        "× 9 ‰ ≈ 18 000 živorojenih.",
    14: "V Avstrijo se je odselilo veliko več ljudi, kot se jih je priselilo – A. Iz BiH se v Slovenijo priseli veliko "
        "ljudi, ker je Slovenija bolj razvita, tam pa imajo sorodnike in lažje dobijo delo.",
    15: "Mladi pozno končajo šolanje in si težko uredijo delo in stanovanje, zato se za otroke odločajo pozneje in za "
        "manj otrok; žensk v rodni dobi je tudi manj.",
    16: "Laško leži v Posavskem hribovju (Vzhodno predalpsko hribovje), druga naselja so v Severovzhodnem predalpskem "
        "hribovju.",
    17: "Na karbonatnem produ so evtrične rjave prsti, najmlajši del kotline (Ljubljansko barje) pa je zasut z ilovico, "
        "glino in peskom. Stare terase imajo slabe kisle prsti in gozd, kotlina pa je mlajša (kvartar).",
    18: "En višek maja–junija, ko se tali sneg, in nizek pretok pozimi kažeta snežni režim – Drava v Dravski dolini.",
    19: "Nekaj hiš s cerkvijo na vzpetini je zaselek.",
    20: "Dobre ceste omogočajo vožnjo na delo v mesto, zato mladi ostanejo na podeželju: več je aktivnega in "
        "izobraženega prebivalstva, zaposlitvena sestava je pestrejša.",
    21: "Na mehkejših, neprepustnih paleozojskih kamninah je površje položnejše in voda je na voljo, zato je območje A "
        "gosteje poseljeno.",
    22: "Mesto A ob Dravi je Ptuj, reka B je Dravinja.",
    23: "Mura v Pomurju (5) ima rokave, mrtvice in poplavne gozdove. V Slovenskih goricah (4) so dolini Pesnice in "
        "Ščavnice melioracijami spremenili v njive.",
    24: "Osojna pobočja gričevij so hladnejša in vlažnejša, zato je tam gozd. Ravnine gradita prod in pesek.",
    25: "Rogaška Slatina ima zdraviliški turizem zaradi mineralnih izvirov ob tektonskih prelomih.",
    26: "Haloze so odmaknjene in slabo dostopne, mladi odhajajo, starejši pa nimajo kapitala za razvoj turizma na "
        "kmetijah, zato je turistov malo.",
}
