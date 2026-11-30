# Angleščina, jesenski rok 2006 (M062-241-1-1/2/3 osnovna, M062-242-1-1/3 višja raven; pola 2 je skupna). Naloge RIC,
# rešitve po navodilih za ocenjevanje M062-241-1-4; razlage so naše. Izhodiščnih besedil in posnetkov ne objavljamo.
# Zgradba 2006: kot 2007, a naloga z glagoli ima 15 vrzeli; pri slušnih nalogah ni primera.
LETO, ROK = 2006, "jesenski"
DATUM = "petek, 25. avgust 2006"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m062-241-1-1/2007110614280441/?m=1194355685", 2: "https://www.ric.si/mma/m062-241-1-2/2007110614283522/?m=1194355715", 3: "https://www.ric.si/mma/m062-241-1-3/2007110614290256/?m=1194601044"},
    "VR": {1: "https://www.ric.si/mma/m062-242-1-1/2007110614300070/?m=1194355800", 2: "https://www.ric.si/mma/m062-241-1-2/2007110614283522/?m=1194355715", 3: "https://www.ric.si/mma/m062-242-1-3/2007110614303283/?m=1194355832"},
    "ocenjevanje": "https://www.ric.si/mma/m062-241-1-4/2007110614293317/?m=1194355773",
}
TOCKE = {("OR", 1): 65, ("OR", 2): 14, ("OR", 3): 38, ("VR", 1): 75, ("VR", 2): 14, ("VR", 3): 45}
CAS = {("OR", 1): "80 minut (40 + 40)", ("VR", 1): "80 minut (40 + 40)", ("OR", 3): "90 minut (30 + 60)", ("VR", 3): "90 minut (40 + 50)"}
DELI = {("OR", 3): {"A": "A) VODENI SPIS", "B": "B) DALJŠI PISNI SESTAVEK"},
        ("VR", 3): {"A": "A) DALJŠI PISNI SESTAVEK", "B": "B) KNJIŽEVNOST – PISNI SESTAVEK"}}

VIRI = {
    "It's not just about pandas": ("Adapted from an article in The Guardian, 17 April 2003, by Dominic Murphy",
        "Članek o kitajskem zoologu Wang Sungu in začetkih varstva narave na Kitajskem."),
    "Born to be wild": ("Adapted from an article in The Guardian, 22 September 2004, by Mark Tran",
        "Članek o vračanju divjega lososa v reko Carron na Škotskem. Odstavki so označeni s črkami A–H."),
    "One train, many lives": ("Adapted from an article in The Independent, 13 March 2004, by Lena Corner",
        "Potopis o vožnji s transmandžurijsko železnico iz Pekinga proti Moskvi. Povedi A–K so pod besedilom."),
    "Aires and graces": ("Adapted from an article in The Guardian on Saturday, 14 September 2002, by Will Hide",
        "Potopis o Buenos Airesu po gospodarskem zlomu Argentine."),
    "One of the last colonies of dugongs under threat from natural gas plant": ("Adapted from an article in The Independent, 1 August 2003, by Kathy Marks",
        "Članek o morskih kravah (dugongih) v pristanišču Darwin in novi plinarni."),
    "The call of the wild": ("Adapted from an article in The Independent, 7 February 2004, by Jeremy Atiyah",
        "Potopis o mestu Nome na Aljaski, blizu ruske meje."),
    "Highest ice-fields will not last 100 years, study finds": ("Adapted from an article in The Guardian, 24 September 2004, by Jonathan Watts",
        "Članek o taljenju ledenikov na Kitajskem in v Tibetu. Glagoli v oklepajih so ob vrzelih."),
    "Writing is on the wallpaper for noisy mobiles": ("Adapted from an article in The Observer, 25 July 2004, by David Smith",
        "Članek o tapetah, ki blokirajo signal mobilnih telefonov. Besede v oklepajih so ob vrzelih."),
}

PANDE = SA("It's not just about pandas", None, [
    ("What was offered to Wang as the proof of yeti's existence?", "Hair samples.", "Dlake so bile v resnici od zlate opice in serova."),
    ("What did Wang dislike about Shanghai?", "Its commercial obsessions / dishonesty in trading.", "»No one doing trade is honest«."),
    ("What prevented Wang's book on Chinese mammals?", "The cultural revolution.", "Leta 1966 se je začela kulturna revolucija."),
    ("Where did Wang work during the cultural revolution?", "On a farm.", "»all us intellectuals were sent to farms«."),
    ("What were endangered species in China often killed for?", "Food or medicine.", "»for food or medicine«."),
    ("Why did the number of insects increase during the Great Leap Forward?", "There were no birds (Mao's programme against birds).", "Ptice so preganjali, zato žuželk ni imel kdo jesti."),
    ("When did China first legally protect its endangered species?", "In the early 1980s (Cites treaty).", "Kitajska je pogodbo Cites ratificirala v zgodnjih osemdesetih."),
], ("What were the soldiers looking for in the mountains of Hubei?", "A yeti."))

BUENOS = TFNG("Aires and graces", [
    ("The traffic policemen in Buenos Aires have a bad reputation.", "T", "Ljudje se pritožujejo nad korupcijo prometne policije."),
    ("The author went for a walk with his friend after 7pm.", "NG", "O sprehodu s prijateljem besedilo ne govori."),
    ("Some people make their living by searching through waste.", "T", "Los Cartoneros brskajo po smeteh za odpadni material."),
    ("Many shoppers in Buenos Aires come from abroad.", "T", "Čilenci in Brazilci prihajajo po poceni nakupe."),
    ("The author felt uneasy because he visited expensive places.", "T", "»I feel guilty« v razkošnem baru, kjer plača malo."),
    ("Tourists are not welcome in Buenos Aires.", "F", "»people should be encouraged to come«."),
    ("The hotel was near the shopping area.", "T", "Od hotela gre peš mimo trgovinic na Avenidi Callao."),
    ("The prices in the author's hometown were twice as high as in Buenos Aires.", "NG", "Cen doma s cenami v Buenos Airesu ne primerja."),
    ("It is possible to publicly express discontent in Buenos Aires.", "T", "Matere izginulih se zbirajo vsak četrtek, delavci protestirajo."),
], ("Businessmen in Buenos Aires hurry straight to work in the morning.", "F"))

LED = GF("Highest ice-fields will not last 100 years, study finds", None, [
    ("are melting", "primer: are melting"),
    ("warned", "Preteklik: »yesterday«."),
    ("to prepare", "Namen: »measures were needed to prepare«."),
    ("was approved", "Trpnik, »last week«."),
    ("(has) looked", "»Until now«: sedanji dovršnik (sprejet je tudi preteklik)."),
    ("is", "»the impact is as bad, if not worse«."),
    ("(have) measured", "»In the past 24 years«: sedanji dovršnik."),
    ("estimated", "Trpni deležnik: ocenjene na 587 milijard m³."),
    ("are thought", "»are thought to have been a factor«."),
    ("including", "Predlog »including«."),
    ("continued", "Pogojnik v poročanem govoru: »If the climate continued …«."),
    ("would fill", "Poročani govor: »would fill reservoirs«."),
    ("predicted", "»he predicted«: preteklik."),
    ("threatening", "Deležnik na -ing: posledica."),
    ("was first scaled", "Trpnik v pretekliku, »in 1953«."),
    ("to improve", "Namen."),
], "vb")

TAPETE = GF("Writing is on the wallpaper for noisy mobiles", None, [
    ("inevitably", "primer: inevitably"),
    ("occasional", "Pridevnik pred »'shhhh!'«."),
    ("scientists", "Osebe, množina."),
    ("disappear", "»so they disappear from view«."),
    ("building(s)", "Samostalnik."),
    ("terrorism / terrorists", "»the fight against terrorism«."),
    ("security", "»a real security threat«."),
    ("totally", "Prislov pred »unaffected«."),
    ("protective", "»the protective screening«."),
    ("various", "Pridevnik: »in various radar applications«."),
    ("suspicious", "»suspicious packages«."),
], "wf")

JED = REC("Fussy eaters", "You are going to hear a programme about fussy eaters.", None)
PLATH = REC("Sylvia Plath", "You are going to hear Kate Moses talk about her book on Sylvia Plath.", None)
POLA2 = [
    TF(JED, [
        ("Specialists have been researching the problem for the last 15 years.", "F", "Ekipa v bolnišnici Great Ormond Street dela zadnjih 10 let."),
        ("The room for the kids is full of toys.", "T", "»packed with toys, a climbing frame, bikes, a dolls' house«."),
        ("Many children are fussy eaters because they have never played with food.", "T", "Mnogi niso šli skozi fazo igranja s hrano, zato jih vrnejo vanjo."),
        ("Lydia panics if she encounters solid food.", "T", "»she panics when she has something solid in her mouth«."),
        ("Only if her stomach rumbles, does Lydia reach for food.", "F", "Kruljenje želodca prezre; ne poveže ga z lakoto."),
        ("The society encourages children to be fussy eaters.", "T", "Libby krivi otroške menije in trženje."),
        ("Children only get stickers when they finish their meal.", "F", "Nalepke dobijo za skoraj vse, tudi za dotik hrane."),
    ], None),
    LNOTE(PLATH, [
        ("How did Kate feel about Plath when she was a student?", "She found her terrifying / wasn't interested.", "»I found her really terrifying«."),
        ("Which of Plath's poems impressed Kate later in her life?", "Poems about motherhood.", "Odkrila jih je, ko je bila noseča."),
        ("Which insect does a critic compare the author's presentation of Plath to?", "A butterfly.", "»pins the poet like a butterfly under glass«."),
        ("How does Kate feel about this criticism?", "She disagrees.", "»I completely disagree«."),
        ("What was used as the basis for Kate's book?", "Plath's poems / the Ariel manuscript.", "Pesmi iz rokopisa Ariel so osnova romana."),
        ("Who is Frieda?", "Plath's daughter.", "»Frieda, her daughter«."),
        ("Beside the book, which other work of art reveals Plath's life?", "A film.", "»there's a film being made«."),
    ], None),
]

ESEJ_TEME = ["People of different cultures will never understand each other", "Media create our way of thinking"]
ESEJ_KORAKI = [
    "## Načrt",
    ("Uvod: preoblikuj trditev in povej stališče.", "S trditvijo se lahko strinjaš ali ne, a mnenje utemelji."),
    ("1. naslov: različni svetovni nazori, vere, zahodna in druge civilizacije; kaj ovira in kaj omogoča razumevanje.", "Podpri s primeri."),
    ("2. naslov: javni mediji in njihov vpliv na javno mnenje.", "Samo naštevanje vrst medijev ali »časopisi vplivajo na bralce« ni dovolj."),
    ("Sklep: stališče z drugimi besedami.", ""),
]

OR = {
    1: [
        PANDE,
        MATCH("Born to be wild", None, {
            k: (f"Paragraph {k}", "") for k in "ABCDEFGH"
        }, [
            ("A decade ago the number of fish was at its lowest.", "F", "Leta 1999 so ujeli le pet lososov."),
            ("Natural enemies cause problems, but are unavoidable.", "H", "»we have to live with them«."),
            ("The revitalisation of salmon is done constantly.", "C", "Nove matične ribe dodajajo v rednih presledkih."),
            ("Different sort of fish are bred in different places.", "D", "Matične ribe postrvi so drugje."),
            ("One of the reasons for empty Scottish rivers are environmental changes.", "G", "Podnebne spremembe so verjetno največji vzrok."),
            ("Scientists' opinions about revitalising the river differ.", "B", "»Despite considerable scepticism among scientists«."),
            ("In an artificial environment fish are protected from other animals.", "D", "Mreža proti pticam, električna ograja za vidre."),
            ("Fish may bring the life back to the Highlands.", "B", "Reka bi lahko oživila skupnosti ob njej."),
            ("Trees are scarce along the river.", "E", "»dark green mountainsides with few trees«."),
        ], [("The more food they are given, the more often the salmon jump out of water.", "A")]),
        BUENOS,
        GF("One of the last colonies of dugongs under threat from natural gas plant", None, [
            ("of", "primer: of"),
            ("whose", "Svojilni oziralni zaimek: »whose numbers«."),
            ("a", "»a herbivorous mammal«."),
            ("for", "»noted for«."),
            ("by", "Trpnik: »generated by large gas tankers«."),
            ("of", "»a member of«."),
            ("which", "Oziralni zaimek za plinarno."),
            ("to", "Namen: »an agreement … to share«."),
            ("it", "Zaimek za plinarno."),
            ("have", "Sedanji dovršnik: »have fallen«."),
            ("are", "Trpnik: »are legally hunted«."),
            ("there", "»there will be an exodus«."),
            ("their", "»their habitat«."),
            ("would", "Poročani govor."),
            ("be / get", "»to be hit by small boats«."),
            ("another", "»from one place to another«."),
        ], "gf"),
        LED,
        TAPETE,
    ],
    2: POLA2,
    3: [
        {**PIS("Letter", """Your class keeps in contact with the charity organisation EDIRISA, a charity which is helping a village in Uganda to set up a local primary school. Write a letter to EDIRISA in which you:""", [
            "describe what you have already collected and how, and",
            "suggest the kind of voluntary help you could offer in the village.",
        ], "100–120", [
            "## Zgradba pisma",
            ("Your address top right, date, EDIRISA's address on the left.", "Oblika pisma: oba naslova, datum, nagovor, pozdrav, ime in podpis."),
            ("Our class has collected 200 exercise books, pencils and some money.", "1. alineja: kaj ste zbrali."),
            ("We organised a charity concert and a book sale at our school.", "1. alineja: kako ste zbrali."),
            ("Next summer some of us could come to help paint the classrooms and teach English.", "2. alineja: predlog prostovoljne pomoči v vasi."),
            ("Yours sincerely, Dominik(a) Novak", "Brez enega od treh delov največ 4 točke za vsebino, brez dveh največ 3."),
        ], "Pismo dobrodelni organizaciji: kaj ste zbrali, kako in kakšno pomoč ponujate; 100–120 besed.",
            glava="Prešernova 5\n1530 Srednja vas\nSlovenija\n\n25th August 2006\n\nPaula Williams\nEDIRISA\nP.O. Box 77\nUganda\n\nDear Ms Williams,"), "tocke": 18},
        ESEJ(ESEJ_TEME, "220–250", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 220–250 besed."),
    ],
}

VR = {
    1: [
        PANDE,
        GAPS("One train, many lives", None, {
            "A": "They all hold master keys, so can lock toilets or open compartments on a whim.",
            "B": "Still, I'm glad I'm not the people in the carriage next door.",
            "C": "For the first three days, we live on noodles and pickled eggs.",
            "D": "Occasionally, an enormous power station flits by, belching out smoke into the cloudless sky.",
            "E": "On board, it's straight down to business.",
            "F": "The proportions are impossible to imagine.",
            "G": "Few of them can speak English.",
            "H": "It's freezing outside, but on board it's T-shirt temperature.",
            "I": "There's a staff change-over, too.",
            "J": "It follows the Trans-Siberian railway from the Russian capital across the world's biggest country.",
            "K": "Asylum-on-wheels might be more apt.",
        }, [
            ("J", "Opis poti; nato »But instead of taking the southerly route«."),
            ("G", "Sopotniki so domačini; nato »But there's a couple of … who we could talk to«."),
            ("E", "Odhod vlaka; nato preverjanje vozovnic in posteljnina."),
            ("A", "Sprevodniki vsakega vagona; »Further up the train is the captain«."),
            ("C", "Natakar ne streže hrane, zato jedo rezance in jajca."),
            ("H", "Premog za peči; zunaj mraz, v vlaku toplo."),
            ("B", "Sosede v vagonu so morali izprazniti vse torbe."),
            ("I", "Menjava podvozij na meji in tudi osebja; v jedilnem vozu je nova natakarica."),
            ("D", "Sibirska pokrajina; nato naftne ploščadi."),
        ], "K", "sentences", odvecnih=1),
        BUENOS,
        GF("The call of the wild", None, [
            ("race", "primer: race"),
            ("there", "»Hardly anyone ever goes there«."),
            ("it / Nome", "»wants to see it«."),
            ("in", "»interested in«."),
            ("that", "»It feels as if …« / veznik."),
            ("one", "»On one side«."),
            ("a / her", "»with a shawl«."),
            ("has", "»he has …«."),
            ("to", "»we need to …«."),
            ("blowing", "»a wind blowing at minus 20°C«."),
            ("which", "Oziralni zaimek za hotel."),
            ("stars", "»stars are shining from a black sky«."),
            ("if / whether", "»asking if I can spare a dollar«."),
            ("from / off", "»three miles from Russia«."),
            ("get", "»get used to«."),
            ("turns", "»turns out to have been born«."),
            ("any", "»Didn't any of them …«."),
            ("home / Russia", "»I'm not far from home«."),
            ("time", "»at this time of year«."),
            ("and", "Priredje."),
            ("way", "»the other way round«."),
            ("alone", "Prislov."),
            ("not", "Zanikanje."),
            ("as", "»as a matter of routine«."),
            ("than", "»not more than a single day«."),
            ("take", "»it did not take long«."),
        ], "gf"),
        LED,
        TAPETE,
    ],
    2: POLA2,
    3: [
        ESEJ(ESEJ_TEME, "180–220", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 180–220 besed."),
        LIT("Compare Daisy's attitude to Tom and Gatsby.", "F. Scott Fitzgerald: The Great Gatsby", "220–250", [
            "## Načrt eseja",
            ("Teza: Daisy se obeh moških oklepa iz različnih razlogov, na koncu pa izbere varnost.", "Odnosa moraš primerjati; obnova zgodbe prinese največ 4 točke za vsebino."),
            ("Daisy in Tom: denar, družbeni položaj, navada; ve za njegove afere, a ostane.", "Lahko najprej opišeš en odnos, nato drugega in ju primerjaš."),
            ("Daisy in Gatsby: romantični spomin, očaranost nad njegovim bogastvom, a se ne odloči zanj.", "Lahko ju primerjaš ves čas in iščeš podobnosti in razlike."),
            ("Sklep: po nesreči se vrne k Tomu; lastna presoja.", ""),
        ], "Primerjalni esej o Daisyjinem odnosu do Toma in Gatsbyja, podprt s primeri; 220–250 besed."),
    ],
}
