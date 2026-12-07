# Nemščina, jesenski rok 2019 (M192-251-1-1/2/3 osnovna, M192-252-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M192-251-1-4; razlage so naše. Transkripcij posnetkov RIC za ta rok ni objavil,
# zato razlage pri poli 2 izhajajo iz ključa in nalog.
LETO, ROK = 2019, "jesenski"
DATUM = "torek, 27. avgust 2019"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m192-251-1-1/2020040112343307/?m=1585737273", 2: "https://www.ric.si/mma/m192-251-1-2/2020040112343403/?m=1585737274", 3: "https://www.ric.si/mma/m192-251-1-3/2020040112343530/?m=1585737275"},
    "VR": {1: "https://www.ric.si/mma/m192-252-1-1/2020040112343760/?m=1585737277", 2: "https://www.ric.si/mma/m192-252-1-2/2020040112343874/?m=1585737278", 3: "https://www.ric.si/mma/m192-252-1-3/2020040112343960/?m=1585737279"},
    "ocenjevanje": "https://www.ric.si/mma/m192-251-1-4/2020040112343637/?m=1585737276",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2020040311393521",
}
TOCKE = {("OR", 1): 43, ("OR", 2): 12, ("OR", 3): 37, ("VR", 1): 43, ("VR", 2): 12, ("VR", 3): 36}

VIRI = {
    "Wir hatten eine sehr spannende Live-Saison": ("Nach: Badische Zeitung, 29. 10. 2013", "Intervju z glasbenikom Bodom Neumeistrom o country glasbi in skupini Unifour."),
    "Fröhliches Einkaufen": ("Nach: Presse und Sprache, 2013", "Članek o berlinskih bolšjih sejmih, ki so postali modni in družabni."),
    "Adieu Telefonzelle!": ("Nach: eliemagazines.it, 2013", "Kratka novica o novih »pametnih« telefonskih govorilnicah v New Yorku. Vrzeli dopolniš z besedami iz okvirja."),
    "Liebe Anna": ("Nach: Kinder, Jahrgang XXXV, Nr. 2, 2013", "Odgovor uredništva bralki, ki piše dnevnik. Besedilo z vrzelmi."),
    "Gummibärchen-Alarm": ("Nach: sowieso.de, 2013", "Kratka policijska novica o tatu gumijastih medvedkov. Besede v oklepajih so ob vrzelih."),
    "Schneller Rat bei einer Tasse Kaffee": ("Nach: Presse und Sprache, 2013", "Reportaža o »Coaching-to-go«, svetovanju v hamburški kavarni."),
    "Rechnen macht reich": ("Nach: Abendzeitung, 29. 10. 2013", "Članek o boljših zaposlitvenih možnostih diplomantov naravoslovja in o diskalkuliji."),
    "Die Honigbiene in Gefahr": ("Nach: planet-wissen.de, 2014", "Kratko besedilo o množičnem odmiranju čebel. Besedilo z vrzelmi."),
    "Polargebiete – die kalten Enden der Erde": ("Nach: wissen.de, 2013", "Kratko besedilo o podnebju polarnih območij. Besede v oklepajih so ob vrzelih."),
    "Die Arktis: Das ewige Eis beginnt zu schmelzen": ("Nach: wwf.de, 2013", "Besedilo o segrevanju Arktike. Za vsako vrzel izbereš eno od štirih možnosti."),
    "Solarmobil": ("Slušni posnetek RIC", "Prispevek o študentih iz Bochuma, ki s sončnim avtomobilom potujejo okoli sveta."),
    "Mehrsprachigkeit": ("Slušni posnetek RIC", "Prispevek o večjezičnosti in treh ženskah, ki govorijo več jezikov."),
}

SOLAR = ERG("Solarmobil", [
    ("Das Solarmobil-Team ist nach acht ___ nach Deutschland gekommen.", "Monaten", "Potovanje je trajalo osem mesecev. »Stunden« ni sprejeto."),
    ("Wegen des schlechten Wetters sind die Batterien ___.", "leer", "Brez sonca se baterije ne polnijo."),
    ("Um mehr Energie zu tanken, hat das Team die Solarpanelle vom Dach des Wagens ___.", "abgebaut", "Plošče so sneli, da so jih lahko obrnili proti soncu."),
    ("Einer der beiden Fahrer studiert ___ und der andere Maschinenbau.", "Elektrotechnik", "Študijska smer iz posnetka (ključ: Elektrotechnik)."),
    ("Das Solarauto hat ein ungewöhnlich ___ Lenkrad.", "kleines / klein", "Pridevnik v imenovalniku srednjega spola: »ein ungewöhnlich kleines Lenkrad«."),
    ("Um Energie zu sparen, gibt es im Solarmobil keine Klimaanlage und keine ___.", "Heizung", "»Radio« ni sprejeto."),
], ("Die Studenten der Hochschule Bochum machen eine Weltreise mit einem besonderen ___.", "Auto"), navodilo="Ergänzen Sie sinngemäß.")

OR = {
    1: {
        "A": [
            MC("Wir hatten eine sehr spannende Live-Saison", [
                ("Neumeister verliebte sich in Countrymusik vor allem", ["wegen seines Bruders.", "wegen seines Lehrers.", "wegen seines Vaters."], "B",
                 "Oče in brat sta bila glasbenika, a »ist es doch die Begeisterung meines Lehrers«."),
                ("Er zog nach Waldshut um,", ["um dort zu arbeiten.", "um dort Countrymusik zu spielen.", "um dort Rockmusik zu spielen."], "A", "»Als ich beruflich in den Landkreis Waldshut wechselte«."),
                ("Die Musiker starteten „Unifour“,", ["weil sie ein gemeinsames Ziel suchten.", "weil sie Songs von anderen Bands spielen wollten.", "weil sie eigene Lieder singen wollten."], "C",
                 "Hoteli so nastopati z lastnimi pesmimi. A je past: cilj so že imeli."),
                ("Neumeister und Heather Hoy", ["haben keine Probleme mit guten Ideen.", "komponieren mit anderen in der Band.", "komponieren fast alle Lieder der Band."], "C",
                 "»Die meisten Titel wurden von unserer Sängerin Heather Hoy und mir komponiert.«"),
                ("„Unifour“ hatte dieses Jahr", ["mit den Konzerten viel Erfolg.", "mit den Konzerten wenig Erfolg.", "viele Konzerte im „Kentucky-Saloon“."], "A",
                 "»eine sehr spannende Live-Saison … mit vielen tollen Auftritten«. V Kentucky-Saloonu bo le krst plošče."),
                ("Die Band „Unifour“ hat vor,", ["in Amerika eine neue Sängerin zu finden.", "in Amerika aufzutreten.", "in Titisee ein Video aufzunehmen."], "B", "»eine große Amerika-Tour«."),
            ], ("Bodo Neumeister", ["ist Lehrer und Musiker.", "wohnt schon lange in München.", "spielt in einer deutschen Musikband."], "A"),
               navodilo="Markieren Sie die richtige Antwort (A, B oder C). Nur eine Antwort ist richtig."),
            RF("Fröhliches Einkaufen", [
                ("Auf Flohmärkten werden nur wertlose Sachen verkauft.", "F", "Stare stvari so postale modne in privlačne."),
                ("Die beiden Flohmärkte von Michael Groß gibt es schon seit vielen Jahren.", "F", "Začel ju je pred dvema letoma."),
                ("Die beiden Flohmärkte von Michael Groß finden jede Woche statt.", "F", "»Alle zwei Wochen« (vsakih štirinajst dni)."),
                ("Die Kleidungsverkäufer kümmern sich nicht um Ordnung an ihren Ständen.", "F", "Oblačila visijo urejeno; kaosa »schon lange nicht mehr«."),
                ("Der Flohmarkt „Katermarkt“ ist im Moment sehr beliebt.", "R", "»kann sich vor Nachfragen kaum retten«."),
                ("Am Flohmarkt am Boxhagener Platz will man nur kaufen und verkaufen.", "F", "Tja se ljudje srečujejo, gledajo ulične glasbenike."),
            ], ("Auf Flohmärkten kann man am Tag und in der Nacht einkaufen.", "R"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie den entsprechenden Buchstaben."),
            FR("Fröhliches Einkaufen", [
                ("Warum kaufen immer mehr junge Leute alte Sachen?", "Weil alte Sachen trendiger und schicker werden. / Das Image der alten Gegenstände hat sich verändert.",
                 "»Alte Sachen werden trendiger und schicker.«"),
                ("Was ist typisch für die Lage der Märkte „Flowmarkt“ und „Kreuzberg“?", "Sie liegen in einem beliebten Stadtteil Berlins an einem schönen Ort.",
                 "»legte sie an einen schönen Ort in einem beliebten Stadtteil«."),
                ("Wer sorgt an den Märkten „Flowmarkt“ und „Kreuzberg“ für Unterhaltung?", "Hippe Swing- und Folkbands. / Musiker.", "Skupine glasbeno spremljajo brskanje po stojnicah."),
                ("Was für Leute machen bei der Karaoke-Show mit?", "Mutige.", "»dass Mutige bei der Karaoke-Show ins Mikro singen«."),
                ("Was ist heute der Grund für die Entstehung der Flohmärkte?", "Menschen wollen sich begegnen.", "»Sie entstehen dort, wo Menschen sich begegnen wollen.«"),
                ("Warum kauft man schon die zehnte Vase, obwohl man sie nicht braucht?", "Weil sie schön ist. / Weil man sie wieder verkaufen kann.",
                 "»Sie ist ja so schön.« Na naslednjem sejmu jo lahko spet prodaš."),
            ], ("Warum wäre es den Berlinern egal, wenn plötzlich alle Läden in Berlin schließen würden?", "Es gibt Flohmärkte."),
               navodilo="Beantworten Sie kurz die Fragen. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LU("Adieu Telefonzelle!", [
                ("gibt", "»jetzt gibt es Smart-Screen«."),
                ("Stromausfall", "»48 Stunden nach einem Stromausfall« (izpad elektrike)."),
                ("weltweite", "Pridevnik: »eine weltweite Neuheit«."),
                ("wie", "»die wie ein großes iPad aussieht«."),
                ("errichtet", "Trpnik: »wurde auf dem Broadway errichtet«."),
                ("großen", "»In anderen großen Städten« (dajalnik množine)."),
                ("Beispiel", "»sich an jemandem ein Beispiel nehmen« (vzeti si za zgled)."),
                ("sondern", "»nicht nur …, sondern …«."),
                ("kostenlos", "»die man kostenlos anklicken kann«."),
                ("Verfügung", "»zur Verfügung stehen« (biti na voljo)."),
            ], "sagt", navodilo="Lesen Sie den Text und ergänzen Sie die Wörter aus dem Kasten. Sie können jedes angegebene Wort nur einmal verwenden. "
                                "Nicht alle Wörter passen in den Text. (Kasten: als, außer, Beispiel, berichtet, großen, gibt, ganz, errichtet, kostenlos, nehmen, sondern, "
                                "Stromausfall, Verfügung, weltweite, wie, sagt)"),
            LU("Liebe Anna", [
                ("zu / um zu", "»helfen, zu verstehen« (nedoločnik z »zu«)."),
                ("uns", "Povratni zaimek za »wir«: »wie wir uns fühlen«."),
                ("ein / wie", "»ein geheimer Ort« ali primerjava »wie ein geheimer Ort«."),
                ("wenn", "Pogojni veznik: »Wenn du jeden Tag schreibst, …«."),
                ("bekommen / haben", "»Lust bekommen« (dobiti veselje)."),
                ("Such / Suche", "Velelnik za »du«: »Such(e) dir … eine Freundin«."),
                ("einen", "»einen Freund« (tožilnik)."),
                ("mit / zu", "»ehrlich mit dir / zu dir sein«."),
                ("ist / war", "»was daran gut und was schlecht ist«."),
                ("davon", "»Was hältst du davon?« (Kaj meniš o tem?)"),
            ], "ein", navodilo="Lesen Sie den Text und ergänzen Sie sinngemäß."),
            WB("Gummibärchen-Alarm", [
                ("Erklärung", "erklären", "Nedoločnik po naklonskem glagolu: »nicht erklären konnte«."),
                ("süß", "Süßigkeiten", "Samostalnik v množini: »so viele Süßigkeiten«."),
                ("Frage", "fragten", "»bei jemandem nachfragen«, preteklik množine."),
                ("Wagen für die Lieferung", "Lieferwagen", "Zloženka."),
                ("Hunger", "hungrige", "Pridevnik: »Der hungrige Dieb«."),
            ], ("stoppen", "stoppte"), navodilo="Lesen Sie den Text und ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
        ],
    },
    2: {
        "A": [SOLAR],
        "B": [
            RF("Mehrsprachigkeit", [
                ("Mehrsprachige Leute sind konzentrationsfähiger.", "R", "Ključ: R. Večjezični ljudje se po prispevku lažje zberejo in prožneje mislijo."),
                ("Die Beherrschung der Muttersprache ist beim Fremdsprachenlernen nicht wichtig.", "F", "Ključ: F. Dobro znanje maternega jezika je podlaga za učenje drugih."),
                ("Anna Maria Müller begann mit 10 Jahren Ungarisch zu lernen.", "F", "Madžarščina je njen materni jezik, nemščino se je naučila pozneje (prim. višjo raven)."),
                ("Habibas Eltern wollten, dass ihre Tochter Arabisch lernt.", "R", "Tečaj arabščine so ji predlagali starši."),
                ("Marlies Hutter kann sehr gut Türkisch sprechen.", "F", "Angleško zna bolje kot turško."),
                ("Mit ihren Türkischkenntnissen hat sie die Kinder überrascht.", "R", "Ključ: R."),
            ], ("Wenn man mehrere Sprachen beherrscht, ist das ein Vorteil.", "R"), navodilo="Markieren Sie in der Tabelle, ob folgende Behauptungen richtig (R) oder falsch (F) sind."),
        ],
    },
    3: [
        PIS("E-Mail", "Sie haben sich entschieden in Österreich zu studieren. Schreiben Sie Ihrem Freund Peter aus Salzburg eine E-Mail darüber. Beschreiben Sie:\n\n"
            "Ihr Name ist Daniela/Daniel Novak. Vergessen Sie bitte nicht Anrede und Gruß.", [
            "die Gründe für Ihre Entscheidung,", "wie Sie Ihr Studium finanzieren,", "Ihre Probleme mit der Wohnungssuche.",
        ], "120–150", [
            "## Zgradba neformalnega e-sporočila",
            ("Zadeva in nagovor (»Lieber Peter,«).", "Neformalni slog, »du«."),
            ("1. iztočnica: zakaj Avstrija (študijski program, jezik, bližina, izkušnja).", "»weil …«, »da …«"),
            ("2. iztočnica: financiranje (štipendija, starši, študentsko delo).", "»Ich bekomme ein Stipendium …«"),
            ("3. iztočnica: težave z iskanjem stanovanja (cene, oddaljenost, študentski dom).", "Perfekt."),
            ("Pozdrav in ime.", "120–150 besed."),
        ], 18),
        AUF("Schreiben Sie einen Aufsatz zu einem der beiden Themen. Unterstreichen Sie das gewählte Thema. Drücken Sie Ihre eigene Meinung aus "
            "und führen Sie möglichst viele Beispiele bzw. Argumente an.", ["Thema 1: Neue Technologien – neue Probleme?", "Thema 2: Andere glücklich machen"], "220–250", [
            "## Načrt",
            ("Uvod: tema in stališče.", "Naslov teme podčrtaj."),
            ("1. tema: koristi novih tehnologij in težave (zasvojenost, zasebnost, izguba delovnih mest).", "Primeri iz vsakdana."),
            ("2. tema: kako osrečimo druge (pozornost, pomoč, prostovoljstvo) in zakaj to osreči tudi nas.", "Osebni primeri."),
            ("Jedro: 2–3 odstavki z argumenti in primeri; povezovalci.", "Zahtevnejše strukture."),
            ("Sklep: stališče z drugimi besedami.", "220–250 besed."),
        ], 19),
    ],
}

VR = {
    1: {
        "A": [
            MC("Schneller Rat bei einer Tasse Kaffee", [
                ("Coaching-to-go ist eine Beratungsmethode,", ["die mehr als 60 Minuten dauert.", "die 60 Minuten dauert.", "die weniger als 60 Minuten dauert."], "B",
                 "»Innerhalb von genau 60 Minuten, während dieser exakt festgelegten Zeit«."),
                ("Bei Coaching-to-go werden Klienten", ["in insgesamt 15 Minuten beraten.", "von nur einem Coach beraten.", "von mehreren Coaches beraten."], "C",
                 "Klient se obrne na štiri različne svetovalce, vsakemu nameni 15 minut."),
                ("Am Ende der Sitzung diskutieren die Coaches", ["in Abwesenheit der Klienten.", "in Anwesenheit der Klienten.", "miteinander per Telefon."], "A",
                 "»ziehen sich die Coaches zurück und besprechen gemeinsam jeden Fall«. Po telefonu je le povratna informacija klientu."),
                ("Hartmann meint,", ["dass ein Café sehr geeignet für seine Tätigkeit ist.", "dass ein Wartezimmer einer Praxis besser für seine Tätigkeit ist.",
                                     "dass er für seine Tätigkeit Werbung machen muss."], "A", "Kavarna ima drugačno, prijetnejše vzdušje kot čakalnica."),
                ("Die Klientin Pia M.", ["hat nicht vor, etwas im Leben zu verändern.", "meint, es ist für sie höchste Zeit für eine Veränderung.",
                                         "wird durch viel Arbeit innerlich befriedigt."], "B", "»wenn ich nochmal was verändern will, dann muss es jetzt sein«."),
                ("Die Coaches meinen, Pia M.", ["muss mehr an sich selbst denken.", "soll sich beruflich weiterentwickeln.", "soll sich nicht so viel Zeit für Entspannung nehmen."], "A",
                 "»Sie müssen lernen zu nehmen«; tudi druga svetovalka meni, da se mora nagraditi."),
            ], ("Johannes Hartmann startete mit Coaching-to-go,", ["weil das Bedürfnis nach Beratung zunimmt.", "weil das „Café Sha“ ein Angebot machte.", "weil er Ex-Therapeut war."], "A"),
               navodilo="Markieren Sie die richtige Antwort (A, B oder C). Nur eine Antwort ist richtig."),
            RF("Rechnen macht reich", [
                ("121 000 MINT-Fachkräfte begannen im Oktober 2011 zu arbeiten.", "F", "121.000 delovnih mest je ostalo nezasedenih."),
                ("Die deutschen Bildungsforscher zeigen kein Interesse an Dyskalkulie.", "F", "Primanjkljaji pri računanju so »Anlass für Diskussionen unter Bildungsforschern«."),
                ("Dyskalkulie tritt bei Kindern genauso oft auf wie Legasthenie.", "F", "Diagnosticirajo jo »noch nicht so häufig … wie Legasthenie«."),
                ("Betroffene Eltern wollen, dass ihre Kinder eine Dyskalkulie-Diagnose bekommen.", "R", "»in der Hoffnung, er möge das Krankheitsbild diagnostizieren«."),
                ("Nach Meierhofer beschäftigt sich der Mathe-Unterricht hauptsächlich mit Talentierten.", "F", "Pouk ni prilagojen ne nadarjenim ne manj nadarjenim."),
                ("Meierhofer fordert die Eltern auf, ihre Kinder zum Arzt zu schicken.", "F", "Nasprotno: spremeniti je treba didaktiko, »anstatt Schüler zum Arzt zu schicken«."),
            ], ("MINT-Absolventen können nach dem Studium mit einem festen Arbeitsvertrag rechnen.", "R"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie den entsprechenden Buchstaben."),
            FR("Rechnen macht reich", [
                ("Welche Wirtschaftsbranche ist für MINT-Absolventen besonders günstig?", "Metall- und Elektroindustrie.", "Tam ima pogodbo za določen čas le 4,1 odstotka."),
                ("Was ist der Grund dafür, dass MINT-Absolventen mehr als andere Hochschulabsolventen verdienen?", "Fachkräftemangel in dieser Branche.",
                 "»Die besseren Verdienstmöglichkeiten liegen am aktuellen Fachkräftemangel.«"),
                ("Was sind die Prognosen für offene Stellen der nicht-akademischen Mint-Fachkräfte?", "Ende des Jahrzehnts fehlen 1,4 Millionen Spezialisten.",
                 "»dürften Ende des Jahrzehnts 1,4 Millionen Spezialisten fehlen«."),
                ("Wie reagieren Unternehmen auf fehlende Mathekenntnisse der Schüler?", "Sie schulen sie nach.", "Podjetja vajence dodatno izobražujejo."),
                ("Warum ist Meierhofer gegen das Diagnostizieren von Dyskalkulie bei Kindern?", "Weil Kindern diese Diagnosen nicht helfen. / Weil es eine erfundene Krankheit ist.",
                 "»Den Kindern helfen diese Diagnosen nicht.«"),
                ("Welche Problemlösung schlägt Meierhofer am Ende vor?", "Man soll an der Mathematikdidaktik ansetzen. / Alle müssen umdenken.",
                 "»Die Öffentlichkeit … sie alle müssten umdenken.«"),
            ], ("Zu welcher Feststellung kam im MINT-Report das Institut der deutschen Wirtschaft?", "MINT-Absolventen werden seltener befristet eingestellt."),
               navodilo="Beantworten Sie kurz die Fragen. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LU("Die Honigbiene in Gefahr", [
                ("kommt / kam", "»Wie es zu dem Sterben kommt« (do česa pride)."),
                ("von", "»die Existenz von Bienenzüchtern«."),
                ("seit", "»seit Jahren« (že leta)."),
                ("innerhalb", "»innerhalb eines Winters« (z rodilnikom)."),
                ("schuld / schuldig", "»schuld sein an« (biti kriv za)."),
                ("Antwort", "»Die einfachste Antwort lautet: …«"),
                ("gelten / gilt", "»gelten als« (veljati za)."),
                ("können", "»nur träumen können«."),
                ("wurde", "Trpnik v pretekliku: »eingeschleppt wurde«."),
                ("gehören / zählen", "»Zu den Bienenkillern gehören auch …«."),
            ], "Grund", navodilo="Lesen Sie den Text und ergänzen Sie sinngemäß."),
            WB("Polargebiete – die kalten Enden der Erde", [
                ("wärmen", "wärmende / warme", "Deležnik kot pridevnik: »ohne wärmende Sonne«."),
                ("Not", "benötigten / nötigen / notwendigen", "»der so dringend benötigten Energie« (rodilnik)."),
                ("Transport", "transportieren", "Nedoločnik v konjunktivu z »würden«."),
                ("Norden", "nördlichen", "»am südlichen und nördlichen Ende«."),
                ("Strömungen im Meer", "Meeresströmungen", "Zloženka v množini."),
            ], ("Dauer", "dauert"), navodilo="Lesen Sie den Text und ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
            LMC("Die Arktis: Das ewige Eis beginnt zu schmelzen", [
                (["sollten", "könnten", "dürfen", "wollen"], "B", "Konjunktiv II za možnost: »die nirgendwo anders überleben könnten«."),
                (["Wildnis", "Wilderer", "Wüstenland", "Wild"], "A", "»die weiße Wildnis« (bela divjina)."),
                (["Gang", "Laufen", "Schritt", "Aktion"], "A", "»etwas in Gang setzen« (sprožiti)."),
                (["Erfindungen", "Erkenntnissen", "Erfolgen", "Erlebnissen"], "B", "»nach wissenschaftlichen Erkenntnissen« (po znanstvenih spoznanjih)."),
                (["gegen", "zu", "um", "am"], "C", "»um fünf Grad gestiegen« (za)."),
                (["Bis das", "Bis den", "Bis zum", "Bis zu"], "C", "»Bis zum Jahr 2100« (bis zu + dem)."),
                (["stellt fest", "sagt voraus", "veröffentlicht", "scheint"], "B", "»Das sagt voraus, dass …« (napoveduje)."),
                (["vernehmen", "aufnehmen", "benehmen", "zunehmen"], "B", "»die Wärme aufnehmen« (vpijati)."),
                (["einschließenden", "einschließende", "eingeschlossenen", "eingeschlossene"], "C", "Pretekli deležnik (ujeti) s šibko končnico po »die«: »Die dort eingeschlossenen Mikroorganismen«."),
                (["Zeitbombe", "Glocke", "Alarm", "Klingel"], "C", "»Alarm schlagen« (sprožiti preplah)."),
            ], (["von", "über", "durch", "bei"], "C"),
               navodilo="Lesen Sie den Text und markieren Sie für jede Lücke den Buchstaben (A, B, C oder D) mit der richtigen Lösung. Nur eine Antwort ist richtig."),
        ],
    },
    2: {
        "A": [SOLAR],
        "B": [
            MC("Mehrsprachigkeit", [
                ("Mehrsprachige Leute", ["können sich schwer konzentrieren.", "lernen schwieriger.", "sind kreativer im Denken.", "sind nicht so flexibel im Denken."], "C",
                 "Ključ: C. Večjezičnost spodbuja ustvarjalno in prožno mišljenje."),
                ("Kinder, die zweisprachig aufwachsen,", ["haben Probleme bei Vernetzungen.", "können besser beobachten.", "lernen eine weitere Sprache langsamer.", "lernen eine weitere Sprache schneller."], "D",
                 "Dvojezični otroci se naslednjega jezika naučijo hitreje."),
                ("Anna Maria Müllers Muttersprache ist", ["Deutsch und sie lernte später Ungarisch dazu.", "Deutsch und sie lernte später Polnisch dazu.",
                                                         "Polnisch und sie lernte später Deutsch dazu.", "Ungarisch und sie lernte später Deutsch dazu."], "D", "Ključ: D."),
                ("Um die Sprache zu erlernen, brauchte sie am Tag", ["wenigstens 3 Stunden.", "manchmal 3 Stunden.", "immer 3 Stunden.", "mehr als 3 Stunden."], "B", "Ključ: B (včasih tri ure)."),
                ("Habiba begann mit dem Arabischkurs, weil", ["es ihr die Eltern vorgeschlagen haben.", "sie es ihren Eltern vorgeschlagen hat.", "sie Arabisch schreiben wollte.", "sie es sich wünschte."], "A",
                 "Predlog so dali starši."),
                ("Die Volksschullehrerin Marlies Hutter kann", ["Englisch besser als Türkisch.", "sowohl Englisch als auch Türkisch sehr gut.", "Türkisch besser als Englisch.", "weder Englisch noch Türkisch."], "A",
                 "Turško zna le malo, angleško bolje."),
            ], ("Wenn man mehrere Sprachen beherrscht, ist das", ["ein Nachteil.", "ein Unfall.", "ein Vorfall.", "ein Vorteil."], "D"),
               navodilo="Markieren Sie den Buchstaben (A, B, C oder D) mit der richtigen Lösung. Nur eine Lösung ist richtig."),
        ],
    },
    3: [
        PIS("E-Mail", "Sie haben sich entschieden in Österreich zu studieren. Schreiben Sie Ihrem Freund Peter aus Salzburg eine E-Mail darüber. Beschreiben Sie:\n\n"
            "Ihr Name ist Daniela/Daniel Novak. Vergessen Sie bitte nicht Anrede und Gruß.", [
            "die Gründe für Ihre Entscheidung,", "wie Sie Ihr Studium finanzieren,", "Ihre Probleme mit der Wohnungssuche,", "Ihre Ängste und Hoffnungen.",
        ], "150–180", [
            "## Zgradba neformalnega e-sporočila",
            ("Zadeva in nagovor (»Lieber Peter,«).", "Neformalni slog."),
            ("1.–3. iztočnica: razlogi, financiranje, iskanje stanovanja.", "Vsaki iztočnici svoj odstavek."),
            ("4. iztočnica: strahovi (jezik, osamljenost, stroški) in upi (nova znanja, prijatelji, kariera).", "»Ich habe Angst, dass …«, »Ich hoffe, …«"),
            ("Pozdrav in ime.", "150–180 besed."),
        ], 18),
        AUF("Schreiben Sie einen Aufsatz zum folgenden Thema.", ["Ein Außenseiter in der heutigen Gesellschaft zu sein"], "250–300", [
            "## Načrt",
            ("Uvod: avtorica, delo (Milena Michiko Flašar, „Ich nannte ihn Krawatte“) in teza.", "To leto je bila tema ena sama."),
            ("Jedro: Hiro kot hikikomori, ki se umakne iz družbe; Tetsu, ki je izgubil službo in tega ne prizna.", "Navezuj se na konkretne prizore."),
            ("Pritisk družbe (uspeh, pričakovanja) in zakaj postaneš outsider; primerjava z današnjim svetom.", "Dokazi iz besedila."),
            ("Sklep: lastno vrednotenje.", "250–300 besed."),
        ], 18, delo="Milena Michiko Flašar: „Ich nannte ihn Krawatte“"),
    ],
}
