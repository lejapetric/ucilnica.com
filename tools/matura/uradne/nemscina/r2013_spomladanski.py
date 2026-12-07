# Nemščina, spomladanski rok 2013 (M131-251-1-1/2/3 osnovna, M131-252-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M131-251-1-4; razlage so naše. Pola 2 ima ta rok dve nalogi po 10 točk.
LETO, ROK = 2013, "spomladanski"
DATUM = "ponedeljek, 10. junij 2013"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m131-251-1-1/2013100914390118/?m=1381322341", 2: "https://www.ric.si/mma/m131-251-1-2/2013100914390284/?m=1381322342", 3: "https://www.ric.si/mma/m131-251-1-3/2013100914390333/?m=1381322343"},
    "VR": {1: "https://www.ric.si/mma/m131-252-1-1/2013100914390509/?m=1381322345", 2: "https://www.ric.si/mma/m131-252-1-2/2013100914390658/?m=1381322346", 3: "https://www.ric.si/mma/m131-252-1-3/2013100914390767/?m=1381322347"},
    "ocenjevanje": "https://www.ric.si/mma/m131-251-1-4/2013100914390472/?m=1381322344",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2013100914545563",
}
TOCKE = {("OR", 1): 43, ("OR", 2): 20, ("OR", 3): 30, ("VR", 1): 43, ("VR", 2): 20, ("VR", 3): 30}

VIRI = {
    "Langeweile": ("Nach: www.brigitte.de, 2011", "Sedem kratkih odstavkov o dolgčasu: zakaj je zanimiv, kje se dolgočasimo in kako vpliva na zdravje."),
    "Wohnen im Studium": ("Nach: www.study-in.de, 2011", "Kako in za koliko stanujejo nemški študenti: doma, sami, v sobi, v WG ali v domu."),
    "Ab in die Ferien!": ("Nach: Deutsch Perfekt, 4/2011", "Brazilski dijak o poletnem tečaju nemščine. Besedilo z vrzelmi."),
    "Wohnen für Hilfe": ("Nach: Deutsch Perfekt, 5/2011", "Študenti stanujejo pri starejših in jim pomagajo. Vrzeli dopolniš z besedami iz okvirja."),
    "Toiletten ohne Türen": ("Nach: www.sowieso.de, 2011", "Novica o ukradenih vratih stranišč na počivališčih. Besede v oklepajih so ob vrzelih."),
    "Mit einem Stipendium das Studium finanzieren": ("Nach: www.study-in.de, 2011", "Štipendije za tuje študente, šolnine in semestrski prispevki v Nemčiji."),
    "„Islands Sprache lebt von einer frappierend schlichten Schönheit”": ("Nach: www.goethe.de, 2011", "Intervju s pisateljem in prevajalcem Kristofom Magnussonom o islandski literaturi."),
    "Verschwendung": ("Nach: www.brigitte.de, 2011", "Zakaj zavržemo toliko hrane. Besede v oklepajih so ob vrzelih."),
    "Die Gebrüder Grimm": ("Nach: www.helles-koepfchen.de, 2011", "Kratko besedilo o bratih Grimm kot zbiralcih pravljic. Besedilo z vrzelmi."),
    "Die Bedeutung der Familie für Jugendliche": ("Nach: www.shell.de, 2011", "Izsledki raziskave o pomenu družine za mlade. Podčrtane dele preoblikuješ."),
    "Der Deutsche Schäferhund": ("Nach: Deutsch Perfekt, 11/2011", "Prispevek o nemškem ovčarju in njegovi zgodovini."),
    "Georg Friedrich Prinz von Preußen": ("Nach: www.kakadu.de, 2011", "Otroški novinarji se pogovarjajo s pruskim princem o nagovorih, kronah in otroštvu na gradu."),
}

HUND = RF("Der Deutsche Schäferhund", [
    ("In Deutschland gibt es fast 5 Millionen Hunde.", "F", "Psov je okoli 5,5 milijona."),
    ("Auf dem ersten Platz der Beliebtheit steht immer wieder der Deutsche Schäferhund.", "R", "»Immer wieder wird der Schäferhund auf Platz eins … gewählt.«"),
    ("Der Schäferhund ist ein fauler Hund.", "F", "Je »loyal, hilfsbereit und fleißig«."),
    ("Der Schäferhund ist ein wichtiger Teil der deutschen Geschichte.", "R", "»Das Tier ist auch ein Spiegel der deutschen Geschichte.«"),
    ("Schäferhunde wurden für Propagandazwecke der Nazis eingesetzt.", "R", "»Er war Teil ihrer Propaganda.«"),
    ("Nach dem zweiten Weltkrieg wurde der Schäferhund sowohl im Osten als auch im Westen gezüchtet.", "R", "Obstajala sta vzhodnonemški in zahodnonemški ovčar."),
    ("Die ost- und westdeutschen Schäferhunde unterschieden sich in der Fellfarbe.", "R", "Na vzhodu črna, na zahodu tradicionalna rjava dlaka."),
    ("Nach Ende der DDR wurde wegen der Qualität der Hunde sogar gestritten.", "R", "Prepirali so se, kdo vzreja boljše pse."),
    ("Als Fernsehstar ist der Schäferhund nur in Europa bekannt.", "F", "Komisar Rex v več kot 150 državah, pa tudi hollywoodski filmi."),
    ("Die Weltunion registrierte in 73 Ländern 82 Schäferhund Vereine.", "R", "»In 73 Ländern hat die Union 82 Schäferhund Vereine registriert.«"),
], ("Hunde sind bei den Deutschen sehr beliebt.", "R"), navodilo="Markieren Sie in der Tabelle, ob folgende Behauptungen richtig (R) oder falsch (F) sind.")

OR = {
    1: {
        "A": [
            ZU("Langeweile", {
                "A": "Warum sich auch große Denker manchmal langweilen?", "B": "Wo langweilen wir uns am meisten?", "C": "Was machen wir, wenn wir uns langweilen?",
                "D": "Sich wortwörtlich zu Tode langweilen", "E": "Langeweile – gesundheitsschädlich wie Stress?", "F": "Langeweile ist nicht zu vertreiben",
                "G": "Durch Langeweile vergeht die Zeit langsamer", "H": "Einfluss der Langeweile auf unsere Kommunikation", "I": "Warum ist Langeweile hochinteressant?",
            }, [
                ("Textteil 1 (Weil diese Gefühlslage … als äußerst vielschichtig gilt …)", "I", "Dolgčas je za raziskovalce zanimiv, ker je tako večplasten."),
                ("Textteil 2 (Eindeutig in der Schule.)", "B", "Odgovor na vprašanje »kje«."),
                ("Textteil 3 (Unser Gehirn verfügt über keine innere Uhr.)", "G", "»Ereignisarme Phasen verstreichen … viel langsamer.«"),
                ("Textteil 4 (Burn-Out … Bore out)", "E", "Dolgčas je enako škodljiv kot stres."),
                ("Textteil 5 (Aktive sind ebenso häufig gelangweilt wie Stubenhocker.)", "F", "Tudi aktivni otroci se dolgočasijo; dolgčasa ne preženeš z dejavnostmi."),
                ("Textteil 6 (… fast 40 Prozent mehr Todesfälle)", "D", "Dobesedno »do smrti dolgočasiti«. C in H ostaneta odveč."),
            ], ("Textteil 0 (Heidegger, Pascal, Kierkegaard …)", "A"),
               navodilo="Lesen Sie zuerst die Textteile von 0 bis 6. Lesen Sie dann die Überschriften (A bis I) und entscheiden Sie, welche Überschrift am besten zu welchem "
                        "Textteil passt. Sie dürfen jede Überschrift und jeden Textteil nur einmal verwenden. Zwei Überschriften sind zu viel."),
            RF("Wohnen im Studium", [
                ("Nur wenige Studierende in Deutschland sind an ein Wohngeld berechtigt.", "R", "»Anspruch auf Wohngeld haben Studierende leider nur in Ausnahmefällen.«"),
                ("Die großen Universitätsstädte bieten die günstigsten Wohnbedingungen.", "F", "V velikih zahodnonemških mestih je najdražje."),
                ("Wer die Freiheit liebt, mietet sich alleine eine Wohnung.", "R", "»Der Vorteil: Man ist unabhängig.«"),
                ("Weniger als ein Drittel der Studierenden wohnt in einem gemieteten Zimmer.", "R", "Sobo izbere 28 odstotkov študentov."),
                ("In Studentenheimen gibt es entweder Einzelzimmer oder Wohngemeinschaften.", "F", "Ponudba je širša: tudi apartmaji."),
                ("In einem Wohnheim kann man die Räume nicht selbst möblieren.", "F", "Sobe so »oft (teil-)möbliert«, so pa tudi neopremljene."),
            ], ("Das Wohnen im „Hotel Mama“ ist noch immer am billigsten.", "R"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            FR("Wohnen im Studium", [
                ("Wofür gibt man als auswärtiger Student das meiste Geld aus?", "Für die Miete.", "»Das ist der dickste Batzen bei den monatlichen Ausgaben.«"),
                ("Was muss man außer Miete in einer Mietswohnung noch bezahlen?", "Die Nebenkosten.", "»für Miete und Nebenkosten«."),
                ("Welche Städte sind am billigsten zum Wohnen?", "Chemnitz, Erfurt und Ilmenau.", "Manj kot 190 evrov na mesec."),
                ("Warum ist eine WG günstig?", "Die Kosten kann man sich teilen. / Man kann Telefon oder Internet gemeinsam nutzen.", "»… gemeinsam nutzen und so Geld sparen«."),
                ("Welcher ist ein großer Vorteil von Studentenheimen?", "Sie sind oft nah am Campus.", "»Sehr positiv: Die Häuser sind oft nah am Campus.«"),
                ("Von wem werden die Studentenwohnheime betrieben?", "Von den Studentenwerken.", "»die die örtlichen Studentenwerke betreiben«."),
            ], ("Wann wird das Studentenleben teurer?", "Wenn man nicht mehr bei den Eltern wohnt."),
               navodilo="Beantworten Sie kurz die folgenden Fragen. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LU("Ab in die Ferien!", [
                ("das", "»dann ist das Schuljahr vorbei«."),
                ("in", "»in den Sommerferien«."),
                ("um", "Namen: »um … sein Deutsch zu verbessern«."),
                ("verbessern", "»sein Deutsch verbessern«."),
                ("Sprachen / Fremdsprachen", "»Ich lerne gern Sprachen, und Deutsch ist eine besonders schöne.«"),
                ("es", "»ist es nicht so einfach, …«."),
                ("deshalb / deswegen / darum", "Posledica, nato obrnjen besedni red: »deshalb habe ich …«."),
                ("wurde", "Trpnik: »Im Unterricht wurde Deutsch gesprochen.«"),
                ("keine", "»keine Angst mehr«."),
                ("sondern", "»nicht …, sondern …«."),
            ], "Wenige", navodilo="Ergänzen Sie sinngemäß."),
            LU("Wohnen für Hilfe", [
                ("denn", "Vzrok z glavnim stavkom: »Denn die Mieten … sind sehr hoch.«"),
                ("hoch", "»sehr hoch«."),
                ("trotzdem", "»um trotzdem günstiger zu wohnen«."),
                ("möchte", "»Das Projekt möchte diesen Service anbieten.«"),
                ("Haushalt", "»im Haushalt helfen«."),
                ("Bewerber", "»Bewerber müssen mindestens 18 Jahre alt sein.«"),
                ("dass", "»Wichtig ist, dass …«."),
                ("Orten", "»An manchen Orten« (dajalnik množine)."),
                ("besondere", "»eine besondere Erfahrung«."),
                ("älteren", "»einer älteren Dame« (dajalnik)."),
            ], "Studieren", navodilo="Setzen Sie die entsprechenden Wörter aus dem Kasten in den unteren Text ein. Sie können jedes angegebene Wort nur einmal verwenden. "
                                     "Nicht alle Wörter passen in den Text. (Kasten: Haushalt, möchte, dass, denn, besondere, trotzdem, wolltet, älteren, deshalb, Bewerber, "
                                     "sonderlich, Orten, hoch, älter, Studieren)"),
            WB("Toiletten ohne Türen", [
                ("umgeben", "Umgebung", "»in der Umgebung«."),
                ("stehlen", "gestohlen", "Trpnik: »Sie wurden gestohlen.«"),
                ("teuer", "teurer", "Primernik: »immer teurer«."),
                ("Verkäufer", "verkauft", "»Wer alten Stahl verkauft, …«."),
                ("Anzug für Arbeit", "Arbeitsanzüge", "Zloženka v množini."),
            ], ("sich wundern", "Wunder"), navodilo="Ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
        ],
    },
    2: {
        "A": [HUND],
        "B": [
            ERG("Georg Friedrich Prinz von Preußen", [
                ("Er ist der Urur-Enkel des letzten deutschen ___.", "Kaisers", "»Sein Urur-Opa war der letzte deutsche Kaiser.« Rodilnik: »des Kaisers«."),
                ("Er hat am Samstag in Potsdam vor vielen Menschen ___.", "geheiratet", "»seine Prinzessin geheiratet«."),
                ("Die Burg Hohenzollern ist in ___.", "Süddeutschland", "»auf seiner Burg Hohenzollern in Süddeutschland«."),
                ("Die Anrede Durchlaucht klingt heute sehr ___.", "altmodisch", "»die klingt heute sehr altmodisch«."),
                ("In seiner ___ nennt man ihn einfach Georg.", "Firma", "»In meiner Firma duzen sich alle.«"),
                ("Seine Familie besitzt ___ Kronen.", "3 / drei", "»es gibt sogar drei Kronen«."),
                ("Bei Krönungszeremonien trägt man die Krone ___ Zeit auf dem Kopf.", "nicht für lange", "»sicher nicht für lange Zeit«."),
                ("Im Alltag benutzen sie keine ___ Teller.", "goldenen", "Zlati krožniki so le za posebne priložnosti."),
                ("Als Kind ist er mit seinen Cousins oft quer durch die ganze ___ gelaufen.", "Burg", "»quer durch die ganze Burg gelaufen«."),
                ("Ganz toll fand er die zwei oder drei ___.", "(Geheim)Verstecke", "»zwei drei Geheimverstecke, die wir … ganz toll fanden«."),
            ], ("Georg Friedrich ist der ___ von Preußen.", "Prinz"), navodilo="Ergänzen Sie sinngemäß."),
        ],
    },
    3: [
        PIS("E-Mail", "Letzten Sommer haben Sie einen Sprachkurs in Heidelberg gemacht. Dort haben Sie Carlos Martinez aus Spanien kennen gelernt. Schreiben Sie ihm "
            "eine E-Mail (carlos.martinez@gmail.com) und berücksichtigen Sie folgende Inhaltspunkte:\n\nIhr Name: Peter/Petra Novak. Vergessen Sie bitte nicht Anrede und Gruß.", [
            "kommentieren Sie den Sprachkurs,", "schreiben Sie darüber, was Sie jetzt machen,", "laden Sie ihn nach Slowenien ein.",
        ], "100–120", [
            "## Zgradba e-pisma",
            ("Polje BETREFF (npr. »Grüße aus Slowenien«), nagovor »Lieber Carlos,«.", "Neformalni slog, tikanje."),
            ("1. iztočnica: mnenje o tečaju (učitelji, sošolci, napredek).", "Perfekt ali Präteritum."),
            ("2. iztočnica: kaj počneš zdaj (šola, matura, hobiji).", "Sedanjik."),
            ("3. iztočnica: povabilo v Slovenijo (kdaj, kaj bosta počela).", "»Hast du Lust, …?«"),
            ("Pozdrav »Viele Grüße« in ime.", "100–120 besed."),
        ], 12),
        AUF("Schreiben Sie einen Aufsatz zu einem der beiden Themen. Unterstreichen Sie das gewählte Thema. Drücken Sie Ihre eigene Meinung aus "
            "und führen Sie möglichst viele Beispiele bzw. Argumente an.", ["Thema 1: Ein Traum ist wahr geworden", "Thema 2: Warum die Städte immer größer werden"], "220–250", [
            "## Načrt",
            ("Uvod: tema in stališče.", "Naslov teme podčrtaj."),
            ("1. tema: sanje, ki so se uresničile (lastna izkušnja ali znan primer); kaj je bilo potrebno in kaj si se naučil.", "Pripovedni deli v pretekliku."),
            ("2. tema: razlogi za rast mest (delo, šole, kultura) ter posledice (promet, onesnaženje, prazno podeželje).", "Primeri."),
            ("Jedro: 2–3 odstavki z argumenti in primeri; povezovalci.", "Zahtevnejše strukture."),
            ("Sklep: stališče z drugimi besedami.", "220–250 besed."),
        ], 18),
    ],
}

VR = {
    1: {
        "A": [
            RF("Mit einem Stipendium das Studium finanzieren", [
                ("Die Studenten aus dem Ausland können beim DAAD ein Stipendium bekommen.", "R", "Podatkovna zbirka DAAD je namenjena tujim študentom; DAAD tudi sam podeljuje štipendije."),
                ("Die gesamte Summe der Vollförderung bekommen die Stipendiaten am Anfang des Studiums.", "F", "Znesek se izplačuje mesečno."),
                ("Bei einer ideellen Förderung sollten die Studierenden auch zusammen arbeiten.", "R", "Delavnice, srečanja in znanstvena izmenjava med štipendisti."),
                ("Studiengebühren bezahlt man nur in einigen Bundesländern.", "R", "Le v petih zveznih deželah; drugje le semestrski prispevek."),
                ("Wer die Regelstudienzeit für drei bis vier Semester verlängert, muss zusätzlich bezahlen.", "R", "Nekatere visoke šole zaračunajo okoli 500 evrov na semester."),
                ("Studiengebühren ermöglichen den Studierenden gratis die Bahn oder den Bus zu benutzen.", "F", "Semestrsko vozovnico financira semestrski prispevek, ne šolnina."),
            ], ("In Deutschland werden Stipendien an alle Studierenden vergeben.", "F"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            FR("„Islands Sprache lebt von einer frappierend schlichten Schönheit”", [
                ("Was war für Isländer schon immer wichtig?", "Geschichten erzählen. / Literatur.", "»das Geschichtenerzählen seit jeher der wichtigste Mechanismus«."),
                ("Warum gab es in Island früher nicht so viele Universitätsstädte?", "Weil das Land dünn besiedelt war.", "»Das Land war so dünn besiedelt …«."),
                ("Woher stammen die meisten isländischen Wörter?", "Aus germanischen Wurzeln.", "»aus germanischen Wurzeln heraus«."),
                ("Was möchte Magnusson als Übersetzer bei der Sprache zeigen?", "Die Schönheit der Sprache.", "»Diese Schönheit möchte ich als Übersetzer abbilden.«"),
                ("Worauf muss Magnusson achten, wenn er beim Übersetzen eines Wortspiels Schwierigkeiten hat?", "Auf den ganzen Text.", "»muss ich immer zugleich den ganzen Text im Blick haben«."),
                ("Aus welchem Grund übersetzt Magnusson?", "Um sich weiter zu bilden.", "»eine ideale Form der Weiterbildung«."),
            ], ("Was ist Kristof Magnusson von Beruf?", "Autor und Übersetzer."), navodilo="Beantworten Sie kurz die folgenden Fragen. Die richtigen Lösungen finden Sie nur im Text."),
            ERG("„Islands Sprache lebt von einer frappierend schlichten Schönheit”", [
                ("Durch Geschichtenerzählen bekamen die Isländer die Antworten auf die Fragen über ihre ___.", "Identität", "»Wer sind wir eigentlich?«; prim. »kulturelle Identität«."),
                ("Neue isländische Wörter werden größtenteils als ___ gebildet.", "Komposita / Zusammensetzungen", "»neue Phänomene mit Hilfe von Komposita abzubilden«."),
                ("Um die Schönheit der Sprache zu betonen, sucht der Übersetzer den entsprechenden ___.", "Ausdruck", "»durch den passenden Ausdruck zur Geltung kommt«."),
                ("Beim Übersetzen hat er weniger ___ als beim Schreiben eigener Texte.", "Angst", "»mit weniger Angst behaftet«."),
                ("Die ___ kann isländische Literatur bekannter machen.", "Buchmesse", "Upa na frankfurtski knjižni sejem."),
                ("Wenn man die isländische Literatur liest, kann man dabei viel Neues ___.", "entdecken", "»eine Menge zu entdecken«."),
            ], ("Kristof Magnusson lernte schon ___ zwei Sprachen.", "als Kind"), navodilo="Ergänzen Sie sinngemäß."),
        ],
        "B": [
            WB("Verschwendung", [
                ("Riese", "riesige", "Pridevnik: »das riesige Sortiment«."),
                ("Verpackung", "verpackten", "Deležnik v rodilniku množine: »aller verpackten Nahrungsmittel«."),
                ("ergeben", "Ergebnis", "»so das Ergebnis einer anderen Studie«."),
                ("Abschreckung", "abgeschreckt", "Trpnik: »abgeschreckt werden könnten«."),
                ("genießen", "genießbar", "»noch genießbar« (še užiten)."),
                ("schmecken", "Geschmack", "»nach Geruch, Aussehen und Geschmack«."),
                ("ohne Gedanken", "gedankenlose", "»Das gedankenlose Wegwerfen«."),
                ("verschwenden", "Verschwendung", "»eine gigantische Verschwendung«."),
                ("schließen", "schließlich", "Prislov: »schließlich« (navsezadnje)."),
                ("Ernte", "geerntet", "Pretekli deležnik v nizu: »angebaut, gedüngt, bewässert, geerntet«."),
            ], ("Vielfalt", "vielfältig"), navodilo="Ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
            LU("Die Gebrüder Grimm", [
                ("denn", "Vzrok: pravljičnih knjig še ni bilo."),
                ("die", "Oziralni zaimek za »Geschichten und Mythen«."),
                ("sich", "»sich die Mühe machen« (potruditi se)."),
                ("geraten / gerieten", "»in Vergessenheit geraten« (pasti v pozabo)."),
                ("als", "»als Märchensammler bekannt«."),
            ], "wurden", navodilo="Lesen Sie den folgenden Text und ergänzen Sie sinngemäß."),
            UM("Die Bedeutung der Familie für Jugendliche", [
                ("damit man wirklich glücklich leben kann", "…, dass man eine Familie braucht, ___.", "um wirklich glücklich leben zu können",
                 "»damit« pri istem (splošnem) osebku skrčiš v »um … zu«."),
                ("gestiegener Anforderungen in der Schule", "Die Herkunftsfamilie bietet gerade in Zeiten, ___, Rückhalt …",
                 "in denen die Anforderungen in der Schule gestiegen sind", "Deležniški prilastek razvežeš v oziralni odvisnik."),
                ("wie die Eltern sie erzogen haben", "…, wie ___.", "sie von den Eltern erzogen worden sind / sie von den Eltern erzogen wurden", "Tvornik spremeniš v trpnik."),
                ("wegen niedrigeren Kosten", "… wohnen noch bei ihren Eltern – insbesondere, ___.", "weil die Kosten niedriger sind / weil es weniger kostet",
                 "Predložno zvezo »wegen« razvežeš v vzročni odvisnik."),
                ("nach eigenen Kindern", "Der Wunsch, ___, hat wieder zugenommen.", "eigene Kinder zu haben", "Predložni prilastek razvežeš v nedoločnik z »zu«."),
            ], ("Kein überraschendes Ergebnis.", "Ein Ergebnis, das nicht überrascht."), navodilo="Formen Sie die unterstrichenen Satzteile um."),
        ],
    },
    2: {
        "A": [HUND],
        "B": [
            FR("Georg Friedrich Prinz von Preußen", [
                ("Wer war sein Urur-Großvater?", "Der letzte deutsche Kaiser.", "»Sein Urur-Opa war der letzte deutsche Kaiser.«"),
                ("Was geschah am Samstag in Potsdam?", "Er heiratete.", "Poročil se je s princeso."),
                ("Wo genau liegt die Burg Hohenzollern?", "In Süddeutschland.", "»Burg Hohenzollern in Süddeutschland«."),
                ("Wie klingt heute die Anrede Durchlaucht?", "(Sehr) altmodisch.", "»die klingt heute sehr altmodisch«."),
                ("Wo, außer zu Hause, wird er noch geduzt?", "In seiner Firma.", "»In meiner Firma duzen sich alle.«"),
                ("Wie viele Kronen besitzt seine Familie?", "3 / drei", "»es gibt sogar drei Kronen«."),
                ("Wie lange wird bei Krönungszeremonien die Krone getragen?", "Nicht für lange Zeit.", "Le na kratko so jo položili na glavo."),
                ("Was wird beim Essen nur in besonderen Situationen benutzt?", "Die goldenen Teller.", "Morda enkrat na leto."),
                ("Mit wem hat er als Kind oft gespielt?", "Mit seinen Cousins und Freunden.", "»mit meinen Cousins und Freunden«."),
                ("Was fand er beim Spielen besonders toll?", "Die (2 oder 3) Geheimverstecke.", "»zwei drei Geheimverstecke«."),
            ], ("Welchen Titel hat Georg Friedrich?", "Prinz von Preußen"), navodilo="Antworten Sie kurz."),
        ],
    },
    3: [
        PIS("Leserbrief", "Vor zwei Wochen haben Sie einen Sprachkurs in Heidelberg absolviert. Schreiben Sie einen Leserbrief an das lokale Studentenblatt "
            "„Heidelberger StudentenSzene“ und berücksichtigen Sie folgende Inhaltspunkte:\n\nIhr Name: Peter/Petra Novak. Vergessen Sie bitte nicht Anrede und Gruß.", [
            "kommentieren Sie den Sprachkurs,", "schreiben Sie über das Sprachenlernen im Allgemeinen,", "äußern Sie Ihre Einstellung zum Deutschlernen.",
        ], "150–180", [
            "## Zgradba pisma bralca",
            ("Nagovor »Sehr geehrte Redaktion,« in povod za pismo.", "Polformalni slog, vikanje."),
            ("1. iztočnica: ocena tečaja (dobro in slabo).", "Utemelji s primeri."),
            ("2. iztočnica: učenje jezikov nasploh (zakaj, kako najbolje).", "»Meiner Meinung nach …«"),
            ("3. iztočnica: tvoj odnos do nemščine.", "Osebni razlogi in načrti."),
            ("Pozdrav »Mit freundlichen Grüßen« in ime.", "150–180 besed."),
        ], 12),
        AUF("Schreiben Sie einen Aufsatz zum folgenden Thema.", ["Im Roman werden zwei unterschiedliche Lebensmodelle dargestellt. Vergleichen und beurteilen Sie sie."],
            "250–300", [
            "## Načrt",
            ("Uvod: avtorica, delo (Birgit Vanderbeke, „Geld oder Leben“) in teza.", "To leto je bila tema ena sama."),
            ("Jedro: predstavi oba življenjska modela in kdo ju uteleša.", "Navezuj se na konkretne osebe in prizore."),
            ("Primerjava in presoja: prednosti in cena vsakega modela.", "Dokazi iz besedila."),
            ("Sklep: lastno vrednotenje.", "250–300 besed."),
        ], 18, delo="Birgit Vanderbeke: „Geld oder Leben“"),
    ],
}
