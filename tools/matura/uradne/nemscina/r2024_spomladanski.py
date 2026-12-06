# Nemščina, spomladanski rok 2024 (M241-251-1-1/2/3 osnovna, M241-252-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M241-251-1-4; razlage so naše.
LETO, ROK = 2024, "spomladanski"
DATUM = "ponedeljek, 10. junij 2024"
RIC = {
    "OR": {1: "https://www.ric.si/mma/M241-251-1-1.pdf/2024100320221742/?m=1727979737", 2: "https://www.ric.si/mma/M241-251-1-2.pdf/2024100320221751/?m=1727979737", 3: "https://www.ric.si/mma/M241-251-1-3.pdf/2024100320221764/?m=1727979737"},
    "VR": {1: "https://www.ric.si/mma/M241-252-1-1.pdf/2024100320221702/?m=1727979737", 2: "https://www.ric.si/mma/M241-252-1-2.pdf/2024100320221771/?m=1727979737", 3: "https://www.ric.si/mma/M241-252-1-3.pdf/2024100320221730/?m=1727979737"},
    "ocenjevanje": "https://www.ric.si/mma/M241-251-1-4.pdf/2024100320221774/?m=1727979737",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2024100812005207",
}
TOCKE = {("OR", 1): 43, ("OR", 2): 14, ("OR", 3): 37, ("VR", 1): 43, ("VR", 2): 14, ("VR", 3): 39}

VIRI = {
    "Thekengespräche per Telefon": ("Nach: spiegel.de, 2021",
        "Intervju z natakarjem, ki je med zaprtjem lokalov ob petkih zvečer po telefonu poslušal goste; odgovori 1–6 so natisnjeni, vprašanja A–I je treba prirediti."),
    "Deine Freunde – die beste Kinderband der Welt?": ("Nach: Zeitungsartikel, 2023",
        "Članek o hamburški hiphop skupini za otroke Deine Freunde, njenih koncertih, članih in pesmih, ki nagovarjajo otroke in starše."),
    "„Die Welt, in der wir leben, ist nicht einfach so vom Himmel gefallen“": ("Nach: spiegel.de (Dein SPIEGEL)",
        "Intervju z Yuvalom Noahom Hararijem o kameni dobi, sladkarijah in sodelovanju ljudi. Besedilo z vrzelmi."),
    "Wieso muss man Saiten-Instrumente stimmen?": ("Nach: spiegel.de (Dein SPIEGEL), 2023", "Kratka razlaga, zakaj se godala razglasijo. Besede v oklepajih so ob vrzelih."),
    "Ohne Plankton kein Leben": ("Nach: wissen.de, 2023", "Članek o fitoplanktonu, kisiku in prehranjevalnih verigah. Pri vsaki vrzeli so tri možnosti."),
    "Ein Jahr ohne Sorgen in Berlin": ("Nach: Presse und Sprache, April 2022",
        "Članek o kostumografinji Judith Philipp, ki je v žrebanju društva »Mein Grundeinkommen« za eno leto dobila brezpogojni temeljni dohodek."),
    "Die Sehnsucht nach dem Norden – was wirklich hinter dem Hygge-Trend steckt": ("Nach: GEOplus",
        "Intervju s profesorjem Berndom Henningsenom o danskem pojmu »hygge«, sreči Dancev in senčnih straneh tega trenda."),
    "Warum Haushunde das Wolfsgeheul verloren haben": ("Nach: kleinezeitung.at", "Novica o raziskavi, zakaj psi ne tulijo kot volkovi. Besedilo z vrzelmi."),
    "Forscher wollen Sonnenstrahlung mit Mondstaub dimmen": ("Nach: spiegel.de, 2023",
        "Članek o izbruhu Tambore leta 1815 in zamisli, da bi z luninim prahom zmanjšali sončno sevanje; za podčrtane dele so ponujena tri preoblikovanja."),
    "Die Sims tauchen ins Studentenleben ein": ("Nach: Online-Spielemagazin", "Predstavitev razširitve igre The Sims 4 o študentskem življenju. Besede v oklepajih so ob vrzelih."),
    "RMS Queen Elizabeth": ("Nach: br.de (Bayern 2, Kalenderblatt), 2023",
        "Radijski prispevek o čezoceanki Queen Elizabeth: krst leta 1938, prevoz vojakov med vojno, upokojitev in požar v Hongkongu."),
    "Singlereisen liegen im Trend": ("Nach: learngerman.dw.com, 2023", "Prispevek o potovanjih samskih ljudi in o tem, zakaj so priljubljena."),
}

SINGLE = ERG("Singlereisen liegen im Trend", [
    ("Deutsche Reisebüros hoffen auf Profit, weil es immer mehr ___ gibt.", "Singles / Alleinreisende / Singlereisen",
     "»ein Markt mit Zukunft, denn die Zahl der Singles in Deutschland nimmt zu«. Splošni »Menschen«, »Kunden« ali »Touristen« ni dovolj."),
    ("Im Jahr 2021 reisten in Deutschland ___ Millionen Menschen allein.", "2,41 / 2,4", "»verreisten 2021 2,41 Millionen Menschen in Deutschland allein«; samo »2« ni dovolj natančno."),
    ("Für solche Reisen entscheiden sich vor allem ___.", "Männer", "60,5 odstotka moških, 29,5 odstotka žensk."),
    ("Das Reisen ist heutzutage sicherer und ___ als früher.", "günstiger / billiger", "»dass das Reisen sicherer und günstiger geworden ist«; primernik kot »sicherer«."),
    ("Das alleine Reisen promovieren auch viele ___ mit ihren Fotos.", "Influencer", "»seitdem erfolgreiche Influencer Fotos und Videos von ihren Singlereisen posten«."),
    ("Wer auf Reisen andere Gäste kontaktieren will, macht bei ___ Freizeitaktivitäten mit.", "organisierten",
     "»kann bei organisierten Freizeitaktivitäten mitmachen«; pridevnik v dajalniku množine."),
    ("Alleinreisende Leute wissen, dass sie auf solchen Reisen ___ finden.", "keinen Partner / keinen Partner fürs Leben",
     "Gre za skupno doživetje, »nicht darum, den Partner fürs Leben zu finden«. Brez zanikanja je odgovor napačen."),
], ("Wenn man heute alleine reist, ist man nicht ___.", "einsam"), navodilo="Ergänzen Sie sinngemäß. Die richtigen Informationen hören Sie nur im Text.")

BERICHT_UVOD = ("Sie waren Zeuge eines Verkehrsunfalls, an dem ein Auto und ein E-Scooter beteiligt waren. Nach dem Unfall sprechen Sie mit dem "
                "Polizisten, der zum Unfallort kam. Er bittet Sie, einen Bericht zu schreiben, in dem Sie\n\nIhr Name ist Vasja Mlinar. "
                "Überschrift: BERICHT ÜBER ___")

OR = {
    1: {
        "A": [
            ZU("Thekengespräche per Telefon", {
                "A": "Warum telefonieren Sie nicht von zu Hause aus?", "B": "Sind Sie am Ende des Tages nicht trauriger als am Morgen?",
                "C": "Fühlen Sie mit den Leuten mit, die Ihnen über ihre Sorgen erzählen?", "D": "Wie fühlen Sie sich am Ende des Arbeitstages?",
                "E": "Trinken Sie mit den Anrufern?", "F": "Warum rufen die Leute an?", "G": "Was sagen Sie dann den Anrufern?",
                "H": "Wie sind Sie auf die Barkeeper-Sprechstunde gekommen?", "I": "Hocken Sie allein am Tresen, wenn Sie mit den Leuten telefonieren?",
            }, [
                ("Textteil 1 (»Eigentlich war das die Idee meiner Chefin.«)", "H", "Kako je nastala telefonska ura: zamisel šefice."),
                ("Textteil 2 (eine Lehrerin, ein junger Mann mit Date, ein älterer Mann …)", "F", "Našteje razloge, zakaj ljudje kličejo."),
                ("Textteil 3 (»erzähle ich ihnen, was mir hilft«)", "G", "Kaj reče klicateljem: pove, kaj njemu pomaga, ali le posluša."),
                ("Textteil 4 (in der Kneipe mehr Atmosphäre und Normalität)", "A", "Zakaj kliče iz gostilne in ne od doma."),
                ("Textteil 5 (»Mit den anderen habe ich kein Mitleid.«)", "C", "Ali sočustvuje s klicatelji: le enkrat, sicer ne."),
                ("Textteil 6 (»Im Gegenteil: … das Highlight meiner Woche«)", "B", "»Im Gegenteil« zanika vprašanje »Sind Sie … nicht trauriger?«; D ne ustreza, ker ne gre za navaden delovni dan."),
            ], ("Textteil 0 (allein mit dem Rücken zur Theke)", "I"),
               navodilo="Lesen Sie zuerst die Textteile von 1 bis 6. Lesen Sie dann die Fragen (A bis H) und entscheiden Sie, welche Frage am besten zu "
                        "welchem Textteil passt. Sie dürfen jede Frage und jeden Textteil nur einmal verwenden. Zwei Fragen sind zu viel."),
            RF("Deine Freunde – die beste Kinderband der Welt?", [
                ("Deine Freunde ist eine Kinderband, deren Songs nicht nur Kinder gerne hören.", "R", "Osvajajo tudi »die Herzen vieler Eltern«."),
                ("Während die Kinder im Konzert sind, warten die Eltern auf sie draußen vor der Halle.", "F", "Odrasli so v dvorani zadaj in celo pojejo z njimi."),
                ("Deine Freunde produzieren ähnliche Songs wie Rolf Zuckowski.", "F", "Imajo »so wenig von Rolf Zuckowski«: hiphop namesto klasičnih otroških pesmi."),
                ("Alle drei Mitglieder der Gruppe können singen.", "F", "Lukas je »der Einzige der drei, der singen kann«."),
                ("Die Band spielt in solchen Orten, wo früher schon Alternative- und Hiphop-Konzerte stattgefunden haben.", "R",
                 "Igrajo v prostorih, kot je münchenska Muffathalle, »die vielen Eltern von Alternative- oder eben auch HipHop-Konzerten vertraut ist«."),
                ("Das Lied Schokolade wurde geschrieben, noch bevor die Band komplett war.", "R", "Pesem sta naredila Sump in Pauli, Nimscheck se jima je pridružil pozneje."),
            ], ("Deine Freunde ist eine Band aus Hamburg.", "R"), navodilo="Markieren Sie in der Tabelle, ob folgende Behauptungen richtig (R) oder falsch (F) sind."),
            ERG("Deine Freunde – die beste Kinderband der Welt?", [
                ("Deine Freunde sind ___ klassische Kinderband.", "keine / nicht gerade eine", "»nicht gerade der Stereotyp einer Kinderband«."),
                ("Die Lieder dieser Band machen Spaß und haben auch eine wichtige ___ Bedeutung.", "lehrreiche / pädagogische / familiäre",
                 "Otroci poslušajo »Musik mit lustigen und lehrreichen Inhalten«; »etwas lernen«."),
                ("Das Mitglied der Gruppe Florian ist ___ von Beruf.", "Erzieher", "»Im Hauptberuf ist Sump allerdings Erzieher in einem Hamburger Kindergarten.«"),
                ("Die Idee für den Song Schokolade bekam er im ___.", "Kindergarten", "»dort hatte er die Idee, für seine Gruppe einen Song aufzunehmen«."),
                ("Die meisten Songs der Band versteht man aus ___ verschiedenen Perspektiven.", "zwei", "»zwei Bedeutungen: eine für die Kinder und eine für die Eltern«."),
                ("Beim Hören dieser Band haben die Eltern und ihre Kinder den ___ Geschmack.", "gleichen / selben / ähnlichen",
                 "Starši so »heimlich mit dem Musikgeschmack ihrer Kleinen zufrieden«."),
            ], ("Deine Freunde ist eine Band aus ___.", "Hamburg")),
        ],
        "B": [
            LU("„Die Welt, in der wir leben, ist nicht einfach so vom Himmel gefallen“", [
                ("ob / wie / dass", "»Ich bin mir unsicher, ob …«: posredno vprašanje da/ne."),
                ("weiß / verstehe / wüsste", "»Ich weiß nicht, wie …«. Zapis »weiss« ni sprejet."),
                ("waren / sind", "Množina (»Diese Fähigkeiten«), preteklik za kameno dobo."),
                ("warum / wieso / weshalb", "Vprašanje po vzroku: »Aber warum schmecken sie dann so gut?«"),
                ("ihnen / uns", "»lieferten ihnen wertvolle Energie« (dajalnik: komu?)."),
                ("eine", "»So eine Gelegenheit« (ženski spol)."),
                ("das", "»Unser Körper hat sich das gemerkt.« (si je zapomnil)."),
                ("weil / da", "Vzročni odvisnik, glagol »zusammenarbeiten« na koncu."),
                ("sie / sich / einander", "»mit welchen, die sie nicht kennen« (osebek »die«, predmet »sie«)."),
                ("worden", "Trpnik v perfektu: »hergestellt worden«."),
            ], "Sie"),
            WB("Wieso muss man Saiten-Instrumente stimmen?", [
                ("Höhe", "hoch", "Pridevnik ob »klingt«, nasprotje »tief«; primernik »höher« ni sprejet."),
                ("heizen", "Heizung", "»die Heizung anstellen« (prižgati gretje)."),
                ("benutzen", "Benutzen / Nutzen", "Posamostaljeni nedoločnik po »durch häufiges«."),
                ("Drehung", "dreht", "Glagol v sedanjiku z »man«: »dreht man … an kleinen Knöpfchen«."),
                ("Vorsicht", "vorsichtige", "Pridevnik pred posamostaljenim glagolom: »Durch das vorsichtige Drehen«."),
            ], ("Veränderung", "verändern")),
            LMC("Ohne Plankton kein Leben", [
                (["auf", "ab", "an"], "B", "»abhängen von«: »hängt … von mikroskopisch kleinen Organismen ab«."),
                (["den", "dem", "der"], "A", "Oziralni zaimek v tožilniku (»einatmen« + koga/kaj?): »den Sauerstoff, den wir einatmen«."),
                (["bezeichnet", "bezieht", "bildet"], "A", "»Als Plankton bezeichnet man …« (imenovati)."),
                (["unserer", "unseres", "unseren"], "B", "Rodilnik srednjega spola: »unseres Planeten«."),
                (["sie", "er", "es"], "C", "Nanaša se na »das Phytoplankton«."),
                (["daraus", "darin", "daran"], "A", "»um daraus organisches Material … herzustellen« (iz tega)."),
                (["weshalb", "weil", "warum"], "B", "Vzrok: »Vor allem, weil …«."),
                (["sorgt", "sorgte", "gesorgt"], "C", "Perfekt »hat … gesorgt«."),
                (["würde", "worden", "wird"], "C", "»wird es zum nahrhaften Snack« (postane)."),
                (["könnten", "müssten", "dürften"], "A", "Konjunktiv II nemožnosti: »könnten … nicht existieren«."),
            ], (["kleinen", "kleiner", "klein"], "A")),
        ],
    },
    2: {
        "A": [
            RF("RMS Queen Elizabeth", [
                ("Das Schiff wurde nach der Tochter des Königs George VI. benannt.", "F", "»nach der Ehefrau des damaligen Königs George VI.« (Queen Mum)."),
                ("Das Luxusschiff ist 315 Meter lang.", "R", "»den 315 Meter langen Schiffsrumpf«."),
                ("Während des Krieges wurden Etagenbetten ins Schwimmbecken gestellt.", "R", "»In eben diesen Swimmingpool werden … Stockbetten eingebaut.«"),
                ("Während des Krieges wurde das Schiff in grau gestrichen.", "R", "»in unauffälligem Grau gestrichen«."),
                ("Die deutschen U-Boote im Atlantik waren eine große Gefahr für die Schiffe Queen Elizabeth und Queen Mary.", "F",
                 "Ker sta bili tako hitri, podmornice »keine Gefahr für sie« niso bile nevarne."),
                ("Den Atlantik überquerte die Queen Elizabeth mehr als 900 Mal.", "R", "»nach mehr als 900 Atlantik-Überfahrten«."),
                ("Das Schiff nutzte man später auch in der Filmindustrie.", "R", "Razbitina je nastopila v filmu o Jamesu Bondu."),
            ], ("Das Schiff Queen Elizabeth wurde am 27. 9. 1938 in Glasgow getauft.", "R"),
               navodilo="Markieren Sie in der Tabelle, ob folgende Behauptungen richtig (R) oder falsch (F) sind."),
        ],
        "B": [SINGLE],
    },
    3: [
        PIS("Bericht", BERICHT_UVOD, [
            "kurz sagen, was Sie zu dem Zeitpunkt, als der Unfall passierte, machten und wo Sie waren,", "erklären, warum es zu dem Unfall kam und",
            "beschreiben, wie die Zeugen beim Unfall handelten.",
        ], "120–150", [
            "## Zgradba poročila",
            ("Naslov: dopolni »BERICHT ÜBER …« (npr. »den Verkehrsunfall an der Kreuzung … am …«).", "Poročilo je stvarno, brez nagovora in pozdrava."),
            ("1. iztočnica: kje si bil in kaj si delal (čas, kraj).", "Preteklik (Präteritum), natančni podatki."),
            ("2. iztočnica: vzrok nesreče (prehitra vožnja, rdeča luč, telefon, mokra cesta).", "»Der Unfall passierte, weil …«"),
            ("3. iztočnica: kako so ravnale priče (poklicale rešilce in policijo, nudile prvo pomoč, zavarovale mesto).", "Trpnik: »Der Krankenwagen wurde sofort gerufen.«"),
            ("Konec: kraj, datum in ime Vasja Mlinar.", "120–150 besed, stvaren slog."),
        ], 18),
        AUF("Schreiben Sie einen Aufsatz zu einem der beiden Themen. Unterstreichen Sie das gewählte Thema. Drücken Sie Ihre eigene Meinung aus "
            "und führen Sie möglichst viele Beispiele bzw. Argumente an.",
            ["Thema 1: „Wähle einen Beruf, den du liebst – und du musst keinen einzigen Tag in deinem Leben arbeiten.“ (Konfuzius)",
             "Thema 2: Haustiere adoptieren oder nicht?"], "220–250", [
            "## Načrt",
            ("Uvod: tema in stališče.", "Naslov teme podčrtaj."),
            ("1. tema: ali je mogoče delati to, kar imaš rad; vloga zaslužka, varnosti, talentov; primeri poklicev.", "Citat razloži in se do njega opredeli."),
            ("2. tema: posvojitev živali iz zavetišča (pomoč živalim, odgovornost, stroški, čas) proti nakupu ali nobeni živali.", "Primeri iz lastnih izkušenj."),
            ("Jedro: 2–3 odstavki z argumenti in primeri; povezovalci.", "Zahtevnejše strukture."),
            ("Sklep: stališče z drugimi besedami.", "220–250 besed."),
        ], 19),
    ],
}

VR = {
    1: {
        "A": [
            RF("Ein Jahr ohne Sorgen in Berlin", [
                ("Der Verein Mein Grundeinkommen verlost immer die gleiche Zahl der Grundeinkommen.", "F", "Žrebajo jih »an so viele Leute gleichzeitig, wie Geld im Topf ist«."),
                ("Leute, die regelmäßig an den Verein Geld spenden, sind automatisch an jeder Verlosung beteiligt.", "R",
                 "»Crowdhörnchen« mesečno plačujejo »und dadurch automatisch an jeder Verlosung teilnehmen«."),
                ("Judith Phillip rechnete fest damit, dass sie das Grundeinkommen gewinnt.", "F", "Dobitek »habe sie sehr überrascht«."),
                ("Das Grundeinkommen ist an die finanzielle Situation des Empfängers gebunden.", "F", "Dobi ga vsak »unabhängig vom … finanziellen Status«."),
                ("Judith Phillip meint, dass das Beziehen von Hartz IV genauso angenehm wie das bedingungslose Grundeinkommen ist.", "F",
                 "Hartz IV je »ein irrer bürokratischer Aufwand und oft ziemlich erniedrigend«."),
                ("Judith Phillip bekam das Grundeinkommen in der Zeit, als ihre Arbeit gut lief.", "F", "Denar je dobila tik pred pandemijo, ko so odpovedali vse gledališke produkcije."),
            ], ("Judith Phillip gewann 12000 Euro in der Lotterie.", "R"), navodilo="Markieren Sie in der Tabelle, ob folgende Behauptungen richtig (R) oder falsch (F) sind."),
            ERG("Die Sehnsucht nach dem Norden – was wirklich hinter dem Hygge-Trend steckt", [
                ("Die Dänen stehen schon seit Jahren auf ___ des World Happiness Report.", "einem der ersten drei Plätze / der Spitze",
                 "»belegten … immer einen der drei ersten Plätze«; »Platz eins« ne drži."),
                ("Dieses Glücksgefühl der Dänen ist laut Meik Wiking stark mit ihrer ___ verbunden.", "Lebensart / Kultur / Lebensweise",
                 "V besedi hygge »stecke alles, was dänische Lebensart ausmacht«."),
                ("Nach Meik Wiking legen die Dänen viel Wert darauf, dass ihr Leben ___ ist, dass sie viel Zeit miteinander verbringen und nett zueinander sind.",
                 "entschleunigt / langsam / gemütlich", "»die Entschleunigung, das Beisammensein, der freundliche Umgang«."),
                ("Die Arbeitsplätze in Dänemark sind ein Beweis dafür, dass den Dänen sowohl ein gutes Miteinander als auch gute ___ sehr wichtig sind.",
                 "Atmosphäre / Bedingungen / Stimmung", "»Komfort, Atmosphäre, Gemeinschaft stehen im Vordergrund.«"),
                ("Die Dänen lassen sich nicht so oft in ___ Debatten ein wie die Deutschen.", "politische / heftige / harte",
                 "»Heftige politische Auseinandersetzungen wie in Deutschland sind eher selten.«"),
                ("Dadurch, dass die Dänen in der Sprache oft auf das ___ verzichten, steigt das Gefühl der Gleichwertigkeit unter Leuten.", "Siezen / Förmliche",
                 "Lažje se tikajo (»Duzen«), torej se izogibajo vikanju."),
            ], ("Hygge ist ein ___ für das liebevolle Zufrieden- und Zusammensein.", "dänischer Ausdruck")),
            FR("Die Sehnsucht nach dem Norden – was wirklich hinter dem Hygge-Trend steckt", [
                ("Welches Problem deutet laut Professor Henningsen darauf an, dass in Dänemark doch nicht alles ideal ist?", "Niedrigere Lebenserwartung. / Fremdenfeindlichkeit.",
                 "»So ist die Lebenserwartung in Dänemark … niedriger.«"),
                ("Wozu neigen die Dänen laut Professor Henningsen, um trotz Probleme Hygge in ihren Leben zu behalten?", "Zur Selbsttäuschung.",
                 "»auf einem mehr oder weniger bewussten Willen der Dänen zur Selbsttäuschung«."),
                ("Wovor warnt Professor Henningsen die Deutschen, die sich nach Hygge in ihren Leben sehnen?",
                 "Vor dem Sichverschließen vor dem politischen Geschehen und den Problemen des Alltags. / Sich nur auf das eigene Glück zu konzentrieren.",
                 "»das mentale Sichverschließen vor dem politischen Weltgeschehen … kann gefährlich sein«."),
                ("Was hindert in Deutschland die Umsetzung des Konzepts Hygge in den Alltag?", "Die Wirklichkeit.", "»Aber so ist die Wirklichkeit auch in Deutschland nun einmal nicht.«"),
                ("Warum sind die Dänen so produktiv und motiviert bei ihrer Arbeit?", "Weil es die Arbeitgeber wichtig finden, dass der Einzelne zufrieden mit seinem Leben ist.",
                 "»die Arbeitgeber viel daran setzen, dass der Einzelne mit seinem Leben zufrieden ist«."),
                ("Was findet Professor Henningsen außer Hygge noch gut in Dänemark?", "Die Dankbarkeit.", "»die oft zu erlebende Dankbarkeit«."),
            ], ("Wofür steht das dänische Wort Hygge?", "Für ein liebevolles Zufrieden- und Zusammensein.")),
        ],
        "B": [
            LU("Warum Haushunde das Wolfsgeheul verloren haben", [
                ("wie / so wie", "Primerjava: »heulen nicht wie Wölfe«."),
                ("das", "Člen pred posamostaljenim »Heulen« (srednji spol, tožilnik)."),
                ("von", "»anhand von 68 … Hunden« (brez člena)."),
                ("Darüber", "Stalna zveza »darüber hinaus« (poleg tega)."),
                ("zeigen / zeigten / belegen", "»Die Ergebnisse zeigen, dass …«."),
                ("dazu", "»neigen zu«, pred nedoločnikom z »zu« zaimenski prislov »dazu«."),
                ("bei / unter", "»nur bei älteren Hunden«."),
                ("an", "»annehmen« (domnevati): »Sie nehmen also an, dass …«."),
                ("wegen / aufgrund", "Vzrok z rodilnikom: »wegen ihres veränderten sozialen Umfelds«."),
                ("Deshalb / Daher / Deswegen / Darum", "Posledični prislov na začetku, za njim glagol »würden«."),
            ], "des"),
            LMC("Forscher wollen Sonnenstrahlung mit Mondstaub dimmen", [
                (["Beim Ausbruch des Tamboras im Jahr 1815,", "Im Ausbruch des Tamboras im Jahr 1815,", "Mit dem Ausbruch des Tamboras im Jahr 1815,"], "A",
                 "Časovni odvisnik z »als« skrčiš v »bei« + posamostaljeni glagol: »Beim Ausbruch«."),
                (["weshalb sich im Folgejahr die klimatischen Auswirkungen der Katastrophe in einem globalen Maßstab zeigten.",
                  "weil sich im Folgejahr die klimatischen Auswirkungen der Katastrophe in einem globalen Maßstab zeigten.",
                  "weswegen sich im Folgejahr die klimatischen Auswirkungen der Katastrophe in einem globalen Maßstab zeigten."], "B",
                 "»denn« izraža vzrok, enako »weil«. »weshalb/weswegen« bi izražala posledico."),
                (["Genau an diesem Effekt haben Klimaschützer heute Interesse.", "Genau für diesen Effekt haben Klimaschützer heute Interesse.",
                  "Genau um diesen Effekt zeigen Klimaschützer heute Interesse."], "A", "Vezava »Interesse haben an« + dajalnik."),
                (["von der Einstrahlung unserer Sonnenenergie ab.", "von der auf uns eingestrahlten Sonnenenergie ab.", "von der auf uns einstrahlenden Sonnenenergie ab."], "C",
                 "Oziralni odvisnik v tvorniku sedanjika (»die … einstrahlt«) postane deležnik I: »einstrahlenden«."),
                (["Wenn es die Kraft der Sonne kontrollierter zu drosseln gelänge,", "Wenn die Kraft der Sonne doch kontrollierter zu drosseln begänne,",
                  "Im Falle, dass die Sonne die Kraft kontrollieren würde,"], "A", "Pogojnik brez veznika (glagol na začetku) preoblikuješ v odvisnik z »wenn«, glagol gre na konec."),
            ], (["mit dieser Technik könnte die Menschheit den Klimawandel bekämpfen.", "mit dieser Technik könnte der Klimawandel die Menschheit bekämpfen.",
                 "mit dieser Technik der Menschheit den Klimawandel bekämpfen zu können."], "A"),
               navodilo="Lesen Sie den Text und markieren Sie die richtige Umformung des unterstrichenen Satzteiles (A, B oder C). Nur eine Antwort ist richtig.",
               poglavja=["odvisniki_de", "konjunktiv_de", "trpnik_de"]),
            WB("Die Sims tauchen ins Studentenleben ein", [
                ("bestimmen", "bestimmt", "Prislov »bestimmt« (gotovo)."),
                ("erweitern", "Erweiterung", "Samostalnik po »die«: »die Erweiterung kam auf den Markt«."),
                ("begeistert", "Begeisterung", "»auf große Begeisterung stoßen«."),
                ("wählen", "Wahl / Auswahl", "»die Wahl haben zwischen …«."),
                ("begabt", "Begabung / Begabungen", "»Je nach Interesse und Begabung«."),
                ("sich unterscheiden", "unterschiedliche / verschiedene", "Pridevnik pred samostalnikom: »ganz unterschiedliche Studienfächer«."),
                ("wohnen mit", "Mitbewohnern", "Dajalnik množine po »mit den«: »mit den Mitbewohnern«."),
                ("Übung", "üben", "Nedoločnik za »können«: »sich … üben«; »ausüben« ni pravilno."),
                ("Fleiß", "fleißig", "Prislov: »fleißig lernen«."),
                ("schlechter", "verschlechtern", "»sich verschlechtern« (poslabšati se)."),
            ], ("machen", "Macher")),
        ],
    },
    2: {
        "A": [
            FR("RMS Queen Elizabeth", [
                ("Welche Beziehung hatte die Queen Elizabeth zum König George VI.?", "Sie war seine Ehefrau.", "Ladjo so poimenovali »nach der Ehefrau des damaligen Königs«."),
                ("Welche Farbe hatten die Schornsteine des Schiffes Queen Elizabeth?", "Sie waren rot.", "»das königliche Schiff mit den roten Schornsteinen«."),
                ("Was passierte während des Krieges mit dem Schwimmbecken an Bord?", "Man füllte es mit Stockbetten. / Man nutzte es als Schlafraum.",
                 "»Stockbetten eingebaut statt Wasser eingelassen«."),
                ("Warum waren die deutschen U-Boote im Atlantik ungefährlich für die Schiffe Queen Elizabeth und Queen Mary?", "Weil die Schiffe zu schnell waren.",
                 "»Weil die Luxusliner so schnell sind, sind die … U-Boote … keine Gefahr.«"),
                ("Wie lange hätte der Krieg laut Churchill ohne die beiden Schiffe gedauert?", "Ein Jahr länger.", "»hätte der Krieg noch ein Jahr länger gedauert«."),
                ("Wie oft überquerte die Queen Elizabeth den Atlantik?", "Mehr als 900 Mal.", "»nach mehr als 900 Atlantik-Überfahrten«."),
                ("Was wollte ein chinesischer Milliardär mit dem Schiff machen?", "Eine schwimmende Universität.", "»zur schwimmenden Universität umbauen lassen«."),
            ], ("Wo sammelten sich 300 000 Menschen am 27. 9. 1938?", "Am Ufer des Clyde River."), navodilo="Beantworten Sie kurz die Fragen."),
        ],
        "B": [SINGLE],
    },
    3: [
        PIS("Bericht", BERICHT_UVOD, [
            "kurz sagen, was Sie zu dem Zeitpunkt, als der Unfall passierte, machten und wo Sie waren,", "erklären, warum es zu dem Unfall kam,",
            "beschreiben, wie die Zeugen beim Unfall handelten und", "vorschlagen, wie man die Sicherheit an dem Ort, wo es zum Unfall kam, verbessern könnte.",
        ], "150–180", [
            "## Zgradba poročila",
            ("Naslov »BERICHT ÜBER den Unfall …« s krajem in časom.", "Stvaren slog, brez nagovora."),
            ("1. iztočnica: kje si bil in kaj si delal.", "Präteritum."),
            ("2. iztočnica: vzrok nesreče.", "Vzročni odvisniki, brez ugibanja."),
            ("3. iztočnica: ravnanje prič.", "Trpnik in natančni glagoli (alarmieren, Erste Hilfe leisten)."),
            ("4. iztočnica: predlogi za večjo varnost (semafor, kolesarska steza, omejitev hitrosti, osvetlitev).", "Konjunktiv II: »Man sollte …«, »Es wäre sinnvoll, …«."),
            ("Konec: ime Vasja Mlinar.", "150–180 besed."),
        ], 18),
        AUF("Schreiben Sie einen Aufsatz zu einem der beiden Themen. Unterstreichen Sie das gewählte Thema.", [
            "Thema 1: Die Rolle der Nebenfiguren im Roman „Das Mädchen mit dem Fingerhut“",
            "Thema 2: „Irgendwann verstehst du, was ich sage, Yiza. Ich muss es dir nicht beibringen. Es funktioniert so. Auf einmal kannst du reden wie ich. "
            "Und ich wie du.“ (S. 100)",
        ], "250–300", [
            "## Načrt",
            ("Uvod: avtor, delo, izbrana tema in teza.", "Brez obnove celotne zgodbe."),
            ("1. tema: stranski liki (prodajalka na tržnici, »stric«, Schamhan, ljudje v bolnišnici in na postaji) in njihova vloga za Yizino pot.",
             "Za vsak lik povej, kaj pove o družbi."),
            ("2. tema: sporazumevanje brez skupnega jezika med Yizo in Arianom; jezik kot most in zaupanje.", "Citat razloži v sobesedilu."),
            ("Jedro: 2–3 odstavki z dokazi iz romana.", "Zahtevnejše strukture."),
            ("Sklep: lastno vrednotenje.", "250–300 besed."),
        ], 21, delo="Michael Köhlmeier: „Das Mädchen mit dem Fingerhut“"),
    ],
}
