# Zdravstvena nega, poklicna matura, spomladanski rok 2019 (P191-S301-1-1 in 1-2, 11. junij 2019). Naloge RIC, rešitve po
# navodilih za ocenjevanje P191-S301-1-3; razlage so naše. Slika stome je opisana z besedami.
LETO, ROK = 2019, "spomladanski"
DATUM = "torek, 11. junij 2019"
MINUT = (40, 60)
TOCKE = (30, 30)
RIC = {
    "pola1": "https://www.ric.si/mma/p191-s301-1-1/2019100912520235/?m=1570618322",
    "pola2": "https://www.ric.si/mma/p191-s301-1-2/2019100912520353/?m=1570618323",
    "ocenjevanje": "https://www.ric.si/mma/p191-s301-1-3/2019100912520487/?m=1570618324",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

POLA1 = [
    M(POS, "Pacient ima zamašene nosnice in diha skozi usta; predpisan je 28-odstotni kisik. Kateri pripomoček izberemo?", ["Dvorogi nosni kateter.", "Maska venturi.", "Maska z rezervoarjem brez ventilov.", "Maska z rezervoarjem in ventili."], "B",
      "Nosni kateter skozi zamašen nos ne deluje; maska venturi da natančno 28 %."),
    M(ZA, "Kaj je oligurija?", ["Ni izločanja urina.", "Ostanek urina v mehurju.", "Zmanjšano izločanje, 100–400 ml v 24 urah.", "Pogosto uriniranje v majhnih količinah."], "C", "A je anurija (pod 100 ml), D polakisurija."),
    M(INT, "Kaj je hemiplegija?", ["Popolna ohromelost obeh nog.", "Popolna ohromelost ene strani telesa.", "Delna ohromelost ene strani.", "Delna ohromelost obeh nog."], "B", "Hemiplegija je popolna ohromelost ene polovice telesa (npr. po možganski kapi); delna ohromelost se imenuje hemipareza."),
    M(VAR, "S katerimi postopki zagotavljamo asepso?", ["Čiščenje, dezinfekcija, deratizacija.", "Čiščenje, dezinfekcija, dekolonizacija.", "Čiščenje, dezinfekcija, dekontaminacija.", "Čiščenje, dezinfekcija, sterilizacija in tehnika nedotikanja."], "D", "Asepso (stanje brez mikroorganizmov) zagotavljamo s čiščenjem, dezinfekcijo, sterilizacijo in tehniko nedotikanja (no-touch)."),
    M(POS, "Kaj so digestivi?", ["Spodbujajo izločanje prebavnih encimov.", "Zmanjšajo peristaltiko.", "Nevtralizirajo kislino.", "Pospešujejo odvajanje."], "A", "Digestivi spodbujajo izločanje prebavnih encimov in s tem prebavo."),
    M(PP, "Pri kateri zastrupitvi je dovoljeno izzivanje bruhanja?", ["Jedke snovi.", "Organska topila.", "Zdravila, če je pri zavesti.", "Pesticidi."], "C", "Bruhanje smemo izzvati le pri zastrupitvi z zdravili, če je pacient pri polni zavesti. Pri jedkih snoveh in organskih topilih bi bruhanje ponovno poškodovalo požiralnik oziroma povzročilo aspiracijo."),
    M(INT, "Kateri so vzroki hiperglikemije?", ["Premalo hrane.", "Prevelik odmerek inzulina.", "Alkohol na prazen želodec in napor.", "Več hrane in manj inzulina, kot ga potrebuje."], "D", "A, B in C povzročijo hipoglikemijo."),
    M(INT, "Kateri so znaki možganske kapi?", ["Hemiplegija ali hemipareza, motnje govora in vida, povešen ustni kot.", "Tetraplegija, bolečina za prsnico.", "Monopareza, vročina, driska.", "Paraplegija, cianoza."], "A", "Pri možganski kapi se pojavijo hemiplegija ali hemipareza, motnje govora in vida ter povešen ustni kot."),
    M(ZO, "Kateri hormon pospešuje krčenje maternice?", ["Oksitocin.", "Prolaktin.", "FSH.", "LH."], "A", "Oksitocin pospešuje krčenje maternice (popadke) in izločanje mleka; prolaktin spodbuja nastajanje mleka."),
    M(ZO, "Kakšno je prehodno blato dojenčka?", ["Rjavo, fekulentnega vonja.", "Zlatorumeno, kašasto, kislega vonja.", "Zlatorumeno, cilindrično.", "Črnozeleno, lepljivo."], "B", "Ključ RIC zlatorumeno kašasto blato šteje za prehodno blato."),
    M(ZO, "Katera živila so primerna za šolarja z diabetesom?", ["Ocvrte ribe, krompirjeva solata.", "Klobasa s kislim zeljem in žganci.", "Dušena teletina, kuhan krompir, zelena solata.", "Svinjska pečenka, kruhov cmok."], "C", "Za šolarja z diabetesom je primerna dušena teletina s kuhanim krompirjem in solato; ocvrte in mastne jedi ter kruhovi cmoki niso primerni."),
    K(ZA, 1, "Povežite (1 100–110 utripov/min, 2 60–80 utripov/min, 3 25–30 vdihov/min, 4 14–18 vdihov/min): dihanje dojenčka; dihanje odraslega; pulz dveletnika; pulz odraslega.", "3, 4, 1, 2", ""),
    K(ZA, 1, "Povežite ukrep (1 hipertermija, 2 hipertenzija, 3 hipoksija, 4 ekspektoracija): manj soli in maščob; odvzem sputuma; kisik; antipiretik.", "2, 4, 3, 1", ""),
    K(ZA, 1, "Povežite (1 med naporom, 2 urgentna, 3 prelivna, 4 funkcionalna inkontinenca): ne pride do stranišča; pri dvigovanju in kihanju; kapljanje iz polnega mehurja; nenadna močna potreba.", "4, 1, 3, 2", ""),
    K(KIR, 1, "Povežite (1 diabetična noga, 2 razjeda zaradi pritiska, 3 golenja razjeda, 4 maligna kožna rana): angiopatija in nevropatija; vraščanje malignih celic; dolgotrajen pritisk ali strižna sila; kronično vensko popuščanje.", "1, 4, 2, 3", ""),
    K(KIR, 1, "Povežite (1 ureznina, 2 raztrganina, 3 obstrelna, 4 vstrelna rana): projektil s kanalom, ki se konča v telesu; nepravilni robovi z žepi; gladki ravni robovi; projektil oplazi telo (strelni žleb).", "4, 2, 1, 3", ""),
    K(PP, 1, "Povežite (1 blaga podhladitev otroka, 2 zmerna otroka, 3 huda otroka, 4 zmerna odraslega): pod 32,0 °C; 36,4–36,0 °C; 35,9–32,0 °C; 32,0–28,0 °C.", "3, 1, 2, 4", ""),
    K(ZO, 1, "Povežite (1 gestacijski diabetes, 2 preeklampsija, 3 zunajmaternična nosečnost, 4 hemolitična bolezen ploda): visok tlak, beljakovine v urinu, edemi; visoka glukoza; pozitiven indirektni Coombsov test; krvavitev, bolečina spodaj, hCG.",
      "2, 1, 4, 3", ""),
    K(ZO, 1, "Povežite (1 Guthriejev test, 2 TSH-test, 3 vitamin K, 4 APGAR): vitalnost; fenilalanin; hemoragična bolezen; TSH.", "4, 1, 3, 2", ""),
    K(ZO, 1, "Povežite (1 regurgitacija, 2 eksplozivno bruhanje, 3 zmerna dehidracija, 4 huda dehidracija): vračanje majhnih količin; udrte oči, suha usta, manj urina; silovito bruhanje; bledica, tahikardija, motnje zavesti, anurija.", "1, 3, 2, 4", ""),
    K(PP, 1, "Razvrstite poškodovance (1 najprej): zvin gležnja; obsežna opeklina leve roke; zaprti zlom golenice.", "3, 1, 2", ""),
    K(VAR, 1, "Razvrstite ukrepe pri vbodu z uporabljeno iglo (1–5): izpiramo pod mlačno vodo; oskrbimo rano; razkužimo z alkoholnim razkužilom; obvestimo vodjo ali zdravnika; iztisnemo kri.", "2, 4, 3, 5, 1", ""),
    K(ZA, 1, "Pacient globoko spi, odziva se le na močne dražljaje in ne odgovarja. Kako imenujemo motnjo?", "sopor", ""),
    K(ZA, 1, "Naštejte posledice podhranjenosti (tri).", "tri od: motnje delovanja organov, slabša odpornost, pogostejše okužbe in vnetja, izčrpanost, slabše zdravljenje, dehidracija, večja nevarnost razjede zaradi pritiska, smrt", ""),
    K(ZA, 1, "Opišite drugo stopnjo razjede zaradi pritiska.", "povrhnja poškodba kože z odrgnino ali mehurjem (poškodovani povrhnjica in usnjica)", ""),
    K(ZA, 1, "Kako zmanjšamo slab zadah iz ust (tri)?", "tri od: redna ustna higiena (zobje, zobna nitka), čiščenje jezika, opustitev kajenja, ustne vode in čaji, zdravljenje vzroka, dovolj tekočine, obiski pri zobozdravniku", ""),
    K(INT, 1, "Naštejte akutna zapleta sladkorne bolezni.", "hipoglikemija in hiperglikemija", ""),
    K(ZO, 1, "Kako preprečujemo opekline pri dojenčku (tri)?", "tri od: preverimo temperaturo vode, hrane in pijače, zaščitimo grelna telesa, nedostopne posode z vročo vsebino, nadzor, varno sončenje, zaščitene vtičnice", ""),
    K(ZO, 1, "Naštejte znake hemofilije pri otroku (dva).", "dva od: modrice in otekli sklepi že po manjših udarcih, spontane krvavitve, krvavitev se ne ustavi", ""),
    K(POS, 1, "Predpisanih je 500 mg, v 2-ml ampuli je 1 g. Koliko ml pripravite?", "1 ml", [(None, "1000 mg v 2 ml je 500 mg/ml"), (None, "500 : 500 = 1 ml")]),
]

POLA2 = [
    S("Urostoma", [KIR], "Pacient ima izločalno stomo. Na sliki je stoma, skozi katero se izloča urin.", [
        P(1, "Poimenujte stomo s slike.", "urostoma", ""),
        P(2, "Opišite intervencije (štiri).", "štiri od: opazujemo kožo okoli stome; opazujemo pretok, količino, barvo in vonj urina; oskrba stome; higiena kože; 2 do 3 litre tekočine; počutje in VF; psihična podpora; udobna oblačila; bilanca; dokumentiranje", ""),
        P(1, "Naštejte zaplete (tri).", "tri od: krvavitev, okužba, anurija, zastoj urina, edem, hematom, dermatitis, ugreznjenje stome, alergija na lepilo", ""),
    ]),
    S("Rokavice", [VAR], "Preprečevanje okužb, povezanih z zdravstvom.", [
        P(2, "Kdaj uporabimo nesterilne rokavice (štiri)?", "štiri od: nevarnost stika s krvjo, slino in izločki, poškodovana koža rok, pacient v izolaciji, spremembe na pacientovi koži, čiščenje pripomočkov, prenos kužnin, ustna nega, anogenitalna nega", ""),
        P(2, "Opišite pravila uporabe rokavic (štiri).",
          "štiri od: prava velikost in vrsta; le za eno opravilo in enega pacienta; zamenjamo jih, če se strgajo ali onesnažijo; so za enkratno uporabo in jih pravilno zavržemo; pred njimi in po njih razkužimo roke; v škatlo segamo z razkuženo roko", ""),
    ]),
    S("Zastrupitev z alkoholom", [PP], "Osemnajstletnik je na zabavi popil veliko alkohola; je pri zavesti, a ima znake akutne zastrupitve.", [
        P(2, "Naštejte znake (pet).",
          "pet od: vonj po alkoholu, počasno plitvo dihanje, hiter slabo tipljiv pulz, vrtoglavica, slabost in bruhanje, motnje govora in zavesti, ohlapne mišice, slaba koordinacija, nistagmus, slaba pozornost, evforija, podhladitev, hipotenzija, aritmija, zastoj dihanja", ""),
        P(2, "Opišite ukrepe (štiri).",
          "štiri od: varnost in zaščitna oprema; 112; prosta dihalna pot, iščemo poškodbe; pomirimo ga in preprečimo samopoškodbe; ker je pri zavesti, izzovemo bruhanje; pokrijemo ga; monitoring in VF; ugotovimo, kaj je zaužil; prevoz; ob nezavesti stabilni bočni položaj", ""),
    ]),
    S("Po operaciji kolena", [KIR], "Pacient je imel operacijo kolena.", [
        P(2, "Naštejte možne pooperativne zaplete (pet).", "pet od: hipoksija, zastoj dihanja, krvavitev, šok, okužba, globoka venska tromboza, tromboflebitis, pljučna embolija, atelektaze, pljučnica, atonija črevesja, ileus, bruhanje, bolečina, razprtje rane", ""),
        P(2, "Na kaj smo pozorni pri opazovanju bolečine (pet)?", "pet od: izražanje bolečine, vrsta in jakost, mesto, trajanje, čas pojava, spremembe VF, kaj jo poslabša ali omili, vpliv na življenjske aktivnosti, spremljajoče težave, zavest in čustva", ""),
    ]),
    S("Diabetično stopalo", [INT], "Pacient z diabetesom je ogrožen za diabetično stopalo.", [
        P(1, "Kaj je sladkorna bolezen?", "kronična presnovna bolezen, pri kateri trebušna slinavka ne izloča (dovolj) inzulina, kar zmoti presnovo ogljikovih hidratov, maščob in beljakovin", ""),
        P(1, "Naštejte druge kronične zaplete (tri).", "tri od: nefropatija, retinopatija, nevropatija, arterioskleroza", ""),
        P(2, "Opišite preventivne intervencije (pet).",
          "pet od: redno umivanje nog z mlačno vodo in blagim milom; odstranjevanje poroženele kože; dobro sušenje med prsti; nohte striže ravno; dnevni pregled stopal; tople nogavice brez tesne elastike; udobna obutev z vložki; ne hodi bos; nog ne greje z grelnimi telesi; dobro uravnan sladkor", ""),
    ]),
    S("Telesna dejavnost v nosečnosti", [ZO], "Nosečnica je v četrtem mesecu nosečnosti.", [
        P(1, "Naštejte primerne dejavnosti (tri).", "tri od: hoja, plavanje, ples, vaje za moč rok in nog, vaje za medenično dno", ""),
        P(1, "Katerim dejavnostim naj se izogiba (tri)?", "tri od: kolesarjenje, jahanje, potapljanje, smučanje, skvoš, kontaktni športi, dejavnosti s hitrimi spremembami položaja, udarci, padci in velikimi napori", ""),
        P(2, "Kdaj mora dejavnost takoj prekiniti (štiri)?", "štiri od: močne bolečine v trebuhu, bolečine v mečih, hrbtenici ali medenici, krvavitev iz nožnice, oteženo dihanje, omotica, slabost, hud glavobol", ""),
    ]),
    S("Sednost pri dojenčku", [ZO], "Trimesečni dojenček ima v plenični regiji pordelo, oteklo in bolečo kožo.", [
        P(1, "Naštejte vzroke sednosti (tri).", "tri od: vlaga v kožnih gubah (urin, driska, potenje), alergija na plenice ali pralna sredstva, slaba higiena, premalo pogosto previjanje", ""),
        P(2, "Opišite intervencije (štiri).", "štiri od: kožo dobro umijemo in osušimo, negovalno mazilo, nekaj časa brez plenic (zračenje), redna menjava plenic, čustvena podpora, opazovanje kože, dokumentiranje", ""),
    ]),
    S("Železo pri sideropenični anemiji", [ZO], "Desetletnik ima sideropenično anemijo in predpisan sirup z železom.", [
        P(2, "Naštejte živila, ki naj jih uživa (pet).", "pet od: rdeče meso, ribe, jajca, polnovredna žita, semena, oreški, stročnice, temnozelena zelenjava, rdeča pesa, suho sadje, kakav in temna čokolada", ""),
        P(1, "Na kaj smo pozorni pri dajanju železa (dva)?", "dva od: zjutraj na tešče, skupaj z vitaminom C, ne z mlekom ali mlečnimi izdelki, po zaužitju naj popije vodo ali splakne usta, pravila varne aplikacije",
          "Vitamin C izboljša vsrkavanje, kalcij iz mleka ga zavira; izpiranje varuje zobe pred obarvanjem."),
    ]),
]
