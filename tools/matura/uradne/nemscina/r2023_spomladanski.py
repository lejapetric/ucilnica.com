# Nemščina, spomladanski rok 2023 (M231-251-1-1/2/3 osnovna, M231-252-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M231-251-1-4; razlage so naše.
LETO, ROK = 2023, "spomladanski"
DATUM = "torek, 6. junij 2023"
RIC = {
    "OR": {1: "https://www.ric.si/mma/M231-251-1-1.pdf/20231009110549/?m=1696842349", 2: "https://www.ric.si/mma/M231-251-1-2.pdf/20231009110559/?m=1696842359", 3: "https://www.ric.si/mma/M231-251-1-3.pdf/20231009110610/?m=1696842370"},
    "VR": {1: "https://www.ric.si/mma/M231-252-1-1.pdf/20231009110633/?m=1696842393", 2: "https://www.ric.si/mma/M231-252-1-2.pdf/20231009110644/?m=1696842404", 3: "https://www.ric.si/mma/M231-252-1-3.pdf/20231009110651/?m=1696842411"},
    "ocenjevanje": "https://www.ric.si/mma/M231-251-1-4.pdf/20231009110623/?m=1696842383",
    "posnetek": "https://www.ric.si/mma_bin.php?id=20231009110948",
}
TOCKE = {("OR", 1): 43, ("OR", 2): 14, ("OR", 3): 37, ("VR", 1): 43, ("VR", 2): 14, ("VR", 3): 39}

KOALA = "Koala wird ein Jahr alt: Alles Gute, Millaa Millaa! · Aus Pflanzen wird Verpackung"
VIRI = {
    "Tipps bei Müdigkeit und Erschöpfung": ("Nach: Gesundheitsratgeber",
        "Šest kratkih odstavkov z nasveti proti utrujenosti in izčrpanosti; vsakemu je treba prirediti naslov nasveta A–I."),
    "Auf den Tellern von morgen": ("Nach: Kinder- und Jugendmagazin",
        "Članek o hrani prihodnosti: ploščice z insektno moko, nadomestki mesa ter meso in mleko iz laboratorija."),
    KOALA: ("Nach: Kindernachrichten, 2021",
        "Dve kratki novici: prvi rojstni dan koale Millaa Millaa v dunajskem živalskem vrtu in embalaža iz pokošenih vodnih rastlin. Besedili z vrzelmi."),
    "Seit mehr als 100 Jahren mit uns": ("Nach: Kindernachrichten, 2021", "Novica o 100-letnici Nemškega Rdečega križa. Pri vsaki vrzeli so tri možnosti."),
    "Warum billige Kleidung einen hohen Preis hat": ("Nach: Kindernachrichten, 2021", "Članek o poceni oblačilih, delavcih v Aziji in porabi vode za bombaž. Besede v oklepajih so ob vrzelih."),
    "Endlich weg von allem": ("Nach: Zeitungsreportage",
        "Reportaža o švedskem tekaču Markusu Torgebyju, ki je po poškodbi štiri leta in pol živel v šotoru v gozdu, zdaj pa s pisanjem in delavnicami ljudi vodi v naravo."),
    "Deutschland 2050": ("Nach: Buchbesprechung",
        "Ocena knjige Nicka Reimerja in Toralfa Stauda o tem, kako bo podnebna sprememba do leta 2050 spremenila Nemčijo: suša, izumiranje vrst, vroča mesta."),
    "Deutsche Wörter auf Weltreise": ("Nach: Zeitungsartikel", "Kratko besedilo o nemških besedah, ki so prešle v druge jezike. Besedilo z vrzelmi."),
    "Wie Astrid Lindgren die Welt veränderte": ("Nach: Kindernachrichten",
        "Kratka biografija Astrid Lindgren; podčrtane dele povedi je treba preoblikovati."),
    "Neue Dinosaurier-Art entdeckt": ("Nach: spiegel.de", "Novica o novi vrsti dinozavra iz puščave Atacama. Besede v oklepajih so ob vrzelih."),
    "Essi Hannula aus Finnland": ("Nach: deutsch-perfekt.com, 2021", "Finska vzgojiteljica Essi Hannula pripoveduje o svojem prvem letu v Paderbornu."),
    "Tetra Pak": ("Nach: br.de (Bayern 2, Kalenderblatt), 2021", "Radijski prispevek o Rubenu Rausingu in izumu embalaže Tetra Pak."),
}

ESSI = ERG("Essi Hannula aus Finnland", [
    ("Durch die TV-Serie Kommissar Rex lernte Essi schon im Alter von ___ Deutsch.", "fünf Jahren", "»Als ich fünf Jahre alt war, habe ich sie … gesehen.«"),
    ("Während des Studiums verbrachte Essi ___ in Deutschland.", "ein Semester / ein Austauschsemester", "»für ein Semester in Deutschland – an der Universität in Paderborn«."),
    ("Sie merkte, dass die Deutschen sowohl freundlich als auch ___ sind.", "hilfsbereit", "»wie freundlich und hilfsbereit die Deutschen sind«. Napačne tvorbe (»hilfsbereitig«) niso sprejete."),
    ("Sofort nach dem Studium arbeitete Essi ein Jahr lang in ___.", "Finnland", "»Nach meinem Studium habe ich zuerst ein Jahr in Finnland gearbeitet.«"),
    ("Im Jahr 2019 hatte sie dann eine Stelle in der Kita, wo sie Deutsch und ___ sprach.", "Englisch", "Bila je »bilinguale Fachkraft« in je govorila angleško."),
    ("Essie findet es toll, dass die Kinder in deutschen Kitas ihre Aktivitäten ___.", "selbst wählen / selber aussuchen / selbst bestimmen",
     "»wie autonom die Kinder hier sind. Sie wählen …« Samo »machen« ali »spielen« ni dovolj."),
    ("Essi meint, dass man die Sprache nur dann korrekt und fließend lernt, wenn man sie ___.", "spricht / oft mit den Leuten spricht",
     "»Denn nur wenn man eine Sprache spricht, lernt man sie richtig und gut.«"),
], ("Essies Freunde sind überzeugt, dass die Finnen nie ___.", "frieren"), navodilo="Ergänzen Sie sinngemäß. Die richtigen Informationen hören Sie nur im Text.")

OR = {
    1: {
        "A": [
            ZU("Tipps bei Müdigkeit und Erschöpfung", {
                "A": "Sorgfältig zubereitete Mahlzeiten", "B": "Regeneration durch kurze Auszeiten", "C": "Ungesunde Essgewohnheiten",
                "D": "Bewegung als Mittel gegen Müdigkeit und Erschöpfung", "E": "Es ist gesund, auch an sich zu denken", "F": "Relaxing als Baustein für mehr Vitalität",
                "G": "Erschöpfung erst einmal erkennen", "H": "Mit dem Marathon zum besseren Wohlgefühl", "I": "Feste Gewohnheiten in unserem Alltag",
            }, [
                ("Textteil 1 (»akzeptieren, dass wir uns total müde … fühlen«)", "G", "Prvi korak je, da utrujenost priznaš in sprejmeš."),
                ("Textteil 2 (»Werden wir (ein bisschen) egoistischer!«)", "E", "Vzemi si čas zase: zdravo je misliti tudi nase."),
                ("Textteil 3 (kurze Pausen … teilweise Regeneration)", "B", "Kratki, redni premori omogočajo regeneracijo."),
                ("Textteil 4 (ein Bad, ein gutes Buch, Yoga …)", "F", "Sredstva za sprostitev (»Relaxing«)."),
                ("Textteil 5 (»Wer Sport treibt, dem geht es einfach besser!«)", "D",
                 "Gibanje proti utrujenosti. H je past: besedilo pravi, da je zmerno gibanje boljše od enkratnega maratona."),
                ("Textteil 6 (Mahlzeiten überlegt angehen, mit Freude zubereiten)", "A", "Premišljeno pripravljeni obroki. C ne ustreza, ker odstavek priporoča dobre navade."),
            ], ("Textteil 0 (Gewohnheiten und eingefahrene Verhaltensweisen)", "I"),
               navodilo="Lesen Sie zuerst die Textteile von 1 bis 6. Lesen Sie dann die Tipps (A bis H) und entscheiden Sie, welcher Tipp am besten zu welchem "
                        "Textteil passt. Sie dürfen jeden Tipp und jeden Textteil nur einmal verwenden. Zwei Tipps sind zu viel."),
            ERG("Auf den Tellern von morgen", [
                ("Im neuen Fitness-Riegel findet man die Zutat namens ___.", "Grillenpulver", "»auf der Zutatenliste steht Grillenpulver«. »Insekten« ali »Insektenpulver« ni sprejeto."),
                ("In vielen Ländern der Welt kann man Insekten regelmäßig ___.", "essen / auf dem Speiseplan finden",
                 "Insekti »stehen schon immer auf dem Speiseplan der Menschen«. »kaufen« ali »bestellen« ni sprejeto."),
                ("Statt Fleisch werden immer häufiger ___ gegessen.", "Fleischersatzprodukte / pflanzliche Lebensmittel",
                 "Vegetarijanci jedo »sogenannte Fleischersatzprodukte«. »Insekten« ali »Rindfleisch« ni pravilno."),
                ("Der Geschmack der veganen Hamburger ist ___ der Geschmack der Burger aus Rindfleisch.", "fast gleich wie / genauso wie",
                 "Veganski burgerji »fast genauso aussehen, riechen und schmecken wie Burger aus Rindfleisch«."),
                ("Wissenschaftler sind der Meinung, dass man in Restaurants schon bald ___ bestellen könnte.", "Kunstfleisch / Laborfleisch",
                 "»In ein paar Jahren könnte es in Restaurants angeboten werden.« Nadomestki mesa že obstajajo, zato niso sprejeti."),
                ("Milch kann man auch ohne Tiere aus ___ herstellen.", "Zucker", "Bakterije in glive »aus Zucker Milch produzieren«; »Bakterien« ali »Pilze« ni sprejeto."),
            ], ("Auf der Emballage eines neuen Fitness-Riegels befindet sich ein schwarzes Insekt mit großen ___.", "Flügeln")),
            FR("Auf den Tellern von morgen", [
                ("Warum sind Eiweiße für unseren Körper wichtig?", "Weil sie Muskeln aufbauen.", "Beljakovine potrebujemo, »um Muskeln aufzubauen«."),
                ("Warum brauchen Insekten weniger Futter als Rind?", "Weil sie ihre Nahrung viel besser verwerten.",
                 "»Denn Insekten verwerten ihre Nahrung viel besser.« Velikost živali ni razlog iz besedila."),
                ("Warum werden Insekten meistens als Pulver bei der Zubereitung verwendet?", "Weil Insekten zu essen für viele Europäer unvorstellbar ist. / Damit man sie nicht sieht und herausschmeckt.",
                 "Celega murna si mnogi Evropejci ne predstavljajo v ustih; v prahu ga ne vidiš in ne okusiš."),
                ("Was brauchen die Muskelzellen einer Kuh im Labor, um Muskelfleisch zu bilden?", "Spezielle Nährflüssigkeit. / Ein Gefäß mit spezieller Nährflüssigkeit.",
                 "»Diese lässt er in einem Gefäß mit spezieller Nährflüssigkeit wachsen.« Samo »Gefäß« ali »Eiweiße« ni dovolj."),
                ("Warum sind die Kosten für die Laborzucht vom Fleisch so hoch?", "Weil es noch entwickelt wird.", "»viel zu teuer, weil es noch entwickelt wird«."),
                ("Was wurde mit Bakterien und Pilzen gemacht, um sie bei der Milchproduktion zu verwenden?", "Sie wurden mit Hilfe der Gentechnik umprogrammiert.",
                 "»mit Hilfe der Gentechnik umprogrammiert«; samo »Umprogrammiert« ali samo »Gentechnik« ni dovolj."),
            ], ("Was befindet sich auf der Emballage eines neuen Fitness-Riegels?", "Ein schwarzes Insekt mit großen Flügeln."),
               navodilo="Beantworten Sie kurz die Fragen. Die richtigen Informationen finden Sie nur im Text."),
        ],
        "B": [
            LU(KOALA, [
                ("am", "Datum: »am 21. April«."),
                ("als", "Enkratni dogodek v preteklosti: »im Jahr 2020, als es … Nachwuchs gab«. »wenn« in »wann« nista pravilna."),
                ("geboren", "Trpnik v pretekliku: »das jemals im Tiergarten geboren wurde«."),
                ("konnte", "Preteklik naklonskega glagola: »konnte nicht hören«; »könnte« (pogojnik) ni pravilno."),
                ("von", "Vršilec dejanja v trpniku: »von ihrer Mama … getragen«."),
                ("dafür", "»dafür sorgen, dass …«. Sam »für« ali »darum« ni pravilno."),
                ("seit", "»seit einigen Jahren« (od pred nekaj let do danes)."),
                ("wie / ob / wofür", "Posredno vprašanje: »wie man das ganze Gras besser nutzen könnte«."),
                ("die", "Oziralni zaimek za »Idee« (ženski spol): »die … ausgezeichnet wurde«."),
                ("dass", "»sich sicher sein, dass …«."),
            ], "zum"),
            LMC("Seit mehr als 100 Jahren mit uns", [
                (["bewusst", "kennen", "wissen"], "B", "»Dieses Zeichen kennen die meisten Leute«; »kennen« za poznanje stvari, »wissen« za dejstva."),
                (["Not", "Lage", "Fall"], "A", "»Menschen in Not helfen« (ljudem v stiski)."),
                (["an", "auf", "über"], "C", "»über die Straßen brausen« (drveti po cestah)."),
                (["feiert", "wünscht", "gratuliert"], "A", "»das Jubiläum feiern«."),
                (["Aussatz", "Einsatz", "Umsatz"], "B", "»im Einsatz sein« (biti na delu, v akciji)."),
                (["achten", "kümmern", "besorgen"], "B", "»sich kümmern um« (skrbeti za)."),
                (["Indem", "Obwohl", "Außerdem"], "C", "Glagol takoj za vrzeljo (»machen«), torej prislov »Außerdem«, ne veznik."),
                (["übernehmen", "mitnehmen", "zunehmen"], "A", "»Aufgaben übernehmen« (prevzeti naloge)."),
                (["würde", "wäre", "werde"], "B", "Konjunktiv II od »sein«: »wäre … nicht denkbar«."),
                (["arbeiten", "tun", "machen"], "C", "»auf etwas aufmerksam machen« (opozoriti na)."),
            ], (["auf", "am", "in"], "A"),
               navodilo="Lesen Sie den Text und markieren Sie die richtige Antwort (A, B oder C). Nur eine Antwort ist richtig."),
            WB("Warum billige Kleidung einen hohen Preis hat", [
                ("Schade", "schaden", "Glagol z dajalnikom: »Wir schaden … der Umwelt«; »schädigen« ni sprejet."),
                ("teilen", "Teil", "»Ein großer Teil unserer Kleidung«."),
                ("herstellen", "Hersteller", "Osebe, ki plačujejo šivilje: »die Hersteller«."),
                ("brauchen", "gebrauchte", "Pridevnik: »die gebrauchte Kleidung« (rabljena)."),
                ("wichtig", "wichtigste", "Presežnik: »der wichtigste Rohstoff«."),
            ], ("anbieten", "Angebote"), navodilo="Lesen Sie den Text und ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
        ],
    },
    2: {
        "A": [ESSI],
        "B": [
            RF("Tetra Pak", [
                ("Im Jahr 1920 setzte Ruben Rausing in den USA mit dem Studium fort.", "R", "»ging nach seinem Studium im Jahr 1920 in die USA …, um weiter zu studieren«."),
                ("In den Geschäften New Yorks wurden die Kunden von Verkäufern bedient.", "F", "»Die New Yorker bedienten sich selbst!«"),
                ("Rausing entwickelte in den USA ein neues System zum Verpacken.", "F", "Sistem je razvil »zurück in Schweden«."),
                ("Das Verpacken funktionierte ähnlich wie das Würstchenmachen.", "R", "Stroj je cev z mlekom prevezal »genau wie beim Würstchendrehen«."),
                ("Die Entwicklung der Maschine für das Verpacken dauerte 10 Jahre.", "R", "Predstavili so jo »nach zehn Jahren Entwicklung«."),
                ("In den 1960er Jahren änderte man dem Tetra Pak seine Form.", "R", "»Ende der 1960er Jahre kam der rechteckige Tetra Pak auf den Markt«."),
                ("Trotz der Erfindung des Tetra Paks bekam Rausing dafür nicht viel Geld.", "F", "»Ihren Erfinder, Ruben Rausing, hat der Tetra Pak reich gemacht.«"),
            ], ("Ruben Rausing war ein Unternehmer aus Schweden.", "R"),
               navodilo="Markieren Sie in der Tabelle, ob folgende Behauptungen richtig (R) oder falsch (F) sind."),
        ],
    },
    3: [
        PIS("Informelles Schreiben (E-Mail)", "Sie werden in Deutschland studieren und möchten in einer studentischen Wohngemeinschaft wohnen. "
            "Schreiben Sie Ihren künftigen Mitbewohnern und Mitbewohnerinnen eine E-Mail, in der Sie:\n\nIhr Name ist Vasja Kranjc. "
            "Vergessen Sie bitte nicht Anrede und Gruß. (Von: vasja.kranjc@email.si, An: neuewg@email.de, Betreff: ___)", [
            "sich vorstellen und über Ihre Hobbys berichten,", "den Grund für das Leben in einer Wohngemeinschaft erklären und",
            "beschreiben, wie Sie sich ein gutes Zusammenleben vorstellen.",
        ], "120–150", [
            "## Zgradba neformalnega e-sporočila",
            ("Zadeva (Betreff), npr. »Neue Mitbewohnerin aus Slowenien«.", "Brez zadeve izgubiš točke pri obliki."),
            ("Nagovor: »Hallo zusammen,« ali »Liebe zukünftige Mitbewohner,«.", "Tikanje (ihr/euch), sproščen slog."),
            ("1. iztočnica: kdo si, kaj boš študiral, hobiji.", "Sedanjik, kratke žive povedi."),
            ("2. iztočnica: zakaj stanovanjska skupnost (družba, nižji stroški, učenje jezika).", "»Ich möchte in einer WG wohnen, weil …«"),
            ("3. iztočnica: dobro sobivanje (dogovor o čiščenju, skupna kuhinja, tišina, skupni večeri).", "»Ich finde es wichtig, dass …«; »Wir könnten …«"),
            ("Pozdrav: »Bis bald! Liebe Grüße, Vasja«.", "120–150 besed."),
        ], 18),
        AUF("Schreiben Sie einen Aufsatz zu einem der beiden Themen. Unterstreichen Sie das gewählte Thema. Drücken Sie Ihre eigene Meinung aus "
            "und führen Sie möglichst viele Beispiele bzw. Argumente an.",
            ["Thema 1: Smartphones – Gefahr oder Lebensretter?", "Thema 2: Kann man den Klimawandel überhaupt noch rückgängig machen?"], "220–250", [
            "## Načrt",
            ("Uvod: tema in stališče.", "Naslov teme podčrtaj."),
            ("1. tema: pametni telefon kot pomoč (klic v sili, zemljevidi, zdravstvene aplikacije) in kot nevarnost (zasvojenost, nesreče v prometu, zasebnost).",
             "Tehtanje za in proti, sklep z lastnim mnenjem."),
            ("2. tema: ali je podnebne spremembe še mogoče obrniti: ukrepi držav, tehnologija, osebne odločitve; kaj je realno.", "Primeri iz Slovenije in sveta."),
            ("Jedro: 2–3 odstavki z argumenti in primeri; povezovalci.", "Zahtevnejše strukture."),
            ("Sklep: stališče z drugimi besedami.", "220–250 besed."),
        ], 19),
    ],
}

VR = {
    1: {
        "A": [
            RF("Endlich weg von allem", [
                ("Torgeby fand Zuflucht in einem Haus außerhalb der Siedlung.", "F", "Živel je v tipiju iz vej in kož, ne v hiši."),
                ("Das Buch „Unter freiem Himmel“ ist ein typisches Buch, das das Überleben im Wildnis schildert.", "F",
                 "Od drugih avtorjev se loči, ker ne govori o junaštvih in »Survival«, temveč o strahovih in slabostih."),
                ("Die Jahre vor dem Wald waren für Torgeby vor allem psychisch anstrengend.", "R", "Mati bolna, z očetom ni mogel govoriti, trener mu je očital mentalno nezrelost; doživel je zlom."),
                ("Torgeby lebte im Wald ausschließlich von Nahrungsmitteln, die er in der Natur fand.", "F", "Ko mu je zmanjkalo hrane, je delal priložnostna dela in kupil zaloge."),
                ("Auch heute lebt Torgeby mit seiner Familie sehr naturnah und einfach.", "R", "»Die Familie lebt ein einfaches, naturnahes Leben.«"),
                ("Torgeby hat heute einen festen Job, um seine Familie zu versorgen.", "F", "Živi od predavanj in delavnic, vmes dela kot tesar in šiva spalne vreče."),
            ], ("Torgeby versuchte nach dem Ende seiner Karriere im Leistungssport, zur Tradition seiner Familie zurückzukehren.", "F"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            FR("Deutschland 2050", [
                ("Worauf gründeten Reimer und Staud die Voraussagen für die Zukunft in ihrem Buch?", "Auf den Erkenntnissen vieler Experten aus der Wissenschaft und Praxis.",
                 "Obiskala sta več sto strokovnjakov »und deren Erkenntnisse … umgesetzt«."),
                ("Was könnte den Ostseeurlaub in 2050 verderben?", "Lebensgefährliche Bakterien.", "Baltik bi lahko bil poleti »überschwemmt … von lebensgefährlichen Bakterien«. »Überschwemmungen« ni pravilno."),
                ("Welche Absicht hatten Reimer und Staud mit ihrem anderen gemeinsamen Buch?", "Sie wollten zeigen, wie man die Emissionen in Deutschland bis 2020 halbieren könnte.",
                 "Knjiga »Wir Klimaretter« (2007)."),
                ("Warum könnten Dürren unsere Wasserversorgung gefährden?", "Weil unsere Wasserversorgung zu 70 Prozent auf Grundwasser basiert.",
                 "»Unsere Wasserversorgung basiert aber zu 70 Prozent auf Grundwasser.«"),
                ("Welche zwei Kriterien haben die Wissenschaftler bei der Ankündigung des Artensterbens untersucht?", "Die Lebensbedingungen und die Klimaverhältnisse.",
                 "Raziskali so »die Lebensbedingungen von 30 000 … Arten … sowie die Klimaverhältnisse«. Temperaturni prag ni bil predmet raziskave."),
                ("Wie passen sich Pflanzen und Tiere an die Temperaturveränderungen an?", "Sie versuchen, in kältere Regionen zu kommen.",
                 "Življenjski prostori se premikajo »17 Kilometer pro Jahrzehnt in Richtung Pole«."),
            ], ("Welche Einstellung hat man zu dem Klimawandel und seinen Folgen?", "Dass sie irgendwo weit weg passieren."),
               navodilo="Beantworten Sie kurz die Fragen. Die richtigen Informationen finden Sie nur im Text."),
            ERG("Deutschland 2050", [
                ("Im Vergleich zu ihrem anderen gemeinsamen Buch haben Reimer und Staud im Buch „Deutschland 2050“ die Auswirkungen ___ gezeigt.",
                 "des Klimawandels / der Klimaveränderung", "»Statt zu fragen, was man tun müsste, zeigen sie, was passieren wird.«"),
                ("Die Temperaturschwelle bezeichnet die Temperaturgrenze, bis zu der ___.", "sich Tierarten anpassen können / Tierarten überleben können",
                 "Nad pragom »die Spezies sich nicht mehr anpassen kann«."),
                ("Es wird vorausgesagt, dass schon in wenigen Jahren wegen steigender Temperaturen zahlreiche Tierarten in ___ aussterben werden.", "tropischen Ozeanen",
                 "»vor 2030 ein abruptes Massensterben in den tropischen Ozeanen«. Samo »Ozeanen« ali »Küste Israels« ni sprejeto."),
                ("Die Brockenanemone ist zwar geschützt, trotzdem kündigt man ihr Aussterben an, weil sie ___.",
                 "ihren Lebensraum verliert / auf ihren letzten paar Hektar gefangen ist / die Hitze nicht überstehen wird", "Umaknila se je že na vrh gore in višje ne more."),
                ("Das Leben in deutschen Großstädten wird unangenehm sein, weil ___ für kälteres Klima geschaffen wurde.", "die Architektur / die Gebäude dort",
                 "Mesta na jugu imajo arhitekturo, ki je »anders an Hitze angepasst … als die unsere«."),
                ("Obwohl der Mensch sehr anpassungsfähig ist, kann man schon jetzt sehen, dass Hitze für Menschen sogar ___ sein kann.", "tödlich / lebensgefährlich",
                 "»Tausende Hitzetote« v vročem poletju. »schlecht« ali »ungemütlich« je preblago."),
            ], ("Wegen steigender Temperaturen soll man in der Zukunft ___ kaufen.", "keine Dachgeschosswohnung")),
        ],
        "B": [
            LU("Deutsche Wörter auf Weltreise", [
                ("aus", "»Begriffe aus dem Englischen«."),
                ("in", "»ihren Weg in fremde Sprachen finden« (kam? tožilnik). »durch« ni pravilno."),
                ("dafür", "»Gründe dafür, dass …«."),
                ("werden", "»umgangssprachlich werden« (postanejo pogovorne)."),
                ("kein", "»für die es einfach kein Synonym … gibt«."),
            ], "zu"),
            UM("Wie Astrid Lindgren die Welt veränderte", [
                ("das mit ihrem Äffchen und dem Pferd allein lebende Mädchen Pippi", "So entstand das Mädchen Pippi, ___.",
                 "das mit ihrem Äffchen und dem Pferd allein lebte / das mit ihrem Äffchen und dem Pferd allein lebt",
                 "Razširjeni prilastek z deležnikom I razvežeš v oziralni odvisnik; zaimek »das« se ujema z »das Mädchen«."),
                ("Pippi ist das stärkste Mädchen der Welt, deshalb trägt sie das Pferd einfach auf die Veranda.", "___",
                 "Weil Pippi das stärkste Mädchen der Welt ist, trägt sie das Pferd einfach auf die Veranda. / Pippi trägt das Pferd einfach auf die Veranda, denn sie ist das stärkste Mädchen der Welt.",
                 "Posledico z »deshalb« preoblikuješ v vzrok (»weil/da« ali »denn«)."),
                ("um sich für Menschen- und Tierrechte einzusetzen", "Ihren Erfolg als Schriftstellerin nutzte sie zu Lebzeiten, ___.",
                 "indem sie sich für Menschen- und Tierrechte einsetzte / damit sie sich für Menschen- und Tierrechte einsetzte",
                 "Nedoločniško zvezo »um … zu« zamenjaš z odvisnikom; glagol na koncu."),
                ("Jährlich wird Astrid Lindgren … immer noch geehrt.", "___",
                 "Jährlich ehrt man Astrid Lindgren im Rahmen eines Gedenktages sowie eines schwedischen Preises immer noch.",
                 "Trpnik spremeniš v tvornik z nedoločnim osebkom »man«."),
                ("Im Alter von 94 Jahren", "___, verstarb die Schwedin in ihrer Stockholmer Wohnung.", "Als sie 94 Jahre alt war",
                 "Predložno zvezo razvežeš v časovni odvisnik z »als« (enkraten dogodek v preteklosti)."),
            ], ("denn ihre Tochter Karin lag krank im Bett und dachte sich den Namen Pippi Langstrumpf aus",
                "… weil ihre Tochter Karin krank im Bett lag und sich den Namen Pippi Langstrumpf ausdachte."),
               navodilo="Lesen Sie den Text und formen Sie die unterstrichenen Satzteile um."),
            WB("Neue Dinosaurier-Art entdeckt", [
                ("trocken", "trockenste", "Presežnik: »die trockenste Wüste der Welt«."),
                ("Ernährung", "ernährte", "Preteklik: »der Dinosaurier ernährte sich von Pflanzen«; sedanjik ni sprejet."),
                ("forschen", "Forscher / Forschenden", "Osebe v množini po »Die«."),
                ("Gruppe der Bevölkerung", "Bevölkerungsgruppe", "Zloženka: »der einheimischen Bevölkerungsgruppe«."),
                ("lang", "Länge", "»mit einer Länge von gut sechs Metern«."),
                ("anfangen", "Anfang", "»Anfang der Neunzigerjahre« (na začetku)."),
                ("bisher", "bisherigen", "Pridevnik: »nach den bisherigen Untersuchungen«."),
                ("Welt der Pflanzen", "Pflanzenwelt", "Zloženka: »zur heutigen Pflanzenwelt«."),
                ("Grenze", "grenzt", "Glagol »grenzen an«: »Im Osten grenzt sie an die Anden«."),
                ("Verhinderung", "verhindert", "Glagol: »verhindert der kalte Humboldtstrom, dass …«."),
            ], ("nicht bekannt", "unbekannten"), navodilo="Lesen Sie den Text und ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
        ],
    },
    2: {
        "A": [ESSI],
        "B": [
            MC("Tetra Pak", [
                ("Ruben Rausing war", ["ein Unternehmer aus Schweden.", "ein Koch aus Schweden.", "ein Verkäufer aus Schweden."], "A", "»der schwedische Unternehmer Ruben Rausing«."),
                ("Ruben Rausing ging im Jahr 1920 in die USA, um dort", ["Ware zu verkaufen.", "das Studium fortzusetzen.", "eine Arbeit zu finden."], "B", "»um weiter zu studieren«."),
                ("In New Yorks Einkaufsläden", ["verkaufte man ausschließlich lose Ware.", "wurden Verkäuferinnen Tante Emma genannt.", "bedienten sich die Kunden selbst."], "C",
                 "»Die New Yorker bedienten sich selbst!«"),
                ("Das Problem beim Milchverpacken war, dass die Milch", ["zu sehr schäumte.", "schnell verdarb.", "keine Luftblasen enthielt."], "A", "Mleko je »wie wild« penilo."),
                ("Die Art und Weise, wie die Milch in Packungen eingefüllt wurde,", ["war Erik Wallbergs Idee.", "ähnelte der Produktion von Würstchen.", "benötigte viel Zeit."], "B",
                 "Zamisel je prišla od izdelovanja klobas; Wallberg je le razvil stroj."),
                ("Die Entwicklung des Verpackungssystems dauerte", ["18 Jahre.", "51 Jahre.", "10 Jahre."], "C", "»nach zehn Jahren Entwicklung« (18. 5. 1951 je datum predstavitve)."),
                ("Ende der 1960er Jahre", ["kam der antiseptische Tetra Pak auf den Markt.", "stellte Rubens seine Erfindung der Öffentlichkeit dar.", "wurde der Tetra Pak in Schweden bekannt."], "A",
                 "Pravokotni, antiseptični Tetra Brik Aseptic."),
            ], ("Vor dem 20. Jahrhundert wurde die Ware in den Geschäften", ["verpackt verkauft.", "nur unverpackt verkauft.", "sowohl verpackt als auch unverpackt verkauft."], "B"),
               navodilo="Hören Sie den Text und markieren Sie die richtige Antwort (A, B oder C). Nur eine Antwort ist richtig."),
        ],
    },
    3: [
        PIS("Bewerbungsschreiben", "Sie möchten an der Humboldt-Universität in Berlin studieren. Verfassen Sie ein Bewerbungsschreiben, in dem Sie:\n\n"
            "Ihr Name ist Vasja Kranjc. Vergessen Sie bitte nicht Anrede und Gruß.", [
            "sich kurz vorstellen,", "Ihre Leidenschaft für das ausgewählte Studium darstellen,", "Ihr Interesse an dieser Universität erklären,",
            "Ihre beruflichen Ziele kurz skizzieren und", "über Ihre Deutschkenntnisse berichten.",
        ], "150–180", [
            "## Zgradba prošnje",
            ("Zadeva: »Bewerbung um einen Studienplatz im Fach …«; nagovor »Sehr geehrte Damen und Herren,«.", "Uradni slog, vikanje."),
            ("1. in 2. iztočnica: kratka predstavitev in navdušenje nad izbranim študijem (izkušnje, tekmovanja, projekti).", "»Schon seit meiner Kindheit interessiere ich mich für …«"),
            ("3. iztočnica: zakaj ravno Humboldtova univerza (ugled, program, Berlin).", "Konkretni razlogi."),
            ("4. iztočnica: poklicni cilji.", "Prihodnjik ali »Ich möchte später …«."),
            ("5. iztočnica: znanje nemščine (leta učenja, certifikat, izmenjava).", "Brez pretiravanja."),
            ("Zaključek: »Über eine positive Antwort würde ich mich sehr freuen. Mit freundlichen Grüßen, Vasja Kranjc«.", "150–180 besed."),
        ], 18),
        AUF("Schreiben Sie einen Aufsatz zu einem der beiden Themen. Unterstreichen Sie das gewählte Thema.", [
            "Thema 1: Das Verhältnis zwischen Kindern und Erwachsenen im Roman „Das Mädchen mit dem Fingerhut“",
            "Thema 2: „Er nahm die Hand des Kindes und steckte den Fingerhut auf den Daumen mit dem Pflaster und drückte ihn fest. "
            "Das Kind verbarg den Daumen und den Fingerhut in der Faust.“ (S. 39)",
        ], "250–300", [
            "## Načrt",
            ("Uvod: avtor, delo, izbrana tema in teza.", "Brez obnove celotne zgodbe."),
            ("1. tema: odrasli kot nevarnost ali pomoč (»stric«, prodajalka, policija, bolnišnica, rejniki) in otroci, ki si morajo pomagati sami.",
             "Primerjaj vsaj dve srečanji z odraslimi."),
            ("2. tema: prizor z naprstnikom: kdo ga da Yizi, zakaj je zanjo pomemben (spomin, varnost, identiteta) in kaj simbolizira.", "Citat postavi v sobesedilo."),
            ("Jedro: 2–3 odstavki z dokazi iz romana.", "Zahtevnejše strukture."),
            ("Sklep: lastno vrednotenje.", "250–300 besed."),
        ], 21, delo="Michael Köhlmeier: „Das Mädchen mit dem Fingerhut“"),
    ],
}
