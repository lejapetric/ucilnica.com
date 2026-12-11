# Francoščina, jesenski rok 2020 (M202-261-1-1/2/3, samo osnovna raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M202-261-1-4; razlage so naše.
LETO, ROK = 2020, "jesenski"
DATUM = "sreda, 26. avgust 2020"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m202-261-1-1-pdf/2021042913072185/?m=1619694441", 2: "https://www.ric.si/mma/m202-261-1-2-pdf/2021042913072044/?m=1619694440", 3: "https://www.ric.si/mma/m202-261-1-3-pdf/2021042913072136/?m=1619694441"},
    "ocenjevanje": "https://www.ric.si/mma/m202-261-1-4-pdf/2021042913072132/?m=1619694441",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2021042913143355",
}
TOCKE = {("OR", 1): 46, ("OR", 2): 19, ("OR", 3): 35}

VIRI = {
    "En route pour l’Europe Raid!": ("D’après: ladepeche.fr, 2018", "Trije prijatelji s Peugeotom 205 sodelujejo na dobrodelnem reliju Europe Raid in vozijo šolske potrebščine v vzhodno Evropo."),
    "Capucine (The Voice)": ("D’après: melty.fr", "Intervju z mlado pevko iz šova The Voice; dva odgovora sta odveč."),
    "Sami nage avec les plus petits dauphins du monde!": ("D’après: 1jour1actu.com, 2019", "Intervju z dečkom, ki je na Novi Zelandiji plaval s Hectorjevimi delfini. Izbirne vrzeli in besedotvorje."),
    "Je suis hypersensible": ("D’après: Okapi N°1059", "Pismo dekleta, ki se zjoče pred razredom, in odgovor revije. Glagoli v ustrezni obliki."),
    "Le carnaval permet de s’inventer une autre vie": ("D’après: 1jour1actu.com, 2019", "Intervju z zgodovinarjem o izvoru karnevala. Besedilo z vrzelmi (ena beseda)."),
    "Le Fouquet’s, une brasserie à Paris": ("France 2, JT, 19/3/2019", "Televizijski prispevek o zgodovini slavne pariške brasserie na Elizejskih poljanah."),
    "Karl Lagerfeld": ("France 24, 19/2/2019", "Portret modnega oblikovalca Karla Lagerfelda ob njegovi smrti."),
}

OR = {
    1: {
        "A": [
            REP("En route pour l’Europe Raid!", [
                ("L’Europe Raid est", ["un organisme d’aide humanitaire.", "un tour d’Europe culturel et solidaire.", "une entreprise."], "B",
                 "»Une aventure solidaire, culturelle et sportive«: krog po Evropi."),
                ("En quelle année a été créé l’Europe Raid?", "En 2014.", "»la 1ère édition, lancée en 2014«."),
                ("Pour quelle raison la 1ère édition de l’Europe Raid a-t-elle eu lieu dans les pays de l’Est?", "Pour redistribuer 200 kg d’affaires scolaires.", "»dans le but de redistribuer 200 kg d’affaires scolaires«."),
                ("Combien de véhicules ont participé à l’édition 2018?", "250.", "»l’édition 2018 rassemblait 250 voitures«."),
                ("Pourquoi ont-ils choisi la Peugeot 205? (Citez 2 raisons.)", "Parce que c’est une voiture économe, fiable et simple à réparer.", "Za točko sta potrebna vsaj dva razloga."),
                ("Camille, Gabin et Mickael ont-ils déjà participé à la 1ère édition d’Europe Raid?", "Oui.", "»En 2014, nous sommes allés dans les pays de l’Est«."),
                ("À qui ont-ils fait découvrir l’idée du «Smile Raid» en premier?", "À la mairie de Sévérac.", "»étaient d’abord venus présenter leur projet en mairie de Sévérac«."),
                ("Comment ont-ils présenté leur aventure aux élèves de leur commune?", "Avec un reportage vidéo.", "»un reportage vidéo qui a été présenté à tous les scolaires«."),
                ("Pourquoi ont-ils nommé leur association le «Smile Raid»?", "Parce qu’un sourire reste universel et compris de tous.", "Dobesedno iz besedila."),
                ("Dans la phrase «…Marc Bories qui leur a cédé tout son stock non utilisé…», le pronom «leur» renvoie à:", "À Camille, Gabin et Mickael. / À l’association Smile Raid.",
                 "»leur« je posredni predmet v množini: trem prijateljem."),
            ], navodilo="Cochez la bonne réponse ou répondez aux questions."),
            REL("Capucine (The Voice)", {
                "A": "Pomagal ji je, da se odpre občinstvu.", "B": "Izvajalec, ki ga najbolje pozna od štirih trenerjev.",
                "C": "Vedno je živela v Varšavi; pela je na šolskih prireditvah.", "D": "Zdaj ali nikoli: povedati Pascalu Obispu.",
                "E": "Ponudili so ji avdicijo in takoj je rekla da.", "F": "Veselje je odtehtalo stres.",
                "G": "Rada bi delala v glasbi, a ne nujno na odru.", "H": "Ne razmišlja in reče da!",
                "I": "Enako želi vsem mladim talentom.", "J": "Pesem dobro pozna; sanja o Avstraliji.",
                "K": "Bolj jo privlači elektronska glasba.", "L": "Pogosto je odrezana od sveta.",
            }, [
                ("Bonjour, Capucine! On te découvre dans The Voice, pourquoi cette émission?", "E", "»on m’a proposé de passer le casting. J’ai tout de suite dit oui.«"),
                ("La préparation pour ton audition était-elle difficile?", "F", "»J’étais tellement contente de participer que ça compensait le stress.«"),
                ("Tu as chanté «L’Amérique» de Joe Dassin, pourquoi ce choix?", "J", "»Parce que je la connais bien.«"),
                ("Pourquoi as-tu choisi de joindre le team de Mika?", "B", "»C’est l’artiste que je connais le mieux des quatre coachs.«"),
                ("Qu’as-tu appris auprès de Mika en préparant tes auditions?", "A", "»Il m’a aidé à m’ouvrir face au public«."),
                ("Si un jour il te propose de faire un duo avec lui?", "H", "»Je ne réfléchis pas et je dis oui!«"),
                ("Quel était ton parcours artistique avant d’entamer cette expérience de The Voice?", "C", "Koncerti na francoskem liceju v Varšavi."),
                ("Te sens-tu proche de l’univers classique de la chanson française?", "K", "»j’ai plus l’envie de me développer dans un registre électro«."),
                ("Tu voudrais faire de la chanson ton métier?", "G", "»mais pas forcément sur scène«."),
                ("Pour conclure, tu as un petit mot pour les autres jeunes chanteurs?", "I", "»Je souhaiterais la même chose à tous ces jeunes talents«. Odveč sta D in L."),
            ], navodilo="Reliez les questions (marquées par des chiffres) aux réponses (marquées par des lettres). Attention: il y a plus de réponses que de questions."),
        ],
        "B": [
            TLC("Sami nage avec les plus petits dauphins du monde!", [
                (["qu’", "dont", "où"], "C", "Kraj: là où ils vivent."),
                (["sa", "son", "leurs"], "B", "»aventure« se začne s samoglasnikom: son aventure."),
                (["leur", "la", "les"], "C", "Predmetni zaimek za »ces dauphins« (mn.): les voir."),
                (["à", "ø", "aux"], "A", "»ressembler à des orques« (des ostane, à + des)."),
                (["qu’", "qui", "où"], "B", "Oziralni zaimek v vlogi osebka: la baie, qui est devenue …"),
                (["dans", "en", "pendant"], "C", "Trajanje: pendant une heure et demie."),
            ], navodilo="1.1 Lisez le texte et cochez la bonne réponse.", poglavja=["zaimki_fr"]),
            MOT("Sami nage avec les plus petits dauphins du monde!", [
                ("malade", "maladies", "»donner des maladies«."),
                ("pollution", "polluer", "»arrêter de« + nedoločnik."),
            ], navodilo="1.2 Complétez les espaces vides par le terme convenable tiré de la même famille de mots que les mots en italique.", poglavja=["besedisce_fr"]),
            MOT("Je suis hypersensible", [
                ("pouvoir", "peut", "»Si cela peut te rassurer«."),
                ("vivre", "vis", "Sedanjik, 2. oseba ednine."),
                ("reconnaître", "reconnais", "Sedanjik, 1. oseba ednine."),
                ("sentir", "sens / sentiras", "Po »quand« sedanjik ali prihodnjik."),
                ("mettre", "met / mettra / mettrait", "Ključ sprejme več časov."),
                ("faire", "feras", "Prihodnost: »la prochaine fois«."),
                ("monter", "montent / monteront", "Sedanjik ali prihodnjik."),
                ("affronter", "affronter", "»aider à« + nedoločnik."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses.", poglavja=["sedanjik_fr", "prihodnjik_pogojnik_fr"]),
            TL("Le carnaval permet de s’inventer une autre vie", [
                ("au", "»au Brésil« (m. sp.)."),
                ("te", "Povratni zaimek: tu vas te déguiser."),
                ("de", "»permettre de«."),
                ("qui", "Oziralni zaimek v vlogi osebka."),
                ("que", "Primerjava: moins que d’habitude."),
                ("de", "»beaucoup de libertés«."),
                ("Quelles", "Vprašalni pridevnik ob »les différences« (ž. sp. mn.)."),
                ("pour", "»pour des raisons religieuses«."),
                ("où", "Kraj: des territoires où vivaient …"),
                ("d’", "»Leur but est d’unir«."),
            ], navodilo="Lisez le texte et complétez-le (un mot par espace).", poglavja=["besedisce_fr", "zaimki_fr"]),
        ],
    },
    2: {
        "A": [
            VF("Le Fouquet’s, une brasserie à Paris", [
                ("Le Fouquet’s existe depuis le 19ème siècle.", "V", "»commence à la fin du XIXème siècle«."),
                ("À cette époque, il s’appelait Longchamp.", "F", "Longchamp je hipodrom, kamor so kočijaži vozili stranke."),
                ("Dans les années 1930, c’était le lieu de rendez-vous des travailleurs.", "F", "»les bourgeois parisiens se pressent«."),
                ("C’est un lieu aussi connu que la Tour Eiffel.", "V", "»comme si on se donnait rendez-vous au pied de la Tour Eiffel«."),
                ("Au début des années 1980, le Fouquet’s aurait dû se transformer en théâtre.", "F", "Grozilo mu je, da bo postal nakupovalna galerija."),
                ("À ce moment-là, Jack Lang était ministre de la culture.", "V", "»Jack Lang, ministre de la Culture de l’époque«."),
                ("En 1985, on a organisé un grand meeting politique au Fouquet’s.", "F", "Slovesnost za milijarderje."),
                ("En 2007, un acteur y a fêté sa victoire aux Oscars.", "F", "Nicolas Sarkozy je praznoval zmago na predsedniških volitvah."),
                ("En 2012, des chômeurs s’attaquent au Fouquet’s.", "V", "»ces chômeurs l’envahissent«."),
                ("Aujourd’hui, le monde du cinéma ne fréquente plus cet endroit.", "F", "Še vedno »un lieu de rendez-vous où se signent des contrats«."),
            ], navodilo="Écoutez attentivement l’enregistrement et indiquez si les affirmations suivantes sont vraies (V) ou fausses (F)."),
        ],
        "B": [
            REP("Karl Lagerfeld", [
                ("Pourquoi Karl Lagerfeld n’était pas présent au défilé de janvier 2019?", "Parce qu’il était fatigué.", "»Un communiqué officiel évoque brièvement son état de fatigue.«"),
                ("Pourquoi la ville de Hambourg est-elle importante pour Karl Lagerfeld?", "Car c’est sa ville natale.", "»un hommage à sa ville natale Hambourg«."),
                ("Enfant, il a passé le plus de temps avec", ["son père.", "sa mère.", "sa sœur."], "B", "»sa mère … l’élève pratiquement seule«."),
                ("En 2008, il a porté un gilet jaune", ["pour un défilé.", "pour une manifestation.", "pour une publicité."], "C", "»cette publicité pour la sécurité routière«."),
                ("La thématique de son défilé de 2012 était", ["l’écologie.", "l’univers.", "la vie parisienne."], "A", "»la transition écologique … un parc d’éoliennes«."),
                ("Son défilé de 2013 s’est terminé par deux robes de mariée portées par", ["un homme et une femme.", "deux hommes.", "deux femmes."], "C", "»deux mariées, deux femmes«."),
                ("En 2004, il a commencé à coopérer avec", ["H&M.", "le Grand Palais.", "Chanel."], "A", "»s’allier au géant suédois de la fast fashion H&M«."),
                ("Durant sa vie, il", ["a eu des problèmes d’alcool.", "a eu des problèmes de drogue.", "n’a pas eu de problèmes d’alcool et de drogue."], "C",
                 "»il n’a jamais été porté ni sur les psychotropes ni sur les excès«."),
                ("Outre ses talents de couturier, c’était également un bon", ["acteur.", "photographe.", "écrivain."], "B", "»habile photographe«."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions suivantes ou cochez la bonne réponse."),
        ],
    },
    3: [
        PIS("Courriel", "Vous venez d’apprendre que vos parents ont décidé de déménager à l’autre bout de la Slovénie. Vous écrivez un mail à un(e) ami(e) "
            "pour lui expliquer la raison de leur décision. Vous décrirez votre relation avec vos parents et vos émotions concernant cette décision. "
            "Enfin vous direz comment vous imaginez votre nouvelle vie.", [], "120–150", [
            "## Zgradba e-sporočila",
            ("Nagovor in novica o selitvi.", "»Mes parents viennent de m’annoncer que …«"),
            ("Razlog za odločitev.", "»parce que mon père a trouvé un nouveau travail …«"),
            ("Odnos s starši in tvoja čustva.", "»Je m’entends bien avec eux, mais je suis triste/en colère …«"),
            ("Kako si predstavljaš novo življenje.", "Prihodnjik: »J’irai dans un nouveau lycée …«"),
            ("Pozdrav.", "120–150 besed."),
        ], 15),
        COMP("Dans une composition, vous traiterez un des deux sujets proposés.", [
            "Décrivez la personne célèbre que vous admirez le plus. Justifiez votre réponse.",
            "«Les voyages forment la jeunesse.» Commentez cette affirmation.",
        ], "220–250", [
            "## Načrt za drugo temo (potovanja oblikujejo mlade)",
            ("Uvod: razlaga pregovora.", "Postavi vprašanje."),
            ("Kaj se naučimo: jeziki, strpnost, samostojnost.", "Primeri (Erasmus, izmenjave)."),
            ("Omejitve: stroški, turizem brez stika z domačini.", "»Cependant, …«"),
            ("Sklep: lastna izkušnja.", "220–250 besed."),
            "Pri prvi temi opiši osebo (kdo je, kaj je dosegla) in utemelji, zakaj jo občuduješ.",
        ], 20),
    ],
}
