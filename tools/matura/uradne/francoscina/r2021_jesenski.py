# Francoščina, jesenski rok 2021 (M212-261-1-1/2/3, samo osnovna raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M212-261-1-4; razlage so naše.
LETO, ROK = 2021, "jesenski"
DATUM = "ponedeljek, 30. avgust 2021"
RIC = {
    "OR": {1: "https://www.ric.si/mma/M212-261-1-1.pdf/2022040407574479/?m=1649051864", 2: "https://www.ric.si/mma/M212-261-1-2.pdf/2022040407574484/?m=1649051864", 3: "https://www.ric.si/mma/M212-261-1-3.pdf/2022040407574453/?m=1649051864"},
    "ocenjevanje": "https://www.ric.si/mma/M212-261-1-4.pdf/2022040412583931/?m=1649069919",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2022040413001278",
}
TOCKE = {("OR", 1): 41, ("OR", 2): 18, ("OR", 3): 35}

VIRI = {
    "On a testé un restaurant étoilé Michelin à 38 euros": ("D’après: leparisien.fr, 2018", "Novinar preizkusi pariško restavracijo Pertinence z Michelinovo zvezdico in menijem za 38 evrov."),
    "Nouveau bac: chez les futurs candidats, le grand oral fait débat": ("D’après: leparisien.fr, 2018",
        "Dijaki liceja Voltaire o novem ustnem delu mature; trditve je treba povezati z imeni."),
    "Dans le monde, 62 millions de jeunes filles ne vont pas à l’école": ("D’après: 1jour1actu.com, 2017",
        "Intervju z avtorico knjige »Girl Rising« o dekletih brez dostopa do šolanja. Vrzeli z besedami iz nabora."),
    "Loin des yeux, loin du cœur": ("D’après: Okapi N°1019", "Pismo bralke, ki izgublja najboljšo prijateljico, in odgovor revije. Glagoli v ustrezni obliki."),
    "À Nantes, un resto pas comme les autres!": ("D’après: 1jour1actu.com", "Reportaža o restavraciji Le Reflet, kjer delajo ljudje z Downovim sindromom. Vrzeli in besedotvorje."),
    "Idées vacances": ("France Info, 23/4/2017", "Radijski prispevek s štirimi turističnimi ponudbami (Yonne, Turčija, Mauritius, Kostarika)."),
    "Le paludisme": ("France Info, 10/7/2017", "Radijski prispevek o odpravi proti malariji ob reki Zambezi."),
}

OR = {
    1: {
        "A": [
            REP("On a testé un restaurant étoilé Michelin à 38 euros", [
                ("Qu’est-ce qui a été édité il y a très peu de temps?", "Le guide Michelin 2018.", "»l’édition du guide Michelin 2018 qui vient d’être publié«."),
                ("Combien de temps a-t-il fallu attendre aux tout premiers clients pour pouvoir manger à la Pertinence?", "Deux ou trois jours.", "»Deux ou trois jours minimum«; zdaj več tednov."),
                ("Combien de chefs cuisinent dans ce restaurant?", "Deux.", "»un couple de chefs venus du Japon et de Malaisie«."),
                ("Qu’est-ce que les clients commandent le plus le jour où les journalistes ont testé ce restaurant?", "Le menu à 38 euros.", "»Le menu à 38 euros fait l’unanimité«."),
                ("Pourquoi le menu n’est-il jamais le même?", "Car il change en fonction des produits frais achetés quotidiennement.", "»en fonction des produits frais que les chefs achètent quotidiennement«."),
                ("Combien d’autres fonctions le maître d’hôtel exerce-t-il?", "Trois.", "»hôte d’accueil, serveur et sommelier«."),
                ("Avec quoi l’entrée est-elle décorée?", "Avec des pétales de fleur jaune.", "»ses pétales de fleur jaune délicatement posés«."),
                ("Où trouverait-on plus habituellement le plat principal servi à la Pertinence?", "Dans une brasserie.", "»un grand classique de la brasserie«."),
                ("Par quoi l’auteur de cet article a-t-il été agréablement surpris à la fin du repas?", "Par le dessert.", "»vient … admirablement terminer l’expérience culinaire«."),
                ("Citez les deux boissons que l’auteur de cet article a bues dans ce restaurant.", "Du vin et de l’eau pétillante.", "14 € za vino in 8 € za gazirano vodo."),
            ], navodilo="Répondez aux questions."),
            REL("Nouveau bac: chez les futurs candidats, le grand oral fait débat", {
                "Megane": "18 ans, terminale S", "Stella": "18 ans, terminale S", "Oumou": "19 ans", "Juan": "17 ans", "Ulysse": "1re L",
                "Ange": "1re S", "Sïam": "3e, 14 ans", "Cassi": "3e", "Brian": "collège Voltaire",
            }, [
                ("Mon succès à l’oral dépendra du thème.", "Cassi", "»Si le sujet me passionne, je m’en sortirai.«"),
                ("Mon oral ne s’est pas bien passé.", "Stella", "»son échec à l’oral du bac français … J’ai eu 9«. (Megane je dobila 8, a o tem ne govori sama.)"),
                ("Je trouve que les premiers candidats seront avantagés.", "Juan", "»Si t’es le premier à passer, ça va.«"),
                ("Je n’ai pas peur de l’oral car une bonne expression orale nous sera utile dans notre travail.", "Sïam", "»ça nous sert pour réussir dans la vie active«."),
                ("Je trouve dommage que l’on privilégie l’oral par rapport à l’écrit.", "Ulysse", "»on se dirige … vers un amoindrissement de l’écrit«."),
                ("Je pense que je réussirai mieux à l’oral qu’à l’écrit.", "Brian", "»À l’écrit, je fais pas mal de fautes. Mais à l’oral, je ne suis pas mauvais«."),
                ("Je suis favorable à ce changement de l’oral car nous serons notés par plusieurs profs.", "Oumou", "»L’avantage d’avoir un jury de trois personnes«."),
            ], navodilo="Associez les affirmations suivantes (marquées par des chiffres) aux prénoms appropriés."),
        ],
        "B": [
            TL("Dans le monde, 62 millions de jeunes filles ne vont pas à l’école", [
                ("nombreux", "»dans de nombreux pays«."),
                ("qui", "Oziralni zaimek v vlogi osebka."),
                ("dont", "»être victime de« → dont."),
                ("le", "Gérondif z zaimkom: en le regardant (le = dokumentarec)."),
                ("leurs", "»raconter leurs histoires« (več deklet, več zgodb)."),
                ("pendant", "»pendant son enfance«."),
                ("vivent", "Sedanjik, 3. oseba množine (les enfants qui vivent)."),
                ("réfléchir", "»pour réfléchir aux solutions«."),
            ], navodilo="Complétez les phrases avec les mots proposés: nombreux, améliorer, dont, leurs, vivent, réfléchir, pendant, comme, depuis. Attention: il y a plus de mots que de réponses correctes.",
               poglavja=["besedisce_fr", "zaimki_fr"]),
            MOT("Loin des yeux, loin du cœur", [
                ("ne pas répondre", "ne répond pas", "Zanikanje okoli spregane oblike."),
                ("connaître", "connais", "Sedanjik, 2. oseba ednine."),
                ("ne plus vivre", "ne vit plus", "Z »on« 3. oseba ednine."),
                ("se créer", "se crée", "Povratni glagol v sedanjiku."),
                ("ne pas vouloir", "ne veut pas", "»Ce qui ne veut pas dire …«"),
                ("devoir", "dois / devras", "Sedanjik ali prihodnjik."),
                ("Essayer", "Essaie / Essaye", "Velelnik 2. osebe ednine: brez -s."),
                ("revoir", "revoir", "»propose-lui de vous revoir«: nedoločnik."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses.", poglavja=["sedanjik_fr"]),
            TL("À Nantes, un resto pas comme les autres!", [
                ("qui", "Oziralni zaimek v vlogi osebka."),
                ("son / l’", "»depuis son ouverture«."),
                ("en", "Gérondif: en les accueillant."),
                ("à", "»on aide à préparer les plats«."),
                ("de", "»difficile pour … de s’intégrer«."),
            ], navodilo="3.1 Lisez le texte et complétez-le (un mot par espace).", poglavja=["besedisce_fr", "zaimki_fr"]),
            MOT("À Nantes, un resto pas comme les autres!", [
                ("fonctionner", "fonctionnement", "Za »Le« samostalnik: le fonctionnement du restaurant."),
                ("lire", "lecture", "Naštevanje samostalnikov: mémorisation, écriture, lecture."),
                ("travailler", "travail", "»un super travail«."),
            ], navodilo="3.2 Complétez les espaces vides par le terme convenable tiré de la même famille de mots que les mots en italique.",
               poglavja=["besedisce_fr"]),
        ],
    },
    2: {
        "A": [
            VF("Idées vacances", [
                ("La première offre est un séjour de 10 jours dans l’Yonne.", "F", "Gre za vikend, »pendant ces deux jours«."),
                ("Les clients pourront y faire beaucoup d’activités en plein air.", "V", "Kanu, kvad, jahanje, plezanje …"),
                ("Toutes les activités seront payantes.", "F", "»soit gratuitement, soit à demi-tarif«."),
                ("Pour le deuxième séjour proposé, en Turquie, les clients seront logés seulement chez l’habitant.", "F", "Tudi štiri noči v hotelu s 3 zvezdicami."),
                ("Ce séjour se fera à partir de l’aéroport de Paris.", "F", "»Départ en avion depuis de nombreuses villes de province.«"),
                ("Le troisième séjour sur l’île Maurice dure 10 jours.", "V", "»dix jours et dix nuits«."),
                ("Le prix n’est pas le même pour deux personnes qui voyagent ensemble.", "V", "2876 € za prvega, 844 € za spremljevalca."),
                ("L’avion est compris dans le prix du séjour.", "V", "»Les vols sont évidemment inclus«."),
                ("Le prix du dernier séjour au Costa Rica est de 1800 €.", "F", "»à partir de 1900 € par personne«."),
                ("Le vol est inclus dans ce prix.", "F", "Letalo je treba doplačati (895 €)."),
            ], navodilo="Écoutez attentivement l’enregistrement et indiquez si les affirmations suivantes sont vraies (V) ou fausses (F)."),
        ],
        "B": [
            REP("Le paludisme", [
                ("Combien de personnes au moins sont touchées tous les ans par le paludisme?", "Un million.", "»au moins 1 million de personnes«."),
                ("Dans combien de pays les membres de l’association vont-ils partir?", "Dans six pays.", "»vont traverser six pays«."),
                ("Pour lutter contre le paludisme en Afrique, la moustiquaire est", ["une bonne solution.", "une solution moyenne.", "une mauvaise solution."], "A",
                 "»un moyen simple, peu onéreux et pourtant très efficace«."),
                ("Au Mozambique, cette maladie est toujours très présente à cause", ["de la chaleur.", "de la mauvaise hygiène de la population.", "des inondations."], "C",
                 "»les crues régulières du Zambèze qui entraînent de fortes inondations«."),
                ("Le Mozambique et l’Angola n’ont pas accordé beaucoup d’importance à cette maladie dans le passé à cause", ["du manque de médecins.", "du prix des médicaments.", "de la guerre."], "C",
                 "»secoués par la guerre pendant des décennies«."),
                ("Les gélules permettant de lutter contre cette maladie doivent être prises pendant", ["un jour.", "trois jours.", "sept jours."], "B", "»une gélule par jour pendant trois jours«."),
                ("En Angola, certains villages sont aujourd’hui difficilement accessibles à cause", ["des mines antipersonnelles.", "du manque d’infrastructure.", "du manque de moyens de transports."], "A",
                 "»beaucoup de mines antipersonnelles, c’est toujours le cas aujourd’hui«."),
                ("Hervé Verhoosel appelle aussi le paludisme", ["la maladie mortelle.", "le tueur silencieux.", "la maladie moustiquaire."], "B", "»le paludisme est un tueur silencieux«."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions suivantes ou cochez la bonne réponse."),
        ],
    },
    3: [
        PIS("Lettre personnelle", "Dans la rubrique «Courrier des lecteurs» où les lecteurs exposent leurs problèmes et demandent conseil, vous venez de lire "
            "le message suivant:\n\n«Depuis le début de l’année, j’ai déjà été absente 36 jours. Je préfère rester dans le parc à côté du lycée que d’aller en cours. "
            "Je n’ai pas le goût aux études et les cours me dépriment. Que faire pour trouver la motivation?» Charlotte, 17 ans\n\n"
            "Dans une lettre personnelle, répondez à Charlotte et donnez-lui quatre conseils différents pour résoudre son problème.", [], "120–150", [
            "## Zgradba osebnega pisma",
            ("Kraj in datum, nagovor »Chère Charlotte,«.", "Tikanje."),
            ("Razumevanje: »J’ai lu ton message et je comprends …«.", "Kratek uvod."),
            ("Štirje različni nasveti.", "Velelnik in »tu pourrais«: pogovor s profesorjem, cilj po maturi, učna skupina, šport."),
            ("Spodbuda in pozdrav.", "120–150 besed."),
        ], 15),
        COMP("Dans une composition, vous traiterez un des deux sujets proposés.", [
            "La France, le pays de mes rêves",
            "Interdire les portables à l’école, c’est… inimaginable! Commentez cette affirmation.",
        ], "220–250", [
            "## Načrt za drugo temo (prepoved telefonov v šoli)",
            ("Uvod: Francija je telefone v šolah prepovedala.", "Postavi vprašanje."),
            ("Proti prepovedi: varnost, iskanje informacij, aplikacije za učenje.", "Argumenti."),
            ("Za prepoved: zbranost, manj nadlegovanja, več pogovora med odmori.", "»Néanmoins, …«"),
            ("Sklep: lastno stališče (npr. pravila namesto prepovedi).", "220–250 besed."),
            "Pri prvi temi opiši, kaj te v Franciji privlači (jezik, kultura, kraji, hrana) in kaj bi tam rad(a) počel(a).",
        ], 20),
    ],
}
