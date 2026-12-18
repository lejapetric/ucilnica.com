# Vzgoja predšolskega otroka, poklicna matura, spomladanski rok 2017 (P171-S310-1-1 in 1-2, 7. junij 2017). Naloge RIC, rešitve po
# navodilih za ocenjevanje P171-S310-1-3; razlage so naše. Do leta 2019 je izpit imel dve izpitni poli. Izbire A, B, C, Č so tu A–D.
LETO, ROK = 2017, "spomladanski"
DATUM = "sreda, 7. junij 2017"
MINUT = (30, 60)
TOCKE = (30, 40)
RIC = {
    "pola1": "https://www.ric.si/mma/p171-s310-1-1/2017101013135427/?m=1507634029",
    "pola2": "https://www.ric.si/mma/p171-s310-1-2/2017101013135596/?m=1507634030",
    "ocenjevanje": "https://www.ric.si/mma/p171-s310-1-3/2017101013135675/?m=1507634031",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

POLA1 = [
    M(PED, "Kdo vodi roditeljski sestanek oddelka?", ["Ravnateljica.", "Pedagoška vodja.", "Vzgojiteljica.", "Pomočnica vzgojiteljice."], "C", "Roditeljski sestanek oddelka vodi vzgojiteljica, ki je za oddelek odgovorna."),
    M(ZDR, "Simptomi okužbe z rotavirusom so", ["glavobol, izcedek iz nosu in boleče grlo.", "bolečine v trebuhu, bruhanje in driska.", "drobni rdeči izpuščaji, povišana telesna temperatura in glavobol.", "pogosto solzenje, vnete in srbeče oči."], "B",
      "Rotavirus je najpogostejši povzročitelj črevesnih okužb pri majhnih otrocih."),
    M(PED, "Kako imenujemo motivacijo, pri kateri težnja po učenju prihaja iz otroka samega?", ["Notranja motivacija.", "Negativna motivacija.", "Natančna motivacija.", "Zunanja motivacija."], "A", "Notranja (intrinzična) motivacija izvira iz otroka samega (radovednost, veselje); zunanja izhaja iz nagrad ali pohval."),
    M(RAZ, "Kateri od novorojenčkovih refleksov ne izgine v nekaj mesecih?", ["Refleks Babinskega.", "Objemalni refleks.", "Refleks kihanja.", "Prijemalni refleks."], "C",
      "Kihanje je zaščitni refleks, ki ostane vse življenje; primitivni refleksi (Babinski, Moro, prijemalni) izginejo."),
    M(PED, "Kadar vzgojitelj dela le z enim otrokom, to učno obliko imenujemo", ["enojna učna oblika.", "individualna učna oblika.", "indiferentna učna oblika.", "delo v dvojicah."], "B", "Individualna učna oblika pomeni delo z enim samim otrokom."),
    M(PED, "Za kateri model moralne vzgoje je značilno discipliniranje otrok?", ["Kulturno-transmisijski model moralne vzgoje.", "Permanentni model moralne vzgoje.", "Permisivni model moralne vzgoje.", "Procesno-razvojni model moralne vzgoje."], "A",
      "Kulturno-transmisijski model prenaša pravila odraslih, ki se o njih ne razpravlja."),
    M(RAZ, "Erik Erikson se je ukvarjal", ["s psihoseksualnim razvojem.", "s psihosocialnim razvojem.", "z moralnim razvojem.", "s spoznavnim razvojem."], "B", "Psihoseksualni razvoj = Freud, moralni = Kohlberg, spoznavni = Piaget."),
    M(PED, "Kako imenujemo sprotno pripravo vzgojitelja, ki je namenjena posamezni temi oz. načrtovani dejavnosti?", ["Mezo nivo načrtovanja.", "Mikro nivo načrtovanja.", "Makro nivo načrtovanja.", "Nano nivo načrtovanja."], "B",
      "Makro = letni delovni načrt, mezo = tematski sklop, mikro = posamezna dejavnost."),
    M(KUR, "Področja dejavnosti po Kurikulumu v vrtcu so", ["vzgoja, jezik, umetnost, družba, narava in matematika.", "gibanje, jezik, glasba, družba, narava in matematika.", "gibanje, jezik, umetnost, okolje, narava in matematika.", "gibanje, jezik, umetnost, družba, narava in matematika."], "D", "Kurikulum za vrtce določa šest področij: gibanje, jezik, umetnost, družba, narava in matematika."),
    K(KUR, 7, "DA ali NE? (1) Dnevni program v vrtcu traja od 6 do 10 ur. (2) Krožne reakcije imenujemo zgodnja obdobja v razvoju otrokovega mišljenja. "
      "(3) Pincetni prijem se običajno dokončno razvije okrog četrtega leta starosti. (4) Pri vzgojnem delu moramo biti strpni, saj se otroci med seboj razlikujejo. "
      "(5) Vsi otroci morajo v vrtcu med počitkom spati. (6) Lutka pomaga otroku pri pridobivanju negativne samopodobe. (7) V kombiniranem oddelku mora biti najmanj 7 otrok prvega starostnega obdobja.",
      "(1) NE, (2) DA, (3) NE, (4) DA, (5) NE, (6) NE, (7) NE",
      "(1) dnevni program traja 6–9 ur. (2) Piaget: primarne, sekundarne in terciarne krožne reakcije v senzomotoričnem obdobju. (3) pincetni prijem se razvije okrog 9. meseca. "
      "(6) lutka pomaga pri pozitivni samopodobi."),
    K(ZDR, 2, "V igralnici moramo zagotoviti čim več ___ svetlobe. Okna pa morajo biti nameščena tako, da otroci lahko ___.",
      "naravne (dnevne); vidijo (gledajo) skozi okno in se ne udarijo v odprta okna", ""),
    K(RAZ, 2, "Devetdimenzionalni model temperamenta med drugimi vključuje rednost v bioloških funkcijah, kar imenujemo ___, in začetni odziv na nov dražljaj, kar imenujemo ___.",
      "ritmičnost; približevanje – umik", "Thomas in Chess."),
    K(KUR, 2, "Vrtci lahko glede na trajanje in organizacijo ponudijo naslednje programe: ___, ___, ___ in ___.",
      "dnevni, poldnevni, krajši (skrajšani) program in vzgojno-varstvena družina (občasno varstvo na domu)", "Štirje 2 točki, trije ali dva 1."),
    K(PED, 1, "Najpomembnejša institucija primarne socializacije je ___.", "družina", ""),
    K(RAZ, 2, "Bistvena sestavina prosocialnega vedenja je ___, kar pomeni pomagati drugim, ne da bi pričakovali kaj v zameno. Pomembna za prosocialno vedenje je tudi ___, kar pomeni sposobnost vživljanja v čustva drugih.",
      "altruizem; empatija", ""),
    K(KUR, 1, "Katere so tri temeljne naloge vrtca?",
      "Pomoč staršem pri celoviti skrbi za otroke; izboljšanje kakovosti življenja družin in otrok; ustvarjanje možnosti za razvoj otrokovih telesnih, duševnih in socialnih sposobnosti.",
      "Zapisane so v Zakonu o vrtcih."),
    K(ZDR, 2, "Naštejte štiri strupene zelnate rastline, ki jih srečamo v našem okolju.",
      "Štiri od: teloh, zvonček, narcisa, žafran, podlesek, šmarnica, zlatica ...", "Štiri 2 točki, tri ali dve 1."),
    K(RAZ, 1, "Opišite eno osnovno čustveno potrebo otroka.",
      "Ena od: potreba po ljubezni (otrok čuti, da je sprejet in zaželen); po varnosti; po uspehu; po spoštovanju in priznanju; po koristnosti; po osamosvajanju; po disciplini in mejah.", ""),
    K(RAZ, 1, "Z eno značilnostjo pojasnite pojem porajajoča se pismenost.",
      "Ena od: zanimanje za črke in številke že pri 3–4 letih; črke vključuje v risbo, a jih še ne povezuje z glasovi; prosi, da mu preberemo, kaj je napisal; črke si izmišlja; pri petih letih uporablja prave črke in piše fonetično.", ""),
]

POLA2 = [
    S("Kosilo malčkov", [ZDR, KUR], "V oddelku prvega starostnega obdobja (2–3 leta) bodo imeli kosilo.", [
        P(2, "Opišite štiri naloge vzgojiteljice pri poteku kosila.",
          "Štiri od: dovolj časa in prijetno vzdušje; navajanje na kulturo pri mizi (pribor, tih pogovor, vljudnost); spodbujanje sodelovanja pri pospravljanju; navajanje na samostojno hranjenje in pokušanje novih jedi; "
          "vzoren zgled; higiena rok in prostora.", "Štiri 2 točki, tri 1."),
        P(2, "Z dvema primeroma razložite, kako pri kosilu uresničujemo načelo omogočanja izbire in drugačnosti.",
          "Dva od: otrok lahko zavrne hrano, ki je ne mara; odloča o količini; izbira med ponujeno hrano.", ""),
    ]),
    S("Jutranji čas", [PED], "", [
        P(4, "Opišite štiri naloge vzgojiteljice v jutranjem času, ko otroci prihajajo v vrtec.",
          "Štiri od: pripravi sredstva (mehke igrače, knjige, gradnike); prijazno pozdravi starše; z vsakim otrokom vzpostavi očesni stik, ga ogovori z imenom, se ga dotakne; omogoči spontano ali vodeno igro; "
          "pozorno opazuje otroke in se posveti tistim, ki se težko vključijo; ponudi možnost počitka ali umika.", "Vsaka naloga 1 točka."),
    ]),
    S("Matjaž in knjiga", [RAZ], "Štiriletni Matjaž je knjigo odprl na sredini, pogledal dve strani in jo obrnil »na glavo«. Ko ga je vzgojiteljica skušala usmeriti, naj začne pri prvi strani, mu to ni bilo všeč.", [
        P(2, "Katero značilnost otrokove pozornosti opazite v opisanem primeru? Pojasnite.",
          "Nesistematična pozornost: knjige ne pregleduje od prve do zadnje strani in od leve proti desni, ampak naključno.", "Ime in pojasnilo 2 točki."),
        P(4, "Navedite tri načela razvoja pozornosti in eno izmed navedenih opišite.",
          "Od pasivne k aktivni pozornosti (najprej pozornost pritegnejo barviti, glasni dražljaji, pozneje z voljo izberemo vsebino); od nesistematične k sistematični pozornosti; "
          "od široke osredotočenosti k izbiranju bistvenih informacij in ignoriranju nebistvenih.",
          "Tri načela in en opis 4 točke; tri brez opisa ali dve z opisom 3; dve brez opisa ali eno z opisom 2; eno 1."),
    ]),
    S("Živa pade pri teku", [RAZ], "Osemnajstmesečna Živa že nekaj mesecev hodi, ko pa teče za starejšim bratom, po nekaj korakih vedno pade.", [
        P(2, "Opišite dve značilnosti razvoja hoje v predšolskem obdobju.",
          "Dve od: priprava na hojo je plazenje (od 6. meseca, nekateri otroci se ne plazijo); zaporedje plazenje, stoja, hoja ob opori, samostojna hoja; samostojna hoja med 9. in 13. mesecem; enakomerna hoja je težavna še do 10. leta.", ""),
        P(2, "Opišite dve značilnosti razvoja teka v predšolskem obdobju.",
          "Dve od: do 2. leta otrok usklajeno teče in skoči z obema nogama; pri teku trdo stopa na celo stopalo; pravi tek se oblikuje okrog 4. leta.", ""),
        P(2, "Pojasnite, zakaj ima Živa težave s tekom.",
          "Zgodnji tek je v bistvu hitra hoja; pri večji hitrosti otrok izgubi ravnotežje, pravi tek se oblikuje šele okrog 4. leta.", "Ravnotežje z opisom 2 točki, samo pojem 1."),
    ]),
    S("Higiena zob", [ZDR], "V vrtcu vzgojiteljice poskrbijo tudi za higieno zob otrok.", [
        P(2, "Opišite, kako poteka pravilno umivanje zob.",
          "Od dlesni proti konici zoba, na vsakem predelu nekajkrat; umijemo sprednje in zadnje ploskve zgornjih in spodnjih zob; krone kočnikov podrgnemo levo-desno.", "Obe smeri 2 točki, ena 1."),
        P(1, "Kako poskrbimo za zobne ščetke?", "Shranjujemo jih pokonci, z glavo navzgor, na zračnem čistem mestu; ščetke so označene.", ""),
        P(1, "Kako poskrbimo za dude?", "Čiste in suhe dude shranimo v označene posodice ali predalčke.", ""),
    ]),
    S("Obisk kmetije", [ZDR, KUR], "Vzgojiteljica načrtuje obisk bližnje kmetije.", [
        P(2, "Navedite tri korake, ki jih mora vzgojiteljica opraviti pred dejavnostjo, da bo ta varno izvedena.",
          "Ogleda si kmetijo in se pogovori z lastniki; obvesti starše; pogovori se z otroki (kam gredo, kaj bodo videli, pravila vedenja).", "Trije 2 točki, dva 1."),
        P(2, "Navedite štiri pravila ravnanja vzgojiteljice in otrok v stiku z živalmi na kmetiji.",
          "Štiri od: dotikamo se le zdravih (pregledanih) živali; samo pod nadzorom; ne kričimo; ne delamo sunkovitih gibov; po dotiku si umijemo roke.", "Štiri 2 točki, tri ali dve 1."),
        P(2, "Zapišite tri načela uresničevanja ciljev Kurikula za vrtce, ki jih moramo upoštevati pri načrtovanem obisku bližnje kmetije.",
          "Tri od: omogočanje izbire in drugačnosti; zasebnost in intimnost; uravnoteženost; enake možnosti; multikulturalizem; horizontalna povezanost; sodelovanje z okoljem; razvojno-procesni pristop.", "Tri 2 točki, dve 1."),
    ]),
    S("Tina v trgovini", [RAZ], "Dveletna Tina gre z mamo v trgovino. Medtem ko mama kupuje kruh, gre Tina do police z igračami. Ko se obrne, mame ne vidi več in plane v jok.", [
        P(2, "Katera otrokova potreba je opisana v zgornjem primeru? Pojasnite dve značilnosti te potrebe.",
          "Potreba po varnosti. Dve od: otrok se čuti varnega, dokler so starši blizu; mlajši ko je, pomembnejša je bližina staršev; ob odsotnosti staršev zapade v strah; starejši otrok čuti varnost tudi ob drugih znanih osebah.",
          "Ime 1 točka, dve značilnosti 1."),
        P(2, "Katera potreba pa je vodila Tino k odločitvi, da stopi do igrač? Pojasnite dve značilnosti te potrebe.",
          "Potreba po uveljavljanju in priznanju (samostojnosti, osamosvajanju). Dve od: želi biti odrasel in ravnati kot odrasli; želi biti neodvisen; upor proti avtoriteti se kaže kot trma.",
          "Ime 1 točka, dve značilnosti 1."),
    ]),
    S("Deček iz drugega okolja", [PED, KUR], "V vrtec je prišel petletni deček, ki se je s starši priselil v Slovenijo. Zaradi drugačnega videza in slabega razumevanja slovenščine se težko vključuje v skupino.", [
        P(2, "Poimenujte mednarodni dokument, ki daje jasne smernice, kako ravnati v tem primeru. Navedite dve smernici tega dokumenta, ki se nanašata na otroke iz drugačnega kulturnega okolja.",
          "Konvencija o otrokovih pravicah. Dve od: enaki pogoji; možnost vključevanja v družbeno okolje; spoštovanje lastne kulturne, verske in druge pripadnosti.", "Dokument in dve smernici 2 točki."),
        P(2, "Navedite štiri možne odzive otrok v skupini ob prihodu otroka iz drugačnega kulturnega okolja.",
          "Nesprejemanje, zavračanje, norčevanje, ignoriranje, nasilno vedenje (ali drugi smiselni odzivi).", "Štirje 2 točki, trije ali dva 1."),
        P(2, "Opišite štiri naloge vzgojiteljice pri vključevanju otroka iz drugačnega kulturnega okolja v skupino.",
          "Štiri od: podpira občutek varnosti (dotik, nasmeh, ime); poskuša ga razumeti, po možnosti nekaj besed v materinščini; mu priskoči na pomoč; izbira igre, ki ne zahtevajo veliko govora; "
          "z otroki se pogovarja o njegovem kraju in kulturi; intenzivno sodeluje s starši.", "Štiri 2 točki, tri ali dve 1."),
    ]),
]
