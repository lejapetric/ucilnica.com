# Italijanščina, jesenski rok 2019 (M192-221-1-1/2/3 osnovna, M192-222-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M192-221-1-4 (s transkripcijama posnetkov); razlage so naše.
LETO, ROK = 2019, "jesenski"
DATUM = "torek, 27. avgust 2019"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m192-221-1-1/2020040112341231/?m=1585737252", 2: "https://www.ric.si/mma/m192-221-1-2/2020040112341356/?m=1585737253", 3: "https://www.ric.si/mma/m192-221-1-3/2020040112341481/?m=1585737254"},
    "VR": {1: "https://www.ric.si/mma/m192-222-1-1/2020040112341630/?m=1585737256", 2: "https://www.ric.si/mma/m192-222-1-2/2020040112341748/?m=1585737257", 3: "https://www.ric.si/mma/m192-222-1-3/2020040112341881/?m=1585737258"},
    "ocenjevanje": "https://www.ric.si/mma/m192-221-1-4/2020040112341509/?m=1585737255",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2020040311393355",
}
TOCKE = {("OR", 1): 50, ("OR", 2): 24, ("OR", 3): 35, ("VR", 1): 52, ("VR", 2): 24, ("VR", 3): 35}

VIRI = {
    "Cammino di Santiago, a piedi per far riconoscere la Lingua dei segni come ufficiale": (
        "Adattato da: ilfattoquotidiano.it, 20/9/2017, Silvia Bia; viaggi.corriere.it, Alfonso Curatolo; hellogreen.it, 21/2/2018",
        "Novinarka Laura Santarelli in gluhi Luca Piscitelli prehodita Jakobovo pot, da bi Italija priznala znakovni jezik. Sledi kratek opis Jakobove poti."),
    "Roma alla scoperta dei vini Piceni": ("Adattato da: gamberorosso.it, 15/2/2018",
        "Plakat za večerno degustacijo vin iz Mark v Rimu (28. september, 19.30–23.00) s seminarjem o vinu, prijavami in nakupom vin."),
    "Il barbiere che rende felici i clochard": ("Adattato da: oggi.it, 8/10/2017, Edoardo Montolli",
        "Londonski frizer Joshua Coombes brezplačno striže brezdomce. Glagoli v oklepajih so ob vrzelih."),
    "Il nuovo business: vacanze intergenerational solo per nonni e nipoti": ("Adattato da: ilmessaggero.it, 27/1/2018, Anna Guaita",
        "Ameriški stari starši, ki potujejo samo z vnuki. Za vsako vrzel so štiri možnosti."),
    "Marocco, ripresa per la prima volta famiglia di gatti delle sabbie": ("Adattato da: video.repubblica.it, 15/10/2017",
        "Prvi posnetek puščavskih mačk v naravnem okolju. Besede v oklepajih je treba postaviti v množino."),
    "Rainbow Warrior: tre storie, un solo destino": ("Adattato da: greenpeace.org; ilpost.it, 22/2/2018; it.wikipedia.org; wwf.it, 22/2/2018",
        "Zgodovina treh Greenpeaceovih ladij Rainbow Warrior in primerjalna preglednica organizacij Greenpeace in WWF."),
    "Il biglietto del treno": ("Ferrovie dello Stato, 15/2/2018",
        "Vozovnica Trenitalia (Trst–Milano, Frecciabianca, Super Economy, sedež 3A) z navodili za žigosanje na hrbtni strani."),
    "L’oceano restituisce il ponte che collegava India e Sri Lanka": ("Adattato da: siviaggia.it, 7/2/2018",
        "Kopenski most med Indijo in Šrilanko, ki je znova pokukal iz morja. Glagoli v oklepajih so ob vrzelih."),
    "I bolscevichi al potere": ("Adattato da: internazionale.it, 9/11/2017",
        "Napovednik fotografske razstave o Rusiji 1917–1940 v Milanu. Besede v oklepajih so ob vrzelih."),
    "Il Codice Da Vinci": ("Adattato da: Dan Brown, «Il Codice Da Vinci», trad. di Riccardo Valla, Mondadori, 2004",
        "Odlomek iz romana (Silas in sestra Sandrine) in njegova parafraza v odvisnem govoru z vrzelmi."),
    "Intervista con Salvatore Aranzulla": ("Radio Deejay, facebook.com/RadioDeejay, 22/2/2018, Linus",
        "Radijski intervju z avtorjem spletne strani aranzulla.it o začetkih v Siciliji, prvem zaslužku in poštenih ocenah izdelkov."),
    "Due curiosità dal mondo dello sport": ("«Characters», rsi.ch, 23/12/2017, Federico Buffa",
        "Dve nogometni zanimivosti: zakaj ima Palermo rožnate drese in kdo si je izmislil enajstmetrovko."),
}

CURIOSITA = MIS("Due curiosità dal mondo dello sport", [
    "##La maglietta originale del Palermo",
    ("Quando è stata fondata la squadra di calcio del Palermo?", "Nel 1900.", "»Il Palermo nasce nel 1900«."),
    ("Quali erano i colori della squadra calcistica di Palermo nell’anno della sua fondazione?", "Bianco, rosso e blu.",
     "Barve britanske zastave. Za točko so potrebni vsi trije podatki."),
    ("Perché nel 1907 la squadra ha cambiato lavanderia?", "Per risparmiare. / Perché costava di meno.", "»Il Palermo per risparmiare …«"),
    ("Che cosa è successo alle magliette dopo il lavaggio in lavanderia?", "Sono diventate rosa.", "»Le maglie escono totalmente rosa.«"),
    ("Per quale ragione non sono state subito comprate le nuove magliette per la squadra?", "Non c’era tempo. / Perché giocavano il giorno dopo.",
     "»bisogna giocare il giorno dopo«."),
    ("Qual era il risultato della partita?", "11 a 0.", "»Risultato? 11 a 0.«"),
    ("Qual è il colore attuale della maglia del Palermo?", "Rosa.", "»La maglia rosa restò rosa per tutta la storia del Palermo.«"),
    "##Il calcio di rigore",
    ("William McCrum proveniva da una famiglia ricca.", "V", "»era un benestante«."),
    ("William McCrum si occupava di calcio in modo professionale.", "F", "Nogomet je igral v prostem času, sicer je vodil mlin."),
    ("Lo stadio di Milford porta il nome di William McCrum.", "F", "Občina mu je postavila kip, ne poimenovala stadiona."),
    ("Nel 1891 il calcio di rigore è stato adottato da altre federazioni nazionali.", "V", "»nel giugno del 1891 la sua invenzione fu introdotta anche dagli inglesi«."),
], navodilo="Nella registrazione della trasmissione radiofonica «Characters» sentirete due curiosità dal mondo del calcio. Ascoltate attentamente "
            "e rispondete con risposte brevi oppure segnate se l’affermazione è vera (V) o falsa (F).")

OR = {
    1: {
        "A": [
            MIS("Cammino di Santiago, a piedi per far riconoscere la Lingua dei segni come ufficiale", [
                ("L’iniziativa per il riconoscimento della Lis è stata lanciata dalla RAI.", "F",
                 "Projekt je zasnovala Laura Santarelli kot predsednica Evropske akademije gluhih, ne RAI."),
                ("Quale espressione usa l’autrice del testo per riferirsi al superamento degli ostacoli?", "Abbattimento delle barriere.",
                 "»all’abbattimento delle barriere che questo problema comporta« (5. vrstica)."),
                ("Nella frase «La Convenzione Onu … ha chiesto ai governi di inserire tra gli idiomi ufficiali …», la parola «idioma» significa:",
                 ["slang.", "espressione.", "lingua.", "dialetto."], "C", "//Idioma// = jezik."),
                ("In quanti paesi europei la Lingua dei segni non è riconosciuta come lingua ufficiale per i sordi?", "1",
                 "»tutti gli stati europei si sono adeguati … Soltanto l’Italia è rimasta indietro«."),
                ("L’espressione «è tutt’altro che in discesa» significa che la strada per l’accessibilità è ___.", "difficile / non facile",
                 "»Tutt’altro che« = vse prej kot. RIC ne sprejme odgovorov //lunga// in //faticosa//."),
                ("Chi ha aiutato economicamente Laura Santarelli a portare avanti i suoi progetti?", "Nessuno.",
                 "»autofinanziando numerose iniziative« – financirala se je sama."),
                ("La giornalista ha ottenuto un grande successo come autrice di uno spettacolo teatrale.", "F",
                 "Muzikal Notre Dame de Paris je prevedla v znakovni jezik, ni ga napisala."),
                ("Laura Santarelli è stata più volte premiata per la sua battaglia.", "V", "»Ho ricevuto quattro medaglie al merito«."),
                ("I progetti di Laura Santarelli fanno parte dei programmi governativi.", "F",
                 "»mi avrebbe fatto più piacere avere dalla mia parte le istituzioni« – podpore države nima."),
                ("Durante il cammino di Santiago la gente verrà aggiornata quotidianamente sul viaggio tramite",
                 ["il telegiornale.", "una rete sociale.", "un reality show in TV."], "B", "»collegamenti in diretta dalla pagina Facebook«."),
                ("Con quale scopo è andata ad Amatrice Laura Santarelli?",
                 ["Per offrire aiuto ai terremotati.", "Per documentare la situazione per la TV.", "Per fare da interprete nella Lis."], "A",
                 "»trovandosi sui luoghi del disastro come soccorritrice«; dokumentirati je začela šele potem."),
                ("Il Cammino di Santiago è un itinerario praticato da più di mille anni.", "V", "»fin dal IX sec.«"),
                ("La città … ha preso il nome da ___ la cui tomba è stata ritrovata grazie a ___.", "un santo / San Giacomo … una stella",
                 "»Santiago … a ricordo della stella che indicò il luogo del sepolcro«."),
                ("Che cosa lega i pellegrini che intraprendono il Cammino?", "Valori spirituali comuni.", "»con valori spirituali comuni«."),
                ("Quali Paesi si attraversano facendo il Cammino?", "Francia e Spagna", "»dal versante francese dei Pirenei fino alla Galizia«."),
            ], navodilo="Segnate se l’affermazione è vera (V) o falsa (F), rispondete con risposte brevi, cerchiate l’affermazione giusta oppure completate le frasi."),
            MIS("Roma alla scoperta dei vini Piceni", [
                ("L’evento si svolgerà nelle prime ore pomeridiane.", "F", "Od 19.30 do 23.00, torej zvečer."),
                ("L’evento è in programma agli inizi dell’autunno.", "V", "Četrtek, 28. septembra."),
                ("Il biglietto per la degustazione si può comprare online.", "V", "»Acquista ora il tuo biglietto! Clicca qui«."),
                ("Alla degustazione saranno offerti vini prodotti nelle Marche.", "V", "»quest’affascinante territorio marchigiano«."),
                ("Varie cantine della zona apriranno le porte per l’assaggio dei loro vini.", "F",
                 "Vinarji pridejo v Rim (Città del gusto); kleti v Markah niso odprte."),
                ("Chi vuole imparare di più sui vini, deve prenotare tramite posta elettronica dell’organizzatore.", "V",
                 "Za seminar se je treba prijaviti po e-pošti na marketing@gamberorosso.it."),
                ("Alla degustazione dei vini sarà possibile assaggiare alcune specialità culinarie.", "V", "Olive all’ascolana, mezze maniche cacio e pepe, pizza bianca."),
                ("Chi vuole frequentare il seminario deve pagare un supplemento al biglietto per la degustazione.", "F",
                 "Potrebna je le vstopnica za degustacijo in prijava; doplačilo ni omenjeno."),
                ("Bisogna prenotare in anticipo l’entrata alla degustazione perché i posti sono limitati.", "F", "Omejeno (30 mest) je le število udeležencev seminarja."),
                ("Chi vuole comprare i vini presentati alla degustazione, può farlo a un prezzo conveniente.", "V", "»acquistabili a prezzi ridotti su Tannico.it«."),
            ], navodilo="Leggete attentamente la locandina e segnate se l’affermazione è vera (V) o falsa (F)."),
        ],
        "B": [
            GL("Il barbiere che rende felici i clochard", [
                ("Joshua (1) ___ (ispirarsi) a un servizio simile durante un suo viaggio", "si è ispirato", "Povratni glagol v passato prossimo."),
                ("(2) ___ (girare) per la «Grande Mela» ha visto un parrucchiere", "girando", "Gerundij: medtem ko je hodil."),
                ("un parrucchiere professionista che (3) ___ (tagliare) i capelli", "tagliava", "Dejanje v teku v preteklosti → imperfetto."),
                ("ha deciso che (4) ___ (fare) la stessa cosa una volta tornato a casa", "avrebbe fatto", "Prihodnost v preteklosti → condizionale passato."),
                ("il suo progetto (5) ___ (accogliere) con entusiasmo dai senzatetto", "è stato accolto", "Trpnik (//dai senzatetto// je vršilec)."),
                ("dopo (6) ___ (finire) la giornata lavorativa", "aver finito", "//Dopo// + preteklik nedoločnika."),
                ("ricorda come se (7) ___ (essere) ieri", "fosse", "//Come se// + congiuntivo imperfetto."),
                ("il profilo Instagram di Josh (8) ___ (raggiungere) migliaia di follower", "ha raggiunto", "Dokončano dejanje → passato prossimo."),
                ("Se ognuno di noi … aiutasse gli altri …, (9) ___ (essere, noi) in grado di cambiare il mondo", "saremmo",
                 "Pogojnik: //se// + congiuntivo imperfetto → condizionale presente."),
                ("Spero davvero che il nostro (10) ___ (potere) diventare un movimento globale", "possa", "//Sperare che// + congiuntivo."),
            ]),
            LMC("Il nuovo business: vacanze intergenerational solo per nonni e nipoti", [
                ("i membri della generazione _1_ fra il 1946 e il 1964", ["esistita", "vissuta", "nata", "morta"], "C", "Generacija, rojena med letoma 1946 in 1964."),
                ("_2_ sono quasi il 25 per cento di più rispetto a 15 anni fa", ["Ci", "Ce ne", "Ne", "N’è"], "B", "//Ce ne sono// = jih je (starih staršev)."),
                ("a _3_ pare, soprattutto per i propri nipoti", ["quanto", "come", "quando", "chi"], "A", "//A quanto pare// = kot kaže."),
                ("entro il 2025 un americano _4_ quattro sarà nonno", ["su", "di", "fra", "per"], "A", "//Uno su quattro// = vsak četrti."),
                ("Regali di _5_ genere", ["qualche", "tutto", "alcun", "ogni"], "D", "//Di ogni genere// = vseh vrst."),
                ("o per _6_ conti di risparmio", ["avere", "fare", "aprire", "dare"], "C", "//Aprire un conto// = odpreti račun."),
                ("che include anche un _7_ di cucina", ["assaggio", "insegnamento", "libro", "corso"], "D", "//Corso di cucina// = tečaj kuhanja."),
                ("memorie che resteranno a _8_ per la vita intera", ["tutti due", "tutti e due", "tutte due", "tutti i due"], "B", "//Tutti e due// = oba."),
                ("alleggerire i propri figli e _9_ un po’ di respiro", ["darli", "darne", "darci", "dar loro"], "D", "Dati njim (otrokom) → //dar loro//."),
            ], navodilo="Tra le soluzioni, elencate alla fine del testo rispettivamente per ogni numero, cerchiate quella giusta."),
            VRZ("Marocco, ripresa per la prima volta famiglia di gatti delle sabbie", [
                ("insieme ai suoi (1) ___ (collega)", "colleghi", "Na //-ga// → //-ghi// (ohrani trdi g)."),
                ("hanno illuminato tre (2) ___ (paio) di occhi", "paia", "Nepravilna množina: //il paio// → //le paia//."),
                ("diffuso nei deserti africani e (3) ___ (asiatico)", "asiatici", "Na //-ico// z naglasom na tretjem zlogu od zadaj → //-ici//."),
                ("con coda lunga e grandi (4) ___ (orecchio) a punta", "orecchie", "//L’orecchio// → običajno //le orecchie//."),
                ("non lascia (5) ___ (traccia)", "tracce", "Na //-cia// s soglasnikom pred //c// → //-ce//."),
                ("delle 40 (6) ___ (specie) di gatti selvatici", "specie", "//La specie// je v množini nespremenljiva."),
            ], vrsta="besede", navodilo="Completate il testo con il plurale dei nomi e degli aggettivi fra parentesi.", poglavja=["samostalnik_pridevnik_it"]),
        ],
    },
    2: {
        "A": [
            MIS("Intervista con Salvatore Aranzulla", [
                ("Quante persone aiutano Salvatore Aranzulla a gestire il suo sito internet?", "8", "»Lavorano con me otto persone«."),
                ("Tutte le risposte pubblicate su aranzulla.it portano la firma di Salvatore Aranzulla.", "V", "»vengono firmate a mio nome«."),
                ("Le spiegazioni pubblicate sono scritte con parole ___.", "semplici / da dodicenne", "»un linguaggio da dodicenne«."),
                ("Quando ha creato il suo sito Salvatore?", "Nel 2002. / A 12 anni.", "»È nato nel 2002. Io avevo 12 anni.«"),
                ("Chi erano i primi utenti del suo servizio?", "I suoi amici.", "»I miei amici venivano a casa mia …«"),
                ("In quale parte d’Italia è nato Salvatore Aranzulla?", "In Sicilia.", "Mirabella Imbaccari pri Catanii."),
                ("Che cos’è il «Metodo Aranzulla»?", "Un libro.", "»il libro che è uscito la settimana scorsa«."),
                ("Che cosa ha studiato Salvatore Aranzulla?", "Economia.", "»hai studiato economia« (Bocconi)."),
                ("Durante gli studi è stato mantenuto dai genitori.", "F", "»I miei genitori non potevano pagarmi gli studi«."),
                ("Il padre pensava che l’assegno ricevuto fosse un imbroglio.", "V", "»Pensava che fosse un assegno falso.«"),
                ("In quale valuta era il suo primo guadagno?", "In dollari.", "Ček Googla v dolarjih."),
                ("Qual è il segreto del successo di Salvatore Aranzulla?", "Essere onesti con tutti.", "»Il segreto è solo uno: non fregare gli utenti.«"),
                ("Alcune aziende hanno interrotto la loro collaborazione con aranzulla.it perché il suo sito pubblica anche ___.", "recensioni negative",
                 "»Se un prodotto … fa schifo, diciamo che fa schifo.«"),
            ], navodilo="Nella registrazione sentirete un’intervista con Salvatore Aranzulla, fondatore del sito aranzulla.it. Ascoltate attentamente e "
                        "rispondete con risposte brevi, segnate se l’affermazione è vera (V) o falsa (F) oppure completate le frasi."),
        ],
        "B": [CURIOSITA],
    },
    3: [
        PIS("E-mail di candidatura", "Il ristorante Bath Pizza Co. di Bath, nel Regno Unito, sta cercando un assaggiatore «professionale» di pizza e "
            "pubblica sul proprio sito il seguente annuncio: «Stiamo cercando un vero amante della pizza affinché provi il nostro menu, ci aiuti a "
            "definirlo bene e dia un feedback ai nostri chef.»\n\nSe sei un amante della pizza e vuoi fare un’esperienza all’estero questa è "
            "l’occasione giusta per te. Rispondi all’annuncio con una mail.", ["ti presenti", "spieghi perché ti reputi il candidato giusto",
            "chiedi tre informazioni che riguardano la proposta"], "120–150", [
                "## Načrt",
                ("Nagovor: //Gentili Signori,// – vikanje, uraden slog.", "Odgovor na oglas."),
                ("Predstavitev: ime, starost, šola, jeziki.", "Prva alineja."),
                ("Zakaj si pravi kandidat: ljubezen do pice, izkušnje s kuhanjem, natančen okus, komunikativnost.", "Druga alineja."),
                ("Tri vprašanja: trajanje, plačilo, nastanitev (ali delovni čas).", "Tretja alineja: točno tri informacije."),
                ("Sklep in pozdrav: //In attesa di una Vostra risposta, porgo cordiali saluti.//", "Preštej besede (120–150)."),
            ], 15),
        TEMA("Scrivi un tema di 220–250 parole, scegliendo uno dei seguenti titoli:", [
            "**Insegnanti e studenti amici sui social network** – Sei favorevole o contrario a questo tipo di rapporto? Quali potrebbero essere gli "
            "argomenti di chi non la pensa come te?",
            "**Le molteplici facce del rapporto fra uomo e animale** – Da una parte l’animale è considerato il migliore amico dell’uomo, o persino un "
            "membro di famiglia, dall’altra un essere vivente inferiore che viene utilizzato e anche sacrificato per il bene dell’uomo.",
        ], "220–250", [
            "## Načrt (tema 1, učitelji in dijaki na omrežjih)",
            ("Uvod: učitelji in dijaki so vedno pogosteje povezani na družbenih omrežjih.", "Predstavitev teme."),
            ("Tvoje stališče in dva argumenta zanj.", "Prvo vprašanje."),
            ("Argumenti nasprotne strani (zasebnost, avtoriteta, ocenjevanje) in tvoj odziv nanje.", "Drugo vprašanje."),
            ("Sklep.", "Preštej besede (220–250)."),
        ], 20),
    ],
}

VR = {
    1: {
        "A": [
            MIS("Rainbow Warrior: tre storie, un solo destino", [
                ("Chi vende la prima nave a Greenpeace?", ["Il WWF.", "Il ministero dell’Agricoltura britannico.", "Sir William Hardy.",
                 "I Guerrieri dell’arcobaleno."], "B", "Ladja Sir William Hardy je bila last britanskega ministrstva za kmetijstvo; WWF je pri nakupu le pomagal."),
                ("In che anno comincia l’attivismo marino di Greenpeace?", "Nel 1978.", "Leta 1978 je ladja dobila ime in začela pluti."),
                ("I Guerrieri dell’arcobaleno lottano per la propria causa in modo ___.", "pacifico", "»per condurre battaglie pacifiche«."),
                ("La Rainbow Warrior ha preso il nome da un popolo nativo americano.", "F", "Ime izhaja iz prerokbe ljudstva Cree, ne iz imena ljudstva."),
                ("L’ultima spedizione della Rainbow Warrior è stata ostacolata dall’intervento delle autorità francesi.", "V",
                 "Francoske tajne službe so ladjo potopile z bombama."),
                ("Qual è la causa del decesso dell’attivista che partecipò alla spedizione a Mururoa?", "L’annegamento.", "»la morte per annegamento«."),
                ("La sentenza nel processo tra Greenpeace e la Francia è stata emessa da ___.", "una corte d’arbitraggio internazionale", "Sodišče s sedežem v Švici."),
                ("Il relitto della Rainbow Warrior è stato", ["restaurato.", "venduto.", "affondato.", "demolito."], "C",
                 "Razbitino so potopili ob Novi Zelandiji kot umetni greben."),
                ("Quando è stata acquistata la Rainbow Warrior II?", "Nel 1987.",
                 "Kupljena je bila z odškodnino iz leta 1987; po dveh letih popravil je izplula leta 1989."),
                ("In seguito a quale calamità naturale è intervenuta la Rainbow Warrior II?", "Lo tsunami.", "»prestò soccorso alle vittime dello Tsunami«."),
                ("Il nuovo proprietario ha trasformato la Rainbow Warrior II in ___.", "una nave-ospedale", "Organizacija Friendship v Bangladešu."),
                ("Quale espressione viene usata nel testo per riferirsi ad una nave ecologica?", "Mezzo di trasporto sostenibile.", "»farne un mezzo di trasporto sostenibile«."),
                ("Chi ha contribuito a finanziare la Rainbow Warrior III?", "I donatori dell’associazione.", "»con il sostegno concreto dei donatori dell’associazione«."),
                ("Quanti Paesi finanziano Greenpeace?", "Nessuno.", "Greenpeace ne prejema denarja od nobene vladne ustanove."),
                ("Quale delle due organizzazioni non governative citate nel testo è esclusivamente ambientalista?", "Il WWF.",
                 "Namen WWF je ohranjanje narave; Greenpeace ima tudi politične cilje in mir."),
                ("La differenza tra le due organizzazioni sta", ["nell’attivismo ecologico.", "nel movimento internazionale.", "nell’indipendenza politica.",
                 "nella verifica dei dati sostenuta dalla ricerca scientifica."], "C",
                 "Greenpeace ne sprejema denarja od vlad; WWF sodeluje z vladami in politiko. Obe se opirata na znanost."),
            ], navodilo="Cerchiate la variante giusta, rispondete con risposte brevi, completate le frasi oppure segnate se l’affermazione è vera (V) o falsa (F)."),
            MIS("Il biglietto del treno", [
                ("Con questo tipo di biglietto il viaggiatore non può scegliere dove sedersi.", "V", "»Biglietto con prenotazione«: sedež 3A ob oknu je določen."),
                ("Il viaggio dura circa sei ore e mezza.", "F", "Od 6.31 do 10.55, torej približno štiri ure in pol."),
                ("Se il cliente perde il treno, può prendere quello successivo.", "F", "»No cambio«."),
                ("Se il cliente non parte il giorno stabilito, perde la somma versata per il biglietto.", "V", "»No rimborso«."),
                ("Se le timbratrici in stazione non funzionano, i passeggeri devono segnalarlo al controllore sul treno.", "V",
                 "»il viaggiatore deve rivolgersi, all’atto della salita, al personale di bordo«."),
                ("Il biglietto è stato acquistato in biglietteria.", "F", "»Self service« – kupljen na avtomatu."),
                ("Con quale informazione Trenitalia informa i passeggeri che, viaggiando in treno, contribuiscono a difendere l’ambiente?",
                 "Che il passeggero contribuisce a risparmiare al pianeta le emissioni di CO2.", "»Con questo viaggio risparmi circa 41 kg di CO2«."),
                ("Quale espressione viene usata da Trenitalia al posto di «biglietto del treno»?", "titolo di viaggio", "»titoli di viaggio«."),
                ("I passeggeri stranieri possono convalidare il loro biglietto sul sito www.trenitalia.com.", "F", "Na spletni strani so le dodatne informacije."),
                ("La tariffa super economy è riservata ai minorenni.", "F", "Na vozovnici piše »1 adulti«."),
            ], navodilo="Segnate se l’affermazione è vera (V) o falsa (F) o rispondete con risposte brevi."),
        ],
        "B": [
            GL("L’oceano restituisce il ponte che collegava India e Sri Lanka", [
                ("Fino al 1480 lo Sri Lanka e l’India (1) ___ (essere) collegati", "erano", "Trajno stanje v preteklosti → imperfetto."),
                ("questa sottile striscia di terra (2) ___ (riemergere) dall’acqua un paio di mesi fa", "è riemersa", "Passato prossimo z //essere//, ž. sp."),
                ("La scoperta (3) ___ (fare) grazie alle immagini satellitari", "è stata fatta", "Trpnik v passato prossimo."),
                ("Secondo gli studiosi (4) ___ (potere) trattarsi dell’innalzamento", "potrebbe", "Domneva → condizionale."),
                ("della crosta terrestre (5) ___ (dovere) allo spostamento delle placche", "dovuto", "//Dovuto a// = ki ga povzroča; deležnik."),
                ("considerano l’ipotesi che (6) ___ (trattarsi) di un’opera fatta dall’uomo", "si tratti", "//L’ipotesi che// + congiuntivo."),
                ("la moglie Sita che un crudele demone (7) ___ (rapire)", "aveva rapito", "Predpreteklost → trapassato prossimo."),
                ("se finora si pensava che lo Sri Lanka (8) ___ (essere) un’isola", "fosse", "//Pensare che// v preteklosti + congiuntivo imperfetto."),
                ("dato che (9) ___ (provare) che le 18 miglia nautiche …", "è stato provato", "Brezosebni trpnik: dokazano je bilo."),
                ("un unico pezzo di terra che (10) ___ (fare) parte del continente asiatico", "fa", "Splošno dejstvo → presente."),
            ]),
            VRZ("I bolscevichi al potere", [
                ("In occasione del (1) ___ (cento) della presa del palazzo d’Inverno", "centenario", "Stoletnica."),
                ("apre al centro (2) ___ (cultura)", "culturale", "Pridevnik."),
                ("l’(3) ___ (esporre) ripercorre la storia russa", "esposizione", "Samostalnik ž. sp.: razstava."),
                ("dalle (4) ___ (deportare) degli anni trenta", "deportazioni", "Samostalnik ž. sp. množ."),
                ("fino all’(5) ___ (assassinare) di Trotsky", "assassinio", "Samostalnik m. sp.: umor."),
                ("e di (6) ___ (valore) gli archivi storici fotografici", "valorizzare", "Glagol: ovrednotiti."),
                ("rendendoli (7) ___ (utilizzare) al grande pubblico", "utilizzabili", "Pridevnik na //-bile//, množ."),
            ], vrsta="lessico", navodilo="Completate con le parole che hanno la stessa base lessicale delle parole tra parentesi."),
            VRZ("Il Codice Da Vinci", [
                ("Le parlò … dicendole di (1) ___ restare da solo", "voler / volere", "//Vorrei// → //dicendole di voler// (nedoločnik)."),
                ("Sorella Sandrine … ma (2) ___ rispose in modo affermativo", "gli", "Odgovorila mu je → //gli//."),
                ("e aggiunse che (3) ___ aspettava fuori", "lo", "//La aspetto// (vikanje) → //lo aspettava// (njega)."),
                ("aggiungendo che (4) ___ già colpevole", "si sentiva", "//Mi sento// → //si sentiva//."),
                ("colpevole per (5) ___", "averla svegliata", "//Perché l’ho svegliata// → //per averla svegliata//."),
                ("perché lui (6) ___ soltanto qualche minuto", "sarebbe rimasto", "Prihodnjik → condizionale passato (prihodnost v preteklosti)."),
                ("nel (7) ___ convento", "loro", "//Vostro// → //loro//."),
                ("e poi (8) ___", "se ne sarebbe andato", "//Me ne andrò// → //se ne sarebbe andato//."),
                ("si assicurasse che (9) ___ ufficio fosse ben chiuso", "quell’", "//Questo// → //quello//; pred samoglasnikom //quell’//."),
            ], vrsta="besede", navodilo="Leggete il testo tratto dalla traduzione italiana del libro «Il Codice Da Vinci» di D. Brown. Completate la parafrasi secondo il senso.",
               poglavja=["futuro_condizionale_it", "zaimki_it"]),
        ],
    },
    2: {
        "A": [
            MIS("Intervista con Salvatore Aranzulla", [
                ("Quante persone lavorano al sito aranzulla.it?", "Nove. / 9.", "Osem sodelavcev in Salvatore sam."),
                ("Chi firma gli articoli che si pubblicano sul sito aranzulla.it?", "Salvatore Aranzulla.", "»vengono firmate a mio nome«."),
                ("Perché a Salvatore Aranzulla si addice il nome che porta?", "Aiuta le persone che hanno problemi tecnologici.",
                 "»una sorta di salvatore dei loro problemi tecnologici«. RIC ne sprejme odgovora »Salva i problemi«."),
                ("Che cosa contraddistingue il sito internet aranzulla.it da altri siti simili?", "Un linguaggio semplice.", "»un linguaggio da dodicenne«."),
                ("L’intervistatore è ___ nell’apprendere l’età a cui Salvatore ha creato il suo sito.", "sorpreso", "»Caspita!«"),
                ("Che cosa intende Salvatore Aranzulla quando dice «mi sequestravano»?", "Che lo portavano a casa loro.",
                 "»mi portavano a casa loro per risolvere il problema«."),
                ("Che cosa faceva Salvatore per non ripetere sempre le stesse risposte?", "Creava documenti Word per poi stamparli.",
                 "»scrivevo la soluzione in un documento Word … stampavo la soluzione«."),
                ("In Italia la metà degli utenti che ha problemi con l’informatica consulta il sito aranzulla.it.", "F", "»quasi 4 italiani su 10«."),
                ("In che modo Salvatore Aranzulla ha cominciato a guadagnare con il suo sito?", "Pubblicando banner pubblicitari sul suo sito.",
                 "»ebbi l’idea di mettere dei banner pubblicitari«."),
                ("In confronto alla somma guadagnata … nel primo mese di attività, lo stipendio del padre era ___.", "la metà / inferiore / più basso",
                 "»feci il doppio dello stipendio di mio padre«."),
                ("Perché veniva pagato in dollari?", "Perché lo pagava Google.", "»è un assegno di Google«."),
                ("Cosa fanno le aziende che ricevono recensioni negative su aranzulla.it?", "Non fanno più pubblicità sul suo sito.",
                 "»o parli bene dei nostri prodotti o stacchiamo investimenti pubblicitari«."),
                ("In cosa rimane irremovibile Salvatore Aranzulla anche a rischio di perdere i finanziamenti pubblicitari?", "Non scrive recensioni false. / Dice sempre la verità.",
                 "»Se un prodotto va bene ne parliamo bene, se fa schifo, diciamo che fa schifo.«"),
            ], navodilo="Nella registrazione sentirete un’intervista con Salvatore Aranzulla, fondatore del sito aranzulla.it. Ascoltate attentamente e "
                        "rispondete con risposte brevi, completate le frasi oppure segnate se l’affermazione è vera (V) o falsa (F)."),
        ],
        "B": [CURIOSITA],
    },
    3: [
        PIS("Commento", "**Il preside passa dalle parole ai fatti e manda gli studenti indisciplinati a zappare.** Quando un figlio o uno studente si "
            "comporta male, tante volte il genitore o il docente minacciano quasi per scherzo di mandarlo a zappare. Ma il preside di una scuola di "
            "Milano lo ha fatto davvero. «Quando per esempio trovo i ragazzi a fumare all’interno della scuola o all’esterno, il regolamento prevede "
            "una multa di 27 euro che però io ho deciso di trasformare in lavoro. … Rastrellano, raccolgono pietre, potano, abbattono gli alberi "
            "malati e trasportano manualmente gli scarti del verde. Quindi ora hanno compreso il senso della fatica,» ha dichiarato il preside "
            "Domenico Balbi. Grazie a questo progetto, in quella scuola adesso sorge un bellissimo orto. (Adattato da: news.leonardo.it, 22/1/2018)\n\n"
            "Commenta il provvedimento adottato dal preside di Milano e confrontalo con le sanzioni disciplinari nella tua scuola. Qual è, secondo te, "
            "il metodo educativo più efficace e perché?", [], "150–180", [
                "## Načrt",
                ("Uvod: kratka predstavitev ukrepa milanskega ravnatelja.", "Brez prepisovanja izhodišča."),
                ("Komentar: prednosti (koristno delo, spoznanje vrednosti truda) in morebitne slabosti.", "Prvo vprašanje."),
                ("Primerjava z vzgojnimi ukrepi na tvoji šoli (opomini, ukori).", "Drugo vprašanje."),
                ("Najučinkovitejša metoda po tvojem mnenju in zakaj.", "Tretje vprašanje."),
                ("Sklep.", "Preštej besede (150–180)."),
            ], 15),
        TEMA("**L’odissea di un bambino abbandonato dalla propria madre per amore** – Con quali motivazioni la madre di Enaiatollah Akbari abbandona "
             "il figlio e come questi affronta la vita di profugo?\n\nNon scrivere sul libro e sull’autore in generale. I tuoi commenti e le tue "
             "considerazioni si devono riferire al tema proposto.", [], "250–300", [
                "## Načrt",
                ("Uvod: mati pusti desetletnega Enaiatollaha samega v Pakistanu.", "Navezava na naslov."),
                ("Materini razlogi: nevarnost talibanov in hazarskih preganjanj, dolg očetovih delodajalcev, želja po boljši prihodnosti; njena "
                 "zadnja navodila (ne kradi, ne jemlji drog, ne uporabljaj orožja).", "Prvo vprašanje, s konkretnimi podrobnostmi."),
                ("Kako se znajde kot begunec: delo v Quetti in Iranu, nevarne poti čez meje, prijateljstva, iznajdljivost in vztrajnost.", "Drugo vprašanje."),
                ("Razmislek: ali je bila materina odločitev dejanje ljubezni.", "Lastna presoja."),
                ("Sklep.", "Preštej besede (250–300)."),
             ], 20, delo="Fabio Geda: «Nel mare ci sono i coccodrilli»"),
    ],
}
