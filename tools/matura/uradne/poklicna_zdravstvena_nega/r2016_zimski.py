# Zdravstvena nega, poklicna matura, zimski rok 2016 (P163-S301-1-1 in 1-2, 2. februar 2017). Naloge RIC, rešitve po
# navodilih za ocenjevanje P163-S301-1-3; razlage so naše. Do leta 2019 je izpit imel dve izpitni poli.
LETO, ROK = 2016, "zimski"
DATUM = "četrtek, 2. februar 2017"
MINUT = (40, 60)
TOCKE = (30, 30)
RIC = {
    "pola1": "https://www.ric.si/mma/p163-s301-1-1/2017040714310136/?m=1491568221",
    "pola2": "https://www.ric.si/mma/p163-s301-1-2/2017040714310221/?m=1491568222",
    "ocenjevanje": "https://www.ric.si/mma/p163-s301-1-3/2017040714310320/?m=1491568222",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

POLA1 = [
    M(ZA, "Kaj je hipoventilacija?", ["Plitvo in počasno dihanje, pri katerem pljuča odstranjujejo CO2 počasneje, kot ta nastaja.", "Hitro, površinsko dihanje, pri katerem pacient izdiha več CO2.",
                                     "Nenormalno globoko, enakomerno in hitro dihanje.", "Nepravilen ritem s plitvim in globokim dihanjem ter obdobji apneje."], "A",
      "B je hiperventilacija, C Kussmaulovo dihanje, D Cheyne-Stokesovo dihanje."),
    M(POS, "Kaj merimo s pulznim oksimetrom?", ["Nasičenost arterijske krvi s kisikom in frekvenco dihanja.", "Nasičenost venske krvi s kisikom in frekvenco dihanja.",
                                              "Nasičenost arterijske krvi s kisikom in frekvenco pulza.", "Nasičenost venske krvi s kisikom in frekvenco pulza."], "C",
      "Naprava zaznava utripanje arterijske krvi v prstu, zato izmeri tudi pulz, dihanja pa ne."),
    M(INT, "Kateri so možni zapleti pri motnjah požiranja?", ["Aspiracija, debelost, kolcanje.", "Aspiracija, dehidracija, nedohranjenost.", "Aspiracija, tenezem, anoreksija.", "Aspiracija, krvavitev iz prebavil, bulimija."], "B", "Pri motnjah požiranja grozijo aspiracija, dehidracija in nedohranjenost, ker pacient ne zaužije dovolj hrane in tekočine."),
    M(ZA, "Kako prepoznamo tretjo stopnjo razjede zaradi pritiska?", ["Poškodba vseh tkiv od kože do kosti.", "Poškodba vseh plasti kože in podkožja.", "Rdečina, ki po razbremenitvi ne izgine.", "Povrhnja poškodba z odrgnino ali mehurjem."], "B",
      "A je četrta, C prva in D druga stopnja."),
    M(VAR, "Kaj je sterilizacija?", ["Postopek, ki uniči vse mikroorganizme in njihove spore.", "Postopek, ki uniči do 99 % mikroorganizmov.", "Postopek, ki odstrani umazanijo.", "Prekuhavanje pri 100 °C in razkužila."], "A",
      "B je razkuževanje, C čiščenje. Prekuhavanje ne uniči vseh spor."),
    M(POS, "Katere so normalne vrednosti osnovne preiskave urina pri zdravi odrasli osebi?", ["Proteini negativni, glukoza negativna, bilirubin pozitiven, v sedimentu lipidi in epitelne celice.",
                                                                                           "Proteini negativni, glukoza pozitivna, bilirubin negativen, v sedimentu cilindri.",
                                                                                           "Vse negativno, v sedimentu lipidi in cilindri.", "Proteini, glukoza in bilirubin negativni, v sedimentu posamezne epitelne celice."], "D",
      "Posamezne epitelne celice so odluščene celice sečil in so normalne; glukoza, bilirubin in cilindri kažejo na bolezen."),
    M(KIR, "Kaj je nefrostoma?", ["Odprtina, skozi katero je urin iz sečevoda preusmerjen na trebušno steno.", "Odprtina na trebušni steni s katetrom v sečni mehur.",
                                 "Odprtina z vstavljeno cevko v ledvico, po kateri odteka urin.", "Odprtina na tankem črevesu, po kateri odteka urin."], "C",
      "Nefros je ledvica. A je urostoma, B cistostoma."),
    M(INT, "Kateri so znaki sideropenične anemije?", ["Utrujenost, bledica, krhki nohti, bolečina v mišicah pri hoji.", "Utrujenost, rdečina kože, upočasnjen pulz, bolečine v trebuhu.",
                                                    "Utrujenost, pikčaste krvavitve, bolečine v kosteh, visok tlak.", "Utrujenost, porumenelost kože, pekoč jezik, glavobol."], "A",
      "D je bolj značilen za perniciozno anemijo (pekoč, gladek jezik), C za levkemijo."),
    M(INT, "Kaj je glukagon?", ["Hormon, ki znižuje glukozo v krvi.", "Hormon, ki zvišuje glukozo v krvi.", "Hormon, ki znižuje hemoglobin.", "Hormon, ki zvišuje hemoglobin."], "B",
      "Glukagon je nasprotnik inzulina: iz jeter sprosti zalogo glukoze. Uporabimo ga pri hudi hipoglikemiji."),
    M(VAR, "Kateri je značilen znak škrlatinke?", ["Trikotnik Filatova.", "Koplikove pege.", "Soor oris.", "Vezikule."], "A", "Koplikove pege so značilne za ošpice, vezikule za norice."),
    M(ZO, "Kdaj se pri dojenčku razvije pincetni prijem?", ["Takoj po rojstvu.", "Med 1. in 3. mesecem.", "Med 6. in 8. mesecem.", "Med 10. in 12. mesecem."], "D",
      "Pincetni prijem (palec in kazalec) je zadnja stopnja razvoja prijemanja; prej dojenček prijema s celo dlanjo."),
    M(ZO, "Zakaj novorojenček po porodu prejme vitamin K?", ["Uravnava glukozo.", "Zmanjšuje fenilalanin.", "Preprečuje hemoragično bolezen.", "Preprečuje okužbo z gonokoki."], "C",
      "Vitamin K je potreben za nastanek faktorjev strjevanja, novorojenček pa ga ima malo. Proti gonokokom kapljamo v oči."),
    M(ZO, "Katere dele telesa zaščitimo pri novorojenčku med fototerapijo?", ["Oči in spolovilo.", "Oči in prsni koš.", "Oči in trebuh.", "Oči in nogi."], "A",
      "Modra svetloba bi lahko poškodovala mrežnico in spolne žleze; preostala koža mora biti čim bolj izpostavljena."),
    K(ZA, 1, "Povežite pojem z vrednostjo (1 55/min, 2 145/90 mm Hg, 3 38,6 °C, 4 87 % SpO2): hipertermija; bradikardija; hipoksija; hipertenzija.", "3, 1, 4, 2", ""),
    K(ZA, 1, "Povežite (1 koma, 2 zmedenost, 3 somnolenca, 4 delirantno skaljena zavest): buden, a neorientiran; dezorientiran s halucinacijami; zaspan, odgovarja na preprosta vprašanja; ne odziva se na nobene dražljaje.",
      "2, 4, 3, 1", ""),
    K(POS, 1, "Povežite (1 torakoskopija, 2 laringoskopija, 3 mediastinoskopija, 4 bronhoskopija): prostor med pljučnima kriloma; sapnik in sapnice; žrelo in grlo; pljučna površina in plevralni prostor.",
      "3, 4, 2, 1", ""),
    K(POS, 1, "Povežite (1 antiemetik, 2 laksans, 3 diuretik, 4 kardiotonik): za odvajanje blata; proti slabosti; za krepitev srčne mišice; za izločanje urina.", "2, 1, 4, 3", ""),
    K(ZA, 1, "Povežite (1 oligurija, 2 polakisurija, 3 disurija, 4 anurija): ni nastajanja urina; 100–400 ml na dan; boleče uriniranje; pogosto uriniranje v majhnih količinah.", "4, 1, 3, 2", ""),
    K(ZA, 1, "Povežite (1 vomitus, 2 meteorizem, 3 tenezem, 4 hemoroidi): refleksna izpraznitev želodca; nabrekle vene okoli zadnjika; napihnjenost; boleče siljenje na blato brez odvajanja.", "1, 4, 2, 3", ""),
    K(PP, 1, "Povežite ukrep s stanjem (1 nezavest, 2 delna zapora dihalne poti, 3 prenehanje dihanja, 4 popolna zapora dihalne poti): udarci med lopatici in Heimlichov prijem; spodbujanje h kašlju; stabilni bočni položaj; masaža srca in umetno dihanje.",
      "4, 2, 1, 3", ""),
    K(INT, 1, "Povežite znak (1 ileus, 2 arterijska hipertenzija, 3 kronični bronhitis, 4 levkemija): boleč, trd trebuh; kašelj z izmečkom zjutraj; visoka vročina in krvavitve na koži; rdečica obraza in zvonjenje v ušesih.",
      "1, 3, 4, 2", ""),
    K(ZO, 1, "Povežite (1 hipomenoreja, 2 oligomenoreja, 3 polimenoreja, 4 menoragija): razmik med menstruacijami 35–60 dni; razmik manj kot 21 dni; krvavitev več kot 7 dni in obilna; šibka krvavitev nekaj ur ali dan.",
      "2, 3, 4, 1", "Oligo- pomeni redko, poli- pogosto, hipo- šibko."),
    K(PP, 1, "Razvrstite poškodovance (1 najprej): zaprti zlom ključnice; opeklina noge od gležnja do kolena; nezavest.", "3, 2, 1", ""),
    K(POS, 1, "V kateri položaj namestimo pacienta za hranjenje po nazogastrični sondi?", "polsedeči (30–45°) ali sedeči položaj", "Tako se hrana ne vrača v požiralnik in ne zaide v dihala."),
    K(INT, 1, "Kako imenujemo delno ohromelost leve ali desne polovice telesa?", "hemipareza", ""),
    K(ZA, 1, "Na katere spremembe smo pozorni pri opazovanju ustne sluznice (tri)?", "tri od: rdečina in barva, razjede, poškodbe, krvavitev, obloge, bolečina, oteklina, zadah, vnetje, vlažnost", ""),
    K(ZO, 1, "Naštejte žita, ki jih otroci s celiakijo ne smejo uživati (tri).", "tri od: pšenica, ječmen, oves, rž, pira, kamut, tritikala",
      "Oves sam glutena skoraj nima, a je pogosto onesnažen s pšenico, zato ga RIC šteje med prepovedana žita."),
    K(ZO, 1, "Naštejte zahteve za dobro in varno igračo (tri).", "tri od: iz naravnih in neškodljivih materialov, gladka površina, zaobljeni robovi, trdno pritrjeni deli, zbuja čut za lepoto", ""),
    K(VAR, 1, "Kaj je endemija?", "stalna prisotnost nalezljive bolezni na določenem geografskem območju", "Delne rešitve RIC ne prizna."),
    K(POS, 1, "V 10-ml ampuli je 1 g zdravila, predpisanih je 200 mg. Koliko ml pripravimo?", "2 ml", [(None, "1 g = 1000 mg v 10 ml, torej 100 mg v 1 ml."), (None, "200 mg : 100 mg/ml = 2 ml.")]),
]

POLA2 = [
    S("Hipoksija in kisik", [ZA, POS], "Zdravnik je pacientu zaradi hipoksije predpisal 29-odstotni kisik po dvorogem nosnem katetru.", [
        P(1, "Kaj je hipoksija?", "nezadostna oskrba celic in tkiv s kisikom", ""),
        P(2, "Naštejte znake hipoksije (pet).", "pet od: motnje zavesti (vznemirjenost, zmedenost, zaspanost, koma), glavobol, tesnoba in nemir, cianoza, dispneja, tahipneja ali hipoventilacija, aritmija, hipo- ali hipertenzija, slabost in bruhanje, SpO2 pod 95 %",
          "Za pet 2 točki, za štiri ali tri 1 točka. Možgani so najobčutljivejši za pomanjkanje kisika, zato so motnje zavesti zgodnji znak."),
        P(1, "Ali je dvorogi nosni kateter primeren pri zožitvi nosne votline?", "ne", "Kisik skozi zoženo nosno votlino ne pride do pljuč; izberemo masko."),
    ]),
    S("Nosečnost in prehrana", [ZO], "Nosečnica je prišla na redni pregled h ginekologu.", [
        P(1, "Koliko časa traja normalna nosečnost?", "280 dni oziroma 40 tednov (37–42 tednov)", ""),
        P(2, "Katera hrana ni primerna za nosečnico (pet)?", "pet od: mastna, konzervirana, pikantna, napenjajoča hrana, sladkarije, slana hrana, surovo meso, surova jajca, plesnivi siri, mehkužci",
          "Za pet 2 točki, za štiri 1 točka. Surovo meso in plesnivi siri lahko prenašajo toksoplazmo in listerijo, ki škodujeta plodu."),
        P(1, "Katere pijače niso primerne za nosečnico (tri)?", "tri od: alkohol, prava kava, gazirane pijače, sladke pijače, pravi čaj, energijske pijače", ""),
    ]),
    S("Nespečnost", [ZA, STA], "Starejša pacientka pove, da že nekaj časa slabo spi.", [
        P(2, "Naštejte vzroke nespečnosti, povezane z okoljem (pet).", "pet od: hrup, preglasen radio ali televizija, ropotanje z obutvijo, vročina ali mraz v sobi, neudobna postelja, močna svetloba, popolna tema, neustrezna posteljnina, brneči aparati, glasen sostanovalec (smrčanje)",
          "Za pet 2 točki, za štiri ali tri 1 točka."),
        P(1, "Kako poskrbimo za varnost pacienta med spanjem (dva)?", "dva od: nadzor, posteljna ograjica, klicna naprava in stikalo za luč v dosegu, primerno osvetljena soba in hodnik", ""),
        P(1, "V katerem časovnem obdobju damo predpisano uspavalo?", "od 22. ure do 2. ure zjutraj", "Če bi ga dali pozneje, bi pacient zjutraj ostal zaspan in bi lahko padel."),
    ]),
    S("Odprti zlom goleni", [PP], "Pacient ima odprti zlom goleni.", [
        P(1, "Naštejte znake odprtega zloma (tri).", "tri od: bolečina, odprta rana s krvavitvijo, kost štrli skozi kožo, oteklina, podplutba, deformacija, omejena ali nenormalna gibljivost, škrtanje odlomkov", ""),
        P(2, "Opišite ukrepe prve pomoči (pet).", "pet od: varnost in ocena stanja, poškodovanec miruje in ne premika uda, sterilno pokrijemo rano in ustavimo krvavitev, imobiliziramo ud, klic 112, opazovanje in vitalne funkcije, prevoz v bolnišnico",
          "Za pet 2 točki, za štiri ali tri 1 točka. Štrlečih odlomkov ne potiskamo nazaj."),
        P(1, "Kateri so mogoči zapleti odprtega zloma (tri)?", "tri od: krvavitev, okužba, poškodba žil in živcev, šok, utesnitveni sindrom, maščobna embolija, venska tromboza, pljučna embolija", ""),
    ]),
    S("Hipoglikemija pri inzulinski črpalki", [INT, PP], "Pri pacientu s sladkorno boleznijo, ki dobiva inzulin prek inzulinske črpalke, so izraženi znaki hipoglikemije.", [
        P(1, "Pri kateri vrednosti glukoze govorimo o hipoglikemiji?", "pod 3,5 mmol/l (oziroma pod 4,0 mmol/l)", "RIC prizna vrednosti 3,5, 3,6 ali 4,0 mmol/l."),
        P(1, "Opišite prvo pomoč, če je pacient pri zavesti (tri).", "tri od: izmerimo glukozo, pacient zaužije enostavne ogljikove hidrate (kocka sladkorja, sladka pijača), pokličemo zdravnika, ustavimo črpalko, opazujemo in ponovno izmerimo glukozo",
          "Kdor napiše »aplikacija inzulina«, dobi 0 točk."),
        P(2, "Opišite prvo pomoč, če je pacient v nezavesti (štiri).", "štiri od: izmerimo glukozo, nezavestnemu ne dajemo ničesar per os, stabilni bočni položaj, ustavimo črpalko, klic 112, po naročilu glukagon ali 40–50-odstotna glukoza v veno ali glukozni gel na ustno sluznico, opazovanje in ponovna meritev",
          "Za štiri 2 točki, za tri 1 točka. Kdor napiše »aplikacija inzulina«, dobi 0 točk."),
    ]),
    S("Demenca in dezorientacija", [DUS, STA], "V bolnišnico je sprejet pacient z demenco.", [
        P(1, "Kako prepoznamo prostorsko in krajevno dezorientacijo?", "ne prepozna prostora in kraja, kjer je, ne prepozna doma, ne zna povedati naslova", ""),
        P(1, "Kako prepoznamo časovno dezorientacijo?", "ne ve, koliko je ura, kateri del dneva ali kateri datum je", ""),
        P(1, "Naštejte intervencije pri prostorski dezorientaciji (dva).", "dva od: razumljive oznake na vratih, nočna osvetlitev, osebni predmeti ob pacientu, ne spreminjamo razporeditve predmetov, seznanimo ga s spremembami, spremljamo ga (npr. do kopalnice), stalen nadzor", ""),
        P(1, "Naštejte intervencije pri časovni dezorientaciji (dva).", "dva od: ura z velikimi številkami, koledar z označenim datumom, vsak dan mu povemo čas, datum in letni čas, sproti ga obveščamo o dnevnih opravilih", ""),
    ]),
    S("Nahod pri dojenčku", [ZO], "Šestmesečni dojenček ima nahod.", [
        P(1, "Naštejte znake nahoda (tri).", "tri od: izcedek iz nosu, kašelj, oteženo dihanje, nespečnost, slab apetit, nemir in jok, povišana temperatura, zamašen nos, solzenje", ""),
        P(2, "Opišite intervencije pri dojenčku z nahodom (štiri).", "štiri od: čiščenje nosnic (fiziološka raztopina, aspiracija), opazovanje izcedka, čista in suha koža okoli nosu z zaščitno kremo, kapljice po naročilu, mikroklima (20–22 °C, vlažnost 70–80 %), dovolj tekočine (dojenje, čaj, voda), počasno hranjenje",
          "Za štiri 2 točki, za tri 1 točka. Dojenček diha predvsem skozi nos, zato ga zamašen nos močno ovira pri sesanju."),
    ]),
    S("Obstipacija pri otroku", [ZO], "Triletni otrok ima obstipacijo.", [
        P(1, "Naštejte znake obstipacije (tri).", "tri od: trdo in suho blato, napenjanje pri odvajanju, krči v trebuhu, kri na blatu, več dni brez blata, napet trebuh", ""),
        P(1, "Naštejte intervencije pri izločanju in odvajanju (tri).", "tri od: masaža trebuha v smeri urinega kazalca, opazovanje blata, navajanje na redno odvajanje ob istem času, zasebnost, higiena prostora, odvajala ali klizma po naročilu, dokumentiranje",
          "V smeri urinega kazalca masiramo, ker tako poteka debelo črevo."),
        P(1, "Katera živila so primerna (tri)?", "tri od: sveže sadje, zelenjava, polnozrnata živila, suho sadje (slive, fige), sadni in zelenjavni sokovi", ""),
    ]),
]
