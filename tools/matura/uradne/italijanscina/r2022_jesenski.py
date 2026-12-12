# Italijanščina, jesenski rok 2022 (M222-221-1-1/2/3 osnovna, M222-222-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M222-221-1-4 (s transkripcijama posnetkov); razlage so naše.
LETO, ROK = 2022, "jesenski"
DATUM = "petek, 26. avgust 2022"
RIC = {
    "OR": {1: "https://www.ric.si/mma/M222-221-1-1.pdf/2023040312532439/?m=1680519204", 2: "https://www.ric.si/mma/M222-221-1-2.pdf/2023040312531248/?m=1680519192", 3: "https://www.ric.si/mma/M222-221-1-3.pdf/2023040312532149/?m=1680519201"},
    "VR": {1: "https://www.ric.si/mma/M222-222-1-1.pdf/2023040312532228/?m=1680519202", 2: "https://www.ric.si/mma/M222-222-1-2.pdf/2023040312531298/?m=1680519192", 3: "https://www.ric.si/mma/M222-222-1-3.pdf/2023040312532176/?m=1680519201"},
    "ocenjevanje": "https://www.ric.si/mma/M222-221-1-4.pdf/2023040312531240/?m=1680519192",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2023040509470001",
}
TOCKE = {("OR", 1): 50, ("OR", 2): 22, ("OR", 3): 35, ("VR", 1): 54, ("VR", 2): 22, ("VR", 3): 35}

VIRI = {
    "Perché la «dedica» al prof dei Maneskin fa male": ("Adattato da: altuofianco.blog, 8/3/2021, Alessia Laura Bertinetto; miur.gov.it e corriere.it, 8/3/2021",
        "Razmislek o osipu in o šoli, ki ceni le nekatere talente, ob pesmi Måneskin »Zitti e buoni«; dodan kratek opis skupine."),
    "Arte: certificato di abbonamento": ("Fonte: rivista Arte, marzo 2021",
        "Obrazec za naročnino na revijo Arte: podatki naročnika in darovalca, dve ponudbi, načini plačila, privolitve."),
    "Carolina, la giovane pastora laureata": ("Adattato da: business.it, 12/3/2021",
        "Zgodba mlade diplomirane ovčarke iz okolice Lucce. Glagoli v oklepajih so ob vrzelih."),
    "Il Bosco Verticale: una casa per gli alberi abitata dagli uomini": ("Adattato da: niiprogetti.it, 21/1/2021",
        "Opis milanskih nebotičnikov z drevesi. Besede v oklepajih so ob vrzelih."),
    "Perché il gatto raccoglie la coda davanti alle zampe": ("Adattato da: amoreaquattrozampe.it, 3/2/2021, Marianna Durante",
        "Kaj mačka sporoča z repom. V vrzeli sodijo svojilni pridevniki in osebni zaimki."),
    "Caserta: le arance della Reggia diventano marmellate": ("Adattato da: gamberorosso.it, 13/3/2021, Lucia Facchini e lavialibera.libera.it, 13/3/2021",
        "Projekt Casa Lorena: ženske, žrtve nasilja, v zaplenjeni stavbi delajo marmelado iz pomaranč kraljeve palače v Caserti; s slovarskimi okvirčki."),
    "Caserta: etichetta della marmellata": ("Adattato da: gamberorosso.it, 13/3/2021, Lucia Facchini",
        "Isto besedilo kot pri prejšnji nalogi; podatke je treba vpisati v etiketo marmelade."),
    "La parola «diritto»": ("Testo della prova", "Pet razlag pomenov besede //diritto// in sedem skupin zgledov (dve sta odveč)."),
    "La storia di Mauro Morandi": ("Adattato da: ligurianautica.com, 29/10/2018, Elisa Teja",
        "Edini prebivalec otoka Budelli na Sardiniji. Glagoli v oklepajih so ob vrzelih."),
    "La nonna della Croce Rossa": ("Adattato da: lastampa.it, 26/10/2020, Chiara Fabrizi",
        "92-letna prostovoljka Rdečega križa. Manjka po ena beseda."),
    "Boris Pahor, lo scrittore che visse due pandemie": ("Adattato da: repubblica.it, 23/11/2020, Antonio Iovane",
        "Kratek portret Borisa Pahorja; naloge sprašujejo po parafrazah, številkah in pomenih besed iz besedila."),
    "Una arena a Venezia": ("Ocio che te conto, facebook.com, 9/7/2020",
        "Zgodba o tem, kako je Beneška republika leta 1583 hotela razstaviti puljsko areno in jo prenesti v Benetke."),
    "Quaranta anni senza John Lennon": ("ANSA Voice Daily, spreaker.com, 3/12/2020",
        "Prispevek ob 40. obletnici umora Johna Lennona pred stavbo Dakota v New Yorku."),
}

ARENA = MIS("Una arena a Venezia", [
    ("Nel periodo della Repubblica, a Venezia si voleva costruire un edificio su modello del Colosseo di Roma.", "V",
     "»la Repubblica Serenissima aveva deciso che anche Venezia avesse la sua Arena«."),
    ("La Repubblica di Venezia è chiamata anche la ___.", "Serenissima", "»la Repubblica Serenissima«."),
    ("La costruzione dell’Arena di Pola è durata 14 anni.", "F", "Od 2 pr. n. št. do 14 n. št., torej približno 16 let, pozneje še razširitev."),
    ("Quale pietra è stata usata per costruire l’Arena di Pola?", "La pietra d’Istria.", "»edificata in pietra d’Istria«."),
    ("L’Arena di Pola è di forma", ["rotonda.", "ovale.", "rettangolare."], "B", "»in pianta ovale«."),
    ("Quanti spettatori potevano entrare nell’Arena di Pola?", "23.000", "»poteva ospitare 23.000 spettatori«."),
    ("Quali spettacoli si svolgevano nell’Arena di Pola?", "combattimenti dei gladiatori … battaglie navali", "Gladiatorji in naumahije; potrebna sta oba."),
    ("Hanno costruito l’Arena ___ per organizzare più facilmente alcuni spettacoli.", "vicino al mare", "Zaradi polnjenja z morsko vodo za pomorske bitke."),
    ("Quale decisione ha preso il Senato Veneziano nel 1583?", "Di smontare l’Arena di Pola e portarla a Venezia.", "»smontare pezzo per pezzo l’Arena di Pola«."),
    ("Il senatore veneziano Gabriele Emo",
     ["ha fatto costruire un’arena simile a quella di Pola.", "ha dato ordine di demolire l’Arena di Pola.", "ha convinto il Senato a rinunciare al progetto."], "C",
     "»riuscì a far desistere la Repubblica dall’intento«."),
    ("Alcune parti dell’Arena di Pola sono state portate a Venezia.", "V", "»Parte dell’anello più alto dell’arena è qui a Venezia.«"),
    ("Nell’anno ___ è stata posata una lapide sull’Arena come segno di ringraziamento a Gabriele Emo.", "1584", "»l’anno successivo« po letu 1583."),
], navodilo="Giovanni Giusto è autore della rubrica «Ocio che te conto», in cui racconta delle storie curiose su Venezia. In questa registrazione "
   "sentirete parlare del progetto «Arena». Segnate se l’affermazione è vera (V) o falsa (F), completate le frasi, rispondete con risposte brevi "
   "oppure cerchiate la risposta giusta.")

OR = {
    1: {
        "A": [
            MIS("Perché la «dedica» al prof dei Maneskin fa male", [
                ("La dispersione scolastica è un termine usato per descrivere l’atteggiamento negativo di alcuni giovani verso la scuola.", "F",
                 "Osip pomeni opuščanje šolanja (//l’abbandono del sistema scolastico//), ne le odnos."),
                ("Ai tempi delle generazioni precedenti … se eri bravo a scuola potevi continuare a ___, se no, ti rimaneva solo imparare a fare ___.",
                 "studiare … un mestiere", "»chi riusciva andava avanti … trovare un padrone che gli insegnasse un mestiere«. Potrebna sta oba, v tem vrstnem redu."),
                ("Perché i membri del gruppo Maneskin si sono sentiti offesi dal comportamento dei loro professori?", "Perché i prof non hanno creduto in loro.",
                 "»le esatte parole dei professori che non hanno creduto in loro«."),
                "##Combinate: A che include un contatto diretto con il mondo del lavoro · B che tiene conto dei talenti di ogni studente · "
                "C che offre la possibilità a tutti gli studenti di studiare, senza discriminazioni · D che rappresenta un’occasione per ogni studente "
                "di farsi strada anche se vive in condizioni povere",
                ("la scuola inclusiva", "C", "»in cui tutti imparano insieme, senza tener conto delle difficoltà o differenze«."),
                ("la scuola come opportunità", "D", "»opportunità dove il tessuto sociale è povero«."),
                ("la scuola personalizzata", "B", "»che valorizza le capacità dei singoli alunni«. A (delo) je odveč."),
                ("Nonostante le riforme degli ultimi anni, la scuola moderna valorizza ancora gli «zitti e buoni».", "V",
                 "»vincente« je še vedno tisti, ki zmore mirno sedeti in pisati."),
                ("Quale spiegazione illustra il significato di molteplici nella riga 31?",
                 ["Che si compongono di più parti, non necessariamente uguali.", "Che sono numerosi e diversi."], "B",
                 "Naštetih je veliko različnih inteligenc."),
                ("Competenze legate alla memoria (1)", "Ricordare le date delle guerre", "»le date delle guerre non se le ricorderà mai«."),
                ("Competenze legate alla memoria (2)", "Ricordare le tabelline", "»non riescono a ricordare le tabelline«."),
                ("Competenze legate all’orientamento", "Usare alberi e stelle per orientarsi", "»orientarsi usando alberi e stelle«."),
                ("Sul quaderno scolastico Damiano aveva fatto errori", ["di scrittura.", "grammaticali."], "A", "»plai station«, »rocstar« – pravopisne napake."),
                ("I Maneskin hanno fatto un lungo periodo di pratica nel mondo dello spettacolo in diverse trasmissioni televisive.", "F",
                 "Bili so v enem talent šovu (X Factor), sicer so igrali na ulici."),
                ("In quale città si sono esibiti i Maneskin all’inizio di carriera?", "A Roma.", "»suonare in giro per la capitale come artisti di strada«."),
                ("Il cantante dei Maneskin fa paura alle madri dei suoi fan per la cattiva influenza sui figli.", "F", "Mame so »stregate dal fascino di Damiano«."),
            ]),
            MIS("Arte: certificato di abbonamento", [
                ("Posso regalare l’abbonamento a un’altra persona.", "V", "Rubrika //Donatore// za naročnino kot darilo."),
                ("Il rinnovo dell’abbonamento è automatico.", "F", "»Per il rinnovo attendere l’apposito avviso di scadenza«."),
                ("Quale dato dell’abbonato non è obbligatorio per fare il certificato?", "L’e-mail.", "Pri e-pošti piše »facoltativo«."),
                ("Arte è una rivista", ["settimanale.", "mensile.", "giornaliera."], "B", "12 številk na leto."),
                ("Quale dei due abbonamenti garantisce maggiore risparmio rispetto al prezzo in edicola?", "Formula fedeltà.",
                 "71 € namesto 120 € (49 € prihranka) proti 41 € namesto 60 €."),
                ("Se voglio pagare l’abbonamento tramite il conto corrente postale devo prima ricevere un documento da parte di Cairo Editore.", "V",
                 "»con il bollettino che mi invierete«."),
                ("Per poter fare l’abbonamento devo avere 18 anni (o più).", "V", "»dichiaro di essere maggiorenne«."),
                ("Il certificato di abbonamento non è valido se non è ___.", "firmato", "Podpis je »obbligatoria«."),
                ("Per autorizzare Cairo Editore a inviarmi materiale pubblicitario basta la mia firma sul certificato.", "F",
                 "Za promocijska sporočila je treba posebej označiti »Sì«."),
            ], navodilo="Leggete attentamente il testo. Segnate se l’affermazione è vera (V) o falsa (F), rispondete con risposte brevi, cerchiate la "
               "risposta giusta oppure completate le frasi."),
        ],
        "B": [
            GL("Carolina, la giovane pastora laureata", [
                ("dopo (1) ___ (prendere) una laurea", "aver preso", "//Dopo// + preteklik nedoločnika."),
                ("(2) ___ (dedicarsi) alla pastorizia", "si è dedicata", "Povratni glagol, passato prossimo, ž. sp."),
                ("Ha aperto la sua azienda nel 2015 (3) ___ (cominciare) con 40 pecore", "cominciando", "Gerundij."),
                ("La passione poi l’(4) ___ (spingere) a sostenere ulteriori studi", "ha spinta", "Zaimek //l’// (= //la//) pred deležnikom → //spinta//."),
                ("i lavori di ristrutturazione … (5) ___ (iniziare)", "sono iniziati", "//Iniziare// brez predmeta z //essere//, m. sp. množ."),
                ("la sua attività di agriturismo (6) ___ (inaugurare) nell’agosto del 2020", "è stata inaugurata", "Trpnik."),
                ("Mi auguro che la transumanza (7) ___ (potere) contribuire", "possa", "//Mi auguro che// + congiuntivo presente."),
                ("la prima ondata di Covid-19 (8) ___ (rendere) più difficile", "ha reso", "Passato prossimo."),
                ("in futuro la giovane imprenditrice (9) ___ (tenere) anche dei corsi", "terrà", "Futuro semplice (nepravilni)."),
                ("Doti, senza le quali la giovane non (10) ___ (riuscire) a realizzare il suo sogno", "sarebbe riuscita",
                 "Neresnični pogoj v preteklosti → condizionale passato."),
            ]),
            VRZ("Il Bosco Verticale: una casa per gli alberi abitata dagli uomini", [
                ("nel quartiere (1) ___ (Milano) di Porta Nuova", "milanese", "Pridevnik."),
                ("ed è facilmente (2) ___ (riconoscere) anche a distanza", "riconoscibile", "Pridevnik na //-ibile//."),
                ("ha … attirato interesse e (3) ___ (curioso)", "curiosità", "Samostalnik."),
                ("di 80 metri e 112 metri di (4) ___ (alto)", "altezza", "Samostalnik: višina."),
                ("non riflette né amplifica i raggi (5) ___ (sole)", "solari", "Pridevnik m. sp. množ."),
                ("senza effetti (6) ___ (danno) per l’ambiente", "dannosi", "Pridevnik m. sp. množ."),
                ("I (7) ___ (concorrere) vengono giudicati", "concorrenti", "Samostalnik: tekmeci."),
                ("espressione del bisogno (8) ___ (uomo) di contatto con la natura", "umano", "Pridevnik: človeška potreba."),
            ], vrsta="lessico"),
            VRZ("Perché il gatto raccoglie la coda davanti alle zampe", [
                ("Abbiamo imparato ad interpretare quasi tutto dei (1) ___ amici gatti.", "nostri", "Svojilni pridevnik za //noi//."),
                ("La (2) ___ comunicazione non verbale per noi è molto chiara.", "loro", "Njihova (mačja) komunikacija."),
                ("Vi siete mai chiesti perché (3) ___ fa?", "lo", "//Lo fa// = to naredi."),
                ("con la coda alta e dritta (4) ___ sta dicendo che è contento", "ci", "Nam sporoča: dajalnik //ci//."),
                ("qualcosa ha attratto la (5) ___ attenzione", "sua", "Svojilni pridevnik ž. sp."),
                ("vuole far___ (6) le feste", "gli", "//Fare le feste a qualcuno// → //fargli le feste//."),
                ("si appresta ad attaccar___ (7)", "la", "Napasti jo (//la preda//)."),
                ("attorciglia la coda intorno a (8) ___ stesso", "se", "//Sé stesso// (povratni zaimek)."),
            ], vrsta="zaimki", navodilo="Completate il seguente testo inserendo in ogni spazio vuoto una sola parola mancante (aggettivo possessivo o pronome personale).",
               poglavja=["zaimki_it", "samostalnik_pridevnik_it"]),
        ],
    },
    2: {
        "A": [ARENA],
        "B": [
            MIS("Quaranta anni senza John Lennon", [
                ("Chapman confessa il delitto subito dopo l’uccisione di Lennon.", "V", "»I just shot John Lennon.«"),
                ("Lennon appartiene alla generazione che combatteva ___.", "la violenza", "Generacija, ki je rasla z »ideali di non violenza«."),
                ("In quale parte del giorno è avvenuta la sparatoria?", "Di notte.", "»La notte dell’8 dicembre«, okoli 22.50."),
                ("Il palazzo in cui abitava J. Lennon con la moglie si trova sulla ___ strada.", "settantaduesima", "»sulla settantaduesima strada«."),
                ("Quel giorno J. Lennon era uscito con la moglie per un servizio fotografico.", "F", "Fotografinja je prišla k njima domov."),
                ("Nella foto di Annie Leibovitz Lennon è ritratto senza vestiti.", "V", "»completamente nudo in posizione fetale«."),
                ("A che ora è morto Lennon?", "Alle 23.15.", "»dichiarato morto alle 23 e 15«."),
                ("In un’intervista Lennon aveva dichiarato che la morte non lo spaventava.", "V", "»Non ho paura di morire.«"),
                ("Chapman è stato liberato dopo 40 anni di carcere.", "F", "Leta 2020 so mu pogojni izpust zavrnili že enajstič."),
                ("Chapman ha sparato a Lennon perché",
                 ["era invidioso del successo del cantante.", "in passato aveva litigato con il cantante.", "si era sentito offeso dalle parole del cantante."], "C",
                 "Kot gorečega kristjana ga je prizadela izjava, da je Bog le koncept."),
            ]),
        ],
    },
    3: [
        PIS("Lettera di reclamo", "Hai prenotato un corso di lingua italiana con questo programma: 30 ore di lezione a settimana, dal lunedì al venerdì, "
            "9.00–12.00 e 15.00–18.00, da 4 a 12 studenti per classe, età minima 18 anni, livello B1, escursioni nel fine settimana.\n\nQuando inizi il "
            "corso, scopri che in classe ci sono 20 studenti, tutti molto più giovani e che durante la lezione c’è sempre tanta confusione. Tu non sei "
            "contento/a di questa situazione. In più sei stato/a informato/a dagli altri studenti che l’escursione prevista per sabato è stata cancellata.\n\n"
            "Scrivi dunque una lettera al responsabile in segreteria, il signor Daniele Marzi, in cui:", [
                "spieghi perché non sei contento/a",
                "dici che cosa ti aspettavi dal corso",
                "proponi una soluzione alle difficoltà in cui ti trovi",
                "chiedi informazioni sulle attività alternative per sabato",
            ], "120–150", [
                "## Načrt",
                ("Nagovor: //Gentile signor Marzi,// – vikanje.", "Formalna pritožba."),
                ("Nezadovoljstvo: 20 učencev namesto največ 12, mlajši od 18 let, hrup.", "Primerjaj s programom."),
                ("Pričakovanja: //Mi aspettavo che le classi fossero piccole …//", "Congiuntivo imperfetto po preteklem glagolu."),
                ("Predlog: premestitev v drugo skupino ali delno vračilo.", "//Le chiederei di …//"),
                ("Vprašanje o sobotni dejavnosti in pozdrav: //Distinti saluti//.", "Preštej besede (120–150)."),
            ], 15),
        TEMA("Scrivi un tema di 220–250 parole, scegliendo uno dei seguenti titoli:", [
            "**La mia materia preferita a scuola** – Parla della tua materia preferita a scuola: che cosa ti piace di più e chi o cosa ti ha fatto "
            "innamorare di questa materia? Quale ruolo ha svolto il professore/la professoressa che l’ha insegnata? Ora che stai per uscire dal liceo, "
            "intendi coltivarla in futuro e proseguire su questa strada?",
            "**La libertà di espressione nell’era dei social network** – Qual è, secondo te, il limite che separa il diritto a manifestare liberamente "
            "il proprio pensiero e il discorso d’odio (hate speech)? Perché i messaggi di odio sono così frequenti sui social e come combattere questo fenomeno?",
        ], "220–250", [
            "## Načrt (tema 1, najljubši predmet)",
            ("Uvod: kateri predmet in kdaj si ga vzljubil.", "Kratko."),
            ("Kaj ti je všeč: vsebine, način dela, konkretni primeri.", "Prvo vprašanje."),
            ("Vloga profesorja: kako je predaval, kaj te je navdušilo.", "Imperfetto za opis."),
            ("Prihodnost: študij ali hobi (//vorrei iscrivermi a …//).", "Zadnje vprašanje."),
            ("Sklep.", "Preštej besede (220–250)."),
        ], 20),
    ],
}

VR = {
    1: {
        "A": [
            MIS("Caserta: le arance della Reggia diventano marmellate", [
                ("Casa Lorena è un progetto molto positivo perché da una parte riesce a sfruttare al meglio ___ del luogo e dall’altra protegge i diritti "
                 "delle donne prendendosi cura anche ___.", "le eccellenze … dell’ambiente",
                 "»coniuga la tutela dei diritti femminili e dell’ambiente con la valorizzazione delle eccellenze locali«. Vsak del 1 točka."),
                ("Casa Lorena è", ["un’impresa sociale.", "una cooperativa locale di femministe.", "un’azienda privata.", "un’associazione di vittime della mafia."], "A",
                 "ONLUS je neprofitna organizacija družbene koristi."),
                ("Quale significato spiega meglio la parola ghiotto che sta alla base di ghiottoneria?", ["curioso", "eccitante", "avido", "goloso"], "D",
                 "//Ghiotto// = sladkosned, //ghiottonerie// = dobrote."),
                ("Le donne che aderiscono all’iniziativa di Casa Lorena sono vittime ___.", "della violenza domestica", "»sfuggite alla violenza domestica«."),
                ("Chi ha messo a disposizione di Casa Lorena l’utilizzo della sede della sua attività?", "Lo stato.",
                 "Stavba je zaplenjena mafiji in je postala državna last."),
                ("Quali beni vengono sequestrati alla mafia e consegnati ai cittadini italiani?", "Immobili e aziende.", "»tra cui immobili e aziende«."),
                ("Con quale espressione viene definita la mafia?", "Criminalità organizzata.", "»un edificio confiscato alla criminalità organizzata«."),
                ("Oltre a dare una nuova occasione di vita alle donne, l’iniziativa … ha avuto un’altra ottima idea per ottenere la materia prima. Quale?",
                 "Recuperare le arance inutilizzate della Reggia di Caserta.", "»recuperare le arance inutilizzate della Reggia«."),
                ("Quale sarebbe stato il destino della materia prima usata per le marmellate se Casa Lorena non avesse lanciato quest’iniziativa?",
                 ["Sarebbe stata raccolta e venduta al mercato.", "Sarebbe stata distrutta sul posto.", "Sarebbe stata consegnata alle aziende dei rifiuti.",
                  "Sarebbe stata confiscata e distribuita sul territorio."], "C",
                 "»solitamente assegnata allo smaltimento oneroso« – plačljivi odvoz odpadkov."),
                ("Chi raccoglie la frutta per le marmellate?", "Le donne e i due giardinieri.", "»con l’aiuto di due giardinieri professionisti«."),
                ("Al momento le donne che producono la marmellata fanno un lavoro di volontariato.", "F", "»regolarmente assunte con un contratto di lavoro dipendente«."),
                ("Oltre a essere traumatizzate …, le donne fanno difficoltà a trovare un impiego perché molte di loro ___.", "non sono istruite",
                 "»a causa della scarsa scolarizzazione«."),
                ("Prima di entrare in un rapporto professionale con le donne, Casa Lorena le aiuta offrendo loro un periodo di addestramento pratico pagato.", "V",
                 "»tirocini formativi … borse lavoro, prima di procedere con l’assunzione«."),
                ("Quale altra attività ha organizzato Casa Lorena per aiutare economicamente le donne?", "Servizio di catering.", "»un servizio di catering«."),
                ("Da cosa è stato ostacolato il lavoro delle donne di Casa Lorena?", "Dall’emergenza sanitaria di Covid-19.", "Epidemija je zmanjšala število dejavnosti."),
            ], tocke=[2] + [1] * 14),
            MIS("Caserta: etichetta della marmellata", [
                ("provenienza della materia prima: ___ (località)", "Caserta.", "Pomaranče iz vrtov kraljeve palače v Caserti."),
                ("ingredienti: ___", "zucchero, arance, pectina, succo di limone", "Potrebne so vse štiri sestavine."),
                ("modalità di acquisto:", ["spaccio aziendale", "sito del produttore", "aziende e negozi locali"], "B",
                 "»un sistema di ordinazioni online sul nostro e-commerce«; neposredna prodaja je šele načrt."),
                ("produzione mensile: ___ (quantità di confezioni)", "500 (barattoli)", "»500 barattoli nel solo dicembre«."),
                ("prodotto:", ["annuale", "stagionale"], "B", "»le piante fruttificano solo durante questo periodo dell’anno«."),
            ], navodilo="Completate l’etichetta delle marmellate. Rispondete con risposte brevi o cerchiate la risposta giusta."),
            AB("La parola «diritto»", {
                "A": "Michael Jackson acquistò … i diritti d’autore per le canzoni dei Beatles. // … hanno eliminato i diritti d’asta sulle vendite online.",
                "B": "Il ballerino stava diritto come un palo. // Stai diritto mentre mangi!",
                "C": "Vada sempre diritto e arriverà alla stazione. // L’ho messo là diritto, sullo scaffale.",
                "D": "Tutti i lavoratori hanno il diritto alla paga e alle ferie. // I diritti fondamentali dell’uomo …",
                "E": "La ricerca sui fondamenti del diritto europeo … // La definizione del concetto di diritto …",
                "F": "Dietro la casa si estendeva un viottolo diritto fino al castello. // È bene che l’orlo dei pantaloni sia diritto.",
                "G": "Quando c’è il fratello maggiore, Paolo riga diritto. // Tutti i dipendenti dell’azienda filano diritto …",
            }, [
                ("agg., che procede in linea retta, … che segue un andamento regolare", "F", "Raven puteljček, raven rob hlač."),
                ("agg., posto in piedi o che si leva verticalmente", "B", "Stati pokonci."),
                ("con valore avverbiale, fare il proprio dovere, comportarsi correttamente", "G", "//Rigare/filare diritto// = lepo se vesti."),
                ("sost. m., facoltà, protetta dalla legge, di un determinato comportamento attivo; spesso contrapposto al dovere", "D", "Pravica do plače, temeljne pravice."),
                ("sost. m., compenso che viene dato a enti o privati in corrispettivo della prestazione di un servizio", "A", "Avtorske pravice, dražbene provizije."),
            ], navodilo="La parola diritto viene usata in contesti diversi e ha numerosi significati. Combinate le definizioni nella colonna A con i "
               "rispettivi esempi illustrativi nella colonna B. Attenzione: ci sono più esempi illustrativi che definizioni!", poglavja=["besedisce_it"]),
        ],
        "B": [
            GL("La storia di Mauro Morandi", [
                ("Questa nostra società che non (1) ___ (tenere) conto dell’individuo", "tiene", "Splošna trditev → presente."),
                ("Mario in tutti questi anni non (2) ___ (soffrire) mai di solitudine", "ha sofferto", "Passato prossimo z //in tutti questi anni//."),
                ("Non potevo credere che quel luogo (3) ___ (essere) presto deserto", "sarebbe stato", "Prihodnost v preteklosti → condizionale passato."),
                ("Subito capii di (4) ___ (trovare) la mia Polinesia", "aver trovato", "Preteklik nedoločnika."),
                ("Pur non (5) ___ (avere) alcun contratto", "avendo", "//Pur// + gerundij = čeprav."),
                ("fa in modo che i visitatori non (6) ___ (entrare)", "entrino", "//Fare in modo che// + congiuntivo presente."),
                ("la sua abitazione (7) ___ (arricchirsi) di pannelli solari", "si è arricchita", "Povratni glagol, ž. sp."),
                ("«Non (8) ___ (andarsene) mai", "me ne andrò", "Futuro; //andarsene// v 1. osebi: //me ne andrò//."),
                ("Vorrei che i miei resti (9) ___ (rimanere) sull’isola", "rimanessero", "//Vorrei che// + congiuntivo imperfetto."),
                ("sembra (10) ___ (uscire) dalla penna di Daniel Defoe", "uscita / essere uscita", "Deležnik ali preteklik nedoločnika (//storia//, ž. sp.)."),
            ]),
            VRZ("La nonna della Croce Rossa", [
                ("Alma Procoli Mazza, 92 anni (1) ___ da un mese", "compiuti", "//Anni compiuti// = dopolnjena leta."),
                ("telefoni di ultima (2) ___", "generazione", "//Di ultima generazione// = najnovejši."),
                ("“(3) ___ 30 anni a questa parte sono volontaria", "Da", "//Da … a questa parte// = že … let."),
                ("se ce n’è (4) ___", "bisogno", "//Esserci bisogno// = biti potreba."),
                ("Alma non si è tirata (5) ___", "indietro", "//Tirarsi indietro// = umakniti se."),
                ("ho fatto un (6) ___ di tutto", "po’", "//Un po’ di tutto// = vsega po malem."),
                ("Doti che non (7) ___ mancano", "le", "Ji ne manjkajo: dajalnik //le//."),
                ("A (8) ___ le chiede come fa", "chi", "//A chi// = tistemu, ki."),
                ("Il fisico ha (9) ___ energie ma la testa regge", "poche / scarse / meno", "Nasprotje z //la testa regge//."),
            ], vrsta="besede", navodilo="Inserite negli spazi vuoti una sola parola mancante."),
            MIS("Boris Pahor, lo scrittore che visse due pandemie", [
                ("Parafrasi della prima frase: Boris Pahor è sopravvissuto a ___ tragedie del ’900.", "tutte le",
                 "»Non c’è tragedia … a cui non sia sopravvissuto« = preživel je vse."),
                ("Scrivete in lettere il secolo del ’900. – È il ___ secolo.", "ventesimo", "1900–1999 = 20. stoletje."),
                ("Quali fra le espressioni indicate può sostituire «per aver partecipato» della riga 2?",
                 ["sebbene avesse partecipato", "perché avrebbe partecipato", "perché aveva partecipato", "dato che partecipava"], "C",
                 "Vzrok, dejanje pred deportacijo → trapassato."),
                ("«… che lo colpì dopo l’esperienza dei lager e lo costrinse in sanatorio per oltre un anno» significa che:",
                 ["Dovette trascorrere più di un anno in sanatorio a causa della tubercolosi.",
                  "Dovette trascorrere più di un anno in sanatorio a causa dell’orribile esperienza nel campo di concentramento."], "A",
                 "Osebek obeh glagolov je //tubercolosi//."),
                ("Trascrivete in lettere il numero di persone contagiate dall’influenza spagnola: ___.", "cinquecentomila", "500.000 z besedo."),
                ("Quale aggettivo può essere usato per definire l’età di Boris Pahor:", ["ultracentennale", "ultracentenario", "ultracentenne"], "C",
                 "Za osebo se uporablja //-enne// (kot //novantenne//)."),
                ("Segna la spiegazione che corrisponde al verbo digradare in questo contesto: «una collina che digrada verso il mare aperto»",
                 ["scendere di un grado, di un piano", "spec. di altura o terreno, abbassarsi a poco a poco, con lieve pendenza",
                  "di suoni, colori e sim., scemare d’intensità", "privare qcn. del grado, degradare"], "B", "Gre za pobočje hriba."),
                ("Quale espressione può sostituire da dove (r. 8)?", ["dal quale", "da cui", "da qua"], "B",
                 "Oziralni //da cui// (prostor); //dal quale// bi se moral ujemati s //le pendici// (//dalle quali//)."),
                ("della quale parla ___ (= con affetto)", "affettuosamente", "Prislov na //-mente//."),
            ], navodilo="Seguite le istruzioni, completate opportunamente oppure cerchiate la risposta giusta.", poglavja=["besedisce_it", "zaimki_it"]),
        ],
    },
    2: {
        "A": [ARENA],
        "B": [
            MIS("Quaranta anni senza John Lennon", [
                ("Pochi mesi prima dell’attentato Chapman aveva compiuto 40 anni.", "F", "40 let je dva meseca prej dopolnil Lennon."),
                ("Il disco Imagine, pubblicato da John Lennon, si basava sullo spirito della ___.", "non violenza", "»ideali di non violenza«."),
                ("Dopo una giornata intensa i due coniugi erano usciti per fare due passi nel Central Park.", "F", "Vračala sta se domov po napornem dnevu."),
                ("Quel giorno i due coniugi avevano avuto un servizio fotografico nello studio di A. Leibovitz.", "F", "Fotografinja je prišla k njima domov."),
                ("Chapman ha sparato a Lennon davanti all’ingresso del Palazzo Dakota.", "F",
                 "Streljal je, ko sta Lennon in Yoko že vstopila (»dopo l’ingresso di Lennon e Yoko Ono«)."),
                ("Tra i colpi sparati a Lennon, quello fatale aveva raggiunto ___.", "l’aorta", "»uno gli perforò l’aorta«."),
                ("Prima di svenire Lennon è riuscito a riferire l’accaduto alla guardia di sicurezza.", "V", "Rekel je »I was shot«."),
                ("Dopo la sparatoria Chapman",
                 ["si è nascosto come il protagonista del romanzo di Salinger.", "ha atteso l’arrivo della polizia leggendo un libro.",
                  "si è autodenunciato alla prima pattuglia della polizia."], "B", "Bral je //Il giovane Holden//."),
                ("Nel 2020 lo stato di New York si è espresso ___ alla scarcerazione di Chapman.", "contrario", "Pogojni izpust so zavrnili že enajstič."),
                ("Le parole di Lennon “Dio è solo un concetto”",
                 ["hanno ferito la sensibilità cristiana di Chapman.", "hanno provocato in Chapman la depressione cosmica.",
                  "hanno suscitato in Chapman dubbi sull’esistenza di Dio."], "A", "»da fervente cristiano voleva liberarsi del musicista«."),
            ], navodilo="Nella registrazione sentirete il racconto sulla tragica fine di John Lennon. Segnate se l’affermazione è vera (V) o falsa (F), "
               "completate le frasi oppure cerchiate la risposta giusta."),
        ],
    },
    3: [
        PIS("Commento", "“C’è una strana tendenza dove chi studia e sa le cose è un arrogante, mentre chi l’ha letto 5 minuti su Google è un cittadino "
            "informato.” (Dott. Roberto Burioni)\n\nCommenta la citazione del noto medico virologo italiano, dando esempi concreti a favore o a sfavore "
            "della sua affermazione e, infine, esprimi la tua opinione su questo fenomeno molto diffuso al giorno d’oggi.", [], "150–180", [
                "## Načrt",
                ("Uvod: razloži citat (strokovnjak proti »googlarju«).", "Kratko."),
                ("Primeri: cepljenje med epidemijo, podnebne spremembe, zdravila s spleta.", "Konkretni primeri."),
                ("Zakaj se to dogaja: nezaupanje v institucije, algoritmi, občutek, da je vse dostopno.", "Razlogi."),
                ("Moje mnenje in rešitev: medijska pismenost, preverjanje virov.", "//Secondo me bisognerebbe …//"),
                ("Sklep.", "Preštej besede (150–180)."),
            ], 15),
        TEMA("Scrivi un tema scegliendo uno dei seguenti titoli:\n\nNota: Non scrivere sul libro e sull’autore in generale. I tuoi commenti e "
             "le tue considerazioni si devono riferire al tema proposto.", [
            "**“Volevo festeggiare i miei ventun anni fuori dalla Fortezza, fuori da quella gabbia che si faceva ogni giorno più stretta e soffocante.”** – "
            "Per quali motivi Beatrice chiama la Fortezza “una gabbia” e come mai la vede stringersi sempre di più intorno a lei? Quali desideri nutriva "
            "la ragazza per il proprio futuro e invece come sarà, in realtà?",
            "**Personaggi che più mi hanno colpito** – Descrivi la figura del romanzo che ritieni più positiva e quella che ritieni più negativa fra tutte. "
            "Argomenta la tua scelta attraverso l’illustrazione delle scene che ti sono rimaste più impresse.",
        ], "250–300", [
            "## Načrt (tema 1, Trdnjava kot kletka)",
            ("Uvod: Trdnjava kot kraj revščine, droge in nasilja.", "Navezava na citat."),
            ("Zakaj kletka: družinske razmere, odvisnost, ni dela ne izhoda.", "Konkretni prizori."),
            ("Zakaj se oži: odnos z Alfredom, izgube, vse manj možnosti.", "Razvoj."),
            ("Sanje in resničnost: kaj si je Beatrice želela in kako se konča.", "Zadnje vprašanje."),
            ("Sklep.", "Preštej besede (250–300)."),
        ], 20, delo="Valentina D’Urbano: «Il rumore dei tuoi passi»"),
    ],
}
