# Angleščina, poklicna matura, jesenski rok 2023 (P232-A221-1-1/2), rešitve po navodilih za ocenjevanje P232-A221-1-3.
# Stara oblika izpita: izpitna pola 1 bralno razumevanje (30 točk), izpitna pola 2 pisno sporočanje. Izhodiščnih besedil ne objavljamo.
LETO, ROK, DATUM = 2023, "jesenski", "petek, 25. avgust 2023"
_R = "https://www.ric.si/mma/"
RIC = {1: _R + "P232-A221-1-1.pdf/20240407122655/?m=1712485615", 2: _R + "P232-A221-1-2.pdf/20240407122656/?m=1712485615",
       "ocenjevanje": _R + "P232-A221-1-3.pdf/20240407122657/?m=1712485615"}

VIRI = {
    "A new start after 60: ‘I had a lightbulb moment at 67 – I was going to be a baker’": (
        "Prirejeno po članku Paule Cocozza, The Guardian",
        "Portret Diane Holba, ki je po upokojitvi postala peka in učiteljica peke kruha: seznam želja, petkova hrana za domačine, delavnica, otroštvo, mož Max in družinske tematske večerje."),
    "Canon in D with a side of tomato soup": (
        "Prirejeno po kratki zgodbi Rachel Printy, Every Day Fiction",
        "Kratka zgodba o Paulu in njegovi ženi Elaine, ki ima Alzheimerjevo bolezen: na obletnico poroke gresta na kosilo v stalno okrepčevalnico, kjer pa jim je zmanjkalo paradižnikove juhe."),
    "Is it cruel to have a monkey helper?": (
        "Prirejeno po članku v reviji The Atlantic",
        "Članek o organizaciji Helping Hands, ki kapucinske opice uri za pomočnice gibalno oviranih ljudi, in o etičnih pomislekih strokovnjakov. V besedilu je osem vrzeli (16–23)."),
    "How to communicate well with people from other cultures": (
        "Prirejeno po wikiHow (soavtorica Maureen Taylor)",
        "Nasveti v devetih odstavkih (A–I) za sporazumevanje z ljudmi iz drugih kultur: predznanje, razlike v načinu govora, hierarhija, iskrenost, strpnost, osnovne fraze, sleng, čustva, osebni prostor."),
}

BRANJE = [
    N("sa", "A new start after 60: ‘I had a lightbulb moment at 67 – I was going to be a baker’",
      "Odgovorite na vprašanja s kratkimi odgovori. Odgovore v angleškem jeziku napišite na črte pod vprašanji.", [
          ("How often did Diana cook for other people in Aston?", "On Friday nights. / Once a week.", "Kuhala je »for collection on Friday nights«."),
          ("Why did she decide to become a baker?", "She attended a workshop.", "Delavnica o mikropekarni je bila njen »lightbulb moment«."),
          ("What bread product was she selling first?", "Loaves.", "»she began to sell loaves«."),
          ("What does Diana appreciate the most when making bread?", "The smell.", "Predvsem vonj testa: »It sort of takes you somewhere.«"),
          ("Was Diana’s family financially comfortable during her childhood?", "No.", "»money was tight«."),
          ("Which type of bread was Diana introduced to when she met Max?", "Polish rye (bread).", "Samo »Polish bread« ali »rye bread« je premalo natančno."),
          ("What habit did Diana maintain with her family every week?", "Theme nights. / Cooking food from other countries.", "Petkovi tematski večeri: kitajska, indijska, turška, mehiška hrana."),
          ("What is Diana’s next step business-wise?", "To sell bread in Buckden (her new community).", "Samo »get her bread out into the community« je premalo natančno."),
      ], ("Was Diana’s plan to resign from her job?", "No.")),
    N("mc", "Canon in D with a side of tomato soup", "Obkrožite črko pred pravilnim odgovorom na vprašanja o besedilu. Možen je le en odgovor.", [
        ("What does the pronoun ‘it’ in paragraph 1 refer to?", ["Elaine’s bed.", "Elaine’s clothes.", "The layout of Elaine’s clothes.", "The sweater Elaine had on."], "C",
         "Paul zjutraj oblačila zloži po vrsti, a »it didn’t guarantee …« – to, kako jih zloži, še ne zagotavlja pravilnega oblačenja."),
        ("How can the sentence ‘It was one of the latter.’ in paragraph 2 be paraphrased?", ["That day was good.", "That day was bad.",
                                                                                              "Alzheimer’s disease was challenging.", "Alzheimer’s disease was bad."], "B",
         "»the latter« = zadnje omenjeno, torej »challenging days«."),
        ("Which of the following sentences is true?", ["Elaine knew that it was their wedding anniversary.", "Elaine was aware that it was their fifty-seventh anniversary.",
                                                        "Paul told Elaine it was their anniversary.", "Paul congratulated Elaine for their wedding anniversary."], "C",
         "Paul pove natakarici, Elaine pa začudeno vpraša »It is?«."),
        ("Who offered a slice of key lime pie on the house?", ["Sarah.", "Ms Sue.", "Paul.", "Elaine."], "A",
         "Pito je spekla Ms. Sue, ponudila pa jo je natakarica Sarah."),
        ("What did Paul order instead of the tomato soup?", ["Chicken noodle.", "A sandwich.", "Drinks.", "Nothing."], "D",
         "Elaine se razjoče in odideta, ne da bi kaj naročila."),
        ("What is meant by ‘hiccup-free days’?", ["Days on which you do not have any hiccups.", "Days with as little trouble as possible.",
                                                  "Days with as much trouble as possible.", "Days when there isn’t any tomato soup."], "B",
         "»hiccup« je tu preneseno: majhna težava, zaplet."),
        ("Why did Paul hesitate to say the date?", ["Because he was worried that Elaine had forgotten about their anniversary.",
                                                     "Because he was making a guess about the reason for Elaine’s feelings.",
                                                     "Because he feared that Elaine might have dementia.", "Because he knew that Elaine was upset with herself."], "B",
         "»speculating that … her current emotional state was because …« – le ugiba. Za pozabljivost ve, demenco pa ima že."),
    ], ("What did Paul notice?", "C That his wife put on her sweater the wrong way.")),
    N("gaps", "Is it cruel to have a monkey helper?",
      "Dele stavkov (A–K) razporedite na ustrezna mesta (16–23) v besedilu. Dve možnosti sta odveč.", [
          ("The trainer is teaching the monkey, step by step, to rub a human’s face. __16__ that capuchins learn at Monkey College …", "F",
           "»It is one of many tasks that capuchins learn«."),
          ("… how to care for humans who are paralyzed __17__.", "K", "»or otherwise limited in mobility«."),
          ("Their capuchins learn how to switch lights on and off, __18__, offer a drink …", "G", "Na seznamu opravil: »turn the pages of a book«."),
          ("… scientists in the U.S. and the U.K. have spoken out __19__ as pets.", "J", "»about the harms of owning monkeys as pets«."),
          ("… the risk of injury or disease transfer … to their human owners __20__.", "I", "»is a serious one« – osebek »the risk« potrebuje povedek."),
          ("“… some people do not agree with animals __21__ …”", "C", "»being in service to human beings«."),
          ("… the monkeys’ opposable thumbs and clever brains make them __22__ …", "H", "»tempting candidates as service animals«."),
          ("But humans __23__ at putting their needs first over other animals’.", "D", "»are exceptionally skilled at« – povedek z »at«."),
      ], (None, "Primer 0: A (known for its intelligence and use of tools)"),
      deli={"A": "known for its intelligence and use of tools", "B": "and also able-bodied", "C": "being in service to human beings",
            "D": "are exceptionally skilled", "E": "never really aim", "F": "it is one of many tasks", "G": "turn the pages of a book",
            "H": "tempting candidates as service animals", "I": "is a serious one", "J": "about the harms of owning monkeys",
            "K": "or otherwise limited in mobility"}),
    N("match", "How to communicate well with people from other cultures",
      "Povežite naslove (24–30) z vsebino posameznih odstavkov (A–I) tako, da zapišete črko najprimernejšega odstavka. En odstavek je odveč.", [
          ("Respect the amount of personal space", "I", "Nekateri se približajo bolj ali manj, kot si vajen."),
          ("Avoid non-standard language", "G", "Napačna raba slenga je lahko žaljiva."),
          ("Be respectful and tolerant", "E", "Ne sodi ljudi po njihovih vrednotah in prepričanjih, sprejmi jih."),
          ("Expect different facial expressions", "H", "Američani se pogosto smehljajo, drugod je to znak površnosti."),
          ("Understand hierarchies", "C", "Nenapisana pravila o družbenem položaju (moški, ženske, starejši)."),
          ("Brush up on your foreign language skills", "F", "Nauči se nekaj osnovnih fraz."),
          ("Be upfront about difficulties in communication", "D", "Če se ne razumeta, to odkrito povej."),
      ], ("Learn about the culture beforehand", "A")),
]

PISANJE = [
    PIS("A", "Krajši pisni sestavek",
        "Pri pouku angleščine ste se pogovarjali o prostovoljnem delu po svetu. Najbolj zanimivo se je dijakom zdelo enoletno prostovoljstvo na Irskem, "
        "Volunteer in an Irish Ecovillage in Cloughjordan. Izberite eno možnost: 1. navedite in utemeljite dva razloga, zakaj bi se odločili za enoletno "
        "prostovoljno delo v ekovasi na Irskem, ALI 2. dva razloga, zakaj se zanj ne bi odločili. Naslov: Volunteering in an Irish Ecovillage; sestavek začnite z: I think I …",
        ["izberite eno od možnosti,", "navedite in utemeljite dva razloga."], "60–70", 10,
        "Jasna odločitev (da ali ne) in dva utemeljena razloga; 60–70 besed.",
        ["## Načrt", ("Odločitev", "I think I would / wouldn’t …"), ("Razlog 1", "Razlog in utemeljitev (because …)."),
         ("Razlog 2", "Drugi razlog s povezovalcem (Secondly, Moreover …)."), ("Sklep", "Kratka misel na koncu.")],
        "# Volunteering in an Irish Ecovillage\n\n"
        "I think I would definitely volunteer in the ecovillage for a year. Firstly, I would improve my English, because I would speak it every day "
        "with people from all over the world. Secondly, I am interested in protecting the environment, so I could learn how to grow my own food "
        "and live sustainably. It would be an unforgettable experience.",
        slika="fotografija ekovasi na Irskem."),
    PIS("B", "Prosti pisni sestavek",
        "Izberite enega izmed naslovov (1 ali 2). Izbrani naslov in sestavek napišite na ustrezno stran.\n\n"
        "1. Everyone needs a good laugh now and then\n2. Be yourself, no matter what they say\n\n"
        "Write a composition of about 160–180 words.",
        [], "160–180", 20, "Sestavek z izbranim naslovom: uvod, razvite misli s primeri, sklep; 160–180 besed.",
        ["## Zgradba", ("Naslov", "Izbrani naslov prepiši."), ("Uvod", "Kaj misel pomeni in zakaj je pomembna."),
         ("Jedro", "Dva ali trije odstavki s primeri: zakaj se ljudje prilagajajo in zakaj je bolje biti svoj."), ("Sklep", "Lastno stališče in nasvet.")],
        "# Be yourself, no matter what they say\n\n"
        "Many teenagers want to be liked by everyone, so they try to look, talk and think like their friends. However, I believe it is much "
        "better to be yourself.\n\n"
        "It is not easy to be different. Young people are often afraid that others will laugh at them because of their clothes, their music or "
        "their hobbies. On social media everybody seems perfect, so we start to copy them and forget who we really are.\n\n"
        "But pretending to be someone else is tiring. If you hide your real opinions, you can never be truly happy, and the friends you make "
        "will not really know you. When you are honest about your interests, you meet people who share them. For example, my cousin was "
        "teased for singing in a choir, but today he is a musician and proud of his choice.\n\n"
        "In conclusion, other people’s opinions change quickly, but your personality stays with you all your life. Listen to advice, "
        "but make your own decisions. Being yourself is the first step to a happy life."),
]
