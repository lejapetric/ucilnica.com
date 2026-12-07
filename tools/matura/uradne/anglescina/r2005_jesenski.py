# Angleščina, jesenski rok 2005 (M052-241-1-1/2/3 osnovna, M052-242-1-1/3 višja raven; pola 2 je skupna). Naloge RIC,
# rešitve po navodilih za ocenjevanje M052-241-1-4; razlage so naše. Izhodiščnih besedil in posnetkov ne objavljamo.
# Zgradba 2005: kot 2006 (naloga z glagoli ima 15 vrzeli, pri slušnih nalogah ni primera).
LETO, ROK = 2005, "jesenski"
DATUM = "petek, 26. avgust 2005"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m052-241-1-1/2007110511385242/?m=1194259132", 2: "https://www.ric.si/mma/m052-241-1-2/2007110511391563/?m=1194259155", 3: "https://www.ric.si/mma/m052-241-1-3/2007110511394154/?m=1194259189"},
    "VR": {1: "https://www.ric.si/mma/m052-242-1-1/2007110511405501/?m=1194259255", 2: "https://www.ric.si/mma/m052-241-1-2/2007110511391563/?m=1194259155", 3: "https://www.ric.si/mma/m052-242-1-3/2007110511412523/?m=1194259285"},
    "ocenjevanje": "https://www.ric.si/mma/m052-241-1-4/2007110511401401/?m=1194259214",
}
TOCKE = {("OR", 1): 65, ("OR", 2): 14, ("OR", 3): 38, ("VR", 1): 75, ("VR", 2): 14, ("VR", 3): 45}
CAS = {("OR", 1): "80 minut (40 + 40)", ("VR", 1): "80 minut (40 + 40)", ("OR", 3): "90 minut (30 + 60)", ("VR", 3): "90 minut (40 + 50)"}
DELI = {("OR", 3): {"A": "A) VODENI SPIS", "B": "B) DALJŠI PISNI SESTAVEK"},
        ("VR", 3): {"A": "A) DALJŠI PISNI SESTAVEK", "B": "B) KNJIŽEVNOST – PISNI SESTAVEK"}}

VIRI = {
    "An ant's-eye view": ("Adapted from an article in The Independent, 12 July 2001, by Lewis Wolpert",
        "Članek o puščavski mravlji Cataglyphis in o tem, kako najde pot domov."),
    "A real taste of the deep south": ("Adapted from an article in The Observer, 26 January 2003, by Ros Weaver",
        "Avtorica opisuje družinske počitnice v Kalabriji. Odstavki so označeni s črkami A–H."),
    "'I wasn't so good at caring for cows'": ("Adapted from an article in The Observer, 13 November 2003, by Ian Sample",
        "Članek o masajskem znanstveniku Onesmu ole-MoiYoiju. Povedi A–K so pod besedilom."),
    "Worst storm in 50 years tears into Bermuda": ("Adapted from an article in The Independent, 7 September 2003, by Matthew Taylor and Andrew Buncombe",
        "Članek o orkanu Fabian na Bermudih."),
    "When humans walked across the Bering Strait, dogs walked with them": ("Adapted from an article in The Independent, 6 January 2003, by Lewis Wolpert",
        "Članek o psih, njihovem udomačenju in sposobnostih."),
    "Master of the Universe": ("Adapted from an article from The Observer, 21 October 2001, by Robin McKie",
        "Članek o življenju fizika Stephena Hawkinga."),
    "British dig uncovers mummies": ("Adapted from an article in The Observer, 16 March 2003, by Robin McKie",
        "Članek o najdbi bronastodobnih mumij na otoku South Uist. Glagoli v oklepajih so ob vrzelih."),
    "Putting the gangs to rights": ("Adapted from an article in The Observer, 8 December 2002, by Alexander Garrett",
        "Članek o brazilskem filmu Božje mesto (City of God). Besede v oklepajih so ob vrzelih."),
}

MRAVLJA = SA("An ant's-eye view", None, [
    ("What do theories about bird migration lack?", "Details.", "Wehner meni, da je treba pogledati podrobnosti."),
    ("Why is the ability to reduce water loss important for desert ants?", "To survive the heat (53 °C) of the desert.", "Ven gredo podnevi, ko je 53 °C."),
    ("What does the desert ant's compass work on?", "Sunlight / polarised light.", "»based on sunlight«."),
    ("What do human beings lack that would enable them to see polarised light?", "Special cells in the eyes.", "Mravlja ima celice, občutljive za polarizirano svetlobo."),
    ("Why does the desert ant re-set the compass when it leaves home?", "Because the position of the Sun changes.", "Sipanje svetlobe se spreminja s časom dneva in višino sonca."),
    ("When do desert ants loop?", "When the terrain is flat with no landmarks.", "»If the terrain is flat with no landmarks«."),
    ("Where are the finds about the desert ant used?", "In the US Navy / in robots.", "Mornarica išče izgubljene rakete; roboti v puščavi."),
], ("How far do some birds fly for food?", "Up to thousands of kilometres."))

ORKAN = TFNG("Worst storm in 50 years tears into Bermuda", [
    ("Some tourists in St George were found badly injured.", "NG", "St George's je omenjen le kot uničeno igrišče za golf."),
    ("The island has been unreachable by air for two days.", "T", "Leti so ustavljeni že dva dni."),
    ("The exact data about the devastating power of Fabian is not available yet.", "T", "Merilne naprave je odneslo, natančnih podatkov ne bo."),
    ("Bermuda is better prepared to cope with hurricanes than any other place.", "T", "»better equipped … than any area in the world«."),
    ("Hotel guests shared the same fate as residents.", "T", "Tudi gostje hotelov so bili evakuirani in v strahu."),
    ("The hurricane appeared suddenly out of nowhere.", "F", "Gostje so prejeli opozorila že med tednom."),
    ("Damaged power lines caused fires on the island.", "NG", "O požarih besedilo ne govori."),
    ("Despite the weather forecast, all guests remained at the Harmony Club.", "F", "Mnogi so odšli že prej."),
    ("The hotel coped well with the situation.", "T", "Osebje je prineslo sveče in goste umaknilo od oken."),
], ("This time no human victims were reported.", "F"))

MUMIJE = GF("British dig uncovers mummies", None, [
    ("have uncovered", "primer: have uncovered"),
    ("was mummified", "Trpnik v pretekliku."),
    ("is believed", "»It is believed …«."),
    ("have / had never found", "Dovršnik z »never«."),
    ("was", "Preteklik."),
    ("must have been wrapped", "Sklepanje o preteklosti v trpniku."),
    ("went / had gone", "Preteklik ali predpreteklik."),
    ("called", "Trpni deležnik: »dwellings called roundhouses«."),
    ("indicates / indicated", "Sedanjik ali preteklik."),
    ("(have) narrowed", "»We have narrowed this down«."),
    ("To find", "Namen na začetku povedi."),
    ("had been immersed / were immersed", "Trpnik v predpretekliku."),
    ("appears", "»it appears«."),
    ("(had) lived", "Preteklik ali predpreteklik."),
    ("have preserved", "»may have preserved«: sklepanje o preteklosti."),
    ("taking", "Po »still« in predlogu »about« pride -ing."),
], "vb")

FILM = GF("Putting the gangs to rights", None, [
    ("especially", "primer: especially"),
    ("competition", "»despite not being in competition«."),
    ("proofs / proof", "Samostalnik."),
    ("powerful", "Pridevnik."),
    ("armed", "»armed drug gangs«."),
    ("depressingly", "Prislov pred »up-to-date«."),
    ("political", "»the political issue«."),
    ("response", "»a response to this«."),
    ("entertaining", "»entertaining and smart«."),
    ("lively", "»lively pop soundtrack«."),
    ("racism", "»the causes of racism and violence«."),
], "wf")

ADHD = REC("Attention Deficit Hyperactivity Disorder (ADHD)", "You are going to hear a recording about problems with Attention Deficit Hyperactivity Disorder.", None)
DOLAR = REC("The American dollar", "You are going to hear a recording about the history of the American dollar.", None)
POLA2 = [
    TF(ADHD, [
        ("Fewer girls than boys suffer from ADHD.", "T", "»more boys suffer from it than do girls«."),
        ("Willow was a passive and calm child.", "F", "Bila je izjemno živahna in nevarna sama sebi."),
        ("The authorities were very helpful.", "F", "Diagnozo so morali izsiliti sami; trajalo je dolgo."),
        ("Willow went to a local state school.", "F", "Hodila je v zasebno šolo."),
        ("Different kinds of treatment were tried on Willow.", "T", "Homeopatija, nato Ritalin."),
        ("Willow stays at home all the time.", "F", "Hodi v šolo, med počitnicami je pri babici."),
        ("It is possible to control her easily when she takes medication.", "F", "Tudi z zdravili je je težko obvladati."),
    ], None),
    LNOTE(DOLAR, [
        ("For how long has the dollar kept its appearance?", "Over 70 years.", "»more than 70 years«."),
        ("Why does George Washington look unhappy on the dollar bill?", "His false teeth were hurting.", "Ravno je dobil novo protezo."),
        ("What were the first coins made of?", "Silver.", "Iz srebrnikov v Joachimsthalu."),
        ("Which nation named the currency \"dollar\"?", "The English.", "V Angliji so ga imenovali Reichsdollar."),
        ("Where in America was paper money first made?", "In Boston.", "Leta 1690."),
        ("Which historic event was financed by the dollar?", "The War of Independence.", "Boj proti Britancem."),
        ("What did the dollar symbolize in the War of Independence?", "A united America.", "»the only symbol of a united America«."),
    ], None),
]

ESEJ_TEME = ["The aim of education should be to teach us how to think, rather than what to think", "We do not judge the people we love"]
ESEJ_KORAKI = [
    "## Načrt",
    ("Uvod: preoblikuj trditev in povej stališče.", "Razpravljalni esej z utemeljenim mnenjem."),
    ("1. naslov: kritično mišljenje proti učenju dejstev; primeri iz šole.", "Primerjaj oba pristopa."),
    ("2. naslov: ali smo do bližnjih res manj kritični; zgledi iz družine in prijateljstev.", "Lastna izkušnja je dobrodošla, a esej ostane razpravljalni."),
    ("Sklep: stališče z drugimi besedami.", ""),
]

OR = {
    1: [
        MRAVLJA,
        MATCH("A real taste of the deep south", None, {
            k: (f"Paragraph {k}", "") for k in "ABCDEFGH"
        }, [
            ("The owner of the hotel obviously likes children.", "F", "»In a baby's smile there are the colours of all the flowers«."),
            ("The local people in the nearby town are nice and friendly.", "H", "V Tropei vsi občudujejo dvojčka."),
            ("The author had to blackmail her husband in order to have a holiday abroad.", "A", "Grozila je z ločitvijo."),
            ("You cannot travel by plane direct from England to Calabria.", "D", "Najbližje letališče z direktnimi leti je v Kataniji na Siciliji."),
            ("One can easily find some shade near the pool.", "E", "Nick vozi dvojčka v senci."),
            ("Natural disasters have not spared Calabria.", "C", "»savage earthquakes«."),
            ("The author used to spend time in Calabria years ago.", "B", "»I misspent the Eighties in Italy«."),
            ("The family was pleasantly surprised to reach the beach easily.", "G", "»To our amazement it's accessible by double buggy«."),
            ("Nick didn't enjoy the journey but liked the hotel.", "D", "Slabe volje, dokler ne vidi predjedi v hotelu."),
        ], [("There are few British tourists staying in the hotel.", "E")]),
        ORKAN,
        GF("When humans walked across the Bering Strait, dogs walked with them", None, [
            ("as", "primer: as"),
            ("have", "Sedanji dovršnik: »have been part of human life«."),
            ("it", "»How is it that …«."),
            ("also / still / nevertheless / even", "Prislov."),
            ("after", "»being looked after«."),
            ("in / with", "»not found in primates«."),
            ("which / though / although / but / while", "Nasprotje: primati tega ne razumejo."),
            ("at / to", "»points at / to one of …«."),
            ("were", "Trpnik: »were raised«."),
            ("well / excellent", "»did just as well«."),
            ("about / over", "»controversy about this«."),
            ("a / no", "»It's a mystery«."),
            ("however / though", "Vrinek: »There is agreement, however, …«."),
            ("by", "»behaviours … by humans«."),
            ("with", "»identify with«."),
            ("if", "Drugi pogojnik: »if it were shown«."),
        ], "gf"),
        MUMIJE,
        FILM,
    ],
    2: POLA2,
    3: [
        {**PIS("Letter", """While on holiday in Great Britain last month, you were hit by a car. The driver gave you his insurance details.
Write a letter of about 100–120 words to the insurance company in which you:""", [
            "describe what happened;",
            "describe your injuries and claim compensation for them.",
        ], "100–120", [
            "## Zgradba pisma",
            ("Your address top right, date, the company's address on the left.", "Oblika pisma: oba naslova, datum, nagovor, pozdrav, ime in podpis."),
            ("On 20th July I was crossing the road at a zebra crossing in Oxford when a car hit me.", "1. alineja: opis nesreče."),
            ("I broke my arm and had to stay in hospital for three days.", "2. alineja: poškodbe."),
            ("I am therefore claiming compensation for my medical costs and the lost holiday.", "2. alineja: zahteva za odškodnino. Brez a ali b največ 3 točke za vsebino."),
            ("Yours faithfully, Dominik(a) Novak", ""),
        ], "Pismo zavarovalnici z opisom nesreče, poškodb in zahtevo za odškodnino; 100–120 besed.",
            glava="Prešernova 5\n1530 Srednja vas\nSlovenija\n\n26th August 2005\n\nPrudential Insurance Company\n22 Lothbury\nLondon WD2P\nUnited Kingdom\n\nDear Sir or Madam,"), "tocke": 18},
        ESEJ(ESEJ_TEME, "220–250", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 220–250 besed."),
    ],
}

VR = {
    1: [
        MRAVLJA,
        GAPS("'I wasn't so good at caring for cows'", None, {
            "A": "The biggest problem I had was colloquialisms.",
            "B": "The centre specialises in finding effective and sustainable ways of dealing with problems that local communities face on the ground.",
            "C": "Those resistant to malaria probably act as carriers of the disease, he says.",
            "D": "But he remains hopeful.",
            "E": "They just got laughed at because these people have kept bees all their lives.",
            "F": "I was causing too much trouble, so he sent me to school instead.",
            "G": "Local communities will soon be able to spray mosquito breeding grounds.",
            "H": "Ole-MoiYoi was asked to go along and decided it was the right thing to do.",
            "I": "They were not as wild as the African bees they had been using and produced excellent honey.",
            "J": "A mediocre cattle herder was on his way to becoming one of Africa's most prominent scientists.",
            "K": "He'd watch over them as they grazed, making sure they weren't attacked by the more ferocious animals.",
        }, [
            ("F", "Oče je ugotovil, da ni dober pastir; nato »The local school …«."),
            ("J", "Štipendija za Harvard: povprečen pastir na poti do znanstvenika."),
            ("A", "»I just couldn't understand people«: pogovorni izrazi."),
            ("H", "Kolega je dobil ponudbo v Nairobiju; »I always thought I'd go back«."),
            ("B", "Opis dela centra ICIPE; nato primeri pomoči skupnostim."),
            ("E", "Smejali so se jim; »still laughing, but for a totally different reason«."),
            ("I", "Posebej vzgojene matice: manj divje čebele in odličen med."),
            ("D", "Malarija ga jezi, a upa; »Two new ways … may make all the difference«."),
            ("G", "Pesticid Bt: škropljenje legel komarjev."),
        ], "K", "sentences", odvecnih=1),
        ORKAN,
        GF("Master of the Universe", None, [
            ("another", "primer: another"),
            ("as / while", "Časovni veznik."),
            ("has", "»he has come to personify«."),
            ("either", "»either by accident or …«."),
            ("from", "Predlog."),
            ("have", "»could have produced«."),
            ("with", "»peppered with«."),
            ("spent / enjoyed", "»holidays were spent in a gypsy caravan«."),
            ("Only", "»Only when … did he …«: inverzija."),
            ("moved / went / travelled", "»moved to Cambridge«."),
            ("kills", "Oziralni stavek o bolezni."),
            ("could / did / can", "»How could something like this happen to me?«"),
            ("into", "»plunged into despair«."),
            ("those / hard", "»in those days«."),
            ("same", "»much the same as now«."),
            ("however / though", "Vrinek."),
            ("then", "»then at the pinnacle of his renown«."),
            ("made / found / noticed", "»had made a mistake«."),
            ("it", "Zaimek."),
            ("the", "»In the seventies«."),
            ("way / manner", "»in a unique way«."),
            ("quite / now / actually / really", "Prislov."),
            ("was / got", "Trpnik: »was appointed«."),
            ("by", "»filled by Newton«."),
            ("selling / with", "»selling a …«."),
            ("read", "Trpni deležnik: »few read it from cover to cover«."),
        ], "gf"),
        MUMIJE,
        FILM,
    ],
    2: POLA2,
    3: [
        ESEJ(ESEJ_TEME, "180–220", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 180–220 besed."),
        LIT("Discuss Nick's first visit to Daisy and Tom.", "F. Scott Fitzgerald: The Great Gatsby", "220–250", [
            "## Načrt eseja",
            ("Teza: na prvem obisku Nick spozna razkošje in praznino sveta Buchananovih.", "Piši o obisku v 1. poglavju, ne o romanu ali Fitzgeraldu na splošno."),
            ("Prihod v East Egg, Tom, Daisy in Jordan; Jordan omeni Gatsbyja.", "Vključiš lahko Nickove vtise o kraju in osebah."),
            ("Večerja na verandi, Tomova knjiga, telefonski klic in napetost med Tomom in Daisy.", "Moralna presoja je sprejemljiva, če se opira na besedilo."),
            ("Odhod in Nickov sklep o obisku; lastna presoja.", ""),
        ], "Esej o Nickovem prvem obisku pri Daisy in Tomu na podlagi 1. poglavja; 220–250 besed."),
    ],
}
