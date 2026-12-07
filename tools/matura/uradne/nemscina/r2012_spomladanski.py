# Nemščina, spomladanski rok 2012 (M121-251-1-1/2/3 osnovna, M121-252-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M121-251-1-4; razlage so naše. Pola 2 ima ta rok dve nalogi po 10 točk.
LETO, ROK = 2012, "spomladanski"
DATUM = "ponedeljek, 11. junij 2012"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m121-251-1-1/2012101112425796/?m=1349952177", 2: "https://www.ric.si/mma/m121-251-1-2/2012101112425857/?m=1349952178", 3: "https://www.ric.si/mma/m121-251-1-3/2012101112425999/?m=1349952179"},
    "VR": {1: "https://www.ric.si/mma/m121-252-1-1/2012101112430170/?m=1349952181", 2: "https://www.ric.si/mma/m121-252-1-2/2012101112430267/?m=1349952182", 3: "https://www.ric.si/mma/m121-252-1-3/2012101112430369/?m=1349952183"},
    "ocenjevanje": "https://www.ric.si/mma/m121-251-1-4/2012101112430011/?m=1349952180",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2012101113005970",
}
TOCKE = {("OR", 1): 43, ("OR", 2): 20, ("OR", 3): 30, ("VR", 1): 43, ("VR", 2): 20, ("VR", 3): 30}

VIRI = {
    "Willkommen in Amerika": ("Nach: Deutsch perfekt, 11/2008", "Nemški filmski ustvarjalci v Hollywoodu: Marc Forster, Oliver Hirschbiegel, Alexandra Maria Lara."),
    "Deutschlandreise – Die schönsten Reiseziele im Süden Deutschlands": ("Nach: Deutsch perfekt, 4/2010", "Bavarska kot najljubši cilj Nemcev: jezera, gradovi, mesta."),
    "Neue Urlaubstrends": ("Nach: Deutsch perfekt, 8/2010", "Kako potujejo Nemci. Vrzeli dopolniš z besedami iz okvirja."),
    "Diebe beim Training": ("Nach: www.sowieso.de, 2011", "Kratka novica o vlomu v prazno stavbo. Besede v oklepajih so ob vrzelih."),
    "Das Krokodil im Kanalsystem": ("Nach: Österreich Spiegel, 52/2010", "Mestna legenda o krokodilih v kanalizaciji. Besedilo z vrzelmi."),
    "Wie viele Superstars braucht ein Spitzenteam?": ("Nach: tv14, Nr. 18/2011", "Analiza nemškega nogometa: zvezdniki ali sistem igre."),
    "Was macht ein Monument zum Mythos?": ("Nach: tv14, Nr. 18/2011", "Članek o sfingi v Gizi, legendah o njej in njenem propadanju."),
    "Tipps für die Zeitplanung: Weniger ist mehr!": ("Nach: gnl.fid-newsletter.de, 2011", "Nasveti za načrtovanje časa. Besedilo z vrzelmi."),
    "Erste Hilfe bei Sonnenbrand": ("Nach: H. Erb, gnl.fid-newsletter.de, 2011", "Kaj storiti ob sončnih opeklinah. Za vsako vrzel izbereš eno od štirih možnosti."),
    "Das Leben der Schimpansenforscherin": ("Nach: JÖ, 1/2010", "Kratko besedilo o Jane Goodall. Besede v oklepajih so ob vrzelih."),
    "El Hierro": ("Nach: Bayern 2, 2011", "Prispevek o kanarskem otoku El Hierro, ki želi postati najbolj zelen otok Evrope."),
    "Interview mit Kai Pflaume": ("Nach: Bayern 1, 2011", "Radijski intervju s televizijskim voditeljem Kaijem Pflaumejem."),
}

HIERRO = RF("El Hierro", [
    ("Die kleinste Kanarische Insel hat eine eigene Erdölquelle.", "F", "Otok je odvisen od nafte; dizel uvažajo, večinoma iz Nigerije."),
    ("Ein einziges Kraftwerk versorgt die Insel mit Strom.", "R", "Doslej proizvaja elektriko ena dizelska elektrarna."),
    ("Neben dem alten Kraftwerk entsteht ein neues.", "R", "»Sie entsteht direkt nebenan.«"),
    ("In Zukunft kommen nur noch 20 000 Tonnen CO2 –Abgase in die Luft.", "F", "Izpustov bo 20 000 ton manj, ne 20 000 ton skupaj."),
    ("El Hierro will die grünste Insel Europas sein.", "R", "»El Hierro will Europas grünste Insel werden.«"),
    ("Die Autos auf der Insel werden bald nur mit Strom fahren.", "R", "Ves promet želijo čim prej preusmeriti na električne avtomobile."),
    ("Zur Zeit gibt es keine Biomasse-Projekte.", "F", "»Außerdem fördern wir zurzeit Biomasse-Projekte.«"),
    ("Ab 2018 gibt es auf der Insel nur biologische Landwirtschaft und Viehzucht.", "R", "Tako so se zavezali."),
    ("Javier Morales ist der mächtigste Mann auf der Insel.", "F", "Je podpredsednik in »der zweitmächtigste Mann der Insel«."),
    ("Er sorgt für die Modernisierung der Landwirtschaftspläne.", "R", "Odgovoren je za strateško načrtovanje kmetijstva."),
], ("Im Hafen von El Hierro wird ein Prestigeprojekt wahr.", "R"), navodilo="Markieren Sie in der Tabelle, ob folgende Behauptungen richtig (R) oder falsch (F) sind.")

OR = {
    1: {
        "A": [
            MC("Willkommen in Amerika", [
                ("Der 22. James-Bond-Film wurde", ["wie eine spektakuläre Oper gedreht.", "in Bregenz gedreht.", "in weniger als zehn Tagen gedreht."], "B",
                 "Bregenz je bil deset dni prizorišče snemanja."),
                ("Der Regisseur Marc Foster kommt aus", ["Bregenz.", "Deutschland.", "Hollywood."], "B", "»der erste Deutsche« iz bližine Ulma."),
                ("Marc Foster will in Hollywood", ["interessante Filme machen.", "junge deutsche Filmemacher treffen.", "mehr Geld mit Filmen verdienen."], "C",
                 "Privabljajo jih »größere Budgets, höhere Gagen und ein internationales Publikum«."),
                ("Nach dem Film Invasion war Hirschbiegel in Hollywood", ["ein gefragter deutscher Regisseur.", "ein nicht sehr gefragter deutscher Regisseur.",
                                                                           "mit der Meinung der Studios einverstanden."], "B", "Studii z njim niso več hoteli sodelovati."),
                ("Alexandra Maria Lara meint, dass deutsche Schauspieler", ["international sehr erfolgreich sind.", "nicht so viele Möglichkeiten haben.",
                                                                             "zurzeit viele Möglichkeiten haben."], "C", "»eine gute, chancenreiche Zeit für deutsche Schauspieler«."),
                ("Alexandra Maria Lara hat", ["eine schöne Berlinerin gespielt.", "in Untergang Traudl Junge gespielt.", "vor vielen Jahren in Hollywood gespielt."], "B",
                 "»Seit ihrer Rolle als Traudl Junge in Hirschbiegels Untergang …«; »schöne Berlinerin« opisuje njo samo."),
            ], ("Die Bregenzer Festspiele haben jedes Jahr", ["genau 18 000 Besucher.", "mehr als 18 000 Besucher.", "weniger als 18 000 Besucher."], "B"),
               navodilo="Markieren Sie den Buchstaben der richtigen Antwort."),
            FR("Deutschlandreise – Die schönsten Reiseziele im Süden Deutschlands", [
                ("Für welche Touristen ist die bayerische Landschaft besonders geeignet?", "Für Bergfreunde und Wassersportler.", "»eignet sich deshalb besonders für Bergfreunde und Wassersportler«."),
                ("Was ist das Symbol vom Königssee?", "Die (kleine) Kirche Bartolomä.", "»mit seinem Wahrzeichen, der kleinen Kirche Bartolomä«."),
                ("Wie kann man auf den Jenner fahren?", "Mit der Seilbahn.", "»fährt mit der Seilbahn auf den Jenner«."),
                ("Was kann man vom Jenner sehen?", "Den Königssee (und die Berge).", "»eine grandiose Aussicht auf den Königssee und die Berge«."),
                ("Warum sind Ferien auf dem Bauernhof für Erwachsene empfehlenswert?", "Sie können die Landschaft genießen (und sich erholen).", "Medtem ko se otroci igrajo z živalmi."),
                ("Welche bayerische Stadt sollte man sich unbedingt ansehen?", "München.", "»Auf keinen Fall sollten Sie die Landeshauptstadt München auslassen.«"),
            ], ("Was ist das Top-Reiseziel der Deutschen?", "Bayern"), navodilo="Beantworten Sie kurz die folgenden Fragen. Die richtigen Lösungen finden Sie nur im Text."),
            ERG("Deutschlandreise – Die schönsten Reiseziele im Süden Deutschlands", [
                ("Auf den Wanderungen im Nationalpark Berchtesgaden kann man nicht sehr häufige ___ sehen.", "Vogelarten (und Pflanzen)", "»seltene Vogelarten und Pflanzen«."),
                ("Auf den überall gelegenen ___ können auch nicht sehr gute Wanderer Ausflüge machen.", "Wanderwegen", "»Ein gut ausgebautes Netz von Wanderwegen«."),
                ("Wenn es windig ist, fahren im Chiemsee viele ___.", "Segelboote", "»Bei gutem Wind … ist er voll von Segelbooten.«"),
                ("Beim Bau des Schlosses Herrenchiemsee orientierte sich König Ludwig II nach ___.", "(dem Vorbild von) Versailles", "»nach dem Vorbild von Versailles«."),
                ("Besonders bekannt und sehenswert im Schloss ist der ___.", "Spiegelsaal", "»den berühmten Spiegelsaal«."),
                ("Sowohl die Touristen als auch die Deutschen haben Schwierigkeiten mit dem bayerischen ___.", "Dialekt", "Narečje je težko razumljivo tudi drugim Nemcem."),
            ], ("Bayern liegt im ___ von Deutschland.", "Südosten"), navodilo="Ergänzen Sie die Sätze. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LU("Neue Urlaubstrends", [
                ("aber", "Nasprotje: »schön und interessant, aber …«."),
                ("im", "»im Internet gebucht«."),
                ("deutschen", "Šibka končnica po »die«: »die deutschen Urlauber«."),
                ("etwa", "»etwa drei Viertel« (približno)."),
                ("beim / durch", "»beim Reisen« (pri potovanju)."),
                ("mehrmals", "»mehrmals pro Jahr«."),
                ("zu", "»zu Hause bleiben«."),
                ("geworden", "Perfekt: »sind … uninteressant geworden«."),
                ("größer", "»immer größer« (vedno večji)."),
                ("ökologisch", "Danes velja za okolju prijaznega."),
            ], "Urlaubsort", navodilo="Setzen Sie die entsprechenden Wörter aus dem Kasten in den unteren Text ein. Sie können jedes angegebene Wort nur einmal verwenden. "
                                      "Nicht alle Wörter passen in den Text. (Kasten: Urlaubsort, beim, durch, aber, größer, im, deutschen, zu, geworden, etwa, gewesen, "
                                      "ökologisch, deutsches, nach, wenig, mehrmals)"),
            WB("Diebe beim Training", [
                ("einbrechen", "Einbruch", "»einen Einbruch untersuchen«."),
                ("tun", "Täter", "»die Täter« (storilci)."),
                ("nicht bekannt", "unbekannten", "Šibka končnica po »die«: »die unbekannten Diebe«."),
                ("blicken", "Blick", "»ein einziger Blick«."),
                ("Vermutung", "vermutet", "Sedanjik: »Man vermutet, dass …«."),
            ], ("sicher", "Sicherheit"), navodilo="Lesen Sie den Text und ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
            LU("Das Krokodil im Kanalsystem", [
                ("aus", "»stammen aus« (izvirati iz)."),
                ("oder", "»ob sie wahr ist oder nicht«."),
                ("wie", "»verbreitet sich wie Feuer«."),
                ("dass", "»Es wird erzählt, dass …«."),
                ("die / eine", "»in die Toilette« (tožilnik, smer)."),
                ("ihre / eine / die", "»sich eine neue Heimat suchen«."),
                ("man", "»Krokodile fand man …«."),
                ("von", "Vršilec dejanja v trpniku: »von der Wiener Feuerwehr«."),
                ("über", "»Unklarheiten über« (nejasnosti glede)."),
                ("wird", "Trpnik: »wird … untergebracht«."),
            ], "im", navodilo="Lesen Sie den folgenden Text und ergänzen Sie sinngemäß."),
        ],
    },
    2: {
        "A": [HIERRO],
        "B": [
            ERG("Interview mit Kai Pflaume", [
                ("Das erste Mal war Kai ___ im Fernsehen zu sehen.", "1991", "»den ersten Auftritt im Fernsehen 1991«."),
                ("Er machte bei der Sendung Herzblatt als ___ mit.", "Kandidat", "»Da war ich Kandidat.«"),
                ("Er sagt, dass es kein ___ ist, nach 20 Jahren wieder bei ARD mitzumachen.", "Zufall", "»es ist kein Zufall«."),
                ("Seine neue Show, die „Klein gegen Groß” heißt, beginnt am ___.", "Samstag", "»Am Samstag startest du mit einer neuen Show.«"),
                ("Weil er kein Lampenfieber kennt, ___ er meistens einen Tag vor dem Auftritt gut.", "schläft", "»kann ich auch die Nacht vor der Sendung sehr gut schlafen«."),
                ("Nach dem entspannten Tiefschlaf in der Maske kann er sich sehr gut ___.", "konzentrieren", "»dann konzentriert man sich richtig«."),
                ("In seiner neuen Sendung treten acht Kinder auf, die besondere ___ haben.", "Fähigkeiten / Begabungen / Talente", "»8 Kinder mit besonderen Fähigkeiten und Begabungen«."),
                ("Am 27. ___ ist Kai 44 Jahre alt geworden.", "Mai", "»am 27. Mai«."),
                ("Er mag es sehr, wenn ihn ___ umgeben.", "Menschen / Freunde", "»der gerne Menschen um sich herum hat«."),
                ("Die ersten 22 Jahre hat er in der ___ verbracht.", "DDR / Ostdeutschland", "»ich bin mit 22 aus der DDR in Westen Deutschlands gekommen«."),
            ], ("Kai Pflaume kennen die Menschen aus dem ___.", "Fernsehen"), navodilo="Ergänzen Sie sinngemäß."),
        ],
    },
    3: [
        PIS("Brief", "Sie erhielten einen Brief von Ihrem Freund aus Dortmund, der seit Monaten eine glückliche Beziehung hat. Sie selbst aber haben im Moment "
            "Liebeskummer. Schreiben Sie Ihrem Freund einen Brief, in dem Sie:\n\nVergessen Sie bitte nicht Anrede und Gruß.", [
            "Ihre Sympathie beschreiben,", "über Ihr Problem berichten,", "ihn um Rat bitten.",
        ], "100–120", [
            "## Zgradba osebnega pisma",
            ("Kraj in datum, nagovor »Lieber Jan,« in zahvala za pismo.", "Neformalni slog, tikanje."),
            ("1. iztočnica: opis osebe, ki ti je všeč.", "Pridevniki za videz in značaj."),
            ("2. iztočnica: kaj je narobe (ne opazi te, ima nekoga drugega …).", "»Leider …«"),
            ("3. iztočnica: prošnja za nasvet.", "»Was würdest du an meiner Stelle tun?«"),
            ("Pozdrav »Liebe Grüße« in ime.", "100–120 besed."),
        ], 12),
        AUF("Schreiben Sie einen Aufsatz zu einem der beiden Themen. Unterstreichen Sie das gewählte Thema. Drücken Sie Ihre eigene Meinung aus "
            "und führen Sie möglichst viele Beispiele bzw. Argumente an.", ["Thema 1: Faszination Film…", "Thema 2: Anders sein…"], "220–250", [
            "## Načrt",
            ("Uvod: tema in stališče.", "Naslov teme podčrtaj."),
            ("1. tema: zakaj nas filmi privlačijo (zgodbe, igralci, učinki, beg iz vsakdana); primeri filmov.", "Primeri."),
            ("2. tema: biti drugačen; prednosti (izvirnost) in težave (izključenost, predsodki); strpnost.", "Primeri iz izkušenj."),
            ("Jedro: 2–3 odstavki z argumenti in primeri; povezovalci.", "Zahtevnejše strukture."),
            ("Sklep: stališče z drugimi besedami.", "220–250 besed."),
        ], 18),
    ],
}

VR = {
    1: {
        "A": [
            RF("Wie viele Superstars braucht ein Spitzenteam?", [
                ("Das Mannschaftsspiel ist wichtiger als Erfolg eines Einzelnen.", "R", "»Die Einzelspieler sind glänzend, aber das Team ist der Star.«"),
                ("Allein Götze, Großkreutz und Shinji sichern der Mannschaft BVB großen Erfolg.", "F", "Uspeh prinaša sistem igre, ne posamezniki."),
                ("Durch die Abgabe von drei bedeutendsten Spielern ist Mainz nicht mehr so stark.", "F", "»das Team erscheint nun nicht wirklich geschwächt«."),
                ("Bei BVB passen sich junge Spieler und Neuzugänger ohne Weiteres an die Spieltaktik an.", "R", "»haben kein Problem, sich sofort ins Spielsystem zu integrieren«."),
                ("Wegen Robben und Ribery spielt Bayern konsequent temporeicher und aggressiver.", "F", "Bayern je kljub zvezdnikom deloval počasno."),
                ("Jupp Heynckes ist gegen eine übertriebene Hervorhebung der individuellen Spieler.", "R",
                 "Ključ: R. Besedilo pravi, da je Heynckes sistem znova spremenil, medtem ko je bila doslej stalnica le individualna kakovost igralcev."),
            ], ("Der neue deutsche Fußball hat System.", "R"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            FR("Was macht ein Monument zum Mythos?", [
                ("Was machte Prinz Thutmosis, bevor er an der Sphinx für kurze Zeit einschlief?", "Er war auf Löwenjagd.", "»Erschöpft von einer Löwenjagd«."),
                ("Wen sah Prinz Thutmosis in seinem Traum?", "Den Sonnengott Ra.", "»Kein Geringerer als der Sonnengott Ra erscheint ihm.«"),
                ("Unter welcher Bedingung bekam Thutmosis den Thron?", "Er musste die Sphinx vom Sand befreien.", "»er muss allerdings den gewaltigen Körper der Sphinx vom Sand befreien«."),
                ("Wer sollte nach Überzeugung der alten Ägypter die Sphinx aufgestellt haben?", "Die Götter.", "»ein Monument, das die Götter selbst errichtet hatten«."),
                ("Was empfinden viele, die heute zur Sphinx pilgern, bei ihrer Wanderung?", "Sie fühlen sich den Kräften der Ewigkeit nahe.", "»an dem so mancher sich den Kräften der Ewigkeit nahe fühlt«."),
                ("Was gab der Sphinx bisher den besten Schutz?", "(Der) Sand.", "»Der Sarkophag aus Sand konservierte die Sphinx besser …«."),
            ], ("Welches Bauwerk hat die Fantasie von Archäologen und Abenteurern stark angeregt?", "die Sphinx"),
               navodilo="Beantworten Sie kurz die folgenden Fragen. Die richtigen Lösungen finden Sie nur im Text."),
            MC("Was macht ein Monument zum Mythos?", [
                ("Der Traum von Thutmosis verspricht dem jungen Prinzen,", ["König zu werden.", "den Sonnengott Ra zu treffen.", "seinen älteren Bruder wiederzusehen."], "A",
                 "Ra mu obljubi prestol."),
                ("Thutmosis erfüllt", ["Ras Befehl.", "Ras Traum.", "Ras Versprechen."], "A", "»Thutmosis tut, was Ra ihm befiehlt.« Obljubo izpolni Ra."),
                ("Wer das Mysterium der Sphinx enthüllt,", ["gelangt zum Vater des Schreckens.", "erhält die Möglichkeit, an das geheime Wissen zu gelangen.", "kennt keine Angst mehr."], "B",
                 "»der erhält einen Zugang zu geheimem Wissen«."),
                ("Die anerkannte archäologische Wissenschaft", ["glaubte lange Zeit nicht an das Bestehen des Tunnelsystems unter der Sphinx.",
                                                               "glaubt nicht mehr an das Bestehen des Tunnelsystems unter der Sphinx.",
                                                               "glaubte schon immer an das Bestehen des Tunnelsystems unter der Sphinx."], "A",
                 "»Von der etablierten Archäologie lange Zeit als Märchen abgetan«."),
                ("Die ägyptische Altertumsbehörde", ["hat keine offizielle Begründung.", "forscht mit offizieller Begründung weiter.", "erlaubt nicht, weiter zu forschen."], "C",
                 "»untersagt weiterführende Forschungen«."),
                ("Seit 1378 ist die Sphinx", ["mächtiger geworden.", "nackter Gewalt ausgesetzt.", "ohne Nase."], "C", "Leta 1378 ji je fanatik odbil nos."),
            ], ("Die Sphinx ist", ["das Grab eines Pharaons.", "das Plateau von Giseh.", "ein Menschenkopf auf einem Löwenkörper."], "C"),
               navodilo="Markieren Sie den Buchstaben der richtigen Antwort."),
        ],
        "B": [
            LU("Tipps für die Zeitplanung: Weniger ist mehr!", [
                ("auf", "»der Blick auf den Terminplaner«."),
                ("lässt", "»lässt sich lernen« (se da naučiti)."),
                ("was", "»alles, was …«."),
                ("dazu", "»jemanden dazu verführen, …«."),
                ("durch / weg / an", "»durchstreichen« (prečrtati)."),
                ("wenn / weil", "Pogoj: »Wenn Sie alles auf einmal tun wollen, …«."),
                ("nichts", "»gar nichts« (sploh nič)."),
                ("desto", "»je …, desto …« (bolj ko …, bolj …)."),
                ("Verfügung", "»zur Verfügung stehen«."),
                ("wären", "Konjunktiv II v pogojnem stavku: »Hätten Sie …, wären Sie …«."),
            ], "Weniger", navodilo="Lesen Sie den folgenden Text und ergänzen Sie sinngemäß."),
            LMC("Erste Hilfe bei Sonnenbrand", [
                (["bemerken", "vermeiden", "versorgen", "hüten"], "B", "»einen Sonnenbrand vermeiden« (preprečiti)."),
                (["lassen", "verursachen", "machen", "haben"], "A", "»lassen Ihre Haut schneller altern« (povzročijo, da se stara)."),
                (["obwohl", "bei", "trotzdem", "trotz"], "D", "Predlog z rodilnikom: »trotz aller Schutzmaßnahmen«."),
                (["meint", "spricht", "heißt", "sagt"], "C", "»Das heißt …« (to pomeni)."),
                (["Aufschlägen", "Vorschlägen", "Zuschlägen", "Umschlägen"], "D", "»feuchtkalte Umschläge« (obkladki)."),
                (["Stellen", "Plätze", "Partikeln", "Orte"], "A", "»die geröteten Stellen« (mesta na koži)."),
                (["liegen", "stehen", "stellen", "geben"], "D", "Ključ: D (»geben Sie ein Leinentuch darüber«)."),
                (["Sobald", "Sofort", "Solange", "Sowohl"], "A", "»Sobald sich der Quark erwärmt hat, …« (brž ko)."),
                (["Erhalten", "Erwerben", "Bekommen", "Befinden"], "C", "»Fieber bekommen« (dobiti vročino)."),
                (["gemein", "übel", "zornig", "müde"], "B", "»Ihnen wird übel« (slabo vam postane)."),
            ], (["bei", "mit", "für", "und"], "A"),
               navodilo="Lesen Sie den folgenden Text und markieren Sie für jede Lücke den Buchstaben (A, B, C oder D) mit der richtigen Lösung. Nur eine Antwort ist richtig."),
            WB("Das Leben der Schimpansenforscherin", [
                ("Spannung", "spannender", "Pridevnik z mešano končnico: »ein spannender Film«."),
                ("Beginn", "begann", "Preteklik: »begann vor über 50 Jahren«."),
                ("ergeben", "Ergebnisse", "»Ihre Ergebnisse machten Jane weltberühmt.«"),
                ("verwandt", "Verwandten", "»die nächsten Verwandten der Menschen«."),
                ("flüchten", "Flucht", "»Menschen auf der Flucht« (begunci)."),
            ], ("leben", "Lebens"), navodilo="Lesen Sie den Text und ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
        ],
    },
    2: {
        "A": [HIERRO],
        "B": [
            FR("Interview mit Kai Pflaume", [
                ("Wann war sein erster Fernsehauftritt?", "1991", "Pri oddaji »Herzblatt«."),
                ("Welche Rolle hatte er bei der Sendung „Herzblatt”?", "Er war Kandidat.", "Eden od treh fantov."),
                ("Was macht er nach 20 Jahren wieder?", "Er kommt zu ARD zurück.", "»dass ich … jetzt zu ARD zurückgekommen bin«."),
                ("Wie heißt seine neue Show?", "Klein gegen Groß (– das unglaubliche Duell)", "Ime oddaje."),
                ("Was kennt er vor dem Auftritt nicht?", "(Das) Lampenfieber.", "»dass ich das nicht habe«."),
                ("Wo schläft er unmittelbar vor der Sendung?", "In der Maske.", "Okoli 20 minut."),
                ("Was ist das Besondere an den Gästen, die in seiner neuen Sendung auftreten?", "Kinder mit besonderen Fähigkeiten.", "»8 Kinder mit besonderen Fähigkeiten und Begabungen«."),
                ("Wann hat er Geburtstag?", "Am 27. Mai.", "Datum iz posnetka."),
                ("Wie feiert er am liebsten?", "Mit Menschen. / Mit Freunden.", "»der gerne Menschen um sich herum hat«."),
                ("Wo hat er die ersten 22 Jahre seines Lebens verbracht?", "In der DDR. / In Ostdeutschland.", "»mit 22 aus der DDR … gekommen«."),
            ], ("Woher kennen viele Menschen Kai Pflaume?", "aus dem Fernsehen"), navodilo="Antworten Sie kurz."),
        ],
    },
    3: [
        PIS("Brief", "Sie erhielten einen Brief von Ihrem Freund aus Dortmund, der seit Monaten eine glückliche Beziehung hat. Sie selbst aber haben im Moment "
            "Liebeskummer. Schreiben Sie ihm einen Brief, in dem Sie:\n\nVergessen Sie bitte nicht Anrede und Gruß.", [
            "Ihre Sympathie beschreiben,", "das Kennenlernen schildern,", "über Ihr Problem berichten,", "ihn um Rat bitten.",
        ], "150–180", [
            "## Zgradba osebnega pisma",
            ("Kraj in datum, nagovor in odziv na prijateljevo pismo.", "Neformalni slog, tikanje."),
            ("1.–2. iztočnica: opis osebe in kako sta se spoznala.", "Pripoved v pretekliku."),
            ("3. iztočnica: tvoja težava.", "Čustva in razlogi."),
            ("4. iztočnica: prošnja za nasvet.", "Konjunktiv II: »Was würdest du tun?«"),
            ("Pozdrav in ime.", "150–180 besed."),
        ], 12),
        AUF("Schreiben Sie einen Aufsatz zum folgenden Thema.", ["Äußern Sie sich zum Problem des Andersseins in der Erzählung."], "250–300", [
            "## Načrt",
            ("Uvod: avtorica, delo (Birgit Vanderbeke, „Geld oder Leben“) in teza.", "To leto je bila tema ena sama."),
            ("Jedro: kdo je v pripovedi drugačen in v čem; kako se okolica odziva.", "Navezuj se na konkretne prizore."),
            ("Kaj drugačnost pomeni za pripovedovalko in njeno družino.", "Dokazi iz besedila."),
            ("Sklep: lastno vrednotenje.", "250–300 besed."),
        ], 18, delo="Birgit Vanderbeke: „Geld oder Leben“"),
    ],
}
