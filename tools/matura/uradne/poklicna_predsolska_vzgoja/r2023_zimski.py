# Vzgoja predšolskega otroka, poklicna matura, zimski rok 2023 (P233-S310-1-1). Naloge RIC, rešitve po navodilih za
# ocenjevanje P233-S310-1-3; razlage so naše.
LETO, ROK = 2023, "zimski"
DATUM = "petek, 2. februar 2024"
MINUT = 100
TOCKE = (30, 40)
RIC = {
    "pola": "https://www.ric.si/mma/P233-S310-1-1.pdf/20240407132320/?m=1712489000",
    "ocenjevanje": "https://www.ric.si/mma/P233-S310-1-3.pdf/20240407132321/?m=1712489000",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

DEL1 = [
    M(RAZ, "Katera od navedenih trditev, značilnih za zaznavni razvoj, je napačna?", ["Novorojenček najraje posluša človeški glas.", "Novorojenček prepozna mamo po vonju, če ga doji vsaj teden dni.",
                                                                                    "Novorojenček ni občutljiv za dotik ali bolečino vsaj šest tednov po rojstvu.", "Novorojenček do drugega meseca starosti slabo razlikuje med barvami."], "C",
      "Novorojenček je za dotik in bolečino občutljiv že ob rojstvu."),
    M(KUR, "V kombiniranem oddelku je po veljavnem zakonu lahko", ["najmanj sedem otrok iz prvega starostnega obdobja.", "najmanj sedem otrok iz drugega starostnega obdobja.",
                                                                  "največ sedem otrok iz prvega starostnega obdobja.", "največ sedem otrok iz drugega starostnega obdobja."], "C", "Po zakonu je v kombiniranem oddelku lahko največ sedem otrok iz prvega starostnega obdobja."),
    M(RAZ, "Pri kateri razvojni značilnosti vedenja predšolskega otroka se izraža potreba po varnosti?", ["Biološki primanjkljaj.", "Gnetljivost.", "Plastičnost.", "Duševna ranljivost."], "A",
      "Biološki primanjkljaj: otrok se rodi nebogljen in je dolgo odvisen od odraslih, zato potrebuje varnost."),
    M(RAZ, "Katera od navedenih trditev o telesnem razvoju je napačna?", ["Možgani so eden od najbolj razvitih organov ob rojstvu.", "Hrbtenica novorojenčka je v obliki loka.",
                                                                        "V prvih petih mesecih se telesna masa otrok glede na porodno podvoji.", "V drugem letu življenja srce utripa dvakrat hitreje kot v prvem, ker je okrepljeno."], "D",
      "Srce v drugem letu bije počasneje, ker je večje in močnejše."),
    M(PED, "Kako imenujemo proces moralne vzgoje, v katerem otrok prevzema znanje, poglede, čustva in moralne vrednote druge osebe?", ["Izobraževanje.", "Identiteta.", "Identifikacija.", "Ignoranca."], "C", "Identifikacija je proces, v katerem otrok prevzame poglede in vrednote druge osebe kot svoje."),
    M(RAZ, "Kako imenujemo obdobja, ki so najprimernejša za učenje in v katerih otrok pokaže največ sposobnosti, da se določeno stvar nauči?", ["Krizna.", "Kritična.", "Konstruktivna.", "Konstantna."], "B", "Kritična (občutljiva) obdobja so najugodnejša za učenje določenih spretnosti."),
    M(ZDR, "Pred oživljanjem", ["preverimo le prisotnost dihalnih znakov in hitro začnemo z masažo.", "poškodovanca namestimo v bočni položaj.", "se psihično pripravimo.", "preverimo odzivnost, sprostimo dihalno pot in preverimo dihanje."], "D", "Pred oživljanjem preverimo odzivnost, sprostimo dihalno pot (zvrnemo glavo, dvignemo brado) in preverimo dihanje, največ 10 sekund."),
    M(PED, "Kako imenujemo vrsto izobraževanja, pri kateri pridobimo javno veljavno listino?", ["Neformalno izobraževanje.", "Informalno izobraževanje.", "Formalno izobraževanje.", "Formativno izobraževanje."], "C", "Formalno izobraževanje poteka po javno veljavnem programu in se konča z javno veljavno listino."),
    M(KUR, "V poglavjih »področja dejavnosti« v Kurikulu za vrtce se vloga odraslega neposredno nanaša na", ["starše otrok in vzgojitelja.", "svetovalnega delavca in vzgojitelja.", "pedagoškega vodjo in vzgojitelja.", "pomočnika vzgojitelja in vzgojitelja."], "D", "Vloga odraslega se v Kurikulu neposredno nanaša na strokovna delavca v oddelku, vzgojitelja in pomočnika vzgojitelja."),
    K(PED, 7, "DA ali NE? (1) Popustljiv vzgojni stil je usmerjen v razvoj otrokovih osebnostnih potencialov. (2) Na predkonvencionalni stopnji moralnega presojanja se nam zdi, da se moralno vedemo, če se izognemo kazni ali dosežemo nagrado. "
      "(3) Starši pri izbiri vrtca niso vezani na občino stalnega ali začasnega prebivališča. (4) Sposobnost razlikovanja med okusi je dobro razvita šele okoli drugega leta starosti. (5) Za sekundarno socializacijo je značilna kriza identitete. "
      "(6) V igralnici mora biti vedno zagotovljen tudi kotiček, kamor se lahko otrok za določen čas umakne. (7) V vrtec lahko sprejmemo otroka z vnetimi očmi.",
      "(1) NE, (2) DA, (3) DA, (4) NE, (5) NE ali DA, (6) DA, (7) NE",
      "(1) To velja za avtoritativni stil. (4) Razlikovanje okusov je prirojeno. (5) RIC priznava oba odgovora. (7) Vnetje oči (konjunktivitis) je nalezljivo."),
    K(RAZ, 2, "Z izrazom proindividualno vedenje označujemo vedenje, s katerim si posameznik prizadeva ______. Ena od takšnih oblik vedenja je tudi ______.", "pridobiti korist zase; tekmovalnost (agresivnost, rivalstvo, asertivnost)", ""),
    K(ZDR, 2, "Tla v umivalnici morajo biti ______ in ______, ker lahko drugače prihaja do ______.", "nedrseča, suha (čista); nesreč (poškodb)", "Za tri 2 točki, za dve 1 točka."),
    K(RAZ, 2, "Socialni govor pomeni, da so otroci sposobni ______. Razvija se že od ______.", "govor prilagajati poslušalcu; drugega leta naprej", ""),
    K(PED, 1, "Komunikacijo, pri kateri je v ospredju govorjeni jezik, imenujemo ______ komunikacija.", "verbalna (besedna)", ""),
    K(KUR, 2, "Vrtci lahko glede na trajanje in organizacijo ponudijo naslednje programe: ______, ______, ______ in ______.", "dnevni, poldnevni, krajši program in vzgojno-varstvena družina", ""),
    K(KUR, 1, "Navedite dve temeljni nalogi vrtca.", "dve od: pomoč staršem pri celoviti skrbi za otroke; izboljšanje kakovosti življenja družin in otrok; pogoji za razvoj otrokovih telesnih, duševnih in socialnih sposobnosti …", ""),
    K(RAZ, 1, "Navedite eno od značilnosti falične stopnje psihoseksualnega razvoja po Freudu.", "ena od: traja od 3. do 6. leta; otroci raziskujejo razlike med spoloma; libido se usmeri v genitalije; ojdipov (elektrin) kompleks", ""),
    K(ZDR, 2, "Naštejte štiri ukrepe vzgojiteljice, ko dobi obvestilo o pojavu uši v oddelku.", "štiri od: zamenja posteljnino; umakne frizerski kotiček; prilagodi dejavnosti; pozornost na praskanje; odstrani mehke igrače …", ""),
    K(RAZ, 1, "Opišite eno od zakonitosti razvoja človeka.",
      "ena od: na razvoj vplivajo notranji (dednost) in zunanji dejavniki (okolje); razvoj poteka od splošnih k posebnim odzivom; tempo razvoja se pri posamezniku težko spreminja …", ""),
]

DEL2 = [
    S("Potepuški pes na sprehodu", [ZDR, RAZ], "Na sprehodu se otroci srečajo s prijaznim potepuškim psom.", [
        P(2, "Navedite in utemeljite dve navodili, s katerima vzgojiteljica poskrbi za večjo varnost.",
          "dve od: ne kričite (ne vznemirimo psa); ne delajte hitrih gibov (ne prestrašimo ga); ne božajte psa (ne vemo, kako se bo odzval); ne tecite (pes vas lahko lovi) …", ""),
        P(3, "Pojasnite, kako se otroci lahko naučijo bati določenih stvari, in navedite tri pogoste strahove v predšolskem obdobju.",
          "Zaradi slabe izkušnje (ugriznil ga je pes) ali s posnemanjem odziva staršev (mama se boji psov). Tri od: tema, glasni zvoki, gospodinjski aparati, domišljijska bitja, strah biti sam …",
          "Pojasnilo in trije strahovi 3 točke; pojasnilo z enim ali dvema ALI le trije strahovi 2 točki; sicer 1 točka."),
    ]),
    S("Sadna malica na igrišču", [ZDR], "Vzgojiteljica se odloči, da bodo sadno malico pojedli kar na igrišču.", [
        P(2, "Navedite in utemeljite dva ukrepa, s katerima bo vzgojiteljica poskrbela za ustrezno higieno pri malici.",
          "dva od: umivanje rok tik pred malico (umazanija ne pride v usta); otroci sedijo pri miru (ne zaletavajo se); malico pripravi vnaprej, da jo otroci laže pojedo", ""),
        P(2, "Navedite še štiri naloge/vloge vzgojiteljice pri prehranjevanju.",
          "štiri od: dovolj časa in prijetno vzdušje; navaja na primerno vedenje; spodbuja samostojnost in sodelovanje pri pospravljanju; spodbuja samostojno hranjenje in pokušanje; je vzoren zgled …", ""),
    ]),
    S("Pobiranje smeti v gozdu", [PED, ZDR, RAZ], "Skupina petletnikov želi z vzgojiteljico v bližnjem gozdu pobrati smeti. Vzgojiteljica razdeli otroke v več ekip z različnimi nalogami.", [
        P(3, "Poimenujte učno obliko, ki jo je izbrala vzgojiteljica, in pojasnite dve značilnosti te učne oblike.",
          "skupinska oblika; dve od: vnaprej razdeljene skupine; vnaprej pripravljene naloge za vsako skupino; različne naloge; usklajevanje dela skupin; spremljanje vsake skupine in pregled nad vsemi …", "Poimenovanje 1, značilnosti 2 točki."),
        P(1, "Navedite in utemeljite enega izmed ukrepov, da pobiranje smeti ne bo predstavljalo nevarnosti.",
          "ena od: vzgojiteljica gozd vnaprej pregleda, da ni nevarnih odpadkov; uporaba rokavic; navodila za ravnanje s smetmi (samo v vrečo) …", ""),
        P(1, "Z vidika razvoja mišljenja pojasnite, zakaj imajo ti otroci še težave z razvrščanjem smeti v različne smetnjake.",
          "Petletniki so na predoperativni stopnji: še ne razvrščajo po več kriterijih hkrati, razvrščajo po zunanji podobnosti.", ""),
    ]),
    S("Uvajanje enoletne Petre", [RAZ, PED], "Starši so se odločili, da enoletno Petro vpišejo v vrtec. Uvajali jo bodo postopno, saj je to njen prvi stik z drugimi otroki.", [
        P(2, "Pojasnite tri prilagoditvene težave, ki se lahko pokažejo pri otroku, ki se uvaja v vrtec.",
          "tri od: ob ločitvi joče in se oklepa staršev; je nemiren, razdražljiv; teže zaspi in slabše je; pogosteje zboli; odklanja starše, ker je jezen nanje …", "Za tri 2 točki, za dve 1 točka."),
        P(2, "Na kateri stopnji navezanosti pričakujemo, da bodo otroci, ki se takoj po koncu porodniškega dopusta uvajajo v vrtec? Stopnjo poimenujte in opišite eno od značilnosti te stopnje.",
          "jasna (specifična) navezanost; ena od: traja od 8. meseca do 1,5–2 let; separacijska anksioznost; strah pred tujci; močna navezanost na eno osebo; otrok vzdržuje bližino z mamo …", "Vsak del 1 točka."),
        P(2, "Zapišite dve priporočili, kako naj v družini poteka ustrezna priprava otroka na vrtec.",
          "dve od: z otrokom vnaprej obiščejo vrtec; gredo na vrtčevsko igrišče; doma pripovedujejo, da je vrtec prijeten kraj; otroka navajajo na druge ljudi (babica, dedek); razložijo, zakaj gre v vrtec in da pridejo ponj …", ""),
    ]),
    S("Tadejev modri avtomobilček", [RAZ, IGR], "Štiriletni Tadej sprašuje vzgojiteljico, kje je njegov avtomobilček. Ona mu večkrat pove, da ga ni videla. Tadej vztraja: »Veš, zanesljivo veš, ti vse veš!«", [
        P(3, "Kako imenujemo značilnost mišljenja, ki Tadeju preprečuje, da bi razumel, da misli vzgojiteljice niso enake njegovim? Poimenujte obdobje razvoja mišljenja po Piagetu, v katerem je Tadej, in opišite še eno značilnost mišljenja tega obdobja.",
          "egocentrizem; predoperativno obdobje; npr. animizem (neživemu pripisuje lastnosti živega) ali artificializem (naravne pojave je naredil človek) …", "Vsak del 1 točka."),
        P(1, "Kako vzgojiteljica ustrezno ravna, ko otrok prinese v vrtec domačo igračo?", "Igračo pregleda, preden dovoli igro z njo; ne dovoli je, če je tak dogovor ali ni prepričana, da je ustrezna.", ""),
    ]),
    S("Spor pri teku", [RAZ, PED], "Arja in Zoja se v telovadnici igrata tekmovanje v teku. Arja šteje: »Ena, štiri, petnajst, zdaj!« Zoja jo obtoži, da ne šteje pravilno, in se spreta.", [
        P(2, "Opišite dve značilnosti razvoja velikih gibov (grobe motorike) v predšolskem obdobju.",
          "dve od: štiriletnik dobro lovi in meče žogo; pri petih letih uskladi hojo in tek z metanjem; samostojna hoja med 9. in 13. mesecem; do 2. leta usklajeno teče …", ""),
        P(3, "Navedite šest korakov za reševanje zgoraj opisanega konflikta.",
          "poimenujemo problem; vsi dajo predloge; tehtamo predloge; izberemo skupno rešitev; izvedemo dogovor; preverimo učinkovitost", "Za šest 3 točke, za pet ali štiri 2, za tri 1."),
    ]),
    S("Starši proti kombiniranemu oddelku", [KUR, PED, RAZ], "V kombiniranem oddelku starši otrok iz drugega starostnega obdobja zahtevajo sestanek, ker se jim zdi, da njihovi otroci zaradi mlajših slabše napredujejo.", [
        P(3, "Utemeljite tri prednosti vzgojno-izobraževalnega dela v kombiniranem oddelku v vrtcu.",
          "tri od: starejši se učijo obzirnosti in skrbi za mlajše; starejši organizirajo igro in povabijo mlajše; starejši več zmorejo, kar krepi samozavest; mlajši se učijo od starejših; starejši s poučevanjem poglabljajo znanje in govor; "
          "komunikacija s starejšimi spodbuja jezikovni razvoj mlajših …", "Vsaka utemeljena 1 točka; tri brez utemeljitve 1 točka."),
        P(2, "Utemeljite, katera oblika formalnega sodelovanja bi bila najustreznejša.",
          "roditeljski sestanek: problem cele skupine rešujemo z vsemi starši, ne izpostavljamo posameznikov; strokovno utemeljimo delovanje kombinirane skupine, prednosti in ovire", "Vsak del 1 točka."),
        P(1, "S pomočjo znanja o vplivu vrstnikov na razvoj govora in mišljenja pripravite razlago za starše o prednostih kombiniranih oddelkov.",
          "ena od: mlajši se s posnemanjem učijo sprejemljivih vzorcev; starejši razvijajo empatijo; starejši razvijajo socialni govor, ker sporočilo prilagajajo mlajšemu poslušalcu …", ""),
    ]),
    S("Vegetarijanka Ana", [KUR, PED, ZDR], "Anini starši so povedali, da je vegetarijanka. Med kosilom vzgojiteljica opazi, da Ana drugim otrokom jemlje meso s krožnika in ga z veseljem poje.", [
        P(2, "Zapišite tri načela uresničevanja ciljev Kurikula za vrtce, ki jih mora vzgojiteljica upoštevati v opisanem primeru.",
          "tri od: sodelovanje s starši; omogočanje izbire in drugačnosti; enake možnosti in upoštevanje različnosti; multikulturalizem; spoštovanje zasebnosti in intimnosti; vertikalna povezanost …", "Za tri 2 točki, za dve 1 točka."),
        P(1, "Navedite tri najpomembnejše pravice staršev otrok v vrtcu.",
          "tri od: postopno uvajanje; obvestilo o programih; sprotna izmenjava informacij; poglobljen pogovor o otroku; sodelovanje pri načrtovanju; po dogovoru sodelovanje pri vzgojnem delu; seznanjanje s pravicami …", ""),
        P(2, "Z dvema utemeljitvama razložite pomen beljakovin v prehrani.", "dve od: potrebne so za rast in razvoj mišic; vir encimov; vir hormonov …", ""),
    ]),
]
