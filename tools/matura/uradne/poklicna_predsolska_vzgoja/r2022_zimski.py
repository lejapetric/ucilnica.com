# Vzgoja predšolskega otroka, poklicna matura, zimski rok 2022 (P223-S310-1-1). Naloge RIC, rešitve po navodilih za
# ocenjevanje P223-S310-1-3; razlage so naše.
LETO, ROK = 2022, "zimski"
DATUM = "sreda, 15. februar 2023"
MINUT = 100
TOCKE = (30, 40)
RIC = {
    "pola": "https://www.ric.si/mma/P223-S310-1-1.pdf/2023040412413594/?m=1680604895",
    "ocenjevanje": "https://www.ric.si/mma/P223-S310-1-3.pdf/2023040412413576/?m=1680604895",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

DEL1 = [
    M(PED, "Za kateri model moralne vzgoje so značilna tradicionalna pravila in norme?", ["Kulturno-transmisijski model.", "Kulturno-razvojni model.", "Procesno-razvojni model.", "Procesno-transmisijski model."], "A",
      "Transmisijski model prenaša uveljavljena pravila na otroke; procesno-razvojni poudarja otrokovo aktivno vlogo."),
    M(KUR, "V heterogenem oddelku, v katerem so otroci od prvega do tretjega leta, sta strokovni delavki dnevno skupaj najmanj", ["3 ure.", "4 ure.", "5 ur.", "6 ur."], "D", "V oddelku prvega starostnega obdobja morata biti strokovni delavki skupaj najmanj 6 ur na dan."),
    M(ZDR, "Ko opazimo pritrjenega klopa, ga je treba", ["čim prej namazati s kremo.", "čim prej odstraniti s pinceto.", "čim manj premikati, saj odpade sam.", "čim bolj zavrteti v smeri urinega kazalca."], "B", "Klopa čim prej odstranimo s pinceto, s počasnim enakomernim vlekom, brez mazanja; dlje kot je pritrjen, večja je možnost okužbe."),
    M(PED, "Kako imenujemo posplošene in vnaprej postavljene sodbe o drugih?", ["Spoznanja.", "Spretnosti.", "Stereotipi.", "Socializacija."], "C", "Stereotipi so posplošene, vnaprej oblikovane sodbe o ljudeh oz. skupinah."),
    M(KUR, "Ustanovitelj javnega vrtca je", ["država.", "mesto.", "občina.", "posameznik."], "C", "Ustanovitelj javnega vrtca je občina."),
    M(PED, "Kako lahko opredelimo vlogo vzgojitelja glede na odnos do otrok in vsebine dela?", ["Direktni ali nedirektni.", "Direktivni ali nedirektivni.", "Dislektik ali nedislektik.", "Divergentni ali nedivergentni."], "B", "Vzgojitelj je lahko direktiven (vodi in določa) ali nedirektiven (sledi otrokovim interesom in ponuja izbiro)."),
    M(RAZ, "Katera oblika vedenja ali doživljanja sodi med proindividualno vedenje?", ["Altruizem.", "Sodelovanje.", "Tekmovalnost.", "Empatija."], "C", "Ostale tri so prosocialne."),
    M(PED, "Kako imenujemo metodo vzgojno-izobraževalnega dela, ki vključuje utemeljevanje in dokazovanje različnih primerov?", ["Obrazložitev.", "Pojasnitev.", "Pripovedovanje.", "Opisovanje."], "A", "Obrazložitev je metoda, pri kateri vsebino utemeljujemo in dokazujemo s primeri."),
    M(RAZ, "Cefalokavdalna smer razvoja pomeni, da", ["razvoj poteka od hrbtenice na obe strani.", "razvoj poteka od bolj enostavnih oblik vedenja k bolj kompleksnim.",
                                                 "razvoj poteka od glave proti spodnjim okončinam.", "razvoj poteka od bolj kompleksnih k bolj enostavnim oblikam vedenja."], "C", "Cefalokavdalna smer pomeni razvoj od glave proti spodnjim okončinam."),
    K(KUR, 7, "DA ali NE? (1) Vzgojitelj otrok ne sme zastraševati in poniževati. (2) Kurikulum za vrtce je strokovna podlaga za delo v vseh vrtcih v Sloveniji. (3) V prvih dneh po rojstvu še ne razločimo posameznih enostavnih čustev pri otroku. "
      "(4) Konkretnologično mišljenje se pojavi pri približno 12 letih. (5) Način zapisovanja priprave na vzgojno-izobraževalno delo je predpisan. (6) Pred obrokom v vrtcu očistimo mize brez uporabe razkužila. (7) Otrokove pravice so pravice otrok od rojstva do vstopa v šolo.",
      "(1) DA, (2) NE, (3) DA, (4) NE, (5) NE, (6) DA, (7) NE",
      "(2) Le za javne vrtce. (4) Konkretnologično mišljenje se pojavi okoli 7. leta, formalnologično okoli 11.–12. (7) Do 18. leta."),
    K(PED, 1, "Proces, v katerem vsi udeleženci sprejemajo, pošiljajo in interpretirajo sporočila, imenujemo ______.", "komunikacija", ""),
    K(ZDR, 2, "Olje, ki smo ga uporabili v poskusu, zavržemo med ______ odpadke, ker je ______.", "nevarne (posebne); nevarno okolju (onesnažuje vodo)", ""),
    K(RAZ, 2, "Eden najbolj razvitih organov ob rojstvu so ______. Razvoj tega organa se umiri pri približno ______ letih.", "možgani; 12", ""),
    K(KUR, 2, "Javni vrtci glede na trajanje in organizacijo lahko ponudijo naslednje programe: ______, ______, ______ in ______.", "dnevni, poldnevni, krajši program, vzgojno-varstvena družina", ""),
    K(RAZ, 2, "Že dojenčki imajo raje ______ kot tišino. Razlikujejo tudi med ______ glasom in glasom tujcev.", "glasbo (zvok); materinim", ""),
    K(RAZ, 1, "Pojasnite pojem prenošen otrok.", "Otrok, ki se rodi po 42. tednu nosečnosti.", ""),
    K(RAZ, 1, "Pojasnite gnetljivost otroka.", "Lastnost živčnega sistema majhnega otroka: velika dostopnost za vtise iz okolja, v katerem se razvija.", ""),
    K(RAZ, 1, "Opišite primer pripisovanja preširokega pomena besedam.", "npr. otrok vse odrasle moške imenuje »oči«; vsem majhnim živalim z dlako reče »muca« …", ""),
    K(ZDR, 2, "Napišite štiri dolžnosti vzgojiteljice ob skrbi za osebno higieno otroka.", "štiri od: umivanje rok in obraza; preoblačenje; menjava mokrih nogavic; previjanje; brisanje zadnjice …", ""),
]

DEL2 = [
    S("Vpis dveletnega Petra", [PED, RAZ], "Starši bi radi dveletnega Petra vpisali v vrtec, a niso prepričani, ali bodo v vrtcu ustrezno poskrbeli za njegovo vzgojo.", [
        P(3, "Zapišite šest dejavnikov, ki jih mora vzgojitelj upoštevati pri postopnem uvajanju otroka v vrtec.",
          "šest od: aktivno sodeluje s starši; uvajanje traja, kolikor otrok potrebuje (priporočljivo do enega meseca); podpira občutek varnosti; prijeten jutranji sprejem; otroka kliče po imenu in se z njim pogovori; priskoči na pomoč; "
          "izbira metode, ki vzbujajo veselje; o težavah takoj obvesti starše …", "Za šest 3 točke, za pet ali štiri 2, za tri ali dve 1."),
        P(2, "Zapišite dve priporočili, kako naj v družini poteka ustrezna priprava otroka na vrtec.",
          "dve od: obisk vrtca pred uvajanjem; obisk vrtčevskega igrišča; pripovedovanje, da je vrtec prijeten kraj; navajanje na druge ljudi; razlaga, zakaj gre v vrtec in da pridejo ponj …", ""),
    ]),
    S("Mia kriči na mamo", [PED, ZDR], "Ob odhodu iz vrtca vzgojiteljica opazi, da štiriletna Mia kriči na mamo in jo zmerja, ker je noče obleči in obuti.", [
        P(3, "Poimenujte in pojasnite tri dejavnike, ki zmanjšujejo vzgojno moč družine.",
          "tri od: odtujeni odnosi (brez ljubezni, ločitev); napačne vloge otrok (nadomestek partnerja, orožje); privilegiran položaj prvorojencev ali po spolu; neenotna vzgoja (nedoslednost); neustrezna komunikacija; pretirana zaščitniškost; nezreli starši …",
          "Tri s pojasnilom 3 točke, dva 2 točki, samo trije brez pojasnila 1 točka."),
        P(2, "Navedite štiri kriterije ustrezne zunanje obutve otrok v vrtcu.", "štiri od: stabilna, nepremočljiv in nedrseč podplat, zračna, ustrezne velikosti, enostavna za obuvanje …", ""),
    ]),
    S("Mivka v očesu", [ZDR, RAZ, PED], "Skupina štiriletnikov se igra v peskovniku. Miha kljub opozorilom meče mivko v druge otroke. Mojci mivka prileti v levo oko.", [
        P(1, "Kako bo vzgojiteljica ustrezno oskrbela Mojco?",
          "dve od: odpelje jo v miren kotiček in umiri; oko spira s čisto mlačno vodo od zunanjega kota proti nosu, brez gaze in robčka; če tujek ostane, potrebuje zdravnika", "Za dve 1 točka."),
        P(2, "Poimenujte in opišite eno vrsto agresivnosti, opisano v dani situaciji.",
          "ena od: telesna (škoda z metanjem stvari); neposredna (jasno je, kdo je agresiven); proaktivna (otrok prvi začne, nadvladuje)", "Poimenovanje in opis 2 točki."),
        P(1, "Poimenujte in opišite metodo socialnega učenja, ki naj jo uporabi vzgojiteljica, da nauči otroke pravil igranja v peskovniku.",
          "seznanjanje in prepričevanje: otroka seznanimo s pravili, mu razložimo njihov pomen in zakaj ravnamo tako", ""),
    ]),
    S("Miha dobi sestrico", [RAZ, ZDR, PED], "Petletni Miha je pred pol leta dobil sestrico. Rad jo objema, včasih pa iz togote ugrizne mamo ali očeta, česar ni počel že dve leti.", [
        P(1, "Spremembo v Mihovem vedenju imenujemo regresivna sprememba. Pojasnite ta pojem.", "Premik od bolj razvitega, učinkovitega k manj razvitemu vedenju.", ""),
        P(2, "Opišite dve značilnosti odnosa s sorojenci.",
          "dve od: konflikti so pogostejši, ko mlajši dopolni 18 mesecev; odnosi so pristnejši, če se starši manj vmešavajo; istospolni sorojenci so si bližje; enakopravnost pričakujemo, ko mlajši dopolni 12 let …", ""),
        P(1, "Ali je nevarno, če nas otrok ugrizne do krvi? Odgovor utemeljite.", "Je, ker v kri preidejo mikroorganizmi iz ust.", ""),
        P(1, "Poimenujte in opišite formalno obliko sodelovanja s starši, ki jo uporabijo Mihovi starši, ker želijo nasvet vzgojiteljice.",
          "pogovorna (govorilna) ura: individualen pogovor o otroku, njegovih močeh, težavah in vedenju z namenom najti najboljše rešitve", ""),
    ]),
    S("Padec s tobogana", [ZDR, KUR], "Ob spuščanju po toboganu je Jure nesrečno padel; njegov komolec je v nepravilni, negibljivi legi in močno boli.", [
        P(2, "Kako vzgojiteljica ustrezno oskrbi Jurija?", "dečka pomiri; roko imobilizira ob telesu; pokliče starše, ki ga odpeljejo k zdravniku; napiše zapisnik", "Za štiri 2 točki."),
        P(3, "Navedite pet področij dejavnosti iz Kurikula za vrtce in jim določite primerno dejavnost za izvajanje na igrišču.",
          "pet od: gibanje (tek, ovire, poskoki); jezik (poimenovanje predmetov, površin); umetnost (izštevanke, zvoki narave); narava (vreme, živo in neživo); družba (pravila, urejenost); matematika (oblike, orientacija, razvrščanje) …",
          "Pet z dejavnostjo 3 točke, štiri ali tri 2, dve ALI pet brez dejavnosti 1."),
    ]),
    S("Sprehod dveletnikov", [ZDR, KUR, RAZ], "Skupina dveletnikov gre na sprehod v okolico vrtca.", [
        P(2, "Napišite štiri pravila, ki jih predstavite otrokom, da bo sprehod varen.", "štiri od: držimo se za vrvico; ne skačemo; hodimo po pločniku; pazimo drug na drugega; gledamo pod noge …", ""),
        P(3, "Zapišite in s primerom pojasnite tri načela uresničevanja ciljev Kurikula za vrtce, ki jih mora vzgojiteljica upoštevati na sprehodu.",
          "tri od: razvojno-procesni pristop (nove izkušnje); omogočanje izbire (otrok izbere dejavnost); enake možnosti in upoštevanje različnosti (sposobnosti posameznika); sodelovanje s starši (obvestimo jih o sprehodu) …",
          "Tri s primerom 3 točke, dve 2, ena ALI tri brez primera 1."),
        P(2, "Opišite eno značilnost razvoja hoje in eno značilnost razvoja teka do 6. leta.",
          "hoja, ena od: samostojna hoja med 9. in 13. mesecem; sprva tudi bočni koraki in koraki nazaj; zaporedje plazenje, lazenje, stoja, hoja ob opori, samostojna hoja; tek, ena od: do konca 2. leta usklajeno teče; prvi tek je hitra hoja; pravi tek okoli 4. leta",
          "Vsaka 1 točka."),
    ]),
    S("Skupno branje", [IGR, RAZ], "Aleksandrova mamica je v reviji prebrala, da branje skupaj z otrokom vpliva na kakovost otrokovega branja.", [
        P(1, "Opišite tehniko skupnega branja.", "Starši z otrokom berejo knjigo tako, da se o zgodbi pogovarjajo, otrok postavlja vprašanja in zgodbi sledi prek slik.", ""),
        P(2, "Opišite dve značilnosti porajajoče se pismenosti.",
          "dve od: 3–4-letniki rišejo znake, podobne črkam, in jih kombinirajo z risbo; črke si izmišljajo in jim dajejo pomen; pri 5 letih usklajujejo črke z glasovi; pišejo z velikimi tiskanimi črkami; pogosto zrcalno …", ""),
        P(2, "Navedite štiri primere, kakšna je vloga odraslega pri področju jezika.",
          "štiri od: pripoveduje in bere primerne pravljice, uganke, pesmice; omogoča stik s knjižnim jezikom; govori v »neotroškem« jeziku; razširja teme, ki jih uvede otrok; pozna razvoj in prilagodi pričakovanja; uporablja različne knjige; "
          "spodbuja otroka k pripovedovanju o prebranem; omogoča dostop do primernih virov …", ""),
    ]),
    S("Zoja jemlje igrače", [RAZ, PED], "Petletna Zoja otrokom jemlje igrače in glasno reče: »Moja.« Ko Maticu vzame figuro za Človek ne jezi se, jo ta udari v trebuh. Na vprašanje vzgojiteljice Matic reče, da je bila prva.", [
        P(2, "Na kateri stopnji moralnega presojanja po Kohlbergu je najverjetneje Matic? Utemeljite svoj odgovor.",
          "predkonvencionalna stopnja; udarec pojasnjuje po načelu »jaz tebi – ti meni« (daj – dam)", "Vsak del 1 točka."),
        P(2, "Poimenujte in opišite tri značilnosti, ki jih moramo upoštevati, ko govorimo o pravilih v skupini.",
          "tri od: dogovor o skupnih pravilih (dejavnosti, odhodi, počitek, obroki); pravila preganjajo trpinčenje, izražena so nazorno; pri oblikovanju sodelujejo otroci, pravila so v pravilni obliki; pogovorimo se o posledicah kršitev",
          "Tri z opisom 2 točki; dve z opisom ALI tri brez opisa 1 točka."),
    ]),
]
