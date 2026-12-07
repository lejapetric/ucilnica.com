# Angleščina, spomladanski rok 2006 (M061-241-1-1/2/3 osnovna, M061-242-1-1/3 višja raven; pola 2 je skupna). Naloge RIC,
# rešitve po navodilih za ocenjevanje M061-241-1-4; razlage so naše. Izhodiščnih besedil in posnetkov ne objavljamo.
# Zgradba 2006: kot 2007, a naloga z glagoli ima 15 vrzeli; pri slušnih nalogah ni primera.
LETO, ROK = 2006, "spomladanski"
DATUM = "sobota, 27. maj 2006"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m061-241-1-1/2006061309120661/?m=1193221080", 2: "https://www.ric.si/mma/m061-241-1-2/2006061310241377/?m=1193221115", 3: "https://www.ric.si/mma/m061-241-1-3/2006061310271753/?m=1193221137"},
    "VR": {1: "https://www.ric.si/mma/m061-242-1-1/2006061310291685/?m=1193221203", 2: "https://www.ric.si/mma/m061-241-1-2/2006061310241377/?m=1193221115", 3: "https://www.ric.si/mma/m061-242-1-3/2006061310303500/?m=1193221227"},
    "ocenjevanje": "https://www.ric.si/mma/m061-241-1-4/2006061310283786/?m=1193221169",
}
TOCKE = {("OR", 1): 65, ("OR", 2): 14, ("OR", 3): 38, ("VR", 1): 75, ("VR", 2): 14, ("VR", 3): 45}
CAS = {("OR", 1): "80 minut (40 + 40)", ("VR", 1): "80 minut (40 + 40)", ("OR", 3): "90 minut (30 + 60)", ("VR", 3): "90 minut (40 + 50)"}
DELI = {("OR", 3): {"A": "A) VODENI SPIS", "B": "B) DALJŠI PISNI SESTAVEK"},
        ("VR", 3): {"A": "A) DALJŠI PISNI SESTAVEK", "B": "B) KNJIŽEVNOST – PISNI SESTAVEK"}}

VIRI = {
    "Under African skies": ("Adapted from an article in The Guardian, 29 January 2004, by Rory Carroll",
        "Članek o velikem teleskopu SALT v južnoafriški puščavi Karoo in mestecu Sutherland."),
    "Freedom fighter": ("An article adapted from The Independent, 18 November 2004, by Clare Rudebeck",
        "Članek o Ilguilasu Weili in organizaciji Timidria, ki osvobaja sužnje v Nigru. Odstavki so označeni s črkami A–H."),
    "Brought to my knees by the Telemark ballet": ("Adapted from an article in The Observer, 7 December 2003, by Frances Stonor Saunders",
        "Avtorica opisuje, kako se je na Norveškem učila telemark smučanja. Povedi A–K so pod besedilom."),
    "Bike nation": ("Adapted from an article in The Guardian, 12 June 2004, by Merope Mills",
        "Potopis o kolesarjenju po kitajskem podeželju in ob Kitajskem zidu."),
    "Are you a lark or an owl?": ("Adapted from an article in The Guardian, 4 December 2003, by Michael Gross",
        "Članek o biološki uri, izmenskem delu in »škrjančkih« ter »sovah«."),
    "Beyond the city limits": ("Adapted from an article in The Guardian, 9 September 2004, by John Vidal",
        "Članek o hitri rasti mest in barakarskih naselij, začenši z Dako v Bangladešu."),
    "New York stories": ("Adapted from an article in The Independent on Sunday, 3 March 2002, by David Usborne",
        "Članek o lesenih vodnih stolpih na strehah Manhattna. Glagoli v oklepajih so ob vrzelih."),
    "Children to be banned from buying pets": ("Adapted from an article in The Independent, 14 July 2004, by Matthew Tempest",
        "Članek o predlogu zakona o zaščiti domačih živali v Veliki Britaniji. Besede v oklepajih so ob vrzelih."),
}

TELESKOP = SA("Under African skies", None, [
    ("How many factors make Northern Cape province an ideal astronomical site?", "Two (altitude and no light pollution).", "1.759 m nadmorske višine in brez svetlobnega onesnaženja. »Three« ni sprejeto."),
    ("What is the technological advantage of SALT over the Hobby-Eberly telescope?", "A redesigned optical system.", "Sprejeta je tudi daljša življenjska doba."),
    ("How will the gathered information reach scientists across the globe?", "Via the internet.", "Podatke naslednje jutro pošljejo po internetu."),
    ("What causes tension among SALT's employees?", "Racism / mixed races.", "Temnopolti zaposleni so povzročili razburjenje."),
    ("Why do local workmen get only temporary jobs on the SALT building site?", "Lack of skills and education.", "Zato le kratka ročna dela, npr. kopanje temeljev."),
    ("What steps were taken to reduce unemployment among the young?", "Two teaching positions for maths and science.", "Financirali so dve učiteljski mesti na šoli."),
    ("How do guest house owners attract tourists?", "With names of planets.", "Gostišči Jupiter in Galaxy. Odgovor »astro-tourism« ni sprejet."),
], ("When will the telescope start operating?", "Later this year."))

KOLO = TFNG("Bike nation", [
    ("Exodus offers cycling tours only to experienced cyclists.", "F", "Izlet je za vsakogar z osnovno kondicijo, ki zna voziti kolo."),
    ("Most villages in China are inaccessible.", "F", "Tudi najbolj oddaljene vasi imajo dobre ceste."),
    ("The Great Wall is in good condition everywhere.", "F", "Ponekod je obnovljen, drugje se ruši."),
    ("The best part of the cycling was on the Great Wall.", "F", "Po zidu niso smeli kolesariti; hodili so 10 km."),
    ("Cyclists are encouraged to keep up with the fastest of the group.", "F", "»It's a holiday, not a competition«."),
    ("The guides are very reliable and protective.", "T", "Dva vodnika: eden spredaj, drugi zadaj; ni se mogoče izgubiti."),
    ("The natives have started considering helmets obligatory.", "F", "Nihče na Kitajskem ne bi nosil čelade."),
    ("The car industry is owned exclusively by the state.", "NG", "O lastništvu avtomobilske industrije besedilo ne govori."),
    ("The old Chinese bikes are a better option to use in Beijing.", "T", "Novih koles tatovi ne bi pustili pri miru."),
], ("The woman cyclist stopped riding.", "F"))

NEWYORK = GF("New York stories", None, [
    ("missing", "primer: missing"),
    ("fell", "Preteklik: »last year«."),
    ("has been", "»For eight years«: sedanji dovršnik."),
    ("accompanied", "Trpni deležnik: »accompanied by Manuel«."),
    ("hasn't been cleaned", "Sedanji dovršnik v trpniku, zanikano."),
    ("being", "Po predlogu »Far from« pride -ing."),
    ("doesn't have", "Splošno dejstvo, zanikano."),
    ("driven", "Trpni deležnik: »systems driven by pumps«."),
    ("takes", "Splošno dejstvo: »Gravity then takes it down«."),
    ("am relieved", "Pridevnik na -ed: »I am relieved to hear«."),
    ("working", "Po »never tires of« pride -ing."),
    ("is", "Prvi pogojnik: »If there is …«."),
    ("will be thrilled / are going to be thrilled", "Prihodnjik v glavnem stavku."),
    ("broke", "Preteklik: »every one of them broke into a smile«."),
    ("to use", "Nedoločnik za »taboo«."),
    ("will mind", "Prihodnjik: malokdo bo imel kaj proti."),
], "vb")

LJUBLJENCI = GF("Children to be banned from buying pets", None, [
    ("government", "primer: government"),
    ("responsible", "»mature enough to be responsible for«."),
    ("addition(s)", "»any new addition to the family home«."),
    ("cruelty", "Samostalnik: npr. mučenje živali."),
    ("keeping", "»keeping an animal is a privilege«: gerundij kot osebek."),
    ("health", "»animal health and welfare minister«."),
    ("truly", "Prislov: »do not truly appreciate«."),
    ("useful", "»a useful role«."),
    ("captivity", "»in captivity«."),
    ("scientific", "»overwhelming scientific … opinion«."),
    ("annually", "Prislov: vsako leto."),
], "wf")

PODNEBJE = REC("Climate changes", "You are going to hear an interview about climate changes.", None)
ROZMARIN = REC("Rosemary", "You are going to hear a programme about rosemary.", None)
POLA2 = [
    TF(PODNEBJE, [
        ("Scientists think new ideas represent no harm to conventional ones.", "F", "Okoljevarstveniki se bojijo, da bi nove ideje spodkopale običajne pristope."),
        ("Professor Sheppard is the director of \"Friends of the Earth\".", "F", "Za Friends of the Earth dela Roger Higman; Sheppard je organizator simpozija."),
        ("Some unusual ideas are discussed at symposium.", "T", "Baloni, ki odbijajo sončne žarke, železni opilki v morju."),
        ("Dumping iron filings in the sea is frightening.", "T", "»the scary one is putting iron filings in the sea«."),
        ("Scientists should inform people about their fears.", "T", "»scientists have a duty to discuss them … and if they think they are scary to say so«."),
        ("Scientists have difficulties in finding a proper solution.", "T", "Iščejo, katere možnosti sploh imajo smisel."),
        ("Government tries hard to improve its attitude towards energy.", "F", "Higman: vlada ne ukrepa za varčevanje z energijo."),
    ], None),
    LNOTE(ROZMARIN, [
        ("Where was Edward III's mother-in-law from?", "France.", "»who was a French woman«."),
        ("Who was Sir Thomas More reminded of when he smelt rosemary?", "His friends.", "»Friendship« ni sprejet."),
        ("Where would you put rosemary to keep bad dreams away?", "Under the bed.", "»you'd put it under the bed«."),
        ("How old was the Queen of Hungary when she used the Hungary water on her face?", "72.", "»the seventy-two year old Queen of Hungary«."),
        ("What did the king of Poland do?", "He proposed to the Queen of Hungary.", "»proposed to her at once«."),
        ("Whom did the Elizabethan gentlemen punish when hitting rosemary?", "Their wives.", "»to cut their wife down to size«."),
        ("How does rosemary make your hair look?", "(Fantastically) glossy.", "»it makes it fantastically glossy«."),
    ], None),
]

ESEJ_TEME = ["Being different means being unpopular", "If you play with fire, you get burnt"]
ESEJ_KORAKI = [
    "## Načrt",
    ("Uvod: preoblikuj trditev in povej stališče.", "Razpravljalni esej z utemeljenim mnenjem."),
    ("1. naslov: drugačnost in njene posledice (izključenost, a tudi izvirnost in spoštovanje).", "Sprejeto je vse, kar govori o drugačnosti in posledicah."),
    ("2. naslov: zavestno ali nezavedno izpostavljanje tveganjem (droge, hitra vožnja, laži).", "Dobesedno branje (igra z ognjem) je sprejemljivo; le o uporabi ognja ni povsem ustrezno."),
    ("Sklep: stališče z drugimi besedami.", ""),
]

OR = {
    1: [
        TELESKOP,
        MATCH("Freedom fighter", None, {
            k: (f"Paragraph {k}", "") for k in "ABCDEFGH"
        }, [
            ("Timidria was the first organisation in the region that helps slaves.", "C", "»Before then, slaves had nowhere to run to«."),
            ("Timidria was founded as a result of Weila's experience with prejudice.", "F", "Predsodki so bili eden od razlogov za ustanovitev."),
            ("Slavery was introduced in Niger about two centuries ago.", "H", "»since the 19th century«."),
            ("Slavery has recently been declared a criminal activity in Niger.", "D", "Od maja 2003 je suženjstvo kaznivo."),
            ("Weila is known and appreciated outside Niger as well.", "C", "V Londonu prejme nagrado Anti-Slavery International."),
            ("Financial constraints influence Timidria's activities.", "G", "»limited by lack of funds«."),
            ("Some slave owners are afraid to be sentenced to jail.", "D", "Poglavar se je hotel izogniti aretaciji."),
            ("Weila's formal education started by pure chance.", "E", "»Through a quirk of fate«: v šolo so poslali njega namesto poglavarjevega sina."),
            ("Wanagoda found shelter within the Timidria organisation.", "B", "V pisarni Timidrie so jo oblekli, nahranili in ji pomagali."),
        ], [("After the unbearable abuse, Wanagoda got the courage to break free.", "A")]),
        KOLO,
        GF("Are you a lark or an owl?", None, [
            ("by", "primer: by"),
            ("an", "»such an in-built biological clock«."),
            ("about", "»know quite a lot about«."),
            ("why", "»that's why«."),
            ("been", "Sedanji dovršnik v trpniku: »It has been …«."),
            ("of", "»the rest of the body«."),
            ("it", "Predmetni »it«: »made it possible«."),
            ("in", "»in shifts«."),
            ("during", "»during the day«."),
            ("at", "»uncomfortable at first«."),
            ("and", "»back and forth«."),
            ("with", "»People with a natural rhythm«."),
            ("who", "Oziralni zaimek za osebe v vrinku."),
            ("when / while / (al)though", "Veznik."),
            ("the", "Presežnik: »the …«."),
            ("that / how / why", "»it is clear that«."),
        ], "gf"),
        NEWYORK,
        LJUBLJENCI,
    ],
    2: POLA2,
    3: [
        {**PIS("Letter", """You have invited your friend for a trip to Cornwall with an English agency and you have already paid for the trip for both of you, but your friend cannot come.
Write a letter to the travel agency in which you:""", [
            "explain what happened, and",
            "suggest two possible solutions.",
        ], "100–120", [
            "## Zgradba pisma",
            ("Your address top right, date, the agency's address on the left.", "Oblika pisma: oba naslova, datum, nagovor, pozdrav, ime in podpis."),
            ("I booked and paid for your Cornwall trip for two, but my friend has broken her leg and cannot travel.", "1. alineja: kaj se je zgodilo; ne prepisuj iztočnice."),
            ("Could another friend of mine travel instead, with the booking changed to her name?", "1. predlog."),
            ("Alternatively, could you refund half of the price or move her place to a later trip?", "2. predlog; vsak naj bo več kot ena poved."),
            ("Yours sincerely, Dominik(a) Novak", ""),
        ], "Pismo agenciji z obliko pisma, razlago in dvema predlogoma; 100–120 besed.",
            glava="Prešernova 5\n1530 Srednja vas\nSlovenija\n\n27th May 2006\n\nStephanie Finbarr\nTravel Agency Astor\n4 Leinster Square\nNW London\n\nDear Ms Finbarr,"), "tocke": 18},
        ESEJ(ESEJ_TEME, "220–250", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 220–250 besed."),
    ],
}

VR = {
    1: [
        TELESKOP,
        GAPS("Brought to my knees by the Telemark ballet", None, {
            "A": "He couldn't do it – he kept bashing into the cameraman.",
            "B": "They take long, gliding turns, using the two skis as one extended flotation device.",
            "C": "But they didn't find an effective substitute until the mid-1980s, when plastic, laminated skis finally caught up.",
            "D": "This movement automatically pulls the heel up.",
            "E": "I am completely buried in a thick duvet of snow.",
            "F": "If you want to get away from the madding crowd, this is the place to be.",
            "G": "Nothing can go wrong.",
            "H": "After all, how hard could it be?",
            "I": "He is still worshipped in Norway as the father of modern-day skiing.",
            "J": "When you need to stop, you should never lean too far forward.",
            "K": "As his tongue stuck to the icy rail the lift whirred into action again, leaving him frantically trying to release himself, like a scene out of Dumb and Dumber.",
        }, [
            ("H", "Film prikaže telemark kot lahek; nato »It doesn't look that difficult«."),
            ("G", "Premikajo se počasi, zato je prepričana, da gre lahko vse le dobro."),
            ("E", "Tišina; zakopana v sneg se ne more izvleči."),
            ("A", "Douglas se ni znal ustaviti; zato ga je Olav ležeč prijel za smuči."),
            ("I", "Sondre Norheim, izumitelj vezi, »father of modern-day skiing«."),
            ("C", "Lesene smuči kot deske; nadomestilo šele s plastičnimi sredi osemdesetih."),
            ("J", "»Why? The gravity will pull you onto the ground«: ne nagibaj se naprej."),
            ("D", "Spuščanje kolena samodejno dvigne peto."),
            ("B", "Starejši smučajo brez palic, z dolgimi drsečimi zavoji."),
        ], "K", "sentences", odvecnih=1),
        KOLO,
        GF("Beyond the city limits", None, [
            ("one", "primer: one"),
            ("up", "»ended up in a shantytown«."),
            ("work / employment", "»lucky to find work«."),
            ("pay / cover", "»to pay the rent«."),
            ("few", "»just a few feet below«."),
            ("the", "»the whole community«."),
            ("was", "Trpnik v pretekliku."),
            ("exist / be", "»will probably not exist in three years«."),
            ("in", "»in advance of«."),
            ("have", "Prihodnji dovršnik: »will have exploded«."),
            ("meets / gathers / starts / begins / opens", "Sedanjik za načrtovan dogodek."),
            ("like", "»slum dwellers like Honufa«."),
            ("which / that", "Oziralni zaimek za poročilo."),
            ("then / 2030", "»By then«."),
            ("at", "»at a … rate«."),
            ("an", "»an urban one«."),
            ("point", "»a turning point«."),
            ("Ages / ages", "»the Middle Ages«; »age« ni sprejet."),
            ("live / think", "»the way we all live«."),
            ("place", "»now taking place«."),
            ("were", "»there were«."),
            ("than", "Primerjava."),
            ("to", "»Contrary to popular imagination«."),
            ("by", "»a new book by …«."),
            ("these / such / those", "Kazalni zaimek."),
            ("for", "»services for their inhabitants«."),
        ], "gf"),
        NEWYORK,
        LJUBLJENCI,
    ],
    2: POLA2,
    3: [
        ESEJ(ESEJ_TEME, "180–220", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 180–220 besed."),
        LIT("Compare Gatsby's and Daisy's attitude to money.", "F. Scott Fitzgerald: The Great Gatsby", "220–250", [
            "## Načrt eseja",
            ("Teza: za Gatsbyja je denar sredstvo, da osvoji Daisy; za Daisy je samoumeven in pomeni varnost.", "Govoriti moraš o obeh; le Gatsby z bežno omembo Daisy je še sprejemljivo."),
            ("Gatsby: sumljivo bogastvo, zabave, hiša nasproti Daisy, prizor s srajcami.", "Navajaj prizore, kjer je govor o denarju."),
            ("Daisy: »Her voice is full of money«, poroka s Tomom, odločitev za varnost.", "Le o denarju na splošno (prohibicija, bogataši) je nesprejemljivo."),
            ("Sklep: primerjava in lastna presoja.", ""),
        ], "Primerjalni esej o odnosu Gatsbyja in Daisy do denarja, podprt s primeri; 220–250 besed."),
    ],
}
