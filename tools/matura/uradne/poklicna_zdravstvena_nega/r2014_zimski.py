# Zdravstvena nega, poklicna matura, zimski rok 2014 (P143-S301-1-1 in 1-2, 4. februar 2015). Naloge RIC, rešitve po
# navodilih za ocenjevanje P143-S301-1-3; razlage so naše. Do leta 2019 je izpit imel dve izpitni poli.
LETO, ROK = 2014, "zimski"
DATUM = "sreda, 4. februar 2015"
MINUT = (40, 60)
TOCKE = (30, 30)
RIC = {
    "pola1": "https://www.ric.si/mma/p143-s301-1-1/2015100813271237/?m=1444303632",
    "pola2": "https://www.ric.si/mma/p143-s301-1-2/2015100813271307/?m=1444303633",
    "ocenjevanje": "https://www.ric.si/mma/p143-s301-1-3/2015100813271490/?m=1444303634",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

POLA1 = [
    M(ZA, "Kateri so znaki hipoksije?", ["Cianoza, dispneja, tahipneja, nemir.", "Bledica, bradipneja, SpO2 nad 95 %.", "Hipotermija, normokardija, evpneja.", "Rdečica, hipertermija, glavobol."], "A", "Pri hipoksiji (pomanjkanju kisika v tkivih) se pojavijo cianoza, dispneja, tahipneja in nemir."),
    M(ZA, "Kaj je pozitivna bilanca tekočin?", ["Vnos in izločanje sta enaka.", "Vsa tekočina, ki jo pacient zaužije v 24 urah.", "Pacient v 24 urah zaužije več tekočine, kot je izloči.", "Pacient izloči več, kot zaužije."], "C",
      "Pozitivna bilanca pomeni, da tekočina v telesu zastaja (npr. edemi pri srčnem popuščanju)."),
    M(ZA, "Kaj je diareja?", ["Oteženo iztrebljanje trdega blata.", "Napihnjenost trebuha.", "Nehoteno izločanje blata s krči.", "Večkrat na dan neformirano ali tekoče blato, lahko z napenjanjem in bolečinami."], "D",
      "A je obstipacija, B meteorizem, C opisuje inkontinenco blata."),
    M(INT, "Hematemeza je", ["kri v blatu.", "kri v urinu.", "kri v izbruhani vsebini.", "kri v sputumu."], "C", "Hematemeza je bruhanje krvi. Kri v blatu je melena ali hematohezija, kri v urinu hematurija, kri v izmečku hemoptiza."),
    M(ZA, "Prva stopnja razjede zaradi pritiska se kaže kot", ["povrhnja poškodba z odrgnino ali mehurjem.", "globlja poškodba kože in podkožja.", "rdečina, ki po razbremenitvi ne izgine.", "poškodba vseh struktur do kosti."], "C", "Prva stopnja razjede zaradi pritiska je rdečina, ki po razbremenitvi ne izgine; koža je še cela."),
    M(ZA, "Cianoza se pojavi pri", ["diareji.", "pomanjkanju kisika v krvi.", "povečanem bilirubinu.", "povišani temperaturi."], "B", "Povečan bilirubin povzroči rumeno barvo kože (ikterus)."),
    M(INT, "Hematurija je", ["kri v blatu.", "kri v urinu.", "odstranitev odpadnih snovi iz krvi z difuzijo.", "določanje antigena HLA."], "B", "C opisuje dializo."),
    M(PP, "Poškodovanec ima znake kardiogenega šoka. V kateri položaj ga namestimo?", ["Polsedeči ali sedeči.", "Stabilni bočni.", "Na hrbet s pokrčenimi koleni.", "Na hrbet z dvignjenimi nogami."], "A",
      "Oslabelega srca ne obremenimo z dodatno krvjo iz nog; polsedeči položaj olajša dihanje."),
    M(ZO, "Ob vročinskem stanju otroka po naročilu zdravnika dajemo", ["antihelmintike.", "antiemetike.", "antihistaminike.", "antipiretike."], "D", "Antipiretiki znižujejo povišano telesno temperaturo. Antihelmintiki delujejo proti zajedavcem, antiemetiki proti bruhanju, antihistaminiki proti alergiji."),
    M(ZO, "Kateri negovalni problem se pojavi pri vročinskih krčih?", ["Hematemeza.", "Nevarnost aspiracije.", "Znižana temperatura.", "Povečana razdražljivost."], "B", "Med vročinskimi krči je otrok v nevarnosti, da vdihne slino ali izbruhano vsebino (aspiracija)."),
    M(VAR, "Po kateri spremembi na koži prepoznamo lymsko boreliozo?", ["Erythema migrans.", "Koplikove pege.", "Luščenje kože.", "Gnojni izpuščaji."], "A", "Za lymsko boreliozo je značilen erythema migrans, rdečina okoli vboda klopa, ki se širi navzven. Koplikove pege so znak ošpic."),
    M(DUS, "Demenca je bolezen, za katero", ["je značilna razvojna motnja, ki se pojavi v otroštvu.", "so značilne halucinacije.",
                                           "je značilno upadanje spomina, mišljenja, orientacije, razumevanja in učnih sposobnosti.", "je značilno nihanje med manijo in depresijo."], "C",
      "B opisuje psihozo, D bipolarno motnjo."),
    K(ZA, 1, "Povežite (1 105/min, 2 56/min, 3 36,8 °C, 4 145/90 mm Hg): normotermija; hipertenzija; bradikardija; tahikardija.", "3, 4, 2, 1", ""),
    K(INT, 1, "Povežite (1 hemipareza, 2 hemiplegija, 3 parapareza, 4 paraplegija): delna ohromelost nog; delna ohromelost polovice telesa; popolna ohromelost polovice telesa; popolna ohromelost nog.", "3, 1, 2, 4", ""),
    K(POS, 1, "Povežite (1 rinoskopija, 2 kolposkopija, 3 laparoskopija, 4 cistoskopija): trebušna votlina; nožnica; sečni mehur; nosna votlina.", "3, 2, 4, 1", ""),
    K(INT, 1, "Povežite (1 sarkom, 2 tumor, 3 karcinom, 4 metastaza): benigna ali maligna novotvorba; razsoj raka; maligni tumor veziva; maligni tumor epitela.", "2, 4, 1, 3", ""),
    K(ZO, 1, "Povežite (1 rooming-in, 2 kredeizacija, 3 hiperbilirubinemija, 4 prematurus): rumena koža in sluznice; nedonošenček; kapljice v oči novorojenčka; sobivanje matere in otroka.", "3, 4, 2, 1",
      "Kredeizacija (po zdravniku Credéju) je zaščita oči novorojenčka pred okužbo z gonokoki."),
    K(INT, 1, "Povežite prehrano (1 celiakija, 2 sideropenična anemija, 3 hipertenzija, 4 obstipacija): veliko balastnih snovi; veliko železa; brez glutena; manj soli.", "4, 2, 1, 3", ""),
    K(ZA, 1, "Povežite ukrep (1 inkontinenca, 2 retenca urina, 3 hemoroidi, 4 disfagija): brez pikantne, mastne in grobe hrane; gosta hrana; vaje za medenično dno; stalni urinski kateter.", "3, 4, 1, 2", ""),
    K(KIR, 1, "Povežite stomo s sliko (1 sečevoda speljana na trebušno steno, 2 kateter skozi trebušno steno v mehur nad sramnico, 3 cevka iz ledvice v vrečko, 4 odprtina na debelem črevesu levo spodaj): kolostoma; nefrostoma; urostoma; cistostoma.",
      "4, 3, 1, 2", "Na izpitu so bile stome narisane; opisi slik so naši."),
    K(PP, 1, "Razvrstite poškodovance (1 najprej): zlom lobanjskega dna; nezavest; zlom stegnenice.", "2, 1, 3", ""),
    K(VAR, 1, "Razvrstite ukrepe ob vbodu z uporabljenim ostrim predmetom (1 najprej): obvestimo vodjo ali zdravnika; mesto 10 minut spiramo z vodo ali fiziološko raztopino; oskrbimo rano; kri iztisnemo in pustimo teči; razkužimo z alkoholnim razkužilom.",
      "5, 2, 4, 1, 3", "Iztekajoča kri odplakne del virusov iz vbodnega kanala. Poškodbo vedno prijavimo, da lahko pravočasno začnejo zaščito pred HIV in hepatitisom B."),
    K(INT, 1, "Naštejte dva zapleta motenj požiranja.", "dva od: aspiracija, dehidracija, podhranjenost, aspiracijska pljučnica, zadušitev, bruhanje", ""),
    K(PP, 1, "Katerih opeklin ne hladimo?", "ena od: električnih opeklin, globokih opeklin (3., 4. stopnje), opeklin obraza, opeklin dihal, kemičnih opeklin (kisline, lugi), opeklin zaradi sevanja",
      "Velike globoke opekline ne hladimo, ker bi poškodovanec hitro podhladil."),
    K(POS, 1, "Kateri so mogoči zapleti pri punkciji (dva)?", "dva od: krvavitev, perforacija, okužba, šok", ""),
    K(ZO, 1, "Izvenmaternična nosečnost je, če se oplojeno jajčece ugnezdi v", "jajcevodu (redkeje v jajčniku, materničnem vratu ali trebušni votlini)", "Jajcevod se lahko ob rasti ploda pretrga in povzroči hudo notranjo krvavitev."),
    K(VAR, 2, "Naštejte najpogostejše nevarnosti in neželene dogodke, ki jim je pacient izpostavljen v bolnišnici (tri).", "tri od: bolnišnične okužbe, padci in zdrsi, opekline, napačna terapija, zamenjava vzorca, pacienta ali dokumentacije, zapleti pri operacijah, samopoškodbe",
      "Za tri 2 točki, za dve 1 točka."),
    K(ZO, 2, "Štirimesečni dojenček ima drisko; mati ga še doji. Naštejte intervencije (tri).", "tri od: dojenje, oralna rehidracijska raztopina, zadostna hidracija, infuzija po naročilu, tehtanje, anogenitalna nega, opazovanje izločkov, odvzem blata, vitalne funkcije",
      "Za tri 2 točki, za dve 1 točka. Dojenja ne prekinemo."),
]

POLA2 = [
    S("Bruhanje", [ZA, STA], "72-letni pacient ima bolečine v trebuhu in je dopoldne že šestkrat bruhal.", [
        P(1, "Kaj opazujemo pri izbruhani vsebini (tri)?", "tri od: primesi, količino, vonj, barvo, pogostost, čas bruhanja", ""),
        P(1, "Kateri so nevarni zapleti bruhanja (dva)?", "dva od: aspiracija, dehidracija, zadušitev, porušeno kislinsko-bazično in elektrolitsko ravnovesje", ""),
        P(2, "Katere intervencije izvajamo (pet)?", "pet od: ponudimo ledvičko, osebna in ustna higiena, sedeči ali bočni položaj, tekočina po požirkih, lahka hrana v majhnih količinah, vitalne funkcije, zavest in počutje, bilanca tekočin, antiemetiki po naročilu, opazovanje izbruhane vsebine, čista oblačila, psihična podpora, dokumentiranje",
          "Za pet 2 točki, za štiri ali tri 1 točka."),
    ]),
    S("Kontrakture po možganski kapi", [STA, INT], "Starejša pacientka ima po možganski kapi levostransko hemiplegijo; pojavljajo se znaki kontraktur.", [
        P(1, "Kaj je hemiplegija?", "popolna ohromelost ene polovice telesa", ""),
        P(1, "Naštejte znak, ki opozarja na kontrakture.", "ena od: bolečina, omejena gibljivost sklepov, prisilna drža, neusklajeno gibanje", "Naloga sprašuje po dveh znakih, navodila pa za točko zahtevajo enega."),
        P(1, "Naštejte dve intervenciji za preprečevanje kontraktur.", "dve od: redno gibanje, obračanje, aktivno in pasivno razgibavanje, fiziološka lega v postelji", ""),
    ]),
    S("Obsevanje vratu", [INT], "Pacient se zaradi raka zdravi z obsevanjem vratu.", [
        P(3, "Naštejte sumljive znake raka (sedem).", "sedem od: neboleča bula ali zatrdlina, rana, ki se ne zaceli v mesecu dni, sprememba znamenja ali bradavice, dolgotrajen kašelj ali hripavost, trdovratne želodčne težave, nepojasnjena sprememba odvajanja, nenamerno hujšanje, boleče požiranje, kri v urinu, kakršna koli krvavitev ali izcedek, krvavitev iz nožnice zunaj cikla, krvavitev iz prebavil ali pljuč",
          "Za sedem 3 točke, za šest ali pet 2 točki, za štiri ali tri 1 točka."),
        P(2, "Opišite nego obsevane kože (pet).", "pet od: umivamo le z mlačno vodo brez mila, lahko prha, ne namaka, kožo popivnamo, ne drgnemo, oznak ne brišemo, brez obkladkov, brez dišav, losjonov in krem, britje z električnim brivnikom, v kožne gube vložimo zloženec, opazujemo kožo, ne sonči in ne ogreva, varuje pred vetrom, brez tesnih ovratnikov in nakita, mehka oblačila iz naravnih materialov",
          "Za pet 2 točki, za štiri ali tri 1 točka."),
    ]),
    S("Električni udar", [PP], "Pacient se je pri rokovanju s pokvarjenim aparatom poškodoval z električnim tokom nizke napetosti in je v nezavesti.", [
        P(1, "Kakšne okvare povzroča električni tok nizke napetosti (dve)?", "dve od: okvare srca (motnje ritma, fibrilacija, zastoj), okvare živčevja (krči), motnje zavesti, ohromitev dihalnega centra, okvare žil", ""),
        P(2, "Opišite pet ukrepov prve pomoči pri nizki napetosti.", "pet od: varnost (izklopimo tok ali vodnik odmaknemo z neprevodnim predmetom), ocena stanja, nezavestnega v bočni položaj, klic 112, TPO ob zastoju, oskrba drugih poškodb, opazovanje in vitalne funkcije, prevoz v bolnišnico",
          "Za pet 2 točki, za štiri ali tri 1 točka."),
        P(2, "Opišite pet ukrepov prve pomoči pri visoki napetosti.", "pet od: poškodovancu se ne približamo, dokler tok ne izklopi pooblaščena oseba (elektroslužba), ocena stanja, bočni položaj, klic 112, TPO ob zastoju, oskrba drugih poškodb, opazovanje, prevoz",
          "Za pet 2 točki, za štiri ali tri 1 točka. Visoka napetost lahko preskoči tudi skozi zrak, zato je razlika v prvem koraku."),
    ]),
    S("Nega po možganski kapi", [INT, STA], "Pacient ima po možganski kapi levostransko hemiplegijo.", [
        P(1, "Opišite tri intervencije pri spanju in počitku.", "tri od: prijetno in umirjeno okolje, brez hrupa in močne svetlobe, čista prezračena soba, blaga svetloba, zavedanje, da med spanjem poteka obnova", ""),
        P(1, "Opišite tri intervencije pri osebni higieni.", "tri od: umivamo od zdrave proti hromi strani, ustna higiena po vsakem obroku, anogenitalna nega, spodbujanje samostojnosti, spodbujanje zaznavanja ohromele strani", ""),
        P(1, "Opišite dve intervenciji pri oblačenju in slačenju.", "dve od: udobna mehka oblačila, pomoč in spodbujanje samostojnosti, čista oblačila, najprej oblečemo ohromelo okončino, najprej slečemo zdravo",
          "Ohromela roka se težko premika, zato jo pri oblačenju najprej spravimo v rokav, ko je oblačilo še ohlapno."),
        P(2, "Opišite štiri intervencije pri komunikaciji.", "štiri od: preverimo sluh, vid, slušni aparat, očala in protezo, ocenimo razumevanje (prepoznavanje predmetov, preprosti ukazi), vzamemo si čas, govorimo počasi in umirjeno, kratki stavki, ponavljanje, obraz k pacientu in očesni stik, usklajena nebesedna komunikacija, potrpežljivost, govorne vaje, pohvala",
          "Za štiri 2 točki, za tri ali dve 1 točka."),
    ]),
    S("Žolčni kamni", [INT], "Gospod je sprejet v bolnišnico zaradi napada žolčnih kamnov.", [
        P(1, "Naštejte tri znake napada žolčnih kamnov.", "tri od: žolčne kolike, bolečine pod desnim rebrnim lokom, ki se širijo v desno ramo in hrbet, tiščanje v žlički, izpahovanje, slabost, napenjanje", ""),
        P(2, "Razložite štiri intervencije.", "štiri od: mirovanje, karenca hrane, topli ovitki za sprostitev, spazmolitiki in analgetiki po naročilu, lahka hrana z malo maščob brez ocvrtih in napenjajočih jedi, brez jajčnega rumenjaka",
          "Za štiri 2 točki, za tri 1 točka. Maščobe sprožijo krčenje žolčnika, ki potiska kamne proti izvodilu."),
    ]),
    S("Vnetje srednjega ušesa z vročino", [ZO], "Otrok toži, da ga bolijo ušesa; temperatura je 39,3 °C.", [
        P(1, "Naštejte možne negovalne probleme (dva).", "dva od: bolečina v ušesu, povišana temperatura, slab apetit, pomanjkanje znanja staršev, razdražljivost", ""),
        P(1, "Na kaj smo pozorni pri osebni higieni?", "da voda ne zateče v obolelo uho", ""),
        P(1, "Opišite dva ukrepa za zmanjšanje bolečine.", "lokalno gretje ušesa in analgetiki po naročilu", ""),
        P(2, "Opišite pet intervencij pri povišani temperaturi.", "pet od: merjenje temperature na 2 uri in dokumentiranje, vitalne funkcije, poročanje o odstopanjih, antipiretiki po naročilu, mlačna kopel po naročilu, veliko tekočine, lahka oblačila brez pokrivanja, prezračen in primerno topel prostor",
          "Za pet 2 točki, za štiri ali tri 1 točka."),
    ]),
]
