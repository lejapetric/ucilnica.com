# Francoščina, jesenski rok 2016 (M162-261-1-1/2/3 osnovna, M162-262-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M162-261-1-4; razlage so naše.
LETO, ROK = 2016, "jesenski"
DATUM = "petek, 26. avgust 2016"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m162-261-1-1/2017040714245520/?m=1491567854", 2: "https://www.ric.si/mma/m162-261-1-2/2017040714245643/?m=1491567856", 3: "https://www.ric.si/mma/m162-261-1-3/2017040714245783/?m=1491567856"},
    "VR": {1: "https://www.ric.si/mma/m162-262-1-1/2017040714245914/?m=1491567858", 2: "https://www.ric.si/mma/m162-262-1-2/2017040714250005/?m=1491567860", 3: "https://www.ric.si/mma/m162-262-1-3/2017040714250181/?m=1491567860"},
    "ocenjevanje": "https://www.ric.si/mma/m162-261-1-4/2017040714245883/?m=1491567858",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2017041113201701",
}
TOCKE = {("OR", 1): 44, ("OR", 2): 18, ("OR", 3): 35, ("VR", 1): 46, ("VR", 2): 18, ("VR", 3): 35}

VIRI = {
    "Jean-Jacques Goldman": ("D’après: lexpress.fr", "Intervju s pevcem in avtorjem Jean-Jacquesom Goldmanom; dva odgovora sta odveč."),
    "Vit-on vraiment dans l’insécurité?": ("D’après: Okapi, novembre 2013", "Članek o občutku negotovosti in kriminalu v Franciji."),
    "À 12 ans, Tatiana a traversé la Manche en kayak": ("D’après: 1jour1actu.com, 2013", "Intervju z dvanajstletno kajakašico, ki je preplula Rokavski preliv. Izbirne vrzeli in besedotvorje."),
    "Halte aux insultes": ("D’après: Okapi Nº944", "Bralsko pismo dekleta, ki jo pogosto žalijo, in odgovor. Glagoli v ustrezni obliki."),
    "Secours en avalanche, comment ça marche?": ("D’après: Okapi Nº954", "Članek o reševanju iz plazov. Besedilo z vrzelmi (ena beseda)."),
    "L’écrivaine suisso-gabonaise Bessora publie son sixième roman": ("D’après: Jeune Afrique, mars 2007", "Portret pisateljice Bessore, hčerke gabonskega politika in švicarske matere."),
    "Une mort très douce": ("Simone de Beauvoir, «Une mort très douce»", "Odlomek iz romana: pripovedovalka opisuje nesrečno življenje in zakon svoje matere."),
    "Le mariage de Martine": ("D’après: «Histoires inédites du Petit Nicolas»", "Mali Nikolaj na sestrični poroki. Glagoli v preteklem času."),
    "L’histoire du Coca": ("D’après: Okapi Nº828", "Članek o nastanku Coca-Cole. Besedotvorje, sopomenke in protipomenke."),
    "Le rat, ami ou ennemi?": ("D’après: Okapi Nº834", "Članek o podganah kot hišnih ljubljenčkih in laboratorijskih živalih. Besedilo z vrzelmi (ena beseda)."),
    "L’asperge": ("France Info, 18/4/2013", "Kulinarični radijski prispevek o šparglju: izbira, priprava, kuhanje in recepti."),
    "La pêche": ("France Info, 24/2/2013", "Radijski intervju z zgodovinarjem Bartoloméjem Bennassarjem o njegovi strasti do ribolova."),
}

ASPERGE = VF("L’asperge", [
    ("L’asperge est un légume d’été.", "F", "»le légume qui symbolise … l’arrivée du printemps«."),
    ("Trois variétés d’asperge sont mentionnées dans cet extrait.", "V", "Bela, rožnata in zelena."),
    ("Pour acheter de bonnes asperges, il faut regarder leur couleur.", "F", "Gledamo glavico: »le bourgeon doit être bien fermé«."),
    ("Avant de les préparer, il est conseillé de couper le pied de l’asperge.", "V", "»couper une bonne partie de la base«."),
    ("Les asperges blanches ne s’épluchent pas.", "F", "Ne lupimo zelenih, bele in rožnate pa."),
    ("Il est recommandé de les faire cuire à la verticale.", "V", "»les cuire debout dans un faitout«."),
    ("Les asperges vertes demandent la cuisson la plus longue.", "F", "Zelene 5–6 minut, bele in rožnate okoli 20."),
    ("Le chef cuisinier propose de servir les asperges vertes avec une sauce.", "F", "Omako ravigote priporoča k belim."),
    ("La tarte d’asperges proposée dans cet extrait est combinée avec du fromage.", "V", "»une tarte d’asperges vertes au chèvre … fromage frais et feta«."),
    ("Le titre du livre mentionné dans cet extrait est Cuisiner, c’est bon.", "F", "Knjiga je »Cuisinez! C’est la saison!«."),
], navodilo="Écoutez attentivement l’enregistrement et indiquez si les affirmations suivantes sont vraies (V) ou fausses (F).")

OR = {
    1: {
        "A": [
            REL("Jean-Jacques Goldman", {
                "A": "Njihov največji ponos: nosi njuni imeni, Ruth in Moïshé.", "B": "Res je; bolj ga vodijo dvomi kot gotovosti.",
                "C": "Navezanost je relativna; brat je zgodaj odšel od doma.", "D": "Francoski pevec zabavne glasbe; malo se počuti pevca.",
                "E": "Rad hodi in opazuje ljudi; to ga pripelje do pesmi.", "F": "Seveda; zaupati je treba videzu.",
                "G": "Besede so lahko najlepša resničnost ali najhujša maska.", "H": "Stara država, a odprta in najmanj rasistična.",
                "I": "Žal; ganjen je, ko njegove pesmi pojejo veliki glasovi.", "J": "Doma je bila vera »opij ljudstva«.",
                "K": "Trenutek čustev; ravnovesje besed, not, aranžmaja in izvajalca.", "L": "Čut za vrednote in ljubezen do Francije.",
            }, [
                ("Dans vos textes, on parcourt des rues, des chemins, des routes. … Êtes-vous le passant d’En passant?", "E", "»J’adore marcher, oui.«"),
                ("Vous n’apportez jamais de jugements de valeur dans vos chansons?", "B", "»Je suis plus habité par les doutes que par les certitudes.«"),
                ("Vous écrivez qu’«on ne ment qu’avec des mots».", "G", "»Les mots peuvent être … le pire des masques.«"),
                ("Qu’est-ce qu’une chanson réussie?", "K", "»Un moment d’émotion. Une connivence partagée.«"),
                ("Comment vous définiriez-vous?", "D", "»Je suis un chanteur français de variétés«."),
                ("Vous évoquez vos parents dans Bonne Idée. Ont-ils été étonnés?", "A", "»Leur plus grande fierté, c’est que je revendique leurs prénoms«."),
                ("Que vous ont appris vos parents, Ruth et Moïshé?", "L", "»Le sens des valeurs. L’amour de la France.«"),
                ("Vous ont-ils élevé dans la religion juive?", "J", "»la foi était «l’opium du peuple»!«"),
                ("Une biographie paraît bientôt sur Pierre, votre frère … Pierre est-il vibrant en vous?", "C", "»Mon attachement est relatif.«"),
                ("Comment voyez-vous la France d’aujourd’hui?", "H", "»C’est un vieux pays …« Odveč sta F in I."),
            ], navodilo="Reliez les questions (marquées par des chiffres) aux réponses (marquées par des lettres). Attention: il y a plus de réponses que de questions."),
            REL("Vit-on vraiment dans l’insécurité?", {
                "A": "Mediji in politiki ter »učinek povečevalnega stekla«.", "B": "Manj umorov, a več tatvin v potrošniški družbi.",
                "C": "Strah pred nepredvidljivim nasiljem in nevljudnost.", "D": "Varnost zagotavlja država: policija, žandarmerija, sodstvo.",
            }, [
                ("Quelles sont les formes de violence qui effraient le plus les gens?", "C", "»une violence gratuite, imprévisible, surtout … contre les plus fragiles«."),
                ("Qui peut assurer notre sécurité?", "D", "»C’est l’État qui garantit la sécurité des citoyens«."),
                ("La délinquance officielle a-t-elle changé de forme au fil du temps?", "B", "»notre perception de la délinquance a évolué«: manj umorov, več kraj telefonov."),
                ("Par qui le thème de l’insécurité est-il le plus souvent repris?", "A", "Mediji (»très vendeur«) in politiki."),
            ], navodilo="2.1 Associez les questions suivantes (marquées par des chiffres) aux paragraphes correspondants (marqués par des lettres) – une question par texte."),
            VF("Vit-on vraiment dans l’insécurité?", [
                ("À Nice, un voleur s’est fait tuer par sa victime.", "V", "»un bijoutier de Nice a abattu un braqueur«."),
                ("En France, le taux d’assassinats est en baisse depuis quelques années.", "V", "»on tue aujourd’hui deux fois moins qu’il y a quinze ans«."),
                ("Les incivilités sont toujours punies par la loi.", "F", "»ces incivilités ne relèvent pas toujours de la justice«."),
                ("En France, la sécurité des citoyens est entièrement assurée par l’État.", "F", "Državi manjka denarja; nekateri državljani sami organizirajo obhode, nameščajo kamere."),
            ], navodilo="2.2 Indiquez si les informations suivantes sont vraies (V) ou fausses (F)."),
        ],
        "B": [
            TLC("À 12 ans, Tatiana a traversé la Manche en kayak", [
                (["qui", "que", "dont"], "A", "Osebek odvisnega stavka: cet exploit, qui lui permet."),
                (["pour", "en", "depuis"], "B", "Trajanje dejanja: en 4 heures et demie."),
                (["de", "pour", "à"], "C", "»un record à battre«."),
                (["du", "le", "ce"], "C", "Kazalni pridevnik: ce sport."),
                (["en", "à", "dans"], "A", "Pred imeni držav ž. sp.: en Russie."),
                (["s’", "l’", "m’"], "C", "Povratni glagol v 1. osebi: de m’entraîner."),
            ], navodilo="1.1 Cochez la bonne réponse.", poglavja=["zaimki_fr", "cleni_fr"]),
            MOT("À 12 ans, Tatiana a traversé la Manche en kayak", [
                ("partir", "départ", "»Le départ a eu lieu à Folkestone«."),
                ("impression", "impressionnée", "Deležnik, ujemanje s Tatiano (ž. sp.)."),
            ], navodilo="1.2 Complétez les espaces vides par le terme convenable tiré de la même famille de mots que le mot en italique.", poglavja=["besedisce_fr"]),
            MOT("Halte aux insultes", [
                ("savoir", "sais", "Sedanjik, 1. oseba ednine."),
                ("être", "sois", "»Que tu sois … ou …«: subjonctif."),
                ("S’éloigner", "Éloigne-toi", "Velelnik povratnega glagola."),
                ("forcer", "forçant", "Gerondif: en te forçant."),
                ("permettre", "permettra (sprejemljivo: permet / permettrait)", "Posledica nasveta."),
                ("pouvoir", "peut (sprejemljivo: pourrait)", "Možnost v sedanjiku."),
                ("renvoyer", "renvoies", "Sedanjik, 2. oseba ednine."),
                ("devoir", "doit (sprejemljivo: devra)", "Obveznost."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses.", poglavja=["sedanjik_fr", "subjonctif_fr"]),
            TL("Secours en avalanche, comment ça marche?", [
                ("une", "»une soixantaine«."),
                ("de", "Količina: une masse de neige."),
                ("par", "Vršilec ob trpniku: déclenchée par."),
                ("aux", "»participer aux recherches« (à + les)."),
                ("en", "Gerondif: en effectuant."),
                ("de", "»permettre de + nedoločnik«."),
                ("à", "»à l’aide de«."),
                ("en", "Prevozno sredstvo: en hélicoptère."),
                ("sous (sprejemljivo: dans / par)", "»coincées sous la neige«."),
                ("qui (sprejemljivo: il)", "Osebek odvisnega stavka: un appareil spécial, qui détecte."),
            ], navodilo="Complétez le texte (un mot par espace).", poglavja=["cleni_fr", "zaimki_fr"]),
        ],
    },
    2: {
        "A": [ASPERGE],
        "B": [
            REP("La pêche", [
                ("Quelle est la passion de l’invité de cette émission?", "La pêche.", "»La pêche est une passion«."),
                ("À quelle période de sa vie a-t-il découvert cette passion?", "À l’adolescence.", "»depuis pratiquement l’adolescence«."),
                ("Grâce à quelle personne est née cette passion?", ["À sa grand-mère.", "À un oncle.", "À un ami."], "A", "Reka je tekla pod hišo, ki jo je kupila njegova babica."),
                ("Pourquoi l’expérience qu’il a vécue en 1971 l’a-t-elle marqué?", ["À cause d’une eau très froide.", "À cause d’un ami tombé dans l’eau.", "À cause d’une rencontre exceptionnelle."], "A",
                 "»une ouverture par moins 16 degrés … en 1971«."),
                ("Quels sont les deux pays étrangers, découverts grâce à cette passion, qu’il a surtout appréciés?", ["La Patagonie et la Croatie.", "La Slovénie et la Croatie.", "La Norvège et la Patagonie."], "C",
                 "Norveško ima »énormément« rad, Patagonija je bila sanje; na Hrvaškem ni bil uspešen."),
                ("Comment trouve-t-il la plupart des cours d’eau dans les Pyrénées, le Massif Central et les Alpes?", ["En meilleur état que les autres cours d’eau.", "En très mauvais état par rapport aux autres cours d’eau.", "Dans le même état que les autres cours d’eau."], "A",
                 "»des chances d’avoir des rivières non polluées«."),
                ("Quelle est la profession de cet invité?", ["Poète.", "Historien.", "Marin."], "B", "»le grand historien de l’Espagne«."),
                ("Quel est le titre du livre écrit par cet invité?", ["Les livres de ma vie.", "Les rivières de ma vie.", "Les passions de ma vie."], "B", "»Les rivières de ma vie«."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions suivantes ou cochez la bonne réponse."),
        ],
    },
    3: [
        PIS("Lettre personnelle", "Vous avez participé à un concours. Vous écrivez une lettre à votre correspondant(e) français(e) pour lui parler de cet événement. "
            "Vous indiquerez de quel concours il s’agissait. Vous décrirez le déroulement du concours (le lieu, ce que vous avez dû faire et le résultat obtenu).", [], "120–150", [
            "## Zgradba pisma",
            ("Kraj, datum, nagovor.", "»Cher Pierre, / Chère Julie,«"),
            ("Kakšno tekmovanje.", "»J’ai participé à un concours de …«"),
            ("Kraj in potek.", "Passé composé: »Le concours a eu lieu à …, nous avons dû …«"),
            ("Rezultat in pozdrav.", "»J’ai gagné la deuxième place!«; 120–150 besed."),
        ], 15),
        COMP("Dans une composition, vous traiterez un des deux sujets proposés.", [
            "Le choix du métier est une étape cruciale dans la vie. Quel est le métier que vous souhaiteriez exercer? Donnez-en les raisons.",
            "On choisit ses amis, mais on ne choisit pas sa famille. Commentez cette affirmation.",
        ], "220–250", [
            "## Načrt za prvo temo (poklic)",
            ("Uvod: pomen izbire poklica.", "Postavi vprašanje."),
            ("Želeni poklic in kaj obsega.", "Pogojnik: »J’aimerais devenir …«"),
            ("Razlogi: interesi, sposobnosti, zgledi, prihodnost.", "Primeri."),
            ("Sklep: kako boš to dosegel(a).", "220–250 besed."),
            "Pri drugi temi primerjaj prijateljstvo (izbira, skupni interesi) in družino (dana, brezpogojna) ter zavzemi stališče.",
        ], 20),
    ],
}

VR = {
    1: {
        "A": [
            VF("L’écrivaine suisso-gabonaise Bessora publie son sixième roman", [
                ("«Bessora» est un pseudonyme.", "F", "To je njeno drugo ime v matičnem registru."),
                ("Bessora est née dans le pays d’origine de son père.", "F", "Rodila se je v Belgiji, oče je Gabonec."),
                ("Elle devient célèbre grâce à l’aide de son père.", "F", "Očeta noče mešati v svojo literarno kariero."),
                ("Elle passe son enfance en Suisse.", "F", "Od 6. do 16. leta živi v Gabonu (Port-Gentil)."),
                ("Elle quitte son poste à la banque par manque d’intérêt.", "V", "»Activité ennuyeuse, parce qu’elle laisse tout tomber«."),
                ("Elle vient en France pour faire des études littéraires.", "F", "Pride študirat antropologijo."),
                ("Elle entreprend sa propre création littéraire en s’inspirant d’œuvres contemporaines.", "F", "»Ce n’est pas un auteur qui m’a donné envie d’écrire. C’est mon enfance«."),
                ("Elle a récemment changé d’éditeur.", "V", "Od Denoëla je prešla h Gallimardu."),
                ("Son œuvre littéraire dépeint la situation des déprivilégiés.", "V", "»Le monde des «sans» – sans papiers, sans domicile fixe …«"),
                ("Avec ses romans, elle veut sensibiliser les lecteurs à l’histoire de l’Afrique.", "V", "»je veux lui redonner sa dignité … la civilisation africaine florissait«."),
            ], navodilo="Indiquez si les informations suivantes sont vraies (V) ou fausses (F)."),
            REP("Une mort très douce", [
                ("La grand-mère de la narratrice", ["se consacrait entièrement à ses enfants.", "adorait son mari.", "était une personne chaleureuse."], "B", "»admirant follement son mari«."),
                ("Le grand-père de la narratrice", ["préférait sa fille cadette.", "préférait sa fille aînée.", "n’aimait pas beaucoup ses deux filles."], "A",
                 "»Il ne jurait que par ta tante« (Lili, pet let mlajša)."),
                ("Après le mariage, la mère de la narratrice", ["était parfaitement heureuse.", "devait se soumettre aux désirs de son mari.", "continuait à fréquenter ses amies."], "B",
                 "»les désirs de papa passaient toujours avant les siens«."),
                ("Dans le milieu mondain qu’elle fréquentait, la mère de la narratrice", ["était reçue gentiment.", "n’était pas acceptée.", "passait inaperçue."], "B",
                 "»elle était provinciale, pas assez chic«."),
                ("Dans ces salons,", ["on admirait la mère de la narratrice pour sa beauté.", "on se moquait de la mère de la narratrice.", "on trouvait la mère de la narratrice méchante."], "B",
                 "»on a souri de sa gaucherie«."),
                ("Quand les problèmes financiers ont commencé,", ["la mère de la narratrice a renoncé à sa femme de ménage.", "la mère de la narratrice a cherché un deuxième travail.", "le père de la narratrice a encouragé sa femme à chercher un travail à l’extérieur."], "A",
                 "»maman a décidé de tenir la maison sans aide«."),
                ("La narratrice pense qu’à cette époque sa mère aurait dû", ["se trouver un emploi.", "quitter son mari.", "soutenir davantage son mari."], "A",
                 "»Il est dommage que les préjugés l’aient détournée … travailler au-dehors.«"),
                ("Le titre qui résumerait le mieux cet extrait serait", ["Un homme infidèle.", "Une femme infidèle.", "Un mariage raté."], "C",
                 "Besedilo opisuje celoten nesrečen zakon, ne le očetove nezvestobe."),
                ("Dans la phrase «Elle a cessé de voir ses amies personnelles, dont il trouvait les maris ennuyeux» (lignes 15–16), dont se rapporte à", "ses amies personnelles",
                 "»les maris de ses amies«."),
                ("Trouvez dans le texte l’équivalent de l’expression suivante: «Pourtant elle n’a pas été parfaitement heureuse.».", "Mais son bonheur n’a pas été sans nuage.", "11. vrstica."),
            ], navodilo="Cochez la bonne réponse ou répondez aux questions conformément aux consignes."),
        ],
        "B": [
            MOT("Le mariage de Martine", [
                ("être invité", "a été invitée (sprejemljivo: avait été invitée / était invitée)", "Trpnik v passé composé; ujemanje z »toute la famille«."),
                ("se rendre", "nous sommes rendus", "Povratni glagol s pomožnikom être."),
                ("attendre", "attendait", "Dejanje v teku ob prihodu."),
                ("prendre", "a pris", "Enkratno dejanje (»Tout de suite«)."),
                ("crier", "criaient", "Opis dogajanja: imparfait."),
                ("monter", "sommes montés", "Glagol premikanja s pomožnikom être."),
                ("pouvoir", "pouvait", "Odvisni govor v preteklosti: »qu’elle n’en pouvait plus«."),
                ("accompagner", "a accompagnée", "Ujemanje s predhodnim neposrednim predmetom »l’« (tante Dorothée)."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses au passé.", poglavja=["passe_compose_fr", "imparfait_fr"]),
            MOT("L’histoire du Coca", [
                ("boire", "boisson", "»une boisson énergisante«."),
                ("pharmacie", "pharmacien", "»Ce pharmacien« (m. sp.)."),
                ("vente", "vendre", "»de le vendre«: nedoločnik."),
                ("tranquille", "tranquillement", "Prislov."),
                ("sinonim: dominer", "conquérir", "»a réussi à conquérir le monde«."),
                ("sinonim: médicament", "remède", "»un célèbre remède français«."),
                ("antonim: calme", "excité", "»Ce pharmacien est tout excité«."),
                ("antonim: concentrer", "diluer", "»essaie de diluer le sirop«."),
            ], navodilo="Complétez les espaces vides par le terme de la même famille de mots, puis trouvez dans le texte les synonymes et les antonymes.", poglavja=["besedisce_fr"]),
            TL("Le rat, ami ou ennemi?", [
                ("Pour", "Namen: Pour obtenir sa nourriture."),
                ("Si", "Pogojni stavek: Si les humains changeaient …, le rat pourrait."),
                ("autre", "»D’un côté …, d’un autre côté …«"),
                ("eux", "Poudarjeni zaimek po predlogu: avec eux."),
                ("en", "»en prendre plusieurs« (količina)."),
                ("recherches (sprejemljivo: expériences / études / tests / essais)", "Raziskave v laboratorijih."),
                ("point", "»d’un point de vue génétique«."),
                ("étudier (sprejemljivo: comprendre / analyser / observer / suivre)", "Proučevati razvoj bolezni."),
                ("faire", "»faire progresser la science«."),
                ("défendre (sprejemljivo: protéger)", "»défendre le rat contre ces expérimentations«."),
            ], navodilo="Complétez le texte (un mot par espace).", poglavja=["besedisce_fr", "zaimki_fr"]),
        ],
    },
    2: {
        "A": [ASPERGE],
        "B": [
            REP("La pêche", [
                ("Quelle est la passion de l’invité de cette émission?", "La pêche.", "»La pêche est une passion«."),
                ("À quelle période de sa vie a-t-il découvert cette passion?", "À l’adolescence.", "»depuis pratiquement l’adolescence«."),
                ("Grâce à quel membre de sa famille est née cette passion?", "À sa grand-mère.", "Hiša ob reki, ki jo je kupila babica."),
                ("Quelle était la température de l’eau lors de l’expérience qu’il a vécue en 1971?", "Moins 16 degrés.", "»par moins 16 degrés«."),
                ("Quels sont les pays étrangers que cette passion lui a permis de découvrir? Citez-en deux.", "Dva od: l’Espagne, la Norvège, la Patagonie, la Slovénie, la Croatie.", "Vse našteje v intervjuju."),
                ("Selon lui, quel adjectif caractérise la plupart des cours d’eau dans les montagnes françaises par rapport aux autres cours d’eau?", "Moins pollués. / Non pollués.", "»des rivières non polluées«."),
                ("Quelle est la profession de cet invité?", "Historien.", "»vous êtes historien«."),
                ("Quel phénomène sa passion lui permet-elle d’observer?", "Le temps qui se renouvelle / le temps qui passe / le cycle des saisons / le changement de civilisation.", "Vse možnosti omeni v zadnjem odgovoru."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions suivantes."),
        ],
    },
    3: [
        PIS("Lettre personnelle", "Vaš(a) profesor(ica) francoščine vam je svetoval(a) tečaj France Langue v Parizu (tečaji za vse ravni, majhne skupine, brezplačne "
            "kulturne dejavnosti, vodeni ogledi mesta). Sedaj obiskujete ta tečaj. Napišite mu/ji pismo, v katerem z navdušenjem opišete tečaj, profesorja, ki vam je "
            "najbolj všeč, kulturno dejavnost in obisk vsaj ene znamenitosti.", [], "150–180", [
            "## Zgradba pisma",
            ("Kraj (Pariz), datum, vljuden nagovor (»Chère Madame, / Cher Monsieur,«).", "Vikanje; zahvala za nasvet."),
            ("Navdušenje nad tečajem.", "»Le cours est passionnant …«"),
            ("Najljubši profesor.", "Opis v sedanjiku."),
            ("Kulturna dejavnost in ogled znamenitosti.", "Passé composé: »Nous avons visité …«"),
            ("Pozdrav.", "150–180 besed."),
        ], 15),
        COMP("Dans une composition, vous traiterez le sujet proposé.", [
            "La mère de Lou: un personnage qui change au fil du roman. Commentez cette affirmation en vous appuyant sur des exemples tirés du roman et donnez aussi "
            "votre point de vue sur ce personnage.",
        ], "250–300", [
            "## Načrt",
            ("Uvod: Loujina mati na začetku romana.", "Teza."),
            ("Mati v žalovanju za umrlo hčerko: odsotna, zaprta, brez stika z Lou.", "Konkretni prizori."),
            ("Sprememba: No v hiši, mati se odpre, spet se dotakne Lou, se vrne v življenje.", "Primeri iz romana."),
            ("Tvoje mnenje o materi.", "250–300 besed."),
        ], 20, delo="Delphine de Vigan: «No et moi»"),
    ],
}
