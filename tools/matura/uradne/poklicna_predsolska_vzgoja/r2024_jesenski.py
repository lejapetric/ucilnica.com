# Vzgoja predšolskega otroka, poklicna matura, jesenski rok 2024 (P242-S310-1-1). Naloge RIC, rešitve po navodilih za
# ocenjevanje P242-S310-1-3; razlage so naše.
LETO, ROK = 2024, "jesenski"
DATUM = "četrtek, 29. avgust 2024"
MINUT = 100
TOCKE = (30, 40)
RIC = {
    "pola": "https://www.ric.si/mma/P242-S310-1-1.pdf/2025040611105351/?m=1743930653",
    "ocenjevanje": "https://www.ric.si/mma/P242-S310-1-3.pdf/2025040611120121/?m=1743930721",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

DEL1 = [
    M(PED, "Kako imenujemo obliko pedagoškega dela, pri kateri starejši otrok sodeluje pri izvedbi naloge z mlajšim otrokom?", ["Delo v dvojicah.", "Delo v skupini.", "Individualno delo.", "Frontalno delo."], "A", "Tako delo v paru imenujemo tudi tandem."),
    M(RAZ, "Razvojne spremembe, ki se kažejo v spremembi vrste, načina, strukture in organizacije vedenja, imenujemo", ["količinske spremembe.", "kakovostne spremembe.", "progresivne spremembe.", "regresivne spremembe."], "B",
      "Količinske spremembe so rast v velikosti ali številu (višina, besedni zaklad), kakovostne pa spremenijo način delovanja."),
    M(RAZ, "Kako imenujemo potrebo, ki se kaže v otrokovi težnji po odraslosti in neodvisnosti?", ["Potreba po uvidevnosti.", "Potreba po rasti.", "Potreba po uveljavljanju in priznanju.", "Potreba po razkrivanju."], "C", "Potreba po uveljavljanju in priznanju se kaže v otrokovi težnji, da bi bil samostojen in »velik«."),
    M(KUR, "Katero načelo uresničevanja ciljev Kurikula za vrtce upošteva naravne in družbeno-kulturne specifičnosti okolja, iz katerega prihajajo otroci?",
      ["Načelo vertikalne povezanosti.", "Načelo spoštovanja zasebnosti in intimnosti.", "Načelo sodelovanja z okoljem.", "Načelo multikulturalizma."], "C", "Načelo sodelovanja z okoljem upošteva naravne in družbeno-kulturne posebnosti okolja, iz katerega prihajajo otroci."),
    M(PED, "V katerih dveh pomembnih procesih se uresničuje moralna vzgoja?", ["Identifikacija in socialno učenje.", "Interakcija in socialno učenje.", "Identifikacija in humanizacija.", "Interakcija in humanizacija."], "A",
      "Otrok prevzema vrednote z identifikacijo z bližnjimi osebami in s socialnim učenjem (posnemanje, nagrade)."),
    M(RAZ, "Katera zakonitost delovanja teratogenih dejavnikov v predrojstvenem obdobju ne velja?", ["Vsak teratogen dejavnik učinkuje specifično.", "Učinek enega teratogenega dejavnika lahko poveča učinek drugega.",
                                                                                                "Delovanje teratogenih dejavnikov ni povezano z otrokovim genotipom.", "Različni teratogeni dejavniki lahko povzročijo enako napako."], "C",
      "Občutljivost na teratogene je odvisna tudi od genotipa, zato je trditev C napačna."),
    M(ZDR, "Škrlatinko prepoznamo po", ["škrlatno rdečih licih.", "škrlatno rdečih izpuščajih.", "škrlatno rdečem jeziku z belo oblogo.", "škrlatno rdečih očeh."], "C",
      "Značilen je »malinast« jezik: sprva z belo oblogo, nato živo rdeč."),
    M(PED, "Kako v vrtcu imenujemo formalno obliko sodelovanja, pri kateri staršem sporočimo informacije o razvoju njihovega otroka?", ["Roditeljski sestanek.", "Govorilna (pogovorna) ura.", "Pisna sporočila.", "Svet staršev."], "B",
      "Roditeljski sestanek je namenjen vsem staršem skupine, pogovorna ura pa individualnemu pogovoru o otroku."),
    M(KUR, "V homogenem oddelku prvega starostnega obdobja je lahko največ", ["14 otrok.", "19 otrok.", "22 otrok.", "24 otrok."], "A", "Normativ je 12 otrok, s fleksibilnim normativom (+2) največ 14."),
    K(KUR, 7, "DA ali NE? (1) Bebljanje je značilno le za otroke z motnjo v razvoju govora. (2) V heterogene oddelke so vključeni otroci prvega in drugega starostnega obdobja. "
      "(3) Vzgojiteljevi nohti morajo biti čisti, kratko pristriženi in brez laka. (4) Starši so pri izbiri vrtca vezani na vrtec v občini stalnega ali začasnega prebivališča. "
      "(5) Porajajoča se pismenost se pojavi z vstopom v osnovno šolo. (6) Bistvo navade je, da jo opravljamo avtomatično, ne da bi o njej razmišljali. (7) Pravnoformalni okvir za delovanje vrtca predstavlja Kurikulum za vrtce.",
      "(1) NE, (2) NE, (3) DA, (4) NE, (5) NE, (6) DA, (7) NE",
      "(1) Bebljanje je normalna razvojna stopnja. (2) To je kombiniran oddelek; heterogen oddelek združuje otroke v razponu treh let znotraj obdobja. (4) Vrtec lahko izberejo prosto. "
      "(5) Porajajoča pismenost se kaže že v vrtcu. (7) Pravni okvir je Zakon o vrtcih; Kurikulum je strokovni dokument."),
    K(IGR, 1, "Dejavnost, ki omogoča otrokov razvoj in je nepogrešljiva pri razvoju otrokove osebnosti, imenujemo ______.", "igra", ""),
    K(RAZ, 2, "Agresivno vedenje sodi med ______ vedenja, altruizem pa med ______ vedenja.", "proindividualna; prosocialna", ""),
    K(PED, 2, "Otrokove pravice so zapisane v ______, delimo pa jih v tri skupine: ______, ______ in ______.", "Konvenciji o otrokovih pravicah; skrbstvo, varovanje (zaščita), udeležba (sodelovanje)", "Za štiri 2 točki, za tri 1 točka."),
    K(ZDR, 2, "Na spomladanskem sprehodu smo pozorni na strupene rastline, kot so ______ in ______, brez skrbi pa lahko pojemo ______ in ______.",
      "strupene: zvončki, žafran, podlesek, narcise …; užitne: marjetice, trobentice, vijolice, pljučnik …", "Vsak par 1 točka."),
    K(RAZ, 2, "V predšolskem obdobju se začne ______ hrbtenice. Zdrava, odrasla hrbtenica ima obliko ______.", "ukrivljanje; dvojne črke S", ""),
    K(PED, 1, "Navedite tri stebre, ki so temelj dobre komunikacije z otrokom.", "tri od: sočutna odrasla oseba, pozorno poslušanje, prepoznavanje neverbalne komunikacije, pozitivna sporočila", ""),
    K(RAZ, 1, "Navedite eno značilnost moralnega presojanja na predkonvencionalni stopnji.", "ena od: dejanje je prav, če se izognemo kazni ali dobimo nagrado; odnos jaz tebi, ti meni; moralnost temelji na zunanjih kriterijih", ""),
    K(ZDR, 2, "Napišite štiri položaje za ponesrečenca, ki jih uporabljamo pri prvi pomoči.", "štiri od: stabilni bočni, polsedeči, položaj ob trebušnih poškodbah, ob poškodbah obraza, z dvignjeno glavo …", "Za štiri 2 točki, za tri 1 točka."),
    K(RAZ, 1, "S primerom pojasnite pojem asimilacija.", "npr. otrok v živalskem vrtu prvič vidi žirafo in jo uvrsti med že znane kategorije živali (vključi v obstoječo shemo).",
      "Asimilacija = novo izkušnjo vključimo v obstoječo shemo; akomodacija = shemo spremenimo."),
]

DEL2 = [
    S("Izpuščaji pri Neži", [ZDR, PED], "Vzgojiteljica pri Neži med previjanjem opazi rdeče izpuščaje z vodenim vrhom.", [
        P(2, "Na kaj lahko posumi vzgojiteljica in kako mora ustrezno odreagirati?", "na norice (vodene koze); deklico izolira iz igralnice, da ne širi virusa (in obvesti starše)", "Vsak del 1 točka."),
        P(3, "Navedite šest obveznosti (dolžnosti), ki jih morajo upoštevati starši otrok v vrtcu.",
          "šest od: redno plačujejo stroške; upoštevajo poslovni čas in rutino; spoštujejo delo in osebje; otroka pripeljejo in odpeljejo starši ali pooblaščene osebe; odsotnost sporočijo do 8. ure; takoj sporočijo nalezljivo bolezen; "
          "ob poškodbi ali bolezni čim prej pridejo po otroka; opozorijo na posebnosti zdravja; pisno napovedo izpis; upoštevajo obvestila; mlajše otroke postopno uvajajo; sporočajo spremembe dosegljivosti …",
          "Za šest 3 točke, za pet ali štiri 2, za tri ali dve 1."),
    ]),
    S("Tina ne želi poskusiti zajtrka", [ZDR, PED, RAZ], "Za zajtrk so ponudili črn kruh s skutno-zelenjavnim namazom in čaj z limonovim sokom. Tina hrane ne želi poskusiti, trdi, da ni dobra.", [
        P(2, "Utemeljite, ali je hranilna vrednost tega obroka ustrezna.",
          "Je ustrezna: ogljikovi hidrati iz kruha, beljakovine in maščobe iz skute, vitamini in minerali iz zelenjave in limone, voda iz čaja.", "Hranila, povezana z živili, 2 točki; brez povezave 1 točka."),
        P(2, "Poimenujte in opišite metodo socialnega učenja, ki naj jo pri Tini uporabi vzgojiteljica.",
          "seznanjanje in prepričevanje (s pogovorom razloži pomen hrane za razvoj in počutje, primerno otrokovi zrelosti) ali spodbujanje (spodbuja pokušanje novih stvari in samostojnost)", "Poimenovanje 1, opis 1 točka."),
        P(2, "Odklanjanje hrane je lahko naučeno vedenje. Navedite dva opisa, kako bi se Tina lahko naučila odklanjati hrano.",
          "dva od: posnema prijateljico, ki ob namazu reče »fuj«; posnema brata, ki zavrača hrano s »pikicami«; posnema najbolj priljubljeno deklico, ki ne je zajtrka …", "Gre za učenje po modelu (posnemanje)."),
    ]),
    S("Ogled razstave v mestu", [RAZ, ZDR], "Vzgojiteljica načrtuje ogled razstave v mestu s skupino petletnih otrok. V mesto se bodo peljali z avtobusom.", [
        P(2, "Opišite dve značilnosti pozornosti predšolskih otrok.",
          "dve od: v zgodnjih letih je šibka; najbolj jo pritegnejo koti, robovi in kontrasti; razvija se od pasivne k aktivni; pri mlajšem otroku je zelo kratka …", ""),
        P(2, "Navedite dve možnosti, kako lahko vzgojiteljica med ogledom razstave usmerja otrokovo pozornost.",
          "dve od: pomaga poiskati in poimenovati glavne osebe in motive; vpraša, ali je opazil podrobnosti; spodbudi poimenovanje oblik, barv …", ""),
        P(2, "Navedite štiri pravila, ki jih upošteva vzgojiteljica pri vožnji z avtobusom.",
          "štiri od: ustrezno spremstvo (3 spremljevalci na skupino); otroci so pripeti; sedijo na svojih mestih; ne jedo; otroci, ki jim je slabo, sedijo spredaj …", "Za štiri 2 točki, za tri 1 točka."),
    ]),
    S("Tekmovanje v delanju snežakov", [PED, RAZ], "Na zasneženi zelenici pred vrtcem otroci skupaj s starši tekmujejo v delanju snežakov. Vzgojiteljica da navodila in spremlja dogajanje.", [
        P(2, "Poimenujte opisano obliko sodelovanja s starši in pojasnite dve značilnosti te oblike sodelovanja.",
          "neformalna oblika sodelovanja; dve od: športni popoldnevi, pikniki, druženja; starši soodločajo o oblikah sodelovanja; nima predpisanih pravil …", "Poimenovanje 1, opis 1 točka."),
        P(2, "Navedite dve čustveni potrebi, ki bi ju otroci lahko zadovoljevali pri delanju snežakov, ter opišite, kako bi to lahko potekalo.",
          "dve od: potreba po uspehu (prvi dokonča snežaka); potreba po koristnosti (poišče kamenčke za gumbe); potreba po osamosvajanju (sam okrasi snežaka) …", "Dve s opisom 2 točki; sicer 1 točka."),
    ]),
    S("Čutna pot", [IGR, KUR], "Vzgojiteljice so za otroke prve starostne skupine pripravile čutno pot. Otroci bodo štiri tedne spoznavali teme, povezane s čutno potjo, in vsak dan bosi hodili po mahu, lubju, kamnih, volni …", [
        P(2, "Navedite štiri vloge odraslega s področja dejavnosti gibanje, ki jih lahko uresničuje s čutno potjo.",
          "štiri od: prijetno vzdušje; ustrezni izzivi; spodbuja, opogumlja, usmerja; spremlja gibalni razvoj; pohvali prizadevanja; pozornost nadarjenim in manj spretnim; povezuje z drugimi področji; različne metode; sodelovanje; varnost …", ""),
        P(2, "Katero vrsto priprave na vzgojno-izobraževalno delo je izbrala vzgojiteljica? Navedite tri značilnosti te priprave.",
          "tematski sklop; tri od: traja 4–6 tednov; upošteva razvojne potrebe; upošteva otrokovo življenje v okolju; različne okoliščine in situacije; pomembne so otrokove izkušnje; deli se na povezane podteme …", "Poimenovanje 1, tri značilnosti 1 točka."),
    ]),
    S("Živa miška na igralnem dnevu", [ZDR, KUR, IGR], "V petek imajo v vrtcu igralni dan in otroci lahko prinesejo najljubšo igračo. Miha v igralnico prinese živo belo miško.", [
        P(2, "Opišite ustrezen odziv vzgojiteljice, ko v igralnici opazi Mihovo »igračo«. Na kaj oziroma na koga mora biti pri tem pozorna in kako?",
          "dve od: na svoj odziv (mirno); na miško (prostor, voda, hrana); na druge otroke (naj ne kričijo in ne delajo nenadnih gibov); na Miho (razloži, zakaj mora miška iz igralnice)", "Dve z opisom 2 točki; sicer 1 točka."),
        P(1, "Zapišite tri načela uresničevanja ciljev Kurikula za vrtce, ki jih mora vzgojiteljica upoštevati pri načrtovanju igralnega dne.",
          "tri od: sodelovanje s starši; omogočanje izbire in drugačnosti; multikulturalizem; razvojno-procesni pristop; spoštovanje zasebnosti; uravnoteženost; enake možnosti …", "Za tri ali dve 1 točka."),
        P(2, "Poimenujte in s tremi značilnostmi opišite prevladujoči način vzgojno-izobraževalnega dela v vrtcih, ki ga je za petek izbrala vzgojiteljica.",
          "igra; tri od: prevladujoč način dela; z njo otrokom posredujemo spoznanja; je spontana ali načrtovana; otrok je ustvarjalen in aktiven; najlaže motivira, ker upošteva interes; odnos do nje je pozitiven …", "Poimenovanje 1, opis 1 točka."),
    ]),
    S("Uvajanje enoletne Pie", [RAZ, PED], "Enoletna Pia je prvi teden v vrtcu. Pogosto joče, hodi k vratom in kliče mamo.", [
        P(2, "S štirimi opisi pojasnite, kaj mora pri otroku upoštevati vzgojiteljica v času postopnega uvajanja v vrtec.",
          "štiri od: podpira občutek varnosti (dotik, nasmeh, dnevni red); topel jutranji sprejem; otroka večkrat pokliče po imenu; z njim pogosteje govori; spodbuja interes za sodelovanje; ima pregled nad igralnico …", "Za štiri 2 točki, za tri 1 točka."),
        P(2, "Navedite tri najpomembnejše pravice staršev, ki jih mora vzgojiteljica upoštevati pri uvajanju otroka v vrtec.",
          "tri od: prisotnost staršev v oddelku med uvajanjem; postopno uvajanje; obvestilo o programih; sprotna izmenjava informacij; poglobljen razgovor; sodelovanje pri načrtovanju; dostopna publikacija; obveščanje o dejavnostih …", "Za tri 2 točki, za dve 1 točka."),
        P(2, "Poimenujte stopnjo razvoja navezanosti, na kateri je Pia. Oblikujte priporočilo za starše, kako oddati otroka v skupino.",
          "jasna (specifična) navezanost; npr. naj ne hitijo in se od otroka poslovijo; počakajo pri vratih, da ga prevzame vzgojiteljica; zagotovijo, da pridejo ponj po počitku; prinesejo ljubkovalno igračo …", "Vsak del 1 točka."),
    ]),
    S("Učenje vožnje s kolesom", [KUR, RAZ], "V okviru tedna mobilnosti vzgojiteljica za otroke pripravi učenje vožnje s kolesom in poganjalcem.", [
        P(2, "Navedite štiri področja dejavnosti iz Kurikula za vrtce in jim določite primerno dejavnost za učenje vožnje s kolesom in poganjalcem.",
          "štiri od: gibanje (vožnja po različnih površinah, zavijanje); jezik (poimenovanje delov kolesa); umetnost (fotografiranje); narava (opazovanje hitrosti gibanja, začetka in konca gibanja); družba (pravila, prometna varnost); "
          "matematika (prometni znaki, orientacija, merjenje razdalje) …", "Štiri z dejavnostjo 2 točki; tri z dejavnostjo ALI štiri brez 1 točka."),
        P(2, "Opišite dve značilnosti razvoja velikih (grobih) gibov pri predšolskem otroku.",
          "dve od: do 7. meseca se večina igra sede; do 2. leta usklajeno teče; pravi tek okoli 4. leta; do 4. leta veliko težav z ravnotežjem …", ""),
    ]),
]
