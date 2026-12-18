# Vzgoja predšolskega otroka, poklicna matura, zimski rok 2014 (P143-S310-1-1 in 1-2, 4. februar 2015). Naloge RIC, rešitve po
# navodilih za ocenjevanje P143-S310-1-3; razlage so naše. Do leta 2019 je izpit imel dve izpitni poli. Izbire A, B, C, Č so tu A–D.
LETO, ROK = 2014, "zimski"
DATUM = "sreda, 4. februar 2015"
MINUT = (30, 60)
TOCKE = (30, 40)
RIC = {
    "pola1": "https://www.ric.si/mma/p143-s310-1-1/2015100813271575/?m=1444303635",
    "pola2": "https://www.ric.si/mma/p143-s310-1-2/2015100813271616/?m=1444303636",
    "ocenjevanje": "https://www.ric.si/mma/p143-s310-1-3/2015100813271703/?m=1444303637",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

POLA1 = [
    M(PED, "Kaj je predmet proučevanja pedagogike?", ["Vzgoja v šoli.", "Vzgoja v družini.", "Zdravje in izobraževanje.", "Vzgoja in izobraževanje."], "D", "Pedagogika proučuje vzgojo in izobraževanje v vseh okoljih in obdobjih, ne le v šoli ali v družini."),
    M(ZDR, "Katere snovi ne sme uživati otrok s celiakijo?", ["Glutena.", "Glukoze.", "Kuhinjske soli.", "Kalcija."], "A", "Gluten je v pšenici, ječmenu, rži (in pogosto ovsu)."),
    M(RAZ, "Katera od naslednjih aktivnosti spodbuja razvoj velikih gibov ali grobe motorike?", ["Zapenjanje velikih gumbov.", "Skakanje čez kolebnico.", "Risanje.", "Zavezovanje vezalk."], "B", "Ostalo je fina motorika."),
    M(KUR, "Kako se imenuje skupina otrok, v katero so vključeni otroci od 2. do 5. leta starosti?", ["Homogena skupina.", "Heterogena skupina.", "Kombinirana skupina.", "Mešana skupina."], "C",
      "Skupina zajema otroke obeh starostnih obdobij (2 leti je prvo, 3–5 drugo)."),
    M(PED, "Patricija je uspešno končala OŠ. Katero obliko izobraževanja je končala?", ["Formalno izobraževanje.", "Informalno izobraževanje.", "Formativno izobraževanje.", "Neformalno izobraževanje."], "A", "Osnovna šola je formalno izobraževanje: poteka po javno veljavnem programu in se konča z javno listino (spričevalom)."),
    M(PED, "Pri kateri metodi socialnega učenja se uporablja pohvala kot vzgojno sredstvo?", ["Pri metodi navajanja.", "Pri metodi spodbujanja.", "Pri metodi preprečevanja.", "Pri metodi prepričevanja."], "B", "Pri metodi spodbujanja z vzgojnimi sredstvi, kot sta pohvala in nagrada, krepimo zaželeno vedenje."),
    M(KUR, "Koliko mora biti otrok najmanj star, da ga lahko vključimo v vrtec?", ["10 mesecev.", "11 mesecev.", "12 mesecev.", "13 mesecev."], "B", "Ko se izteče starševski dopust, pri 11 mesecih."),
    M(PED, "Kako imenujemo obliko dokumentiranja, ki vsebuje opazovanje otroka in zapisovanje opažanja?", ["Portfolio.", "Facebook.", "Spričevalo.", "Osebni album."], "A", "Portfolio je zbirka dokumentov o otroku (zapisi opažanj, izdelki, fotografije), ki prikazuje njegov razvoj in napredek."),
    M(RAZ, "Pri katerem tednu nosečnosti je otrok donošen?", ["Pri 42. tednu.", "Pri 37. tednu.", "Pri 32. tednu.", "Pri 51. tednu."], "B", "Donošen je od dopolnjenega 37. tedna naprej."),
    K(PED, 7, "DA ali NE? (1) Za uspešno delo v vrtcu je treba upoštevati značilnosti celotnega okolja, v katerem otrok živi. (2) Faza pravega govora se začne takrat, ko otrok sestavi dve besedi v prvi stavek. "
      "(3) Inkubacijska doba je čas od vstopa bakterij v telo do izbruha bolezni. (4) Razvojna psihologija proučuje razvoj človeka od rojstva do smrti. (5) Letni delovni načrt vrtca je obvezen. "
      "(6) Pri avtoritarnem tipu vzgoje je otrok objekt vzgoje. (7) Kurikulum za vrtce velja od leta 2003.",
      "(1) DA, (2) NE, (3) DA, (4) NE, (5) DA, (6) DA, (7) NE",
      "(2) pravi govor se začne s prvo besedo. (4) razvojna psihologija proučuje razvoj od spočetja do smrti. (7) Kurikulum je iz leta 1999."),
    K(ZDR, 2, "Temperatura v igralnici naj bo ___ °C, v previjalnici pa ___ °C.", "20–21,5 °C; 23 °C", ""),
    K(RAZ, 2, "Kohlberg se je ukvarjal z ___ razvojem. Trdil je, da razvoj moralnosti poteka v ___ glavnih nivojih.", "moralnim; 3", ""),
    K(RAZ, 2, "Separacijska anksioznost je strah pred ___ ter traja med ___ in ___ meseci starosti.",
      "ločitvijo od matere (staršev, skrbnikov); med 7–8 in 18–24 meseci", "Samo »ločitvijo« brez navedbe osebe je nepopolno."),
    K(PED, 1, "Andragogika je ___, ki se ukvarja z vzgojo in izobraževanjem ___.", "veda (znanost); odraslih", ""),
    K(PED, 2, "Otrokove pravice delimo v tri skupine: ___, ___ in ___.",
      "skrbstvo, varovanje in udeležba (po poenostavljeni konvenciji). Prizna se tudi delitev KOP na štiri skupine: preživetje, razvoj, zaščita, participacija.", "Tri 2 točki, dve 1."),
    K(ZDR, 2, "Na kakšen način in zakaj prezračujemo prostore?",
      "Z odpiranjem oken ali umetnim prezračevanjem tako, da ne piha po otrocih; da dobimo svež zrak (več kisika) in zmanjšamo število mikroorganizmov v zraku.", "Način 1 točka, namen 1."),
    K(RAZ, 1, "Naštejte štiri razvojne značilnosti vedenja otrok, ki jih mora poznati vzgojiteljica pri svojem delu v vrtcu.",
      "Štiri od: sugestibilnost, gnetljivost (elastičnost), egocentričnost (trma), čutnost, čustvenost, usmerjenost v igro, duševna ranljivost, biološki primanjkljaj, motiviranost in radovednost.", ""),
    K(RAZ, 1, "Kaj pomeni pojem območje bližnjega razvoja?",
      "Razlika med tem, kar otrok reši sam, in tem, kar reši ob pomoči odraslega ali spretnejšega vrstnika.", ""),
    K(RAZ, 1, "Kaj pomeni pojem nespecifična navezanost?",
      "Ni navezanosti na točno določeno osebo; dojenček ne protestira, če je ločen od matere ali skrbnika.", ""),
]

POLA2 = [
    S("Vrtec, dedek in babica", [PED], "Štiriletni deček med tednom obiskuje vrtec, ob koncu tedna pa z družino pogosto obišče dedka in babico.", [
        P(1, "Navedite, v kateri fazi socializacije je deček.", "Primarna socializacija.", ""),
        P(2, "Zapišite štiri značilnosti te faze socializacije.",
          "Štiri od: poteka od rojstva do vstopa v šolo; v družini in vrtcu (primarnih, intimnih skupinah); temelji na ljubezni staršev; uspešna je le v čustveno ugodnem ozračju; "
          "otrok usvoji osnovne higienske navade in hojo; razvija se na vseh področjih.", "Štiri 2 točki, tri ali dve 1."),
        P(1, "Zapišite tudi, kateri trije najpomembnejši dejavniki (agensi) vplivajo na socializacijo posameznika.", "Dednost (geni), okolje (družina, vrtec, vrstniki, mediji) in lastna aktivnost.", ""),
    ]),
    S("Zaposleni Sterletovi", [PED], "Sterletovi so štiričlanska družina. Starša sta zelo zaposlena tudi ob koncu tedna in prihajata domov pozno zvečer. Otroka sta v vrtcu, popoldne pri varuški.", [
        P(1, "Katero obliko družine glede na število članov (generacij) prepoznate v besedilu?", "Jedrna (nuklearna, dvostarševska) družina.", ""),
        P(2, "Poimenujte in opišite dejavnik, ki družini Sterle zmanjšuje vzgojno moč.",
          "Pomanjkanje skupnega časa (preobremenjenost staršev s službo, ločenost otrok od staršev): starši nimajo časa za pogovor, igro in vzgojo.", "Dejavnik z opisom 2 točki."),
        P(2, "Zapišite še štiri dejavnike, ki bi taki družini lahko zmanjšali vzgojno moč.",
          "Štiri od: neustrezna komunikacija; neustrezni statusi in vloge; represivni ali anarhični slog; nedosledna ali neenotna vzgoja; prenizka ali previsoka pričakovanja; privilegiji; različna vzgoja deklic in dečkov; kulturni in finančni položaj.",
          "Dejavnik iz 2.2 se ne šteje znova."),
        P(1, "Navedite dva dejavnika, ki vsaki družini dvigujeta vzgojno moč.",
          "Dva od: starševska ljubezen; ustrezna komunikacija; ustrezne vloge; demokratični slog; jasne meje in pravila; dosledna in enotna vzgoja.", ""),
    ]),
    S("Prvine samopodobe", [RAZ], "Samopodoba je organizacija lastnosti, potez in občutij, ki jih posameznik pripisuje sebi; temelji se postavijo že pred šolo.", [
        P(2, "Navedite štiri prvine samopodobe.",
          "Štiri od: občutek fizične varnosti, čustvene varnosti, identitete, pripadnosti, kompetentnosti, poslanstva.", ""),
        P(3, "Presodite, kako bi lahko kot vzgojitelji pozitivno vplivali na oblikovanje vsake od naštetih prvin.",
          "Tri od: prisluhnemo otrokovim strahovom (fizična varnost); pozitiven jezik in pohvala (čustvena varnost); spodbujamo prijazno komunikacijo z drugimi (pripadnost); kritika naj leti na delo, ne na otroka (kompetentnost).", ""),
    ]),
    S("Tadej in kruh", [RAZ], "Mama je štiriletnima Metki in Tadeju namazala vsakemu kos kruha. Tadeju ga je prerezala na pol, on pa ponosno pokaže sestri, da ima zdaj več kruha.", [
        P(1, "Poimenujte stopnjo miselnega razvoja po Piagetu, na kateri je Tadej.", "Predoperativna stopnja.", ""),
        P(3, "Poimenujte opisano značilnost mišljenja in načrtujte še eno situacijo, s katero bi lahko preverjali to značilnost otrokovega mišljenja.",
          "Odsotnost ohranjanja (konzervacije) količin oz. ireverzibilnost. Situacija npr.: vodo prelijemo iz nizkega širokega v visok ozek kozarec; kovance v dveh enakih vrstah v eni vrsti razmaknemo.",
          "Ime in dobro načrtovana situacija 3 točke, pomanjkljiva 2, samo eno 1."),
        P(3, "Razmislite in ustrezno razložite, katere miselne sposobnosti se morajo razviti, da bi otrok lahko pravilno rešil tovrstne naloge.",
          "Tri od: reverzibilnost (stvari v mislih vrne v prvotno stanje); kompenzacija (spremembo ene razsežnosti nadomesti druga); identiteta (nič ni bilo dodano ali odvzeto); decentracija (upošteva več vidikov hkrati).",
          "Tri z razlago 3 točke, dve 2, ena ali tri brez razlage 1."),
    ]),
    S("Pisni jezik v prvem obdobju", [KUR], "", [
        P(4, "Navedite in opišite štiri primere, s katerimi lahko pri otrocih v prvem starostnem obdobju spodbujamo spoznavanje pisnega jezika.",
          "Štiri od: branje zgodb in gledanje slikanic z besedilom; ležalniki, vrečke in predali označeni z imeni otrok; vzgojiteljica napiše ime otroka na izdelek; imena predmetov in izjave otrok na plakatih; "
          "branje napisov na embalaži (jogurt, mleko); branje napisov na sprehodih (STOP, knjižnica, pekarna).", "Vsak primer 1 točka."),
    ]),
    S("Vsebinske priprave", [PED], "Vzgojitelji načrtujejo delo z vsebinskimi pripravami za določeno časovno obdobje.", [
        P(3, "Razložite, na podlagi katerih elementov se določijo vsebinske priprave.",
          "Tri od: tematski sklop, značilnosti oddelka, starost in zmožnosti otrok, interesi in želje otrok.", ""),
        P(3, "Opišite elemente vsebinske priprave.",
          "Tri od: področja dejavnosti po Kurikulu; globalni cilji in cilji; opis vsebine in potek dejavnosti; čas, prostor, material; motivacija; kurikularna načela; didaktika (oblike, metode, načela); evalvacija.", ""),
    ]),
    S("Požar v kuhinji", [ZDR], "V kuhinji vrtca se je zanetil manjši požar. Otroci v bližnji igralnici so ga opazili in od strahu začeli vreščati.", [
        P(1, "Kako bi morali vzgojiteljica in pomočnica vzgojiteljice ravnati v teh okoliščinah?", "Pomirita otroke in poskrbita, da varno zapustijo stavbo vrtca.", ""),
        P(1, "Kaj pomeni znak? (V izpitni poli je zelen znak s tekočim človekom in puščico.)", "Smer izhoda ob nevarnosti (smer evakuacije).", "Slike tu ne prikazujemo."),
        P(1, "Naštejte dve sredstvi, s katerima lahko pogasimo požar.", "Npr. voda, gasilna pena, CO2 (gasilni aparat), vlažna odeja ali krpa.", "Maščob in elektrike ne gasimo z vodo."),
        P(1, "Kateri plin, ki ga vdihavajo ljudje ob požaru, ogroža njihovo zdravje?", "Ogljikov monoksid (CO).", ""),
    ]),
    S("Juretov epileptični napad", [ZDR], "Jure ima epilepsijo, česar starši ob vpisu niso povedali. Med sprehodom ga prestraši pes in sproži napad: zakriči, strmi v prazno, se trese in trza z rokami in nogami.", [
        P(1, "Presodite ravnanje Juretovih staršev.", "Ni ustrezno; starši bi morali vrtec ob vpisu obvestiti o epilepsiji.", ""),
        P(2, "Opišite, kako naj ustrezno ravna vzgojiteljica ali pomočnica vzgojiteljice ob epileptičnem napadu.",
          "Štiri od: poskrbi za varnost drugih otrok; odstrani nevarne predmete; odpne ovratnik; otroka obrne na bok (iztekanje sline); med zobe ne vtika ničesar.", ""),
        P(1, "Koga obvestimo?", "Vodstvo ali svetovalno službo in starše (po potrebi zdravniško pomoč).", "Samo eno od tega ni dovolj."),
    ]),
]
