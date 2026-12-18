# Zdravstvena nega, poklicna matura, spomladanski rok 2014 (P141-S301-1-1 in 1-2, 11. junij 2014). Naloge RIC, rešitve po
# navodilih za ocenjevanje P141-S301-1-3; razlage so naše. Do leta 2019 je izpit imel dve izpitni poli.
LETO, ROK = 2014, "spomladanski"
DATUM = "sreda, 11. junij 2014"
MINUT = (40, 60)
TOCKE = (30, 30)
RIC = {
    "pola1": "https://www.ric.si/mma/p141-s301-1-1/2014100714341535/?m=1412685255",
    "pola2": "https://www.ric.si/mma/p141-s301-1-2/2014100714341655/?m=1412685256",
    "ocenjevanje": "https://www.ric.si/mma/p141-s301-1-3/2014100714341789/?m=1412685257",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

POLA1 = [
    M(INT, "Katera trditev je pravilna?", ["Adipositas je izguba telesne in mišične mase z izčrpanostjo.", "Disfagija je motnja požiranja z občutkom ustavljanja hrane v požiralniku.",
                                          "Kaheksija je kopičenje maščevja.", "Dispepsija je boleče požiranje."], "B",
      "Adipositas in kaheksija sta zamenjana: adipositas je debelost, kaheksija huda shiranost. Dispepsija je slaba prebava."),
    M(ZA, "Katera trditev je pravilna?", ["Kussmaulovo dihanje je plitvo, pogosto in kratko.", "Hiperventilacija je varovalno dihanje.", "Hipoventilacija je čezmerno stopnjevanje dihanja.", "Stridor nastane zaradi zožitve dihalnih poti."], "D",
      "Kussmaulovo dihanje je globoko in hitro (pri ketoacidozi), hipoventilacija pa je zmanjšano dihanje."),
    M(ZA, "Tenezem je", ["napihnjenost trebuha.", "bruhanje blata pri zapori črevesja.", "stalno, boleče siljenje na blato.", "krvavitev iz danke."], "C", "A je meteorizem, B miserere."),
    M(ZA, "Urinska inkontinenca med naporom se kaže kot", ["nenadna močna potreba po uriniranju.", "uhajanje urina med kašljanjem, kihanjem, napenjanjem.", "uhajanje majhnih količin iz polnega mehurja.", "nezmožnost priti do stranišča."], "B",
      "A je urgentna, C prelivna, D funkcionalna inkontinenca."),
    M(ZA, "Druga stopnja razjede zaradi pritiska se kaže kot", ["povrhnja poškodba z odrgnino ali mehurjem.", "poškodba vseh plasti kože in podkožja.", "rdečina, ki ne izgine.", "poškodba do kosti."], "A", "Druga stopnja razjede zaradi pritiska je povrhnja poškodba kože z odrgnino ali mehurjem; prva stopnja je rdečina, ki ne izgine."),
    M(ZA, "Depedikulacija je", ["odstranjevanje dlak pod pazduho.", "odstranjevanje uši z lasišča.", "odstranjevanje trde kože na nogah.", "urejanje nohtov na nogah."], "B", "Pediculus je latinsko ime za uš."),
    M(POS, "Sredstvo za uspavanje strokovno imenujemo", ["narkotik.", "sedativ.", "anestetik.", "hipnotik."], "D", "Sedativ pomirja, hipnotik uspava."),
    M(PP, "Poškodovanec ima odprti pnevmotoraks. Kako ukrepamo?", ["112, kisik, hrbtni položaj s podloženimi koleni.", "112, sterilna gaza, rano nepredušno zapremo s folijo PVC, polsedeči položaj.",
                                                                 "112, sterilna gaza, stabilni bočni položaj.", "112, sterilna gaza, hrbtni položaj z dvignjenimi nogami."], "B",
      "Skozi rano vdira zrak v prsni koš in pljučno krilo se sesede; nepredušna obveza to prepreči. Danes se uporablja obveza, prilepljena na treh straneh, ali posebna obloga z ventilom."),
    M(PP, "Kako pravilno ukrepamo pri sinkopi?", ["Takoj ga dvignemo v polsedeči položaj in damo piti.", "Ne premikamo ga in pokličemo 112.", "Dvignemo mu noge in omogočimo svež zrak.", "Takoj ga posedemo in zavarujemo."], "C", "Pri sinkopi (kratkotrajni nezavesti zaradi slabše prekrvitve možganov) pacientu dvignemo noge in zagotovimo svež zrak."),
    M(INT, "Kaj je prekanceroza?", ["Predstopnja maligne novotvorbe.", "Maligni tumor veziva.", "Maligni tumor epitela.", "Novotvorba, bula."], "A", "B je sarkom, C karcinom, D tumor."),
    M(ZO, "Funkcija placente je, da", ["omili plodove gibe.", "varuje plod pred poškodbami.", "vzdržuje stalno temperaturo ploda.", "dovaja plodu kisik in hranilne snovi."], "D", "Plod pred udarci varuje plodovnica."),
    M(ZA, "V kateri položaj namestimo pacienta pri dispneji? (A ravno na hrbtu z blazino pod glavo, B polsedeči položaj z dvignjenim vzglavjem, C na hrbtu z nogami višje od glave, D na boku z nogami višje od glave)",
      ["A.", "B.", "C.", "D."], "B", "Ko pacient sedi, se prepona spusti in pljuča se lažje razpnejo."),
    K(ZA, 1, "Povežite (1 90/55, 2 120/80, 3 135/85, 4 150/90 mm Hg): normotenzija; hipertenzija; hipotenzija; predstopnja hipertenzije.", "2, 4, 1, 3", ""),
    K(ZA, 1, "Povežite ukrep (1 inkontinenca, 2 retenca urina, 3 hemoroidi, 4 diareja): izogibanje pikantni, mastni hrani; koprokultura; vaje za medenično dno; stalni urinski kateter.", "3, 4, 1, 2", ""),
    K(INT, 1, "Povežite prehrano (1 celiakija, 2 sideropenična anemija, 3 glomerulonefritis, 4 obstipacija): veliko vlaknin; veliko železa; brez glutena; manj soli.", "4, 2, 1, 3", ""),
    K(POS, 1, "Povežite (1 spirometrija, 2 elektromiografija, 3 elektrokardiografija, 4 elektroencefalografija): motnje srčnega ritma; delovanje pljuč; dejavnost možganske skorje; dejavnost mišic.", "3, 1, 4, 2", ""),
    K(INT, 1, "Povežite ukrep (1 pljučnica, 2 žolčni kamni, 3 obstipacija, 4 hipertenzija): manj jajčnega rumenjaka; čistilna klizma; proste dihalne poti; manj soli.", "2, 3, 1, 4", ""),
    K(DUS, 1, "Povežite (1 iluzija, 2 anksioznost, 3 avtizem, 4 blodnja): zgrešene misli, ki se jih pacient trdno oklepa; popačeno zaznavanje; razvojna motnja s težavami v socialni komunikaciji; tesnoba brez stvarnega razloga.",
      "4, 1, 3, 2", "Pri iluziji človek napačno zazna nekaj, kar obstaja (npr. senco vidi kot človeka); pri halucinaciji zazna nekaj, česar ni."),
    K(INT, 1, "Povežite bolezen z opisom (1 pomanjkanje železa, 2 motnja strjevanja, 3 razpad rdečih krvničk, 4 maligna bolezen krvi): hemofilija; hemolitična anemija; sideropenična anemija; levkemija.", "2, 3, 1, 4", ""),
    K(PP, 1, "Razvrstite poškodovance (1 najprej): nezavest; poškodba hrbtenice; odprti zlom golenice.", "1, 3, 2", ""),
    K(ZA, 1, "Kaj je ortopneja?", "težko dihanje med ležanjem, ki izgine, ko se pacient usede ali vstane", ""),
    K(VAR, 1, "Pacient s črevesno okužbo je v kontaktni izolaciji. Katero osebno varovalno opremo uporabimo pri posteljni kopeli (tri)?", "tri od: rokavice, maska, predpasnik, zaščitni plašč", ""),
    K(DUS, 2, "Naštejte pet znakov depresije.", "pet od: slabo razpoloženje, manj energije, manj veselja in zanimanja, slaba zbranost, utrujenost, nespečnost, spremenjen apetit, krivda, nemir, manjši libido, samomorilne misli, hujšanje, telesne bolečine, umik vase, zanemarjanje higiene",
      "Za pet ali štiri 2 točki."),
    K(VAR, 1, "Kaj je asepsa?", "stanje popolne odsotnosti mikroorganizmov in njihovih spor", ""),
    K(ZO, 1, "Mati doji, a otrok ne pridobiva teže. Kako ugotovimo, ali ima dovolj mleka?", "otroka stehtamo pred dojenjem in po njem pod enakimi pogoji", "Razlika v teži je količina posesanega mleka."),
    K(ZO, 2, "Petmesečni dojenček ima drisko; mati ga še doji. Naštejte pet intervencij.", "pet od: dojenje, oralna rehidracijska raztopina, zadostna hidracija, infuzija po naročilu, tehtanje, anogenitalna nega, opazovanje izločkov, odvzem blata, vitalne funkcije",
      "Za pet 2 točki, za štiri 1 točka."),
    K(VAR, 2, "Opišite pravilno ravnanje s sterilnim materialom (pet).", "pet od: set odložimo na čisto razkuženo površino, preverimo suho in nepoškodovano ovojnino, preverimo rok sterilnosti in indikator, umijemo in razkužimo roke, odpiramo le za zavihke, robovi ovojnine niso sterilni, uporabljamo aseptično tehniko nedotikanja",
      "Za pet ali štiri 2 točki."),
]

POLA2 = [
    S("Driska", [INT], "Pacient je čez dan sedemkrat odvajal tekoče blato, ima krče v trebuhu in se zelo slabo počuti.", [
        P(1, "Naštejte tri vzroke driske.", "tri od: slabo prežvečena hrana, strah in napetost, črevesne okužbe, vnetne bolezni črevesja, preobčutljivost za živila, malabsorpcija (celiakija), stranski učinki zdravil", ""),
        P(2, "Katere intervencije izvajamo pri prehranjevanju in pitju (štiri)?", "štiri od: vsaj 3000 ml tekočine na dan (per os ali infuzija), elektroliti po naročilu, lahka hrana v manjših obrokih, bilanca tekočin, tehtanje", "Za štiri ali tri 2 točki, za dve 1 točka."),
        P(1, "Katere intervencije izvajamo pri osebni higieni (tri)?", "tri od: umivanje rok, anogenitalna nega, čista in suha koža z zaščitno kremo, opazovanje turgorja in znakov dehidracije", ""),
    ]),
    S("Preprečevanje globoke venske tromboze", [KIR], "Pacient je zaradi obsežne operacije in oviranega gibanja ogrožen za globoko vensko trombozo.", [
        P(2, "Opišite štiri intervencije za preprečevanje tromboze.", "štiri od: zgodnje vstajanje, elastični povoj ali kompresijske nogavice, gibanje, antikoagulanti po naročilu, vaje za noge, prehrana z manj maščob, izogibanje dolgemu stanju in sedenju, brez vroče kopeli, savne in tesnih oblačil, odsvetujemo hormonsko kontracepcijo, opustitev kajenja in alkohola", ""),
        P(1, "Kateri je nevaren zaplet globoke venske tromboze?", "pljučna embolija", ""),
    ]),
    S("Bolečina", [INT], "Pacient z rakom navaja hude bolečine.", [
        P(1, "Opišite besedno izražanje bolečine.", "pacient pove, kje in kako ga boli; joka, stoka ali vpije; spremeni se višina, ton in jakost glasu", ""),
        P(2, "Opišite nebesedno izražanje bolečine (štiri).", "štiri od: spremenjena mimika in trpeč izraz, spremenjena drža, ovirano gibanje, razdražljivost, jeza, obup, tesnoba, umik iz socialnih stikov, tahikardija, tahipneja, hipertenzija, potenje, razširjene zenice",
          "Za štiri ali tri 2 točki, za dve 1 točka."),
        P(2, "Kaj opazujemo pri pacientu z bolečino (pet)?", "pet od: kako izraža bolečino, lastnosti, mesto, jakost, trajanje, kdaj se pojavi in kaj jo ublaži ali poslabša, vitalne funkcije, vpliv na vsakodnevne aktivnosti, nespečnost in neješčnost, zavest in čustvene spremembe, vpliv na kakovost življenja",
          "Za pet 2 točki, za štiri 1 točka. Jakost ocenimo z lestvico (npr. VAS 0–10)."),
    ]),
    S("Poškodba hrbtenice", [PP], "Delavec je padel z lestve; obstaja sum poškodbe hrbtenice.", [
        P(1, "Kdaj obstaja sum poškodbe hrbtenice (tri)?", "tri od: padec na hrbet, glavo, zadnjico ali noge, močan udarec v glavo ali hrbtenico, nenadni močni sunki glave, prometna nesreča, padec z višine", ""),
        P(2, "Naštejte pet znakov poškodbe hrbtenice.", "pet od: močna bolečina, oteklina ali podplutba, deformacija, glava postrani in trd vrat, zmanjšana gibljivost, krč mišic, slabša občutljivost in mravljinčenje, ohromelost pod mestom poškodbe, inkontinenca",
          "Za pet ali štiri 2 točki."),
        P(2, "Opišite ukrepe prve pomoči.", "varnost in ocena stanja, poškodovanca ne premikamo, če ni v življenjski nevarnosti, klic 112, najprej imobiliziramo vrat, premikanje z najmanj štirimi osebami brez upogibanja, imobilizacija na trdi podlagi (zajemalna nosila) s pasovi, prevoz z reševalnim vozilom, pomirjanje in vitalne funkcije, nezavestnega najprej imobiliziramo in nato obrnemo na bok",
          "Napačno premikanje lahko poškoduje hrbtenjačo in povzroči trajno ohromelost."),
    ]),
    S("Možganska kap", [INT, STA], "Pacient ima po možganski kapi levostransko hemiplegijo.", [
        P(2, "Naštejte pet simptomov možganske kapi.", "pet od: nenadna oslabelost ali odrevenelost, hemipareza ali hemiplegija, ohromelost polovice obraza, otežen govor ali razumevanje, motnje pisanja in računanja, motnje vida, izguba sluha, motnje ravnotežja, težave pri požiranju, inkontinenca, nezavest, močan glavobol",
          "Za pet 2 točki, za štiri 1 točka."),
        P(1, "Opišite tri intervencije pri spanju in počitku.", "tri od: prijetno umirjeno okolje, brez hrupa in močne svetlobe, čista prezračena soba, blaga svetloba, osebna higiena pred spanjem", ""),
        P(1, "Kakšna je smer umivanja pri levostranski hemiplegiji?", "od zdrave proti hromi strani, torej od desne proti levi", ""),
        P(1, "Kako oblečemo in slečemo pacienta z levostransko hemiplegijo?", "pri oblačenju najprej levo (prizadeto) okončino, pri slačenju najprej desno (zdravo)", ""),
    ]),
    S("Apendicitis", [KIR], "Pacientka je bila operirana zaradi akutnega apendicitisa.", [
        P(1, "Kaj je apendicitis?", "vnetje slepiča (črvastega izrastka)", ""),
        P(2, "Kdaj mora medicinska sestra po operaciji obvestiti zdravnika (štiri)?", "štiri od: nenadna sprememba vitalnih funkcij, težave z dihanjem, nemir, potenje, motnje zavesti, močne bolečine, močnejša krvavitev iz rane ali drena, manj urina",
          "Nemir, potenje in hiter pulz so lahko zgodnji znaki notranje krvavitve."),
    ]),
    S("Okužba dihal pri dojenčku", [ZO], "Desetmesečni dojenček preboleva akutno okužbo dihal in ima zvišano temperaturo.", [
        P(1, "Naštejte tri znake akutne okužbe dihal.", "tri od: dispneja, kašelj, izcedek iz nosu, stridor, tahipneja, hropenje, kihanje, piskanje, cianoza, hipoksija, vročina", ""),
        P(2, "Razložite pet intervencij pri dihanju.", "pet od: vitalne funkcije (dihanje, temperatura), umirjeno delo in otroka ne puščamo samega, dvignjeno vzglavje in menjavanje položaja, mikroklima (okoli 20 °C, vlažnost do 80 %), odstranjevanje sluzi, aspiracija (po inhalaciji, pred hranjenjem in spanjem), pestovanje in tekočina, opazovanje kašlja, vlaženje nosu s fiziološko raztopino, inhalacije in kisik po naročilu, respiratorna fizioterapija",
          "Za pet 2 točki, za štiri 1 točka."),
        P(2, "Razložite pet intervencij pri povišani temperaturi.", "pet od: fizikalno (mlačni ovitki, kopel) in z antipiretiki po naročilu zniževanje temperature, več tekočine, bilanca tekočin, lahka vitaminska hrana po malem, lahka oblačila in menjava ob potenju, primerna mikroklima in mir, počitek z lahnim pokrivanjem, nega ust in ustnic, opazovanje otroka, pogostejše merjenje temperature, vključevanje staršev",
          "Za pet 2 točki, za štiri 1 točka."),
    ]),
]
