# Vzgoja predšolskega otroka, poklicna matura, spomladanski rok 2026 (P261-S310-1-1). Naloge RIC, rešitve po navodilih za
# ocenjevanje P261-S310-1-2; razlage so naše.
LETO, ROK = 2026, "spomladanski"
DATUM = "torek, 9. junij 2026"
MINUT = 100
TOCKE = (30, 40)
RIC = {
    "pola": "https://www.ric.si/mma/P261-S310-1-1.pdf/2026100610192165/?m=1791274761",
    "ocenjevanje": "https://www.ric.si/mma/P261-S310-1-2.pdf/2026100609050014/?m=1791270300",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

DEL1 = [
    M(PED, "S katero obliko vzgojnega ukrepanja iščemo alternativno rešitev spora?", ["Z restitucijo.", "Z mediacijo.", "Z nagrado.", "S spodbujanjem."], "B",
      "Pri mediaciji tretja, nevtralna oseba pomaga stranema v sporu, da sami najdeta rešitev. Restitucija pomeni popravo škode."),
    M(KUR, "Katero načelo uresničevanja ciljev Kurikula za vrtce upošteva povezovanje različnih področij dejavnosti v vrtcu?",
      ["Načelo vertikalne povezanosti.", "Načelo spoštovanja zasebnosti in intimnosti.", "Načelo sodelovanja z okoljem.", "Načelo horizontalne povezanosti."], "D",
      "Horizontalna povezanost = povezovanje področij (gibanje, jezik, umetnost …) med seboj; vertikalna = povezanost vrtca z družino in šolo."),
    M(RAZ, "Katero vrsto agresivnosti ponazarja izjava: »Odrinila sem jo, ker sem jaz hotela zmagati!«?", ["Sovražno.", "Instrumentalno.", "Reaktivno.", "Efektivno."], "B",
      "Instrumentalna agresivnost je sredstvo za dosego cilja (zmaga, igrača), sovražna pa ima namen prizadeti drugega."),
    M(PED, "Kako imenujemo komunikacijo, pri kateri je v ospredju govorjena beseda?", ["Pisna komunikacija.", "Neverbalna ali nebesedna komunikacija.", "Verbalna ali besedna komunikacija.", "Neverjetna komunikacija."], "C", "Verbalna (besedna) komunikacija poteka z jezikom; pisna je le ena od njenih oblik."),
    M(ZDR, "Da bi čim bolj preprečili širjenje uši med spanjem, ležalnike namestimo tako, da", ["so glave otrok čim bolj razmaknjene.", "so noge otrok čim bolj razmaknjene.",
                                                                                            "se vzgojitelj čim laže sprehaja.", "se otroci ne morejo pogovarjati."], "A",
      "Uši se prenašajo z neposrednim stikom las, zato ležalnike postavimo tako, da so glave narazen (npr. glava ob nogah sosednjega otroka)."),
    M(RAZ, "Teratogeni dejavniki imajo v predrojstvenem obdobju največji vpliv na razvoj otroka v", ["fetalnem obdobju.", "embrionalnem obdobju.", "v obdobju po 42. tednu nosečnosti.", "germinalnem obdobju."], "B",
      "V embrionalnem obdobju (približno 3.–8. teden) se oblikujejo organi, zato so takrat okvare (alkohol, zdravila, virusi) najhujše."),
    M(PED, "Kako imenujemo didaktično načelo, ki poudarja vlogo in pomen čutnega zaznavanja?", ["Načelo zaznavanja.", "Načelo nazornosti.", "Načelo čutenja.", "Načelo individualizacije."], "B",
      "Načelo nazornosti: otrok se uči z neposrednim zaznavanjem (videti, prijeti, slišati) predmetov in pojavov."),
    M(PED, "Kako imenujemo posplošene in vnaprej postavljene sodbe o drugih?", ["Spoznanja.", "Spretnosti.", "Stereotipi.", "Socializacija."], "C", "Stereotipi so posplošene, vnaprej oblikovane sodbe o drugih."),
    M(KUR, "Program predšolske vzgoje, ki traja 4–6 ur, je", ["dnevni program.", "poldnevni program.", "krajši program.", "vzgojnovarstvena družina."], "B",
      "Dnevni program traja 6–9 ur, poldnevni 4–6 ur, krajši program 240–720 ur na leto."),
    K(KUR, 7, "DA ali NE? (1) Stari starši imajo pravico sodelovati pri načrtovanju življenja in dela v vrtcu in oddelku. (2) Sposobnost ugotavljanja, od kod izvira zvok, lahko opazimo že pri novorojenčkih. "
      "(3) Kurikulum za vrtce je nacionalni dokument, ki velja v vseh slovenskih vrtcih. (4) Otroku s celiakijo lahko ponudimo pšenični kruh. (5) Progresivne razvojne spremembe pomenijo napredovanje v razvoju. "
      "(6) V homogenem oddelku prvega starostnega obdobja je lahko največ 12 otrok. (7) Obrazložitev je metoda vzgojno-izobraževalnega dela, ki vključuje utemeljevanje in dokazovanje različnih primerov.",
      "(1) NE, (2) DA, (3) NE, (4) NE, (5) DA, (6) NE, (7) DA",
      "(1) Pravico imajo starši. (3) Kurikulum je nacionalni dokument za javne vrtce; zasebni vrtci imajo lahko svoj program (npr. Montessori, Waldorf). (4) Pšenica vsebuje gluten. "
      "(6) Po navodilih RIC NE: normativ dopušča povečanje oddelka (fleksibilni normativ, do dva otroka več)."),
    K(RAZ, 2, "Brunerjeva teorija razvoja mišljenja loči tri oblike notranjih predstav: enaktivna, ______ in ______.", "ikonična (slikovna) in simbolična",
      "Enaktivna = predstava z dejanjem, ikonična = s sliko, simbolična = z jezikom in simboli."),
    K(ZDR, 2, "Večino mikroorganizmov uničimo s postopkom ______. Če bi želeli uničiti čisto vse mikroorganizme, bi uporabili postopek ______.", "dezinfekcija (razkuževanje); sterilizacija",
      "Sterilizacija uniči vse mikroorganizme, tudi spore; dezinfekcija le večino povzročiteljev bolezni."),
    K(IGR, 1, "Prevladujoča didaktična metoda dela v vrtcu je ______.", "igra", ""),
    K(RAZ, 2, "Predjezikovni govor se začne s ______. Dojenčki pogosto izgovarjajo samoglasnike, kar imenujemo ______.", "primarnim krikom (prvim jokom); vokalizacija",
      "Za vokalizacijo (samoglasniki) pride bebljanje (zlogi, npr. ba-ba)."),
    K(PED, 2, "Otrokove pravice, ki jih delimo v tri skupine: ______, ______ in ______, so zapisane v ______.",
      "skrbstvo (preživetje, razvoj), varstvo (zaščita), udeležba (participacija); Konvenciji o otrokovih pravicah", "Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka."),
    K(PED, 1, "Pojasnite protislovnost socializacije.",
      "ena od: otroka po eni strani utesnjujemo v določeno kulturo in ga omejujemo, po drugi strani je to nujno za razvoj njegovih dispozicij; socializacija nas oblikuje v družbena bitja, hkrati pa nas norme omejujejo kot posameznike; "
      "posameznik je v precepu med različnimi sistemi vrednot (družina, vrstniki, šola).", ""),
    K(RAZ, 1, "Opišite enega od vzrokov za pojav trme.",
      "ena od: z naraščanjem samostojnosti otrok trči ob omejitve, kar povzroči frustracijo; frustracije še ne zna sam rešiti (ni konstruktivnih strategij); malček še nima razvitega govora, da bi povedal, kaj želi; frustracijski prag je nizek.", ""),
    K(ZDR, 2, "Navedite štiri značilnosti opreme v igralnici, ki zagotovi večjo varnost otrok.",
      "štiri od: ustrezna velikost miz in stolov, zaobljeni robovi miz, zaščita proti priščipnjenju pri vratih, odpiranje oken nad višino otrok, pritrjene visoke omare …", "Za štiri 2 točki, za tri ali dve 1 točka."),
    K(RAZ, 1, "Napišite primer altruističnega vedenja.",
      "npr. otrok drugemu odstopi svojo igračo, da se ta pomiri; pomaga pospraviti igrače; prijatelju pomaga pri nalogi …", "Altruizem je pomoč drugemu brez pričakovanja koristi zase."),
]

DEL2 = [
    S("Čistilna akcija na dan Zemlje", [ZDR, KUR], "Na dan Zemlje so se v vrtcu odločili, da bodo sodelovali pri čistilni akciji, ki se izvaja v njihovem mestu.", [
        P(2, "Zapišite štiri navodila za otroke, da bo čistilna akcija varna.",
          "štiri od: uporabljamo rokavice; smeti odlagamo v vreče; ne igramo se s smetmi; razbito steklo pustimo pri miru in pokličemo vzgojiteljico; pazimo, kako in kje hodimo; ne prerivamo se …", "Za štiri 2 točki, za tri ali dve 1 točka."),
        P(2, "Zapišite in utemeljite, katero načelo uresničevanja ciljev Kurikula za vrtce so udejanjili s to odločitvijo.",
          "Načelo sodelovanja z okoljem (dejavnost v najbližji okolici, prispevek k urejenosti mesta) ali načelo trajnostnega razvoja (odgovorno ravnanje do naravnega in kulturnega okolja).", "Poimenovanje 1 točka, utemeljitev 1 točka."),
    ]),
    S("Deklica z alergijo na kravje mleko", [ZDR, KUR], "V skupino je prišla nova deklica. Starši so vzgojiteljico seznanili, da ima alergijo na kravje mleko.", [
        P(2, "Predstavite štiri navodila za ustrezno ravnanje vzgojiteljice pri prehranjevanju.",
          "štiri od: deklice ne izpostavljamo; pozorni smo na hrano, ki jo prinesejo za skupino; preverimo, da je dobila ustrezno dieto; dietna hrana se ne stika z ostalo hrano; pri starših preverimo simptome ob stiku z mlekom; "
          "pazimo, da ne poskuša hrane, ki ni njej namenjena …", "Za štiri 2 točki, za tri ali dve 1 točka."),
        P(2, "Navedite pet pravic staršev, ki jih poudarja načelo sodelovanja s starši.",
          "pet od: postopno uvajanje otroka v vrtec; obvestilo o ponudbi programov; sprotna izmenjava informacij; poglobljen razgovor o otroku z vzgojiteljico in svetovalno službo; sodelovanje pri načrtovanju življenja in dela v oddelku; "
          "po dogovoru dejavno sodelovanje pri vzgojnem delu; seznanjanje s pravicami in odgovornostmi; dostopna publikacija o vrtcu; obveščanje o dejavnostih (oglasna deska) …", "Za pet 2 točki, za štiri ali tri 1 točka."),
    ]),
    S("Zimski sprehod s štiriletniki", [RAZ, KUR], "Vzgojiteljica v skupini štiriletnikov načrtuje zimski sprehod v okolici vrtca.", [
        P(3, "Mlajši otroci bodo pogosteje izgubili ravnotežje pri igri na snegu. Pri kateri starosti pričakujemo, da se izpopolni ravnotežje pri otroku? Opišite še dva mejnika v razvoju velikih gibov pri predšolskih otrocih.",
          "okoli štirih let (4–5 let); dva od: samostojna hoja med 9. in 13. mesecem; do konca 2. leta večina usklajeno teče; pravi tek okoli 4. leta; okoli 6. leta je gibanje podobno odraslemu …", "Starost 1 točka, vsak mejnik 1 točka."),
        P(3, "Navedite pet področij dejavnosti iz Kurikula za vrtce in za vsako področje določite primerno dejavnost za zimski sprehod.",
          "pet od: gibanje (hoja in tek po različni površini, premagovanje ovir); jezik (poimenovanje predmetov, oblačil, snega); umetnost (posnemanje zvokov narave, fotografiranje); narava (opazovanje vremena, stopinj, žive in nežive narave); "
          "družba (upoštevanje pravil, opravila pozimi); matematika (oblike, orientacija v prostoru) …", "Pet področij z dejavnostmi 3 točke, štiri ali tri 2 točki, dve ALI pet brez dejavnosti 1 točka."),
    ]),
    S("Samopodoba in samostojnost", [RAZ], "Vzgojiteljica Miho pohvali, ker je samostojno rešil nalogo v vadnici za predšolske otroke. Andrej pripomni: »Saj je čisto lahka naloga, skoraj nič ni sam naredil!«", [
        P(1, "V primeru je opisan eden od znakov negativne samopodobe. Opišite še enega od znakov negativne samopodobe.",
          "ena od: otrok se neprimerno vede in išče potrditev, da ga okolje ne ceni; nasvete sprejema kot kritiko; ne trudi se, ker misli, da ni dovolj dober; nadrejenost si povečuje s poniževanjem drugih …", ""),
        P(2, "Z dvema razlogoma pojasnite, zakaj je pomembno, kakšno samopodobo razvijajo otroci.",
          "dva od: ustrezna samopodoba varuje pri premagovanju težav; olajša reševanje konfliktov; negativna samopodoba olajša pritisk vrstnikov v negativno vedenje; negativna samopodoba preprečuje preizkušanje novih stvari …", ""),
        P(2, "S tremi primeri pojasnite, zakaj je za otroka pomemben razvoj samostojnosti.",
          "tri od: potreba po uveljavljanju; samostojnost pri odločanju; skrb za samega sebe; uveljavitev drugačnih rešitev od rešitev odraslih; pozitivna samopodoba …", "Za tri 2 točki, za dve 1 točka."),
    ]),
    S("Ustvarjanje s plastelinom", [KUR, IGR], "V skupini petletnikov s plastelinom ustvarjajo najljubšo žival.", [
        P(3, "Navedite tri možnosti, kako vzgojiteljica lahko uresničuje pravico otroka do udeležbe pri vodenih dejavnostih.",
          "tri od: upošteva otrokove pobude in ideje, ga posluša; spodbuja samostojnost pri reševanju problemov; spodbuja iskanje in izražanje lastnih idej in rešitev; otrok pripoveduje, kar želi; odgovarja na njegova vprašanja …", ""),
        P(2, "Predstavite štiri ustrezne ukrepe vzgojiteljice za ustrezno izvedbo dejavnosti.",
          "štiri od: preveri kakovost plastelina; zavaruje mize; zaščitna oblačila; ustrezna navodila za delo; pozornost ves čas dejavnosti; čiščenje prostora po dejavnosti; umivanje rok …", "Za štiri 2 točki, za tri ali dve 1 točka."),
    ]),
    S("Izbira igrač in knjig", [RAZ, IGR], "V novem šolskem letu v vrtcu načrtujejo nakup novih igrač in knjig. Ravnateljica je vzgojiteljicam poslala katalog, v katerem lahko izberejo primerne igrače in knjige za svojo skupino.", [
        P(2, "Napišite in utemeljite dve priporočili za izbiro igrač in knjig, pri katerih vzgojiteljice upoštevajo značilnosti razvoja pozornosti pri otrocih.",
          "dve od: pozornost je še nesistematična, zato manj zapletene igrače; otrok spoznava z več čutili, zato dovolj velike igrače (da jih ne pogoltne); kartonke za 1. starostno obdobje s preprostim ozadjem in velikimi obrobljenimi figurami; "
          "pozornost je kratka, zato preproste slikanice s krajšo vsebino …", ""),
        P(2, "Opišite dve aktivnosti, ki bi ju lahko izvajali za spodbujanje razvoja drobnih gibov.",
          "dve od: nizanje ogrlic iz makaronov ali perlic; zavezovanje vezalk in pentlje; preoblačenje dojenčkov in zapenjanje; figurice iz plastelina; ladjice iz papirja …", ""),
        P(2, "Navedite štiri argumente, zakaj je igra pomembna za predšolskega otroka.",
          "štiri od: otrokova aktivnost je pri igri večja kot pri drugih oblikah učenja; igra je osnovna dejavnost učenja; pri igri je ustvarjalen; pridobiva nova znanja in utrjuje stara; naučeno si laže in hitreje zapomni …", "Za štiri 2 točki, za tri ali dve 1 točka."),
    ]),
    S("Prepir zaradi punčke iz cunj", [PED, RAZ], "V skupini petletnih otrok se pogovarjajo, kje so bili na počitnicah. Špela pokaže punčko iz cunj, ki sta jo sešili z babico. Miha jo zbada zaradi punčke, zato se med njima vname prepir.", [
        P(3, "S šestimi koraki pojasnite, kako vzgojiteljica pomaga otrokoma rešiti nastali konflikt.",
          "šest od: sprejme otrokova občutja in jih poimenuje; otroka vključi v reševanje; poimenuje problem; z otrokoma išče predloge; predloge tehtajo; izberejo rešitev; izvedejo odločitev; preverijo njeno učinkovitost …",
          "Za šest 3 točke, za pet ali štiri 2 točki, za tri ali dve 1 točka."),
        P(2, "Poimenujte stopnjo moralnega razvoja po Kohlbergu, na kateri sta najverjetneje Špela in Miha. Opišite, kako bi otroka na tej stopnji lahko reševala konflikt.",
          "predkonvencionalna stopnja; npr. Špela meni, da lahko Miho udari, ker je bil nesramen (odnos daj – dam); Miha se noče opravičiti, ker mu Špela ni posodila igrače; Špela želi, da vzgojiteljica Miho kaznuje (izogibanje kazni) …",
          "Na predkonvencionalni stopnji otrok presoja po posledicah zase: kazen, nagrada, vzajemna menjava."),
    ]),
    S("Družine po svetu in osebna nega", [PED, ZDR], "V skupini šestletnih otrok vzgojiteljica predvaja dokumentarno oddajo o skrbi za otroke v afriških plemenih. Otroci spoznavajo, da obstajajo različne oblike skupnosti in družin.", [
        P(3, "Navedite in pojasnite tri značilnosti/naloge vsake družine.",
          "biološka in biosocialna (krvno sorodstvo, sorodstveni odnosi, reprodukcija); ekonomska (hrana, obleka, toplota, varnost, prostor za bivanje); socialno-psihološka in duhovna (socializacija in individualizacija otrok, prenos kulturnih vzorcev, običajev in norm)",
          "Za vsako navedbo s pojasnilom 1 točka; samo tri navedbe ALI samo pojasnila 1 točka."),
        P(2, "Tako v družini kot v vrtcu otroke navajamo na osnove osebne nege. Navedite štiri navade, ki jih privzgojimo otrokom.",
          "štiri od: umivanje rok; samostojnost pri intimni negi; brisanje nosu; higiena kihanja in kašljanja; umivanje obraza in telesa …", "Za štiri 2 točki, za tri ali dve 1 točka."),
    ]),
]
