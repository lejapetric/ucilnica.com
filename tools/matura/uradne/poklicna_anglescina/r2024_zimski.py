# Angleščina, poklicna matura, zimski rok 2024 (februar 2025; P243-A221-1-1/2/3), rešitve po navodilih za ocenjevanje P243-A221-1-4.
# Izhodiščnih besedil in posnetkov ne objavljamo; razlage so naše.
LETO, ROK, DATUM = 2024, "zimski", "četrtek, 6. februar 2025"
_R = "https://www.ric.si/mma/"
RIC = {1: _R + "P243-A221-1-1.pdf/2025040611132890/?m=1743930808", 2: _R + "P243-A221-1-2.pdf/2025040611132806/?m=1743930808",
       3: _R + "P243-A221-1-3.pdf/2025040611132920/?m=1743930809", "ocenjevanje": _R + "P243-A221-1-4.pdf/2025040611132835/?m=1743930808"}

VIRI = {
    "How broken is James Bond’s body?": (
        "Prirejeno po: Stephen Kelly, BBC Science Focus, 8. september 2021",
        "Šaljiv »zdravniški pregled« Jamesa Bonda z zdravnikom Carlom Heneghanom: poškodbe glave, alkohol, spolno prenosljive bolezni in strelne rane. V besedilu je devet vrzeli (1–9)."),
    "Olive Morris": (
        "Prirejeno po: Angelina Osborne, BBC History Magazine, november 2020",
        "Življenjepis temnopolte aktivistke Olive Morris (1952–79), ki se je v Brixtonu borila proti rasizmu in policijskemu nasilju. V besedilu je osem vrzeli (10–17) za dele povedi."),
    "A fantastic place to stay": (
        "Prirejeno po ocenah gostov na www.tripadvisor.com",
        "Pet kratkih ocen hotelov (A–E): A Great choice and location, B Outstanding hotel with the best services, C Lovely staff, lovely place, D Jungle paradise, E Amazing experience."),
}

BRANJE = [
    N("mc", "How broken is James Bond’s body?", "Obkrožite črko pred besedo, ki pravilno dopolnjuje vrzel v besedilu. Možna je le ena rešitev.", [
        ("… surely a __1__ of dodging bullets, fighting villains … cannot be good for you?", ["lifelength", "lifespan", "lifetime", "lifework"], "C",
         "»a lifetime of« = vse življenje nečesa; lifespan je dolžina življenja."),
        ("… to sit Bond down for his __2__.", ["check-in", "check-over", "check-out", "check-up"], "D", "Zdravniški pregled je »check-up«."),
        ("Bond has been knocked unconscious … 14 times __3__ his career.", ["amid", "overall", "through", "throughout"], "D", "»throughout his career« = v vsej karieri."),
        ("“These are serious head traumas that will __4__ brain function.”", ["affect", "detect", "effect", "protect"], "A", "Glagol »affect« (vplivati); effect je samostalnik."),
        ("… Bond was observed drinking 109 times, __5__ 4.5 drinks per movie.", ["adding", "averaging", "measuring", "totalling"], "B", "Povprečno 4,5 pijače na film: »averaging«."),
        ("… pause a romantic scene to __6__ … protection?", ["set out", "sort out", "spread out", "start out"], "B", "»sort out« = urediti, poskrbeti za."),
        ("… and if left __7__ that inflammation could give him a heightened risk …", ["unchecked", "uncontrolled", "untouched", "untreated"], "D", "Bolezen, ki je ne zdravimo: »left untreated«."),
        ("“If a bullet misses all the major organs and arteries, you can __8__ it.”", ["endure", "outlive", "recover", "survive"], "D", "»survive« ima neposredni predmet (survive it); recover zahteva from."),
        ("“… that would resuscitate him and he would __9__.”", ["recover", "relapse", "renew", "restore"], "A", "Okreval bi (recover); relapse pomeni ponovno zbolel."),
    ], ("… it’s time for James Bond to make an __0__ with a doctor.", "C appointment")),
    N("gaps", "Olive Morris", "Dele povedi (A–K) razporedite na ustrezna mesta (10–17) v besedilu. Dve možnosti sta odveč.", [
        ("Discrimination in housing, employment and policing was __10__ on their lives.", "H", "»having a destructive impact on« – za »was« sledi oblika na -ing in predlog »on«."),
        ("Black organisations __11__ these injustices began to emerge …", "K", "»promoting collective action against these injustices«."),
        ("Aged 17, while __12__ of Desmond’s …", "G", "»while hanging out with friends outside of Desmond’s« (restavracija)."),
        ("She was charged with __13__ and engaging in threatening behaviour …", "A", "Obtožba: »assaulting a police officer«."),
        ("… joining the British Black Panther Party Youth League and __14__ physically and intellectually …", "I", "»learning to arm herself physically and intellectually«."),
        ("… the dual oppressions of being Black and female, __15__ and the Organisation of Women of Asian and African Descent.", "C", "»co-founding the Brixton Black Women’s Group and …«."),
        ("… bringing together Black and Asian women …, __16__ their own study and self-help groups.", "E", "»encouraging them to set up their own … groups«."),
        ("… before __17__ work back in Brixton.", "D", "»before continuing her campaigning work«."),
    ], (None, "Primer 0: F (finding themselves the victims)"),
      deli={"A": "assaulting a police officer", "B": "chanting anti-racism slogans", "C": "co-founding the Brixton Black Women’s Group",
            "D": "continuing her campaigning", "E": "encouraging them to set up", "F": "finding themselves the victims",
            "G": "hanging out with friends outside", "H": "having a destructive impact", "I": "learning to arm herself",
            "J": "organizing protests and marches", "K": "promoting collective action against"}),
    N("match", "A fantastic place to stay", "Povežite vprašanja (18–25) z opisi nastanitev (A–E). Isti opis je lahko povezan z več vprašanji. Which text mentions:", [
        ("a friendly suggestion to the hotel by a guest?", "D", "Gost predlaga, naj bazen zapirajo pozneje kot ob 19.00."),
        ("a hotel that is expanding?", "E", "Gradijo nove vile (»renovations and extensions«)."),
        ("a guest who may be changing their initial plan?", "C", "»Might even extend my stay another 1 or 2 weeks.«"),
        ("a guest who did not get the specific room they wanted at first?", "C", "Kadilske sobe ob prihodu ni bilo, dobili so jo naslednji dan."),
        ("a guest who had made a partial payment for their room well in advance?", "D", "»I paid the deposit on the room in October«."),
        ("a free ride from the hotel to the city centre?", "E", "»a free shuttle runs hourly«. V A so avtobusi, a ne piše, da so brezplačni."),
        ("a few maintenance issues with the hotel room?", "A", "Pokvarjena balkonska vrata, senčila in odtok."),
        ("guests who did not have to wait long for their transport to the hotel?", "A", "»Promptly collected on our late-night arrival«."),
    ], ("employees doing something extra special for their guests?", "B")),
]

POSLUSANJE = [
    N("ltf", "A West African philosophy of calm", "Ob poslušanju besedila označite, ali so spodnje trditve resnične (T) ali napačne (F).", [
        ("The term ‘itutu’ refers to a hurried and anxious approach to life.", "F", "Itutu pomeni »unhurried, composed, assured and unflappable«."),
        ("‘Itutu’ is an unchangeable trait a person is born with.", "F", "Ni prirojena: »a quality that could be cultivated«."),
        ("Believing that you can control external circumstances results in anger.", "T", "Jeza izvira iz prepričanja, da imamo več nadzora, kot ga res imamo."),
        ("Challenging situations provoke the same emotions in people with ‘itutu’.", "T", "Človek z itutu je lahko enako žalosten, a sprejme, da se težavam ni mogel izogniti."),
        ("‘Àṣẹ’ means that individuals can change their destiny through their actions.", "F", "Àṣẹ (usoda) ne more spremeniti nobena človeška volja."),
        ("Rachidi Bissiriou is a distinguished Yoruba philosopher focusing on ‘itutu’.", "F", "Bissiriou je fotograf."),
        ("In Yoruba culture, being calm and peaceful is considered unproductive.", "F", "Ravno nasprotno: razburjenost je »horribly unfashionable«."),
    ], ("The Yoruba people are primarily concentrated in a single country, Nigeria.", "F"), uvod="Poslušali boste besedilo o odnosu Afričanov do življenja."),
    N("lgf", "How green is your favorite superhero?",
      "Ob poslušanju dopolnite povzetek z manjkajočimi besedami. Na vsako črto napišite samo eno besedo ali številko. (Povzetek je v uradni poli; tu so le stavki z vrzelmi.)", [
          ("For the average American this is around (8) ___ kg per year.", "20,000", "»about 20,000 kg«; pazi, 44,000 so funti."),
          ("Superman gets his energy from the (9) ___, so his is zero.", "Sun", "»entirely solar powered«."),
          ("Jessica Jones’s carbon footprint is likely (10) ___ average.", "below", "»slightly below the average«; zapis »bellow« ima drug pomen."),
          ("… he exceeds the average due to his extensive use of (11) ___.", "technology / tech", ""),
          ("The Flash’s lightning speed requires a huge number of (12) ___.", "calories", ""),
          ("While determining one’s own carbon footprint is (13) ___ …", "depressing", ""),
          ("… estimating Batman’s is (14) ___.", "hilarious", ""),
          ("… this is how you can (15) ___ people into learning.", "trick", "»a way of tricking people into learning«; RIC sprejme tudi lure, get, pull."),
      ], ("In 2017, researchers from Stanford University presented a (0) ___ …", "poster"),
      uvod="Poslušali boste besedilo o superjunakih in njihovem ogljičnem odtisu."),
]

PISANJE = [
    PIS("A", "Krajši pisni sestavek",
        "Na vaši šoli bo mednarodno srečanje srednješolcev Student Reporters for the Environment. Najboljši prispevki bodo objavljeni v publikaciji v angleščini. "
        "Sestavek začnite z: The most important environmental issue is …\n\nPodročja: 1. Food waste, 2. Fast fashion waste, 3. Electronic waste (E-waste).",
        ["izberite eno področje, ki ga prikazujejo slike,", "navedite in utemeljite dva razloga, zakaj se vam zdi to področje najbolj pomembno."], "50–70", 10,
        "Eno področje in dva utemeljena razloga, zakaj je najpomembnejše; 50–70 besed.",
        ["## Načrt", ("Izbira", "The most important environmental issue is …"), ("Razlog 1", ""), ("Razlog 2", ""), ("Poziv", "We should …")],
        "The most important environmental issue is fast fashion waste. Firstly, cheap clothes are often worn only a few times and then thrown "
        "away, so huge amounts of textiles end up in landfills. Secondly, producing them uses a lot of water and chemicals, which pollute rivers "
        "in poorer countries. We should buy fewer, better clothes and swap or repair the ones we already have.",
        slika="tri fotografije: zavržena hrana, kup oblačil in odslužene elektronske naprave."),
    PIS("B", "Prosti pisni sestavek",
        "Izberite enega izmed naslovov (1 ali 2). Izbrani naslov in sestavek napišite na ustrezno stran.\n\n"
        "1. What I have learnt from my work experience\n2. Stop wishing, start doing\n\nWrite a composition of about 150–180 words.",
        [], "150–180", 20, "Sestavek z izbranim naslovom: uvod, razvite misli s primeri, sklep; 150–180 besed.",
        ["## Zgradba", ("Naslov", ""), ("Uvod", "Kje in kdaj si opravljal praktično usposabljanje."),
         ("Jedro", "Dve ali tri stvari, ki si se jih naučil, vsaka s konkretnim primerom."), ("Sklep", "Kako ti bo to koristilo.")],
        "# What I have learnt from my work experience\n\n"
        "Last spring I spent four weeks doing work experience in a busy hotel kitchen in Ljubljana. It was hard work, but I learnt more than "
        "I had expected.\n\n"
        "First of all, I learnt how important teamwork is. In a kitchen, everybody depends on everybody else. When one cook is late with the "
        "vegetables, the whole order is late, so we had to communicate all the time and help each other.\n\n"
        "Secondly, I realised that working with real customers is very different from cooking at school. Guests were sometimes impatient, and "
        "the chef taught me to stay calm and concentrate on one task at a time.\n\n"
        "Finally, I learnt to be responsible. I had to arrive on time, follow strict hygiene rules and clean my workplace before leaving. "
        "At first it was tiring, but after a week it became a habit.\n\n"
        "All in all, my work experience showed me that I have chosen the right profession, and I feel much more confident about my future job."),
]
