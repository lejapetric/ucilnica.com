# Zdravstvena nega, poklicna matura, zimski rok 2019 (P193-S301-1-1 in 1-2, 5. februar 2020). Naloge RIC, rešitve po
# navodilih za ocenjevanje P193-S301-1-3; razlage so naše. Do leta 2019 je izpit imel dve izpitni poli.
LETO, ROK = 2019, "zimski"
DATUM = "sreda, 5. februar 2020"
MINUT = (40, 60)
TOCKE = (30, 30)
RIC = {
    "pola1": "https://www.ric.si/mma/p193-s301-1-1/2020040112445680/?m=1585737896",
    "pola2": "https://www.ric.si/mma/p193-s301-1-2/2020040112445578/?m=1585737895",
    "ocenjevanje": "https://www.ric.si/mma/p193-s301-1-3/2020040112445427/?m=1585737894",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

POLA1 = [
    M(PP, "Kakšni so znaki podhladitve?", ["Počasni in okorni gibi, zaspanost, zmedenost.", "Počasni gibi, tahikardija, znojenje.", "Hitri gibi, hitro govorjenje, glavobol.", "Hitri gibi, bruhanje, hipertenzija."], "A", "Pri podhladitvi so gibi počasni in okorni, pojavijo se zaspanost in zmedenost; utrip in dihanje se upočasnita."),
    M(ZA, "Kolikšen je normalen srčni utrip zdravega odraslega?", ["40–50/min.", "60–80/min.", "90–100/min.", "Nad 100/min."], "B", "Normalen srčni utrip zdravega odraslega je 60–80 udarcev na minuto."),
    M(INT, "Urin ima vonj po acetonu pri", ["hipoglikemiji.", "cistitisu.", "hematuriji.", "ketoacidozi."], "D", "Pri pomanjkanju inzulina telo kuri maščobe in nastajajo ketoni."),
    M(KIR, "Kateri je nevaren zaplet globoke venske tromboze?", ["Možganska kap.", "Miokardni infarkt.", "Pljučna embolija.", "Zastojna pljučnica."], "C", "Strdek iz vene potuje skozi desno srce v pljučno arterijo."),
    M(ZA, "Kaj pomeni karenca hrane in pijače?", ["Ne sme jesti, vodo pa lahko pije.", "V določenem času ne sme per os ali enteralno zaužiti nobene hrane in pijače.", "Ne sme per os, enteralno pa sme.", "Ne sme enteralno in parenteralno."], "B", "Karenca pomeni, da pacient v določenem času ne sme zaužiti nobene hrane in pijače ne skozi usta (per os) ne po sondi (enteralno)."),
    M(VAR, "Katera pravila upoštevamo pri sterilnem setu?", ["Odpiramo ga s sterilnimi rokavicami.", "Mokrega ali poškodovanega takoj uporabimo.", "Preverimo rok sterilnosti in spremembo barve kemijskega indikatorja.", "Roke samo umijemo."], "C",
      "Moker ali poškodovan set ni več sterilen."),
    M(POS, "Kateri so najpogostejši zapleti pri biopsiji in punkciji?", ["Krvavitev, okužba, bolečina.", "Poliurija, hipotenzija.", "Urtikarija, hipertenzija.", "Cianoza, evpneja."], "A", "Ker biopsija in punkcija posežeta skozi kožo, so najpogostejši zapleti krvavitev, okužba in bolečina."),
    M(PP, "Poškodovanec je nezavesten in diha. V kateri položaj ga namestimo?", ["Polsedeči ali sedeči.", "Na hrbet s pokrčenimi koleni.", "Na hrbet z rahlo podloženo glavo.", "Stabilni bočni položaj."], "D", "Tako jezik ne zapre dihalne poti in izbruhana vsebina odteka iz ust."),
    M(INT, "Katera živila so primerna pri povišanem krvnem tlaku?", ["Margarina, slani oreščki.", "Svinjina, polnomastno mleko.", "Stročnice, tuna, teletina, sadje, zelenjava.", "Drobovina, rumenjak, suhomesnati izdelki."], "C", "Pri povišanem tlaku so primerni stročnice, pusto meso, ribe, sadje in zelenjava; omejimo sol in nasičene maščobe."),
    M(VAR, "Kaj je endemija?", ["Več obolelih, kot je običajno.", "Bolezen je na določenem območju stalno prisotna.", "Občasno prisotna na več celinah.", "Zboli le en človek."], "B", "A je epidemija, C pandemija."),
    M(ZO, "Pri kateri starosti se dojenček začne plaziti po vseh štirih in izgovarja prve zloge?", ["3 mesece.", "6 mesecev.", "9 mesecev.", "12 mesecev."], "C", "Pri približno 9 mesecih se dojenček plazi po vseh štirih in izgovarja zloge (bebljanje, npr. ma-ma)."),
    M(ZO, "Katera znaka sta značilna za otroka s prirojeno srčno napako?", ["Cianoza in betičasti prsti.", "Hipertermija in hipertenzija.", "Poliurija in dispneja.", "Hipoglikemija in hiperventilacija."], "A",
      "Kronično pomanjkanje kisika odebeli konce prstov."),
    M(ZO, "Kako se imenuje prva menstruacija?", ["Menarha.", "Metroragija.", "Menoragija.", "Menopavza."], "A", "Metroragija je krvavitev zunaj cikla, menoragija močna menstruacija."),
    K(ZA, 1, "Povežite (1 timpanično, 2 oralno, 3 rektalno, 4 aksilarno): v debelem črevesu; v ušesu; pod pazduho; v ustih.", "3, 1, 4, 2", ""),
    K(ZA, 1, "Povežite (1 evpneja, 2 hipotenzija, 3 tahikardija, 4 tahipneja): 16 vdihov/min; 110 utripov/min; 95/55 mm Hg; 26 vdihov/min.", "1, 3, 2, 4", ""),
    K(ZA, 1, "Povežite ukrep s težavo (1 urinska inkontinenca med naporom, 2 retenca urina, 3 hemoroidi, 4 meteorizem): preprečujemo napenjanje in trdo blato; črevesna cevka; stalni urinski kateter; vaje za medenično dno.", "3, 4, 2, 1", ""),
    K(INT, 1, "Povežite prehrano (1 sideropenična anemija, 2 žolčni kamni, 3 obstipacija, 4 perniciozna anemija): brez rumenjaka; veliko vlaknin; veliko vitamina B12; veliko železa.", "2, 3, 4, 1", ""),
    K(ZO, 1, "Povežite ukrep (1 vročinski krči, 2 otitis media, 3 hiperglikemija, 4 celiakija): gretje ušes; brez glutena; rektiola Stesolida; inzulin.", "2, 4, 1, 3", "Stesolid (diazepam) v rektioli prekine krče."),
    K(POS, 1, "Povežite (1 antiaritmiki, 2 antacidi, 3 antiemetiki, 4 antihistaminiki): proti alergiji; proti motnjam ritma; nevtralizirajo kislino; proti bruhanju.", "4, 1, 2, 3", ""),
    K(ZO, 1, "Povežite (1 prematurus, 2 mekonij, 3 kolostrum, 4 laktacija): prvo materino mleko; prolaktin in oksitocin; večje tveganje za apnejo; prvo blato.", "3, 4, 1, 2", ""),
    K(VAR, 1, "Povežite bolezen z znakom (1 erythema migrans, 2 ikterus, 3 trikotnik Filatova, 4 otrdelost tilnika): škrlatinka; lymska borelioza; hepatitis B; gnojni meningitis.", "3, 1, 2, 4",
      "Trikotnik Filatova je bled predel okoli ust ob rdečih licih."),
    K(PP, 1, "Razvrstite poškodovance (1 najprej): odprti pnevmotoraks; zvin gležnja; zlom nadlahti.", "1, 3, 2", ""),
    K(POS, 1, "Naštejte zapleta čistilne klizme (dva).", "dva od: krvavitev, perforacija, atonija črevesja, oteklina črevesja", ""),
    K(POS, 1, "Predpisan je 95-odstotni kisik s pretokom 15 l/min. Kateri pripomoček izberemo?", "masko z rezervoarjem in nepovratnimi ventili", ""),
    K(ZA, 1, "Kdaj ostane kožna guba pri preverjanju turgorja privzdignjena?", "pri dehidraciji", ""),
    K(ZO, 1, "Dvomesečni dojenček takoj po hranjenju izbruha malo hrane. Kako imenujemo to bruhanje?", "regurgitacija (bljuvanje, polivanje)", ""),
    K(ZO, 1, "Kako otroku z astmo izmerimo nasičenost krvi s kisikom?", "s pulznim oksimetrom (merjenje saturacije)", ""),
    K(VAR, 1, "Definirajte kolonizacijo.", "naselitev mikroorganizmov na koži in sluznicah, ne da bi povzročili bolezen", ""),
    K(INT, 1, "Pacient na citostatikih ima rahlo pordelo ustno sluznico in rahlo pekočo bolečino. Katera stopnja stomatitisa je to?", "prva stopnja", ""),
    K(PP, 1, "Triletnik si je v uho potisnil delček igrače. Kako ukrepamo?", "uho pokrijemo s sterilno gazo in otroka takoj peljemo k zdravniku", "Tujka sami ne odstranjujemo, da ga ne potisnemo globlje."),
]

POLA2 = [
    S("Stalni urinski kateter", [ZA], "Pacient ima zaradi retence urina stalni urinski kateter.", [
        P(2, "Kaj opazujemo pri urinu (šest)?", "šest od: količina, pretok, videz in barva, vonj, primesi (gnoj, kri), pogostost izločanja, motnje izločanja, relativna gostota, pH", "Za šest 2 točki, za pet ali štiri 1 točka."),
        P(1, "Kakšen je pravilni položaj urinske vrečke?", "nižje od sečnega mehurja", ""),
        P(1, "Ob katerih spremembah takoj pokličemo zdravnika (tri)?", "tri od: bolečina, vročina ali mrzlica, krvav ali moten urin, urin ne odteka, kateter izpade", ""),
    ]),
    S("Razjeda na trtici", [ZA, STA], "78-letni pacient ima razjedo zaradi pritiska 1. stopnje na trtici in potrebuje pomoč pri spreminjanju položaja.", [
        P(1, "Naštejte primerna položaja za razbremenitev (dva).", "dva od: polbočni pod kotom 30°, bočni, trebušni", ""),
        P(1, "Naštejte pripomočka za razbremenitev (dva).", "dva od: antidekubitusna blazina, blazine različnih velikosti, mehki svitki, mehke brisače in rjuhe", ""),
        P(2, "Naštejte dejavnike tveganja (pet).", "pet od: manj gibanja (motnje zavesti, ohromitve, narkoza), slaba prekrvitev, diabetes, inkontinenca, debelost ali kaheksija, dehidracija, uspavala in pomirjevala, vročina", ""),
    ]),
    S("Bronhitis in kisik", [INT, POS], "Pacient z bronhitisom ima zaradi nizke SpO2 predpisan kisik.", [
        P(1, "Naštejte vzroke bronhitisa (tri).", "tri od: cigaretni dim, onesnažen zrak, prah, vlaga, alergeni, okužba", ""),
        P(2, "Opišite intervencije pri aplikaciji kisika (pet).",
          "pet od: pravilen pripomoček in način; nadzor sistema (pretok, koncentracija, čas); vlaženje kisika; čiščenje maske, dnevna menjava nosnega katetra; opazovanje, VF, SpO2; preprečevanje razjed zaradi pripomočka; ustna higiena; dokumentiranje", ""),
    ]),
    S("Poškodba trebuha", [PP], "Poškodovanec ima poškodbo trebuha.", [
        P(1, "Naštejte znake (tri).", "tri od: napet trd trebuh, boleč na otip, znaki šoka, znaki peritonitisa, krvav urin, anurija, podplutba, izpadli organi pri odprti poškodbi, slabost in bruhanje", ""),
        P(2, "Opišite prvo pomoč (pet).",
          "pet od: varnost in ocena; 112; mirovanje na hrbtu z dvignjenim vzglavjem (30°) in pokrčenimi podloženimi koleni; nič hrane in pijače, le vlažimo ustnice; pokrijemo ga; VF; pomirimo ga; izpadlih organov ne potiskamo nazaj, sterilno pokrijemo in rahlo povijemo; hiter prevoz", ""),
        P(1, "Kateri so možni zapleti (dva)?", "dva od: krvavitev (jetra, vranica, žile), okužba, peritonitis, šok, perforacija", ""),
    ]),
    S("Omrzline", [PP], "Poškodovanec ima omrzline prstov obeh nog.", [
        P(1, "Kje se omrzline še najpogosteje pojavijo (tri)?", "tri od: prsti rok, nos, uhlja, brada in lica", ""),
        P(2, "Opišite prvo pomoč (pet).",
          "pet od: varnost; 112; sezujemo ga, mokra oblačila zamenjamo s suhimi; v topel prostor in pokrijemo; gibanje, če je pri zavesti; topel sladek čaj; odstranimo, kar ovira obtok; aspirin, če ni kontraindikacij; mehka gaza med prsti in rahla obveza, mehurjev ne predremo; "
          "imobiliziramo; VF; hiter prevoz", "Omrzlin nikoli ne drgnemo s snegom in ne grejemo s suho toploto."),
    ]),
    S("Hiperglikemija in inzulin", [INT], "Pacientka z diabetesom se zdravi z inzulinom.", [
        P(1, "Izmerjena glukoza je 17,9 mmol/l. Kako jo imenujemo?", "hiperglikemija", ""),
        P(1, "Naštejte vzroka (dva).", "dva od: izpuščen ali premajhen odmerek inzulina, okužba, poškodba ali operacija, stres, preobilen obrok", ""),
        P(1, "Opišite intervencije (tri).", "tri od: merimo glukozo, inzulin po naročilu, opazovanje, VF, tekočina in elektroliti po naročilu, dokumentiranje", ""),
        P(1, "Kako shranjujemo inzulinski peresnik (dva)?", "dva od: peresnik v uporabi pri sobni temperaturi ali v hladilniku; ne ob grelcu ali na soncu; iz hladilnika ga vzamemo pravočasno; neodprte peresnike v hladilniku", ""),
        P(1, "Naštejte mesta za aplikacijo (tri).", "trebuh (ne 10 cm okoli popka), srednja tretjina nadlahti, srednja tretjina stegna", ""),
        P(1, "Zakaj menjavamo vbodno mesto?", "da preprečimo brazgotinjenje in razraščanje vezivnega tkiva", "Na zatrdlem mestu se inzulin nepredvidljivo vsrkava."),
    ]),
    S("Vnetje sečil pri otroku", [ZO], "Osemletni otrok je sprejet zaradi akutnega vnetja sečil.", [
        P(1, "Naštejte znake (tri).", "tri od: bolečina v trebuhu ali ledvenem predelu, vročina, pekoče uriniranje, neprijeten vonj urina, uriniranje po kapljicah, pogosto uriniranje", ""),
        P(2, "Opišite odvzem urina za mikrobiološko preiskavo (štiri).",
          "štiri od: razložimo postopek; sterilen lonček označimo; anogenitalna nega; spolovilo očistimo z enkratnimi potegi s sterilnimi tamponi, namočenimi v antiseptik; prestrežemo srednji curek; vzorec pošljemo v laboratorij",
          "Med naštetimi morata biti čiščenje s sterilnimi tamponi in srednji curek."),
    ]),
    S("Anemija pri otroku", [ZO], "", [
        P(1, "Naštejte znake anemije pri otroku (tri).", "tri od: bleda koža, ustnice, nohti in veznice, utrujenost, slab apetit, razdražljivost, krhki nohti, ragade v ustnih kotih, zaostajanje v rasti, povečana vranica", ""),
        P(1, "Naštejte vzroke sideropenične anemije (tri).", "tri od: neustrezna prehrana z malo železa, slabo vsrkavanje (celiakija), ponavljajoče krvavitve, bolezni kostnega mozga, pospešena rast", "Za tri ali dva vzroka 1 točka."),
        P(1, "Naštejte živila z veliko železa (štiri).", "štiri od: rdeče meso in jetrca, suho sadje, oreški, zelena zelenjava (ohrovt, brokoli, špinača), rumenjak, jagodičevje, rdeča pesa, ovsena kaša, kakav, stročnice, ribe", "Za štiri ali tri 1 točka."),
    ]),
]
