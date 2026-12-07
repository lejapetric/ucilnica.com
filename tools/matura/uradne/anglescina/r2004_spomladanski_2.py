# Angleščina, spomladanski rok 2004, 2. izpitni dan (M041-241-2-1/2/3 osnovna, M041-242-2-1/3 višja raven; pola 2 je skupna).
# Naloge RIC, rešitve po navodilih za ocenjevanje M041-241-2-4; razlage so naše. Izhodiščnih besedil in posnetkov ne objavljamo.
# Zgradba 2004: povezovanje in TRUE/FALSE/NOT GIVEN imata po 10 postavk, pri slušnih nalogah ni primera.
LETO, ROK, IZVEDBA = 2004, "spomladanski", 2
DATUM = "sobota, 5. junij 2004"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m041-241-2-1/2011013113401026/?m=1296477610", 2: "https://www.ric.si/mma/m041-241-2-2/2011013113403609/?m=1296477636", 3: "https://www.ric.si/mma/m041-241-2-3/2011013113410168/?m=1296477661"},
    "VR": {1: "https://www.ric.si/mma/m041-242-2-1/2011020209461870/?m=1296636378", 2: "https://www.ric.si/mma/m041-241-2-2/2011013113403609/?m=1296477636", 3: "https://www.ric.si/mma/m041-242-2-3/2011020209470544/?m=1296636425"},
    "ocenjevanje": "https://www.ric.si/mma/m041-241-2-4/2011013113425570/?m=1296477775",
}
TOCKE = {("OR", 1): 67, ("OR", 2): 14, ("OR", 3): 38, ("VR", 1): 76, ("VR", 2): 14, ("VR", 3): 45}
CAS = {("OR", 1): "80 minut (40 + 40)", ("VR", 1): "80 minut (40 + 40)", ("OR", 3): "90 minut (30 + 60)", ("VR", 3): "90 minut (40 + 50)"}
DELI = {("OR", 3): {"A": "A) VODENI SPIS", "B": "B) DALJŠI PISNI SESTAVEK"},
        ("VR", 3): {"A": "A) DALJŠI PISNI SESTAVEK", "B": "B) KNJIŽEVNOST – PISNI SESTAVEK"}}

VIRI = {
    "With no space of your own": ("Adapted from an article in The Guardian, 23 November 2000, by Sanjida O'Connell",
        "Članek o psiholoških težavah astronavtov na dolgih vesoljskih poletih."),
    "Even veterinary science has benefited from testing": ("Adapted from an article in The Independent on Sunday, 21 January 2001, by Geoffrey Lean",
        "Članek o poskusih na živalih in protestih proti laboratoriju Huntingdon Life Sciences. Odstavki so označeni s črkami A–H."),
    "It's thirsty work but someone's got to do it": ("Adapted from an article in The Independent, 30 December 2000, by Tony Wheeler",
        "Potopis o pohodni poti Larapinta v osrednji Avstraliji. Povedi A–K so pod besedilom."),
    "Nuclear reaction": ("Adapted from an article in The Guardian, 22 August 2003, by Polly Toynbee",
        "Članek o vetrnih elektrarnah na morju in nasprotovanju jedrskega lobija."),
    "Going Solo": ("Adapted from an article in Scientific American, January 2002, by Rodger Doyle",
        "Članek o naraščanju števila neporočenih mater v razvitih državah (podnaslov: Unwed motherhood in industrial nations rises)."),
    "Does the World Need GM Foods?": ("Adapted from an interview in Scientific American, April 2001, by Sasha Nemecek",
        "Intervju o gensko spremenjeni hrani in njeni vlogi v kmetijstvu."),
    "Pole star is on the rise": ("Adapted from an article in The Observer, 3 March 2002, by Duncan Mackey",
        "Članek o ruski skakalki s palico Svetlani Feofanovi. Glagoli v oklepajih so ob vrzelih."),
    "The Himba and the Dam": ("Adapted from an article in Scientific American, June 2001, by Carol Ezzel",
        "Članek o ljudstvu Himba v Namibiji in načrtovanem jezu. Besede v oklepajih so ob vrzelih."),
}

ASTRONAVTI = SA("With no space of your own", None, [
    ("How long will astronauts to Mars stay in space?", "Two or three years.", "»a minimum of two to three years«."),
    ("What does Kanas compare astronauts' life in space with?", "Living in the Arctic / in a submarine.", "»It's like living in the Arctic, or in a submarine«."),
    ("What did Kanas focus on in his study of space missions?", "How astronauts interacted.", "Raziskal je odnose med člani posadke."),
    ("How many astronauts were there in the crew Kanas studied?", "Three.", "»two of the three crew were Russians«."),
    ("What should an astronaut-to-be be resistant to?", "Stress.", "»someone who doesn't easily become stressed«."),
    ("When do the problems for astronauts arise during the flight?", "From the middle to the end of the trip.", "Ko mine novost in nastopi dolgčas."),
    ("What is the aim of \"surprise presents\" for astronauts?", "To relieve the monotony.", "»surprise presents to relieve the monotony«."),
], ("How long will it take Nasa to send astronauts to Mars?", "Ten to twenty years."))

VETER = TFNG("Nuclear reaction", [
    ("The wind farm cannot be heard or seen easily.", "T", "»inaudible and virtually invisible«."),
    ("It will be easy to get rid of nuclear industry.", "F", "»don't imagine the nuclear industry just rolled over and died«."),
    ("The nuclear industry wants to prevent the development of wind power.", "T", "»doing all it can to halt the progress of wind power«."),
    ("Locals support the land wind farms in Wales.", "F", "16 od 18 prošenj je padlo zaradi lokalnih nasprotovanj."),
    ("Country Guardian believes in global warming.", "F", "Njihova spletna stran dvomi o globalnem segrevanju."),
    ("Sir Bernard Ingham is a consultant to British Nuclear Fuels.", "F", "Je nekdanji svetovalec."),
    ("The effects of the wind farm on Porthcawl have been exaggerated.", "T", "»grossly distorted pictures«; »none of which is true«."),
    ("Tourist agencies financially supported the anti-wind farm campaign.", "NG", "O financiranju kampanje ni govora."),
    ("Friends of the Earth approves of wind power.", "T", "Spodbujajo ljudi, naj podprejo vetrne elektrarne."),
    ("Local and national interests are working hand in hand.", "F", "»localism against the national interest«."),
], ("The first major wind farm will be located on the coast.", "F"))

SKOK = GF("Pole star is on the rise", None, [
    ("being", "primer: being"),
    ("had / have cleared / clear", "Časovni odvisnik z »until«."),
    ("continues", "Prvi pogojnik."),
    ("did", "Preteklik: »what Bubka once did«."),
    ("adding", "Deležnik na -ing."),
    ("were / was", "»if it were not for«."),
    ("brought up", "Trpni deležnik: »The woman brought up in a tiny flat«."),
    ("is evolving / has evolved / has been evolving", "Spreminjanje do zdaj."),
    ("having previously competed", "Dovršni deležnik."),
    ("haven't yet managed", "Sedanji dovršnik z »yet«."),
    ("setting", "Po »After« pride -ing."),
    ("is / was constructed", "Trpnik."),
    ("weighs", "Sedanjik."),
    ("tried", "Preteklik."),
    ("attempted / were to attempt", "Drugi pogojnik."),
    ("to pay / paying", "»were to pay«."),
], "vb")

HIMBA = GF("The Himba and the Dam", None, [
    ("tribal", "primer: tribal"),
    ("distant", "»a distant notch«."),
    ("likely", "Pridevnik."),
    ("settlement(s)", "Samostalnik."),
    ("traditionally", "Prislov pred glagolom."),
    ("mixture", "Samostalnik."),
    ("isolation", "Samostalnik."),
    ("independence", "»Namibia's independence from South Africa«."),
    ("medical", "»medical care«."),
    ("necessity", "»the very real necessity«."),
    ("autonomy", "»Should such countries have the autonomy …«."),
], "wf")

MARS = REC("Mapping Mars", "You are going to hear a recording about how maps of Mars were made.", None)
KITI = REC("Whales", "You are going to hear a recording about whales singing in the oceans.", None)
POLA2 = [
    TF(MARS, [
        ("The first images of the Martian surface were recorded with video cameras.", "F", "Posnetki vesoljskih sond so bili zrnati in popačeni."),
        ("The history of mapping Mars is told in a book.", "T", "Knjiga Mapping Mars Oliverja Mortona."),
        ("The first maps were drawn because photographs of Mars were not clear.", "T", "Zato so zemljevide risali ročno."),
        ("The visual records provided enough information for drawing the maps.", "F", "Umetnik si je moral marsikaj zamisliti."),
        ("Drawing maps was computerised in the 1970s.", "F", "Računalniki so postali običajni šele konec 80. let."),
        ("The latest Mars maps give exact measurements.", "T", "Laser izmeri višino vsake točke."),
        ("The Cold War was good for space travel.", "T", "Od konca hladne vojne je manj velikih projektov."),
    ], None),
    LNOTE(KITI, [
        ("From which countries are the authors of the latest research on whales?", "The USA and Mexico.", "»American and Mexican zoologists«."),
        ("Which types of whale sing love songs?", "Fin whales and blue whales.", "Modri kiti oglašajo podoben klic."),
        ("Who might the love songs not reach?", "Females.", "Zaradi hrupa v oceanih."),
        ("What do scientists analyse to define the sex of whales?", "Whale skin.", "Vzorec kože v laboratoriju."),
        ("What are hydrophones used for?", "To locate / track whales.", "Akustična antena za iskanje kitov."),
        ("How has pollution affected whales' habitat?", "It has become smaller / they can't hear each other.", "Hrup zmanjša območje sporazumevanja."),
        ("What is the noise pollution called by the scientists?", "(Acoustic) smog.", "»acoustic smog«."),
    ], None),
]

ESEJ_TEME = ["Words are the most powerful weapons", "The opinions of young people are not respected"]
ESEJ_KORAKI = [
    "## Načrt",
    ("Uvod: preoblikuj trditev in povej stališče.", "Razpravljalni esej z utemeljenim mnenjem."),
    ("1. naslov: moč besed v politiki, medijih, propagandi in odnosih.", "Podpri s primeri."),
    ("2. naslov: mladi doma, v šoli in v družbi; ali jih odrasli poslušajo.", "Lastna izkušnja je dobrodošla."),
    ("Sklep: stališče z drugimi besedami.", ""),
]

OR = {
    1: [
        ASTRONAVTI,
        MATCH("Even veterinary science has benefited from testing", None, {
            k: (f"Paragraph {k}", "") for k in "ABCDEFGH"
        }, [
            ("Politicians have acted to provide protection for laboratory workers and their close relatives.", "D", "Ministri so poskrbeli za dodatno policijo in spremembo zakona."),
            ("The number of animal experiments has decreased over recent decades.", "G", "Pol manj poskusov kot v 70. letih."),
            ("The methods used for animal experiments are brutal.", "E", "Zastrupljanje, stradanje, električni šoki."),
            ("One British laboratory was the reason for a more serious confrontation of the problem.", "B", "Laboratorij Huntingdon Life Sciences."),
            ("Different species of animals are used for the research of different diseases or organs.", "H", "Psi za srce, mačke za sluh, opice za aids."),
            ("Some believe that medicine would not have developed so far without animal testing.", "F", "Zdravniki in znanstveniki skoraj soglasno."),
            ("Protesters have been persistent in their activities against the company.", "D", "Pred vrati taborijo več kot leto; sprejet je tudi E."),
            ("A new field of scientific research demands more animal testing again.", "G", "Gensko spremenjene živali."),
            ("The protesters' aim is to stop animal experiments altogether.", "E", "»until all animal testing is banned«."),
            ("As a result of protest, the company faces financial consequences.", "C", "Delnica je padla na en peni."),
        ], [("Too many animals are killed for the benefit of human beings.", "A")]),
        VETER,
        GF("Going Solo", None, [
            ("by", "primer: by"),
            ("between", "»the distinction between«."),
            ("The / Many / Some", "Določilo na začetku povedi."),
            ("its / the", "Svojilni zaimek ali člen."),
            ("to", "»contributed to«."),
            ("but / yet / though", "»unskilled but well-paying«."),
            ("who", "»Black men, who …«."),
            ("it", "»found it difficult to …«."),
            ("on / of", "»on their own«."),
            ("at", "»at best«."),
            ("them", "Zaimek."),
            ("not / nevertheless", "»It is not surprising«."),
            ("up", "»bring up children«."),
            ("there", "»there is a strong consensus«."),
            ("for", "»access … for teenagers«."),
            ("of", "»unheard of«."),
        ], "gf"),
        SKOK,
        HIMBA,
    ],
    2: POLA2,
    3: [
        {**PIS("Letter", """You are a fourth year student and the leader of a group of students involved in the Socrates project "European citizenship strengthens national identity". A two week meeting of students and their mentors has been suggested for mid June, but you find the date inconvenient.
Write a letter of about 100–120 words to the main co-ordinator in which you:""", [
            "explain why June is not suitable for your group of students and propose a new date;",
            "suggest some free time activities for participants.",
        ], "100–120", [
            "## Zgradba pisma",
            ("Your address top right, date, the co-ordinator's address on the left.", "Oblika pisma: oba naslova, datum, nagovor, pozdrav, ime in podpis."),
            ("Unfortunately, mid June is not suitable for us because we are taking our final exams (matura).", "1. alineja: zakaj junij ni primeren."),
            ("Could we meet in the first two weeks of September instead?", "1. alineja: nov datum."),
            ("In our free time we could go hiking, organise a sports day and visit Ljubljana.", "2. alineja: prostočasne dejavnosti. Brez ene iztočnice največ 3 točke."),
            ("Yours sincerely, D. Novak", ""),
        ], "Pismo koordinatorju z razlogom za drug datum in predlogi za prosti čas; 100–120 besed.",
            glava="Prešernova 5\n1530 Srednja vas\nSlovenija\n\n5th June 2004\n\nMagnus Olafson\nRasunda Skola\nStrakvagen 11, Solna\nStockholm\nSweden\n\nDear Mr Olafson,"), "tocke": 18},
        ESEJ(ESEJ_TEME, "220–250", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 220–250 besed."),
    ],
}

VR = {
    1: [
        ASTRONAVTI,
        GAPS("It's thirsty work but someone's got to do it", None, {
            "A": "\"Well, Freud would have had something to say about that,\" I suggested, as the two women left to set up camp further along the gorge.",
            "B": "That small problem had for years deterred walkers from invading the Red Centre.",
            "C": "But right now, it was still clear and only slightly salty.",
            "D": "But a long walk, something taking a week or more, simply wasn't possible.",
            "E": "Desert is really the wrong word to apply to Australia's Red Centre.",
            "F": "In the mid-Nineties, the Northern Territory's Parks & Wildlife Commission decided to solve that problem.",
            "G": "The other is that the road out to the west from Alice Springs also runs parallel to the walk and the mountains.",
            "H": "At others, they'd set up water tanks which would be regularly replenished.",
            "I": "\"And it was a woman and she was walking by herself.\"",
            "J": "The first and last sections of the walk are spectacular.",
            "K": "A few minutes later, they repeated the performance, and went whizzing past quickly – like bright green bullets.",
        }, [
            ("C", "Vodnjak se bo izsušil; zdaj je voda še čista."),
            ("I", "Zadnja pohodnica; nato »women walking alone … not that surprising«."),
            ("A", "Kača po prihodu dveh žensk: šala o Freudu."),
            ("B", "Žeja je pohodnike leta odvračala od osrednje Avstralije."),
            ("D", "Krajši izleti so možni; dolg pohod pa ne brez načrtovanja."),
            ("F", "Rešitev problema: komisija je zarisala 12-etapno pot."),
            ("H", "Nekatere etape pri vodnjakih, drugje rezervoarji."),
            ("E", "»anybody who thinks a desert is just sand …«."),
            ("G", "»One is … The other is …«: dva razloga za varnost."),
        ], "K", "sentences", odvecnih=1),
        VETER,
        GF("Does the World Need GM Foods?", None, [
            ("in", "primer: in"),
            ("what / something", "»what you might call«."),
            ("way", "»find a way to …«."),
            ("happened / occurred", "»That has now happened«."),
            ("land / soil / plot / surface / space", "»more food on less land«."),
            ("but", "»not just relevant but imperative«."),
            ("and / or", "Priredje."),
            ("by", "»increase … by at least 50 percent«."),
            ("into", "»segment the market into«."),
            ("makes", "»It makes economic sense«."),
            ("sell / export", "»where we can sell our products«."),
            ("profit", "»make a profit«."),
            ("in(to)", "»put genes into the sweet potato«."),
            ("just / simply / actually / certainly / obviously", "Prislov."),
            ("with", "»With scientists from Kenya«."),
            ("to", "»resistance to«."),
            ("that / which", "Oziralni zaimek."),
            ("it", "Zaimek."),
            ("themselves / out", "»try it out«."),
            ("like", "»programs like this«."),
            ("farmers", "»the farmers will have made enough money«."),
            ("able / ready", "»be able to run it«."),
            ("at", "»at market prices«."),
            ("enough", "»successful enough to become self-sustaining«."),
            ("any", "»with any of these programs«."),
            ("if / when", "Pogojni ali časovni veznik."),
        ], "gf"),
        SKOK,
        HIMBA,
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
