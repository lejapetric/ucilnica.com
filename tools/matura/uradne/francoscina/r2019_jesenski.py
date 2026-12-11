# Francoščina, jesenski rok 2019 (M192-261-1-1/2/3, samo osnovna raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M192-261-1-4; razlage so naše.
LETO, ROK = 2019, "jesenski"
DATUM = "sobota, 31. avgust 2019"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m192-261-1-1/2020040112344045/?m=1585737280", 2: "https://www.ric.si/mma/m192-261-1-2/2020040112344148/?m=1585737281", 3: "https://www.ric.si/mma/m192-261-1-3/2020040112344240/?m=1585737282"},
    "ocenjevanje": "https://www.ric.si/mma/m192-261-1-4/2020040112344321/?m=1585737283",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2020040311393741",
}
TOCKE = {("OR", 1): 46, ("OR", 2): 18, ("OR", 3): 35}

VIRI = {
    "Deux mondes de Mamedy Doucara": ("Portret športnika in fotografa", "Svetovni prvak v taekwondoju malijskega rodu, ki je po poškodbi postal fotograf."),
    "Jean-Jacques Sempé dessine sans paroles": ("D’après: lexpress.fr, 2012", "Intervju z risarjem Sempéjem (Petit Nicolas, New Yorker); dva odgovora sta odveč."),
    "Écolo au lycée": ("D’après: OKAPI N° 839", "Pismo dijaka, ki bi rad uvedel ločevanje odpadkov na šoli, in odgovor. Besedotvorje in izbirne vrzeli."),
    "Je mens aux parents": ("D’après: Okapi N° 899", "Pismo dekleta, ki laže staršem, in odgovor. Glagoli v ustrezni obliki."),
    "Les parcs d’attractions": ("D’après: OKAPI N° 896", "Predstavitev francoskih in evropskih zabaviščnih parkov. Besedilo z vrzelmi (ena beseda)."),
    "Idées de voyages": ("France Info, 6/4/2011", "Radijski prispevek s štirimi turističnimi ponudbami (Gîtes de France, La Baule, Fès, Islandija)."),
    "L’assassinat d’Abraham Lincoln": ("France Info, 27/7/2011", "Radijski prispevek o atentatu na predsednika Lincolna v gledališču Ford leta 1865."),
}

OR = {
    1: {
        "A": [
            REP("Deux mondes de Mamedy Doucara", [
                ("Où Mamedy Doucara accueille-t-il la journaliste?", "Dans son studio à Paris.", "»me reçoit dans son vaste studio … de Paris«."),
                ("De quelle nationalité se sent-il en tant que photographe?", "Malienne.", "»Mamedy le photographe malien«."),
                ("Quel sport pratique-t-il?", "Le taekwondo.", "»l’athlète français de haut niveau … de taekwondo«."),
                ("Quel est son plus grand succès sportif?", "Champion du monde de taekwondo, en 2001.", "»champion du monde de taekwondo en 2001«."),
                ("Qui l’a entraîné et supporté au début de sa carrière sportive?", "Son père.", "»son père, son premier supporteur«; oče je bil trener v klubu."),
                ("En 2005, qu’est-ce qui a changé sa vie?", "Une blessure au genou (rupture des ligaments croisés). / Un accident.", "Raztrganje križnih vezi kolena ga je ustavilo."),
                ("Qui l’a introduit dans le monde de la photo?", "Un ami (photographe).", "»il assiste un ami photographe, qui lui apprend les rudiments«."),
                ("Où a-t-il acheté son premier appareil photo numérique?", "Sur Internet.", "Prvi digitalni aparat je kupil »sur le net«."),
                ("Qu’a-t-il réalisé pour la somme de 500 euros?", "L’affiche du championnat de France, en 2007.", "Prvo plačano fotografsko naročilo."),
                ("Comment Mamedy Doucara envisage-t-il son avenir sportif?", "Il envisage de participer aux prochains Jeux Olympiques.", "»maintenant les prochains Jeux Olympiques«."),
            ], navodilo="Répondez aux questions."),
            REL("Jean-Jacques Sempé dessine sans paroles", {
                "A": "Da, popolnoma se mora odmakniti od vsega.", "B": "Najprej misli na urednika, ki mu bo risbo poslal.",
                "C": "Ne spomni se; kot otrok je risal vedno, ko je mogel.", "D": "Ne zelo zgodaj; kava, nato risalna miza.",
                "E": "Ni ga spoznal na Rue de la Paix, ampak v uredništvu Samedi Soir.", "F": "V petdesetih letih, ob risbah za Petit Nicolas.",
                "G": "Ne preveč; risarji so se videvali v uredništvih.", "H": "Da; René ni nikoli igral nogometa, on pa je.",
                "I": "Založba Denoël je 1962 izdala njegov prvi album.", "J": "Risar humorist, nikakor ne humoristični risar.",
                "K": "Velik del dopoldneva in popoldne.", "L": "Bil je nor od veselja in prestrašen; ni znal angleško.",
            }, [
                ("Quelle est la définition de votre profession?", "J", "»Dessinateur humoriste, surtout pas dessinateur humoristique.«"),
                ("Quand avez-vous commencé à vous servir de crayons?", "C", "»Je ne me souviens plus. Enfant, je dessinais toujours«."),
                ("Quand avez-vous fait la connaissance de René Goscinny?", "F", "Vprašanje »kdaj«: »C’était dans les années cinquante«. Odgovor E govori o kraju, ne o času."),
                ("L’enfance du Petit Nicolas, c’est la vôtre plutôt que celle de Goscinny?", "H", "»René n’avait jamais joué au football … Or moi, c’était le football«."),
                ("À partir de quel événement littéraire avez-vous senti que vous étiez vraiment lancé dans la carrière?", "I", "Prvi album pri založbi Denoël."),
                ("En 1978 … le début de votre collaboration avec le journal New Yorker. De quoi vous souvenez-vous?", "L", "»je ne connaissais pas un seul mot d’anglais«."),
                ("Avez-vous beaucoup fréquenté le milieu des dessinateurs?", "G", "»Pas tellement.«"),
                ("Comment se déroule une journée type …? Vous levez-vous de bonne heure?", "D", "»Pas très tôt, maintenant, puis un café.«"),
                ("Combien de temps êtes-vous capable de dessiner chaque jour?", "K", "»Une bonne partie de la matinée … du milieu à la fin de l’après-midi.«"),
                ("Quand vous crayonnez, est-ce d’abord au public … que vous songez?", "B", "»Je pense avant tout au directeur de la rédaction«. Odveč sta A in E."),
            ], navodilo="Reliez les questions (marquées par des chiffres) aux réponses (marquées par des lettres). Attention: il y a plus de réponses que de questions."),
        ],
        "B": [
            MOT("Écolo au lycée", [
                ("colorer", "couleurs", "»des poubelles de différentes couleurs«."),
                ("personne", "personnelles", "Pridevnik ob »démarches« (ž. sp. mn.)."),
            ], navodilo="1.1 Complétez les espaces vides par le terme convenable tiré de la même famille de mots que le mot en italique.", poglavja=["besedisce_fr"]),
            TLC("Écolo au lycée", [
                (["que", "qui", "dont"], "B", "Oziralni zaimek v vlogi osebka: il y en a qui seront ravis."),
                (["rien", "personne", "jamais"], "A", "»rien n’est plus désespérant que …«"),
                (["à", "de", "pour"], "C", "»l’énergie pour l’élaboration«."),
                (["les", "se", "leur"], "A", "Predmetni zaimek za »des poubelles«: les fabriquer."),
                (["organisé", "à organiser", "en organisant"], "C", "Gérondif: en organisant un concours."),
                (["mieux", "meilleures", "bons"], "B", "Presežnik pridevnika ob »idées«: les meilleures idées."),
            ], navodilo="1.2 Continuez à lire le texte et cochez la bonne réponse.", poglavja=["zaimki_fr", "besedisce_fr"]),
            MOT("Je mens aux parents", [
                ("pouvoir", "peux", "Sedanjik, 1. oseba ednine."),
                ("dire", "dire", "Za »que de« nedoločnik."),
                ("raconter", "racontant", "Gérondif: en racontant."),
                ("courir", "cours", "Sedanjik, 2. oseba ednine."),
                ("attendre", "attendent", "Sedanjik, 3. oseba množine."),
                ("servir", "sert / servira", "Sedanjik ali prihodnjik."),
                ("Prendre", "Prends", "Velelnik 2. osebe ednine."),
                ("venir", "vient / viendra", "Sedanjik ali prihodnjik."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses.", poglavja=["sedanjik_fr"]),
            TL("Les parcs d’attractions", [
                ("au", "»au parc Astérix«."),
                ("en / de", "Snov: une montagne russe en bois."),
                ("que", "Oziralni zaimek v vlogi predmeta."),
                ("un", "»Chaque quartier représente un pays«."),
                ("en", "»un parcours en train«."),
                ("vous", "Posredni predmet: Europa Park vous propose."),
                ("le", "Presežnik: le plus important."),
                ("s’ / vous", "»de quoi s’amuser«."),
                ("c’", "»c’est la chute libre«."),
                ("de", "Po zanikanju »de«: ne propose pas de manèges."),
            ], navodilo="Lisez le texte et complétez-le (un mot par espace).", poglavja=["besedisce_fr", "zaimki_fr"]),
        ],
    },
    2: {
        "A": [
            VF("Idées de voyages", [
                ("La première offre est un séjour d’une semaine en France.", "V", "»passer une semaine de vacances en France du 24 au 31 mai«."),
                ("Quel que soit l’appartement choisi, l’hébergement coûte moins de 300 euros.", "V", "Največ 200 ali 250 €."),
                ("Cette offre s’inscrit dans le cadre de la promotion Mets-toi au sport.", "F", "Akcija se imenuje »Mets-toi au vert«."),
                ("À Mazières, le client sera logé dans une maison avec piscine.", "V", "»avec terrasse et piscine«."),
                ("La deuxième offre à La Baule est valable uniquement le weekend.", "F", "Velja ravno zunaj vikendov."),
                ("Les touristes qui choisiront ce séjour auront la possibilité de jouer au golf.", "V", "Igrišče s 45 luknjami."),
                ("La troisième offre est un séjour organisé à l’occasion d’un festival de théâtre au Maroc.", "F", "Festival sakralne glasbe v Fèsu."),
                ("Le prix de ce séjour s’élève à 500 euros.", "F", "700 €."),
                ("La dernière offre est une croisière permettant de découvrir plusieurs pays.", "F", "Bivanje na Islandiji."),
                ("Les excursions sont comprises dans le prix du séjour.", "V", "»transport aérien … 3 nuits … et les excursions«."),
            ], navodilo="Écoutez attentivement l’enregistrement et indiquez si les affirmations suivantes sont vraies (V) ou fausses (F)."),
        ],
        "B": [
            REP("L’assassinat d’Abraham Lincoln", [
                ("De quel événement historique est-il question dans cet enregistrement?", "De l’assassinat du président américain Abraham Lincoln.", "Atentat v gledališču Ford."),
                ("En quelle année a-t-il eu lieu?", ["En 1855.", "En 1865.", "En 1875."], "B", "»Ce vendredi 14 avril 1865«."),
                ("À l’intérieur de quel bâtiment cela s’est-il passé?", ["À l’intérieur d’un restaurant.", "À l’intérieur d’un théâtre.", "À l’intérieur d’un musée."], "B", "»théâtre Ford à Washington«."),
                ("Comment le président se sent-il juste avant cet événement?", ["Content.", "Contrarié.", "Triste."], "A", "»un président plutôt heureux«."),
                ("Combien de jours avant cet événement le document d’Appomattox a-t-il été signé?", ["5.", "10.", "15."], "A", "»Cinq jours avant cette représentation«."),
                ("Comment le public réagit-il au moment de cet événement?", ["Il s’amuse.", "Il proteste.", "Il reste indifférent."], "A", "»Le public ayant éclaté de rire«."),
                ("Où le président est-il emmené après cet événement?", ["Dans sa résidence.", "Dans un bâtiment à proximité.", "Nulle part."], "B", "»une maison voisine du théâtre«."),
                ("Qui meurt 12 jours après cet événement?", "L’assassin d’Abraham Lincoln.", "John Wilkes Booth »sera abattu douze jours plus tard«."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions suivantes ou cochez la bonne réponse."),
        ],
    },
    3: [
        PIS("Lettre", "Vous avez passé un magnifique weekend avec votre meilleur(e) ami(e). Vous écrivez une lettre à votre correspondant(e) français(e) "
            "pour lui parler de ce weekend. Vous décrirez brièvement votre ami(e) et l’endroit où vous avez passé le weekend. Vous expliquerez ensuite pourquoi "
            "vous avez trouvé ce weekend magnifique. Vous lui demanderez enfin de ses nouvelles.", [], "120–150", [
            "## Zgradba pisma",
            ("Kraj, datum in nagovor.", "Tikanje."),
            ("Opis prijatelja/prijateljice.", "Pridevniki: »Il est drôle et sportif …«"),
            ("Kraj vikenda.", "»Nous sommes allés à Bled …«"),
            ("Zakaj je bil vikend čudovit.", "Passé composé in imparfait."),
            ("Vprašanje o njegovih novicah in pozdrav.", "»Et toi, quoi de neuf?«; 120–150 besed."),
        ], 15),
        COMP("Dans une composition, vous traiterez un des deux sujets proposés.", [
            "Comment chacun de nous peut-il préserver l’environnement?",
            "Mieux vaut être différent des autres que de ressembler à tout le monde. Commentez cette affirmation en vous appuyant sur des exemples concrets.",
        ], "220–250", [
            "## Načrt za prvo temo (varovanje okolja)",
            ("Uvod: okoljski problemi zadevajo vse.", "Teza: vsak lahko prispeva."),
            ("Doma: ločevanje odpadkov, varčevanje z vodo in energijo.", "Velelnik ali »il faut«."),
            ("Promet in nakupi: kolo, javni prevoz, lokalni izdelki.", "Primeri."),
            ("Sklep: majhni koraki štejejo.", "220–250 besed."),
            "Pri drugi temi presodi prednosti izvirnosti in pritisk skupine (moda, mnenja) ter navedi primere.",
        ], 20),
    ],
}
