# Nemščina, jesenski rok 2021 (M212-251-1-1/2/3 osnovna, M212-252-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M212-251-1-4; razlage so naše.
LETO, ROK = 2021, "jesenski"
DATUM = "četrtek, 26. avgust 2021"
RIC = {
    "OR": {1: "https://www.ric.si/mma/M212-251-1-1.pdf/2022040407574485/?m=1649051864", 2: "https://www.ric.si/mma/M212-251-1-2.pdf/2022040407574416/?m=1649051864", 3: "https://www.ric.si/mma/M212-251-1-3.pdf/2022040407574417/?m=1649051864"},
    "VR": {1: "https://www.ric.si/mma/M212-252-1-1.pdf/2022040407574400/?m=1649051864", 2: "https://www.ric.si/mma/M212-252-1-2.pdf/2022040407574478/?m=1649051864", 3: "https://www.ric.si/mma/M212-252-1-3.pdf/2022040407574427/?m=1649051864"},
    "ocenjevanje": "https://www.ric.si/mma/M212-251-1-4.pdf/2022040407574492/?m=1649051864",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2022040413590278",
}
TOCKE = {("OR", 1): 43, ("OR", 2): 14, ("OR", 3): 37, ("VR", 1): 43, ("VR", 2): 14, ("VR", 3): 39}

LERN = "Last-Minute-Lerntipps: Wie du dir in kurzer Zeit viel merken kannst"
JETLAG = "Wer lange fliegt, kann nach der Landung unter einem Jetlag leiden. Was ist das?"
VIRI = {
    LERN: ("Nach: yaez.de, 2019", "Šest kratkih nasvetov za učenje tik pred testom; vsakemu je treba prirediti naslov A–I."),
    "Ein Lehrer auf Reise": ("Nach: Deutsch Perfekt 4/2019", "Intervju z učiteljem Janom Kammannom, ki je eno leto potoval po domovinah svojih učencev."),
    "Es grünt so grün": ("Nach: Kleine Zeitung, 18. 5. 2019", "Članek o Oslu kot zeleni prestolnici Evrope 2019: avtocesta za čebele, mestna kmetija, energijsko varčne stavbe."),
    "Wie macht man gute Badmintonbälle?": ("Nach: Die Presse 08/2018", "Članek o ročni izdelavi badmintonskih žogic iz gosjega in račjega perja. Besedilo z vrzelmi."),
    "Lehrer bemängeln die Handschrift ihrer Schüler": ("Nach: spiegel.de", "Novica o raziskavi o vse slabši pisavi učencev. Besede v oklepajih so ob vrzelih."),
    JETLAG: ("Nach: Kindernachrichten", "Kratka razlaga časovnega zamika (jetlaga). Vrzeli dopolniš z besedami iz okvirja."),
    "Das anonyme Protokoll: Mein Leben als Pilot": ("Nach: Zeitungsprotokoll",
        "Anonimna izpoved pilota o šolanju, delovnem času, plači in prihodnosti poklica; v vrzeli je treba vstaviti manjkajoče povedi A–I."),
    "Und raus bist du": ("Nach: Süddeutsche Zeitung 98/2019", "Članek o inkluziji otrok s posebnimi potrebami v nemških šolah na primerih Daniela in Tima."),
    "Dinosaurier nicht ausgestorben": ("Nach: Wissensartikel", "Besedilo o tem, da so ptice potomci dinozavrov. Vrzeli dopolniš z besedami iz okvirja."),
    "Die ersten sieben Weltwunder": ("Nach: geo.de (GEOlino)", "Besedilo o seznamih sedmih čudes antičnega sveta; podčrtane dele je treba preoblikovati."),
    "Mehr Mut zu geschlechtergerechter Sprache": ("Nach: Zeitungsartikel", "Članek o raziskavah spolno občutljivega jezika. Besede v oklepajih so ob vrzelih."),
    "Insel St. Helena": ("Nach: dw.com, 2019", "Prispevek o otoku Sveta Helena, zadnji poštni ladji RMS in novem letališču."),
    "Rentner in Deutschland": ("Nach: deutschlandfunk.de, 2019", "Prispevek o upokojencih, ki delajo, na primeru raznašalca časopisov Manfreda Weidemanna."),
}

HELENA = ERG("Insel St. Helena", [
    ("Für die Insel St. Helena war das Schiff RMS in den letzten ___ Jahren sehr wichtig.", "28", "»Was auch immer in den letzten 28 Jahren auf der Insel ankam …«"),
    ("Die Schiffsreise von Kapstadt in Südafrika bis St. Helena dauerte meistens ___.", "5 Tage", "»Fünf Tage dauerte die Passage aus dem südafrikanischen Kapstadt.«"),
    ("Für die Inselbewohner war das Schiff ___ zu der Außenwelt.", "die Verbindung / die Lebensader", "»Die RMS war die Lifeline – die Verbindung der Insel zur Außenwelt.«"),
    ("Heute werden die notwendigen Sachen fürs Leben auf der Insel mit ___ gebracht.", "dem Flugzeug / der Maschine", "Doba poštnih ladij je končana, otok ima letališče."),
    ("Der Terminal des Flughafens ist schön aber ___.", "klein", "»zum kleinen aber schmucken Terminal«."),
    ("Trotz Modernisierung landet auf der Insel ein Flugzeug ___.", "pro Woche", "»landet hier … nur ein Flugzeug pro Woche«."),
    ("Die Inselbewohner verdienen ihr Geld indem sie Fische, Holz und ___ verkaufen.", "Kaffee", "»vom Fischfang, der Holzwirtschaft und dem Kaffeeanbau«."),
], ("Die RMS ist ein königlich britisches ___.", "Postschiff"), navodilo="Ergänzen Sie sinngemäß.")

EMAIL_UVOD = ("Im vorigen Sommer arbeiteten Sie als Freiwillige/Freiwilliger in einem Altersheim. Schreiben Sie Ihrer Freundin Lea nach Wien eine E-Mail, in der Sie:\n\n"
              "Vergessen Sie nicht die Anrede und den Gruß. (An: leamuller@email.at, Betreff: ___)")

OR = {
    1: {
        "A": [
            ZU(LERN, {
                "A": "Lernen mit Freunden", "B": "Entspannung zwischendurch", "C": "Nur zu Hause lernen", "D": "Sich bei den älteren Schülern erkundigen",
                "E": "Das Gelernte täglich durchgehen", "F": "Lernnotizen sichtbar machen", "G": "Handy hilft", "H": "Eltern sollen erklären", "I": "Dem Lehrer genau zuhören",
            }, [
                ("Textteil 1 (Schüler aus höheren Jahrgängen ansprechen)", "D", "Vprašaj starejše učence za njihove stare teste."),
                ("Textteil 2 (die wichtigsten Informationen aufs Smartphone sprechen)", "G", "Telefon pomaga pri ponavljanju na poti."),
                ("Textteil 3 (jeden Tag alles wiederholen)", "E", "Vsak dan ponovi, kar si se naučil."),
                ("Textteil 4 (Lerngruppe, den Eltern alles erklären)", "A", "Učenje z drugimi. H je past: razlagaš ti staršem, ne oni tebi."),
                ("Textteil 5 (die Wohnung mit Lernzetteln bekleben)", "F", "Listki z zapiski po stanovanju."),
                ("Textteil 6 (eine Pause einlegen, am besten draußen)", "B", "Sprostitev vmes. C ne ustreza, ker odstavek svetuje odmor zunaj."),
            ], ("Textteil 0 (Hinweise des Lehrers beachten)", "I"),
               navodilo="Lesen Sie zuerst die Textteile von 1 bis 6. Lesen Sie dann die Überschriften von A bis H und entscheiden Sie, welche Überschrift am besten "
                        "zu welchem Textteil passt. Sie dürfen jede Überschrift nur einmal verwenden. Zwei Überschriften sind zu viel."),
            ERG("Ein Lehrer auf Reise", [
                ("Die größte Überraschung in Iran war für Kammann ___.", "die engagierte Zivilgesellschaft", "»Es gibt aber auch eine sehr engagierte Zivilgesellschaft, was mich sehr überrascht hat.«"),
                ("Die Arbeit der Ghanaer ist laut Kammann mit unserem ___ verbunden.", "Konsum", "»dass die Arbeit der Menschen dort direkt mit unserem Konsum zu tun hat«."),
                ("Die Multikulturalität in seiner Klasse und verschiedene ___ seiner Schüler motivierten den Lehrer Kammann, sich auf Reisen zu machen.", "Denkweisen",
                 "»viel über die Denkweise von Menschen aus anderen Ländern gelernt«."),
                ("Schüler fertigten für seinen Lehrer einen ___ mit Vorschlägen an.", "Reiseführer", "»Ich habe mir Reiseführer von ihnen schreiben lassen.«"),
                ("Wenn Herr Kammann den Schülern über ihre eigene ___ erzählt, sind sie sehr begeistert.", "Heimat", "»Sie freuen sich, wenn sie sehen, dass ich etwas über ihre Heimat weiß.«"),
                ("Momentan reist Herr Kammann nicht, weil er ein ___ bekommen hat.", "Kind / Baby", "»Noch nicht, ich bin Papa geworden.«"),
            ], ("Herr Kammann unterrichtet in einer internationalen ___ in Hamburg.", "Vorbereitungsklasse"),
               navodilo="Ergänzen Sie die Sätze. Die richtigen Lösungen finden Sie nur im Text."),
            RF("Es grünt so grün", [
                ("In Norwegen fahren alle Neuwagen mit Strom.", "F", "»jeder zweite Neuwagen zumindest teilweise elektrisch«."),
                ("In Norwegen gibt es Luftkorridore für die Bienen.", "R", "Oslo je ustvaril »sichere Korridore für die kleinen Bestäuber« (avtocesto za čebele)."),
                ("Der Bauer Capjon erledigt die Arbeit am Bauernhof alleine.", "F", "Pomagajo mu meščani in turisti: »da müssen alle helfen«."),
                ("Im Oslos Stadtzentrum gibt es schon viele Bauernhöfe.", "F", "To je »der erste« mestna kmetija, in to na robu središča."),
                ("Unterhalb des Skulpturenparks befindet sich eine künstliche Felsenklippe, wo Fische leben.", "R", "Umetni podvodni grebeni pod parkom skulptur."),
                ("Restaurants bieten keine heimischen Produkte an.", "F", "Postrežejo samo hrano z oznako »bio« in »regional«."),
            ], ("Oslo wird 2020 die grünste Stadt Europas.", "F"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
        ],
        "B": [
            LU("Wie macht man gute Badmintonbälle?", [
                ("diese / die", "Kazalni zaimek ali člen pred »ultraleichten Badmintonbälle«."),
                ("der", "Oziralni zaimek v imenovalniku: »Jeder, der Badminton spielt«."),
                ("an", "»Es kommt auf etwas an« (odvisno je od)."),
                ("trotz", "»trotz modernster Technik« (kljub)."),
                ("zu", "»es gelingt nicht, … maschinell zu fertigen«."),
                ("werden", "Nedoločnik trpnika: »hergestellt werden müssen«."),
                ("was", "Oziralni zaimek za celo poved: »…, was besondere Fingerfertigkeit verlangt«."),
                ("erreichen / haben", "»eine Geschwindigkeit erreichen«."),
                ("dass", "»Es kommt vor, dass …«."),
                ("sie / diese", "Osebni zaimek za »Bälle«."),
            ], "aus"),
            WB("Lehrer bemängeln die Handschrift ihrer Schüler", [
                ("nicht zufrieden", "Unzufriedenheit", "Samostalnik: »die Unzufriedenheit ist … gewachsen«."),
                ("Fund", "finden", "»…, finden Lehrkräfte bundesweit« (menijo)."),
                ("problematisch", "Probleme", "»Probleme haben, … zu entwickeln«."),
                ("durchschnittlich", "Durchschnitt / Schnitt", "»im Durchschnitt« (povprečno)."),
                ("Definition", "definiert", "Trpnik stanja: »ist … nicht näher definiert«."),
            ], ("Schule", "Schüler"), navodilo="Ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
            LU(JETLAG, [
                ("bekommen", "»Einen Jetlag bekommen die Menschen häufig bei einer Fernreise.«"),
                ("Gegend", "»in eine Gegend mit einer anderen Zeitzone«."),
                ("Landung", "»nach der Landung«."),
                ("desto", "»Je mehr …, desto schwieriger …«."),
                ("bestimmter", "Pridevnik: »ein bestimmter Rhythmus«."),
                ("wenn", "»Der Jetlag tritt auf, wenn …«."),
                ("vor", "Ločljivi »vorkommen«: »So kommt es dann vor, dass …«."),
                ("uns", "Povratni zaimek za »wir«: »weil wir uns hellwach fühlen«."),
                ("unterschiedlich", "Prislov: »brauchen unterschiedlich lang«."),
                ("gewöhnen", "»sich an etwas gewöhnen« (navaditi se)."),
            ], "kommt", navodilo="Setzen Sie die entsprechenden Wörter aus dem Kasten in den unteren Text. Sie können jedes angegebene Wort nur einmal verwenden. "
                                 "Nicht alle Wörter passen in den Text. (Kasten: an, anpassen, bekommen, bestimmter, desto, Gegend, gewöhnen, kommt, Länder, Landung, sich, "
                                 "stimmiger, uns, unterschiedlich, verschiedene, vor, wann, wenn)"),
        ],
    },
    2: {
        "A": [HELENA],
        "B": [
            RF("Rentner in Deutschland", [
                ("Kein Rentner zwischen 65 und 74 braucht einen Zusatzjob.", "F", "Dela »gut 10 % der Rentner zwischen 65 und 74 Jahren«."),
                ("Manfred Weidemann teilt täglich einige hundert Zeitungen aus.", "R", "»einen schweren Anhänger mit einigen hundert Zeitungen«."),
                ("Da er diesen Job schon lange macht, braucht er die Zeitungen nicht mehr zu zählen.", "F", "»zählt ab wie viele Wochenblätter er … braucht«."),
                ("Anfangs machte er diese Arbeit, um einfach nur fit zu bleiben.", "R", "»um ganz einfach von der Couch runter zu kommen. Um mich … zu bewegen.«"),
                ("Auch seine Frau ist Zeitungslieferantin.", "R", "»Auch Weidemanns Frau trägt Zeitungen aus.«"),
                ("Für das monatlich dazu verdiente Geld zahlt Manfred Weidemann keine Steuern.", "F", "»die natürlich versteuert werden müssen«."),
                ("Dieses Jahr macht das Ehepaar eine Reise an die Ostsee.", "F", "»Dieses Jahr wollen wir nach Südfrankreich.«"),
            ], ("Einige Rentner in Deutschland suchen sich im Alter noch eine zusätzliche Arbeit.", "R"),
               navodilo="Markieren Sie in der Tabelle, ob folgende Behauptungen richtig (R) oder falsch (F) sind."),
        ],
    },
    3: [
        PIS("E-Mail", EMAIL_UVOD, [
            "berichten, warum Sie sich für diese Arbeit entschieden,", "beschreiben, was Sie dort alles machten und", "erzählen, welche Auswirkung diese Arbeit auf Sie hatte.",
        ], "120–150", [
            "## Zgradba neformalnega e-sporočila",
            ("Zadeva in nagovor »Liebe Lea,«.", "Tikanje, sproščen slog."),
            ("1. iztočnica: zakaj si se odločil za prostovoljstvo v domu za starejše.", "Preteklik: »Ich habe mich dafür entschieden, weil …«"),
            ("2. iztočnica: kaj si počel (sprehodi, branje, družabne igre, pomoč pri obrokih).", "Konkretni primeri."),
            ("3. iztočnica: kako te je delo spremenilo (potrpežljivost, hvaležnost, nova prijateljstva).", "»Seitdem …«"),
            ("Pozdrav: »Liebe Grüße« in ime.", "120–150 besed."),
        ], 18),
        AUF("Schreiben Sie einen Aufsatz zu einem der beiden Themen. Unterstreichen Sie das gewählte Thema. Drücken Sie Ihre eigene Meinung aus "
            "und führen Sie möglichst viele Beispiele bzw. Argumente an.",
            ["Thema 1: Lohnt sich der Kampf für Klimaschutz?", "Thema 2: Einfluss des Lesens auf unser Leben"], "220–250", [
            "## Načrt",
            ("Uvod: tema in stališče.", "Naslov teme podčrtaj."),
            ("1. tema: ali se boj za podnebje splača (posledice podnebnih sprememb, vloga posameznika in držav, uspehi in neuspehi).", "Primeri ukrepov."),
            ("2. tema: vpliv branja (besedišče, domišljija, empatija, znanje, sprostitev) v času zaslonov.", "Lastne izkušnje z branjem."),
            ("Jedro: 2–3 odstavki z argumenti in primeri; povezovalci.", "Zahtevnejše strukture."),
            ("Sklep: stališče z drugimi besedami.", "220–250 besed."),
        ], 19),
    ],
}

VR = {
    1: {
        "A": [
            ZU("Das anonyme Protokoll: Mein Leben als Pilot", {
                "A": "Wir dürfen acht Stunden vor Dienstbeginn keinen Alkohol mehr trinken.", "B": "Außer fliegen kann man damit nicht viel machen.",
                "C": "Bei manchen Airlines gibt es einen regelrechten Beförderungsstau.",
                "D": "Ohne Job kann man natürlich keine Erfahrung außerhalb von Flugsimulatoren sammeln.", "E": "Der Job ist fordernd und macht Spaß.",
                "F": "Allerdings ist es für Nachwuchspiloten sehr schwierig, aufzusteigen.", "G": "Zwar bekommen Einsteiger manchmal noch ein anständiges Gehalt.",
                "H": "Das liegt an den unregelmäßigen Arbeitszeiten.", "I": "Ein Pilot erzählt, wie das Arbeiten über den Wolken wirklich ist.",
            }, [
                ("Lücke 1 (»Es ist ein Teufelskreis. ___ Als Konsequenz zahlen manche …«)", "D", "Začarani krog: brez službe ni izkušenj, brez izkušenj ni službe."),
                ("Lücke 2 (»Ich sitze oft müde im Cockpit. ___ Mal beginne ich frühmorgens …«)", "H", "Utrujenost pojasni neredni delovni čas."),
                ("Lücke 3 (»So richtig Gas geben konnten wir allerdings nicht. ___ Trotzdem …«)", "A", "Pravilo o alkoholu pojasni, zakaj se niso mogli razživeti."),
                ("Lücke 4 (»… eine Geschichte aus alten Zeiten. ___ Ich kenne jedoch auch Kollegen, die … 1400 Euro …«)", "G",
                 "»Zwar … jedoch«: začetniki včasih še dobijo spodobno plačo, nekateri pa le 1400 evrov."),
                ("Lücke 5 (»Trotz allem ist Pilot immer noch mein Traumberuf. ___ Man arbeitet mit tollen Leuten …«)", "E", "Delo je zahtevno in zabavno."),
                ("Lücke 6 (»Denn die Pilotenausbildung ist eben genau das: eine Ausbildung … ___ Ich würde deshalb … raten, lieber erst zu studieren«)", "B",
                 "S pilotsko izobrazbo razen letenja ne moreš početi veliko, zato najprej študij."),
            ], ("Lücke 0 (Untertitel)", "I"),
               navodilo="Lesen Sie den Text und die Textteile. Entscheiden Sie, welche Textteile von A bis H in die Lücken von 1 bis 6 passen. Zwei Textteile passen nicht."),
            RF("Und raus bist du", [
                ("Daniels Vater erzählt von den Anfangsproblemen in der Grundschule.", "F", "Prvi dve leti je šlo »prima«; težave so prišle pozneje."),
                ("Man rät Daniels Eltern, die Schule zu wechseln.", "R", "»ob die Schule noch der richtige Ort für ihn sei«."),
                ("In Deutschland gibt es keine einheitliche Inklusionspolitik.", "R", "»Jedes Bundesland handhabt die Inklusion auf seine Weise.«"),
                ("Bei der Einschulung der Förderkinder beachtet man immer den Willen der Eltern.", "F", "»Die Realität allerdings sieht oft anders aus.«"),
                ("Tim wurde von der Förderschule abgewiesen, weil er Autist ist.", "F", "Zavrnili so ga, ker je »normal intelligent«."),
                ("Die Schulbegleiter werden für die Arbeit mit Förderkindern geschult.", "F", "»die meisten Schulbegleiter keine spezielle Ausbildung haben«."),
            ], ("Die Behinderten sollen nach der UN-Konvention freien Zugang zu allen Regelschulen haben.", "R"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            FR("Und raus bist du", [
                ("Was erschwert die Inklusion nach der Grundschule?", "Der dichte Lehrplan und die immer wichtigere Peergroup.",
                 "»Der Lehrplan wird dichter und die eigene Peergroup immer wichtiger.«"),
                ("Welche Bedingung stellte der Schulleiter, bevor Tim eine Regelschule besuchen durfte?", "Er braucht einen Schulbegleiter.",
                 "Mesto je obljubil, »wenn Tim von einer Schulbegleitung unterstützt werde«."),
                ("Was erschwert den Sonderpädagogen, eine Beziehung zu einem Förderkind aufzubauen?", "Sie haben zu wenig Zeit, weil sie an mehreren Schulen arbeiten.",
                 "Hitijo od šole do šole, na otroka ostaneta dve, tri ure na teden."),
                ("Welche Folge hat der Mangel an Sonderpädagogen für die Lehrer?", "Sie müssen ihre Aufgaben übernehmen.", "»Auch sie müssen die Aufgaben der Sonderpädagogen übernehmen.«"),
                ("Wie beeinflusst die Anwesenheit der Förderkinder die Gestaltung des Unterrichts?", "Die Lehrer müssen mehrere Niveaus vorbereiten.",
                 "»drei bis vier verschiedene Niveaus vorbereiten«."),
                ("Worauf will der Schulleiter des Alfred-Krupp-Gymnasiums mit dem Ausstieg aus der Inklusion aufmerksam machen?",
                 "Darauf, dass Förderkinder im Unterricht abgehängt werden.", "»Aber im Prinzip sind sie abgehängt.«"),
            ], ("Worüber beschwerte sich Daniels Klassenlehrerin in der Grundschule?", "Dass es ihr nicht mehr gelingt, ihm etwas beizubringen."),
               navodilo="Beantworten Sie die Fragen. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LU("Dinosaurier nicht ausgestorben", [
                ("setzt", "Ločljivi »sich zusammensetzen«: »setzt sich … ein Bild zusammen«."),
                ("unter", "»die Giganten unter ihnen« (med njimi)."),
                ("sucht", "»sucht man … vergeblich« (zaman iščeš)."),
                ("dessen", "Svojilni oziralni zaimek za »Typ« (moški spol): »dessen Ähnlichkeit«."),
                ("etwa", "»Dazu gehören etwa …« (na primer)."),
            ], "von", navodilo="Lesen Sie den Text und ergänzen Sie die Wörter aus dem Kasten. Sie können jedes angegebene Wort nur einmal verwenden. Einige Wörter sind zu viel. "
                               "(Kasten: beispielhafter, darunter, dessen, dieser, etwa, etwas, findet, ihre, setzt, sieht, sucht, unter, von, zwischen, während)"),
            UM("Die ersten sieben Weltwunder", [
                ("weil die Zahl sieben in der Antike als vollkommen galt", "… sieben wunderbare Sehenswürdigkeiten auf, ___.",
                 "denn die Zahl sieben galt in der Antike als vollkommen", "Odvisnik z »weil« zamenjaš s priredjem z »denn«: glagol gre na drugo mesto."),
                ("Es wurden nämlich ständig neue Superbauten fertiggestellt.", "___", "Man stellte nämlich ständig neue Superbauten fertig.",
                 "Trpnik v pretekliku spremeniš v tvornik z »man«."),
                ("Diese Kataloge waren aber natürlich nie lange aktuell, weil Kriege oder Erdbeben …", "Kriege oder Erdbeben zerstörten einige Sehenswürdigkeiten, ___.",
                 "deshalb waren diese Kataloge aber natürlich nie lange aktuell", "Vzrok postane glavni stavek, posledico izraziš z »deshalb/deswegen/darum«."),
                ("gerieten eigentlich bald in Vergessenheit", "Die meisten ___.", "wurden eigentlich bald vergessen",
                 "Glagolsko-imensko zvezo »in Vergessenheit geraten« zamenjaš s trpnikom glagola »vergessen«."),
                ("Doch die Listen selbst blieben … erhalten, obwohl sechs der sieben … längst zerstört sind.", "Sechs der sieben … sind längst zerstört, ___.",
                 "trotzdem blieben die Listen selbst durch die Jahrtausende erhalten", "Dopustni odvisnik z »obwohl« preoblikuješ v priredje s »trotzdem«."),
            ], ("dass er beeindruckende Bauwerke beschreibt", "… auf die Idee kommt, beeindruckende Bauwerke zu beschreiben."),
               navodilo="Lesen Sie den Text und formen Sie die unterstrichenen Satzteile um."),
            WB("Mehr Mut zu geschlechtergerechter Sprache", [
                ("Ergebnis", "ergeben", "Perfekt: »Dies hätten Dutzende Tests ergeben«."),
                ("gesellschaftlich", "Gesellschaft", "»in guter Gesellschaft sein«."),
                ("zehn Jahren", "Jahrzehnten", "»seit drei Jahrzehnten«."),
                ("Tatsache", "tatsächlich", "Prislov: »ob wir tatsächlich auch eine Frau sehen«."),
                ("sich unterscheiden", "unterschiedliche", "Pridevnik: »Völlig unterschiedliche … Tests«."),
                ("Mut", "mutig / mutiger", "Prislov: »Neuerungen mutig ausprobieren«."),
                ("langsamer machen", "verlangsamen", "»den Leseprozess nicht verlangsamen«."),
                ("vorschlagen", "Vorschläge", "»zaghafte Vorschläge«."),
                ("Ideologie", "ideologischen", "Pridevnik v dajalniku: »in dieser aufgeheizten, ideologischen Debatte«."),
                ("untergehen", "Untergang", "»dem Untergang geweiht sein« (obsojen na propad)."),
            ], ("Wissenschaft", "wissenschaftlich"), navodilo="Lesen Sie den Text und ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
        ],
    },
    2: {
        "A": [HELENA],
        "B": [
            FR("Rentner in Deutschland", [
                ("Was ist mit der Zahl der arbeitenden Rentner innerhalb von 10 Jahren passiert?", "Sie hat sich verdoppelt.", "»hat sich die Zahl der arbeitenden Rentner damit verdoppelt«."),
                ("Wie viele Zeitungen teilt Manfred Weidemann jeden Tag aus?", "Einige hundert.", "»einen schweren Anhänger mit einigen hundert Zeitungen«."),
                ("Was war Manfred Weidemann von Beruf?", "Speditionskaufmann.", "»der einstige Speditionskaufmann«."),
                ("Wie sind die Straßen morgens, wenn Manfred Weidemann die Zeitungen austeilt?", "Leer. / Niemand ist unterwegs.",
                 "»außer Weidemann ist an diesem Morgen niemand unterwegs«. »kalt« ali »wolkenlos« ni pravilno, ker opisuje vreme."),
                ("Als was jobbt Manfreds Ehefrau?", "Als Zeitungslieferantin.", "»Auch Weidemanns Frau trägt Zeitungen aus.«"),
                ("Wie viel Zusatzgeld kommt monatlich in die Familienkasse?", "1300 Euro.", "»Zusammen verdienen die beiden so rund 1300 Euro im Monat.«"),
                ("Wo könnten die Weidemanns ohne Zusatzgeld den Urlaub verbringen?", "An der Ostsee.", "Dopust na Baltiku bi zmogla iz pokojnine; Francija je cilj z dodatnim zaslužkom."),
            ], ("Wem schenken die Rentner gerne einige Euros?", "Ihren Enkelkindern."), navodilo="Antworten Sie."),
        ],
    },
    3: [
        PIS("E-Mail", EMAIL_UVOD, [
            "berichten, warum Sie sich für diese Arbeit entschieden,", "beschreiben, was Sie dort alles machten,", "erzählen, welche Auswirkung diese Arbeit auf Sie hatte, und",
            "beschreiben, welche Zukunftspläne bezüglich der freiwilligen Arbeit Sie haben.",
        ], "150–180", [
            "## Zgradba neformalnega e-sporočila",
            ("Zadeva in nagovor »Liebe Lea,«.", "Tikanje."),
            ("1.–3. iztočnica: odločitev, delo v domu, vpliv nate.", "Preteklik in konkretni primeri."),
            ("4. iztočnica: načrti za prostovoljstvo (nadaljevanje, druga organizacija, tujina, študij socialnega dela).", "Prihodnjik ali »Ich habe vor, …«"),
            ("Pozdrav in ime.", "150–180 besed."),
        ], 18),
        AUF("Schreiben Sie einen Aufsatz zu einem der beiden Themen. Unterstreichen Sie das gewählte Thema.", [
            "Thema 1: Beziehungen zwischen den Ehepaaren im Roman",
            "Thema 2: „Wir hatten einen Pakt geschlossen: Lieber nichts wissen voneinander. Und dieser Pakt ist das, was Familien über Generationen zusammenhält. "
            "Wir waren Maskenträger.“ (S. 52)",
        ], "250–300", [
            "## Načrt",
            ("Uvod: avtorica, delo (Milena Michiko Flašar, „Ich nannte ihn Krawatte“), izbrana tema in teza.", "Brez obnove celotne zgodbe."),
            ("1. tema: zakonski pari v romanu (Tetsu in njegova žena, Hirovi starši): molk, pričakovanja, skrivnosti in nežnost.", "Primerjaj vsaj dva para."),
            ("2. tema: »maske« v družini: nič ne vedeti drug o drugem, molk kot dogovor; posledice za Hira in njegove starše.", "Citat postavi v sobesedilo."),
            ("Jedro: 2–3 odstavki z dokazi iz romana.", "Zahtevnejše strukture."),
            ("Sklep: lastno vrednotenje.", "250–300 besed."),
        ], 21, delo="Milena Michiko Flašar: „Ich nannte ihn Krawatte“"),
    ],
}
