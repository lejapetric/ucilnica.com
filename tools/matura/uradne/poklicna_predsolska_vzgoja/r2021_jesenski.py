# Vzgoja predšolskega otroka, poklicna matura, jesenski rok 2021 (P212-S310-1-1). Naloge RIC, rešitve po navodilih za
# ocenjevanje P212-S310-1-3; razlage so naše.
LETO, ROK = 2021, "jesenski"
DATUM = "torek, 31. avgust 2021"
MINUT = 100
TOCKE = (30, 40)
RIC = {
    "pola": "https://www.ric.si/mma/P212-S310-1-1.pdf/2022040609310517/?m=1649230265",
    "ocenjevanje": "https://www.ric.si/mma/P212-S310-1-3.pdf/2022040609310580/?m=1649230265",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

DEL1 = [
    M(KUR, "V kombiniranem oddelku je", ["največ 7 otrok prvega starostnega obdobja.", "najmanj 7 otrok prvega starostnega obdobja.", "največ 7 otrok drugega starostnega obdobja.", "najmanj 7 otrok drugega starostnega obdobja."], "A", "Po normativih je v kombiniranem oddelku lahko največ 7 otrok prvega starostnega obdobja, da je mlajšim zagotovljena ustrezna skrb."),
    M(RAZ, "Otrok je donošen pri (gestacijski) starosti", ["37 tednov.", "42 tednov.", "40 tednov.", "9 tednov."], "A", "Donošen je otrok, rojen od 37. tedna naprej; po 42. tednu je prenošen."),
    M(KUR, "Kateri javno veljavni nacionalni dokument predstavlja strokovno podlago za delo v vrtcu?", ["Kodeks etičnega ravnanja v vrtcih.", "Kurikulum za vrtce.", "Zakon o organizaciji in financiranju vzgoje in izobraževanja.", "Zakon o vrtcih."], "B", "Strokovna podlaga za delo v vrtcu je Kurikulum za vrtce; zakoni dajejo pravni okvir."),
    M(ZDR, "Vzgojitelj otroku, pri katerem se pojavijo znaki vnetja oči,", ["ne nameni dodatne pozornosti.", "nudi umirjene dejavnosti do prihoda staršev.", "izpira oči s kamiličnim čajem.", "uredi varstvo izven igralnice do prihoda staršev."], "D",
      "Vnetje oči je nalezljivo, zato otroka ločimo od skupine do prihoda staršev."),
    M(RAZ, "Predšolski otrok se uči/dojema svet", ["celovito.", "ciklično.", "celostno.", "centrirano."], "C", "Predšolski otrok svet dojema celostno: telesni, čustveni, socialni in spoznavni razvoj so med seboj prepleteni."),
    M(RAZ, "Ročnost ali stranskost je", ["prevlada roke, s katero pišemo.", "spretnost pri domačih opravilih.", "izvajanje ročni del.", "drugi izraz za priročnost."], "A", "Ročnost (lateralnost) pomeni prevlado ene roke, s katero otrok riše in piše."),
    M(PED, "Kdo velja za ustanovitelja prvega otroškega vrtca?", ["Jean Jacques Rousseau.", "Friderich Fröbel.", "Jan Amos Komensky.", "Johann Heinrich Pestalozzi."], "B", "Fröbel je leta 1840 ustanovil prvi »Kindergarten«."),
    M(PED, "Otrokove pravice so zapisane v", ["Ustavi Republike Slovenije.", "Beli knjigi o vzgoji in izobraževanju v RS.", "Kurikulu za vrtce.", "Konvenciji o otrokovih pravicah."], "D", "Otrokove pravice so zapisane v Konvenciji o otrokovih pravicah."),
    M(PED, "Družino, v kateri živijo oče ali mati in otroci, imenujemo", ["enostarševska družina.", "razširjena družina.", "tradicionalna družina.", "reorganizirana družina."], "A", "Enostarševsko družino sestavljata en starš (oče ali mati) in otroci."),
    K(PED, 7, "DA ali NE? (1) Starši so pri izbiri vrtca vezani na občino stalnega prebivališča. (2) Vsi otrokovi strahovi so naučeni. (3) Načrtovanje je teoretična podlaga za izvajanje pedagoškega procesa. "
      "(4) Dojenčki raje gledajo vzorčaste kot »prazne« slike. (5) Nohti vzgojiteljice morajo biti krajši in nelakirani. (6) Otrokove pravice so pravice otrok od rojstva do polnoletnosti. (7) Vrtec otroku povsem nadomesti toplino in skrb staršev.",
      "(1) NE, (2) NE, (3) DA, (4) DA, (5) DA, (6) DA, (7) NE",
      "(2) Nekateri strahovi so prirojeni (npr. strah pred močnimi dražljaji). (7) Vrtec družino dopolnjuje, ne nadomešča."),
    K(PED, 1, "Metodo socialnega učenja, kjer otroka učimo, da zmore in zna ter da so napake popravljive, imenujemo ______.", "metoda spodbujanja", ""),
    K(ZDR, 2, "Po obroku mora vzgojiteljica hrano oziroma ostanke hrane ______, prostor pa ______ in ______.", "odstraniti iz igralnice; očistiti (pomesti) in prezračiti", "Za tri 2 točki."),
    K(RAZ, 2, "Količnik inteligentnosti pri otrocih izračunamo tako, da na osnovi rešenih nalog izračunamo ______ starost, ki jo primerjamo z otrokovo dejansko, ______ starostjo.", "mentalno; kronološko", "IQ = mentalna starost / kronološka starost × 100."),
    K(KUR, 2, "V ______ starostno obdobje so razporejeni otroci od ______ do ______ let, v ______ starostno obdobje pa otroci od ______ let do ______.", "prvo: od 11 mesecev do 3 let; drugo: od 3 let do vstopa v šolo", "Za šest ali pet 2 točki."),
    K(RAZ, 2, "V prvih mesecih življenja se število glasov, ki jih otrok lahko proizvede, povečuje, kar imenujemo ______. Kasneje začne opuščati glasove, ki jih v maternem jeziku ni. Ta proces imenujemo ______.",
      "glasovno širjenje (ekspanzija); glasovno krčenje (kontrakcija)", ""),
    K(RAZ, 1, "Opišite eno izmed pomembnih lastnosti prijateljstva za otrokov razvoj.", "ena od: daje občutek vrednosti in samopotrjevanja; otrok s prijatelji raje hodi v šolo; prijatelji so čustvena opora ob stresu …", ""),
    K(PED, 1, "Navedite dve značilnosti krize identitete.", "dve od: mladi si postavljajo vprašanja o sebi in življenju; značilna je za terciarno socializacijo; pojavi se v adolescenci; postopen prehod k avtonomnemu pogledu na družbo …", ""),
    K(RAZ, 1, "Navedite enega izmed vzrokov za zaostanek v gibalnem razvoju.", "ena od: počasnejši razvoj možganskih centrov za mišični tonus; slabši miselni razvoj; pretirano ukvarjanje s športom; preobremenjenost; slaba kondicija …", ""),
    K(ZDR, 2, "Navedite štiri situacije, v katerih mora vzgojiteljica v vrtcu uporabiti razkužilo.", "po previjanju in brisanju zadnjice; po čiščenju bruhanja, urina ali blata; po brisanju nosu; po stiku z bolnim otrokom", ""),
]

DEL2 = [
    S("Prihod otroka v vrtec", [KUR, ZDR], "Del dnevne rutine je tudi prihod otroka v vrtec.", [
        P(2, "Opišite štiri ključne elemente, na katere mora biti pozorna vzgojiteljica v jutranjem času, ko prihajajo otroci v vrtec.",
          "pripravi sredstva (mehke igrače, knjige, gradniki); prijazno sprejme starše in otroka (očesni stik, ime, dotik); opazuje otroke in se posveti tistim, ki se težko vključijo; ponudi počitek ali umik", ""),
        P(2, "Naštejte štiri simptome, ki lahko kažejo na pojav nalezljive bolezni in jih vzgojiteljica lahko prepozna ob prihodu.", "štiri od: gnojni izcedek iz oči, nosu ali rane; izpuščaji; sledi bruhanja ali driske …", ""),
        P(2, "S štirimi primeri opišite, kaj mora pri sprejemu otroka v skupino upoštevati vzgojiteljica.",
          "štiri od: z dotikom in nasmehom podpira varnost; izrazi veselje ob snidenju; vpraša otroka po počutju; komunicira tudi s staršem; otroka pokliče po imenu in ga pogleda v oči; potolaži ga; omogoči umik …", ""),
    ]),
    S("Igre z vodo", [ZDR, KUR, PED], "Vzgojiteljica poleti pripravlja igre z vodo na igrišču za otroke drugega starostnega obdobja.", [
        P(2, "Navedite štiri ukrepe, s katerimi vzgojiteljica ustrezno zaščiti otroke pred soncem.", "štiri od: senca, ustrezna oblačila, pokrivala, zaščitna krema, dejavnosti dopoldne (manj UV-sevanja) …", ""),
        P(2, "Zapišite tri načela uresničevanja ciljev Kurikula za vrtce, ki jih moramo upoštevati pri igrah z vodo.",
          "tri od: omogočanje izbire in drugačnosti; spoštovanje zasebnosti in intimnosti; uravnoteženost; enake možnosti in multikulturalizem; horizontalna povezanost; sodelovanje z okoljem; razvojno-procesni pristop …", ""),
        P(1, "Navedite učne oblike, ki jih vzgojiteljica lahko uporabi v opisanem primeru.", "frontalna (skupna), skupinska, individualna, delo v dvojicah", ""),
    ]),
    S("Zmečkana voščilnica", [RAZ, PED, IGR], "Petletniki izdelujejo voščilnice. Petra je Nejcu po nesreči zmečkala voščilnico, ker se je usedla na stol, kamor jo je odložil. Nejc v solzah kriči, da bo strgal njeno.", [
        P(2, "Na kateri stopnji moralnega razvoja po Kohlbergu se nahajata Petra in Nejc? Svoj odgovor utemeljite.",
          "predkonvencionalna; ena od: pomembna je velikost posledic in škode; jaz tebi – ti meni; težko upoštevajo namen dejanja (po nesreči ali nalašč) …", "Vsak del 1 točka."),
        P(2, "S šestimi opisi pojasnite pogoje za restitucijo.",
          "napake so dovoljene; iskreno povračilo; brez jeze; povzročitelj se potrudi; povračilo zadovolji oškodovanca; povezano s prekrškom; vezano na vrednoto; povzročitelja ne kritiziramo …", "Za šest 2, za pet ali štiri 1 točka."),
        P(1, "Navedite tri primere vloge odraslega pri področju umetnosti.",
          "tri od: upošteva razvojne zakonitosti; podpre vsak napredek; del ne ocenjuje in ne graja; ne spodbuja shematičnih oblik; opazuje otroka; bogato okolje; vzdušje zaupanja; podpira individualno izbiro …", "Za tri ali dve 1 točka."),
    ]),
    S("Anej obupuje pri vijugah", [RAZ, PED], "Šestletni Anej se že petnajst minut trudi z risanjem vijugastih linij. Obupuje, ker se mu zdi, da so drugi uspešnejši.", [
        P(2, "Na kateri stopnji psihosocialnega razvoja po Eriksonu se nahaja Anej? Pojasnite svoj odgovor.",
          "delavnost proti občutku manjvrednosti (4. stopnja); otrok svoje delo primerja z vrstniki, da oceni, ali je uspešen",
          "Ključ RIC navaja to stopnjo; po Eriksonu se začne s šolskim obdobjem (okoli 6. leta), zato ustreza šestletniku pred vstopom v šolo."),
        P(2, "Opišite dva predloga odzivanja vzgojiteljice, ki bo Aneju pomagala uspešno razrešiti razvojno krizo.",
          "dva od: pohvali napredek in trud; pripravi vajo, ki jo bo zagotovo obvladal (preprostejše vijuge); poudarja njegove dosežke (risbe na steni) in ga ne primerja z drugimi …", ""),
        P(2, "Navedite tri sredstva spodbujanja in eno podrobneje opišite.",
          "pohvala, nagrada, obljuba; npr. pohvala: takoj, utemeljena, z besedo in dejanjem, pohvalimo trud, ne le rezultat; nagrada: konkretna, pri krepitvi vedenja; obljubo moramo izpolniti", "Tri sredstva in opis 2 točki; sicer 1 točka."),
    ]),
    S("Manca z rdečimi lički", [ZDR, PED], "Vzgojiteljica opazi, da je Manca med igro tišja in bolj umirjena kot po navadi in da njena lička rdeče žarijo.", [
        P(2, "S štirimi ukrepi opišite ustrezen odziv vzgojiteljice.", "pozorna je na simptome (glavobol, smrkanje, bruhanje); pogovori se o počutju; izmeri temperaturo; ponudi pijačo; poskrbi za počitek (in obvesti starše)", ""),
        P(2, "Navedite pet dolžnosti (obveznosti), ki jih morajo upoštevati starši otrok v vrtcu.",
          "pet od: redno plačujejo; upoštevajo poslovni čas; spoštujejo osebje; spremstvo otroka; odsotnost sporočijo do 8. ure; sporočijo nalezljivo bolezen; ob bolezni čim prej pridejo; opozorijo na posebnosti; pisno napovedo izpis; upoštevajo obvestila; postopno uvajanje; sporočajo dosegljivost", ""),
    ]),
    S("Zoja ugrizne Anžeta", [PED, RAZ, ZDR], "Dveletna Zoja ugrizne dveletnega Anžeta, ker ji je vzel kocko, s katero se je igrala. Na Anžetovi roki je vidna sled ugriza.", [
        P(1, "Kakšen je ustrezen pristop oziroma strategija reševanja konflikta?", "poimenujemo problem; damo predloge; tehtamo predloge; izberemo dogovor; izvedemo sklep; preverimo učinkovitost", ""),
        P(4, "Navedite in opišite dva dejavnika, ki vplivata na pojavljanje agresivnega vedenja.",
          "dva od: starost (pri mlajših pogostejša telesna agresivnost); spol (dečki bolj telesna, dekleta bolj posredna); frustracijska toleranca (nižja vodi k burnim odzivom); agresivni model (posnemanje staršev, vrstnikov, televizije); odzivi staršev (odobravanje okrepi agresivnost) …",
          "Dva z opisom 4 točke; dva in en opis 3; dva brez opisa ALI dva opisa 2; en dejavnik ALI en opis 1."),
        P(1, "Utemeljite, kako ustrezno oskrbimo poškodbo, nastalo ob ugrizu.", "Mesto ugriza hladimo, da zmanjšamo oteklino.", ""),
    ]),
    S("Prazniki različnih kultur", [KUR, ZDR], "V skupini petletnikov se pogovarjajo o praznikih in ugotavljajo, da otroci različnih kultur praznujejo ob različnih dnevih in jedo različno tradicionalno hrano.", [
        P(2, "Katero načelo uresničevanja ciljev Kurikula za vrtce upošteva vzgojiteljica? Zapišite dva primera, kaj otroci spoznavajo pri tem načelu.",
          "načelo multikulturalizma; dva od: različna kulturna okolja; navade, tradicije, praznovanja; strpnost in spoštovanje drugačnosti; umetnost drugih kultur …", "Načelo in primera 2 točki; samo eno 1 točka."),
        P(1, "S primerom utemeljite, zakaj je prinašanje doma pripravljene hrane lahko nevarno.",
          "npr. brezglutenska hrana, pripravljena na pultu, kjer so rezali kruh, škodi otroku s celiakijo; sledi alergenov (arašidovo olje na pekaču) …", ""),
        P(1, "Katere praznike obeležujemo v vrtcu?", "Le tiste, ki so vsem skupni (državni prazniki); verske praznike le z dejavnostmi, sprejemljivimi za vse otroke.", ""),
    ]),
    S("Štetje prisotnih v jutranjem krogu", [RAZ, IGR], "V jutranjem krogu skupina šestletnikov z vzgojiteljico šteje prisotne in manjkajoče otroke.", [
        P(2, "S štirimi primeri navedite, kaj za otroke pomeni razviti socialne veščine v vrtcu.",
          "štiri od: znajo se igrati in upoštevajo druge; tvegajo (se približajo in sodelujejo); sodelujejo (delijo, vključujejo druge); zavzemajo se zase; poslušajo drug drugega; oblikujejo pozitivno samopodobo …", "Za štiri 2, za tri 1 točka."),
        P(2, "Opišite dve značilnosti razvoja pojma števila.",
          "dve od: že pred prvim letom ocenijo majhne količine (do 4); do 4. leta poznajo besede za primerjavo količin; do 5. leta večina šteje do 20; pri računanju intuitivno štejejo na prste …", ""),
    ]),
]
