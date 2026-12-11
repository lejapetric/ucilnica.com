# Francoščina, spomladanski rok 2019 (M191-261-1-1/2/3 osnovna, M191-262-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M191-261-1-4; razlage so naše.
LETO, ROK = 2019, "spomladanski"
DATUM = "četrtek, 6. junij 2019"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m191-261-1-1/2019100912541485/?m=1570618454", 2: "https://www.ric.si/mma/m191-261-1-2/2019100912541521/?m=1570618455", 3: "https://www.ric.si/mma/m191-261-1-3/2019100912541682/?m=1570618456"},
    "VR": {1: "https://www.ric.si/mma/m191-262-1-1/2019100912541882/?m=1570618458", 2: "https://www.ric.si/mma/m191-262-1-2/2019100912541984/?m=1570618459", 3: "https://www.ric.si/mma/m191-262-1-3/2019100912542050/?m=1570618460"},
    "ocenjevanje": "https://www.ric.si/mma/m191-261-1-4/2019100912541751/?m=1570618457",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2019100912555887",
}
TOCKE = {("OR", 1): 46, ("OR", 2): 18, ("OR", 3): 35, ("VR", 1): 46, ("VR", 2): 18, ("VR", 3): 35}

VIRI = {
    "Sans travail en France, elle décide de partir à Bali": ("D’après: femmeactuelle.fr, 2016", "Karine z možem in hčerko zapusti Francijo in na Baliju odpre penzion."),
    "Golshifteh Farahani": ("D’après: lexpress.fr", "Intervju s francosko-iransko igralko o vlogi Ane Karenine, izgnanstvu in Parizu; dva odgovora sta odveč."),
    "Visite Lascaux 4, la nouvelle jumelle de la célèbre grotte!": ("D’après: 1jour1actu.com, 2017", "Članek o repliki jame Lascaux. Besedotvorje in izbirne vrzeli."),
    "Dounia, Syrienne, réfugiée en France": ("D’après: Okapi Nº1019", "Zgodba sirske begunke. Glagoli v preteklih časih."),
    "L’éléphant d’Afrique est toujours en danger": ("D’après: 1jour1actu.com", "Članek o krivolovu na afriške slone. Besedilo z vrzelmi (ena beseda)."),
    "Le Petit Robert, les «youtubeurs» et les «nomophobes»": ("D’après: parismatch.com, 2016", "Članek o novih besedah v slovarju Petit Robert 2017."),
    "Kiffe kiffe demain": ("Faïza Guène, «Kiffe kiffe demain»", "Odlomek iz romana: najstnica iz predmestja dobi prvo delo kot varuška."),
    "Elle a adopté Leeloo": ("D’après: 1jour1actu.com, 2016", "Družina posvoji psičko iz zavetišča. Glagoli v preteklih časih."),
    "T’intéresses-tu aux robots?": ("D’après: 1jour1actu.com, 2016", "Članek o sejmu robotike. Besedotvorje in sopomenke."),
    "Tintin et Hergé à l’honneur": ("D’après: 1jour1actu.com, 2016", "Članek ob 70-letnici revije Tintin. Besedilo z vrzelmi (ena beseda)."),
    "Robert Edwin Peary": ("France Info, 18/8/2016", "Radijski prispevek o raziskovalcu, ki je prvi dosegel severni tečaj."),
    "L’Obélisque": ("France Info", "Radijski prispevek o postavitvi egipčanskega obeliska na trgu Concorde leta 1836."),
}

PEARY = VF("Robert Edwin Peary", [
    ("Robert Edwin Peary est né en 1856.", "V", "»né le 6 mai 1856«."),
    ("Il fait des études d’ingénieur.", "V", "»Peary devient ingénieur civil«."),
    ("Il est déçu par son expédition au Groenland.", "F", "»il est enthousiasmé par ce qu’il voit«."),
    ("Son rêve est alors de conquérir le pôle Nord.", "V", "»il veut être le premier homme à atteindre le pôle Nord«."),
    ("Pour sa première expédition, il part de New York.", "V", "»Peary quitte New York«."),
    ("Il part seul à la conquête du pôle Nord.", "F", "Spremljajo ga služabnik in Eskimi."),
    ("Cette première expédition est un échec.", "V", "Vreme ga prisili k vrnitvi; amputirajo mu osem prstov."),
    ("Il entreprend une autre expédition en 1908.", "V", "»Enfin arrive l’année 1908 …«"),
    ("Son carnet de route montre qu’il est sûr de son succès.", "V", "»J’ai les chiens, j’ai les hommes, j’ai l’expérience …«"),
    ("Il n’a jamais réussi à conquérir le pôle Nord.", "F", "Cilj je dosegel aprila 1909."),
], navodilo="Écoutez attentivement l’enregistrement et indiquez si les affirmations suivantes sont vraies (V) ou fausses (F).")

OR = {
    1: {
        "A": [
            REP("Sans travail en France, elle décide de partir à Bali", [
                ("Avec qui Karine et son mari partent-ils vivre en Indonésie?", "Avec leur fille.", "»leur fille sous le bras«."),
                ("Quel type de contrat Karine refuse-t-elle en France?", "Un contrat à durée indéterminée.", "»On m’a proposé un contrat à durée indéterminée.«"),
                ("Quelle profession le mari de Karine exerce-t-il avant leur départ à Bali?", "Paysagiste indépendant.", "»Mon mari, paysagiste indépendant«."),
                ("Combien de temps passent-ils en Indonésie lors de leur première visite?", "Trois semaines.", "»en repérage en Indonésie pendant trois semaines«."),
                ("Quel projet veulent-ils réaliser en s’installant à Bali?", "Ouvrir une maison d’hôtes.", "»y ouvrir notre maison d’hôtes«."),
                ("Qui les soutient dans leur idée?", "Le père de Karine.", "»mon père qui a été tout de suite enthousiasmé«."),
                ("Combien de temps durent les préparatifs avant leur départ pour Bali?", "Huit mois.", "»il nous a fallu huit mois«."),
                ("Comment passent-ils leur temps libre à Bali?", "Ils découvrent l’île.", "»Nous allons à la découverte de l’île jour après jour.«"),
                ("Qu’est-ce qui leur plaît dans le comportement des habitants de l’île?", "Ils sont très respectueux / accueillants. / Leur zen attitude.", "»les Balinais sont très respectueux et très accueillants«."),
                ("Savent-ils déjà s’ils vont rester définitivement à Bali?", "Non.", "»Où serons-nous dans quinze ans? Nous verrons bien!«"),
            ], navodilo="Répondez aux questions."),
            REL("Golshifteh Farahani", {
                "A": "Najema stanovanje v Montreuilu.", "B": "Točno, zato se počuti Parižanka.", "C": "Zaradi jezikovne ovire; ob prihodu ni znala francosko.",
                "D": "Rada bi zabavala z norčevanjem iz feminizma, Parižank in sebe.", "E": "Ogromna trema.", "F": "Da, tudi ona je bila žrtev družbe in oblasti.",
                "G": "Drobne vsakdanje stvari iz Irana.", "H": "Sploh ne; bolečina spreminja naravo.", "I": "Izbira je bila naravna: francoski potni list.",
                "J": "Nič umetniško; superprodukcija, vloga čarovnice.", "K": "Ženska v ruski aristokratski družbi 19. stoletja.", "L": "Nič se zares ne spremeni.",
            }, [
                ("Anna Karénine est la première pièce que vous jouez en France. Pourquoi avoir attendu si longtemps?", "C", "»À cause de la barrière de la langue!«"),
                ("Que ressentez-vous chaque soir?", "E", "»Un trac, immense.«"),
                ("Comment décririez-vous Anna Karénine?", "K", "»C’est une femme qui évolue dans la société russe …«"),
                ("Vous identifiez-vous à elle?", "F", "»Oui. Moi aussi, j’ai été victime de la société«."),
                ("S’efface-t-elle avec le temps?", "H", "Govori o bolečini izgnanstva: »Pas du tout.«"),
                ("Qu’est-ce qui vous manque le plus?", "G", "»le goût des fruits que l’on ne trouve qu’en Iran«."),
                ("Pourquoi avez-vous décidé de vivre à Paris?", "I", "»J’avais un passeport français«."),
                ("Sacha Guitry disait: «Être parisien, ce n’est pas être né à Paris, c’est y renaître»…", "B", "»Exactement… Et c’est pourquoi je me sens tout à fait parisienne.«"),
                ("La ville de Paris a-t-elle changé depuis votre arrivée?", "L", "»Non, rien ne se transforme vraiment!«"),
                ("Vous rêvez d’écrire un one-woman-show. À quoi ressemblerait-il?", "D", "»J’aimerais réussir à faire rire …« Odveč sta A in J."),
            ], navodilo="Reliez les questions (marquées par des chiffres) aux réponses (marquées par des lettres). Attention: il y a plus de réponses que de questions."),
        ],
        "B": [
            MOT("Visite Lascaux 4, la nouvelle jumelle de la célèbre grotte!", [
                ("préhistoire", "préhistorique", "Pridevnik ob »la grotte«."),
                ("bâtir", "bâtiment", "Za »Le« samostalnik."),
                ("cent", "centaines", "»quelques centaines de mètres«."),
            ], navodilo="1.1 Complétez les espaces vides par le terme convenable tiré de la même famille de mots que les mots en italique.", poglavja=["besedisce_fr"]),
            TLC("Visite Lascaux 4, la nouvelle jumelle de la célèbre grotte!", [
                (["réel", "réelle", "réellement"], "B", "»à taille réelle« (ž. sp.)."),
                (["à", "aux", "Ø"], "A", "»Grâce à des technologies« (à + des)."),
                (["Ø", "une", "un"], "C", "»un groupe d’experts« (m. sp.)."),
                (["qui", "qu’", "dont"], "A", "Oziralni zaimek v vlogi osebka: les hommes qui ont réalisé."),
                (["ta", "son", "ton"], "C", "Tikanje bralca: en faisant ton choix."),
            ], navodilo="1.2 Continuez à lire le texte et cochez la bonne réponse.", poglavja=["zaimki_fr"]),
            MOT("Dounia, Syrienne, réfugiée en France", [
                ("arriver", "est arrivée", "Arriver tvori passé composé z être; ujemanje z »elle«."),
                ("apprendre", "a appris", "Enkratno dejanje."),
                ("vivre", "vivait", "Opis okoliščin: imparfait."),
                ("obtenir", "a obtenu / avait obtenu", "Deležnik glagola obtenir je »obtenu«."),
                ("être", "étaient", "Opis okoliščin."),
                ("ne pas pouvoir", "ne pouvait pas", "Stanje v preteklosti."),
                ("rester", "sont restés", "Rester z être; ujemanje z »Ils«."),
                ("falloir", "fallait / a fallu", "Brezosebni glagol."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses au passé.", poglavja=["passe_compose_fr", "imparfait_fr"]),
            TL("L’éléphant d’Afrique est toujours en danger", [
                ("de", "»venir de« + nedoločnik (bližnja preteklost)."),
                ("en", "»en Afrique«."),
                ("par", "Vršilec: interdit par la loi."),
                ("le", "Presežnik: l’inventaire le plus complet."),
                ("pour", "Namen: pour sauver."),
                ("les / la", "»mieux les protéger« (slone) ali »la« (populacijo)."),
                ("qui", "Oziralni zaimek v vlogi osebka."),
                ("d’", "»permettre d’arrêter«."),
                ("En", "»En attendant«."),
                ("eux", "Poudarjeni zaimek po predlogu."),
            ], navodilo="Lisez le texte et complétez-le (un mot par espace).", poglavja=["besedisce_fr", "zaimki_fr"]),
        ],
    },
    2: {
        "A": [PEARY],
        "B": [
            REP("L’Obélisque", [
                ("Dans quelle ville se trouve le monument présenté dans cet enregistrement?", "À Paris.", "Trg Concorde v Parizu."),
                ("Par quel moyen de transport ce monument arrive-t-il à destination?", "Par bateau.", "»a été transporté par bateau«."),
                ("Après être arrivé à destination, ce monument est dressé", ["trois semaines plus tard.", "trois mois plus tard.", "trois ans plus tard."], "C", "»Presque trois ans plus tard«."),
                ("L’ingénieur, responsable de ce projet, réussit à dresser ce monument grâce à", ["des tirailleurs et des marins.", "une machine à vapeur.", "des animaux."], "A",
                 "Parnega stroja ni uporabil, ker bi lahko zmanjkalo moči."),
                ("Cet exploit est réalisé devant", ["2.000 personnes.", "20.000 personnes.", "200.000 personnes."], "C", "Pred 200.000 ljudmi."),
                ("Ce monument est un bloc", ["gris.", "rose.", "blanc."], "B", "Roza granit."),
                ("Sur l’un des balcons se trouve", ["le Ministre de la Marine.", "le roi et sa famille.", "le vice-roi d’Égypte."], "B", "Kralj Ludvik Filip z družino."),
                ("Pour réaliser cet exploit, il a fallu", ["4 heures.", "40 heures.", "400 heures."], "A", "Štiri ure."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions suivantes ou cochez la bonne réponse."),
        ],
    },
    3: [
        PIS("Lettre personnelle", "Dans la rubrique «Courrier des lecteurs» où les lecteurs exposent leurs problèmes et demandent conseil, vous venez de lire le message suivant:\n\n"
            "«Cet été, je pars seule en vacances avec mes grands-parents et je stresse. Je suis archi-timide et j’ai peur de ne pas me faire d’amies et de m’ennuyer "
            "au camping durant ces quinze jours.» Emma, 16 ans\n\nVous répondez à Emma pour tout d’abord la rassurer. Vous lui donnerez ensuite un conseil pour qu’elle "
            "trouve des amies et un conseil pour qu’elle ne s’ennuie pas durant ses vacances. Vous terminerez enfin en décrivant les relations que vous avez avec vos grands-parents.",
            [], "120–150", [
            "## Zgradba pisma",
            ("Nagovor in pomiritev: »Chère Emma, ne t’inquiète pas …«.", "Tikanje."),
            ("Nasvet, kako najti prijateljice.", "»Tu pourrais participer aux activités du camping …«"),
            ("Nasvet proti dolgčasu.", "Knjige, šport, izleti s starimi starši."),
            ("Tvoj odnos s starimi starši.", "»Moi, je m’entends très bien avec …«; pozdrav; 120–150 besed."),
        ], 15),
        COMP("Dans une composition, vous traiterez un des deux sujets proposés.", [
            "Quelle est votre plus grande qualité et quel est votre plus grand défaut? Appuyez-vous sur des situations concrètes.",
            "Aujourd’hui, les parents éduquent-ils les filles et les garçons de la même manière? Appuyez votre argumentation sur des exemples concrets.",
        ], "220–250", [
            "## Načrt za drugo temo (vzgoja deklet in fantov)",
            ("Uvod: enakost spolov kot cilj.", "Postavi vprašanje."),
            ("Napredek: enake možnosti v šoli, športu, poklicu.", "Primeri."),
            ("Ostanki razlik: igrače, gospodinjska opravila, dovoljenja za izhode.", "»Pourtant, …«"),
            ("Sklep: lastno stališče.", "220–250 besed."),
            "Pri prvi temi opiši eno lastnost in eno napako ter vsako ponazori s konkretno situacijo (passé composé, imparfait).",
        ], 20),
    ],
}

VR = {
    1: {
        "A": [
            REP("Le Petit Robert, les «youtubeurs» et les «nomophobes»", [
                ("Le Petit Robert est", ["un dictionnaire bilingue.", "un dictionnaire monolingue.", "un dictionnaire plurilingue."], "B", "»le dictionnaire de référence de la langue française«."),
                ("Quelle est la valeur principale du Petit Robert?", "De coller à son époque. / De coller à l’actualité.", "Slovar sledi aktualnim besedam."),
                ("À quel domaine appartiennent surtout les mots nouvellement ajoutés dans Le Petit Robert 2017?", "Aux nouvelles technologies.", "»Ces mots liés aux nouvelles technologies de communication«."),
                ("Que se passe-t-il avec les expressions et les mots plus anciens?", "Aucun n’a été supprimé. / Ils restent dans le dictionnaire.", "»aucun des mots … n’a été supprimé«."),
                ("Combien de mots environ compte Le Petit Robert sorti en 2017?", "300.000.", "»Quelque 300.000 mots et sens«."),
                ("Quel mot utilise-t-on pour décrire une nouvelle forme d’addiction?", "La «nomophobie».", "»une dépendance extrême au téléphone portable«."),
                ("Qui choisit les nouveaux mots qui entrent dans le dictionnaire?", "(Le linguiste) Alain Rey et son équipe.", "»l’équipe qui travaille autour du linguiste«."),
                ("Quels sont les deux mots ou expressions récemment admis qui veulent dire «faire la fête»?", "«S’enjailler» et «faire la chouille».", "»s’enjailler … s’amuser à moins que l’on préfère «faire la chouille»«."),
                ("Qu’est-ce qui déçoit Alain Rey?", "L’afflux monstrueux d’anglicismes.", "»est un crève-cœur«."),
                ("Le nom d’Alain Rey figure-t-il dans Le Petit Robert des noms propres?", "Non.", "»Deux Rey, Abel et Jean, y sont, mais pas Alain.«"),
            ], navodilo="Cochez la bonne réponse ou répondez aux questions."),
            REP("Kiffe kiffe demain", [
                ("Dans l’extrait choisi, la narratrice parle surtout de", ["sa première proposition de travail.", "sa relation avec sa mère.", "son histoire d’amour avec Hamoudi."], "A",
                 "Varstvo Sarah je osrednja tema."),
                ("Selon la concierge de son immeuble, la narratrice", ["est toujours habillée selon la dernière mode.", "n’a pas d’argent.", "devrait aller chez le coiffeur."], "B",
                 "»Comme ça tu pourras t’habiller comme les autres jeunes de ton âge«."),
                ("La mère de Sarah est", ["coiffeuse.", "cuisinière.", "employée de magasin."], "C", "»elle est caissière au Continent de Bondy«."),
                ("La mère de Sarah trouve la narratrice", ["très timide.", "digne de confiance.", "très nerveuse."], "B", "»c’était écrit sur ma tête que j’étais quelqu’un de bien«."),
                ("Les parents de Sarah", ["s’entendent très bien.", "ne vivent plus ensemble.", "la récupèrent toujours ensemble après l’école."], "B", "»Lila est séparée du père de Sarah«."),
                ("Pour la narratrice, la somme proposée pour ce travail est", ["ridicule.", "raisonnable.", "très élevée."], "C", "»trois euros de l’heure, c’est une vraie fortune«."),
                ("Karine est", ["une amie de Hamoudi.", "la sœur de Lila.", "une bonne amie de la narratrice."], "A", "Pripovedovalka jo je videla s Hamoudijem na sejmu."),
                ("Selon sa mère, la narratrice", ["devrait l’aider à gagner de l’argent.", "devrait chercher plutôt un travail de coiffeuse.", "n’aurait pas besoin de travailler."], "C",
                 "»elle était capable de nous faire vivre toute seule«."),
                ("Dans la phrase «elle aurait pu proposer ça à n’importe quelle fille», «ça» renvoie à", "de gagner de l’argent / ce travail", "Ponudba za varstvo otroka."),
                ("Trouvez dans le texte l’équivalent de «se moquer de moi».", "se foutre de ma gueule", "11. vrstica (pogovorno)."),
            ], navodilo="2.1 Cochez la bonne réponse. 2.2 Répondez aux questions conformément aux consignes."),
        ],
        "B": [
            MOT("Elle a adopté Leeloo", [
                ("se rendre", "se sont rendus", "Povratni glagol z être; ujemanje z »ils«."),
                ("mourir", "est morte", "Mourir z être; ujemanje z »elle«."),
                ("vouloir", "voulait / a voulu", "Želja: imparfait ali passé composé."),
                ("voir", "avait vu / a vu", "Predpreteklost ali passé composé."),
                ("venir", "est venue", "Venir z être; ujemanje z »une dame«."),
                ("la caresser", "l’ont caressée", "Predmet pred avoir: ujemanje deležnika (la → caressée)."),
                ("s’appeler", "s’appelait", "Stanje: imparfait."),
                ("être ramassé", "avait été ramassée", "Trpnik v predpreteklosti (dva meseca prej)."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses au passé.", poglavja=["passe_compose_fr", "imparfait_fr"]),
            MOT("T’intéresses-tu aux robots?", [
                ("innover", "innovations", "»leurs dernières innovations«."),
                ("précision", "précises", "Pridevnik ob »tâches« (ž. sp. mn.)."),
                ("chirurgie", "chirurgiens", "»les outils … pour les chirurgiens«."),
                ("réaction", "réagir", "»sont capables de« + nedoločnik."),
                ("sinonim za »avoir lieu«", "se tenir", "»Un salon … vient de se tenir à Paris«."),
                ("sinonim za »augmenter«", "progresser", "»leurs ventes sont en train de progresser«."),
                ("sinonim za »créateurs«", "inventeurs", "»les inventeurs de robots«."),
                ("sinonim za »susciter l’intérêt des clients«", "donner envie aux consommateurs", "Zadnji stavek besedila."),
            ], navodilo="2.1 Complétez par le terme de la même famille de mots. 2.2 Relevez les synonymes.", poglavja=["besedisce_fr"]),
            TL("Tintin et Hergé à l’honneur", [
                ("anniversaire / événement / évènement", "»À l’occasion de cet anniversaire«."),
                ("quelle", "Vprašalni pridevnik ob »l’histoire« (ž. sp.)."),
                ("âgé", "»alors âgé de 22 ans«."),
                ("journaux / magazines", "»publiées dans des journaux«."),
                ("sorti / paru / publié / édité", "»le premier numéro, sorti le 26 septembre 1946«."),
                ("dessinées", "»bandes dessinées«."),
                ("traduits", "»traduits dans près d’une centaine de langues«."),
                ("lire", "»peuvent se lire en tahitien«."),
                ("son", "»son enfance« (pred samoglasnikom son)."),
                ("qui / lesquels", "Oziralni zaimek v vlogi osebka."),
            ], navodilo="Lisez le texte et complétez-le (un mot par espace).", poglavja=["besedisce_fr", "zaimki_fr"]),
        ],
    },
    2: {
        "A": [PEARY],
        "B": [
            REP("L’Obélisque", [
                ("Dans quelle ville se trouve le monument présenté dans cet enregistrement?", "À Paris.", "Trg Concorde."),
                ("Par quel moyen de transport ce monument arrive-t-il à destination?", "Par bateau.", "Po Nilu, Sredozemlju, Atlantiku in Seni."),
                ("Combien de temps après son arrivée à destination ce monument est-il dressé?", "(Presque) trois ans plus tard.", "Prispel decembra 1833, postavljen oktobra 1836."),
                ("L’ingénieur a-t-il réussi à dresser ce monument grâce à une machine?", "Non.", "Namesto parnega stroja so pomagali vojaki in mornarji."),
                ("Combien de personnes sont présentes lors de cet exploit?", "200.000.", "Po ključu: 200.000 gledalcev."),
                ("De quelle couleur est ce monument?", "Rose.", "Obelisk je iz roza granita."),
                ("Qui se trouve sur l’un des balcons à proximité?", "La famille royale.", "Kralj Ludvik Filip z družino."),
                ("Combien de temps a-t-il fallu pour réaliser cet exploit?", "Quatre heures.", "Postavitev je trajala štiri ure."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions suivantes."),
        ],
    },
    3: [
        PIS("Lettre personnelle", "Dans la rubrique «Courrier des lecteurs» vous venez de lire le message suivant:\n\n«Je ne sais pas comment remédier à ma situation. "
            "Mes parents veulent toujours que je vienne me promener avec eux ou ils m’emmènent aux dîners avec leurs amis, où je m’ennuie. Comment leur expliquer "
            "que j’ai besoin de m’amuser et d’un peu de liberté?» Marie, 14 ans\n\nDans une lettre personnelle, écrivez à Marie. Svetujte dekletu, kako naj pristopi "
            "k reševanju te težave. Razložite ji, zakaj so nekateri starši v obdobju odraščanja svojih otrok preveč pokroviteljski ali celo posesivni. Opišite svojo "
            "ali prijateljevo izkušnjo s podobnimi težavami. Dajte ji dva nasveta, kako prepričati starše, da ji bodo bolj zaupali in bo lažje postala samostojna.",
            [], "150–180", [
            "## Zgradba pisma",
            ("Nagovor in kako pristopiti k težavi (pogovor v miru).", "Tikanje."),
            ("Zakaj so starši pokroviteljski.", "»Les parents ont peur que …« + subjonctif."),
            ("Lastna izkušnja ali izkušnja prijatelja.", "Passé composé in imparfait."),
            ("Dva nasveta za več zaupanja.", "»Propose-leur de …«, »Montre-leur que …«; pozdrav; 150–180 besed."),
        ], 15),
        COMP("Dans une composition, vous traiterez le sujet proposé.", [
            "La fin de cette œuvre est tragique. Pourriez-vous imaginer une autre fin à cette histoire? Appuyez vos arguments sur des exemples tirés du roman.",
        ], "250–300", [
            "## Načrt",
            ("Uvod: kratek povzetek konca (Annina smrt, Cécile in oče se vrneta v staro življenje).", "Teza."),
            ("Kje bi se zgodba lahko obrnila (Cécile opusti načrt, Anne ne vidi prizora v gozdu).", "Konkretni prizori."),
            ("Tvoj drugačen konec in posledice za like.", "Pogojnik: »Si Cécile avait …, Anne aurait …«"),
            ("Sklep: ali bi bil roman z drugačnim koncem enako močan?", "250–300 besed."),
        ], 20, delo="Françoise Sagan: «Bonjour tristesse»"),
    ],
}
