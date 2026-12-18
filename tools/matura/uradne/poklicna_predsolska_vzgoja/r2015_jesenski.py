# Vzgoja predšolskega otroka, poklicna matura, jesenski rok 2015 (P152-S310-1-1 in 1-2, 31. avgust 2015). Naloge RIC, rešitve po
# navodilih za ocenjevanje P152-S310-1-3; razlage so naše. Do leta 2019 je izpit imel dve izpitni poli. Izbire A, B, C, Č so tu A–D.
LETO, ROK = 2015, "jesenski"
DATUM = "ponedeljek, 31. avgust 2015"
MINUT = (30, 60)
TOCKE = (30, 40)
RIC = {
    "pola1": "https://www.ric.si/mma/p152-s310-1-1/2016041509522082/?m=1460706699",
    "pola2": "https://www.ric.si/mma/p152-s310-1-2/2016041509522128/?m=1460706700",
    "ocenjevanje": "https://www.ric.si/mma/p152-s310-1-3/2016041509522287/?m=1460706701",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

POLA1 = [
    M(RAZ, "V skladu z zakonitostmi razvoja poteka razvoj telesa od glave proti nogam. Kako imenujemo to smer razvoja?", ["Proksimodistalna smer.", "Cefalokavdalna smer.", "Kontinuirana smer.", "Procesna smer."], "B", "Cefalokavdalna smer pomeni razvoj od glave (cephalon) proti repu oz. nogam (cauda): otrok najprej obvlada glavo, nato trup in noge. Proksimodistalna smer gre od središča telesa navzven."),
    M(PED, "Za kateri model moralne vzgoje je značilno, da spodbuja otrokovo razmišljanje?", ["Kulturno-transmisijski model.", "Permisivni model.", "Permanentni model.", "Procesno-razvojni model."], "D", "Procesno-razvojni model moralne vzgoje spodbuja otroka, da sam razmišlja o moralnih dilemah in razvija lastno presojo, namesto da le prevzema vnaprej dana pravila."),
    M(ZDR, "Kakšen je pravilni položaj glave pri krvavitvi iz nosu?", ["Glava je nagnjena nazaj.", "Glave ne nagibamo.", "Glava je nagnjena naprej.", "Glava je nagnjena na stran."], "C",
      "Glava naprej, da kri ne teče v žrelo in želodec; stisnemo nosnici."),
    M(KUR, "Katero načelo mora vzgojiteljica upoštevati pri organizaciji počitka za otroke?", ["Načelo procesno-razvojnega učenja.", "Načelo sodelovanja s starši.", "Načelo spoštovanja zasebnosti in intimnosti.", "Načelo omogočanja izbire in drugačnosti."], "D",
      "Otrok izbere, ali bo spal (prim. zimski rok 2018, 2.3)."),
    M(KUR, "Kateri javno veljavni nacionalni dokument predstavlja strokovno podlago za delo v vrtcu?", ["Kodeks etičnega ravnanja v vrtcih.", "Kurikulum za vrtce.", "Zakon o organizaciji in financiranju vzgoje in izobraževanja.", "Zakon o vrtcih."], "B", "Kurikulum za vrtce (1999) je nacionalni dokument, ki določa cilje, načela in področja dejavnosti; zakoni dajejo pravni okvir, ne strokovne podlage za delo."),
    M(RAZ, "Centrizem je značilnost mišljenja, pri kateri otrok:", ["vsem naravnim pojavom pripisuje končni namen.", "razlaga naravne pojave kot produkt človeške aktivnosti.", "pripisuje lastnosti nežive narave živi.", "lahko svojo pozornost usmeri le na en vidik problema."], "D",
      "A je finalizem, B artificializem."),
    M(PED, "Pripovedovanje je ena od oblik učne metode:", ["razlaganja.", "razgovora.", "opazovanja.", "eksperimenta."], "A", "Oblike razlaganja: pripovedovanje, opisovanje, obrazložitev, pojasnitev."),
    M(KUR, "Kako imenujemo skupino, v kateri so otroci prvega in drugega starostnega obdobja?", ["Homogena skupina.", "Heterogena skupina.", "Kombinirana skupina.", "Mešana skupina."], "C", "Kombinirani oddelek združuje otroke prvega (1–3 leta) in drugega (3–6 let) starostnega obdobja."),
    M(RAZ, "Kako imenujemo obdobja, ki so najprimernejša za učenje in v katerih otrok pokaže največ sposobnosti?", ["Kritična obdobja.", "Aktivna obdobja.", "Nekritična obdobja.", "Individualna obdobja."], "A", "Kritična (občutljiva) obdobja so časovna okna, v katerih se otrok določenih spretnosti (npr. govora) uči najlaže."),
    K(PED, 7, "DA ali NE? (1) Altruizem je vedenje, katerega namen je pomagati drugim, ne da bi za to pričakovali nagrado. (2) Postopno uvajanje v vrtec mora trajati več kot en mesec. "
      "(3) Predšolska vzgoja poteka samo v vrtcu. (4) Pedagogika je znanstvena disciplina, ki se ukvarja z raziskovanjem vzgoje. (5) Stopnja moralne vzajemnosti je tretja stopnja moralnega presojanja po Piagetu. "
      "(6) Otroka v vrtcu preoblečemo vsakič, ko se umaže. (7) Starost otroka je pomemben dejavnik pri vstopu otroka v vrtec.",
      "(1) DA, (2) NE, (3) NE, (4) DA, (5) DA, (6) NE, (7) DA",
      "(2) uvajanje je individualno, ni predpisanega trajanja. (3) poteka tudi v družini. (6) le, kadar so oblačila mokra ali zelo umazana."),
    K(RAZ, 2, "Eriksonova teorija ___ pojasnjuje človekov razvoj v ___ stopnjah. Na vsaki stopnji mora posameznik razrešiti ___ krizo, ki se na drugi stopnji imenuje ___.",
      "psihosocialnega razvoja; osmih; razvojno; samostojnost proti dvomu vase (in sramu)", ""),
    K(ZDR, 2, "Postopek, s katerim uničimo večino mikroorganizmov, imenujemo ___. Postopek, s katerim uničimo čisto vse mikroorganizme, pa ___.", "dezinfekcija (razkuževanje); sterilizacija", ""),
    K(RAZ, 1, "Tina si želi, da bi se v vrtcu vse vrtelo okoli nje, njenih potreb in interesov. Tej težnji majhnega otroka rečemo ___.", "egocentričnost (egocentrizem)", ""),
    K(KUR, 2, "Načelo vertikalne povezanosti oziroma kontinuitete izpostavlja pomen povezanosti: med družino in vrtcem, med ___ in ___ ter med ___ in ___.",
      "med prvim in drugim starostnim obdobjem ter med vrtcem in šolo", ""),
    K(RAZ, 2, "Sposobnost otroka, da z dvema prstoma pobere majhen predmet, imenujemo ___. To sposobnost otrok razvije pri ___ mesecih in je del ___ motorike.",
      "pincetni prijem; 9 (±1); fine (drobne)", "Tri pravilne 2 točki, dve 1."),
    K(ZDR, 2, "Navedite štiri ukrepe, s katerimi preprečujemo širjenje nalezljivih bolezni.",
      "Štiri od: pogostejše umivanje rok, pogostejše zračenje, pogostejše čiščenje igrač in opreme, izločanje bolnih otrok iz skupine.", ""),
    K(RAZ, 1, "Kako se gnetljivost kaže pri otroku?",
      "Ena od: dovzetnost za vtise iz okolja; hiter in bujen razvoj sposobnosti; pridobivanje navad; razvijanje samostojnosti.", ""),
    K(RAZ, 1, "Pojasnite pojem mentalna starost.", "Raven razvoja mišljenja, izražena v letih.", "Npr. šestletnik z mentalno starostjo 7 let rešuje naloge kot povprečen sedemletnik."),
    K(RAZ, 1, "Kaj je libido?", "Po Freudu spolna (življenjska) energija, gonilna sila razvoja.", ""),
]

POLA2 = [
    S("Alma iz drugega okolja", [PED, KUR], "Štiriletna Alma se je s starši priselila v Slovenijo. Zaradi drugačnega videza in slabega razumevanja slovenščine se težko vključuje v skupino.", [
        P(2, "Poimenujte mednarodni dokument, ki daje jasne smernice, kako ravnati v tem primeru. Navedite dve smernici tega dokumenta, ki se nanašata na otroke iz drugačnega kulturnega okolja.",
          "Konvencija o otrokovih pravicah. Dve od: enaki pogoji; možnost vključevanja v družbeno okolje; spoštovanje lastne kulturne, verske in druge pripadnosti.", "Dokument 1 točka, dve smernici 1."),
        P(2, "Navedite štiri možne reakcije otrok v skupini ob prihodu otroka iz drugačnega kulturnega okolja.", "Nesprejemanje, zavračanje, norčevanje, ignoriranje, nasilno vedenje.", ""),
        P(2, "Opišite štiri možne načine, kako lahko vzgojiteljica pomaga otroku iz drugačnega kulturnega okolja pri vključevanju v skupino.",
          "Štiri od: podpira občutek varnosti (dotik, nasmeh, ime); poskuša ga razumeti, po možnosti v materinščini; mu pomaga v težavah; izbira igre z malo govora; z otroki se pogovarja o njegovi kulturi; sodeluje s starši.", ""),
    ]),
    S("Pospravljanje igrač", [PED], "Petletniki so po dogovoru pospravili igrače, razen Aleša in Klare. Vzgojiteljica je vztrajala, da pospravita igrače, s katerimi sta se igrala.", [
        P(2, "Poimenujte vzgojni stil, ki je prisoten pri vzgojiteljici. Navedite še dve značilnosti tega vzgojnega stila.",
          "Demokratični slog. Dve od: prevladujejo vrednote; ravnotežje med popustljivostjo in strogostjo; osebni odnos, ki temelji na sodelovanju vseh.", "Ime 1 točka, dve značilnosti 1."),
        P(2, "Kako bo vzgojni stil vzgojiteljice vplival na nadaljnje vedenje otrok? Navedite štiri možnosti.",
          "Štiri od: upoštevanje pravil; otroci bodo spodbujeni k pospravljanju; pospravljanje postane igra; delitev odgovornosti; upoštevanje potreb posameznikov; pozitivna samopodoba; boljši medsebojni odnosi.", ""),
    ]),
    S("Sodelovanje s starši", [PED, KUR], "Družinska in institucionalna vzgoja se morata dopolnjevati; pomembna je delitev odgovornosti in pristojnosti.", [
        P(3, "Navedite šest nalog (pristojnosti), ki jih mora vzgojiteljica upoštevati pri sodelovanju z otrokovimi starši.",
          "Spoštuje zasebnost, kulturo, jezik, vero in vrednote družin; varuje osebne podatke; omogoča sprotno izmenjavo informacij; obvešča prek oglasne deske; pripravi roditeljske sestanke in pogovorne ure; "
          "ima pravico do strokovne avtonomije; vabi starše k sodelovanju pri dejavnostih.",
          "Šest 3 točke, pet ali štiri 2, tri ali dve 1."),
        P(3, "Navedite šest najpomembnejših pravic staršev, ki jih poudarja Načelo sodelovanja s starši.",
          "Postopno uvajanje; obvestila o programih; sprotna izmenjava informacij; poglobljen razgovor o otroku; sodelovanje pri načrtovanju življenja v vrtcu; aktivno sodelovanje pri vzgojnem delu po dogovoru; "
          "seznanjanje s pravicami in odgovornostmi.", "Šest 3 točke, pet ali štiri 2, tri ali dve 1."),
    ]),
    S("Načelo izbire in drugačnosti", [KUR], "Na izvedbeni ravni kurikula je nujen preplet področij dejavnosti in dnevne rutine.", [
        P(2, "Z dvema primeroma razložite, kako uresničujemo načelo omogočanja izbire in drugačnosti na področju organizacije vsakodnevnih dejavnosti (dnevne rutine).",
          "Dva od: izbira načina počitka; odločanje o količini hrane; zavrnitev hrane, ki je ne mara; umik v zasebnost; pri spontani igri izbere, kaj in s kom se igra.", ""),
        P(2, "Z dvema primeroma razložite, kako uresničujemo to načelo na področju vodenih dejavnosti.",
          "Dva od: izbira med usmerjenimi dejavnostmi v manjših skupinah; poglobitev na področju posebnega zanimanja in dodatna podpora, kjer mu ne gre; izbira dejavnosti in individualni pristop.", ""),
    ]),
    S("Jan z vnetim grlom", [ZDR], "Jan je neaktiven, žalosten, rdečih lic, toži, da ga boli grlo. Vzgojiteljica opazi bel jezik s škrlatnim robom.", [
        P(1, "Za katero bolezen najverjetneje gre?", "Škrlatinka.", ""),
        P(2, "Navedite vsaj štiri naloge vzgojiteljice za oskrbo Jana.",
          "Štiri od: otroka loči od skupine; pokliče starše; ga pomiri in potolaži; poskrbi za varstvo do prihoda staršev; izmeri temperaturo; nad 38,5 °C jo zbija z obkladki; zagotovi dovolj pijače.", ""),
        P(1, "Navedite tri ukrepe, s katerimi preprečimo širjenje nalezljivih bolezni.",
          "Tri od: razkužimo prostor; temeljito očistimo igrače; pogosteje zračimo; pogosteje umivamo roke; razmaknemo ležalnike oz. otroke obrnemo glava-noge; obvestimo starše.", ""),
    ]),
    S("Zdrava prehrana", [ZDR], "Na roditeljskem sestanku vzgojiteljica starše opomni na pomen zdrave prehrane.", [
        P(1, "Predstavite prehranjevalno piramido, ki jo upoštevamo pri načrtovanju jedilnika v vrtcu.",
          "Največ: sestavljeni ogljikovi hidrati (kruh, riž, krompir, testenine); veliko: sadje in zelenjava; manj: beljakovine (meso, mleko, mlečni izdelki); najmanj: maščobe in sladkorji.", "Vse štiri ravni 1 točka."),
        P(3, "Navedite vsaj tri nezdrave razvade otrok in jih zamenjajte z bolj zdravimi načini prehranjevanja.",
          "Tri od: sladki sokovi in gazirane pijače → voda; čips → posušena jabolka; bel kruh → polnozrnat; bel sladkor → rjav; slaščica → kos sadja.", ""),
    ]),
    S("Jok ob uvajanju", [RAZ], "Svetovalna delavka staršem prve starostne skupine pojasnjuje, zakaj otroci dalj časa jokajo, ko jih pripeljejo v vrtec.", [
        P(2, "Na kateri stopnji navezanosti se predvidoma nahajajo enoletni otroci? Navedite še eno značilnost te stopnje.",
          "Stopnja jasne (specifične) navezanosti. Ena od: traja od okrog 8. meseca do 1,5–2 let; separacijska tesnoba (strah pred ločitvijo); ob strahu iščejo oporo pri materi; osebo, na katero so navezani, prikličejo v spomin.", ""),
        P(3, "Navedite dve področji razvoja, s katerima je povezana kakovost otrokove navezanosti na starše. Pojasnite, kako navezanost vpliva na navedeni področji.",
          "Spoznavni razvoj: varno navezani so bolj radovedni, vztrajni, uživajo v reševanju problemov, pogosteje izbirajo simbolno igro. "
          "Čustveni in socialni razvoj: varno navezani so bolj empatični, iniciativni, izražajo več pozitivnih čustev in manj agresivnosti.",
          "Dve področji z obema pojasniloma 3 točke; z enim ali eno področje z dvema 2; ostalo 1."),
    ]),
    S("Tilen v peskovniku", [RAZ], "Tilen gradi potičke. Andrej si želi sposoditi modelček; Tilen zavpije »Ne, moje!« in ga odrine, da pade.", [
        P(2, "Utemeljite, kateri dve obliki agresivnosti sta opisani v primeru.",
          "Dve od: telesna (odrinil ga je); neposredna (odkrito, usmerjeno proti Andreju); reaktivna (odziv na Andrejev poskus, da si sposodi igračo).", "Dve z utemeljitvama 2 točki."),
        P(2, "Opišite primer vedenja otrok, iz katerega bo razvidna instrumentalna agresivnost.",
          "Npr. otrok odrine drugega, da pride do kock, na katere se je ta pomotoma usedel, ali da čim prej pride do stranišča.",
          "Agresivnost mora biti jasno sredstvo za cilj."),
        P(3, "Navedite in opišite dva dejavnika, ki lahko vplivata na razvoj ali izražanje agresivnosti pri otrocih.",
          "Dva od: starost (mlajši pogosteje telesno); spol (dečki pogosteje, zlasti telesno); nizka frustracijska toleranca; agresiven model (otrok posnema starše ali vzgojitelje); odziv staršev (odobravanje vedenje okrepi).",
          "Dva z opisom 3 točke; dva in en opis ali dva opisa brez imena 2; samo dve imeni 1."),
    ]),
]
