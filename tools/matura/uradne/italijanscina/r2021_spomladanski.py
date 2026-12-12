# Italijanščina, spomladanski rok 2021 (M211-221-1-1/2/3 osnovna, M211-222-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M211-221-1-4 (s transkripcijama posnetkov); razlage so naše.
LETO, ROK = 2021, "spomladanski"
DATUM = "ponedeljek, 14. junij 2021"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m211-221-1-1-pdf/2021101409035454/?m=1634195034", 2: "https://www.ric.si/mma/m211-221-1-2-pdf/2021101409035487/?m=1634195034", 3: "https://www.ric.si/mma/m211-221-1-3-pdf/2021101409035458/?m=1634195034"},
    "VR": {1: "https://www.ric.si/mma/m211-222-1-1-pdf/2021101409035490/?m=1634195034", 2: "https://www.ric.si/mma/m211-222-1-2-pdf/2021101409035528/?m=1634195035", 3: "https://www.ric.si/mma/m211-222-1-3-pdf/2021101409035512/?m=1634195035"},
    "ocenjevanje": "https://www.ric.si/mma/m211-221-1-4-pdf/2021101409035480/?m=1634195034",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2021101815080374",
}
TOCKE = {("OR", 1): 55, ("OR", 2): 21, ("OR", 3): 35, ("VR", 1): 55, ("VR", 2): 21, ("VR", 3): 35}

VIRI = {
    "Gli uccelli marini che mangiano plastica rischiano la vita": ("Adattato da: nationalgeographic.it, 3/8/2020, Stephen Leahy",
        "Raziskava o vplivu plastike na zdravje mladičev morske ptice (berta piedicarnicini) na otoku Lord Howe."),
    "Pasqua in relax": ("Adattato da: hotelfedericoenna.it",
        "Zloženka hotela Federico II v Enni: velikonočni paket s polnim penzionom, wellness, pogoji, popusti in pravila centra dobrega počutja."),
    "Le origini dell’eroe dell’Isola che non c’è": ("Adattato da: focusjunior.it, 10/7/2020, Niccolò De Rosa",
        "Kako je J. M. Barrie ustvaril Petra Pana. Besede v oklepajih so ob vrzelih."),
    "11enne scappa di casa e vive per 6 giorni all’Ikea": ("Adattato da: quotidiano.net, 27/6/2020",
        "Kitajski deček, ki je šest dni živel v trgovini Ikea. Glagoli v oklepajih so ob vrzelih."),
    "Il plurale": ("Testo della prova", "Posamezne povedi, v katerih je treba besede v oklepajih postaviti v množino."),
    "Dare del tu": ("Testo della prova", "Dve kratki izjavi v vikanju, ki ju je treba prenesti v tikanje."),
    "Divertimenti nella Roma antica: giochi e spettacoli": ("Adattato da: doc.studenti.it, 9/3/2020",
        "Besedilo o gladiatorskih igrah v starem Rimu: izvor, prizorišča, potek dneva v areni, gladiatorji."),
    "Gli studenti degli atenei italiani: obbligati a stare in famiglia": ("Adattato da: corriere.it, 14/7/2020, Daniela Polizzi e Simona Ravizza",
        "Članek o pomanjkanju študentskih domov v Italiji, z grafom o študentih vozačih."),
    "Da solo in piazza per difendere il clima": ("Adattato da: ilgiornale.it, Emanuela Carucci e lastampa.it, Michela Tamburrino, 28/9/2019",
        "Dvanajstletni Potito, ki je sam protestiral za podnebje na trgu svoje vasi. Glagoli v oklepajih so ob vrzelih."),
    "Australia – ad appiccare l’incendio non è sempre l’uomo": ("Adattato da: goaustralia.it, 17/3/2020",
        "Ptice ujede, ki v Avstraliji raznašajo ogenj. Manjka po ena beseda."),
    "Bibliocabine": ("Adattato da: siviaggia.it, 18/8/2020", "Telefonske govorilnice v Luganu, spremenjene v knjižnice. Za vsako vrzel so štiri možnosti."),
    "Traduzione": ("Testo della prova", "Dve slovenski povedi za prevod v italijanščino."),
    "Il galateo di ieri e di oggi": ("Il pescatore di perle, raiplayradio.it, 15/8/2020, Carlo Albertazzi",
        "Intervju s strokovnjakinjo za bonton Barbaro Ronchi della Rocca o odnosih med moškim in žensko ter o oblačenju v gledališču."),
    "Parole in corso: vaccino e quarantena": ("repubblica.it, 6/7/2020, Stefano Massini",
        "Izvor besed cepivo (Edward Jenner in kravje koze) in karantena (Dubrovnik v 14. stoletju)."),
}

GALATEO = MIS("Il galateo di ieri e di oggi", [
    ("Si è dovuto aspettare fino al 16º secolo per avere il primo galateo scritto.", "V", "Della Casa, »edito a metà del 1500«."),
    ("Secondo il galateo, nel mondo del lavoro non ci sono distinzioni fra i due sessi.", "V", "»Sul piano del lavoro assolutamente vanno dimenticate le differenze«."),
    ("Sul posto di lavoro si deve dare la precedenza", ["alla collega donna.", "al collega uomo.", "a chi è più anziano.", "a chi è più giovane."], "C",
     "Mlajši upočasni korak, da gre starejši naprej."),
    ("Secondo il galateo tradizionale nella vita privata in un locale pubblico entra prima", ["l’uomo.", "la donna."], "A",
     "»l’uomo entra per primo e fa strada alla compagna«."),
    ("Nel caso si tratti di coppie dello stesso sesso nel locale pubblico entra per primo chi ___.", "invita / paga", "»chi invita … entra per primo«."),
    ("Il giornalista esprime contentezza per il numero di giovani che frequentano il teatro e l’opera.", "V", "»per fortuna … grazie a dio«."),
    ("Molti giovani vanno a teatro vestiti in modo sportivo perché non possono permettersi l’abbigliamento adatto.", "F", "»Non è che … siano poveri«."),
    ("Secondo Barbara Ronchi gli italiani credono che i vestiti molto costosi vadano bene per ogni occasione.", "V",
     "»ci pare di essere adatti a qualunque ambiente«."),
    ("Indossare un vestito firmato Pinco Pallino vuol dire indossare",
     ["un vestito molto elegante.", "un vestito confezionato da uno stilista famoso.", "un vestito prodotto in Italia.", "un vestito di marca falso."], "B",
     "//Pinco Pallino// = kdorkoli; tu ime znane znamke."),
    ("Qual è l’abbigliamento adatto per un uomo che va all’opera?", "Giacca e cravatta. / Abbigliamento elegante.", "»sono in giacca e cravatta«."),
    ("Barbara Ronchi della Rocca crede che specificare il dress code sugli inviti sia maleducato.", "F", "»non è antidemocratico … rispetto del luogo«."),
], navodilo="Nell’intervista con Barbara Ronchi della Rocca sentirete parlare di buone maniere e di come comportarsi nel rapporto uomo-donna. Segnate se "
   "l’affermazione è vera (V) o falsa (F), cerchiate la risposta giusta, completate le frasi o rispondete con risposte brevi.")

OR = {
    1: {
        "A": [
            MIS("Gli uccelli marini che mangiano plastica rischiano la vita", [
                ("La nuova ricerca … studia le condizioni di salute degli animali che, pur avendo ingerito la plastica, non ___.", "sono morti / muoiono",
                 "»effetti non letali della plastica su animali ancora in vita«."),
                ("Gli uccelli che hanno ingerito la plastica hanno comportamenti strani.", "F", "Ptica je lahko videti zdrava; o čudnem vedenju ni govora."),
                ("In quale parte dell’Australia si trova l’isola di Lord Howe:", ["est", "ovest", "sud", "nord"], "A", "»al largo della costa orientale«."),
                ("In quale tipo di habitat naturale passa la maggior parte della sua vita la berta piedicarnicini?", "Sul mare. / In acqua.",
                 "Na kopno gre le gnezdit."),
                ("Di che cosa si nutre la berta piedicarnicini?", "Di pesci e calamari.", "»a caccia di pesci e calamari«."),
                ("Di quanto aumentano annualmente i rifiuti di plastica negli oceani?", "Di 8-9 milioni di tonnellate.", "Podatek v besedilu."),
                ("I piccoli mangiano anche la plastica perché gliela dà la mamma.", "V", "Odrasli zmotno hranijo mladiče s plastiko."),
                ("Dove finiscono le sostanze velenose della plastica che si trovano nello stomaco degli uccelli?", "Nel sangue.", "»nel flusso sanguigno«."),
                ("Quale … corrisponde al significato di «stomaco stipato di plastica»?",
                 ["Stomaco privo di plastica.", "Stomaco avvelenato dalla plastica.", "Stomaco strapieno di plastica.", "Stomaco deformato dalla plastica."], "C",
                 "//Stipato// = natlačen."),
                ("Come sono riusciti i ricercatori a contare i pezzi di plastica ingeriti dagli uccelli?", "Svuotando lo stomaco. / Usando una tecnica non invasiva.",
                 "»Per svuotare lo stomaco … hanno usato una tecnica sicura e non invasiva«."),
                ("Alcuni esemplari di uccelli sono stati portati nelle strutture adeguate per fare dei controlli.", "F", "V laboratorij so odpeljali le vzorce krvi."),
                ("La plastica ingerita fa diminuire il peso degli uccelli.", "V", "»una massa corporea ridotta«."),
                ("Quali parti del corpo degli uccelli non si sviluppano in modo naturale per colpa della plastica?", "Ali, testa e becco.",
                 "Potrebni so vsi trije podatki."),
                ("Quale organo subisce gli effetti dannosi della plastica contenuta nello stomaco?", "I reni.", "Sečna kislina povzroča okvaro ledvic."),
                ("Perché gli uccelli marini sono attratti dalla plastica?", "Perché ha un buon odore.", "»ha un buon odore«."),
            ]),
            MIS("Pasqua in relax", [
                ("A quale festività si riferisce il volantino?", "Alla Pasqua.", "»Pasqua in relax«."),
                ("In quale città si trova il Federico II Palace Hotel?", "A Enna.", "Via Verdi 45, Enna."),
                ("Quali pasti sono inclusi nel prezzo del pacchetto proposto?", "Colazione, pranzo e cena.", "Polni penzion."),
                ("Le bevande sono comprese nel prezzo del pacchetto.", "V", "»bevande incluse«."),
                ("Quale struttura esterna partecipa all’offerta dell’albergo Federico II?", "Il Sicilia Outlet Village.", "Darilna kartica One Day Card."),
                ("Il percorso benessere comprende anche un massaggio manuale.", "F", "Masaža je le hidromasaža v bazenu."),
                ("Quanto si paga al giorno l’uso del lettino per i neonati?", "10 euro.", "»culla o letto aggiunto € 10 al giorno«."),
                ("Nell’albergo gli amici a quattro zampe non sono i benvenuti.", "V", "»Non sono ammessi animali di nessun tipo e taglia«."),
                ("Il centro benessere è a disposizione degli ospiti tutti i giorni della settimana.", "F", "Odprt je od sobote do torka."),
                ("Il cliente può usare gratuitamente il Kit Spa del Centro Benessere.", "V", "Plača se kavcija 20 €, ki se ob vrnitvi stornira."),
                ("Nel centro benessere bisogna indossare la ___.", "cuffia", "»È obbligatorio l’uso della cuffia«."),
            ], navodilo="Osservate attentamente il contenuto di questo depliant. Rispondete con risposte brevi, segnate se l’affermazione è vera (V) o "
               "falsa (F) oppure completate le frasi."),
        ],
        "B": [
            VRZ("Le origini dell’eroe dell’Isola che non c’è", [
                ("ottenne fama e (1) ___ (ricco)", "ricchezza", "Samostalnik: bogastvo."),
                ("segnato dalla (2) ___ (scomparire) prematura del padre", "scomparsa", "Samostalnik: smrt, izginotje."),
                ("L’(3) ___ (ispirare) per il personaggio", "ispirazione", "Samostalnik: navdih."),
                ("una delle figure (4) ___ (letteratura) più celebri", "letterarie", "Pridevnik ž. sp. množ."),
                ("La prima storia che l’autore dedicò (5) ___ (intero) a Peter", "interamente", "Prislov."),
                ("fu uno spettacolo (6) ___ (teatro)", "teatrale", "Pridevnik."),
                ("vista l’ottima (7) ___ (rispondere) del pubblico", "risposta", "Samostalnik: odziv."),
            ], vrsta="lessico"),
            GL("11enne scappa di casa e vive per 6 giorni all’Ikea", [
                ("il giovane cinese Peng Yijan (1) ___ (vivere) 6 giorni", "ha vissuto / è vissuto / avrebbe vissuto / sarebbe vissuto",
                 "Passato prossimo; ker gre za poročanje, RIC sprejme tudi pogojnik."),
                ("finché la polizia non l’(2) ___ (ritrovare)", "ha ritrovato", "Passato prossimo."),
                ("perché anche quel giorno non (3) ___ (fare) i compiti", "aveva fatto", "Pred kaznijo → trapassato."),
                ("e poi (4) ___ (darsi) alla fuga", "si è dato", "Povratni glagol."),
                ("Il ragazzino è sopravvissuto (5) ___ (mangiare)", "mangiando", "Gerundij."),
                ("per quasi una settimana (6) ___ (dormire)", "ha dormito", "Passato prossimo."),
                ("la possibilità che Peng (7) ___ (nascondersi) nel grande magazzino", "si nascondesse / si fosse nascosto", "Congiuntivo v odvisniku."),
                ("Ieri finalmente il ragazzino (8) ___ (ritrovare)", "è stato ritrovato", "Trpnik."),
                ("dove (9) ___ (ricevere) subito un trattamento", "ha ricevuto", "Passato prossimo."),
                ("Nei prossimi giorni (10) ___ (rimanere) sotto osservazione", "rimarrà", "Futuro semplice."),
            ]),
            VRZ("Il plurale", [
                ("Boris Cavazza è stato molto bravo a recitare (1) ___ (quello)", "quei", "//Quello// pred //l// → množina //quei//."),
                ("lunghi (2) ___ (monologo)", "monologhi", "//-logo// → //-loghi// (pri predmetih)."),
                ("ho preso ben dieci (3) ___ (paio) di calzini", "paia", "Nepravilna množina ž. sp."),
                ("supera di ben 16 (4) ___ (mille)", "mila", "//Mille// → //mila//."),
                ("(5) ___ (euro)", "euro", "Nespremenljiv samostalnik."),
                ("(6) ___ (L’uovo) à la coque", "Le uova", "Nepravilna množina ž. sp.; obe besedi morata biti pravilni."),
            ], vrsta="besede", navodilo="Completate con la forma plurale delle parole tra parentesi.", poglavja=["samostalnik_pridevnik_it"]),
            VRZ("Dare del tu", [
                ("Sig. Franchi, mi ripari questa macchina! ⇒ Guido, (1) ___ questa macchina!", "riparami", "Velelnik za //tu// z zaimkom na koncu."),
                ("Lo faccia quanto prima, per favore! ⇒ (2) ___ quanto prima, per favore!", "fallo", "//Fa’// + //lo// → podvojeni soglasnik."),
                ("Ma la smetta, signora! ⇒ Ma (3) ___ Anna!", "smettila", "//Smetti// + //la//."),
                ("Non mi faccia perdere tempo ⇒ Non (4) ___ perdere tempo", "farmi / mi far(e)", "Zanikani velelnik za //tu//: //non// + nedoločnik."),
                ("e pensi agli affari suoi! ⇒ e (5) ___ agli affari", "pensa", "Velelnik za //tu//."),
                ("agli affari (6) ___!", "tuoi", "Svojilni pridevnik za //tu//."),
            ], vrsta="besede", navodilo="Trasformate le seguenti frasi dando del «tu».", poglavja=["zaimki_it"]),
        ],
    },
    2: {
        "A": [GALATEO],
        "B": [
            MIS("Parole in corso: vaccino e quarantena", [
                "##Parte prima",
                ("In quale secolo c’è stata l’epidemia del vaiolo?", "18º sec.", "Leta 1796."),
                ("Edward Jenner era", ["americano.", "inglese.", "australiano."], "B", "»un medico britannico«."),
                ("Le persone che lavoravano con le vacche prendevano una forma di vaiolo meno forte.", "V", "»una forma di vaiolo più debole«."),
                ("Chi aveva il vaiolo dei bovini non prendeva il vaiolo che colpiva l’uomo.", "V", "»non contraevano l’altra forma«."),
                ("Jenner ha estratto il vaccino dal sangue di un bambino infetto.", "F", "Iz mehurčka goveda; cepil je otroka."),
                ("La parola vaccino deriva dalla parola vacca.", "V", "»vaiolo vaccino, cioè delle vacche«."),
                "##Parte seconda",
                ("L’epidemia del 14º secolo ha colpito soprattutto l’Europa dell’est.", "F", "»su tutto l’occidente«."),
                ("Oggi la città di Ragusa si chiama ___.", "Dubrovnik", "»era Ragusa, oggi si chiama Dubrovnik«."),
                ("La legge prevedeva che chi veniva dal mare doveva aspettare ___ giorni prima di entrare in città.", "30", "»per un periodo di trenta giorni«."),
                ("L’isolamento in barca si è prolungato di ___ giorni a causa dei problemi legati alla quarantena.", "10", "Iz 30 je nastalo 40 dni."),
            ]),
        ],
    },
    3: [
        PIS("E-mail", "Durante l’estate lavori nell’ufficio amministrativo di un’agenzia che organizza eventi culturali nella tua città. Il prossimo mese "
            "si terrà la Fiera del Libro alla quale è stata invitata Valentina D’Urbano, una giovane scrittrice italiana. Rispondi alla email di Valentina "
            "tenendo in considerazione le informazioni incluse nel tuo messaggio e il tuo commento.\n\n«Salve, ringrazio nuovamente del cortese invito. Vi "
            "informo che arriverò alla stazione ferroviaria di Trieste venerdì 14 alle 10.30 con un treno da Roma Termini. Spero che qualcuno possa venire "
            "a prendermi perché pare che non ci siano linee dirette tra Trieste e Ljubljana. Inoltre, vorrei sapere su quali argomenti devo parlare alla "
            "presentazione del mio libro. Come sarà il pubblico che assisterà alla presentazione? Quanto tempo ho a disposizione? A presto! Valentina»", [
                "Gre Mateja. Napiši vse potrebne informacije zato, da se bosta lahko spoznali na postaji.",
                "Vprašaj, koliko časa bo v Ljubljani in če potrebuje našo pomoč pri organizaciji bivanja.",
                "Odgovori na njena vprašanja o temah predstavitve, občinstvu in času.",
            ], "120–150", [
                "## Načrt",
                ("Nagovor: //Gentile signora D’Urbano,// – vikanje.", "Formalno pismo agencije."),
                ("Prevoz: //A prenderLa verrà la mia collega Mateja …// in kako jo bo prepoznala (oblačila, napis).", "Pripomba A1."),
                ("Predstavitev: teme (roman, pisanje), občinstvo (dijaki, študenti italijanščine), trajanje.", "Njena tri vprašanja."),
                ("Vprašanje o dolžini bivanja in pomoči pri nastanitvi.", "Pripomba A2; //Le serve aiuto per …?//"),
                ("Pozdrav: //Cordiali saluti//.", "Preštej besede (120–150)."),
            ], 15),
        TEMA("Scrivi un tema di 220–250 parole, scegliendo uno dei seguenti titoli:", [
            "**Avere tanti amici sui social è come essere ricchi a Monopoly.** Commenta questa affermazione diventata virale grazie a Facebook.",
            "**Didattica a distanza** – Racconta la tua esperienza della didattica a distanza (DAD) che hai vissuto durante il lockdown a causa della pandemia "
            "di Covid-19. Quali sono i pregi e i difetti di questo tipo di educazione?",
        ], "220–250", [
            "## Načrt (tema 2, pouk na daljavo)",
            ("Uvod: pomlad 2020, zaprte šole.", "Kontekst."),
            ("Moja izkušnja: dan pred zaslonom, težave in presenečenja (imperfetto / passato prossimo).", "Osebno."),
            ("Prednosti: samostojnost, prilagodljiv urnik, digitalne veščine.", "Vsaj dve."),
            ("Slabosti: osamljenost, težave s tehniko, manj motivacije.", "Vsaj dve."),
            ("Sklep: kaj bi ohranil.", "Preštej besede (220–250)."),
        ], 20),
    ],
}

VR = {
    1: {
        "A": [
            MIS("Divertimenti nella Roma antica: giochi e spettacoli", [
                ("Per gli antichi Romani il divertimento era un’attività", ["profittevole.", "spettacolare.", "improduttiva.", "vergognosa."], "C",
                 "»lo svago era considerato un’attività che non dava profitti«."),
                ("Quando gli spettacoli e i giochi raggiunsero la massima popolarità?", "Nell’età imperiale.", "»nell’età imperiale«."),
                ("Ai primi tempi i giochi dei gladiatori si organizzavano in onore:", ["dei politici.", "degli dei.", "dei morti.", "degli imperatori."], "C",
                 "»si omaggiavano le anime dei defunti«."),
                ("I Romani copiarono i giochi dei gladiatori dal popolo ___.", "etrusco", "»di provenienza etrusca«."),
                ("I giochi dei gladiatori venivano sfruttati per fare ___.", "propaganda elettorale", "»mezzi di propaganda elettorale«."),
                ("I teatri romani erano posizionati su un colle.", "F", "Gradili so jih v mestu na ravnem."),
                ("Già dai tempi dei Romani le parole arena e teatro sono sinonimi.", "F", "Arena je le del gledališča (pesek)."),
                ("Dopo la pausa di metà giornata i gladiatori si spostavano in un’altra arena.", "F", "Odnesli so trupla in posuli nov pesek."),
                ("Lo spettacolo più apprezzato dal pubblico era il combattimento uomo contro ___.", "uomo", "Gladiatorski boj je bil vrhunec dneva."),
                ("I gladiatori sfilavano in testa alla processione che entrava nell’arena.", "F", "Šli so »al seguito di magistrati«."),
                ("Per dire che il luogo era pieno di gente, nel testo viene usata la parola ___.", "gremito", "»anfiteatro gremito di spettatori«."),
                ("Quale espressione viene usata dall’autore per dire che i gladiatori dovevano lottare fino alla morte?", "All’ultimo sangue.", "»combattere … all’ultimo sangue«."),
                ("Chi decideva se il gladiatore battuto doveva essere giustiziato?", "Il pubblico.", "»a giudizio del pubblico«."),
                ("In che modo si sceglieva l’avversario per ogni gladiatore?", "Si tirava a sorte.", "»si tiravano a sorte le coppie«."),
                ("Durante i combattimenti il gladiatore non poteva ritirarsi.", "V", "»non era concesso arrendersi«."),
            ]),
            MIS("Gli studenti degli atenei italiani: obbligati a stare in famiglia", [
                ("Gli studenti che provengono da famiglie meno benestanti sono limitati nella scelta dell’università.", "V",
                 "Cene sob jih silijo, da ostanejo blizu doma."),
                ("Qual è la percentuale degli studenti che si sposta di città in città quotidianamente per frequentare i corsi universitari?", "Il 49,8%.",
                 "Podatek iz grafa."),
                ("Il costo medio dell’affitto di un appartamento a Milano supera i mille euro.", "V", "Podatek iz grafa."),
                ("In base a quali criteri viene stabilita la precedenza per poter alloggiare nelle case dello studente?", "Al reddito e al merito scolastico.",
                 "Potrebna sta oba odgovora."),
                ("Un terzo degli studenti italiani vive nella casa dello studente.", "F", "Le 3 %; ena tretjina je med upravičenci."),
                ("In Italia le autorità locali favoriscono gli investimenti nelle case degli studenti.", "F", "Občine jih pogosto omejujejo."),
                ("Quale capacità dovrebbe avere una struttura per studenti per essere redditizia?", "400 posti letto.", "»almeno 400 posti letto«."),
                ("Se la struttura dedicata agli studenti viene classificata come hotel, deve disporre di ___.", "spazi comuni / piscina e sale da ginnastica",
                 "»ampi spazi comuni (ad es. piscina, sale da ginnastica)«."),
                ("Da dove provengono le aziende che hanno reso possibile l’incremento dei posti letto studenteschi in Italia?", "Dall’Olanda e dagli Stati Uniti.",
                 "Potrebna sta oba odgovora."),
                ("Quale sinonimo della parola università viene usato dagli autori del testo?", "Ateneo.", "»atenei italiani«."),
            ], navodilo="Segnate se l’affermazione è vera (V) o falsa (F), rispondete con risposte brevi oppure completate le frasi."),
        ],
        "B": [
            GL("Da solo in piazza per difendere il clima", [
                ("la manifestazione …, che ieri mattina (1) ___ (tenersi)", "si è tenuta", "Povratni glagol, ž. sp."),
                ("il ragazzino (2) ___ (saltare) la scuola", "ha saltato", "//Saltare// s predmetom → //avere//."),
                ("spiega che le (3) ___ (scrivere) in inglese", "ha scritte", "Zaimek //le// pred deležnikom → //scritte//."),
                ("Era convinto che tutti (4) ___ (potere) capire … se queste immagini avessero fatto il giro del web", "avrebbero potuto",
                 "Neresnični pogoj v preteklosti → condizionale passato."),
                ("ha raccontato di (5) ___ (vedere) il ragazzino", "aver visto", "Preteklik nedoločnika."),
                ("mentre (6) ___ (recarsi) in Municipio", "si recava", "//Mentre// + imperfetto."),
                ("per quali ragioni (7) ___ (decidere) di aderire", "avesse deciso", "Odvisno vprašanje v preteklosti → congiuntivo trapassato."),
                ("Non può esistere che un figlio (8) ___ (avvelenare) sua madre", "avveleni", "//Non può esistere che// + congiuntivo."),
                ("quanto (9) ___ (essere) sensibile un bambino", "sia", "Odvisno vprašanje po //è ammirevole vedere// → congiuntivo."),
                ("(10) ___ (dovere) prendere esempio da Potito", "Dovremmo / Dovremo / Dobbiamo", "Pogojnik ali sedanjik/prihodnjik."),
                ("Le immagini e la storia di Potito (11) ___ (condividere)", "sono state condivise", "Trpnik, ž. sp. množ."),
            ]),
            VRZ("Australia – ad appiccare l’incendio non è sempre l’uomo", [
                ("il clima … sia mutato parecchio (1) ___ al passato", "rispetto", "//Rispetto a// = v primerjavi z."),
                ("fenomeni atmosferici rari e (2) ___ controllo", "fuori", "//Fuori controllo//."),
                ("a causa di queste elevate temperature, qui (3) ___ registrate prima", "mai", "Nikoli prej zabeležene."),
                ("Ma (4) ___ sono le cause di questi incendi?", "quali", "Vprašalnica v množini."),
                ("una (5) ___ di uccelli rapaci", "specie", "Vrsta."),
                ("grazie agli artigli di (6) ___ sono dotati", "cui", "//Essere dotati di// → //di cui//."),
                ("(7) ___ gli esperti", "Secondo", "Po mnenju."),
                ("prede più (8) ___ da catturare", "facili", "Lažji plen."),
                ("la problematica del riscaldamento (9) ___", "globale", "Globalno segrevanje."),
            ], vrsta="besede", navodilo="Inserite negli spazi vuoti una sola parola mancante.", poglavja=["besedisce_it", "zaimki_it"]),
            LMC("Bibliocabine", [
                ("le cabine, che ormai nessuno utilizza più _1_ ampiamente sostituite dai cellulari", ["sebbene", "perché", "per cui", "dal momento che"], "B",
                 "Vzrok: //perché (sono)//."),
                ("per fare bookcrossing _2_ scambio di libri", ["se non", "di conseguenza", "perciò", "ovvero"], "D", "//Ovvero// = torej, to je."),
                ("Le chiamano bibliocabine e _3_ contano già 15", ["si", "le si", "se ne", "le"], "C", "Neosebni //si// + //ne// = //se ne//."),
                ("I libri … possono _4_ rivivere", ["così", "almeno", "persino", "tutt’al più"], "A", "Tako (na ta način)."),
                ("È un modo per diffondere la cultura, _5_ è anche un modo per riconvertire …", ["mentre invece", "semmai", "in quanto", "ma"], "D",
                 "//Ma … anche//."),
                ("_6_ diffusione dei telefonini, nel 2018 … decadrà l’obbligo", ["Dopo la", "Per via della", "A costo della", "Invece della"], "B",
                 "Vzrok: //per via di// = zaradi."),
            ], navodilo="Tra le soluzioni, elencate alla fine del testo rispettivamente per ogni numero, cerchiate quella giusta."),
            TR("Traduzione", [
                ("Dan je bil tako deževen, da smo se odločili ostati doma.", "La giornata era così piovosa che abbiamo deciso di restare a casa.",
                 "//Così … che//; odločitev → passato prossimo."),
                ("Niti ti niti ona nista še dovolj zrela, da bi sama potovala po svetu.",
                 "Né tu né lei siete abbastanza maturi per viaggiare da soli per il mondo.", "//Né … né// z glagolom v množini (//siete//); //maturi// m. sp. množ."),
            ], navodilo="Traducete in italiano.", tocke=[2, 2], poglavja=["besedisce_it", "samostalnik_pridevnik_it"]),
        ],
    },
    2: {
        "A": [GALATEO],
        "B": [
            MIS("Parole in corso: vaccino e quarantena", [
                "##Parte prima",
                ("Quale anno fu importante per la scoperta del vaccino?", "1796.", "»nel 1796«."),
                ("Il contagio dal vaiolo delle mucche per gli uomini avveniva attraverso ___.", "il latte / la mungitura", "Okužili so se pri molži."),
                ("In cosa si distingue il vaiolo dei bovini rispetto a quello che colpisce gli uomini?", "È più debole.", "»una forma di vaiolo più debole«."),
                ("Chi era infetto dal virus del vaiolo dei bovini",
                 ["contraeva comunque il vaiolo che colpiva gli uomini.", "contraeva raramente il vaiolo che colpiva gli uomini.",
                  "non contraeva affatto il vaiolo che colpiva gli uomini."], "C", "»non contraevano l’altra forma«."),
                ("Jenner ha segnato l’inizio della vaccinazione somministrando il virus del vaiolo vaccino a ___.", "un bambino", "»la inoculò in un bambino«."),
                ("La scoperta di Jenner riscosse subito una grande approvazione da parte degli scienziati.", "F", "»inizialmente la comunità scientifica fu un po’ perplessa«."),
                "##Parte seconda",
                ("L’epidemia del 14º secolo colpì soprattutto l’Europa", ["del nord.", "del sud.", "dell’ovest.", "dell’est."], "C", "»su tutto l’occidente«."),
                ("In quale stagione Ragusa fu colpita dall’epidemia?", "In estate.", "»nel mese di luglio«."),
                ("Quanti giorni restava effettivamente in isolamento chi arrivava a Ragusa via mare?", "40.", "Predvidenih 30 dni je postalo 40."),
                ("Secondo Massini, che cosa hanno in comune, oltre alla quarantena, le grandi epidemie?", "La confusione.",
                 "»quella confusione che sta intorno a chi quei quaranta giorni ti obbliga a seguirli«."),
            ], navodilo="Rispondete con risposte brevi, completate le frasi, cerchiate la risposta giusta oppure segnate se l’affermazione è vera (V) o falsa (F)."),
        ],
    },
    3: [
        PIS("Articolo", "Troverai qui sotto la locandina di una cooperativa studentesca di Ferrara. Usa le informazioni della locandina per scrivere un "
            "articolo di presentazione della cooperativa da pubblicare nel giornale studentesco dell’Università. Includi le informazioni sull’attività, "
            "sull’offerta, sul funzionamento e sull’orario d’ufficio della cooperativa.\n\n**SOLISANFAR** – cooperativa studentesca, Corso della Giovecca "
            "36, Ferrara. Impiego di studenti e alumni dell’Università; servizi per soli studenti con tessera dell’Università. Servizi: 20% di sconto sui "
            "libri, fotocopie 5 centesimi, battitura e rilegatura tesi; Sportello Cerco Casa (stanze, appartamenti, studentati, risposta entro 24 ore); "
            "corsi di lingua (inglese, francese, spagnolo, tedesco, con lettori madrelingua, inizio 11 novembre). Orario: lun–ven 9.30–12 e 15.30–19.30; "
            "sab–dom chiuso.", [], "150–180", [
                "## Načrt",
                ("Naslov in uvod: kaj je Solisanfar in komu je namenjen.", "Članek ima naslov."),
                ("Dejavnost in delovanje: zadruga zaposluje študente in diplomante; storitve samo s študentsko izkaznico.", "Prva in tretja zahteva."),
                ("Ponudba: popusti, fotokopije, pomoč pri iskanju stanovanja, jezikovni tečaji.", "Druga zahteva; povzemi, ne prepisuj."),
                ("Uradne ure in stik.", "Zadnja zahteva."),
                ("Sklep s povabilom: //Non perdete l’occasione …//", "Preštej besede (150–180)."),
            ], 15),
        TEMA("Scrivi un tema scegliendo uno dei seguenti titoli:\n\nNota: Non scrivere sul libro e sull’autrice in generale. I tuoi commenti e "
             "le tue considerazioni si devono riferire al tema proposto.", [
            "**La Fortezza** – Descrivi la Fortezza. In che modo Bea e Alfredo affrontano il degrado e il disagio sociale di questo squallido quartiere "
            "“di ladri e di spacciatori, di tossici e di delinquenti”?",
            "**Le famiglie di Alfredo e di Bea** – Fa’ un paragone fra le due famiglie: che cosa hanno in comune e che cosa le distingue? In che modo "
            "l’ambiente familiare e i genitori in particolare hanno influito sullo sviluppo della personalità e della vita dei protagonisti del romanzo?",
        ], "250–300", [
            "## Načrt (tema 2, družini)",
            ("Uvod: obe družini v Trdnjavi.", "Kratko."),
            ("Skupno: revščina, okolje, odsotnost možnosti.", "Primerjava."),
            ("Razlike: Alfredov nasilni oče in razpadla družina proti Beini materi, ki se trudi.", "Konkretni prizori."),
            ("Vpliv na otroka: Alfredova usoda, Beina odločitev.", "Jedro naloge."),
            ("Sklep.", "Preštej besede (250–300)."),
        ], 20, delo="Valentina D’Urbano: «Il rumore dei tuoi passi»"),
    ],
}
