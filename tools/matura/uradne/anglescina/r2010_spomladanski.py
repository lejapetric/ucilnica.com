# Angleščina, spomladanski rok 2010 (M101-241-1-1/2/3 osnovna, M101-242-1-1/3 višja raven; pola 2 je skupna). Naloge RIC,
# rešitve po navodilih za ocenjevanje M101-241-1-4; razlage so naše. Izhodiščnih besedil in posnetkov ne objavljamo.
# Starejša zgradba izpita: pola 1 traja 80 minut in ima v delu B tri naloge, pola 3 OR ima vodeni spis (pismo, 17 točk).
LETO, ROK = 2010, "spomladanski"
DATUM = "sobota, 29. maj 2010"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m101-241-1-1/2010101310223519/?m=1286958155", 2: "https://www.ric.si/mma/m101-241-1-2/2010101310225569/?m=1286958175", 3: "https://www.ric.si/mma/m101-241-1-3/2010101310232145/?m=1286958201"},
    "VR": {1: "https://www.ric.si/mma/m101-242-1-1/2010101310241431/?m=1286958254", 2: "https://www.ric.si/mma/m101-241-1-2/2010101310225569/?m=1286958175", 3: "https://www.ric.si/mma/m101-242-1-3/2010101310243749/?m=1286958277"},
    "ocenjevanje": "https://www.ric.si/mma/m101-241-1-4/2010101310234509/?m=1286958225",
}
TOCKE = {("OR", 1): 57, ("OR", 2): 14, ("OR", 3): 37, ("VR", 1): 67, ("VR", 2): 14, ("VR", 3): 45}
CAS = {("OR", 1): "80 minut (40 + 40)", ("VR", 1): "80 minut (40 + 40)", ("OR", 3): "90 minut (30 + 60)", ("VR", 3): "90 minut (40 + 50)"}
DELI = {("OR", 3): {"A": "A) VODENI SPIS", "B": "B) DALJŠI PISNI SESTAVEK"},
        ("VR", 3): {"A": "A) DALJŠI PISNI SESTAVEK", "B": "B) KNJIŽEVNOST – PISNI SESTAVEK"}}

VIRI = {
    "Indonesia: in search of Salty Sam": ("Adapted from an article in The Independent, 8 October 2006, by Jenny Cockle",
        "Pamela Stephenson pripoveduje, kako je odplula po sledeh svojega prednika."),
    "High and mighty in Peru": ("Adapted from an article in The Independent, 28 July 2007, by Graham Hoyland",
        "Potopis o novi poti čez Ande do Machu Picchuja. Deli povedi A–L so pod besedilom."),
    "Modern India: in the hands of fate": ("Adapted from an article in The Independent, 29 July 2007, by S Kane",
        "Avtor opisuje snemanje dokumentarca o sodobni Indiji. Povedi A–L so pod besedilom."),
    "The giant lion-eating chimps": ("Adapted from an article in The Guardian, 14 July 2007, by James Randerson",
        "Članek o velikih šimpanzih iz Konga."),
    "An appeal for your help this Christmas": ("Adapted from an article in The Independent, 4 December 2007, by Paul Vallely",
        "Članek o božični dobrodelni akciji za otroke v Sierra Leone."),
    "Attack on Lawrence memorial 'was racist'": ("Adapted from an article in The Independent, 15 February 2008, by Jerome Taylor",
        "Članek o napadu na center Stephena Lawrenca. Glagoli v oklepajih so ob vrzelih."),
    "Modern technology solves mystery of iceman's death": ("Adapted from an article in The Independent, 7 June 2007, by Steve Connor",
        "Članek o tem, kako je umrl ledeni mož Ötzi. Besede v oklepajih so ob vrzelih."),
}

SAM = SA("Indonesia: in search of Salty Sam", None, [
    ("Why did Salty Sam set sail for Indonesia?", "To trade spices.", "Trgoval je po stari poti začimb. Trgovanje s soljo ali opijem ni sprejeto."),
    ("Who ruined the family myth?", "Trudy.", "Rekla je, da ni šlo za upor, ampak za pirate. »Billy and Trudy« ni sprejeto."),
    ("What do Trudy and Pamela have in common?", "Ancestors on the same ship.", "Trudyjin prednik je bil na isti ladji (Rosalie). Samo ime ladje ali knjige ni dovolj."),
    ("What did the initial irritation grow into?", "An obsession.", "»it became an obsession to find out what really happened«. Samo »curiosity« ni sprejeto."),
    ("What was the Stephenson family secret?", "Maori great-grandmother.", "Šele pri dvajsetih je izvedela, da je bila prababica Maorka."),
    ("What was supposedly the Rosalie's secret cargo?", "Opium.", "Neuradno je verjetno vozil opij. »Opium and salt« ni sprejeto."),
    ("Why is it risky to sail in Indonesian waters?", "Pirates.", "Še vedno grozi piratstvo; sprejete so tudi nevarne, nekartirane vode."),
    ("What could Indonesian authorities mistake Pamela's crew for?", "Treasure-hunters.", "Bala se je, da jih ne bodo ločili od lovcev na zaklade."),
    ("Why could the crew be put behind bars?", "Because of weapons.", "Na krovu so imeli orožje; sprejeta je tudi zamenjava z lovci na zaklade."),
    ("How did many sailors make money in Salty Sam's time?", "By running opium.", "»Most people were [running opium] back then if they were interested in making money.«"),
], ("How was Salty Sam related to Pamela?", "He was her great-great grandfather."))

LAWRENCE = GF("Attack on Lawrence memorial 'was racist'", None, [
    ("was built", "primer: was built"),
    ("to have struck", "»are believed to have struck«: dovršni nedoločnik za preteklo dejanje."),
    ("dedicated", "Trpni deležnik: okna, posvečena Stephenovi materi."),
    ("drew", "Preteklik: »immediately drew condemnation«."),
    ("to establish", "»fought to establish«."),
    ("(had) hoped / had been hoping / was hoping", "Pot, ki ji je Stephen upal slediti pred smrtjo."),
    ("being attacked / having been attacked", "Po predlogu »after« pride -ing; trpnik, ker so napadli njega."),
    ("have never been brought / were never brought / will never be brought", "Trpnik: »brought to justice«."),
    ("live", "Sedanjik, množina: »still live in the area«."),
    ("(has) led", "»accused … and led to a major overhaul«."),
    ("to be", "»This seems to be«."),
    ("committed", "Trpni deležnik: »people committed to equality«."),
    ("has been targeted", "»the fourth time that …«: sedanji dovršnik v trpniku."),
], "vb")

OTZI = GF("Modern technology solves mystery of iceman's death", None, [
    ("medical", "primer: medical"),
    ("loss", "»huge loss of blood«."),
    ("effective", "Pridevnik pred »hospital treatment«."),
    ("frozen", "»his frozen body«."),
    ("Initially", "Prislov na začetku povedi."),
    ("powerful", "Pridevnik pred »pharmacological properties«."),
    ("originally", "»It was originally thought«."),
    ("bleed", "Glagol: »causing him to bleed to death«."),
    ("addition", "»In addition«."),
    ("proof", "Samostalnik: »Such obvious proof«."),
    ("destructive", "Pridevnik pred »autopsy«."),
], "wf")

KROKODILI = REC("Cuban crocodiles", "You will hear a programme about Cuban crocodiles.", None)
BALLARD = REC("Love for oceans", "You will hear an interview with Bob Ballard.", None)
POLA2 = [
    TF(KROKODILI, [
        ("The programme focuses mainly on breeding the beasts in captivity.", "F", "»We're not satisfied just to breed animals in captivity«: cilj je ohranitev v naravi."),
        ("The aim is to colonise new areas with crocodiles.", "F", "Krokodile vračajo v njihov stari habitat (»re-colonise their old habitat«)."),
        ("Only large young animals are released back to nature.", "F", "Izpustili so živali različnih starosti, spolov in velikosti."),
        ("There are no poisonous snakes in the swamps.", "T", "»At least there are no venomous snakes to worry about.«"),
        ("The female crocodiles look for shady places to hide their eggs.", "T", "Samica poišče senčno mesto ob reki za gnezdo."),
        ("Crocodile eggs are very fragile.", "F", "Lupina je trda in usnjata."),
        ("The baby crocodile will be a male if the temperature of the sand is optimal.", "T", "Za samce so potrebne optimalne temperature."),
    ], ("A computer dating scheme is used to help crocodiles survive.", "T")),
    LNOTE(BALLARD, [
        ("What do oceans represent to Bob Ballard?", "The biggest wilderness.", "Tudi največji muzej na Zemlji. »He fell in love« ni sprejeto."),
        ("Why was Bob's interest in oceanography unusual?", "He was born in Kansas.", "»a landlocked boy from Wichita, Kansas«: daleč od morja."),
        ("How did the book about Captain Nemo influence Bob?", "He wanted to be Nemo.", "Knjiga je vplivala na izbiro poklica. Samo »fell in love« ni sprejeto."),
        ("What sort of a base was there in San Diego?", "A submarine base.", "»the USA submarine base«. Samo »US base« ni dovolj."),
        ("Besides being an oceanographer, what is Bob's other profession?", "Naval officer.", "Samo »officer« ni sprejeto."),
        ("What is Bob's second main interest focused on?", "Human history beneath the sea.", "Iskanje razbitin, npr. Titanika."),
        ("Which time of the year does Bob usually set off on his explorations?", "In summer.", "»every summer, I head off to the big museum«."),
    ], ("In what condition were the shipwrecks that Bob Ballard's team found?", "Almost perfectly preserved.")),
]

ESEJ_TEME = ["Saving nature threatens profit", "Surveillance cameras should be forbidden in our schools"]
ESEJ_KORAKI = [
    "## Načrt",
    ("Uvod: preoblikuj trditev in povej stališče.", "How far do you agree. Piši razpravljalno, z jasno povezavo z naslovom."),
    ("1. naslov: poveži varstvo narave in dobiček (čistilne naprave so drage, a zelena proizvodnja odpira nova delovna mesta).", "Samo o ekologiji ali samo o gospodarstvu ni dovolj."),
    ("2. naslov: zasebnost dijakov proti preprečevanju tatvin in nasilja.", "Ne piši splošno o kamerah ali o šoli."),
    ("Sklep: stališče z drugimi besedami.", ""),
]

OR = {
    1: [
        SAM,
        GAPS("High and mighty in Peru", None, {
            "A": "and we were looking for an interesting alternative",
            "B": "this appears to be perfectly legal",
            "C": "and we set off to climb over the Andes",
            "D": "because we felt hungry",
            "E": "and many of the fitted dry-stone Inca walls have survived",
            "F": "the fireflies started flashing",
            "G": "requires some mechanical help",
            "H": "I didn't mind the tents next to the building site",
            "I": "they were used as high-altitude plant nurseries",
            "J": "standing at the edge of a terrace",
            "K": "as I floated on my back and gazed up at the sky",
            "L": "I worked my way up river along a stony shore",
        }, [
            ("K", "V vroči vodi je plaval na hrbtu in gledal v nebo."),
            ("F", "Ko se je stemnilo, so zasvetile kresnice; netopirji so jih lovili (»snapping them up«)."),
            ("A", "Klasična pot je prenatrpana, zato so iskali drugo."),
            ("E", "Mesto stoji na inkovskih temeljih; »They generally come up to about waist height« = zidovi."),
            ("I", "»It is thought that …«: terase so bile rastlinjaki na višini."),
            ("C", "Začela se je prava odprava: vzpon čez Ande."),
            ("H", "Kot izkušenemu plezalcu mu šotori ob gradbišču niso bili v napoto."),
            ("B", "Kokini listi so vir kokaina, a so videti povsem zakoniti."),
            ("G", "Do Machu Picchuja je treba z vlakom: »mechanical help«."),
            ("J", "Stal je na robu terase, ko se je obrnil in videl turiste."),
        ], "L", odvecnih=1),
        GF("The giant lion-eating chimps", None, [
            ("that", "primer: that"),
            ("the", "»the Democratic Republic of Congo«."),
            ("of", "»the heart of the animals' range«."),
            ("a / one", "»a handful of scientists«."),
            ("out", "»turned out to be«."),
            ("it", "»and, it seems, a taste for big cat flesh«."),
            ("after / for / by", "»named after a local town«."),
            ("one / two / some / all / many / most / several", "»one of his trackers«."),
            ("What / All", "»What we have found is …«."),
            ("them / chimps", "»take photos of them«."),
            ("were", "Trpnik: »We were told«."),
            ("who / that", "»one of our trackers who goes out there«."),
            ("there / through / in", "»Getting there«."),
            ("not", "»not to mention«."),
            ("these / other / those / some / most / many / few / all / here", "»these animals were happy to approach him«; »the« ni sprejeto."),
            ("in / into", "»bed down … in nests on the ground«."),
        ], "gf"),
        LAWRENCE,
        OTZI,
    ],
    2: POLA2,
    3: [
        {**PIS("Letter", """You were travelling with your classmates in Britain. Arriving in Windsor you discovered that the rooms you had booked were not available.
Returning back home, write a letter of 100–120 words to the hostel manager in which you:""", [
            "explain what happened and how you solved your problem and",
            "suggest a suitable compensation.",
        ], "100–120", [
            "## Zgradba pisma",
            ("Your address top right, date, recipient's address on the left.", "Oblika pisma: oba naslova, datum, nagovor, pozdrav, ime in podpis."),
            ("I am writing to complain about our recent stay at your hostel.", "Pritožuješ se direktorju o dogodku, ne o direktorju."),
            ("When we arrived on 12th April, the rooms we had booked were not available, so we had to find a hotel.", "1. alineja: kaj se je zgodilo in kako ste rešili težavo."),
            ("We would expect you to refund our deposit and cover the extra cost.", "2. alineja: primerno nadomestilo. Brez podatkov, ki niso pomembni za pritožbo."),
            ("I look forward to hearing from you. Yours faithfully, Dominik(a) Novak", "Formalni zaključek."),
        ], "Pritožba z obliko pisma, opisom dogodka in rešitve ter predlogom nadomestila; 100–120 besed.",
            glava="Prešernova 5\n1530 Srednja vas\nSlovenija\n\n29th May 2010\n\nThe Manager\nWindsor Youth Hostel\nWelders Lane\nWindsor HP9 2SN\nGreat Britain\n\nDear Sir or Madam,"), "tocke": 17},
        ESEJ(ESEJ_TEME, "220–250", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 220–250 besed."),
    ],
}

VR = {
    1: [
        SAM,
        GAPS("Modern India: in the hands of fate", None, {
            "A": "This is an institution that brings in illiterate people from local villages.",
            "B": "Ironically, years later, it was his son.",
            "C": "This is the spiritual heartland of India and very popular with yoga fans.",
            "D": "When I told my extended family what I was trying to do, the stories flowed.",
            "E": "I found that very moving – that compassion is present at such an early age, if allowed to flourish.",
            "F": "Granted, it is a spiritual place, but for me not the only one.",
            "G": "India is still an overwhelmingly rural country.",
            "H": "That whole period had been mythologized because no one spoke about it.",
            "I": "Towns in India are overcrowded.",
            "J": "I had no idea that my dad had gone through that.",
            "K": "We should have it in Britain.",
            "L": "The aim was to get a feel for India at 60.",
        }, [
            ("G", "Vas, kjer se 500 let ni nič spremenilo; »Most of the poor … live in such villages«."),
            ("E", "Bogati učenci poučujejo otroke z ulice: sočutje že v mladosti."),
            ("A", "Barefoot College pripelje nepismene vaščane; »There they train them for free«."),
            ("D", "Ko je sorodnikom povedal, kaj počne, so se usule zgodbe."),
            ("H", "O obdobju delitve nihče ni govoril; »To be able to cut across that« = mit."),
            ("B", "Oče je gledal skozi okna hotela; ironično je tam pozneje bival njegov sin."),
            ("J", "Begunci so morali sami počistiti pokopališče; ni vedel, da je oče to doživel."),
            ("C", "Rishikesh: duhovno središče Indije, priljubljeno pri ljubiteljih joge."),
            ("F", "Ni našel Boga; duhoven je tudi vrh gore ali plaža v Cornwallu."),
            ("K", "Holi presega generacije: takšen praznik bi morali imeti tudi v Britaniji."),
        ], "L", "sentences", odvecnih=1),
        GF("An appeal for your help this Christmas", None, [
            ("where", "primer: where"),
            ("by / through", "»given hope by one of the charities«."),
            ("with", "»responded with huge generosity«."),
            ("into / in / to", "»come into the world«."),
            ("rate(s) / chances / statistics / level / odds / expectancy", "»the worst infant survival rate«."),
            ("before / without", "»dies before reaching five«."),
            ("not", "»is not just a tragedy … – it's an indictment«."),
            ("long", "»so long as«: dokler."),
            ("His", "Ibrahimovo telo."),
            ("than", "»more than a quarter«."),
            ("in", "»one in three«."),
            ("age", "»to the age of 40«."),
            ("that", "»ensure that enough of their offspring live«."),
            ("tasks / chores / work / routine(s) / activities / obligations", "»daily tasks of life«."),
            ("a / one", "»a clinic has recently been set up«."),
            ("It", "Klinika uči matere."),
            ("net / cover / mesh / curtain", "»a mosquito net«."),
            ("least", "»at least«."),
            ("on", "»on behalf of«."),
            ("one", "»one of the three charities«."),
            ("which", "Oziralni zaimek za organizacijo."),
            ("Since / Because / As / While / When / Knowing", "Vzrok: ker so gorile ogrožene zaradi ljudi, GO pomaga domačinom."),
            ("the / all / any / every", "»removing the likelihood«."),
            ("these / all / the", "»the work of these three charities«."),
            ("time / break(s) / rest / vacation(s) / holiday(s)", "»some no time off at all«."),
            ("abuse(s) / violence / harassment / assault / pressure(s) / aggression / …", "»verbal, physical and sexual abuse«."),
        ], "gf"),
        LAWRENCE,
        OTZI,
    ],
    2: POLA2,
    3: [
        ESEJ(ESEJ_TEME, "180–220", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 180–220 besed."),
        LIT("Discuss Christopher's journey to London.", "Mark Haddon: The Curious Incident of the Dog in the Night-Time", "220–250", [
            "## Načrt eseja",
            ("Teza: pot v London je za Christopherja preizkušnja, ki ga spremeni.", "Ne le naštevanje dogodkov: to prinese največ 5 točk za vsebino."),
            ("Začetek: odkritje maminih pisem in odločitev, da zapusti očeta.", "Prizori + razlaga."),
            ("Postaja, vlak, policist, podzemna železnica, Toby na tirih.", "Kako premaga strah pred neznanim."),
            ("Prihod k mami: kaj se je naučil o sebi in svoji samostojnosti.", "Povezava z osebnostnim razvojem."),
        ], "Esej o Christopherjevi poti v London od začetka do maminega doma, povezan z njegovim razvojem; 220–250 besed."),
    ],
}
