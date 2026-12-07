# Angleščina, jesenski rok 2004, 2. izpitni dan (M042-241-2-1/2/3 osnovna, M042-242-2-1/3 višja raven; pola 2 je skupna).
# Naloge RIC, rešitve po navodilih za ocenjevanje M042-241-2-4; razlage so naše. Izhodiščnih besedil in posnetkov ne objavljamo.
# Zgradba 2004: povezovanje in TRUE/FALSE/NOT GIVEN imata po 10 postavk, pri slušnih nalogah ni primera.
LETO, ROK, IZVEDBA = 2004, "jesenski", 2
DATUM = "torek, 31. avgust 2004"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m042-241-2-1/2011021812570561/?m=1298030225", 2: "https://www.ric.si/mma/m042-241-2-2/2011021812572811/?m=1298030248", 3: "https://www.ric.si/mma/m042-241-2-3/2011021812574936/?m=1298030269"},
    "VR": {1: "https://www.ric.si/mma/m042-242-2-1/2011021813230299/?m=1298031782", 2: "https://www.ric.si/mma/m042-241-2-2/2011021812572811/?m=1298030248", 3: "https://www.ric.si/mma/m042-242-2-3/2011021813215837/?m=1298031718"},
    "ocenjevanje": "https://www.ric.si/mma/m042-241-2-4/2011021812580900/?m=1298030289",
}
TOCKE = {("OR", 1): 67, ("OR", 2): 14, ("OR", 3): 38, ("VR", 1): 76, ("VR", 2): 14, ("VR", 3): 45}
CAS = {("OR", 1): "80 minut (40 + 40)", ("VR", 1): "80 minut (40 + 40)", ("OR", 3): "90 minut (30 + 60)", ("VR", 3): "90 minut (40 + 50)"}
DELI = {("OR", 3): {"A": "A) VODENI SPIS", "B": "B) DALJŠI PISNI SESTAVEK"},
        ("VR", 3): {"A": "A) DALJŠI PISNI SESTAVEK", "B": "B) KNJIŽEVNOST – PISNI SESTAVEK"}}

VIRI = {
    "What time is it? Well, no one knows for sure.": ("Adapted from an article in The Guardian, 26 June 2003, by David Adam",
        "Članek o različnih časovnih lestvicah, atomskem času in prestopnih sekundah."),
    "Autistic differences": ("Adapted from an article in The Observer Magazine, 27 April 2003, by Kate Kellaway",
        "Članek o pisatelju Marku Haddonu in njegovem romanu o dečku z Aspergerjevim sindromom. Odstavki so označeni s črkami A–H."),
    "A place where the past is not another country": ("Adapted from the article in The Independent, 11 August 2002, by John Warburton-Lee",
        "Potopis o Arequipi in kanjonu Colca v Peruju. Povedi A–K so pod besedilom."),
    "The hidden treasure": ("Adapted from the article in The Guardian, 7 May 2003, by Fred Pearce",
        "Članek o botaniku Louu Jostu in endemičnih orhidejah v Andih v Ekvadorju."),
    "Cyprus – the jewel of the Mediterranean": ("Adapted from an advertisement in The Observer Magazine, 8 June 2003",
        "Oglas, ki predstavlja Ciper kot počitniški cilj."),
    "Fathers deserve their special day": ("Adapted from an article in The Observer Magazine, 15 June 2003, by Barbara Ellen",
        "Avtorica piše o očetovskem dnevu in svojem nenavadnem očetu."),
    "The sickness in health": ("Adapted from an article in The Observer Magazine, 15 June 2003, by Dr Simon Atkins",
        "Zdravnik piše o duševni stiski med zdravniki in o svoji izkušnji. Glagoli v oklepajih so ob vrzelih."),
    "The quest for happiness": ("Adapted from an article in The Independent, 7 October 2002, by Lewis Wolpert",
        "Članek o tem, kaj ljudi osrečuje. Besede v oklepajih so ob vrzelih."),
}

CAS_ = SA("What time is it? Well, no one knows for sure.", None, [
    ("What is surprising about telling time?", "There is no single accepted way / different timescales.", "»there is not a single accepted way of telling the time«."),
    ("Who is in charge of time standards?", "The ITU (International Telecommunication Union).", "»the global body that agrees time standards«."),
    ("What influences the speed of the Earth?", "The pull of the moon.", "Luna Zemljo počasi zavira."),
    ("What is used to balance the celestial time scale with atomic time?", "Leap seconds.", "Ure občasno ustavijo za sekundo."),
    ("How many time measuring systems do we have?", "Three.", "GPS čas, koordinirani svetovni čas in mednarodni atomski čas."),
    ("What is used in air navigation to avoid confusion between different timescales?", "Computer software.", "Programska oprema pretvarja med lestvicami."),
    ("Who would be affected by Klepczynski's solution?", "Astronomers and future generations.", "Teleskopi bi se razglasili, sonce bi vzhajalo vse pozneje."),
], ("What is Group 7A trying to do?", "Define time."))

ORHIDEJE = TFNG("The hidden treasure", [
    ("Lou Jost graduated from Yale University.", "NG", "O njegovem študiju besedilo ne govori."),
    ("Jost's collection of orchids is unique.", "T", "»plants found nowhere else on the planet«."),
    ("A lot of sunlight is essential for orchids to grow.", "F", "Rastejo v vlažnem okolju brez sonca."),
    ("It is feared that all endemic plants in Ecuador will disappear.", "F", "Ogroženi so štirje od petih, ne vsi."),
    ("Jost is successful in finding new sorts of orchids.", "T", "Našel je 90 endemičnih orhidej in nove vrste Teagueia."),
    ("Jost's discoveries chalenge the accepted theories about the development of endemic plants.", "T", "»his findings conflict with conventional thinking«."),
    ("Jost thinks it is possible for endemic orchids to grow elsewhere.", "F", "»they literally cannot grow anywhere else«."),
    ("It is believed that some endangered plants might survive global warming.", "T", "Morda bolje iščejo nova ozemlja, kot so mislili."),
    ("When exploring some regions, scientists were attacked by Shuar Indians.", "NG", "Indijanci nekatera območja varujejo; o napadih ni govora."),
    ("19th century discoveries inspire Jost to continue his exploration.", "T", "Sledi svojemu vzorniku Richardu Spruceu."),
], ("Highly valued plants were found in the remote regions of Ecuador.", "T"))

ZDRAVNIKI = GF("The sickness in health", None, [
    ("being", "primer: being"),
    ("were staring / stared", "»even when they were staring me in the face«."),
    ("chose", "Preteklik."),
    ("don't get", "Splošna resnica, zanikano."),
    ("having", "Po predlogu »to« (»are to having«) pride -ing."),
    ("(have) pretended / have been pretending", "»for generations«: sedanji dovršnik."),
    ("to treat", "Namen; »treating« ni sprejet."),
    ("be given", "Trpnik po »have to«."),
    ("is", "Sedanjik; »was« ni sprejet."),
    ("compared", "»compared to«."),
    ("deals / is dealing", "Sedanjik."),
    ("was taken", "Trpnik v pretekliku."),
    ("was", "Preteklik."),
    ("had completed", "Predpreteklik."),
    ("(being) tied", "»with … energy tied up«."),
    ("tried", "Preteklik; »was trying« ni sprejet."),
], "vb")

SRECA = GF("The quest for happiness", None, [
    ("manager", "primer: manager"),
    ("important", "»an important problem«."),
    ("reasonable", "»a reasonable amount of happiness«."),
    ("calculations", "Samostalnik, množina."),
    ("Envy", "Samostalnik kot osebek."),
    ("apparently", "Vrinek, prislov."),
    ("mountaineering", "»A nice analysis was made of mountaineering«."),
    ("completion", "Samostalnik."),
    ("behaviours", "»among the many behaviours«."),
    ("characteristic", "»it is a characteristic of happiness«."),
    ("pleasure", "»the pleasure in approaching some goal«."),
], "wf")

TOPLICE = REC("Health resorts", "You are going to hear a recording about health resorts.", None)
DREVESA = REC("Supertrees", "You are going to hear an interview with Tim Rollinson about supertrees.", None)
POLA2 = [
    TF(TOPLICE, [
        ("All the British spas are now out of use.", "F", "Vodo lahko še pijete; nekaj izjem obratuje."),
        ("Bath will offer new health and leisure facilities.", "T", "Odpirajo nov center z bazeni in parnimi kopelmi."),
        ("Bath spa water has two healing effects.", "T", "Čisti kri in pomaga prebavi."),
        ("Patients used to receive free treatments if prescribed by a doctor.", "T", "Do 70. let je plačal NHS."),
        ("Sea-side spas have been making good use of their resources.", "F", "Velika Britanija je priložnost zamudila."),
        ("Nowadays German patients receive shorter spa treatments.", "T", "Tri tedne namesto štirih."),
        ("The survival of spas depends on additional funding from the government.", "F", "Odvisni so od samoplačnikov."),
    ], None),
    LNOTE(DREVESA, [
        ("Why are supertrees important for the soil?", "They stabilise it.", "»they can stabilise the soil«."),
        ("Which people are wondertrees important for?", "Poor farmers.", "Pomagajo pri preživljanju."),
        ("Why did supertrees grow better out of their natural habitat?", "They were not attacked by pests.", "Zunaj domačega okolja ni škodljivcev."),
        ("Why has one sort of supertrees represented a problem for farmers?", "It became a weed / grows too fast.", "Ne morejo se ga znebiti."),
        ("Where were some tropical trees less problematic?", "Within their own environments.", "»V tropskih gozdovih« ni sprejeto."),
        ("What did the Forestry Commission decide to do about tropical trees?", "Not to import them.", "»decided not to go ahead and import these trees«."),
        ("What do the Forestry Commission try to include in their management?", "Nature conservation.", "»nature conservation, integrated into their management«."),
    ], None),
]

ESEJ_TEME = ["Teenagers' rights are often violated", "The more things you own, the more you are owned by things"]
ESEJ_KORAKI = [
    "## Načrt",
    ("Uvod: preoblikuj trditev in povej stališče.", "Razpravljalni esej z utemeljenim mnenjem."),
    ("1. naslov: pravice mladostnikov doma, v šoli in v družbi; primeri kršitev.", "Podpri s primeri."),
    ("2. naslov: lastnina, skrb zanjo, potrošništvo in svoboda.", "Lastna izkušnja je dobrodošla."),
    ("Sklep: stališče z drugimi besedami.", ""),
]

OR = {
    1: [
        CAS_,
        MATCH("Autistic differences", None, {
            k: (f"Paragraph {k}", "") for k in "ABCDEFGH"
        }, [
            ("Haddon is going to exhibit his paintings.", "C", "Pripravlja 30 slik za razstavo v Oxfordu."),
            ("The author of the article likes Haddon's novel.", "B", "»I agree with all this«."),
            ("Haddon helped the disabled in different parts of Britian.", "E", "Prostovoljec na Škotskem in v Londonu."),
            ("Haddon liked mathematics.", "G", "»maths had been his thing«."),
            ("The Curious Incident of the Dog in the Night-time is being published in many countries.", "A", "»sold to every country you could think of«."),
            ("The novel's main character, Christopher, has a talent for maths.", "B", "»his mathematical virtuosity«."),
            ("Haddon's university days in Oxford were unsuccessful.", "H", "»Oxford was a washout«."),
            ("Haddon tries to put himself into other people's shoes.", "F", "»thinking of what it might be like to be other people«."),
            ("Haddon has many talents.", "C", "Pisatelj, ilustrator, pesnik, slikar."),
            ("Haddon got an inspiration for the novel from a picture.", "D", "Podoba mrtvega psa z vilami."),
        ], [("Haddon's novel The Curious Incident of the Dog in the Night-time has caught filmmakers' attention.", "A")]),
        ORHIDEJE,
        GF("Cyprus – the jewel of the Mediterranean", None, [
            ("as", "primer: as"),
            ("with", "»with transparent waters«."),
            ("why", "»reasons why«."),
            ("it", "»makes it among the most welcoming«."),
            ("for", "»value for money«."),
            ("when", "»when it comes to«."),
            ("and / with", "Priredje."),
            ("where", "»the same village where …«."),
            ("who / that", "»those who put a premium on«."),
            ("on / across", "Predlog."),
            ("to", "»second to none«."),
            ("by", "Trpnik: »attended by«."),
            ("no", "»It is no surprise«; »a« ni sprejet."),
            ("after", "»after all«."),
            ("that", "»it comes as a shock that …«."),
            ("was", "»when he was looking for«."),
        ], "gf"),
        ZDRAVNIKI,
        SRECA,
    ],
    2: POLA2,
    3: [
        {**PIS("Letter", """EXPLORE WORLDWIDE – Get closer. Discovery, culture, walking, trekking, wilderness, wildlife. Over 300 small group adventures in 100 countries worldwide.
Seeing the above advertisement, you have decided to ask for more information. Write a letter of about 100–120 words in which you:""", [
            "say what sort of holiday you want and where;",
            "ask for two pieces of information and explain why you need it.",
        ], "100–120", [
            "## Zgradba pisma",
            ("Your address top right, date, the company's address on the left.", "Oblika pisma: oba naslova, datum, nagovor, pozdrav, ime in podpis."),
            ("I saw your advertisement and I would like to go trekking in Nepal next summer.", "1. alineja: vrsta počitnic, kje in zakaj."),
            ("Could you tell me how big the groups are? I prefer small groups because …", "2. alineja: prva informacija z utemeljitvijo."),
            ("I would also like to know the price, as I am a student with a limited budget.", "2. alineja: druga informacija z utemeljitvijo. Le ena iztočnica pomeni največ 3 točke."),
            ("Yours faithfully, D. Novak", ""),
        ], "Odgovor na oglas z opisom želenih počitnic in dvema utemeljenima vprašanjema; 100–120 besed.",
            glava="Prešernova 5\n1530 Srednja vas\nSlovenija\n\n31st August 2004\n\nExplore Worldwide\n80 Wimpole Street\nLondon WIG 9RU\n\nDear Sir or Madam,"), "tocke": 18},
        ESEJ(ESEJ_TEME, "220–250", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 220–250 besed."),
    ],
}

VR = {
    1: [
        CAS_,
        GAPS("A place where the past is not another country", None, {
            "A": "Overhead, condors soared on the thermals.",
            "B": "The festivities had already begun and the Plaza was lined with cheering crowds.",
            "C": "Dressed in fine robes, she was led to the 20,700ft summit of Nevado Ampato.",
            "D": "Elegant colonial arcades complete the square.",
            "E": "Monks and nuns used to be publicly killed.",
            "F": "Arequipa is a city to savour at leisure.",
            "G": "Behind them stretched lines of brown thatched houses, built of stone and mudbrick.",
            "H": "Inside its buttressed walls, 200 nuns and their servants lived in seclusion, praying for the souls of their families and their patrons.",
            "I": "Dancers dressed as Inca warriors led a procession to the church where a priest held mass.",
            "J": "Every available inch of ground has been terraced.",
            "K": "Black ash covered the summit of Ampato and absorbed the sun's heat, causing the ice to melt.",
        }, [
            ("C", "Izbrana za žrtev; odpeljana na vrh, kjer jo je doletel udarec sekire."),
            ("D", "Opis trga: katedrala na eni strani, arkade dopolnijo trg."),
            ("B", "Predvečer praznika; »After two days of parades …«."),
            ("H", "Samostan Santa Catalina: »a city within a city«."),
            ("F", "Mirno vzdušje; »plenty of quiet places«."),
            ("J", "Terase; »Many date back more than 1,500 years«."),
            ("G", "Ženske na trgu, za njimi hiše s slamnato streho."),
            ("A", "Dolina oživi; nad njo jadrajo kondorji."),
            ("I", "Fiesta: procesija do cerkve; »Afterwards, plaster statues …«."),
        ], "K", "sentences", odvecnih=1),
        ORHIDEJE,
        GF("Fathers deserve their special day", None, [
            ("life", "primer: life"),
            ("like", "»shaped like golf balls«."),
            ("same", "»in quite the same way«."),
            ("don't", "»fathers don't really deserve«."),
            ("It", "»It is all different now«; »This« ni sprejet."),
            ("woman / mother", "»as much as any woman«."),
            ("and", "»bitching and sulking«."),
            ("looks / is", "»how pretty his hair looks«."),
            ("what", "»is what is commonly known as«."),
            ("has", "»has been to embarrass«."),
            ("course", "»Of course«."),
            ("turning / showing", "»remember him turning up«."),
            ("head", "»a dusty hat on his head«."),
            ("friends", "»My close friends«."),
            ("had / once", "»who had chased them out«."),
            ("an / one", "»There was also an …«; »this« ni sprejet."),
            ("but", "Nasprotje."),
            ("in(to)", "»trip into the World of Work«."),
            ("him", "»accompanying him«."),
            ("for / involving", "Predlog."),
            ("myself", "Povratni zaimek; »me« ni sprejet."),
            ("because", "»because then I'd have to …«."),
            ("away", "»living 100 miles away«."),
            ("by", "Predlog."),
            ("from", "»excuse me from anything«."),
            ("If", "»If they're still selling them …«; »And« ni sprejet."),
        ], "gf"),
        ZDRAVNIKI,
        SRECA,
    ],
    2: POLA2,
    3: [
        ESEJ(ESEJ_TEME, "180–220", ESEJ_KORAKI,
            "Argumentativni esej na enega od naslovov z jasnim stališčem, argumenti in primeri; 180–220 besed."),
        LIT("Discuss Professor Higgins's attitude to Eliza.", "George Bernard Shaw: Pygmalion", "220–250", [
            "## Načrt eseja",
            ("Teza: Higgins vidi v Elizi poskus, ne človeka; šele na koncu jo začne ceniti.", "Piši o Higginsovem odnosu do Elize, ne o drami ali Shawu na splošno."),
            ("Začetek: zaničevanje, stava s Pickeringom, grobo vedenje.", "Navajaj prizore iz besedila."),
            ("Po zabavi pozabi nanjo; prepir v 4. in 5. dejanju.", "Mnenja se lahko razlikujejo, a morajo izhajati iz besedila."),
            ("Sklep: primerjava s Pickeringom in lastna presoja.", ""),
        ], "Esej o odnosu profesorja Higginsa do Elize, podprt s primeri; 220–250 besed."),
    ],
}
