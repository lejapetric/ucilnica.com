# Zdravstvena nega, poklicna matura, jesenski rok 2025 (P252-S301-1-1). Naloge RIC, rešitve po navodilih za
# ocenjevanje P252-S301-1-3; razlage so naše.
LETO, ROK = 2025, "jesenski"
DATUM = "torek, 26. avgust 2025"
MINUT = 110
TOCKE = (35, 35)
RIC = {
    "pola": "https://www.ric.si/mma/P252-S301-1-1.pdf/2026040909045496/?m=1775718294",
    "ocenjevanje": "https://www.ric.si/mma/P252-S301-1-3.pdf/2026040909045491/?m=1775718294",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

DEL1 = [
    M(ZA, "Kaj je značilno za dispnejo?", ["Ritem je nepravilen, z obdobji apneje in hiperventilacije.", "Dihanje je naporno in težko, pacient diha s pomožnimi dihalnimi mišicami.",
                                          "Piskajoče dihanje zaradi zožitve dihalnih poti.", "Dihanje je plitvo in počasno."], "B", "A je Cheyne-Stokesovo dihanje, C stridor ali piskanje, D hipoventilacija."),
    M(STA, "Kaj je značilno za urgentno urinsko inkontinenco?", [
        "Nehoteno izločanje manjših količin iz polnega mehurja, šibek curek, po kapljicah.", "Nehoteno izločanje, ker zaradi oslabelosti ne pride do stranišča.",
        "Nehoteno izločanje pri dvigovanju bremen, smejanju, kihanju.", "Nenadna močna potreba po uriniranju zaradi prekomerno aktivnega mehurja."], "D",
      "A je inkontinenca zaradi prepolnega mehurja, B funkcionalna, C stresna."),
    M(INT, "Kako imenujemo delno ohromitev leve polovice telesa?", ["Levostranska hemipareza.", "Levostranska hemiplegija.", "Levostranska parapareza.", "Levostranska paraplegija."], "A",
      "Hemi- pomeni polovica telesa, para- obe nogi; pareza je delna, plegija popolna ohromitev."),
    M(ZA, "Po čem prepoznamo narkolepsijo?", ["Med spanjem za kratek čas preneha dihati.", "Med spanjem čuti mravljinčenje v nogah.", "Čez dan je prekomerno zaspan in za kratek čas zaspi ob neobičajnem času.",
                                              "Čez dan je prekomerno aktiven, zvečer težko zaspi."], "C", "Narkolepsija je motnja spanja s prekomerno dnevno zaspanostjo in nenadnimi kratkimi epizodami spanja."),
    M(POS, "Katera farmacevtska oblika je predpisana z okrajšavo supp.?", ["Svečka.", "Kapljice.", "Emulzija.", "Suspenzija."], "A", "Suppositorium je svečka."),
    M(PP, "Kateri znaki se pojavijo pri obtolčenini možganov?", [
        "Zavest ni motena, motnje vida in sluha, iz nosu in ušesa izteka kri, očalni hematom.", "Nezavest ves čas, razširjena zenica na strani poškodbe, hemipareza na nasprotni strani.",
        "Izguba zavesti do 30 minut, slabost, bruhanje, glavobol, ne spominja se dogodka.", "Nezavest dlje kot 30 minut, motnje govora, zmedenost, amnezija, znaki povišanega intrakranialnega tlaka."], "D",
      "A opisuje zlom lobanjske baze, B krvavitev v lobanji, C pretres možganov."),
    M(INT, "Kateri obrok je primeren za pacienta s hipertenzijo?", ["Porova juha, ocvrti svaljki, svinjski zrezek v omaki, paradižnikova solata.", "Korenčkova juha, kuhana govedina, ajdova kaša z zelenjavo, zelena solata.",
                                                                  "Zelenjavna juha, svinjska pečenka, pražen krompir, mešana solata.", "Jota s suho klobaso, kruh, palačinke z orehi."], "B",
      "Kuhano pusto meso in zelenjava brez ocvrtega in suhomesnatih izdelkov."),
    M(INT, "Kaj je značilno za papulo?", ["Mehurček z bistro tekočino.", "Mehurček z gnojno tekočino.", "Sprememba z drugačno pigmentacijo od okolice.",
                                        "Čvrsta eflorescenca nad ravnjo kože iz celičnega infiltrata ali epidermalnih celic."], "D", "A je vezikula, B pustula, C makula."),
    M(ZO, "Kakšne so telesne značilnosti zdravega novorojenčka takoj po rojstvu?", [
        "Prsni koš kratek in širok, rebra vzdolžno, trebuh trd, malo podkožnega maščevja, kratki nohti.",
        "Prsni koš kratek in ozek, prsnica štrli, koža prosojna, malo maščevja, nohti ne preraščajo konic prstov.",
        "Prsni koš sodčast, rebra vodoravno, dojke otekle, trebuh izbočen, podkožno maščevje dobro razvito, nohti preraščajo konice prstov.",
        "Prsni koš dolg in širok, prsnica in trebuh ugreznjena, koža prosojna z veliko maščevja."], "C", "B opisuje nedonošenčka."),
    M(ZO, "Kateri nevarnosti je izpostavljen otrok pri epileptičnem napadu?", ["Afaziji.", "Poškodbi.", "Vročinskim krčem.", "Hipertermiji."], "B", "Med krči lahko pade ali se udari."),
    M(STA, "Kako imenujemo starost glede na delovanje telesnih funkcij in celičnih procesov?", ["Sociološka.", "Kronološka.", "Biološka.", "Psihološka."], "C", "Kronološka starost je število let."),
    M(KIR, "Rana zaradi izločka in možnosti okužbe ni takoj zašita; če okužbe ni, jo zašijejo po 3 do 5 dneh. Za katero celjenje gre?", ["Odloženo primarno celjenje.", "Odloženo sekundarno celjenje.", "Primarno celjenje.", "Sekundarno celjenje."], "A",
      "Imenujemo ga tudi terciarno celjenje."),
    K(INT, 2, "DA ali NE? (1) Pri povišanem krvnem tlaku po navodilu apliciramo antihistaminik. (2) Pri hipotenziji svetujemo manjše, pogoste obroke z manj ogljikovimi hidrati. "
              "(3) Pri sputumu opazujemo količino, konsistenco, barvo, vonj in primesi. (4) Pri hipoventilaciji se pojavita hiperkapnija in hipoksemija.",
      "NE, DA, DA, DA", "Za hipertenzijo dajemo antihipertenzive; antihistaminiki so za alergije."),
    K(INT, 2, "DA ali NE? (1) Pri možganski kapi se pogosto pojavita afazija in disfagija. (2) Pri miokardnem infarktu bolečina popusti v mirovanju ali po nitroglicerinu. "
              "(3) Pri holecistolitiazi so kamni v žolčniku ali žolčevodih. (4) Pri apendicitisu je značilna bolečina pod desnim rebrnim lokom, ki se širi v desno ramo.",
      "DA, NE, DA, NE", "Bolečina, ki popusti po nitroglicerinu, je angina pektoris; pri infarktu ne. Bolečina pod desnim rebrnim lokom je značilna za žolčnik, pri apendicitisu je desno spodaj."),
    K(ZA, 1, "Povežite (1 hipotermija, 2 hipertermija, 3 stridor, 4 ortopneja): oteženo dihanje leže, sede manj naporno; počasno okorno gibanje, zaspanost, hladna koža; sikajoči in piskajoči šumi zaradi zožitve dihalnih poti; "
             "glavobol, bolečine v mišicah, rdeča topla koža, lesk oči.", "4, 1, 3, 2", ""),
    K(ZA, 1, "Povežite ukrepe s težavo (1 meteorizem, 2 diareja, 3 obstipacija, 4 urinska inkontinenca): veliko vlaknin, tekočina, gibanje, trebušne vaje, laksativ; anogenitalna nega, menjava predloge, vaje medeničnega dna; "
             "anogenitalna nega, zaščitno mazilo, tekočina, nadomeščanje elektrolitov; lahka hrana, manj vlaknin, črevesna cevka.", "3, 4, 2, 1", ""),
    K(VAR, 1, "Povežite pripomoček (1 vrtljivi krožnik, 2 deska za presedanje, 3 široki trak, 4 sobno dvigalo): premikanje s potiskom in drsenjem na voziček; pacient stopi nanj in se zasuka; "
              "hidravlično dvigovanje negibljivega pacienta; pomikanje proti vzglavju postelje.", "2, 1, 4, 3", ""),
    K(VAR, 1, "Povežite odpadek (1 ostri infektivni, 2 infektivni, 3 neinfektivni iz zdravstva, 4 mešani komunalni): uporabljeni papirnati robčki; izpraznjena transfuzijska vrečka; uporabljene rokavice; uporabljena lanceta.",
      "4, 2, 3, 1", ""),
    K(PP, 1, "Povežite položaj s stanjem (1 nezavest, 2 poškodba prsnega koša, 3 prevoz nosečnice, 4 poškodba hrbtenice): hrbtni položaj na ravni podlagi; na levem boku; stabilni bočni; polsedeči.", "4, 3, 1, 2",
      "Nosečnico prevažamo na levem boku, da maternica ne pritiska na spodnjo votlo veno."),
    K(INT, 1, "Povežite ukrepe z boleznijo (1 ileus, 2 gastritis, 3 angina pektoris, 4 cistitis): merjenje tlaka, manj maščob in soli; hidracija, manjši obroki, ustna nega, antiemetiki; vitalne funkcije, infuzija, sukcija, priprava na operacijo; "
              "hidracija, opazovanje urina, uroantiseptiki.", "3, 2, 1, 4", ""),
    K(INT, 1, "Povežite vzrok z boleznijo (1 celiakija, 2 rinitis, 3 obstipacija, 4 bronhialna astma): premalo vlaknin in tekočin; preobčutljivost na gluten; cigaretni dim; okužba z RSV.", "3, 1, 4, 2", ""),
    K(ZO, 1, "Povežite ukrepe s stanjem v poporodnem obdobju (1 venska tromboza, 2 ragade, 3 lohija, 4 hemoroidi): antitrombotiki, merjenje obsega uda, povijanje nog; anogenitalna nega, menjava vložkov, opazovanje čišče; "
             "dojenje, pravilno pristavljanje, nastavek, suhe bradavice; anogenitalna nega, hladni obkladki, mazila, redno odvajanje.", "1, 3, 2, 4", ""),
    K(PP, 1, "Razvrstite poškodovance (1 najprej): zastoj dihanja; zaprt zlom nadlaktnice; odtrganina palca.", "1, 3, 2", "Odtrganina krvavi in palec je treba ohraniti, zaprt zlom počaka."),
    K(INT, 2, "Naštejte znake hipoksije (pet).", "pet od: motnje zavesti (nemir, zmedenost, zaspanost, koma), glavobol, tesnoba, cianoza, dispneja ali tahipneja, aritmija, hipo- ali hipertenzija, slabost, saturacija pod 95 %, utrujenost, omotica", ""),
    K(ZA, 2, "Kateri so najpogostejši vzroki za podhranjenost (pet)?",
      "pet od: nepravilna prehrana (premalo beljakovin), malabsorpcija, slab apetit, oteženo požiranje, slabo zobovje, spremenjen vonj in okus, stranski učinki zdravil, duševne motnje (anoreksija, depresija, demenca), kaheksija, nepoznavanje zdrave prehrane", ""),
    K(POS, 1, "Kaj ugotavljamo z mikrobiološkimi preiskavami urina?", "dve od: prisotnost, število in vrsto mikroorganizmov ter antibiogram", ""),
    K(PP, 2, "Tekač si je poškodoval koleno. Kateri znaki se pojavijo pri izpahu sklepa (pet)?",
      "pet od: sklepna glavica je izven jamice, bolečina, oteklina, podplutba, negibljiv in deformiran sklep, mravljinčenje in slabši občutek pod izpahom, hladen bled ud, slab pulz pod kolenom, slaba kapilarna polnitev, nezmožnost hoje", ""),
    K(ZO, 1, "Kateri vitamin dobijo vsi novorojenčki po rojstvu za preprečevanje hemoragične bolezni?", "vitamin K", "Novorojenček ga ima malo, potreben pa je za nastanek faktorjev strjevanja."),
    K(ZO, 1, "V katerem jeziku se sporazumevajo gluhi otroci?", "v (slovenskem) znakovnem jeziku", ""),
    K(POS, 1, "Predpisanih je 100 mg, v 5-ml ampuli je 200 mg. Koliko ml pripravite?", "2,5 ml", [(None, "200 mg : 5 ml = 40 mg/ml; 100 : 40 = 2,5 ml")]),
]

DEL2 = [
    S("Kemijska tveganja v zdravstvu", [VAR], "Zdravstveni delavec je pri delu izpostavljen različnim kemijskim tveganjem.", [
        P(1, "Katerim nevarnim kemikalijam je lahko izpostavljen (tri)?", "tri od: čistila, razkužila, zdravila (citostatiki), medicinski plini, baterije in akumulatorji", ""),
        P(1, "Katere informacije vsebuje varnostni list?", "sestava kemikalije, navodila za uporabo, ukrepanje ob kontaminaciji", ""),
        P(2, "Naštejte varnostne ukrepe (štiri).",
          "štiri od: upoštevamo navodila proizvajalca, uporabljamo osebno varovalno opremo, kemikalije puščamo v originalni embalaži, shranjujemo jih zaklenjene v hladnem suhem prostoru ločeno od živil, embalažo zapremo, "
          "ob kontaminaciji ukrepamo po varnostnem listu", ""),
    ]),
    S("Razjeda zaradi pritiska", [ZA, STA], "Oskrbovanec doma starejših ima na trtici razjedo, pri kateri so poškodovane vse plasti kože in podkožja.", [
        P(1, "Katera stopnja razjede je opisana?", "3. stopnja", "Pri 4. stopnji so prizadete še mišice, kite ali kosti."),
        P(1, "Po kateri shemi ocenjujemo ogroženost?", "po Nortonovi (ali Waterlow, Braden)", ""),
        P(1, "Kako pogosto izvajamo oceno ogroženosti?", "ob sprejemu in ob vsaki spremembi zdravstvenega stanja", ""),
        P(2, "Naštejte dejavnike tveganja (pet).",
          "pet od: zmanjšano gibanje (motnje zavesti, ohromitve, prisilna lega), motnje prekrvitve, motnje presnove (sladkorna bolezen), inkontinenca, debelost ali kaheksija, dehidracija, uspavala in pomirjevala, vročina, "
          "cevke, ki pritiskajo na kožo", ""),
    ]),
    S("Opeklina z vrelo vodo", [PP], "Poškodovanka se je pri kuhanju polila z vrelo vodo.", [
        P(2, "Razložite pravilo devetke za oceno površine opekline pri odraslem.",
          "glava 9 %, vsaka roka 9 %, vsaka noga 18 %, prsni koš 9 %, trebuh 9 %, hrbet 18 %, genitalije 1 %", "Skupaj 100 %. Za šest ali sedem pravilnih 2 točki, za štiri ali pet 1 točka."),
        P(2, "Opišite dermalno opeklino (štiri značilnosti).",
          "štiri od: srednje globoka (2. stopnje), poškodovana epidermis in dermis, koža rdeča ali bela, boleča, vlažna, mehurji s tekočino, upočasnjen kapilarni povratek, običajno se zaceli brez brazgotin", ""),
    ]),
    S("Preiskava blata", [POS], "Pri pacientu je naročen odvzem blata za preiskavo.", [
        P(1, "Kaj opazujemo pri makroskopski preiskavi blata (tri)?", "tri od: neprebavljeni ostanki hrane, sluz, kri, paraziti", ""),
        P(1, "Najmanj koliko blata odvzamemo, kadar je tekoče?", "1 do 3 ml (tretjino posodice)", ""),
        P(1, "Kaj ugotavljamo s perianalnim odtisom?", "prisotnost jajčec podančice (Enterobius vermicularis)", ""),
        P(2, "Opišite postopek odvzema perianalnega odtisa.",
          "Razložimo postopek in zagotovimo zasebnost; zvečer anogenitalna nega brez mazila; razkužimo roke in oblečemo rokavice; odtis vzamemo zjutraj pred iztrebljanjem in umivanjem; lepljivo stran prozornega traku "
          "pritisnemo ob perianalne gube; trak nalepimo na objektno stekelce brez zračnih mehurčkov; stekelce pošljemo v laboratorij.",
          "Za 2 točki morajo biti navedeni ključni koraki: zjutraj pred umivanjem, lepilni trak ob anus, trak na stekelce."),
    ]),
    S("Stomatitis pri levkemiji", [INT], "Pri pacientu z levkemijo so se pojavili znaki stomatitisa.", [
        P(1, "Razložite, kaj je stomatitis.", "vnetje ustne sluznice", ""),
        P(2, "Naštejte znake (pet).", "pet od: rdečina in oteklina sluznice, pekoča bolečina, razjede, težave pri žvečenju, požiranju in govoru", ""),
        P(2, "Naštejte intervencije (pet).",
          "pet od: intenzivna nega ust po vsakem obroku, mehka ščetka ali vatirane palčke, spiranje s čajem ali antiseptično raztopino, antiseptične tablete, zaščita ustnic, mehka nedražeča hrana, antimikotiki ali analgetiki po naročilu, "
          "nitkanje le pri normalnih trombocitih, dokumentiranje", "Pri levkemiji so trombociti pogosto nizki, zato nitka poveča nevarnost krvavitve."),
    ]),
    S("Depresija pri starejši gospe", [DUS, STA], "70-letna gospa ima zmerno depresijo in prejema antidepresive.", [
        P(2, "Naštejte simptome depresije (pet).",
          "pet od: potrtost in jok, tesnoba, izguba zanimanja, umik v samoto, pomanjkanje energije in utrujenost, motnje koncentracije, nizko samozaupanje, občutki krivde in brezvrednosti, pesimistične misli, motnje spanja, "
          "spremenjen apetit, zanemarjanje sebe, misli o samomoru, telesne bolečine", ""),
        P(2, "Naštejte intervencije pri prehranjevanju in pitju (pet).",
          "pet od: opazujemo hranjenje in pitje, skrbimo za hidracijo in nadzorujemo vnos, pripravimo jo na obrok, prijetna jedilnica in družba, spodbujamo in ponudimo hrano po želji, hranjenje brez naglice, pomoč pri hranjenju, "
          "uravnotežena prehrana z beljakovinami ter vitamini B in C, obroki ob istem času, ugotovimo vzrok zavračanja hrane, redno tehtanje, zdravstvena vzgoja, nadzor jemanja zdravil, dokumentiranje", ""),
    ]),
    S("Temenice", [ZO], "Dvomesečnemu otroku so se na lasišču pojavile sivorumenkaste obloge.", [
        P(1, "Kako imenujemo pojav?", "temenice", ""),
        P(1, "Iz česa nastanejo obloge (dve)?", "dve od: odpadli kožni epitel, znoj, loj, prah z oblačil in posteljnine", ""),
        P(2, "Naštejte intervencije (štiri).",
          "štiri od: lasišče namažemo z otroškim oljem za 30 minut (ali oljni obkladek čez noč), z gostim glavnikom razčešemo od čela nazaj, operemo s šamponom in obrišemo, postopek ponavljamo, preprečujemo z rednim umivanjem in krtačenjem, dokumentiramo", ""),
    ]),
    S("Vročinski krči", [ZO], "Pri 20-mesečnem otroku so se pojavili vročinski krči.", [
        P(1, "Zakaj nastanejo vročinski krči?", "zaradi nenadnega dviga telesne temperature nad 38 °C", ""),
        P(1, "Zakaj otroku med krči ne dajemo tekočine?", "zaradi nevarnosti aspiracije oziroma zadušitve (nezavest, ni požiralnega refleksa)", ""),
        P(1, "Naštejte intervencije pri vzdrževanju normalne telesne temperature (tri).", "tri od: pogosto merimo temperaturo, mlačne ohlajevalne kopeli, antipiretiki po naročilu, opazovanje, dokumentiranje", ""),
        P(1, "Naštejte intervencije pri gibanju in ustrezni legi (dve).", "dve od: nezavestnega namestimo v bočni položaj, odstranimo nevarne predmete, počitek v postelji, nadzor in opazovanje, dokumentiranje", ""),
    ]),
]
