# Vzgoja predšolskega otroka, poklicna matura, spomladanski rok 2025 (P251-S310-1-1). Naloge RIC, rešitve po navodilih za
# ocenjevanje P251-S310-1-3; razlage so naše.
LETO, ROK = 2025, "spomladanski"
DATUM = "petek, 6. junij 2025"
MINUT = 100
TOCKE = (30, 40)
RIC = {
    "pola": "https://www.ric.si/mma/P251-S310-1-1.pdf/2025101007152623/?m=1760073326",
    "ocenjevanje": "https://www.ric.si/mma/P251-S310-1-3.pdf/2025101007152612/?m=1760073326",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

DEL1 = [
    M(PED, "Kako imenujemo proces, v katerem si udeleženci izmenjujejo različna sporočila?", ["Komunikacija.", "Konflikt.", "Konstrukcija.", "Kreativnost."], "A", "Komunikacija je proces izmenjave sporočil med udeleženci."),
    M(RAZ, "Teratogeni dejavniki najbolj vplivajo na razvoj ploda v", ["terminalnem obdobju predrojstvenega razvoja.", "embrionalnem obdobju.", "fetalnem odboju.", "kolateralnem obdobju."], "B",
      "V embrionalnem obdobju se oblikujejo organi, zato so okvare takrat najhujše."),
    M(KUR, "Kurikulum za vrtce je", ["pravno-formalna podlaga za delo v vseh vrtcih v Republiki Sloveniji.", "pravno-formalna podlaga za delo v javnih vrtcih v Republiki Sloveniji.",
                                    "strokovna podlaga za delo v vseh vrtcih v Republiki Sloveniji.", "strokovna podlaga za delo v javnih vrtcih v Republiki Sloveniji."], "D",
      "Je strokovni (ne pravni) dokument in velja za javne vrtce; zasebni imajo lahko svoj program."),
    M(RAZ, "Katera trditev je napačna?", ["Otroci postanejo boljši bralci, če njihovi starši uporabljajo bogat besedni zaklad.", "Socialni govor je tiho govorjenje s samim seboj.",
                                         "Otroci, pri katerih se pojavi odloženi razvoj govora, so lahko tudi povprečno ali nadpovprečno inteligentni.", "Pri treh letih povprečen malček uporablja od 900 do 1000 različnih besed."], "B",
      "Socialni govor je namenjen drugim; govorjenje s seboj je egocentrični (zasebni) govor."),
    M(PED, "Kako imenujemo primarno skupnost najmanj dveh generacij, katere člani so med seboj tesno socialno in čustveno povezani?", ["Ekipa.", "Družina.", "Vrtec.", "Razred."], "B", "Družina je primarna skupnost vsaj dveh generacij, ki so tesno socialno in čustveno povezane."),
    M(KUR, "Katero načelo uresničevanja ciljev Kurikula za vrtce poudarja, da je v ospredju predšolske vzgoje otrokov vsesplošni razvoj?",
      ["Načelo vertikalne povezanosti.", "Načelo omogočanja izbire in drugačnosti.", "Načelo demokratičnosti in pluralizma.", "Načelo razvojno-procesnega pristopa."], "D",
      "Razvojno-procesni pristop: pomemben je proces učenja in celostni razvoj otroka, ne končni izdelek."),
    M(ZDR, "Ob oteženem dihanju zaradi oslovskega kašlja otroka namestimo", ["v sedeč položaj.", "v ležeč položaj.", "v polsedeč položaj.", "na trebuh."], "C", "Polsedeč položaj razbremeni prepono in olajša dihanje."),
    M(PED, "Med katere oblike sodelovanja sodijo pikniki, kulturne prireditve s starši, športni popoldnevi?", ["Formalne.", "Frontalne.", "Neformalne.", "Nenačrtovane."], "C",
      "Formalne oblike so roditeljski sestanki in govorilne ure, neformalne pa druženja."),
    M(PED, "Kako imenujemo opazovanje, ki je usmerjeno k posameznemu otroku in z njim otroku namenimo posebno pozornost?", ["Nepozorno opazovanje.", "Naključno opazovanje.", "Napačno opazovanje.", "Načrtno opazovanje."], "D", "Načrtno opazovanje je vnaprej pripravljeno in usmerjeno na določenega otroka ali vedenje."),
    K(PED, 7, "DA ali NE? (1) Otrokove pravice so pravice otrok od rojstva do petnajstega leta. (2) Otrokova telesna masa je ob koncu prvega leta glede na porodno podvojena. "
      "(3) Ob času kapljično nalezljive bolezni v vrtcu pogosteje prezračujemo prostor. (4) Krajši program je namenjen otrokom, ki redno obiskujejo vrtec. (5) Postopno uvajanje otroku oteži vstop v vrtec. "
      "(6) Socializacija je proces vraščanja posameznika v družbo. (7) Altruizem pomeni nudenje pomoči drugemu brez pričakovanja plačila ali povratne usluge.",
      "(1) NE, (2) NE, (3) DA, (4) NE, (5) NE, (6) DA, (7) DA",
      "(1) Do 18. leta. (2) Masa se v prvem letu potroji (podvoji se okoli 5. meseca). (4) Krajši program je za otroke, ki vrtca ne obiskujejo. (5) Uvajanje vstop olajša."),
    K(ZDR, 2, "V telovadnici mora biti temperatura ______ kot v igralnici, in sicer ______ °C, v igralnici drugega starostnega obdobja pa mora biti ______ °C.", "nižja; 18 °C; 20 °C", "Dopustno odstopanje ±1 °C. Za tri pravilne 2 točki."),
    K(RAZ, 2, "V prvih tednih po rojstvu otrok še ni navezan na točno določeno osebo. To stopnjo imenujemo ______. Močna navezanost na vsaj eno bližnjo osebo nastopi okrog osmega meseca. To stopnjo imenujemo ______.",
      "stopnja pred navezanostjo; jasna (specifična) navezanost", ""),
    K(KUR, 2, "Predšolska vzgoja poteka v dveh starostnih obdobjih: ______ obdobje: otroci od ______ do ______ let, in ______ obdobje: otroci od ______ let do ______.",
      "prvo: od 11 mesecev do 3 let; drugo: od 3 let do vstopa v šolo", "Za šest ali pet pravilnih 2 točki."),
    K(RAZ, 2, "Pozornost, ki je otroku dana naravno, imenujemo ______. Prostovoljno pozornost imenujemo tudi ______ pozornost.", "pasivna (neprostovoljna, nenamerna); aktivna (namerna)", ""),
    K(PED, 1, "Za optimalen razvoj otrokove osebnosti je v vzgoji potrebna primerna mera ______ med otrokom in starši oziroma vzgojiteljem.", "frustracij (konfliktov)", ""),
    K(ZDR, 2, "Napišite štiri dejavnike, ki otroku v vrtcu omogočijo nemoten počitek.", "štiri od: ustrezna temperatura, tišina, prezračenost, občutek varnosti, stalna rutina …", ""),
    K(PED, 1, "Navedite učne oblike, ki jih uporabljamo v vzgojno-izobraževalni praksi.", "frontalna (skupna), skupinska, individualna, delo v dvojicah (parih)", "Za štiri ali tri 1 točka."),
    K(RAZ, 1, "Opišite eno izmed komponent otrokovega temperamenta.",
      "ena od: raven dejavnosti (količina gibanja); ritmičnost (rednost bioloških funkcij); odkrenljivost (kako hitro ga zmoti dražljaj); približevanje/umik (novo izkušnjo sprejme ali se ji umakne); moč odzivanja …", ""),
    K(RAZ, 1, "S primerom ponazorite progresivno razvojno spremembo.", "npr. malček začne uporabljati dvobesedne stavke; otrok uporablja kahlico in ne potrebuje več plenic …", ""),
]

DEL2 = [
    S("Posvojena Tina", [PED, RAZ], "Petletna Tina je posvojena. Njena biološka starša prihajata iz Azije, zato si posvojitelja prizadevata, da Tina vsaj delno ohranja kulturne vzorce svoje kulture.", [
        P(3, "Navedite in pojasnite tri temeljne naloge družine.",
          "biološke in biosocialne (reprodukcija, krvno sorodstvo, sorodstveni odnosi); ekonomske (hrana, obleka, toplota, varnost, bivališče); socialno-psihološke in duhovne (socializacija, individualizacija, prenos tradicij, kulture, norm)",
          "Tri z razlago 3 točke; dve z razlago ALI tri in ena razlaga 2 točki; samo tri navedbe ALI samo razlage 1 točka."),
        P(2, "Pojasnite pojem bilingvizem in opišite eno od njegovih značilnosti.",
          "Bilingvizem je dvojezičnost: posameznik brez težav uporablja dva jezika in prehaja med njima. Ena od: mešanje kodov (besede obeh jezikov v enem stavku); jezika se najhitreje naučimo od 2. leta do pubertete; pozitiven vpliv na miselni razvoj …", ""),
    ]),
    S("Uničena obleka za punčko", [PED, RAZ], "Med igro petletnih otrok pride do nesoglasja pri izbiri obleke za punčko. Eva v jezi uniči obleko punčke druge deklice. Vzgojiteljica želi, da Eva razmisli, kako bo popravila škodo.", [
        P(2, "Pojasnite šest pogojev za uspešno restitucijo.",
          "napake so dovoljene; povračilo je iskreno; brez jeze; povzročitelj se mora potruditi; povračilo zadovolji oškodovanca; povezano je s prekrškom; vezano je na vrednoto; povzročitelja ne kritiziramo in mu ne vzbujamo krivde …",
          "Za šest ali pet 2 točki, za štiri ali tri 1 točka."),
        P(2, "Predšolski otrok je prepričan, da so misli in čustvovanje drugih enaki njegovim. Poimenujte to miselno značilnost in jo ponazorite s svojim primerom.",
          "egocentrizem; npr. Jernej sestrici podari bager, ker se njemu zdi najboljše darilo, čeprav si ona želi voščenke; otrok si zakrije oči in reče »Ni me!« …", ""),
    ]),
    S("Otrok, ki izstopa", [RAZ, PED], "V skupino je vključen otrok, ki izstopa po videzu, vedenju in jeziku. Vzgojiteljica si prizadeva z njim vzpostaviti ustrezno komunikacijo.", [
        P(2, "Zapišite tri možnosti, kako lahko tega otroka sprejmejo drugi otroci v skupini.",
          "sprejmejo ga medse; izključujejo ga, žalijo, odklonijo; ostane neopažen; ga ne žalijo, a ga tudi ne sprejmejo …", "Za tri 2 točki, za dve 1 točka."),
        P(3, "Navedite in opišite tri temelje dobre komunikacije z otrokom.",
          "tri od: sočutna odrasla oseba (zaznava otrokovo doživljanje in se odloča v njegovo korist); pozorno poslušanje (zbrano, z odzivi in povratnimi vprašanji); prepoznavanje neverbalne komunikacije (mimika, drža, poimenuje občutja); "
          "pozitivna sporočila (jaz sporočila, spodbudni trdilni stavki) …", "Tri s tremi opisi 3 točke, s dvema ali enim 2 točki; sicer 1 točka."),
    ]),
    S("Spomladanske cvetlice ob gozdu", [ZDR, IGR], "Otroci in vzgojiteljica preživljajo čas ob robu gozda, kjer cvetijo zvončki, vijolice, žafrani, trobentice, marjetice in kakšen pasji zob.", [
        P(1, "Navedite navodilo z utemeljitvijo, ki ga bo vzgojiteljica dala otrokom, da zagotovi večjo varnost.", "Cvetlic naj se ne dotikajo in jih ne nabirajo sami, ker je veliko spomladanskih cvetnic strupenih.", ""),
        P(2, "Naštejte tri strupene in tri užitne spomladanske cvetnice.", "strupene: zvonček, žafran, kronice, pasji zob, narcise …; užitne: marjetice, vijolice, trobentice, detelja, čemaž …", "Vsaka trojka 1 točka."),
        P(2, "Navedite štiri primere, kakšna je vloga odraslega pri področju dejavnosti narava.",
          "štiri od: omogoča prinašanje živih bitij, opazovanje, skrb in vračanje v naravo; spodbuja opisovanje lastnosti; navaja na poskuse; spodbuja uporabo vseh čutil; spodbuja vprašanja in raziskovanje; spoštuje otrokov način razmišljanja; "
          "ugotovitev ne označuje kot pravilnih ali napačnih; povezuje z drugimi področji …", ""),
    ]),
    S("Otroci odklanjajo zelenjavo", [ZDR, PED, KUR], "Vzgojiteljica opazi, da otroci v njeni skupini odklanjajo zelenjavo.", [
        P(2, "Utemeljite dve posledici, ki ju lahko povzroči takšna prehrana pri otrocih.", "dve od: slabša odpornost (premalo vitaminov); mišični krči (premalo mineralov); neurejena prebava (premalo vlaknin) …", ""),
        P(1, "Poimenujte in opišite metodo socialnega učenja, ki naj jo uporabi vzgojiteljica, da bodo otroci pogosteje pojedli več zelenjave.",
          "spodbujanje (otroka usmerjamo, da naredi, kar zmore) ali navajanje (z vztrajnim ponavljanjem in zgledom dosežemo, da dejanje postane samodejno)", "Poimenovanje z opisom 1 točka."),
        P(2, "Navedite štiri področja dejavnosti iz Kurikula za vrtce in za vsako določite primerno dejavnost, kako pripraviti zelenjavni krožnik.",
          "štiri od: gibanje (rezanje, fina motorika); jezik (poimenovanje, opis zelenjave); umetnost (oblikovanje krožnika); narava (vrste zelenjave, pomen v prehrani); družba (sodelovanje, pravila); matematika (oblike, štetje, barve, velikost) …",
          "Štiri z dejavnostjo 2 točki; tri ali dve z dejavnostjo ALI štiri brez 1 točka."),
    ]),
    S("Igre z žogo", [IGR, KUR, RAZ], "Skupina otrok, starih 2–3 leta, se na vrtčevskem igrišču igra igre z žogo.", [
        P(2, "Navedite štiri vloge odraslega na področju dejavnosti gibanje, ki jih lahko uresničujemo pri igri z žogo.",
          "štiri od: prijetno in zaupno vzdušje; ustrezni izzivi; spodbuja, opogumlja, usmerja, popravlja; opazuje gibalni razvoj; pohvali prizadevanja; pozornost nadarjenim in manj spretnim; povezuje z drugimi področji; različne metode; spodbuja sodelovanje; skrb za varnost …", ""),
        P(2, "Zapišite tri načela uresničevanja ciljev Kurikula za vrtce, ki jih moramo upoštevati pri igrah z žogo.",
          "tri od: omogočanje izbire in drugačnosti; spoštovanje zasebnosti in intimnosti; uravnoteženost; enake možnosti in upoštevanje različnosti; multikulturalizem; horizontalna povezanost; sodelovanje z okoljem; razvojno-procesni pristop …",
          "Za tri 2 točki, za dve 1 točka."),
        P(2, "Skupna igra lahko pripelje tudi do konfliktov in agresivnega vedenja. Poimenujte in opišite dve vrsti agresivnosti, ki se lahko pojavita med igro.",
          "dve od: telesna (brcanje, grizenje); besedna (zmerjanje); posredna (obrekovanje); neposredna; instrumentalna (za dosego cilja, predmeta); sovražna (namen prizadeti); reaktivna (odziv na napad); proaktivna (nadvladovanje) …", ""),
    ]),
    S("Senčne lutke", [RAZ, ZDR], "Vzgojiteljice pripravijo predstavo s senčnimi lutkami. Ko se lutke oddaljujejo od platna, postajajo večje in nekateri mlajši otroci se prestrašijo.", [
        P(3, "Pojasnite pojem naučeni strah in z dvema značilnostma primerjajte doživljanje strahu pri različno starih otrocih.",
          "Naučeni strah je strah pred situacijami, osebami ali stvarmi zaradi slabe izkušnje (zdravnik, ki je cepil) ali posnemanja strahu bližnjih (mama se boji psa). Dve od: v zgodnjem otroštvu je strahov več kot pri dojenčkih in malčkih; "
          "dojenčki se bojijo močnih dražljajev (poki); malčki velikih živali in gospodinjskih aparatov; v zgodnjem otroštvu teme, ločitve, samote, žuželk; pri 5–6 letih fantazijskih bitij …", "Pojasnilo 1 točka, dve primerjavi 2 točki."),
        P(1, "S primerom pojasnite, kako vzgojiteljica poskrbi za ustrezno svetlobo v igralnici.", "npr. zatemnitev med spanjem ali senčno predstavo; veliko svetlobe pri vajah za fino motoriko …", ""),
    ]),
    S("Sprehod do nogometnega igrišča", [RAZ, ZDR, PED], "Skupino 3–4 leta starih otrok sta strokovni delavki peljali na sprehod. Otroci so hodili v parih. Manca se je spotaknila ob razpoko, Anže je večkrat pohodil Robija pred seboj, Jerneja je že drugič padla, ker se je obračala nazaj.", [
        P(3, "Katera gibalna sposobnost otrokom v opisanem primeru še dela težave? Opišite še dve značilnosti razvoja velikih gibov (grobe motorike) v predšolskem obdobju.",
          "ravnotežje (ustavljanje, hoja v enakem tempu); dve od: štiriletnik dobro lovi in meče žogo; pri petih letih uskladi hojo in tek z metanjem; samostojna hoja med 9. in 13. mesecem; do 2. leta usklajeno teče …", "Sposobnost 1 točka, dve značilnosti 2 točki."),
        P(2, "Navedite štiri pravila, ki omogočajo varen sprehod po cesti brez pločnika.",
          "štiri od: odsevni jopiči za strokovne delavke in otroke; hoja po desni strani; strnjena kolona (biba); strokovna delavka spredaj in na zunanjem robu …", ""),
        P(1, "Poimenujte obliko vzgoje, ki prevladuje v vrtcu, in navedite eno njeno značilnost.", "namerna (intencionalna) vzgoja; npr. vnaprej določen načrt, cilji in naloge; poteka v vrtcih in šolah", "Za obe pravilni 1 točka."),
    ]),
]
