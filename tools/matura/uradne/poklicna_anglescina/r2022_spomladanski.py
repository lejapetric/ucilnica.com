# Angleščina, poklicna matura, spomladanski rok 2022 (P221-A221-1-1/2), rešitve po navodilih za ocenjevanje P221-A221-1-3.
# Stara oblika izpita: izpitna pola 1 bralno razumevanje (30 točk), izpitna pola 2 pisno sporočanje. Izhodiščnih besedil ne objavljamo.
LETO, ROK, DATUM = 2022, "spomladanski", "sobota, 28. maj 2022"
_R = "https://www.ric.si/mma/"
RIC = {1: _R + "P221-A221-1-1.pdf/2023040414204217/?m=1680610842", 2: _R + "P221-A221-1-2.pdf/2023040414205202/?m=1680610852",
       "ocenjevanje": _R + "P221-A221-1-3.pdf/2023040414210266/?m=1680610862"}

VIRI = {
    "Public transportation safety tips": (
        "Prirejeno po spletnih straneh Globe Life Insurance, AIG Ireland in Lifehack",
        "Devet oštevilčenih nasvetov (0–8) za varno uporabo javnega prevoza v neznanem mestu: pozornost, vljudnost, spremljevalec, nakit, občutek nelagodja, sedež, osebni podatki, poznavanje prog, peron."),
    "Why we eat what we eat on Thanksgiving": (
        "Prirejeno po Mental Floss",
        "Članek o izvoru tradicionalnih jedi na zahvalni dan v ZDA (puran, brusnična omaka, krompir, bučna pita) in o tem, kaj so romarji leta 1621 verjetno res jedli. V besedilu je osem vrzeli (9–16)."),
    "7 formidable facts about the Tower of London": (
        "Prirejeno po Mental Floss",
        "Sedem zanimivosti o londonskem Towru v odstavkih A–H: znameniti jetniki, pobeg z nevidnim črnilom, nekdanji živalski vrt, maki ob stoletnici prve svetovne vojne, okostja, stražarji Beefeaters in krokarji."),
    "First evidence of prehistoric hunting pits": (
        "Prirejeno po članku v The Guardian",
        "Novica o odkritju 15.000 let starih lovskih jam za mamute v Tultepecu pri Ciudad de Méxicu, z izjavami vodje izkopavanj Luisa Barradasa."),
}

BRANJE = [
    N("match", "Public transportation safety tips",
      "Povežite naslove (A–K) z vsebino posameznih odstavkov (1–8). Dva naslova sta odveč.", [
          ("Odstavek 1", "A", "Bodi vljuden do sopotnikov, ne preriva se."),
          ("Odstavek 2", "E", "Potuj s spremljevalcem – »safety in numbers«."),
          ("Odstavek 3", "D", "Ne nosi nakita in dragih torbic, da te tatovi ne opazijo."),
          ("Odstavek 4", "J", "Če ti ni prijetno, prevoz zapusti – zaupaj občutku."),
          ("Odstavek 5", "F", "Ne sedi ob vratih, sedi blizu voznika."),
          ("Odstavek 6", "B", "Ne izdajaj osebnih podatkov."),
          ("Odstavek 7", "K", "Dobro preuči proge in vozne rede."),
          ("Odstavek 8", "H", "Na peronu stoj za označeno črto."),
      ], ("Odstavek 0", "G"),
      deli={"A": "Be courteous", "B": "Keep to yourself", "C": "Light the way", "D": "Out of sight, out of mind", "E": "Safety in numbers",
            "F": "Seating matters", "G": "Stay alert", "H": "Stay behind the line", "I": "Dress appropriately", "J": "Trust your instincts", "K": "Do your research"}),
    N("gaps", "Why we eat what we eat on Thanksgiving", "Dele povedi (A–K) razporedite na ustrezna mesta (9–16) v besedilu. Dve možnosti sta odveč.", [
        ("While the idea of giving thanks and celebrating the harvest was popular in certain parts of the country, __9__ until the 19th century.", "D",
         "»it was by no means an annual national holiday« – naslednja poved: predsedniki so ga razglasili le občasno."),
        ("… they found a receptive audience with advocates __10__.", "I", "»who wanted Thanksgiving turned into a national holiday«."),
        ("… it gained traction __11__ after Lincoln declared Thanksgiving a national holiday in 1863.", "G", "»as the Thanksgiving meal of choice for Americans«."),
        ("… unlike chickens or cows, __12__ like laying eggs or making milk.", "H", "»they don’t serve an additional purpose«."),
        ("… making cranberry sauce requires sugar, which was __13__ …", "K", "»a rare luxury at the time of the first Thanksgiving«."),
        ("Neither sweet potatoes nor white potatoes were available to the colonists in 1621, so the Pilgrims __14__.", "B",
         "»definitely didn’t feast on everyone’s favourite side dish« – krompir."),
        ("The Pilgrims probably lacked the butter and flour needed to make a pie crust, __15__ in which they could have baked a pumpkin pie.", "E",
         "»and it’s not clear that they even had an oven in which …«."),
        ("… they were probably served after __16__.", "C", "»being baked in the coals of a fire or stewed«."),
    ], (None, "Primer 0: A (that is considered the first Thanksgiving)"),
      deli={"A": "that is considered the first Thanksgiving", "B": "definitely didn’t feast on everyone’s favourite side dish",
            "C": "being baked in the coals of a fire or stewed", "D": "it was by no means an annual national holiday",
            "E": "and it’s not clear that they even had an oven", "F": "readily available in every settlement",
            "G": "as the Thanksgiving meal of choice for Americans", "H": "they don’t serve an additional purpose",
            "I": "who wanted Thanksgiving turned into a national holiday", "J": "American politicians celebrated it regularly",
            "K": "a rare luxury at the time of the first Thanksgiving"}),
    N("def", "7 formidable facts about the Tower of London",
      "V označenih odstavkih poiščite ustrezne besede za spodnje definicije oziroma sopomenke. Na vsako črto zapišite eno besedo.", [
          ("the crime of betraying your country (Paragraph B)", "treason", "»royals accused of treason«."),
          ("impossible to see (Paragraph C)", "invisible", "»invisible ink«."),
          ("shows publicly (Paragraph D)", "exhibits", "Glagol v 3. osebi ednine: »the Tower exhibits animal sculptures«."),
          ("every thing in a group considered separately (Paragraph E)", "each", "»Each poppy denoted …«."),
          ("ordinary (Paragraph F)", "common", "»the common folk«."),
          ("according to what is believed to be true (Paragraph G)", "supposedly", "»the supposedly haunted Tower«."),
          ("having limited ability to move or act freely (Paragraph H)", "captive", "»six of the birds be kept captive«."),
          ("eat a lot of good food and enjoy it very much (Paragraph H)", "feast", "»they feast on blood-soaked biscuits«."),
      ], ("a building or place that is easily recognized (Paragraph A)", "landmark")),
    N("mc", "First evidence of prehistoric hunting pits", "Obkrožite črko pred pravilnim odgovorom na vprašanje o besedilu. Možna je le ena rešitev.", [
        ("What did the prehistoric hunters use to hunt mammoths?", ["Torches.", "Torches and holes.", "Torches, holes and spears.", "Torches, holes, spears and skulls."], "C",
         "Bakle za preganjanje, jame kot pasti in sledi kopja na lobanji."),
        ("Why does Barradas think that the find is important?", ["The find shows the relationship between people and mammoths.", "The find proves us that mammoths were plant eaters.",
                                                                 "The find tells us that people ate quite a few mammoths.", "The find shows that prehistoric hunters were herbivores."], "A",
         "»a watershed in the study of the relationship between prehistoric hunting … communities and the huge herbivores«."),
        ("What new information has been revealed because of the find?", ["The hunters trapped mammoths in swamps.", "The hunters frightened the animals into traps.",
                                                                          "The hunters waited for the mammoths to die.", "The hunters trapped and attacked mammoths."], "D",
         "»This is evidence of direct attacks on mammoths.« A in C sta stara domneva."),
        ("How were the bones found?", ["The hunters were building pits for traps.", "The archeologists were looking for mammoths.",
                                       "Barradas excavated the bones on his land.", "The city was getting the area ready for a dump."], "D",
         "Po naključju, pri pripravi zemljišča za odlagališče smeti."),
        ("What did the hunters do with the bones?", ["The hunters threw the bones away.", "The hunters used the bones as tools.", "We do not know yet.",
                                                     "The hunters used the bones as weapons."], "C", "»there was still much to study about … the range of uses«."),
        ("Which of the descriptions below best fits the text?", ["An objectively written newspaper article.", "A page in a history textbook.",
                                                                  "A blog post written by an archeology student.", "A scientific report on an archeological find."], "A",
         "Novica (»told reporters on Wednesday«) z navedki strokovnjaka."),
    ], ("What does the underlined word ‘pit’ mean?", "B A hole in the ground.")),
]

PISANJE = [
    PIS("A", "Krajši pisni sestavek",
        "Ob koncu šolskega leta načrtujete enodnevni izlet, na katerega boste povabili tudi dijake na izmenjavi. Predloge boste predstavili na šolski spletni strani "
        "v sestavku Our school trip. Izberite en kraj (1. The seaside town of Piran, 2. The Zoo in Ljubljana, 3. Triglav National Park). Sestavek začnite z: I’d like us to visit …",
        ["izberite eno od možnosti,", "navedite in utemeljite dva razloga, zakaj bi radi obiskali izbrani kraj."], "60–70", 10,
        "Izbran kraj in dva utemeljena razloga; 60–70 besed.",
        ["## Načrt", ("Izbira", "I’d like us to visit …"), ("Razlog 1", "Kaj je tam zanimivo za tuje dijake."),
         ("Razlog 2", "Drugi razlog s povezovalcem (What is more …)."), ("Sklep", "Povabilo ali kratka misel.")],
        "# Our school trip\n\n"
        "I’d like us to visit the seaside town of Piran. Firstly, it is one of the most beautiful towns in Slovenia, with narrow streets, "
        "a lovely square and a view of the sea, so our guests would see a different side of our country. What is more, in June we could "
        "swim and eat fresh fish together. I am sure everybody would enjoy it.",
        slika="tri fotografije: Piran, živalski vrt v Ljubljani, Triglavski narodni park."),
    PIS("B", "Prosti pisni sestavek",
        "Izberite enega izmed naslovov (1 ali 2). Izbrani naslov in sestavek napišite na ustrezno stran.\n\n"
        "1. The importance of technology in my profession\n2. Life experience defines our character\n\n"
        "Write a composition of about 160–180 words.",
        [], "160–180", 20, "Sestavek z izbranim naslovom: uvod, razvite misli s primeri, sklep; 160–180 besed.",
        ["## Zgradba", ("Naslov", "Izbrani naslov prepiši."), ("Uvod", "Predstavi svoj poklic."),
         ("Jedro", "Konkretni primeri tehnologije v poklicu in kaj omogoča; morebitne slabosti."), ("Sklep", "Lastno stališče.")],
        "# The importance of technology in my profession\n\n"
        "I am training to become a car mechanic. Many people think that mechanics only need a few tools and strong hands, but today "
        "technology plays a key role in my profession.\n\n"
        "Modern cars are full of electronics. When a warning light comes on, we connect the car to a computer, which shows us exactly "
        "what is wrong. Without this equipment, finding the problem could take hours or even days. We also use online databases to check "
        "repair instructions and order the right parts quickly.\n\n"
        "In addition, the cars themselves are changing. More and more people drive electric and hybrid cars, so mechanics have to learn "
        "how to repair batteries and software, not only engines. That is why we have to attend courses and keep learning.\n\n"
        "Of course, technology also has disadvantages. The equipment is expensive, and if the computer breaks down, our work stops.\n\n"
        "In conclusion, technology has made my profession faster, more precise and more interesting. A good mechanic today must be part "
        "craftsman and part computer expert."),
]
