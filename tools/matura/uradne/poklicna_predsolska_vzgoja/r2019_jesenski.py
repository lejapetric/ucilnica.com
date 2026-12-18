# Vzgoja predšolskega otroka, poklicna matura, jesenski rok 2019 (P192-S310-1-1 in 1-2, 30. avgust 2019). Naloge RIC, rešitve po
# navodilih za ocenjevanje P192-S310-1-3; razlage so naše. Do leta 2019 je izpit imel dve izpitni poli. Izbire A, B, C, Č so tu A–D.
LETO, ROK = 2019, "jesenski"
DATUM = "petek, 30. avgust 2019"
MINUT = (30, 60)
TOCKE = (30, 40)
RIC = {
    "pola1": "https://www.ric.si/mma/p192-s310-1-1/2020040112452740/?m=1585737927",
    "pola2": "https://www.ric.si/mma/p192-s310-1-2/2020040112452838/?m=1585737928",
    "ocenjevanje": "https://www.ric.si/mma/p192-s310-1-3/2020040112452986/?m=1585737929",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

POLA1 = [
    M(RAZ, "Kdo je avtor teorije psihosocialnega razvoja?", ["Jean Piaget.", "Lawrence Kohlberg.", "Charles Darwin.", "Erik Erikson."], "D",
      "Erikson: osem psihosocialnih stopenj (npr. zaupanje proti nezaupanju). Piaget je kognitivni razvoj, Kohlberg moralni."),
    M(KUR, "Največ koliko otrok je po veljavnem zakonu lahko v kombiniranem oddelku?", ["19 otrok.", "17 otrok.", "12 otrok.", "10 otrok."], "A",
      "Kombinirani oddelek (otroci obeh starostnih obdobij) ima po normativu največ 19 otrok."),
    M(PED, "Kako imenujemo metodo socialnega učenja, za katero je značilno mirno reševanje sporov med sprtimi udeleženci?", ["Restitucija.", "Mediacija.", "Discipliniranje.", "Kaznovanje."], "B",
      "Pri mediaciji tretja oseba pomaga sprtima stranema, da sami najdeta rešitev."),
    M(PED, "Za katero pripravo je značilno, kako bo vzgojiteljica posredovala vsebino?", ["Psihološko.", "Organizacijsko-tehnično.", "Metodično.", "Vsebinsko."], "C",
      "Metodična priprava določa metode, oblike in potek posredovanja vsebine."),
    M(KUR, "Kdo je ustanovitelj zasebnega vrtca?", ["Država.", "Fizična ali pravna oseba.", "Občina.", "Mesto."], "B",
      "Javni vrtec ustanovi občina, zasebnega pa domača ali tuja fizična ali pravna oseba."),
    M(RAZ, "Katero od navedenih načel razvoja pozornosti je napačno?", ["Od pasivne k aktivni pozornosti.", "Od vizualne k slušni pozornosti.", "Od nesistematične k sistematični pozornosti.", "Od široke osredotočenosti k selektivnemu izbiranju informacij."], "B",
      "Takega načela ni; ostale tri trditve opisujejo, kako pozornost postaja hotena, načrtna in izbirna."),
    M(ZDR, "Kako zmanjšamo možnost širjenja kapljičnih okužb (infekcij) v vrtcu?", ["S pogostejšim prezračevanjem in umivanjem rok.", "Manj prezračujemo, da zmanjšamo vdor zunanjega zraka.", "Pogostost umivanja rok in prezračevanje ne vplivata na širjenje kapljičnih okužb.", "V vrtcu se kapljične okužbe ne pojavljajo."], "A",
      "Zračenje redči kužne kapljice v zraku, umivanje rok prekine prenos prek rok in predmetov."),
    M(PED, "Katero didaktično načelo zahteva, da vsebine obravnavamo v določenem logičnem zaporedju?", ["Načelo sistematičnosti.", "Načelo nazornosti.", "Načelo postopnosti.", "Načelo ekonomičnosti."], "A",
      "Sistematičnost = logično zaporedje in povezanost vsebin; postopnost pa pomeni od lažjega k težjemu."),
    M(RAZ, "Kaj je socialna zmožnost ali kompetenca?", ["Skupek vedenj, veščin, ki otroku pomagajo vključiti se v materialno okolje.", "Skupek vedenj, veščin, ki otroku pomagajo vključiti se v socialno okolje.", "Skupek vedenj, veščin, ki otroku pomagajo vključiti se v svetovalno okolje.", "Skupek vedenj, veščin, ki otroku omejujejo vključitev v socialno okolje."], "B", "Socialna kompetenca je skupek veščin, s katerimi se otrok vključi v socialno okolje: sodeluje, se dogovarja in rešuje spore."),
    K(RAZ, 7, "DA ali NE? (1) Stres ob vstopu otroka v vrtec lahko zmanjša njegovo telesno odpornost. (2) Stranskost je lastnost, ki jo podedujemo. "
      "(3) Razgovor vedno sestavljata vprašanje in odgovor. (4) Vzgoja vedno poteka le namerno ali intencionalno. "
      "(5) Kurikulum za vrtce je strokovna podlaga za delo v vseh javnih vrtcih v Sloveniji. (6) Otrokove pravice so zapisane v Splošni deklaraciji človekovih pravic. "
      "(7) Stopnja pravega govora se začne s prvo besedo okrog 5. meseca starosti.",
      "(1) DA, (2) DA, (3) DA, (4) NE, (5) DA, (6) NE, (7) NE",
      "(4) vzgoja poteka tudi nenamerno (funkcionalno, npr. prek zgleda). (6) Otrokove pravice so zapisane v Konvenciji o otrokovih pravicah (1989). "
      "(7) prva beseda se pojavi okrog 1. leta; pri 5 mesecih otrok šele čeblja."),
    K(KUR, 2, "Načelo vertikalne povezanosti oz. kontinuitete poudarja povezanost med prvim in drugim starostnim obdobjem, med ___ in ___ ter med ___ in ___.",
      "med družino in vrtcem ter med vrtcem in šolo",
      "Vertikalna povezanost skrbi za neprekinjen prehod otroka skozi zaporedne ustanove in obdobja."),
    K(RAZ, 2, "Vigotski meni, da se glasen pogovor s samim seboj, kar imenuje ___, z razvojem mišljenja ponotranji.",
      "zunanji monolog (samogovor, egocentrični govor)",
      "Po Vigotskem glasni samogovor otroku usmerja dejavnost; pozneje se ponotranji v notranji govor."),
    K(ZDR, 2, "Ob pojavu okužb predmete v igralnici pogosteje dezinficiramo ali ___. Sterilizacijo pa uporabimo le pri čiščenju ___.",
      "razkužimo; dud (ali zobnih krtačk, stekleničk za hranjenje, pribora)",
      "Dezinfekcija = razkuževanje (uniči večino mikrobov); sterilizacija uniči vse, zato je smiselna za predmete, ki gredo v usta."),
    K(PED, 1, "Ko opisujemo odnos staršev in otroka, vzgojitelja in otroka, učitelja in učenca, govorimo o ___.",
      "vzgojnih slogih (stilih)",
      "Avtoritarni, permisivni, avtoritativni (demokratični) slog ..."),
    K(RAZ, 2, "Po Freudu se ojdipov kompleks pojavi pri starosti ___ let. Stopnjo, na kateri je takrat otrok, pa imenujemo ___.",
      "3–6 let; falična stopnja",
      "Freudove stopnje: oralna, analna, falična, latentna, genitalna."),
    K(ZDR, 2, "Naštejte štiri otroške nalezljive bolezni, ki se lahko pojavijo v vrtcu.",
      "Štiri od: slinavka (mumps), škrlatinka, norice (vodene koze), 5. in 6. otroška bolezen, bolezen rok, nog in ust ...",
      "Za 2 točki štiri pravilne bolezni."),
    K(RAZ, 1, "Pojasnite pojem 'kritično obdobje'.",
      "Obdobje, ki je najprimernejše za učenje določene spretnosti; takrat se otrok te stvari nauči najlaže in najučinkoviteje.",
      "Primer: zgodnje otroštvo za usvajanje jezika."),
    K(RAZ, 1, "S primerom pojasnite regresivne razvojne spremembe.",
      "Npr. otrok ponovno začne močiti posteljo, potem ko je bil že suh (ali: v pozni odraslosti upada sposobnost hitrega sklepanja).",
      "Regresija = vrnitev na zgodnejšo razvojno raven ali upad že dosežene sposobnosti, pogosto ob stresu (rojstvo sorojenca, vstop v vrtec)."),
    K(RAZ, 1, "Pojasnite enega od vzrokov za pojav trme.",
      "Otrok doživlja preveliko frustracijo, za katero še nima strategij, da bi jo premostil (ali: govor še ni dovolj razvit, da bi izrazil svoja čustva).",
      "Trma je značilna za obdobje okrog 2–3 let, ko otrok uveljavlja samostojnost."),
]

POLA2 = [
    S("Miha in Gašper ter piškoti", [RAZ], "Miha in Gašper sta ravno dopolnila pet let. Vzgojiteljica položi pred Miho dva cela piškota, pred Gašperja pa dve polovici piškota. "
      "Otroka vpraša, ali imata enako veliko piškotov. Miha pravi, da imata enako, Gašper pa trdi, da ima on manj kot Miha.", [
        P(3, "Katero značilnost mišljenja je vzgojiteljica želela preveriti z opisano vajo? Svoj odgovor pojasnite.",
          "Miselno ohranjanje (konzervacijo) količin: razumevanje, da količina ostane enaka, če ničesar ne dodamo ali odvzamemo. Dve polovici piškota sta še vedno en piškot. "
          "(Sprejme se tudi miselna nepovratnost/ireverzibilnost: otrok ne zmore miselne akcije nazaj na začetek.)",
          "Za 3 točke: poimenovanje, namen vaje in kriterij; za vsak manjkajoči del −1 točka. Opomba: v opisani situaciji Gašper (dve polovici = manj) ohranjanja še ne razume; "
          "navodila RIC pa v razlagi trdijo obratno, zato pri 1.2 sledimo ključu."),
        P(3, "Poimenujte in pojasnite, na kateri stopnji razvoja mišljenja (po Piagetu) je najverjetneje Miha in na kateri Gašper.",
          "Po navodilih RIC: Miha je najverjetneje v predoperativnem obdobju, Gašper v obdobju konkretnologičnih operacij, ker Gašper že razume ohranjanje količin, Miha pa še ne.",
          "Obe stopnji z razlago 3 točke; obe brez razlage ali ena z razlago 2; ena ali samo razlaga 1. Opozorilo: po besedilu naloge je logično obratno "
          "(Miha pravilno reče, da je enako), petletnik pa je praviloma še v predoperativnem obdobju; tu podajamo rešitev, kot jo navaja RIC."),
    ]),
    S("Brcanje žoge", [RAZ, ZDR], "Skupina tri- in štiriletnikov ima gibalno uro. Veliko otrokom uspe močno brcniti žogo, Klara, Mojca in Anže pa ob vsakem poskusu padejo na zadnjico.", [
        P(2, "Navedite in pojasnite glavni razlog za težave otrok v opisanem primeru.",
          "Ravnotežje: stoja na eni nogi (in skakanje) je otroku dosegljiva šele okrog četrtega leta.",
          "Navedba ravnotežja in pojasnilo 2 točki, samo eno 1 točka."),
        P(3, "Opišite tri značilnosti razvoja hoje in teka.",
          "Tri od: samostojna hoja se pojavi med 9. in 13. mesecem; razvoj gre od plazenja in lazenja prek stoje in hoje ob opori do samostojne hoje; "
          "do konca 2. leta večina malčkov usklajeno teče; pravi tek se oblikuje okrog 4. leta.",
          "Opis razvoja od plazenja do samostojne hoje šteje kot ena značilnost."),
        P(1, "Opišite vlogo propriocepcije v gibalnem razvoju.",
          "Propriocepcija je zavedanje lastnega gibanja in položaja telesa (informacije iz mišic, sklepov in ravnotežnega organa); omogoča boljšo koordinacijo telesa in povezanost vida z gibanjem.",
          ""),
    ]),
    S("Pisni jezik", [KUR], "", [
        P(4, "Navedite in opišite štiri primere, s katerimi lahko pri otrocih v drugem starostnem obdobju spodbujamo spoznavanje pisnega jezika.",
          "Štiri od: branje zgodb in pravljic, gledanje slikanic z besedilom; ležalniki in obešalniki označeni z imeni otrok; vzgojiteljica zapiše ime otroka na izdelek; "
          "na plakate zapiše imena predmetov in izjave otrok (npr. tema Vozila); bere napise na embalaži in na sprehodih (npr. STOP); otrok ustvarja lastno knjigo ali strip, "
          "uporablja simbole za izražanje misli.",
          "Bistvo: otrok spozna, da izgovorjeno besedo lahko zapišemo in jo nato znova preberemo."),
    ]),
    S("Življenje naših prednikov", [PED], "Vzgojiteljica se odloči, da bodo otroci drugega starostnega obdobja več tednov dejavno spoznavali življenje naših prednikov. Sama da pobudo in predlaga temo, cilje in časovni okvir.", [
        P(1, "Kateri način/metodo vzgojno-izobraževalnega dela je izbrala vzgojiteljica?", "Projektno delo.",
          "Več tednov, okvirna tema, cilji in časovni okvir so značilnosti projekta."),
        P(3, "Naštejte in opišite učne oblike/oblike pedagoškega dela, ki jih bodo vzgojiteljica in otroci uporabili pri svojem delu.",
          "Skupinska oblika (otroci v manjših skupinah, delo vnaprej pripravljeno in usklajeno); delo v dvojicah (medsebojna pomoč, npr. starejši in mlajši otrok); "
          "individualna oblika (delo z enim otrokom, prilagojeno njegovim zmožnostim); frontalna oblika (skupna navodila in dogovori, vsi delajo isto).",
          "Štiri oblike z opisom štirih ali treh 3 točke; tri oblike z dvema opisoma 2; samo štiri imena ali ena oblika z opisom 1."),
    ]),
    S("Jure tepe druge", [PED], "Petletni Jure pogosto tepe druge otroke in jih pri tem poškoduje. Kljub opozorilom ne preneha.", [
        P(1, "Katero metodo socialnega učenja mora uporabiti vzgojiteljica, da bo Juretova dejanja ustavila?", "Kaznovanje.",
          "Opozarjanje ni zaleglo, dejanje škoduje drugim, zato je na vrsti kaznovanje."),
        P(2, "Navedite štiri smernice, ki jih moramo upoštevati pri tej metodi.",
          "Štiri od: kaznujemo le očitno neprimerno ali škodljivo dejanje; upoštevamo starost in posebnosti otroka; kazen je povezana z dejanjem in spodbuja pozitivno ravnanje; "
          "kaznujemo takoj ali kmalu po dejanju; otroka ne prikrajšamo za hrano in pijačo; kazen ni telesna; kazen je uresničljiva.", ""),
        P(1, "Katero obliko formalnega sodelovanja s starši uporabi vzgojiteljica, da se z njimi pogovori o Juretovem vedenju?", "Pogovorno (govorilno) uro.",
          "Individualni pogovor, ne roditeljski sestanek, ker gre za enega otroka."),
    ]),
    S("Obisk pri čebelarju", [KUR, ZDR], "Vzgojiteljica s skupino otrok, starih 5 do 6 let, načrtuje obisk pri bližnjem čebelarju.", [
        P(3, "Navedite pet področij dejavnosti iz Kurikula za vrtce in jim določite primerno dejavnost za obisk pri čebelarju.",
          "Pet od: gibanje (hoja po različnih površinah, premagovanje ovir); jezik (poimenovanje rastlin, pripomočkov); umetnost (riše čebelnjak, panjske končnice, posnema zvoke); "
          "narava (opazuje čebele, rastline, živo in neživo); družba (upošteva pravila vedenja, spoznava čebelarjevo delo); matematika (oblike satja, orientacija, razvrščanje).",
          "Pet z dejavnostjo 3 točke; štiri ali tri 2; dve ali pet brez dejavnosti 1."),
        P(2, "Ob načrtovanju dejavnosti oblikujte ustrezno navodilo, kako naj otroci ravnajo v bližini čebel. Navodilo utemeljite.",
          "Ostanite mirni, brez hitrih gibov, mahanja, tekanja in kričanja. Utemeljitev: hitre, nenadne gibe in hrup čebele prepoznajo kot grožnjo.", ""),
        P(2, "Kako naj se vzgojiteljica odzove na čebelji pik? Kako prepozna alergijo na čebelji strup?",
          "Odstrani želo, mesto pika hladi in opazuje reakcijo. Alergija: zatekanje ne le na mestu pika, ampak tudi v predelu grla, težave z dihanjem (anafilaktična reakcija).",
          "Ob znakih anafilaksije takoj pokličemo 112."),
    ]),
    S("Prosta igra in hrup", [IGR, ZDR], "Otroci se med prosto igro zelo zabavajo. Njihova razigranost se sliši v sosednjo igralnico.", [
        P(2, "Kakšen pomen ima prosta igra za otrokov razvoj? Navedite dve možnosti.",
          "Dve od: sprostitev in umiritev; uporaba pridobljenega znanja in spretnosti v novih položajih; samostojnost pri izbiri igre in pravil; večja samostojnost in boljša samopodoba; "
          "boljše medvrstniške interakcije (komunikacija, sodelovanje).", ""),
        P(2, "Opišite dve posledici čezmerne izpostavljenosti hrupu.",
          "Dve od: otežena komunikacija; več nemira in nervoze; šumenje ali piskanje v ušesih; poslabšanje sluha (naglušnost) ob dolgotrajni izpostavljenosti.", ""),
    ]),
    S("Jutranji pregled igralnice", [ZDR, KUR], "Vzgojiteljica zjutraj ob vstopu v igralnico drugega starostnega obdobja preveri stanje v igralnici.", [
        P(2, "Navedite štiri fizikalne dejavnike (parametre) v igralnici in jih opredelite.",
          "Temperatura okoli 20 °C; vlaga 40–60 %; svež zrak (prezračenost); čistoča (tla, oprema, mize).",
          "Štirje z opredelitvami 2 točki; trije ali dva z opredelitvami ali štirje brez opredelitve 1 točka."),
        P(3, "S štirimi primeri pojasnite, kako uredimo igralnico, da ustreza zahtevi po stimulativnosti prostora.",
          "Štiri od: različni tematski kotički (knjižni, simbolna igra, gradniki) in kotiček za umik; vsaj en prilagodljiv kotiček za obravnavano vsebino; "
          "stene odsevajo vsebino dela (plakati, fotografije, jedilnik, koledar); panoji in police za izdelke, ki jih otroci urejajo sami; igrače pregledno urejene v višini otrokovih oči.",
          "Štiri 3 točke, tri 2, dve 1."),
    ]),
]
