# Angleščina, jesenski rok 2004 (M042-241-1-1/2/3 osnovna, M042-242-1-1/3 višja raven; pola 2 je skupna). Naloge RIC,
# rešitve po navodilih za ocenjevanje M042-241-1-4; razlage so naše. Izhodiščnih besedil in posnetkov ne objavljamo.
# Pola 1 osnovne ravni je na RIC objavljena le v različici za italijansko narodno skupnost (M042-241-1-1I); naloge so
# enake, navodila so v italijanščini. Zgradba 2004: povezovanje in TRUE/FALSE/NOT GIVEN imata po 10 postavk.
LETO, ROK = 2004, "jesenski"
DATUM = "sobota, 28. avgust 2004"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m042-241-1-1i/2011020214520203/?m=1296654723", 2: "https://www.ric.si/mma/m042-241-1-2/2011021812555893/?m=1298030158", 3: "https://www.ric.si/mma/m042-241-1-3/2011021812562117/?m=1298030181"},
    "VR": {1: "https://www.ric.si/mma/m042-242-1-1/2011021813202404/?m=1298031637", 2: "https://www.ric.si/mma/m042-241-1-2/2011021812555893/?m=1298030158", 3: "https://www.ric.si/mma/m042-242-1-3/2011021813213768/?m=1298031697"},
    "ocenjevanje": "https://www.ric.si/mma/m042-241-1-4/2011021812564248/?m=1298030202",
}
TOCKE = {("OR", 1): 67, ("OR", 2): 14, ("OR", 3): 38, ("VR", 1): 76, ("VR", 2): 14, ("VR", 3): 45}
CAS = {("OR", 1): "80 minut (40 + 40)", ("VR", 1): "80 minut (40 + 40)", ("OR", 3): "90 minut (30 + 60)", ("VR", 3): "90 minut (40 + 50)"}
DELI = {("OR", 3): {"A": "A) VODENI SPIS", "B": "B) DALJŠI PISNI SESTAVEK"},
        ("VR", 3): {"A": "A) DALJŠI PISNI SESTAVEK", "B": "B) KNJIŽEVNOST – PISNI SESTAVEK"}}

VIRI = {
    "Beijing rushes to \"greenify\" environment": ("Adapted from an article in The Guardian Newspapers, 28 November 2000, by John Gittings",
        "Članek o pomanjkanju vode v Pekingu in na Kitajskem."),
    "The ascent of one woman": ("Adapted from an article in The Guardian, 3 April 2003, by Esther Addley",
        "Članek o raziskovalki šimpanzov Jane Goodall. Odstavki so označeni s črkami A–H."),
    "Holy emperors! It's the birthplace of Europe": ("Adapted from an article in The Independent, 9 February 2003, by Jeremy Atiyah",
        "Avtor z očetom potuje z vlakom v Aachen h grobu Karla Velikega. Povedi A–K so pod besedilom."),
    "Father Teds": ("Adapted from an article in The Observer Magazine, 26 January 2003, by Chris Steele-Perkins",
        "Fotograf se spominja britanskih Teddy Boys in jih po letih znova poišče."),
    "How to be an ecotourist": ("Adapted from an article in The Guardian, 9 March 2002",
        "Članek o ekoturizmu in odgovornem potovanju."),
    "Beauty is skin deep – and also fur free": ("Adapted from an article in The Observer Magazine, 8 June 2003, by Robin McKie",
        "Članek o tem, zakaj je človek izgubil dlako."),
    "The grass is greener": ("Adapted from an article in The Observer Magazine, 3 March 2002, by Tamsin Blanchard",
        "Članek o oblikovalki Helen Ellery in njenem stanovanju v Londonu. Glagoli v oklepajih so ob vrzelih."),
    "It's good to talk – but…": ("Adapted from an article in The Observer Magazine, 8 December 2002, by Alexander Garrett",
        "Avtor opisuje, kako je ostal brez telefonske linije. Besede v oklepajih so ob vrzelih."),
}

PEKING = SA("Beijing rushes to \"greenify\" environment", None, [
    ("Why has concern for the environment become more important recently?", "Because of the 2008 Olympics.", "Kandidatura za »zelene« olimpijske igre."),
    ("During whose leadership did Beijing lose many of its green areas?", "Mao's.", "»much of it ripped out in the Maoist decades«."),
    ("In which period was Beijing a green city?", "In the Ming period.", "Ko so ga zgradili cesarji dinastije Ming."),
    ("Name two factors representing the threat to water reserves.", "Drought and pollution.", "Zahtevana sta oba dejavnika."),
    ("Mention one of the causes for the enormous waste of water in Beijing.", "Poorly maintained mains.", "Ali: voda je skoraj zastonj, malo družbene zavesti. Pralni stroji in stranišča niso sprejeti."),
    ("Why is the government reluctant to increase the price of water drastically?", "It could provoke unrest.", "»a rapid price hike could provoke unrest«."),
    ("What is the effect of water problems on farmers in some areas?", "Disputes over water sharing.", "Odgovori z »war« niso sprejeti."),
], ("What has made Tiananmen Square more pleasant?", "Grass areas."))

TEDDY = TFNG("Father Teds", [
    ("Many people were scared of the Teddy Boys.", "T", "»the first teenage embodiment of dread to all decent … citizens«."),
    ("Teddy Boy fan clubs appeared across the country.", "NG", "O klubih oboževalcev besedilo ne govori."),
    ("It is not known why the youngsters were called Teddy Boys.", "F", "Ime izvira iz edvardijanskega sloga oblačenja (»hence the Teddy«)."),
    ("The author's father was strict when the son tried to imitate the Teddy Boys' style.", "T", "Oče mu je čevlje vrgel v ogenj."),
    ("The Teddy Boys became of interest to the media again about 20 years later.", "T", "V 70. letih je revija naročila fotografije oživljenih Tedov."),
    ("The author was disappointed by the Teds' rock'n'roll party.", "F", "»A night out with the Teds was generally a good crack«."),
    ("The book The Teds has been translated into French and German.", "NG", "Omenjen je le ponatis."),
    ("The author wanted to meet some of the people mentioned in the book.", "T", "»I decided to go back and find some of the characters«."),
    ("Danny was for a while financially supported by the author.", "NG", "O denarni pomoči ni govora."),
    ("Despite health problem Danny and Sue still socialise.", "T", "Danny hodi na rock'n'roll večere, Sue je dejavna v združenju."),
], ("Teddy Boys were the beginners of a new culture among young people.", "T"))

HELEN = GF("The grass is greener", None, [
    ("has found", "primer: has found"),
    ("serves", "Sedanjik: »which now serves as her office«."),
    ("leading", "Deležnik: »a trail of slime leading to …«."),
    ("made", "»If only … made themselves at home«: želja."),
    ("to be", "»as far away … as it is possible to be«."),
    ("keep", "»it is not the waves that keep Helen awake«."),
    ("has filled / fills", "Rezultat do zdaj."),
    ("has lived / has been living", "»since her days«: sedanji dovršnik."),
    ("applied", "Preteklik."),
    ("had already decided", "Predpreteklik z »already«."),
    ("has been fitted / is fitted", "Trpnik."),
    ("(has been) taken", "Trpni deležnik: »a colour palette taken directly from …«."),
    ("hung / hanging", "Deležnik."),
    ("Going", "Gerundij kot osebek: »Going home … is an inspiration«."),
    ("live / are living", "Sedanjik."),
    ("was presented", "Trpnik v pretekliku."),
], "vb")

TELEFON = GF("It's good to talk – but…", None, [
    ("dependency", "primer: dependency"),
    ("poor", "»the signal was extremely poor«."),
    ("commitment", "»a service commitment«."),
    ("frustrating", "Pridevnik na -ing."),
    ("response", "Samostalnik."),
    ("confirmation", "Samostalnik."),
    ("equipment", "Neštevni samostalnik."),
    ("Eventually", "Prislov na začetku povedi."),
    ("knowledge / knowing", "Samostalnik."),
    ("urgent", "Pridevnik."),
    ("appointed / appointment", "Deležnik ali samostalnik."),
], "wf")

TIZIAN = REC("Titian", "You are going to hear a contemporary artist talking about Titian and his art.", None)
SVECE = REC("Candles have become a hit", "You are going to hear an interview with Wendy Harris about candles.", None)
POLA2 = [
    TF(TIZIAN, [
        ("The three nymphs are in the centre of the painting.", "F", "Dojenčki so na eni strani slike."),
        ("The Three ages of man possibly includes a self-portrait of Titian.", "T", "Starec v ozadju spominja na Tizianove avtoportrete."),
        ("Certain objects imply that the couple are in love.", "T", "Dve piščali nakazujeta, da sta ljubimca."),
        ("Titian uses only bright colours in this picture.", "F", "Temne barve, skoraj mrak."),
        ("There is part of a skeleton somewhere in the painting.", "T", "Starec drži dve lobanji."),
        ("As a modern artist, the speaker avoids using classic techniques.", "F", "Slika tudi z oljem."),
        ("Modern artists are still influenced by Titian's work.", "T", "»most artists will be very inspired by that«."),
    ], None),
    LNOTE(SVECE, [
        ("What was the reason for the financial collapse of Wax Lyrical?", "Fierce competition.", "Konkurenca veleblagovnic in supermarketov."),
        ("Who is now the owner of Price's?", "An Italian firm.", "»selling up to an Italian firm«."),
        ("What does Wendy think about the dark candle?", "It was a mistake.", "Svetloba ne prodre skozi."),
        ("Where does Wendy buy her candles?", "At car-boot sales / village outlets.", "»I go to car-boot sales«."),
        ("Why do manufacturers gather in Birmingham every year?", "To display their goods to retailers.", "Sejem na NEC."),
        ("What has the simple candle become?", "A hit / a lifestyle.", "»the humble candle, is now such a hit«."),
        ("When were candles used in the past?", "In case of power cuts / at Christmas.", "Hranili so jih pod pomivalnim koritom."),
    ], None),
]

ESEJ_TEME = ["Becoming EU citizens means losing our national identity", "We all find time to do what we really want to do"]
ESEJ_KORAKI = [
    "## Načrt",
    ("Uvod: preoblikuj trditev in povej stališče.", "Razpravljalni esej z utemeljenim mnenjem."),
    ("1. naslov: jezik, kultura in navade v EU; kaj se izgubi in kaj ostane.", "Podpri s primeri iz Slovenije."),
    ("2. naslov: prednostne naloge, izgovori in upravljanje časa.", "Lastna izkušnja je dobrodošla."),
    ("Sklep: stališče z drugimi besedami.", ""),
]

OR = {
    1: [
        PEKING,
        MATCH("The ascent of one woman", None, {
            k: (f"Paragraph {k}", "") for k in "ABCDEFGH"
        }, [
            ("Goodall's observations shed light on chimpanzees' cruelty.", "G", "Organizirani krvavi lovi in kanibalizem."),
            ("The public's opinion of her work was different from that of academics.", "E", "Javnost navdušena, znanstveniki sovražni."),
            ("Goodall is engaged in protecting chimpanzees.", "H", "Ustanovila je dobrodelno organizacijo za varstvo."),
            ("Goodall had no ambitions to work in the field of science.", "B", "»I wasn't interested in being a scientist«."),
            ("In her academic work Goodall rejected some established ideas.", "F", "Šimpanzom je vrnila spol in pokazala človeške lastnosti; sprejet je tudi E."),
            ("Goodall found out that young chimps were not always safe within their own community.", "G", "Samici sta ubijali mladiče drugih."),
            ("Goodall's observations proved chimpanzees' ingenuity.", "C", "David Greybeard je izdelal orodje za lov na termite."),
            ("In her academic work Goodall referred to chimps by names.", "E", "Dajala jim je imena namesto številk."),
            ("In her late twenties Goodall was thinking of a new career.", "A", "Pri 26 letih nekdanja tajnica začne delo s šimpanzi."),
            ("Goodall's observations of David Greybeard brought her finance for her projects.", "D", "National Geographic je zaradi tega financiral raziskave."),
        ], [("Goodall worked for a well-known scientist.", "A")]),
        TEDDY,
        GF("How to be an ecotourist", None, [
            ("by", "primer: by"),
            ("to", "»an opportunity to develop«."),
            ("If / When", "Pogojni veznik: »If handled properly«."),
            ("them", "Zaimek za zavarovana območja."),
            ("as", "»regarded as«."),
            ("but", "»not … but rather …«."),
            ("which", "»the area in which they live«."),
            ("are", "»many companies are making an effort«."),
            ("for", "»for instance«."),
            ("been", "»Some have been able to prove …«."),
            ("than", "Primerjava: »a far better income than«."),
            ("of / in / from", "»the smaller specialists of the travel industry«."),
            ("since", "»since 1989«."),
            ("or / and", "Veznik."),
            ("from / of", "»free from rubbish«."),
            ("on", "»the impact on the environment«."),
        ], "gf"),
        HELEN,
        TELEFON,
    ],
    2: POLA2,
    3: [
        {**PIS("Letter", """Your class is running a student exchange programme with a class of British students. Write a letter on behalf of your class inviting students of the British school on holiday in the Slovenian Alps.
Write a letter of about 100–120 words in which you:""", [
            "present the programme you are offering, and",
            "explain the reasons for your choice of programme.",
        ], "100–120", [
            "## Zgradba pisma",
            ("Your address top right, date, the school's address on the left.", "Oblika pisma: oba naslova, datum, nagovor, pozdrav, ime in podpis."),
            ("We would like to invite you to spend a week with us in the Julian Alps in July.", "Povabilo."),
            ("We are planning to hike to Triglav Lakes, go rafting on the Soča and visit Bled.", "1. alineja: program."),
            ("We chose these activities because they show the beauty of our mountains and are great fun.", "2. alineja: razlogi. Le ena iztočnica pomeni največ 3 točke za vsebino."),
            ("Best wishes, D. Novak", ""),
        ], "Povabilo britanskim vrstnikom s programom in razlogi zanj; 100–120 besed.",
            glava="Prešernova 5\n1530 Srednja vas\nSlovenija\n\n28th August 2004\n\n6th Form\nDurham Comprehensive School\nMill Lane\nDurham 3DU 8NT\nGreat Britain\n\nDear friends,"), "tocke": 18},
        ESEJ(ESEJ_TEME, "220–250", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 220–250 besed."),
    ],
}

VR = {
    1: [
        PEKING,
        GAPS("Holy emperors! It's the birthplace of Europe", None, {
            "A": "He could be a general in the Soviet army.",
            "B": "The trouble is that he doesn't like cold weather, sauerkraut or beer.",
            "C": "It seems to fit perfectly with his idea of European unity.",
            "D": "Tests prove that the throne dates back to the age of Charlemagne himself.",
            "E": "We are reaching Germany.",
            "F": "We are going by Eurostar to Brussels, and then on to Aachen.",
            "G": "But my dad can't understand why we are being served a meal at 11 o'clock in the morning.",
            "H": "The only trouble is that he can't help talking about the war in a loud voice wherever we go.",
            "I": "In the next room, we find the 1,000-year-old gold cross of Lothair.",
            "J": "Like most Germans, she speaks perfect English.",
            "K": "Instead, we are going to Aachen, in Germany, by train, in the middle of the winter.",
        }, [
            ("B", "Oče ima rad sonce in vino; nato »I just have to hope for the best«."),
            ("F", "Kratka pot: Eurostar do Bruslja, nato v Aachen."),
            ("A", "Ruska krznena kapa in plašč: kot sovjetski general."),
            ("G", "»What do they think this is, lunch time?«"),
            ("E", "Med Liègeem in Aachnom prečkata mejo."),
            ("H", "»I don't know if we really needed to smash them so thoroughly«: govori o vojni."),
            ("I", "Zaklad: v naslednji sobi Lotarjev križ."),
            ("J", "Vodička govori odlično angleško, zato oče ni več jezen."),
            ("D", "Prestol: preverjeno iz časa Karla Velikega."),
        ], "K", "sentences", odvecnih=1),
        TEDDY,
        GF("Beauty is skin deep – and also fur free", None, [
            ("owners", "primer: owners"),
            ("protect / shield", "»to protect themselves from disease-carrying parasites«."),
            ("then", "»Since then«."),
            ("In", "»In short«."),
            ("but", "»not from shame … but to help«."),
            ("of / from", "»free of such infection«."),
            ("looking / searching", "»when looking for female partners«."),
            ("with", "Predlog."),
            ("fact / reality / essence", "»In fact«."),
            ("ours", "Svojilni zaimek: naše dlake so tanjše."),
            ("past", "»In the past«."),
            ("down / out / away", "»stepped down from the trees«."),
            ("and", "Priredje."),
            ("mean", "»it would also mean we would get … cold«."),
            ("words", "»In other words«."),
            ("that", "»it was not until … that we lost our hair«."),
            ("had", "Predpreteklik: »had been infesting«."),
            ("who / that", "»Those individuals who first lost their fur«."),
            ("each", "»each other's pelts«."),
            ("save", "»could save a lot of … time«."),
            ("on / for", "»expended on finding food«."),
            ("because / as / since / for", "Vzročni veznik."),
            ("their / the", "»maintain their partner's genotype«."),
            ("less", "»significantly less hairy than men«."),
            ("have / possess", "Glagol."),
            ("at", "»aimed at maintaining«."),
        ], "gf"),
        HELEN,
        TELEFON,
    ],
    2: POLA2,
    3: [
        ESEJ(ESEJ_TEME, "180–220", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 180–220 besed."),
        LIT("Discuss Eliza's attitude to Colonel Pickering.", "George Bernard Shaw: Pygmalion", "220–250", [
            "## Načrt eseja",
            ("Teza: Pickering je za Elizo gospod, ki ji vrača dostojanstvo; zato ga spoštuje in mu zaupa.", "Piši o Elizinem odnosu do Pickeringa, ne o drami ali Shawu na splošno."),
            ("1. dejanje: »Captain«, prodaja rože, prosi ga za zaščito pred Higginsom.", "Navajaj prizore, kjer se srečata."),
            ("2. dejanje: brani jo, plača ure, kliče jo Miss Doolittle; ona je prevzeta.", "Mnenja se lahko razlikujejo, a morajo izhajati iz besedila."),
            ("Kasneje: Pickering kot vzor vljudnosti v nasprotju s Higginsom; lastna presoja.", ""),
        ], "Esej o Elizinem odnosu do polkovnika Pickeringa, podprt s primeri; 220–250 besed."),
    ],
}
