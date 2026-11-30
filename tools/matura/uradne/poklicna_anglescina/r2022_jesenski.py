# Angleščina, poklicna matura, jesenski rok 2022 (P222-A221-1-1/2), rešitve po navodilih za ocenjevanje P222-A221-1-3.
# Stara oblika izpita: izpitna pola 1 bralno razumevanje (30 točk), izpitna pola 2 pisno sporočanje. Izhodiščnih besedil ne objavljamo.
LETO, ROK, DATUM = 2022, "jesenski", "petek, 26. avgust 2022"
_R = "https://www.ric.si/mma/"
RIC = {1: _R + "P222-A221-1-1.pdf/2023040412410724/?m=1680604867", 2: _R + "P222-A221-1-2.pdf/2023040413555801/?m=1680609358",
       "ocenjevanje": _R + "P222-A221-1-3.pdf/2023040412410714/?m=1680604867"}

VIRI = {
    "How to clean your room fast": (
        "Prirejeno po wikiHow",
        "Nasveti za hitro pospravljanje sobe: postelja, smeti, umazana posoda, oblačila, nered na površinah in stvari, ki sodijo drugam. V besedilu je osem vrzeli (1–8)."),
    "The Iditarod: A history and overview of “The Last Great Race”": (
        "Prirejeno po ThoughtCo",
        "Članek o zgodovini in poteku aljaške dirke pasjih vpreg Iditarod: prevoz zdravil leta 1925, prva dirka ob stoletnici Aljaske, start, trasi, počitki, nagrade in psi."),
    "Meet the adventurer: Mario Rigby": (
        "Prirejeno po intervjuju v National Geographic Traveller (UK)",
        "Intervju s pustolovcem, ki je v dveh letih peš prehodil Afriko. Odgovori A–I: koga želi navdihniti, hrana, Mozambik, Malavijsko jezero, Etiopija, osamljenost, naslednja pustolovščina."),
    "Reconnecting with an ex’s family member isn’t always a taboo": (
        "Prirejeno po osebnem zapisu v The Guardian",
        "Avtorica razmišlja o stikih z družino bivšega partnerja: sporočilo mame bivšega fanta in dolgoletno prijateljstvo med njeno mamo in bivšim fantom Marcom iz Italije."),
}

BRANJE = [
    N("gaps", "How to clean your room fast", "Dele stavkov (A–K) razporedite na ustrezna mesta (1–8) v besedilu. Dve možnosti sta odveč.", [
        ("You may also want to flip the mattress __1__.", "I", "Obračanje vzmetnice: »as it helps prevent irregular wear«."),
        ("The light will give you some extra energy and __2__.", "J", "»let you see what you are doing« – svetloba."),
        ("Move all items that are in the wrong places __3__.", "B", "»to the center of the room«, kjer jih razvrstiš v kupčke."),
        ("Eating in your room is another way to make a relatively clean room __4__.", "F", "»look really dirty really fast«."),
        ("… hang or fold the clean ones, and __5__.", "K", "»place them in the closet«; naslednja poved omeni predalnik."),
        ("You should also __6__. Organize desk drawers, the top of your dresser …", "H", "»clear off or organize surfaces«."),
        ("Put all the items … in a laundry basket or box and then __7__ in their usual spot!", "D", "»go around the house, putting the items in their usual spot«."),
        ("Usually __8__ are the things that make a room look messiest.", "C", "»laundry, an unmade bed, and garbage« – množinski osebek k »are«."),
    ], (None, "Primer 0: A (time flies when you are having fun)"),
      deli={"A": "time flies when you are having fun", "B": "to the center of the room", "C": "laundry, an unmade bed, and garbage",
            "D": "go around the house, putting the items", "E": "washing them regularly", "F": "look really dirty really fast",
            "G": "can avoid using toxic detergents", "H": "clear off or organize surfaces", "I": "as it helps prevent irregular wear",
            "J": "let you see what you are doing", "K": "place them in the closet"}),
    N("gf", "The Iditarod: A history and overview of “The Last Great Race”",
      "Dopolnite povedi z manjkajočimi ključnimi informacijami iz besedila. Na posamezni črti je lahko največ ena beseda ali številka.", [
          ("The first race Dorothy G. Page organized was meant to commemorate Alaska’s 100th ___.", "anniversary / year / birthday",
           "»to celebrate Alaska’s Centennial Year«. RIC ne sprejme »years« ali »centennial«."),
          ("Originally the race was much ___ than today.", "shorter / easier", "Prva dirka je bila »a short race«; današnja meri okoli 1.000 milj."),
          ("The final goal of the race today is a town called ___.", "Nome", "Prvotni cilj je bilo mesto duhov Iditarod, zdaj Nome."),
          ("The real race starts in ___.", "Wasilla / March", "Uradni start je naslednji dan v Wasilli."),
          ("The mushers need to rest at least ___ times during the race.", "3 / three", "En 24-urni in dva 8-urna obvezna počitka."),
          ("All the teams get ___ as a reward.", "money / $875,000 / paid", "Ekipe si razdelijo nagradni sklad. Samo številka brez $ ni sprejeta."),
          ("Aside from being ___, sled dogs need to be able to withstand difficult weather conditions for an extended period of time.",
           "fast / quick / strong / smart / trained / healthy", "Psi so križani »for speed and endurance«."),
          ("Although there are numerous ___ during the race, it is still an important sporting event.", "hazards / risks / difficulties / problems / challenges / obstacles",
           "»the hazards of the race such as harsh weather and terrain«."),
      ], ("The early Alaskans used their dogs to transport medicine, mail and various supplies to isolated ___.", "settlements")),
    N("match", "Meet the adventurer: Mario Rigby",
      "Vprašanja (17–23) iz intervjuja povežite z odgovori (A–I). En odgovor je odveč.", [
          ("What made you give up your career as a fitness instructor to become an adventurer?", "I", "Tekmovanje v San Salvadorju mu je odprlo oči: »there’s so much to the world«."),
          ("What was the most touching moment of your African odyssey?", "D", "V Mozambiku so ga sprejeli kot družinskega člana; kupil jim je štedilnik."),
          ("What was the most challenging part of your adventure?", "H", "»The loneliness.«"),
          ("What were the most extreme conditions you encountered?", "F", "Etiopija: od 6.500 čevljev visoko do enega najnižjih in najbolj vročih krajev."),
          ("What is the biggest change we need to make as a planet?", "B", "»Bridging the gap« med kulturami."),
          ("What was the most beautiful place you visited?", "E", "Sončni zahodi na Malavijskem jezeru."),
          ("Where to next?", "G", "Kajakaški podvig okoli jezera Ontario. Odgovor C (hrana) ostane odveč."),
      ], ("Whom do you hope to inspire?", "A")),
    N("mc", "Reconnecting with an ex’s family member isn’t always a taboo",
      "Obkrožite črko pred izjavo, ki pravilno dopolnjuje nedokončano poved, ali pred pravilnim odgovorom na vprašanje o besedilu. Možna je le ena rešitev.", [
          ("Before opening Mary’s message, the writer felt", ["alarmed.", "unconcerned.", "nostalgic.", "hesitant."], "D",
           "Sporočila ni hotela takoj odpreti (»Maybe I just wouldn’t open it for a while«)."),
          ("Mary’s message was", ["good-natured.", "delighted.", "gloomy.", "urgent."], "A", "»It could not have been more benign« – prijazno, šaljivo sporočilo."),
          ("It’s socially unacceptable to remain friends with your ex’s family if your breakup was", ["ugly.", "mutual.", "friendly.", "sudden."], "A",
           "»If the breakup was rough, hard, emotional …«."),
          ("The word permanently means", ["for a time.", "for all time.", "for some time.", "for the time being."], "B", "»Permanently« = za vedno."),
          ("Which argument does the writer present in favour of staying friends with your ex’s family?", ["Devoting your time to them.", "Being in love with your ex.",
                                                                                                          "Feeling disrespected.", "Breaking up bitterly."], "A",
           "Čudno se ji zdi »investing a lot of time in a romantic partner’s family and then suddenly ceasing all contact«."),
          ("Marco and the writer’s mother", ["are still friends.", "were friends for a short period.", "stayed friends for a long period.", "have been friends for ages."], "C",
           "Več kot desetletje, do mamine smrti – zato ne »are still« ali »have been«."),
          ("The writer’s opinion on having a relationship with your ex’s family", ["is rather low.", "is her expert opinion.", "has changed with age.", "has stayed the same over time."], "C",
           "»But I’m getting softer as I get older.«"),
      ], ("Who is Mary?", "D The writer’s ex-partner’s mother.")),
]

PISANJE = [
    PIS("A", "Krajši pisni sestavek",
        "Kot prostovoljec/ka sodelujete v mednarodni skupini, ki načrtuje delavnico za osnovnošolske otroke. Mentor vas je prosil za mnenje. "
        "Izberite eno delavnico: Workshop 1: Let’s be creative (artistic abilities), Workshop 2: Learning to learn (learning skills), Workshop 3: Fair play (rules of fair play). "
        "Sestavek začnite z: In my opinion, the most useful workshop would be …",
        ["se odločite za eno od navedenih delavnic,", "navedite in utemeljite dva razloga, zakaj bi delavnica koristila osnovnošolcem."], "60–70", 10,
        "Ena izbrana delavnica in dva utemeljena razloga, zakaj koristi otrokom; 60–70 besed.",
        ["## Načrt", ("Izbira", "In my opinion, the most useful workshop would be …"), ("Razlog 1", "Korist za otroke zdaj."),
         ("Razlog 2", "Korist pozneje (srednja šola, življenje)."), ("Sklep", "Kratka misel na koncu.")],
        "In my opinion, the most useful workshop would be Learning to learn. Firstly, many pupils spend hours studying but do not know how to "
        "do it effectively, so they quickly forget everything. If they learn how to make notes and plan their time, they will get better grades. "
        "Secondly, these skills will help them later in secondary school and even at work.",
        slika="tri sličice za delavnice: ustvarjanje, učenje, šport."),
    PIS("B", "Prosti pisni sestavek",
        "Izberite enega izmed naslovov (1 ali 2). Izbrani naslov in sestavek napišite na ustrezno stran.\n\n"
        "1. The role of sports in personal or national development\n2. Failure teaches us important lessons\n\n"
        "Write a composition of about 160–180 words.",
        [], "160–180", 20, "Sestavek z izbranim naslovom: uvod, razvite misli s primeri, sklep; 160–180 besed.",
        ["## Zgradba", ("Naslov", "Izbrani naslov prepiši."), ("Uvod", "Kako se ljudje navadno odzovemo na neuspeh."),
         ("Jedro", "Kaj nas neuspeh nauči (vztrajnost, spoznanje napak) in primer."), ("Sklep", "Lastno stališče.")],
        "# Failure teaches us important lessons\n\n"
        "Nobody likes to fail. When we get a bad mark or lose a match, we feel disappointed and sometimes want to give up. However, I believe "
        "that failure can be one of our best teachers.\n\n"
        "First of all, failure shows us what we did wrong. If I fail a test, I can look at my mistakes and find out what I need to study "
        "more. Success, on the other hand, rarely makes us think about how we could improve.\n\n"
        "Secondly, failure teaches us to be patient and persistent. Many famous people failed many times before they succeeded. Thomas "
        "Edison, for example, made hundreds of unsuccessful attempts before he invented a working light bulb. He did not see them as "
        "failures, but as ways that did not work.\n\n"
        "Finally, people who have failed are often more understanding towards others, because they know how it feels.\n\n"
        "In conclusion, failure is painful, but it is not the end. If we learn from our mistakes and try again, it can make us stronger and wiser."),
]
