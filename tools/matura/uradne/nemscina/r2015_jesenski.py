# Nemščina, jesenski rok 2015 (M152-251-1-1/2/3 osnovna, M152-252-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M152-251-1-4; razlage so naše. Pola 2 ima ta rok dve nalogi po 10 točk.
# V objavljeni poli 1 za višjo raven je RIC obe besedili dela A odstranil zaradi avtorskih pravic, zato razlage
# pri teh nalogah izhajajo le iz ključa in vprašanj.
LETO, ROK = 2015, "jesenski"
DATUM = "sreda, 26. avgust 2015"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m152-251-1-1/2016041509443989/?m=1460706238", 2: "https://www.ric.si/mma/m152-251-1-2/2016041509444093/?m=1460706239", 3: "https://www.ric.si/mma/m152-251-1-3/2016041509444176/?m=1460706240"},
    "VR": {1: "https://www.ric.si/mma/m152-252-1-1-brisani-besedili/2016041509444339/?m=1460980579", 2: "https://www.ric.si/mma/m152-252-1-2/2016041509444442/?m=1460706243", 3: "https://www.ric.si/mma/m152-252-1-3/2016041509444532/?m=1460706244"},
    "ocenjevanje": "https://www.ric.si/mma/m152-251-1-4/2016041509444277/?m=1460706241",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2016041813003127",
}
TOCKE = {("OR", 1): 43, ("OR", 2): 20, ("OR", 3): 30, ("VR", 1): 43, ("VR", 2): 20, ("VR", 3): 30}

BRISANO = " Pozor: RIC je to besedilo iz objavljene pole odstranil zaradi avtorskih pravic, zato ga tudi v uradni poli ni; ostale so le naloge."

VIRI = {
    "Zu jung für mich, na und?": ("Nach: www.yaez.de, 9/2010", "Članek o prijateljstvih med ljudmi različnih starosti (Simon in Christian, Daniela in Kerstin)."),
    "Computer- und Videospiele": ("Nach: Aktuell, 12/2008", "Članek o tem, ali so računalniške igre umetnost, šport ali le igra."),
    "Lieber Klaus": ("Besedilo RIC", "Kratko pismo prijatelju po vrnitvi s študijskega potovanja. Besede v oklepajih so ob vrzelih."),
    "Musik als Fremdsprache": ("Nach: Roswitha Frey, jugendfuereuropa.de, 2010", "Evropski glasbeni izmenjalni projekt »Bisyoc«. Besedilo z vrzelmi."),
    "Solarkocher für Nicaragua": ("Nach: Juma, 3/2002", "Dijaki so izdelali sončne kuhalnike za Nikaragvo. Za vsako vrzel izbereš eno od treh možnosti."),
    "Pflegeassistenten": ("Besedilo ni objavljeno", "Članek o brezposelnih, ki bi jih usposobili za pomočnike v domovih za ostarele." + BRISANO),
    "Russisches Berlin": ("Avtorica: Merle Hilbk", "Reportaža o ruskem supermarketu »Stolitschny« in o Landsberger Allee v Berlinu." + BRISANO),
    "HILFE!?": ("Aus: vitamin de, Nr. 44/2010", "Kaj storiti v sili v Nemčiji: klici v sili, lekarne, klicni stebrički. Za vsako vrzel izbereš eno od štirih možnosti."),
    "Der Inder Dildar Singh in Deutschland": ("Aus: vitamin de, Nr. 44/2010", "Indijski študent o prvih vtisih v Dresdnu. Besedilo z vrzelmi."),
    "Jugendliche wollen etwas verändern": ("Aus: vitamin de, Nr. 44/2010", "Novica o politični zavzetosti nemške mladine. Besede v oklepajih so ob vrzelih."),
    "Apple": ("Nach: Ö1, Saldo 7/2010", "Radijski prispevek o skrivnosti uspeha podjetja Apple in o iPadu."),
    "Steffi Hill": ("Nach: DEUTSCH perfekt, 10/2010", "Vzhodna Nemka pripoveduje o selitvi iz Görlitza v Hamburg."),
}

STEFFI = RF("Steffi Hill", [
    ("Steffi Hill hat 1970 ihren Mann kennengelernt.", "F", "Moža je spoznala leta 1996."),
    ("An der Nordsee hat sie in einem Hotel gearbeitet.", "F", "V hotelu je delala ob Baltskem morju (»an die Ostsee«)."),
    ("Sie hat sich über den Mauerfall nicht gefreut.", "F", "»Den Fall der Mauer fand ich positiv. Ich war emotional sehr berührt.«"),
    ("Nach dem Fall der Mauer wusste sie genau, was auf sie zukommt.", "F", "»Ich wusste nicht, was nun kommt.«"),
    ("Sie kannte Hamburg, weil sie mit Touristen dort war.", "R", "»Während meiner Zeit im Hotel bin ich mit Touristen nach Hamburg gefahren.«"),
    ("Die Menschen in Hamburg findet sie anders als in Görlitz.", "R", "»Die Menschen hier sind anders als in meiner Heimat.«"),
    ("In ihrer alten Heimatstadt Görlitz gibt es für junge Menschen wenige Jobs.", "R", "»Viele junge Leute verlassen Görlitz, weil sie keine Jobs finden.«"),
    ("Görlitz ist für Rentner aus Hamburg nicht sehr attraktiv.", "F", "Upokojenci iz Hamburga se selijo tja."),
    ("Das Leben in Görlitz ist nicht billiger als in Hamburg.", "F", "»das Leben dort viel billiger als in Hamburg«."),
    ("Görlitz ist eine Filmstadt, weil man dort viele Filme produziert.", "R", "»Es werden in Görlitz sehr viele Filme produziert.«"),
], ("Claudia May hat Menschen, die von Ost nach West und von West nach Ost umgezogen sind, befragt.", "R"),
   navodilo="Markieren Sie in der Tabelle, ob folgende Behauptungen richtig (R) oder falsch (F) sind.")

OR = {
    1: {
        "A": [
            RF("Zu jung für mich, na und?", [
                ("Sensationelle Zeitschriften berichten gern über Altersunterschiede in Partnerschaften.", "R", "»Die Klatschpresse liebt dieses Thema.«"),
                ("Simon und Christian waren immer gleicher Meinung.", "F", "»wir hatten oft sehr unterschiedliche Ansichten«."),
                ("Simon war viel ernster als Christian.", "F", "Obratno: »Ich hatte … noch mehr Quatsch im Kopf als er.«"),
                ("Freundschaften mit einem Altersunterschied sind besonders in Vereinen häufig.", "R", "»Solche Freundschaften sind gerade in Vereinen keine Seltenheit.«"),
                ("Vierzehn- und Achtzehnjährige haben die gleichen Interessen.", "F", "»Zwei Lebensphasen, in denen man … total unterschiedliche Dinge im Kopf hat.«"),
                ("Mit Menschen gleichen Alters verstehen wir uns am besten.", "F", "»wir mögen ja auch nicht jeden Gleichaltrigen«; starost je le številka."),
            ], ("Lothar Matthäus ist so alt wie seine Frau.", "F"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            FR("Computer- und Videospiele", [
                ("Welche Bevölkerungsgruppe kauft die meisten Video- und Computerspiele?", "Leute unter 25 Jahre.", "80 odstotkov iger kupijo mlajši od 25 let."),
                ("Warum haben Computerspiele noch nicht den Status der Kinofilme?", "Man verbindet sie mit der Jugendkultur. / Sie sind jugendorientiert.",
                 "»Immer noch verbindet man … Videospiele sehr stark mit der Jugendkultur«."),
                ("Wie nennt man die erfolgreichsten Teilnehmer der LAN-Parties?", "(Die) Videospiele-Meister.", "Izraz iz besedila."),
                ("Wo werden Video- und Computerspiele in den letzten Jahren präsentiert?", "In Ausstellungen.", "»immer mehr Ausstellungen, die sich mit Videogaming beschäftigen«."),
                ("Warum lassen sich Videospiele, besonders in Asien, mit Sport vergleichen?", "Es gibt hohe Preisgelder. / Die Sieger werden gefeiert.",
                 "Nagrade so visoke, zmagovalce slavijo kot zvezdnike."),
                ("Was unterscheidet Videospiele von Sportveranstaltungen?", "Es passiert nicht viel.", "»Hier passiert nicht viel.«"),
            ], ("Worüber spricht der Text?", "Über Computer- und Videospiele."), navodilo="Beantworten Sie kurz die folgenden Fragen. Die richtigen Lösungen finden Sie nur im Text."),
            ERG("Computer- und Videospiele", [
                ("Video- und Computerspiele sind heute ein ___ ohne Status.", "Massenmedium", "»obwohl sie ein Massenmedium sind, haben sie noch nicht den Status …«."),
                ("Es ist noch nicht ganz ___, zu welcher Kategorie die Video- und Computerspiele gehören.", "klar", "»es noch nicht klar ist, wo sie sich wirklich einordnen«."),
                ("Viele fragen sich, ob Videospiele mit Kinofilmen ___ sind.", "vergleichbar", "»mit Kinofilmen und Büchern vergleichbar?«"),
                ("Viele meinen, man sollte Rezensionen von Videospielen im ___ der Zeitungen lesen können.", "Kulturteil", "»im Kulturteil der Zeitungen«."),
                ("Für Kambiz Hashemian gehören Video- und Computerspiele zu ___.", "Sport", "Zanj je to šport (»ist das keine Frage«)."),
                ("Während Computerspieler spielen, sind sie ruhig und ___.", "ernst", "»mit ernsten Pokergesichtern«."),
            ], ("Computer- und Videospiele stammen aus ___.", "den USA"), navodilo="Ergänzen Sie die Sätze. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            WB("Lieber Klaus", [
                ("Rückkehr", "zurückgekehrt", "Perfekt s »sein«: »bin … zurückgekehrt«."),
                ("Wärme", "warm", "Pridevnik: »sehr warm«."),
                ("arbeiten", "Arbeit", "»für meine Arbeit«."),
                ("Wohnung", "gewohnt", "Perfekt: »Ich habe bei Peter gewohnt.«"),
                ("Heirat", "verheiratet", "»Er ist schon verheiratet.«"),
            ], ("lieben", "Lieber"), navodilo="Lesen Sie den folgenden Text und ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
            LU("Musik als Fremdsprache", [
                ("das", "Oziralni zaimek za »das Austauschprojekt« (tožilnik)."),
                ("nach", "»nach Deutschland kommen«."),
                ("wird", "Trpnik: »Es wird … unterstützt.«"),
                ("von", "»im Alter von 15 bis 25 Jahren«."),
                ("unterrichtet", "Trpnik: »werden … unterrichtet«."),
                ("gibt", "»Verständigungsprobleme gibt es nicht.«"),
                ("wegen", "»wegen der Musik« (zaradi glasbe)."),
                ("ganzen", "»auf der ganzen Welt«."),
                ("um", "Namen: »um neue Länder … kennen zu lernen«."),
                ("des / dieses", "Rodilnik: »im Vordergrund des Projekts«."),
            ], "ein", navodilo="Lesen Sie den folgenden Text und ergänzen Sie sinngemäß."),
            LMC("Solarkocher für Nicaragua", [
                (["ihre", "deine", "seine"], "C", "Svojilni zaimek za Franza: »seine Mitschüler«."),
                (["als", "wie", "ob"], "B", "»aussehen wie« (izgledati kot)."),
                (["große", "großes", "großen"], "C", "»für einen großen Kochtopf« (tožilnik moškega spola)."),
                (["Kochen", "Küche", "Koch"], "A", "»zum Kochen bringen« (zavreti)."),
                (["gebrauchen werden", "gebraucht wird", "gebraucht werden"], "B", "Trpnik ednine: »etwas, was … gebraucht wird«."),
                (["Nachdem", "Weil", "Dass"], "A", "Časovno zaporedje: najprej razstave, nato pošiljka."),
                (["schicken", "geschickt", "schickt"], "B", "Trpnik: »werden … geschickt«."),
                (["aber", "denn", "dann"], "A", "Nasprotje: »zwar …, aber …«."),
                (["kann", "könnt", "können"], "C", "Množina: »die Kindergärten und Schulen können«."),
                (["das", "die", "der"], "B", "Oziralni zaimek v množini: »Für die Kinder, die …«."),
            ], (["seit", "für", "mit"], "B"),
               navodilo="Lesen Sie den folgenden Text und markieren Sie für jede Lücke den Buchstaben (A, B oder C) mit der richtigen Lösung. Nur eine Lösung ist richtig."),
        ],
    },
    2: {
        "A": [
            MC("Apple", [
                ("Das iPad ist ___ in die Geschäfte in Österreich gekommen.", ["vor einer Woche", "vorige Woche", "vor Wochen"], "B", "»Erst vorige Woche«."),
                ("Die Hersteller nennen das Gerät auch ___.", ["Computer", "Tablet", "Tablet-Computer"], "C", "»Tablet-Computer nennen es die Hersteller«."),
                ("Mit dem iPad kann man ___ telefonieren.", ["auch", "nicht nur", "nicht"], "C", "»Telefonieren kann man mit dem iPad aber nicht.«"),
                ("Hanno Setteles Sohn ist ___ Jahre alt.", ["zwei", "drei", "zweieinhalb"], "A", "»Henry ist zwei Jahre alt.«"),
                ("Henry interessiert sich für ___.", ["Lokomotiven", "iPads", "Computer"], "A", "»ein Zweijähriger mit Interesse an Lokomotiven«."),
                ("Früher hieß die Firma ___.", ["Computers", "Apple Computers", "Apple"], "B", "»bis dahin hieß die Firma Apple Computers«."),
                ("Steve Jobs ist ___ der Firma Apple.", ["Produkt", "Gründer", "Philosoph"], "B", "»Apple-Gründer Steve Jobs«."),
                ("Der Börsenwert von Apple ___ dieses Jahr jenen von Microsoft.", ["erreicht", "überwindet", "übersteigt"], "C", "»Der Börsenwert von Apple übersteigt jenen von Microsoft.«"),
                ("1997 war Apple ein ___ Unternehmen.", ["völlig bankrottes", "beinahe bankrottes", "gut stehendes"], "B", "»dem beinahe bankrotten Unternehmen Apple«."),
                ("Bill Gates kaufte ___.", ["das Unternehmen", "Aktien von Apple", "Computer von Apple"], "B", "Za 150 milijonov dolarjev delnic Appla."),
            ], ("Es gibt Menschen, die ___ vor einem Geschäft stehen um ein elektronisches Gerät zu kaufen.", ["eine Stunde", "mehrere Stunden", "eine halbe Stunde"], "B"),
               navodilo="Markieren Sie den Buchstaben mit der richtigen Antwort."),
        ],
        "B": [STEFFI],
    },
    3: [
        PIS("E-Mail", "Sie sind Matej/Mateja Petek. Sie haben gerade Ihren Führerschein gemacht. Schreiben Sie Ihrer Freundin/Ihrem Freund nach Stuttgart "
            "eine E-Mail, in der Sie:\n\nVergessen Sie bitte nicht Anrede und Gruß.", [
            "die Gefühle zu Ihrem Erfolg ausdrücken,", "beschreiben, wie die Prüfungsfahrt verlaufen ist,", "Ihre erste selbstständige Fahrt beschreiben.",
        ], "120–150", [
            "## Zgradba e-pisma",
            ("Nagovor »Liebe Anna, / Lieber Jonas,« in novica: »Stell dir vor, ich habe den Führerschein!«", "Neformalni slog, tikanje."),
            ("1. iztočnica: občutki (ponos, olajšanje, veselje).", "»Ich bin so stolz / erleichtert …«"),
            ("2. iztočnica: potek izpitne vožnje (trema, inštruktor, napake).", "Perfekt ali Präteritum."),
            ("3. iztočnica: prva samostojna vožnja (kam, s kom, kako je bilo).", "Časovni povezovalci: zuerst, dann, danach."),
            ("Pozdrav »Viele Grüße« in ime.", "120–150 besed."),
        ], 12),
        AUF("Schreiben Sie einen Aufsatz zu einem der beiden Themen. Unterstreichen Sie das gewählte Thema. Drücken Sie Ihre eigene Meinung aus "
            "und führen Sie möglichst viele Beispiele bzw. Argumente an.", ["Thema 1: Lachen ist die beste Medizin",
            "Thema 2: Es gibt immer mehr neue Berufe. Ist dadurch auch die Berufswahl leichter geworden?"], "220–250", [
            "## Načrt",
            ("Uvod: tema in stališče.", "Naslov teme podčrtaj."),
            ("1. tema: smeh zmanjšuje stres, povezuje ljudi, pomaga bolnim (npr. bolniški klovni); a ne nadomesti zdravljenja.", "Primeri."),
            ("2. tema: več izbire pomeni več možnosti, a tudi več negotovosti; vloga informiranja in poklicnega svetovanja.", "Primeri novih poklicev."),
            ("Jedro: 2–3 odstavki z argumenti in primeri; povezovalci.", "Zahtevnejše strukture."),
            ("Sklep: stališče z drugimi besedami.", "220–250 besed."),
        ], 18),
    ],
}

VR = {
    1: {
        "A": [
            RF("Pflegeassistenten", [
                ("Viele Pflegekräfte beschweren sich über zu hohe Belastungen.", "R", "Ključ: R."),
                ("Die Qualifikation der 35 000 arbeitslosen Pfleger ist fragwürdig.", "F", "Ključ: F."),
                ("Arbeitslose Pfleger können nur in der eigenen Familie Erfahrungen gesammelt haben.", "F", "Ključ: F; pazi na omejevalni »nur«."),
                ("Die „Bewerber auf Eigeninitiative“ entsprechen nicht den Kriterien der Arbeitsagentur.", "F", "Ključ: F."),
                ("Mithilfe der Bundesagentur für Arbeit können Arbeitslose eine Qualifikation bekommen.", "R", "Ključ: R."),
                ("Für die endgültige Annahme eines Pflegeassistenten ist das Pflegeheim zuständig.", "R", "Ključ: R; o zaposlitvi odloči dom."),
            ], ("Pflegeassistenten sollen in der Bundesregierung arbeiten.", "F"),
               navodilo="Entscheiden Sie, ob folgende Behauptungen richtig (R) oder falsch (F) sind, und markieren Sie jeweils den entsprechenden Buchstaben."),
            FR("Russisches Berlin", [
                ("Was ist „Stolitschny“?", "Ein (russischer) Supermarkt (in Berlin).", "Ključ: ruski supermarket v Berlinu."),
                ("Nennen Sie ein Beispiel der Bilddekoration, die nichts mit dem Verpackungsinhalt zu tun hat.",
                 "Bischofsmützen auf Pralinenschachteln. / Eis schleckende Kinder auf Quark. / Hühner oder Bauernmädchen auf Keksen.", "Zadošča en primer."),
                ("Wie verständigt sich das Verkaufspersonal im „Stolitschny“?", "Auf Russisch.", "Ključ: Auf Russisch."),
                ("An welche russische Straße erinnert die Landsberger Allee?", "An die Chaussee der Enthusiasten.", "Ključ (RIC piše »Chausee«)."),
                ("Was stellt die russische Straßenarchitektur dar?", "Macht. / Überlegenheit.", "Ključ: moč ali premoč."),
                ("Welche Beziehung haben Russen zu Altbauwohnungen?", "Sie mögen sie nicht.", "Ključ: Sie mögen sie nicht."),
            ], ("Wie heißt die Autorin des Textes?", "Merle Hilbk."), navodilo="Beantworten Sie kurz die folgenden Fragen. Die richtigen Lösungen finden Sie nur im Text."),
            ERG("Russisches Berlin", [
                ("Neben Russisch sollte man hier auch die ___ Schrift beherrschen.", "kyrillische", "Pridevnik s šibko končnico po »die«."),
                ("Das Design auf den Verpackungen im „Stolitschny“ ist noch nicht von ___ Design beeinflusst.", "amerikanischem / westlichem", "Dajalnik brez člena: krepka končnica »-em«."),
                ("Eine Dekoration, die das Russische mit dem Deutschen verbindet, ist die ___ im Laden.", "Wandbemalung", "Ključ: Wandbemalung (poslikava sten)."),
                ("Obwohl die Architektur der Landsberger Allee schlicht ist, wirkt die Allee ___.", "überwältigend", "Nasprotje k »schlicht«: deluje mogočno."),
                ("Als Mensch fühlt man sich auf der Landsberger Allee ziemlich ___.", "unbedeutend", "Človek se ob mogočni arhitekturi počuti majhnega."),
                ("Über die Anzahl der in Deutschland lebenden Russen gibt es nur ___. Genaue Zahlen kennt man nicht.", "Schätzungen", "Le ocene, ne točnih številk."),
            ], ("Auf ihrer Deutschlandreise hielt sich die Autorin ___ auf.", "in Berlin"), navodilo="Ergänzen Sie die Sätze. Die richtigen Lösungen finden Sie nur im Text."),
        ],
        "B": [
            LMC("HILFE!?", [
                (["trotzdem", "als", "damit", "wenn"], "D", "Pogoj: »was ist, wenn …?«"),
                (["aushalten", "behalten", "verhalten", "einhalten"], "C", "»sich verhalten« (ravnati, obnašati se)."),
                (["bei denen", "mit dem", "den", "das"], "B", "Oziralni zaimek s predlogom: »ein Anruf, mit dem man … Hilfe holen kann«."),
                (["entweder", "weder", "wieder", "sowohl"], "B", "»weder … noch« (niti … niti)."),
                (["sperren lassen", "gesperrt lassen", "sperren zu lassen", "gesperrt zu lassen"], "C", "»um … sperren zu lassen«; pri »lassen« ostane nedoločnik."),
                (["hat", "ist", "wird", "wurde"], "B", "Perfekt glagola »geschehen« s »sein«: »Was ist geschehen?«"),
                (["am nächsten", "die nächsten", "nächsten", "die nächste"], "B", "Množina: »die nächsten Apotheken«."),
                (["lassen sich", "haben", "sind", "können"], "C", "»sein + zu«: »sind an der Farbe zu erkennen«."),
                (["euch", "ihr", "uns", "sich"], "D", "»es lohnt sich« (splača se)."),
                (["bietet", "bittet", "betet", "beträgt"], "A", "»Informationen bieten« (ponujati); bitten = prositi, beten = moliti."),
            ], (["eines", "ein", "einer", "einen"], "A"),
               navodilo="Lesen Sie den folgenden Text und markieren Sie für jede Lücke den Buchstaben (A, B, C oder D) mit der richtigen Lösung. Nur eine Lösung ist richtig."),
            LU("Der Inder Dildar Singh in Deutschland", [
                ("ins", "»meine erste (Reise) ins Ausland«; samostalnik je izpuščen."),
                ("der", "Rodilnik: »am Flughafen der süddeutschen Stadt München«."),
                ("um", "Namen: »um dort zu studieren«."),
                ("Obwohl", "Dopustni odvisnik: kljub štirim letom nemščine ni razumel ljudi."),
                ("ging", "»Ich ging … in ein Geschäft.«"),
                ("nach", "»fragen nach« (vprašati za)."),
                ("ihm", "»jemandem vertrauen« (dajalnik)."),
                ("Als", "Enkraten dogodek v pretekliku: »Als ich die erste Rechnung bekam …«."),
                ("Trotz", "»Trotz dieser Enttäuschung« (rodilnik)."),
                ("mich", "»Ich fühle mich wie zu Hause.«"),
            ], "an", navodilo="Lesen Sie den folgenden Text und ergänzen Sie sinngemäß."),
            WB("Jugendliche wollen etwas verändern", [
                ("Vertretung", "vertritt", "»eine Meinung vertreten« (zastopati mnenje), 3. oseba ednine."),
                ("sich interessieren", "Interesse", "»das Interesse an Politik«."),
                ("drei", "Drittel", "»ein Drittel« (tretjina)."),
                ("Wunsch", "gewünschten", "Deležnik kot pridevnik: »den gewünschten Ausbildungsplatz«."),
                ("streiken", "Streiks", "Množina: »Die Streiks … sind ein Zeichen«."),
            ], ("Politik", "politischer"), navodilo="Lesen Sie den folgenden Text und ergänzen Sie die Lücken, indem Sie die angegebenen Wörter in Klammern sinngemäß ändern."),
        ],
    },
    2: {
        "A": [
            ERG("Apple", [
                ("Das iPad ist vorige Woche in Österreich in die ___ gekommen.", "Geschäfte", "»als in Österreich das iPad … in die Geschäfte gekommen ist«."),
                ("Das Gerät hat einen ___ zum Internet.", "Zugang", "»dafür Zugang zum Internet«."),
                ("Apple macht Produkte, die aus ___ Fans machen.", "Kunden", "»Produkte, die aus Kunden Fans gemacht haben«."),
                ("Hanno Settele machte sich auf die Suche nach dem ___ von Apple.", "Erfolgsgeheimnis", "»auf die Suche nach dem Erfolgsgeheimnis«."),
                ("Sein kleiner Sohn kann dieses Gerät schon ___ bedienen.", "selbstständig", "»ein iPad selbstständig so zu bedienen«."),
                ("Henry hat selbst ___, wie das Gerät seine Lieblingssendung abspielt.", "herausgefunden", "»er hat ihn herausgefunden«."),
                ("Vor drei Jahren hat Apple seinen Firmennamen ___.", "geändert", "»Vor drei Jahren hat Apple seinen Firmennamen geändert.«"),
                ("Der Börsenwert von Apple ___ jenen von Microsoft.", "übersteigt", "Presega."),
                ("Bill Gates hat im Jahr ___ der fast bankrotten Firma unter die Arme gegriffen.", "1997", "Letnica iz posnetka."),
                ("Nur so konnte Apple ___.", "überleben", "»So sicherte Gates dem Unternehmen das Überleben.«"),
            ], ("___ Menschen möchten ein neues elektronisches Gerät gleich am ersten Tag kaufen.", "Viele"), navodilo="Ergänzen Sie sinngemäß."),
        ],
        "B": [STEFFI],
    },
    3: [
        PIS("Leserbrief", "In einer deutschen Zeitung haben Sie einen Artikel zum Thema „Online-Schule – Unterricht der Zukunft“ gelesen. Im Artikel wird beschrieben, "
            "wie der traditionelle Unterricht bald durch den Computer-Unterricht ersetzt wird. Verfassen Sie einen Leserbrief, in dem Sie:\n\n"
            "Sie sind: Matej/Mateja Petek, Rozmanova 10, SI-8000 Novo mesto. Sie schreiben an: Redaktion der Schule, Stars und Trends, Yaez Verlag GmbH, "
            "D-70178 Stuttgart. Vergessen Sie bitte nicht Anrede und Gruß.", [
            "Ihren Standpunkt dazu äußern,", "die Schwächen und Stärken vom vernetzten Lernen beschreiben,", "erklären, wie Sie sich den Unterricht in der Zukunft vorstellen.",
        ], "150–180", [
            "## Zgradba pisma bralca",
            ("Naslova, kraj in datum, zadeva (»Ihr Artikel „Online-Schule – Unterricht der Zukunft“«), nagovor.", "Oblika uradnega pisma."),
            ("1. iztočnica: lastno stališče.", "»Meiner Meinung nach …«"),
            ("2. iztočnica: slabosti (manj stikov, odvisnost od tehnike) in prednosti (prilagodljivost, dostop do gradiv).", "»Einerseits …, andererseits …«"),
            ("3. iztočnica: kako si predstavljaš pouk prihodnosti.", "Konjunktiv II: »Ich würde mir wünschen, dass …«"),
            ("Pozdrav »Mit freundlichen Grüßen« in podpis.", "150–180 besed."),
        ], 12),
        AUF("Schreiben Sie einen Aufsatz zum folgenden Thema.", ["Beschreiben Sie die Eltern der Erzählerin und begründen Sie die Aussage der Erzählerin über sie: "
                                                              "„Mein Vater glaubte an die Freiheit, meine Mutter an die Familie“."], "250–300", [
            "## Načrt",
            ("Uvod: avtorica, delo (Birgit Vanderbeke, „Geld oder Leben“) in navedek iz naloge.", "To leto je bila tema ena sama."),
            ("Jedro 1: opis očeta in v čem se kaže njegova vera v svobodo.", "Navezuj se na konkretne prizore."),
            ("Jedro 2: opis matere in kako postavlja družino na prvo mesto.", "Dokazi iz besedila."),
            ("Primerjava obeh in utemeljitev izjave pripovedovalke.", "Povezovalci primerjave."),
            ("Sklep: lastno vrednotenje.", "250–300 besed."),
        ], 18, delo="Birgit Vanderbeke: „Geld oder Leben“"),
    ],
}
