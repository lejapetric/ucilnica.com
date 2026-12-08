# Francoščina, spomladanski rok 2014 (M141-261-1-1/2/3 osnovna, M141-262-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M141-261-1-4; razlage so naše.
LETO, ROK = 2014, "spomladanski"
DATUM = "sreda, 11. junij 2014"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m141-261-1-1/2014100714443134/?m=1412685871", 2: "https://www.ric.si/mma/m141-261-1-2/2014100714443236/?m=1412685872", 3: "https://www.ric.si/mma/m141-261-1-3/2014100714443360/?m=1412685873"},
    "VR": {1: "https://www.ric.si/mma/m141-262-1-1/2014100714443536/?m=1412685875", 2: "https://www.ric.si/mma/m141-262-1-2/2014100714443614/?m=1412685876", 3: "https://www.ric.si/mma/m141-262-1-3/2014100714443712/?m=1412685877"},
    "ocenjevanje": "https://www.ric.si/mma/m141-261-1-4/2014100714443403/?m=1412685874",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2014100714480837",
}
TOCKE = {("OR", 1): 44, ("OR", 2): 16, ("OR", 3): 30, ("VR", 1): 44, ("VR", 2): 16, ("VR", 3): 30}

VIRI = {
    "Le boulanger de l’Élysée": ("D’après: jeuneafrique.com, 2010", "Portret pariškega peka Djibrila Bodiana, ki peče najboljšo bageto v Parizu."),
    "Amélie Nothomb: «Je suis une mystique sans religion»": ("D’après: lexpress.fr, 2010", "Intervju s pisateljico Amélie Nothomb o pisanju; dva odgovora sta odveč."),
    "Béatrice Martin, surnommée Cœur de pirate": ("D’après: Okapi Nº886", "Intervju s kanadsko pevko Cœur de pirate. Izbirne vrzeli in besedotvorje."),
    "Paul-Henri De La Rue, snowboarder français": ("Članek o deskarju", "Deskar na snegu se spominja poškodbe v mladosti. Glagoli v preteklem času."),
    "Comment gagner de l’argent de poche?": ("D’après: Okapi Nº893", "Bralsko pismo o žepnini in odgovor. Besedilo z vrzelmi (ena beseda)."),
    "Sandra Fuentes: Une relation émotionnelle avec la langue française": ("D’après: Le français dans le monde, Nº367", "Portret mehiške profesorice francoščine Sandre Fuentes."),
    "No et moi": ("Delphine de Vigan, «No et moi»", "Odlomek iz romana: Lou se spominja rojstva in smrti sestrice Thaïs."),
    "La Môme de Paris": ("D’après: Chez nous, vol. 50/2007", "Življenjepis Édith Piaf. Glagoli v preteklem času."),
    "Le film 2012: la fin du monde?": ("D’après: Okapi Nº886", "Članek o prerokbah o koncu sveta. Besedotvorje in sopomenke."),
    "Prêts pour l’âge adulte?": ("D’après: Okapi Nº896", "Članek o obredih prehoda v odraslost. Besedilo z vrzelmi (ena beseda)."),
    "Idées de voyage": ("France Info, 22/6/2008", "Radijski prispevek s ponudbami: Bordeaux, Zaragoza, Libanon."),
    "La Thaïlande": ("France Info, 18/4/2009", "Radijska »beseda tedna« o zgodovini Tajske in imenu Bangkoka."),
}

VOYAGES = VF("Idées de voyage", [
    ("La première offre est un séjour en France.", "V", "Bordeaux."),
    ("On y découvre la fabrication du fromage.", "F", "Gre za vinogradništvo (»le fruit de la vigne«)."),
    ("Dans la deuxième offre, l’exposition mentionnée dure jusqu’au 14 septembre.", "V", "»qui se tient jusqu’au 14 septembre à Saragosse«."),
    ("L’hôtel proposé se trouve en dehors de la ville de Saragosse.", "F", "»à deux pas du centre historique«."),
    ("Cette ville a été fondée au Moyen Âge.", "F", "»ancienne ville romaine«."),
    ("On peut y admirer deux cathédrales.", "V", "»dont deux cathédrales«."),
    ("Le journaliste propose enfin un voyage aux États-Unis.", "F", "Tretja ponudba je Libanon."),
    ("Il présente deux séjours dans ce pays, le deuxième coûte 950 euros.", "F", "950 € stane prvi, krožno potovanje 1200 €."),
], navodilo="Écoutez attentivement l’enregistrement et indiquez si les affirmations suivantes sont vraies (V) ou fausses (F).")

OR = {
    1: {
        "A": [
            REP("Le boulanger de l’Élysée", [
                ("Où travaille Djibril Bodian?", "Dans la boulangerie Le Grenier à pain (à Paris, rue des Abbesses).", "Ključ sprejme več navedb kraja."),
                ("Quelle récompense lui a-t-on décernée en 2010?", "Le Grand Prix de la meilleure baguette artisanale de Paris.", "»il a reçu, le 22 mars dernier, le Grand Prix …«"),
                ("Après cet événement, que met-il dans la vitrine de son magasin?", "Une coupure de presse accompagnée de sa photo.", "»une coupure de presse accompagnée de la photo du jeune lauréat«."),
                ("Quel est son client le plus connu?", "(Le Palais de) l’Élysée. / Le Président (de la République).", "Je uradni dobavitelj predsedniške palače."),
                ("Enfant, à quoi s’intéressait-il surtout?", "À la mécanique (et aux voitures).", "»ce sont la mécanique et les voitures qui l’attiraient«."),
                ("La carrière de qui a-t-il choisi de suivre?", "Celle de son père.", "»Il règle ses pas sur ceux de son père«."),
                ("En quelle année a-t-il commencé à travailler?", "En 2005.", "»En 2005, il est embauché par Michel Galloyer«."),
                ("Que fait-il pour se distraire?", "Il se plonge dans les livres et projette des voyages.", "Sanja o Baliju, Vietnamu, Mehiki."),
                ("Quel est son grand projet professionnel?", "Prendre la gérance de la boulangerie, la racheter et se mettre à son compte.", "»Mon but, c’est d’avoir les mains libres.«"),
            ], navodilo="Lisez attentivement le texte, puis répondez aux questions."),
            REL("Amélie Nothomb: «Je suis une mystique sans religion»", {
                "A": "Seveda; brez muz ne bi napisala 69 rokopisov.", "B": "Z branjem; brala je od tretjega leta.",
                "C": "Ne, nikoli; vstane ob štirih in piše.", "D": "Zelo mlada, pri 17 letih; prej je pisala pisma.",
                "E": "Težko reči; vsaka knjiga ima svojega »zavetnika«.", "F": "Domišljija omogoča povedati več resnic.",
                "G": "Pomagati ljudem najti smisel življenja.", "H": "Nobeni rojstvi nista enaki; nastanejo iz skoraj nič.",
                "I": "Na roko, v šolske zvezke, brez popravkov.", "J": "Založnik ima razloge biti zadovoljen.",
                "K": "Nekega dne se bo zgodilo; morda bo celo vesela.",
            }, [
                ("À quel moment avez-vous commencé à écrire?", "D", "»Très jeune, à l’âge de dix-sept ans.«"),
                ("Pourquoi la fiction vous semble-t-elle plus intéressante que la réalité?", "F", "»l’imagination permet de dire beaucoup plus de vérités«."),
                ("Quels sont les écrivains qui vous ont influencée?", "E", "»chacun de mes livres se place sous le patronage principal d’un romancier«."),
                ("Comment écrivez-vous?", "I", "»À la main, sur des cahiers d’écolier«."),
                ("Prenez-vous des notes?", "C", "»Non, jamais.«"),
                ("Comment naît un roman d’Amélie Nothomb?", "H", "»Il n’y a pas deux naissances qui se ressemblent.«"),
                ("Croyez-vous à l’inspiration?", "A", "»Bien sûr … si les muses ne m’avaient pas aidée?«"),
                ("D’après vous, quel est le rôle de l’écrivain?", "G", "»Aider les gens à trouver un sens à leur vie.«"),
                ("Envisagez-vous que votre popularité cesse d’un coup, sans explication?", "K", "»Ça se produira donc un jour«. Odveč sta B in J."),
            ], navodilo="Reliez les questions (marquées par des chiffres) aux réponses (marquées par des lettres). Attention: il y a plus de réponses que de questions."),
        ],
        "B": [
            TLC("Béatrice Martin, surnommée Cœur de pirate", [
                (["d’", "ø", "à"], "C", "»ressembler à quelqu’un«."),
                (["doux", "douce", "doucement"], "B", "Pridevnik ob »Sa voix« (ž. sp.)."),
                (["pour", "dans", "en"], "C", "Trajanje dejanja: en quelques mois."),
                (["sortir", "sorti", "sortant"], "A", "»pour + nedoločnik«."),
                (["Ta", "Ton", "Tienne"], "B", "Pred samostalnikom ž. sp. na samoglasnik: Ton adolescence."),
                (["meilleur", "le mieux", "mieux"], "C", "Prislov ob »se sentir«: se sentir mieux."),
            ], navodilo="1.1 Lisez attentivement le texte et cochez la bonne réponse.", poglavja=["zaimki_fr", "besedisce_fr"]),
            MOT("Béatrice Martin, surnommée Cœur de pirate", [
                ("réception", "recevoir", "»je suis seule à recevoir les attaques«: nedoločnik."),
                ("chanter", "chansons", "»écrire des chansons«."),
            ], navodilo="1.2 Complétez les espaces vides par le terme convenable tiré de la même famille de mots que le mot en italique.", poglavja=["besedisce_fr"]),
            MOT("Paul-Henri De La Rue, snowboarder français", [
                ("se faire", "s’est fait", "Enkratno dejanje; povratni glagol z être, brez ujemanja, ker neposredni predmet (trois fractures) sledi glagolu."),
                ("rester", "est resté", "Zaključeno obdobje (»Pendant un an«)."),
                ("être", "a été (sprejemljivo: était)", "Zaključeno obdobje šestih mesecev."),
                ("ne pas perdre", "n’a pas perdu", "Zaključeno dejanje."),
                ("ne pas pouvoir", "ne pouvait pas", "»pendant qu’«: stanje v teku."),
                ("se battre", "se battait", "Odvisni govor v preteklosti, sočasnost."),
                ("ne pas avoir", "n’avait pas", "Odvisni govor v preteklosti, sočasnost."),
                ("connaître", "a connu", "Celotno obdobje kariere, zaključeno."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses au passé.", poglavja=["passe_compose_fr", "imparfait_fr"]),
            TL("Comment gagner de l’argent de poche?", [
                ("qu’", "»ce qu’ils doivent faire«."),
                ("ton (sprejemljivo: cet / notre)", "»les jeunes de ton âge«."),
                ("pour", "»trop jeune pour travailler«."),
                ("te", "»pouvoir te payer un tee-shirt« (povratni glagol se payer)."),
                ("leur", "»demander à quelqu’un«: tu leur as demandé."),
                ("l’", "»ils ne te l’ont pas avoué« (to)."),
                ("la", "»faire la vaisselle«."),
                ("eux (sprejemljivo: ça / cela)", "»Pour eux« (starše)."),
                ("S’", "»S’ils ne changent pas d’avis«."),
                ("aux", "»proposer ses services aux voisins«."),
            ], navodilo="Lisez attentivement le texte et complétez-le (un mot par espace).", poglavja=["zaimki_fr", "cleni_fr"]),
        ],
    },
    2: {
        "A": [VOYAGES],
        "B": [
            REP("La Thaïlande", [
                ("La Thaïlande se trouve dans", ["le sud-est de l’Asie.", "le sud-ouest de l’Asie.", "le nord-est de l’Asie."], "A", "»Ce pays du sud-est asiatique«."),
                ("Le nom Thaï signifie", ["terre des oliviers.", "terre des hommes libres.", "ville des anges."], "B", "»le mot Thaï … signifie «homme libre»«."),
                ("Ils s’installent principalement", ["en bord de mer.", "autour d’un fleuve.", "autour d’un lac."], "B", "»autour du plus puissant fleuve de la région, le Menam«."),
                ("Les Européens commencent à faire du commerce dans ce pays au", ["XVe siècle.", "XVIe siècle.", "XVIIe siècle."], "B", "»À partir des premières années du XVIème siècle«."),
                ("Au XVIIe siècle, les représentants du Siam sont reçus par", ["Louis XIII.", "Louis XIV.", "Louis XV."], "B", "»reçue très officiellement par Louis XIV à Versailles«."),
                ("Ce pays reçoit son appellation actuelle en", ["1738.", "1838.", "1938."], "C", "»en 1938, … le nom de Siam est définitivement remplacé«."),
                ("La région autour de la capitale est caractérisée par", ["un grand nombre d’oliviers.", "un grand nombre de palmiers.", "un grand nombre de cactus."], "A", "»dans cette région poussent de nombreux oliviers«."),
                ("Le nom de la capitale signifie", ["ville des hommes libres.", "ville des anges.", "ville du soleil."], "B", "»Krungthep, ce qui signifie la ville des anges«."),
            ], navodilo="Écoutez attentivement l’enregistrement et cochez la bonne réponse."),
        ],
    },
    3: [
        PIS("Lettre personnelle", "Vous avez perdu un objet que vous aimiez beaucoup. Vous écrivez une lettre à votre correspondant(e) français(e). Vous mentionnerez "
            "l’endroit où s’est passée cette mésaventure, vous décrirez cet objet et vous expliquerez pourquoi vous l’aimiez tellement. Vous lui décrirez enfin vos "
            "sentiments après cet événement.", [], "100–120", [
            "## Zgradba pisma",
            ("Kraj, datum, nagovor.", "»Chère Léa, / Cher Hugo,«"),
            ("Kje se je zgodilo.", "Passé composé: »J’ai perdu … dans le bus …«"),
            ("Opis predmeta in zakaj ti je bil tako ljub.", "Imparfait: »C’était un cadeau de …«"),
            ("Občutki in pozdrav.", "100–120 besed."),
        ], 10),
        COMP("Dans une composition, vous traiterez un des deux sujets proposés.", [
            "Le plus beau cadeau que j’aie reçu",
            "Aujourd’hui, les jeunes ne peuvent plus se passer des réseaux sociaux tels que Facebook. Commentez cette affirmation en présentant les avantages et "
            "les inconvénients de ces réseaux sociaux.",
        ], "220–250", [
            "## Načrt za drugo temo (družbena omrežja)",
            ("Uvod: mladi in Facebook.", "Postavi vprašanje."),
            ("Prednosti: stiki, informacije, organizacija.", "Primeri."),
            ("Slabosti: odvisnost, zasebnost, nadlegovanje.", "»En revanche, …«"),
            ("Sklep: lastno stališče.", "220–250 besed."),
            "Pri prvi temi opiši darilo, priložnost in zakaj ti toliko pomeni (passé composé in imparfait).",
        ], 20),
    ],
}

VR = {
    1: {
        "A": [
            VF("Sandra Fuentes: Une relation émotionnelle avec la langue française", [
                ("Le texte parle d’une enseignante de français à l’étranger.", "V", "Mehičanka, ki poučuje francoščino v Mehiki."),
                ("Lors de son premier séjour en France, Sandra a travaillé dans la capitale.", "F", "Bila je asistentka v Limogesu."),
                ("Elle a d’abord trouvé les Français peu accueillants.", "V", "»Les Français ne se livrent pas facilement.«"),
                ("Sandra a commencé à apprendre le français pour faire plaisir à sa mère.", "F", "»Un défi contre sa mère qui voulait qu’elle apprenne l’anglais«."),
                ("La personne qui l’a passionnée pour cette langue était sa professeure de français.", "V", "»une professeure de français hors norme«."),
                ("Sandra voulait depuis toujours être enseignante.", "F", "»Je ne voulais pas enseigner. J’avais choisi la traduction«."),
                ("Lors de ses premiers cours, les élèves ne la prenaient pas au sérieux.", "V", "»personne ne faisait attention à moi«."),
                ("Outre l’enseignement, Sandra s’engage aussi dans d’autres projets.", "V", "Mediateka, gradivo, blog združenja, aktivizem."),
                ("Elle est persuadée qu’avec les adolescents il faut savoir s’adapter.", "V", "»il faut improviser autre chose ou anticiper«."),
                ("Quand les élèves terminent leurs études secondaires, elle n’a plus de contact avec eux.", "F", "»certains reviennent pour la remercier«."),
            ], navodilo="Indiquez si les informations suivantes sont vraies (V) ou fausses (F)."),
            REP("No et moi", [
                ("Le titre qui résumerait le mieux cet extrait serait", ["Une famille sans problèmes.", "Un souvenir d’enfance heureux.", "Un souvenir d’enfance bouleversant."], "C", "Smrt sestrice Thaïs."),
                ("La mère de la narratrice était tombée enceinte. La narratrice", ["s’en réjouissait.", "était indifférente.", "était jalouse."], "A", "Spremlja razvoj zarodka, pripravlja oblačila."),
                ("La petite fille se souvient de la grossesse de sa mère comme d’une période", ["ennuyeuse.", "heureuse.", "très triste."], "B", "Šampanjec, počitnice v gorah, priprave."),
                ("Pour la narratrice, la naissance de sa sœur est", ["un événement normal.", "un miracle.", "un événement stressant."], "B", "»rien … ne me paraîtra plus incroyable que ça«."),
                ("Au moment d’écrire le texte, elle regarde les photos de sa sœur", ["avec sa mère.", "avec sa grand-mère.", "en cachette."], "C", "»Maman serait folle si elle me surprenait.«"),
                ("Peu de temps après la naissance de Thaïs,", ["la mère est retombée enceinte.", "la petite sœur est morte.", "le père a déménagé."], "B", "Mati jo najde mrtvo; pogreb."),
                ("Après cet événement inattendu,", ["la mère a repris son travail.", "la narratrice a grandi prématurément.", "le père et la mère se sont séparés."], "B",
                 "»une maturité inquiétante«."),
                ("Trouvez dans le texte l’équivalent de «il n’est pas permis de s’en souvenir et d’en parler».", "ils sont interdits dans la mémoire et dans les mots", "40. vrstica."),
            ], navodilo="2.1 Cochez la bonne réponse. 2.2 Trouvez dans le texte l’équivalent de l’expression."),
        ],
        "B": [
            MOT("La Môme de Paris", [
                ("sortir", "est sortie (sprejemljivo: sortait)", "Pomožnik être; ujemanje z Édith."),
                ("ne pas avoir", "n’avaient pas", "Opis stanja."),
                ("être confié", "a été confiée (sprejemljivo: avait été / était confiée)", "Trpnik; ujemanje z Édith."),
                ("souffrir", "souffrait", "»alors que«: stanje v teku."),
                ("retourner", "est retournée", "Pomožnik être; ujemanje."),
                ("vivre", "vivait", "Opis v odvisnem stavku."),
                ("obtenir", "a obtenu", "Zaključeno dejanje."),
                ("la / rendre", "l’ont rendue", "Ujemanje s predhodnim neposrednim predmetom »l’« (Piaf)."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses au passé.", poglavja=["passe_compose_fr", "imparfait_fr"]),
            MOT("Le film 2012: la fin du monde?", [
                ("détruire", "destruction", "»cette destruction«."),
                ("réel", "réalité", "»En réalité«."),
                ("vente", "vendre", "»pour + nedoločnik«."),
                ("expliquer", "explications", "»les explications les plus bizarres«."),
                ("sinonim: lutter", "résister", "»tente de résister aux cataclysmes«."),
                ("sinonim: sujet", "thème", "»sur le thème de la fin du monde«."),
                ("sinonim: largement", "à grande échelle", "»la rumeur à grande échelle«."),
                ("sinonim: en changeant", "en détournant", "»en détournant leurs conclusions«."),
            ], navodilo="2.1 Complétez les espaces vides par le terme de la même famille de mots. 2.2 Trouvez dans le texte les synonymes.", poglavja=["besedisce_fr"]),
            TL("Prêts pour l’âge adulte?", [
                ("peuples (sprejemljivo: indigènes)", "»Chez certains peuples du monde«."),
                ("enfance", "»de l’enfance à l’âge adulte«."),
                ("devenir (sprejemljivo: être)", "»pour devenir rapidement adultes«."),
                ("lequel", "Predlog + oziralni zaimek za »un stage« (m. sp. ed.)."),
                ("tout (sprejemljivo: vite / rapidement)", "»tout ce qu’ils doivent savoir«."),
                ("prêts (sprejemljivo: mûrs / préparés)", "»prêts pour la vie d’adulte«."),
                ("animaux (sprejemljivo: bêtes / espèces)", "»des animaux sauvages (puma, serpents)«."),
                ("dans (sprejemljivo: pour)", "»dans leurs sociétés«."),
                ("leurs", "»leurs parents« (več lastnikov)."),
                ("pendant (sprejemljivo: durant)", "»vivre pendant des semaines«."),
            ], navodilo="Lisez attentivement le texte et complétez-le (un mot par espace).", poglavja=["besedisce_fr", "zaimki_fr"]),
        ],
    },
    2: {
        "A": [VOYAGES],
        "B": [
            REP("La Thaïlande", [
                ("Dans quelle partie de l’Asie la Thaïlande se trouve-t-elle?", "Dans le sud-est (de l’Asie).", "»Ce pays du sud-est asiatique«."),
                ("Que signifie le nom Thaï?", "Homme libre.", "»signifie «homme libre»«."),
                ("Outre les Chinois, quel autre peuple a obligé les Thaïs à quitter leur pays d’origine?", "Les Mongols.", "»puis par les Mongols de Kubilai Khan«."),
                ("À quel siècle les Européens commencent-ils à faire du commerce dans ce pays?", "Au XVIème siècle.", "»À partir des premières années du XVIème siècle«."),
                ("Quel roi de France reçoit les représentants du Siam au XVIIème siècle?", "Louis XIV.", "»reçue … par Louis XIV à Versailles«."),
                ("En quelle année ce pays reçoit-il son appellation actuelle?", "En 1938.", "»en 1938«."),
                ("Par quel arbre la région autour de la capitale de ce pays est-elle caractérisée?", "Par l’olivier.", "»poussent de nombreux oliviers«."),
                ("Que signifie le nom de la capitale en langue thaï?", "La ville des anges.", "»Krungthep, ce qui signifie la ville des anges«."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions suivantes."),
        ],
    },
    3: [
        PIS("Lettre personnelle", "Revija za najstnike vsebuje rubriko Entre filles – entre garçons, v katero pišejo mladi o svojih težavah. Prebrali ste sporočilo: "
            "«Comment être sûr que je plais aux filles? J’aimerais le savoir car, sans cela, je n’ose pas leur demander de sortir avec moi.» Valentin, 16 ans. "
            "V obliki osebnega pisma svetujte mladeniču, kaj naj stori. Opišite svojo izkušnjo ali izkušnjo svojih znancev/prijateljev v podobnih okoliščinah, "
            "napišite tudi svoje mnenje ter ga spodbudite k reševanju težave.", [], "150–180", [
            "## Zgradba pisma",
            ("Kraj, datum, nagovor (»Cher Valentin,«).", "Tikanje."),
            ("Nasvet.", "»À ta place, je …«, »N’aie pas peur de …«"),
            ("Lastna izkušnja ali izkušnja prijatelja.", "Passé composé in imparfait."),
            ("Mnenje in spodbuda; pozdrav.", "150–180 besed."),
        ], 10),
        COMP("Dans une composition, vous traiterez le sujet proposé.", [
            "No et Lou vivent leur solitude différemment. Commentez cette affirmation en vous appuyant sur des exemples tirés du roman et donnez aussi votre point "
            "de vue sur les deux héroïnes.",
        ], "250–300", [
            "## Načrt",
            ("Uvod: obe dekleti sta osamljeni.", "Teza."),
            ("Lou: osamljena med sošolci in doma, zateka se v knjige in poskuse.", "Konkretni prizori."),
            ("No: osamljena na ulici, brez doma in družine, nezaupljiva.", "Primeri iz romana."),
            ("Tvoje mnenje o obeh junakinjah.", "250–300 besed."),
        ], 20, delo="Delphine de Vigan: «No et moi»"),
    ],
}
