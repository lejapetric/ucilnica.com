# Nemščina, jesenski rok 2012 (M122-251-2-1/2/3 osnovna, M122-252-2-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M122-251-2-4; razlage so naše. Pola 2 ima ta rok dve nalogi po 10 točk.
LETO, ROK = 2012, "jesenski"
DATUM = "petek, 31. avgust 2012"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m122-251-2-1/2013100914332390/?m=1381322003", 2: "https://www.ric.si/mma/m122-251-2-2/2013100914332453/?m=1381322004", 3: "https://www.ric.si/mma/m122-251-2-3/2013100914332564/?m=1381322005"},
    "VR": {1: "https://www.ric.si/mma/m122-252-2-1/2013100914332763/?m=1381322007", 2: "https://www.ric.si/mma/m122-252-2-2/2013100914332894/?m=1381322008", 3: "https://www.ric.si/mma/m122-252-2-3/2013100914332969/?m=1381322009"},
    "ocenjevanje": "https://www.ric.si/mma/m122-251-2-4/2013100914332683/?m=1381322006",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2013100914534644",
}
TOCKE = {("OR", 1): 43, ("OR", 2): 20, ("OR", 3): 30, ("VR", 1): 43, ("VR", 2): 20, ("VR", 3): 30}

VIRI = {
    "Campus Deutschland": ("Nach: Deutsch Perfekt, 5/2010", "Tuji študenti v Nemčiji: Maročan Abdelo in Romunka Cosmina."),
    "Und es war Sommer": ("Nach: www.yaez.de, 12/2010", "Ali počitniška ljubezen preživi vsakdan? Zgodba Janine in Tobija."),
    "Alkoholkonsum bei jungen Menschen": ("Nach: www.deutsch-perfekt.com, 9/2011", "Novica o pitju alkohola med nemško mladino. Besedilo z vrzelmi."),
    "Mode aus dem Internet": ("Nach: Vitamin de, 46/2010", "Mladi oblikovalci prodajajo oblačila na spletu. Vrzeli dopolniš z besedami iz okvirja."),
    "Der Weg zum Führerschein: Endlich mobil": ("Nach: www.landesverkehrswacht.de, 9/2011", "Kako je Patrick naredil vozniški izpit. Besede v oklepajih so ob vrzelih."),
    "Gute Nacht!": ("Nach: Deutsch Perfekt, 6/2010", "Sedem odstavkov o notranji uri, spanju najstnikov in posledicah pomanjkanja spanca."),
    "Felipe Massa": ("Nach: Zusammen, XXV/Nr. 1", "Portret brazilskega dirkača formule 1."),
    "Führerschein – schon mit 17 Jahren": ("Nach: www.br-online.de/kinder, 12/2010", "Vozniški izpit pri 17 letih s spremljevalcem. Podčrtane dele preoblikuješ."),
    "Führerschein mit 17": ("Nach: www.br-online.de/kinder, 12/2010", "Mladi vozniki in spremljana vožnja. Besede v oklepajih so ob vrzelih."),
    "Fahrzeugklassen": ("Nach: www.br-online.de/kinder, 12/2010", "Kratko besedilo o kategorijah vozniškega dovoljenja. Besedilo z vrzelmi."),
    "Holzstifte für Astronauten": ("Nach: Deutsch perfekt, 2/2011", "Prispevek o podjetju Faber-Castell in njegovih svinčnikih."),
    "Hohe Berge – Die Alpen": ("Nach: Vitamin de, Nr. 47, 2010", "Prispevek o Alpah kot življenjskem, kulturnem in naravnem prostoru."),
}

FABER = RF("Holzstifte für Astronauten", [
    ("Nur eine große Firma hat weltweit die führende Position.", "F", "Okoli 1400 manjših podjetij je v svojem področju svetovno vodilnih."),
    ("Die Firma Faber-Castell produziert Stifte seit 300 Jahren.", "F", "Svinčnike izdeluje 250 let."),
    ("Caspar Faber arbeitete zuerst bei einem anderen Bleistifthersteller.", "R", "»war er noch bei einem anderen Bleistiftmacher angestellt«."),
    ("Kurze Zeit darauf machte sich Caspar Faber selbstständig.", "R", "»Wenig später hatte er seine eigene kleine Werkstatt.«"),
    ("Die kleine Firma machte bald Geschäfte im Ausland.", "R", "»Schon früh begann für die Firma die Globalisierung« (New York 1849)."),
    ("Heute wird die Firma von der sechsten Generation geführt.", "F", "Vodi jo osma generacija."),
    ("Die Hälfte der Arbeiter sind in Deutschland.", "F", "Od več kot 7000 zaposlenih jih je v Nemčiji okoli 900."),
    ("Faber-Bleistifte werden im Weltall benutzt.", "R", "Astronavti na vesoljski postaji pišejo z njimi."),
    ("Bleistifte ohne Radiergummi am Ende gefallen den Deutschen.", "R", "»In Deutschland mögen die Leute Bleistifte ohne einen Radiergummi am Ende lieber.«"),
    ("Die Füllfederhalter von Faber-Castell sind auch ein Statussymbol.", "R", "»Ein guter Füllfederhalter ist für sie ein Statussymbol.«"),
], ("Neben China ist auch Deutschland ein wichtiges Exportland.", "R"), navodilo="Markieren Sie in der Tabelle, ob folgende Behauptungen richtig (R) oder falsch (F) sind.")

OR = {
    1: {
        "A": [
            MC("Campus Deutschland", [
                ("Abdelo Bachar", ["bereitete sich nicht auf das Leben in Deutschland vor.", "kam vor sieben Jahren nach Deutschland.", "wollte zuerst nicht in Deutschland bleiben."], "B",
                 "»Als Abdelo Bachar vor sieben Jahren zum Studieren nach Deutschland kam …«."),
                ("Er hatte den Plan,", ["in Deutschland meistens Arabisch zu sprechen.", "sich in Deutschland schnell einzuleben.", "viele arabische Freunde zu finden."], "B",
                 "»wollte er sich so schnell wie möglich integrieren«."),
                ("Für die Ausländer in Deutschland", ["ist das Studium billiger als für die Deutschen.", "ist das Studium teurer als für die Deutschen.",
                                                    "kostet das Studium genausoviel wie für die Deutschen."], "C", "Tujci ne plačajo več kot domači študenti."),
                ("Studenten-Initiativen", ["beschäftigen sich mit Problemen der Ausländerstudenten.", "gibt es an allen deutschen Hochschulen.",
                                           "kommen mit den Ausländerstudenten schwer zurecht."], "A", "Novincem pomagajo pri uradih in dokumentih; obstajajo na »vielen«, ne vseh šolah."),
                ("Die Studenten in Deutschland", ["haben einen festen Stundenplan.", "können nicht sehr viel selbst entscheiden.", "werden durch das Studium selbstständiger."], "C",
                 "Cosmina pravi, da je zaradi študija v Nemčiji postala samostojnejša."),
                ("Cosmina", ["hat vieles nicht so persönlich genommen.", "hatte am Anfang ihres Studiums Schwierigkeiten.", "konnte ihre deutschen Mitstudenten anfangs nicht leiden."], "B",
                 "»Ich wurde ins kalte Wasser geschmissen.« Da stvari ne jemlje osebno, se je naučila šele pozneje."),
            ], ("Für das Studium in Deutschland braucht man", ["am Anfang nicht viele Informationen.", "Erfolg an einer deutschen Schule.", "gute Sprachkenntnisse."], "C"),
               navodilo="Markieren Sie die richtige Antwort (A, B oder C). Nur eine Antwort ist richtig."),
            FR("Und es war Sommer", [
                ("Wo hat Janina ihre Ferien verbracht?", "In der Türkei.", "»von einem Türkeiurlaub mit ihren Eltern«."),
                ("Wie lange war sie im Urlaub mit Tobias zusammen?", "Eine Woche.", "Polovico od dveh tednov: »Sieben Tage lang«."),
                ("Was dachte Janina am letzten Urlaubstag über ihre Beziehung mit Tobias?", "Sie wusste, sie wird ihn nie vergessen.", "»Schon bei der Abreise wusste ich, ich werde ihn nie vergessen.«"),
                ("Welche Erfahrungen haben Janinas Freundinnen mit Urlaubsflirts?", "Es hat (bei ihnen) nie funktioniert.", "»… und es hat nie funktioniert«."),
                ("Wie verliebten sich Janina und Tobias?", "Es hat sofort gefunkt.", "»hat es sofort gefunkt« (takoj je preskočila iskra)."),
                ("Warum können sich Tobias und Janina in den Ferien schwer sehen?", "Sie haben zu unterschiedlichen Zeiten Ferien.", "»weil die beiden zu unterschiedlichen Zeiten Ferien haben«."),
            ], ("Was wird manchmal aus der Sommerliebe?", "Eine Beziehung."), navodilo="Beantworten Sie kurz die folgenden Fragen. Die richtigen Lösungen finden Sie nur im Text."),
            ERG("Und es war Sommer", [
                ("In Deutschland sind die Wohnorte von Janina und Tobias sehr ___.", "entfernt", "300 kilometrov narazen."),
                ("Janina ist immer noch ___ in Tobias.", "verliebt", "»verliebt sein in« (biti zaljubljen v)."),
                ("Viele Jungen ___ sich den Mädchen nicht mehr, wenn der Urlaub vorbei ist.", "melden", "»Meistens haben sich die Typen nicht mehr gemeldet.«"),
                ("Janinas Eltern sind nicht ganz gegen die Beziehung mit Tobias, aber sie sind ein bisschen ___.", "skeptisch", "»Janinas Eltern sind zwar skeptisch …«."),
                ("Janinas Eltern finden Tobias sehr ___.", "nett", "»er ist eine total nette Person«."),
                ("Urlaubslieben sind anders, weil man in den Ferien ohne ___ lebt.", "Stress", "»in der es keinen Stress und keinen grauen Alltag gibt«."),
            ], ("Viele vergessen den Urlaubsflirt, für andere muss die Liebe zu Hause ___.", "weitergehen"),
               navodilo="Ergänzen Sie die Sätze. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LU("Alkoholkonsum bei jungen Menschen", [
                ("jeder", "»jeder zweite Junge« (vsak drugi)."),
                ("die", "»Die letzte Umfrage zeigt …«."),
                ("der", "Rodilnik množine: »die Zahlen der 15-Jährigen«."),
                ("zwischen", "»zwischen 10 und 18 Jahren«."),
                ("pro / in der", "»einmal pro Woche«."),
                ("immer", "»immer mehr Schüler«."),
                ("hoher / großer", "Krepka končnica po »ein zu«: »ein zu hoher Leistungsdruck«."),
                ("man", "»konnte man … nicht erkennen«."),
                ("dürfen / können", "»Alkoholische Getränke dürfen Jugendliche … ab 16 Jahren konsumieren.«"),
                ("Lebensjahr / Geburtstag", "»bis zum 18. Lebensjahr«."),
            ], "aber", navodilo="Lesen Sie den folgenden Text und ergänzen Sie sinngemäß."),
            LU("Mode aus dem Internet", [
                ("Jugendliche", "»Für viele Jugendliche« (tožilnik množine)."),
                ("individuell", "»individuell sein« (biti drugačen)."),
                ("verdienen", "»damit Geld verdienen«."),
                ("der", "»auf der« (na kateri) za »Internetplattform«."),
                ("bieten", "»bieten … ihre Sachen an« (anbieten)."),
                ("wird", "Brezosebni trpnik: »wird … gekauft oder verkauft«."),
                ("wer", "»wer … nichts Passendes … finden kann, wird …«."),
                ("heißt", "»Nicht umsonst heißt es …« (ne zaman se reče)."),
                ("Kreationen", "»ihre Kreationen präsentieren«."),
                ("Grenzen", "»kennt keine Grenzen«."),
            ], "mehr", navodilo="Setzen Sie die entsprechenden Wörter aus dem Kasten in den unteren Text. Sie können jedes angegebene Wort nur einmal verwenden. "
                                "Nicht alle Wörter passen in den Text. (Kasten: bitten, Linien, Grenzen, wer, wo, viel, bieten, individuell, die, Jugendliche, wird, "
                                "verdienen, Kreationen, heißt, der, mehr)"),
            WB("Der Weg zum Führerschein: Endlich mobil", [
                ("kandidieren", "Kandidaten", "»drei von vier Kandidaten«."),
                ("anfangen", "Anfang", "»Am Anfang«."),
                ("monatlich", "Monate", "»Drei Monate vor seinem 17. Geburtstag«."),
                ("Stunde, fahren", "Fahrstunden", "Zloženka v množini."),
                ("praktisch", "Praxis", "»Theorie und Praxis«."),
            ], ("Schein, der Fahren erlaubt", "Führerschein"), navodilo="Ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
        ],
    },
    2: {
        "A": [FABER],
        "B": [
            ERG("Hohe Berge – Die Alpen", [
                ("Heute sind die Alpen ein besonderer ___ für Menschen und Tiere.", "Lebensraum", "»ein besonderer Lebensraum für Menschen und Tiere«."),
                ("Die Alpen galten schon für die Römer als eine ___ Region.", "gefährliche / schreckliche", "»Für die Römer waren die Alpen eine gefährliche Region.«"),
                ("Von Norden nach Süden ist die Länge der Alpen ___ Kilometer.", "400", "Od zahoda proti vzhodu 750 km, od severa proti jugu 400 km."),
                ("Österreich ist das Land mit der größten ___ der Alpen.", "Fläche", "»die größte Fläche der Alpen«."),
                ("Lugano ist eine ___ Stadt in den Alpen.", "schweizerische / große", "»die schweizerische Stadt Lugano« med največjimi mesti."),
                ("In den meisten Alpenländern wird ___ gesprochen.", "Deutsch", "Nemščina povezuje več alpskih držav."),
                ("Im Sommer kann man dort wandern und ___.", "bergsteigen", "»wandern und bergsteigen«."),
                ("Im Winter finden ___ an vielen Orten statt.", "Wettkämpfe", "Tekmovanja v zimskih športih."),
                ("Das vielfältige ___ macht die Alpen zum besonderen Naturraum.", "Klima", "»Die Ursache dafür ist das vielfältige Klima.«"),
                ("Aus dem Osten weht ___ Wind.", "trockener", "»trockener Wind aus dem Osten«."),
            ], ("Die Alpen sind das ___ Gebirge Europas.", "höchste"), navodilo="Ergänzen Sie sinngemäß."),
        ],
    },
    3: [
        PIS("E-Mail", "Sie sind Andrej/Andreja Kovač und machen nach dem beendeten Schuljahr mit den Freunden eine Reise die slowenische Küste entlang. "
            "Schreiben Sie Ihrer Freundin Karin nach Bern eine E-Mail, in der Sie Folgendes beschreiben:\n\nVergessen Sie bitte nicht Anrede und Gruß.", [
            "Ihre Reise,", "den Ort, wo Sie sich im Moment befinden,", "was Sie dort machen.",
        ], "100–120", [
            "## Zgradba e-pisma",
            ("Polje BETREFF (npr. »Grüße von der Küste«), nagovor »Liebe Karin,«.", "Neformalni slog, tikanje."),
            ("1. iztočnica: potovanje (s kom, kako, kod).", "Perfekt."),
            ("2. iztočnica: kraj, kjer si (npr. Piran): lega, znamenitosti.", "Pridevniki."),
            ("3. iztočnica: kaj tam počneš.", "Sedanjik."),
            ("Pozdrav »Viele Grüße« in ime.", "100–120 besed."),
        ], 12),
        AUF("Schreiben Sie einen Aufsatz zu einem der beiden Themen. Unterstreichen Sie das gewählte Thema. Drücken Sie Ihre eigene Meinung aus "
            "und führen Sie möglichst viele Beispiele bzw. Argumente an.", ["Thema 1: Freizeit bedeutet Freiheit", "Thema 2: Der Mensch und die Natur – Freunde oder Feinde?"],
            "220–250", [
            "## Načrt",
            ("Uvod: tema in stališče.", "Naslov teme podčrtaj."),
            ("1. tema: prosti čas kot svoboda izbire; a tudi prezasedenost z dejavnostmi in pritisk.", "Primeri."),
            ("2. tema: človek izkorišča in uničuje naravo, a jo tudi varuje (zaščitena območja, recikliranje).", "Primeri."),
            ("Jedro: 2–3 odstavki z argumenti in primeri; povezovalci.", "Zahtevnejše strukture."),
            ("Sklep: stališče z drugimi besedami.", "220–250 besed."),
        ], 18),
    ],
}

VR = {
    1: {
        "A": [
            ZU("Gute Nacht!", {
                "A": "Wenn man sich nicht gesund schläft", "B": "Schlafmangel hat körperliche Folgen", "C": "Klassifiziert nach der inneren Uhr",
                "D": "Wir sind vom biologischen Rhythmus kaum beeinflussbar", "E": "Jugendliche sind abends lange wach",
                "F": "Wechselnde Arbeitszeiten bringen den Schlaf in Unordnung", "G": "Wer jung ist, braucht ausreichend Schlaf",
                "H": "Schlafen zu einem späteren Zeitpunkt", "I": "Viele wollen nicht auf ihre innere Uhr achten",
            }, [
                ("Textteil 1 (Till Roenneberg und die erste Schulstunde)", "G", "Najstniki zjutraj še »spijo«; potrebujejo dovolj spanca."),
                ("Textteil 2 (Chronobiologe … in verschiedene Chronotypen einzuteilen)", "C", "Razvrščanje ljudi glede na notranjo uro."),
                ("Textteil 3 (In der Pubertät … Spättypen)", "E", "Najstniki gredo pozno spat."),
                ("Textteil 4 (… Menschen im Schichtdienst)", "F", "Izmensko delo poruši notranji ritem."),
                ("Textteil 5 (… Immunsystem geschwächt … Herzkrankheiten und Diabetes)", "B", "Telesne posledice pomanjkanja spanca."),
                ("Textteil 6 (… Mittagsschlaf … Siesta)", "H", "Spanec, nadoknaden popoldne. D in I ostaneta odveč."),
            ], ("Textteil 0 (Viele Deutsche sind oft müde …)", "A"),
               navodilo="Lesen Sie die Überschriften (A bis I) und entscheiden Sie, welche Überschrift am besten zu welchem Text passt. Sie dürfen jede Überschrift nur einmal "
                        "verwenden. Zwei Überschriften sind zuviel."),
            FR("Felipe Massa", [
                ("Welche Stelle bot man ihm bei Ferrari zunächst an?", "Er wurde Testfahrer.", "»wurde er als Testfahrer bei Ferrari angestellt«."),
                ("Wie sieht man, dass ihn die Bewohner eines italienischen Ortes sehr schätzen?", "Man verlieh ihm die Ehrenbürgerschaft.", "Cerignola mu je podelila častno meščanstvo."),
                ("Was machte er als großer Kart-Fan mit seiner Hochzeitsreise?", "Er verschob die Flitterwochen.", "Zaradi dirke »500 miglia della Granja Viana«."),
                ("Was erlitt er beim Unfall im Jahre 2009?", "Eine Gehirnerschütterung.", "»eine schwere Gehirnerschütterung«."),
                ("Wie verhält er sich beim Training?", "Er trainiert ernsthaft.", "»ein ernsthaft trainierender Sportler«."),
                ("Wie kann man seiner Ansicht nach gegen Drogen kämpfen?", "Mit Sport.", "»Das beste Gegenmittel gegen Drogen? – Der Sport …«."),
            ], ("Wann wurde Felipe Massa geboren?", "Am 25. April 1981."), navodilo="Beantworten Sie kurz die folgenden Fragen. Die richtigen Lösungen finden Sie nur im Text."),
            ERG("Felipe Massa", [
                ("Im Jahre ___ wurde Massa zum ersten Mal Formel-1-Sieger.", "2001", "»2001 gewann er mit Sauber«."),
                ("Einige Zeit lang arbeitete er bei Ferrari zusammen mit ___.", "Fernando Alonso", "»arbeitet er Seite an Seite mit Fernando Alonso«."),
                ("Das Jahr 2009 bedeutet eine enorme ___ in seinem Leben.", "Veränderung", "»Vater zu werden stellt eine große Veränderung … dar«."),
                ("Wenn Barichellos Fahrzeug keine so hohe ___ gehabt hätte, wäre der Unfall nicht so schlimm gewesen.", "Geschwindigkeit", "Pri 200 km/h je bil udarec posebno močan."),
                ("Zum Glück ist er beim Unfall nicht ___ geworden.", "blind und stumm", "»hätte ich blind oder stumm werden können«."),
                ("Der ___ vom Spiel „Partita del cuore“ geht dieses Jahr an Telethon.", "Erlös", "»dessen gesamter Erlös an Telethon … überwiesen wird«."),
            ], ("Felipe Massa kommt aus ___.", "Brasilien"), navodilo="Ergänzen Sie die Sätze. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            UM("Führerschein – schon mit 17 Jahren", [
                ("wenn ein Erwachsener sie begleitet", "…, wenn ___.", "sie von einem Erwachsenen begleitet werden", "Tvornik spremeniš v trpnik."),
                ("dass man mit 16 Jahren Fahrstunden nimmt", "Es ist erlaubt, ___.", "mit 16 Jahren Fahrstunden zu nehmen", "Odvisnik z »dass man« skrčiš v nedoločnik z »zu«."),
                ("Nach der bestandenen theoretischen Fahrprüfung", "___, kann der Jugendliche … die praktische Prüfung machen.",
                 "Nachdem der Jugendliche die theoretische Fahrprüfung bestanden hat", "Predložno zvezo »nach« razvežeš v odvisnik z »nachdem«."),
                ("muss man den vorgeschriebenen Beifahrer eintragen", "In dieses Blatt ___.", "muss der vorgeschriebene Beifahrer eingetragen werden",
                 "Trpnik z naklonskim glagolom: »muss … eingetragen werden«."),
                ("Mit 18 Jahren", "___, bekommt man dann einen Führerschein …", "Wenn man 18 Jahre alt ist / Wenn man 18 Jahre alt wird",
                 "Predložno zvezo razvežeš v časovni odvisnik z »wenn«."),
            ], ("eines erfahrenen Beifahrers", "eines Beifahrers, der erfahren ist"), navodilo="Formen Sie die unterstrichenen Textteile um."),
            WB("Führerschein mit 17", [
                ("gefährlich", "Gefahr / Gefahren", "»die Gefahr einschätzen«."),
                ("Risiko", "riskant", "Prislov: »Sie fahren riskant.«"),
                ("fünf", "Fünfte", "»jeder Fünfte« (vsak peti)."),
                ("tot", "getötet", "Trpnik: »verletzt oder getötet wird«."),
                ("Vorsicht", "vorsichtig / vorsichtiger", "»fahren sie vorsichtiger«."),
                ("Ähnlichkeit", "ähnlich", "»Es ist ähnlich, wie …«."),
                ("Eingriff", "eingreifen", "»kann nicht eingreifen« (poseči)."),
                ("tun", "Tat", "»mit Rat und Tat zur Seite stehen«."),
                ("Gewinn", "gewonnen", "Perfekt: »Sicherheit gewonnen haben«."),
                ("kritisieren", "Kritiker", "»Kritiker befürchten …«."),
            ], ("fahren", "Fahrer"), navodilo="Ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
            LU("Fahrzeugklassen", [
                ("ohne", "»ohne die entsprechende Fahrerlaubnis«."),
                ("als", "Primerjava: »nicht schneller als 45 km/h«."),
                ("den", "Oziralni zaimek v tožilniku za »der Pkw-Führerschein«."),
                ("sich", "»sich ans Steuer setzen«."),
                ("eines", "Rodilnik: »ans Steuer eines Lastwagens«."),
            ], "einen", navodilo="Lesen Sie den folgenden Text und ergänzen Sie sinngemäß."),
        ],
    },
    2: {
        "A": [FABER],
        "B": [
            FR("Hohe Berge – Die Alpen", [
                ("Was sind die Alpen für Menschen und Tiere?", "Ein besonderer Lebensraum.", "Iz uvoda prispevka."),
                ("Wer fürchtete sich schon in der Vergangenheit vor den Alpen?", "Die (alten) Römer.", "»montes horribilis«."),
                ("Wie viele Länder teilen sich das Gebirge?", "8 / acht", "»Acht Staaten teilen sich das Gebirge.«"),
                ("Welches Land hat die größte Fläche der Alpen?", "Österreich.", "Sledijo Italija, Francija in Švica."),
                ("Wie hoch ist der Mont Blanc?", "4810 Meter.", "Najvišji vrh Alp."),
                ("Wie wird im italienischen Südtirol gesprochen?", "Deutsch.", "»auch … im italienischen Südtirol«."),
                ("Welche Sportveranstaltungen gibt es in den Alpen im Winter?", "Wettkämpfe im Wintersport.", "»An vielen Orten finden Wettkämpfe im Wintersport statt.«"),
                ("Was macht die Alpen zum besonderen Naturraum?", "Das vielfältige Klima.", "»Die Ursache dafür ist das vielfältige Klima.«"),
                ("Aus welcher Richtung kommt die feuchte Luft in die Alpen?", "Aus dem Westen.", "»feuchter [Wind] aus dem Westen«."),
                ("Was verursacht das Schmelzen der Gletscher?", "Die Erwärmung (des globalen Klimas).", "»Die Erwärmung des globalen Klimas lässt … die Gletscher schmelzen.«"),
            ], ("Wo befinden sich die Alpen?", "In Europa."), navodilo="Antworten Sie kurz."),
        ],
    },
    3: [
        PIS("E-Mail", "Sie sind Andrej/Andreja Kovač und machen nach dem beendeten Schuljahr mit den Freunden eine Reise die slowenische Küste entlang. "
            "Schreiben Sie Ihrer Freundin Karin nach Bern eine E-Mail, in der Sie Folgendes beschreiben:\n\nVergessen Sie bitte nicht Anrede und Gruß.", [
            "Ihre Reise,", "den Ort, wo Sie sich im Moment befinden,", "was Sie dort machen,", "Ihre Pläne für den Rest der Ferien.",
        ], "150–180", [
            "## Zgradba e-pisma",
            ("Polje BETREFF, nagovor »Liebe Karin,«.", "Neformalni slog, tikanje."),
            ("1.–3. iztočnica: potovanje, kraj, dejavnosti.", "Vsaki iztočnici svoj odstavek."),
            ("4. iztočnica: načrti za preostanek počitnic.", "Futur ali sedanjik s časovnim prislovom."),
            ("Pozdrav in ime.", "150–180 besed."),
        ], 12),
        AUF("Schreiben Sie einen Aufsatz zum folgenden Thema.", ["Welche Erfahrungen machte die Erzählerin in ihren Studentenjobs und welche Wirkung hatte das auf "
                                                              "ihre Einstellung zur Konsumgesellschaft?"], "250–300", [
            "## Načrt",
            ("Uvod: avtorica, delo (Birgit Vanderbeke, „Geld oder Leben“) in teza.", "To leto je bila tema ena sama."),
            ("Jedro 1: izkušnje pripovedovalke s študentskimi deli.", "Navezuj se na konkretne prizore."),
            ("Jedro 2: kako so te izkušnje vplivale na njen odnos do potrošniške družbe.", "Dokazi iz besedila."),
            ("Sklep: lastno vrednotenje.", "250–300 besed."),
        ], 18, delo="Birgit Vanderbeke: „Geld oder Leben“"),
    ],
}
