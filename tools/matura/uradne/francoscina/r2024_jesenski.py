# Francoščina, jesenski rok 2024 (M242-261-1-1/2/3, samo osnovna raven; višje ravni ta rok ni bilo). Naloge RIC,
# rešitve po navodilih za ocenjevanje M242-261-1-4; razlage so naše. Posnetka za ta rok RIC ne objavlja.
LETO, ROK = 2024, "jesenski"
DATUM = "sobota, 24. avgust 2024"
RIC = {
    "OR": {1: "https://www.ric.si/mma/M242-261-1-1.pdf/2025040611043867/?m=1743930278", 2: "https://www.ric.si/mma/M242-261-1-2.pdf/2025040611085473/?m=1743930534", 3: "https://www.ric.si/mma/M242-261-1-3.pdf/2025040611043887/?m=1743930278"},
    "ocenjevanje": "https://www.ric.si/mma/M242-261-1-4.pdf/2025040611043852/?m=1743930278",
    "posnetek": None,
}
TOCKE = {("OR", 1): 42, ("OR", 2): 17, ("OR", 3): 38}

VIRI = {
    "Anne-Laure Michel, l’une des rares femmes pilote de chasse": ("D’après: femmeactuelle.fr, 2023",
        "Portret Anne-Laure Michel, ene redkih francoskih pilotk lovskih letal in poveljnice eskadrilje."),
    "Entretien avec Dedo": ("D’après: freshmagparis.com, 2022",
        "Intervju s komikom in glasbenikom Dedom ob predstavi »Biafine«; vprašanja je treba povezati z odgovori (en odgovor je odveč)."),
    "Avec cahiers et crayons, ces enfants sautent de pays en pays": ("D’après: 1jour1actu.com",
        "Članek o otrocih, ki se zaradi dela staršev selijo iz države v državo. Najprej izbirne vrzeli, nato besedotvorje."),
    "La Journée internationale des langues maternelles": ("D’après: lespetitscitoyens.com, 2023",
        "Članek o materinščinah ob mednarodnem dnevu materinščine. Glagoli v oklepajih (brez preteklih časov)."),
    "C’est quoi, l’e-sport?": ("D’après: 1jour1actu.com", "Kratek članek o e-športu in vprašanju, ali je to šport. Besedilo z vrzelmi (ena beseda)."),
    "Cinécyclo": ("RFI, Français facile, 2023", "Radijski intervju z Vincentom Hanrionom, ki s kolesom, ki proizvaja elektriko, prireja kino na prostem v Senegalu."),
    "Salman Khan": ("franceinfo, «L’histoire du jour»", "Radijski prispevek o Salmanu Khanu in brezplačni spletni šoli Khan Academy."),
}

OR = {
    1: {
        "A": [
            REP("Anne-Laure Michel, l’une des rares femmes pilote de chasse", [
                ("Que fait Anne-Laure Michel dans la vie?", "Elle est pilote de chasse.", "»Elle fait partie des rares femmes pilotes de chasse.«"),
                ("Quelle était la particularité de ce poste de travail autrefois?", "Il était réservé aux hommes.",
                 "Mesto poveljnika je bilo »occupé exclusivement par des hommes«."),
                ("Qui l’a inspirée dans son choix de métier?", "Son père.", "Oče je bil pilot lovskih letal, ona pa je odraščala ob letalskih bazah."),
                ("Depuis quand son métier est-il exercé par des femmes?", "Depuis 1999.", "Poklic se je ženskam odprl »en 1999, grâce à … Caroline Aigle«."),
                ("Combien de temps la formation qu’Anne-Laure a suivie a-t-elle duré?", "8 ans.", "»il lui a fallu huit années d’études«."),
                ("Combien de femmes exercent ce travail en France?", "15.", "»seules quinze femmes exercent ce métier en France«."),
                ("Quelle qualité faut-il avoir pour exercer ce métier?", "Il faut être motivé(e) / persévérant(e).",
                 "»Il faut vraiment être motivée et persévérante«; zadošča ena lastnost."),
                ("Qui l’aide à concilier sa vie de famille et sa carrière?", "Son entourage.", "»Grâce à l’aide de son entourage …«"),
                ("Qu’est-ce qui lui donne de la motivation chaque jour?", "Le fait de s’entraîner pour être prête à partir en opérations.",
                 "»Ce qui me motive au quotidien, c’est de m’entraîner …«"),
                ("Comment caractérise-t-elle son métier?", "Son métier est risqué. / Il laisse peu de place à l’erreur.",
                 "»un métier qui laisse peu de place à l’erreur, parfois risqué«."),
            ], navodilo="Répondez aux questions."),
            REL("Entretien avec Dedo", {
                "A": "Videokaseta iz ZDA: mogoče je govoriti neposredno občinstvu.", "B": "Gledališka izobrazba, odprti odri, predstave.",
                "C": "Skupina v gimnaziji, kitara in petje.", "D": "Filmska režija, a do nje čuti preveč spoštovanja.",
                "E": "Tretja samostojna predstava; ideja iz plakata.", "F": "Ljubitelj žanrskega filma; podkast s prijateljem Urbainom.",
                "G": "Snemanje 2. sezone serije Space Game.", "H": "Turneja po festivalih do dvorane Zénith v Nantesu.",
                "I": "Izobrazba vedno koristi: glas, prostor.",
            }, [
                ("Décris-nous ton parcours professionnel!", "B", "Pot: »J’ai suivi une formation théâtrale … des scènes ouvertes«."),
                ("Comment as-tu découvert le stand up?", "A", "Odkritje stand upa ob videokaseti, ki mu jo je prinesel prijatelj."),
                ("Parle-nous de ton dernier spectacle Biafine.", "E", "»C’est mon troisième spectacle en solo sur scène.«"),
                ("Tu es également musicien. Quels sont tes débuts musicaux?", "C", "»j’ai été dans un groupe au lycée. Je jouais de la guitare.«"),
                ("Comment est né ce podcast?", "F", "»mon copain Urbain m’a proposé de faire un podcast«."),
                ("Est-ce qu’il y a un autre domaine qui te tenterait?", "D", "»La réalisation cinématographique est quelque chose à quoi je peux penser.«"),
                ("Quels sont tes prochains projets?", "G", "»Dans le court terme, il y a le tournage de la saison 2 de Space Game.«"),
                ("Quels conseils pourrais-tu donner à quelqu’un souhaitant se lancer dans la comédie?", "I", "»une formation est toujours bénéfique«. Odveč je H."),
            ], navodilo="Reliez les questions (marquées par des chiffres) aux réponses (marquées par des lettres). Attention: il y a plus de réponses que de questions."),
        ],
        "B": [
            TLC("Avec cahiers et crayons, ces enfants sautent de pays en pays", [
                (["ses", "leur", "leurs"], "C", "Starši teh otrok (množina lastnikov in množina staršev): leurs parents."),
                (["plusieurs", "certains", "chaque"], "A", "»capables de parler plusieurs langues«."),
                (["au", "en", "à"], "C", "Pred imenom mesta: né à Paris."),
                (["tous", "tout", "toute"], "B", "»tout le monde« je stalna zveza (vsi)."),
                (["évidemment", "évidente", "évident"], "C", "»passer … a été moins évident«: pridevnik v moški obliki ob nedoločniku kot osebku."),
                (["où", "que", "qui"], "C", "Oziralni zaimek v vlogi osebka: une Française … qui vit à Singapour."),
            ], navodilo="Lisez le texte et cochez la bonne réponse.", poglavja=["besedisce_fr", "zaimki_fr"]),
            MOT("Avec cahiers et crayons, ces enfants sautent de pays en pays", [
                ("ouvrir", "ouverture", "»une plus grande ouverture d’esprit«: samostalnik ženskega spola."),
                ("Allemagne", "allemand", "Pridevnik ob »l’accent« (m. sp.), z malo začetnico: l’accent allemand."),
            ], navodilo="Continuez à lire le texte et complétez les espaces vides par les termes convenables tirés de la même famille de mots que les mots en italique.",
               poglavja=["besedisce_fr"]),
            MOT("La Journée internationale des langues maternelles", [
                ("apprendre", "apprend", "Osebek »on«: on apprend."),
                ("avoir", "a", "Glavni stavek ob »si« s présent: l’enfant a deux langues."),
                ("vivre", "vivent", "Osebek »qui« se nanaša na »enfants« (množina): ils vivent."),
                ("venir", "viennent", "Leurs parents viennent: nepravilni glagol venir."),
                ("pouvoir", "peut", "Osebek »la langue maternelle« (ednina)."),
                ("être", "est", "»le français qui est la langue officielle«."),
                ("aller", "vont", "Ces élèves vont en classe."),
                ("travailler", "travailler", "Za »pour« stoji nedoločnik."),
            ], navodilo="Lisez le texte, puis inscrivez les formes convenables des verbes entre parenthèses à la place indiquée. Attention: n’utilisez pas les temps du passé.",
               poglavja=["sedanjik_fr"]),
            TL("C’est quoi, l’e-sport?", [
                ("qui", "Oziralni zaimek v vlogi osebka: un rendez-vous qui réunit les fans."),
                ("en", "»en français«: v francoščini."),
                ("les", "»pour les meilleurs«: za najboljše."),
                ("par", "»plusieurs fois par semaine«."),
                ("sur", "»en direct sur Internet«."),
                ("d’", "»beaucoup de« → d’ pred samoglasnikom: beaucoup d’argent."),
                ("qu’", "Veznik »parce que« → parce qu’ pred »il«."),
                ("les", "»communs à tous les sports«."),
            ], navodilo="Lisez le texte et complétez-le (un mot par espace).", poglavja=["besedisce_fr", "cleni_fr"]),
        ],
    },
    2: {
        "A": [
            VF("Cinécyclo", [
                ("Cinécyclo est un festival international de cinéma.", "F", "Cinécyclo je združenje, ki prireja potujoče projekcije na prostem, ne festival."),
                ("Les projections du Cinécyclo sont proposées dans des salles de cinéma.", "F", "»des projections de films en plein air«."),
                ("Vincent Hanrion a fait le tour du Sénégal à pied.", "F", "Po Senegalu je potoval s kolesom."),
                ("Pendant les projections de ses films, les spectateurs sont très actifs.", "V", "Gledalci se izmenjujejo pri poganjanju pedal, da napajajo projektor."),
                ("Il s’agit d’un projet environnemental.", "V", "Filmi predstavljajo lokalne pobude za varstvo okolja; sistem je brez baterij."),
                ("Vincent a créé son projet pour aider sa famille.", "F", "Sprva iz »envie très égoïste de voyager et faire du sport«, nato iz solidarnosti; o družini ni govora."),
                ("Son vélo a été fabriqué en Belgique.", "F", "»un vélo utilitaire fabriqué en France«."),
                ("Le matériel de projection pèse 35 kilos.", "V", "»au total, faisait 35 kilos«."),
                ("Si on arrête de pédaler, la projection continue grâce à un système de batteries.", "F", "Film se ustavi; »c’est un système sans batterie«."),
            ], navodilo="Écoutez attentivement l’enregistrement et indiquez si les affirmations suivantes sont vraies (V) ou fausses (F)."),
        ],
        "B": [
            REP("Salman Khan", [
                ("Combien y a-t-il de vidéos de Salman Khan disponibles gratuitement?", "4.200.", "»Aujourd’hui 4.200 vidéos sont disponibles, gratuitement.«"),
                ("Citez deux sujets qu’il aborde dans ses vidéos.", "Dva od: les mathématiques, l’économie, la finance, la biologie, l’histoire, l’histoire de l’art.",
                 "Za točko sta potrebna dva predmeta."),
                ("Dans l’extrait de son cours qu’on entend dans l’émission, Salman Khan parle de", ["la France.", "l’Angleterre.", "la Grèce."], "C", "»Extrait d’un cours sur la Grèce«."),
                ("Salman Khan a passé son enfance avec", ["sa mère.", "ses grands-parents.", "son père et sa mère."], "A", "Vzgojila ga je »une mère célibataire«."),
                ("À qui a-t-il donné des cours de soutien à distance en 2004?", ["À sa meilleure amie.", "À sa petite cousine.", "À sa petite sœur."], "B",
                 "Sestrični Nadii v New Orleansu."),
                ("Qu’a-t-il fait en 2007?", ["Il a changé de voiture.", "Il a déménagé.", "Il a démissionné."], "C", "»Salman Khan démissionne de son poste d’analyste financier«."),
                ("Qui est accro aux vidéos de Salman Khan?", ["Bill Gates.", "Le fils de Bill Gates.", "Un employé de Bill Gates."], "B", "Bill Gates »raconte que son fils est accro«."),
                ("Combien de salariés à temps plein la Khan Academy emploie-t-elle aujourd’hui?", ["27.", "37.", "47."], "B", "»37 salariés à temps plein«."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions ou cochez la bonne réponse."),
        ],
    },
    3: [
        PIS("Courriel", "Récemment, vous avez pris un repas dans un restaurant étoilé du Guide Michelin. Vous écrirez un courriel à votre ami(e) "
            "français(e) dans lequel vous préciserez à quelle occasion vous y avez mangé. Ensuite, vous décrirez le restaurant et le plat que vous "
            "avez particulièrement apprécié. Enfin, vous direz comment vous avez trouvé cette expérience.", [], "120–150", [
            "## Zgradba e-sporočila",
            ("À, Objet (»Un dîner inoubliable«), nagovor »Chère Camille,«.", "Tikanje."),
            ("Priložnost: rojstni dan, matura, obletnica staršev.", "Passé composé: »Pour fêter …, mes parents m’ont invité(e) …«"),
            ("Opis restavracije (kraj, notranjost, osebje).", "Imparfait za opis: »La salle était élégante, il y avait …«"),
            ("Jed, ki ti je bila najbolj všeč.", "»J’ai particulièrement apprécié …, c’était délicieux / original.«"),
            ("Vtis o izkušnji (cena, vzdušje, bi šel spet?).", "»J’ai trouvé cette expérience …«; 120–150 besed."),
        ], 18),
        COMP("Dans une composition, vous traiterez un des deux sujets proposés.", [
            "La personne qui m’inspire le plus.", "Grandir dans un monde numérique, c’est simple! Commentez cette affirmation.",
        ], "220–250", [
            "## Načrt za drugo temo (odraščanje v digitalnem svetu)",
            ("Uvod: mladi odraščajo s pametnimi telefoni; je to res preprosto?", "Postavi vprašanje."),
            ("Kar je preprosto: dostop do informacij, stiki, učenje, zabava.", "»Il est vrai que …«"),
            ("Kar ni preprosto: zasvojenost, nadlegovanje, pritisk popolnih slik, lažne novice.", "»Toutefois, …«"),
            ("Sklep: digitalni svet zahteva odgovornost; lastno mnenje.", "»En conclusion, …«; 220–250 besed."),
            "Pri prvi temi opiši osebo (kdo je, kaj je naredila), razloži, zakaj te navdihuje, in kaj si se od nje naučil(a).",
        ], 20),
    ],
}
