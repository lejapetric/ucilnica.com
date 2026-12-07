# Nemščina, jesenski rok 2014 (M142-251-1-1/2/3 osnovna, M142-252-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M142-251-1-4; razlage so naše. Pola 2 ima ta rok dve nalogi po 6 točk.
LETO, ROK = 2014, "jesenski"
DATUM = "sobota, 30. avgust 2014"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m142-251-1-1/2015100813175449/?m=1444303074", 2: "https://www.ric.si/mma/m142-251-1-2/2015100813175591/?m=1444303075", 3: "https://www.ric.si/mma/m142-251-1-3/2015100813175678/?m=1444303076"},
    "VR": {1: "https://www.ric.si/mma/m142-252-1-1/2015100813175831/?m=1444303078", 2: "https://www.ric.si/mma/m142-252-1-2/2015100813175994/?m=1444303079", 3: "https://www.ric.si/mma/m142-252-1-3/2015100813180064/?m=1444303080"},
    "ocenjevanje": "https://www.ric.si/mma/m142-251-1-4/2015100813175721/?m=1444303077",
    "posnetek": "https://www.ric.si/mma_bin.php?id=20240418095226",
}
TOCKE = {("OR", 1): 43, ("OR", 2): 12, ("OR", 3): 30, ("VR", 1): 43, ("VR", 2): 12, ("VR", 3): 30}

VIRI = {
    "Neunjährige Ballettänzerin klagt Wiener Staatsoper": ("Nach: ÖSTERREICH, 2012", "Starša deklice, ki so jo odslovili iz baletne šole dunajske državne opere, tožita opero."),
    "In bester Lage": ("Nach: Reisen&Rasten, 1/2004", "Predstavitev avstrijske avtocestne restavracije Ansfelden Süd."),
    "Handy, mein bester Freund!": ("Nach: www.nordkurier.de, 2012", "Kako mladi zaradi mobilnih telefonov zabredejo v dolgove. Vrzeli dopolniš z besedami iz okvirja."),
    "Zum Umweltschutz erzogen": ("Nach: www.yaez.de, 2012", "Dijak Adrian o varovanju okolja. Besede v oklepajih so ob vrzelih."),
    "Alphabetisierung: Viele Menschen können nicht lesen und schreiben": ("Nach: www.helles-koepfchen.de, 2012", "Besedilo o nepismenosti in svetovnem dnevu pismenosti. "
                                                                         "Besedilo z vrzelmi."),
    "Singen Wale überall gleich?": ("Nach: Fragen&Antworten, 1. 5. 2006", "Poljudnoznanstveni članek o petju kitov in njihovih »narečjih«."),
    "Quartiersmanager – ein Job für die Stadt": ("Nach: Süddeutsche Zeitung, 12. 12. 2005", "Portret hamburškega upravljavca mestne četrti in nov tečaj za ta poklic."),
    "Bürger helfen Bürgern": ("Nach: www.focus.de, 2012", "Zadruga starejših v Riedlingu in prostovoljna pomoč. Besedilo z vrzelmi."),
    "Wetterfühligkeit": ("Nach: www.wetter.focus.de, 2012", "Kratko besedilo o občutljivosti na vreme. Besede v oklepajih so ob vrzelih."),
    "Sprachkurse": ("Nach: Deutsch perfekt, 3/2012", "Nasveti za izbiro jezikovnega tečaja. Podčrtane dele preoblikuješ."),
    "Hausverlosung": ("Nach: Radio Steiermark, 16. 12. 2008", "Radijski prispevek o zakoncih, ki želita podeželsko hišo prodati z žrebanjem srečk."),
    "Lachen ist gesund": ("Nach: www.podcast.de, 10. 12. 2008", "Prispevek o tem, kaj se med smehom dogaja v telesu in zakaj je smeh zdrav."),
}

HAUS = RF("Hausverlosung", [
    ("Ein junger Mann aus der Steiermark will sein Haus verlosen.", "F", "Hišo želi z žrebanjem oddati zakonski par (»ein Ehepaar«)."),
    ("Für ein Einzellos bezahlt man 65 Euro.", "R", "»Ein Los kostet 65 Euro.«"),
    ("Zur Verfügung stehen 888 Lose.", "F", "Na voljo je 8.888 srečk."),
    ("Zu dem Haus gehören noch ein Grundstück und ein Nebengebäude.", "R", "»Grundstück mit Wohnhaus und mit Nebengebäude«."),
    ("Das Los für das Haus kann man in einem Büro kaufen.", "F", "Za srečko se registriraš na spletni strani."),
    ("Alle Gebühren um den Hausverkauf übernimmt der Verkäufer.", "R", "»Sämtliche Gebühren … übernimmt der Verkäufer.«"),
], ("Eine Hausverlosung gab es schon in Kärnten.", "R"), navodilo="Markieren Sie in der Tabelle, ob folgende Behauptungen richtig (R) oder falsch (F) sind.")

OR = {
    1: {
        "A": [
            RF("Neunjährige Ballettänzerin klagt Wiener Staatsoper", [
                ("Sophie H. war bei der Aufnahmeprüfung für die Ballettschule erfolgreich.", "R", "»Die Aufnahmeprüfung … schaffte … Sophie H. auf Anhieb.«"),
                ("Am Ende des Schuljahres bekam Sophie das erste Schulzeugnis.", "F", "Odslovili so jo sredi leta, »nicht einmal ein Zeugnis gab es«."),
                ("Sophie wird sich auf dem Ballettgymnasium in der Wiener Boerhaavergasse weiterbilden.", "F", "Z izključitvijo je splaval tudi ta načrt: »Kein Ballett, keine Schule.«"),
                ("Der Arzt meint, dass Sophie für eine Tanzausbildung geeignet ist.", "R", "Po mnenju zdravnika ni razloga, da ne bi bila primerna."),
                ("Thomas Platzer meint, dass sich Sophie noch weiter mit Tanzen beschäftigen kann.", "R", "Je plesno nadarjena; naj poskusi drugo pot kot balet."),
                ("Die Kriterien der Ballett-Kommission sind klar durchschaubar.", "F", "»Nach welchen Kriterien die Kommission entscheidet, weiß niemand so genau.«"),
            ], ("Sophies Eltern reagieren nicht auf das Schreiben der Staatsoper.", "F"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            FR("In bester Lage", [
                ("Wie heißt das Gericht, von dem Herr Klapf so enthusiastisch spricht?", "(Das) Frühlingsschnitzerl.", "»das Frühlingsschnitzerl«."),
                ("Was wird im Restaurant Rosenberger im Winter gekocht?", "Wärmende und deftige Gerichte. / Wild.", "»von den wärmenden, deftigen Gerichten rund um Wild und Preiselbeeren«."),
                ("Was hat nur dieses Autobahnrestaurant in ganz Österreich?", "Eine echte Pizzeria.", "»das einzige Autobahnrestaurant …, das mit einer echten Pizzeria aufwarten kann«."),
                ("Was ist das Besondere an der Pizza-Zubereitung?", "Sie werden im Holzofen zubereitet. / Sie werden vor den Augen der Gäste belegt.", "Zadošča ena od posebnosti."),
                ("Welcher ist ihr berühmter Nachtisch?", "(Die) Ribiselschaumschnitte.", "»die weithin berühmte Ribiselschaumschnitte«."),
                ("Warum besuchen immer mehr Geschäftsleute das Restaurant?", "Weil das Restaurant kundenorientiert arbeitet. / Weil ihnen Seminarräume zur Verfügung stehen.",
                 "»Wegen dieser Art von kundenorientierter Wirkungsweise«; na voljo so tudi seminarske sobe."),
            ], ("Seit wann gibt es das Autobahnrestaurant Ansfelden Süd?", "Seit fast zehn Jahren."),
               navodilo="Beantworten Sie kurz die folgenden Fragen. Die richtigen Lösungen finden Sie nur im Text."),
            ERG("In bester Lage", [
                ("Für die Zubereitung der Speisen verwendet man im Restaurant Zutaten, die in einer bestimmten ___ zur Verfügung stehen.", "Saison / Jahreszeit",
                 "»Wir nehmen, was die Saison bietet.«"),
                ("Die ___ in der Umgebung des Restaurants ist gut entwickelt und liefert dem Rosenberger gesunde Produkte.", "Landwirtschaft", "»reich an gesunder Landwirtschaft«."),
                ("Die Pizzeria befindet sich im ___ des Restaurants.", "Erdgeschoss", "»Das Restaurant „Pizza & Pasta“ im Erdgeschoss«."),
                ("Wegen der guten Pizzen und der vielen ___ hat die Pizzeria auch viele Stammgäste.", "Parkplätze / Pastagerichte", "»jede Menge Parkplätze direkt vor der Restauranttür«."),
                ("Das Rosenberger Team weiß, dass man den Gästen mehr als eine gute ___ bieten muss.", "Lage", "»Dass die Beliebtheit allein durch günstige Lage nicht erhalten werden kann«."),
                ("Durch die ___ kann man aus Seminarräumen einen Konferenzsaal machen.", "verschiebbaren Wände", "Premične stene omogočijo dvorano za 200 oseb."),
            ], ("Das Autobahnrestaurant Ansfelden Süd liegt am ___ vieler Reisewege.", "Schnittpunkt"),
               navodilo="Ergänzen Sie die Sätze. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LU("Handy, mein bester Freund!", [
                ("davon", "»von etwas betroffen sein« → »davon betroffen«."),
                ("als", "Primerjava: »mehr Geld ausgibt, als man hat«."),
                ("was", "»was« se nanaša na ves predhodni stavek."),
                ("die", "Oziralni zaimek za »Abonnements« (množina)."),
                ("wenn", "Pogoj: »wenn man keinen Vertrag hat«."),
                ("denen", "»in denen« (dajalnik množine) za »Schuldnerberatungsstellen«."),
                ("bei", "»helfen bei« (pomagati pri)."),
                ("indem", "Način: »vorbeugen, indem man … führt«."),
                ("werden", "Trpnik: »in dem alle Einsätze notiert werden«."),
                ("der", "Rodilnik množine: »12 Prozent der Jugendlichen«."),
            ], "kommt", navodilo="Setzen Sie die entsprechenden Wörter aus dem Kasten in den unteren Text ein. Sie können jedes angegebene Wort nur einmal verwenden. "
                                 "Nicht alle Wörter passen in den Text. (Kasten: davon, ob, was, wenn, indem, denen, den, der, werden, als, worden, vom, die, das, bei, kommt)"),
            WB("Zum Umweltschutz erzogen", [
                ("berührt", "unberührte", "Nikalni pridevnik s končnico množine: »unberührte Landschaften«."),
                ("Projekte für die Umwelt", "Umweltprojekte", "Zloženka."),
                ("umgehen", "Umgang", "»im Umgang mit der Natur«."),
                ("Vergleich", "verglichen", "Perfekt: »hat … mit Berlin verglichen«."),
                ("flach", "Flächen", "»grüne Flächen« (površine)."),
            ], ("Interesse", "interessiert"), navodilo="Ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
            LU("Alphabetisierung: Viele Menschen können nicht lesen und schreiben", [
                ("dass", "»selbstverständlich, dass …«."),
                ("die", "Oziralni zaimek za »Menschen«."),
                ("viele", "»Auch sehr viele Erwachsene«."),
                ("sich", "»sich zurechtfinden« (znajti se)."),
                ("einen", "»einen Job zu bekommen«."),
                ("gemacht", "»auf etwas aufmerksam machen«; trpnik: »aufmerksam gemacht werden«."),
                ("Aber / Doch", "Nasprotje: tudi v bogatih državah."),
                ("dafür", "»Gründe dafür« (razlogi za to)."),
                ("zu", "»wie bedeutend es ist, lesen und schreiben zu können«."),
                ("kein", "»kein neues Wissen erwerben«."),
            ], "die", navodilo="Lesen Sie den folgenden Text und ergänzen Sie sinngemäß."),
        ],
    },
    2: {
        "A": [HAUS],
        "B": [
            ERG("Lachen ist gesund", [
                ("Ein herzhaftes Lachen dauert ungefähr ___ Sekunden.", "6 / sechs", "»dauert das im Schnitt sechs Sekunden lang«."),
                ("Wenn wir lachen, spannen wir 100 ___ an.", "Muskeln", "»Wir spannen fast 100 Muskeln … an.«"),
                ("Beim Lachen werden ___ ausgeschüttet.", "Glückshormone / Endorphine", "»Endorphine … – das sind Glückshormone«."),
                ("Das Lachen ist sehr ___, wenn wir Schmerzen haben.", "hilfreich / gesund", "»Lachen [ist] auch hilfreich beim Schmerz« (v ključu RIC zapisano »hilfsreich«)."),
                ("Wenn man jemanden im richtigen Moment anlächelt, findet man vielleicht die ___ seines Lebens.", "Liebe", "»die Liebe seines Lebens gefunden«."),
                ("Besonders einfach ist das Lachen in ___.", "Gesellschaft", "V družbi se smejimo do 30-krat več kot sami."),
            ], ("Im Beitrag wird über das ___ gesprochen.", "Lachen"), navodilo="Ergänzen Sie sinngemäß."),
        ],
    },
    3: [
        PIS("Bewerbung", "In der Zeitung Dnevnik haben Sie die Anzeige für einen Ferienjob bei der deutschen Commerzbank aus Frankfurt gelesen. Bewerben Sie sich "
            "um den Job als Aushilfe im Büro und berücksichtigen Sie dabei folgende Inhaltspunkte:\n\n"
            "Absender: Anja/Matej Kolar, Mariborska 7, SI-3000 Celje. Empfänger: Commerzbank AG, Kaiserstraße 16, D-60311 Frankfurt am Main. "
            "Vergessen Sie bitte nicht Anrede und Gruß.", [
            "stellen Sie sich und Ihren bisherigen Bildungsweg vor,", "begründen Sie Ihr Interesse an dem Job,",
            "warum meinen Sie, dass Sie die richtige Person für diesen Job sind.",
        ], "100–120", [
            "## Zgradba prošnje (uradno pismo)",
            ("Naslova, kraj in datum, zadeva (»Bewerbung als Aushilfe im Büro«).", "Oblika uradnega pisma."),
            ("Nagovor »Sehr geehrte Damen und Herren,«.", "Uradni slog."),
            ("Iztočnice: predstavitev in šolanje; zakaj te delo zanima; zakaj si pravi kandidat.", "Kratko, 100–120 besed."),
            ("Pozdrav »Mit freundlichen Grüßen« in podpis.", "Ne pozabi podpisa."),
        ], 12),
        AUF("Schreiben Sie einen Aufsatz zu einem der beiden Themen. Unterstreichen Sie das gewählte Thema. Drücken Sie Ihre eigene Meinung aus "
            "und führen Sie möglichst viele Beispiele bzw. Argumente an.", ["Thema 1: So möchte ich am liebsten wohnen", "Thema 2: Märchenwelt – ein Teil von uns"], "220–250", [
            "## Načrt",
            ("Uvod: tema in stališče.", "Naslov teme podčrtaj."),
            ("1. tema: mesto ali podeželje, hiša ali stanovanje, sam ali s prijatelji; utemelji izbiro.", "Konjunktiv II: »Ich würde gern …«"),
            ("2. tema: pravljice v otroštvu, njihove vrednote in sledi v filmih, oglasih in vsakdanjem jeziku.", "Primeri pravljic."),
            ("Jedro: 2–3 odstavki z argumenti in primeri; povezovalci.", "Zahtevnejše strukture."),
            ("Sklep: stališče z drugimi besedami.", "220–250 besed."),
        ], 18),
    ],
}

VR = {
    1: {
        "A": [
            RF("Singen Wale überall gleich?", [
                ("Waltöne haben Ähnlichkeiten mit Vogel- und Menschengesang.", "R", "»ähnlich wie singende Vögel oder gar Menschen«."),
                ("Im Vergleich zu anderen Walarten sind Buckelwale ausgezeichnete Sänger.", "R", "»Herausragende Sänger sind Buckelwale.«"),
                ("Experten wissen genau, wie bei den Blau- und Bartenwalen die Töne entstehen.", "F", "»Wie dort die Töne entstehen, ist bislang ungeklärt.«"),
                ("Die Unterwassermikrophone im Golf von Alaska wird man einsetzen.", "F", "Naprave so tam že v uporabi (»inzwischen im Einsatz«)."),
                ("Wale von derselben Art produzieren je nach Region unterschiedliche Töne.", "R", "Sinji kiti pojejo v vzhodnem Pacifiku drugače kot v severozahodnem."),
                ("Die Ursachen für die unterschiedlichen Waltöne sind von der Wissenschaft bereits geklärt.", "F", "»bleibt vorerst noch ein Geheimnis«."),
            ], ("Der Walgesang kann die Lautstärke des Donners erreichen.", "R"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            FR("Quartiersmanager – ein Job für die Stadt", [
                ("Wohin führt die rote Markierung in der Hamburger Neustadt?", "Zu 33 Sehenswürdigkeiten.", "»Sie weist den Weg zu 33 Sehenswürdigkeiten.«"),
                ("Was, außer Gespräche führen und Interessen vermitteln, ist auch Teil der Arbeit eines Quartiersmanagers?", "Handwerkliche Arbeiten.",
                 "Npr. obnova rdeče črte s strojem za talne oznake."),
                ("Wie hoch ist der Anteil der Stadt Hamburg bei der Finanzierung der Stelle von Sascha Bartz?", "50 Prozent.", "Drugo polovico prispevajo stanovanjska podjetja."),
                ("Wovon hängt die Anzahl der Menschen, die zur Stadtteilkonferenz kommen, ab?", "Vom Thema.", "»Je nach Thema … kommen bis zu 150 Menschen.«"),
                ("Wem würde Sascha Bartz den Job des Quartiersmanagers nicht empfehlen?", "Leuten, die empfindlich sind.", "»Der Job ist nichts für empfindliche Gemüter.«"),
                ("Für wen ist der neue Lehrgang zum Quartiersmanager gedacht?", "Für Berufsanfänger der Studienfächer Geografie und Raumplanung.", "Zadnji stavek besedila."),
            ], ("Welche Kenntnisse werden dem Quartiersmanager während seiner Ausbildung vermittelt?", "Kenntnisse über Stadtentwicklung und kommunale Strukturen."),
               navodilo="Beantworten Sie kurz die folgenden Fragen. Die richtigen Lösungen finden Sie nur im Text."),
            ERG("Quartiersmanager – ein Job für die Stadt", [
                ("Die Aufgabe des Quartiersmanagers ist es, einen Stadtteil zu ___.", "betreuen", "»Der Quartiersmanager betreut das Gebiet …«."),
                ("Bei seinem Architekturstudium beschäftigte sich Sascha intensiv mit Problemen der ___.", "Stadtentwicklung / Stadtplanung", "»Architektur mit Schwerpunkt Stadtentwicklung«."),
                ("Als Student arbeitete er im Quartier als ___.", "Aushilfe / Praktikant", "»als studentische Aushilfe für 400 Euro«."),
                ("Als Leiter der Stadtteilkonferenz ist er Sprecher von vielen Interessen und will ___ wirken.", "neutral", "»Ich versuche neutral zu sein.«"),
                ("Es ist seine Pflicht, auch am Wochenende ___ zu sein.", "erreichbar", "»immer präsent und erreichbar … auch am Wochenende«."),
                ("Mit dem neuen Zertifikats-Lehrgang will die HKBiS die Arbeit des Quartiersmanagers noch mehr ___.", "professionalisieren",
                 "»die Arbeit … weiter professionalisieren«."),
            ], ("Hamburg Neustadt ist ein ___ in der Stadt Hamburg.", "Quartier"), navodilo="Ergänzen Sie die Sätze. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LU("Bürger helfen Bürgern", [
                ("wenn", "»auch wenn die Pflege notwendig ist« (tudi če)."),
                ("werden", "Trpnik: »werden … unterstützt«."),
                ("der", "Rodilnik množine: »die Tätigkeiten der freiwilligen Helfer«."),
                ("die / welche", "Oziralni zaimek za »Dienstleistungen«."),
                ("bekommen / erhalten", "»einen Stundenlohn bekommen«."),
                ("angewiesen", "»auf Hilfe angewiesen sein« (biti odvisen od pomoči)."),
                ("denen", "»in denen« za »Familien« (dajalnik množine)."),
                ("legt", "»Wert auf etwas legen« (dajati poudarek)."),
                ("sich / das / alles", "»Der Verein finanziert sich aus …«."),
                ("wurde", "Trpnik v preteklosti: »wurde 1990 gegründet«."),
            ], "den", navodilo="Lesen Sie den folgenden Text und ergänzen Sie sinngemäß."),
            WB("Wetterfühligkeit", [
                ("ansteigen", "Anstieg", "»einen Anstieg von 9 % zur Folge haben«."),
                ("Nachweis", "nachgewiesen", "Perfekt: »haben … nachgewiesen«."),
                ("Mitteleuropa", "mitteleuropäischen", "Pridevnik v rodilniku: »der mitteleuropäischen Bevölkerung«."),
                ("quälen", "quälenden", "Sedanji deležnik kot pridevnik: »zu einem quälenden Leiden«."),
                ("beschweren", "Beschwerden", "»unter Beschwerden leiden« (težave)."),
            ], ("Beweis", "beweist"), navodilo="Ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
            UM("Sprachkurse", [
                ("wegen eines Kurses", "Viele kommen nicht nur ___.", "weil es einen Kurs gibt", "Predložno zvezo »wegen« razvežeš v vzročni odvisnik."),
                ("dass man sich von der Sprachschule persönlich beraten lässt", "Es ist empfehlenswert, ___.", "sich von der Sprachschule persönlich beraten zu lassen",
                 "Odvisnik z »dass man« skrčiš v nedoločnik z »zu«."),
                ("Sie kontrolliert ihre Mitglieder", "Ihre Mitglieder ___ extrem genau und streng ___.", "werden … kontrolliert", "Tvornik spremeniš v trpnik."),
                ("vor der Anmeldung", "…, sollte sich darüber informieren, ___.", "bevor er sich anmeldet", "Predložno zvezo »vor« razvežeš v časovni odvisnik z »bevor«."),
                ("von der Größe der Sprachschule", "Die Preise … hängen oft davon ab, ___.", "wie groß die Sprachschule ist", "Samostalnik razvežeš v odvisno vprašanje."),
            ], ("um hier Deutsch zu lernen", "damit sie hier Deutsch lernen"), navodilo="Formen Sie die unterstrichenen Satzteile um."),
        ],
    },
    2: {
        "A": [HAUS],
        "B": [
            FR("Lachen ist gesund", [
                ("Wie lange dauert herzhaftes Lachen im Schnitt?", "6 Sekunden.", "»im Schnitt sechs Sekunden lang«."),
                ("Was passiert mit den Muskeln?", "Sie spannen sich an.", "Napnemo skoraj 100 mišic."),
                ("Welche Wirkung hat das Lachen auf das Immunsystem?", "Es stärkt die Abwehrkräfte.", "»das stärkt die Abwehrkräfte«."),
                ("Warum ist das Lachen gut für unser soziales Leben?", "Dadurch werden viele Konflikte einfach gelöst.", "»durch Lachen lassen sich manche Konflikte … lösen«."),
                ("Was ist einigen Menschen beim Anlächeln anderer Personen passiert?", "Sie haben die Liebe des Lebens gefunden.", "»die Liebe seines Lebens gefunden«."),
                ("Wie oft lachen Menschen in Gesellschaft?", "30 Mal mehr als alleine.", "»bis zu 30 Mal mehr als alleine«."),
            ], ("Warum soll man lachen?", "Weil Lachen gesund ist."), navodilo="Antworten Sie kurz."),
        ],
    },
    3: [
        PIS("Bewerbung", "In der Zeitung Dnevnik haben Sie die Anzeige für einen Ferienjob bei der deutschen Commerzbank aus Frankfurt gelesen. Bewerben Sie sich "
            "um den Job als Aushilfe im Büro und berücksichtigen Sie dabei folgende Inhaltspunkte:\n\n"
            "Absender: Anja/Matej Kolar, Mariborska 7, SI-3000 Celje. Empfänger: Commerzbank AG, Kaiserstraße 16, D-60311 Frankfurt am Main. "
            "Vergessen Sie bitte nicht Anrede und Gruß.", [
            "stellen Sie sich und Ihren bisherigen Bildungsweg vor,", "begründen Sie Ihr Interesse an dem Job,",
            "warum meinen Sie, dass Sie die richtige Person für diesen Job sind,", "fragen Sie nach den Arbeitsbedingungen und Wohnmöglichkeiten.",
        ], "150–180", [
            "## Zgradba prošnje (uradno pismo)",
            ("Naslova, kraj in datum, zadeva, nagovor.", "Oblika uradnega pisma."),
            ("1.–3. iztočnica: predstavitev in šolanje; zanimanje za delo; zakaj si pravi kandidat.", "Vsaki iztočnici svoj odstavek."),
            ("4. iztočnica: vprašanja o delovnih pogojih in nastanitvi.", "Odvisna vprašanja: »Ich möchte gern wissen, ob …«"),
            ("Pozdrav »Mit freundlichen Grüßen« in podpis.", "150–180 besed."),
        ], 12),
        AUF("Schreiben Sie einen Aufsatz zum folgenden Thema.", ["Erfahrungen der Erzählerin in der Arbeitswelt"], "250–300", [
            "## Načrt",
            ("Uvod: avtorica, delo (Birgit Vanderbeke, „Geld oder Leben“) in teza.", "To leto je bila tema ena sama."),
            ("Jedro: katere izkušnje z delom ima pripovedovalka in kako jo zaznamujejo.", "Navezuj se na konkretne prizore."),
            ("Kaj ji delo pomeni v primerjavi z denarjem in svobodo.", "Dokazi iz besedila."),
            ("Sklep: lastno vrednotenje.", "250–300 besed."),
        ], 18, delo="Birgit Vanderbeke: „Geld oder Leben“"),
    ],
}
