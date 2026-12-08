# Francoščina, spomladanski rok 2020 (M201-261-1-1/2/3 osnovna, M201-262-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M201-261-1-4; razlage so naše.
LETO, ROK = 2020, "spomladanski"
DATUM = "torek, 16. junij 2020"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m201-261-1-1/2020101314525128/?m=1602593571", 2: "https://www.ric.si/mma/m201-261-1-2/2020101314525211/?m=1602593572", 3: "https://www.ric.si/mma/m201-261-1-3/2020101314525323/?m=1602593573"},
    "VR": {1: "https://www.ric.si/mma/m201-262-1-1/2020101314525509/?m=1602593575", 2: "https://www.ric.si/mma/m201-262-1-2/2020101314525651/?m=1602593576", 3: "https://www.ric.si/mma/m201-262-1-3/2020101314525711/?m=1602593577"},
    "ocenjevanje": "https://www.ric.si/mma/m201-261-1-4/2020101314525461/?m=1602593574",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2020101512454717",
}
TOCKE = {("OR", 1): 46, ("OR", 2): 18, ("OR", 3): 35, ("VR", 1): 46, ("VR", 2): 18, ("VR", 3): 35}

VIRI = {
    "En solo, il parcourt l’Europe à vélo": ("Članek o mladem kolesarju", "Marc je deset mesecev sam s kolesom potoval po 24 državah EU."),
    "Isabelle Adjani": ("D’après: parismatch.com", "Intervju z igralko Isabelle Adjani o slavi, ženskah, medijih in družini; dva odgovora sta odveč."),
    "Pourquoi faut-il prendre soin de l’océan?": ("D’après: OKAPI Nº 2267", "Članek o pomenu oceanov. Najprej besedotvorje, nato izbirne vrzeli."),
    "Célibataire, et alors?": ("D’après: Okapi Nº 2267", "Pismo fanta, ki se mu posmehujejo, ker nima punce, in odgovor revije. Glagoli v ustrezni obliki."),
    "Bébé orang-outan deviendra grand!": ("D’après: 1jour1actu.com, 2016", "Članek o mladiču orangutana v živalskem vrtu Amnéville. Besedilo z vrzelmi."),
    "Fraises espagnoles: consternaçion!": ("D’après: parismatch.com", "Kritičen članek o brezokusnih zimskih jagodah iz Španije."),
    "Le Club des Incorrigibles Optimistes": ("Jean-Michel Guenassia, «Le Club des Incorrigibles Optimistes»",
        "Odlomek iz romana: pripovedovalcu ob začetku šolskega leta brez slovesa izgine najboljši prijatelj Nicolas."),
    "Cette bouteille a voyagé plus de 108 ans": ("D’après: 1jour1actu.com, 2016", "Novica o steklenici s sporočilom, najdeni po 108 letih. Glagoli v preteklih časih."),
    "Peut-on sauver la mer Morte?": ("D’après: 1jour1actu.com, 2015", "Članek o Mrtvem morju in projektu cevovoda iz Rdečega morja. Besedotvorje in izbirne vrzeli."),
    "C’est quoi, le diabète?": ("D’après: 1jour1actu.com", "Zdravnica otrokom razloži sladkorno bolezen. Besedilo z vrzelmi (ena beseda)."),
    "Idées de voyages": ("France Info, 2/4/2015", "Radijski prispevek s turističnimi ponudbami (Luberon s kolesom, glasbena Italija, Jordanija)."),
    "Bonaparte et l’Égypte": ("France Info", "Radijski prispevek o razstavi o Napoleonovi odpravi v Egipt (1798–1799)."),
}

VOYAGES = VF("Idées de voyages", [
    ("La première offre est destinée aux amateurs de vélo.", "V", "»Les Ocres à vélo«, označena kolesarska pot."),
    ("Le terme ocre figurant dans le titre de ce séjour désigne la couleur des paysages parcourus.", "V", "Pokrajina dobi »une couleur ocre sous le soleil provençal«."),
    ("C’est un séjour d’une semaine.", "F", "»deux nuits en chambre d’hôte«."),
    ("Cette offre est valable seulement jusque fin mai.", "F", "Do 31. maja in spet jeseni."),
    ("La deuxième offre est destinée aux passionnés de musique.", "V", "»Amateurs de musique et d’Italie«."),
    ("Le séjour à Rome est disponible à partir de 730 EUR.", "F", "Od 732 EUR."),
    ("Le séjour à Ravenne n’inclut aucun spectacle.", "F", "Vključena je vstopnica za Traviato."),
    ("La destination du troisième séjour en Italie est Milan.", "V", "»un séjour à Milan avec visite de la Scala«."),
    ("Le dernier séjour en Italie inclut seulement le vol et l’hébergement.", "F", "Tudi nekateri obroki, koncerti in ogledi."),
    ("La troisième offre, celle en Jordanie, est un séjour d’une semaine.", "V", "»pendant cette semaine«."),
], navodilo="Écoutez attentivement l’enregistrement et indiquez si les affirmations suivantes sont vraies (V) ou fausses (F).")

OR = {
    1: {
        "A": [
            REP("En solo, il parcourt l’Europe à vélo", [
                ("Dans quel pays Marc a-t-il participé à un échange étudiant?", "En Finlande.", "»lors d’un programme Erasmus en Finlande«."),
                ("Qu’a-t-il fait avant de continuer ses études?", "Il a fait une pause d’un an. / Il a parcouru l’Europe. / Il a préparé son voyage à vélo.", "»s’offrir une pause d’un an avant de commencer avec son Master 2«."),
                ("Quels sont les deux organismes auxquels il s’est adressé pour financer son voyage?", "La mairie de Suresnes et l’Université de Lille.", "»des demandes de subventions qu’il obtiendra de la mairie de Suresnes … et de l’Université de Lille«."),
                ("Qu’a-t-il prévu d’utiliser comme moyen d’hébergement durant son voyage?", "Une tente (avec un matelas).", "Med opremo: »une tente, un matelas«."),
                ("Selon lui, quels sont les deux avantages des voyages à vélo?", "Faire des rencontres et parcourir de longues distances.", "Kolo omogoča srečanja z ljudmi in dolge razdalje."),
                ("Quelle autre expression utilise-t-il pour parler du vélo?", "Un deux-roues. (sprejemljivo: ce mode de transport)", "»Un gars tout seul sur son deux-roues hyper chargé«."),
                ("Quel a été le comportement des gens au tout début de son voyage?", "Les gens n’étaient pas très accueillants. / Il n’a pas trouvé de porte ouverte.", "»j’ai dû frapper à trente portes avant qu’une famille ne m’ouvre la sienne«."),
                ("Chez qui a-t-il passé deux nuits inoubliables?", "Chez les pompiers grecs.", "»Une fois, ce sont des pompiers grecs …«"),
                ("En compagnie de qui aimerait-il faire ses voyages à vélo dans le futur?", "Avec sa petite amie.", "»De préférence avec sa petite amie«."),
                ("Comment a-t-il l’intention de promouvoir son voyage?", "À travers une exposition photos.", "»il projette de raconter son expérience à travers une exposition photos«."),
            ], navodilo="Répondez aux questions."),
            REL("Isabelle Adjani", {
                "A": "Naslovnice so bile včasih trofeja; danes nočeš biti del vulgarnosti.", "B": "Da, že dolgo nazaj: utrujenost, depresija, napačni filmi.",
                "C": "Nečakinja obiskuje gledališke tečaje; bila bo svetovalna teta.", "D": "Seveda; slavna igralka nikoli ne ve, kdo jo nagovarja in zakaj.",
                "E": "Zanimajo jo novice, a dela premore.", "F": "Zelo težko; pišeta si; prava zrelost je pri 21 letih.",
                "G": "Da, a se je naučila norčevati iz komentarjev o videzu.", "H": "Verjame v umetnost; film »Mommy« je mojstrovina.",
                "I": "Snemala bo z Louis-Julienom Petitom.", "J": "Absolutno; govori v imenu vseh žensk.",
                "K": "Imeti čas za vse, kar bi rada počela.", "L": "Ne, tega ne počne, a se bo morala potruditi.",
            }, [
                ("Votre statut de star a-t-il déjà été un obstacle à une relation amoureuse?", "D", "»une actrice connue ne sait jamais très bien qui s’adresse à elle«."),
                ("Vous vous faites souvent le porte-parole des femmes…", "J", "»Nos paroles d’actrices sont des paroles de femmes.«"),
                ("… jugée sur son apparence. Vous en avez souvent souffert?", "G", "»j’ai essayé de me moquer un petit peu de mon physique«."),
                ("Vous avez dit: «Parfois, j’ai honte quand je me retrouve sur une couverture d’un magazine…»", "A", "»être sur la première page des revues populaires était un trophée«."),
                ("Continuez-vous tout de même à lire la presse?", "E", "»Évidemment, je m’intéresse à l’actualité.«"),
                ("Avez-vous souvent été tentée de tout arrêter?", "B", "»Ça fait un moment déjà, oui.«"),
                ("Vous arrive-t-il de contacter des cinéastes avec lesquels vous aimeriez tourner?", "L", "»Non, cela n’est pas dans mes habitudes.«"),
                ("Que manque-t-il à votre bonheur aujourd’hui?", "K", "»Avoir le temps de faire tout ce que j’aimerais faire…«"),
                ("Votre fils aîné fait ses études de l’autre côté de l’Atlantique…", "F", "»C’est très difficile. On s’écrit …«"),
                ("Quel est votre prochain projet?", "I", "»Je vais tourner avec un nouveau réalisateur«. Odveč sta C in H."),
            ], navodilo="Reliez les questions (marquées par des chiffres) aux réponses (marquées par des lettres). Attention: il y a plus de réponses que de questions."),
        ],
        "B": [
            MOT("Pourquoi faut-il prendre soin de l’océan?", [
                ("protection", "protéger", "»n’oublie pas de les« + nedoločnik."),
                ("chaud", "chaleur", "Za delnim členom »de la« samostalnik."),
            ], navodilo="1.1 Complétez les espaces vides par le terme convenable tiré de la même famille de mots que les mots en italique.", poglavja=["besedisce_fr"]),
            TLC("Pourquoi faut-il prendre soin de l’océan?", [
                (["leurs", "leur", "ses"], "C", "En lastnik (l’océan), več stvari: ses produits."),
                (["dont", "où", "qu’"], "B", "Kraj: au fond des mers, où il reste …"),
                (["nombres", "nombreuses", "nombreux"], "B", "Pridevnik pred »plantes« (ž. sp. mn.)."),
                (["Parmi", "Entre", "Avec"], "A", "»Parmi les 10 espèces« (izmed več kot dveh)."),
                (["d’", "à", "ø"], "A", "»il est possible d’utiliser«."),
                (["suffisant", "suffisants", "suffisamment"], "C", "Prislov ob glagolu »se reproduire«."),
            ], navodilo="1.2 Continuez à lire le texte et cochez la bonne réponse.", poglavja=["besedisce_fr", "zaimki_fr"]),
            MOT("Célibataire, et alors?", [
                ("Dire", "Dis", "Velelnik 2. osebe ednine."),
                ("ne pas voir", "ne vois pas", "Sedanjik z zanikanjem."),
                ("prendre", "prend", "»ça prend du temps«."),
                ("se plaire", "se plaît / se plait", "Z »on« 3. oseba ednine."),
                ("tenir", "tiens", "»si tu tiens à«."),
                ("connaître", "connaissent", "Sedanjik, 3. oseba množine."),
                ("devoir", "dois / devrais / devras / vas devoir", "Ključ sprejme več časov."),
                ("vouloir", "veux / voudrais / voudras", "Ključ sprejme več časov."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses.", poglavja=["sedanjik_fr", "prihodnjik_pogojnik_fr"]),
            TL("Bébé orang-outan deviendra grand!", [
                ("le", "Datum: né le 30 avril 2016."),
                ("cette / leur / une / l’", "»pour cette espèce menacée«."),
                ("à", "»accroché à sa maman«."),
                ("ça / cela (sprejemljivo: il / elle)", "»car cela a été un grand chamboulement«."),
                ("qui", "Poudarjanje osebka: c’est Poutri qui s’occupe."),
                ("lui", "Poudarjeni zaimek: le chef, c’est lui."),
                ("de", "»avoir besoin de«."),
                ("se", "Povratni glagol: se reproduire."),
                ("sur", "Delež: huit sur dix."),
                ("que", "Poudarjalna zgradba: c’est dans le cadre de … que."),
            ], navodilo="Complétez le texte (un mot par espace).", poglavja=["besedisce_fr", "zaimki_fr"]),
        ],
    },
    2: {
        "A": [VOYAGES],
        "B": [
            REP("Bonaparte et l’Égypte", [
                ("Qu’organise l’Institut du Monde arabe pour célébrer l’expédition d’Égypte au XVIIIème siècle?", "Une exposition.", "»une formidable exposition«."),
                ("En quelle année cette expédition a-t-elle commencé?", "En 1798.", "»débute le 19 mai 1798«."),
                ("Combien de jours de cette expédition le journal Le Figaro décrit-il de manière détaillée?", ["2 jours.", "10 jours.", "12 jours."], "C", "»les douze journées de cette épopée«."),
                ("Qui était à la tête de cette expédition?", ["Leclerc.", "Bonaparte.", "Murat."], "B", "»avec à sa tête Bonaparte«."),
                ("Quel âge avait-il au moment de cette expédition?", ["18 ans.", "28 ans.", "38 ans."], "B", "»ce jeune général de 28 ans«."),
                ("En plus des militaires et des artistes, qui a participé à cette expédition?", ["Le Directoire.", "Des écrivains.", "Des scientifiques."], "C", "»des savants, comme Monge, Berthollet«."),
                ("Durant quel mois la victoire des Pyramides s’est-elle déroulée?", ["En mai.", "En juin.", "En juillet."], "C", "»le 21 juillet 1798«."),
                ("Quelle décision le chef de l’expédition prend-il en août 1799?", ["De poursuivre son expédition en Égypte.", "D’entreprendre une nouvelle expédition en Italie.",
                 "De terminer son expédition et de rentrer seul en France."], "C", "»décide de quitter l’Égypte, laissant son armée aux ordres de Kléber«."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions suivantes ou cochez la bonne réponse."),
        ],
    },
    3: [
        PIS("Courriel", "Pour votre anniversaire, vous avez reçu une importante somme d’argent de vos proches. Vous écrivez un mél à votre correspondant(e) "
            "français(e). Vous indiquerez d’abord qui vous a offert cet argent. Vous décrirez ensuite de manière plus précise comment vous l’avez dépensé "
            "et vous expliquerez la raison de votre choix. Vous décrirez enfin la réaction de vos proches face à ce choix.", [], "120–150", [
            "## Zgradba e-sporočila",
            ("Nagovor in novica: kdo ti je podaril denar.", "»Pour mes 18 ans, mes grands-parents m’ont offert …«"),
            ("Kako si ga porabil(a).", "Passé composé: »J’ai acheté …«"),
            ("Zakaj takšna izbira.", "»parce que …«, »car …«"),
            ("Odziv bližnjih.", "»Mes parents ont été surpris …«"),
            ("Pozdrav.", "120–150 besed."),
        ], 15),
        COMP("Dans une composition, vous traiterez un des deux sujets proposés.", [
            "À quoi rêve-t-on quand on a 17 ans?",
            "L’intolérance caractérise de plus en plus notre société. Commentez cette affirmation.",
        ], "220–250", [
            "## Načrt za drugo temo (nestrpnost)",
            ("Uvod: primeri nestrpnosti (rasizem, sovražni govor na spletu).", "Postavi vprašanje."),
            ("Za: družbena omrežja, polarizacija, strah pred drugačnimi.", "Primeri."),
            ("Proti: veliko solidarnosti, prostovoljstva, mladi so odprti.", "»Cependant, …«"),
            ("Sklep: kako krepiti strpnost.", "220–250 besed."),
            "Pri prvi temi opiši sanje sedemnajstletnikov (potovanja, ljubezen, svoboda, poklic) in svoje lastne.",
        ], 20),
    ],
}

VR = {
    1: {
        "A": [
            REP("Fraises espagnoles: consternaçion!", [
                ("Quels sont les deux principaux défauts des fraises que l’on peut acheter en hiver?", "Absence de goût et de parfum (saveur).", "»pas de goût, pas de parfum…«"),
                ("Où étaient vendues les fraises autrefois?", "Sur les marchés proches des lieux de culture.", "Pred petdesetimi leti."),
                ("Qui continue de proposer en France des variétés anciennes de fraises?", "Les producteurs français du Sud-Est et du Sud-Ouest.", "»maintiennent la tradition et respectent la saison«."),
                ("Où les fraises vagabondes ont-elles été créées?", "En Amérique. / Aux États-Unis.", "Ameriški genetik Bringers."),
                ("Quelle technique de production les Espagnols utilisent-ils pour pouvoir proposer des fraises en hiver?", "La production dans des tunnels plastiques.", "»Toutes les cultures sont abritées sous tunnel plastique!«"),
                ("Quel pays européen produit les plus grandes quantités de fraises?", "L’Espagne.", "»les plus gros producteurs de fraises d’Europe«."),
                ("Où les marchands allemands achetaient-ils les fraises avant de les importer massivement de ce pays?", "En France.", "»fief incontesté de la fraise française avant les invasions espagnoles«."),
                ("Quelle est la recommandation de l’auteur aux consommateurs et aux producteurs?", "La patience. / D’attendre la saison.", "»une règle essentielle du plaisir: la patience«."),
                ("Cherchez dans le texte l’équivalent de «on est déçu».", "il faut déchanter", "6. vrstica."),
                ("Cherchez dans le texte l’équivalent de «ne sont pas pris en compte».", "ne font pas partie de ses préoccupations", "21. vrstica."),
            ], navodilo="1.1 Répondez aux questions. 1.2 Cherchez dans le texte l’équivalent des expressions suivantes."),
            REP("Le Club des Incorrigibles Optimistes", [
                ("Dans l’extrait choisi, l’auteur raconte", ["ses vacances d’enfance.", "la disparition de son meilleur ami.", "le déroulement des cours à l’école.", "son changement d’école."], "B",
                 "»Nicolas avait disparu. Mon plus vieil ami.«"),
                ("Pendant les vacances, Nicolas", ["est parti à la mer.", "a aidé son frère à déménager.", "est resté à la maison.", "est parti habiter ailleurs."], "D",
                 "»Ils avaient déménagé fin juillet.«"),
                ("Avant les vacances, Nicolas et le narrateur ont", ["acheté deux albums de leurs chanteurs préférés.", "fait une copie des deux albums de leurs chanteurs préférés.",
                 "emprunté deux albums de leurs chanteurs préférés à la médiathèque.", "regardé deux albums de leurs chanteurs préférés dans un magasin de disques."], "B",
                 "»on avait enregistré un album de Little Richard et un de Jerry Lee Lewis«."),
                ("Le lieu où Nicolas passait d’habitude ses vacances était un lieu", ["agréable et tranquille.", "agréable et animé.", "reculé et désert.", "inhospitalier et bruyant."], "C",
                 "»un bled perdu … réputé pour son ennui mortel«."),
                ("Nicolas accepte d’aider le narrateur pendant les contrôles de mathématiques à condition que le narrateur", ["le paye.", "l’aide à faire ses devoirs de français.",
                 "lui achète des cigarettes.", "lui prête un disque."], "D", "»Je lui ai prêté Blueberry Hill.«"),
                ("Cet épisode a inspiré au narrateur un sentiment de/d’", ["colère.", "indifférence.", "joie.", "jalousie."], "A", "»J’en tremblais de rage et de dépit.«"),
                ("Après le départ de Nicolas, le narrateur", ["a trouvé un autre meilleur ami.", "s’est complètement isolé.", "a changé d’école.", "lui a écrit une lettre."], "B",
                 "»Essayer d’être un homme invisible … plus personne ne m’adressait la parole.«"),
                ("Trouvez dans le texte l’équivalent de «abandonner».", "laisser tomber comme une vieille chaussette (sprejeto tudi: quitter)", "15. vrstica."),
                ("Trouvez dans le texte l’équivalent de «frapper au visage».", "mettre le poing dans la figure", "31. vrstica."),
                ("Dans la phrase «Je ne l’ai pas crue» (ligne 9), «l’» renvoie à", "la concierge", "Ženska oblika deležnika »crue« kaže na hišnico."),
            ], navodilo="2.1 Cochez la bonne réponse. 2.2 Répondez aux questions conformément aux consignes."),
        ],
        "B": [
            MOT("Cette bouteille a voyagé plus de 108 ans", [
                ("être jeté", "a été jetée / avait été jetée", "Trpnik, ujemanje s »cette bouteille«."),
                ("espérer", "espérait", "Stanje: imparfait."),
                ("promettre", "promettait / a promis / avait promis", "Ključ sprejme več časov."),
                ("suivre", "a suivi", "Deležnik glagola suivre je »suivi«."),
                ("recevoir", "a reçu", "Deležnik glagola recevoir je »reçu«."),
                ("rendre", "a rendu / ont rendu / rendait / rendaient", "Osebek je lahko ednina ali množina (odkritje in zgodba)."),
                ("être révélé", "a été révélée", "Trpnik, ujemanje z »l’histoire«."),
                ("vouloir", "voulaient / ont voulu", "Želja: imparfait ali passé composé."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses au passé.", poglavja=["passe_compose_fr", "imparfait_fr"]),
            MOT("Peut-on sauver la mer Morte?", [
                ("dangereux", "dangereusement", "Prislov ob glagolu »baisse«."),
                ("cent", "centaine", "»d’une centaine de kilomètres«."),
                ("sel", "salée", "Pridevnik ob »Elle« (la mer)."),
            ], navodilo="2.1 Complétez par le terme convenable tiré de la même famille de mots.", poglavja=["besedisce_fr"]),
            TLC("Peut-on sauver la mer Morte?", [
                (["de", "par", "avec"], "B", "Vršilec v trpniku: utilisées par ces populations."),
                (["leur", "sa", "son"], "A", "Trije lastniki, ena stvar: leur mer commune."),
                (["quelle", "quels", "quel"], "C", "»à n’importe quel prix« (m. sp.)."),
                (["ceux", "celles", "ces"], "B", "Kazalni zaimek za »les eaux« (ž. sp. mn.)."),
                (["qu’", "d’", "ø"], "A", "»ne sera qu’une goutte d’eau«."),
            ], navodilo="2.2 Continuez à lire le texte et cochez la bonne réponse.", poglavja=["zaimki_fr"]),
            TL("C’est quoi, le diabète?", [
                ("en", "»en souffrent« (souffrir de)."),
                ("mauvais", "»un mauvais fonctionnement«."),
                ("qui", "Oziralni zaimek v vlogi osebka."),
                ("mal / incorrectement", "»S’il est mal soigné«."),
                ("quand / lorsqu’", "»quand on est enfant«."),
                ("plus", "»non plus«."),
                ("guérir / combattre / vaincre", "Soigner ≠ guérir."),
                ("mettre / introduire", "»la dose d’insuline à mettre dans leur seringue«."),
                ("goutte / quantité", "»une petite goutte de sang«."),
                ("rendre", "»rendre la vie des personnes diabétiques plus facile«: rendre + pridevnik."),
            ], navodilo="Lisez attentivement le texte et complétez-le (un mot par espace).", poglavja=["besedisce_fr", "zaimki_fr"]),
        ],
    },
    2: {
        "A": [VOYAGES],
        "B": [
            REP("Bonaparte et l’Égypte", [
                ("Qu’organise l’Institut du Monde arabe pour célébrer l’expédition d’Égypte au XVIIIème siècle?", "Une exposition.", "»Bonaparte et l’Égypte, Feux et Lumières«."),
                ("En quelle année cette expédition a-t-elle commencé?", "En 1798.", "19. maja 1798."),
                ("Combien de jours de cette expédition le journal Le Figaro décrit-il de manière détaillée?", "12 jours.", "»les douze journées«."),
                ("Qui était à la tête de cette expédition?", "Bonaparte.", "»avec à sa tête Bonaparte«."),
                ("Quel âge avait-il au moment de cette expédition?", "28 ans.", "»ce jeune général de 28 ans«."),
                ("En plus des militaires et des artistes, qui a participé à cette expédition?", "Des savants.", "Monge, Berthollet, Geoffroy Saint-Hilaire."),
                ("Durant quel mois la victoire des Pyramides s’est-elle déroulée?", "En juillet.", "21. julija 1798."),
                ("Quelle décision le chef de l’expédition prend-il en août 1799?", "De quitter l’Égypte. / De laisser le commandement des troupes à Kléber.", "»décide de quitter l’Égypte, laissant son armée aux ordres de Kléber«."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions suivantes."),
        ],
    },
    3: [
        PIS("Courriel", "Že dalj časa je vaš najboljši prijatelj/vaša najboljša prijateljica nezadovoljen(a) s svojim videzom. Napišite mail svojemu francoskemu "
            "prijatelju/svoji francoski prijateljici, v katerem opišete problem svojega prijatelja/svoje prijateljice. Opišite tudi, kaj je vaš prijatelj/vaša "
            "prijateljica že naredil(a) in kaj namerava narediti v kratkem, da reši omenjeni problem. Omenite tudi svoj nasvet, da bi prijatelju/prijateljici pomagali.",
            [], "150–180", [
            "## Zgradba e-sporočila",
            ("Nagovor in uvod.", "Tikanje."),
            ("Problem prijatelja (videz, samozavest).", "»Mon meilleur ami n’est pas content de son apparence …«"),
            ("Kaj je že naredil(a).", "Passé composé."),
            ("Kaj namerava.", "Futur proche: »Il va s’inscrire …«"),
            ("Tvoj nasvet.", "»Je lui ai conseillé de …«; pozdrav; 150–180 besed."),
        ], 15),
        COMP("Dans une composition, vous traiterez le sujet proposé.", [
            "En quoi une jeune fille d’aujourd’hui peut-elle se reconnaître dans le personnage de Cécile ou se différencier d’elle? Appuyez-vous sur des exemples tirés du roman.",
        ], "250–300", [
            "## Načrt",
            ("Uvod: Cécile, sedemnajstletnica iz petdesetih let, poletje z očetom na Azurni obali.", "Teza."),
            ("Podobnosti: želja po svobodi, prva ljubezen (Cyril), upor proti avtoriteti (Anne).", "Konkretni prizori."),
            ("Razlike: brezskrben odnos do šole, manipulacija, drugačen družbeni okvir.", "Primerjava z današnjimi dekleti."),
            ("Sklep: lastno stališče.", "250–300 besed."),
        ], 20, delo="Françoise Sagan: «Bonjour tristesse»"),
    ],
}
