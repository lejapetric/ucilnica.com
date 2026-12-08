# Italijanščina, jesenski rok 2020 (M202-221-1-1/2/3, samo osnovna raven; višje ravni ta rok ni bilo). Naloge RIC,
# rešitve po navodilih za ocenjevanje M202-221-1-4 (s transkripcijama posnetkov); razlage so naše.
# Objavljene pole nimajo naslovnice, zato datum ni naveden.
LETO, ROK = 2020, "jesenski"
DATUM = None
RIC = {
    "OR": {1: "https://www.ric.si/mma/m202-221-1-1-pdf/2021042913071932/?m=1619694439", 2: "https://www.ric.si/mma/m202-221-1-2-pdf/2021042913071906/?m=1619694439", 3: "https://www.ric.si/mma/m202-221-1-3-pdf/2021042913071988/?m=1619694439"},
    "ocenjevanje": "https://www.ric.si/mma/m202-221-1-4-pdf/2021042913071907/?m=1619694439",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2021042913143478",
}
TOCKE = {("OR", 1): 53, ("OR", 2): 22, ("OR", 3): 35}

VIRI = {
    "Anno di studio all’estero": ("Adattato da: viaggi.corriere.it, 20/10/2017, Alessia Merati e Gianfranco Raffaelli",
        "Šest kratkih predstavitev šolskega leta v tujini: Avstralija (A), ZDA (B), Kanada (C), Anglija (D), Nemčija (E), Nova Zelandija (F)."),
    "Il Giardino di Boboli": ("Adattato da: uffizi.it, 9/9/2017",
        "Informacije za obiskovalce firenškega vrta Boboli: vhodi, odpiralni čas po mesecih, zaprtje, vstopnine in rezervacije."),
    "Una mancia da 750 dollari, la generosità è virale": ("Adattato da: huffingtonpost.it, 23/11/2016, Eleonora Giovinazzo",
        "Novica o irskem natakarju v Teksasu, ki je dobil 750 dolarjev napitnine. Glagoli v oklepajih so ob vrzelih."),
    "I giganteschi graffiti che colorano le città di tutto il mondo": ("Adattato da: curioctopus.it, 3/5/2017",
        "Kratek prispevek o pariškem uličnem umetniku Sethu. V vrzeli sodijo členi in predlogi."),
    "Calori e sapori dell’Irlanda alla fiera di Pordenone": ("Adattato da: fierapordenone.it, 9/11/2017",
        "Napovednik irskega festivala v Pordenonu. Besede v oklepajih so ob vrzelih."),
    "Intervista a Nino Benvenuti": ("Adattato da: marypop.rai.it, 16/4/2017, Maria Teresa Lamberti",
        "Radijski intervju z istrskim boksarjem Ninom Benvenutijem o začetkih, dvoboju z Griffithom leta 1967 in vrednotah boksa."),
    "L’agenda di Mary Pop": ("Adattato da: marypop.rai.it, 7/10/2017, Maria Teresa Lamberti",
        "Radijski napovednik prireditev: konjske poti v Umbriji, pivski festival v Rimu, Eurochocolate v Perugii in »vlak jesenskega listja«."),
}

OR = {
    1: {
        "A": [
            AB("Anno di studio all’estero", {
                "A": "Australia, Lezioni di mare", "B": "America, Il sogno", "C": "Canada, L’altra America",
                "D": "Inghilterra, Nella City", "E": "Germania, L’emergente", "F": "Nuova Zelanda a vela",
            }, [
                ("Le scuole ospitano studenti stranieri già da tempo.", "B", "»una lunga tradizione di accoglienza di studenti stranieri«."),
                ("Durante lo studio si soggiorna presso le famiglie locali.", "E", "»Si viene ospitati da famiglie del posto«."),
                ("Non è necessario essere studenti modello per accedere alle scuole di questo stato.", "C",
                 "»a Toronto vengono accolti anche studenti ripetenti«."),
                ("Nelle scuole in questione sono poche le materie facoltative.", "E", "»alto … il numero delle materie obbligatorie«."),
                ("Lo studente non può scegliere quale scuola frequentare.", "B", "»Non c’è nessuna opzione per la scelta della scuola o dello Stato«."),
                ("Tante lezioni si svolgono all’aperto.", "A", "Na plaži iščejo vzorce, potapljajo se in spremljajo morsko dno."),
                ("Il calendario scolastico è diverso da quello italiano.", "F", "»anno scolastico neozelandese invertito (le lezioni iniziano a febbraio)«."),
                ("Lo studio è esigente e richiede tanto lavoro.", "E", "»L’impegno richiesto è alto«."),
                ("Negli ultimi due anni di studio lo studente sceglie tutte le materie da studiare.", "F",
                 "»Ѐ lo studente a scegliere le materie dell’ultimo biennio«."),
                ("Gli studenti stranieri possono scegliere tra due città.", "E", "»si può scegliere se soggiornare a Monaco o a Berlino«."),
                ("Le classi non sono numerose.", "D", "»Classi selezionate, pochi alunni«."),
                ("Bisogna pagare un supplemento al prezzo di base per frequentare alcuni corsi ed attività.", "B",
                 "»Vengono proposti, per un costo maggiore, anche corsi avanzati …«"),
                ("Ѐ la meta di studio più richiesta tra quelle proposte.", "B", "»Ѐ la top destination.«"),
            ], navodilo="Scrivete nella griglia accanto ad ogni frase la lettera che corrisponde al testo (A–F) giusto."),
            MIS("Anno di studio all’estero", [
                ("In America si passa a scuola anche il tempo libero.", "V", "»Si vive tutto a scuola: lezioni, corsi extracurricolari, sport …«"),
                ("Che tipo di supporto viene offerto ai nuovi studenti in Canada?", "Viene messo a disposizione un tutor.",
                 "»le scuole mettono a disposizione degli studenti un tutor per l’orientamento iniziale«."),
                ("Nella frase «Gli studenti vanno in spiaggia a cercare campioni da studiare» (Testo A), la parola campione significa:",
                 ["il vincitore di una gara o di un complesso di gare.", "piccola quantità di una cosa destinata a farne conoscere qualità e proprietà.",
                  "persona molto brava, che eccelle, che supera tutti gli altri in qualcosa."], "B", "Tu //campione// pomeni vzorec, ne prvak."),
                ("La condizione per iscriversi alle scuole di Monaco e Berlino è la conoscenza della lingua tedesca.", "F",
                 "Nemščina je le priporočljiva: »Ѐ meglio partire con una buona base di tedesco«."),
                ("Perché è difficile accedere alle scuole pubbliche inglesi?", "Perché ci sono lunghe liste d’attesa.",
                 "»troppo lunghe le liste per le statali«."),
                ("Tutte le scuole situate in città marittime offrono la possibilità di ottenere una licenza per l’immersione sott’acqua.", "F",
                 "Potapljaško dovoljenje omenja le Cairns State High School."),
            ], navodilo="Segnate se l’affermazione è vera (V) o falsa (F), rispondete con risposte brevi o cerchiate la risposta giusta."),
            MIS("Il Giardino di Boboli", [
                ("Il Giardino di Boboli è un esempio unico al mondo di parco monumentale con museo a cielo aperto.", "F",
                 "Bil je prototip, ki so ga posnemali številni evropski dvori, torej ni edinstven."),
                ("Il Giardino ospita numerosi edifici costruiti in epoche storiche diverse.", "F",
                 "Iz različnih obdobij so kipi (antični in renesančni), ne stavbe; omenjeni so vodnjaki in umetne jame."),
                ("Fino a che ora è aperto il museo nei mesi invernali?", "Fino alle 16.30.", "Od novembra do februarja: 8.15–16.30."),
                ("Fino a che ora si può entrare nel Giardino durante i mesi estivi?", "Fino alle 18.30.",
                 "Poleti je odprto do 19.30, zadnji vstop pa je uro pred zaprtjem."),
                ("Il Giardino rimane chiuso se il tempo è talmente brutto da mettere in pericolo i visitatori.", "V",
                 "»chiusure temporanee nel caso di eventi metereologici particolarmente avversi«."),
                ("Solo i fiorentini possono entrare nel giardino senza pagare.", "F", "Vsako prvo nedeljo v mesecu je vstop prost za vse."),
                ("La prenotazione del biglietto è a pagamento.", "V", "»Costo della prenotazione: € 3,00«."),
            ], navodilo="Segnate se l’affermazione è vera (V) o falsa (F) o rispondete con risposte brevi."),
        ],
        "B": [
            GL("Una mancia da 750 dollari, la generosità è virale", [
                ("dopo (1) ___ (guardare) lo scontrino", "aver guardato", "//Dopo// + preteklik nedoločnika."),
                ("Su un conto da 122,87 dollari, (2) ___ (ricevere) come mancia 750 dollari", "ha ricevuto", "Dokončano dejanje → passato prossimo."),
                ("un messaggio (3) ___ (scrivere) a mano", "scritto", "Deležnik v pridevniški rabi, ujema se z //messaggio//."),
                ("«Speriamo che questo (4) ___ (potere) farti tornare in Irlanda»", "possa / potrà",
                 "Po //sperare che// običajno congiuntivo; RIC sprejme tudi prihodnjik."),
                ("A condividere … la foto dello scontrino (5) ___ (essere) la fidanzata", "è stata",
                 "Passato prossimo; deležnik se ujema z osebkom //la fidanzata//."),
                ("che aspetta un bambino e (6) ___ (partorire) il prossimo gennaio", "partorirà / partorisce",
                 "Prihodnost; za načrtovano prihodnost je mogoč tudi sedanjik."),
                ("ha promesso ai suoi genitori che ci (7) ___ (portare) in Irlanda", "avrebbe portati",
                 "Prihodnost v preteklosti → condizionale passato; deležnik se ujema s //ci// (nas)."),
                ("e ovviamente non (8) ___ (aspettarsi) una reazione del genere", "si aspettava", "Stanje v preteklosti → imperfetto."),
                ("La generosità … e la voglia di Taryn … (9) ___ (rendere) la storia virale", "hanno reso",
                 "Dva osebka → množina; //rendere// ima deležnik //reso//."),
            ]),
            VRZ("I giganteschi graffiti che colorano le città di tutto il mondo", [
                ("ha iniziato a dipingere (1) ___ anni ‘90", "negli", "//In// + //gli// = //negli//."),
                ("(2) ___ allora gira il mondo", "Da", "//Da allora// = od takrat."),
                ("ispirati al contesto culturale del paese (3) ___ quale si trova", "nel", "Oziralni zaimek //il quale// s predlogom //in// → //nel quale//."),
                ("ma mantenendo (4) ___ stile sempre personale", "uno", "Nedoločni člen pred //s// + soglasnik."),
                ("come (5) ___ maggior parte dei suoi colleghi", "la", "//La maggior parte// = večina."),
                ("arricchire con i suoi disegni (6) ___ edifici tristi", "gli", "Določni člen množ. pred samoglasnikom."),
            ], vrsta="cleni", navodilo="Leggete attentamente il seguente testo e inserite in ogni spazio vuoto una sola parola mancante (articolo o preposizione)."),
            VRZ("Calori e sapori dell’Irlanda alla fiera di Pordenone", [
                ("Il Festival (1) ___ (Irlanda)", "irlandese", "Pridevnik, z malo začetnico."),
                ("una serie infinita di (2) ___ (attivo)", "attività", "Samostalnik; v množini nespremenljiv."),
                ("dalla (3) ___ (bello) delle mostre fotografiche", "bellezza", "Samostalnik ž. sp.: lepota."),
                ("dalle rievocazioni (4) ___ (storia)", "storiche", "Pridevnik, ujema se z //rievocazioni// (ž. sp. množ.)."),
                ("alcuni tra i più (5) ___ (rappresentare) gruppi musicali", "rappresentativi", "Pridevnik m. sp. množ."),
                ("gruppi musicali internazionali (6) ___ (provenire) direttamente dall’Irlanda", "provenienti", "Sedanji deležnik v množini: ki prihajajo."),
            ], vrsta="lessico", navodilo="Leggete attentamente il seguente testo e completate con le parole che hanno la stessa base lessicale delle parole tra parentesi."),
            TR(None, [
                "##4.1 Completate le frasi in modo adeguato.",
                ("Mio figlio aveva deciso di abbandonare gli studi ___ io lo sapessi.", "senza che",
                 "Brez mojega vedenja: //senza che// + congiuntivo."),
                ("Giulio aveva fretta: doveva preparare il pranzo ___ la sua famiglia tornasse a casa.", "prima che",
                 "Časovni veznik //prima che// + congiuntivo."),
                "##4.2 Rispondete alle domande tenendo in considerazione l’esempio illustrativo.",
                ("Andrea: Chi ha regalato questa bellissima collana a tua madre? Beatrice: ___ la sua cara amica Federica.", "Gliel’ha regalata",
                 "//A lei// + //la collana// → //gliela//; deležnik se ujema z //la// → //regalata//."),
                ("Marco: Mi dai 10 € per il cinema? Madre: No, ___ già troppi questo mese.", "te ne ho dati",
                 "//A te// + //ne// (denarja) → //te ne//; deležnik se ujema s količino → //dati//."),
                "##4.3 Sottolineate la forma il cui significato si adatta al contesto.",
                ("Da quando è in pensione e non ha più impegni, mio zio si è dato alla vita bella / bella vita.", "bella vita",
                 "//Darsi alla bella vita// = uživati brez skrbi; ustaljen izraz s pridevnikom pred samostalnikom."),
                ("C’è un guasto alla porta e quella gente povera / povera gente sta aspettando da un’ora per uscire dall’aereo.", "povera gente",
                 "Pred samostalnikom //povero// pomeni ubog (vreden sočutja); za samostalnikom pomeni reven."),
            ], poglavja=["congiuntivo_it", "zaimki_it", "samostalnik_pridevnik_it"]),
        ],
    },
    2: {
        "A": [
            MIS("Intervista a Nino Benvenuti", [
                ("Nino Benvenuti ha vinto la medaglia d’oro alle olimpiadi del 1960.", "V", "»Campione olimpico nel ‘60«."),
                ("Qual è il vero nome di Nino Benvenuti?", "Giovanni.", "»Giovanni Benvenuti, detto Nino«."),
                ("Di dov’è Nino Benvenuti?", "È istriano. / È nato in Istria.", "»istriano di origine«."),
                ("Il padre di Nino Benvenuti era un pugile professionista.", "F", "Oče je imel strast do boksa, »che non la praticò«."),
                ("L’incontro sul ring con Griffith è stato trasmesso dalla TV nazionale.", "F", "RAI ga je prenašala samo po radiu."),
                ("Quanti italiani hanno seguito la gara di pugilato nella notte del 17 aprile 1967?", "18 milioni.", "»18 milioni di ascoltatori«."),
                ("A che ora si è svolto il combattimento (ora italiana)?", "Alle quattro di mattina.", "»Alle quattro del mattino«."),
                ("Benvenuti è convinto che avrebbe potuto raggiungere di più nella sua carriera di pugile.", "F", "»più di quello non potevo fare«."),
                ("Come si salutano i pugili dopo l’incontro?", "Con un abbraccio.", "»alla fine abbracciarlo come facciamo sempre«."),
                ("Benvenuti e Griffith sono rimasti in ottimi rapporti.", "V", "»Sì, molto amico.«"),
                ("Nella sua carriera quanti round di combattimento ha avuto Benvenuti con Griffith?", "45.", "»pensate 15, 30, 45 round«."),
                ("Nino pensa che bisognerebbe insegnare la boxe nelle scuole.", "V", "»uno sport che dovrebbe essere materia scolastica«."),
            ], navodilo="Nella registrazione sentirete un’intervista con Nino Benvenuti, noto pugile italiano. Segnate se l’affermazione è vera (V) o "
                        "falsa (F) oppure rispondete con risposte brevi."),
        ],
        "B": [
            MIS("L’agenda di Mary Pop", [
                ("Come si può percorrere il tragitto da Assisi a Casteluccio? (tre modi)", "A piedi, in bicicletta, a cavallo.",
                 "Poti so »a cavallo«, prehodiš pa jih lahko tudi »a piedi o in bici«. Za točko so potrebni vsi trije odgovori."),
                ("I visitatori partecipano alla produzione dei prodotti enogastronomici locali.", "F",
                 "Ob poti lokalne izdelke le predstavijo (»mostrare«)."),
                ("All’Oktoberfest di Roma non partecipano le birrerie industriali.", "V", "Gre za »Salone Internazionale della Birra Artigianale«."),
                ("A parte l’Italia, quanti paesi partecipano al Roma Beer Festival?", "14.", "»30 quelli provenienti da 14 paesi del mondo«."),
                ("Che cosa hanno costruito in piazza gli ideatori dell’Eurochocolate festival?", "Un pianoforte.",
                 "Štiri metre velik klavir, prekrit s čokoladnimi tablicami."),
                ("Il festival di Perugia è dedicato al legame tra ___ e ___.", "musica … cioccolato", "»incentrata sul rapporto tra musica e cioccolato«."),
                ("In quale stagione si manifesta il fenomeno del foliage?", "In autunno.", "»Tra settembre e novembre«."),
                ("Il Treno del Foliage esce dai confini italiani.", "V", "Vozi iz Domodossole v Locarno, v Švico."),
                ("Quanto è lungo il tragitto che si percorre in treno?", "52 chilometri. / 2 ore.", "»In due ore il convoglio percorre oltre 52 km«."),
                ("Che cosa si può fare durante il viaggio?", "Degustare prodotti tipici.", "»degustazioni di prodotti tipici«."),
            ], navodilo="Nella registrazione sentirete delle informazioni su come trascorrere il tempo libero. Rispondete con risposte brevi, segnate se "
                        "l’affermazione è vera (V) o falsa (F) oppure completate le frasi."),
        ],
    },
    3: [
        PIS("Lettera di protesta", "**No ai cellulari in classe.** Il vostro preside, appoggiato dagli insegnanti e dai genitori, ha emesso una regola "
            "secondo la quale per gli studenti è severamente vietato l’utilizzo del cellulare in classe, per evitare distrazioni durante le lezioni. "
            "Durante l’orario delle attività scolastiche i cellulari vanno lasciati in segreteria dove sono custoditi in sicurezza, sotto la "
            "responsabilità della scuola. Per gli studenti che non rispetteranno la regola sono previste sanzioni disciplinari compresa quella del "
            "ritiro temporaneo del cellulare.\n\nScrivi al preside una lettera di protesta in cui fornisci argomenti validi contro questa nuova regola "
            "che voi studenti non approvate assolutamente.", [], "120–150", [
                "## Načrt",
                ("Nagovor: //Egregio Signor Preside,// – vikanje, uraden slog.", "Pismo ravnatelju."),
                ("Namen pisma: protest proti novemu pravilu.", "//Le scrivo per esprimere il nostro disaccordo …//"),
                ("Argumenti: telefon za nujne primere in stik s starši, pouk (slovarji, aplikacije), odgovornost dijakov.", "Vsaj dva tehtna argumenta."),
                ("Predlog kompromisa: telefon v torbi, izklopljen, uporaba le z dovoljenjem učitelja.", "Konstruktiven ton."),
                ("Sklep in pozdrav: //In attesa di una Sua risposta, porgo distinti saluti.//", "Preštej besede (120–150)."),
            ], 15),
        TEMA("Scrivi un tema di 220–250 parole, scegliendo uno dei seguenti titoli:", [
            "**Cyberbullismo: in rete le parole sono pericolose** – Sotto quali forme si manifesta il bullismo online e quali danni può provocare? Che "
            "cosa suggeriresti alle sue vittime e come si potrebbe combattere questo fenomeno?",
            "**Bisogna sempre dire ciò che si pensa.** – Quali sono le argomentazioni a favore e quali contro questa tesi? Secondo te, bisogna sempre "
            "essere sinceri, anche a costo di ferire qualcuno o farsi dei nemici, o magari qualche volta è meglio tacere o addirittura mentire? "
            "Argomenta il tuo punto di vista.",
        ], "220–250", [
            "## Načrt (tema 1, spletno nasilje)",
            ("Uvod: kaj je spletno nasilje in zakaj je pogosto.", "Opredelitev."),
            ("Oblike: žaljivi komentarji, širjenje fotografij, lažni profili, izključevanje iz skupin.", "Prvo vprašanje."),
            ("Posledice: osamljenost, strah, slabši uspeh, depresija.", "Škoda."),
            ("Nasveti žrtvam (shrani dokaze, povej odraslim, prijavi) in ukrepi šole, staršev, omrežij.", "Drugo in tretje vprašanje."),
            ("Sklep.", "Preštej besede (220–250)."),
        ], 20),
    ],
}
