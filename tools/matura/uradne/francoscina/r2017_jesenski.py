# Francoščina, jesenski rok 2017 (M172-261-1-1/2/3 osnovna, M172-262-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M172-261-1-4; razlage so naše.
LETO, ROK = 2017, "jesenski"
DATUM = "sreda, 30. avgust 2017"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m172-261-1-1/2018040610452390/?m=1523004201", 2: "https://www.ric.si/mma/m172-261-1-2/2018040610452479/?m=1523004202", 3: "https://www.ric.si/mma/m172-261-1-3/2018040610452509/?m=1523004203"},
    "VR": {1: "https://www.ric.si/mma/m172-262-1-1/2018040610452702/?m=1523004205", 2: "https://www.ric.si/mma/m172-262-1-2/2018040610452833/?m=1523004206", 3: "https://www.ric.si/mma/m172-262-1-3/2018040610452901/?m=1523004207"},
    "ocenjevanje": "https://www.ric.si/mma/m172-261-1-4/2018040610452654/?m=1523004204",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2018041008421077",
}
TOCKE = {("OR", 1): 44, ("OR", 2): 18, ("OR", 3): 35, ("VR", 1): 46, ("VR", 2): 18, ("VR", 3): 35}

VIRI = {
    "Plus belle la vie, miroir télévisuel de la société française": ("D’après: Le Français dans le monde, Nº398", "Članek o priljubljeni francoski nadaljevanki, ki se dogaja v marseljski četrti."),
    "Léa Drucker, actrice": ("D’après: Paris Match, Nº2764", "Intervju z igralko Léo Drucker o gledališču, vlogah in družini; en odgovor je odveč."),
    "Des entreprises à vélo!": ("D’après: 1jour1actu.com, 2015", "Članek o podjetjih v Nantesu, ki poslujejo s kolesom. Izbirne vrzeli in besedotvorje."),
    "Bande à part": ("D’après: Okapi Nº2267", "Bralsko pismo fanta, ki se v novi družbi ne počuti dobro, in odgovor. Glagoli v ustrezni obliki."),
    "Un migrant raconte son voyage": ("D’après: 1jour1actu.com, 2015", "Intervju s senegalskim migrantom Seydoujem. Besedilo z vrzelmi (ena beseda)."),
    "Grand Corps Malade": ("D’après: volubilis.net", "Intervju s slam pesnikom Grand Corps Malade; en odgovor je odveč."),
    "Le retour de Nat Tiengo": ("Alain Berenboom, «Le retour de Nat Tiengo»", "Odlomek iz zgodbe: pripovedovalec se spominja sošolke Nat, s katero si je na šolskem izletu izmenjeval knjige."),
    "Stop au harcèlement scolaire": ("D’après: 1jour1actu.com, 2015", "Članek o medvrstniškem nasilju v šoli. Glagoli v ustrezni obliki."),
    "La fonte des glaciers de l’Ouest de l’Antarctique s’accélère": ("D’après: 20minutes.fr, 2014", "Članek o taljenju ledenika Thwaites. Besedotvorje in izbirne vrzeli."),
    "Insectes, algues, viandes artificielles… quel avenir dans notre assiette?": ("D’après: 1jour1actu.com, 2015", "Intervju o prehrani prihodnosti. Besedilo z vrzelmi (ena beseda)."),
    "Trois idées de voyage": ("France Info, 24/4/2014", "Radijski prispevek s tremi turističnimi ponudbami: Loara s kolesom, New York, Avstralija."),
    "Les fraises": ("France Info, 16/6/2014", "Radijski prispevek o jagodah: zgodovina, sorte, izbira in recepti."),
}

VOYAGES = VF("Trois idées de voyage", [
    ("La première proposition est un séjour où les participants feront surtout de la randonnée.", "F", "Gre za kolesarjenje ob Loari (»pédaler entre Tours et Chinon«)."),
    ("Les participants seront logés chez l’habitant.", "F", "»dans des hôtels deux étoiles«."),
    ("Les repas ne sont pas compris dans le prix.", "V", "»187 EUR par personne pour cette formule sans les repas«."),
    ("Le deuxième séjour est consacré à un événement historique.", "F", "Posvečen je seriji »Sex and the City«."),
    ("Les participants pourront entre autres faire du shopping avec chauffeur et guide.", "V", "»un shopping tour … en voiture avec chauffeur et guide francophone«."),
    ("Le tour de ville prévu dans le programme durera deux heures et demie.", "F", "»pendant trois heures et demie«."),
    ("La dernière proposition est un séjour d’une durée de deux semaines.", "V", "»deux semaines en Australie«."),
    ("Pendant ce séjour, les participants changeront d’hôtel à plusieurs reprises.", "F", "Le ena noč v hotelu v Sydneyju, nato spijo v vozilu."),
    ("Durant ce séjour, les participants auront à leur disposition un véhicule de location inhabituel.", "V", "Rocky: avto, ki se spremeni v posteljo, s šotorom na prtljažniku."),
    ("Le prix de ce séjour est de 1255 EUR.", "F", "»1455 EUR TTC par personne«."),
], navodilo="Écoutez attentivement l’enregistrement et indiquez si les affirmations suivantes sont vraies (V) ou fausses (F).")

OR = {
    1: {
        "A": [
            REP("Plus belle la vie, miroir télévisuel de la société française", [
                ("Sur quelle chaîne française peut-on regarder le feuilleton Plus belle la vie?", "Sur France 3.", "»chaque soir, sur France 3«."),
                ("Dans quel endroit de Marseille les personnages du feuilleton habitent-ils?", "Au Mistral. / Dans un quartier imaginaire de Marseille.", "»au Mistral, quartier imaginaire de Marseille«."),
                ("Qui sont les Marci?", "Une des familles (du Mistral).", "Naštete so družine: les Marci, les Chaumette, les Torres …"),
                ("Quelle période de temps un épisode recouvre-t-il dans la vie des personnages?", "Une journée.", "»représente une journée et pas plus«."),
                ("Quel est le nombre d’intrigues dans un épisode?", "Trois.", "Glavna (kriminalna), stranska (ljubezenska ali družbena) in lahkotna."),
                ("À qui les personnages du feuilleton font-ils penser?", "À nous tous. / Aux téléspectateurs.", "»des personnages qui nous ressemblent«."),
                ("Quelle est la caractéristique des thèmes évoquée dans un livre consacré à ce feuilleton?", "Ils fâchent. / Ils sont délicats.", "»ce feuilleton a osé aborder des sujets qui fâchent«."),
                ("Qu’est-ce qui est très populaire auprès des touristes?", "Visiter les lieux de tournage (à Marseille). / Acheter des produits dérivés.", "»à la recherche des différents lieux de tournage«."),
            ], navodilo="Répondez aux questions."),
            REL("Léa Drucker, actrice", {
                "A": "Pri 15 letih se je zaradi simpatije vpisala v gledališki krožek.", "B": "Vedno človeška, nepredvidljiva izkušnja; komaj čaka, da se ponovi.",
                "C": "Pomislila je, a je videla, kako težko je ustvarjati.", "D": "Pogosto ameriški romanopisci, npr. Salinger.",
                "E": "Vedno jo sprašujejo o stricu Michelu; sama je našla svojo pot.", "F": "Mara njegove like; stvari niso, kar se zdijo.",
                "G": "Polna dvomov; lik razvija z domišljijo in branjem.", "H": "Starši so to pripisali njeni domišljiji; stric je opisal vzpone in padce poklica.",
                "I": "Seveda, a skuša ne razmišljati preveč.", "J": "Ko reče ženi: »À tes côtés, je suis l’homme le plus chanceux du monde.«",
                "K": "Zatočišče; tam ima materine korenine.",
            }, [
                ("On vous voit beaucoup sur scène. Pourquoi un tel plaisir?", "B", "»je n’ai qu’une envie: j’attends impatiemment que cela recommence«."),
                ("Avez-vous le trac?", "I", "»Naturellement, mais j’essaie de ne pas trop intellectualiser«."),
                ("Pourquoi avez-vous choisi de jouer L’Amant d’Harold Pinter?", "F", "»J’aime ses personnages apparemment sans histoire.«"),
                ("Une phrase de l’auteur qui vous a marquée?", "J", "Navede Pinterjev stavek ženi Antonii Fraser."),
                ("Comment êtes-vous devenue comédienne?", "A", "»je m’y suis inscrite … Et je me suis prise moi aussi au jeu!«"),
                ("Votre entourage a-t-il bien réagi à votre décision de devenir comédienne?", "H", "»Mes parents ont mis cela sur le compte de ma fantaisie.«"),
                ("Comment choisissez-vous vos rôles?", "G", "»même quand la lecture d’un scénario m’enthousiasme«."),
                ("Avez-vous eu envie d’écrire un scénario, un livre?", "C", "»Cela m’a traversé l’esprit mais je me suis vite calmée …«"),
                ("Porter un nom célèbre, un avantage ou un handicap?", "E", "»Il est comment, ton oncle Michel?«"),
                ("Vous êtes originaire de Normandie. Que représente pour vous cette région?", "K", "»Un refuge.« Odveč je D."),
            ], navodilo="Reliez les questions (marquées par des chiffres) aux réponses (marquées par des lettres). Attention: il y a plus de réponses que de questions."),
        ],
        "B": [
            TLC("Des entreprises à vélo!", [
                (["que", "qui", "dont"], "B", "Osebek odvisnega stavka: des entreprises qui utilisent."),
                (["de", "à", "pour"], "A", "»choisir de + nedoločnik«."),
                (["d’", "qu’", "comme"], "B", "Primerjava: moins cher qu’un camion."),
                (["Depuis", "Il y a", "Dans"], "B", "Pretekli trenutek: Il y a 2 ans, ils ont fondé."),
                (["polluant", "pollué", "polluée"], "A", "»moins polluant«: ki onesnažuje (dejavni deležnik), brezosebno »c’est«."),
                (["sa", "leur", "son"], "C", "Pred samostalnikom ž. sp. na samoglasnik: son entreprise."),
            ], navodilo="1.1 Lisez attentivement le texte et cochez la bonne réponse.", poglavja=["zaimki_fr", "besedisce_fr"]),
            MOT("Des entreprises à vélo!", [
                ("modifier", "modifications", "»quelques modifications«: samostalnik v množini."),
                ("vente", "vendre", "»pour + nedoločnik«."),
            ], navodilo="1.2 Complétez les espaces vides par le terme convenable tiré de la même famille de mots que le mot en italique.", poglavja=["besedisce_fr"]),
            MOT("Bande à part", [
                ("changer", "changes", "»il va falloir que tu …«: subjonctif."),
                ("essayer", "essaie (sprejemljivo: essaye)", "Splošna resnica: sedanjik."),
                ("pouvoir", "peut", "Sedanjik, osebek »ça«."),
                ("être", "est", "»on est fier«."),
                ("finir", "finit (sprejemljivo: finira)", "Splošna resnica: sedanjik."),
                ("Se rapprocher", "Rapproche-toi", "Velelnik povratnega glagola (nasvet)."),
                ("partager", "partages", "Sedanjik, 2. oseba ednine."),
                ("voir", "verras", "Prihodnjik, vzporedno s »tu retisseras«."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses.", poglavja=["sedanjik_fr", "subjonctif_fr"]),
            TL("Un migrant raconte son voyage", [
                ("en", "Letnica: en 2013."),
                ("ton", "»dans ton pays« (tikanje v intervjuju)."),
                ("qui", "Osebek odvisnega stavka: des gens qui prenaient."),
                ("Si", "Pogojni stavek: Si tu réussis …, tu trouveras."),
                ("lui", "»dire à quelqu’un«: je lui ai dit."),
                ("comme (sprejemljivo: tels)", "Primerjava: serrés comme des animaux."),
                ("eux", "Poudarjeni zaimek po predlogu: avec eux."),
                ("La", "»La première chose«."),
                ("t’", "»des gens qui t’aident« (aider quelqu’un)."),
                ("Depuis", "»Depuis mon arrivée«."),
            ], navodilo="Lisez attentivement le texte et complétez-le (un mot par espace).", poglavja=["zaimki_fr", "cleni_fr"]),
        ],
    },
    2: {
        "A": [VOYAGES],
        "B": [
            REP("Les fraises", [
                ("De quel fruit parle-t-on dans cet enregistrement?", "De la fraise.", "»les fraises sont arrivées … sur nos marchés«."),
                ("À quel siècle ce fruit a-t-il été importé en France?", "Au 18ème siècle.", "»C’est au 18ème siècle que les grosses fraises … sont apparues.«"),
                ("Il existe", ["une dizaine de variétés de ce fruit.", "une vingtaine de variétés de ce fruit.", "des centaines de variétés de ce fruit."], "C", "»il existe des centaines de variétés«."),
                ("La variété appelée cigaline est caractérisée par", ["sa forme.", "son goût.", "sa couleur."], "B", "»Elle est très sucrée.« Oblika in barva opisujeta gariguette."),
                ("En choisissant ce fruit, il faut faire attention à", ["sa taille.", "son prix.", "son parfum."], "C", "»ce n’est pas la taille qui compte … et puis le parfum surtout«."),
                ("Le chef cuisinier propose de combiner ce fruit", ["avec du jus d’orange.", "avec du jus de rhubarbe.", "avec du jus de pomme."], "A", "»le jus d’orange par exemple«."),
                ("L’élément très inhabituel proposé par le chef cuisinier pour accompagner ce fruit est", ["le sel.", "le poivre.", "le vinaigre."], "C", "»Plus étonnant, le vinaigre balsamique.«"),
                ("Pour accompagner la compote, faite à partir de ce fruit et de rhubarbe, le chef cuisinier propose", ["un jus de fruit.", "une crème chantilly.", "une glace."], "C", "»accompagné d’une glace à la vanille«."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions suivantes ou cochez la bonne réponse."),
        ],
    },
    3: [
        PIS("Courriel", "Récemment, vous venez de changer d’école et vous avez des difficultés à vous intégrer. Vous êtes tenu(e) à l’écart, vos camarades ne vous "
            "acceptent pas. Vous écrivez un mél à votre correspondant(e) français(e) pour lui parler de ce problème. Vous mentionnerez un événement désagréable "
            "qui vous est arrivé à l’école et ce que vous avez alors ressenti. Vous décrirez également ce que vous avez déjà fait pour améliorer la situation. "
            "Vous mentionnerez enfin ce que vos proches vous ont conseillé.", [], "120–150", [
            "## Zgradba e-sporočila",
            ("Nagovor in težava v novi šoli.", "»Je viens de changer d’école et …«"),
            ("Neprijeten dogodek in občutki.", "Passé composé in imparfait: »Un jour, …, je me sentais …«"),
            ("Kaj si že naredil(a).", "»J’ai essayé de …«"),
            ("Nasveti bližnjih in pozdrav.", "»Mes parents m’ont conseillé de …«; 120–150 besed."),
        ], 15),
        COMP("Dans une composition, vous traiterez un des deux sujets proposés.", [
            "À quoi ressemble, selon vous, une famille idéale?",
            "L’argent ne fait pas le bonheur. Commentez cette affirmation.",
        ], "220–250", [
            "## Načrt za drugo temo (denar in sreča)",
            ("Uvod: znan pregovor in vprašanje, ali drži.", "Postavi vprašanje."),
            ("Denar pomaga: varnost, zdravje, potovanja.", "Primeri."),
            ("A sreča je drugje: odnosi, zdravje, smisel.", "»En revanche, …«"),
            ("Sklep: lastno stališče.", "220–250 besed."),
            "Pri prvi temi opiši idealno družino: odnosi, komunikacija, skupni čas, vloge.",
        ], 20),
    ],
}

VR = {
    1: {
        "A": [
            REL("Grand Corps Malade", {
                "A": "Tam je odraščal in še živi; govori o tem po svoje.", "B": "Tega načela ni izumil; izvira iz odrov v barih.",
                "C": "Loči čisti slam brez glasbe in velike koncerte z glasbo.", "D": "Upa, da založbe ne bodo izkoriščale slama.",
                "E": "Ko je začel živeti od slama: delavnice v bolnišnicah, zaporih.", "F": "Slam je deljenje odra in skupinsko delo.",
                "G": "Vesel, a nagrade ni poznal; ponosen je.", "H": "Lahka, intimna glasba; besedilo ostaja v ospredju.",
                "I": "Zaenkrat ne: slabo poje, peti bi bilo še bolj intimno.", "J": "Nihče mu tega ni rekel; projekt je nastajal postopoma.",
                "K": "Ko ima temo ali stavek v glavi, se usede k listu; ni muka.",
            }, [
                ("Vous êtes nominé au prix Constantin, cela vous fait-il plaisir?", "G", "»Je suis ravi … je ne connaissais pas cette récompense.«"),
                ("Pour écrire, vous partez d’une idée principale et vous suivez un fil qui court facilement ou, au contraire, ce travail est-il difficile pour vous?", "K", "»ce n’est pas une galère«."),
                ("Quand on vous a dit «On va enregistrer un album de Grand Corps Malade», vous avez pris cela au sérieux?", "J", "»Personne ne m’a dit ça!«"),
                ("Le slam est un art collectif?", "F", "»c’est le partage de la scène et un travail de groupe«."),
                ("Dans vos règles du slam, vous déclarez: «un texte dit, égale un verre offert»?", "B", "Izvor izraza v barih, kjer organizator pripelje veliko ljudi."),
                ("Quand vous donnez un concert, vous slamez seulement?", "C", "»le slam pur et dur, sans musique … de la musique pour les grands spectacles«."),
                ("La musique qui accompagne vos chansons est très classique?", "H", "»une musique légère, intimiste«."),
                ("Vous slamez sur la ville de Saint-Denis. Pourquoi?", "A", "»J’y ai grandi et j’y vis toujours.«"),
                ("Est-ce que c’était à partir de mots pour guérir les douleurs que vous avez créé l’association Flow d’Encre?", "E", "Delavnice pisanja v bolnišnicah in zaporih."),
                ("Avez-vous l’intention aussi de chanter vos paroles dans un avenir proche ou lointain?", "I", "»Pas pour l’instant.« Odveč je D."),
            ], navodilo="Reliez les questions (marquées par des chiffres) aux réponses (marquées par des lettres). Attention: il y a plus de réponses que de questions."),
            REP("Le retour de Nat Tiengo", [
                ("Le titre qui résumerait le mieux cet extrait est", ["«Souvenirs d’une écrivaine célèbre».", "«Souvenirs d’un élève surdoué».", "«Souvenirs d’adolescence».", "«Souvenirs d’enfance»."], "C",
                 "Pripovedovalec se spominja let, ko je imel dvanajst let in več, šolskega izleta in prve simpatije."),
                ("À l’école, Nat", ["ne fréquentait pas beaucoup ses camarades.", "portait des vêtements très chers.", "aidait ses camarades à faire leurs devoirs.", "plaisait beaucoup aux garçons."], "A",
                 "»Isolée du reste du monde par un mur de livres«; med odmori je v knjižnici."),
                ("Tous les garçons de la classe", ["jouaient au foot pour séduire Odette.", "étaient trop timides pour aborder Odette.", "prenaient des photos d’Odette.", "étaient amoureux d’Odette."], "D",
                 "»il y avait Odette qui nous obsédait tous«; »comme des paparazzi« je le primera."),
                ("Au cours du voyage scolaire en Suisse, le narrateur", ["a invité Odette à aller se promener avec lui.", "avait l’intention de séduire Odette.", "a finalement réussi à parler à Odette.", "était impatient de pouvoir finalement se consacrer à la lecture."], "B",
                 "»allaient me permettre de déployer toute ma séduction«."),
                ("Pendant que le narrateur lisait Les Possédés de Dostoïevski, Nat l’a rejoint pour", ["lui tenir compagnie.", "lui demander d’être plus gentil avec elle.", "l’aider à aller chercher ses livres.", "lui emprunter un livre."], "D",
                 "»elle me demanda en bredouillant si j’avais un bouquin à lui prêter«."),
                ("Après cet épisode,", ["le narrateur et Nat ne se sont plus quittés de la journée.", "le narrateur a prêté plusieurs livres à Nat.", "le narrateur a changé son lit avec celui de Nat.", "le narrateur et Nat sont devenus un couple."], "B",
                 "Knjige sta si skrivaj izmenjevala pod blazino; čez dan sta se delala, da se ne poznata."),
                ("Après le départ de Nat, le narrateur", ["s’est renseigné auprès de ses camarades pour avoir de ses nouvelles.", "l’a rencontrée dans une librairie.", "a appris qu’elle travaillait dans une librairie.", "a commencé à sortir avec Odette."], "A",
                 "»J’interrogeai quelques copains de lycée.«"),
                ("Trouvez dans le texte l’équivalent de «la Suisse».", "la patrie du coucou", "16. vrstica."),
                ("Trouvez dans le texte l’équivalent de «j’étais sûr de gagner».", "ma victoire était assurée", "17.–18. vrstica."),
                ("Trouvez dans le texte l’équivalent de «Je trouvais Odette très ennuyeuse».", "Odette me paraissait bien fade.", "49. vrstica."),
            ], navodilo="Cochez la bonne réponse ou répondez aux questions conformément aux consignes."),
        ],
        "B": [
            MOT("Stop au harcèlement scolaire", [
                ("prendre", "prennent", "»souhaiter que« zahteva subjonctif."),
                ("se répéter", "se répètent", "Splošna resnica: sedanjik."),
                ("souffrir", "souffrent", "Sedanjik, 3. oseba množine."),
                ("subir", "subit", "»depuis qu’il est petit«: sedanjik za dejanje, ki traja."),
                ("recevoir", "reçoit", "Sedanjik, 3. oseba ednine."),
                ("être créé", "sera créée (sprejemljivo: va être créée)", "Prihodnost (»dès l’an prochain«), trpnik, ujemanje z »une journée«."),
                ("devoir", "doivent (sprejemljivo: devraient)", "Nasvet žrtvam."),
                ("ne pas essayer", "n’essaie pas (sprejemljivo: n’essaye pas)", "Nikalni velelnik 2. osebe ednine."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses.", poglavja=["sedanjik_fr", "subjonctif_fr"]),
            MOT("La fonte des glaciers de l’Ouest de l’Antarctique s’accélère", [
                ("publication", "publiée", "Deležnik, ujemanje z »une étude«."),
                ("rester", "reste", "»le reste de ces masses de glace«."),
                ("sûr", "sûrement", "Prislov ob glagolu."),
            ], navodilo="2.1 Complétez les espaces vides par le terme convenable tiré de la même famille de mots que le mot en italique.", poglavja=["besedisce_fr"]),
            TLC("La fonte des glaciers de l’Ouest de l’Antarctique s’accélère", [
                (["des", "de", "ø"], "B", "Pred pridevnikom v množini: de nombreux scientifiques."),
                (["Cette", "Cet", "Sa"], "A", "»étude« je ž. sp.: Cette étude."),
                (["rien", "pas", "aucun"], "C", "»sans aucun mécanisme«."),
                (["Tous", "Tout", "Toutes"], "C", "»Toutes nos simulations« (ž. sp. mn.)."),
                (["de", "à", "pour"], "A", "»avoir pour but de + nedoločnik«."),
            ], navodilo="2.2 Lisez attentivement le texte et cochez la bonne réponse.", poglavja=["cleni_fr", "zaimki_fr"]),
            TL("Insectes, algues, viandes artificielles… quel avenir dans notre assiette?", [
                ("humains (sprejemljivo: hommes / habitants / êtres)", "»9 milliards d’humains sur la Terre«."),
                ("en", "Gerondif: tout en préservant."),
                ("augmenter (sprejemljivo: croître)", "Prebivalstvo bo še raslo."),
                ("dont", "»la manière dont« (de la manière)."),
                ("aux", "»destinés aux enfants« (à + les)."),
                ("problème", "»poser un problème«."),
                ("Quelles", "»Quelles sont les solutions?« (ž. sp. mn.)."),
                ("goût", "»l’aspect et même le goût de la viande«."),
                ("riches", "»riches en vitamines«."),
                ("bonne (sprejemljivo: excellente)", "»une bonne solution«."),
            ], navodilo="Lisez attentivement le texte et complétez-le (un mot par espace).", poglavja=["besedisce_fr", "zaimki_fr"]),
        ],
    },
    2: {
        "A": [VOYAGES],
        "B": [
            REP("Les fraises", [
                ("De quel fruit parle-t-on dans cet enregistrement?", "De la fraise.", "»les fraises sont arrivées«."),
                ("À quel siècle ce fruit a-t-il été importé en France?", "Au 18ème siècle.", "Prinesel jih je mornariški častnik iz Čila."),
                ("Combien de variétés de ce fruit existe-t-il?", "Des centaines de variétés. (sprejemljivo: Une centaine de variétés.)", "»il existe des centaines de variétés«."),
                ("Quelle est la caractéristique de la variété appelée cigaline?", "Elle est très sucrée.", "»Elle est très sucrée, elle va bien dans une salade de fruits«."),
                ("En plus de la brillance et de la couleur du pédoncule, à quoi doit-on faire attention en choisissant ce fruit?", "À son parfum.", "»et puis le parfum surtout«."),
                ("Avec quel jus de fruit le chef cuisinier propose-t-il de combiner ce fruit?", "Avec le jus d’orange.", "»le jus d’orange par exemple«."),
                ("Après la recette avec la verveine, quel élément très inhabituel le chef cuisinier propose-t-il pour accompagner ce fruit?", "Du vinaigre (balsamique).", "»Plus étonnant, le vinaigre balsamique.«"),
                ("Quel type de dessert, combinant ce fruit à de la rhubarbe, le chef cuisinier propose-t-il?", "Une compote.", "»c’est une sorte de compote«."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions suivantes."),
        ],
    },
    3: [
        PIS("Courriel", "Pred kratkim ste se odločili, da boste pomagali osebi iz vašega okolja, ki se sooča s težavami. Napišite e-pošto svojemu prijatelju/svoji "
            "prijateljici iz Francije, v kateri predstavite to osebo in njene težave. Razložite tudi, zakaj ste se odločili, da ji pomagate in na kakšen način boste to storili.", [], "150–180", [
            "## Zgradba e-sporočila",
            ("Nagovor in novica.", "»J’ai décidé d’aider …«"),
            ("Predstavitev osebe in njenih težav.", "Opis v sedanjiku."),
            ("Zakaj si se odločil(a) pomagati.", "»parce que …«, »car …«"),
            ("Kako boš pomagal(a).", "Prihodnjik ali »je vais …«; pozdrav, 150–180 besed."),
        ], 15),
        COMP("Dans une composition, vous traiterez le sujet proposé.", [
            "Décrivez et comparez l’entourage familial des deux héroïnes du roman tout en donnant votre point de vue.",
        ], "250–300", [
            "## Načrt",
            ("Uvod: Lou in No, dve dekleti iz različnih svetov.", "Teza."),
            ("Lou: družina z domom, a zaznamovana z materino depresijo po smrti hčerke; oče, ki se trudi.", "Konkretni prizori."),
            ("No: mati, ki je ni marala, odraščanje pri starih starših in v ustanovah, življenje na cesti.", "Primeri iz romana."),
            ("Primerjava in tvoje mnenje o pomenu družine.", "250–300 besed."),
        ], 20, delo="Delphine de Vigan: «No et moi»"),
    ],
}
