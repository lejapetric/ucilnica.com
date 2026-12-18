# Zdravstvena nega, poklicna matura, jesenski rok 2021 (P212-S301-1-1, 31. avgust 2021). Naloge RIC, rešitve po
# navodilih za ocenjevanje P212-S301-1-3; razlage so naše.
LETO, ROK = 2021, "jesenski"
DATUM = "torek, 31. avgust 2021"
MINUT = 100
TOCKE = (30, 30)
RIC = {
    "pola": "https://www.ric.si/mma/P212-S301-1-1.pdf/2022040609310598/?m=1649230265",
    "ocenjevanje": "https://www.ric.si/mma/P212-S301-1-3.pdf/2022040609580574/?m=1649231885",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

DEL1 = [
    M(ZA, "Kaj je značilno za delirantno skaljeno zavest?", ["Občasno zeha, premakne ud, ne odgovarja.", "Buden, a neorientiran; občasno se vsega zaveda.", "Nemiren, prestrašen, neorientiran, napačno doživlja okolje, halucinacije.",
                                                           "Odziva se le na močne dražljaje."], "C", "B je zmedenost, D sopor."),
    M(ZA, "Katere so normalne primesi v urinu?", ["Soli, epitelne celice, barvila, hormoni.", "Soli, epitelne celice, lipidi, barvila, kri.", "Barvila, zdravila, soli, glukoza, bilirubin, nitriti.", "Hormoni, kristali, beljakovine, urobilinogen, sluz."], "A",
      "Kri, lipidi, glukoza, nitriti in beljakovine so patološke primesi."),
    M(ZA, "Kdaj je večje tveganje za strižno silo pri slabše gibljivem pacientu?", ["V bočnem položaju na slabo urejenem ležišču.", "V polbočnem položaju.", "V hrbtnem položaju več kot dve uri.", "V polsedečem položaju na slabo urejenem ležišču."], "D",
      "V polsedečem položaju telo drsi navzdol, koža na trtici pa ostane na mestu, zato se globlja tkiva premaknejo glede na kožo."),
    M(VAR, "V katero skupino odpadkov sodijo pretečene tablete proti vročini?", ["Nevarni odpadki iz zdravstva.", "Nenevarni odpadki iz zdravstva.", "Mešani komunalni.", "Embalaža."], "B",
      "Med nevarne sodijo citostatiki; navadna zdravila so nenevarni odpadek iz zdravstva."),
    M(POS, "Kaj ugotavljamo s spirometrijo?", ["Delovanje pljuč z merjenjem prostornine in pretokov.", "Električno aktivnost pljuč.", "Obolenja površine pljuč in poprsnice.", "Obolenja dihalnih poti z odvzemom tkiva."], "A", "Spirometrija meri delovanje pljuč: prostornine (npr. vitalno kapaciteto) in pretoke zraka."),
    M(PP, "Pacient krvavi iz rane na stegnu in ima znake hipovolemičnega šoka. V kateri položaj ga namestimo?", ["Polsedeči.", "Sedeči z nogami navzdol.", "Vodoravni hrbtni z nogami, dvignjenimi za 30 cm.", "Stabilni bočni."], "C", "Pri hipovolemičnem šoku pacienta položimo vodoravno na hrbet z nogami, dvignjenimi za približno 30 cm, da se več krvi vrne k srcu."),
    M(INT, "Pacient po možganski kapi težko požira. Katere jedi so primerne?", ["Ajdova kaša z gobami, pečen zrezek, zelena solata.", "Pasirano telečje meso s pirejem in špinačo.", "Neoluščen riž, goveja pečenka, paradižnik.",
                                                                               "Pečen krompir, ocvrt file, zeljna solata."], "B", "Pri disfagiji je hrana pasirana, enotne kašaste konsistence."),
    M(INT, "Kaj je značilno za sideropenično anemijo?", ["Kopičenje nezrelih levkocitov.", "Povečan razpad eritrocitov.", "Pomanjkanje vitamina B12.", "Pomanjkanje železa."], "D", "Sideros pomeni železo."),
    M(VAR, "Katero izolacijo izvajamo pri okužbi sečil z bakterijami ESBL?", ["Kapljično.", "Kontaktno.", "Aerogeno.", "Zaščitno."], "B", "Odporne bakterije se prenašajo z rokami in predmeti."),
    M(ZO, "Zakaj novorojenček ob rojstvu dobi vitamin K?", ["Proti hemoragični bolezni.", "Proti fenilalaninu v krvi.", "Proti gonokoknemu vnetju veznice.", "Proti padcu odpornosti."], "A", "Vitamin K novorojenček dobi za preprečevanje hemoragične bolezni (krvavitev), ker ga ob rojstvu nima dovolj."),
    M(ZO, "Kolikšna je normalna frekvenca dihanja zdravega dojenčka?", ["12–16/min.", "16–20/min.", "25–30/min.", "35–40/min."], "C", "Normalna frekvenca dihanja zdravega dojenčka je 25–30 vdihov na minuto (pri novorojenčku je višja)."),
    M(ZO, "Kakšna je nega epiziotomijske rane?", ["Leži na strani rane, topli obkladki.", "Leži na nasprotnem boku od rane, napihljiv obroč, pogosta anogenitalna nega, vložki iz naravnih materialov, hladni obkladki.",
                                                 "Leži na hrbtu, vsakodnevna sterilna preveza, sedeča kopel.", "Sedi in maže rano z mazili."], "B", "Hlad zmanjša oteklino in bolečino; ležanje na nasprotni strani razbremeni rano."),
    M(KIR, "Kaj je značilno za splošno anestezijo?", ["Nezavest z anestetikom ob velikih živcih.", "Pri zavesti, anestetik v operativni predel.", "Pri zavesti, anestetik ob živčnih pletežih.",
                                                    "Začasna nezavest pod nadzorom anesteziologa; z vdihavanjem ali v veno se dajejo anestetik, analgetik in mišični relaksans."], "D", "B je lokalna, C področna anestezija."),
    K(ZA, 1, "Povežite ukrep z vrednostjo (1 SpO2 90 %, 2 39,2 °C, 3 35,1 °C, 4 150/95 mm Hg): antipiretik; kisik; antihipertenziv; ogrejemo prostor in pacienta.", "2, 1, 4, 3", ""),
    K(ZA, 1, "Povežite (1 hipoventilacija, 2 hiperventilacija, 3 hipertenzija, 4 hipotenzija): hitro dihanje, omotica, mravljinčenje, krči; tlak nad 160/90; plitvo počasno dihanje, glavobol, znojenje, zmedenost; tlak pod 95/60.", "2, 3, 1, 4",
      "Pri hiperventilaciji pade ogljikov dioksid v krvi, kar povzroči mravljinčenje in krče."),
    K(ZA, 1, "Povežite (1 disfagija, 2 dispepsija, 3 malnutricija, 4 dehidracija): pomanjkanje vode; zastajanje hrane v požiralniku; slaba prebava; podhranjenost.", "4, 1, 2, 3", ""),
    K(ZA, 1, "Povežite (1 bilanca tekočine, 2 diureza, 3 disurija, 4 retenca urina): boleče uriniranje; količina urina v določenem času; zastoj urina v mehurju; razmerje med zaužito in izločeno tekočino.", "3, 2, 4, 1", ""),
    K(POS, 1, "Povežite (1 antacidi, 2 antiemetiki, 3 digestivi, 4 laksativi): nevtralizirajo želodčno kislino; spodbujajo izločanje prebavnih encimov; pospešujejo odvajanje; proti slabosti in bruhanju.", "1, 3, 4, 2", ""),
    K(PP, 1, "Povežite oskrbo (1 ugriz strupene kače, 2 jedka snov na koži, 3 vbod morskega pajka, 4 ožig meduze): spiranje z morsko vodo, etanolom ali kisom; namakanje v zelo vroči vodi; fiziološka raztopina, obveza, hlajenje, mirovanje; "
             "izpiranje vsaj 20 minut od glave proti peti.", "4, 3, 1, 2", ""),
    K(KIR, 1, "Povežite (1 akutni gastritis, 2 apendicitis, 3 ileus, 4 holelitiaza): bolečina desno spodaj, rektalna temperatura za 1 °C višja od aksilarne; napadi bolečine pod desnim rebrnim lokom; trd trebuh, miserere, hipotenzija; "
              "slab apetit, zadah, bolečine v želodcu.", "2, 4, 3, 1", "Razlika med rektalno in aksilarno temperaturo nad 1 °C je značilna za vnetje slepiča."),
    K(ZO, 1, "Povežite (1 mekonij, 2 prehodno blato, 3 kazeozni verniks, 4 lanugo): bela sirasta snov na koži; črnozeleno lepljivo blato; zlatorumeno kašasto blato kislega vonja; dlačice na koži.", "3, 1, 2, 4",
      "Ključ RIC zlatorumeno blato pripiše prehodnemu blatu."),
    K(ZO, 1, "Povežite prehrano (1 celiakija, 2 diareja, 3 obstipacija, 4 fenilketonurija): brez glutena; zelo malo beljakovin; manj nasičenih maščob in rehidracijska raztopina; veliko vlaknin in tekočine.", "1, 4, 2, 3",
      "Fenilalanin je aminokislina, ki je v beljakovinah."),
    K(ZO, 1, "Povežite (1 rak materničnega vratu, 2 preeklampsija, 3 endometrioza, 4 glivično vnetje nožnice): izcedek kot sesirjeno mleko; hipertenzija, edemi, proteinurija; zunajciklične krvavitve in krvavitve po menopavzi; boleče menstruacije, neplodnost.",
      "4, 2, 1, 3", ""),
    K(PP, 1, "Razvrstite poškodovance (1 najprej): zvin gležnja; odprti zlom stegnenice; zaprti zlom golenice.", "3, 1, 2", "Odprti zlom stegnenice pomeni veliko krvavitev in nevarnost okužbe."),
    K(ZA, 1, "Razvrstite umivanje obraza (1–5): okrog ust; čelo; nepremočljiva zaščita pod glavo; lice, koren nosu in brada v obliki trojke; oči od notranjega proti zunanjemu kotu.", "5, 3, 1, 4, 2",
      "Najprej oči, ker so najbolj občutljive in čiste."),
    K(ZA, 1, "Po čem prepoznamo dihanje s pomožnimi dihalnimi mišicami (tri)?", "tri od: širjenje nosnic, dvigovanje ramen, vrat je videti krajši, ugreznjeni ključnični jamici, ugrezanje medrebrnih prostorov, dispneja, tahipneja, tahikardija, tesnoba, plitvo dihanje", ""),
    K(INT, 1, "Opišite hemiplegijo.", "popolna ohromelost ene polovice telesa", ""),
    K(PP, 1, "Pacient krvavi iz rane na podlahti. Na katero arterijo pritisnemo (latinsko)?", "arteria brachialis", ""),
    K(ZO, 1, "Naštejte znake vnetja srednjega ušesa pri dojenčku (tri).", "tri od: kljuvajoča bolečina, z roko sega proti ušesu, visoka vročina, odklanja hrano, razdražljivost in jok, izcedek iz ušesa, pordelo toplo uho, slabši sluh, nahod, kašelj, vnete oči", ""),
    K(POS, 1, "V 5-ml ampuli je 1 g zdravila, predpisanih je 200 mg. Koliko ml pripravite?", "1 ml", [(None, "1000 mg v 5 ml je 200 mg/ml"), (None, "200 : 200 = 1 ml")]),
]

DEL2 = [
    S("Bolečina po operaciji kolena", [ZA, KIR], "Pacient ima po operaciji kolena hude bolečine.", [
        P(2, "Naštejte znake akutne bolečine (pet).", "pet od: tahikardija, tahipneja, hipertenzija, potenje, razširjene zenice, nemir, razburjenost, jok, stalno govori o bolečini, drži se za boleči predel, trpeč izraz, nenadna intenzivna bolečina", ""),
        P(2, "Kaj opazujemo pri pacientu z bolečino (pet)?",
          "pet od: izražanje bolečine, vrsto, mesto, jakost, trajanje in čas pojava, širjenje, spremembe VF, kaj bolečino poslabša ali omili, vpliv na življenjske aktivnosti, nespečnost in apetit, zavest in čustva, kakovost življenja, učinek analgetikov", ""),
    ]),
    S("Bruhanje", [ZA], "Pacient bruha zaradi okužbe prebavil.", [
        P(1, "Kaj opazujemo v izbruhani vsebini (tri)?", "tri od: primesi, barva, količina, vonj", ""),
        P(2, "Opišite intervencije (pet).",
          "pet od: posedemo ga in nagnemo naprej (nezavestnega na bok); podpiramo mu čelo in držimo ledvičko; ledvička in robčki na dosegu; pomirimo ga; izbruhano je kužnina; vzorec za preiskavo po naročilu; opazujemo vsebino; ustna nega, umivanje, preoblačenje; "
          "pogosto majhne količine tekočine (do 20 ml); bilanca; VF in zavest; antiemetiki; prezračimo; dokumentiramo", ""),
        P(1, "Naštejte zaplete (tri).", "tri od: aspiracija, zadušitev, dehidracija, porušeno elektrolitsko in acidobazno ravnovesje", ""),
    ]),
    S("Hipovolemični šok po prometni nesreči", [PP], "Voznik motornega kolesa se je poškodoval v prometni nesreči.", [
        P(1, "Naštejte vzroke hipovolemičnega šoka (tri).", "tri od: zunanje ali notranje krvavitve, opekline, dehidracija, izguba tekočin z bruhanjem ali drisko", ""),
        P(2, "Naštejte znake šoka (šest).", "šest od: slabost, omotica, žeja, bleda potna hladna koža, tahikardija, slabo tipljiv pulz, tahipneja, hipotenzija, upočasnjena kapilarna polnitev, nemir, apatija, motnje zavesti, oligurija, periferna cianoza",
          "Za šest ali pet znakov 2 točki."),
        P(1, "Opišite položaj pri hipovolemičnem šoku.", "na hrbtu vodoravno z nogami, dvignjenimi za 30 cm; nog ne dvignemo pri notranjih krvavitvah ter poškodbah glave, nog, medenice ali hrbtenice", ""),
    ]),
    S("Rentgen s kontrastom", [VAR, POS], "Pacient ima rentgensko slikanje s kontrastnim sredstvom.", [
        P(2, "Opišite zaščito zdravstvenega delavca pred ionizirajočim sevanjem (štiri).",
          "štiri od: svinčena oblačila (predpasnik, plašč, rokavice, ščitnik za ščitnico); prostor s svinčenim zidom; označeno območje; čim večja razdalja (sevanje pada s kvadratom razdalje); čim krajši čas; dozimeter; nosečnica ne dela s sevanjem; upoštevamo zakon", ""),
        P(1, "Kako se kontrastna sredstva izločajo (dva)?", "dva od: z urinom (ledvice), z blatom, z znojem", ""),
        P(1, "Kateri zaplet je mogoč?", "alergijska reakcija (anafilaktični šok) ali pokontrastna nefropatija", ""),
    ]),
    S("Pljučnica", [INT], "Pacient se v bolnišnici zdravi zaradi pljučnice.", [
        P(2, "Naštejte znake pljučnice (pet).", "pet od: kašelj (najprej suh, nato produktiven), bolečina v prsih, dispneja, tahipneja, SpO2 pod 95 %, visoka vročina z mrzlico, tahikardija, slab apetit, utrujenost", ""),
        P(2, "Opišite intervencije pri dihanju in krvnem obtoku (pet).",
          "pet od: opazujemo dihanje, SpO2 in VF; proste dihalne poti (čiščenje, aspiracija); mikroklima 20 do 22 °C in 50 do 60 % vlage; sedeči ali polsedeči položaj; dihalne vaje in gibanje; pomoč pri izkašljevanju in opazovanje izmečka; inhalacije; kisik; sputum za preiskavo; dokumentiranje", ""),
    ]),
    S("Hepatitis B", [INT, VAR], "V bolnišnico je sprejet pacient z akutnim hepatitisom B.", [
        P(1, "Naštejte načine prenosa (tri).", "tri od: spolni stik, kri, vbod z okuženo iglo, tetoviranje, slina, urin, z matere na plod, materino mleko", ""),
        P(2, "Naštejte znake (pet).", "pet od: zlatenica, temen urin, svetlo blato, bolečine pod desnim rebrnim lokom, slab apetit, slabost in bruhanje, vročina, driska ali zaprtje, glavobol, utrujenost, srbenje kože", "Svetlo blato in temen urin nastaneta, ker bilirubin ne odteka z žolčem v črevo."),
        P(1, "Naštejte možna zapleta.", "ciroza jeter, rak jeter", ""),
    ]),
    S("Kolostrum", [ZO], "Mati je rodila zdravega novorojenčka.", [
        P(1, "Kateri refleksi omogočajo dojenje?", "iskalni, sesalni in požiralni refleks", ""),
        P(2, "Kakšen je pomen kolostruma (štiri)?", "štiri od: veliko beljakovin, protitelesa, blago odvajalno deluje (hitrejše izločanje mekonija), manj fiziološke zlatenice, spodbuja razvoj črevesne mikrobiote", ""),
    ]),
    S("Hiperglikemija pri otroku", [ZO], "Šestletni otrok se zdravi zaradi diabetesa.", [
        P(2, "Naštejte znake hiperglikemije (pet).", "pet od: krvni sladkor nad 10 mmol/l, poliurija, velika žeja, hujšanje, lakota, zadah po acetonu, globoko dihanje, bolečine v trebuhu, suha koža in sluznice, srbeče spolovilo, bruhanje, utrujenost, motnje zavesti", ""),
        P(1, "Opišite intervencije (tri).", "tri od: izmerimo sladkor, predpisan inzulin, VF, pri zavesti tekočina brez sladkorja, nezavestnega v stabilni bočni položaj", ""),
    ]),
]
