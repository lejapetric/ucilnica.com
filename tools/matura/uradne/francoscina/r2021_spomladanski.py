# Francoščina, spomladanski rok 2021 (M211-261-1-1/2/3 osnovna, M211-262-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M211-261-1-4; razlage so naše.
LETO, ROK = 2021, "spomladanski"
DATUM = "torek, 15. junij 2021"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m211-261-1-1-pdf/2021101409035643/?m=1634195036", 2: "https://www.ric.si/mma/m211-261-1-2-pdf/2021101409035600/?m=1634195036", 3: "https://www.ric.si/mma/m211-261-1-3-pdf/2021101409035642/?m=1634195036"},
    "VR": {1: "https://www.ric.si/mma/m211-262-1-1-pdf/2021101409035697/?m=1634195036", 2: "https://www.ric.si/mma/m211-262-1-2-pdf/2021101409035621/?m=1634195036", 3: "https://www.ric.si/mma/m211-262-1-3-pdf/2021101409035614/?m=1634195036"},
    "ocenjevanje": "https://www.ric.si/mma/m211-261-1-4-pdf/2021101409035624/?m=1634195036",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2021101815080450",
}
TOCKE = {("OR", 1): 46, ("OR", 2): 18, ("OR", 3): 35, ("VR", 1): 46, ("VR", 2): 18, ("VR", 3): 35}

VIRI = {
    "Ils ont quitté les réseaux sociaux pour revivre à nouveau!": ("D’après: femmeactuelle.fr, 2017",
        "Članek o ljudeh, ki so zapustili družbena omrežja (Caroline, Daniel, Juliette), in o zvezdnikih, ki se jim odmikajo."),
    "Kendji Girac, roi des Gitans": ("D’après: leparisien.fr, 2017", "Intervju s pevcem Kendjijem Giracom o romskem poreklu, otroštvu in glasbi; dva odgovora sta odveč."),
    "«Quand mes élèves me voient arriver en hélico, ça les rend tout contents»": ("D’après: 1jour1actu.com, 2017",
        "Intervju z učiteljico, ki na Reunionu hodi v šolo v odročni kotlini Mafate. Izbirne vrzeli in besedotvorje."),
    "Un chien à tout prix": ("D’après: Okapi N°1019", "Pismo dekleta, ki ji je poginil pes, in odgovor revije. Glagoli v oklepajih v ustrezni obliki."),
    "Tous les secrets de fabrication des glaces!": ("D’après: 1jour1actu.com, 2017", "Reportaža iz tovarne sladoleda v Carcassonnu. Besedilo z vrzelmi (ena beseda)."),
    "Illustratrice, elle a été repérée par Karl Lagerfeld": ("D’après: femmeactuelle.fr, 2016",
        "Brezposelna Tiffany je z blogom postala ilustratorka in sodelavka Karla Lagerfelda."),
    "Dieu n’habite pas La Havane": ("Jasmina Khadra, «Dieu n’habite pas La Havane»", "Odlomek iz romana: pevec Juan o ločitvi in težavnem odnosu s sinom Ricardom."),
    "Ce chef de guerre viking était… une femme!": ("D’après: 1jour1actu.com, 2017", "Intervju o vikinškem grobu, v katerem je pokopana bojevnica. Glagoli v preteklih časih."),
    "Mon métier? Soigneur de reptiles": ("D’après: 1jour1actu.com, 2017", "Intervju z oskrbnikom krokodilov. Besedotvorje, sopomenke in protipomenke."),
    "Profession: explorateur": ("D’après: 1jour1actu.com, 2017", "Intervju z raziskovalcem Christianom Clotom. Besedilo z vrzelmi (ena beseda)."),
    "Offres de voyage": ("France Info, 8/3/2017", "Radijski prispevek s tremi turističnimi ponudbami (Berry, počitniška naselja, Guadeloupe)."),
    "Danielle Grée, interprète": ("France Info, 20/2/2017", "Radijski portret francoske konferenčne tolmačice, ki živi v Barceloni."),
}

VOYAGES = VF("Offres de voyage", [
    ("Le premier séjour dans le Berry se fait en bus.", "F", "Pohod peš in vožnja z malim vlakom."),
    ("Les participants pourront entre autres y visiter une gare.", "V", "»le parcours s’achève par une visite de la gare conservatoire«."),
    ("Ce séjour aura lieu le 24 mai.", "F", "Izlet je 31. maja; do 24. je treba rezervirati."),
    ("Le prix par personne est de 31 €.", "F", "»Tarif par personne: 35 €.«"),
    ("En choisissant la deuxième offre, les participants bénéficient de deux semaines de vacances au lieu d’une.", "V", "»une semaine achetée égale une semaine offerte«."),
    ("Cette offre est valable dans une seule région française.", "F", "Vendée, Bretanja, Normandija in Landes."),
    ("L’offre à 690 € inclut une location de deux semaines.", "V", "»690 € pour 14 jours«."),
    ("Dans la troisième offre en Guadeloupe, l’hôtel proposé a été ouvert au mois de mai.", "F", "Marca so odprli spa, ne hotela."),
    ("La Guadeloupe est réputée pour la grande qualité de ses hôtels.", "F", "»la Guadeloupe ne brille pas forcément par la qualité de son hôtellerie«."),
    ("Les soins proposés aux clients ont uniquement lieu à l’intérieur de l’hôtel.", "F", "Nekateri so »sous un carbet extérieur en bord de mer«."),
], navodilo="Écoutez attentivement l’enregistrement et indiquez si les affirmations suivantes sont vraies (V) ou fausses (F).")

OR = {
    1: {
        "A": [
            REP("Ils ont quitté les réseaux sociaux pour revivre à nouveau!", [
                ("Les personnes citées dans l’article sont-elles toutes contentes de s’être déconnectées des réseaux sociaux?", "Oui.", "Caroline, Daniel in Juliette so vsi zadovoljni."),
                ("Quel type d’information Caroline continue-t-elle de suivre?", "L’actualité. / Les chaînes infos.", "»reste connectée à l’actualité grâce aux chaînes infos«."),
                ("Que fait-elle quand elle veut retrouver ses amis?", "Elle leur téléphone.", "»je leur téléphone et on se voit!«"),
                ("Sur qui les réseaux sociaux peuvent-ils avoir surtout des effets négatifs?", "Sur les personnes qui ne sont pas sûres d’elles.", "»surtout si on n’est pas sûr de soi«."),
                ("En quoi Daniel voit-il le rôle négatif des réseaux sociaux?", "Ils pervertissent les relations entre les gens.", "Dobesedno iz Danielove izjave."),
                ("Où Juliette consultait-elle aussi les réseaux sociaux?", "En cours. / À l’école.", "»même en cours«."),
                ("Comment ses amis ont-ils interprété sa décision de quitter les réseaux sociaux?", "Ils ont cru qu’elle était déprimée.", "»Mes amis ont cru que j’étais déprimée«."),
                ("Pourquoi les stars utilisent-elles les réseaux sociaux?", "Pour avoir un accès (direct) à leurs fans.", "»permettent aux stars un accès direct à leurs fans«."),
                ("Que font-elles si elles ne veulent pas se déconnecter complètement?", "Elles ne s’occupent plus elles-mêmes de leur compte. / Elles prennent leurs distances.",
                 "»ne s’occupent plus eux-mêmes de leur compte«."),
                ("Trouvez dans le premier paragraphe l’équivalent de «inhabituel».", "bizarre", "»je fais quelque chose de bizarre«."),
            ], navodilo="Répondez aux questions."),
            REL("Kendji Girac, roi des Gitans", {
                "A": "Ponosen je, da poje o romski kulturi; sonce, veselje, kitare.", "B": "Album »Bamboléo« praznuje 30 let.",
                "C": "Potovanja so mu prinesla prijatelje; nikoli ni maral miru.", "D": "Gipsy Kings so očetje romske glasbe; igral je z njimi.",
                "E": "Vesel zaradi tretjega albuma, žalosten, ker konča koncerte.", "F": "Nekaj tednov bo živel pri starših v Périgueuxu.",
                "G": "Odvisno, kje so se ustavili: gozd, gore, mesto.", "H": "Oče mu je podaril prvo kitaro; učil se je z gledanjem.",
                "I": "Ne pozna solfeggia; igral je, dokler niso krvaveli prsti.", "J": "Romi so ponosni nanj, zanje je princ.",
                "K": "Z očetom je sekal drevesa od 12. leta.", "L": "Predsodkov ni doživel veliko; pogled na Rome se je spremenil.",
            }, [
                ("Après trois folles années, vous avez décidé de prendre une pause?", "E", "»on va avoir le temps de préparer un troisième album … triste d’arrêter les concerts«."),
                ("Cette vie de bohème vous a-t-elle toujours plu?", "C", "»je n’ai jamais aimé rester en place«."),
                ("Connaissiez-vous le travail physique dans votre enfance?", "K", "»J’ai commencé à couper les arbres dans les bois dès 12 ou 13 ans.«"),
                ("Comme vous changiez fréquemment d’endroit, que faisiez-vous de vos journées?", "G", "»Tout dépendait d’où on s’arrêtait.«"),
                ("C’est votre père qui vous a appris la guitare?", "H", "»Il m’a offert ma première guitare.«"),
                ("Que représentent les Gipsy Kings pour vous?", "D", "»Ce sont les papas de la musique gitane«."),
                ("Vos chansons renvoient-elles souvent à vos origines?", "A", "»Porter notre culture, nos valeurs …«"),
                ("Vous avez dû souvent vous affronter aux clichés sur les Gitans?", "L", "»Je n’en ai pas subi beaucoup, heureusement.«"),
                ("Les Gitans sont-ils fiers de vous?", "J", "»Ils sont très contents.«"),
                ("Où allez-vous habiter dans les prochains mois?", "F", "»je vais retourner vivre quelques semaines avec mes parents à Périgueux«. Odveč sta B in I."),
            ], navodilo="Reliez les questions (marquées par des chiffres) aux réponses (marquées par des lettres). Attention: il y a plus de réponses que de questions."),
        ],
        "B": [
            TLC("«Quand mes élèves me voient arriver en hélico, ça les rend tout contents»", [
                (["où", "dont", "qu’"], "A", "Oziralni prislov za kraj: l’île … où elle travaille."),
                (["plein", "pleinement", "pleine"], "C", "»en pleine montagne« (ž. sp.)."),
                (["de", "du", "ø"], "B", "»4 heures du matin«."),
                (["sur", "en", "à"], "C", "»mettre à la disposition«."),
                (["pour", "en", "à"], "B", "Trajanje dejanja: arriver en 15 minutes."),
                (["me", "ø", "se"], "A", "Predmetni zaimek: les enfants me voient arriver."),
            ], navodilo="Lisez le texte et cochez la bonne réponse.", poglavja=["besedisce_fr", "zaimki_fr"]),
            MOT("«Quand mes élèves me voient arriver en hélico, ça les rend tout contents»", [
                ("travail", "travailler", "Za »C’est dur de« nedoločnik."),
                ("utiliser", "utilisation", "Za »l’« samostalnik: l’utilisation des écrans."),
            ], navodilo="Complétez les espaces vides par le terme convenable tiré de la même famille de mots que les mots en italique.",
               poglavja=["besedisce_fr"]),
            MOT("Un chien à tout prix", [
                ("se sentir", "me sens / je me suis sentie / je me sentais", "Ključ sprejme sedanjik ali pretekli čas."),
                ("pouvoir", "peux (sprejemljivo tudi: pouvais)", "»Tu n’y peux pas grand-chose.«"),
                ("s’appeler", "s’appelle", "Glagoli na -eler podvojijo l pred nemim e."),
                ("devoir", "doit / devra", "Sedanjik ali prihodnjik."),
                ("dépendre", "dépend / dépendra", "Sedanjik ali prihodnjik."),
                ("préférer", "préfèrent / préféreront", "é → è pred nemim končajem."),
                ("avoir", "a / aura", "Osebek »le reste de ta famille« je v ednini."),
                ("faire", "fera / ferait", "Napoved: prihodnjik ali pogojnik."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses.", poglavja=["sedanjik_fr", "prihodnjik_pogojnik_fr"]),
            TL("Tous les secrets de fabrication des glaces!", [
                ("par (sprejemljivo: chaque)", "»6 litres par an«."),
                ("toute / pendant / durant", "»toute l’année«."),
                ("la / encore / vraiment (sprejemljivo: même)", "Presežnik: la saison où l’envie est la plus forte."),
                ("de", "»avant de fabriquer«."),
                ("si / quand", "Posredno vprašanje: savoir si elle fera un bon sorbet."),
                ("Cela / Ça / Ceci (sprejemljivo: on, elle)", "Kazalni zaimek kot osebek."),
                ("dans", "»mis dans une machine«."),
                ("à", "»grâce à«."),
                ("les", "Predmetni zaimek za »les pots«."),
                ("y", "»y« = v zamrzovalniku."),
            ], navodilo="Lisez le texte et complétez-le (un mot par espace).", poglavja=["besedisce_fr", "zaimki_fr"]),
        ],
    },
    2: {
        "A": [VOYAGES],
        "B": [
            REP("Danielle Grée, interprète", [
                ("Quelle est la profession de la personne présentée dans ce reportage?", "Interprète.", "»s’oriente vers l’interprétariat«."),
                ("Combien de temps a-t-elle passé aux États-Unis?", "Deux ans.", "»L’expérience durera deux ans.«"),
                ("Après son séjour aux États-Unis, elle va vivre", ["en France.", "à Barcelone.", "en Asie."], "B", "»j’ai décidé de rentrer à Barcelone«."),
                ("Elle est spécialisée dans les domaines", ["du sport et de la finance.", "du tourisme et du sport.", "de la finance et du tourisme."], "A",
                 "Šport zaradi OI v Barceloni, finance zaradi IMF."),
                ("Selon elle, pour exercer sa profession, il faut être", ["sportif.", "communicatif.", "curieux."], "C", "»Il faut une grande curiosité intellectuelle«."),
                ("Sur le plan professionnel, son mari travaille", ["seulement en France.", "surtout avec un seul pays étranger.", "avec plusieurs pays étrangers."], "B",
                 "Uvoz in izvoz s Kitajsko."),
                ("La fille du couple a", ["20 ans.", "21 ans.", "22 ans."], "B", "»une fille de 21 ans«."),
                ("Pour les dernières vacances,", ["toute la famille était réunie.", "les enfants étaient absents.", "le père était absent."], "A",
                 "»Danielle a emmené tout son petit monde«."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions suivantes ou cochez la bonne réponse."),
        ],
    },
    3: [
        PIS("Courriel", "«Devoirs à la maison, contrôles en cours…, j’ai toujours pris le temps de tout bien faire sans que cela ne me pose de problèmes. "
            "Mais, depuis que je suis au lycée, en 2de, c’est la catastrophe. Je suis très lent … J’ai l’impression que je n’y arriverai jamais!» Julien, 15 ans\n\n"
            "Vous écrivez un courrier électronique à Julien pour le rassurer. Ensuite, vous évoquerez un autre problème que vous avez eu en première année "
            "de lycée. Finalement, vous donnerez deux conseils comment s’organiser pour travailler plus rapidement au lycée.", [], "120–150", [
            "## Zgradba e-sporočila",
            ("Nagovor in pomiritev: »Cher Julien, ne t’inquiète pas, c’est normal …«.", "Tikanje."),
            ("Tvoja težava v 1. letniku.", "Passé composé in imparfait: »Moi, en première année, j’avais du mal à …«"),
            ("Dva nasveta za hitrejše delo.", "Velelnik ali »Tu devrais …«: kratice pri zapiskih, urnik."),
            ("Spodbuda in pozdrav.", "120–150 besed."),
        ], 15),
        COMP("Dans une composition, vous traiterez un des deux sujets proposés.", [
            "Racontez une histoire inhabituelle qui vous est arrivée pendant votre enfance ou adolescence.",
            "Aujourd’hui, nous sommes obligés de vivre dans une société de consommation. Commentez.",
        ], "220–250", [
            "## Načrt za drugo temo (potrošniška družba)",
            ("Uvod: oglasi, nakupovanje, moda.", "Postavi vprašanje: ali smo res prisiljeni?"),
            ("Za: pritisk oglasov in družbenih omrežij, hitra moda.", "Primeri."),
            ("Proti: lahko izbiramo (rabljeno, popravila, lokalno, minimalizem).", "»Pourtant, …«"),
            ("Sklep: lastno stališče.", "220–250 besed."),
            "Pri prvi temi pripoveduj v passé composé in imparfait: kdaj, kje, kaj se je zgodilo in zakaj je bilo nenavadno.",
        ], 20),
    ],
}

VR = {
    1: {
        "A": [
            REP("Illustratrice, elle a été repérée par Karl Lagerfeld", [
                ("Quelle est la situation de Tiffany juste avant de devenir blogueuse?", "Elle est au chômage. / Elle est chômeuse.", "»De jeune chômeuse en galère …«"),
                ("Où vit-elle quand elle commence à écrire son blog?", "Chez ses parents. (sprejemljivo: Dans sa chambre d’enfant.)", "»retourner chez mes parents«."),
                ("Quels sont les deux thèmes de son blog?", "La mode et son quotidien de chômeuse.", "»les coulisses de la mode mais aussi mon quotidien de chômeuse«."),
                ("Pourquoi s’oblige-t-elle à décrire chacune de ses journées sur son blog?", "Pour se lever tôt.", "»chaque matin à 9 heures pour me lever tôt«."),
                ("Combien de livres contenant ses dessins publie-t-elle?", "Deux.", "»Puis j’en ai publié un deuxième«."),
                ("Qui lui propose d’éditer ses bandes dessinées sur des personnes célèbres?", "Le magazine Voici.", "BD o počitnicah zvezdnikov."),
                ("Quelle est sa principale source de revenu à cette époque-là?", "Les indemnités chômage.", "»Je vivais des indemnités chômage«."),
                ("Qui lui a téléphoné pour lui proposer de faire une exposition dans les boutiques KL?", "La responsable de la communication de Karl Lagerfeld.", "Klic septembra 2014."),
                ("Depuis, qui organise son emploi du temps?", "Elle-même.", "»en gardant la maîtrise de mon emploi du temps«."),
                ("Concernant le caractère de Tiffany, citez ses deux qualités.", "Dve od: disciplinée, raisonnable, travailleuse, modeste, audacieuse, ambitieuse.",
                 "»d’une nature disciplinée et raisonnable«; »a beaucoup travaillé«; »l’audace«."),
            ], navodilo="Répondez aux questions."),
            REP("Dieu n’habite pas La Havane", [
                ("Dans l’extrait choisi, l’auteur raconte", ["la rencontre avec sa femme.", "sa vie d’artiste.", "les rapports difficiles avec son fils.",
                 "ses efforts pour trouver un emploi à sa femme."], "C", "Večina odlomka govori o Ricardu."),
                ("Elena pensait que le narrateur était", ["un père de famille égoïste.", "un mari violent.", "un artiste raté.", "un mauvais chasseur."], "A",
                 "»je n’étais qu’un narcissique qui ne pensait qu’à lui«."),
                ("Elena a pris la décision de divorcer le jour où", ["elle a compris qu’il la trompait avec une autre femme.", "son mari est rentré très ivre à la maison.",
                 "son mari ne s’est pas rappelé l’anniversaire de leur fille.", "son mari a perdu son travail."], "C", "Pozabil je hčerin rojstni dan."),
                ("Le nouveau mari d’Elena", ["n’aime pas beaucoup Ricardo.", "achète de petits cadeaux à Isabel.", "a un ami qui s’appelle Samaritain.", "travaille à la douane."], "D",
                 "»un voisin, douanier à l’aéroport«."),
                ("Ricardo habite chez son père", ["à cause des rapports difficiles avec sa mère.", "car c’était son désir.", "car ce dernier a promis de lui trouver un travail.",
                 "pour fuir le mari d’Elena."], "A", "»Sa mère cumulait des problèmes à cause de lui; elle a fini par me l’expédier«."),
                ("Chaque jour, Ricardo", ["s’assied sur le bicitaxi que lui a acheté son père.", "espère obtenir la convocation de l’armée.", "se dispute avec son père.",
                 "attend l’arrivée du facteur."], "D", "»reste assis … jusqu’au passage du facteur«."),
                ("Le narrateur ne sait pas comment", ["expliquer à son fils les avantages d’être célibataire.", "se rapprocher de son fils.", "trouver une fille bien pour son fils.",
                 "interdire à son fils de fréquenter sa petite amie."], "B", "»J’ignore par quel bout prendre mon fils«; »deux parfaits étrangers«."),
                ("À l’époque où Ricardo avait une copine,", ["il passait ses journées entières avec elle.", "ses amis étaient jaloux d’elle.",
                 "il se comportait de manière plus responsable.", "il communiquait davantage avec son père."], "C", "»J’étais soulagé de le voir prendre ses responsabilités«."),
                ("Trouvez dans le texte l’équivalent de «nous nous étions rencontrés».", "nos chemins s’étaient croisés", "7. vrstica."),
                ("«son bon Samaritain» renvoie à:", "son voisin / un douanier à l’aéroport / son nouveau mari", "Elenin novi mož, sosed carinik."),
            ], navodilo="2.1 Cochez la bonne réponse. 2.2 Répondez aux questions conformément aux consignes."),
        ],
        "B": [
            MOT("Ce chef de guerre viking était… une femme!", [
                ("être découvert", "a été découverte / avait été découverte", "Trpnik, ujemanje z »la tombe« (ž. sp.)."),
                ("décider", "avez décidé", "Passé composé, vikanje."),
                ("vouloir", "voulions / avons voulu", "Želja kot stanje (imparfait) ali enkratna odločitev."),
                ("s’agir", "s’agissait", "Odvisni govor v preteklosti: imparfait."),
                ("conclure", "ont conclu / avaient conclu", "Deležnik glagola conclure je »conclu«."),
                ("vivre", "a vécu", "Zaključeno obdobje: passé composé."),
                ("appartenir", "appartenait / a appartenu", "Stanje: imparfait."),
                ("être enterré", "a été enterrée / avait été enterrée", "Trpnik, ujemanje z »Elle«."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses au passé.", poglavja=["passe_compose_fr", "imparfait_fr"]),
            MOT("Mon métier? Soigneur de reptiles", [
                ("essentiel", "essentiellement", "Prislov ob deležniku »réservé«."),
                ("cent", "centaines", "»des centaines de crocodiles«."),
                ("capacité", "capables", "»être capable de«, ujemanje z »ils«."),
                ("défense", "défendre", "»veulent se« + nedoločnik."),
                ("sinonim za »attirer l’attention«", "sensibiliser", "»sensibiliser le plus possible de personnes«."),
                ("sinonim za »disparition«", "extinction", "»menacées d’extinction«."),
                ("antonim za »attraper«", "relâcher", "»pour les relâcher dans la nature«."),
                ("antonim za »liberté«", "captivité", "»élevés en captivité«."),
            ], navodilo="2.1 Complétez par le terme de la même famille de mots. 2.2 Trouvez les synonymes. 2.3 Trouvez les antonymes.",
               poglavja=["besedisce_fr"]),
            TL("Profession: explorateur", [
                ("où", "»un livre où il raconte ses voyages«."),
                ("envie / décidé / envisagé / rêvé", "»vous aviez déjà envie d’explorer le monde«."),
                ("à", "»avoir du mal à«."),
                ("plaisir / travail / métier (sprejemljivo: intérêt, boulot)", "»pour mon plaisir«."),
                ("ceux", "»ceux qui arrivent après nous«."),
                ("traversant / parcourant / visitant / découvrant", "Gérondif: en traversant le désert."),
                ("connaître / respecter / suivre", "»bien connaître les règles de sécurité«."),
                ("quel", "Vprašalni pridevnik ob »terrain« (m. sp.)."),
                ("conseils / recommandations / suggestions", "»des conseils à donner«."),
                ("meilleur / bon / seul", "»le meilleur moyen de lutter«."),
            ], navodilo="Lisez le texte et complétez-le (un mot par espace).", poglavja=["besedisce_fr", "zaimki_fr"]),
        ],
    },
    2: {
        "A": [VOYAGES],
        "B": [
            REP("Danielle Grée, interprète", [
                ("Quelle est la profession de la personne présentée dans ce reportage?", "Interprète.", "Konferenčna tolmačica."),
                ("Combien de temps a-t-elle passé aux États-Unis?", "Deux ans.", "»L’expérience durera deux ans.«"),
                ("Où s’installe-t-elle après son séjour aux États-Unis?", "À Barcelone.", "»rentrer à Barcelone«."),
                ("Outre la finance, dans quel domaine est-elle spécialisée?", "Dans le sport.", "Bila je glavna tolmačica na OI v Barceloni."),
                ("Selon elle, pour exercer sa profession, quel trait de personnalité doit-on avoir?", "La curiosité. / Être curieux.", "»une grande curiosité intellectuelle«."),
                ("Avec quel pays son mari travaille-t-il surtout?", "Avec la Chine.", "»import-export … avec la Chine«."),
                ("Combien d’enfants a-t-elle?", "Deux enfants.", "Hči in sin."),
                ("Où a-t-elle passé ses dernières vacances en famille?", "En Asie. / En Malaisie.", "»un mois de vacances en Asie«."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions suivantes."),
        ],
    },
    3: [
        PIS("Courriel", "Francoska revija za mladostnike »Phosphore« organizira nagradni natečaj, v katerem vabi gimnazijce tujih držav, da v uredništvo "
            "revije pošljejo elektronska sporočila, v katerih opišejo, kako poteka delo na njihovi šoli, kaj jim je všeč in kaj ne, in predlagajo eno izboljšavo.\n\n"
            "Napišite elektronsko sporočilo z vsemi zahtevanimi informacijami.", [], "150–180", [
            "## Zgradba e-sporočila",
            ("Uraden nagovor: »Madame, Monsieur,« in namen pisanja (natečaj).", "Vikanje."),
            ("Kako poteka delo na šoli (urnik, predmeti, matura).", "Sedanjik."),
            ("Kaj ti je všeč in kaj ne.", "»Ce qui me plaît, c’est … En revanche, …«"),
            ("Predlog izboljšave.", "Pogojnik: »Il serait utile de …«"),
            ("Uraden pozdrav.", "150–180 besed."),
        ], 15),
        COMP("Dans une composition, vous traiterez un des deux sujets proposés.", [
            "No et moi – un miroir critique de notre société. Commentez cette affirmation en vous appuyant sur des exemples tirés du roman, tout en donnant votre point de vue.",
            "Dans le roman, on peut lire «Lui dire que certains soirs je n’ai pas envie de rentrer chez moi, à cause de toute cette tristesse qui colle aux murs». "
            "Illustrez ce sentiment de tristesse en vous appuyant sur des exemples concrets du roman.",
        ], "250–300", [
            "## Načrt za prvo temo (kritično ogledalo družbe)",
            ("Uvod: roman prikaže brezdomstvo skozi oči trinajstletnice.", "Teza."),
            ("Brezdomci, ki jih družba ne vidi (No na postaji Austerlitz).", "Konkretni prizori."),
            ("Nemoč institucij in odraslih; Lou si upa ukrepati.", "Primeri."),
            ("Tvoje mnenje: ali je kritika upravičena?", "250–300 besed."),
            "Pri drugi temi opiši žalost v Loujini družini (smrt sestrice, mamina depresija), osamljenost No in Lucasa.",
        ], 20, delo="Delphine de Vigan: «No et moi»"),
    ],
}
