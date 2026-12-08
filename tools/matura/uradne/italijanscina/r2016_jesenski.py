# Italijanščina, jesenski rok 2016 (M162-221-1-1/2/3 osnovna, M162-222-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M162-221-1-4 (s transkripcijama posnetkov); razlage so naše.
LETO, ROK = 2016, "jesenski"
DATUM = None
RIC = {
    "OR": {1: "https://www.ric.si/mma/m162-221-1-1/2017040714242751/?m=1491567826", 2: "https://www.ric.si/mma/m162-221-1-2/2017040714242829/?m=1491567828", 3: "https://www.ric.si/mma/m162-221-1-3/2017040714242941/?m=1491567828"},
    "VR": {1: "https://www.ric.si/mma/m162-222-1-1/2017040714243134/?m=1491567831", 2: "https://www.ric.si/mma/m162-222-1-2/2017040714243208/?m=1491567832", 3: "https://www.ric.si/mma/m162-222-1-3/2017040714243322/?m=1491567832"},
    "ocenjevanje": "https://www.ric.si/mma/m162-221-1-4/2017040714243021/?m=1491567830",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2017041113195707",
}
TOCKE = {("OR", 1): 54, ("OR", 2): 25, ("OR", 3): 35, ("VR", 1): 56, ("VR", 2): 25, ("VR", 3): 35}

VIRI = {
    "Che cosa va in onda oggi sulla Rai?": ("Da: Telepiù, N. 40, 4–10 ottobre 2014",
        "Televizijski spored treh programov RAI za sredo, 8. oktobra (od jutra do noči). Spored je v uradni poli kot slika."),
    "«Così si impara a diventare angeli della strada»": ("Adattato da: iodonna.it, 6/12/2014",
        "Dvajset let prostovoljske organizacije City Angels iz Milana: ustanovitelj Mario Furlan, prostovoljka Morgana in tečaj za nove člane."),
    "Il semaforo che piace a pedoni e automobilisti": ("Tratto da: Focus, maggio 2014",
        "Pametni semafor Scoot v Londonu prilagaja zeleno luč številu pešcev. Za vsako vrzel so štiri možnosti."),
    "Insegnami a vivere": ("Tratto dal blog «nonsolomamma»: d.repubblica.it, 10/10/2014",
        "Avtorica, ki nikoli ni bila družabna, opazuje svojo novo varuško Janet, 22-letno Američanko, ki v nekaj dneh spozna pol Milana."),
    "Nostradamus": ("Tratto da: focus.it, 3/10/2014", "Kratek odlomek o francoskem zdravniku in preroku. V vrzeli sodijo členi in predlogi."),
    "Intervista alla scrittrice Paola Staccioli": ("radioromacapitale.it, 20/10/2014",
        "Radijski intervju z avtorico knjige »Fatto a mano« o nekdanjih rimskih brivcih, ki so opravljali tudi manjše kirurške posege."),
    "Buone notizie": ("primaradio.it, 6/12/2014",
        "Radijska oddaja samih dobrih novic: avto na vetrni pogon, govoreča palica za slepe, recikliranje v Italiji in medvedek robot v bolnišnici."),
    "Le dame del Pollaiolo": ("Adattato da: iodonna.it, 15/11/2014",
        "Pisatelj Giuseppe Scaraffia si je za štiri portrete dam bratov Pollaiolo izmislil njihove skrivne misli."),
    "Come cambia il costume. Le famiglie senza matrimonio": ("Adattato da: istat.it, 23/3/2015",
        "Sociolog Marzio Barbagli o izvenzakonskih skupnostih v Italiji, s štirimi preglednicami ISTAT (tretja prikazuje sobivanje po spolu in vrsti sobivanja)."),
    "Voce del dizionario: bandito": ("Da: dizionari.corriere.it, 8/1/2015", "Slovarsko geslo za besedo //bandito//."),
    "Arte, il «tesoretto di Hitler»": ("Adattato da: ilsecoloxix.it, 17/12/2014",
        "V münchenskem stanovanju Corneliusa Gurlitta so našli okoli 1500 umetnin, ki so jih zaplenili nacisti."),
    "Il «tesoro di Hitler»: l’ultimo capolavoro": ("Adattato da: ilsecoloxix.it, 17/12/2014",
        "Nadaljevanje zgodbe: v Gurlittovem kovčku so našli še Monetovo sliko. Glagoli v oklepajih so ob vrzelih."),
    "«Sì al velo, no al trucco»": ("Tratto da: ansa.it, 3/11/2014",
        "Nova turška šolska pravila prepovedujejo ličila, tetovaže in piercinge, dovoljujejo pa naglavno ruto. V vsako vrzel sodi ena beseda."),
}

BUONE_NOTIZIE = MIS("Buone notizie", [
    "## La prima notizia",
    ("Su quale parte dell’automobile si trova il generatore?", "Sul tetto.", "»un generatore posto sul tetto«."),
    ("Quale elemento naturale fa funzionare la macchina?", "Il vento. / L’aria.", "Generator pretvarja veter v elektriko."),
    ("Per completare la fase sperimentale ci vorranno ancora molti soldi.", "F", "Govorijo o »costi contenuti«."),
    ("L’energia necessaria per muovere la macchina si produce con il contatto fra", ["metallo – metallo.", "metallo – tessuto.", "plastica – metallo."], "A",
     "Zastavica je prevlečena s tanko kovinsko plastjo in udarja ob drugo kovino."),
    "## La seconda notizia",
    ("Per chi è stato prodotto il bastone safe-walk?", "Per i non vedenti.", "»il bastone che parla ai non vedenti«."),
    ("Perché è particolare questo bastone?", "Comunica con la voce.", "Opozarja z besedami, npr. »ostacolo alla tua destra«."),
    ("Safe-walk è stato ideato da due scienziati americani.", "F", "Projekt je »tutto italiano«."),
    ("Il bastone è già in vendita in Italia.", "F", "»Presto il dispositivo sarà disponibile sul mercato.«"),
    "## La terza notizia",
    ("Il Piemonte ricicla più della metà dei rifiuti.", "V", "Sedem dežel, med njimi Piemont, je preseglo 50 %."),
    ("Negli ultimi anni la produzione dei rifiuti è in aumento.", "F", "Od leta 2010 je »in costante calo«."),
    "## La quarta notizia",
    ("L’orsetto robot … serve come ___ per i bambini e come aiuto per i medici.", "giocattolo", "»gioca con i bambini e supporta i medici«."),
    ("Negli occhi ha delle videocamere, nelle orecchie ha dei ___ e il suo corpo è sensibile al ___.", "microfoni … tatto",
     "»sensori tattili«. Vsak pravilni del prinese 1 točko."),
], tocke=[1] * 11 + [2], navodilo="Nella registrazione sentirete il giornale radio delle Buone notizie, una trasmissione radiofonica che trasmette solo "
   "buone notizie provenienti da tutto il mondo. Rispondete con risposte brevi, segnate se l’affermazione è vera (V) o falsa (F), cerchiate la risposta "
   "giusta oppure completate le frasi.")

OR = {
    1: {
        "A": [
            AB("Che cosa va in onda oggi sulla Rai?", {"Rai 1": "Rai 1", "Rai 2": "Rai 2", "Rai 3": "Rai 3"}, [
                ("I programmi della rete iniziano con uno spettacolo televisivo.", "Rai 2", "Rai 2 se začne ob 6.15 z oddajo Supermax TV (»Varietà«)."),
                ("Alla trasmissione partecipano persone qualificate per consigliare sulle spese familiari.", "Rai 1",
                 "»A conti fatti«: strokovnjaki svetujejo družinam v korist potrošnikov."),
                ("La trasmissione dà suggerimenti su cosa preparare per il pranzo.", "Rai 1", "»La prova del cuoco« ob 12.00."),
                ("Seguendo la trasmissione si possono imparare molte cose sulle malattie.", "Rai 3", "»Elisir« o sladkorni bolezni in ščitnici."),
                ("Segue questo canale chi ama gli sceneggiati all’insegna del giallo.", "Rai 2", "Kriminalne nanizanke Castle, NCIS, Hawaii Five-0."),
                ("La trasmissione include film documentari sulla natura.", "Rai 3", "»Geo« z dokumentarci."),
                ("Le notizie locali vanno regolarmente in onda con i programmi informativi.", "Rai 3", "TGR, regionalna poročila."),
                ("Si propone in prima visione tv un film spagnolo a puntate.", "Rai 1", "»Velvet«, španska nadaljevanka (Spagna 2013), »1ª Tv«."),
                ("La trasmissione aiuta a ritrovare persone scomparse.", "Rai 3", "»Chi l’ha visto?«"),
                ("La trasmissione è dedicata ad un cantante italiano.", "Rai 2", "»Emozioni« o Enzu Jannacciju."),
            ], navodilo="Osservate attentamente i programmi delle reti Rai e completate la tabella segnando con una crocetta la rete alla quale si "
                        "riferisce la descrizione."),
            MIS("«Così si impara a diventare angeli della strada»", [
                ("I City Angels sono un’associazione attiva nell’ultimo decennio.", "F", "Delujejo že dvajset let (od 1994)."),
                ("I City Angels si possono riconoscere da lontano.", "V", "Uniforma: modra čelada, rdeča jopa."),
                ("I City Angels si muovono in gruppo.", "V", "»in piccole squadre compatte«."),
                ("Quale premio è stato assegnato all’associazione?", "L’Ambrogino d’Oro.", "»vanta ormai due Ambrogini d’Oro«."),
                ("I City Angels sono attivi in diverse città italiane.", "V", "17 sedežev v Italiji."),
                ("I City Angels sono un’associazione fondata dal Comune di Milano.", "F", "Ustanovil jo je novinar Mario Furlan; oblasti so bile sprva nezaupljive."),
                ("Tra i membri dei City Angels ci sono anche dei minorenni.", "F", "Člani so stari od 18 do 70 let."),
                ("In servizio i City Angels usano i soprannomi.", "V", "»S’identificano con dei nickname«."),
                ("Morgana si vergogna del suo passato.", "F", "Pripoveduje ga »con l’orgoglio«."),
                ("Morgana ha deciso di diventare una City Angel del tutto spontaneamente.", "F", "K vpisu jo je spodbudila mama."),
                ("Prima di scendere in strada i City Angels devono seguire un programma di addestramento.", "V", "Tečaj traja 9 tednov."),
                ("Come devono agire i City Angels quando assistono a un caso di aggressione fisica?", "Portare via (allontanare) la vittima.",
                 "»portate via la vittima«."),
                ("Quale precauzione devono prendere i City Angels per evitare infezioni?", "Indossare guanti in lattice.", "Za dotikanje krvavečih oseb."),
                ("Secondo Furlan oggi Milano è più pericolosa rispetto a vent’anni fa.", "F", "To je le vtis, ki ga ustvarjajo mediji."),
                ("Quale richiesta dei bisognosi d’aiuto non riescono a soddisfare?", "Trovare loro un lavoro.", "»quando un senzatetto ci prega di trovargli lavoro«."),
                ("Fra quelle elencate cerchiate le DUE attività che vengono svolte dai City Angels.", ["Aiutano le persone derubate.",
                 "Assistono gli anziani a domicilio.", "Offrono consulenza agli immigrati.", "Procurano cibo ai bisognosi.", "Organizzano corsi di autodifesa.",
                 "Accolgono i senzatetto nelle loro case."], "A, D",
                 "Posredujejo pri tatvinah in delijo obroke. F ne drži: brezdomce sprejemajo v svoje centre, ne domov. Vsak pravilni odgovor prinese 1 točko."),
            ], tocke=[1] * 15 + [2], navodilo="Cerchiate l’affermazione o la risposta giusta oppure rispondete con risposte brevi."),
        ],
        "B": [
            LMC("Il semaforo che piace a pedoni e automobilisti", [
                ("Un semaforo così intelligente _1_ capire quanti pedoni", ["per", "di", "da", "a"], "C", "//Così … da// + nedoločnik = tako …, da."),
                ("succede a Londra, _2_ il sindaco Boris Johnson ha presentato Scoot", ["perché", "quando", "siccome", "dove"], "D", "Kraj: //dove//."),
                ("presto in funzione negli _3_ della città", ["angoli", "incroci", "scenari", "siti"], "B", "Semaforji stojijo na križiščih."),
                ("regola i tempi del verde _4_ anche l’ultimo gruppo possa arrivare", ["in modo che", "dato che", "prima che", "senza che"], "A",
                 "Namen: //in modo che// + congiuntivo."),
                ("le telecamere _5_ sotto controllo il sistema", ["vedranno", "terranno", "riprenderanno", "saranno"], "B", "//Tenere sotto controllo//."),
                ("è ancora in _6_ del verde", ["aspettativa", "attenzione", "arrivo", "attesa"], "D", "//In attesa di// = čakajoč na."),
                ("non _7_ le auto a una sosta inutile", ["ferma", "costringe", "dirige", "spinge"], "B", "//Costringere qualcuno a qualcosa//."),
                ("per suggerire al _8_ la velocità da tenere", ["conducibile", "condottiero", "conducente", "conduttore"], "C", "//Il conducente// = voznik."),
            ], navodilo="Tra le soluzioni elencate alla fine del testo rispettivamente per ogni numero, cerchiate quella giusta."),
            GL("Insegnami a vivere", [
                ("Il numero di volte in cui (1) ___ (mettere) piede in una discoteca", "ho messo", "Passato prossimo; izkušnja do danes."),
                ("non mi (2) ___ (andare) di fare le ore piccole", "andava", "Imperfetto: trajno stanje v preteklosti."),
                ("trascorrere una notte (3) ___ (passare) da un bar all’altro", "passando", "Gerundij."),
                ("se non fossi quella che sono, il fenomeno … mi (4) ___ (sorprendere) di meno", "sorprenderebbe", "Pogojnik sedanji v neresničnem pogoju."),
                ("la mia ammirazione e la mia incredulità mi (5) ___ (costringere)", "costringono / hanno costretta", "Dva osebka → 3. os. množ."),
                ("affinché ci (6) ___ (aiutare) a domare il nostro caos", "aiutasse", "//Affinché// + congiuntivo imperfetto (glavni stavek v preteklosti)."),
                ("Il giorno due (7) ___ (iscriversi) a una pagina Facebook", "si è iscritta", "Passato prossimo, ž. sp. (Janet)."),
                ("il giorno tre (8) ___ (essere) già membro attivo", "era", "Imperfetto: stanje."),
                ("anche se (9) ___ (essere) solo per un giorno", "fosse", "Hipotetično: congiuntivo imperfetto."),
            ]),
            VRZ("Nostradamus", [
                ("grazie (1) ___ libro Le profezie", "al", "//Grazie a// + //il//."),
                ("gli attribuisce (2) ___ previsione degli eventi", "la", "Določni člen ž. sp."),
                ("dalla Rivoluzione francese (3) ___ sbarco sulla Luna", "allo", "//Da … a//; pred //sb-// stoji //lo//."),
                ("sono ricche (4) ___ simbolismi", "di", "//Ricco di//."),
                ("ogni interprete … è (5) ___ disaccordo con gli altri", "in", "//Essere in disaccordo//."),
            ], vrsta="cleni", navodilo="Completate il seguente brano con articoli e preposizioni semplici o articolate."),
            TR(None, [
                ("(Il capitale / La capitale) dell’Islanda è Reykjavik.", "La capitale", "//La capitale// = glavno mesto; //il capitale// = kapital."),
                ("È ormai raro trovare (numerose famiglie / famiglie numerose) in Italia.", "famiglie numerose",
                 "//Famiglie numerose// = številčne družine; //numerose famiglie// = veliko družin."),
                ("Il nonno ha preso il nipote tra (i bracci / le braccia) per consolarlo.", "le braccia", "Roke človeka: //le braccia//."),
                ("In pasticceria si usano spesso anche (uovo) ___ in polvere.", "uova", "Nepravilna množina: //l’uovo → le uova//."),
                ("Ho ricevuto (centinaio) ___ di lettere di ringraziamenti.", "centinaia", "//Il centinaio → le centinaia//."),
            ], navodilo="4.1 Scegliete la risposta giusta e cerchiatela. 4.2 Completate con la forma plurale delle parole tra parentesi.",
               poglavja=["samostalnik_pridevnik_it", "besedisce_it"]),
        ],
    },
    2: {
        "A": [
            MIS("Intervista alla scrittrice Paola Staccioli", [
                ("Il libro «Fatto a mano» parla delle curiosità di Roma.", "V", "»le curiosità della nostra città e dei mestieri«."),
                ("Il mestiere del barbiere oggi non esiste più.", "F", "Poklic ostaja, le imenuje se drugače."),
                ("Per dire «barbiere» oggi si preferisce usare l’espressione ___ da ___.", "parrucchiere … uomo",
                 "Potrebna sta oba dela. RIC ne sprejme »uomo e donna« ali »donna«."),
                ("Sull’insegna della bottega c’era scritto barbiere o ___.", "barberia", "»«Barbiere» o anche «Barberia»«."),
                ("All’inizio del ’900 esistevano a Roma i barbieri ambulanti e i barbieri che ___.", "avevano la bottega", "Brivci z lastno delavnico."),
                ("I barbieri della meluccia lavoravano per la strada.", "V", "»stavano per la strada«."),
                ("Perché i barbieri mettevano una mela in bocca al cliente?", "La guancia era più gonfia e potevano raderla meglio.", "»la guancia era più gonfia«."),
                ("Che fine faceva la mela al termine della giornata?", "L’ultimo cliente del giorno la mangiava.", "»il fortunato poi era l’ultimo«."),
                ("Una volta si andava dal barbiere anche per fare il prelievo del sangue.", "V", "»prelievi di sangue, venivano tranquillamente fatti dal barbiere«."),
                ("Il barbiere doveva avere il permesso per poter svolgere lavori di piccola chirurgia.", "V", "Dovoljenje je izdajal »protomedico dell’urbe«."),
                ("Le autorità controllavano rigorosamente i barbieri.", "F", "»Succedeva, talvolta.«"),
                ("Quali colori dell’insegna alludono al corpo umano?", "Blu e rosso.", "Modra so žile, rdeča kri; bela so povoji. Potrebni sta obe barvi."),
            ], navodilo="Nella registrazione sentirete l’intervista con Paola Staccioli nella quale l’autrice parla del suo libro «Fatto a mano». "
                        "Segnate se l’affermazione è vera (V) o falsa (F), completate le frasi oppure rispondete con risposte brevi."),
        ],
        "B": [BUONE_NOTIZIE],
    },
    3: [
        PIS("Componimento", "Hai deciso che quest’anno trascorrerai una vacanza diversa. Scegli un’offerta fra quelle proposte e spiega perché la "
            "preferisci alle altre, che cosa ti aspetti e quali vantaggi ti porterà quest’esperienza.", [
                "Volontariato internazionale in Senegal, presso una scuola materna ed elementare, in assistenza agli insegnanti durante le lezioni e ai "
                "bambini nelle loro attività quotidiane. I volontari lavoreranno circa sette ore al giorno, da lunedì a venerdì.",
                "Volontariato internazionale in Ecuador, in un centro che cura animali abusati o feriti. I volontari si occuperanno dei loro pasti, della "
                "pulizia delle gabbie nonché della buona tenuta della riserva stessa, immersa nella giungla.",
                "Scambio europeo «Environment for Inclusion 2» a Perugia dal 7 giugno al 15 settembre. Lo scambio ha lo scopo di promuovere uno stile "
                "di vita sano, apprendimento interculturale e superamento degli stereotipi esistenti; rafforzare la connessione con la natura e "
                "promuovere la sostenibilità ambientale.",
            ], "120–150", [
                "## Načrt",
                ("Uvod: odločitev za drugačne počitnice in izbrana ponudba.", "Jasno poimenuj ponudbo."),
                ("Zakaj ta ponudba in ne drugi dve.", "Primerjava."),
                ("Kaj pričakuješ.", "Konkretno: delo, ljudje, kraj."),
                ("Kakšne koristi ti bo izkušnja prinesla (jezik, samostojnost, nova znanja).", "Zadnja alineja."),
                ("Sklep.", "Preštej besede (120–150)."),
            ], 15),
        TEMA("Scrivi un tema di 220–250 parole, scegliendo uno dei seguenti titoli:", [
            "**La libertà non è semplicemente «fare quello che si vuole».** Qual è il significato di questo concetto e sotto quali forme si manifesta? "
            "Che cos’è per te la libertà?",
            "**I giovani d’oggi sono la generazione della «tecnologia babysitter», del «tutto e subito» e della «superpaghetta».** Lo dicono gli adulti "
            "ma tu, da giovane, come la pensi? Quali sono secondo te le motivazioni di chi lo afferma?",
        ], "220–250", [
            "## Načrt (tema 1, svoboda)",
            ("Uvod: razlaga trditve, da svoboda ni delati, kar hočeš.", "Navezava na naslov."),
            ("Oblike svobode: svoboda govora, izbire, gibanja; meje (svoboda drugih, odgovornost).", "Prvo vprašanje."),
            ("Kaj je svoboda zate, s konkretnim primerom.", "Drugo vprašanje."),
            ("Sklep.", "Preštej besede (220–250)."),
        ], 20),
    ],
}

VR = {
    1: {
        "A": [
            AB("Le dame del Pollaiolo", {
                "1": "La dama del Museo Poldi Pezzoli di Milano", "2": "La dama del Metropolitan Museum of Art di New York",
                "3": "La dama della Gemäldegalerie di Berlino", "4": "La dama della Galleria degli Uffizi di Firenze",
            }, [
                ("Ha un animo morboso.", "3", "»la mia anima … è nera«, »un serpente d’oro sempre pronto a colpire«."),
                ("Conta sui vantaggi garantiti dal patrimonio famigliare.", "2", "»La mia dote compenserà i miei silenzi.«"),
                ("Non prova attrazione per gli uomini.", "4", "Rada bi zbežala s prijateljico."),
                ("È vanitosa.", "1", "Misli le na svojo podobo."),
                ("Si sente molto ammirata e desiderata.", "1", "»sembro un’apparizione«, moške misli jo »oplazijo«."),
                ("Preferisce uno stile riservato.", "2", "Brez nakita, preprosto vezene tkanine."),
                ("Crede che il suo ritratto non rispecchi tutta la sua bellezza.", "1", "»non è riuscito a rendere tutta la mia bellezza«."),
                ("È una persona introversa.", "2", "»parlo di rado«, »distaccata«."),
                ("Non prova passione per suo marito.", "1", "»Subisco i suoi assalti con indifferenza«."),
                ("Il solo pensiero del matrimonio la disgusta.", "4", "Poročila bi se le s starcem, da bi ji dal mir."),
                ("La sua apparenza inganna.", "3", "Navzven odsotna in zasanjana, v resnici preračunljiva."),
            ], navodilo="Leggete attentamente la descrizione dei pensieri di quattro signore dipinte e abbinate le affermazioni alle dame. "
                        "Ogni affermazione si riferisce a una sola dama."),
            MIS("Come cambia il costume. Le famiglie senza matrimonio", [
                ("Si suol dire che molti italiani sono dei mammoni. A quale trend sociale menzionato nel testo si riferisce questo luogo comune?",
                 "Al prolungamento della permanenza dei figli in famiglia.", "Prva od treh omenjenih teženj."),
                ("Come possiamo definire le coppie mascherate?", [
                 "Sono coppie di uomo e donna che vivono una vita separata nonostante siano sposati.",
                 "Sono coppie di uomo e donna che non condividono la dimora fissa, ma si frequentano quando non lavorano.",
                 "Sono coppie di fatto che nascondono il proprio rapporto agli occhi degli altri.",
                 "Sono coppie di fatto che convivono, ma forse loro stesse non se ne accorgono o non vogliono ammetterlo."], "B",
                 "Dve ločeni stanovanji, a skupaj preživljata prosti čas."),
                ("La maggior parte delle coppie di fatto italiane è costituita da persone indipendenti adulte, una volta sposate, con matrimoni infelici alle spalle.",
                 "V", "Ljudje pri štiridesetih ali petdesetih, ločeni."),
                ("In quale zona d’Italia sono più diffuse le unioni libere?", ["Nell’Italia meridionale.", "Nell’Italia centrale.", "Nell’Italia settentrionale."],
                 "C", "Preglednica 1: severozahod in severovzhod."),
                ("In quale tipo di comune di residenza la percentuale delle coppie di fatto è la più alta rispetto alla popolazione residente?",
                 "Nei centri delle aree di grande urbanizzazione. / Nelle grandi città.", "Preglednica 2: 2,5 na 1000 parov."),
                ("L’emancipazione è uno dei motivi per cui le donne preferiscono convivere piuttosto che sposarsi.", "V",
                 "Izobražene ženske z »forti aspirazioni di carriera«."),
                ("Secondo la legge italiana i figli delle coppie di fatto sono considerati pari ai figli legittimi di coppie sposate.", "V", "Reforma iz leta 1975."),
                ("Secondo la legge italiana le unioni affettive, ma non legittimate in matrimonio non sono considerate nuclei familiari veri e propri.", "F",
                 "Matični predpis šteje za družino tudi ljudi, povezane z »vincoli affettivi«."),
                ("Secondo la legge italiana il membro della coppia che non lavora ha meno diritti in caso di separazione se si tratta solo di convivenza.", "V",
                 "»il partner più debole … è meno tutelato«."),
                ("Secondo quali criteri sono stati calcolati i risultati della Tabella 3?", "Genere (sesso). … Tipo di convivenza (con chi vivono).",
                 "Preglednica je v uradni poli. Vsak kriterij prinese 1 točko."),
                ("Le convivenze meno frequenti sono quelle seguite dal matrimonio.", "F", "Preglednica 3 v uradni poli."),
            ], tocke=[1] * 9 + [2, 1], navodilo="Rispondete con risposte brevi oppure cerchiate la risposta o l’affermazione giusta."),
            MIS("Voce del dizionario: bandito", [
                ("La parola è composta da quattro sillabe.", "F", "[ban-dì-to]: tri zloge."),
                ("La parola ha cominciato a essere usata nel ’300.", "F", "»sec. XIII« = 13. stoletje, torej //Duecento//."),
                ("In senso figurato descrive una persona dall’aspetto triste.", "V", "»fig. … viso malinconico, misero«."),
                ("La parola si usa anche come sinonimo di esiliato.", "V", "»Messo al bando, cacciato dalla patria«."),
                ("La parola non ha la forma femminile.", "F", "»s. m. (f. – a)«: //bandita//."),
            ], navodilo="Leggete con attenzione la voce seguente, tratta da un dizionario: «bandito [ban-dì-to] A part. pass. di bandire; anche agg. 1 Nei "
                        "sign. del V. 2 corte b., nel Medioevo, festa a cui un feudatario invitava i signori suoi vicini. B s. m. (f. – a) 1 Messo al bando, "
                        "cacciato dalla patria. 2 Chi commette gravi crimini, spec. a mano armata fig. Faccia, ceffo, da/di b., viso malinconico, misero "
                        "|| sec. XIII». Poi, per ognuna delle affermazioni, indicate se è vera o falsa.", poglavja=["besedisce_it"]),
        ],
        "B": [
            MIS("Arte, il «tesoretto di Hitler»", [
                ("In quale fra i verbi tratti dal brano il prefisso ri- esprime la ripetizione o la duplicazione dell’azione?",
                 ["Ritrovare (r. 2).", "Riportare (r. 10).", "Risultare (r. 16).", "Riuscire (r. 17)."], "B",
                 "Cornelius je slike ponovno prinesel v mesto. Pri drugih glagolih //ri-// ne pomeni ponovitve."),
                ("L’avverbio «sinora» (r. 5) può essere sostituito da:", ["Per ora.", "In quel momento.", "Fino adesso.", "Allora."], "C", "//Sinora = finora//."),
                ("Quale fra le forme verbali indicate può sostituire la forma «fossero andate perdute» (r. 5–6)?",
                 ["Fossero state perdute.", "Dovessero essere perdute.", "Venissero perdute."], "A",
                 "//Andare// + deležnik je trpnik; v pretekliku z //venire// ne gre, ostane //essere//."),
                ("Quale fra i seguenti verbi si associa correttamente alla parola «sospetti» per mantenere il significato di «suscitare sospetti» (r. 12)?",
                 ["Denunciare.", "Intrigare.", "Destare.", "Calmare."], "C", "//Destare sospetti// = vzbuditi sum."),
                ("… su un treno che ___ dalla Svizzera … (trasformate «proveniente»)", "proveniva / veniva", "Deležnik sedanjika → oziralni stavek v imperfettu."),
                ("Trascrivete in lettere la somma di 9000 euro.", "Novemila", "//Mille → mila// v množini, piše se skupaj."),
                ("«i doganieri insospettiti fecero emettere un mandato di perquisizione» significa che:",
                 ["i doganieri sono stati mandati a eseguire la perquisizione.", "i doganieri hanno richiesto dalle autorità la perquisizione."], "B",
                 "//Fare// + nedoločnik: dati nekaj narediti nekomu drugemu."),
                ("«che ora sarebbero conservate in un luogo sicuro» significa che:", ["l’autore riporta informazioni ricevute, ma non ufficialmente confermate.",
                 "l’autore consiglia quanto sarebbe giusto fare in questa situazione.", "l’autore fa delle previsioni sulla sorte delle opere d’arte."], "A",
                 "Novinarski pogojnik za nepreverjene podatke."),
            ], navodilo="Cerchiate le risposte giuste o completate opportunamente.", poglavja=["besedisce_it", "futuro_condizionale_it"]),
            GL("Il «tesoro di Hitler»: l’ultimo capolavoro", [
                ("come (1) ___ (battezzare) dai media il tesoro", "è stato battezzato", "Trpnik (//dai media//)."),
                ("centinaia di capolavori di dubbia provenienza (2) ___ (ritrovare) per caso", "ritrovato / ritrovati", "Deležnik, ujemanje s //tesoro// ali //capolavori//."),
                ("In una valigia, che l’uomo (3) ___ (avere) con sé al momento del ricovero", "aveva", "Imperfetto: stanje."),
                ("solo dopo (4) ___ (verificare) che il quadro era incluso", "aver verificato", "//Dopo// + nedoločnik preteklika."),
                ("Si sospetta che le pitture (5) ___ (rubare) ai proprietari", "siano state rubate / fossero state rubate", "//Sospettare che// + congiuntivo, trpnik."),
                ("l’opera … (6) ___ (potere) risalire al 1864", "potrebbe", "Pogojnik za domnevo."),
                ("Fra qualche giorno una foto del dipinto (7) ___ (mettere) a disposizione", "sarà messa / verrà messa", "Trpnik v prihodnjiku."),
                ("Dopo che il tempo a loro disposizione (8) ___ (scadere), i capolavori andranno", "sarà scaduto", "Futuro anteriore: pred drugim prihodnjim dejanjem."),
                ("è ovvio quindi che io … ne (9) ___ (diventare) il legittimo proprietario", "sia diventato / fossi diventato", "//È ovvio che// + congiuntivo."),
                ("Parlava dei dipinti come se (10) ___ (essere) l’unico amore", "fossero", "//Come se// + congiuntivo imperfetto."),
            ], navodilo="Il brano che segue rappresenta la continuazione della vicenda sul «tesoro di Hitler». Completatelo con le adeguate forme dei verbi "
                        "tra parentesi."),
            VRZ("«Sì al velo, no al trucco»", [
                ("A scuola con il velo, ma (1) ___ trucco, tatuaggi o piercing", "senza", "Nasprotje: z ruto, a brez ličil."),
                ("impongono anche il (2) ___ di tingere i capelli", "divieto", "//Il divieto di// = prepoved."),
                ("e per i ragazzi (3) ___ di portare barba o baffi", "quello", "Kazalni zaimek namesto //il divieto//."),
                ("un ulteriore passo in (4) ___ verso l’islamizzazione", "avanti", "//Un passo in avanti//."),
                ("Erdogan aveva chiarito (5) ___ la pensasse sui tatuaggi", "come", "Odvisno vprašanje: kaj si misli."),
                ("Le punizioni per (6) ___ trasgredisce", "chi", "//Chi// = tisti, ki."),
                ("possono arrivare (7) ___ all’espulsione da scuola", "fino / anche / addirittura", "//Arrivare fino a//."),
                ("dà il via (8) ___ al velo", "libera", "//Dare il via libera// = dovoliti."),
                ("per le studentesse dai dieci anni in (9) ___", "su", "//Dai dieci anni in su// = od desetega leta naprej."),
                ("«(10) ___ sono norme contrarie alla Costituzione turca»", "queste", "Kazalni zaimek, ž. sp. množ. (//norme//)."),
            ], vrsta="besede", navodilo="Completate il seguente brano con una sola parola mancante."),
        ],
    },
    2: {
        "A": [
            MIS("Intervista alla scrittrice Paola Staccioli", [
                ("«Fatto a mano» non è un libro di ___, ma tratta ___ e ___ (1) tipici di Roma.", "storia … curiosità … mestieri",
                 "»non possiamo proprio parlare di storia di Roma, però le curiosità della nostra città e dei mestieri«. Potrebni so vsi trije."),
                ("I barbieri della meluccia erano i barbieri ___ (2)", "ambulanti", "»un mestiere ambulante«."),
                ("e lavoravano ___ (3).", "per la strada", "»stavano per la strada«."),
                ("Si chiamavano così perché ___ (4) ai clienti.", "mettevano una mela in bocca", "Lice je bilo bolj napeto."),
                ("L’ultimo cliente del giorno poteva anche ___ (5).", "mangiare la mela", "Ista jabolka za ves dan."),
                ("Un altro gruppo di barbieri erano i proprietari di ___ (6).", "botteghe / barberie", "»i barbieri che avevano la bottega«."),
                ("A parte il proprio lavoro i barbieri svolgevano il lavoro del ___ (7).", "chirurgo / medico", "»interventi di piccola chirurgia«."),
                ("Una delle pratiche più frequenti era quella di ___ (8) al cliente.", "togliere un dente / prelevare il sangue", "Oboje omenja avtorica."),
                ("Il barbiere poteva svolgere questo lavoro se possedeva ___ (9)", "la licenza", "Izdajal jo je »protomedico dell’urbe«."),
                ("che le autorità ___ (10) rigorosamente.", "non controllavano", "»Succedeva, talvolta.«"),
                ("L’insegna classica del barbiere era di forma ___ (11)", "cilindrica", "»quel cilindro verticale a strisce colorate«."),
                ("a strisce colorate che simboleggiavano ___, ___ e ___ (12).", "le vene … il sangue … le fasciature", "Modra, rdeča, bela. Potrebni so vsi trije."),
            ], navodilo="Nella registrazione sentirete l’intervista con Paola Staccioli nella quale l’autrice parla del suo libro «Fatto a mano». Completate le frasi."),
        ],
        "B": [BUONE_NOTIZIE],
    },
    3: [
        PIS("Commento", "Recentemente hanno trasmesso in TV un servizio agghiacciante sull’indifferenza della gente in cui una ragazza fingeva di "
            "svenire in centro a Milano e nessuno la soccorreva.\n\nCommenta l’accaduto riflettendo sull’indifferenza della gente nella società moderna "
            "e su come questa si potrebbe sensibilizzare a un comportamento più umano verso il prossimo. Hai mai assistito a episodi del genere oppure "
            "a eventi di altruismo e collaborazione tra estranei?", [], "150–180", [
                "## Načrt",
                ("Uvod: kratek opis dogodka in tvoj prvi odziv.", "Brez prepisovanja naloge."),
                ("Razlogi za brezbrižnost (naglica, strah, »bo že kdo drug«).", "Prvi del naloge."),
                ("Kako ljudi spodbuditi k bolj človeškemu ravnanju (šola, mediji, zgled).", "Drugi del naloge."),
                ("Lastna izkušnja: brezbrižnost ali pomoč med neznanci.", "Tretji del naloge."),
                ("Sklep.", "Preštej besede (150–180)."),
            ], 15),
        TEMA("**La fuga di Lorenzo Cuni** – Presenta i motivi che inducono il protagonista a trascorrere la «settimana bianca» nascosto nella cantina "
             "del condominio e le difficoltà che ha dovuto affrontare in seguito a questa decisione.", [], "250–300", [
                "## Načrt",
                ("Uvod: Lorenzo, zaprt štirinajstletnik brez prijateljev.", "Predstavitev junaka."),
                ("Razlogi: laže staršem, da so ga sošolci povabili na zimske počitnice, da bi bili zadovoljni; v resnici želi biti sam.",
                 "Prvi del naloge."),
                ("Težave: skrivanje in zaloge v kleti, telefonski klici mami, nepričakovan prihod polsestre Olivie, ki je odvisna in v krizi.",
                 "Drugi del naloge, konkretni prizori."),
                ("Kako ga ta teden spremeni (skrb za Olivio, odgovornost).", "Lastna presoja."),
                ("Sklep.", "Preštej besede (250–300)."),
             ], 20, delo="Niccolò Ammaniti: «Io e te»"),
    ],
}
