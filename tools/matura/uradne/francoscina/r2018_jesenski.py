# Francoščina, jesenski rok 2018 (M182-261-1-1/2/3 osnovna, M182-262-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M182-261-1-4; razlage so naše.
LETO, ROK = 2018, "jesenski"
DATUM = "četrtek, 30. avgust 2018"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m182-261-1-1/2019041007461584/?m=1554875175", 2: "https://www.ric.si/mma/m182-261-1-2/2019041007461615/?m=1554875176", 3: "https://www.ric.si/mma/m182-261-1-3/2019041007461749/?m=1554875177"},
    "VR": {1: "https://www.ric.si/mma/m182-262-1-1/2019041007461934/?m=1554875179", 2: "https://www.ric.si/mma/m182-262-1-2/2019041007462003/?m=1554875180", 3: "https://www.ric.si/mma/m182-262-1-3/2019041007462144/?m=1554875181"},
    "ocenjevanje": "https://www.ric.si/mma/m182-261-1-4/2019041007461803/?m=1554875178",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2019041510092320",
}
TOCKE = {("OR", 1): 46, ("OR", 2): 18, ("OR", 3): 35, ("VR", 1): 46, ("VR", 2): 18, ("VR", 3): 35}

VIRI = {
    "Connaissez-vous Gautier Capuçon?": ("Portret glasbenika", "Članek o violončelistu Gautierju Capuçonu, njegovem otroštvu v Savoji in družini."),
    "Daisy Ridley": ("D’après: Paris Match Nº3473", "Intervju z igralko Rey iz »Vojne zvezd«; dva odgovora sta odveč."),
    "Vianney: «Mes chansons sont optimistes et positives.»": ("D’après: 1jour1actu.com, 2016", "Intervju s pevcem Vianneyjem. Izbirne vrzeli in besedotvorje."),
    "Amour interdit": ("D’après: Okapi Nº1025", "Pismo dekleta, zaljubljenega v fanta najboljše prijateljice, in odgovor. Glagoli v ustrezni obliki."),
    "Des plages de sable de plus en plus petites": ("D’après: 1jour1actu.com", "Članek o izčrpavanju peska in krčenju plaž. Besedilo z vrzelmi (ena beseda)."),
    "Jérôme Attal: «Les écrivains sont les agents secrets de l’intime»": ("D’après: salon-litteraire.com", "Intervju s pisateljem Jérômom Attalom; dva odgovora sta odveč."),
    "La joueuse de go": ("Shan Sa, «La joueuse de go»", "Odlomek iz romana: mlada Kitajka na novoletnem plesu in nepričakovano prijateljstvo s sošolko Huong."),
    "Shimon Peres, prix Nobel de la paix, est mort": ("D’après: 1jour1actu.com, 2016", "Novica o smrti izraelskega politika. Glagoli v preteklih časih."),
    "J’ai été malade": ("D’après: Sempé-Goscinny, «Le petit Nicolas»", "Odlomek s premim govorom, ki ga je treba pretvoriti v odvisnega."),
    "Comment nourrir la population en 2050?": ("D’après: 1jour1actu.com", "Članek o prehrani svetovnega prebivalstva v prihodnosti. Besedilo z vrzelmi (ena beseda)."),
    "Mata Hari": ("France Info, 28/3/2016", "Radijski prispevek o plesalki in vohunki Mati Hari."),
    "«Spirit of St. Louis»": ("France Info", "Radijski prispevek o Lindberghovem poletu čez Atlantik leta 1927."),
}

MATA = VF("Mata Hari", [
    ("L’arrestation de Mata Hari a lieu en 1917.", "V", "»Ce dimanche 13 février 1917«."),
    ("Le vrai nom de Mata Hari était Margareta Hari.", "F", "Pravo ime: Margaretha Geertruida Zelle."),
    ("Ses parents voulaient qu’elle devienne danseuse.", "F", "Starši so ji namenili poklic učiteljice."),
    ("À 18 ans, elle se marie.", "V", "»à 18 ans … elle épouse un officier«."),
    ("Plus tard, le couple s’installe à Paris.", "F", "Par se razide; v Pariz gre sama."),
    ("Mata Hari y gagne sa vie en tant que peintre.", "F", "Slikarjem je pozirala kot model."),
    ("Le nom Hari vient de la langue javanaise.", "F", "»Hari qui signifie «œil du jour» en malais«."),
    ("Elle a une brillante carrière internationale.", "V", "Pariz, Madrid, Monte Carlo, Milanska scala."),
    ("Après la Première Guerre mondiale, elle mène la belle vie.", "F", "Ob vojni ostane brez pogodb in denarja."),
    ("Son nom d’espionne est H20.", "F", "»l’agent H21«."),
], navodilo="Écoutez attentivement l’enregistrement et indiquez si les affirmations suivantes sont vraies (V) ou fausses (F).")

OR = {
    1: {
        "A": [
            REP("Connaissez-vous Gautier Capuçon?", [
                ("Qui est Gautier Capuçon?", "Un violoncelliste. / Un musicien.", "»le violoncelliste de 35 ans«."),
                ("Avec qui collabore-t-il pendant des années?", "Avec son frère (Renaud).", "Duo z bratom, violinistom Renaudom Capuçonom."),
                ("Par quelle activité professionnelle complète-t-il son métier principal?", "Il donne des leçons de violoncelle. / Il dirige une master class. / Il est prof de musique.", "»Le maestro dirige … sa master class«."),
                ("Où passe-t-il son enfance?", "À Chambéry. / En Savoie.", "»C’est là qu’il est né, à Chambéry«."),
                ("Qu’est-ce qui lui arrive à l’âge de 14 ans?", "Il est admis au Conservatoire national (et part pour Paris).", "»À 14 ans, j’ai été admis au Conservatoire national«."),
                ("À cette époque-là, que fait-il en rentrant chez lui pendant les week-ends?", "Il fait plein d’activités (surtout du ski).", "»de faire plein d’activités, surtout du ski«."),
                ("Que n’apprécie-t-on pas dans sa famille?", "La gloire.", "»on ne vit pas pour la gloire«."),
                ("Depuis combien de temps connaît-il sa femme?", "Depuis 20 ans. / Depuis son adolescence. / Depuis l’âge de 15 ans.", "»je l’ai rencontrée au Conservatoire; j’avais 15 ans«."),
                ("De qui s’occupe-t-il de retour chez lui après ses tournées?", "De ses deux filles (Fée et Sissi).", "»ses deux petites filles, Fée et Sissi«."),
                ("Dans la phrase «Mon frère, Renaud, qui a cinq ans de plus que moi, en jouait déjà», à quoi le pronom «en» renvoie-t-il?", "Du violon.",
                 "»jouer de« + instrument: en = du violon."),
            ], navodilo="Répondez aux questions."),
            REL("Daisy Ridley", {
                "A": "Starši ju nikoli niso silili; podpirali so ju.", "B": "»Vojna zvezd« ni klasična hollywoodska produkcija.",
                "C": "Odraščala je, ko saga ni bila tako pomembna; bila je oboževalka brez pretiravanja.", "D": "Ne; sinhronizirala je risanko, januarja začne epizodo VIII.",
                "E": "Pet avdicij v sedmih mesecih v Londonu.", "F": "Seveda; podpisala je dogovor o zaupnosti.",
                "G": "Bila je navdušena in malo izgubljena; skupna večerja.", "H": "Da, ko jo je J. J. izbral; šok ob branju.",
                "I": "Razume zahtevne oboževalce.", "J": "Šola za uprizoritvene umetnosti; izjemen profesor, Macbeth.",
                "K": "Nič posebnega; dva prizora, na tretji avdiciji J. J. Abrams.", "L": "Nikoli ni imela plakatov na steni.",
            }, [
                ("Que représentait Star Wars dans votre enfance?", "C", "»J’étais fan sans être une inconditionnelle.«"),
                ("Comment avez-vous été recrutée?", "E", "»J’ai passé cinq auditions en sept mois«."),
                ("Que vous demandait-on?", "K", "»Rien de particulier. Au début, j’ai dû apprendre deux scènes.«"),
                ("Le casting s’est-il déroulé dans le plus grand secret?", "F", "»accord de confidentialité«."),
                ("Avez-vous pu lire l’intégralité du scénario?", "H", "»Oui, après que J.J. m’a choisie.«"),
                ("Comment se sent-on face à des personnages comme Luke Skywalker, Han Solo ou la princesse Leia?", "G", "»J’étais assez impressionnée à l’idée de les voir.«"),
                ("Quel genre d’enfance avez-vous eue?", "A", "»Mes parents n’ont jamais cherché à nous contraindre«."),
                ("À partir de quand avez-vous décidé de devenir actrice?", "J", "»J’ai eu le déclic, notamment en travaillant sur Macbeth.«"),
                ("Étiez-vous fan de comédiens ou de comédiennes?", "L", "»Je n’ai jamais été du genre à avoir des posters au mur.«"),
                ("Avez-vous tourné d’autres films depuis «Le réveil de la force»?", "D", "»Non. J’ai doublé une voix …« Odveč sta B in I."),
            ], navodilo="Reliez les questions (marquées par des chiffres) aux réponses (marquées par des lettres). Attention: il y a plus de réponses que de questions."),
        ],
        "B": [
            TLC("Vianney: «Mes chansons sont optimistes et positives.»", [
                (["entre", "parmi", "avec"], "B", "»parmi les grands noms« (med več)."),
                (["lui", "leur", "en"], "A", "Posredni predmet ednine: (on) lui a posé les questions."),
                (["Ø", "de", "à"], "B", "»ça me plaît de voir«."),
                (["aux", "les", "à"], "A", "»donner aux pauvres« (à + les)."),
                (["comme", "que", "parmi"], "B", "Primerjava: plus naïf que."),
                (["t’", "s’", "m’"], "C", "Govori sam o sebi: pour m’amuser."),
            ], navodilo="1.1 Lisez attentivement le texte et cochez la bonne réponse.", poglavja=["zaimki_fr"]),
            MOT("Vianney: «Mes chansons sont optimistes et positives.»", [
                ("jeu", "jouer", "»à observer ces chiens et à jouer avec eux«."),
                ("malheur", "malheureuses", "Pridevnik ob »histoires« (ž. sp. mn.)."),
            ], navodilo="1.2 Complétez les espaces vides par le terme convenable tiré de la même famille de mots que le mot en italique.", poglavja=["besedisce_fr"]),
            MOT("Amour interdit", [
                ("comprendre", "comprends", "Sedanjik, 1. oseba ednine."),
                ("savoir", "sait", "Sedanjik, 3. oseba ednine."),
                ("pouvoir", "pourras / peux / pourrais", "Ključ sprejme več časov."),
                ("se sentir", "te sens", "Povratni zaimek se ujema z osebo: tu te sens."),
                ("vouloir", "veux / voudrais", "»Ce que je veux dire«."),
                ("connaître", "connaissant", "Gérondif: en connaissant."),
                ("permettre", "permettra", "Prihodnost."),
                ("dire", "dis", "»je te le dis«."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses.", poglavja=["sedanjik_fr", "prihodnjik_pogojnik_fr"]),
            TL("Des plages de sable de plus en plus petites", [
                ("qui", "Oziralni zaimek v vlogi osebka."),
                ("à / pour", "»servir à bâtir«."),
                ("le / en", "»on va le chercher« (le sable)."),
                ("par / chaque", "»400 000 tonnes par jour«."),
                ("Quelles", "Vprašalni pridevnik ob »les conséquences«."),
                ("on", "»on ramasse le sable«."),
                ("Si / Quand / Lorsque", "Pogoj ali čas."),
                ("de", "»être en train de«."),
                ("pour", "Namen: pour sauver."),
                ("qu’", "Oziralni zaimek v vlogi predmeta: les maisons qu’on détruit."),
            ], navodilo="Lisez attentivement le texte et complétez-le (un mot par espace).", poglavja=["besedisce_fr", "zaimki_fr"]),
        ],
    },
    2: {
        "A": [MATA],
        "B": [
            REP("«Spirit of St. Louis»", [
                ("Quel est le nom de famille du héros présenté dans cet enregistrement?", "Lindbergh.", "Charles Augustus Lindbergh."),
                ("De quoi rêve-t-il quand il est jeune?", "D’être pilote. / De voler.", "»il ne rêve que d’une chose: voler«."),
                ("La somme offerte par Raymond Orteig pour l’exploit réalisé par ce héros est de", ["20.000 dollars.", "25.000 dollars.", "27.000 dollars."], "B", "»un prix de 25.000 dollars«."),
                ("Ce héros appelle son avion «Spirit of St. Louis», parce que St. Louis est", ["sa ville natale.", "la ville où il a fait ses études.", "la ville qui l’a aidé à réaliser son projet."], "C",
                 "»Aidé par des financiers de la ville de Saint-Louis«; rojen je v Detroitu."),
                ("En avril 1927,", ["son avion n’est pas encore terminé pour entreprendre son vol de test.", "son avion est presque terminé pour entreprendre son vol de test.",
                 "son avion est prêt à entreprendre son vol de test."], "C", "»tout est prêt au mois d’avril 1927«."),
                ("Il fait son vol de test", ["au Mexique.", "en France.", "aux États-Unis."], "C", "Od San Diega do New Yorka."),
                ("Il entreprend son projet le 20 mai 1927 à", ["7h52.", "7h54.", "7h57."], "A", "»À 7h52, ce vendredi 20 mai 1927«."),
                ("À Paris, lors de son atterrissage,", ["personne ne l’attend.", "quelques personnes seulement l’attendent.", "une foule l’attend."], "C", "Pričaka ga množica."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions suivantes ou cochez la bonne réponse."),
        ],
    },
    3: [
        PIS("Courriel", "Vous êtes dans un très bon lycée, mais vous ne voulez vraiment plus y rester. Vous écrivez un mél à votre correspondant(e) "
            "français(e). Vous décrirez d’abord le lycée que vous fréquentez. Vous expliquerez ensuite pourquoi vous voulez changer d’école. Vous parlerez "
            "enfin du moment où vous en avez parlé à vos parents et décrirez leur réaction face à votre décision.", [], "120–150", [
            "## Zgradba e-sporočila",
            ("Nagovor in uvod.", "Tikanje."),
            ("Opis gimnazije.", "Sedanjik: »Mon lycée est …«"),
            ("Zakaj želiš zamenjati šolo.", "»parce que …«"),
            ("Pogovor s starši in njihov odziv.", "Passé composé in imparfait: »Quand je leur en ai parlé, ils étaient …«"),
            ("Pozdrav.", "120–150 besed."),
        ], 15),
        COMP("Dans une composition, vous traiterez un des deux sujets proposés.", [
            "Quelles sont les activités qui vous détendent le plus?",
            "L’apparence (physique et vestimentaire) est très importante pour les jeunes. Commentez cette affirmation.",
        ], "220–250", [
            "## Načrt za drugo temo (videz pri mladih)",
            ("Uvod: družbena omrežja, moda, znamke.", "Postavi vprašanje."),
            ("Zakaj je videz pomemben: pripadnost skupini, samozavest, prvi vtis.", "Primeri."),
            ("Pasti: primerjanje, stroški, posmeh.", "»Cependant, …«"),
            ("Sklep: lastno stališče.", "220–250 besed."),
            "Pri prvi temi opiši dve ali tri dejavnosti (šport, glasba, narava) in zakaj te sprostijo.",
        ], 20),
    ],
}

VR = {
    1: {
        "A": [
            REL("Jérôme Attal: «Les écrivains sont les agents secrets de l’intime»", {
                "A": "Drugi avtorji ga bolj spodbujajo kot navdihujejo.", "B": "Bolj ko bere, manj se mu zdi, da zna pisati.",
                "C": "Biti skrivnosten; pisatelji so tajni agenti intime.", "D": "Bacon, Balthus: variacije na nekaj tem.",
                "E": "Zgodovina Francije, pripovedovana nezemljanom.", "F": "Odkar živi sam, ne more brez branja in pisanja.",
                "G": "Norost; težava prostora in vidnosti.", "H": "Odpor do resnosti; Henri je nastal, da bi zmotil sistem.",
                "I": "Nov roman za prihodnjo literarno jesen.", "J": "Veliko hodi po Parizu in si zapisuje v beležke.",
                "K": "Truffautova misel o pisateljih za pisalno mizo.", "L": "Zaenkrat ni predvideno.",
            }, [
                ("Parlez-nous de votre dernier roman si original; comment est-il né?", "E", "»L’idée de l’Histoire de France racontée aux extra-terrestres …«"),
                ("Que pensez-vous de la période automnale où est publiée la majorité des nouveaux livres?", "G", "»C’est de la folie furieuse!«"),
                ("Trouvez-vous parfois l’inspiration … chez d’autres auteurs?", "A", "»ils me stimulent plus qu’ils ne m’inspirent«."),
                ("Quel est votre rapport avec certains peintres célèbres?", "D", "»Bacon, Balthus…«"),
                ("Quelle est votre méthode de travail?", "J", "»Je marche beaucoup dans Paris«."),
                ("Pourriez-vous vous passer de lire ou d’écrire?", "F", "»je n’ai plus pu vivre sans l’un ni l’autre«."),
                ("Que signifie pour vous être écrivain?", "C", "»Nous sommes des agents secrets de l’intime.«"),
                ("Pourquoi tenez-vous un blog sous une identité imaginaire?", "H", "»Henri est arrivé pour contrarier le système.«"),
                ("Quels sont vos projets?", "I", "»Je sors mon nouveau roman dans quelques mois«."),
                ("Les écrits que vous publiez en ligne seront-ils retranscrits en livre?", "L", "»Pour le moment, ce n’est pas prévu.« Odveč sta B in K."),
            ], navodilo="Reliez les questions (marquées par des chiffres) aux réponses (marquées par des lettres). Attention: il y a plus de réponses que de questions."),
            REP("La joueuse de go", [
                ("Le thème principal de cet extrait est", ["le rapport entre la narratrice et sa sœur.", "la perception de la société européenne par la narratrice.", "la vie de la narratrice."], "B",
                 "Ples kot zahodni običaj in njen odnos do »cette société hypocrite et compassée«."),
                ("Pour le bal, la narratrice", ["met une tenue traditionnelle japonaise.", "se maquille discrètement.", "se fait faire un maquillage extravagant."], "C",
                 "»En une heure, je ne me reconnais plus.«"),
                ("La narratrice se rend au bal avec", ["sa mère.", "sa sœur et son mari.", "sa camarade de classe."], "B", "Sestra in svak."),
                ("La salle de danse est", ["modeste.", "luxueuse.", "sombre."], "B", "Kristalni lestenci, rdeči lakirani stebri."),
                ("Huong et la narratrice", ["fréquentent la même école.", "sont de très bonnes amies depuis longtemps.", "se voient pour la première fois au bal."], "A", "»Ma camarade de classe«."),
                ("La narratrice est soulagée parce que Huong", ["ne l’invite pas à sa table.", "ne s’aperçoit pas de sa présence.", "est habillée de la même manière qu’elle."], "C",
                 "»Je ne suis pas la seule à être une caricature.«"),
                ("La société européenne éveille chez la narratrice des sentiments", ["positifs.", "négatifs.", "neutres."], "B", "»mon hostilité envers cette société hypocrite«."),
                ("Après le bal, la narratrice invite Huong à la maison surtout pour", ["jouer une partie de go avec elle.", "lui montrer comment elle vit.", "en apprendre plus sur la vie de Huong."], "B",
                 "»je lui dévoile mon univers«."),
                ("Dans la phrase «À mon âge, une amitié en efface une autre», «en» renvoie à:", "amitié", "»une autre amitié«."),
                ("Trouvez dans le texte l’équivalent de «Je suis très émue».", "Mon cœur se serre.", "27. vrstica."),
            ], navodilo="2.1 Cochez la bonne réponse. 2.2 Répondez aux questions conformément aux consignes."),
        ],
        "B": [
            MOT("Shimon Peres, prix Nobel de la paix, est mort", [
                ("rendre", "ont rendu", "Enkratno dejanje: passé composé."),
                ("défendre", "a défendu", "Deležnik glagola défendre je »défendu«."),
                ("s’engager", "s’est engagé", "Povratni glagol z être."),
                ("devoir", "devait", "»devait poser les bases« (namen v preteklosti)."),
                ("recevoir", "a reçu", "Deležnik glagola recevoir je »reçu«."),
                ("être exterminé", "ont été exterminés / avaient été exterminés", "Trpnik, ujemanje s »6 millions (de juifs)«."),
                ("vivre", "vivaient", "Stanje: imparfait."),
                ("appartenir", "appartenait / avait appartenu", "Stanje pred ustanovitvijo Izraela."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses au passé.", poglavja=["passe_compose_fr", "imparfait_fr"]),
            TR("J’ai été malade", [
                ("Il a dit à maman: «Mettez-le à la diète.»", "Il a dit à maman (1) ______", "de me mettre à la diète", "Velelnik → de + nedoločnik; le → me."),
                ("Puis, il a ajouté: «Il doit se reposer.»", "Puis, il a ajouté (2) ______", "que je devais me reposer", "Présent → imparfait; il → je."),
                ("Maman m’a demandé: «Est-ce que tu as entendu …", "Maman m’a demandé (3) ______", "si j’avais entendu …", "Vprašanje da/ne → si; passé composé → plus-que-parfait."),
                ("… ce que le docteur a dit?»", "(4) ______", "… ce que le docteur avait dit", "Passé composé → plus-que-parfait."),
                ("Et elle a ajouté: «J’espère …", "Et elle a ajouté (5) ______", "qu’elle espérait …", "Présent → imparfait; je → elle."),
                ("… que tu vas être sage et obéissant.»", "(6) ______", "… que j’allais être sage et obéissant", "Futur proche → aller v imparfaitu."),
                ("Elle est sortie en nous disant: «Soyez sages!»", "Elle est sortie en nous disant (7) ______", "d’être sages", "Velelnik → de + nedoločnik."),
                ("«Quand est-ce qu’on se verra?» a demandé Alceste.", "En sortant, Alceste a demandé (8) ______", "quand on se verrait", "Futur → conditionnel; »est-ce que« odpade."),
            ], navodilo="Lisez attentivement ce texte, puis transformez le discours direct en discours indirect."),
            TL("Comment nourrir la population en 2050?", [
                ("personnes / gens", "»deux milliards de personnes en plus«."),
                ("riches / développés", "Nasprotje revnim regijam."),
                ("augmenter", "»va devoir augmenter«."),
                ("qui", "Oziralni zaimek v vlogi osebka."),
                ("manquer", "»pourraient manquer d’eau«."),
                ("douce / potable", "Razsoljevanje morske vode: eau douce."),
                ("Quel", "Vprašalni pridevnik."),
                ("en", "»riches en protéines«."),
                ("que", "Primerjava: six fois moins gourmands que les bovins."),
                ("Chacun / On", "Nedoločni zaimek kot osebek."),
            ], navodilo="Lisez attentivement le texte et complétez-le (un mot par espace).", poglavja=["besedisce_fr", "zaimki_fr"]),
        ],
    },
    2: {
        "A": [MATA],
        "B": [
            REP("«Spirit of St. Louis»", [
                ("Quel est le nom de famille du héros présenté dans cet enregistrement?", "Lindbergh.", "Charles Augustus Lindbergh."),
                ("De quoi rêve-t-il quand il est jeune?", "D’être pilote. / De voler.", "»il ne rêve que d’une chose: voler«."),
                ("Combien de dollars Raymond Orteig offre-t-il?", "25.000 dollars.", "»un prix de 25.000 dollars«."),
                ("Comment ce héros appelle-t-il son avion? «Spirit of ______ ______».", "St. Louis (sprejemljivo: Saint Louis)", "Po mestu, ki ga je financiralo."),
                ("Dans quel pays fait-il son vol de test?", "Aux États-Unis.", "Od San Diega do New Yorka."),
                ("Avant de pouvoir réaliser son exploit, que doit-il attendre?", "Le bon vouloir du ciel. / Le beau temps.", "»Il attend maintenant le bon vouloir du ciel.«"),
                ("À quel animal son avion est-il comparé?", "À un oiseau.", "V posnetku letalo primerjajo s ptico."),
                ("Dans quelle ville atterrit-il en 1927?", "À Paris.", "Polet New York – Pariz."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions suivantes."),
        ],
    },
    3: [
        PIS("Lettre personnelle", "Dans la rubrique «Courrier des lecteurs» vous venez de lire le message suivant:\n\n«Je me suis rendu compte que je ne connaissais "
            "rien de ma sœur, à part son prénom. Rien de son identité personnelle: ses goûts, amis, passions, idées… Elle ne me l’a jamais dit et je n’ai jamais su le "
            "deviner. Elle n’est que de deux ans mon aînée. Comment me rapprocher d’elle?» Alexis, 17 ans\n\nNapišite osebno pismo Alexisu, v katerem mu svetujte, "
            "kako naj pristopi k reševanju problema. Povejte mu, zakaj se to pogosto dogaja med bratom in sestro. Opišite svojo ali prijateljevo izkušnjo s podobnimi "
            "težavami. Dajte mu dva nasveta, kako bo sestro lažje spoznal in se ji približal.", [], "150–180", [
            "## Zgradba pisma",
            ("Nagovor »Cher Alexis,« in kako pristopiti k težavi.", "Tikanje."),
            ("Zakaj se to dogaja med bratom in sestro.", "Različni interesi, starost, zasebnost."),
            ("Lastna ali prijateljeva izkušnja.", "Passé composé in imparfait."),
            ("Dva nasveta.", "»Propose-lui de …«, »Intéresse-toi à …«; pozdrav; 150–180 besed."),
        ], 15),
        COMP("Dans une composition, vous traiterez le sujet proposé.", [
            "Cécile et Anne, les héroïnes du roman «Bonjour tristesse»: commentez leur attitude l’une envers l’autre tout en donnant votre point de vue sur leur relation.",
        ], "250–300", [
            "## Načrt",
            ("Uvod: dve različni ženski, Anne kot materinski lik in tekmica.", "Teza."),
            ("Anne do Cécile: skrb, red, prepoved Cyrila, zahteva po učenju.", "Konkretni prizori."),
            ("Cécile do Anne: občudovanje in odpor, načrt za ločitev para.", "Spletka z Elsou in Cyrilom."),
            ("Tvoje mnenje o odnosu.", "250–300 besed."),
        ], 20, delo="Françoise Sagan: «Bonjour tristesse»"),
    ],
}
