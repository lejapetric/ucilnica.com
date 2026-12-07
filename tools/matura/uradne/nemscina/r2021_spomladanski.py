# Nemščina, spomladanski rok 2021 (M211-251-1-1/2/3 osnovna, M211-252-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M211-251-1-4; razlage so naše. Del B izpitne pole 1 na osnovni ravni ima to leto 20 točk.
LETO, ROK = 2021, "spomladanski"
DATUM = "torek, 8. junij 2021"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m211-251-1-1-pdf/2021101409035592/?m=1634195035", 2: "https://www.ric.si/mma/m211-251-1-2-pdf/2021101409035598/?m=1634195035", 3: "https://www.ric.si/mma/m211-251-1-3-pdf/2021101409035583/?m=1634195035"},
    "VR": {1: "https://www.ric.si/mma/m211-252-1-1-pdf/2021101409035678/?m=1634195036", 2: "https://www.ric.si/mma/m211-252-1-2-pdf/2021101409035628/?m=1634195036", 3: "https://www.ric.si/mma/m211-252-1-3-pdf/2021101409035636/?m=1634195036"},
    "ocenjevanje": "https://www.ric.si/mma/m211-251-1-4-pdf/2021101409035689/?m=1634195036",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2021101815080501",
}
TOCKE = {("OR", 1): 38, ("OR", 2): 14, ("OR", 3): 37, ("VR", 1): 43, ("VR", 2): 14, ("VR", 3): 39}

VIRI = {
    "Die neuen Foodtrends": ("Nach: deutschland.de, 2017", "Članek o prehranskih trendih: vegetarijanstvo, uporaba celih živil, doma pripravljena hrana in lokalna pridelava."),
    "Ich will nicht auf Hilfe warten": ("Nach: Deutsch perfekt 9/2017",
        "Intervju s slepo Berlinčanko Silijo Korn, ki vodi tečaje slikanja, dela kot vzgojiteljica in je ustanovila fundacijo za slepe."),
    "Teure Fehler: Falsche Schriftgröße": ("Nach: Deutsch perfekt 11/2016", "Kratka novica o ponovljenih volitvah v Kölnu zaradi prevelike pisave na glasovnicah. Besedilo z vrzelmi."),
    "Snapchat ist ein sicherer Ort, weil die Snaps schnell verschwinden.": ("Nach: deutschlandfunk.de, 2017", "Kratko besedilo o aplikaciji Snapchat. Besede v oklepajih so ob vrzelih."),
    "Der gestohlene Tresor": ("Nach: Kindernachrichten", "Novica o ukradenem sefu z nalogami za maturo iz angleščine. Pri vsaki vrzeli so tri možnosti."),
    "KOLUMNE – ALIAS KOSMOS": ("Nach: Deutsch perfekt 2/2017",
        "Kolumna Alie Begisheve, rojene v Moskvi, o čakanju v vrstah v Sovjetski zvezi in Nemčiji ter njenih strategijah."),
    "Plädoyer für die Praxis": ("Nach: sueddeutsche.de", "Članek o nezasedenih vajeniških mestih v okraju Dachau in o tem, kako mlade zgodaj seznaniti s poklici."),
    "Kaffee ist das beliebteste Getränk": ("Nach: Presse und Sprache 2/2018", "Kratka novica o porabi kave v Nemčiji. Besedilo z vrzelmi."),
    "Blick von oben: Sieben Monate Winter": ("Nach: Deutsch perfekt 7/2017", "Članek o življenju v švicarski vasi Juf; podčrtane dele je treba preoblikovati."),
    "Obdachloser studiert an Elite-Uni": ("Nach: spiegel.de, 2018", "Novica o nekdanjem brezdomcu, ki študira v Cambridgeu. Besede v oklepajih so ob vrzelih."),
    "Die Süßwarenmesse – ISM": ("Nach: dw.com, 2018", "Prispevek o mednarodnem sejmu sladkarij v Kölnu."),
    "Martin Riese": ("Nach: dw.com, 2018", "Prispevek o nemškem »vodnem somelieju« Martinu Rieseju v Los Angelesu."),
}

ISM = RF("Die Süßwarenmesse – ISM", [
    ("Auf der Messe werden nur neue Süßigkeiten präsentiert.", "F", "Predstavijo »alte Klassiker und exotische Kreationen«."),
    ("68 Länder stellen ihre Süßigkeiten dar.", "R", "»An 1648 Ständen aus 68 Ländern«."),
    ("Zuckerlose, biologische und vegane Produkte sind schwer zu verkaufen.", "F", "»Vegane, biologische und zuckerfreie Snacks liegen besonders im Trend.«"),
    ("Die Schokolade von Jan Elmelund ist vollkommen biologisch.", "R", "»Schokolade, die zu 100 Prozent biologisch ist«."),
    ("Die Hersteller achten nur auf die Verpackung der neuen Produkte.", "F", "Nove embalaže dobijo predvsem klasični izdelki."),
    ("Kleine wiederverschließbare Verpackungen sind für Familien wichtig.", "F", "Manjše embalaže so zaradi vse več gospodinjstev samskih ljudi."),
    ("Die Glückskekse von Andreas Pohl verkaufen sich gut.", "F", "Pohl namesto kitajskih piškotkov sreče prodaja »schwarze Pechkekse«."),
], ("Die Süßwarenmesse gibt es jedes Jahr in Köln.", "R"), navodilo="Markieren Sie in der Tabelle, ob folgende Behauptungen richtig (R) oder falsch (F) sind.")

OR = {
    1: {
        "A": [
            RF("Die neuen Foodtrends", [
                ("Deutschland überholte fünf Länder bezüglich der Zahl an Vegetariern.", "F", "Nemčija je na 5. mestu, za Indijo, Izraelom, Tajvanom in Italijo."),
                ("Wegen der neuen Trends in der Ernährung entstehen mehr Küchenabfälle.", "F", "Obratno: jedo vse dele zelenjave, ki bi sicer končali med odpadki."),
                ("Ludwig Maurer bringt den Kursteilnehmern bei, wie man das ganze Tier verarbeitet.", "R", "»ein Tier selbst zu zerteilen und komplett zu verarbeiten«."),
                ("Maurer meint, dass die komplette Tierverarbeitung verantwortungslos ist.", "F", "Zanj je to »ein Zeichen von Respekt« in odgovoren odnos do hrane."),
                ("Trotz höherer Kosten stellen viele Leute selber Lebensmittel her.", "R", "»obwohl die Herstellung oft viel teurer ist«."),
                ("Die Firma Infarm baut ihre Produkte im Supermarkt selbst an.", "R", "»nutzt den Supermarkt … direkt als Anbaufläche«."),
            ], ("Wenn man sich modern ernähren will, müsste man auch selbst Ernährungsmittel produzieren.", "R"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            FR("Ich will nicht auf Hilfe warten", [
                ("Was für Kurse bietet Frau Korn an?", "Malkurse.", "»Heute gibt sie Malkurse.« »Kunstkurse« ali samo »Malen« ni sprejeto."),
                ("Womit mixt Frau Korn die Farben?", "Mit Eierschalen, Sand und Sägespänen.", "Zadostuje tudi »mit verschiedenen Materialien«; »mit den Fingern« ni pravilno."),
                ("Wie orientiert sich Frau Korn auf der Leinwand?", "Mit den Fingern. / Sie hält den Finger darauf.", "»halte ich den Finger darauf«."),
                ("Was hinderte Frau Korn nach der Erblindung, wieder zu malen?", "Die Angst.", "»Mein Problem war die Angst davor, auf eine Leinwand zu malen.«"),
                ("Wie erlebt Frau Korn den Umgang mit Berlinern?", "Sie sind offen und helfen ihr.", "»Die meisten Menschen sind sehr offen und helfen mir im Alltag.«"),
                ("Wofür kämpfte Frau Korn mit dem Senat?", "Für die staatliche Anerkennung ihrer Ausbildung.",
                 "»Für die staatliche Anerkennung meiner Ausbildung musste ich kämpfen.« Samo »Arbeit« ni dovolj."),
            ], ("Wann hat Frau Korn ihr Sehvermögen verloren?", "Mit 17 Jahren."),
               navodilo="Beantworten Sie kurz die folgenden Fragen. Die richtigen Lösungen finden Sie nur im Text."),
            ERG("Ich will nicht auf Hilfe warten", [
                ("An das Aussehen der Farben muss sich Frau Korn bewusst ___.", "erinnern", "»Ich erinnere mich immer wieder bewusst daran.«"),
                ("Frau Korn stellt die Farben in die Reihe, damit sie sie voneinander ___.", "unterscheiden kann / unterscheidet", "»Um die Farben voneinander zu unterscheiden …«"),
                ("___ über blinde malende Kinder ermutigte Frau Korn wieder zum Malen.", "Ein Bericht", "»las ich einen Bericht über blinde Kinder, die malen«."),
                ("Als blinde Erzieherin wird sie von den Kindern respektiert, denn sie kann gut ___.", "hören", "»dass ich sehr gut hören kann«."),
                ("Frau Korn informiert Mitmenschen durch soziale Medien und ihre ___.", "Website / Webseite", "»publiziere sie für andere auf meiner Website«."),
                ("Trotz ihrer Blindheit ist Frau Korn heute ___.", "selbstständig", "»Ich bin ein selbstständiger Mensch geworden.«"),
            ], ("Um als Blinder malen zu können, sind bestimmte Techniken ___.", "notwendig"),
               navodilo="Ergänzen Sie die Sätze. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LU("Teure Fehler: Falsche Schriftgröße", [
                ("was", "»Beispiele dafür, was … geschieht«."),
                ("sein", "Trpnik stanja: »muss jedes Detail korrekt sein«; »werden« ni sprejeto."),
                ("denen / welchen", "Oziralni zaimek v dajalniku množine po »mit«."),
                ("oder", "»entweder … oder«."),
                ("Im", "»im September« (meseci z »in«)."),
                ("ein", "»gab es ein Problem«; »das« ali »kein« ni pravilno."),
                ("als", "Primernik z »als«: »größer … als«."),
                ("die / welche", "Oziralni zaimek za »Stadt«."),
                ("Zum / Am", "»Zum Schluss« (na koncu)."),
                ("aus", "»aus der Kasse bezahlen« (iz blagajne)."),
            ], "sich"),
            WB("Snapchat ist ein sicherer Ort, weil die Snaps schnell verschwinden.", [
                ("nutzen", "Nutzer / Benutzer", "Osebe v množini: »die Nutzer … posten«."),
                ("Spiel", "spielerisch", "Prislov: »spielerisch bearbeiten«."),
                ("Lust", "lustige", "Pridevnik pred »Sticker«: »lustige Sticker«."),
                ("Schule", "Schülern", "Dajalnik množine: »bei den 14- bis 19-jährigen Schülern«."),
                ("lieben", "beliebtesten", "Presežnik: »zu den beliebtesten Apps«."),
                ("Löscher", "gelöscht", "Trpnik: »gelöscht werden«."),
            ], ("versichern", "sicherer"), navodilo="Lesen Sie den Text und ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
            LMC("Der gestohlene Tresor", [
                (["dennoch haben alle Schüler die gleiche Chance", "damit alle Schüler die gleiche Chance haben", "sowohl die Schüler haben die gleiche Chance"], "B",
                 "Namen: »damit« + glagol na koncu."),
                (["dass die Diebe die Aufgaben früher lesen konnten", "obwohl die Diebe die Aufgaben früher lesen konnten", "weil die Diebe die Aufgaben früher lesen konnten"], "C",
                 "Vzrok, zakaj enakost ni bila več zagotovljena."),
                (["darauf", "deshalb", "dadurch"], "B", "Posledica: »deshalb wurde die Prüfung verschoben«."),
                (["statt", "wegen", "trotz"], "A", "»statt um 9 Uhr … um 14.30« (namesto)."),
            ], (["sondern auch die Aufgaben für die Maturaprüfung in Englisch", "weil besonders die Aufgaben für die Maturaprüfung in Englisch",
                 "auch die Aufgaben für die Maturaprüfung in Englisch"], "A"),
               navodilo="Lesen Sie den Text und markieren Sie für jede Lücke den Buchstaben (A, B oder C) mit der richtigen Lösung. Nur eine Antwort ist richtig.",
               poglavja=["odvisniki_de", "predlogi_de"]),
        ],
    },
    2: {
        "A": [ISM],
        "B": [
            ERG("Martin Riese", [
                ("Nach Rieses Erfahrungen muss das Wasser ___ sein.", "leicht gekühlt / gekühlt", "16 do 17 stopinj: »ganz leicht abgekühlt«."),
                ("Wenn die Wassersorten nebeneinander probiert werden, schmeckt man ___.", "den Unterschied", "»dann schmecke ich plötzlich den Unterschied«."),
                ("Bevor Riese nach Los Angeles kam, lebte er kurz auch in ___.", "Berlin", "»nach einer Zwischenstation in Berlin«."),
                ("Den Titel Wasser-Sommelier finden einige Leute ___.", "lustig / witzig", "»jeder findet das eigentlich lustig«."),
                ("In Rieses Restaurant zahlt man für eine Flasche Wasser zwischen 8 und ___ Dollar.", "20", "»zwischen 8 und 20 Dollar«."),
                ("Zu Risotto oder Pasta würde Riese ein Wasser aus ___ anbieten.", "Dänemark", "Danska voda z desetkratno vsebnostjo mineralov; norveška sodi k solati."),
                ("Das Leitungswasser wird in Rieses Restaurant ___.", "gefiltert / kostenlos serviert", "»schickt Martin Riese erst durch einen Filter«."),
            ], ("In Martin Rieses Restaurant bestellen Gäste das Wasser von einer ___.", "Wasserkarte"), navodilo="Ergänzen Sie sinngemäß."),
        ],
    },
    3: [
        PIS("Leserbrief", "Im Internetforum Stimme der Jugend lasen Sie einen Artikel über die Anschaffung von Handys für Kinder. Schreiben Sie einen Leserbrief, "
            "in dem Sie Ihre Meinung über folgende Punkte äußern:\n\nLeserbrief zum Thema: Anschaffung von Handys für Kinder", [
            "Altersgrenze,", "Vorteile und Nachteile sowie", "potenzielle Gefahren.",
        ], "120–150", [
            "## Zgradba bralskega pisma",
            ("Nagovor in sklic na članek: »In Ihrem Artikel … habe ich gelesen, dass …«.", "Uradni slog, mnenje."),
            ("1. iztočnica: pri kateri starosti je primeren prvi telefon in zakaj.", "»Meiner Meinung nach sollten Kinder erst ab … ein Handy haben.«"),
            ("2. iztočnica: prednosti (varnost, stik s starši) in slabosti (odvisnost, manj gibanja, stroški).", "Povezovalci: einerseits … andererseits."),
            ("3. iztočnica: nevarnosti (spletno nasilje, neprimerne vsebine, tujci, zasebnost).", "»Eltern sollten …«"),
            ("Pozdrav in ime.", "120–150 besed."),
        ], 18),
        AUF("Schreiben Sie einen Aufsatz zu einem der beiden Themen. Unterstreichen Sie das gewählte Thema. Drücken Sie Ihre eigene Meinung aus "
            "und führen Sie möglichst viele Beispiele bzw. Argumente an.",
            ["Thema 1: Schule für morgen", "Thema 2: Es gibt immer weniger tolerante Autofahrer"], "220–250", [
            "## Načrt",
            ("Uvod: tema in stališče.", "Naslov teme podčrtaj."),
            ("1. tema: šola prihodnosti (digitalni pouk, projektno delo, praktična znanja, manj ocen, vloga učitelja).", "Kaj bi ohranil in kaj spremenil."),
            ("2. tema: nestrpnost v prometu (naglica, stres, telefon, agresivna vožnja) in kako jo zmanjšati.", "Primeri in predlogi."),
            ("Jedro: 2–3 odstavki z argumenti in primeri; povezovalci.", "Zahtevnejše strukture."),
            ("Sklep: stališče z drugimi besedami.", "220–250 besed."),
        ], 19),
    ],
}

VR = {
    1: {
        "A": [
            FR("KOLUMNE – ALIAS KOSMOS", [
                ("Womit verbindet Alia Schlange stehen in der Sowjetunion?", "Mit dem Mangel an allem. / Es fehlte an allem.", "»In der Sowjetunion fehlte es an allem, deshalb gab es überall Schlangen.«"),
                ("Warum bevorzugt die Autorin Kassiererinnen im Supermarkt?", "Weil Männer nur eine Sache auf einmal tun können und dadurch langsam sind.",
                 "»Männer haben bei mir schlechte Karten.«"),
                ("Wie sind die deutschen Schlangen im Vergleich zu den Sowjetischen?", "Unorganisiert. / Chaotisch.", "»So einen unorganisierten Haufen würde man … niemals eine Schlange nennen.«"),
                ("Wer setzt sich bei einem Ampelausfall in Deutschland durch?", "Der Stärkere.", "»Hier gilt das Gesetz des Stärkeren.« Policija ni pravilen odgovor."),
                ("Wie signalisiert man in Deutschland Unzufriedenheit beim Schlange stehen?", "Man schnalzt mit der Zunge.", "»ist die Zunge das Werkzeug seiner Ungeduld, mit der er … schnalzt«."),
                ("Warum wartete Alia in der Schlange vor dem Lenin-Mausoleum?", "Weil sie dachte, dass die Schlange zum Eis führt.",
                 "Ljudje z novim sladoledom so ji prihajali naproti, zato je zamenjala vrsto."),
            ], ("Was verwendet Alia, um nicht zu lange Schlange zu stehen?", "Verschiedene Strategien."),
               navodilo="Beantworten Sie kurz die folgenden Fragen. Die richtigen Lösungen finden Sie nur im Text."),
            RF("Plädoyer für die Praxis", [
                ("Man ist überzeugt, dass an den unbesetzten Lehrstellen die sinkende Geburtenzahl schuld ist.", "F",
                 "»Geburtenrückgang allein ist in der Region keine ausreichende Begründung.«"),
                ("Die IHK Dachau will ab jetzt Berufsinformationen ein Jahr vor dem Schulabschluss geben.", "F", "Fink misli na osnovno šolo, ne na zadnje leto pred koncem šolanja."),
                ("Im Mint Campus können Kinder eigene Talente finden.", "R", "»Da lernen die Kinder früh, ob es ihnen liegt …«"),
                ("Die VR-Bank wirbt schon früh für ihre Lehrlinge.", "R", "»Frühe Bindung ans Haus heißt hier das Erfolgskonzept.«"),
                ("VR-Bank bemüht sich, das Zugehörigkeitsgefühl der Lehrlinge zu stärken.", "R", "Z bodočimi vajenci ravnajo, »als gehörten sie bereits dazu«."),
                ("Die Arbeitgeber finden es wichtig, dass Lehrlinge ein gutes Zeugnis haben.", "F", "»Nur allein auf die Noten schaut kaum noch jemand.«"),
            ], ("Schon seit Jahren werden viele Lehrstellen nicht besetzt.", "R"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            ERG("Plädoyer für die Praxis", [
                ("Der Mint Campus hat die Aufgabe, ___ Berufe näher an die Kinder zu bringen.", "naturwissenschaftliche / technische",
                 "Kampus je namenjen »der spielerischen Entdeckung der Naturwissenschaften«."),
                ("Auch die Politiker werben dafür, dass Wirtschaft und ___ Hand in Hand arbeiten.", "Schulen / Lehrer", "Landrat je hotel povezati »Lehrer und Unternehmen«."),
                ("Es ist wichtig, dass ___ nicht als minderwertig betrachtet wird.", "die duale Ausbildung / die Berufsausbildung",
                 "»dass die duale Ausbildung genauso viel wert ist wie Abitur und Studium«. Samo »Ausbildung« je presplošno."),
                ("Bei VR-Bank führen ___ die Schüler in die Arbeit ein.", "die Azubis / die Lehrlinge", "»Am ersten Tag zeigen Azubis den Schülern das Haus.«"),
                ("Durch ___ verpflichten sich die Schüler schon lange im Voraus, die Ausbildung bei der VR-Bank zu machen.", "den Vertrag / die Verträge",
                 "»Bereits anderthalb bis ein Jahr vor Ausbildungsbeginn werden die Verträge unterzeichnet.«"),
                ("Kleine Firmen ermöglichen einen schnelleren ___ in den Arbeitsprozess.", "Einblick", "»Da bekommt man in kürzerer Zeit viel mehr Einblicke.«"),
            ], ("Im Landeskreis Dachau bemüht man sich, die Lehrberufe angesehen und ___ zu machen.", "bekannt"),
               navodilo="Ergänzen Sie die Sätze. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LU("Kaffee ist das beliebteste Getränk", [
                ("dafür / dabei / durchschnittlich", "»zahlt dafür fast 41 Euro« (za to)."),
                ("gaben / legten", "Ločljivi »ausgeben« v pretekliku: »gaben … aus«."),
                ("vor", "Stalna zveza »nach wie vor« (še vedno)."),
                ("der", "Oziralni zaimek za »Umsatz« (moški spol, imenovalnik)."),
                ("nach / laut", "»nach Angaben der Marktforscher« (po podatkih)."),
            ], "im"),
            UM("Blick von oben: Sieben Monate Winter", [
                ("2126 Meter hoch gelegenen", "Außerdem leben in dem Ort, ___, nur 25 Menschen.", "der 2126 Meter hoch liegt / der 2126 Meter hoch gelegen ist",
                 "Razširjeni prilastek razvežeš v oziralni odvisnik; »der« se nanaša na »Ort«."),
                ("zum Skifahren im Winter und zum Wandern in den kurzen Sommern", "„An den Wochenenden bin ich immer nach Juf gekommen ___“, sagt sie.",
                 "um im Winter Ski zu fahren und in den kurzen Sommern zu wandern", "Predložno zvezo »zum« + posamostaljeni glagol zamenjaš z namernim »um … zu«."),
                ("Mit ihren Autos oder dem Postbus können sie bequem ins Tal fahren, trotzdem ist …", "___",
                 "Obwohl sie mit ihren Autos oder dem Postbus bequem ins Tal fahren können, ist das Leben im Dorf noch etwas ganz Besonderes.",
                 "»trotzdem« (dopustni prislov) zamenjaš z dopustnim odvisnikom »obwohl«. Rešitev z »aber« ali »während« da 1 točko."),
                ("Beim Wandern", "___, kommst du in eine ganz ursprüngliche, reine Welt.", "Wenn du wanderst",
                 "Predložno zvezo razvežeš v odvisnik z »wenn« (ponavljajoče se dejanje). »Während du wanderst« da 1 točko."),
                ("denn die Vorteile … sind viel größer als mögliche Nachteile", "… zurückzuziehen, ___.",
                 "weil die Vorteile des Lebens in ihrem Heimatdorf viel größer als mögliche Nachteile sind / da die Vorteile … sind",
                 "»denn« zamenjaš z »weil/da«; glagol »sind« gre na konec."),
            ], ("wird gesagt", "Über das Schweizer Bergdorf Juf … sagt man: …"),
               navodilo="Lesen Sie den Text und formen Sie die unterstrichenen Sätze bzw. Satzteile um."),
            WB("Obdachloser studiert an Elite-Uni", [
                ("britisch", "Brite", "Samostalnik: »Der Brite Geoff Edwards«."),
                ("Jahre", "Jähriger", "»als 52-Jähriger« (posamostaljen pridevnik)."),
                ("im Büro angestellt", "Büroangestellten", "Rodilnik: »Sohn einer Büroangestellten«."),
                ("wachsen", "Erwachsene", "»Brückenkurs für Erwachsene«; »Wachstum« ni pravilno."),
                ("Formalität", "formale / formelle", "Pridevnik: »die formale Qualifikation«."),
                ("Verfahren zur Auswahl", "Auswahlverfahren", "Zloženka: »das harte Auswahlverfahren«."),
                ("Platz zum Studieren", "Studienplatz", "»einen regulären Studienplatz«."),
                ("Vorstellung", "vorstellen", "»sich etwas vorstellen können«."),
                ("Aufnahme", "aufnimmt / aufnehmen würde", "»dass eine Universität … mich aufnimmt«."),
                ("ohne Arbeit", "Arbeitslosigkeit", "»in den Jahren der Arbeitslosigkeit«."),
            ], ("machen", "machende"), navodilo="Lesen Sie den Text und ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
        ],
    },
    2: {
        "A": [ISM],
        "B": [
            FR("Martin Riese", [
                ("Was entwickelte Martin Riese für ein Restaurant in Los Angeles?", "Eine Wasserkarte.", "»keine Weinkarte entwickelt, sondern eine Wasserkarte«."),
                ("Bei welcher Temperatur schmeckt das Wasser am besten?", "Bei 16, 17 Grad.", "»gut gekühlt auf 16, 17 Grad«; ključ sprejme tudi le eno od števil."),
                ("Warum rät Riese verschiedene Wassersorten nebeneinander zu trinken?", "Um den Unterschied zu schmecken.", "»dann schmecke ich plötzlich den Unterschied«."),
                ("Wie reagieren viele Leute auf den Titel Wasser-Sommelier?", "Sie finden es lustig. / Sie lachen.", "»muss eigentlich automatisch ein bisschen lachen«."),
                ("Woran liegt es, dass das eine Wasser neutraler schmeckt als das andere?", "Am Mineralgehalt.", "»Je weniger Mineralien eingebunden sind, desto neutraler schmeckt das Wasser.«"),
                ("Wie wird das Leitungswasser in Rieses Restaurant angeboten?", "Gefiltert. / Kostenlos.", "Vodo iz pipe najprej prefiltrira; dobiš jo brezplačno."),
                ("Wonach schmeckt das Wasser aus Rumänien?", "Nach Münzen.", "»das Gefühl …, eine Münze im Mund zu haben«."),
            ], ("Was ist Martin Riese?", "Ein Wasser-Sommelier."), navodilo="Antworten Sie kurz."),
        ],
    },
    3: [
        PIS("Leserbrief", "Im Internetforum Stimme der Jugend lasen Sie einen Artikel über die Anschaffung von Handys für Kinder. Schreiben Sie einen Leserbrief, "
            "in dem Sie:\n\nLeserbrief zum Thema: Anschaffung von Handys für Kinder", [
            "Ihre Meinung über Altersgrenze, Vorteile und Nachteile sowie potenzielle Gefahren äußern;",
            "noch ein paar Tipps geben, wie man mit den Handys in der Schule umgehen sollte.",
        ], "150–180", [
            "## Zgradba bralskega pisma",
            ("Nagovor in sklic na članek.", "Uradni slog."),
            ("1. iztočnica: starostna meja, prednosti in slabosti, nevarnosti.", "Vse tri vsebine razvij, ne le naštej."),
            ("2. iztočnica: nasveti za rabo telefona v šoli (izklop med poukom, telefon kot učni pripomoček, pravila razreda).", "Konjunktiv II in »sollte«."),
            ("Pozdrav in ime.", "150–180 besed."),
        ], 18),
        AUF("Schreiben Sie einen Aufsatz zu einem der beiden Themen. Unterstreichen Sie das gewählte Thema.", [
            "Thema 1: Schuld und Scham", "Thema 2: „Jemandem zu begegnen bedeutet, sich zu verwickeln.“ (S. 8)",
        ], "250–300", [
            "## Načrt",
            ("Uvod: avtorica, delo (Milena Michiko Flašar, „Ich nannte ihn Krawatte“), izbrana tema in teza.", "Brez obnove celotne zgodbe."),
            ("1. tema: krivda in sram: Hirov umik in krivda iz šolskih let, Tetsujev sram zaradi izgube službe, ki jo skriva pred ženo.",
             "Pokaži, kako ju pogovori razbremenijo."),
            ("2. tema: srečanje kot zaplet: Hiro in Tetsu se začneta pogovarjati na klopi v parku in se drug drugemu odpreta; tveganje in vrednost bližine.",
             "Citat postavi v sobesedilo."),
            ("Jedro: 2–3 odstavki z dokazi iz romana.", "Zahtevnejše strukture."),
            ("Sklep: lastno vrednotenje.", "250–300 besed."),
        ], 21, delo="Milena Michiko Flašar: „Ich nannte ihn Krawatte“"),
    ],
}
