# Angleščina, jesenski rok 2018 (M182-241-1-1/2/3 osnovna, M182-242-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M182-241-1-4; razlage so naše. Izhodiščnih besedil in posnetkov ne objavljamo.
LETO, ROK = 2018, "jesenski"
DATUM = "sobota, 25. avgust 2018"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m182-241-1-1/2019041007455453/?m=1554875154", 2: "https://www.ric.si/mma/m182-241-1-2/2019041007455514/?m=1554875155", 3: "https://www.ric.si/mma/m182-241-1-3/2019041007455649/?m=1554875156"},
    "VR": {1: "https://www.ric.si/mma/m182-242-1-1/2019041007460267/?m=1554875162", 2: "https://www.ric.si/mma/m182-242-1-2/2019041007460397/?m=1554875163", 3: "https://www.ric.si/mma/m182-242-1-3/2019041007460484/?m=1554875164"},
    "ocenjevanje": "https://www.ric.si/mma/m182-241-1-4/2019041007455745/?m=1554875157",
}
TOCKE = {("OR", 1): 48, ("OR", 2): 17, ("OR", 3): 40, ("VR", 1): 48, ("VR", 2): 15, ("VR", 3): 45}

VIRI = {
    "Sacred trees and deserted beaches: Holidaying in the Casamance, Senegal’s 1970s tourist hub": ("Adapted from an article in The Independent, 25 October 2016, by Darren Loucaides",
        "Potopis po senegalski pokrajini Casamance: eko-koča v Abeneju, sveto drevo, Ziguinchor in Oussouye."),
    "Great toys": ("Adapted from http://content.time.com",
        "Pet kratkih opisov igrač (A–E): barve za slikanje s prsti, Slinky, Silly Putty, milni mehurčki in punčke Cabbage Patch Kids."),
    "My swimming odyssey: ‘It felt like a last chance to prove what I was capable of’": ("Adapted from an article in The Guardian, 6 January 2017, by Alexandra Heminsley",
        "Osebna zgodba avtorice, ki se je naučila plavati in odplavala na Itako."),
    "What it means to have a child with selective mutism": ("Adapted from an article in The Telegraph, 26 October 2015, by India Sturgis",
        "Članek o deklici s selektivnim mutizmom in o motnji. Besede v oklepajih so ob vrzelih."),
    "‘Thank you for coming back to Japan’": ("Adapted from an article in The Independent, 6 August 2011, by Adrian Mourby",
        "Potopis s križarjenja po Japonskem morju po potresu leta 2011: Aomori, samuraj, festival Nebuta in čajnica v Kanazawi."),
    "Book reviews": ("Adapted from http://www.barnesandnoble.com/blog/teen/the-best-young-adult-books-of-2016",
        "Šest kratkih recenzij mladinskih romanov (A–F)."),
    "The Churchill-Fleming Non-Connection": ("Adapted from an article in www.albertjackchat.com",
        "Članek o izmišljeni zgodbi, da sta Fleming in njegov oče rešila Churchillu življenje."),
    "Tories’ failure to halt ivory trade ‘risks extinction of elephants’": ("Adapted from an article in The Observer, 27 August 2016, by Jamie Doward",
        "Članek o britanski trgovini s slonovino. Besede v oklepajih so ob vrzelih."),
}

CLIMER = REC("Naomi Climer", "You will hear an interview with Naomi Climer, an engineer.", None)
BLACK = REC("Pauline Black", "You will hear Pauline Black talking about her youth.", None)
BLACK_POSTAVKE = [
    ("Why did Pauline consider other in-betweeners luckier?", "They were not biracial / were white.", "»being bi-racial made for even more difficulties«."),
    ("What did Pauline’s hometown Romford become a part of?", "Greater London.", "»bent on transforming itself into Greater London«."),
    ("What fact did Pauline’s parents pay little attention to in her upbringing?", "Her Nigerian heritage.", "»saw no advantage in discovering anything about my Nigerian heritage«."),
    ("During which event were black and white Americans united in the mid-Sixties?", "The Selma to Montgomery marches.", "»People of all colours had marched in Selma to Montgomery«."),
    ("What was the attitude of Pauline’s family to the events in the USA?", "They ignored them.", "»None of my family ever discussed these nightly horrors«."),
    ("What did the cooperation between Pauline’s school and the local library result in?", "A reading list.", "»to produce a literary reading list«."),
    ("What experience did Pauline lack to identify herself with classical romantic characters?", "Dating.", "Fantje je niso hoteli povabiti na zmenek."),
    ("Dissatisfied with the works she had read, what did Pauline turn to?", "American literature.", "»I turned to the American literature on the list«; odgovor ima lahko tudi obe deli, a največ pet besed."),
]
BLACK_PRIMER = ("Which age marks Pauline’s transition to adolescence?", "Unlucky 13.")

OR = {
    1: [
        SA("Sacred trees and deserted beaches: Holidaying in the Casamance, Senegal’s 1970s tourist hub", None, [
            ("What has contributed to the huge population of frogs?", "Recent rain / vast ponds.", "»Spawned in vast ponds left by the recent rains«."),
            ("What does the author point out about the Casamance night sky?", "Stars.", "»a jaw-dropping canopy of stars«. Samo »darkness« ni sprejemljivo."),
            ("According to Simon, what distinguishes a night out in the Casamance from the one in London?", "Safety.", "»you’ve more to worry about on a night out in London«."),
            ("How has Simon responded to the increase in tourism in the region?", "He has built huts / a resort.", "Dodal je koče za goste in odprl Little Baobab."),
            ("Why are the locals interested in the Abene festival?", "Traditions are important to them.", "Etnične skupine pokažejo tradicionalno glasbo in ples."),
            ("Which practice demonstrates the superstitiousness of the locals?", "Wearing gris-gris / bracelets.", "Ogrlice in zapestnice »that ward off evil«."),
            ("What symbolises the co-existence of different beliefs?", "A sacred tree / six trees growing together.", "»The different trees grow together. Senegal is the same«."),
            ("Why did the author need to reward himself with a relaxing night in a hotel?", "Because of the uncomfortable journey.", "Dve uri stisnjen s šestimi potniki pri skoraj 100-odstotni vlagi."),
            ("What proof of human presence does a traveller to Oussouye come across in the jungle?", "Roofs of mud huts.", "»The roofs of mud huts can be glimpsed through the thick vegetation«."),
            ("Which material enables the locals to earn money?", "Wood.", "Vasi zaslužijo z rezbarijami. »Tree« ni sprejemljivo."),
            ("How is the religious belief reflected in local architecture?", "Altars (with animal horns).", "Na hišah so oltarji, okrašeni s školjkami, nad njimi živalski rogovi."),
        ], ("What is surprising about the sounds produced by frogs?", "They sound like people yelling.")),
        MATCH("Great toys", None, {
            "A": ("Finger Paint", ""), "B": ("Slinky", ""), "C": ("Silly Putty", ""), "D": ("Bubble Solution", ""), "E": ("Cabbage Patch Kids", ""),
        }, [
            ("The toy encourages children to explore their identity.", "A", "»a Perfect Medium for Self-Expression«."),
            ("The launch of the new toy was well-timed.", "B / C", "Slinky v božičnem nakupovanju, Silly Putty blizu velike noči."),
            ("The launch of the new toy was well-timed.", "C / B", "Glej prejšnjo postavko: odgovora sta lahko v poljubnem vrstnem redu."),
            ("The toy consists of two separable components.", "D", "Raztopina in paličica (»paired with wands«)."),
            ("A part of the toy has an unnatural shape.", "E", "»a doll with an unusual, disproportionally big head«."),
            ("The toy is now used as a modern substitute for a traditional custom.", "D", "Na porokah namesto metanja riža."),
            ("The success of the toy can also be attributed to its media coverage.", "C / E", "Članek v New Yorkerju; nastop v oddaji Real People."),
            ("The success of the toy can also be attributed to its media coverage.", "E / C", "Glej prejšnjo postavko."),
            ("The origin of the toy dates centuries back.", "D", "Flamski slikarji v 17. stoletju že upodabljajo otroke z mehurčki."),
        ], [("The toy was originally meant for therapeutic purposes.", "A"), ("The toy was invented by chance.", "B / C")]),
        GF("My swimming odyssey: ‘It felt like a last chance to prove what I was capable of’", None, [
            ("have", "primer: It may have been"),
            ("to", "»be up to something«: biti kos nečemu."),
            ("the", "»the island home of Greek hero Odysseus«."),
            ("it", "»Legend has it that …«: ustaljena zveza."),
            ("had", "Predpreteklik: vezenino je dokončala čez dan."),
            ("would / could / might", "Odvisni govor: obljubila je, da se bo poročila."),
            ("most / few / many", "»one of the most rewarding experiences«."),
            ("where", "Oziralni prislov za kraj: Lefkada."),
            ("what / all", "»to see what I was capable of«."),
            ("with", "»heavy with heat«."),
            ("ourselves", "Povratni zaimek: predstavili smo se."),
            ("a / one / some", "»They may as well have been a different species«."),
            ("no", "»made no effort whatsoever«."),
            ("be / get", "»we would be briefed«: trpnik."),
            ("much / even / also", "»potentially much harder work«: okrepi primernik."),
            ("off / from", "»jumping off a boat«."),
        ], "gf"),
        GF("What it means to have a child with selective mutism", None, [
            ("quieten", "primer: quieten down"),
            ("inability", "ABILITY → nikalni samostalnik."),
            ("consistently", "CONSISTENT → prislov ob »remain silent«."),
            ("intervention", "INTERVENE → samostalnik po »early«."),
            ("shyness", "SHY → samostalnik: »seen as shyness«."),
            ("advisor / adviser", "ADVISE → oseba: »the national adviser«."),
            ("choice", "CHOOSE → samostalnik po »with«."),
            ("discomfort", "COMFORT → nikalni samostalnik: »in awful discomfort«."),
            ("genetic", "GENE → pridevnik v naštevanju dejavnikov."),
            ("achiever", "ACHIEVE → oseba: »a silent achiever«."),
            ("naturally", "NATURAL → prislov pred pridevnikom »anxious«."),
            ("infections", "INFECT → samostalnik: »chest and ear infections«."),
            ("assistant", "ASSIST → oseba: »a teaching assistant«."),
            ("suicidal", "SUICIDE → pridevnik: »suicidal thoughts«."),
        ], "wf"),
    ],
    2: [
        TF(CLIMER, [
            ("The British public perceives an engineer’s job in the same way as Naomi.", "F", "Javnost vidi »oily, messy« delo, ona pa »creative, incredible career«."),
            ("Initially, Naomi wanted a career in music.", "T", "»I wanted to be a cellist in an orchestra«."),
            ("Naomi and her father fully agreed on her choice of studies.", "F", "Oče je hotel, da postane inženirka; študirala je kemijo »much to his irritation«."),
            ("Naomi’s first job was a result of careful planning.", "F", "»I kind of fell into engineering«."),
            ("At the time, the BBC were looking for professionals from different fields.", "T", "Iskali so diplomante, ki niso inženirji, za bolj raznoliko ekipo."),
            ("In her job interview, Naomi also had to prove that she was able to fix a car.", "F", "Sama je omenila, da je popravila svoj avto; dokazovati ni bilo treba."),
            ("Naomi is familiar with the building where the interview is taking place.", "T", "»I started my career in this very building«."),
            ("In her first job, Naomi often played tricks on her co-workers.", "F", "Šale so bile na njen račun: mislili so, da je ona šala."),
            ("At an independent radio station, Naomi had a variety of tasks.", "T", "»I was doing everything from designing studios … to traffic reporter«."),
        ], ("The show host changes the name of the programme.", "T")),
        LNOTE(BLACK, BLACK_POSTAVKE, BLACK_PRIMER),
    ],
    3: [
        PIS("Article", """The Open University in London has conducted a survey on moral values which are appreciated among young adults across the world. According to the survey, the top values are: 1. being honest, 2. being respectful, 3. being tolerant, 4. being responsible, 5. having empathy, 6. …

Write an article of 120–150 words for the international journal Modern Societies. From the list above, choose two values which in your opinion are most important among your peers, and justify your choice.

Start your article with the heading The moral compass for my generation.""", [], "120–150", [
            "## Zgradba članka",
            ("Naslov: The moral compass for my generation.", "Naslov je predpisan."),
            ("Uvod: omeni raziskavo Open University in pritegni bralca z vprašanjem.", "Članek nagovarja bralce revije."),
            ("1. vrednota: npr. strpnost; razlog in primer iz šole ali družbenih omrežij.", "Utemelji izbiro."),
            ("2. vrednota: npr. empatija; razlog in primer.", "Utemelji izbiro."),
            ("Sklep: kaj to pove o tvoji generaciji.", "Živahen, a spoštljiv slog."),
        ], "Članek s predpisanim naslovom, uvodom, dvema utemeljenima vrednotama v odstavkih in sklepom; 120–150 besed."),
        ESEJ(["The best way to help the homeless is to give them money", "Self-motivation is key to success at school"], "220–250", [
            "## Načrt",
            ("Uvod: preoblikuj trditev in povej stališče.", "How far do you agree."),
            ("1. naslov: neposredna pomoč in dostojanstvo proti zavetiščem, delu, zdravljenju odvisnosti.", "Argument, protiargument, primer."),
            ("2. naslov: lastna volja in cilji proti vlogi učiteljev, staršev in okolja.", "Primeri prepričajo."),
            ("Sklep: stališče z drugimi besedami.", ""),
        ], "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 220–250 besed."),
    ],
}

VR = {
    1: [
        SA("‘Thank you for coming back to Japan’", None, [
            ("Why did the chief official of Aomori fail to meet the passengers?", "Not enough time to prepare / no notice.",
             "»Had we had more notice of your visit, our mayor would have come«."),
            ("How did the extreme natural phenomena affect the Sea of Japan cruise?", "They changed the itinerary.",
             "Po cunamiju so začeli v Otaruju, zaradi tajfuna pa so se vseeno ustavili v Aomoriju. Samo »Aomori« ali »stopover« ni dovolj natančno."),
            ("What spoilt the authenticity of the otherwise traditional character of the venue at the Seiryuu-ji Temple?", "Plastic chairs.",
             "»Sitting on white plastic chairs in the sun beneath a Dainichi Buddha«."),
            ("Which part of Hayakawa’s performance did the author find actually dangerous?", "Slipping the blade through fingers.",
             "»You would have to be very careful slipping that blade through your fingers«."),
            ("What is the main reason behind the procession of frightening floats?", "To wake up farmers.",
             "»to wake up the people of Aomori … so they get on with farming«."),
            ("What did the guides do to wrap up each visit?", "Interpretive sessions.", "»held interpretive sessions afterwards«."),
            ("What shows Hanako Baba’s willingness to cater for Western customers?", "Hiring geikos.", "Za goste je tisto jutro najela tri gejše."),
            ("When does recommending a new customer threaten the status of a regular customer at a tea house?", "The new customer does not pay.",
             "Če nov gost ne plača računa, priporočitelja uvrstijo na črni seznam."),
            ("Overall, why did the local people so warmly welcome and thank the Sea of Japan cruise?", "First tourists after the earthquake.",
             "Orion II je bila prva turistična ladja po potresu; prinesla je turizem nazaj."),
        ], ("What was in sharp contrast to the empty Aomori harbour?", "A welcoming crowd of people.")),
        MATCH("Book reviews", None, {
            "A": ("And I Darken by Kiersten White", ""), "B": ("The Lie Tree by Frances Hardinge", ""), "C": ("The Serpent King by Jeff Zentner", ""),
            "D": ("American Girls by Alison Umminger", ""), "E": ("Outrun the Moon by Stacey Lee", ""), "F": ("The Mystery of Hollow Places by Rebecca Podos", ""),
        }, [
            ("has feelings for a sibling which do not match her public image?", "A", "Kruta Lada nežno ljubi mlajšega brata."),
            ("has a troubled relationship with a parent?", "C / D", "Travis ima nasilnega očeta; Anna beži pred otročjo materjo."),
            ("has a troubled relationship with a parent?", "D / C", "Glej prejšnjo postavko: odgovora sta lahko v poljubnem vrstnem redu."),
            ("wants to leave the community because of people’s narrow-mindedness?", "C", "Lydia hoče po maturi oditi iz mesteca s »conservative expectations«."),
            ("finds refuge in a non-existent world?", "C", "Travis beži v svet svoje fantazijske serije."),
            ("provides an insight into a foreign system of beliefs?", "E", "»insights on Chinese folk philosophy, myth, and medicine«."),
            ("has learnt how to deal with deceitful people?", "A", "Vse življenje se uči krmariti v svetu spletk."),
            ("has the physical appearance which may be deceptive?", "B / C", "Faith je navzven dolgočasna; Travis je »a tough-looking gentle giant«."),
            ("has the physical appearance which may be deceptive?", "C / B", "Glej prejšnjo postavko."),
            ("does investigation for someone else?", "D", "Raziskuje Mansonova dekleta »at the behest of her sister’s … ex«."),
            ("uses their vast literary knowledge?", "F", "»draws on everything she has read«."),
        ], [("finds herself united with others after a major event?", "E"), ("has to deal with the loss of a father?", "B / F")]),
        GF("The Churchill-Fleming Non-Connection", None, [
            ("as", "primer: Charming as it is"),
            ("start", "»from start to finish«."),
            ("although / but / though / when / while / yet", "Dopustni veznik: zgodba kroži, čeprav je zlahka ovržena."),
            ("what", "»to track what is likely to be the first appearance«."),
            ("had", "Predpreteklik: »than he himself had endured«."),
            ("to", "Namen: »stepped out to greet the farmer«."),
            ("have", "»would have done«: pogojnik preteklosti."),
            ("you", "»I will make you a promise«."),
            ("like", "»If he is anything like his father«."),
            ("for", "»a chance for his son to escape«."),
            ("from", "»graduating from St Mary’s«."),
            ("was", "Trpnik: »He was later knighted«."),
            ("there", "»there are indications«."),
            ("rather", "»a bacterial rather than a viral infection«."),
            ("least / home", "»At least two newspapers«."),
            ("from / off", "»kept from the press«: prikrito pred tiskom."),
        ], "gf"),
        GF("Tories’ failure to halt ivory trade ‘risks extinction of elephants’", None, [
            ("broken", "primer: its broken promises"),
            ("campaigners", "CAMPAIGN → oseba v množini."),
            ("failure", "FAIL → samostalnik po »a«."),
            ("sales", "SELL → samostalnik: »ban ivory sales«."),
            ("illegal", "LEGAL → nikalni pridevnik: nezakonita trgovina."),
            ("existence", "EXIST → samostalnik po »The«."),
            ("outlaw", "LAW → glagol: prepovedati z zakonom."),
            ("variety", "VARY → »for a variety of reasons«."),
            ("economic", "ECONOMY → pridevnik »economic value«; »economical« (varčen) ni sprejemljivo."),
            ("weaken", "WEAK → glagol po »can really«."),
            ("symbolically", "SYMBOL → prislov pred pridevnikom »important«."),
            ("exceptions", "EXCEPT → samostalnik v množini (»such as …«)."),
            ("implementation", "IMPLEMENT → samostalnik po »the«."),
            ("iconic", "ICON → pridevnik po »the most«."),
        ], "wf"),
    ],
    2: [
        LMC(CLIMER, [
            ("In the UK, an engineer’s job is generally seen as", ["difficult and really British.", "ingenious and messy.", "dirty and manual."], "C",
             "»oily, messy, very physical role«. »Ingenious« je francoski koren besede, ne britanska predstava."),
            ("Naomi’s father suggested that she should", ["become a musician.", "study science.", "follow her heart."], "B",
             "Kdor je dober v naravoslovju in matematiki, naj to tudi uporabi."),
            ("Naomi did NOT", ["get any satisfaction from her studies.", "finish her studies with a degree.", "want to pursue her career as a chemist."], "C",
             "Kemijo je imela rada, a po diplomi: »That’s enough Chemistry«."),
            ("During her job interview, Naomi", ["proved her keenness for engineering.", "realised her career was in engineering.", "was asked to explain how to repair a car."], "A",
             "S primeri popravil je pokazala zanimanje za tehniko; da je to njen poklic, takrat še ni vedela."),
            ("Speaking of her BBC years, Naomi says that", ["being a female staff member was a disadvantage.", "she hardly ever received her colleagues’ approval.", "her mistakes were much talked about and exaggerated."], "C",
             "»every mistake … was absolutely amplified and discussed at tea break«."),
            ("As a new member on the team, Naomi", ["had to work night shifts.", "participated in practical jokes.", "was occasionally not taken seriously."], "C",
             "Ko je ponoči prišla popravljat studio, so mislili, da je ona šala."),
            ("Naomi liked working for an independent radio station, because her work", ["was more specialised.", "involved many different skills.", "enabled her to run big studios."], "B",
             "»everybody had to do a bit of everything«."),
        ], ("The interviewer changes the title of the programme because of", ["the topic of the interview.", "the interviewee’s wish.", "the BBC management."], "A")),
        LNOTE(BLACK, BLACK_POSTAVKE, BLACK_PRIMER),
    ],
    3: [
        PIS("Article", """You are a member of the school English debate club where members discuss controversial issues and exchange ideas. Last week you had a lively discussion about private and state schools in Slovenia stimulated by a quote “We are all equal and deserve a level playing field” by a renowned British playwright, Alan Bennett.

Write an article of 150–180 words for The International Debate Magazine. Choose one of the two headings that best reflects your opinion:
Private schools guarantee better education
OR
State schools guarantee better education""", [], "150–180", [
            "## Zgradba članka",
            ("Naslov: izberi enega od danih naslovov.", "Naslov je predpisan."),
            ("Uvod: debata v klubu in Bennettov citat.", "Mednarodnim bralcem razloži slovenske okoliščine (večina šol je javnih)."),
            ("Jedro: 2 odstavka z razlogi (enake možnosti, kakovost učiteljev, velikost razredov, šolnine).", "Mnenje utemelji s primeri."),
            ("Sklep: poziv ali vprašanje bralcem.", "Živahen, a spoštljiv slog."),
        ], "Članek z izbranim naslovom, uvodom, utemeljenim mnenjem v odstavkih in sklepom; 150–180 besed."),
        LIT("Discuss the role of Lord Goring for the development of the plot in Oscar Wilde’s An Ideal Husband.",
            "Oscar Wilde: An Ideal Husband", "250–300", [
            "## Načrt eseja",
            ("Teza: Goring, navidezni lahkoživec, je gonilo razpleta.", "Teza, brez obnove."),
            ("Svetuje Chilternu in Lady Chiltern; najde broško in z njo razkrinka Mrs Cheveley.", "Prizori + razlaga."),
            ("Reši zaplet s pismom Lady Chiltern in preoblikuje njen pogled na idealnega moža.", "Prizori + razlaga."),
            ("Sklep: brez Goringa bi se zgodba končala s propadom Chilternovih.", "Brez splošnega pisanja o Wildu."),
        ], "Esej o Goringovi vlogi v zapletu (nasveti, broška, pismo) s tezo, prizori in razlago; 250–300 besed, brez obnove."),
    ],
}
