# Zgodovina, jesenski rok 2022, 2. izpitni dan (M222-511-2-1, M222-511-2-2, navodila M222-511-2-3)
LETO = 2022
ROK = "jesenski"
IZVEDBA = 2
DATUM = "29. avgust 2022"
RIC = {
    "pola1": "https://www.ric.si/mma/M222-511-2-1.pdf/2023040312531399/?m=1680519193",
    "pola2": "https://www.ric.si/mma/M222-511-2-2.pdf/2023040312531437/?m=1680519194",
    "ocenjevanje": "https://www.ric.si/mma/M222-511-2-3.pdf/2023040312532337/?m=1680519203",
}

STIRI = "Za štiri pravilne rešitve 2 točki, za tri ali dve 1 točka."
SEST = "Za šest pravilnih rešitev 3 točke, za pet ali štiri 2 točki, za tri ali dve 1 točka."

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 1: Obča zgodovina
# ---------------------------------------------------------------------------------------------------------------
POLA1 = [
    R("Od mestnih držav do prvih imperijev", [
        Q(STARI, 3, """Prve visoke civilizacije so se razvile ob velikih rekah v Afriki in Aziji.

Na sliki 1 so s številkami od 1 do 6 označene reke. Imena rek vpišite na črte k ustreznim številkam.
1 ______
2 ______
3 ______
4 ______
5 ______
6 ______""",
          ["(3) 1 Nil; 2 Evfrat; 3 Tigris; 4 Ind; 5 Modra reka (Jangce); 6 Rumena reka (Huang He)"],
          dodatno=SEST,
          slika="Slika 1: zemljevid prvih visokih kultur s šestimi oštevilčenimi rekami."),
        Q(STARI, 2, """S stalno naselitvijo ljudi se je v Egiptu in v Mezopotamiji razvilo namakalno poljedelstvo.

2.1. Navedite pripomoček na sliki 2, s pomočjo katerega so namakali višje ležeča polja.
2.2. Pojasnite, zakaj je bilo namakalno obdelovanje polj v Mezopotamiji težavnejše kot v Egiptu.""",
          ["(1) 2.1 – sakija / vodno kolo",
           "(1) 2.2 – dva od: globoka struga rek; poplave so bile odvisne od vremena in taljenja snega v Anatoliji; bolj sušno "
           "podnebje; polja so morali ves čas namakati; poplav ni bilo mogoče napovedati …"],
          slika="Slika 2: pripomoček za namakanje."),
        Q(STARI, 2, """Odnos Asircev do pokorjenih ljudstev je bil zelo krut.

Mnogo ujetnikov sem zajel in jih zažgal, veliko njim sem živim odrezal roke na zapestjih, drugim sem odrezal nos, ušesa in prste, /…/ veliko vojakom sem izkopal oči. Zažgal sem njihove mlade moške, ženske in otroke.

3.1. Navedite ime najbolj znanega asirskega vladarja.
3.2. Kako so Asirci ravnali s pokorjenimi ljudstvi?""",
          ["(1) 3.1 – Asurbanipal",
           "(1) 3.2 – dva od: pohabljanje ujetnikov (rezanje rok, nosu, ušes, izkopavanje oči); sežiganje; odvedba v "
           "suženjstvo in na gradbena dela; visoki davki …"]),
        Q(STARI, 2, """Egiptovsko državo je vodil faraon, ki je bil despot.

4.1. Navedite ime faraona, ki je dal v Gizi zgraditi najvišjo piramido.
4.2. Pojasnite, katere oblasti je združeval despot.""",
          ["(1) 4.1 – Keops",
           "(1) 4.2 – dve od: vojaško; versko (vrhovni svečenik); upravno; sodno; zakonodajno oblast"],
          slika="Slika 3: piramida v Gizi."),
        Q(STARI, 2, """Povežite stare kulture s pisavami starega veka tako, da črko iz desnega stolpca napišete na ustrezno črto v levem stolpcu: A linearna A-pisava · B alfabet · C klinopis · D hieroglifi

______ sumerska pisava
______ egipčanska pisava
______ minojska pisava
______ rimska pisava""",
          ["(2) C; D; A; B"],
          dodatno=STIRI),
        Q(STARI, 2, """V antični Grčiji je nastalo veliko polis, ki so imele različno politično ureditev.

6.1. Navedite vzroka za nastanek večjega števila polis v antični Grčiji.
6.2. Pojasnite, kaj je za polis pomenila avtarkija.""",
          ["(1) 6.1 – dva od: različen čas nastanka; različna plemena; razčlenjena obala; težko prehodna pokrajina; prepričanje, "
           "da so manjše države boljše …",
           "(1) 6.2 – ena od: Polis je bila samozadostna – pridelala je dovolj hrane, svobodno trgovala, imela lasten denar in "
           "mere. …"]),
        Q(STARI, 3, """Grški filozof Platon je ladjo primerjal z eno izmed atenskih oblik vladavine.

Lastnik ladje po velikosti in moči presega vse na ladji, a je naglušen, precej slabo vidi in prav tako o pomorstvu ve le malo; mornarji pa se med seboj prepirajo glede krmarjenja, ker vsak misli, da mora on krmariti, ne da bi se kdo od njih kadarkoli izučil v tej veščini in ne da bi lahko pokazal svojega učitelja ali čas, v katerem se je učil, /…/ gnetejo se okoli lastnika ladje ter ga prosijo in delajo vse mogoče, da bi jim zaupal krmilo.

7.1. Navedite atensko obliko vladavine, ki jo je opisal Platon.
7.2. Navedite, koga so v Platonovem zapisu predstavljali mornarji na ladji.
7.3. V Platonovi opisani politični ureditvi so večino javnih služb izžrebali. Navedite edini dve javni službi, ki ju zaradi prevelike odgovornosti niso žrebali.""",
          ["(1) 7.1 – demokracija",
           "(1) 7.2 – politike / oblastnike, ki jim gre za lastne interese",
           "(1) 7.3 – vojaški poveljniki (strategi) in finančni uradniki (za dve rešitvi 1 točka)"]),
        Q(STARI, 5, """V klasični grški dobi sta bili najpomembnejši polis Atene in Sparta. Pri reševanju si pomagajte s sliko 6 v barvni prilogi.

Po Kimovem povratku iz pregnanstva je v atensko-perzijski vojni prišlo do velikega preobrata. Ladjevje Delsko-atiške zveze je v bitki pri ciprski Salamini 450 popolnoma porazilo Perzijce. Sledila so pogajanja, ki jih je kot pogajalec grške strani v Suzi vodil Kalias, in leta 449 so sklenili Kalijev mir.

Najpomembnejša naddržavna organizacija na grškem kopnem je bila Peloponeška zveza. Nastala je na podlagi zavezniških pogodb med Sparto in posameznimi peloponeškimi državami: Tegejo, Mantinejo, Orhomenom, Korintom in Ajgino. Zaradi vojaške premoči Sparte je imela ta v tej zvezi nesporno vodstvo.

Obkrožite črko pred izbrano polis: A ATENE · B SPARTA

V obliki krajšega razmišljanja navedite pleme, ki je ustanovilo izbrano polis, navedite obliko vladavine, ki jo je imela polis na vrhuncu moči, navedite ime vojaške zveze, ki jo je oblikovala izbrana polis, pojasnite položaj najnižjega sloja v polis in pojasnite usodo polis po peloponeški vojni.""",
          ["(1) pleme – A: Jonci; B: Dorci",
           "(1) oblika vladavine – A: (aristokratska) republika / demokracija; B: kraljevina",
           "(1) vojaška zveza – A: Delsko-atiška zveza; B: Peloponeška zveza",
           "(1) najnižji sloj – A, dve od: teti so bili v političnem življenju, v ljudskem zboru in sodišču, bili so veslači "
           "na triremah in lahka pehota …; B, dve od: heloti so bili nesvobodni, obdelovali so svojo zemljo in zemljo "
           "spartiatov, bili so last države (dedno), dajali del pridelka in bili stalno nadzorovani …",
           "(1) usoda po vojni – A, dve od: poraz; izguba posesti, Dolgega zidu, ladij in zveze; oligarhija …; B, dve od: "
           "zmaga in hegemonija (s perzijsko pomočjo); ni uredila razmer; kmalu je primat prepustila Tebam …"],
          slika="Slika 6 (barvna priloga): peloponeška vojna."),
        Q(STARI, 2, """V Sparti je bil velik poudarek na vzgoji mladih spartiatov. Del vzgoje spartiatov je bil tudi lov na helote ali kripteja. Manjši poudarek je bil na vzgoji spartanskih deklic.

Deklice so v Šparti vzgajali v podobnem izobraževalnem programu v državnih ustanovah ali agogah kakor dečke, vendar so bile ločene od njih. Vzgoja je bila torej organizirana enakopravno za oba spola, kar je izhajalo iz izrazito državljanskih smotrov vzgoje. Dekleta naj bi z gimnastičnimi vajami v teku, rokoborbi, metanju diska in kopja ojačale svoj organizem, posledično bi bile tako tudi one sposobne služiti domovini

9.1. Opišite, kakšna je bila vzgoja deklic v spartanski družbi.
9.2. Pojasnite, zakaj so mladi spartiati lovili helote.""",
          ["(1) 9.1 – dve od: bile so v državnem sistemu vzgoje; telesno so jih urili (tek, rokoborba, disk, kopje); služile "
           "naj bi domovini …",
           "(1) 9.2 – ena od: pridobivali so bojne izkušnje; preprečevali številčno rast helotov, da ne bi ogrozili "
           "spartiatov …"]),
        Q(STARI, 3, """V času rimskega širjenja v Sredozemlje so Rimljani naleteli na druge velesile. Pri reševanju si pomagajte s sliko 7 v barvni prilogi.

10.1. Za katero ljudstvo se je uveljavilo ime Punci?
10.2. Opišite Hanibalov pohod z Iberskega polotoka proti Rimu.
10.3. Pojasnite, kako so se Rimljani maščevali svojim nasprotnikom po koncu punskih vojn.""",
          ["(1) 10.1 – Kartažani",
           "(1) 10.2 – dve od: po kopnem je prišel v Italijo; s sloni je prečkal Alpe; pridružil je Kelte; pri Kanah je porazil "
           "Rimljane …",
           "(1) 10.3 – dve od: zavzeli in popolnoma uničili so Kartagino (porušili, požgali, preorali, posolili, preklinjali); "
           "Kartažane so prodali v sužnost …"],
          slika="Slika 7 (barvna priloga): punske vojne in prodor Rimljanov v Sredozemlje."),
        Q(STARI, 2, """Grki in Rimljani so bili odlični v arhitekturi.

Pod slikama 4 in 5 napišite imeni zgradb in krajev, v katerih se zgradbi nahajata.
Slika 4 – ime: ______ kraj: ______
Slika 5 – ime: ______ kraj: ______""",
          ["(2) slika 4: Partenon, Atene; slika 5: Kolosej (Flavijski amfiteater), Rim"],
          dodatno=STIRI,
          slika="Sliki 4 in 5: fotografiji antičnih zgradb."),
        Q(STARI, 3, """V Rimu sta se v 1. stoletju pr. Kr. oblikovali politični zvezi treh mož.

Povežite imena vladarjev z obdobjema tako, da na črto v levem stolpcu vpišete ustrezno črko iz desnega stolpca: A prvi triumvirat · B drugi triumvirat

______ Mark Licinij Kras
______ Mark Lepid
______ Gnej Pompej
______ Gaj Oktavijan
______ Mark Antonij
______ Julij Cezar""",
          ["(3) A; B; A; B; B; A"],
          dodatno=SEST),
        Q(STARI, 1, """Leta 74 pr. Kr. je izbruhnil Spartakov upor, največji upor sužnjev na Apeninskem polotoku.

Mark Licinij Kras je z decimiranjem dveh legij dvignil disciplino v svoji vojski, saj je hotel nad sužnji zmagati sam, da bi kot poveljnik ne zaostajal za obema vojaško uspešnima tekmecema, za Lukulom in Pompejem. Krasovo kaznovanje premagane suženjske strani je bilo tokrat izredno okrutno, saj so dali Rimljani ob Apijski cesti križati kar 6000 zajetih sužnjev.

Kako se je rimska vojska maščevala nad poraženimi sužnji?""",
          ["(1) Zajete sužnje so križali (ob Apijski cesti) / pobili so veliko upornikov."]),
        Q(STARI, 3, "Obdobje rimske države sta zaznamovala Julij Cezar in Gaj Oktavijan - Avgust.\n\nObkrožite črke pred "
                    "tremi pravilnimi trditvami.",
          ["(1) A", "(1) B", "(1) F"],
          izbire=["Julij Cezar je reformiral koledar in uvedel novo poimenovanje za sedmi mesec.",
                  "Senat je Gaju Oktavijanu podelil častni naziv Avgustus.",
                  "V bitki pri Akciju je Julij Cezar porazil Marka Antonija in Kleopatro.",
                  "Avgust je uvedel despotski način vladanja – dominat.",
                  "Na marčeve ide so zarotniki do smrti v Koloseju zabodli Julija Cezarja.",
                  "Z Avgustom je nastopilo skoraj 200 let dolgo obdobje miru (pax Romana)."]),
        Q(STARI, 2, """Vloga rimskega senata se je skozi zgodovino spreminjala.

15.1. Opišite vlogo senata v času kraljevine.
15.2. Pojasnite eno spremembo, ki jo je v času cesarja Avgusta doživel senat.""",
          ["(1) 15.1 – ena od: Bil je posvetovalni organ, ki je omejeval kralja / s katerim je kralj sodeloval.",
           "(1) 15.2 – ena od: Avgust je imel pravico veta na odločitve senata; senat je izgubljal moč; število senatorjev se je "
           "zmanjšalo (na 600). …"]),
    ]),
    R("Različni modeli vladanja", [
        Q(SREDNJI, 2, """Od 2. stoletja naprej je Zahodno rimsko cesarstvo počasi propadalo. Pri reševanju si pomagajte s sliko 8 v barvni prilogi.

Leta 376 so obstanek rimske države ogrozili Vizigoti, ki so bežali pred Huni; do takrat so sicer bili rimski federati in že v 4. stoletju so se po misijonu škofa Vulfile spreobrnili v kristjane arijanske veroizpovedi. Cesar Valens jim je obljubil Mezijo in jih zadolžil, da so še naprej pošiljali vojake. S to odločitvijo pa je cesar Valens odprl velika vpadna vrata na ustju Donave, skozi katera se je Vzhodnim Germanom posrečilo prodreti v rimsko državo.

16.1. Navedite štiri različna ljudstva, ki so se od 4. stoletja dalje selila na območje Zahodnega rimskega cesarstva.
16.2. Pojasnite, kako je preseljevanje ljudstev vplivalo na propad rimskega imperija.""",
          ["(1) 16.1 – štiri od: Huni; Vzhodni Goti; Zahodni Goti; Bavarci; Alemani; Franki; Langobardi; Burgundi; Svebi; "
           "Vandali …",
           "(1) 16.2 – ena od: opustošenje imperija; gmotna škoda; spopadi z Rimljani; germanski vojaki v rimski vojski …"],
          slika="Slika 8 (barvna priloga): selitev ljudstev in propad zahodnega dela rimske države."),
        Q(SREDNJI, 2, """Karel Veliki je razširil frankovsko državo. Pri reševanju si pomagajte s sliko 9 v barvni prilogi.

17.1. Navedite štiri ozemeljske pridobitve Karla Velikega.
17.2. Pojasnite, kako je Karel Veliki upravno razdelil frankovsko državo.""",
          ["(1) 17.1 – štiri od: Septimanija; kraljevina Italija; Karantanija; vojvodina Spoleto; Bavarska; Danska; Saška; "
           "Gaskonja; Bretanija; Akvitanija …",
           "(1) 17.2 – Odpravil je plemenske kneževine in državo razdelil na grofije in mejne grofije (marke)."],
          slika="Slika 9 (barvna priloga): Evropa v času Karla Velikega."),
        Q(SREDNJI, 2, """Po izumrtju Staufovske dinastije je v Rimsko-nemškem cesarstvu nastopilo obdobje interregnuma.

18.1. Pojasnite pojem interregnum.
18.2. Navedite vladarja, ki je ob koncu interregnuma prevzel vladarski naslov.""",
          ["(1) 18.1 – Obdobje medvladja, ko cesarski prestol ni bil zaseden, ker nobenemu pretendentu ni uspelo uveljaviti "
           "oblasti.",
           "(1) 18.2 – Rudolf I. Habsburški"]),
        Q(SREDNJI, 3, "V 5. stoletju se je oblikovala papeška država, katere moč se je v srednjem veku krepila.\n\nObkrožite "
                      "črke pred tremi pravilnimi trditvami.",
          ["(1) A", "(1) D", "(1) E"],
          izbire=["Konstantinova darovnica je bila ponaredek.",
                  "Središče afriškega patriarhata je bilo v Jeruzalemu.",
                  "V investiturni spor sta se zapletla papež Henrik IV. in cesar Gregor VII.",
                  "Papež se je leta 1077 umaknil na grad Canossa.",
                  "Investiturni spor se je končal z wormskim konkordatom.",
                  "Herezija je dajanje dobro plačanih služb svojim sorodnikom."]),
        Q(SREDNJI, 2, """V vzhodnem delu rimskega cesarstva se je razvil poseben odnos med državno in cerkveno oblastjo.

Cesarji v Carigradu so bili zaščitniki vzhodne krščanske cerkve, predsedovali so koncilom, imenovali so carigrajske patriarhe in jim odrejali pravice v cerkvenih in posvetnih krogih. Brez cesarske odobritve ni nihče mogel postati patriarh. Pogosto je bila cesarjeva beseda zadnja tudi v teoloških zadevah.

20.1. Zakaj so imeli vzhodni rimski cesarji tako cerkveno kot posvetno oblast?
20.2. Pojasnite, zakaj se je Vzhodno rimsko cesarstvo obdržalo skoraj tisoč let dlje kot Zahodno rimsko cesarstvo.""",
          ["(1) 20.1 – ena od: bili so zaščitniki vzhodne Cerkve / voditelji krščanske skupnosti, odkar je krščanstvo postalo "
           "državna vera; izbirali so patriarha …",
           "(1) 20.2 – dva od: manj vpadov germanskih ljudstev; denarno gospodarstvo; centralizirana uprava z uradništvom; "
           "dobro opremljena vojska; učinkovit davčni sistem …"]),
        Q(SREDNJI, 2, """Ena najvplivnejših držav na Apeninskem polotoku so postale Benetke. Pomagajte si s sliko 10 v barvni prilogi.

21.1. Navedite tri Benetkam konkurenčna mesta na Apeninskem polotoku.
21.2. Pojasnite, zakaj so imele Benetke primat med italijanskimi mesti v Sredozemlju.""",
          ["(1) 21.1 – tri od: Genova; Pisa; Amalfi; Milano; Firence …",
           "(1) 21.2 – dva od: pomorska velesila; bogastvo iz sredozemske trgovine; stiki z muslimanskim svetom; trgovski "
           "posredniki; monopol nad soljo …"],
          slika="Slika 10 (barvna priloga): italijanska trgovska območja."),
        Q(SREDNJI, 4, """V Evropi se je v 16. stoletju razvil absolutizem, kasneje, v 18. stoletju, pa se je uveljavil razsvetljeni absolutizem.

Thomas Hobbes je v delu »Leviatan« razglabljal o suverenosti in o izvoru države. Ljudje naj bi svoj samoohranitveni nagon in težnjo po moči brzdali z nenapisano družbeno pogodbo o oblasti – z njo so v svojo realnost priklicali vsemogočno državo. Na čelu države je suveren – monarh, ki ga ne vežejo nikakršne pogodbe. Njegova oblast naj bi bila neomejena in naj bi se raztezala na območje zakonodaje, izvršilne oblasti in sodstva (tri veje oblasti).

Pruski kralj Friderik II. je izpostavil, da je napačno prepričanje večine vladarjev, da so njihovi podložniki le vladarjevo orodje in njihovi služabniki. Če bi knezi hoteli razmisliti o namenu svojega vladanja, bi spoznali, da sta njihov položaj in njihova vlada orodje ljudstva. Namesto da neprestano pripravljajo načrte za nova osvajanja, bi se ti bogovi na zemlji raje potrudili, da bi zagotovili svojim narodom srečo.

Obkrožite črko pred izbranim načinom vladanja: A ABSOLUTIZEM · B RAZSVETLJENI ABSOLUTIZEM

22.1. Navedite tri države, v katerih se je uveljavil izbrani način vladanja.
22.2. Pojasnite vlogo vladarjev v teh državah.
22.3. Opišite gospodarsko politiko.
22.4. Pojasnite vladarjev odnos do drugih veroizpovedi.""",
          ["(1) 22.1 – A: tri od Španija, Prusija, Sveto rimsko cesarstvo, Rusija, Anglija, Francija; B: tri od Prusija, Rusija, "
           "Habsburška monarhija, Švedska",
           "(1) 22.2 – A, dve od: neomejena oblast; vladarji so bili sami svoji prvi ministri; centralistična politika; velik "
           "državni aparat …; B, dve od: vladali so pod vplivom razsvetljenstva; bili »prvi služabniki države«; reforme v "
           "prid podanikov; modernizacija …",
           "(1) 22.3 – A, dve od: merkantilizem – aktivna trgovinska bilanca, izvoz večji od uvoza, domače manufakture, visoke "
           "carine, nove trgovske poti, kolonije …; B, dve od: fiziokratizem – svobodna trgovina in konkurenca, poudarek na "
           "kmetijstvu, odprava fevdalnih obveznosti, bogastvo je zemlja …",
           "(1) 22.4 – A: vladar je določal vero podložnikov in preganjal drugoverce; B: vladar je uvajal versko strpnost / "
           "svobodo veroizpovedi"]),
        Q(SREDNJI, 2, """Nizozemska je bila v času Filipa II. del španskega ozemlja.

23.1. Zakaj so se nizozemske dežele uprle Filipu II.?
23.2. Pojasnite posledice nizozemskega osvobodilnega boja.""",
          ["(1) 23.1 – ena od: višji davki; ni dovolil verske svobode / prepovedal protestantizem; omejeval avtonomijo; ni hotel "
           "odpraviti inkvizicije …",
           "(1) 23.2 – dve od: Nizozemska je postala pomorska in trgovska velesila; središče trgovine se je preselilo iz "
           "Antwerpna v Amsterdam; Združena Nizozemska je postala priznana republika; postala je znanstveno-kulturno "
           "središče …"]),
        Q(SREDNJI, 1, """Leta 1215 je bila v Angliji podpisana Magna charta libertatum, listina o svoboščinah.

39. člen zagotavlja habeas corpus, kar pomeni, da svobodnjak ne bo ovaden, zaprt ali pregnan s posesti, izobčen, izgnan ali kako drugače uničen. Kralj je moral posameznikom soditi po zakonu, in ne po lastni volji.

Pojasnite, zakaj je bil pomemben podpis tega dokumenta.""",
          ["(1) ena od: Omejil je kraljeve pravice; kralj je moral spoštovati pravice plemstva, mest in Cerkve; začel se je "
           "razvijati parlamentarizem. …"]),
        Q(SREDNJI, 3, """Navedenim dogodkom dodajte ustrezno letnice: 843, 955, 1122, 1453, 1492 in 1581.

______ verdunska pogodba
______ nastanek Utrechtske zveze
______ konec stoletne vojne
______ Wormski konkordat
______ konec rekonkviste
______ zmaga Otona I. nad Ogri na Leškem polju""",
          ["(3) 843; 1581; 1453; 1122; 1492; 955"],
          dodatno=SEST + " (Letnico 1581 ključ RIC pripiše Utrechtski zvezi.)"),
    ]),
]

RAZ1 = {
    1: "Reke so: 1 Nil, 2 Evfrat, 3 Tigris, 4 Ind, 5 Modra reka (Jangce), 6 Rumena reka.",
    2: "Višje ležeča polja so namakali s sakijo (vodnim kolesom). V Mezopotamiji so bile poplave nepredvidljive, struga "
       "globoka in podnebje bolj suho.",
    3: "Najbolj znan asirski vladar je bil Asurbanipal; pokorjene je pohabljal, sežigal in jih odvajal v suženjstvo.",
    4: "Največjo piramido je zgradil Keops; despot je združeval versko, vojaško, sodno, upravno in zakonodajno oblast.",
    5: "Sumerci – klinopis (C), Egipčani – hieroglifi (D), Minojci – linearna A (A), Rimljani – alfabet (B).",
    6: "Polis je bilo veliko zaradi razčlenjene pokrajine in različnih plemen; avtarkija pomeni samozadostnost.",
    7: "Platon opisuje demokracijo; mornarji so politiki, ki hlepijo po oblasti. Z volitvami (ne žrebom) so izbirali "
       "stratege in finančne uradnike.",
    8: "Primer za Atene: ustanovili so jih Jonci, na vrhuncu so bile demokracija, vodile so Delsko-atiško zvezo, teti so "
       "veslali na ladjah in sodelovali v skupščini, po vojni pa so izgubile ladjevje, zid in zvezo. Sparta: Dorci, "
       "kraljevina, Peloponeška zveza, nesvobodni heloti, kratkotrajna hegemonija.",
    9: "Deklice so bile v državni vzgoji in telesno urjene; kripteja je mladeniče urila in preprečevala rast helotov.",
    10: "Punci so Kartažani. Hanibal je s sloni prečkal Alpe in pri Kanah porazil Rimljane. Rim je Kartagino uničil, "
        "prebivalce pa prodal v sužnost.",
    11: "Slika 4 prikazuje Partenon v Atenah, slika 5 Kolosej v Rimu.",
    12: "Prvi triumvirat: Kras, Pompej, Cezar (A); drugi: Lepid, Oktavijan, Antonij (B).",
    13: "Kras je ob Apijski cesti dal križati 6000 sužnjev.",
    14: "Pravilne so A, B in F. Antonija je pri Akciju premagal Oktavijan, dominat je uvedel Dioklecijan, Cezar pa je bil "
        "ubit v Pompejevi kuriji.",
    15: "V kraljevini je bil senat posvetovalni organ; pod Avgustom je izgubil moč.",
    16: "Na rimsko ozemlje so vdirali npr. Huni, Goti, Vandali in Franki ter opustošili imperij.",
    17: "Karel Veliki je osvojil Saško, Bavarsko, Italijo in Karantanijo ter uvedel grofije in marke.",
    18: "Interregnum je čas brez cesarja; končal se je z Rudolfom Habsburškim (1273).",
    19: "Pravilne so A, D in E. Afriški patriarhat je bil v Aleksandriji, papež je bil Gregor VII. in cesar Henrik IV., "
        "herezija pa pomeni krivoverstvo (opisano je nepotizem). Papež se je na Canosso zatekel pred cesarjem, ki je tja prišel "
        "prosit odpuščanja.",
    20: "Cesarji so bili zaščitniki Cerkve in izbirali patriarha (cezaropapizem). Bizanc je preživel zaradi denarnega "
        "gospodarstva, uprave in vojske.",
    21: "Benetkam so konkurirali Genova, Pisa in Amalfi; Benetke so bile pomorska in trgovska velesila.",
    22: "Primer za razsvetljeni absolutizem: Prusija, Rusija, Habsburška monarhija; vladar je »prvi služabnik države« in "
        "uvaja reforme; fiziokratsko gospodarstvo; verska strpnost. Absolutizem: Francija, Španija, neomejena oblast, "
        "merkantilizem, preganjanje drugovercev.",
    23: "Nizozemci so se uprli zaradi davkov in preganjanja protestantov; postali so samostojna republika in trgovska "
        "velesila.",
    24: "Magna Carta je omejila kraljevo samovoljo in postavila temelje parlamentarizmu.",
    25: "Verdun 843, Utrechtska zveza (ključ RIC) 1581, konec stoletne vojne 1453, Worms 1122, konec rekonkviste 1492, Leško "
        "polje 955.",
}

# ---------------------------------------------------------------------------------------------------------------
# IZPITNA POLA 2: Narodna zgodovina
# ---------------------------------------------------------------------------------------------------------------
POLA2 = [
    R("Slovensko nacionalno preoblikovanje", [
        Q(XIX, 3, """V predmarčni dobi je bilo več poskusov izdajanja slovenskega časopisa.

S tem poukom o vsakdanjih potrebah pa so razširile veselje do branja, s pesmimi, zgodovinskimi in jezikoslovnimi članki so budile slovensko zavednost in dramile najširše plasti naroda. /…/ Tako so postale »Novice« ona prva vez, ki je sklenila kranjske, štajerske, koroške in primorske Slovence. /…/ Združivši vse slovenske pisatelje v eno kolo, so »Novice« brez večjega hrupa zedinile Slovence tudi v enotni pisavi.

1.1. Kateri je bil prvi slovenski poljudnostrokovni časopis?
1.2. Opišite namen izhajanja tega časopisa.
1.3. Pojasnite vlogo tega časopisa v narodnem gibanju.""",
          ["(1) 1.1 – Kmetijske in rokodelske novice",
           "(1) 1.2 – ena od: pomoč pri razvoju kmetijstva in obrti; poučevanje; vzgojna vloga; za širok krog bralcev …",
           "(1) 1.3 – ena od: utrjeval je narodno identiteto; širil slovenščino in gajico; povezoval Slovence vseh dežel; širil "
           "pojma Slovenija in Slovenci; ustvarjal narodno zgodovino …"]),
        Q(XIX, 3, """Leta 1848 je slovensko nacionalno gibanje iz kulturnega preraslo v politično.

Ob ustanovitvi društva Slovenija 20. aprila na Dunaju so njegovi člani sprejeli peticijo, v kateri so jasno zahtevali združeno Slovenijo, uvedbo slovenskega jezika v šole in urade ter nasprotovali vključitvi v Nemško zvezo.

2.1. Navedite ime političnega programa Slovencev leta 1848.
2.2. Kakšen položaj slovenskega jezika je zahteval program?
2.3. Pojasnite, zakaj peticijsko gibanje ni bilo najbolj uspešno.""",
          ["(1) 2.1 – Zedinjena Slovenija",
           "(1) 2.2 – slovenščina naj postane uradni in učni jezik",
           "(1) 2.3 – ena od: prevladovala je deželna zavest; program se je zdel preradikalen; nekateri avtorji so hoteli "
           "zvezo s Hrvati in Čehi; kmete je zanimala le odprava fevdalizma; Nemci so nasprotovali …"]),
        Q(XIX, 3, "V času Bachovega absolutizma je narodno gibanje znova delovalo le na kulturnem področju.\n\nObkrožite tri "
                  "pravilne trditve, povezane s tem obdobjem na Slovenskem.",
          ["(1) A", "(1) C", "(1) D"],
          izbire=["Oblasti so prepovedale vsa politična društva in časopise iz revolucionarnega leta 1848.",
                  "Na Dunaju je bila ustanovljena Družba svetega Mohorja, ki je izdajala slovenske knjige.",
                  "Slomškovo delovanje je bilo pomembno za širjenje slovenstva na južnem Štajerskem.",
                  "Po konkordatu s cerkvijo leta 1855 so nadzor nad osnovnimi šolami dobile župnije.",
                  "Ustanovljen je bil ljubljanski licej in s tem višja šola v Ljubljani.",
                  "Janez Bleiweis je v tem obdobju izdal zemljevid slovenskega ozemlja."]),
        Q(XIX, 2, """Leta 1861 so bile na Slovenskem prve volitve v deželne zbore.

Prve volitve v deželne zbore marca 1861 so bile sicer zelo žive, toda nikakor še niso imele značaja pripravljenega in organiziranega boja med političnimi strankami. Zlasti slovenska stranka na volitve ni bila pripravljena /…/. Vse je bilo prepuščeno posameznim zavednim Slovencem /…/. V splošnem sta se pri volitvah prepletali dve vrsti boja: boj med liberalnimi in konservativnimi ali klerikalnimi nazori in boj za pravice slovenščine oziroma proti njim.

4.1. Navedite politični skupini, ki sta nastopili na deželnozborskih volitvah 1861.
4.2. Pojasnite razloge za volilni neuspeh Slovencev na teh volitvah.""",
          ["(1) 4.1 – ena od: konservativci (klerikalci) in liberalci; narodnjaki in ustavoverci (nemški liberalci)",
           "(1) 4.2 – dva od: Slovenci niso bili pripravljeni; volilni okraji so dajali prednost nemškim kandidatom; kurialni "
           "sistem; ni bilo kandidatov, programa in propagande; vse je bilo prepuščeno posameznikom …"]),
        Q(XIX, 1, """V ustavni dobi je središče narodnega delovanja postala Ljubljana, k čemur so pripomogla na novo ustanovljena društva.

Takrat se je uveljavila založniška politika, /…/ da naj /…/ ne bo niti akademija znanosti niti založba šolskih knjig, temveč ustanova, ki z izdajanjem znanstvene in leposlovne literature zadovoljuje kulturne potrebe širokega občinstva na višji ravni.

Imenujte prvo slovensko knjižno založbo.""",
          ["(1) Slovenska matica (ključ RIC prizna tudi Mohorjevo družbo)"]),
        Q(XIX, 2, """Središče slovenskega kulturnega življenja so po letu 1861 postale čitalnice.

To so bile prireditve, ki so imele na programu igre, recitacije, petje, koncertne nastope, predavanja … in so se navadno končale s plesom. Na ta način so postale čitalnice zbirališče slovenskih izobražencev in meščanstva ter nepogrešljivo prizorišče narodne prebuje, prostor, kjer se je meščanstvo privadilo slovenski besedi /…/, torej povsod tam, kjer je do takrat /…/ nesporno kraljevala nemščina.

6.1. Katera družbena skupina je prevladovala v čitalnicah?
6.2. Pojasnite pomen čitalniškega delovanja.""",
          ["(1) 6.1 – meščanstvo / izobraženci",
           "(1) 6.2 – dve od: krepila se je narodna zavest; slovenščina se je uveljavila kot pogovorni jezik; središče narodne "
           "prebuje; razvoj slovenske kulture …"]),
        Q(XIX, 3, """Slovenske dežele so se v 19. stoletju začele hitreje gospodarsko razvijati. Pri reševanju si pomagajte s sliko 4 v barvni prilogi.

Navdušenje nad železnico pa je bilo tako nesporno in enoglasno le na površini. Posamezniki /…/ so se namreč prav dobro zavedali, da bo imela izgradnja železniške mreže globoke in celo nepredvidljive socialne in gospodarske posledice.

7.1. Katero dejavnost je pospešila gradnja železnice v Posavju?
7.2. Naštejte tri pozitivne posledice prihoda železnice v slovenske dežele.
7.3. Pojasnite, zakaj je imela železnica za kmete negativne gospodarske posledice.""",
          ["(1) 7.1 – premogovništvo",
           "(1) 7.2 – tri od: razvoj železarstva in premogovništva; industrializacija krajev ob progi; trgovina; hitrejši pretok "
           "blaga in ljudi; nova delovna mesta; razvoj mest; povezanost s svetom …",
           "(1) 7.3 – ena od: propad prevozništva (furmanstvo, splavarstvo) kot dodatnega zaslužka; konkurenca cenejših tujih "
           "pridelkov in padec cen žita; propad domače obrti …"],
          slika="Slika 4 (barvna priloga): gospodarstvo pred 1. svetovno vojno."),
        Q(XIX, 3, """V drugi polovici 19. stoletja in na prehodu v 20. stoletje se je na Slovenskem širila industrializacija. Pri reševanju si pomagajte s sliko 4 v barvni prilogi.

Povežite kraje z industrijskimi obrati tako, da na črto v levem stolpcu vpišete ustrezno črko iz desnega stolpca: A tovarna čevljev Petra Kozine · B papirnica · C tovarna emajlirane posode · D železarstvo · E kemična industrija · F bombažna predilnica

______ Vevče
______ Ruše
______ Tržič
______ Prebold
______ Celje
______ Dvor pri Žužemberku""",
          ["(3) B; E; A; F; C; D"],
          dodatno=SEST),
        Q(XIX, 2, """Agrarna kriza je ob koncu 19. stoletja povzročila izseljevanje iz slovenskih dežel.

Preglednica 1: Naravno in dejansko gibanje prebivalstva v obdobju 1870–1910
Dežela | Naravni prirastek | % | Dejanski prirastek | % | Migracijski saldo | %
Sp. Štajerska | +147.427 | +38,1 | +52.080 | +13,5 | −95.347 | −24,6
Južna Koroška | +52.566 | +28,6 | +36.512 | +19,9 | −16.054 | −8,7
Kranjska | +169.237 | +38,4 | +44.746 | +10,2 | −124.491 | −28,2
Goriška | +94.068 | +54,5 | +42.309 | +24,5 | −51.759 | −30,0
Istra | +53.623 | +53,9 | +44.451 | +44,7 | −9.172 | −9,2

9.1. Iz katerih dveh slovenskih dežel se je izselilo največ prebivalstva?
9.2. Pojasnite, kako je agrarna kriza vplivala na izseljevanje prebivalstva.""",
          ["(1) 9.1 – dve od: Kranjska; Štajerska; Goriška",
           "(1) 9.2 – dva od: zaradi zadolženosti so kmetje izgubili posestva; premajhne kmetije niso preživele prebivalstva; "
           "razdrobljena posest; nizka produktivnost; pomanjkanje kapitala; počasna modernizacija …"]),
        Q(XIX, 4, """Proti koncu 19. stoletja so na Slovenskem nastajale različne politične stranke, ki so si prizadevale pridobiti čim več volivcev.

Voditelj KNS Ivan Šusteršič v memurandumu Francu Ferdinandu
»Naš državno pravni program je trializem. Zavzemamo se zanj ne le iz narodnih, temveč tudi iz dinastičnih vzrokov; kajti pretežna masa slovenskega ljudstva je cesarju zvesta in stremi za veliko, mogočno monarhijo pod žezlom habsburške dinastije. /…/«

Program Narodno napredne stranke za Kranjsko, sprejet na shodu strankinih zaupnikov /…/ v Ljubljani
»1. /…/ Končni smoter stranke je, da pribori narodu svobodno nacionalno življenje in kulturno blagostanje /…/, gospodarsko osamosvojitev in socialno pravičnost na podlagi enakopravnosti vseh stanov.
2. Stranka zahteva vsled tega kot temeljni postulat slovenskega naroda narodno avtonomijo, katere končni cilj bodi Zedinjena Slovenija in združitev s Hrvatsko. /…/«

Obkrožite črko pred izbrano politično stranko: A KATOLIŠKA NARODNA STRANKA · B NARODNO NAPREDNA STRANKA

10.1. Navedite letnico nastanka stranke.
10.2. Katera družbena skupina je sestavljala volilno bazo stranke?
10.3. Navedite programska izhodišča stranke.
10.4. Pojasnite, kakšno je bilo stališče stranke do jugoslovanskega vprašanja v času pred prvo svetovno vojno.""",
          ["(1) 10.1 – A: 1892; B: 1894",
           "(1) 10.2 – A, ena od: duhovščina; kmetje; obrtniki …; B, ena od: meščanstvo; vaški mogotci; izobraženci",
           "(1) 10.3 – A, dve od: enakopravnost Slovencev; življenje po katoliških načelih; boljši položaj kmetov in delavcev; "
           "socialno vprašanje; splošna in enaka volilna pravica …; B, dve od: narodna avtonomija / Zedinjena Slovenija; "
           "pravna država; gospodarski razvoj; strokovno organiziranje delavstva; skupno delo za narod; splošna neenaka "
           "volilna pravica …",
           "(1) 10.4 – A, ena od: trializem – južni Slovani naj dobijo enak status kot Avstrija in Ogrska …; B, ena od: "
           "neoilirizem; povezovanje z južnimi Slovani in Hrvati; sodelovanje avstro-ogrskih Slovanov …"]),
    ]),
    R("Razvoj slovenskega naroda v 20. stoletju", [
        Q(XX, 2, """Vihar prve svetovne vojne je leto dni po sarajevskem atentatu zajel tudi slovensko ozemlje.

Ko je Italija 2. avgusta 1914 objavila nevtralnost, ni pozabila omeniti, da bo /…/ zaščitila nacionalne interese in zahtevala ozemeljske kompenzacije. Po drugi strani pa je že 5. avgusta prišlo do prvih stikov med Italijo in antanto, v katerih je Italija okvirno postavila svojo ceno za vstop v vojno na strani antante.

11.1. Kakšna je bila »cena«, ki jo je Italija postavila za vstop v vojno na strani antante?
11.2. Pojasnite, zakaj je soška fronta sinonim za eno od najtežjih vojskovanj v prvi svetovni vojni.""",
          ["(1) 11.1 – Za vstop v vojno je zahtevala veliko ozemlja (obljubljenega z Londonskim sporazumom).",
           "(1) 11.2 – dva od: visokogorje; težke vremenske razmere; gradnja utrdb in kavern; ceste, mulatjere, žičnice, "
           "železnice za oskrbo (cesta na Vršič); ogromno žrtev …"]),
        Q(XX, 2, """Številni vojaki so bili med vojaškimi spopadi odpeljani v vojno ujetništvo.

Ko pa je izbruhnila vojna, se je začela drzna gradnja vojaške ceste čez prelaz Mojstrovka; vojaške oblasti so za delo pripeljale 12 000 ruskih vojnih ujetnikov /…/.

12.1. Kakšna je bila vloga vojnih ujetnikov na soški fronti?
12.2. Kateri spomenik na sliki 1 še danes spominja na njihovo vlogo v času prve svetovne vojne?""",
          ["(1) 12.1 – ena od: gradili so ceste in železnice (cesta čez Vršič); bili so delovna sila v kmetijstvu in obrti …",
           "(1) 12.2 – Ruska kapelica na Vršiču"],
          slika="Slika 1: spomenik ob cesti čez Vršič."),
        Q(XX, 2, """Med vojno so se začela prizadevanja za novo jugoslovansko državo. Poslanci dunajskega državnega zbora, povezani v Jugoslovanski klub, so jo predstavili v Majniški deklaraciji.

13.1. Kakšen je bil odziv Slovencev na Majniško deklaracijo?
13.2. Pojasnite, zakaj so Slovenci rešitev narodnega vprašanja v tem času videli v povezavi z južnoslovanskimi narodi habsburške monarhije.""",
          ["(1) 13.1 – ena od: deklaracijsko gibanje – zbiranje podpisov, shodi; podpora vojakov s front in vseh strank …",
           "(1) 13.2 – ena od: zaradi pritiska germanizacije; združeni bi dosegli več pravic; krepila se je jugoslovanska "
           "ideja …"]),
        Q(XX, 2, """Država SHS je imela številne probleme, zato so na podlagi krfske deklaracije ustanovili Kraljevino SHS. Pri reševanju si pomagajte s sliko 5 v barvni prilogi.

14.1. Navedite natančen datum nastanka Kraljevine SHS.
14.2. Kateri dve državi sta se združili v Kraljevino SHS?""",
          ["(1) 14.1 – 1. december 1918",
           "(1) 14.2 – Država SHS in Kraljevina Srbija (s Črno goro)"],
          slika="Slika 5 (barvna priloga): nastanek Kraljevine SHS."),
        Q(XX, 2, """Na mirovni konferenci v Parizu je bilo odločeno, da bo v Celovški kotlini izveden plebiscit. Pri reševanju si pomagajte s sliko 6 v barvni prilogi.

Po odprtju demarkacijske črte se je /…/ okrepila avstrijska propaganda, ki je poudarjala zgodovinsko navezanost Koroške na Avstrijo, /…/ gospodarsko odvisnost južne Koroške od centrov v osrednjem delu dežele /…/.

15.1. Razložite, kako je bila na podlagi mirovne konference razdeljena Celovška kotlina.
15.2. Pojasnite, zakaj so se Slovenci na plebiscitu odločili za Avstrijo.""",
          ["(1) 15.1 – Na cono A pod jugoslovansko in cono B pod avstrijsko upravo.",
           "(1) 15.2 – ena od: boljša avstrijska propaganda; Avstrija je bila naprednejša; slaba jugoslovanska zavzetost; "
           "tradicionalna navezanost in gospodarska odvisnost; obljuba manjšinskih pravic; strah pred srbskim militarizmom in "
           "unitarizmom …"],
          slika="Slika 6 (barvna priloga): določitev slovenskih meja leta 1920."),
        Q(XX, 2, """Vstop slovenskih dežel v novo državo je prinesel nove možnosti za ekonomski razvoj. Pri reševanju si pomagajte s sliko 7 v barvni prilogi.

16.1. Naštejte tri industrijske panoge, v katerih je bil slovenski delež najvišji.
16.2. Razložite, zakaj je nazadovala živilska industrija na slovenskem ozemlju.""",
          ["(1) 16.1 – tekstilna, železarska, papirna",
           "(1) 16.2 – zaradi hude konkurence kmetijskih pridelkov in surovin z juga države"],
          slika="Slika 7 (barvna priloga): delež slovenske industrije v jugoslovanski proizvodnji."),
        Q(XX, 3, """Po politični krizi v Kraljevini SHS je kralj Aleksander Karađorđević razpustil parlament, imenoval novo vlado in preimenoval državo v Kraljevino Jugoslavijo.

Povežite značilnosti posameznega obdobja države tako, da na črto v levem stolpcu vpišete ustrezno črko iz desnega stolpca: A Kraljevina SHS · B Kraljevina Jugoslavija

______ uzakonjen narodni unitarizem
______ oktroirana ustava
______ banovine
______ uvedena diktatura kralja
______ vidovdanska ustava
______ 33 administrativnih enot/oblasti""",
          ["(3) A; B; B; B; A; A"],
          dodatno=SEST),
        Q(XX, 1, """V letih med obema vojnama smo Slovenci dobili pomembne institucije.

Naslednje leto se je začela gradnja knjižnice /…/, ki je bila končana leta 1941 /…/. Stavbo /…/ je leta 1932 projektiral arhitekt Jože Plečnik /…/.

Katero še danes pomembno institucijo smo dobili Slovenci tik pred začetkom vojne?""",
          ["(1) Narodno in univerzitetno knjižnico (NUK)"]),
        Q(XX, 5, """Po kapitulaciji Kraljevine Jugoslavije leta 1941 so si nemški, italijanski in madžarski okupator razdelili tudi slovensko ozemlje. Pri reševanju si pomagajte s sliko 8 v barvni prilogi.

Okupatorji so uvajali vojno gospodarstvo in si prizadevali, da bi z zasedenih ali priključenih območij dobili čim več gmotnih dobrin za potrebe svojih vojskujočih se držav. /…/ nemški okupator si je prilastil gospodarsko razvitejša in tudi poljedelsko in vinogradniško najrodovitnejša območja. /…/ Tudi večina večjih premogovnikov je bila na nemškem zasedbenem območju.
Italijanskega okupatorja, ki ni dobil želenih trboveljskih revirjev, /…/ je zaradi pomanjkanja lesa in premoga v Italiji vsaj v začetku lahko tolažilo veliko gozdno bogastvo /…/.

Obkrožite črko pred izbranim okupatorjem: A NEMŠKI OKUPATOR · B ITALIJANSKI OKUPATOR

V obliki krajšega razmišljanja navedite dele slovenskega ozemlja, ki ga je zasedel izbrani okupator, razložite, kako je okupator izkoristil gospodarski potencial okupiranega ozemlja, pojasnite, kakšen je bil okupatorjev odnos do slovenskega jezika, navedite ukrepe, s katerimi se je okupator odzval na odporniško gibanje, in razložite kolaboracijo z izbranim okupatorjem.""",
          ["(1) zasedeno ozemlje – A: Gorenjska, Štajerska (Koroška, Posavje) – severni del; B: Dolenjska, Notranjska, Ljubljana, "
           "Bela krajina – Ljubljanska pokrajina",
           "(1) gospodarstvo – A, ena od: zaplemba premoženja; oboroževalna industrija; rudniki; prisilno delo in mobilizacija; "
           "nove tovarne (letalski deli, glinica in aluminij) …; B, ena od: izkoriščanje lesa; slabo izkoriščene kmetijske "
           "površine …",
           "(1) odnos do slovenščine – A, ena od: nasilna germanizacija; prepoved slovenščine v šolah in upravi; ponemčenje "
           "imen; uničevanje knjig …; B, ena od: postopna italijanizacija; dvojezičnost v uradih; pouk v slovenščini z "
           "obvezno italijanščino; dovoljeno kulturno delovanje in dvojezični tisk …",
           "(1) ukrepi proti odporu – dva od: internacija v taborišča; aretacije; streljanje talcev; požiganje vasi; (A) izgon "
           "Slovencev, vpoklic v nemško vojsko …",
           "(1) kolaboracija – A, ena od: sodelovanje v Ljubljanski pokrajini po 1943; Leon Rupnik predsednik pokrajinske "
           "uprave; Slovensko domobranstvo kot pomožna policija …; B, ena od: dovolili so vaške straže (MVAC), jih oborožili "
           "in se z njimi borili proti partizanom …"],
          slika="Slika 8 (barvna priloga): okupacija slovenskega ozemlja."),
        Q(XX, 2, """Takoj po okupaciji so se pojavile pobude za upor proti okupatorju, vendar sta imela revolucionarni in meščanski tabor glede tega različne poglede.

Proti okupatorju je treba vršiti neizprosno oboroženo akcijo.

Slovenci na zasedenem ozemlju naj mirno čakajo na navodila. Na pozive jugoslovanskih oblasti naj vsi Slovenci takoj store, kar je v njihovi moči, da bo vsako delo strnjeno in uspešno.

20.1. Pojasnite razliko med taboroma v odnosu do okupatorja.
20.2. Katera politična skupina je prevzela vodilno vlogo v boju proti okupatorju?""",
          ["(1) 20.1 – Revolucionarni tabor je hotel takoj začeti oborožen odpor, meščanski pa je čakal na navodila "
           "jugoslovanske vlade.",
           "(1) 20.2 – komunisti / Komunistična partija (Osvobodilna fronta)"]),
        Q(XX, 3, "Leta 1944 je že bilo mogoče slutiti konec vojne. Glavno breme pri osvoboditvi so nosile partizanske enote. "
                 "Pri reševanju si pomagajte s sliko 9 v barvni prilogi.\n\nObkrožite črke pred tremi pravilnimi trditvami.",
          ["(1) A", "(1) D", "(1) F"],
          slika="Slika 9 (barvna priloga): vojna na Slovenskem leta 1945.",
          izbire=["Partizanske enote so se ob pomoči zaveznikov preoblikovale v Jugoslovansko armado.",
                  "Glavna smer umikanja nemških in kvizlinških enot je bila v smeri Maribor–Šentilj.",
                  "Trst so osvobodile anglo-ameriške sile.",
                  "V sklepnih operacijah je bila 5. maja v Ajdovščini imenovana narodna vlada Slovenije.",
                  "Ljubljana je bila osvobojena v zadnjih dneh aprila 1945.",
                  "Nemške enote so se vdale pri Topolščici, po koncu vojne v Evropi."]),
        Q(XX, 1, "Takoj po drugi svetovni vojni se je v Sloveniji zamenjala oblast.\n\nPojasnite, kako so potekale prve "
                 "povojne svobodne volitve.",
          ["(1) ena od: opozicija ni sodelovala; nastopila je le Ljudska fronta; volili so s kroglicami v dve skrinjici (črna za "
           "nasprotnike); volile so lahko ženske; prihajalo je do nepravilnosti …"],
          slika="Slika 2: volilna propaganda."),
        Q(XX, 2, """Povojna Jugoslavija je imela od leta 1945 v imenu oznako »federativna«, a je bila prva povojna leta zelo centralizirana.

Minister zvezne vlade Edvard Kocbek je 27. februarja 1946 v svoj dnevnik zapisal:
»Tomaž Furlan je poslal najprej slovenski akt, ki so ga vrnili s pripombo: Službeni jezik srpski.«

23.1. Zakaj je Slovenijo motila centralizirana gospodarska politika?
23.2. Pojasnite, kakšen položaj je imel slovenski jezik v tem času.""",
          ["(1) 23.1 – ena od: Kot najrazvitejša republika je največ plačevala v zvezni proračun in iz njega dobila najmanj; "
           "centralizem je zaviral razvoj. …",
           "(1) 23.2 – ena od: Formalno je bila slovenščina uradni jezik, vendar je bila izrinjena iz vojske in osrednjih "
           "državnih uradov; napisi, plakati in podnapisi so bili v srbohrvaščini. …"]),
        Q(XX, 2, """Zaradi vedno večjih nesoglasij in nezmožnosti doseči v Jugoslaviji kakršenkoli dogovor, si je Demos za cilj zastavil osamosvojitev Slovenije. Pri reševanju si pomagajte s sliko 10 v barvni prilogi.

24.1. S katerim dogodkom so se Slovenci leta 1990 odločili za izstop iz Jugoslavije?
24.2. Pojasnite, kako je poskušala Jugoslavija preprečiti osamosvojitev Slovenije.""",
          ["(1) 24.1 – s plebiscitom",
           "(1) 24.2 – z oboroženim napadom JLA – desetdnevna vojna"],
          slika="Slika 3: mejni prehod Holmec po spopadih med slovenskimi silami in JLA (28. 6. 1991). Slika 10 (barvna "
                "priloga): osamosvojitev Slovenije."),
        Q(XX, 3, """Naštetim dogodkom dodajte ustrezno letnico: 1917, 1921, 1934, 1941, 1948, 1961.

______ prvo srečanje gibanja neuvrščenih v Beogradu
______ »čudež pri Kobaridu«
______ spor Jugoslavije z informbirojem
______ sprejetje vidovdanske ustave
______ ustanovitev Osvobodilne fronte slovenskega naroda (OF)
______ atentat na kralja Aleksandra Karađorđevića v Marseillu""",
          ["(3) 1961; 1917; 1948; 1921; 1941; 1934"],
          dodatno=SEST),
    ]),
]

RAZ2 = {
    1: "Prvi poljudnostrokovni časopis so bile Kmetijske in rokodelske novice; poučevale so kmete in obrtnike ter povezovale "
       "Slovence vseh dežel.",
    2: "Program Zedinjena Slovenija je zahteval slovenščino kot uradni in učni jezik; peticije je podpisalo malo ljudi, ker "
       "je prevladovala deželna zavest.",
    3: "Pravilne so A, C in D. Mohorjeva družba je nastala v Celovcu, licej je deloval že prej, zemljevid pa je izdal Peter "
       "Kozler.",
    4: "Na volitvah 1861 so se spopadli slovenski narodnjaki (konservativci) in nemški liberalci; Slovenci so izgubili, ker "
       "niso bili organizirani, volilni sistem pa je dajal prednost Nemcem.",
    5: "Prva slovenska založba je bila Slovenska matica (1864).",
    6: "V čitalnicah so prevladovali meščani in izobraženci; z njimi je slovenščina postala jezik družabnosti.",
    7: "Železnica je v Posavju pospešila premogovništvo, prinesla trgovino in industrijo, kmetom pa vzela zaslužek s "
       "prevozništvom.",
    8: "Vevče – papirnica (B), Ruše – kemična industrija (E), Tržič – Kozinova tovarna čevljev (A), Prebold – predilnica "
       "(F), Celje – emajlirana posoda (C), Dvor – železarstvo (D).",
    9: "Največ ljudi se je izselilo s Kranjske in Štajerske (po deležu tudi z Goriške), ker zadolžene in razdrobljene "
       "kmetije niso preživele prebivalcev.",
    10: "Primer za Narodno napredno stranko (1894): volivci so bili meščani in izobraženci, program narodna avtonomija in "
        "Zedinjena Slovenija, v jugoslovanskem vprašanju neoilirizem. Katoliška narodna stranka (1892): kmetje in duhovščina, "
        "katoliška načela, trializem.",
    11: "Italija je za vstop zahtevala ozemlja (Primorska, Dalmacija). Soška fronta je bila težka zaradi visokogorja, "
        "vremena in velikih žrtev.",
    12: "Ruski ujetniki so gradili cesto čez Vršič; nanje spominja Ruska kapelica.",
    13: "Slovenci so Majniško deklaracijo podprli z deklaracijskim gibanjem; v zvezi z južnimi Slovani so videli zaščito pred "
        "germanizacijo.",
    14: "Kraljevina SHS je nastala 1. decembra 1918 z združitvijo Države SHS in Srbije.",
    15: "Celovška kotlina je bila razdeljena na cono A in cono B; večina je glasovala za Avstrijo zaradi propagande, "
        "gospodarskih vezi in strahu pred srbskim centralizmom.",
    16: "Slovenski delež je bil največji v tekstilni, železarski in papirni industriji; živilska je nazadovala zaradi "
        "konkurence z juga.",
    17: "Kraljevina SHS: unitarizem, vidovdanska ustava, 33 oblasti (A); Kraljevina Jugoslavija: oktroirana ustava, "
        "banovine, kraljeva diktatura (B).",
    18: "Tik pred vojno je bila dokončana Plečnikova Narodna in univerzitetna knjižnica.",
    19: "Primer za nemškega okupatorja: zasedel je Gorenjsko in Štajersko, izkoriščal rudnike, industrijo in prisilno delo, "
        "slovenščino prepovedal, izganjal Slovence, streljal talce in požigal vasi; kolaboracija je bilo domobranstvo pod "
        "Rupnikom. Italijanski: Ljubljanska pokrajina, les, postopna italijanizacija, vaške straže.",
    20: "Komunisti in OF so zahtevali takojšen oborožen odpor, meščanski tabor pa je čakal; vodstvo so prevzeli komunisti.",
    21: "Pravilne so A, D in F. Nemci so se umikali proti Koroški (Ljubelj, Dravograd), Trst so osvobodili partizani, "
        "Ljubljana pa je bila osvobojena 9. maja.",
    22: "Na volitvah 1945 je nastopila le Ljudska fronta; volili so s kroglicami, prvič so volile ženske.",
    23: "Slovenija je kot najrazvitejša republika največ prispevala, slovenščina pa je bila izrinjena iz zveznih organov.",
    24: "Slovenci so se za samostojnost odločili na plebiscitu 1990; JLA je osamosvojitev poskušala preprečiti z vojno.",
    25: "Neuvrščeni 1961, Kobarid 1917, Informbiro 1948, vidovdanska ustava 1921, OF 1941, atentat 1934.",
}
