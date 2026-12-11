# Francoščina, spomladanski rok 2023 (M231-261-1-1/2/3 osnovna, M231-262-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M231-261-1-4; razlage so naše.
LETO, ROK = 2023, "spomladanski"
DATUM = "torek, 13. junij 2023"
RIC = {
    "OR": {1: "https://www.ric.si/mma/M231-261-1-1.pdf/20231009115748/?m=1696845468", 2: "https://www.ric.si/mma/M231-261-1-2.pdf/20231009115757/?m=1696845477", 3: "https://www.ric.si/mma/M231-261-1-3.pdf/20231009120942/?m=1696846182"},
    "VR": {1: "https://www.ric.si/mma/M231-262-1-1.pdf/20231009115823/?m=1696845503", 2: "https://www.ric.si/mma/M231-262-1-2.pdf/20231009115832/?m=1696845512", 3: "https://www.ric.si/mma/M231-262-1-3.pdf/20231009115841/?m=1696845521"},
    "ocenjevanje": "https://www.ric.si/mma/M231-261-1-4.pdf/20231009120954/?m=1696846194",
    "posnetek": "https://www.ric.si/mma_bin.php?id=20231009115703",
}
TOCKE = {("OR", 1): 46, ("OR", 2): 18, ("OR", 3): 35, ("VR", 1): 47, ("VR", 2): 18, ("VR", 3): 35}

VIRI = {
    "Le chat, ce copain de classe pas comme les autres": ("D’après: 1jour1actu.com, 2021",
        "Reportaža o zasebni šoli v L’Isle-sur-la-Sorgue, kjer med učenci prosto živi devet mačk (»ronronthérapie«)."),
    "Leïla Kaddour-Boudadi": ("D’après: telestar.fr, 2021",
        "Intervju z nekdanjo profesorico književnosti, ki je postala voditeljica televizijskih poročil na France 2; vprašanja je treba povezati z odgovori (dva sta odveč)."),
    "Le papa du Petit Prince: inoubliable aventurier du ciel": ("D’après: 1jour1actu.com, 2021",
        "Članek o Antoinu de Saint-Exupéryju kot pilotu letalske pošte. Najprej besedotvorje, nato izbirne vrzeli."),
    "L’invention de la machine à écrire": ("D’après: gralon.net, 2021", "Kratka zgodovina pisalnega stroja. Glagoli v oklepajih v preteklih časih."),
    "Le mont Blanc fond comme neige au soleil": ("D’après: 1jour1actu.com, 2020", "Članek o taljenju ledenikov na Mont Blancu. Besedilo z vrzelmi (ena beseda)."),
    "«On attend de moi que je parle des banlieues»": ("D’après: middleeasteye.net, 2021",
        "Članek o pisateljici Faïzi Guène, avtorici romana »Kiffe kiffe demain«, in o stereotipih o predmestjih."),
    "Les yeux jaunes des crocodiles": ("Katherine Pancol, «Les yeux jaunes des crocodiles»",
        "Odlomek iz romana: Antoine se po ločitvi vrne k Joséphine, ki odplačuje njegovo posojilo; pogovor o preteklosti in njunem odnosu."),
    "L’acteur Christopher Plummer est mort à l’âge de 91 ans": ("D’après: lexpress.fr, 2021", "Novica o smrti kanadskega igralca Christopherja Plummerja. Glagoli v oklepajih v preteklih časih."),
    "L’incroyable histoire du tableau Salvator Mundi": ("D’après: 1jour1actu.com, 2019", "Članek o sliki Salvator Mundi s sedmimi napakami v označenih vrsticah."),
    "«Grâce aux nouvelles technologies, les archéologues sont plus efficaces.»": ("D’après: 1jour1actu.com, 2021",
        "Intervju z arheologom o dronih, skenerjih in 3D-tiskalnikih v arheologiji. Besedilo z vrzelmi (ena beseda)."),
    "Frederick et Florence": ("France Info, 14/2/2021", "Radijski prispevek o kanadskem paru, ki se je po 68 letih vendarle poročil."),
    "Le château de Villesavin": ("France Info, 22/4/2021", "Radijski prispevek o renesančnem gradu Villesavin v pokrajini Sologne."),
}

COUPLE = VF("Frederick et Florence", [
    ("Cet enregistrement présente un couple canadien.", "V", "»Frederick et Florence, deux Canadiens«."),
    ("Leur histoire débute en 1962.", "F", "»Leur histoire commence en 1952.«"),
    ("Au collège, ils ne sont pas amis.", "F", "»Coup de foudre au collège: pendant deux ans, ils ne se quittent pas.«"),
    ("Ils n’habitent pas dans la même ville.", "F", "Frederick je živel »en face de Florence«."),
    ("Florence part étudier dans une grande ville.", "F", "V Toronto je odšel študirat Frederick; Florence je ostala doma."),
    ("Plus tard, chacun s’est marié.", "V", "»Chacun a eu enfants et petits-enfants«; oba sta ovdovela."),
    ("Ils se sont retrouvés grâce à leurs frères.", "V", "»Nos deux frères sont dans la même maison de retraite.«"),
    ("Ils se donnent rendez-vous 5 mois plus tard.", "V", "»Au bout de cinq mois … ils conviennent enfin de se voir.«"),
    ("Florence rend visite à Frederick tard le soir.", "V", "»elle débarque chez lui à dix heures et demie du soir«."),
    ("Ils se marient au mois de février.", "F", "Februarja je bil prvi telefonski klic; poročila sta se avgusta."),
], navodilo="Écoutez attentivement l’enregistrement et indiquez si les affirmations suivantes sont vraies (V) ou fausses (F).")

OR = {
    1: {
        "A": [
            REP("Le chat, ce copain de classe pas comme les autres", [
                ("Quel était l’objectif de la directrice de l’école quand elle a offert l’hospitalité à 9 chats? (Donnez deux éléments)",
                 "Dva od: apporter du calme; rassurer les élèves; relaxer les élèves.", "»Son but? Apporter du calme, rassurer et relaxer ses 75 élèves.« Za točko sta potrebna dva."),
                ("Où les chats peuvent-ils se promener pendant les cours?", "Partout. / Entre sacs à dos, chaises et dictionnaires.", "Sprehajajo se »en toute liberté entre sacs à dos, chaises et dictionnaires«."),
                ("Où les chats sont-ils positionnés en début de semaine quand les élèves reviennent à l’école?", "Derrière la porte de l’école.",
                 "»Le lundi matin, les chats attendent les élèves, assis derrière la porte de l’école.«"),
                ("Comment est qualifiée l’ambiance au collège?", "Détendue. / Rassurante. / Humaine. / Non agressive. / Sans stress.",
                 "Isaure govori o »l’ambiance détendue et rassurante«."),
                ("Qu’est-ce qui aide Louca à mieux travailler à l’école?", "Le fait de caresser un chat. / Le ronronnement du chat.",
                 "»poser ma main dessus m’aide à me concentrer«."),
                ("Pourquoi les élèves mettent-ils leurs blousons sur les tables?", "Pour attirer les chats. / Pour que les chats puissent s’y coucher.",
                 "Mačke rade ležijo v bundah: »Les élèves les laissent alors sur leur table pour les attirer!«"),
                ("Pourquoi personne dans ce collège ne parle fort?", "Pour ne pas faire peur aux chats.", "»se parle sans monter le ton pour ne pas leur faire peur«."),
                ("Quel problème de santé a le fils de l’assistante pédagogique?", "Il est allergique aux poils des chats.", "»son fils Arnaud était allergique à leurs poils«."),
                ("Que font les chats quand arrivent les journalistes?", "Ils disparaissent (en un clin d’œil).", "»les chats disparaissent en un clin d’œil«."),
                ("Trouvez, entre les lignes 1–20, l’équivalent de «amusant».", "drôle", "10. vrstica: »c’était très drôle!«"),
            ], navodilo="1.1 Répondez aux questions. 1.2 Répondez à la question conformément à la consigne."),
            REL("Leïla Kaddour-Boudadi", {
                "A": "Omahovala je med novinarstvom in poučevanjem; najprej je poučevala.", "B": "Starša sta rojena Francoza; predstavlja le sebe.",
                "C": "Poučevala je na podeželski šoli z odličnimi učenci.", "D": "Poročila ob 20h, pomemben termin: veliko razlogov za veselje.",
                "E": "Izobrazba je edina pot naprej; vera v šolo.", "F": "Že prej je vodila poročila, a je bila na France 2 malo pod stresom.",
                "G": "Ni ves čas za računalnikom; potrebuje tek.", "H": "Predvsem delavna; košarka, zdravo tekmovanje.",
                "I": "Po nekaj letih poučevanja nov študij in delo v medijih.", "J": "France Inter je prvi radio, kjer je zaposlena.",
            }, [
                ("Vous remplacez Laurent Delahousse … Un job de rêve?", "D", "»C’est quand même le journal de 20 Heures … beaucoup de raisons d’être content.«"),
                ("La première fois, n’aviez-vous pas trop peur?", "F", "»j’ai été quand même un peu stressée pour mon premier journal télévisé sur France 2«."),
                ("Au lycée, aviez-vous déjà une idée claire concernant vos études?", "A", "»Plus jeune, j’hésitais beaucoup entre le journalisme et l’enseignement.«"),
                ("Donc après, vous vous êtes orientée vers le journalisme...", "I", "»Oui, après avoir passé quelques années à enseigner, j’ai commencé de nouvelles études.«"),
                ("Vous vous considérez comme chanceuse ou ambitieuse?", "H", "»Surtout bosseuse.«"),
                ("Ça ne correspond pas à l’image d’intellectuelle que vous pourriez avoir!", "G", "»je ne suis pas tout le temps derrière mon ordinateur … je cours!«"),
                ("… Êtes-vous le symbole d’une intégration réussie?", "B", "»Mes parents sont nés français. Je ne représente rien d’autre que moi.«"),
                ("Vous avez dit que «la seule divinité qu’on respectait chez vous … était l’école républicaine»...", "E", "»Si on a la foi en l’école … C’est une forme de religion.« Odveč sta C in J."),
            ], navodilo="Reliez les questions (marquées par des chiffres) aux réponses (marquées par des lettres). Attention: il y a plus de réponses que de questions."),
        ],
        "B": [
            MOT("Le papa du Petit Prince: inoubliable aventurier du ciel", [
                ("exposer", "expositions", "»Deux expositions«: samostalnik v množini."),
                ("écriture", "écrire", "Za »avant d’« stoji nedoločnik: avant d’écrire."),
            ], navodilo="Lisez le texte et complétez les espaces vides par les termes convenables tirés de la même famille de mots que les mots en italique.",
               poglavja=["besedisce_fr"]),
            TLC("Le papa du Petit Prince: inoubliable aventurier du ciel", [
                (["son", "leur", "sa"], "A", "»rêve« je moškega spola, lastnik je en (Saint-Exupéry): son rêve."),
                (["avec", "à", "en"], "C", "Prevozno sredstvo: en avion."),
                (["cet", "ce", "cette"], "C", "»époque« je ženskega spola: à cette époque."),
                (["discrète", "discret", "discrètement"], "B", "Pridevnik ob »Un héros« (m. sp.): un héros discret."),
                (["qui", "que", "où"], "A", "Oziralni zaimek v vlogi osebka: la compagnie qui l’emploie."),
                (["comme", "à", "qu’"], "C", "Primerjava »plus précieux que«."),
                (["ceux", "celles", "ces"], "A", "Kazalni zaimek za »livres« (m. sp. mn.): la plupart de ceux qu’il a écrits."),
                (["batte", "battre", "bat"], "C", "Za »alors qu’« stoji indikativ: il se bat."),
            ], navodilo="Continuez à lire le texte et cochez la bonne réponse.", poglavja=["besedisce_fr", "zaimki_fr"]),
            MOT("L’invention de la machine à écrire", [
                ("être déposé", "a été déposé / avait été déposé", "Trpnik v passé composé; »un brevet« je moškega spola."),
                ("être", "étaient", "Opis: les premières machines étaient des modèles à cadran (imparfait)."),
                ("inventer", "a inventé", "Enkratno dejanje: passé composé."),
                ("être mis", "a été mise / avait été mise", "Trpnik, ujemanje z »la première machine« (ž. sp.)."),
                ("créer", "a créé", "Enkratno dejanje: passé composé (créé z dvema e)."),
                ("permettre", "permettait", "Opis lastnosti modela: imparfait."),
                ("voir", "voyait", "Opis v preteklosti: on ne voyait pas."),
                ("arriver", "est arrivée", "Arriver tvori passé composé z être; ujemanje z »la machine«."),
            ], navodilo="Lisez le texte, puis inscrivez les formes convenables des verbes entre parenthèses au passé à la place indiquée.",
               poglavja=["passe_compose_fr", "imparfait_fr"]),
            TL("Le mont Blanc fond comme neige au soleil", [
                ("en", "Gérondif: en libérant."),
                ("dans", "»dans les Alpes«."),
                ("entre", "»la frontière entre la France et l’Italie«."),
                ("que", "Oziralni zaimek v vlogi predmeta: une montagne que les alpinistes apprécient."),
                ("son / ce / le", "»conquérir son sommet«."),
                ("en / depuis / chaque", "»en août«."),
                ("à", "»à cause de la chaleur«."),
                ("qui", "Oziralni zaimek v vlogi osebka: la zone qui est située."),
                ("par", "Trpnik: surveillé par des scientifiques."),
                ("le", "Presežnik: le plus beau glacier."),
            ], navodilo="Lisez le texte et complétez-le (un mot par espace).", poglavja=["besedisce_fr", "zaimki_fr"]),
        ],
    },
    2: {
        "A": [COUPLE],
        "B": [
            REP("Le château de Villesavin", [
                ("Quel type de bâtiment cet enregistrement présente-t-il?", "Un château.", "Grad Villesavin v Tour-en-Sologne."),
                ("À quel siècle a-t-il été construit?", "Au XVIe siècle.", "»Édifié au XVIe siècle par Jean Le Breton«."),
                ("Il est ouvert au public depuis", ["1954.", "1964.", "1984."], "A", "»Il est ouvert à la visite depuis 1954.«"),
                ("Le fils de la famille s’occupe", ["des visites guidées.", "d’agriculture.", "de l’accueil."], "B", "Achille »s’est tourné vers l’agriculture«; na recepciji je mati."),
                ("Véronique recommande la visite du Musée", ["de la Sologne.", "des Traditions.", "du Mariage."], "C", "»le Musée du Mariage, unique en France«."),
                ("La chasse au fantôme est destinée aux", ["enfants.", "adolescents.", "adultes."], "A", "»Pour les plus petits: une chasse au fantôme«."),
                ("La pièce la plus caractéristique de l’époque de la construction de ce bâtiment est", ["une des chambres.", "la cuisine.", "le salon."], "B",
                 "»surtout la cuisine du château permettent de se replonger dans l’ambiance du XVIe siècle«."),
                ("Pour visiter cet endroit, les adultes", ["ne doivent rien payer.", "doivent payer 5 €.", "doivent payer 7 €."], "C", "»Comptez à partir de 7 euros«."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions suivantes ou cochez la bonne réponse."),
        ],
    },
    3: [
        PIS("Courriel", "Une nouvelle famille étrangère vient de s’installer à côté de chez vous.\n\nVous écrirez un courriel à votre correspondant/e "
            "français/e où vous parlerez de votre première rencontre avec cette famille, vous la décrirez, vous donnerez la raison de son installation "
            "en Slovénie et décrirez son logement.", [], "120–150", [
            "## Zgradba e-sporočila",
            ("Nagovor in uvod: »Salut Paul, j’ai une nouvelle à t’annoncer …«.", "Tikanje."),
            ("Prvo srečanje (kdaj, kje, kaj se je zgodilo).", "Passé composé in imparfait: »Samedi, j’étais dans le jardin quand …«"),
            ("Opis družine (člani, starost, videz, značaj).", "»Ils sont quatre: …«"),
            ("Razlog za selitev v Slovenijo (služba, študij, narava).", "»Ils se sont installés en Slovénie parce que …«"),
            ("Opis njihovega doma.", "Prostori, pohištvo, vrt; pridevniki."),
            ("Pozdrav.", "120–150 besed."),
        ], 15),
        COMP("Dans une composition, vous traiterez un des deux sujets proposés.", [
            "Quelle est l’expérience la plus incroyable que vous ayez vécue et que vous n’oublierez jamais?",
            "Les jeunes n’arrivent plus à communiquer sans portables. Commentez cette affirmation.",
        ], "220–250", [
            "## Načrt za drugo temo (mladi in telefoni)",
            ("Uvod: telefoni so povsod; ali mladi brez njih ne znajo več komunicirati?", "Postavi vprašanje."),
            ("Za: sporočila namesto pogovora, družbena omrežja, strah pred tišino.", "Primeri iz vsakdana."),
            ("Proti: mladi se družijo tudi v živo (šport, zabave, šola); telefon je le orodje.", "»Néanmoins, …«"),
            ("Sklep: ravnotežje, lastna izkušnja.", "220–250 besed."),
            "Pri prvi temi pripoveduj v passé composé in imparfait: kje, kdaj, s kom, kaj se je zgodilo in zakaj tega ne boš pozabil(a).",
        ], 20),
    ],
}

VR = {
    1: {
        "A": [
            VF("«On attend de moi que je parle des banlieues»", [
                ("L’écrivaine Faïza Guène est très souvent associée à l’image négative des banlieues.", "V",
                 "Vedno znova jo sprašujejo o nasilju v predmestjih: »on attend de moi que je parle des banlieues«."),
                ("La romancière se sent libérée des clichés liés aux banlieues.", "F", "Še vedno se bori s stereotipi; »Il est pratiquement impossible de dépasser la perception …«"),
                ("Elle n’a pas besoin d’exercer un autre métier pour vivre.", "V", "»Faïza Guène vit de son écriture depuis son premier livre.«"),
                ("Elle a découvert le plaisir d’écrire avant d’entrer à l’université.", "V", "Pisala je že v srednji šoli in v obšolskih delavnicah."),
                ("Son livre Kiffe, kiffe demain est proposé dans les classes de français.", "V", "»il est même utilisé aujourd’hui comme matériel de lecture dans les lycées«."),
                ("L’héroïne du livre vit avec ses deux parents.", "F", "Doria živi z materjo, ki jo je mož zapustil."),
                ("Le livre a été très bien accepté par le public.", "V", "Uspešnica, 400 000 izvodov v Franciji, prevodi v 26 jezikov."),
                ("Faïza se souvient de sa vie en banlieue pleine d’agressivité.", "F", "Njena izkušnja ni bila nasilje, »plutôt celle d’une communauté très soudée«."),
                ("L’image diffusée par les médias était semblable à celle des critiques littéraires.", "V",
                 "Tako novinarji kot kritiki so v njej videli le dekle arabskega porekla iz predmestja."),
                ("Elle a souvent hésité et n’a pas su se défendre contre les attaques des autres.", "F",
                 "Bila je »confiante et impertinente« in se ni pustila ustrahovati."),
            ], navodilo="Indiquez si les affirmations suivantes sont vraies (V) ou fausses (F) en mettant une croix dans la case appropriée."),
            REP("Les yeux jaunes des crocodiles", [
                ("Dans l’extrait choisi, les protagonistes", ["parlent de leurs enfants.", "parlent de l’importance de l’argent.", "évoquent leur relation et la vie passée."], "C",
                 "Pogovarjata se o skupni preteklosti, sanjah o Parizu, odhodu in razhodu."),
                ("Joséphine et Antoine", ["vont s’installer à Paris l’année prochaine.", "avaient, dans le passé, eu envie de s’installer à Paris.", "veulent quitter Paris bientôt."], "B",
                 "»Quand on habitera à Paris …«; »Finalement, on n’a jamais habité Paris.«"),
                ("Dans la cuisine, Joséphine", ["n’avait rien changé.", "voulait changer certaines choses.", "avait déjà fait de petits changements."], "C",
                 "»Je me suis fait un coin-travail, j’ai changé le toasteur … de place.«"),
                ("Joséphine doit rembourser le prêt bancaire", ["qu’Antoine avait obtenu pour un projet sans qu’elle le sache.", "qu’ils avaient obtenu avec Antoine pour un projet commun.",
                 "qu’elle avait obtenu elle-même pour son projet."], "A", "»pourquoi as-tu pris cet emprunt sans me prévenir?«"),
                ("Antoine regrette", ["que Joséphine se soit remariée.", "que ses filles ne veuillent pas le voir.", "d’avoir laissé Joséphine seule."], "C",
                 "»Je n’aurais jamais dû te quitter, Jo.«"),
                ("Quand les filles rentreront de l’école,", ["Antoine sortira avec elles.", "ils sortiront tous ensemble avec Joséphine.", "Antoine et Joséphine sortiront ensemble."], "A",
                 "»si tu veux les emmener au restaurant«: Antoine bo šel s hčerama."),
                ("La visite d’Antoine évoque en Joséphine un sentiment de", ["joie.", "nostalgie.", "panique."], "B",
                 "Spominja se skupnih sanj in želi si zapomniti trenutek, ko je postal le še »un camarade«."),
                ("La rupture de Joséphine et d’Antoine avait été", ["brutale.", "tranquille.", "compliquée."], "B", "»La séparation avait eu lieu sans pleurs ni cris. En douceur.«"),
                ("Dans la phrase «Elles seront là dans une heure, tu as le temps...» (ligne 36), elles renvoie à:", "Les filles", "Hčerki se bosta vrnili iz študijske ure."),
                ("Dans la phrase «… j’ai toujours voulu en faire partie …» (lignes 46 et 47), en renvoie à:", "des gens parfaitement heureux",
                 "»en« nadomesti »de + …«: faire partie des gens parfaitement heureux."),
            ], navodilo="2.1 Cochez la bonne réponse. 2.2 Répondez aux questions conformément aux consignes."),
        ],
        "B": [
            MOT("L’acteur Christopher Plummer est mort à l’âge de 91 ans", [
                ("mourir", "est mort", "Mourir tvori passé composé z être."),
                ("être", "était / a été", "Opis osebe po smrti: Chris était un homme extraordinaire."),
                ("être lancé", "a été lancée / avait été lancée", "Trpnik, ujemanje z »une longue carrière« (ž. sp.)."),
                ("devoir", "a dû / avait dû", "Enkratno dejstvo: il a dû attendre."),
                ("être sélectionné", "a été sélectionné", "Trpnik v passé composé."),
                ("remplacer", "avait remplacé / a remplacé", "Zamenjava se je zgodila pred nominacijo: plus-que-parfait (ali passé composé)."),
                ("rester", "est resté", "Rester tvori passé composé z être; »le nom« je moškega spola."),
                ("tenir", "a tenu / avait tenu", "Deležnik glagola tenir je »tenu«."),
                ("vivre", "a vécu", "Deležnik glagola vivre je »vécu«."),
                ("être marié", "avait été marié / a été marié", "»pendant 53 ans«: zaključeno obdobje."),
            ], navodilo="Lisez attentivement le texte, puis inscrivez les formes convenables des verbes entre parenthèses au passé à la place indiquée.",
               poglavja=["passe_compose_fr", "imparfait_fr"]),
            FAU("L’incroyable histoire du tableau Salvator Mundi", [
                (1, "Des millions des dollars", "de", "Za izrazi količine (des millions) stoji »de«: des millions de dollars."),
                (4, "le plus chère", "cher", "Pridevnik se ujema s »le tableau« (m. sp.)."),
                (5, "celui que le regarde", "qui", "Oziralni zaimek je osebek: celui qui le regarde."),
                (8, "tout les records", "tous", "Ob »les records« (m. sp. mn.): tous les records."),
                (13, "peinte", "peint", "Nanaša se na »il« (le tableau): il aurait été peint."),
                (14, "son création", "sa", "»création« je ženskega spola (začne se s soglasnikom): sa création."),
                (16, "quand sa valeur", "que", "Poudarjalna zgradba »C’est en 2007 que …«."),
            ], navodilo="Dans le texte ci-dessous – aux lignes numéro 1, 4, 5, 8, 13, 14 et 16 – il y a sept erreurs. Ces fautes ne sont ni des fautes d’orthographe ni des fautes de ponctuation. Repérez-les et corrigez-les directement dans le texte."),
            TL("«Grâce aux nouvelles technologies, les archéologues sont plus efficaces.»", [
                ("étudier / observer / examiner / analyser", "Za »pour« nedoločnik: pour étudier les objets."),
                ("Quelles", "Vprašalni pridevnik ob »technologies« (ž. sp. mn.)."),
                ("tel / comme / notamment / surtout", "Uvod v primer: comme le scanner."),
                ("voir / découvrir", "»permettent de voir ce qu’il y a à l’intérieur«."),
                ("quel", "Posredni vzklik ob »son« (m. sp.): entendre quel son faisait une flûte."),
                ("par", "Trpnik: découverte par un archéologue."),
                ("à", "servir à + nedoločnik."),
                ("objectif / but / mission", "»Notre objectif, c’est de «faire parler» les objets.«"),
                ("ne", "Omejevalno zanikanje »ne … que«: ne servent que."),
                ("usage / emploi", "Samostalnik za »leur«: leur usage deviendra courant."),
            ], navodilo="Lisez attentivement le texte et complétez-le (un mot par espace).", poglavja=["besedisce_fr", "zaimki_fr"]),
        ],
    },
    2: {
        "A": [COUPLE],
        "B": [
            REP("Le château de Villesavin", [
                ("Quel type de bâtiment cet enregistrement présente-t-il?", "Un château.", "Grad Villesavin."),
                ("À quel siècle a-t-il été construit?", "Au XVIe siècle.", "»Édifié au XVIe siècle«."),
                ("Depuis quelle année est-il ouvert au public?", "Depuis 1954.", "»ouvert à la visite depuis 1954«."),
                ("De quoi s’occupe le fils de la famille?", "De l’agriculture.", "Achille se ukvarja s kmetijstvom in redi ovce."),
                ("Quel musée Véronique recommande-t-elle de visiter à proximité?", "Le Musée du Mariage.", "»le Musée du Mariage, unique en France«."),
                ("À qui est destinée la chasse au fantôme?", "Aux enfants. / Aux plus petits.", "»Pour les plus petits«."),
                ("Quelle est la pièce la plus caractéristique de l’époque de construction de ce bâtiment?", "La cuisine.", "»surtout la cuisine du château«."),
                ("À partir de quel montant peut-on visiter cet endroit?", "À partir de 7 €.", "»Comptez à partir de 7 euros«."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions suivantes."),
        ],
    },
    3: [
        PIS("Courriel", "Ker veste, da bi vaša francoska prijateljica rada postala vegetarijanka in se tako že dalj časa prehranjujete tudi sami, "
            "ji napišite e-pošto, v kateri ji razložite, zakaj ste se odločili za tako prehranjevanje. Naštejte ji živila, ki se največkrat znajdejo "
            "na vašem jedilniku, in tista, ki se jih izogibate, poleg tega ji povejte tudi, kakšne spremembe je ta način prehranjevanja prinesel v "
            "vaše življenje.", [], "150–180", [
            "## Zgradba e-sporočila",
            ("Nagovor: »Chère Inès,« in navezava na njeno željo.", "Tikanje."),
            ("Zakaj si postal(a) vegetarijanec (živali, okolje, zdravje).", "»J’ai décidé de ne plus manger de viande parce que …«"),
            ("Kaj ješ najpogosteje (stročnice, zelenjava, jajca, sir, tofu).", "Delni člen: du tofu, des lentilles, de la salade."),
            ("Čemu se izogibaš (meso, riba, želatina).", "Zanikanje: je ne mange plus de viande (de po zanikanju)."),
            ("Spremembe v življenju (več energije, kuhanje, odzivi okolice).", "Passé composé: »Depuis, j’ai découvert …«"),
            ("Spodbuda in pozdrav.", "150–180 besed."),
        ], 15),
        COMP("Dans une composition, vous traiterez un des deux sujets proposés.", [
            "Dans le roman, on peut lire «C’est du chagrin et puis c’est tout. Un grand chagrin qui ne se dissout pas dans l’eau, ni dans l’air et qui "
            "résiste à tout.» Bien que ce sentiment de chagrin soit très présent dans cette œuvre, certains passages laissent entrevoir des lueurs de joie "
            "et d’espoir. Dans une composition, vous décrirez ces moments de joie et d’espoir en vous appuyant sur des exemples concrets du roman.",
            "Le roman se termine ainsi: «Il a approché sa bouche de la mienne … le sens de la rotation de la langue n’est pas la plus importante.» "
            "Dans une composition, présentez les questions importantes que se pose la narratrice au fil du roman.",
        ], "250–300", [
            "## Načrt za prvo temo (trenutki veselja in upanja)",
            ("Uvod: žalost v romanu (mamina depresija po smrti dojenčka, No na ulici).", "Navedi citat iz naloge."),
            ("1. trenutek: No se preseli k Lou; družina zaživi, mama se spet nasmehne.", "Konkreten prizor."),
            ("2. trenutek: prijateljstvo z Lucasom, skupni načrti, No dobi delo v hotelu.", "Kaj prinaša upanje."),
            ("3. trenutek: konec romana, Lucasov poljub, Lou odrašča.", "Upanje kljub odhodu No."),
            ("Sklep: ravnotežje med žalostjo in upanjem.", "250–300 besed."),
            "Pri drugi temi zberi vprašanja, ki si jih Lou postavlja (zakaj ljudje živijo na ulici, ali lahko spremeni svet, kaj je ljubezen, kako pomagati mami), in vsako podpri s prizorom.",
        ], 20, delo="Delphine de Vigan: «No et moi»"),
    ],
}
