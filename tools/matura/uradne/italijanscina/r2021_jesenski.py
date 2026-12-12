# Italijanščina, jesenski rok 2021 (M212-221-1-1/2/3 osnovna, M212-222-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M212-221-1-4 (s transkripcijama posnetkov); razlage so naše.
LETO, ROK = 2021, "jesenski"
DATUM = "četrtek, 26. avgust 2021"
RIC = {
    "OR": {1: "https://www.ric.si/mma/M212-221-1-1.pdf/2022040407574352/?m=1649051863", 2: "https://www.ric.si/mma/M212-221-1-2.pdf/2022040407574335/?m=1649051863", 3: "https://www.ric.si/mma/M212-221-1-3.pdf/2022040407574341/?m=1649051863"},
    "VR": {1: "https://www.ric.si/mma/M212-222-1-1.pdf/2022040407574392/?m=1649051863", 2: "https://www.ric.si/mma/M212-222-1-2.pdf/2022040414551901/?m=1649076919", 3: "https://www.ric.si/mma/M212-222-1-3.pdf/2022040407574337/?m=1649051863"},
    "ocenjevanje": "https://www.ric.si/mma/M212-221-1-4.pdf/2022040407574307/?m=1649051863",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2022040413205078",
}
TOCKE = {("OR", 1): 55, ("OR", 2): 21, ("OR", 3): 35, ("VR", 1): 54, ("VR", 2): 21, ("VR", 3): 35}

VIRI = {
    "In Basilicata faccio il cantastorie e la guida al dorso di un’asina": ("Adattato da: ilfattoquotidiano.it, 29/11/2019, Elisa Murgese",
        "Portret Biagia Accardija, potujočega pripovedovalca, ki z oslico vodi počasne pohode po Basilicati."),
    "Il progetto Erasmus": ("Adattato da: universita.it, 20/12/2019",
        "Kratka predstavitev programa Erasmus (trajanje, šolnine, priznavanje izpitov, ugodnosti) z grafom o vrsti študija in povprečnem trajanju."),
    "Vestiti, giubbotti e libri appesi in strada per chi ha bisogno": ("Adattato da: ilmilaneseimbruttito.com, 10/1/2020, Mariateresa Falqui",
        "Milanski »zid prijaznosti« za oblačila in knjige. Besede v oklepajih so ob vrzelih."),
    "Bullismo a scuola: tredicenne pestato nel bagno": ("Adattato da: it.blastingnews.com, 18/11/2019",
        "Novica o nasilju nad trinajstletnikom v šoli. Glagoli v oklepajih so ob vrzelih."),
    "Ecco un nuovo mestiere: il «people walker»": ("Adattato da: ilmessaggero.it, 5/12/2019, Anna Guaita",
        "Igralec iz Los Angelesa, ki se je ponudil kot spremljevalec ljudi na sprehodih. Za vsako vrzel so štiri možnosti."),
    "Il Parco del Pitone": ("Adattato da: visitlakeiseo.info, 17/4/2019", "Pustolovski park ob Iseojskem jezeru. V vrzeli sodijo členi in predlogi."),
    "«Megalopoli» Maya scoperta grazie al telerilevamento laser": ("Adattato da: nationalgeographic.it, 26/12/2019, Tom Clynes",
        "Odkritje več kot 60.000 majevskih zgradb v gvatemalski džungli s tehnologijo LiDAR."),
    "Dieci trucchi per fare di smartphone e tablet nostri alleati nell’educazione dei ragazzi": ("Adattato da: d.repubblica.it, 11/3/2019, Jordan Shapiro",
        "Deset kratkih nasvetov staršem o digitalnih medijih in dvanajst povzetkov (dva sta odveč)."),
    "Porti chiusi, porte aperte": ("Adattato da: repubblica.it, 18/9/2019, Vladimiro Polchi",
        "Italijanske družine, ki gostijo begunce. Besede v oklepajih so ob vrzelih."),
    "L’operazione di soccorso e l’affondamento della «carretta del mare»": ("Adattato da: it.blastingnews.com, 24/10/2019",
        "Zgodba enajstletne deklice, edine preživele iz družine ob potopu ladje z migranti. Glagoli v oklepajih so ob vrzelih."),
    "Intervista a Valentino Rossi": ("Extratime, raiplayradio.it, 29/11/2019, Massimiliano Graziani",
        "Radijski portret motociklista Valentina Rossija ob 40. rojstnem dnevu: starost, otroci, starši, slava, sanje."),
    "La storia della pasta": ("Geronimo, rsi.ch, 6/1/2020, Claudio Visentin",
        "Zgodovina testenin od antike do Neaplja v 18. stoletju, z intervjujem z zgodovinarjem Albertom De Bernardijem."),
}

ROSSI = MIS("Intervista a Valentino Rossi", [
    ("Come si è classificato Valentino Rossi nella gara di cui si parla nella registrazione?", "Al terzo posto.", "»Rossi terzo«."),
    ("Che cosa simboleggia il numero 9 sul casco di Valentino Rossi?", "I nove campionati mondiali vinti.", "»per la nona volta campione del mondo«."),
    ("Quanti anni compie Valentino Rossi quando rilascia questa intervista?", "40.", "»il quarantenne signor Rossi«."),
    ("A Valentino l’età pesa parecchio.", "F", "»sono un quarantenne in forma … a 40 anni si sta bene«."),
    ("Il motivo per cui Valentino non ha ancora figli è ___.", "che è difficile conciliare il lavoro con la famiglia",
     "»è difficile conciliare questa vita con la vita di babbo«."),
    ("Valentino apprezza più il ___ della madre che quello del padre.", "carattere", "»il carattere e l’educazione di mia mamma … sarebbe perfetta«."),
    ("Per quel che riguarda l’aspetto fisico gli piacerebbe che i suoi figli ereditassero ___ di sua madre.", "gli occhi (azzurri)", "»E gli occhi azzurri … mi piacerebbe.«"),
    ("Degli anni passati a Valentino manca ___.", "la leggerezza / la privacy", "»Prima c’era più leggerezza«; »mi piace la privacy«."),
    ("Secondo Valentino, qual è l’elemento più prezioso della sua carriera?", "I suoi tifosi.", "»Avere così tanti tifosi … quella è la cosa che rimane di più«."),
    ("Che cosa farebbe se avesse capacità sovrannaturali?", "Rimetterebbe a posto la Terra.", "»Cerco di rimettere a posto il nostro pianeta«."),
], navodilo="Ascoltate attentamente la registrazione e rispondete con risposte brevi, segnate se l’affermazione è vera (V) o falsa (F) oppure completate le frasi.")

OR = {
    1: {
        "A": [
            MIS("In Basilicata faccio il cantastorie e la guida al dorso di un’asina", [
                ("Biagio Accardi accompagna i turisti per i paesini sperduti della Basilicata in compagnia di un’asina.", "V", "Vodi pohode z oslico Cometino."),
                ("Cosa si festeggia il giorno della nascita di Cometina?", "Il giorno della Liberazione.", "25. april, dan osvoboditve."),
                ("la parola perduto significa:", ["sconosciuto.", "rovinato.", "scomparso.", "nascosto."], "C", "Svet, ki ga ni več."),
                ("Cosa fa un cantastorie?", "Racconta fatti e leggende.", "»a piedi, di paese in paese, per raccontare fatti e leggende«."),
                ("Accardi è dell’idea che Viaggiolento celebra la ___.", "lentezza", "»un elogio della lentezza«."),
                ("Quanto pagano le persone per visitare il Parco nazionale del Pollino con Cometina?", "Quanto vogliono.", "»un contributo libero«."),
                ("L’attività di Accardi è nata con lo scopo di ___, ma nello stesso tempo contribuisce anche alla ___.",
                 "far rivivere il cantastorie … promozione del territorio", "Za 2 točki je potreben popoln odgovor."),
                ("Biagio Accardi è nato", ["nell’Italia del nord.", "nell’Italia dell’est.", "nell’Italia dell’ovest.", "nell’Italia del sud."], "A",
                 "Starši so se izselili v okolico Milana; na jug so se vrnili, ko je imel deset let."),
                ("Quali attività svolgeva Accardi prima di diventare un cantastorie?", "Guida turistica, performer, suonatore.", "Potrebna sta vsaj dva podatka."),
                ("Biagio Accardi ha contribuito alla fondazione del ___.", "più piccolo teatro del Mediterraneo", "Gledališče s 15 sedeži v Tortori."),
                ("Quale espressione viene usata per suggerire che dobbiamo rallentare il ritmo della vita?", "Tirare un freno.", "»l’uomo ha bisogno di tirare un freno«."),
                ("Lo spettacolo più recente di Accardi invita a riflettere su questioni ecologiche.", "F",
                 "Govori o paradoksih časa in vrnitvi k ritmom narave, ne o ekoloških vprašanjih."),
                ("Siccome corre e lavora troppo, l’uomo moderno trascura ___.", "sé stesso", "»dedicare un po’ più di tempo a se stessi«."),
                ("Accardi viaggia in treno perché non ha mai voluto imparare a guidare.", "F", "Pred šestimi leti se je odpovedal vozniškemu dovoljenju."),
                ("A Accardi i ritardi dei treni non creano disagi.", "V", "»mi dà solo la possibilità di visitare meglio il luogo«."),
            ], tocke=[1, 1, 1, 1, 1, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1]),
            MIS("Il progetto Erasmus", [
                ("Il progetto Erasmus è riservato agli studenti provenienti dai paesi dell’Unione Europea.", "F", "Tudi pridružene države, Norveška, Islandija, Lihtenštajn."),
                ("La durata massima dello studio all’estero con il progetto Erasmus è di ___.", "12 mesi", "»dai 3 ai 12 mesi«."),
                ("Lo studente Erasmus non paga le tasse universitarie.", "F", "Plačuje jih na domači univerzi."),
                ("Lo studente sceglie le materie da seguire in accordo con",
                 ["i professori della facoltà a cui è iscritto.", "i professori della facoltà ospitante."], "A", "»concordati con i propri docenti«."),
                ("La selezione avviene solo nel caso in cui il numero degli interessati sia più alto dei posti a disposizione.", "V",
                 "»qualora ci siano più domande che posti … si procede … ad una selezione«."),
                ("L’università ospitante offre corsi di lingua gratuiti agli studenti Erasmus.", "F", "Po znižanih cenah (»a prezzi scontati«)."),
                ("A parte l’Unione Europea, chi finanzia la permanenza all’estero degli studenti Erasmus?", "Lo stato ospitante.",
                 "»aiuti economici da parte dello Stato ospitante«."),
                ("Chi rilascia il documento di conferma che lo studente ha studiato all’estero?",
                 "L’Ufficio Relazioni Internazionali dell’università ospitante.", "Upošteva se le popoln odgovor."),
                ("La maggioranza degli studenti Erasmus studia per ottenere ___.", "la laurea di primo ciclo", "Podatek iz grafa."),
                ("Quanto dura mediamente il soggiorno di uno studente Erasmus?", "6 mesi.", "Podatek iz grafa."),
            ]),
        ],
        "B": [
            VRZ("Vestiti, giubbotti e libri appesi in strada per chi ha bisogno", [
                ("muri della (1) ___ (gentile)", "gentilezza", "Samostalnik: prijaznost."),
                ("Il muro (2) ___ (Milano)", "milanese", "Pridevnik, z malo začetnico."),
                ("accogliendo le libere (3) ___ (donare)", "donazioni", "Samostalnik ž. sp. množ."),
                ("oggetti di prima (4) ___ (necessario)", "necessità", "//Di prima necessità// = nujno potreben."),
                ("da tanti (5) ___ (città)", "cittadini", "Meščani."),
            ], vrsta="lessico"),
            GL("Bullismo a scuola: tredicenne pestato nel bagno", [
                ("Il ragazzo, durante la ricreazione, (1) ___ (trovarsi) nel bagno", "si trovava", "Okoliščina → imperfetto."),
                ("Quindi (2) ___ (prendere) a calci la loro vittima", "hanno preso", "Passato prossimo."),
                ("Il giovane, dopo il pestaggio, (3) ___ (rialzarsi)", "si è rialzato", "Povratni glagol."),
                ("senza che i docenti (4) ___ (accorgersi) di niente", "si accorgessero", "//Senza che// + congiuntivo imperfetto."),
                ("il ragazzo (5) ___ (rimanere) in silenzio", "è rimasto", "//Rimanere// z //essere//."),
                ("anche dopo (6) ___ (rientrare) a casa", "essere rientrato", "//Dopo// + preteklik nedoločnika."),
                ("qualcuno (7) ___ (picchiare) il ragazzo solo qualche ora prima", "aveva picchiato", "Pred opažanjem → trapassato."),
                ("finché, (8) ___ (piangere), non ha finalmente raccontato", "piangendo", "Gerundij."),
                ("Il ragazzino (9) ___ (accompagnare) al pronto soccorso", "è stato accompagnato", "Trpnik."),
                ("su come il ragazzo … (10) ___ (potere) domani affrontare il rientro", "potrà / possa", "Prihodnost ali congiuntivo v odvisnem vprašanju."),
                ("come mai gli insegnanti non (11) ___ (rendersi) conto", "si siano resi", "Odvisno vprašanje → congiuntivo passato."),
            ]),
            LMC("Ecco un nuovo mestiere: il «people walker»", [
                ("un’occupazione che _1_ facesse guadagnare qualcosa", ["li", "lo", "gli", "si"], "B", "//Far guadagnare qualcuno// → tožilnik //lo//."),
                ("senza troppa _2_", ["fretta", "fatica", "voglia", "energia"], "B", "//Senza troppa fatica// = brez velikega napora."),
                ("secondo _3_ molti americani non fanno abbastanza esercizio", ["il quale", "quale", "il cui", "quello"], "A", "//Secondo il quale// (//rapporto//)."),
                ("E _4_ all’attore piace molto camminare", ["invece", "siccome", "come", "perché"], "B", "Vzrok na začetku povedi: //siccome//."),
                ("persone sole che hanno voglia di scambiare _5_ chiacchiere", ["tante", "solo", "delle", "quattro"], "D", "Ustaljeno: //fare/scambiare quattro chiacchiere//."),
                ("ha già dovuto _6_ altri cinque dipendenti", ["sospendere", "impiegare", "assumere", "sostituire"], "C", "//Assumere// = zaposliti."),
                ("McCarthy si _7_ pagare sette dollari al miglio", ["deve", "può", "lascia", "fa"], "D", "//Farsi pagare// = zaračunati."),
                ("sparare dei tweet a cui _8_ risponde", ["nessuno", "alcuno", "ognuno", "ciascuno"], "A", "//Nessuno// = nihče."),
            ], navodilo="Tra le soluzioni elencate alla fine del testo rispettivamente per ogni numero, cerchiate quella giusta."),
            VRZ("Il Parco del Pitone", [
                ("un vero e proprio parco avventura (1) ___ due passi dal Lago d’Iseo", "a", "//A due passi da// = čisto blizu."),
                ("incamminandovi per (2) ___ allegra escursione", "un’", "Nedoločni člen ž. sp. pred samoglasnikom."),
                ("all’ombra di (3) ___ albero", "un", "Nedoločni člen m. sp. (brez apostrofa)."),
                ("Una gita (4) ___ questo parco avventura", "in", "//Gita in// + kraj."),
                ("lontano (5) ___ stress", "dallo", "//Lontano da// + //lo stress// = //dallo//."),
            ], vrsta="cleni", navodilo="Completate il testo inserendo in ogni spazio vuoto una sola parola mancante (articolo o preposizione)."),
        ],
    },
    2: {
        "A": [ROSSI],
        "B": [
            MIS("La storia della pasta", [
                ("Il 90% degli italiani mangia molto spesso la pasta.", "V", "»Nove su dieci ne consumano con frequenza«."),
                ("Le statistiche rivelano che ogni italiano mangia ___ kg di pasta all’anno.", "23", "»23 chilogrammi di pasta a testa«."),
                ("Da quando si mangia la pasta in Italia?", "Da sempre. / Dall’antichità.", "»si potrebbe rispondere da sempre, fin dall’antichità«."),
                ("La pasta è fatta con gli stessi ingredienti del pane.", "V", "»un impasto di acqua e farina, principalmente sotto forma di pane«."),
                ("Nel Medioevo … al nord si preferiva la ___, al sud invece si consumava la ___.", "sfoglia / pasta fresca … pasta secca (di grano duro)",
                 "Potrebna sta oba odgovora."),
                ("Nel Medioevo la pasta era l’alimento principale.", "F", "Pojavljala se je »solo di tanto in tanto«."),
                ("Con quale altro cibo si mangiava la pasta nel Medioevo?", "Con la carne e le zuppe.", "Zadošča en odgovor."),
                ("In quale secolo la pasta ottiene una posizione importante nell’alimentazione dei napoletani?", "’700 / 18º", "»nel Settecento a Napoli la svolta«."),
                ("Dove si produceva la pasta in quel periodo?", "Nelle botteghe artigiane.", "»nelle botteghe artigiane dotate di nuovi macchinari«."),
                ("Quali sono le ragioni che hanno portato alla miseria l’Europa del Settecento?", "Le guerre, le malattie, le pestilenze, le evoluzioni economiche.",
                 "Zadoščata dva odgovora."),
                ("Oltre alla pasta su quali cibi si basava l’alimentazione in Europa?", "sulla patata … sul mais / sulla polenta", "Potrebna sta oba odgovora."),
            ]),
        ],
    },
    3: [
        PIS("Commento", "Quest’annuncio, pubblicato in rete da un padre arrabbiato e deluso, è diventato subito virale e molto commentato:\n\n«Cerco lavoro "
            "per mio figlio. Preferibilmente lavoro di fatica anche a 1 euro l’ora, per punizione a seguito di bocciatura. Solo periodo estivo. Il "
            "ragazzo ha 16 anni e mi sono informato, con il consenso dei genitori può lavorare. Contattatemi in privato, grazie.»\n\nE tu, approvi il "
            "gesto di questo padre? Secondo te, perché ha reagito così alla bocciatura del figlio e quale reazione può aspettarsi dal ragazzo? Cosa "
            "consiglieresti a ognuno di loro?", [], "120–150", [
                "## Načrt",
                ("Uvod: oglas in tvoja prva ocena (//approvo / non approvo//).", "Jasno stališče."),
                ("Zakaj je oče tako reagiral: razočaranje, jeza, želja, da sin spozna vrednost dela.", "Drugo vprašanje."),
                ("Kako se lahko odzove sin: sram, upor, ali pa razumevanje.", "Tretje vprašanje; //potrebbe …//"),
                ("Nasvet obema: pogovor, delo kot izkušnja, ne kot ponižanje; učenje čez poletje.", "//Gli consiglierei di …//"),
                ("Sklep.", "Preštej besede (120–150)."),
            ], 15),
        TEMA("Scrivi un tema di 220–250 parole, scegliendo uno dei seguenti titoli:", [
            "**L’amore, in tutte le sue forme, è il sentimento probabilmente più importante nella vita di un uomo o di una donna.** – Tra i vari tipi di "
            "amore, uno dei più celebrati è sicuramente quello giovanile … L’amore adolescenziale è fonte di gioie, ma anche di tanti problemi: "
            "l’inesperienza e l’età sono una continua fonte di insicurezza per molti ragazzi. Rifletti su questo spunto e racconta quello che ti sta a cuore.",
            "**I tatuaggi: sì o no?** – La vera rivoluzione è non tatuarsi … Ma è anche vero che il tatuaggio ha una tradizione millenaria e esiste in tutte "
            "le culture del mondo … Esponi le tue opinioni riguardo al desiderio di colui che sceglie di decorarsi il corpo in questo modo.",
        ], "220–250", [
            "## Načrt (tema 2, tatuaži)",
            ("Uvod: tatuaži danes in v zgodovini.", "Navezava na izhodišče."),
            ("Zakaj se ljudje tetovirajo: spomin, identiteta, estetika, pripadnost.", "Razlogi."),
            ("Pomisleki: trajnost, zaposlitev, zdravje, moda.", "Druga plat."),
            ("Moje mnenje in morebitna osebna izkušnja.", "Jasno stališče."),
            ("Sklep.", "Preštej besede (220–250)."),
        ], 20),
    ],
}

VR = {
    1: {
        "A": [
            MIS("«Megalopoli» Maya scoperta grazie al telerilevamento laser", [
                ("A che cosa si attribuisce la rivoluzionaria scoperta della megalopoli dei Maya in Guatemala?", "All’uso della tecnologia.",
                 "Tehnologija LiDAR."),
                ("In quale parte del Guatemala è stata fatta questa sorprendente scoperta?", ["Nel sud.", "Nell’est.", "Nel nord.", "Nell’ovest."], "C",
                 "»nella giungla del Guatemala settentrionale«."),
                ("Prima di iniziare gli studi, i ricercatori hanno fatto abbattere tutti gli alberi nell’area interessata.", "F",
                 "Rastje so »odstranili« le s posnetkov."),
                ("In quale paese ha sede l’organizzazione che è a capo delle ricerche?", "Nel Guatemala.", "PACUNAM je gvatemalska fundacija."),
                ("A quanti secoli fa risale la massima espansione dei Maya?", "12.", "»circa 1.200 anni fa«."),
                ("Questa scoperta ha rivelato che le città stato dei Maya erano più ___ di quanto si pensasse fino ad ora.", "grandi / popolate",
                 "Ne majhne, redko poseljene mestne države."),
                ("Quali metodi venivano usati dai Maya per produrre abbastanza frutta e verdura per l’intera popolazione?",
                 "Sistemi di irrigazione … coltivazioni a terrazze", "Potrebna sta oba odgovora."),
                ("A quale invenzione innovativa è paragonabile la tecnologia LiDAR?", "Al telescopio spaziale Hubble.", "»così come il telescopio spaziale Hubble«."),
                ("la parola stima significa:", ["voto.", "calcolo.", "considerazione.", "ammirazione."], "B", "Ocena števila = izračun."),
                ("Secondo i ricercatori i Maya erano molto più numerosi …, dato che questa civiltà costruiva le proprie case anche ___.", "nelle zone paludose",
                 "»nelle zone paludose che molti … ritenevano fossero inabitabili«."),
                ("Come hanno risolto il problema dello spostamento durante i periodi piovosi?", "Costruivano strade sopraelevate.",
                 "»vie … sopraelevate per consentire i collegamenti anche durante la stagione delle piogge«."),
                ("Quali sistemi di difesa avevano i Maya?", "Mura, fortificazioni e terrazze.", "Potrebna sta vsaj dva odgovora."),
                ("Chi ha perlustrato la zona di ricerca prima degli studiosi di PACUNAM Foundation?", "I «tombaroli». / I cacciatori di reperti.",
                 "»nuovi per noi, ma non per i cacciatori di reperti storici«."),
                ("Quanto tempo durerà il progetto «PACUNAM LiDAR Initiative»?", "3 anni.", "»un progetto triennale«."),
                ("la parola insediamento significa:", ["base militare.", "terrazza.", "complesso di abitazioni.", "terreno agricolo."], "C", "Naselje."),
                ("I precedenti studi archeologici su questo territorio sono durati circa 10 anni.", "F", "»per decenni«."),
            ]),
            AB("Dieci trucchi per fare di smartphone e tablet nostri alleati nell’educazione dei ragazzi", {
                "A": "Mostrate ai figli esempi di vite distrutte a causa di comportamenti incoscienti e irresponsabili.",
                "B": "Scegliete contenuti digitali da condividere e da discutere con i vostri figli.",
                "C": "Controllate di tanto in tanto gli apparecchi digitali dei vostri figli.",
                "D": "Permettete ai vostri figli di entrare in contatto con i social network sin da piccoli, se loro lo desiderano.",
                "E": "Non date la colpa alla tecnologia.",
                "F": "Comunicate con i vostri figli online, per dare loro un modello di comportamento nel mondo virtuale.",
                "G": "Rispettate la scelta dei vostri figli quando hanno bisogno di riservatezza.",
                "H": "Di tanto in tanto sedetevi davanti allo schermo con i vostri figli.",
                "I": "Fate vedere ai vostri figli solo contenuti che voi stessi conoscete.",
                "J": "Insegnate ai vostri figli a distinguere tra modalità attiva e passiva nell’uso dei media digitali.",
                "K": "Evitate l’approccio «abbuffarsi e poi disintossicarsi digitalmente».",
                "L": "Non abbiate paura di protestare e chiedere chiarimenti.",
            }, [
                ("1. Impariamo le buone maniere … interagendo con genitori e insegnanti online.", "F", "Otroci se vedenja na spletu učijo od odraslih."),
                ("2. … la maggior parte delle persone consente ai propri figli di accedere ai social solo quando sono adolescenti …", "D",
                 "V puberteti se upirajo, zato je bolje začeti prej."),
                ("3. Create un gruppo di famiglia e … postatelo e parlatene con i vostri figli.", "B", "Deljenje in pogovor o vsebinah."),
                ("4. … regolare e moderare è molto più efficace della mentalità a interruttore.", "K", "Ne vse ali nič."),
                ("5. … Insegnate ai vostri figli che online la privatezza è sempre a rischio.", "A",
                 "Opozarjanje na nevarnosti; po ključu RIC povzetek A."),
                ("6. … Trovate del tempo per guardare questi video insieme a loro.", "H", "Skupno gledanje."),
                ("7. … quella non è e non deve essere la loro vita privata.", "C", "Občasno preverjanje naprav."),
                ("8. Chiedete spesso ai bambini se stanno creando o solo consumando …", "J", "Aktivna proti pasivni rabi."),
                ("9. I genitori odiano lamentarsi … dobbiamo rimproverare i nostri figli …", "L", "Ne bojte se oporekati."),
                ("10. … i videogiochi sono solo un sintomo, non la causa.", "E", "Krivda ni v tehnologiji."),
            ], navodilo="Leggete attentamente i dieci mini testi (1–10) e le dodici sintesi (A–L). Abbinate i mini testi alle loro sintesi. Ci sono più sintesi che testi."),
        ],
        "B": [
            VRZ("Porti chiusi, porte aperte", [
                ("Sono (1) ___ (cento) le famiglie", "centinaia", "Stotine."),
                ("La loro è una piccola (2) ___ (testimoniare)", "testimonianza", "Pričevanje."),
                ("hanno offerto la propria (3) ___ (disponibile)", "disponibilità", "Pripravljenost."),
                ("complici di (4) ___ (scegliere) politiche", "scelte", "Samostalnik ž. sp. množ."),
                ("e la (5) ___ (solidario) per noi resta un fondamento", "solidarietà", "Solidarnost."),
                ("la città più (6) ___ (ospitare) è Roma", "ospitale", "Gostoljuben."),
            ], vrsta="lessico"),
            GL("L’operazione di soccorso e l’affondamento della «carretta del mare»", [
                ("Una bambina di 11 anni (1) ___ (provenire) da un villaggio del Gambia", "proveniente", "Sedanji deležnik."),
                ("il barcone … che (2) ___ (trasportare) lei e la sua famiglia", "trasportava", "Imperfetto."),
                ("I suoi familiari … (3) ___ (morire) tutti", "sono morti", "Passato prossimo z //essere//."),
                ("Lei (4) ___ (essere) l’unica a salvarsi", "è stata", "Passato prossimo."),
                ("e anzi (5) ___ (dovere) la vita alla sorella", "deve", "Dolguje (še danes)."),
                ("che l’(6) ___ (tenere) a galla", "ha tenuta", "Zaimek //l’// (= //la//) → //tenuta//."),
                ("Il barcone in questione (7) ___ (raggiungere) dalla nave Orione", "è stato raggiunto", "Trpnik."),
                ("a bordo dell’imbarcazione (8) ___ (esserci) almeno 400 migranti", "c’erano", "Imperfetto, množina."),
                ("in modo che (9) ___ (potere) stare in un posto più in alto", "potessero", "//In modo che// + congiuntivo imperfetto."),
                ("hanno cercato aria (10) ___ (raggiungere) l’uscita", "raggiungendo", "Gerundij."),
                ("Perciò il mezzo (11) ___ (sbilanciarsi)", "si è sbilanciato", "Povratni glagol."),
            ]),
            TR(None, [
                ("Vuoi dei pasticcini al cioccolato? Serviti pure. ⇒ Professoressa, ___", "vuole dei pasticcini al cioccolato? Si serva pure.",
                 "Vikanje: 3. oseba in velelnik //si serva//."),
                ("Potresti prenotare il ristorante per stasera? Te ne sarei davvero riconoscente. ⇒ Signora Ferracuti, ___",
                 "potrebbe prenotare il ristorante per stasera? Gliene sarei davvero riconoscente.", "//Te ne// → //Gliene//."),
                ("Ti avevo chiamato per comunicarti la notizia della nascita della piccola Francesca. ⇒ Signor De Stefano, ___",
                 "L’avevo chiamata per comunicarle la notizia della nascita della piccola Francesca.",
                 "V vikanju je zaimek ženskega spola (//La//) tudi za moškega: //l’avevo chiamata//, //comunicarle//."),
            ], navodilo="Trasformate le seguenti frasi in forma formale.", tocke=[2, 2, 3], poglavja=["zaimki_it", "congiuntivo_it"]),
            VRZ(None, [
                ("Ti do volentieri la mia auto ___ (1) tu me la tenga bene.", "a patto che / purché / a condizione che", "Pogoj + congiuntivo."),
                ("___ (2) si sia sforzata di spiegarmi la situazione, non riuscivo a capire niente", "Benché / Sebbene / Nonostante / Malgrado", "Dopustnost + congiuntivo."),
                ("Ha fatto sempre il comodo suo ___ (3) guardare in faccia a nessuno.", "senza", "//Senza// + nedoločnik."),
                ("Ieri pomeriggio sono uscito a fare jogging ___ (4) il caldo infernale.", "nonostante", "//Nonostante// kot predlog + samostalnik."),
            ], vrsta="besede", navodilo="Completate con le congiunzioni adatte al contesto.", poglavja=["congiuntivo_it", "besedisce_it"]),
        ],
    },
    2: {
        "A": [ROSSI],
        "B": [
            MIS("La storia della pasta", [
                ("Che gli italiani siano dei mangiaspaghetti non è altro che uno stereotipo.", "F", "»Lo stereotipo del resto rispecchia la realtà«."),
                ("L’Italia è lo stato che ___, ___ e ___ la più grande quantità di pasta al mondo.", "produce, esporta, consuma",
                 "Potrebni so vsi trije; vrstni red ni pomemben."),
                ("Nell’antichità l’alimentazione delle popolazioni mediterranee era basata su ___.", "un impasto di acqua e farina", "»un impasto di acqua e farina«."),
                ("Quale tipo di pasta si usa per fare gli spaghetti?", "La pasta secca di grano duro.", "Na jugu: suhe testenine iz trde pšenice."),
                ("Nel Medioevo la pasta era considerata il cibo dei poveri.", "F", "Pojavljala se je občasno v ljudski in plemiški prehrani."),
                ("La pasta comincia a sostituire altre pietanze a partire dal 17º secolo.", "F", "V 18. stoletju (Settecento)."),
                ("Oltre ad essere nutriente, la pasta è un prodotto a buon ___ e a lunga ___.", "prezzo … conservazione", "»economica e si conserva a lungo«. Potrebna sta oba."),
                ("Nel Medioevo la pasta si produceva solo in casa.", "V", "Šele v 18. stoletju »sempre più spesso al di fuori del nucleo familiare«."),
                ("Quali fenomeni del Settecento hanno spinto molte persone in miseria?", "Le evoluzioni economiche, la pestilenza, le malattie e le guerre.",
                 "Zadoščata dva podatka."),
                ("Per risolvere il problema della fame in Europa il cibo doveva essere ___ e ___.", "nutriente … facilmente reperibile", "Potrebna sta oba."),
                ("Perché tra i cibi maggiormente presenti in Europa del Settecento, la pasta era la scelta migliore?",
                 "Perché contiene glutine. / Perché contiene una proteina altamente nutriente.", "»si può vivere solo di pasta«."),
            ], navodilo="Nella registrazione sentirete alcune curiosità sulla storia della pasta. Segnate se l’affermazione è vera (V) o falsa (F), "
               "completate le frasi oppure rispondete con risposte brevi."),
        ],
    },
    3: [
        PIS("Post", "Scrollando le pagine di Facebook, abbiamo trovato questo messaggio:\n\n«Il regalo più grande che puoi dare a qualcuno è il tuo tempo. "
            "Perché quando dai il tuo tempo, dai una porzione della tua vita che non tornerà mai più.»\n\nScrivi un post di risposta a questo messaggio "
            "includendo:", [
                "una tua interpretazione del significato del messaggio,",
                "esempi concreti di esperienze che hai vissuto nella tua vita riguardo a questa tematica,",
                "gli effetti che queste esperienze hanno provocato in te,",
                "un consiglio da dare agli altri riguardo al tema.",
            ], "150–180", [
                "## Načrt",
                ("Uvod: tvoje razumevanje sporočila (čas je neponovljiv).", "Prva alineja."),
                ("Izkušnja: čas z dedkom, prostovoljstvo, prijatelj v stiski (passato prossimo / imperfetto).", "Konkretno."),
                ("Učinek: kaj si spoznal, kako si se počutil.", "Tretja alineja."),
                ("Nasvet bralcem: velelnik ali //vi consiglio di …//", "Zadnja alineja."),
                ("Neformalen sklep, primeren za objavo.", "Preštej besede (150–180)."),
            ], 15),
        TEMA("Scrivi un tema scegliendo uno dei seguenti titoli:\n\nNota: Non scrivere sul libro e sull’autore in generale. I tuoi commenti e "
             "le tue considerazioni si devono riferire al tema proposto.", [
            "**I “gemelli”: un legame tra amore e dolore** – Quello tra Bea e Alfredo non è un legame facile, anzi, è un rapporto tormentato, fatto di "
            "continui litigi e sfuriate, ma allo stesso tempo loro sono “i gemelli”, non possono stare l’una senza l’altro. Parla dell’intenso rapporto "
            "fra i due protagonisti, illustrandolo con esempi concreti tratti dal libro.",
            "**“La città ci guarda dal basso e pensa che qui dentro non riesca a crescere niente.”** – Esponi i diversi problemi che affliggono gli "
            "abitanti della Fortezza e spiega in che modo questi li affrontano.",
        ], "250–300", [
            "## Načrt (tema 1, »dvojčka«)",
            ("Uvod: zakaj ju v Trdnjavi kličejo »dvojčka«.", "Navezava na naslov."),
            ("Ljubezen: otroštvo, zaščita, nerazdružljivost.", "Konkretni prizori."),
            ("Bolečina: prepiri, Alfredova odvisnost in nasilje, odhodi.", "Konkretni prizori."),
            ("Zakaj ne moreta drug brez drugega in kako se konča.", "Razmislek."),
            ("Sklep.", "Preštej besede (250–300)."),
        ], 20, delo="Valentina D’Urbano: «Il rumore dei tuoi passi»"),
    ],
}
