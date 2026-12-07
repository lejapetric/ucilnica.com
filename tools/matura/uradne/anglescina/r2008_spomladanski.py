# Angleščina, spomladanski rok 2008 (M081-241-1-1/2/3 osnovna, M081-242-1-1/3 višja raven; pola 2 je skupna). Naloge RIC,
# rešitve po navodilih za ocenjevanje M081-241-1-4; razlage so naše. Izhodiščnih besedil in posnetkov ne objavljamo.
# Zgradba 2008: pola 1 ima v delu A tri naloge (kratki odgovori, povezovanje ali vstavljanje, TRUE/FALSE/NOT GIVEN),
# pola 3 OR ima vodeni spis (pismo, 18 točk).
LETO, ROK = 2008, "spomladanski"
DATUM = "sobota, 24. maj 2008"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m081-241-1-1/2008102113551548/?m=1224590115", 2: "https://www.ric.si/mma/m081-241-1-2/2008102113554533/?m=1224590145", 3: "https://www.ric.si/mma/m081-241-1-3/2008102113561102/?m=1224590172"},
    "VR": {1: "https://www.ric.si/mma/m081-242-1-1/2008102113582167/?m=1224590301", 2: "https://www.ric.si/mma/m081-241-1-2/2008102113554533/?m=1224590145", 3: "https://www.ric.si/mma/m081-242-1-3/2008102113585885/?m=1224590338"},
    "ocenjevanje": "https://www.ric.si/mma/m081-241-1-4/2008102113574777/?m=1224590268",
}
TOCKE = {("OR", 1): 62, ("OR", 2): 14, ("OR", 3): 38, ("VR", 1): 72, ("VR", 2): 14, ("VR", 3): 45}
CAS = {("OR", 1): "80 minut (40 + 40)", ("VR", 1): "80 minut (40 + 40)", ("OR", 3): "90 minut (30 + 60)", ("VR", 3): "90 minut (40 + 50)"}
DELI = {("OR", 3): {"A": "A) VODENI SPIS", "B": "B) DALJŠI PISNI SESTAVEK"},
        ("VR", 3): {"A": "A) DALJŠI PISNI SESTAVEK", "B": "B) KNJIŽEVNOST – PISNI SESTAVEK"}}

VIRI = {
    "Attack of the killer seagulls": ("Adapted from an article in The Independent, 12 January 2004, by Julia Stuart",
        "Članek o galebih, ki se množijo v britanskih mestih."),
    "A holy white elephant": ("Adapted from an article in The Independent, 21 August 2004, by Jan McGirk",
        "Članek o belem slonu, opaženem v Šrilanki. Odstavki so označeni s črkami A–G."),
    "Does my bum look big in this?": ("Adapted from an article in The Observer, 27 October 2003, by Dorota Nosowicz",
        "Avtorica opisuje počitnice z jogo v šrilanški vasi Ulpotha. Povedi A–K so pod besedilom."),
    "Shiny happy people": ("Adapted from an article in The Observer, 11 January 2004, by William Sutcliffe",
        "Potopis o Butanu, ki sprejema le tiste novosti z Zahoda, ki jih želi."),
    "Animals use nature to heal themselves": ("Adapted from an article in The Observer, 26 January 2003, by Robin McKie",
        "Članek o tem, kako se živali same zdravijo."),
    "Mightier than Niagara": ("Adapted from an article in The Independent, 21 February 2004, by Hugh O'Shaughnessy",
        "Potopis o slapovih Iguaçu v Braziliji."),
    "Nineteen years and counting": ("Adapted from an article in The Observer Magazine, 1 December 2002, by P Vernon",
        "Avtor opisuje dolgoletno zvezo s partnerko. Glagoli v oklepajih so ob vrzelih."),
    "Some are more equal": ("Adapted from an article in The Guardian, 19 May 2003, by Peter Singer",
        "Filozof piše o pravicah živali. Besede v oklepajih so ob vrzelih."),
}

GALEBI = SA("Attack of the killer seagulls", None, [
    ("How have seagulls' migration habits changed in the last two years?", "They don't migrate.", "Pozimi bi moral biti v Španiji ali Maroku, zdaj pa ostaja v mestih Britanije."),
    ("What might the birds drop on people to frighten them?", "Droppings.", "»drop the contents of their bowels«; sprejeti so tudi drugi primerni izrazi, ne pa »shit« (neprimeren register)."),
    ("Why are seagulls most dangerous in summer?", "They protect their chicks.", "Julija odrasli ptiči varujejo mladiče."),
    ("Since when have the seagulls had an abundant supply of food?", "Since the 1956 Clean Air Act.", "Smeti na odlagališčih niso več sežigali."),
    ("How many natural enemies do they have?", "None.", "»With no predators«."),
    ("How has the gulls' reproduction practice in the cities changed?", "They start breeding earlier.", "V mestih se začnejo razmnoževati mlajši in imajo več potomcev."),
    ("When do the residents in Bristol clear away the gulls' mess?", "At the end of the breeding season.", "Do takrat ne čistijo oken."),
], ("What is Peter Rock interested in?", "Seagulls."))

BUTAN = TFNG("Shiny happy people", [
    ("The writer's guide is poorly dressed.", "F", "Karma je urejen, v zloščenih čevljih in tradicionalni obleki."),
    ("The king's birthday was celebrated as usually.", "F", "Letos so ob običajnem praznovanju odprli še mobilno omrežje."),
    ("Michael Rutland was invited to Bhutan to become the king's tutor.", "F", "Šel je na »napačno večerjo« in po naključju postal kraljev učitelj."),
    ("Some of the people are practicing for a performance.", "T", "»rehearsing in corners for their part in the day's celebrations«."),
    ("Young people are looking forward to having mobile phones.", "NG", "Ljudje se zbirajo okoli telefonov, o mladih besedilo ne pove ničesar."),
    ("The health minister feared for the future of free health care.", "T", "Brez plačil bi brezplačno zdravstvo propadlo."),
    ("The health minister's campaign also found supporters outside of Bhutan.", "T", "Prispevali so bogati tujci, npr. Bill Gates."),
    ("The monk ignores the ringing of his mobile phone.", "F", "Menih se oglasi in se v miru pogovori."),
    ("The Bhutanese are capable of controlling Western influence.", "T", "Sprejmejo le napredek, ki jim koristi."),
], ("It is difficult to land in Bhutan.", "T"))

PAR = GF("Nineteen years and counting", None, [
    ("meeting", "primer: meeting"),
    ("was supposed", "»was supposed to be meeting«: naj bi se dobila."),
    ("being", "Po predlogu »about« pride -ing."),
    ("had already left / had left already", "Predpreteklik: mislila je, da je že odšel."),
    ("To cheer / Cheering", "Namen na začetku povedi: da bi jo razvedril."),
    ("hit", "Preteklik: »we hit it off« (hitro sva se ujela)."),
    ("didn't seem", "Preteklik, zanikano."),
    ("laughing", "»burst out laughing«."),
    ("compared", "»compared to«."),
    ("Having said / Saying", "»Having said that«: kljub temu."),
    ("fought", "Preteklik: »We argued and fought«."),
    ("(had) lived / were living / had been living", "Ker sta živela skupaj (»living in sin«)."),
    ("felt", "Preteklik."),
], "vb")

SINGER = GF("Some are more equal", None, [
    ("collection", "primer: collection"),
    ("deliberately", "Prislov: »I used it deliberately«."),
    ("evident", "Pridevnik pred »differences«."),
    ("pleasure(s)", "»our pains and pleasures«."),
    ("disabilities / disability", "»severe intellectual disabilities«."),
    ("intellectually", "Prislov pred pridevnikom »inferior«."),
    ("convenient", "»it is convenient for the dominant group«."),
    ("appearance", "»since the appearance of that review«."),
    ("philosophic(al)", "»vigorous philosophical debate«."),
    ("mapping", "»the mapping and sequencing of the genome«."),
    ("scientific", "»on strictly scientific grounds«."),
], "wf")

DOBRODELNOST = REC("Charity appeal", "You will hear a recording about a charity appeal.", None)
MONGOLIJA = REC("Mongolia", "You will hear an interview about a visit to Mongolia.", None)
POLA2 = [
    TF(DOBRODELNOST, [
        ("Pauline has two children.", "F", "Ima sina Jacka in dvojčici Molly in Taylor: tri otroke."),
        ("Her husband was a victim of a car accident.", "T", "Ubil ga je pijani voznik."),
        ("Another parent helped Pauline overcome her family problem.", "T", "Prostovoljka Joy, tudi vdova in mati."),
        ("Home-Start teaches volunteers how to help.", "T", "»training volunteers like Joy for over thirty years«."),
        ("Home-Start helps when family problems get out of control.", "F", "Pomaga, preden težave uidejo iz rok."),
        ("The charity operates in every community.", "F", "Marsikje ga še ni; zato zbirajo denar."),
        ("Financial support to Home-Start can be offered by phone.", "T", "Lahko pokličeš brezplačno številko."),
    ], ("Pauline is in good health.", "F")),
    LNOTE(MONGOLIJA, [
        ("Why did John choose Mongolia as a travel destination?", "It's a remote country.", "Hotel je nekam zelo, zelo odročno."),
        ("What did the natives build for their national hero?", "A temple.", "Džingiskanu so posvetili tempelj."),
        ("How many invaders of Mongolia does John mention?", "Two, China and the Soviet Union.", "Najprej Kitajska, nato Sovjetska zveza."),
        ("Which country didn't see Genghis Khan as a hero?", "The Soviet Union.", "Pod komunizmom je bil »persona non grata«."),
        ("Why is Genghis Khan appreciated in China?", "He founded a dynasty.", "Za Kitajce je ustanovitelj dinastije."),
        ("Which two modern inventions have been adopted in the Mongolian countryside?", "Motorbikes and satellite dishes.", "Oboje mora biti navedeno; samo »satellites« ali »dishes« ni dovolj."),
        ("Which member of Genghis's family were the local women interested in?", "His mother.", "Iskale so kraj, povezan z njegovo materjo."),
    ], ("Who is John interested in?", "Genghis Khan.")),
]

ESEJ_TEME = ["Comparing yourself to others makes you unhappy", "One is never too old to learn"]
ESEJ_KORAKI = [
    "## Načrt",
    ("Uvod: preoblikuj trditev in povej stališče.", "How far do you agree."),
    ("1. naslov: primerjanje (videz, znanje, bogastvo) in sreča; tekmovalnost ali nesmiselnost primerjanja.", "Ne piši le o tekmovanju med mladimi ali le o tem, kaj te dela nesrečnega."),
    ("2. naslov: učenje v šoli, na tečajih in neformalno v vseh starostih.", "Ne piši le o starosti ali le o učenju."),
    ("Sklep: stališče z drugimi besedami.", ""),
]

OR = {
    1: [
        GALEBI,
        MATCH("A holy white elephant", None, {
            k: (f"Paragraph {k}", "") for k in "ABCDEFG"
        }, [
            ("Possessing white elephants symbolised the royalties' power.", "G", "Kralji so z zbiranjem belih slonov kopičili simbolno moč."),
            ("Not every white elephant is entitled to reside in a temple.", "C", "V tempelj pridejo le tisti, ki opravijo preizkus."),
            ("Elephants destroy the crops.", "E", "Zaidejo na obdelana polja in jih zato ustrelijo."),
            ("Sue is probably too young to have a cub.", "A", "Stara je približno 11 let, spolno zrela bo pri 15."),
            ("Scientists have been trying to produce a white elephant artificially.", "F", "Tajski projekt kloniranja."),
            ("There seems to be a change in treatment of a white elephant.", "D", "Sue ne bodo zaprli v tempelj."),
            ("A white elephant's birth is interpreted as a good sign.", "B", "»hailed as a portentous omen, connected to fertility«."),
            ("Sue's herd is difficult to spot during the day.", "E", "Črede gredo k vodi le ponoči."),
            ("The remains of a 19th century white elephant are still kept.", "F", "Kosi kože v alkoholu v Kraljevem muzeju slonov."),
        ], [("White elephants are rarely seen.", "A")]),
        BUTAN,
        GF("Animals use nature to heal themselves", None, [
            ("for", "primer: for"),
            ("to / and", "Namen: »to kill off intestinal worms«."),
            ("of", "»rid their bodies of poisons«."),
            ("at / for", "»good at this«."),
            ("before", "»long before the event«."),
            ("an", "»an epileptic fit«."),
            ("on / about / explaining / in", "»lectures on animal senses«."),
            ("that / which", "Oziralni zaimek."),
            ("if / when(ever) / after", "»excellent if you have had a stomach bug«."),
            ("in", "»in remarkably good condition«."),
            ("out", "»carried out«."),
            ("had / have", "»had been infected«."),
            ("with", "»dealt with«."),
            ("why / how", "»may explain why many wild animals become sick«."),
            ("by", "Trpnik: »provided by elephants«."),
            ("it", "»grind and then swallow it«."),
        ], "gf"),
        PAR,
        SINGER,
    ],
    2: POLA2,
    3: [
        {**PIS("Letter", """STUDENTS' GRANTS FOR SCHOOL YEAR 2009/10: 2 places at Trinity College Cambridge (chemistry), 2 places at St John's College Cambridge (social studies). If interested, send your application to The British Council, Center Tivoli, Tivolska 30, 1000 Ljubljana. Grants will be given to the most suitable candidates.
Write a letter of application in 100–120 words in which you:""", [
            "give two reasons for your choice of a certain college and",
            "explain why you find yourself suitable.",
        ], "100–120", [
            "## Zgradba pisma",
            ("Your address top right, date, recipient's address on the left.", "Oblika pisma: oba naslova, datum, nagovor, pozdrav, ime in podpis."),
            ("I am writing to apply for a grant to study chemistry at Trinity College Cambridge.", "Prijaviš se za štipendijo, ne neposredno za vpis ali za službo; navedi vsaj področje študija."),
            ("The college has an excellent reputation in chemistry, and I would like to improve my English.", "1. alineja: dva razloga, skladna z izbiro študija."),
            ("I have won a national chemistry competition and I am hard-working and reliable.", "2. alineja: zakaj si primeren kandidat."),
            ("I look forward to hearing from you. Yours faithfully, Dominik(a) Novak", "»Dear British Council« je napaka v registru; piši »Dear Sir or Madam«."),
        ], "Prošnja za štipendijo z obliko pisma, dvema razlogoma za izbiro in utemeljitvijo, zakaj si primeren; 100–120 besed.",
            glava="Prešernova 5\n1530 Srednja vas\nSlovenija\n\n24th May 2008\n\nThe British Council\nCenter Tivoli\nTivolska 30\n1000 Ljubljana\n\nDear Sir or Madam,"), "tocke": 18},
        ESEJ(ESEJ_TEME, "220–250", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 220–250 besed."),
    ],
}

VR = {
    1: [
        GALEBI,
        GAPS("Does my bum look big in this?", None, {
            "A": "There's no choice but to rise with the dawn chorus and go to bed by candlelight.",
            "B": "However, after our first session with our delightful teacher, I was hooked.",
            "C": "On other days, I just let my mind wander and enjoyed the silence.",
            "D": "Five farming families then joined them.",
            "E": "Beds are simple: a comfortable mattress on a bamboo frame, with mosquito nets.",
            "F": "It is located in a remote spot at the foot of the Galgiriyawa mountains.",
            "G": "I found some dusty earplugs at the bottom of my bag.",
            "H": "There was no need for any money at Ulpotha.",
            "I": "Everything we ate was organic, vegetarian and came from the land around us.",
            "J": "The beauty of the landscape inspired me as well.",
            "K": "I was in pain and I could hear several people behind me breathing very heavily.",
        }, [
            ("F", "Opis vasi Ulpotha: lega ob vznožju gora."),
            ("E", "Opis koč, nato postelje."),
            ("A", "Ni elektrike, zato vstaneš z zoro in greš spat ob svečah; »The village uses about 1,000 candles«."),
            ("D", "Dva od treh prijateljev sta ostala, pridružilo se jim je pet kmečkih družin."),
            ("G", "Glasno ptičje petje: našla je čepke za ušesa; »Peace and harmony were restored«."),
            ("B", "Sprva jo je zgrozilo, po prvi uri pa se je navdušila."),
            ("H", "Ni bilo potrebe po denarju; »The absence of a consumer culture was a surprising relief«."),
            ("C", "Nekatere dni je le brala, druge pustila misli, da tavajo; spomini so se prelivali."),
            ("I", "Joga je prebudila okus; vsa hrana je bila ekološka in domača."),
        ], "K", "sentences", odvecnih=1),
        BUTAN,
        GF("Mightier than Niagara", None, [
            ("with", "primer: with"),
            ("to / and", "»paused to let another trailer pass«."),
            ("for", "»for a moment«."),
            ("than", "»closer than anything else«."),
            ("way / journey / trip / ride / route / …", "»on our way to the Falls«."),
            ("in", "»in front of us«."),
            ("per / every / a / each", "»2,000 tons per second«."),
            ("but / and / though", "»short but eloquent«."),
            ("where / so / and / wherever", "»calmer waters where it was possible to pause«."),
            ("whose", "»the rainbow whose end seemed to lie«."),
            ("like", "»what a watery death would be like«."),
            ("or", "»Would my lifejacket keep me alive or would I drift …?«"),
            ("very / really / rather / pretty / …", "»a very jolly time«."),
            ("the", "»back to the dry land«."),
            ("water", "»a glass of pure drinking water«."),
            ("time", "»at a time«."),
            ("problem / nuisance / habit / custom / …", "»litter would have been a problem«."),
            ("who / that", "»the sort of people who come here«."),
            ("one / head / chief / director / commander", "»one of the wardens«."),
            ("the", "»through the middle of«."),
            ("countries / territories / states / sides / lands", "»split between the two countries«."),
            ("side / territory / land / frontier / shore", "»on the Brazilian side«."),
            ("leave / park / keep", "»leave your car outside the park«."),
            ("road / path / track / route", "»the only paved road«."),
            ("far / seen / visible / accessible / noticeable", "»Not far from the entrance«."),
            ("a", "»created a haven«."),
        ], "gf"),
        PAR,
        SINGER,
    ],
    2: POLA2,
    3: [
        ESEJ(ESEJ_TEME, "180–220", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 180–220 besed."),
        LIT("Discuss Jimmy's attitude to women.", "John Osborne: Look Back in Anger", "220–250", [
            "## Načrt eseja",
            ("Teza: Jimmy do žensk čuti potrebo in hkrati sovražnost.", "Piši o Jimmyjevem odnosu do žensk, ne o njihovem odnosu do njega."),
            ("Alison: žalitve, posmeh njeni družini, igra medvedka in veverice.", "Obravnavaj vsaj dve ženski; ena sama prinese največ 5 točk za vsebino."),
            ("Helena, gospa Tanner, Alisonina mati: spoštovanje, sovraštvo, nova zveza.", "Prizori + razlaga."),
            ("Sklep: splošnejši zaključek na podlagi primerov.", "Brez splošnega pisanja o Osbornu."),
        ], "Esej o Jimmyjevem odnosu do vsaj dveh žensk s tezo, primeri in razlago; 220–250 besed."),
    ],
}
