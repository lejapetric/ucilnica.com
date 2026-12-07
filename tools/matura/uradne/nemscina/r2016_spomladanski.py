# Nemščina, spomladanski rok 2016 (M161-251-1-1/2/3 osnovna, M161-252-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M161-251-1-4; razlage so naše. Transkripcij posnetkov RIC za ta rok ni objavil,
# zato razlage pri poli 2 izhajajo iz ključa in nalog.
LETO, ROK = 2016, "spomladanski"
DATUM = "ponedeljek, 6. junij 2016"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m161-251-1-1/2016101211581185/?m=1476266234", 2: "https://www.ric.si/mma/m161-251-1-2/2016101211581263/?m=1476266235", 3: "https://www.ric.si/mma/m161-251-1-3/2016101211581312/?m=1476266236"},
    "VR": {1: "https://www.ric.si/mma/m161-252-1-1/2016101211581631/?m=1476266239", 2: "https://www.ric.si/mma/m161-252-1-2/2016101211581749/?m=1476266240", 3: "https://www.ric.si/mma/m161-252-1-3/2016101211581831/?m=1476266241"},
    "ocenjevanje": "https://www.ric.si/mma/m161-251-1-4/2016101211581526/?m=1476266237",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2016101309152274",
}
TOCKE = {("OR", 1): 43, ("OR", 2): 12, ("OR", 3): 30, ("VR", 1): 43, ("VR", 2): 12, ("VR", 3): 30}

VIRI = {
    "Ein Wörterbuch für Schulen und Universitäten": ("Nach: Deutsch Perfekt, 10/2008", "Intervju z Georgom Coxom, ki govori 64 jezikov in je izdal slovar v 225 jezikih."),
    "Es ist schön, zu erfinden": ("Nach: Große Menschen in ihrer Zeit, Max Huber Verlag, 2010", "Življenjepis Rudolfa Diesla in zgodba o nastanku dizelskega motorja."),
    "Mobbing hat schlimme Folgen": ("Nach: news4kids.at, 2013", "Kratko besedilo o dolgoročnih posledicah trpinčenja. Besedilo z vrzelmi."),
    "Gratisstudium über das Internet": ("Nach: deutsch-perfekt.com, 2013", "Novica o brezplačnih spletnih tečajih Coursera. Za vsako vrzel izbereš eno od štirih možnosti."),
    "Franken: Auf der Bierstraße": ("Nach: deutsch-perfekt.com, 2013", "Kratko besedilo o pivovarnah v Frankovski. Besede v oklepajih so ob vrzelih."),
    "Nachrichten aktuell": ("Nach: Deutsch Perfekt, 8/2012", "Sedem kratkih novic iz Nemčije."),
    "John Doyle über Deutsche Partys": ("Nach: Deutsch Perfekt, 11/2012", "Američan John Doyle šaljivo opisuje, kako potekajo zabave v Nemčiji."),
    "500 Jahre alte Weltkarte in München entdeckt": ("Nach: krone.at, 2012", "Novica o najdbi Waldseemüllerjevega zemljevida sveta. Besedilo z vrzelmi."),
    "Ferien ohne Schlaf": ("Nach: krone.at, 2012", "Besedilo o težavah s spanjem na dopustu. Besede v oklepajih so ob vrzelih."),
    "USA: Millionen Haushalte ohne Strom": ("Nach: kurier.at, 2012", "Novica o izpadu elektrike v ZDA po neurjih; podčrtane dele je treba preoblikovati."),
    "Wohnen für Hilfe": ("Slušni posnetek RIC", "Prispevek o projektu, v katerem študenti živijo pri starejših in jim pomagajo."),
    "Ärztenotstand in der Slowakei": ("Slušni posnetek RIC", "Prispevek o množičnih odpovedih zdravnikov na Slovaškem."),
}

WOHNEN = ERG("Wohnen für Hilfe", [
    ("Ein Zimmer im Studentenwohnheim kostet monatlich mehr als ___ Euro.", "300", "Število iz posnetka."),
    ("Das Projekt hat bei den ___ Menschen kaum Interesse geweckt.", "älteren", "Pridevnik s šibko končnico po »den«."),
    ("Durch das Projekt können sowohl Jugendliche als auch ältere Menschen voneinander ___.", "lernen", "»voneinander lernen«."),
    ("Die Studenten kümmern sich um den ___, Behördenwege, Gartenarbeit und Haustiere.", "Haushalt", "Pomagajo pri gospodinjstvu."),
    ("Auch eine 93-jährige Rentnerin hat sich auf das Zusammenleben mit einer anderen ___ eingelassen.", "Generation", "Sobivanje dveh generacij."),
    ("Wenn sich die Studenten und die älteren Menschen kennenlernen, entscheiden sich einige später auch für die ___.", "Wohngemeinschaft", "Nekateri nato živijo skupaj."),
], ("Die hohen Immobilienpreise haben das Wohnen zum ___ gemacht.", "Luxus"), navodilo="Ergänzen Sie sinngemäß.")

OR = {
    1: {
        "A": [
            RF("Ein Wörterbuch für Schulen und Universitäten", [
                ("Georg Cox meint, dass man die Grammatik vor den Vokabeln lernen soll.", "F", "»Wenn man 1000 Wörter gelernt hat, fängt man mit Grammatik an.«"),
                ("Er verbessert seinen Wortschatz, indem er liest.", "R", "»Ich nehme ein Buch in einer bestimmten Sprache …«"),
                ("Im Wörterbuch von Cox wird ein Wort in zwei Sprachen übersetzt.", "F", "8000 pojmov v 225 jezikih."),
                ("Das Wörterbuch von Cox ist ein Projekt, das er ganz allein gemacht hat.", "F", "»mit sehr vielen Übersetzungsbüros«."),
                ("Er meint, dass kleinere Sprachen bald nicht mehr existieren werden.", "R", "»weil sie aussterben«."),
                ("Die Sprache, die ihm am besten gefällt, gehört zu den kleineren Sprachen.", "R", "Chinook ima le 2000 besed."),
            ], ("Georg Cox hat als Erwachsener angefangen Sprachen zu lernen.", "F"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            FR("Es ist schön, zu erfinden", [
                ("Was konzentrierte sich durch die Einführung der Dampfmaschinen in den großen Fabriken?", "Die wirtschaftliche Macht.", "»die wirtschaftliche Macht in den großen Fabriken zu konzentrieren«."),
                ("Durch welche Maschinen bekam Diesel eine neue Idee?", "Durch Eismaschinen.", "»seine Erfahrung mit Eismaschinen«."),
                ("Wodurch sollte der Motor einen guten Wirkungsgrad haben?", "Durch die hohe Verdichtung.", "»Durch die hohe Verdichtung … müsste ein solcher Motor einen viel besseren Wirkungsgrad haben.«"),
                ("In welchem Jahr begann weltweit die Produktion von Dieselmotoren?", "1897.", "»In demselben Jahr« (1897) se je gradnja začela v Evropi in ZDA."),
                ("In welchem Land verbrachte Diesel seine Kinderjahre?", "In England.", "V Harwichu je kot otrok živel z družino."),
                ("Wie starb er?", "Er stürzte sich ins Wasser. / Er ertrank.", "»stürzte er sich nachts vom Schiff in die Nordsee und ertrank«."),
            ], ("Wer war Rudolf Diesel?", "Ein Ingenieur."), navodilo="Beantworten Sie kurz die folgenden Fragen. Die richtigen Lösungen finden Sie nur im Text."),
            ERG("Es ist schön, zu erfinden", [
                ("Teure und große Dampfmaschinen bedrohten ___.", "die kleinen Betriebe und das Handwerk", "»drohten … die kleinen Betriebe und das Handwerk zu vernichten«."),
                ("Der erste Dieselmotor wurde in ___ gebaut.", "Augsburg", "Maschinenfabrik Augsburg."),
                ("Der neue Motor war im Vergleich zu den Dampfmaschinen ___.", "sparsamer / billiger / besser", "»der an Sparsamkeit alle bisher bekannten Wärmekraftmaschinen weit übertraf«."),
                ("Als Diesel 1912 den Erfinder Th. A. Edison traf, war er sehr ___.", "krank / schwach / glücklich", "Zdravje je bilo načeto; hkrati je bil to eden zadnjih srečnih dni."),
                ("1913 reiste Diesel mit ___ nach Harwich.", "dem Dampfer / dem Schiff", "S parnikom »Dresden«."),
                ("Es plagten ihn ___ und auch Zweifel über den Nutzen vom Fortschritt.", "Sorgen", "»Überwältigt von Sorgen …«"),
            ], ("Es war wie ein ___, dass bei dem Versuch Diesel und sein Mechaniker nicht verletzt worden sind.", "Wunder"),
               navodilo="Ergänzen Sie die Sätze. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LU("Mobbing hat schlimme Folgen", [
                ("macht", "»jemandem das Leben schwer machen«."),
                ("zum", "»zum Alltag gehören«."),
                ("denen", "Oziralni zaimek v dajalniku množine: »Mitschüler, denen gar nicht bewusst ist …«."),
                ("was", "»was sie damit anrichten«."),
                ("eines / der / von", "»das Leben eines Menschen« (rodilnik)."),
                ("fühlt", "»sich schlecht fühlen«."),
                ("mit", "»mit anderen zusammenarbeiten«."),
                ("werden", "Trpnik z naklonom: »darf nicht unterschätzt werden«."),
                ("Fall", "»auf jeden Fall« (vsekakor)."),
                ("zu", "Nedoločnik z »zu«: »Wegen …, Kindern zu helfen«."),
            ], "dass", navodilo="Ergänzen Sie den Text sinngemäß."),
            LMC("Gratisstudium über das Internet", [
                (["Vergangenheit", "Auskunft", "Zukunft", "Zugang"], "C", "»in Zukunft« (v prihodnje)."),
                (["Betrieb", "Unternehmen", "Firma", "Abteilung"], "B", "»das amerikanische Unternehmen« (srednji spol; »Firma« je ženskega)."),
                (["teilnehmende", "teilgenommen", "teilgenommenen", "teilnehmenden"], "D", "Sedanji deležnik s šibko končnico po »den«: »den teilnehmenden Universitäten«."),
                (["höchste", "hohe", "hohen", "höherer"], "C", "»mit hohen Studiengebühren« (dajalnik množine)."),
                (["deren", "der", "dessen", "den"], "B", "»sagte … der Frankfurter Allgemeinen Zeitung« (dajalnik ženskega spola)."),
                (["an", "auf", "zur", "zu"], "D", "»zu etwas führen«."),
                (["als", "wie", "den", "in dem"], "A", "»München als Studienort«."),
                (["in", "im", "auf", "am"], "B", "»im Angebot haben«."),
                (["gestiegen", "steigt", "steigern", "gesteigert"], "A", "Perfekt: »ist gestiegen«."),
                (["Sie", "uns", "sich", "Ihnen"], "C", "»sich einschreiben« (vpisati se)."),
            ], (["Statt", "Wegen", "Trotz", "Außerdem"], "A"),
               navodilo="Lesen Sie den folgenden Text und markieren Sie für jede Lücke den Buchstaben (A, B, C oder D) mit der richtigen Lösung. Nur eine Antwort ist richtig."),
            WB("Franken: Auf der Bierstraße", [
                ("Lage", "liegen", "»Am Weg … liegen sehr bekannte Brauereien.«"),
                ("theoretisch", "Theorie / Theorien", "»Die Theorie lernen Besucher …«."),
                ("erfahren", "Erfahrung / Erfahrungen", "»Praktische Erfahrungen bekommen sie …«."),
                ("drei Tage lang", "dreitägige", "Pridevnik: »Der dreitägige große Braukurs«."),
                ("Brauen des Biers", "Bierbrauen", "Zloženka."),
            ], ("südlich", "Süden"), navodilo="Ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
        ],
    },
    2: {
        "A": [WOHNEN],
        "B": [
            RF("Ärztenotstand in der Slowakei", [
                ("Die Regierung verlangt von den Ärzten, dass sie trotz Kündigung arbeiten.", "R", "Izredni ukrep zahteva, da zdravniki pridejo na delo."),
                ("Die Menschen, die operiert oder untersucht werden sollen, regen sich am Telefon auf.", "F", "Po telefonu se odzivajo mirno."),
                ("Die akuten Fälle können die Ärzte nicht mehr versorgen.", "F", "Ključ: F; nujne primere še oskrbijo."),
                ("Im Kinderkrankenhaus in Bratislava fehlen in der Kinderchirurgie die meisten Ärzte.", "R", "Ključ: R."),
                ("Viele Ärzte lassen sich krankschreiben.", "R", "Ključ: R."),
                ("Die Ärzte verdienen 300 Euro im Monat.", "F", "Plača naj bi se zvišala za 300 evrov."),
            ], ("In der Slowakei kann schon bald das Gesundheitssystem zusammenbrechen.", "R"), navodilo="Markieren Sie in der Tabelle, ob folgende Behauptungen richtig (R) oder falsch (F) sind."),
        ],
    },
    3: [
        PIS("Antwortbrief", "Sie heißen Bojan/Bojana Novak aus Ljubljana und feierten vor Kurzem Ihren Geburtstag. Von Ihrer Brieffreundin Bettina aus Wien, die zur "
            "Geburtstagsparty nicht kommen konnte, erhielten Sie Geburtstagswünsche. Sie antworten ihr und äußern sich zu folgenden Punkten:\n\n"
            "Vergessen Sie bitte nicht Anrede und Gruß.", [
            "Dank für die Wünsche,", "Beschreibung der Party,", "Geburtstagsüberraschung.",
        ], "120–150", [
            "## Zgradba osebnega pisma",
            ("Nagovor (»Liebe Bettina,«).", "Neformalni slog."),
            ("1. iztočnica: zahvala za voščilo.", "»Vielen Dank für deine lieben Wünsche!«"),
            ("2. iztočnica: opis zabave (kje, kdo, hrana, glasba).", "Preteklik."),
            ("3. iztočnica: presenečenje (darilo, gost, torta).", "»Stell dir vor, …«"),
            ("Pozdrav (»Liebe Grüße«) in ime.", "120–150 besed."),
        ], 12),
        AUF("Schreiben Sie einen Aufsatz zu einem der beiden Themen. Unterstreichen Sie das gewählte Thema. Drücken Sie Ihre eigene Meinung aus "
            "und führen Sie möglichst viele Beispiele bzw. Argumente an.", ["Thema 1: Phantasiereise in meine berufliche Zukunft", "Thema 2: Alles Bio oder was?"], "220–250", [
            "## Načrt",
            ("Uvod: tema in stališče.", "Naslov teme podčrtaj."),
            ("1. tema: kako si predstavljaš svoj poklic čez 10–15 let (delo, kraj, sodelavci, tehnologija).", "Prihodnjik, konjunktiv II."),
            ("2. tema: ekološka hrana (zdravje, okolje) proti ceni in zaupanju v oznake.", "Pretehtaj obe strani."),
            ("Jedro: 2–3 odstavki z argumenti in primeri; povezovalci.", "Zahtevnejše strukture."),
            ("Sklep: stališče z drugimi besedami.", "220–250 besed."),
        ], 18),
    ],
}

VR = {
    1: {
        "A": [
            ZU("Nachrichten aktuell", {
                "A": "Meinungsunterschiede über das Schicksal der Kleinen", "B": "Hier wird zu wenig gespart", "C": "Unfaire Preise am Kunden vorbei",
                "D": "Wenn der Wunsch nach Erfolg zum Verhängnis wird", "E": "Investoren feiern Deutschland", "F": "Krise erreicht deutsche Bio-Bauer",
                "G": "Natürlich, kostengünstig und von guter Qualität", "H": "Der Streit um Rekorde geht weiter", "I": "Deutsche dürfen bald wieder Online Lotto spielen",
            }, [
                ("Textteil 1 (Made in Germany, Umfrage bei Managern)", "E", "Tuji vlagatelji Nemčijo ocenjujejo še bolje kot lani."),
                ("Textteil 2 (Stilles Wasser, Wasser aus der Leitung)", "G", "Voda iz pipe je cenejša in pogosto boljša."),
                ("Textteil 3 (Sportunfälle in den Alpen)", "D", "Preveč ambiciozni cilji plezalcev vodijo v nesreče."),
                ("Textteil 4 (Energiekonzerne kassieren zu viel)", "C", "Nižjih nabavnih cen niso prenesli na kupce."),
                ("Textteil 5 (Betreuungsgeld)", "A", "Spor o denarju za otroke, ki ne hodijo v vrtec."),
                ("Textteil 6 (neue Schulden)", "B", "Nemčija kljub rekordnim davkom dela nove dolgove. H je past: rekordni so davki, spora o rekordih ni."),
            ], ("Textteil 0 (Lotto im Internet)", "I"),
               navodilo="Lesen Sie zuerst die Textteile (0 bis 6). Lesen Sie dann die Überschriften (A bis I) und entscheiden Sie, welcher Textteil am besten zu "
                        "welcher Überschrift passt. Sie dürfen jeden Textteil und jede Überschrift nur einmal verwenden. Zwei Überschriften sind zu viel."),
            FR("John Doyle über Deutsche Partys", [
                ("Worin unterscheidet sich die Planung der deutschen Partys von der der amerikanischen?", "In der größeren Gründlichkeit. / Alles wird im Voraus geplant.",
                 "»mit einer größeren Gründlichkeit … als in meinem Heimatland«."),
                ("Warum ist nach Meinung der deutschen Gastgeber eine Speise- und Getränkeliste für die Party unbedingt notwendig?",
                 "Damit die Gäste nicht die gleichen Speisen mitbringen.", "Brez seznama je bilo nekoč 20 krompirjevih solat."),
                ("Was verursacht bei den Gästen die Tatsache, dass sie Speisen mitbringen sollen?", "Stress.", "»dass es gerade deswegen viel Stress gibt«."),
                ("Woran erinnern John Doyle die Party-Gäste, wenn sie die mitgebrachten Speisen essen?", "An einen Wettbewerb.", "»Mir kommt es manchmal wie eine Art Wettbewerb vor.«"),
                ("Welche Gesprächsthemen sind auf amerikanischen Partys nicht angesagt?", "Ernste Themen. / Ein Gespräch über Erderwärmung oder Atommüll.",
                 "Na ameriških zabavah se o tem skoraj ne da pogovarjati."),
                ("Wie reagieren die Party-Gäste auf John Doyle, wenn er sich ihnen vorstellt?", "Er ist bei ihnen total gefragt. / Sie schimpfen über Amerika.",
                 "»plötzlich bin ich bei allen Gästen total gefragt«."),
            ], ("Woher kommt John Doyle?", "Aus Amerika."), navodilo="Beantworten Sie kurz die folgenden Fragen. Die richtigen Lösungen finden Sie nur im Text."),
            ERG("John Doyle über Deutsche Partys", [
                ("Die deutschen Partys werden von den Gastgebern bei ihren Nachbarn im Voraus ___.", "angekündigt", "Listki v hodniku napovedo zabavo."),
                ("Wenn viele der mitgebrachten Speisen gleich sind, empfindet das der deutsche Gastgeber als ___.", "Katastrophe", "»Das war eine Katastrophe!«"),
                ("Bei den ___, die Doyle zu Beginn seines Aufenthalts in Deutschland besuchte, gab es keinen Wettbewerb um das beste Essen.", "Studentenpartys",
                 "Na študentskih zabavah ni bilo tekme med jedmi."),
                ("Die ernsten Party-Themen findet Doyle einerseits gut, andererseits aber sind sie für ihn ___.", "etwas Neues / (ganz) neu", "»was ganz Neues«."),
                ("Die Amerikaner finden es ___, auf Partys mit deutschen Gästen ins Gespräch zu kommen.", "schwer", "Ključ: schwer (njegovi tuji prijatelji imajo težave)."),
                ("Bei einer Gelegenheit versuchte Doyle mit einem Scherz die Party-Stimmung ___.", "aufzulockern", "»um die angespannte Atmosphäre ein bisschen aufzulockern«."),
            ], ("John Doyle lebt ___ in Deutschland.", "seit fast 20 Jahren"), navodilo="Ergänzen Sie die Sätze. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LU("500 Jahre alte Weltkarte in München entdeckt", [
                ("Jahrhundert", "»aus dem neunzehnten Jahrhundert«."),
                ("handelt / handelte", "»Es handelt sich um …«."),
                ("dessen", "Svojilni oziralni zaimek: »Waldseemüller, dessen … Weltkarte berühmt geworden ist«."),
                ("für", "»jemanden für etwas halten« (imeti za)."),
                ("ist", "»ist … zu sehen« (je na ogled)."),
            ], "wurde", navodilo="Ergänzen Sie den Text sinngemäß."),
            WB("Ferien ohne Schlaf", [
                ("heiß", "Hitze", "»Neben zu großer Hitze«."),
                ("Tatsache", "tatsächlich", "Prislov: »tatsächlich zum Traumurlaub zu machen«."),
                ("Sonne", "sonnige / sonnigere", "»in sonnige Länder«."),
                ("gelten", "gilt", "»Grundsätzlich gilt: …« (načeloma velja)."),
                ("ohne Schlaf", "Schlaflosigkeit", "»die Gefahr der Schlaflosigkeit«."),
                ("Kraft", "kräftig / kraftvoll", "Prislov: »kräftig durcheinander«."),
                ("müde", "Müdigkeit", "»Trotz der Müdigkeit«."),
                ("denken", "Gedanken", "»kreisen ihre Gedanken«."),
                ("abfahren", "Abfahrt", "»bis kurz vor der Abfahrt«."),
                ("Umschaltung", "umzuschalten", "Nedoločnik z »zu« pri ločljivem glagolu: »umzuschalten«."),
            ], ("Nacht", "nachts"), navodilo="Ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
            UM("USA: Millionen Haushalte ohne Strom", [
                ("versprach … Hilfe der Regierung", "… versprach US-Präsident Barack Obama, ___.", "dass die Regierung hilft / dass die Regierung helfen wird",
                 "Samostalnik »Hilfe« razvežeš v odvisnik z »dass«."),
                ("der nicht auf einen Hurrikan zurückzuführen ist", "…, ___ nicht auf einen Hurrikan ___.",
                 "den man … zurückführen kann / der … zurückgeführt werden kann / der sich … zurückführen lässt", "»sein + zu« izraža možnost: »man kann« ali trpnik z »können«."),
                ("Wegen des Stromausfalls", "___, waren inmitten der Hitzewelle tausende Haushalte ohne Klimaanlagen.", "Weil der Strom ausfiel / Da der Strom ausfiel",
                 "Predložno zvezo »wegen« razvežeš v vzročni odvisnik."),
                ("damit sie den Menschen ohne Klimaanlagen helfen konnten", "Örtliche Behörden richteten … „Kühl-Zentren“ ein, ___.",
                 "um den Menschen ohne Klimaanlagen helfen zu können", "Pri istem osebku »damit« skrčiš v »um … zu«."),
                ("in den relativ gut gekühlten Einkaufszentren", "Zahlreiche Menschen suchten Zuflucht auch in den Einkaufszentren, ___.", "die relativ gut gekühlt waren",
                 "Deležniški prilastek razvežeš v oziralni odvisnik."),
            ], ("rief man den Notstand aus", "wurde der Notstand ausgerufen"), navodilo="Formen Sie die unterstrichenen Satzteile um."),
        ],
    },
    2: {
        "A": [WOHNEN],
        "B": [
            MC("Ärztenotstand in der Slowakei", [
                ("Ein Drittel aller Krankenhausärzte", ["hat die Kündigung bekommen.", "hat die Kündigung selbst eingereicht.", "wird demnächst die Kündigung bekommen."], "B",
                 "Zdravniki so sami dali odpoved."),
                ("Die Menschen, die operiert oder untersucht werden sollen,", ["regen sich am Telefon auf.", "reagieren am Telefon ruhig.", "werden von Krankenschwestern angerufen."], "B",
                 "Odzivajo se mirno."),
                ("Im Kinderkrankenhaus in Bratislava", ["arbeiten zur Zeit alle Ärzte.", "arbeitet zur Zeit kein Arzt.", "arbeitet zur Zeit nur die Hälfte der Ärzte."], "C",
                 "Dela le polovica zdravnikov."),
                ("Die Notstandsregelung verlangt,", ["dass die Ärzte zur Arbeit kommen müssen.", "dass die Ärzte zu Hause bleiben können.", "dass sich die Ärzte gegenseitig krank schreiben."], "A",
                 "Zdravniki morajo kljub odpovedi priti na delo."),
                ("Die Ärztegewerkschaft", ["kämpft gegen die Umwandlung der Krankenhäuser in Aktiengesellschaften.", "fordert die Umwandlung der Krankenhäuser in Aktiengesellschaften.",
                                         "zeigt Interesse an der Umwandlung der Krankenhäuser in Aktiengesellschaften."], "A", "Sindikat nasprotuje preoblikovanju bolnišnic v delniške družbe."),
                ("Der Lohn der Ärzte in der Slowakei", ["beträgt 300 Euro.", "wird auf 300 Euro erhöht.", "wird um 300 Euro erhöht."], "C",
                 "»um« pomeni za (razlika), »auf« pa na (končni znesek)."),
            ], ("In der Slowakei", ["droht schon bald das Gesundheitssystem zusammen zu brechen.", "gibt es ein neues modernes Gesundheitssystem.",
                                    "funktioniert das Gesundheitssystem ohne Probleme."], "A"),
               navodilo="Markieren Sie den Buchstaben mit der richtigen Lösung. Nur eine Lösung ist richtig."),
        ],
    },
    3: [
        PIS("Leserbrief", "Sie heißen Saša Novak. In einer Online-Zeitung haben Sie den Artikel „Alkoholkonsum bei Jugendlichen“ gelesen. Ein Vater eines 16-jährigen Sohnes "
            "fragt darin, wie man Kinder vor dem Gruppenzwang schützen kann. Schreiben Sie einen Leserbrief, in dem Sie Ihre Meinung zum Alkoholmissbrauch bei Jugendlichen "
            "äußern. Beachten Sie dabei folgende Anhaltspunkte:\n\nVergessen Sie bitte nicht Anrede und Gruß.", [
            "mögliche Ursachen dafür,", "Rolle der Eltern,", "Einfluss der schulischen Umgebung,", "mögliche Lösungsvorschläge.",
        ], "150–180", [
            "## Zgradba bralskega pisma",
            ("Zadeva, nagovor in sklic na članek in očetovo vprašanje.", "Uradni slog."),
            ("Vzroki (pritisk skupine, dolgčas, reklame, dostopnost).", "»Ein Grund dafür ist …«"),
            ("Vloga staršev in šole (zgled, pogovor, preventiva).", "»Eltern sollten …«"),
            ("Predlogi rešitev.", "Konjunktiv II."),
            ("Pozdrav in ime.", "150–180 besed."),
        ], 12),
        AUF("Schreiben Sie einen Aufsatz zum folgenden Thema.", ["Lebensglück in den Augen der Erzählerin"], "250–300", [
            "## Načrt",
            ("Uvod: avtorica, delo (Birgit Vanderbeke, „Geld oder Leben“) in teza.", "To leto je bila tema ena sama."),
            ("Jedro: kaj pripovedovalki pomeni srečno življenje in kako to primerja z vrednotami, ki jih v pripovedi prinaša denar.",
             "Navezuj se na konkretne prizore iz dela."),
            ("Ali se njen pogled na srečo med pripovedjo spremeni?", "Dokazi iz besedila."),
            ("Sklep: lastno vrednotenje.", "250–300 besed."),
        ], 18, delo="Birgit Vanderbeke: „Geld oder Leben“"),
    ],
}
