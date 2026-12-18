# Zdravstvena nega, poklicna matura, jesenski rok 2016 (P162-S301-1-1 in 1-2, 31. avgust 2016). Naloge RIC, rešitve po
# navodilih za ocenjevanje P162-S301-1-3; razlage so naše. Do leta 2019 je izpit imel dve izpitni poli.
LETO, ROK = 2016, "jesenski"
DATUM = "sreda, 31. avgust 2016"
MINUT = (40, 60)
TOCKE = (30, 30)
RIC = {
    "pola1": "https://www.ric.si/mma/p162-s301-1-1/2017040714303329/?m=1491568192",
    "pola2": "https://www.ric.si/mma/p162-s301-1-2/2017040714303491/?m=1491568193",
    "ocenjevanje": "https://www.ric.si/mma/p162-s301-1-3/2017040714303507/?m=1491568195",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

POLA1 = [
    M(ZA, "Kolikšna je normalna vrednost pulza pri zdravi odrasli osebi?", ["50–60/min.", "60–80/min.", "90–110/min.", "110–130/min."], "B", "Normalni pulz pri zdravem odraslem je 60–80 udarcev na minuto."),
    M(ZA, "Pri kateri temperaturi telesnega jedra govorimo o hipertermiji?", ["36,6 °C.", "37,2 °C.", "37,6 °C.", "38,2 °C."], "D", "Do 37,5 °C je temperatura jedra še normalna, nato subfebrilna."),
    M(ZA, "Kaj je retenca urina?", ["Nočno močenje postelje.", "Izločanje večjih količin urina ponoči.", "Zastoj urina v sečnem mehurju.", "Ostanek urina po spontani mikciji."], "C",
      "A je enureza, B nikturija, D rezidualni urin."),
    M(KIR, "Kateri je nevaren zaplet globoke venske tromboze?", ["Pljučna embolija.", "Maščobna embolija.", "Možganska kap.", "Miokardni infarkt."], "A", "Maščobna embolija je zaplet zloma dolgih kosti."),
    M(VAR, "Kaj je dezinfekcija?", ["Uniči vse mikroorganizme in spore.", "Uniči do 99 % mikroorganizmov s predmetov, površin ali kože.", "Prepreči naselitev mikroorganizmov.", "Odstrani umazanijo."], "B",
      "A opisuje sterilizacijo, D čiščenje."),
    M(POS, "Kaj je hemogram?", ["Preiskava bele in rdeče krvne slike ter števila trombocitov.", "Krvna slika in elektroliti.", "Krvna slika in trigliceridi.", "Krvna slika in glukoza."], "A",
      "Elektroliti, trigliceridi in glukoza sodijo med biokemijske preiskave."),
    M(PP, "Poškodovanec ima zaprti zlom desne golenice in je v nezavesti. V kateri položaj ga namestimo?", ["Polsedeči z rahlo podloženo desno nogo.", "Hrbtni z rahlo podloženo desno nogo.",
                                                                                                          "Hrbtni z rahlo podloženima nogama.", "Stabilni bočni položaj."], "D",
      "Nezavest je najnevarnejša, ker grozi zapora dihalne poti; zlom pri tem pride na drugo mesto."),
    M(INT, "Kaj je vzrok hipoglikemije?", ["Izpuščen odmerek inzulina.", "Premajhen odmerek inzulina.", "Izpuščen obrok hrane.", "Preobilen obrok hrane."], "C",
      "Inzulin, ki ga je pacient dobil, zniža sladkor, hrane pa ni. Ostali odgovori vodijo v hiperglikemijo."),
    M(INT, "Kaj je ascites?", ["Odlaganje žolčnih barvil v koži.", "Vidne vene na trebušni steni.", "Svetlo (aholično) blato.", "Nabiranje proste tekočine v trebušni votlini."], "D",
      "Pogost je pri jetrni cirozi; A je zlatenica."),
    M(VAR, "Kateri je značilen znak hepatitisa B?", ["Vezikule.", "Ikterus.", "Koplikove pege.", "Erythema migrans."], "B", "Erythema migrans je znak lymske borelioze."),
    M(ZO, "V kateri položaj namestimo dvomesečnega dojenčka z regurgitacijo?", ["Bočni z dvignjenim vzglavjem.", "Trebušni z dvignjenim vzglavjem.", "Trebušni.", "Hrbtni."], "A",
      "Dvignjeno vzglavje zmanjša vračanje hrane, bočni položaj pa omogoči odtekanje vsebine iz ust."),
    M(ZO, "Kaj ocenjujemo z lestvico Apgar?", ["Barvo kože, nasičenost s kisikom, odziv, tonus.", "Barvo kože, dihanje, pulz, mišični tonus in odziv na dražljaje.",
                                             "Barvo kože, pulz, krvni tlak, odziv, tonus.", "Barvo kože, dihanje, temperaturo, odziv, tonus."], "B", "Za vsak znak dobi novorojenček 0–2 točki, skupaj največ 10."),
    M(ZO, "Kateri so znaki dehidracije pri dojenčku?", ["Vdrta mečava, pogosto izločanje velikih količin urina.", "Vdrta mečava, suha usta, povišan tlak, primeren turgor.",
                                                      "Vdrta mečava, slab turgor kože, suha usta in manj urina.", "Vdrta mečava, zvišan tonus, počasno globoko dihanje."], "C", "Pri dehidraciji dojenčka so mečava vdrta, koža ima slab turgor, usta so suha, urina je manj."),
    K(ZA, 1, "Povežite (1 evpneja, 2 apneja, 3 bradipneja, 4 tahipneja): prenehanje dihanja; 10 vdihov/min; 16 vdihov/min; 26 vdihov/min.", "2, 3, 1, 4", ""),
    K(ZA, 1, "Povežite (1 predstopnja hipertenzije, 2 hipertenzija, 3 hipotenzija, 4 normotenzija): 95/55; 120/80; 135/90; 145/90 mm Hg.", "3, 4, 1, 2", ""),
    K(ZA, 1, "Povežite (1 hemohezija, 2 normalno blato, 3 diareja, 4 obstipacija): sveža kri v blatu; večkrat na dan tekoče blato; oteženo odvajanje trdega blata; mehko, čvrsto, oblikovano blato.", "1, 3, 4, 2", ""),
    K(ZA, 1, "Povežite (1 inkontinenca, 2 nikturija, 3 enuresis nocturna, 4 disurija): boleče uriniranje; nenadzorovano izločanje urina; nezavedno močenje v spanju; več urina ponoči.", "4, 1, 3, 2", ""),
    K(POS, 1, "Povežite (1 laksativi, 2 spazmolitiki, 3 diuretiki, 4 ekspektoransi): odvajanje vode; lažje izkašljevanje; proti krčem; odvajanje blata.", "3, 4, 2, 1", ""),
    K(PP, 1, "Povežite ukrep (1 zaprti zlom nadlahti, 2 poškodba hrbtenice, 3 arterijska krvavitev na vratu, 4 odtrganina noge v kolenu): pritisk prek sterilne gaze; vakuumska opornica za ud; pritisk na femoralno arterijo in Esmarchova preveza; opornica za vrat in zajemalna nosila.",
      "3, 1, 4, 2", "Vratu ne podvezujemo; krvavitev ustavimo z neposrednim pritiskom."),
    K(INT, 1, "Povežite (1 diabetes tip 1, 2 angina pektoris, 3 cistitis, 4 levkemija): bolečine v kosteh, petehije, krvavitve iz nosu; bolečina za prsnico, ki izžareva v levo roko; žeja, poliurija, hujšanje; pogosto pekoče uriniranje.",
      "4, 2, 1, 3", ""),
    K(ZO, 1, "Povežite (1 vročinski krči, 2 bronhitis, 3 otitis media, 4 angina): oteženo dihanje in kašelj; boleče požiranje; kljuvajoča bolečina v ušesu; tonično-klonični krči.", "2, 4, 3, 1", ""),
    K(ZO, 1, "Povežite (1 dismenoreja, 2 menarha, 3 amenoreja, 4 metroragija): boleča menstruacija; krvavitev zunaj cikla; prva menstruacija; izostanek menstruacije.", "1, 4, 2, 3", ""),
    K(PP, 1, "Razvrstite poškodovance (1 najprej): zaprti zlom podlahti; odrgnina kolena; ne diha.", "2, 3, 1", ""),
    K(INT, 1, "Kakšna konsistenca hrane je primerna pri motnjah požiranja?", "gosta, kašasta ali pasirana hrana oziroma zgoščena tekočina", ""),
    K(INT, 1, "Kako imenujemo delno ohromelost obeh nog?", "parapareza", ""),
    K(ZA, 1, "V kateri smeri umivamo oči pri posteljni kopeli?", "od notranjega očesnega kota proti zunanjemu", "Tako umazanije ne potiskamo proti solznemu kanalu."),
    K(VAR, 1, "Kaj je pasivna imunizacija?", "vnos že izdelanih protiteles v telo (npr. s serumom) ali prenos protiteles z matere na plod in z dojenjem",
      "Pri aktivni imunizaciji (cepljenju) telo samo izdela protitelesa; pasivna zaščita deluje takoj, a le nekaj tednov."),
    K(ZO, 1, "Kako poskrbimo za varnost šestmesečnega dojenčka pred padci (dva)?", "dva od: nadzor, dvignjena ograjica posteljice, varovanje pri tehtanju, previjanju in kopanju", ""),
    K(ZO, 1, "Koliko odstotkov znaša fiziološki padec telesne mase novorojenčka?", "7–10 %", ""),
    K(POS, 1, "Predpisanih je 100 mg, v 5-ml ampuli je 500 mg. Koliko ml pripravimo?", "1 ml", [(None, "500 mg v 5 ml je 100 mg v 1 ml."), (None, "Za 100 mg potrebujemo 1 ml.")]),
]

POLA2 = [
    S("Dihanje in izmeček", [ZA], "Pacient težko diha in izkašlja veliko izmečka.", [
        P(1, "Kaj opazujemo pri dihanju (tri)?", "tri od: frekvenca, ritem, globina, motnje dihanja, kašelj, izmeček, barva kože", ""),
        P(1, "Kolikšna je normalna frekvenca dihanja odraslega?", "14–18 vdihov na minuto", ""),
        P(1, "Kolikšni sta primerna temperatura in relativna vlaga v sobi?", "20–22 °C in 50–60 %", "Za obe vrednosti 1 točka. Prevroč in suh zrak izsuši sluznico in zgosti izmeček."),
        P(1, "Kaj opazujemo pri sputumu (tri)?", "tri od: količina, barva, vonj, videz, primesi", ""),
    ]),
    S("Carski rez", [ZO, KIR], "Ženska je rodila s carskim rezom.", [
        P(3, "Naštejte intervencije zdravstvene nege po carskem rezu (šest).", "šest od: vitalne funkcije, opazovanje zavesti, nadzor krčenja maternice, opazovanje čišče, oskrba rane, nadzor bolečine, bilanca tekočin, nadzor izločanja, osebna higiena in higiena rok, zdravila po naročilu, telesne vaje, sožitje matere in novorojenčka, lahka uravnotežena prehrana",
          "Za šest 3 točke, za pet ali štiri 2 točki. Carski rez je trebušna operacija, zato otročnica potrebuje nego po operaciji in po porodu."),
        P(1, "Kateri so mogoči zapleti (tri)?", "tri od: krvavitev, okužba, bolečina v rani, bruhanje po anesteziji, vrtoglavica ob prvem vstajanju, poškodbe sečil, dehiscenca rane", ""),
    ]),
    S("Zobna proteza in suha usta", [ZA], "Pacient ima zobno protezo; diha skozi usta, zato je ustna sluznica suha.", [
        P(1, "Kaj opazujemo v ustih, če pacient uporablja protezo (dva)?", "dva od: prileganje proteze, poškodbe proteze, poškodbe dlesni in sluznice", "Slabo prilegajoča proteza drgne in povzroča razjede."),
        P(2, "Pri katerih pacientih higieno ust izvajamo pogosteje (pet)?", "pet od: povišana temperatura, pomanjkanje sline, spremembe v ustih, hranjenje po sondi ali stomi, dihanje skozi usta, po operaciji v ustih, nezavest, umirajoči, intubacija, citostatiki, bruhanje",
          "Za pet 2 točki, za štiri ali tri 1 točka."),
        P(1, "Kako pravilno shranjujemo zobno protezo?", "v čisti pokriti posodici s hladno vodo, označeni s podatki pacienta", "V vroči vodi bi se proteza lahko zvila."),
    ]),
    S("Zvin gležnja", [PP], "Pacient si je pri nogometu zvil desni gleženj.", [
        P(2, "Opišite razliko med zvinom in izpahom.", "Pri zvinu se sklepna glavica premakne iz jamice, a se vrne, oblika sklepa ostane nespremenjena; vezi so raztegnjene ali natrgane. Pri izpahu glavica skoči iz jamice in tam ostane, oblika sklepa je spremenjena; lahko se uklešči živec ali žila.",
          "Za oba opisa 2 točki, za enega 1 točka."),
        P(2, "Opišite prvo pomoč pri zvinu gležnja (pet).", "pet od: varnost in pregled, počitek (gležnja ne obremenjujemo), hlajenje z ledom prek tkanine, elastični povoj, dvig noge, obutve ne sezuvamo, le razrahljamo vezalke, ne je in ne pije, k zdravniku",
          "Za pet 2 točki, za štiri ali tri 1 točka. Pomagamo si s pravilom RICE: rest, ice, compression, elevation."),
    ]),
    S("Nezavest zaradi alkohola", [PP], "Oseba je v nezavesti zaradi čezmernega pitja alkohola.", [
        P(1, "Zakaj je nezavest življenjsko ogrožajoča?", "zaradi zadušitve: zapora dihalne poti z jezikom ali mehkim nebom ali aspiracija izbruhane vsebine ali krvi", ""),
        P(1, "Kako ugotovimo, da je oseba v nezavesti?", "osebo glasno ogovorimo, nežno stresemo za ramena ali povzročimo bolečinski dražljaj; ne odziva se", ""),
        P(2, "Opišite prvo pomoč pri nezavestnem (štiri).", "štiri od: varnost in ocena odzivnosti, pristop od spredaj in zavarovanje vratne hrbtenice, stabilni bočni položaj, klic 112, opazovanje do prihoda reševalcev, ob prenehanju dihanja TPO, prevoz z reševalnim vozilom",
          "Za štiri 2 točki, za tri 1 točka."),
    ]),
    S("Depresija in prehranjevanje", [DUS], "Pacientka se zdravi zaradi depresije.", [
        P(2, "Naštejte znake depresije (pet).", "pet od: utrujenost, izguba energije in volje do življenja, slab apetit, nespečnost, misli o smrti, občutki krivde, naveličanost, pretirana samokritičnost, zavrtost, zmanjšan libido, slaba zbranost, neodločnost, izguba veselja, upočasnjenost, psihomotorni nemir",
          "Za pet 2 točki, za štiri ali tri 1 točka."),
        P(2, "Opišite intervencije pri prehranjevanju in pitju (pet).", "pet od: uravnotežena prehrana ob istem času, spodbujanje k pitju, urejena jedilnica, sedi z ljudmi, s katerimi se razume, umirjeno hranjenje, opazovanje apetita, spodbujanje ali hranjenje, iskanje vzroka zavračanja hrane, nadzor telesne mase, bilanca tekočin, zdravstvena vzgoja, dokumentiranje in poročanje",
          "Za pet 2 točki, za štiri ali tri 1 točka. Zavračanje hrane je lahko tudi znak samomorilnega namena."),
    ]),
    S("Vnetje srednjega ušesa", [ZO], "Devetmesečni dojenček ima vnetje srednjega ušesa.", [
        P(1, "Naštejte znake vnetja srednjega ušesa (tri).", "tri od: povišana temperatura, bolečina v ušesu (otrok sega z roko k ušesu), izcedek, jok in razdražljivost, odklanjanje hrane, bolečina pri požiranju", ""),
        P(2, "Naštejte intervencije (štiri).", "štiri od: lokalno gretje ušesa, zdravila po naročilu (analgetiki, antipiretiki, antibiotiki), voda ne sme v uho, potrpežljivo hranjenje, dovolj tekočine, pestovanje, počitek",
          "Za štiri 2 točki, za tri 1 točka. Dojenčka boli predvsem pri sesanju, zato ga hranimo počasi."),
    ]),
    S("Sednost", [ZO], "Dojenček ima drisko, zato se je v anogenitalnem predelu pojavila sednost.", [
        P(1, "Naštejte predele, kjer se sednost pogosteje pojavi (tri).", "tri od: za ušesi, na vratu, pod pazduho, v pregibih rok in nog, v anogenitalnem predelu", "Sednost nastane, kjer se koža dotika kože ter zadržujeta vlaga in toplota."),
        P(2, "Opišite intervencije pri sednosti v anogenitalnem predelu (štiri).", "štiri od: kožo umijemo, dobro osušimo in namažemo, pogosteje menjamo plenico, previjemo »v sednost«, menjavamo položaje, pomirimo in pestujemo, opazujemo kožne gube",
          "Za štiri 2 točki, za tri 1 točka."),
    ]),
]
