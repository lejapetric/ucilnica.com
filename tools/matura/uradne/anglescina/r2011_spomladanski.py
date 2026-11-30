# Angleščina, spomladanski rok 2011 (M111-241-1-1/2/3 osnovna, M111-242-1-1/3 višja raven; pola 2 je skupna). Naloge RIC,
# rešitve po navodilih za ocenjevanje M111-241-1-4; razlage so naše. Izhodiščnih besedil in posnetkov ne objavljamo.
LETO, ROK = 2011, "spomladanski"
DATUM = "ponedeljek, 30. maj 2011"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m111-241-1-1/2011101400005228/?m=1318543252", 2: "https://www.ric.si/mma/m111-241-1-2/2011101400012078/?m=1318543280", 3: "https://www.ric.si/mma/m111-241-1-3/2011101400015193/?m=1318543311"},
    "VR": {1: "https://www.ric.si/mma/m111-242-1-1/2011101400025728/?m=1318543377", 2: "https://www.ric.si/mma/m111-241-1-2/2011101400012078/?m=1318543280", 3: "https://www.ric.si/mma/m111-242-1-3/2011101400032735/?m=1318543407"},
    "ocenjevanje": "https://www.ric.si/mma/m111-241-1-4/2011101400022297/?m=1318543342",
}
TOCKE = {("OR", 1): 57, ("OR", 2): 14, ("OR", 3): 37, ("VR", 1): 67, ("VR", 2): 14, ("VR", 3): 45}
CAS = {("OR", 1): "80 minut (40 + 40)", ("VR", 1): "80 minut (40 + 40)", ("OR", 3): "90 minut (30 + 60)", ("VR", 3): "90 minut (40 + 50)"}
DELI = {("OR", 3): {"A": "A) VODENI SPIS", "B": "B) DALJŠI PISNI SESTAVEK"},
        ("VR", 3): {"A": "A) DALJŠI PISNI SESTAVEK", "B": "B) KNJIŽEVNOST – PISNI SESTAVEK"}}

VIRI = {
    "Embracing Ontario's great outdoors and rediscovering my inner Scout": ("Adapted from The Daily Mail, 15 March 2010, by David Lewis",
        "Avtor opisuje izlet s kanuji po kanadskem parku Algonquin."),
    "Women who escape forced marriages": ("Adapted from an article in The Telegraph, 8 August 2010, by Cyrus Shahrad",
        "Članek o zatočišču za dekleta, ki bežijo pred prisilno poroko. Deli povedi A–L so pod besedilom."),
    "Italy bans the plastic water bottle along heritage coastline": ("Adapted from an article in The Telegraph, 21 September 2010, by Nick Squires",
        "Članek o prepovedi plastenk v Cinque Terre."),
    "Evolution of malaria is traced back to greatest ape": ("Adapted from an article in The Independent, 23 September 2010, by Steve Connor",
        "Članek o izvoru malarije pri gorilah. Glagoli v oklepajih so ob vrzelih."),
    "The secret of happiness: Family, friends and your environment": ("Adapted from an article in The Independent, 15 August 2010, by Rachel Shields",
        "Članek o tem, kako zapravljanje vpliva na srečo. Besede v oklepajih so ob vrzelih."),
    "Fear of lifts: 'My fear was ruling my life'": ("Adapted from an article in The Independent, 28 September 2010, by Judith Woods",
        "Avtorica opisuje terapijo za strah pred dvigali. Povedi A–L so pod besedilom."),
    "Surfing in Cornwall: The family that hangs ten together...": ("Adapted from an article in The Telegraph, 27 August 2010, by Anna Tyzack",
        "Članek o družini, ki je skupaj začela deskati na valovih."),
}

ONTARIO = SA("Embracing Ontario's great outdoors and rediscovering my inner Scout", None, [
    ("Why was the beginning of the trip untypical of scouts?", "Luxurious accommodation.", "Začeli so v razkošnem hotelu in z letalom, ne s taborjenjem."),
    ("Which hotel facility was most appreciated by the author's group?", "The bar.", "Samo »open bar« ni sprejeto."),
    ("Why does the word \"park\" appear unsuitable to describe Algonquin?", "It's too big.", "Velik je kot Wales."),
    ("Why was Algonquin Park founded?", "To protect wildlife.", "Park je nastal kot zatočišče za divje živali."),
    ("What were the participants given before setting off?", "Instructions on canoeing.", "Navodila za veslanje, kanuji, zajtrk. Samo »advice« ni dovolj."),
    ("What kept their spirits up?", "The water and crisp air.", "Voda in svež zrak sta jim vrnila občutek mladosti."),
    ("How did they relax their painful limbs?", "By swimming.", "V vodi so si spočili boleče ude."),
    ("Why did the author fail to fully follow Robin's explanations?", "Pain in his shoulders.", "Ramena so ga bolela od prenašanja kanuja."),
    ("What was the consequence of the author's wearing a cheap outfit?", "He got wet.", "Poceni oblačila niso bila nepremočljiva."),
    ("How did the group try to communicate with the wolves?", "By howling.", "Posnemali so volčje tuljenje."),
], ("Who was the trip advertised for?", "For grown-up men."))

MALARIJA = GF("Evolution of malaria is traced back to greatest ape", None, [
    ("to halt", "primer: to halt"),
    ("has killed", "Sedanji dovršnik: »so far«."),
    ("infected / being infected / having been infected", "Trpni deležnik: gorile, okužene z mikrobom."),
    ("living", "Deležnik: opice, ki živijo …"),
    ("can be discounted / could be discounted", "Trpnik z modalnim glagolom."),
    ("crossed / has crossed / had crossed", "Preteklo dejanje."),
    ("will provide / is going to provide", "Prihodnost."),
    ("has led / has been leading", "»since 2008«: sedanji dovršnik."),
    ("to happen / will happen / is going to happen", "»I expect the same to happen«."),
    ("transmitted / being transmitted", "Trpni deležnik: »transmitted by mosquitoes«."),
    ("was known", "Trpnik v pretekliku: poznali so jo že stari Kitajci."),
    ("took / had taken", "Preteklik."),
    ("is still happening / is still going to happen", "Sedanje dogajanje; »still« za pomožnikom."),
], "vb")

SRECA = GF("The secret of happiness: Family, friends and your environment", None, [
    ("contentment", "primer: contentment"),
    ("increasingly", "Prislov pred »unattractive«."),
    ("possibility", "»the possibility of a double-dip recession«."),
    ("economic", "»economic gloom«."),
    ("consumption / consumerism / consuming", "»conspicuous consumption«."),
    ("materialistic", "»less materialistic«."),
    ("growth", "»the growth in household savings«."),
    ("evidence", "»there is evidence«."),
    ("retailers", "Množina: trgovci."),
    ("recreational", "»recreational cyclists«."),
    ("wisely", "Prislov: »spending money wisely«."),
], "wf")

CAREY = REC("Peter Carey", "You will hear an interview with Peter Carey about his latest book.", None)
VULKANI = REC("Icelandic Volcanoes", "You will hear a part of a radio programme about Icelandic volcanoes.", None)
POLA2 = [
    TF(CAREY, [
        ("Carey's latest book takes place in Australia.", "F", "Najnovejša je večinoma postavljena v Ameriko."),
        ("Carey pays little attention to awards.", "F", "»Yes, they matter enormously.«"),
        ("Books Carey considers successful become bestsellers.", "F", "Nekatere, ki se mu zdijo uspešne, so se slabo prodajale."),
        ("Carey tries to avoid reading unfavourable reviews.", "T", "»I really try not to … not to read a bad review«."),
        ("Good reviews escape his mind.", "T", "Slabe si zapomni, dobrih nikoli."),
        ("In New York, people always help one another.", "T", "»accommodating each other all the time, every day«."),
        ("It was Carey's personal wish to move to New York.", "F", "Tja je hotela njegova žena."),
    ], ("Peter Carey has received many rewards.", "T")),
    LNOTE(VULKANI, [
        ("What do summer rains cause in North-East Iceland?", "Rivers to rise.", "Dež in taljenje ledu dvigneta reke."),
        ("What does the volcanic landscape remind the reporter of?", "The Moon.", "Pokrajina je kot lunino površje."),
        ("Whose training was Icelandic landscape suitable for?", "Astronauts'.", "Tam so se urili Nasini astronavti."),
        ("Why can tephra eruptions reach considerable heights?", "It's light.", "Tefra je lahka. Samo »weight« ni dovolj."),
        ("What makes the 1875 volcano eruption still noticeable?", "Eruption deposits.", "Ostanki izbruha so še vidni. Samo »ash« ni dovolj."),
        ("What is Dr. Rymer's present task?", "To measure gravity.", "Meri gravitacijo."),
        ("What does the increased amount of lava predict?", "A new eruption.", "Več lave napoveduje nov izbruh."),
    ], ("What does the closure of airports depend on?", "Wind.")),
]

ESEJ_TEME = ["Films today offer nothing but entertainment", "The level of intolerance in society is increasing"]
ESEJ_KORAKI = [
    "## Načrt",
    ("Uvod: preoblikuj trditev in povej stališče.", "How far do you agree."),
    ("1. naslov: uspešnice in posebni učinki proti filmom, ki odpirajo družbena vprašanja.", "Argument, protiargument, primer."),
    ("2. naslov: sovražni govor na spletu proti večji ozaveščenosti in pravicam manjšin.", "Primeri prepričajo."),
    ("Sklep: stališče z drugimi besedami.", ""),
]

OR = {
    1: [
        ONTARIO,
        GAPS("Women who escape forced marriages", None, {
            "A": "and they know there are people they can go to for help",
            "B": "when she eloped with a local motorbike enthusiast, Jack Briggs",
            "C": "20-year-old Aneeta could be a student like any other",
            "D": "that she cried for hours each day",
            "E": "even if those rumours are unfounded",
            "F": "her father and younger brother closed in on her",
            "G": "she describes in her 2007 autobiography, Shame",
            "H": "they were planning a marriage for me",
            "I": "but we try to make it a home for them, too",
            "J": "that the girls are depressed and mentally unstable",
            "K": "and my brother started to beat me",
            "L": "the untrained eye struggles to pick out signs of its deeper purpose",
        }, [
            ("C", "Če ne bi bilo solz, bi bila Aneeta kot vsaka študentka."),
            ("F", "Ko je začela govoriti o maturi, sta se ji oče in brat približala."),
            ("K", "Žalitve so prešle v nasilje: brat jo je začel tepsti."),
            ("D", "Dva meseca ni zapustila sobe in je vsak dan jokala."),
            ("H", "Mati ji je šepnila, da ji pripravljajo poroko."),
            ("A", "Današnji otroci poznajo pravice in vedo, kam po pomoč."),
            ("J", "Zloraba traja tako dolgo, da so dekleta potrta."),
            ("I", "Zatočišče, a skušajo ga narediti tudi za dom."),
            ("G", "Pot, ki jo opisuje v avtobiografiji Shame."),
            ("E", "Družina jo je izobčila, četudi so govorice neutemeljene."),
        ], "L", odvecnih=1),
        GF("Italy bans the plastic water bottle along heritage coastline", None, [
            ("from", "primer: banned from"),
            ("up / only / again / directly / daily / easily / anytime", "»filled up from public fountains«."),
            ("a / per / each / every", "»three million visitors a year«."),
            ("an", "»an average of«."),
            ("with", "»stamped with the logo«."),
            ("their / the / visitors' / fresh / drinking", "»replenish their water supply«."),
            ("many", "»With so many visitors«."),
            ("into", "»transformed into a dustbin«."),
            ("this / the / a / our / that", "Določilo pred »nightmare«."),
            ("on", "»a ban on selling«."),
            ("and / before / above / over", "»shopkeepers and everyone else«."),
            ("who / that", "»tourists who come here«."),
            ("in", "»in order to«."),
            ("not", "»as good as, if not better than«."),
            ("it / this / bottles", "»makes it one of the most problematic types«."),
            ("as", "»known as the North Pacific Gyre«."),
        ], "gf"),
        MALARIJA,
        SRECA,
    ],
    2: POLA2,
    3: [
        {**PIS("Letter", """Your class has seen the ADOPT YOUR OWN ANIMAL charity appeal advertised by the international wildlife charity Born Free Foundation, whose aim is to stop wild animals from suffering and to protect threatened species in the wild.
Write a letter of 100–120 words to the Foundation in which you:""", [
            "explain what animal you would like to adopt and why and",
            "describe two things your class can do to help the organisation raise money.",
        ], "100–120", [
            "## Zgradba pisma",
            ("Your address top right, date, recipient's address on the left.", "Oblika pisma (2 točki): oba naslova, datum, nagovor, pozdrav, ime in podpis."),
            ("I am writing on behalf of my class, which would like to adopt a snow leopard.", "Namen in žival."),
            ("Snow leopards are endangered, and we were moved by a documentary about them.", "1. alineja: zakaj."),
            ("We plan to hold a charity cake sale and organise a sponsored run.", "2. alineja: dve dejavnosti."),
            ("We look forward to your reply. Yours faithfully, Dominik(a) Novak", "Formalni zaključek s podpisom."),
        ], "Formalno pismo z vsemi elementi oblike, izbiro živali in dvema predlogoma; 100–120 besed.",
            glava="Prešernova 5\n1530 Srednja vas\nSlovenija\n\n30th May 2011\n\nBorn Free Foundation\n3 Grove House\nHorsham\nUK\n\nDear Sir or Madam,"), "tocke": 17},
        ESEJ(ESEJ_TEME, "220–250", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 220–250 besed."),
    ],
}

VR = {
    1: [
        ONTARIO,
        GAPS("Fear of lifts: 'My fear was ruling my life'", None, {
            "A": "None came, and a minute later we were in the lobby, lift-gazing.",
            "B": "Obediently, I tapped, and it worked.",
            "C": "Interestingly, I came off the phone much more relaxed about life in general.",
            "D": "Without doubt, it has been a step in the wrong direction.",
            "E": "They comprise depression, panic attacks, low self esteem and addictions.",
            "F": "The doors slid shut, and it was ok.",
            "G": "Alone in the lift, I wondered briefly what all the fuss was about.",
            "H": "Since I live in rural Devon, this isn't a constant problem.",
            "I": "Charmed by this personal welcome, I soon realised it was practical.",
            "J": "It was like a big sister watching over me, said Parker.",
            "K": "Namely, somewhere that gives me a feeling of great space.",
            "L": "He is an osteopath, NLP practitioner and creator of the Lightning Process.",
        }, [
            ("E", "»all kinds of disorders« → našteje jih."),
            ("H", "Ker živi na podeželju, dvigala niso stalna težava; »However, when I do venture into …«."),
            ("C", "Po pogovoru po telefonu je bila bolj sproščena; »I may have been hypnotised«."),
            ("I", "Parker jo je osebno pospremil po stopnicah: prijazno in praktično."),
            ("K", "Pozitivna situacija: kraj, kjer čuti velik prostor."),
            ("B", "Ko je tapnila na tisto mesto, je občutek prišel nazaj."),
            ("A", "Pričakovanega napada panike ni bilo; nato sta gledala dvigala."),
            ("F", "Vrata so se zaprla in bilo je v redu."),
            ("G", "Sama v dvigalu se je čudila, zakaj je bilo vse to."),
            ("J", "Vizualizacija starejše, modrejše sebe: kot velika sestra."),
        ], "L", "sentences", odvecnih=1),
        GF("Surfing in Cornwall: The family that hangs ten together...", None, [
            ("to", "primer: strapped to the roof"),
            ("off / driving / heading / going / travelling / headed / coming", "»we’re off to north Devon«."),
            ("which", "»Surfin’ USA, which sounds dated«."),
            ("choice / option / alternative / say / objection / complaints", "»we have no choice«."),
            ("Although / Though / Because / Since / As", "4. in 5. vrzel sta povezani: »Although … never« ali »Because … sometimes«."),
            ("never / rarely / occasionally / sometimes / often / usually", "Mora se ujemati s 4. vrzeljo."),
            ("As / Being / Keen", "»As teenagers, we dabbled …«."),
            ("and / than / or", "»sporting the fleece … and occasionally renting a bodyboard«."),
            ("what", "»what was supposed to be a walk«."),
            ("into", "»turned into an hour’s body boarding«."),
            ("it", "»given it was my father … who suggested it«."),
            ("no / anything", "»We could hardly say no«."),
            ("all / also / both / enthusiastically / even / each / finally", "»we’ve all bought our own suits«."),
            ("there", "»there he is, on the crest of the wave«."),
            ("see / observe / watch / notice / meet", "»when they see him marching«."),
            ("who / that / to", "»lookalikes out there who ride point breaks«."),
            ("each", "»They look at each other«."),
            ("not / hardly", "»it’s not just lust«."),
            ("those / all", "»for those of us who can’t«."),
            ("a / the", "»a cleaner, family-orientated … scene«."),
            ("at / from", "»a surf instructor at the Extreme Academy«."),
            ("number / crowd / percentage / wave", "»an increasing number of professionals«."),
            ("escape / overcome / fight / relieve / ease / forget / reduce / beat / …", "»escape the stresses and strains«."),
            ("only", "»Not only can they …«: inverzija."),
            ("back / directly / straight / off / home / …", "»fly back to London«."),
            ("restaurants / cafes / bars / pubs / stalls / …", "»good beach restaurants serving fresh local food«."),
        ], "gf"),
        MALARIJA,
        SRECA,
    ],
    2: POLA2,
    3: [
        ESEJ(ESEJ_TEME, "180–220", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 180–220 besed."),
        LIT("Discuss Holden's fear of change.", "J. D. Salinger: The Catcher in the Rye", "220–250", [
            "## Načrt eseja",
            ("Teza: Holden se boji sprememb, ker zanj pomenijo izgubo nedolžnosti.", "Teza, brez obnove."),
            ("Prirodoslovni muzej, kjer vse ostane enako; vprašanje o racah v Central Parku.", "Prizori + razlaga."),
            ("Allie, Phoebe, želja, da bi bil lovilec v rži.", "Prizori + razlaga."),
            ("Vrtiljak: spozna, da otrok ne more ustaviti.", "Brez splošnega pisanja o Salingerju."),
        ], "Esej o Holdnovem strahu pred spremembami s tezo, prizori in razlago; 220–250 besed, brez obnove."),
    ],
}
