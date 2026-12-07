# Slovenščina, poklicna matura, spomladanski rok 2022 (P221-A101-1-1, P221-A101-1-2). Naloge RIC, rešitve po navodilih
# za ocenjevanje P221-A101-1-3; razlage in načrti interpretacij so naši.
LETO, ROK, DATUM = 2022, "spomladanski", "ponedeljek, 30. maj 2022"
_R = "https://www.ric.si/mma/"
RIC = {1: _R + "P221-A101-1-1.pdf/2022101108045032/?m=1665468290", 2: _R + "P221-A101-1-2.pdf/2022101107541535/?m=1665467655",
       "ocenjevanje": _R + "P221-A101-1-3.pdf/2022101107541458/?m=1665467654"}

PRILOGA = ("Cenimo in negujmo, kar imamo!",
           "Dušan Waldhütter, urednik Kvadratov",
           "Prirejeno po: Kvadrati, tedenska oglasna priloga časnika Večer, 25. 3. 2019",
           "Ob svetovnem dnevu voda (22. marec) avtor opozori, da pravico do vode jemljemo kot samoumevno, čeprav škodljivi posegi v okolje "
           "povzročajo podnebne spremembe, poplave, suše in onesnaženje. Predstavi letošnje geslo (okoljske rešitve, ki jih ponuja narava: "
           "pogozdovanje, povrnitev rek v struge, obnova mokrišč), podatke o 2,1 milijarde ljudi brez dostopa do pitne vode in o ranljivih "
           "skupinah, nato pa slovensko raziskavo, po kateri mlajši bolj varčujejo s toplo vodo. Sklene, da smo lahko srečni, ker živimo v Sloveniji. "
           "Ob besedilu je fotografija.")

POLA1 = [
    N(["razclemba", "sporazumevanje"],
      "Poved ustrezno dopolnite s podatki o okoliščinah sporočanja in odgovorite na vprašanje.\n\n//Besedilo avtorja …… je bilo objavljeno dne …… v "
      "prilogi ……, ki izhaja vsak …… .//\n\nKaj je avtorja spodbudilo, da je napisal izhodiščno besedilo?",
      [P(3, "", [("!Dušana Waldhütterja; 25. 3. 2019; Kvadrati (časnika Večer); teden. Spodbudil ga je svetovni dan voda (22. marec).",
                  "Dopolnitve: 4 pravilne 2 točki, 3 ali 2 pravilni 1 točka; povod 1 točka.")])]),
    N(["razclemba", "publicisticna"],
      "Obkrožite DA, če trditev o izhodiščnem besedilu drži, ali NE, če ne drži.\n\n– Besedilo je namenjeno strokovni javnosti. DA / NE\n"
      "– V naslovu je neposredno izražena tema besedila. DA / NE\n– Naslov povzema avtorjevo mnenje o temi. DA / NE\n"
      "– Priložena fotografija omogoča, da si lažje predstavljamo temo besedila. DA / NE",
      [P(2, "", [("!NE, NE, DA, NE", "4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")])]),
    N(["razclemba", "sporazumevanje"],
      "S katerim prevladujočim namenom je sporočevalec tvoril besedilo?\n\nSporočevalec je besedilo tvoril predvsem, da bi\n"
      "A bralcem predstavil, katere aktivnosti so potekale ob svetovnem dnevu voda.\nB bralcem predstavil rezultate slovenske raziskave o energetski učinkovitosti.\n"
      "C vplival na mnenje bralcev o tem, kako pomembno je ravnanje s pitno vodo.\nČ pozval bralce, naj po svoje obeležijo svetovni dan voda.",
      [P(1, "", [("!C", "")])]),
    N(["razclemba"],
      "Določite ubeseditveno stališče v besedilu tako, da podčrtate ustrezno rešitev ob vsaki poševnici.\n\n"
      "//Avtor se v besedilu razodeva / ne razodeva, torej je besedilo subjektivno / objektivno.//",
      [P(1, "", [("!razodeva; subjektivno", "Npr. »hvala bogu«, »smo lahko vsi skupaj zelo srečni«. Točka za obe.")])]),
    N(["publicisticna"],
      "V katero besedilno vrsto spada izhodiščno besedilo?\n\nA strokovno poročilo.\nB publicistično poročilo.\nC reportaža.\nČ komentar.\nD ocena.",
      [P(1, "", [("!Č", "Avtor izraža in utemeljuje svoje mnenje o aktualni temi.")])]),
    N(["razclemba", "povezanost"],
      "Podteme razvrstite v ustrezno zaporedje, kot si sledijo v besedilu. Na črtice napišite številke 1–4.\n\n…… ravnanje s pitno vodo na Slovenskem\n"
      "…… nedostopnost pitne vode po svetu\n…… odnos do pitne vode in njegove posledice\n…… prizadevanja ob letošnjem svetovnem dnevu voda",
      [P(2, "", [("!4; 3; 1; 2", "4 pravilne 2 točki, 3 ali 2 pravilni 1 točka.")])]),
    N(["razclemba"],
      "Preberite 1. odstavek (//Vsako leto …//). V smiselno povezanih povedih odgovorite, kaj pomeni avtorjeva navedba, da pravico do pitne vode "
      "obravnavamo kot samoumevno, katere posledice ima naše neodgovorno obnašanje in kaj avtor meni o preskrbi s pitno vodo v prihodnosti.",
      [P(4, "", [("!Navajeni smo, da voda vedno priteče iz pipe, in ne pomislimo, da bi je lahko zmanjkalo. Zato nepremišljeno posegamo v okolje, "
                  "kar povzroča podnebne spremembe, poplave, suše in onesnaženje voda. Avtor meni, da bo dostop do pitne vode vse težje zagotoviti.",
                  "Po 1 točka za vsak del odgovora, 1 za jezik.")])]),
    N(["razclemba"],
      "Naštejte štiri vzroke za pomanjkanje pitne vode, ki jih navaja avtor.",
      [P(2, "", [("!podnebne spremembe; suše; onesnaženje voda; dotrajana vodna infrastruktura", "Tudi poplave, neprečiščene odpadne vode. "
                                                                                              "4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")])]),
    N(["razclemba", "podredje"],
      "Ustrezno dopolnite povedi s podatki iz besedila.\n\n//Ob letošnjem svetovnem dnevu voda se odgovorni trudijo, da bi …… .\n"
      "Naravno ravnovesje v vodnem krogu lahko ponovno vzpostavimo, če …… .\nSkoraj dve milijardi ljudi voda, ki jo pijejo, ogroža, ker …… .//",
      [P(3, "", [("!ljudi opozorili na okoljske rešitve, ki jih ponuja narava; bomo pogozdovali (obnovili mokrišča, povrnili reke v struge); "
                  "viri niso zaščiteni pred onesnaženjem", "Po 1 točka.")])]),
    N(["razclemba"],
      "Avtor v 3. odstavku (//Danes kar …//) izpostavi tudi ranljive skupine, kot so npr. otroci in invalidi. Zakaj so ti pri oskrbi s pitno vodo med "
      "najbolj ogroženimi?\n\nA običajno živijo na odročnih krajih in nimajo dosti stikov z drugimi skupnostmi …\nB sami nimajo dovolj znanja, sposobnosti "
      "in denarja …\nC jim tudi pri oskrbi s pitno vodo priznavamo manj pravic v primerjavi z drugimi oz. so zapostavljeni.",
      [P(1, "", [("!C", "Spregledani, zapostavljeni, diskriminirani.")])]),
    N(["razclemba", "frazemi"],
      "Preberite zadnji odstavek (//Ko spoznavamo vse to …//) in rešite nalogo.",
      [P(1, "Kaj avtor izrazi z besedno zvezo, da //na mladih svet stoji//?", [("!Da je prihodnost odvisna od mladih.", "")]),
       P(1, "Na kateri podatek se pri tem sklicuje?", [("!Mlajši anketiranci so energetsko učinkovitejši (91 odstotkov varčuje s toplo vodo).", "")]),
       ]),
    N(["razclemba"],
      "Avtor besedilo zaključi s povedjo //Smo pa lahko vsi skupaj zelo srečni, da smo rojeni v Sloveniji in da živimo prav tu.//",
      [P(1, "Navedite argument, s katerim to mnenje utemelji.", [("!V Sloveniji skoraj nimamo težav pri oskrbi z vodo.", "")]),
       P(2, "Se strinjate z avtorjevim mnenjem? Svoj odgovor utemeljite v povedi/povedih.",
         [("!Strinjam se, saj le odprem pipo in imam čisto pitno vodo, česar marsikje po svetu nimajo.", "1 za utemeljeno mnenje, 1 za jezik.")]),
       ]),
    N(["prevzete", "pomen"],
      "Vsako prevzeto besedo povežite z njeno razlago.\n\n…… infrastruktura\n…… inovativen\n…… marginaliziran\n…… avtohton\n\n"
      "1 po izvoru od tam, kjer biva, prvoten\n2 temeljne naprave, objekti, ki omogočajo gospodarsko dejavnost določene skupnosti\n3 samostojen, samoupraven\n"
      "4 nanašajoč se na izboljšanje, izpopolnitev, uvedbo česa novega\n5 odrinjen, potisnjen na rob družbenega dogajanja, življenja",
      [P(2, "", [("!2; 4; 5; 1", "4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")])]),
    N(["slovarji", "samostalnik", "naglas"],
      "Preberite odlomek iz slovarskega sestavka in rešite nalogo.",
      [P(None, "", slika=slovar(
          "**vôda** -e tudi -é ž, tož. ed. v prislovni predložni zvezi tudi vódo (ó)\n1. naravna prozorna tekočina brez barve, vonja in okusa: //voda "
          "hlapi, kaplja, teče, zmrzne// /…/\n2. tudi mn. ta tekočina kot reka, jezero, morje: //voda dere, klokota, šumlja; vode naraščajo, upadajo// /…/\n"
          "3. ta tekočina kot osnovna sestavina sadežev, plodov /…/\n4. tekočina, ki jo izločajo ledvice; seč, urin /…/\n5. navadno s prilastkom vodna ali "
          "vodi podobna raztopina, ki se uporablja kot sredstvo za nego, razkuževanje zlasti kože /…/")),
       P(2, "V katerem slovarskem pomenu je rabljena beseda //voda// v posamezni povedi?\n\n//Svetovni dan voda je 22. marca.// ……\n"
            "//Pitna voda ni vsem enako dostopna.// ……", [("!2; 1", "Vode = reke, jezera, morja; pitna voda = tekočina. Po 1 točka.")]),
       P(1, "Določite, ali je samostalnik //voda// v besedni zvezi števni ali neštevni.\n\nsvetovni dan voda – števni / neštevni\npitna voda – števni / neštevni",
         [("!števni; neštevni", "Točka za obe.")]),
       P(1, "V obeh besednih zvezah (//svetovni dan voda//, //pitna voda//) označite naglašeni samoglasnik.",
         [("!vodá (rodilnik množine); vôda", "Rodilnik množine je naglašen na končnici. Točka za obe.")]),
       ]),
    N(["besedotvorje", "pomenska_razmerja"],
      "Prečrtajte tri besede, ki ne sodijo v isto besedno družino kot beseda //voda//.\n\n//vodenka · sovoditelj · zavod · povodenj · prevodnik · vodnar · odvodnjavati//",
      [P(2, "", [("!sovoditelj, zavod, prevodnik", "Te so iz glagola voditi (koren vod- v drugem pomenu). 3 pravilne 2 točki, 2 pravilni 1 točka.")])]),
    N(["besedotvorje"],
      "Rešite besedotvorno nalogo.",
      [P(2, "Tvorite besedi, ki ustrezata danima skladenjskima podstavama.\n\ntak, ki je za varstvo vode → ……\nto, kar meče vodo → ……",
         [("!vodovarstven; vodomet", "Po 1 točka.")]),
       P(1, "V katero besedotvorno vrsto sodita obe tvorjenki?\n\nA izpeljanki.\nB zloženki.\nC sestavljenki.\nČ sklopa.", [("!B", "Dve polnopomenski podstavi.")]),
       ]),
    N(["glagol"],
      "Podčrtana glagola v povedi postavite v sedanjik.\n\n//Tako __bomo pripomogli__ k izboljšanju zdravja ljudi, mnogim pa celo __omogočili__ preživetje.//",
      [P(1, "", [("!pripomoremo; omogočimo", "Točka za obe.")])]),
    N(["stavcni_cleni"],
      "V vsaki povedi podčrtajte osebek.\n\n//Danes kar 2,1 milijarde ljudi nima dostopa do pitne vode.//\n"
      "//Marginalizirane skupine žensk, otrok, avtohtonih skupnosti, invalidnih oseb in mnogi drugi so pri zagotavljanju oskrbe z vodo pogosto "
      "spregledani, zapostavljeni ali diskriminirani.//",
      [P(2, "", [("!2,1 milijarde ljudi; marginalizirane skupine žensk, otrok, avtohtonih skupnosti, invalidnih oseb in mnogi drugi", "Po 1 točka.")])]),
    N(["povezanost", "pridevnik"],
      "Preberite povedi in rešite nalogo.\n\n//Kar 91 odstotkov oseb, ki zapirajo toplo vodo, prihaja iz najmlajše skupine. Najmanjši delež pa __jih__ je iz najstarejše "
      "skupine, v kateri so bili starejši od 65 let.//",
      [P(1, "Na katero besedo ali besedno zvezo v prvi povedi se navezuje podčrtani zaimek?", [("!oseb (ki zapirajo toplo vodo)", "")]),
       P(1, "Zaimek //jih// postavite v imenovalnik.", [("!oni (one)", "")]),
       P(2, "Pridevnikoma //najmanjši// in //najmlajše// določite stopnjo in pripišite obliko v osnovniku.",
         [("!presežnik; majhni; mlade", "1 za stopnjo, 1 za obe obliki.")]),
       ]),
    N(["podredje", "priredje", "pretvorbe"],
      "Preberite poved in rešite nalogo.\n\n//**Čeprav voda predstavlja odločilen člen v igri življenja ali smrti**, ji nemalokrat posvečamo premalo pozornosti.//",
      [P(1, "Katera vrsta odvisnika je označena v povedi?\n\nA vzročni odvisnik\nB predmetni odvisnik\nC dopustni odvisnik\nČ pogojni odvisnik", [("!C", "")]),
       P(2, "Poved pretvorite v priredno zloženo.",
         [("!Voda predstavlja odločilen člen v igri življenja ali smrti, vendar ji nemalokrat posvečamo premalo pozornosti.", "Protivno priredje. 1 za pretvorbo, 1 za jezik.")]),
       ]),
    N(["napake", "zacetnica", "locila"],
      "V besedilu odpravite šest pravopisnih napak.\n\n//Nekaj dni po dnevu žena in Gregorjevem obeležujemo tudi svetovni dan voda. To priložnost iskoristimo, da "
      "opozorimo na miljone ljudi po svetu, ki nimajo dostopa do pitne vode. Ta je življensko pomembna in dobro je da večina vprašanih pri nas varčuje z toplo vodo.//",
      [P(2, "", [("!gregorjevem; izkoristimo; milijone; življenjsko; dobro je, da; s toplo vodo",
                  "Gregorjevo je ime praznika (mala začetnica); izkoristiti (iz-); s pred nezvenečim t. Brez napak 2 točki, 1 ali 2 napaki 1 točka.")])]),
    N(["odprta", "uradna"],
      "Napišite uradno prošnjo.\n\nZamislite si, da ste Miha/Maja Novak, član/-ica ekokrožka na Srednji trgovski šoli Maribor (Mladinska ulica 14, "
      "2000 Maribor). Ob svetovnem dnevu voda boste na šoli priredili okroglo mizo na temo Voda je življenje. Za sodelovanje na njej prosite Uršo "
      "Kragelj, ambasadorko Slovenskega društva za zaščito voda (Hajdrihova ulica 19, 1000 Ljubljana), ki je svetovna mladinska prvakinja v kajaku "
      "na divjih vodah in si aktivno prizadeva za izboljšanje stanja slovenskih tekočih in drugih voda. Pri pisanju prošnje si lahko pomagate tudi z "
      "izhodiščnim besedilom.",
      [P(12, "", ["## Ustreznost besedilni vrsti (4 točke)",
                  ("Naslov sporočevalca in naslovnika, kraj in datum.", "2 točki."),
                  ("Zadeva s temo (Prošnja za sodelovanje …) in spoštljiv nagovor.", "1 točka za obe."),
                  ("Pozdrav in podpis z vlogo (član ekokrožka).", "1 točka za obe."),
                  "## Vsebina (4 točke)",
                  ("Kdaj (datum, ura) in kje bo okrogla miza.", "1 točka."),
                  ("Naslov ali tema okrogle mize (Voda je življenje).", "1 točka."),
                  ("Utemeljitev: zakaj prav ona, kaj naj predstavi, kaj bi obisk pomenil dijakom.", "2 navedbi 2 točki, 1 navedba 1 točka."),
                  "## Jezik in slog (4 točke)",
                  ("Jezikovna pravilnost: vsaki 2 napaki −1 točka.", "Do 2 točki."),
                  ("Slog: resnični podatki, spoštljiv nagovor (ne »Draga Urša!«), brez ponavljanja in zastranitev, objektivnost.",
                   "Do 2 točki; le, če je za vsebino vsaj 3 točke."),
                  ("!Uradna prošnja z glavo, zadevo, nagovorom, podatki o okrogli mizi, utemeljitvijo, pozdravom in podpisom.",
                   "Uradno vabilo: 0 za vsebino in slog; druga vrsta 0 točk.")])]),
]

PRIMER_TVORBA = """Miha Novak
Srednja trgovska šola Maribor
Mladinska ulica 14
2000 Maribor
Maribor, 20. 2. 2022

Urša Kragelj
Slovensko društvo za zaščito voda
Hajdrihova ulica 19
1000 Ljubljana

**Prošnja za sodelovanje na okrogli mizi**

Spoštovana gospa Kragelj!
@@
Na naši šoli bomo ob svetovnem dnevu voda pripravili okroglo mizo z naslovom Voda je življenje. Potekala bo v torek, 22. 3. 2022, ob 16. uri v avditoriju šole.

Ker ste ambasadorka Slovenskega društva za zaščito voda, vas prosimo, da bi na okrogli mizi sodelovali kot gostja. Želimo si, da bi dijakom predstavili svoje prizadevanje za izboljšanje stanja slovenskih tekočih in drugih voda. Dijaki bi se vašega obiska še posebej razveselili, saj ste svetovna mladinska prvakinja v kajaku na divjih vodah.
@@
Zahvaljujemo se vam za odgovor in vas lepo pozdravljamo.

Miha Novak,
član ekokrožka"""

POLA2 = [
    I("vodena", "Vinko Möderndorfer: NAVODILA ZA SREČO (odlomek, Brez doma)",
      "Prostovoljec v zavetišču za brezdomce sprejme deložirano družino s štirimi otroki, ki prosi za prenočišče. Kljub polnim zmogljivostim se "
      "nasmehne in obljubi, da bodo vse uredili. Ponudi jim večerjo, a oče dvakrat odvrne, da so že jedli, čeprav prostovoljec vidi, da je "
      "najmlajši sin lačen.",
      "Vinko Möderndorfer: Navodila za srečo. V: Začetek zgodbe. Ljubljana: Cankarjeva založba, 2018, str. 17–19",
      ["Opredelite odlomek glede na književno zvrst in ga povzemite.",
       "Razložite problem v odlomku: Zakaj prostovoljec družino sprejme z nasmehom? Kaj opazi v vedenju družinskih članov? Kaj ga vznemiri pri "
       "očetu? Citirajte poved, iz katere je razvidno, kako si razlaga njegovo odločitev, da ne bodo jedli.",
       "Povzemite ugotovitve in izrazite svoje mnenje o očetovi odločitvi. Ob primeru iz življenja presodite, kako pomembno je človeku lastno dostojanstvo.",
       "Svoje besedilo ustrezno členite, pri pisanju upoštevajte slovnična in pravopisna pravila ter slogovno ustreznost."],
      ["## Uvod: zvrst (2) in povzetek (4)",
       ("Epika: kratka zgodba, pripovedovalec v 3. osebi skozi prostovoljčev pogled.", ""),
       ("Deložirana družina prosi za prenočišče; prostovoljec jih prijazno sprejme, oče zavrne hrano.", ""),
       "## Jedro: razlaga (3 × 2) in citat (2)",
       ("Nasmeh: izkušnje so ga naučile, da mora ljudem v stiski vliti upanje (»Vse bomo uredili«), ne da bi jih ponižal.", "1. vprašanje."),
       ("Vedenje družine: urejeni, a izčrpani; mati zaskrbljena, deklica molči in stiska knjigo, deček ponosno nosi torbo in gleda hrano.", "2. vprašanje."),
       ("Oče: zavrne hrano, čeprav so lačni; prostovoljec v tem vidi ponos.", "3. vprašanje."),
       ("Citat: »Ljudje tako težko priznajo, da so lačni.«", "»Ni bil prepričan, da je to res.« je le delno ustrezen."),
       "## Sklep: povzetek, mnenje, presoja s primerom (po 2)",
       ("Povzetek: tudi v največji stiski človek varuje svoje dostojanstvo.", ""),
       ("Mnenje: očetov ponos razumem, a otroci bi hrano potrebovali.", ""),
       ("Presoja s primerom: ljudje v stiski pogosto ne prosijo za pomoč iz sramu; opišeš primer.", "Primer opišeš."),
       (None, "Vsaj 400 besed, uvod–jedro–sklep v odstavkih.")],
      "Po navodilih RIC: zvrst, povzetek; razlaga prostovoljčevega nasmeha, vedenja družinskih članov in očetove zavrnitve; citat »Ljudje tako "
      "težko priznajo, da so lačni.«; povzetek, mnenje o očetovi odločitvi, presoja o dostojanstvu s primerom; členitev, jezik.",
      "knjizevnost_druga_polovica"),
    I("samostojna", "Tanja Mastnak: ALTERNATIVNI UKREP (odlomek)",
      "Prvoosebna pripovedovalka, najstnica, na vrhu gore očetu prizna izostanke, prerivanje s sošolko in obtožbo prepisovanja. Oče se razburi le "
      "zaradi enke iz biologije, nato jo spodbuja, naj se uči za točke za vpis. Ona ve, da ji je namenil medicino ali pravo, a se je odločila za "
      "francoščino in čaka pravi trenutek, da staršema to pove.",
      "Tanja Mastnak: Alternativni ukrep. Dob: Založba Miš, 2020, str. 68–70",
      "Opredelite odlomek glede na književno zvrst in ga povzemite. Izberite problem oziroma prvino odlomka in ga/jo razložite. Razlago utemeljite s "
      "primerom iz odlomka. Povzemite ugotovitve in napišite svoje mnenje o problemu oziroma prvini v odlomku in na splošno. Mnenje utemeljite s "
      "primerom iz lastnih ali tujih izkušenj ali iz kakega drugega književnega besedila. Svoje besedilo ustrezno členite, pri pisanju upoštevajte "
      "pravopisna in slovnična pravila ter slogovno ustreznost. Interpretacijo lahko tudi izvirno naslovite.",
      ["## Uvod: zvrst (2) in povzetek (4)",
       ("Epika: mladinski roman, prvoosebna pripovedovalka, sleng in ironija.", ""),
       ("Hči očetu na izletu prizna težave v šoli; oče skrbi le za ocene in njen vpis, ona pa skrivno načrtuje drugačen študij.", ""),
       "## Jedro: problem (3), razlaga (3), citat (2)",
       ("Problem: odločanje staršev o življenju otrok (svoboda otrok pri odločitvah).", "Osrednji problem 3 točke; visoka pričakovanja, odnos oče–hči 2; ocene 1."),
       ("Razlaga: oče ima za hčer izdelan načrt (medicina ali pravo) kot vzpon po družbeni lestvici; hči si želi svoje poti in čaka polnoletnost.", ""),
       ("Citat: »Tako in tako sem vedela, kateri študij je splaniral zame.«", ""),
       "## Sklep: povzetek, mnenje, presoja, primer (po 2)",
       ("Povzetek: starševska pričakovanja trčijo ob otrokovo željo po samostojnosti.", ""),
       ("Mnenje: starši naj svetujejo, odloči pa naj mladostnik.", ""),
       ("Presoja: študij po volji staršev pogosto vodi v nezadovoljstvo.", ""),
       ("Primer: opišeš znanca, ki je zamenjal študij, ker ga je izbral zaradi staršev.", "")],
      "Po navodilih RIC: zvrst, povzetek; osrednji problem odločanje o življenju svojih otrok oz. svoboda otrok pri odločitvah (2 točki za visoka "
      "pričakovanja staršev, odnos med očetom in hčerjo), razlaga in citat (»Tako in tako sem vedela, kateri študij je splaniral zame.«); povzetek, "
      "mnenje, presoja s primerom; členitev, jezik.",
      "knjizevnost_druga_polovica"),
]
