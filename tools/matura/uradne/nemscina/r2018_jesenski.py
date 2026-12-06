# Nemščina, jesenski rok 2018 (M182-251-1-1/2/3 osnovna, M182-252-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M182-251-1-4; razlage so naše. Transkripcij posnetkov RIC za ta rok ni objavil,
# zato razlage pri poli 2 izhajajo iz ključa in nalog.
LETO, ROK = 2018, "jesenski"
DATUM = "sobota, 25. avgust 2018"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m182-251-1-1/2019041007460860/?m=1554875168", 2: "https://www.ric.si/mma/m182-251-1-2/2019041007460988/?m=1554875169", 3: "https://www.ric.si/mma/m182-251-1-3/2019041007461069/?m=1554875170"},
    "VR": {1: "https://www.ric.si/mma/m182-252-1-1/2019041007461247/?m=1554875172", 2: "https://www.ric.si/mma/m182-252-1-2/2019041007461378/?m=1554875173", 3: "https://www.ric.si/mma/m182-252-1-3/2019041007461440/?m=1554875174"},
    "ocenjevanje": "https://www.ric.si/mma/m182-251-1-4/2019041007461197/?m=1554875171",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2019041510092112",
}
TOCKE = {("OR", 1): 43, ("OR", 2): 12, ("OR", 3): 30, ("VR", 1): 43, ("VR", 2): 12, ("VR", 3): 30}

VIRI = {
    "„Ich vergesse alles um mich herum, wenn ich auf der Bühne bin“": ("Nach: stuttgarter-zeitung.de", "Intervju s prvo solistko stuttgartskega baleta Alicio Amatriain."),
    "Zeitung in der Schule – „Jugendliche sind fasziniert von Medien“": ("Nach: stuttgarter-zeitung.de, 2017", "Intervju s Kathrin Demmler o tem, kako mladi danes uporabljajo medije."),
    "Martin Luthers Jubiläumsjahr": ("Nach: sowieso.de, 2017", "Kratko besedilo o Martinu Luthru ob 500-letnici reformacije. Besedilo z vrzelmi."),
    "In Deutschland leben immer mehr Wölfe": ("Nach: news4kids.de, 2016", "Kratka novica o vrnitvi volkov v Nemčijo. Za vsako vrzel izbereš eno od treh možnosti."),
    "Santa Claus aus Landau": ("Nach: deutschland.de, 2017", "Kratek življenjepis karikaturista Thomasa Nasta, ki je narisal Santa Clausa. Besede v oklepajih so ob vrzelih."),
    "Eine wahre Geschichte": ("Nach: TOPIC, Heft 229, Mai 2011", "Življenjepis Charlesa Dickensa od težkega otroštva do slave."),
    "Wie geht es eigentlich den Buchhandlungen?": ("Nach: Deutsch Perfekt, 10/2016", "Članek o e-knjigah, samozaložnici Carolin Bendel in o tem, kako se knjigarne prilagajajo."),
    "In 20 Minuten zu mehr Gerechtigkeit": ("Nach: Markt, 63/2016", "Kratko besedilo o raziskavi, kako delavnica spodbudi mlade iz neakademskih družin k študiju. Besedilo z vrzelmi."),
    "Der andere Blick: Putzplan und Mülltrennung": ("Nach: vitamin de, 60/2014", "Francoska študentka o življenju v hamburškem stanovanjskem skupnosti. Besede v oklepajih so ob vrzelih."),
    "Erstbesteigung des Matterhorns: Triumph und Tragödie": ("Nach: vitamin de, 67/2015", "Besedilo o prvem vzponu na Matterhorn leta 1865; podčrtane dele je treba preoblikovati."),
    "Markus Rehm": ("Slušni posnetek RIC", "Prispevek o paraolimpijskem skakalcu v daljino Markusu Rehmu."),
    "Mutter sein und studieren": ("Slušni posnetek RIC", "Prispevek o islandski študentki, ki v Hannovru študira in skrbi za otroka."),
}

REHM = ERG("Markus Rehm", [
    ("Markus trägt auf dem ___ Bein eine Prothese.", "rechten", "Pridevnik z šibko končnico po »dem«: »auf dem rechten Bein«."),
    ("2012 schaffte er in London den Weltrekord von ___.", "7,35 Meter / 7,35 Metern", "Svetovni rekord v skoku v daljino. »Weitspringen« ni sprejeto, ker vprašanje sprašuje po dolžini."),
    ("Den 14-jährigen Markus hat beim Training ein ___ überfahren.", "Boot", "Pri treningu wakeboarda ga je povozil čoln."),
    ("Markus’ Beinprothese muss fast ___ repariert werden.", "wöchentlich / jede Woche", "Proteza se pogosto pokvari."),
    ("Beim Orthopädietechniker bekam er die Idee für ___.", "den Beruf / seinen Beruf / ein Praktikum", "Sam je postal ortopedski tehnik. »Prothese« ni sprejeto."),
    ("Heute hilft Markus Menschen, dass sie wieder auf die Beine kommen und nicht ___.", "verzweifeln", "Pomaga jim, da ne obupajo."),
], ("Markus Rehm wurde 1988 in Göppingen in der Nähe von ___ geboren.", "Stuttgart"), navodilo="Ergänzen Sie sinngemäß.")

OR = {
    1: {
        "A": [
            ZU("„Ich vergesse alles um mich herum, wenn ich auf der Bühne bin“", {
                "A": "Wie fand es Ihre Familie, als Sie nach Deutschland gegangen sind?", "B": "Wie ist das Gefühl, wenn man auf der Bühne steht und Applaus bekommt?",
                "C": "Wie gehen Sie mit Kritik innerhalb der Compagnie um?", "D": "Was gefällt Ihnen an Ihrem Beruf besonders?",
                "E": "Fühlen Sie die Nervosität vor den Auftritten?", "F": "Analysieren Sie selbst Ihre Auftritte kritisch?", "G": "Wie sieht Ihr Training aus?",
                "H": "Hatten Sie auch schon mal gesundheitliche Probleme?", "I": "Haben Sie eine Lieblingsrolle und welche Rolle finden Sie besonders schwer?",
                "J": "Frau Amatriain, wie sind Sie zum Ballett gekommen?",
            }, [
                ("Textteil 1 (Hobby zum Job gemacht)", "D", "»Mir gefällt erstens, dass ich mein Hobby zu meinem Job gemacht habe.«"),
                ("Textteil 2 (ein Jubel ist eine schöne Ergänzung)", "B", "Govori o občutku ob aplavzu. E je past: trema je omenjena le v zadnjem stavku."),
                ("Textteil 3 (Tatjana in Onegin, Kitri aus Don Quixote)", "I", "Najljubša in najtežja vloga."),
                ("Textteil 4 (Korrekturen von Ballettmeistern)", "C", "Kritiko vzame pozitivno. F je past: ne gre za lastno analizo."),
                ("Textteil 5 (Montag bis Samstag, 10.30 bis 18.30 Uhr)", "G", "Urnik treningov."),
                ("Textteil 6 (schwere Schulterverletzung)", "H", "Poškodba rame in operacija. A je past: družina je omenjena le v prenesenem pomenu."),
            ], ("Textteil 0 (Ich war damals fünf …)", "J"),
               navodilo="Lesen Sie zuerst die Textteile von 1 bis 6. Lesen Sie dann die Fragen (A bis I) und entscheiden Sie, welche Frage am besten zu welchem "
                        "Textteil passt. Sie dürfen jede Frage und jeden Textteil nur einmal verwenden. Drei Fragen sind zu viel."),
            RF("Zeitung in der Schule – „Jugendliche sind fasziniert von Medien“", [
                ("Heute lesen Jugendliche im Allgemeinen viel weniger als früher.", "F", "»Wie viel junge Menschen lesen, hat sich aber nicht verändert.«"),
                ("Viele Jugendliche lesen meistens nur das, was sie persönlich interessiert.", "R", "»Die Jugendlichen suchen gezielt nach dem, was sie interessiert.«"),
                ("Mit dem Zeitungsprojekt wird versucht, Jugendlichen ihren Horizont zu erweitern.", "R", "»Ihr Horizont wird geweitet.«"),
                ("Mit Sprechanlässen werden Jugendliche zum Lesen aufgefordert.", "F", "Pogovori so potrebni za medijsko vzgojo, ne za spodbujanje branja."),
                ("Jugendliche wissen nichts vom Datenschutz im Internet.", "F", "Vedo, da morajo paziti, in poznajo razpravo o NSA."),
                ("In den Schulen befasst man sich zu wenig mit Medien.", "R", "»Da gibt es großen Ausbaubedarf.«"),
            ], ("Jugendliche greifen selten zu Zeitungen.", "R"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            FR("Zeitung in der Schule – „Jugendliche sind fasziniert von Medien“", [
                ("Warum waren Jugendliche einst mit Zeitungen vertrauter als heute?", "Die Zeitungen lagen zu Hause auf dem Tisch.", "»zumindest lag sie bei den Familien zu Hause auf dem Tisch«."),
                ("Wie ist die Mediennutzung von Jugendlichen heute?", "Individuell. / Gezielt nach dem, was sie interessiert.", "»Jugendliche nutzen heute Medien sehr individuell.«"),
                ("Wie kommen Jugendliche heute mit verschiedenen Texten in Kontakt?", "Auf verschiedenen Kanälen. / Über das Internet. / Mit Smartphones.", "»Die Jugendlichen lesen auf verschiedenen Kanälen.«"),
                ("Was wird immer häufiger für die Info-Suche verwendet?", "Smartphones.", "»immer öfters auch mit dem Smartphone«. »Internet« ni sprejeto, ker ni »immer häufiger«."),
                ("Wie wird das Netz oft empfunden?", "Als ein scheinbar gesetzfreier Raum.", "»als ein scheinbar gesetzfreier Raum wahrgenommen«."),
                ("Wie benehmen sich einige Leute im Netz?", "Aggressiv und ablehnend.", "»teilweise aggressivem und ablehnendem Online-Verhalten«."),
            ], ("Wie ist das Verhältnis der Jugendlichen zu den Medien?", "Sie sind fasziniert davon."),
               navodilo="Beantworten Sie kurz die Fragen. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LU("Martin Luthers Jubiläumsjahr", [
                ("über", "»sich ärgern über« (jeziti se nad). »um« ni sprejeto."),
                ("Seiner", "»Seiner Meinung nach« (po njegovem mnenju)."),
                ("um", "Namen: »um … zu gefallen«."),
                ("dass", "»Er fand es unmöglich, dass …«. »weil« ni sprejeto."),
                ("dagegen / wütend / sauer / schockiert / entsetzt", "»Er war dagegen, dass …«."),
                ("was", "Odvisno vprašanje: »verstanden nicht, was der Pfarrer sagte«."),
                ("gab", "»es gab Streit« (preteklik)."),
                ("man", "»Ihre Mitglieder nennt man …«."),
                ("liegt", "»Das liegt daran, weil …« (to je zato, ker)."),
                ("ins", "»ins Deutsche übersetzen«. »für« ni sprejeto."),
            ], "an", navodilo="Lesen Sie den Text und ergänzen Sie sinngemäß."),
            LMC("In Deutschland leben immer mehr Wölfe", [
                (["ausgerodet", "ausgereist", "ausgerottet"], "C", "»ausrotten« (iztrebiti); »ausroden« pomeni izkrčiti gozd."),
                (["Jahren", "Jahre", "Jahres"], "A", "»vor einigen Jahren« (dajalnik množine)."),
                (["wurden", "hatten", "waren"], "C", "Perfekt glagola premikanja s »sein« v pretekliku: »waren … eingewandert«."),
                (["seltsam", "selten", "selig"], "B", "»selten« (redki)."),
                (["schießen", "schließen", "schleißen"], "A", "»auf jemanden schießen« (streljati)."),
                (["mittels", "mittlerweile", "jeweilig"], "B", "»mittlerweile« (medtem, zdaj že)."),
                (["Nachdem", "Als", "Während"], "C", "Nasprotje: »Während sich Naturschützer freuen, sehen das nicht alle so.«"),
                (["überzeugt", "überzogen", "übertrieben"], "A", "»überzeugt sein« (biti prepričan)."),
                (["aus", "an", "auf"], "B", "»Interesse an« (zanimanje za)."),
                (["Wen", "Wem", "Wer"], "C", "Oziralni zaimek brez odnosnice v imenovalniku: »Wer … begegnen sollte, kann …«."),
            ], (["gibt", "gab", "gäbe"], "B"),
               navodilo="Lesen Sie den folgenden Text und markieren Sie für jede Lücke den Buchstaben (A, B oder C) mit der richtigen Lösung. Nur eine Antwort ist richtig."),
            WB("Santa Claus aus Landau", [
                ("Geburt", "geboren", "»wurde 1840 in Landau geboren«."),
                ("schwierig", "Schwierigkeiten", "»große Schwierigkeiten mit …«."),
                ("zeichnen", "Zeichner", "Samostalnik za osebo: »sein Talent als Zeichner«."),
                ("beginnen", "Beginn", "»der Beginn einer … Karriere«."),
                ("Person", "persönlich", "Prislov: »persönlich gebeten«."),
            ], ("Stamm", "stammt"), navodilo="Lesen Sie den Text und ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
        ],
    },
    2: {
        "A": [REHM],
        "B": [
            RF("Mutter sein und studieren", [
                ("Studierende aus dem Ausland entscheiden sich während des Studiums seltener für Kinder als deutsche Studierende.", "F", "Ključ: F."),
                ("Die Studentin Maria aus Island beginnt jeden Tag um Viertel vor neun zu studieren.", "F", "Ob tej uri pelje sina v vrtec."),
                ("Als Maria und ihr Mann nach Hannover kamen, hatten sie schon ein drei Monate altes Baby.", "R", "Ključ: R; zato so imeli težave z mestom v vrtcu."),
                ("Die Kindergärten in Island sind länger geöffnet als in Deutschland.", "R", "Eno od prednosti islandskih vrtcev."),
                ("Trotz Kinder brauchte Maria für das Studium kein Jahr länger als andere Studierende.", "F", "Potrebovala je eno leto več."),
                ("Maria und ihr Mann nehmen oft einen Babysitter um abends ausgehen zu können.", "F", "Zvečer ne hodita ven; sta srečna doma, ona zvečer študira."),
            ], ("Studierende aus dem Ausland haben in Deutschland viele Probleme das Studium und Kinderkriegen gleichzeitig zu meistern.", "R"),
               navodilo="Markieren Sie in der Tabelle, ob folgende Behauptungen richtig (R) oder falsch (F) sind."),
        ],
    },
    3: [
        PIS("Bewerbung per E-Mail", "Auf der Internetseite des Berliner Zoos wurde eine bezahlte Praktikumsstelle ausgeschrieben. Sie interessieren sich für diese Arbeit "
            "und schreiben eine E-Mail an die Zooleitung, in der Sie erklären:\n\nIhr Name ist Peter/Petra Novak. Vergessen Sie bitte nicht Anrede und Gruß.", [
            "warum Sie sich für diese Arbeit interessieren,", "wann und wie lange Sie dieses Praktikum machen möchten,", "welche Erfahrungen Sie mit Tieren haben und",
            "warum Sie der beste Kandidat/die beste Kandidatin für diese Stelle sind.",
        ], "120–150", [
            "## Zgradba prošnje",
            ("Zadeva (»Bewerbung um die Praktikumsstelle«) in nagovor »Sehr geehrte Damen und Herren,«.", "Uradni slog."),
            ("1.–2. iztočnica: zakaj te delo zanima; kdaj in kako dolgo (npr. julij in avgust).", "»Ich interessiere mich für …«"),
            ("3. iztočnica: izkušnje z živalmi (domače živali, zavetišče, kmetija).", "Perfekt."),
            ("4. iztočnica: zakaj si najboljši kandidat (zanesljivost, jezik, motivacija).", "»Ich bin zuverlässig und …«"),
            ("Pozdrav in ime.", "120–150 besed."),
        ], 12),
        AUF("Schreiben Sie einen Aufsatz zu einem der beiden Themen. Unterstreichen Sie das gewählte Thema. Drücken Sie Ihre eigene Meinung aus "
            "und führen Sie möglichst viele Beispiele bzw. Argumente an.",
            ["Thema 1: Der Mensch in einer virtuellen Welt", "Thema 2: Jeder sollte wenigstens zwei Fremdsprachen lernen"], "220–250", [
            "## Načrt",
            ("Uvod: tema in stališče.", "Naslov teme podčrtaj."),
            ("1. tema: družbena omrežja, igre, virtualna resničnost; prednosti in nevarnosti (osamljenost, odvisnost).", "Primeri."),
            ("2. tema: zakaj dva tuja jezika (delo, potovanja, razumevanje kultur) in kako se jih učiti.", "Lastna izkušnja."),
            ("Jedro: 2–3 odstavki z argumenti in primeri; povezovalci.", "Zahtevnejše strukture."),
            ("Sklep: stališče z drugimi besedami.", "220–250 besed."),
        ], 18),
    ],
}

VR = {
    1: {
        "A": [
            RF("Eine wahre Geschichte", [
                ("Dickens hatte einen älteren Bruder.", "F", "Bil je drugi najstarejši otrok in najstarejši brat."),
                ("Als die Familie im Gefängnis war, versorgte Dickens alle.", "R", "Ostal je sam, da bi delal in preživljal družino."),
                ("Dickens heiratete seine erste Liebe.", "F", "Starši dekleta so jo poslali stran."),
                ("Sein erstes Werk heißt Boz.", "F", "»Boz« je bil njegov psevdonim."),
                ("Erst nach dem Tod wurde Dickens berühmt.", "F", "Že za življenja je bil »Superstar«, njegova branja so polnila dvorane."),
                ("In einem Zugunfall kam Dickens ums Leben.", "F", "Nesrečo je preživel; umrl je pet let pozneje za kapjo."),
            ], ("Dickens Kindheit war sehr schwer.", "R"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            ERG("Wie geht es eigentlich den Buchhandlungen?", [
                ("Carolin Bendel hat ihren ___ durch die Beschreibung von Alltagsthemen errungen.", "Erfolg", "»ist sehr erfolgreich damit«."),
                ("Als Autorin braucht Bendel keinen ___.", "Buchverlag", "»die meistgelesene Autorin ohne Buchverlag an ihrer Seite«."),
                ("Bendel ist eine populäre Autorin, trotzdem wirkt sie ___.", "bescheiden", "»Bendel zeigt sich im Gespräch aber bescheiden.«"),
                ("Die Tendenz des Umsatzanteils der E-Bücher ist ___.", "steigend", "»Der E-Book-Markt wächst.«"),
                ("Die Empfehlungen der Buchhändler sind den Lesern ___.", "wichtig / immer wichtiger / von großer Bedeutung", "Bralci vse bolj cenijo nasvete knjigarjev."),
                ("Der deutsche Buchhandel hat begriffen, dass er sich ___.", "weiter entwickeln muss", "»Dass er sich weiter entwickeln muss, hat der deutsche Buchhandel längst verstanden.«"),
            ], ("Weil die Menschen immer mehr im Netz lesen, machten sich die Buchhändler ___ um den Verkauf der Bücher.", "Sorgen"),
               navodilo="Ergänzen Sie die Sätze. Die richtigen Lösungen finden Sie nur im Text."),
            FR("Wie geht es eigentlich den Buchhandlungen?", [
                ("Warum fürchtete sich Carolin anfangs, ihre Manuskripte an einen Verlag zu schicken?", "Sie hatte Angst, dass sie im Papierkorb landen.",
                 "»weil ich Angst hatte, dass es gleich im Papierkorb landet«."),
                ("Was findet Bendel bei der Amazon-Plattform besonders wichtig?", "Sie kann ganz allein entscheiden.", "»dass sie alles ganz allein entscheiden kann«."),
                ("Wo macht Carolin die Leser neugierig auf ihre Bücher?", "Auf ihrer Facebook-Seite.", "»Über meine Facebook-Seite mache ich die Fans heiß.«"),
                ("Wie hoch ist der Umsatzanteil mit E-Büchern auf dem Markt?", "Rund sechs Prozent.", "»liegt … bei rund sechs Prozent«."),
                ("Wie fühlten sich früher die Buchhändler im Vergleich zu den Konkurrenten?", "Sie fühlten sich als Opfer.", "»Er ist aus der Opferrolle heraus.«"),
                ("Womit treten die deutschen Buchhändler gegen den Kindle von Amazon an?", "Mit dem Tolino.", "Bralnik Tolino je v Nemčiji danes bolj priljubljen kot Kindle."),
            ], ("Wovor hatten die Buchhändler wegen des Internets Angst?", "Davor, dass Leute Lust auf Bücher verlieren."),
               navodilo="Beantworten Sie kurz die Fragen. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LU("In 20 Minuten zu mehr Gerechtigkeit", [
                ("Man / Jeder", "»Man sollte denken, …«."),
                ("davon", "»abhängen von« → »hinge allein davon ab, was …«."),
                ("ob", "Odvisno vprašanje brez vprašalnice: »ob die Eltern studiert haben oder nicht«."),
                ("werden", "Trpnik z naklonom: »wie sie reduziert werden kann«."),
                ("deren", "Svojilni oziralni zaimek za množino: »Jugendliche, deren Eltern …«."),
            ], "Vor", navodilo="Lesen Sie den Text und ergänzen Sie sinngemäß."),
            WB("Der andere Blick: Putzplan und Mülltrennung", [
                ("deutsch", "Deutschen", "Posamostaljen pridevnik v dajalniku množine: »mit zwei Deutschen«."),
                ("einziehen", "Einzug", "»bei meinem Einzug« (vselitev)."),
                ("gehen", "Rundgang", "»einen Rundgang machen« (ogled)."),
                ("vorschreiben", "Vorschriften", "»Diese Vorschriften« (predpisi)."),
                ("mit Sinn", "sinnvoll", "Pridevnik."),
                ("unterscheiden", "unterschiedlichen", "»die fünf unterschiedlichen Mülleimer«."),
                ("umweltbewusst", "Umweltbewusstsein", "Samostalnik: »das deutsche Umweltbewusstsein«."),
                ("Rad fahren", "Radfahrer / Fahrradfahrer", "»auf die Radfahrer aufpassen«."),
                ("halb", "Hälfte", "»die Hälfte der Bürgersteige«."),
                ("zu Fuß gehen", "Fußgänger", "»am Fußgänger vorbei«."),
            ], ("19 Jahre alt", "19-jährige"), navodilo="Lesen Sie den Text und ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
            UM("Erstbesteigung des Matterhorns: Triumph und Tragödie", [
                ("Bei der Erstbesteigung des Matterhorns am 14. Juli 1865", "___, stürzten vier der sieben Bergsteiger tödlich ab.",
                 "Während sie am 14. Juli 1865 das Matterhorn zum ersten Mal bestiegen", "Predložno zvezo »bei« razvežeš v časovni odvisnik."),
                ("der Berg sei unbezwingbar", "Viele sagten damals, ___.", "der Berg ist nicht zu bezwingen / den Berg kann man nicht bezwingen / der Berg lässt sich nicht bezwingen",
                 "Pridevnik na »-bar« nadomestiš z »nicht zu + nedoločnik«, »man kann« ali »sich lassen«."),
                ("Mit dem Italiener Carrel hatten sie eine gemeinsame Besteigung vorgehabt, trotzdem war …", "___, ___.",
                 "Obwohl sie mit dem Italiener Carrel eine gemeinsame Besteigung vorgehabt hatten, war im Juli 1865 Carrel alleine unterwegs zum Gipfel",
                 "»trotzdem« (priredje) zamenjaš z »obwohl« (podredje)."),
                ("Die Leiche von Lord Douglas wurde nie gefunden.", "___", "Die Leiche von Lord Douglas fand man nie.", "Trpnik spremeniš v tvornik z »man«."),
                ("der meistfotografierten Touristenattraktionen", "Heute ist das Matterhorn eine Touristenattraktion, ___.",
                 "die am meisten fotografiert wird / die man am meisten fotografiert", "Presežnik v zloženki razvežeš v oziralni odvisnik."),
            ], ("kamen … ums Leben", "starben"), navodilo="Lesen Sie den Text und formen Sie die unterstrichenen Satzteile um."),
        ],
    },
    2: {
        "A": [REHM],
        "B": [
            FR("Mutter sein und studieren", [
                ("Was macht Maria aus Island um Viertel vor neun?", "Sie bringt ihren Sohn in den Kindergarten.", "Takrat ne začne študirati, ampak pelje sina v vrtec."),
                ("Welche Studienrichtung wollte Maria in Hannover beenden?", "Mathematik.", "Študij matematike."),
                ("Auf welches Problem stieß Maria, als sie mit ihrer kleinen Familie nach Deutschland kam?", "Sie bekamen keinen Platz im Kindergarten.", "Mesta v vrtcu ni bilo."),
                ("Nennen Sie wenigstens zwei Vorteile der Kindergärten in Island.", "Sie sind länger geöffnet. / Eine Betreuerin hat weniger Kinder. / Eine zentrale Stelle verteilt die Plätze.",
                 "Za točko moraš navesti dve prednosti."),
                ("Wie viel zusätzliche Zeit benötigte Maria um ihr Studium zu beenden?", "Ein Jahr.", "Študij je trajal eno leto dlje."),
                ("Warum gehen Maria und ihr Mann abends nicht aus?", "Weil sie auch so glücklich sind. / Sie sind gerne zu Hause. / Sie lernt abends.", "Ključ sprejme več razlogov."),
            ], ("Was kann für Studierende aus dem Ausland besonders schwierig sein?", "Kinder und Studium unter einen Hut zu bekommen."), navodilo="Antworten Sie kurz."),
        ],
    },
    3: [
        PIS("Leserbrief", "In der Online-Zeitung Schule_morgen haben Sie einen Artikel zum Thema Abschaffung von Schulfächern gelesen. Darin wird angekündigt, dass es in den "
            "Primarschulen bald überhaupt keine Fächer gibt, sondern nur Projektunterricht. Verfassen Sie einen Leserbrief, in dem Sie:\n\n"
            "Ihr Name ist Adi/Ada Kos. Vergessen Sie bitte nicht Anrede und Gruß.", [
            "Ihren Standpunkt dazu äußern,", "Vorteile und Nachteile der Unterteilung des Unterrichts in Schulfächer angeben,",
            "erklären, wie Sie sich den Unterricht in der Schule der Zukunft vorstellen.",
        ], "150–180", [
            "## Zgradba bralskega pisma",
            ("Zadeva, nagovor in sklic na članek.", "Uradni slog."),
            ("1. iztočnica: tvoje stališče do ukinitve predmetov.", "»Ich halte es für …«"),
            ("2. iztočnica: prednosti predmetov (sistematičnost, strokovnost) in slabosti (razdrobljenost, malo povezav).", "einerseits … andererseits"),
            ("3. iztočnica: šola prihodnosti (projekti, digitalna orodja, delo v skupinah).", "Konjunktiv II, prihodnjik."),
            ("Pozdrav in ime.", "150–180 besed."),
        ], 12),
        AUF("Schreiben Sie einen Aufsatz zum folgenden Thema.", ["Die Rolle der Bank im Park"], "250–300", [
            "## Načrt",
            ("Uvod: avtorica, delo (Milena Michiko Flašar, „Ich nannte ihn Krawatte“) in teza.", "To leto je bila tema ena sama."),
            ("Jedro: klop kot kraj srečanja Hira in Tetsuja; prostor med domom in svetom, kjer se oba skrivata.", "Navezuj se na konkretne prizore."),
            ("Klop kot simbol zaupanja in pogovora; kaj se zgodi, ko Tetsu ne pride več.", "Dokazi iz besedila."),
            ("Sklep: lastno vrednotenje.", "250–300 besed."),
        ], 18, delo="Milena Michiko Flašar: „Ich nannte ihn Krawatte“"),
    ],
}
