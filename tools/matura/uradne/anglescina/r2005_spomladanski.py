# Angleščina, spomladanski rok 2005 (M051-241-1-1/2/3 osnovna, M051-242-1-1/3 višja raven; pola 2 je skupna). Naloge RIC,
# rešitve po navodilih za ocenjevanje M051-241-1-4; razlage so naše. Izhodiščnih besedil in posnetkov ne objavljamo.
# Zgradba 2005: kot 2006 (naloga z glagoli ima 15 vrzeli, pri slušnih nalogah ni primera).
LETO, ROK = 2005, "spomladanski"
DATUM = "sobota, 4. junij 2005"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m051-241-1-1/2007110507083051/?m=1194242910", 2: "https://www.ric.si/mma/m051-241-1-2/2007110507091117/?m=1194242951", 3: "https://www.ric.si/mma/m051-241-1-3/2007110507100345/?m=1194243003"},
    "VR": {1: "https://www.ric.si/mma/m051-242-1-1/2007110507113191/?m=1194243091", 2: "https://www.ric.si/mma/m051-241-1-2/2007110507091117/?m=1194242951", 3: "https://www.ric.si/mma/m051-242-1-3/2007110507121201/?m=1194243132"},
    "ocenjevanje": "https://www.ric.si/mma/m051-241-1-4/2007110507104019/?m=1194243040",
}
TOCKE = {("OR", 1): 65, ("OR", 2): 14, ("OR", 3): 38, ("VR", 1): 75, ("VR", 2): 14, ("VR", 3): 45}
CAS = {("OR", 1): "80 minut (40 + 40)", ("VR", 1): "80 minut (40 + 40)", ("OR", 3): "90 minut (30 + 60)", ("VR", 3): "90 minut (40 + 50)"}
DELI = {("OR", 3): {"A": "A) VODENI SPIS", "B": "B) DALJŠI PISNI SESTAVEK"},
        ("VR", 3): {"A": "A) DALJŠI PISNI SESTAVEK", "B": "B) KNJIŽEVNOST – PISNI SESTAVEK"}}

VIRI = {
    "We're all going bananas": ("Adapted from an article in The Observer, 30 June 2002, by Robin McKie",
        "Članek o priljubljenosti banan v Veliki Britaniji in njihovi zgodovini."),
    "When Mexico had its day in the sun": ("Adapted from an article in The Independent, 9 November 2002, by Chris Coplans",
        "Članek o Aztekih, Tenochtitlanu in španskem osvajanju. Odstavki so označeni s črkami A–H."),
    "White mischief": ("Adapted from an article in The Guardian, 9 December 2002, by William Dalrymple",
        "Članek o mešanih zakonih med Britanci in Indijci okoli leta 1800. Povedi A–K so pod besedilom."),
    "How my office was turned into a five-star bedroom": ("Adapted from an article in The Observer on Sunday, 6 May 2001, by Alan Ruddock",
        "Nekdanji urednik The Scotsman obišče staro uredništvo v Edinburgu, ki je postalo hotel."),
    "Life support": ("Adapted from an article in The Observer Magazine, 3 March 2002, by Lucy Siegle",
        "Prijateljici Sharon Maguire in Tracey MacLeod govorita druga o drugi."),
    "Lost for words?": ("Adapted from an article in The Observer, 12 January 2003, by Robin McKie",
        "Članek o upadanju jezikovnih spretnosti otrok in pomenu jezika za človeka."),
    "'Disoriented' doctor seen weeks after he vanished": ("Adapted from an article in The Independent, 16 August 2003, by Martin Hickman",
        "Članek o pogrešanem zdravniku Richardu Stevensu. Glagoli v oklepajih so ob vrzelih."),
    "Meals make us human": ("Adapted from an article in The Guardian, 14 September 2002, by Felipe Fernandez-Armesto",
        "Članek o debelosti in izginjanju skupnih obrokov. Besede v oklepajih so ob vrzelih."),
}

BANANE = SA("We're all going bananas", None, [
    ("What is one of the reasons for the banana boom in the UK?", "Health consciousness.", "Sprejeti so tudi gospodarsko zdravje države, prehrana ali spretno trženje."),
    ("When could the people in Britain taste a banana for the first time?", "A century ago.", "Prva hlajena pošiljka pred 100 leti; sprejeto je tudi 16. stoletje."),
    ("Besides being the ultimate food, what else speaks of bananas' versatility?", "Skins can be used as fertiliser.", "Ali: zdravilo za mačka, krvni tlak, serotonin in dopamin."),
    ("Who does not benefit from the rise of the nation's favourite fruit?", "Banana plantation workers.", "Plačani so zelo slabo."),
    ("What proves that bananas were brought to the UK before Victorian times?", "Archaeological excavations (a 16th-century banana).", "Ostanki banane iz 16. stoletja v Londonu."),
    ("What prevented the refrigerated shipment of bananas to the UK?", "Wars (World War I and II).", "»At times of war … bananas disappeared«."),
    ("Who took advantage of the banana day (in 1946)?", "Auberon Waugh's father.", "Pojedel je vse tri banane svojih otrok."),
], ("When was record banana consumption recorded?", "Over the last 12 months."))

HOTEL = TFNG("How my office was turned into a five-star bedroom", [
    ("From the very beginning the building was meant to be a hotel.", "F", "Zgrajena je bila kot časopisna hiša."),
    ("The Scotsman was delivered to many parts of Scotland.", "T", "Vlaki so časopis vozili v oddaljene dele Škotske."),
    ("Being editor at The Scotsman was an important promotion for the author.", "NG", "O napredovanju avtor ne govori."),
    ("The lower part of the building was in poor condition.", "T", "Temni, s smetmi napolnjeni prostori."),
    ("The building became difficult to use towards the turn of the century.", "T", "»had become unmanageable by the end of the century«."),
    ("A lot of people saw an opportunity to turn the building into a hotel.", "F", "Tega ni razumel nihče; le Jonathan Wix."),
    ("At the time of the author's visit all the rooms in the hotel were in use.", "F", "Pripravljenih je le okoli 40 od 68 sob."),
    ("The author used to sleep in his office.", "NG", "Da je v pisarni spal, ne piše."),
    ("Smoking during meetings was banned in the editor's office.", "F", "»It used to host smoky conferences«."),
], ("The author felt strange when he arrived in Edinburgh because of two things.", "T"))

ZDRAVNIK = GF("'Disoriented' doctor seen weeks after he vanished", None, [
    ("has been spotted", "primer: has been spotted"),
    ("had been", "Poročani govor: »Police said there had been …«."),
    ("staring", "Deležnik na -ing."),
    ("was heading / would head", "Poročani govor."),
    ("seen", "Trpni deležnik: »the man seen on …«."),
    ("disappeared", "Preteklik po »since«."),
    ("to go", "»about to go missing«."),
    ("left", "Preteklik."),
    ("leaving", "»record him leaving«."),
    ("has made", "Sedanji dovršnik: do zdaj."),
    ("has been withdrawn", "Trpnik v sedanjem dovršniku."),
    ("to talk", "»found difficult to talk about«."),
    ("to have boarded", "»thought wrongly to have boarded«: dovršni nedoločnik."),
    ("has been confirmed", "»until now«: sedanji dovršnik v trpniku."),
    ("may / might have suffered", "Sklepanje o preteklosti; sprejeto je tudi »may be suffering«."),
    ("lives", "Sedanjik."),
], "vb")

OBROKI = GF("Meals make us human", None, [
    ("global", "primer: global"),
    ("cultural", "»more than a cultural …«."),
    ("successful", "»more successful in absorbing fat«."),
    ("encouraging", "Deležnik na -ing ob »disturbing«."),
    ("disturbance(s)", "»deeper disturbances in our eating habits«."),
    ("stability", "»The stability of our homes«."),
    ("loneliness", "»The loneliness of the fast-food eater«."),
    ("tearfully", "Prislov ob »ardently«."),
    ("movement", "»The anti-cooking movement«."),
    ("scientific", "Pridevnik."),
    ("nobly", "Prislov pred »conceived«."),
], "wf")

ZDRAVJE = REC("Wild health", "You're going to hear an interview with an animal behaviourist about animal self-medication.", None)
GOWER = REC("Pauline Gower", "You are about to hear an interview with Penelope Dent, Pauline Gower's biographer.", None)
POLA2 = [
    TF(ZDRAVJE, [
        ("Research on animal self-medication started about 30 years ago.", "T", "Leta 1972 (oddaja je iz začetka 2000-ih)."),
        ("Chimpanzees choose the leaves by smell.", "F", "List otipajo z usti."),
        ("They fold the leaves before eating them.", "T", "Zložijo ga kot harmoniko."),
        ("It took five years before scientists discovered the reasons for their behaviour.", "F", "Raziskave so trajale dve desetletji."),
        ("The leaves cure many different diseases.", "F", "Odstranjujejo le črevesne zajedavce."),
        ("Young animals eat their mother's dung to improve their digestion.", "T", "Tako si vzpostavijo dobre črevesne bakterije."),
        ("Birds on a Scottish island are attacked by sheep.", "T", "Ovce na otoku Foula grizejo noge mladičev čiger."),
    ], None),
    LNOTE(GOWER, [
        ("When did Pauline's flying career begin?", "Seventy years ago.", "»70 years ago this month«."),
        ("How did her parents feel about her flying?", "They didn't like it.", "Mati upa, da ne bo letela; oče ne bo plačal."),
        ("What was her father's job?", "An MP (and the local mayor).", "Poslanec, prej župan."),
        ("What did she give up to pay for flying lessons?", "New dresses.", "Denar za obleke je porabila za ure letenja."),
        ("When did her father buy her an aeroplane?", "For her 21st birthday.", "»give her a plane for her 21st birthday«."),
        ("According to Pauline, what was wrong with the planes she hired?", "They were badly maintained.", "»in such poor condition«."),
        ("What business did she run?", "An air-taxi service.", "Ženski letalski taksi v Kentu."),
    ], None),
]

ESEJ_TEME = ["Modern man lives increasingly in the future and neglects the present", "Even in the presence of others we are completely alone"]
ESEJ_KORAKI = [
    "## Načrt",
    ("Uvod: preoblikuj trditev in povej stališče.", "Razpravljalni esej z utemeljenim mnenjem."),
    ("1. naslov: načrtovanje kariere, varčevanje, skrb za prihodnost proti uživanju trenutka.", "Podpri s primeri iz vsakdanjega življenja."),
    ("2. naslov: osamljenost med ljudmi, površni stiki, družbena omrežja.", "Lastna izkušnja je dobrodošla."),
    ("Sklep: stališče z drugimi besedami.", ""),
]

OR = {
    1: [
        BANANE,
        MATCH("When Mexico had its day in the sun", None, {
            k: (f"Paragraph {k}", "") for k in "ABCDEFGH"
        }, [
            ("Spanish buildings in Tenochtitlan were knocked down to help archaeologists work.", "F", "Leta 1978 so kolonialne stavbe porušili zaradi izkopavanj."),
            ("In the end, Motecuhzoma was too indecisive to defeat the Spaniards.", "H", "»he hesitated and … lost his nerve«."),
            ("Stories about Aztecs fascinated the author when he was very young.", "B", "»As a schoolboy I was intrigued«."),
            ("Cortez conquered Tenochtitlan despite having only a small army.", "G", "»undermanned, without funds«."),
            ("When in Mexico, the author could not believe how many valuable pieces of Aztec civilisation have been preserved.", "C", "»mesmerised by the abundance of treasures«."),
            ("There is more than one theory on how the famous Aztec king passed away.", "H", "Kamenje lastnih ljudi ali skrivno zadavljenje."),
            ("The Aztecs' symbol of power was destroyed by the European invaders.", "E", "Španci so porušili Templo Mayor."),
            ("It is difficult to understand how cruelty and a sense of art could go hand in hand.", "C", "Isti ljudje so ustvarjali umetnine in žrtvovali tisoče."),
            ("You feel respect when you see what sort of buildings the Aztecs were capable of building.", "D", "Obiskovalci so prevzeti nad velikostjo piramid."),
        ], [("The exhibition of Aztec culture in England will be an outstanding one.", "A")]),
        HOTEL,
        GF("Life support", None, [
            ("where", "primer: where"),
            ("then", "»Since then«."),
            ("were", "Preteklik: »when we were …«."),
            ("when / as / after", "Časovni veznik."),
            ("at", "»at impressionable ages«."),
            ("there", "»There was quite a lot of mileage«."),
            ("up", "»turning up«."),
            ("it", "»it was similar to …«."),
            ("an", "»the end of an era«."),
            ("to", "»went to great lengths to …«."),
            ("with", "»have a big argument with her«."),
            ("down", "»put the phone down«."),
            ("because / as / since", "Vzročni veznik."),
            ("like", "»like a star«."),
            ("and", "»focused and diligent«."),
            ("who / that", "»a slacker who avoids stress«."),
        ], "gf"),
        ZDRAVNIK,
        OBROKI,
    ],
    2: POLA2,
    3: [
        {**PIS("Letter", """You went on a two-week language course in London, but on the second day you had an accident at your language school and were taken to hospital. The course director was very helpful during your hospitalisation in London.
Write a letter of about 100–120 words to the course director in which you:""", [
            "express some reasons for your gratitude to her;",
            "suggest two ways of how similar accidents could be avoided.",
        ], "100–120", [
            "## Zgradba pisma",
            ("Your address top right, date, the director's address on the left.", "Oblika pisma: oba naslova, datum, nagovor, pozdrav, ime in podpis."),
            ("Thank you for visiting me every day and calling my parents.", "1. alineja: zakaj si hvaležen; navedi več razlogov."),
            ("The stairs were wet and slippery, so a warning sign would help.", "2. alineja: prvi predlog."),
            ("Better lighting in the corridors could also prevent accidents.", "2. alineja: drugi predlog."),
            ("Yours sincerely, Dominik(a) Novak", ""),
        ], "Zahvalno pismo z razlogi za hvaležnost in dvema predlogoma; 100–120 besed.",
            glava="Prešernova 5\n1530 Srednja vas\nSlovenija\n\n4th June 2005\n\nSusan Heyworth\nSEE EUROPE\n12 Sherwood St\nLondon W1F 7BR\nEngland\n\nDear Ms Heyworth,"), "tocke": 18},
        ESEJ(ESEJ_TEME, "220–250", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 220–250 besed."),
    ],
}

VR = {
    1: [
        BANANE,
        GAPS("White mischief", None, {
            "A": "I am sure that I am hardly alone in making this sort of discovery.",
            "B": "James Dalrymple was the first of my kinsmen to make an appearance.",
            "C": "No one in my family seemed to know about this, though it should not have been a surprise.",
            "D": "But other charges against Kirkpatrick were of a much more serious nature.",
            "E": "The rise of the Victorian Evangelicals in the 1830s and 40s slowly killed off the intermingling of Indian and British ideas, religions and ways of life.",
            "F": "It is as if the Victorians succeeded in colonising not just India but also, more permanently, our imaginations.",
            "G": "It seems to have been a measure of the strangeness of their marriage that the two agreed to split the upbringing of their children according to sex.",
            "H": "That meant that he had embraced Islam and had become a practising Shi'a Muslim.",
            "I": "Kirkpatrick's children entered the new culture without ever looking back or returning to India.",
            "J": "The period seemed to be full of unexpected collisions and intermixings.",
            "K": "It was said that he had given up wearing English clothes for all but the most formal of occasions.",
        }, [
            ("D", "Ekscentričnosti niso škodile karieri; »First, there were …« uvede resnejše obtožbe."),
            ("H", "Poroka z muslimanko pomeni prestop v islam; zato dvomi o njegovi lojalnosti."),
            ("B", "Sorodniki so dolgočasni; »But he entered stage left …« govori o Jamesu Dalrymplu."),
            ("G", "Fantje v Madras kot kristjani, hči ostane muslimanka."),
            ("J", "Obdobje prepletanj; »With brothers and sisters … divided between Christianity and Islam«."),
            ("C", "Indijski prednik: družina o tem ni vedela."),
            ("A", "Tretjina britanskih moških v Indiji je zapuščala imetje indijskim ženam: ni edini."),
            ("E", "Mešanje ni trajalo: viktorijanski evangeličani v 30. in 40. letih."),
            ("F", "Presenečeni smo, ker so viktorijanci kolonizirali tudi našo domišljijo."),
        ], "K", "sentences", odvecnih=1),
        HOTEL,
        GF("Lost for words?", None, [
            ("of", "primer: of"),
            ("up", "»summed up«; zaradi napake v poli je sprejet tudi »of«."),
            ("parents", "Starši so izgubili umetnost pogovora z otroki."),
            ("At", "»At the age of …«."),
            ("all", "»at all«."),
            ("words", "»In other words«."),
            ("been", "»has been predicted«."),
            ("language", "Shaw: »no respect for their language«."),
            ("not", "»hard not to …«."),
            ("who / that", "»those who lose …«."),
            ("ability", "»Robbed of an ability to follow …«."),
            ("people", "»more and more people will give up thinking«."),
            ("on / over", "»take on / over the roles«."),
            ("for", "»a particularly alarming prospect for a …«."),
            ("and", "Priredje."),
            ("into / within", "Predlog."),
            ("a / one", "»in a day«."),
            ("it", "»it was found that …«."),
            ("what", "»It is what makes the world go round«."),
            ("role / function / value / status / purpose", "Samostalnik."),
            ("between / among", "Predlog."),
            ("Only", "»Only …«: omejitev."),
            ("gave / brought", "Preteklik."),
            ("to", "»from … to …«."),
            ("(al)though", "Dopustni veznik."),
            ("because", "»just because …«."),
        ], "gf"),
        ZDRAVNIK,
        OBROKI,
    ],
    2: POLA2,
    3: [
        ESEJ(ESEJ_TEME, "180–220", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 180–220 besed."),
        LIT("Discuss the quarrel between Gatsby and Tom in the Plaza Hotel (Chapter 7).", "F. Scott Fitzgerald: The Great Gatsby", "220–250", [
            "## Načrt eseja",
            ("Teza: v hotelu Plaza se Gatsbyjeve sanje o Daisy zlomijo.", "Piši o prepiru v 2. delu 7. poglavja, ne o romanu na splošno."),
            ("Napetost v vročini, »old sport«, Tom razkrije Gatsbyjevo preteklost in posle.", "Prepir vidimo skozi Nickove oči; omeniš lahko Daisy in Jordan."),
            ("Gatsby zahteva, da Daisy reče, da Toma ni nikoli ljubila; Daisy omahne.", "Lahko se postaviš na Gatsbyjevo ali Tomovo stran."),
            ("Sklep: kdo je zmagal in zakaj; lastna presoja.", ""),
        ], "Esej o prepiru med Gatsbyjem in Tomom v hotelu Plaza; 220–250 besed."),
    ],
}
