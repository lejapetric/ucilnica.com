# Angleščina, jesenski rok 2009, 2. izpitni dan (M092-241-2-1/2/3 osnovna, M092-242-2-1/3 višja raven; pola 2 je skupna).
# Naloge RIC, rešitve po navodilih za ocenjevanje M092-241-2-4; razlage so naše. Izhodiščnih besedil in posnetkov ne objavljamo.
# Starejša zgradba izpita: pola 1 traja 80 minut in ima v delu B tri naloge, pola 3 OR ima vodeni spis (pismo, 17 točk).
LETO, ROK, IZVEDBA = 2009, "jesenski", 2
DATUM = "sobota, 29. avgust 2009"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m092-241-2-1/2010100109583700/?m=1285919917", 2: "https://www.ric.si/mma/m092-241-2-2/2010100109590162/?m=1285919941", 3: "https://www.ric.si/mma/m092-241-2-3/2010100110000832/?m=1285920008"},
    "VR": {1: "https://www.ric.si/mma/m092-242-2-1/2010100113092645/?m=1285931367", 2: "https://www.ric.si/mma/m092-241-2-2/2010100109590162/?m=1285919941", 3: "https://www.ric.si/mma/m092-242-2-3/2010100113102394/?m=1285931423"},
    "ocenjevanje": "https://www.ric.si/mma/m092-241-2-4/2010100110005428/?m=1285920054",
}
TOCKE = {("OR", 1): 57, ("OR", 2): 14, ("OR", 3): 37, ("VR", 1): 67, ("VR", 2): 14, ("VR", 3): 45}
CAS = {("OR", 1): "80 minut (40 + 40)", ("VR", 1): "80 minut (40 + 40)", ("OR", 3): "90 minut (30 + 60)", ("VR", 3): "90 minut (40 + 50)"}
DELI = {("OR", 3): {"A": "A) VODENI SPIS", "B": "B) DALJŠI PISNI SESTAVEK"},
        ("VR", 3): {"A": "A) DALJŠI PISNI SESTAVEK", "B": "B) KNJIŽEVNOST – PISNI SESTAVEK"}}

VIRI = {
    "Nicaragua's green lobby is leaving rainforest people 'utterly destitute'": ("Adapted from an article in The Observer, 26 November 2006, by Rory Carroll",
        "Članek o tem, kako prepoved sečnje prizadene ljudstvo Miskito v Nikaragvi."),
    "Ol' black eyes is back": ("Adapted from an article in The Guardian, 9 December 2006, by Jonathan Watts",
        "Članek o vzreji velikih pand v centru Wolong. Odstavki so označeni s črkami A–H."),
    "Gap years in India: Discover a land of wondrous variety": ("Adapted from an article in The Independent, 14 August 2006, by Tim Walker",
        "Članek o mladih prostovoljcih v indijskih šolah in organizacijah. Povedi A–L so pod besedilom."),
    "Across the Atlantic (and back in time for the new school term)": ("Adapted from an article in The Independent, 4 January 2007, by Cahal Milmo",
        "Članek o 14-letniku, ki je sam preplul Atlantik."),
    "Global warming: Tibet's lofty glaciers melt away": ("Adapted from an article in The Independent, 17 November 2006, by Clifford Coonan",
        "Članek o taljenju ledenikov na tibetanski planoti."),
    "Wildlife at risk from beached ship's oil": ("Adapted from an article in The Guardian, 26 January 2007, by Steven Morris",
        "Članek o nafti iz nasedle ladje Napoli. Glagoli v oklepajih so ob vrzelih."),
    "Return of the vulture": ("Adapted from an article in The Guardian, 10 July 2003, by Paul Brown",
        "Članek o vrnitvi jastrebov v Evropo. Besede v oklepajih so ob vrzelih."),
}

MISKITI = SA("Nicaragua's green lobby is leaving rainforest people 'utterly destitute'", None, [
    ("What does the name Miskitos originate from?", "British muskets.", "»British muskets, from which they derived their name«."),
    ("Where were many Miskitos sent during the civil war?", "Into camps.", "Vlada jih je nagnala v taborišča."),
    ("How important is personal property to the Miskito people?", "Not much.", "»There is little sense of personal property«."),
    ("What does poor health care in the Miskito villages result in?", "High infant mortality.", "Sprejeta je tudi nizka pričakovana življenjska doba."),
    ("What is the basis of the Miskito economy?", "Forestry.", "Skupnosti so živele skoraj izključno od gozdarstva."),
    ("Where did most of the villagers of Alamikamba work?", "In the local timber mill.", "Žaga je bila glavni delodajalec v vasi."),
    ("Who are likely most responsible for the destruction of the rain forest?", "Businessmen.", "Vplivni poslovneži so bili veliko bolj uničujoči."),
    ("What made the authorities change the logging laws?", "Television images.", "Posnetki rek, zamašenih s hlodi."),
    ("Who supports the Miskitos in their dispute with the government?", "Some environmental groups.", "Npr. Rainforest Alliance, ki prepoved kritizira."),
    ("What is a possible alternative to the complete logging ban?", "Forest management.", "Izbrati 3–5 % dreves za sečnjo. »All logging« ni sprejeto."),
], ("How long have the Miskitos lived in the rain forest?", "For centuries."))

NAPOLI = GF("Wildlife at risk from beached ship's oil", None, [
    ("will be caused", "primer: will be caused"),
    ("breaks", "Prvi pogojnik, časovni odvisnik: »before the weather breaks«."),
    ("may have already been affected / may already have been affected / may already be affected", "Modalni glagol + trpnik za morebitno preteklo dejanje."),
    ("will take", "Napoved: »it will take at least a week«."),
    ("raised", "Preteklik: »yesterday raised fears«."),
    ("to change", "»was to change«: če bi se vreme spremenilo."),
    ("have been", "»since the ship ran aground«: sedanji dovršnik."),
    ("to start", "»is due to start«."),
    ("is not", "Prvi pogojnik: »if the oil is not off the boat«."),
    ("were released / was released", "Trpnik v pretekliku."),
    ("are realising / have realised", "»Now they are realising«."),
    ("(being) found / having been found", "»reports of birds found covered in oil«."),
    ("is currently causing / currently causes", "Sedanje dogajanje: »is currently causing concern«."),
], "vb")

JASTREBI = GF("Return of the vulture", None, [
    ("systematically", "primer: systematically"),
    ("extinction", "»escape extinction«."),
    ("unexpected", "»the most unexpected places«: Berlin, Nizozemska."),
    ("likely", "»are likely to spot southern England«."),
    ("enthusiast", "»a leading enthusiast«: oseba."),
    ("excitement", "»considerable excitement«."),
    ("reachable", "»a reachable place«: kraj, do katerega pridejo opazovalci."),
    ("particularly", "»particularly Spain and the Balkans«."),
    ("shyness", "»Thanks to their shyness«."),
    ("reliable", "»the first reliable count«."),
    ("distasteful", "»rather distasteful tourist attractions«."),
], "wf")

KOLESA = REC("The National Cycle Network", "You will hear a programme about the new British National Cycle Network.", None)
ZIVALI = REC("Animal behaviour", "You will hear a programme about animal behaviour.", None)
POLA2 = [
    TF(KOLESA, [
        ("The money spent on the cycling paths was well invested.", "T", "»that money has been superbly well spent«."),
        ("The cycling paths stretch for a few hundred miles across the country.", "F", "Mreža se razteza na tisoče milj."),
        ("Cycling was elected one of the less popular sports in Britain.", "F", "Mreža je bila izglasovana za najbolj priljubljen projekt loterije."),
        ("Some money for the paths was provided by the British lottery funds.", "T", "»the most popular lottery funded project«."),
        ("Traffic in Britain grows by 7% a year.", "F", "Promet raste za približno 2 % na leto."),
        ("Britain has the worst traffic jams in Europe.", "T", "»we have the worst traffic congestion in Europe«."),
        ("People with babies are more likely to use cars.", "T", "Mati na porodniškem dopustu: z dojenčkom ne more na kolo."),
    ], ("The National Cycle Network is the best thing by which the new millennium was marked.", "T")),
    LNOTE(ZIVALI, [
        ("Which animal species shows the first traces of animal self-medication?", "Caterpillars.", "Samozdravljenje sega »right down to caterpillars«."),
        ("What is the change in diet good for?", "Protection against parasites.", "Strupeni trobelikovec jim pomaga preživeti zajedavce."),
        ("Which animals can act as dentists?", "Chimpanzees.", "V ujetništvu so izpulili gnil zob."),
        ("What was an ill tooth extracted by?", "A wooden lever.", "Preprost vzvod iz koščka lesa."),
        ("How was the brush from a wooden stick made?", "By chewing.", "Opica je prežvečila konec palice."),
        ("What are especially birds inclined to?", "Alcohol abuse.", "Jagode lahko same fermentirajo. Samo »drinking alcohol« ni sprejeto."),
        ("When did elephants drink themselves to unconsciousness?", "When under stress.", "Ko so jim zmanjšali območje."),
    ], ("What does animal behaviour depend on?", "The species.")),
]

ESEJ_TEME = ["Things are beautiful if you love them", "Those who disrespect others have no self-respect"]
ESEJ_KORAKI = [
    "## Načrt",
    ("Uvod: preoblikuj trditev in povej stališče.", "How far do you agree."),
    ("1. naslov: poveži lepoto in ljubezen do stvari.", "Samo o lepih stvareh ali samo o ljubezni prinese največ 3 točke za vsebino."),
    ("2. naslov: poveži (ne)spoštovanje drugih in samospoštovanje.", "Samo en del naslova prinese največ 3 točke za vsebino."),
    ("Sklep: stališče z drugimi besedami.", ""),
]

OR = {
    1: [
        MISKITI,
        MATCH("Ol' black eyes is back", None, {
            k: (f"Paragraph {k}", "") for k in "ABCDEFGH"
        }, [
            ("Conservation centre workers act as substitutes for panda mothers.", "F", "Mladiča menjavajo med materjo in vrtcem; čistijo ju z bombažem."),
            ("It is a wonder that pandas did not become extinct.", "C", "»the only surprise was that this … species had clung on for so long«."),
            ("The conservation centre has several areas for raising pandas.", "D", "Jasli, vrtec, ograde na pobočju in betonski boksi."),
            ("It seems as though pandas are partly responsible for being an endangered species.", "C", "Sramežljivost, šibek spolni nagon in prehrana: »did themselves few favours«."),
            ("The conservation centre provides their animals with a high, enviable standard of living.", "E", "Več denarja in pozornosti kot večina ljudi na svetu."),
            ("The number of conservation centres will increase with the growth of panda population.", "D", "Gradijo novo bazo v Gengdi za 80 pand."),
            ("Pandas used for breeding are carefully chosen.", "G", "Za vzrejo uporabijo le enega dvojčka zaradi genetske raznolikosti."),
            ("Pandas seem more popular than other endangered species.", "B", "Na milijonu plakatov, simbol Kitajske in olimpijskih iger."),
            ("The breeding project takes place far from urban areas.", "A", "Wolong je globoko v gozdnatih gorah Sečuana."),
            ("Breeding animals in conservation centres can potentially turn into profit making.", "H", "Bojijo se komercialne vzreje, npr. tigrov za kožo in kosti."),
        ], [("The breeding project has fully succeeded.", "A")]),
        GF("Across the Atlantic (and back in time for the new school term)", None, [
            ("be", "primer: be"),
            ("his", "»on his own«."),
            ("to", "»the youngest person to sail«."),
            ("the", "»broke the record«."),
            ("who", "Oziralni zaimek za osebo."),
            ("was", "Trpnik: »who was greeted«."),
            ("have", "»elated to have finished«."),
            ("a / his", "»the comforts of a dry bed«."),
            ("after", "»after setting sail«."),
            ("which / that", "»the rope which holds them«."),
            ("such", "»tasks such as diving«."),
            ("not / never", "»had not stopped him«."),
            ("to", "Namen: »to ensure«."),
            ("has", "»It has been really tough«."),
            ("when / as / because", "»I jumped when a flying fish landed«."),
            ("their / the", "»from their chosen route«."),
        ], "gf"),
        NAPOLI,
        JASTREBI,
    ],
    2: POLA2,
    3: [
        {**PIS("Letter", """You want to spend a year in Britain to brush up your English, and have arranged to stay with a family helping them with housework. At the end of the first month you are disappointed with the family you are staying with.
Write a letter (100–120 words) to the agency which has found the family for you. In this letter:""", [
            "explain your problem and complain about the family and",
            "suggest two possible solutions to your problem.",
        ], "100–120", [
            "## Zgradba pisma",
            ("Your address top right, date, recipient's address on the left.", "Oblika pisma: oba naslova, datum, nagovor, pozdrav, ime in podpis."),
            ("I am writing to complain about the family you placed me with.", "Pišeš agenciji, ne družini; pritožba mora biti izrecna."),
            ("I am expected to work twelve hours a day and I have no time for my English course.", "1. alineja: težava in pritožba."),
            ("Could you find me another family, or arrange for my working hours to be reduced?", "2. alineja: dve rešitvi. Le ena alineja prinese največ 3 točke za vsebino."),
            ("I look forward to your prompt reply. Yours faithfully, Dominik(a) Novak", "Formalni zaključek."),
        ], "Pritožba agenciji z obliko pisma, opisom težave in dvema predlogoma rešitve; 100–120 besed.",
            glava="Prešernova 5\n1530 Srednja vas\nSlovenija\n\n29th August 2009\n\nABC – AU PAIRS\n42 Underhill Road\nLondon SE22\nUK\n\nDear Sir or Madam,"), "tocke": 17},
        ESEJ(ESEJ_TEME, "220–250", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 220–250 besed."),
    ],
}

VR = {
    1: [
        MISKITI,
        GAPS("Gap years in India: Discover a land of wondrous variety", None, {
            "A": "Apparently, it is run by upper middle class women of a certain age.",
            "B": "They also organise home-stays with local families.",
            "C": "She will treat those who have little or no access to hospital care.",
            "D": "They have a school newspaper, an impressively-equipped music room and a recording studio.",
            "E": "The gappers have the odd inevitable quibble.",
            "F": "The open sewers are the worst part.",
            "G": "They can even do some creative writing of their own.",
            "H": "They have produced bags, purses, prints and greeting cards.",
            "I": "It has only recently become an officially recognised disability.",
            "J": "They often need their children to be breadwinners, too.",
            "K": "They certainly don't speak anything but the most rudimentary English.",
            "L": "They are about to meet the children whom they'll be teaching for the next month.",
        }, [
            ("F", "Opis slumov; »the stench is almost overwhelming«."),
            ("K", "Otroci ne govorijo hindijščine in skoraj nič angleščine; Carina jih uči osnov."),
            ("B", "GapGuru organizira tudi bivanje pri družinah; »a proper Indian welcome and a decent meal«."),
            ("J", "Izobrazba ni pomembna, ker morajo otroci služiti denar; šola jih mora iskati vsak dan."),
            ("A", "Takšne ustanove vodijo ženske iz višjega srednjega sloja; »One of the most active promoters is Mrs Tyagi«."),
            ("D", "Priložnosti, ki bi jih zavidali britanski učenci; »What is more … filmmaking equipment«."),
            ("G", "Prostovoljci kot lektorji in raziskovalci lahko tudi sami pišejo."),
            ("C", "Študentka medicine bo zdravila ljudi brez dostopa do bolnišnice."),
            ("I", "Avtizem v Indiji ni dobro razumljen; šele nedavno je uradno priznana motnja."),
            ("H", "Starejši otroci v delavnici izdelujejo torbe, tiske in voščilnice."),
        ], "L", "sentences", odvecnih=1),
        GF("Global warming: Tibet's lofty glaciers melt away", None, [
            ("where", "primer: where"),
            ("down", "»look down on China and Nepal«."),
            ("than", "»faster than anyone thought«."),
            ("up", "»speeds up the shrinkage«."),
            ("effect / impact / influence", "»a devastating effect on«."),
            ("problems / issues", "»list of pollution problems«."),
            ("with", "»deal with«."),
            ("at", "»at the foot of the mountain ranges«."),
            ("where", "»the Himalayas, where the rivers originate«."),
            ("of", "»the rate of melting«."),
            ("which / also", "Oziralni zaimek za cel stavek."),
            ("an", "»an environmental nightmare«."),
            ("due / owing", "»due to global warming«."),
            ("have", "»have already shown«."),
            ("in", "»in its 2006 report«."),
            ("water / natural", "»water supplies«."),
            ("flowing / running / trickling / streaming", "»more water flowing into China's north«."),
            ("before / when", "»evaporated before it reaches the farmers«."),
            ("not", "»It is not just the glaciers of Tibet«."),
            ("long", "»as long as greenhouse gases accumulate«."),
            ("fuel(s)", "»fossil fuels«."),
            ("per", "»water per person«."),
            ("above", "»above sea level«."),
            ("are / represent", "»The ice fields are a natural museum«."),
            ("using", "»using remote sensors«."),
            ("part", "»taking part in«."),
        ], "gf"),
        NAPOLI,
        JASTREBI,
    ],
    2: POLA2,
    3: [
        ESEJ(ESEJ_TEME, "180–220", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 180–220 besed."),
        LIT("Discuss Alison's way of solving problems.", "John Osborne: Look Back in Anger", "220–250", [
            "## Načrt eseja",
            ("Teza: Alison se problemom večinoma izogiba, molči in se umakne.", "Piši o Alison, ne o reševanju problemov nasploh (sicer 0 točk za vsebino)."),
            ("Igra medvedka in veverice kot beg pred prepiri z Jimmyjem.", "Prizori + razlaga."),
            ("Nosečnosti ne pove Jimmyju; odide k očetu, ko pride Helena.", "Prizori + razlaga."),
            ("Vrnitev po izgubi otroka: ali je to rešitev ali vdaja?", "Sklep z lastnim mnenjem."),
        ], "Esej o tem, kako Alison rešuje svoje težave, s tezo, prizori in razlago; 220–250 besed."),
    ],
}
