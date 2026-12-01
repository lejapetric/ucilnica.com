# Angleščina, poklicna matura, jesenski rok 2025 (P252-A221-1-1/2/3), rešitve po navodilih za ocenjevanje P252-A221-1-4.
# Izhodiščnih besedil in posnetkov ne objavljamo; razlage so naše.
LETO, ROK, DATUM = 2025, "jesenski", "sreda, 27. avgust 2025"
_R = "https://www.ric.si/mma/"
RIC = {1: _R + "P252-A221-1-1.pdf/2026040909045229/?m=1775718292", 2: _R + "P252-A221-1-2.pdf/2026040909045269/?m=1775718292",
       3: _R + "P252-A221-1-3.pdf/2026040909045296/?m=1775718292", "ocenjevanje": _R + "P252-A221-1-4.pdf/2026040909070405/?m=1775718424"}

VIRI = {
    "Five foods you eat everyday could disappear because of climate change": (
        "Prirejeno po: www.greenqueen.com",
        "Članek o petih živilih (čokolada, banane, riž, kava, krompir), ki jih ogrožajo podnebne spremembe. V besedilu je sedem vrzeli (1–7)."),
    "Living with the urban fox": (
        "Prirejeno po: Susy Smith, Country Living (UK), april 2021",
        "Osebni zapis avtorice, ki živi v mestu s predrznimi lisicami: kraja čevljev, škoda na vrtu, nočni zvoki, opazovanje lisic in razlike med mestnimi in podeželskimi lisicami."),
    "London’s best cinemas": (
        "Prirejeno po: Time Out London, november 2015",
        "Kratke predstavitve desetih londonskih kinematografov (A–J), od luksuznih do poceni in od umetniških do zabavnih."),
}

BRANJE = [
    N("mc", "Five foods you eat everyday could disappear because of climate change",
      "Za vsako vrzel v besedilu obkrožite črko pred besedo ali besedno zvezo, ki ustreza. Možna je le ena rešitev.", [
          ("Some crops could be wiped out completely while others will become scarce and __1__.", ["economical", "commercial", "plentiful", "expensive"], "D",
           "Kar postane redko (scarce), postane drago; plentiful pomeni nasprotno."),
          ("Currently, over 50% of the world’s chocolate is __2__ from two countries.", ["started", "originated", "sourced", "exchanged"], "C",
           "»be sourced from« = pridobivati iz; originate ne tvori trpnika."),
          ("… __3__ cacao beans is becoming increasingly difficult.", ["shrinking", "developing", "growing", "expanding"], "C", "Gojiti rastline = grow."),
          ("… bananas could be __4__ by adverse climate conditions in 10 countries by 2050.", ["eliminated", "disposed of", "discarded", "lost"], "A",
           "Podnebje bi jih lahko »izločilo« (eliminated); disposed of in discarded pomenita zavreči."),
          ("… will make water and land __5__ scarce …", ["goods", "resources", "pollution", "shortage"], "B", "»water and land resources« – naravni viri."),
          ("… popular coffee species are __6__ threat …", ["at", "under", "from", "of"], "B", "Stalna zveza »under threat«."),
          ("… rising temperatures accompanying sea levels __7__ potato farmers to move to higher altitudes …", ["discouraging", "pulling", "dragging", "pushing"], "D",
           "»push someone to do something« = prisiliti; kmetje se morajo umikati višje."),
      ], ("… they will soon have a daily __0__ on our lives …", "A impact")),
    N("sa", "Living with the urban fox", "Odgovore napišite v angleškem jeziku na črte pod vprašanji.", [
        ("Why was the author upset about the missing trainers?", "They were expensive (designer shoes).", "»outrageously priced designer brands«."),
        ("Who did the author blame for the missing trainers?", "Her daughter.", "»How could you be so careless?« je vprašala hčer, ki je izgubila superge."),
        ("What do people do to attract foxes?", "Feed them.", "»encouraged in part by people who … feed them«."),
        ("What item in the author’s garden have foxes damaged?", "The (garden) hose.", "Lisice so pregrizle vrtno cev."),
        ("What behaviour of foxes is the author spooked by?", "Screaming / barking at night.", "»A vixen’s scream … one of the eeriest sounds«."),
        ("Which of the foxes’ skills is the author impressed by?", "Climbing / scaling walls.", "»marvel at the ease with which they scale the six-foot-high walls«."),
        ("What were the foxes doing during the author’s favourite sighting?", "Fighting / hissing and spitting.", "»having some sort of altercation«."),
        ("Who are urban foxes developing a resemblance to?", "(Domesticated) dogs.", "»becoming more like the domesticated dog«."),
        ("What don’t urban foxes need to be able to do anymore?", "Hunt / catch live prey.", "Hrano dobijo v mestu."),
        ("Which facial feature of urban foxes has changed compared to their country cousins?", "The (shorter) snout.", "Možgani niso del obraza, zato »brains« ni pravilno."),
    ], ("What was the first item to disappear?", "a gardening shoe")),
    N("match", "London’s best cinemas",
      "Vprašanja (18–25) povežite z opisi kinematografov (A–J). Vsak opis lahko izberete samo enkrat. Ena možnost je odveč. Which cinema is best …", [
          ("for a date?", "C", "Electric Cinema ima v prvi vrsti dvojne postelje »perfect for hand-holders«."),
          ("for a fancy night out?", "D", "Everyman ima »plush seats, posh food« in dobi »the luxury crown«."),
          ("for blockbusters?", "F", "Imax: »If you like your megahits big and noisy«."),
          ("for fun?", "H", "Prince Charles: petje s filmom, pižama zabave."),
          ("for movie buffs?", "B", "BFI Southbank je »movie heaven for film lovers«."),
          ("for one-off events?", "J", "Secret Cinema pripravlja velike enkratne doživljajske prireditve."),
          ("for snacks?", "E", "Genesis: »a treat if you want to fill your face«."),
          ("on a budget?", "G", "PeckhamPlex: vstopnice po 4,99 £."),
      ], ("overall?", "A")),
]

POSLUSANJE = [
    N("ltf", "Are naps actually good for us?", "Ob poslušanju besedila označite, ali so spodnje trditve resnične (T) ali napačne (F).", [
        ("Monophasic sleep is how most people sleep during the night.", "T", "»a single bout of sleep at night« je enofazno spanje."),
        ("If you have a big lunch, your productivity will decrease for the rest of the day.", "F", "Popoldanski padec budnosti ni posledica kosila, je vgrajen."),
        ("There is a significant drop in the brain alertness after 1 pm.", "T", "Med 13. in 16. uro."),
        ("People should take two short naps in the afternoon.", "F", "Dvofazno spanje pomeni en kratek popoldanski dremež."),
        ("Napping is a consequence of snacking between meals.", "F", "Prigrizek je le primerjava: dolg dremež je kot prigrizek pred glavnim obrokom."),
        ("Avoid napping if you are having difficulties falling asleep at night.", "T", "»the best advice is not to nap during the day«."),
        ("It is advised to take a 20-minute long nap after 5 pm.", "F", "Dremež naj bo zgodaj čez dan; pozni dremeži zmanjšajo zaspanost zvečer."),
    ], ("People usually sleep less than 9 hours per night.", "F"), uvod="Poslušali boste besedilo o prednostih in slabostih dremanja."),
    N("lsa", "Mary Seacole", "Ob poslušanju besedila odgovorite na spodnja vprašanja s kratkimi odgovori.", [
        ("Which country did Jamaica belong to in Mary’s time?", "(Great) Britain.", "Jamajka je bila britanska kolonija; odgovor »British colony« ne pove države."),
        ("Which Mary’s relative was of Scottish descent?", "Her father (James Grant).", "»a Scottish army officer called James Grant«."),
        ("How many siblings did Mary have?", "Two.", "Sestro Louiso in polbrata Edwarda."),
        ("Who did Mary try to heal as a child?", "Her dolls.", "Pazi na zapis: »dols« ima drug pomen."),
        ("Name one condition the Blundell Hall hotel guests suffered from.", "Yellow fever.", ""),
        ("Who helped Mary get her education?", "A wealthy woman.", "Bila ji je »a bit like a grandmother«, a ni bila njena babica."),
        ("Why did Mary go to Britain for the second time?", "For business (selling Caribbean products).", "Prodajala je karibske vložnine."),
        ("What did Mary’s husband do for a living?", "He was a merchant.", "»a white English merchant«; skupaj sta odprla trgovino."),
    ], ("What was Mary Seacole’s maiden surname?", "Grant."), uvod="Poslušali boste besedilo o življenju Jamajčanke Mary Seacole."),
]

PISANJE = [
    PIS("A", "Krajši pisni sestavek",
        "V okviru mednarodne izmenjave Erasmus+ bodo vašo šolo obiskali vrstniki iz različnih držav in nekaj dni sodelovali pri praktičnem usposabljanju. "
        "Zanima jih, kakšna so tipična oblačila zaposlenih na delovnem mestu, kjer vas bodo spremljali. Sestavek začnite z: In my profession, most people wear …\n\n"
        "Možnosti: 1. casual clothes, 2. a lab coat, 3. overalls, 4. smart clothes, 5. a uniform.",
        ["izberite eno od možnosti,", "navedite in utemeljite dva razloga, zakaj je ta vrsta oblačil najbolj primerna v poklicu, za katerega se usposabljate."],
        "50–70", 10, "Ena vrsta oblačil in dva utemeljena razloga, povezana s poklicem; 50–70 besed.",
        ["## Načrt", ("Poklic in oblačila", "In my profession (nurse, mechanic …), most people wear …"), ("Razlog 1", "varnost, higiena"),
         ("Razlog 2", "prepoznavnost, udobje"), ("Nasvet obiskovalcem", "So please bring …")],
        "In my profession, most people wear overalls. I am training to be a car mechanic, and overalls protect our clothes from oil and dirt, "
        "which are everywhere in a workshop. They are also safer than ordinary clothes, because they have no loose parts that could get caught "
        "in a machine. So when you visit us, please bring old trousers and strong shoes.",
        slika="ilustracija ljudi različnih poklicev v delovnih oblačilih."),
    PIS("B", "Prosti pisni sestavek",
        "Izberite enega izmed naslovov (1 ali 2). Izbrani naslov in sestavek napišite na ustrezno stran.\n\n"
        "1. The pros and cons of social media\n2. Gratitude is the best attitude\n\nWrite a composition of about 150–180 words.",
        [], "150–180", 20,
        "Sestavek z izbranim naslovom: uvod, razvite misli s primeri in utemeljitvami, sklep z lastnim stališčem; 150–180 besed.",
        ["## Zgradba", ("Naslov", "Prepiši izbrani naslov."), ("Uvod", "Predstavi temo in napovej, o čem boš pisal."),
         ("Jedro: 2–3 odstavki", "Pri »pros and cons« en odstavek prednosti, en slabosti; vsako misel podpri s primerom."),
         ("Sklep", "Tvoje mnenje: Overall, I believe …")],
        "# The pros and cons of social media\n\n"
        "Social media has become part of almost everyone’s life, especially for young people. However, it has both advantages and disadvantages.\n\n"
        "On the positive side, social networks help us stay in touch with friends and relatives who live far away. They are also a quick source of "
        "news and ideas, and many small businesses use them to find new customers. In addition, people with unusual hobbies can easily find others "
        "who share their interests.\n\n"
        "On the other hand, social media can be very time-consuming. Many teenagers spend hours scrolling instead of studying, sleeping or doing sport. "
        "Another problem is that people usually post only the best moments of their lives, so others may feel that their own life is boring or unsuccessful. "
        "Finally, false information spreads very fast online.\n\n"
        "Overall, I believe social media is a useful tool if we use it wisely. We should limit the time we spend online and remember that real "
        "friendships are built face to face."),
]
