# Vzgoja predšolskega otroka, poklicna matura, spomladanski rok 2014 (P141-S310-1-1 in 1-2, 11. junij 2014). Naloge RIC, rešitve po
# navodilih za ocenjevanje P141-S310-1-3; razlage so naše. Do leta 2019 je izpit imel dve izpitni poli. Izbire A, B, C, Č so tu A–D.
LETO, ROK = 2014, "spomladanski"
DATUM = "sreda, 11. junij 2014"
MINUT = (30, 60)
TOCKE = (30, 40)
RIC = {
    "pola1": "https://www.ric.si/mma/p141-s310-1-1/2014100714341804/?m=1412685258",
    "pola2": "https://www.ric.si/mma/p141-s310-1-2/2014100714341914/?m=1412685259",
    "ocenjevanje": "https://www.ric.si/mma/p141-s310-1-3/2014100714342078/?m=1412685260",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

POLA1 = [
    M(PED, "Vzgojitelj je pripravil tri različne glasbene aktivnosti in otroke razdelil v tri skupine. Katero didaktično obliko je uporabil?", ["V paru.", "Skupno.", "Skupinsko.", "Individualno."], "C", "Kadar so otroci razdeljeni v več skupin, ki delajo vsaka svojo dejavnost, gre za skupinsko didaktično obliko. Pri skupni (frontalni) obliki dela vsa skupina hkrati isto."),
    M(ZDR, "Kako poskrbimo za preprečevanje okužb (infekcij) v vrtcu?", ["V vrtec prihajajo zdravi otroci in zdravi odrasli.", "V vrtec prihajajo zdravi otroci, lahko pa bolni odrasli.", "V vrtec prihajajo bolni otroci in zdravi odrasli.", "V vrtec prihajajo bolni otroci, ki jih potem vzgojiteljice ustrezno oskrbijo."], "A", "Za preprečevanje okužb morajo biti v vrtcu zdravi tako otroci kot odrasli; bolan otrok ostane doma, dokler ni zdrav."),
    M(PED, "Katera tehnika je predstavljena na sliki? (Na sliki v izpitni poli so vedenja s stopnjami izraženosti.)", ["Ček lista.", "Anekdotski zapis.", "Portfolio.", "Ocenjevalna lestvica."], "D",
      "Slike tu ne prikazujemo; po ključu RIC je na njej ocenjevalna lestvica."),
    M(KUR, "Katero načelo zagotavlja otroku možnosti izbire?", ["Načelo demokratičnosti in pluralizma.", "Načelo omogočanja izbire in drugačnosti.", "Načelo enakih možnosti in upoštevanje različnosti.", "Načelo razvojno-procesnega pristopa."], "B", "Načelo omogočanja izbire in drugačnosti zahteva, da otrok lahko izbira med dejavnostmi, materiali in načini dela."),
    M(PED, "Triletnemu Tinetu je iz nosa visela »svečka«, zato je oče vzel robček, pristopil k sinu in dejal: »Tine, pihni v robček, da ti očistim nos.« Kako je oče ravnal?", ["Posredno.", "Indirektno.", "Neposredno.", "Institucionalno."], "C", "Vplival je z besedo in dejanjem neposredno na otroka."),
    M(RAZ, "Vzgojiteljica je pripravila čutno pot, da bi povečala spodbude za čutno učenje na prostem. Katero razvojno značilnost je krepila?", ["Duševno ranljivost.", "Gnetljivost.", "Čustvenost.", "Čutnost."], "D", "Čutna pot (različne podlage pod bosimi nogami) spodbuja zaznavanje s čutili, torej krepi razvojno značilnost čutnosti."),
    M(KUR, "Katero od naštetih področij NI področje dejavnosti iz Kurikula za vrtce?", ["Matematika.", "Okolje.", "Umetnost.", "Jezik."], "B", "Področja: gibanje, jezik, umetnost, družba, narava, matematika."),
    M(PED, "Kateri vzgojni slog uporablja vzgojna sredstva, kot sta zastraševanje in fizično kaznovanje?", ["Analitični vzgojni slog.", "Anarhični vzgojni slog.", "Avtoritarni vzgojni slog.", "Avtonomni vzgojni slog."], "C", "Avtoritarni vzgojni slog temelji na moči odraslega, strogih zahtevah in kaznovanju, tudi zastraševanju in telesnih kaznih."),
    M(RAZ, "Razumevanje, da predmeti obstajajo tudi takrat, ko jih ne moremo zaznavati, se nanaša na", ["istovetnost predmeta.", "stalnost predmeta.", "konstantnost zaznavanja.", "stalnost oblike."], "B", "Piaget: stalnost predmeta se razvija v senzomotoričnem obdobju."),
    K(RAZ, 7, "DA ali NE? (1) Restitucija je poravnava oz. nadomestitev škode in vzpostavitev prvotnega stanja. (2) Novorojenčki se na zunanje dražljaje v prvih mesecih življenja odzivajo s številnimi naučenimi refleksi. "
      "(3) Cepljenje proti klopnemu meningitisu je v Sloveniji neobvezno. (4) Socialni nasmeh otroka se pojavi takoj po rojstvu. (5) Krajši program sočasno izvajata vzgojiteljica in pomočnica vzgojiteljice. "
      "(6) Vzgoja je v predšolskem obdobju pomemben proces za razvoj otroka. (7) Skupina, v katero so vključeni otroci od 2. do 4. leta, je heterogena skupina.",
      "(1) DA, (2) NE, (3) DA, (4) NE, (5) NE, (6) DA, (7) NE",
      "(2) refleksi so prirojeni, ne naučeni. (4) socialni nasmeh se pojavi okrog 6.–8. tedna. (5) krajši program vodi vzgojitelj. (7) 2 leti je prvo, 3–4 drugo obdobje, zato je kombinirana."),
    K(ZDR, 2, "Igrišče mora biti ograjeno z ograjo, visoko najmanj ___ metrov, po kateri otroci ne morejo ___.", "1,2; plezati", ""),
    K(RAZ, 2, "Z Apgarjevo lestvico ocenijo otroka ob rojstvu na petih področjih: dihanje, srčni utrip, barva kože, ___ in ___.", "mišični tonus in refleksi", "»Odzivanje« se ne prizna."),
    K(RAZ, 2, "Za ___ stopnjo navezanosti je značilno, da otroci izražajo strah pred ločitvijo od mame. Ta stopnja nastopi pri starosti ___.",
      "jasno (specifično, 3.) stopnjo; okrog 8 mesecev (±1)", "»Varna« se ne prizna (to je tip, ne stopnja); prav tako ne trajanje namesto začetka."),
    K(PED, 1, "Didaktika je ___, ki proučuje zakonitosti izobraževanja in ___.", "veda (znanost); pouka (poučevanja)", "Obe rešitvi 1 točka; »vzgoja« ali »učenje« se ne prizna."),
    K(KUR, 2, "Vsako področje dejavnosti v Kurikulu za vrtce se deli na ta podpoglavja: ___, ___, ___, ___ in ___.",
      "globalni cilji, cilji, primeri dejavnosti za 1. starostno obdobje, primeri dejavnosti za 2. starostno obdobje, vloga odraslih", "Vrstni red ni pomemben."),
    K(ZDR, 2, "Naštejte štiri prednosti dojenja za dojenčka.",
      "Štiri od: materino mleko vsebuje vse hranilne in zaščitne snovi (odpornost); je lahko prebavljivo; je sterilno in primerno toplo; varuje pred alergijami; krepi čustveno vez z mamo; občutek varnosti; navajanje na različne okuse.",
      "»Razvoj sesalnega refleksa« se ne prizna."),
    K(PED, 1, "V čem vidite pomen primarne socializacije za razvoj posameznika? Odgovorite v dveh opisih.",
      "Dva od: uspeva le v čustveno ugodnem osebnem stiku; omogoča identifikacijo s starši; v nobenem obdobju otrok ni tako plastičen; od nje je odvisna uspešnost sekundarne in terciarne socializacije; "
      "otrok usvoji delovne, učne in higienske navade; poteka v okolju, kjer se otrok počuti varnega in sprejetega.", ""),
    K(RAZ, 1, "Navedite glavni vzrok za pojav glasovnega krčenja (kontrakcije) v govornem razvoju.",
      "Odzivanje oz. neodzivanje staršev in okolice na glasove: otrok ohrani glasove materinščine, ki jih okolje podkrepi.", ""),
    K(RAZ, 1, "Navedite vsaj eno možnost nudenja pomoči otroku, ki doživlja strah.",
      "Ena od: čustvena tolažba; razlaga pojava in načrt vedenja; spodbujanje k soočanju; zgled (model); povečevanje otrokovega občutka nadzora.", ""),
]

POLA2 = [
    S("Klementina rada hodi v vrtec", [PED], "Vzgojiteljici si prizadevata za dobre odnose, veliko se pogovarjata z otroki, prisluhneta njihovim željam, postavljata jasna pravila in meje; otroci lahko svobodno sprašujejo in se motijo brez kazni.", [
        P(1, "Navedite vzgojni slog, ki ga prepoznate v opisu.", "Demokratični (avtoritativni, prožni) slog.", ""),
        P(2, "Opišite še štiri druge značilnosti tega vzgojnega sloga.",
          "Štiri od: ravnotežje med popustljivostjo in strogostjo; vrednote enakosti, svobode in odgovornosti; upoštevanje potreb posameznika, a ne na račun drugih; pozitivna čustvena klima; sodelovanje vseh; "
          "medsebojno spoštovanje; otrok je subjekt vzgoje; odrasli je zdrava avtoriteta; pohvale in priznanja; dvosmerna komunikacija.",
          "Štiri z opisom 2 točki; tri ali dve z opisom ali štiri brez 1."),
        P(1, "Katera dva glavna vzgojna sloga še poznate?", "Represivni (avtoritarni) in popustljivi (permisivni, anarhični).", "Oba 1 točka."),
    ]),
    S("Tuji jeziki za dvoletnika", [RAZ], "Janja in Tone za dvoletnega sina zbirata ponudbe tečajev angleščine in španščine.", [
        P(1, "Poimenujte razvojno značilnost vedenja otroka, na katero računata starša.", "Gnetljivost (elastičnost, plastičnost).", ""),
        P(2, "Predstavite dve njeni posebnosti (značilnosti).",
          "Dve od: otrok je duševno zelo gnetljiv zaradi prožnega živčnega sistema; kaže se v hitrem razvoju sposobnosti in dovzetnosti za učenje; z leti se zmanjšuje; spontano učenje.", ""),
        P(2, "Poimenujte še štiri razvojne značilnosti vedenja predšolskega otroka.",
          "Štiri od: biološki primanjkljaj, sugestibilnost, egocentričnost (trma), čustvenost, čutnost, duševna ranljivost, motiviranost in radovednost, usmerjenost v igro.", "Štiri 2 točki, tri ali dve 1."),
        P(1, "Zapišite primer, kako lahko vrtec omogoča otrokom učenje tujih jezikov.",
          "Kot dodatna dejavnost v popoldanskem času ali vključevanje elementov tujega jezika v dnevno rutino in vodene dejavnosti.", ""),
    ]),
    S("Gibalni razvoj", [RAZ, IGR], "Na telesni in gibalni razvoj vplivajo genski in okoljski dejavniki.", [
        P(2, "Navedite vsaj štiri možne dejavnike za zaostajanje v gibalnem razvoju.",
          "Štiri od: (počasnejše) zorenje možganskih centrov, slabši telesni razvoj, slaba kondicija, slabši razvoj mišljenja, pretirano ukvarjanje s športom, stres, strah, negativne izkušnje, podedovane okvare, teratogeni dejavniki.",
          "Ne priznajo se »zorenje možganskih celic«, »motnje v gibalnem razvoju« in samo »genetika«."),
        P(3, "Predlagajte tri aktivnosti, s katerimi bi lahko kot vzgojitelj pozitivno vplivali na otrokov gibalni razvoj.",
          "Tri od: gibalne igre in telesne vaje; skrb za otrokovo telesno samopodobo; sproščanje; čustvena podpora prestrašenemu otroku pri gibanju.", ""),
    ]),
    S("Matjaž se drži zase", [RAZ], "Štiriletni Matjaž že eno leto obiskuje vrtec. Drži se zase, težko se prilagaja, igra se sam, težko zaupa vzgojiteljici.", [
        P(1, "Na podlagi Eriksonove teorije psihosocialnega razvoja opredelite pojem razvojna kriza.",
          "Obdobje posebne ranljivosti, ko mora posameznik razrešiti notranji konflikt; naloga, ki jo mora opraviti v določenem obdobju.", ""),
        P(3, "Umestite Matjaža v ustrezno razvojno stopnjo po Eriksonu. Poimenujte še stopnjo, na kateri je prišlo do neuspešno razrešene razvojne krize. Pojasnite svoj odgovor.",
          "Matjaž je na stopnji iniciativnost proti krivdi. Nerazrešena je stopnja zaupanje proti nezaupanju, ker je nezaupljiv do vzgojiteljice in vrstnikov.",
          "Vse troje 3 točke; »tretja stopnja« brez imena se ne prizna."),
        P(3, "Predvidite in opišite vsaj dva načina, kako lahko vzgojitelj vpliva na razvoj občutka čustvene varnosti otroka.",
          "Dva od: pozitiven jezik brez ponižujočih pripomb; pohvale, ki sporočajo, da mu želi pomagati; predvidljivo okolje in ravnanje; upoštevanje otrokovih potreb; poslušanje in navdušenje nad napredkom; spodbujanje samoiniciative; opogumljanje; izražanje skrbi.",
          "Dva dobro opisana 3 točke, eden in delni 2, dva le navedena 1."),
    ]),
    S("Zajtrk", [ZDR, PED], "V oddelku drugega starostnega obdobja (4–6 let) bodo imeli zajtrk.", [
        P(2, "Kako naj poteka priprava na zajtrk? Navedite štiri elemente.",
          "Štiri od: dovolj časa za prehod k umivanju rok; prijetno vzdušje; samostojnost in sodelovanje (priprava miz, delitev hrane); umiritev (glasba, pravljica); umivanje rok; določitev dežurnih.", "Štirje 2 točki, trije 1."),
        P(2, "Kakšna je vloga vzgojiteljice pri poteku zajtrka? Navedite štiri elemente.",
          "Štiri od: upošteva izbiro (količina, vrsta hrane); dovolj časa in prijetno vzdušje; kultura pri mizi; spodbuja sodelovanje pri pospravljanju; samostojno hranjenje in pokušanje; dober zgled.", "Štirje 2 točki, trije 1."),
    ]),
    S("Izbira in uravnoteženost", [KUR], "Načelo omogočanja izbire in načelo uravnoteženosti si hkrati nasprotujeta in se dopolnjujeta.", [
        P(4, "Predstavite značilnosti obeh načel.",
          "Omogočanje izbire: temelji na otrokovi pravici do drugačnosti in soodločanja; vzgojiteljica ponudi izbiro med dejavnostmi; dosledno upoštevanje lahko vodi v vedno enako izbiro. "
          "Uravnoteženost: vzgojiteljica mora pri načrtovanju upoštevati vsa področja dejavnosti in spodbujati različne vidike razvoja.",
          "Vsako načelo 2 točki."),
        P(2, "Navedite dva primera, pri katerih se zgornja trditev udejanja v vrtcu.",
          "Z upoštevanjem obeh načel vsem otrokom zagotovi pogoje za učenje (dnevna rutina, počitek, igra, dejavnosti); izbira je vedno med alternativnimi dejavnostmi, ne med sodelovanjem in nesodelovanjem.", ""),
    ]),
    S("Nevarnosti v okolju", [ZDR], "Otroci so izpostavljeni mnogim nevarnostim v okolju.", [
        P(2, "Predstavite štiri ukrepe za preprečevanje nevarnosti v igralnici.",
          "Štiri od: stalen nadzor; odstranimo majhne predmete (vdihavanje, požiranje); odstranimo plastične vrečke; odstranimo vrvice in verižice dude (zadušitev); pritrjene omare, zaščiteni radiatorji, nedrseča tla; "
          "zaščitene vtičnice in okna; odstranjevanje poškodovanih igrač; zaobljeni robovi pohištva; brez čistil in zdravil na dosegu.", "Štirje 2 točki, trije ali dva 1."),
        P(2, "Predstavite štiri ukrepe za preprečevanje nevarnosti na igrišču.",
          "Štiri od: ograja ustrezne višine; vzdrževana igrala; varovalna podlaga pod igrali; senca; brez strupenih rastlin; zaprta vrata, ki jih otrok ne odpre; higienska ustreznost; stalen nadzor.", "Štirje 2 točki, trije ali dva 1."),
    ]),
    S("Poletje na prostem", [ZDR], "Otroci poleti preživijo veliko časa na prostem.", [
        P(1, "Predstavite dve prednosti sončenja za otroke.", "Dve od: tvorba vitamina D (preprečuje rahitis, trdne kosti); boljše razpoloženje; tvorba melanina (pigmentacija).", ""),
        P(1, "V katerem času dneva otrok neposredno ne izpostavljamo soncu?", "Ko najmočneje pripeka, običajno od 10. do 17. ure (oz. od 11. do 16.).", "»Okrog 12. ure« se ne prizna."),
        P(2, "Kako zaščitimo otroke pred delovanjem UV-žarkov? Navedite tri zaščite.",
          "Tri od: zaščitna krema ali tanko oblačilo; platnen klobuček ali drugo pokrivalo; pokrite terase in igrala; dejavnosti v senci; dovolj pijače in počitka.", "Tri 2 točki, dve 1."),
    ]),
]
