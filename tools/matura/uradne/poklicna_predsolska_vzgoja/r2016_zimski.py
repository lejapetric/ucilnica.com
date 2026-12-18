# Vzgoja predšolskega otroka, poklicna matura, zimski rok 2016 (P163-S310-1-1 in 1-2, 2. februar 2017). Naloge RIC, rešitve po
# navodilih za ocenjevanje P163-S310-1-3; razlage so naše. Do leta 2019 je izpit imel dve izpitni poli. Izbire A, B, C, Č so tu A–D.
LETO, ROK = 2016, "zimski"
DATUM = "četrtek, 2. februar 2017"
MINUT = (30, 60)
TOCKE = (30, 40)
RIC = {
    "pola1": "https://www.ric.si/mma/p163-s310-1-1/2017040714310573/?m=1491568224",
    "pola2": "https://www.ric.si/mma/p163-s310-1-2/2017040714310633/?m=1491568225",
    "ocenjevanje": "https://www.ric.si/mma/p163-s310-1-3/2017040714310768/?m=1491568226",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

POLA1 = [
    M(RAZ, "Katero je čustvo samozavedanja?", ["Veselje.", "Jeza.", "Zavist.", "Strah."], "C",
      "Čustva samozavedanja (zavist, sram, ponos, krivda, ljubosumje) se razvijejo šele, ko se otrok zave samega sebe; ostala so osnovna čustva."),
    M(PED, "Kako imenujemo stopnjo socializacije, v kateri vedno večjo moč dobivajo vrstniki in množični mediji?", ["Primarna.", "Sekundarna.", "Terciarna.", "Kvartarna."], "B", "Pri sekundarni socializaciji poleg družine vplivajo tudi vrtec, šola, vrstniki in mediji."),
    M(PED, "V vrtcu se otroci učijo zapenjanja zadrge. Vsakemu mlajšemu otroku vzgojiteljica določi enega starejšega, ki mu po potrebi pomaga. Za katero učno obliko gre?", ["Frontalno.", "Skupinsko.", "Individualno.", "Delo v dvojicah."], "D", "Kadar starejši otrok pomaga mlajšemu, delata v paru: to je delo v dvojicah."),
    M(KUR, "Katero dejavnost lahko samostojno vodi pomočnica vzgojiteljice?", ["Vodi pogovorne ure.", "Vodi otroke na sprehod.", "Zjutraj sprejema otroke.", "Analizira stanje v oddelku."], "C",
      "Pogovorne ure, sprehode (odgovornost za skupino) in analizo vodi vzgojitelj."),
    M(PED, "Jaka in Peter se v peskovniku sporečeta za isto vedro, ki ga vlečeta vsak k sebi. Kako imenujemo to situacijo?", ["Konflikt.", "Komunikacija.", "Konstrukcija.", "Kombinacija."], "A", "Spor dveh otrok zaradi iste igrače je konflikt: nasprotje interesov, ki ga je treba rešiti."),
    M(KUR, "V heterogenem oddelku prvega starostnega obdobja sta strokovni delavki dnevno skupaj najmanj:", ["4 ure.", "5 ur.", "6 ur.", "7 ur."], "C", "V oddelku prvega starostnega obdobja morata biti obe strokovni delavki skupaj najmanj 6 ur na dan (po normativih)."),
    M(RAZ, "Katero je področje samopodobe po Youngsovi?", ["Občutek predanosti.", "Občutek samokontrole.", "Občutek tekmovalnosti.", "Občutek pripadnosti."], "D",
      "Youngs: fizična varnost, čustvena varnost, identiteta, pripadnost, kompetentnost, poslanstvo."),
    M(PED, "Kdo velja za ustanovitelja prvega otroškega vrtca?", ["Jan Amos Komensky.", "Johann Heinrich Pestalozzi.", "Jean Jacques Rousseau.", "Friderich Fröbel."], "D",
      "Fröbel je leta 1840 ustanovil »Kindergarten«."),
    M(ZDR, "Ustrezna prva oskrba ugriznine je, da:", ["rano speremo s tekočo vodo.", "rano očistimo z milom.", "rano sterilno povijemo.", "rano natančno opazujemo."], "B",
      "Ugrizna rana je okužena s slino, zato jo najprej očistimo z milnico (prim. zimski rok 2019)."),
    K(RAZ, 7, "DA ali NE? (1) Predoperativna stopnja razvoja po Piagetu traja do približno 7. leta starosti. (2) Roditeljski sestanek je neformalna oblika sodelovanja vzgojiteljice s starši. "
      "(3) Pretirano občutljive, plašne, sramežljive in tihe otroke v vrtcu vzgojiteljica razvrsti v posebno skupino. (4) V času epidemije prenehamo s čiščenjem zob v vrtcu. "
      "(5) S popustljivostjo vzgajajo starši samovoljnega in egocentričnega otroka. (6) Vokalizacija se pojavi na stopnji pravega govora. (7) Dnevna rutina v vrtcu mora biti prilagojena starosti otrok.",
      "(1) DA, (2) NE, (3) NE, (4) DA, (5) DA, (6) NE, (7) DA",
      "(2) roditeljski sestanek je formalna oblika. (3) otrok ne izločamo, to bi bila diskriminacija. (4) umivanje zob širi kapljice. (6) vokalizacija je predjezikovna stopnja."),
    K(PED, 1, "Sistem prepričanj, vrednot in sodb imenujemo ___.", "morala", ""),
    K(RAZ, 2, "Teorija ___ razvoja po Eriksonu predpostavlja, da ima vsaka od razvojnih stopenj ___, ki jo mora posameznik razrešiti.",
      "psihosocialnega; razvojno krizo", ""),
    K(KUR, 2, "V oddelke prvega starostnega obdobja so vključeni otroci od ___ do ___ let starosti, v oddelke drugega starostnega obdobja pa od ___ leta do ___.",
      "od 11 mesecev (1 leta) do 3 let; od 3. leta do vstopa v šolo (6 let)", ""),
    K(ZDR, 2, "Vdor mikroorganizma v telo imenujemo ___. Čas od vdora mikroorganizma do razvoja bolezni pa ___.",
      "infekcija (okužba); inkubacija (inkubacijska doba)", ""),
    K(PED, 2, "Pri raziskovalni tehniki ___ opazovalec zapisuje vse, kar se v opazovani situaciji dogaja, pri tehniki ___ pa gre za listo postavk, ki pomenijo različne oblike vedenja.",
      "anekdotski zapis; ček lista", ""),
    K(RAZ, 2, "Pojasnite pojem spolna stabilnost.",
      "Otrok razume, da spol v različnih življenjskih obdobjih ostaja enak (se ne spremeni z željo, letnim časom, obleko ...).",
      "Samo popolna rešitev 2 točki; delnih RIC ne upošteva."),
    K(RAZ, 1, "Pojasnite miselno sposobnost ohranjanja količin.", "Razumevanje, da se količina ne spremeni, če se spremeni oblika materiala.", "Npr. kroglica plastelina, razvaljana v kačo."),
    K(KUR, 1, "Navedite tri temeljne naloge vrtca.",
      "Pomoč staršem pri celoviti skrbi za otroka; izboljšanje kakovosti življenja družin in otrok; ustvarjanje pogojev za razvoj otrokovih telesnih, duševnih in socialnih sposobnosti.", ""),
    K(ZDR, 1, "Zapišite dva škodljiva učinka hrupa.", "Dva od: slabšanje sluha (naglušnost), ovirana komunikacija in koncentracija, okvare glasilk, stres.", ""),
]

POLA2 = [
    S("Tim in Jure", [RAZ], "Novorojenček Tim (štiri tedne) je zadovoljen v naročju mame, očeta, babice in tudi sosede. Bratranec Jure (eno leto) glasno joka, ko ga mama hoče dati v naročje babici ali teti.", [
        P(3, "Pojasnite pojem navezanosti in poimenujte fazi navezanosti, v katerih se nahajata Tim in Jure.",
          "Navezanost je močna čustvena vez med dvema osebama. Tim je na stopnji pred navezanostjo, Jure na stopnji jasne (specifične) navezanosti.", "Vsak del 1 točka."),
        P(3, "Poimenujte najpogostejši tip navezanosti in ga opišite z dvema značilnostma.",
          "Varna navezanost (tip B). Dve od: starši so odzivni, pozorni, naklonjeni, z veliko telesnega in očesnega stika; otrok je ob ločitvi prizadet, ob vrnitvi vesel in se hitro potolaži; "
          "ob tej osebi veliko raziskuje in je samoiniciativen.",
          "Ime in dve značilnosti 3 točke, ime in ena 2, samo ime ali dve značilnosti 1."),
        P(1, "Pojasnite, kako sta povezana razvoj navezanosti in spoznavni razvoj.",
          "Varno navezani otroci kažejo več radovednosti, vztrajnosti in zanimanja pri reševanju problemov, pogosteje izberejo simbolno igro in igro vlog.",
          "Varna baza omogoča raziskovanje."),
    ]),
    S("Samopodoba", [RAZ], "Samopodoba je celota lastnosti, potez, občutij, podob in stališč, ki jih posameznik pripisuje sebi.", [
        P(3, "Opišite tri znake pozitivne samopodobe.",
          "Tri od: pripravljenost na sodelovanje; pripravljenost deliti z drugimi (rad govori o sebi); sprejemanje nasvetov brez občutka kritike; zadovoljstvo s seboj; želja po doseganju (tekmuje bolj s seboj kot z drugimi).", ""),
        P(2, "S primerom vedenja predšolskega otroka ponazorite in poimenujte dva znaka negativne samopodobe.",
          "Primer: Matic misli, da nikoli ne nariše tako dobre risbe kot drugi, in jo hitro skrije. Znaki (dva od): negativno vedenje, nenehno samopodcenjevanje, nasveti kot kritika, občudovanje brez tekmovanja, "
          "pretirano kritiziranje, zaskrbljenost zaradi mnenja vrstnikov.",
          "Primer in dva znaka 2 točki; samo primer ali samo znaka 1."),
    ]),
    S("Skupna načela predšolske vzgoje", [KUR, RAZ], "Vzgojiteljica postavlja otroku smiselne zahteve in probleme, ki vključujejo aktivno učenje, ga čustveno in socialno angažirajo ter omogočajo doživljanje in izražanje.", [
        P(3, "Zapišite in pojasnite še tri skupna načela predšolske vzgoje.",
          "Tri od: predšolsko obdobje je pomembno samo po sebi, ne le kot priprava na šolo; preplet področij dejavnosti in dnevne rutine; učenje temelji na neposredni aktivnosti in konkretnih izkušnjah; "
          "igra najbolj naravno združuje temeljna načela in je način razvoja in učenja.",
          "Tri s pojasnilom 3 točke; dve s pojasnilom ali tri z enim 2; ena ali tri brez pojasnila 1."),
        P(3, "Zapišite in pojasnite tri skupne zakonitosti o otrokovem razvoju.",
          "Tri od: razvoj poteka skozi zaporedne stopnje; vsi psihični procesi se razvijajo v vseh obdobjih; področja razvoja so prepletena; obstajajo kritična obdobja; "
          "individualne razlike so velike, a v mejah norm; povezanost razvoja, učenja in poučevanja (aktualni in potencialni razvoj); telesni razvoj poteka cefalokavdalno in proksimodistalno.",
          "Točkovanje enako kot pri 3.1."),
    ]),
    S("Petletniki na igrišču", [KUR], "Z oddelkom petletnikov se odpravljate na igrišče.", [
        P(2, "Navedite štiri področja dejavnosti iz Kurikuluma za vrtce in jim določite primerno dejavnost za čas bivanja na prostem.",
          "Štiri od: gibanje (žoga, igrala, tek, poskoki); jezik (poimenovanje igral, izštevanke); umetnost (risanje s kredami, rajalne igre); narava (vreme, spremembe na telesu ob gibanju); "
          "družba (igre s pravili); matematika (merjenje s koraki, oblike, orientacija).",
          "Štiri z dejavnostjo 2 točki; tri z dejavnostjo ali štiri brez 1."),
        P(2, "Zapišite tri načela uresničevanja ciljev Kurikuluma za vrtce, ki jih moramo upoštevati pri dejavnostih na igrišču.",
          "Tri od: omogočanje izbire in drugačnosti; zasebnost in intimnost; uravnoteženost; enake možnosti; multikulturalizem; horizontalna povezanost; sodelovanje z okoljem; razvojno-procesni pristop.", "Tri 2 točki, dve 1."),
    ]),
    S("Oblačila v vrtcu", [ZDR], "Na roditeljskem sestanku vzgojiteljica starše opomni na ustrezna oblačila otrok.", [
        P(1, "Navedite in pojasnite dve značilnosti ustreznih oblačil v igralnici.",
          "Dve od: naravni materiali (koža diha, vpijajo pot); ohlapna, elastična oblačila (lažje gibanje); brez trakov in gumbov (varnost, hitro oblačenje); ustrezna velikost.", ""),
        P(2, "Kdaj in kako je treba otroka preobleči? Opišite dve konkretni situaciji.",
          "Dve od: otrok se polula; polije se s pijačo; se zelo umaže in ima mokra ali lepljiva oblačila. Ravnanje: otroka slečemo (mu pomagamo), umijemo in oblečemo v čista rezervna oblačila.", ""),
        P(1, "Ali je uporaba umetnih materialov za oblačila otrok primerna? Odgovor utemeljite.",
          "Da (za zunanja oblačila), ker naravni materiali ne ščitijo pred vetrom in vodo.", "Samo popolna rešitev 1 točka. Za igralnico so primernejši naravni materiali (5.1)."),
    ]),
    S("Naja in čebelji pik", [ZDR], "Triletna Naja ima hudo alergijo na čebelji pik.", [
        P(2, "Kako se vzgojiteljica ustrezno pripravi na sprehod s takšno deklico? Navedite dva ukrepa.",
          "Dva od: vedno ima s seboj ustrezna zdravila; ima s seboj telefon; izogiba se krajem z veliko čebel (čebelnjak, cvetoče rastline).",
          "Eden od ukrepov mora biti zdravilo, sicer 1 točka."),
        P(2, "Kako mora ravnati vzgojiteljica, če do pika pride? Zapišite zaporedje treh ustreznih ukrepov.",
          "Da ustrezno zdravilo (injekcija ali tableta); otroka posede v polsedeč položaj; hladi mesto pika in ob dušenju pokliče zdravniško pomoč (112); po oskrbi napiše zapisnik in obvesti odgovorne in starše.",
          "Trije v pravilnem zaporedju 2 točki, brez zaporedja 1."),
    ]),
    S("Oče pred televizijo", [PED], "Oče ob prihodu domov sede pred televizijo in od otrok zahteva popolno tišino. Ob športnih prenosih glasno izraža mnenje, preklinja in kriči.", [
        P(3, "Kateri dejavnik, ki zmanjšuje vzgojno moč družine, je opisan v zgornjem primeru? Svoj odgovor utemeljite.",
          "Neustrezna komunikacija: destruktivna (prepovedi, graje, zahteva po brezpogojni poslušnosti) in nekulturna (kletvice, neprimerni izrazi, kričanje).",
          "Dejavnik in obe utemeljitvi 3 točke, z eno 2, brez utemeljitve 1."),
        P(1, "Za kateri vzgojni slog je značilen opisan primer?", "Represivni (avtoritarni, avtokratski).", ""),
        P(2, "Navedite še štiri dejavnike, ki lahko družini zmanjšujejo vzgojno moč.",
          "Štiri od: odtujeni odnosi; napačne vloge v družini; privilegiran položaj prvorojenca ali ločevanje po spolu; neenotna vzgoja; nezreli starši; otrok kot nadomestilo za starševski smisel; "
          "simbiotični odnosi; pretirana zaščitniškost.", "Štiri 2 točki, trije 1."),
    ]),
    S("Ambiciozna starša", [RAZ, PED], "Janez in Ana za svojega dveletnika zbirata ponudbe nogometnih šol, ker želita, da bi postal uspešen nogometaš.", [
        P(1, "Poimenujte razvojno značilnost otroka, na katero računata starša, in navedite dve njeni posebnosti.",
          "Elastičnost (gnetljivost, plastičnost). Dve od: otrok je duševno zelo gnetljiv; dovzeten za vtise iz okolja; hiter razvoj sposobnosti; dojemljiv za kulturne vplive; z leti se manjša.",
          "Ime in dve posebnosti 1 točka."),
        P(2, "Poimenujte še štiri razvojne značilnosti predšolskega otroka.",
          "Štiri od: biološki primanjkljaj, sugestibilnost, čustvenost, čutnost, duševna ranljivost, motiviranost in radovednost, usmerjenost v igro.", "Štiri 2 točki, tri 1."),
        P(1, "V katero vrsto izobraževanja sodijo nogometne šole?", "Neformalno izobraževanje.", "Ne vodi do javno veljavne izobrazbe."),
    ]),
]
