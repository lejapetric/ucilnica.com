# Nemščina, jesenski rok 2023 (M232-251-1-1/2/3 osnovna, M232-252-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M232-251-1-4; razlage so naše.
LETO, ROK = 2023, "jesenski"
DATUM = "sobota, 26. avgust 2023"
RIC = {
    "OR": {1: "https://www.ric.si/mma/M232-251-1-1.pdf/20240328115620/?m=1711623380", 2: "https://www.ric.si/mma/M232-251-1-2.pdf/20240328115731/?m=1711623451", 3: "https://www.ric.si/mma/M232-251-1-3.pdf/20240328115732/?m=1711623451"},
    "VR": {1: "https://www.ric.si/mma/M232-252-1-1.pdf/20240328115734/?m=1711623451", 2: "https://www.ric.si/mma/M232-252-1-2.pdf/20240328115735/?m=1711623451", 3: "https://www.ric.si/mma/M232-252-1-3.pdf/20240328115736/?m=1711623451"},
    "ocenjevanje": "https://www.ric.si/mma/M232-251-1-4.pdf/20240328115733/?m=1711623451",
    "posnetek": "https://www.ric.si/mma_bin.php?id=20240402212648",
}
TOCKE = {("OR", 1): 43, ("OR", 2): 14, ("OR", 3): 37, ("VR", 1): 43, ("VR", 2): 14, ("VR", 3): 39}

MELDUNGEN = "Kurze Meldungen (Texte 0–6)"
VIRI = {
    MELDUNGEN: ("Nach: Kurznachrichten", "Sedem kratkih nenavadnih novic (ropar v kiosku, ukradeni telefoni, buče, kuhinja, spričevalo, nogomet, jabolka); vsaki je treba prirediti naslov."),
    "Drei Tage Feuer": ("Nach: Deutsch Perfekt 5/2017", "Članek o velikem požaru v Hamburgu leta 1842: potek, žrtve in obnova mesta."),
    "Sinus-Studie Jugend in Deutschland": ("Nach: spiegel.de", "Novica o študiji Sinus o vrednotah nemške mladine. Besedilo z vrzelmi."),
    "Wie sind Schüler auf ihr Berufsleben vorbereitet?": ("Nach: faz.net", "Novica o raziskavi, kako mladi ocenjujejo svoje poklicne možnosti. Pri vsaki vrzeli so štiri možnosti."),
    "Jeden Tag ein Bauernhof weniger": ("Nach: Deutsch perfekt 9/2014", "Kratka novica o izgubi kmetijskih površin v Avstriji. Besede v oklepajih so ob vrzelih."),
    "Recycling Kleidung aus Plastikschrott – macht das Sinn?": ("Nach: spiegel.de, 2018",
        "Članek o oblačilih iz recikliranih plastenk PET in morske plastike ter o kritiki strokovnjakov glede okolja in zdravja."),
    "Wildtiere im Zirkus verbieten?": ("Nach: Deutsch Perfekt, Juli 2016",
        "Dve mnenji: ministrica Priska Hinz za prepoved divjih živali v cirkusu, Daniel Burow (zveza krotilcev) proti."),
    "Ungesund seit der Renaissance": ("Nach: Psychologie heute 11/2016", "Novica o raziskavi slik hrane iz zadnjih 500 let. Pri vsaki vrzeli so tri možnosti."),
    "Globale Bildungskrise 2030": ("Nach: spiegel.de", "Članek o govoru Malale Yousafzai v OZN o svetovni krizi izobraževanja. Besede v oklepajih so ob vrzelih."),
    "Verkehr: Kampf um die Lücke": ("Nach: Der Spiegel 8/2017", "Članek o iskanju parkirnih mest in zagonskih podjetjih, kot je Ampido; podčrtane dele je treba preoblikovati."),
    "Spitze – ein kostbares Produkt": ("Nach: dw.de, 2017", "Prispevek o čipki, klekljanju in šivani čipki."),
    "Schulen in Berlin": ("Nach: deutschlandfunk.de, 2017", "Radijski prispevek o pomanjkanju šol v Berlinu in hitri gradnji novih."),
}

SPITZE = ERG("Spitze – ein kostbares Produkt", [
    ("Bei der Herstellung von Spitze verwendet man Leinen, ___ oder Wollfäden.", "Baumwolle", "»aus Leinen, Baumwolle oder Wollfäden«."),
    ("Klöppeln ist auch bei ___ beliebt.", "Männern", "»Aber auch viele Männer haben Freude daran zu klöppeln.«"),
    ("Um Spitze herzustellen, muss man beim Klöppeln die Garnfäden kreuzen oder ___.", "drehen", "»durch Kreuzen oder Drehen der aufgewickelten Garnfäden«."),
    ("Jemand, der klöppeln kann, hat Geduld, Geschicklichkeit, Fingerfertigkeit und ___.", "gute Augen", "»… und gute Augen unbedingt notwendig«."),
    ("Nadelspitzen werden nicht geklöppelt, sondern ___.", "genäht", "»nicht nur geklöppelt, sondern auch genäht«."),
    ("Weil die Nadelspitze früher so kostbar war, fand man sie nur an der Kleidung der ___.", "reichsten Familien / Reichen", "»konnten sie sich … nur die reichsten Familien leisten«."),
    ("Woher die Spitze kommt, kann man auch anhand des ___ erkennen.", "Musters", "»man kann ihre Herkunft auch an ihrem Muster erkennen«; rodilnik po »anhand des«."),
], ("Spitze ist ein edler Garn, der ziemlich ___ in Deutschland bekannt wurde.", "spät"), navodilo="Ergänzen Sie sinngemäß.")

LESERBRIEF_UVOD = ("In einer Online-Zeitung für Jugendliche OZJ lasen Sie einen Artikel über Transportmittel der Zukunft. Schreiben Sie einen Leserbrief, "
                   "in dem Sie:\n\n(An: OZJ@email.com, Betreff: Transportmittel der Zukunft)")

OR = {
    1: {
        "A": [
            ZU(MELDUNGEN, {
                "A": "Auf dem Schulausflug", "B": "Sportliches Benehmen, adé!", "C": "Kennst du dein Gemüse?", "D": "Ein leckeres Apfeldessert",
                "E": "Stress mit den Möbeln!", "F": "Neue Handys auf dem Markt", "G": "Ein Schüler auf der Reise", "H": "Straßensperre wegen Obst",
                "I": "Versteckte Telefone", "J": "Streit in der Nachbarwohnung", "K": "Räuber bedient Kunden",
            }, [
                ("Text 1 (Münster: 21 Handys in einer Strumpfhose)", "I", "Tat je telefone skril v hlačne nogavice. F je past: ne gre za nove telefone."),
                ("Text 2 (St. Louis: 48 gestohlene Kürbisse)", "C", "Lastniki morajo prepoznati svojo bučo, kar ni lahko."),
                ("Text 3 (Ludwigshafen: Einbauküche)", "E", "Fant je razbil kuhinjo, ker je ni znal sestaviti. J je past: sosedje so le mislili, da gre za prepir."),
                ("Text 4 (Schleswig: Junge mit einer Drei im Zeugnis)", "G", "Desetletni šolar se je sam odpeljal z vlakom proti Baslu; A ne ustreza, ker ni šlo za izlet."),
                ("Text 5 (Bayern: Vater beißt Schiedsrichter ins Ohr)", "B", "Nešportno vedenje staršev in trenerjev."),
                ("Text 6 (Niedersachsen: umgekippter Laster mit Äpfeln)", "H", "Avtocesta je bila zaradi jabolk zaprta dvanajst ur."),
            ], ("Text 0 (Frankfurt: Räuber im Kiosk)", "K"),
               navodilo="Lesen Sie die Überschriften und entscheiden Sie, welche Überschrift am besten zu welchem Text passt. Sie dürfen jede Überschrift nur "
                        "einmal verwenden. Einige Überschriften sind zu viel."),
            FR("Drei Tage Feuer", [
                ("Was hat Eduard Cohen mit dem Feuer zu tun?", "In seinem Haus brach das Feuer vermutlich aus.", "»Das Feuer bricht vermutlich im Haus des Tabakhändlers Eduard Cohen aus.«"),
                ("Wie werden die Einwohner vor dem Feuer gewarnt?", "Die Nachtwächter machen Lärm und die Kirchenglocken läuten.",
                 "»Die Nachtwächter der Stadt machen Lärm und die Kirchenglocken läuten.«"),
                ("Warum verbreitet sich das Feuer so schnell?", "Es war sehr trocken.", "»In den Wochen vor dem Brand war es sehr trocken.«"),
                ("Was schlägt die Feuerwehr den Politikern vor?", "Gebäude zu sprengen.", "Gasilci so želeli zgradbe razstreliti, da bi ustavili ogenj."),
                ("Warum kommt die Börse als Rettungsort in Frage?", "Sie war aus Stein.", "»das Gebäude aus massivem Stein«."),
                ("Was wird aus der Börse entfernt?", "Alles, was brennen kann.", "Trgovci »bringen alles, was brennen kann, nach draußen«."),
            ], ("Was passiert 1842 in Hamburg?", "Ein Feuer."), navodilo="Beantworten Sie kurz die folgenden Fragen. Die richtigen Lösungen finden Sie nur im Text."),
            ERG("Drei Tage Feuer", [
                ("Die Nikolaikirche wird Opfer des Brandes, weil ihr ___ aus Holz war.", "Kirchturm", "»erreichen die Flammen den Kirchturm aus Holz«."),
                ("Wegen der brennenden Bäume retten sich die Leute ___.", "ins Wasser / in den Fluss", "»springen viele Menschen in Panik ins Wasser«."),
                ("Das Feuer ___ die Waren.", "zerstört / zerstörte", "»tonnenweise Vorräte in den Lagern sind zerstört«."),
                ("Die Obdachlosen werden in ___ untergebracht.", "Zelten", "»In der Stadt werden Zelte für die Menschen aufgebaut.«"),
                ("In Hamburg darf man nach dem Brand keine ___ mehr bauen.", "Fachwerkhäuser", "»Neue Fachwerkhäuser werden verboten.«"),
                ("Die Modernisierung bringt nicht nur ein neues Aussehen, sondern die Stadt erhält auch eine ___.", "Kanalisation",
                 "»Außerdem bekommt Hamburg endlich auch eine moderne Kanalisation.«"),
            ], ("Kanäle, durch die das Wasser in Hamburg fließt, heißen ___.", "Fleeten"), navodilo="Ergänzen Sie die Sätze. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LU("Sinus-Studie Jugend in Deutschland", [
                ("von", "»sich abgrenzen von« (ločiti se od)."),
                ("zeigt / beweist / ergibt", "»Das zeigt die Sinus-Jugendstudie.«"),
                ("es", "»es gibt« s premaknjenim osebkom: »Subkulturen gibt es heute kaum mehr«."),
                ("dass", "»sich einig sein, dass …«."),
                ("Ein", "Nedoločni člen srednjega spola pred »überraschendes Kennzeichen«."),
                ("kein", "»kein Schimpfwort mehr« (ni več psovka)."),
                ("alte", "»14 bis 17 Jahre alte Menschen«: pridevnik se sklanja (množina brez člena)."),
                ("sind", "»Die Jugendlichen sind anpassungsbereit.«"),
                ("wie / beispielsweise", "Naštevanje primerov: »Normen wie Pünktlichkeit und Disziplin«."),
                ("für", "»Das gilt für …« (velja za)."),
            ], "der"),
            LMC("Wie sind Schüler auf ihr Berufsleben vorbereitet?", [
                (["ihn", "ihrer", "ihnen", "ihr"], "B", "Rodilnik množine: »als die ihrer Elterngeneration« (kot generacija njihovih staršev)."),
                (["hält", "halt", "haltest", "halten"], "A", "»Jeder … hält seine Aussichten für besser« (ednina, 3. oseba)."),
                (["Drei", "Dreiling", "Drittel", "Dritte"], "C", "»Ein weiteres Drittel der Befragten« (tretjina)."),
                (["drückt", "äußert", "sagt", "glaubt"], "B", "Povratni »sich skeptisch äußern«."),
                (["Ausgleich", "Vergleich", "Gleichung", "Begleichung"], "B", "»Im Vergleich zu« (v primerjavi z)."),
                (["Beilage", "Auslage", "Lage", "Anlage"], "C", "»die Lage hat sich verbessert« (položaj)."),
                (["bei", "an", "auf", "für"], "C", "»auf dem Arbeitsmarkt«."),
                (["vergehen", "vergehenden", "vergingen", "vergangenen"], "D", "»in den vergangenen Jahren« (preteklih)."),
                (["eigentlich", "eigenen", "einzigen", "etlichen"], "B", "»ihrer eigenen beruflichen Zukunft«."),
                (["damit", "darauf", "dazu", "daran"], "A", "»zufrieden sein mit« → »damit, wie …«."),
            ], (["junge", "jung", "junges", "junger"], "A"),
               navodilo="Lesen Sie den Text und markieren Sie für jede Lücke den Buchstaben (A, B, C oder D) mit der richtigen Lösung. Nur eine Antwort ist richtig."),
            WB("Jeden Tag ein Bauernhof weniger", [
                ("verlieren", "Verlust", "»vor einem Verlust von Agrarflächen warnen«."),
                ("Tag", "täglich", "Prislov: »werden täglich … verbaut«."),
                ("Drama", "dramatisch", "Povedkovo določilo: »Die Lage ist dramatisch.«"),
                ("besorgt", "Sorgen", "»sich Sorgen machen« (skrbeti)."),
                ("Bild der Landschaft", "Landschaftsbild", "Zloženka: »in das Landschaftsbild passen«."),
            ], ("Warnung", "warnen"), navodilo="Lesen Sie den Text und ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
        ],
    },
    2: {
        "A": [SPITZE],
        "B": [
            RF("Schulen in Berlin", [
                ("In Berlin wurden die meisten Schulen jahrelang gut gepflegt.", "F", "Berlin je »die vorhandenen verfallen lassen«."),
                ("Bis 2025 erwartet Berlin noch mehr neue Schüler.", "R", "»bis 2025 noch mal 86 000 Schüler«."),
                ("Berlin investiert in den nächsten 5 Jahren 10 Milliarden Euro in den Schulbau.", "F", "5,5 milijarde evrov v desetih letih."),
                ("Für sechs Schulen gibt es leider noch keinen Bauplan.", "F", "Za šest šol je natečaj za arhitekte že bil; gradnja se začne prihodnje leto."),
                ("Manche neuen Schulen werden überwiegend aus Holz bestehen.", "R", "»Die ersten Schulen in Holzbauweise«."),
                ("Wegen der Schulvorschriften müssen die Architekten sehr kreativ sein.", "F", "Nenavadne zamisli zahteva pomanjkanje zemljišč, ne predpisi."),
                ("Eine neue Schule in Berlin-Mitte wird die Sporthalle ganz oben haben.", "R", "»in den oberen Etagen wird die Sporthalle sein«."),
            ], ("In Berlin mangelt es sehr an Schulen.", "R"), navodilo="Markieren Sie in der Tabelle, ob folgende Behauptungen richtig (R) oder falsch (F) sind."),
        ],
    },
    3: [
        PIS("Leserbrief", LESERBRIEF_UVOD, [
            "diese Transportmittel kurz darstellen,", "sich über ihren Einfluss auf die Umwelt äußern", "und über die Fahrkultur nachdenken.",
        ], "120–150", [
            "## Zgradba bralskega pisma",
            ("Nagovor uredništvu: »Sehr geehrte Damen und Herren,« in sklic na članek.", "»In Ihrem Artikel über … habe ich gelesen, dass …«"),
            ("1. iztočnica: prevozna sredstva prihodnosti (električni in samovozeči avtomobili, e-skiroji, hyperloop, droni).", "Kratek opis, ne obnova celega članka."),
            ("2. iztočnica: vpliv na okolje (manj izpustov, a baterije, elektrika, surovine).", "Za in proti."),
            ("3. iztočnica: kultura vožnje (strpnost, varnost, deljenje prevoza, javni promet).", "»Meiner Meinung nach sollten wir …«"),
            ("Pozdrav: »Mit freundlichen Grüßen« in ime.", "120–150 besed."),
        ], 18),
        AUF("Schreiben Sie einen Aufsatz zu einem der beiden Themen. Unterstreichen Sie das gewählte Thema. Drücken Sie Ihre eigene Meinung aus "
            "und führen Sie möglichst viele Beispiele bzw. Argumente an.",
            ["Thema 1: Internet – immer und überall?", "Thema 2: Ein Jahr Pause nach dem Abitur?"], "220–250", [
            "## Načrt",
            ("Uvod: tema in stališče.", "Naslov teme podčrtaj."),
            ("1. tema: stalna povezanost (prednosti: informacije, stik, delo; slabosti: odvisnost, stres, zasebnost); ali potrebujemo čas brez interneta.",
             "Primeri iz vsakdana."),
            ("2. tema: leto premora po maturi (potovanje, delo, prostovoljstvo, jasnejša odločitev o študiju) proti izgubi ritma in časa.", "Tehtanje za in proti."),
            ("Jedro: 2–3 odstavki z argumenti in primeri; povezovalci.", "Zahtevnejše strukture."),
            ("Sklep: stališče z drugimi besedami.", "220–250 besed."),
        ], 19),
    ],
}

VR = {
    1: {
        "A": [
            RF("Recycling Kleidung aus Plastikschrott – macht das Sinn?", [
                ("Die gesammelten PET-Flaschen werden alle zusammen verarbeitet.", "F", "Stroji plastenke razvrstijo po barvah ali jih kemično razbarvajo."),
                ("Die Recycling-Kleidung hat dauerhafte positive Auswirkung auf die Umwelt.", "F", "»Mit Nachhaltigkeit hat das nichts zu tun.«"),
                ("Die Verarbeitung der PET-Flaschen ist gewinnbringend vor allem für die chemische Industrie.", "R", "»ein Riesengeschäft sei das für die Chemie-Industrie«."),
                ("Aus alten PET-Flaschen werden langanhaltende Produkte hergestellt.", "F", "Iz kratkoživega izdelka nastane »ein weiteres kurzlebiges Modeteil«."),
                ("Die Geschäftsführerin vom Verein Wiege zur Wiege unterstützt die Produktion der PET-Mode.", "F", "Griefahn opozarja na antimon: »Das gehört nicht auf die Haut.«"),
                ("Die Zusammensetzung der Rohstoffe für PET-Kleider ist nachvollziehbar.", "F", "»ist da oft völlig unklar«."),
            ], ("Große Textilfirmen machen Werbung mit ihren PET-Kleidern.", "R"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            FR("Wildtiere im Zirkus verbieten?", [
                ("Was erwartet der Bundesrat von der Bundesregierung?", "Dass sie aktiv wird.", "Zvezni svet je vlado pozval, »endlich aktiv zu werden«."),
                ("Was hat das Leiden der Wildtiere im Zirkus oft zur Folge?", "Ernste Verhaltensstörungen.", "»zu ernsten Verhaltensstörungen führen«."),
                ("Was haben viele Staaten in Zusammenhang mit Wildtierhaltung im Zirkus schon gemacht?", "Sie haben sie begrenzt oder verboten.",
                 "19 članic EU in več kot 30 držav je reje »begrenzt oder verboten«."),
                ("Welche Tierarten eignen sich nicht als Zirkustiere?", "Bären und Elefanten.", "»Elefanten und Bären gehören aber nicht dazu.«"),
                ("Was verursacht den Wildtieren im Zirkus viel Leid und Stress?", "Häufige Transporte in engen Wagen und die Haltung in kleinen Gehegen.",
                 "Ključ sprejme tudi samo »Häufige Transporte«."),
                ("Warum werden in Deutschland Zirkusse auf jedem Aufführungsplatz überprüft?", "Um zu sehen, ob sie sich an die Vorschriften halten.",
                 "»Ob sich die Zirkusse daran halten, wird an jedem Gastspielort kontrolliert.«"),
            ], ("Worin sind sich die Bürger und die Tierärztekammer einig?", "Dass bestimmte Wildtiere im Zirkus verboten werden müssen."),
               navodilo="Beantworten Sie kurz die folgenden Fragen. Die richtigen Lösungen finden Sie nur im Text."),
            ERG("Wildtiere im Zirkus verbieten?", [
                ("Was Tierlehrer heute über Wildtierhaltung in Zirkussen wissen, wurde ihnen häufig ___ weitergegeben.", "über Generationen / seit Generationen",
                 "»ihrer oft über Generationen weitergegebenen Erfahrung«."),
                ("Die gut geführten Zirkusse sorgen dafür, dass Tiere genug Platz und ___ haben.", "Beschäftigungsmöglichkeiten / Beschäftigung",
                 "»Großflächige Freigehege mit Beschäftigungsmöglichkeiten sind Standard.«"),
                ("Durch die ___ an den Tierlehrer wird der Stress reduziert, unter dem Tiere beim Ortswechsel leiden.", "intensive emotionale Bindung / Bindung",
                 "Vedenje živali kaže »eine intensive emotionale Bindung an den Tierlehrer«."),
                ("Bei der Dressur baut man darauf, dass sich das Tier und sein Lehrer ___.", "vertrauen", "Dresura temelji »auf einem starken Vertrauen zwischen Mensch und Tier«."),
                ("Die Dressur ist eine Beschäftigung, durch die Tiere geistig und körperlich ___ bleiben.", "fit", "Živali razvijajo »psychische und physische Fitness«."),
                ("Wegen seiner langen Tradition gehört der Zirkus zu ___.", "dem Kulturgut / der Kultur / dem Kulturerbe", "»ein wichtiges Kulturgut«."),
            ], ("Nicht nur viele Länder sondern auch einige Zirkusse haben erkannt, dass Wildtiere in ihren ___ gehören und nicht in ein Zirkuszelt.",
                "natürlichen Lebensraum"), navodilo="Ergänzen Sie die Sätze. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LMC("Ungesund seit der Renaissance", [
                (["erlangen", "gelangen", "verlangen"], "C", "»verlangen nach« (hrepeneti po)."),
                (["Befahren", "Mitfahren", "Vorfahren"], "C", "»unsere Vorfahren« (predniki)."),
                (["ausladen", "beladen", "einladen"], "B", "»mit Nahrungsmitteln beladen« (natovorjene, polne)."),
                (["ausbreitet", "unterbreitet", "verbreitet"], "C", "»am meisten verbreitet« (najbolj razširjene)."),
                (["hängten", "legten", "stellten"], "C", "»etwas darstellen«: »die beliebteste Fleischkategorie stellten Meeresfrüchte dar«."),
            ], (["Geschmack", "Interesse", "Vorliebe"], "C"),
               navodilo="Lesen Sie den Text und markieren Sie für jede Lücke den Buchstaben (A, B oder C) mit der richtigen Lösung. Nur eine Antwort ist richtig."),
            WB("Globale Bildungskrise 2030", [
                ("Kürze", "kurzen", "Pridevnik v dajalniku: »in dieser kurzen Rede«."),
                ("fortschreiten", "Fortschritt", "»stolz auf den Fortschritt«."),
                ("leuchten", "leuchtend / leuchtenden", "Deležnik I ob pridevniku »orangefarbenen« (prislovno ali pridevniško)."),
                ("Maßnahmen in Not", "Notmaßnahmen", "Zloženka: »Ergreife die Politik nicht schnellstens Notmaßnahmen«."),
                ("Gefahr", "gefährdet", "Deležnik II: »wäre … die Zukunft … gefährdet«."),
                ("erkennen", "Erkenntnissen", "»zu ähnlichen Erkenntnissen kommen« (dajalnik množine)."),
                ("betreffend", "betroffen", "Trpnik stanja: »Am schlimmsten betroffen sind …«."),
                ("Kreis des Teufels", "Teufelskreis", "Zloženka: »im Teufelskreis stecken bleiben«."),
                ("arm", "Armut", "Samostalnik ob »Ungleichheit«."),
                ("Pflicht", "verpflichtet", "»sich verpflichten zu« (zavezati se)."),
            ], ("20 Jahre alt", "20-jährige"), navodilo="Lesen Sie den Text und ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
            UM("Verkehr: Kampf um die Lücke", [
                ("Jedes dritte Auto, das in der Großstadt herumfährt,", "___ sucht eine Lücke.", "Jedes dritte in der Großstadt herumfahrende Auto",
                 "Oziralni odvisnik skrčiš v razširjeni prilastek z deležnikom I."),
                ("sind die Deutschen auf der Suche nach Parkplätzen", "560 Millionen Stunden im Jahr ___.",
                 "suchen die Deutschen nach Parkplätzen / suchen die Deutschen Parkplätze", "Glagolsko-imensko zvezo »auf der Suche sein« zamenjaš z glagolom »suchen«."),
                ("um dieses Zivilisationsproblem zu lösen", "Rund ein Dutzend Start-ups … sind entstanden, ___.", "damit sie dieses Zivilisationsproblem lösen",
                 "Namerni »um … zu« preoblikuješ v odvisnik z »damit«; glagol na koncu."),
                ("„Könnten wir Ihre Garagen tagsüber nutzen?“", "Als die Universität Köln ihr Parkhaus abreißen ließ, fragten zwei Studenten bei Anwohnern nach, ___.",
                 "ob sie ihre Garagen tagsüber nutzen könnten", "Premi govor (da/ne vprašanje) v posredni govor z »ob«; zaimki se spremenijo (wir → sie, Ihre → ihre)."),
                ("den gebuchten Parkplatz jemand weggeschnappt hat", "Doch was ist, wenn ___?", "der gebuchte Parkplatz (von jemandem) weggeschnappt worden ist",
                 "Tvornik v perfektu preoblikuješ v trpnik v perfektu: »weggeschnappt worden ist«."),
            ], ("ein fünf Meter langes, keine drei Meter breites und fensterloses Objekt",
                "… ein Objekt, das fünf Meter lang, keine drei Meter breit und fensterlos ist, …"),
               navodilo="Lesen Sie den Text und formen Sie die unterstrichenen Sätze bzw. Satzteile um."),
        ],
    },
    2: {
        "A": [SPITZE],
        "B": [
            FR("Schulen in Berlin", [
                ("Welche Maßnahme hinderte in der Vergangenheit den Schulbau?", "Das Sparen. / Der harte Sparkurs.", "»durch den harten Sparkurs … keine neuen Schulen gebaut«."),
                ("Was wird in Berlin bis 2025 erwartet?", "Ein Zuwachs von 86 000 Schülern.", "»bis 2025 noch mal 86 000 Schüler dazu kommen«."),
                ("Wie ist die Gesellschaftsstruktur des Stadtteils Pankow?", "Dort leben viele Familien mit Kindern.", "»Besonders viele Menschen mit Kindern hat der Bezirk Pankow … dazu gewonnen.«"),
                ("Was passiert mit dem Architektenwettbewerb?", "Er wurde verkürzt und vereinfacht.", "»einen … vereinfachten und verkürzten Architektenwettbewerb«."),
                ("Welches Material ist für die Neubauten vorgesehen?", "Holz.", "»Schulen in Holzbauweise«."),
                ("Was erfordert die Grundstücksknappheit der Berliner Innenstadt?", "Ungewöhnliche Ideen.", "»erfordert dabei ungewöhnliche Ideen«."),
                ("Wie wird das Problem der Sportflächen gelöst?", "Sie werden in den oberen Etagen gebaut.", "Telovadnica bo v zgornjih nadstropjih: »in die Höhe«."),
            ], ("Welche Folge hat das schnelle Wachsen Berlins?", "Es gibt zu wenige Schulen."), navodilo="Antworten Sie kurz."),
        ],
    },
    3: [
        PIS("Leserbrief", LESERBRIEF_UVOD, [
            "diese Transportmittel kurz darstellen,", "sich über ihren Einfluss auf die Umwelt äußern,", "über die Fahrkultur nachdenken und",
            "die Perspektive dieser Transportmittel einschätzen.",
        ], "150–180", [
            "## Zgradba bralskega pisma",
            ("Nagovor in sklic na članek v OZJ.", "Uradni slog."),
            ("1. iztočnica: prevozna sredstva prihodnosti.", "Kratko in konkretno."),
            ("2. iztočnica: vpliv na okolje.", "Za in proti."),
            ("3. iztočnica: kultura vožnje.", "Konjunktiv II za predloge."),
            ("4. iztočnica: prihodnost teh prevoznih sredstev (cena, infrastruktura, sprejetost).", "»Ich bin überzeugt, dass …«; »Es ist fraglich, ob …«"),
            ("Pozdrav in ime.", "150–180 besed."),
        ], 18),
        AUF("Schreiben Sie einen Aufsatz zu einem der beiden Themen. Unterstreichen Sie das gewählte Thema.", [
            "Thema 1: Sehnsucht und Träume im Roman „Das Mädchen mit dem Fingerhut“",
            "Thema 2: „Sie mögen Kinder nicht, die Augenbrauen haben wie du. Ich weiß, dass es so ist. Du weißt es auch, darum versteckst du deine Augenbrauen.“ (S. 81)",
        ], "250–300", [
            "## Načrt",
            ("Uvod: avtor, delo, izbrana tema in teza.", "Brez obnove celotne zgodbe."),
            ("1. tema: Yizino hrepenenje po domu, varnosti in toplini; sanje o tem, da bi jo kdo sprejel; sanje Ariana in Schamhana.", "Pokaži, kako sanje poganjajo dejanja."),
            ("2. tema: tujost in predsodki: videz (obrvi) kot znak drugačnosti, skrivanje identitete in strah pred zavrnitvijo.", "Citat postavi v sobesedilo."),
            ("Jedro: 2–3 odstavki z dokazi iz romana.", "Zahtevnejše strukture."),
            ("Sklep: lastno vrednotenje.", "250–300 besed."),
        ], 21, delo="Michael Köhlmeier: „Das Mädchen mit dem Fingerhut“"),
    ],
}
