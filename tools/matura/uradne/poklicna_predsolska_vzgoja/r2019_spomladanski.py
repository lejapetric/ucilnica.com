# Vzgoja predšolskega otroka, poklicna matura, spomladanski rok 2019 (P191-S310-1-1 in 1-2, 11. junij 2019). Naloge RIC, rešitve po
# navodilih za ocenjevanje P191-S310-1-3; razlage so naše. Do leta 2019 je izpit imel dve izpitni poli. Izbire A, B, C, Č so tu A–D.
LETO, ROK = 2019, "spomladanski"
DATUM = "torek, 11. junij 2019"
MINUT = (30, 60)
TOCKE = (30, 40)
RIC = {
    "pola1": "https://www.ric.si/mma/p191-s310-1-1/2019100912520609/?m=1570618326",
    "pola2": "https://www.ric.si/mma/p191-s310-1-2/2019100912520795/?m=1570618327",
    "ocenjevanje": "https://www.ric.si/mma/p191-s310-1-3/2019100912520803/?m=1570618328",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

POLA1 = [
    M(PED, "Kateri model moralne vzgoje omogoča spodbujanje otrokovih lastnih načinov dojemanja, izražanja in razmišljanja?", ["Kulturno-transmisijski model.", "Represivni model.", "Permisivni model.", "Procesno-razvojni model."], "D",
      "Procesno-razvojni model izhaja iz otrokovega lastnega razmišljanja; kulturno-transmisijski le prenaša vrednote odraslih."),
    M(KUR, "Program, ki ga izvaja javni vrtec in traja od 240 do 720 ur letno, imenujemo", ["krajši program.", "dnevni program.", "vzgojno-varstvena družina.", "poldnevni program."], "A",
      "Krajši program obsega 240–720 ur na leto; dnevni traja 6–9 ur na dan, poldnevni 4–6 ur."),
    M(KUR, "Kateri dokument daje strokovno podlago za delo v javnem vrtcu?", ["Konvencija o otrokovih pravicah.", "Zakon o vrtcih.", "Kurikulum za vrtce.", "Bela knjiga o vzgoji in izobraževanju."], "C",
      "Zakon ureja organizacijo, Kurikulum pa je strokovna podlaga za vsebino dela."),
    M(RAZ, "Osnovna čustva", ["ima otrok razvita že ob rojstvu.", "se razvijejo v prvem letu življenja.", "vključujejo čustvi ljubosumje in zavist.", "se razvijejo samo v toplem in ljubečem okolju."], "B",
      "Osnovna čustva (veselje, žalost, jeza, strah, presenečenje, gnus) se pokažejo v prvem letu; ljubosumje in zavist sta sekundarni (samozavedajoči) čustvi."),
    M(ZDR, "Kako zmanjšamo možnost širjenja črevesnih okužb (infekcij) v vrtcu?", ["V vrtcu se črevesne okužbe ne pojavljajo.", "Otroci in zaposleni si pogosteje in temeljiteje umivajo roke.", "Otroci in zaposleni si roke razkužujejo.", "Umivanje rok ne vpliva na širjenje črevesnih okužb."], "B",
      "Črevesne okužbe se širijo fekalno-oralno, zato je ključno temeljito umivanje rok z milom (nekateri povzročitelji so odporni proti razkužilom)."),
    M(PED, "S katero metodo socialnega učenja otroke usmerjamo, da kar najbolje opravijo, kar zmorejo?", ["S spodbujanjem.", "Z navajanjem.", "S seznanjanjem.", "Z grajo."], "A", "S spodbujanjem usmerjamo otroka, da po svojih zmožnostih kar najbolje opravi nalogo."),
    M(RAZ, "Če otrok doživi preveč in premočne čustvene travme, se lahko pojavijo tako imenovana", ["psihosocialna obolenja.", "psihokratska obolenja.", "psihosomatska obolenja.", "psihomatska obolenja."], "C",
      "Psihosomatska obolenja: duševne obremenitve se kažejo kot telesne težave (bolečine v trebuhu, glavobol)."),
    M(RAZ, "Pravilno zaporedje obdobij v predjezikovni stopnji razvoja govora je", ["glasovno krčenje, glasovno širjenje, bebljanje.", "bebljanje, gruljenje, vokalizacija.", "glasovno širjenje, glasovno krčenje, bebljanje.", "glasovno krčenje, bebljanje, prva beseda."], "C",
      "Dojenček najprej izgovarja mnogo glasov (širjenje), nato ohrani le glasove materinščine (krčenje), sledi bebljanje (ponavljanje zlogov)."),
    M(KUR, "V heterogenem oddelku drugega starostnega obdobja sta strokovni delavki dnevno skupaj najmanj", ["9 ur.", "6 ur.", "5 ur.", "4 ur."], "D", "V oddelku drugega starostnega obdobja morata biti strokovni delavki skupaj najmanj 4 ure na dan."),
    K(PED, 7, "DA ali NE? (1) Sklenitev prijateljstva dolgoročno prispeva k otrokovi pozitivni samopodobi. (2) Starši pri izbiri vrtca niso vezani na vrtec v občini stalnega ali začasnega prebivališča. "
      "(3) Do konca prvega leta starosti se telesna teža glede na porodno podvoji. (4) Širjenje otroških nalezljivih bolezni v vrtcu lahko preprečimo. "
      "(5) Pri represivnem vzgojnem slogu so v ospredju zahteve staršev. (6) Krajši program vodita vzgojiteljica in pomočnica vzgojiteljice. "
      "(7) Sposobnost razlikovanja med okusi je prirojena in dobro razvita že ob rojstvu.",
      "(1) DA, (2) DA, (3) NE, (4) NE, (5) DA, (6) NE, (7) DA",
      "(3) do 1. leta se teža potroji (podvoji se okrog 5. meseca). (4) širjenje lahko le zmanjšamo, ne preprečimo. (6) krajši program vodi vzgojitelj sam (pomočnik ni obvezen)."),
    K(PED, 1, "Znanost, ki se ukvarja z raziskovanjem vzgoje, imenujemo ___.", "pedagogika", ""),
    K(ZDR, 2, "Otroka, ki pride v vrtec z na novo nastalimi izpuščaji, v igralnico ___, zato ker ___.",
      "ne sprejmemo; izpuščaji so lahko znak nalezljive bolezni",
      "Npr. noric ali škrlatinke; otrok mora najprej k zdravniku."),
    K(RAZ, 2, "Presojanje na ___ stopnji moralnega razvoja temelji na izogibanju kazni oz. doseganju nagrade. Tej stopnji sledi ___.",
      "predkonvencionalni; konvencionalna stopnja",
      "Kohlberg: predkonvencionalna, konvencionalna, postkonvencionalna raven. Stopnji morata biti poimenovani."),
    K(KUR, 2, "V oddelku vrtca delata ___ in ___. V vrtcu so še drugi strokovni delavci: ___, ___ in ___.",
      "vzgojitelj(ica) in pomočnik/pomočnica vzgojitelja; ravnatelj, svetovalni delavec (psiholog, pedagog, socialni delavec, specialni pedagog), organizator prehrane oz. zdravstveno-higienskega režima",
      "Pet ali štiri pravilne rešitve 2 točki; vrstni red ni pomemben."),
    K(RAZ, 2, "Obdobje ___ operacij v spoznavnem razvoju traja od 6. do 11. leta. Za uspešno reševanje miselnih problemov si mora otrok v tem obdobju pomagati s ___.",
      "konkretnologičnih; konkretnim materialom (situacijami iz življenja)",
      "Abstraktno mišljenje brez konkretne opore pride šele v formalnologičnem obdobju (od 11. leta)."),
    K(ZDR, 2, "Zakaj se proti nekaterim otroškim boleznim cepimo? Navedite dva primera takih bolezni.",
      "Ker so v določenem odstotku smrtne (ali imajo hude zaplete). Dve od: mumps, davica, rdečke, ošpice, oslovski kašelj ...",
      "Utemeljitev in dva primera 2 točki; samo eno od tega 1 točka."),
    K(RAZ, 1, "Pojasnite pojem altruizem.", "Vedenje, katerega namen je pomagati drugim, ne da bi za to pričakovali nagrado.", ""),
    K(RAZ, 1, "S primerom opišite zadovoljevanje čustvene potrebe po koristnosti otroka.",
      "Npr. otrok sam pospravi posteljo, pomaga pri peki piškotov, pobriše posodo ali prah.",
      "Otrok dobi občutek, da je s svojim delom koristen skupnosti."),
    K(PED, 1, "Naštejte tri formalne oblike sodelovanja med starši in vrtcem.",
      "Tri od: roditeljski sestanek, pogovorna (govorilna) ura, pisna obvestila, svet staršev, svet zavoda.", ""),
]

POLA2 = [
    S("Pojem časa in prostora", [RAZ, PED], "Razumevanje pojma časa in prostora dela predšolskim otrokom kar nekaj težav. Pogosto zamenjujejo »jutri« in »včeraj«, težave pri orientaciji v prostoru pa jih spremljajo tudi v šoli.", [
        P(4, "Opišite še dve značilnosti razvoja pojma časa in dve značilnosti razvoja pojma prostora.",
          "Čas (dve od): pojem časa si oblikujejo glede na zaporedje in trajanje dogodkov; prej razumejo dele dneva kot dneve v tednu; štiriletniki ne ločijo dogodkov čez nekaj dni od tistih čez nekaj mesecev. "
          "Prostor (dve od): v prvih letih otrok izhaja iz svojega telesa; v predoperativnem obdobju že razvija zavzemanje perspektive drugega; predšolski otroci se znajo orientirati po enostavnih načrtih (npr. lego kocke).", ""),
        P(2, "Opišite dva primera dejavnosti v vrtcu, s katerima otroci razvijajo orientacijo v prostoru.",
          "Dve od: igra potres-poplava-požar (splezajo na stol, skrijejo se pod mizo); poimenujejo roko, s katero jedo ali rišejo; poimenujejo nogo, s katero brcajo žogo.", ""),
        P(1, "Poimenujte in utemeljite metodo socialnega učenja, ki naj jo uporabi vzgojiteljica, da bodo otroci usvojili razumevanje pojma časa in prostora.",
          "Navajanje (z vztrajnim ponavljanjem in zgledom; navado opravljamo samodejno) ali seznanjanje (otroku razložimo pomen pravil in zakaj je tako).", ""),
    ]),
    S("Raziskovanje telesa", [RAZ, PED], "Štiriletni otroci se v enem od kotičkov slačijo in ogledujejo intimne dele drug drugega. Vzgojiteljica jih opazi.", [
        P(1, "S tremi značilnostmi opišite ustrezen pristop/odziv vzgojiteljice v opisanem položaju.",
          "Tri od: umirjeno pristopi in jim reče, naj se oblečejo; otrok ne graja in ne kaznuje; pogovori se o delih telesa in jih pokaže na sliki; odgovarja na vprašanja strokovno; "
          "pogovori se o zasebnosti, intimi in ustreznem vedenju v javnosti.",
          "Tri ali dve rešitvi 1 točka. Radovednost o telesu je pri tej starosti normalna."),
        P(2, "Pojasnite dve značilnosti razvoja pojma spola.",
          "Dve od: med 18. mesecem in 4. letom otroci pravilno poimenujejo svoj spol; po 3.–4. letu razumejo, da se spol v življenju ne spreminja; okrog 6. leta razumejo, da se spol ne spremeni s spremembo obleke ali las; "
          "pojem spola se oblikuje tudi s podkrepljevanjem vedenja, ki velja za ustrezno.", ""),
        P(2, "Teorije socialnega učenja pravijo, da se pojem spola oblikuje z učenjem. Poimenujte dve obliki učenja, s katerima se oblikuje pojem spola in pojem spolnih vlog.",
          "Posnemanje (modelno učenje) in instrumentalno pogojevanje (pozitivno in negativno podkrepljevanje).", ""),
    ]),
    S("Pot na lutkovno predstavo", [ZDR, KUR], "Skupina pet- do šestletnikov se peš odpravlja na lutkovno predstavo v bližnji kulturni dom. Na poti morajo prečkati prometno cesto.", [
        P(3, "Opišite, kako bo vzgojiteljica s šestimi ukrepi poskrbela za varnost na poti do kulturnega doma.",
          "Predhodni ogled poti; izbor najvarnejše poti; navodila otrokom (ne tečemo, ne skačemo, ne prerivamo se); otroci v parih, držijo se za roke; hoja samo po pločniku; "
          "prečkanje na prehodu za pešce; odsevni jopiči; ustrezno spremstvo (število in razpored).",
          "Šest 3 točke, pet ali štiri 2, tri ali dve 1."),
        P(2, "Zapišite tri načela uresničevanja ciljev Kurikula za vrtce, ki jih moramo upoštevati pri načrtovanju ogleda lutkovne predstave.",
          "Tri od: multikulturalizem, razvojno-procesni pristop, sodelovanje s starši, omogočanje izbire in drugačnosti, spoštovanje zasebnosti in intimnosti, uravnoteženost, "
          "enake možnosti in upoštevanje različnosti, horizontalna povezanost, sodelovanje z okoljem.",
          "Tri 2 točki, dve 1."),
    ]),
    S("Ločevanje odpadkov", [KUR], "Otroci spoznavajo naravno okolje, sodelujejo pri ločenem zbiranju odpadkov in se pogovarjajo o posledicah kopičenja odpadkov.", [
        P(2, "Predstavite, kako poteka pravilno ločevanje odpadkov na ekološkem otoku (na katere skupine, kateri odpadki spadajo kam).",
          "Steklo (steklenice, kozarci); papir (zvezki, časopisi, revije); embalaža iz plastike in kovine (plastenke, čisti lončki jogurta, konzerve, pokrovčki); "
          "biološki odpadki (olupki, gnilo sadje, trava, kavna usedlina, listje, papirnati robčki).",
          "Štiri s primeri 2 točki; tri ali dve s primeri ali štiri brez primerov 1 točka."),
        P(3, "Navedite pet področij dejavnosti iz Kurikula za vrtce in jim določite primerno dejavnost za obravnavano temo.",
          "Pet od: gibanje (pobiranje, presipanje); jezik (poimenovanje zabojnikov in vrst odpadkov); umetnost (ustvarjanje iz odpadnega materiala); narava (ločeno zbiranje, izdelava papirja, recikliranje); "
          "družba (spoznavanje komunale in poklicev); matematika (razvrščanje po pravilu, barve, velikosti).",
          "Pet z dejavnostjo 3 točke; štiri ali tri 2; dve ali pet brez dejavnosti 1."),
    ]),
    S("Podančice", [ZDR, PED], "Tima ni v vrtec. Njegova mama sporoči vzgojiteljici, da ima podančice.", [
        P(1, "Opišite, na kaj mora biti pozorna vzgojiteljica, da bi lahko prepoznala okužbo pri drugih otrocih v skupini.",
          "Otrok je nemiren, razdražljiv, srbi ga zadnjica (praska se, zlasti med spanjem).", ""),
        P(2, "Navedite štiri ustrezne ukrepe, s katerimi bi vzgojiteljica zmanjšala možnost širjenja te okužbe.",
          "Štiri od: temeljito in pogostejše umivanje rok; higiena pri brisanju; skrb za kratke in čiste nohte; preoblačenje posteljnine; pozornost na praskanje med spanjem; obveščanje staršev.",
          "Jajčeca podančic so pod nohti in na perilu, zato se okužba širi z rok v usta."),
        P(2, "Navedite pet obveznosti (dolžnosti), ki jih morajo upoštevati starši otrok v vrtcu.",
          "Pet od: redno plačujejo program; upoštevajo poslovni čas in dnevni red; spoštujejo delo in osebje; otrok ima spremstvo staršev ali pooblaščenih oseb; odsotnost javijo do 8. ure; "
          "takoj sporočijo nalezljivo bolezen; ob poškodbi ali bolezni čim prej pridejo po otroka; opozorijo na otrokove zdravstvene posebnosti; pisno napovejo izpis; "
          "upoštevajo obvestila na oglasni deski; mlajše otroke uvajajo postopno; sporočajo spremembe svoje dosegljivosti.", ""),
    ]),
    S("Rokovo uvajanje", [PED, RAZ], "Starši so enoletnega Roka vpisali v vrtec. Dogovorijo se za postopno uvajanje, a Rok po dveh tednih še vedno vsako jutro močno joka in se oklepa staršev.", [
        P(2, "Navedite tri najpomembnejše pravice staršev, ki jih moramo upoštevati pri uvajanju otroka v vrtec.",
          "Tri od: med uvajanjem so starši po dogovoru prisotni v oddelku; postopno uvajanje; sprotna izmenjava informacij; poglobljen razgovor o otroku z vzgojiteljico in svetovalno službo; "
          "sodelovanje pri načrtovanju življenja v oddelku; dostopna publikacija vrtca; obveščanje o dejavnostih v oddelku.",
          "Tri 2 točki, dve 1."),
        P(2, "Kako imenujemo potrebo, s katero se kaže Rokova odvisnost od staršev? Navedite tri značilnosti te potrebe.",
          "Potreba po varnosti. Tri od: močno izražena pri majhnem otroku zaradi biološke nemoči; jamstvo, da ga bodo starši negovali in ne zapustili; zadovolji jo le mati, oče ali enakovredna čustveno navezana oseba; "
          "povezana je s potrebo po starševski ljubezni; otrok se počuti varnega, dokler so starši blizu; ob daljši odsotnosti staršev zapade v strah; je osnova duševnega ravnotežja v predšolskem obdobju.",
          "Ime in tri značilnosti 2 točki; ime in dve ali samo eno od tega 1 točka."),
        P(1, "Na kateri stopnji razvoja navezanosti je Rok?", "Na stopnji jasne (specifične) navezanosti (3. stopnja).",
          "Okrog 7 mesecev do 2 let: otrok je navezan na določene osebe in kaže separacijsko tesnobo."),
    ]),
    S("Konflikti pri igri", [PED, IGR], "Vzgojiteljica pri otrocih drugega starostnega obdobja opaža pogoste konflikte zaradi slabe medsebojne komunikacije pri igri.", [
        P(3, "Navedite štiri korake razreševanja konfliktov v skupini.",
          "1. poimenovanje konflikta (problema), 2. predlogi in tehtanje rešitev, 3. izbira skupnega dogovora, 4. izvajanje in preverjanje dogovora.",
          "Štirje koraki 3 točke, trije 2, dva 1; vrstni red je pomemben."),
        P(1, "Navedite eno od oblik prosocialnega vedenja, ki jo morajo otroci razviti za boljše odnose v skupini.", "Empatija ali altruizem.", ""),
    ]),
    S("Predstavitev risbe", [PED, KUR], "Šestletni otroci so narisali vsak svojo risbo jeseni. Vzgojiteljica jih spodbudi, da risbo pokažejo in z besedami predstavijo drugim.", [
        P(1, "Katero metodo vzgojno-izobraževalnega dela uporabljajo otroci ob predstavitvi svoje risbe?", "Metodo pripovedovanja (razlaganja).", ""),
        P(2, "Navedite tri oblike te učne metode in eno podrobneje opišite.",
          "Pripovedovanje (o resničnih ali izmišljenih vsebinah, doživetjih, obnova zgodb), opisovanje (lastnosti predmetov, pojavov, živali), obrazložitev (utemeljevanje, ki vodi do razumevanja pravila), "
          "pojasnitev (najzahtevnejša: sklepanje, primerjanje, vzročno-posledični odnosi).",
          "Tri oblike in opis ene 2 točki; samo tri oblike ali samo opis ene 1 točka."),
        P(1, "Kakšna je vloga odraslega pri področju umetnosti? Navedite tri primere.",
          "Tri od: upošteva razvojne značilnosti otroka; otrokovih del ne ocenjuje in ne graja; ne spodbuja shematičnih, všečnih oblik; ne hvali pretirano; ustvari bogato umetniško okolje s spodbudami; ustvarja vzdušje zaupanja.",
          "Tri ali dve rešitvi 1 točka."),
    ]),
]
