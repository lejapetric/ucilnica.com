# Zdravstvena nega, poklicna matura, spomladanski rok 2023 (P231-S301-1-1, 8. junij 2023). Naloge RIC, rešitve po
# navodilih za ocenjevanje P231-S301-1-3; razlage so naše.
LETO, ROK = 2023, "spomladanski"
DATUM = "četrtek, 8. junij 2023"
MINUT = 100
TOCKE = (30, 30)
RIC = {
    "pola": "https://www.ric.si/mma/P231-S301-1-1.pdf/20231010112837/?m=1696930117",
    "ocenjevanje": "https://www.ric.si/mma/P231-S301-1-3.pdf/20231010112857/?m=1696930137",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

DEL1 = [
    M(ZA, "Kaj je značilno za sopor?", ["Nemir, strah, neorientiranost, halucinacije.", "Globoka nezavest brez odziva na dražljaje.", "Buden, a neorientiran; občasno se vsega zaveda.",
                                       "Globok spanec, nemir, ne odgovarja, odziva se le na močne dražljaje."], "D", "A je delirij, B koma, C zmedenost (konfuznost)."),
    M(ZA, "Katere so patološke primesi v urinu?", ["Soli, zdravila, sluz, urobilinogen.", "Kri, glukoza, lipidi, cilindri, beljakovine.", "Hormoni, sluz, soli, bilirubin, beljakovine.", "Epitelne celice, barvila, hormoni."], "B",
      "V zdravem urinu ni krvi, glukoze, beljakovin, maščob in cilindrov."),
    M(ZA, "Kdaj pacientu namestimo sidro (svitek iz rjuhe ali brisače)?", ["Pri polsedečem položaju.", "Pri relaksacijskem hrbtnem položaju.", "Pri polbočnem položaju.", "Pri bočnem položaju."], "A",
      "Sidro pod medenico prepreči, da bi pacient v polsedečem položaju drsel proti vznožju."),
    M(VAR, "V katero skupino odpadkov sodi uporabljen pripomoček za inkontinenco?", ["Mešani komunalni.", "Odpadna embalaža.", "Nenevarni odpadki iz zdravstva.", "Nevarni odpadki iz zdravstva."], "C", "Uporabljen pripomoček za inkontinenco je nenevaren odpadek iz zdravstva (če pacient nima nalezljive bolezni)."),
    M(POS, "Kaj ugotavljamo z bronhoskopijo?", ["Pljučne volumne in pretoke.", "Obolenja dihalnih poti, z možnostjo odvzema tkiva.", "Obolenja površine pljuč in plevralnega prostora.", "Obolenja mediastinuma."], "B",
      "A je spirometrija, C torakoskopija, D mediastinoskopija."),
    M(PP, "V kateri položaj namestimo pacienta pri nevrogenem šoku, če je pri zavesti?", ["Stabilni bočni.", "Polsedeči s spuščenimi nogami.", "Na hrbet z nogami, dvignjenimi za 30 cm.",
                                                                                        "Imobiliziramo ga na zajemalnih nosilih vodoravno na hrbtu."], "D",
      "Nevrogeni šok nastane zaradi poškodbe hrbtenjače, zato hrbtenico imobiliziramo."),
    M(INT, "Pacient se zdravi zaradi gastritisa. Katere jedi so primerne?", ["Ajdova kaša z gobami, pleskavica na žaru, sadna solata s smetano.", "Neoluščeni riž, svinjska pečenka, zeljna solata, skutni kolač.",
                                                                            "Pire krompir s špinačo, dušeno telečje meso, jabolčna čežana.", "Kuhan krompir, dušena blitva, ocvrt ribji file, čokoladna tortica."], "C",
      "Lahka, mehka, nemastna hrana brez napenjajočih živil."),
    M(INT, "Kaj je značilno za perniciozno anemijo?", ["Pomanjkanje vitamina B12.", "Pomanjkanje železa.", "Povečan razpad eritrocitov.", "Kopičenje nezrelih malignih levkocitov."], "A",
      "B je sideropenična, C hemolitična anemija, D levkemija."),
    M(VAR, "Katero izolacijo izvajamo pri okužbi s Clostridium difficile?", ["Kapljično.", "Kontaktno.", "Aerogeno.", "Zaščitno."], "B", "Bakterija se prenaša z blatom prek rok in površin."),
    M(ZO, "Kaj določamo s testom TSH pri novorojenčku?", ["Protitelesa proti rdečim krvničkam.", "Bilirubin.", "Fenilalanin.", "Tiroideo stimulirajoči hormon."], "D", "Presejanje za prirojeno hipotirozo."),
    M(ZO, "Kolikšna je normalna frekvenca dihanja zdravega novorojenčka?", ["16–20/min.", "20–25/min.", "25–30/min.", "30–40/min."], "D", "Normalna frekvenca dihanja zdravega novorojenčka je 30–40 vdihov na minuto."),
    M(ZO, "Katere telesne dejavnosti so primerne v nosečnosti?", ["Hoja, plavanje, ples, kolesarjenje, jahanje, košarka.", "Plavanje, potapljanje, odbojka, hoja.",
                                                                 "Hoja, plavanje, ples, vaje za moč rok in nog, vaje za mišice medeničnega dna.", "Plavanje, tek, smučanje, odbojka, badminton."], "C",
      "Odsvetujemo dejavnosti z nevarnostjo padca, udarcev in potapljanje."),
    M(KIR, "Kaj je značilno za področno anestezijo?", [
        "Pacient je pri zavesti, anestetik se vbrizga ob velike živce ali živčne pleteže, ki oživčujejo operativno polje.", "Začasna nezavest z anestetikom, analgetikom in relaksansom.",
        "Začasna nezavest z anestetikom ob velikih živcih.", "Pacient je pri zavesti, anestetik se vbrizga neposredno v operativni predel."], "A", "B je splošna, D lokalna anestezija."),
    K(ZA, 1, "Povežite omejitve (1 timpanično merjenje, 2 rektalno merjenje, 3 merjenje SpO2, 4 merjenje krvnega tlaka): operacija debelega črevesa, driska, nevtropenija; roka s kanilo ali fistulo; vnetje zunanjega ušesa; "
             "mrzle, potne roke, lakirani nohti.", "2, 4, 1, 3", ""),
    K(ZA, 1, "Povežite znake (1 hipoksija, 2 hipertermija, 3 hipoventilacija, 4 hiperventilacija): cianoza, dispneja, aritmija, nemir; tahipneja, mravljinčenje, krči; pulz se pospeši za 8 do 12 utripov na stopinjo, žeja; "
             "plitvo počasno dihanje, znojenje, zmedenost.", "1, 4, 2, 3", ""),
    K(ZA, 1, "Povežite (1 navzea, 2 regurgitacija, 3 adipositas, 4 kaheksija): čezmerno maščevje; huda podhranjenost; siljenje na bruhanje; vračanje iz želodca v usta.", "3, 4, 1, 2", ""),
    K(ZA, 1, "Povežite (1 hematurija, 2 proteinurija, 3 piurija, 4 glikozurija): glukoza v urinu; beljakovine; kri; bakterije in gnoj.", "4, 2, 1, 3", ""),
    K(DUS, 1, "Povežite (1 sedativi, 2 hipnotiki, 3 antipsihotiki, 4 anksiolitiki): uspavala; zdravila proti halucinacijam in blodnjam; pomirjevala; zdravila proti tesnobi.", "2, 3, 1, 4", ""),
    K(PP, 1, "Povežite oskrbo (1 površinsko zadrt tujek, 2 globoko zadrt tujek, 3 nepopolna travmatska amputacija, 4 površinska rana): zaustavimo krvavitev, povoj z gazo, namočeno v fiziološko raztopino, imobiliziramo in dvignemo; "
             "tujek izvlečemo in rano oskrbimo; izpiramo in pokrijemo z obližem; tujek in del telesa stabiliziramo.", "3, 1, 4, 2", "Globoko zadrtega tujka nikoli ne izvlečemo."),
    K(INT, 1, "Povežite znake (1 angina pektoris, 2 akutni miokardni infarkt, 3 sideropenična anemija, 4 levkemija): hujšanje, znojenje, povečane bezgavke in vranica, epistaksa; slab apetit, bledica, šumenje v ušesih, tahikardija; "
              "bolečina za prsnico, ki ne mine; bolečina za prsnico, ki v nekaj minutah popusti.", "4, 3, 2, 1", ""),
    K(ZO, 1, "Povežite (1 mlezivo, 2 prehodno mleko, 3 zrelo mleko, 4 skrito mleko): od 4. do 14. dne; od 1. do 3. dne, rumenkasto, veliko protiteles; med podojem po začetnem mleku, gostejše in mastnejše; od 3. do 4. tedna.",
      "2, 1, 4, 3", ""),
    K(ZO, 1, "Povežite ukrep (1 patološka zlatenica, 2 otitis media, 3 bronhialna astma, 4 tonzilitis): fototerapija; izogibanje alergenom; tekoča in kašasta hrana; gretje ušes.", "1, 3, 4, 2", ""),
    K(ZO, 1, "Povežite znake (1 gestacijski diabetes, 2 glivično vnetje nožnice, 3 preeklampsija, 4 endometrioza): hipertenzija, edemi, proteinurija; belkast izcedek kot sesirjeno mleko, srbenje; boleče menstruacije, neplodnost; "
             "povišana glukoza, glikozurija.", "3, 2, 4, 1", ""),
    K(PP, 1, "Razvrstite poškodovance (1 najprej): zaprti zlom nadlaktnice; zlom štirih zaporednih reber na več mestih; površinska rana na komolcu.", "2, 1, 3", "Večkratni zlomi reber povzročijo nestabilen prsni koš in motijo dihanje."),
    K(ZA, 1, "Razvrstite anogenitalno nego pri ženski (1–5): razpremo sramne ustnice in umijemo od spredaj nazaj; umijemo glutealni in perianalni predel; zaščita postelje, pacientka na hrbtu s skrčenimi nogami; "
             "umijemo nadsramje in dimeljski gubi; pomočnik jo obrne na bok.", "3, 5, 1, 2, 4", "Umivamo od čistejšega proti manj čistemu, zadnjik nazadnje."),
    K(ZA, 1, "Kaj je značilno za ortopnejo?", "oteženo dihanje leže, ki se izboljša, ko se pacient posede ali vstane", ""),
    K(INT, 1, "Opišite paraparezo.", "delna ohromelost obeh nog", ""),
    K(PP, 1, "Pacient krvavi iz rane na stegnu. Na katero arterijo pritisnemo (latinsko)?", "arteria femoralis", "Pritiskamo v dimljah ob sramni kosti."),
    K(ZO, 1, "Naštejte znake napada grand mal pri otroku (tri).", "tri od: obrača oči, mežika, tonično-klonični krči, nezavest, nehoteno izločanje blata in urina, cianoza, pena na ustih, krčevito dihanje, padec, ugriz jezika, prenehanje dihanja", ""),
    K(POS, 1, "V 10-ml ampuli je 1 g zdravila, predpisanih je 200 mg. Koliko ml pripravite?", "2 ml", [(None, "1000 mg v 10 ml je 100 mg/ml"), (None, "200 : 100 = 2 ml")]),
]

DEL2 = [
    S("Kronična bolečina", [ZA], "Pacient z rakom ima kostne metastaze in hude bolečine.", [
        P(1, "Naštejte znake kronične bolečine (tri).", "tri od: jakost od blage do zelo hude, normalne vitalne funkcije, suha topla koža, normalni ali razširjeni zenici, apatija, bolečine ne omenja, če ga ne vprašamo, traja več kot 6 mesecev, "
                                                       "vpliva na življenjske aktivnosti", "Pri akutni bolečini pa se pospešita pulz in dihanje, koža je potna."),
        P(1, "Opišite oceno bolečine z lestvico VAS.", "pacient oceni bolečino od 0 do 10; 0 pomeni brez bolečin, 10 nevzdržno bolečino", ""),
        P(2, "Opišite intervencije pri pacientu z bolečino (pet).",
          "pet od: opazujemo verbalno in neverbalno izražanje; ocenimo jakost; samooskrba; položaj, ki omili bolečino; VF; predpisana terapija; opazujemo učinek in neželene učinke analgetika; pomoč pri življenjskih aktivnostih; dokumentiranje", ""),
    ]),
    S("Stalni urinski kateter", [ZA], "Pacient ima vstavljen stalni urinski kateter.", [
        P(1, "Kdaj in kako pogosto praznimo urinsko vrečko?", "redno na 8 ur ali ko je napolnjena do dveh tretjin", "Upošteva se le popoln odgovor."),
        P(2, "Opišite intervencije (štiri).",
          "štiri od: samooskrba; opazujemo odtok, barvo in količino urina; 2 do 3 litre tekočine; higiena rok; anogenitalna nega dvakrat na dan in po blatu; kateter umivamo krožno stran od sečnice in ga ne vlečemo; čisto perilo; VF; "
          "praznjenje in menjava vrečke; vrečka nižje od mehurja; bilanca tekočine; dokumentiranje", ""),
        P(1, "Kdaj takoj pokličemo zdravnika (tri)?", "tri od: bolečina, vročina ali mrzlica, krvav ali moten urin, urin ne odteka, kateter izpade ali si ga izpuli", ""),
    ]),
    S("Šok", [PP], "Pri poškodovanem pacientu so izraženi znaki šoka.", [
        P(1, "Naštejte vzroke kardiogenega šoka (tri).", "tri od: ishemija srca (infarkt), okvare zaklopk, bolezni srčne mišice, motnje ritma, udarnina srca, zastrupitve, sepsa", ""),
        P(2, "Naštejte znake šoka (šest).", "šest od: slabost, omotica, žeja, bleda potna hladna koža, tahikardija s slabo tipljivim pulzom, tahipneja, hipotenzija, upočasnjena kapilarna polnitev, nemir, apatija, motnje zavesti, oligurija, periferna cianoza",
          "Za 6 znakov 2 točki, za 4 ali 5 znakov 1 točka."),
        P(1, "V kateri položaj namestimo pacienta s kardiogenim šokom?", "sedeči ali polsedeči z nogami, spuščenimi navzdol", ""),
    ]),
    S("Elektroencefalografija", [POS], "Pacient je naročen na EEG.", [
        P(1, "Kaj je EEG?", "neinvazivna preiskava, ki zapiše električno dejavnost možganske skorje", ""),
        P(1, "Naštejte druge funkcijske preiskave (tri).", "tri od: spirometrija, EKG, elektromiografija (EMG), elektronevrografija (ENG)", ""),
        P(2, "Opišite pripravo pacienta (pet).",
          "pet od: identiteta; razložimo postopek; sproščen, v udobnem položaju; nemirnemu pomirjevalo po naročilu; umiti suhi lasje brez laka in utrjevalca; odstrani uhane; pred preiskavo naj je (hipoglikemija vpliva na izvid); "
          "dan prej brez kave in alkohola; le nujna zdravila po nasvetu zdravnika", ""),
    ]),
    S("Pljučnica s kašljem", [INT], "Pacient ima vročino, težko diha, nima apetita in produktivno kašlja.", [
        P(2, "Opišite intervencije pri pacientu, ki izkašljuje (pet).",
          "pet od: samooskrba; rokavice in maska; pri izkašljevanju sedi, nagnjen naprej; papirnati robčki; po izkašljevanju umivanje rok in ustna nega; vaje za izkašljevanje; mikroklima; opazujemo sputum, ga zbiramo in pošljemo na preiskavo; "
          "zdravila in inhalacije; hidracija; abdominalni prijem za lažje izkašljevanje; VF; proste dihalne poti (aspiracija); dokumentiranje", ""),
        P(2, "Opišite ukrepe za primerno mikroklimo (štiri).", "štiri od: redno zračenje brez prepiha, 20 do 22 °C, vlaga 50 do 60 %, po potrebi vlažilec, ne dvigujemo prahu, čiščenje z vlažno krpo, odstranimo dražilce (dim, cvetje)", ""),
    ]),
    S("Hepatitis B", [VAR], "V bolnišnici se zdravi mladostnik, okužen z virusom hepatitisa B.", [
        P(1, "Naštejte načine prenosa (tri).", "tri od: spolni stik, kri (vbod z okuženo iglo, tetoviranje), z matere na plod, druge telesne tekočine", ""),
        P(1, "Kako ravnamo s priborom in posodo?", "pomijemo jih v pomivalnem stroju ali s toplo vodo in običajnim detergentom", "Virus se ne prenaša s hrano, zato posebni ukrepi niso potrebni."),
        P(1, "Kako ravnamo s posteljnim perilom?", "z rokavicami ga odvržemo v koš za umazano perilo; obravnavamo ga enako kot ostalo perilo, ki se pere pri 60 °C ali več", ""),
        P(1, "Kako ravnamo s posteljno posodo in urinsko steklenico?", "strojno ju operemo pri 60 °C (z rokavicami); če to ni mogoče, ju mehansko očistimo in razkužimo z osebno varovalno opremo", ""),
    ]),
    S("Dojenje", [ZO], "Otročnica prvi dan po porodu potrebuje pomoč pri dojenju.", [
        P(1, "Katere so prednosti prvega podoja za novorojenčka (tri)?", "tri od: dobi prve kapljice kolostruma, spodbudi iskalni, sesalni in požiralni refleks, prvi stik z materjo, spodbudi imunski sistem, hitrejše izločanje mekonija, manj zlatenice, razvoj črevesne flore", ""),
        P(2, "Katere težave lahko ovirajo dojenje (pet)?", "pet od: boleče razpokane bradavice, uvlečene ali ploske bradavice, trde boleče dojke, zamašen mlečni vod, zastojna dojka, mastitis, pomanjkanje mleka, absces, akutne bolezni", ""),
    ]),
    S("Hipoglikemija pri otroku z inzulinsko črpalko", [ZO], "Dvanajstletni otrok z diabetesom ima inzulinsko črpalko in znake hipoglikemije; je pri zavesti.", [
        P(2, "Naštejte znake hipoglikemije (pet).", "pet od: sladkor pod 3,6 mmol/l, lakota, tresenje, slaba koordinacija, krči, bledica, znojenje, razdražljivost, zaspanost, tahikardija, bolečine v trebuhu, glavobol, motnje vida, zmedenost, nezavest, vrtoglavica, slabost", ""),
        P(1, "Opišite intervencije (tri).", "tri od: izmerimo sladkor, izključimo črpalko, damo glukozo ali sladkor (med, sladka pijača), VF, nato živilo s sestavljenimi ogljikovimi hidrati (jabolko, mleko, kruh), dokumentiramo",
          "Kdor navede aplikacijo inzulina, dobi 0 točk."),
    ]),
]
