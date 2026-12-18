# Vzgoja predšolskega otroka, poklicna matura, jesenski rok 2018 (P182-S310-1-1 in 1-2, 31. avgust 2018). Naloge RIC, rešitve po
# navodilih za ocenjevanje P182-S310-1-3; razlage so naše. Do leta 2019 je izpit imel dve izpitni poli. Izbire A, B, C, Č so tu A–D.
LETO, ROK = 2018, "jesenski"
DATUM = "petek, 31. avgust 2018"
MINUT = (30, 60)
TOCKE = (30, 40)
RIC = {
    "pola1": "https://www.ric.si/mma/p182-s310-1-1/2019041007514697/?m=1554875506",
    "pola2": "https://www.ric.si/mma/p182-s310-1-2/2019041007514712/?m=1554875507",
    "ocenjevanje": "https://www.ric.si/mma/p182-s310-1-3/2019041007514886/?m=1554875508",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

POLA1 = [
    M(ZDR, "Koliko tekočine mora dnevno popiti predšolski otrok?", ["Odvisno od starosti.", "1,5 litra.", "Odvisno od teže, aktivnosti, letnega časa ...", "Odvisno od telesne temperature."], "C",
      "Potreba po tekočini ni fiksna; poleti in ob gibanju otrok potrebuje več."),
    M(RAZ, "Za predoperativno stopnjo mišljenja je značilno", ["konkretno logično mišljenje.", "formalno logično mišljenje.", "odsotnost logičnega mišljenja.", "miselna povratnost."], "C",
      "Miselna povratnost (reverzibilnost) se pojavi šele v konkretnologičnem obdobju."),
    M(PED, "S katero metodo socialnega učenja usmerjamo otroke, da na najboljši možen način opravijo, kar zmorejo?", ["Z metodo spodbujanja.", "Z metodo seznanjanja.", "Z metodo preprečevanja.", "Z metodo prepričevanja."], "A", "Z metodo spodbujanja usmerjamo otroka, da po svojih zmožnostih kar najbolje opravi nalogo."),
    M(KUR, "Pravno formalni okvir za delovanje vrtca", ["so zakoni in pravilniki.", "je Kurikulum za vrtce.", "je Bela knjiga o vzgoji in izobraževanju.", "je Kodeks etičnega ravnanja v vrtcih."], "A",
      "Kurikulum je strokovna (vsebinska) podlaga, pravni okvir pa so zakoni in pravilniki."),
    M(KUR, "V homogenem oddelku prvega starostnega obdobja sta strokovni delavki dnevno skupaj najmanj", ["9 ur.", "6 ur.", "5 ur.", "4 ure."], "B",
      "V prvem starostnem obdobju 6 ur, v drugem 4 ure (prim. spomladanski rok 2019)."),
    M(PED, "Katero didaktično načelo spoštuje in upošteva individualne razlike in posebnosti posameznika?", ["Načelo enotnosti vzgojnih vplivov.", "Načelo individualizacije in socializacije.", "Načelo sistematičnosti.", "Načelo interesa in aktivnosti."], "B", "Načelo individualizacije in socializacije upošteva razlike med otroki in hkrati spodbuja vključevanje v skupino."),
    M(RAZ, "Ritmičnost je dimenzija otrokovega temperamenta, ki označuje", ["začetni odziv na nov dražljaj.", "količino gibanja, razmerje med dejavnimi in nedejavnimi obdobji.", "lahkoto, s katero nepomemben dražljaj zmoti trenutno dejavnost.", "rednost v bioloških funkcijah."], "D",
      "A je približevanje/umik, B raven aktivnosti, C motljivost."),
    M(KUR, "Ustanovitelj javnega vrtca je:", ["država.", "mesto.", "občina.", "posameznik."], "C", "Ustanovitelj javnega vrtca je občina."),
    M(PED, "Pedagogika je", ["proces, ki se ukvarja z raziskovanjem vzgoje.", "znanost, ki se ukvarja z raziskovanjem vzgoje in izobraževanja.", "znanost, ki se ukvarja z raziskovanjem izobraževanja.", "znanost, ki se ukvarja z raziskovanjem pouka."], "B",
      "Pouk raziskuje didaktika, ki je del pedagogike."),
    K(PED, 7, "DA ali NE? (1) Separacijska anksioznost otroka spremlja od prvega meseca starosti do vstopa v vrtec. (2) Vzgojiteljica v stikih s starši spoštuje njihovo zasebnost. "
      "(3) Vzgojiteljica je odgovorna za umivanje zob otrok v vrtcu. (4) Otrok je dnevno v vrtcu najmanj 9 ur. (5) Gnetljivost je lastnost živčnega sistema odraslega. "
      "(6) Otrokove pravice so pravice otrok in mladostnikov od rojstva do vstopa v poklic. (7) Instrumentalna agresivnost pomeni uporabo moči za nadvladovanje druge osebe.",
      "(1) NE, (2) DA, (3) NE, (4) NE, (5) NE, (6) NE, (7) NE",
      "(1) se pojavi okrog 6.–8. meseca. (4) največ 9 ur. (5) gnetljivost (plastičnost) je značilna za otrokov živčni sistem. (6) do 18. leta. "
      "(7) instrumentalna agresivnost je sredstvo za dosego cilja (npr. igrače); nadvladovanje druge osebe opisuje sovražno agresivnost. "
      "(3) po ključu RIC NE."),
    K(KUR, 2, "Področja dejavnosti v vrtcu so: ___, ___, ___, ___, ___ in ___.",
      "gibanje, jezik, umetnost, družba, narava, matematika", "Šest ali pet pravilnih 2 točki; vrstni red ni pomemben."),
    K(RAZ, 2, "Novorojenčkova občutljivost za bolečino se v prvih dneh po rojstvu hitro ___. Tip pa ima tudi izjemen pomen pri ___ okolja v obdobju dojenčka in malčka.",
      "povečuje; raziskovanju (zaznavanju, orientaciji v okolju)", ""),
    K(PED, 1, "Za ___ model moralne vzgoje so značilna tradicionalna pravila in norme, o katerih se ne razpravlja.", "kulturno-transmisijski", ""),
    K(RAZ, 2, "Pri treh ali štirih letih otrok že kaže interes za črke, riše znake, podobne črkam, kar imenujemo ___. Pri ___ letih že uporablja prave črke in jih skuša uskladiti z glasovi.",
      "porajajoča se pismenost; petih (5)", ""),
    K(ZDR, 2, "Sončni žarki koristijo otrokom, saj pospešujejo tvorbo ___ in vplivajo na ___.",
      "vitamina D (ali melanina, kožnega pigmenta); boljše razpoloženje", "Vitamin D je potreben za zdrave kosti."),
    K(PED, 1, "Naštejte tri poglavitne naloge pouka.", "Materialna, funkcionalna in vzgojna naloga.",
      "Materialna = znanje, funkcionalna = razvoj sposobnosti, vzgojna = osebnostne lastnosti in vrednote."),
    K(RAZ, 1, "Pojasnite, zakaj imajo teratogeni dejavniki največji vpliv na razvoj zarodka v embrionalnem obdobju predrojstvenega razvoja.",
      "Ker se takrat začnejo razvijati pomembne telesne strukture: glava, nevralna cev (osrednje živčevje), srce, zasnove rok in nog.",
      "Embrionalno obdobje traja od 2. do 8. tedna nosečnosti."),
    K(RAZ, 1, "Opišite eno od možnih posledic odloženega razvoja govora.",
      "Ena od: otrok je težje sprejet kot partner v igri; zaostanek pri branju; drugi ga ocenjujejo kot manj sposobnega in otrok se začne vesti v skladu s tem.", ""),
    K(ZDR, 2, "S štirimi parametri opišite ustrezno pripravljen prostor za spanje otrok v vrtcu.",
      "Štiri od: čist, prezračen, zatemnjen, primerno tih, ustrezno razporejeni ležalniki.", ""),
]

POLA2 = [
    S("Zelenjava ostaja na krožnikih", [ZDR, KUR], "Vzgojiteljica opaža, da kljub spodbujanju zelenjava ostaja na krožnikih otrok. Razmišlja o drugačni organizaciji malice.", [
        P(2, "Predstavite dve možnosti, kako bi lahko izpeljala malico, tako da bi otroci pojedli več zelenjave.",
          "Dve od: zelenjavo izreže v zanimive oblike (rožice, zvezdice); pripravi krožnik v obliki obraza ali stonoge; pripravi pisan krožnik (korenje, paradižnik, paprika); z otroki pripravi sadno-zelenjavni napitek.",
          "Otroci rajši jedo, kar je privlačno ali kar so pripravili sami."),
        P(3, "Navedite pet področij dejavnosti iz Kurikula za vrtce in jim določite primerno dejavnost za pripravo malice.",
          "Pet od: gibanje (rezanje, fina motorika); jezik (poimenovanje in opis zelenjave); umetnost (oblikovanje krožnikov); narava (vrste sadja in zelenjave, pomen v prehrani); "
          "družba (sodelovanje, pravila vedenja); matematika (oblike, štetje, barve, velikosti).",
          "Pet z dejavnostjo 3 točke, štiri 2, tri ali pet brez dejavnosti 1."),
    ]),
    S("Trimesečni Anej", [RAZ], "Anej je dopolnil tri mesece. Ko ga mama položi na odejo na tla, že dviguje težko glavo in se ozira naokoli.", [
        P(1, "Kako imenujemo telesni položaj, ki je opisan v primeru?", "Pasenje kravic (dojenček leži na trebuhu in dviguje glavo).", ""),
        P(3, "Predvidite, kako bo potekal Anejev telesni razvoj velikih (grobih) gibov do razvoja hoje.",
          "Sedenje ob opori (3 meseci) → samostojno sedenje (6–7 mesecev) → plazenje, lazenje (od 6 mesecev) → stoja (8–10 mesecev) → hoja ob opori (8–12 mesecev) → samostojna hoja (9–13 mesecev).",
          "Šest ali pet korakov v pravilnem zaporedju 3 točke, štiri ali trije 2, dva 1; starosti niso obvezne."),
        P(3, "Navedite tri vzroke za motnje v telesnem in gibalnem razvoju.",
          "Tri od: prepogosto doživljanje strahu, stres, pretirano ukvarjanje s športom, slabši razvoj mišljenja, (ne)zorenje možganskih centrov, slaba telesna kondicija, nepravilen telesni razvoj.", ""),
    ]),
    S("Tanja in rojstni dan", [RAZ], "Štiriletna Tanja bo čez teden dni stara pet let. Mamo sprašuje, kdaj bo imela rojstni dan. Mama odgovori: »Kar kmalu.« Tanja pokaže tri prste: »A toliko?« Mama: »Še malo več.«", [
        P(3, "Opišite tri značilnosti razvoja pojma časa.",
          "Tri od: pojem časa oblikujejo glede na zaporedje in trajanje dogodkov; krajše intervale razumejo prej kot daljše; dele dneva prej kot dneve v tednu; pojem včeraj prej kot jutri; "
          "štiriletniki ne ločijo dogodkov čez nekaj dni od tistih čez nekaj mesecev.", ""),
        P(2, "Oblikujte dva predloga, kako bi mama Tanji pomagala razumeti, koliko časa je še do njenega rojstnega dne.",
          "Dva od: narišeta sedem zvezdic in vsak dan ob istem času pobarvata eno; štejeta, kolikokrat mora še spat ali v vrtec; naštejeta rutinske dogodke do rojstnega dne (plesne urice, obisk babice ...).",
          "Abstraktni čas povežemo s konkretnimi, štetnimi dogodki."),
    ]),
    S("Načelo izbire in drugačnosti", [KUR], "Na izvedbeni ravni kurikula upoštevamo otrokove pravice in načela uresničevanja ciljev kurikula; nujen je preplet področij dejavnosti in dnevne rutine.", [
        P(2, "Z dvema primeroma razložite, kako uresničujemo načelo omogočanja izbire in drugačnosti na področju organizacije vsakodnevnih dejavnosti (dnevne rutine).",
          "Dva od: otrok izbere način počitka; odloča o količini hrane; lahko zavrne hrano, ki je ne mara; se umakne v zasebnost; pri spontani igri izbere, kaj in s kom se bo igral.", ""),
        P(2, "Z dvema primeroma razložite, kako uresničujemo to načelo na področju vodenih dejavnosti.",
          "Dva od: izbira med različnimi usmerjenimi dejavnostmi v manjših skupinah; možnost poglobitve na področju posebnega zanimanja (npr. ob petju pleše) in dodatna podpora, kjer mu ne gre; "
          "izbira dejavnosti in individualni pristop (drugačne igrače, sredstva, neposredna podpora vzgojiteljice).", ""),
    ]),
    S("Škrlatinka", [ZDR, PED], "Lane že tri dni ni v vrtec. Njena mama sporoči, da ima škrlatinko.", [
        P(2, "Navedite štiri simptome, po katerih lahko to bolezen vzgojiteljica prepozna pri ostalih otrocih.",
          "Štiri od: škrlaten (malinast) jezik z belo oblogo, bolečine v grlu, povišana temperatura, glavobol, utrujenost, zavračanje hrane in pijače.",
          "Značilen je tudi drobnopičast izpuščaj."),
        P(2, "Utemeljite štiri ustrezne ukrepe, s katerimi bi vzgojiteljica zmanjšala možnost širjenja te bolezni.",
          "Štiri od: pogostejše temeljito umivanje rok (prenos prek rok); pogostejše zračenje (manj bakterij v zraku); higiena kihanja (kapljični prenos); čiščenje kljuk; "
          "opustimo umivanje zob (manj kapljičnega širjenja); ležalnike razmaknemo; otroke med spanjem uredimo glava-noge.",
          "Štirje 2 točki, trije ali dva 1."),
        P(1, "Navedite še tri dolžnosti, ki jih morajo uresničevati starši.",
          "Tri od: v vrtec pripeljejo zdravega otroka; otrok je v vrtcu največ 9 ur; ob bolezni pridejo ponj čim prej; obvestijo vrtec o posebnostih otroka; sporočijo spremembo naslova ali skrbništva.",
          "Tri ali dve 1 točka."),
    ]),
    S("Prosta igra po počitku", [IGR, KUR], "Po počitku vzgojiteljica otrokom omogoči prosto igro.", [
        P(2, "Pojasnite vpliv proste igre na otrokov razvoj.",
          "En vpliv s pojasnilom, npr.: je notranje motivirana; spodbuja aktivnost in ustvarjalnost; omogoča sprostitev; utrjuje znanje in spretnosti ter jih prenaša v nove situacije; razvija čutila, domišljijo, mišljenje, opazovanje in motoriko.",
          "Ime in pojasnilo 2 točki, eno od tega 1."),
        P(2, "Vzgojiteljica je v tem času pozorna, da otroci niso preveč hrupni. Navedite dva škodljiva vpliva hrupa.",
          "Dva od: onemogočena komunikacija, negativen vpliv na sluh, negativen vpliv na počutje.", ""),
        P(2, "Navedite tri načela uresničevanja ciljev Kurikula za vrtce, ki jih mora vzgojiteljica v tem primeru upoštevati.",
          "Tri od: omogočanje izbire in drugačnosti; enake možnosti in upoštevanje različnosti; multikulturalizem; demokratičnost in pluralizem; zasebnost in intimnost; horizontalna povezanost; razvojno-procesni pristop.",
          "Tri 2 točki, dve 1."),
    ]),
    S("Radovedna Vesna", [RAZ, PED], "Šestletna Vesna gre jeseni v šolo. O stvareh, ki jo zanimajo, sprašuje vzgojiteljico, ki jo zaradi dela pogosto presliši.", [
        P(1, "Poimenujte razvojno značilnost Vesninega vedenja.", "Radovednost in motiviranost.", ""),
        P(1, "Katera potreba je izražena pri Vesni?", "Potreba, da čim več sprašuje in spoznava (spoznavna potreba).", ""),
        P(2, "Navedite dva predloga, kako naj vzgojiteljica ustrezno ravna v opisani situaciji.",
          "Dva od: odgovori na vprašanja; ponudi vsebine za raziskovanje teme; ponudi igrače, s katerimi pride do odgovora.", ""),
    ]),
    S("Erik grize", [PED], "Erik se rad igra z drugimi, a če pri igri ni glavni, jih pogosto grize. Kljub opozorilom ne odneha, zato vzgojiteljica povabi starše na pogovor.", [
        P(3, "S tremi koraki predstavite ustrezen način, kako vzgojiteljica sporoči informacije o neprimernem vedenju/ravnanju otroka njegovim staršem.",
          "1. najprej poudari pozitivno (rad se igra z drugimi, brez težav se vključi v igro); 2. nato primerno opiše težavo (ko ni po njegovo, grize in ne neha); 3. pogovor zaključi z nečim pozitivnim.",
          "Vsak korak 1 točka (tehnika »sendvič«)."),
        P(1, "Navedite dve nalogi strokovnih delavcev pri sodelovanju s starši.",
          "Dve od: spoštujejo zasebnost, kulturo in vrednote družin ter varujejo osebne podatke; obveščajo starše o dejavnostih; omogočajo sodelovanje pri načrtovanju in vzgojnem delu; upoštevajo pravico do postopnega uvajanja.", ""),
    ]),
]
