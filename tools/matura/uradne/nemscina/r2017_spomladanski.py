# Nemščina, spomladanski rok 2017 (M171-251-1-1/2/3 osnovna, M171-252-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M171-251-1-4; razlage so naše. Transkripcij posnetkov RIC za ta rok ni objavil,
# zato razlage pri poli 2 izhajajo iz ključa in nalog.
LETO, ROK = 2017, "spomladanski"
DATUM = "ponedeljek, 5. junij 2017"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m171-251-1-1/2017101014412337/?m=1507639278", 2: "https://www.ric.si/mma/m171-251-1-2/2017101014412407/?m=1507639278", 3: "https://www.ric.si/mma/m171-251-1-3/2017101014412541/?m=1507639280"},
    "VR": {1: "https://www.ric.si/mma/m171-252-1-1/2017101014412791/?m=1507639282", 2: "https://www.ric.si/mma/m171-252-1-2/2017101014412833/?m=1507639283", 3: "https://www.ric.si/mma/m171-252-1-3/2017101014412974/?m=1507639283"},
    "ocenjevanje": "https://www.ric.si/mma/m171-251-1-4/2017101014412633/?m=1507639281",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2017102414275908",
}
TOCKE = {("OR", 1): 43, ("OR", 2): 12, ("OR", 3): 30, ("VR", 1): 43, ("VR", 2): 12, ("VR", 3): 30}

VIRI = {
    "Der Wille zur Liebe": ("Nach: Presse und Sprache, 6/2015", "Članek o tem, da je razumna ljubezen lahko trdnejša od romantične zaljubljenosti."),
    "Die Begeisterung für Fenster": ("Nach: Deutsch Perfekt, 1/2015", "Šaljiv odlomek Hatice Akyün o očetu, ki obožuje dvojno zastekljena okna in trgovine z orodjem."),
    "Schauspielerin genervt von Smartphones": ("Nach: baeren-blatt.de, 2015", "Kratka novica o igralki Kate Winslet in fotografiranju s telefoni. Besede v oklepajih so ob vrzelih."),
    "Macht uns das Wetter krank?": ("Nach: dw.com, 2016", "Kratko besedilo o vremenski občutljivosti. Besedilo z vrzelmi."),
    "Ab ins Ausland?": ("Nach: nach-dem-abitur.de, 2016", "Izkušnja maturantke, ki je po maturi delala na Madžarskem. Za vsako vrzel izbereš eno od štirih možnosti."),
    "Nachrichten aktuell": ("Nach: Deutsch Perfekt, 1–3/2015", "Sedem kratkih gospodarskih in političnih novic iz nemško govorečih držav."),
    "Höhere Steuern für ungesunde Lebensmittel?": ("Nach: Deutsch Perfekt, 11/2014", "Dve mnenji, za in proti davku na nezdravo hrano."),
    "Hausaufgabenforschung": ("Nach: faz.net, 2016", "Kratko besedilo o raziskavi, ali pomoč staršev pri domačih nalogah koristi. Besedilo z vrzelmi."),
    "Kinder und Smartphones": ("Nach: faz.net, 2015", "Besedilo o raziskavi rabe pametnih telefonov pri otrocih. Besede v oklepajih so ob vrzelih."),
    "Wenn Kontrollgeräte krank machen": ("Nach: sueddeutsche.de, 2015", "Novica o novih letaliških napravah, zaradi katerih so zbolevali zaposleni; podčrtane dele je treba preoblikovati."),
    "Ein Ozeanriese vom Land": ("Slušni posnetek RIC", "Prispevek o ladjedelnici Meyer-Werft v Papenburgu, ki gradi križarke."),
    "Der Tod von Romy Schneider": ("Slušni posnetek RIC", "Prispevek o življenju in smrti igralke Romy Schneider."),
}

WERFT = ERG("Ein Ozeanriese vom Land", [
    ("Die platte Landschaft ergänzt der Fluss Ems mit zahlreichen ___.", "Wasserkanälen", "Dajalnik množine po »mit«."),
    ("Die kleine Stadt Papenburg ist die ___ Seehafenstadt in Deutschland.", "südlichste / südliche", "Presežnik: najjužnejše pristaniško mesto."),
    ("Die Meyer-Werft produziert nur ___ sehr anspruchsvolle Schiffe.", "technologisch / technisch", "Prislov pred pridevnikom: tehnološko zahtevne ladje. »große« ni sprejeto."),
    ("Für viele Leute aus dieser Region ist das Unternehmen der bedeutendste ___.", "Arbeitgeber", "Podjetje je največji delodajalec. »Arbeitsplatz« ali »Firma« nista sprejeta."),
    ("Am Bau der größten Schiffe sind manchmal sogar ___ Menschen beteiligt.", "16 000", "Število iz posnetka; »60 000« ali »sehr viele« ni sprejeto."),
    ("Die Meyer-Werft ist besser als die Konkurrenz, weil sie ___ ist.", "innovativ", "»schnell« ali »anders« ni sprejeto."),
], ("Die größte Schiffsbauhalle befindet sich im ___ Deutschlands.", "Norden"), navodilo="Ergänzen Sie sinngemäß.")

OR = {
    1: {
        "A": [
            RF("Der Wille zur Liebe", [
                ("Sarah ist von Anfang an fasziniert davon, wie gut Felix aussieht.", "F", "»Optisch ist er nicht ihr Typ.«"),
                ("Felix lässt seine Gefühle für Sarah nicht gleich erkennen.", "R", "Svoje zanimanje pokaže šele »irgendwann« po več tednih skupnega dela."),
                ("Bald nachdem sie ein Paar werden, beginnen die ersten Probleme.", "F", "»es ist unkompliziert mit ihm«; Sarah je zelo srečna."),
                ("Ingrid Strobel meint, dass eine stabile Partnerschaft die große Liebe braucht.", "F", "»Eine warmherzige Zuneigung reicht … völlig aus.«"),
                ("Für die „Streitschrift für mehr Realismus in der Liebe“ zeigte man viel Interesse.", "R", "Knjiga je bila »viel diskutiert«."),
                ("Wer sagt, dass die große Liebe zu einer neuen Religion wurde, übertreibt.", "F", "FAZ jo imenuje »Pseudoreligion« – »was nicht übertrieben ist«."),
            ], ("Nicole Erdmann sieht nur einen richtigen Weg zum Beziehungsglück.", "F"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            FR("Die Begeisterung für Fenster", [
                ("Was haben der Vater der Autorin und die Bundeskanzlerin gemeinsam?", "Die Liebe zu doppelverglasten Fenstern.",
                 "Merklova pravi, da nobena država ne zna graditi tako lepih oken. »Sie sind aus Deutschland« ni sprejeto."),
                ("Wie waren die Vorhänge an den Fenstern?", "Schwer und dekorativ.", "»mit schweren, dekorativen Stoffen«; navesti moraš obe besedi."),
                ("Welchen Wunsch des Vaters konnten die Kinder nur schwer verstehen?", "Ein Haus in der Türkei.", "»Wenn wir erst ein Haus in der Türkei haben …«"),
                ("Was haben die Deutschen und die Türken gemeinsam?", "Sie sind leidenschaftliche Handwerker.", "»Eine der größten Schnittmengen«."),
                ("Warum wünschte sich der Vater einen Schwiegersohn mit Vorliebe für Technik?", "Er könnte ihm bei Reparaturen helfen.",
                 "»der ihm bei Reparaturen zur Hand gehen könnte«. Samo »Es ist praktisch« ni sprejeto."),
                ("Was hätte nach Meinung der Autorin ihre Kindheit verbessern können?", "Baumärkte.", "»wenn es die Baumärkte schon früher gegeben hätte«."),
            ], ("Was ist Hatice Akyün von Beruf?", "Freie Journalistin und Schriftstellerin."),
               navodilo="Beantworten Sie kurz die folgenden Fragen. Die richtigen Lösungen finden Sie nur im Text."),
            ERG("Die Begeisterung für Fenster", [
                ("Der Vater wollte die Besucher von der ___ der Doppelglasfenster überzeugen.", "Qualität / Spitzenqualität", "»seiner Demonstration für die Spitzenqualität«."),
                ("Als der Vater die Fenster öffnete und schloss, hörten die Besucher ___.", "nichts / nix", "»Nix hörst du.« »nicht« ni sprejeto."),
                ("Als die Kinder klein waren, träumten sie von ___.", "einem richtigen Badezimmer / einem Badezimmer", "Namesto provizorične prhe."),
                ("Der Vater war nie sicher, ob sich die Ausbesserungen am Haus ___ würden.", "lohnen", "»ob es sich noch lohnen würde«."),
                ("In den Baumärkten kommunizierte der Vater sowohl auf Türkisch als auch ___.", "mit Händen und Lauten", "Navesti moraš roke in glasove. »Deutsch« ni sprejeto."),
                ("Die Eltern haben das Haus, das sie jetzt besitzen, ganz ___.", "erneuert / renoviert / verbessert", "»jede Diele, jede Stromleitung erneuert«."),
            ], ("Die Autorin Hatice Akyün kam ___ nach Deutschland.", "1972"),
               navodilo="Ergänzen Sie die Sätze. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            WB("Schauspielerin genervt von Smartphones", [
                ("Foto", "fotografiert", "Trpnik: »von irgendjemandem fotografiert werden«."),
                ("singen", "Sängern", "Samostalnik za osebo v dajalniku množine."),
                ("genervt", "Nerven", "»jemandem auf die Nerven gehen« (iti na živce)."),
                ("Wut", "wütend", "Pridevnik: »richtig wütend«."),
                ("Klage", "beklagte / klagte / beklagt / klagt", "»sich beklagen« (pritoževati se)."),
            ], ("Hose für Jogging", "Jogginghose"), navodilo="Ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
            LU("Macht uns das Wetter krank?", [
                ("auf", "»reagieren auf«."),
                ("nichts / nicht viel / gar nichts", "»wir merken normalerweise nichts davon«. »nicht« ni sprejeto."),
                ("andere", "Primerjava: »wetterfühliger als andere«."),
                ("fühlen", "»sich erschöpft fühlen«. »haben« ni sprejeto."),
                ("Je", "Dvodelni veznik »je … desto«."),
                ("auf", "»der Einfluss auf«."),
                ("Rolle / Schuld", "»eine Rolle spielen«."),
                ("kann", "»kann sich nicht schnell genug anpassen«; sedanjik."),
                ("für / bei", "»belastend für Menschen«."),
                ("wie", "»Wie kann man sich schützen?«"),
            ], "Es", navodilo="Ergänzen Sie sinngemäß."),
            LMC("Ab ins Ausland?", [
                (["wann", "wenn", "ob", "als"], "D", "Enkratni dogodek v preteklosti: »als«."),
                (["mich", "Sie", "mir", "sie"], "C", "»jemandem etwas vorschlagen« (dajalnik)."),
                (["konnte", "kannte", "gekannt", "gekonnt"], "B", "Preteklik glagola »kennen«."),
                (["ein richtiges", "einen richtigen", "eine richtige", "einem richtigen"], "A", "»das Bild« je srednjega spola: »ein richtiges Bild«."),
                (["meine", "halte", "finde", "mag"], "C", "»Ich finde es toll, …«."),
                (["wegen", "trotz", "aus", "durch"], "B", "Kljub tečaju je znala le malo: »trotz«."),
                (["richtig", "gerecht", "aufrecht", "zurecht"], "D", "»zurechtkommen« (znajti se)."),
                (["verhalten", "behalten", "aushalten", "erhalten"], "A", "»sich verhalten« (vesti se)."),
                (["Augenblick", "Ausdruck", "Eindruck", "Einblick"], "D", "»einen Einblick in den Alltag bekommen« (vpogled)."),
                (["Während", "Währenddessen", "Mittlerweile", "Mitten"], "C", "»Mittlerweile studiere ich Jura« (medtem, zdaj)."),
            ], (["die", "der", "des", "dem"], "B"),
               navodilo="Markieren Sie für jede Lücke den Buchstaben (A, B, C oder D) mit der richtigen Lösung. Nur eine Lösung ist richtig."),
        ],
    },
    2: {
        "A": [WERFT],
        "B": [
            RF("Der Tod von Romy Schneider", [
                ("Man ist überzeugt davon, dass sie Selbstmord beging.", "F", "Uradni vzrok smrti je bila odpoved srca."),
                ("Romy war sowohl süchtig als auch depressiv.", "R", "Bila je odvisna od alkohola in zdravil."),
                ("Nach drei Sissy-Filmen wollte sie noch den Vierten drehen.", "F", "Četrti del je zavrnila."),
                ("Die Scheidung 1963 von Alain Delon hat sie gut überstanden.", "F", "Ključ: F. Leta 1963 se je njeno življenje zaradi ločitve močno spremenilo."),
                ("Ihr Sohn David ist mit 14 Jahren tödlich verunglückt.", "R", "Umrl je v nesreči pri plezanju."),
                ("Romy hat insgesamt in 29 Filmen gespielt.", "F", "Njena kariera je trajala 29 let."),
            ], ("Die Schauspielerin Romy Schneider ist am 29. Mai 1982 gestorben.", "R"), navodilo="Markieren Sie in der Tabelle, ob folgende Behauptungen richtig (R) oder falsch (F) sind."),
        ],
    },
    3: [
        PIS("Antwortmail an das Reisebüro", "Sie sind Manja/Nejc Polič. Sie haben mit Ihren Eltern Urlaub in einem Skisportzentrum in Österreich gemacht. Das Reisebüro erkundigt sich "
            "mit einer E-Mail, wie Ihnen der Urlaub gefallen hat. Schreiben Sie eine Antwortmail an das Reisebüro, in der Sie berichten:\n\n"
            "Vergessen Sie bitte nicht Anrede und Gruß. (An: skizentrum@gmail.at)", [
            "was Sie gut fanden und warum,", "was Sie nicht so gut fanden und warum nicht,", "welche Verbesserungsvorschläge Sie für das Angebot des Skisportzentrums haben.",
        ], "120–150", [
            "## Zgradba odgovora",
            ("Zadeva in nagovor »Sehr geehrte Damen und Herren,«; zahvala za vprašanje.", "Uradni slog."),
            ("1. iztočnica: kaj ti je bilo všeč (proge, hotel, hrana) in zakaj.", "Preteklik in perfekt."),
            ("2. iztočnica: kaj ni bilo dobro (gneča, cene, animacija) in zakaj.", "Vljudno: »leider«."),
            ("3. iztočnica: predlogi za izboljšave.", "Konjunktiv II: »Es wäre schön, wenn …«"),
            ("Pozdrav »Mit freundlichen Grüßen« in ime.", "120–150 besed."),
        ], 12),
        AUF("Schreiben Sie einen Aufsatz zu einem der beiden Themen. Unterstreichen Sie das gewählte Thema. Drücken Sie Ihre eigene Meinung aus "
            "und führen Sie möglichst viele Beispiele bzw. Argumente an.",
            ["Thema 1: Wissenschaft und Technik im Dienst des Menschen", "Thema 2: Hotel Mama oder Selbstständigkeit?"], "220–250", [
            "## Načrt",
            ("Uvod: tema in stališče.", "Naslov teme podčrtaj."),
            ("1. tema: koristi znanosti (medicina, komunikacija, promet) in zlorabe ali nevarnosti.", "Primeri."),
            ("2. tema: življenje pri starših (stroški, udobje) proti samostojnosti (odgovornost, svoboda).", "Pretehtaj obe strani."),
            ("Jedro: 2–3 odstavki z argumenti in primeri; povezovalci.", "Zahtevnejše strukture."),
            ("Sklep: stališče z drugimi besedami.", "220–250 besed."),
        ], 18),
    ],
}

VR = {
    1: {
        "A": [
            ZU("Nachrichten aktuell", {
                "A": "Die Schweiz investiert in Deutschland", "B": "Die Ausfuhr verzeichnet kräftiges Wachstum", "C": "Ein Land vor ernsten Wirtschaftsproblemen",
                "D": "Viele Zuschüsse von reichen Ländern", "E": "Im Kampf gegen die Macht des Staates", "F": "Rekordhoch auf dem Arbeitsmarkt",
                "G": "Keine Jobs für Flüchtlinge", "H": "Trotz Optimismus kein Grund zum Jubeln", "I": "Immer mehr Frauen auf dem Arbeitsmarkt",
            }, [
                ("Text 1 (Aufwertung des Schweizer Franken)", "C", "Ekonomisti svarijo pred gospodarsko krizo v Švici. A je past: o naložbah v Nemčiji ni govora."),
                ("Text 2 (Exportüberschuss)", "B", "Izvoz je dosegel rekord (»Ausfuhr« = izvoz)."),
                ("Text 3 (Länderfinanzausgleich)", "D", "Bogate zvezne dežele plačujejo revnejšim."),
                ("Text 4 (Kirchenasyl)", "E", "Cerkvene občine ščitijo begunce pred izgonom, minister temu nasprotuje. G je past: o službah ni govora."),
                ("Text 5 (YouGov-Umfrage)", "H", "Mladi so optimistični, a manj kot polovica pričakuje boljše življenje od staršev."),
                ("Text 6 (42,6 Millionen Erwerbstätige)", "F", "Rekordno število zaposlenih."),
            ], ("Text 0 (18 Millionen Frauen erwerbstätig)", "I"),
               navodilo="Lesen Sie die Überschriften (A bis H) und entscheiden Sie, welche Überschrift am besten zu welchem Text (1 bis 6) passt. Sie dürfen jede "
                        "Überschrift nur einmal verwenden. Zwei Überschriften sind zu viel."),
            FR("Höhere Steuern für ungesunde Lebensmittel?", [
                ("Wie lange bemüht man sich schon, die Menschen über die Übergewichtsproblematik aufzuklären?", "Seit drei Jahrzehnten.", "»seit drei Jahrzehnten«."),
                ("Wie hoch ist der Anteil der Kosten, die aufgrund der neuen Lebensstilkrankheiten entstehen?", "80 Prozent.", "80 odstotkov vzrokov smrti in zdravstvenih stroškov."),
                ("Womit versucht man in einigen Ländern für die hohen Gesundheitskosten aufzukommen?", "Mit einer Zucker-Fett-Steuer.", "Samo »Mit höheren Steuern« ni sprejeto."),
                ("Welche Folge hatte die Steuereinführung auf den Umsatz der Alcopops?", "Sie sind fast vom Markt verschwunden. / Der Umsatz ist gesunken.",
                 "Pomemben je »fast«; brez njega odgovor ni sprejet."),
                ("Welchen Einfluss hatte die Fettsteuer auf die Übergewichtsproblematik in Dänemark?", "Die Zahl der Übergewichtigen ist nicht gesunken. / Sie hatte keinen Einfluss.",
                 "Vprašanje sprašuje po debelosti, zato »bürokratischer Aufwand« ni sprejet."),
                ("Was unternimmt Bayern gegen die neuen Volkskrankheiten?", "Werbung für mehr Prävention.", "»Statt Strafsteuern … setzt Bayern auf Prävention.«"),
            ], ("Wie viele Deutsche leiden an Diabetes?", "Sechs Millionen."),
               navodilo="Beantworten Sie kurz die folgenden Fragen. Die richtigen Lösungen finden Sie nur im Text."),
            ERG("Höhere Steuern für ungesunde Lebensmittel?", [
                ("Weil Salz gesundheitsschädlich ist, will man in Argentinien den Salzgehalt in ___ verringern.", "Brot / der Brotindustrie / vier Jahren",
                 "Dogovor z industrijo kruha: v štirih letih za 25 odstotkov."),
                ("Die Deutsche Diabetes Gesellschaft setzt sich für eine Steuerveränderung ein, bei der gesunde Lebensmittel ___ werden sollten.", "billiger / günstiger",
                 "»bei gleichzeitiger Verbilligung gesunder Lebensmittel«."),
                ("Wegen der Tabaksteuererhöhung konsumieren Jugendliche um ___ weniger Tabak als früher.", "die Hälfte / 50 Prozent", "Kajenje mladih se je prepolovilo."),
                ("Garlichs meint, die Abschaffung der Fettsteuer in Dänemark war wegen der vorgesehenen ___ nötig.", "Regierungsbildung / Koalitionspartner",
                 "Novi koalicijski partner je to postavil za pogoj."),
                ("Nach Melanie Huml erhöhten sich aufgrund der Strafsteuer auf Lebensmittel die Kosten für ___.", "Bürokratie / den bürokratischen Aufwand", "»dafür der bürokratische Aufwand höher«."),
                ("Die EU möchte eine einheitliche ___ auf Lebensmitteln einführen.", "Kennzeichnung", "Poenotenje označevanja pakiranih živil."),
            ], ("Die Übergewichtsepidemie nimmt nicht nur weltweit, sondern auch in ___ zu.", "Deutschland"),
               navodilo="Ergänzen Sie die Sätze. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LU("Hausaufgabenforschung", [
                ("führt / beiträgt", "»zu besseren Ergebnissen führen«."),
                ("die", "Oziralni zaimek v imenovalniku množine: »bei denen, die sie selbstständig machten«."),
                ("veröffentlicht / publiziert / vorgestellt", "Trpnik: »wurden … veröffentlicht«."),
                ("scheint", "»Besonders günstig scheint … zu sein«."),
                ("ob", "»entscheiden, ob …«."),
            ], "am", navodilo="Ergänzen Sie sinngemäß."),
            WB("Kinder und Smartphones", [
                ("greifen", "Griff", "»der Griff zum Smartphone«."),
                ("begleiten", "Begleiter", "»zum ständigen digitalen Begleiter«."),
                ("zugehen", "Zugang", "»einen mobilen Zugang zum Internet«."),
                ("ausschließen", "ausgeschlossen", "»fühlt sich ausgeschlossen«."),
                ("mischen", "gemischten", "»mit gemischten Gefühlen« (dajalnik množine)."),
                ("versuchen", "Versuchung", "»die ständige digitale Versuchung« (skušnjava)."),
                ("repräsentieren", "repräsentativ", "Pridevnik."),
                ("Ablenkung", "abgelenkt", "Trpnik: »abgelenkt zu werden«."),
                ("Person", "persönliche", "»persönliche Daten«."),
                ("fremd", "Fremden", "Posamostaljen pridevnik: »von Fremden«."),
            ], ("folgen", "Folgen"), navodilo="Ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
            UM("Wenn Kontrollgeräte krank machen", [
                ("Seit Einführung der neuen Sprengstoffsuchgeräte", "___ sind deutlich mehr Mitarbeiter erkrankt als bisher bekannt.",
                 "Seit die neuen Sprengstoffsuchgeräte eingeführt wurden, / Seitdem man die neuen Sprengstoffsuchgeräte eingeführt hat,",
                 "Predložno zvezo razvežeš v časovni odvisnik s »seit(dem)«."),
                ("Die neuen Kontrollgeräte sind seit 24. August im Einsatz.", "Die neuen Kontrollgeräte ___ seit 24. August ___.", "werden … eingesetzt / sind … eingesetzt",
                 "»im Einsatz sein« nadomestiš z glagolom »einsetzen« v trpniku."),
                ("ist allerdings nicht nachprüfbar", "Ob alle Erkrankungen auf die Kontrollgeräte zurückzuführen sind, ___ allerdings nicht ___.",
                 "kann man … nachprüfen / kann … nachgeprüft werden / lässt sich … nachprüfen", "Pridevnik na »-bar« izraziš z »können« ali »sich lassen«."),
                ("dass sie die Probleme zu lange heruntergespielt haben", "Verdi wirft den Verantwortlichen vor, ___.", "die Probleme zu lange heruntergespielt zu haben",
                 "Odvisnik z »dass« skrčiš v preteklo nedoločniško zvezo."),
                ("wurden die Geräte abgeschaltet", "Erst eine Woche später, … ___ die Geräte ___.", "schaltete man … ab / hat man … abgeschaltet",
                 "Trpnik spremeniš v tvornik z »man«."),
            ], ("Die Gewerkschaft Verdi macht auf die Probleme mit den neuen Kontrollgeräten aufmerksam.",
                "Die Gewerkschaft Verdi macht darauf aufmerksam, dass es Probleme mit den neuen Kontrollgeräten gibt."),
               navodilo="Formen Sie die unterstrichenen Sätze bzw. Satzteile um."),
        ],
    },
    2: {
        "A": [WERFT],
        "B": [
            FR("Der Tod von Romy Schneider", [
                ("Welche Süchte hatte die Schauspielerin?", "Alkohol- und Medikamentensucht.", "Navesti moraš alkohol in zdravila; »Drogen« ni sprejeto."),
                ("Was ist mit dem geplanten vierten Teil der Sissy-Filme passiert?", "Sie hat ihn abgelehnt. / Sie wollte nicht mehr weiterdrehen.", "Četrtega dela ni hotela snemati."),
                ("Wodurch hat sich ihr Leben 1963 geändert?", "Durch die Scheidung.", "Ključ: ločitev."),
                ("Wen spielt sie im Film „Mado“?", "Sich selbst. / Eine gebrochene Frau. / Eine unglückliche Frau.", "Ključ sprejme več opisov vloge."),
                ("Was ist mit ihrem Sohn David passiert?", "Er kam ums Leben. / Er starb beim Klettern.", "Samo »verletzte sich« ni sprejeto, ker je umrl."),
                ("Wie lange dauerte Romys Film-Karriere?", "29 Jahre.", "Ne 29 filmov, ampak 29 let."),
            ], ("Was war der Grund an Romy Schneiders Tod?", "Herzversagen."), navodilo="Antworten Sie kurz."),
        ],
    },
    3: [
        PIS("Leserbrief", "Sie sind Mara/Mare Kojc. In der deutschen Zeitschrift „Der Spiegel“ haben Sie einen Artikel gelesen, der mit folgenden Worten beginnt: "
            "„Wieder im Hotel Mama – Stefan, 32, ist nach dem Studium und vielen Jahren im Ausland zurück zu seinen Eltern nach Suhl gezogen. »Hier ist es ja doch "
            "am schönsten«, sagt er.“ Schreiben Sie an die Redaktion der Zeitung einen Leserbrief.\n\nVergessen Sie bitte nicht Anrede und Gruß.", [
            "Äußern Sie Ihre persönliche Meinung zum Thema, indem Sie ausführlich über Argumente dafür oder dagegen diskutieren",
            "und auch die Ursachen bzw. die Folgen des Problems Hotel Mama beschreiben.",
        ], "150–180", [
            "## Zgradba bralskega pisma",
            ("Zadeva, nagovor in sklic na članek.", "Uradni slog."),
            ("Mnenje z argumenti za (stroški, pomoč staršem) in proti (odvisnost, manj samostojnosti).", "einerseits … andererseits"),
            ("Vzroki (drago stanovanje, negotova služba, udobje) in posledice (pozno osamosvajanje, odnosi v družini).", "»Das führt dazu, dass …«"),
            ("Pozdrav in ime.", "150–180 besed."),
        ], 12),
        AUF("Schreiben Sie einen Aufsatz zum folgenden Thema.", ["Was macht eigentlich der „Rest der Welt“ in der Erzählung „Geld oder Leben“?"], "250–300", [
            "## Načrt",
            ("Uvod: avtorica, delo (Birgit Vanderbeke, „Geld oder Leben“) in teza.", "To leto je bila tema ena sama."),
            ("Jedro: kdo je v pripovedi »Rest der Welt« in kako ga pripovedovalka vidi; kako se ta svet razlikuje od sveta glavnih oseb.",
             "Navezuj se na konkretne prizore iz dela."),
            ("Kaj avtorica s tem pove o denarju in življenju.", "Dokazi iz besedila."),
            ("Sklep: lastno vrednotenje.", "250–300 besed."),
        ], 18, delo="Birgit Vanderbeke: „Geld oder Leben“"),
    ],
}
