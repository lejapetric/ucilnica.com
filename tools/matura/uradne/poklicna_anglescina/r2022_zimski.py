# Angleščina, poklicna matura, zimski rok 2022 (februar 2023; P223-A221-1-1/2), rešitve po navodilih za ocenjevanje P223-A221-1-3.
# Stara oblika izpita: izpitna pola 1 bralno razumevanje (30 točk), izpitna pola 2 pisno sporočanje. Izhodiščnih besedil ne objavljamo.
LETO, ROK, DATUM = 2022, "zimski", "torek, 14. februar 2023"
_R = "https://www.ric.si/mma/"
RIC = {1: _R + "P223-A221-1-1.pdf/2023040412413240/?m=1680604892", 2: _R + "P223-A221-1-2.pdf/2023040412413298/?m=1680604892",
       "ocenjevanje": _R + "P223-A221-1-3.pdf/2023040412413206/?m=1680604892"}

VIRI = {
    "How noise affects worker well-being and productivity": (
        "Prirejeno po spletni strani Resonics",
        "Besedilo v devetih odstavkih (A–I) o vplivu hrupa na delovnem mestu: stres, pogovori v bližini, stroški, večopravilnost, slušalke, drža, motivacija in okvara sluha."),
    "A moment that changed me: refusing a place at private school": (
        "Prirejeno po osebnem zapisu v The Guardian",
        "Avtor se spominja, kako je pri desetih letih na razgovoru z ravnateljem zasebne šole Emanuel zavrnil vpis, ker je želel v sosednjo javno šolo Spencer Park. V besedilu je osem vrzeli (8–15) za cele povedi."),
    "The NASA guide to houseplants": (
        "Prirejeno po iD magazine, marec 2019",
        "Članek o NASA-ini raziskavi, ki je pokazala, da sobne rastline čistijo zrak, in o tem, koliko rastlin priporočajo za stanovanje. V besedilu je devet vrzeli (16–24) za posamezne besede."),
    "Table for two": (
        "Prirejeno po zgodbi Lori Peikoff v zbirki True Tales of American Life (ur. Paul Auster), Faber and Faber, 2001",
        "Pripoved o tem, kako sta se avtoričina starša, Deborah in Joseph, spoznala v newyorški restavraciji ob Dickensovem romanu Great Expectations, se izgubila in se znova srečala v Parizu. Sedem pomešanih delov (A–G)."),
}

BRANJE = [
    N("match", "How noise affects worker well-being and productivity",
      "Povežite naslove (1–7) z vsebino posameznih odstavkov (A–I). Za enega od odstavkov naslov ni naveden.", [
          ("No chatting, please!", "B", "Že en pogovor v bližini zmanjša storilnost do 66 %."),
          ("Doing more things at once becomes (even more) difficult", "D", "Večopravilnost: hrup te bolj zmoti in teže se vrneš k nalogi."),
          ("Earbuds can lead to hearing loss", "F", "Ušesne slušalke zvok približajo notranjemu ušesu in poškodujejo dlačice v polžu."),
          ("Even moderate noise can cause harm", "I", "»prolonged exposure to medium noise levels can even lead to hearing damage«."),
          ("Noise can affect our posture", "G", "Delavci v hrupu se bolj sključijo za mizo."),
          ("Noise is expensive", "C", "Hrup Evropo stane 30 milijard funtov na leto."),
          ("Our motivation can suffer", "H", "Manj poskusov reševanja nerešljivih ugank, slabša zbranost. Odstavek E (glasba) ostane brez naslova."),
      ], ("Noise stresses us out", "A")),
    N("gaps", "A moment that changed me: refusing a place at private school",
      "Povedi (A–K) razporedite na ustrezna mesta (8–15) v besedilu. Dve možnosti sta odveč.", [
          ("Mum … had grown up in a school system that very much aped the British one, with smart uniforms, discipline and rote learning. __8__", "H",
           "Mama je cenila britanske šole, zato so ji ob prihodu na Emanuel »zažarele oči«."),
          ("… there were few things worse than to be “a snob”. … a perceived sense of superiority and a lack of social freedom. __9__", "D",
           "Primer »snobovstva«: že zapet zgornji gumb srajce."),
          ("When I sat the exam, my aim was to fail. __10__ Even then I was conflicted, though.", "K", "Namerno je spreminjal odgovore in risal po robovih."),
          ("“I want to go to Spencer Park next door. __11__ This school is for snobs.”", "I", "Tam so vsi njegovi prijatelji in »normalni ljudje«."),
          ("Emanuel held the place open for me and said they’d look at it again when I was 13. __12__", "C", "Pri 13 letih mu je na Spencer Parku šlo dobro, zato je ostal."),
          ("__13__ On our first day, the police had to be called in …", "J", "»a very rough comprehensive« napove pretep na prvi šolski dan."),
          ("… it prepared me for the real world when I left. __14__", "E", "Izkušnja ga je prepričala, da elitizem v šolstvu ni na mestu."),
          ("… I sometimes wonder what life would be like if I’d been able to go on to a better university … __15__ There’s no way of knowing …", "F",
           "Vprašanje, ali bi na boljši šoli uspel ali klonil pod pritiskom."),
      ], (None, "Primer 0: A"),
      deli={"A": "A few weeks earlier, my mum had forced me to take the entrance exam for this ancient private school in the hope I’d earn a scholarship.",
            "B": "I was really trying hard to do everything they’d asked of me.", "C": "By then I was doing well at Spencer Park so I stayed.",
            "D": "Even doing your school shirt up properly might get you labelled a “tbs” (top button snob).",
            "E": "It also left me more convinced that the elitism of grammar schools and selection has no place in our school system.",
            "F": "Would I have flourished with better teachers, resources and more diligent classmates, or would I have wilted under the pressure of being one of the poorer boys?",
            "G": "I definitely gained a better insight into the lives of the rich.",
            "H": "When we first walked into Emanuel her eyes lit up, and I could tell that if I got into this school, it would be a moment of personal triumph for her.",
            "I": "All my friends are going there and it will be full of normal people.", "J": "Spencer Park was a very rough comprehensive.",
            "K": "I deliberately changed some answers, gazed out of the window and doodled in the margins."}),
    N("mc", "The NASA guide to houseplants",
      "Obkrožite črko pred besedo oziroma besedno zvezo, ki pravilno dopolnjuje ustrezno poved v besedilu. Pri vsaki vrzeli je možna le ena rešitev.", [
          ("And even European countries have been quickly __16__ them.", ["catching up with", "getting away with", "looking down on", "putting up with"], "A",
           "Evropa dohiteva Kitajsko in ZDA pri nakupu čistilnikov zraka."),
          ("The result has been a __17__ in allergies and respiratory illnesses.", ["reduction", "regulation", "rise", "risk"], "C", "Bolj onesnažen zrak → porast alergij."),
          ("… follow NASA’s recommendation and __18__ their homes with the right plants instead.", ["settle", "shelter", "stock", "surround"], "C",
           "»stock something with« = opremiti, napolniti z."),
          ("The space agency __19__ comprehensive studies in hermetically sealed environments …", ["combined", "committed", "conducted", "contributed"], "C",
           "Kolokacija »conduct a study«."),
          ("… the study also __20__ that they were highly effective …", ["demonstrated", "objected", "opposed", "protested"], "A", "Raziskava je pokazala (demonstrated)."),
          ("NASA has therefore created a guide to __21__ which plants are effective against specific contaminants.", ["dedicate", "indicate", "involve", "revolve"], "B",
           "Vodnik pokaže (indicate), katere rastline delujejo."),
          ("… one indoor plant per 100 square feet to __22__ a significant improvement in the quality of the air …", ["contain", "obtain", "regain", "remain"], "B",
           "»obtain« = doseči, dobiti."),
          ("Filtering pollutants and __23__ them is also a by-product of the process.", ["loading", "packing", "stacking", "storing"], "D", "Rastline onesnažila shranijo (store)."),
          ("… tomato plants that received daily __24__ of kind words …", ["bases", "doses", "rates", "routines"], "B", "Dnevni »odmerki« prijaznih besed."),
      ], ("Tests __0__ that plants could neutralize contaminants …", "D determined")),
    N("order", "Table for two", "Dele besedila postavite v pravilen vrstni red, tako da vpišete črko odlomka na ustrezno mesto. Del 4 je primer (E).", [
        ("Part 1", "C", "Uvod: kdo sta bila starša leta 1947 in da je oče šel v restavracijo Milky Way."),
        ("Part 2", "B", "Mama prav tako pride v Milky Way z romanom Great Expectations in deli mizo."),
        ("Part 3", "F", "Oče pri mizi izreče »A tragic life for poor dear Pip« – prvo srečanje."),
        ("Part 5", "G", "Po pogovoru (E) oče naslednji dan na podzemni izgubi plašč s knjigo in telefonsko številko."),
        ("Part 6", "D", "Klica ni bilo; poleti oba odpotujeta v Evropo, mama v Pariz."),
        ("Part 7", "A", "V pariški restavraciji ju znova posadijo za isto mizo – in spet zasliši isti stavek."),
    ], ("Part 4", "E")),
]

PISANJE = [
    PIS("A", "Krajši pisni sestavek",
        "Pri pouku angleščine ste se pogovarjali o denarju in načinih varčevanja. Za šolsko glasilo That’s Us v rubriki Business and Finance Section predstavite svoje mnenje. "
        "Izberite najboljši način varčevanja (1. A piggy bank, 2. A savings account, 3. An investment). Sestavek začnite z: In my opinion, the best way of saving money is …",
        ["se odločite, kateri od navedenih načinov varčevanja se vam zdi najboljši,", "navedite in utemeljite dva razloga za svojo odločitev."], "60–70", 10,
        "Ena izbira in dva utemeljena razloga; 60–70 besed.",
        ["## Načrt", ("Izbira", "In my opinion, the best way of saving money is …"), ("Razlog 1", "Razlog in utemeljitev."),
         ("Razlog 2", "Drugi razlog s povezovalcem (Besides …)."), ("Sklep", "Kratka misel na koncu.")],
        "In my opinion, the best way of saving money is a savings account. First of all, my money is safe in the bank, because nobody can steal "
        "it or spend it by accident, as can happen with a piggy bank. Besides, the bank pays interest, so my savings slowly grow. It is not as "
        "risky as an investment, which is why I think it is ideal for young people.",
        slika="tri sličice: hranilnik, bančna knjižica, naložba."),
    PIS("B", "Prosti pisni sestavek",
        "Izberite enega izmed naslovov (1 ali 2). Izbrani naslov in sestavek napišite na ustrezno stran.\n\n"
        "1. Strengths and weaknesses of online friendships\n2. Sports is not about competitiveness; it is about participation and cooperation\n\n"
        "Write a composition of about 160–180 words.",
        [], "160–180", 20, "Sestavek z izbranim naslovom: uvod, razvite misli s primeri, sklep; 160–180 besed.",
        ["## Zgradba", ("Naslov", "Izbrani naslov prepiši."), ("Uvod", "Kako pogosta so spletna prijateljstva."),
         ("Jedro", "En odstavek prednosti, en odstavek slabosti, vsak s primerom."), ("Sklep", "Lastno stališče.")],
        "# Strengths and weaknesses of online friendships\n\n"
        "Today many young people have friends they have never met in person. They chat with them every day on social networks or play "
        "games together. But can such friendships be as good as real ones?\n\n"
        "Online friendships certainly have some strengths. The internet allows us to meet people from all over the world who share our "
        "interests, even if nobody in our town does. Shy people often find it easier to talk about their feelings in writing."
        "\n\n"
        "On the other hand, there are also weaknesses. We can never be completely sure who the person on the other side really is, and "
        "some people lie about their age or intentions. An online friend cannot give you a hug when you are sad or help you move house. "
        "If we spend too much time online, we may also neglect the people around us.\n\n"
        "In conclusion, online friendships can be valuable, but they should not replace face-to-face ones. The best solution is to "
        "enjoy both and to stay careful online."),
]
