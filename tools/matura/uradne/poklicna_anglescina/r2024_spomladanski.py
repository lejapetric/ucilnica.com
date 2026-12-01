# Angleščina, poklicna matura, spomladanski rok 2024 (P241-A221-1-1/2/3), rešitve po navodilih za ocenjevanje P241-A221-1-4.
# Izhodiščnih besedil in posnetkov ne objavljamo; razlage so naše.
LETO, ROK, DATUM = 2024, "spomladanski", "sobota, 1. junij 2024"
_R = "https://www.ric.si/mma/"
RIC = {1: _R + "P241-A221-1-1.pdf/2024100320272226/?m=1727980042", 2: _R + "P241-A221-1-2.pdf/2024100320272273/?m=1727980042",
       3: _R + "P241-A221-1-3.pdf/2024100320272236/?m=1727980042", "ocenjevanje": _R + "P241-A221-1-4.pdf/2024100320272264/?m=1727980042"}

VIRI = {
    "Joe Wicks: ‘Exercise for your mental health and the body will follow’": (
        "Prirejeno po intervjuju Kate Kellaway, The Guardian",
        "Intervju s trenerjem Joejem Wicksom o družini, otroški slikanici, vadbi za otroke, izgorelosti in družbenih omrežjih. Vprašanja 1–8 so v nalogi, odgovori A–K so v uradni poli."),
    "Tips for taking online classes": (
        "Prirejeno po: www.northeastern.edu",
        "Nasveti za uspešno spletno študiranje: rutina, prostor za učenje, tehnologija, sodelovanje s sošolci. V besedilu je devet vrzeli (9–17)."),
    "How we met: ‘I hitchhiked to Kathmandu and spent days searching for her’": (
        "Prirejeno po rubriki How we met, The Guardian",
        "Zgodba para Nancy in Françoisa, ki sta se spoznala v gostišču v Kalkuti, se izgubila izpred oči in se po iskanju spet našla. V besedilu je osem vrzeli (18–25)."),
}

BRANJE = [
    N("match", "Joe Wicks: ‘Exercise for your mental health and the body will follow’",
      "Vprašanja (1–8) iz intervjuja povežite z odgovori (A–K). Dve možnosti sta odveč.", [
          ("And is your new picture book about that?", "E", "Odgovor opiše slikanico o medvedji družini, ki gre na izlet v gozd."),
          ("Were your own kids an inspiration for your new series?", "A", "»Massively« – pred otrokoma vedno telovadi, hči ga posnema."),
          ("When I was a child I couldn’t touch my toes (still can’t). What advice would you have given me?", "C", "»Do your best … Don’t judge yourself.«"),
          ("Have you ever burned out?", "G", "Po snemanju je bil »so emotionally drained«."),
          ("Don’t you ever feel tempted just to stay in bed?", "K", "Ima dneve na kavču, a se nato spet spravi k vadbi."),
          ("You involve able and disabled kids on your show, and are inspiring to all. Was it fun to make?", "B", "Zabavno, a utrujajoče zaradi snemanja vsakega otroka posebej."),
          ("Do you need a rest from social media?", "H", "Telefon pospravi in se počuti lažje."),
          ("The healthy recipes you publish … are always quick. Why the hurry?", "F", "Recepti po 15 minut, da pokaže, da je zdravo življenje preprosto."),
      ], ("Has getting married and having kids changed you?", "I")),
    N("mc", "Tips for taking online classes",
      "Obkrožite črko pred besedo ali besedno zvezo, ki pravilno dopolnjuje ustrezno poved. Pri vsaki vrzeli je možna le ena rešitev. (Odlomki so skrajšani.)", [
          ("… you can’t __9__ indefinitely.", ["reschedule", "put it off", "work on it", "wait for it"], "B", "»put off« = odlašati; tega ne moreš početi v nedogled."),
          ("… you can get the most from your online class __10__ when life feels out of control.", ["despite", "although", "even", "yet"], "C", "»even when« = celo ko."),
          ("… prior commitments that may __11__ with your study schedule.", ["inhibit", "hinder", "influence", "interfere"], "D", "Samo »interfere« se veže s predlogom »with«."),
          ("… a __12__ internet connection.", ["fast", "lagging", "speedy", "broadband"], "B", "Nasvet govori o težavah: počasna (lagging) povezava."),
          ("If you’re __13__ learner, …", ["an audial", "an audio", "a video", "a visual"], "D", "»a visual learner« = vizualni tip učenca; audio je samostalnik."),
          ("__14__ of where you choose to work, …", ["Because", "Anyway", "Regardless", "Despite"], "C", "»Regardless of« = ne glede na."),
          ("Don’t forget to __15__ with fellow classmates.", ["organize", "engage", "include", "fight"], "B", "»engage with« = sodelovati, se povezovati."),
          ("… but this couldn’t be __16__ from the truth.", ["further", "far", "near", "nearer"], "A", "Stalna zveza »couldn’t be further from the truth«."),
          ("… __17__ the advice above can help …", ["offering", "providing", "following", "giving"], "C", "Če upoštevaš nasvete: »following the advice«."),
      ], ("… or you’re already __0__ in a program …", "C enrolled")),
    N("gaps", "How we met: ‘I hitchhiked to Kathmandu and spent days searching for her’",
      "Dele povedi (A–K) razporedite na ustrezna mesta (18–25) v besedilu. Dve možnosti sta odveč.", [
          ("They were told to wait in the breakfast area __18__.", "I", "Čakali so, »while their room was being prepared«."),
          ("“I was really upset, __19__. It wasn’t much to go on.”", "F", "Prijatelj ji je rekel, naj si zapiše njegovo ime in naslov."),
          ("… men were forced to return to the Kolkata guesthouse __20__.", "K", "»when they realised their mission was too dangerous«."),
          ("“I don’t remember why, __21__,” he says.", "E", "»but my friend ran out of money to stay in Kolkata«."),
          ("The couple spent the next few months travelling in Asia __22__ …", "G", "Nato se je Nancy preselila v Singapur."),
          ("“We lived in Paris for more than 40 years __23__,” she says.", "D", "»before moving to our cottage in the south four years ago«."),
          ("“Travelling with another person is a test to see __24__,” he says.", "A", "»whether you are really in harmony with each other«."),
          ("“She’s positive, determined and courageous. __25__ she did when we first met.”", "J", "»and she has the same lovely blond hair« (as she did …)."),
      ], (None, "Primer 0: C (but I was in Vietnam covering the war)"),
      deli={"A": "whether you are really in harmony with each other", "B": "when she said she would help",
            "C": "but I was in Vietnam covering the war", "D": "before moving to our cottage in the south four years ago",
            "E": "but my friend ran out of money to stay in Kolkata", "F": "but my friend told me to get his name and address",
            "G": "before she moved to Singapore where her journalism work was based", "H": "with her moving to our cottage",
            "I": "while their room was being prepared", "J": "and she has the same lovely blond hair",
            "K": "when they realised their mission was too dangerous"}),
]

POSLUSANJE = [
    N("lgf", "Beanie Babies", "Ob poslušanju besedila dopolnite povedi z manjkajočimi besedami. Na posamezni črti manjka ena beseda.", [
        ("The babies were made in quantities that were ___.", "limited / restricted", "»produced in limited numbers«."),
        ("Some people ___ that one day Beanie Babies would become valuable.", "thought / believed / hoped", "»Thinking that one day …«. Expected ali assumed RIC ne sprejme."),
        ("You might get ___ if you possess one of the unique Beanie Babies.", "lucky / rich", "»You could be in luck«."),
        ("Some Beanie Babies are special in some way because of a ___.", "mistake / flaw / misprint", "»a mistake like a misprinted tag«; samo »tag« ni dovolj."),
        ("The most expensive Beanie Babies are the ___ Bears.", "Princess", "Pazi na zapis: »Princes« ima drug pomen."),
        ("The company ___ the Purple Beanie after Princess Diana had died.", "released / created / produced", ""),
        ("It’s surprising how Beanie Babies grabbed the country’s ___ for such a long time.", "attention", "»captured and held national attention«."),
        ("Chloe’s ___ wish was for her Beanie Babies to be passed down to future generations.", "great-grandmother’s", ""),
        ("For Chloe’s family Beanie Babies are now ___.", "precious / priceless", "»a precious family treasure«."),
    ], ("Beanie Babies were marketed for ___.", "collecting"), uvod="Poslušali boste besedilo o plišastih igračah Beanie Babies."),
    N("lsa", "Might digital be the future of women’s and lifestyle magazines?", "Ob poslušanju besedila odgovorite na spodnja vprašanja s kratkimi odgovori.", [
        ("What was unique about it when it first appeared?", "Its size (it could fit in a handbag).", ""),
        ("What is the main advantage of digital advertising?", "More data about the readers / targeted ads.", "Samo »ads« ni dovolj natančno."),
        ("What event is Glamour Magazine organizing?", "The (Glamour) Beauty Festival.", "V Manchestru."),
        ("What attracts a printed magazine buyer?", "The cover (picture).", ""),
        ("What is unusual about Glamour Magazine’s digital covers?", "Celebrities take their own pictures.", "Pošljejo jim telefon. Samo »people take selfies« ni dovolj."),
        ("What is an advantage of print editions?", "They are tangible / can be held.", "Tiskana revija je kot vizitka."),
    ], ("When was Glamour Magazine first published?", "Seventeen years ago."),
      uvod="Poslušali boste pogovor z glavno urednico britanske revije Glamour."),
]

PISANJE = [
    PIS("A", "Krajši pisni sestavek",
        "Pri pouku ste se pogovarjali o spretnostih, ki se zdijo mladim pomembne za prihodnost. Za mednarodni projekt Skills to learn for the future "
        "izpostavite najpomembnejšo. Sestavek začnite z: In my opinion, the most important skill is …\n\n"
        "Spretnosti: 1. Coding, 2. Entrepreneurship, 3. Communication, 4. Leadership.",
        ["se odločite za eno od navedenih spretnosti,", "navedite in utemeljite dva razloga za svojo odločitev."], "50–70", 10,
        "Ena spretnost in dva utemeljena razloga; 50–70 besed.",
        ["## Načrt", ("Izbira", "In my opinion, the most important skill is …"), ("Razlog 1", ""), ("Razlog 2", ""), ("Sklep", "")],
        "In my opinion, the most important skill is communication. Whatever job we do in the future, we will have to work with other people, "
        "so we must be able to explain our ideas clearly and listen to others. Moreover, good communication helps us solve conflicts before "
        "they become serious. Machines can write code, but they cannot replace a good conversation.",
        slika="štiri ilustracije: programiranje, podjetništvo, sporazumevanje in vodenje."),
    PIS("B", "Prosti pisni sestavek",
        "Izberite enega izmed naslovov (1 ali 2). Izbrani naslov in sestavek napišite na ustrezno stran.\n\n"
        "1. What can I do to protect the planet?\n2. The importance of learning languages\n\nWrite a composition of about 150–180 words.",
        [], "150–180", 20, "Sestavek z izbranim naslovom: uvod, razvite misli s primeri, sklep; 150–180 besed.",
        ["## Zgradba", ("Naslov", ""), ("Uvod", ""), ("Jedro", "Dva ali trije razlogi s primeri (delo, potovanja, kultura)."), ("Sklep", "")],
        "# The importance of learning languages\n\n"
        "Slovenia is a small country, so for us learning foreign languages is not a hobby but a necessity.\n\n"
        "First of all, languages open the door to better jobs. Many Slovenian companies export their products, and employers look for people "
        "who can talk to customers in English, German or Italian. In tourism, which is my profession, a waiter who speaks three languages "
        "will always find work.\n\n"
        "Secondly, knowing a language makes travelling much easier and more enjoyable. You can ask for directions, order food and, most "
        "importantly, talk to local people and learn about their way of life.\n\n"
        "Finally, learning languages trains the brain. It improves memory and concentration, and it teaches us to look at the world from "
        "different points of view. When you understand how other people express their thoughts, you also become more tolerant.\n\n"
        "In conclusion, every language we learn is an investment in our future. That is why I plan to start learning Spanish next year."),
]
