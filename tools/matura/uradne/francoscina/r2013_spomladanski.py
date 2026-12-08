# Francoščina, spomladanski rok 2013 (M131-261-1-1/2/3 osnovna, M131-262-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M131-261-1-4; razlage so naše.
LETO, ROK = 2013, "spomladanski"
DATUM = "sreda, 12. junij 2013"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m131-261-1-1/2013100914390866/?m=1381322348", 2: "https://www.ric.si/mma/m131-261-1-2/2013100914390923/?m=1381322349", 3: "https://www.ric.si/mma/m131-261-1-3/2013100914391021/?m=1381322350"},
    "VR": {1: "https://www.ric.si/mma/m131-262-1-1/2013100914391269/?m=1381322352", 2: "https://www.ric.si/mma/m131-262-1-2/2013100914391318/?m=1381322353", 3: "https://www.ric.si/mma/m131-262-1-3/2013100914391435/?m=1381322354"},
    "ocenjevanje": "https://www.ric.si/mma/m131-261-1-4/2013100914391137/?m=1381322351",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2013100914545734",
}
TOCKE = {("OR", 1): 45, ("OR", 2): 16, ("OR", 3): 30, ("VR", 1): 45, ("VR", 2): 16, ("VR", 3): 30}

VIRI = {
    "Punch, l’éléphant star du muséum fête ses 100 ans": ("D’après: metrofrance.com, 2010", "Članek o nagačenem slonu Punchu v naravoslovnem muzeju v Toulousu in njegovi usodi."),
    "Christophe Coppens, créateur surréaliste": ("D’après: leparisien.fr, 2010", "Intervju z belgijskim oblikovalcem klobukov Christophom Coppensom; dva odgovora sta odveč."),
    "Faut-il s’intéresser à tout?": ("D’après: Okapi Nº726", "Pogovor filozofa Yvesa Michauda z mladimi. Izbirne vrzeli in besedotvorje."),
    "Je travaille pour rien": ("D’après: Okapi Nº897", "Bralsko pismo fanta s slabimi ocenami in odgovor. Glagoli v ustrezni obliki."),
    "Comment aider les plus pauvres?": ("D’après: Okapi Nº889", "Intervju o mikrokreditih v Maliju. Besedilo z vrzelmi (ena beseda)."),
    "Joann Sfar, conteur né, de la BD au ciné": ("Christophe Quillien, Le français dans le monde, Nº368", "Portret risarja stripov in režiserja Joanna Sfarja."),
    "Une vie française": ("Jean-Paul Dubois, «Une vie française»", "Odlomek iz romana: oče ostane doma z otrokoma, mati gradi kariero."),
    "Coco Chanel": ("D’après: arts.fluctuat.net", "Življenjepis modne oblikovalke Coco Chanel. Glagoli v preteklem času."),
    "Charles de Gaulle, président de la République française (1958–1969)": ("D’après: Okapi Nº894", "Intervju z zgodovinarjem Maxom Gallom o de Gaullu. Besedotvorje in sopomenke."),
    "Faut-il simplifier l’orthographe du français?": ("D’après: Okapi Nº885", "Članek o poenostavitvi francoskega pravopisa. Besedilo z vrzelmi (ena beseda)."),
    "Magellan": ("France Info, 18/1/2009", "Radijski prispevek o Magellanovem potovanju okoli sveta."),
    "Le mot Europe": ("France Info, 6/6/2009", "Radijska »beseda tedna« o izvoru imena Evropa in mitu o Evropi in Zevsu."),
}

MAGELLAN = VF("Magellan", [
    ("Magellan est Espagnol.", "F", "Rodil se je na severu Portugalske."),
    ("C’est un grand navigateur qui lui donne l’envie de voyager.", "V", "Navdihnil ga je Krištof Kolumb."),
    ("Le roi d’Espagne finance sa première expédition.", "V", "Pomoč dobi pri španskem kralju Karlu I."),
    ("Il part au début du printemps.", "F", "»En ce mois de septembre 1519«."),
    ("Sa flotte compte alors quatre navires.", "F", "»La flotte est composée de cinq navires«."),
    ("C’est en 1510 qu’il atteint l’Amérique.", "F", "Prehod na jugu Amerike odkrije leta 1520."),
    ("Au retour, son équipage n’a plus que 48 membres.", "F", "»avec 18 hommes à bord«."),
    ("Magellan meurt dans son pays natal.", "F", "»tué aux Philippines en 1521«."),
], navodilo="Écoutez attentivement l’enregistrement et indiquez si les affirmations suivantes sont vraies (V) ou fausses (F).")

OR = {
    1: {
        "A": [
            REP("Punch, l’éléphant star du muséum fête ses 100 ans", [
                ("De quel média est extrait cet article?", "D’un journal sur Internet / en ligne.", "Vir je metrofrance.com."),
                ("Qui décrit-il?", "Un éléphant (naturalisé du Muséum de Toulouse) / Punch.", "»l’éléphant naturalisé«."),
                ("Quel événement a-t-on fêté en 2010?", "Le centenaire de son arrivée au Muséum d’histoire naturelle.", "»pour fêter le centenaire de l’arrivée de «Punch» au Muséum«."),
                ("Que s’est-il passé en 2007?", "L’éléphant a été restauré.", "»s’est occupé de février à juin 2007 de réparer «Gypsie»«."),
                ("À quel cirque appartenait-il?", "Au cirque (d’Arthur) Pinder.", "»cet éléphant du cirque Pinder«."),
                ("Quelle est l’œuvre qui a permis d’éclairer les circonstances de la mort de Punch?", "«Les histoires de Lewis-James Pinder».", "Knjiga Jacquesa Garnierja iz leta 1978."),
                ("Qu’est-ce qui a provoqué sa dépression?", "Le départ de son dresseur anglais.", "»devenu dépressif après le départ de son dresseur anglais«."),
                ("Qu’a fait Punch?", "Il a tué deux chevaux et blessé son (nouveau) dresseur.", "»avait massacré deux chevaux et grièvement blessé son maître«."),
                ("Qui a décidé de sa mort?", "Arthur Pinder (le propriétaire du cirque).", "»Arthur Pinder se résigna à le faire exécuter«."),
                ("De quelle façon est-il mort?", "Il a été fusillé (par un peloton de 12 militaires).", "»Un peloton de 12 militaires … a été constitué«."),
            ], navodilo="Lisez attentivement le texte, puis répondez aux questions."),
            REL("Christophe Coppens, créateur surréaliste", {
                "A": "Kot igralec v Bruslju je potreboval klobuke za lastno igro.", "B": "Zadnja kolekcija temelji na zaščiti, zavetju teh živali.",
                "C": "Točno! Nimajo celostne vizije.", "D": "Sanja o butiku v Parizu, išče prostor.",
                "E": "Ne. Kupil je hibridni avto.", "F": "Dodatke ustvarja skoraj dvajset let.",
                "G": "Japonska je prvi trg; okoli 50 strank v Evropi.", "H": "Morda; v delu je vedno nekaj ekstravagantnega.",
                "I": "Ves čas, skoraj vsak dan; povpraševanje raste.", "J": "Izbira klobuka pove, kdo je oseba; mladi jih nosijo.",
                "K": "Ne, nikoli. Raje jih vidi na drugih.",
            }, [
                ("Votre dernière sélection … est inspirée par les oiseaux exotiques. Pourquoi avez-vous choisi ce thème?", "B", "»l’idée de protection, d’abri de ces animaux merveilleux«."),
                ("Depuis combien de temps faites-vous ce métier?", "F", "»il y a presque vingt ans«."),
                ("Comment êtes-vous passé du théâtre à la mode?", "A", "»j’avais besoin de chapeaux pour une de mes pièces«."),
                ("Il y a un vrai retour au chapeau dans la mode. Vous l’expliquez comment?", "J", "»Le choix d’un chapeau est une façon … de dire clairement qui elle est.«"),
                ("Où êtes-vous vendu principalement?", "G", "»Le Japon est mon premier marché«."),
                ("Comptez-vous ouvrir d’autres points de vente?", "D", "»Je rêve d’avoir une boutique à Paris«."),
                ("… Êtes-vous le René Magritte de la mode belge?", "H", "»Peut-être.«"),
                ("Est-ce que vous faites beaucoup de pièces uniques?", "I", "»J’en fais tout le temps«."),
                ("Et vos chapeaux, vous les mettez souvent?", "K", "»Non, jamais.« Odveč sta C in E."),
            ], navodilo="Reliez les questions (marquées par des chiffres) aux réponses (marquées par des lettres). Attention: il y a plus de réponses que de questions."),
        ],
        "B": [
            TLC("Faut-il s’intéresser à tout?", [
                (["m’", "s’", "l’"], "A", "Povratni glagol v 1. osebi: je dois m’intéresser."),
                (["évident", "évidemment", "évidence"], "B", "Prislov ob glagolu."),
                (["pas", "aucune", "une"], "B", "»ne … aucune matière«."),
                (["des", "les", "de"], "C", "Po količinskem prislovu: trop de choses."),
                (["ce qui", "ce que", "ce dont"], "A", "Osebek: ce qui nous servira."),
                (["d’", "ø", "à"], "C", "»aider à + nedoločnik«."),
                (["qui", "quoi", "pourquoi"], "B", "»je ne sais plus quoi faire«."),
                (["pensé", "pense", "penser"], "C", "»faire + nedoločnik«: me fait penser."),
            ], navodilo="1.1 Lisez attentivement le texte et cochez la bonne réponse.", poglavja=["zaimki_fr", "besedisce_fr"]),
            MOT("Faut-il s’intéresser à tout?", [
                ("différence", "différentes", "Pridevnik ob »dix choses« (ž. sp. mn.)."),
                ("choisir", "choix", "»faire des choix«."),
            ], navodilo="1.2 Complétez les espaces vides par le terme convenable tiré de la même famille de mots que le mot en italique.", poglavja=["besedisce_fr"]),
            MOT("Je travaille pour rien", [
                ("pouvoir", "pouvez (sprejemljivo: pourriez)", "Vikanje uredništva."),
                ("connaître", "connais", "Sedanjik, 1. oseba ednine."),
                ("ne pas être", "n’est pas", "Sedanjik."),
                ("attendre", "attendent", "Osebek »les profs«."),
                ("devoir", "devraient (sprejemljivo: doivent)", "Nasvet."),
                ("ne pas comprendre", "ne comprends pas", "Po »si« sedanjik."),
                ("aider", "aidera", "Posledica v prihodnosti."),
                ("ne pas rater", "ne rate pas", "Nikalni velelnik 2. osebe ednine (brez -s)."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses.", poglavja=["sedanjik_fr", "prihodnjik_pogojnik_fr"]),
            TL("Comment aider les plus pauvres?", [
                ("eux", "»relier les gens entre eux«."),
                ("qui (sprejemljivo: elles)", "»des petits groupes de femmes …, qui empruntent«."),
                ("les (sprejemljivo: d’)", "»les autres le font à sa place«."),
                ("d’", "»un peu d’argent«."),
                ("se (sprejemljivo: nous)", "»elles se font confiance«."),
                ("ne", "»de ne plus pouvoir emprunter«."),
                ("les", "»qui d’autre que nous les aidera?«"),
                ("on", "»on voudrait lancer«."),
            ], navodilo="Lisez attentivement le texte et complétez-le (un mot par espace).", poglavja=["zaimki_fr", "cleni_fr"]),
        ],
    },
    2: {
        "A": [MAGELLAN],
        "B": [
            REP("Le mot Europe", [
                ("Le sujet de cet enregistrement est le mot", ["Euro.", "Eurocrate.", "Europe."], "C", "»Ce mot Europe est à l’origine de bien d’autres noms«."),
                ("En phénicien, ce mot signifie", ["nord.", "est.", "ouest."], "C", "»Ereb qui signifie «soir», … l’occident, l’ouest«."),
                ("Dans la mythologie, ce nom désignait", ["une déesse.", "une jeune fille.", "une reine."], "B", "»Cette jeune fille, très belle«."),
                ("Elle a été séduite par", ["Zeus.", "Apollon.", "Neptune."], "A", "»Zeus en tombe éperdument amoureux«."),
                ("Pour la séduire, il s’est transformé en", ["cheval.", "taureau.", "lion."], "B", "»un magnifique taureau blanc«."),
                ("Il l’a finalement emmenée", ["en Crète.", "en Sicile.", "en Sardaigne."], "A", "»Ensemble, ils vont jusqu’en Crète.«"),
                ("Ils ont eu", ["un enfant.", "deux enfants.", "trois enfants."], "C", "Minos, Radamant in Sarpedon."),
                ("On retrouve l’animal dans lequel le séducteur s’était transformé", ["dans la mer.", "dans le ciel.", "dans une grotte."], "B", "»il est devenu une constellation«."),
            ], navodilo="Écoutez attentivement l’enregistrement et cochez la bonne réponse."),
        ],
    },
    3: [
        PIS("Lettre personnelle", "Dernièrement, vous vous êtes promené(e) dans votre ville et vous y avez découvert quelque chose d’impressionnant. Vous écrivez une "
            "lettre à votre correspondant(e) français(e). Vous mentionnerez la ville où vous habitez, les endroits que vous avez l’habitude de fréquenter. Vous "
            "expliquerez ce que vous avez découvert ce jour-là et ce que vous avez ressenti.", [], "100–120", [
            "## Zgradba pisma",
            ("Kraj, datum, nagovor.", "»Cher Thomas, / Chère Inès,«"),
            ("Tvoje mesto in kraji, ki jih obiskuješ.", "Sedanjik: »J’habite à …, je vais souvent …«"),
            ("Kaj si odkril(a).", "Passé composé: »Samedi, j’ai découvert …«"),
            ("Občutki in pozdrav.", "100–120 besed."),
        ], 10),
        COMP("Dans une composition, vous traiterez un des deux sujets proposés.", [
            "Décrivez la personne que vous admirez le plus.",
            "Avantages et inconvénients de vivre dans une Europe unifiée.",
        ], "220–250", [
            "## Načrt za drugo temo (združena Evropa)",
            ("Uvod: EU in vsakdanje življenje.", "Postavi vprašanje."),
            ("Prednosti: prosto gibanje, evro, študij v tujini, mir.", "Primeri."),
            ("Slabosti: birokracija, izguba suverenosti, razlike med državami.", "»En revanche, …«"),
            ("Sklep: lastno stališče.", "220–250 besed."),
            "Pri prvi temi opiši osebo (videz, značaj) in razloži, zakaj jo občuduješ.",
        ], 20),
    ],
}

VR = {
    1: {
        "A": [
            VF("Joann Sfar, conteur né, de la BD au ciné", [
                ("Le texte présente un homme ayant réussi dans plusieurs domaines.", "V", "Strip in film."),
                ("Joann Sfar vient de tourner un film sur un des interprètes français les plus connus.", "V", "Film o Sergeu Gainsbourgu."),
                ("Même derrière la caméra, Sfar reste un narrateur.", "V", "»L’outil change mais la démarche reste la même: raconter des histoires.«"),
                ("Après la mort de sa mère, Joann s’est réfugié dans le dessin.", "V", "»le petit Joann s’est emparé d’un crayon«."),
                ("Il a publié son premier livre à l’âge de 15 ans.", "F", "Pri 15 letih je pošiljal osnutke; prvo knjigo je izdal 1994."),
                ("Jusqu’à aujourd’hui, il a publié une centaine d’albums de BD.", "V", "»Sfar a signé environ cent albums.«"),
                ("Ses BD sont appréciées uniquement par les amateurs du genre.", "F", "»Le Chat du rabbin« mu je prinesel širši uspeh."),
                ("Dans le film Gainsbourg, il parle du chanteur pour la première fois.", "F", "Pevca je že prikazal v stripih o Pascinu."),
                ("Selon son collègue Matthieu Sapin, le film est très différent de ses BD.", "F", "»une véritable continuité entre ses BD et son cinéma«."),
                ("Joann Sfar prévoit la sortie d’un nouveau film pour très bientôt.", "F", "Vrača se k risalni mizi: album »De la mort Comics«."),
            ], navodilo="Indiquez si les informations suivantes sont vraies (V) ou fausses (F)."),
            REP("Une vie française", [
                ("Le titre qui résumerait le mieux cet extrait serait", ["Une femme au foyer.", "Un père traditionnel.", "Une famille pas comme les autres."], "C", "Oče skrbi za dom in otroke, mati vodi podjetje."),
                ("Le narrateur décide de rester à la maison", ["pour permettre à sa femme de faire carrière.", "parce qu’il a perdu son travail.", "parce que les enfants sont souvent malades."], "A",
                 "Annina nova služba spremeni življenje; odloči se pustiti »stupide travail«."),
                ("Anna, sa femme, travaille car", ["c’est elle qui a fondé cette entreprise.", "elle ressent le besoin de s’affirmer dans son travail.", "la famille n’a pas assez d’argent."], "B",
                 "»le besoin d’entreprendre … l’occasion de mettre ses diplômes à l’épreuve«."),
                ("Après avoir repris son travail, Anna est", ["soulagée par rapport à sa famille.", "fâchée contre sa famille.", "triste par rapport à sa famille."], "A",
                 "»Anna se sentit immédiatement déculpabilisée«."),
                ("Après être resté à la maison, le narrateur", ["regrette son activité professionnelle.", "a beaucoup de problèmes avec ses enfants.", "adore passer son temps avec les enfants."], "C",
                 "»J’ai aimé ces années passées auprès de Marie et de Vincent«."),
                ("Il compare sa vie à celle", ["des femmes au foyer américaines.", "des femmes au foyer françaises.", "d’autres hommes de son âge."], "A",
                 "»ces épouses modèles … des feuilletons américains«."),
                ("Lors des visites des amis d’Anna, le narrateur", ["parle tout d’abord avec les hommes dans le salon.", "discute tout d’abord avec les femmes dans la cuisine.", "reste tout d’abord tout seul dans la cuisine."], "B",
                 "»les femmes venaient me retrouver en cuisine«."),
                ("Il aimerait savoir", ["comment le trouve Anna.", "comment le trouvent les amies d’Anna.", "comment le trouvent les maris de Brigitte et de Laure."], "B",
                 "»comment me considéraient Brigitte et Laure«."),
                ("Dites à qui/à quoi se rapporte le pronom leur dans la phrase «je leur tenais la nuque» (ligne 29).", "aux enfants (à Vincent et à Marie)", "Kopanje otrok."),
            ], navodilo="2.1 Cochez la bonne réponse. 2.2 Répondez à la question."),
        ],
        "B": [
            MOT("Coco Chanel", [
                ("se retrouver", "s’est retrouvée", "Povratni glagol; ujemanje z »Elle«."),
                ("grandir", "a grandi", "Zaključeno obdobje."),
                ("devenir", "est devenue", "Pomožnik être; ujemanje."),
                ("ouvrir", "a ouvert", "Enkratno dejanje (1909)."),
                ("caractériser", "caractérisaient", "Opis značaja: imparfait; osebek »Plusieurs traits«."),
                ("faire", "a fait (sprejemljivo: faisait)", "Vzporedno z »a raccourci«."),
                ("rester", "est resté", "Pomožnik être; ujemanje z »Le double C«."),
                ("fermer", "avait fermée", "Predpreteklik (1939 pred 1954); ujemanje s predhodnim »qu’« (sa maison)."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses au passé.", poglavja=["passe_compose_fr", "imparfait_fr"]),
            MOT("Charles de Gaulle, président de la République française (1958–1969)", [
                ("personne", "personnelle", "Pridevnik ob »ambition« (ž. sp.)."),
                ("action", "agir", "»le seul à pouvoir agir«."),
                ("décider", "décision", "»prendre une décision«."),
                ("mourir", "mort", "»Quarante ans après sa mort«."),
                ("sinonim: persuadé", "convaincu", "»convaincu d’avoir le destin de la France«."),
                ("sinonim: devoirs", "tâches", "»le poids des tâches«."),
                ("sinonim: détester", "haïr", "»ne pouvaient pas ne pas le haïr«."),
                ("sinonim: causer", "entraîner", "»peuvent encore entraîner des débats«."),
            ], navodilo="2.1 Complétez les espaces vides par le terme de la même famille de mots. 2.2 Trouvez les synonymes dans le texte.", poglavja=["besedisce_fr"]),
            TL("Faut-il simplifier l’orthographe du français?", [
                ("Selon (sprejemljivo: D’après / Pour)", "»Selon lui«."),
                ("fautes (sprejemljivo: erreurs)", "»les fautes d’orthographe«."),
                ("pouvoir (sprejemljivo: savoir)", "»avant de pouvoir lire un roman«."),
                ("écrire (sprejemljivo: lire / apprendre / maîtriser)", "»facile à parler, … difficile à écrire«."),
                ("élèves (sprejemljivo: enfants / jeunes)", "»des élèves de collège«."),
                ("vie (sprejemljivo: carrière / formation)", "»la vie professionnelle«."),
                ("qu’", "Primerjava: 800 heures de moins qu’en 1976."),
                ("où", "Čas: à l’époque où."),
                ("projets (sprejemljivo: propositions / réformes / idées …)", "»les projets de simplification«."),
                ("toutes", "»Comme toutes les langues«."),
            ], navodilo="Lisez attentivement le texte et complétez-le (un mot par espace).", poglavja=["besedisce_fr", "zaimki_fr"]),
        ],
    },
    2: {
        "A": [MAGELLAN],
        "B": [
            REP("Le mot Europe", [
                ("Quel est le mot présenté dans cet enregistrement?", "(Le mot) Europe.", "»Ce mot Europe«."),
                ("Que signifie ce mot en phénicien?", "Soir / occident / ouest.", "»Ereb qui signifie «soir», … l’occident, l’ouest«."),
                ("Qui portait ce nom dans la mythologie?", "Une (jeune) fille.", "Hči feničanskega kralja Agenorja."),
                ("Par qui a-t-elle été séduite?", "Par Zeus.", "»Zeus en tombe éperdument amoureux«."),
                ("En quoi s’est-il transformé pour la séduire?", "En taureau.", "»un magnifique taureau blanc«."),
                ("Sur quelle île l’a-t-il emmenée?", "Sur l’île de Crète.", "»jusqu’en Crète«."),
                ("Combien d’enfants ont-ils eus?", "Trois (enfants).", "Minos, Radamant in Sarpedon."),
                ("Où retrouve-t-on l’animal dans lequel le séducteur s’était transformé?", "Dans le ciel / parmi les signes du zodiaque.", "»il est devenu une constellation«."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions."),
        ],
    },
    3: [
        PIS("Lettre personnelle", "Revija za najstnike vsebuje rubriko Entre filles – entre garçons. Prebrali ste sporočilo: «Au lycée, on se moque de moi car je "
            "ressemble à un garçon! J’ai essayé de me laisser pousser les cheveux, de changer de look, mais rien n’y fait et je veux rester moi-même. Même le garçon "
            "que j’aime ne veut pas sortir avec moi, de peur qu’on le prenne pour un homo!» Margot, 17 ans. V obliki osebnega pisma dajte dekletu nasvet, kako naj "
            "pristopi k reševanju problema. Opišite izkušnjo ene od svojih znank/prijateljic s podobnimi težavami, povejte ji, da obsojate ljudi, ki sodijo človeka "
            "po zunanjem videzu, in jo opogumite, da bo lažje prenašala svoje težave.", [], "150–180", [
            "## Zgradba pisma",
            ("Kraj, datum, nagovor (»Chère Margot,«).", "Tikanje."),
            ("Nasvet.", "»Reste toi-même …«, »Tu devrais …«"),
            ("Izkušnja prijateljice.", "Passé composé in imparfait."),
            ("Obsodba sojenja po videzu.", "»Je trouve injuste que …« + subjonctif."),
            ("Spodbuda in pozdrav.", "150–180 besed."),
        ], 10),
        COMP("Dans une composition, vous traiterez le sujet proposé.", [
            "Raymond: père idéal d’une adolescente? Commentez en vous appuyant sur des exemples tirés du roman et donnez aussi votre point de vue.",
        ], "250–300", [
            "## Načrt",
            ("Uvod: Raymond, oče in prijatelj Cécile.", "Teza."),
            ("Zakaj se zdi idealen: svoboda, nežnost, razumevanje, skupno uživanje.", "Konkretni prizori."),
            ("Zakaj ni: lahkomiselnost, brez meja in vzgoje, ženske, Annina tragedija.", "Primeri iz romana."),
            ("Tvoje mnenje o dobrem očetu.", "250–300 besed."),
        ], 20, delo="Françoise Sagan: «Bonjour tristesse»"),
    ],
}
