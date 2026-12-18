# Vzgoja predšolskega otroka, poklicna matura, spomladanski rok 2016 (P161-S310-1-1 in 1-2, 8. junij 2016). Naloge RIC, rešitve po
# navodilih za ocenjevanje P161-S310-1-3; razlage so naše. Do leta 2019 je izpit imel dve izpitni poli. Izbire A, B, C, Č so tu A–D.
LETO, ROK = 2016, "spomladanski"
DATUM = "sreda, 8. junij 2016"
MINUT = (30, 60)
TOCKE = (30, 40)
RIC = {
    "pola1": "https://www.ric.si/mma/p161-s310-1-1/2016101212453226/?m=1476269074",
    "pola2": "https://www.ric.si/mma/p161-s310-1-2/2016101212453305/?m=1476269075",
    "ocenjevanje": "https://www.ric.si/mma/p161-s310-1-3/2016101212453451/?m=1476269076",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

POLA1 = [
    M(KUR, "Kako se imenuje skupina otrok, v katero so vključeni otroci od 1. do 3. leta starosti?", ["Homogena skupina.", "Heterogena skupina.", "Kombinirana skupina.", "Mešana skupina."], "B",
      "Heterogena = otroci različnih starosti znotraj enega obdobja; homogena = istega letnika; kombinirana = obeh obdobij."),
    M(RAZ, "Altruizem je oblika vedenja, ki sodi v", ["proindividualne oblike vedenja.", "prosocialne oblike vedenja.", "agresivne oblike vedenja.", "empatične oblike vedenja."], "B", "Altruizem (pomoč drugim brez lastne koristi) sodi med prosocialne oblike vedenja, ki koristijo drugim."),
    M(PED, "Kakšno vzgojo so poudarjali v času socializma?", ["Individualno.", "Kolektivno.", "Izločevalno.", "Alternativno."], "B", "V socializmu je bila v ospredju kolektivna vzgoja, ki je poudarjala skupnost pred posameznikom."),
    M(RAZ, "Če otrok doživi preveč in premočne čustvene travme, se lahko pojavijo pomanjkanje apetita, driska, zaprtost, kožni izpuščaji in drugo. To imenujemo", ["biološka obolenja.", "psihološka obolenja.", "alergijska obolenja.", "psihosomatska obolenja."], "D", "Psihosomatska obolenja so telesni simptomi (driska, izpuščaji, izguba apetita), ki jih povzročajo duševne obremenitve."),
    M(PED, "Katera skupina otrok NE sodi med skupine otrok s posebnimi potrebami?", ["Introvertni otroci.", "Otroci z govornimi motnjami.", "Gibalno ovirani otroci.", "Slepi in slabovidni otroci."], "A",
      "Introvertiranost je osebnostna lastnost, ne posebna potreba."),
    M(PED, "Vzgojiteljica je otrokom podala novo vsebino s področja jezika s pomočjo razlage. Kam uvrščamo razlago?", ["Med didaktične oblike.", "Med didaktično metodologijo.", "Med didaktične metode.", "Med didaktična načela."], "C", "Razlaga je didaktična metoda (besedna metoda), ne oblika ali načelo."),
    M(ZDR, "Med strupene spomladanske cvetnice sodi:", ["teloh.", "marjetica.", "trobentica.", "vijolica."], "A", "Teloh je strupena spomladanska cvetlica (vsebuje srčne glikozide), zato otroke opozorimo, naj ga ne trgajo in ne nesejo v usta."),
    M(PED, "Kako imenujemo metodo socialnega učenja, kjer otroka učimo, da zmore in zna ter da so napake popravljive?", ["Metoda spodbujanja.", "Metoda navajanja.", "Metoda preprečevanja.", "Metoda seznanjanja."], "A", "Pri metodi spodbujanja krepimo otrokovo samozaupanje: povemo mu, da zmore, in da so napake del učenja."),
    M(KUR, "Za kaj se zavzemata načelo enakih možnosti in upoštevanja različnosti med otroki ter načelo multikulturalizma?", ["Za financiranje vrtcev iz javnih sredstev.", "Za enakost pravic vseh, ki so udeleženi v vzgojnem procesu.", "Za vzgojo in izobraževanje po posameznih področjih po kurikulumu.", "Za enakovrednost pogojev za optimalni razvoj vsakega otroka."], "B",
      "Po ključu RIC B. Odgovor D je vsebinsko blizu, a RIC ga ni priznal."),
    K(KUR, 7, "DA ali NE? (1) Področje dejavnosti Jezik je v drugem starostnem obdobju pomembnejše kot v prvem. (2) Za humaniste je bil vzgojni cilj vsestransko izobražen človek, usmerjen v sedanjost. "
      "(3) Mize v igralnici po vsakem obroku razkužimo. (4) Otrokove pravice so pravice otrok od rojstva do polnoletnosti. (5) Novorojenčki že imajo razvit dolgoročni spomin. "
      "(6) Vrtec mora biti nadomestilo za družino. (7) Območje bližnjega razvoja je pojem, ki ga je v svoji teoriji razvil Bruner.",
      "(1) NE, (2) DA, (3) NE, (4) DA, (5) DA, (6) NE, (7) NE",
      "(1) vsa področja so enakovredna. (3) mize po obroku očistimo; razkužujemo ob epidemiji. (6) vrtec družino dopolnjuje, ne nadomešča. (7) avtor je Vigotski."),
    K(RAZ, 1, "Ko si mladi začno zastavljati vedno več vprašanj o sebi in svojem življenju, imenujemo to kriza ___.", "identitete", ""),
    K(RAZ, 2, "V prvih mesecih otrokovo pozornost najbolj pritegnejo ___. Pozornost se razvija od široke osredotočenosti k ___.",
      "koti, kontrasti, robovi figur, človeški obraz, glasni in barviti predmeti; selektivnemu izbiranju informacij in ignoriranju nebistvenih", ""),
    K(KUR, 2, "Program, ki v vrtcu traja 4–6 ur, se imenuje ___. Program, ki v vrtcu traja 6–9 ur, pa se imenuje ___.", "poldnevni; dnevni (celodnevni)", ""),
    K(RAZ, 2, "Priprava na razvoj hoje je ___, ki se pojavi okrog 6. meseca starosti. Tej stopnji sledi ___.", "plazenje (lazenje); stoječi položaj (vstajanje, hoja ob opori)", ""),
    K(ZDR, 2, "Ustrezno igrišče ima ___ in ___ senco. Drevesa, ki rastejo na igrišču, ne smejo biti ___.", "ograjo in naravno (umetno) senco; strupena (bodičasta, nevarna)", ""),
    K(RAZ, 2, "Navedite dve prednosti prečnega raziskovanja v razvojni psihologiji.",
      "Dve od: krajši čas, cenejše, vzorec se ne zmanjša (ni osipa), pripomočki ne zastarajo, hitreje pridemo do rezultatov.", "Prečno = različne starostne skupine ob istem času."),
    K(ZDR, 1, "Navedite štiri elemente, ki jih najdete na steni ustrezno opremljene igralnice.",
      "Štiri od: termometer, ogledalo, pano, obloga, vtičnice (zaščitene), umivalnik, oglasna deska, likovni izdelki, dekoracija.", ""),
    K(PED, 1, "Vzgojiteljica načrtuje dnevne aktivnosti. Navedite štiri elemente dnevne skice dela.",
      "Štiri od: okvirna opredelitev vodenih in spontanih dejavnosti; telesnogibalne dejavnosti; delovne, kulturne in higienske naloge; sodelovanje s starši in zunanjimi sodelavci; učne metode; učne oblike; cilji.", ""),
    K(RAZ, 1, "Pojasnite pojem pasivna pozornost.", "Nehotena pozornost, ki jo pritegnejo barviti, glasni in premikajoči se dražljaji.", ""),
]

POLA2 = [
    S("Maja z alergijskimi izpuščaji", [ZDR], "Oče pripelje Majo v vrtec z drobnimi rdečkastimi izpuščaji in pokaže zdravniški izvid, da so alergijskega izvora. Vzgojiteljica jo sprejme.", [
        P(1, "Ovrednotite vzgojiteljičino ravnanje.", "Ravnala je ustrezno, ker alergijski izpuščaji niso nalezljivi ne zanjo ne za druge otroke.",
          "Odgovor brez utemeljitve 0 točk."),
        P(2, "Navedite tri alergene in opišite odziv telesa na enega izmed njih.",
          "Tri od: pršice, cvetni prah, laktoza (mleko), gluten, jajca, strup čebel in os, jagode, citrusi. Odziv npr.: prehranska alergija – drobni izpuščaji po telesu; cvetni prah – kihanje, smrkanje, solzenje; "
          "čebelji pik – otekanje dihalnih poti, dušenje (anafilaktični šok).",
          "Trije alergeni in en odziv 2 točki; samo trije ali en z odzivom 1."),
        P(1, "Naštejte štiri primere, ko vzgojiteljica otroka zjutraj ne sme sprejeti v skupino.",
          "Štiri od: gnojni izcedek iz oči ali ran, nealergijski izpuščaji, lajajoč kašelj, bruhanje ali driska, uši, povišana temperatura, močne bolečine.", ""),
    ]),
    S("Obutev v vrtcu", [ZDR], "Na roditeljskem sestanku vzgojiteljica opozori starše na ustrezno obutev otrok.", [
        P(2, "Navedite in opišite štiri značilnosti ustrezne obutve v igralnici.",
          "Štiri od: ustrezna velikost (ne boli); nedrseč podplat (prepreči zdrse); nepremočljiv podplat (suhe noge ob politju); naravni material (koža diha); stabilni copati (opora, manj spotikanja).",
          "Štiri z opisom 2 točki; štiri brez opisa ali tri/dve z opisom 1."),
        P(1, "Navedite dve prednosti preobuvanja otrok v copate.",
          "Dve od: manj umazanije, preprečevanje okužb, boljše počutje, manj potenja nog, higienske navade, samostojnost.", ""),
        P(1, "Ali lahko starši vstopijo v igralnico, ko pridejo po otroka? Odgovor utemeljite.",
          "Ne, ker prinesejo umazanijo in povečajo možnost okužb ter zmotijo delo v skupini.", "Mišljeno je vstopanje v čevljih."),
    ]),
    S("Ema na vrhu stopnic", [RAZ], "Desetmesečna Ema se je začela plaziti. Priplazi se do stopnic, ki vodijo navzdol, in se kljub temu da ni zaščite ustavi in nelagodno premika.", [
        P(1, "Katera značilnost v razvoju zaznavanja je Emi omogočila, da se ni odplazila po stopnicah?", "Globinski vid (zaznavanje globine, strah pred globino).", ""),
        P(3, "Opišite tri značilnosti razvoja vida pri dojenčkih.",
          "Tri od: vid je ob rojstvu najmanj razvito čutilo; ostrina je omejena (vidijo megleno); zaznajo gibanje in sledijo premikajočim se predmetom; ostrina odraslega med 2. in 3. letom; "
          "barve do 2. meseca slabo razločijo, pri 3 mesecih ločijo osnovne; raje gledajo obraze, kontraste in vzorce.", "Vsaka značilnost z opisom 1 točka."),
        P(3, "Opišite tri dejavnosti, s katerimi lahko spodbujamo razvoj zaznavanja pri dojenčkih in malčkih.",
          "Tri od: vid (vzorci, barve, svetlo-temno, približevanje predmetov); sluh (različna glasba, zvoki, glasbila, petje, glasen in tih govor); tip (tipalna vrečka, različni materiali); "
          "okus in vonj (vonjanje cvetlic in začimb, pokušanje hrane).", "Vsaka dejavnost z opisom 1 točka."),
    ]),
    S("Kohlbergova teorija", [RAZ], "Lawrence Kohlberg je avtor ene osrednjih teorij o razvoju moralnega presojanja.", [
        P(3, "S primerom vedenja odrasle osebe ponazorite drugo stopnjo moralnega presojanja po Kohlbergu. Stopnjo tudi poimenujte.",
          "Konvencionalna stopnja. Primer: Boštjan ne prekorači omejitve hitrosti, ker je to prepovedano s predpisi in grozi kazen; ali Andreja ne kliče prijateljev s službenega telefona, ker »kam bi prišli, če bi vsi to počeli« in jo skrbi mnenje sodelavk.",
          "Ime in primer 3 točke, samo primer 2, samo ime 1."),
        P(2, "Opišite dve pomanjkljivosti Kohlbergove teorije.",
          "Dve od: podcenjuje starost, pri kateri otroci presežejo egocentrizem; velja le za zahodno kulturo, čeprav je trdil, da je univerzalna; podcenjuje moralno presojanje v kolektivističnih kulturah; v vzorcu so bili samo dečki.", ""),
    ]),
    S("Pogovor v vrtcu", [PED], "Vzgojiteljica se med dejavnostmi veliko pogovarja z otroki in spodbuja pogovor kot obliko socialne interakcije in reševanja konfliktov.", [
        P(2, "Kateri del pedagoškega procesa je opisan in kaj je zanj značilno?",
          "Komunikacija (sporazumevanje): proces, v katerem vsi udeleženci sprejemajo, pošiljajo in interpretirajo sporočila; interakcija med oddajnikom in prejemnikom.", ""),
        P(2, "Naštejte štiri stebre (elemente), ki predstavljajo temelj tega procesa, in za vsakega navedite po en primer.",
          "Sočutna odrasla oseba (vzgojiteljica, starš); pozorno poslušanje (gledamo v oči, prikimamo); prepoznavanje neverbalne komunikacije (mimika, gibi rok); pozitivna sporočila (jaz-sporočila, »rad bi, da mi pomagaš«).",
          "Štirje s primeri 2 točki; štirje brez primerov ali trije/dva z dvema primeroma 1."),
    ]),
    S("Montessori ali javni vrtec", [KUR, PED], "Starši bi dveletno Nino radi vpisali v vrtec; odločajo se med Montessori in javnim vrtcem v bližini doma.", [
        P(1, "Zapišite štiri predloge, kje lahko dobijo starši informacije o javnih in zasebnih vrtcih v Sloveniji.",
          "Štiri od: splet, Zakon o vrtcih, publikacija vrtca, oglasne deske, občina, mediji.", ""),
        P(2, "Navedite štiri razlike med tema dvema vzgojnima konceptoma (vrtcema).",
          "Štiri od: vloga vzgojitelja, pogled na otroka, stik z okoljem, vzgojno-filozofska izhodišča, cilji, financiranje, ustanovitelj, strokovni temelji.", "Štiri 2 točki, tri ali dve 1."),
        P(3, "V dveh opisih ovrednotite pomen vrtcev v Sloveniji za otrokov razvoj.",
          "Dva od: upoštevanje načel Kurikula (demokratičnost, pluralizem, izbira, odpiranje v okolje); dvig kakovosti življenja; konkurenčnost; ustvarjanje pogojev za optimalni razvoj; pomoč staršem pri skrbi za otroka.",
          "Dva z opisom 3 točke, dva in en opis 2, samo dva 1."),
    ]),
    S("Zajtrk malčkov", [ZDR, PED], "V oddelku prvega starostnega obdobja (2–3 leta) bodo imeli zajtrk.", [
        P(2, "Kako naj poteka priprava na zajtrk? Navedite štiri elemente.",
          "Štiri od: dovolj časa za prehod k umivanju rok; prijetno vzdušje; spodbujanje samostojnosti in sodelovanja pri pripravi miz; umiritev (glasba, pesem, pravljica); čiste mize; prezračen prostor.", "Štirje 2 točki, trije 1."),
        P(3, "Pojasnite vlogo vzgojiteljice pri poteku zajtrka. Navedite pet elementov.",
          "Upošteva izbiro (količina, vrsta hrane); omogoči dovolj časa in prijetno vzdušje; navaja na kulturo pri mizi; spodbuja sodelovanje pri pospravljanju; navaja na samostojno hranjenje in pokušanje; je vzoren zgled.",
          "Pet s pojasnilom 3 točke, štirje 2, trije ali pet brez pojasnila 1."),
    ]),
    S("Načelo uravnoteženosti", [KUR], "Vzgojiteljica mora upoštevati tudi načelo uravnoteženosti.", [
        P(2, "Pojasnite pomen tega načela z vidika načrtovanja izvedbenega kurikula oddelka.",
          "Pri načrtovanju na ravni oddelka uravnoteži dejavnosti z vseh področij (gibanje, jezik, umetnost, družba, narava, matematika) in tako vsem otrokom omogoči razvoj na telesnem, spoznavnem, govornem in socialno-čustvenem področju.",
          "Pomen z razlago 2 točki, samo pomen 1."),
        P(3, "Pojasnite tri elemente pri načrtovanju dejavnosti, s katerimi vzgojiteljica v skladu s tem načelom omogoča učenje in napredek posameznemu otroku.",
          "Upošteva individualne razvojne značilnosti (tempo, zanimanja, zmožnosti, znanje); dejavnosti spodbujajo razvoj na vseh področjih; omogoči poglobljen razvoj na področjih, ki otroka posebej zanimajo; "
          "upošteva različne vidike telesnega in duševnega razvoja.", ""),
    ]),
]
