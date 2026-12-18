# Vzgoja predšolskega otroka, poklicna matura, spomladanski rok 2023 (P231-S310-1-1). Naloge RIC, rešitve po navodilih za
# ocenjevanje P231-S310-1-3; razlage so naše.
LETO, ROK = 2023, "spomladanski"
DATUM = "četrtek, 8. junij 2023"
MINUT = 100
TOCKE = (30, 40)
RIC = {
    "pola": "https://www.ric.si/mma/P231-S310-1-1.pdf/20231010113846/?m=1696930726",
    "ocenjevanje": "https://www.ric.si/mma/P231-S310-1-3.pdf/20231010113921/?m=1696930761",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

DEL1 = [
    M(RAZ, "Kateri konflikt oz. razvojno krizo po Eriksonovi teoriji psihosocialnega razvoja mora razrešiti otrok med tretjim in petim letom starosti?",
      ["Konflikt med zaupanjem in nezaupanjem.", "Konflikt med delavnostjo in manjvrednostjo.", "Konflikt med iniciativnostjo in občutjem krivde.", "Konflikt med identiteto in zmedenostjo."], "C",
      "Zaupanje/nezaupanje je 1. leto, delavnost/manjvrednost šolsko obdobje, identiteta mladostništvo."),
    M(KUR, "Kako imenujemo program, ki traja 4–6 ur dnevno?", ["Dnevni program.", "Poldnevni program.", "Krajši program.", "Vzgojno-varstvena družina."], "B", "Poldnevni program traja 4–6 ur dnevno."),
    M(PED, "Kako imenujemo družino, v kateri živijo starši, otroci in stari starši?", ["Razširjena družina.", "Rekonstruirana družina.", "Tradicionalna družina.", "Reorganizirana družina."], "A", "Razširjena družina poleg staršev in otrok vključuje še stare starše ali druge sorodnike."),
    M(PED, "Kako imenujemo vzgojni stil, v katerem prevladuje moč kazni in preprečevanja?", ["Avtoritativni vzgojni stil.", "Avtoritarni vzgojni stil.", "Avtonomni vzgojni stil.", "Anarhični vzgojni stil."], "B", "Avtoritarni stil temelji na moči, kaznovanju in prepovedih; avtoritativni (demokratični) združuje jasna pravila s toplino."),
    M(ZDR, "Kako pri otroku v vrtcu oskrbimo rahlo krvaveče odrgnine?", ["Izperemo jih s čisto vodo in jih sterilno obvežemo.", "Razkužimo jih in jih sterilno obvežemo.", "Izperemo jih in pustimo, da se rana celi na zraku.", "Prilepimo obliž."], "A",
      "V vrtcu rane ne razkužujemo (zdravila, alergije); izperemo jo z vodo in sterilno pokrijemo."),
    M(KUR, "V homogenem oddelku prvega starostnega obdobja sta strokovni delavki dnevno skupaj najmanj", ["4 ure.", "5 ur.", "6 ur.", "7 ur."], "C", "Po ključu RIC 6 ur."),
    M(PED, "Kako imenujemo motivacijo, pri kateri težnja po učenju izhaja iz otroka samega?", ["Notranja motivacija.", "Negativna motivacija.", "Zahtevana motivacija.", "Zunanja motivacija."], "A", "Notranja motivacija izhaja iz otroka samega (radovednost, veselje do dejavnosti)."),
    M(RAZ, "Ko Juretu skrijemo avtomobilček pod odejo, ga tudi poišče, saj razume, da stvari obstajajo, tudi če jih ne vidi. Katera sposobnost je ponazorjena?", ["Stalnost predmeta.", "Istovetnost predmeta.", "Stalnost oblike.", "Globinski vid."], "A", "Stalnost predmeta (objektna permanenca) pomeni, da otrok ve, da predmet obstaja, tudi kadar ga ne vidi."),
    M(PED, "Kaj sodi med najpomembnejše naloge vzgoje v zgodnjem otroštvu?", ["Izogibanje kaznim.", "Izvrševanje kazni.", "Postavljanje meja.", "Podiranje meja."], "C", "Postavljanje meja je ena najpomembnejših nalog vzgoje v zgodnjem otroštvu: otroku daje varnost in ga uči pravil."),
    K(RAZ, 7, "DA ali NE? (1) Prevlada roke, s katero pišemo, se običajno izkristalizira do šestega leta starosti. (2) Vrtec je osnovna in hkrati edina intimna človeška skupnost. (3) Starši imajo pravico sodelovati pri načrtovanju življenja in dela v vrtcu in oddelku. "
      "(4) Jezikovni govor oz. stopnja pravega govora se začne s primarnim krikom. (5) V kombiniranem oddelku so otroci enega starostnega obdobja. (6) V vrtec lahko sprejmemo otroka z izpuščaji, ki so posledica znane alergije. "
      "(7) Cilj transmisijskega modela moralne vzgoje je discipliniranje otrok.",
      "(1) NE, (2) NE, (3) DA, (4) NE, (5) NE, (6) DA, (7) DA",
      "(1) Po ključu RIC NE (dominantnost roke se ustali že prej, okoli 4. leta). (2) To je družina. (4) S primarnim krikom se začne predjezikovni govor; pravi govor s prvo besedo. (5) Kombiniran oddelek združuje obe obdobji."),
    K(ZDR, 2, "Zobne krtačke v vrtcu po uporabi shranimo na ______ in poskrbimo, da se ne ______.", "višje, nedostopno mesto (polico); stikajo (dotikajo)", ""),
    K(KUR, 2, "Kurikulum za vrtce je ______ dokument, ki je namenjen ______, ______, ______ in ______.", "nacionalni; vzgojiteljem, pomočnikom vzgojitelja, ravnateljem, svetovalnim delavcem", ""),
    K(PED, 1, "Ena izmed pogosto uporabljenih oblik učne metode pripovedovanja v vrtcu je ______, pri kateri navajamo zunanje lastnosti predmetov.", "opisovanje", ""),
    K(RAZ, 2, "Refleksi, s katerimi se otrok rodi, so pomemben pokazatelj ______. Kadar se pojavljajo dlje kot pričakovano, lahko nakazujejo na ______.", "ustreznosti nevrološkega (gibalnega) razvoja; zastoj v razvoju", ""),
    K(RAZ, 2, "Dve zakonitosti človekovega razvoja pravita, da vsaka normalno razvijajoča se oseba preide skozi vse ______ ter da se tempo razvoja pri človeku ______.", "razvojne stopnje; težko spreminja", ""),
    K(PED, 1, "Napišite tri vprašanja, ki jih v povezavi s konfliktom lahko postavimo v skupini v vrtcu.", "npr. Kako je prišlo do konflikta? Kdo je odgovoren? Kako bi ga lahko rešili?", "Za tri ali dve 1 točka."),
    K(ZDR, 2, "Navedite dve nalogi vzgojiteljice pri skrbi za zdravje zob otrok.", "dve od: navaja na pravilno umivanje zob; uči o pomenu umivanja; navaja na ustrezno ravnanje in shranjevanje ščetk …", ""),
    K(RAZ, 1, "Pojasnite pojem spolna stabilnost.", "Otrok razume, da spol v različnih življenjskih obdobjih ostaja enak.", ""),
    K(RAZ, 1, "Opišite enega izmed dejavnikov okolja, ki vpliva na telesni razvoj otroka.",
      "ena od: zdravstvena oskrba; letni časi (največ zrastejo v toplem delu leta); kronični stres zavira rast; zmerna športna aktivnost spodbuja rast mišičevja …", ""),
]

DEL2 = [
    S("Mia ne govori slovensko", [PED, KUR], "Štiriletna Mia prihaja iz druge države in ne govori slovenskega jezika. Zato ima težave pri navezovanju stikov z vrstniki.", [
        P(3, "S petimi primeri pojasnite, kako vzgojiteljica pomaga Mii pri vključevanju v skupino.",
          "pet od: zgodaj prepozna in poimenuje težavo; gradi njeno samopodobo; zbira informacije iz njenega primarnega okolja; individualna pomoč, delo v manjših skupinah; zaposli jo s tem, kar ima rada; pogosto jo pohvali in spodbuja; "
          "vključi druge strokovne delavce; tesno sodeluje s starši …", "Za pet 3 točke, za štiri 2, za tri 1."),
        P(1, "Navedite dve možnosti, kako lahko vzgojiteljica v opisanem primeru uresničuje načelo multikulturalizma.",
          "dve od: jutranji pozdrav v Miinem jeziku; pesmi in izštevanke v njenem jeziku; slovarček osnovnih besed; slikovno gradivo; knjige v različnih jezikih; napisi v več jezikih; fotografije različnih družin; lutke različnih polti …", ""),
    ]),
    S("Andrej uščipne Vasjo", [RAZ], "Andrej uščipne Vasjo. Vasja zakriči: »Auuuu, nehaj, to boli!« Andrej odgovori: »Ne pa ne, to ne boli!« Prerekanje privabi Mojco, ki jo zanima, kaj se dogaja.", [
        P(2, "Poimenujte in opišite značilnost mišljenja, ki se kaže v Andrejevem odgovoru.", "egocentrizem: otrok še ne more zavzeti stališča drugega in ne razume, da ima drugi drugačno izkušnjo", "Vsak del 1 točka."),
        P(1, "Zapišite Andrejev odgovor tako, da bo v njem izražena empatija.", "npr. »Oprosti, vidim, da te res boli.«", ""),
        P(2, "Navedite in pojasnite razvojno značilnost vedenja, ki se kaže pri Mojci.", "radovednost: potreba spoznati čim več novega, zato otrok sprašuje in vztraja pri odgovorih", "Vsak del 1 točka."),
    ]),
    S("Matej ne mara izpostavljanja", [RAZ, PED], "Matej rad pripoveduje zgodbe, nerad pa se vključuje v skupinske likovne aktivnosti in ne želi, da bi bile njegove risbe razstavljene.", [
        P(2, "Navedite in opišite dva znaka negativne samopodobe pri otrocih.",
          "dva od: negativno vedenje; nenehno samopodcenjevanje; nasveti kot kritika; občudovanje brez tekmovanja; pretirano kritiziranje drugih; pretirana skrb za mnenje drugih …", ""),
        P(1, "Oblikujte predlog aktivnosti v vrtcu, s katerimi bi bilo mogoče spodbuditi razvoj pozitivne samopodobe pri otrocih.",
          "npr. vzgojiteljica pri likovni dejavnosti pohvali trud pri uporabi čopiča; igra spomin s pohvalo ob vsakem najdenem paru …", ""),
        P(2, "Poimenujte in opišite dve obliki metode razlaganja/pripovedovanja, primerni za predšolsko obdobje.",
          "dve od: pripovedovanje (doživetja, obnova zgodb); opisovanje (lastnosti predmetov, pojavov, živali); obrazložitev (utemeljevanje, vodi do razumevanja pravila)", ""),
    ]),
    S("Lukov rojstni dan", [KUR, ZDR], "V skupini otrok, starih 3–4 leta, Luka praznuje rojstni dan.", [
        P(3, "Navedite pet področij dejavnosti iz Kurikula za vrtce in za vsako področje določite primerno dejavnost za praznovanje rojstnega dne.",
          "pet od: gibanje (rajanje, ples); jezik (voščilo); umetnost (risbice, pesmice); narava (spremembe telesa z razvojem, letni čas); družba (praznovanje, pravila); matematika (merjenje višine, zaporedje mesecev rojstnih dni) …",
          "Pet z dejavnostjo 3 točke, štiri 2, tri ALI pet brez dejavnosti 1."),
        P(1, "Kako ustrezno ravna vzgojiteljica, če Luka od doma prinese sadje?", "Sadje je varno, a ker ne poznamo izvora, ga temeljito umijemo in olupimo.", ""),
    ]),
    S("Urejanje igralnice", [KUR, RAZ], "Z otroki drugega starostnega obdobja urejate igralnico. Da bi uspešno opravili vse naloge, morajo med seboj sodelovati.", [
        P(2, "Opišite dve možnosti, kako lahko pri urejanju igralnice upoštevamo načelo omogočanja izbire in drugačnosti.",
          "dve od: različne igrače in sredstva, pregledno urejena na dosegu otrok; tematski kotički in kotiček za umik; ureditev kotičkov spreminjamo po interesih otrok, ki pri tem sodelujejo …", ""),
        P(2, "Opišite dve možnosti, kako lahko pri urejanju igralnice upoštevamo načelo aktivnega učenja.",
          "dve od: panoji in police, kamor otroci sami namestijo izdelke; plakati z načrtom projekta in vidno vlogo otrok (fotografije, ideje, vprašanja); predmeti za neposredno dejavnost na dosegu roke …", ""),
        P(1, "Navedite štiri socialne veščine, ki jih v opisanem primeru razvijajo otroci.",
          "štiri od: upoštevajo druge; delijo si delo; vključujejo druge; poslušajo drug drugega; upoštevajo mnenja drugih; zavzemajo se zase z utemeljitvijo …", ""),
    ]),
    S("Vodne igre poleti", [ZDR, IGR], "Poleti je vzgojiteljica na igrišču pripravila vodne igre za otroke.", [
        P(2, "Navedite štiri ukrepe, da bo igra v poletni vročini varna.", "štiri od: del dejavnosti v senci; zaščitna krema; otrok nikoli ne puščamo brez nadzora; ne na soncu med 10. in 16. uro; pokrivalo …", ""),
        P(2, "Navedite štiri primere vloge odraslega pri področju gibanja.",
          "štiri od: prijetno vzdušje, kjer so napake del učenja; opazuje gibalni razvoj; pohvali prizadevanja; spodbuja, usmerja, popravlja; pomaga in se igra z otroki; demonstrira; skrbi za varnost; pozornost nadarjenim in manj spretnim; "
          "enako spodbuja dečke in deklice …", ""),
        P(1, "Pojasnite vpliv igre na prostem na zdravje.", "ena od: več gibanja, boljša kondicija; zunaj je manj mikroorganizmov, manj okužb; sonce omogoča tvorbo vitamina D", ""),
    ]),
    S("Špela je samo kruh in testenine", [ZDR, PED, RAZ], "Špela v vrtcu je samo kruh in testenine brez omake. Vse drugo odklanja, ker ni pripravljeno kot doma. Vzgojiteljica se odloči, da se pogovori s starši.", [
        P(2, "Ocenite hranilno in energijsko vrednost, ki jo Špela pokrije s takšnimi obroki.",
          "Energijska vrednost je visoka (ogljikovi hidrati), hranilna pa zelo nizka: manjkajo vitamini, minerali, maščobe in beljakovine.", "Vsaka ocena 1 točka."),
        P(2, "Poimenujte in opišite formalno obliko sodelovanja, ki jo izbere vzgojiteljica.",
          "pogovorna (govorilna) ura: pogovor s starši določenega otroka o razvoju ali težavi; v mirnem prostoru, vnaprej dogovorjen, vsaj enkrat mesečno ali po potrebi", "Vsak del 1 točka."),
        P(2, "Poimenujte in opišite komponento temperamenta, ki je lahko povezana s Špelinim odklanjanjem hrane.", "približevanje/umik: otrok ne sprejema novih izkušenj, tudi neznane hrane ne", "Vsak del 1 točka."),
    ]),
    S("Lutkovna predstava", [RAZ, ZDR], "Otroci drugega starostnega obdobja so z vzgojiteljico obiskali lutkovno predstavo. Ob vrnitvi drug drugemu pripovedujejo o predstavi in vožnji z avtobusom.", [
        P(2, "Poimenujte in opišite eno načelo pozornosti, ki otrokom omogoča spremljanje predstave.",
          "ena od: od pasivne k aktivni pozornosti (sprva jih pritegnejo glasni, barvni dražljaji, nato pozornost usmerjajo hote); od nesistematične k sistematični; od široke k selektivni (izbirajo pomembno in prezrejo nebistveno)", "Poimenovanje in opis 2 točki."),
        P(2, "Napišite štiri pravila, ki jih postavi vzgojiteljica otrokom pri vožnji z avtobusom.", "štiri od: pripnemo se; sedimo na svojem sedežu; ne vstajamo; pri vstopu in izstopu se ne prerivamo; hodimo v koloni …", ""),
        P(2, "Opišite dva možna vzroka za strah, ki ga nekateri otroci doživljajo ob gledanju lutkovne predstave.",
          "dva od: negativne izkušnje z gledališčem; strah pred temo v dvorani; otrok ne loči dobro realnosti in domišljije, glasne lutke ga prestrašijo …", ""),
    ]),
]
