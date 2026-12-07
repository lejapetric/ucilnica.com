# Nemščina, spomladanski rok 2015 (M151-251-1-1/2/3 osnovna, M151-252-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M151-251-1-4; razlage so naše. Pola 2 ima ta rok dve nalogi po 10 točk.
LETO, ROK = 2015, "spomladanski"
DATUM = "ponedeljek, 8. junij 2015"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m151-251-1-1/2015101412555014/?m=1444820150", 2: "https://www.ric.si/mma/m151-251-1-2/2015101412555178/?m=1444820151", 3: "https://www.ric.si/mma/m151-251-1-3/2015101412555209/?m=1444820152"},
    "VR": {1: "https://www.ric.si/mma/m151-252-1-1/2015101412555493/?m=1444820154", 2: "https://www.ric.si/mma/m151-252-1-2/2015101412555544/?m=1444820155", 3: "https://www.ric.si/mma/m151-252-1-3/2015101412555673/?m=1444820156"},
    "ocenjevanje": "https://www.ric.si/mma/m151-251-1-4/2015101412555351/?m=1444820153",
    "posnetek": "https://www.ric.si/mma_bin.php?id=20220216094054",
}
TOCKE = {("OR", 1): 43, ("OR", 2): 20, ("OR", 3): 30, ("VR", 1): 43, ("VR", 2): 20, ("VR", 3): 30}

VIRI = {
    "Leipzig: die unbekannte Schönheit": ("Nach: www.yaez.de, 15/12/2011", "Predstavitev Leipziga: mladinski hotel, glavna postaja, spomenik bitke narodov, Panometer, Goethe in Bach."),
    "Immer diese Werbung!": ("Nach: www.derweg.org, 15/12/2011", "Pismo Rusinje Elene prijateljici o reklamah v nabiralniku in o nemški pošti."),
    "Alles Bio, oder was?": ("Nach: www.gesund-leben.de, 3/1/2012", "Kratko besedilo o bioizdelkih. Besede v oklepajih so ob vrzelih."),
    "Die Grillsaison ist da!": ("Nach: www.study-in.de, 2/1/2012", "Študenta se s prijatelji odpravita na prvi piknik sezone. Vrzeli dopolniš z besedami iz okvirja."),
    "Endlich Fahrrad fahren!": ("Nach: www.study-in.de, 3/1/2012", "Tečaj kolesarjenja za odrasle v Kölnu. Besedilo z vrzelmi."),
    "Schnee von heute": ("Nach: Freundin wellfit, 12/2010", "Članek o turnem smučanju in izkušnjah smučarke Kathrin Schneider."),
    "Knackiges Gemüse direkt vom Feld – Frisches Obst aus dem Umland": ("Nach: FitForFun, 2/2011", "Članek o lokalni hrani, gibanju »Locavores« in poskusu igralca Andreasa Hoppeja."),
    "Auf frischer Tat ertappt": ("Nach: www.berlin.de/polizei, 22/12/2011", "Policijsko poročilo o tatovih, ki jih je pomagal ujeti sosed. Vrzeli dopolniš z besedami iz okvirja."),
    "Kein Hochdeutsch in Zürcher Kindergärten": ("Nach: DEUTSCH-perfekt, 7/2011", "Novica o švicarski nemščini v züriških vrtcih. Besede v oklepajih so ob vrzelih."),
    "Super-GAU": ("Nach: DEUTSCH-perfekt, 7/2011", "Besedilo o jedrskih nesrečah in nemškem izstopu iz jedrske energije. Podčrtane dele preoblikuješ."),
    "Interview mit Simone Thomalla": ("Nach: www.bayern1.de, 2012", "Radijski intervju z igralko Simone Thomalla o novem filmu in nekdanji glasbeni skupini."),
    "Erster Probeflug der Hindenburg": ("Nach: www.bayern2.de, 2012", "Prispevek o prvem letu zračne ladje Hindenburg in razkošju na krovu."),
}

THOMALLA = RF("Interview mit Simone Thomalla", [
    ("Die Mutter von Simone Thomalla war ein Fotomodell.", "R", "»Sie sind die Tochter eines Fotomodells.« – »Mama war damals Fotomodell.«"),
    ("Simone modelt öfters und das macht sie für einen guten Zweck.", "F", "Modelirala je le izjemoma: »Nein, nur mal für einen guten Zweck.«"),
    ("Sie spielt im Film „Für immer Winter” mit.", "F", "Film se imenuje »Für immer Frühling«."),
    ("Im Film erlebt sie das aktive Leben auf dem Land.", "R", "»wenn man dann wirklich mal aktiv an so einem Landleben teilnehmen kann«."),
    ("Auch im Alltag trägt sie Gummistiefel, melkt Kühe und fährt Traktor.", "F", "»Das ist das, was ich sonst nicht im Alltag mache.«"),
    ("Simone sang vor 35 Jahren in einer Band.", "F", "Pred 25 leti, ne 35."),
    ("Die Band hieß „Jessica” und kam aus Westdeutschland.", "F", "Šlo je za »eine ostdeutsche Popband«."),
    ("Weil ein Mädchen erkrankte, bekam Simone die Möglichkeit mitzusingen.", "R", "»weil ein Mädchen damals leider krank wurde«."),
    ("„Jessica” machte englische Rockmusik.", "F", "»eine richtig schöne deutschsprachige Rockband«."),
    ("Simone und Tino Eisbrenner nehmen zusammen die Jubiläums-CD auf.", "R", "Eisbrenner jo je prosil, da pesem z njim še enkrat posname."),
], ("Im Radiostudio ist ein sehr attraktiver Gast.", "R"), navodilo="Markieren Sie in der Tabelle, ob folgende Behauptungen richtig (R) oder falsch (F) sind.")

OR = {
    1: {
        "A": [
            RF("Leipzig: die unbekannte Schönheit", [
                ("Die Jugendherberge Leipzig liegt direkt am Hauptbahnhof.", "F", "Od glavne postaje je oddaljena približno štiri kilometre."),
                ("Die Jugendherberge ist nur zu Fuß erreichbar.", "F", "Do nje pelje tudi tramvaj 1 ali 1E."),
                ("Der Leipziger Hauptbahnhof gehört zu den schönsten in Deutschland.", "R", "»zu einem der schönsten in ganz Deutschland«."),
                ("Das Wahrzeichen der Stadt ist ein imposantes historisches Gebäude.", "F", "Simbol mesta je spomenik (Völkerschlachtdenkmal), ne stavba."),
                ("Im Panometer kann man in kurzer Zeit einen Tag im Regenwald erleben.", "R", "»einen ganzen Tag im Regenwald Amazoniens – und zwar in wenigen Minuten«."),
                ("Als Goethe jung war, war er oft zu Gast im Auerbachs Keller.", "R", "»Während seines Studiums verweilte der junge Dichter oft hier«."),
            ], ("In Leipzig gibt es nicht sehr viel Nachtleben.", "F"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            FR("Immer diese Werbung!", [
                ("Wann bekommt Elena die meiste Werbung in den Briefkasten?", "Am Wochenende.", "»Eine noch größere „Werbeflut“ kommt am Wochenende.«"),
                ("Wie kann man verhindern, so viel Werbung zu bekommen?", "Man klebt ein besonderes Schild auf den Briefkasten.", "Napis »Bitte keine Werbung«."),
                ("Warum beschäftigen sich die deutschen Schüler mit dem Austragen von Zeitungen?", "Um mehr Taschengeld zu verdienen.", "»um mehr Taschengeld zu haben«."),
                ("Was geschah mit Irinas Geburtstagskarte?", "Sie ist nicht angekommen.", "»dass die Karte zu Deinem Geburtstag nicht angekommen ist«."),
                ("Welche Briefe liefert die Deutsche Post bereits am kommenden Tag?", "Briefe, die innerhalb von Deutschland verschickt werden.", "Obljuba Deutsche Post velja za pisma znotraj Nemčije."),
                ("Was passierte dieses Jahr mit den Preisen für Briefsendungen?", "Sie wurden (ein wenig) günstiger.", "»Dieses Jahr wurde das Porto für Briefe ein wenig günstiger.«"),
            ], ("Woher kommt Elena Peter ursprünglich?", "Aus Russland."), navodilo="Beantworten Sie kurz die folgenden Fragen. Die richtigen Lösungen finden Sie nur im Text."),
            ERG("Immer diese Werbung!", [
                ("Aufgrund der Werbung können sich die Deutschen über die Preise informieren und sie auch ___.", "vergleichen", "»die Preise zu vergleichen«."),
                ("Wöchentlich bekommen die Deutschen Werbematerial im Gewicht von ___.", "mehr als zwei Kilo", "Elena je tedenske reklame stehtala."),
                ("Elena bekommt in den Briefkasten sowohl ___ Briefe als auch Post von verschiedenen Institutionen.", "persönliche", "»auch wenn wir keine persönlichen Briefe erhalten«."),
                ("Die Lotterie forderte Elena auf, bei einem ___ mitzumachen.", "Gewinnspiel", "»an einem Gewinnspiel teilzunehmen«."),
                ("Bei der Deutschen Bundespost passiert es nicht sehr oft, dass Briefe ___ werden.", "verloren", "»In Deutschland gehen Briefe selten verloren.«"),
                ("Wenn der Ort sehr klein ist, kann es sein, dass sich die Post in einem ___ befindet.", "Lebensmittel- oder Schreibwarengeschäft / Lebensmittelgeschäft / Schreibwarengeschäft",
                 "Sprejeta je katera koli od obeh trgovin."),
            ], ("Elena Peter ist mit einem ___ verheiratet.", "Deutschen"), navodilo="Ergänzen Sie die Sätze. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            WB("Alles Bio, oder was?", [
                ("Zentrum für Einkaufen", "Einkaufszentrum", "Zloženka: »Im Einkaufszentrum«."),
                ("verfügen", "Verfügung", "»zur Verfügung stehen«."),
                ("Achtung", "achtet", "Glagol v 3. osebi: »achtet bewusst auf seine Gesundheit«."),
                ("Natur", "natürlich", "Prislov »natürlich« (seveda)."),
                ("Schaden", "schädlich", "Pridevnik: »der Umwelt nicht schädlich sein«."),
            ], ("produzieren", "Produkte"), navodilo="Lesen Sie den Text und ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
            LU("Die Grillsaison ist da!", [
                ("wie", "»Tipps, wie du richtig grillst«."),
                ("nächste", "»der nächste Park« (imenovalnik, šibka končnica po »der«)."),
                ("überlegen", "»überlegen nicht lange« (ne razmišljata dolgo)."),
                ("mit", "»sich mit Freunden verabreden«."),
                ("im", "»im Schlosspark«."),
                ("eröffnen", "»die Grillsaison eröffnen wollen«."),
                ("geht", "»dann geht es los«."),
                ("Laune", "»für gute Laune sorgen«."),
                ("sich", "»sich entspannen«."),
                ("will", "»was will man mehr?«"),
            ], "holen", navodilo="Setzen Sie die entsprechenden Wörter aus dem Kasten in den unteren Text ein. Sie können jedes angegebene Wort nur einmal verwenden. "
                                 "Nicht alle Wörter passen in den Text. (Kasten: überlegen, Laune, will, nächster, was, im, sich, auf, geht, Willen, nächste, wen, "
                                 "holen, mit, eröffnen, wie)"),
            LU("Endlich Fahrrad fahren!", [
                ("denn", "Vzročni veznik z glavnim stavkom: »denn Fahrräder sind günstig«."),
                ("als", "Primerjava: »praktischer als ein Auto«."),
                ("Kein", "»Kein Problem«."),
                ("für", "»Kurse für Erwachsene«."),
                ("im", "»im Norden von Köln«."),
                ("Fahrrädern", "»auf ihren neuen Fahrrädern« (dajalnik množine)."),
                ("dass / weil", "»Schwer vorstellbar, dass …«."),
                ("ihrer", "»In ihrer Heimat« (dajalnik ženskega spola)."),
                ("jeder", "»plötzlich hatte jeder … ein eigenes Fahrrad«."),
                ("haben", "Perfekt: »Meine Freunde haben mir … geschenkt«."),
            ], "der", navodilo="Lesen Sie den folgenden Text und ergänzen Sie sinngemäß."),
        ],
    },
    2: {
        "A": [THOMALLA],
        "B": [
            ERG("Erster Probeflug der Hindenburg", [
                ("Fliegen ist heute preiswert, schnell und ___.", "unkompliziert", "»Fliegen ist preiswert, schnell und unkompliziert.«"),
                ("Der erste Probeflug der Hindenburg war am 4. ___ 1936 über dem Bodensee.", "März", "»Am 4. März 1936«."),
                ("Nach zwei Monaten fand die erste Passagierfahrt nach ___ statt.", "Nordamerika", "»von Deutschland nach Nordamerika«."),
                ("Die Gäste durften keine eigenen Zündhölzer, Feuerzeuge und ___ benutzen.", "Kameras", "Fotoaparate so zasegli zaradi vojaških objektov."),
                ("Die Hindenburg hatte eine Länge von ___ Metern.", "245", "»Der 245 Meter lange … Gigant«. 41 metrov je bila debela, 220 metrov visoko je letela."),
                ("Den Abflug ___ manche Gäste in ihren Kabinen.", "verschliefen", "Ladja se je dvignila tako mirno, da so nekateri vzlet prespali."),
                ("Bevor man zu Bett ging, ließ man die ___ auf dem Flur.", "Schuhe", "Zjutraj so bili očiščeni."),
                ("Der Gesellschaftsraum auf dem A-Deck war sehr ___.", "komfortabel", "»Im komfortablen Gesellschaftsraum auf dem A-Deck«."),
                ("Im Lese- und Schreibraum konnten die Gäste ___ schreiben.", "Postkarten", "»Postkarten an die Lieben zu Hause schreiben«."),
                ("Am schönsten fanden die Passagiere den ___.", "Ausblick", "»Das Schönste jedoch war … der Ausblick«."),
            ], ("Früher bedeutete das Fliegen ___.", "Freiheit"), navodilo="Ergänzen Sie sinngemäß."),
        ],
    },
    3: [
        PIS("E-Mail", "Sie sind Aleksandra/Aleks Kolar. Sie sind vor kurzem von einer Auslandsreise zurückgekehrt. Schreiben Sie Ihrem deutschen Freund / "
            "ihrer deutschen Freundin eine E-Mail und\n\nVergessen Sie bitte nicht Anrede und Gruß.", [
            "beschreiben Sie die Schönheiten des Landes, in dem Sie waren,", "berichten Sie über ein Erlebnis auf der Reise,",
            "laden Sie ihn/sie zu einer gemeinsamen Reise ein.",
        ], "120–150", [
            "## Zgradba e-pisma",
            ("Polji AN in BETREFF (npr. »Zurück aus Norwegen!«).", "Zadeva naj bo kratka in vsebinska."),
            ("Nagovor »Liebe Petra, / Lieber Tom,« in uvodni stavek.", "Neformalni slog, tikanje."),
            ("1. iztočnica: lepote države (narava, mesta, hrana).", "Pridevniki in primerjave."),
            ("2. iztočnica: doživetje na poti, v pretekliku.", "Perfekt ali Präteritum."),
            ("3. iztočnica: povabilo na skupno potovanje (kam, kdaj).", "»Hast du Lust, …?«"),
            ("Pozdrav »Viele Grüße« in ime.", "120–150 besed."),
        ], 12),
        AUF("Schreiben Sie einen Aufsatz zu einem der beiden Themen. Unterstreichen Sie das gewählte Thema. Drücken Sie Ihre eigene Meinung aus "
            "und führen Sie möglichst viele Beispiele bzw. Argumente an.", ["Thema 1: Facebook-Freunde – wahre Freunde?", "Thema 2: Kann Lernen Spaß machen?"], "220–250", [
            "## Načrt",
            ("Uvod: tema in stališče.", "Naslov teme podčrtaj."),
            ("1. tema: razlika med spletnimi stiki in pravimi prijatelji; prednosti omrežij (stik na daljavo) in nevarnosti (površnost, zasebnost).", "Primeri iz lastnih izkušenj."),
            ("2. tema: kdaj je učenje zabavno (zanimiva snov, projekti, igre, dober učitelj) in kdaj ne.", "Primeri."),
            ("Jedro: 2–3 odstavki z argumenti in primeri; povezovalci.", "Zahtevnejše strukture."),
            ("Sklep: stališče z drugimi besedami.", "220–250 besed."),
        ], 18),
    ],
}

VR = {
    1: {
        "A": [
            RF("Schnee von heute", [
                ("Die Abfahrt im tiefen Schnee ist auch für Skifahrer mit viel Erfahrung eine Herausforderung.", "R", "»für geübte Skifahrer ist das die perfekte Herausforderung«."),
                ("Kathrin bereitete sich schrittweise auf das Fahren im wilden Gelände vor.", "R", "Najprej ob progi, nato po označenih neurejenih poteh, šele potem prosto."),
                ("Kathrin hatte schon von Anfang an eine eigene Skiausrüstung.", "F", "Sprva si je opremo izposodila (»mit geliehener Ausrüstung«)."),
                ("Das Gehen auf den Berg bedeutete für Kathrin nur Müdigkeit und Erschöpfung.", "F", "Bilo je naporno, a »das Glücksgefühl und der Nervenkitzel aber umso berauschender«."),
                ("Beim Tourengehen verhält sich Kathrin umweltbewusst.", "R", "Spoštuje varovana območja, »um die Natur zu schonen«."),
                ("Die meisten Unfälle passieren bei extremen Wetterbedingungen.", "F", "»Die meisten Unglücke passieren bei mittlerer Warnstufe.«"),
            ], ("Naturfreundliche Schneeaktivitäten sind voll im Trend.", "R"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            FR("Knackiges Gemüse direkt vom Feld – Frisches Obst aus dem Umland", [
                ("Was ist der größte Vorteil der Lebensmittel, die einen kürzeren Weg zum Verbraucher machen?", "Sie müssen weniger haltbar gemacht werden.",
                 "»müssen weniger haltbar gemacht werden als die weitreisende Konkurrenz«."),
                ("Wie hoch ist der Anteil von Lebensmitteln, die mit dem Flugzeug nach Deutschland transportiert werden?", "Weniger als ein Prozent.",
                 "»Das macht zwar weniger als ein Prozent des Lebensmittelangebots aus«."),
                ("Wo in Amerika sind die Locavores besonders beliebt und erfolgreich?", "In Metropolen wie New York.", "»fiel die Bewegung besonders in Metropolen wie New York auf fruchtbaren Boden«."),
                ("Was ist das neue Produkt des Imkers David Graves?", "(Original) New Yorker Honig.", "Panje je postavil na strehe velemesta."),
                ("Welchen Lebensstil übernahm der Schauspieler Hoppe für ein Jahr lang?", "Er ernährte sich wie ein Locavore.", "»sich ein Jahr lang wie ein Locavore zu ernähren«."),
                ("Was wollte Hoppe mit seinem Experiment noch zeigen?", "Dass alles Regionale eine globale Wirkung hat.", "»dass alles Regionale … auch eine globale Wirkung mit sich bringt«."),
            ], ("Welche Bezeichnung verwendet die Kette Edeka?", "Unsere Heimat."), navodilo="Beantworten Sie kurz die folgenden Fragen. Die richtigen Lösungen finden Sie nur im Text."),
            ERG("Knackiges Gemüse direkt vom Feld – Frisches Obst aus dem Umland", [
                ("Wenn man lokale Lebensmittel konsumiert, ___ man die Landwirtschaft aus der naheliegenden Umgebung.", "fördert", "»fördert man mit dem Kauf von Local Food ortsansässige Bauern«."),
                ("Nach Untersuchungen der ___ werden täglich tonnenweise Lebensmittel nach Deutschland transportiert.", "Hamburger Verbraucherzentrale", "Več kot 140 ton na dan."),
                ("Nicht mehr als ein Prozent des gesamten ___ wird mit dem Flugzeug nach Deutschland transportiert.", "Lebensmittelangebots", "Rodilnik: »des Lebensmittelangebots«."),
                ("Die Kunden von Graves sind ___ von seinen Produkten.", "begeistert", "»eine wachsende begeisterte Anhängerschaft«."),
                ("In New York gibt es immer mehr Hobbygärtner, die ihr eigenes Gemüse ___.", "ernten", "»Kürbisse, Gurken oder Tomaten zu ernten«."),
                ("Nach Ende des Experiments meint Hoppe, dass jeder ___ etwas für eine bessere Umwelt beitragen sollte.", "bewusst / von uns",
                 "»dass jeder von uns seinen Beitrag … beisteuern kann«; sprejeto je tudi »bewusst«."),
            ], ("Die Basic-Bio-Supermärkte verkaufen Lebensmittel aus der Umgebung innerhalb von ___ Kilometern.", "150"),
               navodilo="Ergänzen Sie die Sätze. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LU("Auf frischer Tat ertappt", [
                ("ist", "»ist es … gelungen« (perfekt glagola »gelingen« s »sein«)."),
                ("Gegen", "»Gegen 19 Uhr« (okrog 19. ure)."),
                ("einer", "»der Mieter einer Wohnung« (rodilnik)."),
                ("die", "Oziralni zaimek za »zwei Männer«: »die sich … zu schaffen machten«."),
                ("Als", "Časovni odvisnik o enkratnem dogodku v pretekliku."),
                ("einem", "»zu einem … abgestellten VW« (dajalnik)."),
                ("führte", "»führte die Beamten auf die Fährte« (napotil je policiste na sled)."),
                ("zum", "»Werkzeuge zum Öffnen von Autos«."),
                ("ob", "Odvisno vprašanje: »prüft, ob …«."),
                ("kommt", "»in Betracht kommen« (priti v poštev)."),
            ], "Durch", navodilo="Setzen Sie die entsprechenden Wörter aus dem Kasten in den unteren Text ein. Sie können jedes angegebene Wort nur einmal verwenden. "
                                 "Nicht alle Wörter passen in den Text. (Kasten: wenn, die, einer, als, dessen, führte, hat, gegen, für, zum, einem, ist, durch, "
                                 "kommt, zieht, ob)"),
            WB("Kein Hochdeutsch in Zürcher Kindergärten", [
                ("verbieten", "Verbot", "»Mit dem Verbot«."),
                ("Sprache im Unterricht", "Unterrichtssprache", "Zloženka."),
                ("schreiben", "schriftlichen / geschriebenen", "Pridevnik s šibko končnico: »in der schriftlichen Form«."),
                ("unterschiedlich", "unterscheidet", "»es unterscheidet sich sehr vom Hochdeutschen«."),
                ("Sammlung", "gesammelt", "Trpnik: »werden Unterschriften … gesammelt«."),
            ], ("künftig", "Zukunft"), navodilo="Lesen Sie den Text und ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
            UM("Super-GAU", [
                ("Menschen können den atomaren Unfall nicht mehr kontrollieren.", "___ nicht mehr ___.", "Der atomare Unfall kann von den Menschen nicht mehr kontrolliert werden",
                 "Tvornik z naklonskim glagolom spremeniš v trpnik: »kann … kontrolliert werden«."),
                ("Nach der Atomkatastrophe in Japan", "___, wird in vielen Ländern wieder intensiv über Atomenergie diskutiert.", "Nachdem die Atomkatastrophe in Japan passiert ist",
                 "Predložno zvezo »nach« razvežeš v časovni odvisnik z »nachdem«."),
                ("dass man aus der Atomkraft aussteigt", "In Deutschland wurde beschlossen, ___.", "aus der Atomkraft auszusteigen",
                 "Odvisnik z »dass man« skrčiš v nedoločnik z »zu«; pri ločljivem glagolu je »zu« v sredini."),
                ("schwer realisierbar ist", "Experten meinen, dass der Plan schwer ___.", "realisiert werden kann / zu realisieren ist",
                 "Pridevnik na »-bar« izraža možnost: »kann … werden« ali »ist … zu«."),
                ("vor höheren Strompreisen", "Manche Industrielle haben Angst davor, ___.", "dass die Strompreise höher werden / dass die Strompreise steigen werden",
                 "Predložni predmet razvežeš v odvisnik z »dass«."),
            ], ("Bei einem Super-GAU", "Wenn ein Super-GAU passiert"), navodilo="Formen Sie die unterstrichenen Satzteile um."),
        ],
    },
    2: {
        "A": [THOMALLA],
        "B": [
            FR("Erster Probeflug der Hindenburg", [
                ("Wie ist das Fliegen heute?", "Nichts Besonderes. / Kein Vergnügen.", "»Nur eines ist es nicht mehr: etwas Besonderes. Und schon gar kein Vergnügen.«"),
                ("Wann genau war der erste Probeflug der Hindenburg?", "Am 4. März 1936.", "Nad Bodenskim jezerom."),
                ("Wohin flogen die ersten Passagiere?", "Nach Nordamerika.", "Dva meseca po poskusnem letu."),
                ("Was durften die Gäste nicht im Gepäck haben?", "Zündhölzer. / Feuerzeuge. / Kameras.", "Vžigalice in vžigalnike zaradi vodika, fotoaparate zaradi vojaških objektov."),
                ("Wie lang war die Hindenburg?", "245 Meter.", "41 metrov je bila debela."),
                ("Warum verschliefen manche Gäste den Abflug?", "Weil sie leicht empor schwebte.", "»schwebte so leicht empor, dass …«."),
                ("Wohin stellten die Gäste ihre Schuhe vor dem Schlafengehen?", "Auf den Flur.", "Zjutraj so jih našli očiščene."),
                ("Wie viele Etagen standen den Passagieren zur Verfügung?", "Zwei.", "»auf zwei verschiedenen Decks« (A in B)."),
                ("Wo durften die Gäste rauchen?", "Im Rauchsalon.", "Na krovu B, z edinim vžigalnikom na ladji."),
                ("Was fanden die Passagiere am schönsten?", "Den Ausblick.", "Razgled skozi odprta okna na promenadi."),
            ], ("Welche Bedeutung hatte früher das Fliegen?", "Freiheit, den Göttern nahe sein."), navodilo="Antworten Sie kurz."),
        ],
    },
    3: [
        PIS("Leserbrief", "Sie sind Aleksandra/Aleks Kolar. Sie sind vor kurzem von einer Auslandsreise zurückgekehrt. Schreiben Sie einen Leserbrief an das "
            "Redaktions-Team des Reisemagazins UrlaubPerfekt (UrlaubPerfekt@reise.de) und\n\nVergessen Sie bitte nicht Anrede und Gruß.", [
            "beschreiben Sie die Schönheiten des Landes, in dem Sie waren,", "vergleichen Sie eine Auslandsreise mit Heimaturlaub,",
            "fordern Sie die Leser zu einer Reise auf.",
        ], "150–180", [
            "## Zgradba pisma bralca",
            ("Polji AN in BETREFF, nagovor »Sehr geehrtes Redaktions-Team,«.", "Polformalni slog, vikanje."),
            ("1. iztočnica: lepote države.", "Konkretni kraji in vtisi."),
            ("2. iztočnica: primerjava potovanja v tujino in dopusta doma (stroški, jezik, nova doživetja).", "Primernik, »während«, »im Gegensatz zu«."),
            ("3. iztočnica: poziv bralcem.", "Velelnik ali »Ich kann jedem nur empfehlen, …«."),
            ("Pozdrav »Mit freundlichen Grüßen« in ime.", "150–180 besed."),
        ], 12),
        AUF("Schreiben Sie einen Aufsatz zum folgenden Thema.", ["Vergleichen Sie die unterschiedlichen Lebensmodelle in der Erzählung."], "250–300", [
            "## Načrt",
            ("Uvod: avtorica, delo (Birgit Vanderbeke, „Geld oder Leben“) in teza.", "To leto je bila tema ena sama."),
            ("Jedro: predstavi življenjske modele (npr. kariera in denar nasproti skromnemu, svobodnemu življenju) in kdo jih v pripovedi uteleša.",
             "Navezuj se na konkretne osebe in prizore."),
            ("Primerjava: prednosti in cena vsakega modela; kateri se pripovedovalki zdi pravi.", "Dokazi iz besedila."),
            ("Sklep: lastno vrednotenje.", "250–300 besed."),
        ], 18, delo="Birgit Vanderbeke: „Geld oder Leben“"),
    ],
}
