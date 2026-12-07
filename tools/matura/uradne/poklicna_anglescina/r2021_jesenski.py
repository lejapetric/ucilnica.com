# Angleščina, poklicna matura, jesenski rok 2021 (P212-A221-1-1/2), rešitve po navodilih za ocenjevanje P212-A221-1-3.
# Stara oblika izpita: izpitna pola 1 bralno razumevanje (30 točk), izpitna pola 2 pisno sporočanje. Izhodiščnih besedil ne objavljamo.
LETO, ROK, DATUM = 2021, "jesenski", "petek, 27. avgust 2021"
_R = "https://www.ric.si/mma/"
RIC = {1: _R + "P212-A221-1-1.pdf/2022040609310387/?m=1649230263", 2: _R + "P212-A221-1-2.pdf/2022040609310378/?m=1649230263",
       "ocenjevanje": _R + "P212-A221-1-3.pdf/2022040609310303/?m=1649230263"}

VIRI = {
    "A brief history of Black Friday": (
        "Prirejeno po Mental Floss",
        "Članek o izvoru črnega petka v ZDA: parade ob zahvalnem dnevu, izvor imena v Filadelfiji, je to res najbolj prometen dan, nesreče v trgovinah in nasveti za trgovce. V besedilu je osem vrzeli (1–8)."),
    "7 athletes who had their Olympic medals revoked": (
        "Prirejeno po Mental Floss",
        "Opisi športnikov (A–F), ki so jim olimpijske medalje odvzeli, jih niso podelili ali so jih pozneje vrnili: Jim Thorpe, Ara Abrahamian, Dong Fangxiao, Ibragim Samadov, Kilius in Bäumler ter Ingemar Johansson."),
    "Icon cleaner: The man who brushes down famous monuments": (
        "Prirejeno po članku v The Independent",
        "Članek v odstavkih A–G o Thorstenu Möwesu, ki čisti znane spomenike (London Eye, Mount Rushmore, Space Needle): vreme, plezalne vrvi, olje in maščoba, odziv mimoidočih."),
    "John Ronald Reuel Tolkien": (
        "Prirejeno po Mental Floss",
        "Manj znana dejstva o Tolkienu: profesor v Oxfordu, odnos do oboževalcev, ljubezen z Edith Bratt, prijateljstvo s C. S. Lewisom, prva svetovna vojna, izmišljeni jeziki in odnos do nacistov."),
}

BRANJE = [
    N("gaps", "A brief history of Black Friday", "Dele povedi (A–K) razporedite na ustrezna mesta (1–8) v besedilu. Dve možnosti sta odveč.", [
        ("Thus, __1__, it became a huge deal.", "D", "»when the floodgates opened that Friday« – trgovci so do tedaj čakali."),
        ("__2__, but they were a huge pain for police officers, cab drivers …", "J", "»all of the people were great for retailers« – nasprotje z »but«."),
        ("Black Friday is generally one of the top days of the year for stores, __3__ – when procrastinators finally get shopping …", "B",
         "»but it’s the days immediately before Christmas« – ko zamudniki nakupujejo."),
        ("In 2003 and 2005 Black Friday did climb to the __4__, but it still gets stiff competition …", "H", "»top of the pile for sales revenue days«."),
        ("… seasonal employee Jdimytai Damour was killed __5__ from the approximately 2000 people waiting outside knocked him down …", "E",
         "»after a crowd of hundreds of people from the … 2000 people waiting outside«."),
        ("It was $798, marked down from $1000. __6__ by a police officer and security guard.", "K", "»the fight was broken up by a police officer«."),
        ("… the Occupational Safety and Health Administration (OSHA) __7__ expecting large crowds.", "C", "»created a special checklist for retailers expecting large crowds«."),
        ("And, above all else, __8__, stay out of the way.", "G", "»if charging shoppers come running« – umakni se."),
    ], (None, "Primer 0: A (store-sponsored Thanksgiving parades were common)"),
      deli={"A": "store-sponsored Thanksgiving parades were common", "B": "but it’s the days immediately before Christmas",
            "C": "created a special checklist for retailers", "D": "when the floodgates opened that Friday", "E": "after a crowd of hundreds of people",
            "F": "it’s hard to say when the day after Thanksgiving", "G": "if charging shoppers come running", "H": "top of the pile for sales revenue days",
            "I": "no stores would advertise holiday sales", "J": "all of the people were great for retailers", "K": "the fight was broken up"}),
    N("match", "7 athletes who had their Olympic medals revoked",
      "Vprašanja (9–15) povežite z opisi športnikov v odstavkih (A–F). Isti opis se lahko povezuje z več vprašanji.", [
          ("Which athlete appealed the referees’ decision?", "B", "Abrahamian in trener sta izid izpodbijala."),
          ("Which athlete believed the referees to be too concerned with formalities?", "D", "Samadov je bil tretji »on a technicality« – zaradi desetinke funta telesne teže."),
          ("Which athlete made other athletes lose their Olympic title as well?", "C", "Zaradi Dong Fangxiao je bila diskvalificirana vsa kitajska ekipa."),
          ("Which athlete received support from the national organisation?", "A", "Medalji so vrnili »due to numerous pleas from the United States Olympic Committee«."),
          ("Which athlete lost the medal ten years after the event?", "C", "Tekmovala je leta 2000, medaljo so ji vzeli leta 2010."),
          ("Which athletes lost their medals because they were partly professional? (1. odgovor)", "A", "Thorpe je igral polprofesionalni baseball."),
          ("Which athletes lost their medals because they were partly professional? (2. odgovor)", "E",
           "Kilius in Bäumler sta podpisala pogodbo s Holiday on Ice. Sprejemljiv je tudi vrstni red 14 E, 15 A."),
      ], ("Which athlete was considered not active enough?", "F")),
    N("def", "Icon cleaner: The man who brushes down famous monuments",
      "V označenih odstavkih poiščite ustrezne besede za spodnje definicije. Na vsako črto zapišite eno besedo.", [
          ("all the particular things that influence someone’s living or working environment (Paragraph B)", "conditions", "»The weather conditions«."),
          ("the method or possibility of getting near to a place or person (Paragraph C)", "access", "»rope access«."),
          ("a place where something is happening (Paragraph C)", "site", "»our cleaning site«."),
          ("firmly fixed or not likely to move or change (Paragraph D)", "stable", "»whether the material … is stable«."),
          ("strong, thick strings made of long twisted threads (Paragraph E)", "ropes", "»using ropes for the cleaning«."),
          ("a flat raised area or structure (Paragraph F)", "platform", "»the visiting platform«."),
          ("something that is very important and must be dealt with before other things (Paragraph G)", "priority", "»The main priority in my work«."),
      ], ("rubbing something hard in order to clean it (Paragraph A)", "scrubbing")),
    N("mc", "John Ronald Reuel Tolkien", "Obkrožite črko pred izjavo, ki pravilno dopolnjuje nedokončano poved o besedilu. Možna je le ena rešitev.", [
        ("His behaviour at university was", ["acceptable.", "boring.", "dramatic.", "antisocial."], "C",
         "Na zabave je prišel kot polarni medved, predavalnico je spremenil v »mead hall«."),
        ("Tolkien", ["was doubtful towards his fans.", "completely understood his fans.", "approved of his fans.", "disappointed his fans."], "A",
         "»utterly skeptical of most LOTR fans«."),
        ("When he was young he was forbidden to see his love E. Bratt, because she was", ["3 years older than him.", "engaged to another man.", "his guardian.",
                                                                                            "of a different religious background."], "D",
         "Skrbnik, katoliški duhovnik, ni maral, da hodi s protestantko."),
        ("Tolkien’s relationship to C. S. Lewis was", ["harmonious.", "enduring.", "close.", "complicated."], "D", "»a much more troubled relationship«."),
        ("During WWI he was sent home, because", ["most of his friends had died.", "he had high temperature.", "he had been wounded.",
                                                   "he needed to write about the blood-filled trenches."], "B", "»he contracted a chronic fever from the lice«."),
        ("The languages like Quenya and Sindarin were", ["fictional.", "extinct.", "reconstructed.", "Gothic."], "A", "Vilinska jezika je izumil sam."),
        ("In one of his letters to his German publisher he was sorry he wasn’t", ["German.", "Aryan.", "Jewish.", "a Nazi."], "C",
         "»his regret that he had no Jewish ancestors«."),
        ("The purpose of this text is to describe Tolkien’s", ["books.", "life and work.", "academic career.", "personal life."], "B",
         "Besedilo zajame delo (profesor, jeziki, knjige) in zasebno življenje."),
    ], ("Tolkien worked at Oxford University", "C as an instructor.")),
]

PISANJE = [
    PIS("A", "Krajši pisni sestavek",
        "Sodelujete v skupini prostovoljcev, ki organizira mednarodne delavnice. Mentor vas je prosil, da izberete eno delavnico in razložite, zakaj ste primeren kandidat "
        "za njeno vodenje (Workshop 1: First aid, Workshop 2: Health and safety at work, Workshop 3: Fire safety). "
        "Sestavek začnite z: I think I am the best candidate to conduct the … workshop, because …",
        ["izberite eno od navedenih delavnic,", "navedite in utemeljite dva razloga, zakaj ste primerni za vodenje delavnice."], "60–70", 10,
        "Ena izbrana delavnica in dva utemeljena razloga, zakaj ste primerni; 60–70 besed.",
        ["## Načrt", ("Izbira", "I think I am the best candidate to conduct the … workshop, because …"), ("Razlog 1", "Znanje ali izkušnje (tečaj, šola)."),
         ("Razlog 2", "Osebnostna lastnost (mirnost, komunikacija)."), ("Sklep", "Kratka misel na koncu.")],
        "I think I am the best candidate to conduct the first aid workshop, because I have already completed a first aid course with the "
        "Red Cross and I practise CPR every year. Moreover, I am a calm person and I can explain things clearly, so the participants would "
        "not be afraid to ask questions. I believe that everyone should know how to save a life.",
        slika="tri sličice: prva pomoč, varnost pri delu, požarna varnost."),
    PIS("B", "Prosti pisni sestavek",
        "Izberite enega izmed naslovov (1 ali 2). Izbrani naslov in sestavek napišite na ustrezno stran.\n\n"
        "1. Technology has made our lives faster. But has it made them better, too?\n2. Being multilingual is a benefit and an opportunity\n\n"
        "Write a composition of about 160–180 words.",
        [], "160–180", 20, "Sestavek z izbranim naslovom: uvod, razvite misli s primeri, sklep; 160–180 besed.",
        ["## Zgradba", ("Naslov", "Izbrani naslov prepiši."), ("Uvod", "Koliko jezikov govorijo Slovenci in zakaj."),
         ("Jedro", "Prednosti (delo, potovanja, kultura, razmišljanje) s primeri."), ("Sklep", "Lastno stališče.")],
        "# Being multilingual is a benefit and an opportunity\n\n"
        "Slovenia is a small country, and very few people in the world speak Slovene. That is why most of us learn at least two foreign "
        "languages at school, and I believe this is one of our greatest advantages.\n\n"
        "First of all, languages open the door to better jobs. Many Slovenian companies work with partners abroad, so employers are "
        "looking for people who can speak English, German or Italian. My cousin got a job in tourism mainly because she speaks four languages.\n\n"
        "Secondly, travelling is much more enjoyable when you can talk to local people. You can order food, ask for directions and, "
        "most importantly, make new friends and learn about their culture.\n\n"
        "Finally, scientists say that learning languages keeps our brain active and helps us think more flexibly. It even makes it "
        "easier to learn the next language.\n\n"
        "In conclusion, every language we learn gives us a new way of seeing the world. Being multilingual is not only useful, it is "
        "a chance to become a more open-minded person."),
]
