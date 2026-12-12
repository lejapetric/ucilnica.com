# Italijanščina, spomladanski rok 2014 (M141-221-1-1/2/3 osnovna, M141-222-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M141-221-1-4 (s transkripcijama posnetkov); razlage so naše.
LETO, ROK = 2014, "spomladanski"
DATUM = "sobota, 14. junij 2014"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m141-221-1-1/2014100714440697/?m=1412685846", 2: "https://www.ric.si/mma/m141-221-1-2/2014100714440774/?m=1412685847", 3: "https://www.ric.si/mma/m141-221-1-3/2014100714440807/?m=1412685848"},
    "VR": {1: "https://www.ric.si/mma/m141-222-1-1/2014100714441071/?m=1412685850", 2: "https://www.ric.si/mma/m141-222-1-2/2014100714441189/?m=1412685851", 3: "https://www.ric.si/mma/m141-222-1-3/2014100714441286/?m=1412685852"},
    "ocenjevanje": "https://www.ric.si/mma/m141-221-1-4/2014100714440918/?m=1412685849",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2014100714475351",
}
TOCKE = {("OR", 1): 55, ("OR", 2): 24, ("OR", 3): 30, ("VR", 1): 55, ("VR", 2): 24, ("VR", 3): 30}

VIRI = {
    "Alberghi a Roma": ("Da: superdossier.com, 5/1/2013", "Opisi šestih rimskih hotelov (A–F), ki jih je treba prirediti potrebam gostov."),
    "Greta Garbo": ("Da: ecodelcinema.com, 3/1/2013", "Življenje in kariera švedske igralke Grete Garbo, »Božanske«."),
    "Cane a passeggio trova 50.000 euro: se nessuno li reclama andranno al padrone": ("Da: Il Piccolo, 25/10/2012",
        "Pes je v gozdu pri Trstu našel torbo s 50.000 evri. Glagoli v oklepajih so ob vrzelih."),
    "Come scegliere il regalo giusto": ("Da: Internazionale 825, 11/12/2009", "Kako izbrati pravo darilo. Za vsako vrzel so štiri možnosti."),
    "Il rock nel sangue: alla batteria c’è Avery, talento di sei anni": ("Da: video.repubblica.it, 31/3/2013",
        "Šestletni ameriški bobnar Avery Molek. V vrzeli sodijo členi in predlogi."),
    "Intervista a Alessandro D’Avenia": ("youtube.com, 9/4/2013",
        "Profesor in pisatelj Alessandro D’Avenia o romanu »Bianca come il latte, rossa come il sangue«, filmu in vlogi učitelja."),
    "Onda Verde": ("GR3, Onda Verde, 23/1/2013", "Prometne informacije: sneg, nesreče, dela, megla in neurje na italijanskih avtocestah."),
    "«La nave dolce»: il sogno albanese che si trasformò in un incubo": ("Da: lacittanuova.milano.corriere.it; balcanicaucaso.org, 15/3/2013",
        "Dokumentarni film Danieleja Vicarija o ladji Vlora, ki je avgusta 1991 v Bari pripeljala dvajset tisoč Albancev."),
    "Riccardo III e altri cadaveri eccellenti": ("Da: nationalgeographic.it, 25/3/2013",
        "Pod parkiriščem v Leicestru so našli okostje, ki naj bi pripadalo kralju Rihardu III."),
    "Picasso e Monet rubati dal museo": ("Da: corriere.it, 17/10/2012",
        "Kraja sedmih slik iz muzeja Kunsthal v Rotterdamu. V vrzeli sodijo besede iz iste besedne družine."),
    "Rivive l’usanza del caffè sospeso": ("Da: napolicittasociale.it, 4/11/2012",
        "Neapeljska navada plačane kave za neznanca. Za vsako vrzel so štiri možnosti (zaimki in kazalni zaimki)."),
    "Roma, rapina rocambolesca con fumogeni, rubati gioielli dell’800 a Villa Giulia": ("Da: roma.repubblica.it, 31/3/2013",
        "Tatovi so z dimnimi bombami ukradli nakit iz etruščanskega muzeja. Glagoli v oklepajih so ob vrzelih."),
}

ONDA_VERDE = MIS("Onda Verde", [
    ("Il tratto di strada A6 tra Savona - Allacciamento A10 e Carmagnola è chiuso a tutto il traffico.", "F", "Zaprt je le za tovorna vozila."),
    ("Si consiglia agli automobilisti che viaggiano sull’A6 per Torino di prendere un’altra strada.", "V", "»Percorrere A7 oppure A26 o A21 per Torino«."),
    ("Si consiglia di fare molta attenzione su un tratto dell’autostrada A26 Genova – Gravellona – Toce perché c’è ___.", "la neve", "»neve tra …«."),
    ("È successo un incidente sull’A1 Milano – Bologna vicino a Lodi in direzione di ___.", "Milano", "»in direzione Milano«."),
    ("Il traffico prosegue lentamente anche sull’A14 … a causa dei ___.", "lavori", "»code per lavori«."),
    ("Sull’A1 tra Rioveggio e Roncobilaccio bisogna fare attenzione alla ___.", "nebbia", "»nebbia banchi«."),
    ("Un incidente ostacola il traffico sulla strada Firenze – Pisa – Livorno.", "V", "Med Ginestra Fiorentina in Montelupo."),
    ("Sull’A12 il traffico è fermo … per un ___.", "incidente", "»traffico bloccato per incidente«."),
    ("Gli automobilisti in viaggio sull’A3 devono diminuire la velocità … a causa di un ___.", "temporale", "»un temporale molto forte«."),
    ("Sulla strada A16 verso Canosa c’è una coda di ___ chilometri.", "2", "»code per due chilometri«."),
    ("Che cosa si raccomanda agli automobilisti per viaggiare sicuri d’inverno?", "Di avere le catene o gomme invernali.", "Zadošča en podatek."),
], navodilo="Nella registrazione sentirete la trasmissione radiofonica Onda Verde in cui s’informano gli automobilisti sulla situazione della "
            "viabilità. Segnate se l’affermazione è vera (V) o falsa (F), completate le frasi oppure rispondete con risposte brevi.")

OR = {
    1: {
        "A": [
            AB("Alberghi a Roma", {
                "A": "Hotel Castle – Numerose camere sono dotate di terrazza. Immerso in un ampio parco verde a soli 9 chilometri dal centro di Roma … "
                     "Le camere sono dotate di impianto di aria condizionata. Ambiente idoneo a ospitare disabili.",
                "B": "Hotel Giotto – Camere insonorizzate e silenziose … in una tranquilla area residenziale, a pochi minuti dal Vaticano e da Pineta "
                     "Sacchetti. L’albergo è dotato di un parcheggio sotterraneo custodito. Il ristorante offre le specialità nazionali.",
                "C": "Hotel Arcadia – Camere provviste di una piccola cassaforte. … vicino ai mezzi di trasporto e all’Aeroporto di Ciampino a Roma. "
                     "Palestra, Fitness, impianti e attrezzature per lo sport.",
                "D": "Hotel Tempio di Apollo – hotel 2 stelle con 16 camere … nel sito archeologico di Veio. Il ristorante presente all’interno della "
                     "struttura offre anche servizio in camera. La struttura accetta clienti con animali domestici.",
                "E": "Sei a Roma Accomodation – 15 camere. Si può richiedere una baby sitter per vigilare sui bambini. … lontano dal viavai del centro, "
                     "vicino alla stazione … Il residence dispone di parco giochi all’interno del proprio cortile.",
                "F": "Hotel Diocleziano – 4 stelle con 35 camere … nel cuore di Roma, a pochi metri dalla stazione ferroviaria Termini. In camera è "
                     "possibile connettersi a internet. Trattamenti termali a disposizione dei clienti.",
            }, [
                ("famiglie con bambini piccoli.", "E", "Otroško igrišče na dvorišču."),
                ("persone invalide.", "A", "»Ambiente idoneo a ospitare disabili«."),
                ("chi arriva a Roma con l’aereo.", "C", "Blizu letališča Ciampino."),
                ("chi vuole soggiornare nelle immediate vicinanze della sede della Chiesa cattolica.", "B", "»a pochi minuti dal Vaticano«."),
                ("chi vuole concedersi momenti di relax senza preoccuparsi per i figli.", "E", "Varuška na zahtevo."),
                ("chi viaggia con un cane.", "D", "Sprejemajo hišne živali."),
                ("chi arriva a Roma in treno.", "F", "Nekaj metrov od postaje Termini."),
                ("chi vuole fare cure termali.", "F", "»Trattamenti termali«."),
                ("chi non vuole rinunciare all’attività fisica.", "C", "Telovadnica in fitnes."),
                ("chi ha bisogno di usare il computer.", "F", "Internet v sobi."),
                ("chi ama la cucina italiana.", "B", "»specialità nazionali«."),
                ("chi possiede oggetti di valore.", "C", "Sef v sobi."),
                ("chi non vuole scendere al ristorante per mangiare.", "D", "»servizio in camera«."),
                ("chi non vuole rischiare il furto dell’auto.", "B", "Varovana podzemna garaža."),
            ], navodilo="Segnate con la lettera corrispondente all’annuncio la sistemazione adatta a:"),
            MIS("Greta Garbo", [
                ("Greta Garbo è cresciuta in una famiglia benestante.", "F", "»Di umili origini«: hči kmetice in smetarja."),
                ("Da bambina non le interessava molto giocare con gli amici.", "V", "»Bambina solitaria e timida«."),
                ("Quale tragico evento ha cambiato la sua vita giovanile?", "La malattia (la morte) del padre.", "Pri štirinajstih je morala zapustiti šolo."),
                ("La Garbo comincia ad interessarsi al cinema grazie ad un suo vecchio amico.", "F", "Režiserja je spoznala v veleblagovnici."),
                ("L’iscrizione alla Regia Accademia d’Arte Drammatica è un’impresa facile.", "F", "»Passata una difficile selezione«."),
                ("La futura attrice cambia il proprio cognome in Garbo sotto l’influsso del suo mentore.", "V", "Po nasvetu Mauritza Stillerja."),
                ("Il suo primo film è accettato bene dalla critica.", "F", "»piace al pubblico, ma non alla critica«."),
                ("Fuori dal set la Garbo conduce una vita molto riservata.", "V", "»difenderà sempre tenacemente la sua vita privata«."),
                ("Le donne che la Garbo interpreta sono bellissime, affascinanti, ma ___.", "infelici", "»irrimediabilmente infelici«."),
                ("Per il mondo del cinema di Hollywood l’attrice ha una personalità troppo particolare.", "V", "Aristokratski slog, daleč od zvezdniškega sistema."),
                ("Quale svolta nella tecnica cinematografica valorizza ulteriormente le sue capacità?", "Il film sonoro.", "Prehod iz nemega v zvočni film."),
                ("Come finiscono quasi tutti i personaggi da lei interpretati?", "Muoiono tragicamente.", "»a causa dell’amore trovano la morte«."),
                ("Qual è il titolo del film che segna la fine della sua carriera?", "Non tradirmi con me.", "Neuspeh iz leta 1941."),
            ], navodilo="Segnate se l’affermazione è vera (V) o falsa (F), rispondete con risposte brevi oppure completate con l’espressione adatta."),
        ],
        "B": [
            GL("Cane a passeggio trova 50.000 euro: se nessuno li reclama andranno al padrone", [
                ("Il suo cane, infatti, (1) ___ (ritrovare) un borsone nero", "ha ritrovato", "Passato prossimo."),
                ("Il padrone del cane (2) ___ (contattare) immediatamente le Forze dell’Ordine", "ha contattato", "Passato prossimo."),
                ("perché (3) ___ (sospettare) che i soldi provenissero da qualche furto", "sospettava / ha sospettato",
                 "Imperfetto ali passato prossimo; odvisnik v congiuntivu imperfetto kaže na preteklost."),
                ("Le Forze dell’Ordine (4) ___ (impegnarsi) a rintracciare la provenienza", "si sono impegnate", "Passato prossimo, ž. sp. množ."),
                ("(5) ___ (controllare) le denunce di furto", "controllando", "Gerundij."),
                ("se tra un anno nessuno avrà reclamato i 50 mila euro, … la somma (6) ___ (andare) al padrone", "andrà", "Prihodnjik."),
                ("l’ipotesi più accreditata (7) ___ (essere) che la somma derivi", "è", "Sedanjik."),
                ("probabilmente il malvivente (8) ___ (nascondere) il borsone", "ha nascosto", "Passato prossimo."),
                ("in un periodo in cui la crisi economica non (9) ___ (consentire)", "consente", "Sedanjik."),
                ("il signore triestino (10) ___ (potere) concedersi una vecchiaia serena", "potrà / potrebbe", "Prihodnjik ali pogojnik."),
            ], navodilo="Completate le frasi con le forme opportune dei verbi tra parentesi."),
            LMC("Come scegliere il regalo giusto", [
                ("Per fare dei buoni regali bisogna innanzitutto saper _1_.", ["conoscere", "guardare", "ascoltare", "parlare"], "C", "Poslušati, kaj ljudje govorijo."),
                ("Quando parlo con qualcuno … _2_ sempre di non farmi sfuggire niente.", ["provo", "voglio", "riesco", "cerco"], "D", "//Cercare di// + nedoločnik."),
                ("nominano i loro negozi _3_", ["favorevoli", "preferiti", "buoni", "personali"], "B", "Najljubše trgovine."),
                ("Qualcun altro si stupirà se _4_ regalate un quadro", ["gli", "lo", "ci", "li"], "A", "Dajalnik: njemu podarite."),
                ("Spesso un mazzo di _5_", ["carte", "fiori", "piante", "foglie"], "B", "Šopek rož."),
                ("Agli uomini _6_ di più ricevere portafogli", ["piacciono", "preferiscono", "piace", "preferisce"], "C", "Osebek je nedoločnik //ricevere// → ednina."),
                ("In _7_ caso, il segreto è capire i desideri", ["certo", "un", "tutto", "ogni"], "D", "//In ogni caso// = v vsakem primeru."),
                ("cerco sempre di fare regali _8_ dagli anniversari", ["dentro", "fuori", "vicino", "prima"], "B", "//Fuori da// = zunaj (obletnic)."),
            ], navodilo="Tra le soluzioni, elencate alla fine del testo rispettivamente per ogni numero, cerchiate quella giusta."),
            VRZ("Il rock nel sangue: alla batteria c’è Avery, talento di sei anni", [
                ("Il ragazzino viene (1) ___ Stati Uniti", "dagli", "//Da// + //gli//."),
                ("Ha iniziato (2) ___ età di quattro anni", "all’", "//All’età di//."),
                ("è già una piccola star fra (3) ___ appassionati", "gli", "Pred samoglasnikom //gli//."),
                ("già (4) ___ qualche tempo suona", "da", "//Da qualche tempo// = že nekaj časa."),
                ("suona (5) ___ locali", "nei", "//In// + //i//."),
            ], vrsta="cleni", navodilo="Completate il testo inserendo in ogni spazio vuoto una sola parola mancante (articolo o preposizione)."),
            TR(None, [
                ("Caro Paolo, ho saputo che hai avuto la promozione … → Gentile signor Paolo, ho saputo che (1) ___ la promozione", "ha avuto",
                 "Vljudnostna oblika = 3. os. ed."),
                ("… e che ti trasferisci in Spagna. → e che (2) ___ in Spagna.", "si trasferisce", "//Ti// → //si//, 3. os. ed."),
                ("Ti faccio le mie più sincere congratulazioni → (3) ___ faccio", "Le", "Vljudnostni dajalnik //Le//."),
                ("durante le tue visite in Italia → durante le (4) ___ visite", "Sue", "Vljudnostni svojilni pridevnik."),
                ("non dimenticarti di venire a trovare → non (5) ___", "si dimentichi", "Vljudnostni velelnik = congiuntivo: //non si dimentichi//."),
            ], navodilo="Riscrivi la cartolina per il signor Paolo. Usa la forma di cortesia.", poglavja=["zaimki_it", "congiuntivo_it"]),
        ],
    },
    2: {
        "A": [
            MIS("Intervista a Alessandro D’Avenia", [
                ("Dove lavora lo scrittore Alessandro D’Avenia?", "In una scuola. / A Milano.", "Je profesor."),
                ("Chi ha letto per primo il manoscritto del romanzo di Alessandro D’Avenia?", "I suoi studenti.", "»sono stati i primi a leggere il manoscritto«."),
                ("I ragazzi hanno influito sul contenuto del romanzo di Alessandro D’Avenia.", "V", "Po njihovih predlogih ga je prepisal."),
                ("Quale prova importante dovranno superare quest’anno i ragazzi di Alessandro D’Avenia?", "L’esame di maturità.", "»quest’anno fanno la maturità«."),
                ("Quanti anni ha il protagonista del romanzo?", "16.", "»un maschio sedicenne«."),
                ("Alessandro D’Avenia è soddisfatto del lavoro che svolge.", "V", "»la meravigliosa avventura della scuola«."),
                ("Alessandro D’Avenia ha proposto ai produttori cinematografici di girare il film.", "F", "»Non è stata un’idea mia«; prišli so producenti."),
                ("Nel film Luca Argentero interpreta", ["un attore.", "un professore.", "uno studente."], "B", "»un professore educatore«."),
                ("Secondo Alessandro D’Avenia un insegnante a scuola deve istruire ma anche ___ gli alunni.", "educare", "»istruire senza educare«."),
                ("Come vengono presentati i professori nella maggior parte dei film italiani?", "Disillusi, tristi, un po’ depressi.", "Zadošča en podatek."),
                ("Quale scena del film piace di più a Alessandro D’Avenia?", "Il ballo di Beatrice con Leo.", "Ples v Beatricini sobi."),
                ("Perché la storia d’amore fra Beatrice e Leo non continua?", "Perché Beatrice è malata (muore).", "»Beatrice sta male«."),
                ("A chi viene paragonata Beatrice, la ragazza di cui Leo è innamorato?", "Alla Beatrice di Dante. / A un angelo.", "»una donna angelo«."),
            ], navodilo="Nella registrazione sentirete l’intervista con Alessandro D’Avenia nella quale parla del suo romanzo Bianca come il latte, "
                        "rossa come il sangue e del film. Rispondete con risposte brevi, segnate se l’affermazione è vera (V) o falsa (F), cerchiate "
                        "l’affermazione giusta oppure completate le frasi."),
        ],
        "B": [ONDA_VERDE],
    },
    3: [
        PIS("Articolo per il sito della scuola", "Scrivi un articolo da pubblicare sul sito della scuola. Parla di un’escursione che la tua classe ha "
            "fatto quest’anno.", ["Scrivi quando l’avete fatta, dove siete andati e qual era il programma.", "Racconta qualche particolare interessante.",
            "Spiega perché ti è o non ti è piaciuta.", "Non dimenticare il titolo."], "100–120", [
                "## Načrt",
                ("Naslov.", "Ne pozabi ga."),
                ("Kdaj, kam, kakšen je bil program.", "Passato prossimo."),
                ("Zanimiva podrobnost ali dogodek.", "Imperfetto za opis."),
                ("Zakaj ti je bila izkušnja všeč ali ne.", "Preštej besede (100–120)."),
            ], 10),
        TEMA("Scrivi un tema di 220–250 parole, scegliendo uno dei seguenti titoli:", [
            "**Le tecnologie ci uniscono o ci isolano?** – Oggi le persone preferiscono occuparsi dei loro aggeggi elettronici invece di stare a tavola "
            "a chiacchierare. E senza cellulari ed internet si sentono completamente tagliate fuori dal mondo.",
            "**La scuola: diritto o dovere?** – Il diritto all’istruzione è un diritto umano fondamentale, eppure sembra che molti ragazzi vedano la "
            "scuola come un tormento.",
        ], "220–250", [
            "## Načrt (tema 1, tehnologija)",
            ("Uvod: telefon za mizo, primer iz vsakdana.", "Navezava na naslov."),
            ("Kako nas povezuje: stiki na daljavo, informacije.", "Prvi vidik."),
            ("Kako nas osamlja: manj pogovora v živo, odvisnost.", "Drugi vidik."),
            ("Tvoje mnenje in sklep.", "Preštej besede (220–250)."),
        ], 20),
    ],
}

VR = {
    1: {
        "A": [
            MIS("«La nave dolce»: il sogno albanese che si trasformò in un incubo", [
                ("Il film La nave dolce", ["è stato inserito in gara alla Mostra del cinema di Venezia.", "è stato scartato dalla Mostra del cinema di Venezia.",
                 "è stato presentato fuori gara alla Mostra del cinema di Venezia.", "è stato scelto come miglior film fuori concorso."], "C",
                 "»evento speciale fuori concorso«."),
                ("La nave dolce è un film", ["documentario.", "di avventura.", "di fantascienza.", "di guerra."], "A", "»un docufilm«."),
                ("Vlora è una nave", ["passeggeri.", "militare.", "da carico.", "traghetto."], "C", "»vecchio e malandato mercantile«."),
                ("A quando risalgono i fatti narrati nel film?", "All’agosto del 1991.", "7. in 8. avgust 1991."),
                ("Perché a Durazzo la nave non è stata scaricata?", "La nave è stata assaltata dalla folla.", "Dvajset tisoč Albancev se je vkrcalo."),
                ("Che cosa sperano i passeggeri della nave?", "Sperano in un futuro migliore.", "»alla ricerca di un futuro migliore«."),
                ("Quale porto italiano ha raggiunto la nave?", "Bari.", "Preusmerjena iz Brindisija v Bari."),
                ("Il sindaco voleva sistemare i profughi", ["in un campo di prefabbricati.", "in un campo di tende.", "allo stadio comunale.",
                 "presso le famiglie baresi."], "B", "»allestire una tendopoli«."),
                ("I profughi non sono stati sistemati in un campo di accoglienza", ["per decisione del sindaco della città.", "per ordine dello Stato italiano.",
                 "perché sono stati rimpatriati subito.", "perché i baresi non li volevano nella loro città."], "B", "Vlada jih je zaprla na stadion."),
                ("Qual è stata la sorte dei 20.000 albanesi della nave Vlora?", "Sono stati tutti rimpatriati (tranne 1500 persone che sono riuscite a scappare).",
                 "»vengono successivamente rimpatriati«."),
                ("Dopo il terribile dramma della nave Vlora gli sbarchi sono cessati.", "F", "»non si sono mai più fermati«."),
                ("Dopo il drammatico episodio del Vlora gli immigrati sono considerati come", ["persone a cui bisogna dare una nuova opportunità.",
                 "dei poveracci da rinchiudere nei centri di accoglienza.", "un arricchimento della società italiana.", "un problema da risolvere al più presto."],
                 "D", "»un’emergenza, un problema, un virus da debellare«."),
                ("Tutte le interviste sono state fatte nel 1991.", "F", "Posnetki iz leta 1991 se izmenjujejo z današnjimi intervjuji."),
                ("I protagonisti intervistati sono riconoscibili", ["dal racconto della persona intervistata.", "dal racconto dell’intervistatore.",
                 "dai sottotitoli che appaiono nel sottopancia.", "dalle testimonianze riportate dalla polizia comunale."], "A", "»la loro storia … emerge dal racconto«."),
                ("Con questo film il regista illustra la psicologia delle masse di profughi.", "F", "Pozornost usmeri z množice na posameznika."),
                ("La vicenda dei profughi albanesi raccontata nel film", ["ha un lieto fine.", "finisce tragicamente.", "è interrotta.", "non finisce affatto."], "D",
                 "»non ha né lieto fine né un epilogo tragico, è ancora in atto«."),
            ], navodilo="Cerchiate l’affermazione giusta, rispondete con risposte brevi oppure segnate se l’affermazione è vera (V) o falsa (F)."),
            MIS("Riccardo III e altri cadaveri eccellenti", [
                ("Per arrivare alla tomba del re più disprezzato della storia inglese gli archeologi", ["hanno dovuto minare un palazzo antico.",
                 "hanno scavato una zona riservata alla sosta dei veicoli.", "hanno consultato l’opera di Shakespeare.", "sono dovuti servirsi di altre riesumazioni."],
                 "B", "Kopali so pod parkiriščem."),
                ("L’immagine inconfondibile che Shakespeare attribuisce a Riccardo III è quella di ___.", "un uomo deforme (un gobbo, uno zoppo)", "Zadošča ena oznaka."),
                ("Riccardo III", ["fu un personaggio inventato da Shakespeare.", "fu il vincitore della battaglia di Bosworth.", "fu un discendente della casata Tudor.",
                 "fu un re senza scrupoli."], "D", "Pobil je skoraj vso družino, da bi prišel na prestol."),
                ("Le riesumazioni dei cadaveri aiutano gli esperti", ["a trovare il luogo del seppellimento del defunto.",
                 "a trovare dati importanti per risolvere questioni giudiziarie.", "a capire i cambiamenti geologici.", "a capire il carattere del defunto."], "B",
                 "DNK kot dokaz na sodišču."),
                ("Secondo la storia Riccardo III", ["è stato ferito e lasciato sul campo di battaglia.", "è stato esposto alle torture dei cittadini.",
                 "è stato torturato a morte nella piazza della città.", "è stato ucciso e portato nella piazza della città."], "D",
                 "Truplo so razstavili na trgu v Leicestru."),
                ("Oltre al cadavere, che cosa hanno trovato gli archeologi sotto il parcheggio?", "Le fondamenta di un convento francescano. / Una punta di freccia.",
                 "Oboje omenja besedilo."),
                ("Nella frase «…una punta di freccia conficcata nella gamba …», l’espressione conficcata può essere sostituita con:", ["appuntita", "estratta",
                 "infilata", "tagliata"], "C", "//Conficcare// = zabiti, zapičiti."),
                ("Per confermare l’identità delle ossa ritrovate gli esperti", ["confronteranno il materiale genetico trovato con quello della sorella di Riccardo III.",
                 "si serviranno anche della ricostruzione del volto di Riccardo III.", "analizzeranno le possibili teorie sulla causa della morte.",
                 "useranno una sostanza chimica per trovare un discendente della famiglia."], "B",
                 "Rekonstrukcija obraza za primerjavo s portreti. DNK primerjajo s potomcem sestre, ne s sestro."),
                ("Quali esperti oltre agli archeologi fanno parte del team? (vsaj trije)", "Patologi forensi, esperta di identificazione cranio-facciale, genetisti, studiosi delle armi.",
                 "Za točko so potrebni vsaj trije."),
                ("Caroline Wilkinson si è servita anche delle opere d’arte per portare a termine il suo lavoro.", "V", "Primerja z »ritratti d’epoca«."),
                ("Dopo la conferma dell’identità, i resti di Riccardo III verranno conservati nel museo di Leicester.", "F", "Pokopali ga bodo v stolnici."),
            ], navodilo="Cerchiate l’affermazione giusta, cercate l’espressione richiesta, rispondete con risposte brevi oppure segnate se l’affermazione "
                        "è vera (V) o falsa (F)."),
        ],
        "B": [
            VRZ("Picasso e Monet rubati dal museo", [
                ("che ospita un’(1) ___ (esporre) temporanea", "esposizione", "Razstava."),
                ("Sette (2) ___ (dipingere), fra cui capolavori di Pablo Picasso", "dipinti", "Slike, m. sp. množ."),
                ("Emily Ansenk, la (3) ___ (dirigere) del museo", "direttrice / dirigente", "Ž. sp."),
                ("presidente della compagnia (4) ___ (assicurare)", "assicurativa", "Pridevnik: zavarovalna."),
                ("Quella del (5) ___ (collezionare) che commissiona il furto", "collezionista", "Zbiratelj."),
                ("Quando si sente di (6) ___ (miracolo) ritrovamenti", "miracolosi", "Pridevnik, m. sp. množ."),
            ], vrsta="lessico", navodilo="Completate con le parole che hanno la stessa base lessicale delle parole tra parentesi."),
            LMC("Rivive l’usanza del caffè sospeso", [
                ("c’era in passato un’usanza molto curiosa: _1_ del «caffè sospeso»", ["questa", "quel", "quello", "quella"], "D", "Kazalni zaimek za //l’usanza//."),
                ("pagato da un altro cliente, che _2_ aveva lasciato appunto in sospeso", ["ne", "ci", "lo", "si"], "C", "//Lo// = kavo."),
                ("per _3_, nel corso della giornata,", ["colui", "cui", "uno", "chi"], "D", "//Per chi// = za tistega, ki."),
                ("_4_ avesse desiderio", ["ne", "ci", "lo", "si"], "A", "//Averne desiderio// = imeti željo po tem."),
                ("ma non _5_ poteva permettere", ["lo si", "se ne", "se lo", "ce lo"], "C", "//Permettersi qualcosa// → //se lo poteva permettere//."),
                ("un piccolo segno della _6_ proverbiale solidarietà", ["nostra", "loro", "propria", "sua"], "B", "Solidarnost Neapeljčanov."),
            ], navodilo="Tra le soluzioni, elencate alla fine del testo rispettivamente per ogni numero, cerchiate quella giusta.",
               poglavja=["zaimki_it"]),
            GL("Roma, rapina rocambolesca con fumogeni, rubati gioielli dell’800 a Villa Giulia", [
                ("Dopo (1) ___ (rinchiudere) i custodi di turno nella guardiola", "aver rinchiuso", "//Dopo// + nedoločnik preteklika."),
                ("(2) ___ (salire) nella Sala degli ori", "sono saliti", "//Salire// z //essere//."),
                ("Il furto, (3) ___ (avvenire) la scorsa notte", "avvenuto", "Deležnik."),
                ("Al momento del furto (4) ___ (esserci) nella Sala degli ori dei reperti", "c’erano", "Imperfetto, množina."),
                ("se fossero stati immessi sul mercato (5) ___ (potere) fruttare", "avrebbero potuto", "Neresnični pogoj v preteklosti."),
                ("«I ladri … (6) ___ (frantumare) con un’ascia tre vetrine", "hanno frantumato", "Passato prossimo."),
                ("all’interno delle quali (7) ___ (trovarsi) dei gioielli", "si trovavano", "Imperfetto."),
                ("Ne (8) ___ (prendere) solo alcuni", "hanno presi", "Z //ne// se deležnik ujema s količino (//alcuni//)."),
                ("Nei prossimi giorni (9) ___ (esaminare) i filmati", "esamineranno / saranno (verranno) esaminati", "Prihodnjik ali trpnik."),
                ("hanno eseguito il furto (10) ___ (utilizzare) dei fumogeni", "utilizzando", "Gerundij."),
            ], navodilo="Completate le frasi con le forme opportune dei verbi tra parentesi."),
            TR(None, [
                ("Marco si aspettava da mu boš pomagal rešiti ta problem.", "che lo aiutassi (avresti aiutato) a risolvere questo problema",
                 "//Aspettarsi che// + congiuntivo imperfetto ali prihodnost v preteklosti."),
                ("Non ha saputo rispondere alle domande del professore ker je preskočil zadnja tri poglavja knjige.",
                 "perché aveva saltato gli ultimi tre capitoli del libro", "Trapassato prossimo; ali gerundij //avendo saltato//."),
                ("Adorava tanto quell’attrice in je hodil vsak večer v gledališče, da bi jo videl.", "e tutte le sere (ogni sera) andava a teatro per vederla",
                 "Imperfetto za ponavljanje; //per// + nedoločnik."),
            ], navodilo="Traducete in italiano.", tocke=[2, 2, 2], poglavja=["congiuntivo_it", "futuro_condizionale_it", "besedisce_it"]),
        ],
    },
    2: {
        "A": [
            MIS("Intervista a Alessandro D’Avenia", [
                ("Quali professioni esercita Alessandro D’Avenia?", "Professore e scrittore.", "Za točko sta potrebna oba."),
                ("Gli studenti di Alessandro D’Avenia", ["hanno suggerito alcuni cambiamenti del romanzo.", "hanno partecipato alla sceneggiatura del film.",
                 "hanno suggerito dei cambiamenti di alcune scene del film."], "A", "Po njihovih predlogih je roman prepisal."),
                ("L’idea del film è stata degli studenti di Alessandro D’Avenia.", "F", "Prišli so producenti."),
                ("La realizzazione del film è stata facilitata dal fatto che lo stile di scrittura nel romanzo è simile alla sceneggiatura.", "V",
                 "»capitoli molto brevi, quasi delle scene«."),
                ("Il protagonista del romanzo è bravo a esprimere con le parole i suoi sentimenti.", "F", "Šestnajstletniku manjka »alfabeto sentimentale«."),
                ("A chi assomiglia Luca Argentero nel film?", "A Alessandro D’Avenia. / All’autore.", "»un professore educatore che ti assomiglia«."),
                ("Con questo film l’autore voleva mettere in risalto", ["le debolezze del sistema scolastico italiano.", "l’inefficacia dei professori a istruire gli studenti.",
                 "i pregi degli insegnanti che educano gli studenti."], "C", "»un professore fiero di fare il professore«."),
                ("Qual è l’immagine del professore tipico nei film italiani?", "Disilluso, triste, un po’ depresso.", "Zadošča en podatek."),
                ("D’Avenia ritiene che un professore è davvero bravo quando rende allo studente più semplice la vita.", "F", "»gli complica la vita, non gliela semplifica«."),
                ("Secondo D’Avenia l’armonia dell’universo è racchiusa nel ___.", "ballo fra un uomo e una donna", "Metafora harmonije vesolja."),
                ("La scena del ballo fra Beatrice e Leo piace molto a D’Avenia perché", ["rappresenta l’alfabeto sentimentale.",
                 "racchiude il significato di tutto il romanzo.", "promette qualche cosa di grandissimo."], "B", "»in miniatura l’intero libro«."),
                ("A chi paragona D’Avenia la ragazza di cui è innamorato Leo?", "Alla Beatrice di Dante. / A un angelo.", "»una donna angelo«."),
                ("Beatrice aiuta Leo a maturare.", "V", "Iz »stupidotto superficiale« ga povzdigne."),
            ], navodilo="Nella registrazione sentirete l’intervista con Alessandro D’Avenia nella quale parla del suo romanzo Bianca come il latte, "
                        "rossa come il sangue e del film. Rispondete con risposte brevi, cerchiate l’affermazione giusta, segnate se l’affermazione è "
                        "vera (V) o falsa (F) oppure completate le frasi."),
        ],
        "B": [ONDA_VERDE],
    },
    3: [
        PIS("Componimento", "La Dichiarazione Universale dei Diritti Umani è un documento redatto e promosso dalle Nazioni Unite e statuisce che «gli "
            "esseri umani nascono liberi ed eguali in dignità e diritti». Purtroppo molti diritti fondamentali della persona vengono tuttora violati."
            "\n\nBasandoti su esempi concreti, esprimi quali sono, secondo te, i diritti più violati e come si potrebbero tutelare meglio.", [], "150–180", [
                "## Načrt",
                ("Uvod: Splošna deklaracija in razkorak z resničnostjo.", "Kratko."),
                ("Najbolj kršene pravice s konkretnimi primeri (izobraževanje, svoboda govora, otroško delo, enakost spolov).", "Prvi del naloge."),
                ("Kako bi jih bolje zaščitili (mednarodne organizacije, izobraževanje, mediji, posameznik).", "Drugi del; pogojnik."),
                ("Sklep.", "Preštej besede (150–180)."),
            ], 10),
        TEMA("**Attraverso la confessione liberatoria che fa a Olivia, Lorenzo riscopre chi è veramente.** – Confronta lo stato d’animo di Lorenzo prima "
             "che si isolasse in cantina con quello nuovo, raggiunto grazie al dolore vissuto insieme alla sorella.", [], "250–300", [
                "## Načrt",
                ("Uvod: Lorenzova izpoved Olivii.", "Navezava na naslov."),
                ("Prej: igranje vloge, laži, prezir do vrstnikov, umik v klet.", "Prvi del primerjave."),
                ("Skupna bolečina: Olivijina kriza, Lorenzova skrb zanjo.", "Konkretni prizori."),
                ("Potem: odkritost, odgovornost, pripravljenost na svet.", "Drugi del primerjave."),
                ("Sklep.", "Preštej besede (250–300)."),
             ], 20, delo="Niccolò Ammaniti: «Io e te»"),
    ],
}
