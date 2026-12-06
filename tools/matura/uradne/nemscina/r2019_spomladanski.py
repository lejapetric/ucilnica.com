# Nemščina, spomladanski rok 2019 (M191-251-1-1/2/3 osnovna, M191-252-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M191-251-1-4; razlage so naše. Transkripcij posnetkov RIC za ta rok ni objavil,
# zato razlage pri poli 2 izhajajo iz ključa in nalog.
LETO, ROK = 2019, "spomladanski"
DATUM = "četrtek, 6. junij 2019"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m191-251-1-1/2019100912540765/?m=1570618447", 2: "https://www.ric.si/mma/m191-251-1-2/2019100912540811/?m=1570618448", 3: "https://www.ric.si/mma/m191-251-1-3/2019100912540926/?m=1570618449"},
    "VR": {1: "https://www.ric.si/mma/m191-252-1-1/2019100912541141/?m=1570618451", 2: "https://www.ric.si/mma/m191-252-1-2/2019100912541286/?m=1570618452", 3: "https://www.ric.si/mma/m191-252-1-3/2019100912541305/?m=1570618453"},
    "ocenjevanje": "https://www.ric.si/mma/m191-251-1-4/2019100912541071/?m=1570618450",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2019100912555606",
}
TOCKE = {("OR", 1): 43, ("OR", 2): 12, ("OR", 3): 37, ("VR", 1): 43, ("VR", 2): 12, ("VR", 3): 36}

VIRI = {
    "„Das ist mein Lebensstil“": ("Nach: Badische Zeitung, 31. 10. 2013", "Intervju z Güntrom Wamserjem, ki je na konju prejahal Ameriko od Ognjene zemlje do Aljaske."),
    "Knallhart auf der Brooklyn Bridge": ("Nach: Presse und Sprache, Mai 2014", "Članek o Nemki Ariane Hundt, ki je v New Yorku ustanovila uspešno podjetje za fitnes."),
    "Arktis und Antarktis – Eisige Extreme": ("Nach: wissen.de, 25. 10. 2013", "Kratko besedilo o razlikah med Arktiko in Antarktiko. Besedilo z vrzelmi."),
    "Safer Internet Day": ("Nach: helles-koepfchen.de, 2015", "Besedilo o dnevu varnejšega interneta in nevarnostih na spletu. Za vsako vrzel izbereš eno od štirih možnosti."),
    "Müsst ihr jetzt ganz auf Fleisch verzichten?": ("Nach: tivi.de, 2015", "Kratka novica o opozorilu WHO glede predelanega mesa. Besede v oklepajih so ob vrzelih."),
    "Sonnenfinsternis in Spitzbergen": ("Nach: spiegel.de, 2015", "Potopis fotografa Michaela Martina, ki je na Svalbardu iskal mesto za fotografiranje sončnega mrka."),
    "3-D-Drucker schaffen immer komplexere Produkte": ("Nach: Stern, Nr. 37, 2016", "Članek o 3D-tiskanju: od kljuna za tukana do tiskanja s steklom in več materiali hkrati."),
    "Schnelles Abnehmen: Vorsicht ist geboten!": ("Nach: healthexpress.de, 2015", "Kratko besedilo o nevarnostih radikalnih diet. Besedilo z vrzelmi."),
    "Bolivien verbietet Salzstreuer in Restaurants": ("Nach: faz.net, 2015", "Novica o bolivijski prepovedi solnic v restavracijah. Besede v oklepajih so ob vrzelih."),
    "Delfine – kleine Wale": ("Nach: 3sat.de, 2015", "Poljudno besedilo o delfinih; podčrtane dele je treba preoblikovati."),
    "IKEA in Deutschland": ("Slušni posnetek RIC", "Prispevek o zgodovini in uspehu podjetja IKEA v Nemčiji."),
    "Die Natureisbahn in Davos": ("Slušni posnetek RIC", "Prispevek o naravnem drsališču v Davosu."),
}

DAVOS = ERG("Die Natureisbahn in Davos", [
    ("Martin Hänggi trainiert Eisschnelllauf seit ___ Jahren.", "15", "Število iz posnetka (ključ: 15)."),
    ("Die Eisbahn hat vor 140 Jahren der ___ Eislaufverband bekannt gemacht.", "britische", "Pridevnik pred samostalnikom: »der britische Eislaufverband«."),
    ("Im Sommer wird die Bahn von ___ benutzt.", "Leichtathleten / Athleten", "Poleti je na tem mestu atletska steza."),
    ("Von der Eisfläche wird jeden Tag zuerst ___ entfernt.", "Schnee", "Najprej odstranijo sneg, nato led polijejo."),
    ("Seit ___ sorgen Eismacher traditionell für gutes Eis.", "1877 / Generationen", "Ključ sprejme letnico ali »seit Generationen«."),
    ("Für die Amateur-Eisläufer dauert die Saison in Davos bis ___.", "(Ende) Februar / Ende Februar", "Sezona za rekreativce traja do konca februarja."),
], ("Die Natureisbahn in Davos ist größer als zwei ___.", "Fußballfelder"), navodilo="Ergänzen Sie sinngemäß.")

OR = {
    1: {
        "A": [
            ZU("„Das ist mein Lebensstil“", {
                "A": "Was war der Grund dafür, dass man Sie nicht in die USA ließ?", "B": "Wie haben Sie sich dieses Abenteuer eigentlich ermöglicht?",
                "C": "Waren Sie alleine unterwegs oder in Gesellschaft von Freunden?", "D": "Wieso haben Sie sich so plötzlich für die Reise entschieden?",
                "E": "Was ist das Besondere an einer Reise mit dem Pferd?", "F": "War das ein sehr harter Schlag für Sie?",
                "G": "Wie geht es jetzt in Ihrem Leben weiter?", "H": "Von wem haben Sie die Mustangs bekommen?", "I": "Wie lange waren Sie unterwegs?",
            }, [
                ("Textteil 1 (Pferde sind kein Transportmittel)", "E", "Konji so sopotniki, odpirajo vrata do domačinov in pridejo, kamor vozila ne morejo."),
                ("Textteil 2 (mit zwei Pferden angefangen, ab Ecuador die Begleiterin)", "C", "Odgovor pove, s kom je potoval."),
                ("Textteil 3 (die Pferde waren krank geworden)", "A", "Razlog za prepoved vstopa so bila protitelesa po bolezni. H je past: mustange so posvojili, kdo jih je dal, ni rečeno."),
                ("Textteil 4 (enttäuscht, keine Motivation mehr)", "F", "Razočaranje: razmišljal je, da bi odnehal."),
                ("Textteil 5 (Ersparnisse, Vorträge, Bücher, keine Sponsoren)", "B", "Kako je potovanje financiral. D je past: odločitev ni bila nenadna (štiri leta priprav)."),
                ("Textteil 6 (noch einige Jahre in Nordamerika)", "G", "Načrti za prihodnost."),
            ], ("Textteil 0 (vier Jahre Vorbereitung, zwanzig Jahre unterwegs)", "I"),
               navodilo="Lesen Sie zuerst die Textteile von 1 bis 6. Lesen Sie dann die Fragen (A bis H) und entscheiden Sie, welche Frage am besten zu welchem "
                        "Textteil passt. Sie dürfen jede Frage und jeden Textteil nur einmal verwenden. Zwei Fragen sind zu viel."),
            FR("Knallhart auf der Brooklyn Bridge", [
                ("Wodurch wollte Ariane Hundt ihrem Unternehmen zum Erfolg verhelfen?", "Mit dem ungewöhnlichen Standort.",
                 "S treningom na Brooklynskem mostu se je hotela ločiti od konkurence. Samo »Brooklyn Bridge« ni sprejeto."),
                ("Wie viele Leute hatten die Absicht, an ihrem ersten Kurs teilzunehmen?", "Drei.", "Prijavili so se trije, prišel ni nihče."),
                ("Was war für den ersten großen Erfolg des Unternehmens entscheidend?", "Ein Bericht des Fernsehsenders ABC.", "»Der große Durchbruch kam aber mit einem Bericht des Fernsehsenders ABC.«"),
                ("Mit welchem Programm verdient Ariane Hundt das meiste Geld?", "Mit „Slim&Strong“.", "To je njen »Brot-und-Butter-Geschäft«."),
                ("Wer ist für die Werbung des Unternehmens von Ariane Hundt verantwortlich?", "Praktikanten.", "Pripravniki skrbijo za družbena omrežja in marketing."),
                ("Welche persönliche Erfahrung bewirkte die Gründung von Brooklyn Bridge Boot Camp?", "Sie fühlte ihre Arme und Beine nicht richtig. / Das krumme Sitzen und die hohe Arbeitsbelastung.",
                 "Za pisalno mizo ni več čutila rok in nog, zato se je odločila živeti drugače."),
            ], ("Wo lebt Ariane heute?", "In New York."), navodilo="Beantworten Sie kurz die Fragen. Die richtigen Lösungen finden Sie nur im Text."),
            ERG("Knallhart auf der Brooklyn Bridge", [
                ("Als sie klein war, lebte Ariane in ___.", "Deutschland / Bayern / Waging am See", "Otroška posteljica v Waging am See na Bavarskem."),
                ("Trotz der Schwierigkeiten am Anfang wollte Ariane nicht ___.", "aufgeben / aufhören", "»Aber Ariane gab nicht auf.«"),
                ("Peter Wild half ihr bekannt zu werden, indem er von der Brooklyn Bridge ___ sendete.", "Wetterprognosen", "Vremenar je napoved podajal pred mostom."),
                ("Wem der Standort New York nicht ausreicht, kann an einem Programm in ___ teilnehmen.", "Costa Rica", "»eine Fitness-Freizeit in Costa Rica«."),
                ("Arianes eigentliches Ziel ist es, bei den Kunden ___ zu erreichen.", "ein gutes Körpergefühl", "»nicht so sehr um sportliche Leistung, sondern mehr um ein gutes Körpergefühl«."),
                ("Ihr jetziger Beruf ist ihre ___.", "Leidenschaft / Traum / Traumberuf / Liebe", "»Jetzt mache ich das, wofür ich eine Leidenschaft habe.«"),
            ], ("Ariane Hundt leitet ein Fitness-Unternehmen in ___.", "New York"), navodilo="Ergänzen Sie die Sätze. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LU("Arktis und Antarktis – Eisige Extreme", [
                ("kälter", "Primernik: »noch viel, viel kälter«."),
                ("als", "Primerjava: »unterschiedlicher, als man denkt«."),
                ("können / könnten / werden", "»sich dem Gefrierpunkt nähern können«."),
                ("sind / bleiben", "»sind … Temperaturen … üblich« (množina)."),
                ("ist / steht / liegt", "»Der Rekord liegt bei …«."),
                ("wurde / war", "Trpnik v pretekliku: »wurde 1983 … gemessen«."),
                ("dem / welchem", "Oziralni zaimek po predlogu: »auf dem … Packeis schwimmt«."),
                ("um", "»es handelt sich um« (gre za)."),
                ("höchste", "Presežnik: »Der höchste Punkt«, nasprotje od »der tiefste«."),
                ("unter", "»unter dem Meeresspiegel« (pod morsko gladino)."),
            ], "kalt", navodilo="Lesen Sie den Text und ergänzen Sie sinngemäß."),
            LMC("Safer Internet Day", [
                (["aufmerksam", "bedeutsam", "bemerkbar", "erkennbar"], "A", "»auf etwas aufmerksam machen« (opozoriti na)."),
                (["diesen", "dieser", "dieses", "diesem"], "D", "»an diesem Tag« (dajalnik moškega spola)."),
                (["fällen", "fordern", "fördern", "fehlen"], "C", "»die Sicherheit fördern« (spodbujati). »fordern« pomeni zahtevati."),
                (["nachzudenken", "auszudenken", "wegzudenken", "mitzudenken"], "C", "»nicht mehr wegzudenken« (ne moremo si več predstavljati brez)."),
                (["in", "zu", "bei", "aus"], "D", "Stalna zveza »aus allen Ecken sprießen« (rasti kot gobe po dežju)."),
                (["Orte", "Möglichkeiten", "Fälle", "Beispiele"], "B", "»neue Möglichkeiten eröffnen«."),
                (["Absichten", "Aussichten", "Einsichten", "Ansichten"], "A", "»für zweifelhafte und kriminelle Absichten« (nameni)."),
                (["Umgang", "Ausgang", "Eingang", "Zugang"], "A", "»der Umgang mit Daten« (ravnanje s podatki)."),
                (["Was", "Wer", "Wo", "Wen"], "C", "»Wo liegen die Gefahren?«"),
                (["mir", "dich", "sich", "dir"], "B", "Povratni zaimek za »du« v tožilniku: »wie kannst du dich schützen«."),
            ], (["jährig", "jährige", "jährliche", "jährlich"], "D"),
               navodilo="Lesen Sie den Text und markieren Sie für jede Lücke den Buchstaben (A, B, C oder D) mit der richtigen Lösung. Nur eine Antwort ist richtig."),
            WB("Müsst ihr jetzt ganz auf Fleisch verzichten?", [
                ("Brot mit Butter", "Butterbrot / Butterbrötchen", "Zloženka: »auf dem Butterbrot«."),
                ("Warnung", "gewarnt", "Deležnik za perfekt: »hat … gewarnt«."),
                ("Schaden", "schädliche", "Pridevnik: »schädliche Stoffe«."),
                ("Betonung", "betont", "»haben … betont«."),
                ("riskieren", "Risiko", "»das Risiko erhöhen«."),
            ], ("deutsch", "Deutsche"), navodilo="Lesen Sie den Text und ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
        ],
    },
    2: {
        "A": [
            RF("IKEA in Deutschland", [
                ("IKEA gibt es in Skandinavien schon seit 15 Jahren.", "F", "Podatek v posnetku je drugačen (ključ: F); IKEA je v Skandinaviji precej starejša."),
                ("In Deutschland gibt es 44 000 Mitarbeiter bei IKEA.", "F", "Številka se s posnetkom ne ujema (ključ: F)."),
                ("IKEA legt großen Wert auf ein gutes Arbeitsklima.", "R", "Dobro delovno vzdušje in to, da smeš delati napake, prispevata k uspehu."),
                ("IKEA Deutschland setzt sich für die saubere Natur ein.", "R", "Les izvira iz posebej upravljanih gozdov."),
                ("IKEA war dem ostdeutschen Markt unbekannt.", "F", "Ključ: F. Posnetek omenja, da je bilo po združitvi treba osvojiti vzhodnonemške kupce, ne pa, da IKEE tam niso poznali."),
                ("Die 68-er Generation glaubt noch immer an IKEA.", "R", "Generacija '68 je IKEI ostala zvesta."),
            ], ("Der erste IKEA-Markt in Deutschland war in Eching bei München.", "R"), navodilo="Markieren Sie in der Tabelle, ob folgende Behauptungen richtig (R) oder falsch (F) sind."),
        ],
        "B": [DAVOS],
    },
    3: [
        PIS("E-Mail", "Sie sind Vasja Podgornik. Vor einem Jahr haben Sie bei einem Schüleraustausch Katrin aus Graz kennen gelernt. Sie schreiben ihr eine E-Mail, in der Sie:\n\n"
            "Vergessen Sie bitte nicht Anrede und Gruß. (Von: vasja.podgornik@gmail.com, An: katrin123@gmail.com, Betreff: ___)", [
            "ihr mitteilen, wie es Ihnen jetzt geht,", "ihr über Ihre Zukunftspläne erzählen,", "sie zu einem aktiven Wochenende in Ihrem Heimatort einladen.",
        ], "120–150", [
            "## Zgradba neformalnega e-sporočila",
            ("Zadeva in nagovor (»Liebe Katrin,«).", "Neformalni slog, »du«."),
            ("1. iztočnica: kako si (šola, matura, prosti čas).", "Sedanjik in perfekt."),
            ("2. iztočnica: načrti po maturi (študij, delo, potovanje).", "Prihodnjik ali »ich habe vor, … zu …«."),
            ("3. iztočnica: povabilo na aktiven vikend (pohod, kolo, kajak) z datumom in programom.", "»Hast du Lust, …?«"),
            ("Pozdrav (»Liebe Grüße«) in ime.", "120–150 besed."),
        ], 18),
        AUF("Schreiben Sie einen Aufsatz zu einem der beiden Themen. Unterstreichen Sie das gewählte Thema. Drücken Sie Ihre eigene Meinung aus "
            "und führen Sie möglichst viele Beispiele bzw. Argumente an.", ["Thema 1: Ist Mode Lust oder Zwang?", "Thema 2: Braucht man freiwillige Arbeit?"], "220–250", [
            "## Načrt",
            ("Uvod: tema in stališče.", "Naslov teme podčrtaj."),
            ("1. tema: moda kot izražanje sebe proti pritisku vrstnikov, reklam in družbenih omrežij.", "Primeri iz šole."),
            ("2. tema: prostovoljstvo (gasilci, domovi za starejše, tabori); koristi za družbo in prostovoljca.", "Lastna izkušnja."),
            ("Jedro: 2–3 odstavki z argumenti in primeri; povezovalci.", "Zahtevnejše strukture."),
            ("Sklep: stališče z drugimi besedami.", "220–250 besed."),
        ], 19),
    ],
}

VR = {
    1: {
        "A": [
            MC("Sonnenfinsternis in Spitzbergen", [
                ("Am Flughafen von Longyearbyen bekommt man", ["Broschüren über die Notunterkünfte.", "ein Verzeichnis der Notunterkünfte.", "bei Bedarf auch eine Notunterkunft."], "B",
                 "Uradnik je dal brošuro o mrku in »eine Liste möglicher Notunterkünfte«."),
                ("Der Autor war", ["noch nie bei Mary Ann zu Gast.", "schon oft bei Mary Ann zu Gast.", "sehr selten bei Mary Ann zu Gast."], "B",
                 "Mary Ann's Polarriggen je njegov »Stammquartier« (stalno prenočišče)."),
                ("Es sieht so aus, als ob die Gäste von Mary Ann", ["gerade erst angereist wären.", "sich nicht viel zu erzählen hätten.", "sich schon früher begegnet wären."], "C",
                 "Lovci na mrke »sich alle zu kennen scheinen«."),
                ("Der Polar-Guide Christian Bruttel", ["hat einen deutschen Touristen gerettet.", "ist von einem Eisbären verletzt worden.", "hat einen Platz für die Sonnenfinsternis gesucht."], "C",
                 "Z njim so deset ur iskali popoln kraj. Ranjen je bil turist, ne vodnik."),
                ("Für die Finsternisfans ist der Berg Moskushornet", ["der beste Besichtigungspunkt.", "der meistbesuchte Besichtigungspunkt.", "der kälteste Besichtigungspunkt."], "A",
                 "Ponuja prost pogled na vse strani; večina pa se zbere v dolini Adventdalen."),
                ("Die Finsternisfans fahren früh am Morgen los,", ["nur wenn es ganz wolkenlos ist.", "auch wenn das Wetter schlecht ist.", "nur wenn es nicht zu kalt ist."], "B",
                 "Tudi če bo oblačno, se bodo veselili samote pokrajine."),
            ], ("Michael Martin will in Spitzbergen", ["ein günstiges Schneemobil mieten.", "die schönen Gebäude bewundern.", "die Sonnenfinsternis fotografieren."], "C"),
               navodilo="Markieren Sie die richtige Antwort (A, B oder C). Nur eine Antwort ist richtig."),
            FR("3-D-Drucker schaffen immer komplexere Produkte", [
                ("Was für eine Verletzung hatte Tieta?", "Ein Teil des Schnabels fehlte.", "»fehlte ein großer Teil des ausladenden Schnabels«."),
                ("Womit konnte sich Tieta anfangs das Fressen erleichtern?", "Mit der intakten unteren Schnabelhälfte. / Mit dem Werfen des Futters.",
                 "Hrano je s spodnjo polovico kljuna vrgla v zrak. Samo »Mit Obst« ni sprejeto."),
                ("Wann wurde Tietas Problem gelöst?", "Ende Juli. / Als sie eine Prothese bekam.", "»Ende Juli hatte die Tortur ein Ende.«"),
                ("Was nimmt man sich bei der Entwicklung des 3-D-Druckers als Vorbild?", "Die Natur.", "Načelo, »das der Natur abgeschaut wurde«: plast za plastjo."),
                ("Wo bekommt man die meisten Bestandteile für den 3-D-Drucker?", "Im Handel.", "»sämtliche Komponenten sind bereits heute im Handel erhältlich«."),
                ("In welchem Zustand sind die Materialien vor dem Drucken?", "Flüssig. / Geschmolzen. / Tröpfchen.", "»zu Tröpfchen geschmolzen«."),
            ], ("Nach wem wurde Tieta benannt?", "Nach der Heldin aus einer brasilianischen Telenovela."),
               navodilo="Beantworten Sie kurz die Fragen. Die richtigen Lösungen finden Sie nur im Text."),
            ERG("3-D-Drucker schaffen immer komplexere Produkte", [
                ("In Lateinamerika sollte Tieta illegal von ___ verkauft werden.", "Tierschmugglern", "Rešena je bila iz »Tierschmugglergehege«; ta beseda sama ni sprejeta."),
                ("Moderne Prothesen werden aus ___ Kunstfasern hergestellt.", "bioverträglichen", "»Prothesen aus bioverträglichen Kunststoffen«."),
                ("Das 3-D-Drucken könnte in der Zukunft ___ ersetzen.", "Fabriken / Firmen / Arbeiter", "»eine Fabrikation ohne Fabriken«."),
                ("In Boston wurde das erste Mal ___ für das Drucken verwendet.", "Glas", "MIT je prvič tiskal s steklom."),
                ("Bis vor kurzem konnten beim 3-D-Drucken höchstens ___ verschiedene Materialien gleichzeitig verwendet werden.", "drei",
                 "»Drei unterschiedliche Stoffe … war bislang bereits der Gipfel des Möglichen.«"),
                ("Auch für zuhause kann man sich einen einfachen 3-D-Drucker ___.", "leisten / kaufen / anschaffen", "Preprosti tiskalniki so »für Normalverbraucher erschwinglich«."),
            ], ("Die Heldin der Telenovela und die Tucan-Dame teilten dasselbe ___.", "Schicksal"),
               navodilo="Ergänzen Sie die Sätze. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LU("Schnelles Abnehmen: Vorsicht ist geboten!", [
                ("soll / muss / sollte / möchte / will", "Naklonski glagol v trpniku: »erreicht werden soll«. »kann« ni sprejeto."),
                ("wäre", "Konjunktiv II: »wie schön wäre es, wenn …«."),
                ("Je", "Dvodelni veznik »je … desto«."),
                ("zu / nach", "»zu etwas greifen« (poseči po)."),
                ("sondern / aber", "»nicht nur …, sondern auch«."),
            ], "sich", navodilo="Lesen Sie den Text und ergänzen Sie sinngemäß."),
            WB("Bolivien verbietet Salzstreuer in Restaurants", [
                ("Angebot", "angebotenen", "Deležnik kot pridevnik, rodilnik množine: »der angebotenen Speisen«."),
                ("angeben", "Angaben", "»Nach Angaben der Regierung« (po podatkih)."),
                ("drei", "Drittel", "»ein Drittel der Bolivianer«."),
                ("Ursache", "verursacht", "Trpnik: »der … verursacht wird«."),
                ("fehlen", "fehlender", "Deležnik kot pridevnik po »wegen«: »wegen fehlender Kontrolluntersuchungen«."),
                ("Organisation für Gesundheit", "Gesundheitsorganisation", "Zloženka."),
                ("hoch", "hohen", "»den zu hohen Salzkonsum« (pri »hoch« izpade -c-)."),
                ("verringern", "Verringerung", "Samostalnik na -ung."),
                ("gewöhnen", "Gewohnheit / Gewöhnlichkeit", "»die verbreitete Gewohnheit« (navada)."),
                ("Heim", "heimischen / einheimischen / heimatlichen", "»die heimischen Küchen«. »heimlichen« (skrivnih) ni sprejeto."),
            ], ("Bolivien", "bolivianischen"), navodilo="Lesen Sie den Text und ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
            UM("Delfine – kleine Wale", [
                ("über ihre Kontaktaufnahme mit dem Menschen", "Außerdem gibt es immer wiederkehrende Berichte darüber, ___.",
                 "dass sie mit dem Menschen Kontakt aufnehmen / dass sie mit dem Menschen Kontakt aufgenommen haben", "Samostalniško zvezo razvežeš v odvisnik z »dass«."),
                ("der Rettung verletzter Artgenossen dient", "… ein angeborenes Verhalten, das ursächlich dazu dient, ___.",
                 "verletzte Artgenossen zu retten / dass verletzte Artgenossen gerettet werden", "Po »dazu dienen« sledi nedoločnik z »zu« ali odvisnik z »dass«."),
                ("Im Sommer 2005 entdeckte man", "Im Sommer 2005 ___ erstmals … eine neue Delfinart vor der Küste Nordaustraliens ___.", "wurde … entdeckt / war … entdeckt",
                 "Tvornik z »man« spremeniš v trpnik."),
                ("Für die gegenseitige Verständigung", "Sie nutzen akustische Signale, ___.",
                 "um sich gegenseitig zu verständigen / damit sie sich gegenseitig verständigen", "Predložno zvezo »für« razvežeš v namerni odvisnik."),
                ("auf der Suche nach Nahrung", "… die den Wanderungen der Lachse folgen, ___.",
                 "wenn sie nach Nahrung suchen / während sie nach Nahrung suchen / um nach Nahrung zu suchen", "Samostalnik »die Suche« postane glagol »suchen«."),
            ], ("ihren kindlich wirkenden Gesichtszügen", "ihren Gesichtszügen, die kindlich wirken"),
               navodilo="Lesen Sie den Text und formen Sie die unterstrichenen Satzteile um."),
        ],
    },
    2: {
        "A": [
            FR("IKEA in Deutschland", [
                ("Mit welchen drei Produkten begann IKEA das Geschäft in Skandinavien?", "Mit Wäscheklammern, Bleistiften und Streichhölzern.", "Za točko moraš navesti vse tri izdelke."),
                ("Wie löste IKEA das Problem mit den Billy-Regalen?", "Durch eine Rückrufaktion. / Durch Produktionsänderung.", "Ključ sprejme odpoklic izdelka ali spremembo proizvodnje."),
                ("Was trägt zum Erfolg von IKEA bei?", "Gutes Arbeitsklima. / Gutes Betriebsklima. / Man darf Fehler machen.", "Dobro vzdušje med zaposlenimi."),
                ("Woher stammt das Holz, das IKEA zur Produktion verwendet?", "Aus Spezialforstungen.", "Iz posebej urejenih gozdov."),
                ("Was war die schwierigste Aufgabe für IKEA nach der Wiedervereinigung?", "Ostdeutschland zu erobern. / Neue Kunden zu bekommen.", "Pridobiti kupce v vzhodni Nemčiji."),
                ("Wer ist IKEA bis heute treu geblieben?", "Studenten. / Die 68-er Generation. / Kunden.", "Ključ sprejme več odgovorov."),
            ], ("Seit wann gibt es IKEA in Deutschland?", "Seit dem 14. 10. 1974."), navodilo="Antworten Sie kurz."),
        ],
        "B": [DAVOS],
    },
    3: [
        PIS("Leserbrief", "Sie sind Vasja Podgornik. In der „Kronenzeitung“ lasen Sie einen Beitrag mit dem Titel: „Lehrkräfte und Ärzte verlangen Handyverbot in den Schulen“. "
            "Schreiben Sie an die Redaktion der Zeitung einen Leserbrief, in dem Sie sich zu folgenden Punkten äußern:\n\n"
            "Vergessen Sie bitte nicht Anrede und Gruß. (Von: vasja.podgornik@gmail.com, An: leser@kronenzeitung.at, Betreff: ___)", [
            "warum Sie diese Aktion überrascht oder nicht überrascht,", "wie die Situation in Ihrem Land aussieht,", "wie Ihre persönliche Meinung zu diesem Thema ist.",
        ], "150–180", [
            "## Zgradba bralskega pisma",
            ("Zadeva, nagovor (»Sehr geehrte Damen und Herren,«) in sklic na članek.", "Uradni slog."),
            ("1. iztočnica: ali te zahteva preseneča in zakaj.", "»Es überrascht mich (nicht), dass …«"),
            ("2. iztočnica: pravila v slovenskih šolah (šolski red, telefoni v omaricah, izjeme).", "Sedanjik, trpnik."),
            ("3. iztočnica: lastno mnenje z argumenti za in proti.", "»Meiner Meinung nach …«"),
            ("Pozdrav (»Mit freundlichen Grüßen«) in ime.", "150–180 besed."),
        ], 18),
        AUF("Schreiben Sie einen Aufsatz zum folgenden Thema.", ["Freunde und Freundschaft im Roman"], "250–300", [
            "## Načrt",
            ("Uvod: avtorica, delo (Milena Michiko Flašar, „Ich nannte ihn Krawatte“) in teza o prijateljstvu.", "To leto je bila tema ena sama."),
            ("Jedro: nenavadno prijateljstvo med Hirom in Ohara Tetsujem na klopi v parku; kaj si zaupata in zakaj.", "Navezuj se na konkretne prizore."),
            ("Pretekla prijateljstva obeh likov in kako ju je zaznamovala izguba.", "Dokazi iz besedila."),
            ("Sklep: kaj roman pove o prijateljstvu; lastno vrednotenje.", "250–300 besed."),
        ], 18, delo="Milena Michiko Flašar: „Ich nannte ihn Krawatte“"),
    ],
}
