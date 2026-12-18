# Zdravstvena nega, poklicna matura, spomladanski rok 2016 (P161-S301-1-1 in 1-2, 8. junij 2016). Naloge RIC, rešitve po
# navodilih za ocenjevanje P161-S301-1-3; razlage so naše. Do leta 2019 je izpit imel dve izpitni poli.
LETO, ROK = 2016, "spomladanski"
DATUM = "sreda, 8. junij 2016"
MINUT = (40, 60)
TOCKE = (30, 30)
RIC = {
    "pola1": "https://www.ric.si/mma/p161-s301-1-1/2016101212452870/?m=1476269070",
    "pola2": "https://www.ric.si/mma/p161-s301-1-2/2016101212452910/?m=1476269071",
    "ocenjevanje": "https://www.ric.si/mma/p161-s301-1-3/2016101212453058/?m=1476269072",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

POLA1 = [
    M(ZA, "Kaj je hiperventilacija?", ["Hitro, površinsko dihanje, pri katerem pacient izdiha več CO2, zato se poruši ravnotežje med O2 in CO2.", "Plitvo, počasno dihanje z zastajanjem CO2.",
                                      "Nenormalno globoko, enakomerno in hitro dihanje.", "Nepravilen ritem z obdobji apneje."], "A",
      "B je hipoventilacija, C Kussmaulovo, D Cheyne-Stokesovo dihanje."),
    M(ZA, "Kaj je somnolenca?", ["Buden, a neorientiran.", "Globoko spi, odziva se le na močne dražljaje.", "Zaspan, odziva se na glasen klic in odgovarja na preprosta vprašanja.", "Dezorientiran s halucinacijami."], "C",
      "A je zmedenost, B sopor, D delirij."),
    M(INT, "Kaj je melena?", ["Sveža kri v blatu pri krvavitvi iz spodnjih prebavil.", "Črno, mazavo blato zaradi krvavitve iz zgornjih prebavil.",
                             "Sveža kri na blatu s pekočo bolečino.", "Svetlo blato zaradi zapore žolčevoda."], "B",
      "Kri iz želodca ali dvanajstnika se med potjo prebavi in obarva blato črno. A je hemohezija, D aholično blato."),
    M(ZA, "V katerem položaju nastane strižna sila in s tem nevarnost razjede?", ["Na boku.", "Na hrbtu.", "Na trebuhu.", "V polsedečem položaju."], "D",
      "Telo drsi navzdol, koža pa ostane prilepljena na rjuho, zato se globlja tkiva premaknejo proti koži in žile se pretrgajo."),
    M(VAR, "Kako se okužba prenaša transmisivno?", ["S spolnim odnosom.", "Z okuženo hrano ali vodo.", "Z ugrizom ali pikom okuženih žuželk.", "S kapljicami pri kihanju."], "C",
      "Primer je klopni meningoencefalitis ali malarija."),
    M(POS, "Kdaj najpogosteje izvajamo kapilarni odvzem krvi?", ["Za glukozo in INR.", "Za hemoglobin in elektrolite.", "Za koagulacijo in kisik.", "Za glukozo in hemokulturo."], "A",
      "Za oba testa zadošča kapljica krvi iz prsta. Hemokultura zahteva vensko kri."),
    M(PP, "Kateri so značilni znaki vročinske kapi?", ["Rdeč obraz, žeja, počasno dihanje, počasen pulz, znižana temperatura.", "Zaripel rdeč obraz, žeja, suha usta, hitro plitvo dihanje, hiter slabo tipljiv pulz, povišana temperatura.",
                                                      "Bledica, bruhanje, hladna koža, počasen pulz.", "Pomodrelost, bruhanje, nizek tlak, znižana temperatura."], "B",
      "Telo se ne more več ohlajati, zato temperatura zelo naraste, koža je vroča in suha."),
    M(INT, "Kaj je afazija?", ["Zamenjevanje podobnih črk.", "Motnja branja ob ohranjeni inteligenci.", "Nenadzorovani glasovi in gibi.", "Oslabljena ali izgubljena zmožnost govora ali razumevanja."], "D",
      "Pogosto nastane po možganski kapi; A in B sta disleksiji, C opisuje Tourettov sindrom."),
    M(KIR, "Kateri zaplet vnetja slepiča je nevaren?", ["Gastritis.", "Endometrioza.", "Perforacija slepiča.", "Dimeljska kila."], "C", "Predrtje povzroči vnetje potrebušnice (peritonitis)."),
    M(VAR, "Kateri je značilen znak lymske borelioze?", ["Koplikove pege.", "Erythema migrans.", "Vezikule.", "Ikterus."], "B", "Rdeč kolobar, ki se širi okoli mesta vboda klopa."),
    M(ZO, "Kakšna je barva kože pri hiperbilirubinemiji novorojenčka?", ["Porumenela.", "Bleda.", "Pomodrela.", "Pordela."], "A", "Bilirubin je rumeno barvilo; govorimo o zlatenici."),
    M(ZO, "Katero žito je dovoljeno otroku s celiakijo?", ["Ječmen in rž.", "Pšenica in riž.", "Oves in pira.", "Ajda in koruza."], "D", "Ajda in koruza ne vsebujeta glutena, zato sta primerni pri celiakiji. Pšenica, ječmen, rž in pira vsebujejo gluten."),
    M(ZO, "Kateri ukrep potrebuje triletni otrok s hemofilijo?", ["Več tekočine.", "Zaščita pred padci in poškodbami.", "Hrana z veliko železa.", "Zaščita pred okužbami."], "B",
      "Pri hemofiliji kri slabo strjuje, zato že majhna poškodba povzroči dolgotrajno krvavitev."),
    K(ZA, 1, "Povežite (1 35,6 °C, 2 36,7 °C, 3 37,4 °C, 4 38,8 °C): normalna temperatura ovoja; normalna temperatura jedra; povišana temperatura ovoja; znižana temperatura ovoja.", "2, 3, 4, 1",
      "Temperatura jedra (npr. rektalna) je približno pol stopinje višja od temperature ovoja (pazduha)."),
    K(ZA, 1, "Povežite (1 aritmija, 2 tahikardija, 3 bradikardija, 4 asistolija): prenehanje krčenja srca; neenakomeren utrip; pod 60/min; nad 100/min.", "4, 1, 3, 2", ""),
    K(POS, 1, "Povežite ukrep (1 čistilna klizma, 2 hematest, 3 vaje za medenično dno, 4 črevesna cevka): melena; meteorizem; inkontinenca med naporom; obstipacija.", "2, 4, 3, 1", ""),
    K(KIR, 1, "Povežite (1 urostoma, 2 nefrostoma, 3 ileostoma, 4 kolostoma): odprtina na debelem črevesu; cevka v ledvico; sečevod na trebušni steni; odprtina na tankem črevesu.", "4, 2, 1, 3", ""),
    K(POS, 1, "Povežite (1 analgetiki, 2 antiemetiki, 3 antihipertenzivi, 4 antipiretiki): proti bolečinam; proti visokemu tlaku; za znižanje temperature; proti slabosti.", "1, 3, 4, 2", ""),
    K(PP, 1, "Povežite ukrep (1 ogljikov monoksid, 2 zaužitje jedkovine, 3 zaužitje naftnih derivatov, 4 pesticidi na koži): ne pije vode in ne bruha; umivanje z vodo in milom; po požirkih 1 dl vode, ne sme bruhati; evakuacija na zrak in kisik.",
      "3, 4, 2, 1", "Pri naftnih derivatih bi bruhanje povzročilo vdihnjenje v pljuča in hudo pljučnico. Pri jedkovini voda razredči snov."),
    K(INT, 1, "Povežite (1 angina pektoris, 2 cistitis, 3 diabetes, 4 levkemija): bolečine v kosteh, petehije, krvavitve iz nosu; bolečina za prsnico v levo roko; žeja, poliurija, hujšanje; pekoče uriniranje.", "4, 1, 3, 2", ""),
    K(ZO, 1, "Povežite ukrep (1 sideropenična anemija, 2 astma, 3 otitis media, 4 diareja): gretje ušesa; oralna rehidracijska raztopina; preparat železa; izogibanje alergenom.", "3, 4, 1, 2", ""),
    K(ZO, 1, "Povežite (1 histeroskopija, 2 bris PAP, 3 kolposkopija, 4 indirektni Coombsov test): pregled maternične votline; protitelesa proti rdečim krvničkam; citologija materničnega vratu; pregled nožnice in vratu.",
      "1, 4, 2, 3", "Indirektni Coombsov test pri nosečnici odkrije protitelesa, ki bi lahko napadla plodove rdeče krvničke (Rh-nezdružljivost)."),
    K(PP, 1, "Razvrstite poškodovance (1 najprej): izpah zapestja; znaki možganske kapi; zaprti zlom nadlahtnice.", "3, 1, 2", ""),
    K(ZA, 1, "Katere izločene tekočine upoštevamo pri bilanci tekočin (tri)?", "tri od: urin, izbruhana vsebina, tekoče blato, izloček iz drena, čezmerno znojenje", ""),
    K(INT, 1, "Kako imenujemo popolno ohromelost obeh nog?", "paraplegija", ""),
    K(ZA, 1, "Naštejte možne spremembe v strukturi kože (tri).", "tri od: hrapavost, luščenje, izpuščaji (makula, papula, vezikula, pustula), lišaji, mehurji, bradavice, znamenja, rane ali opekline", ""),
    K(VAR, 1, "Januarja je za gripo zbolelo veliko več ljudi kot običajno. Kako imenujemo ta pojav?", "epidemija (gripe)", ""),
    K(ZO, 1, "Kaj preverimo pred hranjenjem dojenčka po steklenički (tri)?", "tri od: identiteto dojenčka, vrsto formule, rok uporabe, temperaturo mleka, količino, odprtino na dudi, alergije", "Temperaturo preverimo s kapljico na notranji strani zapestja."),
    K(ZO, 1, "Naštejte tipe bruhanja pri dojenčku (tri).", "regurgitacija (bljuvanje), bruhanje, bruhanje v loku (eksplozivno), ruminacija", "Bruhanje v loku je značilno za zožitev želodčnega izhoda (pilorostenozo)."),
    K(POS, 1, "Predpisanih je 200 mg, 5-ml ampula vsebuje 1 g. Koliko ml pripravimo?", "1 ml", [(None, "1 g = 1000 mg v 5 ml, torej 200 mg v 1 ml."), (None, "Za 200 mg potrebujemo 1 ml.")]),
]

POLA2 = [
    S("Povišana telesna temperatura", [ZA], "Pacientu ste izmerili 39,1 °C.", [
        P(2, "Naštejte znake povišane temperature (pet).", "pet od: glavobol, fotofobija, bolečine v mišicah, rdeča topla koža, svetleče oči, žeja, slab apetit, slabo počutje, znojenje, tahikardija, mrzlica, omotica",
          "Za pet 2 točki, za štiri ali tri 1 točka."),
        P(2, "Opišite intervencije pri povišani temperaturi (pet).", "pet od: merjenje temperature, pogosto ponujanje tekočine, lahka hrana v manjših obrokih, pogostejša osebna in ustna higiena, suho perilo in posteljnina, opazovanje izločanja urina, mikroklima (20–22 °C, brez prepiha), počitek, antipiretiki po naročilu, vitalne funkcije, ovitki in obkladki po naročilu, dokumentiranje",
          "Za pet 2 točki, za štiri ali tri 1 točka. Z znojenjem in hitrejšim dihanjem pacient izgubi veliko tekočine."),
    ]),
    S("Nosečnost", [ZO], "Ženska je v 10. tednu nosečnosti.", [
        P(1, "Kateri so zanesljivi znaki nosečnosti (tri)?", "tri od: povišan HCG v urinu in krvi, slišno bitje plodovega srca, plod viden z ultrazvokom, zaznavanje plodovih gibov",
          "Izostanek menstruacije ali slabost sta le verjetna znaka, ker imata lahko druge vzroke."),
        P(1, "Koliko tednov traja normalna nosečnost?", "40 tednov (37–42 tednov)", ""),
        P(2, "Kateri so nevarni znaki, zaradi katerih mora nosečnica takoj k ginekologu (pet)?", "pet od: krvavitev iz nožnice, otekline obraza, rok in gležnjev, ki čez noč ne izginejo, močni glavoboli, zamegljen vid, neprestano bruhanje, vročina z mrzlico, visok tlak, krči in popadki, bolečine v trebuhu in križu, iztekanje plodovnice, hitro naraščanje teže, odsotnost plodovih gibov",
          "Za pet 2 točki, za štiri ali tri 1 točka."),
    ]),
    S("Komunikacija s starostnikom", [STA], "82-letni pacient nosi slušni aparat in očala.", [
        P(2, "Opišite komunikacijo s slabovidnim ali slepim pacientom (pet).", "pet od: predstavimo se, opisujemo dogajanje okoli njega, govorimo jasno in slikovito, seznanimo ga s prostorom, predmete puščamo na stalnih mestih, opozorimo ga na vsako spremembo, pomagamo pri izbiri oblačil, očala čistimo in jih ima v dosegu, pri branju časopisa najprej preberemo naslove, pri dokumentih smo molčeči, smo potrpežljivi, uporablja lahko Braillovo pisavo in pripomočke",
          "Za pet 2 točki, za štiri ali tri 1 točka."),
        P(2, "Opišite komunikacijo z naglušnim ali gluhim pacientom (štiri).", "štiri od: govorimo počasi, razločno in preprosto, obrnjeni smo k njemu z osvetljenim obrazom, ne govorimo preglasno in delamo premore, preverimo in pomagamo namestiti slušni aparat, znakovni jezik ali tolmač, odstranimo moteče šume, govorne table ali papir in pisalo",
          "Za štiri 2 točki, za tri 1 točka. Naglušni pogosto bere z ustnic, zato mora videti naš obraz."),
    ]),
    S("Odprti zlom stegnenice", [PP], "Poškodovanec je v prometni nesreči utrpel odprti zlom stegnenice.", [
        P(2, "Opišite razliko med zaprtim in odprtim zlomom.", "Pri zaprtem zlomu ostanejo odlomki pod kožo in koža je cela (lahko pa so poškodovane mišice, žile in živci). Pri odprtem zlomu nastane rana, odlomek lahko štrli navzven, celovitost kože je prekinjena.",
          "Za oba opisa 2 točki, za enega 1 točka."),
        P(2, "Opišite prvo pomoč pri odprtem zlomu stegnenice (pet).", "pet od: varnost in ocena stanja, odkrijemo poškodovani del (razrežemo hlačnico po šivu), klic 112, sterilno pokrijemo rano in ustavimo krvavitev, poškodovanec miruje, imobilizacija (vakuumska opornica), opazovanje do prihoda reševalcev, ne je in ne pije, prevoz v bolnišnico",
          "Za pet 2 točki, za štiri 1 točka. Pri zlomu stegnenice lahko poškodovanec izgubi več kot liter krvi, zato grozi šok."),
    ]),
    S("Oparina podlakti", [PP], "Poškodovanec se je polil z vrelo vodo po desni podlakti in ima opeklino druge stopnje.", [
        P(2, "Opišite prvo pomoč pri opeklini podlakti (štiri).", "štiri od: varnost in ocena stanja, hlajenje s hladno čisto tekočo vodo, opeklinska obloga (npr. Water-Jel) ali aluplast kompresa in imobilizacija, odstranitev nakita, opazovanje in vitalne funkcije, prevoz v bolnišnico",
          "Za štiri 2 točki, za tri 1 točka. Mehurjev ne predremo, ker ščitijo rano pred okužbo."),
        P(2, "Po pravilu devetk ocenite deleže telesne površine (šest).", "glava in vrat 9 %, vsaka roka 9 %, sprednji del trupa 18 %, hrbet 18 %, vsaka noga 18 %, spolovilo in presredek 1 %",
          "Za šest 2 točki, za pet ali štiri 1 točka. Na izpitu se je deleže vpisovalo na sliko telesa. Skupaj da 100 %. Pri tem poškodovancu je opečenih nekaj odstotkov (podlaket je približno polovica roke)."),
    ]),
    S("Demenca in tavanje", [DUS, STA], "79-letni pacient ima napredujočo demenco, težave s spominom in tava.", [
        P(2, "Opišite intervencije za ohranjanje in krepitev spomina (štiri).", "štiri od: spodbujamo ga, da govori o sebi in spominih (album s slikami), ob sebi ima najljubše predmete, zaposlitvene dejavnosti (igra spomin), informacije ponavljamo, kratka in postopna navodila, stik s svojci",
          "Za štiri 2 točki, za tri 1 točka."),
        P(2, "Opišite intervencije pri pacientu, ki tava (štiri).", "štiri od: nadzor, spremljanje v kopalnico in sobo, označeni prostori, dnevna zaposlitev, varno okolje, nočna lučka, pogovor in poslušanje, sodobna tehnologija (senzor gibanja, SOS-telefon), osebni predmeti, zdravila po naročilu",
          "Za štiri 2 točki, za tri 1 točka."),
    ]),
    S("Bruhanje pri dojenčku", [ZO], "Trimesečni dojenček bruha.", [
        P(1, "Kaj opazujemo pri bruhanju (štiri)?", "štiri od: količina in videz izbruhane vsebine, čas, način oziroma tip bruhanja, primesi, pogostost, turgor kože in fontanela, telesna masa", ""),
        P(2, "Opišite intervencije pri bruhanju (pet).", "pet od: nesladkan čaj ali prekuhana voda, oralna rehidracijska raztopina in zdravila po naročilu, tekočina postopoma (3–5 žličk vsakih 5 minut), redno tehtanje, poostrena higiena in preoblačenje, opazovanje izbruhane vsebine, bilanca tekočin, vitalne funkcije, znaki dehidracije, dokumentiranje",
          "Za pet 2 točki, za štiri ali tri 1 točka. Majhne količine tekočine želodec zadrži, večje bi spet izbruhal."),
    ]),
    S("Dojenje", [ZO], "Mama svojega novorojenčka doji.", [
        P(2, "Opišite prednosti dojenja za otroka (pet).", "pet od: lažje prebavljivo, hranila v pravem razmerju, zaščitne snovi (manj okužb dihal, prebavil in ušes), manj alergij, bolj zdravi in zadovoljni otroci, boljši razvoj ustnih mišic in čeljusti, boljši razvoj možganov, oči in imunosti, manj debelosti in sladkorne bolezni, navezanost na mater, občutek varnosti, sterilno mleko, vedno pravilne temperature in na voljo",
          "Za pet 2 točki, za štiri 1 točka."),
        P(1, "Katere nasvete naj mati upošteva za uspešno dojenje (štiri)?", "štiri od: zdrava prehrana v petih obrokih brez alkohola, kajenja in poživil, vsaj 2 l tekočine na dan, higiena rok in dojk, izogibanje stresu, počitek, miren prostor, pravilna tehnika (otrok zajame bradavico s kolobarjem), udoben položaj, upoštevanje faz dojenja (začetno in zadnje mleko)",
          "Zadnje mleko je bolj mastno in nasiti, zato naj otrok izprazni eno dojko, preden dobi drugo."),
    ]),
]
