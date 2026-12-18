# Vzgoja predšolskega otroka, poklicna matura, zimski rok 2021 (P213-S310-1-1). Naloge RIC, rešitve po navodilih za
# ocenjevanje P213-S310-1-3; razlage so naše.
LETO, ROK = 2021, "zimski"
DATUM = "četrtek, 3. februar 2022"
MINUT = 100
TOCKE = (30, 40)
RIC = {
    "pola": "https://www.ric.si/mma/P213-S310-1-1.pdf/2022040612531803/?m=1649242398",
    "ocenjevanje": "https://www.ric.si/mma/P213-S310-1-3.pdf/2022040612531931/?m=1649242399",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

DEL1 = [
    M(RAZ, "Asimilacija v mišljenju je", ["prilagajanje starih izkušenj novim.", "prilagajanje novih izkušenj starim.", "miselno ravnovesje.", "miselna adaptacija."], "B",
      "Pri asimilaciji novo vključimo v obstoječo shemo; pri akomodaciji shemo prilagodimo novemu."),
    M(PED, "Kako imenujemo proces, v katerem si oseba pridobiva znanje, poglede, čustva in moralna vrednotenja druge osebe tako močno, da to postane del njene lastne osebnosti?",
      ["Individualizacija.", "Identifikacija.", "Ireverzibilnost.", "Idealizacija."], "B", "Identifikacija je proces, v katerem otrok prevzame poglede, vrednote in vedenje druge osebe (npr. starša) kot del svoje osebnosti."),
    M(RAZ, "Lawrence Kohlberg je avtor teorije o", ["razvoju mišljenja.", "psihoseksualnem razvoju.", "razvoju moralnega presojanja.", "razvoju čustvovanja."], "C", "Kohlberg je razvil teorijo o razvoju moralnega presojanja (predkonvencionalna, konvencionalna, postkonvencionalna raven)."),
    M(KUR, "Otrok je dnevno v vrtcu", ["najmanj 9 ur.", "največ 9 ur.", "najmanj 8 ur.", "največ 8 ur."], "B", "Otrok je lahko v vrtcu največ 9 ur na dan."),
    M(PED, "Kako imenujemo motivacijo, kjer težnja po učenju prihaja iz otrokovega okolja?", ["Notranja motivacija.", "Negativna motivacija.", "Domača motivacija.", "Zunanja motivacija."], "D", "Zunanja motivacija izvira iz okolja (pohvala, nagrada, zahteve odraslih)."),
    M(PED, "Kako imenujemo metodo socialnega učenja, kjer otroka vnaprej seznanimo s posledicami neustreznih in ustreznih vedenj?", ["Navajanje.", "Discipliniranje.", "Kaznovanje.", "Nagrajevanje."], "B", "Pri discipliniranju otroka vnaprej seznanimo s pravili in posledicami vedenja."),
    M(ZDR, "Svetlobo v prostoru v času spanja otrok v vrtcu", ["delno zmanjšamo.", "popolnoma zmanjšamo.", "povečamo.", "ne spreminjamo."], "A", "Prostor zasenčimo, ne popolnoma zatemnimo, da vzgojiteljica vidi otroke."),
    M(KUR, "Kako se imenuje skupina otrok, v katero so vključeni otroci od dveh do štirih let starosti?", ["Mešana skupina.", "Homogena skupina.", "Heterogena skupina.", "Kombinirana skupina."], "D", "Ker skupina 2–4 let združuje otroke prvega in drugega starostnega obdobja, je to kombinirana skupina."),
    M(PED, "Za katero stopnjo socializacije je značilen močan socialni nadzor?", ["Primarno socializacijo.", "Sekundarno socializacijo.", "Terciarno socializacijo.", "Kvartarno socializacijo."], "A", "Za primarno socializacijo v družini je značilen močan socialni nadzor staršev."),
    K(RAZ, 7, "DA ali NE? (1) Graje in kazni so učinkovit ukrep za otroke, ki imajo težave v socialni integraciji. (2) Učinek teratogenega dejavnika na razvoj otroka je odvisen tudi od materinega in otrokovega genotipa. "
      "(3) Krajši program je namenjen otrokom, ki redno obiskujejo vrtec. (4) Strah pred ločitvijo se začne razvijati okrog 5. meseca starosti. (5) Zasebni vrtec ustanovi občina. "
      "(6) Odnosi, ki se vzpostavljajo v oddelku ali celotnem vrtcu, so temelj vzgojnega procesa. (7) Ob pojavu bolezni vzgojiteljica otrokom pogosto razkuži roke.",
      "(1) NE, (2) DA, (3) NE, (4) DA, (5) NE, (6) DA, (7) NE",
      "(3) Krajši program je za otroke, ki vrtca ne obiskujejo. (5) Zasebni vrtec ustanovi fizična ali pravna oseba. (7) Otrokom roke pogosteje umivamo, ne razkužujemo."),
    K(RAZ, 2, "Prva priprava na razvoj hoje je ______. Temu v razvoju do samostojne hoje sledi ______.", "plazenje; stoječi položaj", "Zaporedje: plazenje, lazenje, stoja, hoja ob opori, samostojna hoja."),
    K(ZDR, 2, "Ležalnike za spanje razporedimo tako, da vzgojiteljica ______. V času pojavljanja bolezni pa poskrbimo ______.", "lahko pride do vsakega otroka; za razmaknjene ležalnike (razmik med glavami, razpored glava – noge)", ""),
    K(RAZ, 2, "Dojenček začne okrog 6. meseca povezovati glasove v zloge in jih ponavljati, kar imenujemo ______. To je del ______ stopnje govora.", "čebljanje (bebljanje); predjezikovne", ""),
    K(KUR, 2, "Vzgojno-varstveno družino vodi ______, poteka pa na/v ______.", "vzgojiteljica ali pomočnica vzgojiteljice; njenem domu (stanovanju)", ""),
    K(PED, 1, "Komunikacijo, ki poteka predvsem z mimiko obraza, gibi rok, dlani in s celotno govorico telesa, imenujemo ______.", "neverbalna (nebesedna)", ""),
    K(RAZ, 1, "Navedite eno izmed značilnosti razvoja sluha.", "ena od: novorojenčki najraje poslušajo človeški glas; oči obračajo proti izvoru zvoka; dojenčki ločijo pesmice za igro in uspavanje; dvomesečni razlikujejo ritmične vzorce …", ""),
    K(RAZ, 1, "Opišite primer proindividualnega vedenja.", "npr. otrok ne posodi igrače, ker se bo sam igral z njo; trudi se zmagati in dobiti nagrado …", ""),
    K(ZDR, 2, "Navedite tri situacije, v katerih mora vzgojiteljica v vrtcu otroku, ki ima znano bolezen, dati zdravila.", "tri od: vročinski krči, epileptični napad, astmatični napad, anafilaktični šok …", "Le po navodilu zdravnika in dogovoru s starši."),
    K(PED, 1, "Navedite tri dejavnike, ki družini zmanjšujejo vzgojno moč.",
      "tri od: odtujeni odnosi, napačne vloge, privilegiran položaj prvorojencev, ločevanje po spolu, neenotna vzgoja, nezreli starši, simbiotičen odnos, pretirana zaščitniškost, neustrezna komunikacija …", ""),
]

DEL2 = [
    S("Raziskovanje gozda", [ZDR, IGR, PED], "Vrtec stoji tik ob gozdu in otroci pogosto preživljajo čas tako, da ga raziskujejo.", [
        P(2, "Navedite tri ukrepe, s katerimi vzgojiteljica zmanjša možnost okužb, ki jih prenašajo klopi.",
          "tri od: svetla oblačila; dolgi rokavi in hlačnice; repelenti; natančen pregled; opozorilo staršem za pregled doma; klopa čim hitreje odstranimo …", "Za tri 2, za dve 1 točka."),
        P(2, "Navedite štiri vloge odraslega s področja dejavnosti narava, ki jih lahko uresničujemo pri raziskovanju gozda.",
          "štiri od: prijetno vzdušje; izzivi in vprašanja; zgled spoštljivega ravnanja z živimi bitji; neposredno spoznavanje narave ob različnih časih in vremenu; spodbujanje opazovanja in vprašanj; spodbuja in usmerja; pohvali; povezuje področja; skrbi za varnost …", ""),
        P(2, "Poimenujte in opišite metodo vzgojno-izobraževalnega dela, ki poteka ob raziskovanju gozda.",
          "metoda opazovanja: neposredno (resnični predmeti in pojavi v naravi) ali posredno (slike, filmi); naključno ali načrtovano; ob opazovanju poteka pogovor z vprašanji, ki spodbujajo razmišljanje", "Vsak del 1 točka."),
    ]),
    S("Igrišče", [ZDR, KUR, PED], "Igrišče je prostor, ki otrokom omogoča vsestranski razvoj, vzgojiteljici pa opazovanje otrok.", [
        P(2, "S šestimi elementi predstavite varno igrišče.",
          "šest od: ograja visoka 1,2 m; zaščita pod igrali; označene stopnice; dostop do vode; brez strupenih rastlin; dovolj naravne in umetne sence; varna igrala; dnevni pregled; dovolj prostora …", "Za šest ali pet 2 točki."),
        P(2, "Navedite štiri področja dejavnosti iz Kurikula za vrtce in jim določite primerno dejavnost za čas bivanja na prostem.",
          "štiri od: gibanje (igre z žogo, tek, igrala); jezik (poimenovanje igral, izštevanke); umetnost (risanje s kredami); narava (igra s senco, vreme); družba (igre s pravili); matematika (merjenje s koraki, oblike, orientacija) …",
          "Štiri z dejavnostjo 2 točki; tri z dejavnostjo ALI štiri brez 1 točka."),
        P(2, "Opišite tri značilnosti namernega, načrtnega opazovanja otrok.",
          "tri od: posebna pozornost vzgojitelja; usmerjeno k posamezniku ali skupini; vnaprej načrtovano (kaj, koga, kje, kdaj, kako, zakaj); večja objektivnost; jasen cilj; v dogajanje lahko posegamo ali ne …", "Za tri 2, za dve 1 točka."),
    ]),
    S("Brin v novem vrtcu", [PED, RAZ], "Petletni Brin je pred mesecem zamenjal vrtec. Ne uspe vzpostaviti komunikacije z otroki, težko se vključuje v igro, veliko joka in kliče mamo.", [
        P(2, "S tremi opisi pojasnite, kako naj vzgojiteljica pomaga otroku pri uvajanju v novo skupino.",
          "tri od: zagotovi občutek varnosti (nasmeh, dotik, ustaljen red); ob sprejemu pokaže veselje, ga stisne k sebi; ga večkrat pokliče po imenu, mu nameni več časa; priskoči na pomoč pri navezovanju stikov; omogoči veselje, potrditev, priznanje …",
          "Za tri 2, za dve 1 točka."),
        P(3, "Navedite šest najpomembnejših pravic staršev, ki jih poudarja načelo sodelovanja s starši.",
          "postopno uvajanje; obvestilo o programih; sprotna izmenjava informacij; poglobljen razgovor o otroku; sodelovanje pri načrtovanju; po dogovoru sodelovanje pri vzgojnem delu; seznanjanje s pravicami in odgovornostmi", "Za šest 3, za pet ali štiri 2, za tri 1."),
    ]),
    S("Sankanje štiriletnikov", [ZDR, RAZ], "Po malici se štiriletniki odpravijo sankat na igrišče. Trije otroci se ne znajo sami obleči in obuti, zato čakajo vzgojiteljico.", [
        P(2, "Navedite po dve značilnosti ustreznih oblačil in ustrezne obutve za igro na snegu.", "oblačila: topla, nepremočljiva, zaščita pred vetrom; obutev: nedrseč podplat, nepremočljiva, toplotno izolirana", "Vsak par 1 točka."),
        P(3, "Katera vrsta gibov je pomembna za samostojno oblačenje? Ponazorite jo z dvema primeroma.",
          "fina motorika (drobni gibi); dva od: držanje pisala, zapenjanje gumbov in zadrge, zavezovanje vezalk, nizanje perlic, oblikovanje gline …", "Poimenovanje 1, primera 2 točki."),
    ]),
    S("Anže govori sam s seboj", [RAZ, IGR], "Anže rad sestavlja kocke in pri tem polglasno govori, čeprav nima sogovornika: »Tole tukaj paše … aha … no, potem bom pa tako … o, ne, še enkrat …«", [
        P(3, "Kako imenujemo govor, ponazorjen v opisanem primeru? Navedite dve značilnosti tega govora.",
          "zasebni govor; dve od: ni namenjen poslušalcu; pogost je v zgodnjem in srednjem otroštvu; predstavlja do polovico govora …", "Poimenovanje 1, značilnosti 2 točki."),
        P(2, "S tremi primeri navedite prednosti igre otroka.",
          "tri od: otrok se umiri in sprosti; je ustvarjalen in aktiven; utrjuje in preizkuša znanje in spretnosti; razvija higienske in kulturne navade; prevladuje notranja motivacija …", "Za tri 2, za dve 1 točka."),
        P(1, "Naštejte štiri značilnosti varne igrače.", "štiri od: brez ostrih robov, ni lomljiva, ustrezni materiali in barve, brez dolgih vrvic, dovolj velika za starost …", ""),
    ]),
    S("Razrezano sadje", [RAZ, ZDR], "Za malico so otroci dobili sadje, ki ga vzgojiteljica razreže na polovice in četrtine.", [
        P(2, "Predšolski otroci imajo težavo z razumevanjem, da je pol jabolka enako dvema četrtinama. Katera značilnost mišljenja jim preprečuje to razumevanje? Navedite še dve značilnosti mišljenja predšolskega otroka.",
          "(ne)ohranjanje količine (konzervacija); dve od: nepovratnost, finalizem, artificializem, centracija, animizem, predpojmi, egocentrizem …", "Za tri 2, za dve 1 točka."),
        P(1, "Napišite dve priporočili, kako naj poteka hranjenje v vrtcu.",
          "dve od: umirjeno, brez hitenja in čakanja; dopušča izbiro in samopostrežbo; brez tekmovanja in primerjanja; upošteva navade družin; hrane si ne izmenjujejo …", ""),
        P(1, "Utemeljite, ali je treba umivati tudi banane in mandarine.", "Je, ker bi sicer snovi z lupine (škropiva, voski) prenesli na del sadeža, ki ga pojemo.", ""),
    ]),
    S("Matej ne govori slovensko", [PED, RAZ], "V skupini štiriletnikov so otroci začeli Mateja, ki se je preselil iz druge države, spraševati, zakaj ne govori slovensko.", [
        P(1, "Oblikujte predlog, s katerim bo vzgojiteljica otrokom pojasnila raznolikost kultur in jezikov.",
          "npr. vpraša, kam hodijo na počitnice in ali so tam razumeli ljudi; ali ima kdo sorodnike v drugi državi; ali so na športnih tekmah opazili, da tekmovalci govorijo različne jezike …", ""),
        P(3, "Opišite tri značilnosti medvrstniških odnosov v predšolskem času.",
          "tri od: vrstniki vplivajo na družabnost (otroci iz vrtca so bolj družabni); s starostjo narašča število konfliktov; izboljšuje se reševanje konfliktov; okoli 4. leta izraz najboljši prijatelj; več druženja z vrstniki istega spola …", ""),
    ]),
    S("Vesna pomaga, Tine se igra", [PED, KUR], "Šestletna Vesna mora mami vsak dan pomagati pri gospodinjskih opravilih, njen štiriletni brat Tine pa se lahko ves dan igra. Mati to utemeljuje s tem, da je še majhen fantek.", [
        P(2, "S tremi primeri pojasnite dejavnike, ki v opisanem primeru družini zmanjšujejo vzgojno moč.",
          "privilegiran položaj ali ločevanje po spolu; neenotna vzgoja (različni prijemi za vsakega otroka); napačno dodeljene vloge (Vesna kot nadomestilo starša) …", "Za tri 2, za dve 1 točka."),
        P(2, "Zapišite tri načela uresničevanja ciljev Kurikula za vrtce, ki vključujejo/upoštevajo tudi starše otrok.",
          "tri od: multikulturalizem; sodelovanje s starši; omogočanje izbire in drugačnosti; spoštovanje zasebnosti in intimnosti; vertikalna povezanost …", "Za tri 2, za dve 1 točka."),
    ]),
]
