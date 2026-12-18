# Vzgoja predšolskega otroka, poklicna matura, zimski rok 2025 (P253-S310-1-1). Naloge RIC, rešitve po navodilih za
# ocenjevanje P253-S310-1-3; razlage so naše.
LETO, ROK = 2025, "zimski"
DATUM = "torek, 3. februar 2026"
MINUT = 100
TOCKE = (30, 40)
RIC = {
    "pola": "https://www.ric.si/mma/P253-S310-1-1.pdf/2026041007492974/?m=1775800169",
    "ocenjevanje": "https://www.ric.si/mma/P253-S310-1-3.pdf/2026041007492905/?m=1775800169",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

DEL1 = [
    M(KUR, "Sočasna prisotnost vzgojiteljice in pomočnice vzgojiteljice v dnevnem programu kombiniranega oddelka je vsaj", ["3 ali 4 ure.", "4 ali 5 ur.", "5 ali 6 ur.", "6 ali 7 ur."], "B",
      "Po normativih je sočasnost v oddelku 1. starostnega obdobja in kombiniranem oddelku vsaj 4 oziroma 5 ur, v oddelku 2. obdobja vsaj 4 ure."),
    M(ZDR, "Potepuška mačka, ki naključno zaide v vrtec, je", ["dobrodošla.", "nezaželena, ker lahko prenaša bolezni.", "primerna spremljevalka agresivnih otrok.", "primerna za razvijanje odnosa do živali."], "B",
      "Živali neznanega zdravstvenega stanja lahko prenašajo bolezni in zajedavce ter lahko otroka opraskajo ali ugriznejo."),
    M(PED, "Vzgoja v ožjem pomenu je", ["sociološki proces, v katerem poteka socializacija.", "pedagoški proces, v katerem poteka izobraževanje.",
                                       "sociološki proces, v katerem si oblikujemo moralne vrednote, prepričanja in stališča.", "pedagoški proces, v katerem si oblikujemo moralne vrednote, prepričanja in stališča."], "D",
      "Vzgoja v širšem pomenu zajema tudi izobraževanje, v ožjem pa pomeni oblikovanje vrednot, prepričanj in stališč."),
    M(PED, "Kako imenujemo alternativno reševanje sporov med sprtimi udeleženci?", ["Prepričevanje.", "Mediacija.", "Spodbujanje.", "Restitucija."], "B", "Mediacija je alternativno reševanje sporov s pomočjo nevtralne tretje osebe."),
    M(KUR, "Kurikulum za vrtce je", ["pedagoška podlaga za delo v vrtcih.", "pravnoformalna podlaga za delo v vrtcih.", "vzgojna podlaga za delo v vrtcih.", "strokovna podlaga za delo v vrtcih."], "D",
      "Kurikulum za vrtce je nacionalni strokovni dokument; pravno podlago dajeta Zakon o vrtcih in pravilniki."),
    M(PED, "Katero načelo se kaže v poučevanju, ki ustreza razvojni stopnji in osebnim značilnostim otroka?", ["Načelo postopnosti.", "Načelo individualizacije.", "Načelo ekonomičnosti.", "Načelo sistematičnosti."], "A",
      "Po ključu RIC je pravilno načelo postopnosti (od lažjega k težjemu, v skladu z razvojno stopnjo). Individualizacija bi se nanašala le na osebne značilnosti posameznika."),
    M(RAZ, "Predkoncepti so", ["značilnost mišljenja, ki se pojavi na stopnji formalnologičnega mišljenja.", "značilnost mišljenja, ki se pojavi na stopnji predoperativnega mišljenja.",
                             "oblika abstraktnega mišljenja.", "oblika senzomotoričnega mišljenja."], "B",
      "Predkoncepti (npr. vsi kosmati štirinožci so »kuža«) so značilni za predoperativno stopnjo (2–7 let)."),
    M(RAZ, "Otrokova odvisnost od odraslih, predvsem staršev, se izraža z dvema izrazitima potrebama:", ["potrebo po zaupanju in potrebo po deljenju.", "potrebo po varnosti in potrebo po uveljavljanju.",
                                                                                                       "potrebo po rasti in potrebo po skrbi.", "potrebo po pripadnosti in potrebo po sprejemanju."], "B", "Otrokova odvisnost od staršev se kaže kot potreba po varnosti in potreba po uveljavljanju."),
    M(RAZ, "»Udaril sem ga, ker je on prvi mene!« Za katero stopnjo moralnega presojanja po Kohlbergu je značilen tak način pojasnjevanja?",
      ["Predkonvencionalno stopnjo.", "Konvencionalno stopnjo.", "Postkonvencionalno stopnjo.", "Stopnjo moralne vzajemnosti."], "A",
      "Predkonvencionalna stopnja: vrnem, kar dobim (daj – dam), presojam po posledicah zase."),
    K(PED, 7, "DA ali NE? (1) Kadar se dotaknemo dojenčkove dlani, ta močno stisne prst, kar imenujemo Morov refleks. (2) Otroku želimo vstop v vrtec olajšati s postopnim uvajalnim obdobjem. "
      "(3) Otrokove pravice so pravice otrok in mladostnikov od rojstva do zaposlitve. (4) Predšolskega otroka začnemo oživljati s petimi vpihi. (5) Sigmund Freud je razvil teorijo psihosocialnega razvoja. "
      "(6) Otroci s težavami v socialni integraciji so otroci, ki pogosto veljajo za vedenjsko težavne. (7) Evalvacijo izvajamo med dejavnostjo in po dejavnosti.",
      "(1) NE, (2) DA, (3) NE, (4) DA, (5) NE, (6) DA, (7) DA",
      "(1) To je prijemalni refleks. (3) Otrok je oseba do 18. leta. (5) Psihosocialno teorijo je razvil Erikson, Freud psihoseksualno."),
    K(ZDR, 2, "V prehrani otrok dovolj vitaminov zagotovimo z/s ______ in ______, kar je pomembno za ______.", "sadjem in zelenjavo; izboljšanje odpornosti (delovanje telesa)", ""),
    K(KUR, 2, "Načelo vertikalne povezanosti oz. kontinuitete poudarja povezanost med družino in vrtcem, med ______ in ______ ter med ______ in ______.",
      "prvim in drugim starostnim obdobjem; vrtcem in šolo", ""),
    K(PED, 1, "Glede na to, kako odrasli vzpostavljajo odnos z otrokom, nadzorujejo njegovo vedenje in kako postavljajo pravila, ločimo različne ______.", "vzgojne stile (sloge)",
      "Npr. avtoritativni, avtoritarni, permisivni in zanemarjajoči stil."),
    K(RAZ, 2, "Gibalni razvoj se kaže v večji telesni moči, pa tudi v ______ in ______.", "dve od: vzdržljivosti, hitrosti, ravnotežju, usklajenosti, gibljivosti", ""),
    K(RAZ, 2, "Novorojenčki dobro slišijo, najraje pa poslušajo ______. Pri zaznavanju glasbe ločijo med ______.", "človeški glas; uspavankami in hitro glasbo (različnimi ritmi, intervali in akordi)", ""),
    K(RAZ, 1, "Napišite primer zadovoljevanja čustvene potrebe po koristnosti.", "npr. otrok pomaga vzgojiteljici pripraviti pogrinjek za kosilo; pomaga ugotoviti, kateri otroci manjkajo …", ""),
    K(KUR, 1, "Navedite štiri elemente dnevne skice dela.", "štiri od: okvirna opredelitev usmerjenih in spontanih dejavnosti, telesno-gibalne dejavnosti, dnevne, kulturne in higienske naloge, učne metode, učne oblike …", ""),
    K(RAZ, 1, "Pojasnite pojem prva beseda.", "Prva beseda je skupek glasov, ki ima za otroka pomen.", "Pojavi se okoli prvega leta."),
    K(ZDR, 2, "Navedite tri možne načine širjenja bolezni.", "tri od: kapljično (prehlad, angina), prek rok (prebavna viroza), z dotikom, s telesnimi tekočinami (aids) …", "Za tri 2 točki, za dve 1 točka."),
]

DEL2 = [
    S("Gašper in razvoj zob", [RAZ, ZDR], "Enoletni Gašper se uvaja v vrtec. Zobje so mu začeli izraščati šele v desetem mesecu in starše skrbi, kako bo s prehrano v vrtcu, saj hrane v vrtcu ne pasirajo.", [
        P(2, "Navedite dve značilnosti razvoja zob.",
          "dve od: zasnove zob so že v predrojstvenem obdobju; prvi zob izraste med 5. in 9. mesecem; enoletnik ima 6–8 mlečnih zob; stalni zobje pri približno šestih letih; modrostni zobje lahko šele v odraslosti …", ""),
        P(2, "Navedite eno izmed zakonitosti razvoja, ki bi lahko pojasnila pozno izraščanje zob pri Gašperju, in pojasnite, kako je ta zakonitost povezana z razvojem zob.",
          "npr. tempo razvoja je individualen: otrok, ki je razvojne mejnike dosegel kasneje, ima lahko kasneje tudi zobe; na razvoj vplivajo notranji in zunanji dejavniki (genetska zasnova) …", "Poimenovanje in pojasnitev 2 točki, samo eno od obojega 1 točka."),
        P(2, "Pojasnite dva razloga, zakaj morajo vzgojiteljice otroke ozaveščati o zdravju zob.",
          "dva od: preprečimo bolezni zob; s prehrano vplivamo na zdravje zob; zdravi zobje vplivajo na splošno zdravje; navade iz otroštva otroci prenesejo v odraslost …", ""),
    ]),
    S("Projektni teden o poklicih", [KUR, PED], "V oddelku drugega starostnega obdobja imajo projektni teden na temo poklicev. Vzgojiteljica povabi starše, da otrokom predstavijo svoj poklic.", [
        P(2, "Navedite tri pristojnosti/naloge vrtca pri sodelovanju s starši.",
          "tri od: spoštuje zasebnost družin (kultura, jezik, vrednote, osebni podatki); obvešča starše o dejavnostih; omogoča sodelovanje pri načrtovanju življenja in dela; omogoča sodelovanje pri vzgojnem delu; upošteva postopno uvajanje …",
          "Za tri 2 točki, za dve 1 točka."),
        P(3, "Poimenujte način vzgojno-izobraževalnega dela, opisanega v nalogi, in pojasnite vse faze, po katerih poteka.",
          "projektno delo; faze: oblikovanje pobude in končnega cilja; načrtovanje izvedbe (delne naloge, zadolžitve); uresničitev cilja (delo v skupinah, parih, individualno); evalvacija (kritično ovrednotenje izdelka, nove pobude)",
          "Poimenovanje 1 točka, faze 2 točki."),
    ]),
    S("Sneženi mož", [KUR, ZDR], "Ponoči je zapadlo 30 centimetrov snega, zato se je vzgojiteljica odločila, da bodo v skupini štiriletnikov naredili sneženega moža.", [
        P(2, "Navedite štiri področja dejavnosti iz Kurikula za vrtce in za vsako določite primerno dejavnost pri gradnji sneženega moža.",
          "štiri od: gibanje (valjenje kepe); jezik (poimenovanje delov snežaka); umetnost (pesem o snežaku, ples okoli njega); narava (vreme, agregatna stanja vode); družba (sodelovanje, pravila); matematika (oblike, orientacija, gradnja po pravilu) …",
          "Štiri z dejavnostjo 2 točki; tri z dejavnostjo ALI štiri brez dejavnosti 1 točka."),
        P(2, "Navedite štiri ukrepe za zaščito otrok pred mrazom.", "kapa, šal, rokavice, topla nepremočljiva obutev, topla nepremočljiva oblačila", ""),
    ]),
    S("Slovenski zajtrk", [ZDR], "V vrtcu bodo za slovenski zajtrk ponudili kruh z maslom in medom, mleko in jabolko.", [
        P(2, "S hranilno vrednostjo ovrednotite živila, ki so ponujena v tem obroku.",
          "kruh – ogljikovi hidrati; maslo – maščobe; med – ogljikovi hidrati (vitamini); mleko – beljakovine (voda, minerali); jabolko – vitamini (minerali, voda)", "Za pet ali štiri 2 točki."),
        P(2, "Pojasnite vlogo vzgojiteljice pri prehranjevanju. Navedite pet elementov.",
          "pet od: upošteva možnost izbire (količina, vrsta hrane); omogoča dovolj časa in prijetno vzdušje; navaja na primerno vedenje pri mizi; spodbuja samostojnost in sodelovanje pri pospravljanju; spodbuja pokušanje neznane hrane; "
          "je zgled (vljudnostni izrazi, ne govori s polnimi usti) …", "Za pet ali štiri 2 točki."),
    ]),
    S("Vesna pomaga Iris", [RAZ, KUR], "Po dopoldanski malici gredo otroci kombiniranega oddelka na sprehod. Petletna Vesna v garderobi pomaga dveletni Iris zapeti jopico in obuti čevlje.", [
        P(2, "Za medvrstniške odnose je pomembno prijateljstvo. S petimi značilnostmi opišite pomen prijateljstva.",
          "pet od: prispeva k pozitivni samopodobi; krepi zaupanje; omogoča samospoštovanje; omogoča socialno primerjavo; spodbuja medsebojno pomoč; razvija občutek pripadnosti skupini; spodbuja deljenje misli in predmetov …", ""),
        P(2, "S tremi koraki (elementi) predstavite, kako poteka prehod iz igralnice na sprehod.",
          "tri od: strokovni delavki skrbita, da prehod poteka mirno, brez hitenja; otroci gredo v garderobo po skupinah; starejši pomagajo mlajšim pri oblačenju; ena delavka odide s prvo skupino pred vrtec in počaka na ostale …", "Za tri 2 točki, za dve 1 točka."),
        P(2, "Poimenujte in opišite značilnost prosocialnega vedenja, ki jo z opisano aktivnostjo razvijajo otroci.",
          "altruizem (pomoč drugim brez pričakovanja nagrade) ali empatija (vživljanje v čustva drugih in odzivanje nanje)", "Poimenovanje in pojasnitev 2 točki, samo eno 1 točka."),
    ]),
    S("Zgled vzgojiteljice", [ZDR, PED, RAZ], "Vzgojiteljica vpliva na otroke tudi s svojo urejenostjo, videzom in načinom komunikacije.", [
        P(2, "Utemeljite štiri dejavnike, ki opisujejo urejenost vzgojiteljice in s katerimi vzgojiteljica lahko vpliva na zdravje otrok.",
          "štiri od: kratki nohti (ni prask); čisti nohti (ni prenosa okužb); nohti brez laka (lak lahko onesnaži hrano); speti lasje (manj prenosa uši); čiste roke (manj okužb); brez izrazitih parfumov (draženje dihal) …",
          "Štiri z utemeljitvijo 2 točki; tri ali dve z utemeljitvijo ALI štiri brez nje 1 točka."),
        P(2, "Opišite, kako teorije učenja in socialnega učenja pojasnjujejo vpliv zgleda na razvoj spolnih vlog.",
          "Otroci razvijejo pojem spola in spolnih vlog z opazovanjem modela (tudi vzgojiteljice) in z nagrajevanjem vedenja, ki ustreza pričakovanjem odraslih.", "Opis dveh načinov učenja 2 točki, enega 1 točka."),
        P(2, "Navedite in opišite dva stebra, ki sta temelj za dobro komunikacijo vzgojiteljice z otrokom.",
          "dva od: sočutna odrasla oseba (na otrokovi višini, ga gleda v oči, kliče po imenu, sprejme njegova čustva); pozorno poslušanje; prepoznavanje neverbalne komunikacije; uporaba pozitivnih sporočil (jaz sporočila, spodbudni stavki) …",
          "Dva z opisom 2 točki; eden z opisom ALI dva brez opisa ALI samo dva opisa 1 točka."),
    ]),
    S("Risanje z barvicami", [IGR, PED, RAZ], "V skupini štiriletnih otrok pogosto rišejo. Eden izmed otrok je še vedno nespreten pri uporabi barvic ali flomastrov in ne sodeluje, ko mu vzgojiteljica skuša pomagati.", [
        P(2, "Navedite štiri primere vloge odraslega na področju umetnosti.",
          "štiri od: upošteva razvojne zakonitosti otroka; otrokovih del ne ocenjuje in ne graja; ne spodbuja shematičnih, všečnih oblik; ne hvali pretirano; oblikuje bogato umetniško okolje; ustvarja vzdušje zaupanja …", ""),
        P(1, "Poimenujte dve sredstvi in eno vsebino za spodbujanje, s katerimi lahko vzgojiteljica pomaga temu otroku usvojiti veščine risanja.",
          "sredstvi, dve od: pohvala, obljuba, nagrada …; vsebina, ena od: samostojnost, zaželeno vedenje …", "Za tri pravilne 1 točka."),
        P(2, "Na kratko opišite štiri različne aktivnosti, s katerimi lahko otrokom pomagamo razvijati drobne gibe oz. fino motoriko.",
          "štiri od: nizanje perlic na vrvico; gradnja z lego kockami; risanje z barvicami; oblikovanje iz gline ali plastelina; izrezovanje snežink; obrisovanje dlani ali stopala …", ""),
    ]),
    S("Klara in razvoj govora", [RAZ], "Klara je stara tri leta. Njen govor precej zaostaja za govorom drugih otrok. Dobro razume navodila, a ne najde besed, da bi povedala, kar želi. Otroci se z njo redkeje igrajo.", [
        P(2, "Poimenujte značilnost v razvoju govora, ki je opisana v primeru. Navedite eno od lastnosti te značilnosti.",
          "odloženi razvoj govora; ena od: pojavi se pri približno 3 % otrok; pogostejši je pri dečkih; nekaj vpliva ima dednost; ima lahko posledice v spoznavnem, čustvenem in socialnem razvoju …", "Vsak del 1 točka."),
        P(2, "Poimenujte in opišite dve govorno-jezikovni težavi predšolskega otroka, ki lahko kažeta na zaostanek v govornem razvoju.",
          "dve od: dislalija (nepravilna izgovorjava posameznih glasov; organski ali funkcionalni vzroki); bebljanje (slovnično nepravilen in nepopoln govor); jecljanje (motnja ritma govora) …",
          "Dve poimenovani z opisom 2 točki; sicer 1 točka."),
    ]),
]
