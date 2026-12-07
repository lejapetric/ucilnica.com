# Slovenščina, poklicna matura, jesenski rok 2021 (P212-A101-1-1, P212-A101-1-2). Naloge RIC, rešitve po navodilih
# za ocenjevanje P212-A101-1-3; razlage in načrti interpretacij so naši.
LETO, ROK, DATUM = 2021, "jesenski", "torek, 24. avgust 2021"
_R = "https://www.ric.si/mma/"
RIC = {1: _R + "P212-A101-1-1.pdf/2022040609310236/?m=1649230262", 2: _R + "P212-A101-1-2.pdf/2022040609310203/?m=1649230262",
       "ocenjevanje": _R + "P212-A101-1-3.pdf/2022040609310201/?m=1649230262"}

PRILOGA = ("Kuharica izpod peresa 19-letnega Tina",
           "Špela Ankele, 4. maj 2019",
           "Prirejeno po spletni strani časopisa Slovenske novice",
           "Besedilo predstavi 19-letnega kuharja Tina Hadžića Žorža, diamantnega maturanta ljubljanske gostinske šole, ki tik pred izidom "
           "prve kuharske knjige. Pod podnaslovi opiše, kako se je že pri devetih letih odločil za poklic, kako so o njem pisali novinarji, "
           "zakaj mu je namesto Pariza ljubši London, tematske večerje, ki jih je z mamo prirejal od 12. leta, ter knjigo Skuhaj si moj lajf "
           "(štiri poglavja, 45 receptov s kratkimi zapisi). Ob besedilu je fotografija mladega kuharja.")

POLA1 = [
    N(["razclemba", "povezanost"],
      "O kom govori izhodiščno besedilo in kaj je avtorico spodbudilo, da ga je napisala? Odgovorite v povedi/povedih.",
      [P(3, "", [("!Besedilo govori o 19-letnem kuharju Tinu Hadžiću Žoržu. Avtorico je spodbudila priprava (izid) njegove prve kuharske knjige.",
                  "1 za osebo, 1 za knjigo, 1 za jezik.")])]),
    N(["razclemba", "sporazumevanje"],
      "S katerim prevladujočim namenom je bilo tvorjeno izhodiščno besedilo?\n\nSporočevalka je tvorila besedilo predvsem, da bi\nA bralcem predstavila mladega kuharja Tina.\n"
      "B bralcem predstavila Tinovo prvo kuharsko knjigo.\nC bralce prepričala, da bi kupili Tinovo kuharsko knjigo.\n"
      "Č bralce spodbudila k obiskovanju Tinovih kulinaričnih večerov.\nD bralce navdušila za kuhanje po Tinovih receptih.",
      [P(1, "", [("!A", "Knjiga je le ena od podtem.")])]),
    N(["razclemba", "publicisticna"],
      "Katere štiri trditve o izhodiščnem besedilu so pravilne? Označite jih z X.\n\n…… Objavljeno je bilo v spletni izdaji časopisa.\n"
      "…… Namenjeno je predvsem mladim bodočim kuharjem.\n…… Napisano je v obliki intervjuja.\n…… Vsebuje več podnaslovov.\n"
      "…… Jezik je razumljiv tudi manj zahtevnemu bralcu.\n…… V besedilu je več različnih nebesednih prvin.\n…… Avtorica želi z naslovom pritegniti pozornost bralcev.",
      [P(3, "", [("!Objavljeno je bilo v spletni izdaji časopisa. Jezik je razumljiv tudi manj zahtevnemu bralcu. V besedilu je več različnih nebesednih "
                  "prvin. Avtorica želi z naslovom pritegniti pozornost bralcev.", "4 pravilne 3 točke, 3 pravilne 2 točki, 2 pravilni 1 točka; več kot štiri 0 točk.")])]),
    N(["razclemba"],
      "Oglejte si fotografijo (v poli) in rešite nalogo.",
      [P(1, "Napišite tri podatke o zunanjosti Tina Hadžića Žorža.", [("!kratki pobarvani lasje; okrogel obraz; nasmejan (mladostna oblačila)", "Točka za tri.")]),
       P(1, "Katero besedilno vrsto bi lahko napisali, če bi imeli pred seboj samo fotografijo?\n\nA Predstavitev osebe.\nB Opis osebe.\nC Oznako osebe.\n"
            "Č Pripoved o življenju.\nD Življenjepis.", [("!B", "Iz fotografije vidimo le zunanjost.")]),
       ]),
    N(["razclemba"],
      "Obkrožite DA, če je trditev v skladu z izhodiščnim besedilom, ali NE, če ni.\n\n– Tin je že v osnovni šoli začel sestavljati izvirne recepte. DA / NE\n"
      "– Na maturi je bil na svoji šoli najboljši dijak v generaciji. DA / NE\n– Po končani srednji šoli je začel prirejati večerje z zgodovinsko tematiko. DA / NE\n"
      "– Sodobna kulinarika mu je bolj všeč kot klasična. DA / NE\n– V prihodnosti namerava odpreti restavracijo v Parizu. DA / NE\n"
      "– V Tinovi kuharski knjigi so objavljeni samo njegovi izvirni recepti. DA / NE",
      [P(3, "", [("!DA, DA, NE, DA, NE, NE", "Večerje je prirejal od 12. leta; Pariz je opustil; v knjigi so tudi recepti iz otroštva. "
                                              "6 pravilnih 3 točke, 5 ali 4 pravilne 2 točki, 3 ali 2 pravilni 1 točka.")])]),
    N(["razclemba", "povezanost"],
      "Uredite podatke o prelomnicah v Tinovi karieri v pravilno časovno zaporedje. Na črtice napišite številke 1–5.\n\n"
      "…… začetek prirejanja tematskih večerov\n…… odločitev za poklic\n…… diamantni maturant\n…… novinarski članki o Tinu\n…… izdaja prve kuharske knjige",
      [P(2, "", [("!2; 1; 4; 3; 5", "9 let, 12 let, 13–15 let, matura, knjiga. 5 pravilnih 2 točki, 4 ali 3 pravilne 1 točka.")])]),
    N(["razclemba"],
      "Tin je razmišljal, da bi v prihodnosti svojo kariero nadaljeval v tujini. Kaj menite o tem, da sposobni mladi ljudje odhajajo iz Slovenije? "
      "Odgovorite v povedi/povedih in svoje mnenje utemeljite.",
      [P(2, "", [("!Razumem jih, saj tujina ponuja več možnosti za napredovanje, a za Slovenijo je to izguba, zato bi morali ustvariti boljše pogoje doma.",
                  "1 za utemeljeno mnenje, 1 za jezik.")])]),
    N(["pomen", "funkcijske"],
      "Rešite nalogo o naslovu Tinove kuharske knjige.",
      [P(3, "V povedi/povedih razložite, kaj Tin sporoča z naslovom //Skuhaj si moj lajf// in kako bi se pomen spremenil, če bi knjigo naslovil //Skuhaj si svoj lajf//.",
         [("!Z naslovom sporoča, da so v knjigi recepti iz njegovega življenja. Z zaimkom svoj bi to pomenilo, da bralec kuha recepte iz svojega življenja.",
           "1 za moj, 1 za svoj, 1 za jezik.")]),
       P(2, "Se vam zdi uporaba slengovske besede //lajf// v naslovu knjige primerna? Odgovorite v povedi/povedih in svoje mnenje utemeljite.",
         [("!Primerna se mi zdi, ker pokaže, da je knjigo napisal najstnik, in pritegne mlade bralce.", "1 za utemeljeno mnenje, 1 za jezik.")]),
       ]),
    N(["razclemba"],
      "Še enkrat preberite zadnji odstavek (//V knjigo ni zapisal …//) in navedite tri posebnosti, zaradi katerih je Tinova kuharska knjiga drugačna od običajnih.",
      [P(2, "", [("!Ob vsakem receptu je krajši zapis; v njem pove nekaj o sebi; pojasni jed ali zgodovinsko obdobje, iz katerega izhaja.",
                  "3 pravilne 2 točki, 2 pravilni 1 točka.")])]),
    N(["slovarji", "pomenska_razmerja"],
      "Preberite slovarski sestavek in rešite nalogo.",
      [P(None, "", slika=slovar(
          "**kúharica** -e ž (ȗ)\n1. ženska, ki se (poklicno) ukvarja s kuhanjem: //kuharice že kuhajo kosilo; ona je odlična kuharica// /…/ ekspr. "
          "//moja mama je dobra kuharica// dobro kuha\n2. pog., ekspr. kuharska knjiga: //na polici je imela odprto kuharico//")),
       P(1, "Iz katerega jezikovnega priročnika je slovarski sestavek?\n\nA Slovarja slovenskega knjižnega jezika.\nB Sinonimnega slovarja slovenskega jezika.\n"
            "C Slovenskega etimološkega slovarja.\nČ Slovenskega pravopisa.", [("!A", "")]),
       P(1, "V katerem slovarskem pomenu je rabljena beseda //kuharica// v naslovu izhodiščnega besedila?", [("!v drugem", "")]),
       P(1, "Kateri od izrazov //kuharica// in //kuharska knjiga// je slogovno zaznamovan?", [("!kuharica", "pog., ekspr.")]),
       P(1, "Določite pomensko razmerje med izrazoma //kuharica// in //kuharska knjiga//.\n\nA nadpomensko-podpomensko.\nB podpomensko-nadpomensko.\nC sopomensko.\nČ protipomensko.",
         [("!C", "")]),
       ]),
    N(["frazemi", "pomen"],
      "Podčrtana izraza nadomestite s sopomensko nezaznamovano besedo ali besedno zvezo.\n\n//Kuharsko znanje je __srkal__ na ljubljanski gostinski šoli.\n"
      "Lani jo je končal __v velikem slogu__.//",
      [P(2, "", [("!pridobival; zelo uspešno (z odliko)", "Po 1 točka.")])]),
    N(["samostalnik"],
      "Dopolnite povedi tako, da napišete besede iz oklepajev v pravilni obliki.\n\n//Novinarka se je pogovarjala z mladim …… (kuhar Tin). Kot deček se je "
      "odločal med dvema …… (poklic), vendar je nazadnje zmagala želja, da bi postal kuhar. Tin se je s svojo …… (mati) preselil iz Nove Gorice v "
      "Ljubljano in tam obiskoval srednjo šolo. S pripravo tematskih …… (večerja) je nameraval zbrati denar za šolanje v Parizu.//",
      [P(2, "", [("!kuharjem Tinom; poklicema; materjo; večerij", "Dvojina orodnika -ema; mati – materjo; rodilnik mn. večerij. "
                                                              "4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")])]),
    N(["pridevnik", "zacetnica"],
      "Iz imen mest tvorite vrstne pridevnike.\n\n//Nova Gorica → …… podjetje\nPariz → …… šola\nLondon → …… kulinarika//",
      [P(2, "", [("!novogoriško; pariška; londonska", "Mala začetnica; Nova Gorica → novogoriški (zloženka). 3 pravilne 2 točki, 2 pravilni 1 točka.")])]),
    N(["glagol"],
      "Preberite izpisano poved in rešite nalogo o podčrtanih glagolih.\n\n//Ravno te dni pa __zaključuje__ svojo prvo kuharsko knjigo, ki __bo izšla__ prihodnji mesec.//",
      [P(1, "Glagoloma določite vid (1 dovršni, 2 nedovršni).\n\n…… zaključuje\n…… bo izšla", [("!2; 1", "Točka za obe.")]),
       P(2, "Napišite glagola v spremenjenem vidu.\n\nzaključevati → ……\niziti → ……", [("!zaključiti; izhajati", "Po 1 točka.")]),
       ]),
    N(["pretvorbe", "glagol"],
      "Je izpisana poved tvorna ali trpna? Podčrtajte pravilni odgovor in napišite sopomensko poved v drugem načinu.\n\n"
      "//V prvem poglavju so zbrani recepti iz otroštva.//\n\nPoved je tvorna / trpna.",
      [P(3, "", [("!trpna; V prvem poglavju je zbral recepte iz otroštva.", "1 za določitev, 1 za pretvorbo, 1 za jezik.")])]),
    N(["stavcni_cleni"],
      "Podčrtajte stavčne člene.\n\n//Tin Hadžić Žorž bo te dni izdal svojo prvo kuharsko knjigo.//",
      [P(2, "", [("!Tin Hadžić Žorž = osebek; te dni = prislovno določilo časa; bo izdal = povedek; svojo prvo kuharsko knjigo = predmet",
                  "4 pravilni 2 točki, 3 ali 2 pravilna 1 točka.")])]),
    N(["podredje", "pretvorbe"],
      "Uokvirjeni del izpisane povedi razširite v odvisni stavek in podredno zloženo poved napišite.\n\n"
      "//O umirjenem 19-letniku **s kričeče obarvanimi lasmi** je bilo napisanih že več novinarskih člankov.//",
      [P(2, "", [("!O umirjenem 19-letniku, ki ima kričeče obarvane lase, je bilo napisanih že več novinarskih člankov.",
                  "Prilastkov odvisnik. 1 za pretvorbo, 1 za jezik.")])]),
    N(["podredje"],
      "Rešite nalogo o odvisnikih.",
      [P(3, "Dopolnite povedi z ustreznimi odvisniki.\n\n//Tin je z mamo začel prirejati tematske večerje, …… .// (Čemu?)\n"
            "//Novinarji so o njem pisali, …… .// (Kaj?)\n//Danes mu je London bolj všeč kot Pariz, …… .// (Zakaj?)",
         [("!da bi zbral denar za šolanje v Parizu; da je prav poseben najstnik; ker je London odprt za nove ideje", "Po 1 točka.")]),
       P(1, "S katerimi odvisniki je bilo treba dopolniti povedi?\n\nA S predmetnim, osebkovim in vzročnim.\nB Z namernim, predmetnim in vzročnim.\n"
            "C Z vzročnim, predmetnim in namernim.\nČ S predmetnim, osebkovim in namernim.", [("!B", "")]),
       ]),
    N(["skupaj_narazen", "napake"],
      "V spodnji povedi sta dve pravopisni napaki. Odpravite ju.\n\n//Devetnajst letni Tin Hadžić Žorž je že kot otrok sprejel življensko odločitev, da bo postal kuhar.//",
      [P(1, "", [("!Devetnajstletni …; življenjsko", "Zloženka iz števnika se piše skupaj; življenje → življenjski.")])]),
    N(["odprta", "uradna"],
      "Napišite uradno zahvalo.\n\nZamislite si, da ste Erik/Eva Zupančič, predsednik/predsednica Dijaške skupnosti Biotehničnega centra Naklo (Strahinj 99, "
      "4202 Naklo). V okviru projektnih dni ste organizirali srečanje dijakov z mladimi, ki so uspeli v svojem poklicu. Vašemu vabilu se je odzval Tin "
      "Hadžić Žorž (Tinova kulinarična doživetja, s. p., Rutarjeva ulica 3 a, 5000 Nova Gorica) in vam predstavil svojo karierno pot ter načrte za "
      "prihodnost. Podaril vam je tudi izvod svoje prve kuharske knjige. Napišite mu uradno zahvalo. Manjkajoče podatke si izmislite.",
      [P(12, "", ["## Zgradba (4 točke)",
                  ("Naslov sporočevalca in naslovnika, kraj in datum.", "2 točki."),
                  ("Poimenovanje besedilne vrste (Zahvala) in spoštljiv nagovor.", "1 točka za obe."),
                  ("Pozdrav in podpis z vlogo (predsednik dijaške skupnosti).", "1 točka za obe."),
                  "## Vsebina (4 točke)",
                  ("Izrek zahvale z razlogom.", "1 točka."),
                  ("Okoliščine in utemeljitev: priložnost (projektni dnevi), o čem je govoril in kako so ga sprejeli dijaki, kaj pomenita obisk in darilo.",
                   "Po 1 točka, do 3."),
                  "## Jezik in slog (4 točke)",
                  ("Jezikovna pravilnost: vsaki 2 napaki −1 točka.", "Do 2 točki."),
                  ("Slog: resnični podatki, brez ponavljanja in zastranitev, objektivnost (ne »Dragi Tin!«, »Pozdravljeni!«).",
                   "Do 2 točki; le, če je za vsebino vsaj 2 točki."),
                  ("!Uradna zahvala z glavo, nagovorom, izrekom zahvale, utemeljitvijo, pozdravom in podpisom.", "Druga besedilna vrsta 0 točk.")])]),
]

PRIMER_TVORBA = """Erik Zupančič
Biotehnični center Naklo
Strahinj 99
4202 Naklo
Naklo, 30. 5. 2021

Tin Hadžić Žorž
Tinova kulinarična doživetja, s. p.
Rutarjeva ulica 3 a
5000 Nova Gorica

**Zahvala**

Spoštovani!
@@
Kot predsednik Dijaške skupnosti Biotehničnega centra Naklo se vam zahvaljujem za sodelovanje na naših projektnih dnevih, ki so potekali prejšnji teden, in za predstavitev vašega dela. Dijaki smo bili navdušeni nad vašimi uspehi in z zanimanjem prisluhnili vašim načrtom za prihodnost. Mnogim med nami ste postali navdih in dokaz, kaj lahko mladi dosežemo z nadarjenostjo in vztrajnim delom.

Zahvaljujem se vam tudi za podarjeno knjigo Skuhaj si moj lajf. Z veseljem bomo preizkusili vaše recepte.
@@
Upamo, da nas boste še kdaj obiskali, in vam želimo veliko uspeha.

Lep pozdrav

Erik Zupančič,
predsednik dijaške skupnosti"""

POLA2 = [
    I("vodena", "Nataša Konc Lorenzutti: BELA, BELA LILIJA (odlomek, Ljubezen – nekaj, kar ne boli?)",
      "Dekle se zbudi iz omedlevice; brat Marko ji očita, da jo fant izkorišča, in jo prosi, naj ga ne pusti več blizu. Ona se brani, kriči, da je "
      "vsi vzgajajo, in se posmehljivo sprašuje, ali ljubezen brez mrcvarjenja sploh obstaja. Marko pove, da se bo z Nežo poročil; sestri je ob "
      "tem težko, ker ne verjame več, da je ljubezen lahko nekaj, kar ne boli.",
      "Nataša Konc Lorenzutti: Bela, bela lilija. Celje: Celjska Mohorjeva družba, 2006, str. 36–37",
      ["Opredelite odlomek glede na književno zvrst in ga povzemite.",
       "Razložite problem v odlomku: Zakaj prihaja do nesoglasja med sestro in bratom? Kakšen je sestrin pogled na ljubezen in kako je povezan z "
       "dogajanjem v njeni zvezi? Citirajte zaporedni povedi, v katerih je ta pogled izražen.",
       "Povzemite ugotovitve in izrazite svoje mnenje o sestrinem razmišljanju in ravnanju. Ob primeru iz življenja presodite, ali je pomembno verjeti v ljubezen.",
       "Svoje besedilo ustrezno členite, pri pisanju upoštevajte slovnična in pravopisna pravila ter slogovno ustreznost."],
      ["## Uvod: zvrst (2) in povzetek (4)",
       ("Epika: mladinski roman, pripovedovalec v 3. osebi, notranji pogled v dekle, dialog.", ""),
       ("Brat skrbi za sestro, ki jo fant izkorišča; ona se brani, dvomi o ljubezni in mu zavida srečno zvezo.", ""),
       "## Jedro: razlaga (3 × 2) in citat (2 povedi)",
       ("Nesoglasje: brat jo hoče zaščititi in zahteva obljubo; ona ne prenese, da jo »vzgajajo«, in se sramuje.", "1. vprašanje."),
       ("Pogled na ljubezen: ne verjame več, da obstaja mirna, zaupljiva ljubezen.", "2. vprašanje."),
       ("Povezava: v svoji zvezi doživlja izkoriščanje in ponižanje, izgubila je spoštovanje do sebe.", "3. vprašanje."),
       ("Citat: »Pred seboj je imela sliko nečesa, v kar ni več verjela. Da je ljubezen lahko nekaj, kar ne boli.«", "Dve zaporedni povedi."),
       "## Sklep: povzetek, mnenje, presoja s primerom (po 2)",
       ("Povzetek: slaba izkušnja razjeda vero v ljubezen.", ""),
       ("Mnenje: sestro razumem, a bi morala prekiniti zvezo in sprejeti bratovo pomoč.", ""),
       ("Presoja s primerom: vera v ljubezen pomaga, da ne sprejmemo slabega odnosa kot normalnega; opišeš primer.", "Primer opišeš."),
       (None, "Vsaj 400 besed, uvod–jedro–sklep v odstavkih.")],
      "Po navodilih RIC: zvrst, povzetek; razlaga nesoglasja (brat jo hoče rešiti, ona se brani), sestrinega pogleda na ljubezen in povezave z "
      "zvezo, v kateri jo izkoriščajo; citat »Pred seboj je imela sliko nečesa, v kar ni več verjela. Da je ljubezen lahko nekaj, kar ne boli.«; "
      "povzetek, mnenje, presoja s primerom; členitev, jezik.",
      "knjizevnost_druga_polovica"),
    I("samostojna", "Maja Gal Štromar: ŽENSKA DRUGJE (odlomek)",
      "Prvoosebna pripovedovalka se spominja materinih nasvetov ob poroki: naj možu ne kuha prve kave, da ga ne razvadi, saj se je bala, da bo hči "
      "postala »kuharski predpražnik« kot ona. Hkrati jo je vse otroštvo pripravljala na vlogo predane gospodinje in nasprotovala njenemu študiju "
      "glasbe. Hči, otrok dveh kuharjev, je prisegla, da ne bo kuhala, a je možu že prvo jutro skuhala kavo.",
      "Maja Gal Štromar: Ženska drugje. Novo mesto: Goga, 2017, str. 115–117",
      "Opredelite odlomek glede na književno zvrst in ga povzemite. Izberite problem oziroma prvino in ga/jo razložite. Razlago utemeljite s primerom "
      "iz odlomka. Povzemite ugotovitve in napišite svoje mnenje o problemu oziroma prvini v odlomku ter na splošno. Mnenje utemeljite s primerom iz "
      "lastnih ali tujih izkušenj ali iz kakega drugega književnega besedila. Svoje besedilo ustrezno členite, pri pisanju upoštevajte slovnična in "
      "pravopisna pravila ter slogovno ustreznost. Interpretacijo lahko tudi izvirno naslovite.",
      ["## Uvod: zvrst (2) in povzetek (4)",
       ("Epika (roman), prvoosebna pripovedovalka, razmišljanje in ironija.", ""),
       ("Hči opisuje protislovne materine nasvete in želje ter svoj upor, ki se konča s tem, da ravna drugače, kot je prisegla.", ""),
       "## Jedro: problem (3), razlaga (3), citat (2)",
       ("Problem: materini nasveti in želje za hčer ter hčerino (ne)razumevanje.", "Osrednji problem 3 točke; preseči starše, uporništvo 2; podrejenost ženske 1."),
       ("Razlaga: mati hoče hkrati, da bo hči boljša od nje in da bo kot ona; hči sovraži njene nedoslednosti in se upira, a ji ne uide.", ""),
       ("Citat: »Sovražila sem njene na videz odrasle modrosti, ki so se kazale kot hude nedoslednosti …«", ""),
       "## Sklep: povzetek, mnenje, presoja, primer (po 2)",
       ("Povzetek: starševske želje so pogosto protislovne in jih otroci težko razumejo.", ""),
       ("Mnenje: mati želi hčeri dobro, a ji ne pusti svoje poti.", ""),
       ("Presoja: otroci se pogosto uprejo staršem, nato pa jih v marsičem posnemajo.", ""),
       ("Primer: opišeš primer iz okolice ali drugo književno besedilo.", "")],
      "Po navodilih RIC: zvrst, povzetek; osrednji problem materini nasveti in želje za hčer ter hčerino (ne)razumevanje (2 točki za preseganje "
      "staršev, uporništvo; 1 za podrejenost ženske v zakonu), razlaga in citat; povzetek, mnenje, presoja s primerom; členitev, jezik.",
      "knjizevnost_druga_polovica"),
]
