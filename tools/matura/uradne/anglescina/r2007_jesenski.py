# Angleščina, jesenski rok 2007 (M072-241-1-1/2/3 osnovna, M072-242-1-1/3 višja raven; pola 2 je skupna). Naloge RIC,
# rešitve po navodilih za ocenjevanje M072-241-1-4; razlage so naše. Izhodiščnih besedil in posnetkov ne objavljamo.
# Zgradba 2007: pola 1 ima v delu A tri naloge (kratki odgovori, povezovanje ali vstavljanje, TRUE/FALSE/NOT GIVEN),
# pola 3 OR ima vodeni spis (pismo, 18 točk).
LETO, ROK = 2007, "jesenski"
DATUM = "sreda, 29. avgust 2007"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m072-241-1-1/2008100908592119/?m=1223535561", 2: "https://www.ric.si/mma/m072-241-1-2/2008100909002374/?m=1223535623", 3: "https://www.ric.si/mma/m072-241-1-3/2008100909252592/?m=1223537125"},
    "VR": {1: "https://www.ric.si/mma/m072-242-1-1/2008100909280416/?m=1223537284", 2: "https://www.ric.si/mma/m072-241-1-2/2008100909002374/?m=1223535623", 3: "https://www.ric.si/mma/m072-242-1-3/2008100909290670/?m=1223537346"},
    "ocenjevanje": "https://www.ric.si/mma/m072-241-1-4/2008100909264478/?m=1223537204",
}
TOCKE = {("OR", 1): 62, ("OR", 2): 14, ("OR", 3): 38, ("VR", 1): 72, ("VR", 2): 14, ("VR", 3): 45}
CAS = {("OR", 1): "80 minut (40 + 40)", ("VR", 1): "80 minut (40 + 40)", ("OR", 3): "90 minut (30 + 60)", ("VR", 3): "90 minut (40 + 50)"}
DELI = {("OR", 3): {"A": "A) VODENI SPIS", "B": "B) DALJŠI PISNI SESTAVEK"},
        ("VR", 3): {"A": "A) DALJŠI PISNI SESTAVEK", "B": "B) KNJIŽEVNOST – PISNI SESTAVEK"}}

VIRI = {
    "Live like a monk in Andalucia": ("Adapted from an article in The Independent, 4 September 2005, by Robert Verkaik",
        "Avtor opisuje bivanje v nekdanjem samostanu La Cartuja v Andaluziji."),
    "Fatal attraction": ("Adapted from an article in The Guardian, 18 August 2005, by Barbara McMahon",
        "Članek o prometnih nesrečah v Italiji in obcestnih spomenikih. Odstavki so označeni s črkami A–H."),
    "Italy: Walking in the mountains of Tuscany and Umbria": ("Adapted from an article in The Independent, 5 November 2005, by Sue Gaisford",
        "Potopis o pohodu po Toskani in Umbriji. Povedi A–K so pod besedilom."),
    "Sofia Gubaidulina's music of poverty": ("Adapted from an article in The Guardian, 12 August 2005, by Gerard McBurney",
        "Članek o ruski skladateljici Sofiji Gubajdulini."),
    "This is not just another act of God – this is ingrained poverty": ("Adapted from an article in The Observer Magazine, 7 August 2005, by Tom McRae",
        "Članek o lakoti v Nigru."),
    "Let them eat sweets": ("Adapted from an article in The Guardian, 6 August 2005, by Tim Richardson",
        "Avtor piše o sladkarijah in svojih otrocih."),
    "Beating around the bush": ("Adapted from an article in The Independent, 15 August 2005, by Tim Walker",
        "Članek o mladih prostovoljcih v Keniji. Glagoli v oklepajih so ob vrzelih."),
    "New ads to tackle binge drink culture": ("Adapted from an article in The Observer, 14 August 2005, by Gaby Hinsliff",
        "Članek o oglasni kampanji proti popivanju. Besede v oklepajih so ob vrzelih."),
}

SAMOSTAN = SA("Live like a monk in Andalucia", None, [
    ("Who restored the monastery?", "Carmen, the owner.", "Lastnica ga je sama rešila propada."),
    ("What makes the region of Sierra Norte different from the plains of Seville?", "Lush vegetation.", "Prašne ravnice proti bujnemu rastlinju."),
    ("What is the path to the monastery like?", "Steep.", "Strma pot med oljčniki; sprejet je vsak opis slabega terena."),
    ("Why did the monks abandon the monastery?", "They were forced out.", "Razpust samostanov leta 1834."),
    ("What happened to the monastery's valuables?", "They were stolen.", "Kmetje so pobrali vse dragoceno."),
    ("Which foreign citizens did Carmen help settle in Spain?", "The British.", "Britancem je gradila hiše na Costa del Sol."),
    ("Who financially helped Carmen to realise her dream?", "A private investor.", "Posodil ji je denar za obnovo."),
], ("What do young tourists miss in the monastery?", "Entertainment."))

GUBAJDULINA = TFNG("Sofia Gubaidulina's music of poverty", [
    ("Success has turned Sofia into a spoilt member of the consumer society.", "F", "Živi tiho in preprosto; želi le pisati glasbo."),
    ("According to Sofia the intellectual stimuli in the Soviet Union were limited.", "T", "»poverty of information«."),
    ("Repression in society resulted in artists' creativity.", "T", "Ustvarjalna intenzivnost izvira iz omejitev."),
    ("The author had met Sofia before the first interview.", "F", "Prvič jo je obiskal leta 1985; prej je slišal le posnetek."),
    ("The author heard Sofia's music at a concert.", "F", "Slišal je »a scratchy recording«."),
    ("The author was surprised because Sofia asked him many questions.", "T", "Zanimal jo je on, tuji gost; težko jo je pripravil, da govori o sebi."),
    ("Sofia was eager to talk about herself to the journalist.", "F", "»With difficulty, I prodded her to talk about herself«."),
    ("Sofia's mother was proud of her daughter's musical achievements.", "NG", "O materi pove le, da je bila Rusinja."),
    ("Nowadays Sofia has lost concern about her origin.", "F", "Ponosno je kazala fotografijo deda; korenine so ji pomembne."),
], ("The documentaries were well received by the public.", "F"))

KENIJA = GF("Beating around the bush", None, [
    ("is recounting", "primer: is recounting"),
    ("was sitting / sat", "Pripoved: »I was sitting in the jeep waiting«."),
    ("staring", "Deležnik: ustavili so se in strmeli."),
    ("would be", "Drugi pogojnik: »If I ran, its instinct would be to chase me«."),
    ("will not / won't bite", "Prvi pogojnik po velelniku: »stay calm … and it won't bite«."),
    ("feeling", "Po »without« pride -ing."),
    ("are camping", "»Tonight they are camping«: dogajanje zdaj."),
    ("has been", "»it has been a long day«."),
    ("to become", "Namen: »training to become«."),
    ("were drawn / have been drawn", "Trpnik: privabila jih je kombinacija dejavnosti."),
    ("are encouraged", "Trpnik v sedanjiku."),
    ("(being) offered", "Trpni deležnik: »the opportunity offered«."),
    ("to teach", "Vzporedno z »helping to build … and to teach«."),
], "vb")

PIJACA = GF("New ads to tackle binge drink culture", None, [
    ("government", "primer: government"),
    ("behaviour", "»drunk behaviour«."),
    ("southern", "»In southern Europe«."),
    ("increasingly", "Prislov pred »affected«."),
    ("anxiety / anxiousness", "»The move reflects anxiety among ministers«: samostalnik."),
    ("disastrous", "»that is disastrous«: pridevnik po »is«."),
    ("introduction / introducing", "»to coincide with the introduction of the new laws«."),
    ("acceptable", "»it is not acceptable to …«."),
    ("decision", "»No final decision has been taken«."),
    ("campaigners", "Osebe, množina: »many of the participating campaigners«."),
    ("imaginative", "»as imaginative as those promoting alcohol«."),
], "wf")

JEZI = REC("Hedgehogs", "You will hear a recording about hedgehogs in Britain.", None)
SPLAV = REC("Abortion", "You will hear an interview with Joanna Jepson fighting against the abortion on the grounds of disability.", None)
POLA2 = [
    TF(JEZI, [
        ("Mickey is unsure if hedgehogs often move places.", "T", "Sprašuje, ali gre za splošen trend ali le krajevni pojav."),
        ("In Britain it is prohibited to catch hedgehogs.", "T", "Brez dovoljenja jih ni dovoljeno loviti."),
        ("The number of hedgehogs is dramatically falling in the UK.", "F", "Niso ogroženi, upadajo pa predvsem zaradi izgube habitata."),
        ("Hedgehogs feel safe only in gardens.", "F", "Tudi na vrtovih jih ogrožajo mreže, kosilnice in pesticidi."),
        ("Hedgehogs live together even after they produce their young.", "F", "Živijo samotarsko; gnezdo delijo le kratek čas."),
        ("A female produces one baby a year.", "F", "Eno ali dve legli s približno petimi mladiči."),
        ("Hedgehogs living in the Hebrides cause damage.", "T", "Jedo jajca in mladiče pobrežnikov."),
    ], ("Listeners have noticed that hedgehogs are changing their habits.", "T")),
    LNOTE(SPLAV, [
        ("Where did Joanna's friend find the information about the abortion?", "National abortion statistics.", "Prijateljica dela na področju medicinske etike."),
        ("What did Joanna study to become?", "A vicar.", "Šolala se je za duhovnico."),
        ("Who did Joanna consult in the abortion case?", "A family friend, a solicitor.", "Množina »friends« ni sprejeta."),
        ("Who did the solicitor inform about the case?", "The Metropolitan Police.", "Policija je primer prevzela."),
        ("What did Joanna continue with during the case investigation?", "Her training.", "Nadaljevala je študij."),
        ("How long had Joanna been employed when the case attracted the media?", "Four or five months.", "Bila je na prvem mestu kuratinje v Chestru."),
        ("Where did Joanna work as a student?", "In a pub.", "»Barmaid Becomes Priest«."),
    ], ("How old was the foetus when it was terminated?", "Twenty-eight weeks.")),
]

ESEJ_TEME = ["Tell me what you read, and I'll tell you who you are", "It is the others who get addicted, not me"]
ESEJ_KORAKI = [
    "## Načrt",
    ("Uvod: preoblikuj trditev in povej stališče.", "How far do you agree."),
    ("1. naslov: zveza med osebnostjo bralca in tem, kar bere (knjige, časopisi, šolsko čtivo).", "Le razlogi za branje ne prinesejo vseh točk."),
    ("2. naslov: odvisnost in tvoj osebni odnos (zakaj ti ne, ali je to zmotno prepričanje).", "Le splošno o odvisnostih ni popolnoma primeren odgovor."),
    ("Sklep: stališče z drugimi besedami.", ""),
]

OR = {
    1: [
        SAMOSTAN,
        MATCH("Fatal attraction", None, {
            k: (f"Paragraph {k}", "") for k in "ABCDEFGH"
        }, [
            ("The rate of road accidents is discouraging.", "A", "Kljub kampanji okoli 6.000 mrtvih na leto."),
            ("The penalty for fresh drivers is stricter.", "G", "Novi vozniki prve tri leta dobijo dvojne kazenske točke."),
            ("Busy traffic and little distance between vehicles affect the number of accidents.", "B", "Prehitra vožnja, premajhna razdalja, gost promet."),
            ("Certain memorials show that the sadness of the relatives will never fade.", "E", "Plastične rože pomenijo, da žalost ne bo nikoli minila."),
            ("The Church is also concerned about the drivers' behaviour.", "G", "Papež je Italijane pozval k previdni vožnji."),
            ("Not all altarini carry the name of the dead.", "F", "Veliko anonimnih spomenikov."),
            ("Losing a driving licence means losing self-esteem.", "H", "»An Italian feels less of a man without his licence«."),
            ("The road connecting the two cities is one of the most dangerous ones.", "C", "Cesta med Ravenno in Ferraro."),
            ("New measures have improved road safety.", "G", "Točkovni sistem vozniškega dovoljenja že učinkuje."),
        ], [("Altarini are typical of Catholic countries.", "D")]),
        GUBAJDULINA,
        GF("This is not just another act of God – this is ingrained poverty", None, [
            ("who", "primer: who"),
            ("as", "»looking as if«."),
            ("is / was", "»The stall … is doing steady business«."),
            ("even", "»even though«."),
            ("no", "»show no shortage of food«."),
            ("out", "»the road out of the capital«."),
            ("the / this", "»the country's flag«."),
            ("to", "»cannot afford to eat«."),
            ("which / that", "Oziralni zaimek za puščavo."),
            ("are / is", "»nearly a third are endangered«."),
            ("of", "»deposits of uranium«."),
            ("what / like / as", "»not being what it used to be«."),
            ("such", "»countries such as Mali«."),
            ("an", "»an emotive word«."),
            ("does", "»when does hunger become famine?«"),
            ("that", "»so long that«."),
        ], "gf"),
        KENIJA,
        PIJACA,
    ],
    2: POLA2,
    3: [
        {**PIS("Letter", """While backpacking in Peru, you have been robbed. You desperately need some help from the authorities.
Write a letter of about 100–120 words to the embassy responsible for our citizens in Peru in which you:""", [
            "describe what has happened to you;",
            "mention the problems you have now, and explain what help you need.",
        ], "100–120", [
            "## Zgradba pisma",
            ("Your address top right (in Lima), date, the embassy's address on the left.", "Oblika pisma: oba naslova, datum, nagovor, pozdrav, ime in podpis."),
            ("I am a Slovenian citizen and I was robbed in Lima yesterday.", "1. alineja: kaj se je zgodilo, brez dolgih opisov potovanja."),
            ("My passport, money and plane ticket were stolen, so I cannot leave the country.", "2. alineja: več težav; ena sama ne prinese vseh točk."),
            ("Could you issue a temporary passport and contact the nearest Slovenian embassy?", "Za katero pomoč prosiš."),
            ("Thank you for your help. Yours faithfully, Dominik(a) Novak", "Nagovor »Dear USA Embassy« ni sprejemljiv."),
        ], "Prošnja ambasadi z obliko pisma, opisom ropa, težavami in prošnjo za pomoč; 100–120 besed.",
            glava="Avenida la Marina 247\nLima\nPeru\n\n29th August 2007\n\nUSA Embassy\n32 Via Santiago P II\nLima SE\nPeru\n\nDear Sir or Madam,"), "tocke": 18},
        ESEJ(ESEJ_TEME, "220–250", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 220–250 besed."),
    ],
}

VR = {
    1: [
        SAMOSTAN,
        GAPS("Italy: Walking in the mountains of Tuscany and Umbria", None, {
            "A": "In the evenings, we were wined and dined in the best local restaurants.",
            "B": "Here mushrooms pushed up through the fallen leaves of the forest floor.",
            "C": "One, Roxanne, led us along every step of the way, identifying everything we saw, from finches to frescoes.",
            "D": "We encountered them on the very first morning of our trip.",
            "E": "We met few people still using these mossy old roads.",
            "F": "They had seen our sort before.",
            "G": "If so, his bad breath lingers still.",
            "H": "They had been hollowed out to house the mortal remains of people.",
            "I": "It is a richly fertile country, and in autumn it is a symbol of ripeness.",
            "J": "The marble bath hall also boasted two New Age showers.",
            "K": "We shuffled awkwardly to make way for her.",
        }, [
            ("F", "Domačini so se jim le smejali, saj so pohodnike že videli."),
            ("G", "Bog Saturn naj bi ustanovil kraj; žveplene vode smrdijo: njegov slab zadah."),
            ("J", "»One offered … the other …« opisuje dve prhi."),
            ("C", "Dve spremljevalki: Roxanne vodi, »The other, Chiara« nosi prtljago."),
            ("A", "Piknik opoldne, zvečer večerje v restavracijah; »Free of all anxieties«."),
            ("I", "Vulkanska pokrajina je rodovitna; sončnice, grozdje, fige."),
            ("B", "Temen, vlažen gozd: gobe med listjem."),
            ("H", "Etruščanski grobovi: votline za posmrtne ostanke."),
            ("E", "Na starih poteh niso srečali skoraj nikogar; »There were certainly no Italians«."),
        ], "K", "sentences", odvecnih=1),
        GUBAJDULINA,
        GF("Let them eat sweets", None, [
            ("were", "primer: were"),
            ("that / the", "»at that time«."),
            ("with", "»fill your head with sounds«."),
            ("No", "»No wonder«."),
            ("ate / had", "Preteklik."),
            ("there", "»there was even a myth«."),
            ("have", "»was supposed to have met«."),
            ("an", "»an advertising rep«."),
            ("shop / store", "»a sweet shop«."),
            ("them", "Otroka."),
            ("when / because / as / after", "Časovni veznik."),
            ("times", "»several times«."),
            ("later", "»more than a month later«."),
            ("child / children / kid(s)", "»introducing your children to unusual foods«."),
            ("be", "»should be strictly rationed«."),
            ("have", "»I have sourced«."),
            ("over", "»from all over the world«."),
            ("so", "»so that I can«."),
            ("the", "»the Far East«."),
            ("used / loved / liked / began", "»George used to come into my study«."),
            ("were", "Poročani govor: »they were daddy's pills«."),
            ("myself", "»keeping the sweets to myself«."),
            ("does", "»Arthur does the same now«."),
            ("lock", "»I put a lock on the door«."),
            ("had", "Predpreteklik: »He had pushed my chair«."),
            ("whether", "»could not care less whether or not«."),
        ], "gf"),
        KENIJA,
        PIJACA,
    ],
    2: POLA2,
    3: [
        ESEJ(ESEJ_TEME, "180–220", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 180–220 besed."),
        LIT("Discuss the friendship between Jimmy and Cliff from Alison's point of view.", "John Osborne: Look Back in Anger", "220–250", [
            "## Načrt eseja",
            ("Teza: Alison vidi Cliffa kot blažilca, ki prijateljstvo z Jimmyjem drži skupaj.", "V središču je odnos med moškima; Alison le toliko, kolikor nanj vpliva."),
            ("Cliff pomirja prepire, se z Jimmyjem igra in pretepa; nežnost do Alison.", "Lahko pišeš v prvi osebi kot Alison, a mora biti jasno, da govori ona."),
            ("Kaj Alison v tem prijateljstvu dobi in česa ji manjka; Cliffov odhod.", "Izvirne razlage so dobrodošle, če jih podpreš s primeri."),
            ("Sklep: lastna presoja.", "Brez splošnega pisanja o Osbornu."),
        ], "Esej o prijateljstvu med Jimmyjem in Cliffom z Alisonine perspektive, podprt s primeri; 220–250 besed."),
    ],
}
