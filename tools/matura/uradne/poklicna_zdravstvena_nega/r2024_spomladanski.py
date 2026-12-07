# Zdravstvena nega, poklicna matura, spomladanski rok 2024 (P241-S301-1-1, 6. junij 2024). Naloge RIC, rešitve po
# navodilih za ocenjevanje P241-S301-1-3; razlage so naše.
LETO, ROK = 2024, "spomladanski"
DATUM = "četrtek, 6. junij 2024"
MINUT = 100
TOCKE = (30, 30)
RIC = {
    "pola": "https://www.ric.si/mma/P241-S301-1-1.pdf/2024100320272654/?m=1727980046",
    "ocenjevanje": "https://www.ric.si/mma/P241-S301-1-3.pdf/2024100320272638/?m=1727980046",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

DEL1 = [
    M(POS, "S katerim pripomočkom lahko apliciramo visoke koncentracije kisika?", ["Maska venturi.", "Enostavna maska za kisik.", "Maska z rezervoarjem in nepovratnimi ventili.",
                                                                                "Maska z rezervoarjem brez nepovratnih ventilov."], "C",
      "Ventili preprečijo mešanje izdihanega zraka in zraka iz okolice, zato pacient vdihuje skoraj čisti kisik iz rezervoarja."),
    M(ZA, "Kako z avskultacijo preverimo lego nazogastrične sonde?", [
        "Stetoskop položimo na epigastrij in po sondi vbrizgamo 10–20 ml zraka; slišimo značilen zvok.", "S svetilko in loparčkom pregledamo, ali se je sonda zvila v ustih.",
        "Želodčno vsebino nanesemo na indikator pH.", "Z rentgenskim slikanjem."], "A", "Avskultacija pomeni poslušanje s stetoskopom."),
    M(KIR, "Kaj je značilno za globoko vensko trombozo?", ["Plitvo dihanje in slabša predihanost.", "Prisilna drža, negibljiv sklep, boleče gibanje.", "Prekinjen krvni obtok, ishemija in odmrtje tkiva.",
                                                         "Delna ali popolna zamašitev žile, rdečina in oteklina okončine."], "D", "B so kontrakture, C razjeda zaradi pritiska."),
    M(ZA, "Pacient je bolečino po lestvici VAS ocenil z 8. Kakšna je?", ["Nevzdržna.", "Srednje močna.", "Huda.", "Rahla."], "C", "Na lestvici 0–10 je 7–9 huda, 10 nevzdržna bolečina."),
    M(POS, "Kako naj pacient zaužije orbileto?", ["Liže jo.", "Da jo pod jezik.", "Celo jo pogoltne.", "Raztopi jo v vodi in popije v 10 minutah."], "A",
      "Orbileta je pastila, ki se počasi raztaplja v ustih (os je usta); pod jezik damo lingvaleto."),
    M(PP, "Kateri znaki se pojavijo pri zmerni in hudi podhladitvi odraslega?", [
        "Modrikastordeča, otekla, srbeča, razpokana koža.", "Bradikardija, bradipneja, aritmija, hipotenzija, midriaza, oligurija, zmedenost, prenehanje drgetanja.",
        "Tahikardija, tahipneja, ataksija, hladna bleda koža, drgetanje, apatija.", "Bleda, manj občutljiva koža, mehurji z bistro tekočino, bolečina."], "B",
      "Pri blagi podhladitvi (C) telo še drgeta in pospeši delovanje; pri hujši se vse upočasni in drgetanje preneha. A so ozebline, D omrzline."),
    M(INT, "Pacient ima sideropenično anemijo. Kateri obrok je najprimernejši?", [
        "Korenčkova juha, pečen krompir, piščančji zrezek v smetanovi omaki, kremna rezina.", "Čebulna juha, rižev narastek z jabolki, ananasov kompot.",
        "Kokošja juha, testenine v sirovi omaki, vaniljev sladoled.", "Brokolijeva juha, goveji zrezek, pire z ohrovtom, čokoladna pena z ribezom."], "D",
      "Sideropenična anemija je anemija zaradi pomanjkanja železa: rdeče meso, brokoli in ohrovt ga vsebujejo, ribez pa vitamin C, ki izboljša vsrkavanje."),
    M(DUS, "Kdaj se v psihiatriji uporablja posebni varovalni ukrep telesnega oviranja s pasovi?", [
        "Pri psihosomatskih motnjah, ki jih zdravila ne omilijo.", "Pri nasilnem pacientu, kadar nasilja ni mogoče preprečiti z blažjimi ukrepi.",
        "Pri anksioznih motnjah zaradi stika z zdravstvenimi delavci.", "Pri bipolarni motnji."], "B", "Ukrep je skrajno sredstvo za varnost pacienta in drugih, ne zdravljenje."),
    M(ZO, "Kako imenujemo novorojenčka, rojenega v 34. tednu?", ["Maturus.", "Immaturus.", "Praematurus.", "Postmaturus."], "C", "Pred 37. tednom je nedonošenček (praematurus)."),
    M(ZO, "Leto in pol star otrok ima celiakijo. Kateri obrok je primeren?", ["Prosena kaša s suhimi slivami.", "Mlečni pirin zdrob s čokolado.", "Pšenični kuskus z zelenjavo.", "Bulgur z zelenjavo."], "A",
      "Proso je brez glutena; pira, kuskus in bulgur so iz pšenice."),
    M(ZO, "Kateri so mogoči zapleti gestacijskega diabetesa?", ["Zastoj rasti ploda, prezgodnja ločitev posteljice, smrt matere.", "Spontani splav, prezgodnji porod, velik plod.",
                                                               "Raztrganina jajcevoda, zarastline.", "Okužbe, poškodba maternice, RhD-senzibilizacija."], "B",
      "Plod dobiva preveč glukoze in zraste prevelik (makrosomija). A so zapleti preeklampsije."),
    M(STA, "Koliko časa je dostopna storitev »Rdeči gumb«?", ["Samo ob delavnikih.", "Samo ob dela prostih dnevih.", "12 ur na dan.", "24 ur na dan."], "D", "Klicni center je dosegljiv neprekinjeno."),
    K(ZA, 1, "Povežite (1 22 vdihov/min, 2 17 vdihov/min, 3 65 utripov/min, 4 110 utripov/min): normokardija pri 4-letnem otroku; evpneja pri 4-letnem otroku; normokardija pri 44-letniku; evpneja pri 44-letniku.",
      "4, 1, 3, 2", "Otroci imajo hitrejši utrip in dihanje kot odrasli."),
    K(ZA, 1, "Povežite (1 asistolija, 2 apneja, 3 ortopneja, 4 ortostatska hipotenzija): prenehanje dihanja; oteženo dihanje leže, lažje pokonci; padec tlaka ob hitrem vstajanju; prenehanje krčenja srca.", "2, 3, 4, 1", ""),
    K(ZA, 1, "Povežite (1 kaheksija, 2 obesitas, 3 meteorizem, 4 disfagija): najhujša podhranjenost; motnje požiranja; debelost; napihnjenost trebuha.", "1, 4, 2, 3", ""),
    K(INT, 1, "Povežite vzroke (1 obstipacija, 2 diareja, 3 hemoroidi, 4 sindrom razdražljivega črevesja): dedna ohlapnost ven, dvigovanje bremen; strah, okužbe, malabsorpcija; menjavanje počasnega in hitrega gibanja črevesja; "
              "lena peristaltika, malo gibanja, tekočine in vlaknin.", "3, 2, 4, 1", ""),
    K(POS, 1, "Povežite (1 rinoskopija, 2 kolonoskopija, 3 otoskopija, 4 gastroskopija): danka in debelo črevo; požiralnik, želodec, dvanajstnik; nos in obnosne votline; sluhovod in bobnič.", "2, 4, 1, 3", ""),
    K(PP, 1, "Povežite vzrok z vrsto šoka (1 hipovolemični, 2 kardiogeni, 3 obstruktivni, 4 distributivni): pnevmotoraks, tamponada srca, pljučna embolija; ishemija srca, okvare zaklopk; alergija, sepsa; krvavitve, dehidracija, opekline.",
      "3, 2, 4, 1", "Pri obstruktivnem šoku je ovira pretoku krvi, pri distributivnem se žile razširijo."),
    K(INT, 1, "Povežite dejavnike tveganja (1 osteoporoza, 2 cistitis, 3 akutni miokardni infarkt, 4 aspiracijska pljučnica): ugasel požiralni refleks; postmenopavza; ateroskleroza, diabetes, kajenje; premalo tekočine, slaba anogenitalna nega.",
      "4, 1, 3, 2", ""),
    K(KIR, 1, "Povežite (1 primarna obloga, 2 sekundarna obloga, 3 zaprta drenaža, 4 odprta drenaža): neposredno na rano; po cevki v drenažno steklenico; pritrdi spodnjo oblogo; po cevki, ki je prekrita z obvezo.", "1, 3, 2, 4", ""),
    K(PP, 1, "Razvrstite poškodovance (1 najprej): arterijska krvavitev iz nadlahti; zvin palca; poškodba medenice.", "1, 3, 2", ""),
    K(ZA, 1, "Razvrstite pomoč pri vstajanju (1–5): pacient nas prime pod lopaticama in ga dvignemo; stopimo med njegovi nogi in ga primemo pod lopaticama; obujemo copate in znižamo posteljo; "
             "prekrižamo mu roki in ga obrnemo na bok; noge spustimo čez rob in ga posedemo.", "5, 4, 3, 1, 2", ""),
    K(ZA, 1, "Katera vitalna funkcija se ocenjuje z inspekcijo?", "dihanje (ali zavest)", "Dihanje opazujemo z očmi, ne da bi pacient vedel, da ga štejemo."),
    K(ZA, 1, "Pacient je v 24 urah izločil 3000 ml urina. Kako imenujemo motnjo?", "poliurija", "Normalna diureza je okoli 1500 ml."),
    K(VAR, 1, "Katero izolacijo uporabljamo pri okužbah, ki se širijo z aerosoli?", "aerogeno izolacijo", ""),
    K(ZA, 1, "S katere strani pristopamo k pacientu po možganski kapi z desnostransko hemiparezo?", "z desne, prizadete strani", "Tako spodbujamo, da se zaveda prizadete strani."),
    K(PP, 1, "Otroku se je v dihalih zataknil delček igrače; ne more govoriti, diha z naporom, je cianotičen. Za katero zaporo gre?", "popolna zapora dihalne poti s tujkom", ""),
    K(ZO, 1, "Kdaj začnemo z zobno nego pri otroku?", "takoj, ko izraste prvi zob", ""),
    K(ZO, 1, "Naštejte znake bronhialne astme pri otroku (štiri).",
      "štiri od: suh dražeč kašelj, (ekspiratorna) dispneja, stiskanje v prsih, dušenje, piskanje ob izdihu, saturacija pod 95 %, tahipneja, tahikardija, utrujenost, prestrašenost, težko govori, bledica, potenje, cianoza, težko dihanje ponoči", ""),
    K(POS, 1, "V 5-ml ampuli je 2,5 g zdravila, predpisanih je 1000 mg. Koliko ml pripravite?", "2 ml", [(None, "2500 mg v 5 ml je 500 mg/ml"), (None, "1000 : 500 = 2 ml")]),
]

DEL2 = [
    S("Retenca urina in urinski kateter", [ZA], "Pacientu so zaradi retence urina vstavili stalni urinski kateter.", [
        P(1, "Kaj je retenca urina?", "zastoj urina v sečnem mehurju", ""),
        P(1, "Naštejte kritična mesta za vstop mikroorganizmov (tri).", "tri od: vhod katetra v sečnico, stik katetra z vrečko, iztok iz vrečke, povratek urina ob dvigu vrečke nad mehur", ""),
        P(2, "Kdaj obvezno obvestimo zdravnika (štiri)?", "štiri od: bolečina, povišana temperatura, mrzlica, krvav ali moten urin, urin ne odteka, motnje izločanja (oligurija, anurija, poliurija), pacient si izpuli kateter", ""),
    ]),
    S("Preprečevanje razjede zaradi pritiska", [ZA], "Pacient je zelo ogrožen za razjedo zaradi pritiska in ima predpisan polsedeči položaj.", [
        P(2, "Naštejte najbolj izpostavljena mesta (pet).", "pet od: zatilje, lopatici, trtica, sednici, petnici, konice prstov na nogah pod odejo",
          "V polsedečem položaju je največji pritisk na trtico in sednici."),
        P(2, "Naštejte preventivne intervencije (pet).",
          "pet od: ocena ogroženosti; odstranimo strižne sile in trenje (sidro, pripomočki za premikanje); obračanje na 2 uri, pri zelo ogroženih na 1 uro; antidekubitusna blazina; razgibavanje; čista, suha in zaščitena koža; "
          "prehrana in tekočina, nadzor teže; čisto perilo brez gub; dokumentiranje", ""),
    ]),
    S("Travmatska amputacija prsta", [PP], "Moški si je pri žaganju drv odžagal prst.", [
        P(1, "Kateri nevarnosti je izpostavljen?", "krvavitev s šokom ali okužba (tetanus)", ""),
        P(1, "Kako oskrbimo amputirani prst (tri)?",
          "tri od: speremo ga s fiziološko raztopino ali pitno vodo; zavijemo v sterilno gazo, prepojeno z Ringerjevim laktatom; damo v sterilno vrečko in zavežemo; to vrečko damo v drugo z vodo in ledom (4 do 6 °C); "
          "zunanjo vrečko označimo (ime, starost, čas poškodbe, del telesa)", "Prst ne sme priti neposredno v stik z ledom, ker bi tkivo zmrznilo."),
        P(2, "Opišite ukrepe prve in nujne medicinske pomoči (pet).",
          "pet od: varnost, mehanizem, anamneza SAMPLE; rokavice, pregled rane; zaustavimo krvavitev; sterilno pokrijemo in obvežemo; imobiliziramo; oskrbimo amputirani del; 112; opazujemo obvezo; VF; "
          "analgetik po naročilu, pomirimo; hrbtni položaj z nogami, dvignjenimi za 30 cm; hiter prevoz skupaj z amputiranim delom", ""),
    ]),
    S("Kapljice v uho", [POS], "Pacient ima predpisane kapljice za uho.", [
        P(1, "Zapišite okrajšavo za kapljice.", "gtt.", "Iz latinskega guttae."),
        P(1, "Opišite položaj pacienta.", "leži na boku ali sedi z glavo, nagnjeno na stran", ""),
        P(1, "Kako zravnamo sluhovod pri odraslem?", "uhelj potegnemo navzgor in nazaj", "Pri majhnem otroku ga potegnemo navzdol in nazaj."),
        P(1, "Koliko časa naj po aplikaciji ostane v položaju?", "vsaj 2 do 3 minute", ""),
    ]),
    S("Arterijska hipertenzija", [INT], "Pacient se zdravi zaradi arterijske hipertenzije.", [
        P(2, "Naštejte najpogostejše vzroke (pet).", "pet od: dednost, preveč soli, maščob in sladkorja, kava, kajenje, alkohol, debelost, telesna neaktivnost, stres, hiperlipidemija, druge bolezni (ledvic, osrednjega živčevja)", ""),
        P(2, "Naštejte znake (pet).", "pet od: tlak nad 140/90 mm Hg, glavobol, vrtoglavica, šumenje v ušesih, motnje gibanja in občutenja, rdeč obraz, potenje, hitra utrujenost, razdražljivost, dispneja, stenokardija", ""),
    ]),
    S("Gripa pri starostniku", [STA, VAR], "Zdravnik je pri starostniku ugotovil gripo.", [
        P(1, "Naštejte načina prenosa virusa (dva).", "dva od: kapljično, z aerosoli, z neposrednim ali posrednim stikom", ""),
        P(2, "Naštejte znake gripe (pet).", "pet od: nenaden začetek, mrzlica, visoka vročina, hripavost, pekoče grlo, bolečine v mišicah, križu in kosteh, pekoče oči, glavobol, kašelj, izčrpanost, izguba apetita, zamašen nos", ""),
        P(1, "Naštejte načine preprečevanja (tri).", "tri od: cepljenje, higiena rok, higiena kašlja, izogibanje zaprtim prostorom, krepitev odpornosti, izolacija bolnih, čiščenje in razkuževanje, osebna varovalna oprema", ""),
    ]),
    S("Hranjenje novorojenčka", [ZO], "V 40. tednu se je rodil zdrav novorojenček.", [
        P(1, "Kako izzovemo sesalni refleks?", "v otrokova usta potisnemo konec prsta ali prsno bradavico in otrok začne sesati", ""),
        P(2, "Naštejte intervencije pri prehranjevanju in pitju (pet).",
          "pet od: prvi podoj v 30 minutah po porodu; opazujemo sesalni in požiralni refleks; dojenje po želji otroka; preverimo pristavljanje; dojen otrok ne potrebuje dodatne tekočine; dodatno tekočino po žlički, brizgi ali steklenički; "
          "če ni dovolj mleka, začetna formula, pripravljena po navodilu; hranjenje v miru; po hranjenju podiranje kupčka; nato na desni bok z rahlo dvignjenim vzglavjem; tehtanje; podpora materi; dokumentiranje",
          "Desni bok olajša praznjenje želodca, ker izhod iz želodca leži desno."),
    ]),
    S("Hipoglikemija pri mladostniku", [ZO], "Šestnajstletnik s sladkorno boleznijo ima po športnem dnevu krvni sladkor 2,6 mmol/l.", [
        P(1, "Kako imenujemo izmerjeno vrednost?", "hipoglikemija", "Pod približno 4 mmol/l je sladkor prenizek."),
        P(1, "Naštejte vzroke (tri).", "tri od: preveč ali nenačrtovana telesna dejavnost, prevelik odmerek inzulina, premajhen, izpuščen ali prepozen obrok, hitrejše vsrkavanje inzulina, alkohol, sončenje, stres, okužbe z drisko ali bruhanjem, droge",
          "Tu je vzrok najverjetneje telesna dejavnost na športnem dnevu."),
        P(1, "Naštejte intervencije (tri).",
          "tri od: posedemo ga; izmerimo sladkor; anamneza SAMPLE; enostavni ogljikovi hidrati (glukoza, sladkor, sladek sok); glukagon; pozneje hrana s počasnimi ogljikovimi hidrati; izključimo inzulinsko črpalko; VF; "
          "ob nezavesti stabilni bočni položaj, nič per os, 112; dokumentiranje", "Kdor navede aplikacijo inzulina, dobi 0 točk, ker bi sladkor še znižal."),
    ]),
]
