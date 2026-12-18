# Vzgoja predšolskega otroka, poklicna matura, jesenski rok 2017 (P172-S310-1-1 in 1-2, 31. avgust 2017). Naloge RIC, rešitve po
# navodilih za ocenjevanje P172-S310-1-3; razlage so naše. Do leta 2019 je izpit imel dve izpitni poli. Izbire A, B, C, Č so tu A–D.
LETO, ROK = 2017, "jesenski"
DATUM = "četrtek, 31. avgust 2017"
MINUT = (30, 60)
TOCKE = (30, 40)
RIC = {
    "pola1": "https://www.ric.si/mma/p172-s310-1-1/2018040611045155/?m=1523005369",
    "pola2": "https://www.ric.si/mma/p172-s310-1-2/2018040611045203/?m=1523005370",
    "ocenjevanje": "https://www.ric.si/mma/p172-s310-1-3/2018040611045331/?m=1523005371",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

POLA1 = [
    M(PED, "Kako lahko še drugače rečemo namerni vzgoji?", ["Interna vzgoja.", "Intenzivna vzgoja.", "Intencionalna vzgoja.", "Internalizacijska vzgoja."], "C", "Intencija = namen."),
    M(ZDR, "Kaj je dezinsekcija?", ["Uničevanje glodalcev.", "Uničevanje žuželk.", "Razkuževanje prostorov.", "Uničevanje mikroorganizmov."], "B",
      "Deratizacija = glodalci, dezinsekcija = žuželke (insekti), dezinfekcija = mikroorganizmi."),
    M(RAZ, "Vigotski v svoji teoriji trdi, da", ["je poučevanje smiselno samo, če nekoliko prehiteva stopnjo razvoja mišljenja pri otroku.", "socialno okolje na razvoj govora nima nikakršnega vpliva.", "sta razvoj govora in razvoj mišljenja dva popolnoma neodvisna procesa.", "je igra stranski produkt otrokovega mišljenja in učenja v predšolskem obdobju."], "A",
      "Območje bližnjega razvoja: poučevanje naj cilja malo nad tisto, kar otrok že zmore sam."),
    M(KUR, "Koliko otrok je lahko po zakonu največ v kombiniranem oddelku?", ["15 otrok.", "17 otrok.", "19 otrok.", "20 otrok."], "C", "Kombinirani oddelek ima lahko po zakonu največ 19 otrok."),
    M(PED, "Vzgojiteljica je otrokom nazorno, z veččutnim učenjem, predstavila želvo in paličnjaka. Katero didaktično načelo je uporabila?", ["Načelo nazornosti.", "Načelo ekonomičnosti.", "Načelo pedagoškega optimizma.", "Načelo enotnosti vzgojnih vplivov."], "A", "Načelo nazornosti pomeni, da se otrok uči z neposrednim zaznavanjem z več čutili (videti, prijeti, slišati)."),
    M(PED, "Za katero stopnjo socializacije je značilna identifikacija z vrstniki in drugimi idoli?", ["Za terciarno socializacijo.", "Za primarno socializacijo.", "Za sekundno socializacijo.", "Za sekundarno socializacijo."], "D",
      "Primarna poteka v družini, sekundarna v šoli in med vrstniki, terciarna v odraslosti."),
    M(KUR, "Na koga se v poglavjih »področja dejavnosti« v Kurikulu za vrtce neposredno nanaša vloga odraslih?", ["Starše otrok in vzgojitelje.", "Svetovalne delavce in vzgojitelje.", "Vzgojitelja in pomočnika vzgojitelja.", "Vodstvene delavce in vzgojitelje."], "C", "Vloga odraslih v poglavjih o področjih dejavnosti se nanaša na strokovne delavce v oddelku, vzgojitelja in pomočnika vzgojitelja."),
    M(PED, "Kaj proučuje specialna pedagogika?", ["Pouk.", "Učne metode in oblike.", "Izobraževanje v specialnih pogojih.", "Vzgojo in izobraževanje oseb s posebnimi potrebami."], "D", "Specialna pedagogika proučuje vzgojo in izobraževanje oseb s posebnimi potrebami."),
    M(PED, "Katera tehnika je predstavljena na sliki? (Na sliki v izpitni poli je zapis opazovanega dogodka.)", ["Ček lista.", "Anekdotski zapis.", "Portfolio.", "Ocenjevalna lestvica."], "B",
      "Slike tu ne prikazujemo; v poli je bil kratek opisni zapis dogodka z datumom in okoliščinami, kar je anekdotski zapis."),
    K(PED, 7, "DA ali NE? (1) Jan Amos Komensky je napisal delo Velika didaktika. (2) Po Eriksonovi teoriji otrok med 1. in 2. letom starosti razrešuje konflikt med samostojnostjo in dvomom vase. "
      "(3) Mama je za Juretov rojstni dan spekla piškote. Jih lahko Jure prinese v vrtec? (4) O pincetnem prijemu govorimo, kadar je otrok sposoben z dvema prstoma pobrati majhen predmet. "
      "(5) Kurikulum za vrtce velja od leta 1999. (6) Vzgoja je ključni dejavnik oblikovanja osebnosti. (7) Otrokove pravice so pravice otrok od rojstva do vstopa v šolo.",
      "(1) DA, (2) DA ali NE (obe se priznata), (3) NE, (4) DA, (5) DA, (6) DA, (7) NE",
      "(2) Erikson postavlja to stopnjo med 1. in 3. leto, zato RIC prizna oba odgovora. (3) doma pripravljena hrana iz higienskih razlogov ni dovoljena. (7) do 18. leta."),
    K(ZDR, 2, "Če se nalezljiva bolezen pojavi na več celinah, govorimo o ___. Če se pojavi na pretežnem delu države, pa o ___.",
      "pandemiji; epidemiji", ""),
    K(RAZ, 2, "Pri razvojni psihologiji ločimo štiri tipe navezanosti. Najpogostejši je ___ tip navezanosti. Eden od preostalih tipov se imenuje ___.",
      "varen; izogibajoča se, ambivalentna (upirajoča se) ali dezorganizirana navezanost", ""),
    K(RAZ, 2, "Obstaja šest prvin samopodobe. Med njimi sta tudi ___ in ___.",
      "dve od: občutek fizične varnosti, čustvene varnosti, identitete, pripadnosti, kompetentnosti, poslanstva", ""),
    K(RAZ, 1, "Egocentričnost se pri vedenju otroka kaže kot ___, ki je ___ pogojena.",
      "trma; razvojno (starostno)", "Obe rešitvi 1 točka."),
    K(KUR, 2, "V Kurikulu za vrtce se primeri področij dejavnosti delijo po obdobjih na ___ in ___.",
      "primere dejavnosti od 1. do 3. leta (1. starostno obdobje) in od 3. do 6. leta (2. starostno obdobje)", ""),
    K(ZDR, 2, "Kaj je mikrosporija in kako se kažejo znaki okužbe z njo?",
      "Nalezljivo glivično obolenje kože, ki ga prenašajo mačke (in psi); kaže se z okroglimi rdečinami v obliki kovanca.", ""),
    K(PED, 1, "Pojasnite eno pravilo za izrekanje pohvale.",
      "Ena od: pohvalimo takoj; pohvalimo napredek, ne le izjemne rezultate; pohvalimo trud; pohvalo utemeljimo (jaz-sporočilo); pohvala je pozitivna z besedo in dejanji; odmerjamo jo individualno; "
      "ne kujemo otroka v zvezde; ne hvalimo prepogosto; pohvalimo dejanje, ne osebnosti.",
      "RIC ne prizna golih trditev brez utemeljitve ali primera (npr. samo »ne pretiravamo s pohvalo«)."),
    K(RAZ, 1, "Navedite en možni vzrok za zaostajanje pri gibalnem razvoju.",
      "Ena od: počasnejše zorenje možganskih centrov, motnje v telesnem razvoju, slaba telesna kondicija, slabši razvoj mišljenja, strah, teratogeni dejavniki v nosečnosti.", ""),
    K(RAZ, 1, "Kaj pomeni pojem finalizem?", "Otrok vsem pojavom pripisuje določen namen (npr. sneg pada zato, da smučamo).", ""),
]

POLA2 = [
    S("Ježki iz kostanja", [PED], "V sklopu Jesen so izdelovali ježke iz naravnih materialov (kostanj, listje, zobotrebci). Dejavnost so izvedli v treh skupinah.", [
        P(1, "Navedite didaktično metodo, ki jo prepoznate v opisanem primeru.", "Metoda praktičnega dela.", ""),
        P(1, "Zapišite didaktično obliko, ki je bila uporabljena pri tej načrtovani dejavnosti.", "Skupinska oblika dela.", ""),
        P(2, "Navedite dve slabosti in dve prednosti didaktične oblike dela, ki ste jo kot rešitev zapisali pod vprašanjem 1.2.",
          "Prednosti (dve od): visoka motivacija; učenje sodelovanja in timskega dela; otroci se bolje spoznajo; »več glav več ve«. "
          "Slabosti (dve od): porabi več časa; vzgojitelj ne more biti hkrati pri vseh skupinah; skupinski egoizem; »šlepanje« posameznikov; konflikti; klepetanje namesto dela.",
          "Štiri 2 točki, tri ali dve 1."),
    ]),
    S("Prvi vstop v vrtec", [PED], "Pred otrokom, ki prvič vstopa v vrtec, je velik izziv.", [
        P(2, "Zapišite dve priporočili, kako naj v družini poteka ustrezna priprava otroka na vrtec.",
          "Dve od: z otrokom obiščejo vrtec in si ogledajo prostore; obiščejo vrtčevsko igrišče; doma pripovedujejo, da je vrtec prijeten kraj; otroka navajajo na druge ljudi (stari starši, prijatelji); "
          "razložijo, zakaj gre v vrtec, in da ga ob dogovorjeni uri pridejo iskat.", ""),
        P(2, "Navedite štiri možne probleme, ki lahko spremljajo začetno uvajanje otroka v vrtec.",
          "Neutolažljiv jok ob ločitvi; nemir in strah zaradi neznanih ljudi in okolja; bolezen (stres); odklanjanje vrtca, vzgojitelja, otrok in staršev.", "Štirje 2 točki, trije ali dva 1."),
        P(2, "Opišite dve nalogi vzgojiteljice, ki ima v skupini otroka, ki se uvaja v oddelek.",
          "Dve od: skupino otrok vnaprej seznani z novim prijateljem; podpira občutek varnosti in zaželenosti (dotik, nasmeh, ime, igra); omogoča samouveljavljanje (dejavnosti, ob katerih doživlja uspeh); "
          "s starši se dogovori za postopno uvajanje.", ""),
    ]),
    S("Groba motorika", [RAZ], "Razvoj grobe motorike je v prvih letih zelo hiter; osnove gibalnih spretnosti so dedne, otroci potrebujejo priložnosti za razvoj.", [
        P(2, "Poimenujte obe smeri razvoja na telesnem in gibalnem področju.",
          "Cefalokavdalna (od glave proti nogam) in proksimodistalna (od središča telesa navzven).", "Vsaka 1 točka."),
        P(3, "Načrtujte in opišite dve dejavnosti, s katerima boste spodbujali razvoj velike ali grobe motorike. Svojo izbiro ustrezno utemeljite.",
          "Dve od: skakanje čez kolebnico, poligon, vožnja s skirojem ali kolesom, brcanje žoge, hulahop, prevali. Utemeljitev npr.: spodbuja ravnotežje, propriocepcijo, orientacijo levo-desno.",
          "Dve dejavnosti z utemeljitvama 3 točke, z eno 2, ena ali samo navedba dveh 1."),
    ]),
    S("Samo se boji teme", [RAZ], "Triletni Samo ne more zaspati brez prižgane lučke; pravi, da ga je v temi strah.", [
        P(4, "Navedite vzrok Samovega strahu pred temo. S še dvema primeroma opišite in pojasnite še druge izvore strahu v predšolskem obdobju.",
          "Bujna domišljija (v temi si predstavlja pošasti). Drugi izvori (dva od): izkušnje z močnimi dražljaji ali neprijetnimi dogodki; posnemanje strahu drugih oseb; gledanje ali poslušanje grozljivih filmov in zgodb.",
          "Dva izvora z opisom in pojasnilom 4 točke; ena z obojim ali dva samo opisana 3; en z obojim 2; en samo opisan 1."),
        P(3, "Navedite in pojasnite tri vzroke za individualne razlike med otroki v doživljanju strahov.",
          "Tri od: razlike v spoznavnem in telesnem razvoju ter izkušnjah; inteligentnost; spol; telesno stanje (utrujenost, bolezen); socialno-ekonomski položaj; socialna interakcija.",
          "Trije s pojasnilom 3 točke, dva ali trije pomanjkljivo 2, en 1."),
    ]),
    S("Kosilo", [ZDR, PED], "V oddelku drugega starostnega obdobja (4–6 let) bodo imeli kosilo.", [
        P(2, "Kako poteka priprava na kosilo? Navedite štiri primere.",
          "Dovolj časa za prehod od dejavnosti k umivanju rok; spodbujanje samostojnosti in sodelovanja (pogrinjki, delitev hrane, dekoracija); prijetno vzdušje (glasba, pesem, pravljica); umiritev.",
          "Štirje 2 točki, trije 1."),
        P(2, "Kakšna je vloga vzgojiteljice pri poteku kosila? Navedite štiri primere ustreznega ravnanja.",
          "Štiri od: upošteva izbiro (količina, vrsta hrane); omogoči dovolj časa in prijetno vzdušje; navaja na kulturo pri mizi (pribor, tih pogovor, vljudnost); spodbuja sodelovanje pri pospravljanju; "
          "navaja na samostojno hranjenje (ne pita) in pokušanje novih jedi; je dober zgled (ne govori s polnimi usti, ne grozi s hrano).",
          "Štirje 2 točki, trije 1."),
    ]),
    S("Pravica do udeležbe", [KUR, PED], "V Konvenciji o otrokovih pravicah so zapisane tudi pravice do udeležbe.", [
        P(3, "Navedite tri možnosti, kako vzgojiteljica lahko uresničuje pravico otroka do udeležbe pri vsakodnevnih dejavnostih (dnevni rutini).",
          "Tri od: izbira količine in vrste hrane; izbira počitka; spoštovanje zasebnosti (umik v kotiček); izbira spontanih iger; spodbujanje izražanja; medsebojna pomoč (pogrinjki, oblačenje).", ""),
        P(3, "Navedite tri možnosti, kako vzgojiteljica lahko uresničuje pravico otroka do udeležbe pri vodenih dejavnostih.",
          "Tri od: otrok pripoveduje, kar želi; vzgojiteljica odgovarja na vprašanja; upošteva njegove pobude in ideje; spodbuja samostojno reševanje problemov; spodbuja iskanje in izražanje lastnih rešitev.", ""),
    ]),
    S("Rokavice pri previjanju", [ZDR], "Vzgojiteljica v prvem starostnem obdobju previja otroke in za vse uporablja isti par rokavic.", [
        P(2, "Presodite ustreznost ravnanja vzgojiteljice in svoj odgovor utemeljite.", "Ni primerno, ker se tako prenašajo okužbe z otroka na otroka.", "Presoja 1 točka, utemeljitev 1."),
        P(1, "Kdaj je uporaba rokavic pri previjanju nujna?", "Ob črevesnih obolenjih (driski) ali kadar pričakujemo stik s kužnim materialom.", ""),
        P(1, "Navedite štiri pripomočke, ki jih vzgojiteljica pripravi pred previjanjem.",
          "Štiri od: plenice, osvežilni robčki, voda, milo, čista obleka, zaščitna krema.", ""),
    ]),
    S("Maja pade s tobogana", [ZDR], "Maja je padla s tobogana in si poškodovala brado; prišlo je do hujše krvavitve.", [
        P(2, "Kako pravilno oskrbite rano?",
          "Krvavitev ustavimo s sterilno gazo (pritisk) in rano povijemo. Rane ne izpiramo, ne razkužujemo in ne posipamo s praški, ker bi pospešili krvavitev ali povečali rano.", ""),
        P(1, "Koga morate obvestiti?", "Vodstvo (ali svetovalno službo) in starše.", "Obe rešitvi 1 točka."),
        P(1, "Kaj storite po dogodku?",
          "Napišemo zapisnik: kje, kdaj in v kakšnih okoliščinah se je zgodila nesreča, kaj so počeli otroci in delavci, kako je bila dana prva pomoč in kako je potekalo obveščanje.", ""),
    ]),
]
