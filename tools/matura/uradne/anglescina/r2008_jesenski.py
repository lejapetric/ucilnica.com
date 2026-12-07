# Angleščina, jesenski rok 2008 (M082-241-1-1/2/3 osnovna, M082-242-1-1/3 višja raven; pola 2 je skupna). Naloge RIC,
# rešitve po navodilih za ocenjevanje M082-241-1-4; razlage so naše. Izhodiščnih besedil in posnetkov ne objavljamo.
# Zgradba 2008: pola 1 ima v delu A tri naloge (kratki odgovori, povezovanje ali vstavljanje, TRUE/FALSE/NOT GIVEN),
# pola 3 OR ima vodeni spis (pismo, 18 točk).
LETO, ROK = 2008, "jesenski"
DATUM = "sreda, 27. avgust 2008"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m082-241-1-1/2009101509402890/?m=1255592428", 2: "https://www.ric.si/mma/m082-241-1-2/2009101509405232/?m=1255592452", 3: "https://www.ric.si/mma/m082-241-1-3/2009101509411835/?m=1255592478"},
    "VR": {1: "https://www.ric.si/mma/m082-242-1-1/2009101509421936/?m=1255592539", 2: "https://www.ric.si/mma/m082-241-1-2/2009101509405232/?m=1255592452", 3: "https://www.ric.si/mma/m082-242-1-3/2009101509424282/?m=1255592598"},
    "ocenjevanje": "https://www.ric.si/mma/m082-241-1-4/2009101509414436/?m=1255592504",
}
TOCKE = {("OR", 1): 62, ("OR", 2): 14, ("OR", 3): 38, ("VR", 1): 72, ("VR", 2): 14, ("VR", 3): 45}
CAS = {("OR", 1): "80 minut (40 + 40)", ("VR", 1): "80 minut (40 + 40)", ("OR", 3): "90 minut (30 + 60)", ("VR", 3): "90 minut (40 + 50)"}
DELI = {("OR", 3): {"A": "A) VODENI SPIS", "B": "B) DALJŠI PISNI SESTAVEK"},
        ("VR", 3): {"A": "A) DALJŠI PISNI SESTAVEK", "B": "B) KNJIŽEVNOST – PISNI SESTAVEK"}}

VIRI = {
    "Matt Damon: A true Hollywood player": ("Adapted from an article in The Independent, 4 October 2006, by Gill Pringle",
        "Članek o tem, kako se je Matt Damon pripravljal na vlogo v filmu The Departed."),
    "Humans and bears: not so different after all": ("Adapted from an article in The Independent, 25 May 2006, by Sanjida O'Connell",
        "Članek o Charlieju Russellu, ki je na Kamčatki živel z medvedi. Odstavki so označeni s črkami A–H."),
    "The real Wolfgang": ("Adapted from an article in The Guardian, 13 July 2006, by András Schiff",
        "Pianist zagovarja Mozarta pred kritiki. Povedi A–K so pod besedilom."),
    "Montezuma's revenge: Cannibalism in the age of The Conquistadors": ("Adapted from an article in The Independent, 25 August 2006, by David Usborne",
        "Članek o odporu Aztekov proti španskim osvajalcem."),
    "Slovenia on collision course with Brussels over plan to cull bears": ("Adapted from an article in The Independent, 19 August 2006, by Stephen Castle",
        "Članek o sporu med Slovenijo in Evropsko komisijo zaradi odstrela medvedov."),
    "Boycott the dolphin parks": ("Adapted from an article in The Independent, 2 July 2006, by Jonathan Owen",
        "Članek o pozivu k bojkotu delfinarijev."),
    "From Robben Island to the red carpet": ("Adapted from an article in The Observer, 5 November 2006, by Andrew Meldrum",
        "Članek o južnoafriškem borcu proti apartheidu, o katerem so posneli film. Glagoli v oklepajih so ob vrzelih."),
    "Key to ancestry: The true father of Ireland": ("Adapted from an article in The Independent, 19 January 2006, by David McKittrick",
        "Članek o irskem kralju Niallu, ki ima milijone potomcev. Besede v oklepajih so ob vrzelih."),
}

DAMON = SA("Matt Damon: A true Hollywood player", None, [
    ("Who, besides himself, does he want to protect?", "His family.", "Je oče dveh hčera in ni hotel ogroziti družinskega življenja. »Relatives« ni sprejeto."),
    ("Why were there more policemen than usual involved in the raids?", "To protect him.", "Šli so z dvakrat več ljudmi kot običajno, zato ni bil v pravi nevarnosti."),
    ("What was his private experience with the police?", "He was stopped for speeding.", "Policija ga je ustavila zaradi prehitre vožnje."),
    ("Who will appear in the film besides actors?", "Real cops.", "»using some of the actual Boston cops from the real-life bust«."),
    ("Why does the film have a positive message?", "Violence doesn't pay off.", "Nasilje v filmu ni nagrajeno."),
    ("Whose script would he likely direct first?", "His own.", "»probably be something ultimately that I write«."),
    ("What can directing the first film be compared to?", "Having kids.", "»It's like having kids«."),
], ("Why was Matt Damon with the cops?", "To prepare for his role."))

AZTEKI = TFNG("Montezuma's revenge: Cannibalism in the age of The Conquistadors", [
    ("Traditional Aztec hospitality contributed to their defeat.", "T", "Cortezu je pomagala »misplaced Aztec kindness«."),
    ("Today the Mexicans still feel uneasy about these historic events.", "T", "Zgodba »lingering like an arrow in Mexico's national pride«."),
    ("The Aztecs were partly responsible for the loss of their own freedom.", "T", "Montezuma se ni boril in je Corteza sprejel kot gosta."),
    ("Cortez showed gratitude for Montezuma's hospitality.", "F", "»By way of thanks, Cortez put the king in prison«: ironija."),
    ("Foreigners might still have problems consuming Mexican food.", "T", "»Montezuma's revenge«: prebavne težave turistov."),
    ("Aztec warriors learnt how to ride horses from the Spaniards.", "NG", "Besedilo pove le, da so jih konji navdušili in prestrašili."),
    ("The Aztecs were misled by the invaders' complexion.", "T", "Mislili so, da je bledi Cortez vrnjeni »beli bog«."),
    ("The king's loss of freedom encouraged the Aztecs' uprising.", "T", "»Angry at the imprisonment of Montezuma … mounted a rebellion«."),
    ("The Aztecs drove the Spaniards out of their capital for good.", "F", "Španci so pobegnili, a naslednje leto mesto oblegali in zavzeli."),
], ("Cortez conquered the Aztec empire with a big army.", "F"))

CHAMUSSO = GF("From Robben Island to the red carpet", None, [
    ("runs", "primer: runs"),
    ("playing", "Deležnik: otroci, ki se igrajo."),
    ("had", "Preteklik: v New Yorku je imel svoj avto."),
    ("had just returned / was just returning", "Predpreteklik: ravno se je vrnil s turneje, ko so ga našli."),
    ("to turn", "»is set to turn«: bo verjetno spremenil."),
    ("fought / was fighting", "Preteklik: »First he fought …«."),
    ("enduring", "Po »despite« pride -ing."),
    ("was carried out", "Trpnik v pretekliku."),
    ("want", "Prvi pogojnik: »If you ever want to tell a story …, you must …«."),
    ("was wrongly suspected", "Trpnik; prislov pred deležnikom."),
    ("Outraged / Having been outraged", "Deležnik na začetku povedi: ogorčen zaradi zlorabe."),
    ("to destroy", "»a plan to destroy«."),
    ("involves", "Sedanjik: načrt, ki je osnova filma, vključuje …"),
], "vb")

NIALL = GF("Key to ancestry: The true father of Ireland", None, [
    ("geneticists", "primer: geneticists"),
    ("warrior / warlord", "Oseba: »a splendid quasi-mythical warrior«."),
    ("death", "»after his death«."),
    ("staggering", "Pridevnik pred »twenty per cent«."),
    ("Romans", "Narod, z veliko začetnico: »even the Romans«."),
    ("performance", "»Niall's performance is being hailed«."),
    ("proudly", "Prislov: »proudly describing themselves«."),
    ("traditional", "»a traditional link«."),
    ("discovery", "»its discovery of Niall's offspring«."),
    ("uniquely", "Prislov: »which uniquely is passed down«."),
    ("specific(ally)", "»a specific genetic fingerprint«."),
], "wf")

UREDNIK = REC("A Stylish Story", "You will hear an interview with an editor about a radio programme.", None)
UCITELJICA = REC("School teacher", "You will hear a recording about a school teacher.", None)
POLA2 = [
    TF(UREDNIK, [
        ("Changing the context influences the message of the story.", "T", "S spremembo konteksta in žanra spremeniš pomen povedanega."),
        ("The team used common methods when making this programme.", "F", "Oddaje v tem terminu preizkušajo bolj nenavadne pristope."),
        ("Their intention was only to entertain.", "F", "Za oddajo je bil resen namen."),
        ("Some listeners disapproved of the programme.", "T", "»sheer mental torture«, kot je zapisal poslušalec."),
        ("The repetitions of stories were unintentional.", "F", "»the repetition was absolutely deliberate«."),
        ("The story about the child and the dentist was chosen deliberately.", "T", "Izbrali so jo, ker je obisk zobozdravnika splošna izkušnja."),
        ("The team will continue with this programme.", "F", "»This was a one off.«"),
    ], ("The programme showed various approaches to presenting the same story.", "T")),
    LNOTE(UCITELJICA, [
        ("How many head-teachers were changed in ten years?", "Seven.", "»gone through seven head-teachers in ten years«."),
        ("What school did Jo attend?", "A girls' grammar school.", "Ni hodila v zasebno šolo."),
        ("Who did she listen to at a debate as a student?", "A BBC producer.", "Množina »producers« ni sprejeta."),
        ("According to Jo, how do people change with years?", "They get wiser.", "»I believe in getting older and wiser«."),
        ("How did the parents discipline the girls?", "By beating.", "Doma so jih tepli. Napačno zapisano »biting« ni sprejeto."),
        ("In Jo's opinion, what was a teacher's toughest problem?", "Motivating her students.", "Morala je ugotoviti, kaj jih bo motiviralo."),
        ("Who supervised Jo's work as a teacher?", "Nobody.", "»Nobody checked what I did.«"),
    ], ("When did Jo's concern about students' unequal chances start?", "In her fifties.")),
]

ESEJ_TEME = ["There is no place for values in the consumer society", "People who love animals are good to other people, too"]
ESEJ_KORAKI = [
    "## Načrt",
    ("Uvod: preoblikuj trditev in povej stališče.", "How far do you agree."),
    ("1. naslov: poveži potrošništvo in vrednote.", "Samo o enem delu naslova pomeni 0 točk za vsebino; bežna omemba drugega 1 točko."),
    ("2. naslov: poveži ljubezen do živali in odnos do ljudi.", "Samo o živalih ali hišnih ljubljenčkih pomeni 0 točk za vsebino."),
    ("Sklep: stališče z drugimi besedami.", ""),
]

OR = {
    1: [
        DAMON,
        MATCH("Humans and bears: not so different after all", None, {
            k: (f"Paragraph {k}", "") for k in "ABCDEFGH"
        }, [
            ("Cannibalism occurs among bears.", "H", "»Males will kill and eat cubs«."),
            ("Russell wanted to disprove the theories about bears' behaviour.", "D", "Hotel je pokazati, da sta predstavi o nevarnih in nepredvidljivih medvedih napačni."),
            ("At least one bear mum trusted Russell.", "G", "Medvedka mu je pustila mladiče v varstvo."),
            ("Illegal hunting interfered with Russell's project.", "D", "Divji lovci so začeli loviti medvede."),
            ("Russell's perception of bears changed completely.", "B", "Iz zgodb so bili krvoločni, pri snemanju pa je videl miroljubno žival."),
            ("He got no support for his experiments in his country.", "C", "V ZDA nihče ne bi bil zadovoljen z njegovim poskusom."),
            ("The bears eventually learnt that people are fragile.", "F", "Postali so nežnejši, ko so odraščali."),
            ("The cubs picked out plants by instinct.", "E", "Sami so se hitro naučili, katere rastline so užitne."),
            ("His experiments were carried out far away from civilisation.", "C", "Kamčatka, eno zadnjih velikih divjin."),
        ], [("Official protection failed to work.", "A")]),
        AZTEKI,
        GF("Slovenia on collision course with Brussels over plan to cull bears", None, [
            ("to", "primer: to"),
            ("which", "Oziralni zaimek za Bruselj (ustanovo), z vejico; »who/that« ni sprejeto."),
            ("not", "»warning … not to go ahead«."),
            ("where", "»Germany, where a brown bear was shot«."),
            ("it", "»decided it posed a potential danger«."),
            ("be / get", "»the first wild bear to be sighted«."),
            ("its / the / their / now", "»its bears are strictly protected«."),
            ("with", "»go ahead with the cull«."),
            ("there", "»there were 400 to 700 animals«."),
            ("a", "»posing a nuisance«."),
            ("so", "»so vague that«."),
            ("is", "»the welfare … is not being monitored«."),
            ("to", "»little the Commission can do to stop«."),
            ("many", "»We have so many bears«."),
            ("was", "Trpnik: »where the fate of Bruno was followed closely«."),
            ("then / therefore / subsequently / afterwards", "Posledica: nato so ukazali odstrel."),
        ], "gf"),
        CHAMUSSO,
        NIALL,
    ],
    2: POLA2,
    3: [
        {**PIS("Letter", """You went to a meeting in Madrid and your luggage got lost. You have already returned home but your luggage has not been found yet.
Write a letter of 100–120 words to Ms Carmen Moreno, Director of the airport, in which you:""", [
            "describe the problems resulting from the loss and",
            "explain what you expect Ms Moreno to do.",
        ], "100–120", [
            "## Zgradba pisma",
            ("Your address top right, date, recipient's address on the left.", "Oblika pisma: oba naslova, datum, nagovor, pozdrav, ime in podpis."),
            ("I am writing to complain about my luggage, which was lost at Madrid airport on 10th August.", "Prtljago so izgubili na letališču; »I lost my luggage« prinese največ 4 točke za vsebino."),
            ("I had to buy new clothes and could not present my documents at the meeting.", "1. alineja: težave zaradi izgube."),
            ("I would expect you to find my suitcase and send it to me, and to cover the costs of …", "2. alineja: več kot ena poved o tem, kaj pričakuješ."),
            ("I look forward to hearing from you. Yours sincerely, Dominik(a) Novak", "Nagovor z imenom (Dear Ms Moreno), zato »Yours sincerely«."),
        ], "Pritožba z obliko pisma, opisom težav in razloženimi pričakovanji; 100–120 besed.",
            glava="Prešernova 5\n1530 Srednja vas\nSlovenija\n\n27th August 2008\n\nMs Carmen Moreno\nDirector\nAeropuerto Nacional\n14 Chamartín\nMadrid\nSpain\n\nDear Ms Moreno,"), "tocke": 18},
        ESEJ(ESEJ_TEME, "220–250", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 220–250 besed."),
    ],
}

VR = {
    1: [
        DAMON,
        GAPS("The real Wolfgang", None, {
            "A": "Try playing this to someone who is unfamiliar with it and ask them who the composer is.",
            "B": "He confessed that he didn't much care for Mozart.",
            "C": "It is a privilege to play his music in the very room where Mozart was born.",
            "D": "In those days nobody was interested in the music of the past.",
            "E": "After all, everybody loves Mozart.",
            "F": "It's good to enjoy the benefits of democracy, such as freedom of speech.",
            "G": "This was not always true, although he did possess the greatest possible facility.",
            "H": "Putting this list against that of a few detractors, whose side would you like to be on?",
            "I": "But they also do something else that others cannot begin to comprehend.",
            "J": "He realises with horror that he can no longer play it with natural innocence.",
            "K": "Mozart's popularity has reached new heights.",
        }, [
            ("E", "»So why does he need to be defended?« – »After all, everybody loves Mozart.« – »Really?«"),
            ("B", "Konec navedka: Iannucci je priznal, da mu Mozart ni všeč."),
            ("F", "Svoboda govora; »Let's remember the recent affair with the Danish cartoons«."),
            ("H", "Seznam Mozartovih občudovalcev proti nekaj kritikom."),
            ("I", "Veliki umetniki jedo in spijo kot mi, a počnejo še nekaj, česar drugi ne razumejo."),
            ("J", "Pri 18 odkrije zapletenost in ne more več igrati nedolžno; »Paradise lost«."),
            ("G", "Zmota, da je komponiral brez napora; ni bilo vedno tako."),
            ("D", "Bacha je odkril v knjižnici; takrat nihče ni maral stare glasbe; »The public only wanted the newest«."),
            ("A", "Zaigraj Eine Kleine Gigue in vprašaj, kdo je skladatelj; »There will be some strange guesses«."),
        ], "K", "sentences", odvecnih=1),
        AZTEKI,
        GF("Boycott the dolphin parks", None, [
            ("being", "primer: being"),
            ("in", "»in captivity«."),
            ("where", "»aquariums where dolphins are put on display«."),
            ("needs / requirements", "»the basic needs of dolphins«."),
            ("mental / emotional", "»physical and mental distress«."),
            ("than", "»higher … than their wild counterparts«."),
            ("their / dolphins'", "»their main way of seeing the world«."),
            ("and / or", "»see dolphins and swim with them«."),
            ("solve / resolve / overcome", "»helped to solve human dilemmas«."),
            ("for", "»calling for a boycott«."),
            ("what / everything", "»what I had been doing was wrong«."),
            ("back / released / out", "»getting dolphins back to the wild«."),
            ("show / performance / event", "»a captive dolphin show«."),
            ("these / those / such / captive / …", "»the misery of these animals«."),
            ("since", "»since the days of Flipper«."),
            ("There", "»There has been an explosion«."),
            ("single / trained / special / good / smart", "»a single one can generate $1m«."),
            ("Although / Though", "Dopustni veznik."),
            ("into", "»jumping into a confined area«."),
            ("an / the", "»an increased risk«."),
            ("which", "»pools in which their mammals are kept«."),
            ("has", "»a captive dolphin has access to«."),
            ("sea(s) / water(s) / ocean(s)", "»the open sea«."),
            ("who", "Oziralni zaimek za osebo."),
            ("interested", "»truly interested in dolphins«."),
            ("no", "»there is no evidence«."),
        ], "gf"),
        CHAMUSSO,
        NIALL,
    ],
    2: POLA2,
    3: [
        ESEJ(ESEJ_TEME, "180–220", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 180–220 besed."),
        LIT("Discuss Mother's way of solving problems in the book The Curious Incident of the Dog in the Night-Time.", "Mark Haddon: The Curious Incident of the Dog in the Night-Time", "220–250", [
            "## Načrt eseja",
            ("Teza: mati probleme rešuje z begom in impulzivno.", "V središču je mati; drugi junaki le toliko, kolikor pokažejo njen način."),
            ("Odhod z gospodom Shearsom, pisma Christopherju.", "Prizori + razlaga."),
            ("Ko pride Christopher: odide od Shearsa, se vrne v Swindon, poišče službo.", "Ne piši enako obširno o drugih junakih."),
            ("Sklep: ali se njen način spremeni.", "Brez splošnega pisanja o Haddonu."),
        ], "Esej o tem, kako Christopherjeva mati rešuje težave, s tezo, prizori in razlago; 220–250 besed."),
    ],
}
