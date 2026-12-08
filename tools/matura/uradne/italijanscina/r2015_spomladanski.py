# Italijanščina, spomladanski rok 2015 (M151-221-1-1/2/3 osnovna, M151-222-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M151-221-1-4 (s transkripcijama posnetkov); razlage so naše.
LETO, ROK = 2015, "spomladanski"
DATUM = "sobota, 13. junij 2015"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m151-221-1-1/2015101412553226/?m=1444820132", 2: "https://www.ric.si/mma/m151-221-1-2/2015101412443920/?m=1444819479", 3: "https://www.ric.si/mma/m151-221-1-3/2015101412553452/?m=1444820134"},
    "VR": {1: "https://www.ric.si/mma/m151-222-1-1/2015101412553641/?m=1444820136", 2: "https://www.ric.si/mma/m151-222-1-2/2015101412553775/?m=1444820137", 3: "https://www.ric.si/mma/m151-222-1-3/2015101412553867/?m=1444820138"},
    "ocenjevanje": "https://www.ric.si/mma/m151-221-1-4/2015101412553562/?m=1444820135",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2015101508591101",
}
TOCKE = {("OR", 1): 57, ("OR", 2): 25, ("OR", 3): 35, ("VR", 1): 56, ("VR", 2): 25, ("VR", 3): 35}

VIRI = {
    "L’apicoltura va in città": ("Adattato da: ilcambiamento.it, 30/11/2013",
        "Čebelarjenje na strehah in balkonih Pariza, Londona in New Yorka ter italijanska »mesta medu«."),
    "MilanoCard e Firenze Card": ("Adattato da: milanocard.it; firenzeturismo.it, 5/3/2014",
        "Dve turistični kartici: milanska (prevoz, popusti, 24 ali 48 ur) in florentinska (60 muzejev, 72 ur, 72 evrov)."),
    "Il fegato alla veneziana": ("Adattato da: ricette.giallozafferano.it, 15/3/2014", "Izvor in recept za jetra po beneško s čebulo."),
    "Pasta per pizza? No, grazie!": ("Adattato da: epeira.it, 15/3/2014",
        "V Dublinu je iz smetnjaka vzhajalo testo za pico. V vrzeli sodijo besede iz iste besedne družine kot besede v oklepajih."),
    "La bimba che rifiuta il bacio del principe William": ("Adattato da: video.repubblica.it, 4/4/2014",
        "Štiriletna Shona v Glasgowu princu Williamu podari rožo, poljubiti pa se ne pusti. Glagoli v oklepajih so ob vrzelih."),
    "Pesce «tsunami» giapponese trovato vivo negli Usa": ("Adattato da: video.repubblica.it, 7/4/2013",
        "Japonska riba je v razbitem čolnu po cunamiju preplula Pacifik. V vrzeli sodijo členi in predlogi."),
    "Gratta 5 euro, ne vince mezzo milione": ("Adattato da: corrieredelveneto.corriere.it, 3/4/2013",
        "Neznani igralec je v baru v Trevisu s srečko za 5 evrov zadel pol milijona. Za vsako vrzel so štiri možnosti."),
    "Citofonare Cuccarini: intervista con Stefano Nones Orfei e Brigitta Boccoli": ("Citofonare Cuccarini, radio1.rai.it, 22/4/2014",
        "Krotilec Stefano Nones Orfei in igralka Brigitta Boccoli o tem, kako sta se spoznala, o cirkusu, živalih in muzikalu."),
    "Dica 33: l’arancia": ("podcast.it, 15/2/2014", "Zdravnik Alessandro Maria Vinci o izvoru, sortah, izbiri in koristih pomaranč."),
    "La lingua segreta delle donne": ("Adattato da: espresso.repubblica.it, 21/3/2013",
        "Nu Shu, skrivna pisava kmečkih žensk iz kitajske pokrajine Hunan, ki je danes postala moda."),
    "Istruzioni per l’uso di un prodotto per l’anestesia locale": ("Adattato da: emlacream.com, 15/4/2014",
        "Šest slik prikazuje uporabo kreme in obliža za lokalno anestezijo; ustrezna navodila (A–G) so pomešana, eno je odveč. Slike so v uradni poli."),
    "Perugia Card, MilanoCard e Firenze Card": ("Adattato da: perugiacittamuseo.it; milanocard.it; firenzeturismo.it, 5/3/2014",
        "Tri vrste kartice Perugia Card ter milanska in florentinska turistična kartica."),
    "Gran Bretagna, giornalista muore di freddo: si fingeva clochard per un servizio": ("Adattato da: repubblica.it, 7/4/2013",
        "Mladi novinar Lee Halpin je umrl, ko je teden dni živel z brezdomci v Newcastlu. V vsako vrzel sodi ena beseda."),
    "Roberto Bolle. «La mia vita da ballerino nata in famiglia»": ("Adattato da: repubblica.it, 20/2/2014",
        "Prvi baletnik Roberto Bolle o podpori staršev. Glagoli v oklepajih so ob vrzelih."),
    "La British Library «dona» al mondo un milione di immagini": ("Adattato da: repubblica.it, 18/12/2013",
        "Britanska knjižnica je na splet brez avtorskih omejitev objavila milijon slik. V vrzeli sodijo zaimki in predlogi."),
}

ARANCIA = MIS("Dica 33: l’arancia", [
    ("Il paese d’origine dell’arancia è ___.", "la Cina", "»Originaria della Cina«."),
    ("… anche se alcuni pensano che sia stato portato in Europa nel ___ secolo.", "16°", "Portugalski mornarji v 16. stoletju."),
    ("In Sicilia la chiamano ___.", "melarancia", "»Coltivata in Sicilia è chiamata melarancia«."),
    ("Il tarocco, il moro, il sanguinello sono ___.", "varietà di arance", "»tante varietà«."),
    ("Le arance si classificano in ___ e ___.", "amare … dolci", "»tra arance amare e arance dolci«."),
    ("Le arance si raccolgono da ___ a ___.", "novembre … maggio (giugno)", "Od navelin novembra do valencie maja ali junija."),
    ("Scegliamo le arance con la buccia sottile se le vogliamo ___.", "spremere", "Za sok."),
    ("Scegliamo le arance con la buccia spessa se le vogliamo ___.", "mangiare", "Za uživanje sadeža."),
    ("La pellicola bianca di solito non si mangia perché è ___.", "amara / sgradita", "»spesso ha un sapore amaro«."),
    ("La buccia di arancia si può mangiare candita oppure come ___.", "condimento", "»la si può mangiare come condimento«."),
    ("Le arance non contengono ___ zuccheri.", "molti", "»una scarsissima quantità di zuccheri«."),
    ("Per stare bene nella stagione fredda bisogna bere ogni giorno ___.", "una spremuta di arancia", "»ogni giorno una buona spremuta d’arancia«."),
], navodilo="Nella registrazione il dottor Alessandro Maria Vinci ci spiega i benefici che hanno le arance sulla nostra salute. Completate le frasi.")

OR = {
    1: {
        "A": [
            MIS("L’apicoltura va in città", [
                ("Quali caratteristiche dell’ambiente cittadino sono sfavorevoli all’allevamento delle api?", "L’inquinamento. … Il paesaggio urbano.",
                 "»Nonostante l’inquinamento e nonostante il paesaggio urbano«. Za točko sta potrebna oba."),
                ("In campagna le api hanno migliori possibilità di sopravvivenza.", "F", "Na podeželju jih pogine 30 %, v mestu 5 %."),
                ("Nelle città la varietà dei fiori è più grande rispetto alla campagna.", "V", "Na podeželju so monokulture."),
                ("Il miele prodotto in città è di qualità inferiore.", "F", "»un miele pregiato«."),
                ("Grand Palais è il nome di ___ e ___.", "un padiglione espositivo (palazzo) … un miele", "Med nosi ime palače."),
                ("Il numero degli alveari a Parigi è raddoppiato dagli inizi dell’iniziativa.", "V", "K dvema so dodali še dva."),
                ("Perché il codice sanitario vietava fino a poco tempo fa l’allevamento delle api a New York?", "Le api erano considerate pericolose (velenose).",
                 "Uvrščene so bile med hijene in kobre."),
                ("Quali attività svolge la NYC Beekeepers Association?", "Vende il miele. … Organizza laboratori.", "Za točko sta potrebna oba."),
                ("Le api sono state messe in mostra in alcune città italiane.", "F", "Čebele so le med rojenjem obiskale trge."),
                ("Durante la sciamatura la famiglia delle api si divide a metà.", "V", "»metà delle api lascia la vecchia casa«."),
                ("Le api nelle città mantengono la varietà delle piante.", "V", "»contribuiscono a difendere la biodiversità«."),
            ], navodilo="Rispondete con risposte brevi, segnate se l’affermazione è vera (V) o falsa (F) oppure completate le frasi."),
            AB("MilanoCard e Firenze Card", {"MilanoCard": "MilanoCard", "Firenze Card": "Firenze Card"}, [
                ("La Card conviene a chi vuole servirsi di diversi mezzi di trasporto pubblico.", "MilanoCard", "Metro, tramvaj, avtobus; v Firencah le avtobus."),
                ("La Card è ideale per coloro che vogliono approfittare dell’ingresso gratuito a tutti i musei della città.", "Firenze Card", "60 muzejev."),
                ("La Card può essere utilizzata solo in città.", "Firenze Card", "Milanska ponuja storitve po vsej Lombardiji."),
                ("La Card conviene ai genitori con figli sotto i 18 anni.", "Firenze Card", "Imetnik lahko vključi mladoletne."),
                ("La Card deve essere personalizzata.", "Firenze Card", "»con nome e cognome dell’utente«."),
                ("Con l’acquisto online si riceve in regalo la piantina.", "MilanoCard", "»MAPPA di Milano GRATUITA«."),
                ("La Card si consiglia a chi non vuole rinunciare alla comodità della macchina.", "MilanoCard", "Najem avtomobila po ugodnih cenah."),
                ("La Card è ideale per chi desidera visitare la città in bici.", "MilanoCard", "Popusti za najem športne opreme."),
                ("La Card offre prezzi ridotti a chi desidera inviare le proprie valigie a casa.", "MilanoCard", "»servizio spedizione bagagli«."),
                ("Dopo la scadenza, la validità della Card non può essere prolungata.", "Firenze Card", "»non è rinnovabile«."),
                ("Il proprietario della Card può alloggiare a un prezzo ridotto.", "MilanoCard", "Popusti za hotele."),
                ("Durante i giorni festivi con la Card non è possibile entrare gratuitamente nei musei.", "MilanoCard",
                 "Brezplačni muzeji le med delovnim tednom."),
            ], navodilo="Completate la tabella inserendo una crocetta negli spazi opportuni facendo riferimento ai testi."),
            MIS("Il fegato alla veneziana", [
                ("Il fegato alla veneziana è un piatto preparato con due ingredienti base.", "V", "Jetra in čebula."),
                ("I fichi venivano usati dai Romani per decorare il piatto.", "F", "Za prekrivanje močnega vonja."),
                ("La preparazione di questo piatto prevede più tipi di grasso.", "V", "Olje in maslo."),
                ("Il piatto si condisce all’inizio della cottura.", "F", "Sol in poper šele v zadnji minuti."),
                ("Per raggiungere il sapore ideale bisogna cogliere l’esatto punto di cottura del fegato.", "V", "Preveč kuhana so trda, premalo sladkobna."),
                ("Si consiglia di mangiare il piatto senza contorno per gustare il suo ottimo sapore.", "F", "Postrežemo s polento."),
            ], navodilo="Segnate se l’affermazione è vera (V) o falsa (F)."),
        ],
        "B": [
            VRZ("Pasta per pizza? No, grazie!", [
                ("per le strade della capitale (1) ___ (Irlanda)", "irlandese", "Pridevnik."),
                ("una pizzeria … presente nelle (2) ___ (vicino)", "vicinanze", "//Nelle vicinanze// = v bližini."),
                ("un (3) ___ (pizza) del locale", "pizzaiolo", "Pek pic."),
                ("forse a (4) ___ (veloce) maggiore del solito", "velocità", "Samostalnik."),
                ("La catena Papa John’s ha (5) ___ (immediato) risposto", "immediatamente", "Prislov na //-mente//."),
            ], vrsta="lessico", navodilo="Completate il testo con le parole che hanno la stessa base lessicale delle parole tra parentesi."),
            GL("La bimba che rifiuta il bacio del principe William", [
                ("una bambina, dopo (1) ___ (aspettare) insieme alla mamma per ore", "aver aspettato", "//Dopo// + nedoločnik preteklika."),
                ("il video con questa scena esilarante (2) ___ (fare) subito il giro di internet", "ha fatto", "Passato prossimo."),
                ("L’erede al trono e sua moglie Kate (3) ___ (trovarsi) in una visita di due giorni", "si trovavano", "Imperfetto: okoliščine."),
                ("i duchi di Cambridge … (4) ___ (avvicinarsi) alla gente", "si sono avvicinati", "Passato prossimo, m. sp. množ."),
                ("In prima fila (5) ___ (esserci) Karen Ritchie", "c’era", "Imperfetto: opis."),
                ("La piccola (6) ___ (regalare) un fiore al principe", "ha regalato", "Passato prossimo."),
                ("quando ha capito che poi lui l’(7) ___ (baciare)", "avrebbe baciata", "Prihodnost v preteklosti; pred //avere// z //la// se deležnik ujema."),
                ("William ha accolto bene il «gran rifiuto», (8) ___ (sorridere)", "sorridendo", "Gerundij."),
                ("«(9) ___ (Essere) per la prossima volta!»", "Sarà", "Prihodnjik."),
            ], navodilo="Completate il testo con le forme opportune dei verbi tra parentesi."),
            VRZ("Pesce «tsunami» giapponese trovato vivo negli Usa", [
                ("È stato trovato vivo (1) ___ interno di una imbarcazione", "all’", "//All’interno di//."),
                ("arenata (2) ___ 11 marzo 2013", "l’", "Datum: //l’11 marzo//."),
                ("sulle coste (3) ___ stato di Washington", "dello", "//Di// + //lo// pred //st-//."),
                ("Si tratta (4) ___ un pesce", "di", "//Trattarsi di//."),
                ("da (5) ___ ufficiale del Washington Department", "un", "Nedoločni člen m. sp."),
            ], vrsta="cleni", navodilo="Completate il testo inserendo in ogni spazio vuoto una sola parola mancante (articolo o preposizione)."),
            LMC("Gratta 5 euro, ne vince mezzo milione", [
                ("l’attestato che certifica che _1_ in quel bar è stato venduto", ["davvero", "proprio", "soprattutto", "sempre"], "B", "//Proprio// = ravno tam."),
                ("il biglietto _2_", ["vinto", "vittorioso", "vincente", "convinto"], "C", "//Biglietto vincente// = dobitna srečka."),
                ("una «botta» da 500 _3_ euro", ["mila", "mille", "migliaia", "miglia"], "A", "//500 mila// (pol milijona)."),
                ("acquistato … nelle _4_ settimane", ["altre", "prossime", "scorse", "trascorse"], "C", "//Nelle scorse settimane// = pretekle tedne."),
                ("e che i soldi non finiscano nelle tasche _5_ ne ha già tanti", ["di cui", "di quello", "di colui", "di chi"], "D", "//Di chi// = tistega, ki."),
                ("mezzo milione di euro è sicuramente in _6_ di risolvere", ["possibilità", "modo", "atto", "grado"], "D", "//Essere in grado di// = biti sposoben."),
                ("oppure di un automobilista di _7_", ["passaggio", "turno", "casa", "servizio"], "A", "//Di passaggio// = mimoidoč."),
                ("quei soldi non _8_ ha visti neanche", ["ne", "li", "gli", "ci"], "B", "Tožilnik množ. //li// (soldi); ujemanje //visti//."),
                ("che aiuti chi ha _9_", ["voglia", "intenzione", "bisogno", "possibilità"], "C", "//Chi ha bisogno// = kdor potrebuje."),
            ], navodilo="Tra le soluzioni elencate alla fine del testo rispettivamente per ogni numero, cerchiate quella giusta."),
        ],
    },
    2: {
        "A": [
            MIS("Citofonare Cuccarini: intervista con Stefano Nones Orfei e Brigitta Boccoli", [
                ("Stefano ha due cognomi da quando è nato.", "F", "Drugi priimek je dobil leta 1986."),
                ("Stefano ha imparato dai genitori che il lavoro si fa con ___.", "passione / il cuore", "»farlo con il cuore … per passione«."),
                ("Stefano e Brigitta si sono conosciuti in una trasmissione di reality-show.", "V", "»al reality sul circo«."),
                ("Brigitta ha amato il circo fin da piccola.", "F", "Mislila je, da je cirkus žalosten."),
                ("Prima di entrare nel circo Brigitta ha lavorato ___ e ___.", "in televisione … a teatro", "»hai fatto teatro, hai fatto televisione«."),
                ("Brigitta ha introdotto nel circo la recitazione.", "V", "Povezava cirkusa in muzikala."),
                ("Brigitta ha voluto sostituire alcuni numeri della vecchia tradizione circense.", "F", "»i numeri … non vanno toccati«."),
                ("All’inizio Brigitta aveva paura delle tigri.", "F", "Sama je vadila s tigri, ker ni poznala nevarnosti."),
                ("Stefano ha imparato l’arte del mestiere dai suoi parenti.", "V", "Od očeta in strica."),
                ("Nelle prime esibizioni autonome, Stefano ha lavorato soltanto con i cavalli.", "V", "»prima con i cavalli«."),
                ("Secondo Brigitta il circo può funzionare bene anche senza gli animali.", "F", "»il circo senza gli animali non è il circo«."),
                ("In che modo Stefano dimostra il suo affetto per gli animali del circo?", "Va a controllarli di notte.", "Ponoči preverja ogrevanje pri slonu."),
                ("A parte l’odore di antico cos’altro rende ancora affascinante il circo?", "I clown … gli animali", "Za točko sta potrebna oba."),
            ], navodilo="Nella registrazione sentirete l’intervista con una coppia circense unita nell’amore e nel lavoro. Segnate se l’affermazione è vera (V) "
                        "o falsa (F), completate le frasi oppure rispondete con risposte brevi."),
        ],
        "B": [ARANCIA],
    },
    3: [
        PIS("Articolo di cronaca", "Ecco il titolo di un articolo di cronaca pubblicato sul Corriere della sera.\n\n**Palmera, Brasile: scoppia incendio "
            "nella casa dei vicini. Vestito da uomo ragno salva neonata: l’eroe ha 5 anni.** Gioca in casa travestito da eroe preferito: sente gli urli "
            "e corre in soccorso. Vigili del fuoco meravigliati dal coraggio del salvatore.\n\nBasandoti sulle informazioni del titolo scrivi un "
            "articolo, inventando la storia con un lieto fine. Aggiungi alcuni dettagli per rendere più interessante il tuo racconto.", [], "120–150", [
                "## Načrt",
                ("Naslov in uvod: kdo, kje, kdaj.", "Novinarski slog, tretja oseba."),
                ("Potek: deček se igra kot Spiderman, sliši krike, steče k sosedom.", "Passato prossimo in imperfetto."),
                ("Reševanje dojenčice in prihod gasilcev.", "Dodaj podrobnosti."),
                ("Srečen konec in izjava gasilcev ali staršev.", "Preštej besede (120–150)."),
            ], 15),
        TEMA("Scrivi un tema di 220–250 parole, scegliendo uno dei seguenti titoli:", [
            "**Da grande voglio fare…** Rifletti sull’importanza che il lavoro assume nella vita di una persona. Parla del lavoro che ti piacerebbe fare "
            "in futuro e dei criteri secondo i quali lo sceglieresti.",
            "**C’erano una volta dei ragazzi che amavano incontrarsi per giocare, parlare e divertirsi in compagnia. E poi è arrivato lo smartphone…** "
            "Rifletti su come lo smartphone influisce sulle abitudini e sugli stili di vita dei giovani.",
        ], "220–250", [
            "## Načrt (tema 1, poklic)",
            ("Uvod: pomen dela v življenju (zaslužek, samouresničitev, odnosi).", "Prvi del naloge."),
            ("Poklic, ki ga želiš opravljati, in zakaj.", "Drugi del naloge."),
            ("Merila izbire: veselje, plača, varnost, čas za družino.", "Tretji del; pogojnik (//sceglierei//)."),
            ("Sklep.", "Preštej besede (220–250)."),
        ], 20),
    ],
}

VR = {
    1: {
        "A": [
            MIS("La lingua segreta delle donne", [
                ("La lingua segreta, il Nu Shu", ["veniva usata dall’alta società cinese.", "conteneva 2000 parole cinesi.", "veniva ricamata sulla stoffa.",
                 "serviva alla società confuciana."], "C", "Vezle so jo v robčke. 2000 znakov je zlogov, ne besed."),
                ("Nel 1600 le donne dello Hunan", ["condividevano tutte le attività lavorative con gli uomini.",
                 "contribuivano con il ricamo e il cucito all’economia domestica.", "erano molto passive a causa della loro posizione sociale.",
                 "compensavano la mancanza dell’istruzione con un proprio linguaggio."], "D", "Niso smele v šolo, zato so ustvarile pisavo."),
                ("Il villaggio Pumei", ["è il luogo dove oggi si impara il Nu Shu.", "è famoso per i canti degli abitanti.", "ospita un nuovo museo dedicato al Nu Shu.",
                 "attrae moltissimi turisti per le sue bellezze naturali."], "A", "Medkulturni center. Muzej je obnovljen, ne nov."),
                ("C’è chi oggi impara il Nu Shu con l’intento di guadagnarci.", "V", "»per vendere i loro manoscritti e far soldi«."),
                ("Per sensibilizzare il vasto pubblico sul Nu Shu si è provveduto a", ["classificarlo nel patrimonio mondiale dell’umanità.",
                 "realizzare un filmato che contiene testimonianze dei canti.", "condurre uno studio nei villaggi dello Hunan.",
                 "trasformare in meta turistica il villaggio Pumei."], "B", "Dokumentarec Yue Qing Yang iz leta 1999."),
                ("Quale espressione viene usata nel testo per descrivere un’area sottosviluppata?", "Regione arretrata.", "»questa regione ancora molto arretrata«."),
                ("Oggi la lingua segreta viene usata dalle donne cinesi", ["per organizzare incontri segreti.", "per esprimere il proprio orientamento sessuale.",
                 "per mostrare disaccordo con la politica.", "per sottolineare il proprio prestigio sociale."], "D", "»si danno un tono«, »femminismo d’élite«."),
                ("Quale usanza ha impedito la conservazione dei testi?", "I testi venivano bruciati.", "Po smrti avtorice."),
                ("Le prime testimonianze sul Nu Shu risalgono all’anno 1600.", "F", "Izvora ni mogoče zanesljivo določiti."),
                ("Quale punizione toccava alle donne che nel passato usavano la lingua segreta?", "Venivano arrestate.", "Yang Huanyi so aretirali."),
            ], navodilo="Cerchiate la risposta giusta, segnate se l’affermazione è vera (V) o falsa (F) oppure rispondete con risposte brevi."),
            AB("Istruzioni per l’uso di un prodotto per l’anestesia locale", {
                "A": "Levare il cerotto ermetico e asciugare la pomata.",
                "B": "Togliere la porzione centrale di protezione del cerotto.",
                "C": "Ricoprire la regione cutanea desiderata spalmata di pomata con il cerotto ermetico.",
                "D": "Togliere la parte stampata del cerotto.",
                "E": "Applicare una quantità sufficiente di pomata sulla parte da trattare.",
                "F": "Applicare la pomata sulla parte centrale del cerotto ermetico.",
                "G": "Togliere il bordo di carta premendo accuratamente il bordo del cerotto ermetico.",
            }, [
                ("Illustrazione 1", "E", "Najprej nanesemo kremo na kožo."),
                ("Illustrazione 2", "B", "Pripravimo obliž: odstranimo osrednjo zaščito."),
                ("Illustrazione 3", "D", "Odstranimo potiskani del."),
                ("Illustrazione 4", "C", "Obliž položimo na namazano kožo."),
                ("Illustrazione 5", "G", "Odstranimo papirnati rob in pritisnemo."),
                ("Illustrazione 6", "A", "Na koncu odstranimo obliž in obrišemo kremo. F je odveč: krema gre na kožo, ne na obliž."),
            ], navodilo="Le illustrazioni (nella prova ufficiale) si susseguono nell’ordine giusto, mentre le spiegazioni testuali no. Al numero di ogni "
                        "illustrazione abbina la rispettiva lettera dell’istruzione in forma di testo. Attenzione: c’è un’istruzione in più."),
            AB("Perugia Card, MilanoCard e Firenze Card", {
                "Perugia Card Tipo A": "Perugia Card Tipo A", "Perugia Card Tipo B": "Perugia Card Tipo B", "Perugia Card Tipo C": "Perugia Card Tipo C",
                "MilanoCard": "MilanoCard", "Firenze Card": "Firenze Card",
            }, [
                ("Con l’acquisto in rete della Card si ha in omaggio la piantina della città.", "MilanoCard", "Brezplačen zemljevid ob nakupu na spletu."),
                ("Chi non risiede nella regione non può usare la Card.", "Perugia Card Tipo C", "»solo per i residenti in Umbria«."),
                ("È una Card che conviene agli utenti con cittadinanza dell’Unione europea accompagnati da figli non ancora maggiorenni.", "Firenze Card",
                 "Velja le za državljane EU."),
                ("Per l’acquisto di questa Card non è necessario esibire il documento di identità.", "Perugia Card Tipo A",
                 "Tip B zahteva študentski status, tip C prebivališče, milanska in florentinska sta osebni."),
                ("I servizi di cui usufruire con la Card si estendono a tutta la regione.", "MilanoCard", "»SERVIZI e benefit in tutta la Lombardia«."),
                ("La Card ha una validità mensile.", "Perugia Card Tipo B", "»un mese dal primo utilizzo«."),
                ("Chi è in possesso della Card può usufruire degli sconti sui servizi sanitari in caso di emergenza.", "MilanoCard", "Zdravniška pomoč 24 ur."),
                ("La Card è reperibile solo in determinate istituzioni culturali.", "Perugia Card Tipo C", "Le v Galleria Nazionale in Palazzo della Penna."),
                ("La Card offre sconti anche per manifestazioni culturali temporanee.", "Perugia Card Tipo A", "»riduzioni per mostre e eventi«."),
            ], navodilo="Completate la tabella inserendo una crocetta negli spazi opportuni facendo riferimento ai testi."),
            MIS("Perugia Card, MilanoCard e Firenze Card", [
                ("In quale città la Card dà diritto a sconti solo presso enti culturali?", "Perugia.", "Perugia Card vključuje le muzeje in kulturne prireditve."),
                ("In che modo scatta la validità di tutte le Card?", "Con il primo utilizzo.", "Pri vseh velja od prve uporabe."),
            ], navodilo="Rispondete alle domande facendo riferimento ai testi."),
        ],
        "B": [
            VRZ("Gran Bretagna, giornalista muore di freddo: si fingeva clochard per un servizio", [
                ("Shock e sconcerto in Gran Bretagna alla (1) ___ della morte", "notizia", "//Alla notizia di// = ob novici o."),
                ("la vicenda si (2) ___ di giallo", "tinge / colora", "//Tingersi di giallo// = dobiti kriminalni pridih."),
                ("accusati di gestire un (3) ___ di droga", "traffico / giro", "Preprodaja mamil."),
                ("riconosciuto come finto clochard e (4) ___ per un poliziotto", "scambiato / preso", "//Scambiare per// = zamenjati za."),
                ("rilasciati su cauzione in (5) ___ di ulteriori indagini", "attesa", "//In attesa di//."),
                ("Halpin è stato trovato (6) ___ vita", "senza", "//Senza vita// = mrtev."),
                ("spiegava i (7) ___ della sua decisione", "motivi", "Razlogi."),
                ("se sarò in (8) ___, nel loro stile di vita", "grado", "//Essere in grado// = biti sposoben."),
            ], vrsta="besede", navodilo="Negli spazi vuoti inserite una sola parola mancante."),
            GL("Roberto Bolle. «La mia vita da ballerino nata in famiglia»", [
                ("«Spero che i miei genitori mi (1) ___ (venire) a trovare»", "vengano / verranno", "//Sperare che// + congiuntivo (ali prihodnjik)."),
                ("all’inizio del prossimo autunno (2) ___ (recarsi) a Manhattan", "si recherà", "Prihodnjik."),
                ("ma (3) ___ (essere) soprattutto la madre ad appoggiarlo", "è stata", "Passato prossimo, ž. sp."),
                ("Troppo giovane per pensare che questa (4) ___ (diventare) una carriera", "sarebbe diventata", "Prihodnost v preteklosti."),
                ("sapeva solo che ballare lo (5) ___ (rendere) felice", "rendeva", "Imperfetto."),
                ("«(6) ___ (Intuire) la mia dedizione alla danza, i miei genitori mi hanno assecondato»", "Avendo intuito / Intuita",
                 "Gerundij preteklika ali deležnik."),
                ("All’inizio pensavano che (7) ___ (trattarsi) solo di un passatempo", "si trattasse", "//Pensare che// + congiuntivo imperfetto."),
                ("quando hanno visto che dietro a questa mia attività (8) ___ (esserci)", "c’era", "Imperfetto: dejstvo po //vedere che//."),
                ("Ma senza i miei genitori non (9) ___ (riuscire) nel mio intento", "sarei riuscito", "Pogojnik pretekli."),
                ("Ma se non (10) ___ (spingersi) più in là", "mi fossi spinto", "Neresnični pogoj v preteklosti: congiuntivo trapassato."),
            ], navodilo="Completate il testo con le forme opportune dei verbi tra parentesi."),
            VRZ("La British Library «dona» al mondo un milione di immagini", [
                ("Significa che, (1) ___ lo vorrà, d’ora in poi avrà la possibilità", "chiunque / chi", "Kdorkoli."),
                ("rielaborarle e far(2) ___ l’uso che vuole", "ne", "//Farne l’uso// = uporabiti jih."),
                ("del progetto Mechanical curator, a (3) ___ partecipa anche la Microsoft", "cui", "Oziralni zaimek po predlogu."),
                ("è (4) ___ di rendere disponibile", "quello", "Kazalni zaimek namesto //l’obiettivo//."),
                ("alla segnalazione (5) ___ utenti", "degli", "//Di// + //gli//."),
            ], vrsta="zaimki", navodilo="Completate il seguente brano con una sola parola mancante (pronome o preposizione)."),
            TR(None, [
                ("Ne ve se, kako se je fantu uspelo naučiti na pamet toliko podatkov.",
                 "Non si sa come il ragazzo sia riuscito (abbia fatto) a imparare a memoria tanti dati.", "Odvisno vprašanje + congiuntivo; //imparare a memoria//."),
                ("Ali ti je Gino poslal vse fotografije, ki jih je imel?", "Gino ti ha mandato tutte le fotografie che aveva?", "//Mandare a qualcuno//; imperfetto za stanje."),
                ("Če bi najina mati vedela, kolikokrat sva se kregala glede te hiše!", "Se nostra madre sapesse quante volte abbiamo litigato intorno a questa casa!",
                 "//Se// + congiuntivo imperfetto; //nostra madre// brez člena."),
            ], navodilo="Traducete in italiano.", tocke=[2, 2, 2], poglavja=["congiuntivo_it", "zaimki_it", "besedisce_it"]),
        ],
    },
    2: {
        "A": [
            MIS("Citofonare Cuccarini: intervista con Stefano Nones Orfei e Brigitta Boccoli", [
                ("Stefano Nones è un figlio d’arte.", "V", "»figlio di una gloriosa famiglia« cirkusantov."),
                ("Stefano ha due cognomi", ["dal 1986.", "dalla nascita.", "da 20 anni."], "A", "»me l’hanno messo nell’86«."),
                ("Dove si sono conosciuti Stefano e Brigitta?", "A un reality. / Al circo.", "»al reality sul circo«."),
                ("Perché Brigitta non voleva mai andare al circo?", "Pensava che fosse triste.", "»un ambiente molto triste«."),
                ("Brigitta ha cercato di collegare ___ con il circo.", "il musical / il teatro", "»questa unione del circo con il musical«."),
                ("Brigitta è un po’ insicura riguardo il suo lavoro nel circo.", "F", "»mi trovo bene e funziono«."),
                ("Gli artisti circensi hanno da subito apprezzato il coraggio di Brigitta.", "F", "Bili so skeptični in so jo imeli za noro."),
                ("Perché Brigitta ha smesso di entrare nella gabbia delle tigri?", "Si è resa conto del pericolo.", "»Dopo se n’è accorta«."),
                ("In quali due modi Stefano ha imparato il suo mestiere?", "Guardando il padre e lo zio. … Facendo l’assistente.", "Vsak odgovor prinese 1 točko."),
                ("Che cosa pensa Brigitta del circo senza animali?", "Che non è circo.", "»il circo senza gli animali non è il circo«."),
                ("Stefano va a controllare le bestie", ["quando le guardie non sono di servizio.", "se le temperature sono basse.",
                 "perché si vuole tranquillizzare."], "C", "Iz skrbi, »per un fatto affettivo«, čeprav je stražar tam."),
                ("L’odore del circo moderno non è più quello del circo di una volta.", "F", "»anche nella modernità rimane comunque antico«."),
            ], tocke=[1] * 8 + [2, 1, 1, 1], navodilo="Nella registrazione sentirete l’intervista con una coppia circense unita nell’amore e nel lavoro. "
               "Segnate se l’affermazione è vera (V) o falsa (F), cerchiate la risposta giusta, rispondete con risposte brevi oppure completate le frasi."),
        ],
        "B": [ARANCIA],
    },
    3: [
        PIS("Commento", "**Cinque in condotta** – Nel 2009 in Italia è stata reintrodotta la bocciatura in condotta, soprattutto per contrastare "
            "comportamenti violenti e bullismo. … Lo studente che in condotta ha ottenuto una valutazione del comportamento inferiore a 6 viene "
            "bocciato o non ammesso all’esame conclusivo. … Nei primi tre anni sono stati 35mila gli studenti a dover rifare l’anno per motivi di "
            "comportamento. (Da: ilmessaggero.it, 10/4/2014)\n\nScrivi un commento in cui rifletti sui pro e i contro della valutazione della condotta "
            "a scuola ed esprimi la tua opinione al riguardo. Saresti favorevole o contrario all’introduzione di un tale provvedimento anche nelle "
            "scuole slovene? Argomenta il tuo punto di vista.", [], "150–180", [
                "## Načrt",
                ("Uvod: povzetek italijanskega ukrepa.", "Kratko."),
                ("Za: spoštovanje pravil, manj nasilja, odgovornost.", "Prvi del naloge."),
                ("Proti: subjektivnost ocene, kaznovanje namesto pomoči.", "Drugi del naloge."),
                ("Tvoje stališče za slovenske šole z argumenti.", "Pogojnik (//sarei favorevole//)."),
                ("Sklep.", "Preštej besede (150–180)."),
            ], 15),
        TEMA("**«Il mio destino è di stare accanto a te, con te vicino più paura non avrò…»** – Fa’ un paragone fra Lorenzo e Olivia che vengono da "
             "esperienze giovanili del tutto diverse ma, affidandosi l’uno all’altra, riscoprono un tenero sentimento di fiducia e complicità fraterna.",
             [], "250–300", [
                "## Načrt",
                ("Uvod: citat in srečanje polbrata in polsestre v kleti.", "Navezava na citat."),
                ("Lorenzo: zaprt, zaščiten, beži pred svetom.", "Prvi lik."),
                ("Olivia: starejša, samostojna, zasvojena, razočarana nad družino.", "Drugi lik."),
                ("Kako si začneta zaupati: skupni prizori v kleti, pomoč v krizi, ples ob glasbi.", "Konkretni prizori."),
                ("Sklep: kaj si dasta drug drugemu.", "Preštej besede (250–300)."),
             ], 20, delo="Niccolò Ammaniti: «Io e te»"),
    ],
}
