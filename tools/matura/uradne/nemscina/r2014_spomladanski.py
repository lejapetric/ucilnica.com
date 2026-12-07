# Nemščina, spomladanski rok 2014 (M141-251-1-1/2/3 osnovna, M141-252-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M141-251-1-4; razlage so naše. Pola 2 ima ta rok dve nalogi po 10 točk.
LETO, ROK = 2014, "spomladanski"
DATUM = "ponedeljek, 9. junij 2014"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m141-251-1-1/2014100714442440/?m=1412685864", 2: "https://www.ric.si/mma/m141-251-1-2/2014100714442562/?m=1412685865", 3: "https://www.ric.si/mma/m141-251-1-3/2014100714442675/?m=1412685866"},
    "VR": {1: "https://www.ric.si/mma/m141-252-1-1/2014100714442876/?m=1412685868", 2: "https://www.ric.si/mma/m141-252-1-2/2014100714442900/?m=1412685869", 3: "https://www.ric.si/mma/m141-252-1-3/2014100714443045/?m=1412685870"},
    "ocenjevanje": "https://www.ric.si/mma/m141-251-1-4/2014100714442776/?m=1412685867",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2014100714480573",
}
TOCKE = {("OR", 1): 43, ("OR", 2): 20, ("OR", 3): 30, ("VR", 1): 43, ("VR", 2): 20, ("VR", 3): 30}

VIRI = {
    "Neue Freundschaften durch Mentorenprogramme": ("Nach: www.study-in.de, 12/1/2012", "Slovaška študentka Erika in njena mentorica Pia na univerzi v Bielefeldu."),
    "MadC – Weltreisende in Sachen Graffiti": ("Nach: www.dw-world.de, 11/1/2012", "Portret grafitarke Claudie Walde (MadC)."),
    "Ein Restaurant serviert immer die gleichen Gerichte": ("Nach: www.blinde-kuh.de, 3/2/2012", "Starejši par v Dresdnu vodi restavracijo z enim samim menijem. "
                                                           "Vrzeli dopolniš z besedami iz okvirja."),
    "Machen Gefühle gescheit?": ("Nach: JÖ, 5/2011", "Kratko besedilo o socialni inteligenci. Besede v oklepajih so ob vrzelih."),
    "Lebensmittel im Müll": ("Nach: www.spiegel.de, 19/1/2012", "Zakaj v Nemčiji zavržejo toliko hrane. Besedilo z vrzelmi."),
    "Verhalten bei Gewalt und Aggression in der Öffentlichkeit": ("Nach: www.berlin.de, 22/12/2012", "Policijski nasveti, kako ravnati ob nasilju na javnem mestu."),
    "Multi-Kulti hinter alten Mauern": ("Nach: www.study-in.de, 22/12/2012", "Reportaža o razpadajočem, a živahnem mednarodnem študentskem domu v Jeni."),
    "Wenn Arbeit krank macht": ("Nach: DEUTSCH-perfekt, 4/2011", "Novica o porastu psihičnih bolezni med zaposlenimi. Besede v oklepajih so ob vrzelih."),
    "Die Insel Hiddensee": ("Nach: DEUTSCH-perfekt, 5/2011", "Umetniki na otoku Hiddensee. Vrzeli dopolniš z besedami iz okvirja."),
    "„Gemeinsame Ermittlungsgruppe Zigarettenhandel (GE Zig)”": ("Nach: www.berlin.de, 22/12/2011", "Berlinska policija in ilegalna prodaja cigaret. "
                                                                 "Podčrtane dele preoblikuješ."),
    "Theo Albrecht, der Aldi-Gründer": ("Nach: Deutsch Perfekt, 3/2013", "Prispevek o ugrabitvi soustanovitelja trgovin Aldi leta 1971."),
    "Interview mit Rebekka": ("Nach: www.young-germany.de, 10/1/2012", "Dijakinja Rebekka o prostovoljnem igranju v kvartetu in o načrtih za Gano."),
}

ALBRECHT = RF("Theo Albrecht, der Aldi-Gründer", [
    ("Theo war der einzige Gründer der Aldi-Supermärkte.", "F", "Aldi je ustanovil skupaj z bratom Karlom."),
    ("1971 erfuhr die Familie Albrecht von ihrem Reichtum.", "F", "Leta 1971 so izkusili, »wie gefährlich es sein kann, reich zu sein«."),
    ("Theo Albrecht wurde entführt, als er 49 Jahre alt war.", "R", "»Im Alter von 49 Jahren wurde Theo Albrecht entführt.«"),
    ("Einer von den Entführern war Rechtsanwalt und hatte Geldprobleme.", "R", "»ein Rechtsanwalt mit hohen Spielschulden«."),
    ("Als Theo Albrecht zur Arbeit fuhr, passierte die kriminelle Tat.", "F", "Ugrabili so ga, ko je bil na poti domov (»auf dem Heimweg«)."),
    ("Theo Albrecht musste den Entführern seinen Personalausweis zeigen.", "R", "Niso verjeli, da je res on: »Sie ließen sich seinen Personalausweis zeigen.«"),
    ("Noch am selben Tag erfuhr die Öffentlichkeit von Theos Entführung.", "F", "»Wenige Tage später wurde öffentlich bekannt …«."),
    ("Ein Bischof hat den Kriminellen die geforderten 7 Millionen Mark übergeben.", "R", "Esenski škof Franz Hengsbach je predal odkupnino."),
    ("Nach 17 Tagen haben die Entführer Theo Albrecht freigelassen.", "R", "»Für Theo Albrecht war das Martyrium damit nach 17 Tagen zu Ende.«"),
    ("Trotz der Entführung sieht man heute oft Fotos von Theo Albrecht.", "F", "Iz tistih dni je zadnja fotografija; potem se ni več pustil fotografirati."),
], ("Theo Albrecht zählte zu den zwanzig reichsten Menschen der Welt.", "R"), navodilo="Markieren Sie in der Tabelle, ob folgende Behauptungen richtig (R) oder falsch (F) sind.")

OR = {
    1: {
        "A": [
            RF("Neue Freundschaften durch Mentorenprogramme", [
                ("Pia konnte sich die ausländische Studentin selbst aussuchen.", "R", "Ker dela v mednarodni pisarni, je izbirala prva; za Eriko se je odločila spontano."),
                ("Die beiden haben sich sofort gut verstanden.", "R", "»von Anfang an ein Herz und eine Seele«."),
                ("Erikas Großmutter hieß „Piroschka“.", "F", "»Piroschka« je ljubkovalno ime, ki sta ga babici dali vnukinjama."),
                ("Am Anfang kommunizierten die beiden Studentinnen oft auf Englisch.", "F", "Erika je sprva hotela angleško, a »Ich habe aber immer Deutsch mit ihr gesprochen«."),
                ("In Kursen kann man am erfolgreichsten Fremdsprachen lernen.", "F", "Erika se zdijo pogovori s Pio »viel nützlicher, als den Deutschkurs«."),
                ("Erika meint, dass die jungen Leute in Deutschland sehr offen sind.", "R", "»viel aktiver und nicht so verschlossen wie zu Hause«."),
            ], ("Pia arbeitet an verschiedenen Programmen an der Uni in Bielefeld.", "F"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            MC("MadC – Weltreisende in Sachen Graffiti", [
                ("Claudia Walde", ["dominiert nicht in der Graffiti-Szene.", "ist die bekannteste Graffiti-Sprüherin auf der Welt.", "ist die beste in der mexikanischen Graffiti-Szene."], "B",
                 "»weltweit die bekannteste aktive Graffiti-Künstlerin«."),
                ("Ihre größten Fans sind", ["Amerikaner.", "Britten.", "Deutsche."], "A", "Obiskovalci bloga: na prvem mestu ZDA."),
                ("Als Kind lebte sie mit den Eltern", ["auf einem Bauernhof.", "in Deutschland und Äthiopien.", "in vielen verschiedenen Ländern der Welt."], "B",
                 "Otroštvo je sprva preživela v Etiopiji, nato so se vrnili v Nemčijo."),
                ("Die Graffiti-Szene wird allmählich", ["immer lokaler.", "stilistisch verändert.", "überall gleich."], "C", "Zaradi interneta se slogi mešajo; v Londonu rišejo kot v Los Angelesu."),
                ("Claudia wollte schon immer", ["Art Direktorin werden.", "Designerin werden.", "freie Künstlerin werden."], "C", "»Sie wollte immer freie Künstlerin sein.«"),
                ("Als Graffiti-Sprüherin", ["besprüht sie viele Wände gratis.", "hat kein Einkommen.", "verdient sie viel Geld."], "A", "60 odstotkov so »unbezahlte Wände«."),
            ], ("Claudia Walde", ["bewegt sich im Kreis.", "fliegt viel.", "ist ständig auf dem Parkplatz."], "B"),
               navodilo="Markieren Sie den Buchstaben der richtigen Lösung."),
            FR("MadC – Weltreisende in Sachen Graffiti", [
                ("Wo liegt ihr Atelier?", "Auf einem Bauernhof. / In Ostdeutschland. / In einem Dorf.", "»im letzten Winkel eines Bauernhofs« v vzhodni Nemčiji."),
                ("Warum ist ihre Adresse nicht bekannt?", "Sie will ihre Ruhe.", "Prosi, naj imena vasi ne izdajo."),
                ("Wie nannte man sie als Kind?", "Die verrückte Claudia.", "Od tod »MadC«: mad = nor, C = Claudia."),
                ("Wie fühlte sie sich nach ihrer Rückkehr nach Deutschland?", "Als Außenseiterin.", "»fühlte sie sich als Außenseiterin«."),
                ("Was hat Claudia studiert?", "Design.", "»im Anschluss an ihr Design-Studium«."),
                ("Wo steht ihr größtes Graffiti-Kunstwerk?", "Auf einem Feld. / In der Nähe ihres Ateliers.", "»über die Felder in der Nähe ihres Ateliers«."),
            ], ("Was macht Claudia?", "Sie sprüht Graffiti."), navodilo="Beantworten Sie kurz die folgenden Fragen. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LU("Ein Restaurant serviert immer die gleichen Gerichte", [
                ("nur", "»meist immer nur ein und dasselbe Menü«."),
                ("Folge", "»eine Folge von sieben Speisen« (zaporedje)."),
                ("findet", "»wie man sie … in einem Restaurant findet«."),
                ("was", "»Gegessen wird, was auf den Tisch kommt.«"),
                ("ist", "»Doch nicht nur das ist ungewöhnlich.«"),
                ("ihr", "»Sie eröffneten ihr Restaurant« (srednji spol, tožilnik)."),
                ("erfüllt", "»sich einen Lebenstraum erfüllen«; perfekt."),
                ("ihres", "Rodilnik: »im Erdgeschoss ihres eigenen Hauses«."),
                ("als", "»weniger … als …«; pozor, »wie« sledi šele pozneje (»eher wie eine Wohnstube«)."),
                ("dass", "»Es kommt vor, dass …«."),
            ], "das", navodilo="Setzen Sie die entsprechenden Wörter aus dem Kasten in den unteren Text ein. Sie können jedes angegebene Wort nur einmal verwenden. "
                                "Nicht alle Wörter passen in den Text. (Kasten: als, damit, findet, ist, Folge, erfüllt, wie, nur, dass, was, wo, ihres, gibt, ihr, "
                                "Ursache, das)"),
            WB("Machen Gefühle gescheit?", [
                ("verstehen", "Verstand", "»der Verstand« (razum)."),
                ("Beitrag", "beitragen", "»ihren Teil dazu beitragen«."),
                ("begreifen", "Begriff", "»den Begriff … einführen« (pojem)."),
                ("Auslieferung", "ausgeliefert", "»jemandem ausgeliefert sein« (biti prepuščen na milost)."),
                ("Zahl", "zählt", "»Zur sozialen Intelligenz zählt …« (spada)."),
            ], ("fragen", "Frage"), navodilo="Lesen Sie den Text und ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
            LU("Lebensmittel im Müll", [
                ("obwohl / wenn / während", "Dopustni odvisnik: hrana konča v smeteh, čeprav bi bila še užitna."),
                ("werden", "Trpnik: »werden … weggeworfen«."),
                ("im", "»verpackt wie im Supermarkt«."),
                ("des", "Rodilnik: »Mitarbeiter des Verbraucherministeriums«."),
                ("werfen / schmeißen", "»werfen den Rest weg«."),
                ("sich", "»sich von etwas trennen«."),
                ("zum", "»zu etwas verleiten«: »zum Wegwerfen verleitet«."),
                ("nicht / noch nicht", "Rok minimalne trajnosti ni rok uporabe."),
                ("dass", "»garantieren, dass …«."),
                ("wäre", "Konjunktiv II: »Am besten wäre es, wenn …«."),
            ], "Viel", navodilo="Lesen Sie den folgenden Text und ergänzen Sie sinngemäß."),
        ],
    },
    2: {
        "A": [ALBRECHT],
        "B": [
            ERG("Interview mit Rebekka", [
                ("Das Ensemble Barock Köln ist ein ___.", "Quartett", "Violončelo, violina, prečna flavta in čembalo."),
                ("Für das Spielen bekommen die Musiker kein ___.", "Geld", "Igrajo prostovoljno."),
                ("Das Ensemble spielt für eine ___ Organisation.", "kirchliche", "»für eine kirchliche Organisation«."),
                ("Durch ihre Musik unterstützen sie die Länder der ___.", "Dritten Welt / Armen", "»Dritte-Welt-Länder durch unsere Musik zu unterstützen«."),
                ("Im Ensemble spielt auch Rebekkas ___ mit.", "Bruder", "Brat jo je povabil."),
                ("Die Musiker ermöglichen einigen Menschen ein besseres ___.", "Leben", "»ihnen ein besseres Leben ermöglichen«."),
                ("Rebekka macht bald das ___.", "Abitur", "»Jetzt machst du bald Abitur.«"),
                ("Sie plant ehrenamtlich in ___ zu arbeiten.", "Afrika / Ghana", "»nach Afrika …, genauer gesagt nach Ghana«."),
                ("Dort wird sie in einer Grundschule neben Englisch auch ___ unterrichten.", "Mathematik", "»in Mathematik und Englisch«."),
                ("Die Arbeit dauert ___ Monate.", "2 / zwei", "»zwei Monate lang«."),
            ], ("Rebekka ist eine 19 jährige ___.", "Hobbymusikerin"), navodilo="Ergänzen Sie sinngemäß."),
        ],
    },
    3: [
        PIS("E-Mail", "Sie sind Anika/Tomaž Kos. An der Infotafel in der Schule sahen Sie ein Plakat von dem Klagenfurter Verein für freiwillige Arbeit. "
            "Es werden Mitarbeiter für Sommerferien gesucht. Schreiben Sie eine E-Mail an den Verein (vereinfreiwillig@mail.com) und:\n\n"
            "Vergessen Sie bitte nicht Anrede und Gruß.", [
            "melden Sie sich und erklären Sie, wann Sie Zeit haben,", "erklären Sie, was Sie machen möchten und warum,", "beschreiben Sie Ihre bisherigen Erfahrungen.",
        ], "100–120", [
            "## Zgradba e-pisma",
            ("Polje BETREFF (npr. »Freiwillige Arbeit im Sommer«), nagovor »Sehr geehrte Damen und Herren,«.", "Društvu pišeš vljudno, z vikanjem."),
            ("1. iztočnica: prijava in termin (»Ich habe im Juli Zeit.«).", "Kratko in jasno."),
            ("2. iztočnica: kaj bi delal in zakaj.", "»Ich würde gern mit Kindern arbeiten, weil …«"),
            ("3. iztočnica: dosedanje izkušnje.", "Perfekt."),
            ("Pozdrav »Mit freundlichen Grüßen« in ime.", "100–120 besed."),
        ], 12),
        AUF("Schreiben Sie einen Aufsatz zu einem der beiden Themen. Unterstreichen Sie das gewählte Thema. Drücken Sie Ihre eigene Meinung aus "
            "und führen Sie möglichst viele Beispiele bzw. Argumente an.", ["Thema 1: Wasser – Quelle des Lebens", "Thema 2: Eltern und Kinder – zwei verschiedene Welten?"],
            "220–250", [
            "## Načrt",
            ("Uvod: tema in stališče.", "Naslov teme podčrtaj."),
            ("1. tema: voda kot pogoj za življenje; pomanjkanje pitne vode v svetu, onesnaževanje, varčevanje.", "Primeri."),
            ("2. tema: razlike med generacijami (tehnologija, vrednote, prosti čas) in kaj ju povezuje.", "Primeri iz izkušenj."),
            ("Jedro: 2–3 odstavki z argumenti in primeri; povezovalci.", "Zahtevnejše strukture."),
            ("Sklep: stališče z drugimi besedami.", "220–250 besed."),
        ], 18),
    ],
}

VR = {
    1: {
        "A": [
            ZU("Verhalten bei Gewalt und Aggression in der Öffentlichkeit", {
                "A": "Setzen Sie Grenzen", "B": "Weichen Sie der Gefahr frühzeitig aus", "C": "Stellen Sie sich als Zeuge zur Verfügung",
                "D": "Vertrauen Sie Ihrem Gefühl", "E": "Helfen Sie, ohne sich zu gefährden", "F": "Tun Sie etwas Unerwartetes",
                "G": "Wecken Sie Aufmerksamkeit", "H": "Entziehen Sie sich der Situation und dem Täter (Laufen Sie weg)", "I": "Gefahr erkannt, Gefahr gebannt",
            }, [
                ("Textteil 1 (Menschen bemerken meist instinktiv …)", "D", "»Lassen Sie sich in einem solchen Moment von Ihren Gefühlen leiten.«"),
                ("Textteil 2 (Je früher Sie eine mögliche Gefahr erkennen …)", "B", "Izogni se nevarnim ljudem, zamenjaj stran ceste."),
                ("Textteil 3 (Täter erwarten von Ihrem Opfer …)", "F", "»Verblüffen Sie Täter mit überraschenden Aktionen.«"),
                ("Textteil 4 (Weisen Sie klar und unmissverständlich darauf hin …)", "A", "Jasno povej, česa ne želiš (npr. preblizu, dotikanje)."),
                ("Textteil 5 (Straftaten werden meist dort begangen …)", "G", "»Schreien Sie und machen Sie auf Ihre Lage aufmerksam.«"),
                ("Textteil 6 (Nutzen Sie so schnell wie möglich jede Chance zur Flucht.)", "H", "Beg iz vidnega polja storilca. C in E govorita o pričah in pomočnikih, kar v besedilu ni."),
            ], ("Textteil 0 (Genauso, wie Sie im Straßenverkehr …)", "I"),
               navodilo="Lesen Sie die folgenden Überschriften (A–H) sowie die 6 Textteile (1–6) und entscheiden Sie, welche Überschrift am besten zu welchem Textteil passt. "
                        "Sie dürfen jede Überschrift nur einmal verwenden. Zwei Überschriften sind zu viel."),
            RF("Multi-Kulti hinter alten Mauern", [
                ("Die Studenten kochen international.", "R", "Arabska jed z italijansko solato in nemškimi palačinkami."),
                ("Viele Studierende aus anderen Wohnortschaften verachten das Wohnheim.", "R", "Omemba doma pri večini študentov »höchstens ein Naserümpfen provoziert«."),
                ("In der Kaufland-Filiale kann man auch einen guten Job bekommen.", "R", "»einen der begehrten Jobs in der örtlichen Kaufland-Filiale«."),
                ("Am Abend sitzt man am Pool und erzählt sich Geschichten.", "F", "Pripovedujejo zgodbe o bazenu, ki so ga nekoč postavili; ob bazenu ne sedijo."),
                ("Das Studentenwerk möchte das Haus abreißen.", "R", "Ključ: R. Za novogradnjo ni denarja, rušenje pa je »das Letzte, was die Bewohner wollen«."),
                ("Die anderen Wohnheime sind beliebter und freundlicher.", "F", "Drugi domovi so udobnejši, a bolj anonimni."),
            ], ("Das beliebteste regionale Wohnheim gibt es in Jena.", "F"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            FR("Multi-Kulti hinter alten Mauern", [
                ("Wie bewegt sich die Chinesin?", "Sie huscht vorbei (an anderen).", "»huscht schüchtern eine Chinesin … vorbei«."),
                ("Warum gehört Mirko zu einer Minderheit?", "Er ist einer der wenigen Deutschen im Heim. / Weil er gern in einem Wohnheim lebt.", "Besedilo navaja oba razloga."),
                ("Was passiert mit vielen alten Häusern dort?", "Sie werden geschlossen.", "Zaradi nevarnosti zrušitve so jih zaprli."),
                ("Warum gibt es keine neuen Studentenheime?", "Weil es zu wenig Geld gibt.", "»Es kommt zu wenig Geld vom Land für einen Neubau.«"),
                ("Wodurch könnte das Wohnheim schöner aussehen?", "Durch ein paar Eimer Farbe.", "»ein paar Eimer Farbe für die Wände«."),
                ("Was macht das Leben im Wohnheim so interessant?", "Die Menschen. / Man sieht seine Nachbarn täglich.", "»Es sind die Menschen, die das Leben hier besonders machen.«"),
            ], ("Wie duschen die Studenten in dem Wohnheim?", "In Gemeinschaftsduschen."), navodilo="Beantworten Sie kurz die folgenden Fragen. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            WB("Wenn Arbeit krank macht", [
                ("Anstieg", "angestiegen", "Perfekt s »sein«: »ist … angestiegen«."),
                ("vergleichen", "Vergleich", "»Im Vergleich zu …«."),
                ("studieren", "Studie", "»laut einer Studie« (raziskava)."),
                ("zehn", "Zehnte", "»jeder Zehnte« (vsak deseti)."),
                ("Körper", "körperliche", "Pridevnik brez člena v tožilniku množine: »über körperliche Probleme«."),
            ], ("Psyche", "psychischer"), navodilo="Lesen Sie den Text und ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
            LU("Die Insel Hiddensee", [
                ("Wer", "»Wer einmal da war, kommt immer wieder.«"),
                ("wie", "»so spektakulär wie …«."),
                ("als", "Časovni odvisnik o enkratnem dogodku v pretekliku."),
                ("um", "Namen: »um dort … zu lesen«."),
                ("weit", "»weit über Deutschlands Grenzen hinaus«."),
                ("den", "»Hiddensee den „Balkon von Berlin“ nennen« (tožilnik)."),
                ("lässt", "»sich inspirieren lassen«."),
                ("ist", "»sein + zu«: »ist … zu finden«."),
                ("wurde", "»zu einer öffentlichen Person werden«; preteklik."),
                ("die", "»über die« (o kateri) se nanaša na Ilse Ebel."),
            ], "bis", navodilo="Setzen Sie die entsprechenden Wörter aus dem Kasten in den unteren Text ein. Sie können jedes angegebene Wort nur einmal verwenden. "
                               "Nicht alle Wörter passen in den Text. (Kasten: um, den, die, als, ist, weit, wurde, wie, viel, versucht, wer, jeder, lässt, statt, das, bis)"),
            UM("„Gemeinsame Ermittlungsgruppe Zigarettenhandel (GE Zig)”", [
                ("die mit Zigarettenhandel im direkten Zusammenhang stehende", "Ein weiteres Kommissariat bearbeitet die Schwerkriminalität, ___.",
                 "die direkt mit dem Zigarettenhandel zusammenhängt", "Deležniški prilastek razvežeš v oziralni odvisnik."),
                ("Seit der Wiedervereinigung der beiden deutschen Staaten", "___, entwickelten sich neue Deliktsfelder …",
                 "Seitdem die beiden deutschen Staaten wieder vereinigt sind / Seitdem sich die beiden deutschen Staaten wieder vereinigt haben",
                 "Predložno zvezo »seit« razvežeš v časovni odvisnik s »seitdem«."),
                ("Dieser illegale Handel wurde vor allem von den Vietnamesen … aufgebaut.", "Vor allem die Vietnamesen, die in Ostdeutschland ansässig sind, ___.",
                 "bauten diesen illegalen Handel auf", "Trpnik spremeniš v tvornik; ločljivi predpon gre na konec."),
                ("wegen der geöffneten Grenzen", "Der Schmuggel … nahm in den letzten Jahren zu, ___.", "weil die Grenzen geöffnet sind / weil die Grenzen geöffnet wurden",
                 "Predložno zvezo »wegen« razvežeš v vzročni odvisnik."),
                ("für den weiteren Ankauf von Zigaretten", "Der Gewinn aus dem Handel wird unter anderem dafür genutzt, ___.",
                 "weiter Zigaretten anzukaufen / dass man weiter Zigaretten ankauft", "Samostalnik razvežeš v nedoločnik z »zu« ali v odvisnik z »dass«."),
            ], ("mit unversteuerten/unverzollten Zigaretten", "mit Zigaretten, die nicht versteuert/verzollt wurden"), navodilo="Formen Sie die unterstrichenen Satzteile um."),
        ],
    },
    2: {
        "A": [ALBRECHT],
        "B": [
            FR("Interview mit Rebekka", [
                ("Wie viele Musiker spielen bei Barock Köln mit?", "4.", "Gre za kvartet."),
                ("Was heißt ehrenamtlich zu spielen?", "Kein Geld dafür zu bekommen.", "»Das heißt, du bekommst kein Geld dafür.«"),
                ("Wer brachte sie auf die Idee ehrenamtlich zu spielen?", "Eine kirchliche Organisation.", "»durch diese kirchliche Organisation sind wir auf den Gedanken gekommen«."),
                ("Wen unterstützt das Ensemble durch seine Musik?", "Die Dritte-Welt-Länder. / Menschen, die Hilfe brauchen.", "Države tretjega sveta."),
                ("Wie kam Rebekka zu diesem Ensemble?", "Durch ihren Bruder.", "Brat je igral v triu in jo povabil."),
                ("Welche Bedeutung hat die ehrenamtliche Arbeit für Rebekka?", "Verbindung von Spaß. / Man tut etwas Gutes. / Menschen in der Welt zu helfen.",
                 "Zadošča en od razlogov, ki jih navede."),
                ("Was muss Rebekka noch in der Schule machen?", "Das Abitur.", "Maturo."),
                ("Wohin plant sie zu gehen?", "Nach Afrika. / Nach Ghana.", "»nach Afrika …, genauer gesagt nach Ghana«."),
                ("Welche Fächer wird sie dort unterrichten?", "Mathematik und Englisch.", "Navesti moraš oba predmeta."),
                ("Wie lange dauert die Arbeit?", "2 Monate.", "»zwei Monate lang«."),
            ], ("Was ist Rebekka?", "Eine Hobbymusikerin."), navodilo="Antworten Sie kurz."),
        ],
    },
    3: [
        PIS("E-Mail", "Sie sind Anika/Tomaž Kos. An der Infotafel in der Schule sahen Sie ein Plakat von dem Klagenfurter Verein für freiwillige Arbeit. "
            "Es werden Mitarbeiter für Sommerferien gesucht. Schreiben Sie eine E-Mail an den Verein (vereinfreiwillig@mail.com) und:\n\n"
            "Vergessen Sie bitte nicht Anrede und Gruß.", [
            "melden Sie sich und erklären Sie, wann Sie Zeit haben,", "erklären Sie, was Sie machen möchten und warum,", "beschreiben Sie Ihre bisherigen Erfahrungen,",
            "erklären Sie, was freiwillige Arbeit für Sie persönlich bedeutet.",
        ], "150–180", [
            "## Zgradba e-pisma",
            ("Polje BETREFF, nagovor »Sehr geehrte Damen und Herren,«.", "Vljudno, z vikanjem."),
            ("1.–3. iztočnica: prijava in termin; kaj bi delal in zakaj; dosedanje izkušnje.", "Vsaki iztočnici svoj odstavek."),
            ("4. iztočnica: kaj ti pomeni prostovoljno delo (pomagati, novi ljudje, izkušnje).", "»Für mich bedeutet freiwillige Arbeit …«"),
            ("Pozdrav »Mit freundlichen Grüßen« in ime.", "150–180 besed."),
        ], 12),
        AUF("Schreiben Sie einen Aufsatz zum folgenden Thema.", ["Vergleichen und beurteilen Sie die unterschiedlichen Freiheitsvorstellungen in der Erzählung."], "250–300", [
            "## Načrt",
            ("Uvod: avtorica, delo (Birgit Vanderbeke, „Geld oder Leben“) in teza.", "To leto je bila tema ena sama."),
            ("Jedro: katere predstave o svobodi se pojavijo in kdo jih zastopa (npr. oče, mati, pripovedovalka).", "Navezuj se na konkretne prizore."),
            ("Primerjava in presoja: kaj ponuja in kaj stane vsaka od predstav.", "Dokazi iz besedila."),
            ("Sklep: lastno vrednotenje.", "250–300 besed."),
        ], 18, delo="Birgit Vanderbeke: „Geld oder Leben“"),
    ],
}
