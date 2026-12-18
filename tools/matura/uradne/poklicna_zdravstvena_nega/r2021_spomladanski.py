# Zdravstvena nega, poklicna matura, spomladanski rok 2021 (P211-S301-1-1, 10. junij 2021). Naloge RIC, rešitve po
# navodilih za ocenjevanje P211-S301-1-3; razlage so naše.
LETO, ROK = 2021, "spomladanski"
DATUM = "četrtek, 10. junij 2021"
MINUT = 100
TOCKE = (30, 30)
RIC = {
    "pola": "https://www.ric.si/mma/p211-s301-1-1-pdf/2021101409222937/?m=1634196149",
    "ocenjevanje": "https://www.ric.si/mma/p211-s301-1-3-pdf/2021101409222952/?m=1634196149",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

DEL1 = [
    M(ZA, "Kaj je značilno za somnolenco?", ["Zaspan, prebudijo ga fiziološki dražljaji, odgovarja na preprosta vprašanja.", "Globoka nezavest brez odziva.", "Globok spanec, odziva se le na močne dražljaje.", "Napačno doživlja okolje, zmeden, tesnoben."], "A",
      "B je koma, C sopor, D delirij."),
    M(ZO, "Kaj ugotavljamo s perianalnim odtisom?", ["Maščobe v blatu.", "Bakterije v blatu.", "Jajčeca človeške podančice.", "Neprebavljene ostanke hrane."], "C", "S perianalnim odtisom (lepilni trak ob zadnjiku) ugotavljamo jajčeca človeške podančice."),
    M(INT, "Kateri so znaki pljučne embolije?", ["Bradipneja, hipertenzija, stridor.", "Dispneja, tahipneja, dušenje, bolečina v prsnem košu, hemoptiza.", "Kussmaulovo dihanje, hematemesis.", "Hipotenzija, ortopneja, nizka SpO2."], "B",
      "Strdek zamaši pljučno arterijo, zato pacient nenadoma težko diha; hemoptiza je izkašljevanje krvi."),
    M(VAR, "Kam odvržemo rokavice, uporabljene pri pacientu, ki ni v izolaciji?", ["Embalaža.", "Mešani komunalni.", "Nevarni odpadki iz zdravstva.", "Nenevarni odpadki iz zdravstva."], "D", "Rokavice, uporabljene pri pacientu brez nalezljive bolezni, sodijo med nenevarne odpadke iz zdravstva."),
    M(POS, "Kaj ugotavljamo s torakoskopijo?", ["Obolenja mediastinuma.", "Obolenja površine pljuč in plevralnega prostora, z odvzemom tkiva.", "Obolenja sapnika in sapnic.", "Pljučne volumne."], "B", "S torakoskopijo pregledamo površino pljuč in plevralni prostor ter lahko odvzamemo vzorec tkiva."),
    M(PP, "V kateri položaj namestimo pacienta pri kardiogenem šoku, če je pri zavesti?", ["Polsedeči z nogami navzdol.", "Na zajemalna nosila vodoravno.", "Stabilni bočni.", "Na hrbet z dvignjenimi nogami."], "A", "Pri kardiogenem šoku pacienta, ki je pri zavesti, namestimo v polsedeči položaj z nogami navzdol, da razbremenimo srce; dvignjene noge bi povečale dotok krvi v oslabelo srce."),
    M(INT, "Pacient z rakom ima nevtropenijo. Katere jedi so primerne?", ["Ajdova kaša z gobami, pečen zrezek, zelena solata.", "Zelenjavna juha s svežim peteršiljem, palačinke z naravnim medom.",
                                                                        "Telečja pečenka s svežimi zelišči, krompirjeva solata.", "Kuhan krompir, dušena blitva, pečen ribji file."], "D",
      "Samo toplotno obdelana hrana; sveža zelišča, surova solata in nepasterizirani med lahko vsebujejo mikroorganizme."),
    M(INT, "Kaj je značilno za diabetično mikroangiopatijo?", ["Akutni zaplet z aterosklerozo arterij nog.", "Akutni zaplet z nevropatijo.", "Kronični zaplet, značilni sta nefropatija in retinopatija.",
                                                             "Kronični zaplet z aterosklerozo možganskih in koronarnih žil."], "C", "Mikro pomeni drobne žile (ledvice, mrežnica); D je makroangiopatija."),
    M(VAR, "Katero izolacijo izvajamo pri okužbi z VRE?", ["Zaščitno.", "Aerogeno.", "Kapljično.", "Kontaktno."], "D", "VRE se prenaša z dotikom, zato izvajamo kontaktno izolacijo."),
    M(ZO, "Kaj določamo z Guthriejevim testom?", ["Bilirubin.", "Fenilalanin v krvi.", "Protitelesa proti eritrocitom.", "TSH."], "B", "Z Guthriejevim testom pri novorojenčku določamo fenilalanin v krvi (presejanje za fenilketonurijo)."),
    M(ZO, "Kolikšna je normalna frekvenca pulza zdravega dojenčka?", ["120/min.", "90/min.", "80/min.", "70/min."], "A", "Normalni pulz zdravega dojenčka je okoli 120 udarcev na minuto, precej višji kot pri odraslem."),
    M(ZO, "Kakšna je nega otročnice z ragadami?", ["Prekine dojenje, hladni obkladki, antibiotik.", "Prekine dojenje, topli obkladki, analgetik.",
                                                   "Najprej pristavi k manj boleči dojki, otrok zajame bradavico in kolobar; bradavico osuši na zraku in namaže z materinim mlekom ali mazilom.", "Najprej k bolj boleči dojki, topli obkladki."], "C",
      "Otrok na začetku podoja sesa najmočneje, zato začne pri manj boleči dojki."),
    M(KIR, "Kaj je značilno za lokalno anestezijo?", ["Pri zavesti, anestetik ob velikih živcih.", "Pri zavesti, anestetik se vbrizga neposredno v operativni predel.", "Nezavest z anestetikom ob živcih.", "Začasna nezavest z več zdravili."], "B",
      "A je področna, D splošna anestezija."),
    K(ZA, 1, "Povežite ukrep z vrednostjo (1 160/95 mm Hg, 2 38,9 °C, 3 35,2 °C, 4 SpO2 89 %): ogrejemo prostor in pacienta; antipiretik in tekočina; manj soli in maščob, gibanje; kisik in Fowlerjev položaj.", "3, 2, 1, 4", ""),
    K(ZA, 1, "Povežite (1 hipoventilacija, 2 hiperventilacija, 3 hipotermija, 4 hipertermija): telo izgublja več toplote, kot je proizvede, okorni gibi, zmedenost; plitvo počasno dihanje, znojenje; pulz se pospeši za 8 do 12 na stopinjo; "
             "tahipneja, mravljinčenje, krči.", "3, 1, 4, 2", ""),
    K(ZA, 1, "Povežite (1 polifagija, 2 polidipsija, 3 disfagija, 4 dispepsija): povečana lakota; slaba prebava; povečana žeja; zastajanje hrane v požiralniku.", "1, 4, 2, 3", ""),
    K(INT, 1, "Povežite (1 hemohezija, 2 melena, 3 meteorizem, 4 tenezem): črno mazavo blato; boleče siljenje na blato; sveža kri v blatu; napihnjenost.", "2, 4, 1, 3", ""),
    K(POS, 1, "Povežite (1 ekspektoransi, 2 bronhodilatatorji, 3 antimikotiki, 4 antihistaminiki): proti alergiji; proti glivam; olajšajo izkašljevanje; razširijo bronhije.", "4, 3, 1, 2", ""),
    K(PP, 1, "Povežite oskrbo (1 zastrupitev z zdravili, 2 ožig meduze, 3 vbod morskega pajka, 4 zaužitje jedke snovi): morska voda, etanol ali kis; vroča voda; očistimo usta, majhne količine vode, ne izzivamo bruhanja; "
             "po posvetu z zdravnikom izzovemo bruhanje in damo aktivno oglje.", "2, 3, 4, 1", ""),
    K(INT, 1, "Povežite (1 perniciozna, 2 sideropenična, 3 hemolitična anemija, 4 levkemija): hujšanje, povečane bezgavke in vranica, trombocitopenija; pomanjkanje B12, pekoč rdeč jezik, izguba občutka v udih; "
              "pomanjkanje železa; povečan razpad eritrocitov, temen urin, ikterus.", "4, 1, 2, 3", ""),
    K(ZO, 1, "Povežite (1 mekonij, 2 mlezivo, 3 prehodno blato, 4 prehodno mleko): črnozeleno lepljivo blato; zlatorumeno kašasto blato; gostejše mastno mleko po začetnem; rumenkasto mleko 1. do 3. dne.", "1, 3, 4, 2",
      "Ključ RIC tukaj zamenja imeni mleziva in prehodnega mleka: »mlezivo« (kolostrum) nastaja prve dni, a ključ ga poveže z mlekom, ki se pojavi med podojem."),
    K(ZO, 1, "Povežite ukrep (1 celiakija, 2 tonzilitis, 3 patološka zlatenica, 4 vnetje sečil): fototerapija; pitje in anogenitalna nega; tekoča kašasta hrana; brez glutena.", "3, 4, 2, 1", ""),
    K(ZO, 1, "Povežite (1 endometrioza, 2 spontani splav, 3 preeklampsija, 4 rak materničnega vratu): krvavitev iz nožnice in krči maternice; boleče menstruacije, neplodnost; krvavitve po menopavzi, smrdeč izcedek; hipertenzija, edemi, proteinurija.",
      "2, 1, 4, 3", ""),
    K(PP, 1, "Razvrstite poškodovance (1 najprej): dermalna opeklina stopala; izpah leve rame; nezavest.", "2, 3, 1", ""),
    K(ZA, 1, "Razvrstite anogenitalno nego pri moškem (1–5): nadsramje in dimeljski gubi; glutealni in perianalni predel; pomočnik ga obrne na bok; glavica, koren penisa in modnik; zaščita postelje, pacient na hrbtu s pokrčenimi nogami.",
      "2, 5, 4, 3, 1", "Kožico po umivanju vrnemo, sicer bi nastala parafimoza."),
    K(ZA, 1, "Kaj je značilno za dispnejo?", "oteženo, naporno dihanje; pacient lovi sapo, čuti tesnobo, diha s pomožnimi mišicami", ""),
    K(INT, 1, "Opišite tetraplegijo.", "popolna ohromelost vseh štirih udov", ""),
    K(PP, 1, "Pacient krvavi iz rane na levem licu. Na katero arterijo pritisnemo (latinsko)?", "arteria facialis (ali arteria carotis na levi strani vratu)", ""),
    K(ZO, 1, "Naštejte znake prirojene srčne napake pri otroku (tri).", "tri od: dispneja, cianoza, izstopajoče vratne vene, motnje ritma, hipoksemija, sinkopa, edemi, betičasti prsti, utrujenost ob naporu, slab apetit, potenje, zaostajanje v rasti", ""),
    K(POS, 1, "V 10-ml ampuli sta 2 g zdravila, predpisanih je 400 mg. Koliko ml pripravite?", "2 ml", [(None, "2000 mg v 10 ml je 200 mg/ml"), (None, "400 : 200 = 2 ml")]),
]

DEL2 = [
    S("Ocena zavesti po poškodbi glave", [PP, ZA], "Pacient je utrpel poškodbo glave in se dogodka ne spominja.", [
        P(2, "Po katerih merilih ocenimo zavest (pet)?", "pet od: mišljenje in zaznavanje, govor, izražanje in presoja, koordinacija gibov in refleksi, smiselno odzivanje, orientacija, odziv na bolečino, reakcija zenic, odpiranje oči", ""),
        P(1, "Opišite normalno zavest.", "človek je buden, orientiran v času, kraju in prostoru ter kritično presoja dogajanje", ""),
        P(1, "S katerima lestvicama ocenjujemo zavest?", "lestvica Glasgow (GCS) in lestvica AVPU", ""),
    ]),
    S("Blato", [ZA], "Pacient ima težave pri odvajanju blata.", [
        P(1, "Kakšna sta konsistenca in oblika normalnega blata?", "mehko in čvrsto; formirano, obdrži cilindrično obliko", ""),
        P(1, "Kakšno je bolezensko spremenjeno blato (tri)?", "tri od: grudasto, kašasto, mazavo, vodeno, penasto, v obliki bobkov, v obliki svinčnika ali traku", "Blato v obliki svinčnika lahko kaže na zožitev danke."),
        P(1, "Kaj vpliva na barvo blata (tri)?", "tri od: žolčna barvila, hrana in pijača (pesa, borovnice, vino), zdravila (npr. železo), krvavitev iz prebavil, bolezni prebavil", ""),
        P(1, "Katere primesi vidimo s prostim očesom (tri)?", "tri od: neprebavljena hrana, sluz, kri, gnoj, črevesni zajedavci (gliste)", ""),
    ]),
    S("Hemoragični šok", [PP], "Poškodovanec v prometni nesreči ima zunanjo vensko krvavitev in znake šoka.", [
        P(2, "Naštejte znake šoka (šest).", "šest od: slabost, omotica, žeja, bledica ali periferna cianoza, potna hladna koža, tahikardija z nitkastim pulzom, tahipneja, hipotenzija, upočasnjena kapilarna polnitev, strah, nemir, agresija, apatija, motnje zavesti, oligurija",
          "Za šest 2 točki, za pet ali štiri 1 točka."),
        P(2, "Opišite ukrepe (pet).",
          "pet od: varnost in ocena; 112; zaustavimo krvavitev; na hrbtu z nogami, dvignjenimi za 30 cm; prosta dihalna pot; kisik; kapilarna polnitev, vratne vene, monitoring, SpO2 nad 95 %; zdravila in infuzija; pokrijemo ga; pomirimo; nič per os; hiter prevoz",
          "Za 2 točki morajo biti navedeni klic 112, zaustavitev krvavitve in položaj z dvignjenimi nogami."),
    ]),
    S("Elektrokardiografija", [POS], "Pacient je naročen na EKG.", [
        P(1, "Kaj je EKG?", "preiskava, ki zapiše električno dejavnost srca", ""),
        P(1, "Naštejte druge funkcijske preiskave (tri).", "tri od: spirometrija, EEG, EMG, ENG", ""),
        P(2, "Opišite pripravo pacienta (pet).",
          "pet od: identiteta; razložimo postopek; sproščen (napete mišice motijo zapis); leži na hrbtu z iztegnjenimi sproščenimi udi; čista suha koža; sleče se do pasu; kožo razmastimo z alkoholom in počakamo, da se posuši; moteče dlake z dovoljenjem obrijemo", ""),
    ]),
    S("Bronhitis in kisik", [INT], "Pacient z bronhitisom ima predpisan kisik.", [
        P(2, "Naštejte znake hipoksije (pet).", "pet od: SpO2 pod 95 %, cianoza ali bledica, dispneja, tahipneja ali hipoventilacija, aritmija ali tahikardija, spremenjen tlak, motnje zavesti, glavobol, tesnoba, nemir, slabost in bruhanje", ""),
        P(2, "Opišite intervencije pri dihanju in krvnem obtoku (pet).",
          "pet od: opazujemo dihanje, SpO2 in VF; proste dihalne poti in aspiracija; mikroklima 20 do 22 °C, vlaga 40 do 60 %; sedeči ali polsedeči položaj; dihalne vaje in gibanje; pomoč pri izkašljevanju; inhalacije; kisik; dokumentiranje", ""),
    ]),
    S("Hepatitis B in vbod z iglo", [VAR], "V bolnišnico je sprejet pacient z okužbo z virusom hepatitisa B.", [
        P(1, "Naštejte načine prenosa (tri).", "tri od: spolni stik, kri, slina, urin, vbod z okuženo iglo ali tetoviranje, z matere na plod, materino mleko", ""),
        P(1, "Kako preprečujemo okužbo (tri)?",
          "tri od: cepljenje, varna spolnost, preprečevanje vbodov (igle v zbiralnik do dveh tretjin, ne pokrivamo jih), sterilni pripomočki za tetoviranje, standardni ukrepi, ločevanje odpadkov, osebna varovalna oprema, pregled krvi pred transfuzijo, pravilno ukrepanje ob incidentu", ""),
        P(2, "Opišite ukrepe pri poškodbi kože z uporabljenim ostrim predmetom (pet).",
          "iztisnemo kri in pustimo, da teče; spiramo pod tekočo vodo ali s fiziološko raztopino; razkužimo z alkoholnim razkužilom 2 do 3 minute; sterilno oskrbimo in pokrijemo z vodotesnim obližem; incident prijavimo nadrejenemu oziroma službi za bolnišnične okužbe",
          "Ukrepi morajo biti v pravilnem zaporedju; za štiri 1 točka."),
    ]),
    S("Dojenje", [ZO], "Mati želi po porodu dojiti.", [
        P(1, "Kdaj po porodu naj prvič podoji?", "v prvih 30 minutah (čim prej)", ""),
        P(2, "Opišite prednosti dojenja za otroka (pet).",
          "pet od: vsa hranila, prilagojena otroku; zaščitne snovi proti okužbam; spodbuja lastno imunost; lahko prebavljivo; manj alergij; čustvena povezanost; sterilno, toplo, vedno na voljo; manj avtoimunskih bolezni; razvoj čeljusti in zob; manj debelosti", ""),
    ]),
    S("Hipoglikemija pri šolarju", [ZO], "Šolar se zdravi zaradi diabetesa.", [
        P(1, "Naštejte vzroke hipoglikemije (tri).", "tri od: prevelik odmerek inzulina, premajhen, izpuščen ali prepozen obrok, prevelika ali nenačrtovana telesna dejavnost, stres, okužbe z drisko ali bruhanjem, droge, alkohol", ""),
        P(2, "Naštejte znake hipoglikemije (pet).", "pet od: sladkor pod 3,5 mmol/l, lakota, tresenje, krči, bledica, znojenje, razdražljivost, utrujenost, tahikardija, bolečine v trebuhu, slabost, glavobol, motnje vida, motnje zavesti", ""),
    ]),
]
