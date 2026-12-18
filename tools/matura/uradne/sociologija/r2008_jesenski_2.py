# Sociologija, splošna matura, jesenski rok 2008, 2. izpitni dan (M082-521-2). Naloge in rešitve RIC, nasveti in načrti esejev so naši.
LETO = 2008
ROK = "jesenski"
IZVEDBA = 2
STARA = True
DATUM = "29. avgust 2008"
RIC = {
    "pola1": "https://www.ric.si/mma/m082-521-2-1/2009101511514965/?m=1255600309",
    "pola2": "https://www.ric.si/mma/m082-521-2-2/2009101511521599/?m=1255600335",
    "ocenjevanje": "https://www.ric.si/mma/m082-521-2-3/2009101511523928/?m=1255600475",
}

TOCKE_NALOGE = 17.5

POLA1 = [
    N([OD], "Odklonskost in družbeni nadzor", [
        V("A", "Ne poznamo mehanizmov nadzorstva, ki ne bi »vsiljevali« ubogljivosti, poslušnosti, podredljivosti, ki ne bi prilagajali vedenja, navadno vnaprej določenim vzorcem ali pričakovanjem, in ki ne bi skušali ljudi tako ali drugače pripravljati na sprejemanje pravil tistega ali tistih z močjo …", "(Pečar, J. (1991): Neformalno nadzorstvo, Didakta, Radovljica, str. 30)", ""),
        V("B", "Uradne statistike verjetno podcenjujejo obseg kriminala belih ovratnikov in gospodarskega kriminala v mnogo večji meri, kot podcenjujejo obseg kriminalitete na splošno. Posledica tega je, da uradna statistika prikazuje kriminaliteto pretežno kot vedenje delavskega razreda. Mnoge sociološke teorije obravnavajo družbeni razred kot ključ za pojasnjevanje kriminalne deviantnosti. Glede na naravo statistik o kriminaliteti, ki lahko dajejo zavajajoč vtis o odnosu med razredom in kriminaliteto, ta sklep morda ni upravičen. Različni razredi lahko storijo različne tipe kaznivih dejanj, vendar ni mogoče z gotovostjo trditi, da so nižji razredi precej bolj nagnjeni h kriminaliteti kot višji.", "(Haralambos, M., Holborn, M. (1999): Sociologija. Teme in pogledi, DZS, Ljubljana, str. 412)", ""),
        # 1.1
        Q(1, "Kako imenujemo podredljivost, ubogljivost, sprejemanje vnaprej določenih vzorcev vedenja itd., ki jih omenja vir A?", ["Konformizem (1 točka)."], ""),
        # 1.2
        Q(2, "Zakaj smo ljudje pripravljeni sprejeti vnaprej določene vzorce vedenja, družbene norme itd.? Navedite dva razloga za to.", ["Kandidati/kandidatke lahko navedejo dva izmed naslednjih razlogov in za vsakega dobijo po 1 točko, skupaj 2 točki:", "• ponotranjenje družbenih norm v socializaciji,", "• delovanje družbenega nadzora,", "• težnja po socialni sprejetosti"], ""),
        # 1.3
        Q(2.5, "Med katerima vrstama »mehanizmov nadzorstva« razlikujemo? Navedite ju in enega od njiju natančneje predstavite s tremi značilnostmi.", ["Razlikujemo med neformalnim (0,5 točke) in formalnim (uradnim) nadzorstvom (0,5 točke).", "Kandidati/kandidatke predstavijo enega ali drugega s tremi značilnostmi. Za vsako navedeno značilnost dobijo po 0,5 točke, skupaj največ 1,5 točke."], ""),
        # 1.4
        Q(3, "Opredelite pojem »kriminal belih ovratnikov«, ki ga omenja vir B. V odgovor vključite tudi dva primera dejanj, ki jih označujemo s tem pojmom.", ["S »kriminalom belih ovratnikov« mislimo na kazniva dejanja pripadnikov višjih družbenih slojev (višjega in višjega srednjega sloja) (2 točki za ustrezno opredelitev, sicer manj), kot npr. utaja davkov, različne oblike korupcije, zloraba službenega položaja za osebne koristi itd. (po 0,5 točke za vsak naveden primer, skupaj največ 1 točka)."], ""),
        # 1.5
        Q(3, "Kratko pojasnite dva razloga za to, da dejanja, ki jih opredeljujemo kot kriminal belih ovratnikov, niso zastopana v uradnih statistikah.", ["Kandidati/kandidatke lahko pojasnijo dva izmed naslednjih razlogov:", "• Dejanja niso tako očitno opazna kakor kazniva dejanja.", "• Storilci imajo veliko družbeno moč.", "• Storilci so zaradi svojega družbenega statusa manj nadzorovani.", "• Storilci si lahko poiščejo in plačajo učinkovito pravno pomoč."], "Kandidati/kandidatke dobijo za vsak ustrezno pojasnjen razlog po 1,5 točke, skupaj največ 3 točke. Za pomanjkljivo pojasnitev dobijo ustrezno manj točk."),
        # 1.6
        Q(3, "Predstavite eno od teorij odklonske subkulture, ki kriminaliteto povezujejo z nizkim družbenim položajem.", ["Kandidati/kandidatke lahko predstavijo Cohenovo teorijo statusne frustracije ali W. B. Millerjevo teorijo ali teorijo »zločinske« subkulture. Za pravilno predstavitev ene od teorij dobijo 3 točke, sicer ustrezno manj."], ""),
        # 1.7
        Q(3, "Zakaj ni mogoče »z gotovostjo trditi, da so nižji razredi precej bolj nagnjeni h kriminaliteti kot višji«? (Vir B) Predstavite dva argumenta iz tistih socioloških teorij, ki dvomijo o večji kriminalnosti nižjih slojev.", ["Kandidati/kandidatke predstavijo dva argumenta (iz teorije etiketiranja ali konfliktne teorije), npr.:", "• Pripadniki nižjih družbenih slojev in sploh skupine z manjšo družbeno močjo so bolj izpostavljeni označevanju, da so odklonski.", "• Pripadniki nižjih družbenih slojev so bolj nadzorovani in zato tudi večkrat odkriti pri kaznivih dejanjih.", "• Zakon je formalno res enak za vse, vendar se uporablja selektivno …", "• Pri oblikovanju zakonov imajo večji vpliv posamezniki in skupine z večjo družbeno močjo.", "• Itd."], "Kandidati/kandidatke dobijo za vsak ustrezno predstavljen argument po 1,5 točke, skupaj največ 3 točke oziroma ustrezno manj za pomanjkljivo predstavljena argumenta."),
    ]),
    N([DN], "Spol in spolna razlika", [
        V("A", "Eden od vplivnejših dejavnikov na žensko zaposlovanje je vtis moških, da zaposlene ženske zapostavljajo svoje poklicno delo zaradi skrbi za otroke. Ena od britanskih študij je raziskovala poglede menedžerjev, ki so vodili razgovore s kandidati za strokovna delovna mesta v zdravstvenih službah. Ugotovljeno je bilo, da so kandidatkam vedno zastavljali vprašanje, ali imajo, oziroma ali nameravajo imeti otroke, medtem ko istega vprašanja nikoli niso zastavljali kandidatom. Menedžerji so pojasnjevali svoje ravnanje predvsem z naslednjima argumentoma: s pričakovanjem, da bodo ženske pogosteje potrebovale dopust zaradi svojih otrok in da se jim bodo veliko posvečale na račun svoje kariere.", "(Giddens, A. (1993): Sociology, Polity Press, Cambridge, str. 177)", ""),
        V("B", "Večina ženskega dela je bila in je še vedno povezana z domom. Poučevanje, negovanje, tovarniško delo za proizvodnjo domačih proizvodov in prodaja na drobno so zaposlitve večine žensk v industrijsko razvitih deželah. Vzpon poklicev z »belimi ovratniki« je na seznam ženskih poklicev dodal manj pomembno pisarniško in tajniško delo. Četudi pisarniško delo ni domače opravilo, pa ima druge lastnosti, zaradi katerih ga je mogoče zlahka prilagoditi zaposlitveni vlogi ženske.", "(Oakley, A. (2000): Gospodinja, Založba /*cf, Ljubljana, str. 88)", ""),
        V("C", "", "", "V uradni poli je ob tem viru graf ali preglednica s podatki; poglej ga v izvirni poli (povezava zgoraj)."),
        # 2.1
        Q(2, "Opredelite pojem seksizma.", ["Seksizem je ideologija in praksa spolne diskriminacije, gre za pojmovanje, da je en spol (moški) več vreden od drugega (ženskega) (2 točki)."], ""),
        # 2.2
        Q(3, "Kako se seksizem kaže na trgu delovne sile? Opišite in pojasnite dva vidika. (Vir A)", ["Na trgu delovne sile se seksizem kaže kot:", "• ohranjanje vertikalne in horizontalne segregacije,", "• različno vrednotenje dela glede na spol,", "• feminizacija nekaterih poklicev,", "• pogosta zaposlitev žensk za nepoln delovni čas"], "Kandidati/kandidatke dobijo za ustrezno navedbo in pojasnitev enega vidika 1,5 točke, skupaj največ 3 točke."),
        # 2.3
        Q(1, "Poleg seksizma v splošnem pomenu se pojavlja tudi institucionalni seksizem. Pojasnite pojem.", ["O institucionalnem seksizmu govorimo, ko se segregacija spolov in različna plačila enakega dela glede na spol ohranjajo s podporo institucij. (1 točka)"], ""),
        # 2.4
        Q(2, "Kako sociologinja A. Oakley imenuje prenos tradicionalnih značilnosti družinskih in gospodinjskih vlog v poklicno delo žensk? (Vir B)", ["Domestifikacija (ali domestikacija) žensk (2 točki)."], "Kandidati/kandidatke dobijo 1 točko, če pojav smiselno opišejo."),
        # 2.5
        Q(2, "Kako se ta pojav ohranja v družini?", ["Domestifikacija žensk v družini pomeni, da je njihova vloga v družini razumljena kot naravna in sama po sebi umevna; ženska rodi otroke, skrbi za otroke in gospodinjstvo (skrb za družino je osrednja vloga žensk). Spolne vloge v družini so diferencirane. (2 točki)"], ""),
        # 2.6
        Q(2.5, "Preglejte podatke o zaposlitvi spolov v Sloveniji v viru C, ugotovite, katere tri panoge so najbolj feminizirane, in pojasnite, zakaj.", ["Iz preglednice je razvidno, da so najbolj feminizirane panoge: zdravstvo, izobraževanje in gostinstvo (1,5 točke). V teh dejavnostih gre za tako imenovano podaljšano družinsko vlogo žensk v poklicni sferi (1 točka)."], ""),
        # 2.7
        Q(1, "Katera oblika segregacije spolov je razvidna iz preglednice v viru C?", ["Iz preglednice je razvidna horizontalna segregacija spolov (1 točka)."], "Kandidati/kandidatke dobijo 0,5 točke, če napišejo, da gre za segregacijo na moške in ženske poklice."),
        # 2.8
        Q(4, "Kako Talcott Parsons razlaga delitev moških in ženskih vlog v družini in kako takšno delitev utemeljuje?", ["Moške vloge so v Parsonsovi razlagi razumljene kot instrumentalne, moški je hranitelj družine (1,5 točke), ženske vloge so ekspresivne (čustvene, skrb za družino) (1,5 točke). Parsons meni, da je taka delitev vlog nujna, ker se spola z njo dopolnjujeta in ustvarjata solidarnost v družini (1 točka)."], ""),
    ]),
    N([RE], "Religija", [
        V("A", "Leta 2000 se v primerjavi s prejšnjimi leti več mladih deklarira za vernike, toda iz odgovora na naslednje vprašanje (o obiskovanju verskih obredov – op. a.) je razvidno, da gre za bolj ohlapne vernike. Delež rednih in pogostih obiskovalcev namreč upada, narašča pa delež občasnih obiskovalcev.", "(Ule, M., et al. (2002): Mladina 2000, Aristej, Maribor, str. 59)", ""),
        V("B", "Durkheim poudarja pomembnost kolektivnega čaščenja. Družbena skupina se zbere na religioznih ritualih, ki so polni dramatike in spoštovanja. Njeni člani tako skupaj izražajo svojo vero v skupne vrednote in prepričanja. V tej zelo nabiti atmosferi kolektivnega oboževanja se krepi integracija družbe. Pripadniki družbe izražajo, sporočajo in izkušajo moralne vezi, ki jih povezujejo.", "(Haralambos, M., Holborn, M. (1999): Sociologija, Teme in pogledi, DZS, Ljubljana, str. 455)", ""),
        V("C", "Tako »za versko organizacijo velja, da izrazito gibanje v smeri ne-nadnaravnega pomeni krenitev po poti propadanja«. Če se to dogodi, se ljudje obrnejo k drugačnim verskim organizacijam, še posebno k novim sektam in kultom, ki bolj poudarjajo nadnaravno.", "(Haralambos, M., Holborn, M. (1999): Sociologija, Teme in pogledi, DZS, Ljubljana, str. 463)", ""),
        # 3.1
        Q(2, "Imenujte in opredelite proces, s katerim se v sociologiji razlaga upad udeležbe pri cerkvenih obredih v modernih družbah. (Vir A)", ["Gre za pojav sekularizacije (ali laizacije) (1 točka), pri katerem posvetni način življenja prevlada nad religijskim (ali: zmanjša se vloga religije in religioznih organizacij v družbenem življenju) (1 točka)."], ""),
        # 3.2
        Q(2, "Za moderne družbe so značilna tudi nova religijska gibanja. Pojasnite njihov odnos do verskih tradicij (krščanstva, hinduizma itd.).", ["Nova religijska gibanja pogosto izhajajo iz verskih tradicij, vendar je novost v tem, da izbirajo, predelujejo in kombinirajo različne verske tradicije. Nekatere pa se ne opirajo na prejšnje tradicije. (2 točki za celovit odgovor, sicer ustrezno manj)"], ""),
        # 3.3
        Q(1, "Pojasnite pojem religijski (verski) pluralizem.", ["Religijski (verski) pluralizem pomeni soobstoj različnih religij v družbi. (1 točka)"], ""),
        # 3.4
        Q(3, "Katero družbeno funkcijo religije prepoznate v viru B? Navedite jo in pojasnite v skladu s funkcionalističnimi izhodišči.", ["Vir govori o integracijski (povezovalni) funkciji religije (1 točka). V skladu s funkcionalistično teorijo naj bi religija takšno vlogo opravljala zato, ker ima enoten sistem vrednot, krepi skupne družbene vrednote in norme ter vzpodbuja družbeno solidarnost. (2 točki za ustrezno razlago, sicer manj)"], ""),
        # 3.5
        Q(2, "Kratko pojasnite, zakaj nekateri sociologi dvomijo o funkcionalistični razlagi funkcije religije, ki ste jo prepoznali v viru B.", ["Ti sociologi dokazujejo, da neka konkretna religija ne more delovati integracijsko v modernih multikulturalnih družbah (1 točka); religije lahko v modernih družbah delujejo celo razdiralno, dezintegrativno (1 točka)."], ""),
        # 3.6
        Q(3.5, "Naštejte še tri funkcije religij in eno kratko pojasnite.", ["Kandidati/kandidatke navedejo tri izmed naslednjih funkcij: kompenzacijsko, legitimacijsko, socialno- nadzorno (etična), osmišljevalno. Za pravilno navedbo posamezne funkcije dobijo po 0,5 točke (skupaj največ 1,5 točke), za ustrezno razlago ene pa še 2 točki (za nepopolno predstavitev dobijo ustrezno manj)."], ""),
        # 3.7
        Q(3, "Navedite religijski organizaciji, ki ju omenja vir C, in eno pojasnite z dvema značilnostma.", ["V viru C sta omenjena kult (0,5 točke) in sekta (0,5 točke). Za pravilno pojasnitev dveh značilnosti (kulta ali sekte) dobijo kandidati/kandidatke še 2 točki, sicer ustrezno manj."], ""),
        # 3.8
        Q(1, "Katera tipa religijskih organizacij, poleg omenjenih v viru C, še poznamo?", ["Cerkev (0,5 točke), denominacija (0,5 točke)."], ""),
    ]),
    N([DP], "Delo in prosti čas", [
        V("A", "Delo proletarcev je z razširjanjem strojev in z delitvijo dela izgubilo sleherno samostojnost in s tem ves mik za delavca. Le-ta postane zgolj pritiklina stroja, od njega se zahteva le najenostavnejši, najbolj enolični, najlaže priučljiv prijem.", "(Marx, K., Engels, F. (1971): Izbrana dela (Drugi zvezek), Cankarjeva založba, Ljubljana, str. 596)", ""),
        V("B", "V tem stoletju so bili strokovni poklici oziroma profesije eno najhitreje rastočih področij zaposlitvene strukture. Po Cuyu Routhu je delež profesij narasel od 4,05 odstotka zaposlenega prebivalstva leta 1911 na 20,1 odstotka leta 1985. Podoben trend je očiten v vseh zahodnih industrijskih kapitalističnih družbah.", "(Haralambos, M., Holborn, M. (1999): Sociologija. Teme in pogledi. DZS, Ljubljana, str. 66)", ""),
        # 4.1
        Q(3, "V razpravah o industrijski organizaciji dela se pogosto uporabljata pojma taylorizem in fordizem. Ob upoštevanju vira A pojasnite vsebino teh pojmov.", ["Taylorizem: znanstvena organizacija dela, stroga in natančna razdelitev delovnih operacij (tehnična delitev dela), ločenost izvajanja, načrtovanja in nadzora itd. (2 točki). Fordizem: taylorizem dopolnjen s tekočim trakom, množična proizvodnja standardnih izdelkov (1 točka)."], ""),
        # 4.2
        Q(2, "Organizacija dela, pri kateri je delavec »zgolj pritiklina stroja«, ima mnoge negativne posledice. Kako se poskušajo v sodobnih industrijskih organizacijah izogniti tem negativnim posledicam?", ["Obogatitev delovnih nalog (povezovanje več delovnih opravil in skrb za kakovost); oblikovanje majhnih delovnih skupin, rotacija na delovnih mestih itd. (za 2 točki zadostujeta dve navedbi)."], ""),
        # 4.3
        Q(2, "Nekateri sociologi menijo, da se z uvajanjem avtomatizacije in informacijske tehnologije v proizvodnjo temeljito izboljšujejo razmere za delo, drugi pa to stališče kritizirajo kot »mit tehnološke spremembe«. Pojasnite, kako kritiki dokazujejo, da nove tehnologije ne prispevajo k obogatitvi človekovega dela.", ["Tudi nova tehnologija zahteva veliko rutinskega dela, ustvarjalno delo je omejeno na maloštevilne delavce ali: obe tehnologiji povzročata bifurkacijo delovne sile oziroma polarizacijo v poklicni strukturi."], "Kandidati/kandidatke dobijo za ustrezno razlago 2 točki, sicer manj."),
        # 4.4
        Q(3, "Karl Marx je bil prepričan, da organizacija dela, ki je opisana v viru A, vodi v odtujitev od dela. Pojasnite vsebino Marxove ideje o odtujenem delu.", ["Marxova ideja odtujenega dela vključuje naslednje vsebinske »elemente«:", "• gre za delo zaradi preživetja, brez odločanja o proizvodih dela, brez zadovoljstva z delom (1 točka);", "• delo je v kapitalistični družbi blago, odvisno od ponudbe in povpraševanja (1 točka);", "• izkoriščanje delavcev po lastnikih proizvajalnih sredstev ali odtujitev od proizvodov dela (1 točka)."], ""),
        # 4.5
        Q(3, "Pojasnite dve razliki med poklicem in profesijo. (Vir B)", ["Kandidati/kandidatke lahko pojasnijo dve izmed naslednjih razlik:", "• rutina in izkustvo pri poklicih nasproti sistematični teoriji pri profesijah;", "• avtoriteta strokovne sodbe pri profesijah;", "• razlike v (javnem) ugledu;", "• omejen dostop do profesij v primerjavi s poklici;", "• profesionalna etika pri profesijah"], "Kandidati/kandidatke dobijo za ustrezno pojasnitev ene razlike 1,5 točke, skupaj največ 3 točke."),
        # 4.6
        Q(2, "Ob upoštevanju vira B pojasnite dva vzroka naraščanja deleža profesij v strukturi zaposlenih v 20. stoletju.", ["Kandidati/kandidatke lahko pojasnijo dva izmed naslednjih vzrokov:", "• naraščajoče potrebe po specializiranem znanju;", "• zapletenost opravil pri menjavi blaga in storitev;", "• rast države blaginje in državne uprave;", "• blaginja, ki omogoča plačevanje profesionalnih storitev"], "Kandidati/kandidatke dobijo za ustrezno pojasnitev enega vzroka 1 točko, skupaj 2 točki."),
        # 4.7
        Q(2.5, "Mnogi raziskovalci razlikujejo med primarnim in sekundarnim trgom delovne sile. Na katerem od teh dveh trgov v glavnem iščejo zaposlitev profesionalci? Pojasnite svoj odgovor.", ["Profesionalci se praviloma zaposlujejo na primarnem trgu delovne sile (1 točka).", "Za ta trg delovne sile je značilna varnost zaposlitve, možnost napredovanja, dober zaslužek, možnost dodatnega izobraževanja itd. (1,5 točke)."], ""),
    ]),
]

ESEJI = [
    E([DN], "Pojasnite proces etnične stratifikacije in razpravljajte o možnih posledicah tega pojava.",
      ["Kandidati/kandidatke za najvišje možno število točk (18–20) v odgovoru:", "• predstavijo etnično stratifikacijo kot posledico vrednotenja etnične pripadnosti posameznika v konkretni družbi,", "• opredelijo etnične manjšine kot ene izmed socialnih manjšin,", "• razpravljajo o posledicah, ki jih občutijo pripadniki etničnih manjšin (praviloma nižji družbeni status, otežen dostop do družbenih dobrin in storitev, posledično oblikovanje subkultur, fizična in socialna izoliranost, etnična distanca, etnična segregacija itd.)."]),
    E([DN], "Predstavite različne opredelitve revščine ter razpravljajte o obsegu in vzrokih revščine v sodobnih družbah.\n(V odgovor vključite tudi katero od socioloških teorij revščine.)",
      ["Kandidati/kandidatke za najvišje število točk (18–20) v odgovor vključijo:", "• predstavitev konceptov revščine (absolutna, relativna, lahko tudi subjektivna revščina),", "• razpravo o obsegu in vzrokih revščine v sodobnih družbah (povezanost z gospodarsko razvitostjo in socialno politiko države, opredelitev okoliščin, ki pomenijo večje tveganje za revščino, na primer brezposelnost, opravljanje fizičnih, slabo plačanih del, nizka stopnja izobrazbe itd.),", "• smiselno povezavo s katero od socioloških teorij (npr. teorijo subkulture revščine, konfliktno razlago revščine kot sestavine kapitalističnga sistema itd.)."]),
    E([IZ], "Analizirajte demografske spremembe v razvitih evropskih družbah in družbah »tretjega« sveta.\n(Predstavite demografske dejavnike, opišite značilnosti in dinamiko demografskih sprememb v obeh tipih družb od 19. stoletja dalje ter pojasnite vzroke in posledice različnih potekov demografskih sprememb.)",
      ["Kandidati/kandidatke za najvišje število točk (18–20) v odgovor vključijo:", "• predstavitev glavnih demografskih dejavnikov (rodnost, smrtnost, naravni prirastek),", "• opis značilnosti in dinamike demografskih sprememb v evropskih družbah,", "• opis značilnosti in dinamike demografskih sprememb v družbah »tretjega« sveta,", "• pojasnjevanje vzrokov za razlike med obema deloma sveta,", "• prikaz posledic različnih potekov demografskih sprememb v obravnavanih delih sveta."]),
    E([OS], "Ali je demokracija (vlada ljudstva) le videz?\n(Opredelite pojem oblasti, opišite značilnosti demokratičnih političnih sistemov in razpravljajte o dveh nasprotujočih si razlagah porazdelitve oblasti v sodobnih demokratičnih državah.)",
      ["Kandidati/kandidatke za najvišje število točk (18–20) v odgovor vključijo:", "• opredelitev oblasti kot legitimne moči,", "• predstavitev temeljnih značilnosti demokracije kot političnega sistema (oblast je izvoljena in zamenljiva, politične pravice državljanov, raznolikost družbenih interesov, demokratična politična participacija),", "• predstavitev in razpravo o dveh teorijah porazdelitve oblasti v sodobnih demokratičnih državah (elitistično in pluralistično)."]),
    E([DR], "Razpravljajte o družini kot dejavniku socializacije v predmodernih in modernih družbah.",
      ["Kandidati/kandidatke za najvišje število točk (18–20) v odgovor vključijo:", "• opredelitev socializacije in pomen družine v tem procesu,", "• predstavitev značilnosti socializacije v okviru družine (način in vsebina učenja, pomen čustev, pomen kulturnega kapitala, ki ga otrok pridobi v okviru družine itd.),", "• opredelitev razlike med predmodernimi in modernimi družbami: za moderne družbe je npr. značilna pluralnost oblik družinskega življenja, kar vpliva na večjo raznolikost socializacijskih procesov kakor v predmodernih družbah,", "• ugotovitev, da je v modernih družbah družina eden od mnogih dejavnikov socializacije, da njeni vplivi pogosto niso usklajeni z drugimi dejavniki socializacije."]),
]

RAZ1 = {
    "1.1": "Odgovor poišči v viru, a ga zapiši s svojimi besedami in s sociološkimi pojmi.",
    "1.2": "Možnih je več pravilnih odgovorov (v rešitvi jih je 3); zadošča, da zapišeš 2 od njih ali drug smiseln odgovor iz iste vsebine. Dovolj je jedrnata navedba, daljša razlaga ni potrebna.",
    "1.3": "Dovolj je jedrnata navedba, daljša razlaga ni potrebna.",
    "1.4": "Odgovor poišči v viru, a ga zapiši s svojimi besedami in s sociološkimi pojmi. Zapiši definicijo: kaj pojem pomeni in katere so njegove bistvene značilnosti. Vprašanje je vredno 3 točke, zato mora odgovor vsebovati več ločenih, jasno izraženih misli.",
    "1.5": "Možnih je več pravilnih odgovorov (v rešitvi jih je 4); zadošča, da zapišeš 2 od njih ali drug smiseln odgovor iz iste vsebine.",
    "1.6": "Predstavi glavne značilnosti in jih poveži v celoto. Vprašanje je vredno 3 točke, zato mora odgovor vsebovati več ločenih, jasno izraženih misli.",
    "1.7": "Za vse točke mora odgovor zajeti vse dele rešitve. Odgovor poišči v viru, a ga zapiši s svojimi besedami in s sociološkimi pojmi. Predstavi glavne značilnosti in jih poveži v celoto. Vprašanje je vredno 3 točke, zato mora odgovor vsebovati več ločenih, jasno izraženih misli.",
    "2.1": "Zapiši definicijo: kaj pojem pomeni in katere so njegove bistvene značilnosti.",
    "2.2": "Za vse točke mora odgovor zajeti vse dele rešitve. Odgovor poišči v viru, a ga zapiši s svojimi besedami in s sociološkimi pojmi. Opiši glavne značilnosti, tako da je iz odgovora razvidno, da pojav razumeš. Vprašanje je vredno 3 točke, zato mora odgovor vsebovati več ločenih, jasno izraženih misli.",
    "2.3": "Vsak navedeni element tudi pojasni: zakaj velja oziroma kako deluje. Samo naštevanje ne prinese vseh točk.",
    "2.4": "Odgovor poišči v viru, a ga zapiši s svojimi besedami in s sociološkimi pojmi.",
    "2.5": "Odgovori kratko in natančno, s sociološkim pojmom iz rešitve.",
    "2.6": "Odgovor poišči v viru, a ga zapiši s svojimi besedami in s sociološkimi pojmi.",
    "2.7": "Odgovor poišči v viru, a ga zapiši s svojimi besedami in s sociološkimi pojmi.",
    "2.8": "Vprašanje je vredno 4 točke, zato mora odgovor vsebovati več ločenih, jasno izraženih misli.",
    "3.1": "Odgovor poišči v viru, a ga zapiši s svojimi besedami in s sociološkimi pojmi.",
    "3.2": "Vsak navedeni element tudi pojasni: zakaj velja oziroma kako deluje. Samo naštevanje ne prinese vseh točk.",
    "3.3": "Vsak navedeni element tudi pojasni: zakaj velja oziroma kako deluje. Samo naštevanje ne prinese vseh točk.",
    "3.4": "Odgovor poišči v viru, a ga zapiši s svojimi besedami in s sociološkimi pojmi. Dovolj je jedrnata navedba, daljša razlaga ni potrebna. Vprašanje je vredno 3 točke, zato mora odgovor vsebovati več ločenih, jasno izraženih misli.",
    "3.5": "Odgovor poišči v viru, a ga zapiši s svojimi besedami in s sociološkimi pojmi.",
    "3.6": "Dovolj je jedrnata navedba, daljša razlaga ni potrebna. Vprašanje je vredno 3,5 točke, zato mora odgovor vsebovati več ločenih, jasno izraženih misli.",
    "3.7": "Odgovor poišči v viru, a ga zapiši s svojimi besedami in s sociološkimi pojmi. Dovolj je jedrnata navedba, daljša razlaga ni potrebna. Vprašanje je vredno 3 točke, zato mora odgovor vsebovati več ločenih, jasno izraženih misli.",
    "3.8": "Odgovor poišči v viru, a ga zapiši s svojimi besedami in s sociološkimi pojmi.",
    "4.1": "Odgovor poišči v viru, a ga zapiši s svojimi besedami in s sociološkimi pojmi. Vprašanje je vredno 3 točke, zato mora odgovor vsebovati več ločenih, jasno izraženih misli.",
    "4.2": "Odgovori kratko in natančno, s sociološkim pojmom iz rešitve.",
    "4.3": "Vsak navedeni element tudi pojasni: zakaj velja oziroma kako deluje. Samo naštevanje ne prinese vseh točk.",
    "4.4": "Za vse točke mora odgovor zajeti vse dele rešitve. Odgovor poišči v viru, a ga zapiši s svojimi besedami in s sociološkimi pojmi. Vsak navedeni element tudi pojasni: zakaj velja oziroma kako deluje. Samo naštevanje ne prinese vseh točk. Vprašanje je vredno 3 točke, zato mora odgovor vsebovati več ločenih, jasno izraženih misli.",
    "4.5": "Možnih je več pravilnih odgovorov (v rešitvi jih je 5); zadošča, da zapišeš 2 od njih ali drug smiseln odgovor iz iste vsebine. Odgovor poišči v viru, a ga zapiši s svojimi besedami in s sociološkimi pojmi. Vsak navedeni element tudi pojasni: zakaj velja oziroma kako deluje. Samo naštevanje ne prinese vseh točk.",
    "4.6": "Možnih je več pravilnih odgovorov (v rešitvi jih je 4); zadošča, da zapišeš 2 od njih ali drug smiseln odgovor iz iste vsebine. Odgovor poišči v viru, a ga zapiši s svojimi besedami in s sociološkimi pojmi.",
    "4.7": "Vsak navedeni element tudi pojasni: zakaj velja oziroma kako deluje. Samo naštevanje ne prinese vseh točk.",
}

RAZE = {
    1: ["Predstavi etnično stratifikacijo kot posledico vrednotenja etnične pripadnosti posameznika v konkretni družbi.", "Opredeli etnične manjšine kot ene izmed socialnih manjšin.", "Razpravljaj o posledicah, ki jih občutijo pripadniki etničnih manjšin (praviloma nižji družbeni status, otežen dostop do družbenih dobrin in storitev, posledično oblikovanje subkultur, fizična in socialna izoliranost, etnična distanca, etnična segregacija itd.).", "V sklepu povzemi bistvo in dodaj svojo argumentirano presojo; uporabljaj sociološke pojme."],
    2: ["Predstavitev konceptov revščine (absolutna, relativna, lahko tudi subjektivna revščina)", "Vključi razpravo o obsegu in vzrokih revščine v sodobnih družbah (povezanost z gospodarsko razvitostjo in socialno politiko države, opredelitev okoliščin, ki pomenijo večje tveganje za revščino, na primer brezposelnost, opravljanje fizičnih, slabo plačanih del, nizka stopnja izobrazbe itd.)", "Vključi smiselno povezavo s katero od socioloških teorij (npr. teorijo subkulture revščine, konfliktno razlago revščine kot sestavine kapitalističnga sistema itd.).", "V sklepu povzemi bistvo in dodaj svojo argumentirano presojo; uporabljaj sociološke pojme."],
    3: ["Vključi predstavitev glavnih demografskih dejavnikov (rodnost, smrtnost, naravni prirastek)", "Vključi opis značilnosti in dinamike demografskih sprememb v evropskih družbah.", "Vključi opis značilnosti in dinamike demografskih sprememb v družbah »tretjega« sveta.", "Vključi pojasnjevanje vzrokov za razlike med obema deloma sveta.", "Vključi prikaz posledic različnih potekov demografskih sprememb v obravnavanih delih sveta.", "V sklepu povzemi bistvo in dodaj svojo argumentirano presojo; uporabljaj sociološke pojme."],
    4: ["Vključi opredelitev oblasti kot legitimne moči.", "Predstavitev temeljnih značilnosti demokracije kot političnega sistema (oblast je izvoljena in zamenljiva, politične pravice državljanov, raznolikost družbenih interesov, demokratična politična participacija)", "Vključi predstavitev in razpravo o dveh teorijah porazdelitve oblasti v sodobnih demokratičnih državah (elitistično in pluralistično).", "V sklepu povzemi bistvo in dodaj svojo argumentirano presojo; uporabljaj sociološke pojme."],
    5: ["Vključi opredelitev socializacije in pomen družine v tem procesu.", "Vključi predstavitev značilnosti socializacije v okviru družine (način in vsebina učenja, pomen čustev, pomen kulturnega kapitala, ki ga otrok pridobi v okviru družine itd.)", "Opredelitev razlike med predmodernimi in modernimi družbami: za moderne družbe je npr. značilna pluralnost oblik družinskega življenja, kar vpliva na večjo raznolikost socializacijskih procesov kakor v predmodernih družbah.", "Ugotovitev, da je v modernih družbah družina eden od mnogih dejavnikov socializacije, da njeni vplivi pogosto niso usklajeni z drugimi dejavniki socializacije.", "V sklepu povzemi bistvo in dodaj svojo argumentirano presojo; uporabljaj sociološke pojme."],
}
