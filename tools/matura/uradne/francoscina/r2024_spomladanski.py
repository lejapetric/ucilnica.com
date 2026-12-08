# Francoščina, spomladanski rok 2024 (M241-261-1-1/2/3 osnovna, M241-262-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M241-261-1-4; razlage so naše.
LETO, ROK = 2024, "spomladanski"
DATUM = "ponedeljek, 10. junij 2024"
RIC = {
    "OR": {1: "https://www.ric.si/mma/M241-261-1-1.pdf/2024100320245941/?m=1727979899", 2: "https://www.ric.si/mma/M241-261-1-2.pdf/2024100320221763/?m=1727979737", 3: "https://www.ric.si/mma/M241-261-1-3.pdf/2024100320221713/?m=1727979737"},
    "VR": {1: "https://www.ric.si/mma/M241-262-1-1.pdf/2024100320221731/?m=1727979737", 2: "https://www.ric.si/mma/M241-262-1-2.pdf/2024100320221750/?m=1727979737", 3: "https://www.ric.si/mma/M241-262-1-3.pdf/2024100320221767/?m=1727979737"},
    "ocenjevanje": "https://www.ric.si/mma/M241-261-1-4.pdf/2024100320221755/?m=1727979737",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2024100812005750",
}
TOCKE = {("OR", 1): 46, ("OR", 2): 18, ("OR", 3): 38, ("VR", 1): 42, ("VR", 2): 18, ("VR", 3): 38}

VIRI = {
    "Juliette Gréco, «Jolie Môme» à la voix extraordinaire": ("D’après: dna.fr, 2020",
        "Članek ob smrti šansonjerke Juliette Gréco: otroštvo v Montpellieru, baletna šola, odporniško gibanje, Saint-Germain-des-Prés, šansoni in filmi."),
    "Guillaume Martin: cycliste professionnel philosophe": ("D’après: philomag.com, 2020",
        "Intervju s profesionalnim kolesarjem in filozofom Guillaumom Martinom; vprašanja je treba povezati z odgovori (dva sta odveč)."),
    "Une forêt laboratoire pour étudier le changement climatique": ("D’après: 1jour1actu.com, 2020",
        "Članek o hrastovem gozdu na jugu Francije, kjer znanstveniki pod streho posnemajo sušo. Najprej besedotvorje, nato izbirne vrzeli."),
    "Une chambre rien qu’à moi": ("D’après: Okapi No962", "Pismo štirinajstletnice, ki si sobo deli s sestro, in odgovor svetovalke. Glagoli v oklepajih (brez preteklih časov)."),
    "Chasse au gaspillage: vive l’économie circulaire!": ("D’après: 1jour1actu.com, 2020", "Članek o krožnem gospodarstvu v primerjavi z linearnim. Besedilo z vrzelmi (ena beseda)."),
    "Le Petit Spirou": ("D’après: 1jour1actu.com", "Intervju z režiserjem filma »Le Petit Spirou« Nicolasom Baryjem; v vrzeli je treba vstaviti manjkajoče povedi A–H."),
    "D’après une histoire vraie": ("Delphine de Vigan, «D’après une histoire vraie»",
        "Odlomek iz romana: pripovedovalka se spominja, kako je kot otrok jokala ob rojstnih dnevih in se bala vsake pozornosti skupine."),
    "À 12 ans, Jaden est déjà reporter": ("D’après: geoado.com, 2020", "Novica o dvanajstletnem ameriškem poročevalcu Jadenu Jeffersonu. Glagoli v oklepajih v preteklih časih."),
    "Les méduses, nouvelles stars de l’Aquarium de Paris": ("D’après: 1jour1actu.com, 2020", "Kratek članek o meduzah v pariškem akvariju s šestimi napakami v označenih vrsticah."),
    "La télé, c’est démodé?": ("D’après: geoado.com, 2020", "Članek o tem, koliko Francozi (in mladi) še gledajo televizijo. Besedilo z vrzelmi (ena beseda)."),
    "Frida Kahlo": ("France Info, mai 2020", "Radijski prispevek o zadnjih mesecih in življenju mehiške slikarke Fride Kahlo."),
    "Lyon": ("France Info, 24/2/2020", "Radijski prispevek o nenavadnih vodenih sprehodih po Lyonu in okolici z vodnikoma z vzdevkoma Chat in Kangourou."),
}

FRIDA = VF("Frida Kahlo", [
    ("Le 2 juillet 1954, Frida Kahlo assiste à une exposition.", "F", "Šla je na ulice med 10 000 Mehičanov, ki so protestirali; ne na razstavo."),
    ("L’amour de sa vie s’appelle Diego.", "V", "»L’amour de sa vie, Diego.«"),
    ("Elle le rencontre pour la première fois en 1925.", "F", "Prvič ga sreča leta 1928 (leta 1922 se je odločila, da se bo z njim poročila)."),
    ("Ils ont trois enfants.", "F", "»elle n’aura jamais d’enfants«; tri splave."),
    ("À 18 ans, elle a un grave accident.", "V", "»ce terrible accident survenu alors que Frida n’a que 18 ans«."),
    ("Après cet accident, elle a besoin d’un miroir pour peindre.", "V", "Nad posteljo si da namestiti ogledalo in začne slikati."),
    ("Même si elle souffre, elle peint des sujets joyeux.", "F", "V njenih avtoportretih »la souffrance jaillit de la toile«."),
    ("La maison, où ils vivent en 1954, s’appelle la «Maison bleue».", "V", "»La «Maison bleue» où vivent Frida et Diego«."),
    ("À cette époque, les douleurs de Frida Kahlo ont presque disparu.", "F", "Poletje 1954 je bilo »particulièrement douloureux«."),
    ("La veille de sa mort, elle offre une bague à Diego.", "V", "»La veille de sa mort … Frida offre à Diego la bague«."),
], navodilo="Écoutez attentivement l’enregistrement et indiquez si les affirmations suivantes sont vraies (V) ou fausses (F).")

OR = {
    1: {
        "A": [
            REP("Juliette Gréco, «Jolie Môme» à la voix extraordinaire", [
                ("Juliette Gréco était", ["chanteuse, actrice et musicienne.", "danseuse, actrice et dessinatrice.", "chanteuse, danseuse et actrice."], "C",
                 "Učila se je baleta, nastopala je v gledališču in filmih ter pela šansone; glasbenica (instrumentalistka) ni bila."),
                ("Quelle était sa ville d’enfance?", "Montpellier.", "Pri 12 letih se je iz Montpelliera z mamo in sestro preselila v Pariz."),
                ("Qu’est-ce qui l’a empêchée de se lancer dans une carrière de danseuse?", "La guerre.", "»La guerre brise net cette promesse de carrière de danseuse étoile.«"),
                ("Grâce à qui a-t-elle pu éviter la déportation dans un camp de concentration?", "Sa professeure de français (Hélène Duc).",
                 "Zatekla se je k profesorici francoščine Hélène Duc."),
                ("Quand est-ce qu’elle a commencé à chanter dans des cabarets?", "Au sortir de la guerre. (sprejemljivo tudi: 1946)",
                 "»Au sortir de la guerre … débute dans les cabarets«."),
                ("Est-ce qu’elle a chanté ses propres chansons?", "Non.", "»Je veux rester une interprète de leurs chansons … Je n’ai pas leur talent.«"),
                ("Pourquoi le texte de Jean-Paul Sartre avait-il une telle importance pour elle?", "Car sa carrière dans la musique est alors lancée.",
                 "Po pesmi »La Rue des Blancs-Manteaux«: »Sa carrière dans la musique est lancée.«"),
                ("À quelle couleur associe-t-on Juliette Gréco?", "Le noir. (sprejemljivo: sombre)", "Na odru je »une longue dame noire« v temni obleki."),
                ("Comment s’intitule sa chanson la plus provocatrice?", "Déshabillez-moi.", "Pesem, prvotno namenjena striptizeti."),
                ("Pourquoi est-elle partie aux États-Unis?", "Pour jouer dans des films. / Pour tourner avec plusieurs réalisateurs.",
                 "»elle part pour les États-Unis où elle tourne avec plusieurs réalisateurs«."),
            ], navodilo="1.1 Cochez la bonne réponse. 1.2 Répondez aux questions."),
            REL("Guillaume Martin: cycliste professionnel philosophe", {
                "A": "Veliko užitka, kratek naval adrenalina.", "B": "Nova izkušnja; navaja se na odgovornost in pritisk.",
                "C": "Od kolesarstva živi, filozofija ga spremlja vsak dan.", "D": "Ne počuti se drugačnega, odkar je profesionalec.",
                "E": "Gotovo; start v Nici v rdeči coni je bil nenavaden in žalosten.", "F": "Oče je kolesaril, starša sta brala, a večino je odkril sam.",
                "G": "Življenje je sedeče, šport nas vrne k telesu.", "H": "Pristnih odnosov v športu ne najdeš.",
                "I": "Po Touru ljudje mislijo, da vedo vse o tebi.", "J": "Ravno nasprotno, počival je bolj kot prej.",
                "K": "Ruski avtorji, kot je Dostojevski.", "L": "Kolo pri 13 letih, filozofija malo kasneje.",
            }, [
                ("Quelle passion est venue en premier: le vélo ou la philosophie?", "L", "»j’ai découvert le vélo … à l’âge de 13 ans et la philosophie, un peu plus tard«."),
                ("Ce sont vos parents qui vous ont guidé dans votre choix?", "F", "Odgovor govori o starših: »Mon père avait fait du vélo … mes parents ont toujours lu.«"),
                ("Laquelle de ces deux passions constitue-t-elle votre métier?", "C", "»Le cyclisme me fait vivre! … pour laquelle je suis payé.«"),
                ("L’édition du Tour 2020 sous la menace du Covid était-elle spéciale?", "E", "»Certainement. Le départ à Nice en zone rouge était … très bizarre.«"),
                ("Vous êtes-vous beaucoup entraîné pendant le confinement?", "J", "»Au contraire! Je me suis beaucoup plus reposé.«"),
                ("Vous êtes le leader d’une nouvelle équipe. Cela se passe bien?", "B", "»C’est une nouvelle expérience … la responsabilité et la pression.«"),
                ("Quelle est, selon vous, la place du sport dans nos sociétés?", "G", "»Nos vies sont de plus en plus sédentaires … Le sport permet de revenir au corps.«"),
                ("Que ressentez-vous lorsque vous gagnez une course?", "A", "»C’est beaucoup de plaisir; une décharge d’adrénaline.«"),
                ("Quels livres lisiez-vous au lycée?", "K", "»C’était ma période avec les auteurs russes.«"),
                ("Peut-on se faire de vrais amis dans le sport?", "H", "»on ne trouve pas cela dans le sport«. Odveč sta D in I."),
            ], navodilo="Reliez les questions (marquées par des chiffres) aux réponses (marquées par des lettres). Attention: il y a plus de réponses que de questions."),
        ],
        "B": [
            MOT("Une forêt laboratoire pour étudier le changement climatique", [
                ("possibilité", "possibles", "Pridevnik ob »les effets« (m. sp. mn.): les effets possibles."),
                ("réchauffer", "réchauffement", "»le réchauffement climatique«: samostalnik za členom."),
                ("réaction", "réagir", "Za »pourraient« stoji nedoločnik."),
            ], navodilo="Lisez le texte et complétez les espaces vides par les termes convenables tirés de la même famille de mots que les mots en italique.",
               poglavja=["besedisce_fr"]),
            TLC("Une forêt laboratoire pour étudier le changement climatique", [
                (["nombreuses", "nombreux", "nombre"], "B", "Pridevnik pred »appareils« (m. sp. mn.): de nombreux appareils."),
                (["qui", "que", "dont"], "A", "Oziralni zaimek v vlogi osebka: … assistant-ingénieur, qui collecte."),
                (["à", "ø"], "A", "commencer à + nedoločnik."),
                (["lent", "lente", "lentement"], "B", "Pridevnik ob »la décomposition« (ž. sp.) za »être plus«: plus lente."),
                (["des", "ø", "de"], "C", "Za izrazi količine (deux fois moins) stoji »de«."),
            ], navodilo="Continuez à lire le texte et cochez la bonne réponse.", poglavja=["besedisce_fr", "zaimki_fr"]),
            MOT("Une chambre rien qu’à moi", [
                ("se sentir", "me sens", "Je ne me sens pas: povratni zaimek za »je« je »me«."),
                ("vouloir", "voudrais / veux", "Vljudno »je voudrais« ali »je veux«."),
                ("tenir", "tiens", "Tu tiens à: présent glagola tenir."),
                ("Éviter", "Évite / Evite", "Velelnik 2. osebe ednine glagola na -er je brez -s: Évite."),
                ("créer", "créer", "Za »pour« stoji nedoločnik."),
                ("servir", "sert / servira", "»Rien ne sert de …«: ni smisla."),
                ("avoir", "auras / vas avoir / as", "Prihodnost (tu entreras bientôt …): tu auras besoin."),
                ("pouvoir", "peux / pourras / pourrais", "Za »s’il n’y a pas« présent ali futur v glavnem stavku."),
            ], navodilo="Lisez le texte, puis inscrivez les formes convenables des verbes entre parenthèses à la place indiquée. Attention: n’utilisez pas les temps du passé.",
               poglavja=["sedanjik_fr", "prihodnjik_pogojnik_fr"]),
            TL("Chasse au gaspillage: vive l’économie circulaire!", [
                ("cette / l’", "»que signifie cette expression?«"),
                ("ça / cela", "»Linéaire, ça veut dire …«"),
                ("qui", "Oziralni zaimek v vlogi osebka: des déchets qui sont coûteux."),
                ("quand / lorsqu’ / si", "Časovni veznik: quand on a fini de s’en servir."),
                ("pourquoi", "Odgovor se začne s »Parce que«, zato je vprašanje »pourquoi«."),
                ("à", "faire attention à quelque chose."),
                ("Par", "»Par exemple«."),
                ("de", "permettre de + nedoločnik."),
                ("eux", "Poudarjeni zaimek za predlogom »chez« (ti strokovnjaki): chez eux."),
                ("par / dans", "Trpnik: collectés par la ville de Paris."),
            ], navodilo="Lisez le texte et complétez-le (un mot par espace).", poglavja=["besedisce_fr", "zaimki_fr"]),
        ],
    },
    2: {
        "A": [FRIDA],
        "B": [
            REP("Lyon", [
                ("En quelle saison est-il recommandé de visiter Lyon?", "En été.", "»En plein été, la ville est désertée par ses habitants.«"),
                ("Le surnom d’un des deux guides est Chat. Quel est le surnom de l’autre?", "Kangourou.", "»en compagnie d’un Chat et d’un Kangourou«."),
                ("Combien de balades différentes propose-t-on aux touristes?", ["20.", "25.", "28."], "C", "»28 parcours différents«."),
                ("Quel type de monument découvre-t-on en premier?", ["Un musée.", "Une basilique.", "Un parc."], "B", "Strehe bazilike Notre-Dame de Fourvière."),
                ("Que représente la statue en bronze?", ["La vierge.", "Un animal.", "Un écrivain."], "A", "»la statue monumentale de la vierge«."),
                ("Que peut-on découvrir entre Brignais et Chaponost?", ["Un théâtre antique.", "Un aqueduc antique.", "Un palais antique."], "B", "»l’Aqueduc Romain du Gier«."),
                ("Que peut-on visiter à Loyasse?", ["Une église.", "Un musée.", "Un cimetière."], "C", "»du côté du cimetière la Loyasse«."),
                ("À partir de quelle somme cette visite est-elle proposée aux touristes?", ["13 euros.", "15 euros.", "17 euros."], "B", "»à partir de 15 euros par personne«."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions ou cochez la bonne réponse."),
        ],
    },
    3: [
        PIS("Réponse au courrier des lecteurs", "Dans la rubrique «Courrier des lecteurs» où les lecteurs exposent leurs problèmes et demandent conseil, "
            "vous venez de lire le message suivant:\n\n«Pendant le confinement, j’ai perdu toute motivation pour l’école. L’année dernière, j’étais une "
            "bonne élève qui se réjouissait de l’école et j’avais de grandes ambitions pour mon futur. Maintenant, le travail scolaire me parait difficile "
            "et je suis complètement désintéressée.» Tiphaine, 17 ans\n\nVous répondez à Tiphaine en lui écrivant d’abord pourquoi vous comprenez bien "
            "sa situation. Vous lui donnez ensuite deux conseils pour la motiver à travailler à l’école. Vous décrivez enfin ce qui vous a le plus aidé/e "
            "pendant le confinement.", [], "120–150", [
            "## Zgradba odgovora",
            ("Nagovor: »Chère Tiphaine,«.", "Odgovarjaš vrstnici, zato tikanje."),
            ("Razumevanje: tudi ti si med zaprtjem izgubil(a) voljo (osamljenost, zaslon cel dan).", "»Je te comprends très bien, car moi aussi …«"),
            ("Dva nasveta: majhni cilji in urnik; učenje s sošolci, nagrade.", "»Je te conseille de …«, »Essaie de …«; pazi, da sta nasveta dva."),
            ("Kaj ti je najbolj pomagalo (šport, pogovori s prijatelji, glasba).", "Passé composé: »Ce qui m’a le plus aidé(e), c’est …«"),
            ("Spodbuden zaključek in podpis.", "»Courage! Tu vas y arriver.«; 120–150 besed."),
        ], 18),
        COMP("Dans une composition, vous traiterez un des deux sujets proposés.", [
            "Vivre et travailler à l’étranger, c’est mon rêve.", "Pour être heureux, il faut vivre à la campagne. Commentez cette affirmation.",
        ], "220–250", [
            "## Načrt za drugo temo (srečni na podeželju?)",
            ("Uvod: preseljevanje iz mest na podeželje po epidemiji; vprašanje.", "»Beaucoup de gens rêvent de quitter la ville …«"),
            ("Za: mir, narava, čist zrak, manj stresa, cenejše bivanje.", "»D’abord, …«"),
            ("Proti: manj služb, šol, kulture; odvisnost od avtomobila; osamljenost.", "»Pourtant, …«"),
            ("Sklep: sreča ni odvisna le od kraja; lastno stališče.", "»Pour ma part, …«; 220–250 besed."),
            "Pri prvi temi razloži, kam bi šel, kaj bi delal, kaj te privlači in česa se bojiš (conditionnel: j’aimerais, je travaillerais).",
        ], 20),
    ],
}

VR = {
    1: {
        "A": [
            REL("Le Petit Spirou", {
                "A": "Les parents sont là pour guider leurs enfants.", "B": "J’ai donc grandi avec lui, j’ai lu presque tous les albums.",
                "C": "Mais je voulais surtout qu’il soit attachant, qu’il ait une certaine poésie.", "D": "Je croise les doigts.",
                "E": "Adapter tous ces personnages de BD au cinéma me semblait intéressant, même si je savais que ce serait très compliqué.",
                "F": "Lorsqu’on a tourné les essais où il doit monter en haut d’une corde à l’école, j’ai compris qu’il serait parfait pour le rôle.",
                "G": "Ils doivent avant tout très bien connaître le texte.",
                "H": "Adapté de la bande dessinée, Le Petit Spirou raconte les aventures d’un garçon espiègle qui rêve de parcourir le monde.",
            }, [
                ("Vrzel 1 (uvod članka)", "H", "Uvod predstavi film in zgodbo, preden pride do intervjuja."),
                ("Vrzel 2 (odgovor o tem, kaj mu Spirou pomeni)", "B", "»J’avais sept ans quand la première histoire … est parue« → »J’ai donc grandi avec lui«."),
                ("Vrzel 3 (pred vprašanjem »Pourquoi est-ce un défi?«)", "E", "Naslednje vprašanje se navezuje na »très compliqué«."),
                ("Vrzel 4 (o tem, da Spirou noče postati sluga)", "A", "Nadaljevanje: »Ils sont censés les aider à trouver leur voie« (starši)."),
                ("Vrzel 5 (o Spiroujevih neumnostih)", "C", "»Mais je voulais surtout qu’il soit attachant« in nato »Il déborde aussi d’idées«."),
                ("Vrzel 6 (o izbiri igralca)", "F", "Pri testih z vrvjo je vedel, da je Sacha Pinault pravi."),
                ("Vrzel 7 (kako delati z otroki)", "G", "Nadaljevanje »Je leur demande alors de le réciter« se nanaša na besedilo."),
                ("Vrzel 8 (o nadaljevanju)", "D", "Nadaljevanje bodo posneli le, če bo film uspešen: »Je croise les doigts.«"),
            ], navodilo="Dans l’article ci-dessous, complétez les espaces vides (marqués par des chiffres) par les phrases (marquées par des lettres)."),
            REP("D’après une histoire vraie", [
                ("Le titre qui résumerait le mieux cet extrait est", ["Une mère trop sévère.", "La peur de l’école.", "Une enfant très timide.", "Vivement le prochain anniversaire."], "C",
                 "Ves odlomek govori o pripovedovalkini sramežljivosti pred skupino."),
                ("Le jour de son anniversaire, la narratrice", ["n’appréciait pas les cadeaux qu’elle recevait.", "était terrifiée par l’attention des convives.",
                 "chantait ensemble avec les convives.", "invitait toutes ses amies."], "B", "»Cette attention centrée sur ma personne … m’étaient insupportables.«"),
                ("Avant les anniversaires de sa fille, la mère de la narratrice", ["prenait rendez-vous avec la maîtresse de sa fille.",
                 "prévenait la maîtresse de sa fille que celle-ci ne les fêterait pas à l’école.", "disputait sa fille parce que celle-ci ne voulait pas aller à l’école ce jour-là.",
                 "ne disait pas à sa fille ce qu’elle avait communiqué à la maîtresse."], "B", "Mati je učiteljici napisala sporočilo, naj rojstnega dne ne upošteva."),
                ("La narratrice était persuadée que l’adjectif «émotif» désignait une personne", ["qui avait besoin de protection affective.", "qui jouissait de certains privilèges.",
                 "dont la richesse du vocabulaire était insuffisante.", "qui ne pouvait pas fêter son anniversaire en compagnie d’autres personnes."], "C",
                 "»é-mot-ive, à laquelle il manquait donc des mots«."),
                ("Quand elle gagnait à un jeu, la narratrice", ["ne le disait pas à ses parents.", "donnait son cadeau à quelqu’un d’autre.",
                 "l’annonçait aux autres avec fierté.", "préférait ne pas aller chercher son cadeau."], "D", "Odpovedala se je celo bonu za 100 frankov, da ji ni bilo treba na oder."),
                ("Quand elle avait une présentation devant ses camarades de classe, la narratrice", ["s’en réjouissait.", "dormait bien la veille.",
                 "trouvait toujours des solutions pour y échapper.", "s’exerçait avec sa mère."], "C", "»les stratégies de contournement … pour tenter d’éviter toute prise de parole«."),
                ("Lorsque la narratrice était en présence d’une seule personne, elle", ["se sentait beaucoup plus à l’aise.", "se comportait de manière timide.",
                 "l’évitait.", "aimait se moquer d’elle."], "A", "»une certaine aisance dans le face-à-face, le tête-à-tête«."),
                ("Trouvez entre les lignes 6 et 26 l’équivalent de «atypique».", "inhabituelle", "16. vrstica: »une procédure non moins inhabituelle«."),
                ("Trouvez entre les lignes 27 et 45 l’équivalent de «surtout».", "avant tout / en particulier", "»ce handicap se manifestait avant tout face au groupe«."),
                ("«du mien» (lignes 11–14) renvoie à:", "de mon anniversaire", "Svojilni zaimek nadomesti »anniversaire«: ne pas tenir compte de mon anniversaire."),
            ], navodilo="2.1 Cochez la bonne réponse. 2.2 Répondez conformément aux consignes."),
        ],
        "B": [
            MOT("À 12 ans, Jaden est déjà reporter", [
                ("être repris", "ont été reprises", "Trpnik v passé composé; deležnik se ujema z »interviews« (ž. sp. mn.)."),
                ("se filmer", "se filmait", "Ponavljajoče se dejanje v preteklosti (régulièrement): imparfait."),
                ("se mettre", "s’est mis", "Zaključeno dejanje (pri desetih letih je začel): passé composé z être."),
                ("s’efforcer", "s’efforçait", "Navada (toujours): imparfait; ç pred a."),
                ("se produire", "se produisait / s’était produit", "Kar se je dogajalo (imparfait) ali se je zgodilo prej (plus-que-parfait)."),
                ("parvenir", "est parvenu", "Enkraten dogodek leta 2019; parvenir tvori passé composé z être."),
                ("être impressionné", "a été impressionné / était impressionné / avait été impressionné", "Tout le monde (ednina) + trpnik."),
                ("ne pas hésiter", "n’a pas hésité", "Zanikanje okoli pomožnika: n’a pas hésité."),
            ], navodilo="Lisez le texte, puis inscrivez les formes convenables des verbes entre parenthèses au passé à la place indiquée.",
               poglavja=["passe_compose_fr", "imparfait_fr"]),
            FAU("Les méduses, nouvelles stars de l’Aquarium de Paris", [
                (2, "son élevage", "leur", "Nanaša se na »les méduses« (množina): leur élevage."),
                (3, "La pièce que les présente", "qui", "Oziralni zaimek je osebek: la pièce qui les présente."),
                (4, "leurs couleurs lumineux", "lumineuses", "Pridevnik se ujema s »couleurs« (ž. sp. mn.)."),
                (8, "aussi éphémères comme", "que", "Primerjava »aussi … que«."),
                (10, "peu des endroits", "d’", "Za »peu« stoji »de/d’«: peu d’endroits."),
                (12, "auquel", "auxquels", "Nanaša se na »des animaux« (m. sp. mn.): auxquels."),
            ], navodilo="Dans le texte ci-dessous il y a six fautes – aux lignes 2, 3, 4, 8, 10 et 12. Ces fautes ne sont ni des fautes d’orthographe ni des fautes de ponctuation. Repérez-les et corrigez-les dans le texte."),
            TL("La télé, c’est démodé?", [
                ("depuis / après / dans / dès", "»depuis les années 1970«."),
                ("aux", "s’adapter à + les besoins → aux besoins."),
                ("général / moyenne", "»en moyenne« ali »en général«."),
                ("par", "»quatre soirs par semaine«."),
                ("chaînes / émissions", "»les chaînes de télévision gratuites«."),
                ("baisse / chute / diminution", "S 2 h 45 na 1 h 45: »une baisse de ce chiffre«."),
                ("sur", "»sur Internet«."),
                ("tout", "»dans tout le pays«."),
                ("téléphones / portables / smartphones / mobiles", "Naprava poleg računalnikov in tablic."),
                ("eux", "Poudarjeni zaimek za »services«: qui proposent, eux aussi, …"),
            ], navodilo="Lisez le texte et complétez-le (un mot par espace).", poglavja=["besedisce_fr", "cleni_fr"]),
        ],
    },
    2: {
        "A": [FRIDA],
        "B": [
            REP("Lyon", [
                ("En quelle saison est-il recommandé de visiter Lyon?", "En été.", "»En plein été …«"),
                ("Le surnom d’un des deux guides est Chat. Quel est le surnom de l’autre?", "Kangourou.", "»d’un Chat et d’un Kangourou«."),
                ("Combien de balades différentes propose-t-on aux touristes?", "28.", "»28 parcours différents«."),
                ("Quel type de monument découvre-t-on en premier?", "Une basilique. / Une église.", "Bazilika Notre-Dame de Fourvière."),
                ("À part les mains, quelle partie de la statue en bronze est disproportionnée?", "La tête.", "»a de grosses mains et une énorme tête«."),
                ("Que peut-on découvrir entre Brignais et Chaponost?", "Un aqueduc (antique).", "Rimski akvadukt Gier."),
                ("Que peut-on visiter à Loyasse?", "Un cimetière.", "»le cimetière la Loyasse«, lyonski Père-Lachaise."),
                ("À partir de quelle somme cette visite est-elle proposée aux touristes?", "15 euros.", "»à partir de 15 euros par personne«."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions."),
        ],
    },
    3: [
        PIS("Mail", "Svojemu francoskemu prijatelju napišite elektronsko sporočilo, v katerem mu sporočite, da nameravate poleti s sošolko/sošolcem "
            "14 dni počitnic preživeti v eni od francoskih pokrajin. Napišite mu, kako se pripravljata na te počitnice, opišite eno od znamenitosti "
            "te pokrajine in napišite, kaj bosta tam počela.", [], "150–180", [
            "## Zgradba e-sporočila",
            ("À, Objet (»Nos vacances en Bretagne«), nagovor »Salut Thomas,«.", "Tikanje."),
            ("Novica: s sošolcem greš 14 dni v izbrano pokrajino.", "Futur proche: »Nous allons passer deux semaines en …«"),
            ("Priprave: vodniki, rezervacija kampa, vlak, proračun.", "Présent in passé composé: »Nous avons déjà réservé …«"),
            ("Opis ene znamenitosti (npr. Mont-Saint-Michel, Pont du Gard, gradovi ob Loari).", "Opisni pridevniki in oziralni zaimki."),
            ("Kaj bosta počela (kopanje, kolesarjenje, pokušanje hrane).", "Futur simple: »Nous visiterons …, nous goûterons …«"),
            ("Morda povabilo, naj se pridruži, in pozdrav.", "150–180 besed."),
        ], 18),
        COMP("Dans le roman, on peut lire «Lucas s’est assis au dernier rang, à sa place. De la mienne je peux voir son profil, son air de bagarre.» "
             "Décrivez Lucas et les relations qu’il entretient avec les deux héroïnes du roman. Donnez également votre point de vue sur ce jeune homme.",
             [], "250–300", [
            "## Načrt sestavka o romanu",
            ("Uvod: Lucas, starejši sošolec, »uporniški« fant iz zadnje vrste, ki sam živi v velikem stanovanju.", "Navedi citat iz naloge."),
            ("Opis Lucasa: videz, vedenje v šoli, osamljenost (starši ga pustijo samega).", "Pod trdo zunanjostjo dober in občutljiv fant."),
            ("Odnos z Lou: zaščitniški, prijateljski, Lou je zaljubljena vanj.", "Primeri iz romana."),
            ("Odnos z No: pri njem se No skriva, med njima se razvije bližina.", "Kako to vpliva na Lou."),
            ("Tvoje mnenje o Lucasu.", "»À mon avis, Lucas …«; 250–300 besed."),
        ], 20, delo="Delphine de Vigan: «No et moi»"),
    ],
}
