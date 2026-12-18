# Vzgoja predšolskega otroka, poklicna matura, spomladanski rok 2022 (P221-S310-1-1). Naloge RIC, rešitve po navodilih za
# ocenjevanje P221-S310-1-3; razlage so naše.
LETO, ROK = 2022, "spomladanski"
DATUM = "četrtek, 9. junij 2022"
MINUT = 100
TOCKE = (30, 40)
RIC = {
    "pola": "https://www.ric.si/mma/P221-S310-1-1.pdf/2022101107541657/?m=1665467656",
    "ocenjevanje": "https://www.ric.si/mma/P221-S310-1-3.pdf/2022101107541419/?m=1665467654",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

DEL1 = [
    M(ZDR, "Kako otroku v vrtcu znižamo povišano telesno temperaturo nad 39,0 °C?", ["Otroku damo ustrezno zdravilo.", "Otroku damo piti dovolj hladne tekočine.", "Otroka hladimo z obkladki.", "Ukrepanje ni potrebno."], "C",
      "Vzgojiteljica ne sme dajati zdravil; hladi z obkladki in pokliče starše."),
    M(RAZ, "S starostjo se otrokom spreminja število besed, ki so jih usvojili, in kompleksnost njihovega govora. Takšni razvojni spremembi imenujemo",
      ["količinska in kakovostna sprememba.", "regresivna in telesna sprememba.", "moralna in socialna sprememba.", "cefalokavdalna in proksimodistalna sprememba."], "A", "Število besed je količina, kompleksnost govora kakovost."),
    M(KUR, "Program, ki ga izvaja javni vrtec in traja 6‒8 ur, imenujemo", ["krajši program.", "dnevni program.", "skrajšani program.", "poldnevni program."], "B", "Dnevni program traja 6–9 ur (v tej nalogi 6–8 ur), poldnevni 4–6 ur."),
    M(PED, "Družino, v kateri živijo oče, mati in otrok, imenujemo", ["enostarševska družina.", "razširjena družina.", "tradicionalna družina.", "reorganizirana družina."], "C", "Tradicionalno (jedrno, nuklearno) družino sestavljajo oče, mati in otroci."),
    M(PED, "Kako imenujemo komunikacijo, pri kateri je v ospredju govorjeni jezik?", ["Govorna komunikacija.", "Neverbalna ali nebesedna komunikacija.", "Verbalna ali besedna komunikacija.", "Neverjetna komunikacija."], "C", "Verbalna (besedna) komunikacija poteka z govorjenim ali pisanim jezikom."),
    M(RAZ, "Razvoj pozornosti poteka od pasivne k aktivni, kar pomeni, da", ["otrokove oči nesistematično begajo po novem predmetu.", "ima otrok najprej razvito neprostovoljno pozornost, pozneje razvije prostovoljno.",
                                                                        "je otrok bolj pozoren na velike predmete kakor na majhne.", "otroka bolj pritegnejo kontrasti kakor enobarvni predmeti."], "B", "Pasivna (neprostovoljna) pozornost se pojavi prej, aktivno (prostovoljno, namerno) usmerjanje pozornosti pa otrok razvije pozneje."),
    M(KUR, "Strokovna podlaga za delo v javnih vrtcih v Republiki Sloveniji je", ["Zakon o vrtcih.", "Bela knjiga o vzgoji in izobraževanju v RS.", "Kurikulum za vrtce.", "Konvencija o otrokovih pravicah."], "C", "Strokovna podlaga za delo v javnih vrtcih je Kurikulum za vrtce."),
    M(PED, "Kako imenujemo metodo socialnega učenja, ki temelji na ponavljanju dejanj?", ["Nezaupanje.", "Navajanje.", "Kaznovanje.", "Nagrajevanje."], "B", "Navajanje temelji na ponavljanju dejanj, dokler ne postanejo navada (npr. umivanje rok pred jedjo)."),
    M(PED, "Kako imenujemo motivacijo, pri kateri težnja po učenju prihaja iz okolja?", ["Notranja motivacija.", "Negativna motivacija.", "Zahtevana motivacija.", "Zunanja motivacija."], "D", "Zunanja motivacija izvira iz okolja."),
    K(RAZ, 7, "DA ali NE? (1) V predrojstvenem obdobju razvoja lahko različni teratogeni dejavniki povzročijo enako napako v razvoju. (2) Nedoslednost je učinkovit način vzgajanja. (3) Vzgojiteljica je odgovorna za čistočo igralnice v dopoldanskem času. "
      "(4) Ustanoviteljica zasebnega vrtca je fizična ali pravna oseba. (5) Novorojenčkova občutljivost za dotik in bolečino se v prvih dneh po rojstvu povečuje. (6) V kombiniranem oddelku je najmanj 7 otrok iz prvega starostnega obdobja. "
      "(7) Moralna vzgoja se uresničuje le v procesu identifikacije.",
      "(1) DA, (2) NE, (3) DA, (4) DA, (5) DA, (6) NE, (7) NE",
      "(6) Največ 7 otrok prvega obdobja. (7) Tudi s socialnim učenjem."),
    K(RAZ, 2, "Pretirano kritiziranje je eden od znakov ______ samopodobe. Še eden izmed drugih znakov te samopodobe je ______.",
      "negativne; npr. negativno vedenje, nenehno samopodcenjevanje, nasveti kot kritika, občudovanje brez tekmovanja, pretirana skrb za mnenje vrstnikov", ""),
    K(ZDR, 2, "Ob previjanju v vrtcu otrokovo pordelo kožo na zadnjici po ustreznem čiščenju z vlažno plenico še ______ in ______.", "osušimo; namažemo z zaščitno kremo (mazilom)", ""),
    K(KUR, 2, "Načelo vertikalne povezanosti poudarja povezanost med prvim in drugim starostnim obdobjem, med ______ in ______ ter med ______ in ______.", "vrtcem in šolo; vrtcem in družino", ""),
    K(KUR, 1, "______ sodeluje pri pripravi, načrtovanju in izvajanju vzgojno-izobraževalnega dela v oddelku vrtca.", "pomočnik (pomočnica) vzgojitelja", ""),
    K(RAZ, 2, "»Ne bom povabil Andreja na moj rojstni dan, saj on ni povabil mene na svojega.« Tak način moralnega presojanja je značilen za ______ stopnjo po Kohlbergu. Tej sledi ______ stopnja.", "predkonvencionalno; konvencionalna", ""),
    K(RAZ, 1, "Opišite primer mišljenja, v katerem se kaže animizem.", "npr. »Sonce je šlo spat, ker je utrujeno.« »Mizo boli, če jo brcneš.« »Avto je živ, ker se premika.«", ""),
    K(RAZ, 1, "Pojasnite pojem zasebni govor.", "Glasen govor s samim seboj, s katerim otrok usmerja svojo dejavnost (samoregulacija) in glasno razmišlja.", ""),
    K(PED, 1, "Pojasnite protislovnost socializacije.", "Otroka utesnjujemo v določeno kulturo in ga s tem omejujemo, hkrati pa je to utesnjevanje nujno za razvoj njegovih dispozicij.", ""),
    K(ZDR, 2, "V igralnici uporabljamo tudi snovi/predmete, ki jih po uporabi zavržemo med nevarne odpadke. Naštejte štiri.", "štiri od: lepilo, akrilne barve, olje, čistila, razkužila, belila, baterije, embalaža čistil …", ""),
]

DEL2 = [
    S("Dnevna rutina in področja dejavnosti", [KUR], "V Kurikulu za vrtce je poudarjen pomen prepletanja dnevne rutine in področij dejavnosti.", [
        P(4, "Poimenujte in opišite tri primere, pri katerih se prepletajo področja dejavnosti z dnevno rutino.",
          "tri od: obroki (matematika: zaporedje pribora; narava: higiena; družba: bonton; jezik: poimenovanje hrane); urejanje igralnice (matematika: levo-desno; jezik: poimenovanje predmetov; umetnost: izdelki); "
          "evidenca prisotnosti (matematika: preglednice); osebna higiena (narava: zdravje; jezik: poimenovanje; matematika: zaporedje umivanja; gibanje: fina motorika) …",
          "Trije primeri s tremi področji in opisom 4 točke; nato manj."),
    ]),
    S("Ana pri kosilu poje malo", [ZDR, KUR], "Dveletna Ana v vrtcu pri kosilu poje zelo malo. Vzgojiteljico to moti, zato jo sili, da poje vse, kar je na krožniku.", [
        P(2, "Presodite ustreznost ravnanja vzgojiteljice in utemeljite svojo odločitev.", "Ravnanje ni ustrezno, ker bi morala upoštevati načelo omogočanja izbire in drugačnosti.", "Presoja 1, utemeljitev 1 točka."),
        P(2, "Navedite štiri primere ustreznega ravnanja vzgojiteljice pri poteku kosila v prvi starostni skupini.",
          "štiri od: dovolj časa in prijetno vzdušje; spodbuja samostojnost in po potrebi pomaga; navaja na vedenje pri mizi; spodbuja pospravljanje; ne pita in spodbuja pokušanje; je zgled, ne grozi s hrano; upošteva izbiro; skrbi za varnost …", "Za štiri 2, za tri 1 točka."),
    ]),
    S("Sprehod do zavetišča za živali", [ZDR, RAZ], "Vzgojiteljica v skupini petletnikov načrtuje sprehod od vrtca do zavetišča za živali.", [
        P(2, "Napišite štiri pravila za varen sprehod po mestu.", "štiri od: dve strokovni delavki; odsevni jopiči; hoja po pločniku; otroci v parih; prometni predpisi; prečkanje na prehodu; brez divjanja …", ""),
        P(2, "Oblikujte štiri navodila za ustrezno vedenje otrok v zavetišču za živali.", "štiri od: ne tečemo; ne kričimo; ne mahamo z rokami; gibamo se počasi; živali se ne dotikamo brez dovoljenja …", ""),
        P(2, "Opišite dve značilnosti gibalnega razvoja, ki jih sprehod lahko pomaga razvijati.",
          "dve od: ravnotežje je lahko še slabo; težave z enakomernostjo gibanja (zaletavanje); hoja v vrsti in ritmično enolične dejavnosti so lahko težke še do 10. leta …", "Dve brez opisa 1 točka."),
    ]),
    S("Oprema in čistoča prostorov", [ZDR, KUR], "V vrtcu je zelo pomembna tudi opremljenost in čistoča prostorov.", [
        P(2, "Navedite štiri kriterije za ustrezno opremljeno garderobo.", "štiri od: vsaj 20 cm prostora na otroka; prostor, označen z znakom; obešalnik; prostor za copate, čevlje, nahrbtnik …", ""),
        P(2, "S tremi primeri pojasnite, kako uredimo igralnico za otroke prvega starostnega obdobja, da ustreza kriteriju stimulativnosti prostora.",
          "tri od: tematski kotički; kotiček za umik; vsaj en fleksibilen kotiček; stene odsevajo vsebino dela (plakati, fotografije, koledar); prostor za izdelke, ki ga urejajo otroci; igrače pregledno urejene v višini otrokovih oči …", "Za tri 2, za dve 1 točka."),
    ]),
    S("Tine skače po lužah", [RAZ, PED], "Na deževen dan gredo otroci na sprehod v gozd. Tine ves čas skače po blatnih lužah in noče držati dežnika. Ne upošteva opozoril vzgojiteljice.", [
        P(2, "Poimenujte in opišite Tinetovo čustveno potrebo, ki jo je vzgojiteljica želela pomagati zadovoljevati.",
          "potreba po disciplini in omejitvah (uveljavljanju in priznanju); ena od: otrok čuti, da ne bo smel predaleč; preizkuša meje; meje dajejo občutek varnosti", "Poimenovanje in opis 2 točki."),
        P(4, "Poimenujte in s primerom pojasnite dve metodi socialnega učenja, ki ju lahko uporabi vzgojiteljica, da jo bo Tine upošteval.",
          "dve od: seznanjanje in prepričevanje (pogovor, razlaga, zgodba, primeri iz življenja); spodbujanje (samostojno odločanje in sprejemanje posledic); preprečevanje (discipliniranje z vnaprejšnjim seznanjanjem s posledicami, jasne prepovedi z navedbo ustreznega dejanja)",
          "Vsaka metoda 1 točka, vsak primer 1 točka."),
    ]),
    S("Prižiganje sveč ob spomeniku", [PED, ZDR], "Ob prazniku bodo otroci drugega starostnega obdobja ob spomeniku prižgali svečo. V skupini sta dve deklici iz drugačnega kulturnega okolja, ki ne razumeta pomena prižiganja sveč.", [
        P(4, "Na štirih primerih pojasnite, kako v vrtcu pomagamo otroku, ki prihaja iz drugačnega kulturnega okolja, pri vključevanju v skupino.",
          "štiri od: zgodaj ga prepoznamo in mu težave razložimo, gradimo samopodobo; usmerimo se na pozitivne podporne dejavnike iz okolja; v ospredje postavimo, kar zna; delo v manjših skupinah in individualna pomoč; zaposlimo ga s tem, kar ima rad; tesno sodelujemo s starši …", ""),
        P(2, "Metka se je dotaknila pokrovčka sveče in na prstu se ji je pojavil mehurček. Poimenujte vrsto poškodbe in opišite ustrezno oskrbo.",
          "opeklina; hladimo s hladno vodo, dokler bolečina ne mine (pravilo 15: 15 minut z vodo pri 15 °C)", "Poimenovanje in opis 2 točki."),
    ]),
    S("Anja in samostojnost", [RAZ], "Anja je stara leto in pol in je pred dvema mesecema shodila. Na poti samostojnosti se je že srečala s številnimi omejitvami, kot so vrata igralnice in električne vtičnice.", [
        P(3, "Poimenujte stopnjo psihosocialnega razvoja po Eriksonu, na kateri je Anja. Opišite ustrezno odzivanje staršev in vzgojiteljev, da bi Anji pomagali pozitivno razrešiti konflikt.",
          "samostojnost proti dvomu vase (sramu); odrasli zagotovijo primeren nadzor in meje, da se otrok nauči samonadzora in uveljavljanja svojih potreb ter krepi samostojnost", "Poimenovanje 1, opis 2 točki."),
        P(1, "Opišite način odzivanja staršev in/ali vzgojiteljev, ki prispeva k negativni razrešitvi tega konflikta.", "Pretirano omejevanje in nadzorovanje, ki otroku onemogoča uveljavljanje potreb in samostojnosti.", ""),
        P(1, "Navedite še eno značilnost Eriksonove teorije.", "ena od: ima osem stopenj; razvoj osebnosti poteka vse življenje; razreševanje konfliktov je povezano z odnosi z drugimi", ""),
    ]),
    S("Priprava na opismenjevanje", [IGR, PED], "Skupina petletnikov je vadila risanje različnih krivulj in likov, da bi se pripravili na opismenjevanje v šoli.", [
        P(3, "Opišite tri značilnosti porajajoče se pismenosti.",
          "tri od: pri 3–4 letih rišejo znake, podobne črkam; črk še ne povezujejo z glasovi, izmišljajo si črke in jim dajejo pomen; želijo, da odrasli povedo, kaj so napisali; pri petih letih pišejo prave črke in jih usklajujejo z glasovi; zrcaljenje črk …", ""),
        P(2, "Poimenujte in pojasnite, v okviru katere oblike sodelovanja s starši bo vzgojiteljica razložila pomen te vaje vsem staršem.",
          "roditeljski sestanek: vsem staršem hkrati pojasnimo pomembne značilnosti vzgoje in izobraževanja ter izhodišča za pomoč otrokom, brez izpostavljanja posameznikov", "Poimenovanje in pojasnitev 2 točki."),
    ]),
]
