# Angleščina, spomladanski rok 2004 (M041-241-1-1/2/3 osnovna, M041-242-1-1/3 višja raven; pola 2 je skupna). Naloge RIC,
# rešitve po navodilih za ocenjevanje M041-241-1-4; razlage so naše. Izhodiščnih besedil in posnetkov ne objavljamo.
# Zgradba 2004: povezovanje in TRUE/FALSE/NOT GIVEN imata po 10 postavk, pri slušnih nalogah ni primera.
LETO, ROK = 2004, "spomladanski"
DATUM = "sobota, 29. maj 2004"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m041-241-1-1/2011013113375280/?m=1296477472", 2: "https://www.ric.si/mma/m041-241-1-2/2011013113384012/?m=1296477520", 3: "https://www.ric.si/mma/m041-241-1-3/2011013113390240/?m=1296477542"},
    "VR": {1: "https://www.ric.si/mma/m041-242-1-1/2011020209450583/?m=1296636305", 2: "https://www.ric.si/mma/m041-241-1-2/2011013113384012/?m=1296477520", 3: "https://www.ric.si/mma/m041-242-1-3/2011020209453910/?m=1296636339"},
    "ocenjevanje": "https://www.ric.si/mma/m041-241-1-4/2011013113393988/?m=1296477580",
}
TOCKE = {("OR", 1): 67, ("OR", 2): 14, ("OR", 3): 38, ("VR", 1): 76, ("VR", 2): 14, ("VR", 3): 45}
CAS = {("OR", 1): "80 minut (40 + 40)", ("VR", 1): "80 minut (40 + 40)", ("OR", 3): "90 minut (30 + 60)", ("VR", 3): "90 minut (40 + 50)"}
DELI = {("OR", 3): {"A": "A) VODENI SPIS", "B": "B) DALJŠI PISNI SESTAVEK"},
        ("VR", 3): {"A": "A) DALJŠI PISNI SESTAVEK", "B": "B) KNJIŽEVNOST – PISNI SESTAVEK"}}

VIRI = {
    "Riders on the storm": ("Adapted from an article in The Guardian, 14 September 2000, by Sanjida O'Connell",
        "Članek o raziskovanju nastanka orkanov nad Afriko."),
    "Doomed civilisations": ("Adapted from an article in The Guardian, 24 May 2001, by Sanjida O'Connell",
        "Članek o propadu starih civilizacij, posebej majevske. Odstavki so označeni s črkami A–H."),
    "The spa attraction": ("Adapted from an article in The Guardian, 14 July 2001, by Bob Maddams",
        "Avtor opisuje wellness storitve v Portorožu. Povedi A–K so pod besedilom."),
    "Comic relief": ("Adapted from an article in The Observer, 1 April 2001, by Andrew Smith",
        "Članek o japonskih stripih manga."),
    "Life on Mars hopes after ice find": ("Adapted from an article in The Observer, 3 March 2002, by Robin McKie",
        "Članek o odkritju ledu na Marsu s sondo Mars Odyssey."),
    "Visiting the great uncle Baba": ("Adapted from the article in The Observer, 15 September 2002, by Sophie Radice",
        "Avtorica opisuje družinsko potovanje na karibski otok Dominika."),
    "A fine balance": ("Adapted from an article in The Observer, 3 March 2002, by Juliet Shedden",
        "Članek o zaposleni, ki dela s skrajšanim delovnim časom. Glagoli v oklepajih so ob vrzelih."),
    "Black arts flourishing among the black-eyed beans": ("Adapted from an article in The Observer, 3 March 2002, by Neasa MacErlean",
        "Članek o prodajnih trikih britanskih supermarketov. Besede v oklepajih so ob vrzelih."),
}

ORKANI = SA("Riders on the storm", None, [
    ("Why is weather forecasting for Africa unreliable?", "There is no decent forecasting system / few data.", "»so few data going in to the models«."),
    ("Who co-operated with Dr Thorncroft and Dr Parker?", "An RAF crew and Met Office scientists.", "Skupaj so zbirali podatke iz letala."),
    ("Why is the jet changeable?", "Difference in temperature.", "Nad Saharo 40 °C, ob obali 26 °C."),
    ("Who does Thorncroft compare the cyclone with?", "Ice skaters.", "Drsalci, ki pritegnejo roke, se vrtijo hitreje."),
    ("What is crucial for a cyclone to grow into a hurricane?", "Sea temperature (and vertical shear).", "Sprejeti so tudi hitrost in energija ter strižni veter."),
    ("Where does the cyclone weaken?", "When it hits land.", "»it loses energy when it hits the land«."),
    ("What makes regular weather observation across countries impossible?", "Lack of money and co-operation.", "Samo »money« ali samo »co-operation« ni sprejeto."),
], ("Where is the birthplace of hurricanes?", "Africa."))

MANGA = TFNG("Comic relief", [
    ("Manga authors show how the Japanese really think.", "T", "»If you want to know what's really going on in the minds of Japanese people, this is the place to look«."),
    ("Businessmen criticise the financial mangas.", "NG", "Poslovneži jih berejo; o kritikah ni govora."),
    ("The weekly Young sells more copies than Shonen Jump.", "NG", "Naklada je navedena le za Shonen Jump."),
    ("UK teen magazines are more censored than Japanese.", "T", "Takšne vsebine v britanskih revijah ne bi bile sprejemljive."),
    ("There are three manga superstores in Tokyo.", "NG", "Comic Station Shibuya ima tri nadstropja; o številu trgovin ni govora."),
    ("Mangas help Japanese readers to cope with everyday life.", "T", "»it makes their daily life a bit more tolerable«."),
    ("Tezuka's manga characters have western body features.", "T", "Junaki so belci z velikimi očmi in dolgimi nogami."),
    ("The 70s favoured mangas inspired by Japanese culture.", "T", "Zahtevali so manj ameriških tradicij."),
    ("Modern manga conventions have remained the same.", "F", "V ženskem segmentu se pravila redno kršijo."),
    ("Male manga artists are gaining ground against female.", "F", "Ženske so v mangi enakovredne moškim."),
], ("Manga can be compared to western comics.", "F"))

RAVNOTEZJE = GF("A fine balance", None, [
    ("was invited", "primer: was invited"),
    ("hadn't been offered", "Tretji pogojnik v trpniku."),
    ("wasn't planning / didn't plan / hadn't planned", "Preteklik ali predpreteklik."),
    ("was called", "Trpnik v pretekliku."),
    ("has noticed", "Sedanji dovršnik."),
    ("came", "Preteklik."),
    ("sharing", "Deležnik na -ing."),
    ("don't come", "Prvi pogojnik."),
    ("have adapted / adapt", "Sedanji dovršnik ali sedanjik."),
    ("to leave", "»need to leave«."),
    ("uses", "Navada: sedanjik."),
    ("is going on / goes on", "Sedanjik."),
    ("motivating", "Po predlogu »at« pride -ing."),
    ("am encouraged / have been encouraged", "Trpnik."),
    ("(has) found", "Dovršnik ali preteklik."),
    ("is", "Časovni odvisnik: sedanjik namesto prihodnjika."),
], "vb")

SUPERMARKETI = GF("Black arts flourishing among the black-eyed beans", None, [
    ("impulsive", "primer: impulsive"),
    ("unprofitable", "Nikalna predpona un-."),
    ("official", "»official statistics«."),
    ("typically", "Prislov pred glagolom."),
    ("retailer(s)", "Oseba ali podjetje: trgovec."),
    ("announcements", "Samostalnik, množina."),
    ("significant", "Pridevnik."),
    ("(non-)alcoholic / alcohol-free", "»alcoholic drinks«."),
    ("possibilities", "Samostalnik, množina."),
    ("complaints", "»few complaints«."),
    ("choice", "»quality and choice«."),
], "wf")

ZDRAVILA = REC("Drug overuse", "You are going to hear a recording about drug overuse.", None)
DREVESA = REC("Super trees", "You are going to hear a recording about super trees.", None)
POLA2 = [
    TF(ZDRAVILA, [
        ("One in ten patients is prescribed the questionable medicine.", "F", "Eden od petih."),
        ("The research was carried out in nursing homes.", "F", "Raziskavo so izvedli na King's College v Londonu."),
        ("The prescribed drug has fewer positive than negative effects.", "T", "Stranski učinki in le omejene koristi."),
        ("The evidence of the drug overuse is still unknown.", "F", "»we have found definite evidence of overuse«."),
        ("The staff shortage results in drug overuse on patients.", "T", "Z zdravili lahko paciente obvladajo z manj osebja."),
        ("Insanity is one of the main side effects.", "F", "Padci krvnega tlaka, suha usta, zmedenost."),
        ("Such use of drugs is widely accepted for difficult patients.", "F", "»wholly unacceptable«."),
    ], None),
    LNOTE(DREVESA, [
        ("What was the Forestry Commission interested in?", "Importing super trees.", "Po članku iz leta 1981."),
        ("What plant are the super trees related to?", "The garden pea.", "»the big brother of the garden pea«."),
        ("Why were super trees popular 20 years ago?", "For wood production.", "Takrat je šlo predvsem za les."),
        ("What did the tree-monoculture cause in the country?", "A change in the landscape / hostile reaction.", "Javnost je bila ogorčena."),
        ("When did people become worried about the importing of exotic species?", "In the 1980s.", "Sprejeto je tudi »20 years ago«."),
        ("What enables trees to grow quickly?", "Moist and warm conditions.", "»moist and warm conditions«."),
        ("What could woody biomass be used for?", "Fuel.", "Nadomestek bencina, energija."),
    ], None),
]

ESEJ_TEME = ["Money is the root of all evil", "No one can give you better advice than yourself"]
ESEJ_KORAKI = [
    "## Načrt",
    ("Uvod: preoblikuj trditev in povej stališče.", "Razpravljalni esej z utemeljenim mnenjem."),
    ("1. naslov: pohlep, kriminal, korupcija, a tudi dobre strani denarja.", "Podpri s primeri."),
    ("2. naslov: lastna presoja proti nasvetom staršev, prijateljev in strokovnjakov.", "Lastna izkušnja je dobrodošla."),
    ("Sklep: stališče z drugimi besedami.", ""),
]

OR = {
    1: [
        ORKANI,
        MATCH("Doomed civilisations", None, {
            k: (f"Paragraph {k}", "") for k in "ABCDEFGH"
        }, [
            ("A regular supply of water was crucial for the Mayan crop planting system.", "F", "»Stable water levels were essential to this system«."),
            ("The ruins left by past societies have always been considered as signs of progress.", "D", "Spomeniki so spodbudili predstavo o napredku."),
            ("The Mayan civilisation collapsed because they cut down too many trees.", "H", "Krčenje gozdov in erozija."),
            ("Even in the past, man was causing a lot of damage to the environment.", "D", "Civilizacije kot »pathologies, damaging to the natural world«."),
            ("Some Mayan cities were exposed to hunger because of their location.", "F", "Nižinska mesta so bila odvisna od polj v močvirjih."),
            ("European invaders contributed to the collapse of one culture in South America.", "E", "Španski konkvistadorji in Inki."),
            ("Some people might associate the disappearance of early civilisations with divine punishment.", "B", "»a judgment from God«."),
            ("A recent American theory says the collapse of the Mayan society was due to lack of water.", "C", "Ameriški znanstveniki: ciklične suše."),
            ("The Mayan cities were found hidden in the jungle.", "A", "Spomenike je prekrila džungla."),
            ("The obvious explanation of the fall of a civilisation is not necessarily correct.", "G", "»human societies aren't like that«."),
        ], [("The ancient states were forced to occupy more and more lands.", "E")]),
        MANGA,
        GF("Life on Mars hopes after ice find", None, [
            ("who", "primer: who"),
            ("have", "Sedanji dovršnik."),
            ("it / some", "Zaimek za življenje."),
            ("at", "»looking at surface frost«."),
            ("Without", "»Without it, biology is impossible«."),
            ("which", "Oziralni zaimek za misijo."),
            ("their / the", "»during their final approaches«."),
            ("to", "»designed to conduct«."),
            ("since", "»since then«."),
            ("on / to", "»turned on their instruments«."),
            ("a / any", "Člen."),
            ("us / me / everyone / everybody", "»It blew us away«."),
            ("by / with", "Trpnik: »bombarded by cosmic rays«."),
            ("as", "»acts as a signature«."),
            ("of", "»a clear signature of ice«."),
            ("there", "»that there are significant amounts«."),
        ], "gf"),
        RAVNOTEZJE,
        SUPERMARKETI,
    ],
    2: POLA2,
    3: [
        {**PIS("Letter", """You have taken part in an international youth camp on human rights, organised by SOCRATES in Poland. There were participants from almost all European countries. Each participant was asked to write a report, so write a letter of about 100–120 words to the organiser in which you:""", [
            "describe those activities you liked or disliked;",
            "suggest two changes for the next camp.",
        ], "100–120", [
            "## Zgradba pisma",
            ("Your address top right, date, the organiser's address on the left.", "Oblika pisma: oba naslova, datum, nagovor, pozdrav, ime in podpis."),
            ("I really enjoyed the workshops and the evening debates with participants from other countries.", "1. alineja: kaj ti je bilo všeč."),
            ("However, the lectures were too long and there was little free time.", "1. alineja: kaj ti ni bilo všeč."),
            ("Next time you could shorten the lectures and organise a trip to Kraków.", "2. alineja: dve spremembi. Brez ene iztočnice največ 3 točke."),
            ("Yours sincerely, D. Novak", ""),
        ], "Poročilo organizatorici tabora o dejavnostih in dveh predlogih za spremembe; 100–120 besed.",
            glava="Prešernova 5\n1530 Srednja vas\nSlovenija\n\n29th May 2004\n\nMalgorzata Gobucka\nAgency for EU Programmes\nKopernikova 3\nWarsaw\nPoland\n\nDear Ms Gobucka,"), "tocke": 18},
        ESEJ(ESEJ_TEME, "220–250", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 220–250 besed."),
    ],
}

VR = {
    1: [
        ORKANI,
        GAPS("The spa attraction", None, {
            "A": "It took almost as long to wash the \"fango\" off in the shower.",
            "B": "Then the hi-tech stuff began.",
            "C": "While I was being caressed by the warm water, she also applied oils.",
            "D": "There are casinos everywhere.",
            "E": "All the casinos were very relaxed in terms of atmosphere, and I saw lots of T-shirts and not a single tuxedo.",
            "F": "What I was not prepared for was how relaxing I found the experience.",
            "G": "Like most 21st-century visitors, I had not come for the cure.",
            "H": "She poured out half of the contents of the bucket in the middle of a massage table.",
            "I": "My nose told me that it must have also contained elements of something that had died a long time ago, before even the Romans.",
            "J": "The mud went everywhere.",
            "K": "It is popular with people from all over Europe for its Mediterranean climate and relaxed, unhurried charm.",
        }, [
            ("G", "Zdravilni učinki; »I was here to experience some serious pampering«: ne zaradi zdravljenja."),
            ("I", "Vonj blata; nato omemba Rimljanov v oklepaju."),
            ("H", "Vedro blata izlije na mizo; »Please sit … pointing to the wobbly mound«."),
            ("J", "Blato povsod; »It also oozed out from between her fingers«."),
            ("A", "Po 20 minutah še tuširanje."),
            ("F", "Refleksoterapijo je poznal, ni pa pričakoval, da bo tako sproščujoča."),
            ("C", "Masaža z vodo in olji; »The overall effect was extremely relaxing«."),
            ("B", "Fotelj, nato slušalke: »hi-tech«."),
            ("D", "Zvečer igralnice; Italijani pridejo v velikem številu."),
        ], "K", "sentences", odvecnih=1),
        MANGA,
        GF("Visiting the great uncle Baba", None, [
            ("Although", "primer: Although"),
            ("his / our", "»his tropical roots«."),
            ("reached / hit", "»reached a peak«."),
            ("the / that", "»the timing«."),
            ("and", "Priredje."),
            ("too", "»might have been too much«."),
            ("airport / Airport", "»Melville Hall Airport«."),
            ("meant", "»I knew what he meant«."),
            ("where", "»the only place … where … still exists«."),
            ("by", "Trpnik: »tamed by man«."),
            ("from", "»a phone call from«."),
            ("off / out", "»We set off«."),
            ("whose", "Svojilni oziralni zaimek."),
            ("made", "»home-made cricket bats«."),
            ("up", "»climbed up and down«."),
            ("yet / a / very / so / quite", "Prislov ali člen pred »common«."),
            ("with / by", "»weighed down with mangoes«."),
            ("like", "»Plants like ferns«."),
            ("turned / switched", "»turned off the lights«."),
            ("net / protection", "»mosquito net«."),
            ("away / off", "»washed away the long journey«."),
            ("why", "»We understood why …«."),
            ("sun / weather / climate / day / morning", "»from the hot sun«."),
            ("take", "»take … for granted«."),
            ("what / the / many / various / typical / different / several", "Določilo pred »uses«."),
            ("them", "»many of them medicinal«."),
        ], "gf"),
        RAVNOTEZJE,
        SUPERMARKETI,
    ],
    2: POLA2,
    3: [
        ESEJ(ESEJ_TEME, "180–220", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 180–220 besed."),
        LIT("Discuss Myrtle's party (in Chapter 2).", "F. Scott Fitzgerald: The Great Gatsby", "220–250", [
            "## Načrt eseja",
            ("Teza: zabava v Myrtlinem stanovanju razkrije praznino in nasilje Tomovega sveta.", "Piši o zabavi v 2. poglavju, ne o romanu ali Fitzgeraldu na splošno."),
            ("Stanovanje v New Yorku, gostje, Myrtlino posnemanje visoke družbe.", "Navajaj prizore iz poglavja."),
            ("Pijača, Nickova odtujenost, Tom Myrtli zlomi nos, ko omeni Daisy.", "Mnenja se lahko razlikujejo, a morajo izhajati iz besedila."),
            ("Sklep: kaj zabava pove o osebah; lastna presoja.", ""),
        ], "Esej o Myrtlini zabavi v 2. poglavju; 220–250 besed."),
    ],
}
