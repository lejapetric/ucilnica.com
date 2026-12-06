# Nemščina, spomladanski rok 2020 (M201-251-1-1/2/3 osnovna, M201-252-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M201-251-1-4; razlage so naše.
LETO, ROK = 2020, "spomladanski"
DATUM = "torek, 9. junij 2020"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m201-251-1-1/2020101314524436/?m=1602593564", 2: "https://www.ric.si/mma/m201-251-1-2/2020101314524527/?m=1602593565", 3: "https://www.ric.si/mma/m201-251-1-3/2020101314524607/?m=1602593566"},
    "VR": {1: "https://www.ric.si/mma/m201-252-1-1/2020101314524821/?m=1602593568", 2: "https://www.ric.si/mma/m201-252-1-2/2020101314524932/?m=1602593569", 3: "https://www.ric.si/mma/m201-252-1-3/2020101314525042/?m=1602593570"},
    "ocenjevanje": "https://www.ric.si/mma/m201-251-1-4/2020101314524731/?m=1602593567",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2020101512454670",
}
TOCKE = {("OR", 1): 43, ("OR", 2): 14, ("OR", 3): 37, ("VR", 1): 43, ("VR", 2): 14, ("VR", 3): 39}

VIRI = {
    "Schön, dass Sie da sind!": ("Nach: Deutsch Perfekt, April 2017", "Nasveti za prvi delovni dan v novem podjetju, razdeljeni na šest odstavkov."),
    "Alles ist möglich": ("Nach: Kronen Zeitung, 18. 12. 2018", "Intervju z družino Steingässer, ki je s štirimi otroki potovala po svetu po sledeh podnebnih sprememb."),
    "So macht ihr die Salbeibonbons": ("Nach: geo.de/geolino, 2019", "Recept za žajbljeve bonbone. Vrzeli dopolniš z besedami iz okvirja."),
    "Poetry-Slam": ("Nach: deins!, 9/13", "Kratek članek o mladi pesnici, ki nastopa na slam poeziji. Besedilo z vrzelmi."),
    "Robert Stadlober": ("Nach: Kinder, November 2013", "Kratek portret avstrijskega igralca in glasbenika. Besede v oklepajih so ob vrzelih."),
    "„Die meisten leben nicht auf der Straße“": ("Nach: Presse und Sprache, Februar 2018",
        "Intervju s Thomasom Spechtom o brezdomstvu v Nemčiji, njegovih vzrokih in o tem, komu dati denar."),
    "Wie eine syrische Lehrerin ihren Schulalltag in Fürstenwalde erlebt": ("Nach: spiegel.de, 2019",
        "Reportaža o sirski učiteljici, ki po programu Univerze v Potsdamu poučuje v nemški osnovni šoli."),
    "Das Berufsleben ist ein Spiel": ("Nach: Unicum, 4/2018", "Članek o sinu avtorja igre Catan in družinskem podjetju. Besedilo z vrzelmi."),
    "Louis Braille: Der Junge, der die Blindenschrift erfand": ("Nach: geo.de/geolino, 2019",
        "Zgodba o Louisu Brailleu in nastanku pisave za slepe; podčrtane dele je treba preoblikovati."),
    "Deutschland 2030: Neue Arbeit": ("Nach: Deutsch perfekt, 1/2016", "Kratko besedilo o generaciji Y in delu prihodnosti. Besede v oklepajih so ob vrzelih."),
    "Kaffeepause in Schweden": ("Nach: dw.com, 2019", "Prispevek o švedski kavi in tradiciji odmora »fika«."),
    "Die Neonreklamen in Hongkong": ("Nach: dw.com, 2018", "Prispevek o mojstru neonskih reklam v Hongkongu in o njihovem izginjanju."),
}

NEON = ERG("Die Neonreklamen in Hongkong", [
    ("Von den Kunden bekommt Wu Chi Kai immer eine ___.", "Zeichnung / Vorlage", "»Meine Kunden schicken mir zuerst eine Zeichnung.« »Zeichen« ni sprejeto."),
    ("Der riskante Teil der Arbeit ist das ___ der Röhren.", "Formen / Formung", "»das Formen der Röhren … ist der kniffligste Part«."),
    ("Die fertig geformte Röhre füllt man mit ___.", "Gas / Neon / Argon", "»Sobald die Röhre in Form gebracht ist, wird sie mit Gas gefüllt.« »Glas« ni sprejeto."),
    ("Alle Neonleuchten von Wu Chi Kai sind ___.", "Unikate / unikat", "»Bei allen seinen Werken handelt es sich um Unikate.«"),
    ("In Hongkong gibt es immer weniger Beleuchtungen wegen der strengeren ___.", "Gesetze / Regeln / Verbote", "»dass hier in Hongkong die Gesetze strenger geworden sind«."),
    ("Im Vergleich mit den Neonleuchten sind die LED-Beleuchtungen ___.", "billiger / nicht so elegant",
     "»längst nicht so elegant … aber billiger«. Samo »kleiner« ali »besser« ni sprejeto."),
    ("Ein Vorteil der Neonleuchten ist, dass man sie ___ betrachten kann.", "dreidimensional / 3D / von allen Seiten",
     "»nicht nur von einer, sondern von allen Seiten betrachten«."),
], ("Die Werkstatt von Wu Chi Kai ist ziemlich klein und ___.", "dunkel"), navodilo="Ergänzen Sie sinngemäß.")

OR = {
    1: {
        "A": [
            ZU("Schön, dass Sie da sind!", {
                "A": "Vorsichtig mit Anredeformen!", "B": "Wer macht was in der Firma?", "C": "Keine große Feier am ersten Arbeitstag.",
                "D": "Formelle Kleidung beim Dienstantritt.", "E": "Sich bei der Kommunikation mit den Kollegen zurückhalten.",
                "F": "Bescheidenheit und Feingefühl sind am Anfang gefragt.", "G": "Eigene Ideen sofort durchsetzen.", "H": "Regeln beachten.",
                "I": "Duzen gleich vom Anfang an.", "J": "Großzügig loben.", "K": "Den ersten Eindruck planen.", "L": "Was erwartet einen am ersten Tag?",
            }, [
                ("Textteil 1 (Organigramme, Namen und Arbeitsbereiche)", "B", "Kdo dela kaj: imena in področja sodelavcev si zapomniš vnaprej."),
                ("Textteil 2 (Dresscode, einige Sätze vorbereiten)", "K", "Pripraviš nekaj stavkov za predstavitev, torej načrtuješ prvi vtis. D je past: oblačila so omenjena le mimogrede."),
                ("Textteil 3 (Einstand feiern)", "C", "Zabave ne načrtuj za prve dni."),
                ("Textteil 4 (keine Verbesserungsvorschläge)", "F", "»Mit etwas Zurückhaltung können Sie nichts falsch machen.« G trdi ravno nasprotno."),
                ("Textteil 5 (Einweisung, Regelungen und Formalitäten)", "H", "Spoznaš pravila podjetja (delovni čas, odmori, naprave)."),
                ("Textteil 6 (siezen oder duzen)", "A", "Na začetku raje vikaj. I je past: tikanje le, če ti to povedo."),
            ], ("Textteil 0 (Endlich ist der Moment da)", "L"),
               navodilo="Lesen Sie zuerst die Textteile von 1 bis 6. Lesen Sie dann die Aussagen von A bis K und entscheiden Sie, welche Aussage am besten zu "
                        "welchem Textteil passt. Sie dürfen jede Aussage und jeden Textteil nur einmal verwenden. Einige Aussagen sind zu viel."),
            RF("Alles ist möglich", [
                ("Die Idee für die Reise bekamen die Steingässers im Fernsehen.", "F", "Ideja se je »izlegla iz jajca«: kokoš je pozimi začela valiti."),
                ("Ostgrönland gefiel der Familie am besten.", "R", "»Aber es war die beste Reise von allen.«"),
                ("Die Grönländer befassen sich intensiv mit dem Klimawandel.", "F", "Imajo druge vsakdanje težave, zato podnebne spremembe odrinejo."),
                ("Die Kinder waren zu klein, um die Folgen des Klimawandels zu bemerken.", "F", "Bili so premladi za pogovor o tem, posledice pa so videli sami."),
                ("Seit der Reise ernährt sich die ganze Familie vegan.", "F", "Vegansko se prehranjuje le ena hči."),
                ("Bei der Querung der Alpen waren die Familienverhältnisse angespannt.", "R", "»Natürlich kommt es zu Spannungen.«"),
            ], ("Die Steingässers machten eine Weltreise.", "R"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            FR("Alles ist möglich", [
                ("Warum besucht die Familie Zielorte auf ihrer Weltreise?", "Weil man dort die Spuren des Klimawandels erleben kann. / Weil man dort die Spuren des Klimawandels sieht.",
                 "»Orte …, wo man Spuren des Klimawandels erleben kann«."),
                ("Welche drei Faktoren machten Ostgrönland zur schwierigsten Etappe?", "Keine Infrastruktur, Kälte, schweres Gepäck.",
                 "Skoraj brez cest, do minus 20 stopinj in 150 kilogramov prtljage. Alkoholizem in brezposelnost nista sprejeta."),
                ("Welche Möglichkeiten sehen Grönländer im Klimawandel?", "Geld zu verdienen und finanziell unabhängig zu werden.",
                 "Ko se led stali, postanejo rudna bogastva dostopna."),
                ("Wie gehen die Steingässers mittlerweile mit den Abfällen um?", "Sie versuchen müllfrei zu leben. / Sie versuchen wenig Müll zu produzieren.",
                 "»versuchen wir, unser Zuhause müllfrei zu halten«."),
                ("Was machte auf die Kinder in den Alpen Eindruck?", "Die Gletscherschmelze. / Wo der Gletscher einmal war.", "»von der Gletscherschmelze beeindruckt«."),
                ("Warum musste die Familie die Alpenpässe mehrmals besteigen?", "Wegen des Gepäcks.", "»wegen des vielen Gepäcks drei Mal hochgehen«."),
            ], ("Wozu entschied sich die Familie Steingässer für die Weltreise?", "Um den Klimawandel anschaulich zu machen."),
               navodilo="Beantworten Sie kurz die Fragen. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LU("So macht ihr die Salbeibonbons", [
                ("getrockneten", "Pridevnik v tožilniku: »Wer getrockneten Salbei benutzt«."),
                ("ihn", "Zaimek za »der Salbei« v tožilniku."),
                ("lasst", "Velelnik za »ihr«: »lasst die … Kristalle schmelzen«."),
                ("damit", "Namen: »gut rühren, damit er sich vollständig auflöst«."),
                ("vorsichtig / später", "Prislov ob glagolu »nehmt … den Topf vom Herd«; ključ sprejme obe besedi."),
                ("ergeben", "»Eine Löffelladung soll … ein Bonbon ergeben.«"),
                ("sie", "Zaimek za »die Kleckse« (množina)."),
                ("Kugel", "»zu einer Kugel rollen«."),
                ("verbrennt", "Velelnik za »ihr«: »verbrennt euch … nicht die Finger«."),
                ("länger", "»wartet etwas länger«."),
            ], "Schneidet", navodilo="Setzen Sie die entsprechenden Wörter aus dem Kasten in den Text. Sie können jedes angegebene Wort nur einmal verwenden. "
                                     "Nicht alle Wörter passen in den Text. (Kasten: süchtig, sie, beendet, bisher, damit, ergeben, Feuer, gerieben, getrockneten, Kugel, "
                                     "länger, lasst, Schneidet, später, trocken, verbrennt, vorsichtig, ihn, lässt, begeben)"),
            LU("Poetry-Slam", [
                ("einen / den", "»einen Roman schreiben« (tožilnik)."),
                ("lang", "»nur zwei Seiten lang«."),
                ("zu / zum", "»etwas zu Ende bringen« (dokončati)."),
                ("die", "»die Norddeutsche« (ženska). »eine« ni sprejeto, ker je oseba že znana."),
                ("jeder / derjenige", "»darf jeder mitmachen, der …« (vsak, ki). »jemand« in »man« nista sprejeta."),
                ("hat", "Sedanjik: »Dafür hat er fünf Minuten Zeit.«"),
                ("war / schien", "Preteklik: »Das war damals genau der richtige Ort.«"),
                ("es / das / sehr", "»Mila mag es, ihre Texte … zu lesen.«"),
                ("finden", "»stattfinden«: »Die meisten Slams finden … statt.«"),
                ("ihr", "Dajalnik: »gefällt ihr am besten«."),
            ], "mit"),
            WB("Robert Stadlober", [
                ("Österreich", "österreichische", "Pridevnik: »Der österreichische Schauspieler«."),
                ("elf Jahre", "elfjähriges", "Sestavljeni pridevnik: »als elfjähriges Kind«."),
                ("Interesse", "interessierte", "»sich für etwas interessieren«, preteklik."),
                ("singen", "Sänger", "Samostalnik za osebo: »als Sänger und Gitarrist«."),
                ("Erfolg", "erfolgreiche", "»eine erfolgreiche Komödie«."),
            ], ("jung", "Jugendliche"), navodilo="Ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
        ],
    },
    2: {
        "A": [
            RF("Kaffeepause in Schweden", [
                ("Die Schweden genießen den Kaffee schon seit dem 17. Jahrhundert.", "R", "»Nachdem die Schweden im 17. Jahrhundert den Kaffee … entdeckten«."),
                ("Im Jahr 1823 wurde der Kaffee in Schweden für kürzere Zeit verboten.", "F", "Leta 1823 je bila kava dokončno dovoljena."),
                ("Schweden ist das zweite Land, wo am meisten Kaffee getrunken wird.", "R", "»die zweitgrößte nur ganz knapp nach Finnland«."),
                ("Im Durchschnitt verbraucht der Schwede 170 Kilogramm Kaffee im Jahr.", "F", "170 litrov oziroma 10 kilogramov."),
                ("Die Kaffeepause dauert nicht länger als 15 Minuten.", "F", "»mindestens eine Viertelstunde, gern auch länger«."),
                ("Für einen guten Kaffee benötigt man nur gute Bohnen.", "F", "Kakovost je odvisna tudi od vode."),
                ("In den schwedischen Cafés wird jede Tasse Kaffee bezahlt.", "F", "Kavo smeš večinoma brezplačno dotočiti (»porto«)."),
            ], ("In Schweden darf man den Kaffee aus der Tasse schlürfen.", "R"), navodilo="Markieren Sie in der Tabelle, ob folgende Behauptungen richtig (R) oder falsch (F) sind."),
        ],
        "B": [NEON],
    },
    3: [
        PIS("Forumsbeitrag", "Lesen Sie den Zeitungsartikel und schreiben Sie einen Forumsbeitrag, in dem Sie:\n\n"
            "(Zeitungsartikel: Im Fußballverein „Tor“ in Bonn verboten die Schiedsrichter zwei Vätern den Eintritt ins Stadion, weil sie sich beim letzten Spiel "
            "ihrer Kinder beschimpft und geprügelt hatten.) Ihr Name ist Daniela/Daniel Novak.", [
            "Ihre Meinung äußern,", "über Ihre Erfahrungen berichten und", "vorschlagen, wie man mit solchen Eltern umgehen könnte.",
        ], "120–150", [
            "## Zgradba prispevka na forumu",
            ("Kratek uvod: sklic na članek o očetih na nogometni tekmi.", "»Ich habe gerade gelesen, dass …«"),
            ("1. iztočnica: tvoje mnenje o prepovedi in vedenju staršev.", "»Meiner Meinung nach …«"),
            ("2. iztočnica: lastna izkušnja s tekmovanj (navijači, starši, trenerji).", "Preteklik in perfekt."),
            ("3. iztočnica: predlogi, npr. pogovor s trenerjem, pravila za starše, kazni, delavnice.", "»Man könnte / sollte …«"),
            ("Pozdrav in ime.", "120–150 besed."),
        ], 18),
        AUF("Schreiben Sie einen Aufsatz zu einem der beiden Themen. Unterstreichen Sie das gewählte Thema. Drücken Sie Ihre eigene Meinung aus "
            "und führen Sie möglichst viele Beispiele bzw. Argumente an.",
            ["Thema 1: Immer mehr Müll durch unbewusstes Einkaufen", "Thema 2: Handys – moderne Sucht?"], "220–250", [
            "## Načrt",
            ("Uvod: tema in stališče.", "Naslov teme podčrtaj."),
            ("1. tema: embalaža, impulzivni nakupi, hitra moda; rešitve (seznam, lastna vrečka, lokalno in nepakirano).", "Primeri iz vsakdana."),
            ("2. tema: znaki zasvojenosti, vpliv na odnose in učenje; prednosti telefona; kako najti mero.", "Pretehtaj obe strani."),
            ("Jedro: 2–3 odstavki z argumenti in primeri; povezovalci.", "Zahtevnejše strukture."),
            ("Sklep: stališče z drugimi besedami.", "220–250 besed."),
        ], 19),
    ],
}

VR = {
    1: {
        "A": [
            RF("„Die meisten leben nicht auf der Straße“", [
                ("Wie Thomas Specht auf einen Bettler reagiert, hängt von seinem Befinden ab.", "R", "»das ist je nach Tagesform unterschiedlich«."),
                ("Thomas Specht findet es wichtig, dass man nicht abweisend gegenüber den Bettlern ist.", "R", "»man sollte sich auch nicht ganz verschließen«."),
                ("Thomas Specht will wissen, wofür er Geld spendet.", "F", "Darov noče vezati na pogoje in berača ne zaslišuje."),
                ("Die Zahl der Obdachlosen ist nur ein kleiner Teil der Leute, die keine Wohnung haben.", "R", "52.000 na cesti od 860.000 brez stanovanja."),
                ("Arbeitslosigkeit ist der Hauptgrund für die Wohnungslosigkeit.", "F", "Glavna vzroka sta revščina in pomanjkanje stanovanj; izguba službe je le povod."),
                ("Der Staat verfügt über genug Sozialwohnungen, aber die Mieten sind zu hoch.", "F", "Socialnih stanovanj je danes precej manj (1,3 milijona)."),
            ], ("Thomas Specht hat vor Kurzem einem Bettler Geld gegeben.", "R"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            FR("Wie eine syrische Lehrerin ihren Schulalltag in Fürstenwalde erlebt", [
                ("Welche Aufgabe hatte laut Hend Al Khabbaz ein Lehrer in Syrien im Vergleich zu Deutschland?", "Der Lehrer sollte den Lehrstoff durchnehmen. / An der Tafel zu stehen und einen Monolog zu halten.",
                 "»vor allem darum gegangen, den Stoff des Schulbuchs durchzunehmen«."),
                ("Warum müssen einige zugewanderte Lehrer das Studium nachholen?", "Weil sie nur ein Fach studiert haben. / Weil sie kein zweites Fach haben.",
                 "V Nemčiji morajo učitelji študirati dva predmeta."),
                ("Wofür qualifizierte sich Hend Al Khabbaz im Programm der Universität Potsdam?", "Für das Unterrichten in Brandenburg. / Lehrerin in Brandenburg.",
                 "»fit gemacht werden für die Arbeit in Brandenburgs Klassenzimmern«. Odgovor brez Brandenburga ni sprejet."),
                ("Auf wen stieß Hend Al Khabbaz bei den Hospitationen?", "Auf Flüchtlingskinder. / Auf Kinder, die genauso geflüchtet waren wie sie selbst.",
                 "»traf auf Kinder, die genauso geflüchtet waren wie sie selbst«."),
                ("Welchen Ruf hat deutsche Lehrerausbildung?", "Die hohe Qualität. / Sie ist von hoher Qualität.", "»steht für hohe Qualität«."),
                ("Welche Vorteile haben laut Henrike Terhart ausländische Lehrkräfte für deutsche Schulen?",
                 "Sie könnten den Zuwanderern den Einstieg in den deutschen Schulalltag erleichtern. / Sie kennen die Lebenssituation der Flüchtlingskinder.",
                 "»Sie kennen deren Lebenssituation.«"),
            ], ("Was soll der Unterricht in der Klasse widerspiegeln?", "Das Geschehen außerhalb des Klassenzimmers."),
               navodilo="Beantworten Sie kurz die Fragen. Die richtigen Lösungen finden Sie nur im Text."),
            ERG("Wie eine syrische Lehrerin ihren Schulalltag in Fürstenwalde erlebt", [
                ("Hend Al Khabbaz findet, dass die Arbeit eines Lehrers in Deutschland mehr ___ fordert als in ihrer Heimat.", "Anstrengung / Kreativität / Leistung",
                 "»hier ist es anstrengender für die Lehrer«."),
                ("___ an deutschen Schulen konnte durch die Anstellung der zugewanderten Lehrer gemindert werden.", "Lehrkräftemangel / Der Lehrkräftemangel",
                 "»Vielerorts fehlen Lehrkräfte.«"),
                ("In deutschen Bundesländern gibt es ___ Regelung für die Anstellung der Zuwanderer in deutschen Schulen.", "keine einheitliche / verschiedene / unterschiedliche",
                 "»Jedes Bundesland regelt selbst …«"),
                ("Hend Al Khabbaz unterrichtet in Deutschland ___ Fach wie in ihrer Heimat.", "dasselbe / das gleiche", "Poučuje angleščino, »wie früher in Syrien«."),
                ("Im Programm der Universität Potsdam befasste sich Hend Al Khabbaz intensiv mit ___.", "der deutschen Sprache / Deutsch",
                 "»Die Sprache war das größte Problem.« Samo »Sprache« ni sprejeto."),
                ("Hend Al Khabbaz gefällt es, dass die Schüler in Deutschland im Unterricht ___ sind, und nicht nur zuhören.", "aktiv",
                 "Učenci imajo referate in delajo v skupinah. »kreativ« ni sprejeto."),
            ], ("In Deutschland wird von den Lehrern viel ___ erwartet.", "Kreativität"),
               navodilo="Ergänzen Sie die Sätze. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LU("Das Berufsleben ist ein Spiel", [
                ("für", "»Was für einen Hintergrund …?« (kakšno)."),
                ("Rest", "»Der Rest der Spiele muss in den Keller.«"),
                ("eines / einige", "»eines der erfolgreichsten Spiele« (eno izmed)."),
                ("ob", "Odvisno vprašanje brez vprašalnice: »fragte uns, ob …«."),
                ("Von / Nach", "»von etwas begeistert sein«."),
                ("übersetzt", "Trpnik: »in 41 Sprachen übersetzt«."),
                ("bot / vertraute", "»jemandem anbieten, etwas zu tun«; preteklik."),
                ("als", "Primerjava: »reizvoller als«."),
                ("kümmert", "»sich um etwas kümmern«."),
                ("gehört / zählt", "»Außerdem gehört die Spielentwicklung zu seinem Berufsalltag.«"),
            ], "an", navodilo="Lesen Sie den Text und ergänzen Sie sinngemäß."),
            UM("Louis Braille: Der Junge, der die Blindenschrift erfand", [
                ("die heute auf der ganzen Welt benutzt wird", "Er entwickelte die Brailleschrift – eine Blindenschrift, die ___.",
                 "man heute auf der ganzen Welt benutzt / heute die ganze Welt benutzt", "Trpnik spremeniš v tvornik z »man«."),
                ("Trotz seiner Behinderung", "___, musste er den Tisch decken …", "Obwohl er behindert war / Obwohl er eine Behinderung hatte",
                 "Predlog »trotz« razvežeš v dopustni odvisnik z »obwohl«."),
                ("Weil das Papier dick war,", "___ waren sie auch unhandlich und schwer.", "Wegen des dicken Papiers / Wegen der Dicke des Papiers / Wegen der Papierdicke",
                 "Vzročni odvisnik skrčiš v predložno zvezo »wegen« + rodilnik."),
                ("sich außerdem große Mühe geben,", "Viele Kinder mussten ___ die Buchstaben zu ertasten.", "sich außerdem sehr bemühen, / sich außerdem sehr darum bemühen, / sich sehr anstrengen,",
                 "Zvezo »sich Mühe geben« nadomestiš z glagolom »sich bemühen«."),
                ("die sich leicht lesen lässt", "… eine Blindenschrift, die ___.", "leicht lesbar ist / leicht zu lesen ist / man leicht lesen kann / leicht gelesen werden kann",
                 "»sich lassen« + nedoločnik izraža možnost: »-bar sein«, »zu + nedoločnik« ali »man kann«."),
            ], ("Für Menschen, die nicht sehen,", "Für nicht sehende Menschen"),
               navodilo="Lesen Sie den Text und formen Sie die unterstrichenen Satzteile um."),
            WB("Deutschland 2030: Neue Arbeit", [
                ("gebären", "geborene", "Deležnik kot pridevnik: »zwischen 1977 und 1998 geborene Menschen«."),
                ("Alltag", "alltäglich", "Pridevnik: »selbstverständlich und alltäglich«."),
                ("absteigen", "Absteiger", "Samostalnik za osebo: »soziale Absteiger«."),
                ("industrielle Gesellschaft", "Industriegesellschaft", "Zloženka: »der Industriegesellschaft«."),
                ("nötig", "Not", "»zur Not« (v sili)."),
            ], ("Erwachsener", "erwachsen"), navodilo="Lesen Sie den Text und ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
        ],
    },
    2: {
        "A": [
            FR("Kaffeepause in Schweden", [
                ("Wann ist Kaffee in Schweden populär geworden?", "Im 17. Jahrhundert.", "Letnica 1756 (prva prepoved) ni sprejeta."),
                ("Was war der Grund für das Kaffeeverbot?", "Die Regierung hatte Angst, zu viel Geld ins Ausland zu verlieren.", "»aus Angst zu viel Geld ins Ausland zu verlieren«."),
                ("Wie hoch ist der jährliche Kaffeeverbrauch bei den Schweden pro Kopf?", "170 Liter / 10 Kilogramm", "»um die 170 Liter oder 10 Kilogramm Kaffee pro Jahr«."),
                ("Wie viele Tassen Kaffee am Tag sind laut Forschung noch unschädlich?", "Drei bis vier.", "»nicht mehr als drei oder vier Tassen am Tag«."),
                ("Wie lange dauert eine Kaffeepause in Schweden?", "Eine Viertelstunde (oder auch länger).", "»mindestens eine Viertelstunde, gern auch länger«."),
                ("Wovon hängt die Qualität des Kaffees ab?", "Von den Bohnen und dem Wasser.", "»die hängt auch vom Wasser ab«."),
                ("Was bedeutet „porto“?", "Eine kostenlose weitere Tasse Kaffee.", "Kavo smeš brezplačno dotočiti. »Gebäck« ni sprejeto."),
            ], ("Was ist in Schweden beim Kaffeetrinken erlaubt?", "Das Schlürfen."), navodilo="Antworten Sie kurz."),
        ],
        "B": [NEON],
    },
    3: [
        PIS("Leserbrief", "In der Online-Zeitung sehen Sie folgenden Titel: „Schüler in Berlin wollen Klimaschutz im Lehrplan haben“. Schreiben Sie einen Leserbrief, in dem Sie:\n\n"
            "Ihr Name ist Daniela/Daniel Novak. Vergessen Sie bitte nicht Anrede und Gruß.", [
            "Stellung dazu nehmen,", "die jetzige Situation in den Schulen in Slowenien darstellen und",
            "einige Ideen präsentieren, wie man das Thema Klimaschutz im Unterricht integrieren könnte.",
        ], "150–180", [
            "## Zgradba bralskega pisma",
            ("Nagovor uredništvu in sklic na članek.", "»Mit großem Interesse habe ich … gelesen.«"),
            ("1. iztočnica: stališče do zahteve berlinskih dijakov.", "Utemelji ga."),
            ("2. iztočnica: stanje v slovenskih šolah (biologija, geografija, eko šola, projektni dnevi).", "Sedanjik, trpnik."),
            ("3. iztočnica: ideje, npr. medpredmetni projekti, ekskurzije, šolski vrt, varčevanje z energijo.", "Konjunktiv II: »Man könnte …«"),
            ("Pozdrav in ime.", "150–180 besed."),
        ], 18),
        AUF("Schreiben Sie einen Aufsatz zum folgenden Thema.", ["Beziehungen zwischen den Jugendlichen im Roman „Ich nannte ihn Krawatte“"], "250–300", [
            "## Načrt",
            ("Uvod: avtorica, delo in teza o odnosih med mladimi v romanu.", "To leto je bila tema ena sama."),
            ("Jedro: Hiro kot hikikomori in njegova osamljenost; spomini na šolo, prijateljstvo in izgubo; nasilje in izločanje med vrstniki.",
             "Navezuj se na konkretne prizore."),
            ("Kako se odnosi spremenijo in kaj Hiru pomaga, da se vrne med ljudi.", "Dokazi iz besedila."),
            ("Sklep: lastno vrednotenje.", "250–300 besed."),
        ], 21, delo="Milena Michiko Flašar: „Ich nannte ihn Krawatte“"),
    ],
}
