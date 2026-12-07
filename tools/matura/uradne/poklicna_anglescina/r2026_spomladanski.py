# Angleščina, poklicna matura, spomladanski rok 2026 (P261-A221-1-1/2/3), rešitve po navodilih za ocenjevanje P261-A221-1-4.
# Izhodiščnih besedil in posnetkov ne objavljamo; razlage so naše.
LETO, ROK, DATUM = 2026, "spomladanski", "sobota, 30. maj 2026"
_R = "https://www.ric.si/mma/"
RIC = {1: _R + "P261-A221-1-1.pdf/2026100609045766/?m=1791270297", 2: _R + "P261-A221-1-2.pdf/2026100610202742/?m=1791274827",
       3: _R + "P261-A221-1-3.pdf/2026100609045790/?m=1791270297", "ocenjevanje": _R + "P261-A221-1-4.pdf/2026100609045742/?m=1791270297"}

VIRI = {
    "Allergies are Common Today, but Did They Also Impact Our Ancient Ancestors?": (
        "Prirejeno po članku Joshue Rappa Learna, Discover Magazine",
        "Poljudnoznanstveni članek o zgodovini alergij: od antike prek prvih raziskav senenega nahoda v 19. stoletju do porasta alergij v zadnjih desetletjih in higienske hipoteze."),
    "Why Do Teens Wear Hoodies in the Summer?": (
        "Prirejeno po blogu Bekah Brady, troomi.com",
        "Blog za starše v sedmih odstavkih (A–G) o tem, zakaj najstniki tudi poleti nosijo puloverje s kapuco: udobje, videz, občutek varnosti, zaščita pred obsojanjem, vsestranskost."),
    "Sustainable skiing: a low-impact, high-fun train trip to Andermatt": (
        "Prirejeno po članku Helen Coffey, The Independent",
        "Potopis o švicarskem smučišču Andermatt: nekdanja vojaška baza, hiter razvoj s pomočjo investitorja, trajnostni ukrepi in pot z vlakom iz Londona."),
}

BRANJE = [
    N("tf", "Allergies are Common Today, but Did They Also Impact Our Ancient Ancestors?",
      "Označite, ali so spodaj navedene trditve glede na prebrano besedilo pravilne (T) ali napačne (F).", [
          ("Western doctors first diagnosed allergies in the early 19th century.", "F", "Besedilo pravi, da so jih prvič diagnosticirali leta 1870, to je konec 19. stoletja."),
          ("According to historical records, Roman emperor Claudius suffered from asthma.", "F", "Klavdij je imel simptome, podobne senenemu nahodu, in avtor poudari, da so ti primeri negotovi."),
          ("Charles Blackley conducted experiments on ragweed pollen in the 1870s.", "F", "Blackley je raziskoval cvetni prah trav; ambrozijo (ragweed) je raziskoval Morrill Wyman."),
          ("The first hay fever account was written by a doctor.", "T", "Seneni nahod je nekaj desetletij prej opisal zdravnik (physician) John Bostock."),
          ("The rate of clinical food allergy has been increasing for the past two to three decades.", "T", "»on the rise in the last 20 to 30 years«."),
          ("The occurrence of asthma is still going up.", "F", "Astma je naraščala do zgodnjih devetdesetih, nato se je ustalila (»began to plateau«)."),
          ("Increased use of antibiotics is a definitive cause of rising allergy rates.", "F", "Vzroki so sporni (»in dispute«); antibiotiki so le ena od možnosti."),
          ("The true cause of allergies is better hygiene.", "F", "Raziskovalci vzroka ne poznajo zanesljivo; higienska hipoteza je le teorija."),
          ("According to the text, the immune system in industrialized societies is now more balanced due to fewer bacteria and parasites.", "F",
           "Ravno nasprotno: imunski sistem je »out of balance«."),
      ], ("There is plenty of evidence that allergies have always been around.", "F")),
    N("def", "Why Do Teens Wear Hoodies in the Summer?",
      "V označenih odstavkih poiščite ustrezne besede za spodnje definicije. Na vsako črto zapišite eno besedo.", [
          ("extremely important or urgent (Paragraph A)", "imperative", "»it’s imperative to understand« – nujno je razumeti."),
          ("cloth or material for making clothes etc. (Paragraph B)", "fabric", "»made with a soft and warm fabric«."),
          ("signals for someone to do something (Paragraph C)", "cues", "»non-verbal cues«; definicija je v množini (signals), zato velja samo cues."),
          ("putting on a piece of clothing (Paragraph C)", "donning", "»donning a hoodie« – oblika na -ing kot »putting on«."),
          ("full of confusion, lacking order (Paragraph D)", "turbulent", "»a turbulent period« – burno, nemirno obdobje."),
          ("relaxed, not worried (Paragraph E)", "laidback", "»a laidback attitude«. Casual in comfortable nista sprejemljiva."),
          ("being able to change easily or be used for different purposes (Paragraph F)", "versatile", "Pridevnik »versatile«; samostalnik versatility ni pravilen."),
          ("relating to the time when someone or something is starting to develop in character (Paragraph G)", "formative", "»their formative years«."),
      ], ("having the ability to imagine how someone else feels (Paragraph A)", "empathetic")),
    N("sa", "Sustainable skiing: a low-impact, high-fun train trip to Andermatt",
      "Odgovorite na vprašanja s kratkimi odgovori. Odgovore v angleškem jeziku napišite na črte pod vprašanji.", [
          ("What was Andermatt known for originally?", "(As) a military base.", "Že podnaslov omeni preobrazbo »from a military base«."),
          ("Why did the village tour last longer than planned?", "The guide was so interesting / energetic and knowledgeable.",
           "Vodič Bänz je bil »bursting with so much interesting information«. Velja vsak odgovor, ki omeni vodiča ali njegovo pripovedovanje."),
          ("How has the village changed in recent years?", "It has become more touristy / luxurious.",
           "Iz vojaške baze je postal »world-class ski resort«. Odgovor o izseljevanju prebivalcev ni pravilen."),
          ("Due to what has Andermatt been able to develop to such extent so quickly?", "A massive cash injection (by Samih Sawiris).",
           "»thanks largely to the vision – and massive cash injection – of Egyptian billionaire Samih Sawiris«."),
          ("Is there any luxurious accommodation in the village?", "Yes.", "Omenjena sta hotela The Chedi (»ultra-luxe five-star«) in Radisson Blu."),
          ("What enables Andermatt’s electricity to be carbon neutral?", "Hydroelectric power stations / wind turbines.", "Zadošča eden od obeh virov."),
          ("Why is the resort still not completely eco-friendly?", "Diesel piste bashers. / The industrial development of the resort.",
           "»Diesel piste bashers are an issue« in hiter razvoj je povečal izpuste."),
          ("What mode of transportation did the author use to reach Andermatt?", "Train.", "»it can be reached entirely by train«; zadnji del z zobato železnico."),
      ], ("Has the village of Andermatt changed for the better in recent years?", "Yes.")),
]

POSLUSANJE = [
    N("lsa", "How to easily kickstart a healthy lifestyle",
      "Ob poslušanju besedila odgovorite na spodnja vprašanja s kratkimi odgovori.", [
          ("What don’t you need to spend money on to live a healthier lifestyle?", "A private chef. / A personal trainer.", "Govorec reče, da ne potrebuješ »a private chef and personal trainer«."),
          ("How are the benefits of walking enhanced if you walk outdoors?", "They are compounded / combined.", "»If you walk outside, the benefits are compounded.« Velja vsak odgovor o večjem učinku."),
          ("Write one benefit that being outdoors provides.", "It makes us happier / smarter / more focused. / Better memory.", "Raziskave: srečnejši, bolj sodelovalni, pametnejši, boljši spomin."),
          ("What is a simple way to improve your diet without hiring a nutritionist?", "Giving up one junk food a week.", "Nadomestiš ga z bolj zdravo hrano."),
          ("How long would it take to transform your diet if you replaced one junk food weekly?", "(Up to) one year.", "»by the end of a single year«; odgovor »By the end of the year« ni sprejemljiv."),
          ("What is often overlooked when considering overall health?", "Mental health. / (Daily) happiness.", "»how much do we take our daily happiness into account?«"),
          ("What food is mentioned as a way to naturally boost happiness hormones?", "Dark chocolate.", ""),
          ("What should you add to your gut to improve mental well-being?", "Probiotics.", ""),
      ], ("What does the author recommend to start with if we want to be healthier?", "A few little changes."),
      uvod="Poslušali boste besedilo o zdravem življenjskem slogu."),
    N("lgf", "Try something new for 30 days",
      "Ob poslušanju dopolnite povzetek. Na vsako črto zapišite eno besedo iz besedila. (Povzetek je v uradni poli; tu so le stavki z vrzelmi.)", [
          ("He quotes a great American (9) ___, Morgan Spurlock, as his inspiration.", "philosopher", "Govorec Spurlocka šaljivo imenuje »the great American philosopher«."),
          ("A month is long enough to either develop or (10) ___ a habit from your life.", "subtract", "»add a new habit or subtract a habit«; zapis substract ni sprejemljiv."),
          ("His time has become more (11) ___ – months don’t get forgotten anymore.", "memorable", ""),
          ("Individuals can … boost their (12) ___.", "self-confidence / confidence", "»my self-confidence grew«."),
          ("Having described himself as a former computer (13) ___ …", "nerd / scientist", "»a desk-dwelling computer nerd«, pozneje »computer scientist«."),
          ("… being (14) ___ is a small price to pay for being able to call yourself a novelist.", "sleep-deprived", "Skrivnost: ne greš spat, dokler ne napišeš dnevnih besed."),
          ("Changes are more likely to stay if they’re small and (15) ___.", "sustainable", "»small, sustainable changes«."),
      ], ("The 30-day challenge experiment could help you develop a new (0) ___.", "skill"),
      uvod="Poslušali boste besedilo (govor TED) o življenjskih spremembah."),
]

PISANJE = [
    PIS("A", "Krajši pisni sestavek",
        "Pri pouku izmenjujete mnenja o svojih željah za prihodnost. Vaš/-a profesor/-ica vas je prosil/-a, da za šolsko glasilo That’s Us, "
        "ki izhaja v angleščini, predstavite svoje mnenje v rubriki What if … Sestavek začnite z: If I inherited 50,000 €, I would spend it on …\n\n"
        "Možnosti: 1. Travelling, 2. Starting your own business, 3. Further education.",
        ["se odločite za eno od navedenih možnosti,", "navedite in utemeljite dva razloga za svojo odločitev."], "50–70", 10,
        "Izbrana ena možnost in dva utemeljena razloga; začetek »If I inherited 50,000 €, I would spend it on …«; 50–70 besed.",
        ["## Načrt", ("Izberi eno možnost", "Samo eno; ostali dve lahko le omeniš."),
         ("Razlog 1 + zakaj", "Uporabi because, so that, which means."), ("Razlog 2 + zakaj", "Drugi razlog naj bo drugačen od prvega."),
         ("Zaključna misel", "Pogojnik druge vrste: would + glagol.")],
        "If I inherited 50,000 €, I would spend it on further education. Firstly, I would study engineering at a good university abroad, "
        "because a degree would help me find a well-paid job later. Secondly, studying in another country would improve my English "
        "and I would meet people from all over the world. In my opinion, knowledge is an investment that nobody can take away from you.",
        slika="tri fotografije, ki ponazarjajo potovanje, diplomo in lasten posel."),
    PIS("B", "Elektronsko sporočilo – pritožba",
        "Pred kratkim ste se vrnili s počitnic na morju, vendar niste bili zadovoljni z nastanitvijo. Želite se pritožiti vodstvu hotela. "
        "Napišite elektronsko sporočilo – pritožbo – oddelku za podporo strankam (customer.service@sunshinehotel.com, zadeva: Complaint). "
        "Namesto svojega pravega navedite namišljeno ime Petra/Peter Novak.\n\nIn your e-mail of complaint, not necessarily in this order,",
        ["state your reasons for writing,", "describe three problems and explain why you believe your complaints are justified,", "suggest two possible solutions."],
        "150–180", 20,
        "Formalno e-sporočilo s pritožbo: namen pisanja, trije problemi z utemeljitvijo, dve rešitvi, vljuden zaključek in podpis Petra/Peter Novak; 150–180 besed.",
        ["## Zgradba", ("Dear Sir or Madam,", "Formalni nagovor, ker ne poznaš imena."),
         ("1. odstavek: namen", "I am writing to complain about …; navedi datum bivanja."),
         ("2. odstavek: trije problemi", "Vsak problem z dokazom ali posledico (we had paid for …, the brochure promised …)."),
         ("3. odstavek: dve rešitvi", "a partial refund, a free stay, a voucher."),
         ("Zaključek in podpis", "I look forward to your reply. Yours faithfully, Peter Novak")],
        "To: customer.service@sunshinehotel.com\nSubject: Complaint\n@@\nDear Sir or Madam,\n\n"
        "I am writing to complain about my stay at the Sunshine Hotel from 2 to 9 August, which was very disappointing.\n\n"
        "Firstly, although I had booked a room with a sea view, I was given a small room facing the car park. Since I paid extra for the view, "
        "I believe this was unfair. Secondly, the air conditioning did not work, so it was impossible to sleep in the heat. I reported the problem "
        "three times, but nobody repaired it. Finally, the swimming pool was closed for four days, even though your website describes it as "
        "the main attraction of the hotel.\n\n"
        "I would therefore like to suggest two possible solutions. You could refund the extra money I paid for the sea view, or you could offer "
        "me a free weekend at your hotel next season. I hope you will also check your rooms more carefully in the future.\n\n"
        "I look forward to hearing from you soon.\n@@\nYours faithfully,\nPeter Novak",
        slika="glava e-sporočila z naslovom customer.service@sunshinehotel.com in zadevo Complaint."),
]
