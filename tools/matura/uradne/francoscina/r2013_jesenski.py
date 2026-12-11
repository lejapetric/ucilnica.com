# Francoščina, jesenski rok 2013 (M132-261-1-1/2/3, samo osnovna raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M132-261-1-4; razlage so naše.
LETO, ROK = 2013, "jesenski"
DATUM = "torek, 27. avgust 2013"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m132-261-1-1/2014100714374379/?m=1412685463", 2: "https://www.ric.si/mma/m132-261-1-2/2014100714374493/?m=1412685464", 3: "https://www.ric.si/mma/m132-261-1-3/2014100714374503/?m=1412685465"},
    "ocenjevanje": "https://www.ric.si/mma/m132-261-1-4/2014100714374634/?m=1412685466",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2014100813290243",
}
TOCKE = {("OR", 1): 46, ("OR", 2): 18, ("OR", 3): 30}

VIRI = {
    "Jean-Michel Grunberg, homme d’affaires": ("D’après: Aéroport de Paris Magazine, janvier 2008", "Portret poslovneža Jean-Michela Grunberga, direktorja verige trgovin z igračami La Récré."),
    "Interview avec David Pujadas, présentateur du journal de 20 heures sur France 2": ("D’après: Paris-Match Nº3059", "Intervju z voditeljem večernih poročil na France 2; dva odgovora sta odveč."),
    "Frères et sœurs pour la vie": ("D’après: Okapi Nº835", "Članek o odnosih med brati in sestrami. Izbirne vrzeli in besedotvorje."),
    "Je suis susceptible": ("D’après: Okapi Nº840", "Bralsko pismo občutljive najstnice in nasvet uredništva. Glagoli v ustrezni obliki."),
    "Mika – un jeune chanteur libano-américain": ("D’après: Okapi Nº832", "Intervju s pevcem Miko. Besedilo z vrzelmi (ena beseda)."),
    "Offres de voyages": ("France Info, 20/1/2008", "Radijski prispevek s tremi turističnimi ponudbami: Cognac, Egipt in Kitajska."),
    "Crêpes et galettes": ("France Info, 3/2/2008", "Radijski prispevek za svečnico o razliki med palačinkami in galetami ter dva recepta."),
}

OR = {
    1: {
        "A": [
            REP("Jean-Michel Grunberg, homme d’affaires", [
                ("Jean-Michel Grunberg, aujourd’hui homme d’affaires, avait tout d’abord l’intention de devenir … (1)", "commissaire de police", "»Plus jeune, il voulait être commissaire de police.«"),
                ("En 1977, son père ouvre … (2) et encourage Jean-Michel à se lancer dans les affaires.", "un magasin de jouets / La Récré", "»propriétaire d’un magasin de jouets spécialisé La Récré«."),
                ("Trouvant ce travail … (3), le jeune homme cherche sa place dans l’entreprise familiale.", "formidable / extraordinaire / fantastique / intéressant", "»J’ai découvert un métier formidable«."),
                ("Plus tard, il dirige l’entreprise avec son … (4).", "associé / partenaire", "»Jean-Michel reprend les rênes avec son associé, Daniel Velasco«."),
                ("À cette époque, l’entreprise a plus de … (5) que la concurrence.", "succès / magasins", "Leta 1986, ko trg igrač upada, odprejo drugo trgovino: »c’est une réussite«."),
                ("Jusqu’en 2005, La Récré ouvre des magasins … (6).", "à l’étranger / au Maroc et en Belgique / dans neuf pays", "»En 2005, La Récré est déjà présente dans neuf pays.«"),
                ("Son plus grand projet professionnel est de conquérir … (7).", "le marché américain / l’Amérique", "»détrôner son concurrent qui vend des jouets en Amérique«."),
                ("En plus de son travail dans l’entreprise, Jean-Michel s’engage également dans … (8).", "des actions humanitaires / l’humanitaire", "»s’investit dans des actions humanitaires«."),
                ("Son association Ludendo est destinée aux … (9).", "enfants en difficulté", "»s’impliquer auprès des enfants en difficulté«."),
                ("Son passe-temps favori est … (10).", "la lecture de poésies / de poèmes / la poésie", "»la lecture de poésies, l’un de ses péchés mignons«."),
            ], navodilo="Lisez attentivement l’article et complétez les phrases par des informations que vous aurez trouvées dans le texte."),
            REL("Interview avec David Pujadas, présentateur du journal de 20 heures sur France 2", {
                "A": "Zakaj ne; z novimi mediji bi lahko vedno delal še bolje.", "B": "Na nekaterih programih voditeljev ni veliko.",
                "C": "Občasno. Nihče ni ves čas zadovoljen.", "D": "Ne, najprej je hotel v diplomacijo, potem si je premislil.",
                "E": "Preprosto: zjutraj pride z zanimivo temo in jo obdela do konca.", "F": "Ne, najprej je delal pri časopisu Nice Matin.",
                "G": "Ne; če tema ne vžge, je navadno slabo predstavljena.", "H": "Ne; dober voditelj je nujen, a ne zadosten pogoj.",
                "I": "Veliki prenosi v živo (11. september, volitve): občutek, da živi zgodovino.", "J": "Precejšnja. Odzive internavtov vedno upošteva.",
                "K": "Slava marsikaj spremeni, a skuša živeti čim bolj normalno.", "L": "Poslovni. Mora vedeti, kaj mislijo in kdo so.",
            }, [
                ("Le journalisme a-t-il été votre premier choix?", "D", "»d’abord j’ai voulu travailler dans la diplomatie«. F se začne z »Non«, a ne govori o izbiri poklica."),
                ("Quelle est votre méthode de travail?", "E", "»il faut arriver le matin avec un sujet passionnant«."),
                ("Quel est le poids d’Internet dans l’information de votre journal?", "J", "»Assez considérable« – odgovor na »le poids«."),
                ("Y a-t-il des thèmes qui ennuient les gens?", "G", "»quand un sujet ne marche pas, c’est souvent qu’il est mal présenté«."),
                ("Le succès du journal dépend-il entièrement du présentateur?", "H", "»une condition nécessaire mais pas suffisante«."),
                ("Vous imaginez-vous présenter le journal de 20 heures dans quinze ans?", "A", "»Oui, pourquoi pas; j’ai du chemin à faire.«"),
                ("Quelle est votre plus grande fierté?", "I", "»cela m’a donné le sentiment de vivre l’Histoire«."),
                ("Êtes-vous un journaliste heureux?", "C", "»Par petits moments. Personne n’est content tout le temps.«"),
                ("Quelles sont vos relations avec les gens de pouvoir?", "L", "»Professionnelles.«"),
                ("Comment les gens réagissent-ils quand ils vous croisent dans la rue?", "K", "»La notoriété change beaucoup de choses«. Odveč sta B in F."),
            ], navodilo="Reliez les questions (marquées par des chiffres) aux réponses (marquées par des lettres). Attention: il y a plus de réponses que de questions."),
        ],
        "B": [
            TLC("Frères et sœurs pour la vie", [
                (["Car", "Pour", "Avant de"], "B", "Namen: »pour + nedoločnik« (da bi poimenovali)."),
                (["serve", "sert", "servait"], "A", "Po »vouloir que« subjonctif: qu’elle serve de modèle."),
                (["parfois", "jamais", "depuis"], "A", "»on s’imagine parfois« – prislov pogostosti; jamais bi zahteval »ne«."),
                (["ce qui", "ce dont", "ce qu’"], "C", "Predmet glagola partager: on partage ce que (ce qu’) on a."),
                (["leurs", "nos", "ses"], "C", "Svojilni pridevnik se nanaša na »chaque parent« (ednina): ses enfants."),
                (["le", "son", "notre"], "A", "»exactement le même patrimoine« – določni člen pred »même«."),
                (["lui", "l’", "leur"], "B", "»aider quelqu’un« – neposredni predmet: l’aider."),
            ], navodilo="1.1 Lisez attentivement le texte et cochez la bonne réponse.", poglavja=["zaimki_fr", "besedisce_fr"]),
            MOT("Frères et sœurs pour la vie", [
                ("rêver", "rêve", "Samostalnik za členom: le rêve d’une famille."),
                ("progression", "progressif", "Pridevnik ob »un attachement« (m. sp.)."),
                ("union", "unir", "Nedoločnik po »peut«: qui peut unir."),
            ], navodilo="1.2 Complétez les espaces vides par le terme convenable tiré de la même famille de mots que le mot en italique.", poglavja=["besedisce_fr"]),
            MOT("Je suis susceptible", [
                ("prendre", "prends", "Sedanjik, 1. oseba ednine (navada: toujours)."),
                ("se fâcher", "me fâche", "Povratni glagol v sedanjiku."),
                ("être", "sois", "Po »il faut que« subjonctif."),
                ("pouvoir", "pourrais (sprejemljivo: peux)", "Vljudna prošnja – conditionnel."),
                ("finir", "finit", "Osebek »on«, 3. oseba ednine."),
                ("ne pas sauter", "ne sautes pas", "Po »si« sedanjik, 2. oseba ednine."),
                ("perdre", "perdront (sprejemljivo: vont perdre)", "Posledica v glavnem stavku: futur."),
                ("Essayer", "Essaye / Essaie", "Velelnik 2. osebe ednine glagola na -er (brez -s)."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses.", poglavja=["sedanjik_fr", "subjonctif_fr", "prihodnjik_pogojnik_fr"]),
            TL("Mika – un jeune chanteur libano-américain", [
                ("moi", "Naglašeni zaimek po predlogu: pour moi."),
                ("m’", "Povratni glagol: en train de m’endormir."),
                ("qui", "Osebek oziralnega stavka: tout ce qui m’arrive."),
                ("de", "»content de + nedoločnik«."),
                ("aux", "»comparer à« + »les grands musiciens« → aux."),
                ("Quelles", "Vprašalni pridevnik se ujema z »influences« (ž. sp. mn.)."),
                ("que", "»de la même façon que«."),
                ("ce", "»faire ce que tu veux«."),
            ], navodilo="Lisez attentivement le texte et complétez-le (un mot par espace).", poglavja=["zaimki_fr", "besedisce_fr"]),
        ],
    },
    2: {
        "A": [
            VF("Offres de voyages", [
                ("La première offre est valable toute l’année.", "F", "Le do konca januarja: »jusqu’à la fin du mois de janvier«."),
                ("C’est un séjour d’une semaine.", "F", "»Deux jours et deux nuits« – vikend."),
                ("Le prix de ce séjour s’élève à 180 euros.", "F", "»à 160 euros par personne«."),
                ("Le deuxième voyage nous emmène en Égypte.", "V", "»un séjour en Égypte«."),
                ("Ce séjour dure 15 jours.", "F", "»un programme de douze jours«."),
                ("Tout le séjour se passe à bord d’un bateau.", "F", "Križarjenje po Nilu je le del programa; tudi hoteli in mesta."),
                ("Seul le petit déjeuner est compris dans le prix.", "F", "»La pension complète est prévue«."),
                ("La troisième offre n’est valable que jusqu’au 10 mars.", "F", "»Jusqu’au 11 mars«."),
                ("C’est un voyage en Chine.", "V", "»un circuit en Chine«."),
                ("Tout est inclus dans le prix sauf la visite des musées.", "F", "»Tout est inclus dans le prix – les transports, les repas, les visites«."),
            ], navodilo="Écoutez attentivement l’enregistrement et indiquez si les affirmations suivantes sont vraies (V) ou fausses (F)."),
        ],
        "B": [
            REP("Crêpes et galettes", [
                ("Quel est le principal ingrédient qui différencie la galette de la crêpe?", "la farine", "»la farine, c’est la première différence«: ajdova za galete, pšenična za palačinke."),
                ("Quel goût a la garniture de la galette?", ["un goût salé", "un goût sucré", "un goût amer"], "A", "»destinée à recevoir une garniture salée«."),
                ("De combien de verres de lait la pâte est-elle composée?", ["de 2 verres", "de 3 verres", "de 4 verres"], "C", "»4 verres de lait, 3 œufs, 2 verres de farine«."),
                ("Combien de temps laisse-t-on reposer la pâte?", ["2 heures", "3 heures", "4 heures"], "A", "»deux petites heures«."),
                ("Que peut-on, en plus de l’eau, ajouter aux crêpes pour les rendre plus légères?", ["du beurre", "du citron", "de la bière"], "C", "»on peut les alléger avec de la bière«."),
                ("Que met-on sur les crêpes pour leur donner un plus bel aspect?", ["un jaune d’œuf", "un blanc d’œuf", "du beurre"], "C", "»le beurre fondu … lui donner une belle coloration«."),
                ("Dans la recette aux coquilles St Jacques, comment sont les Saint-Jacques?", ["entières", "coupées en morceaux", "coupées en tranches"], "B", "»vous les coupez en petits morceaux«."),
                ("Quel est le fruit qui, en plus du citron, entre dans la composition du dessert?", "la banane", "»des bananes coupées en dés«."),
            ], navodilo="Écoutez attentivement l’enregistrement et cochez la bonne réponse ou répondez aux questions."),
        ],
    },
    3: [
        PIS("Lettre personnelle", "Vous avez fait la connaissance d’une personne très intéressante. Vous écrivez une lettre à votre correspondant(e) français(e) "
            "pour lui parler des circonstances de cette rencontre. Vous décrirez brièvement cette personne en précisant pourquoi elle est si intéressante. "
            "Enfin, vous lui demanderez s’il (si elle) a déjà vécu une telle situation.", [], "100–120", [
            "## Zgradba pisma",
            ("Kraj, datum, nagovor.", "»Cher Lucas, / Chère Camille,«"),
            ("Okoliščine srečanja.", "Passé composé in imparfait: »Le mois dernier, j’étais à …, quand j’ai rencontré …«"),
            ("Kratek opis osebe in zakaj je zanimiva.", "»Elle est … / Ce qui m’a frappé(e), c’est …«"),
            ("Vprašanje prijatelju in pozdrav.", "»Est-ce que tu as déjà vécu une telle rencontre?« 100–120 besed."),
        ], 10),
        COMP("Dans une composition, vous traiterez un des deux sujets proposés.", [
            "Que signifie pour vous «réussir sa vie»?",
            "Partir pour faire des études à l’étranger. Quels en sont les avantages et les inconvénients?",
        ], "220–250", [
            "## Načrt za drugo temo (študij v tujini)",
            ("Uvod: vse več mladih študira v tujini (Erasmus).", "Postavi vprašanje."),
            ("Prednosti: jezik, samostojnost, nove kulture, zaposljivost.", "Primeri."),
            ("Slabosti: stroški, osamljenost, oddaljenost od družine, priznavanje študija.", "»En revanche, …«"),
            ("Sklep: lastno stališče.", "220–250 besed."),
            "Pri prvi temi razloži, kaj zate pomeni uspešno življenje (družina, delo, zdravje, prijatelji) in svoje mnenje podpri s primeri.",
        ], 20),
    ],
}
