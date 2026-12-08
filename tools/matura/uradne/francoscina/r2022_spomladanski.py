# Francoščina, spomladanski rok 2022 (M221-261-1-1/2/3 osnovna, M221-262-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M221-261-1-4; razlage so naše.
LETO, ROK = 2022, "spomladanski"
DATUM = "torek, 14. junij 2022"
RIC = {
    "OR": {1: "https://www.ric.si/mma/M221-261-1-1.pdf/2022101113015519/?m=1665486115", 2: "https://www.ric.si/mma/M221-261-1-2.pdf/2022101109553494/?m=1665474934", 3: "https://www.ric.si/mma/M221-261-1-3.pdf/2022101109553432/?m=1665474934"},
    "VR": {1: "https://www.ric.si/mma/M221-262-1-1.pdf/2022101109553640/?m=1665474936", 2: "https://www.ric.si/mma/M221-262-1-2.pdf/2022101109553491/?m=1665474934", 3: "https://www.ric.si/mma/M221-262-1-3.pdf/2022101109553560/?m=1665474935"},
    "ocenjevanje": "https://www.ric.si/mma/M221-261-1-4.pdf/2022101109554223/?m=1665474942",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2022101113072186",
}
TOCKE = {("OR", 1): 48, ("OR", 2): 18, ("OR", 3): 35, ("VR", 1): 48, ("VR", 2): 18, ("VR", 3): 35}

VIRI = {
    "Romain Duris: Ado, je dessinais pour dire j’existe": ("D’après: Psychologies Magazine, mai 2017",
        "Intervju z igralcem Romainom Durisem o ustvarjalnosti, risanju in mladosti; vprašanja je treba povezati z odgovori (dva sta odveč)."),
    "Le palmarès des villes où il fait bon vivre": ("D’après: L’Express, le 12 septembre 2018",
        "Članek o lestvici francoskih mest z najboljšo kakovostjo življenja (Angers, Poitiers, Brest, Limoges). Trditve je treba označiti in utemeljiti s citatom."),
    "Un million de Français ont réussi à arrêter de fumer": ("D’après: 1jour1actu.com, 2018", "Članek o upadu števila kadilcev v Franciji. Najprej izbirne vrzeli, nato besedotvorje."),
    "Je suis très complexée par mon corps": ("Revija za mlade, rubrika z nasveti", "Pismo najstnice, ki je nezadovoljna s svojim telesom, in odgovor. Glagoli v oklepajih v ustrezni obliki."),
    "Déchets dans la mer: les pailles en plastique bientôt interdites?": ("D’après: 1jour1actu.com, 2018", "Članek o prepovedi plastike za enkratno uporabo v EU. Besedilo z vrzelmi (ena beseda)."),
    "Aarhus, l’autre perle du Danemark": ("D’après: leparisien.fr, 2018", "Reportaža o danskem mestu Aarhus: zabaviščni park, muzeja ARoS in Den Gamle By, peš cona."),
    "Désorientale": ("Négar Djavadi, «Désorientale»", "Odlomek iz romana: pripovedovalka se spominja francoskega liceja Razi v Teheranu in materine ljubezni do Francije."),
    "D’où vient le changement d’heure?": ("D’après: ptitlibe.liberation.fr, 2018", "Članek o zgodovini premikanja ure v Franciji. Glagoli v oklepajih v preteklih časih."),
    "Des chrétiens et des Maures": ("D’après: Daniel Pennac, «Des chrétiens et des Maures»", "Odlomek v odvisnem govoru; povedi je treba prepisati v premi govor."),
    "De la philo pour les enfants?": ("D’après: «Le P’tit Libé», n°80, 2018", "Uvodnik filozofinje o filozofiji za otroke. Besedilo z vrzelmi, sopomenka in protipomenka."),
    "Bébé RER": ("France Inter, 22/6/2018", "Radijski prispevek o ženski, ki je rodila na vlaku RER v Parizu."),
    "François Damiens": ("France Info, 24/1/2017", "Radijski prispevek o atentatu Françoisa Damiensa na kralja Ludvika XV. leta 1757."),
}

BEBE = VF("Bébé RER", [
    ("Une femme a accouché dans RER (le métro parisien).", "V", "»sa mère a accouché dans la rame d’un RER«."),
    ("La femme raconte qu’elle voyageait avec son mari.", "F", "Potovala je z otrokoma, moža ni bilo zraven."),
    ("Elle était accompagnée de ses deux enfants.", "V", "»Avec ses deux aînés, âgés de 7 et 2 ans«."),
    ("Deux personnes l’ont aidée à accoucher.", "V", "»deux passagères … se sont improvisées sage-femme«."),
    ("Le métro ne s’est pas arrêté quand elle a accouché.", "F", "»Le train s’est donc arrêté à la station Auber«."),
    ("Il était alors dix heures du matin.", "F", "»Il était 11h10«."),
    ("Le trafic a été interrompu pendant une heure.", "F", "»pendant trois quarts d’heure«."),
    ("En apprenant la raison de cette interruption, les voyageurs ont bien réagi.", "V", "»les voyageurs ont pris les choses avec philosophie«."),
    ("Le bébé s’appelle Jean-Louis.", "F", "»finalement le petit s’appelle Mohamed«."),
    ("La société de transports lui a offert une carte de transport gratuite jusqu’à ses 25 ans.", "V", "»Jusqu’à ses 25 ans, il pourra voyager gratis«."),
], navodilo="Écoutez attentivement l’enregistrement et indiquez si les affirmations suivantes sont vraies (V) ou fausses (F).")

OR = {
    1: {
        "A": [
            REL("Romain Duris: Ado, je dessinais pour dire j’existe", {
                "A": "Glasba je spodbujala njegovo domišljijo; doma je bila vedno prisotna.", "B": "Dolgo se ni sprijaznil, da je igra njegov poklic.",
                "C": "Risati je bilo zanj zelo naravno, od otroštva.", "D": "Že kot otrok se je odločil, da bo vedno vesel.",
                "E": "Poslušal je rap in reggae in prevzemal njune motive.", "F": "Očetovi načrti so se mu zdeli preveč togi.",
                "G": "Ustvarjalnost je odprtost duha in energija iz otroštva.", "H": "Risbe je obešal po sobi, da bi prekril bele stene.",
                "I": "Ni dovolj karierist, da bi tako razmišljal.", "J": "Uporen najstnik, generacija brez interneta.",
            }, [
                ("Comment définissez-vous la créativité?", "G", "»C’est une ouverture d’esprit et une énergie …«"),
                ("Qu’est-ce qui a permis de développer votre imaginaire?", "A", "»Dans mon cas, c’était la musique.«"),
                ("Et le dessin?", "C", "»C’était pour moi très naturel de prendre un crayon et du papier.«"),
                ("Et ensuite, que faisiez-vous de ces créations?", "H", "»Je les affichais dans ma chambre«."),
                ("Votre père était architecte, j’imagine que vous le voyiez souvent dessiner.", "F", "»ses immenses plans … trop structuré, trop rigide«."),
                ("À quoi ressemblait votre adolescence?", "J", "»je m’opposais à l’école et à toute forme d’autorité«."),
                ("Quelle musique vous inspirait à cet âge?", "E", "»j’écoutais beaucoup de rap et de reggae«."),
                ("… Quelles ont été les conséquences sur vous et sur votre rapport au travail d’acteur?", "B",
                 "»J’ai mis beaucoup de temps à me faire à l’idée que c’était mon métier.« Odveč sta D in I."),
            ], navodilo="Reliez les questions (marquées par des chiffres) aux réponses (marquées par des lettres). Attention: il y a plus de réponses que de questions."),
            VF("Le palmarès des villes où il fait bon vivre", [
                ("La ville de Toulouse est l’une des quatre premières villes que choisiraient les Franciliens.", "V",
                 "JUSTIFICATION: »Quatre villes arrivent en tête des destinations rêvées des Franciliens: Bordeaux, puis Lyon et Nantes, à égalité, puis Toulouse.«"),
                ("C’est surtout la mer qui attire les Franciliens dans le Sud.", "F", "JUSTIFICATION: »le soleil reste l’attraction principale«."),
                ("La majorité des Franciliens voudraient s’installer dans des villes de l’Ouest car elles offrent une grande qualité de vie.", "F",
                 "JUSTIFICATION: »Cinq des onze premières villes citées sont situées dans le sud de la France« (sanjajo o jugu, ne o zahodu)."),
                ("Dans le classement, les premières villes de l’Ouest ne sont pas des métropoles.", "V",
                 "JUSTIFICATION: »ce sont des villes plutôt discrètes ou ignorées, qui arrivent en tête de notre classement«."),
                ("Ces villes figurent en tête du palmarès aussi grâce à l’engagement de leurs mairies.", "V",
                 "JUSTIFICATION: »Les autorités locales y ont beaucoup contribué, elles se sont mobilisées …«"),
                ("C’est le port militaire qui rend la ville de Brest attractive.", "F",
                 "JUSTIFICATION: »Brest, dont le port militaire n’est pas l’argument le plus séduisant.«"),
                ("Dans les métropoles régionales, les prix des logements ont beaucoup baissé.", "F",
                 "JUSTIFICATION: »leur attractivité a entraîné une forte augmentation des prix de l’immobilier«."),
            ], navodilo="Pour chaque affirmation, écrivez si elle est vraie (V) ou fausse (F), puis justifiez votre choix en recopiant la partie du texte appropriée.",
               tocke_na=2),
        ],
        "B": [
            TLC("Un million de Français ont réussi à arrêter de fumer", [
                (["Le", "ø", "En"], "A", "Datum na začetku stavka z določnim členom: Le 1er mai est …"),
                (["que", "qui", "qu’"], "B", "Oziralni zaimek v vlogi osebka: ceux qui en consomment."),
                (["également", "égaux", "égal"], "A", "Prislov »tudi«: sont également concernés."),
                (["d’", "à", "ø"], "A", "»L’objectif est d’atteindre«: être de + nedoločnik po samostalniku objectif."),
                (["sa", "leurs", "leur"], "C", "Več lastnikov, ena stvar: leur consommation."),
                (["vendues", "vendu", "vendus"], "C", "Ujemanje z »les paquets« (m. sp. mn.): vendus."),
            ], navodilo="Lisez le texte et cochez la bonne réponse.", poglavja=["besedisce_fr", "zaimki_fr"]),
            MOT("Un million de Français ont réussi à arrêter de fumer", [
                ("augmenter", "augmentation", "Za »une« samostalnik: une augmentation d’un euro."),
                ("chimie", "chimiques", "Pridevnik ob »substances« (ž. sp. mn.)."),
            ], navodilo="Continuez à lire le texte et complétez les espaces vides par les termes convenables tirés de la même famille de mots que les mots en italique.",
               poglavja=["besedisce_fr"]),
            MOT("Je suis très complexée par mon corps", [
                ("savoir", "sais", "Sedanjik, 1. oseba ednine."),
                ("accepter", "accepter", "Nedoločnik za predlogom ali modalnim glagolom."),
                ("essayer", "essaie / essaye", "Glagol na -yer ima v sedanjiku dve obliki."),
                ("pouvoir", "pourront / peuvent / pourraient / vont pouvoir", "Ključ sprejme več časov."),
                ("questionner", "questionnant", "Deležnik sedanjika (gérondif: en questionnant)."),
                ("voir", "vois", "Sedanjik, 1. oseba ednine."),
                ("prendre", "prends", "Sedanjik (ali velelnik 2. osebe)."),
                ("ne pas disparaître", "ne disparaît pas / ne disparaîtra pas", "Zanikanje ne … pas okoli spregane oblike."),
            ], navodilo="Lisez le texte, puis inscrivez les formes convenables des verbes entre parenthèses à la place indiquée.",
               poglavja=["sedanjik_fr"]),
            TL("Déchets dans la mer: les pailles en plastique bientôt interdites?", [
                ("contre", "lutter contre."),
                ("qui", "Oziralni zaimek v vlogi osebka: un camion-poubelle qui est jeté."),
                ("d’", "Za izrazi količine: des millions d’animaux."),
                ("que", "Primerjava: plus de plastique que de poissons."),
                ("tous", "»tous les pays« (m. sp. mn.)."),
                ("une", "»utilisés qu’une seule fois«."),
                ("s’ / quand", "»même s’ils sont petits«."),
                ("qu’", "Oziralni zaimek v vlogi predmeta: les objets qu’on retrouve."),
                ("leur / cette / la", "»interdire leur fabrication«."),
                ("par", "»par exemple«."),
            ], navodilo="Lisez le texte et complétez-le (un mot par espace).", poglavja=["besedisce_fr", "zaimki_fr"]),
        ],
    },
    2: {
        "A": [BEBE],
        "B": [
            REP("François Damiens", [
                ("En quelle saison se déroule l’évènement décrit dans cet enregistrement?", "En hiver.", "»au mois de janvier 1757, alors que l’hiver s’est abattu«."),
                ("Quel est le roi impliqué dans cet évènement?", "Louis XV.", "»le roi Louis XV décide de quitter Versailles«."),
                ("L’incident s’est produit à", ["7h45.", "15h45.", "17h45."], "C", "»Il est 17h45.«"),
                ("Lors de cet incident, le roi était", ["seul.", "avec la reine.", "entouré de beaucoup de gens."], "C", "»la foule des courtisans qui entourent le souverain«."),
                ("L’arme utilisée par François Damiens était un canif, qui est", ["un couteau.", "une arme à feu.", "un marteau."], "A", "»un coup de couteau … un vulgaire canif«."),
                ("Suite à cette attaque, le roi", ["a été légèrement blessé.", "a été gravement blessé.", "est décédé."], "A", "»Il en résulte une simple égratignure«."),
                ("Avant de commettre cet acte, François Damiens était", ["courtisan.", "soldat.", "bourreau."], "B", "»Cet ancien soldat, devenu le valet …«"),
                ("Un souverain français avait été assassiné", ["145 ans auparavant.", "146 ans auparavant.", "147 ans auparavant."], "C", "Henrik IV.: »ce crime avait eu lieu 147 ans plus tôt«."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions suivantes ou cochez la bonne réponse."),
        ],
    },
    3: [
        PIS("Courriel", "Pendant les vacances, vous avez fait un job saisonnier. Vous écrirez un courriel à votre correspondant(e) français(e) "
            "où vous lui parlerez de cet emploi en lui décrivant le travail que vous avez fait, l’endroit où vous avez travaillé et les collègues "
            "que vous avez rencontrés. Enfin, vous demanderez à votre correspondant(e) s’il/si elle a déjà eu un tel job.", [], "120–150", [
            "## Zgradba e-sporočila",
            ("Nagovor in uvod: »Salut Léa, cet été, j’ai travaillé …«.", "Tikanje."),
            ("Kakšno delo si opravljal(a).", "Passé composé: »J’ai servi des glaces …«"),
            ("Kje si delal(a).", "»dans un camping au bord de la mer«."),
            ("Sodelavci, ki si jih spoznal(a).", "Imparfait za opis: »Ils étaient sympas …«"),
            ("Vprašanje: »Et toi, as-tu déjà eu un job d’été?«", "Pozdrav; 120–150 besed."),
        ], 15),
        COMP("Dans une composition, vous traiterez un des deux sujets proposés.", [
            "Quelle est votre plus grande passion dans la vie?",
            "Il vaut mieux faire ses courses dans les hypermarchés que dans les petits magasins. Commentez cette affirmation.",
        ], "220–250", [
            "## Načrt za drugo temo (hipermarketi in male trgovine)",
            ("Uvod: kje večina ljudi danes nakupuje?", "Postavi vprašanje."),
            ("Za hipermarkete: izbira, nižje cene, vse na enem mestu.", "»D’un côté, …«"),
            ("Za male trgovine: kakovost, lokalni izdelki, osebni stik, manj prevozov.", "»De l’autre côté, …«"),
            ("Sklep: lastno stališče.", "220–250 besed."),
            "Pri prvi temi opiši strast (šport, glasba, branje …), kako se je začela, kaj ti daje in kako vpliva na tvoje življenje.",
        ], 20),
    ],
}

VR = {
    1: {
        "A": [
            CPL("Aarhus, l’autre perle du Danemark", [
                ("La ville danoise de Aarhus a reçu plusieurs …… en 2016 et en 2017.", "distinctions / récompenses / prix / titres", "»malgré ces distinctions«."),
                ("Cette attractive cité se situe dans un ……", "port", "»ce charmant port, de 300 000 habitants«."),
                ("Le Danemark a une des plus longues traditions dans le domaine des ……", "parcs d’attractions / jardins", "»Les plus vieux parcs d’attractions au monde sont danois.«"),
                ("… comme les …… qui semblent très vieux", "manèges", "»certains manèges, au charme fou, sont centenaires«."),
                ("… d’autres, comme par exemple les ……, ont une apparence plus contemporaine.", "montagnes russes / trains fantômes / autos tamponneuses",
                 "»les montagnes russes, le train fantôme ou les autos tamponneuses sont … plus modernes«."),
                ("Parfois, les visiteurs se rendent dans ces parcs juste pour y ……", "passer un bon moment", "»aller y passer un bon moment«."),
                ("À Aarhus, on trouve également des …… qui n’existent nulle part ailleurs.", "musées", "»plusieurs musées sans équivalent dans le monde«."),
                ("La particularité de l’ARoS est sa …… de forme ronde", "passerelle", "»une gigantesque passerelle en forme d’anneau«."),
                ("… l’offre de divers …… traditionnels", "repas / plats / produits", "Ženske v nošah ponujajo »un solide repas«."),
                ("Aarhus est très respectueuse des ……", "piétons / cyclistes", "»accorder davantage de place aux piétons et aux cyclistes«."),
            ], navodilo="Complétez les phrases par des informations que vous aurez trouvées dans le texte."),
            REP("Désorientale", [
                ("Le titre qui résumerait le mieux cet extrait est", ["«Une journée au lycée Razi».", "«Mon amour pour la langue française».",
                 "«Fascination des Iraniens pour la France».", "«La vie des Iraniens»."], "C", "Šola, odnos do francoščine in supermarket kažejo očaranost nad Francijo."),
                ("Le vocabulaire français de la narratrice", ["était riche.", "lui avait été transmis par sa mère.", "était meilleur que celui de ses sœurs.",
                 "n’était pas très riche."], "D", "Leïlijini besede so ji bile nerazumljive; francoščine ni marala."),
                ("La narratrice et ses sœurs fréquentaient le lycée Razi car", ["leur mère y était professeure.", "les frais d’entrée n’étaient pas trop élevés.",
                 "c’était le désir de leur mère.", "elles pouvaient y rencontrer des Iraniens riches."], "C", "»ma mère avait tenu à nous scolariser«."),
                ("La narratrice parlait français", ["quand elle faisait ses courses.", "avec ses amis iraniens.", "avec les membres de sa famille.",
                 "quand elle se trouvait à l’école."], "D", "»je refusais de nouer le moindre contact en dehors de l’école«."),
                ("Les élèves iraniens des classes privilégiées", ["apprenaient le français aux autres Iraniens.", "avaient plus d’estime pour le français que pour le persan.",
                 "ne mangeaient pas de riz.", "passaient toujours leurs vacances au Moyen-Orient."], "B", "»de le considérer comme supérieur au persan«."),
                ("Les élèves français du lycée Razi", ["prêtaient leurs habits aux autres lycéens.", "suscitaient l’admiration des autres lycéens.",
                 "trouvaient intéressant d’utiliser des mots iraniens.", "rapportaient à leurs camarades des vêtements de France."], "B",
                 "»Les élèves français étaient considérés comme des dieux«."),
                ("Le supermarché français était un endroit", ["où la famille de la narratrice s’émerveillait devant les produits français.", "où la narratrice évitait d’aller.",
                 "qui livrait ses produits aux épiciers iraniens.", "qui laissait la famille de la narratrice indifférente."], "A",
                 "Izdelki so se jim zdeli »terriblement exotiques«, »un monde fascinant«."),
                ("Trouvez dans le premier paragraphe l’équivalent de «que je ne comprenais pas du tout».", "dont la signification m’échappait totalement", "1. odstavek, 2. vrstica."),
                ("Trouvez dans le dernier paragraphe l’équivalent de «exposés pour attirer le regard».", "offerts à la vue", "»rangés sur des rayonnages en fer, offerts à la vue«."),
                ("Dans la phrase «Se faire accepter par eux était l’activité principale de la récréation», «eux» renvoie à", "les élèves français",
                 "Prejšnji stavek govori o francoskih učencih."),
            ], navodilo="2.1 Cochez la bonne réponse. 2.2 Répondez aux questions conformément aux consignes."),
        ],
        "B": [
            MOT("D’où vient le changement d’heure?", [
                ("être pris", "a été prise / avait été prise", "Trpnik, ujemanje s »Cette décision« (ž. sp.)."),
                ("devenir", "est devenu", "Devenir tvori passé composé z être."),
                ("falloir", "fallait (faudrait je sprejemljivo)", "Odvisni govor v preteklosti: il fallait."),
                ("s’y mettre", "s’y sont mis", "Povratni glagol z être, ujemanje s »Tous les pays«."),
                ("voir", "ont vu / voyaient", "»voir le jour« = nastati; enkratno dejanje."),
                ("être appliqué", "a été appliquée", "Trpnik, ujemanje z »L’heure« (ž. sp.)."),
                ("se rendre", "s’est rendu", "»on s’est rendu compte«: pri »se rendre compte« se deležnik ne ujema."),
                ("créer", "a créé", "Enkratno dejanje: passé composé."),
            ], navodilo="Lisez le texte, puis inscrivez les formes convenables des verbes entre parenthèses au passé à la place indiquée.",
               poglavja=["passe_compose_fr", "imparfait_fr"]),
            TR("Des chrétiens et des Maures", [
                ("Thérèse voulait savoir quand j’allais me décider à faire quelque chose.", "Quand est-ce que tu vas te décider à faire quelque chose? / Quand vas-tu te décider à faire quelque chose?",
                 "Odvisno vprašanje s »quand« postane premo; imparfait → présent."),
                ("Je lui ai demandé s’il ne voulait pas manger un petit peu pour me faire plaisir.", "Tu ne veux pas manger un petit peu, pour me faire plaisir?", "»si« odpade, il → tu."),
                ("Le Petit a répondu qu’il préférerait son papa.", "Je préférerais mon papa. (sprejet tudi: Je préférerai mon papa.)", "Pogojnik ostane; son → mon."),
                ("Je lui ai demandé s’il était bien seul.", "Tu es bien seul? / Es-tu bien seul?", "Vprašanje z da/ne."),
                ("Il m’a fait signe de m’asseoir.", "Assieds-toi! (Asseyez-vous!)", "de + nedoločnik → velelnik."),
                ("Il m’a ordonné de l’écouter.", "Écoute-moi! (Écoutez-moi!)", "Velelnik z zaimkom za glagolom."),
                ("Il m’a assuré qu’il avait vérifié ses sources,", "J’ai vérifié mes sources.", "Plus-que-parfait → passé composé."),
                ("qu’il connaissait le père de mon petit frère à lunettes roses", "Je connais le père de ton petit frère à lunettes roses.", "Imparfait → présent; mon → ton."),
                ("et qu’il n’y avait aucun doute là-dessus.", "Il n’y a aucun doute là-dessus.", "Imparfait → présent."),
                ("Je lui ai demandé s’il ne l’avait pas amené.", "Tu ne l’as pas amené? / Ne l’as-tu pas amené?", "Plus-que-parfait → passé composé."),
            ], navodilo="Transformez le discours indirect en discours direct."),
            TL("De la philo pour les enfants?", [
                ("matière / discipline / science", "»la philosophie est une matière qu’on ne travaille qu’au lycée«."),
                ("auxquelles", "répondre à + questions (ž. sp. mn.): auxquelles."),
                ("ce", "»ce qu’ils écrivent«."),
                ("sur / concernant", "»questions sur la vie, la mort …«"),
                ("leurs", "»débattre avec leurs parents«."),
                ("garçons", "»entre les filles et les garçons«."),
                ("toi", "Velelnik povratnega glagola: Rappelle-toi."),
                ("en", "»pouvoir en discuter« (discuter de qc)."),
                ("évoluer", "Sopomenka za »changer«: des idées qui peuvent évoluer."),
                ("la différence", "Protipomenka za »la ressemblance«."),
            ], navodilo="3.1 Lisez le texte et complétez-le (un mot par espace). 3.2 Synonyme. 3.3 Antonyme.", poglavja=["besedisce_fr", "zaimki_fr"]),
        ],
    },
    2: {
        "A": [BEBE],
        "B": [
            REP("François Damiens", [
                ("En quelle saison se déroule l’évènement décrit dans cet enregistrement?", "En hiver.", "Januar 1757."),
                ("Quel est le roi impliqué dans cet évènement?", "Louis XV.", "»le roi Louis XV«."),
                ("À quelle heure l’incident s’est-il produit?", "À 17h45.", "»Il est 17h45.«"),
                ("Est-ce que beaucoup de gens étaient présents lors de cet incident?", "Oui.", "»la foule des courtisans qui entourent le souverain«."),
                ("Quelle arme François Damiens a-t-il utilisée?", "Un couteau. / Un canif.", "»un vulgaire canif«."),
                ("Avant d’être valet, que faisait François Damiens?", "Il était soldat.", "»Cet ancien soldat«."),
                ("Quel souverain a été assassiné 147 ans auparavant?", "Henri IV.", "»l’assassinat d’Henri IV par Ravaillac«."),
                ("Combien de temps après le jugement François Damiens a-t-il été exécuté?", "Deux jours plus tard.", "»Deux jours plus tard, il est emmené place de Grève«."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions suivantes."),
        ],
    },
    3: [
        PIS("Courriel", "Svojemu francoskemu prijatelju/Svoji francoski prijateljici napišite elektronsko sporočilo, v katerem mu/ji poveste, "
            "da ste v zadnjem letu kot prostovoljec/prostovoljka pomagali dobrodelni organizaciji. Razložite mu/ji tudi, zakaj ste se odločili "
            "za prostovoljstvo, kaj ste kot prostovoljec/prostovoljka počeli in kako vam je bilo to delo všeč.", [], "150–180", [
            "## Zgradba e-sporočila",
            ("Nagovor in novica: »Cette année, j’ai été bénévole pour …«.", "Tikanje."),
            ("Zakaj prostovoljstvo (pomagati drugim, izkušnje).", "»J’ai décidé de … parce que …«"),
            ("Kaj si počel(a) (pomoč starejšim, zbiranje hrane, delo z otroki).", "Passé composé in imparfait."),
            ("Kako ti je bilo všeč.", "»Cette expérience m’a beaucoup plu …«"),
            ("Pozdrav.", "150–180 besed."),
        ], 15),
        COMP("Dans une composition, vous traiterez un des deux sujets proposés.", [
            "Comment la famille de Lou a-t-elle accueilli No chez elle? Comment No s’est-elle comportée lors de cette période?",
            "Dans le roman, on peut lire «La vérité, c’est que les choses sont ce qu’elles sont. La réalité reprend toujours le dessus et l’illusion "
            "s’éloigne sans qu’on s’en rende compte. La réalité a toujours le dernier mot». Illustrez cette opposition entre illusion et réalité en vous "
            "appuyant sur des exemples concrets du roman.",
        ], "250–300", [
            "## Načrt za prvo temo (No pri Loujini družini)",
            ("Uvod: Lou prepriča starša, da No sprejmeta k sebi.", "Kdaj in zakaj."),
            ("Družina: oče je naklonjen, mama se počasi prebudi iz depresije.", "Konkretni prizori."),
            ("No: najprej hvaležna in urejena, nato vse bolj zaprta, alkohol, tablete.", "Sprememba vedenja."),
            ("Konec bivanja: No mora oditi; posledice za Lou.", "Sklep in lastno mnenje; 250–300 besed."),
            "Pri drugi temi primerjaj Loujine iluzije (rešiti No, pobeg na Irsko, srečna družina) z realnostjo (No izgine, problem brezdomstva ostane).",
        ], 20, delo="Delphine de Vigan: «No et moi»"),
    ],
}
