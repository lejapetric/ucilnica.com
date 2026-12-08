# Francoščina, jesenski rok 2025 (M252-261-1-1/2/3 osnovna, M252-262-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M252-261-1-4; razlage so naše.
LETO, ROK = 2025, "jesenski"
DATUM = "sobota, 30. avgust 2025"
RIC = {
    "OR": {1: "https://www.ric.si/mma/M252-261-1-1.pdf/2026041009062214/?m=1775804782", 2: "https://www.ric.si/mma/M252-261-1-2.pdf/2026041009062258/?m=1775804782", 3: "https://www.ric.si/mma/M252-261-1-3.pdf/2026041009062253/?m=1775804782"},
    "VR": {1: "https://www.ric.si/mma/M252-262-1-1.pdf/2026041009062218/?m=1775804782", 2: "https://www.ric.si/mma/M252-262-1-2.pdf/2026041009062250/?m=1775804782", 3: "https://www.ric.si/mma/M252-262-1-3.pdf/2026041009062287/?m=1775804782"},
    "ocenjevanje": "https://www.ric.si/mma/M252-261-1-4.pdf/2026041009100335/?m=1775805003",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2026041009203545",
}
TOCKE = {("OR", 1): 40, ("OR", 2): 17, ("OR", 3): 38, ("VR", 1): 42, ("VR", 2): 17, ("VR", 3): 38}

VIRI = {
    "La cité médiévale de Cesky Krumlov": ("D’après: francetvinfo.fr, 2024",
        "Članek o češkem srednjeveškem mestecu Český Krumlov, ki ga preplavljajo turisti (predvsem iz Kitajske), in o ukrepih mestnih oblasti."),
    "Rencontre avec Yusra Mardini": ("D’après: vogue.fr, 2023",
        "Intervju s sirsko begunko in olimpijsko plavalko Yusro Mardini, po čigar zgodbi je nastal film »Les Nageuses«; vprašanja je treba povezati z odgovori (dva sta odveč)."),
    "Qui a inventé le train?": ("D’après: 1jour1actu.com, 2023", "Kratek članek o zgodovini vlaka od rudniških vozičkov do TGV. Najprej izbirne vrzeli, nato besedotvorje."),
    "Je rougis tout le temps": ("D’après: Okapi Nº1049", "Pismo dekleta, ki pogosto zardeva, in odgovor svetovalke. Glagoli v oklepajih (brez preteklih časov)."),
    "Trois infos intéressantes sur le Mont-Saint-Michel": ("D’après: 1jour1actu.com, 2023", "Tri zanimivosti o Mont-Saint-Michelu (Disney, prebivalci, kip kot strelovod). Besedilo z vrzelmi."),
    "Netflix et le monde du cinéma": ("D’après: franceculture.fr, 2019",
        "Komentar o sporu med filmskimi festivali in Netflixom (Berlinale, Cannes, Benetke) ter o prihodnosti kinodvoran."),
    "Roman Doduik": ("D’après: Phosphore, 15 mars 2024",
        "Intervju s 25-letnim komikom in tiktokerjem Romanom Doduikom; vprašanja je treba povezati z odgovori (dva sta odveč)."),
    "Une aventure en VTT de Liam Garner": ("D’après: francetvinfo.fr, 2023", "Novica o 17-letnem Liamu Garnerju, ki je s kolesom prevozil pot od Aljaske do Ushuaie. Glagoli v oklepajih v preteklih časih."),
    "En Ukraine, la question de changer le nom russe «Kiev» en langue locale réapparaît": ("D’après: lefigaro.fr, 2022",
        "Članek o imenih Kiev/Kyiv in Biélorussie/Bélarus s šestimi napakami v označenih vrsticah."),
    "Une semaine chez un agriculteur": ("D’après: lemondedesados.fr, 2023", "Reportaža o pariškem osnovnošolcu Maximu, ki je opravil praktični teden na ekološki kmetiji. Besedilo z vrzelmi."),
    "Le parcours de la flamme olympique": ("RFI, Français facile, 2023", "Radijska novica o poti olimpijskega ognja po Franciji pred igrami Pariz 2024 z izjavo Tonyja Estangueta."),
    "Steff Howells": ("franceinfo, «L’étoile du jour»", "Radijski prispevek o valižanskem igralcu ragbija, ki ga je soigralec po srčnem zastoju oživljal 17 minut."),
}

FLAMME = VF("Le parcours de la flamme olympique", [
    ("La flamme olympique sera allumée cent jours avant les Jeux olympiques.", "V", "»allumée à Olympie … cent jours avant le début des JO«."),
    ("En France, la flamme traversera uniquement les villes.", "F", "Pot vodi »à travers des villes et villages de France«."),
    ("Ceux qui porteront la flamme seront tous des personnages célèbres.", "F", "Nosilci bodo »anonymes ou célèbres«."),
    ("La flamme passera dans 54 territoires.", "F", "Estanguet pravi »dans 64 territoires«."),
    ("Selon les mots de Tony Estanguet, le président de Paris 2024, cet événement sera magique.", "V", "»il va être magique«."),
    ("Tony Estanguet voudrait associer à ce projet également des non sportifs.", "V", "»même s’ils ne sont pas connectés au monde du sport«."),
    ("Tony Estanguet est content de voir beaucoup d’enthousiasme chez la plupart des acteurs de ce projet.", "V", "»je sens un enthousiasme … de beaucoup d’acteurs«."),
    ("Pour accueillir la flamme, les villes-étapes ont payé 180 000 euros.", "V", "»les villes-étapes ont dû débourser la somme de 180 000 euros«."),
    ("Parmi les personnalités qui porteront la flamme, il y aura un astronaute et une nageuse.", "V", "Astronavt Thomas Pesquet in plavalka Laure Manaudou."),
], navodilo="Écoutez attentivement l’enregistrement et indiquez si les affirmations suivantes sont vraies (V) ou fausses (F).")

OR = {
    1: {
        "A": [
            REP("La cité médiévale de Cesky Krumlov", [
                ("Quel est le plus grand inconvénient pour la vieille ville de Cesky Krumlov dont on parle dans le texte?",
                 "Elle est victime de son succès. / La venue massive de visiteurs.", "Mesto »commence … à être victime de son succès« zaradi množičnega turizma."),
                ("Actuellement, d’où viennent la plupart des touristes?", "De Chine.", "Nekoč iz Avstrije in Nemčije, danes »des dizaines de cars remplis de touristes chinois«."),
                ("Combien de personnes visitent Cesky Krumlov chaque année?", "Plus d’un million et demi.", "»plus d’un million et demi de visiteurs par an«."),
                ("Pourquoi est-ce que les touristes ne contribuent pas beaucoup à l’économie de la ville?", "Ils ne passent ici que quelques heures.",
                 "Obisk »pas aussi rentable … car les touristes ne passent ici que quelques heures«."),
                ("Qu’est-ce que les responsables en République Tchèque ont fait pour contrôler le nombre de touristes?", "Ils ont mis en place une taxe.",
                 "Nova taksa: vsak turistični avtobus plača 50 evrov."),
                ("Quel est l’objectif de l’action artistique lancée à Cesky Krumlov?", "Inciter les gens à revenir habiter dans le centre-ville.",
                 "Projekt umetnice naj ljudi spodbudi, da se vrnejo živet v središče."),
                ("Qui a essayé d’attirer l’argent chinois et les touristes dans la République Tchèque?", "Milos Zeman, le président tchèque.",
                 "»le président tchèque, Milos Zeman, a commencé à mener une campagne active«."),
                ("Qu’est-ce qu’il y a de particulier dans la ville de Dongguan?", "On peut y voir des cités européennes clonées et construites à l’identique.",
                 "V Dongguanu so zgradili kopije desetih evropskih mest, tudi Českega Krumlova."),
            ], navodilo="Répondez aux questions."),
            REL("Rencontre avec Yusra Mardini", {
                "A": "Razlogi za knjigo: da ljudje izvedo, kaj so doživeli, in nagovor beguncem.", "B": "Film lepo pokaže odnos s sestro.",
                "C": "Upa, da bo nekoč ustvarila svojo znamko oblačil.", "D": "Naslov »Butterfly«: sramežljiv otrok, ki je postal glas beguncev.",
                "E": "Pri 18 letih se je pridružila ekipi; izkušnja ji je spremenila življenje.", "F": "Deset treningov na teden.",
                "G": "Naučil jo je biti močna in vztrajati.", "H": "Pisanje je bilo težko, a nekateri deli tudi zabavni.",
                "I": "Grozljivi posnetki iz Sirije in občutek krivde.", "J": "Plavati je začela pri treh letih; v družini so plavali vsi.",
            }, [
                ("Comment est né ton amour pour la natation?", "J", "Začetek ljubezni do plavanja: »J’ai commencé à nager à l’âge de trois ans.«"),
                ("Qu’est-ce que ce sport t’a apporté?", "G", "Kaj ji je šport dal: »Il m’a appris à devenir forte, à réessayer …«"),
                ("Pourquoi as-tu voulu écrire un livre?", "A", "»Il y a plusieurs raisons, mais je voulais surtout que les gens sachent …«"),
                ("Peux-tu nous expliquer le titre de ton livre?", "D", "»Je l’ai intitulé «Butterfly» parce que …«"),
                ("Comment s’est passée l’écriture?", "H", "»C’était très difficile car j’ai dû raconter en détail …«"),
                ("Qu’est-ce que cela fait de rejoindre une équipe de natation olympique?", "E", "»J’avais seulement 18 ans quand j’ai rejoint cette équipe.«"),
                ("Que penses-tu du film «Les Nageuses»?", "B", "»il décrit très bien la relation … avec ma sœur«: odgovor o filmu."),
                ("Outre les maillots de bain, quelle est ta relation à la mode?", "C", "Moda: želi ustvariti »ma propre marque de vêtements«. Odveč sta F in I."),
            ], navodilo="Reliez les questions (marquées par des chiffres) aux réponses (marquées par des lettres). Attention: il y a plus de réponses que de questions."),
        ],
        "B": [
            TLC("Qui a inventé le train?", [
                (["Au", "À", "Dans"], "A", "»Au Moyen Âge«: à + le = au pred obdobjem moškega spola."),
                (["facile", "faciles", "facilement"], "C", "Glagol »faire glisser« dopolnjuje prislov: plus facilement."),
                (["les", "aux", "Ø"], "A", "»aider quelqu’un«: glagol aider ima premi predmet, zato aider les mineurs."),
                (["comme", "que", "pour"], "B", "Primerjava: plus vite que toi."),
            ], navodilo="Lisez le texte et cochez la bonne réponse.", poglavja=["besedisce_fr", "cleni_fr"]),
            MOT("Qui a inventé le train?", [
                ("rapidement", "rapide", "Za »un peu plus« pred samostalnikom stoji pridevnik: une locomotive plus rapide."),
                ("électricité", "électriques", "Pridevnik ob »des machines« (ž. sp. mn.): électriques."),
                ("vite", "vitesse", "»Le premier train à grande vitesse« (TGV): samostalnik."),
                ("encouragement", "encourager", "Za »il faut« stoji nedoločnik: encourager."),
            ], navodilo="Continuez à lire le texte et complétez les espaces vides par les termes convenables tirés de la même famille de mots que les mots en italique.",
               poglavja=["besedisce_fr"]),
            MOT("Je rougis tout le temps", [
                ("être", "es", "Est-ce que tu es sûre: présent 2. osebe ednine."),
                ("rougir", "rougissent", "Glagol 2. skupine (-ir, -issons): tes camarades rougissent."),
                ("se transformer", "se transforme", "»ce corps qui se transforme«: présent, 3. oseba ednine."),
                ("devoir", "dois / devras / devrais", "Nasvet: tu dois, tu devras ali vljudno tu devrais accepter."),
                ("dire", "dis", "Velelnik 2. osebe ednine: dis aux autres."),
                ("voir", "verras / vas voir", "Prihodnost: tu verras ali tu vas voir."),
                ("avoir", "avoir", "Za »pour« stoji nedoločnik."),
                ("pouvoir", "peuvent / pourraient / pourront", "Osebek »les techniques« (množina)."),
            ], navodilo="Lisez le texte, puis inscrivez les formes convenables des verbes entre parenthèses à la place indiquée. Attention: n’utilisez pas les temps du passé.",
               poglavja=["sedanjik_fr", "prihodnjik_pogojnik_fr"]),
            TL("Trois infos intéressantes sur le Mont-Saint-Michel", [
                ("en", "Pred letnico: en 2010."),
                ("Ses", "Svojilni zaimek za množino (parents), velika začetnica na začetku povedi."),
                ("dans", "»Ils vivent dans un très beau château.«"),
                ("qui", "Oziralni zaimek v vlogi osebka: l’abbaye qui se trouve à son sommet."),
                ("d’", "»beaucoup de« + samostalnik; pred samoglasnikom d’escaliers."),
                ("chaque", "»chaque année«, vsako leto."),
                ("contre", "»se battre contre un dragon«. Ključ sprejme tudi avec in comme."),
                ("Cette / La", "Kazalni zaimek ali člen pred »statue« (ž. sp.)."),
            ], navodilo="Lisez le texte et complétez-le (un mot par espace).", poglavja=["besedisce_fr", "zaimki_fr"]),
        ],
    },
    2: {
        "A": [FLAMME],
        "B": [
            REP("Steff Howells", [
                ("Quel âge a le Britannique Steff Howells?", "27 ans.", "»à 27 ans à peine«."),
                ("Quel sport pratique-t-il?", "Le rugby.", "»Il est rugbyman.«"),
                ("Où s’est-il réveillé après l’accident?", ["Sur le terrain.", "À l’hôpital.", "Dans l’ambulance."], "B", "»je me suis réveillé à l’hôpital«."),
                ("Que lui est-il arrivé sur le terrain?", ["Il s’est cassé la jambe.", "Il s’est blessé à la tête.", "Son cœur s’est arrêté."], "C", "»arrêt cardiaque fulgurant«."),
                ("Qui est intervenu en premier pour l’aider?", ["Un joueur de son équipe.", "Un chirurgien dans le public.", "L’arbitre principal."], "A",
                 "Soigralec Dave (ki je sicer kirurg) je pritekel z drugega konca igrišča; ni bil med gledalci."),
                ("Combien de temps sa réanimation a-t-elle duré?", ["7 minutes.", "17 minutes.", "27 minutes."], "B", "»au bout de 17 minutes«."),
                ("Avant l’accident, Howells", ["avait eu beaucoup de problèmes de santé.", "était au début de sa carrière sportive.", "était en bonne santé."], "C",
                 "»je suis en bonne santé, j’ai une vie parfaitement saine«; odigral je že več kot 150 tekem."),
                ("Quel message veut-il passer à l’occasion de la Semaine internationale de la santé masculine?",
                 ["Il faut adopter un mode de vie sain.", "Il faut apprendre les gestes de premiers secours.", "Il faut limiter la consommation de boissons énergisantes."], "B",
                 "»Apprenez les gestes qui sauvent … formez-vous aux premiers secours«."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions ou cochez la bonne réponse."),
        ],
    },
    3: [
        PIS("Mail", "Vous désirez avoir un animal de compagnie. Vous écrirez un mail à votre correspondant(e) français(e) pour lui parler de votre désir.\n\n"
            "Vous décrirez votre animal de compagnie idéal et vous expliquerez pourquoi vous désirez tant avoir cet animal de compagnie. Vous "
            "décrirez ensuite comment vous allez convaincre vos parents d’accepter l’arrivée de cet animal dans votre vie. Enfin, vous demanderez à "
            "votre correspondant(e) de vous raconter ses propres expériences sur ce sujet.", [], "120–150", [
            "## Zgradba e-sporočila",
            ("À, Objet: »Mon rêve: un chien!«; nagovor »Salut Hugo,«.", "Tikanje."),
            ("Opis idealne živali (vrsta, velikost, barva, značaj).", "Pridevniki za samostalnikom in ujemanje: une petite chatte noire et calme."),
            ("Zakaj si jo želiš (družba, odgovornost, gibanje).", "»J’aimerais tant avoir … parce que …«"),
            ("Kako boš prepričal starše (skrbel boš zanjo, plačal hrano, sprehajal).", "Futur simple: »Je promettrai …, je m’occuperai …«."),
            ("Vprašanje o njegovih izkušnjah in pozdrav.", "»Et toi, as-tu un animal? Raconte-moi!«; 120–150 besed."),
        ], 18),
        COMP("Dans une composition, vous traiterez un des deux sujets proposés.", [
            "Mon rôle dans la lutte pour un avenir durable", "Les avantages et les inconvénients de l’apprentissage en ligne pour les jeunes",
        ], "220–250", [
            "## Načrt za drugo temo (učenje na spletu)",
            ("Uvod: izkušnja s šolanjem na daljavo med epidemijo in vprašanje.", "»Depuis la pandémie, l’apprentissage en ligne …«"),
            ("Prednosti: prilagodljivost, lasten tempo, dostop do virov, prihranek časa.", "»D’un côté, …«"),
            ("Slabosti: osamljenost, manj motivacije, zasloni, tehnične težave.", "»D’un autre côté, …«"),
            ("Sklep: tehtanje in lastno stališče (kombinacija obeh oblik).", "»À mon avis, …«; 220–250 besed."),
            "Pri prvi temi naštej konkretna dejanja (ločevanje odpadkov, kolo namesto avtomobila, manj mesa, prostovoljstvo) in razloži, zakaj štejejo.",
        ], 20),
    ],
}

VR = {
    1: {
        "A": [
            REP("Netflix et le monde du cinéma", [
                ("Le festival international du film de Berlin a inclus dans son programme des films produits par Netflix. (V/F)", "V",
                 "Film »Elisa y Marcela«, ki ga je produciral Netflix, je bil v tekmovalnem programu Berlinala."),
                ("Quel critère a été imposé aux films pour leur participation au festival de Cannes?", "Ils doivent sortir en salles.",
                 "Cannes je zahteval, da vsi filmi v tekmovanju »sortir en salles«."),
                ("Quel est le danger pour les festivals s’ils ignorent les films produits par des plateformes numériques?",
                 "De perdre en influence. / De laisser passer des chefs-d’œuvres.", "»au risque de perdre toujours un peu plus en influence«."),
                ("Quel prix le film «Roma» a-t-il gagné?", "Le Lion d’or.", "»premier film produit par Netflix à remporter le Lion d’or«."),
                ("Pourquoi la réalisatrice Isabel Coixet a-t-elle décidé de se tourner vers Netflix pour produire son film?",
                 "Son film a été rejeté par les producteurs de cinéma indépendants allemands. / Elle a passé dix ans à chercher des financements dans le circuit «traditionnel».",
                 "Film je rešil Netflix »après dix ans passés à chercher des financements«."),
                ("François Aymé pense que les gens doivent s’habituer à regarder des films uniquement en ligne. (V/F)", "F",
                 "Meni ravno nasprotno: cineasti naj zavrnejo, da se mora publika prilagoditi izključno spletnim ogledom."),
                ("Citez l’un des inconvénients de Netflix pour ses utilisateurs.",
                 "Ils sont obligés de confier leurs données personnelles. / Ils sont obligés de se laisser guider par les algorithmes. / Ils doivent s’abonner.",
                 "»obligés de confier leurs données personnelles et de se laisser guider par les algorithmes«."),
                ("L’Allemagne jouera un rôle clé dans la définition de nouvelles règles du jeu dans le domaine cinématographique. (V/F)", "F",
                 "Ključna vloga pripada Franciji: »c’est particulièrement à la France que revient le rôle«."),
                ("Quel danger la diffusion en ligne représente-t-elle pour le cinéma?", "Elle risque de remplacer la sortie en salles.",
                 "Najti je treba način, »pour que la diffusion en ligne ne remplace pas la sortie en salles«."),
            ], navodilo="Indiquez si les affirmations suivantes sont vraies (V) ou fausses (F) ou répondez aux questions."),
            REL("Roman Doduik", {
                "A": "Večer, ko je z mamo zapel pesem.", "B": "Kritike bolijo; treba je ohraniti razdaljo.",
                "C": "Ravno nasprotno, serija »Questions gênantes« ga osrečuje.", "D": "Odvisno: nekateri znani ne zaslužijo nič, drugi dobro.",
                "E": "Ja, zdaj mora sprejemati odločitve z odrekanji.", "F": "Gre na ulico v Lyonu in ljudje pridejo sami.",
                "G": "To je hotel: ne želi izključiti staršev.", "H": "Na TikToku je najprej dosegel mlade.",
                "I": "Veliko sanj je že uresničil; vidi se celo kot krupje.", "J": "Predstava se mora nadaljevati.",
                "K": "Že v osnovni šoli je predstavitve pripravljal kot nastope; praksa v gledališču.", "L": "Veliko slabih izkušenj v barih in picerijah.",
            }, [
                ("Qu’est-ce qui t’a donné envie d’être humoriste?", "K", "Začetki: »Dès le collège, j’ai commencé à faire des exposés en les pensant comme des spectacles.«"),
                ("Comment réussis-tu à gérer les critiques?", "B", "»Ça fait forcément mal … La difficulté, c’est de réussir à mettre de la distance.«"),
                ("Est-ce que le fait de devenir humoriste a changé ton quotidien?", "E", "»Oui, beaucoup. Maintenant, je suis obligé de prendre des choix de vie …«"),
                ("Quel est ton plus beau souvenir sur scène?", "A", "»C’est la soirée où j’avais fait une chanson avec ma mère.«"),
                ("Est-ce que tu as eu de mauvaises expériences sur scène?", "L", "»Il y en a eu beaucoup … dans des bars, … dans une pizzeria.«"),
                ("Est-ce que tu es parfois gêné pendant que tu interroges les gens dans la rue?", "C", "»Au contraire, c’est ce qui me rend heureux.«"),
                ("Comment tu choisis les gens que tu interroges?", "F", "»Je pose ma caméra … et les gens viennent spontanément.«"),
                ("Est-ce qu’être tiktokeur rapporte beaucoup d’argent?", "D", "»Ça dépend. Plein de gens très connus ne gagnent pas un euro …«"),
                ("Comment as-tu réussi à être apprécié des ados et des parents en même temps?", "G", "»je n’avais pas envie de les laisser de côté« (starše)."),
                ("C’est quoi ton rêve?", "I", "»J’ai déjà de la chance d’en avoir réalisé beaucoup.« Odveč sta H in J."),
            ], navodilo="Reliez les questions (marquées par des chiffres) aux réponses (marquées par des lettres). Attention: il y a plus de réponses que de questions."),
        ],
        "B": [
            MOT("Une aventure en VTT de Liam Garner", [
                ("quitter", "a quitté", "Zaključeno dejanje v pripovedi: passé composé z avoir."),
                ("être", "était", "Opis okoliščin: C’était en 2021 (imparfait)."),
                ("devoir", "devait / a dû", "»Il devait décrocher …«: kaj je bilo predvideno (imparfait); sprejeto tudi a dû."),
                ("grandir", "grandissait / a grandi", "»plus … plus …«: postopna rast v preteklosti, imparfait; sprejeto tudi passé composé."),
                ("partir", "suis parti", "Partir tvori passé composé z être; ujemanje z »je« (Liam, moški spol)."),
                ("rejoindre", "a rejoint / avait rejoint", "Dejanje pred začetkom vožnje: passé composé ali plus-que-parfait."),
                ("réussir", "a réussi / réussissait", "»Un an et demi plus tard, il a réussi son pari.«"),
                ("rentrer", "est rentré", "Rentrer brez predmeta tvori passé composé z être."),
            ], navodilo="Lisez le texte, puis inscrivez les formes convenables des verbes entre parenthèses au passé à la place indiquée.",
               poglavja=["passe_compose_fr", "imparfait_fr"]),
            FAU("En Ukraine, la question de changer le nom russe «Kiev» en langue locale réapparaît", [
                (2, "de nombreuses citoyens", "nombreux", "»citoyens« je moškega spola: de nombreux citoyens."),
                (5, "que signifie", "qui", "Oziralni zaimek je osebek glagola »signifie«: qui."),
                (7, "Guerre mondial", "mondiale", "Pridevnik se ujema z »la Guerre« (ž. sp.)."),
                (8, "le pays choisis", "choisit", "3. oseba ednine: le pays choisit."),
                (10, "cet nom", "ce", "»cet« le pred samoglasnikom; pred »nom« (soglasnik) je ce."),
                (11, "plus francisé comme", "que", "Primerjava s »plus« zahteva »que«."),
            ], navodilo="Dans le texte ci-dessous, il y a six fautes – aux lignes 2, 5, 7, 8, 10 et 11. Ces fautes ne sont ni des fautes d’orthographe ni des fautes de ponctuation. Repérez-les et corrigez-les dans le texte."),
            TL("Une semaine chez un agriculteur", [
                ("En", "Pred mesecem: en février."),
                ("vie / journée / routine", "»à quoi ressemble la vie d’un paysan«."),
                ("s’", "Posredno vprašanje z »si«; pred »il« → s’il prenait des stagiaires."),
                ("à", "demander à quelqu’un de faire quelque chose."),
                ("du", "se protéger de + le vent → du vent."),
                ("peur", "»j’avais peur de m’ennuyer«."),
                ("avec / chez / pour", "»j’ai cueilli des herbes avec Mathilde«."),
                ("qu’", "Oziralni zaimek v vlogi predmeta (carottes, ki smo jih skuhali): que → qu’ pred »on«."),
                ("travailler", "Za »je ne souhaite pas« stoji nedoločnik."),
            ], navodilo="Lisez le texte et complétez-le (un mot par espace).", poglavja=["besedisce_fr", "zaimki_fr"]),
        ],
    },
    2: {
        "A": [FLAMME],
        "B": [
            REP("Steff Howells", [
                ("Quel âge a le Britannique Steff Howells?", "27 ans.", "»à 27 ans à peine«."),
                ("Quel sport pratique-t-il?", "Le rugby.", "»Il est rugbyman.«"),
                ("Où s’est-il réveillé après l’accident?", "À l’hôpital.", "»je me suis réveillé à l’hôpital«."),
                ("Que lui est-il arrivé sur le terrain?", "Il a subi un arrêt cardiaque. / Il s’est effondré. / Il a perdu connaissance.",
                 "»s’est effondré sur le terrain, arrêt cardiaque fulgurant. Il perd connaissance.«"),
                ("Quelle est la profession du coéquipier qui lui a sauvé la vie?", "Il est chirurgien.", "Dave »dans la vraie vie est chirurgien«."),
                ("Combien de temps le massage cardiaque a-t-il duré?", "17 minutes.", "»au bout de 17 minutes«."),
                ("Combien de matchs Howells a-t-il joués dans sa vie?", "Plus de 150.", "»j’ai joué plus de 150 matchs dans ma vie«."),
                ("Quel message veut-il faire passer à l’occasion de la Semaine internationale de la santé masculine?",
                 "Apprenez les gestes qui sauvent. / Apprenez le massage cardiaque. / Formez-vous aux premiers secours.", "Poziv k učenju prve pomoči."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions."),
        ],
    },
    3: [
        PIS("Mail", "Ste strasten bralec/bralka, vaš francoski prijatelj Léo pa se v prostem času nikakor ne more lotiti branja knjig, čeprav si tega "
            "želi. Napišite mu elektronsko sporočilo, v katerem najprej opišite svoje bralne navade in mu na kratko predstavite knjigo, ki je na vas "
            "v zadnjem času naredila velik vtis. Nato mu razložite, zakaj se vam zdi branje knjig pomembno, in mu svetujte, kako naj se tudi sam "
            "loti branja.", [], "150–180", [
            "## Zgradba e-sporočila",
            ("À, Objet (»Lire, c’est génial!«), nagovor »Salut Léo,«.", "Tikanje."),
            ("Bralne navade: kdaj, kje, koliko bereš.", "Présent in izrazi pogostosti: tous les soirs, souvent, au moins …"),
            ("Kratka predstavitev knjige in vtisa.", "Passé composé: »J’ai lu …, ça m’a beaucoup touché(e) parce que …«"),
            ("Zakaj je branje pomembno (domišljija, besedišče, sprostitev).", "»Selon moi, lire permet de …«"),
            ("Nasveti Léu.", "Velelnik ali »je te conseille de …«: commence par des livres courts, lis avant de dormir."),
            ("Pozdrav.", "150–180 besed."),
        ], 18),
        COMP("Le roman «No et moi» parle d’une amitié vécue entre No et Lou malgré leur différence de milieu social. Cette amitié montre que l’on "
             "peut être solidaire face à la misère. Présentez votre vision des affirmations ci-dessus en vous appuyant sur des exemples tirés du roman.",
             [], "250–300", [
            "## Načrt sestavka o romanu",
            ("Uvod: Lou (nadarjena dijakinja iz srednjega sloja) in No (mlada brezdomka) se spoznata ob šolskem referatu.", "Postavi trditev in svoje stališče."),
            ("1. del: prijateljstvo kljub razlikam (pogovori v kavarnah, Lou No obiskuje, jo pripelje domov).", "Konkretni prizori iz romana."),
            ("2. del: solidarnost (družina sprejme No, Lucas jo skriva, Lou ji išče delo).", "Kaj se pri tem spremeni v Lou in njeni družini."),
            ("3. del: meje solidarnosti (No ne zmore spremeniti življenja, odide).", "Ali prijateljstvo res premaga bedo?"),
            ("Sklep: lastno mnenje.", "250–300 besed."),
        ], 20, delo="Delphine de Vigan: «No et moi»"),
    ],
}
