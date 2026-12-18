# Zdravstvena nega, poklicna matura, spomladanski rok 2017 (P171-S301-1-1 in 1-2, 7. junij 2017). Naloge RIC, rešitve po
# navodilih za ocenjevanje P171-S301-1-3; razlage so naše. Do leta 2019 je izpit imel dve izpitni poli.
LETO, ROK = 2017, "spomladanski"
DATUM = "sreda, 7. junij 2017"
MINUT = (40, 60)
TOCKE = (30, 30)
RIC = {
    "pola1": "https://www.ric.si/mma/p171-s301-1-1/2017101013135093/?m=1507634025",
    "pola2": "https://www.ric.si/mma/p171-s301-1-2/2017101013135147/?m=1507634026",
    "ocenjevanje": "https://www.ric.si/mma/p171-s301-1-3/2017101013135200/?m=1507634027",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

POLA1 = [
    M(ZA, "Kaj ocenimo z vizualno analogno skalo (VAS)?", ["Stanje zavesti.", "Jakost bolečine.", "Stopnjo razjede zaradi pritiska.", "Površino opekline."], "B",
      "Pacient na daljici od »ni bolečine« do »najhujša bolečina« pokaže, kako močno ga boli (0–10)."),
    M(INT, "Kaj je regurgitacija?", ["Slaba prebava.", "Motnja požiranja.", "Siljenje na bruhanje.", "Vračanje vsebine iz želodca v požiralnik."], "D", "Regurgitacija je vračanje (manjših količin) vsebine iz želodca v požiralnik in usta brez napora bruhanja."),
    M(ZA, "Pacient ima na trtici rano, pri kateri sta poškodovani koža in podkožje. Katera stopnja razjede je to?", ["Prva.", "Druga.", "Tretja.", "Četrta."], "C",
      "Pri drugi stopnji je poškodovana le povrhnja koža (mehur, odrgnina), pri četrti segajo poškodbe do mišic ali kosti."),
    M(POS, "Kaj je torakoskopija?", ["Endoskopija žrela in grla.", "Endoskopija sapnika in sapnic.", "Endoskopija prostora med pljučnima kriloma.", "Endoskopija pljučne površine in plevralnega prostora."], "D",
      "A je laringoskopija, B bronhoskopija, C mediastinoskopija."),
    M(PP, "Kdaj uporabimo avtomatski zunanji defibrilator (AED)?", ["Pri osebi, ki ne diha in ji ne bije srce.", "Pri osebi v nezavesti.", "Pri osebi v septičnem šoku.", "Pri osebi z epileptičnim napadom."], "A",
      "AED priklopimo pri srčnem zastoju; sam analizira ritem in sunek sproži le pri ritmu, ki ga je mogoče defibrilirati."),
    M(INT, "Kateri so znaki akutnega cistitisa?", ["Inkontinenca, disurija, hipotermija, bolečina v želodcu.", "Disurija, polakisurija, hematurija, bolečine v spodnjem delu trebuha.",
                                                 "Oligurija, nočno močenje, ikterus, bolečina v ledvenem delu.", "Poliurija, disurija, nikturija, bolečina v epigastriju."], "B", "Pri akutnem cistitisu (vnetju sečnega mehurja) so značilni pekoče in boleče uriniranje (disurija), pogosto uriniranje (polakisurija), kri v urinu (hematurija) in bolečine v spodnjem delu trebuha."),
    M(INT, "Katera živila so dovoljena pacientu z nevtropenijo?", ["Jogurt iz svežega mleka z rozinami, jabolkom in medom.", "Rižota z morskimi sadeži, surovo zelje, sveže iztisnjen sok.",
                                                                "Zelena solata s prelivom, svež tofu in suho sadje.", "Dobro pečeno meso, dušen riž, kuhana cvetača in puding."], "D",
      "Hrana mora biti toplotno obdelana; surovo sadje in zelenjava, suho sadje in med lahko vsebujejo mikrobe."),
    M(VAR, "Kateri so možni zapleti streptokokne angine?", ["Akutno vnetje ledvic, akutna revmatična vročica.", "Ohromitev udov in očesnih mišic.", "Nevralgija in pareza obraznega živca.", "Meningoencefalitis, miozitis."], "A",
      "Protitelesa proti streptokoku lahko napadejo lastna tkiva (ledvice, srčne zaklopke, sklepe)."),
    M(ZO, "Po kateri lestvici ocenimo vitalnost novorojenčka?", ["Humpty Dumpty.", "Apgar.", "Glasgow.", "Waterlow."], "B",
      "Ocena Apgar (1., 5. in 10. minuta) zajema barvo kože, srčni utrip, odzivnost, mišični tonus in dihanje. Humpty Dumpty ocenjuje ogroženost otrok za padec."),
    M(ZO, "Kdaj se začne izločati kolostrum?", ["1.–3. dan po porodu.", "4.–6. dan.", "7.–8. dan.", "9.–10. dan."], "A", "Kolostrum nastaja že ob koncu nosečnosti in je prva hrana novorojenčka."),
    M(ZO, "Kateri so znaki hiperglikemije pri otroku?", ["Bledica, potenje, zvišan tlak, bolečine v mišicah.", "Vročina, mravljinčenje v rokah, somnolenca.",
                                                       "Žeja, lakota, poliurija, suha koža in sluznice, utrujenost.", "Cianoza, bradikardija, dispneja, oligurija."], "C", "Pri hiperglikemiji ledvice izločajo sladkor in vodo (poliurija), zato se pojavijo žeja, suha koža in sluznice ter utrujenost. Potenje in bledica sta značilna za hipoglikemijo."),
    M(ZO, "Katera živila so primerna za predšolskega otroka z obstipacijo?", ["Kakav, sirni namaz, beli kruh, banana.", "Polnozrnate testenine z mesno omako, zeljna solata s fižolom.",
                                                                            "Mlečni riž s čokolado, čaj iz suhih borovnic.", "Korenčkova juha, dušena riba, krompirjeva solata, čokoladni kolač."], "B",
      "Polnozrnata živila, zelje in fižol vsebujejo veliko vlaknin. Kakav, banana, borovnice in korenje zapirajo."),
    K(ZA, 1, "Povežite (1 delirantno skaljena zavest, 2 sopor, 3 somnolenca, 4 zmedenost): odziva se le na močne dražljaje; nemiren, dezorientiran, halucinira; zaspan, odgovarja na preprosta vprašanja; buden, a neorientiran.",
      "2, 1, 3, 4", ""),
    K(ZA, 1, "Povežite (1 evpneja, 2 hipertermija, 3 normotermija, 4 bradipneja): 10 vdihov/min; 16 vdihov/min; 36,8 °C; 38,6 °C.", "4, 1, 3, 2", ""),
    K(ZA, 1, "Povežite (1 hematurija, 2 hematemeza, 3 hematest, 4 hemohezija): prikrita kri v blatu; bruhanje krvi; sveža kri v blatu; kri v urinu.", "3, 2, 4, 1",
      "Hematest (test na okultno krvavitev) odkrije kri, ki je s prostim očesom ne vidimo."),
    K(ZA, 1, "Povežite (1 oligurija, 2 anurija, 3 poliurija, 4 inkontinenca): 100–400 ml urina na dan; nehoteno uhajanje urina; ni nastajanja urina; nad 2000 ml na dan.", "1, 4, 2, 3", ""),
    K(INT, 1, "Povežite (1 hemipareza, 2 hemiplegija, 3 monopareza, 4 monoplegija): popolna ohromelost ene okončine; delna ohromelost ene okončine; delna ohromelost polovice telesa; popolna ohromelost polovice telesa.",
      "4, 3, 1, 2", ""),
    K(POS, 1, "Povežite (1 digestivi, 2 laksativi, 3 antacidi, 4 antidiaroiki): odvajala; proti driski; nevtralizirajo želodčno kislino; spodbujajo izločanje prebavnih encimov.", "2, 4, 3, 1", ""),
    K(INT, 1, "Povežite (1 hipoglikemija, 2 diabetična koma, 3 nevropatija, 4 retinopatija): oslabljen občutek in pekoče bolečine v nogah; lakota, hladen znoj, tremor, motnje zavesti; zelo visok krvni sladkor; dvojni ali zamegljen vid.",
      "3, 1, 2, 4", ""),
    K(VAR, 1, "Povežite (1 norice, 2 meningitis, 3 influenca, 4 škrlatinka): izpuščaj makula–vezikula–krasta, srbi; mrzlica, vročina, pekoče žrelo in oči, suh kašelj, bolečine v mišicah; malinast jezik, trikotnik Filatova; otrdel tilnik, fotofobija, bruhanje.",
      "1, 3, 4, 2", ""),
    K(ZO, 1, "Povežite (1 trebušne kolike, 2 stomatitis aftoza, 3 intertrigo, 4 ikterus): porumenelost kože in beločnic; vročina, razjede z belimi oblogami v ustih, slinjenje; neutolažljiv jok, krčenje nožic; rdečina in mehurčki v kožnih gubah.",
      "4, 2, 1, 3", ""),
    K(ZO, 1, "Povežite (1 bronhialna astma, 2 sideropenična anemija, 3 hipoglikemija, 4 glomerulonefritis): temno meso, zelena zelenjava, suhe slive; izogibanje alergenom in bronhodilatatorji; manj soli in beljakovin, bilanca tekočin; merjenje sladkorja in sladka pijača.",
      "2, 1, 4, 3", ""),
    K(PP, 1, "Razvrstite poškodovance (1 najprej): izpah gležnja; nezavest; opeklina podlakti.", "3, 1, 2", "Opeklino je treba hladiti čim prej, izpah pa le imobiliziramo."),
    K(ZA, 1, "Poimenujte v latinščini dve mesti za merjenje pulza na glavi in vratu.", "arteria temporalis (senca) in arteria carotis (vrat)", "Na izpitu je bilo mesti treba označiti tudi na sliki."),
    K(ZA, 1, "Katere vaje so primerne za preprečevanje urinske inkontinence med naporom?", "vaje za krepitev mišic medeničnega dna (Keglove vaje)", ""),
    K(ZA, 1, "Na katere spremembe barve kože smo pozorni pri posteljni kopeli (tri)?", "tri od: bledica, rdečina, cianoza, ikterus, spremembe pigmentacije", ""),
    K(VAR, 1, "S katerimi intervencijami preprečimo padec pacienta s postelje (tri)?", "tri od: posteljna ograjica, opazovanje in nadzor, klicna naprava v dosegu, najnižja višina postelje, ocena ogroženosti za padec, zavrta kolesca", ""),
    K(PP, 1, "Poškodovanec si je s krožno žago odrezal palec. Kako oskrbimo amputirani palec?", "Palec zavijemo v sterilno gazo in damo v čisto vrečko, ki jo neprepustno zavežemo. To vrečko položimo v drugo vrečko s hladno vodo in ledom ter jo označimo.",
      "Del ne sme priti v neposreden stik z ledom ali vodo, ker bi tkivo zmrznilo ali nabreknilo in ga ne bi bilo mogoče prišiti."),
    K(ZO, 1, "Opišite intervencije pri otročnici z epiziotomijsko rano (tri).", "tri od: opazovanje rane, redna anogenitalna nega, čista in suha rana, menjavanje vložkov, ležanje na levem boku, čisto perilo, higiena rok, sedenje na napihljivem obroču, analgetiki po naročilu", ""),
    K(POS, 1, "V 1-ml ampuli je 10 mg zdravila, predpisanih je 6 mg. Koliko ml pripravimo?", "0,6 ml", [(None, "10 mg je v 1 ml."), (None, "6 mg : 10 mg/ml = 0,6 ml.")]),
]

POLA2 = [
    S("Nazogastrična sonda", [POS], "Pacient ima vstavljeno nazogastrično sondo.", [
        P(1, "Kdaj preverimo lego sonde (dva)?", "dva od: po vstavitvi, pred vsakim hranjenjem, pred dajanjem zdravil", ""),
        P(1, "Kako preverimo lego sonde (tri)?", "tri od: aspiracija želodčnega soka, inspekcija ustne votline, avskultacija ob vbrizgu zraka v epigastriju, RTG", ""),
        P(2, "Kateri so možni zapleti (pet)?", "pet od: zamašitev sonde, izpad sonde, izsušitev ustne sluznice, aspiracija želodčne vsebine, okužba s hrano, prebavne težave, razjeda zaradi pritiska na nosni sluznici",
          "Za pet 2 točki, za štiri ali tri 1 točka."),
    ]),
    S("Priprava na operacijo kolka", [KIR], "Pacient je sprejet zaradi operacije kolka. Zdravnik je predpisal premedikacijo.", [
        P(2, "Opišite higiensko pripravo na dan operacije (pet).", "pet od: prhanje ali posteljna kopel z antiseptičnim milom, čista pižama, nega ustne votline, odstranitev in označena shramba zobne proteze, odstranitev ličil in nakita, čista posteljnina, pacient po pripravi ne zapušča oddelka, priprava (britje) operativnega polja",
          "Za pet 2 točki, za štiri ali tri 1 točka. Namen je čim bolj zmanjšati število bakterij na koži, ki bi lahko okužile rano."),
        P(1, "Kaj je premedikacija?", "dajanje zdravil (hipnotikov, sedativov) pred operacijo ali zahtevnejšim posegom", "Pomiri pacienta in zmanjša potrebo po anestetikih."),
        P(1, "Opišite intervencije pri aplikaciji premedikacije (dva).", "dva od: pred tem izprazni mehur, po premedikaciji ne sme sam vstajati, nadzor in varnost, dokumentiranje, pravila varnega dajanja zdravil",
          "Po pomirjevalu je pacient zaspan in omotičen, zato bi ob vstajanju lahko padel."),
    ]),
    S("Okužba z ESBL", [VAR], "Pacient ima okužbo z ESBL (bakterije z betalaktamazami razširjenega spektra).", [
        P(1, "Naštejte dejavnike tveganja za okužbo z ESBL (tri).", "tri od: dolgotrajno zdravljenje z antibiotiki, dolgo bivanje v intenzivni enoti, stalni urinski kateter, arterijski ali centralni venski kateter, respirator, oslabljena imunost, obsežne opekline, večje operacije, kronične bolezni", ""),
        P(1, "Katero vrsto izolacije izvedemo?", "kontaktno izolacijo", "ESBL se prenaša z rokami in predmeti."),
        P(2, "Opišite ukrepe izolacije (pet).", "pet od: higiena rok, enoposteljna soba s sanitarijami, zaprta vrata z napisom, osebna varovalna oprema (rokavice, predpasnik, maska), pripomočki za enkratno uporabo, merilniki samo za tega pacienta, takojšnje razkuževanje pripomočkov, redno razkuževanje okolice, pripomočke prinašamo sproti, omejitev in poučitev obiskovalcev",
          "Za pet 2 točki, za štiri ali tri 1 točka."),
    ]),
    S("Oživljanje odraslega", [PP], "Moški srednjih let se je pri športu nenadoma zgrudil, ne odziva se in ne diha.", [
        P(1, "V kateri položaj in na kakšno podlago ga namestimo za zunanjo masažo srca?", "na hrbet, na trdo in ravno podlago", "Na mehki podlagi bi se ob stisu ugreznila postelja, ne prsni koš."),
        P(1, "Kje izvajamo zunanjo masažo srca?", "na sredini prsnega koša (spodnja polovica prsnice)", "Na izpitu se je mesto označilo na sliki; ocenjevalna navodila rešitve ne izpišejo."),
        P(1, "Kako globoko in s kolikšno frekvenco stiskamo prsni koš?", "5–6 cm, 100–120 stisov na minuto", "Za obe pravilni vrednosti 1 točka."),
        P(1, "V kakšnem razmerju izvajamo masažo in umetno dihanje?", "30 stisov : 2 vpiha", ""),
    ]),
    S("Transdermalni obliž", [POS], "Pacient ima predpisano zdravilo v obliki transdermalnega obliža.", [
        P(1, "Kakšno mora biti mesto za obliž (tri)?", "tri od: čisto, suho, nepoškodovano, neporaščeno, ravno", "Zdravilo prehaja skozi kožo, zato mora biti koža zdrava in obliž dobro prilepljen."),
        P(1, "Kam obliža ne namestimo?", "v kožne gube, na sklepne pregibe ali na poškodovano kožo", ""),
        P(1, "Kako pravilno zamenjamo obliž (tri)?", "tri od: odstranimo stari obliž, očistimo kožo, novi obliž namestimo na drugo mesto, nanj napišemo datum in uro, lepljive strani se ne dotikamo",
          "Če stari obliž ostane, bi pacient dobil dvojni odmerek; prstov se ne dotikamo, ker bi zdravilo prešlo tudi v našo kožo."),
        P(1, "Kam odvržemo odstranjeni obliž?", "v zbiralnik za ostre predmete oziroma med nenevarne odpadke iz zdravstva", "Rabljen obliž še vsebuje zdravilo, zato ga prepognemo z lepljivo stranjo navznoter."),
    ]),
    S("Možganska kap in komunikacija", [INT, STA], "Pacient se zdravi zaradi možganske kapi.", [
        P(2, "Naštejte znake možganske kapi (pet).", "pet od: nenadna oslabelost, odrevenelost ali mravljinčenje, hemipareza ali hemiplegija, povešen ustni kot in iztekanje sline, težave pri požiranju, motnje govora, motnje pisanja in računanja, motnje vida, izguba sluha, motnje ravnotežja, motnje zavesti, glavobol, otrplost tilnika, krči, vrtoglavica, slabost in bruhanje",
          "Za pet 2 točki, za štiri ali tri 1 točka."),
        P(2, "Opišite intervencije pri komunikaciji in izražanju čustev (štiri).", "štiri od: ocena samooskrbe (vid, sluh, slušni aparat, branje, pisanje, razumevanje), počasen in razločen govor, kratki stavki, obraz obrnjen k pacientu in očesni stik, usklajena besedna in nebesedna komunikacija, govorne vaje, pripomočki (table, simboli), pohvala za majhne dosežke, dokumentiranje",
          "Za štiri 2 točki, za tri 1 točka."),
    ]),
    S("Zadušitev pri dojenčku", [ZO], "Otrok je star sedem mesecev.", [
        P(2, "Opišite ukrepe za preprečevanje zadušitve (štiri).", "štiri od: stalen nadzor, nadzor pri hranjenju, odstranitev majhnih predmetov in delčkov igrač, pred spanjem odstranimo vrvice, trakove in verižice, nad posteljico ne obešamo igrač, dojenček leži brez vzglavnika, plastične vrečke nedosegljive, zaboji pokriti, zaprta vratca pralnega in sušilnega stroja",
          "Za štiri 2 točki, za tri 1 točka. Dojenček v tej starosti vse daje v usta."),
        P(1, "Katere so druge pogoste nezgode pri dojenčku (tri)?", "tri od: padci, utopitev, opekline in oparine, ureznine, prometne nesreče, zastrupitve, električni udar", ""),
    ]),
    S("Bronhitis pri otroku", [ZO], "Dveletni otrok preboleva bronhitis.", [
        P(1, "Naštejte znake bronhitisa (tri).", "tri od: kašelj (najprej suh, nato z izmečkom), dispneja, hropeče dihanje, vročina, bruhanje, izcedek iz nosu, bledica ali cianoza, nemir, neješčnost", ""),
        P(2, "Opišite intervencije pri otroku z bronhitisom (pet).", "pet od: vitalne funkcije in SpO2, dvignjeno vzglavje in menjavanje položaja, mikroklima (20–21 °C, vlažnost 60 %), vlažilec in zračenje, odstranjevanje sluzi in aspiracija, opazovanje kašlja, vlaženje nosu s fiziološko raztopino, zdravila, inhalacije in kisik po naročilu, lahka oblačila, čiščenje dihalnih poti pred hranjenjem, lahka hrana v manjših obrokih, dovolj toplih napitkov, dokumentiranje",
          "Za pet 2 točki, za štiri ali tri 1 točka."),
    ]),
]
