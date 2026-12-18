# Vzgoja predšolskega otroka, poklicna matura, zimski rok 2015 (P153-S310-1-1 in 1-2, 3. februar 2016). Naloge RIC, rešitve po
# navodilih za ocenjevanje P153-S310-1-3; razlage so naše. Do leta 2019 je izpit imel dve izpitni poli. Izbire A, B, C, Č so tu A–D.
LETO, ROK = 2015, "zimski"
DATUM = "sreda, 3. februar 2016"
MINUT = (30, 60)
TOCKE = (30, 40)
RIC = {
    "pola1": "https://www.ric.si/mma/p153-s310-1-1/2016041509524024/?m=1460706719",
    "pola2": "https://www.ric.si/mma/p153-s310-1-2/2016041509524190/?m=1460706720",
    "ocenjevanje": "https://www.ric.si/mma/p153-s310-1-3/2016041509524242/?m=1460706721",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

POLA1 = [
    M(PED, "Kako imenujemo vzgojo, pri kateri odnos med učiteljem in učencem temelji na medsebojni delovni disciplini in odgovornosti?", ["Anarhična vzgoja.", "Specialna vzgoja.", "Avtoritarna vzgoja.", "Demokratična vzgoja."], "D", "Demokratična vzgoja temelji na sodelovanju, medsebojnem spoštovanju, delovni disciplini in odgovornosti obeh strani."),
    M(ZDR, "Katere hranilne snovi otrokom zagotavljajo največ energije?", ["Beljakovine.", "Ogljikovi hidrati.", "Maščobe.", "Vitamini."], "B",
      "RIC prizna B ali C: ogljikovi hidrati dajo največji delež dnevne energije, maščobe pa največ energije na gram (37 kJ/g proti 17 kJ/g)."),
    M(RAZ, "Katero izmed navedenih čustev se pri otroku pojavi najpozneje?", ["Ljubosumje.", "Jeza.", "Strah.", "Žalost."], "A", "Ljubosumje je sekundarno čustvo (samozavedanja)."),
    M(KUR, "Kako se imenuje skupina otrok, v katero so vključeni otroci od 3. do 4. leta starosti?", ["Homogena skupina.", "Heterogena skupina.", "Kombinirana skupina.", "Mešana skupina."], "A", "En letnik = homogena skupina."),
    M(PED, "Kaj je pedagogika?", ["Proces o vzgoji in izobraževanju.", "Znanost o vzgoji in izobraževanju.", "Proces učenja in izobraževanja.", "Znanost o vzgoji in izobraževanju pedagogov."], "B", "Pedagogika je znanost o vzgoji in izobraževanju; vzgoja in izobraževanje sama sta procesa, ki ju proučuje."),
    M(PED, "Kako imenujemo proces, po katerem si v družini oblikujemo stališča, čustva in moralna vrednotenja?", ["Racionalizacija.", "Mediacija.", "Substitucija.", "Identifikacija."], "D",
      "Otrok se poistoveti s starši in prevzame njihove vrednote."),
    M(PED, "Kdaj je bila v Generalni skupščini OZN sprejeta Konvencija o otrokovih pravicah?", ["Leta 1969.", "Leta 1986.", "Leta 1989.", "Leta 1990."], "C", "Sprejeta 20. novembra 1989, veljati je začela 1990."),
    M(PED, "Tridesetletni natakar se je vpisal v izobraževanje odraslih, program Predšolska vzgoja. Kako imenujemo obliko izobraževanja, ki ga obiskuje?", ["Neformalno izobraževanje.", "Formalno izobraževanje.", "Normalno izobraževanje.", "Informalno izobraževanje."], "B",
      "Program vodi do javno veljavne izobrazbe, zato je formalno."),
    M(RAZ, "V katerem obdobju predrojstvenega razvoja je zarodek najdovzetnejši za škodljive zunanje dejavnike?", ["Embrionalno obdobje.", "Obdobje ploda ali fetusa.", "Germinalno obdobje.", "Cefalokavdalno obdobje."], "A",
      "V embrionalnem obdobju se oblikujejo organi (prim. jesenski rok 2018)."),
    K(RAZ, 7, "DA ali NE? (1) Otrok intuitivno podoživlja čustva svojih staršev in pomembnih drugih. (2) Stalnost predmeta je razumevanje, da predmeti obstajajo tudi takrat, ko jih ne moremo zaznati. "
      "(3) Dezinfekcija je način shranjevanja čistil. (4) Pojem regresivne spremembe pomeni premik od bolj kompleksnih do bolj enostavnih oblik vedenja. "
      "(5) V prvem starostnem obdobju je v oddelku lahko največ 24 otrok. (6) Socializacija poteka po stopnjah in se konča ob naši osamosvojitvi. (7) Po zakonu so otroci v vrtcu lahko največ 9 ur.",
      "(1) DA, (2) DA, (3) NE, (4) DA, (5) NE, (6) NE, (7) DA",
      "(3) dezinfekcija je razkuževanje. (5) 24 je zgornja meja v drugem obdobju; v prvem 12 (do 14). (6) socializacija traja vse življenje."),
    K(ZDR, 2, "Okuženi klopi so prenašalci naslednjih dveh bolezni: ___ in ___, vendar se le proti ___ lahko ___.",
      "klopni meningoencefalitis in borelioza (lymska borelioza); proti klopnemu meningoencefalitisu se lahko cepimo", ""),
    K(RAZ, 2, "V falični fazi, ki traja med ___ in ___ letom, se začnejo otroci zavedati razlik med ___.",
      "3. in 6. letom; spoloma", "Tri pravilne 2 točki, dve 1; dopustno odstopanje za eno leto."),
    K(RAZ, 2, "Gibalni razvoj otroka se v skladu s cefalokavdalno smerjo začne na področju ___. Druga smer razvoja se imenuje ___.", "glave; proksimodistalna", ""),
    K(PED, 1, "Nenamerno vzgojo imenujemo tudi ___ vzgoja.", "funkcionalna (nenačrtovana)", ""),
    K(PED, 2, "Formalni obliki sodelovanja s starši sta: ___ in ___.", "dve od: roditeljski sestanek, pogovorne ure, svet staršev, pisna obvestila", ""),
    K(ZDR, 2, "Zakaj tisa ni primerna rastlina za nasaditev v okolici vrtca? S katero drugo primerno rastlino jo lahko nadomestimo?",
      "Tisa je strupena. Nadomestimo jo npr. s smreko, borom ali javorjem.", "Strupeni so iglice in semena; rdeči plašč okrog semena privablja otroke."),
    K(PED, 1, "Navedite štiri dejavnike, ki družini zmanjšujejo vzgojno moč.",
      "Štiri od: nekakovosten skupni čas; prezasedenost in odsotnost staršev; pomanjkanje ljubezni; neustrezna komunikacija; neustrezne vloge; represivni ali anarhični slog; prenizka ali previsoka pričakovanja; "
      "nedosledna ali neenotna vzgoja; pretirana zaščitniškost; razvajenost; privilegiji; različna vzgoja deklic in dečkov; kulturni in finančni položaj.", "Štirje ali trije 1 točka."),
    K(RAZ, 1, "Kaj pomeni pojem empatija?", "Sposobnost razumevanja čustev in misli drugih, vživljanje v drugega.", ""),
    K(PED, 1, "Zakaj se vodi izbirni portfolio?",
      "Za spremljanje individualnega napredka otroka; na podlagi ugotovitev načrtujemo delo za vsakega posameznika.", ""),
]

POLA2 = [
    S("Nikolina in igrače", [RAZ, PED], "V skupini 1–3 let so pogosti konflikti zaradi igrač. Če Nikolina ne dobi igrače drugega otroka, ga ugrizne, cepeta z nogami ali se vrže na tla.", [
        P(1, "Poimenujte razvojno značilnost vedenja predšolskega otroka, na katero se nanaša opis.", "Egocentričnost ali biološki primanjkljaj.", ""),
        P(1, "Zapišite, kako imenujemo Nikolinino vedenje, ki je pojav te razvojne značilnosti.", "Trma.", ""),
        P(2, "Opišite dva načina ustreznega ravnanja vzgojiteljice, da bi zmanjšala možnost za pojav takih situacij.",
          "Dva od: je vztrajna, dosledna in potrpežljiva; ne spreminja pravil le zato, da otrok neha; organizira spodbudno in toplo okolje; s pravljicami in pesmicami navaja na ustrezno ravnanje; ko se vedenje izboljša, pohvali.", ""),
    ]),
    S("Gregor ne je", [PED], "Triletni do šestletni Gregor običajno poje malo. Vzgojiteljica ga sili, da poje vse, in mu v jezi reče, da mu bo pri počitku vzela najljubšo igračo.", [
        P(1, "Navedite vzgojno sredstvo, ki ga uporablja vzgojiteljica.", "Grožnja s kaznijo.", ""),
        P(3, "V treh ugotovitvah opišite, kako lahko uporaba tega vzgojnega sredstva vpliva na razvoj otroka.",
          "Tri od: vceplja strah in hromi energijo za pozitivne spremembe; vzbuja jezo, trmo, odpor in kljubovanje; otrok se počuti ponižanega in manjvrednega; zasovraži vrtec, vzgojiteljico, hrano ali počitek.", ""),
        P(2, "Zapišite eno ustrezno metodo socialnega učenja in eno ustrezno vzgojno sredstvo, ki bi ju lahko uporabila vzgojiteljica v opisanem primeru.",
          "Metoda: spodbujanje ali seznanjanje in prepričevanje. Sredstvo: pohvala, nagrada, priznanje ali pogovor, razlaga, zgodbica, dogovor.", ""),
    ]),
    S("Etika raziskovanja", [RAZ], "Za psihološko raziskovanje veljajo stroga etična načela.", [
        P(3, "Navedite in opišite primer eksperimenta, v katerem bodo sodelovali otroci ali mladostniki in ki je etično nesprejemljiv. Pojasnite, zakaj je eksperiment neetičen.",
          "Npr. Mali Albert: dečka so s pogojevanjem naučili strahu pred živalmi z dlako. Neetičen je, ker so mladoletnemu otroku povzročili duševno škodo (stres, čustveni pretres, trajne posledice).",
          "Primer s pojasnilom 3 točke, z nepopolnim pojasnilom 2, brez 1."),
        P(2, "Utemeljite dve posebni določili etičnega kodeksa, na kateri moramo biti pozorni, če so v raziskavo vključene mladoletne osebe.",
          "Dve od: soglasje staršev ali skrbnikov; upoštevanje otrokove pripravljenosti; razumljiva razlaga poteka; prekinitev raziskave ob otrokovem neugodju.", ""),
    ]),
    S("Tina in akvarij", [RAZ, PED], "Vzgojiteljica je obljubila obisk akvarija pred počitnicami, čez dva meseca. Štiriletna Tina vsak dan sprašuje, ali gredo jutri. Vzgojiteljica ji naveličano zabrusi, naj si že zapomni.", [
        P(1, "Pojasnite pogostost Tininih vprašanj.",
          "Štiriletniki ne ločijo dogodkov čez nekaj dni od tistih čez nekaj mesecev; pojem daljših časovnih intervalov še ni razvit.", ""),
        P(3, "Opišite razvoj otrokovega razumevanja časa v predšolskem obdobju.",
          "Tri od: pojem časa oblikujejo glede na zaporedje in trajanje dogodkov; krajše intervale razumejo prej kot daljše; dele dneva prej kot dneve v tednu; včeraj prej kot jutri.", ""),
        P(3, "Presodite tri odzive vzgojiteljice na Tinina vprašanja. Vsako svojo presojo pojasnite.",
          "Tri od: odziv je neustrezen, ker bi morala poznati otrokovo razumevanje časa; otrok je zmeden in ne ve, kaj je naredil narobe; biti bi morala potrpežljiva; predvideti bi morala, da je dva meseca za otroka predaleč.", ""),
    ]),
    S("Urejanje igralnice", [KUR], "Z otroki v vrtcu urejate igralnico.", [
        P(2, "Opišite dve možnosti, kako lahko pri tem upoštevamo načelo omogočanja izbire in drugačnosti.",
          "Dve od: ponudba različnih igrač in sredstev, pregledno urejenih in dosegljivih otrokom; tematski kotički (knjižni, simbolna igra, gradniki) in kotiček za umik.", ""),
        P(2, "Opišite dve možnosti, kako lahko pri tem upoštevamo načelo aktivnega učenja.",
          "Panoji in police, kamor otroci sami namestijo izdelke; plakati z načrtom in potekom projekta z vidno vlogo otrok (fotografije, zapisi njihovih idej in vprašanj).", ""),
    ]),
    S("Kombinirani oddelki", [KUR], "", [
        P(6, "Naštejte in utemeljite tri prednosti vzgojno-izobraževalnega dela v kombiniranih oddelkih v vrtcu.",
          "Prednosti (tri od): priložnosti za medvrstniško sodelovanje; spodbudno okolje za socialno-čustveni, spoznavni in govorni razvoj; starejši se učijo obzirnosti in skrbi za mlajše; starejši organizirajo igro; "
          "starejšim se dvigne samozavest; mlajši se učijo od starejših. Utemeljitve (tri od): starejši, ko znanje ubesedijo, ga poglabljajo in razvijajo govor; komunikacija s starejšimi spodbuja jezikovni razvoj mlajših; mlajši so manj odvisni od odraslih.",
          "Tri prednosti 3 točke, tri utemeljitve 3 točke."),
    ]),
    S("Obisk zobozdravnice", [ZDR], "Vrtec je obiskala zobozdravnica in otrokom pokazala pravilno umivanje zob.", [
        P(2, "Pojasnite posledice uporabe nečiste zobne ščetke za zdravje otrok.",
          "Na nečisti ščetki z ostanki hrane se razmnožujejo bakterije in glive, ki lahko povzročijo okužbe, karies ali afte.", ""),
        P(2, "Zakaj ni primerno dajati otroku stekleničke z mlekom ali sladko pijačo v posteljo, da jo ves čas počitka ali vso noč po malem prazni?",
          "Sladka tekočina v ustih omogoča razmnoževanje bakterij, nastane kislo okolje, ki načenja sklenino; posledica je zobna gniloba (karies).", ""),
    ]),
    S("Ožbej z modricami", [PED], "Ožbej prihaja v vrtec v modricah. Starša pravita, da ga poškoduje starejši brat. Ožbej se boji iti domov in pogosto joka, ko ga pridejo iskat.", [
        P(1, "Za katero vrsto zlorabe gre?", "Fizično (telesno) zlorabo.", ""),
        P(1, "Katere vrste zlorab še poznamo?", "Dve od: psihična, spolna, zanemarjanje.", ""),
        P(2, "Opišite ustrezno ravnanje vzgojiteljice, če bi opazila, da se nasilje nad Ožbejem nadaljuje.",
          "Otroka skrbno opazuje in si zapisuje opažanja; opažanja sporoči ravnateljici ali svetovalni delavki; ta ukrepa naprej (center za socialno delo).",
          "Tri navedbe 2 točki, dve 1."),
    ]),
]
