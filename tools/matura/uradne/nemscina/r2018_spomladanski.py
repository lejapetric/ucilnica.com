# Nemščina, spomladanski rok 2018 (M181-251-1-1/2/3 osnovna, M181-252-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M181-251-1-4; razlage so naše. Transkripcij posnetkov RIC za ta rok ni objavil,
# zato razlage pri poli 2 izhajajo iz ključa in nalog.
LETO, ROK = 2018, "spomladanski"
DATUM = "sreda, 6. junij 2018"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m181-251-1-1/2018101013580656/?m=1539172686", 2: "https://www.ric.si/mma/m181-251-1-2/2018101013580751/?m=1539172687", 3: "https://www.ric.si/mma/m181-251-1-3/2018101013580852/?m=1539172688"},
    "VR": {1: "https://www.ric.si/mma/m181-252-1-1/2018101013581067/?m=1539172690", 2: "https://www.ric.si/mma/m181-252-1-2/2018101013581117/?m=1539172691", 3: "https://www.ric.si/mma/m181-252-1-3/2018101013581233/?m=1539172692"},
    "ocenjevanje": "https://www.ric.si/mma/m181-251-1-4/2018101013580984/?m=1539172689",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2018101113044286",
}
TOCKE = {("OR", 1): 43, ("OR", 2): 12, ("OR", 3): 30, ("VR", 1): 43, ("VR", 2): 12, ("VR", 3): 30}

VIRI = {
    "Ein schönes Geschäft": ("Nach: Topic, 2010, 222", "Življenjepis Helene Rubinstein, »cesarice kozmetike«."),
    "„Eine Dusche kann das totale Glück werden“": ("Nach: Deutsch Perfekt, 10/2016", "Intervju s Christine Thürmer, ki je po izgubi službe prepešačila več kot 33.000 kilometrov."),
    "Schulfach: Phänomen": ("Nach: sowieso.de, 2016", "Kratko besedilo o finskem »fenomenskem« pouku. Besedilo z vrzelmi."),
    "Fester Bestandteil des Studiums – Interview mit Professor Rojas": ("Nach: deutschland.de, 2017",
        "Intervju o projektu samovozečih modelov avtomobilov na mehiških univerzah. Vrzeli dopolniš z besedami iz okvirja."),
    "11.520 Blatt Papier gegen Papierverschwendung": ("Nach: sowieso.de, 2017", "Kratka novica o maturantih, ki so šolo prelepili s papirjem. Besede v oklepajih so ob vrzelih."),
    "„Diskussionen sind hier normal“": ("Nach: Deutsch Perfekt, 10/2016", "Kitajska doktorandka primerja študij v Heidelbergu in na Kitajskem."),
    "Hendrik Duryn als Lehrer Vollmer": ("Nach: zeit.de, 2017", "Intervju z igralcem, ki v televizijski seriji »Der Lehrer« igra učitelja Vollmerja."),
    "Ist Geldsparen bei Überweisungen möglich?": ("Nach: nzz.ch, 2017", "Kratko besedilo o stroških nakazil v tujini valuti. Besedilo z vrzelmi."),
    "Gift tief im Meer": ("Nach: zeit.de, 2017", "Članek o strupenih snoveh v rakih iz najglobljih oceanskih jarkov. Besede v oklepajih so ob vrzelih."),
    "Kolumne – Alias Kosmos: Deutschwerden für Anfänger": ("Nach: Deutsch Perfekt, 8/2016", "Kolumna o testu za nemško državljanstvo; podčrtane dele je treba preoblikovati."),
    "Krönung der Queen Elizabeth II.": ("Slušni posnetek RIC", "Prispevek o kronanju in vladanju kraljice Elizabete II."),
    "Haribo": ("Slušni posnetek RIC", "Prispevek o zgodovini podjetja Haribo in gumijastih medvedkov."),
}

QUEEN = ERG("Krönung der Queen Elizabeth II.", [
    ("Prinzessin Elizabeth wurde mit ___ Jahren Königin von Großbritannien und Nordirland.", "26",
     "Ključ RIC: 26 (število iz posnetka). Zgodovinsko je Elizabeta postala kraljica s 25 leti (1952), kronana pa je bila s 27 (1953)."),
    ("Als Elizabeth den Staatsbesuch in Kenia machte, erreichte sie die Nachricht vom ___.", "Tod des Vaters / Tod / Königs Tod",
     "V Keniji je izvedela za očetovo smrt. Samo »Vater« ni sprejeto."),
    ("Nach der Südafrikareise erfuhr die Öffentlichkeit von der ___.", "Verlobung", "Po potovanju so objavili zaroko."),
    ("Trotz Monarchie zahlt heute die Königsfamilie ___.", "Steuern", "Kraljeva družina danes plačuje davke."),
    ("Nach außen zeigt die Queen sehr selten ___.", "Gefühle / Emotionen / was sie fühlt", "Kraljica v javnosti redko pokaže čustva."),
    ("Nicht nur das britische Volk, sondern auch die ___ sieht in Prinz William ihren nächsten König.", "Kirche", "Ključ: Kirche (anglikanska cerkev)."),
], ("Die britische Krönungszeremonie konnte man im Radio und Fernsehen ___ verfolgen.", "live"), navodilo="Ergänzen Sie sinngemäß.")

OR = {
    1: {
        "A": [
            RF("Ein schönes Geschäft", [
                ("Als Helena jung war, waren Frauen meist geschminkt.", "F", "Takrat je veljalo: »Frauen schminken sich nicht«."),
                ("Die erste Creme von Helena enthielt keine Tiersubstanzen.", "F", "Krema je vsebovala »Rinderfett« (goveji loj)."),
                ("Das australische Unternehmen blieb in den Händen der Familie.", "R", "Vodenje je prepustila sestrama."),
                ("Schon in den siebziger Jahren hatte Helena vier Firmen in Europa.", "F", "Leta 1964 so izdelke za več držav izdelovali le štirje zaposleni; o štirih podjetjih ni govora."),
                ("Wegen der Wirtschaftskrise musste Helena die Firma verkaufen.", "F", "Del podjetja je prodala že pred krizo in ga nato poceni odkupila."),
                ("Mit einer finanziellen Unterstützung versuchte Helena den Künstlern zu helfen.", "R", "Ustanovila je fundacijo in podeljevala štipendije."),
            ], ("In Helenas Jugendzeit haben Frauen nicht gearbeitet.", "R"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            RF("„Eine Dusche kann das totale Glück werden“", [
                ("Momentan macht Christine eine Lesereise durch Deutschland.", "R / F",
                 "Bila je na bralni turneji (»war auf Lesereise«), zdaj pa ima premor pred novim pohodom. **Ključ RIC sprejme oba odgovora.**"),
                ("Beim Wandern hat Christine immer ihr Handy dabei.", "F", "Nosi le vodo, hrano, šotor in toplo obleko."),
                ("Ihre erste Wanderung führte Christine nach Australien.", "F", "Prvi pohod je bil Pacific Crest Trail v ZDA."),
                ("In Deutschland ist es langweilig zu wandern.", "F", "»Deutschland ist übrigens ein super Wanderland.«"),
                ("Christine hat keine Eigentumswohnung.", "R", "Stanovanje je odpovedala; v Berlinu najame poceni sobo."),
                ("Das Wandern bedeutet für Christine sich selbst zu finden.", "F", "»Von der Idee, sich beim Wandern selbst zu finden, halte ich nicht viel.«"),
            ], ("Christine Thürmer nahm sich ein freies Jahr, um zu wandern.", "F"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            ERG("„Eine Dusche kann das totale Glück werden“", [
                ("Christine wandert fast über ___ Jahr.", "das ganze", "Hodi devet do deset mesecev na leto."),
                ("Wegen des Buches macht Christine jetzt ___.", "Wanderpause / Pause / Lesereise", "»Sie machen … eine Wanderpause, weil Sie Ihr erstes Buch publiziert haben.«"),
                ("Für das Wandern packt sie eine ___ Menge ein.", "kleine / geringe / bescheidene / leichte", "»extrem wenig Gepäck«."),
                ("Die ___ in ihrem Leben haben sie zum Wandern bewegt.", "Ereignisse / Veränderungen / Probleme", "»Diese Ereignisse haben mich zum Nachdenken gebracht.«"),
                ("Auf der Reise hat sie eine ___ Geldsumme zur Verfügung.", "begrenzte / monatliche / bestimmte / geplante", "Mesečni proračun 1000 evrov."),
                ("Das Wandern erweckt bei Christine ___.", "Zufriedenheit / Glücksmomente", "»diesen ganz intensiven Glücksmoment«."),
            ], ("Wenn jemand seine Arbeit verliert, kann er leicht in eine ___ fallen.", "Depression"),
               navodilo="Ergänzen Sie die Sätze. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LU("Schulfach: Phänomen", [
                ("der / für / zur", "»ein Konzept der Fächereinteilung«."),
                ("nicht / nie", "»werden zwar nicht komplett abgeschafft – aber …«."),
                ("etwas / ein", "»durch etwas Anderes ersetzt«."),
                ("genannt", "Trpnik: »wird … genannt«."),
                ("werden", "Trpnik z naklonom: »soll … angeboten werden«. »sein« ni sprejeto."),
                ("Alter", "»im Alter zwischen sieben und sechzehn Jahren«."),
                ("dass", "»bedeutet, dass …«."),
                ("dieses / des / eines", "»innerhalb« + rodilnik: »innerhalb dieses Themas«."),
                ("man", "»Wie zeichnet man einen Wald?«"),
                ("was", "Odvisno vprašanje: »die Frage, was aus dem Holz … wird«."),
            ], "hat", navodilo="Lesen Sie den Text und ergänzen Sie sinngemäß."),
            LU("Fester Bestandteil des Studiums – Interview mit Professor Rojas", [
                ("verteilt", "»Modellautos an Hochschulen verteilt« (razdelili)."),
                ("zeigen", "»zeigen konnten, was sie … programmiert haben«."),
                ("Wette", "»um die Wette fahren« (tekmovati v vožnji)."),
                ("Spur", "»in der Spur bleiben« (ostati na pasu)."),
                ("geklappt", "»Das hat gut geklappt.« (uspelo je)"),
                ("läuft", "»Es läuft sehr gut.«"),
                ("dabei", "»bei allem dabei sein« (biti povsod zraven)."),
                ("wirken", "»nachhaltig wirken« (imeti trajen učinek)."),
                ("wissenschaftlichen", "»in der wissenschaftlichen Lehre«."),
                ("teilnehmende", "»Einige teilnehmende Unis« (sodelujoče)."),
            ], "selbstfahrenden", navodilo="Lesen Sie den Text und ergänzen Sie die Wörter aus dem Kasten. Sie können jedes angegebene Wort nur einmal verwenden. "
                                           "Einige Wörter sind zu viel. (Kasten: teilnehmende, geklappt, hier, wirken, spüren, funktionierende, Spur, verteilt, Wettbewerb, "
                                           "dabei, Wette, teilnehmen, läuft, wissenschaftlichen, selbstfahrenden, dafür, zeigen, wissen)"),
            WB("11.520 Blatt Papier gegen Papierverschwendung", [
                ("ausdenken", "ausgedacht", "»haben sich … ausgedacht« (perfekt)."),
                ("Hinweis", "hinweisen", "»darauf hinweisen« (opozoriti)."),
                ("lehren", "Lehrer / Lehrerinnen / Lehrende", "Samostalnik za osebe v množini."),
                ("Zukunft", "künftig / zukünftig", "Prislov: »dass künftig mehr digital gearbeitet wird«."),
                ("Verbrauch von Papier", "Papierverbrauch", "Zloženka."),
            ], ("Abitur", "Abiturienten"), navodilo="Lesen Sie den Text und ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
        ],
    },
    2: {
        "A": [QUEEN],
        "B": [
            RF("Haribo", [
                ("Die Firma Haribo gibt es seit 1920.", "R", "Podjetje je bilo ustanovljeno leta 1920."),
                ("Hans Riegel startete die Produktion mit Gummibären.", "F", "Ključ: F. Gumijasti »Tanzbär« je nastal šele leta 1922."),
                ("Der Wohlstand in Deutschland beeinflusste die Form der Gummibären.", "R", "Z blaginjo so se spremenili tudi medvedki."),
                ("Gummibären verkauften sich vom Anfang an sehr gut.", "F", "Ključ: F."),
                ("Auch im Zweiten Weltkrieg ging es der Firma sehr gut.", "F", "Med vojno je primanjkovalo surovin."),
                ("Nach Riegels Tod blieb die Firma in den Händen der Familie.", "R", "Podjetje sta prevzela sinova, Hans mlajši je skrbel za prodajo."),
            ], ("Der Bonbonkocher Hans Riegel kam aus Bonn.", "R"), navodilo="Markieren Sie in der Tabelle, ob folgende Behauptungen richtig (R) oder falsch (F) sind."),
        ],
    },
    3: [
        PIS("Beschwerde-E-Mail", "Auf der Webseite www.ichkaufegernein.de haben Sie ein Produkt gekauft. Das bezahlte Produkt wurde erst nach einem Monat geliefert "
            "und war stark beschädigt. Schreiben Sie eine E-Mail an den Kundendienst, in der Sie:\n\nIhr Name ist Daniela/Daniel Novak. Vergessen Sie bitte nicht Anrede und Gruß.", [
            "erklären, was Sie gekauft haben und was passiert ist,", "sich wegen der Lieferungszeit beschweren und", "eine Lösung Ihres Problems vorschlagen.",
        ], "120–150", [
            "## Zgradba pritožbe",
            ("Zadeva (npr. »Beschwerde – Bestellung Nr. …«) in nagovor »Sehr geehrte Damen und Herren,«.", "Uradni slog, »Sie«."),
            ("1. iztočnica: kaj, kdaj in za koliko si kupil; v kakšnem stanju je prispelo.", "Perfekt, trpnik: »wurde … geliefert«."),
            ("2. iztočnica: pritožba zaradi enomesečne dobave.", "»Ich bin sehr enttäuscht, dass …«"),
            ("3. iztočnica: rešitev (vračilo denarja, nov izdelek, popust).", "»Ich erwarte, dass …« / »Ich bitte Sie, …«"),
            ("Pozdrav »Mit freundlichen Grüßen« in ime.", "120–150 besed."),
        ], 12),
        AUF("Schreiben Sie einen Aufsatz zu einem der beiden Themen. Unterstreichen Sie das gewählte Thema. Drücken Sie Ihre eigene Meinung aus "
            "und führen Sie möglichst viele Beispiele bzw. Argumente an.",
            ["Thema 1: Die Entwicklung der Städte in der Zukunft", "Thema 2: Nach dem Abitur beginnt das richtige Leben"], "220–250", [
            "## Načrt",
            ("Uvod: tema in stališče.", "Naslov teme podčrtaj."),
            ("1. tema: mesta prihodnosti (promet, zelenje, pametne tehnologije, stanovanja, onesnaženje).", "Prihodnjik, konjunktiv II."),
            ("2. tema: kaj se po maturi spremeni (samostojnost, študij, delo, odgovornost) in ali je življenje prej res »nepravo«.", "Pretehtaj obe strani."),
            ("Jedro: 2–3 odstavki z argumenti in primeri; povezovalci.", "Zahtevnejše strukture."),
            ("Sklep: stališče z drugimi besedami.", "220–250 besed."),
        ], 18),
    ],
}

VR = {
    1: {
        "A": [
            FR("„Diskussionen sind hier normal“", [
                ("Was machte Lee vor dem Studium in Deutschland?", "Sie studierte in China Soziologie. / Sie machte ein Bachelorstudium in Soziologie.",
                 "»während meines Bachelorstudiums in China«."),
                ("Durch wen lernte Lee Heidelberg kennen?", "Durch ihre Deutschlehrerin.", "»Meine Deutschlehrerin hat uns immer wieder von der Stadt erzählt.«"),
                ("Wie ist das Schüler-Lehrer-Verhältnis in Deutschland?", "Gleichberechtigt. / Gleichberechtigte Gesprächspartner.",
                 "»behandeln Lehrende ihre Lernenden als gleichberechtigte Gesprächspartner«."),
                ("Was gefällt Lee an deutschen Studierenden so besonders?", "Eigenverantwortung der Studenten.",
                 "»dass Studenten … viel mehr Eigenverantwortung haben«. »Dass sie ihre Meinung sagen« ni sprejeto."),
                ("Was sind die Folgen des Auswendiglernens bei chinesischen Studierenden?", "Sie vergessen die Inhalte.", "»nach wenigen Wochen geraten die Inhalte wieder in Vergessenheit«."),
                ("Warum würde Lee vielleicht in die Heimat zurückkehren?", "Um eine Stelle an der Universität zu bekommen.",
                 "»Dort ist es aber ein bisschen leichter, eine Stelle an der Uni zu finden.«"),
            ], ("Warum wollte Lee nach Deutschland studieren gehen?", "Weil es das Geburtsland Max Webers ist."),
               navodilo="Beantworten Sie kurz die Fragen. Die richtigen Lösungen finden Sie nur im Text."),
            RF("Hendrik Duryn als Lehrer Vollmer", [
                ("Lehrer Vollmer ist ein Morgenmuffel.", "R", "»Dem fällt das Aufstehen schwer.«"),
                ("Lehrer Vollmer kämpft um die Gerechtigkeit.", "R", "»Er hat ein sehr starkes Gerechtigkeitsempfinden.«"),
                ("In der Serie werden Schulereignisse gezeigt, die in der Realität in den deutschen Schulen passiert sind.", "F", "»In erster Linie ist das Fiktion.«"),
                ("Ein guter Lehrer müsste Duryn vor allem motivieren.", "F", "Potreboval bi učitelja, »der mich inhaltlich fordert«, ne takega, ki motivira."),
                ("Duryn ist überzeugt, dass Schüler gegenseitig voneinander lernen können.", "R", "Desetletnik bi sedemletniku razložil, kako deluje motor."),
                ("Duryn möchte sich weiter professionell mit der Bildung beschäftigen.", "R", "Vse bolj si želi preiti v izobraževalno politiko."),
            ], ("Die Serie „Der Lehrer“ wird wöchentlich gedreht.", "R"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            ERG("Hendrik Duryn als Lehrer Vollmer", [
                ("Der Lehrer Vollmer ist bei den Schülern ___.", "beliebt / gemocht", "»Aber die Schüler mögen ihn.«"),
                ("Die Serie spielt an einer ___.", "Gesamtschule / Gesamtschule in Köln", "»an einer Gesamtschule in Köln«."),
                ("In jeder Folge wird ein ___ Schüler ins Mittelfeld gestellt.", "problematischer / nicht klarkommender / anderer / neuer",
                 "»Jede Folge dreht sich um einen Schüler, der nicht klarkommt.«"),
                ("Jede Folge hat ein ___ Ende.", "gutes / glückliches / gutausgehendes", "»dass es gut ausgeht«."),
                ("Vollmer versucht zusammen mit seinen Schülern eine ___ für alles zu finden.", "Lösung", "»Vollmer ist lösungsorientiert.«"),
                ("Seit der zweiten Saison arbeitet Duryn auch als ___.", "Drehbuchautor / Drehbuchschreiber", "Pri drugi sezoni je začel pisati scenarije z avtorji."),
            ], ("Hendrik Duryn spielt schon mehr als ___ die Rolle des Lehrers Vollmer.", "10 Jahre"),
               navodilo="Ergänzen Sie die Sätze. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LU("Ist Geldsparen bei Überweisungen möglich?", [
                ("Wer", "Oziralni zaimek brez odnosnice: »Wer … transferiert, kann …«."),
                ("liegt", "»Das liegt an …« (to je zaradi)."),
                ("sondern / aber", "»nicht nur …, sondern auch«."),
                ("die", "Oziralni zaimek v tožilniku množine: »Aufschlägen, die … berechnen«."),
                ("steht", "»stehen für« (pomeniti, kratica)."),
            ], "zählen", navodilo="Lesen Sie den Text und ergänzen Sie sinngemäß."),
            WB("Gift tief im Meer", [
                ("drei", "Drittel", "»zwei Drittel des Globus«."),
                ("nicht erforschen", "unerforscht", "Pridevnik z »un-«."),
                ("Ankunft", "angekommen", "Perfekt: »sind … längst angekommen«."),
                ("schädliche Stoffe", "Schadstoffe", "Zloženka."),
                ("verbieten", "verboten", "»sind heute verboten«."),
                ("Team von Forschern", "Forscherteam / Forschungsteam", "Zloženka."),
                ("Unterschied", "unterschiedlicher / unterschiedlichster", "Pridevnik v rodilniku množine: »Flohkrebse unterschiedlicher Arten«."),
                ("Fernsteuerung", "Ferngesteuerte", "Deležnik kot pridevnik: »Ferngesteuerte Tauchroboter«."),
                ("Eis", "eisiger / eiskalter", "Pridevnik ob »Lebensraum«: »ein … eisiger Lebensraum«."),
                ("abbauen", "abbaubare", "»nicht abbaubare … Umweltgifte« (nerazgradljivi)."),
            ], ("Größe", "größte"), navodilo="Lesen Sie den Text und ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
            UM("Kolumne – Alias Kosmos: Deutschwerden für Anfänger", [
                ("Um alle zu erreichen,", "___, sprechen sie von „Frankfurterinnen und Frankfurtern“ …", "Damit sie alle erreichen / Damit man alle erreicht / Damit alle erreicht werden",
                 "»um … zu« razvežeš v namerni odvisnik z »damit«."),
                ("Der Einbürgerungstest interessierte ihn.", "___", "Er interessierte sich für den Einbürgerungstest. / Am Einbürgerungstest hatte er Interesse.",
                 "Osebek in predmet zamenjata vlogi: »sich interessieren für«."),
                ("So muss man unter anderem aus vier Möglichkeiten wählen,", "So muss ___, was am 17. Juni 1953 … passierte …", "unter anderem aus vier Möglichkeiten gewählt werden",
                 "Tvornik z »man« spremeniš v trpnik z naklonom."),
                ("denn es gibt auch bei den alten Bundesländern eins mit „Sachsen“", "Aber ich musste feststellen, dass meine Eselsbrücke nicht perfekt war, ___ (Niedersachsen!).",
                 "weil es auch bei den alten Bundesländern eins mit „Sachsen“ gibt / da es auch bei den alten Bundesländern eins mit „Sachsen“ gibt",
                 "»denn« zamenjaš z »weil« ali »da«; glagol gre na konec."),
                ("Sehr viele in Deutschland lebende Briten", "Sehr viele Briten, ___, haben …", "die in Deutschland leben", "Deležniški prilastek razvežeš v oziralni odvisnik."),
            ], ("dazu motivieren, Deutsche zu werden", "dazu motivieren, dass sie Deutsche werden"),
               navodilo="Lesen Sie den Text und formen Sie die unterstrichenen Satzteile um."),
        ],
    },
    2: {
        "A": [QUEEN],
        "B": [
            FR("Haribo", [
                ("In welchem Jahr wurde die Firma Haribo gegründet?", "1920.", "Ime Haribo: HAns RIegel BOnn."),
                ("Was diente Hans Riegel am Anfang als Fabrik?", "Eine Waschküche im Hinterhof. / Eine kleine Küche.", "Začel je v pralnici na dvorišču."),
                ("Wie nannte man das 1922 erzeugte Produkt?", "Der „Tanzbär“.", "Prvi gumijasti medvedek."),
                ("Warum wurde die Form der Gummibären später geändert?", "Wegen des Wohlstandes in Deutschland. / Um schöner zu sein. / Um mehr an einen Teddybären zu erinnern.",
                 "Ključ sprejme več razlag: blaginja, lepša oblika, podobnost medvedku."),
                ("Warum lief später die Produktion nicht besonders gut?", "Wegen des Zweiten Weltkrieges. / Wegen der Rohstoffknappheit.", "Med vojno je primanjkovalo surovin."),
                ("Wofür sorgte Hans Junior?", "Für den kaufmännischen Bereich. / Für den Verkauf.", "Za proizvodnjo je skrbel drugi brat; »für die Produktion« ni sprejeto."),
            ], ("Woher stammt Hans Riegels Firma Haribo?", "Aus Bonn."), navodilo="Antworten Sie kurz."),
        ],
    },
    3: [
        PIS("Beitrag für die Projektwebseite", "Sie machten bei einem Erasmus+ Schülerprojekt mit. Sie verbrachten zehn Tage mit Schülern aus sechs verschiedenen europäischen Ländern "
            "in Deutschland zusammen und recherchierten zu einem Thema. Schreiben Sie einen Beitrag für die offizielle Projektwebseite, in dem Sie erklären:\n\n"
            "Ihr Name ist Daniela/Daniel Novak.", [
            "wo Sie waren und warum Sie sich für die Teilnahme entschieden,", "mit welchem Thema Sie sich befassten und was Sie alles im Rahmen des Projektes machten,",
            "was Sie für sich persönlich durch das Projekt gewannen,", "warum Sie anderen Leuten vorschlagen, an einem solchen Projekt teilzunehmen.",
        ], "150–180", [
            "## Zgradba prispevka",
            ("Naslov prispevka in kratek uvod (kdo si, kateri projekt).", "Prispevek za spletno stran, polformalni slog."),
            ("1.–2. iztočnica: kraj, razlog za prijavo, tema in dejavnosti (raziskovanje, delavnice, izleti).", "Preteklik."),
            ("3. iztočnica: kaj ti je projekt dal (jezik, prijateljstva, samostojnost).", "»Ich habe gelernt, …«"),
            ("4. iztočnica: priporočilo drugim z razlogi.", "»Ich kann jedem empfehlen, …«"),
            ("Podpis.", "150–180 besed."),
        ], 12),
        AUF("Schreiben Sie einen Aufsatz zum folgenden Thema.", ["Die Beziehung zwischen dem Protagonisten Taguchi Hiro und seinen Eltern"], "250–300", [
            "## Načrt",
            ("Uvod: avtorica, delo (Milena Michiko Flašar, „Ich nannte ihn Krawatte“) in teza.", "To leto je bila tema ena sama."),
            ("Jedro: Hiro se zapre v sobo; starši molčijo, mati mu pušča hrano pred vrati, oče se umika; pričakovanja staršev in sram.",
             "Navezuj se na konkretne prizore."),
            ("Kako se odnos s srečanji s Tetsujem spremeni.", "Dokazi iz besedila."),
            ("Sklep: lastno vrednotenje.", "250–300 besed."),
        ], 18, delo="Milena Michiko Flašar: „Ich nannte ihn Krawatte“"),
    ],
}
