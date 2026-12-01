# Angleščina, poklicna matura, spomladanski rok 2025 (P251-A221-1-1/2/3), rešitve po navodilih za ocenjevanje P251-A221-1-4.
# Izhodiščnih besedil in posnetkov ne objavljamo; razlage so naše.
LETO, ROK, DATUM = 2025, "spomladanski", "sobota, 31. maj 2025"
_R = "https://www.ric.si/mma/"
RIC = {1: _R + "P251-A221-1-1.pdf/2025101007152118/?m=1760073321", 2: _R + "P251-A221-1-2.pdf/2025101007172162/?m=1760073441",
       3: _R + "P251-A221-1-3.pdf/2025101010132141/?m=1760084001", "ocenjevanje": _R + "P251-A221-1-4.pdf/2025101007152145/?m=1760073321"}

VIRI = {
    "10 of the world's most entertaining New Year's customs": (
        "Prirejeno po: www.mentalfloss.com",
        "Kratki odstavki o novoletnih običajih v desetih državah ali pokrajinah: Brazilija, Danska, Španija, Sibirija, Čile, Estonija, Južna Afrika, Tajska, Ekvador, Avstralija."),
    "How realistic is Batman?": (
        "Prirejeno po: Stephen Kelly, BBC Science Focus",
        "Poljudnoznanstveni članek, v katerem nevroznanstvenik E. Paul Zehr presoja, ali bi bil Batman lahko resničen: telesna pripravljenost, poškodbe, spanje in dvojna identiteta. V besedilu je deset vrzeli (9–18)."),
    "Tree of the week: a horse chestnut that witnessed the fall and rise of East London": (
        "Prirejeno po članku v časniku The Guardian",
        "Zapis v sedmih odstavkih (A–G) o stari divji kostanji pred postajo Bow Road v vzhodnem Londonu in o tem, kaj pomeni domačinki Karen Bollan."),
}


BRANJE = [
    N("match", "10 of the world's most entertaining New Year's customs",
      "Povežite trditve o praznovanjih z vsebino posameznih odstavkov tako, da zapišete ime države ali področja, ki ustreza trditvi. Ena možnost je odveč. (Brazil, Denmark, Spain, Siberia, Chile, Estonia, South Africa, Thailand, Ecuador, Australia)", [
          ("Fire is a symbol of future possibilities in this country:", "Ecuador", "Ob polnoči zažgejo lutke, da pozabijo preteklost in začnejo na novo."),
          ("Some residents of this territory submerge into a new year:", "Siberia", "Potapljači postavijo smreko na dno zamrznjenega jezera."),
          ("People of this country do not wear blue outfits for the New Year's Eve celebrations:", "Brazil", "Brazilci se oblečejo v belo (»all-white attire«)."),
          ("This country celebrates entering the new year twice in one night:", "Australia", "Ognjemet ob 21. uri za otroke in glavni ob polnoči."),
          ("People of this country are not concerned about their weight when celebrating the beginning of a new year:", "Estonia", "Namesto diete na novoletni dan jedo sedemkrat."),
          ("People here like to include animals in their celebrations:", "Thailand", "Pri vodnih bojih Songkran uporabljajo tudi slone."),
          ("In this part of the world, people view destroying their tableware as a gesture of admiration:", "Denmark", "Razbito posodo mečejo na vrata prijateljev: več črepinj, bolj priljubljena družina."),
          ("People of this country celebrate their holiday with the departed:", "Chile", "V Talci praznujejo na pokopališču."),
      ], ("The amount of luck in the upcoming year depends on one's ability to put a lot of fruit in one's mouth:", "Spain")),
    N("mc", "How realistic is Batman?", "Obkrožite črko pred besedo, ki pravilno dopolnjuje ustrezno poved v besedilu. (Povedi z vrzelmi so v uradni poli; tu so le kratki odlomki.)", [
        ("“But it’s impossible to be a __9__ of all those things.”", ["expert", "genius", "master", "professional"], "C", "Stalna zveza »a master of« (mojster v nečem)."),
        ("… he would need to eat at least 4,000 calories a day to __10__ it.", ["provide", "continue", "maintain", "preserve"], "C",
         "Telesno pripravljenost je treba ohranjati (maintain); RIC sprejme tudi D preserve."),
        ("… without the __11__ motor skills that would lead to him accidentally killing someone.", ["ruined", "spoiled", "adjusted", "compromised"], "D",
         "»compromised« = oslabljen, okrnjen; ruined in spoiled sta premočna in ne sodita k »skills«."),
        ("It won’t be the Joker who eventually __12__ Batman, but his gruelling collection of injuries.", ["takes after", "takes down", "takes on", "takes over"], "B",
         "»take down« = premagati; take after = biti podoben, take on = prevzeti, take over = prevzeti nadzor."),
        ("“You’ve got someone who is __13__ picking up knocks from fighting.”", ["cheerfully", "carelessly", "constantly", "confidently"], "C", "Poškodbe dobiva nenehno."),
        ("But __14__ his suit would protect him?", ["definitely", "evidently", "positively", "surely"], "D", "»But surely …?« izraža začudeno vprašanje, ki pričakuje pritrditev."),
        ("“Folks who are habitually sleep-deprived suffer from a __15__ of cognitive flexibility.”", ["boost", "downturn", "reduction", "subtraction"], "C",
         "Pomanjkanje spanja zmanjša miselno prožnost (reduction of)."),
        ("Being Batman involves more than just __16__ mentally ill people …", ["knocking", "punching", "slamming", "smashing"], "B", "Batman se pretepa: »punching« (udarjati s pestjo) ljudi."),
        ("This is difficult not only from a __17__ perspective, but also a neuroscientific one.", ["balanced", "global", "long-term", "practical"], "D",
         "Skrivanje identitete je težko praktično in nevroznanstveno."),
        ("His sleep-__18__ schedule …", ["deprived", "desperate", "disadvantaged", "disturbed"], "A", "Zloženka »sleep-deprived« (neprespan)."),
    ], ("He does not possess super strength, __0__ can he fly …", "D nor")),
    N("def", "Tree of the week: a horse chestnut that witnessed the fall and rise of East London",
      "V označenih odstavkih poiščite ustrezne besede za spodnje definicije oziroma sopomenke. Na vsako črto zapišite eno besedo.", [
          ("brought up (Paragraph A)", "raised", "»where they were born and raised«; oblika mora biti deležnik (raised, ne raise)."),
          ("perhaps (Paragraph B)", "possibly", "»possibly 150 – 200 years«."),
          ("having the same status, rights, or opportunities (Paragraph C)", "equal", "»become more equal«."),
          ("criteria (Paragraph D)", "standards", "»By east London standards«; množina kot criteria."),
          ("enchanted (Paragraph E)", "captivated", "»captivated by the tree’s beauty«."),
          ("heritage (Paragraph F)", "tradition", "»the sentimental heft of the tradition«."),
          ("substituted (Paragraph G)", "replaced", "»her tree could never be replaced«."),
      ], ("to a strikingly large extent; greatly (Paragraph A)", "dramatically")),
]

POSLUSANJE = [
    N("lsa", "Would we miss snails if they suddenly disappeared?", "Ob poslušanju besedila odgovorite na spodnja vprašanja s kratkimi odgovori.", [
        ("Which clues lead them to the snails?", "Hole-filled leaves (and snail poo).", "Samo »leaves« ni dovolj natančno: listi so napol pojedeni."),
        ("Which type of snail does Imogen find while rummaging around?", "The common garden snail (Cornu aspersum).", "Samo »snail« ni dovolj natančno."),
        ("Why is this species widespread?", "It is adaptable (to warm and cold climates).", "Prilagodi se skrajnim temperaturam; sprejemljivo je tudi, da so ga jedli. »Adaptive« ima drug pomen."),
        ("What do garden snails eat in autumn?", "Decaying plant material / dead leaves.", ""),
        ("What sort of recycling are snails credited with?", "Nutrient recycling.", "»ecosystem points for nutrient recycling«."),
        ("What does Imogen think of larvae feeding on the living snail?", "It’s gruesome.", "»It’s a bit gruesome.« Velja vsak odgovor, da se ji to gnusi."),
    ], ("What do gardeners ask Imogen all the time?", "How to get rid of snails."), uvod="Poslušali boste del intervjuja z raziskovalko Imogen Cavadino."),
    N("lgf", "The science of snowflakes",
      "Ob poslušanju dopolnite povedi z manjkajočimi besedami iz predvajanega besedila. Na posamezni črti je lahko največ ena beseda. (Celoten povzetek je v uradni poli.)", [
          ("It forms in the clouds when water vapor meets dust or (7) ___.", "pollen", ""),
          ("These form the (8) ___ which depend on varying temperatures and humidity.", "branches", ""),
          ("Each snowflake takes a distinct (9) ___ when falling down through the clouds.", "route / journey / shape", "»Each one takes a very slightly different route«."),
          ("In 1611, (10) ___ Johannes Kepler pondered the hexagonal pattern …", "mathematician", ""),
          ("… theorizing its efficiency of (11) ___ usage.", "space", "»the most efficient use of space«."),
          ("It took 400 years for his theory to be (12) ___.", "proven", "Posnetek pravi »proven«; »proved« RIC ne prizna."),
          ("… the hexagon results from the (13) ___ between hydrogen atoms in a water molecule.", "angle", "Kot približno 105°."),
          ("There are a (14) ___ of snowflake photographers in the world.", "handful", "»there are just a handful in the world«."),
          ("Wilson Bentley’s photos of (15) ___ snowflakes …", "stunning", ""),
      ], ("What is a snowflake or snow (0) ___?", "crystal"), uvod="Poslušali boste besedilo o snežinkah."),
]

PISANJE = [
    PIS("A", "Krajši pisni sestavek",
        "Vodstvo šole vas je povabilo v skupino, ki izbira eno od predlaganih šolskih novosti. Svoje mnenje predstavite v spletnem forumu. "
        "Sestavek začnite z: The best option for our students would be …\n\nMožnosti: 1. An outdoor classroom, 2. A meditation garden, 3. A cutting-edge ICT lab.",
        ["se odločite za eno od navedenih možnosti in", "navedite in utemeljite dva razloga, zakaj se vam zdi vaš predlog koristen za dijake."], "50–70", 10,
        "Ena možnost in dva utemeljena razloga, zakaj koristi dijakom; 50–70 besed.",
        ["## Načrt", ("Izbira", "The best option for our students would be …"), ("Razlog 1 + zakaj", ""), ("Razlog 2 + zakaj", ""), ("Zaključek", "")],
        "The best option for our students would be an outdoor classroom. Firstly, learning in fresh air helps students concentrate, because "
        "classrooms are often stuffy and noisy. Secondly, some subjects, such as biology and art, are much more interesting when we can observe "
        "nature directly instead of looking at pictures. I am sure that students would look forward to these lessons.",
        slika="tri ilustracije (učilnica na prostem, vrt za meditacijo, sodobna računalniška učilnica) in okno spletnega foruma."),
    PIS("B", "Prosti pisni sestavek",
        "Izberite enega izmed naslovov (1 ali 2). Izbrani naslov in sestavek napišite na ustrezno stran.\n\n"
        "1. Stopping pollution is the best solution\n2. The opportunities of my profession\n\nWrite a composition of about 150–180 words.",
        [], "150–180", 20, "Sestavek z izbranim naslovom: uvod, razvite misli s primeri in utemeljitvami, sklep; 150–180 besed.",
        ["## Zgradba", ("Naslov", ""), ("Uvod", "Predstavi poklic ali problem."), ("Jedro", "Dve ali tri priložnosti (ali rešitve), vsaka s primerom."),
         ("Sklep", "Kaj to pomeni zate.")],
        "# The opportunities of my profession\n\n"
        "I am training to become an electrician, and I believe this profession offers many opportunities for young people.\n\n"
        "First of all, electricians are needed everywhere. Every new house, school or factory needs electrical installations, so it is easy to "
        "find a job, both in Slovenia and abroad. Many of my older friends were offered work even before they finished school.\n\n"
        "Secondly, the profession is changing quickly. Solar panels, electric car chargers and smart homes are becoming more and more popular, "
        "and companies are looking for workers who understand modern technology. If I keep learning, I can specialise in renewable energy, "
        "which is also good for the environment.\n\n"
        "Finally, after a few years of experience, I could start my own business. Being self-employed would allow me to organise my own time "
        "and earn more money.\n\n"
        "To sum up, my profession is not only well paid, but also useful and full of possibilities. I am looking forward to my first real job."),
]
