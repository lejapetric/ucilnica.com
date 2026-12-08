# Francoščina, spomladanski rok 2012 (M121-261-1-1/2/3 osnovna, M121-262-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M121-261-1-4; razlage so naše.
LETO, ROK = 2012, "spomladanski"
DATUM = "sreda, 13. junij 2012"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m121-261-1-1/2012101112430428/?m=1349952184", 2: "https://www.ric.si/mma/m121-261-1-2/2012101112430528/?m=1349952185", 3: "https://www.ric.si/mma/m121-261-1-3/2012101112430611/?m=1349952186"},
    "VR": {1: "https://www.ric.si/mma/m121-262-1-1/2012101112430831/?m=1349952188", 2: "https://www.ric.si/mma/m121-262-1-2/2012101112430957/?m=1349952189", 3: "https://www.ric.si/mma/m121-262-1-3/2012101112431058/?m=1349952190"},
    "ocenjevanje": "https://www.ric.si/mma/m121-261-1-4/2012101112430709/?m=1349952187",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2012101113010304",
}
TOCKE = {("OR", 1): 46, ("OR", 2): 18, ("OR", 3): 30, ("VR", 1): 45, ("VR", 2): 18, ("VR", 3): 30}

VIRI = {
    "La reine du crime sait se raconter avec humour mais garde sa part de mystère": ("D’après: lexpress.fr, 2010", "Članek o avtobiografiji Agathe Christie in spomini njenega vnuka Mathewa Pricharda."),
    "Bernard Pivot: «Je n’ai jamais pratiqué la lecture en diagonale»": ("D’après: lexpress.fr, 2011", "Intervju z literarnim voditeljem Bernardom Pivotom; dva odgovora sta odveč."),
    "À quoi ressemblera le lycée dans 20 ans?": ("D’après: Okapi Nº83", "Članek o šoli prihodnosti (elektronske kartice, digitalni pouk). Izbirne vrzeli in besedotvorje."),
    "Au Louvre, on admire encore l’héritage de Champollion": ("D’après: Okapi Nº897", "Članek o Champollionu in egipčanskem oddelku Louvra. Glagoli v preteklem času."),
    "L’argent de poche – à quoi ça te sert?": ("D’après: Okapi Nº839", "Izjave mladih o žepnini. Besedilo z vrzelmi (ena beseda)."),
    "La jubilation de la lecture; de Saint-Malo à Bamako": ("Le français dans le monde, Nº371", "Reportaža o javnem bralcu Marcu Rogerju, ki je z oslom prepotoval pot od Saint-Maloja do Bamaka."),
    "Abd Al Malik: Qu’Allah bénisse la France": ("Abd Al Malik, «Qu’Allah bénisse la France»", "Odlomek iz avtobiografije: šolski uspeh, branje in prvi stik s francoskim rapom."),
    "Qui est vraiment la Joconde?": ("D’après: 1jour1actu.com, 2011", "Članek o skrivnosti modela Mone Lize. Glagoli v preteklem času."),
    "Les métiers du bâtiment au féminin": ("D’après: Okapi Nº885", "Članek o dekletih v gradbenih poklicih. Iskanje napak in sopomenk."),
    "L’argent de poche": ("D’après: Okapi Nº839", "Članek o žepnini in njeni družbeni vlogi. Besedilo z vrzelmi (ena beseda)."),
    "Offres de voyages": ("France Info, 23/3/2008", "Radijski prispevek s štirimi turističnimi ponudbami: Corrèze, Madeira, Dubaj in reli evropskih prestolnic."),
    "L’Opéra Garnier": ("France Info, 30/11/2008", "Radijski prispevek o nastanku pariške Opere Garnier."),
}

VOYAGES = VF("Offres de voyages", [
    ("La première proposition est destinée aux amateurs de motos.", "F", "»pour les amateurs de randonnée à vélo«."),
    ("Plusieurs itinéraires sont proposés aux participants.", "V", "»chaque jour découverte des routes de Corrèze … des parcours allant de 50 à 100 km«."),
    ("Les participants seront logés en ville.", "F", "»un village de vacances … en plein cœur d’une forêt de chênes«."),
    ("Ce séjour dure un weekend.", "F", "»un séjour d’une semaine«, osem dni in sedem noči."),
    ("La deuxième destination, Madère, est connue pour ses fleurs.", "V", "»des fleurs splendides qui jaillissent un peu partout«."),
    ("Les participants seront logés chez l’habitant.", "F", "»une quinta, c’est-à-dire un ancien domaine réaménagé en hôtel«."),
    ("La troisième offre, Dubaï, coûte plus de 2000 euros.", "F", "»pour 1690 € TTC au lieu de 1900 €«."),
    ("Elle est valable de mai à juin.", "F", "»valable pour un départ le dimanche 27 avril«."),
    ("La dernière proposition inclut la traversée d’un seul pays.", "F", "Reli gre skozi Nemčijo, Poljsko, Rusijo, Ukrajino … do Italije."),
    ("Les participants se réunissent une fois par semaine pour se raconter leurs expériences.", "F", "»le soir tous les participants se retrouvent« – vsak večer."),
], navodilo="Écoutez attentivement l’enregistrement et indiquez si les affirmations suivantes sont vraies (V) ou fausses (F).")

OR = {
    1: {
        "A": [
            REP("La reine du crime sait se raconter avec humour mais garde sa part de mystère", [
                ("De qui parle le texte?", "D’Agatha Christie / d’une romancière anglaise / de la reine du crime.", "»On a tous en nous quelque chose d’Agatha Christie«."),
                ("Quel est le titre de son dernier livre dans lequel elle se présente?", "«La romancière et l’archéologue».", "Avtobiografija, ki jo je začela pisati leta 1950."),
                ("Comment était son enfance?", "Heureuse.", "»Des moments heureux (quand elle était petite)«."),
                ("Quel texte l’a fait connaître à ses débuts?", "«La mystérieuse affaire de Styles».", "Prvi rokopis, ki je našel založnika leta 1920."),
                ("Quel mystère a marqué sa vie personnelle?", "Sa disparition (pendant onze jours, en décembre 1926).", "»son étrange disparition pendant onze jours en décembre 1926«."),
                ("À quelle période de l’année créé-t-elle ses œuvres?", "Entre avril et juin / au printemps.", "»entre avril et juin elle écrivait son roman annuel«."),
                ("Discutait-elle de son œuvre en cours avec son entourage?", "Oui.", "Vsak večer je družini prebrala dve poglavji in spraševala, kdo je morilec."),
                ("Qui devinait toujours le nom de l’assassin?", "Son mari.", "»Il s’avérait qu’il était le seul à trouver le nom du meurtrier.«"),
                ("Qui doit donner son accord pour l’adaptation de ses œuvres?", "Son petit-fils / son héritier / Mathew Prichard.", "»Comme seul héritier …, je suis chargé … d’accepter ou non les différents projets d’adaptation«."),
                ("En plus de la qualité du scénario, quel critère retient-il?", "La réputation du producteur et du scénariste.", "»je compte aussi sur la réputation du producteur et du scénariste«."),
            ], navodilo="Lisez attentivement l’article et répondez aux questions."),
            REL("Bernard Pivot: «Je n’ai jamais pratiqué la lecture en diagonale»", {
                "A": "Razlike ni; vsak voditelj mora dati besedo piscem in vzbuditi željo po branju.", "B": "Povprečno knjigo takoj pozabi; po petih letih mora tudi mojstrovino prebrati znova.",
                "C": "Kot tisti izpred trideset let: enaka pestrost in egocentrizem.", "D": "Ne, ne bo se vrnil; ni več zmožen voditi takšne oddaje.",
                "E": "Rad sanjari, je sam in gleda nogomet s prijatelji.", "F": "Delo, ob katerem bralec pozabi, da bere.",
                "G": "Da, Alico v čudežni deželi je prebral na tablici; zanimivo, a ne zanj.", "H": "Na delo je moral čakati do 18. leta.",
                "I": "Ljubezen do besed izvira iz branja slovarja Larousse med vojno.", "J": "Imel je več vpliva kot moči, ker ni bil politik.",
                "K": "Bere od začetka, odstavek za odstavkom; nikoli diagonalno.", "L": "Po slogu; dober pisec razvija jezik in skladnjo.",
            }, [
                ("Souhaitez-vous continuer vos émissions littéraires?", "D", "»Non, je ne reviendrai pas«."),
                ("Quelle différence faites-vous entre un animateur de magazines littéraires et un présentateur d’émissions littéraires?", "A", "»Il n’y en a pas.« – odgovor na »quelle différence«."),
                ("Aviez-vous une méthode de lecture particulière lorsque parfois vous manquiez de temps …?", "K", "»Je n’ai jamais pratiqué la lecture en diagonale ni la lecture rapide«."),
                ("Combien de temps gardez-vous en mémoire un livre sans être obligé de le relire?", "B", "»cinq ans après, si je dois en parler, il faut que je le relise«."),
                ("Est-ce vrai que vous adoriez déjà les mots avant même de savoir lire?", "I", "»Ce goût des mots me vient de la lecture … d’un petit Larousse«."),
                ("Quand vous ne lisez pas, quelle est votre occupation préférée?", "E", "»j’aime bien rêver … regarder des matchs de foot«."),
                ("Comment trouvez-vous les romans français de nos jours?", "C", "»Comme ceux publiés il y a trente ans.«"),
                ("À quoi reconnaissez-vous un grand auteur?", "L", "»À son style.« – odgovor na »à quoi«."),
                ("Qu’est-ce qu’un bon livre?", "F", "»C’est l’œuvre littéraire qui fait oublier au lecteur qu’il est en train de lire.«"),
                ("Que pensez-vous des livres numériques? Avez-vous déjà essayé l’un de ces appareils?", "G", "»j’ai relu Alice au pays des Merveilles sur une tablette«. Odveč sta H in J."),
            ], navodilo="Reliez les questions (marquées par des chiffres) aux réponses (marquées par des lettres). Attention: il y a plus de réponses que de questions."),
        ],
        "B": [
            TLC("À quoi ressemblera le lycée dans 20 ans?", [
                (["de", "à", "pour"], "A", "»capable de + nedoločnik«."),
                (["Tous", "Toute", "Tout"], "C", "Stalna zveza »Tout dépend de …« (nevtralni zaimek)."),
                (["depuis", "pendant", "il y a"], "B", "Trajanje v prihodnosti: pendant plusieurs années."),
                (["l’", "s’", "lui"], "A", "Neposredni predmet (l’ordinateur): l’allumera."),
                (["faciles", "facilement", "facile"], "B", "Prislov ob glagolu »dessiner«: dessiner plus facilement."),
                (["qui", "où", "dont"], "B", "Kraj: un écran où s’affichera la leçon."),
                (["Chacun", "Cela", "Chaque"], "C", "Pridevnik pred samostalnikom: chaque cours."),
                (["rien", "plus", "personne"], "B", "»ne … plus« – izgovor ne bo več veljal."),
            ], navodilo="1.1 Lisez attentivement le texte et cochez la bonne réponse.", poglavja=["zaimki_fr", "besedisce_fr"]),
            MOT("À quoi ressemblera le lycée dans 20 ans?", [
                ("Europe", "européenne", "Pridevnik ob »la championne« (ž. sp.)."),
                ("enseigner", "enseignant", "Samostalnik za členom l’: kdor poučuje."),
            ], navodilo="1.2 Complétez les espaces vides par le terme convenable tiré de la même famille de mots que le mot en italique.", poglavja=["besedisce_fr"]),
            MOT("Au Louvre, on admire encore l’héritage de Champollion", [
                ("voyager", "a voyagé", "Zaključeno dejanje: passé composé."),
                ("pouvoir", "pouvait", "Opis razmer v preteklosti: imparfait."),
                ("être", "a été (sprejemljivo: était)", "Bil je prvi vodja oddelka."),
                ("être saisi", "ont été saisis (sprejemljivo: avaient été saisis)", "Trpnik; deležnik se ujema z »les objets«."),
                ("se trouver", "se trouvait", "Opis: imparfait."),
                ("imaginer", "a imaginé (sprejemljivo: avait imaginé)", "Enkratno dejanje pred dvesto leti."),
                ("être mis", "a été mis", "Trpnik v passé composé; osebek »le double parcours«."),
                ("mourir", "est mort", "Glagol gibanja/stanja s pomožnikom être."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses au passé.", poglavja=["passe_compose_fr", "imparfait_fr"]),
            TL("L’argent de poche – à quoi ça te sert?", [
                ("pour (sprejemljivo: et, ou)", "Namen: économiser pour faire des cadeaux."),
                ("de", "»avoir besoin de«."),
                ("en", "Gerondij: en rendant de petits services."),
                ("pas (sprejemljivo: plus, guère, point)", "Zanikani nedoločnik: ne pas m’en soucier."),
                ("ce", "»ce dont j’ai envie«."),
                ("cela / ça", "Ponovitev osebka: »Être privé d’argent, cela permet …«."),
                ("qui", "»celui qui a moins d’argent«."),
                ("que", "Primerjava: moins d’argent que nous."),
            ], navodilo="Lisez attentivement le texte et complétez-le (un mot par espace).", poglavja=["zaimki_fr", "besedisce_fr"]),
        ],
    },
    2: {
        "A": [VOYAGES],
        "B": [
            REP("L’Opéra Garnier", [
                ("Quel bâtiment est présenté dans cet enregistrement?", "Un opéra / l’Opéra Garnier.", "»une immense salle d’opéra en plein cœur de Paris«."),
                ("Suite à quel événement ce bâtiment a-t-il été construit?", "À un attentat.", "»toute cette histoire a débuté à la suite d’un attentat«."),
                ("La plus haute personnalité présente lors de cet événement tragique était", ["l’empereur français.", "le roi français.", "le président français."], "A", "»l’empereur Napoléon III et l’impératrice Eugénie«."),
                ("Lors de cet événement, il", ["n’y a pas eu de victimes.", "n’y a eu que des blessés.", "y a eu des morts et des blessés."], "C", "»fit 8 morts et 150 blessés«."),
                ("Parmi les 171 projets pour ce nouveau bâtiment, le jury en sélectionne", ["3.", "5.", "7."], "B", "»le jury qui en retient 5«."),
                ("L’architecte qui a conçu ce bâtiment s’appelle", ["Patrice Garnier.", "Charles Garnier.", "Philippe Garnier."], "B", "»l’architecte Charles Garnier«. Patrice je ime predsednika Mac-Mahona."),
                ("Avant d’avoir été choisi pour construire ce bâtiment, cet architecte", ["avait déjà une certaine réputation.", "n’avait connu aucun succès.", "commençait tout juste sa carrière."], "A", "Grand prix de Rome, arhitekt mesta Pariz."),
                ("Ce bâtiment a été inauguré en", ["1858.", "1862.", "1875."], "C", "»qui sera inauguré en 1875«; 1858 je leto atentata, 1862 začetek gradnje."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions ou cochez la bonne réponse."),
        ],
    },
    3: [
        PIS("Lettre personnelle", "Vous avez un problème avec l’un de vos professeurs. Vous écrivez une lettre à votre correspondant(e) français(e). Vous décrirez "
            "le professeur avec lequel vous avez ce problème. Vous exposerez ce problème et décrirez la réaction de votre meilleur(e) ami(e) face à cette situation. "
            "Vous parlerez enfin de la décision que vous avez prise pour essayer de résoudre ce problème.", [], "100–120", [
            "## Zgradba pisma",
            ("Kraj, datum, nagovor.", "»Cher Hugo, / Chère Léa,«"),
            ("Opis profesorja.", "Sedanjik: »Mon prof de maths est …«"),
            ("Težava in odziv prijatelja.", "Passé composé: »La semaine dernière, il m’a … / Mon ami(e) m’a conseillé de …«"),
            ("Tvoja odločitev in pozdrav.", "»J’ai décidé de lui parler …« 100–120 besed."),
        ], 10),
        COMP("Dans une composition, vous traiterez un des deux sujets proposés.", [
            "Une excursion scolaire qui m’a particulièrement marqué(e).",
            "La pollution est un problème auquel les jeunes ne sont pas assez sensibles. Commentez.",
        ], "220–250", [
            "## Načrt za drugo temo (mladi in onesnaževanje)",
            ("Uvod: onesnaževanje kot problem današnjega časa.", "Navedi trditev in postavi vprašanje."),
            ("Argumenti za trditev: potrošništvo, hitra moda, elektronika, malomarnost.", "Primeri iz vsakdana."),
            ("Argumenti proti: podnebni protesti, ločevanje odpadkov, kolesarjenje.", "»En revanche, …«"),
            ("Sklep: lastno stališče.", "220–250 besed."),
            "Pri prvi temi pripoveduj v passé composé in imparfait: kam ste šli, kaj se je zgodilo in zakaj ti je izlet ostal v spominu.",
        ], 20),
    ],
}

VR = {
    1: {
        "A": [
            VF("La jubilation de la lecture; de Saint-Malo à Bamako", [
                ("Le but de Marc Roger est d’inciter les jeunes à lire davantage.", "V", "»Pour leur donner envie de lire, il faut les séduire«."),
                ("Le début du texte décrit son expérience avec des étudiants.", "F", "Gre za učence 6. razreda (élèves de 6e) francoske šole v Madridu."),
                ("Il a entrepris un voyage à travers l’Europe.", "F", "Pot je vodila tudi skozi Maroko, Senegal in Mali."),
                ("Pendant une partie de ce voyage, il a été accompagné par un animal.", "V", "»en compagnie d’un âne, Babel«."),
                ("Parfois les enfants s’intéressaient plus à l’âne qu’à lui.", "V", "»C’est lui qui a pris la vedette«."),
                ("Toutes ses lectures ont été planifiées à l’avance.", "F", "»sans compter celles qui ont été improvisées au bord du chemin«."),
                ("Pendant son voyage, il n’a travaillé que dans des écoles.", "F", "Tudi v knjižnicah in knjigarnah."),
                ("Avec les adolescents, il n’utilise que des textes simples.", "F", "Začne s kratkimi besedili, nato »des textes plus difficiles«."),
                ("Il a développé une technique spéciale de lecture.", "V", "»la lecture à visage caché«."),
                ("Il travaille aussi avec les professeurs.", "V", "»des formations que Marc Roger donne aux enseignants«."),
            ], navodilo="Lisez attentivement le texte et indiquez si les informations suivantes sont vraies (V) ou fausses (F)."),
            REP("Abd Al Malik: Qu’Allah bénisse la France", [
                ("Le titre qui résumerait le mieux cet extrait serait", ["Un enfant noir à Paris.", "Une directrice autoritaire.", "L’enfance d’un garçon noir en France."], "C", "Dogajanje je v Strasbourgu; direktorica je le epizoda."),
                ("À la fin de chaque trimestre, la directrice vient en classe pour", ["contrôler les professeurs.", "annoncer aux élèves leurs résultats scolaires.", "faire un discours aux élèves."], "B", "»venir nous annoncer en personne notre moyenne scolaire«."),
                ("Le sentiment qu’elle inspire aux élèves est", ["l’admiration.", "la colère.", "la peur."], "C", "»chacun s’élevait tremblant«."),
                ("En classe de troisième, le narrateur", ["avait des notes moyennes.", "ne travaillait pas bien.", "avait de meilleures notes qu’auparavant."], "C", "»j’avais été particulièrement brillant«; po epizodi s torbico se je z novo vnemo lotil učenja."),
                ("Ses résultats lui permettent", ["de s’inscrire dans un lycée général.", "de continuer ses études dans un lycée professionnel.", "de faire les mêmes études que son frère Arnaud."], "A", "»Mon fils va entrer en seconde générale«."),
                ("Le fait que le narrateur s’inscrit au lycée Notre-Dame est", ["quelque chose d’habituel pour son milieu social.", "quelque chose d’inhabituel pour son milieu social.", "un fait habituel pour sa famille."], "B", "Večino temnopoltih fantov iz soseske so usmerili v poklicne šole."),
                ("Ses lectures sur la culture du peuple noir", ["laissent le narrateur indifférent.", "dégoûtent le narrateur.", "enthousiasment le narrateur."], "C", "»Ces personnages héroïques me fascinaient«."),
                ("Il découvre le rap français grâce à", ["ses camarades de classe.", "son cousin.", "son frère."], "B", "»mon cousin Frédéric nous fit découvrir le rap français«."),
                ("Explicitez «les» dans la phrase «et dans notre contexte social les rendait quasiment nulles» (ligne 24–25): les renvoie à", "Les perspectives d’avenir.", "Zaimek nadomešča samostalnik iz istega stavka: »réduisait sensiblement les perspectives d’avenir«."),
            ], navodilo="2.1 Cochez la bonne réponse. 2.2 Répondez à la question conformément à la consigne."),
        ],
        "B": [
            MOT("Qui est vraiment la Joconde?", [
                ("voir", "as vue", "Passé composé; predmet l’ (la Joconde) stoji pred avoir, zato ujemanje: vue."),
                ("peindre", "a peint (sprejemljivo: peignait)", "Dejanje v preteklosti."),
                ("ne pouvoir", "n’a pu", "Passé composé; »aucun … n’a pu« (pas odpade ob aucun)."),
                ("s’appeler", "s’appelait", "Opis stanja: imparfait."),
                ("être marié", "était mariée (sprejemljivo: avait été / a été mariée)", "Ujemanje z »elle«."),
                ("venir", "est venue", "Pomožnik être; ujemanje z »une version«."),
                ("être", "était", "Odvisni govor po »ont affirmé«: imparfait."),
                ("découvrir", "ont découvert (sprejemljivo: avaient / auraient découvert)", "Zaključeno dejanje."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses au passé.", poglavja=["passe_compose_fr", "imparfait_fr"]),
            FAU("Les métiers du bâtiment au féminin", [
                (2, "les femmes n’avaient pas sa place", "leur", "Svojilni pridevnik za več lastnikov (les femmes): leur place."),
                (3, "de plus en plus des filles", "de", "Po izrazu količine: de plus en plus de filles."),
                (8, "les travaux les plus originals", "originaux", "Množina pridevnikov na -al: originaux."),
                (12, "elles étaient aussi doué", "douées", "Ujemanje z »elles« (ž. sp. mn.)."),
                (13, "Si vous aussi vous aurez envie", "avez", "Po pogojnem »si« ni prihodnjika: si vous avez …, vous pourrez."),
            ], navodilo="2.1 Dans le texte il y a cinq fautes – aux lignes 2, 3, 8, 12 et 13. Ces fautes ne sont ni des fautes d’orthographe ni des fautes de ponctuation. Repérez-les et corrigez-les. (Vsak neustrezen popravek se oceni z −1 točko.)"),
            MOT("Les métiers du bâtiment au féminin", [
                ("sinonim: changement", "évolution", "»l’évolution des mentalités«."),
                ("sinonim: vainqueurs", "gagnants", "»l’un des gagnants de l’an dernier«."),
                ("sinonim: faire / imaginer", "concevoir", "»concevoir un projet avec votre classe«."),
            ], navodilo="2.2 Relevez dans le texte les synonymes des expressions ou des mots suivants.", poglavja=["besedisce_fr"]),
            TL("L’argent de poche", [
                ("heureux (sprejemljivo: content, satisfait, comblé, épanoui)", "Navezava na Renardovo šalo o sreči (le bonheur)."),
                ("tout", "»ne … rien du tout«."),
                ("prendre", "Stalna zveza »prendre conscience de«."),
                ("à (sprejemljivo: comment)", "»apprendre à + nedoločnik«."),
                ("dépenser (sprejemljivo: gaspiller, dilapider)", "Nasprotje od »économiser«."),
                ("cela / ça (sprejemljivo: te)", "Povzemanje naštetega: tout cela permet …"),
                ("en", "»il faut en avoir un« – en nadomesti »un téléphone portable«."),
                ("être", "Trpnik: être accepté."),
                ("dont", "»avoir envie de« → des vêtements dont tu as envie."),
                ("avoir", "»la seule du lycée à l’avoir«."),
            ], navodilo="Lisez attentivement le texte et complétez-le (un mot par espace).", poglavja=["zaimki_fr", "besedisce_fr"]),
        ],
    },
    2: {
        "A": [VOYAGES],
        "B": [
            REP("L’Opéra Garnier", [
                ("Quel bâtiment est présenté dans cet enregistrement?", "Un opéra / l’Opéra Garnier.", "»une immense salle d’opéra en plein cœur de Paris«."),
                ("Suite à quel événement ce bâtiment a-t-il été construit?", "À un attentat.", "»à la suite d’un attentat«."),
                ("Quel empereur était présent lors de cet événement?", "Napoléon III.", "»l’empereur Napoléon III et l’impératrice Eugénie«."),
                ("Y a-t-il eu des victimes lors de cet événement?", "Oui.", "»8 morts et 150 blessés«."),
                ("Parmi les 171 projets …, combien le jury en a-t-il sélectionnés?", "Cinq.", "»le jury qui en retient 5«."),
                ("Quel est le nom de l’architecte qui a conçu ce bâtiment?", "(Charles) Garnier.", "»le projet de l’architecte Charles Garnier«."),
                ("Cet architecte était-il expérimenté?", "Oui.", "Delal je z Viollet-le-Ducom, dobil Grand prix de Rome, bil mestni arhitekt."),
                ("En quelle année ce bâtiment a-t-il été inauguré?", "En 1875.", "»qui sera inauguré en 1875«."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions."),
        ],
    },
    3: [
        PIS("Lettre personnelle", "Revija za najstnike vsebuje rubriko Entre filles – entre garçons. Prebrali ste sporočilo: «J’ai un problème: je n’arrive pas "
            "à décoller le nez de mon ordinateur et du coup, mes notes en souffrent. En plus, j’ai le bac cette année!» Alexis, 17 ans. V obliki osebnega pisma "
            "svetujte mladeniču, kako naj pristopi k reševanju problema. Opišite svojo izkušnjo ali izkušnjo svojega znanca/prijatelja s podobnimi težavami, "
            "izrazite svoje mnenje in ga spodbudite k reševanju težave.", [], "150–180", [
            "## Zgradba pisma",
            ("Kraj, datum, nagovor (»Cher Alexis,«).", "Tikanje."),
            ("Nasvet.", "»Tu devrais fixer des limites …«, »Essaie de …«"),
            ("Tvoja izkušnja ali izkušnja prijatelja.", "Passé composé in imparfait."),
            ("Mnenje in spodbuda, pozdrav.", "»Je suis sûr(e) que tu vas réussir ton bac!« 150–180 besed."),
        ], 10),
        COMP("Dans une composition, vous traiterez le sujet proposé.", [
            "Cécile craint de perdre sa liberté. Commentez cette affirmation tout en donnant votre point de vue sur cette héroïne du roman.",
        ], "250–300", [
            "## Načrt",
            ("Uvod: Cécile, sedemnajstletnica, ki z očetom živi brezskrbno.", "Teza."),
            ("Kaj zanjo pomeni svoboda: počitnice, Cyril, odsotnost pravil.", "Konkretni prizori."),
            ("Anne kot grožnja: učenje, red, poroka z očetom; Cécilin načrt.", "Primeri iz romana."),
            ("Posledice in tvoje mnenje o Cécile.", "250–300 besed."),
        ], 20, delo="Françoise Sagan: «Bonjour tristesse»"),
    ],
}
