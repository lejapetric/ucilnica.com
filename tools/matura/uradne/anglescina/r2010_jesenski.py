# Angleščina, jesenski rok 2010 (M102-241-1-1/2/3 osnovna, M102-242-1-1/3 višja raven; pola 2 je skupna). Naloge RIC,
# rešitve po navodilih za ocenjevanje M102-241-1-4; razlage so naše. Izhodiščnih besedil in posnetkov ne objavljamo.
# Starejša zgradba izpita: pola 1 traja 80 minut in ima v delu B tri naloge, pola 3 OR ima vodeni spis (pismo, 17 točk).
LETO, ROK = 2010, "jesenski"
DATUM = "petek, 27. avgust 2010"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m102-241-1-1/2011101313295150/?m=1318505391", 2: "https://www.ric.si/mma/m102-241-1-2/2011101313302262/?m=1318505422", 3: "https://www.ric.si/mma/m102-241-1-3/2011101313310865/?m=1318505469"},
    "VR": {1: "https://www.ric.si/mma/m102-242-1-1/2011101313330553/?m=1318505585", 2: "https://www.ric.si/mma/m102-241-1-2/2011101313302262/?m=1318505422", 3: "https://www.ric.si/mma/m102-242-1-3/2011101313333426/?m=1318505614"},
    "ocenjevanje": "https://www.ric.si/mma/m102-241-1-4/2011101313321376/?m=1318505533",
}
TOCKE = {("OR", 1): 57, ("OR", 2): 14, ("OR", 3): 37, ("VR", 1): 67, ("VR", 2): 14, ("VR", 3): 45}
CAS = {("OR", 1): "80 minut (40 + 40)", ("VR", 1): "80 minut (40 + 40)", ("OR", 3): "90 minut (30 + 60)", ("VR", 3): "90 minut (40 + 50)"}
DELI = {("OR", 3): {"A": "A) VODENI SPIS", "B": "B) DALJŠI PISNI SESTAVEK"},
        ("VR", 3): {"A": "A) DALJŠI PISNI SESTAVEK", "B": "B) KNJIŽEVNOST – PISNI SESTAVEK"}}

VIRI = {
    "'Are we here just for your amusement?'": ("Adapted from an article in The Guardian, 25 July 2009, by John Vidal",
        "Članek o tem, kako turizem ogroža pleme Jarawa na Andamanskih otokih in pleme Mursi v Etiopiji."),
    "My Gypsy childhood": ("Adapted from an article in The Guardian, 7 September 2009, by Roxy Freeman",
        "Avtorica opisuje otroštvo v romski družini brez šole. Deli povedi A–L so pod besedilom."),
    "World's end: A journey to Spain's wild western edge": ("Adapted from an article in The Independent, 12 September 2009, by Ben Crichton",
        "Potopis o romarski poti v Santiago de Compostela in rtu Finisterre. Povedi A–L so pod besedilom."),
    "From pianist to carer in a couple of hours": ("Adapted from an article in The Telegraph, 20 April 2009, by Cassandra Jardine",
        "Članek o pianistu, ki skrbi za ženo po možganski kapi."),
    "By 2050, 25m more children will go hungry as climate change leads to food crisis": ("Adapted from an article in The Guardian, 30 September 2009, by Suzanne Goldenberg",
        "Članek o poročilu, po katerem bodo podnebne spremembe povzročile pomanjkanje hrane."),
    "I live without cash – and I manage just fine": ("Adapted from an article in The Guardian, 28 October 2009, by Mark Boyle",
        "Avtor opisuje leto življenja brez denarja. Glagoli v oklepajih so ob vrzelih."),
    "Priceless assets? Supply chain": ("Adapted from an article in The Guardian, 28 October 2009, by David Adam",
        "Članek o vrednotenju storitev narave v gospodarstvu. Besede v oklepajih so ob vrzelih."),
}

JARAWA = SA("'Are we here just for your amusement?'", None, [
    ("Who sees the Jarawa as a commercial potential?", "Local companies / Barefoot India / Tourist agencies.", "Vprašanje je »kdo«: podjetja, ki vozijo turiste gledat pleme. Samo »tourism« ali »tourists« ni sprejeto."),
    ("What enables the Jarawa's communication with the outer world?", "Hindi.", "Nekateri so se naučili nekaj hindijščine; sprejeta sta tudi jezik in cesta."),
    ("Who has dictated the speed of the Jarawa's merging with the modern world?", "The Jarawa themselves.", "»at the Jarawa's own pace and volition«."),
    ("Who gave Barefoot the right to spread tourism near the Jarawa territory?", "The High Court.", "Barefoot je dobil sodni spor; sprejeta je tudi država. »High Court case« ni sprejeto, ker je to primer, ne kdo."),
    ("Why are Western diseases fatal for indigenous peoples?", "Little or no immunity.", "Izolirana plemena niso odporna proti gripi in ošpicam."),
    ("What will Barefoot's guests be forbidden to do?", "Exploit the Jarawa.", "»would not allow any exploitation of Jarawa … from any of its guests«."),
    ("According to Barefoot, what is its influence in the area like?", "Positive.", "»an extremely positive impact«."),
    ("What do some Mursi women use for facial decoration?", "A clay plate.", "Glinast krožnik v ustnici. Samo »piercing« ni sprejeto."),
    ("What consequences is the new dam likely to bring?", "Floods.", "»a giant dam flooding much of their lands«."),
    ("What forces the Mursi to interact with tourists?", "Difficult financial situation.", "»They are short of everything and cash is important.« Samo »they ask for money« ni sprejeto."),
], ("What were the first Jarawa's contacts with civilisation reduced to?", "Short visits."))

BOYLE = GF("I live without cash – and I manage just fine", None, [
    ("gave up", "primer: gave up"),
    ("hadn't been", "Tretji pogojnik: »if it hadn't been for …, I'd probably have ended up …«."),
    ("was taught / had been taught", "Trpnik: iz filma se je naučil lekcijo (»I was taught one huge lesson«)."),
    ("realise", "»made me realise«: po »make« pride nedoločnik brez »to«."),
    ("wondered / were wondering", "Pripoved v pretekliku: »We were looking …« in »We wondered …«."),
    ("seeing / having seen", "Deležnik: zdravnik gleda pacienta in vidi le simptome."),
    ("to become", "»decided to become«."),
    ("(will) have / are having", "Splošno dejstvo o sedanjosti: vpliv, ki ga imajo naši nakupi."),
    ("(have) increased", "»in recent years«: sedanji dovršnik."),
    ("embodied", "Trpni deležnik: trpljenje, vsebovano v stvareh, ki jih kupujemo."),
    ("grew", "Drugi pogojnik: »If we grew …, we wouldn't waste …«."),
    ("to give up", "»have to give up«."),
    ("To get", "Namen na začetku povedi: »To get around, I had a bike«."),
], "vb")

NARAVA = GF("Priceless assets? Supply chain", None, [
    ("agreement", "primer: agreement"),
    ("participant", "Oseba: »One participant at the seminar said …«."),
    ("disappearing", "Pridevniški deležnik pred samostalnikom: »the disappearing bees«, kot »vanishing« v nadaljevanju."),
    ("relevant", "Pridevnik po »only really«: pomembno le, če delaš v sadovnjaku."),
    ("beneficial", "Pridevnik pred »way«: »a more beneficial way«."),
    ("management", "Samostalnik: »flood risk management«."),
    ("revolutionise / revolutionize", "Glagol po »to«."),
    ("Currently", "Prislov na začetku povedi: trenutno prevladuje živinoreja."),
    ("cautiously", "Prislov pred glagolom »suggests«."),
    ("controversial", "Pridevnik pred »concept«."),
    ("effectively", "Prislov: »to be effectively rewarded«."),
], "wf")

NETOPIRJI = REC("Vampire bats", "You will hear a recording about vampire bats.", None)
SPANJE = REC("Parasomnias", "You will hear a programme about sleeping disorders.", None)
POLA2 = [
    TF(NETOPIRJI, [
        ("Mark Ferns has been vaccinated against several diseases.", "T", "»jabs for yellow fever and rabies«: cepljenja proti več boleznim."),
        ("People are safe from vampire bat bites.", "F", "»it's said that they even bite humans«."),
        ("Mark's team intends to research biting habits of vampire bats.", "T", "Snemajo, da bi bolje razumeli, kako netopirji grizejo."),
        ("Some people from the Caribbean state they have signs of vampire bat bites.", "T", "Družina na otoku trdi, da so jo ugriznili, in ima brazgotine."),
        ("The vampire bats on the island have found a new source of food.", "T", "Po ciklonu ni bilo več živine, zato so ljudje postali glavna hrana."),
        ("The first attempt to attract the vampire bats was successful.", "F", "»after three nights of waiting there's been no bite«."),
        ("A vampire bat tore off a piece of Mark's flesh.", "T", "»quite a chunk of flesh missing from the tip of the finger«."),
    ], ("Mark Ferns is going to put his life in danger.", "T")),
    LNOTE(SPANJE, [
        ("What did Mike accuse his mother of?", "Lying.", "Rekel je, da mu je lagala. Napačno zapisano »laying« ni sprejeto."),
        ("How did Mike's mum prevent an accident one night?", "She hid the knives.", "Skrila je vse ostre nože v kuhinji."),
        ("How do people behave when walking in sleep?", "As though they were awake.", "Možgani spijo, a se človek vede, kot da je buden."),
        ("What did Mike have to write?", "A sleep diary.", "Dnevnik spanja; sprejet je tudi »log«, ne pa »blog«."),
        ("What was a major cause of Mike's sleepwalking?", "Lack of sleep.", "Premalo spanja; sprejeti so tudi kofeinski napitki."),
        ("How long did it take Mike to get better?", "Not long.", "Starši so bili presenečeni, kako hitro se je izboljšalo."),
        ("What medicines did Mike get to overcome his problems?", "None.", "»he didn't have to go on any medication«."),
    ], ("What kind of sleeping disorder did Mike have?", "Sleep walking.")),
]

ESEJ_TEME = ["Nobody is an island entire of itself", "We are drowning in information and starving for knowledge"]
ESEJ_KORAKI = [
    "## Načrt",
    ("Uvod: preoblikuj trditev in povej stališče.", "How far do you agree. Pri 1. naslovu je »otok« metafora: dobesedno razumevanje dobi 0 točk za vsebino."),
    ("1. naslov: človek kot družbeno bitje (družina, prijatelji, skupnost) proti ljudem, ki živijo osamljeno.", "Argument, protiargument, primer."),
    ("2. naslov: poveži oba dela: obilica nepomembnih podatkov še ni znanje.", "Primeri prepričajo."),
    ("Sklep: stališče z drugimi besedami.", ""),
]

OR = {
    1: [
        JARAWA,
        GAPS("My Gypsy childhood", None, {
            "A": "while living for free on land that doesn't belong to them",
            "B": "or asked for them as birthday presents",
            "C": "maybe I would have remained unaware of the way we were described",
            "D": "and my skin would blister on contact with it",
            "E": "because formal education is not a priority in our culture",
            "F": "I have to put down roots",
            "G": "I would have no mathematical ability whatsoever",
            "H": "to hurl abuse and throw stones at us",
            "I": "if people are unaware of what is being written about them",
            "J": "but I could milk a goat and ride a horse",
            "K": "and we would huddle up around a wood burner in one of the caravans",
            "L": "she looked even more scornful",
        }, [
            ("E", "»Many … never attend school, while others are illiterate« + razlog: šola v njihovi kulturi ni prednostna."),
            ("J", "Kontrast z »but«: ni poznala poštevanke, znala pa je pomolsti kozo."),
            ("D", "Alergija na tekočino v stebelnih narcis: »it« = tekočina, koža se je mehurjasto vnela."),
            ("K", "Dež je bil prekletstvo, zato so se stisnili ob peč v prikolici."),
            ("G", "»If it wasn't for them, I would have …«: brez kart ne bi znala računati."),
            ("B", "Knjige je kupovala v dobrodelnih trgovinah »or asked for them« za rojstni dan."),
            ("H", "Otroci so prihajali čez polje, da bi jih zmerjali; brat potem razloži, zakaj so bili jezni."),
            ("C", "»If it hadn't been for literature, maybe I would have remained unaware …«: tretji pogojnik."),
            ("A", "Predsodek: nikoli ne prispevajo k družbi, živijo pa zastonj na tuji zemlji."),
            ("I", "Nepismenost: če ljudje ne vedo, kaj se piše o njih, tega ne morejo izpodbijati."),
        ], "L", odvecnih=1),
        GF("From pianist to carer in a couple of hours", None, [
            ("in", "primer: in south London"),
            ("who / that", "Oziralni zaimek za osebo: »a concert pianist who needs to practise«."),
            ("it", "»she edges along it«: ob drogu (barre)."),
            ("when / as / before", "Časovni veznik: »when Delphine was suddenly taken ill«."),
            ("as", "»as a bronze medal winner«: v vlogi dobitnika medalje."),
            ("in", "»much in demand«: zelo iskana."),
            ("what / how", "»to see what she was doing«."),
            ("which", "Oziralni zaimek za cel stavek: »…, which shocked him deeply«."),
            ("off", "»cut off«: oskrba s krvjo je bila prekinjena."),
            ("her", "»in her fifties«."),
            ("no", "»There had been no indication«."),
            ("there", "»where there was a young woman in the same ward«."),
            ("but / though", "Kontrast: solisti so sebični, »but not Saba«."),
            ("from", "»emerged from hospital«."),
            ("Since", "»Since 2004 he has cared …«: sedanji dovršnik."),
            ("so", "»so difficult that …«."),
        ], "gf"),
        BOYLE,
        NARAVA,
    ],
    2: POLA2,
    3: [
        {**PIS("Letter", """You have found an internet site advertising a summer scout camp in Wales organised by Scouts International.
As the number of participants is limited, write a letter of application of about 100–120 words in which you:""", [
            "give two reasons why you want to join the camp and",
            "explain which two activities you would like to participate in and why.",
        ], "100–120", [
            "## Zgradba pisma",
            ("Your address top right, date, recipient's address on the left.", "Oblika pisma: oba naslova, datum, nagovor, pozdrav, ime in podpis."),
            ("I am writing to apply for a place at your summer scout camp in Wales.", "Namen. Prijaviš sebe, ne otroka ali nekoga drugega (sicer –1 točka); ne prijavljaj se za službo."),
            ("I would like to improve my English and meet young people from other countries.", "1. alineja: dva razloga."),
            ("I would love to try kayaking, because I enjoy water sports, and orienteering, because …", "2. alineja: dve dejavnosti in zakaj. Ne samo predlogi dejavnosti; »summer camp« ni »campsite«."),
            ("I look forward to hearing from you. Yours sincerely, Dominik(a) Novak", "Nagovor je z imenom (Dear Ms Duggit), zato »Yours sincerely«."),
        ], "Prošnja za udeležbo na taboru z obliko pisma, dvema razlogoma in dvema dejavnostma z utemeljitvijo; 100–120 besed.",
            glava="Prešernova 5\n1530 Srednja vas\nSlovenija\n\n27th August 2010\n\nMs Marjorie Duggit\n58 Windward Lane\nDH1 Durham\nUnited Kingdom\n\nDear Ms Duggit,"), "tocke": 17},
        ESEJ(ESEJ_TEME, "220–250", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 220–250 besed."),
    ],
}

VR = {
    1: [
        JARAWA,
        GAPS("World's end: A journey to Spain's wild western edge", None, {
            "A": "It reminded me of the engaging atmosphere peculiar to a city hosting a marathon.",
            "B": "Its original purpose was to mask the potent odour of hundreds of devout but not particularly well-washed medieval souls.",
            "C": "Thus the city and cathedral of Santiago were built.",
            "D": "Confessional booths line the nave and kneeling pilgrims ask for forgiveness.",
            "E": "Its remarkable west facade captures in stone the conflicting Spanish characteristics.",
            "F": "What better news in time of war than that an apostle, known in Spanish as Santiago, has joined your ranks?",
            "G": "From here most crossed Northern Spain by the same route, known as the Camino Francés.",
            "H": "By the time they reached Galicia they had spent more than a month walking.",
            "I": "The shorter one leads down to the crypt where his reputed bones remain.",
            "J": "It now provides shelter to paying guests.",
            "K": "A place that provided the Spanish state with its religious DNA now seems largely uninterested in the affairs of the peninsula.",
            "L": "War was raging in Iberia.",
        }, [
            ("F", "Najdba kosti sv. Jakoba med vojno: kakšna boljša novica, kot da se ti pridruži apostol."),
            ("C", "Kristjani so se hoteli oddolžiti mučencu, zato so zgradili mesto in katedralo; nato se rodi romanje."),
            ("G", "Poti so se srečale v St-Jean-Pied-de-Port; »From here« jih vodi po Camino Francés, »this route« v naslednjem odstavku."),
            ("H", "Dolga hoja čez planote; žulji so se že spremenili v trdo kožo, ko so prišli do Galicije."),
            ("A", "Neznanci stiskajo roke prišlekom: vzdušje kot ob maratonu."),
            ("E", "Opis katedrale; nadaljuje z granitom na fasadi."),
            ("D", "Mračna notranjost in ladja; »A religious scene which hasn't changed much from the Middle Ages« opisuje spovednice."),
            ("I", "»The longer of the two queues« → »The shorter one« vodi v kripto."),
            ("B", "Ogromna kadilnica: prvotni namen je bil prikriti smrad romarjev."),
            ("J", "Najstarejši hotel na svetu zdaj sprejema plačljive goste; »However, it hasn't entirely abandoned its original remit«."),
        ], "L", "sentences", odvecnih=1),
        GF("By 2050, 25m more children will go hungry as climate change leads to food crisis", None, [
            ("more", "primer: more"),
            ("shortage(s) / lack / crisis / deficit / scarcity / deprivation", "»food shortages and soaring prices«."),
            ("according", "»according to the report«."),
            ("those", "Zamenja »children«: »fewer calories than those in 2000«."),
            ("in / towards", "»progress in reducing child malnutrition«."),
            ("by", "»by combining climate and agricultural models«: način."),
            ("to", "»led to rioting«."),
            ("last", "»last week«."),
            ("since", "»its second since last year's riots«."),
            ("institutions / banks / organisations / investors / corporations", "»the World Bank and other institutions«."),
            ("crisis / trouble / danger / jeopardy / chaos / flux", "»still in crisis«."),
            ("due / victim", "»fallen due to the economic crisis«."),
            ("even", "»even without global warming«."),
            ("which", "»during which development aid has been diverted«."),
            ("certainly / always / definitely / surely", "Prislov med »almost« in »guarantee«."),
            ("how / where / whether / plans", "»began discussing how to invest«."),
            ("signs / lots", "»showing signs of vulnerability«."),
            ("linked / due / related", "»drought linked to climate change«."),
            ("on", "»on behalf of«."),
            ("it / this", "»The charity called it the worst humanitarian crisis«."),
            ("a", "»for a decade«."),
            ("from / severe", "»suffering from malnutrition«."),
            ("out", "»singled out«."),
            ("at", "»at risk of«."),
            ("because", "»because of climate change«."),
            ("food / agricultural / crop(s) / farm / quality", "»higher food production«."),
        ], "gf"),
        BOYLE,
        NARAVA,
    ],
    2: POLA2,
    3: [
        ESEJ(ESEJ_TEME, "180–220", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 180–220 besed."),
        LIT("Discuss Christopher's perception of the supernatural.", "Mark Haddon: The Curious Incident of the Dog in the Night-Time", "220–250", [
            "## Načrt eseja",
            ("Teza: Christopher nadnaravno presoja »znanstveno«, z logiko in dokazi.", "Teza, brez obnove."),
            ("Bog, nebesa, fotografija vil, Doylovo »sporazumevanje« z mrtvim sinom.", "Prizori + razlaga."),
            ("Protislovje: barve avtomobilov napovedujejo dober ali slab dan, kar je vraževerje.", "Kot nadnaravno ne štejejo težave z lažmi, metaforami ali odnos do vesolja."),
            ("Sklep: kaj to pove o njegovem razumevanju sveta.", "Brez splošnega pisanja o Haddonu."),
        ], "Esej o Christopherjevem razumevanju nadnaravnega s tezo, primeri in razlago; 220–250 besed, brez obnove."),
    ],
}
