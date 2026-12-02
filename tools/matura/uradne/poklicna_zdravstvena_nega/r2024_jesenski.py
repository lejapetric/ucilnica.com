# Zdravstvena nega, poklicna matura, jesenski rok 2024 (P242-S301-1-1, 29. avgust 2024). Naloge RIC, rešitve po
# navodilih za ocenjevanje P242-S301-1-3; razlage so naše.
LETO, ROK = 2024, "jesenski"
DATUM = "četrtek, 29. avgust 2024"
MINUT = 100
TOCKE = (30, 30)
RIC = {
    "pola": "https://www.ric.si/mma/P242-S301-1-1.pdf/2025040611105350/?m=1743930653",
    "ocenjevanje": "https://www.ric.si/mma/P242-S301-1-3.pdf/2025040611105393/?m=1743930653",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

DEL1 = [
    M(PP, "Kateri so znaki podhladitve?", [
        "Pacienta mrazi, drgeta, je bled, koža in dlani so tople, oči imajo svetleč lesk.", "Glavobol, bolečine v mišicah, moti ga svetloba, koža je rdeča in topla.",
        "Gibi postanejo počasni in okorni, pacient je zaspan, zmeden, lahko ima halucinacije.", "Čezmerno znojenje, slab apetit, tahikardija, blaga do huda dehidracija."], "C",
      "Ko telesna temperatura pada, se upočasnita gibanje in delovanje možganov. A opisuje vročino v fazi dviga, D pa vročinsko izčrpanost."),
    M(ZA, "Kateri so vzroki za nastanek zastojne pljučnice?", [
        "Aspiracija tekočine ali hrane pri motnjah požiranja.", "Negibljivost, zaradi katere je dihanje plitvo in pljuča slabše predihana.",
        "Napihnjenost pljučnega tkiva in uničenje alveolarnih sten.", "Zapora pljučne arterije s krvnim strdkom."], "B",
      "A je aspiracijska pljučnica, C emfizem, D pljučna embolija."),
    M(ZA, "Po kateri lestvici ocenjujemo jakost bolečine?", ["Po vizualni analogni skali.", "Po lestvici ocene funkcioniranja.", "Po lestvici Braden.", "Po lestvici Waterlow."], "A",
      "Bradenova in Waterlowa lestvica ocenjujeta ogroženost za razjedo zaradi pritiska."),
    M(POS, "Katere ukrepe zdravstvene nege izvajamo po torakalni punkciji?", [
        "Leži na hrbtu brez vzglavnika, šesturna karenca hrane in pijače, merimo VF.", "Karenca do povrnitve požiralnega refleksa, pospremimo ga na torakoskopijo.",
        "Leži na trebuhu, pije dovolj tekočine, hrana z manj beljakovin in maščob.", "Opazujemo ga, merimo VF, pozorni smo na težave z dihanjem, pospremimo ga na rentgensko slikanje pljuč."], "D",
      "Rentgen pokaže, ali je ob punkciji nastal pnevmotoraks. A velja po lumbalni punkciji, B po bronhoskopiji."),
    M(PP, "V kateri položaj namestimo pacienta pri kardiogenem šoku?", ["Na hrbet, noge podložimo za 30 cm.", "Na hrbet, vodoravno na ravni podlagi.", "V polsedeči položaj z nogami, spuščenimi navzdol.",
                                                                  "V polsedeči položaj, noge podložimo za 30 cm."], "C",
      "Srce slabo črpa; s spuščenimi nogami zmanjšamo dotok krvi k srcu in olajšamo dihanje. Dvig nog (A) je za hipovolemični šok."),
    M(ZA, "Kateri obrok je najprimernejši za pacienta z drugo stopnjo stomatitisa?", [
        "Kremna brokolijeva juha, dušen nasekljan piščanec v omaki, pire krompir, sladoled.", "Paradižnikova juha, telečja pečenka, pečen krompir, zelena solata, limonada.",
        "Ocvrt puranji zrezek, ocvrt krompir, tatarska omaka, zeljnata solata, krof.", "Kislo zelje, kuhan krompir, pečen nasekljan svinjski zrezek, jabolko."], "A",
      "Vneta ustna sluznica potrebuje mehko, nekislo, nezačinjeno in ne prevročo hrano; mraz sladoleda blaži bolečino."),
    M(INT, "Kateri telesni dejavnosti sta primerni za pacienta z osteoporozo?", ["Tenis in alpsko smučanje.", "Plavanje in hoja.", "Gorski tek in kegljanje.", "Golf in drsanje."], "B",
      "Izogibamo se dejavnostim z nevarnostjo padca in sunkovitih obremenitev, ker so kosti krhke."),
    M(ZO, "S katerim testom ugotavljamo prisotnost fenilalanina v krvi novorojenčka?", ["S TSH testom.", "Z Denver II testom.", "Z APGAR testom.", "Z Guthriejevim testom."], "D",
      "Guthriejev test odkriva fenilketonurijo; TSH je presejanje za hipotirozo, Denver II ocenjuje razvoj."),
    M(ZO, "Kako strokovno imenujemo vračanje majhnih količin zaužite hrane takoj po hranjenju otroka?", ["Ruminacija.", "Regurgitacija.", "Eksplozivno bruhanje.", "Navzea."], "B",
      "Ruminacija je ponovno prežvekovanje vrnjene hrane, navzea slabost."),
    M(ZO, "S katerim testom se potrjuje nosečnostna sladkorna bolezen?", ["Z indirektnim Coombsovim testom.", "Z Wassermanovo reakcijo.", "S testom HbsAg.", "S testom OGTT."], "D",
      "OGTT je oralni glukozni tolerančni test. Coombsov test išče protitelesa (Rh), Wassermanova reakcija sifilis, HBsAg hepatitis B."),
    M(DUS, "Kateri so značilni znaki delirija?", [
        "Iluzije, blodnje, čustvena ambivalenca, avtizem, besedna solata.", "Slabše obvladovanje čustev, pozabljivost, tavanje, motnje požiranja.",
        "Blodnje, halucinacije, dezorientiranost, čezmerno znojenje, tremor, vročina, tahikardija.", "Potrtost, otopelost, umikanje v samoto, jok, utrujenost."], "C",
      "Delirij (npr. alkoholni) je akutna zmedenost s telesnimi znaki. A je značilno za shizofrenijo, B za demenco, D za depresijo."),
    M(KIR, "Katere intervencije izvajamo pri pacientu po splošni anesteziji takoj po premestitvi na oddelek?", [
        "Merimo VF, opazujemo povrnitev požiralnega refleksa, opazujemo rano, nadzorujemo pretok infuzije.", "Merimo VF, svetujemo razgibavanje, ponudimo veliko tekočine in pasirano hrano, prevežemo rano.",
        "Merimo VF, hranimo ga po sondi, svetujemo vaje za moč, ga stuširamo.", "Merimo VF, pospremimo ga do stranišča, prevežemo rano, odstranimo dren."], "A",
      "Takoj po operaciji pacient še nima zanesljivega požiralnega refleksa; prevez in odstranitev drena nista prva skrb."),
    K(ZA, 1, "Povežite (1 arterijska normotenzija, 2 arterijska hipertenzija, 3 tahikardija, 4 bradikardija): 102 utripa/min; 120/80 mm Hg; 55 utripov/min; 150/90 mm Hg.", "3, 1, 4, 2",
      "Nad 100 utripov je tahikardija, pod 60 bradikardija; od 140/90 dalje hipertenzija."),
    K(ZA, 1, "Povežite (1 apneja, 2 dispneja, 3 ortopneja, 4 evpneja): oteženo dihanje s tesnobo v prsih; normalno dihanje; prenehanje dihanja; oteženo dihanje leže, ki se olajša, ko vstane.", "2, 4, 1, 3", ""),
    K(ZA, 1, "Povežite (1 navzea, 2 vomitus, 3 karenca, 4 disfagija): motnja pri požiranju; siljenje na bruhanje; refleksna izpraznitev želodca skozi usta; v določenem času ne sme nič zaužiti.", "4, 1, 2, 3", ""),
    K(ZA, 1, "Povežite (1 meteorizem, 2 tenezem, 3 hematemesis, 4 miserere): boleče siljenje na blato z malo ali nič blata; bruhanje blata zaradi zapore črevesja; bruhanje krvi; napihnjenost zaradi plinov.", "2, 4, 3, 1", ""),
    K(ZA, 1, "Povežite s stopnjo razjede zaradi pritiska (1–4): rdečina, ki po razbremenitvi ne izgine; poškodovana koža in podkožje; odrgnina ali mehur; poškodovane vse strukture do kosti.", "1, 3, 2, 4",
      "Mehur je 2. stopnja (le povrhnjica in usnjica), poškodba podkožja 3., do kosti 4."),
    K(VAR, 1, "Povežite tveganje (1 ergonomsko, 2 psihosocialno, 3 biološko, 4 fizikalno): kužnina v očesu; stres pri delu; infrardeče sevanje; obolenja gibal.", "3, 2, 4, 1", ""),
    K(POS, 1, "Povežite (1 sedativ, 2 hipnotik, 3 narkotik, 4 anksiolitik): zdravilo za tesnobo; pomirjevalo; zdravilo za hudo bolečino; uspavalo.", "4, 1, 3, 2", ""),
    K(PP, 1, "Povežite vzrok z vrsto opekline (1 mehanska, 2 električna, 3 kemijska, 4 toplotna): udar strele; jedkovina v prahu; spuščanje po vrvi; vroče olje.", "2, 3, 1, 4", "Spuščanje po vrvi povzroči opeklino s trenjem."),
    K(INT, 1, "Povežite (1 angina pektoris, 2 akutni miokardni infarkt, 3 arterijska hipertenzija, 4 venska tromboza): bolečina za prsnico, ki popusti ob počitku ali nitroglicerinu; "
              "bolečina nad 30 minut, ki ne popusti; otekla, boleča, topla okončina; glavobol, vrtoglavica, šumenje v ušesih, rdečica obraza.", "1, 2, 4, 3", ""),
    K(ZO, 1, "Povežite (1 majhen otrok, 2 predšolski otrok, 3 pubertetnik, 4 mladostnik): od prvih sekundarnih spolnih znakov do spolne zrelosti; od spolne zrelosti do konca rasti; od 1. do 3. leta; od 3. do 6. leta.", "3, 4, 1, 2", ""),
    K(ZA, 1, "Povežite oznako za blato (1 i, 2 e, 3 a, 4 o): normalno; tekoče; kašasto; trdo.", "3, 1, 2, 4", "Oznake si zapomnimo po obliki ust: a je normalno, o okroglo trdo, e razlezeno kašasto, i tekoče."),
    K(PP, 1, "Razvrstite poškodovance (1 najprej): trojni zlom reber brez premika; izpah zapestja; arterijska krvavitev iz nadlahti.", "2, 3, 1", "Arterijska krvavitev neposredno ogroža življenje."),
    K(ZA, 1, "Za koliko °C je timpanična temperatura višja od aksilarne?", "od 0,2 do 0,5 °C", ""),
    K(POS, 1, "Naštejte zapleta pri čistilni klizmi (dva).", "dva od: krvavitev, perforacija (poškodba), atonija črevesja, oteklina", ""),
    K(PP, 1, "Naštejte področja, ki jih ocenjujemo z lestvico Glasgow.", "odpiranje oči, verbalni (govorni) odziv, motorični (gibalni) odziv", "Skupaj 3 do 15 točk."),
    K(VAR, 1, "Naštejte člene Vogralikove verige.", "vir okužbe, poti prenosa in širjenja, vstopna mesta, količina in virulenca mikroorganizmov, dovzetnost gostitelja", "Če verigo kjerkoli pretrgamo, do okužbe ne pride."),
    K(ZO, 1, "S katerima ukrepoma blažimo bolečine pri otroku z akutnim vnetjem srednjega ušesa?", "suho gretje ušesa, analgetik po naročilu zdravnika", ""),
    K(POS, 1, "Predpisanih je 6 mg, v 1-ml ampuli so 4 mg. Koliko ml pripravite?", "1,5 ml", [(None, "6 : 4 = 1,5 ml")]),
]

DEL2 = [
    S("Priprava na spanje", [ZA], "Pacienta z motnjami gibanja moramo pripraviti na spanje.", [
        P(2, "Opišite pripravo okolja na spanje in počitek (pet).",
          "pet od: mikroklima 20 do 22 °C in vlaga 50 do 60 %, prezračimo; okna po želji; zatemnimo, po želji nočna lučka; omarica, stikalo in klicna naprava na dosegu rok; urejena postelja s čistim perilom iz naravnih materialov in lahko odejo; "
          "po potrebi posteljna ograjica; udobna pižama; odstranimo hrup", ""),
        P(2, "Naštejte načela urejanja bolniške postelje (pet).",
          "pet od: postiljata dve osebi; delovna višina, odstranimo ograjico; upoštevamo stanje in predpisano lego; rjuhe napnemo in zapognemo pod vložek; perila nikoli ne nosimo nad obrazom; ne dvigujemo prahu; "
          "ocenimo, kaj zamenjati; perilo na vozičku po vrstnem redu uporabe; umazano v koš, napolnjen do dveh tretjin; usklajeno delo; razkužimo roke pri prehodu iz nečistega v čisto; rokavice po potrebi; v perilu ni pripomočkov", ""),
    ]),
    S("Bilanca tekočine", [ZA], "Pacientki merimo bilanco tekočine.", [
        P(1, "Kaj je bilanca tekočine?", "razmerje med celotno zaužito in izločeno tekočino v 24 urah", ""),
        P(1, "Kaj je pozitivna bilanca?", "pacient zaužije več tekočine, kot je izloči", "Pri negativni bilanci izloči več, kot zaužije."),
        P(1, "Kaj sodi k prejeti tekočini (tri)?", "tri od: popita tekočina, infuzija, tekoča hrana (mleko, juha, jogurt), sadje z veliko vode, enteralno prejeta hrana in tekočina", ""),
        P(1, "Kaj sodi k izločeni tekočini (tri)?", "tri od: urin, izbruhana vsebina, izloček po drenu, driska, čezmerno znojenje, krvavitev", ""),
    ]),
    S("Poškodba medenice z notranjo krvavitvijo", [PP], "Poškodovanec ima poškodbo medenice z znaki notranje krvavitve.", [
        P(2, "Naštejte znake notranje krvavitve (pet).",
          "pet od: hematom in bolečina na mestu poškodbe, bledica, hladen lepljiv znoj, pospešen slabo tipljiv pulz, pospešeno plitvo dihanje, nizek tlak, šumenje v ušesih, temnenje pred očmi, strah, utrujenost, zmedenost, kri iz telesnih odprtin",
          "To so znaki hipovolemičnega šoka."),
        P(2, "Naštejte ukrepe prve in nujne medicinske pomoči (pet).",
          "pet od: varnost in ocena mehanizma; klic 112; imobilizacija z opornico za medenico; leži na hrbtu vodoravno, nog ne podlagamo; kisik po naročilu, prosta dihalna pot; SpO2 nad 95 %; monitoring, kapilarna polnitev; "
          "zdravila po naročilu; preprečujemo podhladitev (alufolija); nič per os; pomirimo ga; hiter prevoz",
          "Imobilizacija mora biti navedena. Nog ne dvigujemo, ker bi premikali zlomljeno medenico."),
    ]),
    S("Kapljice in mazilo v oko", [POS], "Pacient ima predpisane kapljice in mazilo za oko.", [
        P(1, "Katero obliko damo najprej?", "kapljice", "Mazilo bi ustvarilo mastno plast, skozi katero kapljice ne bi prodrle."),
        P(1, "V kolikšnem razmiku damo obe obliki?", "najmanj 10 minut", ""),
        P(2, "Naštejte pravila za varno aplikacijo zdravila (enajst).",
          "pravi pacient, pravo zdravilo, pravi odmerek, pravi čas, pravi način, pravi fiziološki pogoji, pravilno informiranje, pristanek pacienta, opazovanje, vrednotenje, pravilno dokumentiranje",
          "Za 11 ali 10 pravil 2 točki, za 7 do 9 pravil 1 točka."),
    ]),
    S("Gastritis", [INT], "Pacient je sprejet v bolnišnico zaradi gastritisa.", [
        P(1, "Naštejte znake akutnega gastritisa (tri).", "tri od: slabost, inapetenca, obložen jezik in zadah, spahovanje, bruhanje, bolečine v želodcu, slabo počutje", ""),
        P(1, "Naštejte znake kroničnega gastritisa (tri).", "tri od: pritisk v želodcu, zgaga, bolečina, inapetenca, ne prenaša težke in mastne hrane, pogosto je brez težav", ""),
        P(2, "Naštejte načela prehrane pri kroničnem gastritisu (pet).",
          "pet od: zmerno topla hrana, pijača sobne temperature; ne prekisla ali presladka, brez ostrih začimb; lahko prebavljiva, manj mastna; brez svežega kruha; prekuhano sadje in zelenjava; uravnotežena; "
          "jé počasi in dobro prežveči; ne groba; dovolj tekočine; brez kave, alkohola, gaziranih pijač in kajenja; 5 do 6 manjših obrokov", ""),
    ]),
    S("Gibanje starostnice", [STA], "80-letna gospa ima težave z gibanjem.", [
        P(2, "Naštejte starostne spremembe kosti, sklepov in mišic (pet).",
          "pet od: kosti so krhke in lomljive, manj prožne; pogosti zlomi; mišic je manj, so ohlapne ali bolj napete; obraba hrustanca; sklepi so slabše gibljivi in boleči; spremenjena drža (ukrivljena hrbtenica); "
          "nevarnost zapletov zaradi manj gibanja; pogostejše degenerativne bolezni gibal", ""),
        P(2, "Naštejte intervencije pri aktivnosti gibanje in ustrezna lega (pet).",
          "pet od: ocenimo stopnjo samooskrbe; spodbujamo in pomagamo pri gibanju; naučimo uporabe pripomočkov; gibanje na svežem zraku; primerna lega; preprečujemo zaplete ležanja in padce; "
          "preprečujemo telesne, psihične in socialne posledice negibljivosti; dokumentiramo in poročamo", ""),
    ]),
    S("Igrače za dojenčka", [ZO], "Mamica pripelje 9-mesečnega dojenčka na sistematski pregled in vpraša o igračah.", [
        P(2, "Naštejte merila za dobro igračo (pet).",
          "pet od: popolnoma varna; spodbuja razvoj; iz zdravju neškodljivih naravnih materialov; močni šivi, trdno pritrjeni deli; gladka površina, zaobljeni robovi; nestrupena; skladne, ne kričeče barve; "
          "vsebinsko bogata, a preprosta; enostavna za čiščenje", ""),
        P(1, "Naštejte primerne igrače za 9-mesečnega dojenčka (tri).", "tri od: žoge, velike kocke, premikajoče se igrače, knjige iz lepenke ali plastike, ninica, gladke plišaste igrače, igralni center, grizalo", ""),
    ]),
    S("Dehidracija pri šolarju", [ZO], "Desetletni šolar je sprejet v bolnišnico zaradi dehidracije.", [
        P(1, "Kaj je dehidracija?", "pomanjkanje vode v telesu zaradi premalo pitja ali prevelike izgube tekočine, s spremembo elektrolitov", ""),
        P(2, "Naštejte znake dehidracije (pet).",
          "pet od: suh jezik in ustna sluznica, slab zadah, žeja, podočnjaki, udrte oči, glavobol, vrtoglavica, razdražljivost, zmanjšan turgor kože, oligurija ali anurija, izguba teže, bledica, tahikardija, tahipneja, "
          "povišana temperatura, zaspanost, motnje zavesti", ""),
    ]),
]
