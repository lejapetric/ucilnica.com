# Francoščina, spomladanski rok 2017 (M171-261-1-1/2/3 osnovna, M171-262-1-1/2/3 višja raven). Naloge RIC,
# rešitve po navodilih za ocenjevanje M171-261-1-4; razlage so naše.
LETO, ROK = 2017, "spomladanski"
DATUM = "ponedeljek, 5. junij 2017"
RIC = {
    "OR": {1: "https://www.ric.si/mma/m171-261-1-1/2017101014413001/?m=1507639285", 2: "https://www.ric.si/mma/m171-261-1-2/2017101014413111/?m=1507639286", 3: "https://www.ric.si/mma/m171-261-1-3/2017101014413252/?m=1507639287"},
    "VR": {1: "https://www.ric.si/mma/m171-262-1-1/2017101014413454/?m=1507639289", 2: "https://www.ric.si/mma/m171-262-1-2/2017101014413549/?m=1507639290", 3: "https://www.ric.si/mma/m171-262-1-3/2017101014413622/?m=1507639291"},
    "ocenjevanje": "https://www.ric.si/mma/m171-261-1-4/2017101014413399/?m=1507639288",
    "posnetek": "https://www.ric.si/mma_bin.php?id=2017102414280264",
}
TOCKE = {("OR", 1): 46, ("OR", 2): 18, ("OR", 3): 35, ("VR", 1): 46, ("VR", 2): 18, ("VR", 3): 35}

VIRI = {
    "À 17 ans, elle est déjà patronne!": ("D’après: femmeactuelle.fr, 2015", "Sedemnajstletna Océanne pusti gimnazijo in prevzame trgovino s kozmetiko."),
    "Interview avec la chanteuse algérienne Fella Ababsa": ("D’après: magharebia.com", "Intervju z alžirsko pevko Fello Ababsa; dva odgovora sta odveč."),
    "À l’école des pompiers": ("D’après: 1jour1actu.com, 2014", "Članek o tečaju za mlade gasilce. Izbirne vrzeli in besedotvorje."),
    "Le jour où j’ai eu du courage": ("D’après: Okapi Nº967", "Trije najstniki pripovedujejo o svojem pogumnem dejanju. Glagoli v preteklem času."),
    "Stromae veut se faire oublier pendant trois ou quatre ans": ("D’après: lepoint.fr, 2014", "Članek o premoru pevca Stromaeja. Besedilo z vrzelmi (ena beseda)."),
    "Juste avant le bonheur": ("Agnès Ledig, «Juste avant le bonheur»", "Odlomek iz romana: Paul Moissac, ki ga je zapustila žena, prvič sam nakupuje in na blagajni spozna Julie."),
    "Truffaut, toujours vivant": ("D’après: Le français dans le monde, Nº396", "Članek o razstavi o režiserju Françoisu Truffautu v Francoski kinoteki."),
    "Un musée tout nouveau pour Picasso": ("D’après: 1jour1actu.com, 2014", "Članek o ponovnem odprtju Picassovega muzeja. Glagoli v preteklem času."),
    "Le vélo": ("D’après: Goscinny et Sempé, «Les histoires du Petit Nicolas»", "Mali Nikolaj dobi kolo. Odvisni govor pretvori v premega."),
    "Des adultes apprennent à lire et à écrire": ("D’après: 1jour1actu.com, 2014", "Članek o tečajih opismenjevanja za odrasle. Besedilo z vrzelmi (ena beseda)."),
    "Jean II le Bon": ("France Info, 26/3/2014", "Radijski prispevek o kralju Ivanu II. Dobrem in bitki pri Poitiersu leta 1356."),
    "Les frères Montgolfier": ("France Info, 10/1/2014", "Radijski prispevek o prvih poletih z balonom na topel zrak leta 1783."),
}

JEAN = VF("Jean II le Bon", [
    ("Le personnage dont il est question dans l’enregistrement est le roi Jean II.", "V", "»le roi de France, Jean II«."),
    ("Il est devenu roi de France en 1319.", "F", "Leta 1319 se je rodil, kralj je postal 1350."),
    ("C’est lui qui dirige la bataille contre les Anglais en 1356.", "V", "Šest let po kronanju se sam odpravi v boj proti Angležem."),
    ("Son adversaire est surnommé le Roi noir.", "F", "»le Prince de Galles, surnommé le Prince Noir«."),
    ("Jean II est surnommé Jean le Courageux.", "F", "»le surnom de bon, c’est-à-dire de brave«: Jean le Bon."),
    ("Lors de cette bataille, il est aidé par ses fils.", "V", "»Il était pourtant entouré par ses fils«."),
    ("Après la défaite de la France, le pays est dirigé par le frère du roi.", "F", "»dirigé par son fils, le dauphin«."),
    ("Les ennemis réclament 1.000.000 d’écus d’or pour la libération du roi de France.", "F", "»trois millions d’écus d’or«."),
    ("Jean II revient en France quatre ans plus tard.", "V", "»libéré au bout de quatre ans«."),
    ("C’est à cette époque que naît une nouvelle monnaie, le franc.", "V", "»c’est l’acte de naissance du franc«."),
], navodilo="Écoutez attentivement l’enregistrement et indiquez si les affirmations suivantes sont vraies (V) ou fausses (F).")

OR = {
    1: {
        "A": [
            REP("À 17 ans, elle est déjà patronne!", [
                ("Qu’est-ce qui a attiré l’attention d’Océanne pour qu’elle ouvre ensuite son propre magasin de cosmétiques?", "Un panneau («À céder»).", "»Quand j’ai vu le panneau «À céder» sur la devanture …«"),
                ("Comment se sentait-elle à l’école?", "Mal. / Elle s’ennuyait. / Elle ne tenait pas en place.", "»rester assise des heures en cours m’était insupportable«."),
                ("Qui Océanne a-t-elle aidé avant de devenir patronne?", "Sa mère.", "»J’ai donné un coup de main à ma mère qui tenait un café.«"),
                ("De quel document Océanne a-t-elle eu besoin pour ouvrir son propre magasin?", "De l’attestation d’émancipation.", "Pri 17 letih je mladoletna, zato potrebuje sodno potrdilo."),
                ("Qui a surtout soutenu Océanne quand elle a commencé son activité de commerçante?", "L’ancienne gérante (et les clients).", "»L’ancienne gérante a été d’une aide précieuse.«"),
                ("En plus de vendre, que propose-t-elle aux clients?", "Elle leur donne des conseils.", "»des personnes très différentes qu’il faut conseiller«."),
                ("Que fait Océanne après son travail au magasin?", "Elle suit des cours (de droit) par correspondance.", "»Le soir … je suis des cours par correspondance.«"),
                ("Quel trait de caractère distingue Océanne?", "Elle est sûre d’elle / décidée / déterminée.", "»quelqu’un de mâture, sûre d’elle et de sa décision«."),
                ("Trouvez dans le texte l’équivalent de «À mon avis».", "Selon moi", "16. vrstica."),
                ("Trouvez dans le texte l’équivalent de «me faire confiance».", "croire en moi", "20.–21. vrstica."),
            ], navodilo="Lisez attentivement le texte, puis répondez aux questions."),
            REL("Interview avec la chanteuse algérienne Fella Ababsa", {
                "A": "Pas du tout! Sistem je odrinil umetnike.", "B": "Navdušena nad vsemi udeleženci; sama take priložnosti ni imela.",
                "C": "Vous avez raison. Odraščala v glasbeni družini.", "D": "C’est vrai. Napadi spletnih uporabnikov zaradi izjave o Bilalu.",
                "E": "Pri 15 letih začela nastopati, pri 20 v London.", "F": "Non, non! Z legendo se ne bi primerjala.",
                "G": "Si! Navdušenje in mešana glasba, ljubezen kot tema.", "H": "Ljudje so narobe razumeli refren; Oum Kalthoum iz spoštovanja.",
                "I": "Težko vprašanje; bližje ji je arabski svet.", "J": "Souvent: včasih le alžirski jezik in glasba izrazita, kar želi.",
                "K": "Ta slog arabske glasbe ji odkriva nov del nje same.", "L": "Je n’en ai pas. Rada poje vse.",
            }, [
                ("Vous avez grandi au son de la musique populaire algérienne et andalouse. J’ai l’impression que cette musique a influencé votre style musical?", "C", "»Vous avez raison … je viens d’une famille de musiciens«."),
                ("Vos débuts?", "E", "»C’est à l’âge de 15 ans que j’ai commencé à me produire …«"),
                ("Aimez-vous le raï?", "K", "»Ce style de musique arabe …« (raï je alžirski glasbeni slog). Ključ dopušča le K, čeprav bi se lahko prilegal tudi odveč G (»Si!«)."),
                ("Est-il vrai que vous êtes la nouvelle Oum Kalthoum?", "F", "»Je n’oserais pas me comparer à cette chanteuse«."),
                ("Une des chansons de votre album «Ahl Ettarab» vous a valu de nombreuses critiques.", "H", "»de nombreuses personnes ont mal interprété le refrain«."),
                ("Êtes-vous contente du statut des chanteurs dans votre pays?", "A", "»le système algérien a marginalisé ses artistes«."),
                ("Quel est votre public préféré?", "I", "»Il m’est difficile de répondre … plus proche du monde arabe«."),
                ("Avez-vous débuté votre carrière grâce à des émissions comme «Studio 2M»? Que pensez-vous de ce concept d’émission?", "B", "»Pour ma part, je n’ai pas eu la chance d’avoir une telle opportunité.«"),
                ("Quel est votre style préféré?", "L", "»Je n’en ai pas.«"),
                ("En ce moment, vous vous sentez blessée et méprisée dans votre propre pays?", "D", "»Je m’estime injustement «lynchée» et «insultée».« Odveč sta G in J."),
            ], navodilo="Reliez les questions (marquées par des chiffres) aux réponses (marquées par des lettres). Attention: il y a plus de réponses que de questions."),
        ],
        "B": [
            TLC("À l’école des pompiers", [
                (["de", "ø", "pour"], "A", "»rêver de + nedoločnik«."),
                (["les", "aux", "des"], "A", "»aider quelqu’un«: neposredni predmet, aider les victimes."),
                (["sportif", "sportive", "sportivement"], "A", "Pridevnik se ujema s »le stage« (m. sp. ed.)."),
                (["qu’", "qui", "dont"], "B", "Osebek odvisnega stavka: l’adjudant-chef qui anime le stage."),
                (["avec", "en", "par"], "C", "Vršilec ob trpniku: sécurisée par une corde."),
                (["aux", "les", "des"], "A", "»demander à quelqu’un de faire«: aux sapeurs."),
            ], navodilo="1.1 Cochez la bonne réponse.", poglavja=["cleni_fr", "zaimki_fr"]),
            MOT("À l’école des pompiers", [
                ("utilisation", "utiliser", "Za »comment« sledi nedoločnik."),
                ("blesser", "blessure", "»soigner une blessure«: samostalnik ž. sp."),
            ], navodilo="1.2 Complétez les espaces vides par le terme convenable tiré de la même famille de mots que le mot en italique.", poglavja=["besedisce_fr"]),
            MOT("Le jour où j’ai eu du courage", [
                ("s’amuser", "s’amusait (sprejemljivo: s’est amusés)", "Ozadje dogajanja (on = mi): imparfait."),
                ("nager", "nageait", "Opis dogajanja v teku."),
                ("ne pas être", "n’était pas", "Opis stanja: imparfait."),
                ("venir", "est venue", "Enkratno dejanje; venir s pomožnikom être, ujemanje z »la télé«."),
                ("s’inscrire", "me suis inscrit (sprejemljivo: m’étais inscrit)", "Povratni glagol s pomožnikom être."),
                ("aller", "allait", "»qu’on allait jouer«: bližnji prihodnjik v preteklosti."),
                ("embêter", "embêtaient", "Dejanje v teku, ko ga je zagledal."),
                ("dire", "ai dit", "Enkratno zaključeno dejanje: passé composé."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses au passé.", poglavja=["passe_compose_fr", "imparfait_fr"]),
            TL("Stromae veut se faire oublier pendant trois ou quatre ans", [
                ("qui", "Osebek odvisnega stavka: le chanteur belge, qui a connu …"),
                ("de", "»avant de + nedoločnik«."),
                ("du", "»le succès du deuxième album« (de + le)."),
                ("au", "»accordée au magazine« (à + le)."),
                ("cette (sprejemljivo: telle)", "»réagir de cette façon«."),
                ("À (sprejemljivo: Avant / Vers)", "»À la fin de l’année dernière«."),
                ("que", "»se dire que …«"),
                ("pour", "Namen: pour surmonter cela."),
                ("en (sprejemljivo: de)", "Letnica: en 2010."),
                ("sa", "»selon sa propre expression« (l’expression je ž. sp.)."),
            ], navodilo="Lisez attentivement le texte et complétez-le (un mot par espace).", poglavja=["cleni_fr", "zaimki_fr"]),
        ],
    },
    2: {
        "A": [JEAN],
        "B": [
            REP("Les frères Montgolfier", [
                ("Quel est le lien de famille entre les deux hommes qui sont à l’origine du vol en ballon?", "Ils sont frères.", "»les frères Étienne et Joseph de Montgolfier«."),
                ("Lors du premier essai, de quoi était rempli le ballon?", "D’air chaud.", "»Ce ballon, gonflé à l’air chaud …«"),
                ("Combien d’animaux étaient à bord du ballon lors du deuxième essai?", ["Trois.", "Quatre.", "Cinq."], "A", "Ovca, raca in petelin."),
                ("En présence de quel roi cette tentative a-t-elle eu lieu?", ["Louis XV.", "Louis XVI.", "Louis XVIII."], "B", "»devant le roi Louis XVI«."),
                ("Combien de minutes dure ce vol?", ["8 minutes.", "10 minutes.", "12 minutes."], "A", "»huit minutes plus tard, il se pose«; deset minut je trajal prvi polet."),
                ("Lequel des animaux a été blessé lors de l’atterrissage?", ["Le mouton.", "Le canard.", "Le coq."], "C", "»le coq a eu le bec cassé«."),
                ("Au cours de quel mois le troisième vol en ballon a-t-il eu lieu?", ["En juin.", "En septembre.", "En novembre."], "C", "»le 21 novembre 1783«."),
                ("À quelle altitude le ballon s’est-il élevé lors de ce vol?", ["À environ 500 mètres.", "À environ 750 mètres.", "À environ 950 mètres."], "C", "»à près de 950 mètres d’altitude«; 500 m je dosegel drugi balon."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions suivantes ou cochez la bonne réponse."),
        ],
    },
    3: [
        PIS("Lettre personnelle", "Dans la rubrique «Courrier des lecteurs», vous venez de lire le message d’Élodie, 16 ans: «J’essaye de me coucher tôt car le matin "
            "je suis fatiguée, mais tous les soirs, avant un contrôle, je suis stressée et j’ai du mal à m’endormir. Aidez-moi!» Dans une lettre personnelle, "
            "écrivez à Élodie et donnez-lui quatre conseils pour résoudre son problème.", [], "120–150", [
            "## Zgradba pisma",
            ("Kraj, datum, nagovor (»Chère Élodie,«).", "Tikanje."),
            ("Razumevanje težave.", "»J’ai lu ton message et je te comprends …«"),
            ("Štirje nasveti.", "Velelnik ali »Tu devrais …«, »Essaie de …«: sprotno učenje, sprostitev, brez zaslonov, gibanje."),
            ("Spodbuda in pozdrav.", "120–150 besed."),
        ], 15),
        COMP("Dans une composition, vous traiterez un des deux sujets proposés.", [
            "Quel est le pays que vous aimeriez visiter à tout prix? Justifiez votre choix.",
            "Il est difficile d’être écolo au quotidien. Commentez cette affirmation.",
        ], "220–250", [
            "## Načrt za drugo temo (ekologija v vsakdanu)",
            ("Uvod: vsi bi radi varovali okolje, a navade so trdovratne.", "Postavi vprašanje."),
            ("Zakaj je težko: cena, čas, udobje, pomanjkanje možnosti.", "Primeri."),
            ("Kaj je mogoče: ločevanje, kolo, manj plastike, lokalna hrana.", "»Pourtant, …«"),
            ("Sklep: lastno stališče.", "220–250 besed."),
            "Pri prvi temi opiši državo, kaj bi tam videl in zakaj si to želiš (pogojnik: »J’aimerais …«).",
        ], 20),
    ],
}

VR = {
    1: {
        "A": [
            REP("Juste avant le bonheur", [
                ("Le titre qui résumerait le mieux cet extrait est", ["«Querelle de clients devant une caisse de supermarché».", "«La journée typique d’une caissière de supermarché».", "«Un homme séparé fait ses courses»."], "C",
                 "Paula Moissaca je žena zapustila, zdaj prvič sam nakupuje."),
                ("Avant de déménager, la femme de Paul Moissac", ["a accompli son devoir en nettoyant tout l’appartement.", "a laissé à son époux une liste de courses à faire.", "a veillé à ce que le réfrigérateur soit plein."], "C",
                 "»elle avait rempli le frigo«."),
                ("La femme de Paul Moissac avait l’habitude", ["d’acheter les fruits et légumes dans un supermarché.", "de conseiller à son époux d’acheter les produits les plus chers.", "de donner à son époux des conseils pour une bonne hygiène de vie."], "C",
                 "»Cinq fruits et légumes par jour«, »La cigarette te tuera«."),
                ("Arrivé à la caisse, Paul Moissac s’aperçoit qu’il devra attendre pour payer car", ["la caissière a commencé à pleurer.", "la cliente devant lui a acheté beaucoup de produits.", "le tapis roulant s’est bloqué."], "B",
                 "»une femme énorme vient d’y déverser un caddie entier de cochonneries«."),
                ("Paul Moissac a acheté", ["des pommes, une pizza et un pack de bière.", "des raisins, une pizza et des cochonneries.", "des pommes, des raisins et un pack de bière."], "A",
                 "Pivo, pica in jabolka (»ses trois articles«); grozdje je le napačna nalepka."),
                ("Les clients qui font la queue manifestent leur mécontentement car Paul Moissac", ["essaie de séduire la caissière.", "n’a pas pesé les fruits.", "a changé d’avis et retourne choisir un autre fruit."], "B",
                 "»Vous n’avez pas pesé les pommes« in Paul gre nazaj tehtat."),
                ("Paul Moissac paie les fruits qu’il a choisis", ["au prix régulier.", "plus cher que le prix fixé pour ce produit.", "moins cher que le prix fixé pour ce produit."], "B",
                 "Stehtal jih je kot grozdje: »Vous paierez plus cher.«"),
                ("Dans son travail, Julie", ["est tout le temps contrôlée.", "donne l’impression de ne pas être heureuse.", "aime parler avec les clients."], "B",
                 "Med delom si obriše solzo, govori »d’un ton neutre et blasé«."),
                ("Trouvez dans le texte l’équivalent de «Il y a très longtemps».", "Ça fait une éternité", "59. vrstica."),
                ("Trouvez dans le texte l’équivalent de «Ces deux choses ne s’excluent pas.».", "L’un n’empêche pas l’autre.", "66. vrstica."),
            ], navodilo="Lisez le texte et cochez la bonne réponse ou cherchez dans le texte l’équivalent des expressions."),
            REP("Truffaut, toujours vivant", [
                ("Qui était François Truffaut?", "Un réalisateur / cinéaste (français).", "»un des plus grands réalisateurs français«."),
                ("Quel est le premier objet qu’on remarque dans cette exposition?", "Un (vieux) cartable d’écolier.", "»un vieux cartable d’écolier se laisse dénicher«."),
                ("Dans quel film cet objet a-t-il servi?", "Dans «Les Quatre Cents Coups».", "»celui du mauvais élève désobéissant des Quatre Cents Coups«."),
                ("Comment François Truffaut se sentait-il à l’école?", "Il s’ennuyait. / Il se sentait mal.", "»la grande évasion, celle de l’ennui scolaire«."),
                ("Quelles ont été les deux personnes décisives dans la carrière de François Truffaut?", "Hervé Bazin et Jacques Rivette.", "Kritik Bazin mu omogoči pisanje, z Rivettom ga veže »un autre lien crucial«."),
                ("Quels ont été les deux sujets préférés de François Truffaut?", "L’enfance et l’amour.", "»ses deux thèmes de prédilection: l’enfance et l’amour«."),
                ("Que peut voir le visiteur dans l’exposition pour comprendre comment travaillait François Truffaut?", "Son bureau (reconstitué des Films du Carrosse).", "»son bureau reconstitué des Films du Carrosse«."),
                ("À qui le commissaire de l’exposition donne-t-il la parole en fin de parcours?", "À des acteurs français.", "»de courtes saynètes filmées exposent des acteurs français«."),
                ("Trouvez dans le texte l’équivalent de «tout de suite».", "au premier coup d’œil", "4. vrstica."),
                ("Trouvez dans le texte l’équivalent de «le désir que vous ressentez instantanément».", "l’envie qui vous prend", "40.–41. vrstica."),
            ], navodilo="Lisez attentivement le texte, puis répondez aux questions."),
        ],
        "B": [
            MOT("Un musée tout nouveau pour Picasso", [
                ("rouvrir", "a rouvert (sprejemljivo: rouvrait)", "Enkratni dogodek 25. oktobra: passé composé."),
                ("venir", "est venu", "Enkratno dejanje; venir s pomožnikom être."),
                ("séduire", "séduisait", "Opis značaja, vzporedno s »choquait«: imparfait."),
                ("connaître", "connaissait", "Opis znanja (stanje): imparfait."),
                ("se mettre", "s’est mis", "»Un jour«: enkratni začetek dejanja."),
                ("ne jamais peindre", "n’avait jamais peints (sprejemljivo: n’a jamais peints)", "Predpreteklik (»auparavant«); ujemanje s predhodnim »que« (des corps et des objets)."),
                ("réunir", "a réuni", "Dejanje od nastanka do danes, zaključeno: passé composé."),
                ("être réalisé", "a été réalisée", "Trpnik v passé composé; ujemanje z »la restauration«."),
            ], navodilo="Inscrivez les formes convenables des verbes entre parenthèses au passé.", poglavja=["passe_compose_fr", "imparfait_fr"]),
            TR("Le vélo", [
                ("Enfin, papa a dit (1): que j’aurais un vélo …", "« Tu auras un vélo … »", "Pogojnik v odvisnem govoru postane prihodnjik; »je« → »tu«."),
                ("… (2) si j’étais parmi les dix premiers à la composition d’arithmétique.", "« … si tu es parmi les dix premiers à la composition d’arithmétique. »", "Imparfait po »si« postane sedanjik."),
                ("Elle a regardé papa en lui demandant (3) s’il m’achèterait le vélo.", "« Est-ce que tu lui achèteras le vélo? » (sprejemljivo: Tu lui achèteras le vélo? / Lui achèteras-tu le vélo?)", "Odvisno vprašanje s »si« postane vprašanje; »m’« → »lui«."),
                ("Maman a dit (4) qu’ils avaient une surprise pour moi.", "« Nous avons une surprise pour toi. »", "Imparfait → sedanjik; »ils« → »nous«, »moi« → »toi«."),
                ("Papa m’a tout de suite demandé (5) d’être prudent.", "« Sois prudent! »", "»demander de + nedoločnik« postane velelnik."),
                ("Elle s’est demandé (6) ce qu’elle allait préparer pour le dîner.", "« Qu’est-ce que je vais préparer pour le dîner? » (sprejemljivo: Que vais-je préparer …?)", "»ce que« → »qu’est-ce que«; allait → vais."),
                ("Il a ajouté (7) qu’il avait gagné une médaille de bronze au championnat interrégional amateur.", "« J’ai gagné une médaille de bronze au championnat interrégional amateur. »", "Predpreteklik → passé composé."),
                ("Papa lui a répondu (8) de se taire.", "« Tais-toi! »", "Velelnik povratnega glagola se taire."),
            ], navodilo="Lisez attentivement ce texte, puis transformez le discours indirect en discours direct.", poglavja=["prihodnjik_pogojnik_fr", "zaimki_fr"]),
            TL("Des adultes apprennent à lire et à écrire", [
                ("monde", "»dans le monde, 781 millions d’adultes«."),
                ("eux", "Poudarjeni zaimek po predlogu: parmi eux."),
                ("connaître (sprejemljivo: déterminer / tester / vérifier)", "Namen ocenjevanja: ugotoviti raven učencev."),
                ("âge (sprejemljivo: air / apparence)", "»ils n’ont plus l’âge d’être écoliers: ils ont plus de 50 ans«."),
                ("depuis", "»vit en France depuis 1993«."),
                ("en", "»les filles n’en avaient pas besoin« (avoir besoin de → en)."),
                ("demander (sprejemljivo: avoir / chercher / trouver)", "»demander de l’aide«."),
                ("difficile (sprejemljivo: compliqué / dur)", "»le plus difficile, ce sont les devoirs«."),
                ("l’", "»pouvoir l’aider«: neposredni predmet (njena hči)."),
                ("lettres (sprejemljivo: signes)", "»les lettres de l’alphabet«."),
            ], navodilo="Complétez le texte (un mot par espace).", poglavja=["besedisce_fr", "zaimki_fr"]),
        ],
    },
    2: {
        "A": [JEAN],
        "B": [
            REP("Les frères Montgolfier", [
                ("Quel est le lien de famille entre les deux hommes qui sont à l’origine du vol en ballon?", "Ils sont frères.", "»les frères Étienne et Joseph de Montgolfier«."),
                ("Lors du premier essai, de quoi était rempli le ballon?", "D’air chaud.", "»gonflé à l’air chaud«."),
                ("Combien d’animaux étaient à bord du ballon lors du deuxième essai?", "Trois.", "»un mouton, un canard et un coq«."),
                ("En présence de quel roi cette tentative a-t-elle eu lieu?", "En présence de Louis XVI.", "»devant le roi Louis XVI, la reine Marie-Antoinette«."),
                ("Combien de minutes dure ce vol?", "Huit minutes.", "»huit minutes plus tard, il se pose«."),
                ("Lequel des animaux a été blessé lors de l’atterrissage?", "Le coq.", "»le coq a eu le bec cassé«."),
                ("Au cours de quel mois le troisième vol en ballon a-t-il eu lieu?", "En novembre.", "»le 21 novembre 1783«."),
                ("À quelle altitude le ballon s’est-il environ élevé lors de ce vol?", "À environ 950 mètres.", "»à près de 950 mètres d’altitude«."),
            ], navodilo="Écoutez attentivement l’enregistrement et répondez aux questions suivantes."),
        ],
    },
    3: [
        PIS("Lettre personnelle", "Dans la rubrique «Courrier des lecteurs», vous venez de lire le message de Marie, 19 ans: «Je fume depuis mes 15 ans. J’ai essayé "
            "d’arrêter mais mes tentatives ne font qu’augmenter mon envie et ma consommation. Je pense que mon problème est d’ordre psychologique. Comment m’en passer?» "
            "V obliki osebnega pisma dajte Marie nasvet, kaj naj stori. Opišite izkušnjo svojega sorodnika/znanca/prijatelja s podobno težavo, napišite nekaj o "
            "škodljivosti kajenja in ji posredujte tudi svoje mnenje.", [], "150–180", [
            "## Zgradba pisma",
            ("Kraj, datum, nagovor (»Chère Marie,«).", "Tikanje."),
            ("Nasvet, kaj naj stori.", "»À ta place, je …«, »Tu pourrais …«"),
            ("Izkušnja znanca s podobno težavo.", "Passé composé in imparfait."),
            ("Škodljivost kajenja.", "Zdravje, denar, okolica."),
            ("Tvoje mnenje, spodbuda in pozdrav.", "150–180 besed."),
        ], 15),
        COMP("Dans une composition, vous traiterez le sujet proposé.", [
            "No et Lou vivent dans des mondes différents. Décrivez-les en vous appuyant sur des exemples tirés du roman et donnez aussi votre point de vue "
            "sur cette réalité au sein de notre société.",
        ], "250–300", [
            "## Načrt",
            ("Uvod: dve dekleti iz dveh svetov.", "Teza."),
            ("Lou: nadarjena dijakinja, družina, ki ima dom, a je zaznamovana z žalovanjem matere.", "Konkretni prizori."),
            ("No: brezdomka na ulici, brez družine, alkohol, nevarnost.", "Primeri iz romana."),
            ("Tvoje mnenje o revščini in brezdomstvu v naši družbi.", "250–300 besed."),
        ], 20, delo="Delphine de Vigan: «No et moi»"),
    ],
}
