# Angleščina, poklicna matura, spomladanski rok 2023 (P231-A221-1-1/2), rešitve po navodilih za ocenjevanje P231-A221-1-3.
# Stara oblika izpita: izpitna pola 1 bralno razumevanje (30 točk), izpitna pola 2 pisno sporočanje. Izhodiščnih besedil ne objavljamo.
LETO, ROK, DATUM = 2023, "spomladanski", "sobota, 27. maj 2023"
_R = "https://www.ric.si/mma/"
RIC = {1: _R + "P231-A221-1-1.pdf/20231010111810/?m=1696929490", 2: _R + "P231-A221-1-2.pdf/20231010111820/?m=1696929500",
       "ocenjevanje": _R + "P231-A221-1-3.pdf/20231010111830/?m=1696929510"}

VIRI = {
    "Why walking makes you a better worker": (
        "Prirejeno po članku BBC",
        "Članek v sedmih odstavkih (A–G) o tem, kako čas v naravi koristi zdravju in delu: raziskave o stresu, »zelena vadba«, sprehodi med sestanki in zelenje na delovnem mestu."),
    "My mother and I speak different languages. Technology has brought us together.": (
        "Prirejeno po osebnem zapisu v The Guardian",
        "Avtorica, ki se je pri štirih letih s starši iz Tajvana preselila v Avstralijo, ne govori več mandarinščine. Materi dvakrat na teden piše pisma, ki jih prevede s spletnim prevajalnikom. V besedilu je osem vrzeli (8–15)."),
    "The remarkable floating gardens of Bangladesh": (
        "Prirejeno po članku BBC",
        "Članek o plavajočih vrtovih v nižinah Bangladeša: poplave in podnebne spremembe, gradnja splavov iz vodnih hijacint, stroški in koristi ter pomanjkanje raziskav."),
    "Meet the Refugee Olympic Team, bringing athletes from war-torn countries to the next Olympics": (
        "Prirejeno po članku SB Nation",
        "Kratke predstavitve devetih športnikov olimpijske ekipe beguncev (tekači iz Južnega Sudana, plavalca iz Sirije, judoist iz DR Kongo, maratonec iz Etiopije)."),
}

BRANJE = [
    N("def", "Why walking makes you a better worker",
      "V označenih odstavkih poiščite ustrezne besede za spodnje definicije oziroma sopomenke. Na vsako črto zapišite eno besedo.", [
          ("disturbed, preoccupied (Paragraph B)", "distracted", "»distracted by technology«."),
          ("relating to a city or a town (Paragraph B)", "urban", "»urban environments«."),
          ("the fact of being involved with something (Paragraph C)", "engagement", "»boost engagement at work« – samostalnik na -ment."),
          ("numerous, many (Paragraph D)", "multiple", "»multiple studies«."),
          ("quick or sudden (Paragraph E)", "rapid", "»the rapid boost«."),
          ("the process of asking questions to find out people’s opinions (Paragraph F)", "survey", "»one recent US survey«."),
          ("a very hard building material (Paragraph G)", "concrete", "»amid the concrete of modern life«."),
      ], ("highly productively, in great amount (Paragraph A)", "prolifically")),
    N("gaps", "My mother and I speak different languages. Technology has brought us together.",
      "Dele stavkov (A–K) razporedite na ustrezna mesta (8–15) v besedilu. Dve možnosti sta odveč.", [
          ("… my views on gender politics, feminism … __8__, then cut and pasted it into Google Translate.", "I",
           "»I highlighted the text, then cut and pasted it« – zaporedje dejanj na računalniku."),
          ("My parents had spent the first 35 years of their lives in Taiwan, speaking one language. __9__, running his own travel agency …", "H",
           "Oče je imel turistično agencijo v mestu, torej se je angleščine naučil hitro (D bi nasprotovalo »running his own travel agency«)."),
          ("I loved English from the moment __10__.", "E", "»I pronounced my first syllables«."),
          ("How I felt when I fell in love … and all the emotions in between, because __11__.", "B", "»I had no words for them in Mandarin«."),
          ("At 21, I began writing long letters to my mother. And 10 years later, __12__.", "F", "»I’m still sending them off twice a week«."),
          ("… technologically illiterate by most people’s standards – __13__ – would eventually owe it to technology …", "C",
           "»I have a total of two apps on my phone« potrjuje, da ni vešča tehnologije."),
          ("Ultimately, __14__, even if it’s not the perfect mother-daughter relationship …", "J", "»Google Translate helps us form some sort of bond«."),
          ("Just as she has always used food to show her love, __15__, typing out sentences …", "A", "»I am simply sitting down, typing out sentences« – njen način izkazovanja ljubezni."),
      ], (None, "Primer 0: G (I went to yoga)"),
      deli={"A": "I am simply sitting down", "B": "I had no words for them in Mandarin", "C": "I have a total of two apps on my phone",
            "D": "my father never learnt English", "E": "I pronounced my first syllables", "F": "I’m still sending them off twice a week",
            "G": "I went to yoga", "H": "my father learnt English quickly", "I": "I highlighted the text",
            "J": "Google Translate helps us form some sort of bond", "K": "my phone is full of apps"}),
    N("mc", "The remarkable floating gardens of Bangladesh", "Obkrožite črko pred izjavo, ki pravilno dopolnjuje poved o besedilu.", [
        ("Most floods in Bangladesh are caused by", ["difficult weather conditions.", "weather conditions and landform.", "people and landform.", "seawater and people."], "B",
         "Monsuni, taljenje snega in cikloni (vreme) ter mokrišča in reke, ki menjajo strugo (oblika površja)."),
        ("An increasing number of Bangladeshi people leave their home, because", ["they work in clothing factories.", "they work on shrimp farms.",
                                                                                  "they work in alternative businesses.", "of climate change."], "D",
         "»displaced from their homes … because of climate change«."),
        ("Floating gardens are placed on", ["water.", "water hyacinths.", "paddy stalks.", "wood."], "A",
         "Hijacinte in stebla so gradivo za splav, splav pa leži na vodi."),
        ("Floating gardens can be made of", ["artificial materials only.", "organic materials only.", "organic and artificial materials.", "eco-friendly materials."], "C",
         "Rastline ter včasih zračnice iz avtomobilskih gum in bambusovo ogrodje."),
        ("It is NOT true that floating gardens", ["provide vegetables throughout the year.", "are relatively cheap for most farmers.",
                                                  "are good, because they turn an agricultural enemy into a friend.", "provide winter crops during the Monsoon season."], "A ali D",
         "RIC priznava A ali D. Zimske pridelke gojijo šele jeseni, ko voda upade, in to v zemlji, ne na splavih."),
        ("The research on these gardens has been", ["adequate.", "insufficient.", "enduring.", "detailed."], "B", "»there is a lack of long-term, rigorous study«."),
        ("The main purpose of this article is to present", ["Bangladeshi agriculture.", "the life of Bangladeshi people.",
                                                             "an innovative solution to many Bangladeshi problems.", "the Bangladeshi climate change."], "A",
         "Članek predstavi način kmetovanja v Bangladešu (plavajoče vrtove), zato RIC kot rešitev navaja A."),
    ], ("Bijoy Kumar grows", "B vegetables.")),
    N("match", "Meet the Refugee Olympic Team, bringing athletes from war-torn countries to the next Olympics",
      "Povežite imena (23–30) z delom stavka (A–I), ki izraža ustrezno trditev glede na besedilo.", [
          ("James Nyang Chiengjiek", "E", "»wants to inspire refugees to greatness«."),
          ("Angelina Nada Lohalith", "A", "S starši ni v stiku, odkar je imela 6 let (zdaj jih ima 21)."),
          ("Paulo Amotun Lokoro", "I", "»grew up herding cattle«."),
          ("Yiech Pur Biel", "F", "»honed his craft in Kenya«."),
          ("Rami Anis", "C", "Živel je pri starejšem bratu v Turčiji."),
          ("Yusra Mardini", "B", "Plavala je in potiskala čoln na varno."),
          ("Popole Misenga", "H", "»I will win a medal and will dedicate it to all refugees.«"),
          ("Yonas Kinde", "D", "Olimpijske igre vidi kot priložnost za sporočilo v imenu beguncev."),
      ], ("Rose Nathike Lokonyen", "G"),
      deli={"A": "hasn’t seen or heard from her/his parents for more than a decade.", "B": "helped to rescue some refugees by using knowledge of her/his sport.",
            "C": "lived with a close relative in exile.", "D": "sees the Olympics as an opportunity to be a voice of all the refugees.",
            "E": "wants to motivate other refugees.", "F": "was coached in Kenya.", "G": "will carry the flag at the Olympic ceremony.",
            "H": "will fight for a medal and devote it to refugees all over the world.", "I": "worked as a shepherd as a child."}),
]

PISANJE = [
    PIS("A", "Krajši pisni sestavek",
        "V okviru mladinske organizacije sodelujete v projektu The European Youth Forum. V spletnem forumu projekta predstavite svoje mnenje o najmanj "
        "zaželenem rojstnodnevnem darilu. Izberite eno darilo (1. An item of clothing, 2. A box of chocolates, 3. A gift certificate). "
        "Objavo začnite z: The birthday present I would not like to get is …",
        ["se odločite le za eno od navedenih daril,", "navedite in utemeljite dva razloga, zakaj je izbrano darilo po vašem mnenju najmanj zaželeno."], "60–70", 10,
        "Ena izbira in dva utemeljena razloga, zakaj darilo ni zaželeno; 60–70 besed.",
        ["## Načrt", ("Izbira", "The birthday present I would not like to get is …"), ("Razlog 1", "Razlog in utemeljitev (because …)."),
         ("Razlog 2", "Drugi razlog s povezovalcem (What is more …)."), ("Sklep", "Kaj bi raje dobil.")],
        "The birthday present I would not like to get is an item of clothing. Firstly, I have my own style, and other people rarely know what "
        "I really like, so the clothes usually stay in my wardrobe. What is more, the size is often wrong, and exchanging things in a shop "
        "is a nuisance. I would much rather get a book or tickets for a concert.",
        slika="trije sličici: oblačila, škatla bonbonov, darilni bon."),
    PIS("B", "Prosti pisni sestavek",
        "Izberite enega izmed naslovov (1 ali 2). Izbrani naslov in sestavek napišite na ustrezno stran.\n\n"
        "1. The value of education today\n2. The dangers young people face in their everyday lives\n\n"
        "Write a composition of about 160–180 words.",
        [], "160–180", 20, "Sestavek z izbranim naslovom: uvod, razvite misli s primeri, sklep; 160–180 besed.",
        ["## Zgradba", ("Naslov", "Izbrani naslov prepiši."), ("Uvod", "Zakaj je tema pomembna danes."),
         ("Jedro", "Dva ali trije odstavki: kaj nam izobrazba prinese (delo, znanje, osebna rast) in morebitni pomisleki."), ("Sklep", "Lastno stališče.")],
        "# The value of education today\n\n"
        "Some people say that a diploma is not as important as it used to be, because you can learn everything online. In my opinion, "
        "education is still one of the most valuable things we can have.\n\n"
        "First of all, a good education opens the door to better jobs. Employers want workers who have the right knowledge and skills, "
        "and they usually pay them more. Without a qualification, it is much harder to find a stable and interesting job.\n\n"
        "However, education is not only about work. At school we learn how to think critically, solve problems and work in a team. "
        "We also meet people with different opinions, which helps us become more tolerant and responsible citizens.\n\n"
        "Of course, education does not end with school. The world is changing quickly, so we have to keep learning all our lives, "
        "for example by taking courses or learning new languages.\n\n"
        "To sum up, knowledge is something nobody can take away from us. That is why education is just as valuable today as it was in the past."),
]
