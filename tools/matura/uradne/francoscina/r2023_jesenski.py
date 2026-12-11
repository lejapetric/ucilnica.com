# Francoščina, jesenski rok 2023 (M232-261-1-1/2/3, samo osnovna raven; višje ravni ta rok ni bilo). Naloge RIC,
# rešitve po navodilih za ocenjevanje M232-261-1-4; razlage so naše.
LETO, ROK = 2023, "jesenski"
DATUM = "sobota, 26. avgust 2023"
RIC = {
    "OR": {1: "https://www.ric.si/mma/M232-261-1-1.pdf/20240328120052/?m=1711623652", 2: "https://www.ric.si/mma/M232-261-1-2.pdf/20240328120053/?m=1711623652", 3: "https://www.ric.si/mma/M232-261-1-3.pdf/20240328120054/?m=1711623652"},
    "ocenjevanje": "https://www.ric.si/mma/M232-261-1-4.pdf/20240328120055/?m=1711623652",
    "posnetek": "https://www.ric.si/mma_bin.php?id=20240329121619",
}
TOCKE = {("OR", 1): 46, ("OR", 2): 18, ("OR", 3): 35}

VIRI = {
    "Cyprien veut devenir le «premier vieux de YouTube»": ("D’après: lepoint.fr, 2017",
        "Članek o francoskem jutuberju Cyprienu, ki ima več kot deset milijonov naročnikov."),
    "Il lance son «Foodtruck», génial!": ("D’après: hygiene-securite-alimentaire.fr, 2021",
        "Intervju s Thomasom, ki je po izkušnji v Kaliforniji v Franciji odprl tovornjak s hrano; vprašanja je treba povezati z odgovori (dva sta odveč)."),
    "C’est quoi, le métier de berger?": ("D’après: 1jour1actu.com, 2021", "Kratek članek o poklicu pastirja v gorah. Najprej izbirne vrzeli, nato besedotvorje."),
    "Suis-je nulle de ne pas boire?": ("D’après: Okapi N°949", "Pismo petnajstletnice, ki je ne vabijo na zabave, ker ne pije, in odgovor svetovalke. Glagoli v oklepajih (brez preteklih časov)."),
    "Marylou est tiktokeuse": ("D’après: ptitlibe.liberation.fr, 2020", "Portret mlade tiktokerke Marylou. Besedilo z vrzelmi (ena beseda)."),
    "Charles Feeney": ("franceinfo, «L’étoile du jour»", "Radijski prispevek o ameriškem milijarderju Charlesu Feeneyju, ki je podaril vse svoje premoženje."),
    "Le monastère royal de Brou": ("franceinfo, «Carte postale»", "Radijski prispevek o kraljevem samostanu Brou v Bourg-en-Bresse in zgodbi Margarete Avstrijske."),
}

OR = {
    1: {
        "A": [
            REP("Cyprien veut devenir le «premier vieux de YouTube»", [
                ("Les vidéos que Cyprien publie sur YouTube sont", ["des vidéos humoristiques.", "des vidéos humoristiques et des vidéos sérieuses.", "des vidéos sérieuses."], "A",
                 "»ses vidéos à l’humour bon enfant«, skeči o šoli in reklamah."),
                ("Dans le futur, il voudrait", ["changer complètement sa manière de travailler.", "continuer avec ses activités de youtubeur.", "devenir écrivain."], "B",
                 "»j’espère que je serai encore sur YouTube … on continue comme ça«."),
                ("Pour lui, travailler pour une chaîne de télé, c’est", ["garder une partie de son autonomie.", "garder toute son autonomie.", "perdre son autonomie."], "C",
                 "Pri televiziji »l’on perd complètement son indépendance«."),
                ("Le financement de ses projets", ["ne lui pose aucun problème.", "lui pose des problèmes.", "lui pose parfois des problèmes."], "A",
                 "»Je gagne bien ma vie, je peux financer mes projets.«"),
                ("Cyprien filme ses vidéos", ["seul.", "en duo.", "avec ses collaborateurs."], "C", "»écrit en solo mais tourne ses vidéos avec une équipe«."),
                ("Quel public est son plus grand fan selon un sondage?", "Les 7-14 ans.", "»personnalité préférée des 7-14 ans«."),
                ("Pour quelle occasion a-t-il fait des vidéos avec ses admirateurs?", "Pour fêter son passage aux dix millions d’abonnés.",
                 "»Il a fêté son passage aux dix millions d’abonnés en filmant ses fans.«"),
                ("D’où provient la famille de Cyprien?", "De Roumanie.", "»il est d’origine roumaine«."),
                ("Pourquoi Cyprien n’a-t-il pas terminé son parcours scolaire?", "Pour vivre d’humour sur Internet.", "»il a abandonné ses études pour vivre d’humour sur Internet«."),
                ("Quelle est sa plus grande peur liée à son travail?", "De ne plus avoir d’idées.", "»Si un jour je n’ai plus d’idées, ça va être très désagréable.«"),
            ], navodilo="Cochez la bonne réponse ou répondez aux questions."),
            REL("Il lance son «Foodtruck», génial!", {
                "A": "Sploh ne; dolgo in zapleteno, veliko birokracije.", "B": "Po petih letih je prodal delež in se vrnil v Francijo.",
                "C": "Tovornjak s hrano je našel svoje mesto v mestih.", "D": "Inštitut Paul Bocuse, nato restavracija v Santa Monici.",
                "E": "Drugi tovornjak v Annecyju.", "F": "Najpomembnejša sta sprejem in postrežba.",
                "G": "Alternativa hitri hrani, lokalni dobavitelji.", "H": "Najtežje je bilo najti primerno mesto.",
                "I": "Ameriški živinorejci, ki so hranili kavboje.", "J": "Turisti, domačini, delavci, učenci.",
                "K": "Vse mora biti postavljeno za red in higieno.", "L": "Upa, da bo to opogumilo druge.",
            }, [
                ("Avez-vous suivi une formation spéciale dans le domaine de la restauration?", "D", "»Je me suis inscrit à l’Institut Paul Bocuse …«"),
                ("Avez-vous décidé, après votre expérience américaine, de revenir dans votre pays natal?", "B", "»Effectivement … suis rentré en France.«"),
                ("Vous avez monté un ‘Food truck’ en France. Quel en est le concept?", "G", "»L’idée, c’est d’offrir une alternative à la restauration rapide.«"),
                ("Qui est à l’origine de l’idée d’un ‘camion gourmet’?", "I", "»Les éleveurs américains étaient les premiers …«"),
                ("La réalisation de votre propre projet était-elle facile?", "A", "»Pas du tout! Elle a été longue et très compliquée!«"),
                ("Quelle a été l’étape la plus difficile dans ce projet?", "H", "»Le plus dur, c’était de trouver un emplacement convenable.«"),
                ("Y a-t-il des particularités en ce qui concerne l’intérieur de votre camion?", "K", "»Tout dans le camion doit être positionné d’une certaine façon.«"),
                ("Qui sont vos clients?", "J", "»Surtout des touristes, des vacanciers, des locaux …«"),
                ("Qu’est-ce que vous appréciez le plus quand vous allez vous-même au restaurant?", "F", "»L’accueil et le service sont importants pour moi.«"),
                ("Avez-vous des projets pour l’avenir?", "E", "»Nous pensons ouvrir un deuxième Foodtruck à Annecy.« Odveč sta C in L."),
            ], navodilo="Reliez les questions (marquées par des chiffres) aux réponses (marquées par des lettres). Attention: il y a plus de réponses que de questions."),
        ],
        "B": [
            TLC("C’est quoi, le métier de berger?", [
                (["leurs", "ses", "leur"], "A", "Pastirji (ces gardiens, množina) in več psov: leurs chiens."),
                (["de", "des", "ø"], "A", "Za »des milliers« stoji »de«: des milliers de moutons."),
                (["en", "dans", "à"], "B", "»dans une école de bergers«."),
                (["au", "de", "à"], "C", "»Du printemps à l’automne«: od … do."),
                (["meilleur", "meilleure", "mieux"], "B", "Pridevnik ob »l’herbe« (ž. sp.): l’herbe est meilleure."),
                (["que", "qui", "dont"], "B", "Poudarjalna zgradba z osebkom: c’est le berger qui prépare."),
            ], navodilo="Lisez le texte et cochez la bonne réponse.", poglavja=["besedisce_fr", "zaimki_fr"]),
            MOT("C’est quoi, le métier de berger?", [
                ("libre", "liberté", "»en liberté«: samostalnik za predlogom."),
                ("informatique", "informaticien", "Poklic v vrsti z »instituteur«: informaticien."),
            ], navodilo="Continuez à lire et complétez les espaces vides par les termes convenables tirés de la même famille de mots que les mots en italique.",
               poglavja=["besedisce_fr"]),
            MOT("Suis-je nulle de ne pas boire?", [
                ("conseiller", "conseiller", "Za »Pouvez-vous me« stoji nedoločnik."),
                ("savoir", "sais", "Tu sais: présent."),
                ("pouvoir", "peut / pourrait", "Osebek »L’absorption d’alcool« (ednina)."),
                ("montrer", "montre", "Osebek »La dernière enquête« (ednina)."),
                ("connaitre", "connait / connaît / connaissent", "»la moitié des moins de 16 ans«: ujemanje z »la moitié« ali s »jeunes«."),
                ("boire", "buvant", "Za »en« stoji gérondif: en buvant."),
                ("être", "est", "C’est un acte immature."),
                ("ne rien avoir", "n’as rien", "Zanikanje »ne … rien« okoli glagola: tu n’as rien à regretter."),
            ], navodilo="Lisez attentivement le texte, puis inscrivez les formes convenables des verbes entre parenthèses à la place indiquée. Attention: n’utilisez pas les temps du passé.",
               poglavja=["sedanjik_fr"]),
            TL("Marylou est tiktokeuse", [
                ("par", "Trpnik: suivie par 2 millions de personnes (sprejemljivo tudi »de«)."),
                ("où", "Oziralni prislov za kraj: ce réseau social où l’on peut poster."),
                ("s’", "Povratni glagol s’amuser: pour s’amuser."),
                ("qui", "Poudarjalna zgradba z osebkom: c’est le côté créatif qui lui plaît."),
                ("au", "»au lycée«."),
                ("pour", "Namen: pour faire l’école à la maison."),
                ("à", "»à cause du harcèlement«."),
                ("En", "Pred mesecem: en juin."),
                ("à", "penser à quelque chose."),
                ("de", "Za »beaucoup« stoji »de«: beaucoup de choses."),
            ], navodilo="Lisez le texte et complétez-le (un mot par espace).", poglavja=["besedisce_fr", "zaimki_fr"]),
        ],
    },
    2: {
        "A": [
            VF("Charles Feeney", [
                ("Le personnage présenté possédait une fortune de 8 milliards de dollars.", "V", "»huit milliards de dollars de fortune«."),
                ("Il y a 48 ans, il s’est promis de donner toute sa fortune aux autres.", "F", "Obljuba je stara 38 let."),
                ("Il est devenu milliardaire grâce à une chaîne de restauration rapide.", "F", "Obogatel je z brezcarinskimi trgovinami Duty Free Shoppers."),
                ("Il a secrètement transféré son argent vers le fonds Atlantic Philanthropies.", "V", "»Secrètement, sans le dire à personne«."),
                ("Il a donné tout son argent en même temps.", "F", "»n’a pas tout donné en même temps … million par million«."),
                ("Il a donné une partie de sa fortune aux hôpitaux au Vietnam.", "V", "»270 pour les hôpitaux au Vietnam«."),
                ("Il a consacré 700 millions de dollars à l’éducation.", "F", "700 milijonov za zdravje, 3,7 milijarde za izobraževanje."),
                ("Il n’a jamais fait de dons anonymes.", "F", "»Chuck Feeney n’a fait que des dons anonymes.«"),
                ("Il possède deux maisons à San-Francisco.", "F", "Hiše nima, le dvosobno stanovanje (»un deux pièces«)."),
                ("Il dit qu’il ne déteste pas l’argent.", "V", "»Je ne déteste pas l’argent.«"),
            ], navodilo="Écoutez attentivement l’enregistrement et indiquez si les affirmations suivantes sont vraies (V) ou fausses (F)."),
        ],
        "B": [
            REP("Le monastère royal de Brou", [
                ("Quel est le style architectural du monastère présenté dans l’enregistrement?", "Le gothique (flamboyant).", "»un chef-d’œuvre gothique flamboyant«."),
                ("À quel âge Marguerite d’Autriche est-elle devenue veuve?", "À 24 ans.", "»Marguerite fut veuve à 24 ans«."),
                ("À quel monument le monastère est-il comparé?", ["Au Palais des Papes.", "À l’abbaye du Mont Saint-Michel.", "Au Taj Mahal."], "C", "»un Taj Mahal à la française«."),
                ("Comment était le monastère à l’origine?", ["Grandiose.", "Petit.", "Royal."], "B", "»qui n’était à l’origine qu’un petit prieuré bénédictin«."),
                ("Pour qui les moines devaient-ils prier?", ["Pour le prince décédé.", "Pour l’empereur.", "Pour Marguerite d’Autriche."], "A", "»prier pour le prince enterré«."),
                ("En plus des sculptures et des vitraux, que peut-on admirer à l’intérieur du monastère?", ["Les tableaux.", "Les fresques.", "Les tombeaux."], "C",
                 "»les fameux tombeaux de Marguerite d’Autriche …«"),
                ("Depuis 2014, le nombre de visites a", ["doublé.", "baissé.", "triplé."], "A", "»Sa fréquentation a doublé depuis.«"),
                ("L’entrée au festival est gratuite", ["pour tout le monde.", "pour les moins de 16 ans.", "pour les moins de 26 ans."], "C", "»gratuit pour les moins de 26 ans«."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions suivantes ou cochez la bonne réponse."),
        ],
    },
    3: [
        PIS("Réponse au courrier des lecteurs", "Dans la rubrique «Courrier des lecteurs» où les lecteurs exposent leurs problèmes et demandent conseil, "
            "vous venez de lire le message suivant:\n\n«Mes parents m’ont proposé de faire un séjour linguistique en Angleterre cet été pour améliorer mon "
            "niveau d’anglais mais j’ai un peu peur d’y aller. Déjà quand je dois parler en classe, je suis bloquée et j’ai un grand problème avec la "
            "prononciation. Pendant le séjour, je devrais rester dans une famille d’accueil mais je ne sais pas comment je vais pouvoir communiquer avec "
            "eux parce qu’ils ne parlent pas français.» Juliette, 17 ans\n\nVous répondez à Juliette en lui écrivant d’abord pourquoi vous comprenez bien "
            "sa situation. Vous lui présentez deux avantages d’un séjour linguistique à l’étranger et vous lui donnez un conseil pour améliorer sa "
            "prononciation de l’anglais et rendre la communication en anglais plus facile.", [], "120–150", [
            "## Zgradba odgovora",
            ("Nagovor: »Chère Juliette,«.", "Tikanje."),
            ("Razumevanje: tudi tebe je bilo strah govoriti v tujem jeziku.", "»Je te comprends, moi aussi j’avais peur de …«"),
            ("Dve prednosti bivanja v tujini (hiter napredek, nova kultura, samostojnost, prijatelji).", "»D’abord, … Ensuite, …«"),
            ("Nasvet za izgovarjavo in sporazumevanje (filmi s podnapisi, pesmi, ne bati se napak).", "»Je te conseille de …«"),
            ("Spodbuden zaključek.", "120–150 besed."),
        ], 15),
        COMP("Dans une composition, vous traiterez un des deux sujets proposés.", [
            "Comment peut-on lutter contre le stress au quotidien? Répondez à la question en vous appuyant sur des exemples concrets.",
            "La vie en ville, le bonheur absolu! Commentez cette affirmation.",
        ], "220–250", [
            "## Načrt za prvo temo (stres)",
            ("Uvod: stres med mladimi (šola, matura, družbena omrežja).", "Postavi vprašanje iz naslova."),
            ("1. način: gibanje in narava (tek, sprehod, šport).", "Konkreten primer iz svojega življenja."),
            ("2. način: organizacija časa in spanec.", "»Il est important de …«"),
            ("3. način: pogovor s prijatelji, hobiji, manj zaslonov.", "»Enfin, …«"),
            ("Sklep: povzetek in nasvet bralcu.", "220–250 besed."),
            "Pri drugi temi tehtaj prednosti mesta (kultura, prevoz, služba) in slabosti (hrup, onesnaženost, cene) ter zavzemi stališče do trditve.",
        ], 20),
    ],
}
