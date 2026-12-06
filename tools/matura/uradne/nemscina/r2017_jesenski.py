# Nemščina, jesenski rok 2017 (M172-251-1-1/2/3 osnovna, M172-252-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M172-251-1-4; razlage so naše. Transkripcij posnetkov RIC za ta rok ni objavil,
# zato razlage pri poli 2 izhajajo iz ključa in nalog.
LETO, ROK = 2017, "jesenski"
DATUM = "sobota, 26. avgust 2017"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m172-251-1-1/2018040610451622/?m=1523004194", 2: "https://www.ric.si/mma/m172-251-1-2/2018040610451799/?m=1523004195", 3: "https://www.ric.si/mma/m172-251-1-3/2018040610451889/?m=1523004196"},
    "VR": {1: "https://www.ric.si/mma/m172-252-1-1/2018040610452032/?m=1523004198", 2: "https://www.ric.si/mma/m172-252-1-2/2018040610452167/?m=1523004199", 3: "https://www.ric.si/mma/m172-252-1-3/2018040610452273/?m=1523004200"},
    "ocenjevanje": "https://www.ric.si/mma/m172-251-1-4/2018040610451968/?m=1523004197",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2018041008420764",
}
TOCKE = {("OR", 1): 43, ("OR", 2): 12, ("OR", 3): 30, ("VR", 1): 43, ("VR", 2): 12, ("VR", 3): 30}

VIRI = {
    "Lernen mal ganz praktisch: Auf der Suche nach Gold in alten Handys": ("Nach: wissen.de, 2015", "Članek o šolskem laboratoriju, kjer dijaki razstavljajo stare telefone in spoznavajo recikliranje."),
    "Projekt Welt-Raum voll im Gange": ("Nach: dw.de, 2015", "Intervju s študentko, ki je s sošolci začela projekt druženja z begunci."),
    "Valentinstag: Romantik, Kitsch oder Kommerz?": ("Nach: Schuss, Vol. 44, Februar 2014", "Kratko besedilo o valentinovem v Nemčiji. Besede v oklepajih so ob vrzelih."),
    "Warum leuchten Katzenaugen im Dunkeln?": ("Nach: wissen.de, 2014", "Poljudno besedilo o tem, zakaj mačje oči v temi svetijo. Besedilo z vrzelmi."),
    "Kinderrechte": ("Nach: schule-bw.de, 2014", "Novica o Nobelovi nagradi za mir Malali Yousafzai in Kailashu Satyarthiju. Za vsako vrzel izbereš eno od štirih možnosti."),
    "Feiern und nicht vergessen": ("Nach: dw.de, 2014", "Komentar o praznovanju 25. obletnice padca berlinskega zidu."),
    "Wir haben es satt!": ("Nach: dw.de, 2014", "Članek o protestu proti velikim farmam in poceni mesu ter o organizatorju Jochnu Fritzu."),
    "Hausarbeit früher und heute": ("Nach: paradisi.de, 2014", "Kratko besedilo o delitvi gospodinjskih opravil. Besedilo z vrzelmi."),
    "Bahnstreik beendet: Nacht des Stillstands, Tag der Verspätungen": ("Nach: spiegel.de, 2014", "Novica o koncu stavke strojevodij; podčrtane dele je treba preoblikovati."),
    "Verdrecktes Wasser in China": ("Nach: spiegel.de, 2014", "Novica o onesnaženih vodah na Kitajskem. Besede v oklepajih so ob vrzelih."),
    "Kids und Smartphones": ("Slušni posnetek RIC", "Prispevek o raziskavi, kako otroci uporabljajo pametne telefone in splet."),
    "Eine besondere Schulkantine": ("Slušni posnetek RIC", "Prispevek o münchenski gimnaziji, kjer dijaki sami kuhajo kosilo."),
}

KIDS = RF("Kids und Smartphones", [
    ("Die deutsche Kids-Verbraucher-Analyse untersuchte nur die Bedeutung des Lesens.", "F", "Raziskava je zajela tudi telefone, tablice in splet."),
    ("Die meisten deutschen Kinder haben schon ein eigenes Tablet.", "F", "Ključ: F."),
    ("Mit zehn Jahren ist man alt genug für eine sichere Internetnutzung.", "R", "Ključ: R."),
    ("Die Hälfte der Kinder ist täglich online, um auch Hausaufgaben zu machen.", "R", "Ključ: R."),
    ("Die Eltern kontrollieren die Internetnutzung der Kinder sehr wenig.", "F", "Ključ: F; starši rabo spleta nadzorujejo."),
    ("Viele der befragten Kinder informieren sich per Handy über Wetter und Nachrichten.", "F", "Ključ: F."),
], ("Bücher sind bei den Kindern immer noch sehr beliebt.", "R"), navodilo="Markieren Sie in der Tabelle, ob folgende Behauptungen richtig (R) oder falsch (F) sind.")

OR = {
    1: {
        "A": [
            RF("Lernen mal ganz praktisch: Auf der Suche nach Gold in alten Handys", [
                ("Das Schülerlabor SAM fördert die Wiedergewinnung von Rohstoffen in Handys.", "R", "Pokazati želijo, da je treba surovine vrniti v krogotok."),
                ("Im Labor erfährt man, wie man mit Röntgenstrahlen umgeht.", "F", "Rentgenske žarke le uporabljajo za iskanje podrobnosti; o ravnanju z njimi se ne učijo."),
                ("Die Experimente motivieren die Lernenden ökologisch zu handeln.", "R", "Telefone vrnejo v recikliranje in razmišljajo o svoji potrošnji."),
                ("Handyrecycling ist eine wichtige Kampagne in ganz Deutschland.", "F", "Kampanja poteka »im Saarland«."),
                ("Im Labor bereiten die Schüler das Unterrichtsmaterial für die Kampagnenseite vor.", "F", "Gradivo si s strani le ogledajo in prenesejo."),
                ("Durch die Arbeit im Labor verbinden die Schüler die Theorie mit der Praxis.", "R", "»So erhalten sie einen praktischen Bezug zur Theorie.«"),
            ], ("Handyrecycling bedeutet viel Arbeit.", "R"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            FR("Projekt Welt-Raum voll im Gange", [
                ("Was bieten Studierende den Flüchtlingen an?", "Begegnungen. / Freundschaft.", "»das, was wir am besten geben können, Begegnungen sind«."),
                ("Wie reagierten die Heimbewohner zuerst auf die Versprechen?", "Skeptisch.", "»Am Anfang waren alle etwas skeptisch.«"),
                ("Wie oft treffen sich Studierende mit Bewohnern zum Sporttreiben?", "Zweimal in der Woche.", "»Wir spielen zwei Mal die Woche Fußball.«"),
                ("Wie lernen Studierende Fremdsprachen von Asylanten?", "In Sprachtandems.", "»wir treffen uns für unsere Sprachtandems«."),
                ("Wie sollen sich Asylanten im Projekt Welt-Raum fühlen?", "Auf Augenhöhe. / Gleichberechtigt.", "»Begegnungen auf Augenhöhe«, ne projekt pomoči."),
                ("Warum haben Asylheimbewohner mehr Zeit für Begegnungen als Studenten?", "Weil sie nicht arbeiten dürfen.", "»Als Flüchtling darf man ja nicht arbeiten.«"),
            ], ("Seit wann läuft das Projekt Welt-Raum?", "Seit Anfang 2014."), navodilo="Beantworten Sie kurz die Fragen. Die richtigen Lösungen finden Sie nur im Text."),
            ERG("Projekt Welt-Raum voll im Gange", [
                ("Für die Asylanten sorgt die Organisation ___.", "Deutsches Rotes Kreuz", "Za domove skrbita socialna delavca Rdečega križa."),
                ("Die Asylbewerber in Friedrichshafen brauchen von Studenten keine ___ Hilfe.", "materielle", "»dass es nicht an materiellen Dingen fehlt«."),
                ("Bewohner des Asylhauses sind gewöhnt daran, dass Leute viel ___ und ihr Wort später nicht halten.", "versprechen / versprachen", "»die irgendwas versprochen und nicht gehalten haben«."),
                ("Asylanten und Studenten besuchten im Sommer viele Feste und machten einen Ausflug zum ___.", "Bodensee", "»sind an den Bodensee gefahren«."),
                ("Melanie lernt mit einem Syrier ___ Sprache.", "die arabische", "S Hassanom se pogovarja v arabščini."),
                ("Melanie hat ___, wenn sie zu einem Treffen nicht kommen kann.", "ein schlechtes Gewissen", "»Oft habe ich ein schlechtes Gewissen, wenn ich wieder absagen muss.«"),
            ], ("Im Projekt Welt-Raum helfen ___ den Flüchtlingen.", "Studierende"), navodilo="Ergänzen Sie die Sätze. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            WB("Valentinstag: Romantik, Kitsch oder Kommerz?", [
                ("halb", "Hälfte", "»etwa die Hälfte der Deutschen«."),
                ("populär", "populärer", "»immer populärer« (vse bolj priljubljen)."),
                ("Geschenk", "schenkte / geschenkt hat", "Glagol v pretekliku: »der Verliebten Blumen … schenkte«."),
                ("lieben", "Liebe", "»mit der Liebe zu tun haben«."),
                ("Jahr", "jährlich", "Prislov: »jährlich ausgegeben«."),
            ], ("Romantik", "romantisches"), navodilo="Lesen Sie den Text und ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
            LU("Warum leuchten Katzenaugen im Dunkeln?", [
                ("ein", "»ein grünes Augenpaar funkelt«."),
                ("bei", "»so wie bei den Reflektoren«."),
                ("genannt", "Trpnik: »die … ‚Katzenaugen‘ genannt werden«."),
                ("die", "Oziralni zaimek za »eine Schicht«."),
                ("dass / damit", "»dafür ausgerüstet, dass …«."),
                ("weil / da", "Vzrok: »weil Katzen meist in der Nacht jagen«."),
                ("Tiere", "»Auch andere Tiere wie Hunde, Rehe oder Igel«."),
                ("deshalb / deswegen / darum / also", "Posledica; glagol sledi takoj: »deshalb brauchen wir …«."),
                ("zu", "Nedoločnik z »zu«: »Umrisse zu erkennen«."),
                ("Hilfe", "»mit Hilfe« + rodilnik (s pomočjo)."),
            ], "Trotzdem", navodilo="Lesen Sie den Text und ergänzen Sie sinngemäß."),
            LMC("Kinderrechte", [
                (["sind", "wären", "werden", "würden"], "A", "Perfekt trpnika: »sind … ausgezeichnet worden«."),
                (["angeht", "behandelt", "geht", "handelt"], "D", "»Es handelt sich um« (gre za)."),
                (["jüngste", "jüngsten", "jüngere", "jüngeren"], "A", "Presežnik po »die«: »die jüngste Person«."),
                (["geahnt", "geehrt", "geerbt", "geirrt"], "B", "»mit dem Preis geehrt werden« (počaščen)."),
                (["bevor", "für", "vor", "seit"], "C", "»vor zwei Jahren« (pred)."),
                (["darauf", "dafür", "darum", "darüber"], "B", "»sich für etwas einsetzen« → »sich dafür einsetzen, dass …«."),
                (["Zwischen", "Inzwischen", "Während", "Wenn"], "B", "»Inzwischen lebt sie …« (medtem)."),
                (["würde", "wurde", "war", "wäre"], "A", "Konjunktiv II za željo: »Sie würde gerne … zurückkehren«."),
                (["bemüht", "befindet", "besorgt", "bespricht"], "A", "»sich bemühen um« (prizadevati si)."),
                (["einzig", "einzeln", "einig", "einige"], "C", "»sich einig sein« (biti enotnega mnenja)."),
            ], (["das", "den", "der", "die"], "D"),
               navodilo="Lesen Sie den Text und markieren Sie für jede Lücke den Buchstaben (A, B, C oder D) mit der richtigen Lösung. Nur eine Antwort ist richtig."),
        ],
    },
    2: {
        "A": [KIDS],
        "B": [
            ERG("Eine besondere Schulkantine", [
                ("Viele deutsche Schüler essen in der Schule, weil der Unterricht bis ___ dauert.", "nachmittags / (spät) nachmittags / Nachmittag", "Pouk traja do popoldneva (celodnevne šole)."),
                ("Am Luisengymnasium gibt es seit ___ ein interessantes Kochprojekt.", "2011", "Letnica iz posnetka."),
                ("Das Geld für das Kochprojekt bekommt die Schule durch ___.", "Essensverkauf / den Essensverkauf", "Šola hrano prodaja."),
                ("Die meisten Schüler kennen neben Blumenkohl nur noch ___.", "Karotten", "Otroci slabo poznajo zelenjavo."),
                ("Durch das Kochen lernen die Schüler auch die ___ kennen.", "Zutaten / Lebensmittel", "Spoznajo sestavine."),
                ("Stephan Jäger weiß, dass viele Kinder zu Hause ___ Speisen essen.", "aufgewärmte / ungesunde / Fast-Food", "Doma pogosto jedo pogreto ali nezdravo hrano."),
            ], ("Auf dem Luisengymnasium in ___ kochen die Schüler selbst ihr Essen.", "München"), navodilo="Ergänzen Sie sinngemäß."),
        ],
    },
    3: [
        PIS("E-Mail", "Sie sind Tadej/Tadeja Murn und machen beim Projekt „Schulen und Schüler in Europa“ mit. Die Schülerin Andreja Müller sammelt E-Mails von "
            "Projektteilnehmern. Schicken Sie ihr eine E-Mail. Schreiben Sie etwas zu allen drei Punkten:\n\nVergessen Sie bitte nicht Anrede und Gruß.", [
            "Beschreiben Sie ein Ereignis aus Ihrer Schulzeit.", "Wie sehen Sie die Beziehungen in der Schule?", "Was würden Sie an Ihrer Schule verändern?",
        ], "120–150", [
            "## Zgradba e-sporočila",
            ("Zadeva in nagovor (»Liebe Andreja,«); kratko se predstavi.", "Neformalni slog."),
            ("1. iztočnica: dogodek iz šolskih let (izlet, tekmovanje, prireditev).", "Preteklik."),
            ("2. iztočnica: odnosi med dijaki in z učitelji.", "Sedanjik, mnenje."),
            ("3. iztočnica: kaj bi v šoli spremenil.", "Konjunktiv II: »Ich würde …«"),
            ("Pozdrav in ime.", "120–150 besed."),
        ], 12),
        AUF("Schreiben Sie einen Aufsatz zu einem der beiden Themen. Unterstreichen Sie das gewählte Thema. Drücken Sie Ihre eigene Meinung aus "
            "und führen Sie möglichst viele Beispiele bzw. Argumente an.",
            ["Thema 1: Sich anpassen oder die Welt verändern?", "Thema 2: Reisen kostet Geld, doch man sieht die Welt."], "220–250", [
            "## Načrt",
            ("Uvod: tema in stališče.", "Naslov teme podčrtaj."),
            ("1. tema: kdaj se prilagoditi in kdaj se upreti; primeri ljudi, ki so svet spremenili.", "Primeri."),
            ("2. tema: kaj prinaša potovanje (izkušnje, jeziki, strpnost) in kako potovati poceni.", "Lastna izkušnja."),
            ("Jedro: 2–3 odstavki z argumenti in primeri; povezovalci.", "Zahtevnejše strukture."),
            ("Sklep: stališče z drugimi besedami.", "220–250 besed."),
        ], 18),
    ],
}

VR = {
    1: {
        "A": [
            RF("Feiern und nicht vergessen", [
                ("Am Gedenktag, dem 9. November 2014, konnten die Berliner ihre Alltagseinkäufe erledigen.", "R", "Trgovine so ta dan izjemoma odprli."),
                ("Die Besucher waren von 7000 Straßenleuchten fasziniert.", "F", "Šlo je za 7000 belih balonov ob nekdanjem zidu."),
                ("Viele Berliner verglichen an diesem Tag die Gegenwart mit der Vergangenheit.", "R", "»besprachen Berliner miteinander die Unterschiede zwischen damals und heute«."),
                ("In der Kapelle an der Bernauer Straße versammelten sich Jugendliche aus ganz Deutschland.", "F", "Bogoslužje v kapeli ni bilo odprto za mimoidoče; mladi so bili v Mauerparku."),
                ("Brennende Kerzen erinnerten an die Ermordung der Juden.", "R", "Sveče ob »Stolpersteinen« spominjajo na judovske žrtve."),
                ("Der 9. November ist ein arbeitsfreier Tag in Deutschland.", "F", "Dela prost praznik je 3. oktober."),
            ], ("Am 9. November gedenken die Deutschen des Mauerfalls.", "R"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            FR("Wir haben es satt!", [
                ("Wie konnte Jochen Fritz die Landwirtschaft verändern?", "Durch das Studium der Agrarwissenschaften.", "»Nur so konnte er die Landwirtschaft verändern.«"),
                ("Wen beriet er?", "Die Biobauern.", "»Er arbeitete als Berater für Biobauern.«"),
                ("Welche Folgen hatte die Massentierhaltung für Umwelt in Haßleben?", "Verseuchung durch Güllereste, Antibiotika und Hormone.", "Tla so še danes onesnažena."),
                ("Was muss den Schweinen ohne Rücksicht auf Kosten gesichert werden?", "Mehr Platz. / Artgerechte Haltung.", "»auch wenn das mehr kostet«."),
                ("Wozu sind Verbraucher in der Zukunft bereit?", "Für Qualität mehr zu bezahlen. / Fleischkonsum zu reduzieren.", "Organizatorji opažajo oba trenda."),
                ("Wovon hängt die Teilnahme an der Demo ab?", "Vom Wetter.", "Ob lepem vremenu pride več ljudi."),
            ], ("Wo findet die Demonstration gegen Billigfleisch und Hunger statt?", "In Berlin."),
               navodilo="Beantworten Sie kurz die Fragen. Die richtigen Lösungen finden Sie nur im Text."),
            ERG("Wir haben es satt!", [
                ("Den Verbrauchern wird auf der Agrar-Leistungsschau kein ___ Bild der Landwirtschaft gezeigt.", "reales / wahres / echtes", "»aber die Realität dem Verbraucher nicht gezeigt wird«."),
                ("Auf dem Frühstücksteller von Fritz gibt es nur eine Wurstsorte, die eine ___ für ihre Qualität erhielt.", "Auszeichnung", "»für beste Fleischqualität ausgezeichnet«."),
                ("In der Tierfabrik in Haßleben darf man jetzt höchstens ___ Schweine halten.", "36.000", "Po protestih so dovolili 36.000 prašičev."),
                ("Wegen zu intensiver Industrialisierung verschwinden kleinere ___.", "Höfe / Bauernhöfe", "»Höfesterben«."),
                ("Fritz warnt vor einer ___ von Fleisch und zu niedrigen Preisen.", "Überproduktion", "»eine dauerhafte Überproduktion an Schweinen«."),
                ("Die Mitglieder des Netzwerks „Wir haben es satt“ glauben, dass es höchste Zeit für eine ___ ist.", "Agrarwende", "»Die Mitglieder fordern eine Agrarwende.«"),
            ], ("Auf der Demonstration erwartet man ___ Teilnehmer.", "30.000"), navodilo="Ergänzen Sie die Sätze. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LU("Hausarbeit früher und heute", [
                ("brachte", "»das Geld nach Hause bringen«; preteklik."),
                ("kümmerte", "»sich um etwas kümmern«; preteklik."),
                ("sowohl", "»sowohl … als auch«."),
                ("hätte", "Konjunktiv II v pogojni povedi: »Bliebe …, so hätte sie …«."),
                ("an", "»von Anfang an«."),
            ], "es", navodilo="Lesen Sie den Text und ergänzen Sie sinngemäß."),
            UM("Bahnstreik beendet: Nacht des Stillstands, Tag der Verspätungen", [
                ("nach Beendigung des Streiks", "Einschränkungen im Bahnverkehr gibt es auch, ___.", "nachdem der Streik beendet wurde / nachdem man den Streik beendet hat",
                 "Predložno zvezo razvežeš v časovni odvisnik z »nachdem«."),
                ("Die Auswirkungen sind … zu spüren.", "Die Auswirkungen ___ mindestens noch bis zum Mittag spüren.", "kann man / lassen sich",
                 "»sein + zu« izraža možnost; nadomestiš ga z »können« ali »sich lassen«."),
                ("muss … gerechnet werden", "Im Fernverkehr ___ weiterhin mit Ausfällen und Verspätungen ___.", "muss man … rechnen / ist … zu rechnen",
                 "Trpnik z naklonom spremeniš v tvornik z »man« ali v »sein + zu«."),
                ("Die Fahrgäste … waren gut vorbereitet, weil er frühzeitig angekündigt wurde.", "Der Streik wurde frühzeitig angekündigt, ___.",
                 "deshalb waren die Fahrgäste in Hamburg gut auf den Streik vorbereitet", "Vzrok postane glavni stavek, posledica sledi z »deshalb/darum/deswegen«."),
                ("einiger von den Streiks betroffenen Reisender", "Der Ärger einiger Reisender, ___, richtete sich …", "die von den Streiks betroffen waren",
                 "Deležniški prilastek razvežeš v oziralni odvisnik."),
            ], ("Bis Mittag wird es weiter zu Beeinträchtigungen kommen, warnt der Konzern.", "Der Konzern warnt, dass es bis Mittag weiter zu Beeinträchtigungen kommen wird."),
               navodilo="Lesen Sie den Text und formen Sie die unterstrichenen Sätze bzw. Satzteile um."),
            WB("Verdrecktes Wasser in China", [
                ("ausstoßen", "Ausstoß", "»der Ausstoß von Ammoniumstickstoff« (izpust)."),
                ("Senkung", "gesenkt", "Trpnik: »gesenkt werden«."),
                ("zurückgehen", "Rückgang", "»ein Rückgang um zwei Prozent«."),
                ("vergehen", "vergangenen", "»in den vergangenen Jahrzehnten«."),
                ("Gift", "giftige", "»giftige Abfälle«."),
                ("gelten", "galten", "Preteklik množine: »galten 60 Prozent … als …«."),
                ("trinken", "trinkbar", "Pridevnik na »-bar«."),
                ("zunehmen", "zunehmende", "Deležnik kot pridevnik: »die zunehmende Wasserknappheit«."),
                ("vorschreiben", "Vorschriften", "»Dank neuer Vorschriften«."),
                ("hoch", "hohen", "»aufgrund der hohen Luftverschmutzung«."),
            ], ("kämpfen", "Kampf"), navodilo="Lesen Sie den Text und ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
        ],
    },
    2: {
        "A": [KIDS],
        "B": [
            FR("Eine besondere Schulkantine", [
                ("Was war der Grund für die Entwicklung der Schulkantinen in Deutschland?", "Die Einführung der Ganztagsschulen.", "Pouk traja do popoldneva."),
                ("Seit wann gibt es das Kochprojekt in den Schulen?", "Seit 2011.", "Letnica iz posnetka."),
                ("Wen musste man für den Projektstart besonders stark motivieren?", "Die Politik. / Die Eltern.", "Ključ sprejme politike ali starše."),
                ("Auf welche Weise bekommt das Gymnasium Geld für das Kochprojekt?", "Durch den Verkauf des Essens.", "Šola hrano prodaja."),
                ("Was können Schülerinnen und Schüler durch ihre Teilnahme am Projekt lernen?", "Gesundes Essen selbst zu kochen. / Zutaten.", "Spoznajo sestavine in zdravo kuhanje."),
                ("Welche Nahrungsmittel kennen die deutschen Kinder besonders schlecht?", "Gemüse.", "Poznajo le cvetačo in korenje."),
            ], ("In welcher Stadt ist die Schule, wo die Schüler selbst ihr Essen kochen?", "In München."), navodilo="Antworten Sie kurz."),
        ],
    },
    3: [
        PIS("E-Mail an die Redaktion", "Sie sind Tadej/Tadeja Murn und haben in einer deutschen Zeitschrift gelesen, dass sich einige Schulexperten für die Abschaffung der Noten "
            "einsetzen. Schreiben Sie an die Redaktion eine E-Mail mit folgenden Inhaltspunkten:\n\nVergessen Sie bitte nicht Anrede und Gruß.", [
            "Welche Rolle spielen die Schulnoten für Sie persönlich?", "Was würde passieren, wenn man die Schulnoten abschaffen würde?",
            "Welche Verbesserungsvorschläge haben Sie für die heutigen Schulen?",
        ], "150–180", [
            "## Zgradba pisma uredništvu",
            ("Zadeva, nagovor in sklic na članek.", "Uradni slog."),
            ("1. iztočnica: kaj ti pomenijo ocene (motivacija, pritisk, vpis na fakulteto).", "Osebni primeri."),
            ("2. iztočnica: posledice ukinitve ocen (manj stresa, manj motivacije, opisne ocene).", "Konjunktiv II: »Wenn …, würden …«"),
            ("3. iztočnica: predlogi za boljšo šolo.", "»Man sollte …«"),
            ("Pozdrav in ime.", "150–180 besed."),
        ], 12),
        AUF("Schreiben Sie einen Aufsatz zum folgenden Thema.", ["Das Familienleben der Führungskräfte in der Erzählung „Geld oder Leben“."], "250–300", [
            "## Načrt",
            ("Uvod: avtorica, delo (Birgit Vanderbeke, „Geld oder Leben“) in teza.", "To leto je bila tema ena sama."),
            ("Jedro: kako pripoved prikazuje družinsko življenje vodilnih ljudi (čas, denar, odnosi, otroci).", "Navezuj se na konkretne prizore iz dela."),
            ("Kaj avtorica sporoča o razmerju med kariero in zasebnim življenjem.", "Dokazi iz besedila."),
            ("Sklep: lastno vrednotenje.", "250–300 besed."),
        ], 18, delo="Birgit Vanderbeke: „Geld oder Leben“"),
    ],
}
