# Vzgoja predšolskega otroka, poklicna matura, spomladanski rok 2020 (P201-S310-1-1). Naloge RIC, rešitve po navodilih za
# ocenjevanje P201-S310-1-3; razlage so naše.
LETO, ROK = 2020, "spomladanski"
DATUM = "četrtek, 11. junij 2020"
MINUT = 100
TOCKE = (30, 40)
RIC = {
    "pola": "https://www.ric.si/mma/p201-s310-1-1/2020101314493255/?m=1602593372",
    "ocenjevanje": "https://www.ric.si/mma/p201-s310-1-3/2020101314493447/?m=1602593374",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

DEL1 = [
    M(PED, "Kdo vodi roditeljski/starševski sestanek oddelka?", ["Ravnateljica.", "Pedagoški vodja.", "Pomočnica vzgojiteljice.", "Vzgojiteljica."], "D", "Roditeljski sestanek oddelka vodi vzgojiteljica."),
    M(KUR, "Z načrtovanjem življenja in dela v vrtcu uresničujemo", ["sredstva šolske vzgoje.", "sredstva predšolske vzgoje.", "cilje predšolske vzgoje.", "cilje družinske vzgoje."], "C", "Z načrtovanjem življenja in dela v vrtcu uresničujemo cilje predšolske vzgoje, ki jih določa kurikulum."),
    M(RAZ, "Kako imenujemo težnjo majhnega otroka, ki se kaže v želji, da bi se vse vrtelo okoli njega?", ["Ranljivost.", "Egocentričnost.", "Sugestibilnost.", "Egometričnost."], "B", "Egocentričnost je težnja majhnega otroka, da vse doživlja s svojega zornega kota in v središče postavlja sebe."),
    M(RAZ, "Miselna nepovratnost pomeni, da", ["otroci niso sposobni ločiti misli od dejanj.", "otroci ne morejo narediti miselne akcije nazaj na izhodiščno stanje.",
                                          "otroci še ne razumejo, da se količina ne spremeni, če se spremeni oblika.", "otroci ne morejo razlikovati med sanjami in fizičnim svetom."], "B", "C opisuje neohranjanje količine."),
    M(PED, "Kako imenujemo vzgojni slog, ki verjame v moč kazni in preprečevanja?", ["Represivni vzgojni slog.", "Popustljivi vzgojni slog.", "Permisivni vzgojni slog.", "Demokratični vzgojni slog."], "A", "Represivni slog temelji na kaznovanju in preprečevanju, popustljivi in permisivni pa skoraj ne postavljata omejitev."),
    M(RAZ, "Razliko med tem, katere miselne probleme lahko otrok reši samostojno in katere ob pomoči odraslega, imenujemo", ["deduktivno mišljenje.", "egocentrizem.", "območje bližnjega razvoja.", "artificializem."], "C", "Pojem je uvedel Vigotski."),
    M(PED, "Kako imenujemo pedagoški proces, v katerem si oblikujemo moralne vrednote, prepričanja in stališča?", ["Vzgoja v ožjem pomenu besede.", "Vzgajanje.", "Izobraževanje.", "Vzgoja v širšem pomenu besede."], "A", "Vzgoja v ožjem pomenu je oblikovanje moralnih vrednot, prepričanj in stališč; v širšem pomenu vključuje tudi izobraževanje."),
    M(ZDR, "Previsoka zračna vlaga (70 % in več)", ["povzroča ohlajanje telesa.", "nima vpliva na telesno temperaturo.", "zmanjšuje potenje.", "preprečuje ohlajanje telesa."], "D", "Znoj z vlažne kože ne izhlapeva, zato se telo ne ohlaja."),
    M(KUR, "Program, ki ga izvaja javni vrtec in traja 4–6 ur, imenujemo", ["krajši program.", "dnevni program.", "skrajšani program.", "poldnevni program."], "D", "Poldnevni program traja 4–6 ur, dnevni 6–9 ur, krajši program pa 240–720 ur na leto."),
    K(KUR, 7, "DA ali NE? (1) Ustanoviteljica zasebnega vrtca je občina. (2) Tujke iz nosnice izvlečemo s pomočjo pincete ali podobnega pripomočka. (3) Opisovanje je ena izmed oblik učne metode razlaganja. "
      "(4) Pri prečnem raziskovanju proučujemo različne starostne skupine ob približno enakem času. (5) Otrok lahko vrtec obiskuje od enajstega meseca starosti. (6) Cefalokavdalna smer razvoja pomeni, da razvoj telesa poteka od glave proti nogam. "
      "(7) V vrtcu najpogosteje uporabljamo namerno – načrtno opazovanje.",
      "(1) NE, (2) NE, (3) DA, (4) DA, (5) DA, (6) DA, (7) NE",
      "(1) Zasebni vrtec ustanovi fizična ali pravna oseba. (2) Tujka iz nosu ne vlečemo, ker ga lahko potisnemo globlje; otrok naj ga izpiha ali gre k zdravniku. (7) Najpogostejše je priložnostno opazovanje."),
    K(RAZ, 2, "Za stopnjo ______ je značilno, da se dojenčki še ne navežejo na določeno osebo. Do najmočnejše navezanosti na eno osebo pride v stopnji ______ navezanosti.", "pred navezanostjo (nespecifične navezanosti); jasne (specifične)", ""),
    K(PED, 1, "Socializacija je ______ proces, ki sega tudi v obdobje odraslosti.", "dolgotrajen (vseživljenjski, neprekinjen)", ""),
    K(KUR, 2, "Kurikulum za vrtce je nacionalni dokument, ki je namenjen ______, ______, ______ in ______.", "vzgojiteljem, pomočnikom vzgojiteljev, ravnateljem, svetovalnim delavcem", ""),
    K(RAZ, 2, "V ______ stopnji psihoseksualnega razvoja avtorja ______ je erogena cona območje ust.", "oralni (prvi); S. Freuda", ""),
    K(ZDR, 2, "Za oblačila otrok v igralnici izberemo bombaž, ker je ta material ______ in ______.", "dva od: zračen, diha, vpija vlago, lahko pralen …", ""),
    K(ZDR, 2, "Naštejte štiri simptome, ki kažejo na dehidracijo otroka.", "štiri od: bledica, upadla koža, suhe nagubane ustnice, utrujenost, brezvoljnost …", ""),
    K(PED, 1, "Pojasnite didaktično načelo postopnosti.", "Otrok napreduje od lažjega k težjemu, od znanega k neznanemu, od bližnjega k daljnemu; poučevanje ustreza razvojni stopnji.", ""),
    K(RAZ, 1, "Pojasnite pojem razvojna kriza, ki ga E. Erikson uporabi v svoji teoriji psihosocialnega razvoja.", "Razvojna naloga, ki jo mora posameznik razrešiti v določenem obdobju; razreši jo uspešno ali neuspešno.", ""),
    K(RAZ, 1, "Opišite primer zadovoljevanja ene od čustvenih potreb otroka.",
      "npr. ljubezen (objem staršev); varnost (vzgojiteljica ga prime za roko pri prečkanju ceste); uspeh (pokaže spretnost); priznanje (pohvala truda); koristnost (dežurni pripravi mize); osamosvajanje (sam zloži brisače)", ""),
]

DEL2 = [
    S("Monika posnema sestro", [PED], "Šestletna Monika živi s starši in starejšo sestro, srednješolko. Rada se oblači kot sestra, nosi njene čevlje, riše v njene zvezke, govori kot ona in želi početi enake stvari.", [
        P(1, "Kako imenujemo opisano družino?", "tradicionalna (nuklearna) družina", ""),
        P(2, "Poimenujte in opišite dva pomembna procesa moralne vzgoje, ki ju prepoznate v opisanem primeru.",
          "identifikacija (otrok prevzame znanje, poglede, čustva in vrednote druge osebe tako močno, da postanejo del njegove osebnosti); socialno učenje (posnemanje vedenja modela)", "Vsak proces 1 točka."),
        P(2, "Navedite štiri učinke socio-kulturnih vplivov na družino in Monikin osebnostni razvoj.",
          "štiri od: znanstveno-tehnični dosežki; večja svoboda in demokratizacija; emancipacija žensk; globalna družba; več izobrazbe; nova spoznanja o razvoju; višji standard; vpliv medijev …", ""),
    ]),
    S("Jure toži", [PED, RAZ], "V skupini štiriletnikov so pogosti prepiri zaradi igrač. Jure ob vsakem prepiru steče k vzgojiteljici in pove, kaj se dogaja in kdo je kaj naredil.", [
        P(3, "Navedite tri načine, kako vzgojiteljica pomaga otrokom pri uspešnem spopadanju s socialnimi konflikti.",
          "tri od: sprejme in potrdi občutja; otroke vključi v reševanje, ne rešuje namesto njih; spodbuja čim več rešitev; po potrebi težavo pojasni; skupaj izberejo najsprejemljivejši predlog …", ""),
        P(1, "Za katero obliko obnašanja gre pri Juretu?", "tožarjenje", ""),
        P(1, "Oblikujte predlog ustreznega postopanja vzgojiteljice, da zmanjša to vedenje pri Juretu.",
          "npr. spodbudi ga, da sam razmisli o rešitvi; krepi njegovo pozitivno samopodobo; izboljšuje odnose v skupini; razloži, kdaj je obveščanje nujno (ogroženo zdravje ali varnost) …", ""),
    ]),
    S("Znaki, podobni črkam", [IGR, RAZ], "Tri- in štiriletni otroci rišejo znake, podobne črkam, in jih kombinirajo z risbo, a jih še ne povezujejo z glasovi.", [
        P(1, "Kako imenujemo opisano pojavljanje interesa za črke pri otrocih?", "porajajoča se pismenost", ""),
        P(1, "Opišite eno značilnost zgodnje pismenosti.", "ena od: pri 3–4 letih si izmišlja črke in jim daje pomen; pri petih uporablja prave črke in jih usklajuje z glasovi; pri sedmih piše fonetično; zrcalno pisanje …", ""),
        P(2, "Opišite dve aktivnosti, s katerima lahko spodbujamo razvoj pismenosti.", "dve od: pogovor z bogatim besednjakom; skupno branje s pogovorom in vprašanji o zgodbi; spodbujanje otroka k pripovedovanju …", ""),
    ]),
    S("Spomladanski travnik", [KUR, ZDR], "Vzgojiteljica zgodaj spomladi načrtuje sprehod na bližnji travnik.", [
        P(3, "Navedite pet področij dejavnosti iz Kurikula za vrtce in jim določite primerno dejavnost za obisk travnika.",
          "pet od: gibanje (hoja in tek, ovire); jezik (poimenovanje rastlin); umetnost (izštevanke, zvoki narave); narava (vreme, rastline, živo in neživo); družba (pravila, opravila na travniku); matematika (oblike, orientacija, razvrščanje) …",
          "Pet z dejavnostjo 3 točke, štiri ali tri 2, dve ALI pet brez dejavnosti 1."),
        P(2, "Katere rastline so značilne za zgodnjo pomlad? Naštejte štiri in za vsako dopišite, ali je strupena ali užitna.",
          "npr. zvonček (strupen), kronica (strupena), žafran (strupen), pasji zob (strupen), trobentica (užitna), vijolica (užitna), marjetica (užitna)", ""),
    ]),
    S("Uš pri Piji", [ZDR, KUR], "Vzgojiteljica je pri skupinskem delu opazila, da Piji po glavi leze uš.", [
        P(2, "Opišite ustrezen odziv vzgojiteljice.", "Ne razburja se in otroka ne izpostavlja; dejavnosti prilagodi, da se otroci ne stiskajo in ne stikajo glav (delo za mizo).", "Vsak del 1 točka."),
        P(2, "Zapišite štiri ukrepe, s katerimi preprečimo širjenje uši v vrtcu.",
          "štiri od: obvesti starše deklice; obvesti vse starše (oglasna deska); umakne in očisti plišaste igrače; preobleče ležalnike; umakne frizerski kotiček; pregleduje svojo glavo; otroci si ne izmenjujejo kap …", ""),
        P(2, "Navedite dve načeli uresničevanja ciljev Kurikula za vrtce, ki ju mora vzgojiteljica v tem primeru upoštevati.", "načelo sodelovanja s starši; načelo spoštovanja zasebnosti in intimnosti", ""),
    ]),
    S("Igra ku-ku", [RAZ], "Štirimesečni Miha leži na hrbtu in gleda mamin obraz, ki ga mama zakrije z dlanmi. Ko jih razpre in reče »Ku-ku!«, Miha od veselja žvrgoli.", [
        P(2, "Katero značilnost zaznavanja predmetov Miha razvija in utrjuje s pomočjo opisane igrice? Opišite to značilnost.", "stalnost (trajnost) predmeta ali osebe: razumevanje, da predmeti obstajajo, tudi ko jih ne zaznavamo", "Vsak del 1 točka."),
        P(3, "Opišite še tri značilnosti razvoja vida v prvem letu življenja.",
          "tri od: do 2. meseca slabo razlikujejo barve; raje gledajo obraze; razvije se zaznavanje globine; raje gledajo vzorčaste kot prazne slike; ostrina vida je ob rojstvu slaba …", ""),
    ]),
    S("Žana in zadrga", [RAZ, KUR], "Petletna Žana v garderobi hiti z oblačenjem, da bi ujela druge otroke. Vzgojiteljica ji pomaga z zadrgo, ki ji povzroča največ preglavic.", [
        P(1, "Poimenujte obliko gibanja, ki je prisotna pri zapenjanju zadrge.", "drobni gibi (fina motorika)", ""),
        P(2, "Oblikujte dva predloga, kako bi Žani lahko pomagali vaditi to vrsto gibanja.", "dva od: nizanje perlic, risanje z barvicami in kredami, natikanje žebljičkov, igra z gradniki …", ""),
        P(3, "S tremi koraki predstavite potek prehoda iz igralnice na igrišče.",
          "tri od: strokovni delavki skrbita, da prehod poteka mirno, brez hitenja; otroci gredo v garderobo po skupinah; starejši pomagajo mlajšim; ena delavka odide s prvo skupino na igrišče in počaka ostale …", ""),
    ]),
    S("Priprava igralnice za novo skupino", [ZDR, KUR], "Po poletnih počitnicah se vzgojiteljica pripravlja na sprejem nove skupine in začne s pregledom in urejanjem igralnice.", [
        P(2, "Na kaj mora biti vzgojiteljica pri pregledu pozorna, da bo igralnica za otroke varna? Navedite šest elementov.",
          "šest od: stabilnost in robovi stolov in miz; pritrjene visoke omare; termometer; zaščita vtičnic; stabilno ogledalo; temperatura vode; zaščita vrat; pospravljene nevarne snovi in predmeti …", "Za šest ali pet 2 točki."),
        P(2, "S štirimi primeri pojasnite, kako uredimo igralnico v vrtcu, da ustreza kriteriju stimulativnosti prostora.",
          "štiri od: tematski kotički; kotiček za umik; fleksibilen kotiček; stene odražajo vsebino dela; prostor za izdelke, ki ga urejajo otroci; pregledno urejene in dosegljive igrače …", "Za štiri ali tri 2 točki."),
    ]),
]
