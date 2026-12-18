# Zdravstvena nega, poklicna matura, jesenski rok 2019 (P192-S301-1-1 in 1-2, 30. avgust 2019). Naloge RIC, rešitve po
# navodilih za ocenjevanje P192-S301-1-3; razlage so naše. Slika stome je opisana z besedami.
LETO, ROK = 2019, "jesenski"
DATUM = "petek, 30. avgust 2019"
MINUT = (40, 60)
TOCKE = (30, 30)
RIC = {
    "pola1": "https://www.ric.si/mma/p192-s301-1-1/2020040112452477/?m=1585737924",
    "pola2": "https://www.ric.si/mma/p192-s301-1-2/2020040112452578/?m=1585737925",
    "ocenjevanje": "https://www.ric.si/mma/p192-s301-1-3/2020040112452653/?m=1585737926",
}

VAR, ZA, POS, PP, INT, KIR, DUS, ZO, STA = ("zdn_varnost", "zdn_zivljenjske", "zdn_postopki", "zdn_prva_pomoc", "zdn_internisticna",
                                           "zdn_kirurska", "zdn_dusevno", "zdn_zena_otrok", "zdn_starostnik")

POLA1 = [
    M(POS, "Predpisan je 31-odstotni kisik. Kateri pripomoček izberemo?", ["Maska venturi.", "Enostavna maska.", "Maska z rezervoarjem brez ventilov.", "Maska z rezervoarjem in ventili."], "A", "Z nastavki maske venturi natančno nastavimo srednje koncentracije."),
    M(ZA, "Kaj je polakisurija?", ["Stanjšan curek ali uriniranje po kapljicah.", "Ostanek urina po mikciji.", "Pogosto uriniranje v majhnih količinah, dnevna količina je lahko normalna.", "Več kot 2000 ml urina na dan."], "C", "D je poliurija."),
    M(INT, "Kaj je paraplegija?", ["Delna ohromelost obeh nog.", "Popolna ohromelost obeh nog.", "Popolna ohromelost vseh udov.", "Delna ohromelost vseh udov."], "B", "Paraplegija je popolna ohromelost obeh nog; delna ohromelost se imenuje parapareza, ohromelost vseh udov pa tetraplegija."),
    M(VAR, "Kaj je dezinfekcija?", ["Prepreči naselitev mikroorganizmov.", "Odstrani umazanijo.", "Uniči vse mikroorganizme in spore.", "Uniči do 99 % mikroorganizmov s predmetov, površin ali kože."], "D", "B je čiščenje, C sterilizacija."),
    M(POS, "Kaj so antimikotiki?", ["Proti bakterijam.", "Proti virusom.", "Proti glivam.", "Proti parazitom."], "C", "Antimikotiki delujejo proti glivam; proti bakterijam delujejo antibiotiki, proti virusom virostatiki."),
    M(PP, "Pri kateri zastrupitvi redčimo strup s pitjem vode, če je pacient pri zavesti?", ["Pri zaužitju jedke snovi.", "Naftni derivati.", "Peneči detergenti.", "Organska topila."], "A", "Voda razredči jedkovino; pri penečih snoveh bi pitje povečalo penjenje in nevarnost vdihnjenja."),
    M(INT, "Kateri so znaki diabetične nevropatije?", ["Vročina, beljakovine v urinu, motnje vida.", "Edemi, ascites.", "Znojenje, brez pulzov na stopalu, hladna koža.", "Prenehanje znojenja, pekoče bolečine, krči v mirovanju, nemirne noge."], "D", "Okvarjeni so živci, tudi tisti, ki uravnavajo znojenje."),
    M(INT, "Kateri so znaki angine pektoris?", ["Bolečina, ki v mirovanju ne popusti, bradipneja.", "Stiskajoča bolečina za prsnico, ki v mirovanju popusti, dispneja, tesnoba.", "Boleče požiranje, vročina.", "Povečane bezgavke, pordelo žrelo."], "B", "Pri angini pektoris se pojavi stiskajoča bolečina za prsnico ob naporu, ki v mirovanju (ali po nitroglicerinu) popusti; pri infarktu ne popusti."),
    M(ZO, "Kateri hormon povzroči ovulacijo?", ["Oksitocin.", "Prolaktin.", "Luteinizirajoči hormon.", "Folikel stimulirajoči hormon."], "C", "FSH spodbudi zorenje folikla, nenaden porast LH pa sproži ovulacijo."),
    M(ZO, "Kdaj dojeni novorojenček začne izločati prehodno blato?", ["Prvi dan.", "Drugi dan.", "Tretji dan.", "Četrti dan."], "D", "Po navodilih RIC dojeni novorojenček začne izločati prehodno blato četrti dan, ko mekonij (prvo blato) zamenja blato, ki že vsebuje ostanke mleka."),
    M(ZO, "Katera živila so primerna za šolarja z diabetesom?", ["Dušena svinjina, pečen krompir, kislo zelje.", "Kuhano piščančje meso, dušeno zelje, ajdova kaša.", "Ocvrte ribe, krompirjeva solata.", "Pečena rebrca, kruhov cmok."], "B", "Za šolarja z diabetesom so primerne kuhane ali dušene, nemastne jedi in polnovredna živila z nizkim glikemičnim indeksom (ajdova kaša), ne ocvrte jedi in kruhovi cmoki."),
    K(ZO, 1, "Povežite (1 70 utripov/min, 2 45 vdihov/min, 3 120 utripov/min, 4 22 vdihov/min): zvišano dihanje dojenčka; normalno dihanje štiriletnika; znižan pulz štiriletnika; normalen pulz dojenčka.", "2, 4, 1, 3", ""),
    K(ZA, 1, "Povežite (1 hipertermija, 2 hipotermija, 3 hipoksija, 4 hipertenzija): rdeča topla koža, žeja, svetleče oči; cianoza, dispneja, tesnoba; šumenje v ušesih, rdečica, vročinski navali; počasni okorni gibi, zaspanost.", "1, 3, 4, 2", ""),
    K(ZA, 1, "Povežite ukrepe (1 diareja, 2 meteorizem, 3 inkontinenca blata, 4 obstipacija): vlaknine, tekočina, klizma; tekočina, elektroliti, anogenitalna nega; lahka hrana z manj vlakninami, črevesna cevka; vaje za medenično dno.", "4, 1, 2, 3", ""),
    K(POS, 1, "Povežite (1 hemogram, 2 hematest, 3 hemokultura, 4 koprokultura): mikroorganizmi v krvi; prikrita krvavitev v blatu; mikroorganizmi v blatu; krvna slika in trombociti.", "3, 2, 4, 1", ""),
    K(KIR, 1, "Povežite (1 odrgnina, 2 penetrantna rana, 3 zmečkanina, 4 raztrganina): predmet prodre v telesno votlino; topa sila zmečka tkiva; poškodovan epidermis; nepravilni robovi z žepi.", "2, 3, 1, 4", ""),
    K(PP, 1, "Povežite (1 blaga podhladitev otroka, 2 blaga odraslega, 3 huda otroka, 4 zmerna odraslega): 32,0–28,0 °C; 35,0–32,0 °C; pod 32,0 °C; 36,4–36,0 °C.", "4, 2, 3, 1", ""),
    K(ZO, 1, "Povežite (1 Wassermanova reakcija, 2 indirektni Coombsov test, 3 kardiotokogram, 4 amniocenteza): protitelesa proti eritrocitom; sifilis; srčni utrip ploda in popadki; kromosomi.", "2, 1, 3, 4", ""),
    K(ZO, 1, "Povežite (1 evocirani potenciali, 2 ultrazvok, 3 TSH-test, 4 Credejeve kapljice): sluh; preprečevanje gonokoknega vnetja veznice; kolki; TSH.", "1, 4, 2, 3", ""),
    K(ZO, 1, "Povežite (1 huda dehidracija, 2 zmerna dehidracija, 3 gastroezofagealni refluks, 4 malabsorpcija): slaba zapiralka med želodcem in požiralnikom; bledica, tahikardija, motnje zavesti, anurija; motnja vsrkavanja; udrte oči, suha usta, manj urina.",
      "3, 1, 4, 2", ""),
    K(PP, 1, "Razvrstite poškodovance (1 najprej): poškodba hrbtenice pri zavesti; odrgnina kolena; nezavest.", "2, 3, 1", ""),
    K(VAR, 1, "Razvrstite odstranjevanje opreme pri kapljični izolaciji (1–4): kirurška maska; umivanje in razkuževanje rok; rokavice in razkuževanje; plašč in razkuževanje.", "3, 4, 1, 2", ""),
    K(ZA, 1, "Pacient je buden, a besedno, krajevno in časovno neorientiran. Kako imenujemo motnjo?", "zmedenost", ""),
    K(ZA, 1, "Naštejte zaplete motenj požiranja (dva).", "dva od: aspiracija ali zadušitev, dehidracija, podhranjenost, pljučnica", ""),
    K(ZA, 1, "Opišite tretjo stopnjo razjede zaradi pritiska.", "poškodovana sta koža in podkožje", ""),
    K(ZA, 1, "Kdaj pogosteje izvajamo ustno nego (tri)?", "tri od: motnje požiranja, spremembe v ustih, intubacija, operacija v ustih, dihanje skozi usta, sonda ali stoma za hranjenje, nezavest, vročina, malo sline, bolezni dihal, dehidracija, bruhanje", ""),
    K(INT, 1, "Naštejte kronična zapleta mikroangiopatije (dva).", "dva od: diabetična nefropatija, retinopatija, diabetično stopalo", ""),
    K(ZO, 1, "Kako preprečujemo zastrupitev majhnega otroka (dva)?", "dva od: čistila, kemikalije in zdravila nedostopni, kemikalije v izvirni embalaži (ne v steklenicah za živila), strupene rastline nedostopne, nadzor", ""),
    K(ZO, 1, "Naštejte znake sideropenične anemije pri otroku (tri).", "tri od: bleda koža, ustnice, nohti in veznice, utrujenost, zaspanost, težko dihanje ob naporu, razdražljivost, slab apetit, zaostajanje v rasti, glavobol, temnenje pred očmi, lomljivi nohti", ""),
    K(POS, 1, "V 20-ml viali je 0,4 g zdravila, predpisanih je 20 mg. Koliko ml pripravite?", "1 ml", [(None, "400 mg v 20 ml je 20 mg/ml"), (None, "20 : 20 = 1 ml")]),
]

POLA2 = [
    S("Kolostoma", [KIR], "Pacient ima izločalno stomo. Na sliki je stoma levo spodaj na trebuhu, iz debelega črevesa.", [
        P(1, "Poimenujte stomo s slike.", "kolostoma (sigmoidostoma)", ""),
        P(1, "Kakšno je blato pri tej stomi ob uravnoteženi prehrani?", "gosto, formirano", "Debelo črevo že vsrka večino vode."),
        P(2, "Opišite intervencije (pet).",
          "pet od: opazujemo kožo okoli stome in zaplete; oskrba stome (izbira, menjava ali praznjenje pripomočka); higiena kože; opazujemo blato; 2 do 3 litre tekočine; počutje in VF; psihična podpora; udobna oblačila iz naravnih materialov; ne dviguje težkih bremen; "
          "brez začinjene in napenjajoče hrane", ""),
    ]),
    S("Higiena rok", [VAR], "Preprečevanje okužb, povezanih z zdravstvom.", [
        P(2, "Katere postopke zajema higiena rok?", "higiensko umivanje, razkuževanje, uporaba rokavic, tehnika nedotikanja, nega kože rok", ""),
        P(2, "Kdaj si higiensko umijemo roke (pet)?",
          "pet od: ob prihodu na delo in pred odhodom; pred stikom s pacientom in po njem; pri prehodu z nečistega na čisto; pred aseptičnim posegom; ko so roke vidno umazane; po stiku z izločki in okuženimi predmeti; pred delom s hrano, zdravili in čistim perilom; po stranišču; "
          "po uporabi robca; po rokavicah s smukcem", "Za štiri 1 točka."),
    ]),
    S("Zastrupitev z ogljikovim monoksidom", [PP], "V planinski koči je iz pokvarjene peči uhajal ogljikov monoksid in zastrupila sta se dva planinca.", [
        P(2, "Naštejte znake (pet).", "pet od: glavobol, vrtoglavica, slabost, bruhanje, zaspanost, dušenje, bolečina za prsnico, tahikardija, hipotenzija, rožnata koža, motnje vida, zbranosti in spomina, mišična nemoč, krči, nezavest, zastoj dihanja", ""),
        P(2, "Opišite ukrepe (štiri).",
          "štiri od: varnost in osebna varovalna oprema; 112; ponesrečenca na svež zrak (sami ne vstopamo); prosta dihalna pot; 100-% kisik po maski z rezervoarjem; monitoring; izmerimo karboksihemoglobin s pulznim karboksioksimetrom; prevoz",
          "Navaden pulzni oksimeter pokaže lažno visoko vrednost, ker ne loči karboksihemoglobina od oksihemoglobina."),
    ]),
    S("Rana po operaciji kolka", [KIR], "Pacient je imel operacijo kolka.", [
        P(2, "Naštejte znake okužbe rane (pet).", "pet od: bolečina, rdečina, oteklina, izcedek, razprtje rane (dehiscenca), vročina, krvavitev", ""),
        P(2, "Kateri dejavniki vplivajo na celjenje (pet)?", "pet od: hidracija, prehranjenost, druge bolezni, prekrvitev in oksigenacija, odpornost, zdravila, velikost in lega rane, obloge, temperatura okolja, razvade (kajenje, alkohol, stres), starost", ""),
    ]),
    S("Hipoglikemija z inzulinsko črpalko", [INT], "Pacient z diabetesom se zdravi z inzulinsko črpalko.", [
        P(1, "Naštejte vzroke hipoglikemije (tri).", "tri od: nepravilen odmerek inzulina, premajhen ali izpuščen obrok, več telesne dejavnosti, bruhanje in driska, alkohol, neenakomerno vsrkavanje inzulina, okužba, sončenje, stres", ""),
        P(2, "Naštejte znake (pet).", "pet od: nizek krvni sladkor, znojenje, lakota, glavobol, motnje vida in zbranosti, utrujenost, tahikardija, bledica, tremor, šumenje v ušesih, mravljinčenje, motnje zavesti, krči", ""),
        P(1, "Opišite intervencije (tri).", "tri od: izmerimo sladkor, ustavimo črpalko, sladek napitek ali glukoza, nato sestavljeni ogljikovi hidrati, ponovna meritev in VF, dokumentiranje", ""),
    ]),
    S("Prehrana nosečnice", [ZO], "Ženska je v tretjem mesecu nosečnosti.", [
        P(2, "Naštejte primerna beljakovinska živila (pet).", "pet od: mleko, mlečni izdelki, jajca, ribe, pusto mlado meso, stročnice, oreški", ""),
        P(2, "Katera živila niso primerna (pet)?",
          "pet od: svinjina in drobovina, surova jajca in meso (tatarski, pršut, majoneza, suši), školjke, mehki in plesnivi siri, nepasterizirano mleko, slana in sladka hrana, prekajeni in predelani izdelki, ocvrta hitra hrana, napenjajoča živila, ostre začimbe, gazirane pijače, kava, alkohol, nikotin",
          "Surova živila in mehki siri lahko prenesejo toksoplazmozo ali listerijo."),
    ]),
    S("Soor pri dojenčku", [ZO], "Dvomesečni dojenček ima glivično okužbo ustne sluznice (soor).", [
        P(1, "Opišite znaka (dva).", "dva od: bele obloge v ustih, odklanja hrano in pijačo, razdražljivost, bolečina, oteženo požiranje", "Obloge se za razliko od mlečnih ostankov ne dajo obrisati."),
        P(2, "Opišite intervencije (pet).",
          "pet od: higiena rok; opazujemo in negujemo ustno votlino; antimikotik po naročilu; čiščenje, razkuževanje in sterilizacija stekleničk in dud; nesladkan čaj; mati skrbi za higieno dojk; starši ne dajejo dude v svoja usta", ""),
    ]),
    S("Celiakija", [ZO], "Štiriletni otrok ima celiakijo.", [
        P(1, "Katero dieto ima otrok?", "brezglutensko", ""),
        P(1, "Katera žita so dovoljena (tri)?", "tri od: ajda, koruza, riž, proso, amarant, tapioka, maniok", ""),
        P(1, "Katera žita so prepovedana (tri)?", "tri od: pšenica, ječmen, oves, rž, pira, kamut, tritikala", ""),
    ]),
]
