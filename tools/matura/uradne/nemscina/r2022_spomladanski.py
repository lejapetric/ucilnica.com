# Nemščina, spomladanski rok 2022 (M221-251-1-1/2/3 osnovna, M221-252-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M221-251-1-4; razlage so naše.
LETO, ROK = 2022, "spomladanski"
DATUM = "torek, 7. junij 2022"
RIC = {
    "OR": {1: "https://www.ric.si/mma/M221-251-1-1.pdf/2022101109553618/?m=1665474936", 2: "https://www.ric.si/mma/M221-251-1-2.pdf/2022101109553632/?m=1665474936", 3: "https://www.ric.si/mma/M221-251-1-3.pdf/2022101109553502/?m=1665474935"},
    "VR": {1: "https://www.ric.si/mma/M221-252-1-1.pdf/2022101109553797/?m=1665474937", 2: "https://www.ric.si/mma/M221-252-1-2.pdf/2022101109553631/?m=1665474936", 3: "https://www.ric.si/mma/M221-252-1-3.pdf/2022101112584870/?m=1665485928"},
    "ocenjevanje": "https://www.ric.si/mma/M221-251-1-4.pdf/2022101109554297/?m=1665474942",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2022101112573329",
}
TOCKE = {("OR", 1): 43, ("OR", 2): 14, ("OR", 3): 37, ("VR", 1): 43, ("VR", 2): 14, ("VR", 3): 39}

VIRI = {
    "An die Spitze getanzt": ("Nach: Süddeutsche Zeitung, 4. 8. 2020", "Članek o uspehu aplikacije TikTok: oglaševanje, ustvarjalnost uporabnikov, algoritem in politična vsebina."),
    "Gleichberechtigte Modewelt": ("Nach: Presse und Sprache, Mai 2020",
        "Članek o oblikovalki Semi Gedik, ki je v Berlinu ustanovila modno znamko »Auf Augenhöhe« za ljudi nizke rasti."),
    "Firmen wollen Formen und Namen schützen": ("Nach: Kindernachrichten", "Novica o blagovnih znamkah in njihovi zaščiti (primer Ritter Sport). Pri vsaki vrzeli so tri možnosti."),
    "Die Rätsel um das Bermuda-Dreieck": ("Nach: Wissensartikel für Jugendliche", "Kratko besedilo o Bermudskem trikotniku in razlagah izginotij. Besedilo z vrzelmi."),
    "Wie schützen sich Tiere vor Kälte?": ("Nach: Kindernachrichten", "Novica o tem, kako se divje živali zaščitijo pred mrazom. Besede v oklepajih so ob vrzelih."),
    "Ich bin Autist.": ("Nach: Die Zeit, Nr. 33, 6. 8. 2020",
        "Osebna izpoved novinarja z Aspergerjevim sindromom: otroštvo, pozna diagnoza, učenje socialnih pravil in sprejetje."),
    "Knusprige Grillen": ("Nach: Presse und Sprache, August 2020",
        "Članek o dveh Münchenčanih, ki pražita in prodajata murne ter načrtujeta lastno ekološko farmo."),
    "Physik-Nobelpreis 2020 für Forschung zu Schwarzen Löchern": ("Nach: dw.com, 2020", "Novica o Nobelovi nagradi za fiziko 2020. Besedilo z vrzelmi."),
    "Von grünen Männchen und strahlenden Mädchen": ("Nach: geo.de (GEOlino)", "Članek o zgodovini semaforjev in semaforskih možicev; podčrtane dele je treba preoblikovati."),
    "Britische Schule mit neuem Konzept: Mehr als 60 Grundschüler in einer Klasse": ("Nach: spiegel.de, 2020",
        "Novica o britanski osnovni šoli z razredom več kot 60 učencev. Besede v oklepajih so ob vrzelih."),
    "Comic-Serie Peanuts": ("Nach: br.de (Bayern 2, Kalenderblatt), 2020", "Radijski prispevek o stripu Peanuts in avtorju Charlesu M. Schulzu."),
    "Das Unternehmen „Quelle“": ("Nach: kalenderblatt.de (DW), 2020", "Prispevek o Gustavu Schickedanzu in kataloški prodaji Quelle."),
}

QUELLE = ERG("Das Unternehmen „Quelle“", [
    ("Als Teilhaber einer Verkaufsfirma konnte Schickedanz seine ___ nicht realisieren.", "Ideen", "»kann sich aber mit seinen Ideen nicht durchsetzen«; »Firma« ni sprejeto."),
    ("Das Versandhaus bekam den Namen „Quelle“ im Jahr ___.", "1927", "»am 26. Oktober 1927 schließlich das Versandhaus Quelle«; leta 1923 je ustanovil podjetje."),
    ("Schickedanz suchte nach ___, die zuverlässig sind.", "Lieferanten", "»auf die Suche nach zuverlässigen Lieferanten«."),
    ("Die Kundendatei organisierte Schickedanz nach dem ___ Vorbild.", "amerikanischen", "»Nach amerikanischem Vorbild baut der Unternehmer … eine … Kundendatei auf.«"),
    ("Anfangs wurden die Kunden von „Quelle“ durch Werbeblätter informiert und später durch den ___.", "Quelle-Katalog / Katalog",
     "Najprej oglasi v lokalnih listih, po enem letu »erscheint der Quelle-Katalog«."),
    ("Während des Zweiten Weltkrieges wurde die Kundendatei ___.", "vernichtet / zerstört", "»die Kundendatei wird komplett vernichtet«."),
    ("Im Jahr 1990 begann „Quelle“ auch ___ zu verkaufen.", "online / im Internet", "»Mit Aufkommen des Internet in den 1990er-Jahren setzt auch Quelle auf den Onlinehandel.«"),
], ("Gustav Schickedanz war bekannt in der deutschen ___.", "Wirtschaftsgeschichte"), navodilo="Ergänzen Sie sinngemäß. Die richtigen Informationen hören Sie nur im Text.")

OR = {
    1: {
        "A": [
            ZU("An die Spitze getanzt", {
                "A": "In nur wenigen Jahren wurde Tiktok sehr erfolgreich.", "B": "Die Vorschläge von Tiktok basieren auf gleichen Kriterien wie bei Facebook oder Instagram.",
                "C": "Mit Hilfe der App engagieren sich Jugendliche auch politisch.", "D": "Mit der App können die Nutzer ihre Talente zeigen.",
                "E": "Die Nutzer fühlen sich bei Tiktok wie zu Hause.", "F": "Es lohnte sich, bei den Rivalen zu werben.", "G": "Die Nutzer allein machen die App erfolgreich.",
                "H": "Die App empfiehlt den Nutzern Inhalte aufgrund ihrer Tätigkeit.", "I": "Einige fühlen sich von der App bedroht, die anderen nicht.",
            }, [
                ("Textteil 1 (»zu einer digitalen Heimat geworden«)", "E", "Aplikacija je postala »digitalni dom«."),
                ("Textteil 2 (in knapp vier Jahren alle Download-Rekorde gebrochen)", "A", "Uspeh v le nekaj letih."),
                ("Textteil 3 (eine Milliarde Dollar für Anzeigen bei Facebook, Instagram, Twitter)", "F", "Oglaševanje pri tekmecih se je izplačalo. G je past: uspeh ni samo zasluga uporabnikov."),
                ("Textteil 4 (Musikindustrie castet die Stars von morgen)", "D", "Uporabniki pokažejo talent, iščejo jih glasbena industrija in agenti."),
                ("Textteil 5 (der Algorithmus wertet aus, welche Videos man sich länger ansieht)", "H",
                 "Priporočila temeljijo na dejavnosti uporabnika. B je napačen, ker za razliko od Facebooka ni treba imeti prijateljev."),
                ("Textteil 6 (Klimawandel, Proteste, leere Arena)", "C", "Politično udejstvovanje mladih."),
            ], ("Textteil 0 (Spionagewerkzeug, Konkurrent)", "I"),
               navodilo="Lesen Sie zuerst die Textteile von 1 bis 6. Lesen Sie dann die Überschriften (A bis H) und entscheiden Sie, welche Überschrift am besten "
                        "zu welchem Textteil passt. Sie dürfen jede Überschrift und jeden Textteil nur einmal verwenden. Zwei Überschriften sind zu viel."),
            ERG("Gleichberechtigte Modewelt", [
                ("Kleinwüchsige sind alle, die höchstens ___ sind.", "1,40 Meter groß", "»wer nicht größer als 1,40 Meter ist«. Brez merske enote odgovor ni sprejet."),
                ("Kleinwuchs gehört zu ___.", "den Behinderungen / Behinderungen", "»zählt der Kleinwuchs offiziell zu den Behinderungen«."),
                ("Häufig werden Kleinwüchsige wegen ihrer Größe ___.", "nicht ernst genommen / beleidigt / diskriminiert",
                 "»weniger ernst genommen. Oder sie werden sogar beleidigt«."),
                ("Obwohl Kleinwüchsige so groß wie Kinder sind, haben sie ___ Maße.", "unterschiedliche / andere / nicht die gleichen",
                 "»Ihre Körpergröße ähnelt zwar der eines Kindes, aber die Maße unterscheiden sich sehr.«"),
                ("Kleinwüchsige könnten ihre Kleider nähen lassen, aber das ist ___.", "(zu) teuer / nicht günstig", "Oblačila po meri »kostet viel mehr Geld«."),
                ("Sema Gediks Firma spielt eine große Rolle bei der ___ der Kleinwüchsigen in die Gesellschaft.", "Integration",
                 "»einen entscheidenden Beitrag zur Integration geleistet«."),
            ], ("Die Modeindustrie ___ schon vor Jahren den Bedarf nach Mode für Kleinwüchsige.", "erkannte")),
            FR("Gleichberechtigte Modewelt", [
                ("Wo suchten Kleinwüchsige oft nach Kleidungsstücken?", "In der Kinderabteilung.", "»Die meisten Kleinwüchsigen müssen sich passende Kleidung in der Kinderabteilung suchen.«"),
                ("Was wollte Sema Gedik mit ihrer Modemarke erreichen?", "Die benachteiligte Situation der Kleinwüchsigen verbessern. / Mode für Kleinwüchsige produzieren.",
                 "»wollte diese benachteiligte Situation verbessern«."),
                ("Was musste Sema Gedik tun, um ihre Maßtabellen zu erstellen?", "Viele Menschen vermessen.", "»hat … zuerst viele Menschen vermessen«."),
                ("Wer hilft ihr, die Kollektion zu entwickeln?", "Ihre Kunden.", "»arbeitet sie eng mit ihren Kunden zusammen«."),
                ("Wo kann man Sema Gediks Kleider kaufen?", "Im Online-Shop.", "»ganz einfach im Online-Shop zu bestellen«."),
                ("Wo haben Models Sema Gediks Mode zur Schau gestellt?", "Auf der Berliner Modewoche.", "Samo »in Berlin« ali »auf dem Laufsteg« ni dovolj."),
            ], ("Wie wurden die Kleinwüchsigen in Freizeitparks dargestellt?", "Als Attraktion."),
               navodilo="Beantworten Sie kurz die Fragen. Die richtigen Informationen finden Sie nur im Text."),
        ],
        "B": [
            LMC("Firmen wollen Formen und Namen schützen", [
                (["erstes", "ersten", "erster"], "B", "»auf den ersten Blick« (tožilnik moškega spola po določnem členu)."),
                (["der", "die", "das"], "A", "Rodilnik ženskega spola: »die Verpackung der Schokolade«."),
                (["darum", "dafür", "dazu"], "A", "»sich bemühen um« → »sich darum bemühen, …«."),
                (["weiterleihen", "ausleihen", "verleihen"], "C", "»einem Produkt eine Form verleihen« (dati)."),
                (["schmeckt", "geschmeckt", "schmeckte"], "B", "Perfekt: »gut geschmeckt hat«."),
                (["nennt", "sagt", "heißt"], "A", "»sein Produkt genauso nennen« (poimenovati)."),
                (["sein", "werden", "lassen"], "C", "»schützen lassen« (dati zaščititi)."),
                (["ermöglichen", "zulassen", "verhindern"], "C", "Zaščita prepreči, da bi kdo posnemal znamko."),
                (["werden", "wurde", "worden"], "A", "Nedoločnik trpnika po naklonskem glagolu: »bestraft werden kann«."),
                (["Fund", "Fall", "Fach"], "B", "»mit einem Fall zu tun haben« (primer)."),
            ], (["erkennt", "verkennt", "bekennt"], "A"),
               navodilo="Lesen Sie den Text und markieren Sie die richtige Antwort (A, B oder C). Nur eine Antwort ist richtig."),
            LU("Die Rätsel um das Bermuda-Dreieck", [
                ("sich", "»es handelt sich um« (gre za)."),
                ("mit", "»es begann mit einem Bericht«."),
                ("wurde", "Brezosebni trpnik v pretekliku: »In diesem Artikel wurde … berichtet«."),
                ("einem / ihrem", "»bei« + dajalnik: »bei einem Übungsflug«."),
                ("den", "»in den nächsten Jahren« (dajalnik množine)."),
                ("der", "Rodilnik množine: »in den Köpfen der Menschen«."),
                ("dass", "»Die einen sagen, dass …«."),
                ("ist / heißt", "»Eine bekannte (Theorie) ist zum Beispiel Methan-Gas.«"),
                ("nicht / keineswegs / nie", "Teorije »nicht alle Fälle« pojasnijo."),
                ("bis / auch / noch", "»bis heute« (do danes)."),
            ], "der"),
            WB("Wie schützen sich Tiere vor Kälte?", [
                ("wilde Tiere", "Wildtiere", "Zloženka v množini."),
                ("Flug", "fliegen", "Glagol v sedanjiku množine: »Störche … fliegen … in wärmere Gebiete«."),
                ("atmen", "Atmung", "Samostalnik: »verlangsamen ihre Atmung«."),
                ("wohnen", "Wohnung / Wohnungen", "»in seine Wohnung unter der Erde«."),
                ("Ähnlichkeit", "ähnlich", "»Das ist so ähnlich wie bei uns.«"),
            ], ("Wärme", "warme"), navodilo="Lesen Sie den Text und ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
        ],
    },
    2: {
        "A": [
            RF("Comic-Serie Peanuts", [
                ("Bildergeschichten waren bei den Amerikanern schon immer sehr beliebt.", "R", "»liebte es täglich Bildergeschichten zu lesen. Immer schon.«"),
                ("Die Peanuts Helden stellten eine neue Stilart der Comics dar.", "R", "»die berühmtesten Comic-Helden dieses neuen Stils«."),
                ("Am 2. Oktober 1950 wurde die erste Peanuts-Geschichte gedruckt.", "R", "»am zweiten Oktober 1950 in den USA erschien«."),
                ("In den Peanuts-Geschichten erscheinen auch Erwachsene.", "F", "»ohne dass jemals ein Erwachsener in den Comics zu sehen wäre«."),
                ("Der Zeichner Schulz äußert durch die Peanuts-Helden einen besonderen Humor.", "R", "»ein neuer, feiner, selbstironischer Humor«."),
                ("Alle Peanuts-Geschichten malte Schulz allein.", "R", "»alle selbst, ohne Schablonen, ohne Assistenten«."),
                ("Der Verlag gab den Comic-Helden den Namen Peanuts.", "R", "Ime so izumili »Verlagsvertreter«."),
            ], ("Der Peanuts-Comic erschien in den Zeitungen trotz zu wenig Platz.", "R"),
               navodilo="Markieren Sie in der Tabelle, ob folgende Behauptungen richtig (R) oder falsch (F) sind."),
        ],
        "B": [QUELLE],
    },
    3: [
        PIS("Beschwerde (E-Mail)", "Im Onlinebuchantiquariat allesfürleser.de bestellten Sie ein Buch. Als Sie das Paket erhielten, stellten Sie fest, dass mit dem Buch "
            "etwas nicht in Ordnung ist. Schreiben Sie eine Beschwerde an die Kontaktperson des Antiquariats, in der Sie folgende Inhaltspunkte beachten:\n\n"
            "Ihr Name ist Vasja Novak. Vergessen Sie bitte nicht Anrede und Gruß. (Von: vasja.n@netz.com, An: allesfürleser@service.de, Betreff: ___)", [
            "erklären Sie den Grund für die Beschwerde,", "beschreiben Sie genau das Problem und", "schlagen Sie eine Lösung Ihres Problems vor.",
        ], "120–150", [
            "## Zgradba pritožbe",
            ("Zadeva: »Beschwerde über die Bestellung Nr. …«; nagovor »Sehr geehrte Damen und Herren,«.", "Vikanje, vljuden, a odločen slog."),
            ("1. iztočnica: razlog (kdaj in kaj si naročil, kaj je narobe).", "»Am … habe ich bei Ihnen das Buch … bestellt.«"),
            ("2. iztočnica: natančen opis težave (manjkajoče strani, poškodba, napačna izdaja, slabše stanje od opisa).", "Konkretni podatki."),
            ("3. iztočnica: rešitev (zamenjava, vračilo denarja, popust).", "»Ich bitte Sie, mir … zu erstatten.«; »Ich erwarte …«"),
            ("Zaključek: »Mit freundlichen Grüßen, Vasja Novak«.", "120–150 besed."),
        ], 18),
        AUF("Schreiben Sie einen Aufsatz zu einem der beiden Themen. Unterstreichen Sie das gewählte Thema. Drücken Sie Ihre eigene Meinung aus "
            "und führen Sie möglichst viele Beispiele bzw. Argumente an.",
            ["Thema 1: Hektik: ein Muss der modernen Zeit?", "Thema 2: Lernt man für das Leben oder nur für die Noten?"], "220–250", [
            "## Načrt",
            ("Uvod: tema in stališče.", "Naslov teme podčrtaj."),
            ("1. tema: naglica v šoli, službi in prostem času; ali je nujna ali si jo ustvarjamo sami; kako upočasniti.", "Primeri iz vsakdana."),
            ("2. tema: znanje za življenje proti učenju za ocene (pritisk, ocene kot motivacija, praktično znanje, kritično mišljenje).", "Lastne izkušnje."),
            ("Jedro: 2–3 odstavki z argumenti in primeri; povezovalci.", "Zahtevnejše strukture."),
            ("Sklep: stališče z drugimi besedami.", "220–250 besed."),
        ], 19),
    ],
}

VR = {
    1: {
        "A": [
            RF("Ich bin Autist.", [
                ("Auf Rat eines Therapeuten ließ sich der Autor auf Asperger testen.", "F", "Testiranje mu je priporočil prijatelj."),
                ("Als er die Diagnose bekam, wurde seine Familie erleichtert.", "F", "Diagnoze sprva ni povedal nikomur, niti staršem; ti so izvedeli šele pozneje."),
                ("Der Autor versuchte, durch das Nachahmen weniger aufzufallen.", "R", "Analiziral je filmske like in »imitierte … das Verhalten«."),
                ("Aus der Fachliteratur erfuhr der Autor, dass Autisten manches gemeinsam haben.", "R / F",
                 "**Ključ RIC sprejme oba odgovora.** Besedilo pravi, da se avtisti med seboj zelo razlikujejo, »nur einige Kriterien erfüllen fast alle«; trditev je torej dvoumna."),
                ("Der Autor findet es schwer, bei beiläufigen Alltagsgesprächen mitzumachen.", "R", "Prijateljstva so propadla »an meiner Unfähigkeit zum Small Talk«."),
                ("Der Autor setzte sich oft freiwillig Situationen aus, die für ihn sehr stressig waren.", "R", "»habe ich mich immer wieder Situationen ausgesetzt, in denen mir übel wurde vor Angst«."),
            ], ("Die Autisten finden es schwer, Kontakte anzuknüpfen.", "R"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            ERG("Knusprige Grillen", [
                ("Im Vergleich mit den meisten Kulturen der Welt ___ sich im Westen noch immer viele vor Insekten in der Ernährung.", "ekeln",
                 "»man ekelt sich vielleicht sogar vor ihnen«."),
                ("Die Idee für ihr Geschäft bekamen Hirte und Rasch ___.", "durch einen Artikel der FAO / beim Lesen eines Artikels",
                 "Prebrala sta članek »Food and Agriculture Organisation«. »vor vier Jahren« ne drži, takrat sta podjetje šele zagnala."),
                ("Sie entschieden sich für Grillenzucht, weil sie ___ als Fleischproduktion ist.", "nachhaltiger / umweltfreundlicher / ressourcenschonender",
                 "»dass die Produktion von Insekten viel nachhaltiger sei als die von Fleisch«."),
                ("Bald gaben sie die Grillenzucht auf, weil sie dafür ___ hatten.", "nicht genug Platz / zu wenig Platz", "»dass sie viel mehr Platz brauchten, als ihnen in ihrem Keller zur Verfügung stand«."),
                ("Der ___ der Grillen hängt von ihrem Futter ab.", "Geschmack", "Murni, hranjeni z ribjo moko, »schmecken auch nach Fisch«."),
                ("Hirte und Rasch bereiten die Grillen in einer ___ Küche zu.", "gemieteten / gastronomischen", "»mieten die beiden eine Gastronomieküche in der Nähe«."),
            ], ("Josef Hirte und Mathias Rasch sind zwei Münchner, die die Grillen nicht nur verkaufen, sondern auch selbst zubereiten und ___.", "essen")),
            FR("Knusprige Grillen", [
                ("In welchem Zustand sind die Grillen, wenn sie Hirte und Rasch aus Holland bekommen?", "Fertig getrocknet.", "»Wenn die schon fertig getrockneten Insekten … ankommen«."),
                ("Wie bereiten Hirte und Rasch die Grillen zu?", "Sie rösten und würzen sie.", "»rösten und würzen die Grillen in verschiedenen Geschmacksrichtungen«. Cvrtnik ni pravilno."),
                ("Wo werden die meisten Grillen verkauft?", "In ihrem Online-Shop.", "»hauptsächlich über ihren Online-Shop »Wicked Cricket««."),
                ("Wofür werden die Grillen in der deutschen Küche meistens verwendet?", "Als Topping für Suppen, Salate oder Süßkartoffeln.", "»vor allem als Topping«."),
                ("Warum können Grillen die Fleischproduktion noch nicht ersetzen?", "Sie sind zu teuer. / Weil sie erst in der Probephase sind.",
                 "So še draga delikatesa (7 g za 4,90 evra) in v EU šele v poskusni fazi."),
                ("Wie wollen Hirte und Rasch in der Zukunft die Grillenmenge vergrößern?", "Sie möchten eine eigene biologische Grillenfarm bauen.", "Projekt »Grüne Grille«."),
            ], ("Welche Grillenart wird von Hirte und Rasch verkauft?", "Heimchen."),
               navodilo="Beantworten Sie kurz die Fragen. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LU("Physik-Nobelpreis 2020 für Forschung zu Schwarzen Löchern", [
                ("werden / wurden", "Trpnik: »Genzel und Ghez werden … ausgezeichnet«."),
                ("mit", "Ločljivi glagol »mitteilen«: »teilte … mit«."),
                ("steigt / stieg", "»Der Frauenanteil steigt von 1,4 auf 1,9 Prozent.«"),
                ("für", "»jemanden für etwas begeistern«."),
                ("zu", "»es gibt viel zu erforschen« (nedoločnik z »zu«)."),
            ], "von"),
            UM("Von grünen Männchen und strahlenden Mädchen", [
                ("Im Winter 1868 wurde die weltweit erste Ampel-Anlage … aufgestellt.", "___",
                 "Im Winter 1868 stellte man die weltweit erste Ampel-Anlage vor dem Parlament in London auf.", "Trpnik v pretekliku spremeniš v tvornik z »man«."),
                ("denn er gab seine Signale mit beweglichen Armen", "Der Apparat unterschied sich damals noch stark von den heutigen Anlagen, ___.",
                 "weil er Signale mit beweglichen Armen gab", "Priredni »denn« zamenjaš z »weil«; glagol na konec."),
                ("um sich weiter gefahrlos … bewegen zu können", "Dort hatten Verkehrs-Experten beschlossen, dass Fußgänger ihre eigenen Ampeln brauchten, ___.",
                 "damit sie sich weiter gefahrlos zwischen den wachsenden Blechlawinen der Autos bewegen können",
                 "Namerni »um … zu« v odvisnik z »damit« (ali »so dass«) in osebkom »sie«."),
                ("Sorge tragen", "… wo schon seit Jahren rote und grüne Mädchen ___, dass Fußgänger heil … gelangen.", "dafür sorgen",
                 "Glagolsko-imensko zvezo »Sorge tragen« zamenjaš z glagolom »dafür sorgen«."),
                ("eine der dahintersteckenden Überlegungen", "Die Gleichberechtigung von Mann und Frau war übrigens nur ___.", "eine der Überlegungen, die dahinterstecken",
                 "Deležnik I kot prilastek razvežeš v oziralni odvisnik."),
            ], ("dass sie miteinander auskommen", "… miteinander auszukommen."), navodilo="Lesen Sie den Text und formen Sie die unterstrichenen Satzteile um."),
            WB("Britische Schule mit neuem Konzept: Mehr als 60 Grundschüler in einer Klasse", [
                ("sich aufregen", "Aufregung", "»sorgt für Aufregung«."),
                ("Orientierung auf die Zukunft", "zukunftsorientierte", "Zloženi pridevnik pred samostalnikom: »eine zukunftsorientierte Maßnahme«."),
                ("Schüler der 6. Klasse", "Sechstklässler", "»alle Sechstklässler«."),
                ("senden", "Sender", "»der britische Sender BBC«."),
                ("angeben", "Angaben", "»entgegen den Angaben der Schule«."),
                ("Verantwortung", "verantwortlich", "»für die Schüler seien … verantwortlich«."),
                ("Leiter der Schule", "Schulleiter", "Zloženka: »der Schulleiter Jonathan Bishop«."),
                ("begrenzt", "Begrenzung / Begrenzungen", "»keine Begrenzung dafür, wie groß …«; »Grenzen« ni sprejeto."),
                ("Automat", "automatisch", "Prislov: »nicht automatisch besser lernen«."),
                ("durchschnittlich", "Durchschnitt", "»über dem nationalen … Durchschnitt«."),
            ], ("Klasse in der Grundschule", "Grundschulklasse"), navodilo="Lesen Sie den Text und ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
        ],
    },
    2: {
        "A": [
            FR("Comic-Serie Peanuts", [
                ("Womit waren die Zeitungen in den 1950er Jahren voll?", "Mit Anzeigen. / Mit Werbung.", "»drängelten sich die Werbekunden … um Anzeigen zu schalten«."),
                ("Welchen zwei Kriterien folgten die neuen Comics?", "Hell und schnell.", "»Hell und schnell sollten die Comics sein.«"),
                ("Wie sah der Hintergrund der neuen Art des Comic-Zeichnens aus?", "Weiß. / Hell.", "»Viel Weiß vom Zeichenblatt blieb da zu sehen.«"),
                ("Wen gab es in den Comic-Geschichten nie zu sehen?", "Erwachsene.", "»ohne dass jemals ein Erwachsener in den Comics zu sehen wäre«."),
                ("Was brachte der Peanuts-Humor dem Zeichner Schulz?", "Reichtum. / Er wurde reich.", "»machte ihn zu einem der reichsten Männer der USA«."),
                ("Wie viele Peanuts-Geschichten zeichnete Schulz?", "18 000.", "»an die 18.000 Peanuts-Geschichten«."),
                ("Wer gab den Comic-Helden den Namen Peanuts?", "Die Verlagsvertreter. / Der Verlag.", "»Die hatten den Namen Peanuts erfunden.«"),
            ], ("Woran mangelte es in den amerikanischen Zeitungen in den 1950er Jahren?", "An Platz."), navodilo="Beantworten Sie kurz die Fragen."),
        ],
        "B": [QUELLE],
    },
    3: [
        PIS("Beschwerde (E-Mail)", "In Ihrem Wohnort verlaufen gerade umfangreiche Sanierungsarbeiten der Wasserleitung, was Sie sehr stört. Schreiben Sie eine Beschwerde "
            "an die Gemeinde, in der Sie folgende Inhaltspunkte beachten:\n\nIhr Name ist Vasja Novak. Vergessen Sie bitte nicht Anrede und Gruß. "
            "(Von: vasja.n@netz.com, An: gemeinde@meinort.de, Betreff: ___)", [
            "erklären Sie den Grund für die Beschwerde,", "beschreiben Sie die gegenwärtige Situation,", "beschreiben Sie, wie das Ihren Alltag beeinflusst, und",
            "schlagen Sie eine Lösung des Problems vor.",
        ], "150–180", [
            "## Zgradba pritožbe",
            ("Zadeva in nagovor »Sehr geehrte Damen und Herren,«.", "Uradni slog."),
            ("1. iztočnica: razlog za pritožbo (dela na vodovodu v tvoji ulici).", "»Ich wende mich an Sie, weil …«"),
            ("2. iztočnica: trenutno stanje (hrup, prah, zaprte ceste, izpadi vode, trajanje).", "Natančni podatki: od kdaj, kako dolgo, ob katerih urah."),
            ("3. iztočnica: vpliv na vsakdan (učenje za maturo, spanje, pot v šolo, parkiranje).", "Primeri."),
            ("4. iztočnica: predlog rešitve (delovni čas, obvestila vnaprej, nadomestna oskrba z vodo, obvoz).", "Konjunktiv II: »Es wäre sinnvoll, wenn …«"),
            ("Zaključek in podpis.", "150–180 besed."),
        ], 18),
        AUF("Schreiben Sie einen Aufsatz zu einem der beiden Themen. Unterstreichen Sie das gewählte Thema.", [
            "Thema 1: Das Anderssein als Problem der Figuren im Roman „Ich nannte ihn Krawatte“",
            "Thema 2: „Ich hatte keinen Mund. Weder beteiligte ich mich am Gerede der anderen, noch hielt ich etwas dagegen. Es galt draußen zu bleiben, "
            "wenn drinnen die Welt zerfiel.“ (S. 79)",
        ], "250–300", [
            "## Načrt",
            ("Uvod: avtorica, delo, izbrana tema in teza.", "Brez obnove celotne zgodbe."),
            ("1. tema: drugačnost Hira (hikikomori, umik iz družbe) in Tetsuja (»Krawatte«, ki skriva izgubo službe); pritisk japonske družbe na uspeh in prilagajanje.",
             "Primerjaj oba lika in pokaži, kako se zbližata."),
            ("2. tema: Hirov molk in umik: zakaj ostane »zunaj«, kaj ga je zlomilo in kako se začne spet odpirati.", "Citat postavi v sobesedilo."),
            ("Jedro: 2–3 odstavki z dokazi iz romana.", "Zahtevnejše strukture."),
            ("Sklep: lastno vrednotenje.", "250–300 besed."),
        ], 21, delo="Milena Michiko Flašar: „Ich nannte ihn Krawatte“"),
    ],
}
