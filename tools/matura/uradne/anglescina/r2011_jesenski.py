# Angleščina, jesenski rok 2011 (M112-241-1-1/2/3 osnovna, M112-242-1-1/3 višja raven; pola 2 je skupna). Naloge RIC,
# rešitve po navodilih za ocenjevanje M112-241-1-4; razlage so naše. Izhodiščnih besedil in posnetkov ne objavljamo.
# Starejša zgradba izpita: pola 1 traja 80 minut in ima v delu B tri naloge, pola 3 OR ima vodeni spis (pismo, 17 točk).
LETO, ROK = 2011, "jesenski"
DATUM = "sobota, 27. avgust 2011"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m112-241-1-1/2012101112384886/?m=1349951928", 2: "https://www.ric.si/mma/m112-241-1-2/2012101112384946/?m=1349951929", 3: "https://www.ric.si/mma/m112-241-1-3/2012101112385075/?m=1349951930"},
    "VR": {1: "https://www.ric.si/mma/m112-242-1-1/2012101112385653/?m=1349951936", 2: "https://www.ric.si/mma/m112-241-1-2/2012101112384946/?m=1349951929", 3: "https://www.ric.si/mma/m112-242-1-3/2012101112385723/?m=1349951937"},
    "ocenjevanje": "https://www.ric.si/mma/m112-241-1-4/2012101112385104/?m=1349951931",
}
TOCKE = {("OR", 1): 57, ("OR", 2): 14, ("OR", 3): 37, ("VR", 1): 67, ("VR", 2): 14, ("VR", 3): 45}
CAS = {("OR", 1): "80 minut (40 + 40)", ("VR", 1): "80 minut (40 + 40)", ("OR", 3): "90 minut (30 + 60)", ("VR", 3): "90 minut (40 + 50)"}
DELI = {("OR", 3): {"A": "A) VODENI SPIS", "B": "B) DALJŠI PISNI SESTAVEK"},
        ("VR", 3): {"A": "A) DALJŠI PISNI SESTAVEK", "B": "B) KNJIŽEVNOST – PISNI SESTAVEK"}}

VIRI = {
    "On the tail of a tiger in Tasmania": ("Adapted from an article in The Independent, 9 January 2010, by James Stewart",
        "Avtor išče tasmanskega tigra, ki naj bi bil izumrl."),
    "Golden age of Indian writing: How a new generation of writers is making waves in South Asia": ("Adapted from an article in The Independent, 17 July 2009, by Andrew Buncombe",
        "Članek o razcvetu indijske književnosti. Deli povedi A–L so pod besedilom."),
    "Is veganism safe for kids?": ("Adapted from an article in The Guardian, 20 April 2010, by Joanna Moorehead",
        "Članek o tem, ali je veganska prehrana primerna za otroke."),
    "Trade in rhino horn fuels massive poaching surge in South Africa": ("Adapted from an article in The Guardian, 7 October 2009, by David Smith",
        "Članek o krivolovu nosorogov v Južni Afriki. Glagoli v oklepajih so ob vrzelih."),
    "Tutankhamun: now we know who the mummy's mummy was": ("Adapted from an article in The Independent, 17 February 2010, by Chris Green",
        "Članek o raziskavi DNK Tutankamonove družine. Besede v oklepajih so ob vrzelih."),
    "Sir Paul Nurse: Geneticist inherits a mystery": ("Adapted from an article in The Telegraph, 19 April 2010, by Roger Highfield",
        "Članek o genetiku, ki je pri 57 letih izvedel, da je njegova »sestra« v resnici mati. Povedi A–L so pod besedilom."),
    "Great-Auntie Ruth's family secrets": ("Adapted from an article in The Guardian, 27 December 2008, by Rebecca Hardy",
        "Avtorica opisuje, kako je mati posnela družinske zgodbe."),
}

TIGER = SA("On the tail of a tiger in Tasmania", None, [
    ("What surprised the author?", "The official's story.", "Presenetila ga je uradnikova zgodba o tigru."),
    ("Why was the story about the creature hard to believe?", "It is not supposed to exist.", "Tasmanski tiger naj bi bil izumrl."),
    ("What are the people working in the woods like?", "Practical (and sincere).", "Gozdni delavci so praktični in zaupanja vredni ljudje."),
    ("How does the Tasmanian tiger resemble other tigers?", "In its stripes.", "Podoben je po progah oziroma videzu."),
    ("What do the locals think about the tiger's extinction?", "They don't believe it.", "Domačini ne verjamejo, da je izumrl. »They still exist« ni sprejeto."),
    ("Why did “Benjamin\" eventually become a museum exhibit?", "He was the last of the species.", "Zadnji tasmanski tiger. Samo »he died« ni dovolj."),
    ("Which official act increased the interest in the tiger?", "The declaration of extinction.", "Ko so vrsto razglasili za izumrlo, je zanimanje naraslo."),
    ("How does Terry determine the credibility of the tiger's sightings?", "By asking witnesses.", "Očividce sprašuje. »By listening« ni dovolj."),
    ("Which tiger's feature do many tiger-hunters report of?", "Its smell.", "Mnogi omenjajo smrad."),
    ("What was Terry reluctant to reveal?", "The possible tiger location.", "Kraja ni hotel izdati."),
], ("Which name do local people use for the Tasmanian tiger?", "Tassie."))

RINO = GF("Trade in rhino horn fuels massive poaching surge in South Africa", None, [
    ("is stretching", "primer: is stretching"),
    ("is witnessing / has witnessed / has been witnessing / witnesses", "Sedanje dogajanje ali stanje do zdaj."),
    ("have been killed", "Trpnik, sedanji dovršnik: »so far this year«."),
    ("suffering / having suffered", "Deležniški stavek za vejico."),
    ("have lost", "Sedanji dovršnik."),
    ("are being used", "Trpnik v trajnem sedanjiku."),
    ("had risen", "Predpreteklik v odvisnem govoru (»said«)."),
    ("have already surpassed", "Sedanji dovršnik z »already«."),
    ("going", "»more money going into poaching«: deležnik."),
    ("is facing / faces / has been facing", "Sedanje stanje."),
    ("was caught", "Trpnik v pretekliku: »Last year«."),
    ("given", "Trpni deležnik: bodala, ki jih podarijo dečkom."),
    ("to earn / to be earning / to have earned", "Nedoločnik po »are believed«."),
], "vb")

TUTANKAMON = GF("Tutankhamun: now we know who the mummy's mummy was", None, [
    ("scientists", "primer: scientists"),
    ("identify", "Glagol po »appear to«."),
    ("powerful", "»one of the most powerful royal houses«."),
    ("safely", "Prislov pred »proved«."),
    ("leading", "»the world’s leading Egyptologists«."),
    ("combination", "»The combination of these two conditions«."),
    ("fatal", "»proved fatal«."),
    ("infection / infections", "»the malarial infection«."),
    ("discovery", "»the discovery of canes«."),
    ("priceless", "»priceless treasures«: neprecenljiv."),
    ("poisoning", "»blood poisoning«: zastrupitev krvi."),
], "wf")

SIMPSON = REC("Interview with John Simpson, a BBC reporter", "You will hear an interview with John Simpson, a BBC reporter, discussing his latest book.", None)
FOURNIER = REC("An interview with Dr Arthur Fournier", "You will hear an interview with Dr Arthur Fournier about saving a Haitian earthquake victim baby girl Jenny.", None)
POLA2 = [
    TF(SIMPSON, [
        ("John's latest book is a historical account of news reporting.", "T", "Knjiga opisuje razvoj poročanja od burske vojne do danes."),
        ("At its beginning, the quality of the BBC news was topmost.", "F", "»it wasn’t that fantastically great … always behind ITN«."),
        ("The BBC news started with a complex network of foreign correspondents.", "F", "Imeli so le tri tuje dopisnike."),
        ("John's views on the present BBC status are mixed.", "T", "Dobro za Britanijo, a njemu je to strašljivo."),
        ("Working for the BBC puts additional stress on the reporter.", "T", "300 milijonov poslušalcev: »something to make you worried«."),
        ("A reporter needs to take into consideration the audience's opinion.", "F", "Ne sme misliti na to, kaj si mislijo poslušalci; poroča, kar ve, da je res."),
        ("The reporter-listener relation is considered as personal.", "T", "»an intimate relationship … think of one person«."),
    ], ("John Simpson has written several books so far.", "T")),
    LNOTE(FOURNIER, [
        ("Why was it impossible to fly Jenny to the USA?", "Because of the ban.", "Ni bila ameriška državljanka; vlada je prepovedala prevoz žrtev."),
        ("Where did Dr Fournier's medical team work in Haiti?", "In tents.", "V dveh šotorih v kompleksu ZN. »UN camp« ni sprejeto."),
        ("How were the medical supplies transported to the hospital?", "Flown in on shuttle jets.", "Zdravila in prostovoljce so pripeljala letala iz ZDA."),
        ("What was the cause of Jenny's difficulties with breathing?", "Broken ribs.", "Zlomljena rebra: prsni koš se je ob vdihu sesedel."),
        ("Why was Dr Fournier responsible for taking decisions?", "He was the senior physician.", "»I was the most senior physician on site«."),
        ("Who were the pilots allowed to take on board?", "US citizens only.", "»only US citizens were allowed to be evacuated«."),
        ("What did they have to go through on the way to the airport?", "Military checkpoints.", "Šel je skozi dve kontrolni točki."),
    ], ("When was Jenny transported to hospital?", "5 days after the quake")),
]

ESEJ_TEME = ["The silent are often guilty", "Hard work brings rewards"]
ESEJ_KORAKI = [
    "## Načrt",
    ("Uvod: preoblikuj trditev in povej stališče.", "How far do you agree."),
    ("1. naslov: poveži molk in krivdo (priče nasilja, ki molčijo) proti molku iz previdnosti.", "Samo o molčečnosti kot lastnosti je narobe."),
    ("2. naslov: poveži delo in nagrado (uspeh, zadovoljstvo) proti krivicam, ko trud ni poplačan.", "Piši o obeh delih naslova."),
    ("Sklep: stališče z drugimi besedami.", ""),
]

OR = {
    1: [
        TIGER,
        GAPS("Golden age of Indian writing: How a new generation of writers is making waves in South Asia", None, {
            "A": "and don't try to cater to foreign tastes",
            "B": "that there is a new trend",
            "C": "which will be completed by 2011",
            "D": "and knows no boundaries",
            "E": "which it eventually didn't win",
            "F": "and find out what has happened to them",
            "G": "would have to aim for international success",
            "H": "that India first experienced a decade ago",
            "I": "and they really sell well",
            "J": "that would not have been imaginable a few years ago",
            "K": "and tradition clashes with modernity all the time",
            "L": "rather than the books you read because you feel you should",
        }, [
            ("B", "»it appears that there is a new trend … pulp fiction one year, chick-lit …«."),
            ("H", "Razcvet ustreza navdušenju, ki ga je Indija doživela pred desetletjem."),
            ("J", "Raznolikost, ki si je pred leti ne bi mogli predstavljati."),
            ("G", "Prej so morali indijski pisatelji ciljati na mednarodni uspeh; »That … is no longer the case«."),
            ("A", "Novi pisatelji pišejo za domače bralce in se ne prilagajajo tujcem."),
            ("D", "Dobra zgodba ne pozna meja."),
            ("K", "21. stoletje sobiva z 19.: tradicija in sodobnost se nenehno spopadata."),
            ("E", "Nominiran za Bookerja, ki ga na koncu ni dobil."),
            ("C", "Nadaljevanje, ki bo končano do leta 2011."),
            ("F", "Vrniti se k likom in izvedeti, kaj se jim je zgodilo."),
        ], "L", odvecnih=1),
        GF("Is veganism safe for kids?", None, [
            ("your", "primer: your child's health"),
            ("why", "»which is why they tried to …«."),
            ("in", "»succeeded in having their son removed«."),
            ("the / his / their / this", "»asthma runs in the family«."),
            ("how", "»questions about how difficult it is«."),
            ("not", "»tries not to be judgmental«."),
            ("as", "»raise their child as a vegan«."),
            ("in", "»deficient in vitamin D«."),
            ("and", "»and so they need supplements«."),
            ("that / when / if", "»Another big issue is that …«."),
            ("all / just / exactly", "»easy to get all the right amino acids«."),
            ("if / when", "Pogoj."),
            ("there", "»there has to be a good balance«."),
            ("without / before", "»without being adequately informed«."),
            ("for", "»referred … for advice«."),
            ("because / since / as / for", "Vzrok."),
        ], "gf"),
        RINO,
        TUTANKAMON,
    ],
    2: POLA2,
    3: [
        {**PIS("Letter", """Keeping Fit International needs instructors for international sports camps for the elderly.
• Sport qualifications and experience with elderly required
• Ability to speak a foreign language desirable
If interested, contact: Keeping Fit International, 15 Staghorn Avenue, Gold Coast QLD 4217, UK.

Write a letter of about 100–120 words in which you:""", [
            "explain why you are interested in taking part and",
            "what your experience and qualifications are.",
        ], "100–120", [
            "## Zgradba pisma",
            ("Your address top right, date, recipient's address on the left.", "Oblika pisma (2 točki): oba naslova, datum, nagovor, pozdrav, ime in podpis."),
            ("I am writing to apply for the position of instructor at your sports camps for the elderly.", "Namen."),
            ("I have always enjoyed working with older people and would like to improve my English.", "1. alineja: zakaj te zanima."),
            ("I hold a fitness instructor certificate and have helped at a local retirement home for two years. I also speak German.", "2. alineja: izkušnje in kvalifikacije."),
            ("I look forward to hearing from you. Yours faithfully, Dominik(a) Novak", "Formalni zaključek s podpisom."),
        ], "Formalno pismo z obema naslovoma, datumom, obema alinejama in ustreznim zaključkom; 100–120 besed.",
            glava="Prešernova 5\n1530 Srednja vas\nSlovenia\n\n27th August 2011\n\nKeeping Fit International\n15 Staghorn Avenue\nGold Coast QLD 4217\nUK\n\nDear Sir or Madam,"), "tocke": 17},
        ESEJ(ESEJ_TEME, "220–250", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov, ki poveže oba dela naslova; 220–250 besed."),
    ],
}

VR = {
    1: [
        TIGER,
        GAPS("Sir Paul Nurse: Geneticist inherits a mystery", None, {
            "A": "No father.",
            "B": "He, on the other hand, moved on to university, won a scholarship, did a doctorate.",
            "C": "He rang the great-aunt's daughter.",
            "D": "In fact, it was quite nice to acquire new half-siblings at a late stage in life.",
            "E": "Those tests drew a blank.",
            "F": "Perhaps he was descended from a French or Russian aristocrat?",
            "G": "She never told her husband about Paul.",
            "H": "The problem was that Sir Paul's birth certificate did not carry the names of his parents.",
            "I": "My grandparents brought me up to protect their daughter.",
            "J": "Then his secretary handed him the document.",
            "K": "Nevertheless, her husband never called me.",
            "L": "When he applied for a Green Card, Sir Paul Nurse had no reason to suspect that he would be deemed an undesirable.",
        }, [
            ("H", "Težava: v rojstnem listu ni bilo imen staršev."),
            ("J", "»Don’t be ridiculous« → potem mu je tajnica izročila dokument."),
            ("A", "Prostor za očeta je bil le pomišljaj: »No father.«"),
            ("B", "Bratje in sestre so šolo končali pri 15, on pa je šel na univerzo."),
            ("F", "Domneva o skrivnostnem poreklu, ki jo je zabavala."),
            ("C", "Poklical je hčer pratete, ki mu je povedala zgodbo."),
            ("I", "Stari starši so ga vzgojili, da bi zaščitili hčer."),
            ("D", "Novi polbratje in polsestre v poznih letih."),
            ("E", "Testi DNK z znanim glasbenikom niso dali rezultata."),
            ("G", "Mati možu nikoli ni povedala o Paulu."),
        ], "L", "sentences", odvecnih=1),
        GF("Great-Auntie Ruth's family secrets", None, [
            ("of", "primer: the bright idea of"),
            ("before", "»months before his grandfather died«."),
            ("children / kids / girls", "»Ever since we have been small children«."),
            ("such", "»become such a part of my mental landscape that …«."),
            ("as", "»my mother as a small child«."),
            ("way", "»on their way home«."),
            ("another", "»one thing knowing them, another thing retelling them«."),
            ("whose", "»family members whose lives span …«."),
            ("stories / roots", "»my mother’s stories go back to 1745«."),
            ("not", "»hard not to feel moved«."),
            ("bomb / grenade / shell", "»an unexploded bomb«."),
            ("his / a", "»from his poor mining background«."),
            ("how / when", "»the story of how my great-grandfather rediscovered …«."),
            ("so", "»so moved he stood up«."),
            ("time", "»spending too much time down the pub«."),
            ("who", "»a sense of who we are«."),
            ("higher", "»Literacy levels are much higher«."),
            ("past / ancestors / history / roots / family / heritage / …", "»tracing our past«."),
            ("whereas / while / but / and", "Nasprotje: včasih so pisali pisma."),
            ("in", "»the decline in marriage«."),
            ("generations / families", "»future generations«."),
            ("order / trying", "»In order to reverse this«."),
            ("to / with / about", "»talking to our oldest family members«."),
            ("either / mainly / mostly / preferably / even / especially / …", "»either through video or writing«."),
            ("where", "»the places where our ancestors lived«."),
            ("took / made / had", "»the journeys they took to work«."),
        ], "gf"),
        RINO,
        TUTANKAMON,
    ],
    2: POLA2,
    3: [
        ESEJ(ESEJ_TEME, "180–220", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov, ki poveže oba dela naslova; 180–220 besed."),
        LIT("Discuss Holden's quest for companionship.", "J. D. Salinger: The Catcher in the Rye", "220–250", [
            "## Načrt eseja",
            ("Teza: Holden je osamljen in ves čas išče bližino, a jo sam tudi odriva.", "Teza, brez obnove."),
            ("Ackley in Stradlater, klici Jane, pogovor s taksistom o racah.", "Prizori + razlaga."),
            ("Sally, Carl Luce, gospod Antolini: vsak poskus se konča z razočaranjem.", "Prizori + razlaga."),
            ("Phoebe: edina, ki ga zares sprejme; sklep o pripadnosti.", "Brez splošnega pisanja o Salingerju."),
        ], "Esej o Holdnovem iskanju družbe in sprejetosti s tezo, prizori in razlago; 220–250 besed, brez obnove."),
    ],
}
