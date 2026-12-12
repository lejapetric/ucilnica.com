# Italijanščina, jesenski rok 2014 (M142-221-1-1/2/3 osnovna, M142-222-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M142-221-1-4 (s transkripcijama posnetkov); razlage so naše.
LETO, ROK = 2014, "jesenski"
DATUM = "sobota, 30. avgust 2014"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m142-221-1-1/2015100813172964/?m=1444303049", 2: "https://www.ric.si/mma/m142-221-1-2/2015100813173094/?m=1444303050", 3: "https://www.ric.si/mma/m142-221-1-3/2015100813173146/?m=1444303051"},
    "VR": {1: "https://www.ric.si/mma/m142-222-1-1/2015100813173380/?m=1444303053", 2: "https://www.ric.si/mma/m142-222-1-2/2015100813173403/?m=1444303054", 3: "https://www.ric.si/mma/m142-222-1-3/2015100813173593/?m=1444303055"},
    "ocenjevanje": "https://www.ric.si/mma/m142-221-1-4/2015100813173265/?m=1444303052",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2015101509002962",
}
TOCKE = {("OR", 1): 54, ("OR", 2): 25, ("OR", 3): 30, ("VR", 1): 55, ("VR", 2): 25, ("VR", 3): 30}

VIRI = {
    "Tu stai nella mia casa e io sto nella tua": ("Da: scambiocasa.com, 13/11/2012",
        "Pogosta vprašanja o zamenjavi stanovanj za počitnice; vprašanj je devet, odgovorov (A–K) enajst."),
    "«Il mondo è nostro»": ("Da: scambiocasa.com, 13/11/2012",
        "Francoska družina z enoletnim otrokom potuje okoli sveta in menja stanovanje; prvi postanek je Peking."),
    "Si pagano l’università affittando la loro faccia": ("Da: notizie.delmondo.info, 4/11/2012",
        "Angleška študenta sta za šolnino oddajala svoja obraza kot oglasni prostor. V vrzeli sodijo besede iz iste besedne družine."),
    "Maestra fa evacuare la scuola dicendo che c’è una bomba, per prendersi un giorno libero": ("Da: notizie.delmondo.info, 8/11/2012",
        "Učiteljica iz Denverja si je izmislila bombo, da bi dobila prost dan. Glagoli v oklepajih so ob vrzelih."),
    "New York, per 3 coppie il fatidico sì su Empire State Building": ("Da: it.notizie.yahoo.com, 18/2/2013",
        "Tri pare so se na valentinovo poročili na vrhu nebotičnika. V vsako vrzel sodi ena beseda (oziralni zaimki in svojilni pridevniki)."),
    "Le olimpiadi dell’età antica": ("Da: Bianchi Bandinelli, R.: I Greci nell’età di Pericle, Bompiani, 2000",
        "Antične olimpijske igre in neudobje gledalcev v Olimpiji. Za vsako vrzel so štiri možnosti."),
    "Intervista a Simone Cristicchi": ("citofonarecuccarini.rai.it, 15/2/2013",
        "Kantavtor Simone Cristicchi na festivalu v Sanremu o Endrigu, pesmi »Mi manchi« in novem albumu »Album di famiglia«."),
    "Annunci in stazione": ("youtube.com, 9/1/2013", "Obvestila na železniški postaji v Novari: zamude, tiri in odhodi vlakov."),
    "Susanna Tamaro: «Ogni angelo è tremendo»": ("Da: recensionilibri.org; ibs.it, 28/2/2013",
        "Dva prikaza avtobiografskega romana Susanne Tamaro: besedilo 1A o pisanju kot bolečini, besedilo 1B o otroštvu v Trstu."),
    "Tra due fette la festa del gusto": ("Da: La cucina italiana, maggio 2012",
        "250 let sendviča, od rimskega »panis ac perna« do milanskih »paninari« in sodobnih kakovostnih sendvičev."),
    "La dieta mediterranea": ("Da: asl4.liguria.it, 7/2/2013", "Načela sredozemske prehrane in razporeditev obrokov. V vsako vrzel sodi ena beseda."),
    "Calcolo o coincidenza?": ("Da: notizie.delmondo.info, 4/11/2012",
        "Trije otroci zakoncev Soper so rojeni 08/08/08, 09/09/09 in 10/10/10. Glagoli v oklepajih so ob vrzelih."),
}

STAZIONE = MIS("Annunci in stazione", [
    ("La direzione della stazione si scusa con i viaggiatori perché il treno per Torino delle ore 17.46 ___.", "arriverà con 30 minuti di ritardo",
     "»arriverà con 30 minuti di ritardo. Ci scusiamo per il disagio.«"),
    ("I viaggiatori che partono per Milano devono aspettare al binario ___.", "4", "Regionalni vlak za Milano »è in arrivo al binario 4«."),
    ("I viaggiatori che vogliono spostarsi da un binario all’altro non devono assolutamente ___.", "attraversare i binari", "Uporabiti morajo podhod."),
    ("Il treno ___ Nº 4806 di Trenitalia per Domodossola partirà dal binario 6a.", "regionale", "»Il treno regionale 4806«."),
    ("Il treno per Mortara parte alle ore ___.", "18.26", "Vlak Trenord ob 18.26."),
    ("Il treno per Varallo Sesia partirà in orario.", "F", "Zamuja 10 minut."),
    ("Il treno per Vercelli si fermerà in tutte le stazioni intermedie.", "F", "»Non sono previste fermate intermedie«."),
    ("Il treno in arrivo al binario 5 non prosegue il viaggio.", "V", "»termina la corsa«."),
    ("L’Eurostarcity delle ore 18.48 arriva da ___.", "Venezia", "»proveniente da Venezia Santa Lucia«."),
    ("Il vagone di prima classe è l’ultimo dei vagoni.", "V", "»La prima classe è in coda al treno«."),
], navodilo="Nella registrazione sentirete gli annunci fatti alla stazione ferroviaria di Novara. Completate le frasi o segnate se l’affermazione "
            "è vera (V) o falsa (F).")

OR = {
    1: {
        "A": [
            AB("Tu stai nella mia casa e io sto nella tua", {
                "A": "Scambiocasa.com non rende pubblico il tuo nome, il tuo indirizzo o la tua e-mail nella inserzione che metti online, né le rende "
                     "disponibili a terze parti. Il nostro sistema nasconde le tue informazioni personali.",
                "B": "Sarebbe prudente mettere da parte gli oggetti veramente preziosi, specialmente se ospiterete dei bambini.",
                "C": "Certo che sì. Tuttavia è meglio contattare il proprietario dell’appartamento per rendergli nota la cosa e avere il permesso necessario.",
                "D": "Certamente! Grazie a Scambiocasa.com potrai fare lunghi viaggi alla scoperta di terre lontane, ma anche trascorrere piacevoli "
                     "weekend alla scoperta del proprio paese.",
                "E": "Generalmente è così. Molte persone però scambiano la loro casa di vacanza in tempi diversi, il che permette più flessibilità e "
                     "questo avviene con le seconde case.",
                "F": "Naturalmente se hai una casa sulla spiaggia alle Hawaii o un attico a Manhattan, riceverai tantissime richieste. Abbiamo però "
                     "constatato che la gente che si iscrive alla nostra organizzazione sono veri viaggiatori e sono molto interessati a scoprire "
                     "nuovi posti e a viverli come un abitante del luogo.",
                "G": "Generalmente gli scambi all’interno del proprio Paese vanno da 1 a 2 settimane e quelli internazionali da 1 a 3-4 settimane. "
                     "Anche gli scambi brevi per il weekend stanno diventando molto popolari.",
                "H": "Il primo è sicuramente il risparmio, ma questo non è l’unico beneficio. Un altro vantaggio molto importante è il comfort di stare "
                     "in una vera casa.",
                "I": "La maggior parte degli scambi sono uno-a-uno, uno scambio diretto tra due soci. Questo aggiunge un certo grado di fiducia tra le parti.",
                "J": "Qualche volta i soci si mettono d’accordo per la pulizia, altre volte si pulisce la casa prima di partire. La regola generale è "
                     "quella di lasciare la casa esattamente come l’hai trovata.",
                "K": "94 euro per un anno di abbonamento oppure 35 euro per 3 mesi, facendone la miglior offerta del suo genere sul Web. "
                     "L’abbonamento illimitato invece significa che puoi fare quanti scambi vuoi e non c’è nessun altro costo.",
            }, [
                ("Quali sono i maggiori vantaggi di uno scambio?", "H", "Prihranek in udobje."),
                ("La mia casa potrebbe interessare a qualcuno?", "F", "Člani so pravi popotniki."),
                ("Bisogna scambiarsi le case nello stesso periodo?", "E", "»Generalmente è così«; pri drugih domovih ne nujno."),
                ("Quanto deve essere lungo uno scambio?", "G", "Od enega do štirih tednov."),
                ("Si può fare uno scambio all’interno di uno stesso paese?", "D", "»alla scoperta del proprio paese«."),
                ("È possibile scambiare un appartamento in affitto?", "C", "Z dovoljenjem lastnika."),
                ("Che cosa è consigliabile fare con la gioielleria?", "B", "Shraniti dragocenosti."),
                ("Chi mette in ordine la casa?", "J", "Hišo pustiš tako, kot si jo našel."),
                ("Come viene protetta la privacy dei membri?", "A", "Osebni podatki so skriti. Odveč sta I in K."),
            ], navodilo="Leggete attentamente le domande e abbinate le risposte giuste. Ci sono più risposte che domande."),
            MIS("«Il mondo è nostro»", [
                ("Chine Lanzmann è una famosa scrittrice francese.", "F", "Je novinarka pri Canal +."),
                ("Qual era il sogno della giovane famiglia?", "Fare un viaggio intorno al mondo.", "»Questo giro del mondo noi l’abbiamo sognato«."),
                ("La presenza del bambino non ha ostacolato la decisione della coppia.", "V", "»sarà sufficiente organizzarci«."),
                ("Laurent si è dovuto trovare un lavoro extra per pagare il viaggio.", "F", "O tem besedilo ne govori; je uspešen podjetnik."),
                ("La coppia ha programmato di fermarsi al massimo un mese in ogni paese.", "F", "V ZDA tri mesece."),
                ("Quanto tempo hanno impiegato per preparare tutto il progetto?", "3 mesi.", "»Ci diamo tre mesi«."),
                ("Le persone contattate avevano grande interesse di venire in Francia.", "V", "»tutto il mondo voglia venire a passare le vacanze da noi«."),
                ("Non tutti gli amici condividevano le idee della coppia.", "V", "»Per alcuni dei nostri amici eravamo pazzi«."),
                ("Perché i due francesi non hanno avuto difficoltà a trovare l’indirizzo dell’appartamento a Pechino?",
                 "Perché sono stati accolti dall’autista della famiglia con cui hanno scambiato casa.", "Na letališču so ju čakali."),
                ("Che cosa ha fatto capire alla scrittrice che si trovava su un’autostrada cinese?", "Un tetto stile pagoda. / Una pubblicità cinese.",
                 "Zadošča en podatek."),
                ("Che cosa della casa cinese ha stupito la protagonista? (dve stvari)", "L’ingresso, il suolo lustrato, la guardia, la grandezza, i servizi, la piscina …",
                 "Za točko sta potrebna dva podatka."),
                ("Una tra le case proposte per lo scambio era situata nella parte vecchia di Pechino.", "V",
                 "»Non rimpiango di non essere riuscita a scambiare la casa con un’altra nel centro della città vecchia«."),
                ("I proprietari dell’appartamento a Pechino sono nati in Cina.", "F", "V Kitajski živita od študentskih let."),
                ("I proprietari dell’appartamento a Pechino dirigono aziende internazionali.", "V", "»alla testa di filiali d’imprese internazionali«."),
                ("La «Ahi» della coppia che ospita i francesi ha uno stipendio ___ rispetto alle sue colleghe.", "più alto / maggiore", "Osemkrat več."),
                ("Sono in pochi quelli che in Cina riescono ad entrare in un’università.", "V", "Eden od dvesto."),
                ("Quale usanza europea non fa parte della cultura cinese?", "Dare la mancia.", "»la mancia non è un costume di qui«."),
            ], navodilo="Segnate se l’affermazione è vera (V) o falsa (F), rispondete con risposte brevi oppure completate con l’espressione adatta."),
        ],
        "B": [
            VRZ("Si pagano l’università affittando la loro faccia", [
                ("un po’ di (1) ___ (originale) nell’inventarsi un lavoro", "originalità", "Samostalnik ž. sp."),
                ("Due studenti (2) ___ (Inghilterra)", "inglesi", "Pridevnik, množina."),
                ("per pagare le (3) ___ (costo) rette universitarie", "costose", "Pridevnik ž. sp. množ."),
                ("affittare le loro facce come spazio (4) ___ (pubblicità)", "pubblicitario", "Pridevnik m. sp. (//spazio//)."),
                ("grazie anche alla notorietà che questa (5) ___ (iniziare) ha raggiunto", "iniziativa", "Samostalnik ž. sp."),
            ], vrsta="lessico", navodilo="Completate con le parole che hanno la stessa base lessicale delle parole tra parentesi."),
            GL("Maestra fa evacuare la scuola dicendo che c’è una bomba, per prendersi un giorno libero", [
                ("ha lasciato un biglietto che (1) ___ (segnalare) una bomba", "segnalava", "Imperfetto: opis vsebine."),
                ("Quando i dirigenti scolastici hanno trovato il biglietto, (2) ___ (fare) evacuare la scuola", "hanno fatto", "Passato prossimo."),
                ("dopo (3) ___ (esaminare) l’edificio", "aver esaminato", "//Dopo// + nedoločnik preteklika."),
                ("la polizia che … (4) ___ (iniziare) le indagini", "ha iniziato", "Passato prossimo."),
                ("Queste (5) ___ (portare) velocemente alla 42enne Jennifer Gomes", "hanno portato", "Passato prossimo, ž. sp. množ. (preiskave)."),
                ("La donna (6) ___ (ammettere) di avere scritto lei il biglietto", "ha ammesso", "Passato prossimo."),
                ("(7) ___ (spiegare) che lo aveva fatto", "spiegando", "Gerundij."),
                ("perché (8) ___ (volere) prendersi una giornata libera", "voleva", "Imperfetto: namen."),
                ("Immediatamente, la scuola (9) ___ (avviare) un procedimento disciplinare", "ha avviato", "Passato prossimo."),
                ("che, d’ora in poi, (10) ___ (essere) libera tutti i giorni", "sarà", "Prihodnjik (ironija: izgubila bo službo)."),
            ], navodilo="Completate le frasi con le forme opportune dei verbi tra parentesi."),
            VRZ("New York, per 3 coppie il fatidico sì su Empire State Building", [
                ("nell’unico giorno in (1) ___ le nozze sono ammesse", "cui", "Oziralni zaimek po predlogu."),
                ("Laurie Ann Phillips e Daniel Rosenthal, (2) ___ hanno potuto coronare", "che", "Oziralni zaimek v imenovalniku."),
                ("coronare il (3) ___ sogno d’amore", "loro / proprio", "Svojilni pridevnik."),
                ("Daniel con i (4) ___ tre figli", "suoi", "Svojilni pridevnik m. sp. množ."),
                ("presentando le (5) ___ storie", "loro / proprie", "Svojilni pridevnik ž. sp. množ."),
            ], vrsta="zaimki", navodilo="Completate il testo inserendo in ogni spazio vuoto una sola parola mancante."),
            LMC("Le olimpiadi dell’età antica", [
                ("celebrate da _1_ in poi regolarmente ogni quattro anni", ["ora", "quando", "allora", "sempre"], "C", "//Da allora in poi// = od tedaj naprej."),
                ("se era in _2_ una guerra", ["giro", "corso", "opera", "gioco"], "B", "//Essere in corso// = potekati."),
                ("sulle _3_ del fiume Alfeo", ["rive", "coste", "spiagge", "acque"], "A", "Rečni bregovi = //rive//."),
                ("Le feste avevano _4_ nell’estate", ["posto", "luogo", "corso", "tempo"], "B", "//Avere luogo// = potekati."),
                ("Ad Olimpia c’era _5_ unico albergo", ["il", "l’", "un’", "un"], "D", "//Un unico albergo//, m. sp."),
                ("Il _6_ spesso era soffocante", ["vento", "cielo", "caldo", "freddo"], "C", "Poletna vročina."),
                ("Mosche, zanzare e _7_ insetti", ["tanti", "alcuni", "questi", "altri"], "D", "//E altri insetti// = in druge žuželke."),
                ("si facevano appositi sacrifici a Zeus, perché _8_ liberasse", ["li", "lo", "gli", "si"], "A", "Rešil jih je (tožilnik množ.)."),
            ], navodilo="Tra le soluzioni, elencate alla fine del testo rispettivamente per ogni numero, cerchiate quella giusta."),
        ],
    },
    2: {
        "A": [
            MIS("Intervista a Simone Cristicchi", [
                ("È la prima volta che Simone Cristicchi partecipa al Festival di Sanremo.", "F", "Zmagal je že leta 2007."),
                ("Cristicchi pensa che sarà molto difficile vincere la gara quest’anno.", "V", "»sarà molto difficile arrivare sul podio«."),
                ("Secondo Cristicchi il festival di quest’anno è diverso da quelli precedenti.", "V", "»un festival così innovativo«."),
                ("Al Festival di Sanremo Simone Cristicchi ha cantato anche una canzone di Sergio Endrigo.", "V", "»Una canzone per te«."),
                ("Nel suo primo CD Cristicchi ha cantato in ___ con Sergio Endrigo.", "duetto", "»ho fatto un duetto«."),
                ("Sergio Endrigo è poco conosciuto fra gli italiani.", "F", "»nel cuore di tutti gli italiani«."),
                ("La canzone «Mi manchi» è stata scritta da più autori.", "V", "Roberto Pacco in Felice di Salvo, Cristicchi je sodeloval pri besedilu."),
                ("… come il mare manca a un’___ e un mese a un ___.", "isola … calendario", "Za točko sta potrebna oba."),
                ("La canzone «Mi manchi» è arrivata in finale.", "F", "Izpadla je po prvem večeru."),
                ("Secondo Simone Cristicchi una canzone è davvero bella se la apprezzano anche i bambini.", "V", "Otroci jo začnejo prepevati."),
                ("Il nuovo CD di Simone Cristicchi si intitola ___.", "Album di famiglia", "Izšel na valentinovo."),
                ("Sulla copertina del nuovo CD c’è il disegno della famiglia di Simone Cristicchi.", "V", "Sin je narisal svojo družino."),
                ("Tommaso è il figlio di Simone Cristicchi.", "V", "»è mio figlio. Si chiama Tommaso«."),
                ("Il 24 aprile Simone Cristicchi avrà un ___ a Roma.", "concerto", "»un concerto a Roma«."),
                ("Simone Cristicchi è romano.", "V", "»torno a fare un concerto nella mia città«."),
            ], navodilo="Nella registrazione sentirete l’intervista con Simone Cristicchi sulle sue canzoni presentate al Festival di Sanremo. Segnate se "
                        "l’affermazione è vera (V) o falsa (F) o completate le frasi."),
        ],
        "B": [STAZIONE],
    },
    3: [
        PIS("Lettera di reclamo", "Durante il viaggio di ritorno da Firenze, sul treno ti è stata rubata la valigia.\n\nScrivi una lettera alla compagnia "
            "Trenitalia nella quale", ["specifichi le circostanze in cui è avvenuto il furto,", "descrivi la valigia e il suo contenuto,",
            "chiedi il risarcimento del danno che hai subito."], "100–120", [
                "## Načrt",
                ("Uradni nagovor (Spettabile Trenitalia) in namen pisma.", "Uradni slog."),
                ("Okoliščine: vlak, datum, ura, kaj se je zgodilo.", "Prva alineja; preteklik."),
                ("Opis kovčka (barva, velikost) in vsebine.", "Druga alineja."),
                ("Zahteva za odškodnino.", "Tretja alineja; vljudni pogojnik."),
                ("Pozdrav in podpis.", "Preštej besede (100–120)."),
            ], 10),
        TEMA("Scrivi un tema di 220–250 parole, scegliendo uno dei seguenti titoli:", [
            "**I regali** – È più bello farli o riceverli?",
            "**La famiglia** – Nel tempo sono cambiati la sua forma e il suo funzionamento … ma non l’importanza che essa rappresenta per l’individuo.",
        ], "220–250", [
            "## Načrt (tema 2, družina)",
            ("Uvod: kaj je družina.", "Navezava na naslov."),
            ("Kako se je spremenila: manj otrok, razveze, nove oblike družin, oba starša zaposlena.", "Prvi del."),
            ("Zakaj ostaja pomembna: varnost, vrednote, podpora.", "Drugi del, z lastnim primerom."),
            ("Sklep.", "Preštej besede (220–250)."),
        ], 20),
    ],
}

VR = {
    1: {
        "A": [
            AB("Susanna Tamaro: «Ogni angelo è tremendo»", {"1A": "Testo 1A", "1B": "Testo 1B"}, [
                ("«Ogni angelo è tremendo» è un romanzo autobiografico.", "1A", "»Un’autobiografia in forma di romanzo«."),
                ("Il titolo del romanzo è preso da una poesia di un famoso poeta che soggiornò a Duino.", "1B", "Rilkejeve »Devinske elegije«."),
                ("Nel romanzo Susanna Tamaro racconta la sua formazione di scrittrice.", "1A", "Hotela je razumeti, kaj je zanjo pisanje."),
                ("Da piccola Susanna Tamaro non aspirava a diventare una scrittrice.", "1A", "»Non ha mai desiderato fare la scrittrice«."),
                ("S. Tamaro ha un fratello maggiore.", "1B", "»Secondogenita«, z bratom."),
                ("I genitori di Susanna Tamaro hanno avuto i figli molto presto.", "1B", "»genitori molto giovani«."),
                ("Per Susanna Tamaro scrivere è come un male che ha bisogno di cure.", "1A", "Pisanje je »sofferenza terribile«, a hkrati »una cura, una grandissima terapia«."),
                ("La mancanza di comunicazione e affetto durante la sua crescita influisce sui rapporti che ha con gli altri in età adulta.", "1B",
                 "»fino a compromettere le sue relazioni future«."),
                ("In famiglia era la governante ad occuparsi dei figli.", "1B", "Varuška »signorina Gianna«."),
                ("La madre di Susanna Tamaro si è risposata più volte.", "1B", "Drugi in tretji zakon."),
                ("Susanna Tamaro provava pietà per i suoi genitori che non erano capaci di amare.", "1A", "»enorme compassione«."),
                ("Da ragazza Susanna Tamaro era attratta dalle materie scientifiche e dalla natura.", "1B", "»passione per le scienze naturali«."),
                ("Attraverso l’analisi del suo dolore Susanna Tamaro aiuta gli altri a capire il loro dolore.", "1A", "»illuminare il dolore di altre vite«."),
                ("Il suo primo contatto con la letteratura erano le poesie russe.", "1B", "»si accostò alla poesia russa«."),
                ("L’incapacità di amare dei genitori ha influito sul fatto che Susanna Tamaro diventasse scrittrice.", "1A",
                 "»se non avesse avuto questi genitori, non avrebbe fatto la scrittrice«."),
            ], navodilo="Leggete i due testi e indicate con una crocetta se l’informazione riportata si riferisce al Testo 1A o al Testo 1B."),
            MIS("Tra due fette la festa del gusto", [
                ("L’espressione «pane d’autore» indica che il vero panino si può confezionare con un solo tipo di pane.", "F",
                 "»Pane d’autore« je posebej pripravljen kruh; vrst je veliko."),
                ("Il sandwich deriva dal nome", ["di uno chef fantasioso.", "di una speciale farcitura per panini.", "di una località inglese.",
                 "di uno speciale tipo di pane."], "C", "Grof iz kraja Sandwich."),
                ("Il Lord Montagu IV si faceva portare il panino perché non voleva interrompere il gioco.", "V", "»giocatore ostinato«."),
                ("«Ma se pensiamo all’Italia, questo anniversario impallidisce …» la parola impallidisce significa:", ["risulta più notevole.",
                 "diventa più pallido.", "appare meno importante.", "diventa più breve."], "C", "V primerjavi z rimskim izročilom je obletnica manj pomembna."),
                ("A quale periodo risalgono gli inizi della storia del panino sul territorio italiano?", "All’epoca romana.", "»fin dall’epoca romana«."),
                ("I paninari", ["seguivano le regole imposte dagli yuppies.", "influivano sulle collezioni dell’alta moda italiana.",
                 "si aggiornavano sul proprio look da una rivista.", "seguivano la moda milanese."], "C", "Revija »Il Paninaro« je narekovala pravila."),
                ("Secondo i risultati di una delle indagini gli italiani", ["normalmente consumano il panino all’ora di pranzo.", "mangiano un panino tutti i giorni.",
                 "mangiano solo panini di alta qualità.", "disdegnano i panini."], "A", "»in genere in pausa pranzo«."),
                ("Panino Giusto è una catena milanese che", ["offre panini di qualità solamente nelle regione Lombarda.",
                 "usa per la preparazione dei panini ingredienti giapponesi.", "è stata fondata di recente.", "prepara panini a seconda delle preferenze del cliente."],
                 "D", "»panini fatti al momento«."),
                ("Che cosa hanno in comune i panini serviti in alcuni locali torinesi?", "Carne bovina piemontese.", "Meso izključno piemontske pasme."),
                ("Oltre a mangiare un panino al Tricolore Monti si può anche ___.", "imparare a cucinare", "»si tengono anche lezioni di cucina«."),
                ("Veronica Paolillo", ["guida le visite al laboratorio gastronomico.", "collabora con un esperto nella preparazione del pane.",
                 "finanzia il progetto «Panini di qualità».", "prepara le miscele di farine biologiche."], "B", "Z mojstrom pekom Francom Palermom."),
                ("Da che cosa dipende il tipo di pane che viene usato per un certo panino?", "Dal tipo di farcitura (dal ripieno).",
                 "»un pane diverso creato per il suo ripieno«."),
            ], navodilo="Segnate se l’affermazione è vera (V) o falsa (F), cerchiate l’affermazione giusta, rispondete con risposte brevi oppure "
                        "completate con l’espressione adatta."),
        ],
        "B": [
            VRZ("La dieta mediterranea", [
                ("considerata in tutto il (1) ___ una delle più efficaci", "mondo", "//In tutto il mondo//."),
                ("si (2) ___ prevalentemente sul consumo", "basa", "//Basarsi su//."),
                ("alimenti di origine (3) ___, come pasta, pane, legumi", "vegetale", "Rastlinskega izvora."),
                ("latte, pesce, (4) ___ magre come pollame e conigli", "carni", "Ž. sp. množ. (//magre//)."),
                ("un bel piatto di verdure (5) ___ o crude", "cotte", "Nasprotje od //crude//."),
                ("condite con un (6) ___ di olio d’oliva", "filo / po’", "//Un filo d’olio// = curek olja."),
                ("lo (7) ___ di metà mattina", "spuntino", "Malica."),
                ("la merenda del (8) ___", "pomeriggio", "Popoldanska malica."),
                ("il pasto più importante della (9) ___", "giornata", "Dneva."),
            ], vrsta="besede", navodilo="Negli spazi vuoti inserite una sola parola mancante."),
            GL("Calcolo o coincidenza?", [
                ("Non (1) ___ (fare) certo fatica a ricordarsi la data … i coniugi Chad e Barbie Soper", "faranno / fanno", "Osebek je par (3. os. množ.)."),
                ("se i signori Soper non (2) ___ (avere) già altri due figli", "avessero", "//Se// + congiuntivo imperfetto."),
                ("(3) ___ (nascere) il 09/09/09 e l’08/08/08", "nati", "Deležnik, m. sp. množ."),
                ("La coppia (4) ___ (guadagnarsi) una certa notorietà", "si è guadagnata", "Passato prossimo, ž. sp. (//la coppia//)."),
                ("anche il medico della donna ne (5) ___ (rimanere) alquanto stupito", "è rimasto", "//Rimanere// z //essere//."),
                ("una cosa simile non gli (6) ___ (succedere) in tutti i 17 anni", "era successa", "Trapassato prossimo, ž. sp. (//una cosa//)."),
                ("La domanda che in molti (7) ___ (fare) alla coppia", "fanno", "Sedanjik."),
                ("perché la madre (8) ___ (avere) problemi di emorragia nel precedente parto", "aveva avuto", "Trapassato prossimo."),
                ("e la stessa decisione (9) ___ (prendere) anche per la terzogenita", "è stata presa", "Trpnik."),
            ], navodilo="Completate le frasi con le forme opportune dei verbi tra parentesi."),
            TR(None, [
                ("Poslal mu bo spise vseh treh dijakov affinché possa scegliere il migliore.", "Gli manderà i temi di tutti e tre gli studenti",
                 "//Tutti e tre// + člen; //gli studenti//."),
                ("Il ragazzo disse che nima nobenega sorodnika, ki bi mu lahko pomagal.", "non aveva nessun parente che potesse aiutarlo",
                 "Sosledje časov; oziralni stavek s congiuntivom po zanikanju."),
                ("Mi aveva promesso da bomo naslednjega dne šli na morje.", "che il giorno dopo saremmo andati al mare", "Prihodnost v preteklosti: pogojnik pretekli."),
            ], navodilo="Traducete in italiano.", tocke=[2, 2, 2], poglavja=["congiuntivo_it", "futuro_condizionale_it", "besedisce_it"]),
            TR(None, [
                ("La sua proposta deve essere valutata con la massima serietà. → La sua proposta bisogna ___.", "valutarla con la massima serietà",
                 "//Bisogna// + nedoločnik; naslonka //la//."),
                ("Dissero al giovane: «Va’ subito a casa!» → Dissero al giovane che ___.", "andasse subito a casa", "Velelnik v odvisnem govoru → congiuntivo imperfetto."),
                ("Verremo a quella festa se ci sarai anche tu. → Verremo a quella festa a condizione che ___.", "ci sia anche tu",
                 "//A condizione che// + congiuntivo."),
                ("Potrai uscire ma prima devi terminare questo lavoro. → Potrai uscire non appena ___.", "avrai terminato questo lavoro",
                 "Futuro anteriore po //non appena//."),
            ], navodilo="Trasformate le frasi come viene proposto.", poglavja=["congiuntivo_it", "futuro_condizionale_it"]),
        ],
    },
    2: {
        "A": [
            MIS("Intervista a Simone Cristicchi", [
                ("Perché è stato importante il Festival di Sanremo del 2007 per Simone Cristicchi?", "Perché lo ha vinto.", "»Ti regalerò una rosa«."),
                ("Che cosa pensa dei cantanti che partecipano al Festival di quest’anno?", "Sono molto bravi (di alto livello).", "»il livello … è molto alto«."),
                ("Chi era Giorgio Gaber?", "Un cantautore (un cantante famoso).", "Kantavtor iz preteklosti."),
                ("Che cosa lega Simone Cristicchi a Sergio Endrigo?", "Una canzone cantata in duetto per il primo cd.", "»ho fatto un duetto«."),
                ("Qual è stata la particolarità del concerto a Firenze?", "Un’orchestra sinfonica.", "Simfonični orkester je zvesto izvajal priredbe."),
                ("Come è accolta dal pubblico la canzone «Mi manchi»?", "Ha un grande successo.", "Predvajajo jo najpomembnejši radii."),
                ("Di solito, chi scrive le canzoni che Simone Cristicchi canta?", "Lui stesso.", "»di solito scrivo le mie canzoni«."),
                ("Oltre a cantarla, in che modo ha collaborato alla nascita della canzone «Mi manchi»?", "Ha partecipato al testo.", "»Ho partecipato al testo«."),
                ("… come ad un ___ manca l’asola e a un teatro il suo ___.", "bottone … sipario", "Za točko sta potrebna oba."),
                ("Quale dei due brani presentati al festival Cristicchi sperava che si qualificasse in finale?", "Non gli importava.", "»A me non interessa«."),
                ("Secondo Cristicchi, quando una canzone è davvero bella?", "Se la canticchiano i bambini.", "Otroci jo prepoznajo in prepevajo."),
                ("Come s’intitola il nuovo CD di Simone Cristicchi?", "Album di famiglia", "Izšel na valentinovo."),
                ("Chi ha fatto il disegno della copertina del CD?", "Suo figlio Tommaso.", "Petletni sin."),
                ("Perché Cristicchi ha scelto proprio questo disegno?", "Aveva dei colori bellissimi (vivaci).", "Oranžna, zelena, lepi kontrasti."),
                ("Qual è il prossimo progetto di Simone Cristicchi?", "Farà un concerto a Roma.", "24. aprila."),
            ], navodilo="Nella registrazione sentirete l’intervista con Simone Cristicchi sulle sue canzoni presentate al Festival di Sanremo. "
                        "Rispondete con risposte brevi o completate le frasi."),
        ],
        "B": [STAZIONE],
    },
    3: [
        PIS("Lettera di risposta", "Leggi la lettera che recentemente è stata pubblicata in una rivista settimanale italiana.\n\n«Quando ricordo la mia "
            "giovinezza, sorrido e sospiro “… magari potessi ritornare giovane …” Per me, come per tutti gli altri adulti che conosco, è stato un "
            "periodo bello, sereno, spensierato, in cui mi divertivo molto, anche se c’erano difficoltà economiche e si lavorava sodo. Perché allora i "
            "giovani d’oggi si lamentano, sono pessimisti sul proprio futuro e troppo spesso assumono comportamenti a rischio? Carlo, 58 anni»\n\n"
            "Scrivi una lettera in cui rispondi al signor Carlo.", [], "150–180", [
                "## Načrt",
                ("Nagovor (Gentile signor Carlo) in odziv na njegovo pismo.", "Vljudnostna oblika //Lei//."),
                ("Zakaj so mladi pesimistični: brezposelnost, negotovost, pritiski.", "Odgovor na prvo vprašanje."),
                ("Tvegano vedenje: razlogi in tvoje mnenje.", "Odgovor na drugo vprašanje."),
                ("Pozitivni pogled in pozdrav.", "Preštej besede (150–180)."),
            ], 10),
        TEMA("**Olivia, la pecora nera della famiglia Cuni.** – Parla della ragazza e di come cambia la percezione che Lorenzo ha di lei.", [], "250–300", [
                "## Načrt",
                ("Uvod: kdo je Olivia, polsestra, ki je družina ne omenja.", "»Črna ovca«."),
                ("Prva Lorenzova predstava: tujka, vsiljivka, nevarnost za njegov načrt.", "Začetek bivanja v kleti."),
                ("Olivijina zgodba: odvisnost, osamljenost, odnos z očetom.", "Konkretni prizori."),
                ("Sprememba: sočutje, zaupanje, bratska vez, obljuba.", "Lastna presoja."),
                ("Sklep.", "Preštej besede (250–300)."),
             ], 20, delo="Niccolò Ammaniti: «Io e te»"),
    ],
}
