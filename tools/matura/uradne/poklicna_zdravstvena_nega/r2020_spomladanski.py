# Zdravstvena nega, poklicna matura, spomladanski rok 2020 (P201-S301-1-1, 11. junij 2020). Naloge RIC, rešitve po
# navodilih za ocenjevanje P201-S301-1-3; razlage so naše. Slika pri 25. nalogi je opisana z besedami.
LETO, ROK = 2020, "spomladanski"
DATUM = "četrtek, 11. junij 2020"
MINUT = 100
TOCKE = (30, 30)
RIC = {
    "pola": "https://www.ric.si/mma/p201-s301-1-1/2020101314502714/?m=1602593427",
    "ocenjevanje": "https://www.ric.si/mma/p201-s301-1-3/2020101314493152/?m=1602593371",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

DEL1 = [
    M(ZA, "Kaj je značilno za komo?", ["Ne odziva se na nobene dražljaje in ne odgovarja.", "Nemir, zmedenost, dezorientiranost.", "Globok spanec, odziv le na močne dražljaje.", "Prebudijo ga fiziološki dražljaji."], "A", "V komi se pacient ne odziva na nobene dražljaje in ne odgovarja."),
    M(KIR, "Kako oskrbimo ileostomo?", ["Menjamo vrečko, ko je polna.", "Praznimo vrečko pri dveh tretjinah.", "Menjamo vrečko pri treh četrtinah.", "Vrečko na izpust praznimo, ko je polna do ene tretjine."], "D",
      "Blato iz ileostome je tekoče, zato uporabljamo vrečke z izpustom, ki jih praznimo pogosto."),
    M(VAR, "Katero izolacijo izvajamo pri pacientu z obsežnimi opeklinami?", ["Aerogeno.", "Kapljično.", "Zaščitno.", "Kontaktno."], "C", "Brez kože kot pregrade je pacient zelo dovzeten za okužbe; varujemo njega."),
    M(POS, "S katero preiskavo dokazujemo okužbo s Clostridium difficile?", ["Urikult.", "Hematest.", "Hemokultura.", "Koprokultura."], "D", "Okužbo s Clostridium difficile dokazujemo s preiskavo blata (koprokultura, toksini)."),
    M(INT, "Katera hrana je primerna pri kroničnem gastritisu?", ["Mehko kuhano jajce, prepečenec, nesladkan čaj.", "Črni kruh, suha salama, plesnivi sir.", "Črni kruh s semeni, maslo in med, kakav.", "Ovseni kosmiči s polnomastnim jogurtom in svežim sadjem."], "A", "Pri kroničnem gastritisu je primerna lahka, nedražeča hrana (mehko kuhano jajce, prepečenec, nesladkan čaj); izogibamo se mastni, začinjeni in grobi hrani."),
    M(ZA, "Kako izvajamo osebno higieno pri pacientu po možganski kapi?", ["Pristopimo z zdrave strani, umivamo od zdrave k hromi.", "Z zdrave strani, od hrome k zdravi.", "Z ohromele strani, od hrome k zdravi.", "Z ohromele strani, od zdrave k hromi."], "A",
      "Ključ RIC v tem roku navaja pristop z zdrave strani (v drugih rokih pri gibanju pristopamo z ohromele)."),
    M(INT, "Katere intervencije izvajamo pri črevesni okužbi?", ["Omejimo mleko, aerogena izolacija.", "Dovolj tekočine, manj maščob in sladkorja, kontaktna izolacija.", "Presna hrana z vlakninami.", "Obilni obroki, gibanje."], "B", "Pri črevesni okužbi nadomeščamo tekočino, omejimo maščobe in sladkor ter izvajamo kontaktno izolacijo, ker se okužba širi po fekalno-oralni poti."),
    M(ZO, "Katere intervencije izvajamo pri dojenčku s stomatitisom?", ["Nega kožnih gub.", "Olje na lasišče.", "Ustno votlino namažemo s predpisano raztopino, hladen nesladkan čaj, lahka tekoča ali kašasta hrana.", "Antimikotik in topel sladek čaj."], "C", "D opisuje soor (glivično vnetje), A sednost, B temenice."),
    M(ZO, "Kaj je značilno za regurgitacijo?", ["Bruhanje s slabostjo.", "Hitro nenadno bruhanje.", "Bruhanje, ki ga sproži otrok sam.", "Vračanje majhne količine hrane takoj ali nekaj časa po obroku."], "D", "Regurgitacija je vračanje majhnih količin hrane takoj ali kmalu po obroku, brez napora bruhanja."),
    M(ZO, "Katere intervencije izvajamo pri poporodni krvavitvi?", ["Nizek glikemični indeks.", "Nadzor tlaka in edemov.", "Merimo VF, hladni obkladki na trebuh, uterotoniki po naročilu.", "Topli obkladki."], "C", "Uterotoniki in hlad spodbudijo krčenje maternice, ki stisne žile."),
    M(PP, "Kateri so znaki IV. stopnje anafilaksije?", ["Stiskanje v prsih, urtikarija, bradikardija.", "Dušenje, stridor, tahikardija, hipotenzija, kolaps, nezavest, cianoza, inkontinenca.", "Dušenje, hipertenzija, vročina, driska.", "Urtikarija, bradikardija, hipertenzija."], "B",
      "IV. stopnja je zastoj dihanja in krvnega obtoka."),
    K(ZA, 1, "Povežite (1 22 vdihov/min, 2 50 utripov/min, 3 12 vdihov/min, 4 115 utripov/min): bradipneja; tahipneja; bradikardija; tahikardija.", "3, 1, 2, 4", "RIC tu 12 vdihov šteje kot spodnjo mejo, torej bradipnejo."),
    K(ZA, 1, "Povežite (1 stridor, 2 Kussmaulovo dihanje, 3 aritmija, 4 asistolija): enakomerno globoko dihanje; neenakomerno bitje srca; piskajoče dihanje; prenehanje krčenja srca.", "2, 3, 1, 4", ""),
    K(INT, 1, "Povežite (1 meteorizem, 2 miserere, 3 hematemesis, 4 hemohezija): odvaja svežo kri; bruha blato; napihnjen trebuh; bruha kri.", "4, 2, 1, 3", ""),
    K(ZA, 1, "Povežite položaj (1 Fowlerjev, 2 Trendelenburgov, 3 bočni, 4 hrbtni z dvignjenimi nogami): oteženo dihanje, bolezni srca; preprečevanje tromboze in otekanja nog; preprečevanje razjede, spanje; po ginekoloških in trebušnih operacijah.", "1, 4, 3, 2",
      "V Trendelenburgovem položaju je glava nižje od medenice."),
    K(POS, 1, "Povežite (1 artroskopija, 2 bronhoskopija, 3 cistoskopija, 4 laparoskopija): dihalne poti; trebušna votlina; sklepi; sečni mehur.", "2, 4, 1, 3", ""),
    K(INT, 1, "Povežite (1 sideropenična anemija, 2 akutna levkemija, 3 venska tromboza, 4 arterijska hipertenzija): stenokardija, težka sapa, šumenje v ušesih, rdečica; bolečina in oteklina noge, topla koža; bolečine v kosteh, vročina, petehije, bezgavke; "
              "ragade v ustnih kotih, krhki nohti, izpadanje las, bledica.", "4, 3, 2, 1", ""),
    K(ZO, 1, "Povežite (1 Guthriejev test, 2 TSH test, 3 APGAR, 4 DENVER II): vitalnost novorojenčka; razvojno presejanje; delovanje ščitnice; fenilalanin.", "3, 4, 2, 1", ""),
    K(ZO, 1, "Povežite (1 hiperglikemija, 2 epilepsija, 3 celiakija, 4 bronhialna astma): suha koža, poliurija, žeja; obilno smrdeče blato, napet trebuh, ne pridobiva teže; tonično-klonični krči, pena na ustih; piskajoče dihanje, suh kašelj.", "1, 3, 2, 4", ""),
    K(ZO, 1, "Povežite (1 kondom, 2 maternični vložek, 3 postkoitalna tabletka, 4 sterilizacija): prepreči ugnezditev; prepreči izliv v nožnico; najpozneje v 72 urah po spolnem odnosu; prekinitev jajcevodov ali semenovodov.", "2, 1, 3, 4", ""),
    K(PP, 1, "Povežite vzrok (1 kardiogeni, 2 hipovolemični, 3 obstruktivni, 4 distributivni šok): alergija, sepsa; krvavitve, opekline, dehidracija; pljučna embolija, tenzijski pnevmotoraks, tamponada srca; bolezni in motnje ritma srca.", "4, 2, 3, 1", ""),
    K(PP, 1, "Razvrstite poškodovance (1 najprej): odrgnina kolena; zlom zaporednih reber na več mestih; zaprti zlom golenice.", "3, 1, 2", ""),
    K(ZA, 1, "Za koliko utripov se pospeši pulz, če se temperatura dvigne za 1 °C?", "za 8 do 12 utripov na minuto", ""),
    K(ZA, 1, "Kako imenujemo bilanco, ko sta vnos in izločanje enaka?", "ničelna bilanca tekočine", ""),
    K(INT, 1, "Na sliki je svetleje obarvana ena polovica telesa. Poimenujte njeno popolno ohromitev.", "hemiplegija", ""),
    K(ZA, 1, "Kaj je stomatitis?", "vnetje ustne sluznice", ""),
    K(ZO, 1, "Katera listina zagotavlja otroku pravice v bolnišnici?", "Listina o pravicah otrok v bolnišnici (Carta magna) ali Konvencija OZN o otrokovih pravicah", ""),
    K(ZO, 1, "Naštejte znake menopavze (tri).", "tri od: izostanek menstruacije, navali vročine, nočno znojenje, bolečine v mišicah in sklepih, vrtoglavica, glavobol, utrujenost, nespečnost, razdražljivost, depresivnost, pozabljivost, suha in srbeča nožnica", ""),
    K(PP, 1, "Kdaj uporabimo desko za imobilizacijo otroka (tri)?", "tri od: (sum na) poškodbo hrbtenice, huda poškodba glave, motnje zavesti, ohromelost udov, prometne nesreče z velikim mehanizmom, padec z višine ali skok v vodo, strelna ali vbodna rana trupa, politravma, poškodba stegnenice, kolka ali medenice", ""),
    K(POS, 1, "V 10 ml raztopine je 2,5 g učinkovine. Koliko mg je v 1 ml?", "250 mg", [(None, "2,5 g = 2500 mg"), (None, "2500 : 10 = 250 mg/ml")]),
]

DEL2 = [
    S("Hipoksija in kisik", [ZA, POS], "Zdravnik je zaradi hipoksije predpisal 31-odstotni kisik.", [
        P(1, "Kateri pripomoček izberemo?", "maska venturi (oranžni nastavek 31 %, 6 l/min) ali dvorogi nosni kateter", ""),
        P(1, "Kolikšna je normalna nasičenost arterijske krvi s kisikom?", "od 95 do 100 %", ""),
        P(2, "Naštejte znake hipoksije (pet).", "pet od: SpO2 pod 95 %, motnje zavesti (vznemirjenost, zmedenost, zaspanost, koma), glavobol, tesnoba, cianoza, dispneja, tahipneja, aritmija, spremenjen tlak, slabost, bruhanje, vrtoglavica", ""),
    ]),
    S("Motnje požiranja", [ZA], "Pacient potrebuje pomoč pri hranjenju in ima motnje požiranja.", [
        P(1, "Naštejte zaplete (tri).", "tri od: aspiracija, dehidracija, podhranjenost, pljučnica", ""),
        P(1, "Kakšna naj bo konsistenca hrane?", "gosta, pasirana, pretlačena, mleta ali kašasta", "Redka tekočina se najlažje zaleti, zato jo zgostimo."),
        P(2, "Opišite intervencije (pet).",
          "pet od: ocena samooskrbe in navad; sedeči položaj; majhni grižljaji in počakamo, da pogoltne; opazujemo znake oteženega požiranja; hranjenje per os ali po sondi oziroma stomi; dovolj tekočine, ki jo zgostimo; prilagojen pribor; tekočina med obroki; "
          "po obroku še pol ure sedi; ustna nega; bilanca; tehtanje; dokumentiranje", ""),
    ]),
    S("Odprti pnevmotoraks", [PP], "Pacient ima perforantno poškodbo prsnega koša s poškodbo obeh listov poprsnice.", [
        P(2, "Naštejte znake odprtega pnevmotoraksa (pet).", "pet od: odprta rana, skozi katero se sliši pihanje zraka, hipersonoren poklep, cianoza, hladna lepljiva koža, hitro plitvo dihanje, dispneja, hiter slabo tipljiv pulz, bolečina", ""),
        P(2, "Katere ukrepe izvedemo (pet)?",
          "pet od: varnost in mehanizem; začetna ocena in hitri pregled; prosta dihalna pot; 112; rano pokrijemo s sterilnim obližem z enosmerno valvulo ALI s sterilno gazo in neprepustno folijo, zalepljeno s treh strani; kisik in zdravila; polsedeči položaj; monitoring; hiter prevoz",
          "Za 2 točki mora biti navedena oskrba rane z valvulo ali folijo, zalepljeno s treh strani: zrak lahko izhaja, ne more pa vstopati."),
    ]),
    S("Inzulin iz viale", [INT, POS], "Pacient z diabetesom se zdravi z inzulinom.", [
        P(1, "Naštejte mesta za aplikacijo inzulina.", "srednja tretjina nadlahti, trebuh (ne 10 cm okoli popka), srednja tretjina stegna", ""),
        P(1, "Kakšno mora biti mesto aplikacije (dva)?", "dva od: čisto, nepoškodovano (brez vnetja, modric, zatrdlin, brazgotin, znamenj), mesta sistematično menjavamo", "Z menjavanjem preprečimo lipodistrofijo."),
        P(1, "Koliko dodatnih enot izsesamo iz viale?", "6 i. e.", "Ključ RIC navaja 6 i. e. presežka za odstranitev zračnih mehurčkov."),
        P(1, "Kako preprečimo hipoglikemijo po aplikaciji?", "pacient mora zaužiti obrok", ""),
    ]),
    S("Akutni miokardni infarkt", [INT], "Pacient je sprejet zaradi akutnega miokardnega infarkta.", [
        P(2, "Naštejte znake (pet).",
          "pet od: stiskajoča bolečina za prsnico, ki izžareva v levo roko, vrat, čeljust ali hrbet, traja več kot 20 minut in ne popusti; dispneja; utrujenost; znojenje, hladna bleda koža; tahikardija, pozneje bradikardija; aritmija; spremenjen tlak; strah; slabost; bruhanje; sinkopa", ""),
        P(1, "Opišite intervencije pri osebni higieni (tri).", "tri od: prve dni posteljna kopel, pozneje prhanje od nog navzgor; opazujemo počutje; ustna nega; opazujemo kožo in sluznice; čista udobna pižama", "Pacient se prve dni ne sme naprezati."),
        P(1, "Opišite intervencije pri izločanju (tri).", "tri od: opazujemo izločke, preprečujemo obstipacijo in napenjanje, črevesna cevka, odvajala ali klistir po naročilu, anogenitalna nega pri inkontinenci, bilanca", "Napenjanje pri odvajanju obremeni srce."),
    ]),
    S("Klopni meningoencefalitis", [INT, VAR], "Pacient s klopnim meningoencefalitisom ima meningealne znake, bruha, ima hud glavobol in vročino.", [
        P(2, "Opišite intervencije pri bruhanju (pet).", "pet od: bočni, polsedeči ali sedeči položaj; ledvička; opazujemo izbruhano; bilanca; VF; znaki dehidracije; ustna in osebna higiena; hidracija po naročilu; preoblečemo in zamenjamo perilo; prezračimo; dokumentiramo", ""),
        P(2, "Opišite preprečevanje okužbe (štiri).", "štiri od: cepljenje, svetla oblačila z dolgimi rokavi in hlačnicami, pokrivalo, repelenti, pregled kože in prhanje po vrnitvi, menjava oblačil, klopa odstranimo čim prej in v celoti, opazovanje mesta vboda en mesec", ""),
    ]),
    S("Mlečni zobje", [ZO], "Enajstmesečni dojenček ima pet mlečnih zob.", [
        P(1, "Zakaj je zdravje mlečnih zob pomembno (dva)?", "dva od: grizenje hrane, pravilen razvoj govora, splošno zdravje, videz", ""),
        P(2, "Opišite preprečevanje zobne gnilobe (štiri).", "štiri od: hrani ne dodajamo sladkorja, omejimo sladke pijače in sladkarije, opustimo stekleničko (pije iz skodelice), ščetkanje dvakrat na dan od prvega zoba, mehka ščetka z majhno glavo, redni obiski pri zobozdravniku", ""),
    ]),
    S("Bronhialna astma pri triletniku", [ZO], "Triletnik ima bronhialno astmo.", [
        P(1, "Naštejte znake (tri).", "tri od: suh dražeč kašelj, piskanje, dispneja, tahipneja, tahikardija, bledica ali cianoza, nizka SpO2, strah, utrujenost", ""),
        P(2, "Opišite intervencije pri dihanju in krvnem obtoku (štiri).",
          "štiri od: ob napadu ga posedemo in podpiramo; merimo dihanje, SpO2, pulz, tlak; merilnik pretoka zraka; inhalacije in kisik po naročilu; zračenje, vlaga 40 do 60 %, 20 do 22 °C; čiščenje z mokro krpo; odstranimo alergene; dokumentiranje", ""),
    ]),
]
