# Zdravstvena nega, poklicna matura, zimski rok 2022 (P223-S301-1-1, 15. februar 2023). Naloge RIC, rešitve po
# navodilih za ocenjevanje P223-S301-1-3; razlage so naše. Slike pri 10. nalogi so opisane z besedami.
LETO, ROK = 2022, "zimski"
DATUM = "sreda, 15. februar 2023"
MINUT = 100
TOCKE = (30, 30)
RIC = {
    "pola": "https://www.ric.si/mma/P223-S301-1-1.pdf/2023040413523029/?m=1680609150",
    "ocenjevanje": "https://www.ric.si/mma/P223-S301-1-3.pdf/2023040412413505/?m=1680604895",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

DEL1 = [
    M(POS, "Kateri pripomoček izberemo za visoke koncentracije kisika?", ["Maska venturi.", "Dvorogi nosni kateter.", "Maska z rezervoarjem in nepovratnimi ventili.", "Maska z rezervoarjem brez nepovratnih ventilov."], "C", "Najvišje koncentracije kisika (do približno 90 %) dosežemo z masko z rezervoarjem in nepovratnimi ventili."),
    M(KIR, "Katera živila so primerna za pacienta s hemoroidi?", ["Zelenjavna juha, pirin kruh, rdeča pesa.", "Fižolova juha, čokoladno pecivo z mandlji.", "Zrezek v poprovi omaki, ocvrt krompir, korenčkov sok.",
                                                              "Enolončnica s pekočo papriko, lešnikov puding."], "A", "Vlaknine zmehčajo blato; ostre začimbe in mastna hrana dražijo."),
    M(VAR, "Kam odvržemo obilno krvav in gnojen obvezilni material?", ["Mešani komunalni.", "Nenevarni patološki odpadki.", "Neinfektivni odpadki iz zdravstva.", "Nevarni infektivni odpadki iz zdravstva."], "D", "Obilno krvav in gnojen obvezilni material je nevaren infektivni odpadek iz zdravstva."),
    M(POS, "Za kaj se uporabljajo antihistaminiki?", ["Za zniževanje temperature.", "Za zdravljenje alergičnih reakcij.", "Za zaviranje imunske odzivnosti.", "Za zdravljenje luskavice."], "B",
      "Zavirajo delovanje histamina, ki se sprošča pri alergiji. A so antipiretiki, C imunosupresivi."),
    M(ZO, "Kateri položaj je najprimernejši za celjenje epiziotomijske rane?", ["Na levem boku.", "Na desnem boku.", "Na hrbtu.", "Sede."], "A", "Na boku rana ni obremenjena; leva stran tudi razbremeni spodnjo votlo veno."),
    M(INT, "Kateri so značilni znaki miokardnega infarkta?", ["Zbadajoča bolečina levo, bradikardija, rdečica.", "Bolečina v epigastriju, dispneja, hiperglikemija.",
                                                            "Močna bolečina za prsnico, ki izžareva v levo ramo ali roko in po nitroglicerinu ne popusti.", "Enaka bolečina, ki po nitroglicerinu popusti."], "C", "D opisuje angino pektoris."),
    M(INT, "Katera prehrana je primerna pri arterijski hipertenziji?", ["Neslan pražen krompir, svinjska pečenka.", "Ocvrt telečji zrezek, solata s semeni.", "Solatni krožnik s pršutom.", "Zelenjavna enolončnica z manj soli, sadna solata."], "D",
      "Malo soli in nasičenih maščob; pršut je zelo slan."),
    M(VAR, "Kako se najpogosteje prenaša lymska borelioza?", ["Aerogeno.", "Kapljično.", "Fekalno-oralno.", "Transmisivno."], "D", "Transmisivno pomeni s prenašalcem, tu z vbodom klopa."),
    M(ZO, "Zakaj dobi novorojenček takoj po rojstvu vitamin K?", ["Proti rahitisu.", "Proti hemoragični bolezni.", "Proti okužbi očesne veznice.", "Proti fenilketonuriji."], "B",
      "Vitamin K je potreben za strjevanje krvi, novorojenček pa ga ima malo. Proti rahitisu dajemo vitamin D."),
    M(ZO, "Katera igrača je primerna za 12-mesečnega otroka? (V poli so slike.)", ["Voziček za potiskanje s kockami.", "Drobni plastični žebljički za vstavljanje.", "Igrača s slike C (izdelek za starejše otroke).",
                                                                                  "Družabna igra Človek, ne jezi se."], "A",
      "Voziček spodbuja hojo in je varen; drobni deli so za enoletnika nevarni zaradi vdihnjenja, družabne igre pa so za predšolske otroke."),
    M(ZO, "Enomesečni dojenček ima prirojeno srčno napako. V kateri položaj ga namestimo za spanje?", ["Dvignjeno vzglavje, izmenjaje trebušni in hrbtni.", "Ravno ležišče, izmenjaje bočni in hrbtni.",
                                                                                                   "Dvignjeno vzglavje, izmenjaje bočni in hrbtni.", "Trebušni z ravnim ležiščem."], "C",
      "Dvignjeno vzglavje olajša dihanje in delo srca; trebušnega položaja za spanje dojenčka ne uporabljamo (nevarnost nenadne smrti)."),
    M(ZO, "Kateri so znaki generaliziranega epileptičnega napada pri otroku?", ["Delirantna zavest, pena na ustih, apneja.", "Tonično-klonični krči, nezavest, cianoza, inkontinenca urina.",
                                                                               "Močan jok, bradikardija.", "Zmedenost, rdečica, oligurija."], "B", "Za generaliziran epileptični napad so značilni tonično-klonični krči, nezavest, cianoza in nehoteno uhajanje urina."),
    K(ZA, 1, "Povežite (1 zmedenost, 2 somnolenca, 3 sopor, 4 normalna zavest): zbudijo ga fiziološki dražljaji, odgovarja na preprosta vprašanja; orientiran, kritično presoja; ne odgovarja, odziva se le na močne dražljaje; "
             "buden, a neorientiran.", "2, 4, 3, 1", ""),
    K(ZA, 1, "Povežite (1 evpneja, 2 bradipneja, 3 tahipneja, 4 apneja): 16 vdihov/min; 25 vdihov/min; prenehanje dihanja; 10 vdihov/min.", "1, 3, 4, 2", "Odrasel normalno vdihne 12- do 20-krat na minuto."),
    K(KIR, 1, "Povežite (1 cistostoma, 2 urostoma, 3 kolostoma, 4 ileostoma): tanko črevo na trebušni steni; debelo črevo; kateter skozi trebušno steno v mehur; sečevod na trebušni steni.", "4, 3, 1, 2", "Ileum je del tankega črevesa."),
    K(POS, 1, "Povežite (1 otoskopija, 2 artroskopija, 3 laparoskopija, 4 cistoskopija): trebušna votlina; sluhovod in bobnič; sklepi; sečnica in mehur.", "3, 1, 2, 4", ""),
    K(POS, 1, "Povežite (1 gastrorezistentne tablete, 2 šumeče tablete, 3 lingvalete, 4 oriblete): raztopimo v vodi; pod jezik; ližemo; zaužijemo cele, ne drobimo.", "2, 3, 4, 1",
      "Gastrorezistentna obloga varuje učinkovino pred želodčno kislino, zato je ne smemo poškodovati."),
    K(ZA, 1, "Povežite ukrepe (1 kaheksija, 2 stomatitis 1. stopnje, 3 bruhanje, 4 diareja): energijsko bogata hrana, dodatki; tekočina, lahka hrana, anogenitalna higiena; mehka ščetka in otroška pasta; antiemetiki, tekočina.", "1, 4, 2, 3", ""),
    K(PP, 1, "Povežite oskrbo (1 ugriz strupene kače, 2 ožig meduze, 3 vbod morskega pajka, 4 opeklina): hladimo s hladilno oblogo; speremo z morsko vodo, kisom ali etanolom; namakamo v vroči vodi (50–60 °C); "
             "sterilna obveza, ud nižje od srca, mirovanje.", "4, 2, 3, 1", "Strup morskega pajka razpade v vročini; sladka voda pri meduzi sproži nove ožigalke."),
    K(ZO, 1, "Povežite čas uvajanja (1 najpozneje do 10. meseca, 2 med 6. in 7. mesecem, 3 po 1. letu, 4 med 4. in 6. mesecem): sladkor; pšenica, oves, ječmen; riž, koruza, ajda; gosta hrana s koščki.", "3, 2, 4, 1",
      "Brezglutenska žita uvajamo prej kot glutenska."),
    K(ZO, 1, "Povežite prehrano (1 obstipacija, 2 astma, 3 streptokokna angina, 4 glomerulonefritis): tekočina, sadje, zelenjava, polnovredno žito; manj soli in beljakovin; mehka kašasta hrana; izogibanje alergenom, inhalacije.", "1, 4, 3, 2", ""),
    K(PP, 1, "Razvrstite poškodovance (1 najprej): huda krvavitev iz nadlakti; zvin gležnja; globoko zadrt žebelj v nartu.", "1, 3, 2", ""),
    K(ZA, 1, "Kakšno mora biti mesto merjenja pulzne oksimetrije (tri)?", "tri od: toplo, suho, čisto, z dobro kapilarno polnitvijo, brez laka na nohtih, brez edemov, hiperpigmentacije, cianoze", ""),
    K(ZA, 1, "Naštejte znake disfagije (tri).", "tri od: zaletavanje hrane ali tekočine, slinjenje, zastajanje in iztekanje hrane iz ust, boleče požiranje, kašelj, dušenje, odklanjanje hrane", ""),
    K(POS, 1, "Na koliko °C ogrejemo tekočino za čistilno klizmo?", "37 °C (36 do 37 °C)", "Tekočina telesne temperature ne draži črevesa s krči."),
    K(ZA, 1, "S katerimi ukrepi preprečujemo kontrakture (dva)?", "dva od: gibanje, aktivno in pasivno razgibavanje, fiziološki položaj v postelji, redno obračanje (na 2 uri)", ""),
    K(ZA, 1, "Na katere spremembe smo pozorni pri higieni ustnic (tri)?", "tri od: suhost, barva, razjede, krvavitev, izpuščaji, razpoke ustnic in ustnih kotov", ""),
    K(PP, 1, "V kateri položaj namestimo poškodovanca pri hipovolemičnem šoku brez drugih poškodb?", "na hrbet z nogami, dvignjenimi do 30 cm", ""),
    K(ZO, 1, "Katerim dejavnostim naj se nosečnica izogiba (tri)?", "tri od: hitre spremembe položaja, udarci in padci, pretirano raztezanje, veliki napori, kolesarjenje, jahanje, potapljanje, smučanje, kontaktni športi", ""),
    K(POS, 1, "Predpisanih je 40 mg, v 1-ml ampuli je 50 mg. Koliko ml pripravite?", "0,8 ml", [(None, "40 : 50 = 0,8 ml")]),
]

DEL2 = [
    S("Razjeda zaradi pritiska", [ZA], "Pacientka ima razjedo zaradi pritiska na trtici.", [
        P(2, "Naštejte dejavnike tveganja (pet).", "pet od: manj gibanja, motnje zavesti, ohromitve, inkontinenca, slaba prekrvitev, diabetes, debelost, kaheksija, dehidracija, zdravila, ki upočasnijo gibanje, vročina, cevke, ki pritiskajo na kožo", ""),
        P(2, "Opišite spremembe pri posameznih stopnjah.",
          "1. stopnja: rdečina, ki po razbremenitvi ne izgine; 2. stopnja: povrhnja poškodba kože, odrgnina ali mehur; 3. stopnja: poškodovana koža in podkožje; 4. stopnja: globoka rana do kosti", ""),
    ]),
    S("Prhanje", [ZA], "Pacient potrebuje pomoč pri prhanju.", [
        P(1, "Kaj opazujemo pri prhanju (tri)?", "tri od: koža, nohti, lasje, spremembe na koži, dihanje, mišični tonus, zavest, počutje, samooskrba, temperatura vode in prostora, varnost", ""),
        P(1, "Kje začnemo prhati pacienta?", "pri nogah, od nog navzgor", "Tako se telo postopno navadi na temperaturo vode."),
        P(2, "Kako poskrbimo za varnost (štiri)?", "štiri od: stalni nadzor, nedrseča podloga, suha tla, primerna temperatura vode, med prhanjem ne uporabljamo električnih naprav, ne dotikamo se jih z mokrimi rokami", ""),
    ]),
    S("Omedlevica", [PP], "Mlajši ženski je med dolgim stanjem v zaprtem prostoru postalo slabo in je omedlela.", [
        P(2, "Naštejte znake sinkope (pet).",
          "pet od: omotica, slabost, temnenje pred očmi, zvonjenje v ušesih, zehanje, vzdihovanje, hiperventilacija, hiter slabo tipljiv pulz, hipotenzija, oblivanje z vročino, nemoč v udih, bledica, potenje, mlahavo telo, padec, oseba se vsega spomni", ""),
        P(2, "Kako ukrepamo (štiri)?",
          "štiri od: ocenimo stanje; ob prvih znakih naj se usede, počepne ali uleže; sede naj glavo položi med kolena; zavarujemo jo pred padcem; položimo jo vodoravno in dvignemo noge; svež zrak, odpnemo ovratnik; ko je pri zavesti, kozarec vode; "
          "oskrbimo poškodbe; VF in krvni sladkor; napotimo jo k zdravniku", "Z dvigom nog se več krvi vrne k srcu in možganom."),
    ]),
    S("Drenaža rane", [KIR], "Pacient ima po operaciji aktivno drenažo rane.", [
        P(2, "Kakšna je razlika med aktivno in pasivno drenažo?", "aktivna: izloček izsesava podtlak (vakuumska črpalka); pasivna: tekočina odteka zaradi razlike v tlakih in težnosti, brez sesanja",
          "Za opis obeh 2 točki, za eno 1 točka."),
        P(2, "Opišite intervencije pri pacientu z drenažo (pet).",
          "pet od: opazujemo količino in videz izločka; nadzorujemo prehodnost in vakuum; vrečka ali steklenica nižje od drena; aseptična preveza vstopnega mesta; opazujemo vstopno mesto in oblogo; cevka ni prepognjena; več drenov označimo; "
          "praznimo vrečko in menjamo steklenico; bilanca tekočine; VF in bolečina; počutje, gibljivost, spanje; bris in vzorec po naročilu; prepoznavamo zaplete; dokumentiramo", ""),
    ]),
    S("Sladkorna bolezen", [INT], "Pacient ima sladkorno bolezen.", [
        P(2, "Naštejte znake sladkorne bolezni (pet).", "pet od: visok krvni sladkor, glukoza v urinu, žeja (polidipsija), poliurija, nikturija, hujšanje, polifagija, zadah po acetonu, motnje vida, srbenje kože in spolovila, utrujenost, vrtoglavica, manjši libido, pogoste okužbe", ""),
        P(2, "Opišite ukrepe za preprečevanje diabetične noge (pet).",
          "pet od: vsak dan umije noge in jih dobro osuši, zlasti med prsti; vsak dan pregleda stopala; takoj oskrbi vsako ranico; rane, ki se ne celijo, pokaže zdravniku; nohte striže ravno; poroženelo kožo odstranjuje pri pedikerju; "
          "nogavice iz naravnih materialov brez šivov in tesne elastike; mehki, dovolj veliki čevlji; ne hodi bos; nog ne greje neposredno z grelnimi telesi",
          "Zaradi nevropatije pacient poškodbe pogosto ne čuti, zaradi slabe prekrvitve pa se rana slabo celi."),
    ]),
    S("Delirij", [DUS], "Pacient je v deliriju; pojavila se je inkontinenca urina in blata.", [
        P(2, "Opišite intervencije pri aktivnosti izločanje in odvajanje (štiri).", "štiri od: opazujemo izločke in motnje izločanja, poostrena anogenitalna nega, zaščitna krema, pripomoček za inkontinenco, bilanca tekočine, diureza, zdravila, odvzem vzorcev, dokumentiranje", ""),
        P(2, "Opišite intervencije pri aktivnosti izogibanje nevarnostim (štiri).",
          "štiri od: prepoznavamo tveganje za padec, stalni nadzor, pomirimo ga, ovirnice po naročilu in opazovanje kože pod njimi, preprečujemo okužbe in padce, prva pomoč pri epileptičnem napadu, VF, zdravila, dokumentiranje", ""),
    ]),
    S("Dojenje trimesečnega otroka", [ZO], "Trimesečnega otroka mati doji.", [
        P(1, "Kako zanesljivo ocenimo, ali otrok popije dovolj mleka?", "s tehtanjem pred in po podoju ali z rednim (dnevnim, tedenskim) tehtanjem", ""),
        P(2, "Opišite prednosti dojenja za zdravje otroka (pet).",
          "pet od: najbolj prilagojena prehrana s hranili, vitamini, minerali in encimi; imunoglobulini krepijo odpornost; lahko prebavljivo; čisto in ogreto; manj debelosti; manj alergij in avtoimunskih bolezni; spodbuja zaznavni in čustveni razvoj; "
          "sesanje krepi čeljust in zobovje (govor); spremenljiv okus navaja otroka na različne okuse", ""),
    ]),
    S("Celiakija", [ZO], "Pri devetmesečnem otroku so ugotovili celiakijo.", [
        P(1, "Kaj je celiakija?", "kronična (avtoimunska) bolezen tankega črevesa zaradi preobčutljivosti za gluten", ""),
        P(2, "Naštejte znake (pet).",
          "pet od: obilno smrdeče blato, steatoreja, driska, bruhanje, napihnjen in boleč trebuh, hujšanje, odklanjanje hrane, utrujenost, tanke roke in noge (atrofija mišic), atopijski dermatitis, razdražljivost, slabokrvnost, zaostala rast, okvare sklenine", ""),
    ]),
]
