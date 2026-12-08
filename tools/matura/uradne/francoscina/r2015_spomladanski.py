# Francoščina, spomladanski rok 2015 (M151-261-1-1/2/3 osnovna, M151-262-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M151-261-1-4; razlage so naše.
LETO, ROK = 2015, "spomladanski"
DATUM = "ponedeljek, 15. junij 2015"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m151-261-1-1/2015101412555727/?m=1444820157", 2: "https://www.ric.si/mma/m151-261-1-2/2015101412555888/?m=1444820158", 3: "https://www.ric.si/mma/m151-261-1-3/2015101412555946/?m=1444820159"},
    "VR": {1: "https://www.ric.si/mma/m151-262-1-1/2015101412560152/?m=1444820161", 2: "https://www.ric.si/mma/m151-262-1-2/2015101412560231/?m=1444820162", 3: "https://www.ric.si/mma/m151-262-1-3/2015101412560344/?m=1444820163"},
    "ocenjevanje": "https://www.ric.si/mma/m151-261-1-4/2015101412560025/?m=1444820160",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2015101508590206",
}
TOCKE = {("OR", 1): 46, ("OR", 2): 18, ("OR", 3): 35, ("VR", 1): 46, ("VR", 2): 18, ("VR", 3): 35}

VIRI = {
    "Portrait d’une femme décidément pas comme les autres": ("D’après: Le français dans le monde, Nº389", "Portret Ide Daussy, Francozinje, ki je postala televizijska zvezda v Južni Koreji."),
    "François Gabart": ("D’après: letudiant.fr, 2013", "Intervju z jadralcem Françoisom Gabartom, zmagovalcem regate Vendée Globe; dva odgovora sta odveč."),
    "Robert Schuman, l’homme qui posa les premières pierres de l’Europe moderne": ("D’après: lepoint.fr, 2013", "Življenjepis Roberta Schumana. Besedotvorje in izbirne vrzeli."),
    "Comment s’est construite l’Union européenne?": ("D’après: Okapi Nº931", "Kratka zgodovina Evropske unije. Glagoli v preteklem času."),
    "Qu’est-ce qu’on boit?": ("D’après: Okapi Nº897", "Članek o energijskih pijačah, čaju in kavi. Besedilo z vrzelmi (ena beseda)."),
    "Jean-Christophe Ruffin": ("D’après: Psychologies magazine, 2013", "Intervju s pisateljem in zdravnikom Jean-Christophom Ruffinom o poti v Compostelo; dva odgovora sta odveč."),
    "Le cas Sneijder": ("Jean-Paul Dubois, «Le cas Sneijder»", "Odlomek iz romana: oče in hči se srečata v Montrealu, nato se zruši dvigalo."),
    "Louise Michel, une institutrice engagée": ("D’après: 1jour1actu.com", "Življenjepis učiteljice in anarhistke Louise Michel. Glagoli v preteklem času."),
    "D’où vient la Palme d’or?": ("D’après: 1jour1actu.com, 2013", "Članek o zlati palmi v Cannesu. Besedotvorje in sopomenke."),
    "Mais où sont passés les papillons?": ("D’après: 1jour1actu.com, 2013", "Članek o izginjanju metuljev na travnikih. Besedilo z vrzelmi (ena beseda)."),
    "Destination voyage": ("France Info, 8/3/2013", "Radijski prispevek s tremi turističnimi ponudbami: Franche-Comté, Irska, Bali."),
    "Le lieu et le maquereau": ("France Info, 2/4/2013", "Kulinarični radijski prispevek o poceni sezonskih ribah: skuši in saju."),
}

VOYAGE = VF("Destination voyage", [
    ("La première destination propose de faire connaître une région connue pour son fromage.", "V", "Franche-Comté in sir comté."),
    ("Après la visite de la fabrication de ce produit, on propose au client de visiter entre autres un parc d’attraction.", "F", "Pohod na Mont d’Or, Pontarlier ali piknik ob jezeru."),
    ("Le prix de ce séjour à l’hôtel est de 74 € par personne.", "F", "76 € v sobah pri gostiteljih, 94 € v hotelu."),
    ("Les repas ne sont pas inclus dans le prix.", "F", "»le petit déjeuner et deux repas sont inclus«."),
    ("La deuxième offre propose un séjour en Irlande.", "V", "»un manoir irlandais«."),
    ("Le prix inclut également une voiture de location pour sept jours.", "F", "»une location de voitures pendant trois jours«."),
    ("Cette offre est valable seulement un mois.", "V", "»pour un séjour au mois d’avril«."),
    ("Le troisième séjour à Bali s’élève à 1.298 €.", "F", "»à partir de 1.398 €«."),
    ("Le prix inclut également six plongées sous-marines.", "F", "»un forfait de dix plongées«."),
    ("Ce séjour met l’accent sur la protection de l’environnement.", "V", "»sous le signe du tourisme durable«."),
], navodilo="Écoutez attentivement l’enregistrement et indiquez si les affirmations suivantes sont vraies (V) ou fausses (F).")

OR = {
    1: {
        "A": [
            REP("Portrait d’une femme décidément pas comme les autres", [
                ("Le texte que vous venez de lire présente", ["une Coréenne idéale.", "une célébrité de passage en Corée du Sud.", "une Française en Corée du Sud."], "C",
                 "Ida Daussy je Francozinja, ki v Koreji živi že 21 let."),
                ("Elle est très réputée dans le «pays du matin calme» car", ["elle a épousé un Coréen très célèbre.", "elle est devenue une star de la télévision.", "elle apprécie énormément les coutumes locales."], "B",
                 "»Figure incontournable de la télévision«."),
                ("Elle a terminé des études de ……", "commerce international", "»diplômée d’une maîtrise de commerce international«."),
                ("Lors de son stage en Corée du Sud, elle avait surtout apprécié ……", "la gentillesse des gens", "»La gentillesse des gens m’avait alors littéralement enchantée.«"),
                ("Lors de son séjour suivant, elle s’était fixé comme objectif ……", "un rapprochement commercial des deux continents", "»j’avais envie d’œuvrer un rapprochement commercial«."),
                ("Son aventure médiatique a commencé en ……", "1995", "»en 1995, j’ai été invitée à une émission du matin«."),
                ("Son mari et elle ont participé à plusieurs émissions pour ……", "présenter leur mode de vie", "Mešani par je bil takrat redkost."),
                ("Les Coréens l’adorent parce qu’elle s’est efforcée d’……", "apprendre leur langue et leurs coutumes (ancestrales)", "»qu’une Occidentale fasse l’effort d’apprendre leur langue«."),
                ("Elle est surnommée ……", "Madame «Oh la la»", "Zaradi govorne navade."),
                ("Actuellement, ses activités médiatiques se focalisent surtout sur ……", "des reportages tournés vers le multiculturalisme / des émissions qui l’intéressent", "Zadnji odstavek."),
            ], navodilo="1.1 Cochez la bonne réponse. 1.2 Complétez les phrases par des informations que vous aurez trouvées dans le texte."),
            REL("François Gabart", {
                "A": "Nikoli ni bil velik žurer; vikendi v Marseillu in šport.", "B": "Vesel čas; »kul« internat, ob koncu tedna kajak in morje.",
                "C": "Da! Konec 2005 je iskal sponzorje, slabo plačan dve leti.", "D": "Lep spomin: obdobja jadranja in vračanje v šolo.",
                "E": "Otroštvo v Charenti, uro in pol od morja; sobotno leto na jadrnici.", "F": "Sploh ne! Starša sta vedela, da ni za veliko podjetje.",
                "G": "Bolj priden; zanimalo ga je vse tehnično.", "H": "Edino pravilo: vložiti vse in ne delati stvari površno.",
                "I": "Nikoli ni nehal jadrati; tako je ohranil željo.", "J": "Starša sta se morda bala, a nikoli nista dvomila v njegovo odločitev.",
                "K": "Inženirska diploma odpira poklice v svetu jadranja.", "L": "Zaključna praksa pri Raphaëlu Dinelliju je bila odločilna.",
            }, [
                ("Le champion de course au large que vous êtes n’a pas grandi au bord de la mer…", "E", "»à une heure et demie de la mer«."),
                ("Quels souvenirs gardez-vous de vos années lycée?", "B", "»C’était une période gaie.«"),
                ("Quel genre d’élève étiez-vous?", "G", "»Plutôt bosseur.«"),
                ("Après votre bac, … vous avez choisi de rejoindre l’INSA Lyon … Pourquoi?", "K", "»Le diplôme d’ingénieur pouvait me conduire à pas mal de métiers … de la voile«."),
                ("Avez-vous aimé être étudiant et sportif de haut niveau en même temps?", "D", "»C’était intense, mais super!«"),
                ("Faisiez-vous beaucoup la boum à cette époque?", "A", "»ne jamais avoir été un gros fêtard«."),
                ("À quel moment avez-vous décidé de devenir navigateur professionnel?", "L", "»Mon stage de fin d’études … a été le moment décisif«."),
                ("C’était un pari quand même assez audacieux… Qu’en ont pensé vos parents?", "J", "»jamais ils ne m’ont fait part d’un doute«. Ključ dopušča le J, čeprav govori o starših tudi odveč F."),
                ("Avez-vous connu des moments de doute?", "C", "»Oui! … payé au lance-pierre… Cela a duré pendant deux ans!«"),
                ("Quels conseils donneriez-vous à un jeune qui a une passion, mais hésite à en vivre?", "H", "»S’investir à fond«. Odveč sta F in I."),
            ], navodilo="Reliez les questions (marquées par des chiffres) aux réponses (marquées par les lettres). Attention: il y a plus de réponses que de questions."),
        ],
        "B": [
            MOT("Robert Schuman, l’homme qui posa les premières pierres de l’Europe moderne", [
                ("générosité", "généreux", "Pridevnik ob »Cet homme« (m. sp.)."),
                ("aider", "aide", "»apporter son aide«: samostalnik."),
                ("envoi", "envoyer", "»se faire + nedoločnik«."),
            ], navodilo="1.1 Complétez les espaces vides par le terme convenable tiré de la même famille de mots que le mot en italique.", poglavja=["besedisce_fr"]),
            TLC("Robert Schuman, l’homme qui posa les premières pierres de l’Europe moderne", [
                (["Le", "En", "Au"], "B", "Mesec z letnico: En juin 1946."),
                (["à", "de", "pour"], "A", "»réussir à + nedoločnik«."),
                (["ses", "leurs", "vos"], "A", "En lastnik (Schuman), več idej: ses idées."),
                (["que", "dont", "qui"], "C", "Osebek odvisnega stavka: … (C.E.C.A.) qui deviendra réalité."),
                (["forte", "force", "fortement"], "A", "Pridevnik ob »opposition« (ž. sp.)."),
            ], navodilo="1.2 Cochez la bonne réponse.", poglavja=["zaimki_fr", "besedisce_fr"]),
            MOT("Comment s’est construite l’Union européenne?", [
                ("naître", "est née", "Passé composé s pomožnikom être; ujemanje z »L’Union«."),
                ("mettre", "ont mis", "Enkratno dejanje."),
                ("viser", "visait", "Opis namena: imparfait."),
                ("être créé", "ont été créés", "Trpnik; ujemanje z »Des liens« (m. sp. mn.)."),
                ("pouvoir", "pouvaient (sprejemljivo: ont pu)", "Opis stanja v preteklosti."),
                ("introduire", "ont introduit", "Enkratno dejanje."),
                ("s’agrandir", "s’est agrandie (sprejemljivo: s’agrandissait)", "Povratni glagol; ujemanje z »l’Union«."),
                ("être", "étaient (sprejemljivo: ont été)", "Opis."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses au passé.", poglavja=["passe_compose_fr", "imparfait_fr"]),
            TL("Qu’est-ce qu’on boit?", [
                ("mais (sprejemljivo: pourtant / cependant / et)", "Nasprotje: zamenjujemo ju, a nista isto."),
                ("avec", "»avec modération«."),
                ("qui (sprejemljivo: elles)", "»des boissons «excitantes», qui agissent«."),
                ("aux", "»déconseiller à quelqu’un de …«: aux enfants."),
                ("les (sprejemljivo: en)", "»on les trouve« (pijače)."),
                ("en", "Gerondif: qu’en bougeant."),
                ("les", "Presežnik: parmi les plus consommés."),
                ("leur (sprejemljivo: ce)", "»leur succès« (obeh pijač)."),
                ("de", "Količina: 80 mg de caféine."),
                ("pour", "»connus pour«."),
            ], navodilo="Lisez attentivement le texte et complétez-le (un mot par espace).", poglavja=["zaimki_fr", "cleni_fr"]),
        ],
    },
    2: {
        "A": [VOYAGE],
        "B": [
            REP("Le lieu et le maquereau", [
                ("Que sont le lieu et le maquereau?", "Des poissons.", "»deux poissons de saison«."),
                ("À partir de quel prix peut-on acheter le maquereau?", "À partir de 6 € le kilo.", "»on le trouve à partir de 6 € le kilo«."),
                ("Sous quelle forme peut-on le préparer quand il est frais?", ["En purée.", "En tartare.", "En croquette."], "B", "»Quand il est très frais, on peut en faire un tartare«."),
                ("À combien de degrés faut-il le cuire?", ["À 120 degrés.", "À 160 degrés.", "À 180 degrés."], "C", "»20 minutes à 180 degrés«."),
                ("Combien d’espèces de lieu peut-on acheter?", ["Deux.", "Trois.", "Quatre."], "A", "Sajev črni in rumeni."),
                ("Quel est celui que les enfants préfèrent?", ["Le lieu entier.", "Le lieu noir.", "Le lieu à la meunière."], "B", "»C’est un poisson qui plaît beaucoup aux enfants.«"),
                ("Que sont les darnes?", ["Des tranches.", "Des croquettes.", "Des épices."], "A", "»en tranches, c’est ce qu’on appelle les darnes«."),
                ("Quand il est préparé à la meunière, dans quoi fait-on cuire le lieu?", ["Dans de l’eau.", "Dans de l’huile.", "Dans du beurre."], "C", "»façon meunière dans du beurre«."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions suivantes ou cochez la bonne réponse."),
        ],
    },
    3: [
        PIS("Lettre personnelle", "Vous êtes à l’hôpital. Vous écrivez une lettre à votre correspondant(e) français(e) pour l’en informer. Vous expliquerez ce qui "
            "s’est passé (où et comment). Vous lui ferez part du diagnostic et décrirez votre état d’esprit.", [], "120–150", [
            "## Zgradba pisma",
            ("Kraj, datum, nagovor.", "»Cher Paul, / Chère Anne,«"),
            ("Novica: v bolnišnici si.", "»Je t’écris de l’hôpital …«"),
            ("Kaj, kje in kako se je zgodilo.", "Passé composé in imparfait: »Je faisais du ski quand je suis tombé(e) …«"),
            ("Diagnoza in razpoloženje.", "»Le médecin a dit que …«, »Je m’ennuie / Je suis optimiste …«"),
            ("Pozdrav.", "120–150 besed."),
        ], 15),
        COMP("Dans une composition, vous traiterez un des deux sujets proposés.", [
            "L’amitié apporte aussi bien joie que tristesse. Quelle est la plus grande déception que vous ayez vécue dans ce domaine?",
            "Mener une vie saine est cher. Commentez cette affirmation.",
        ], "220–250", [
            "## Načrt za drugo temo (zdravo življenje)",
            ("Uvod: zdravo življenje je v modi.", "Postavi vprašanje."),
            ("Kaj je drago: bio hrana, fitnes, športna oprema.", "Primeri."),
            ("Kaj je poceni ali brezplačno: hoja, kolo, spanec, domača kuhinja.", "»Pourtant, …«"),
            ("Sklep: lastno stališče.", "220–250 besed."),
            "Pri prvi temi opiši razočaranje v prijateljstvu (passé composé in imparfait) in kaj si se iz njega naučil(a).",
        ], 20),
    ],
}

VR = {
    1: {
        "A": [
            REL("Jean-Christophe Ruffin", {
                "A": "Zlata doba humanitarnega dela ni minila.", "B": "Nima ambicij glede sloga; želi zgodbo povedati čim več bralcem.",
                "C": "V medicini ni našel, kar je pričakoval; angažma je iskal drugje.", "D": "Ne ve, zakaj knjiga uspe; čas je ugoden za pobeg in korenine.",
                "E": "Izkušnja mu je pomagala čez 60. leto; obred prehoda.", "F": "To mu ne zadošča; pisanje dopolnjuje medicino.",
                "G": "Medicina je način gledanja na druge in svet.", "H": "Gradi le knjige; v življenju se mu dogaja nepričakovano.",
                "I": "Vzgojil ga je dedek, njegov očetovski lik.", "J": "Zavedal se je, kaj mu manjka: njene prisotnosti, polnega hladilnika.",
                "K": "Status akademika doživlja kot odgovornost, ne čast.", "L": "Odnosi so bili tako burni, da jih še ne razume.",
            }, [
                ("Votre nouvel ouvrage … est en tête des ventes de livres. Comment expliquez-vous un tel succès?", "D", "»Il est impossible de savoir pourquoi un livre marche ou pas«."),
                ("Est-ce un hasard si … «ce chemin vous a pris» à ce moment de votre vie?", "E", "»Je venais d’avoir 60 ans«."),
                ("Après la médecine, l’humanitaire, la politique, l’écriture, quelle nouvelle vie préparez-vous?", "H", "»La seule chose que je construis, ce sont mes livres«."),
                ("L’action humanitaire est devenue bien plus dangereuse …?", "A", "»Je ne suis pas d’accord avec ceux qui disent que l’âge d’or de l’humanitaire est passé.«"),
                ("Pourquoi avez-vous quitté la médecine?", "C", "»Je n’y ai pas trouvé ce que j’en attendais.«"),
                ("Votre grand-père avait été médecin dans les tranchées … Il semble avoir eu une forte influence sur votre parcours…", "I", "»C’est lui qui m’a élevé«."),
                ("Comment étaient les rapports avec votre mère?", "L", "»Ils étaient tellement violents, passionnels«."),
                ("Vous aviez conscience de son absence quand, à l’âge de dix ans, vous l’avez rejointe …?", "J", "»Je m’en rendais compte en mesurant tout ce qui me manquait«."),
                ("Elle serait surtout très fière de vous savoir à l’Académie française!", "K", "»Ce n’est pas certain…«"),
                ("Je pensais qu’après Compostelle vous seriez définitivement zen et vous ne feriez plus qu’écrire tranquillement chez vous…", "F", "»Mais cela ne me suffit pas.« Odveč sta B in G."),
            ], navodilo="Reliez les questions (marquées par des chiffres) aux réponses (marquées par des lettres). Attention: il y a plus de réponses que de questions."),
            REP("Le cas Sneijder", [
                ("Le titre qui résumerait le mieux cet extrait est", ["Un congrès scientifique à Montréal.", "Une journée tragique.", "Les fêtes de fin d’année entre amis."], "B", "Hči umre v nesreči dvigala."),
                ("Marie exerçait le métier de", ["médecin.", "dentiste.", "chirurgien."], "B", "»puis … de la dentisterie«; ima zobozdravniško ordinacijo."),
                ("Marie et son père se sont retrouvés", ["le premier janvier.", "le 4 janvier.", "le 29 décembre."], "B", "»Le 4 au matin, Marie arriva en ville«."),
                ("Avant de rencontrer son père, Marie", ["a rendu visite à un de ses confrères.", "a assisté à un congrès de chirurgie dentaire.", "a passé quelques jours dans une maison près d’un lac."], "C",
                 "Praznike je preživela v kočije ob jezeru Cloutier; kolega obišče šele po srečanju z očetom."),
                ("L’accident a eu lieu", ["dans une tour.", "au palais des congrès.", "dans un café."], "A", "»cette tour de bureaux«, 28. nadstropje."),
                ("Dans l’ascenseur, les passagers", ["ont paniqué.", "ont échangé quelques mots.", "n’ont échangé aucun mot."], "C", "»Nous ne nous sommes ni salués ni parlé«."),
                ("Les personnes mortes dans l’accident étaient au nombre de", ["cinq.", "quatre.", "trois."], "B", "»Marie et les trois autres passagers moururent«."),
                ("Le narrateur attribue l’accident", ["à un nombre trop élevé de passagers.", "à une panne d’électricité.", "au destin."], "C", "»la convocation du destin«."),
                ("Dans la phrase «Il devait lui remettre des documents de recherche …» (lignes 21–22), lui renvoie à:", "Marie (la fille du narrateur)", "Kolega naj bi dokumente izročil Marie."),
                ("Trouvez dans le texte l’équivalent de «J’ai miraculeusement survécu.».", "J’avais pu me faufiler entre les mailles du destin.", "54. vrstica."),
            ], navodilo="2.1 Cochez la bonne réponse. 2.2 Répondez aux questions conformément aux consignes."),
        ],
        "B": [
            MOT("Louise Michel, une institutrice engagée", [
                ("partager", "partageait (sprejemljivo: a partagé)", "Opis otroštva: imparfait."),
                ("appeler", "appelait", "Ponavljajoče se dejanje."),
                ("recevoir", "a reçu", "Zaključeno dejanje."),
                ("s’opposer", "s’est opposée", "»Très vite«: enkratno; ujemanje z »elle«."),
                ("devenir", "est devenue", "Pomožnik être; ujemanje."),
                ("faire", "faisait", "Ponavljajoče se dejanje."),
                ("ne pas être apprécié", "n’étaient pas appréciées (sprejemljivo: n’ont pas été appréciées)", "Trpnik; ujemanje z »Ses nouvelles méthodes«."),
                ("mourir", "est morte", "Pomožnik être; ujemanje."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses au passé.", poglavja=["passe_compose_fr", "imparfait_fr"]),
            MOT("D’où vient la Palme d’or?", [
                ("exception", "exceptionnel", "Pridevnik ob »ce trophée« (m. sp.)."),
                ("lycée", "lycéenne", "»l’une lycéenne, l’autre étudiante« (ž. sp.)."),
                ("impatient", "impatience", "»avec impatience«."),
                ("fabrication", "fabriquer", "»pour + nedoločnik«."),
                ("égal", "égalité", "»en cas d’égalité«."),
                ("sinonim: fermeture", "clôture", "»la cérémonie de clôture«."),
                ("sinonim: imaginer", "concevoir (sprejemljivo: Figure-toi / se figurer)", "»de concevoir un trophée«."),
                ("sinonim: attribuer", "décerner (sprejemljivo: est remise / remettre)", "»de décerner deux trophées«."),
            ], navodilo="2.1 Complétez les espaces vides par le terme de la même famille de mots. 2.2 Trouvez les synonymes dans le texte.", poglavja=["besedisce_fr"]),
            TL("Mais où sont passés les papillons?", [
                ("insectes (sprejemljivo: animaux / espèces)", "Metulji so žuželke."),
                ("résultats (sprejemljivo: chiffres / données / réponses)", "»publier les résultats d’une enquête«."),
                ("qu’", "»ne servent qu’à«: le."),
                ("en", "»qui en mangent beaucoup« (metuljev)."),
                ("car (sprejemljivo: puisqu’)", "Vzrok."),
                ("besoin", "»avoir besoin de«."),
                ("disparition (sprejemljivo: mort)", "»la cause … de la disparition des papillons«."),
                ("moins (sprejemljivo: peu)", "»moins d’espace«."),
                ("pesticides (sprejemljivo: produits / engrais / insecticides)", "»des produits chimiques répandus dans les champs«."),
                ("en", "»migre en ville«."),
            ], navodilo="Lisez attentivement le texte et complétez-le (un mot par espace).", poglavja=["besedisce_fr", "zaimki_fr"]),
        ],
    },
    2: {
        "A": [VOYAGE],
        "B": [
            REP("Le lieu et le maquereau", [
                ("Que sont le lieu et le maquereau?", "Des poissons.", "»deux poissons de saison«."),
                ("À partir de quel prix peut-on acheter le maquereau?", "À partir de 6 € le kilo.", "»à partir de 6 € le kilo«."),
                ("Sous quelle forme peut-on le préparer quand il est frais?", "En tartare.", "»on peut en faire un tartare«."),
                ("À combien de degrés faut-il le cuire?", "À 180 degrés.", "»20 minutes à 180 degrés«."),
                ("Quelles sont les deux espèces de lieu?", "Le lieu noir et le lieu jaune.", "»il y a le lieu noir et le lieu jaune«."),
                ("Lequel des deux les enfants préfèrent-ils?", "Le lieu noir.", "»un poisson qui plaît beaucoup aux enfants«."),
                ("Que sont les darnes?", "Des tranches (de poisson).", "»en tranches, c’est ce qu’on appelle les darnes«."),
                ("Quand il est préparé à la meunière, dans quoi fait-on cuire le lieu?", "Dans du beurre.", "»façon meunière dans du beurre«."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions suivantes."),
        ],
    },
    3: [
        PIS("Lettre personnelle", "Vaš prijatelj/-ica iz Francije vam je svetoval/-a poletni tečaj francoščine na Sorbonne Nouvelle v Parizu (60 ur, 4 ure "
            "dopoldne, predavanja in kulturni izleti, skupine po ravneh). Sedaj obiskujete ta tečaj. Napišite mu/ji pismo, v katerem podrobneje predstavite tečaj, "
            "ki ga obiskujete. Poudarite, kaj vas zelo navdušuje. Opišite tudi, kako ste spoznali nekaj tujih študentov in kaj vam je izjemno všeč v Parizu.", [], "150–180", [
            "## Zgradba pisma",
            ("Kraj (Pariz), datum, nagovor; zahvala za nasvet.", "»Merci de m’avoir conseillé ce cours!«"),
            ("Predstavitev tečaja.", "Sedanjik: »Les cours ont lieu le matin …«"),
            ("Kaj te navdušuje.", "»Ce qui me plaît le plus, c’est …«"),
            ("Spoznavanje tujih študentov.", "Passé composé."),
            ("Kaj ti je všeč v Parizu; pozdrav.", "150–180 besed."),
        ], 15),
        COMP("Dans une composition, vous traiterez le sujet proposé.", [
            "La violence est un élément présent tout au long du roman. Sous quelle forme se manifeste-t-elle? Appuyez-vous sur des exemples tirés du roman et donnez "
            "aussi votre point de vue sur ce thème.",
        ], "250–300", [
            "## Načrt",
            ("Uvod: nasilje v romanu ni le fizično.", "Teza."),
            ("Nasilje ulice: No, brezdomstvo, nevarnost, alkohol.", "Konkretni prizori."),
            ("Tiho nasilje: materina odsotnost, osamljenost, izključenost, šola.", "Primeri iz romana."),
            ("Tvoje mnenje o nasilju v družbi.", "250–300 besed."),
        ], 20, delo="Delphine de Vigan: «No et moi»"),
    ],
}
