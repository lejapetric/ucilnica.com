# Angleščina, jesenski rok 2009 (M092-241-1-1/2/3 osnovna, M092-242-1-1/3 višja raven; pola 2 je skupna). Naloge RIC,
# rešitve po navodilih za ocenjevanje M092-241-1-4; razlage so naše. Izhodiščnih besedil in posnetkov ne objavljamo.
# Starejša zgradba izpita: pola 1 traja 80 minut in ima v delu B tri naloge, pola 3 OR ima vodeni spis (pismo, 17 točk).
LETO, ROK = 2009, "jesenski"
DATUM = "sreda, 26. avgust 2009"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m092-241-1-1/2010100109543505/?m=1285919675", 2: "https://www.ric.si/mma/m092-241-1-2/2010100109550399/?m=1285919703", 3: "https://www.ric.si/mma/m092-241-1-3/2010100109552653/?m=1285919827"},
    "VR": {1: "https://www.ric.si/mma/m092-242-1-1/2010100110013746/?m=1285920097", 2: "https://www.ric.si/mma/m092-241-1-2/2010100109550399/?m=1285919703", 3: "https://www.ric.si/mma/m092-242-1-3/2010100110021840/?m=1285920150"},
    "ocenjevanje": "https://www.ric.si/mma/m092-241-1-4/2010100109574969/?m=1285919869",
}
TOCKE = {("OR", 1): 57, ("OR", 2): 14, ("OR", 3): 37, ("VR", 1): 67, ("VR", 2): 14, ("VR", 3): 45}
CAS = {("OR", 1): "80 minut (40 + 40)", ("VR", 1): "80 minut (40 + 40)", ("OR", 3): "90 minut (30 + 60)", ("VR", 3): "90 minut (40 + 50)"}
DELI = {("OR", 3): {"A": "A) VODENI SPIS", "B": "B) DALJŠI PISNI SESTAVEK"},
        ("VR", 3): {"A": "A) DALJŠI PISNI SESTAVEK", "B": "B) KNJIŽEVNOST – PISNI SESTAVEK"}}

VIRI = {
    "Has she really spent 19 years living rough in the jungle?": ("Adapted from an article in The Independent, 21 January 2007, by Ker Munthit and David Randall",
        "Članek o »ženski iz džungle« v Kambodži, ki naj bi bila izgubljena hči vaškega policista."),
    "At home in Venice: Bridge to the past": ("Adapted from an article in The Independent, 29 October 2006, by Francesco da Mosto",
        "Avtor opisuje življenje v Benetkah in zgodovino svoje družine. Deli povedi A–L so pod besedilom."),
    "In search of wolves in north-east Poland": ("Adapted from an article in The Independent, 24 February 2007, by Matt Carroll",
        "Avtor z vodnikom išče volkove v poljskih gozdovih. Povedi A–L so pod besedilom."),
    "Black and white and bred all over: why there is good news about giant pandas": ("Adapted from an article in The Independent, 20 June 2006, by Michael McCarthy",
        "Članek o novem štetju velikih pand z analizo DNK."),
    "Animal behaviour: Rogue elephants": ("Adapted from an article in The Independent, 12 October 2006, by Justin Huggler",
        "Avtor opisuje srečanja s sloni v Indiji in Šrilanki."),
    "Family shocked by return of the long-lost canoeist": ("Adapted from an article in The Guardian, 4 December 2007, by Matthew Weaver",
        "Članek o kanuistu, ki se je vrnil pet let po domnevni smrti. Glagoli v oklepajih so ob vrzelih."),
    "Head-banging Chinese snakes can predict earthquakes days in advance, say scientists": ("Adapted from an article in The Independent, 29 December 2006, by Clifford Coonan",
        "Članek o kačah, ki napovedujejo potrese. Besede v oklepajih so ob vrzelih."),
}

DZUNGLA = SA("Has she really spent 19 years living rough in the jungle?", None, [
    ("Why does Sal Lou keep the jungle woman in his house?", "She is his daughter.", "Družina trdi, da je njihova izgubljena hči. »To protect her« ni sprejeto."),
    ("What made the policeman believe he was related to the jungle woman?", "A scar on her arm.", "Brazgotina na roki kot pri izgubljeni hčeri. »On her shoulder« ni sprejeto."),
    ("What did the woman tell the villagers about her life?", "Nothing.", "Ne govori v nobenem razumljivem jeziku."),
    ("Why have some Vietnamese escaped to Cambodia?", "Religious persecution.", "Pripadniki hribovskih plemen bežijo pred verskim preganjanjem."),
    ("What doubts did her short hair arouse among the villagers?", "That she wasn't in the jungle.", "Po 19 letih v džungli bi imela zelo dolge lase."),
    ("Which disease could the woman have suffered from in the jungle?", "Malaria.", "»this is malarial country«."),
    ("How does she communicate?", "Sign language.", "Kaže na trebuh, ko je lačna."),
    ("Why did the woman come near the village?", "To get food.", "Kradla je hrano iz škatle za malico."),
    ("What could provide reliable evidence of the family tie?", "DNA samples.", "Uradniki bi radi primerjali DNK."),
    ("Who injured Sal's daughter before she disappeared?", "Her brother.", "Brat Rochom Khamphi: »I was the one who caused the injury.« »Her sister« ni sprejeto."),
], ("Who seems to be the attraction in Sal Lou's house?", "The \"jungle woman\"."))

KANUIST = GF("Family shocked by return of the long-lost canoeist", None, [
    ("turned", "primer: turned"),
    ("have drowned", "»was believed to have drowned«: dovršni nedoločnik za preteklo dejanje."),
    ("claiming", "Deležnik: prišel je na policijo in trdil, da je pogrešan."),
    ("was later found / was found later", "Trpnik v pretekliku: kanu so našli."),
    ("issued", "Trpni deležnik: izjava, ki jo je izdala policija."),
    ("spending", "»looking forward to« + -ing."),
    ("has been informed / was informed / is informed", "Trpnik: Anne so obvestili."),
    ("appreciate", "Sedanjik: »We appreciate that …«."),
    ("had experienced / has experienced / experienced / has been experiencing / is experiencing", "Družina je preživela travmatičen čas; sprejetih je več časov."),
    ("will be / is going to be", "Prihodnost: kdaj bo to."),
    ("to come", "»appealed to anyone … to come forward«."),
    ("knows", "Sedanjik, ednina: »if anyone really knows«."),
    ("to be left", "Trpni nedoločnik: »too strong for things to be left there«."),
], "vb")

KACE = GF("Head-banging Chinese snakes can predict earthquakes days in advance, say scientists", None, [
    ("destructive", "primer: destructive"),
    ("tendency", "»the tendency of snakes to launch themselves«."),
    ("sensitive", "»the most sensitive to earthquakes«."),
    ("respond", "Glagol: »They respond by behaving erratically«."),
    ("(un)natural", "Pridevnik pred »behaviour«; po smislu »unnatural«."),
    ("abnormally", "Prislov: »behave abnormally«."),
    ("south(ern)", "»southern Taiwan«."),
    ("activity / activities", "»seismic activity«."),
    ("economic", "»economic boom«."),
    ("information", "»access information on the internet«."),
    ("traditional", "»traditional medicine«."),
], "wf")

LEOPARD = REC("Eye of the Leopard", "You will hear a recording about a film on leopards.", None)
PILOTI = REC("Bush pilots", "You will hear a programme about bush pilots in Alaska.", None)
POLA2 = [
    TF(LEOPARD, [
        ("The Jouberts devoted their entire life to the research of leopards.", "F", "25 let sta delala z levi, leoparde sta prihranila za pozneje."),
        ("Leopards live in groups.", "F", "»Leopards are solitary«."),
        ("The challenge for the Jouberts' film was leopards' disguising nature.", "T", "Tako dobro so zamaskirani, da jih je težko že najti."),
        ("The Jouberts spotted a leopard with her cub soon after landing.", "T", "»on day one we stumbled across a female and a little eight-day old cub«."),
        ("The Jouberts filmed the leopard mother on her hunting trips.", "F", "Ko je mati šla na lov, sta ostala pri mladiču."),
        ("The cub felt endangered in the Jouberts' presence.", "F", "Nikoli je nista prestrašila; sprejela ju je."),
        ("Filming the leopards left evident traces on the Jouberts.", "T", "Izkušnja je bila »life changing«."),
    ], ("Eye of the Leopard is a film on adult leopards.", "F")),
    LNOTE(PILOTI, [
        ("What do unpredictable air-currents force the pilots to do?", "Land anywhere.", "Biti pripravljen pristati kjer koli."),
        ("How does the pilot start the engine?", "By hand.", "Letalo nima električnega sistema."),
        ("What do the balloon tyres prevent?", "Damage when landing.", "Blažijo udarce, ki bi uničili podvozje. »Protecting the plane« ni sprejeto."),
        ("Which pilots can land on glaciers?", "Experienced pilots.", "»requires years of experience«. »The best pilots« ni sprejeto."),
        ("Why does the pilot like his job?", "It's rewarding.", "Nikoli se ne dolgočasi. »Likes to fly« ni sprejeto."),
        ("Why are there so many private pilots in Alaska?", "There are few roads.", "»roads are few and far between«."),
        ("What do the pilots do besides providing transport?", "Rescue people.", "Reševalna eskadrilja rešuje ljudi v težavah."),
    ], ("What do people in Alaska depend on?", "Bravery of bush pilots.")),
]

ESEJ_TEME = ["The society that does not look after its old people has no future", "Rules are meant to be broken"]
ESEJ_KORAKI = [
    "## Načrt",
    ("Uvod: preoblikuj trditev in povej stališče.", "How far do you agree."),
    ("1. naslov: skrb za starejše in prihodnost družbe, ki jih zanemarja.", "Samo položaj starejših ni dovolj; poveži ga s prihodnostjo družbe."),
    ("2. naslov: pravila in kršenje ali nekršenje pravil.", "Primerjava preteklosti in sedanjosti je lahko le podkrepitev."),
    ("Sklep: stališče z drugimi besedami.", ""),
]

OR = {
    1: [
        DZUNGLA,
        GAPS("At home in Venice: Bridge to the past", None, {
            "A": "the building also had to function as an office, a factory and a residence",
            "B": "so I teach my three children how to navigate in both",
            "C": "but you will also see local people going about their daily lives",
            "D": "flooding seemed to be less frequent",
            "E": "but even foreigners who live in Venice are helping",
            "F": "several were high-level officers of the republic",
            "G": "I feel very much part of the place",
            "H": "because in the lagoon you are surrounded by it",
            "I": "I would come across his writing in pencil along the margins",
            "J": "who were silk merchants from Bergamo",
            "K": "by chance they discovered the Cape Verde Islands",
            "L": "and studied architecture at the university here",
        }, [
            ("G", "Ker se je rodil in odraščal v Benetkah, se počuti del mesta."),
            ("D", "Kot deček je bilo poplav manj; zdaj je ulica pogosto pod vodo."),
            ("J", "Oziralni stavek o družini Muti: trgovci s svilo."),
            ("I", "Dedek je bil direktor arhiva: na robovih dokumentov je našel njegove zapiske; »I met him in those documents«."),
            ("A", "»On the one hand … but on the other hand«: hiša je bila tudi pisarna, tovarna in dom."),
            ("F", "»Although we have never had a doge …«: več prednikov je bilo visokih uradnikov."),
            ("K", "Ladja je v nevihti izgubila smer in po naključju so odkrili Zelenortske otoke."),
            ("C", "»You will see tourists there, but …«: tudi domačine."),
            ("B", "Ima motorni in veslaški čoln, otroke uči voziti oba."),
            ("H", "Otoki povežejo otroke z naravo, ker so v laguni obkroženi z njo."),
        ], "L", odvecnih=1),
        GF("Black and white and bred all over: why there is good news about giant pandas", None, [
            ("be", "primer: be"),
            ("that / proving", "»new evidence that there may be …«."),
            ("it", "»has made it possible«."),
            ("there", "»there may be as many as 3,000«."),
            ("than", "»less than 1,600«."),
            ("on / upon", "»dependent on bamboo«."),
            ("to", "»led WWF to choose«."),
            ("a", "»a joint team«."),
            ("which", "Oziralni zaimek za rezervat."),
            ("and", "»analysed … and found«."),
            ("between / regarding", "»the difference between the two surveys«."),
            ("one / survey / study / research / count", "»the earlier one/survey must have been an underestimate«."),
            ("but / though / although", "»good but clearly inaccurate«."),
            ("not", "»we must not be too happy«."),
            ("few", "»a few thousand individuals«."),
            ("were", "Drugi pogojnik: »If there were only 3,000 humans«; »was« ni sprejeto."),
        ], "gf"),
        KANUIST,
        KACE,
    ],
    2: POLA2,
    3: [
        {**PIS("Letter", """The BBC has produced a documentary about Slovenia which you have seen. Write a letter of 100–120 words to their documentary department in which you:""", [
            "express your opinion about the programme and",
            "suggest a famous person from Slovenia they should make a further documentary about, and explain why.",
        ], "100–120", [
            "## Zgradba pisma",
            ("Your address top right, date, recipient's address on the left.", "Oblika pisma: oba naslova, datum, nagovor, pozdrav, ime in podpis."),
            ("I am writing about your recent documentary on Slovenia.", "Namen."),
            ("I found it informative, although it focused too much on Ljubljana.", "1. alineja: mnenje o oddaji."),
            ("I would suggest a documentary about the climber Tomaž Humar, because …", "2. alineja: osebo poimenuj in utemelji. Brez imena ne dobiš vseh točk; ne prijavljaj se za službo."),
            ("I look forward to your reply. Yours faithfully, Dominik(a) Novak", "Formalni zaključek."),
        ], "Pismo z obliko, mnenjem o dokumentarcu in poimenovanim znanim Slovencem z utemeljitvijo; 100–120 besed.",
            glava="Prešernova 5\n1530 Srednja vas\nSlovenija\n\n26th August 2009\n\nDocumentary Department\nBritish Broadcasting Corporation\n35C Marylebone High Street\nLondon W1U 4QA\nGreat Britain\n\nDear Sir or Madam,"), "tocke": 17},
        ESEJ(ESEJ_TEME, "220–250", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 220–250 besed."),
    ],
}

VR = {
    1: [
        DZUNGLA,
        GAPS("In search of wolves in north-east Poland", None, {
            "A": "Indeed, it's home to many other species that are all but extinct elsewhere in this continent including beavers, bison, elk and even lynx.",
            "B": "The sound of branches creaking in the wind was making me nervous enough already.",
            "C": "Without warning the alpha male was up on his feet.",
            "D": "After less than an hour Artur struck gold, in the form of a paw print.",
            "E": "I had arranged to meet Artur in the town of Hajnowka, which lies on the edge of Bialowieza forest.",
            "F": "Thankfully, however, wolf-hunting is now banned in Poland and the numbers are climbing again.",
            "G": "Spotting one can be a bit of a needle and haystack job, unless you're accompanied by someone with Artur's know-how.",
            "H": "I'm struck by the similarity to a domestic dog.",
            "I": "While I tried (breathlessly) to keep up, Artur told me some signs to look out for.",
            "J": "Further on, the trail became even warmer.",
            "K": "\"You need to spend time, work hard and have a bit of luck.\"",
            "L": "I strain my eyes through the murky grey light of the forest, in order to get a better glimpse.",
        }, [
            ("H", "Podobnost s psom; »I expect to see his owner come strolling« s palico."),
            ("E", "Dogovorjeno srečanje z Arturjem; »Pulling up at our rendezvous point, I spotted him«."),
            ("A", "Eden redkih krajev z volkovi; »Indeed« doda še druge vrste."),
            ("F", "Volkovi so skoraj izginili, zdaj je lov prepovedan in jih je več."),
            ("G", "Le nekaj tropov na ogromnem območju: igla v senu, razen z Arturjem; »The man has four degrees«."),
            ("K", "Nadaljevanje Arturjevega navedka: čas, trud in sreča."),
            ("I", "Artur mu pove znake; sledi navedek o odtisih in iztrebkih."),
            ("B", "Ponoči ni hotel v gozd, že škripanje vej ga je vznemirjalo."),
            ("D", "V Biebrzi so hitro našli odtis; »There are more heading off over there«."),
            ("J", "Okostje plena: sled je bila vse bolj »topla«; »They must be close«."),
        ], "L", "sentences", odvecnih=1),
        GF("Animal behaviour: Rogue elephants", None, [
            ("on", "primer: on holiday"),
            ("traffic", "»a traffic jam«."),
            ("time", "»The first time I saw«."),
            ("something / one", "»we noticed something blocking the road«."),
            ("could", "»all we could see«."),
            ("size / magnitude", "»about the size of a cow«."),
            ("move / budge / yield / stop / respond", "»the shape didn't move«."),
            ("what", "»we saw what it was«."),
            ("both / different / two / opposite", "»from both directions«."),
            ("it / him", "»we would have killed it«."),
            ("them / elephants", "»we saw them all around us«."),
            ("waiting / trying", "»waiting patiently to cross«."),
            ("that / which", "Oziralni zaimek za vas."),
            ("told", "»The villagers told us«."),
            ("his / its", "»on his own«."),
            ("through / off", "»cut through the migration route«."),
            ("not / hardly", "»were not happy«."),
            ("on", "»on the way back«."),
            ("were", "»Military convoys were coming under attack«."),
            ("but", "Kontrast: »but we weren't expecting«."),
            ("let", "»let us pass«."),
            ("made", "»what had made the elephant nervous«."),
            ("set", "»set fire to«."),
            ("man / human / I", "»The elephant was not the aggressor here: man was.«"),
            ("on", "»attacks on humans«."),
            ("as", "»as a result of«."),
        ], "gf"),
        KANUIST,
        KACE,
    ],
    2: POLA2,
    3: [
        ESEJ(ESEJ_TEME, "180–220", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 180–220 besed."),
        LIT("Compare and explain Christopher's attitude towards the people he knows and his attitude towards strangers.", "Mark Haddon: The Curious Incident of the Dog in the Night-Time", "220–250", [
            "## Načrt eseja",
            ("Teza: znanim ljudem Christopher bolj zaupa, neznanci ga plašijo.", "Primerjaj oba odnosa; enostranski opis prinese največ 5 točk."),
            ("Znani: Siobhan, oče, mati, gospa Alexander; kako se zaupanje spreminja.", "Opiši odnos, ne le osebe (sicer največ 4 točke)."),
            ("Neznanci: postaja, policist, vlak, London; zakaj se jih boji.", "Prizori + razlaga."),
            ("Sklep: primerjava in razlaga razlik.", "Brez splošnega pisanja o Haddonu."),
        ], "Esej, ki primerja Christopherjev odnos do znanih ljudi in neznancev ter ga razloži; 220–250 besed."),
    ],
}
