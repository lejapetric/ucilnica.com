LETO = 2025
ROK = "spomladanski"
DATUM = "4. junij 2025"
RIC = {
    "pola1": "https://www.ric.si/mma/M251-701-1-1.pdf/2025101311091647/?m=1760346556",
    "pola2": "https://www.ric.si/mma/M251-701-1-2.pdf/2025101311091794/?m=1760346557",
    "ocenjevanje": "https://www.ric.si/mma/M251-701-1-3.pdf/2025101311091748/?m=1760346557",
}
MINUT = (90, 90)
TOCKE = (60, 60)

POLA1 = [
    N([OP], "Trditve se nanašajo na ekonomski problem. Vpišite DA, če je trditev pravilna, in NE, če je napačna. Z ekonomskim problemom se ukvarjajo", [
        P(None, da_ne(["samo nerazvite države, kot je Sudan.", "vse države, vendar le v obdobjih gospodarskih kriz.", "vse države, ne glede na razvitost.",
                       "le tiste države, ki imajo bruto domači proizvod na prebivalca nižji od 975,00 EUR.", "vse države, saj imamo ljudje več potreb, kot jih je mogoče zadovoljiti."])),
        P(2, "Vpišite DA ali NE.", "NE, NE, DA, NE, DA", "Ekonomski problem (redkost) imajo vse države ves čas, ker so potrebe neomejene, viri pa omejeni."),
    ]),
    N([OP], "Trditvi dopolnite tako, da podčrtate pravilno navedbo oziroma vstavite manjkajoče pojme.", [
        P(1, "Za relativno redke dobrine je značilno, da jih je manj / več, kot je potreb po njih.", "manj", "Redka dobrina ne zadošča za vse potrebe."),
        P(1, "Obstajajo pa dobrine, ki jih je dovolj za zadovoljitev potreb. Take dobrine imenujemo ___.", "proste (neekonomske) dobrine", "Na primer zrak; zanje ni treba plačati."),
    ]),
    N([OP], "Tine je žepnino na smučanju porabil za obisk kina (vstopnica 10,00 EUR) in za sladico Špikov vrh (5,00 EUR). Slika prikazuje Tinetove alternativne možnosti nakupa pri dani žepnini; točke A, B, C in D so označene na sliki.", [
        P(None, opis("premica alternativnih možnosti potrošnje (vstopnice za kino in sladice Špikov vrh); točka C leži na premici, točka B zunaj nje, točka D na osi sladic, točka A znotraj premice pri 1 vstopnici in 5 sladicah.")),
        P(None, povezi(["točka A", "točka B", "točka C", "točka D"], [
            "Tine je na smučanju za nakup obeh dobrin porabil žepnino v višini 40,00 EUR.",
            "Tine je moral, da bi lahko plačal nakup obeh dobrin, uporabiti tudi nekaj prihrankov z bančnega računa.",
            "Tine se je med počitnicami sladkal s Špikovim vrhom, saj so mu vstopnico za kino plačali starši.",
            "Tine je kino obiskal le enkrat, saj je vse druge filme že videl. Petkrat se je posladkal s Špikovim vrhom."])),
        P(2, "Vpišite črke.", "C, B, D, A",
          "Točka na premici pomeni porabo vse žepnine, točka zunaj premice je z žepnino nedosegljiva, točka na osi sladic pomeni samo sladice, točka znotraj premice pa del neporabljene žepnine."),
    ]),
    N([OP], "Trditve se nanašajo na Tinino porabo žepnine za malico, sok in prevoz v šolo. Vpišite DA ali NE. Tina bo dosegla potrošnikovo ravnotežje, ko", [
        P(None, da_ne(["bodo cene zadnjih kupljenih enot vseh treh dobrin enake.", "bodo mejne koristnosti zadnjih kupljenih enot vseh treh dobrin enake.",
                       "bodo mejne koristnosti zadnjih kupljenih enot vseh treh dobrin višje od njihovih cen.",
                       "bo ob dani žepnini dosegla največjo skupno koristnost od porabe teh dobrin.", "bo mejna koristnost na evro enaka za vse tri kupljene dobrine."])),
        P(2, "Vpišite DA ali NE.", "NE, NE, NE, DA, DA", "Ravnotežje: MU_{1}/P_{1} = MU_{2}/P_{2} = MU_{3}/P_{3}, s tem pri danem dohodku dosežemo največjo celotno koristnost."),
    ]),
    N([OP], "", [
        P(1, "Opredelite pojem alternativni strošek.", "Žrtvovana količina druge, neizbrane možnosti.", ""),
        P(1, "Pojasnite alternativni strošek na primeru obiska koncerta.", "Na primer gledališka predstava, ki se ji odpovem, ker grem na koncert.", ""),
    ]),
    N([PS], "V podjetjih proizvajajo proizvode in storitve z namenom prodaje na trgu. Podčrtajte pravilno navedbo in dopolnite trditev.", [
        P(2, "Podjetje s prodajo proizvodov in storitev na trgu zasluži dohodek / prihodek / dobiček. V podjetju izračunajo dobiček s formulo ___.", "prihodek; dobiček = prihodki − stroški (TR − TC)", ""),
    ]),
    N([PS], "Preglednica prikazuje celotni proizvod pri različnem številu delavcev v podjetju Kuli, d. o. o., ki proizvaja peresnice.", [
        P(None, tabela(["Število delavcev", "CP", "PP", "MP"], [[19, 228, "", ""], [20, 270, "", ""], [21, 294, "", ""], [22, 308, "", ""], [23, 308, "", ""], [24, 300, "", ""]])),
        P(2, "Izračunajte povprečni in mejni proizvod in rezultate vpišite v preglednico.", "PP: 12; 13,50; 14; 14; 13,39; 12,50. MP: –; 42; 24; 14; 0; −8",
          ["PP = CP / L, na primer 270 / 20 = 13,50.", "MP = ΔCP / ΔL, na primer 270 − 228 = 42."]),
    ]),
    N([PS], "V dolgem obdobju se v podjetju pojavijo različni donosi.", [
        P(1, "Obkrožite črko pred pravilno trditvijo. Konstantni donos obsega se pojavi, ko enakomerno povečanje obsega vseh proizvodnih dejavnikov povzroči" + izb(["več kot sorazmerno povečanje obsega proizvodnje.", "sorazmerno povečanje obsega proizvodnje.", "manj kot sorazmerno povečanje obsega proizvodnje.", "sorazmerno zmanjšanje obsega proizvodnje."]),
          "B", ""),
        P(1, "V slaščičarni spečejo 40 tort na dan. Z enakomernim povečanjem proizvodnih dejavnikov za četrtino so dosegli konstantne donose. Število spečenih tort se je povečalo za ___ tort.", "10", "Konstantni donos: proizvodnja zraste za isto četrtino, 40 · 0,25 = 10."),
    ]),
    N([PS], "Podjetje Gro, d. o. o., ki proizvaja žage, razpolaga z 900.000,00 EUR kapitala. V letu 2023 je proizvedlo in prodalo 9.270 žag po 85,00 EUR. Proizvodni stroški so znašali 720.890,00 EUR. Vpišite DA ali NE. Z analizo podatkov ugotovimo, da", [
        P(None, da_ne(["je kazalec donosnosti poslovanja 1,093.", "znaša podjetnikov donos 74,51 EUR na vsakih 1.000,00 EUR vloženega kapitala.", "prihodki presegajo stroške za 9,3 %.", "podjetje posluje ekonomično, ker je kazalec ekonomičnosti poslovanja 1,93."])),
        P(2, "Vpišite DA ali NE.", "NE, DA, DA, NE",
          ["Prihodki: 9.270 · 85 = 787.950 EUR, dobiček 67.060 EUR.", "Ekonomičnost = 787.950 / 720.890 = 1,093 (to ni donosnost).", "Rentabilnost = 67.060 / 900.000 = 0,0745, torej 74,51 EUR na 1.000 EUR kapitala."]),
    ]),
    N([PS], "Slika prikazuje proizvodne stroške (štiri krivulje, označene s številkami 1–4).", [
        P(None, opis("krivulja 1 ves čas pada (AFC), krivulja 2 je nizka krivulja v obliki U (AVC), krivulja 3 je višja krivulja v obliki U (AC), krivulja 4 strmo narašča in seka minimuma krivulj 2 in 3 (MC).")),
        P(2, "Dopolnite preglednico z vrstama stroškov, označenima s 3 in 4 (1 je AFC, 2 je AVC).", "3: povprečni celotni stroški (AC); 4: mejni stroški (MC)", "Krivulja MC seka AVC in AC v njunih najnižjih točkah."),
    ]),
    N([TS], "Razvrstite tržne strukture od 1 (najmanjša tržna moč) do 4 (največja tržna moč). Oligopol je že označen s 3.", [
        P(2, "___ monopol, ___ monopolistična konkurenca, 3 oligopol, ___ popolna konkurenca", "monopol 4, monopolistična konkurenca 2, popolna konkurenca 1", "Manj ko je ponudnikov in več ko je ovir za vstop, večji je vpliv na ceno."),
    ]),
    N([TS], "Trditve se nanašajo na stopnjo razlikovanja izdelkov. Vpišite DA ali NE.", [
        P(None, da_ne(["Diferencirani izdelki so si med seboj zelo podobni oziroma so identični.", "Homogeni izdelki so popolni substituti.", "Med diferenciranimi izdelki je veliko resničnih ali namišljenih razlik.", "Homogeni izdelki se v očeh kupcev med seboj razlikujejo po blagovnih znamkah."])),
        P(2, "Vpišite DA ali NE.", "NE, DA, DA, NE", "Homogeni izdelki so enaki, diferencirani se razlikujejo (tudi le po znamki ali embalaži)."),
    ]),
    N([PP], "Na trgu potrošnih dobrin deluje splošni zakon povpraševanja.", [
        P(1, "Potrošniki so pripravljeni kupiti večjo količino dobrine le pri nižji / enaki / višji ceni, ob naraščanju cene pa se bo obseg povpraševanja zmanjšal / povečal.", "nižji; zmanjšal", ""),
        P(1, "Navedite enega izmed učinkov, s katerim pojasnimo delovanje zakona povpraševanja.", "učinek substitucije (ali učinek realnega dohodka, padajoča mejna koristnost)", ""),
    ]),
    N([PP], "Slika prikazuje spremembo na trgu električnih koles: krivulja povpraševanja se premakne iz D v D' (v desno), ponudba S ostane enaka.", [
        P(1, "Premik krivulje D v D' je nastal zaradi" + izb(["vgradnje lažjih baterij v električna kolesa in znižanja proizvodnih stroškov.", "zvišanja cene električnih koles, ki je odvisna od zmogljivosti vgrajene baterije.", "pandemije koronavirusa in težav pri dobavi komponent.", "trenda trajnostne mobilnosti in večjega zanimanja potrošnikov za nakup električnih koles."]),
          "D", "Premik povpraševanja povzročijo necenovni dejavniki na strani kupcev (okusi, moda). A in C vplivata na ponudbo, B je premik po krivulji."),
        P(1, "Po premiku krivulje D v D' bo ravnotežna cena nižja / enaka / višja.", "višja", ""),
    ]),
    N([EL], "Podjetja so proizvedla 40.000 kg proizvodov in jih ponudila po 10,00 EUR za kg. Koeficient cenovne elastičnosti ponudbe je 1,27.", [
        P(1, "Izračunajte odstotno spremembo količine ponujenih proizvodov pri znižanju cene na 9,00 EUR za kg.", "−12,7 %", "%ΔP = (9 − 10) / 10 · 100 = −10 %; %ΔQ = 1,27 · (−10 %) = −12,7 %."),
        P(1, "Obseg ponudbe se je zmanjšal na ___ kg, ponudniki pa so dosegli manj / več kot 327.000,00 EUR prihodkov.", "34.920 kg; manj", "40.000 · (1 − 0,127) = 34.920; 34.920 · 9 = 314.280 EUR."),
    ]),
    N([PP, POL], "Slika prikazuje trg kurilnega olja v Sloveniji v letu 2022 (S, D, ravnotežje R pri P_{R} in Q_{R}). Zaradi hitre rasti cen je vlada septembra 2022 omejila ceno kurilnega olja na 1,37 EUR za liter.", [
        P(1, "Vlada je določila minimalno / maksimalno ceno, da bi zaščitila potrošnike / ponudnike.", "maksimalno; potrošnike", ""),
        P(1, "Na sliki vrišite ceno, ki jo je določila vlada.", "vodoravna črta pod ravnotežno ceno P_{R}", "Maksimalna cena ima učinek le, če je nižja od ravnotežne."),
    ]),
    N([PS], "", [
        P(1, "Opredelite pojem porazdelitev (distribucija) dohodka.", "Način, kako so dohodki razporejeni med lastnike proizvodnih dejavnikov (posameznike, gospodinjstva).", ""),
        P(1, "Navedite dohodke proizvodnih dejavnikov.", "plača, renta, obresti, dobiček", "Delo – plača, zemlja – renta, kapital – obresti, podjetništvo – dobiček."),
    ]),
    N([BDP], "Slika prikazuje krožni tok dohodkov v gospodarstvu: gospodinjstva in podjetja, dohodki proizvodnih dejavnikov, izdatki gospodinjstev; odlivi (varčevanje, davki, uvoz) in prilivi (investicije, državna potrošnja, izvoz). Tri polja so prazna.", [
        P(2, "Sliko dopolnite tako, da v prazna polja vpišete ustrezne ekonomske pojme.", "finančni trg (banke), država, tujina",
          "Odlivi in prilivi tečejo prek treh sektorjev: varčevanje in investicije prek finančnega trga, davki in državna potrošnja prek države, uvoz in izvoz prek tujine. Rešitev je v uradnih navodilih podana na sliki, zato je tu zapisana po smislu."),
    ]),
    N([INF], "Obkrožite črko pred pravilno trditvijo in odgovor utemeljite. Realne plače se povečajo, če se ob 3-odstotni rasti produktivnosti dela", [
        P(1, izb(["zaradi vladnih protiinflacijskih ukrepov ob nespremenjenih nominalnih plačah zniža stopnja inflacije s 4,8 na 4,2 %.", "zvišujejo nominalne plače v skladu z rastjo produktivnosti, vendar počasneje kot cene dobrin.", "nominalne plače ob 4,8-odstotnem zvišanju cen dobrin zvišajo za 5 %.", "ob 1,1-odstotnem znižanju cen zaradi ukrepov vlade nominalne plače znižajo za 1,5 %."]), "C", ""),
        P(1, "Utemeljitev.", "Realne plače rastejo, če nominalne plače zrastejo za višji odstotek, kot zrastejo cene.", "Pri A cene še vedno rastejo ob enakih plačah, pri D plače padejo bolj kot cene."),
    ]),
    N([BDP, POL], "Slika prikazuje gospodarstvo države Grandije (AS, AD, ravnotežje R). Vlada je zvišala minimalno plačo, s čimer se je povečala potrošnja gospodinjstev.", [
        P(1, "V sliko vrišite spremembo, ki jo je povzročilo zvišanje plač.", "AD se premakne v desno (AD1)", "Potrošnja je del agregatnega povpraševanja."),
        P(1, "Splošna raven cen se bo znižala / zvišala, realni BDP se bo zmanjšal / povečal.", "zvišala; povečal", ""),
    ]),
    N([BDP], "Dopolnite opredelitev bruto nacionalnega proizvoda (BNP) in podčrtajte pravilno navedbo.", [
        P(2, "Bruto nacionalni proizvod Slovenije je seštevek ___ vrednosti vseh vmesnih / končnih proizvodov in storitev, ki so bili proizvedeni s/z ___ v lasti slovenskih državljanov v določenem letu.", "tržnih; končnih; proizvodnimi dejavniki",
          "BNP šteje proizvodnjo dejavnikov v lasti državljanov ne glede na to, kje so, BDP pa proizvodnjo na ozemlju države."),
    ]),
    N([BDP], "Na začetku leta 2022 je bilo v Sloveniji 2.116.972 prebivalcev. V tem letu je umrlo 4.865 prebivalcev več, kot se jih je rodilo. Priselilo se je 35.613 prebivalcev, odselilo pa 20.956.", [
        P(1, "Izračunajte migracijski saldo v letu 2022.", "14.657", "35.613 − 20.956 = 14.657."),
        P(1, "Na koncu leta 2022 je bilo v Sloveniji ___ prebivalcev.", "2.126.764", "2.116.972 − 4.865 + 14.657 = 2.126.764."),
    ]),
    N([POL], "Povežite javnofinančne prihodke z značilnostmi.", [
        P(None, povezi(["davek na dodano vrednost", "dohodnina", "davek na dobiček"], ["Davek ima tri stopnje, 22 %, 9,5 % in 5 %.", "Podjetja plačajo davek, če prihodki presegajo stroške poslovanja.", "Davek plačajo zaposleni in samozaposleni po progresivni davčni stopnji.", "Davek plačajo vsi prebivalci ob nakupu blaga in storitev."])),
        P(2, "Vpišite črke.", "A, C, B, A", "Tri davčne stopnje ima DDV (A); davek na dobiček plačajo podjetja od razlike med prihodki in stroški (C); dohodnino po progresivni lestvici plačajo zaposleni in samozaposleni (B); DDV plačamo vsi ob nakupu blaga in storitev (A)."),
    ]),
    N([DEN], "Centralna banka povečuje količino denarja v obtoku s krediti. Razvrstite trditve o posledicah izdajanja primarnega denarja od 1 do 4. Izdaja primarnega denarja je označena z 1.", [
        P(2, "___ Z dodatnim izposojenim denarjem gospodinjstev in podjetij se bodo povečale potrošnja in investicije. 1 Izdaja primarnega denarja. ___ Agregatno povpraševanje se bo povečalo. ___ Poslovne banke posojajo več denarja gospodinjstvom in podjetjem.",
          "3, 1, 4, 2", "Primarni denar → več posojil bank → več potrošnje in investicij → večje agregatno povpraševanje."),
    ]),
    N([DEN, INF], "Slika prikazuje obrestno mero centralne banke in stopnjo inflacije v državi Slaviji od leta 2020 do 2023. Analizirajte sliko in vpišite DA ali NE.", [
        P(None, opis("dva niza po letih 2020–2023 (inflacija in obrestna mera, v %); prikazane vrednosti so −0,3; 0,5; 1,5; 2,3; 3; 3; 4 in 5,4.")),
        P(None, da_ne(["Leta 2020 je bila v Slaviji deflacija.", "Centralna banka je v letu 2021 izvajala ekspanzivno denarno politiko.", "Centralna banka je v letu 2022 izvajala restriktivno denarno politiko.", "V letu 2023 je bila obrestna mera realno pozitivna."])),
        P(2, "Vpišite DA ali NE.", "NE, DA, DA, NE",
          "Realna obrestna mera je nominalna obrestna mera minus inflacija; pozitivna je le, če je obrestna mera višja od inflacije. Nizka obrestna mera pomeni ekspanzivno, zviševanje obrestne mere restriktivno denarno politiko."),
    ]),
    N([INF], "Preglednica prikazuje podatke za Slovenijo v juniju 2021.", [
        P(None, tabela(["Srednje število prebivalcev", "Aktivni prebivalci (v tisočih)", "Delovno aktivni (v tisočih)", "Registrirano brezposelni (v tisočih)"], [["2.108.078,5", "1.023", "979", "44"]])),
        P(1, "Izračunajte stopnjo registrirane brezposelnosti.", "4,30 %", "44.000 / 1.023.000 · 100 = 4,30 %; delimo z aktivnim prebivalstvom."),
        P(1, "Med brezposelnimi je veliko takšnih, ki delajo na črno, zato je anketno brezposelnih manj / več, kot je registrirano brezposelnih.", "manj", "Anketa šteje kot zaposlenega vsakogar, ki je delal vsaj uro na teden."),
    ]),
    N([POL], "", [
        P(2, "Opredelite pojem ekonomska politika.", "Organizirana akcija nosilcev ekonomske politike, ki z instrumenti ekonomske politike poskušajo doseči najpomembnejše ekonomske cilje.", "Pomembni so nosilci, instrumenti in cilji."),
    ]),
    N([POL], "Trditve se nanašajo na fiskalno politiko držav EU po koncu pandemije. Vpišite E za ukrep ekspanzivne in R za ukrep restriktivne fiskalne politike.", [
        P(None, da_ne(["Ukinitev javnofinančne pomoči podjetjem in državljanom za okrevanje po pandemiji, saj so države prezadolžene.", "Krčenje javnih naložb in s tem zmanjševanje javnofinančnih odhodkov.", "Spodbujanje dolgoročnih zelenih naložb in sofinanciranje kohezijskih projektov.", "Hitro zmanjšanje javnega dolga in fiskalna disciplina, primanjkljaj naj ne presega 3 % BDP."])),
        P(2, "Vpišite E ali R.", "R, R, E, R", "Manj izdatkov ali več davkov je restriktivno, več izdatkov ekspanzivno."),
    ]),
    N([POL], "V EU uporabljamo več metod merjenja revščine. Povežite kazalnika s trditvami.", [
        P(None, povezi(["stopnja tveganja revščine", "prag tveganja revščine"], ["Dohodek za enočlansko gospodinjstvo je leta 2022 v Sloveniji 827,00 EUR na mesec.", "Letno število revnih oseb na vsakih 100 prebivalcev v državi.", "Delež oseb, ki so živele z letnim razpoložljivim neto dohodkom, ki jim ni omogočal običajnega načina življenja.", "Predstavlja 60 % mediane razpoložljivega neto dohodka gospodinjstev v državi."])),
        P(2, "Vpišite črke.", "B, A, A, B", "Prag je znesek dohodka (60 % mediane), stopnja je delež oseb pod pragom."),
    ]),
    N([POL], "V svetu obstajata dva glavna pokojninska sistema, dokladni in naložbeni.", [
        P(1, "Pojasnite dokladno financiranje pokojninskega sistema v Sloveniji.", "Obvezni prispevki iz bruto plač se stekajo v ZPIZ in se sproti porabijo za pokojnine sedanjih upokojencev.", ""),
        P(1, "Pojasnite naložbeno financiranje.", "Prostovoljna individualna ali kolektivna vplačila v pokojninske sklade, zavarovalnice ipd., iz katerih se ob upokojitvi izplača renta.", ""),
    ]),
]

POLA2 = [
    N([OP], "Potrebe zadovoljujemo z dobrinami, stopnja zadovoljitve potreb pa je običajno merilo, kako dobro nam gre v neki družbi.", [
        P(1, "Opredelite pojem premica alternativnih možnosti potrošnje.", "Prikazuje največje možne kombinacije nakupa dveh dobrin pri danem dohodku in danih cenah.", ""),
        P(1, "Navedite dve objektivni omejitvi nakupa dobrin.", "dohodek, cene dobrin", ""),
        P(None, "Tim je sedem dni preživel pri teti na Bledu. Od žepnine bo porabil 20,00 EUR za spominke, preostanek pa za vstopnice za kopališče (6,00 EUR) in kremne rezine (5,00 EUR)."
          + opis("premica alternativnih možnosti potrošnje: kremne rezine od 12 kosov na navpični osi do 10 vstopnic na vodoravni osi.")),
        P(1, "Tim je prejel žepnino v višini ___ EUR, po nakupu spominkov mu ostane ___ EUR.", "80,00 EUR; 60,00 EUR", "Premica: 10 · 6 = 12 · 5 = 60 EUR, skupaj s spominki 80 EUR."),
        P(1, "Če obišče kopališče štirikrat na teden, mu za kremne rezine ostane ___ EUR.", "36,00 EUR", "60 − 4 · 6 = 36."),
        P(1, "Če želi kupiti spominke ter vsak dan obiskati kopališče in pojesti kremno rezino, potrebuje ___ EUR, kar pomeni, da ___.", "97,00 EUR; si mora 17,00 EUR izposoditi oziroma porabiti prihranke", "20 + 7 · 6 + 7 · 5 = 97."),
        P(1, "Za nakup treh kremnih rezin se mora odpovedati nakupu ___.", "2,5 vstopnice za kopališče", "3 · 5 = 15 EUR, 15 / 6 = 2,5."),
        P(1, "Opredelite celotno koristnost.", "Koristnost (zadovoljstvo) od vseh uporabljenih enot dobrine.", ""),
        P(1, "Opredelite mejno koristnost.", "Koristnost, ki jo prinese vsaka dodatna enota dobrine.", ""),
        P(None, tabela(["Količina vstopnic", "MU vstopnice", "Količina kremnih rezin", "MU kremne rezine"], [["5", "18", "6", ""]])),
        P(1, "Preglednica prikazuje Timovo optimalno košarico. Vpišite mejno koristnost šeste kremne rezine in jo utemeljite z izračunom.", "15", "V ravnotežju MU_{v}/P_{v} = MU_{r}/P_{r}: 18 / 6 = MU / 5, MU = 15."),
        P(1, "Kremne rezine so se podražile na 6,00 EUR. Vpliv vrišite na sliko.", "premica se zasuče navznoter: na osi rezin presečišče pri 10 namesto 12, presečišče pri vstopnicah ostane", "60 / 6 = 10 rezin."),
    ], naslov="Koristnost dobrin in premica alternativnih možnosti potrošnje"),
    N([PS], "Vsaka reprodukcija je proces pridobivanja dobrin in vključuje tudi družbene odnose med ljudmi v podjetju.", [
        P(1, "Opredelite pojem delo.", "Zavestna, premišljena in ciljno usmerjena človekova dejavnost v proizvodnem procesu.", ""),
        P(1, "Opredelite pojem kapital.", "Vse proizvedeno bogastvo, ki ga uporabimo v proizvodnji (proizvajalna sredstva).", ""),
        P(1, "Opredelite pojem stalni (fiksni) stroški.", "Stroški, ki se v kratkem obdobju ne spreminjajo z obsegom proizvodnje.", ""),
        P(1, "Strošek, ki nastane z obrabo osnovnih sredstev, imenujemo ___.", "amortizacija", ""),
        P(None, "Podjetje Čaša, d. o. o., izdeluje kozarce za vino. S križci razvrstite primere stroškov med stalne in spremenljive."
          + tabela(["Primer stroška", "Stalni", "Spremenljivi"], [["strošek porabe električne energije", "", ""], ["plače delavcev, ki se obračunajo po učinku", "", ""], ["zavarovalna premija", "", ""], ["mesečni obrok kredita po fiksni obrestni meri", "", ""], ["obraba peči za taljenje stekla", "", ""], ["poraba stekla", "", ""]])),
        P(2, "Razvrstite stroške.", "spremenljivi: elektrika, plače po učinku, poraba stekla; stalni: zavarovalna premija, obrok kredita; obraba peči: stalni ali spremenljivi",
          "Spremenljivi stroški rastejo s proizvodnjo. Obraba peči je lahko časovna (stalni) ali funkcionalna (spremenljivi), zato RIC prizna oboje."),
        P(None, tabela(["Količina kozarcev", "TC (EUR)", "VC (EUR)", "AC (EUR)"], [["0", "10.000,00", "", ""], ["10.000", "15.000,00", "", ""], ["20.000", "24.000,00", "", ""], ["30.000", "30.000,00", "", ""], ["40.000", "52.000,00", "", ""]])),
        P(2, "Izračunajte povprečne in variabilne stroške.", "VC: 0; 5.000; 14.000; 20.000; 42.000. AC: –; 1,50; 1,20; 1,00; 1,30",
          "FC = TC pri Q = 0 = 10.000. VC = TC − FC, AC = TC / Q."),
        P(1, "Obseg proizvodnih dejavnikov so povečali za polovico, proizvodnja pa se je povečala s 40.000 na 70.000 kozarcev. Podjetje bo imelo rastoče / stalne / padajoče donose, ker ___.", "rastoče; dejavniki so se povečali za 50 %, proizvodnja pa za 75 %", ""),
        P(1, "Podjetje je v območju ekonomije obsega / disekonomije obsega, za katero je značilno, da ___.", "ekonomije obsega; povprečni stroški padajo", ""),
    ], naslov="Reprodukcija in stroški"),
    N([PP, EL], "Leta 2021 se je svetovna pridelava kave povečala, poraba pa se je prav tako povečala, vendar manj kot pred pandemijo.", [
        P(1, "Opredelite pojem trg.", "Prostor, kjer se srečajo ponudniki in povpraševalci, da po določeni ceni zamenjajo dobrine za denar.", ""),
        P(None, tabela(["Cena (EUR/kg)", "Povpraševanje (kg)", "Ponudba (kg)"], [["6,00", "32.000", "20.000"], ["7,00", "31.000", "25.000"], ["8,00", "30.000", "30.000"], ["9,00", "29.000", "35.000"], ["10,00", "28.000", "40.000"]])),
        P(2, "Vrišite krivuljo povpraševanja in krivuljo ponudbe ter ju označite.", "padajoča D in naraščajoča S, sekata se pri 8,00 EUR in 30.000 kg", ""),
        P(1, "Navedite tri dejavnike, ki vplivajo na povpraševanje po kavi.", "na primer dohodek kupcev, cena substitutov (čaj), cena komplementov (sladkor), okusi in navade, število kupcev", ""),
        P(1, "Izračunajte koeficient cenovne elastičnosti povpraševanja, če se cena zniža z 8,00 na 7,00 EUR.", "0,27", "%ΔQ = 1.000 / 30.000 = 3,33 %, %ΔP = 1 / 8 = 12,50 %, E = 3,33 / 12,50 = 0,27 (absolutno)."),
        P(1, "Povpraševanje je cenovno neelastično / usklajeno elastično / elastično, zato je kava osnovna / luksuzna dobrina.", "neelastično; osnovna", ""),
        P(1, "Ponudnikom se splača / ne splača znižati cene z 8,00 na 7,00 EUR, saj se prihodek zmanjša / poveča za ___ EUR.", "ne splača; zmanjša; 65.000,00 EUR",
          "Ponudniki prodajo obseg ponudbe: 8 · 30.000 = 240.000 EUR, 7 · 25.000 = 175.000 EUR, razlika 65.000 EUR."),
        P(1, "Opredelite pojem tržno ravnotežje.", "Stanje, ko je količina ponudbe enaka količini povpraševanja pri določeni ceni.", ""),
        P(1, "Opredelite pojem presežno povpraševanje.", "Nastane pri ceni, pri kateri je obseg povpraševanja večji od obsega ponudbe.", ""),
        P(1, "Površina, na kateri uspeva kavovec, se bo do leta 2050 zmanjšala za polovico. Novo ravnotežje bo pri nižji / nespremenjeni / višji ceni in manjši / nespremenjeni / večji količini.", "višji; manjši", "Ponudba se premakne v levo."),
    ], naslov="Trg in povpraševanje"),
    N([INF], "Minimalna plača se je s 1. januarjem 2024 zvišala za 4,2 odstotka, z 1.203,36 EUR na 1.253,90 EUR bruto.", [
        P(1, "Opredelite pojem plača.", "Nagrada (znesek denarja) za opravljeno delo.", ""),
        P(1, "Kdo nastopa na trgu dela kot ponudnik in kdo kot povpraševalec?", "ponudniki: delavci (aktivno prebivalstvo); povpraševalci: delodajalci (podjetja)", ""),
        P(None, opis("trg dela pred 1. 1. 2024: S in D, minimalna plača 1.203,36 EUR nad ravnotežjem, pri njej obseg povpraševanja LD in ponudbe LS.")),
        P(1, "Vrišite spremembo minimalne plače in označite nov obseg povpraševanja LD1 in ponudbe LS1.", "nova vodoravna črta višje (1.253,90 EUR), LD1 levo od LD, LS1 desno od LS", ""),
        P(2, "Obseg povpraševanja se je povečal / zmanjšal na ___, obseg ponudbe povečal / zmanjšal na ___.", "zmanjšal na LD1; povečal na LS1", ""),
        P(1, "Posledica bo zvišanje / znižanje stopnje nezaposlenosti.", "zvišanje", "Razlika LS1 − LD1 je večja."),
        P(None, opis("dohodninska lestvica 2024 na mesec; za neto osnovo nad 2.145,83 EUR je dohodnina 484,96 EUR + 33 % nad 2.145,83 EUR.")),
        P(1, "Marjetkina neto mesečna davčna osnova je 2.280,52 EUR. Izračunajte dohodnino.", "529,41 EUR", "484,96 + (2.280,52 − 2.145,83) · 0,33 = 529,41 EUR."),
        P(1, "Marjetka je prejela neto plačo v višini ___ EUR.", "1.751,11 EUR", "2.280,52 − 529,41 = 1.751,11 EUR."),
        P(1, "Plače javnih uslužbencev se bodo zvišale za 80 % ugotovljene inflacije. Kako bo to vplivalo na Marjetkino realno plačo?", "Realna plača se bo znižala.", ""),
        P(1, "Utemeljitev.", "Nominalna plača se zviša za nižji odstotek, kot znaša inflacija.", ""),
    ], naslov="Trg dela in plače"),
    N([BDP], "Avgusta 2023 so Slovenijo prizadele velike poplave. Največ škode je nastalo na cestni, energetski in bivalni infrastrukturi, v podjetjih (oprema in stroji) ter v kmetijstvu.", [
        P(1, "Navedite dejavnike, ki ustvarjajo BDP in spodbujajo gospodarsko rast.", "prebivalstvo, naravno bogastvo, proizvedeno bogastvo, tehnološki napredek", "Za tri pravilne navedbe 1 točka."),
        P(1, "Slovenija leži ob Jadranskem morju in čez njeno ozemlje poteka prometno križišče, zato ima ugoden ___.", "geografski položaj", ""),
        P(1, "Pomemben element naravnega bogastva Slovenije so ___, zato bi lahko bolje razvili kovinsko / tekstilno / lesno industrijo.", "gozdovi; lesno", ""),
        P(1, "Na krivuljo alternativnih možnosti proizvodnje (javne in zasebne dobrine) vrišite posledice poplav.", "krivulja se premakne navznoter", ""),
        P(1, "Zaradi poplav so se potencialne možnosti proizvodnje povečale / ostale nespremenjene / zmanjšale.", "zmanjšale", ""),
        P(1, "Navedite ukrep, s katerim država lahko pomaga prizadetim v primarnem sektorju.", "subvencije (denarna pomoč) kmetom", ""),
        P(1, "Navedite primer uničenega proizvedenega bogastva za podjetja in za državo.", "podjetja: stroji, oprema, nepremičnine; država: ceste, mostovi, železnice, električno omrežje", ""),
        P(1, "Na sliki (AS, AD, PL_{0}, Y_{0}) prikažite učinek povečanih investicij.", "AD se premakne v desno", "Investicije so del agregatnega povpraševanja."),
        P(2, "Država je namenila 18 milijonov evrov pomoči 2.741 družinam. Ta pomoč se v izdatkovni strukturi BDP prikaže kot izdatek države / gospodinjstev / podjetij. Utemeljite.", "gospodinjstev; pomoč (transfer) porabijo gospodinjstva za obnovo, in ne država", "Transfer ni državna potrošnja."),
    ], naslov="Dejavniki bruto domačega proizvoda"),
    N([MM], "Z globalizacijo je mednarodno trgovanje pridobilo pomen.", [
        P(1, "Pojasnite, kako merimo odprtost slovenskega gospodarstva.", "z deležem izvoza oziroma uvoza v BDP", ""),
        P(1, "Pojasnite, zakaj je pretirana izvozna navezanost na eno državo nezaželena.", "Recesija v tej državi neposredno zmanjša naš izvoz in gospodarsko aktivnost.", ""),
        P(1, "Opredelite pojem trgovinska bilanca.", "Prikazuje velikost uvoza in izvoza blaga.", ""),
        P(2, "Označite z D debetne in s K kreditne postavke: avstrijsko podjetje investira v podjetje v Sloveniji; agencija Mondial Travel organizira maturantski izlet v Španijo.", "K; D", "Priliv iz tujine je kreditna, odliv (uvoz storitev) debetna postavka."),
        P(1, "Opredelite pojem carina.", "Predpisan znesek, ki ga lastnik blaga plača državi, ko blago prečka mejo.", ""),
        P(2, "EU je uvedla 6-odstotno carino za uvoz e-koles iz Kitajske, zato so se cene e-koles znižale / zvišale, proizvodnja v Sloveniji se lahko zmanjša / poveča, fiskalni učinek pa se kaže v zmanjšanju / povečanju javnofinančnih prihodkov.", "zvišale; poveča; povečanju", ""),
        P(None, povezi(["kontingenti (količinske omejitve)", "protidampinški ukrep", "carinski postopek", "embargo"], ["Zaradi ptičje gripe na Kitajskem se prepove uvoz piščančjega mesa na trg EU.", "Ruski izvoznik prodaja predpisano količino neobdelanega lesa smreke na trgu EU.", "Slovenski kupec za poštne pošiljke iz tretjih držav nad 150,00 EUR plača carino in DDV.", "Ruski proizvajalec prodaja jeklo na trgu EU po ceni, nižji od povprečnih proizvodnih stroškov."])),
        P(2, "Vpišite črke.", "D, A, C, B", "Prodaja pod stroški je damping, zato protidampinški ukrep."),
    ], naslov="Mednarodna vpetost Slovenije"),
]
