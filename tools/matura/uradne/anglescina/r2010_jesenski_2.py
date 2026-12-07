# Angleščina, jesenski rok 2010, 2. izpitni dan (M102-241-2-1/2/3 osnovna, M102-242-2-1/3 višja raven; pola 2 je skupna).
# Naloge RIC, rešitve po navodilih za ocenjevanje M102-241-2-4; razlage so naše. Izhodiščnih besedil in posnetkov ne objavljamo.
# Starejša zgradba izpita: pola 1 traja 80 minut in ima v delu B tri naloge, pola 3 OR ima vodeni spis (pismo, 17 točk).
LETO, ROK, IZVEDBA = 2010, "jesenski", 2
DATUM = "torek, 31. avgust 2010"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m102-241-2-1/2011101313344597/?m=1318505685", 2: "https://www.ric.si/mma/m102-241-2-2/2011101313351589/?m=1318505715", 3: "https://www.ric.si/mma/m102-241-2-3/2011101313354550/?m=1318505745"},
    "VR": {1: "https://www.ric.si/mma/m102-242-2-1/2011101313365227/?m=1318505812", 2: "https://www.ric.si/mma/m102-241-2-2/2011101313351589/?m=1318505715", 3: "https://www.ric.si/mma/m102-242-2-3/2011101313372810/?m=1318505848"},
    "ocenjevanje": "https://www.ric.si/mma/m102-241-2-4/2011101313361544/?m=1318505775",
}
TOCKE = {("OR", 1): 57, ("OR", 2): 14, ("OR", 3): 37, ("VR", 1): 67, ("VR", 2): 14, ("VR", 3): 45}
CAS = {("OR", 1): "80 minut (40 + 40)", ("VR", 1): "80 minut (40 + 40)", ("OR", 3): "90 minut (30 + 60)", ("VR", 3): "90 minut (40 + 50)"}
DELI = {("OR", 3): {"A": "A) VODENI SPIS", "B": "B) DALJŠI PISNI SESTAVEK"},
        ("VR", 3): {"A": "A) DALJŠI PISNI SESTAVEK", "B": "B) KNJIŽEVNOST – PISNI SESTAVEK"}}

VIRI = {
    "China: a difficult place to travel, a glorious country to explore": ("Adapted from an article in The Independent, 2 March 2008, by Fuchsia Dunlop",
        "Avtorica opisuje nenavadna potovanja po Kitajski."),
    "The quiet south American": ("Adapted from an article in The Guardian, 18 November 2006, by Ben Anderson",
        "Potopis o ranču Dadanawa v Gvajani in tamkajšnjih kavbojih. Deli povedi A–L so pod besedilom."),
    "Ironing? I'm your man": ("Adapted from an article in The Telegraph, 10 October 2008, by Andrew Martin",
        "Avtor opisuje, kako se je kot mož naučil likati in gospodinjiti. Povedi A–L so pod besedilom."),
    "Mistletoe: Endangered species or ripe for the picking?": ("Adapted from an article in The Guardian, 9 December 2008, by Emine Saner",
        "Članek o tem, ali omeli v Veliki Britaniji grozi izumrtje."),
    "I was a prisoner in my own home": ("Adapted from an article in The Guardian, 27 September 2008, by Melissa Murphy",
        "Avtorica opisuje življenje z agorafobijo."),
    "Impact Earth: Could we divert a giant asteroid?": ("Adapted from an article in The Independent, 2 July 2008, by Steve Connor",
        "Članek o eksploziji v Tunguski leta 1908. Glagoli v oklepajih so ob vrzelih."),
    "Oliver presents obesity crisis plan to MPs": ("Adapted from an article in The Independent, 5 November 2008, by Joe Churcher",
        "Članek o načrtu Jamieja Oliverja proti debelosti. Besede v oklepajih so ob vrzelih."),
}

KITAJSKA = SA("China: a difficult place to travel, a glorious country to explore", None, [
    ("What were Ian and the writer confronted with on arriving in Urumqi?", "Cold weather.", "Namesto puščavskega sonca ju je pričakala ledena ploha s snegom."),
    ("What was forbidden in hotel rooms?", "Weapons and explosives.", "Obvestila so goste pozivala, naj oddajo orožje in eksplozive."),
    ("Which interest did Ian and the writer share during the trip?", "Camels.", "Ian jih je hotel fotografirati, ona pa jesti."),
    ("What were the locals ignorant of?", "Camel-roasting restaurants.", "Nihče ni slišal za restavracijo, kjer pečejo kamele."),
    ("Who were Chinese hotels reluctant to accept?", "Foreign backpackers.", "Osebje je popotnikom z nahrbtniki vedno reklo »ne«. Samo »tourists« ni sprejeto."),
    ("What made the writer's life in China easier?", "Speaking basic Mandarin.", "Z osnovno mandarinščino je lahko kupovala vozovnice in brala vozne rede."),
    ("Why are some of the most beautiful parts of China still unspoilt by tourism?", "Closed to foreigners.", "»Closed areas« so bila uradno zaprta za tujce."),
    ("Which ethnological event did the writer experience?", "A funeral.", "Tradicionalni konfucijanski pogreb."),
    ("How did the writer trick the authorities in Tibet?", "By disguising.", "Preoblekla se je v kitajsko kmetico."),
    ("Who was she mistaken for in the Urumqi hotel?", "A prostitute.", "Poslovneži so mislili, da je ruska prostitutka."),
], ("How did Ian and the writer expect to ride camels in China?", "Like Lawrence of Arabia."))

ASTEROID = GF("Impact Earth: Could we divert a giant asteroid?", None, [
    ("was sitting", "primer: was sitting"),
    ("threw", "Preteklik: nenadno dejanje, ki je prekinilo »was sitting«."),
    ("to find out", "Namen: »an expedition to find out what had caused …«."),
    ("had collided", "Tretji pogojnik: »If the asteroid had collided …, it could have exploded«."),
    ("would remain", "Drugi pogojnik: »if something … exploded …, little … would remain standing«."),
    ("led", "Preteklik: »it was not until 1921 that Kulik led …«."),
    ("called", "Trpni deležnik: »reindeer herders called the Evenki«."),
    ("pointing", "Deležnik: drevesa so kazala stran od središča eksplozije."),
    ("had been stripped / was stripped", "Trpnik: lubje je bilo odstranjeno."),
    ("caused", "Preteklik: kaj je povzročilo eksplozijo."),
    ("believe", "Sedanjik: Longo in sodelavci verjamejo (množina)."),
    ("was buried / is buried", "Trpnik: meteoroid je bil zakopan pod permafrostom."),
    ("lacks", "Sedanjik, ednina: »Lake Cheko lacks the attributes of a crater«."),
], "vb")

OLIVER = GF("Oliver presents obesity crisis plan to MPs", None, [
    ("obesity", "primer: obesity"),
    ("evidence", "»give evidence to the committee«: pričati pred odborom."),
    ("education / educating / educators", "»more cookery education«."),
    ("weight / overweight", "»weight problems«."),
    ("(e)specially", "Prislov pred »at risk«."),
    ("knowledge", "»basic knowledge of nutrition«."),
    ("professional", "Pridevnik pred »cookery teachers«."),
    ("quickly", "Prislov: »make a massive difference, and quickly«."),
    ("successfully", "Prislov pred »lobbied«."),
    ("politicians", "Osebe, množina: politiki so prepovedali nezdravo hrano."),
    ("healthy / healthful", "»healthy school dinners campaign«."),
], "wf")

IZUMRTJE = REC("Extinction", "You will hear an interview about the Permian extinction.", None)
KITAJSKA_POSNETEK = REC("China", "You will hear an interview about China.", None)
POLA2 = [
    TF(IZUMRTJE, [
        ("The majority of sea animals became extinct at that time.", "T", "Izumrlo je 90 odstotkov vsega, kar je živelo v oceanih."),
        ("Extinction is frequently attributed to asteroids.", "T", "Ljudje radi pripisujejo vsako izumrtje asteroidom."),
        ("The cause of the Permian Mass Extinction has been scientifically determined.", "F", "Za asteroid ni dokazov; vzrok še iščejo."),
        ("The earth has been inhabited by people for a long time.", "F", "»Humans … haven't been here very long.«"),
        ("Humans' role on earth is overestimated.", "T", "»we tend to be a little overly infatuated with ourselves«."),
        ("In case of human extinction, there will be much evidence left.", "F", "Morda bi ostala le tanka plast ostankov."),
        ("Present living conditions are ideal for the human race.", "T", "Nizek CO2 in uravnoteženo podnebje sta omogočila hiter razmah človeštva."),
    ], ("Life on earth was completely destroyed 250 million years ago.", "F")),
    LNOTE(KITAJSKA_POSNETEK, [
        ("What is happening to Chinese industry?", "It's improving.", "Gospodarstvo spet cveti, tovarne zaposlujejo."),
        ("How did Higer try to overcome the crisis last year?", "Shorter working week.", "Zaposleni so delali štiri dni na teden."),
        ("What colour are the buses manufactured in this factory?", "Multicoloured.", "»Hundreds of multi-coloured models«."),
        ("Where are some of the buses completed?", "In the open air.", "V halah ni prostora."),
        ("Why is it difficult to build railways in China?", "Mountains and valleys.", "Veliko gora in dolin."),
        ("Whose technology did Higer use initially?", "Foreign.", "Tehnologija iz tujine. »Japanese« ni sprejeto."),
        ("What differentiates Chinese suburbs from Japanese?", "Dirtiness / rubbish.", "Smeti v jarkih in stojnice ob cesti; v Tokiu tega ne vidiš."),
    ], ("What were the Chinese economy expectations like last year?", "Pessimistic.")),
]

ESEJ_TEME = ["The only thing we have to fear on this planet is the human being",
             "I complained because I had no shoes until I met somebody who had no feet"]
ESEJ_KORAKI = [
    "## Načrt",
    ("Uvod: preoblikuj trditev in povej stališče.", "How far do you agree."),
    ("1. naslov: vojne, onesnaževanje, uničevanje narave proti naravnim nesrečam in boleznim.", "Argument, protiargument, primer."),
    ("2. naslov: hvaležnost in perspektiva: naše težave so majhne v primerjavi s težavami drugih.", "Primeri prepričajo."),
    ("Sklep: stališče z drugimi besedami.", ""),
]

OR = {
    1: [
        KITAJSKA,
        GAPS("The quiet south American", None, {
            "A": "giant otters are easily sighted in Guyana",
            "B": "you're surrounded by millions of acres of pristine rainforests and savannah",
            "C": "and one of them gave me his bullwhip to crack",
            "D": "which were previously thought to be extinct",
            "E": "that no spa or five-star resort in the world could possibly feel as good as this",
            "F": "where the manager, senior vaqueros and guests stay",
            "G": "but it was just about possible to play by moonlight",
            "H": "like we talk about beating parking tickets",
            "I": "to make such a claim",
            "J": "just those that the birdwatchers freak out about",
            "K": "to save them from local predators",
            "L": "Guyana's oldest working ranch",
        }, [
            ("C", "Dal mu je bič; »Everyone laughed when I failed to make a sound«."),
            ("F", "Lesene hiše s tekočo vodo, kjer bivajo upravnik, starejši kavboji in gostje."),
            ("H", "O boju z anakondami govorijo tako mimogrede kot mi o parkirnih kaznih."),
            ("B", "Ko greš proti jugu, si obkrožen z deževnim gozdom in savano; ljudje pridejo gledat živali."),
            ("I", "Napis na letališču: Gvajana ima največ pravice, da to trdi."),
            ("J", "Našteje ptice in doda, da ne našteje vseh, le tiste, nad katerimi so ornitologi navdušeni."),
            ("K", "Želve: oklep postane dovolj trd, da jih zavaruje pred plenilci."),
            ("D", "Našel je ptice, za katere so mislili, da so izumrle."),
            ("G", "»It was getting dark, but …«: igrali so ob mesečini, dokler ga ni zakril oblak."),
            ("E", "»thought that …«: noben spa ne bi bil tako prijeten."),
        ], "L", odvecnih=1),
        GF("Mistletoe: Endangered species or ripe for the picking?", None, [
            ("under", "primer: under the mistletoe"),
            ("as / for", "»used as a Christmas decoration«."),
            ("to", "»referred to«."),
            ("from / against", "»preserve the house from lightning«."),
            ("of", "»the rest of Europe«."),
            ("because", "»because of mistletoe shortage«."),
            ("on", "»What is going on?«"),
            ("it", "Osebek: »because it grows wild«."),
            ("there", "»there won't be enough to harvest«."),
            ("the", "»the other problem«."),
            ("how", "»know how to manage mistletoe«."),
            ("which", "Oziralni zaimek za cel stavek: »…, which is not a natural situation«."),
            ("more", "»take more than its fair share«."),
            ("where", "»places where mistletoe can grow«."),
            ("ever", "»one of the biggest harvests ever«."),
            ("all / half", "»almost all of Britain's crop«."),
        ], "gf"),
        ASTEROID,
        OLIVER,
    ],
    2: POLA2,
    3: [
        {**PIS("Letter", """As a volunteer with some previous experience, you have decided to spend a year with an international organization called Volunteers Without Boundaries.
Send a letter of application of about 100–120 words in which you:""", [
            "explain where and why you want to do voluntary work and",
            "describe your previous experience in volunteer work.",
        ], "100–120", [
            "## Zgradba pisma",
            ("Your address top right, date, recipient's address on the left.", "Oblika pisma: oba naslova (brez imena nad svojim naslovom), datum, nagovor, pozdrav, ime in podpis."),
            ("I am writing to apply to spend a year as a volunteer with your organisation.", "Namen."),
            ("I would like to work in a children's home in Kenya, because …", "1. alineja: kje in zakaj."),
            ("For two years I have helped at a local animal shelter and …", "2. alineja: dosedanje izkušnje."),
            ("I look forward to hearing from you. Yours faithfully, Dominik(a) Novak", "Formalni zaključek; za »Dear Sir or Madam« brez klicaja."),
        ], "Prošnja za prostovoljno delo z obliko pisma, krajem in razlogom ter opisom izkušenj; 100–120 besed.",
            glava="Prešernova 5\n1530 Srednja vas\nSlovenija\n\n31st August 2010\n\nVolunteers Without Boundaries\n2620 S. Peninsula Drive\nDayton Beach, FL 32118\nUSA\n\nDear Sir or Madam,"), "tocke": 17},
        ESEJ(ESEJ_TEME, "220–250", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 220–250 besed."),
    ],
}

VR = {
    1: [
        KITAJSKA,
        GAPS("Ironing? I'm your man", None, {
            "A": "Then iron the yoke of the shirt on the edge of the board.",
            "B": "As I set off one Sunday, my wife's habitual \"Have a nice time\" had lacked some of its usual merry ring.",
            "C": "He told me he didn't have any time for men who wouldn't do housework.",
            "D": "My mother died when I was nine, whereupon the local council supplied my father with a home help.",
            "E": "It was the underlining of the word \"will\" that stopped me going there.",
            "F": "It's much less stressful to do all this stuff than labour to avoid it.",
            "G": "I'm good at basic lavatory-cleaning.",
            "H": "With great reluctance, she agreed to inspect the wardrobe where they were hung up.",
            "I": "My wife did explain where the spare rolls were kept, but the information never really sank in.",
            "J": "It made a noise like a jet plane and I saw its various attachments as the specialised craft emerging from Thunderbird 2.",
            "K": "A week or two later, a well-dressed, rather astringent friend of ours came to the house.",
            "L": "Especially, if you can enjoy a cigar and a drink while you're doing it.",
        }, [
            ("I", "Toaletni papir: žena mu je povedala, kje so rezervne role, a si ni zapomnil."),
            ("B", "Ženin »Have a nice time« ni zvenel veselo; »Well, the pile of ironing had toppled over into her face«."),
            ("E", "Napis o doplačilu: podčrtani »will« ga je odvrnil od pralnice; nato dobi idejo, da bo likal sam."),
            ("K", "Žena pravi, da lika slabo; nato pride prijateljica, ki jo imenuje Helena."),
            ("H", "Helena si nerada ogleda srajce v omari; »After staring in silence …«."),
            ("D", "»early schooling in housework«: po materini smrti so dobili gospodinjsko pomočnico, »She was called Mrs Buffard«."),
            ("J", "Opis sesalnika; »But I had not yet realised the benefits of the brush attachment«."),
            ("C", "Oče je rad likal in ni maral moških, ki ne gospodinjijo; »They were lazy …«."),
            ("G", "»long branched out beyond ironing«: zdaj zna očistiti tudi stranišče."),
            ("F", "Sklep: manj stresno je gospodinjiti, kot se tega izogibati."),
        ], "L", "sentences", odvecnih=1),
        GF("I was a prisoner in my own home", None, [
            ("by", "primer: watch the world go by"),
            ("one", "»No one was scared«."),
            ("why", "»So why was leaving the house so terrifying?«"),
            ("or", "»one incident or event«."),
            ("these / those / just", "»these two little words«."),
            ("body / soul / spirit / essence", "»your mind and body«."),
            ("called", "»An ambulance was called«."),
            ("going / sticking", "»I started going to small corner shops«."),
            ("world / existence / territory", "»the boundaries of my world«."),
            ("no / not", "»they were no bigger than my mother's house«."),
            ("through", "»what I was going through«."),
            ("from", "»situation from which escape might be difficult«."),
            ("others", "»For some …, while others are restricted …«."),
            ("into", "»step into a world«."),
            ("Neither / Nor", "Zanikanje z inverzijo: »Nor can you run out …«."),
            ("within / behind / inside", "»within these walls«."),
            ("away / by / past", "»watched my life slip away«."),
            ("back", "»regressed back to childhood«."),
            ("bills", "»paid my bills«."),
            ("forgotten / ignored / neglected / isolated / abandoned / relegated", "»you are easily forgotten«."),
            ("except / but / even", "»anyone except those closest to me«."),
            ("easy / simple / normal", "»going out was so easy«."),
            ("steps", "»those first steps«."),
            ("before / when / while", "»calm before setting out«."),
            ("a / many", "»a million times«."),
            ("if", "»What if I fainted?«"),
        ], "gf"),
        ASTEROID,
        OLIVER,
    ],
    2: POLA2,
    3: [
        ESEJ(ESEJ_TEME, "180–220", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 180–220 besed."),
        LIT("Discuss characters' helplessness in The Curious Incident of the Dog in the Night-Time.", "Mark Haddon: The Curious Incident of the Dog in the Night-Time", "220–250", [
            "## Načrt eseja",
            ("Teza: v romanu so nemočni skoraj vsi junaki, ne le Christopher.", "Obravnavaj več junakov; le en junak prinese največ 7 točk za vsebino."),
            ("Christopher: nemoč v tujih krajih, množici, ob dotiku in nepričakovanih spremembah.", "Prizori + razlaga."),
            ("Oče in mati: ne zmoreta skrbi za Christopherja, laži, odhod matere.", "Prizori + razlaga."),
            ("Sklep: kako se junaki spopadejo z nemočjo.", "Brez splošnega pisanja o Haddonu."),
        ], "Esej o nemoči več junakov s tezo, prizori in razlago; 220–250 besed, brez obnove."),
    ],
}
