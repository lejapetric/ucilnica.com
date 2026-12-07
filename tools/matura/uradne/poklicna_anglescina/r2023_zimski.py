# Angleščina, poklicna matura, zimski rok 2023 (februar 2024; P233-A221-1-1/2), rešitve po navodilih za ocenjevanje P233-A221-1-3.
# Stara oblika izpita: izpitna pola 1 bralno razumevanje (30 točk), izpitna pola 2 pisno sporočanje. Izhodiščnih besedil ne objavljamo.
LETO, ROK, DATUM = 2023, "zimski", "ponedeljek, 5. februar 2024"
_R = "https://www.ric.si/mma/"
RIC = {1: _R + "P233-A221-1-1.pdf/20240407132622/?m=1712489182", 2: _R + "P233-A221-1-2.pdf/20240407132623/?m=1712489182",
       "ocenjevanje": _R + "P233-A221-1-3.pdf/20240407132624/?m=1712489182"}

VIRI = {
    "Deadlines, distractions and difficult books: how university differs from school": (
        "Prirejeno po članku Lucy Jolin, The Guardian",
        "Članek o razlikah med šolo in univerzo (samostojno učenje, branje, pisanje, prijatelji) z nasveti za delo in roke. V besedilu je osem vrzeli (1–8)."),
    "All in a night’s work": (
        "Prirejeno po: Hannah Summers, National Geographic Traveller (UK), februar 2021",
        "Reportaža novinarke, ki je kot prostovoljka z dvema čuvajema (H in J) patruljirala v namibijskem rezervatu Zannier in varovala nosoroge pred krivolovci."),
    "Forget dogs: these rats could be the future of search and rescue": (
        "Prirejeno po intervjuju v reviji Science",
        "Intervju (odstavki A–G) z Donno Kean iz organizacije APOPO, ki afriške velikanske podgane uri za iskanje ljudi pod ruševinami."),
    "The do-over": (
        "Prirejeno po: Chris Harrigan, Frankie, september 2020",
        "Šaljiv osebni zapis v sedmih pomešanih odstavkih (A–G) o avtorjevem neuspešnem učenju francoščine v Parizu."),
}

BRANJE = [
    N("gaps", "Deadlines, distractions and difficult books: how university differs from school",
      "Dele povedi (A–K) razporedite na ustrezna mesta (1–8) v besedilu. Dve možnosti sta odveč.", [
          ("“At university, answers will be less clear. __1__, and a much wider range of reading.”", "H", "»There is more for the student to think through« nadaljuje misel o manj jasnih odgovorih."),
          ("At school, support is always there: at university, you’ll have to seek it out __2__.", "K", "»and don’t be afraid to do so« – nato citat, da lahko prosiš za pomoč."),
          ("“I found my personal tutor very supportive and very quick to respond on email, __3__ if I had a question.”", "J", "»and I’d always stay behind after lectures«."),
          ("“The only people you are guaranteed to __4__ are your flatmates …”", "E", "»see with any regularity socially«."),
          ("… learn to prioritise tasks into urgent and non-urgent – you could even __5__.", "G", "»assign each task a number for importance«."),
          ("… big tasks can seem intimidating, so tackle them __6__ first.", "C", "»by breaking them down into smaller chunks« – »them« so velike naloge."),
          ("Take your deadlines seriously. __7__, you could end up with an awful lot of work …", "F", "»If you start missing them« – »them« so roki."),
          ("Don’t be afraid to enjoy some free time … You’ll __8__.", "I", "»struggle to concentrate without it« – brez prostega časa."),
      ], (None, "Primer 0: A (time management skills and work out)"),
      deli={"A": "time management skills and work out", "B": "if you follow them regularly", "C": "by breaking them down into smaller chunks",
            "D": "talking to him didn’t help very much", "E": "see with any regularity socially", "F": "if you start missing them",
            "G": "assign each task a number for importance", "H": "there is more for the student to think through", "I": "struggle to concentrate without it",
            "J": "and I’d always stay behind after lectures", "K": "and don’t be afraid to do so"}),
    N("mc", "All in a night’s work", "Obkrožite črko pred delom stavka, ki pravilno dopolni poved o besedilu. Pri vsaki povedi je možna le ena rešitev.", [
        ("The Naankuse Foundation ranger training programmes are unique in that they", ["welcome tourists.", "take place at night.", "involve frontline conservation.", "last between a week and a month."], "A",
         "Prvič so tak program odprli »to everyday travellers«."),
        ("The Zannier Reserve", ["is where the Naankuse Foundation’s main office building is located.", "is a vast area of bushland dedicated to wildlife conservation.",
                                  "is the home of a couple of former circus elephants.", "is home to 27,000 rhinos and hundreds of baboons."], "B",
         "»Their office?« je šala: pisarna je velik rezervat. Sloni niso bili v cirkusu, rešili so jih pred prodajo."),
        ("Rhino horn", ["is in high demand due to its alleged healing properties.", "is where the poachers aim when they shoot the animals.",
                        "from one animal is worth between £20,000 and £75,000.", "from desert-adapted rhinos has caused a crash in prices."], "A",
         "Na Kitajskem velja za »wonder-cure«; cena 20.000–75.000 £ je za kilogram."),
        ("The phrase “Boots on the ground” refers to", ["the importance of wearing desert-appropriate footwear.", "the donations paying for the equipment the rangers use.",
                                                       "the noise of heavy footsteps scaring away wildlife.", "the need to have more people patrolling the reserve."], "D",
         "»More eyes, more ears.«"),
        ("Rhino poachers", ["live highly secretive lives.", "also deal in human and drug trafficking.", "are well-trained and extremely strategic in their work.",
                            "have kidnapped rangers’ families to extort money."], "C",
         "»a highly skilled, planned operation«. Skrivno živijo čuvaji; družine so ugrabili za informacije, ne za denar."),
        ("The author spends the days", ["relaxing out of her uniform.", "following H and J’s footprints.", "looking for litter indicating human presence.",
                                        "carrying weapons in case of a confrontation with poachers."], "C", "Išče »a lone cigarette butt, a footprint …«."),
        ("After the patrols, the author", ["prepares a simple meal for the group.", "delights in observing scenes of wildlife.", "reports any suspicious sightings of animals.",
                                           "worries about the closeness of large animals to the campsite."], "B", "Vsako uro opazujejo »memorable wildlife tableaus«."),
        ("When she first encounters a rhino, H tells the author", ["to keep at least 60ft away.", "that the animal’s behaviour will reflect her own.",
                                                                  "that rhinos are indifferent to human presence.", "to keep observing the animal so that it will return the gaze."], "B",
         "»Don’t show fear – it will make them fearful too.«"),
        ("H continues doing this work", ["because he enjoys the risk and danger involved.", "for the public recognition that comes with being a ranger.",
                                         "for the privilege of observing endangered species in their natural habitat.", "because he feels compelled to assist in the conservation of the species."], "D",
         "»But I must help save these amazing animals.«"),
    ], ("In the opening paragraph, we find out that the author", "B is protected from wildlife by prickly shrubs.")),
    N("def", "Forget dogs: these rats could be the future of search and rescue",
      "V označenih odstavkih poiščite ustrezne besede za spodnje definicije. Na vsako črto zapišite eno besedo iz besedila.", [
          ("with a pocket on the lower part of the body to carry and protect her young (Paragraph A)", "pouched", "»African giant pouched rat«."),
          ("closely compacted in substance (Paragraph B)", "dense", "»dense rubble and debris«."),
          ("short high sound (Paragraph C)", "beep", ""),
          ("in a way that can be trusted or believed (Paragraph D)", "reliably", "Prislov na -ly kot »in a way that …«."),
          ("talent or skill to do something well (Paragraph E)", "aptitude / ability", ""),
          ("broken or torn pieces of something larger (Paragraph F)", "debris", ""),
          ("intention (Paragraph G)", "purpose", "»used for this purpose«."),
      ], ("garment worn on the upper part of the body for a particular purpose (Paragraph A)", "vest")),
    N("order", "The do-over", "Dele besedila postavite v pravilen vrstni red, tako da vpišete črko odstavka na ustrezno mesto. Del 4 je primer (F).", [
        ("Part 1", "C", "Uvod: vsi sprašujejo o selitvi v Pariz, nihče pa zakaj."),
        ("Part 2", "E", "»Had anyone asked« – avtor pove svoje razloge (jezik, kultura)."),
        ("Part 3", "G", "»to do that« – učenje v razredu, kjer se zatakne pri slovnici."),
        ("Part 5", "B", "Po izstopu iz tečaja (F) prisluškuje Parižanom v kavarnah."),
        ("Part 6", "A", "»The problem, it turned out« – napačna raba naučenih fraz."),
        ("Part 7", "D", "Konec: deset let pozneje in opravičilo mlajšemu sebi."),
    ], ("Part 4", "F")),
]

PISANJE = [
    PIS("A", "Krajši pisni sestavek",
        "Pri pouku ste se pogovarjali o načrtih za prihodnost. Profesor vas je prosil, da za šolsko glasilo That’s Us v rubriki My Future predstavite svoje mnenje. "
        "Izberite eno možnost: 1. dva razloga, zakaj bi se po poklicni maturi zaposlili, ALI 2. dva razloga, zakaj bi nadaljevali šolanje. "
        "Sestavek začnite z: In my opinion, the best thing to do after passing my final exams would be …",
        ["izberite eno od možnosti,", "navedite in utemeljite dva razloga."], "60–70", 10,
        "Jasna izbira (zaposlitev ali nadaljnje šolanje) in dva utemeljena razloga; 60–70 besed.",
        ["## Načrt", ("Izbira", ""), ("Razlog 1", ""), ("Razlog 2", ""), ("Sklep", "")],
        "In my opinion, the best thing to do after passing my final exams would be to get a job. Firstly, I would finally earn my own money "
        "and become independent from my parents, which is important to me. Secondly, I would gain real work experience, so I would find out "
        "whether I really enjoy my profession. If I want to study later, I can still do it part-time.",
        slika="dve risbi: oseba pri delu in oseba pri učenju."),
    PIS("B", "Prosti pisni sestavek",
        "Izberite enega izmed naslovov (1 ali 2). Izbrani naslov in sestavek napišite na ustrezno stran.\n\n"
        "1. Why are people so fascinated with celebrities and influencers?\n2. Technology is a useful servant but a dangerous master (Christian L. Lange)\n\n"
        "Write a composition of about 160–180 words.",
        [], "160–180", 20, "Sestavek z izbranim naslovom: uvod, razvite misli s primeri, sklep; 160–180 besed.",
        ["## Zgradba", ("Naslov", ""), ("Uvod", "Razloži, kaj misel pomeni."), ("Jedro", "Tehnologija kot služabnik (primeri) in kot gospodar (primeri)."), ("Sklep", "")],
        "# Technology is a useful servant but a dangerous master\n\n"
        "These words were written more than a hundred years ago, but they describe our world perfectly. Technology can make our lives easier, "
        "but only if we control it.\n\n"
        "As a servant, technology is extremely useful. Washing machines, cars and computers save us time and hard work. Doctors use modern "
        "machines to discover illnesses early, and thanks to the internet we can learn almost anything, talk to friends abroad or work from home.\n\n"
        "However, technology becomes dangerous when it starts to control us. Many young people cannot put their phones down, even during meals "
        "or at night, so they sleep badly and spend less time with real people. Some people believe everything they read online, and others "
        "lose their jobs because machines do the work faster and more cheaply.\n\n"
        "In my opinion, the solution is not to avoid technology, but to use it wisely. We should decide when to switch off our devices and "
        "teach children how to use them responsibly. Then technology will remain our servant and never become our master."),
]
