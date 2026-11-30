# Angleščina, jesenski rok 2011, 2. izpitni dan (M112-241-2-1/2/3 osnovna, M112-242-2-1/3 višja raven; pola 2 je skupna).
# Naloge RIC, rešitve po navodilih za ocenjevanje M112-241-2-4; razlage so naše. Izhodiščnih besedil in posnetkov ne objavljamo.
LETO, ROK, IZVEDBA = 2011, "jesenski", 2
DATUM = "torek, 30. avgust 2011"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m112-241-2-1/2012101112385237/?m=1349951932", 2: "https://www.ric.si/mma/m112-241-2-2/2012101112385344/?m=1349951933", 3: "https://www.ric.si/mma/m112-241-2-3/2012101112385451/?m=1349951934"},
    "VR": {1: "https://www.ric.si/mma/m112-242-2-1/2012101112385853/?m=1349951938", 2: "https://www.ric.si/mma/m112-241-2-2/2012101112385344/?m=1349951933", 3: "https://www.ric.si/mma/m112-242-2-3/2012101112385991/?m=1349951939"},
    "ocenjevanje": "https://www.ric.si/mma/m112-241-2-4/2012101112385587/?m=1349951935",
}
TOCKE = {("OR", 1): 57, ("OR", 2): 14, ("OR", 3): 37, ("VR", 1): 67, ("VR", 2): 14, ("VR", 3): 45}
CAS = {("OR", 1): "80 minut (40 + 40)", ("VR", 1): "80 minut (40 + 40)", ("OR", 3): "90 minut (30 + 60)", ("VR", 3): "90 minut (40 + 50)"}
DELI = {("OR", 3): {"A": "A) VODENI SPIS", "B": "B) DALJŠI PISNI SESTAVEK"},
        ("VR", 3): {"A": "A) DALJŠI PISNI SESTAVEK", "B": "B) KNJIŽEVNOST – PISNI SESTAVEK"}}

VIRI = {
    "Papua New Guinea: A journey into the unknown": ("Adapted from The Independent, 22 May 2010, by Cameron Wilson",
        "Potopis s križarjenja ob Papui Novi Gvineji."),
    "'Money? You're on your own, Son'": ("Adapted from an article in The Independent, 14 September 2010, by Chris Wheal",
        "Oče opisuje, kako je sin najstnik začel sam upravljati z denarjem. Deli povedi A–L so pod besedilom."),
    "Speeding drivers revel in Oxford's great switch-off": ("Adapted from an article in The Independent, 12 August 2010, by Mark Hughes",
        "Članek o izklopljenih radarjih v Oxfordshiru."),
    "James Cracknell: Beverley Turner talks for the first time following her husband's near fatal accident": ("Adapted from an article in The Telegraph, 27 July 2010, by Judith Woods",
        "Žena olimpijca opisuje njegovo nesrečo v Arizoni. Glagoli v oklepajih so ob vrzelih."),
    "China celebrates 60th anniversary but the public isn't invited": ("Adapted from an article in The Telegraph, 30 September 2010, by Peter Foster",
        "Članek o kitajski proslavi brez javnosti. Besede v oklepajih so ob vrzelih."),
    "What sort of freedom should we allow our children?": ("Adapted from an article in The Telegraph, 15 September 2010, by Lucy Cavendish",
        "Avtorica razmišlja, koliko svobode dati otrokom. Povedi A–L so pod besedilom."),
    "Exiled journalist's return to Zimbabwe": ("Adapted from an article in The Independent, 23 September 2010, by Basildon Peta",
        "Novinar se po devetih letih izgnanstva vrne v Zimbabve."),
}

PNG = SA("Papua New Guinea: A journey into the unknown", None, [
    ("What does Orion's luxury clash with?", "Basic village life (poverty).", "Razkošje ladje v nasprotju z revnimi vasmi."),
    ("How long has New Britain had a new capital?", "Since 1994.", "Staro prestolnico je uničil vulkan leta 1994."),
    ("Which unusual scene accompanies the champagne party?", "Clouds of ash.", "Ob šampanjcu se iz vulkana vali pepel."),
    ("What problem fails to be eased by the ship's luxury?", "Rough seas.", "Razkošje ne pomaga proti valovitemu morju."),
    ("What does Orion provide to take the passengers upstream?", "Inflatable speedboats.", "Potnike odpeljejo z napihljivimi motornimi čolni."),
    ("What is the maximum number of prices a tourist will get?", "Two.", "Turist dobi največ dve ceni."),
    ("What do the passengers and the natives fully realise during welcome parties?", "Cultural differences.", "Obe strani se zavedata kulturnih razlik."),
    ("Why are the people of Dei Dei able to speak English?", "Because of missionary education.", "Angleščine so jih naučili misijonarji."),
    ("When did Samarai get the European look?", "During the colonial era.", "V kolonialnem obdobju."),
    ("What indicates that Samarai is no longer a commercial centre?", "It's in ruins.", "Uničena infrastruktura."),
], ("How many cruises had the author been on before visiting Papua New Guinea?", "None."))

CRACKNELL = GF("James Cracknell: Beverley Turner talks for the first time following her husband's near fatal accident", None, [
    ("saw", "primer: saw"),
    ("breathing / breathe", "»saw her husband breathing«: glagol zaznave + deležnik ali nedoločnik."),
    ("would come", "Prihodnost v preteklosti: skrbelo jo je, da se bo ponesrečil."),
    ("could happen / could have happened", "Modalni glagol."),
    ("covering", "Deležnik: ko je prevozil edini del ceste …"),
    ("to make", "Namen: luč, da bi bil bolj viden."),
    ("was admitted", "Trpnik v pretekliku."),
    ("rang", "Preteklik: »when the phone rang«."),
    ("was", "Odvisni govor v pretekliku: »I knew something was wrong«."),
    ("caught / was to catch / would catch", "Preteklo dejanje ali načrt."),
    ("not to think", "»trying not to think«."),
    ("to be turned", "»would need to be turned off«: trpni nedoločnik."),
    ("had not been", "Tretji pogojnik: »if the prognosis had not been so good«."),
], "vb")

KITAJSKA = GF("China celebrates 60th anniversary but the public isn't invited", None, [
    ("celebration", "primer: celebration"),
    ("massive", "»the massive military parade«."),
    ("spontaneous", "Pridevnik pred »flag-waving crowd«."),
    ("fearful", "»ever fearful of«."),
    ("manipulation / manipulating", "»weather manipulation apparatus«."),
    ("meteorological", "»meteorological bureau«."),
    ("comfortably", "Prislov: »holding … people comfortably«."),
    ("performers", "Množina: »60,000 vetted people and performers«."),
    ("participation", "»The lack of participation«."),
    ("decision", "»resigned to the decision«."),
    ("particularly", "Prislov pred »following«."),
], "wf")

TRANSILVANIJA = REC("The Transylvanian Food Festival", "You will hear an interview about Transylvania.", None)
THORNTON = REC("Samson and Delilah", "You will hear an interview with Warwick Thornton about his latest film.", None)
POLA2 = [
    TF(TRANSILVANIJA, [
        ("The ADEPT project is financed by the EU Commission.", "F", "Podpirata ga romunska in britanska vlada."),
        ("Transylvania is believed to be a fictitious place.", "T", "Mnogi mislijo, da je kulisa Disneyjevega filma."),
        ("Transylvanian landscape lacks variety.", "F", "Pokrajina je zelo bogata z biotsko raznovrstnostjo."),
        ("The inhabitants of Transylvania are independent foodwise.", "T", "»self-sufficient in food«."),
        ("Transylvanian villages were eradicated with bulldozers.", "F", "Ceausescu je ukaz podpisal, a ga niso izvedli."),
        ("By 1991, many Saxons had returned to Germany.", "F", "Odšli so šele po letu 1991."),
        ("The Transylvanians want to move to Western Europe.", "F", "Večina bi raje ostala v svoji vasi."),
    ], ("Transylvanian customs are in great danger.", "T")),
    LNOTE(THORNTON, [
        ("Which unusual character is featured in the film?", "The Australian landscape.", "Pokrajina nastopa kot lik v drami."),
        ("What initiated the writer's wish to make a film?", "Anger.", "»It was anger, actually.«"),
        ("Where are the stories about Aborigines typically heard?", "In the news.", "Le v kratkih poročilih ob petih."),
        ("Why was the author able to create the characters so easily?", "He grew up in the same town.", "Vse, kar je v filmu, je videl sam."),
        ("What is the author's attitude to Samson's addictions?", "Not judgemental.", "»I never wanted to make that a judgemental thing.«"),
        ("What type of actors did the author choose?", "Inexperienced.", "Trinajstletna igralca brez izkušenj."),
        ("Which skill does Rowan lack?", "Reading.", "Igralec, ki igra Samsona, ne zna brati."),
    ], ("Which people does the young couple belong to?", "The Aborigines.")),
]

ESEJ_TEME = ["Animal testing should be continued to support scientific research", "All you need for a relationship to work is love"]
ESEJ_KORAKI = [
    "## Načrt",
    ("Uvod: preoblikuj trditev in povej stališče.", "How far do you agree."),
    ("1. naslov: zdravila in cepiva proti trpljenju živali in alternativnim metodam.", "Argument, protiargument, primer."),
    ("2. naslov: ljubezen proti spoštovanju, komunikaciji, kompromisom in denarju.", "Primeri prepričajo."),
    ("Sklep: stališče z drugimi besedami.", ""),
]

OR = {
    1: [
        PNG,
        GAPS("'Money? You're on your own, Son'", None, {
            "A": "but kept the no-overdraft settings",
            "B": "and he didn't have it",
            "C": "I look at my statements",
            "D": "how negotiations work",
            "E": "that he first ran out of cash",
            "F": "and if you drop hints",
            "G": "and cost more than £70",
            "H": "but it all adds up",
            "I": "picked up a pack of five for a few quid",
            "J": "that would give a teenager a bank card",
            "K": "we had spent on him over the past year, month by month",
            "L": "and refused to spend any more",
        }, [
            ("K", "»write down everything we had spent on him … month by month«; nato je delil z 12."),
            ("J", "Potreboval je račun, ki bi najstniku dal bančno kartico."),
            ("A", "Banka je nadgradila kartico, a ohranila prepoved prekoračitve."),
            ("I", "V Sports Worldu je kupil pet parov za nekaj funtov."),
            ("E", "Med poletjem, ko je kupoval šolsko uniformo, mu je prvič zmanjkalo denarja."),
            ("F", "Če jim kaj rečeš, se upirajo; če namigneš, ne razumejo."),
            ("H", "Takrat ne opaziš, a se nabere."),
            ("B", "Za trening je potreboval 120 funtov, ki jih ni imel."),
            ("D", "Šele takrat sta se začela pogajati: kako delujejo pogajanja."),
            ("G", "Klic je trajal štiri ure in stal več kot 70 funtov."),
        ], "L", odvecnih=1),
        GF("Speeding drivers revel in Oxford's great switch-off", None, [
            ("which", "primer: the type of place for which"),
            ("as", "»serves as a busy thoroughfare«."),
            ("no / little", "»took no notice of it«."),
            ("over / beyond", "»speeds well over the limit«."),
            ("by", "»judging by their speeds«."),
            ("it / that", "»the drivers know it«."),
            ("a", "»a five-day test period«."),
            ("while", "»while the drivers will face no prosecution«: dopustni veznik. »As« ni sprejet."),
            ("what", "»proved what road safety groups feared«."),
            ("in / during", "»in an average week«."),
            ("which / that / and", "»a trend which could soon be replicated«."),
            ("at", "»put at risk«."),
            ("up", "»it is up to local councils«."),
            ("if / when", "Pogoj."),
            ("there", "»there is safety to consider«."),
            ("between", "»between 2000 and 2004«."),
        ], "gf"),
        CRACKNELL,
        KITAJSKA,
    ],
    2: POLA2,
    3: [
        {**PIS("Letter", """Your English course friends have decided to celebrate the reunion at a rather expensive leisure centre in the outskirts of Winchester. You are interested in spending an active afternoon at the centre.
Write a letter of enquiry of about 100–120 words in which you:""", [
            "provide the reason for writing and state which sport/leisure facilities you are interested in and why and",
            "ask about and negotiate the price.",
        ], "100–120", [
            "## Zgradba pisma",
            ("Your address top right, date, recipient's address on the left.", "Oblika pisma (2 točki): oba naslova, datum, nagovor, pozdrav, ime in podpis."),
            ("I am writing on behalf of a group of twelve students who are planning a reunion at your centre.", "Razlog pisanja."),
            ("We would like to use the climbing wall and the swimming pool, as most of us enjoy active sports.", "1. alineja: katere zmogljivosti in zakaj."),
            ("Could you tell me the price for a group, and would you offer a student discount?", "2. alineja: cena in pogajanje."),
            ("I look forward to hearing from you. Yours faithfully, Dominik(a) Novak", "Formalni zaključek s podpisom."),
        ], "Formalno pismo s poizvedbo, obema alinejama in vsemi elementi oblike; 100–120 besed.",
            glava="Prešernova 5\n1530 Srednja vas\nSlovenija\n\n30th August 2011\n\nRiver Park Leisure Centre\nGordon Road\nWinchester\nHampshire SO23 7DD\nUK\n\nDear Sir or Madam,"), "tocke": 17},
        ESEJ(ESEJ_TEME, "220–250", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 220–250 besed."),
    ],
}

VR = {
    1: [
        PNG,
        GAPS("What sort of freedom should we allow our children?", None, {
            "A": "I cannot do this.",
            "B": "We even report people to the authorities.",
            "C": "I cannot believe what will happen.",
            "D": "This is every parent's nightmare.",
            "E": "I have to trust that if my son is cold, he will wrap up.",
            "F": "Then I did something even more stupidly dangerous.",
            "G": "We have become a nation of busy bodies.",
            "H": "He was a proficient cyclist.",
            "I": "Life has certainly changed since we baby boomers were children.",
            "J": "My mother encouraged us to be independent and unafraid.",
            "K": "From time to time things will go wrong and tragedies will happen.",
            "L": "Suddenly, he has ignited the anger of his local council.",
        }, [
            ("D", "Grožnja z ukrepom za zaščito otroka: nočna mora vsakega starša."),
            ("G", "Vmešavanje v tuje življenje: postali smo narod vtikljivcev."),
            ("B", "Drugih ne le obtožujemo, celo prijavljamo jih oblastem."),
            ("K", "»All difficult aims are challenging.« → občasno se bo kaj zalomilo."),
            ("A", "Ne moreš jih povsod spremljati: »I cannot do this.«"),
            ("E", "Sin se pritožuje nad plaščem; zaupati mora, da se bo oblekel."),
            ("I", "»Not everyone will agree with him.« → časi so se spremenili."),
            ("H", "Sinu je dovolila na kolo: bil je spreten kolesar."),
            ("F", "Še bolj nevarno: vozila je za njim."),
            ("J", "Pri 18 je sama potovala po Afriki: mati jo je učila neodvisnosti."),
        ], "L", "sentences", odvecnih=1),
        GF("Exiled journalist's return to Zimbabwe", None, [
            ("How", "primer: How would I be received"),
            ("our", "»when our paths crossed«."),
            ("due / thanks", "»due to my reports«."),
            ("the", "»how the ruling party … waged«."),
            ("against / with / on", "»waged their land war against white farmers«."),
            ("decision / need / idea", "»The decision to leave«."),
            ("with", "»filled with live ammunition«."),
            ("captain / pilot", "»as the captain tells the crew«."),
            ("down / ground", "»touches down«."),
            ("whose", "»saboteurs whose passports would be seized«."),
            ("Court", "»The High Court«."),
            ("welcome / greeting", "»a warm welcome«."),
            ("nor", "»neither … nor«."),
            ("It / this", "»It is not even the Zimbabwe I fled«."),
            ("built / constructed / established", "»a dormitory town built during …«."),
            ("but", "»severe overcrowding but it was a liveable place«."),
            ("without / lacking", "»without running water«."),
            ("advantage", "»take advantage of«."),
            ("prepare / study / learn", "»to read and prepare for exams«."),
            ("up", "»containers lined up«."),
            ("as", "»as many buckets as possible«."),
            ("cooked / made / prepared / heated", "»Sadza is cooked on firewood«."),
            ("themselves", "»consider themselves well off«."),
            ("Some / Many", "»Some have died. Others …«."),
            ("shortage / supply / delivery", "»fuel shortage problems«."),
            ("those", "»only to those who can afford bribes«."),
        ], "gf"),
        CRACKNELL,
        KITAJSKA,
    ],
    2: POLA2,
    3: [
        ESEJ(ESEJ_TEME, "180–220", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 180–220 besed."),
        LIT("Discuss Holden's attitude towards female characters.", "J. D. Salinger: The Catcher in the Rye", "220–250", [
            "## Načrt eseja",
            ("Teza: Holden ženske idealizira ali obsoja; zaupa le tistim, ki so nedolžne.", "Teza, brez obnove."),
            ("Jane in Phoebe: nedolžnost, ki jo želi zaščititi.", "Prizori + razlaga."),
            ("Sally, Sunny, ženske v baru: zmeda, nelagodje, »phony«.", "Prizori + razlaga."),
            ("Sklep: odnos do žensk razkrije njegov strah pred odraslostjo.", "Brez splošnega pisanja o Salingerju."),
        ], "Esej o Holdnovem odnosu do ženskih likov s tezo, prizori in razlago; 220–250 besed, brez obnove."),
    ],
}
