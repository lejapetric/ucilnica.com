# Francoščina, jesenski rok 2012 (M122-261-1-1/2/3 osnovna, M122-262-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M122-261-1-4; razlage so naše.
LETO, ROK = 2012, "jesenski"
DATUM = "petek, 31. avgust 2012"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m122-261-1-1/2013100914333076/?m=1381322010", 2: "https://www.ric.si/mma/m122-261-1-2/2013100914333147/?m=1381322011", 3: "https://www.ric.si/mma/m122-261-1-3/2013100914333292/?m=1381322012"},
    "VR": {1: "https://www.ric.si/mma/m122-262-1-1/2013100914333447/?m=1381322014", 2: "https://www.ric.si/mma/m122-262-1-2/2013100914333528/?m=1381322015", 3: "https://www.ric.si/mma/m122-262-1-3/2013100914333652/?m=1381322016"},
    "ocenjevanje": "https://www.ric.si/mma/m122-261-1-4/2013100914333328/?m=1381322013",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2013100914534768",
}
TOCKE = {("OR", 1): 45, ("OR", 2): 17, ("OR", 3): 30, ("VR", 1): 45, ("VR", 2): 17, ("VR", 3): 30}

VIRI = {
    "Pierre Pelot, l’homme aux 190 livres": ("D’après: lexpress.fr, 2010", "Portret plodnega alzaškega pisatelja Pierra Pelota."),
    "Yannick Noah": ("D’après: marieclaire.fr, 2010", "Intervju z nekdanjim teniškim prvakom in pevcem Yannickom Noahom; dva odgovora sta odveč."),
    "L’éducation, avant tout!": ("D’après: Okapi Nº889", "Pripoved malijskega dečka o šoli in mikrokreditu. Besedotvorje in izbirne vrzeli."),
    "Comment lui plaire?": ("D’après: Okapi Nº899", "Bralsko pismo zaljubljene najstnice in odgovor uredništva. Glagoli v ustrezni obliki."),
    "Prêter aux plus pauvres": ("D’après: Okapi Nº889", "Pripoved malijske deklice o mikrokreditu in šolanju. Besedilo z vrzelmi (ena beseda)."),
    "Marguerite Barankitse: la chaleur du foyer": ("D’après: Francophonies du sud, Nº24", "Portret burundijske humanitarke Marguerite Barankitse in njene ustanove Maison Shalom."),
    "Abd al Malik: Qu’Allah bénisse la France!": ("Abd al Malik, «Qu’Allah bénisse la France!»", "Odlomek iz avtobiografije: otroški spomini na Kongo (Brazzaville, Pointe-Noire)."),
    "Comment dire la vérité?": ("D’après: Okapi Nº897", "Bralsko pismo najstnice, ki je ne zanimajo več znamke, in odgovor. Glagoli v ustrezni obliki."),
    "Le Bouillon": ("D’après: Sempé-Goscinny, «Le petit Nicolas»", "Odlomek o nadzorniku »Bouillonu«. Odvisni govor in sopomenke."),
    "À quoi ressemblera la ville de 2050?": ("D’après: Okapi Nº887", "Članek o mestih prihodnosti in zelenih stavbah. Besedilo z vrzelmi (ena beseda)."),
    "Offres de voyages": ("France Info, 24/8/2008", "Radijski prispevek s štirimi turističnimi ponudbami: praznik kolesa, Arc 1950, Španija in Egipt."),
    "René Caillié": ("France Info, 16/11/2008", "Radijski prispevek o raziskovalcu Renéju Cailliéju, prvem Evropejcu, ki se je vrnil iz Timbuktuja."),
}

VOYAGES = VF("Offres de voyages", [
    ("Le premier séjour permet d’assister au 5ème anniversaire de la fête du vélo.", "F", "»le dixième anniversaire de la fête du vélo«."),
    ("On y propose 11 itinéraires différents.", "V", "»onze itinéraires sont proposés«."),
    ("Il est destiné surtout aux jeunes.", "F", "»toutes les tranches d’âge peuvent participer«."),
    ("La deuxième offre propose beaucoup d’activités sportives.", "V", "Lokostrelstvo, trampolin, rafting, plezanje, tenis …"),
    ("Le prix d’une nuit est de 72 euros.", "F", "»ou alors 62 euros la nuit«."),
    ("La troisième proposition de voyage est un séjour en Italie.", "F", "»des résidences de loisirs en Espagne«."),
    ("Cette offre est valable jusqu’au 20 septembre.", "F", "Velja »à partir du 20 septembre« – od 20. septembra naprej."),
    ("La dernière offre est un séjour de quinze jours en Égypte.", "V", "»pour quinze jours en pension complète«."),
    ("Les excursions sont incluses dans le prix du séjour.", "V", "»avec toutes les visites et les excursions«."),
], navodilo="Écoutez attentivement l’enregistrement et indiquez si les affirmations suivantes sont vraies (V) ou fausses (F).")

OR = {
    1: {
        "A": [
            REP("Pierre Pelot, l’homme aux 190 livres", [
                ("Dans quelle région Pierre Pelot vit-il?", "En Alsace.", "»est né en Alsace … il y vit toujours«."),
                ("Qu’a-t-il fait en 1968?", "Il a construit sa maison.", "»une vaste maison en granit … construite en 1968«."),
                ("À qui ne veut-il pas ressembler?", "À un écrivain en chemise blanche / à un auteur typique / aux écrivains de la ville.", "»pour ne pas ressembler à un typique auteur en chemise blanche«."),
                ("Quel est son métier?", "Écrivain.", "Napisal je okoli 190 knjig."),
                ("Aime-t-il les travaux physiques?", "Oui.", "»il préfère le travail manuel«; vsako jutro cepi drva."),
                ("À quelles deux activités consacre-t-il ses soirées?", "Au cinéma et à la peinture.", "Zvečer gleda filme, nato ponoči slika v kleti."),
                ("À quel moment de la journée se consacre-t-il à son métier?", "Dans l’après-midi.", "»Ses après-midi sont consacrés à l’écriture.«"),
                ("Qui l’a motivé à ses débuts?", "(L’auteur de bandes dessinées) Hergé.", "»ce dernier l’encouragea à écrire à ses débuts«."),
                ("Comment est son bureau?", "En désordre / jamais rangé / un bric-à-brac.", "»un bric-à-brac, toujours en désordre«."),
                ("Quel est le sujet toujours présent dans ses œuvres?", "Sa terre natale / l’Alsace.", "»Il n’oublie jamais sa terre natale«."),
            ], navodilo="Lisez attentivement le texte proposé, puis répondez aux questions. Utilisez des réponses courtes."),
            REL("Yannick Noah", {
                "A": "Več kot prijetno – pogledi ljudi dajejo energijo.", "B": "Kot pevec; z ljudmi ima stik, ki ga na igrišču ni imel.",
                "C": "Prava sreča ni ne denar ne slava.", "D": "Z nostalgijo; že od otroštva je hotel postati prvak in mu je uspelo.",
                "E": "Nekdo občutljiv, malo sanjav, ki zaupa ljudem.", "F": "Vsi smo malo nestrpni do drugačnosti, ne le do barve kože.",
                "G": "Da, veliko, predvsem petero otrok.", "H": "Seveda. Na internetu najde bloge.",
                "I": "Za zapostavljene otroke iz predmestij; teniška stena je beg iz vsakdana.", "J": "Enako kot pri moškem: inteligenca.",
                "K": "Težko, a ne nemogoče; najsrečnejši je, ko ga nihče ne pozna.",
            }, [
                ("Dites, qui est Yannick Noah?", "E", "Opis samega sebe: »Quelqu’un de sensible«."),
                ("Le tennis, le livre, le chant, la famille… Y a-t-il beaucoup d’amour dans votre vie?", "G", "»Oui, il y en a beaucoup«."),
                ("Pour qui avez-vous créé l’association Fête le mur?", "I", "»pour les gosses des cités«."),
                ("… vous parlez du racisme. Vous le ressentez?", "F", "»On est tous un peu intolérant«."),
                ("Pour vous, la vie est plus belle en champion ou en chanteur?", "B", "»Comme interprète, bien sûr.«"),
                ("Quel regard portez-vous aujourd’hui sur votre carrière sportive?", "D", "»Je m’en souviens avec beaucoup de nostalgie.«"),
                ("Quel est pour vous le sens véritable de la vie?", "C", "»le vrai bonheur ce n’est ni l’argent ni la gloire«."),
                ("Avoir tant de succès, c’est gênant ou agréable?", "A", "»C’est même plus que ravissant.«"),
                ("Pourriez-vous redevenir anonyme?", "K", "»Ce serait difficile, mais pas impossible.« Odveč sta H in J."),
            ], navodilo="Reliez les questions (marquées par des chiffres) aux réponses (marquées par des lettres). Attention: il y a plus de réponses que de questions."),
        ],
        "B": [
            MOT("L’éducation, avant tout!", [
                ("étudier", "études", "Samostalnik v množini za svojilnim pridevnikom: dans ses études."),
                ("sérieux", "sérieusement", "Prislov ob glagolu »étudie«."),
            ], navodilo="1.1 Complétez les espaces vides par le terme convenable tiré de la même famille de mots que le mot en italique.", poglavja=["besedisce_fr"]),
            TLC("L’éducation, avant tout!", [
                (["ses", "leurs", "nos"], "A", "Svojilni pridevnik za eno mater (une mère) in več otrok: ses enfants."),
                (["la", "lui", "me"], "B", "»raconter à quelqu’un« – posredni predmet: je lui raconte."),
                (["qui", "que", "dont"], "B", "Poudarjanje predmeta: c’est le football que je préfère."),
                (["ø", "un", "le"], "A", "Poklic po glagolu être je brez člena: être footballeur."),
                (["de", "à", "pour"], "C", "Namen: travailler pour nous payer l’école."),
                (["toute", "tout", "tous"], "B", "Nevtralni zaimek kot osebek: tout est prévu."),
                (["révisé", "révision", "réviser"], "C", "»faire + nedoločnik«: nous fasse réviser."),
                (["alors", "mais", "car"], "C", "Vzrok: car on fait des expériences."),
            ], navodilo="1.2 Lisez attentivement le texte et cochez la bonne réponse.", poglavja=["zaimki_fr", "besedisce_fr"]),
            MOT("Comment lui plaire?", [
                ("savoir", "sais", "Sedanjik, 1. oseba ednine."),
                ("Se mettre", "Mets-toi", "Trdilni velelnik povratnega glagola: zaimek za glagolom (toi)."),
                ("risquer", "risques (sprejemljivo: risqueras)", "Po »si« + sedanjik v glavnem stavku sedanjik ali futur."),
                ("faire", "fais", "Velelnik 2. osebe ednine (vzporedno z »va admirer«)."),
                ("plaire", "plaît", "Sedanjik, 3. oseba ednine (osebek »qu’est-ce qui«)."),
                ("pouvoir", "pourras", "Po »quand tu auras répondu« (futur antérieur) futur."),
                ("servir", "sert (sprejemljivo: servira)", "Splošna resnica: »rien ne sert de …«."),
                ("ne pas tenir", "ne tient pas", "Sedanjik; osebek »ça«."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses.", poglavja=["sedanjik_fr", "prihodnjik_pogojnik_fr"]),
            TL("Prêter aux plus pauvres", [
                ("pour (sprejemljivo: afin)", "Namen: »pour que / afin que« + subjonctif (que je puisse)."),
                ("Chez", "»Chez moi« – pri nas doma."),
                ("de", "Po »beaucoup«: beaucoup de cousins."),
                ("depuis", "Trajanje do danes: depuis l’âge de 6 ans."),
                ("d’", "»contente de + nedoločnik«."),
                ("que", "Primerjava: meilleure que la sienne."),
                ("me", "Povratni glagol: je vais me marier."),
                ("que", "Predmet oziralnega stavka: les présentatrices que je regarde."),
            ], navodilo="Lisez attentivement le texte et complétez-le (un mot par espace).", poglavja=["zaimki_fr", "besedisce_fr"]),
        ],
    },
    2: {
        "A": [VOYAGES],
        "B": [
            REP("René Caillié", [
                ("Le père de René Caillié est", ["boulanger.", "cordonnier.", "soldat."], "A", "»Ce fils de boulanger«; čevljar je bil njegov mojster."),
                ("Il découvre sa passion en", ["écoutant les récits de son oncle.", "lisant un livre.", "voyant un tableau."], "B", "»le livre de Daniel Defoe Robinson Crusoé lui tombe entre les mains«."),
                ("Pour réaliser sa passion, il doit persuader", ["ses parents.", "son oncle.", "sa tante."], "B", "»Après avoir convaincu son oncle«; starša sta umrla."),
                ("Quand il part pour l’Afrique, il a", ["16 ans.", "18 ans.", "26 ans."], "A", "»Il a tout juste seize ans.«"),
                ("En Afrique, il se sent", ["bien.", "mal.", "en danger."], "A", "»Immédiatement, l’Afrique le fascine«."),
                ("La ville de Tombouctou a été fondée vers le", ["Xème siècle.", "XIème siècle.", "XIIème siècle."], "B", "»fondée vers le XIème siècle«."),
                ("Combien de temps reste-t-il dans cette ville?", "Deux semaines / quatorze jours.", "»Il reste quatorze jours«."),
                ("À quel âge meurt-il?", "À 38 ans.", "»avant de se taire à jamais à l’âge de 38 ans«."),
            ], navodilo="Écoutez attentivement l’enregistrement et cochez la bonne réponse ou répondez aux questions."),
        ],
    },
    3: [
        PIS("Lettre personnelle", "Récemment, vous avez rencontré un(e) ami(e) que vous n’aviez pas vu(e) depuis longtemps. Vous écrivez une lettre à votre "
            "correspondant(e) français(e). Vous mentionnerez l’endroit où vous l’avez rencontré(e). Vous le (la) présenterez et le (la) décrirez. Vous expliquerez "
            "enfin ce qui vous a frappé(e) chez cet(te) ami(e) après tout ce temps.", [], "100–120", [
            "## Zgradba pisma",
            ("Kraj, datum, nagovor.", "»Cher Paul, / Chère Manon,«"),
            ("Kje sta se srečala.", "Passé composé: »Samedi, j’ai rencontré … au centre commercial.«"),
            ("Predstavitev in opis prijatelja.", "»C’est un ami d’école primaire; il est grand, …«"),
            ("Kaj te je presenetilo, pozdrav.", "»Ce qui m’a frappé(e), c’est qu’il a tellement changé!« 100–120 besed."),
        ], 10),
        COMP("Dans une composition, vous traiterez un des deux sujets proposés.", [
            "Que représente le sport pour vous?",
            "Passer sa journée dans la nature ou dans un centre commercial, les deux peuvent avoir leurs bons et leurs mauvais côtés.",
        ], "220–250", [
            "## Načrt za drugo temo (narava ali nakupovalno središče)",
            ("Uvod: kako mladi preživljajo prosti čas.", "Postavi vprašanje."),
            ("Narava: zdravje, mir, gibanje; a vreme, oddaljenost.", "Primeri."),
            ("Nakupovalno središče: druženje, zabava, dostopnost; a potrošništvo, hrup, zaprt prostor.", "»En revanche, …«"),
            ("Sklep: lastno stališče.", "220–250 besed."),
            "Pri prvi temi opiši, kateri šport (ne) goji, kaj ti prinaša (zdravje, prijatelji, disciplina) in kakšno vlogo ima v tvojem življenju.",
        ], 20),
    ],
}

VR = {
    1: {
        "A": [
            VF("Marguerite Barankitse: la chaleur du foyer", [
                ("Le texte parle d’une femme qui, dans son pays, lutte pour les droits des enfants.", "V", "Ustanovila je Maison Shalom za sirote v Burundiju."),
                ("Très petite, Maggy a perdu ses deux parents.", "F", "»Orpheline de père à 6 ans«; mati je umrla šele leta 1989."),
                ("De par son caractère, elle ressemble beaucoup à sa mère.", "V", "»a hérité du sens de l’humour … et du grand cœur de sa mère«."),
                ("Le 24 octobre 1993 a été un tournant dans la vie de Maggy.", "V", "»Depuis ce 24 octobre 1993, la mama nationale a trouvé sa vocation.«"),
                ("Maggy élève des enfants d’ethnies différentes.", "V", "»quatre Hutus et trois Tutsis«."),
                ("Ses compatriotes trouvent cela bien.", "F", "»Une aberration pour ses compatriotes qui la traitent de folle.«"),
                ("Au départ, Maggy était professeur.", "V", "»Son diplôme en poche, la jeune prof …«"),
                ("Elle a perdu son poste parce qu’elle n’avait pas le diplôme requis.", "F", "Odpustili so jo, ker se je uprla diskriminaciji."),
                ("Grâce à des fonds internationaux, Maggy finance aujourd’hui des maisons pour les enfants dans le besoin.", "V", "»l’aide internationale soutient la plupart de ses projets«."),
                ("Maggy a reçu plusieurs prix de la part du gouvernement burundais.", "F", "»son pays ne lui a décerné aucune distinction«."),
            ], navodilo="Lisez attentivement le texte et indiquez si les informations suivantes sont vraies (V) ou fausses (F)."),
            REP("Abd al Malik: Qu’Allah bénisse la France!", [
                ("Le titre qui résumerait le mieux cet extrait serait", ["Mes souvenirs d’enfance.", "Ma vie en France.", "Mes deux frères."], "A", "Odlomek niza spomine na otroštvo v Kongu."),
                ("Le premier souvenir du narrateur est lié", ["à son retour en France.", "à une promenade à Pointe-Noire.", "à la naissance de son frère."], "C", "»Je suis né à l’âge de trois ans« – na dan, ko se je rodil brat Fayette."),
                ("Le narrateur est", ["le cadet de la famille.", "l’aîné des enfants.", "le deuxième enfant de la famille."], "C", "Arnaud je tri leta starejši, Fayette mlajši."),
                ("La famille retourne au Congo à cause", ["du travail du père.", "de la scolarisation des enfants.", "de la mort des grands-parents maternels."], "A", "Oče je bil »rappelé au pays pour y exercer de hautes fonctions«."),
                ("Le narrateur se souvient du temps passé à Brazzaville avec", ["tristesse.", "colère.", "nostalgie."], "C", "»le souvenir de ces moments magiques«."),
                ("Lors des coupures d’électricité, les adultes", ["s’énervent.", "gardent leur calme.", "vont se coucher."], "B", "»tandis que les adultes s’organisaient dans le calme«."),
                ("Lors d’une balade, à Pointe-Noire, le frère du narrateur", ["a ramassé un poisson au bord de la mer.", "a attrapé un poisson dans la mer.", "a reçu un poisson de sa tante."], "A", "»Arnaud y avait trouvé un poisson échoué«."),
                ("Pour le narrateur, son séjour en Afrique", ["a été un grand enrichissement personnel.", "ne lui a rien apporté.", "l’a traumatisé."], "A", "»je me suis construit, tout petit, dans une stabilité affective«."),
                ("Dites à qui / à quoi se rapporte le pronom «en» dans la phrase «et en ramenait bougies, allumettes ou briquet» (ligne 28)", "De la cuisine.", "»traversait … l’appartement jusqu’à la cuisine et en ramenait« – en = iz kuhinje."),
            ], navodilo="2.1 Cochez la bonne réponse. 2.2 Répondez à la question conformément à la consigne."),
        ],
        "B": [
            MOT("Comment dire la vérité?", [
                ("se mettre", "se mette", "Po »avoir peur que« subjonctif."),
                ("dépendre", "dépend", "Sedanjik; osebek »tout«."),
                ("ne pas être passionné", "n’es pas passionnée", "Sedanjik; deležnik se ujema z naslovljeno Julie."),
                ("offrir", "offre (sprejemljivo: offrira)", "»au moment où« + sedanjik."),
                ("intéresser", "intéressent", "Osebek »d’autres sujets« (množina)."),
                ("permettre", "permettra", "Vzporedno z »Cela le détendra«: futur."),
                ("admirer", "admirer", "Po »prête à« nedoločnik."),
                ("toucher", "touchera", "Napoved v prihodnosti."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses.", poglavja=["sedanjik_fr", "subjonctif_fr", "prihodnjik_pogojnik_fr"]),
            TR("Le Bouillon", [
                ("Il nous a dit: «Votre maîtresse est tombée malade.»", "Il nous a dit (1) ______", "que notre maîtresse était tombée malade", "Passé composé → plus-que-parfait; votre → notre."),
                ("Puis, il a ajouté: «Je ne peux pas rester avec vous.»", "Puis, il a ajouté (2) ______", "qu’il ne pouvait pas rester avec nous", "Présent → imparfait; je → il, vous → nous."),
                ("Alors, il nous a dit: «Regardez-moi dans les yeux»", "Alors, il nous a dit (3) ______", "de le regarder dans les yeux", "Velelnik → de + nedoločnik; moi → le."),
                ("Il a demandé: «Promettez-moi d’être sages.»", "Il a demandé (4) ______", "de lui promettre d’être sages", "Velelnik → de + nedoločnik; moi → lui."),
                ("Il a demandé à Agnan: «Tu vas t’asseoir à la place de la maîtresse.»", "Il a demandé à Agnan (5) ______", "qu’il allait s’asseoir à la place de la maîtresse", "Futur proche v sedanjiku → aller v imparfaitu; tu → il."),
                ("Enfin, il a ajouté: «Je viendrai vous voir de temps en temps.»", "Enfin, il a ajouté (6) ______", "qu’il viendrait nous voir de temps en temps", "Futur → conditionnel (futur v preteklosti); vous → nous."),
            ], navodilo="2.1 Lisez attentivement ce texte, puis transformez le discours direct en discours indirect.", poglavja=["zaimki_fr", "prihodnjik_pogojnik_fr", "imparfait_fr"]),
            MOT("Le Bouillon", [
                ("sinonim: rire, plaisanter", "rigoler", "»avec lui, il ne faut pas rigoler«."),
                ("sinonim: (le) préféré", "(le) chouchou", "»c’est aussi le chouchou de la maîtresse«."),
            ], navodilo="2.2 Trouvez dans le texte les synonymes des expressions ou des mots suivants.", poglavja=["besedisce_fr"]),
            TL("À quoi ressemblera la ville de 2050?", [
                ("habitants", "»6,8 milliards d’habitants sur Terre«."),
                ("en", "»vivre en ville«."),
                ("que", "Predmet oziralnega stavka: la difficulté que l’on devra régler."),
                ("nourriture (sprejemljivo: vivres)", "Obdelovalna zemlja za hrano."),
                ("solutions", "»trouver des solutions« – ko zmanjkuje goriva."),
                ("gaz (sprejemljivo: problème)", "CO2 je toplogredni plin."),
                ("contre", "»lutter contre la pollution«."),
                ("élevée (sprejemljivo: haute)", "»une température trop élevée«."),
                ("bonne (sprejemljivo: excellente, meilleure, certaine)", "Rastline izboljšajo izolacijo."),
                ("une", "»une quarantaine de« – približno štirideset."),
            ], navodilo="Lisez attentivement le texte et complétez-le (un mot par espace).", poglavja=["besedisce_fr", "cleni_fr"]),
        ],
    },
    2: {
        "A": [VOYAGES],
        "B": [
            REP("René Caillié", [
                ("Quelle est la profession du père de René Caillié?", "Boulanger.", "»Ce fils de boulanger«."),
                ("Comment René découvre-t-il sa passion?", "En lisant un livre / le livre de Daniel Defoe / Robinson Crusoé.", "»le livre de Daniel Defoe Robinson Crusoé lui tombe entre les mains«."),
                ("Qui doit-il persuader pour réaliser sa passion?", "Son oncle.", "»Après avoir convaincu son oncle«."),
                ("Quel âge a-t-il quand il part pour l’Afrique?", "16 ans.", "»Il a tout juste seize ans.«"),
                ("Se sent-il bien en Afrique?", "Oui.", "»Immédiatement, l’Afrique le fascine«."),
                ("Vers quel siècle la ville de Tombouctou a-t-elle été fondée?", "Vers le XIème siècle.", "»fondée vers le XIème siècle«."),
                ("Combien de temps reste-t-il dans cette ville?", "Deux semaines / 14 jours.", "»Il reste quatorze jours«."),
                ("À quel âge meurt-il?", "À 38 ans.", "»à l’âge de 38 ans«."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions."),
        ],
    },
    3: [
        PIS("Lettre personnelle", "Revija za najstnike vsebuje rubriko Entre filles – entre garçons. Prebrali ste sporočilo: «Ma mère me fait faire des régimes "
            "sans arrêt, pourtant je ne suis pas grosse (peut-être un peu ronde). J’ai l’impression qu’elle ne m’aime pas comme je suis et je voudrais lui faire "
            "comprendre que les régimes me fatiguent!» Éléonore, 16 ans. V obliki osebnega pisma svetujte dekletu, kako naj pristopi k reševanju problema. "
            "Opišite izkušnjo ene od svojih znank/prijateljic s podobnimi težavami, izrazite svoje mnenje in jo opogumite, da bo lažje prenašala svoje težave.", [], "150–180", [
            "## Zgradba pisma",
            ("Kraj, datum, nagovor (»Chère Éléonore,«).", "Tikanje."),
            ("Nasvet.", "»Tu devrais parler calmement à ta mère …«"),
            ("Izkušnja prijateljice.", "Passé composé in imparfait."),
            ("Mnenje in spodbuda, pozdrav.", "»Il faut que tu t’acceptes comme tu es.« + subjonctif. 150–180 besed."),
        ], 10),
        COMP("Dans une composition, vous traiterez le sujet proposé.", [
            "«Anne, Anne! Je répète ce nom très bas et très longtemps dans le noir. Quelque chose monte alors en moi que j’accueille par son nom, les yeux fermés: "
            "Bonjour Tristesse.» Cécile, adolescente insouciante, connaît à présent un sentiment nouveau: la tristesse. Commentez ce fait en vous appuyant sur des "
            "exemples tirés du roman tout en donnant votre point de vue sur cette héroïne.",
        ], "250–300", [
            "## Načrt",
            ("Uvod: zadnje vrstice romana in naslov.", "Teza: brezskrbnost se konča z žalostjo."),
            ("Cécile pred tem: poletje, Cyril, svoboda z očetom.", "Konkretni prizori."),
            ("Kako nastane žalost: njen načrt, Annina smrt, krivda.", "Primeri iz romana."),
            ("Tvoje mnenje o Cécile: odgovornost, odraščanje.", "250–300 besed."),
        ], 20, delo="Françoise Sagan: «Bonjour tristesse»"),
    ],
}
