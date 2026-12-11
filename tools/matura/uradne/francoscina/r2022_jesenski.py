# Francoščina, jesenski rok 2022 (M222-261-1-1/2/3, samo osnovna raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M222-261-1-4; razlage so naše.
LETO, ROK = 2022, "jesenski"
DATUM = "torek, 30. avgust 2022"
RIC = {
    "OR": {1: "https://www.ric.si/mma/M222-261-1-1.pdf/2023040312532032/?m=1680519200", 2: "https://www.ric.si/mma/M222-261-1-2.pdf/2023040312532142/?m=1680519201", 3: "https://www.ric.si/mma/M222-261-1-3.pdf/2023040312532144/?m=1680519201"},
    "ocenjevanje": "https://www.ric.si/mma/M222-261-1-4.pdf/2023040312532436/?m=1680519204",
    "posnetek": None,
}
TOCKE = {("OR", 1): 46, ("OR", 2): 18, ("OR", 3): 35}

VIRI = {
    "Elena Vavilova, l’espionne russe qui a passé vingt ans dans la peau d’une Américaine": ("D’après: letemps.ch",
        "Članek o knjigi nekdanje ruske vohunke, ki je z možem dvajset let živela v ZDA pod lažno identiteto."),
    "Théâtre immersif: le public au cœur de l’action": ("D’après: femmeactuelle.fr, 2019",
        "Članek o imerzivnem gledališču, kjer se gledalci prosto gibljejo po prizorišču. Trditve V/F in vstavljanje manjkajočih delov povedi."),
    "La Chine fête ses 70 ans": ("D’après: 1jour1actu.com, 2019", "Članek ob 70-letnici Ljudske republike Kitajske. Vrzeli z besedami iz nabora (nekaj jih je odveč)."),
    "Ce que les garçons aiment chez les filles…": ("D’après: Okapi Nº1060", "Pismo bralke in odgovor revije. Glagoli v oklepajih v ustrezni obliki."),
    "Secourir les baigneurs: un sport qui peut s’apprendre jeune!": ("D’après: 1jour1actu.com, 2019", "Reportaža o otrocih, ki se v Avstraliji učijo reševanja iz vode. Besedilo z vrzelmi (ena beseda)."),
    "Arrondissements": ("TV5, 10/4/2019", "Radijski prispevek o pariških okrožjih (arrondissements) in njihovih značilnostih."),
    "Superstition": ("TV5, 22/5/2019", "Turška pisateljica pripoveduje, kako je v Franciji skrivala svoja vraževerja."),
}

OR = {
    1: {
        "A": [
            REP("Elena Vavilova, l’espionne russe qui a passé vingt ans dans la peau d’une Américaine", [
                ("À quelle occasion est paru l’article que vous venez de lire?", "À l’occasion de la parution du livre «La femme qui savait garder des secrets».",
                 "»C’est le genre d’anecdote que l’on trouve dans le livre … récemment publié à Moscou.«"),
                ("Quel était le faux prénom du mari d’Elena?", "Donald.", "»leurs parents ne s’appelaient pas Tracey et Donald, mais Elena et Andreï«."),
                ("Quelle organisation a envoyé Elena en mission à l’étranger?", "Le KGB.", "»ils travaillaient pour le KGB«."),
                ("Quand Elena et son mari ont-ils arrêté leurs activités professionnelles à l’étranger?", "En 2010.", "»démasqués par le FBI en 2010«."),
                ("Comment Elena et son mari ont-ils été accueillis quand ils sont retournés en Russie?", "Ils ont été reçus et décorés en grande pompe par Vladimir Poutine.",
                 "»reçus et décorés en grande pompe par Vladimir Poutine«."),
                ("Quels sont les deux adjectifs par lesquels Elena qualifie ses activités professionnelles à l’étranger?", "Monotones et pas très intéressantes.",
                 "»Notre travail était monotone, et pas toujours très intéressant.«"),
                ("Pourquoi Alexandre Poteev a-t-il vraisemblablement trahi Elena et son mari?", "Pour obtenir l’asile pour lui et sa famille.",
                 "»en échange de l’asile pour lui et sa famille«."),
                ("Dans quelle ville Elena et son mari ont-ils suivi leur entraînement pour espions?", "À Moscou.", "»avant de les envoyer à Moscou, où d’autres maîtres espions …«"),
                ("Trouvez entre les lignes 24 et 35 l’équivalent de «se faire remarquer».", "attirer l’attention", "»sans attirer l’attention des autorités«."),
                ("Dans la phrase «En échange, on y découvre l’histoire de quelques missions…», le pronom «y» renvoie à:", "Dans le livre de Vavilova.",
                 "»y« nadomešča krajevno dopolnilo »dans le livre de Vavilova« iz prejšnjega stavka."),
            ], navodilo="1.1 Répondez aux questions. 1.2 Répondez conformément aux consignes."),
            VF("Théâtre immersif: le public au cœur de l’action", [
                ("Les spectateurs sont assis pendant le spectacle.", "F", "»il n’y a ni quatrième mur, ni sièges ni scène«."),
                ("Les endroits où se déroulent les pièces ne sont pas connus d’avance.", "V", "»dans des lieux de toute nature, tenus secrets«."),
                ("Les spectateurs n’ont pas d’influence sur le spectacle.", "F", "»au risque de modifier le cours de l’histoire«."),
                ("Le théâtre immersif ne ressemble à aucune autre forme d’art.", "F", "»Proche de l’art de rue«."),
            ], navodilo="2.1 Indiquez si les affirmations sont VRAIES (V) ou FAUSSES (F)."),
            REL("Théâtre immersif: le public au cœur de l’action", {
                "A": "fait partie de la magie de ces pièces", "B": "les partager sur les réseaux sociaux",
                "C": "trop souvent réservé à une élite", "D": "cette nouvelle forme théâtrale séduit les marques",
            }, [
                ("«Ces spectacles démocratisent le théâtre (5) _____.»", "C", "Demokratizirati nekaj, kar je bilo »réservé à une élite«."),
                ("«Pouvoir parler aux personnages (6) _____.»", "A", "Manjka povedek: »… fait partie de la magie de ces pièces«."),
                ("«Portée par le succès des escape games, (7) _____.»", "D", "Odstavek govori o podjetjih; manjka osebek in povedek."),
                ("«… ils n’ont qu’une envie: (8) _____»", "B", "Za dvopičjem nedoločnik: les partager sur les réseaux sociaux (les = zgodbe)."),
            ], navodilo="2.2 Remplissez les espaces de 5 à 8 avec les phrases qui manquent de A à D."),
        ],
        "B": [
            TL("La Chine fête ses 70 ans", [
                ("fondée", "Deležnik ob »sa république« (ž. sp.)."),
                ("cet", "»anniversaire« je moškega spola in se začne z samoglasnikom: cet."),
                ("ancien", "Pridevnik ob »pays« (m. sp.)."),
                ("comme", "Primerjava: fonctionner comme."),
                ("choisit", "Sedanjik, 3. oseba ednine (C’est lui qui … choisit)."),
                ("reste", "»il ne reste plus que cinq pays«."),
                ("qui", "Oziralni zaimek v vlogi osebka."),
                ("accès", "»avoir accès à«."),
                ("critiquer", "»avoir le droit de« + nedoločnik."),
                ("réduire", "»veut« + nedoločnik."),
            ], navodilo="Complétez les phrases avec les mots proposés: critique, cette, réduire, choisit, critiquer, fondée, reste, accès, réduction, fabriquée, comme, fondation, ancien. Attention: il y a plus de mots que de réponses correctes.",
               poglavja=["besedisce_fr"]),
            MOT("Ce que les garçons aiment chez les filles…", [
                ("croire", "crois", "Sedanjik, 1. oseba ednine."),
                ("préférer", "préfèrent", "Sedanjik; é → è pred nemim končajem."),
                ("vouloir", "voudront", "Po »quand« v prihodnosti francoščina rabi futur."),
                ("Apprendre", "Apprends", "Velelnik 2. osebe ednine (tikanje)."),
                ("avoir", "ont", "Sedanjik, 3. oseba množine."),
                ("se sentir", "se sentent", "Sedanjik povratnega glagola."),
                ("connaître", "connaît / connait", "Z »on« glagol v 3. osebi ednine; obe pisavi sta pravilni."),
                ("sortir", "sortent", "Sedanjik, 3. oseba množine (osebek »des filles«)."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses.", poglavja=["sedanjik_fr", "prihodnjik_pogojnik_fr"]),
            TL("Secourir les baigneurs: un sport qui peut s’apprendre jeune!", [
                ("où", "Oziralni prislov za kraj: En Australie, où ils vivent."),
                ("Sur", "»Sur la tête«."),
                ("son / l’", "»l’enseignement de son instructrice«: pred samoglasnikom son tudi v ž. sp."),
                ("qui", "Oziralni zaimek v vlogi osebka."),
                ("que", "Primerjava: aussi grande que."),
                ("par", "Trpnik: surveillées par."),
                ("à", "»à pied«."),
                ("d’", "»avoir envie de«."),
                ("On", "»On travaille par groupes«."),
                ("En", "»En attendant«."),
            ], navodilo="Complétez le texte (un mot par espace).", poglavja=["besedisce_fr", "zaimki_fr"]),
        ],
    },
    2: {
        "A": [
            VF("Arrondissements", [
                ("La journaliste compare les arrondissements de Paris à une fleur.", "F", "»Paris est un escargot«."),
                ("Chaque arrondissement a un maire.", "V", "»une division administrative avec, à sa tête, un maire élu«."),
                ("Les Champs Élysées se trouvent dans le 18ème arrondissement.", "F", "V 8.; v 18. je Sacré-Cœur."),
                ("Les populations riches habitent dans l’ouest parisien.", "V", "»À l’ouest, il y a les riches.«"),
                ("Les quartiers chics sont dans le 6ème arrondissement.", "F", "Arhetip meščanskega okrožja je 16."),
                ("L’est parisien est caractérisé par une population ouvrière.", "V", "»à l’est, les ouvriers sous la fumée«."),
                ("C’est dans le 13ème arrondissement qu’on retrouve un univers chinois.", "V", "»Le 13ème pour le Parisien, c’est Chinatown.«"),
                ("Les jeunes aiment bien le 11ème arrondissement.", "V", "»attirent les populations jeunes et créatives«."),
                ("Paris était déjà réparti en arrondissements en 1785.", "F", "Okrožja so nastala leta 1795."),
                ("Au début, les arrondissements se trouvaient seulement d’un côté de la Seine.", "F", "»répartis en deux lignes séparées par la Seine«."),
            ], navodilo="Écoutez attentivement l’enregistrement et indiquez si les affirmations suivantes sont vraies (V) ou fausses (F)."),
        ],
        "B": [
            REP("Superstition", [
                ("Quelle est la nationalité de la narratrice?", "Turque.", "»Sedef Ecer est Turque«."),
                ("Qui racontait des histoires à la narratrice, quand elle était petite?", "Sa grand-mère.", "»sortis tout droit des contes de ma grand-mère«."),
                ("À son arrivée en France, elle", ["voulait cacher ses superstitions.", "expliquait avec fierté toutes ses superstitions.", "a oublié toutes ses superstitions d’enfance."], "A",
                 "»il fallait que je trouve un moyen de dissimuler mes petites manies«."),
                ("Quand elle frappe trois fois sur du bois, cela signifie qu’elle est", ["triste.", "contente.", "embarrassée."], "B", "»à chaque fois que j’étais contente …«"),
                ("Pour se sentir bien, elle doit", ["se regarder dans un miroir.", "téléphoner à un moment précis.", "ranger ses chaussures."], "C",
                 "Čevlji obrnjeni narobe ji prinašajo nesrečo."),
                ("Pour ne pas perdre ses amis, elle ne doit jamais", ["dire Machallah.", "accepter un couteau.", "faire tomber un miroir."], "B",
                 "»je n’avais jamais pris un couteau des mains de quelqu’un, de peur de me fâcher«."),
                ("Quand quelqu’un dort sous un figuier, elle commence à", ["rire.", "pleurer.", "chanter."], "C", "»je chantais à tue-tête à l’heure de la sieste«."),
                ("Il ne faut pas se regarder dans un miroir", ["le matin.", "après midi.", "après minuit."], "C", "»se regarder dans le miroir après minuit«."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions suivantes ou cochez la bonne réponse."),
        ],
    },
    3: [
        PIS("Courriel", "Votre ami(e) français(e) passe le bac dans deux mois et il/elle gère mal le stress de cet examen. Il/elle vous a écrit "
            "un mail où il/elle a mentionné ses problèmes. Vous lui répondez en décrivant comment vous vous êtes préparé/e à votre épreuve du bac "
            "et quelle matière vous a posé le plus de difficultés et pourquoi. Donnez-lui deux conseils pour mieux gérer son stress.", [], "120–150", [
            "## Zgradba e-sporočila",
            ("Nagovor in odziv na njegovo pismo.", "»Merci pour ton message, je comprends ton stress …«"),
            ("Kako si se pripravljal(a) na maturo.", "Passé composé: »J’ai fait un planning …«"),
            ("Najtežji predmet in zakaj.", "»C’est la physique qui m’a posé le plus de difficultés parce que …«"),
            ("Dva nasveta proti stresu.", "Velelnik: »Fais des pauses«, »Dors bien«."),
            ("Spodbuda in pozdrav.", "120–150 besed."),
        ], 15),
        COMP("Dans une composition, vous traiterez un des deux sujets proposés.", [
            "Vivre et travailler à l’étranger, c’est mon rêve.",
            "Choisir son métier, une décision difficile. Commentez cette affirmation.",
        ], "220–250", [
            "## Načrt za drugo temo (izbira poklica)",
            ("Uvod: mladi se morajo zgodaj odločiti.", "Postavi vprašanje."),
            ("Zakaj je težko: veliko možnosti, pričakovanja staršev, negotov trg dela.", "Argumenti s primeri."),
            ("Kaj pomaga: prakse, pogovori, poklicno svetovanje, lastni interesi.", "»Pour bien choisir, il faut …«"),
            ("Sklep: odločitev ni dokončna.", "220–250 besed."),
            "Pri prvi temi pojasni, kam bi šel/šla, zakaj, prednosti in težave življenja v tujini.",
        ], 20),
    ],
}
