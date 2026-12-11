# Francoščina, spomladanski rok 2018 (M181-261-1-1/2/3 osnovna, M181-262-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M181-261-1-4; razlage so naše.
LETO, ROK = 2018, "spomladanski"
DATUM = "sreda, 13. junij 2018"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m181-261-1-1/2018101013581358/?m=1539172693", 2: "https://www.ric.si/mma/m181-261-1-2/2018101013581458/?m=1539172694", 3: "https://www.ric.si/mma/m181-261-1-3/2018101013581523/?m=1539172695"},
    "VR": {1: "https://www.ric.si/mma/m181-262-1-1/2018101013581711/?m=1539172697", 2: "https://www.ric.si/mma/m181-262-1-2/2018101013581841/?m=1539172698", 3: "https://www.ric.si/mma/m181-262-1-3/2018101013581959/?m=1539172699"},
    "ocenjevanje": "https://www.ric.si/mma/m181-261-1-4/2018101013581612/?m=1539172696",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2018101113044418",
}
TOCKE = {("OR", 1): 46, ("OR", 2): 18, ("OR", 3): 35, ("VR", 1): 46, ("VR", 2): 18, ("VR", 3): 35}

VIRI = {
    "Fenêtre sur couple": ("Recenzija romana", "Predstavitev psihološkega trilerja »La fille du train«: Rachel z vlaka opazuje par in se zaplete v izginotje."),
    "La pop star Julien Doré": ("D’après: lesinrocks.com, 2013", "Intervju s pevcem Julienom Dorejem o albumu, živalih, Platiniju in filmu; dva odgovora sta odveč."),
    "Comment Christophe Colomb a-t-il découvert l’Amérique?": ("D’après: 1jour1actu.com, 2016", "Članek o Kolumbovem odkritju Amerike. Besedotvorje in izbirne vrzeli."),
    "À petits pas": ("D’après: Okapi Nº1025", "Pismo fanta, ki bi rad plesal, a mu oče ne dovoli, in odgovor. Glagoli v ustrezni obliki."),
    "Droit d’aller à l’école: la France peut mieux faire!": ("D’après: 1jour1actu.com, 2016", "Članek o pravici do šolanja v Franciji. Besedilo z vrzelmi (ena beseda)."),
    "«Divines»": ("Članek o filmu", "Predstavitev filma »Divines« režiserke Houde Benyamine in igralke Oulaye Amamra."),
    "Aliocha": ("Henri Troyat, «Aliocha»", "Odlomek iz romana: večerja ruskih emigrantov v Parizu, kjer najstnik Aliocha zavrača ruske skavte."),
    "L’été le plus sec depuis 57 ans": ("D’après: 1jour1actu.com, 2016", "Članek o suši in omejitvah porabe vode. Glagoli v ustrezni obliki."),
    "Comment entre-t-on dans le domaine de la littérature?": ("D’après: franceinfo junior", "Članek o tem, kako prvi roman pride do založbe. Besedotvorje in iskanje napak."),
    "Voyage sur les traces de nos origines": ("Članek o razstavi", "Članek o razstavi o izvoru človeka. Besedilo z vrzelmi (ena beseda)."),
    "Galilée": ("France Info, 16/1/2016", "Radijski prispevek o Galileu in njegovem procesu leta 1633."),
    "Hannibal": ("France Info, 8/2/2016", "Radijski prispevek o Hanibalovem pohodu čez Alpe s sloni."),
}

GALILEE = VF("Galilée", [
    ("En juin 1633, le personnage, présenté dans cet enregistrement, vit un moment très heureux.", "F", "Junija 1633 ga obsodijo."),
    ("Il est né en 1574.", "F", "Rodil se je leta 1564."),
    ("Jeune, il est attiré par la médecine.", "F", "»Passionné par la géométrie«."),
    ("Son père l’encourage à faire des études de médecine.", "V", "»Galilée suivra des études de médecine«."),
    ("Il commence sa carrière professionnelle comme professeur de mathématiques.", "V", "»en 1593, Galilée obtient une charge de professeur de mathématiques«."),
    ("À cette époque, il est passionné par plusieurs disciplines scientifiques.", "V", "Arhitektura, mehanika, astronomija."),
    ("Aucun scientifique avant lui n’avait étudié les phénomènes auxquels il s’est intéressé.", "F", "Kopernik stoletje pred njim."),
    ("Les résultats de ses travaux n’ont pas plu à l’Église.", "V", "»parmi les plus virulents, il y a l’Église«."),
    ("Lors de son procès, il est âgé de 60 ans.", "F", "»cet homme de 70 ans«."),
    ("Cet enregistrement présente le scientifique Galilée.", "V", "Galileo Galilei."),
], navodilo="Écoutez attentivement l’enregistrement et indiquez si les affirmations suivantes sont vraies (V) ou fausses (F).")

OR = {
    1: {
        "A": [
            REP("Fenêtre sur couple", [
                ("Le texte que vous venez de lire présente", ["un film de Spielberg.", "un thriller de Hitchcock.", "un roman anglais."], "C", "Članek predstavlja angleški roman."),
                ("Quel en est le titre?", "«La fille du train».", "»«La fille du train», par Paula Hawkins«."),
                ("Comment s’appelle le personnage principal?", "Rachel.", "»l’héroïne, Rachel, une éclopée de la vie«."),
                ("Qui observe-t-elle?", "Un couple. / Jason et Jess. / Tom et Megan (Hipwell). / Les habitants d’une maison.", "Ključ sprejme več odgovorov."),
                ("Dans quel but le fait-elle?", "Pour remplir le vide de son existence. / Pour s’occuper. / Pour oublier son passé.", "Sprejemljivo tudi: da si ustvari namišljene prijatelje."),
                ("Qu’est-ce qui arrive à Megan Hipwell?", "Elle disparaît.", "»elle apprend par les journaux la disparition de Jess, de son vrai nom Megan Hipwell«."),
                ("Que fait Rachel?", "Elle se mêle de l’enquête policière. / Elle devient actrice d’un drame réel.", "Sprejemljivo tudi: raziskuje Meganino izginotje."),
                ("De quel genre d’œuvre s’agit-il?", "D’un thriller (psychologique). / D’un thriller hitchcockien.", "»Dans ce thriller hitchcockien …«"),
                ("La protagoniste est une jeune femme", ["mariée et heureuse.", "délaissée et alcoolique.", "obsédée par les thrillers."], "B", "Rachel je zapuščena in pije."),
                ("Trouvez dans le texte l’équivalent de «elle rend la vie difficile».", "elle empoisonne la vie", "27. vrstica."),
            ], navodilo="Cochez la bonne réponse ou répondez aux questions."),
            REL("La pop star Julien Doré", {
                "A": "Prikrita homoseksualnost v nogometu; referenca na Beatle.", "B": "Besedilo pesmi se nanaša na šport.",
                "C": "Piše le v določenih trenutkih; sprožilec je bilo ljubezensko razočaranje.", "D": "Film je drug svet; raje piše glasbo za filme.",
                "E": "Odnos do živali; postal je vegetarijanec.", "F": "Ne veliko; pri delu posluša Kendricka Lamarja.",
                "G": "Rojen 1982; oče mu je podaril Platinijevo izkaznico.", "H": "To ga ne zanima; govori le o ljubezni.",
                "I": "Zaščitil se je z likom dendija.", "J": "Zelo malo bere.", "K": "»Ne me quitte pas« Jacquesa Brela.", "L": "Da, gleda veliko tekem.",
            }, [
                ("Toutes les chansons de ton nouvel album parlent de la même chose: la rupture amoureuse. Pourquoi?", "C", "»l’élément déclencheur a été une déception sentimentale«."),
                ("Tu cites très souvent des noms d’animaux… Pourquoi un tel bestiaire?", "E", "»Le rapport à ces êtres prend de l’importance dans ma vie.«"),
                ("Peux-tu citer quelques grandes chansons de rupture qui ont marqué ta vie?", "K", "»Ne me quitte pas« ga pretrese."),
                ("Tu n’écoutes pas beaucoup de pop française?", "F", "»Pas énormément.«"),
                ("Est-ce que pour toi une chanson ne peut parler que d’amour? …", "H", "»Mon seul champ lexical, c’est le discours amoureux.«"),
                ("Tu étais enfant quand Michel Platini était une star du foot, non?", "G", "»Oui, je suis né en 1982.«"),
                ("Tu t’intéresses au foot?", "L", "»Beaucoup, oui.«"),
                ("Pourquoi parles-tu de Platini au féminin?", "A", "»C’est une référence aux Beatles … «Michel, ma belle…»«."),
                ("Tu lis beaucoup?", "J", "»Très peu.«"),
                ("Tu as toujours envie de tourner des films en tant que comédien?", "D", "»C’est vraiment un monde différent, le cinéma.« Odveč sta B in I."),
            ], navodilo="Reliez les questions (marquées par des chiffres) aux réponses (marquées par des lettres). Attention: il y a plus de réponses que de questions."),
        ],
        "B": [
            MOT("Comment Christophe Colomb a-t-il découvert l’Amérique?", [
                ("arriver", "arrivée", "»l’arrivée du célèbre explorateur«."),
                ("nombre", "nombreux", "»de nombreux voyages«."),
                ("Europe", "européens", "Pridevnik ob »les pays« (m. sp. mn.)."),
            ], navodilo="1.1 Complétez les espaces vides par le terme convenable tiré de la même famille de mots que les mots en italique.", poglavja=["besedisce_fr"]),
            TLC("Comment Christophe Colomb a-t-il découvert l’Amérique?", [
                (["lui", "il", "eux"], "A", "Poudarjeni zaimek po predlogu: selon lui."),
                (["qui", "où", "dont"], "B", "Kraj: les Indes, où se pratique …"),
                (["Ø", "l’", "d’"], "C", "»avoir besoin d’argent« (brez člena)."),
                (["l’", "les", "lui"], "A", "»aider quelqu’un«: neposredni predmet l’."),
                (["ses", "leur", "leurs"], "A", "En lastnik (Kolumb), več odkritij: ses découvertes."),
            ], navodilo="1.2 Continuez à lire le texte et cochez la bonne réponse.", poglavja=["zaimki_fr"]),
            MOT("À petits pas", [
                ("répondre", "répondre", "»pour te répondre«: nedoločnik."),
                ("Se calmer", "Calme-toi", "Velelnik povratnega glagola."),
                ("mettre", "mettent (sprejemljivo: mettront)", "Sedanjik, 3. oseba množine."),
                ("Choisir", "Choisis", "Velelnik 2. osebe ednine."),
                ("devoir", "dois", "»le respect que je dois à ton père«."),
                ("prendre", "prend / prendra / prendrait", "Ključ sprejme več časov."),
                ("suffire", "suffit / suffira / suffirait", "Ključ sprejme več časov."),
                ("savoir", "sait", "Sedanjik, 3. oseba ednine."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses.", poglavja=["sedanjik_fr"]),
            TL("Droit d’aller à l’école: la France peut mieux faire!", [
                ("le", "Datum: célébrée le 20 novembre."),
                ("par (sprejemljivo: dans)", "Trpnik: publié par le Défenseur des droits."),
                ("à", "»à partir de 6 ans«."),
                ("qui", "»ceux qui vivent«."),
                ("Parmi / Chez", "»Parmi les enfants de 6 à 12 ans«."),
                ("de", "»plus de 50 000«."),
                ("aux", "»par rapport aux enfants«."),
                ("depuis", "»augmente depuis 20 ans«."),
                ("pour", "Namen: pour améliorer."),
                ("que (sprejemljivo: si)", "»s’assurer que …«"),
            ], navodilo="Lisez attentivement le texte et complétez-le (un mot par espace).", poglavja=["besedisce_fr", "zaimki_fr"]),
        ],
    },
    2: {
        "A": [GALILEE],
        "B": [
            REP("Hannibal", [
                ("De qui est-il question dans cet enregistrement?", "D’Hannibal.", "Kartažanski vojskovodja."),
                ("Quel âge a-t-il lors de la capitulation de sa cité?", "Six ans.", "»Hannibal n’a que six ans«."),
                ("En l’an 220 avant notre ère, cette cité occupe presqu’intégralement", ["l’Italie.", "l’Espagne.", "le nord de l’Afrique."], "B", "»qui occupent la majeure partie de l’Espagne«."),
                ("L’éternelle rivale de cette cité est", ["Carthage.", "Rome.", "le Dauphiné."], "B", "»cet ennemi héréditaire«: Rim."),
                ("Cette campagne débute en", ["208.", "210.", "218."], "C", "»Au mois de juin 218«."),
                ("Lors de cette campagne, il traverse en dernier", ["les Alpes.", "les Pyrénées.", "la Provence."], "A", "»… puis le Dauphiné et enfin les Alpes«."),
                ("Dans son armée, il y a aussi", ["14 éléphants.", "40 éléphants.", "42 éléphants."], "B", "»ses 40 éléphants«."),
                ("Lors de cette traversée,", ["tous les éléphants arrivent à destination.", "un seul éléphant arrive à destination.", "aucun éléphant n’arrive à destination."], "B",
                 "»un seul est arrivé vivant en Italie«."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions suivantes ou cochez la bonne réponse."),
        ],
    },
    3: [
        PIS("Courriel", "Vous avez décidé de devenir végétarien. Vous écrivez un mél à votre correspondant(e) français(e). Vous lui expliquerez d’abord "
            "la raison de votre choix. Vous mentionnerez également un grand changement suite à cette décision. Vous décrirez ensuite votre plat végétarien "
            "préféré. Vous mentionnerez enfin la réaction de vos proches face à votre décision.", [], "120–150", [
            "## Zgradba e-sporočila",
            ("Nagovor in novica.", "»J’ai décidé de devenir végétarien(ne) …«"),
            ("Razlog za odločitev.", "Živali, zdravje, okolje."),
            ("Velika sprememba.", "»Depuis, je cuisine moi-même …«"),
            ("Najljubša vegetarijanska jed.", "Sestavine z delnim členom."),
            ("Odziv bližnjih in pozdrav.", "120–150 besed."),
        ], 15),
        COMP("Dans une composition, vous traiterez un des deux sujets proposés.", [
            "Comment faire, selon vous, pour se sentir bien à l’école?",
            "Habiter chez ses parents le plus longtemps possible: quel bonheur! Commentez cette affirmation.",
        ], "220–250", [
            "## Načrt za drugo temo (bivanje pri starših)",
            ("Uvod: mladi ostajajo doma vse dlje.", "Postavi vprašanje."),
            ("Prednosti: denar, udobje, družina.", "Primeri."),
            ("Slabosti: manj samostojnosti, pravila, odvisnost.", "»En revanche, …«"),
            ("Sklep: lastno stališče.", "220–250 besed."),
            "Pri prvi temi predlagaj, kaj pripomore k dobremu počutju (odnosi s sošolci in profesorji, prostori, urnik, dejavnosti).",
        ], 20),
    ],
}

VR = {
    1: {
        "A": [
            CPL("«Divines»", [
                ("Le texte présente le film «Divines», sa …… Houda Benyamina et l’une des actrices.", "réalisatrice (sprejemljivo: créatrice)", "Houda Benyamina je film režirala."),
                ("En 2016, ce long-métrage obtient …… au Festival de Cannes.", "la Caméra d’or", "Nagrada za prvenec."),
                ("Le film raconte une histoire émouvante se passant ……", "en banlieue / dans un bidonville / dans une cité", "»tire de la réalité de la banlieue un drame«."),
                ("… et dont le personnage principal mène une vie ……", "dure / difficile / ennuyeuse / pauvre / misérable", "Dounia v soseski le zapravlja čas."),
                ("Ce qui rend ce film vraiment appréciable, ce n’est pas l’originalité du thème traité mais ……", "l’art et la manière de le raconter (sprejemljivo: l’interprétation, un humanisme bouleversant)", "Članek hvali način pripovedovanja in igro, ne izvirnosti teme."),
                ("Comme la personnalité de l’actrice est …… de celle de l’héroïne", "différente / aux antipodes / l’opposée", "»était aux antipodes de moi, bonne élève«."),
                ("La jeune comédienne débute sa carrière sur les planches grâce à ……", "sa sœur / Houda Benyamina", "Združenje Mille visages je ustanovila njena sestra."),
                ("… afin de permettre à de nombreux jeunes …… de banlieue d’accéder au monde du cinéma.", "talents", "»la mise en relation des talents émergents«."),
                ("Pour pouvoir obtenir le rôle de Dounia, Oulaya Amamra doit …… Houda Benyamina", "convaincre / persuader", "»fait pour la convaincre: de la boxe, de la musculation…«"),
                ("Trouvez dans le texte l’équivalent de «ressemblant à un homme».", "avec ses allures de mec", "25. vrstica."),
            ], navodilo="1.1 Complétez les phrases par des informations que vous aurez trouvées dans le texte. 1.2 Répondez à la question conformément à la consigne."),
            REP("Aliocha", [
                ("Le titre qui résumerait le mieux cet extrait est", ["«Fierté de la jeunesse russe».", "«Réalité décevante des exilés russes».", "«Attachement à la nouvelle patrie»."], "B",
                 "Emigranti, nekoč ugledni, so zdaj taksisti in vratarji."),
                ("Le sujet principal au début de la conversation est", ["le problème d’intégration des immigrés russes.", "la politique française en général.", "la rémunération des Français."], "A",
                 "Spori med emigranti, težko iskanje dela v Parizu."),
                ("Mme Goutouïev avoue qu’elle se sent bien au travail grâce à", ["son caractère.", "une ouvrière française.", "un ancien combattant français."], "C",
                 "Delovodja se je leta 1918 boril v Odesi."),
                ("Pendant le dîner, Alexis/Aliocha", ["participe à la conversation.", "est très intéressé par cette conversation.", "s’ennuie beaucoup."], "C",
                 "»il avait déjà entendu cent fois ces considérations«."),
                ("Pour les Goutouïev, la principale valeur éducative de leurs enfants est", ["le patriotisme.", "la culture générale enseignée au lycée.", "le choix d’un passe-temps approprié."], "A",
                 "»le culte de la patrie«."),
                ("Quant à l’inscription de leur fils au camp des scouts russes, les parents d’Alexis/Aliocha sont", ["sceptiques.", "intéressés.", "d’accord."], "A",
                 "Mati in oče ga nežno zagovarjata."),
                ("À l’égard de cette discussion entre les adultes, Alexis/Aliocha se sent", ["à l’aise.", "indifférent.", "inquiet."], "C", "»il suait d’angoisse«."),
                ("Hélène Fedorovna", ["conseille son fils dans ses passe-temps.", "défend son fils.", "condamne la réaction de son fils."], "B",
                 "»Je ne crois pas qu’Aliocha trouve du plaisir à ce genre de passe-temps!«"),
                ("Trouvez l’équivalent de «c’est un gros mangeur».", "il a un bon coup de fourchette", "20. vrstica."),
                ("Trouvez l’équivalent de «être d’accord avec».", "donner raison à", "43. vrstica."),
            ], navodilo="2.1 Cochez la bonne réponse. 2.2 Trouvez dans le texte les équivalents des expressions suivantes."),
        ],
        "B": [
            MOT("L’été le plus sec depuis 57 ans", [
                ("se réduire", "se réduisent", "Sedanjik, 3. oseba množine."),
                ("ne pas venir", "ne vienne pas", "Po »pour que« subjonctif."),
                ("pouvoir", "peut", "»Chaque département peut«."),
                ("être encouragé", "est encouragée", "Trpnik, ujemanje z »la population«."),
                ("ne pas être autorisé", "ne sont pas autorisés", "Trpnik, ujemanje z »les agriculteurs«."),
                ("devoir", "devrait", "Pogojnik za verjetnost."),
                ("craindre", "craignent", "Sedanjik glagola craindre."),
                ("avoir", "auront (sprejemljivo: vont avoir)", "Prihodnost."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses.", poglavja=["sedanjik_fr", "subjonctif_fr", "prihodnjik_pogojnik_fr"]),
            MOT("Comment entre-t-on dans le domaine de la littérature?", [
                ("corriger", "correction", "Naslov romana: »La correction«."),
                ("littérature", "littéraire", "»la rentrée littéraire«."),
                ("jeune", "jeunesse", "»livres pour la jeunesse«."),
            ], navodilo="2.1 Complétez par le terme convenable tiré de la même famille de mots.", poglavja=["besedisce_fr"]),
            FAU("Comment entre-t-on dans le domaine de la littérature?", [
                (1, "son premier roman", "leur", "Več avtorjev: leur premier roman."),
                (3, "des milliers des écrivains", "d’", "Po izrazu količine: des milliers d’écrivains."),
                (4, "sont très connu", "connues", "Ujemanje s »quelques-unes« (ž. sp. mn.)."),
                (7, "leur ont envoyé", "envoyés", "Predmet »que« (les livres) stoji pred avoir: envoyés."),
                (12, "Tous ces questions", "Toutes", "»questions« je ženskega spola."),
            ], navodilo="2.2 Dans le texte il y a cinq fautes – aux lignes 1, 3, 4, 7 et 12. Ces fautes ne sont ni des fautes d’orthographe ni des fautes de ponctuation. Repérez-les et corrigez-les. (Vsak neustrezen popravek se oceni z −1 točko.)"),
            TL("Voyage sur les traces de nos origines", [
                ("fermé / clos", "Muzej je bil šest let zaprt zaradi prenove."),
                ("objets / œuvres / éléments / installations", "»plein d’objets en rapport avec l’homme«."),
                ("que", "Vprašalni zaimek v vlogi povedkovega določila: que vont-ils devenir?"),
                ("mais", "»pas … uniquement mais …«"),
                ("découvrir / voir / trouver", "»des visites permettent de découvrir les œuvres«."),
                ("plus", "»vieux de plus de 25 000 ans«."),
                ("te / nous / qui", "»Des installations … te proposent«."),
                ("que", "»ce que nous sommes«."),
                ("sujet / thème", "»sur ce sujet«."),
                ("dont", "»faire partie de« → dont."),
            ], navodilo="Lisez le texte et complétez-le (un mot par espace).", poglavja=["besedisce_fr", "zaimki_fr"]),
        ],
    },
    2: {
        "A": [GALILEE],
        "B": [
            REP("Hannibal", [
                ("De qui est-il question dans cet enregistrement?", "D’Hannibal.", "Kartažanski vojskovodja."),
                ("Quel âge a-t-il lors de la capitulation de sa cité?", "Six ans.", "»Hannibal n’a que six ans«."),
                ("Quel pays la cité d’Hannibal occupe-t-elle presque intégralement en 220?", "L’Espagne.", "»la majeure partie de l’Espagne«."),
                ("Quelle est l’éternelle rivale de cette cité?", "Rome.", "»contre son pire ennemi«."),
                ("En quelle année cette campagne débute-t-elle?", "En 218.", "»Au mois de juin 218«."),
                ("Que traverse-t-il en dernier?", "Les Alpes.", "»et enfin les Alpes«."),
                ("Quels animaux y a-t-il dans son armée?", "Des éléphants.", "40 slonov."),
                ("Combien d’éléphants arrivent à destination?", "Un seul.", "»un seul est arrivé vivant en Italie«."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions suivantes."),
        ],
    },
    3: [
        PIS("Lettre personnelle", "Napišite osebno pismo v Franciji živeči starejši sorodnici, ki ste jo spoznali pred kratkim, ko je prvič obiskala vašo družino "
            "v Sloveniji. Omenite ji, da nameravate po uspešno zaključeni maturi letošnje poletje dva tedna preživeti v Parizu. Opišite ji, kako ste si del denarja "
            "za potovanje prislužili sami, drugi del pa so vam podarili starši. Prosite jo za nekaj koristnih nasvetov (npr. najem sobe, hrana, oblačila …) v zvezi "
            "z vašim bivanjem v francoski prestolnici. Seznanite jo tudi s svojimi željami: katere znamenitosti bi radi obiskali in zakaj.", [], "150–180", [
            "## Zgradba pisma",
            ("Kraj, datum, vljuden nagovor (»Chère tante,«).", "Starejša sorodnica: vikanje ali tikanje po presoji, a vljudno."),
            ("Načrt: dva tedna v Parizu po maturi.", "Prihodnjik."),
            ("Denar: delo čez poletje in darilo staršev.", "Passé composé: »J’ai travaillé …«"),
            ("Prošnja za nasvete (soba, hrana, obleka).", "»Pourriez-vous me conseiller …?«"),
            ("Želje: znamenitosti in zakaj.", "Pozdrav; 150–180 besed."),
        ], 15),
        COMP("Dans une composition, vous traiterez le sujet proposé.", [
            "«Alors je pensai que, par sa mort, – une fois de plus – Anne se distinguait de nous», dit Cécile. Argumentez cette affirmation en vous appuyant "
            "sur des exemples tirés du roman et donnez votre point de vue sur Anne.",
        ], "250–300", [
            "## Načrt",
            ("Uvod: kdo je Anne in kaj pomeni njena smrt.", "Teza."),
            ("Anne kot drugačna: red, inteligenca, zadržanost proti lahkotnemu življenju Cécile in očeta.", "Konkretni prizori."),
            ("Smrt: dostojanstven odhod brez obtoževanja, ki ga Cécile razume kot še en dokaz njene drugačnosti.", "Citati."),
            ("Tvoje mnenje o Anne.", "250–300 besed."),
        ], 20, delo="Françoise Sagan: «Bonjour tristesse»"),
    ],
}
