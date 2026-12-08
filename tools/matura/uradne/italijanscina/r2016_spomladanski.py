# Italijanščina, spomladanski rok 2016 (M161-221-1-1/2/3 osnovna, M161-222-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M161-221-1-4 (s transkripcijama posnetkov); razlage so naše.
LETO, ROK = 2016, "spomladanski"
DATUM = "sobota, 11. junij 2016"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m161-221-1-1/2016101211575182/?m=1476266214", 2: "https://www.ric.si/mma/m161-221-1-2/2016101211575237/?m=1476266215", 3: "https://www.ric.si/mma/m161-221-1-3/2016101211575367/?m=1476266216"},
    "VR": {1: "https://www.ric.si/mma/m161-222-1-1/2016101211575542/?m=1476266218", 2: "https://www.ric.si/mma/m161-222-1-2/2016101211575630/?m=1476266219", 3: "https://www.ric.si/mma/m161-222-1-3/2016101211575855/?m=1476266220"},
    "ocenjevanje": "https://www.ric.si/mma/m161-221-1-4/2016101211575459/?m=1476266217",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2016101309145808",
}
TOCKE = {("OR", 1): 54, ("OR", 2): 26, ("OR", 3): 35, ("VR", 1): 57, ("VR", 2): 26, ("VR", 3): 35}

VIRI = {
    "«Cammino fra le nuvole per cercare me stesso»": ("Da: lastampa.it, 10/2/2012",
        "Intervju z vrvohodcem Andreom Lorenijem, ki hodi po vrvi na velikih višinah. Odgovorov (A–L) je dvanajst, vprašanj deset."),
    "Se gestire un albergo è un gioco da ragazzi": ("Da: lastampa.it, 10/2/2012",
        "Projekt »Mission in Polsa«: dijaki dva tedna sami vodijo hotel s 150 posteljami, direktorica je 19-letna Giada."),
    "Italiani prudenti in spiaggia. Così il sole non fa più paura": ("Da: canali.kataweb.it, 8/2/2012",
        "Italijani in sonce ter nasveti ministrstva za zdravje proti vročini. Za vsako vrzel so štiri možnosti."),
    "All’università come a scuola. Matricole iscritte da genitori e nonni": ("Da: corriere.it, 24/8/2011",
        "Starši in stari starši, ki namesto brucev kličejo na univerzo. V vrzeli sodijo svojilni pridevniki."),
    "Pazzo per videogiochi, madre chiama carabinieri": ("Da: ansa.it, 12/6/2011",
        "Mama trinajstletnika, zasvojenega z vojnimi videoigrami, je poklicala karabinjerje. V vrzeli sodijo členi in predlogi."),
    "Cade con gli sci e sveglia un orso in letargo: azzannato dodicenne": ("Da: corriere.it, 26/3/2011",
        "Švedski deček je med smučanjem zunaj proge padel v brlog medveda. Glagoli v oklepajih so ob vrzelih."),
    "Scambi culturali": ("GR1 ragazzi, 23/1/2012",
        "Dijaki dveh rimskih gimnazij pripovedujejo o izmenjavi v Indiji: družina v New Delhiju, šola in simulacija konference OZN v Chennaiju."),
    "GR1: maltempo": ("GR1, 3/2/2012", "Radijska poročila o snegu v Rimu in osrednji ter južni Italiji ter vremenska napoved."),
    "Troppo traffico e benzina cara? Ecco Jungo, l’autostop di massa": ("Da: canali.kataweb.it, 23/3/2012",
        "Jungo, organizirano štopanje iz Trentina: izkaznica, plačilo po kilometru, sledenje vožnji in »Jungo rosa« za ženske."),
    "«Rovinato un quadro di Leonardo»: polemica tra gli esperti del Louvre": ("Da: firenze.repubblica.it, 31/12/2011",
        "Spor o restavriranju Leonardove slike »Sveta Ana z Marijo in Jezusom« v Louvru; zagovarja ga florentinska strokovnjakinja Cecilia Frosinini."),
    "Ladro prigioniero di un rottweiler": ("Da: ilpiccolo.gelocal.it, 4/2/2012",
        "Tat je ponoči vlomil v podjetje, rotvajler Rex pa ga je do jutra zadržal v pisarni. Glagoli v oklepajih so ob vrzelih."),
    "Quando le bibite gassate sono bandite dalle scuole": ("Da: corriere.it, 11/11/2011",
        "Prepovedi in davki na sladke pijače v šolah po Evropi. V vrzeli sodijo besede iz iste besedne družine kot besede v oklepajih."),
    "Esplode la bici-mania": ("Da: canali.kataweb.it, 11/11/2011",
        "Italijani vse več kolesarijo; redni in občasni kolesarji po pokrajinah. V vsako vrzel sodi ena beseda."),
}

MALTEMPO = MIS("GR1: maltempo", [
    ("Da quando a Roma non è caduta la neve?", "Dal 1985.", "»il che non succedeva dal 1985«."),
    ("Il maggior problema in questi giorni a Roma è muoversi per la città.", "V", "»A soffrire principalmente la circolazione stradale«."),
    ("A parte la neve, che cosa ostacola il traffico in città?", "La caduta di numerosi alberi.", "»a complicare le cose la caduta di numerosi alberi«."),
    ("Chi ha soccorso oggi i bambini dell’asilo?", "La polizia (e i carabinieri).", "Klici policiji in karabinjerjem, »che hanno anche soccorso … i bambini«."),
    ("Per quanti giorni le scuole resteranno chiuse?", "Due giorni.", "»Scuole e uffici pubblici chiusi oggi e domani«."),
    ("Dalla stazione Termini i treni partono regolarmente.", "F", "»partono con il contagocce« = po kapljicah, redko."),
    ("Durante la notte smetterà di nevicare.", "V", "»Avremo una pausa notturna«."),
    ("Quale parte dell’Italia è la più colpita dal maltempo?", "Centro-sud.", "»centro-sud bloccato dal gelo e dalla neve«."),
    ("Il maltempo ha già provocato vittime.", "V", "»A Isernia trovato morto un uomo«."),
    ("In alcune regioni del sud oggi piove.", "V", "»sul resto del sud rovesci e temporali«."),
    ("In due delle regioni elencate domani nevicherà. Cerchiate le risposte giuste.", ["Toscana", "Veneto", "Friuli-Venezia-Giulia", "Emilia-Romagna"],
     "A, D", "Sneg tudi v Toskani in Emiliji - Romanji; v Venetu in Furlaniji bo le oblačno. Za točko sta potrebna oba odgovora."),
    ("Domani in tutta Italia le temperature saranno sotto lo zero.", "F", "Na jugu, zlasti na Siciliji, bo nad ničlo."),
], navodilo="Ascoltate attentamente le previsioni del tempo. Rispondete con risposte brevi oppure cerchiate l’affermazione o la risposta giusta.")

OR = {
    1: {
        "A": [
            AB("«Cammino fra le nuvole per cercare me stesso»", {
                "A": "Mi assistono un gruppo di tecnici e la mia fidanzata. In genere vengo chiamato per degli eventi. Quindi faccio un sopralluogo, redigo "
                     "un progetto che viene poi approvato da un ingegnere e alla fine monto il cavo.",
                "B": "Camminare su un filo non è un obbiettivo complesso, il difficile è farlo a 50 o 90 metri, è una situazione del tutto innaturale, "
                     "sono richiesti concentrazione e nervi saldi.",
                "C": "È complicato rispondere. È un insieme di paura, solitudine e libertà. Quando sono lassù ho la massima concentrazione, non vedo e "
                     "non sento nulla. L’emozione e la gioia esplodono solo alla fine.",
                "D": "Nel funambolismo c’è un che di magico, e sicuramente di metafisico e filosofico, forse molto più che in altre discipline circensi.",
                "E": "Sono 5 anni che faccio grandi altezze, 10 che cammino sul cavo e 13 che lavoro come artista di strada. Ho imparato da autodidatta "
                     "e poi ho seguito un corso alla Flic, scuola di circo.",
                "F": "Tengo tutto in un furgone. Ci sono i cavi in acciaio, il paranco e l’asta che mi sono costruito unendo dei tubi di ferro. Infine ci "
                     "sono i costumi. È tutto realizzato artigianalmente.",
                "G": "Non è che da bambino sognassi di diventare funambolo, si è trattato di una serie di circostanze. Ho iniziato ad esibirmi come "
                     "artista di strada, poi ho incontrato il funambolismo. Col tempo ho capito che questo lavoro era un buon mezzo per arrivare a "
                     "fare il genere di vita a cui aspiravo.",
                "H": "Se l’installazione lo permette e sono poco nervoso lo faccio. Ma solo quando mi sento tranquillo, perché se sei nervoso trasmetti "
                     "questa tensione al cavo che comincia a vibrare.",
                "I": "In effetti a fare grandi altezze ci sono solo io. Di funamboli però ne esistono altri, perlopiù stranieri, che si esibiscono nei circhi.",
                "J": "Mi piacerebbe tornare nella mia città a sorpresa con un’installazione illegale, quindi non posso dire nulla…",
                "K": "Sì, la paura c’è, ma è la stessa che si può avere andando in bici in una grande città. Inoltre la paura quando sono sul filo è "
                     "un’amica che mi serve a eseguire il numero con grande attenzione e cura, evitando di fare stupidaggini.",
                "L": "All’inizio mi esercitavo su una corda di canapa tesa tra due alberi nel mio giardino, poi dalla canapa sono passato all’acciaio, "
                     "perché quasi da subito ho capito di preferire il filo teso. Ora mi alleno su un cavo alto 2 metri inclinato e molto molle.",
            }, [
                ("Quando ha deciso che camminare sul filo sarebbe diventata la sua professione?", "G", "»Non è che da bambino sognassi …«: spletu okoliščin."),
                ("Da quanto tempo si dedica a questa professione?", "E", "Števila let."),
                ("Lei è l’unico in Italia a esibirsi a queste altezze?", "I", "»ci sono solo io«."),
                ("Che cosa prova quando cammina sul filo?", "C", "»un insieme di paura, solitudine e libertà«."),
                ("Non teme di farsi male?", "K", "»Sì, la paura c’è«."),
                ("Guarda giù prima di esibirsi?", "H", "»lo faccio« le, ko je miren."),
                ("Come si svolge il suo lavoro?", "A", "Ogled kraja, načrt, montaža."),
                ("Quali attrezzi usa?", "F", "Jeklenice, vitel, palica."),
                ("Le sue tecniche di allenamento sono cambiate con il tempo?", "L", "»All’inizio … Ora mi alleno«."),
                ("Qual è il suo prossimo obiettivo?", "J", "»Mi piacerebbe tornare nella mia città«. Odveč sta B in D."),
            ], navodilo="Leggete attentamente le domande e abbinate le risposte giuste in modo da formare l’intervista. Le domande sono nell’ordine "
                        "giusto. Ci sono più risposte che domande."),
            MIS("Se gestire un albergo è un gioco da ragazzi", [
                ("Per quanto tempo Giada Cuel è la responsabile dell’albergo «La Betulla»?", "Quindici giorni.", "»per quindici giorni acclamata direttrice«."),
                ("Gli studenti fanno tutti i lavori da soli.", "V", "»senza l’aiuto degli adulti«."),
                ("Chi rappresenta la maggior parte dei clienti dell’albergo in questo periodo?", "Gli alunni di altre scuole.", "»I clienti … sono gli alunni di altre scuole«."),
                ("Gli imprenditori locali vengono all’albergo «La Betulla» perché", ["sono interessati a vedere come funzionano le cose.",
                 "desiderano essere trattati con particolare attenzione.", "vogliono insegnare agli studenti come si trattano i clienti esigenti.",
                 "non hanno un altro locale pubblico dove andare."], "A", "»curiosi di vivere questa esperienza«."),
                ("In quali altre scuole gli studenti hanno la possibilità di amministrare un albergo?", "In nessuna.", "»Il progetto è unico in Europa«."),
                ("Che cosa significa l’espressione «struttura ricettiva»?", "Albergo. / Hotel.", "Nastanitveni objekt."),
                ("L’albergo in cui lavorano i ragazzi", ["è stato costruito per organizzarvi gli stage per gli studenti.",
                 "è aperto solo nel periodo dello stage degli studenti.", "viene preso in affitto dalla scuola.", "è di proprietà della scuola."], "C",
                 "»appositamente affittata dalla scuola per due settimane«."),
                ("Durante questo stage gli studenti", ["prendono degli ottimi voti.", "mettono in pratica la teoria che hanno imparato.",
                 "imparano a trattare gli ospiti stranieri.", "guadagnano abbastanza bene."], "B", "»fare le cose che studiano sui libri«."),
                ("Quanti settori dell’albergo di cui sono responsabili gli studenti vengono menzionati nel testo?", "Sei.",
                 "Recepcija, animacija, nastanitev, trženje, hrana in pijača, uprava."),
                ("Come comincia la giornata lavorativa per i responsabili dei diversi settori?", "Con una riunione.", "»Tutte le mattine facciamo una riunione«."),
                ("I ragazzi non litigano mai.", "F", "»a volte non mancano litigi«."),
                ("Durante il lavoro le amicizie contano molto.", "F", "Prijateljica je med delom le sodelavka."),
                ("Per i ragazzi questa esperienza è un gioco.", "F", "»non stiamo giocando, stiamo lavorando«."),
                ("Perché alcune ragazze sono vestite da suore?", "Perché hanno le prove per uno spettacolo.", "Predstava za poljske goste."),
                ("Gli studenti polacchi sono ospiti dell’albergo per fare", ["una vacanza studio.", "una vacanza sulla neve.", "uno stage in cucina.",
                 "uno spettacolo teatrale."], "B", "//Settimana bianca// = zimske počitnice na snegu."),
                ("Nella frase «Tutto questo sotto lo sguardo vigile, ma che fa trapelare orgoglio …» l’espressione «fa trapelare» significa",
                 ["controlla.", "nasconde.", "sottolinea.", "esprime."], "D", "//Trapelare// = pronicati, izdati se."),
            ], navodilo="Rispondete con risposte brevi oppure cerchiate l’affermazione o la risposta giusta."),
        ],
        "B": [
            LMC("Italiani prudenti in spiaggia. Così il sole non fa più paura", [
                ("pronte a cospargere i bambini dopo ogni _1_", ["gioco", "lavaggio", "bagno", "pasto"], "C", "Po vsakem kopanju v morju."),
                ("svolgendo altre attività, come _2_ per strada", ["passeggiare", "viaggiare", "fermare", "venire"], "A", "Sprehajanje po ulici."),
                ("non agiscono solo durante la bella _3_", ["settimana", "vacanza", "vita", "stagione"], "D", "//La bella stagione// = poletje."),
                ("Non _4_ di casa nelle ore più calde", ["scappare", "salire", "uscire", "andare"], "C", "//Uscire di casa//."),
                ("Bere _5_ due litri d’acqua al giorno", ["almeno", "più", "alquanto", "intorno"], "A", "Vsaj dva litra."),
                ("Indossare indumenti _6_, non aderenti", ["superficiali", "leggeri", "bagnati", "caldi"], "B", "Lahka oblačila."),
                ("Abbassare la temperatura corporea con bagni e _7_", ["piscine", "lavaggi", "massaggi", "docce"], "D", "Kopeli in prhe."),
                ("pasti leggeri e distribuiti _8_ la giornata", ["durante", "mentre", "fra", "in"], "A", "//Durante// je predlog; //mentre// je veznik."),
                ("Limitare l’attività fisica intensa soprattutto nelle _9_ più calde", ["sere", "mattine", "notti", "ore"], "D", "//Le ore più calde//."),
                ("aprirle di sera, quando l’aria esterna è più _10_", ["calda", "fresca", "tiepida", "gelida"], "B", "Zvečer je zrak bolj svež."),
                ("evitare di lasciare anche per _11_ tempo persone o animali", ["molto", "un po’", "poco", "illimitato"], "C", "//Anche per poco tempo// = niti za kratek čas."),
            ], navodilo="Tra le soluzioni elencate alla fine del testo rispettivamente per ogni numero, cerchiate quella giusta."),
            VRZ("All’università come a scuola. Matricole iscritte da genitori e nonni", [
                ("quando non accompagnano i figli ai test, verificano (1) ___ presenza", "la loro", "//Loro// ima vedno člen, tudi pri sorodnikih."),
                ("«Mi perdoni, sa se (2) ___ figlio è arrivato?»", "mio", "Sorodnik v ednini brez pridevka: brez člena."),
                ("«Sono (3) ___ disperazione.»", "la nostra", "Ni sorodnik, zato s členom."),
                ("«Mi mandi (4) ___ figlio.»", "suo", "Vljudnostna oblika //Lei// → //suo//; sorodnik v ednini brez člena."),
            ], vrsta="zaimki", navodilo="Completate il testo con gli aggettivi possessivi facendo attenzione all’uso dell’articolo.",
               poglavja=["zaimki_it", "samostalnik_pridevnik_it"]),
            VRZ("Pazzo per videogiochi, madre chiama carabinieri", [
                ("La madre (1) ___ un tredicenne", "di", "Svojilni //di//."),
                ("alla stazione (2) ___ carabinieri", "dei", "//Di// + //i//."),
                ("stava manifestando (3) ___ ossessiva dipendenza", "un’ / una", "Nedoločni člen ž. sp.; pred samoglasnikom tudi //un’//."),
                ("un sito riservato (4) ___ maggiorenni", "ai", "//Riservato a// + //i//."),
                ("(5) ___ passione ha portato il ragazzo", "La", "Določni člen."),
            ], vrsta="cleni", navodilo="Completate il testo con gli articoli o con le preposizioni semplici o articolate."),
            GL("Cade con gli sci e sveglia un orso in letargo: azzannato dodicenne", [
                ("«Non (1) ___ (avventurarsi) nei fuoripista, è pericoloso!»", "avventurarti / ti avventurare",
                 "Nikalni velelnik 2. os. ed. = //non// + nedoločnik; naslonka je lahko pred ali za njim."),
                ("il ragazzino (2) ___ (cadere) in una buca", "è caduto", "Passato prossimo z //essere//."),
                ("ma in verità quella (3) ___ (essere) la tana", "era", "Imperfetto: opis stanja."),
                ("il bestione … (4) ___ (attaccare) il piccolo malcapitato", "ha attaccato", "Passato prossimo."),
                ("il ragazzo (5) ___ (riuscire) a scappare", "è riuscito", "//Riuscire// z //essere//."),
                ("(6) ___ (Ricoverare) all’ospedale della vicina Ostersund", "È stato ricoverato", "Trpnik."),
                ("la protezione ambientale svedese (7) ___ (decidere)", "ha deciso", "Passato prossimo."),
                ("non (8) ___ (essere) necessario abbatterlo", "sarà / è", "Prihodnjik ali sedanjik."),
            ]),
        ],
    },
    2: {
        "A": [
            VF("Scambi culturali", [
                ("I ragazzi intervistati sono appena tornati dall’India.", "V", "»sono appena tornati dall’India e dalla Cina«."),
                ("I ragazzi hanno partecipato a un progetto di scambio culturale.", "V", "»in uno scambio culturale«."),
                ("In India Carlotta ha dormito in un albergo.", "F", "Pri indijski družini."),
                ("Carlotta condivideva la camera con una ragazza più grande di lei.", "F", "»di poco più piccola di me«."),
                ("La famiglia che Carlotta ha conosciuto da vicino è molto religiosa.", "V", "Strogo hindujska in vegetarijanska."),
                ("A Nuova Delhi la gente rispetta il codice stradale.", "F", "»Non esistono regole della strada«."),
                ("In India Carlotta ha visitato una scuola pubblica.", "F", "»una scuola privata«."),
                ("I metodi d’insegnamento sono molto simili a quelli delle scuole italiane.", "F", "»molto diversa dalla scuola italiana«."),
                ("A scuola gli studenti indiani producono oggetti artigianali.", "V", "Keramika, poslikano blago."),
                ("I ragazzi e le ragazze indiane non hanno relazioni amorose prima di sposarsi.", "V", "»non c’è nulla prima del matrimonio«."),
                ("I ragazzi indiani scelgono da soli il partner con cui sposarsi.", "F", "»sono tutti matrimoni combinati«."),
                ("A Chennai i ragazzi hanno studiato le strategie per portare avanti un buon dibattito.", "V", "»esercitare le capacità di dibattito«."),
                ("Alle simulazioni i ragazzi rappresentano il proprio paese.", "F", "»una nazione che poi in realtà non è la propria«."),
                ("Molti ragazzi troveranno lavoro nella diplomazia.", "V", "»portare i ragazzi sulla strada verso un futuro diplomatico«."),
            ], navodilo="Ascoltate attentamente e segnate se l’affermazione è vera (V) o falsa (F)."),
        ],
        "B": [MALTEMPO],
    },
    3: [
        PIS("Risposta a un post", "Leggi il seguente post che una mamma preoccupata ha pubblicato su un forum italiano.\n\n**Troppo computer** – «Sono la "
            "mamma di una sedicenne con cui devo lottare ogni giorno per toglierla dal computer. Lei mi dice che altrimenti non sa cosa fare! Mi date "
            "qualche consiglio per farle passare il tempo in maniera più utile e senza sentirmi dire: ma allora che faccio? Paola, Bologna»\n\n"
            "Rispondi alla signora Paola. Raccontale del tuo «rapporto» con il computer e cerca di aiutarla con qualche consiglio su come comportarsi "
            "con la figlia adolescente.", [], "120–150", [
                "## Načrt",
                ("Nagovor (Gentile signora Paola) in razumevanje njene skrbi.", "Primerna oblika odgovora na forumu."),
                ("Tvoj odnos do računalnika: koliko časa, za kaj ga uporabljaš.", "Prvi del naloge."),
                ("Nasveti: skupne dejavnosti, šport, prostovoljstvo, dogovor o pravilih, pogovor brez prepovedi.", "Drugi del naloge."),
                ("Pozdrav.", "Preštej besede (120–150)."),
            ], 15),
        TEMA("Scrivi un tema di 220–250 parole, scegliendo uno dei seguenti titoli:", [
            "**Uomini e donne: due sessi, due mondi.** Siamo veramente diversi o sono solo i pregiudizi a distinguerci?",
            "**Ecologia, cura dell’ambiente, inquinamento: temi che ci riguardano tutti quanti.** Tu che cosa fai per salvaguardare la natura?",
        ], "220–250", [
            "## Načrt (tema 2, varovanje narave)",
            ("Uvod: zakaj okolje zadeva vse.", "Navezava na naslov."),
            ("Kaj narediš sam: ločevanje odpadkov, kolo ali javni prevoz, varčevanje z vodo in energijo.", "Konkretni primeri."),
            ("Kaj bi lahko naredili šola, občina, država.", "Širši pogled."),
            ("Sklep.", "Preštej besede (220–250)."),
        ], 20),
    ],
}

VR = {
    1: {
        "A": [
            MIS("Troppo traffico e benzina cara? Ecco Jungo, l’autostop di massa", [
                ("Il sistema Jungo", ["è un nuovo modo di fare surf.", "è un metodo di raccogliere dati sugli automobilisti.",
                 "è un progetto sperimentale cominciato nel Trentino.", "è un’associazione di autostoppisti."], "C", "»in corso di sperimentazione che arriva dal Trentino«."),
                ("Perché il sistema Jungo è sicuro?", "Perché tutti i dati vengono raccolti in una centrale operativa.", "Podatki voznika in potnika gredo v centralo."),
                ("Colui che si serve dello Jungo", ["può ottenere un passaggio di 10 km al massimo.", "ricompensa l’autista con la somma convenuta.",
                 "è in contatto con la centrale operativa durante tutto il percorso.", "trova il passaggio solo in autostrada."], "B", "Vnaprej določena cena vozovnice."),
                ("Jungo è riservato agli studenti e ai disoccupati.", "F", "»si rivolge a tutti, dal manager alla casalinga«."),
                ("Quale scopo vorrebbero realizzare gli inventori del sistema Jungo?", "Diminuire il traffico.", "»l’ambizioso obiettivo di diminuire il traffico«."),
                ("Jungo parte dalla considerazione che", ["la gente dovrebbe essere meno diffidente e più solidale.",
                 "i posti-auto vuoti rappresentano un’enorme risorsa sprecata.", "le strade dovrebbero essere utilizzate come nastri trasportatori.",
                 "il mondo degli insetti è ideale per imparare a cooperare con gli altri."], "B", "»si basa sull’assunto che … auto con sedili inutilizzati«."),
                ("Quale espressione colloquiale viene usata nel testo per riferirsi al breve passaggio in macchina?", "Uno strappo.", "//Dare uno strappo// = peljati koga."),
                ("I membri dello Jungo devono rinnovare la tessera annualmente.", "F", "Članarina je 15 evrov na dve leti."),
                ("Per diventare membro dell’associazione bisogna essere", ["italiani.", "maggiorenni.", "muniti di patente.", "«puliti» cioè mai condannati."], "D",
                 "Izkaznico dobi le, kdor nima kazenskih ali prometnih prekrškov."),
                ("Jungo si limita al viaggio in macchina.", "F", "Velja tudi za motor, s čelado."),
                ("In che cosa consiste l’opzione Jungo rosa?", "Le donne hanno la possibilità di accettare passaggi solo da altre donne.", "Z rožnatim trakom v roki."),
                ("Nel caso si verificassero comportamenti scorretti durante il viaggio", ["il trasgressore sarebbe subito consegnato alla polizia.",
                 "il responsabile sarebbe espulso dall’associazione Jungo.", "il colpevole sarebbe subito sottoposto a un’investigazione interna.",
                 "il responsabile sarebbe sottoposto a un’indagine interna dopo quattro segnalazioni."], "D", "»dopo quattro segnalazioni viene avviata un’istruttoria«."),
                ("Che cosa diminuirebbe se tutti usassero il metodo Jungo? (navedite tri)", "Il tempo di spostamento, le spese per la benzina, le emissioni di smog, il traffico.",
                 "Zadoščajo trije od štirih."),
                ("Quale espressione viene usata nel testo con il significato di «territorio dove è stato sperimentato» il sistema Jungo?", "Zona pilota.",
                 "»In Trentino, la zona pilota«."),
                ("La maggior parte delle persone che offrono un passaggio agli Jungonauti lo fa senza pensare al guadagno.", "V",
                 "»l’80 per cento dei guidatori rifiuta ancora il compenso«."),
                ("Quale fattore influisce sulla riduzione dei tempi d’attesa di un passaggio in macchina?", "Il numero di persone che conoscono il sistema Jungo.",
                 "»Più gente conosce l’iniziativa, più aumenta la propensione all’imbarco«."),
            ], navodilo="Cerchiate la risposta o l’affermazione giusta, rispondete con risposte brevi oppure cercate l’espressione richiesta."),
            MIS("«Rovinato un quadro di Leonardo»: polemica tra gli esperti del Louvre", [
                ("Il restauro … è «ormai agli sgoccioli». La frase si riferisce al fatto che", ["i lavori stanno andando a gonfie vele.",
                 "i lavori stanno procedendo molto lentamente.", "i lavori stanno per concludersi.", "i lavori sono stati interrotti."], "C",
                 "//Essere agli sgoccioli// = biti pri koncu."),
                ("La storica dell’arte Cecilia Frosinini", ["è un’esperta restauratrice delle opere di Leonardo.", "è membro del comitato che si occupa del restauro.",
                 "è la responsabile del dipartimento di restauro al Louvre.", "è la direttrice dell’Opificio delle Pietre Dure."], "B",
                 "»nominata nella commissione internazionale che cura il restauro«."),
                ("I due studiosi francesi hanno deciso di abbandonare il progetto perché", ["sono stati criticati dal comitato scientifico.",
                 "sono contrari alle tecniche adoperate nel restauro.", "sono stati invitati a far parte di un’altra commissione.",
                 "sostengono che si dovrebbero usare metodi di restauro più aggressivi."], "B", "Metode so po njunem »troppo aggressivi«."),
                ("Cecilia Frosinini al momento è impegnata anche", ["nella preparazione di un libro sui dipinti di Leonardo.",
                 "nell’organizzazione di un convegno internazionale a Londra.", "nella ricerca sullo stato di conservazione di un altro quadro di Da Vinci.",
                 "nella presentazione delle avanzatissime tecniche di restauro."], "C", "Druga Leonardova slika v Uffizijih. Na konferenco v London je le povabljena."),
                ("L’esperta italiana pensa che i due studiosi francesi non siano al corrente delle novità nel campo del restauro.", "V", "»evidentemente non aggiornati«."),
                ("Per la restauratrice Cinzia Pasquali questo è il primo importante incarico.", "F", "Delala je že v Versaillesu in Apolonovi galeriji."),
                ("Jean-Pierre Cuzin ha un importante incarico al Louvre.", "F", "Je nekdanji vodja oddelka in že upokojen."),
                ("Nel corso del restauro Cinzia Pasquali, la restauratrice,", ["ha modificato i colori originali.", "ha tolto alcuni strati di vernice.",
                 "ha rinfrescato l’opera con vernice trasparente.", "ha pulito lo strato superiore ingiallito."], "B",
                 "Stanjšala je plasti prozornega laka; originalne barve se ni dotaknila."),
                ("Di quale sistema si sono serviti gli esperti per misurare lo spessore della vernice aggiunta sul quadro?", "Il sistema di misurazione in micron.",
                 "»un sistema di misurazione in micron«."),
                ("Gli appassionati della pittura di Leonardo possono consultare su internet i risultati delle analisi.", "V", "»Possiamo visionare online su un sito web«."),
                ("La pulitura del quadro è stata eseguita con metodi nuovissimi.", "F", "»sistemi di pulitura collaudati da più di vent’anni«."),
                ("La studiosa fiorentina e i responsabili al Louvre sostengono che l’opera non è danneggiata.", "V", "»l’opera … non corre pericoli«."),
            ], navodilo="Cerchiate la risposta o l’affermazione giusta oppure rispondete con risposte brevi."),
        ],
        "B": [
            GL("Ladro prigioniero di un rottweiler", [
                ("(1) ___ (Entrare), l’uomo si è anche ferito ad una mano.", "Entrando", "Gerundij: med vstopanjem."),
                ("ha pensato che forse il peggio era passato, (2) ___ (prendere) il mazzo di chiavi", "ha preso", "Passato prossimo v nizu dejanj."),
                ("ad attenderlo, nel buio, (3) ___ (esserci) Rex", "c’era", "Imperfetto: opis."),
                ("La mattina seguente (4) ___ (trovare) dal proprietario", "è stato trovato", "Trpnik (//dal proprietario//)."),
                ("Gli operai hanno notato che Rex (5) ___ (agitarsi) dietro la porta", "si agitava", "Imperfetto: sočasno trajajoče dejanje."),
                ("Ho pensato che (6) ___ (trattarsi) di un operaio", "si trattasse / si trattava", "//Pensare che// + congiuntivo imperfetto (pogovorno tudi indikativ)."),
                ("ha detto … che (7) ___ (entrare) dalla finestra", "era entrato", "Trapassato prossimo: pred izjavo."),
                ("Diciamo che gli (8) ___ (andare) bene.", "è andata", "//Andare bene a qualcuno//; brezosebno ž. sp."),
                ("Se il cane lo avesse preso, per lui tutto (9) ___ (finire) molto peggio", "sarebbe finito", "Neresnični pogoj v preteklosti."),
            ], navodilo="Completate il testo con le forme opportune dei verbi tra parentesi."),
            VRZ("Quando le bibite gassate sono bandite dalle scuole", [
                ("nella guerra al cibo (1) ___ (nuocere) alla salute", "nocivo", "Pridevnik: škodljiv."),
                ("Anche i (2) ___ (Danimarca) sono corsi ai ripari", "danesi", "Prebivalci Danske."),
                ("ha provocato l’immediata (3) ___ (reagire) della Coca-Cola", "reazione", "Samostalnik ž. sp."),
                ("i risultati di studi e (4) ___ (ricercare)", "ricerche", "Samostalnik, ž. sp. množ."),
                ("sull’(5) ___ (obeso) infantile", "obesità", "Samostalnik: debelost."),
            ], vrsta="lessico", navodilo="Completate il testo con le parole che hanno la stessa base lessicale delle parole tra parentesi."),
            TR(None, [
                ("Signor Rossi, mi ascolti in ne hodite ven v tem mrazu.", "e non esca con questo freddo", "Vljudnostni velelnik (//Lei//) = congiuntivo: //non esca//."),
                ("Žal ga nismo uspeli prepričati, benché ci avessimo provato diverse volte.", "Purtroppo non siamo riusciti a convincerlo",
                 "//Riuscire// z //essere//; naslonka na nedoločniku."),
                ("Niti ti niti tvoj bratranec nimata pravice di giudicarmi così severamente.", "Né tu né tuo cugino avete il diritto",
                 "//Né … né//; glagol v 2. os. množ., ker je med osebki //tu//."),
            ], navodilo="Traducete in italiano.", tocke=[2, 2, 2], poglavja=["congiuntivo_it", "zaimki_it", "besedisce_it"]),
            VRZ("Esplode la bici-mania", [
                ("il club degli amanti delle due (1) ___", "ruote", "//Le due ruote// = kolo."),
                ("al tempo perso in cerca di (2) ___", "parcheggio", "Iskanje parkirišča."),
                ("Gli appassionati della bici si (3) ___ in due categorie", "dividono", "Delijo se."),
                ("C’è chi la usa abitualmente come mezzo di (4) ___", "trasporto", "//Mezzo di trasporto//."),
                ("meno disposti a (5) ___ all’auto", "rinunciare", "//Rinunciare a//."),
                ("giungere senza sforzo a (6) ___", "destinazione", "//Giungere a destinazione//."),
                ("Un esercito silenzioso, (7) ___ soprattutto di uomini", "composto / costituito", "Sestavljen iz."),
                ("comuni di media (8) ___", "grandezza", "Srednje velike občine."),
                ("se da un (9) ___ è quasi impossibile …, dall’altro", "lato", "//Da un lato … dall’altro//."),
            ], vrsta="besede", navodilo="Completate il testo con una sola parola mancante."),
        ],
    },
    2: {
        "A": [
            MIS("Scambi culturali", [
                ("I ragazzi che partecipano alla trasmissione radiofonica sono di", ["Nuova Delhi.", "Roma.", "Chennai."], "B", "»di due licei romani«."),
                ("I ragazzi sono stati in India", ["per partecipare ad una conferenza delle Nazioni Unite.", "per prender parte ad un progetto internazionale di scambio.",
                 "per partecipare ad una ricerca sulle scuole indiane."], "B", "»in uno scambio culturale«."),
                ("A Nuova Delhi Carlotta ha abitato ___.", "da una famiglia (indiana)", "»ho alloggiato presso una famiglia indiana«."),
                ("Carlotta ha condiviso la camera con una ragazza", ["della stessa età.", "maggiore di lei.", "minore di lei."], "C", "»di poco più piccola di me«."),
                ("Com’è Nuova Delhi secondo Carlotta?", "Caotica. / Poco vivibile. / Inquinata.", "Zadošča en pridevnik."),
                ("In India Carlotta ha visitato una scuola", ["privata.", "pubblica.", "internazionale."], "A", "»una scuola privata ma molto attrezzata«."),
                ("La scuola indiana di cui è stata ospite è meglio attrezzata della scuola che frequenta Carlotta in Italia.", "V",
                 "»molto meglio di una scuola pubblica italiana«."),
                ("La scuola di cui è stata ospite è frequentata da ragazzi che provengono da famiglie", ["comuni.", "ricche.", "straniere."], "B",
                 "»alta borghesia indiana«."),
                ("L’insegnamento nella scuola indiana è basato ___.", "sulle attività pratiche (manuali)", "»molto più basata sull’attività manuale«."),
                ("A che età mediamente si sposano i ragazzi indiani?", "A 25 anni. / Da 23 a 25 anni.", "»a 25 anni, 23 anni minimo«."),
                ("Sono i genitori a decidere con chi si sposeranno i loro figli.", "V", "»matrimoni combinati«."),
                ("Quale attività hanno sviluppato i ragazzi che sono stati a Chennai?", "Il dibattito.", "Simulacija OZN za vajo debatiranja."),
                ("Alle simulazioni i ragazzi italiani hanno rappresentato l’Italia.", "F", "Portugalsko in Bangladeš."),
                ("Perché i ragazzi prendono molto sul serio le simulazioni?", "Perché nel futuro potrebbero trovare lavoro in diplomazia.",
                 "»un futuro diplomatico«."),
            ], navodilo="Ascoltate attentamente e cerchiate la risposta o l’affermazione giusta, completate le frasi oppure rispondete con risposte brevi."),
        ],
        "B": [MALTEMPO],
    },
    3: [
        PIS("Commento", "Leggi il messaggio che ha originato una accesa discussione su un forum.\n\n**I genitori ed i loro figli** – «Quando io andavo "
            "alle elementari, ormai 30 anni fa, mi avviavo a scuola a piedi, da solo, senza tante storie. Oggi abito vicino ad una scuola, ed ogni "
            "mattina è una processione: auto parcheggiate ovunque, motori sempre accesi, genitori apprensivi che non se ne vanno fino a quando il loro "
            "erede non ha varcato la soglia della scuola. … Capisco che un genitore non voglia che suo figlio vada incontro a pericoli, ma non è un "
            "pericolo tirarli su rimbambiti, viziati, iperprotetti?» (antonio)\n\nRifletti sull’argomento esposto dal signor Antonio e scrivi il tuo "
            "commento. Prendendo spunto dall’ambiente in cui vivi e dalla tua esperienza esprimi i pro e i contro dell’atteggiamento dei genitori nei "
            "confronti dei loro figli.", [], "150–180", [
                "## Načrt",
                ("Uvod: povzetek Antonievega stališča.", "Kratko."),
                ("Za: varnost, promet, skrb staršev.", "Prvi del, s primerom iz okolja."),
                ("Proti: pretirana zaščita, razvajenost, manj samostojnosti.", "Drugi del, z lastno izkušnjo."),
                ("Tvoje mnenje in sklep.", "Preštej besede (150–180)."),
            ], 15),
        TEMA("**«Io non sono come loro. Io ho il sé grandioso.»** – Parla di Lorenzo, del suo modo di essere e di vivere i rapporti con le persone "
             "che lo circondano.", [], "250–300", [
                "## Načrt",
                ("Uvod: citat in Lorenzo, štirinajstletnik, ki se ima za drugačnega in boljšega od drugih.", "Navezava na citat."),
                ("Njegov način bivanja: zaprtost, igranje vloge »normalnega« fanta, pretvarjanje pred starši in psihologom.", "Konkretni prizori."),
                ("Odnosi: s sošolci (prezir, osamljenost), s starši (zaščitniška mama), s polsestro Olivio v kleti.", "Konkretni prizori."),
                ("Sprememba: ob Olivii prvič prevzame odgovornost za drugega.", "Lastna presoja."),
                ("Sklep.", "Preštej besede (250–300)."),
             ], 20, delo="Niccolò Ammaniti: «Io e te»"),
    ],
}
