# Angleščina, poklicna matura, zimski rok 2021 (februar 2022; P213-A221-1-1/2), rešitve po navodilih za ocenjevanje P213-A221-1-3.
# Stara oblika izpita: izpitna pola 1 bralno razumevanje (30 točk), izpitna pola 2 pisno sporočanje. Izhodiščnih besedil ne objavljamo.
LETO, ROK, DATUM = 2021, "zimski", "sreda, 2. februar 2022"
_R = "https://www.ric.si/mma/"
RIC = {1: _R + "P213-A221-1-1.pdf/2022040612531643/?m=1649242396", 2: _R + "P213-A221-1-2.pdf/2022040612531683/?m=1649242396",
       "ocenjevanje": _R + "P213-A221-1-3.pdf/2022040612531652/?m=1649242396"}

VIRI = {
    "Two wheels good: a beginner's guide to commuting by bike": (
        "Prirejeno po članku v The Guardian",
        "Nasveti za vožnjo s kolesom na delo: kolo in najem koles, luči, čelada, oblačila, torbe, oprema in načrtovanje poti. V besedilu je osem vrzeli (1–8)."),
    "What's fact and fiction about working as a British spy?": (
        "Prirejeno po prispevku BBC",
        "Šest britanskih obveščevalcev (MI5, GCHQ, MI6) pod izmišljenimi imeni v odstavkih A–I pripoveduje, kakšno je delo vohuna v resnici: preverjanje kandidatov, test las, družina, tekmovanja v peki, raznolikost, telefoni in vohunske serije."),
    "Paper Towns (odlomek)": (
        "Prirejeno po romanu Johna Greena Paper Towns, Dutton, 2008",
        "Začetek romana: pripovedovalec Quentin zamuja v šolo, zajtrkuje v maminem avtu, se z mamo pogovarja o maturantskem plesu in se pred šolo pridruži prijateljema Benu in Radarju."),
    "Stan Lee, Marvel Comic book legend, dies at 95": (
        "Prirejeno po Biography.com",
        "Nekrolog Stana Leeja: otroštvo v New Yorku, začetki pri Timely Comics, vojska, poroka, kriza, nastanek junakov Marvela, televizija in film, propad podjetja in uspehi v 2000-ih."),
}

BRANJE = [
    N("gaps", "Two wheels good: a beginner's guide to commuting by bike",
      "Dele stavkov (A–K) razporedite na ustrezna mesta (1–8) v besedilu. Dve možnosti sta odveč.", [
          ("Just make sure you check that there is air in the tyres and that the brakes are in good condition, __1__.", "H",
           "»particularly if you haven’t ridden it recently«."),
          ("If you don’t own a bike, __2__. With 11,500 bikes, London’s Santander Cycles is the biggest …", "I", "Sledi opis sistemov izposoje koles."),
          ("Front and back lights are a must – USB-chargeable ones avoid the hassle of changing batteries and __3__.", "B", "»are more environmentally friendly«."),
          ("Drivers will see you more easily in bright clothes __4__. Wear whatever is comfortable …", "G", "»but there is no need to invest in a wardrobe full of Lycra«."),
          ("… make sure your bike is fitted with mudguards, and, __5__ consider leaving a couple of outfits at the office …", "K",
           "»if your work wear is too restrictive to cycle in«."),
          ("It’s good to get into the habit of carrying a puncture repair kit and bike pump, particularly if your __6__ – in big cities you are probably OK …", "E",
           "»commute takes you through sparsely populated areas« – nasprotje velikim mestom."),
          ("Or __7__ – cycling part of the way, leaving your bike at a station …", "C", "»consider breaking up a long commute at first«."),
          ("… make you healthier and open your eyes to __8__.", "F", "»aspects of your town or city you never noticed before«."),
      ], (None, "Primer 0: A (and they have avoided being crammed on too hot)"),
      deli={"A": "and they have avoided being crammed on too hot", "B": "are more environmentally friendly", "C": "consider breaking up a long commute at first",
            "D": "consider buying a new one", "E": "commute takes you through sparsely populated areas",
            "F": "aspects of your town or city you never noticed before", "G": "but there is no need to invest in a wardrobe full of Lycra",
            "H": "particularly if you haven’t ridden it recently", "I": "consider a local cycle hire scheme", "J": "computer operated systems are the best",
            "K": "if your work wear is too restrictive to cycle in"}),
    N("match", "What's fact and fiction about working as a British spy?",
      "Povežite naslove (9–15) z vsebino posameznih odstavkov (A–I). En odstavek je odveč.", [
          ("Body of evidence", "C", "Test na droge iz vzorca las – frizer se ustraši."),
          ("A part of their identity", "E", "»I do think of myself as a spy … we’ve got to own it.«"),
          ("Angry viewers", "I", "Ob nerealnih vohunskih serijah bi najraje razbili televizor."),
          ("Difficult to get in touch with?", "H", "Telefone oddajo, a jih šola v sili vseeno doseže."),
          ("Patience is a virtue", "B", "Preverjanje kandidata traja šest do devet mesecev."),
          ("Variety matters", "G", "Agencije iščejo ljudi iz različnih okolij."),
          ("It’s like being James Bond", "A", "»Glamurozno«, a brez Aston Martina – vozijo se z avtobusom. Odstavek F ostane odveč."),
      ], ("Keep it in the family", "D")),
    N("mc", "Paper Towns (odlomek)", "Obkrožite črko pred pravilnim odgovorom na vprašanja o besedilu. Možen je le en odgovor.", [
        ("Why does Quentin usually come to school early?", ["To catch the first bell.", "To catch up with his friends.", "Not to miss any music lessons.",
                                                             "To meet his friends in the band room."], "B",
         "Pol ure pred zvoncem je »the highlight of our social calendars«: klepet pred vrati. Ne v glasbeni učilnici (D), on ni v orkestru."),
        ("How does Quentin feel about eating in the car?", ["He is very worried about spilling the food.", "Eating in the car is a new experience for him.",
                                                             "He is completely used to eating in the car.", "The bowl accommodates the g-forces."], "C", "»I’d done this before.«"),
        ("What does Quentin think about Casey Hiney?", ["Casey is pleasant, but he does not like her.", "He does not like people who like prom.",
                                                         "Casey is cute but quite unfortunate.", "He likes Casey, but not her surname."], "D",
         "»perfectly nice and pleasant and cute, despite having a fantastically unfortunate last name«."),
        ("Why does Quentin use the word ‘casualty’ to describe Taddy?", ["Taddy has been physically injured.", "Taddy is likely to get hurt by Suzie.",
                                                                          "Taddy will be attacked by Quentin.", "Taddy always pretends to be a victim."], "B",
         "Suzie je že prej zapustila Quentina; Taddy bo verjetno naslednja »žrtev«."),
        ("Why does Ben mention Radar and prom?", ["Ben wants to go to prom, just like Radar.", "Ben asked Radar not to go to prom.",
                                                  "Ben does not like Radar’s date.", "Ben wants to meet Angela."], "A",
         "Reče »enviously«; prej izvemo, da je Ben »absolutely gaga« nad plesom."),
        ("Does Radar’s nickname fit him well?", ["No; the nickname will be changed.", "Yes; the nickname is perfect for him.",
                                                 "No; but the nickname will stay the same.", "Yes; but only when he wears glasses."], "C",
         "Ne spominja več na TV-junaka, a ga tri tedne pred koncem šole ne bodo preimenovali."),
        ("Where is the text from?", ["It is from a newspaper article on schools.", "It is from a lifestyle blog about troubled youngsters.",
                                     "It is from a novel about the lives of teenagers.", "It is from a textbook describing teenagers’ worries."], "C",
         "Pripoved v prvi osebi z dialogi; vir je roman Paper Towns."),
    ], ("Why was Quentin running late?", "A He took a long shower.")),
    N("order", "Stan Lee, Marvel Comic book legend, dies at 95",
      "Dogodke iz življenja Stana Leeja (A–L) razvrstite po kronološkem vrstnem redu (23–30). Primer je G; L (konec 2. svetovne vojne) je med 25 in 26, "
      "A (postal je založnik pri Marvelu) med 27 in 28, J (žena Joan je umrla leta 2017) pa na koncu.", [
          ("……", "H", "Še kot dijak je pisal osmrtnice za tiskovno agencijo."),
          ("……", "F", "Leta 1941 prvič uporabi psevdonim »Stan Lee«."),
          ("……  (sledi L)", "B", "Istega leta začasni urednik, ko Simon in Kirby odideta. Nato vojska (L)."),
          ("……", "C", "V 1950-ih razmišlja, da bi stripe opustil."),
          ("……  (sledi A)", "K", "1961: Fantastic Four. Nato 1972 založnik (A)."),
          ("……", "I", "Stan Lee Media (ustanovljen 1998) gre v stečaj."),
          ("……", "D", "2012 dobi srčni spodbujevalnik."),
          ("……  (sledi J)", "E", "2015 druga avtobiografija. Na koncu J: 70-letni zakon od 1947 se konča leta 2017."),
      ], ("Prvi dogodek", "G"),
      deli={"A": "He became a publisher at Marvel Comics.", "B": "He became an editor only for a limited period of time.",
            "C": "He considered completely giving up comics.", "D": "He had a heart operation.", "E": "He published his second autobiography.",
            "F": "He used his pseudonym for the first time.", "G": "He was born on December 28th, 1922.", "H": "He wrote obituaries.",
            "I": "His production company went under.", "J": "His wife Joan died in 2017.", "K": "The Fantastic Four series was released.",
            "L": "The Second World War ended."}),
]

PISANJE = [
    PIS("A", "Krajši pisni sestavek",
        "Vaša mladinska organizacija sodeluje v projektu The European Youth Forum. V spletnem forumu predstavljate svoje mnenje o najbolj primernem razrednem "
        "ljubljenčku (1. a hamster, 2. a goldfish, 3. a turtle, 4. a stick insect). Sestavek začnite z: I think the best class pet would be …",
        ["se odločite le za eno od navedenih živali,", "navedite in utemeljite dva razloga, zakaj se vam zdi izbrana žival najbolj primeren ljubljenček za vaš razred."],
        "60–70", 10, "Ena izbrana žival in dva utemeljena razloga; 60–70 besed.",
        ["## Načrt", ("Izbira", "I think the best class pet would be …"), ("Razlog 1", "Skrb zanjo (hrana, prostor, čas)."),
         ("Razlog 2", "Drugi razlog (vikendi, alergije, hrup …)."), ("Sklep", "Kratka misel na koncu.")],
        "I think the best class pet would be a goldfish. Firstly, it is very easy to look after. It only needs a clean tank and a little food "
        "every day, so even busy students can take care of it. Secondly, nobody in our class is allergic to fish, and a goldfish is quiet, "
        "so it would not disturb our lessons. Watching it swim is also very relaxing.",
        slika="štiri fotografije: hrček, zlata ribica, želva, paličnjak."),
    PIS("B", "Prosti pisni sestavek",
        "Izberite enega izmed naslovov (1 ali 2). Izbrani naslov in sestavek napišite na ustrezno stran.\n\n"
        "1. Is technology something to appreciate or to fear?\n2. What would I do without my friends?\n\n"
        "Write a composition of about 160–180 words.",
        [], "160–180", 20, "Sestavek z izbranim naslovom: uvod, razvite misli s primeri, sklep; 160–180 besed.",
        ["## Zgradba", ("Naslov", "Izbrani naslov prepiši."), ("Uvod", "Zakaj so prijatelji pomembni."),
         ("Jedro", "Konkretni primeri: podpora, zabava, iskrenost."), ("Sklep", "Lastna misel.")],
        "# What would I do without my friends?\n\n"
        "Some people say that family is all you need. I love my family, but I honestly do not know what I would do without my friends.\n\n"
        "First of all, my friends support me when things go wrong. Last year I failed my driving test and felt awful. My friend "
        "came round with a pizza, listened to me for hours and helped me practise for the next attempt. Two weeks later I passed.\n\n"
        "Secondly, life with friends is simply more fun. We go hiking, play basketball and laugh at the silliest things. Even a boring "
        "rainy afternoon becomes an adventure when we are together.\n\n"
        "Friends are also honest with me. They tell me when I am wrong, even if I do not want to hear it, and that helps me become a "
        "better person. My parents love me, but sometimes it is easier to talk to someone my own age.\n\n"
        "In conclusion, without my friends my life would be lonely and much less colourful. So I try to be a good friend too."),
]
