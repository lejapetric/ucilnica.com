# Italijanščina, spomladanski rok 2020 (M201-221-1-1/2/3 osnovna, M201-222-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M201-221-1-4 (s transkripcijama posnetkov); razlage so naše.
LETO, ROK = 2020, "spomladanski"
DATUM = "ponedeljek, 15. junij 2020"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m201-221-1-1/2020101314522690/?m=1602593546", 2: "https://www.ric.si/mma/m201-221-1-2/2020101314522793/?m=1602593547", 3: "https://www.ric.si/mma/m201-221-1-3/2020101314522848/?m=1602593548"},
    "VR": {1: "https://www.ric.si/mma/m201-222-1-1/2020101314523014/?m=1602593550", 2: "https://www.ric.si/mma/m201-222-1-2/2020101314523110/?m=1602593551", 3: "https://www.ric.si/mma/m201-222-1-3/2020101314523254/?m=1602593552"},
    "ocenjevanje": "https://www.ric.si/mma/m201-221-1-4/2020101314522972/?m=1602593549",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2021043005135286",
}
TOCKE = {("OR", 1): 48, ("OR", 2): 21, ("OR", 3): 35, ("VR", 1): 49, ("VR", 2): 21, ("VR", 3): 35}

VIRI = {
    "Agriturismo «La Noce» e «Il Melograno»": ("Adattato da: agriturismo.it, 4/6/2018",
        "Oglasa dveh toskanskih kmetij za turiste: nastanitev, prehrana, popusti za otroke, dejavnosti v okolici."),
    "Bella, piccola e sempre affollata, in Sardegna la prima spiaggia a numero chiuso": ("Adattato da: lastampa.it, 8/6/2018, Nicola Pinna",
        "Reportaža o plaži Cala Biriola na vzhodu Sardinije, kamor lahko vsak dan vstopi le 300 ljudi."),
    "Azienda regala viaggio ai Caraibi ai suoi 27 dipendenti": ("Adattato da: news.leonardo.it, 6/12/2017, Fabio Giuffrida",
        "Podjetje, ki je vsem zaposlenim podarilo počitnice na Karibih. Glagoli v oklepajih so ob vrzelih."),
    "Attrazioni da non perdere a Dubai": ("Adattato da: top.opinioni.it, 12/2/2018",
        "Znamenitosti Dubaja. V oklepajih so besede, za katere je treba vpisati nasprotje."),
    "Arriva a Milano la mostra di Harry Potter": ("Adattato da: milanotoday.it, 24/4/2018",
        "Napoved razstave o Harryju Potterju v Milanu. Za vsako vrzel so štiri možnosti; sledita še dve vprašanji o izrazih."),
    "Reggianito e spagheroni: ecco tutti i falsi cibi «Made in Italy»": ("Adattato da: uibm.gov.it, taccuinistorici.it e italoamericano.org, Paola Orrico",
        "Članek o ponarejenih italijanskih živilih (italian sounding): imena, embalaža, nenavadne kombinacije, škoda za gospodarstvo."),
    "moderato (voce di dizionario)": ("Dal: Dizionario della lingua italiana Sabatini-Colletti, RCS libri",
        "Slovarsko geslo //moderato// s pomeni in podatki o besedni vrsti in izvoru."),
    "Senegal: lo strano fenomeno del Lago Retba, il lago rosa": ("Adattato da: blog.africavera.it, 16/11/2017",
        "Rožnato jezero v Senegalu. Manjka po ena beseda."),
    "Il salvadanaio": ("Adattato da: d.repubblica.it, 14/4/2018, Elasti",
        "Duhovita zgodba o hranilniku in najstniku, ki iz njega jemlje denar. Glagoli v oklepajih so ob vrzelih."),
    "Frasi": ("Testo della prova", "Pet povedi, v katere je treba vstaviti nedoločni zaimek ali pridevnik."),
    "Intervista a Mario Riso": ("Radiotube, radio24.ilsole24ore.com, 20/6/2017, Marta Cagnola",
        "Intervju z bobnarjem Mariom Risom o dobrodelnem glasbenem projektu Rezophonic, ki gradi vodnjake v vzhodni Afriki."),
    "Crociere": ("I viaggi di Radio 1, raiplayradio.it, 25/6/2018, Sandro Marini",
        "Pogovor s predstavnikom ladjarja Norwegian Cruise Line o ladjah, potnikih in priljubljenih križarjenjih."),
}

CROCIERE = MIS("Crociere", [
    ("La sede della Norwegian Cruise Line (NCL) è in Norvegia.", "F", "»Cento per cento americana, basata a Miami«."),
    ("La NCL è la più grande compagnia di navigazione mondiale.", "F", "Je tretja največja skupina."),
    ("La nave più grande della NCL può ospitare al massimo ___ passeggeri.", "4.000", "»da 2.000 passeggeri fino a 4.000«."),
    ("La NCL punta a una clientela piuttosto esigente.", "V", "»segmento medio – alto«, »flotta premium«."),
    ("Il servizio a bordo ha orari flessibili.", "V", "»una totale libertà di gestione del passeggero a bordo«."),
    ("Quante navi della NCL navigano in Europa d’estate?", "Cinque.", "»cinque navi nella stagione estiva«."),
    ("Le mete preferite dagli italiani sono ___ e ___.", "Caraibi … Nord Europa", "Karibi ter fjordi in baltske prestolnice."),
    ("Quali città europee sono incluse nei programmi estivi della NCL?", "Capitali baltiche.", "»capitali baltiche, fiordi«."),
    ("Da quanti porti italiani salpano le navi della NCL?", "Due.", "Civitavecchia in Benetke."),
    ("… una crociera di fuoco e ghiaccio, dove le Hawaii stanno per fuoco e ___ sta per ghiaccio.", "Alaska", "»mixarla con una crociera in Alaska«."),
], navodilo="Nella registrazione della trasmissione radiofonica «I viaggi di Radio 1» sentirete parlare di viaggi con le navi da crociera della "
   "Norwegian Cruise Line. Segnate se l’affermazione è vera (V) o falsa (F), completate le frasi oppure rispondete con risposte brevi.")

OR = {
    1: {
        "A": [
            AB("Agriturismo «La Noce» e «Il Melograno»", {"La Noce": "Agriturismo «La Noce»", "Il Melograno": "Agriturismo «Il Melograno»"}, [
                ("La zona attrae gli amanti della bicicletta.", "La Noce", "»bellissimi sentieri ciclabili«."),
                ("Si può andare al mare con un trasporto organizzato.", "Il Melograno", "»servizio di navetta … per raggiungere la spiaggia«."),
                ("Il complesso è adatto anche per i portatori di handicap.", "La Noce", "»bagno con doccia anche per disabili«."),
                ("La zona in cui si trova l’agriturismo non è molto turistica.", "La Noce", "»cittadine ancora poco battute dal turismo di massa«."),
                ("Negli alloggi si può anche cucinare.", "Il Melograno", "»completi di angolo cottura«."),
                ("Nell’agriturismo si può imparare a preparare piatti tipici.", "La Noce", "»corsi di cucina della zona«."),
                ("Non si paga l’alloggio per i bambini in camera con i genitori.", "La Noce", "»pernottano gratuitamente«."),
                ("L’edificio è stato costruito nel 19º secolo.", "Il Melograno", "»fine dell’800« (La Noce: ’900)."),
                ("La natura può essere ammirata a piedi, a cavallo o in barca.", "Il Melograno", "Treking, ježa, najem čolnov."),
                ("La proprietà apparteneva ad una famiglia nobile.", "Il Melograno", "»casa di caccia« toskanskega velikega vojvode."),
            ], navodilo="Segnate con una crocetta a quale testo si riferiscono le informazioni."),
            MIS("Bella, piccola e sempre affollata, in Sardegna la prima spiaggia a numero chiuso", [
                ("Quante persone sono ammesse alla spiaggia di Cala Biriola?", "Trecento. / 300.", "»i trecento fortunati di oggi«."),
                ("Si può entrare alla spiaggia dalle 10.30 in poi.", "F", "Ob 10.30 je bila plaža že polna."),
                ("Chi ha deciso il numero massimo di turisti ammessi alla spiaggia?", "Il sindaco.", "»il limite imposto dal sindaco«."),
                ("Cosa fanno Antonella e Francesco quando scoprono di non poter entrare in spiaggia?",
                 ["Si arrabbiano con gli operatori.", "Scelgono un’altra spiaggia.", "Tornano a casa."], "B", "»in un’altra delle calette«."),
                ("La spiaggia di Cala Biriola si trova:", ["nel sud della Sardegna.", "nel nord della Sardegna.", "nell’ovest della Sardegna.",
                                                           "nell’est della Sardegna."], "D", "»Sardegna orientale«."),
                ("Pur essendo lontana dalle zone turistiche, Cala Biriola è molto nota alla gente.", "V", "»non è un luogo sconosciuto«."),
                ("La spiaggia è accessibile a ___ o via ___.", "piedi … mare", "Peš po poti ali s čolnom."),
                ("la parola «lingua» si riferisce:", ["alla forma della spiaggia.", "al colore della spiaggia.", "alla struttura della spiaggia."], "A",
                 "Ozek, podolgovat pas peska."),
                ("Quale espressione viene usata nel testo per dire che il numero dei visitatori è limitato?", "A numero chiuso.", "»spiaggia a numero chiuso«."),
                ("Perché i sindaci della Liguria non sono riusciti a limitare l’accesso alle spiagge?", "Perché il Presidente della regione l’ha vietato.",
                 "»dopo l’alt del Presidente della regione«."),
                ("Quale provvedimento è stato preso per diminuire il numero di bagnanti a Biderosa?", "Hanno limitato l’accesso con le automobili.",
                 "»il limite riguarda le auto«."),
                ("la parola «ridotto» significa:", ["affollato.", "isolato.", "piccolo."], "C", "Majhen prostor."),
                ("Per quali due ragioni è stato limitato il numero di turisti a Cala Biriola?", "Per ragioni di sicurezza e per la salvaguardia dell’ambiente.",
                 "Potrebna sta oba odgovora."),
                ("Come reagiscono i visitatori quando vengono respinti dalla spiaggia?", "Bene. / Non protestano.", "»Nessuno protesta«."),
            ]),
        ],
        "B": [
            GL("Azienda regala viaggio ai Caraibi ai suoi 27 dipendenti", [
                ("i traguardi che l’azienda (1) ___ (raggiungere) in trent’anni", "ha raggiunto", "Passato prossimo."),
                ("Con loro (2) ___ (esserci) anche i proprietari", "ci saranno", "Prihodnost."),
                ("Senza di loro non (3) ___ (riuscire) ad arrivare a questi livelli", "saremmo riusciti", "Neresnični pogoj v preteklosti → condizionale passato."),
                ("come se l’azienda (4) ___ (essere) la loro", "fosse", "//Come se// + congiuntivo imperfetto."),
                ("una disponibilità che (5) ___ (andare) ben oltre", "vanno", "Presente (//impegno e disponibilità// → množina)."),
                ("L’ultimo dipendente (6) ___ (selezionare) all’Università di Cesena", "è stato selezionato", "Trpnik."),
                ("un giovane informatico (7) ___ (assumere)", "assunto", "Pretekli deležnik."),
                ("dopo che (8) ___ (svolgere) un tirocinio", "aveva svolto", "Pred zaposlitvijo → trapassato."),
            ]),
            VRZ("Attrazioni da non perdere a Dubai", [
                ("una meta turistica per molti (1) ___ (raggiungibile)", "irraggiungibile", "Nedosegljiv."),
                ("Questa stazione sciistica (2) ___ (naturale)", "artificiale", "Umetna."),
                ("il manto nevoso per il giorno (3) ___ (precedente)", "successivo / seguente / dopo", "Naslednji dan."),
                ("Dubai Marina è il quartiere (4) ___ (sbagliato)", "giusto / adatto", "Pravi."),
                ("spiagge (5) ___ (private) attrezzate", "pubbliche / aperte / libere", "Javne."),
                ("dovrete (6) ___ (guadagnare)", "spendere", "Zapraviti."),
            ], vrsta="contrari", navodilo="Completate il testo con le parole di significato contrario nel contesto dato. Potete inserire una sola parola in ogni spazio vuoto."),
            LMC("Arriva a Milano la mostra di Harry Potter", [
                "##3.1 Tra le soluzioni elencate alla fine del testo, cerchiate quella giusta.",
                ("_(1)_ maggio e settembre … verrà allestita la mostra", ["Dal", "In", "Tra", "Da"], "C", "//Tra … e …// = med."),
                ("che avranno _(2)_ disposizione 1600 m²", ["a", "in", "da", "su"], "A", "//Avere a disposizione//."),
                ("provenienti direttamente _(3)_ produzioni cinematografiche", ["alle", "dalle", "nelle", "con le"], "B", "//Provenire da//."),
                ("In quella _(4)_ sarà a tutti gli effetti una mostra interattiva", ["in cui", "cui", "la quale", "che"], "D", "//Quella che// = tista, ki."),
                ("_(5)_ appassionati potranno diventare … i protagonisti", ["i", "li", "gli", "l’"], "C", "Pred samoglasnikom: //gli appassionati//."),
                ("E non è tutto, _(6)_ ci saranno anche momenti interattivi", ["per cui", "mentre", "finché", "perché"], "D", "Vzrok/razlaga: //perché//."),
                ("La mostra sarà aperta _(7)_ (lunedì-sabato)", ["alle 9 dalle 20", "dalle 9 alle 20", "a 9 da 20", "da 9 a 20"], "B", "//Dalle … alle …//."),
                ("_(8)_ domenica invece rimarrà chiusa", ["la", "/", "alla", "nella"], "A", "//La domenica// = ob nedeljah."),
                "##3.2 Cerchiate la risposta giusta.",
                ("Quale fra le forme verbali indicate può sostituire la forma «verrà allestita»?", ["Andrà allestita.", "Allestirà.", "Sarà allestita."], "C",
                 "Trpnik z //essere//; //andare// izraža obveznost."),
                ("Tra le forme indicate, quale può sostituire l’espressione «qualche ora»?", ["Una certa ora.", "Diverse ore.", "L’ora fissa.", "Alcune ore."], "D",
                 "//Qualche// + ednina = //alcuni/e// + množina."),
            ]),
        ],
    },
    2: {
        "A": [
            MIS("Intervista a Mario Riso", [
                ("Quanti artisti hanno collaborato al progetto Rezophonic fino ad oggi?", "Oltre trecento.", "»Oltre 300 artisti«."),
                ("La missione del progetto Rezophonic è portare ___ a chi non ne ha.", "acqua pulita da bere", "»offrire acqua pulita da bere«."),
                ("Come vengono investiti i soldi guadagnati con la musica?", "Costruiscono pozzi d’acqua.", "»costruire pozzi d’acqua«."),
                ("In quale parte del mondo si investono i fondi raccolti?", "In Africa.", "Kajiado v vzhodni Afriki."),
                ("Oltre a risolvere il problema della sete, che cosa hanno costruito con i fondi raccolti?", "Tre scuole.", "»167 pozzi, 15 cisterne, tre scuole«."),
                ("Quante persone potranno sperare in una vita migliore grazie a questo progetto?", "15–20 mila.", "»oltre 15.000, 20.000 persone«."),
                ("Mario Riso ha provato di persona com’è vivere senza acqua.", "V", "»dopo aver conosciuto la sete«."),
                ("Qual è la vera professione di Mario Riso?", "Musicista.", "Bobnar, glasbenik."),
                ("Mario Riso ha presentato il progetto Rezophonic con un disco solista.", "F", "Solistični album je spremenil v projekt Rezophonic."),
                ("Che cos’è Mayday?", "Il nuovo singolo.", "»un nuovo singolo … che si intitola Mayday«."),
                ("Quale problema affronta l’ultimo disco di Rezophonic?", "Quello degli sprechi.", "»ho voluto parlare di sprechi«."),
            ], navodilo="Nella registrazione sentirete un’intervista con Mario Riso, creatore e direttore del progetto musicale e sociale Rezophonic. "
               "Rispondete con risposte brevi, completate le frasi oppure segnate se l’affermazione è vera (V) o falsa (F)."),
        ],
        "B": [CROCIERE],
    },
    3: [
        PIS("Lettera di risposta", "Rispondi alla lettrice che ha esposto il suo problema in una lettera alla rivista «Elle».\n\n**Aiuto, ho una mamma "
            "social** – «Due settimane fa mia mamma mi ha chiesto l’amicizia su Facebook. Ho 23 anni, mi sono appena laureata e ora vivo a 500 "
            "chilometri da casa. Ho sempre avuto un buon rapporto con i miei e ci sentiamo quasi tutti i giorni. Non ho nulla da nascondere, ma mia "
            "madre è il genere di persona che cercherebbe di controllarmi e fare amicizia con i miei amici. Ne ha già aggiunti tre e la cosa mi ha fatto "
            "imbufalire. E visto che non ho accettato la sua amicizia, si è offesa. Che cosa posso fare? Anna»", [], "120–150", [
                "## Načrt",
                ("Nagovor: //Cara Anna,// – tikanje je v rubriki z nasveti običajno.", "Pozdrav."),
                ("Razumevanje obeh strani: tvoja potreba po zasebnosti, mamina želja po bližini.", "Empatija."),
                ("Nasvet: pogovor z mamo, omejen dostop do profila, drugi načini stika (videoklic).", "//Ti consiglio di …, potresti …//"),
                ("Sklep z vzpodbudo.", "Preštej besede (120–150)."),
            ], 15),
        TEMA("Scrivi un tema di 220–250 parole, scegliendo uno dei seguenti titoli:", [
            "**Figlio mio, dove sei, cosa fai, con chi stai?** – Alcuni genitori controllano i propri figli adolescenti in vari modi «tradizionali», quelli "
            "iperprotettivi sorvegliano ogni loro movimento perfino con l’aiuto delle «app» per la localizzazione satellitare GPS e poi, ci sono quelli che "
            "semplicemente si fidano. Basandoti anche su esempi concreti o esperienze personali rifletti sull’efficacia e sugli «effetti collaterali» di "
            "questi atteggiamenti.",
            "**Fare bene ci fa bene** – Fare volontariato significa dare una mano a chi si trova in una situazione di difficoltà senza pretendere un "
            "compenso economico … Qual è l’importanza del volontariato per la società e per il volontario? In quali ambiti si può esercitare? Se tra le "
            "sue diverse forme ce n’è una adatta a te, parlane.",
        ], "220–250", [
            "## Načrt (tema 2, prostovoljstvo)",
            ("Uvod: kaj je prostovoljstvo.", "Opredelitev."),
            ("Pomen za družbo in za prostovoljca.", "Prvo vprašanje."),
            ("Področja: zdravstvo, starejši, živali, okolje, šport, gasilci.", "Drugo vprašanje."),
            ("Oblika, ki ustreza tebi, in zakaj (lahko z izkušnjo).", "Tretje vprašanje."),
            ("Sklep.", "Preštej besede (220–250)."),
        ], 20),
    ],
}

VR = {
    1: {
        "A": [
            MIS("Reggianito e spagheroni: ecco tutti i falsi cibi «Made in Italy»", [
                ("Il termine «falso» nella r. 1 può essere sostituito da:", ["inventato.", "fantastico.", "imitato.", "innaturale."], "C", "Ponarejena = posnemana."),
                ("Con quali parole l’autore del testo avverte che non è la prima volta che il pubblico viene informato sulla truffa …?",
                 "Rilancia l’allarme. · Torna a denunciare.", "Vsak izraz 1 točka."),
                ("In Italia i prodotti alimentari con marchi protetti hanno dei certificati che mostrano da quale area geografica provengono.", "V",
                 "Zaščiteni izdelki (»prodotti tutelati«) imajo označbo porekla."),
                ("Indica i quattro elementi del prodotto alimentare sui quali può essere fatta la falsificazione.", "Nome, marca, etichetta, imballaggio.",
                 "Potrebni so vsi štirje; polovičnih točk ni."),
                ("I falsi hanno nomi simili agli originali perché i produttori vogliono",
                 ["venderli meglio sul mercato italiano.", "sfruttare la buona reputazione dei prodotti italiani.",
                  "informare i clienti che sono articoli prodotti in Italia.", "promuovere anche i prodotti originali."], "B",
                 "»approfittando dell’attrazione e del buon nome del Made in Italy«."),
                ("In quale tra le frasi proposte la parola «bufala» ha lo stesso significato di quello che trovi nella r. 23?",
                 ["Adoro la mozzarella di bufala.", "«Avvistato un UFO sopra Salerno»: niente paura, si tratta di una bufala …"], "B", "//Bufala// = izmišljotina."),
                ("Gli «spaghetti bolognesi» sono un classico piatto della tradizione culinaria italiana.", "F", "V Bologni se še sprašujejo, kdo jih je izumil."),
                ("Quando l’autore … parla di «ingredienti assurdi» sulla pizza, vuol dire che … si tratta di combinazioni",
                 ["irragionevoli per i troppi ingredienti.", "dannose per la salute.", "inaccettabili per la loro stranezza.", "difficilmente reperibili."], "C",
                 "Ananas, ostrige, krompirček."),
                ("Secondo il gusto italiano, quali combinazioni sono da evitare? Pasta al sugo di pesce: ___ · Pasta al pesto: ___", "parmigiano … panna",
                 "Potrebna sta oba odgovora."),
                ("L’espressione «si allarga a macchia d’olio» significa diffondersi in modo",
                 ["rapido e uniforme.", "lento e intenso.", "torbido e incontrollabile.", "disonesto e pericoloso."], "A", "Širi se hitro kot oljni madež."),
                ("Sul mercato estero i prodotti originali garantiscono un guadagno maggiore dei prodotti alimentari falsi.", "F",
                 "Promet ponaredkov je skoraj dvakrat večji od izvoza originalov."),
                ("Nei paesi in crescita i prodotti falsi costano ___.", "poco / meno", "Na rastočih trgih so ponaredki cenejši."),
                ("I marchi più contraffatti sono quelli", ["della pasta.", "degli insaccati.", "dei latticini.", "dei piatti pronti."], "C", "Siri (mozzarella, parmezan)."),
                ("Così si vendono, accanto all’attrezzatura, ___ e ___ da mescolare per produrre il proprio formaggio.", "condimenti … polveri",
                 "Potrebna sta oba odgovora."),
                ("All’estero i prodotti falsi si possono acquistare in negozi specializzati per cibi provenienti dai paesi stranieri.", "F",
                 "Ponaredki so na policah običajnih trgovin."),
                ("Al consumatore si consiglia di non essere tratto in inganno dai prodotti troppo ___.", "convenienti / economici / a basso prezzo",
                 "Dober izdelek ima svojo ceno."),
                ("… considerando l’importanza per ___ del consumatore e il buon ___.", "la salute … gusto", "Potrebna sta oba odgovora."),
            ], tocke=[1, 2] + [1] * 15),
            VF("moderato (voce di dizionario)", [
                ("Si tratta della forma di un verbo.", "V", "»part. pass. di moderare« – deležnik glagola."),
                ("La parola ha cominciato a essere usata nel ’300.", "F", "»sec. XIII« = 13. stoletje (Duecento)."),
                ("La parola descrive una persona eccentrica.", "F", "Nasprotno: »lontano dagli eccessi«."),
                ("La parola è usata per indicare un tipo di esecuzione musicale.", "V", "»mus. Di movimento intermedio tra l’andante e l’allegro«."),
                ("La parola non ha la forma femminile.", "F", "»s. m. (f. – a)« – //moderata//."),
            ], navodilo="Leggete con attenzione la voce seguente, tratta da un dizionario. Poi, per ognuna delle affermazioni, indicate se è vera (V) o falsa (F).",
               poglavja=["besedisce_it"]),
        ],
        "B": [
            VRZ("Senegal: lo strano fenomeno del Lago Retba, il lago rosa", [
                ("le cui acque sembrano (1) ___ artificialmente di rosa", "colorate", "Deležnik: pobarvane."),
                ("Il lago … è (2) ___ da dune di sabbia", "circondato", "Obdan."),
                ("superiore a (3) ___ del Mar Morto", "quella", "Kazalni zaimek za //concentrazione//."),
                ("che in queste acque (4) ___ una densità di 380 g/litro", "raggiunge / ha", "Doseže."),
                ("nel (5) ___ del tempo", "corso", "//Nel corso del tempo// = sčasoma."),
                ("solo di una (6) ___ turistica", "meta / destinazione / attrazione", "Turistični cilj."),
                ("una grossa (7) ___ di guadagno", "fonte / opportunità", "Vir zaslužka."),
                ("attività economica, portata (8) ___ dagli uomini del luogo", "avanti", "//Portare avanti// = nadaljevati."),
                ("sin (9) ___ anni ’80", "dagli", "//Sin da// + //gli//."),
                ("durante la (10) ___ secca", "stagione", "Sušna doba."),
            ], vrsta="besede", navodilo="Inserite negli spazi vuoti una sola parola mancante.", poglavja=["besedisce_it", "cleni_predlogi_it"]),
            GL("Il salvadanaio", [
                ("essendo dotato di grande professionalità, (1) ___ (armarsi) di pazienza", "si è armato", "Povratni glagol."),
                ("e, una a una, le (2) ___ (ricontare)", "ha ricontate", "Zaimek //le// (kovanci) pred deležnikom."),
                ("Vuole che glieli accrediti o (3) ___ (preferire) che glieli cambi", "preferisce", "Presente, vikanje."),
                ("un viaggio che altrimenti non (4) ___ (potersi) mai permettere", "si sarebbe potuta", "Condizionale passato; povratni glagol z //essere//."),
                ("(5) ___ (precipitarsi) a raccontarlo a mio figlio", "mi sono precipitata", "Pripovedovalka (ž. sp.)."),
                ("di cui non lo (6) ___ (credere) capace", "credevo", "Imperfetto (stanje)."),
                ("e alla fine, (7) ___ (sorridere), ha esclamato", "sorridendo", "Gerundij."),
                ("Come è possibile che questo salvadanaio (8) ___ (avere) sempre lo stesso peso", "abbia", "//È possibile che// + congiuntivo."),
                ("ha un tappo (9) ___ (nascondere)", "nascosto", "Pretekli deležnik."),
                ("quei due euro che ingenuamente (10) ___ (infilare, io) il primo giorno", "avevo infilato", "Pred odkritjem → trapassato."),
                ("come se (11) ___ (trattarsi) di un bancomat", "si trattasse", "//Come se// + congiuntivo imperfetto."),
            ]),
            VRZ("Frasi", [
                ("Caro figlio, sarai nei miei pensieri ___ tu vada.", "ovunque / dovunque", "Kamorkoli + congiuntivo."),
                ("Conosco mia figlia meglio di ___ altro.", "chiunque", "Bolje kot kdorkoli."),
                ("Ragazzi, non perdiamoci d’animo ___ cosa accada.", "qualunque / qualsiasi", "Karkoli se zgodi."),
                ("___ mi ha mai offeso quanto te.", "Nessuno", "Nihče."),
                ("Con i bambini, ___ volte le punizioni funzionano, altre no.", "alcune / certe", "Včasih …, drugič ne."),
            ], vrsta="besede", navodilo="Completate le frasi con una sola parola secondo il senso.", poglavja=["zaimki_it", "congiuntivo_it"]),
        ],
    },
    2: {
        "A": [
            MIS("Intervista a Mario Riso", [
                ("Al progetto collaborano oltre 300 artisti, per cui Riso lo chiama anche ___.", "la Nazionale del rock", "»una sorta di Nazionale del rock«."),
                ("Con il loro progetto gli artisti vogliono portare ___ a chi ne ha bisogno.", "acqua pulita da bere", "»offrire acqua pulita da bere«."),
                ("I ricavati della musica si impiegano per costruire ___ nella regione Kajiado.", "pozzi d’acqua", "»costruire pozzi d’acqua«."),
                ("Riso sostiene che più di ___ persone avranno una vita migliore.", "15.000", "»oltre 15.000, 20.000 persone«."),
                ("… coloro che riescono a trasformare in lavoro la propria passione … dovrebbero ___ gli altri.", "aiutare", "»devono in qualche modo restituire«."),
                ("L’aver conosciuto ___ è stata per lui una lezione di vita.", "la sete", "»dopo aver conosciuto la sete«."),
                ("Da sempre Mario Riso si è occupato di musica, tranne quando ___.", "ha lavorato in tv", "12 let je delal pri Rock TV in Pop TV."),
                ("Ha collaborato a vari progetti con molti musicisti suonando ___.", "la batteria", "»ero batterista«."),
                ("In questo periodo Mario Riso gira l’Italia per ___.", "promuovere il nuovo singolo", "»siamo in giro a promuovere questo brano«."),
                ("Con il secondo album … ha voluto sensibilizzare l’opinione pubblica sulla questione ___.", "dell’acqua", "»con il secondo ho parlato di acqua«."),
                ("In conclusione Mario Riso ci suggerisce di diminuire ___ per rendere migliore il pianeta.", "gli sprechi", "»stare attenti a non sprecare«."),
            ], navodilo="Nella registrazione sentirete un’intervista con Mario Riso, creatore e direttore del progetto musicale e sociale Rezophonic. "
               "Ascoltate attentamente e completate il testo."),
        ],
        "B": [CROCIERE],
    },
    3: [
        PIS("Lettera di risposta", "Rispondi alla lettera di questo papà preoccupato per l’assenza di comunicazione tra genitori e figli. Secondo te, "
            "è tutta colpa del telefonino?\n\n«Caro Direttore, siamo in molti ad avere figli adolescenti che non riescono a staccarsi dai loro telefonini. "
            "Li usano per incontrare gli amici, per aggiornarsi su cosa avviene e per sapere cosa c’è di divertente da fare. Invece di parlare, "
            "messaggiano… Mi chiedo se dobbiamo rassegnarci a diventare per loro degli estranei, o quasi. Luigi Galletti, Pinerolo» "
            "(Adattato da: lastampa.it, 12/6/2018)", [], "150–180", [
                "## Načrt",
                ("Nagovor: //Gentile signor Galletti,// – vikanje.", "Pišeš kot mlad bralec."),
                ("Pogled mladih: telefon kot del družabnega življenja.", "Razumevanje obeh strani."),
                ("Ali je kriv samo telefon: tudi starši pri telefonu, pomanjkanje časa, skupnih dejavnosti.", "Osrednje vprašanje."),
                ("Predlogi: obroki brez telefonov, skupni konjički, zanimanje za njihov svet.", "//Le suggerirei di …//"),
                ("Pozdrav: //Cordiali saluti//.", "Preštej besede (150–180)."),
            ], 15),
        TEMA("«In quegli anni, ora che ci penso, ho vissuto più al buio che alla luce.» Riferendoti agli anni che Enaiatollah trascorre in viaggio "
             "verso l’Europa, descrivi i momenti di buio e quelli di luce.\n\nNon scrivere sul libro e sull’autore in generale. I tuoi commenti e le "
             "tue considerazioni si devono riferire al tema proposto.", [], "250–300", [
                "## Načrt",
                ("Uvod: Enaiatollah, desetletni deček, ki ga mati pusti v Pakistanu.", "Navezava na citat."),
                ("Trenutki teme: delo in skrivanje v Quetti in Iranu, nevarni prehodi meja, smrt sopotnikov, čolnarjenje v Grčijo.", "Konkretni prizori."),
                ("Trenutki svetlobe: prijatelji, ljudje, ki pomagajo, prihod v Italijo in nova družina.", "Konkretni prizori."),
                ("Razmislek: kaj mu je pomagalo vztrajati.", "Lastna presoja."),
                ("Sklep.", "Preštej besede (250–300)."),
             ], 20, delo="Fabio Geda: «Nel mare ci sono i coccodrilli»"),
    ],
}
