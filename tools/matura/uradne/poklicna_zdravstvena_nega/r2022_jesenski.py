# Zdravstvena nega, poklicna matura, jesenski rok 2022 (P222-S301-1-1, 31. avgust 2022). Naloge RIC, rešitve po
# navodilih za ocenjevanje P222-S301-1-3; razlage so naše.
LETO, ROK = 2022, "jesenski"
DATUM = "sreda, 31. avgust 2022"
MINUT = 100
TOCKE = (30, 30)
RIC = {
    "pola": "https://www.ric.si/mma/P222-S301-1-1.pdf/2023040412411026/?m=1680604870",
    "ocenjevanje": "https://www.ric.si/mma/P222-S301-1-3.pdf/2023040412411024/?m=1680604870",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

DEL1 = [
    M(INT, "Kateri so znaki arterijske hipertenzije?", ["Utrujenost, žeja, bledica, manj urina, omotica.", "Glavobol, šumenje in zvonjenje v ušesih, vrtoglavica, vročinski navali, rdečica obraza.",
                                                       "Temnenje pred očmi, akrocianoza, hladna koža.", "Razdražljivost, nemirni gibi, cianoza."], "B", "A opisuje hipotenzijo."),
    M(KIR, "Kaj je značilno za globoko vensko trombozo?", ["Strdek na notranji strani žilne stene, ki delno ali popolnoma zamaši žilo.", "Okvara žilic v mrežnici pri diabetesu.",
                                                         "Strdek na zunanji strani žilne stene.", "Aterosklerotične spremembe na arterijah."], "A", "B je diabetična retinopatija."),
    M(ZA, "Kateri so znaki akutne bolečine?", ["Normalne VF, suha topla koža, brezvoljnost.", "Fantomska bolečina, apatija.", "Nizka samopodoba, bradikardija, hipotenzija.",
                                              "Tahikardija, tahipneja, hipertenzija, potenje, razširjene zenice, nemir, govori o bolečini, joka."], "D",
      "Akutna bolečina sproži stresni odziv simpatika; A opisuje kronično bolečino."),
    M(POS, "Katere ukrepe izvajamo po lumbalni punkciji?", ["Leži na trebuhu, omejimo tekočino.", "Merimo obseg trebuha in ga tehtamo.", "Leži na hrbtu, pije dovolj tekočine, mir in počitek, opazujemo ga.",
                                                          "Karenca do povrnitve požiralnega refleksa, rentgen hrbtenice."], "C", "Ležanje in tekočina zmanjšata glavobol zaradi iztekanja likvorja. B velja po abdominalni punkciji."),
    M(PP, "V kateri položaj namestimo pacienta pri obstruktivnem šoku?", ["Polsedeči z nogami navzdol.", "Polsedeči z dvignjenimi nogami.", "Na hrbet z dvignjenimi nogami.", "Na hrbet na ravni podlagi."], "A",
      "Ovira (npr. pnevmotoraks, tamponada) otežuje dihanje in delo srca, zato pacient sedi kot pri kardiogenem šoku."),
    M(INT, "Kateri obrok je najprimernejši za pacienta z diabetesom?", ["Ovseni kosmiči s suhim sadjem in čokolado.", "Čokoladni kosmiči s polnomastnim jogurtom.", "Koruzni kruh z maslom in medom, belo grozdje.",
                                                                       "Ovseni kruh, pusta skuta, piščančje prsi, jabolko."], "D", "Polnozrnati ogljikovi hidrati, beljakovine in sadje z nizkim glikemičnim indeksom; brez enostavnih sladkorjev."),
    M(INT, "Katere intervencije izvajamo pri angini pektoris?", ["Izogiba se stresu, bronhodilatatorji, obilen obrok.", "Merimo VF, ob stenokardiji nitroglicerin po naročilu, izogiba se naporu, opusti razvade.",
                                                                "Antirevmatiki, čim več gibanja.", "Antihistaminiki, hrbtni položaj z dvignjenimi nogami."], "B", "Pri angini pektoris spremljamo vitalne funkcije, ob napadu (stenokardiji) damo nitroglicerin po naročilu, pacient se izogiba naporu in opusti razvade."),
    M(ZO, "S katerim testom spremljamo otrokov razvoj?", ["TSH.", "Guthriejev test.", "Denver II.", "APGAR."], "C", "Denver II je presejalni test za spremljanje otrokovega razvoja (gibanje, govor, socialne spretnosti). APGAR ocenjuje novorojenčka ob rojstvu, Guthriejev test in TSH pa sta presejalna krvna testa."),
    M(ZO, "Kako imenujemo pojav, ko otrok s sesanjem prsta sproži bruhanje in izbruhano ponovno prežvekuje in požira?", ["Eksplozivno bruhanje.", "Navzea.", "Ruminacija.", "Regurgitacija."], "C", "Ruminacija pomeni, da otrok sam sproži bruhanje in izbruhano znova prežvekuje in požira."),
    M(ZO, "S katero lego v nosečnosti preprečujemo sindrom vene cave?", ["Na levem boku.", "Na desnem boku.", "Na hrbtu z dvignjenim vzglavjem.", "Na hrbtu z dvignjenimi nogami."], "A",
      "Spodnja votla vena leži desno od hrbtenice; na levem boku maternica ne pritiska nanjo."),
    M(STA, "Kateri so značilni znaki demence?", ["Blodnje, halucinacije, tremor, vročina, tahikardija.", "Slabše obvladovanje čustev, pozabljivost, tavanje, motnje hranjenja in požiranja.",
                                                "Potrtost, umikanje, jok.", "Iluzije, ambivalenca, avtizem, brezciljni gibi."], "B", "A je delirij, C depresija, D shizofrenija."),
    M(KIR, "Katera zdravila vsebuje premedikacija?", ["Antitrombotike in antihistaminike.", "Antipiretike in ekspektoranse.", "Kortikosteroide in antiseptike.", "Hipnotike in sedative."], "D", "Pacienta pomirijo in zmanjšajo strah pred posegom."),
    K(ZA, 1, "Povežite (1 tahikardija, 2 bradikardija, 3 asistolija, 4 aritmija): prenehanje krčenja srca; pulz pod 60; neenakomerni presledki med utripi; pulz nad 100.", "3, 2, 4, 1", ""),
    K(ZA, 1, "Povežite (1 hipertermija, 2 hipotermija, 3 bradipneja, 4 evpneja): 17 vdihov/min; 38,2 °C; 35,8 °C; 10 vdihov/min.", "4, 1, 2, 3", ""),
    K(ZA, 1, "Povežite (1 kaheksija, 2 disfagija, 3 dehidracija, 4 karenca): huda podhranjenost; pomanjkanje vode; motnja požiranja; ne sme ničesar zaužiti.", "1, 3, 2, 4", ""),
    K(ZA, 1, "Povežite (1 disurija, 2 proteinurija, 3 poliurija, 4 polakisurija): beljakovine v urinu; več kot 2000 ml urina na dan; boleče uriniranje; pogosto v majhnih količinah.", "2, 3, 1, 4", ""),
    K(ZA, 1, "Povežite položaj (1 Fowlerjev, 2 polbočni pod 30°, 3 Simsov, 4 hrbtni z dvignjenimi nogami): preiskava debelega črevesa, klizma; preprečevanje tromboze in otekanja nog; sprostitev trebušnih mišic in oteženo dihanje; "
             "preprečevanje razjede zaradi pritiska.", "3, 4, 1, 2", ""),
    K(VAR, 1, "Povežite tveganje (1 biološko, 2 ergonomsko, 3 fizikalno, 4 kemijsko): medicinski plini; okvara hrbtenice; sevanje; mikroorganizmi.", "4, 2, 3, 1", ""),
    K(POS, 1, "Povežite (1 anksiolitik, 2 antipsihotik, 3 antimikotik, 4 antihelmintik): proti halucinacijam in blodnjam; proti tesnobi; proti parazitom; proti glivam.", "2, 1, 4, 3", "Helminti so črevesni zajedavci (črvi)."),
    K(PP, 1, "Povežite vzrok (1 toplotna, 2 električna, 3 kemijska, 4 radiacijska opeklina): vroča tekočina; UV-svetilka; apno; strela.", "1, 4, 3, 2", ""),
    K(INT, 1, "Povežite (1 bakterijska pljučnica, 2 kronični bronhitis, 3 levkemija, 4 anemija): vročina, krvavitve v koži, povečane bezgavke, okužbe; nenadna mrzlica, bolečina ob strani prsnega koša, gnojen izmeček; "
              "glavobol, šumenje v ušesih, bledica; produktiven kašelj vsaj tri mesece na leto.", "3, 1, 4, 2", ""),
    K(ZO, 1, "Povežite razvoj (1 pri 1 mesecu, 2 od 3. meseca, 3 od 6. meseca, 4 od 9. meseca): na trebuhu se podpira s podlahtmi; sam se dviga in plazi; leži s skrčenimi udi, glava omahne; sedi ob podpori, prelaga igrače.",
      "2, 4, 1, 3", ""),
    K(ZA, 1, "Povežite oznako za blato (1 a, 2 e, 3 i, 4 o): trdo; tekoče; kašasto; normalno.", "4, 3, 2, 1", ""),
    K(PP, 1, "Razvrstite poškodovance (1 najprej): zaprti zlom stegnenice; popolna zapora dihalne poti s tujkom; zaprti zlom prsta.", "2, 1, 3", ""),
    K(ZA, 1, "Kako določimo velikost manšete za merjenje krvnega tlaka?", "izmerimo obseg nadlahti; manšeta zajame približno dve tretjini nadlahti", "Premajhna manšeta pokaže previsok, prevelika prenizek tlak."),
    K(ZA, 1, "Naštejte zaplete pri bruhanju (dva).", "dva od: aspiracija, zadušitev, dehidracija, porušeno elektrolitsko in acidobazno ravnovesje", ""),
    K(PP, 1, "Razložite kratico DRABC.", "D nevarnost, R odzivnost, A dihalna pot, B dihanje, C krvni obtok", "Iz angleščine: danger, response, airway, breathing, circulation."),
    K(VAR, 1, "Kaj je patogenost?", "sposobnost mikroorganizma, da gostitelju povzroči bolezen", "Virulenca pa je stopnja te sposobnosti."),
    K(ZO, 1, "V kateri položaj namestimo otroka med epileptičnim napadom?", "v (stabilni) bočni položaj", ""),
    K(POS, 1, "Predpisanih je 100 mg, v 5-ml ampuli je 1 g. Koliko ml pripravite?", "0,5 ml", [(None, "1000 mg v 5 ml je 200 mg/ml"), (None, "100 : 200 = 0,5 ml")]),
]

DEL2 = [
    S("Kronična nespečnost", [ZA], "Pacient ima kronično nespečnost.", [
        P(1, "Kako strokovno imenujemo nespečnost?", "insomnija", ""),
        P(1, "Naštejte značilnosti kronične nespečnosti (tri).", "traja več kot tri tedne ter še dve od: ne more zaspati, večkrat se zbudi, spanec ni krepčilen, pojavlja se vsaj trikrat na teden",
          "Za točko mora biti naveden čas trajanja (več kot tri tedne)."),
        P(2, "Opišite pripravo na spanje (pet).",
          "pet od: osebna higiena; udobna pižama; udoben položaj; posteljna ograjica; pomirimo ga in se pogovorimo; zgodnja, lahka večerja; brez alkohola, kave in tobaka; pomirjevalni čaj; izločanje pred spanjem; uspavala po naročilu (ne pred 22. in ne po 2. uri); "
          "opazujemo stranske učinke in spanje; dokumentiramo", "Uspavalo po 2. uri bi delovalo še zjutraj."),
    ]),
    S("Hranjenje po gastrostomi", [ZA], "Pacient po možganski kapi ima disfagijo in ga hranimo po gastrostomi.", [
        P(1, "Kako imenujemo tak način hranjenja?", "enteralno hranjenje", "Hrana gre po prebavilih, a mimo ust."),
        P(1, "Kaj je rezidualni volumen?", "količina hrane in tekočine, ki je zastala v želodcu", "Če je ostanek prevelik, hranjenje odložimo."),
        P(2, "Naštejte zaplete gastrostome (pet).", "pet od: zamašitev cevke, vnetje kože ob cevki, premik cevke, granulacijsko tkivo, ugrezanje stome, razširitev odprtine, iztekanje želodčne vsebine, slabost in bruhanje, driska, meteorizem, krvavitev", ""),
    ]),
    S("Arterijska krvavitev iz podlahti", [PP], "Poškodovanec arterijsko krvavi iz podlahti.", [
        P(1, "Opišite arterijsko krvavitev (tri).", "tri od: svetlo rdeča kri, izteka hitro in sunkovito, v močnem curku, v ritmu srca, velika izguba krvi", ""),
        P(1, "Na katero arterijo pritisnemo?", "arteria brachialis (ali axillaris)", "Nadlahtnico stisnemo ob kost na notranji strani nadlahti."),
        P(2, "Opišite ukrepe prve pomoči (pet).",
          "pet od: varnost, mehanizem, rokavice; pomočnik pritiska na arterijo in dvigne ud ali namestimo zažemek; kompresijska obveza (sterilna gaza s trdim predmetom, tesno povijemo); zažemek nato odstranimo; ud dvignemo in imobiliziramo; "
          "preverjamo pulz, barvo, temperaturo in občutljivost prstov, VF; polsedeči ali hrbtni položaj, pokrijemo; 112", "Kompresijska obveza mora biti navedena."),
    ]),
    S("Intramuskularna injekcija", [POS], "Pacient ima predpisano zdravilo intramuskularno.", [
        P(2, "Poimenujte mišice za intramuskularno injekcijo.", "deltoidna mišica, velika in srednja zadnjična mišica, stranska stegenska mišica (vastus lateralis), dolga stegenska mišica (rectus femoris)", ""),
        P(2, "Naštejte zaplete (pet).", "pet od: okužba, bolečina, hematom, alergijska reakcija, poškodba živca, zatrdlina, nekroza tkiva, zlom igle, omedlevica, napake pri aplikaciji", "V zgornji zunanji kvadrant zadnjice injiciramo zato, da ne zadenemo ishiadičnega živca."),
    ]),
    S("Žolčni kamni", [KIR], "V bolnišnico je sprejet pacient z žolčnimi kamni.", [
        P(2, "Naštejte znake (štiri).", "štiri od: žolčne kolike pod desnim rebrnim lokom, bolečina se širi v desno ramo in hrbet, tiščanje v epigastriju, spahovanje, slabost, bruhanje, napenjanje", ""),
        P(2, "Naštejte intervencije (pet).",
          "pet od: med kolikami miruje; analgetiki in spazmolitiki po naročilu; karenca; brez mastne, ocvrte in težke hrane; brez rumenjaka, svežega kruha in alkohola; VF; ocena bolečine; topli ovitki po naročilu; priprava na operacijo; dokumentiranje", ""),
    ]),
    S("Osebna higiena starostnice", [STA], "89-letna stanovalka doma starejših potrebuje pomoč pri osebni higieni.", [
        P(2, "Naštejte starostne spremembe kože, las in nohtov (pet).",
          "pet od: koža je suha, tanka, ohlapna in zgubana, starostne pege, manj podkožnega maščevja, sivi, tanki, redki lasje, plešavost, prhljaj, manj dlak pod pazduho in na spolovilu, več v ušesih in nosu, "
          "nohti brez leska, trdi, krhki, deformirani, glivice na stopalih, otiščanci", "Za 4 ali 3 spremembe 1 točka."),
        P(2, "Naštejte intervencije pri osebni higieni in urejenosti (pet).",
          "pet od: ocenimo samooskrbo; opazujemo kožo, sluznice, nohte, lase in usta; osebna higiena po potrebi; nega ustne votline in proteze; čisto perilo in pripomočki; nega rok in nog, striženje nohtov; nega las; britje; zaščitna krema; poostrena intimna nega; dokumentiranje", ""),
    ]),
    S("Igrače v bolnišnici", [ZO], "Dveletna deklica se v bolnišnici popoldne igra v igralnici.", [
        P(2, "Naštejte primerne igrače za dveletnika (pet).", "pet od: velike kocke, glasbene igrače, igrače za vlečenje ali potiskanje, prve barvice in plastelin (pod nadzorom), preproste družabne igre brez drobnih delov, igrače poklicev in kostumi, prstne barve, didaktična kocka, slikanice", ""),
        P(1, "Naštejte načine higienskega vzdrževanja igrač (tri).", "tri od: umivanje z milom, čiščenje s čistili, strojno pranje, razkuževanje", ""),
    ]),
    S("Driska pri dojenčku", [ZO], "Enajstmesečni dojenček z drisko se še doji in uživa mešano prehrano.", [
        P(2, "Naštejte intervencije pri prehranjevanju in pitju (pet).",
          "pet od: mati nadaljuje pogosto dojenje; lahko prebavljiva energijsko bogata hrana; ni presladke in premastne hrane; po vsakem blatu nesladkan čaj ali prekuhana voda po požirkih; oralna rehidracijska raztopina ali infuzija po naročilu; "
          "večkrat na dan tehtanje; opazovanje; bilanca tekočine; dokumentiranje", "Dojenja ob driski ne prekinemo."),
        P(1, "Naštejte ukrepe za preprečevanje sednosti (tri).", "tri od: pogosto previjanje in menjava plenic, temeljito umivanje in sušenje kože, zaščita z oljem ali mazilom, opazovanje kože", ""),
    ]),
]
