# Italijanščina, jesenski rok 2018 (M182-221-1-1/2/3 osnovna, M182-222-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M182-221-1-4 (s transkripcijama posnetkov); razlage so naše.
LETO, ROK = 2018, "jesenski"
DATUM = "sobota, 25. avgust 2018"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m182-221-1-1/2019041007454792/?m=1554875147", 2: "https://www.ric.si/mma/m182-221-1-2/2019041007454845/?m=1554875148", 3: "https://www.ric.si/mma/m182-221-1-3/2019041007454978/?m=1554875149"},
    "VR": {1: "https://www.ric.si/mma/m182-222-1-1/2019041007455111/?m=1554875151", 2: "https://www.ric.si/mma/m182-222-1-2/2019041007455246/?m=1554875152", 3: "https://www.ric.si/mma/m182-222-1-3/2019041007455350/?m=1554875153"},
    "ocenjevanje": "https://www.ric.si/mma/m182-221-1-4/2019041007455009/?m=1554875150",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2019041510091254",
}
TOCKE = {("OR", 1): 56, ("OR", 2): 25, ("OR", 3): 35, ("VR", 1): 54, ("VR", 2): 25, ("VR", 3): 35}

VIRI = {
    "La Transiberiana: da Mosca ad Ulan Baatar fino a Vladivostok superando gli Urali": ("Adattato da: atacama.it, 20/10/2015",
        "Ponudba 15-dnevnega potovanja s transsibirsko železnico: program, cene po razredih, kaj je vključeno v ceno in kaj ne."),
    "Come difendersi dai bulli": ("Adattato da: educaci.it, 21/11/2015",
        "Deset nasvetov proti medvrstniškemu nasilju; začetke na levi je treba povezati s konci na desni (dva sta odveč)."),
    "Tortine di polenta con funghi al gratin": ("Adattato da: alice.tv, 25/11/2015",
        "Recept za polentine tortice z gobami; opise postopka je treba prirediti fazam priprave (dva sta odveč)."),
    "«Caro papà del sedile 16C»": ("Adattato da: huffingtonpost.it, 19/1/2015",
        "Zahvalno pismo matere avtistične deklice neznanemu sopotniku na letalu. Za vsako vrzel so štiri možnosti."),
    "Messico: italiani blindati in Yucatan aspettano apocalisse": ("Adattato da: newscuriose.it, 8/2/2015",
        "Kratka novica o italijanskih družinah, ki v utrdbi v Mehiki čakajo konec sveta. V vrzeli sodijo členi in predlogi."),
    "Roma, vede un uomo a terra sulla Colombo e crede stia male: poi la sorpresa": ("Adattato da: ilmessaggero.it, 19/11/2015",
        "Moški je na prometni cesti s telesom zaščitil svoje pse, voznica pa mu je pomagala. Glagoli v oklepajih so ob vrzelih."),
    "C’è un po’ di Italia nella nuova scimmia asiatica": ("Adattato da: repubblica.it/scienze, 5/11/2015",
        "Italijanski naravoslovec Francesco Nardelli je med raziskovanjem nosorogov v Indoneziji odkril novo vrsto opice langur."),
    "Che cosa vedere a Expo 2015": ("Adattato da: touringclub.it, 30/11/2015",
        "Pet paviljonov milanske razstave Expo 2015, ki so se najbolj držali teme »Nutrire il pianeta«: Padiglione Zero, Švica, Izrael, Kazahstan, Francija."),
    "Scoperta una nuova specie: una maxi-lucertola di due metri": ("Adattato da: newscuriose.it, 8/11/2015",
        "Odkritje dva metra dolgega kuščarja na Filipinih. Glagoli v oklepajih so ob vrzelih."),
    "Storia dell’aperitivo": ("Adattato da: aperitivoamilano.it, 29/10/2015", "Zgodovina aperitiva in milanski »happy hour«. V vsako vrzel sodi ena beseda."),
    "Servizio di scanner": ("Testo della prova", "Navodila za uporabo optičnega bralnika v knjižnici; povedi je treba preoblikovati z danimi začetki."),
    "L’ora di romeno": ("Adattato da: rai.it, Inviato speciale, 17/10/2015",
        "Radijska reportaža o pouku romunščine na osnovni šoli v Ladispoliju pri Rimu."),
    "Buone notizie": ("Adattato da: Primaradio.it, GR delle Buone Notizie, 8/12/2015",
        "Šest kratkih »dobrih novic«: brezplačne vozovnice, prakse v zelenih podjetjih, prostovoljci, kuharji v nesrečah in dva razpisa za delo."),
}

BUONE = MIS("Buone notizie", [
    "##Notizia n. 1",
    ("Megabus … nel periodo fra il 12 gennaio e il 12 febbraio offre ___ biglietti.", "50 mila", "»mette a disposizione 50mila biglietti gratuiti«."),
    ("Il prezzo del biglietto sarà ___ euro.", "zero / 0", "Vozovnice so brezplačne (»regalarli«)."),
    ("Si può scegliere fra più di ___ mete diverse", "150", "»le oltre 150 destinazioni«."),
    ("… viaggiando per i paesi ___.", "europei / del Vecchio Continente", "»nel Vecchio Continente«."),
    "##Notizia n. 2",
    ("105 studenti italiani lavoreranno nelle aziende ecologiche europee per un periodo di ___.", "due mesi", "»Un’esperienza lavorativa di due mesi«."),
    ("Gli studenti italiani provengono dalle scuole ___.", "tecniche e professionali", "»istituti tecnici e professionali«."),
    "##Notizia n. 3",
    ("A Cuneo si organizzerà un corso per i volontari che si prendono cura delle persone affette da ___.", "cancro", "»in ambito oncologico«."),
    ("I volontari aiutano i malati offrendo loro i servizi di ___.", "trasporto", "»il servizio di trasporto ai malati oncologici«."),
    "##Notizia n. 4",
    ("200 chef della Federazione Italiana Cuochi formano una squadra che opera in caso di ___.", "emergenza / terremoti / alluvioni",
     "»in aree alluvionate o terremotate … in piena emergenza«."),
    ("Gli chef stellati sono in grado di preparare circa ___ al giorno.", "3.000 pasti", "»almeno 3mila pasti al giorno«."),
    "##Notizia n. 5",
    ("Il lavoro dell’istruttore … nel comune di Avigliana sarà a tempo pieno e ___.", "determinato", "»a tempo pieno e determinato per sei mesi«."),
    "##Notizia n. 6",
    ("Nel comune di Vercelli troverà lavoro un ___.", "farmacista collaboratore", "»un posto di farmacista collaboratore di primo livello«."),
    ("Gli interessati possono trovare la domanda ___.", "in internet", "»scaricabili dal sito internet«."),
], navodilo="Nella registrazione sentirete sei notizie. Completate le frasi.")

OR = {
    1: {
        "A": [
            MIS("La Transiberiana: da Mosca ad Ulan Baatar fino a Vladivostok superando gli Urali", [
                ("La Transiberiana è la mitica linea ferroviaria che collega l’Europa e l’Asia.", "V", "»la Russia europea e asiatica a bordo di questo treno leggendario«."),
                ("L’itinerario del viaggio prevede ogni giorno una sosta in una delle città.", "F", "Nekateri dnevi so »in treno«."),
                ("Il punto di partenza varia a seconda della data del viaggio.", "V", "Pri datumih z zvezdico je smer obrnjena."),
                ("La compagnia si riserva il diritto di cambiare il numero delle soste.", "F", "Spremeni se lahko vrstni red, »senza modificarne il numero«."),
                ("Quante sono le classi di viaggio proposte nell’annuncio?", "Tre. / 3.", "Heritage, Silver, Gold."),
                ("Il prezzo del viaggio include l’assistenza di un interprete.", "F", "Vodnik ali tolmač je »con un costo supplementare«."),
                ("La tariffa del viaggio comprende anche il pernottamento in albergo.", "V", "Hotela v Moskvi in Vladivostoku sta vključena."),
                ("Durante il viaggio il servizio bar è gratuito per tutti i passeggeri.", "F", "Samo za potnike v razredu Gold."),
                ("Il prezzo del viaggio include tutti i documenti richiesti dalle autorità.", "F", "Vizumi za Rusijo in Mongolijo niso vključeni."),
                ("L’agenzia garantisce la presenza di personale medico sul treno.", "V", "»dottore a bordo per l’intera durata del viaggio«."),
            ], navodilo="Segnate se l’affermazione è vera (V) o falsa (F) oppure rispondete con risposte brevi."),
            AB("Come difendersi dai bulli", {
                "A": "confidarti con il tuo medico o con uno psicologo.",
                "B": "dire ad un adulto. Fare finta di niente significa proteggere i bulli.",
                "C": "peggiorare la situazione, farti male o prenderti la colpa di aver cominciato il litigio.",
                "D": "annotare sul registro scolastico quello che ti è successo e riferirlo al preside.",
                "E": "dimostrare che i bulli in realtà sono dei deboli.",
                "F": "continuare a prendersela con qualcuno che non vuole stare lì ad ascoltarlo.",
                "G": "mantenere la calma e nascondere le tue emozioni.",
                "H": "essere a conoscenza di quello che ti succede.",
                "I": "stare in una zona tranquilla e sicura, nei pressi di qualche adulto o vicino agli altri compagni.",
                "L": "affrontare il bullo e dargli una bella lezione.",
                "M": "dimostrare come sono andate le cose.",
                "N": "cambiare la strada che percorri per andare a scuola.",
            }, [
                ("Se ti capita di vedere, nella tua scuola, che qualcuno subisce prepotenze, lo devi …", "B", "Povedati odraslemu."),
                ("Se tu stesso subisci prepotenze …, confidati con un insegnante o con i tuoi genitori. Ricorda che … gli adulti, per poterti aiutare, devono …",
                 "H", "Odrasli morajo vedeti, kaj se dogaja."),
                ("Cerca di ignorare il bullo e impara a dire «NO» … Ricordati: è molto difficile per il prepotente …", "F", "Nasilnež težko nadaljuje, če ga nočeš poslušati."),
                ("Evita di trovarti da solo in quei posti … Questo può significare utilizzare le stanze comuni … soltanto quando ci sono altre persone o perfino …",
                 "N", "Spremeniti pot v šolo."),
                ("Durante gli intervalli, quando siete in tanti nello stesso spazio, cerca di …", "I", "Bodi blizu odraslih ali sošolcev."),
                ("Non mostrare che sei impaurito o arrabbiato. … Potrebbero annoiarsi e lasciarti stare se tu riesci a …", "G", "Ohrani mirnost."),
                ("Se vieni picchiato o maltrattato … devi dirlo subito a un insegnante e chiedergli di …", "D", "Zapis v dnevnik in obvestilo ravnatelju."),
                ("Non venire alle mani può essere di aiuto. Se tu fai a botte con i bulli potresti …", "C", "Pretep situacijo le poslabša."),
                ("Mantieni un diario … una memoria scritta degli episodi di bullismo renderà più facile …", "M", "Zapis pomaga dokazati, kaj se je zgodilo."),
                ("Il bullismo fa stare molto male e, se senti che non ce la fai …, sarebbe il caso di …", "A", "Zaupaj se zdravniku ali psihologu. Odveč sta E in L."),
            ], navodilo="Abbinate le parti del testo proposte nella colonna a sinistra a quelle della colonna a destra in modo da formare dieci consigli su "
                        "come affrontare il bullismo. Nella colonna a destra ci sono due caselle di troppo."),
            AB("Tortine di polenta con funghi al gratin", {
                "A": "Spolverizzate la superficie con abbondante emmentaler grattugiato, gratinate per 10 minuti e poi guarnite con i funghi tenuti da parte.",
                "B": "Dopo circa 40 minuti di cottura, la polenta comincia a staccarsi dai bordi della pentola, quindi continuate la cottura per altri 10 minuti.",
                "C": "Ungete il fondo di ogni pirofila, poi ponete un disco di polenta e uno strato generoso di funghi … coprendo con un altro disco di polenta.",
                "D": "Lasciate raffreddare la polenta e poi tagliatela a spicchi che ungerete con un po’ di olio e griglierete su ogni lato.",
                "E": "Aggiunta tutta la farina, la polenta … comincerà a fare grosse bolle; quindi abbassate il fuoco. … non smettete mai di mescolare.",
                "F": "Ricavate 8 dischi del diametro di circa 10 cm.",
                "G": "Tritate le noci grossolanamente e amalgamatele in una ciotola con il burro.",
                "H": "Saltate i funghi tagliati a fettine sull’olio e uno spicchio d’aglio, profumate con il prezzemolo tritato.",
                "I": "Versate la polenta su un tagliere. Stendetela … formando uno strato spesso di circa 2 cm e lasciate raffreddare.",
            }, [
                ("1 Mescolate in continuazione", "E", "Mešanje po dodani moki."),
                ("2 Ultimate la cottura della polenta", "B", "Še 10 minut z maslom."),
                ("3 Livellate la polenta", "I", "Razmaz na desko, 2 cm debelo."),
                ("4 Ritagliate forme circolari", "F", "Osem krogov."),
                ("5 Cuocete i funghi", "H", "Gobe na olju s česnom."),
                ("6 Componete i dischetti di polenta", "C", "Polenta, gobe, polenta."),
                ("7 In forno e buon appetito", "A", "Gratiniranje. Odveč sta D (polenta na žaru) in G (orehi, ki jih ni med sestavinami)."),
            ], navodilo="Completate la ricetta abbinando le descrizioni del procedimento alle fasi della preparazione (fase 0: L). Ci sono due descrizioni in più."),
        ],
        "B": [
            LMC("«Caro papà del sedile 16C»", [
                ("durante il viaggio di _1_ verso casa", ["andata", "traversata", "ritorno", "gruppo"], "C", "Pot domov = //viaggio di ritorno//."),
                ("per l’intera _2_ del nostro viaggio", ["traversata", "durata", "vicenda", "andata"], "B", "Ves čas potovanja."),
                ("lei non ti stava davvero _3_ con suo padre", ["sbagliando", "mischiando", "prendendo", "confondendo"], "D", "//Confondere qualcuno con// = zamenjati."),
                ("stava testando la sua fiducia nei _4_ confronti", ["miei", "nostri", "suoi", "tuoi"], "D", "Mati nagovarja moškega: //nei tuoi confronti//."),
                ("ho _5_ che fosse una di queste a sedersi", ["sperato", "confuso", "inteso", "aspettato"], "A", "//Sperare che// + congiuntivo."),
                ("sarebbe potuto rimanere _6_", ["deserto", "vuoto", "svuotato", "privo"], "B", "Sedež je lahko ostal prazen."),
                ("o di _7_ cosa si trattasse", ["qualunque", "questa", "qualche", "altra"], "A", "//Di qualunque cosa si trattasse// = karkoli že je bilo."),
                ("farmi uno di _8_ sorrisi", ["quelli", "questi", "quegli", "quei"], "D", "Pridevniška oblika pred //s// + soglasnik: //quei sorrisi//."),
                ("facendole _9_ sulle sue Tartarughe Ninja", ["richieste", "domande", "questioni", "giochi"], "B", "//Fare domande// = spraševati."),
                ("le solite frasi _10_ dico alla gente", ["che le", "le cui", "che", "quali"], "C", "Oziralni zaimek v tožilniku: //che//."),
            ], navodilo="Tra le soluzioni, elencate alla fine del testo rispettivamente per ogni numero, cerchiate quella giusta."),
            VRZ("Messico: italiani blindati in Yucatan aspettano apocalisse", [
                ("Vivono blindati in una fortezza in (1) ___ antica località Maya", "un’ / una", "Nedoločni člen ž. sp.; pred samoglasnikom tudi //un’//."),
                ("in attesa (2) ___ apocalisse", "dell’", "//In attesa di// + //l’apocalisse//."),
                ("rinchiusi (3) ___ cosiddetto «rifugio delle aquile»", "nel", "//In// + //il//."),
                ("porte e finestre (4) ___ prova di esplosivo", "a", "//A prova di// = odporen proti."),
                ("aspettando (5) ___ fine del mondo", "la", "Določni člen ž. sp."),
            ], vrsta="cleni", navodilo="Completate il testo inserendo in ogni spazio vuoto una sola parola mancante (articolo o preposizione)."),
            TR(None, [
                ("Aveva (i bracci carichi / le braccia cariche) di libri.", "le braccia cariche", "Roke človeka: nepravilna množina //le braccia//."),
                ("(I leaders / I leader) politici dei paesi europei si sono riuniti …", "I leader", "Tujke v italijanščini v množini ostanejo nespremenjene."),
                ("Sono venuto a (coscienza / conoscenza) di un fatto allarmante su un mio collega.", "conoscenza", "//Venire a conoscenza di// = izvedeti za."),
                ("Per non sbagliare le ho comprato (due diversi libri / due libri diversi).", "due libri diversi",
                 "Za samostalnikom //diversi// pomeni različen; pred njim pomeni več, nekaj."),
            ], navodilo="Sottolineate la forma il cui significato si adatta al contesto.", poglavja=["samostalnik_pridevnik_it", "besedisce_it"]),
            GL("Roma, vede un uomo a terra sulla Colombo e crede stia male: poi la sorpresa", [
                ("Questa mattina … (1) ___ (esserci) un uomo sdraiato", "c’era", "Opis stanja v preteklosti → imperfetto."),
                ("una donna, Simona, (2) ___ (fermarsi)", "si è fermata", "Povratni glagol, ž. sp."),
                ("come se nulla (3) ___ (essere)", "fosse", "//Come se// + congiuntivo imperfetto."),
                ("«La prego mi (4) ___ (aiutare)»", "aiuti", "Vljudnostni velelnik (//Lei//) = congiuntivo."),
                ("Simona non (5) ___ (perdersi) d’animo", "si è persa", "//Perdersi d’animo// = obupati; passato prossimo."),
                ("sfilare … i cagnolini (6) ___ (evitare) che scappassero", "evitando", "Gerundij."),
                ("L’automobilista … li (7) ___ (prendere) uno ad uno", "ha presi", "Deležnik se ujema z naslonko //li//."),
                ("assediata dai cagnolini che mi (8) ___ (leccare) il viso", "leccavano", "Dejanje v teku → imperfetto."),
                ("Una volta (9) ___ (tornare) a casa", "tornato", "//Una volta// + deležnik."),
                ("(10) ___ (Morire) se non mi fossi steso su di loro", "Sarebbero morti", "Neresnični pogoj v preteklosti → condizionale passato."),
            ]),
        ],
    },
    2: {
        "A": [
            MIS("L’ora di romeno", [
                ("Quante ore di lezione settimanali sono dedicate allo studio del romeno?", "Una. / 1.", "»Un’ora alla settimana«."),
                ("Si comincia a studiare il romeno", ["all’asilo.", "alla scuola elementare.", "in quinta elementare."], "A", "»dall’asilo alla quinta«."),
                ("Tutti i genitori intervistati approvano l’insegnamento del romeno.", "F", "Nekateri starši se ne strinjajo."),
                ("Per la città di Ladispoli l’insegnamento del romeno è una novità.", "F", "Na drugi šoli tečaji potekajo od 2003/2004."),
                ("Il governo romeno copre le spese delle lezioni di romeno.", "V", "»un dono del governo romeno. È tutto gratuito«."),
                ("Quanti abitanti di provenienza romena vivono a Ladispoli?", "Il 20%.", "»la comunità romena è il 20% della popolazione«."),
                ("Quando ha iniziato a lavorare sul progetto interculturale Angela Nicoara?", "2004/2005.", "»Dal 2004, 2005«."),
                ("L’Italia è l’unico paese europeo in cui è attivo questo progetto.", "F", "Projekt poteka »nelle scuole europee«."),
                ("Che atteggiamento hanno i bambini verso lo studio del romeno?", "Ai bambini piace.", "»I bambini sono sempre positivi, anzi, incantati.«"),
                ("In che modo Angela aiutava la maestra Cinzia?", "Traduceva.", "»con la maestra Angela che mi traduceva«."),
                ("Nella classe di Cinzia Giuliodori ci sono più alunni romeni che italiani.", "V", "Od 16 otrok je bilo 10 Romunov."),
                ("Grazie al progetto è migliorata la conoscenza della lingua italiana.", "V", "»adesso tutti parlano bene in italiano«."),
            ], navodilo="Nella registrazione sentirete una trasmissione radiofonica in cui si parla dello studio della lingua romena in una scuola italiana "
                        "di Ladispoli. Rispondete con risposte brevi, cerchiate la risposta giusta oppure segnate se l’affermazione è vera (V) o falsa (F)."),
        ],
        "B": [BUONE],
    },
    3: [
        PIS("E-mail di risposta", "Hai ricevuto la seguente email dal prof. Martini (oggetto: il mio arrivo a Bled):\n\n«Salve Matjaž, grazie del tuo "
            "invito! Sono molto contento di partecipare all’incontro della nostra Associazione organizzato a Bled. Non vedo l’ora di fare anche una bella "
            "passeggiata intorno al lago. Sono anni che non vengo e mi farà molto piacere mangiare le squisite millefoglie alla crema! Arrivo alla "
            "stazione ferroviaria di Trieste giovedì prossimo alle 13.45 e riparto domenica sera alle 19.15. Come posso arrivare a Bled? Ti prego "
            "inoltre di prenotare un albergo per me e mia moglie da giovedì solo fino a sabato perché abbiamo deciso di passare l’ultimo giorno della "
            "nostra permanenza in qualche altra località della Slovenia. Hai qualche suggerimento da darmi? Come arrivarci e cosa fare? E com’è il "
            "tempo lì? Qui a Napoli è abbastanza caldo, nonostante sia dicembre. … Gianni Martini»\n\nRispondi in forma cortese con una email, dando "
            "del Lei al professore. Serviti degli appunti che hai fatto riguardo alle sue richieste:", [
                "l’Hotel Palace di Bled sta ristrutturando la sua cucina (produzione delle millefoglie sospesa per un paio di mesi)",
                "stazione di Trieste: autista – in mano cartello con il nome del professore",
                "prenotazione albergo confermata",
                "suggerimento su altra città: idee sulle attività",
                "informazione sul tempo in Slovenia",
            ], "120–150", [
                "## Načrt",
                ("Nagovor: //Gentile Professore,// – vikanje (//Lei//), čeprav te on tika.", "Uradnejši ton."),
                ("Zahvala za sporočilo in veselje ob njegovem prihodu.", "Uvod."),
                ("Vseh pet alinej: kremne rezine, šofer s tablo v Trstu, potrjena rezervacija, predlog za drug kraj (npr. Ljubljana ali Piran) z dejavnostmi, vreme.",
                 "Vsaka alineja vsaj ena poved."),
                ("Pozdrav: //Cordiali saluti, Matjaž//.", "Preštej besede (120–150)."),
            ], 15),
        TEMA("Scrivi un tema di 220–250 parole, scegliendo uno dei seguenti titoli:", [
            "**Mamma, per me spaghetti al pomodoro senza pomodoro** – Una volta i ragazzi non avevano molta scelta: dovevano mangiare quello che la mamma o "
            "la nonna mettevano loro sul piatto. Oggi, invece, i figli sono in posizione di scegliere cosa, quando e dove mangiare, in alcune famiglie "
            "addirittura si fanno preparare cibi diversi perché si rifiutano di mangiare quello che viene preparato. Esponi le tue riflessioni riguardo "
            "a questa tematica.",
            "**Le paure e le preoccupazioni di oggi** – Un’indagine rivela che la criminalità, il terrorismo e la paura del futuro sono in cima ai pensieri "
            "degli italiani. Tu e la generazione giovane in generale, di che cosa avete paura?",
        ], "220–250", [
            "## Načrt (tema 2, strahovi mladih)",
            ("Uvod: raziskava o strahovih Italijanov.", "Navezava na temo."),
            ("Strahovi mladih: prihodnost in zaposlitev, podnebne spremembe, osamljenost, pritisk uspeha.", "Konkretni primeri."),
            ("Primerjava s strahovi odraslih (kriminal, terorizem).", "Razlike in podobnosti."),
            ("Kako se s strahovi spopadati.", "Lastno mnenje."),
            ("Sklep.", "Preštej besede (220–250)."),
        ], 20),
    ],
}

VR = {
    1: {
        "A": [
            MIS("C’è un po’ di Italia nella nuova scimmia asiatica", [
                ("Francesco Nardelli è un naturalista che", ["è stato il primo italiano a fondare un’associazione per la tutela dei rinoceronti.",
                 "è dedito allo studio delle specie animali a rischio.", "esplora il territorio indonesiano in cerca di nuove specie di animali.",
                 "ha trovato casualmente una nuova specie di rinoceronte."], "B", "40 let se ukvarja z ogroženimi vrstami."),
                ("Francesco Nardelli rivela la sua scoperta con un senso di", ["colpa.", "esaltazione.", "orgoglio.", "riservatezza."], "A",
                 "»racconta quasi con rimorso« – za trenutek se je odvrnil od nosorogov."),
                ("Nella frase «la sua scoperta ha avuto l’imprimatur scientifico», l’espressione «imprimatur» significa:",
                 ["critica.", "censura.", "approvazione.", "applicazione."], "C", "Znanstvena potrditev z objavo."),
                ("Nel momento della grande scoperta Nardelli dirigeva il laboratorio di ricerca presso lo zoo locale.", "F",
                 "Vodil je projekt o sumatranskem nosorogu in pregledoval živalske vrte in tržnice."),
                ("Le autorità indonesiane hanno da subito favorito le ricerche dei naturalisti.", "F", "»dopo estenuanti trattative con il governo indonesiano«."),
                ("Dai trafficanti e dai cacciatori si ricavano informazioni essenziali sul movimento degli animali.", "V",
                 "»parlare con chi cattura gli animali fornisce informazioni importanti su avvistamenti«."),
                ("Il rinoceronte di Sumatra viene chiamato anche ___ per il suo aspetto fisico.", "rinoceronte nano", "Pritlikavi nosorog."),
                ("La scimmia asiatica del genere Presbytis", ["ha aiutato il naturalista italiano a trovare il rinoceronte da lui studiato.",
                 "ha preso il nome da uno scienziato del luogo.", "ha rappresentato l’oggetto di studio di Nardelli negli ultimi 25 anni.",
                 "ha dato nell’occhio grazie alla colorazione della sua pelliccia."], "D", "»aveva colori insoliti per un lutung«."),
                ("La notizia sulla scoperta della nuova specie di langur", ["ha contribuito a incrementare i finanziamenti italiani alla ricerca.",
                 "è servita allo scienziato per far luce sui problemi del luogo.", "ha lanciato un’iniziativa italiana per proteggere la specie.",
                 "è stata pubblicata e discussa nel libro di Francesco Nardelli."], "B",
                 "»è un modo per parlare della drammatica situazione delle foreste indonesiane«."),
                ("I langur sono spesso preda dei cacciatori per le proprietà curative della loro carne.", "F",
                 "Lovijo jih zaradi mesa in zaradi kamnov v želodcu; zdravilni so kamni, ne meso."),
                ("Quale peculiarità dei rinoceronti di Sumatra diminuisce ulteriormente la possibilità della loro sopravvivenza?", "Sono folivori.",
                 "Hranijo se samo z listjem, zato se slabše prilagajajo."),
            ], navodilo="Cerchiate la risposta giusta, segnate se l’affermazione è vera (V) o falsa (F), completate le frasi oppure rispondete con risposte brevi."),
            MIS("Che cosa vedere a Expo 2015", [
                ("Il tema di Expo 2015 «Nutrire il pianeta, energia per la vita» è stato deciso dal Comune di Milano.", "F", "Temo izbere država organizatorka."),
                ("Per poter essere ammessi all’Expo, i paesi partecipanti hanno dovuto sviluppare progetti strettamente attinenti al tema imposto.", "F",
                 "Mnoge države so temo prezrle."),
                ("Il Padiglione Zero conduce i visitatori attraverso la storia alimentare dell’umanità.", "V", "Od izuma poljedelstva do današnjih paradoksov."),
                ("Per quanto riguarda il rapporto dell’uomo con il cibo, il Padiglione Zero propone dei modelli da seguire.", "V", "»buone pratiche … a cui ispirarsi per il futuro«."),
                ("Il padiglione svizzero ha rappresentato il tema dell’esposizione", ["elaborando particolarmente la propria immagine.",
                 "facendo riflettere sull’equità della distribuzione del cibo nel mondo.", "offrendo ai visitatori gratuitamente un’interminabile quantità di alimenti.",
                 "invitando i visitatori a offrire contributi alla torre dell’abbondanza."], "B", "»Ce n’è per tutti?« – virov ni dovolj za vse."),
                ("L’espressione «rimanere a secco» significa:", ["rimanere senza cibo.", "rimanere senza parole.", "rimanere senza acqua.", "rimanere senza soldi."], "A",
                 "V kontekstu hrane: ostati brez."),
                ("Negli ultimi tempi la produzione agricola in Israele è concentrata nelle aree del deserto.", "F", "V puščavi le preizkušajo nove metode."),
                ("Un filmato proposto nel padiglione israeliano presenta la vita di una tipica famiglia del deserto.", "F", "»Družinski« liki so le pripovedovalci."),
                ("L’espressione «tecnologia all’ultimo grido» significa:", ["tecnologia informatica.", "tecnologia complessa.", "tecnologia avanzata.",
                 "tecnologia ultrasonica."], "C", "//All’ultimo grido// = najnovejši."),
                ("Il padiglione israeliano propone metodi innovativi per risparmiare l’acqua nell’agricoltura.", "V", "Kapljično namakanje »senza sprechi«."),
                ("Il padiglione del Kazakistan", ["presenta soluzioni tecnologiche per combattere la denutrizione.", "segue i modelli presentati da altri padiglioni del mondo asiatico.",
                 "ipotizza sul ruolo degli insetti nell’alimentazione del futuro.", "propone un emozionante viaggio virtuale nel Paese."], "D",
                 "4D video: let iz vesolja prek gora in step do Astane."),
                ("Nel padiglione del Kazakistan c’è un acquario con i pesci.", "V", "Jesetri »presenti vivi e vegeti in una vasca«."),
                ("Il padiglione francese eccelle per il suo arredamento.", "F", "Izstopa po videih, »non tanto per il suo contenuto«."),
                ("I video mostrati nel padiglione francese hanno un’importante funzione educativa.", "V", "Pojasnijo, zakaj je planet lačen."),
            ], navodilo="Segnate se l’affermazione è vera (V) o falsa (F) oppure cerchiate la risposta giusta."),
        ],
        "B": [
            GL("Scoperta una nuova specie: una maxi-lucertola di due metri", [
                ("la sua esistenza (1) ___ (riconoscere) solo due mesi fa dalla Royal Society", "è stata riconosciuta", "Trpnik, ž. sp."),
                ("(2) ___ (mimetizzarsi) con la vegetazione", "mimetizzandosi", "Gerundij z naslonko."),
                ("le macchie dorate che ne (3) ___ (ricoprire) la pelle", "ricoprono", "Sedanjik, množ."),
                ("Le prime prove della sua esistenza (4) ___ (risalire) al 2001", "risalgono", "Sedanjik: //risalire a//."),
                ("quando l’(5) ___ (avvistare) alcuni cacciatori", "hanno avvistata", "Deležnik se ujema z //l’// (kuščarica)."),
                ("L’animale, incredibilmente (6) ___ (sopravvivere) alla drastica riduzione", "sopravvissuto", "Deležnik v pridevniški rabi."),
                ("quanti esemplari ne (7) ___ (rimanere) fino ad oggi", "siano rimasti", "Odvisno vprašanje po //non si può stabilire// → congiuntivo passato."),
                ("la specie ormai (8) ___ (estinguersi) se non fosse stata scoperta", "si sarebbe estinta", "Neresnični pogoj v preteklosti."),
                ("la mancanza di alberi ad (9) ___ (rendere) visibile la lucertola", "aver reso", "Preteklik nedoločnika."),
                ("vuol dire che (10) ___ (esserci) ancora una speranza", "c’è", "Indikativ po //vuol dire che//."),
            ]),
            VRZ("Storia dell’aperitivo", [
                ("Lo scopo era quello di stuzzicare l’(1) ___", "appetito", "//Stuzzicare l’appetito// = vzbuditi tek."),
                ("sorseggiando (2) ___ di gustoso", "qualcosa", "//Qualcosa di// + pridevnik."),
                ("verdure sott’olio e sott’(3) ___", "aceto", "Vložena zelenjava v olju in kisu."),
                ("assomigliano a vere e (4) ___ portate", "proprie", "//Vero e proprio// = pravi."),
                ("la cena viene completamente (5) ___ dall’aperitivo", "sostituita", "Trpnik: //viene sostituita//."),
                ("il rito cambia a (6) ___ della città", "seconda", "//A seconda di// = odvisno od."),
                ("ma anche nei giorni (7) ___", "feriali / lavorativi", "Delavniki."),
                ("i giovani e non, si danno (8) ___", "appuntamento", "//Darsi appuntamento// = zmeniti se."),
                ("sapori esotici (9) ___ in modo creativo a quelli italiani", "abbinati", "Deležnik: združeni z."),
            ], vrsta="besede", navodilo="Negli spazi vuoti inserite una sola parola mancante."),
            TR("Servizio di scanner", [
                ("Prima della scansione compilate l’apposito registro. → L’apposito registro …", "… deve essere compilato prima della scansione",
                 "Velelnik → trpnik z //dovere//."),
                ("Le scansioni vanno salvate in chiavetta USB o CD non essendo il computer collegato in rete. → Dato che … gli utenti sono pregati …",
                 "… il computer non è collegato in rete … di salvare le scansioni in chiavetta USB o su CD", "Gerundij → //dato che// + indikativ; //pregare di// + nedoločnik."),
                ("Non è possibile collegare lo scanner al proprio portatile. → Lo scanner …", "… non può essere collegato al proprio portatile", "Trpnik s //potere//."),
                ("Al termine delle scansioni, cancellare il file dal computer della biblioteca. → Quando gli utenti …",
                 "… avranno terminato / finiscono le scansioni, dovranno (devono) cancellare il file dal computer / cancellino il file dal computer",
                 "Samostalnik → časovni odvisnik; RIC sprejme več različic."),
                ("Lo scanner può essere prenotato, ma con almeno un paio d’ore prima dell’utilizzo presso il personale di assistenza. → In caso di … dello "
                 "scanner, è necessario contattare il personale di assistenza almeno un paio di ore prima di …", "… prenotazione … utilizzarlo",
                 "Glagol → samostalnik //prenotazione//; samostalnik → nedoločnik z naslonko."),
            ], tocke=[2, 2, 2, 2, 2], navodilo="Riscrivete le seguenti frasi cambiandone la struttura, ma non il significato. Iniziate dalle parole date.",
               poglavja=["futuro_condizionale_it", "besedisce_it"]),
        ],
    },
    2: {
        "A": [
            MIS("L’ora di romeno", [
                ("Alla Corrado Melone le lezioni di romeno sono obbligatorie per gli alunni della scuola primaria.", "V", "Ura je del predmetnika 18 razredov."),
                ("Che cosa pensano i genitori dello studio di romeno alla Corrado Melone?", "Alcuni sono favorevoli, altri contrari.", "Mnenja intervjuvanih staršev so deljena."),
                ("Riccardo Agresti ha aderito al progetto su suggerimento di un altro preside.", "F", "Zgled je vzel iz druge šole, sam."),
                ("La ragione per l’introduzione del corso di romeno è che non comporta nessun costo per la scuola.", "V", "»È tutto gratuito per lo stato italiano«."),
                ("A Ladispoli la metà della popolazione è di origini romene.", "F", "20 odstotkov."),
                ("Chi ha finanziato il progetto interculturale nel 2004/2005?", "L’Italia.", "»un progetto del ministero italiano«."),
                ("Qual era la funzione di Angela Nicoara quando ha iniziato a lavorare a Ladispoli?", "Mediatrice interculturale.", "»Eravamo … mediatrici interculturali«."),
                ("La Romania promuove simili progetti in vari Paesi d’Europa.", "V", "»nelle scuole europee«."),
                ("Grazie alle lezioni di romeno finalmente gli alunni italiani ___.", "capiscono i compagni di scuola", "»se c’è un tuo amico, lo puoi capire«."),
                ("Perché Cinzia Giuliodori ha deciso di introdurre il corso di romeno nella sua classe?",
                 "Perché c’erano tanti ragazzi romeni che non capivano l’italiano.", "Polovica razreda so bili Romuni, nekateri niso znali italijansko."),
                ("Qual era il contributo della maestra Angela in questa classe?", "Faceva da traduttrice.", "»mi traduceva le cose che facevo«."),
                ("Quali miglioramenti nota la maestra Cinzia nella sua classe?", "La classe è più unita. / Tutti parlano l’italiano.", "»una classe molto unita«."),
            ], navodilo="Nella registrazione sentirete una trasmissione radiofonica in cui si parla dello studio della lingua romena in una scuola italiana "
                        "di Ladispoli. Segnate se l’affermazione è vera (V) o falsa (F), rispondete con risposte brevi oppure completate le frasi."),
        ],
        "B": [BUONE],
    },
    3: [
        PIS("Componimento", "Prendi come spunto di riflessione il seguente schema con alcuni concetti e parole chiave che definiscono l’internet: "
            "diffusione dell’informazione (velocità), agevolazioni (costi), perplessità (pirateria, riciclaggio denaro sporco), quantità di persone "
            "raggiungibili con un’informazione, pericoli (traffico embrioni/bambini, pornografia), libertà di esprimere la propria opinione, "
            "cambiamenti nella comunicazione (email), possibilità di nascondersi nell’anonimato, accessibilità dell’informazione, credibilità e "
            "affidabilità.\n\nScrivi un componimento evidenziando e discutendo almeno tre vantaggi e tre svantaggi dell’internet.", [], "150–180", [
                "## Načrt",
                ("Uvod: internet je spremenil način komuniciranja in obveščanja.", "Kratko."),
                ("Tri prednosti: hitrost in dostopnost informacij, nizki stroški, svoboda izražanja.", "Vsaka s primerom."),
                ("Tri slabosti: anonimnost in zloraba, nezanesljive informacije, kriminal (piratstvo, pranje denarja).", "Vsaka s primerom."),
                ("Sklep: odgovorna raba.", "Preštej besede (150–180)."),
            ], 15),
        TEMA("**Giuseppe Catozzella: «Non dirmi che hai paura» – Fabio Geda: «Nel mare ci sono i coccodrilli»** – Quelle di Samia e Enaiat sono storie "
             "condivise da migliaia di profughi che affrontano il Viaggio. Descrivilo basandoti sui due libri e sull’attualità.\n\nNon scrivere sui libri "
             "e sugli autori in generale. I tuoi commenti e le tue considerazioni si devono riferire al tema proposto.", [], "250–300", [
                "## Načrt",
                ("Uvod: »il Viaggio« z veliko začetnico kot skupna usoda beguncev.", "Navezava na temo."),
                ("Samia: iz Mogadiša čez Etiopijo, Sudan in Saharo v Libijo, zapori in trgovci z ljudmi, čoln čez Sredozemlje.", "Konkretni prizori."),
                ("Enaiat: Pakistan, Iran, Turčija, Grčija, Italija; delo, skrivanje, nevarni prehodi meja in morja.", "Konkretni prizori."),
                ("Primerjava z današnjimi novicami o beguncih na Sredozemlju in balkanski poti.", "Aktualnost."),
                ("Sklep.", "Preštej besede (250–300)."),
             ], 20, delo="Giuseppe Catozzella: «Non dirmi che hai paura»; Fabio Geda: «Nel mare ci sono i coccodrilli»"),
    ],
}
