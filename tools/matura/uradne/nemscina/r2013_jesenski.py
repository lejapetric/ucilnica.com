# Nemščina, jesenski rok 2013 (M132-251-1-1/2/3 osnovna, M132-252-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M132-251-1-4; razlage so naše. Pola 2 ima ta rok dve nalogi po 10 točk.
LETO, ROK = 2013, "jesenski"
DATUM = "petek, 30. avgust 2013"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m132-251-1-1/2014100714373641/?m=1412685456", 2: "https://www.ric.si/mma/m132-251-1-2/2014100714373729/?m=1412685457", 3: "https://www.ric.si/mma/m132-251-1-3/2014100714373880/?m=1412685458"},
    "VR": {1: "https://www.ric.si/mma/m132-252-1-1/2014100714374009/?m=1412685460", 2: "https://www.ric.si/mma/m132-252-1-2/2014100714374152/?m=1412685461", 3: "https://www.ric.si/mma/m132-252-1-3/2014100714374283/?m=1412685462"},
    "ocenjevanje": "https://www.ric.si/mma/m132-251-1-4/2014100714373941/?m=1412685459",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2014100813285944",
}
TOCKE = {("OR", 1): 43, ("OR", 2): 20, ("OR", 3): 30, ("VR", 1): 43, ("VR", 2): 20, ("VR", 3): 30}

VIRI = {
    "So sprechen Sie mit Ihrer Katze": ("Nach: Neue Welt, 8/2011", "Oglasno besedilo za priročnik o »pogovoru« z mačko, v sedmih odstavkih."),
    "Helfer in der neuen Heimat": ("Nach: Deutsch perfekt, 4/2011", "Agencije za preselitev pomagajo tujcem v Nemčiji (Caterina Lombardi in agencija Irema)."),
    "Knigge ist in!": ("Nach: www.knigge.de, 5/2011", "Besedilo o nemškem bontonu. Za vsako vrzel izbereš eno od štirih možnosti."),
    "Die beste Bio-Mensa": ("Nach: www.unicum.de, 5/2011", "Menza univerze v Osnabrücku z bioizdelki. Besedilo z vrzelmi."),
    "Christiane Paul: „Das Leben ist eine Öko-Baustelle”": ("Nach: www.brigitte.de, 5/2011", "Igralka o ekološkem načinu življenja. Besede v oklepajih so ob vrzelih."),
    "Die Kunst des Lächelns": ("Nach: Zusammen, Nr. 4, 2011", "Članek o nasmehu: vpliv na zdravje in pomen v različnih kulturah."),
    "Zeitzeugen als Gedächtnis der Nation": ("Nach: www.dw-world.de, 10/2011", "Projekt arhiva pričevanj »Gedächtnis der Nation« in videoavtobus po Nemčiji."),
    "Die Ergebnisse der Shell-Jugendstudie": ("Nach: www.shell.de, 10/2011", "Prosti čas mladih in internet. Besede v oklepajih so ob vrzelih."),
    "Klimawandel": ("Nach: www.shell.de, 10/2011", "Kako mladi gledajo na podnebne spremembe. Vrzeli dopolniš z besedami iz okvirja."),
    "Zauberpilze: Halluzinogene Wirkung verändert die Persönlichkeit": ("Nach: www.checked4you.de, 10/2011", "Novica o raziskavi halucinogenih gob. "
                                                                         "Podčrtane dele preoblikuješ."),
    "Deutsche Schulen im Ausland": ("Nach: www.dw.de, 2011", "Prispevek o nemških šolah v tujini in pisateljici Sibi Shakib, ki je obiskovala nemško šolo v Teheranu."),
    "Erster Micky Maus-Comic in Deutschland": ("Nach: www.br-online.de, 2011", "Prispevek o prvem nemškem stripu Miki Miška iz leta 1951."),
}

SCHULEN = RF("Deutsche Schulen im Ausland", [
    ("Für deutsche Schulen im Ausland muss man Schulgeld zahlen.", "R", "»anders als in Deutschland, muss Schulgeld gezahlt werden«."),
    ("Diese Schulen dürfen nur deutsche Kinder besuchen.", "F", "»einige kommen immer auch aus dem Gastland«."),
    ("Siba Shakib fuhr jeden Tag mit einem gelben Bus zur Schule.", "R", "»Es waren gelbe Busse … Deutsche Schule Teheran«."),
    ("Siba besuchte die Schulen in Dubai, Italien und New York.", "F", "Tam danes občasno živi; šolo je obiskovala v Teheranu."),
    ("In den 70er Jahren lebte sie mit ihrer Familie in Teheran.", "R", "»Sie wuchs in den 70er Jahren in Teheran auf.«"),
    ("Für die deutsche Schule im Iran muss jedes Kind ein Examen machen.", "F", "Sprejemni izpit so morali opravljati le otroci iz iranskih družin."),
    ("Siba bekam in Teheran keine gute Ausbildung.", "F", "Šola je bila elitna (»eine exklusive Ausbildung«)."),
    ("Sie ist mit den strengen Regeln der iranischen Familie aufgewachsen.", "R", "»herrschten in ihrem Elternhaus die strengen Regeln iranischer Familie«."),
    ("Sie durfte sich so kleiden wie ihre deutschen Freundinnen in der Schule.", "F", "»Ich durfte mich nicht kleiden, wie meine deutschen Freundinnen.«"),
    ("In den persischen Schulen können die Kinder zur Strafe auch geschlagen werden.", "R", "»aufmüpfigen Schülern die Prügelstrafe droht«."),
], ("Kinder der deutschen Botschaftsmitarbeiter im Ausland können deutsche Schulen besuchen.", "R"),
   navodilo="Markieren Sie in der Tabelle, ob folgende Behauptungen richtig (R) oder falsch (F) sind.")

OR = {
    1: {
        "A": [
            ZU("So sprechen Sie mit Ihrer Katze", {
                "A": "Katzen haben viele Wünsche.", "B": "Katzen sind geheimnisvolle Wesen.", "C": "Wer Katzen wirklich liebt, will mit Ihnen sprechen.",
                "D": "Experten haben herausgefunden, dass Katzen eine verständliche Kommunikation haben.", "E": "Dieses Buch ist nicht nur für Katzenliebhaber.",
                "F": "Wenn Sie das Buch gelesen haben, sehen Sie Ihre Katze mit völlig anderen Augen.", "G": "Das Katzen-Miauen ist so einfach zu verstehen.",
                "H": "Mit verschiedenen Tönen des Miauens teilen Katzen Verschiedenes mit.", "I": "Eine Katze ist eine Partnerin ohne Gefühle.",
            }, [
                ("Textteil 1 (Wissenschaftler und Katzenforscher …)", "D", "»dass Katzen eine eigene deutliche Sprache haben«."),
                ("Textteil 2 (Wenn Sie ein echter Katzenliebhaber sind …)", "C", "Ljubitelj mačk želi z njo pravi pogovor."),
                ("Textteil 3 (Beobachten Sie doch einmal, wie Ihre Katze miaut.)", "H", "Okoli dvajset vrst mijavkanja, vsaka pomeni nekaj drugega. G je past: ni »preprosto«."),
                ("Textteil 4 (Bereits im Altertum … telepathische Fähigkeiten)", "B", "Mačke slutijo nevihto in obisk: skrivnostna bitja."),
                ("Textteil 5 (… in einem neuen Licht sehen)", "F", "»Sie werden Ihren Liebling … in einem neuen Licht sehen.«"),
                ("Textteil 6 (Auch wenn Sie keine eigene Katze haben …)", "E", "Priročnik je zanimiv tudi za tiste brez mačke. I ostane odveč."),
            ], ("Textteil 0 („Möchtest du mit mir Ball spielen?” …)", "A"),
               navodilo="Lesen Sie zuerst die Textteile 0 bis 6. Lesen Sie dann die Überschriften (A bis I) und entscheiden Sie, welche Überschrift am besten zu welchem "
                        "Textteil passt. Sie dürfen jede Überschrift und jeden Textteil nur einmal verwenden. Zwei Überschriften sind zu viel."),
            RF("Helfer in der neuen Heimat", [
                ("Wer neu nach Deutschland kommt, ist sich selbst überlassen.", "F", "Pomagajo posebne agencije (»Relocation-Services«)."),
                ("Caterina lebt seit ihrer Kindheit in Berlin.", "F", "V Berlin se je preselila pred nekaj meseci."),
                ("Eva Schmidt hilft den Einwanderern die wichtigsten Dokumente zu besorgen.", "R", "Prijava prebivališča, dovoljenje za bivanje …"),
                ("In Deutschland gibt es immer weniger Relocation-Agenturen.", "F", "Pred desetimi leti 25, danes okoli 150."),
                ("Die meisten Kunden von Bergs Agentur sind Privatpersonen.", "F", "»Auch er hat nur wenige Privatpersonen als Kunden.«"),
                ("Ternes will, dass die Ausländer genug Zeit und Energie für ihre Arbeit haben.", "R", "»sollen sie den Kopf frei haben und sich ganz auf ihren Job konzentrieren«."),
            ], ("Nicht sehr viele Leute ziehen nach Deutschland.", "F"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            FR("Helfer in der neuen Heimat", [
                ("Wann kam Caterina nach Deutschland?", "Vor ein paar Monaten.", "»vor ein paar Monaten mit ihrem Ehemann nach Berlin umzog«."),
                ("Was gibt Caterina heute ein gutes Gefühl, wenn sie an Hilfe denkt?", "Dass sie immer anrufen kann.", "»Aber es ist gut zu wissen, dass ich immer anrufen kann.«"),
                ("Was ist das Hauptziel der Agentur Irema?", "Dass sich die Leute schnell einleben.", "»dass sich die Leute hier schnell einleben und sich wohlfühlen«."),
                ("Wo bekommen die Relocation-Agenturen die meisten Kontakte?", "(In Personalabteilungen) in großen Unternehmen.", "Najpomembnejše stranke so kadrovske službe."),
                ("Wie reagieren ausländische Arbeiter, wenn sich ihre Familien in Deutschland nicht wohlfühlen?", "Sie sind unzufrieden und demotiviert.", "Ternesov navedek."),
                ("Warum sind die Agenturen professioneller geworden?", "Weil ihre Mitarbeiter ausgebildet werden.", "»zu zertifizierten Beratern ausgebildet«."),
            ], ("Warum können Ausländer viele Formulare nicht ausfüllen?", "Weil sie sie nicht verstehen."),
               navodilo="Beantworten Sie kurz die folgenden Fragen. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LMC("Knigge ist in!", [
                (["der", "den", "dem", "des"], "B", "»erblicken« + tožilnik: »den Gastgeber«."),
                (["zur", "für die", "mit der", "auf der"], "A", "»zur Begrüßung« (v pozdrav)."),
                (["verhält", "zeigt", "schaut", "benimmt"], "C", "»dieser schaut irritiert« (gleda zmedeno); »verhält/benimmt« bi zahtevala »sich«."),
                (["anderer", "andere", "anderen", "anders"], "A", "Krepka končnica po »ein«: »ein anderer Gast«."),
                (["später", "jetzt", "früher", "sofort"], "D", "»nicht immer sofort zu erkennen«."),
                (["hilfreich", "behilflich", "hilflos", "helfend"], "A", "»es ist hilfreich« (koristno); »behilflich« se rabi za osebe."),
                (["starre", "starren", "starr", "starrer"], "B", "»keine starren Regeln« (šibka končnica po »keine«)."),
                (["bevor", "vor", "seit", "seitdem"], "C", "»seit vielen Jahren« (predlog + dajalnik)."),
                (["über", "unten", "oben", "unter"], "D", "»unter dem Einfluss« (pod vplivom)."),
                (["als", "für", "wie", "zu"], "A", "»als Gast« (kot gost)."),
            ], (["eingeladen", "einlade", "einlud", "einlädt"], "A"),
               navodilo="Lesen Sie den folgenden Text und markieren Sie für jede Lücke den Buchstaben (A, B, C oder D) mit der richtigen Lösung. Nur eine Lösung ist richtig."),
            LU("Die beste Bio-Mensa", [
                ("des", "Rodilnik: »die beste Bio-Mensa des Jahres«."),
                ("werden", "Trpnik: »werden … verkauft«."),
                ("damit", "Namen z drugim osebkom: »damit du sofort erkennen kannst«."),
                ("sich", "»es handelt sich um« (gre za)."),
                ("einen", "»Für einen kleinen Preis«."),
                ("zu", "»sicher sein, … genießen zu können«."),
                ("man", "»man hat das Gefühl«."),
                ("etwas", "»seinem Körper etwas Gutes tun«."),
                ("diese / die", "»genau diese Kombination«."),
                ("aus", "»aus Produkten … zubereitet«."),
            ], "dem", navodilo="Ergänzen Sie sinngemäß."),
            WB("Christiane Paul: „Das Leben ist eine Öko-Baustelle”", [
                ("wissen", "bewusst", "»ökologisch bewusst leben«."),
                ("sich interessieren", "Interesse", "»Interesse an ökologischen Fragen haben«."),
                ("Einkauf", "eingekauft", "Perfekt: »habe … eingekauft«."),
                ("spät", "später", "»später als Ärztin« (pozneje)."),
                ("zählen", "Zahlen", "»die alarmierenden Zahlen«."),
            ], ("schauspielern", "Schauspielerin"), navodilo="Ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
        ],
    },
    2: {
        "A": [SCHULEN],
        "B": [
            ERG("Erster Micky Maus-Comic in Deutschland", [
                ("Früher ärgerten sich viele Mütter, weil ihre Kinder nicht die ___ machten, sondern die Micky Maus-Hefte lasen.", "Hausaufgaben", "»statt deine Hausaufgaben zu machen«."),
                ("Aber in den 80ern haben die Kinder ihre Freizeit lieber vor dem ___ verbracht.", "Computer", "»Die haben viel lieber am Computer gespielt.«"),
                ("Das allererste Micky Maus-Heftchen ist in Deutschland am 29. ___ 1951 erschienen.", "August", "»am 29. August 1951«."),
                ("Obwohl die Heftchen ___ waren, hatten die Kinder daran nur wenig Interesse.", "farbig / in Farbe / farbgedruckt", "»die vollkommen in Farbe gedruckten Heftchen«."),
                ("Am Kiosk wurde nur die ___ der ersten Auflage verkauft.", "Hälfte", "»nur die Hälfte der Auflage«."),
                ("Den Rest der Comics bekamen die ___ umsonst.", "Schulkinder", "Ostanek so razdelili šolarjem."),
                ("Ein gut erhaltenes Exemplar von damals kann man heute für ___ Euro verkaufen.", "6000", "»für sage und schreibe 6000 Euro«."),
                ("Dagobert Duck ist kein Held, weil ihm nur sein ___ wichtig ist.", "Geld", "»der nur Augen für sein Geld hat«."),
                ("Donald Duck, Dagoberts Neffe, hat die wahren ___.", "Fans", "»die wahren Fans zittern und fühlen mit Donald Duck«."),
                ("Im ersten Heftchen ___ Donald seiner Daisy 10 Mark für wohltätige Zwecke.", "gibt / schenkt", "»damit er sie seiner angebeteten Daisy … schenken kann«."),
            ], ("Der Ausdruck „Micky Maus-Heftchen lesen” bedeutete in den 80ern, dass man sich mit keiner ___ Tätigkeit beschäftigt.", "sinnvollen"),
               navodilo="Ergänzen Sie sinngemäß."),
        ],
    },
    3: [
        PIS("E-Mail", "Ihre Freundin Anna Schmidt studiert zurzeit in Slowenien. Sie hat eine interessante Internet-Seite von einem Sportverein gefunden und lädt Sie "
            "zu einer Aktivität ein. Schreiben Sie ihr eine E-Mail (anna.schmidt@gmail.com) und berücksichtigen Sie dabei folgende Inhaltspunkte:\n\n"
            "Ihr Name: Peter/Petra Novak. Vergessen Sie bitte nicht Anrede und Gruß.", [
            "Dank für die Einladung,", "Grund/Gründe für die Absage,", "Vorschläge für andere Aktivitäten.",
        ], "100–120", [
            "## Zgradba e-pisma",
            ("Polje BETREFF (npr. »Deine Einladung«), nagovor »Liebe Anna,«.", "Neformalni slog, tikanje."),
            ("1. iztočnica: zahvala za povabilo.", "»Vielen Dank für deine Einladung …«"),
            ("2. iztočnica: razlogi za odpoved (izpiti, poškodba, drugi načrti).", "»Leider kann ich nicht, weil …«"),
            ("3. iztočnica: predlog drugih dejavnosti.", "»Wie wäre es mit …?«"),
            ("Pozdrav »Viele Grüße« in ime.", "100–120 besed."),
        ], 12),
        AUF("Schreiben Sie einen Aufsatz zu einem der beiden Themen. Unterstreichen Sie das gewählte Thema. Drücken Sie Ihre eigene Meinung aus "
            "und führen Sie möglichst viele Beispiele bzw. Argumente an.", ["Thema 1: Das Beste, was der Mensch geschaffen hat ...",
            "Thema 2: Die ersten Freundschaften vergisst man nie"], "220–250", [
            "## Načrt",
            ("Uvod: tema in stališče.", "Naslov teme podčrtaj."),
            ("1. tema: izberi izum ali stvaritev (npr. tisk, medicina, internet, umetnost) in utemelji, zakaj je najboljša.", "Primeri."),
            ("2. tema: prva prijateljstva iz otroštva; zakaj ostanejo v spominu, kaj smo se ob njih naučili.", "Lastne izkušnje."),
            ("Jedro: 2–3 odstavki z argumenti in primeri; povezovalci.", "Zahtevnejše strukture."),
            ("Sklep: stališče z drugimi besedami.", "220–250 besed."),
        ], 18),
    ],
}

VR = {
    1: {
        "A": [
            RF("Die Kunst des Lächelns", [
                ("Das Lächeln als Heilmittel hilft Schmerzen auszuhalten.", "R", "»lässt Schmerzen besser ertragen«."),
                ("Tritt das Lächeln erst nach einer halben Sekunde auf, ist es nicht echt.", "R", "Pristen nasmeh se pojavi v pol sekunde."),
                ("Frauen erkennen das echte Lächeln besser als Männer.", "R", "Ženske »können besser einschätzen, ob ein Lächeln ernst ist«."),
                ("Das Lächeln hat eine universelle und zeitlose Bedeutung.", "F", "Pomen se razlikuje med kulturami in se je skozi čas spreminjal."),
                ("Das Lächeln von Briten wirkt entspannt.", "F", "Daje »den Eindruck von Anstrengung«."),
                ("Für Inder ist das Lächeln Zeichen einer entspannten Persönlichkeit.", "R", "Nasmeh kaže »geistiges Gleichgewicht und eine große innere Ruhe«."),
            ], ("Lächeln ist nicht gut für die Gesundheit.", "F"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            FR("Zeitzeugen als Gedächtnis der Nation", [
                ("Welches dramatische Ereignis erlebte Savina Draak als Kind?", "Eine Sturmflut.", "Viharni val leta 1962 v Hamburgu."),
                ("Wer gab die Idee für das Zeitzeugen-Archiv Gedächtnis der Nation?", "Guido Knopp und Hans-Ulrich Jörges.", "»auf Initiative des TV-Historikers Guido Knopp und des Stern-Journalisten Hans-Ulrich Jörges«."),
                ("Welche Rolle spielt der Bundespräsident beim Gedächtnis der Nation?", "Er ist Schirmherr.", "»unter der Schirmherrschaft von dem Bundespräsidenten«."),
                ("Auf welche Weise wird das Archiv aktualisiert?", "Mit Interviews im Videobus. / Mit einem Bus durch Deutschland.", "Videoavtobus potuje po Nemčiji."),
                ("Welche Rolle haben die regionalen Medien?", "Sie geben praktische Unterstützung. / Sie animieren Zeitzeugen zum Mitmachen.",
                 "Z obvestili o postajah avtobusa spodbujajo priče k sodelovanju."),
                ("Was ist typisch für die westdeutsche Wahrnehmung der DDR-Geschichte?", "(Große) Lücken.", "»unheimlich große Lücken in der Wahrnehmung der DDR-Geschichte«."),
            ], ("Wann erlebte Savina Draak etwas Dramatisches?", "Vor etwa 50 Jahren."),
               navodilo="Beantworten Sie kurz die folgenden Fragen. Die richtigen Lösungen finden Sie nur im Text."),
            ERG("Zeitzeugen als Gedächtnis der Nation", [
                ("Savinas Mutter glaubte, dass das Wasser wegen eines ___ ins Haus kam.", "Rohrbruchs", "»Ihre Mutter dachte zunächst, es handele sich um einen Rohrbruch.« Rodilnik po »wegen«."),
                ("Das Zeitzeugen-Archiv entstand zunächst in Form von einem ___.", "Internet-Portal", "»als ein Internet-Portal entstanden«."),
                ("Die ersten Beiträge im Internet waren ___ von etwa 1600 Teilnehmern.", "Interviews", "»rund 1600 Zeitzeugen-Interviews«."),
                ("Nicht nur Medien, sondern auch ___ tragen zum Konzept des Projekts bei.", "Wirtschaftsunternehmen", "»weitere Medien- und Wirtschaftsunternehmen«."),
                ("Im Videobus sprechen die Menschen über ___ an die deutsch-deutsche Geschichte.", "Erinnerungen", "»Erinnerungen an die deutsch-deutsche Geschichte«."),
                ("Hans-Ulrich Jörges verspricht sich viele Informationen von Leuten aus dem ___.", "Osten des Landes", "»auf große Resonanz im Osten des Landes«."),
            ], ("Die Erinnerungen der Zeitzeugen werden ___ archiviert.", "systematisch"), navodilo="Ergänzen Sie die Sätze. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            WB("Die Ergebnisse der Shell-Jugendstudie", [
                ("herkommen", "Herkunft", "»je nach sozialer Herkunft«."),
                ("Verstärkung", "verstärkt", "Prislov: »sich verstärkt mit Lesen befassen« (vedno bolj)."),
                ("Vielfalt", "vielfältige", "»vielfältige soziale Kontakte« (tožilnik množine brez člena)."),
                ("zugehen", "Zugang", "»Zugang zum Internet«."),
                ("schneiden", "Schnitt / Durchschnitt", "»im Schnitt« (povprečno)."),
            ], ("Unterschied", "unterscheidet"), navodilo="Ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
            LU("Klimawandel", [
                ("beunruhigt", "»Ein Thema, das Jugendliche … beunruhigt« (vznemirja)."),
                ("verändernde", "»durch das sich verändernde Klima« (sedanji deležnik)."),
                ("unterschiedliche", "»drei unterschiedliche Typisierungen«."),
                ("Schuld", "»jemandem die Schuld geben« (pripisati krivdo)."),
                ("halten", "»etwas für ein Problem halten«."),
                ("ausgehen", "»davon ausgehen, dass …« (izhajati iz tega)."),
                ("unternehmen", "»etwas gegen etwas unternehmen«."),
                ("Konsequenzen", "»Konsequenzen ziehen« (potegniti posledice)."),
                ("Verhalten", "»ein umweltbewusstes Verhalten«."),
                ("Verbrauch", "»mit geringerem Verbrauch« (poraba goriva)."),
            ], "das", navodilo="Setzen Sie die entsprechenden Wörter aus dem Kasten in den unteren Text ein. Sie können jedes angegebene Wort nur einmal verwenden. "
                               "Nicht alle Wörter passen in den Text. (Kasten: das, Konsequenzen, Schuld, ausgehen, beunruhigt, halten, Versuch, Verhalten, unterschiedliche, "
                               "Zukunft, unternehmen, anderes, benehmen, Verbrauch, bedeuten, verändernde)"),
            UM("Zauberpilze: Halluzinogene Wirkung verändert die Persönlichkeit", [
                ("ist … messbar", "Die Wirkung der Droge ___ auch nach einem Jahr ___.", "kann … gemessen werden / lässt sich … messen",
                 "Pridevnik na »-bar« izraža možnost: »kann … werden« ali »lässt sich«."),
                ("Der in einer Studie gemessene Effekt", "Der Effekt, ___, sei auch positiv zu bewerten.",
                 "der in einer Studie gemessen wurde / den man in einer Studie gemessen hat", "Deležniški prilastek razvežeš v oziralni odvisnik."),
                ("nach der Behandlung mit den Zauberpilzen", "60 Prozent der Teilnehmer waren mehr als ein Jahr, ___, viel aufgeschlossener …",
                 "nachdem sie mit den Zauberpilzen behandelt worden waren / nachdem man sie mit den Zauberpilzen behandelt hatte",
                 "Predložno zvezo »nach« razvežeš v odvisnik z »nachdem« (predpreteklik)."),
                ("der Besitz und Verkauf von den Zauberpilzen", "In Deutschland ist es verboten, ___.", "die Zauberpilze zu besitzen und zu verkaufen",
                 "Samostalnika razvežeš v nedoločnika z »zu«."),
                ("„Sind unsere Ergebnisse auf die größere Bevölkerung übertragbar?”", "Die Forscher wissen nicht, ___.", "ob ihre Ergebnisse auf die größere Bevölkerung übertragbar sind",
                 "Premi da/ne vprašanje postane odvisno vprašanje z »ob«; zaimek se spremeni (unsere → ihre)."),
            ], ("die persönlichkeitsverändernden Effekte", "die Effekte, die die Persönlichkeit verändern"), navodilo="Formen Sie die unterstrichenen Satzteile um."),
        ],
    },
    2: {
        "A": [SCHULEN],
        "B": [
            FR("Erster Micky Maus-Comic in Deutschland", [
                ("Was war in den 80ern beliebter als Micky Maus-Heftchen lesen?", "Mit dem Computer spielen.", "»Die haben viel lieber am Computer gespielt.«"),
                ("Wann erschien das erste deutsche Micky Maus-Heft?", "Am 29. August 1951.", "Datum iz posnetka."),
                ("Wie sahen die Hefte aus?", "Sie waren farbig. / Sie waren farbgedruckt.", "»vollkommen in Farbe gedruckt«."),
                ("Wie gut verkaufte sich die erste Auflage?", "Nur die Hälfte.", "Na kiosku so prodali le polovico."),
                ("Was geschah mit dem Rest der ersten Auflage?", "Sie wurde (an Schulkinder) verteilt.", "»umsonst an Schulkinder verteilt«."),
                ("Welchen Wert hat heute ein gut erhaltenes Exemplar von damals?", "Um 6000 Euro.", "Na eBayu."),
                ("Was war für Dagobert am wichtigsten?", "(Sein) Geld.", "»der nur Augen für sein Geld hat«."),
                ("Welche Verwandtschaftsbeziehung hat Donald Duck zu Dagobert?", "Er ist Dagoberts Neffe.", "»Donald Duck, Dagoberts Neffen«."),
                ("Warum hat Donald Duck die wahren Fans?", "Weil er der ewige Verlierer ist.", "»dem ewigen Verlierer«."),
                ("Wofür schenkte Donald seiner Daisy die 10 Mark?", "Für wohltätige Zwecke.", "»für wohltätige Zwecke«."),
            ], ("Welche Bedeutung hatte früher der Ausdruck „Micky Maus-Heftchen” lesen?", "keiner sinnvollen Tätigkeit nachgehen"), navodilo="Antworten Sie kurz."),
        ],
    },
    3: [
        PIS("Leserbrief", "Das Gesundheitsmagazin Fit&Fun hat eine neue Rubrik „Sie kommentieren ...”, in der die Leser gebeten werden, sich zu verschiedenen Themen zu "
            "äußern. Schreiben Sie einen Leserbrief an die Online-Redaktion und\n\nIhr Name: Peter/Petra Novak. Vergessen Sie bitte nicht Anrede und Gruß.", [
            "beschreiben Sie das Sportangebot in Ihrem Ort,", "kommentieren Sie die Bedeutung von Sport für Menschen,",
            "machen Sie Vorschläge für die Motivierung der Jugendlichen für Sport.",
        ], "150–180", [
            "## Zgradba pisma bralca",
            ("Nagovor »Sehr geehrte Redaktion,« in povod (nova rubrika).", "Polformalni slog, vikanje."),
            ("1. iztočnica: športna ponudba v kraju.", "Konkretno: igrišča, društva, cene."),
            ("2. iztočnica: pomen športa (zdravje, druženje, sprostitev).", "Argumenti in primeri."),
            ("3. iztočnica: predlogi, kako mlade motivirati.", "Konjunktiv II: »Man könnte …«"),
            ("Pozdrav »Mit freundlichen Grüßen« in ime.", "150–180 besed."),
        ], 12),
        AUF("Schreiben Sie einen Aufsatz zum folgenden Thema.", ["Jung sein in der Welt von Birgit Vanderbekes Geld oder Leben"], "250–300", [
            "## Načrt",
            ("Uvod: avtorica, delo (Birgit Vanderbeke, „Geld oder Leben“) in teza.", "To leto je bila tema ena sama."),
            ("Jedro: kako pripovedovalka doživlja mladost (družina, šola, prve izkušnje z delom in denarjem).", "Navezuj se na konkretne prizore."),
            ("Primerjava z današnjo mladostjo ali s pričakovanji okolice.", "Dokazi iz besedila."),
            ("Sklep: lastno vrednotenje.", "250–300 besed."),
        ], 18, delo="Birgit Vanderbeke: „Geld oder Leben“"),
    ],
}
