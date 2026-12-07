# Angleščina, spomladanski rok 2007 (M071-241-1-1/2/3 osnovna, M071-242-1-1/2 višja raven; pola 2 je skupna). Naloge RIC,
# rešitve po navodilih za ocenjevanje M071-241-1-4; razlage so naše. Izhodiščnih besedil in posnetkov ne objavljamo.
# Zgradba 2007: pola 1 ima v delu A tri naloge (kratki odgovori, povezovanje ali vstavljanje, TRUE/FALSE/NOT GIVEN),
# pola 3 OR ima vodeni spis (pismo, 18 točk).
LETO, ROK = 2007, "spomladanski"
DATUM = "sobota, 26. maj 2007"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m071-241-1-1/2007110814475279/?m=1194529672", 2: "https://www.ric.si/mma/m071-241-1-2/2007110814481641/?m=1194529696", 3: "https://www.ric.si/mma/m071-241-1-3/2007110814483930/?m=1194529720"},
    "VR": {1: "https://www.ric.si/mma/m071-242-1-1/2007110814493166/?m=1194529771", 2: "https://www.ric.si/mma/m071-241-1-2/2007110814481641/?m=1194529696", 3: "https://www.ric.si/mma/m071-242-1-2/2007110814500342/?m=1194529803"},
    "ocenjevanje": "https://www.ric.si/mma/m071-241-1-4/2007110814490302/?m=1194529743",
}
TOCKE = {("OR", 1): 62, ("OR", 2): 14, ("OR", 3): 38, ("VR", 1): 72, ("VR", 2): 14, ("VR", 3): 45}
CAS = {("OR", 1): "80 minut (40 + 40)", ("VR", 1): "80 minut (40 + 40)", ("OR", 3): "90 minut (30 + 60)", ("VR", 3): "90 minut (40 + 50)"}
DELI = {("OR", 3): {"A": "A) VODENI SPIS", "B": "B) DALJŠI PISNI SESTAVEK"},
        ("VR", 3): {"A": "A) DALJŠI PISNI SESTAVEK", "B": "B) KNJIŽEVNOST – PISNI SESTAVEK"}}

VIRI = {
    "The elephant whisperer: A haven for mistreated animals": ("Adapted from an article in The Independent, 9 December 2005, by Jan McGirk",
        "Članek o Tajki Lek, ki v zatočišču pri Chiang Maiu skrbi za zlorabljene slone."),
    "One day, we'll live like this": ("Adapted from an article in The Guardian, 7 January 2006, by Hester Lacey",
        "Članek o družini Parnell, ki je pol leta živela v poskusni hiši prihodnosti. Odstavki so označeni s črkami A–F."),
    "In the government yard in Trench Town...": ("Adapted from an article in The Observer, 24 July 2005, by Akim Ojumu",
        "Avtor opisuje počitnice na Jamajki po sledeh Boba Marleyja. Povedi A–K so pod besedilom."),
    "A bear-faced liar": ("Adapted from an article in The Independent, 7 January 2006, by John Hiscock",
        "Članek o Timu Treadwellu, »zaščitniku grizlijev« z Aljaske, in Herzogovem filmu Grizzly Man."),
    "Olive oil": ("Adapted from an article in The Guardian, 26 July 2005, by Ayesha Christie",
        "Članek o oljčnem olju: suša v Španiji, grški mit o Ateni, razredi olja in zdravilni učinki."),
    "Tsunami effect lifts gap teens": ("Adapted from an article in The Guardian, 14 August 2005, by Martin Bentham",
        "Članek o mladih Britancih, ki po cunamiju leto premora namenijo prostovoljnemu delu."),
    "Diving in at the shark end": ("Adapted from an article in The Independent, 26 October 2005, by Michael Park",
        "Članek o Fabienu Cousteauju in njegovi podmornici v obliki belega morskega volka. Glagoli v oklepajih so ob vrzelih."),
    "Is it OK ... to drink bottled water?": ("Adapted from an article in The Guardian, 20 December 2005, by Leo Hickman",
        "Članek o industriji ustekleničene vode in njenih okoljskih posledicah. Besede v oklepajih so ob vrzelih."),
}

SLONI = SA("The elephant whisperer: A haven for mistreated animals", None, [
    ("Where are the elephants fed?", "On Lek's porch.", "Hrano jim pogrne »on Lek's front porch«."),
    ("What does Lek fight against?", "Elephant abuse / torture (phajaan).", "Nasprotuje obredu phajaan, tednu mučenja mladih slonov."),
    ("What happens to many elephants that don't die during the weaning process?", "They go mad / become aggressive.", "»Of the survivors, about half will go mad«."),
    ("What is Lek sceptical about?", "The (brutal) teaching methods.", "Ne verjame, da morajo sloni okusiti bolečino, da bi ubogali."),
    ("How old are the youngest elephants Lek is helping?", "Six months.", "»ranging in age from six months to 85 years«."),
    ("What do the locals think of Lek?", "She is a traitor.", "»Lek was branded a traitor«."),
    ("What were the older elephants wounded by?", "Metal chairs.", "Kovinski sedeži za turiste so jim ranili hrbtenico."),
], ("How long has Lek known Hope?", "Since he was a baby."))

MEDVEDI = TFNG("A bear-faced liar", [
    ("Treadwell got famous by appearing in TV shows.", "T", "Pozornost je pritegnil v pogovorni oddaji Davida Lettermana."),
    ("Treadwell often fed the bears in his camp.", "NG", "Besedilo o hranjenju medvedov ne govori."),
    ("Some people believe bears to be less endangered than Treadwell claimed.", "T", "Kritiki pravijo, da lovcev, pred katerimi naj bi jih branil, ni bilo."),
    ("Treadwell was mainly a performance artist.", "F", "Bil je »part-activist, part-conman, part-educator and part-performance artist«: le deloma."),
    ("Bears seem to have had a therapeutic role in Treadwell's life.", "T", "Herzog: bližina medvedov ga je rešila njegovih demonov."),
    ("Treadwell's focus was the interaction between the bears and the landscape.", "F", "Osredotočen je bil na svoj stik z medvedi; pokrajine skoraj ni opazil."),
    ("Treadwell wanted to create a grizzly research centre in Alaska.", "NG", "Omenjena je le neprofitna skupina Grizzly People za ozaveščanje."),
    ("Treadwell first encountered wilderness in the Australian bush.", "F", "V Avstraliji ni bil nikoli; to je bila ena od njegovih izmišljotin."),
    ("Treadwell's early life was difficult.", "T", "»A man with a troubled past«, droge in brezciljno življenje v Kaliforniji."),
], ("Treadwell studied at university.", "NG"))

COUSTEAU = GF("Diving in at the shark end", None, [
    ("is called", "primer: is called"),
    ("has been", "»For 60 years«: sedanji dovršnik."),
    ("has been involved", "»since he was a boy«: sedanji dovršnik v trpniku."),
    ("Inspired / Having been inspired", "Deležniški stavek na začetku povedi, trpni pomen."),
    ("being confined", "Po »without« pride -ing; trpnik: ne da bi bil zaprt v kletko."),
    ("had already made", "Predpreteklik: dva filma je posnel že prej."),
    ("would / could produce", "Pogojnik v odvisnem stavku: posnetki, ki bi bili drugačni."),
    ("to believe", "»getting great whites to believe«: get + predmet + nedoločnik z to."),
    ("be incorporated", "»all had to be incorporated«: trpnik po modalnem glagolu."),
    ("made", "Trpni deležnik: »The skin, made from …«."),
    ("allowing", "Deležnik na -ing: koža prepušča vodo."),
    ("were placed", "Trpnik v pretekliku."),
    ("was going / went", "Preteklik, poročani govor: kam gre."),
], "vb")

VODA = GF("Is it OK ... to drink bottled water?", None, [
    ("teaser", "primer: teaser"),
    ("impressive", "Pridevnik pred »growth«."),
    ("global", "»the global industry«."),
    ("disapproval", "»the chorus of disapproval«: samostalnik."),
    ("environmental", "»grave environmental concerns«."),
    ("decadence", "»the sheer decadence of …«: samostalnik."),
    ("naturally", "Prislov pred »replenished«."),
    ("choice", "»the right choice«."),
    ("inclusion", "»for inclusion in their lunch boxes«."),
    ("majority", "»the vast majority of people«."),
    ("ironically", "Vrinek: »which, ironically, was first …«."),
], "wf")

TOK = REC("Radwa Ashour", "You are going to hear an interview with Radwa Ashour about the Cairo Book Fair.", None)
MESTO = REC("The super city", "You are going to hear a programme about a super city.", None)
POLA2 = [
    TF(TOK, [
        ("The Cairo Book Fair was first organised more than forty years ago.", "F", "Sejem poteka 35 let."),
        ("There are about two million books exhibited.", "F", "Okoli 5 milijonov naslovov."),
        ("Radwa Ashour feels it is mainly the people who make the events interesting.", "T", "Zanimivi so ljudje na okroglih mizah in občinstvo."),
        ("The political situation made the atmosphere at the fair extremely tense.", "F", "Le »a bit tense and a bit melancholic«."),
        ("The police successfully stopped demonstrations.", "T", "Manjše demonstracije je policija ustavila."),
        ("Most of the leading Egyptian politicians appeared at the Book Fair.", "F", "Letos ni prišel noben minister."),
        ("Radwa Ashour thinks that Arab books are getting cheaper.", "F", "Knjige so vedno dražje, posebej tiste iz drugih arabskih držav."),
    ], ("Radwa Ashour is the author of award-winning books.", "T")),
    LNOTE(MESTO, [
        ("What did the article suggest to build?", "A new (administrative) capital.", "Novo prestolnico severno od reke Trent."),
        ("Which communications would the new capital improve?", "North-south communications.", "»good north-south communications«."),
        ("What would become fashionable?", "To retire to / visit the North.", "Postalo bi »one of the 'in' things to do«."),
        ("What would decrease in London for some time?", "Congestion.", "»temporarily relieved congestion«; sprejeti so tudi promet, prebivalstvo, industrija."),
        ("What was the general opinion of London in the mid-Sixties?", "It was growing too big and must be stopped.", "»London was growing too big, must be stopped«."),
        ("How great was the possibility of establishing a new capital?", "Not big / very small.", "»stood little chance of acceptance«."),
        ("What problem did the north face in those days?", "Collapse of the economy / no jobs.", "Sam odgovor »economy« ni sprejet."),
    ], ("Which newspaper wanted to shake the political power of London?", "The Economist.")),
]

ESEJ_TEME = ["Fear can save life", "The more we have, the more we want"]
ESEJ_KORAKI = [
    "## Načrt",
    ("Uvod: preoblikuj trditev in povej stališče.", "Razpravljalni esej, ne zgodba."),
    ("1. naslov: o strahu (ali previdnosti) in o tem, kako lahko reši življenje.", "Lastna izkušnja je dobrodošla, a esej mora ostati razpravljalni."),
    ("2. naslov: o tem, kar imamo (materialne in druge dobrine), in o želji po še več; lahko tudi zbirateljstvo.", "Lahko pišeš o posamezniku ali kritično o družbi."),
    ("Sklep: stališče z drugimi besedami.", ""),
]

OR = {
    1: [
        SLONI,
        MATCH("One day, we'll live like this", None, {
            k: (f"Paragraph {k}", "") for k in "ABCDEF"
        }, [
            ("The designers are unable to make all their ideas come true.", "C", "»we often have to be more conservative than we would like«."),
            ("The Parnell family were spared the cleaning.", "E", "Samočistilna okna."),
            ("Nick Parnell took a greater advantage of a device than his wife.", "F", "Nick je robota za likanje srajc uporabljal vsako jutro."),
            ("The Parnell family were reluctant to leave the place.", "B", "Bivanje so podaljšali čez praznike; prostor jim bo manjkal."),
            ("The Parnells' activities were documented.", "D", "Računalnik je beležil vsak njihov premik."),
            ("Trying out life of future is an exceptional experience for the Parnells.", "A", "»a unique experiment«."),
            ("The Parnell family were deprived of their privacy.", "D", "Nosili so oznake, ki so kazale, kje so."),
            ("Unpleasant guests can be avoided easily.", "E", "Kamera pri vratih: ni treba iz kadi."),
            ("The Parnells and their guests had to follow certain rules of the experiment.", "D", "»Even visitors were asked to put one on«."),
        ], [("The experiment lasted a limited period of time.", "B")]),
        MEDVEDI,
        GF("Olive oil", None, [
            ("is", "primer: is"),
            ("the / their", "Določni člen pred imenom z naslovom: »the goddess Athena«."),
            ("who / that", "Oziralni zaimek za osebo: »the one who …«."),
            ("with", "»struck the ground with his trident«."),
            ("was", "Trpnik v pretekliku."),
            ("and / when", "»graded and judged«."),
            ("of", "»the result of cold pressing«."),
            ("are", "»are known to live«."),
            ("that", "»legend has it that …«."),
            ("until / till / in", "»alive … until the 1980s«."),
            ("as / for / in", "»burned as the eternal flame«."),
            ("it / that", "Zaimek za olje."),
            ("to", "»traced back to«."),
            ("have", "»is said to have sent down«: dovršni nedoločnik."),
            ("from", "»press the oil from the olives«."),
            ("what", "»he knew what he was talking about«."),
        ], "gf"),
        COUSTEAU,
        VODA,
    ],
    2: POLA2,
    3: [
        {**PIS("Letter", """A British TV producer is seeking young adventurous people to appear in a new Big Brother reality show. An international team of youngsters will travel all around the world, and test their survival skills in various difficult situations and environments (deserts, jungles, etc).
Write a letter of application of 100–120 words, and explain why you are an appropriate candidate.""", [
            "briefly describe two of your previous experiences, and",
            "mention two of your personal features that would make you a valuable member of the team.",
        ], "100–120", [
            "## Zgradba pisma",
            ("Your address top right, date, the producer's address on the left.", "Oblika pisma: oba naslova, datum, nagovor, pozdrav, ime in podpis."),
            ("I am writing to apply for a place in your Big Brother Adventure.", "Jasno povej, da se prijavljaš; sicer največ 4 točke za vsebino."),
            ("Last summer I went rafting down the Soča, and I have often camped in the mountains without food supplies.", "1. alineja: dve izkušnji, povezani s potovanjem in preživetjem."),
            ("I am very fit and I work well in a team.", "2. alineja: dve lastnosti; nerelevantne (npr. rad hodim v kino) ne štejejo."),
            ("I look forward to hearing from you. Yours faithfully, Dominik(a) Novak", "Lastnost ne sme biti le ponovljena izkušnja."),
        ], "Prijava na oddajo z obliko pisma, dvema izkušnjama in dvema lastnostma; 100–120 besed.",
            glava="Prešernova 5\n1530 Srednja vas\nSlovenija\n\n26th May 2007\n\nTV Global Big Brother Adventure\nDuty Office\nBenham Street\nBirmingham\nB2 5CT\n\nDear Big Brother,"), "tocke": 18},
        ESEJ(ESEJ_TEME, "220–250", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 220–250 besed."),
    ],
}

VR = {
    1: [
        SLONI,
        GAPS("In the government yard in Trench Town...", None, {
            "A": "The setting is a far cry from Trench Town, the poor suburb where Marley lived in the Sixties.",
            "B": "Don't worry about its reputation, he insisted: Trench Town is safe.",
            "C": "The road was even bumpier than the guidebook had warned.",
            "D": "The Marley industry will flourish.",
            "E": "His songs were marked by references to his homeland, especially Kingston.",
            "F": "In fact, the Bob Marley One Love holiday is quite different.",
            "G": "We arrived at Kingston frazzled after a 10-hour flight.",
            "H": "It was low season and the hotel was almost empty.",
            "I": "Today it is a jet-set destination.",
            "J": "I put my Marley CDs away and rarely played them.",
            "K": "Like so many 14-year-old boys, however, my main interests were sport and music.",
        }, [
            ("E", "Marley je Jamajko postavil na zemljevid; iz pesmi je avtor spoznal Karibe."),
            ("J", "Marley ni bil več »cool«; okus se mu je razširil."),
            ("F", "Pričakoval je zakajeno turo s Rastafarijancem, počitnice pa so povsem drugačne."),
            ("A", "Luksuzni Strawberry Hill nasproti revnemu Trench Townu; nato »But … does have a musical pedigree«."),
            ("I", "Nekoč so tu žurali Rolling Stonesi, danes pa je to cilj bogatašev."),
            ("G", "Prihod v Kingston; nato manjkajoč voziček."),
            ("C", "Nočna vožnja v hrib; »Next morning, all was forgiven«."),
            ("H", "Edini drugi gostje so bili Grace Jones in njena ekipa."),
            ("B", "Vodnik Macgyver hvali »the real Kingston«."),
        ], "K", "sentences", odvecnih=1),
        MEDVEDI,
        GF("Tsunami effect lifts gap teens", None, [
            ("instead", "primer: instead"),
            ("an", "»an increasing number of«."),
            ("by", "»affected by the tragedy«."),
            ("have", "»which have seen a surge«: sedanji dovršnik, množina."),
            ("in", "»growing in popularity«."),
            ("showed / revealed / stated / said / reported / indicated / estimated", "Glagol poročanja: podatki so pokazali."),
            ("far", "»have so far applied«."),
            ("which", "Oziralni zaimek za celoten stavek."),
            ("who / that", "»those who agreed«."),
            ("will / do / might / may", "»will not have to pay«."),
            ("there", "»there was a significant jump«."),
            ("number(s) / percentage", "»the number of teenagers«."),
            ("with", "»with … are now doing constructive gap years«."),
            ("project(s) / undertaking(s) / endeavour(s) / problem(s) / thing(s) / issue(s)", "»some other project in the developing world«."),
            ("and", "Priredje dveh stavkov."),
            ("whether", "»whether it be …«."),
            ("doing / contributing / offering / being / making / giving", "»doing something worthwhile«."),
            ("through / with / doing / like / in / running", "Predlog ali deležnik pred »community projects«."),
            ("Among(st) / Joining", "»Among those taking a gap year is …«: inverzija."),
            ("in", "»a degree in acting«."),
            ("spend / work / experience / do / give / take / try", "»going to spend three months teaching«."),
            ("school / institute / camp", "»a village school in India«."),
            ("the", "»The money she is paying …«."),
            ("rather", "»rather than«."),
            ("like", "»something like that«."),
            ("what", "»what needs to be done«."),
        ], "gf"),
        COUSTEAU,
        VODA,
    ],
    2: POLA2,
    3: [
        ESEJ(ESEJ_TEME, "180–220", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 180–220 besed."),
        LIT("Compare the father's and the mother's attitude to Christopher.", "Mark Haddon: The Curious Incident of the Dog in the Night-Time", "220–250", [
            "## Načrt eseja",
            ("Teza: oba starša Christopherja imata rada, a se z njim spopadata zelo različno.", "Pisati moraš o obeh starših in ju primerjati; le en starš pomeni največ 4 točke za vsebino."),
            ("Oče: vsakdanja skrb, potrpežljivost, a tudi laž o materini smrti in uboj psa.", "Izhajaš lahko iz enega starša in drugega vključuješ ob podobnostih in razlikah."),
            ("Mati: pisma, odhod zaradi izčrpanosti, na koncu ga vzame k sebi.", "Zgledi brez primerjave prinesejo največ 5–6 točk."),
            ("Sklep: podobnosti in razlike ter lastna presoja.", "Christopherjev odnos do staršev je drugo vprašanje: 0 točk za vsebino."),
        ], "Primerjalni esej o očetovem in materinem odnosu do Christopherja, podprt s primeri; 220–250 besed."),
    ],
}
