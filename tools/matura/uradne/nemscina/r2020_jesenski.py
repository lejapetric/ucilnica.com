# Nemščina, jesenski rok 2020 (M202-251-1-1/2/3 osnovna, M202-252-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M202-251-1-4; razlage so naše. Objavljene pole nimajo naslovnice, zato datum ni naveden.
LETO, ROK = 2020, "jesenski"
DATUM = None
RIC = {
    "OR": {1: "https://www.ric.si/mma/m202-251-1-1-pdf/2021042913072051/?m=1619694440", 2: "https://www.ric.si/mma/m202-251-1-2-pdf/2021042913132988/?m=1619694809", 3: "https://www.ric.si/mma/m202-251-1-3-pdf/2021042913072011/?m=1619694440"},
    "VR": {1: "https://www.ric.si/mma/m202-252-1-1-pdf/2021043004325643/?m=1619749976", 2: "https://www.ric.si/mma/m202-252-1-2-pdf/2021043004325660/?m=1619749976", 3: "https://www.ric.si/mma/m202-252-1-3-pdf/2021042913072040/?m=1619694440"},
    "ocenjevanje": "https://www.ric.si/mma/m202-251-1-4-pdf/2021042913072039/?m=1619694440",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2021042913143404",
}
TOCKE = {("OR", 1): 43, ("OR", 2): 14, ("OR", 3): 37, ("VR", 1): 43, ("VR", 2): 14, ("VR", 3): 39}

VIRI = {
    "Zwei Klavierhäuser mit langer Tradition": ("Nach: Kleine Zeitung, 3. 12. 2017", "Članek o dveh graških družinskih trgovinah s klavirji, Fiedler in Streif."),
    "Konrad Duden – Vater der deutschen Rechtschreibung": ("Nach: Unsere Besten: Die 100 größten Deutschen",
        "Življenjepis Konrada Dudna, učitelja, ki je poenotil nemški pravopis."),
    "Gutes Benehmen ist wieder in!": ("Nach: mittelbayerische.de, 2018", "Novica o pogovoru učencev o lepem vedenju in baronu Knigge. Besedilo z vrzelmi."),
    "Leichtes Sumo": ("Nach: Deutsch Perfekt, September 2016", "Intervju z vitko nemško prvakinjo v sumu. Vrzeli dopolniš z besedami iz okvirja."),
    "Phillipp Lahm": ("Nach: Kindernachrichten", "Kratka novica o koncu kariere nogometaša Philippa Lahma. Besede v oklepajih so ob vrzelih."),
    "Der Turbo-Job": ("Nach: Presse und Sprache, Juli 2018", "Članek o agenciji, ki je uvedla 25-urni delovni teden ob enaki plači, ter o kritikah sindikatov."),
    "Minipackungen erobern den Markt": ("Nach: Presse und Sprache, August 2018", "Članek o vse manjših pakiranjih hrane, njihovih vzrokih in posledicah za okolje."),
    "Schminken im Netz": ("Nach: Kunstzeitung 256/2017", "Kratko besedilo o videih z navodili za ličenje na YouTubu. Besedilo z vrzelmi."),
    "Der wohl mühsamste Schulweg der Welt": ("Nach: spiegel.de, 2018", "Reportaža o družini, ki kot zadnja živi v poplavljeni vasi na Javi; podčrtane dele je treba preoblikovati."),
    "Nachruf auf die Kohle": ("Nach: Der Spiegel 19/2018", "»Osmrtnica« premogu: njegova vloga v industrializaciji in senčne strani. Besede v oklepajih so ob vrzelih."),
    "Die Stadt Idar-Oberstein": ("Nach: dw.com, 2018", "Prispevek o mestu dragih kamnov Idar-Oberstein in njegovem muzeju."),
    "Seikan-Tunnel": ("Nach: dw.com, 2018", "Prispevek o japonskem podmorskem predoru Seikan."),
}

IDAR = ERG("Die Stadt Idar-Oberstein", [
    ("Die Informationen über die Edelsteinproduktion bekommt man in Idar-Oberstein im ___.", "Museum", "»kann das entsprechende Museum besuchen«."),
    ("Die Edelsteine findet man auch in Gegenständen, die man ___ benutzt.", "täglich / jeden Tag", "»können auch täglich benutzt werden«: krožniki, čaše, odpirači."),
    ("Die wertvollen Sachen kann man in einer Villa auf ___ besichtigen.", "vier Etagen", "»Auf vier Etagen sind mehr als 10.000 Objekte … ausgestellt.«"),
    ("Die meisten ausländischen Käufer sind aus Asien und ___.", "dem arabischen Raum", "»vor allem aus Asien und dem arabischen Raum«."),
    ("Von den Ausstellungsstücken hat den höchsten Wert ein ___.", "Kochtopf", "»Das ist der teuerste Kochtopf der Welt« (150.000 evrov)."),
    ("Einige Handwerker suchten nach Steinen sogar in ___.", "Brasilien", "Brezposelni so se izselili v Brazilijo."),
    ("Dort fand man die Edelsteine in den Minen und am ___.", "Flussufer", "»lagen … einfach an Flussufern«."),
], ("In Idar-Oberstein werden seit vielen Jahrhunderten ___ bearbeitet.", "Edelsteine"), navodilo="Ergänzen Sie sinngemäß.")

LESERBRIEF = ("Im Internet haben Sie einen Artikel über die Einführung eines verpflichtenden Berufspraktikums in Gymnasien gelesen. Schreiben Sie einen Leserbrief "
              "für die Online-Zeitung Upps!, in dem Sie:\n\nIhr Name ist Daniela/Daniel Novak. Vergessen Sie bitte nicht Anrede und Gruß. (Von: d.novak@gmail.com, Betreff: ___)")

OR = {
    1: {
        "A": [
            RF("Zwei Klavierhäuser mit langer Tradition", [
                ("Franz Fiedler wurde durch die Erfindung des Klaviers bekannt.", "F", "Bil je glasbenik, učitelj, uglaševalec in prodajalec klavirjev, ne izumitelj."),
                ("Franz Fiedler begleitete musikalisch die Vorstellungen im Theater.", "R", "Igral je »bei Theaterstücken mit Musik«."),
                ("Bösendorfers Instrumente wurden ausschließlich im Geschäft Fiedlers verkauft.", "R", "Dobil je »den exklusiven Handel« z Bösendorferjevimi inštrumenti."),
                ("Albert Fiedler bekam für seinen Geschäftserfolg eine Auszeichnung vom Kaiser.", "R", "Leta 1897 je dobil naziv »k.u.k. Hoflieferant«."),
                ("Beide Betriebe sind heute noch im Familienbesitz.", "R", "Fiedler vodi šesta generacija, Streif brat in sestra Streif."),
                ("Die Firma Streif hat heute ihren Sitz in der Sackstraße.", "F", "Danes sta v ulici Humboldtstraße 1–3."),
            ], ("Graz kann auf eine lange Geschichte der Familienunternehmen bei Klavierhäusern zurückblicken.", "R"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            FR("Konrad Duden – Vater der deutschen Rechtschreibung", [
                ("Worum stritten die Sprachexperten im 19. Jahrhundert?", "Um die richtige Schreibweise.", "»schwelte ein Streit um die rechte Schreibweise«."),
                ("Warum war der akademische Streit für Duden unwichtig?", "Weil er sich für den lebendigen Sprachgebrauch interessierte.",
                 "»Die Schrift ist nicht für die Gelehrten, sondern für das ganze Volk da.«"),
                ("Warum unterbrach Duden sein Studium?", "Aus Geldmangel.", "»Aus Geldmangel unterbrach er das Studium.«"),
                ("Welchen Rat bekam Duden von der Prüfungskommission?", "Er sollte seine Grammatikkenntnisse verbessern.", "Komisija mu je svetovala boljše znanje slovnice."),
                ("Was machte Duden in Italien?", "Er arbeitete als Hauslehrer.", "»arbeitete erneut als Hauslehrer – diesmal im italienischen Genua«."),
                ("Seit wann gibt es in Deutschland eine einheitliche Schreibweise?", "Seit 1902.", "Pravopis je postal obvezen »1902 für alle deutschen Bundesstaaten«."),
            ], ("Warum ist Konrad Duden bekannt?", "Er gilt als Vater der deutschen Rechtschreibung."),
               navodilo="Beantworten Sie kurz die Fragen. Die richtigen Lösungen finden Sie nur im Text."),
            ERG("Konrad Duden – Vater der deutschen Rechtschreibung", [
                ("Im 19. Jahrhundert schrieb man in jedem ___ anders.", "Kleinstaat / Wohnort", "»Jede Institution, jeder deutsche Kleinstaat hatte seine eigene Orthographie.«"),
                ("Nachdem Duden promoviert hatte, fing er mit dem ___ an, das er jedoch nicht beendete.", "Lehramtspraktikum", "»Das an die Promotion anschließende Lehramtspraktikum brach er ab.«"),
                ("Nach der Reichsgründung wollte Duden, dass ___ vereinheitlicht und vereinfacht wird.", "die Schreibweise / die Rechtschreibung",
                 "»strebte Duden nach einheitlicher Schreibweise«."),
                ("In Preußen durften Dudens Regeln nicht angewendet werden, weil ___ dagegen war.", "Reichskanzler Bismarck / Bismarck", "»Es war Reichskanzler Bismarck, der … Widerstand leistete.«"),
                ("Das Wortverzeichnis und die Regeln … wurden nicht nur in den deutschen Bundesstaaten, sondern auch in Österreich-Ungarn und in der Schweiz ___.",
                 "verbindlich / akzeptiert / angenommen", "»Auch Österreich-Ungarn und die Schweiz schlossen sich an.«"),
                ("Duden wollte ___ in seinem Wörterbuch beseitigen und beschäftigte sich damit, bis er starb.", "die Mängel / die Fehler",
                 "»arbeitet an der Beseitigung der Mängel bis zu seinem Tod«."),
            ], ("Wie man schreibt und wie man spricht, ist es notwendig in ___ zu bringen.", "Übereinstimmung"),
               navodilo="Ergänzen Sie die Sätze. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LU("Gutes Benehmen ist wieder in!", [
                ("warum / wieso", "Vprašanje po vzroku: »Aber warum wieder?«"),
                ("den", "»bei den damaligen Adeligen« (dajalnik množine)."),
                ("wie", "»so verhalten, wie es alle wollten«."),
                ("für", "»jemanden für etwas halten« (imeti koga za)."),
                ("es / das", "»kann es den Schülern gut erklären«."),
                ("als", "»als verarmter Adeliger« (kot)."),
                ("schrieb / verfasste / veröffentlichte", "Preteklik: »schrieb 1788 sein … Werk«."),
                ("nahm", "Stalna zveza »sich etwas zu Herzen nehmen«; preteklik."),
                ("deshalb / deswegen / darum", "Posledica: »…, deshalb musste er … wechseln«."),
                ("die", "Oziralni zaimek v tožilniku množine: »Hinweise …, die wir … empfinden«."),
            ], "über"),
            LU("Leichtes Sumo", [
                ("meisten", "»Die meisten denken …« (večina)."),
                ("schauen", "»bei Google schauen« (pogledati)."),
                ("finden", "»alle … finden es interessant«."),
                ("verschiedene", "»verschiedene Gewichtsklassen«."),
                ("dass", "»Es ist nicht so, dass …«."),
                ("werfen", "»Sie werfen Salz in die Arena.«"),
                ("das", "Kazalni zaimek za opisano dejanje: »passiert das nicht«."),
                ("vorher", "»ich habe vorher viel trainiert« (prej)."),
                ("leider", "»kann ich aber leider nicht fahren«."),
                ("Ausbildung", "»meine Ausbildung im Marketing«."),
            ], "Meisterin", navodilo="Lesen Sie den Text und ergänzen Sie die Wörter aus dem Kasten. Sie können jedes angegebene Wort nur einmal verwenden. "
                                     "Einige Wörter sind zu viel. (Kasten: Ausbildung, dass, verschiedene, Meisterin, das, leider, schauen, meistens, werfen, Kurs, "
                                     "bevor, unglücklich, unterschiedlich, meisten, finden, vorher)"),
            WB("Phillipp Lahm", [
                ("fünf", "fünften", "Vrstilni števnik: »zum fünften Mal«."),
                ("sammeln", "Sammlung", "»in seiner Sammlung«."),
                ("vermuten", "vermutlich", "Prislov: »vermutlich« (verjetno)."),
                ("lustig", "Lust", "»Lust haben auf« (imeti veselje do)."),
                ("reichen", "reicht", "»Das reicht erst einmal.«"),
            ], ("Ende", "beendet"), navodilo="Lesen Sie den Text und ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
        ],
    },
    2: {
        "A": [IDAR],
        "B": [
            RF("Seikan-Tunnel", [
                ("Der Bau des Seikan-Tunnels fing 6 Monate später an als der Bau des Eurotunnels.", "F", "Ko so začeli graditi Eurotunnel, je Seikan že pol leta obratoval."),
                ("Für die 780 Meter braucht die Elektrobahn eine Viertelstunde.", "F", "»780 Meter in sieben Minuten«."),
                ("Unter dem Zugangsschacht befindet sich ein Museum.", "F", "Muzej je »über dem Zugangsschacht«."),
                ("Der Teil des Seikan-Tunnels unter dem Meer ist länger als der Eurotunnel.", "F", "Podmorski del (23,3 km) je »deutlich kürzer«."),
                ("Der Boden in Japan ist nicht optimal für den Tunnelbau.", "R", "»Japan ist eigentlich überhaupt nicht zum Tunnelbau geeignet.«"),
                ("Für den Bau des Seikan-Tunnels brauchte man 24 Jahre.", "R", "»das am Ende 24 Jahre dauern sollte«."),
                ("Die Arbeitsumstände waren nicht besonders gut.", "R", "»Aus heutiger Sicht waren die Bedingungen nicht besonders gut.«"),
            ], ("Den Seikan-Tunnel gibt es schon seit 30 Jahren.", "R"), navodilo="Markieren Sie in der Tabelle, ob folgende Behauptungen richtig (R) oder falsch (F) sind."),
        ],
    },
    3: [
        PIS("Leserbrief", LESERBRIEF, ["einige Vorteile und Nachteile schildern und", "Stellung dazu nehmen."], "120–150", [
            "## Zgradba bralskega pisma",
            ("Zadeva in nagovor uredništvu; sklic na članek.", "»Ich habe Ihren Artikel über … gelesen.«"),
            ("1. iztočnica: prednosti obvezne prakse (izkušnje, lažja izbira študija, stiki) in slabosti (manj časa za učenje, neplačano delo).", "Povezovalci: einerseits … andererseits."),
            ("2. iztočnica: tvoje stališče z utemeljitvijo.", "»Ich bin der Meinung, dass …«"),
            ("Pozdrav in ime Daniela/Daniel Novak.", "120–150 besed."),
        ], 18),
        AUF("Schreiben Sie einen Aufsatz zu einem der beiden Themen. Unterstreichen Sie das gewählte Thema. Drücken Sie Ihre eigene Meinung aus "
            "und führen Sie möglichst viele Beispiele bzw. Argumente an.",
            ["Thema 1: „Wir lernen nicht aus Regeln, sondern aus guten Beispielen.“ (Manfred Spitzer)", "Thema 2: Die Zerstörung der Umwelt macht uns zu Flüchtlingen"],
            "220–250", [
            "## Načrt",
            ("Uvod: tema in stališče.", "Naslov teme podčrtaj."),
            ("1. tema: učenje z zgledom (starši, učitelji, vzorniki) proti učenju pravil; primeri iz šole in družine.", "Citat razloži."),
            ("2. tema: podnebni begunci (suše, poplave, dvig morja) in odgovornost razvitih držav.", "Primeri regij."),
            ("Jedro: 2–3 odstavki z argumenti in primeri; povezovalci.", "Zahtevnejše strukture."),
            ("Sklep: stališče z drugimi besedami.", "220–250 besed."),
        ], 19),
    ],
}

VR = {
    1: {
        "A": [
            FR("Der Turbo-Job", [
                ("Wie viel verdienen die Angestellten bei DigitalEnabler seit der Einführung der 25-Stunden-Woche?", "Genauso viel wie früher.", "»dasselbe Gehalt«."),
                ("Was müsste passieren, damit das Konzept der Arbeitszeitverkürzung möglich wäre?", "Roboter müssten viele Jobs übernehmen.",
                 "Ko bodo roboti in programi prevzeli veliko dela. Samo »Computerprogramme« ni sprejeto."),
                ("Welchen Vorteil sieht Rheingans als Arbeitgeber in seinem Modell?", "Die Angestellten machen dieselbe Arbeit schneller.", "»Sie arbeiten nur schneller.«"),
                ("Wodurch optimierte Rheingans den Arbeitsablauf in seiner Firma?", "Alle Zeitfresser wurden abgeschafft und neue Tools eingeführt.",
                 "Ukinil je »Labermeetings« in klepet, uvedel nova orodja."),
                ("Was macht laut Jana Burdach die Umstellung auf die 25-Stunden-Woche schwierig?", "Der steigende Leistungsdruck.", "»Der Leistungsdruck steigt, stressiger ist es schon.«"),
                ("Welche Gefahr sehen die Arbeitnehmervertreter im Rheingans’ Modell?", "Die Vermischung von Arbeits- und Freizeit. / Man arbeitet intensiver und mehr.",
                 "Unger se boji »Intensivierung der Arbeit« in »Vermischung von Arbeits- und Freizeit«."),
            ], ("Womit revolutionierte Lasse Rheingans den Arbeitsalltag?", "Mit der 25-Stunden-Woche."),
               navodilo="Beantworten Sie kurz die Fragen. Die richtigen Lösungen finden Sie nur im Text."),
            RF("Minipackungen erobern den Markt", [
                ("Experten staunen über das zunehmende Angebot an Lebensmitteln in Minipackungen.", "F", "Za Adlwartha to »nicht verwunderlich« ni presenetljivo."),
                ("Der veränderte Lebensstil der Leute hindert den Erfolg der kleinen Verpackungen.", "F", "Nasprotno: samska gospodinjstva in prehrana zunaj doma ga spodbujajo."),
                ("Laut Gerhard Kotschik wird die Mehrheit des Verpackungsmülls von privaten Verbrauchern produziert.", "F", "8,5 od 18,15 milijona ton, torej manj kot polovica."),
                ("Gerhard Kotschik appelliert an die Käufer, ihre Einkaufsgewohnheiten zu verändern.", "R", "Kupci naj se izogibajo odvečni embalaži."),
                ("Die Resultate der Befragung zeigen, dass Verbraucher mit Verpackungen zufrieden sind.", "F", "Mnogi so se pritoževali nad nepotrebno embalažo."),
                ("Tristan Jorde gibt Ratschläge, wie man umweltbewusst einkaufen soll.", "R", "Lastna vrečka, lokalno in nepakirano blago."),
            ], ("Der neue Trend im Einzelhandel ist nicht umweltschonend.", "R"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            ERG("Minipackungen erobern den Markt", [
                ("In Supermärkten werden Lebensmittel in kleineren Verpackungen angeboten, weil es ___ Alleinlebende und Rentner gibt.", "immer mehr",
                 "»die wachsende Zahl von Single-Haushalten und von Senioren«."),
                ("Kleinere Verpackungen entsprechen dem Lebensstil der Leute, die häufig ___ essen.", "außer Haus / nicht zu Hause", "»der Trend zum Außer-Haus-Verzehr«."),
                ("Käufer müssen für kleinere Verpackungen mehr ___.", "bezahlen", "»deutlich mehr pro Liter zu zahlen«."),
                ("Obwohl kleine Verpackungen zu ___ beitragen, weiß man noch nicht genau, wie man dagegen kämpfen soll.", "der Umweltverschmutzung",
                 "Gora odpadne embalaže raste, zakonskih možnosti pa ni."),
                ("Viele Käufer ärgern sich über ___ der Lebensmittel in großen Verpackungen.", "die kleine Menge / die Menge", "»versteckte Preiserhöhungen durch schrumpfende Füllmengen«."),
                ("Man kann Verpackungsmüll vermeiden, indem man Lebensmittel ___ kauft.", "lose / unverpackt / ohne Verpackung", "»zu regionalen und losen Lebensmitteln … greifen«."),
            ], ("Die Käufer werden sich an die kleinen Mengen der Lebensmittel in den Minipackungen noch ___ müssen.", "gewöhnen"),
               navodilo="Ergänzen Sie die Sätze. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LU("Schminken im Netz", [
                ("zu", "»ein … Aussehen zu verleihen« (nedoločnik z »zu«)."),
                ("halten", "»etwas für eine Banalität halten«."),
                ("nach", "»die Frage nach etwas aufwerfen«."),
                ("handelt", "»es handelt sich um« (gre za)."),
                ("Rolle", "»die entscheidende Rolle spielen«."),
            ], "denen"),
            UM("Der wohl mühsamste Schulweg der Welt", [
                ("Bei starkem Wind", "___, dauert es auch schon mal eine ganze Stunde.", "Wenn der Wind stark ist / Wenn starker Wind weht",
                 "Predložno zvezo razvežeš v pogojni odvisnik z »wenn«."),
                ("um zur Mittelschule in der nächstgelegenen Stadt zu kommen", "Dort nimmt die Tochter den Bus, ___.",
                 "damit sie zur Mittelschule in der nächstgelegenen Stadt kommt", "Namerni »um … zu« v odvisnik z »damit« in osebkom »sie«."),
                ("bevor die Flut kam", "Das war in dem Leben ___.", "vor der Flut", "Časovni odvisnik skrčiš v predložno zvezo »vor« + dajalnik."),
                ("Die Bewohner von Senik wurden aufgefordert,", "___ ihre Häuser zu verlassen.", "Die Bewohner von Senik forderte man auf,",
                 "Trpnik spremeniš v tvornik z »man«; »die Bewohner« postane predmet v tožilniku."),
                ("denn für ein neues Haus woanders fehlt der Familie das Geld", "Doch Rokani blieb mit seiner Familie, ___.",
                 "weil der Familie das Geld für ein neues Haus woanders fehlt", "»denn« zamenjaš z »weil«; glagol gre na konec."),
            ], ("Nach dem Vorkochen und Waschen", "Nachdem sie vorgekocht und gewaschen hat, …"),
               navodilo="Lesen Sie den Text und formen Sie die unterstrichenen Satzteile um."),
            WB("Nachruf auf die Kohle", [
                ("Mensch", "Menschheit / Menschen", "»ein Segen für die Menschheit«."),
                ("Erfindung", "erfunden", "Trpnik: »wurde fast alles erfunden, produziert«."),
                ("Komfort", "komfortabel", "»was unser Leben heute komfortabel macht«."),
                ("Herr", "Herrschaft", "»die Herrschaft der Kohle« (vladavina)."),
                ("Pest", "verpestete", "Glagol v pretekliku: »Die Kohle verpestete die Luft«."),
                ("große Stadt", "Großstädten", "Dajalnik množine: »in den Großstädten«."),
                ("gesund", "Gesundheit", "»die Sicht und die Gesundheit«."),
                ("rufen", "Ruf", "»der Ruf der Kohle« (sloves)."),
                ("wohltun", "Wohltäter", "»ein Wohltäter der Menschen« (dobrotnik)."),
                ("Grenze", "begrenzen", "»den Klimawandel zu begrenzen«."),
            ], ("Industrie", "industriellen"), navodilo="Lesen Sie den Text und ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
        ],
    },
    2: {
        "A": [IDAR],
        "B": [
            FR("Seikan-Tunnel", [
                ("Was ist das Besondere an den 23,3 Kilometern?", "Sie sind unter dem Meer.", "»davon 23,3 Kilometer unter dem Meer«."),
                ("Was passiert nach 140 Metern?", "Der Zug hält an.", "»Erst 140 Meter unter dem Meeresspiegel kommt das Gefährt zum Halt.«"),
                ("Was befindet sich über dem Zugangsschacht?", "Ein Museum.", "»das Museum, das über dem Zugangsschacht errichtet wurde«."),
                ("Was ist der wesentliche Unterschied zwischen dem Seikan-Tunnel und dem Eurotunnel?", "Das Gestein.", "»Der wesentliche Unterschied ist aber nicht die Länge, sondern das Gestein.«"),
                ("Wie ist der Meeresboden um den Seikan-Tunnel herum?", "Weich wie Butter.", "»Weich wie Butter sei der Meeresboden.«"),
                ("Wie viele Arbeiter machten beim Tunnelbau mit?", "14 Millionen.", "»die unglaubliche Zahl von 14 Millionen Arbeitern«."),
                ("Was plagte die Arbeiter im Tunnel neben der Hitze und Feuchtigkeit?", "Das Salzwasser.", "»von oben regnete es andauernd Salzwasser«."),
            ], ("Wie lange verbindet schon der Seikan-Tunnel die zwei japanischen Inseln?", "30 Jahre."), navodilo="Antworten Sie kurz."),
        ],
    },
    3: [
        PIS("Leserbrief", LESERBRIEF, [
            "einige Vorteile und Nachteile schildern,", "Stellung dazu nehmen und", "weitere Möglichkeiten angeben, wie man praktische Erfahrungen sammeln könnte.",
        ], "150–180", [
            "## Zgradba bralskega pisma",
            ("Zadeva, nagovor in sklic na članek.", "Uradni slog."),
            ("1.–2. iztočnica: prednosti, slabosti in tvoje stališče.", "Utemeljitve s primeri."),
            ("3. iztočnica: druge možnosti za praktične izkušnje (počitniško delo, prostovoljstvo, projektni dnevi, obiski podjetij, izmenjave).",
             "Konjunktiv II: »Man könnte auch …«"),
            ("Pozdrav in ime.", "150–180 besed."),
        ], 18),
        AUF("Schreiben Sie einen Aufsatz zum folgenden Thema.", ["Die Familie als Ort zum Verstecken"], "250–300", [
            "## Načrt",
            ("Uvod: avtorica, delo (Milena Michiko Flašar, „Ich nannte ihn Krawatte“) in teza.", "To leto je bila tema ena sama."),
            ("Jedro: Hiro se zapre v sobo v hiši staršev; starši molčijo in se pretvarjajo; Tetsu ženi skriva, da nima več službe.",
             "Pokaži, kako družina skriva in hkrati ščiti."),
            ("Ali je družina zatočišče ali ječa? Primerjaj oba lika in izid romana.", "Dokazi iz besedila."),
            ("Sklep: lastno vrednotenje.", "250–300 besed."),
        ], 21, delo="Milena Michiko Flašar: „Ich nannte ihn Krawatte“"),
    ],
}
