# Vzgoja predšolskega otroka, poklicna matura, zimski rok 2018 (P183-S310-1-1 in 1-2, 4. februar 2019). Naloge RIC, rešitve po
# navodilih za ocenjevanje P183-S310-1-3; razlage so naše. Do leta 2019 je izpit imel dve izpitni poli. Izbire A, B, C, Č so tu A–D.
LETO, ROK = 2018, "zimski"
DATUM = "ponedeljek, 4. februar 2019"
MINUT = (30, 60)
TOCKE = (30, 40)
RIC = {
    "pola1": "https://www.ric.si/mma/p183-s310-1-1/2019041007521547/?m=1554875535",
    "pola2": "https://www.ric.si/mma/p183-s310-1-2/2019041007521642/?m=1554875536",
    "ocenjevanje": "https://www.ric.si/mma/p183-s310-1-3/2019041007521703/?m=1554875537",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

POLA1 = [
    M(PED, "Zapisovanje kritičnih dogodkov je raziskovalna tehnika,", ["pri kateri natančno zapisujemo potek dejavnosti pri pojavu pomembnega vedenja.", "pri kateri otrokovi starši dnevno zapisujejo svoja opažanja.", "pri kateri na seznamu postavk označujemo vedenja, ki jih otrok izraža.", "pri kateri vzgojitelj tekom leta zbira otrokove izdelke."], "A",
      "C je ocenjevalna lestvica oz. seznam, D je portfolijo."),
    M(PED, "Kaj so otrokove pravice?", ["Pravice otrok od rojstva do vstopa v poklic.", "Pravice otrok od rojstva do vstopa v vrtec.", "Pravice otrok od rojstva do polnoletnosti.", "Pravice otrok od rojstva do vstopa v šolo."], "C",
      "Konvencija o otrokovih pravicah: otrok je vsak, mlajši od 18 let."),
    M(PED, "Otrokom starši in vzgojitelji postavljajo dve vrsti meja:", ["mehke meje in meje, ki so neosebne.", "mehke meje in meje, ki so osebne in svojske.", "trdne meje in meje, ki so osebne in svojske.", "trdne meje in meje, ki so neosebne."], "C",
      "Trdne meje veljajo za vse (varnost, zdravje), osebne izražajo vrednote posameznega odraslega."),
    M(PED, "Za katero vrsto priprave gre, če se vzgojiteljica odloča o tem, kaj bo posredovala otrokom?", ["Psihološko pripravo.", "Tehnično pripravo.", "Metodično pripravo.", "Vsebinsko pripravo."], "D",
      "Kaj = vsebinska priprava; kako = metodična."),
    M(ZDR, "Z Apgarjevo lestvico ocenimo", ["novorojenčkovo telesno maso ob rojstvu.", "novorojenčkovo pripravljenost za govorni razvoj.", "novorojenčkovo psihofizično stanje takoj po rojstvu.", "novorojenčkov potencial za miselni razvoj."], "C",
      "Ocenjuje srčni utrip, dihanje, mišični tonus, odzivnost in barvo kože (0–10 točk)."),
    M(PED, "Kako imenujemo metodo socialnega učenja, kjer otroka vnaprej seznanimo s posledicami neustreznih in ustreznih vedenj?", ["Socializiranje.", "Discipliniranje.", "Kaznovanje.", "Nagrajevanje."], "B", "Pri discipliniranju otroka vnaprej seznanimo s pravili ter s posledicami ustreznega in neustreznega vedenja."),
    M(KUR, "Kdaj je bil sprejet Kurikulum za vrtce?", ["1980.", "1989.", "1991.", "1999."], "D", "1989 je bila sprejeta Konvencija o otrokovih pravicah."),
    M(RAZ, "Kako imenujemo obdobja, ki so najprimernejša za učenje in v katerih otrok pokaže največ sposobnosti?", ["Kritična obdobja.", "Individualna obdobja.", "Interakcijska obdobja.", "Miselna obdobja."], "A", "Kritična (občutljiva) obdobja so najugodnejša za učenje določenih spretnosti."),
    M(ZDR, "Za žejo otrokom ponudimo:", ["100 % sadni sok.", "vodo ali nesladkan čaj.", "vodo z okusom.", "vedno vodo iz plastenke."], "B",
      "Sokovi in vode z okusom vsebujejo sladkor."),
    K(PED, 7, "DA ali NE? (1) Pomočnica vzgojiteljice lahko vodi poldnevni program. (2) Izražanje strahu lahko pri novorojenčku zaznamo že v prvih dneh po rojstvu. "
      "(3) Vzgoja je neprekinjen proces oblikovanja in razvijanja posameznika. (4) Ležalniki otrok v vrtcu morajo biti označeni. "
      "(5) V kombiniranem oddelku je najmanj sedem otrok prvega starostnega obdobja. (6) Prosocialno vedenje je vsako prostovoljno vedenje, ki je namenjeno nudenju pomoči drugim. "
      "(7) Otroci osebam, na katere so navezani, slabo zaupajo.",
      "(1) NE, (2) NE, (3) DA, (4) DA, (5) NE, (6) DA, (7) NE",
      "(1) program vodi vzgojitelj. (2) strah se kot čustvo pojavi pozneje (okrog 6.–8. meseca, strah pred tujci). "
      "(5) normativ ne predpisuje najmanj sedmih otrok prvega obdobja. (7) navezanost temelji prav na zaupanju."),
    K(RAZ, 2, "Otroci imajo že ob rojstvu razvit ___ spomin, kar jim tudi omogoča učenje. Učijo se predvsem prek mehanizmov ___ pogojevanja in posnemanja.",
      "kratkoročni (ali dolgoročni); klasičnega (ali instrumentalnega)", ""),
    K(RAZ, 1, "Če je ___ ali sposobnost za premagovanje ovir nizka, se otrok v življenju ne bo sposoben spopasti z različnimi ovirami.",
      "frustracijska toleranca", ""),
    K(KUR, 2, "Javni vrtec, ki ga ustanovi ___, lahko izvaja naslednje programe: ___, ___, ___ in ___.",
      "občina; dnevni, poldnevni, krajši program in vzgojnovarstvena družina", "Vrstni red programov ni pomemben."),
    K(ZDR, 2, "Uši ne letajo in skačejo, pač pa ___, zato je pomembno, da otroci v času okužbe z ušmi ne ___.",
      "hodijo (lezejo); stikajo glav (ne uporabljajo istih pokrival, ne menjavajo ležalnikov ...)",
      "Uši se prenašajo z neposrednim stikom las ali prek glavnikov, kap in posteljnine."),
    K(RAZ, 2, "___ govor pomeni, da so otroci sposobni govor prilagajati poslušalcem, medtem ko glasno govorjenje s samim seboj imenujemo ___ govor.",
      "Socialni; egocentrični (zasebni)", "Pojma Piageta in Vigotskega."),
    K(RAZ, 1, "Kaj je značilno za krizo identitete?",
      "Značilna je za adolescenco (duhovna puberteta): mladi se sprašujejo o sebi, svojih željah, potrebah in smislu življenja.",
      "Erikson: identiteta proti zmedi vlog."),
    K(KUR, 1, "Opišite tehniko skupnega branja.", "Starši ali vzgojiteljica in otroci skupaj prebirajo slikanice in se o zgodbi pogovarjajo.", ""),
    K(ZDR, 2, "Naštejte štiri predmete oz. snovi, ki sodijo med nevarne odpadke in jih lahko najdete v igralnici.",
      "Štiri od: baterije, akrilne barve, olje, belilo, lepila, čistila, razkužila ...", ""),
    K(RAZ, 1, "Pojasnite pojem pasivna pozornost.",
      "Naravno dana (nehotena) pozornost, ki jo pritegnejo zanimivi, barviti, glasni, premikajoči se dražljaji.", ""),
]

POLA2 = [
    S("Maša z vnetimi očmi", [ZDR, PED], "Ob jutranjem sprejemu vzgojiteljica opazi, da ima enoletna Maša vnete oči. Materi razloži, da Maše ne more sprejeti v vrtec.", [
        P(1, "Ovrednotite vzgojiteljičino ravnanje.", "Ravnala je pravilno, ker je vnetje oči (konjunktivitis) nalezljiva bolezen.", ""),
        P(2, "Navedite tri simptome vnetja oči in opišite potek prenosa bolezni na ostale otroke.",
          "Simptomi (tri od): rdeče oči, solzenje, gnojni izcedek, srbenje. Prenos: otrok si z roko pomane oči in prime igračo, drug otrok igračo vzame in jo nese v usta ali si pomane oči.",
          "Trije simptomi 1 točka, pravilen opis prenosa 1 točka."),
        P(2, "Opišite tri ključne naloge vzgojiteljice ob jutranjem prihodu otrok v vrtec.",
          "Tri od: pripravi sredstva (mehke igrače, knjige, kocke); prijazno sprejme starše in vsakega otroka (očesni stik, ime, dotik); pozorno opazuje otroke in se posveti tistim, ki se težko vključijo; "
          "ponudi možnost počitka ali umika v zasebnost.",
          "Tri 2 točki, dve 1."),
    ]),
    S("Počitek malčkov", [ZDR, KUR], "Otroci v skupini ena do dve leti se odpravljajo k počitku.", [
        P(2, "Opišite, kako bi ustrezno poskrbeli za intimno higieno malčkov.",
          "Previjemo jih: otroka položimo na čisto previjalno mizo, odvijemo plenico in z njo očistimo večje nečistoče, intimne predele očistimo z vlažno krpo od spredaj navzad "
          "(od spolovila proti zadnjični odprtini), osušimo, po potrebi namažemo s kremo in namestimo novo plenico (za prst do dva prostora).",
          "Opisan potek 2 točki, samo navedba previjanja 1."),
        P(1, "Kako naj vzgojiteljica poskrbi za lastno higieno ob previjanju?",
          "Pred previjanjem si umije roke (lahko uporabi rokavice za enkratno uporabo), po previjanju odvrže rokavice, si roke razkuži oz. umije.", ""),
        P(2, "Navedite in s primerom utemeljite dve načeli uresničevanja ciljev Kurikula za vrtce, ki ju mora vzgojiteljica upoštevati pri organizaciji počitka.",
          "Dve od: načelo izbire in drugačnosti (otrok izbere, ali bo spal); sodelovanje s starši (dogovor o ravnanju); zasebnost in intimnost (otroku, ki ne spi, omogočimo tiho individualno zaposlitev).",
          "Dve načeli z utemeljitvama 2 točki, dve z eno utemeljitvijo 1."),
    ]),
    S("Jerneja in temperament", [RAZ], "Triletna Jerneja je šele letos prišla v vrtec, prej je bila pri babici. S težavo pridobiva prijatelje, moti jo glasnost otrok pri igri. "
      "Kadar skupino prevzame druga vzgojiteljica, je ves čas slabo razpoložena.", [
        P(3, "Poimenujte dve dimenziji temperamenta, ki sta opisani v primeru, in izpišite besedilo, ki se nanaša na posamezno dimenzijo temperamenta.",
          "Dve od: približevanje/umik (»s težavo pridobiva prijatelje«); prag odzivnosti (»moti jo glasnost otrok«); prilagodljivost (»kadar skupino prevzame druga vzgojiteljica, je slabo razpoložena«).",
          "Dve dimenziji z besedilom 3 točke; dve imeni in en opis ali eno ime in dva opisa 2; ostalo 1."),
        P(2, "Poimenujte in opišite dejavnik razvoja, ki najbolj vpliva na temperament.",
          "Dednost: lastnosti, ki se prek genov prenesejo s staršev na potomce.", "Temperament je biološko pogojen in viden že ob rojstvu."),
    ]),
    S("Tine in naloge v reviji", [RAZ], "Petletni Tine je z očetom reševal naloge. Brez težav je ločil, kateri predmet ne sodi med narisane. Težave je imel z nadaljevanjem niza oblik; "
      "ko mu je oče pomagal pri prvem primeru, je nalogo samostojno nadaljeval.", [
        P(3, "V primeru je ponazorjeno »območje bližnjega razvoja«. Opredelite ta pojem in poimenujte avtorja, ki ga je tako poimenoval.",
          "Razlika med tem, kar otrok zmore rešiti samostojno, in tem, kar reši s pomočjo odraslega ali spretnejšega vrstnika. Avtor: Vigotski.", ""),
        P(4, "Na kateri stopnji razvoja mišljenja po Piagetovi teoriji se nahaja Tine? Navedite in opišite tri značilnosti te stopnje.",
          "Predoperativna stopnja. Tri od: odsotnost logičnega mišljenja; ni konzervacije; ireverzibilnost; egocentrizem; predpojmi; animizem; finalizem; centracija; realizem; artificializem; "
          "klasifikacija le po enem kriteriju; nepopolna seriacija.",
          "1 točka za stopnjo; tri značilnosti z opisom 3, dve z opisom 2, ena 1."),
    ]),
    S("Obisk kmetije", [KUR, ZDR], "Skupina štiri- do petletnikov se odpravlja na bližnjo kmetijo, kjer si bodo ogledali domače živali in opravila.", [
        P(2, "Navedite štiri predloge, kaj bi storili že v fazi načrtovanja za varen ogled kmetije.",
          "Štiri od: ogled poti; ogled kmetije s poudarkom na nevarnih predelih; pogovor z lastnikom; obvestilo staršem (oblačila, obutev); pogovor z otroki o ravnanju z živalmi in vedenju.", ""),
        P(2, "Navedite štiri področja dejavnosti iz Kurikula za vrtce in jim določite primerno dejavnost za obisk kmetije.",
          "Štiri od: gibanje (hoja po različnih površinah, ponazarjanje živali); jezik (poimenovanje živali, strojev); umetnost (posnemanje zvokov, fotografiranje); narava (primerjanje živali in mladičev); "
          "družba (spoznavanje poklica kmeta, pravila vedenja); matematika (štetje živali, oblike, barve).",
          "Štiri z dejavnostjo 2 točki; tri z dejavnostjo ali štiri brez 1."),
    ]),
    S("Evalvacija", [PED], "Evalvacija je pomemben del vzgojno-izobraževalnega dela.", [
        P(2, "Navedite pet elementov, ki jih preverjamo z evalvacijo.",
          "Pet od: uresničevanje ciljev; izbira sredstev; odzivi otrok (interes, motivacija); napredek otrok; ustreznost dejavnosti zmožnostim otrok; časovni obseg; kaj nam je in kaj ni uspelo (vzroki); kaj izboljšati, opustiti, ohraniti.",
          "Pet ali štiri 2 točki."),
        P(2, "Navedite dve možnosti, kjer upoštevamo ugotovitve evalvacije.",
          "Dve od: pri načrtovanju nadaljnjih dejavnosti; pri nadgradnji dejavnosti; pri načrtovanju za celoten oddelek, za skupine otrok ali za posamezne otroke.", ""),
    ]),
    S("Izdelovanje okraskov", [PED, KUR], "Otroci bodo iz različnih materialov (volna, blago, karton ...) samostojno izdelovali okraske za igralnico.", [
        P(2, "Katero učno metodo bo uporabila vzgojiteljica? Utemeljite, katera učna oblika je za to dejavnost najprimernejša.",
          "Metoda praktičnega dela. Oblika: individualna (otrok sam izdeluje okraske, npr. izrezuje snežinke) ali skupinska (za zahtevnejše okraske z več koraki, npr. snežak na vrvici).", ""),
        P(2, "Katere so tri osnovne naloge vzgojitelja pred pričetkom izdelovanja okraskov?",
          "Tri od: seznani otroke z lastnostmi materialov; izbere ustrezna sredstva (škarje, lepilo); prikaže postopek; poskrbi za varnost.", "Tri 2 točki, dve 1."),
    ]),
    S("Peter in Ana", [PED], "Peter in sestra Ana ne hodita v vrtec. Ko sta starša v službi, sta z dedkom in babico, ki živita v isti hiši. Popoldne vseh šest članov družine pogosto preživlja čas skupaj.", [
        P(1, "Kako imenujemo opisano obliko družine?", "Razširjena družina.", "Tri generacije pod isto streho."),
        P(2, "Poimenujte in opišite stopnjo socializacije, ki poteka pri Petru in Ani.",
          "Primarna socializacija: prvotno vključevanje otroka v družbo od rojstva do vstopa v šolo, v primarnih intimnih skupinah (družini); temelji na ljubezni staršev, nastanejo prve slike sveta.",
          "Ime in opis 2 točki, eno od tega 1."),
        P(3, "Poimenujte in opišite tri temeljne naloge družine.",
          "Biološka (reprodukcija, krvno sorodstvo); ekonomska (zagotavlja materialne razmere: hrana, obleka, toplota); socialno-psihološka in duhovna (socializacija in individualizacija, prenos tradicije, kulture in norm).",
          "Tri z opisom 3 točke; dve z opisom ali tri z dvema opisoma 2; ena z opisom ali dve z enim 1."),
    ]),
]
