# Angleščina, poklicna matura, jesenski rok 2024 (P242-A221-1-1/2/3), rešitve po navodilih za ocenjevanje P242-A221-1-4.
# Izhodiščnih besedil in posnetkov ne objavljamo; razlage so naše.
LETO, ROK, DATUM = 2024, "jesenski", "torek, 27. avgust 2024"
_R = "https://www.ric.si/mma/"
RIC = {1: _R + "P242-A221-1-1.pdf/2025040611105155/?m=1743930651", 2: _R + "P242-A221-1-2.pdf/2025040611105089/?m=1743930650",
       3: _R + "P242-A221-1-3.pdf/2025040611105164/?m=1743930651", "ocenjevanje": _R + "P242-A221-1-4.pdf/2025040611105120/?m=1743930651"}

VIRI = {
    "Why is reading important?": (
        "Prirejeno po: Glenn Davis, www.learn-to-read-prince-george.com",
        "Besedilo v osmih oštevilčenih odstavkih (0–7) o tem, zakaj je branje pomembno: zaposlitev, vsakdanje življenje, razvoj uma, učenje, ustvarjalnost, črkovanje, svoboda, identiteta."),
    "Woman sues Choppies": (
        "Prirejeno po: www.chronicle.co.zw",
        "Časopisna novica o kupki, ki je v supermarketu Choppies v Bulawayu (Zimbabve) zdrsnila na mastnih tleh in trgovino tožila za odškodnino. V besedilu je devet vrzeli (8–16)."),
    "Rosa Parks": (
        "Prirejeno po: www.biography.com/activist/rosa-parks",
        "Življenjepis Rose Parks: otroštvo in šolanje v segregirani Alabami, aretacija leta 1955, ker ni odstopila sedeža na avtobusu, bojkot avtobusov v Montgomeryju in posledice."),
}

BRANJE = [
    N("match", "Why is reading important?", "Povežite naslove (A–J) z vsebino posameznih odstavkov (1–7). Dve možnosti sta odveč.", [
        ("Odstavek 1", "D", "Nepismeni ljudje ne razumejo navodil na zdravilih ali prometnih znakov: težave v vsakdanjem življenju."),
        ("Odstavek 2", "H", "»The mind is a muscle. It needs exercise.« Branje razvija um in poslušanje."),
        ("Odstavek 3", "C", "Z branjem odkrivamo novo in se lahko sami izobražujemo."),
        ("Odstavek 4", "I", "Vprašanja otrokom med branjem spodbujajo mišljenje in domišljijo."),
        ("Odstavek 5", "F", "Branje izboljša črkovanje in besedni zaklad."),
        ("Odstavek 6", "A", "Nepismene ljudi je laže nadzorovati, zato nekatere vlade ne marajo svobodne komunikacije."),
        ("Odstavek 7", "B", "Besede so »the building blocks of life« in oblikujejo, kdo smo."),
    ], ("Odstavek 0", "G"),
      deli={"A": "The key to empowerment and threat to oppression", "B": "The power of words in shaping our identity and world",
            "C": "The gateway to discovering the world and empowering the self", "D": "Illiteracy threatening functionality in today’s society",
            "E": "The fuel for adults’ imagination", "F": "The pathway to improved language proficiency",
            "G": "The key to unlocking better job opportunities and performance",
            "H": "The mind’s gymnastics – essential for mental development and communication", "I": "Nurturing young minds to think and imagine",
            "J": "The importance of reading and researching in the battle of ideas"}),
    N("gaps", "Woman sues Choppies", "Dele povedi (A–L) razporedite na ustrezna mesta (8–16) v besedilu. Dve možnosti sta odveč.", [
        ("She suffered serious injuries __8__ and had to seek medical attention.", "J", "Poškodbe »on her wrist and shoulder«."),
        ("In papers presented __9__, Ms Nhira said …", "A", "Listine je predložila sodišču: »before the court«."),
        ("“… plaintiff slipped on the oily and slippery floor in the shop __10__ in …”", "H", "Trgovina je last tožene stranke: »of the defendant«."),
        ("__11__, it was established that Ms Nhira suffered serious injuries …", "L", "»Upon further medical examination« – ob nadaljnjem pregledu."),
        ("… the problem would last __12__.", "C", "»for an unforeseeable future« – za nedoločen čas."),
        ("Ms Nhira accuses Choppies Supermarket __13__ …", "G", "»accuse someone of negligence« (malomarnost)."),
        ("… employed for 11 years as a tailor __14__ by Pension Knitwear …", "I", "Redno zaposlena: »on a permanent basis«."),
        ("… pay her $3.5 million for damages __15__, loss of employment and medical expenses …", "D", "»for pain and suffering«."),
        ("She said __16__, Choppies Supermarket has refused … to pay the damages.", "B", "»despite the demand« – kljub zahtevi."),
    ], (None, "Primer 0: F (in damages)"),
      deli={"A": "before the court", "B": "despite the demand", "C": "for an unforeseeable future", "D": "for pain and suffering",
            "E": "for the defendant", "F": "in damages", "G": "of negligence", "H": "of the defendant", "I": "on a permanent basis",
            "J": "on her wrist and shoulder", "K": "on the floor", "L": "upon further medical examination"}),
    N("sa", "Rosa Parks", "S kratkimi odgovori odgovorite na vprašanja in obkrožite črko pred pravilnim odgovorom (vprašanje 19).", [
        ("What did Rosa’s school fail to provide in the classrooms?", "School supplies (desks).", "Šola je bila brez »adequate school supplies such as desks«."),
        ("Why did Rosa drop out?", "To take care of her sick mother and grandmother.", ""),
        ("What does the expression ‘giving in’ in the third paragraph mean?\nA fighting  B resisting  C claiming  D backing down", "D",
         "»give in« = popustiti, vdati se; Rosa ni bila telesno utrujena, ampak naveličana popuščanja."),
        ("What other function were the bus drivers authorized to carry out?", "(The function of) a police officer.", "Imeli so »powers of a police officer«. Samo »provisions« ni dovolj."),
        ("What separated the white and Black passengers on the buses?", "A line / a sign.", ""),
        ("When riding a bus, how many times did the African-American passengers have to board it?", "Twice.", "Spredaj so plačali, izstopili in ponovno vstopili zadaj."),
        ("Why did the driver stop the bus?", "To move the sign (to make room for white passengers).", "Samo »the bus was full« ni dovolj natančno: ustavil je, da premakne znak."),
        ("What did the protesters want to achieve with the Montgomery Bus Boycott?", "The end of segregation / equality.", "Samo »segregation« pove nasprotno."),
        ("Name one of the consequences Rosa experienced after the boycott.", "She lost her job.", "Lahko tudi: njen mož je izgubil službo; postala je simbol gibanja."),
    ], ("What happened when Rosa was two years old?", "Her parents separated.")),
]

POSLUSANJE = [
    N("lsa", "Gap year volunteering – who gains more?", "Ob poslušanju besedila odgovorite na spodnja vprašanja s kratkimi odgovori.", [
        ("Who gains the most from volunteering?", "The volunteers (Westerners).", "Projekt postane »more about the Westerner developing skills«. »Participants« ni dovolj natančno."),
        ("What is the most important reason for volunteering abroad?", "Professional development.", "Po raziskavi univerze George Washington."),
        ("Why can’t volunteers use their skills effectively?", "Not enough time.", "Ostanejo le dva do tri tedne."),
        ("What is the problem with volunteers working in schools?", "They aren’t qualified (to teach).", ""),
        ("What should projects aim for?", "Making the communities independent / long-term change.", "»with the aim of making the charity or community independent«."),
        ("Who does Charlotte-Lily’s school try to help?", "A primary school.", ""),
        ("What are they planning to do with the money raised?", "Build a dining hall.", ""),
        ("Who should benefit the most from such projects?", "The recipients.", "»ethical and transformational to the recipients«; samo »children« ni dovolj."),
    ], ("What kind of work do most volunteers do?", "Manual tasks."),
      uvod="Poslušali boste govor Charlotte-Lily Baker Maher o pomenu prostovoljstva v Namibiji."),
    N("lmc", "Success at school vs success in life", "Ob poslušanju besedila obkrožite črko pred pravilnim odgovorom na vprašanje. Možna je le ena rešitev.", [
        ("Which challenge may exceptional students face?", ["Meeting their teachers’ expectations.", "Relocating to another city or town.", "Achieving success in their adult life."], "C",
         "Nekdanji odličnjaki lahko »flunked at life«; selitev je le primer."),
        ("How far back do the influences on current curricula extend?", ["Only to fairly recent times.", "To the 19th century.", "As far back as the Middle Ages."], "C",
         "Omenjeni so srednjeveški samostani."),
        ("What do schools teach us to focus on instead of being creative?", ["Knowing the most important things.", "Delivering what’s expected.", "Changing expectations."], "B",
         "»They teach us to deliver on, rather than change, expectations.«"),
        ("What bad habits can schools teach us?", ["To raise our hands.", "To question authority.", "To trust people in authority."], "C",
         "»They teach us to respect people in authority«; dvigovanje roke je le podoba."),
        ("What skills do schools often neglect to teach?", ["Problem-solving and time management.", "Following rules and delivering what’s expected.", "Selecting a suitable career and building social networks."], "C",
         "Delo in ljubezen: izbira prave službe in zadovoljivi odnosi."),
        ("What is the key to a good life?", ["Ignoring rules and engaging in rebellious behaviour.", "Balancing being good at school with a healthy dose of rebellion.", "Nurturing creativity and challenging yourself."], "B",
         "Navzven ubogljiv, navznoter »intelligently rebellious«."),
        ("What is the main idea of the passage?", ["Schools can teach us bad habits that can hinder our success in life.", "Schools should teach practical skills not academic subjects.", "Achieving academic success is essential for a fulfilling life."], "A",
         "Besedilo razloži, zakaj šolski uspeh ne zagotavlja uspeha v življenju."),
    ], ("Why do we want to do well at school?", "C To have a rewarding career and a good life."),
      uvod="Poslušali boste besedilo o uspehu v šoli in življenju."),
]

PISANJE = [
    PIS("A", "Krajši pisni sestavek",
        "Svetovna zdravstvena organizacija je izdala brošuro Doing what matters in times of stress. Razrednik vas je prosil, da izberete najpomembnejšo "
        "aktivnost, s katero si pomagate pri sproščanju, in jo predstavite. Sestavek začnite z: When I am stressed, I like …\n\n"
        "Aktivnosti: 1. socialising with friends, 2. getting active, 3. doing art, 4. spending time in nature.",
        ["se odločite za eno aktivnost,", "navedite in utemeljite dva razloga za svojo odločitev."], "50–70", 10,
        "Ena aktivnost in dva utemeljena razloga; 50–70 besed.",
        ["## Načrt", ("Aktivnost", "When I am stressed, I like …"), ("Razlog 1", ""), ("Razlog 2", ""), ("Sklep", "")],
        "When I am stressed, I like spending time in nature. Walking in the forest near my house helps me calm down, because it is quiet and "
        "nobody expects anything from me. Moreover, fresh air and movement make me sleep better, so the next day I can study more easily. "
        "That is why I recommend a short walk outside to everyone who feels under pressure.",
        slika="štiri risbe: druženje s prijatelji, gibanje, likovno ustvarjanje in čas v naravi."),
    PIS("B", "Pismo – prošnja za službo",
        "Po zaključku srednješolskega izobraževanja imate možnost dela v tujini. Zanimiv se vam zdi oglas restavracije Happy Burger (Team Member: "
        "sprejemanje gostov, sprejemanje naročil, delo na blagajni, strežba, čiščenje). Napišite pismo – prošnjo za službo. Namesto svojega pravega "
        "navedite namišljeno ime in naslov: Tina/Miha Hribar, Vesela ulica 12, 1215 Medvode, Slovenija.\n\n"
        "In your letter of application, not necessarily in this order,",
        ["introduce yourself (name, age, nationality) and state your reasons for writing,", "describe your knowledge of foreign languages and your communication skills,",
         "describe your previous work experience (when, where, what),", "explain in detail two reasons that make you the best candidate for the job,",
         "ask about accommodation and the duration of the position."], "150–180", 20,
        "Formalno pismo – prošnja: predstavitev in namen, jeziki in komunikacijske spretnosti, izkušnje (kdaj, kje, kaj), dva razloga, vprašanji o nastanitvi in trajanju, vljuden zaključek; 150–180 besed.",
        ["## Zgradba", ("Glava", "Tvoj naslov, datum, naslov delodajalca."), ("Dear Sir or Madam,", ""),
         ("1. odstavek", "Kdo si (ime, starost, državljanstvo) in na kateri oglas se prijavljaš."),
         ("2. odstavek", "Jeziki, komunikacija, izkušnje (kdaj, kje, kaj)."), ("3. odstavek", "Dva razloga, zakaj si najboljši kandidat."),
         ("4. odstavek", "Vprašanji: nastanitev, trajanje."), ("Zaključek", "I look forward to hearing from you. Yours faithfully, Miha Hribar")],
        "Dear Sir or Madam,\n@@\nMy name is Miha Hribar. I am a nineteen-year-old Slovenian and I am writing to apply for the position of Team Member, "
        "which was advertised online.\n\n"
        "I speak English and German fluently and I can communicate in Italian. I enjoy talking to people and I am patient and polite, even when "
        "customers are in a hurry. Last summer I worked for two months in a pizzeria in Piran, where I took orders, served guests and operated "
        "the cash register.\n\n"
        "I believe I am the best candidate for two reasons. Firstly, I am used to a fast-paced environment and I stay calm when it is busy. "
        "Secondly, I am a real team player: at the pizzeria I often helped my colleagues in the kitchen and with cleaning.\n\n"
        "Could you please tell me whether accommodation is provided for employees? I would also like to know how long the position would last.\n\n"
        "I look forward to hearing from you.\n@@\nYours faithfully,\nMiha Hribar",
        slika="oglas Happy Burger za delovno mesto Team Member z opisom nalog in naslovom za prijavo."),
]
