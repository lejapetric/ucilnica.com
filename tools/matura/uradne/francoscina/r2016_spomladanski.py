# Francoščina, spomladanski rok 2016 (M161-261-1-1/2/3 osnovna, M161-262-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M161-261-1-4; razlage so naše.
LETO, ROK = 2016, "spomladanski"
DATUM = "ponedeljek, 13. junij 2016"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m161-261-1-1/2016101211581997/?m=1476266242", 2: "https://www.ric.si/mma/m161-261-1-2/2016101211582073/?m=1476266243", 3: "https://www.ric.si/mma/m161-261-1-3/2016101211582173/?m=1476266244"},
    "VR": {1: "https://www.ric.si/mma/m161-262-1-1/2016101211582541/?m=1476266247", 2: "https://www.ric.si/mma/m161-262-1-2/2016101211582637/?m=1476266249", 3: "https://www.ric.si/mma/m161-262-1-3/2016101211582703/?m=1476266250"},
    "ocenjevanje": "https://www.ric.si/mma/m161-261-1-4/2016101211582345/?m=1476266245",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2016101309152772",
}
TOCKE = {("OR", 1): 46, ("OR", 2): 18, ("OR", 3): 35, ("VR", 1): 46, ("VR", 2): 18, ("VR", 3): 35}

VIRI = {
    "Cédric Klapisch: Une jeunesse sans frontière": ("D’après: Le français dans le monde, Nº392", "Portret režiserja Cédrica Klapischa in njegovega filma »L’Auberge espagnole«."),
    "Kate Winslet: «J’essaye toujours d’être parfaite.»": ("D’après: femmeactuelle.fr, 2014", "Intervju z igralko Kate Winslet o materinstvu, družini in vlogah; dva odgovora sta odveč."),
    "Le roi d’Espagne abdique": ("D’après: 1jour1actu.com, 2014", "Članek o odstopu španskega kralja Juana Carlosa. Besedotvorje in izbirne vrzeli."),
    "Je n’arrive pas à dormir seule": ("D’après: Okapi Nº971", "Bralsko pismo dekleta, ki ne more spati samo, in odgovor. Glagoli v ustrezni obliki."),
    "Le trafic de drogue est une économie de survie": ("D’après: Okapi Nº966", "Intervju o preprodaji drog v Franciji. Besedilo z vrzelmi (ena beseda)."),
    "L’été slovène": ("Clément Bénech, «L’été slovène»", "Odlomek iz romana: francoski par ima nesrečo pred Ljubljano in prespi pri gostiteljici Sari."),
    "Réhabilitons l’auto-stop": ("D’après: Courrier international, Nº1239", "Kolumna o izginjanju avtoštoparjev in avtorjevih izkušnjah s štopanjem."),
    "Vacances du futur: sous l’eau!": ("D’après: 1jour1actu.com, 2013", "Članek o podvodnih hotelih. Glagoli v ustrezni obliki."),
    "Avez-vous déjà entendu parler d’un alligator blanc?": ("D’après: 1jour1actu.com, 2014", "Članek o albinskih aligatorjih v pariškem akvariju. Urejanje besed v stavke in besedotvorje."),
    "Athlétisme: un record, ça change une vie!": ("D’après: 1jour1actu.com, 2014", "Članek o svetovnem rekordu Renauda Lavillenieja. Besedilo z vrzelmi (ena beseda)."),
    "L’agneau": ("France Info, 16/4/2014", "Kulinarični radijski prispevek o jagnjetini: izvor, krača, ragu in kotleti."),
    "La girafe Zarafa": ("France Info, 12/2/2014", "Radijski prispevek o žirafi, ki jo je egiptovski paša podaril kralju Karlu X."),
}

AGNEAU = VF("L’agneau", [
    ("Cette émission est consacrée à la viande de porc.", "F", "Govori o jagnjetini (»l’agneau«)."),
    ("Seules deux régions françaises sont réputées pour cette viande.", "F", "»on compte une quinzaine de Label rouge«."),
    ("Pour la recette du gigot, le morceau de viande doit être sorti du frigidaire juste avant de commencer le plat.", "F", "»une bonne heure et demie avant de la cuire«."),
    ("La température du four doit rester la même tout au long de la cuisson.", "F", "Najprej 240 stopinj, nato 200."),
    ("Le cuisinier recommande d’ajouter des oignons au gigot.", "F", "Priporoča česen poleg mesa."),
    ("Pour préparer la recette du navarin primeur, il faut de la viande et des légumes.", "V", "»un ragoût d’agneau avec des navets, des carottes, des oignons nouveaux«."),
    ("Le morceau de viande recommandé pour ce plat est à moins de 10 euros.", "V", "»aux alentours de 8–9 euros le kilo«."),
    ("Au début de la recette, il faut cuisiner séparément la viande et les légumes.", "V", "»on va les cuire à part … on réunit tout le monde dans la même cocotte«."),
    ("La dernière recette proposée par le cuisinier est réalisée rapidement.", "V", "»Si vous êtes pressés … les côtes d’agneau«."),
    ("Une seule de ces recettes est disponible sur le site de cette radio.", "V", "»Vous retrouverez la recette du navarin sur notre site«."),
], navodilo="Écoutez attentivement l’enregistrement et indiquez si les affirmations suivantes sont vraies (V) ou fausses (F).")

OR = {
    1: {
        "A": [
            REP("Cédric Klapisch: Une jeunesse sans frontière", [
                ("Qui est Cédric Klapisch?", "Un réalisateur. / Un cinéaste (français).", "»écrit le cinéaste dans le Huffington Post«."),
                ("Quelles sont les personnes qui lui ont fait découvrir la colocation des étudiants étrangers?", "Sa grande sœur et sa petite amie.", "Obe sta bili študentki Erasmus v Barceloni."),
                ("Où a-t-il appris le septième art?", "À (l’Université de) New York. / Aux États-Unis.", "»deux années d’études à l’Université de New York pour y apprendre le cinéma«."),
                ("Qu’étudie le personnage principal du film L’Auberge espagnole?", "L’économie.", "»terminer ses études d’économie à Barcelone«."),
                ("À qui le personnage principal ressemble-t-il?", "À Cédric Klapisch. / Au réalisateur.", "»Le personnage de Xavier, c’est un peu lui.«"),
                ("Comment Loïk Dury définit-il ses liens avec Cédric Klapisch?", "Comme une vraie complicité. / Ils sont très complices.", "»Notre complicité est exceptionnelle.«"),
                ("Comment Cédric Klapisch se sent-il depuis qu’il est célèbre?", "Il est (se sent) mieux dans sa peau.", "»Je suis mieux dans ma peau.«"),
                ("Quel est le prénom du personnage principal des films L’Auberge espagnole, Les Poupées russes et Casse-tête chinois?", "Xavier.", "Igra ga Romain Duris."),
                ("Combien de suites le film L’Auberge espagnole a-t-il?", "Deux.", "»Les Poupées russes« in »Casse-tête chinois«."),
                ("Comment le compositeur Loïk Dury évalue-t-il les œuvres de Cédric Klapisch?", "Elles sont plus profondes qu’on ne le pense.", "»ses films sont plus profonds qu’on ne le pense«."),
            ], navodilo="Lisez attentivement le texte, puis répondez aux questions."),
            REL("Kate Winslet: «J’essaye toujours d’être parfaite.»", {
                "A": "Pred izbiro je mamo klicala večkrat na dan; ta je novico sprejela in šla na vrt.", "B": "Zelo vpletena v življenje otrok; posesivna.",
                "C": "Pri petih letih je igrala Devico Marijo v šolskih jaslicah.", "D": "Mama ji ni nič prepovedovala; starša sta zgled.",
                "E": "Trije otroci so njeno življenje; to je uporabila za lik Adèle.", "F": "Vloga, drugačna od prejšnjih.",
                "G": "Pomembno je ločiti delo in dom.", "H": "Kampiranje na otokih Scilly in nevihta.",
                "I": "Adèle je dobra mati, ki je sina vzgojila sama.", "J": "Igranje je v genih družine Winslet.",
                "K": "Zelo pazi na čistočo in red.", "L": "Starša sta delila hipijevske vrednote; festivali.",
            }, [
                ("En quoi votre vie de maman vous a aidée à nourrir votre personnage dans le nouveau film?", "E", "»J’ai puisé dans cette réalité pour donner du corps à Adèle«."),
                ("Quel genre de maman êtes-vous au quotidien?", "B", "»Je suis très impliquée dans la vie de mes enfants.«"),
                ("Comment faites-vous pour concilier maternité et carrière?", "G", "»il est important de bien compartimenter«."),
                ("Êtes-vous aussi désorganisée que votre personnage dans le film?", "K", "»je suis très à cheval sur la propreté et le rangement«."),
                ("Quelle influence votre mère a-t-elle eue sur vous?", "D", "»Elle ne m’a imposé aucun interdit.«"),
                ("Comment a-t-elle réagi quand vous avez décroché le rôle mythique de Rose dans Titanic?", "A", "»Fantastique! Mais je vais te rappeler …«"),
                ("Vous avez été élevée dans une famille très bohème…", "L", "»Mes parents partageaient les valeurs de la communauté hippie«."),
                ("Vous êtes issue d’une lignée d’acteurs. Ça vous semblait naturel de suivre cette voie?", "J", "»inscrite dans le patrimoine génétique des Winslet«."),
                ("Vous souvenez-vous de votre tout premier rôle?", "C", "»J’incarnais la Vierge Marie dans la crèche vivante«."),
                ("Le titre du film fait référence aux vacances. Quel est votre meilleur souvenir estival?", "H", "»un mois inoubliable … dans un camping«. Odveč sta F in I."),
            ], navodilo="Reliez les questions (marquées par des chiffres) aux réponses (marquées par des lettres). Attention: il y a plus de réponses que de questions."),
        ],
        "B": [
            MOT("Le roi d’Espagne abdique", [
                ("décider", "décision", "»cette décision«: samostalnik ž. sp."),
                ("roi", "royale", "Pridevnik ob »la famille« (ž. sp.)."),
                ("suite", "suivre", "»pour suivre ses études«: nedoločnik."),
            ], navodilo="1.1 Complétez les espaces vides par le terme convenable tiré de la même famille de mots que le mot en italique.", poglavja=["besedisce_fr"]),
            TLC("Le roi d’Espagne abdique", [
                (["différemment", "différent", "différente"], "A", "Prislov ob glagolu »gouverner«."),
                (["que", "dont", "qui"], "C", "Osebek odvisnega stavka: des élections qui permettent."),
                (["de", "avec", "par"], "C", "Vršilec ob trpniku: touchés par la crise."),
                (["les", "lui", "leur"], "B", "»pardonner à quelqu’un«: lui (kralju)."),
                (["à", "pour", "de"], "A", "»céder le trône à son fils«."),
            ], navodilo="1.2 Lisez la suite du texte et cochez la bonne réponse.", poglavja=["zaimki_fr", "besedisce_fr"]),
            MOT("Je n’arrive pas à dormir seule", [
                ("devoir", "doivent", "Domneva v sedanjiku; osebek »tes angoisses«."),
                ("Se rassurer", "Rassure-toi", "Velelnik povratnega glagola."),
                ("régner", "règne", "Sedanjik, 3. oseba ednine."),
                ("s’abandonner", "s’abandonnant", "Gerondif: en s’abandonnant."),
                ("faire", "fais", "Velelnik 2. osebe ednine (nasvet)."),
                ("persister", "persiste", "Po »si« sedanjik."),
                ("savoir", "saura", "Prihodnjik: »Il saura certainement t’aider.«"),
                ("pouvoir", "pourra (sprejemljivo: pourrait / peut)", "Prihodnjik, vzporedno s »saura«."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses.", poglavja=["sedanjik_fr", "prihodnjik_pogojnik_fr"]),
            TL("Le trafic de drogue est une économie de survie", [
                ("contre", "»lutter contre«."),
                ("le", "»On le déplace« (le trafic)."),
                ("aux", "»donner aux policiers« (à + les)."),
                ("cela (sprejemljivo: ça / tout)", "»cela coûte très cher«."),
                ("sur", "Delež: trois Français sur dix."),
                ("le", "Presežnik: le pays européen le plus sévère."),
                ("dans", "»dans toutes les classes sociales«."),
                ("la (sprejemljivo: une)", "»la majorité des trafiquants«."),
                ("de", "»essayer de + nedoločnik«."),
                ("eux (sprejemljivo: cela / ça)", "Poudarjeni zaimek po predlogu: pour eux."),
            ], navodilo="Lisez attentivement le texte et complétez-le (un mot par espace).", poglavja=["zaimki_fr", "cleni_fr"]),
        ],
    },
    2: {
        "A": [AGNEAU],
        "B": [
            REP("La girafe Zarafa", [
                ("À quel roi de France la girafe, dont il est question dans cet enregistrement, a-t-elle été offerte?", "Au roi Charles X.", "»d’offrir un cadeau au roi de France Charles X«."),
                ("Les vaches et les deux antilopes sur le bateau ont été offertes au roi de France par", ["le pacha d’Égypte.", "le consul de France en Égypte.", "les habitants."], "B",
                 "»cadeau offert au roi Charles X par le Consul général de France en Égypte«."),
                ("Le bateau sur lequel se trouvait la girafe était à destination du port de", ["Marseille.", "Paris.", "La Rochelle."], "A", "»cet étrange équipage débarque à Marseille«."),
                ("Le transport organisé par Étienne Geoffrey Saint-Hilaire était à destination de", ["Marseille.", "Paris.", "La Rochelle."], "B", "»le moment du départ pour Paris a sonné«."),
                ("La girafe mesurait", ["3,60 m.", "3,70 m.", "3,90 m."], "B", "»Zarafa, haute de 3m70«."),
                ("Le roi de France a reçu son cadeau au mois de", ["mai.", "juin.", "juillet."], "B", "»Le samedi 30 juin 1827, Zarafa entre enfin dans la capitale.« Maja je odšla iz Marseilla."),
                ("La girafe est morte en", ["1827.", "1845.", "1847."], "B", "»Morte en 1845«."),
                ("Aujourd’hui, on peut voir cette girafe", ["à la Ménagerie royale.", "au Jardin des plantes.", "dans un muséum d’histoire naturelle."], "C",
                 "»visible au Muséum d’histoire naturelle de La Rochelle«."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions suivantes ou cochez la bonne réponse."),
        ],
    },
    3: [
        PIS("Lettre personnelle", "Votre correspondant(e) français(e) vous a informé(e) qu’il/elle envisage de passer une semaine en Slovénie, qu’il/elle visitera "
            "pour la première fois. Vous lui écrivez une lettre dans laquelle vous exprimez votre joie en apprenant sa décision, vous lui donnez des conseils "
            "concernant l’hébergement, les plats traditionnels et les visites intéressantes à faire en Slovénie.", [], "120–150", [
            "## Zgradba pisma",
            ("Kraj, datum, nagovor.", "»Cher Luc, / Chère Claire,«"),
            ("Veselje ob novici.", "»Je suis ravi(e) d’apprendre que …«"),
            ("Nasvet za prenočišče.", "»Tu pourrais dormir chez moi / dans une auberge de jeunesse …«"),
            ("Tradicionalne jedi.", "Potica, štruklji, kranjska klobasa …"),
            ("Ogledi in pozdrav.", "Ljubljana, Bled, Postojnska jama …; 120–150 besed."),
        ], 15),
        COMP("Dans une composition, vous traiterez un des deux sujets proposés.", [
            "Le bénévolat est très présent dans notre société. Quelles sont les actions bénévoles qui vous semblent être très utiles (choisissez-en deux) et justifiez votre choix.",
            "Les réseaux sociaux sont une menace pour la vie privée des utilisateurs. Commentez cette affirmation.",
        ], "220–250", [
            "## Načrt za drugo temo (družbena omrežja)",
            ("Uvod: vsi smo na omrežjih.", "Postavi vprašanje."),
            ("Nevarnosti: osebni podatki, fotografije, oglaševalci, nadlegovanje.", "Primeri."),
            ("Kako se zaščititi: nastavitve zasebnosti, previdnost.", "»Cependant, …«"),
            ("Sklep: lastno stališče.", "220–250 besed."),
            "Pri prvi temi izberi dve prostovoljski dejavnosti (npr. pomoč starejšim, zavetišče za živali) in utemelji njuno korist.",
        ], 20),
    ],
}

VR = {
    1: {
        "A": [
            REP("L’été slovène", [
                ("Le narrateur et Éléna sont venus en Slovénie", ["pour s’y installer.", "pour rendre visite à Sara.", "pour y passer leurs vacances d’été."], "C",
                 "Sara so našli na omrežju za brezplačno prenočevanje »des estivants tels que nous«."),
                ("En roulant vers Ljubljana, ils sont rentrés", ["dans une autre voiture.", "dans le terre-plein central.", "dans un poteau de signalisation."], "B",
                 "Mimo droga sta zgrešila; »notre brave Twingo alla frapper … le terre-plein central«."),
                ("Après l’accident, Éléna", ["était stressée.", "avait sommeil.", "était décontractée."], "A", "Ima zaprt obraz, ga zavrne in na koncu bruhne v jok."),
                ("La Twingo dont se servaient le narrateur et Éléna", ["était leur propre voiture.", "était une voiture de location.", "était la voiture du dépanneur."], "B",
                 "»Appelez la société de location«."),
                ("Pour continuer leur voyage, le narrateur et Éléna", ["ont appelé un ami pour les aider.", "ont fait de l’auto-stop.", "ont appelé un taxi."], "C",
                 "»Le taxi nous a déposés dans la rue Miklošičeva«."),
                ("Sara les a accueillis de manière", ["impolie.", "réservée.", "enthousiaste."], "B", "Brez poljubov: »étreints brièvement … sans nous regarder«."),
                ("Sara", ["avait l’habitude de louer une de ses chambres à des touristes.", "louait occasionnellement une de ses chambres à des touristes.", "n’avait jusqu’alors jamais loué de chambres à des touristes."], "C",
                 "»Nous étions les premiers inconnus qu’elle recevait.«"),
                ("Le narrateur et Éléna", ["vont être logés gratuitement chez Sara.", "n’ont pas l’intention de passer la nuit chez Sara.", "ont payé leur hébergement sur (un site) Internet."], "A",
                 "»un réseau qui proposait d’accueillir gratuitement des estivants«."),
                ("Dans la phrase «On nous ouvrit.» (ligne 34), on renvoie à", "Sara", "Pozvonila sta pri Kumer; vrata jima odpre Sara."),
                ("Trouvez dans le texte l’équivalent de «Progressivement, elles disparurent».", "Peu à peu, elles s’effacèrent.", "15. vrstica."),
            ], navodilo="Lisez attentivement le texte et cochez la bonne réponse ou répondez aux questions conformément aux consignes."),
            CPL("Réhabilitons l’auto-stop", [
                ("En parcourant la France en voiture, l’auteur de l’article s’aperçoit que les autostoppeurs ……", "ont disparu / disparaissent / n’existent plus", "»on n’en voit plus un seul«."),
                ("Cela s’explique par le fait que les transports aériens ……", "ne sont pas chers / ne coûtent pas cher / sont bon marché / coûtent peu", "Nizkocenovne letalske družbe."),
                ("… et que beaucoup de gens possèdent une voiture. Par ailleurs, le phénomène du …… connaît de plus en plus de succès.", "covoiturage", "»Le covoiturage … se développe«."),
                ("Autrefois, le côté imprévisible de l’autostop semblait plaire aux jeunes à la recherche de ……", "l’aventure", "»la promesse d’un petit élément d’aventure«."),
                ("Souvent, les conducteurs lui confiaient toutes sortes de ……", "problèmes (sprejemljivo: histoires / secrets / choses)", "»problèmes professionnels et conjugaux«."),
                ("L’auteur de l’article décrit un incident fâcheux à la suite duquel le chauffeur l’a ……", "jeté de sa voiture (au milieu de nulle part)", "»ce salaud m’a jeté de sa voiture«."),
                ("Une fois que l’auteur de l’article a eu sa propre voiture, il lui est arrivé d’accueillir une dame qui ……", "sentait très mauvais / était malodorante / puait", "»la femme la plus malodorante«."),
                ("Trouvez dans le texte l’équivalent de «il est possible de lire les commentaires sur».", "on peut consulter les avis sur", "17. vrstica."),
                ("Trouvez dans le texte l’équivalent de «J’ai vécu beaucoup de moments amusants».", "Je me suis bien éclaté.", "30.–31. vrstica."),
                ("Trouvez dans le texte l’équivalent de «Même en aérant, j’avais envie de vomir».", "J’avais beau ouvrir toutes les vitres, j’avais quand même des haut-le-cœur.", "45. vrstica."),
            ], navodilo="Complétez les phrases par des informations que vous aurez trouvées dans le texte, puis cherchez dans le texte l’équivalent des expressions suivantes."),
        ],
        "B": [
            MOT("Vacances du futur: sous l’eau!", [
                ("ne plus avoir", "n’aura plus", "»Dans quelques années«: prihodnjik."),
                ("pouvoir", "peuvent (sprejemljivo: pourront / pourraient)", "Splošna ugotovitev v sedanjiku."),
                ("devenir", "deviendra (sprejemljivo: va devenir)", "»dans quelques mois«: prihodnjik."),
                ("être chargé", "sera chargée (sprejemljivo: va être chargée / est chargée)", "Trpnik; ujemanje z »une entreprise«."),
                ("faire / on", "fera-t-on (sprejemljivo: fait-on / on fait)", "Vprašanje z inverzijo."),
                ("pouvoir", "puisse", "»pour que« zahteva subjonctif."),
                ("être supprimé", "seront supprimés (sprejemljivo: seraient supprimés)", "Prihodnji trpnik; ujemanje z »Tous ces effets«."),
                ("devoir", "devraient (sprejemljivo: devront / doivent)", "Verjetnost (»probablement«)."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses.", poglavja=["prihodnjik_pogojnik_fr", "subjonctif_fr"]),
            REP("Avez-vous déjà entendu parler d’un alligator blanc?", [
                ("une / les / le / en / visite / Tout / rendre / leur / peut / regardant / monde / vitre / derrière", "Tout le monde peut leur rendre visite en les regardant derrière une vitre.",
                 "»rendre visite à quelqu’un« → leur; gerondif »en les regardant«."),
                ("l’aquarium / Le site 1jour1actu / savoir / a / animaux / directeur / interviewé / pour / davantage / le / en / de / sur / ces",
                 "Le site 1jour1actu a interviewé le directeur de l’aquarium pour en savoir davantage sur ces animaux.", "Sprejemljivo tudi: »… le directeur de l’aquarium sur ces animaux pour en savoir davantage«."),
                ("leurs / rosés / peau / de / À / cette / blanche / leur / cause / anomalie, / reste / yeux / et", "À cause de cette anomalie, leur peau reste blanche et leurs yeux rosés.",
                 "»À cause de« uvaja vzrok; »leur peau« (ednina), »leurs yeux« (množina)."),
            ], navodilo="2.1 Remettez dans le bon ordre les phrases soulignées.", poglavja=["zaimki_fr"]),
            MOT("Avez-vous déjà entendu parler d’un alligator blanc?", [
                ("vingt", "vingtaine", "»une vingtaine«: približno dvajset."),
                ("naître", "naissance", "»à la naissance«."),
                ("élever", "éleveur", "Oseba, ki jih je vzredila: l’éleveur."),
                ("récent", "récemment", "Prislov."),
                ("connaissance", "connaître", "Nedoločnik po »pu«."),
            ], navodilo="2.2 Complétez les espaces vides par le terme convenable tiré de la même famille de mots que le mot en italique.", poglavja=["besedisce_fr"]),
            TL("Athlétisme: un record, ça change une vie!", [
                ("battre (sprejemljivo: détenir / améliorer / établir / réaliser / décrocher)", "»battre un record«."),
                ("tous", "»de tous les temps«."),
                ("presse", "»à la une de toute la presse quotidienne«."),
                ("compétitions (sprejemljivo: épreuves / courses / manifestations)", "Tekmovanja, na katerih zaslužijo."),
                ("perdre", "Tveganje: izgubiti naslov."),
                ("depuis", "»détenu depuis 1993«."),
                ("que", "»préférer … plutôt que de …«: primerjava."),
                ("car (sprejemljivo: puisque)", "Vzrok."),
                ("celui", "Kazalni zaimek za »le record«."),
                ("lesquelles", "»sur lesquelles«: predlog + oziralni zaimek za »deux performances« (ž. sp. mn.)."),
            ], navodilo="Lisez attentivement le texte et complétez-le (un mot par espace).", poglavja=["zaimki_fr", "besedisce_fr"]),
        ],
    },
    2: {
        "A": [AGNEAU],
        "B": [
            REP("La girafe Zarafa", [
                ("À quel roi de France la girafe a-t-elle été offerte?", "Au roi Charles X.", "»au roi de France Charles X«."),
                ("Outre la girafe et les antilopes, quels autres animaux étaient à bord du bateau?", "Des vaches (laitières).", "»trois vaches laitières égyptiennes«."),
                ("Dans quel port français le bateau est-il arrivé?", "(Dans le port de) Marseille.", "»débarque à Marseille«."),
                ("À destination de quelle ville Étienne Geoffrey Saint-Hilaire a-t-il été chargé d’emmener cette girafe?", "(À destination de) Paris.", "»le moment du départ pour Paris«."),
                ("Combien mesurait la girafe?", "3,70 m.", "»haute de 3m70«."),
                ("Durant quel mois la girafe est-elle arrivée à destination?", "(Au mois de) juin.", "»Le samedi 30 juin 1827«."),
                ("En quelle année est-elle morte?", "En 1845.", "»Morte en 1845«."),
                ("Dans quel musée de La Rochelle peut-on aujourd’hui voir cette girafe?", "Au Muséum d’histoire naturelle.", "»au Muséum d’histoire naturelle de La Rochelle«."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions suivantes."),
        ],
    },
    3: [
        PIS("Lettre personnelle", "Vaša francosko govoreča sorodnica, ki živi v Provansi, vam je svetovala jezikovni tečaj v Bordeauxu (France Langue: intenzivni tečaj "
            "15 ur na teden od A2 ali super intenzivni 21 ur na teden od B1, bivanje v družini, izleti). Sedaj obiskujete ta tečaj. Napišite ji pismo, v katerem ji "
            "razložite, kateri tečaj ste izbrali in zakaj, predstavite ji tudi družino, pri kateri ste nastanjeni. Opišite, kako ste preživeli zadnji konec tedna in "
            "kaj vas zelo navdušuje v tem okolju.", [], "150–180", [
            "## Zgradba pisma",
            ("Kraj (Bordeaux), datum, nagovor (»Chère tante,«).", "Zahvala za nasvet."),
            ("Izbrani tečaj in zakaj.", "»J’ai choisi le cours super intensif parce que …«"),
            ("Družina gostiteljica.", "Opis v sedanjiku."),
            ("Zadnji konec tedna.", "Passé composé: plaža, Saint-Émilion …"),
            ("Kaj te navdušuje; pozdrav.", "150–180 besed."),
        ], 15),
        COMP("Dans une composition, vous traiterez le sujet proposé.", [
            "«Je croyais que l’on pouvait enrayer le cours des choses (…). Je croyais que la vie pouvait être autrement. (…) Il ne faut pas espérer changer le monde "
            "car le monde est bien plus fort que nous», avoue Lou Bertignac. Comment comprenez-vous l’aveu de Lou Bertignac? Commentez en vous appuyant sur des "
            "exemples tirés du roman et donnez aussi votre point de vue.",
        ], "250–300", [
            "## Načrt",
            ("Uvod: Loujino priznanje na koncu romana.", "Teza."),
            ("Loujin poskus: No vzame domov, ji išče delo, načrtuje pobeg.", "Konkretni prizori."),
            ("Neuspeh: No odide, svet ulice je močnejši; a Lou odraste, družina se zbliža.", "Primeri iz romana."),
            ("Tvoje mnenje: ali lahko posameznik spremeni svet?", "250–300 besed."),
        ], 20, delo="Delphine de Vigan: «No et moi»"),
    ],
}
