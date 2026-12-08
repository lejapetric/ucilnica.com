# Francoščina, jesenski rok 2015 (M152-261-1-1/2/3, samo osnovna raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M152-261-1-4; razlage so naše.
# V objavljeni poli 1 je RIC besedilo naloge A1 in celotno nalogo B3 odstranil zaradi avtorskih pravic,
# zato so razlage pri teh dveh nalogah le okvirne (vprašanja oz. rešitve iz ključa).
LETO, ROK = 2015, "jesenski"
DATUM = "sreda, 26. avgust 2015"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m152-261-1-1-brisana-naloga-besedilo/2016041509444632/?m=1460706245", 2: "https://www.ric.si/mma/m152-261-1-2/2016041509444753/?m=1460706246", 3: "https://www.ric.si/mma/m152-261-1-3/2016041509444839/?m=1460706247"},
    "ocenjevanje": "https://www.ric.si/mma/m152-261-1-4/2016041509445040/?m=1460706249",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2016041813003344",
}
TOCKE = {("OR", 1): 46, ("OR", 2): 18, ("OR", 3): 35}

BRISANO = " Pozor: RIC je to besedilo iz objavljene pole odstranil zaradi avtorskih pravic, zato ga tudi v uradni poli ni."

VIRI = {
    "Relever le défi de Maud": ("Besedilo ni objavljeno", "Članek o navigatorki Maud Fontenoy in njenem projektu za zaščito oceanov v šolah." + BRISANO),
    "Marc Levy, écrivain préféré des Français, se dévoile": ("D’après: parismatch.com, 2011", "Intervju s pisateljem Marcom Levyjem; dva odgovora sta odveč."),
    "C’est quoi, la déforestation?": ("D’après: 1jour1actu.com, 2011", "Članek o krčenju tropskih gozdov. Izbirne vrzeli in besedotvorje."),
    "Qui était Steve Jobs?": ("D’après: 1jour1actu.com, 2011", "Članek o Stevu Jobsu in podjetju Apple. Glagoli v preteklem času."),
    "De grands sensibles": ("Naloga ni objavljena", "Besedilo z vrzelmi (ena beseda)." + BRISANO + " Objavljamo le rešitve iz ključa."),
    "L’assassinat du roi Alexandre Ier": ("France Info, 21/12/2010", "Radijski prispevek o atentatu na jugoslovanskega kralja Aleksandra I. v Marseillu leta 1934."),
    "L’équipe de handball du Sri Lanka": ("France Info, 28/11/2010", "Radijski prispevek o lažni šrilanški rokometni reprezentanci, ki je tako prišla v Nemčijo."),
}

OR = {
    1: {
        "A": [
            REP("Relever le défi de Maud", [
                ("Qui est Maud Fontenoy?", "Une navigatrice. / Une aventurière. / L’ambassadrice des océans de l’Unesco.", "Ključ RIC; besedilo ni objavljeno."),
                ("Quelle école porte maintenant son nom?", "L’école Allmend à/de Sarreguemines.", "Ključ RIC."),
                ("D’où vient son idée pour la protection des océans?", "De son amour de la mer.", "Ključ RIC."),
                ("À qui veut-elle transmettre ses idées?", "Aux écoliers. / Aux élèves. / Aux collégiens. / À la jeunesse.", "Ključ RIC."),
                ("Où a-t-elle vécu quand elle était petite?", "Sur un voilier. / Sur un bateau.", "Ključ RIC."),
                ("Comment s’est passée sa dernière année scolaire?", "Comme un cauchemar. / Mal.", "Ključ RIC."),
                ("Quelle aventure maritime fait-elle suivre directement aux écoliers?", "La traversée du Pacifique à la rame.", "Ključ RIC."),
                ("Quelle est l’institution qui la soutient après la création de sa fondation?", "Le Ministère de l’Éducation Nationale.", "Ključ RIC."),
                ("Combien d’écoles se sont engagées dans son projet?", "99 (écoles).", "Ključ RIC."),
                ("Quelle est l’idée principale que Maud Fontenoy transmet aux écoliers dans son Carnet de bord?", "La protection des océans (et de la planète).", "Ključ RIC."),
            ], navodilo="Lisez attentivement l’article et répondez aux questions."),
            REL("Marc Levy, écrivain préféré des Français, se dévoile", {
                "A": "Branost ni dokaz najboljše knjige; bralci so najlepša nagrada.", "B": "Da, prebral je »L’élégance du hérisson«.",
                "C": "Rad bi pisal za Charlotte Gainsbourg in Jean-Louisa Auberta.", "D": "Pisati je začel v Los Angelesu, nato Nashville.",
                "E": "Predvsem oče, mož in prijatelj.", "F": "Ne le v Franciji, v vsej Evropi ljudi predalčkajo.",
                "G": "Takrat je bil le en TV-program; bral je vse.", "H": "Prav tako kot humanitarni angažma, da.",
                "I": "Ta pisatelj je njegov kultni avtor; sam ne potrebuje dvojnika.", "J": "Knjiga je prežeta s kulturo odgovornosti.",
                "K": "V tujini ne živi zaradi bega, ampak ker ima rad kulturne razlike.", "L": "Varnost je postala potreba.",
            }, [
                ("Après avoir vécu à Londres, vous vous êtes installé à New York. Fuyez-vous Paris?", "K", "»Je ne vis pas à l’étranger parce que je voudrais échapper à quelque chose.«"),
                ("En France, l’atmosphère est-elle plus pesante?", "F", "»Pas seulement chez nous, dans toute l’Europe.«"),
                ("Avez-vous lu les derniers succès de la littérature française?", "B", "»j’ai presque dévoré «L’élégance du hérisson»«."),
                ("Vous vous êtes engagé auprès de la Croix-Rouge … Êtes-vous tenté aussi par la politique?", "H", "»Autant que l’engagement humanitaire, oui.«"),
                ("En France, on se dit que Marc Levy n’aura jamais le Goncourt. Est-ce que cela vous attriste?", "A", "»Avoir des lecteurs, c’est le plus beau des prix.«"),
                ("Seriez-vous tenté, un jour, comme Romain Gary, de vous inventer un double …?", "I", "»Cet écrivain est mon auteur culte.«"),
                ("Vous avez écrit beaucoup de chansons … Pour qui d’autre aimeriez-vous renouveler l’expérience?", "C", "»pour des interprètes comme Charlotte Gainsbourg«."),
                ("Pourquoi votre dernier roman développe-t-il beaucoup de préoccupations écologistes?", "J", "»pas … l’éco-dictature mais … la responsabilisation«."),
                ("Enfant, la lecture était-elle un moyen de vous évader?", "G", "»on n’avait qu’une chaîne télévisée, donc on lisait plus«."),
                ("Que seriez-vous si vous n’étiez pas écrivain?", "E", "»Avant tout le père de mes enfants …« Odveč sta D in L."),
            ], navodilo="Reliez les questions (marquées par des chiffres) aux réponses (marquées par des lettres). Attention: il y a plus de réponses que de questions."),
        ],
        "B": [
            TLC("C’est quoi, la déforestation?", [
                (["qui", "où", "que"], "B", "Kraj: un Sommet où vont se réunir des experts."),
                (["nature", "naturelle", "naturellement"], "C", "Prislov ob glagolu »repousser«."),
                (["lesquels", "qui", "lesquelles"], "C", "Predlog + oziralni zaimek za »les plantations« (ž. sp. mn.)."),
                (["de", "par", "pour"], "B", "Vršilec ob trpniku: touchées par la déforestation."),
                (["son", "leurs", "leur"], "C", "Več lastnikov, en habitat: leur habitat."),
                (["cela", "celui", "ce"], "A", "Samostojni kazalni zaimek kot osebek: cela contribuera."),
            ], navodilo="1.1 Lisez attentivement le texte et cochez la bonne réponse.", poglavja=["zaimki_fr", "besedisce_fr"]),
            MOT("C’est quoi, la déforestation?", [
                ("dangereux", "danger", "»être en danger«."),
                ("réduction", "réduire", "»s’engager à + nedoločnik«."),
            ], navodilo="1.2 Complétez les espaces vides par le terme convenable tiré de la même famille de mots que le mot en italique.", poglavja=["besedisce_fr"]),
            MOT("Qui était Steve Jobs?", [
                ("mourir", "est mort", "Enkratno dejanje; pomožnik être."),
                ("créer", "a créé", "Zaključeno dejanje."),
                ("pouvoir", "pouvait (sprejemljivo: pourrait)", "Sočasnost v preteklosti: »croire qu’il pouvait«."),
                ("avoir", "a eu", "»La première fois qu’il a eu cette idée«: enkratno."),
                ("produire", "ont produit", "Zaključeno dejanje."),
                ("ne pas être conçu", "n’étaient pas conçus (sprejemljivo: n’ont pas été / n’avaient pas été conçus)", "Opis stanja; trpnik, ujemanje z »Les ordinateurs«."),
                ("choisir", "a choisi (sprejemljivo: avait choisi)", "Enkratno dejanje."),
                ("fonder", "a fondée (sprejemljivo: avait fondée)", "Ujemanje s predhodnim »qu’« (cette entreprise)."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses au passé.", poglavja=["passe_compose_fr", "imparfait_fr"]),
            TL("De grands sensibles", [
                ("qui", "Ključ RIC (oziralni zaimek)."),
                ("aux", "Ključ RIC (à + les)."),
                ("contre (sprejemljivo: d’ / pendant / durant)", "Ključ RIC."),
                ("le", "Ključ RIC."),
                ("avec (sprejemljivo: entre)", "Ključ RIC."),
                ("où", "Ključ RIC (oziralni prislov za kraj ali čas)."),
                ("ce", "Ključ RIC."),
                ("d’", "Ključ RIC."),
                ("par", "Ključ RIC."),
                ("que", "Ključ RIC."),
            ], navodilo="Lisez attentivement le texte et complétez-le (un mot par espace). Naloga v objavljeni poli ni na voljo.", poglavja=["zaimki_fr", "cleni_fr"]),
        ],
    },
    2: {
        "A": [
            VF("L’assassinat du roi Alexandre Ier", [
                ("Cette histoire se passe en 1931.", "F", "»En ce mois d’octobre 1934«."),
                ("Le roi de Yougoslavie arrive à Marseille en bateau.", "V", "»à bord du croiseur Le Dubrovnik«."),
                ("Il a alors 45 ans.", "F", "»Âgé de 46 ans«."),
                ("Lors du trajet vers le Palais de la Bourse, il y a beaucoup de monde pour saluer le cortège.", "V", "»Les Marseillais sont venus nombreux«."),
                ("Deux voitures de police roulent devant la voiture officielle.", "F", "»Une voiture de police précède le véhicule officiel«."),
                ("À un moment, un photographe crie «Vive le roi».", "F", "Kriči neznanec; častnik ga le zamenja za fotografa."),
                ("Un inconnu sort alors un couteau.", "F", "»l’inconnu sort un revolver«."),
                ("Seules les deux personnalités yougoslave et française sont touchées.", "F", "Ubije tudi žensko in policista ter rani druge."),
                ("L’auteur de cet attentat est arrêté et emmené en prison.", "F", "»Il est finalement tué par les forces de l’ordre.«"),
                ("Le roi Alexandre et l’homme d’état français sont emmenés dans des endroits différents.", "V", "Kralj v prefekturo, Barthou v Hôtel-Dieu."),
            ], navodilo="Écoutez attentivement l’enregistrement et indiquez si les affirmations suivantes sont vraies (V) ou fausses (F)."),
        ],
        "B": [
            REP("L’équipe de handball du Sri Lanka", [
                ("En quelle année se déroule cette histoire?", "En 2004.", "»en septembre 2004«."),
                ("Quel sport pratique l’équipe mentionnée dans cette histoire?", "Le handball.", "»l’équipe nationale de handball«."),
                ("Les joueurs ont de", ["15 à 50 ans.", "15 à 51 ans.", "15 à 60 ans."], "A", "»âgés de 15 à 50 ans«."),
                ("Ils voudraient faire une tournée en", ["Autriche.", "Allemagne.", "France."], "B", "Na nemškem veleposlaništvu, tekme na Bavarskem."),
                ("Face à cette demande, l’ambassade de ce pays", ["accepte sans aucune hésitation.", "accepte après avoir consulté son ministre.", "accepte sous certaines conditions."], "C",
                 "»donne suite à la requête sous certaines conditions«."),
                ("Les visas délivrés par l’ambassade sont valables", ["un mois.", "deux mois.", "trois mois."], "A", "»vos visas ne seront valables qu’un mois«."),
                ("Les joueurs sont des", ["élèves, paysans et chômeurs.", "élèves, étudiants et paysans.", "élèves, paysans et fonctionnaires."], "C",
                 "»lycéens, paysans et petits fonctionnaires«."),
                ("Le résultat du premier match était de", ["47 à 0.", "87 à 0.", "97 à 0."], "B", "»le score final est de 87 à 0«."),
            ], navodilo="Écoutez attentivement l’enregistrement. Cochez la bonne réponse ou répondez aux questions."),
        ],
    },
    3: [
        PIS("Lettre personnelle", "Après un spectacle auquel vous avez récemment assisté, vous avez fait la connaissance de quelqu’un qui vous a particulièrement "
            "marqué(e). Vous écrivez une lettre à votre correspondant(e) français(e). Vous lui présenterez brièvement ce spectacle et décrirez la personne dont vous "
            "avez fait la connaissance en soulignant ce qui vous a marqué(e) chez cette personne. Vous mentionnerez enfin comment s’est terminée cette soirée.", [], "120–150", [
            "## Zgradba pisma",
            ("Kraj, datum, nagovor.", "»Cher Marc, / Chère Sophie,«"),
            ("Kratka predstavitev predstave.", "Passé composé: »Je suis allé(e) voir …«"),
            ("Opis osebe in kaj te je pritegnilo.", "Imparfait za opis: »Elle avait …, elle était …«"),
            ("Konec večera in pozdrav.", "120–150 besed."),
        ], 15),
        COMP("Dans une composition, vous traiterez un des deux sujets proposés.", [
            "Selon la définition du dictionnaire, l’argent de poche est une somme destinée aux petites dépenses personnelles. À quoi l’argent de poche sert-il?",
            "Apprendre une nouvelle langue, c’est entrer dans un autre monde. Commentez cette affirmation en vous appuyant sur des exemples concrets ou votre expérience personnelle.",
        ], "220–250", [
            "## Načrt za drugo temo (učenje jezika)",
            ("Uvod: jezik ni le orodje.", "Postavi vprašanje."),
            ("Jezik odpira kulturo: knjige, filmi, glasba, humor.", "Primeri iz lastne izkušnje s francoščino."),
            ("Jezik odpira ljudi: potovanja, izmenjave, prijatelji.", "»De plus, …«"),
            ("Sklep: lastno stališče.", "220–250 besed."),
            "Pri prvi temi razmisli, za kaj porabiš žepnino in kaj se ob tem naučiš (varčevanje, odgovornost).",
        ], 20),
    ],
}
