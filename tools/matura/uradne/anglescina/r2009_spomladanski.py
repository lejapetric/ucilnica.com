# Angleščina, spomladanski rok 2009 (M091-241-1-1/2/3 osnovna, M091-242-1-1/3 višja raven; pola 2 je skupna). Naloge RIC,
# rešitve po navodilih za ocenjevanje M091-241-1-4; razlage so naše. Izhodiščnih besedil in posnetkov ne objavljamo.
# Starejša zgradba izpita: pola 1 traja 80 minut in ima v delu B tri naloge, pola 3 OR ima vodeni spis (pismo, 17 točk).
LETO, ROK = 2009, "spomladanski"
DATUM = "sobota, 30. maj 2009"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m091-241-1-1/2009101211242555/?m=1255339465", 2: "https://www.ric.si/mma/m091-241-1-2/2009101211250639/?m=1255339506", 3: "https://www.ric.si/mma/m091-241-1-3/2009101211253748/?m=1255339537"},
    "VR": {1: "https://www.ric.si/mma/m091-242-1-1/2009101211271286/?m=1255339632", 2: "https://www.ric.si/mma/m091-241-1-2/2009101211250639/?m=1255339506", 3: "https://www.ric.si/mma/m091-242-1-3/2009101211280044/?m=1255339680"},
    "ocenjevanje": "https://www.ric.si/mma/m091-241-1-4/2009101211261464/?m=1255339575",
}
TOCKE = {("OR", 1): 57, ("OR", 2): 14, ("OR", 3): 37, ("VR", 1): 67, ("VR", 2): 14, ("VR", 3): 45}
CAS = {("OR", 1): "80 minut (40 + 40)", ("VR", 1): "80 minut (40 + 40)", ("OR", 3): "90 minut (30 + 60)", ("VR", 3): "90 minut (40 + 50)"}
DELI = {("OR", 3): {"A": "A) VODENI SPIS", "B": "B) DALJŠI PISNI SESTAVEK"},
        ("VR", 3): {"A": "A) DALJŠI PISNI SESTAVEK", "B": "B) KNJIŽEVNOST – PISNI SESTAVEK"}}

VIRI = {
    "Grand Cayman: A long-haul family adventure": ("Adapted from an article in The Independent, 30 December 2006, by Mick Webb",
        "Avtor opisuje družinske počitnice na Kajmanskih otokih."),
    "Mongolia pastures green": ("Adapted from an article in The Independent, 17 December 2006, by Robert Nurden",
        "Potopis o trekingu s kamelami po puščavi Gobi. Odstavki so označeni s črkami A–I."),
    "Independent Appeal: Children in slavery": ("Adapted from an article in The Independent, 2 January 2007, by Justin Huggler",
        "Članek o otrocih, ki v Indiji delajo kot služabniki. Povedi A–L so pod besedilom."),
    "Britain's 700,000 years of immigrants": ("Adapted from an article in The Guardian, 6 September 2006, by Alok Jha",
        "Članek o prvih poskusih naselitve Britanije."),
    "Should Everest be closed?": ("Adapted from an article in The Observer, 8 October 2006, by Dan McDougall",
        "Članek o predlogu, da bi Everest začasno zaprli za obiskovalce."),
    "'Had my first experience of squalls ... I've also had a chance to do some homework'": ("Adapted from an article in The Guardian, 29 December 2006, by Paul Lewis",
        "Članek o 14-letniku, ki sam pluje čez Atlantik. Glagoli v oklepajih so ob vrzelih."),
    "Burning the olive oil in Cadiz": ("Adapted from an article in The Observer, 23 December 2005, by Jayne Dingley",
        "Avtorica opisuje tečaj poučevanja angleščine v Cadizu. Besede v oklepajih so ob vrzelih."),
}

KAJMANI = SA("Grand Cayman: A long-haul family adventure", None, [
    ("How did the author feel when seeing Seven Mile Beach?", "He had doubts.", "»initial doubts about the wisdom of the choice surfaced«. Navdušenje ni sprejeto."),
    ("What encouraged the tourists to tip the driver?", "The message on his sunshield.", "»TIPS ARE WELCOME« z velikimi črkami. Samo »sunshield« ni dovolj."),
    ("How did the area around the author's hotel differ from the Seven Mile Beach area?", "Less luxurious.", "Namesto luksuznih hotelov majhni pisani leseni bungalovi."),
    ("How did they like their first plunge into the water?", "They were disappointed.", "Kalna voda kot v Rokavskem prelivu. Samo opis vode ni dovolj."),
    ("What makes the sandbar in Sting Ray City special?", "The rays.", "Tam se zbirajo ogromni skati; sprejeta je tudi plitva čista voda."),
    ("Why did rays come to the sandbar?", "To be fed.", "Ribiči so tam čistili ulov in metali ostanke v morje."),
    ("When can rays be dangerous?", "When stepped on.", "»don't like being stepped on«."),
    ("What makes Hell similar to hell?", "The heat.", "Edina podobnost je vročina."),
    ("What demonstrated the strength of Ivan on Cayman?", "Semi-wrecked buildings.", "Napol porušene stavbe pokažejo obseg škode orkana Ivan."),
    ("What did they hope to see inland?", "Rare birds and plants.", "Pot Mastic obeta redke ptice in rastline."),
], ("What is the island's main attraction for some tourists?", "The duty-free goods."))

PERHAM = GF("'Had my first experience of squalls ... I've also had a chance to do some homework'", None, [
    ("will be", "primer: will be"),
    ("to sail / to have sailed", "»the youngest person to sail«."),
    ("reaches / has reached", "Časovni odvisnik s prihodnjim pomenom: sedanjik."),
    ("have ever done / will ever do / ever did", "»the longest trip I have ever done«: presežnik + sedanji dovršnik."),
    ("have carried / have been carrying", "»for centuries«: sedanji dovršnik."),
    ("be extended", "Trpnik po »had to«."),
    ("was forced", "Trpnik v pretekliku."),
    ("was / is / has been", "Hrana v pločevinkah je bila zanesljiva."),
    ("is following / follows", "Sedanjost: oče pluje dve milji za njim."),
    ("watching / having watched", "Po »after« pride -ing."),
    ("would be", "»It would be great if I could do that«."),
    ("would actually happen / was actually going to happen", "Prihodnost v preteklosti: »I never thought it would actually happen«."),
    ("attends", "Sedanjik: hodi v šolo."),
], "vb")

CADIZ = GF("Burning the olive oil in Cadiz", None, [
    ("difficulty", "primer: difficulty"),
    ("anticipation", "»with happy anticipation«."),
    ("(self-)confident", "»I was still confident that«."),
    ("equally", "Prislov pred pridevnikom: »equally delightful«."),
    ("ignorance", "»in blissful ignorance«."),
    ("addition", "»In addition to«."),
    ("performance(s)", "»feedback on performance«."),
    ("phonetic(al)", "Pridevnik pred »rules«."),
    ("fascinating", "»how fascinating the English language is«."),
    ("anxieties / anxiety / anxiousness", "»our shared anxieties«."),
    ("revision(s) / revising", "»to help our revision«."),
], "wf")

KOLESA = REC("The National Cycle Network and wildlife", "You will hear how the British National Cycle Network influences the wildlife.", None)
KROKODILI = REC("Cuban crocodiles", "You will hear a programme about Cuban crocodiles.", None)
POLA2 = [
    TF(KOLESA, [
        ("Michael Woods is pleased with the new cycling network.", "T", "Kolesarske poti so dobri koridorji za divje živali."),
        ("Roads break the countryside into too many pieces.", "T", "»The countryside is getting increasingly fragmented with roads«."),
        ("More hedges have been planted in the last 20 years.", "F", "»We've lost enormous number of hedges«."),
        ("Many footpaths are privately owned.", "T", "Lastnik je zemljiški posestnik."),
        ("Walkers are more disciplined when on paths.", "T", "96 % ljudi ostane na utrjeni poti."),
        ("Birds come closer to people on surfaced paths.", "T", "Ptice pridejo do 50 metrov namesto 200."),
        ("The bushes and trees on the sides of the paths are unimportant for smaller mammals.", "F", "Za polhe so povezave med drevesi zelo pomembne."),
    ], ("The presenter met Michael Woods on one of the new cycling paths.", "T")),
    LNOTE(KROKODILI, [
        ("What kind of swamps do crocodiles live in?", "Tropical.", "»the tropical swamps and estuaries«."),
        ("Whom did the crocodiles witness many years ago?", "Dinosaurs.", "»they've seen the dinosaurs come and go«. »Reptiles« ni sprejeto."),
        ("How much have the crocodiles changed through thousands of years?", "Not much.", "»survive almost unchanged«. »Nothing« ni sprejeto."),
        ("What has to be conserved to help rescue the species?", "The swamps.", "Njihov življenjski prostor."),
        ("How much does the Cuban crocodile grow in length?", "12 feet.", "Enota mora biti čevlji (feet), ne metri."),
        ("How high can they jump?", "5 feet.", "Pet čevljev v zrak."),
        ("How do people directly endanger these crocodiles?", "Illegal hunting.", "Lov zaradi kože."),
    ], ("Who represents crocodiles in medieval myths?", "Dragons.")),
]

ESEJ_TEME = ["Freedom is the right to live as we wish", "Laughter is the best medicine"]
ESEJ_KORAKI = [
    "## Načrt",
    ("Uvod: preoblikuj trditev in povej stališče.", "How far do you agree."),
    ("1. naslov: svoboda v zgodovini, družbi ali osebnem življenju; meje svobode, ko posega v pravice drugih.", "Argument, protiargument, primer."),
    ("2. naslov: dobesedno (smeh pomaga pri okrevanju, rdeči noski) ali preneseno (optimizem).", "Smeh ne ozdravi vseh bolezni, lahko pa pomaga."),
    ("Sklep: stališče z drugimi besedami.", ""),
]

OR = {
    1: [
        KAJMANI,
        MATCH("Mongolia pastures green", None, {
            k: (f"Paragraph {k}", "") for k in "ABCDEFGHI"
        }, [
            ("The traditional means of transport was replaced by a modern one.", "I", "Kamele odpeljejo, namesto njih pride terensko vozilo."),
            ("One camel showed a different attitude to different people.", "G", "Do avtorja je bil prijazen, na kuharico je pljuval."),
            ("The family had a problem in protecting their domestic animals from danger.", "C", "Volkovi ponoči pobijajo živino."),
            ("The nomads trade in plants.", "H", "Rastlino goyoo prodajajo Kitajcem."),
            ("The camel trek was preceded by a traditional custom.", "D", "Gostiteljica je izlila kobilje mleko na tla: šamanski obred."),
            ("The guests shared the food with the host.", "A", "Kozji sir je odgriznil in podal naprej."),
            ("The landscape had a variety of geographic features.", "F", "Ravnine, peščene sipine, gore, reka in travniki."),
            ("Riding camels was quite strenuous.", "B", "Počivali so utrujene ude po dnevu trekinga."),
            ("The simple way of life is combined with modern technological achievements.", "C", "Motorja, sončna energija in satelitska antena."),
            ("The desert is far from being a deserted area.", "E", "»Far from being just a parched desert, the Gobi teems with life.«"),
        ], [("The visitors received a warm welcome.", "A")]),
        GF("Britain's 700,000 years of immigrants", None, [
            ("in", "primer: in the past 700,000 years"),
            ("out / away", "»wiped out«."),
            ("which", "Oziralni zaimek za »The findings«."),
            ("from", "»descended from«."),
            ("in", "»arrived in Britain«."),
            ("as", "»identified as«."),
            ("back", "»pushed back the first evidence«."),
            ("have", "»known to have lived«."),
            ("like", "»It looks like«."),
            ("were", "»seven of those were unsuccessful«."),
            ("an", "»an adverse change«."),
            ("most", "»the most severe«."),
            ("the / their", "»shared the country with hippos«."),
            ("to", "»similar to«."),
            ("on / upon / onto", "»shed light on«."),
            ("been", "»may not have been scavengers«."),
        ], "gf"),
        PERHAM,
        CADIZ,
    ],
    2: POLA2,
    3: [
        {**PIS("Letter", """You are a member of the Literature Club at your school. The next book you are going to discuss is the novel (Un)arranged Marriage by Bali Rai, a British writer of Indian origin. Mr Rai has been invited to visit Slovenia by the British Council. Write a letter of 100–120 words to Mr Rai in which you:""", [
            "invite him to visit your Literature Club and",
            "suggest two topics for the discussion.",
        ], "100–120", [
            "## Zgradba pisma",
            ("Your address top right, date, recipient's address on the left.", "Oblika pisma: oba naslova, datum, nagovor, pozdrav, ime in podpis."),
            ("I am writing on behalf of the Literature Club at our school.", "Predstavi se in povej namen."),
            ("We would be honoured if you could visit us during your stay in Slovenia.", "1. alineja: povabilo. Kraja in datuma ni treba navesti."),
            ("We would like to discuss arranged marriages and growing up between two cultures.", "2. alineja: dve temi (poroke, kultura, vera, avtorjevo življenje …)."),
            ("We look forward to hearing from you. Yours sincerely, Dominik(a) Novak", "Nagovor z imenom (Dear Mr Rai), zato »Yours sincerely«."),
        ], "Povabilo avtorju z obliko pisma in dvema temama za pogovor; 100–120 besed.",
            glava="Prešernova 5\n1530 Srednja vas\nSlovenija\n\n30th May 2009\n\nBali Rai\nBritish Council Slovenia\nTivolska 30\n1000 Ljubljana\n\nDear Mr Rai,"), "tocke": 17},
        ESEJ(ESEJ_TEME, "220–250", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 220–250 besed."),
    ],
}

VR = {
    1: [
        KAJMANI,
        GAPS("Independent Appeal: Children in slavery", None, {
            "A": "At first, her parents fought for justice for her.",
            "B": "They knew no one in the city.",
            "C": "It has taken us a long time to overcome perceptions about child domestic servants in India.",
            "D": "Those in the first category are most at risk.",
            "E": "It is a humble affair, a simple one-room hut, but it has changed many girls' lives.",
            "F": "Now anyone employing a servant younger than 14 faces up to a year in prison.",
            "G": "The passer-by who found them took them to Arunodhaya.",
            "H": "Instead she took it out on the girl.",
            "I": "But wealthy families employ retinues of five or six servants.",
            "J": "When Ms D'Sami first found her, five years ago, she was a domestic worker.",
            "K": "Still, the case was not a complete success.",
            "L": "They had been badly beaten.",
        }, [
            ("B", "Pobegnili sta, čeprav nista nikogar poznali; »They didn't even speak the local language«."),
            ("G", "Imeli sta srečo: mimoidoči ju je odpeljal k Arunodhayi; »It is a non-governmental organisation«."),
            ("F", "Prej je bilo zakonito, zdaj grozi zapor."),
            ("K", "Zakon je zmaga, a primer ni bil povsem uspešen: obtožbo so opustili."),
            ("C", "»It was not very easy to succeed«: dolgo so premagovali predsodke."),
            ("H", "Žena ni ukrepala proti možu, ampak se je znesla nad deklico."),
            ("A", "Starši so se sprva borili za pravico; »But they came under pressure«."),
            ("I", "Srednji sloj ima kuharja, bogati pet ali šest služabnikov."),
            ("D", "Dve skupini; tisti, ki živijo pri delodajalcu, so najbolj ogroženi."),
            ("J", "Archana je bila služkinja, ko jo je našla; zdaj študira."),
        ], "L", "sentences", odvecnih=1),
        GF("Should Everest be closed?", None, [
            ("under", "primer: under"),
            ("solution / change / action / measure / step / idea / …", "»a radical solution«."),
            ("an / another", "»an ecological disaster«."),
            ("come / arrived", "»the time has come«."),
            ("longer", "»can no longer be ignored«."),
            ("is / includes / involves / equals / means", "»the price of tourism is rubbish …«."),
            ("other / lower / nearest / surrounding / …", "»the other Himalayan mountains«."),
            ("for", "»competing for these resources«."),
            ("supplies / provisions / (re)sources", "»Water supplies«."),
            ("taken / considered / started", "»urgent action needs to be taken«."),
            ("since", "»since Hillary first conquered the peak«."),
            ("was / is", "»the growing effect of tourism is also taxing«."),
            ("According", "»According to the survey«."),
            ("past / last", "»in the past two decades«."),
            ("government(s) / authorities / officials / …", "»the Nepal government«."),
            ("few / hundred", "»for a few years«."),
            ("their / all", "»lose their livelihoods«."),
            ("not", "»not just Everest but the whole valley«."),
            ("there", "»there are now restaurants«."),
            ("does", "»this just does not seem right«."),
            ("the / this / that", "»deforestation of the area«."),
            ("itself / completely / fully / naturally / …", "»recuperate and recycle itself«."),
            ("to", "»the first woman to reach the summit«."),
            ("too / extremely / overly / very / …", "»has become too crowded«."),
            ("in / during / throughout", "»in a season«."),
            ("be / get / become", "»should be banned«."),
        ], "gf"),
        PERHAM,
        CADIZ,
    ],
    2: POLA2,
    3: [
        ESEJ(ESEJ_TEME, "180–220", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 180–220 besed."),
        LIT("Discuss Christopher's way of solving problems.", "Mark Haddon: The Curious Incident of the Dog in the Night-Time", "220–250", [
            "## Načrt eseja",
            ("Teza: Christopher probleme rešuje logično, kot detektiv in matematik.", "Lahko podrobno obravnavaš en sam način."),
            ("Raziskovanje umora psa Wellingtona in odkritje materinih pisem.", "Detektivsko delo kot primer."),
            ("Vedenjski problemi: stokanje, štetje, matematične naloge ob stresu; pot v London.", "Prizori + razlaga."),
            ("Sklep: kaj to pove o njem.", "Brez splošnega pisanja o Haddonu."),
        ], "Esej o načinih, kako Christopher rešuje probleme in skrivnosti, s tezo, primeri in razlago; 220–250 besed."),
    ],
}
