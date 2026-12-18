# Vzgoja predšolskega otroka, poklicna matura, spomladanski rok 2024 (P241-S310-1-1). Naloge RIC, rešitve po navodilih za
# ocenjevanje P241-S310-1-3; razlage so naše.
LETO, ROK = 2024, "spomladanski"
DATUM = "četrtek, 6. junij 2024"
MINUT = 100
TOCKE = (30, 40)
RIC = {
    "pola": "https://www.ric.si/mma/P241-S310-1-1.pdf/2024100320272695/?m=1727980046",
    "ocenjevanje": "https://www.ric.si/mma/P241-S310-1-3.pdf/2024100320272686/?m=1727980046",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

DEL1 = [
    M(RAZ, "Kako imenujemo skupek vedenj in veščin, ki otroku pomagajo, da se vključi v socialno okolje?", ["Socialna igra.", "Socialna zmožnost ali kompetenca.", "Pozitivna komunikacija.", "Jezikovna zmožnost ali kompetenca."], "B", "Socialna kompetenca je skupek vedenj in veščin, s katerimi se otrok vključi v socialno okolje."),
    M(PED, "Za katero didaktično načelo je značilna prilagoditev poučevanja razvojni stopnji otroka?", ["Načelo postopnosti.", "Načelo sistematičnosti.", "Načelo pozitivne usmerjenosti.", "Načelo nazornosti."], "A", "Načelo postopnosti zahteva, da poučevanje prilagodimo razvojni stopnji otroka in gremo od lažjega k težjemu."),
    M(KUR, "V heterogeni oddelek prvega starostnega obdobja je lahko vključenih največ", ["10 otrok.", "11 otrok.", "12 otrok.", "14 otrok."], "C", "Po ključu RIC 12 otrok (normativ za oddelek prvega starostnega obdobja)."),
    M(RAZ, "Cefalokavdalna smer razvoja pomeni", ["da telesni in gibalni razvoj poteka v smeri od glave proti spodnjim okončinam.", "da telesni in gibalni razvoj poteka od hrbtenice na obe strani.",
                                                "zaostanek na področju razvoja centralnega živčevja.", "prehiter razvoj na področju razvoja centralnega živčevja."], "A",
      "Otrok najprej obvlada glavo, nato trup in nazadnje noge. B opisuje proksimodistalno smer."),
    M(RAZ, "Separacijska anksioznost oz. strah pred ločitvijo je", ["značilna za nespecifično stopnjo navezanosti.", "značilna za starost od dve do tri leta.", "značilna za stopnjo jasne navezanosti.", "značilna za stopnjo pred navezanostjo."], "C",
      "Strah pred ločitvijo se pojavi, ko je otrok jasno navezan na določeno osebo (okoli 8. meseca)."),
    M(PED, "Kaj je značilno za primarno socializacijo?", ["Kriza identitete.", "Močan socialni nadzor.", "Vstop v šolo.", "Resocializacija."], "B", "Za primarno socializacijo v družini je značilen močan socialni nadzor."),
    M(KUR, "Ustanoviteljica javnega vrtca je", ["fizična oseba.", "pravna oseba.", "občina.", "država."], "C", "Ustanoviteljica javnega vrtca je občina."),
    M(KUR, "Kateri način vzgojno-izobraževanega dela poteka po fazah?", ["Delo z lutko.", "Metoda pripovedovanja.", "Metoda opazovanja.", "Projektno delo."], "D",
      "Faze projekta: pobuda, načrtovanje, izvedba, evalvacija."),
    M(ZDR, "Vzgojiteljica ob pojavu bolezni pri otroku zbija povišano temperaturo (39 °C) z/s", ["zdravili za zbijanje povišane temperature.", "antibiotiki.", "obkladki in tuširanjem.", "čebulno oblogo na nogah."], "C",
      "Vzgojiteljica otroku ne sme dajati zdravil; uporabi fizikalne ukrepe in pokliče starše."),
    K(KUR, 7, "DA ali NE? (1) Med počitkom v vrtcu popolnoma zatemnimo prostor. (2) Otrokove pravice so pravice otrok in mladostnikov od rojstva do samostojnosti. (3) Otrokovo učenje je odvisno od pozitivne interakcije z odraslim. "
      "(4) Abstraktno mišljenje se razvije v obdobju formalnologičnega mišljenja. (5) V kombiniranem oddelku je lahko največ 17 otrok. (6) Način zapisovanja priprave na vzgojno-izobraževalno delo je predpisan. (7) Asertivnost je oblika prosocialnega vedenja.",
      "(1) NE, (2) NE, (3) DA, (4) DA, (5) NE, (6) NE, (7) NE",
      "(1) Prostor le zasenčimo. (2) Do 18. leta. (5) V kombiniranem oddelku je 14–19 otrok. (7) Asertivnost je proindividualno vedenje (uveljavljanje sebe)."),
    K(RAZ, 2, "V drugem letu otrokovo srce bije počasneje kot ob rojstvu, ker ______. Otroci tudi dihajo s spodnjim delom pljuč, kar imenujemo ______.", "podvoji (poveča) svojo težo, je večje; trebušno (preponsko) dihanje", ""),
    K(KUR, 2, "Kurikulum za vrtce je ______ dokument, ki je ______ podlaga za delo v vrtcih, in je namenjen ______, ______, ______ in ______.",
      "nacionalni; strokovna; vzgojiteljem, pomočnikom vzgojitelja, ravnateljem, svetovalnim delavcem", "Za šest ali pet 2 točki."),
    K(ZDR, 2, "Če se sprehajamo s skupino otrok po cesti brez pločnika, hodimo po ______ strani ceste, ker ______.", "desni; smo ovira v prometu (tak je predpis)", "Skupina hodi kot kolona v smeri vožnje."),
    K(RAZ, 2, "Novorojenčki raje opazujejo ______ kot druge dražljaje. Ostrina njihovega vida je še ______.", "(človeške) obraze; omejena (šibka)", ""),
    K(PED, 1, "Tako kot danes je tudi že v praskupnosti prvo učenje potekalo prek ______.", "posnemanja (opazovanja odraslih)", ""),
    K(IGR, 1, "Pojasnite pojem intelektualni realizem, ki se kot ena izmed značilnosti risanja pojavi pri petletnih otrocih.",
      "Otroci narišejo stvari, ki se ne vidijo, a vedo, da obstajajo (telo pod obleko, dojenček v maminem trebuhu).", "Otrok riše, kar ve, ne kar vidi."),
    K(ZDR, 2, "Katere štiri pripomočke bo vzgojiteljica dala v torbico za prvo pomoč, ko se s skupino otrok odpravlja na pohod?", "štiri od: sterilna gaza (zloženec), obliži, trikotna ruta, voda, mikropor, varnostna sponka …", "Za štiri 2 točki, za tri 1 točka."),
    K(RAZ, 1, "Opišite situacijo, v kateri otrok doživlja eno od čustev samozavedanja. Čustvo tudi poimenujte.",
      "npr. ponos: sam si zaveže čevlje; sram: ne uspe mu namazati kruha, drugim pa; ljubosumje: drug otrok prime za roko vzgojiteljico, na katero je navezan", ""),
    K(PED, 1, "Navedite tri pogoje za restitucijo.", "tri od: napake so dovoljene; povračilo je iskreno; brez jeze; povzročitelj se potrudi; povračilo zadovolji oškodovanca; povezano je s prekrškom …", ""),
]

DEL2 = [
    S("Nogomet na travi", [PED, IGR], "Petletni otroci igrajo nogomet pred igralnico. Nekateri igrajo dobro, ker popoldne obiskujejo ure nogometa, drugi niso spretni z žogo, zato jim upada motivacija.", [
        P(2, "Poimenujte in z dvema značilnostma opišite metodo socialnega učenja, ki naj jo uporabi vzgojiteljica za dvig motivacije.",
          "metoda spodbujanja; dve od: otroke usmerja, da naredijo, kar zmorejo, na najboljši način; sredstva spodbujanja so pohvala, nagrada, obljuba; vsebine so samostojnost, zaželeno vedenje", "Poimenovanje 1, opis 1 točka."),
        P(3, "Navedite obliko izobraževanja, ki je opisana v situaciji. Navedite in opišite še preostali dve obliki izobraževanja.",
          "neformalno; formalno (namerno, v ustanovah, z jasnimi cilji, konča se z javno veljavno listino); informalno (priložnostno učenje, ne v ustanovah, brez listine)", "Neformalno 1 točka, drugi dve z opisom 2 točki."),
        P(2, "Navedite štiri vloge odraslega s področja dejavnosti gibanje, ki jih lahko uresničujemo med igranjem nogometa.",
          "štiri od: prijetno vzdušje; ustrezni izzivi; spodbuja, opogumlja, usmerja; spremlja gibalni razvoj; pohvali prizadevanja; pozornost nadarjenim in manj spretnim; povezuje z drugimi področji; različne metode; sodelovanje; varnost …", ""),
    ]),
    S("Tematski sklop vreme", [IGR, KUR], "Vzgojiteljica z otroki izvaja tematski sklop vreme. Otroke prosi, naj s starši opazujejo vreme tudi popoldne in zvečer.", [
        P(2, "Oblikujte predlog, kako naj vzgojiteljica otrokom pojasni pojav sivih oblakov in dežja.",
          "V oblakih se zbira voda, zato iz belih postanejo sivi; ko so oblaki preveč polni, začne deževati (lahko s poskusom, npr. vata in voda s kapalko).", "Razlaga sive barve in dežja 2 točki, le ena 1 točka."),
        P(2, "Po končanem tematskem sklopu vzgojiteljica naredi evalvacijo. Naštejte pet elementov, ki jih preverja z evalvacijo.",
          "pet od: uresničevanje ciljev; ustreznost sredstev; odzivi otrok (interes, motivacija); napredek otrok; zahtevnost dejavnosti; časovni obseg; kaj je uspelo in zakaj ne; kaj izboljšati, opustiti, ohraniti …", "Za pet ali štiri 2 točki."),
    ]),
    S("Jernej se igra sam", [RAZ], "Jernej se igra sam, drugi otroci pa skupaj gradijo garažo. Na vprašanje vzgojiteljice odgovori: »Oni so rekli, da nisem dovolj dober.«", [
        P(2, "Navedite in opišite dve značilnosti negativne samopodobe.",
          "dve od: negativno vedenje (išče potrditev, da ga okolica ne mara); nasvete doživlja kot kritiko; občudovanje brez tekmovanja; pretirano kritiziranje drugih …", "Dve z opisom 2 točki; sicer 1 točka."),
        P(2, "Navedite dva argumenta, zakaj so medvrstniški odnosi pomembni že v predšolskem času.",
          "dva od: prijateljstvo daje občutek vrednosti; vrstniki so čustvena opora ob stresu; otroci raje hodijo v vrtec, če so tam prijatelji …", ""),
    ]),
    S("Tinkara noče krompirja", [RAZ, ZDR], "Ko Tinkara pri kosilu dobi krompir, glasno joče, da ga noče. Tudi ko ji vzgojiteljica zamenja krožnik, nasloni glavo na mizo, cepeta in kriči: »Nočem, nočem, nočem!«", [
        P(2, "Poimenujte opisani pojav v Tinkarinem vedenju in navedite starost, pri kateri se običajno pojavi.", "trma; po prvem letu, najbolj okoli drugega in tretjega leta", "Vsak del 1 točka."),
        P(2, "Napišite štiri pravila, ki jih postavi vzgojiteljica, da bo kosilo potekalo varno.", "štiri od: sedimo na svojih mestih; ne govorimo s polnimi usti; pravilno uporabljamo pribor; ne izmenjujemo hrane; vljudnostni izrazi …", ""),
    ]),
    S("Prebavne težave v skupini", [ZDR, KUR], "V skupini dveletnikov manjka več kot polovica otrok. Glede na prebavne težave vzgojiteljica sumi, da je vzrok pri vseh isti.", [
        P(2, "Kako poimenujemo takšno stanje? Naštejte tri ustrezne ukrepe.",
          "epidemija; tri od: pozornost na simptome pri drugih otrocih; obvestilo staršem; pogostejše zračenje; poostrena higiena rok, nosu, kihanja in kašljanja …", "Poimenovanje 1, tri ali dva ukrepa 1 točka."),
        P(2, "Zapišite tri načela uresničevanja ciljev Kurikula za vrtce, ki vključujejo/upoštevajo tudi starše otrok.",
          "tri od: multikulturalizem; sodelovanje s starši; omogočanje izbire in drugačnosti; spoštovanje zasebnosti in intimnosti; vertikalna povezanost …", "Za tri 2 točki, za dve 1; vsaka napačna izniči eno pravilno."),
    ]),
    S("Vegetarijanska prehrana", [ZDR, PED], "Starši so vzgojiteljico prosili, da bi njihovemu otroku v vrtcu zagotovili vegetarijansko prehrano.", [
        P(2, "Za starše oblikujte pozitiven in negativen odgovor z utemeljitvijo.",
          "Pozitiven: pripravimo jo lahko, a se morate strinjati, da ne bomo v celoti pokrili priporočene hranilne in energijske vrednosti. Negativen: ne moremo je zagotoviti, ker ne moremo zagotoviti priporočene hranilne in energijske vrednosti.",
          "Vsak odgovor 1 točka."),
        P(2, "Navedite pet najpomembnejših pravic staršev, ki jih poudarja načelo sodelovanja s starši.",
          "pet od: postopno uvajanje; obvestilo o programih; sprotna izmenjava informacij; poglobljen pogovor o otroku; sodelovanje pri načrtovanju; po dogovoru sodelovanje pri vzgojnem delu; seznanjanje s pravicami in odgovornostmi …", "Za pet ali štiri 2 točki."),
        P(2, "Poimenujte in opišite obliko sodelovanja s starši, ki jo izbere vzgojiteljica, da se pogovori s starši otroka.",
          "pogovorna (govorilna) ura: individualni pogovor s starši določenega otroka o njegovem razvoju, delovanju v vrtcu, morebitnih težavah in posebnostih", "Vsak del 1 točka."),
    ]),
    S("Mina se polula med počitkom", [KUR, RAZ, ZDR], "Štiriletna Mina se je polulala med počitkom, čeprav je bila suha že več kot leto. Materi pravi, da bosta strokovni delavki hudi, če bo prosila za stranišče med počitkom. Vzgojiteljica pojasni, da Mina tega ni nikoli povedala.", [
        P(2, "Navedite in pojasnite dve načeli uresničevanja ciljev Kurikula za vrtce, ki ju morata upoštevati strokovni delavki v opisani situaciji.",
          "dve od: sodelovanje s starši (pogovor z mamo); omogočanje izbire (na stranišče, ko ima potrebo); spoštovanje zasebnosti in intimnosti (preoblečemo jo brez glasnih komentarjev); vertikalna povezanost (družina in vrtec) …",
          "Dve s pojasnilom 2 točki; sicer 1 točka."),
        P(2, "S štirimi koraki opišite ustrezno ravnanje vzgojiteljice.",
          "štiri od: Mine ne izpostavlja, ne graja in ne kaznuje; jo odpelje v sanitarije; ji pomaga sleči se in očistiti; ji pomaga obleči čista oblačila; umazana oblačila da v vrečko za starše; očisti in preobleče ležalnik …", ""),
        P(2, "Opišite dva možna vzroka za regresivno vedenje, opisano v primeru.",
          "dva od: rojstvo sorojenca; stres zaradi sporov med staršema; preobremenjenost z dejavnostmi; travmatičen dogodek; stres zaradi pravil v vrtcu …", ""),
    ]),
    S("Gibalno oviran otrok v skupini", [RAZ, PED], "V skupino petletnih otrok se je vključil gibalno oviran otrok. Je sramežljiv, redko govori in se večinoma igra sam, drugi ga ne povabijo k igri.", [
        P(3, "S šestimi primeri pojasnite, kako lahko vzgojiteljica pomaga gibalno oviranemu otroku pri vključevanju v skupino.",
          "šest od: prepozna njegovo težavo v odnosih; gradi pozitivno samopodobo in zaupanje; ne postavlja v ospredje njegovih simptomov; delo v manjših skupinah ali parih; individualna pomoč; zaposli ga s tem, kar ima rad; ne kaznuje in ne graja; "
          "sodeluje s starši; po potrebi s svetovalno službo …", "Za šest 3 točke, za pet ali štiri 2, za tri ali dve 1."),
        P(2, "Navedite dva razvojna mejnika v gibalnem razvoju predšolskega otroka.",
          "dva od: shodi med 9. in 13. mesecem; pri 2–4 mesecih »pase kravice«; plazi se okoli 6. meseca; pincetni prijem okoli 9. meseca …", ""),
    ]),
]
