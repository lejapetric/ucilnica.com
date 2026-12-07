# Nemščina, jesenski rok 2022 (M222-251-1-1/2/3 osnovna, M222-252-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M222-251-1-4; razlage so naše.
LETO, ROK = 2022, "jesenski"
DATUM = "petek, 26. avgust 2022"
RIC = {
    "OR": {1: "https://www.ric.si/mma/M222-251-1-1.pdf/2023040312531556/?m=1680519195", 2: "https://www.ric.si/mma/M222-251-1-2.pdf/2023040312531495/?m=1680519194", 3: "https://www.ric.si/mma/M222-251-1-3.pdf/2023040312531403/?m=1680519194"},
    "VR": {1: "https://www.ric.si/mma/M222-252-1-1.pdf/2023040312531599/?m=1680519195", 2: "https://www.ric.si/mma/M222-252-1-2.pdf/2023040312531404/?m=1680519194", 3: "https://www.ric.si/mma/M222-252-1-3.pdf/2023040312531472/?m=1680519195"},
    "ocenjevanje": "https://www.ric.si/mma/M222-251-1-4.pdf/2023040312532433/?m=1680519204",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2023040513130256",
}
TOCKE = {("OR", 1): 43, ("OR", 2): 14, ("OR", 3): 37, ("VR", 1): 43, ("VR", 2): 14, ("VR", 3): 39}

VIRI = {
    "Alexander von Humboldt": ("Nach: Kronen Zeitung, 8. 9. 2019", "Članek ob 250-letnici rojstva Alexandra von Humboldta: potovanje po Ameriki, pogled na naravo kot celoto, svarilo pred podnebnimi spremembami."),
    "Ja, ich will!": ("Nach: Deutsch perfekt 06/2019", "Članek o porokah v Nemčiji: motivi, prijava na matičnem uradu in birokracija pri dvonacionalnih parih."),
    "Emojis oder Memojis?": ("Nach: bento.de", "Članek o emojijih in »memojijih«, avatarjih z lastnim obrazom. Besedilo z vrzelmi."),
    "Viele Kinder wären gern bekannt. Doch ist es wirklich gut, schon als Kind ein Star zu sein?": ("Nach: Kindernachrichten",
        "Kratko besedilo o otrocih, ki sanjajo o slavi. Besede v oklepajih so ob vrzelih."),
    "Wir Kinder haben Rechte!": ("Nach: Kindernachrichten", "Novica o svetovnem dnevu otrok. Pri vsaki vrzeli so štiri možnosti."),
    "Unter Zugzwang": ("Nach: Süddeutsche Zeitung 244/2019", "Članek o švedskem »sramu pred letenjem« (flygskam), padcu števila potnikov na Švedskem in rekordih na nemških letališčih."),
    "Thonet in Zahlen": ("Nach: Kleine Zeitung, 8. 6. 2019", "Kronologija podjetja Thonet ob 200-letnici: stol št. 14, upogibanje lesa, Bauhaus in jeklene cevi."),
    "Wie Oslo die Autos aus der Stadt vertreibt": ("Nach: geo.de", "Članek o tem, kako Oslo z ukinitvijo parkirišč odganja avtomobile iz središča. Besedilo z vrzelmi."),
    "Hannah Arendt": ("Nach: Kindernachrichten", "Kratka biografija Hannah Arendt; podčrtane dele je treba preoblikovati."),
    "Hühnerisierung – eine Anti-Handy-Kampagne": ("Nach: spiegel.de", "Novica o indonezijskem mestu Bandung, ki šolarjem podarja piščance. Besede v oklepajih so ob vrzelih."),
    "Garfield": ("Nach: br.de (Bayern 2, Kalenderblatt), 2019", "Radijski prispevek o stripovskem mačku Garfieldu."),
    "Erste SMS verschickt": ("Nach: br.de (Bayern 2, Kalenderblatt), 2019", "Radijski prispevek o izumu SMS-sporočil."),
}

SMS = ERG("Erste SMS verschickt", [
    ("Die erste SMS gab es schon in den ___ Jahren.", "1980er", "Zamisel je nastala »Mitte der 1980er-Jahre«."),
    ("Weil die Handys damals viel Platz benötigten, hatte man viele ___ umgebaut.", "Autos", "»ihre Autos umbauen lassen, um die Kisten mit den ersten Mobiltelefonen … unterzubringen«."),
    ("Als Vorlage für die normierte Länge einer SMS diente die ___.", "Postkarte", "Hillebrand je sporočila pisal na razglednice: »Mehr schreibt man meistens gar nicht.«"),
    ("Mit der Erfindung der SMS mussten auch die Telefone anders ___ werden.", "konstruiert", "»Aber erst einmal müssen Telefone konstruiert werden, die Textnachrichten … anzeigen.«"),
    ("Ein Vodafone Mitarbeiter schickte am 3.12.1992 die erste SMS seinem Direktor, der gerade auf einer ___ war.", "Weihnachtsfeier", "»Der ist gerade auf einer Weihnachtsfeier.«"),
    ("Das Simsen wurde schnell sehr beliebt, denn es war anfangs ___.", "kostenlos", "»Anfangs sind die SMS kostenlos.«"),
    ("Im Jahre 2012 verschickten die Deutschen durchschnittlich ___ Textnachrichten.", "700", "»Jeder Deutsche schickt im Schnitt 700 Nachrichten pro Jahr.«"),
], ("Kurztexte oder SMS erfand der ___ Friedhelm Hillebrand.", "Ingenieur"), navodilo="Ergänzen Sie sinngemäß.")

OR = {
    1: {
        "A": [
            RF("Alexander von Humboldt", [
                ("Mit dem geerbten Geld konnte Humboldt seine Entdeckungsreise nicht bezahlen.", "F", "»finanzierte mit dem reichen Erbe seiner Familie eine fünfjährige Entdeckungsreise«."),
                ("Durch die Reise nach Mittel- und Südamerika wurde er allerdings noch nicht bekannt.", "F", "»Diese Reise machte Alexander von Humboldt zu einem der berühmtesten Wissenschaftler.«"),
                ("Er erforschte viele Wissensgebiete, unter anderem die Kartografie und Vulkanologie.", "R", "»er war auch Kartograf und Vulkanologe«."),
                ("Es werden nach keinem anderen Wissenschaftler so viele Lebewesen benannt wie nach Humboldt.", "R", "»mehr Pflanzen, Tiere und Plätze nach Humboldt benannt als nach irgendeinem anderen Forscher«."),
                ("Er warnte bereits im 19. Jahrhundert vor dem Klimawandel.", "R", "»warnte … bereits in der ersten Hälfte des 19. Jahrhunderts«."),
                ("Nach Humboldt sollte man die Natur fühlen und auch verstehen.", "R", "Naravi se ne približaš »ausschließlich mit dem Verstand«, temveč »vor allem mit dem Herzen«: torej z obojim."),
            ], ("Alexander von Humboldt war ein vielseitiger Wissenschaftler.", "R"),
               navodilo="Entscheiden Sie, ob diese Behauptungen richtig (R) oder falsch (F) sind. Markieren Sie jeweils den entsprechenden Buchstaben."),
            FR("Ja, ich will!", [
                ("Was ist laut der Umfrage der häufigste Grund für die Heirat?", "Die Verbindung zum Partner wird stärker.", "46 odstotkov: »dass dadurch die Verbindung zum Partner stärker wird«."),
                ("Welchen finanziellen Vorteil hat Heirat für die Deutschen?", "Sie sparen Steuern.", "»dass wir als Ehepaar weniger Steuern zahlen müssen«."),
                ("Welche Dokumente mussten Rebekka Volmert und ihr Partner bei der Heiratsanmeldung vorlegen?", "Ausweise und Geburtsurkunden.",
                 "Navesti je treba oba dokumenta."),
                ("Wer muss bei der Heiratsanmeldung das Ehefähigkeitszeugnis vorlegen?", "Der ausländische Partner. / Binationale Ehepaare.",
                 "»Das beantragt der ausländische Partner in seinem Heimatland.«"),
                ("Warum ist es oft schwierig, ein Ehefähigkeitszeugnis zu bekommen?", "Nur circa 30 Länder stellen es aus.", "»Aber nicht in allen Staaten bekommt man es.«"),
                ("Was macht man, wenn man kein Ehefähigkeitszeugnis bekommen kann?", "Man beantragt eine Befreiung.", "»muss der ausländische Partner eine Befreiung beantragen«."),
            ], ("Wie viele Ehepaare lassen sich in Deutschland scheiden?", "Ein Drittel."),
               navodilo="Beantworten Sie kurz die Fragen. Die richtigen Lösungen finden Sie nur im Text."),
            ERG("Ja, ich will!", [
                ("Wenn man heiraten will, muss man sich ___ anmelden.", "beim Standesamt", "»Eine wichtige Station ist die Anmeldung beim Standesamt.«"),
                ("Bei jeder Heiratsanmeldung binationaler Paare spielt sowohl der Wohnort des ausländischen Partners als auch seine ___ eine wichtige Rolle.",
                 "Staatsangehörigkeit / Nationalität / Staatsbürgerschaft", "»der Wohnort des ausländischen Verlobten und seine Staatsangehörigkeit«."),
                ("Bei der Heiratsanmeldung binationaler Paare ist vom Vorteil, wenn der ausländische Partner ___.", "aus der EU kommt / EU-Bürger ist",
                 "»Kommt der ausländische Partner aus der Europäischen Union, ist vieles einfacher.«"),
                ("Die nötigen Dokumente müssen in die ___ übersetzt werden.", "deutsche Sprache",
                 "Prevod naj naredi zapriseženi prevajalec v Nemčiji. »juristische Sprache« ni sprejeto."),
                ("Hochzeitstermine im Frühling und im Sommer sind ___, deshalb muss man sie lange im Voraus reservieren.", "beliebt / gefragt / populär / voll",
                 "»sollte sich früh um einen Termin kümmern«."),
                ("Rebekka Volmert stellt erstaunt fest, dass ihre Hochzeit zwar schön, aber kurz war, doch zugleich war sie auch sehr ___.", "formell",
                 "»Mich hat überrascht, wie formell manches war.«"),
            ], ("Im Jahr 2017 haben in Deutschland ___ Leute geheiratet als Jahre davor.", "viel mehr"),
               navodilo="Ergänzen Sie die Sätze. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LU("Emojis oder Memojis?", [
                ("geworden", "»ist … zu einem Universum geworden« (perfekt od »werden«)."),
                ("gibt", "»Es gibt fast nichts, das …«."),
                ("ist", "»Die Zeit der Emojis ist fast vorbei.«"),
                ("die", "»auf die Abbildung« (tožilnik ženskega spola)."),
                ("mit", "»mit verschiedenen Gesichtsausdrücken«."),
                ("aber", "Protivnost: »Das klingt zunächst einfach, aber …«."),
                ("werden", "Nedoločnik trpnika po naklonskem glagolu: »verschickt werden«."),
                ("hat", "Perfekt: »seitdem Apple … gebracht hat«."),
                ("sich", "Povratni glagol »sich freuen über«."),
                ("ihre / die", "»lachen ihre Eltern aus« (ločljivi »auslachen«)."),
            ], "mit"),
            WB("Viele Kinder wären gern bekannt. Doch ist es wirklich gut, schon als Kind ein Star zu sein?", [
                ("Ruhm", "berühmt", "»berühmt werden« (postati slaven)."),
                ("verdienen", "Verdienst", "»der Verdienst ist … sehr gut« (zaslužek)."),
                ("Jahr", "jährigen", "Pridevnik v dajalniku množine: »den meisten 15-jährigen Menschen«."),
                ("Karriere von Kindern", "Kinderkarriere", "Zloženka: »eine Kinderkarriere«."),
                ("erfolgreich", "Erfolg", "»der ganz große Erfolg bleibt aus«."),
            ], ("jung", "Jugendliche"), navodilo="Lesen Sie den Text und ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
            LMC("Wir Kinder haben Rechte!", [
                (["läutet", "lautet", "lauscht", "lässt"], "B", "»das Motto lautet« (geslo se glasi)."),
                (["daran", "dafür", "darauf", "darin"], "C", "»aufmerksam machen auf« → »darauf aufmerksam machen, dass …«."),
                (["sicheres", "versichertes", "abgesichert", "besichert"], "A", "»ein sicheres Zuhause« (varen dom)."),
                (["eingehalten", "verhalten", "erhalten", "mitgehalten"], "A", "»Rechte einhalten« (spoštovati pravice); trpnik »eingehalten werden«."),
                (["dessen", "denen", "derer", "deren"], "D", "Svojilni oziralni zaimek za množino »Menschen«: »deren Wünsche«."),
                (["während", "wegen", "statt", "trotz"], "C", "Ločljivi glagol »stattfinden«: »findet … statt«."),
                (["um", "am", "im", "auf dem"], "B", "Datum: »am 20. September«."),
                (["stammen", "stehlen", "stellen", "stehen"], "C", "»zur Verfügung stellen« (dati na voljo)."),
                (["welchem", "welcher", "welches", "welchen"], "A", "»aus welchem Land« (dajalnik srednjega spola)."),
                (["damit", "deshalb", "denn", "weil"], "D", "Vzročni odvisnik, glagol na koncu: »weil sie aus … Familien kommen«."),
            ], (["feiern", "freuen", "finden", "fehlen"], "A"),
               navodilo="Lesen Sie den Text und markieren Sie für jede Lücke den Buchstaben (A, B, C oder D) mit der richtigen Lösung. Nur eine Antwort ist richtig."),
        ],
    },
    2: {
        "A": [
            RF("Garfield", [
                ("Sein Erfinder Jim Davis wurde in einem Jahr zum Millionär.", "R", "»innerhalb von 12 Monaten vom Nobody in einen … Millionär verwandelte«."),
                ("Der erste Comic mit Garfield erschien in mehr als 1500 Zeitungen.", "F", "Prvi strip je izšel v »irgendeiner Zeitung«; 1500 časopisov šele leto pozneje."),
                ("Garfield findet sein Spiegelbild super toll.", "R", "»Mein bester Freund ist der Spiegel!«"),
                ("Garfields Eigenschaften entsprechen den typischen Comic-Figuren.", "F", "»Nur der Held war so ganz anders.«"),
                ("Das Thema Fressen erweckt den Poeten in Garfield.", "R", "»Wenn es um das Fressen geht, wird der Kater sogar mal kurz poetisch.«"),
                ("Garfields Leben beginnt in einer Restaurantküche.", "R", "Rodil se je »in der Küche eines italienischen Restaurants«."),
                ("Die 80-er Jahre machten Garfield auch im deutschsprachigen Raum bekannt.", "R", "»Als Garfield Mitte der Achtziger auch auf Deutsch erschien …«"),
            ], ("Die Comic-Figur Garfield provoziert gerne mit seinen Sprüchen.", "R"),
               navodilo="Markieren Sie in der Tabelle, ob folgende Behauptungen richtig (R) oder falsch (F) sind."),
        ],
        "B": [SMS],
    },
    3: [
        PIS("Leserbrief", "Im vorigen Sommer haben Sie beim Verein »Spaßmacher« als Kinderanimateur gearbeitet. Schreiben Sie einen Leserbrief für die Schülerzeitung, "
            "in dem Sie folgende Punkte beachten:\n\nSie sind Vanja Novak.", [
            "warum Sie sich für diese Arbeit entschieden haben,", "wofür Sie zuständig waren,", "was Sie von dieser Arbeit profitiert haben.",
        ], "120–150", [
            "## Zgradba bralskega pisma",
            ("Naslov ali nagovor bralcem (»Liebe Mitschülerinnen und Mitschüler,«).", "Pismo je za šolski časopis, slog je lahko sproščen, a urejen."),
            ("1. iztočnica: zakaj si se odločil za to delo (rad imaš otroke, izkušnje, zaslužek, poklicna želja).", "»Ich habe mich für diese Arbeit entschieden, weil …«"),
            ("2. iztočnica: tvoje naloge (igre, delavnice, izleti, nadzor otrok).", "Preteklik: »Ich war für … zuständig.«"),
            ("3. iztočnica: kaj ti je delo dalo (potrpežljivost, odgovornost, organizacija, prijatelji).", "»Ich habe gelernt, …«"),
            ("Konec: priporočilo sošolcem in ime Vanja Novak.", "120–150 besed."),
        ], 18),
        AUF("Schreiben Sie einen Aufsatz zu einem der beiden Themen. Unterstreichen Sie das gewählte Thema. Drücken Sie Ihre eigene Meinung aus "
            "und führen Sie möglichst viele Beispiele bzw. Argumente an.",
            ["Thema 1: Idole der heutigen Jugendlichen", "Thema 2: Tierversuche sollen verboten werden"], "220–250", [
            "## Načrt",
            ("Uvod: tema in stališče.", "Naslov teme podčrtaj."),
            ("1. tema: kdo so idoli mladih (vplivneži, športniki, glasbeniki, družina), zakaj, pozitiven in negativen vpliv.", "Konkretni primeri."),
            ("2. tema: poskusi na živalih: medicina in varnost zdravil proti trpljenju živali; nadomestne metode; kozmetika.", "Za in proti, lastno stališče."),
            ("Jedro: 2–3 odstavki z argumenti in primeri; povezovalci.", "Zahtevnejše strukture."),
            ("Sklep: stališče z drugimi besedami.", "220–250 besed."),
        ], 19),
    ],
}

VR = {
    1: {
        "A": [
            RF("Unter Zugzwang", [
                ("Der neue Reisetrend hat eine negative Auswirkung auf den schwedischen Luftverkehr.", "R", "Število potnikov na notranjih letih je padlo za osem odstotkov."),
                ("Schweden fördert mit Steuern den Flugverkehr.", "F", "Uvedli so davek na letenje, ki letenje podraži."),
                ("Der Trend beeinflusst die Auswahl der Reiseziele der Schweden.", "R", "Poleti so dopustovali doma, kampi so bili polni."),
                ("Schwedische Firmen lassen sich bei Geschäftsreisen von dem Reisetrend nicht beeinflussen.", "F", "Klarna je zaposlene poslala v Berlin z vlakom in avtobusom, Nordea črta kratke lete."),
                ("Trotz des Wachstums wird Flugverkehr nie so sehr die Luft verschmutzen wie Energieproduktion.", "F",
                 "Po oceni OZN bi letalski promet lahko »die Energieerzeugung als größter CO2-Verursacher überholen«."),
                ("Auch in Deutschland lässt die Flugscham Passagierzahlen sinken.", "F", "Nemška letališča poročajo o rekordih."),
            ], ("Die Flugscham ist sehr verbreitet unter den Schweden.", "R"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            FR("Thonet in Zahlen", [
                ("Was fertigten Michael Thonet und seine Söhne in Wien an?", "Die Innenausstattung des Palais Liechtenstein.",
                 "»an der Innenausstattung des Palais Liechtenstein beteiligt«."),
                ("Auf welcher Produktionsmethode beruhte der Erfolg von Thonets Firma?", "Auf dem Biegen von massivem Buchenholz.",
                 "»eine Methode, um massives Buchenholz zu biegen«."),
                ("Warum konnten Thonet-Stühle in Serien produziert werden?", "Wegen der einfachen Zusammensetzung.", "Šest delov, dve matici in deset vijakov."),
                ("Wie waren die Thonet-Stühle beim Transport nach Übersee?", "In Einzelteile zerlegt.", "36 razstavljenih stolov je šlo v zaboj z enim kubičnim metrom."),
                ("Was zeichnete den Thonet-Katalog aus dem Jahr 1911 aus?", "Die Rekordzahl von 1400 Modellen.", "»der bislang umfassendste Thonet-Katalog«."),
                ("Wann erreichte man in der Produktion der Thonet-Stühle 50 Millionen Exemplare?", "1930.", "»1930: Die Zahl … überstieg bereits die 50 Millionen Stückgrenze.«"),
            ], ("Wie lange gibt es schon die Firma Thonet?", "200 Jahre."),
               navodilo="Beantworten Sie kurz die Fragen. Die richtigen Lösungen finden Sie nur im Text."),
            ERG("Thonet in Zahlen", [
                ("Ende des 19. Jahrhunderts machte die Firma Thonet in vielen großen Städten ___ auf.", "Verkaufsniederlassungen",
                 "»wurden Verkaufsniederlassungen eröffnet«; tovarne niso pravilen odgovor."),
                ("Der Architekt Otto Wagner bestellte bei Thonet Stühle für die ___.", "Wiener Postsparkasse", "»für die Inneneinrichtung der Wiener Postsparkasse«."),
                ("Kriterien für Thonet-Stühle sind Einfachheit, Praktikabilität und ___.", "Formschönheit", "»einfach, praktisch, aber stets formschön«: potreben je samostalnik."),
                ("In der Möbelgestaltung beginnt man 1925 mit dem ___ zu experimentieren.", "Stahl / Stahlrohr", "Breuer je eksperimentiral »mit Stahlrohrprototypen«."),
                ("In Steiermark gibt es heute keine ___ mehr.", "Thonet-Produktionsstätte", "2006 so v Friedbergu zaprli zadnji avstrijski obrat."),
                ("Der Modell Nummer 14 bekommt zum Jahrestag der Firma ein neues ___.", "Farbkonzept", "»mit einem neuen Farbkonzept beschenkt«."),
            ], ("Der erfolgreichste Stuhl von Thonet war ___.", "Kaffeehausstuhl Nr. 14"), navodilo="Ergänzen Sie die Sätze. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LU("Wie Oslo die Autos aus der Stadt vertreibt", [
                ("erhöht", "Trpnik: »wurden … um 50 Prozent erhöht«."),
                ("an", "»an Werktagen« (ob delavnikih)."),
                ("zu", "»zu autofreien Zonen erklären«."),
                ("dürfen / kommen / fahren", "»dürfen Autos jetzt zwar noch in die Stadt«."),
                ("öfter / häufiger / lieber / mehr", "Primerjava z »als«: »fahren … öfter per Bus oder Bahn als mit dem Auto«."),
                ("um", "»stiegen … um mehr als sechs Prozent«."),
                ("bei", "»liegt bei rund drei Millionen Fahrten«."),
                ("geworden", "Perfekt od »werden«: »ist … nicht unattraktiver geworden«."),
                ("zum", "»im Vergleich zum vergangenen Jahr«."),
                ("die", "Oziralni zaimek v imenovalniku množine: »die Fähren, die Pendler … transportieren«."),
            ], "für"),
            UM("Hannah Arendt", [
                ("Ihre Texte werden noch heute an vielen Unis gelesen.", "___", "Ihre Texte liest man noch heute an vielen Unis.", "Trpnik spremeniš v tvornik z »man«."),
                ("interessierte sich für", "… sie ___ Philosophie, Geschichte und Politik.", "hatte Interesse an", "Glagol »sich interessieren für« = »Interesse haben an« + dajalnik."),
                ("Während ihres Studiums in Marburg, Freiburg und Heidelberg", "___ war sie mit den bekannten Philosophen der Zeit befreundet.",
                 "Während sie in Marburg, Freiburg und Heidelberg studierte, / Als sie in Marburg, Freiburg und Heidelberg studierte,",
                 "Predložno zvezo z rodilnikom razvežeš v časovni odvisnik."),
                ("Nachdem der Krieg beendet worden war,", "___ reiste Hannah Arendt wieder nach Europa.", "Nach dem Ende des Krieges / Nach dem Kriegsende",
                 "Odvisnik skrčiš v predložno zvezo »nach« + dajalnik."),
                ("Verantwortung … trug", "… der während der Nazi-Zeit ___ für die Ermordung von Millionen Menschen ___.", "verantwortlich … war",
                 "»Verantwortung tragen für« = »verantwortlich sein für«."),
            ], ("Obwohl zu ihrer Zeit Politik und Philosophie vor allem Männersache waren,",
                "Zu ihrer Zeit waren Politik und Philosophie vor allem Männersache, trotzdem war sie …"),
               navodilo="Lesen Sie den Text und formen Sie die unterstrichenen Satzteile um."),
            WB("Hühnerisierung – eine Anti-Handy-Kampagne", [
                ("eine große Stadt", "Großstadt", "»In der Großstadt Bandung«."),
                ("Indonesien", "indonesische", "Pridevnik: »die indonesische Zeitung Kompas«."),
                ("übergeben", "Übergabe", "»bei der Übergabe« (ob predaji)."),
                ("weiterführen", "weiterführenden", "»an den weiterführenden Schulen« (srednje šole)."),
                ("Futter", "füttern", "Nedoločnik po »sollen«: »die Küken morgens füttern«."),
            ], ("kurz", "kürzlich"), navodilo="Lesen Sie den Text und ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
        ],
    },
    2: {
        "A": [
            FR("Garfield", [
                ("Wie lange brauchte Jim Davis um Millionär zu werden?", "Ein Jahr. / 12 Monate.", "»innerhalb von 12 Monaten«."),
                ("In welchem Jahr erschien die erste Garfield Geschichte?", "1978.", "»am 19. Juni 1978«."),
                ("Wie ist Garfield im Vergleich zu anderen Comic-Figuren?", "Anders. / Zynisch. / Selbstverliebt.", "»Nur der Held war so ganz anders.« … »ein Vollblut-Zyniker«."),
                ("Welche drei Sachen braucht Garfield zum Leben?", "Luft, Wasser, Lasagne.", "Za točko morajo biti zapisane vse tri besede."),
                ("Womit wird der Schnee an Garfields Geburtsnacht verglichen?", "Mit geriebenem Parmesankäse.", "»als der Schnee wie liebevoll geriebener Parmesankäse vom Himmel fiel«."),
                ("Wann müssen seine Bedürfnisse befriedigt werden?", "Jetzt gleich. / Sofort.", "»Bedürfnisse müssen bei Garfield immer JETZT GLEICH befriedigt werden.«"),
                ("Wann wurde Garfield in Deutschland populär?", "In den 80er Jahren.", "»Mitte der Achtziger«."),
            ], ("Wie wirkt Garfield allgemein?", "Unsympathisch."), navodilo="Antworten Sie kurz."),
        ],
        "B": [SMS],
    },
    3: [
        PIS("Leserbrief", "Im vorigen Sommer haben Sie beim Verein »Spaßmacher« als Kinderanimateur gearbeitet. Schreiben Sie einen Leserbrief für die Schülerzeitung, "
            "in dem Sie folgende Punkte beachten:\n\nSie sind Vanja Novak.", [
            "Ihre Entscheidung für diese Arbeit,", "Ihre Aufgaben und Verpflichtungen,", "Schwierigkeiten, mit denen Sie konfrontiert waren, und Ihre Lösungen dafür,",
            "Kompetenzen, die Sie dabei erworben haben.",
        ], "150–180", [
            "## Zgradba bralskega pisma",
            ("Nagovor bralcem šolskega časopisa.", "Urejen, a oseben slog."),
            ("1. iztočnica: odločitev za delo.", "Razlogi."),
            ("2. iztočnica: naloge in obveznosti.", "»Zu meinen Aufgaben gehörte …«"),
            ("3. iztočnica: težave (domotožje otrok, prepiri, slabo vreme) in kako si jih rešil.", "Preteklik, konkretni primeri."),
            ("4. iztočnica: pridobljene kompetence (komunikacija, timsko delo, odgovornost, improvizacija).", "»Dabei habe ich gelernt, …«"),
            ("Konec in ime Vanja Novak.", "150–180 besed."),
        ], 18),
        AUF("Schreiben Sie einen Aufsatz zu einem der beiden Themen. Unterstreichen Sie das gewählte Thema.", [
            "Thema 1: Das Motiv des Wegschauens im Roman", "Thema 2: „Ich meine, groß zu werden bedeutet einen Verlust.“ (S. 23)",
        ], "250–300", [
            "## Načrt",
            ("Uvod: avtorica, delo, izbrana tema in teza.", "Brez obnove celotne zgodbe."),
            ("1. tema: odvračanje pogleda: Hiro in Tetsu se sprva ne gledata, družba ne vidi izgubljenih ljudi, liki se izogibajo resnici o sebi.",
             "Pokaži, kako se pogled postopoma odpre."),
            ("2. tema: odraščanje kot izguba (brezskrbnosti, svobode, prijateljstev) in pritisk odraslega sveta v Hirovi in Tetsujevi zgodbi.", "Citat postavi v sobesedilo."),
            ("Jedro: 2–3 odstavki z dokazi iz romana.", "Zahtevnejše strukture."),
            ("Sklep: lastno vrednotenje.", "250–300 besed."),
        ], 21, delo="Milena Michiko Flašar: „Ich nannte ihn Krawatte“"),
    ],
}
