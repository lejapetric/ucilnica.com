# Francoščina, jesenski rok 2014 (M142-261-1-1/2/3 osnovna, M142-262-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M142-261-1-4; razlage so naše.
LETO, ROK = 2014, "jesenski"
DATUM = "sreda, 27. avgust 2014"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m142-261-1-1/2015100813180119/?m=1444303081", 2: "https://www.ric.si/mma/m142-261-1-2/2015100813180243/?m=1444303082", 3: "https://www.ric.si/mma/m142-261-1-3/2015100813180351/?m=1444303083"},
    "VR": {1: "https://www.ric.si/mma/m142-262-1-1/2015100813180555/?m=1444303085", 2: "https://www.ric.si/mma/m142-262-1-2/2015100813180669/?m=1444303086", 3: "https://www.ric.si/mma/m142-262-1-3/2015100813180789/?m=1444303087"},
    "ocenjevanje": "https://www.ric.si/mma/m142-261-1-4/2015100813180477/?m=1444303084",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2015101509002264",
}
TOCKE = {("OR", 1): 46, ("OR", 2): 18, ("OR", 3): 30, ("VR", 1): 46, ("VR", 2): 18, ("VR", 3): 30}

VIRI = {
    "Une librairie comme dans un rêve – un rêve de mots et d’images": ("D’après: Le français dans le monde, Nº373", "Reportaža o francoski knjigarni »Rive Gauche« v Tokiu."),
    "Diam’s publie son autobiographie": ("D’après: lexpress.fr, 2012", "Intervju z raperko Diam’s o veri, slavi in materinstvu; dva odgovora sta odveč."),
    "Un moteur trop puissant?": ("D’après: Okapi Nº931", "Članek o moči Googla. Izbirne vrzeli in besedotvorje."),
    "Le grand amour existe-t-il?": ("D’après: Okapi Nº932", "Bralsko pismo o idealnem fantu in odgovor. Glagoli v ustrezni obliki."),
    "Avalanche: pas de risque zéro en montagne!": ("Članek o plazovih", "Članek o nevarnosti plazov in previdnosti v gorah. Besedilo z vrzelmi (ena beseda)."),
    "N’en jetez plus!": ("D’après: Denis Delbecq, L’Express, 2012", "Članek o metanju hrane stran in Tristramu Stuartu."),
    "Une vie française": ("Jean-Paul Dubois, «Une vie française»", "Odlomek iz romana: pripovedovalec na naboru, kjer se želi izogniti služenju vojaškega roka."),
    "Pourquoi fête-t-on le 1er janvier?": ("D’après: 1jour1actu.com, 2013", "Članek o tem, zakaj se leto začne 1. januarja. Glagoli v preteklem času."),
    "Emmeline Ragot, championne du VTT": ("D’après: Okapi Nº938", "Intervju s svetovno prvakinjo v spustu z gorskim kolesom. Besedotvorje in sopomenke."),
    "Quelles solutions pour les Roms en France?": ("D’après: 1jour1actu.com, 2012", "Članek o Romih v Franciji. Besedilo z vrzelmi (ena beseda)."),
    "Offres de voyage": ("France Info, 30/3/2011", "Radijski prispevek s turističnimi ponudbami: Camargue, Dubrovnik, križarjenje po Donavi, Sredozemlje."),
    "La mort d’Henri II": ("France Info, 15/4/2011", "Radijski prispevek o smrti kralja Henrika II. na viteškem turnirju leta 1559."),
}

VOYAGES = VF("Offres de voyage", [
    ("La première offre, un séjour en France, permet au client de choisir un hébergement à l’hôtel.", "F", "Izbira je med kampom in studiem."),
    ("Le client peut bénéficier de cette offre jusqu’au 7 juin.", "V", "»Cette offre est valable jusqu’au 7 juin.«"),
    ("Le deuxième séjour permettra au client de découvrir plusieurs villes croates.", "F", "Le Dubrovnik."),
    ("C’est un séjour de dix jours.", "F", "»une semaine«."),
    ("La troisième offre est une croisière sur le Rhin.", "F", "Križarjenje po Donavi."),
    ("Ce voyage permettra au client de visiter une dizaine de villes.", "F", "Štiri mesta (in Linz)."),
    ("Le personnel sur le bateau ne parle qu’anglais.", "F", "»L’organisation et l’animation à bord sont françaises.«"),
    ("Après réduction, le prix de ce séjour s’élève à 1.437 €.", "F", "Po popustu 1.150 €, prej 1.437 €."),
    ("La dernière offre propose des croisières en Méditerranée.", "V", "»en Méditerranée«."),
    ("Comme point de départ, il est possible de choisir entre deux ports différents.", "F", "Trije: Marseille, Monako, Benetke."),
], navodilo="Écoutez attentivement l’enregistrement et indiquez si les affirmations suivantes sont vraies (V) ou fausses (F).")

OR = {
    1: {
        "A": [
            CPL("Une librairie comme dans un rêve – un rêve de mots et d’images", [
                ("Le décor dans lequel est installée la librairie décrite dans ce texte ressemble à ……", "une carte postale ou une photo de Robert Doisneau / un quartier parisien typique", "Prva poved besedila."),
                ("Cette librairie se trouve dans la ville de ……", "Tokyo", "»l’Institut franco-japonais de Tokyo«."),
                ("Le nom de la librairie est ……", "Rive Gauche", "»la librairie à l’enseigne «Rive Gauche»«."),
                ("Elle a été fondée par ……", "le père de Yukio Okuyama (l’actuel directeur)", "»mon père a créé … la première et l’unique librairie française de Tokyo«."),
                ("Son fondateur s’était formé ……", "chez Hachette, en France / pendant un stage en France", "»un stage chez Hachette, en France«."),
                ("De retour dans son pays, pour pouvoir imprimer et vendre des livres français, il ……", "les a tapés à la machine", "»mon père les a tapés à la machine puis les a fait imprimer«."),
                ("Aujourd’hui, grâce au développement de l’enseignement du français, la librairie tient à vendre surtout ……", "des outils (d’enseignement du) FLE / des manuels FLE", "»la distribution massive des outils d’enseignement«."),
                ("La vente sur Internet a commencé ……", "il y a dix ans", "»une activité … démarrée il y a dix ans«."),
                ("L’actuel directeur gère la librairie depuis ……", "la mort de son père / l’âge de 21 ans", "»J’avais 21 ans quand j’ai repris la librairie au moment du décès brutal de mon père.«"),
                ("Malgré les problèmes économiques …, le directeur de la librairie veut ……", "(continuer à) défendre la culture française", "Zadnja poved."),
            ], navodilo="Lisez attentivement l’article et complétez les phrases par des informations que vous aurez trouvées dans le texte."),
            REL("Diam’s publie son autobiographie", {
                "A": "Ne pozna teme in nima odgovora na vse.", "B": "Nikoli ni trdila, da je vodja; govorila je o ženskah.",
                "C": "Če to pomeni živeti brez pritiska, potem da.", "D": "Raje ne misli na prihodnost v rapu.",
                "E": "Islam je jasnejša in preprostejša vera; naučila se je potrpeti in odpuščati.", "F": "Rap je bil terapija; srečo je črpala iz občinstva.",
                "G": "Težko je primerjati; zdaj živi za Boga.", "H": "Tudi sama je bila presenečena; objava fotografij jo je prizadela.",
                "I": "Ni se strinjala; zakrita ženska potrebuje pogum in značaj.", "J": "Je za svobodo, a ni odgovorna za Afganistan.",
                "K": "Poštenost, spoštovanje, pogum, delavnost.", "L": "Knjigo je pisala noseča z Maryam; materinstvo jo pomirja.",
            }, [
                ("Votre dernier concert remonte à décembre 2010. Faisiez-vous une sorte de retraite?", "C", "»Si cela signifie apprendre à vivre sans pression … alors oui.«"),
                ("Quelles réponses l’islam vous a-t-il apportées?", "E", "»J’ai appris à supporter, à patienter, à pardonner«."),
                ("Quelles sont les valeurs que l’on apprend comme enfant?", "K", "»l’honnêteté, le respect, le courage, le goût du travail«."),
                ("La célébrité vous a détruite, mais qu’est-ce que le rap vous a apporté?", "F", "»Cela a été une thérapie.«"),
                ("… Si on remplace le mot «musique» par «foi»…", "G", "»Il est difficile de comparer … je ne vis plus pour mes chansons mais pour Dieu«."),
                ("«Ce n’est pas tant ma conversion qui a gêné, que le voile.» Vous saviez que ces images de vous voilée en choqueraient certains.", "H", "»j’ai été la première surprise … On m’a volé des instants intimes.«"),
                ("Beaucoup associent aussi le voile à une soumission. Qu’en pensez-vous?", "I", "»Je ne suis pas d’accord.«"),
                ("… Vous étiez devenue malgré vous une porte-parole du féminisme.", "B", "»Je n’ai jamais prétendu l’être.«"),
                ("Comment avez-vous vécu le fait de devenir maman?", "L", "»La maternité me rappelle d’où je viens.«"),
                ("… Est-ce que vous préparez un nouveau disque?", "D", "»Je préfère ne pas penser à mon futur dans le rap.« Odveč sta A in J."),
            ], navodilo="Reliez les questions (marquées par des chiffres) aux réponses (marquées par des lettres). Attention: il y a plus de réponses que de questions."),
        ],
        "B": [
            TLC("Un moteur trop puissant?", [
                (["ça", "celui", "ce"], "A", "Samostojni kazalni zaimek kot osebek: ça peut inquiéter."),
                (["peut", "pourrait", "puisse"], "C", "»souhaiter que« zahteva subjonctif."),
                (["importante", "important", "importants"], "B", "Ujemanje s »un pouvoir« (m. sp. ed.)."),
                (["que", "qui", "dont"], "A", "»ce que les internautes doivent lire«: predmet."),
                (["sa", "leur", "son"], "B", "Več lastnikov (certains), po eno silhueto: leur silhouette."),
            ], navodilo="1.1 Lisez attentivement le texte et cochez la bonne réponse.", poglavja=["zaimki_fr", "subjonctif_fr"]),
            MOT("Un moteur trop puissant?", [
                ("gratuit", "gratuitement", "Prislov ob glagolu »travailler«."),
                ("commerce", "commerciaux", "Pridevnik ob »des liens« (m. sp. mn.)."),
                ("vendre", "vendeur", "»un vendeur de voiture«."),
            ], navodilo="1.2 Complétez les espaces vides par le terme convenable tiré de la même famille de mots que le mot en italique.", poglavja=["besedisce_fr"]),
            MOT("Le grand amour existe-t-il?", [
                ("dire", "disent (sprejemljivo: diraient)", "Sedanjik, osebek »Mes amis«."),
                ("vouloir", "veut", "»ça ne veut rien dire«."),
                ("voir", "vois", "Sedanjik, 1. oseba ednine."),
                ("prendre", "prend", "Osebek »une relation« (qui)."),
                ("croiser", "croiseras", "»quand tu seras adulte«: prihodnjik."),
                ("chercher", "cherche", "Velelnik 2. osebe ednine (brez -s)."),
                ("être", "sois", "Velelnik glagola être."),
                ("avoir", "a", "Pregovor v sedanjiku."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses.", poglavja=["sedanjik_fr", "prihodnjik_pogojnik_fr"]),
            TL("Avalanche: pas de risque zéro en montagne!", [
                ("des (sprejemljivo: plusieurs)", "»des milliers d’alpinistes«."),
                ("le", "»le plus possible«."),
                ("c’", "Poudarjanje: c’est une surcharge qui provoque."),
                ("par", "Vršilec ob trpniku: transportée par le vent."),
                ("qui", "»ce sont les conditions … qui sont à l’origine«."),
                ("que", "»se dire que …«"),
                ("où", "Kraj: regarder où sont situés les refuges."),
                ("le", "»sans que personne ne le sache« (to, da odhaja)."),
                ("si (sprejemljivo: quand / lorsqu’)", "Pogoj."),
                ("de", "»C’est à chacun de prendre …«"),
            ], navodilo="Lisez attentivement le texte et complétez-le (un mot par espace).", poglavja=["zaimki_fr", "cleni_fr"]),
        ],
    },
    2: {
        "A": [VOYAGES],
        "B": [
            REP("La mort d’Henri II", [
                ("De quel roi de France est-il question dans cet enregistrement?", "Henri II.", "»le roi de France Henri II«."),
                ("Pour célébrer la fin de quelles guerres des festivités ont-elles été organisées?", "Les guerres d’Italie.", "»finies les dramatiques et meurtrières guerres d’Italie«."),
                ("Où ces festivités ont-elles lieu?", ["En Espagne.", "En France.", "En Italie."], "B", "V Parizu."),
                ("En quelle année cela se déroule-t-il?", ["En 1549.", "En 1559.", "En 1569."], "B", "»en ce mois de juin 1559«."),
                ("Le roi de France assiste-t-il à ces festivités?", ["Oui, en tant que spectateur.", "Oui, en tant que participant actif.", "Non."], "B", "»décide tout de même de descendre dans l’arène«."),
                ("À quelle partie du corps est-il blessé?", ["À la tête.", "Au ventre.", "Aux jambes."], "A", "Kopje se zarije v obraz."),
                ("Le roi de quel pays envoie-t-il son médecin pour soigner le monarque français?", ["Le roi d’Italie.", "Le roi d’Angleterre.", "Le roi d’Espagne."], "C", "»le roi d’Espagne Philippe II dépêche … son médecin personnel«."),
                ("Durant quel mois le roi de France meurt-il?", ["En janvier.", "En juin.", "En juillet."], "C", "»le roi meurt le 10 juillet 1559«."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions suivantes, puis cochez la bonne réponse."),
        ],
    },
    3: [
        PIS("Lettre personnelle", "Dans la rubrique Courrier des lecteurs, vous venez de lire le message de Raphaëlla, 15 ans: «Les garçons, c’est pas mon truc. "
            "Personne ne me regarde et jamais aucun garçon ne m’a demandé de sortir avec lui. Comment faire pour attirer le regard sur moi?» Dans une lettre "
            "personnelle, écrivez à Raphaëlla et donnez-lui quatre conseils pour résoudre son problème.", [], "100–120", [
            "## Zgradba pisma",
            ("Kraj, datum, nagovor (»Chère Raphaëlla,«).", "Tikanje."),
            ("Razumevanje težave.", "»Je comprends ce que tu ressens …«"),
            ("Štirje nasveti.", "Velelnik ali »Tu pourrais …«: samozavest, interesi, prijatelji, potrpežljivost."),
            ("Spodbuda in pozdrav.", "100–120 besed."),
        ], 10),
        COMP("Dans une composition, vous traiterez un des deux sujets proposés.", [
            "Racontez votre plus beau souvenir d’enfance.",
            "Internet rend les jeunes bêtes et paresseux. Commentez cette affirmation.",
        ], "220–250", [
            "## Načrt za drugo temo (internet)",
            ("Uvod: mladi in internet.", "Postavi vprašanje."),
            ("Zakaj bi lahko držalo: kopiranje, igre, manj branja in gibanja.", "Primeri."),
            ("Zakaj ne: dostop do znanja, učenje jezikov, ustvarjalnost.", "»En revanche, …«"),
            ("Sklep: odvisno od uporabe.", "220–250 besed."),
            "Pri prvi temi pripoveduj v preteklosti: passé composé za dogodke, imparfait za opis.",
        ], 20),
    ],
}

VR = {
    1: {
        "A": [
            REP("N’en jetez plus!", [
                ("Contre quoi Tristram Stuart se bat-il?", "Le gaspillage alimentaire. / Le gâchis.", "»qui s’attaque au gaspillage alimentaire«."),
                ("Quel événement a eu lieu devant la mairie de Paris peu avant la diffusion du documentaire Global Gâchis?", "Un déjeuner (de 5000 couverts).", "»un déjeuner de 5000 couverts … de l’hôtel de ville«."),
                ("Qu’est-ce qui provoque les plus grandes pertes alimentaires dans le tiers monde?", "L’absence d’infrastructures.", "»l’absence d’infrastructures (frigos, silos, camions...)«."),
                ("Combien de produits frais qui finissent dans les poubelles des supermarchés français sont-ils récupérés et réutilisés?", "Un quart (de 200 000 tonnes). / 50 000 tonnes.", "»que le quart des 200 000 tonnes«."),
                ("Les normes sur le côté esthétique des aliments sont-elles de plus en plus exigeantes?", "Non.", "»ces normes ont en partie disparu«."),
            ], navodilo="1.1 Répondez aux questions par des réponses courtes."),
            VF("N’en jetez plus!", [
                ("Les consommateurs n’aiment pas acheter les produits présentant des irrégularités.", "F", "»le consommateur ne craint pas de se nourrir de produits qui ont des défauts«."),
                ("En 2007, les consommateurs anglais n’ont pas apprécié la baisse des critères esthétiques.", "F", "»les gens ont suivi«."),
                ("En Grande Bretagne, la vente des articles alimentaires en promotion n’est pas réglementée par la loi.", "F", "»la loi encadre désormais les offres «deux pour le prix d’un»«."),
                ("Les importations massives dans le monde développé sont néfastes pour l’agriculture du tiers monde.", "V", "Brazilska soja pospešuje krčenje gozdov in zaseda zemljo."),
                ("Un des projets de Tristram Stuart était de nourrir des porcs avec des céréales du Brésil.", "F", "Prašiče hrani z ostanki kruha."),
            ], navodilo="1.2 Indiquez si les informations suivantes sont vraies (V) ou fausses (F)."),
            REP("Une vie française", [
                ("L’extrait que vous venez de lire décrit", ["la journée d’un militaire.", "une journée passée dans une cantine militaire.", "une journée passée dans un centre de recrutement."], "C", "»je me rendis … au centre de recrutement«."),
                ("Le narrateur", ["ne désire pas faire son service militaire.", "désire obtenir le statut de général de corps d’armée.", "désire obtenir le statut de marin de combat."], "A", "»jamais … je ne porterais l’uniforme«."),
                ("Envers l’institution militaire, le narrateur éprouve", ["du dégoût.", "de l’indifférence.", "de la passion."], "A", "»ma hantise, mon obsession«; »ordres stupides«."),
                ("Lorsqu’il arrive à la caserne,", ["il fait beau temps.", "il fait encore nuit.", "il pleut."], "B", "»Le jour n’était pas levé«."),
                ("La première personne qu’il rencontre lui réserve un accueil", ["chaleureux.", "désagréable.", "indifférent."], "B", "»Ta gueule ou tu vas en prendre une autre!«"),
                ("Les tests passés par les candidats incluent des questions", ["vérifiant leurs connaissances militaires.", "d’une extrême facilité.", "d’une extrême difficulté."], "B", "»Que fait un bateau? … il flotte.«"),
                ("Il trouve le repas", ["délicieux.", "mauvais.", "léger."], "B", "»me souleva le cœur«."),
                ("Le médecin militaire", ["tient une fiche à la main.", "ressemble à un vétérinaire.", "examine les candidats dans son cabinet."], "B",
                 "»un médecin militaire aux manières de vétérinaire«; listek držijo nabornik, pregled je v telovadnici."),
                ("Dans la phrase «Je la savais prête à m’emporter très loin si les choses tournaient mal» (lignes 17–18) la se rapporte à", "ma Volkswagen", "Avto, parkiran pred vhodom."),
                ("Trouvez dans le texte l’équivalent de l’expression suivante: «le médecin sortait des blagues de mauvais goût».", "le toubib s’autorisait de misérables plaisanteries", "47.–48. vrstica."),
            ], navodilo="2.1 Cochez la bonne réponse. 2.2 et 2.3 Répondez conformément aux consignes."),
        ],
        "B": [
            MOT("Pourquoi fête-t-on le 1er janvier?", [
                ("être proposé", "a été proposée", "Trpnik; ujemanje z »L’idée«."),
                ("imaginer", "avaient imaginée", "Predpreteklik (532 pred 1564); ujemanje s predhodnim »que« (une idée)."),
                ("sembler", "semblait", "Odvisni govor v preteklosti."),
                ("suivre", "suivait (sprejemljivo: avait suivi)", "Opis v odvisnem govoru."),
                ("reprendre", "a repris", "Enkratno dejanje."),
                ("construire", "a construit", "Enkratno dejanje."),
                ("choisir", "ont choisi", "Zaključeno dejanje."),
                ("revenir", "sommes revenus", "Pomožnik être; ujemanje z »nous«."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses au passé.", poglavja=["passe_compose_fr", "imparfait_fr"]),
            MOT("Emmeline Ragot, championne du VTT", [
                ("sauter", "sauts", "»plein d’obstacles et de sauts«."),
                ("inscription", "inscrire", "»décider de m’inscrire«."),
                ("courir", "course", "»quatre à cinq minutes de course«."),
                ("blesser", "blessures", "»collectionner les blessures«."),
                ("évident", "Évidemment", "Prislov na začetku povedi."),
                ("sinonim: obtenir", "remporter", "»a réussi à remporter la médaille d’or«."),
                ("sinonim: très", "super", "»une super bonne ambiance«."),
                ("sinonim: (le) tour / (le) parcours", "(le) circuit (sprejemljivo: chemin)", "»sur le circuit«."),
            ], navodilo="2.1 Complétez les espaces vides par le terme de la même famille de mots. 2.2 Trouvez dans le texte les synonymes.", poglavja=["besedisce_fr"]),
            TL("Quelles solutions pour les Roms en France?", [
                ("le", "»tu peux le constater« (to)."),
                ("que", "»ce que l’on peut lire«."),
                ("les", "»aider les Roms« (neposredni predmet)."),
                ("vivre (sprejemljivo: habiter)", "»pour qu’ils puissent vivre dans des conditions décentes«."),
                ("européenne", "»l’Union européenne«."),
                ("où", "Kraj: en France, … où ils espèrent trouver du travail."),
                ("respecter (sprejemljivo: appliquer)", "»prêtes à respecter cette loi«."),
                ("manière (sprejemljivo: façon)", "»de manière illégale«."),
                ("interdits (sprejemljivo: défendus / proscrits)", "»interdits par la loi«."),
                ("dangereuses (sprejemljivo: mauvaises / nocives / néfastes)", "»dangereuses pour leur santé«."),
            ], navodilo="Lisez attentivement le texte et complétez-le (un mot par espace).", poglavja=["besedisce_fr", "zaimki_fr"]),
        ],
    },
    2: {
        "A": [VOYAGES],
        "B": [
            REP("La mort d’Henri II", [
                ("De quel roi de France est-il question dans cet enregistrement?", "Henri II.", "»le roi de France Henri II«."),
                ("Pour célébrer la fin de quelles guerres des festivités ont-elles été organisées?", "Les guerres d’Italie.", "»finies … guerres d’Italie«."),
                ("Dans quelle ville ces festivités ont-elles lieu?", "À Paris.", "»le roi Henri II fait organiser à Paris«."),
                ("En quelle année cela se déroule-t-il?", "En 1559.", "»juin 1559«."),
                ("Le roi de France assiste-t-il à ces festivités depuis la tribune, en tant que spectateur?", "Non.", "Sam se spusti v areno."),
                ("À quelle partie du corps est-il blessé?", "Au visage. / À la tête.", "»s’enfoncer dans son visage«."),
                ("Le roi de quel pays envoie-t-il son médecin pour soigner le monarque français?", "(Le roi) d’Espagne.", "Filip II. pošlje Andreasa Vesaliusa."),
                ("Durant quel mois le roi de France meurt-il?", "En juillet.", "»le 10 juillet 1559«."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions suivantes."),
        ],
    },
    3: [
        PIS("Lettre personnelle", "Dans la rubrique Courrier des lecteurs, vous venez de lire le message d’Antoine, 16 ans: «J’ai des problèmes à l’école: J’ai peur des "
            "violences de plus en plus fréquentes qu’il pourrait y avoir car je suis nouveau et plus petit que mes copains de classe. Aidez-moi!» Dans une lettre "
            "personnelle, écrivez à Antoine. Svetujte mladeniču, kako naj se vključi v novo šolsko okolje, kako bi vi ravnali v podobnih okoliščinah, kaj naj stori, "
            "če bi prišlo do nasilnega dejanja, in izrazite svoje mnenje o nasilju.", [], "150–180", [
            "## Zgradba pisma",
            ("Kraj, datum, nagovor (»Cher Antoine,«).", "Tikanje."),
            ("Kako se vključiti v novo okolje.", "»Essaie de …«, »Tu pourrais …«"),
            ("Kako bi ravnal(a) ti.", "Pogojnik: »À ta place, je …«"),
            ("Kaj storiti ob nasilju.", "»Si quelqu’un t’agresse, parles-en à …«"),
            ("Mnenje o nasilju; pozdrav.", "150–180 besed."),
        ], 10),
        COMP("Dans une composition, vous traiterez le sujet proposé.", [
            "La narratrice du roman se sent seule et rejetée. Commentez cette affirmation tout en donnant votre point de vue sur cette héroïne du roman.",
        ], "250–300", [
            "## Načrt",
            ("Uvod: Lou, nadarjena in drugačna.", "Teza."),
            ("Osamljenost v šoli: mlajša od sošolcev, sramežljiva, opazovalka.", "Konkretni prizori."),
            ("Osamljenost doma: mati, odsotna po smrti Thaïs.", "Primeri iz romana."),
            ("Kako jo prijateljstvo z No in Lucasom spremeni; tvoje mnenje.", "250–300 besed."),
        ], 20, delo="Delphine de Vigan: «No et moi»"),
    ],
}
