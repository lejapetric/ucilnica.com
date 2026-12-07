# Angleščina, poklicna matura, zimski rok 2025 (februar 2026; P253-A221-1-1/2/3), rešitve po navodilih za ocenjevanje P253-A221-1-4.
# Izhodiščnih besedil in posnetkov ne objavljamo; razlage so naše.
LETO, ROK, DATUM = 2025, "zimski", "četrtek, 5. februar 2026"
_R = "https://www.ric.si/mma/"
RIC = {1: _R + "P253-A221-1-1.pdf/2026040913332604/?m=1775734406", 2: _R + "P253-A221-1-2.pdf/2026040913353209/?m=1775734532",
       3: _R + "P253-A221-1-3.pdf/2026040913353245/?m=1775734532", "ocenjevanje": _R + "P253-A221-1-4.pdf/2026040913332642/?m=1775734406"}

VIRI = {
    "The best UK holiday destinations for families": (
        "Prirejeno po članku v časniku The Independent",
        "Predstavitev petih družinskih počitniških krajev v Združenem kraljestvu (odstavki A–E): A Jurassic Coast, B Lake District, C Cornwall, D York, E Giant’s Causeway."),
    "A lost cause": (
        "Prirejeno po: Lisa Marie Corso, Frankie, januar 2021",
        "Šaljiv osebni zapis avtorice, ki nima občutka za smer in je odvisna od Google Zemljevidov; zgodba o vožnji domov s skoraj praznim telefonom."),
    "When Harry Met Sally is right – men and women can’t ever be friends": (
        "Prirejeno po članku Olivie Petter, The Independent",
        "Mnenjski članek o tem, ali so moški in ženske lahko prijatelji, z izhodiščem v filmu When Harry Met Sally, anketi YouGov in viralnem posnetku s TikToka."),
}

BRANJE = [
    N("match", "The best UK holiday destinations for families",
      "Vprašanja (1–12) povežite z odstavki (A–E) besedila tako, da zapišete črko najprimernejše rešitve. Posamezna rešitev se lahko pojavi večkrat. "
      "Kadar sta možni dve rešitvi, sta lahko navedeni v kateremkoli vrstnem redu.", [
          ("Where can families visit a museum? (1. odgovor)", "A", "Dinosaurland Fossil Museum v Lyme Regisu. Sprejemljiv je tudi vrstni red 1 D, 2 A."),
          ("Where can families visit a museum? (2. odgovor)", "D", "National Railway Museum v Yorku."),
          ("Which place is ideal for those interested in the origin and history of rocks?", "E", "Pri Giant’s Causeway se otroci učijo o »ancient geology«."),
          ("Which destination offers a ghastly shocking experience?", "D", "The York Dungeon prikazuje »gruesome historic periods«."),
          ("Where can you follow hiking trails along the waterfront? (1. odgovor)", "A", "»The South-West coastal path offers blustery clifftop walks«. Sprejemljivo tudi 5 B, 6 A."),
          ("Where can you follow hiking trails along the waterfront? (2. odgovor)", "B", "Sprehodi ob jezeru v Bownessu (»walks along its gravelly shores«)."),
          ("Where can children dig for finds?", "D", "Jorvik DIG: »four excavation pits«."),
          ("Where can you find a playground?", "B", "Brockhole ima »an adventure playground«."),
          ("Where can you get an audio tour?", "E", "National Trust ponuja »guided audio tours«."),
          ("Where can you see ancient city walls?", "D", "»York’s 13th-century walls«."),
          ("Where can you visit a once-neglected attraction?", "C", "Lost Gardens of Heligan so po prvi svetovni vojni zarasli, nato so jih obnovili."),
          ("Where can you be a smuggler for one day?", "C", "»imagining life as a smuggler in villages like Polperro«."),
      ], ("Where can you meet the characters from Beatrix Potter’s books?", "B")),
    N("mc", "A lost cause", "Obkrožite črko pred pravilnim odgovorom na vprašanja o besedilu. Možna je le ena rešitev.", [
        ("What is the author’s main problem?", ["The state of the world.", "Getting the wrong tattoo.", "A poor sense of direction.", "Not knowing what the time is."], "C",
         "Avtorica prizna, da ima »zero sense of direction«; ura in tetovaža sta le šaljivi rešitvi."),
        ("How does she decide which way is left and right?", ["She wears a watch.", "She guesses and hopes for the best.", "She keeps to her familiar area.", "She gets a tattoo on each hand."], "B",
         "»So instead I do neither and hope for the best«."),
        ("How does the author feel when travelling in an unfamiliar area?", ["Lost and uncertain.", "Confident and at ease.", "Hopeful and expectant.", "Troubled and homesick."], "A",
         "»dump me in a new place and I’m in trouble«."),
        ("What is her preferred method of using Google Maps?", ["Printing out a map.", "Asking for directions.", "Memorizing the directions.", "Pretending to listen to a podcast."], "D",
         "»pretending I’m listening to a podcast when I’m really listening intently to my GPS«."),
        ("When she visited a friend, where did she leave her portable phone charger?", ["At home.", "In the car.", "At the airport.", "At the friend’s place in St Arnaud."], "A",
         "Mislila je, da noč na podeželju ni dovolj daleč, da bi ga vzela s sabo; doma ga ima pod posteljo."),
        ("How did she and her boyfriend eventually make it home?", ["They used a car phone charger.", "They went in the direction that felt right.", "They copied directions from Google Maps.", "They stopped at a gas station to buy a map."], "C",
         "Navodila je hitro prepisala s telefona na hrbtno stran računa."),
        ("What did she do after successfully finding her way home?", ["Bought a watch.", "Bragged to her friends.", "Quit using Google Maps.", "Put a phone charger in the car."], "D",
         "»quietly slipped a phone charger into my glovebox«."),
    ], ("Why does the author not wear a watch?", "D")),
    N("gf", "When Harry Met Sally is right – men and women can’t ever be friends",
      "Dopolnite povzetek z manjkajočimi besedami iz besedila. Na posamezni črti je lahko največ ena beseda. (Povzetek je v uradni poli; tu so le stavki z vrzelmi.)", [
          ("Statistically, 84% of Britons believe in platonic friendships …, (20) ___ to a YouGov survey.", "according", "Besedna zveza »according to«."),
          ("Thousands of (21) ___ identified with the scenario …", "users / followers", "V besedilu »comments from users« in »asked her followers«."),
          ("Having tried to adopt an (22) ___ perspective, the author now accepts Harry’s cynical position.", "optimistic", "»side with the more optimistic view of Albright«; člen »an« zahteva samoglasnik."),
          ("… leaning towards a more (23) ___ connection.", "detached / surface", "»in a more detached, arm’s length kind of way«."),
          ("… making it a natural (24) ___ response.", "human", "»It just makes you human.« Humane ima drug pomen (human, sočuten)."),
          ("In a perfect romantic gesture, Harry (25) ___ Sally …", "confronts", "»When he confronts Sally in the film’s climactic scene«; glagol v 3. osebi ednine."),
      ], ("… in Nora Ephron’s romcom (0) ___, When Harry Met Sally.", "classic")),
]

POSLUSANJE = [
    N("ltf", "The history of tea", "Ob poslušanju besedila označite, ali so spodnje trditve resnične (T) ali napačne (F).", [
        ("The farmer plucked a tea leaf and chewed on it to feel better.", "F", "List mu je slučajno priletel v usta (»a leaf drifted into his mouth«)."),
        ("Farmer Shennong invented Chinese agriculture.", "F", "Shennong je »mythical« izumitelj kmetijstva, gre za legendo."),
        ("At first, the Chinese used the tea plant to feed themselves.", "T", "Čaj so najprej jedli kot zelenjavo ali kuhali v kaši."),
        ("The Chinese would add ground tea leaves to cakes.", "F", "Čaj so stisnili v kolačke (»pack it into portable cakes«), ne dodajali v pecivo."),
        ("Chinese artists invented espresso art.", "F", "Risali so v peno čaja, kar je le podobno današnji kavni umetnosti."),
        ("To the Chinese, tea was as important as silk.", "T", "Čaj je bil eno od treh glavnih izvoznih blag, skupaj s porcelanom in svilo."),
        ("A Dutch noblewoman made tea popular with English aristocrats.", "F", "Katarina Braganška je bila portugalska plemkinja; Nizozemci so bili trgovci."),
        ("The Clipper was the first ship to bring tea from China.", "F", "Clipper je nastal iz tekmovanja med trgovskimi družbami; o prvi ladji posnetek ne govori."),
    ], ("Farmer Shennong poisoned himself for scientific purposes.", "F"), uvod="Poslušali boste besedilo o čaju."),
    N("lsa", "A Brief But Spectacular take on ‘glassroots’ recycling", "Ob poslušanju besedila odgovorite na spodnja vprašanja s kratkimi odgovori.", [
        ("What issue does Franziska point out when discussing waste?", "Not knowing where it goes.", "»we have really lost touch with understanding where our waste is going«."),
        ("Which similarity between her hometown and New Orleans does she mention?", "No (curbside) recycling.", "V Carencru ni recikliranja, tudi v New Orleansu ni bilo bolje."),
        ("Which situation inspired her to start the company?", "Not being able to recycle a bottle (of wine).", "»over a bottle of wine one night that we knew would end up in the landfill«. Samo »a bottle of wine« ne zadošča."),
        ("What are Franziska’s qualifications?", "A chemical engineer.", "»my chemical engineering background«; samo engineer ni dovolj."),
        ("How does Glass Half Full make glass reusable?", "By turning it back into sand.", "Steklo zmeljejo v pesek."),
        ("Where did the company initially operate from?", "From a (small) backyard.", "»from that small backyard into now a 40,000-square-foot facility«."),
        ("What is the problem with glass ending up in landfills?", "It doesn’t decompose.", "»it’s never going to decompose«."),
    ], ("What is Franziska Trautmann’s position in the company?", "Founder and CEO."), uvod="Poslušali boste besedilo o recikliranju stekla."),
]

PISANJE = [
    PIS("A", "Krajši pisni sestavek",
        "Na podlagi ankete dijaške skupnosti ste na šoli zaznali povečano število težav, s katerimi se soočajo dijaki. Na šolskem spletnem portalu lahko "
        "s svojim prispevkom pomagate vrstnikom. Sestavek začnite z: When faced with …, students can …\n\n"
        "Težave: 1. cyber addiction, 2. bullying, 3. eating disorders, 4. depression.",
        ["se odločite za eno izmed navedenih težav,", "podajte in utemeljite dva predloga za rešitev te težave."], "50–70", 10,
        "Ena težava, dva predloga z utemeljitvijo; začetek »When faced with …, students can …«; 50–70 besed.",
        ["## Načrt", ("Izberi eno težavo", "Npr. cyber addiction."), ("Predlog 1 + zakaj", "because, so, which helps"),
         ("Predlog 2 + zakaj", ""), ("Spodbuden konec", "Nagovori vrstnike: Remember that …")],
        "When faced with cyber addiction, students can first set a daily screen-time limit on their phones. This helps them notice how many hours "
        "they really spend online. Secondly, they can join a sports club or another after-school activity, because spending time with friends in "
        "real life makes the internet less tempting. Remember that small changes every day can make a big difference.",
        slika="fotografija mladostnikov, ki gledajo v telefone."),
    PIS("B", "Pismo – poizvedba",
        "Odločili ste se za počitniško delo na križarski ladji. Na spletu ste opazili oglas Job Opportunity: Cruise Ship Staff Member (med prostimi "
        "delovnimi mesti so npr. receptor/-ka, natakar/-ica, animator/-ka za otroke, frizer/-ka, inštruktor/-ica fitnesa, fotograf/-inja), ki vas zelo "
        "zanima, zato želite več informacij. Pišete na naslov Head of Personnel, Dream Crew, Tampa Bay, PO Box 345. Namesto svojega pravega navedite "
        "namišljeno ime in naslov: Ana/Jan Vesel, Slovenska 31, 6000 Koper, Slovenija.\n\n"
        "In your letter of inquiry, of about 150–180 words, not necessarily in this order,",
        ["introduce yourself and give reasons for writing,", "describe your qualifications, skills and experience, relevant to the position you are interested in,",
         "ask for two pieces of information related to the job."], "150–180", 20,
        "Formalno pismo s poizvedbo: predstavitev in namen, izbrano delovno mesto, izobrazba, znanja in izkušnje, dve vprašanji o delu, vljuden zaključek; 150–180 besed.",
        ["## Zgradba", ("Glava", "Naslov pošiljatelja zgoraj desno, prejemnik levo, datum."), ("Dear Sir or Madam,", ""),
         ("1. odstavek: kdo si in zakaj pišeš", "I saw your advertisement … and I am interested in the position of …"),
         ("2. odstavek: izobrazba in izkušnje", "Poveži jih z izbranim delom."), ("3. odstavek: dve vprašanji", "Could you please tell me …? I would also like to know …"),
         ("Zaključek", "I look forward to hearing from you. Yours faithfully, Jan Vesel")],
        "Dear Sir or Madam,\n@@\nI am a nineteen-year-old student from Slovenia and I am writing in response to your advertisement for cruise ship staff, "
        "which I saw online. I would like to apply for a summer job as a front desk receptionist.\n\n"
        "I have just finished a secondary school for tourism, where I learnt how to welcome guests, deal with complaints and make reservations. "
        "Last summer I worked for two months at the reception of a hotel in Portorož, so I have practical experience with international guests. "
        "I speak English and Italian fluently and I am good at working with computers. People say I am friendly, reliable and calm under pressure.\n\n"
        "Before I apply, I would be grateful if you could give me some more information. Firstly, could you tell me how long the contract would last? "
        "Secondly, I would like to know whether accommodation and meals on board are provided for the staff.\n\n"
        "Thank you for your time. I look forward to hearing from you soon.\n@@\nYours faithfully,\nJan Vesel",
        slika="spletni oglas za delo na luksuzni križarski ladji s seznamom prostih delovnih mest in naslovom za prijavo."),
]
