# Vzgoja predšolskega otroka, poklicna matura, jesenski rok 2023 (P232-S310-1-1). Naloge RIC, rešitve po navodilih za
# ocenjevanje P232-S310-1-3; razlage so naše.
LETO, ROK = 2023, "jesenski"
DATUM = "sreda, 30. avgust 2023"
MINUT = 100
TOCKE = (30, 40)
RIC = {
    "pola": "https://www.ric.si/mma/P232-S310-1-1.pdf/20240407122336/?m=1712485416",
    "ocenjevanje": "https://www.ric.si/mma/P232-S310-1-3.pdf/20240407122337/?m=1712485416",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

DEL1 = [
    M(ZDR, "Koliko znaša meja povišane telesne temperature pri predšolskih otrocih (merjene pod pazduho)?", ["36,5 °C", "37,0 °C", "37,5 °C", "38,0 °C"], "C", "Pri merjenju pod pazduho velja temperatura nad 37,5 °C za povišano."),
    M(KUR, "Katero načelo uresničevanja ciljev Kurikula za vrtce poudarja povezanost med vrtcem in šolo?", ["Načelo sodelovanja z okoljem.", "Načelo horizontalne povezanosti.", "Načelo vertikalne povezanosti.", "Načelo razvojno-procesnega pristopa."], "C", "Načelo vertikalne povezanosti poudarja povezanost vrtca z družino in s šolo, horizontalna pa povezovanje področij dejavnosti."),
    M(RAZ, "Za socialni govor je značilno,", ["da se začne razvijati z vstopom v šolo.", "da otrok govori glasno s samim seboj.", "da so otroci sposobni prilagajati govor poslušalcu.", "da pomeni zaostanek v razvoju govora."], "C", "Pri socialnem govoru otrok govor prilagaja poslušalcu, egocentrični govor pa je govorjenje samemu sebi."),
    M(RAZ, "Otrokova odvisnost od odraslih, predvsem od staršev, se izraža z dvema izrazitima potrebama. Katerima?", ["S potrebo po varnosti in potrebo po uveljavljanju.", "S potrebo po varnosti in potrebo po zagotavljanju.",
                                                                                                                     "S potrebo po nevarnosti in potrebo po uveljavljanju.", "S potrebo po varnosti in potrebo po udejanjanju."], "A", "Majhen otrok potrebuje varnost (zaščito odraslih) in hkrati uveljavljanje (priznanje, samostojnost)."),
    M(KUR, "Kaj so naloge pomočnice vzgojiteljice?", ["Staršem posreduje dnevne informacije o dejavnostih in vedenju otroka v vrtcu.", "Sodeluje s starši pri pripravi, načrtovanju in izvajanju vzgojno-izobraževalnega dela.",
                                                     "Vodi roditeljski sestanek oddelka.", "Sodeluje z zunanjimi institucijami pri pripravi, načrtovanju in izvajanju vzgojno-izobraževalnega dela."], "A",
      "Načrtovanje, roditeljske sestanke in sodelovanje z institucijami vodi vzgojiteljica."),
    M(PED, "Kako imenujemo posplošene in vnaprej postavljene sodbe o drugačnih?", ["Toleranca.", "Stereotipi.", "Stratotipi.", "Stigmatizacija."], "B", "Stereotipi so posplošene, vnaprej oblikovane sodbe o skupinah ljudi; stigmatizacija pomeni negativno označevanje posameznika."),
    M(PED, "Pri kateri socializaciji imajo največji vpliv na otroka njegovi vrstniki in množični mediji?", ["Primarni socializaciji.", "Sekundarni socializaciji.", "Terciarni socializaciji.", "Kvartarni socializaciji."], "B", "Pri sekundarni socializaciji na otroka vedno bolj vplivajo vrstniki, šola in množični mediji."),
    M(RAZ, "V obdobju jasne ali specifične navezanosti", ["se pojavi strah pred ločitvijo od primarnega skrbnika.", "se otroci močno navežejo na vsaj 4 osebe, ki so jim blizu.", "še ne govorimo o pravi navezanosti.", "so otroci stari 4 mesece ali manj."], "A", "V obdobju jasne (specifične) navezanosti, od približno 6.–8. meseca, se otrok naveže na primarnega skrbnika in se pojavi strah pred ločitvijo."),
    M(PED, "Identifikacija in socialno učenje sta dva pomembna procesa", ["materinske vzgoje.", "sodobne vzgoje.", "specialne vzgoje.", "moralne vzgoje."], "D", "Identifikacija in socialno učenje (posnemanje modelov) sta pomembna procesa moralne vzgoje."),
    K(KUR, 7, "DA ali NE? (1) V kombiniranem oddelku je največ 7 otrok prvega starostnega obdobja. (2) Stalnost predmeta je razumevanje, da predmeti obstajajo tudi takrat, ko jih ne vidimo. (3) Predkoncepti so značilnost mišljenja v predoperativnem obdobju. "
      "(4) Bistvo navade je, da jo opravljamo samodejno, ne da bi o njej razmišljali. (5) Področje jezika je najpomembnejše področje dejavnosti v vrtcu. (6) Otroške nalezljive bolezni se pojavljajo le pri otrocih. (7) Uvajanje otroka v vrtec ne sme trajati več kot en teden.",
      "(1) DA, (2) DA, (3) DA, (4) DA, (5) NE, (6) NE, (7) NE",
      "(5) Vsa področja so enakovredna. (6) Zbolijo lahko tudi odrasli. (7) Uvajanje traja, kolikor otrok potrebuje."),
    K(KUR, 2, "Kurikulum za vrtce je ______ dokument, ki je namenjen ______, ______, ______ in ______.", "nacionalni; vzgojiteljem, pomočnikom vzgojiteljev, ravnateljem, svetovalnim delavcem", "Za pet ali štiri 2 točki."),
    K(RAZ, 1, "Kadar si nasprotujejo težnje in motivi, ki se hkrati pojavljajo na dveh straneh, govorimo o ______.", "konfliktu", ""),
    K(RAZ, 2, "Na tretji stopnji psihosocialnega razvoja se otrok sooča s konfliktom med ______ in ______.", "iniciativnostjo; občutjem krivde", "Erikson, približno 3–6 let."),
    K(RAZ, 2, "Najbolj občutljiva stopnja predrojstvenega obdobja za zunanje škodljive vplive se imenuje ______. Sledi ji ______.", "embrionalna stopnja; fetalna stopnja", ""),
    K(ZDR, 2, "Otroke v vrtcu navajamo, da ob prehladu kihajo v ______ in si pogosteje ______.", "rokav; umivajo roke", ""),
    K(ZDR, 2, "Razložite pojma dezinfekcija in sterilizacija.", "Dezinfekcija odstrani večino mikroorganizmov in prepreči njihovo razmnoževanje; sterilizacija odstrani vse mikroorganizme.", ""),
    K(IGR, 1, "Naštejte tri različne vrste lutk.", "tri od: prstne lutke, mimične lutke (rokavica, nogavica, vreča), ploske lutke na palici, marionete, telesne lutke …", ""),
    K(RAZ, 1, "Pojasnite pojem cefalokavdalna smer razvoja.", "Razvoj poteka od glave proti spodnjim okončinam.", ""),
    K(RAZ, 1, "Navedite primer proaktivne agresivnosti.", "npr. otrok prvi udari ali zmerja drugega; uniči risbo ali igračo drugega otroka", "Proaktivna agresivnost ni odziv na napad, temveč napad sam."),
]

DEL2 = [
    S("Štirimesečna Taja", [RAZ], "Taja je štirimesečna deklica. Že zmore dvigovati glavo od podlage in gledati okrog sebe. Še nekaj časa pa se ne bo mogla splaziti za žogicami.", [
        P(4, "Opišite tri mejnike v razvoju nadzora trupa in razvoju hoje.",
          "nadzor trupa, tri od: obračanje v prvih sedmih mesecih (najprej z boka na hrbet, nato s hrbta na bok); sedenje ob opori pri treh mesecih; samostojno sedenje okoli sedmega meseca …; razvoj hoje, tri od: plazenje in lazenje, stoja, hoja ob opori, samostojna hoja",
          "Šteje le pravilni vrstni red. Trije in trije 4 točke; nato po en mejnik manj ena točka manj."),
        P(1, "Pojasnite, zakaj se pravi tek pri otrocih oblikuje šele okrog četrtega leta starosti.", "Ravnotežje še ni dobro razvito, zato pri hitrem teku pogosto padejo.", ""),
    ]),
    S("Tomaž in samopodoba", [RAZ], "Tomaž bo šel naslednje leto v šolo. Kadar ga vzgojiteljica spodbudi k natančnosti pri risanju vijug in likov, postane slabe volje. Na izdelkih drugih otrok glasno išče napake.", [
        P(4, "Opišite še dva znaka negativne samopodobe pri otrocih in dva znaka pozitivne samopodobe.",
          "negativna, dva od: negativno vedenje; nenehno samopodcenjevanje; nasvete doživlja kot kritiko; pretirana skrb za mnenje vrstnikov …; pozitivna, dva od: pripravljenost za sodelovanje; deljenje z drugimi (pohval se ne boji); zadovoljstvo s seboj; želja po doseganju …",
          "Vsak znak 1 točka."),
        P(1, "Pojasnite, zakaj je pomembno, kakšno samopodobo si bodo oblikovali otroci.", "ena od: pozitivna samopodoba olajša reševanje konfliktov in upiranje negativnim pritiskom; povezana je z vztrajnostjo in frustracijsko toleranco", ""),
        P(2, "Navedite dva predloga dejavnosti, s katerima bi lahko spodbujali oblikovanje pozitivne samopodobe pri predšolskih otrocih.",
          "dva od: štafetne igre, otroka z negativno samopodobo vključimo v uspešnejšo skupino; pohvalimo izdelke; otrok je vzgojiteljičin pomočnik …", ""),
    ]),
    S("Skrb za čistočo", [ZDR, PED], "Nečistoče so tudi v vrtcu nevarne za zdravje, zato je pomembna skrb za čistočo.", [
        P(2, "Navedite in opišite tri primere, ko mora vzgojiteljica počistiti igralnico.",
          "tri od: bruhanje (grobi delci, topla voda s čistilom, razkužimo); polulana tla (obrišemo, očistimo, razkužimo); po obrokih (mize s toplo vodo, ne razkužujemo, prezračimo, pometemo brez otrok); po dejavnosti z naravnim materialom …",
          "Za tri 2 točki, za dve ali eno 1 točka."),
        P(2, "Poimenujte in opišite metodo socialnega učenja, ki naj jo uporabi vzgojiteljica, da se otroci naučijo umivanja rok.",
          "navajanje: z vztrajnim ponavljanjem in zgledom oblikujemo higienske navade, ki jih nato otrok izvaja samodejno; smo vztrajni, dosledni, potrpežljivi", "Poimenovanje in opis 2 točki."),
    ]),
    S("Raznovrstna prehrana", [ZDR, KUR], "Vzgojiteljica želi skupino petletnikov spodbuditi k uživanju čim bolj raznovrstne hrane.", [
        P(2, "Navedite, kako bi z ustrezno sestavljenim jedilnikom za kosilo zagotovili potrebno raznovrstnost hranilnih snovi.",
          "beljakovine (meso, jajca, stročnice); ogljikovi hidrati (krompir, testenine, riž); maščobe (olje, meso); vitamini (zelenjava, sadje); minerali (zelenjava, meso, mlečni izdelki); voda (juha, sadje, čaj)", "Šest ali pet skupin z živili 2 točki."),
        P(1, "Ali morajo otroci pojesti vso ponujeno hrano? Utemeljite.", "Ne, ker upoštevamo načelo omogočanja izbire in drugačnosti oz. imajo otroci različne energijske potrebe.", ""),
        P(1, "Kakšna je vloga vzgojiteljice pri poteku prehranjevanja? Navedite tri primere ustreznega ravnanja.",
          "tri od: dovolj časa in prijetno vzdušje; navajanje na vedenje pri mizi; spodbujanje samostojnosti in pospravljanja; pokušanje neznane hrane; zgled; higiena rok in prostora …", "Za tri ali dve 1 točka."),
    ]),
    S("Sprehod v jesenski gozd", [KUR, ZDR], "Vzgojiteljica v skupini triletnikov načrtuje sprehod v jesenski gozd.", [
        P(2, "Navedite štiri področja dejavnosti iz Kurikula za vrtce in jim določite primerno dejavnost za obisk jesenskega gozda.",
          "štiri od: gibanje (hoja po različnih površinah, ovire); jezik (poimenovanje rastlin, dreves); umetnost (izštevanke, zvoki narave); narava (vreme, rastline, živo in neživo); družba (pravila, opravila v gozdu); matematika (oblike, orientacija, razvrščanje) …",
          "Štiri z dejavnostjo 2 točki; sicer 1 točka."),
        P(2, "Predvidite štiri možne nevarnosti in opišite, kako bi se jim lahko izognili.",
          "štiri od: strupene gobe in plodovi, ježice kostanja, nizke veje, veje po tleh, klopi …; pot vnaprej pregledamo, otroke opozorimo, uporabimo zaščito proti klopom", "Štiri nevarnosti 1 točka, preprečevanje 1 točka."),
    ]),
    S("Počitek v kombinirani skupini", [ZDR, KUR], "V kombinirani skupini vzgojiteljica organizira počitek.", [
        P(2, "Opišite, kako naj vzgojiteljica ustrezno pripravi prostor za spanje, in utemeljite njeno ravnanje.",
          "prostor prezrači, delno zatemni, preveri temperaturo; ležalnike razporedi, da ima dostop do vsakega otroka in da je čim manj prenosa okužb; poskrbi za tišino", "Za tri 2 točki, za dve 1 točka."),
        P(2, "Navedite tri načela uresničevanja ciljev Kurikula za vrtce, ki jih mora vzgojiteljica upoštevati pri organizaciji počitka.",
          "tri od: razvojno-procesni pristop; sodelovanje s starši; omogočanje izbire in drugačnosti; spoštovanje zasebnosti in intimnosti; uravnoteženost; enake možnosti; horizontalna povezanost; sodelovanje z okoljem", "Za tri 2 točki, za dve 1 točka."),
    ]),
    S("Vzgojna moč družine", [PED], "", [
        P(5, "Navedite in opišite pet dejavnikov, ki zmanjšujejo vzgojno moč družine.",
          "pet od: odtujeni odnosi (pomanjkanje ljubezni); napačne vloge otrok (nadomestek partnerja, orožje med staršema, kopija staršev); privilegiran položaj prvorojencev ali ločevanje po spolu; neenotna, nedosledna vzgoja; nezreli starši; "
          "simbiotičen odnos (ni meje med staršem in otrokom); pretirana zaščitniškost (ne dopušča samostojnosti) …", "Vsak dejavnik z opisom 1 točka; le pet poimenovanj 1 točka."),
    ]),
    S("Sodelovanje s starši", [PED, KUR], "Sodelovanje med vrtcem in starši je pomemben vidik kakovosti predšolske vzgoje, saj veliko prispeva k dopolnjevanju družinske in institucionalne vzgoje.", [
        P(2, "Navedite pet nalog (pristojnosti), ki jih mora vzgojiteljica upoštevati pri sodelovanju z otrokovimi starši.",
          "pet od: spoštuje zasebnost, kulturo, vero, vrednote družin; varuje osebne podatke; omogoča sprotno izmenjavo informacij; obvešča na oglasni deski; pripravi roditeljske sestanke in pogovorne ure; ima strokovno avtonomijo; vabi starše k sodelovanju …", ""),
        P(2, "Navedite pet najpomembnejših pravic staršev, ki jih poudarja načelo sodelovanja s starši.",
          "pet od: postopno uvajanje; obvestilo o programih; sprotna izmenjava informacij; poglobljen razgovor; sodelovanje pri načrtovanju; po dogovoru sodelovanje pri vzgojnem delu; seznanjanje s pravicami; dostopna publikacija; obveščanje o dejavnostih …", ""),
        P(3, "Navedite in opišite dve najpogostejši formalni obliki sodelovanja vrtca s starši.",
          "roditeljski sestanek (splošne teme za vse starše skupine, vnaprej načrtovan); pogovorna (govorilna) ura (individualni pogovor s starši določenega otroka, zaupnost, iskanje rešitev)",
          "Obe z opisom 3 točke; obe in en opis ALI eno in oba opisa 2 točki; sicer 1 točka."),
    ]),
]
