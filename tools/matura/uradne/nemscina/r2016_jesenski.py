# Nemščina, jesenski rok 2016 (M162-251-1-1/2/3 osnovna, M162-252-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M162-251-1-4; razlage so naše. Transkripcij posnetkov RIC za ta rok ni objavil,
# zato razlage pri poli 2 izhajajo iz ključa in nalog. Pola 2 ima ta rok dve nalogi po 10 točk.
LETO, ROK = 2016, "jesenski"
DATUM = "petek, 26. avgust 2016"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m162-251-1-1/2017040714244846/?m=1491567848", 2: "https://www.ric.si/mma/m162-251-1-2/2017040714244975/?m=1491567848", 3: "https://www.ric.si/mma/m162-251-1-3/2017040714245012/?m=1491567849"},
    "VR": {1: "https://www.ric.si/mma/m162-252-1-1/2017040714245252/?m=1491567852", 2: "https://www.ric.si/mma/m162-252-1-2/2017040714245328/?m=1491567852", 3: "https://www.ric.si/mma/m162-252-1-3/2017040714245424/?m=1491567853"},
    "ocenjevanje": "https://www.ric.si/mma/m162-251-1-4/2017040714245179/?m=1491567850",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2017041113201414",
}
TOCKE = {("OR", 1): 43, ("OR", 2): 20, ("OR", 3): 30, ("VR", 1): 43, ("VR", 2): 20, ("VR", 3): 30}

VIRI = {
    "Menschen des Monats": ("Nach: Deutsch Perfekt, 2/2009, 3/2010, 8/2006, 11/2006", "Sedem kratkih portretov znanih Nemcev (glasbeniki, športniki, politiki)."),
    "Mobbing? Doch nicht hier!": ("Nach: yaez.de, 1/2011", "Predstavitev zvočne knjige Kirsten Boie o trpinčenju med sošolcema."),
    "Fünflinge": ("Nach: schulspiegel.de, 2011", "Fant pripoveduje, kako je biti peterček. Vrzeli dopolniš z besedami iz okvirja."),
    "Der erste Schritt": ("Nach: Kinder, Jahrgang 30, Nr. 1", "Pismo fanta, ki si ne upa ogovoriti dekleta. Besedilo z vrzelmi."),
    "Ferien auf dem Bauernhof": ("Nach: Kinder, Jahrgang 30, Nr. 4", "Kratko besedilo o počitnicah na kmetiji. Besede v oklepajih so ob vrzelih."),
    "„Die Welt im Wassertropfen sehen“": ("Nach: Deutsch Perfekt, 5/2008", "Intervju s pisateljem Ingom Schulzejem o Rimu, Berlinu in potovanjih."),
    "Schwarz-Weiß-Grün – Das A-B-Tee des Genusses": ("Nach: Body&Mind, 1/2011", "Članek o čaju: izvor besede, učinki na zdravje, pridelava in priprava."),
    "Ein Weekend auf den Skipisten": ("Nach: youpodia.de, 2011", "Kratko besedilo o smučanju v nemškem sredogorju. Vrzeli dopolniš z besedami iz okvirja."),
    "Schüleraustausch – Ein Wunsch vieler Schüler": ("Nach: spiegel.de/schulspiegel, 2011", "Kratko besedilo o izmenjavi dijakov v ZDA. Besede v oklepajih so ob vrzelih."),
    "Millionen tote Fische gefunden!": ("Nach: news4kids.de, 2011", "Novica o množičnem poginu rib v ZDA. Za vsako vrzel izbereš eno od štirih možnosti."),
    "Auf hohem Niveau – Wohnen in Deutschland": ("Slušni posnetek RIC", "Prispevek o tem, kako stanujejo Nemci (najem, lastništvo, stanovanjske skupnosti)."),
    "Eine Schule für den Zirkus": ("Slušni posnetek RIC", "Prispevek o berlinski šoli za artiste in dijakinji Nori."),
}

WOHNEN = RF("Auf hohem Niveau – Wohnen in Deutschland", [
    ("Für die Deutschen ist es wichtig, dass die Wohnung komfortabel ist.", "R", "Ključ: R (»auf hohem Niveau«)."),
    ("Weniger als die Hälfte der Deutschen mieten eine Wohnung.", "F", "Večina Nemcev stanovanje najema (prim. primer 0)."),
    ("Ein Drittel der Deutschen unter 30 lebt in einer Wohngemeinschaft.", "R", "Ključ: R."),
    ("In der größten WG Deutschlands leben 23 Personen.", "R", "Ključ: R."),
    ("In Deutschland gibt es relativ wenige Wohnungsbesitzer.", "R", "Ker večina najema, je lastnikov razmeroma malo."),
    ("Das Angebot der Mietwohnungen ist auf dem Land größer als in der Stadt.", "F", "Ključ: F."),
    ("Sich für eine Immobilie zu verschulden, ist typisch für die Deutschen.", "F", "Ključ: F; Nemci se za nepremičnine neradi zadolžijo."),
    ("Ein Deutscher hat im Durchschnitt 3,1 Räume zum Wohnen.", "F", "Številka v posnetku se nanaša na nekaj drugega (ključ: F)."),
    ("25 Prozent der Deutschen leben in einem Haus mit zehn oder mehr Wohnungen.", "R", "Ključ: R."),
    ("In Dänemark und in den Niederlanden sind die Mieten europaweit am niedrigsten.", "F", "Ključ: F."),
], ("Statt eine Wohnung zu kaufen, mieten die Deutschen lieber.", "R"), navodilo="Markieren Sie in der Tabelle, ob folgende Behauptungen richtig (R) oder falsch (F) sind.")

OR = {
    1: {
        "A": [
            ZU("Menschen des Monats", {
                "A": "Musikalische Ost-West Verbindungen", "B": "Positive Energie für schwere Zeiten", "C": "Ein Song gegen den Krieg",
                "D": "Neue technische Möglichkeiten faszinieren", "E": "Sie ist laut, witzig und erfolgreich", "F": "Keine Möglichkeit das zu tun, was man gut kann",
                "G": "Familie jetzt wichtiger", "H": "Wenn Deutsche spielen, bin ich wichtig", "I": "Ohne Schulabschluss in die Karriere",
            }, [
                ("Text 1 (Nena, „99 Luftballons“)", "C", "»Das naive Friedenslied wurde 1983 zum Welthit.«"),
                ("Text 2 (Xavier Naidoo singt in Imbissbuden)", "B", "»Er will in der aktuellen Wirtschaftskrise den Menschen Mut machen.«"),
                ("Text 3 (Hella von Sinnen)", "E", "Glasen smeh, robat humor, velik uspeh."),
                ("Text 4 (Joachim Löw)", "H", "Selektor reprezentance je najpomembnejši, ko igra Nemčija."),
                ("Text 5 (Franz Beckenbauer)", "G", "Več časa želi posvetiti otrokom."),
                ("Text 6 (Angela Merkels Video-Podcast)", "D", "Kanclerka navdušeno uporablja video podkast."),
            ], ("Text 0 (Nina Hagen)", "A"),
               navodilo="Lesen Sie die Überschriften (A bis I) und entscheiden Sie, welche Überschrift am besten zu welchem Text passt. Sie dürfen jede Überschrift "
                        "nur einmal verwenden. Zwei Überschriften sind zuviel."),
            RF("Mobbing? Doch nicht hier!", [
                ("Kirsten Boie war Opfer einer Mobbingattacke.", "F", "Na temo so jo opozorili otroci in njihovi prijatelji."),
                ("Karls Eltern wollen, dass er und Niklas Freunde werden.", "F", "To želi učiteljica."),
                ("Am Anfang arbeiten Niklas und Karl zusammen für die Schule.", "R", "Skupaj pripravita referat iz zgodovine."),
                ("Zuerst gefällt es Niklas, dass Karl ihn besucht.", "R", "»es macht ihn ein wenig stolz, als dieser mit zu ihm nach Hause kommt«."),
                ("Die Lehrerin glaubt von Anfang an, dass Niklas Probleme mit Karl hat.", "F", "Učiteljica ima vse za plod domišljije."),
                ("Nach einiger Zeit beginnen die Eltern Niklas zu glauben.", "R", "Ko ga pretepejo in se začne telefonsko nadlegovanje, ga podprejo."),
            ], ("Jeder deutsche Schüler war schon einmal Opfer einer Mobbingattacke.", "F"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            FR("Mobbing? Doch nicht hier!", [
                ("Wann mischt sich die Polizei in Mobbing-Attacken ein?", "In härteren Fällen.", "»die Polizei kann erst in härteren Fällen eingreifen«."),
                ("Welche Beziehung hat Niklas am Anfang zu Karl?", "Er bewundert ihn.", "»Anfangs bewundert Niklas Karl.«"),
                ("Wie verhalten sich die Eltern von Niklas zuerst, wenn er Hilfe braucht?", "Sie glauben ihm kein Wort.", "»glauben sie ihm zuerst kein Wort«."),
                ("Wie endet die Freundschaft von Karl und Niklas?", "Ohne Happy-End. / Ohne Problemlösung.", "»endet ohne Happy-End oder mögliche Problemlösung«."),
                ("Wie lange dauert das Hörbuch?", "100 Minuten.", "Dve zgoščenki, 100 minut."),
                ("Wie ist die Stimmung im Hörbuch?", "Spannend. / Dramatisch.", "»die Atmosphäre ist spannend«."),
            ], ("Wie heißt die Autorin des Hörbuches?", "Kirsten Boie."), navodilo="Beantworten Sie kurz die folgenden Fragen. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LU("Fünflinge", [
                ("Wunder", "»Es ist ein Wunder, dass …«."),
                ("Geburt", "»Unsere Geburt hat Schlagzeilen gemacht.«"),
                ("früh", "»drei Monate zu früh«."),
                ("erfahren", "»Als meine Mutter erfahren hat, dass …«."),
                ("sich", "»sich freuen«."),
                ("verzweifelt", "»ein bisschen verzweifelt« (obupana)."),
                ("trotzdem", "»Viel verdient er nicht, trotzdem muss es … reichen.«"),
                ("großes", "»ein großes Haus« (srednji spol)."),
                ("alle", "»dass wir alle gleich aussehen«."),
                ("uns", "»Keiner von uns«."),
            ], "zu", navodilo="Setzen Sie die entsprechenden Wörter aus dem Kasten in den Text. Sie können jedes angegebene Wort nur einmal verwenden. Nicht alle Wörter "
                              "passen in den Text. (Kasten: früh, schönen, sich, trotzdem, uns, erfahren, erwarten, Geburt, Wunder, aber, Geschichten, großes, jeder, "
                              "verzweifelt, alle, zu)"),
            LU("Der erste Schritt", [
                ("würde / möchte", "Želja: »ich würde diesen Tag gerne … verbringen«."),
                ("das / welches", "Oziralni zaimek za »das Mädchen«."),
                ("die", "»in die gleiche Schule gehen«."),
                ("als", "Primerjava: »jünger als ich«."),
                ("in", "»sich in jemanden verknallen« (zatreskati se)."),
                ("zu", "»den Mut, mit ihr zu sprechen«."),
                ("mich", "»sich vorstellen« (predstaviti se)."),
                ("wenn", "»jedes Mal, wenn …«."),
                ("um", "Namen: »um sie kennenzulernen«."),
                ("für", "»Danke für …«."),
            ], "hat", navodilo="Lesen Sie den folgenden Text und ergänzen Sie sinngemäß."),
            WB("Ferien auf dem Bauernhof", [
                ("möglich", "Möglichkeit", "»die billigste Möglichkeit, Urlaub zu machen«."),
                ("Erlebnis", "erleben", "Nedoločnik: »kann … erleben«."),
                ("neu", "Neues", "Posamostaljen pridevnik: »viel Neues«."),
                ("Werbung", "werben", "»Die Inhaber … werben heute im Internet«."),
                ("Veränderung", "verändert", "Perfekt: »hat sich nicht verändert«."),
            ], ("vergehen", "Vergangenheit"), navodilo="Ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
        ],
    },
    2: {
        "A": [WOHNEN],
        "B": [
            ERG("Eine Schule für den Zirkus", [
                ("Das tägliche Training dauert ___ Stunden.", "drei / 3", "Trening traja tri ure na dan."),
                ("In zwei Jahren wartet auf Nora ___.", "das Abitur", "Čez dve leti jo čaka matura."),
                ("Zwischen dem Vor- und Nachmittagstraining hat sie ___.", "Unterricht / Schule", "Vmes ima pouk."),
                ("Nora mag die ___ und geistige Anstrengung.", "körperliche", "Telesni in umski napor."),
                ("Sie ist mit ihren Eltern nur in den ___ zusammen.", "Ferien", "Starše vidi le med počitnicami."),
                ("Trotz ___ ist sie froh die Artistenschule besuchen zu können.", "Heimwehs", "»trotz« + rodilnik: »trotz des Heimwehs«."),
                ("Schon mit sieben Jahren machte sie bei einem ___ mit.", "Kinderzirkus", "Kot deklica je sodelovala v otroškem cirkusu."),
                ("Nora sagt, dass es nur wenige Artisten gibt, die mit dem Luftring ___.", "arbeiten / trainieren", "Z zračnim obročem dela le malo artistov."),
                ("Sie hat wenig Interesse für Clowns und ___.", "Tiere", "Klovni in živali je ne zanimajo."),
                ("Das Publikum findet einen Artisten ___, wenn er einzigartig ist.", "sympathisch", "Ključ: sympathisch."),
            ], ("Die Schüler einer speziellen Berliner Schule trainieren jeden Tag für ein ___ als Artist.", "Leben"), navodilo="Ergänzen Sie sinngemäß."),
        ],
    },
    3: [
        PIS("Bewerbung", "Sie möchten im Sommer einen Zeichenkurs in Deutschland besuchen. In der Zeitung Delo haben Sie eine Stipendienausschreibung des Deutschen "
            "Austauschdienstes (DAAD) gelesen. Schreiben Sie eine Bewerbung an den DAAD, in der Sie:\n\n"
            "Ihre Adresse: Peter/Petra Smrekar, Jana Husa 1, SI-1000 Ljubljana. Adresse des Empfängers: DAAD, Kennedyallee 50, D-53175 Bonn. "
            "Vergessen Sie bitte nicht Anrede und Gruß.", [
            "Ihren Bildungsweg und Ihre Sprachkenntnisse beschreiben,", "den Wunsch äußern, wo und wann Sie den Kurs besuchen möchten,",
            "begründen, warum Sie den Kurs besuchen möchten.",
        ], "120–150", [
            "## Zgradba prošnje (uradno pismo)",
            ("Naslova pošiljatelja in prejemnika, kraj in datum, zadeva (»Bewerbung um ein Stipendium«).", "Oblika uradnega pisma."),
            ("Nagovor »Sehr geehrte Damen und Herren,«.", "Uradni slog."),
            ("1. iztočnica: šolanje in znanje jezikov.", "»Ich besuche das Gymnasium in …«"),
            ("2.–3. iztočnica: kje in kdaj bi obiskoval tečaj ter zakaj (risanje kot hobi, načrti za študij).", "»Ich würde gern …«"),
            ("Pozdrav »Mit freundlichen Grüßen« in podpis.", "120–150 besed."),
        ], 12),
        AUF("Schreiben Sie einen Aufsatz zu einem der beiden Themen. Unterstreichen Sie das gewählte Thema. Drücken Sie Ihre eigene Meinung aus "
            "und führen Sie möglichst viele Beispiele bzw. Argumente an.", ["Thema 1: Wie wichtig ist Sport heute?", "Thema 2: Kunst öffnet Grenzen"], "220–250", [
            "## Načrt",
            ("Uvod: tema in stališče.", "Naslov teme podčrtaj."),
            ("1. tema: šport za zdravje, druženje in poklic; pretiravanje, doping, komercializacija.", "Primeri."),
            ("2. tema: glasba, film in slikarstvo povezujejo ljudi različnih jezikov in kultur.", "Primeri umetnikov ali festivalov."),
            ("Jedro: 2–3 odstavki z argumenti in primeri; povezovalci.", "Zahtevnejše strukture."),
            ("Sklep: stališče z drugimi besedami.", "220–250 besed."),
        ], 18),
    ],
}

VR = {
    1: {
        "A": [
            ZU("„Die Welt im Wassertropfen sehen“", {
                "A": "Könnten Sie sich vorstellen, wieder in Ihrer alten Heimat zu arbeiten?", "B": "Dürfen Ihre Leser nun auf einen Rom-Roman oder ein römisches Tagebuch hoffen?",
                "C": "In den letzten Jahren haben Sie viel von der Welt gesehen. Wie hat das Ihren Blick auf die Heimat geändert?",
                "D": "Ihr Roman Neue Leben ist ins Italienische übersetzt worden. Warum interessieren sich die Italiener für Geschichte aus der Deutschen Wendezeit?",
                "E": "Fast ein Jahr waren Sie als Stipendiat in der Villa Massimo. Was nehmen Sie aus dieser Zeit mit?",
                "F": "Wie sehr beeinflusst Sie noch heute Ihre Kindheit und Jugend in Ost-Deutschland?",
                "G": "Welche Veränderungen sind Ihnen seit Ihrer Rückkehr aus Rom besonders aufgefallen?",
                "H": "Welche Rolle spielen Schriftsteller heute in den politischen Diskussionen?", "I": "Wie verstehen Sie die Nostalgie vieler Menschen in Ost-Deutschland?",
            }, [
                ("Antwort 1 (Es war ein Traum … Park … Zitrone im Garten)", "E", "Spomini na bivanje v vili Massimo."),
                ("Antwort 2 (ein kleines Werk mit kürzeren Erzählungen)", "B", "Odgovor na vprašanje o »rimski« knjigi."),
                ("Antwort 3 (Geburtsstunde unserer heutigen Welt, Berlino)", "D", "Zakaj Italijane zanima nemška »Wende«."),
                ("Antwort 4 (Hier ist es viel leiser …)", "G", "Razlike po vrnitvi iz Rima."),
                ("Antwort 5 (Mit jeder neuen Erfahrung …)", "C", "Potovanja izostrijo pogled na domovino."),
                ("Antwort 6 (eine gewisse Unabhängigkeit … grundsätzliche Fragen)", "H", "Vloga pisateljev v družbenih razpravah. F in I sta pasti: o otroštvu in nostalgiji ne govori."),
            ], ("Antwort 0 (Dresden … freiwillig würde ich nie zurückgehen)", "A"),
               navodilo="Lesen Sie die Fragen (A bis I) und entscheiden Sie, welche Frage am besten zu welcher Antwort passt. Sie dürfen jede Frage nur einmal verwenden. "
                        "Zwei Fragen sind zuviel."),
            RF("Schwarz-Weiß-Grün – Das A-B-Tee des Genusses", [
                ("Nach Untersuchungen der Brüder Grimm ist das Wort Tee deutscher Abstammung.", "F", "Prevzeto je iz nizozemskega »te«."),
                ("Vor dem 18. Jahrhundert verwendete man das Wort Tee nur für die schwarze Variante.", "R", "Šele od 18. stoletja tudi za poparke drugih rastlin."),
                ("Wer Tee trinkt, kann die Knochenstruktur verbessern.", "R", "Vsebuje snovi za »die Knochensubstanz aufzubauen«."),
                ("Lässt man den Tee mehr als fünf Minuten ziehen, verursacht es Nervosität.", "F", "Po petih minutah čaj pomirja."),
                ("Schwarzer Tee am Abend macht uns nicht unbedingt munter.", "R", "»führt also nicht notgedrungen dazu, dass man senkrecht im Bett sitzt«."),
                ("Heute gibt es weltweit drei meistverkaufte Teesorten.", "R", "Ceylon, Darjeeling in Assam."),
            ], ("Teetrinken ist immer ein Genuss.", "F"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            FR("Schwarz-Weiß-Grün – Das A-B-Tee des Genusses", [
                ("Mit welcher Naturerscheinung wird Tee verglichen?", "Mit dem Sonnenaufgang.", "»golden wie der Sonnenaufgang«."),
                ("Welche Wirkung hat Tee auf den Blutdruck?", "Er senkt den Blutdruck.", "»senkt außerdem den Blutdruck«."),
                ("Warum wirkt Tee nach drei Minuten Ziehzeit nicht aufregend?", "Der Tanin bremst die Koffeinaufnahme.", "Tanin zavira vsrkavanje kofeina."),
                ("Welches Anbaugebiet ist Europa am nächsten?", "Die Türkei.", "Črnomorska obala Turčije."),
                ("Was machen Teeverkäufer, um eine gute Teequalität zu sichern?", "Sie verteilen Broschüren mit Regeln zum Teetrinken.", "»Zlata pravila«, »sedem načel« …"),
                ("Warum schmeckt der Tee in England so gut?", "Weil das Trinkwasser weich ist.", "»die unerreichte Weichheit englischen Trinkwassers«."),
            ], ("Was kann Teetrinken auslösen?", "Glücksgefühle."), navodilo="Beantworten Sie kurz die folgenden Fragen. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LU("Ein Weekend auf den Skipisten", [
                ("man", "»kann man auch positiv nutzen«."),
                ("am", "»am Wochenende«."),
                ("dicke", "»Eine dicke Schneedecke«."),
                ("als", "»mehr als 100 Lifte«."),
                ("Langläufer", "»Loipen für Langläufer« (tekači na smučeh)."),
                ("stehen", "»zur Verfügung stehen«."),
                ("Anfängern", "»Anfängern auf die Spur helfen« (dajalnik množine)."),
                ("befahrbar", "»die Skipisten sind befahrbar« (prevozne)."),
                ("Gedanken", "»etwas in Gedanken haben« (imeti v mislih)."),
                ("Nähe", "»in der Nähe« (v bližini)."),
            ], "eisige", navodilo="Setzen Sie die entsprechenden Wörter aus dem Kasten in den Text. Sie können jedes angegebene Wort nur einmal verwenden. Nicht alle Wörter "
                                  "passen in den Text. (Kasten: befahrbar, Nähe, stehen, Langläufer, angezeigt, dicke, Gedanken, wie, man, Anfängern, als, eisige, am, den, "
                                  "liegen, Fortgeschrittenen)"),
            WB("Schüleraustausch – Ein Wunsch vieler Schüler", [
                ("Ziel einer Reise", "Reiseziel", "Zloženka."),
                ("Amerika", "amerikanischen", "Pridevnik po »einer«: »an einer amerikanischen Schule«."),
                ("sich vorbereiten", "Vorbereitungen", "»die Vorbereitungen beginnen«."),
                ("Gunst", "günstige", "»günstige Flugverbindungen«."),
                ("nicht zufrieden sein", "Unzufriedenheit", "Samostalnik z »Un-« in »-heit«."),
            ], ("Jahr in der Schule", "Schuljahr"), navodilo="Ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
            LMC("Millionen tote Fische gefunden!", [
                (["werden", "geworden", "wurden", "worden"], "D", "Perfekt trpnika: »sind … gefunden worden«."),
                (["an das", "für das", "daran", "dafür"], "C", "»schuld sein an« → »für schuldig daran halten«."),
                (["der", "den", "die", "dem"], "B", "»in den USA« (dajalnik množine)."),
                (["Plätze", "Stätten", "Stellen", "Städte"], "C", "»an verschiedenen Stellen« (na različnih mestih)."),
                (["tot", "toter", "tote", "toten"], "D", "Šibka končnica po »der«: »der toten Fische«."),
                (["ihr", "seinen", "ihren", "sein"], "C", "»für ihren Tod« (njihovo, tožilnik moškega spola)."),
                (["der", "ein", "einer", "einen"], "B", "»herrscht ein strenger Winter« (imenovalnik)."),
                (["gefundenen", "findenden", "findende", "gefundene"], "A", "Pretekli deležnik s šibko končnico: »Die gefundenen Fischarten«."),
                (["verleben", "überleben", "beleben", "erleben"], "B", "»überleben« (preživeti)."),
                (["waren", "haben", "sind", "wurden"], "B", "Perfekt s »haben«: »haben … zu Tode erschreckt«."),
            ], (["Vögel", "Vögeln", "Vogels", "Vogel"], "A"),
               navodilo="Lesen Sie den folgenden Text und markieren Sie für jede Lücke den Buchstaben (A, B, C oder D) mit der richtigen Lösung. Nur eine Antwort ist richtig."),
        ],
    },
    2: {
        "A": [WOHNEN],
        "B": [
            FR("Eine Schule für den Zirkus", [
                ("Wie lange dauert Noras tägliches Training?", "Drei Stunden.", "Številka iz posnetka."),
                ("Was wird sie in zwei Jahren machen?", "Das Abitur.", "Maturo."),
                ("Wo verbringt Nora die Zeit zwischen dem Vor- und Nachmittagstraining?", "In der Schule. / Beim Unterricht.", "Vmes ima pouk."),
                ("Wann kann sie ihre Familie sehen?", "In den Ferien.", "Le med počitnicami."),
                ("Ab welchem Lebensalter darf man die meisten Zirkusschulen besuchen?", "Ab 18 Jahren.", "Berlinska šola je izjema."),
                ("Wo machte Nora schon als kleines Mädchen mit?", "Bei einem Kinderzirkus.", "Pri sedmih letih."),
                ("Wie soll ein Artist sein?", "Ein Kämpfer.", "Ključ: »Ein Kämpfer«."),
                ("Welche Zirkusnummern interessieren sie nicht so sehr?", "Tiere und Clowns.", "Navesti moraš oboje."),
                ("Wie sieht sie sich?", "Als Künstlerin.", "Vidi se kot umetnica."),
                ("Wann ist sie nicht mehr nervös?", "Nach dem Auftritt.", "Trema mine po nastopu."),
            ], ("Wo befindet sich die Schule für Artisten?", "In Berlin."), navodilo="Antworten Sie kurz."),
        ],
    },
    3: [
        PIS("Bewerbung", "Sie möchten im Sommer einen Zeichenkurs in Deutschland besuchen. In der Zeitung Delo haben Sie eine Stipendienausschreibung des Deutschen "
            "Austauschdienstes (DAAD) gelesen. Schreiben Sie eine Bewerbung an den DAAD, in der Sie:\n\n"
            "Ihre Adresse: Peter/Petra Smrekar, Jana Husa 1, SI-1000 Ljubljana. Adresse des Empfängers: DAAD, Kennedyallee 50, D-53175 Bonn. "
            "Vergessen Sie bitte nicht Anrede und Gruß.", [
            "Ihren Bildungsweg und Ihre Sprachkenntnisse beschreiben,", "den Wunsch äußern, wo und wann Sie den Kurs besuchen möchten,",
            "begründen, warum Sie den Kurs besuchen möchten,", "argumentieren, warum gerade Sie das Stipendium bekommen sollten.",
        ], "150–180", [
            "## Zgradba prošnje (uradno pismo)",
            ("Naslova, kraj in datum, zadeva, nagovor.", "Oblika uradnega pisma."),
            ("1.–3. iztočnica: šolanje in jeziki; kje in kdaj; zakaj tečaj.", "Vsaki iztočnici svoj odstavek."),
            ("4. iztočnica: zakaj si prav ti pravi kandidat (nagrade, motivacija, finančni razlogi).", "»Ich bin überzeugt, dass …«"),
            ("Pozdrav in podpis.", "150–180 besed."),
        ], 12),
        AUF("Schreiben Sie einen Aufsatz zum folgenden Thema.",
            ["Wie beeinflussten die Großmutter und die Mutter die Persönlichkeit der Erzählerin? Worin unterscheidet sich ihr Einfluss?"], "250–300", [
            "## Načrt",
            ("Uvod: avtorica, delo (Birgit Vanderbeke, „Geld oder Leben“) in teza.", "To leto je bila tema ena sama."),
            ("Jedro: vpliv babice in vpliv matere na pripovedovalko; katere vrednote ji je dala vsaka.", "Navezuj se na konkretne prizore iz dela."),
            ("Primerjava obeh vplivov in kaj od tega pripovedovalka sprejme.", "Dokazi iz besedila."),
            ("Sklep: lastno vrednotenje.", "250–300 besed."),
        ], 18, delo="Birgit Vanderbeke: „Geld oder Leben“"),
    ],
}
