# Vzgoja predšolskega otroka, poklicna matura, jesenski rok 2020 (P202-S310-1-1). Naloge RIC, rešitve po navodilih za
# ocenjevanje P202-S310-1-3; razlage so naše.
LETO, ROK = 2020, "jesenski"
DATUM = "ponedeljek, 31. avgust 2020"
MINUT = 100
TOCKE = (30, 40)
RIC = {
    "pola": "https://www.ric.si/mma/p202-s310-1-1-pdf/2021041113525801/?m=1618141978",
    "ocenjevanje": "https://www.ric.si/mma/p202-s310-1-3-pdf/2021041113525865/?m=1618141978",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

DEL1 = [
    M(PED, "Za kateri model moralne vzgoje je značilno, da otroku predstavi tradicionalna pravila in norme, o katerih se ne dvomi?", ["Kulturno-transmisijski model.", "Permisivni model.", "Permanentni model.", "Procesno-razvojni model."], "A", "Kulturno-transmisijski model prenaša tradicionalna pravila in norme, ki jih otrok sprejme brez dvoma."),
    M(RAZ, "Katera od navedenih značilnosti mišljenja je značilna za stopnjo formalnologičnih operacij?", ["Uporaba predkonceptov ali predpojmov.", "Logične naloge morajo biti podprte s konkretnim materialom.",
                                                                                                         "Mišljenje je tudi abstraktno.", "Traja približno od 6. do 11. leta starosti."], "C", "Na stopnji formalnologičnih operacij (od približno 11. leta) postane mišljenje abstraktno. Opori na konkretni material in starost 6–11 let sta značilni za konkretne operacije, predpojmi pa za predoperativno stopnjo."),
    M(KUR, "V homogenem oddelku prve starostne skupine je lahko največ", ["10 otrok.", "12 otrok.", "14 otrok.", "16 otrok."], "C", "12 po normativu, s fleksibilnim normativom (+2) največ 14."),
    M(PED, "Za katero učno obliko gre, če starejši otrok pomaga mlajšemu pri obuvanju?", ["Frontalno.", "Skupinsko.", "Individualno.", "Delo v dvojicah."], "D", "Ko starejši otrok pomaga mlajšemu, delata v paru: to je delo v dvojicah."),
    M(RAZ, "Morov refleks novorojenčka se kaže v tem, da", ["dojenček razpre prste na podplatu, ko se dotaknemo roba podplata.", "dojenček močno stisne naš prst, kadar se dotaknemo njegove dlani.",
                                                         "dojenček iztegne roke in noge, kadar nenadoma izgubi podporo pod glavo ali sliši močan zvok.", "dojenček iztegne desno roko in nogo ter glavo obrne v desno, kadar ga položimo na hrbet."], "C",
      "A je Babinskijev, B prijemalni, D tonični vratni refleks."),
    M(PED, "Kako imenujemo komunikacijo, pri kateri je v ospredju govorica telesa?", ["Govorna komunikacija.", "Neverbalna ali nebesedna komunikacija.", "Verbalna ali besedna komunikacija.", "Neverjetna komunikacija."], "B", "Neverbalna (nebesedna) komunikacija poteka z govorico telesa: mimiko, kretnjami in držo."),
    M(KUR, "Pomočnica vzgojiteljice lahko samostojno", ["izvaja prehranjevanje, nego in počitek otrok.", "vodi roditeljski sestanek oddelka.", "načrtuje vzgojno delo v oddelku.", "spremlja razvoj otroka."], "A", "Pomočnica samostojno izvaja dnevno rutino (prehranjevanje, nego, počitek); načrtovanje, spremljanje razvoja in roditeljske sestanke vodi vzgojiteljica."),
    M(PED, "Kdo vodi pogovorno/govorilno uro s starši?", ["Ravnateljica.", "Svetovalna delavka.", "Vzgojiteljica.", "Pomočnica vzgojiteljice."], "C", "Pogovorne ure s starši vodi vzgojiteljica, ki je odgovorna za oddelek."),
    M(ZDR, "Po epileptičnem napadu otrok še ni pri zavesti, zato ga namestimo", ["v stabilen bočni položaj.", "v polsedeči položaj.", "v položaj zarodka.", "v ležeči položaj z dvignjenimi nogami."], "A", "Nezavestnega otroka, ki diha, položimo v stabilen bočni položaj, da ne zapre dihalne poti z jezikom ali bruhanjem."),
    K(KUR, 7, "DA ali NE? (1) Priprava na vzgojno-izobraževalno delo je namenjena predvsem otroku. (2) Separacijska anksioznost se pri večini dojenčkov začne kazati okrog 11. meseca. (3) Krajši program traja 4‒6 ur. "
      "(4) Porajajoča se pismenost se začne razvijati pri vstopu v šolo. (5) Otrokovo učenje je odvisno od pozitivne interakcije z odraslim. (6) V vrtcu mora predšolski otrok spati vsaj pol ure na dan. (7) Prinašanje doma pečenih piškotov je v vrtcu dobrodošlo.",
      "(1) NE, (2) NE, (3) DA, (4) NE, (5) DA, (6) NE, (7) NE",
      "(1) Priprava je namenjena vzgojitelju. (2) Okoli 8. meseca. (3) Po ključu RIC DA. (6) Otrok ni dolžan spati, ima pravico do počitka. (7) Domača hrana je lahko nevarna (alergeni, higiena)."),
    K(ZDR, 2, "Ob krvavitvi iz nosu glavo poškodovanca nagnemo ______ in zmanjšamo krvavitev z/s ______.", "naprej; stiskom nosu in/ali obkladkom na zatilje", "Glave ne nagibamo nazaj, ker bi kri tekla v žrelo."),
    K(KUR, 2, "Predšolsko vzgojo v Republiki Sloveniji izvajajo ______ in ______ vrtci. V vrtce so vključeni otroci, stari od ______ do ______.", "javni in zasebni; od 11 mesecev do vstopa v šolo", ""),
    K(RAZ, 2, "Sestavljena čustva imenujemo tudi ______. Dve izmed sestavljenih čustev sta ______ in ______.", "čustva samozavedanja (kompleksna); dve od: ljubosumje, ponos, krivda, sram …", "Za tri 2 točki."),
    K(PED, 1, "Vrtec poskuša otroku prvi vstop v vrtec olajšati s/z ______.", "postopnim uvajanjem", ""),
    K(RAZ, 2, "Na telesni razvoj vpliva športna aktivnost, lahko pa tudi ______ in ______.", "dva od: genetika, zdravstvena oskrba, urbanizacija, letni časi in podnebje, kronični stres …", ""),
    K(RAZ, 1, "Navedite eno značilnost razvoja sluha.", "ena od: slušni organi se razvijejo že v maternici; novorojenčki najraje poslušajo človeški glas; ugotovijo smer zvoka; ločijo pesmi za igro in uspavanje …", ""),
    K(PED, 1, "Pojasnite enega od dveh procesov, v katerih se uresničuje moralna vzgoja.", "identifikacija (otrok se uči, kaj je prav, od osebe, s katero se poistoveti) ali socialno učenje (posnemanje zgleda odraslih)", ""),
    K(ZDR, 2, "Kakšna je ustrezna stopnja vlažnosti v igralnici in zakaj je pomembno, da smo nanjo pozorni?", "40–60 %; prenizka vlažnost poveča možnost obolenj, previsoka preprečuje ohlajanje telesa", "Vsak del 1 točka."),
    K(RAZ, 1, "Opredelite pojem proindividualno vedenje.", "Vedenje, s katerim si posameznik prizadeva doseči dobiček zase.", ""),
]

DEL2 = [
    S("Plavalni tečaj", [ZDR, IGR], "Za predšolske otroke v vrtcu Pedenjped organizirajo plavalni tečaj.", [
        P(2, "Napišite štiri pravila za varno izvedbo plavalnega tečaja.",
          "štiri od: 8 otrok na usposobljenega strokovnega delavca; vedno vidimo vse otroke; prisoten reševalec; strokovna delavka na suhem; otroci ubogajo na besedo; brez tekanja ob bazenu …", ""),
        P(2, "Navedite štiri vloge odraslega s področja dejavnosti gibanje, ki jih lahko uresničujemo na plavalnem tečaju.",
          "štiri od: prijetno vzdušje; izzivi; spodbuja, usmerja, popravlja; spremlja razvoj; pohvali; pozornost nadarjenim in manj spretnim; povezuje področja; različne metode; sodelovanje; varnost …", ""),
    ]),
    S("Miha je zbolel", [ZDR, PED], "Vzgojiteljica opazi, da je Miha danes drugačen: bolj miren, ne želi se igrati in nima apetita. Posumi, da je zbolel.", [
        P(1, "Naštejte štiri dodatne simptome, ki kažejo na pojav bolezni.", "štiri od: povišana temperatura, izpuščaji, bledica ali rdečica, kihanje, kašljanje, bruhanje, driska, smrkanje, glavobol …", ""),
        P(2, "Navedite štiri ukrepe, s katerimi vzgojiteljica ustrezno poskrbi za Miha.", "štiri od: več pozornosti; vpraša ga po počutju; izmeri temperaturo; ne sili ga jesti in se igrati; omogoči počitek (obvesti starše) …", ""),
        P(2, "Utemeljite, za katero obliko formalnega sodelovanja gre, če vzgojiteljica povabi na pogovor Mihove starše.", "pogovorna ura: pogovor s starši o razvoju in delovanju njihovega otroka; o drugih otrocih ne govorimo", ""),
    ]),
    S("Tim in trma", [RAZ, PED], "Triletni Tim je prišel v vrtec zaspan. Ko mu je vzgojiteljica ponudila mirne igre in risanje, je kričal »Nočem!«, glasno jokal, stekel k blazini in z glavo udarjal obnjo.", [
        P(3, "Poimenujte pojav, opisan v primeru. Pri kateri starosti se običajno pojavi? Opišite enega izmed prevladujočih razlogov za ta pojav.",
          "trma; po prvem letu (2.–3. leto); ena od: frustracija zaradi ovir, ki jih ne zna rešiti (nizek frustracijski prag); govor še ni razvit; ni strategij spoprijemanja; prve težnje po osamosvajanju", "Vsak del 1 točka."),
        P(2, "Oblikujte dva predloga primernega odzivanja vzgojiteljice na Timovo vedenje.",
          "dva od: poskrbi za varnost (da ne poškoduje sebe ali drugih); ga objame, če ve, da mu to ustreza; počaka, da trma mine, nato se z njim pogovori …", ""),
    ]),
    S("Kdaj pride mami?", [RAZ], "Andrej je pred kratkim začel obiskovati vrtec. Ob kosilu nestrpno pričakuje starše. Na vprašanje, kdaj pride mami, vzgojiteljica odgovori »kmalu«, kar Andreja ne zadovolji.", [
        P(2, "Opišite dve značilnosti razumevanja pojma časa v predšolskem obdobju.",
          "dve od: čas razumejo po zaporedju dogodkov; krajše intervale prej kot daljše; dele dneva prej kot dni v tednu; štiriletniki ne ločijo »čez nekaj dni« od »čez nekaj tednov« …", ""),
        P(2, "Oblikujte predlog vzgojiteljičinega odgovora, ki bi bil za Andrejevo razumevanje primernejši.",
          "Odgovor z zaporedjem dnevne rutine, npr.: »Najprej bomo pojedli kosilo, si umili roke in šli počivat; ko se zbudiš, pride mami.«", "Konkreten predlog z opisom 2 točki, splošen 1 točka."),
    ]),
    S("Delitev odgovornosti med vrtcem in starši", [PED, KUR], "Družinska in institucionalna vzgoja se morata dopolnjevati, pomembna je delitev odgovornosti in pristojnosti.", [
        P(3, "Navedite šest nalog (pristojnosti), ki jih mora vzgojiteljica upoštevati pri odnosu z otrokovimi starši.",
          "spoštovanje zasebnosti, kulture, vere in vrednot družin; varstvo osebnih podatkov; sprotna izmenjava informacij; obveščanje na oglasni deski; roditeljski sestanki in pogovorne ure; strokovna avtonomija; vabilo staršem k sodelovanju",
          "Za šest 3, za pet ali štiri 2, za tri ali dve 1."),
        P(2, "Navedite šest najpomembnejših pravic staršev, ki jih poudarja načelo sodelovanja s starši.",
          "postopno uvajanje; obvestilo o programih; sprotna izmenjava informacij; poglobljen razgovor; sodelovanje pri načrtovanju; po dogovoru sodelovanje pri vzgojnem delu; seznanjanje s pravicami in odgovornostmi", ""),
        P(2, "Poimenujte in pojasnite dve formalni obliki sodelovanja med starši in vzgojiteljico.",
          "roditeljski sestanek (z vsemi starši hkrati o splošnih stvareh in delu skupine); pogovorna ura (s starši enega otroka, izključno o njem)", "Obe s pojasnilom 2 točki; sicer 1."),
    ]),
    S("Jesenski gozd", [KUR, ZDR], "Vzgojiteljica načrtuje obisk jesenskega gozda v bližini vrtca.", [
        P(2, "Navedite štiri področja dejavnosti iz Kurikula za vrtce in jim določite primerno dejavnost za obisk jesenskega gozda.",
          "štiri od: gibanje (hoja in tek po različnih površinah); jezik (poimenovanje rastlin, plodov, dreves); umetnost (izštevanke, zvoki narave); narava (vreme, rastline, živo in neživo); družba (pravila, poklici v gozdu); matematika (oblike, orientacija, razvrščanje) …",
          "Štiri z dejavnostjo 2 točki; sicer 1."),
        P(1, "Navedite tri načela uresničevanja ciljev Kurikula za vrtce, ki jih mora vzgojiteljica upoštevati pri obisku jesenskega gozda.",
          "tri od: omogočanje izbire; spoštovanje zasebnosti; uravnoteženost; enake možnosti in multikulturalizem; horizontalna povezanost; sodelovanje z okoljem; razvojno-procesni pristop", "Za tri ali dve 1 točka."),
        P(2, "Opišite, kako prepoznate klopa in kaj morate storiti, če je že zapičen v kožo.",
          "Klop je pajkovec s 3 (ličinka) ali 4 (odrasel) pari členjenih nog, telo iz glavoprsja in zadka. Zapičenega (s soglasjem staršev) čim hitreje odstranimo.", "Vsak del 1 točka."),
    ]),
    S("Izdelava lutk", [PED, RAZ], "Otroci z vzgojiteljico izdelujejo lutke za predstavo. Vsako lutko izdelujejo po trije otroci skupaj, zato včasih izbruhnejo nesoglasja glede oblike in oblačil.", [
        P(1, "Za katero obliko pedagoškega dela gre v opisanem primeru?", "skupinska učna oblika", ""),
        P(2, "Poimenujte štiri temelje za učinkovito sporazumevanje v skupini, s katerimi bo vzgojiteljica otrokom pomagala zgladiti nesoglasja.",
          "štiri od: sočutna odrasla oseba; pozorno poslušanje; ustrezno odzivanje na vprašanja in prošnje; prepoznavanje neverbalne komunikacije; pozitivna sporočila; skrb za dobre medvrstniške odnose …", ""),
        P(3, "Otroci se lahko pri skupinskem delu vedejo tudi agresivno. Navedite dve vrsti agresivnosti in eno ponazorite s primerom.",
          "dve od: telesna (brcne drugega); besedna (zmerja); posredna (izločijo otroka iz omizja, obrekujejo); neposredna (Jan udari Jerneja); instrumentalna (odrine za igračo); sovražna (udari, da zaboli); reaktivna (vrne udarec); proaktivna (izsiljuje) …",
          "Dve vrsti in en primer 3 točke; ena s primerom 2; dve brez primera 1."),
    ]),
    S("Vesna in Jan v kombiniranem oddelku", [PED, KUR, IGR], "V kombiniranem oddelku dveletni Jan petletni Vesni ves čas jemlje igrače in jih razmetava. Vesna ga zato pogosto udari. Če jo vidi vzgojiteljica, jo kaznuje, Janu pa ne reče ničesar.", [
        P(2, "Navedite štiri načine, kako lahko odrasli pomagajo otroku pri uspešnem spopadanju s socialnimi konflikti.",
          "štiri od: sprejmemo in potrdimo občutja; začnemo s problemom, ki ga poimenuje otrok; otroka vključimo v reševanje; spodbudimo čim več rešitev; skupaj izberemo najsprejemljivejšo; dogovorimo se o izvedbi", ""),
        P(1, "Navedite tri značilnosti formalne skupine v vrtcu.", "tri od: otroci so vanjo dodeljeni; praviloma se prej ne poznajo; sestava je predpisana, načrtovana, določena od zunaj; zapleten komunikacijski sistem …", "Za tri ali dve 1 točka."),
        P(1, "Navedite štiri zahteve/kriterije za varno igračo.", "štiri od: brez ostrih robov, varni materiali, ustrezne barve, brez lomljivih delov, stabilna …", "Za štiri ali tri 1 točka."),
    ]),
]
