# Slovenščina, poklicna matura, zimski rok 2024 (februar 2025; P243-A101-1-1, P243-A101-1-2). Naloge RIC, rešitve po navodilih
# za ocenjevanje P243-A101-1-3; razlage in načrti interpretacij so naši.
LETO, ROK, DATUM = 2024, "zimski", "ponedeljek, 3. februar 2025"
_R = "https://www.ric.si/mma/"
RIC = {1: _R + "P243-A101-1-1.pdf/2025040611132844/?m=1743930808", 2: _R + "P243-A101-1-2.pdf/2025040611132864/?m=1743930808",
       "ocenjevanje": _R + "P243-A101-1-3.pdf/2025040611132804/?m=1743930808"}

PRILOGA = ("Dan, ko je košava zlomila krilo Edvardu Rusjanu",
           "Milena Zupanič, 11. januar 2020",
           "Prirejeno po spletni izdaji časopisa Delo (rubrika Magazin)",
           "Besedilo ob 109. obletnici nesreče opiše življenje Edvarda Rusjana, prvega slovenskega motornega pilota: izdelavo kolesa in letal "
           "Eda z bratom Jožetom v Gorici, prvi polet 25. novembra 1909, selitev v Zagreb na povabilo Mihajla Merćepa, turnejo po Balkanu in "
           "usodni polet v Beogradu 9. januarja 1911, ko je sunek košave prelomil letalo, ter veličasten pogreb. Ob besedilu je fotografija "
           "z vzletišča pri Zagrebu (13. 11. 1910).")

POLA1 = [
    N(["razclemba", "sporazumevanje"],
      "Dopolnite povedi s podatki o okoliščinah nastanka izhodiščnega besedila.\n\n//Besedilo, ki ga je napisala ……, je bilo objavljeno dne …… "
      "v spletni izdaji časopisa ……, in sicer v rubriki …… .//",
      [P(2, "", [("!Milena Zupanič; 11. 1. 2020 (11. januarja 2020); Delo; Magazin",
                  "4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")])]),
    N(["razclemba", "povezanost"],
      "V povedi/povedih napišite, kaj je tema izhodiščnega besedila in kaj je avtorico spodbudilo, da ga je napisala.",
      [P(3, "", [("!Tema besedila so življenje in dosežki Edvarda Rusjana. Avtorico je k pisanju spodbudila 109. obletnica strmoglavljenja "
                  "letala prvega slovenskega pilota.", "1 za temo, 1 za povod (obletnica), 1 za jezik.")])]),
    N(["razclemba", "publicisticna"],
      "Določite vrsto izhodiščnega besedila tako, da v vsaki vrstici podčrtate pravilno rešitev in poved dopolnite z utemeljitvijo svoje izbire.\n\n"
      "Izhodiščno besedilo je\n– enogovorno / dvogovorno, saj …… .\n– praktičnosporazumevalno / publicistično / strokovno, saj …… .",
      [P(2, "", [("!enogovorno, saj ga je tvorila ena sama sporočevalka (ni menjave vlog); publicistično, saj ga je napisala novinarka in je bilo "
                  "objavljeno v spletni izdaji časopisa.", "4 pravilne rešitve 2 točki, 3 ali 2 pravilne 1 točka. Ena napačna od dveh utemeljitev pokvari rešitev.")])]),
    N(["razclemba"],
      "Določite ubeseditveno stališče v besedilu tako, da podčrtate pravilno rešitev ob vsaki poševnici.\n\n"
      "//Avtorica se v besedilu večinoma razodeva / ne razodeva, torej je besedilo prevladujoče subjektivno / objektivno.//",
      [P(1, "", [("!ne razodeva; objektivno", "Avtorica navaja dejstva in ne izraža svojega mnenja. Točka za obe rešitvi.")])]),
    N(["razclemba", "publicisticna"],
      "Katero vlogo ima v izhodiščnem besedilu naslov?\n\nA Naslov napoveduje temo besedila.\nB V naslovu je izražen sporočevalkin namen.\n"
      "C Iz naslova lahko razberemo eno od podtem v besedilu.\nČ Naslov razkriva sporočevalkin odnos do teme besedila.",
      [P(1, "", [("!C", "Naslov govori le o nesreči, besedilo pa o vsem Rusjanovem življenju – nesreča je ena od podtem.")])]),
    N(["razclemba", "povezanost"],
      "Rešite nalogo o dogodkih iz življenja Edvarda Rusjana.",
      [P(3, "Dogodke razvrstite tako, kot si sledijo v izhodiščnem besedilu. Na črtice napišite številke od 1 do 5, šesti dogodek pa poimenujte sami.\n\n"
            "…… selitev v Zagreb\n…… trk letala s konjsko vprego\n…… usodno strmoglavljenje letala\n…… izdelava lastnega kolesa\n"
            "…… vzlet prvega letala z motorjem na Slovenskem\n6 ……",
         [("!4; 3; 5; 1; 2; 6 = Rusjanov pogreb v Beogradu (pilotova smrt)",
           "Kolo, prvi vzlet, trk z vprego, Zagreb, strmoglavljenje, pogreb. Razvrstitev: 5 pravilnih 2 točki, 4 ali 3 pravilne 1 točka; šesti dogodek 1 točka.")]),
       P(1, "S katerim dogodkom, ki ga omenja avtorica, je povezana fotografija v izhodiščnem besedilu?",
         [("!S krstnim letom Merćep-Rusjanovega letala v Črnomercu pri Zagrebu (13. novembra 1910).", "")]),
       ]),
    N(["razclemba"],
      "Kateri način razvijanja teme (slogovni postopek) prevladuje v izhodiščnem besedilu?",
      [P(1, "", [("!pripovedovanje", "Dogodki si sledijo v času.")])]),
    N(["razclemba"],
      "Obkrožite DA, če je trditev v skladu z izhodiščnim besedilom, oziroma NE, če ni.\n\n"
      "– Brata Rusjan sta letala razvijala v drugačnih razmerah kot brata Wright. DA / NE\n– Bratoma Rusjan je pri izdelavi letal pomagala sestra. DA / NE\n"
      "– Kmalu po Rusjanovem prvem letu se je preletena razdalja povečala za 10 metrov. DA / NE\n"
      "– Brata Rusjan in Merćep so v Beograd prileteli s svojim letalom. DA / NE",
      [P(2, "", [("!DA, DA, NE, NE", "Razdalja se je podeseterila (s 60 na 600 m); letalo so pripeljali z vlakom. 4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")])]),
    N(["razclemba", "podredje"],
      "Rešite nalogo o izhodiščnem besedilu.",
      [P(3, "Povedi ustrezno dopolnite s podatki iz besedila.\n\n//Letalo, ki ……, je prvič poletelo 25. novembra 1909.//\n"
            "//Brata Rusjan sta se preselila v Zagreb, ker …… .//\n//Letalo je strmoglavilo na obrežju Save, potem ko …… .//",
         [("!sta ga zgradila Edvard in Jože Rusjan (se je imenovalo Eda I); ju oče ni več mogel finančno podpirati (ju je povabil Merćep); "
           "ga je močan sunek vetra prelomil na pol", "Po 1 točka.")]),
       P(1, "S katerimi odvisniki ste dopolnili povedi?\n\nA S predmetnim, namernim in časovnim.\nB S prilastkovim, vzročnim in časovnim.\n"
            "C S prilastkovim, krajevnim in načinovnim.\nČ Z osebkovim, vzročnim in pogojnim.",
         [("!B", "ki … (kateri?) prilastkov, ker … (zakaj?) vzročni, potem ko … (kdaj?) časovni.")]),
       ]),
    N(["razclemba"],
      "Ponovno preberite 4. odstavek (//Po tem uspehu …//) in rešite nalogo.",
      [P(4, "V smiselno povezanih povedih odgovorite, čemu so brata Rusjan in Merćep pripotovali v Beograd, na katero težavo so tam naleteli in "
            "zakaj so po vašem mnenju ljudje njihovo letalo imenovali čudežni letalni stroj.",
         [("!V Beograd so pripotovali, da bi na turneji po Balkanu pritegnili kupce za svoje letalo. Tam jih je oviralo slabo, vetrovno vreme, "
           "zato poleta niso mogli izvesti po načrtu. Ljudje so letalo imeli za čudež, ker je bilo letalstvo še nekaj povsem novega in mnogi "
           "niso verjeli, da lahko stroj leti.", "1 namen, 1 težava, 1 mnenje o poimenovanju, 1 jezik (le ob vsaj 2 vsebinskih točkah).")]),
       P(2, "Napišite dve dejstvi, ki dokazujeta, da so brata Rusjan in Merćep v Beogradu vzbudili veliko pozornosti.",
         [("!Sprejel jih je kralj Peter. Zbrala se je množica, ki je polet spremljala z ovacijami.", "Sprejemljiv je tudi veličasten pogreb. Po 1 točka.")]),
       ]),
    N(["razclemba"],
      "Pionirji na mnogih področjih so velikokrat sprejemali tvegane odločitve, ki so bile zanje tudi usodne. V povedi/povedih napišite, kaj "
      "menite o tovrstnih dejanjih. Svoj odgovor utemeljite.",
      [P(2, "", [("!Npr. Pionirji so bili zelo pogumni. Brez njihove pripravljenosti na tveganje ne bi bilo napredka, zato jih cenim, čeprav je bila cena včasih previsoka.",
                  "1 za utemeljeno mnenje, 1 za jezik.")])]),
    N(["slovarji", "pomen"],
      "Preberite odlomka iz slovarskih sestavkov in rešite nalogo.",
      [P(None, "", slika=slovar(
          "**krílo**1 -a s (í)\n1. nav. mn. organ za letanje na trupu žuželk in ptičev: //petelin je razprostrl, razširil krila; mahati, prhutati s krili// /…/\n"
          "2. del letala, ki ga drži pri letenju v zraku: //razpetina, širina kril / letalsko krilo//\n"
          "3. stranski, navadno oblikovno zaključen del stavbe: //dolgo in ozko krilo gradu// /…/\n"
          "4. stranski, bočni del kake formacije, navadno vojaške: //odbiti nasprotnika na obeh krilih// /…/ // s prilastkom skupina ljudi, ki se "
          "loči od drugih skupin v kaki celoti: //desno, levo krilo stranke//")),
       P(None, "", slika=slovar(
          "**krílo**2 -a s (í)\n1. žensko oblačilo, ki pokriva spodnji del telesa: //obleči krilo in bluzo; dolgo krilo// /…/ // ekspr. ženska, navadno "
          "v odnosu do moškega: //ogreje se za vsako krilo//\n2. star. naročje: //vzeti otroka na krilo// /…/")),
       P(1, "V katerem pomenu je beseda //krilo// uporabljena v naslovu izhodiščnega besedila? Podčrtajte pravilno rešitev ob poševnici in "
            "poved dopolnite s številko pred pravilnim pomenom.\n\n//Beseda krilo … je predstavljena v prvem / drugem slovarskem sestavku. "
            "Uporabljena je v …… pomenu.//",
         [("!prvem; 2. (drugem)", "Krilo letala. Točka za obe rešitvi.")]),
       P(2, "Obkrožite tri pravilne trditve o besedah //krilo//1 in //krilo//2.\n\nA Slovarska sestavka teh besed sta iz različnih slovarjev.\n"
            "B Obe besedi imata naglas na prvem zlogu.\nC Obe besedi sta večpomenki.\nČ Pri obeh besedah je eden od pomenov časovno zaznamovan.\n"
            "D Besedi sta sopomenki.\nE Besedi sta enakozvočnici oz. enakoizraznici.",
         [("!B, C, E", "Oznaka star. je le pri krilo2; različni številki pomenita isti slovar, različni besedi (homonima). "
                       "3 pravilne 2 točki, 2 pravilni 1 točka; več kot tri oznake 0 točk.")]),
       ]),
    N(["prevzete", "pomen"],
      "Prevzete besede iz izhodiščnega besedila povežite z njihovim pomenom.\n\n…… konstruktor\n…… košava\n…… ovacija\n…… pionir\n\n"
      "1 jugovzhodni veter v Podonavju\n2 navdušenje, izraženo z glasnim vzklikanjem\n3 kdor uresničuje svoje zamisli, zlasti na področju tehnike\n"
      "4 finančna naložba, ki prinaša dobiček\n5 kdor prvi ali med prvimi začne delovati na področju znanosti\n6 valovit ravninski svet, deloma porasel z drevjem",
      [P(2, "", [("!3; 1; 2; 5", "4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")])]),
    N(["besedotvorje", "pomenska_razmerja"],
      "Iz prvega odstavka besedila (//Edvard Rusjan, eden prvih …//) izpišite po eno ustrezno besedo, ki spada v isto besedno družino kot beseda //let//.",
      [P(None, tabela(["Samostalnik", "Pridevnik", "Glagol"], [["……", "……", "……"]])),
       P(2, "", [("!letalo (vzlet, polet, letalstvo); letalske (letalski); vzletel (vzleteti)",
                  "3 pravilne 2 točki, 2 pravilni 1 točka.")])]),
    N(["besedotvorje", "pridevnik"],
      "Dopolnite povedi in določite vrsto tvorjenk.",
      [P(2, "Iz samostalnikov v oklepajih tvorite vrstne pridevnike in jih postavite v pravilno obliko.\n\n"
            "//Danes se po Edvardu Rusjanu imenuje …… (Maribor) letališče.//\n//Na …… (Brnik) letališču je razstavljena replika letala Eda I.//\n"
            "//Pod …… (Beograd) trdnjavo Kalemegdan pa v čast slovenskemu letalcu stoji spominska plošča.//",
         [("!mariborsko; brniškem; beograjsko", "Mala začetnica, premena d+sk → jsk. 3 pravilne 2 točki, 2 pravilni 1 točka; le pravopisno pravilne.")]),
       P(1, "S katero vrsto tvorjenk ste dopolnili povedi?\n\nA Z izpeljankami.\nB S sestavljenkami.\nC S sklopi.\nČ Z zloženkami.",
         [("!A", "Ena podstava + pripona -ski.")]),
       ]),
    N(["glagol"],
      "Preberite izpisano poved in rešite nalogo o glagolih.\n\n//Beograjčani so se zbrali, da bi videli »čudežni letalni stroj« in prvega pilota v avstro-ogrski državi.//",
      [P(1, "Glagoloma iz povedi določite glagolski naklon.\n\n…… so se zbrali\n…… bi videli\n\n1 pogojni naklon\n2 povedni naklon\n3 velelni naklon",
         [("!2; 1", "Točka za obe.")]),
       P(2, "Osebno glagolsko obliko //so se zbrali// postavite v sedanjik in prihodnjik.",
         [("!se zberejo; se bodo zbrali", "Po 1 točka.")]),
       ]),
    N(["besedne_vrste", "nepregibne"],
      "Preberite izpisano poved in rešite nalogo.\n\n//Z njim je 25. novembra 1909 le nekaj metrov nad tlemi prvič preletel __pičlih__ 60 metrov.//",
      [P(1, "Med katere besede spada podčrtana beseda?\n\nA Med samostalnike.\nB Med pridevnike.\nC Med predloge.\nČ Med medmete.",
         [("!B", "pičel, pičla, pičlo – pridevnik, ki se pregiba.")]),
       P(1, "S katerim členkom bi lahko zamenjali podčrtano besedo, da se pomen povedi ne bi spremenil?",
         [("!samo (le, zgolj, komaj)", "")]),
       ]),
    N(["podredje", "pretvorbe"],
      "Uokvirjena dela izpisane povedi razširite v odvisna stavka in podredno zloženi povedi napišite.\n\n"
      "//9. januarja pa se je Edvard **kljub neugodnemu vremenu** odločil za let.//\n//9. januarja pa se je Edvard kljub neugodnemu vremenu odločil **za let**.//",
      [P(3, "", [("!9. januarja pa se je Edvard odločil za let, čeprav je bilo vreme neugodno. 9. januarja pa se je Edvard odločil, da bo poletel.",
                  "Dopustni in predmetni odvisnik. 1 za vsako pretvorbo, 1 za jezik.")])]),
    N(["locila", "skupaj_narazen"],
      "Rešite pravopisno nalogo.",
      [P(1, "Kako bi avtorica še lahko napisala besedo //osemmetrski//?\n\nA 8 - metrski\nB 8-metrski\nC 8 – metrski\nČ 8–metrski",
         [("!B", "Števka in besedni del: stični vezaj brez presledkov.")]),
       P(1, "Zakaj je beseda //Avstro-Ogrska// napisana z vezajem?",
         [("!Ker je nastala iz priredne besedne zveze (Avstrija in Ogrska), sestavini sta enakovredni.", "")]),
       ]),
    N(["odprta", "publicisticna"],
      "Napišite predstavitev osebe.\n\nZamislite si, da sodelujete pri pripravi šolskega časopisa. Za rubriko Znani Slovenci napišite predstavitev "
      "Edvarda Rusjana. V besedilu ga opišite, označite ter navedite pomembne dogodke iz njegovega življenja in njegove dosežke. Pomagajte si s "
      "fotografijo v poli in podatki iz izhodiščnega besedila. Vaše besedilo naj obsega najmanj 100 besed.",
      [P(12, "", ["## Ustreznost besedilni vrsti (2 točki)",
                  ("Naslov, ki izraža temo (»Predstavitev« ni ustrezen naslov).", "1 točka."),
                  ("Obseg (vsaj 90 besed) in členitev na odstavke.", "1 točka."),
                  "## Vsebina (6 točk)",
                  ("Podatki o osebi: videz (postaven, brki, brada), družina (oče sodar, več otrok).", "Vsaj 4 podatki 2 točki, 3 ali 2 podatka 1 točka."),
                  ("Značaj: ustvarjalen, natančen, pogumen, dojemljiv za izzive.", "Vsaj 3 podatki 2 točki, 2 podatka 1 točka."),
                  ("Življenje in dosežki: rojen v Trstu, selitev v Zagreb, nesreča v Beogradu; prvi slovenski letalec, lastno kolo in letala.",
                   "Vsaj 4 podatki o obeh podtemah 2 točki; samo ena podtema največ 1 točka."),
                  "## Jezik in slog (4 točke)",
                  ("Jezikovna pravilnost: vsake 3 napake −1 točka.", "Do 2 točki."),
                  ("Slog: natančni podatki, opisovalno-pripovedovalno, enogovorno publicistično besedilo brez prvin uradnega pisma, brez ponavljanja.",
                   "Do 2 točki; jezik in slog le, če je za vsebino vsaj 3 točke."),
                  ("!Predstavitev osebe z naslovom, opisom videza in značaja, življenjskimi dogodki in dosežki.", "Druga besedilna vrsta 0 točk.")])]),
]

PRIMER_TVORBA = """**EDVARD RUSJAN (1886–1911)**

Edvard Rusjan je bil prvi slovenski motorni pilot. Izhajal je iz obrtniške družine z več otroki. Bil je postaven in čednega obraza, imel je brke in brado.

Že od mladih let sta ga odlikovali ustvarjalnost in natančnost. Bil je zagnan načrtovalec, konstruktor in graditelj letal, svoje iznajdbe pa je tudi sam preizkušal. Ni se bal izzivov, ampak je pogumno sledil svojim sanjam.

Naš prvi letalec se je rodil leta 1886 v Trstu. Kasneje so se Rusjanovi preselili v Gorico, kjer je oče odprl sodarsko delavnico. Edvard se je najprej ukvarjal s kolesarstvom in si celo sam izdelal kolo. Z bratom Jožetom je v Gorici izdelal več letal, nato pa sta delo nadaljevala v Zagrebu, kamor ju je povabil podjetnik Mihajlo Merćep. Njegovo pionirsko delo je odmevalo v Avstro-Ogrski in v sosednjih državah. Leta 1911 so letalo želeli predstaviti tudi v Beogradu. Rusjan gledalcev ni hotel razočarati, zato se je kljub slabemu vremenu odločil za polet. Med pristajanjem je strmoglavil in umrl."""

POLA2 = [
    I("vodena", "Irena Velikonja: NORMALNA DRUŽINA … PA KAJ ŠE! (odlomek, Ponočevanje)",
      "Prvoosebni pripovedovalec ponoči sliši kamenčke na oknu: brat Matej in sestra Tjaša se vračata s ponočevanja, Matej je pijan. Po prstih se "
      "splazi do vhodnih vrat, da bi jima odklenil, a se prižge luč in za njim stojita starša. Oče pobesni, ker je vso noč bedel, mama pa "
      "zaskrbljeno reče, da je treba Mateja spraviti v posteljo.",
      "Irena Velikonja: Normalna družina … Pa kaj še!. Ljubljana: Mladika, 2011, str. 57–59",
      ["Opredelite odlomek glede na književno zvrst in ga povzemite.",
       "Razložite problem v odlomku: Kako pripovedovalec doživlja nočno dogajanje? Kako skuša rešiti nastale težave? Kako na neprijetni dogodek "
       "gledajo starši? Citirajte poved, ki izraža očetov pogled na hčerino in sinovo ponočevanje.",
       "Povzemite ugotovitve in izrazite svoje mnenje o pripovedovalčevem ravnanju. Ob primeru iz življenja presodite, ali so si najstniki v "
       "kočljivi situaciji pripravljeni pomagati med seboj.",
       "Svoje besedilo ustrezno členite, pri pisanju upoštevajte slovnična in pravopisna pravila ter slogovno ustreznost."],
      ["## Uvod: zvrst (2) in povzetek (4)",
       ("Epika: mladinski roman, prvoosebni pripovedovalec (najmlajši otrok), humoren ton, dialog.", ""),
       ("Sestra in pijani brat se ponoči vrneta domov in ga zbudita; skuša jima tiho odpreti, a ga zasačita starša. Oče se razjezi, mama skrbi za Mateja.", ""),
       "## Jedro: razlaga (3 × 2) in citat (2)",
       ("Pripovedovalec: zaspan, zmeden, nato previden in napet; ko ga zasačijo, ne išče izgovorov.", "1. vprašanje."),
       ("Reševanje: po prstih se splazi mimo spalnice, hoče odkleniti vrata in zaščititi brata in sestro; ko ga zasačijo, pove resnico, "
        "nato hitro zapre vrata, da ne bi sosedje slišali.", "2. vprašanje."),
       ("Starša: oče je jezen in razočaran (vso noč je čakal), mama je zaskrbljena in skoraj sočutna.", "3. vprašanje."),
       ("Citat: »Celo noč bedim kot kakšen bedak in čakam, kdaj se bosta mali pijanduri priklatili domov!«", "»Kam smo prišli!« je le delno ustrezen."),
       "## Sklep: povzetek, mnenje, presoja s primerom (po 2)",
       ("Povzetek: solidarnost med sorojenci trči ob skrb in jezo staršev.", ""),
       ("Mnenje: ravnal je iz lojalnosti, a s tem bi le prikril težavo; pijan brat potrebuje pomoč odraslih.", ""),
       ("Presoja s primerom: najstniki si pogosto pomagajo (pokličejo prevoz, pospremijo prijatelja domov), včasih pa se umaknejo iz strahu pred posledicami.",
        "Primer opišeš, ne le omeniš."),
       (None, "Vsaj 400 besed, uvod–jedro–sklep v odstavkih.")],
      "Po navodilih RIC: zvrst, povzetek; razlaga doživljanja (zaspanost, previdnost, zasačenost), reševanja težav (tiho odpiranje vrat, "
      "iskrenost) in pogleda staršev (očetova jeza, mamina skrb); citat »Celo noč bedim kot kakšen bedak in čakam, kdaj se bosta mali pijanduri "
      "priklatili domov!«; povzetek, mnenje, presoja s primerom; členitev, jezik.",
      "knjizevnost_druga_polovica"),
    I("samostojna", "Stella Kos: KOZARČEK PREVEČ (odlomek)",
      "Mati Tanja na hodniku pred sosedo izve, da je mlajša hči Izabella noseča tik pred sprejemnimi izpiti. Hčer zmerja, jo udari s torbico in "
      "ji prisoli zaušnico, čeprav jo starejša hči Gabriella poskuša zadržati. Izabella reče, da je polnoletna, mati pa jo nažene od doma; "
      "Izabella zbeži, Gabriella teče za njo.",
      "Stella Kos: Kozarček preveč. Bevke: Smar-team, 2011, str. 89–91",
      "Opredelite odlomek glede na književno zvrst in ga povzemite. Izberite problem oziroma prvino odlomka in ga/jo razložite. Razlago utemeljite s "
      "primerom iz odlomka. Povzemite ugotovitve in napišite svoje mnenje o problemu oziroma prvini v odlomku in na splošno. Mnenje utemeljite s "
      "primerom iz lastnih ali tujih izkušenj ali iz kakega drugega književnega besedila. Svoje besedilo ustrezno členite, pri pisanju upoštevajte "
      "pravopisna in slovnična pravila ter slogovno ustreznost. Interpretacijo lahko tudi izvirno naslovite.",
      ["## Uvod: zvrst (2) in povzetek (4)",
       ("Epika (mladinski roman) z dramatičnimi prvinami: napet dialog, prepir.", ""),
       ("Mati izve za hčerino nosečnost, jo zmerja in udari, starejša hči jo brani, mati mlajšo nažene od doma in ta zbeži.", ""),
       "## Jedro: problem (3), razlaga (3), citat (2)",
       ("Problem: materino (ne)sprejemanje hčerine nosečnosti.", "Osrednji problem 3 točke; nasilje ali sramota 2; nenačrtovana nosečnost le 1."),
       ("Razlaga: mati misli predvsem na svojo sramoto (»največja sramota na Brezovici«), ne na hčerino stisko; namesto podpore izbere nasilje in "
        "zavrnitev, hči ostane sama, ko najbolj potrebuje pomoč.", ""),
       ("Citat: »Ne vidiš, da mi je uničila življenje in poskrbela za največjo sramoto na Brezovici?!« ali »To si mi nalašč naredila! Samo da bi me uničila!«", ""),
       "## Sklep: povzetek, mnenje, presoja, primer (po 2)",
       ("Povzetek: mati iz jeze in strahu pred mnenjem okolice zavrže hčer.", ""),
       ("Mnenje: nasilje ni nikoli rešitev; hči potrebuje oporo, odločitve pa so zdaj njene.", ""),
       ("Presoja: starši se ob nepričakovanih novicah pogosto najprej odzovejo čustveno; pomembno je, da se po prvem šoku pogovorijo.", ""),
       ("Primer: opišeš znan primer iz okolice, ko je družina mlado mamo kljub začetnemu šoku podprla, ali primer iz drugega književnega besedila.", "")],
      "Po navodilih RIC: zvrst, povzetek; osrednji problem materino sprejemanje hčerine nosečnosti (2 točki za materin odnos do hčera, nasilje, "
      "sramoto), jasna razlaga in ustrezen citat (»Ne vidiš, da mi je uničila življenje in poskrbela za največjo sramoto na Brezovici?!«, "
      "»Prasica nehvaležna!«); povzetek, mnenje, splošna presoja s primerom; členitev, jezik.",
      "knjizevnost_druga_polovica"),
]
