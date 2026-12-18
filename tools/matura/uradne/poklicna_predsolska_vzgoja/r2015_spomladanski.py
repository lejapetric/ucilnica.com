# Vzgoja predšolskega otroka, poklicna matura, spomladanski rok 2015 (P151-S310-1-1 in 1-2, 10. junij 2015). Naloge RIC, rešitve po
# navodilih za ocenjevanje P151-S310-1-3; razlage so naše. Do leta 2019 je izpit imel dve izpitni poli. Izbire A, B, C, Č so tu A–D.
LETO, ROK = 2015, "spomladanski"
DATUM = "sreda, 10. junij 2015"
MINUT = (30, 60)
TOCKE = (30, 40)
RIC = {
    "pola1": "https://www.ric.si/mma/p151-s310-1-1/2015100813274998/?m=1444303669",
    "pola2": "https://www.ric.si/mma/p151-s310-1-2/2015100813275058/?m=1444303670",
    "ocenjevanje": "https://www.ric.si/mma/p151-s310-1-3/2015100813275182/?m=1444303671",
}

PED, RAZ, KUR, IGR, ZDR = "pvo_pedagogika", "pvo_razvoj", "pvo_kurikulum", "pvo_igra", "pvo_zdravje"

POLA1 = [
    M(KUR, "Kurikulum za vrtce je", ["nacionalni zakon.", "nacionalni priročnik.", "nacionalni pravilnik.", "nacionalni dokument."], "D", "Kurikulum za vrtce je nacionalni dokument, ne zakon ali pravilnik."),
    M(PED, "Restitucija kot vzgojna metoda je", ["prostovoljno posredovanje v primeru spora.", "obvezno posredovanje v primeru spora.", "poravnava oziroma nadomestitev škode.", "vzgajanje z dobrim vzgledom."], "C", "A opisuje mediacijo."),
    M(ZDR, "Roke si v vrtcu razkužimo", ["čim večkrat.", "pred kosilom.", "po dejavnosti.", "po previjanju otroka."], "D",
      "Razkuževanje je namenjeno stiku s kužnim materialom; sicer roke umivamo z milom."),
    M(RAZ, "V raziskavi razvoja govora so raziskovalci 5 let spremljali skupino otrok, rojenih v istem mesecu. Pristop, ki so ga uporabili, imenujemo", ["longitudinalni.", "transverzalni.", "progresivni.", "regresivni."], "A", "Longitudinalni pristop isto skupino spremlja dalj časa; transverzalni (prečni) primerja različne starostne skupine v istem trenutku."),
    M(PED, "Katero delo je napisal Jan Amos Komensky?", ["Tabula rasa.", "Velika didaktika.", "Emil ali o vzgoji.", "Obča pedagogika."], "B", "Emil je Rousseaujev, Obča pedagogika Herbartova, tabula rasa je Lockov pojem."),
    M(KUR, "V kombiniranem oddelku sta strokovni delavki dnevno skupaj najmanj", ["4 ure.", "5 ur.", "6 ur.", "7 ur."], "B", "RIC prizna B ali A."),
    M(PED, "Katera vzgojna sredstva so značilna za popustljivi vzgojni slog?", ["Utemeljene nagrade.", "Hude telesne kazni in zastraševanja.", "Nizke zahteve in nizka pričakovanja.", "Jasno postavljena pravila in posledice kršitev."], "C", "Za popustljivi (permisivni) slog so značilni malo pravil, nizke zahteve in nizka pričakovanja do otroka."),
    M(RAZ, "Komponento temperamenta, ki opisuje rednost bioloških funkcij, imenujemo", ["odkrenljivost.", "moč odzivanja.", "prag odzivnosti.", "ritmičnost."], "D", "Ritmičnost je komponenta temperamenta, ki opisuje rednost bioloških funkcij (spanje, hranjenje, izločanje)."),
    M(PED, "Tina je uspešno končala srednjo šolo. Katero vrsto izobraževanja je zaključila?", ["Formalno izobraževanje.", "Informalno izobraževanje.", "Formativno izobraževanje.", "Neformalno izobraževanje."], "A", "Srednja šola je formalno izobraževanje, ker poteka po javno veljavnem programu in se konča z javno listino."),
    K(RAZ, 7, "DA ali NE? (1) Globinski vid se dobro razvije šele ob koncu drugega leta starosti. (2) Vigotsky pravi, da je mišljenje ponotranjeni govor. "
      "(3) Otrok mora imeti svoje ležišče označeno z imenom ali znakom. (4) Primeri dejavnosti se dopolnjujejo skozi celotno predšolsko obdobje. "
      "(5) V heterogenem oddelku so otroci obeh starostnih skupin. (6) Otroci v javnih vrtcih lahko izražajo svojo versko pripadnost. (7) Pri pohvali čakamo na izjemne rezultate in vzorno obnašanje.",
      "(1) NE, (2) DA, (3) DA, (4) DA, (5) NE, (6) DA, (7) NE",
      "(1) globinski vid se razvije že v prvem letu (vizualni prepad). (5) to je kombinirani oddelek. (7) pohvalimo tudi napredek in trud."),
    K(PED, 1, "Če na otroka vplivamo z besedo, je to ___ vzgoja.", "neposredna", ""),
    K(RAZ, 2, "Navezanost v prvih dveh letih se razvija v štirih stopnjah. Prvo stopnjo imenujemo stopnja ___. V drugi stopnji pa se pojavi tudi ___, kar pomeni strah pred ločitvijo od staršev.",
      "pred navezanostjo; separacijska anksioznost (strah pred izgubo)",
      "RIC prizna tudi, če kandidat namesto drugega pojma poimenuje drugo ali tretjo stopnjo. Separacijska anksioznost je značilnejša za tretjo stopnjo (jasna navezanost)."),
    K(ZDR, 2, "Varna vrata v igralnici se odpirajo ___ in imajo zaščito proti ___.", "navzven; priščipnjenju (stisnjenju) prstov", ""),
    K(KUR, 2, "Javni vrtec redno izvaja naslednje programe: ___, ___ in ___.", "dnevni, poldnevni in krajši (skrajšani) program", "Trije 2 točki, dva 1."),
    K(RAZ, 2, "Ko so otroci svoj govor ali pripoved sposobni prilagoditi poslušalcem, tak govor imenujemo ___. Če pa v govoru uporabljajo poenostavljene, bolj otroške besede, to imenujemo ___.",
      "socialni govor; govor, prilagojen otroku (otroški govor)", "RIC ne prizna »otročji govor« ali »bebljanje«."),
    K(ZDR, 2, "Opiši, kaj pomeni hranilna vrednost obroka?",
      "Obrok vsebuje vse potrebne hranilne snovi: beljakovine, ogljikove hidrate, maščobe, vitamine, minerale in vodo.", ""),
    K(PED, 1, "Navedite dve značilnosti formalne skupine.",
      "Dve od: otroci so vanjo dodeljeni; praviloma se prej ne poznajo; struktura je predpisana od zunaj.", ""),
    K(RAZ, 1, "Kaj je instrumentalna agresivnost?", "Agresivnost, katere namen je pridobiti predmet (igračo), privilegij ali prostor.", "Prizna se tudi opis na primeru."),
    K(RAZ, 1, "Navedite dve dejavnosti ali spretnosti, kjer se kaže stranskost ali ročnost.",
      "Dve od: roka (pisanje, likanje), oko (gledanje skozi fotoaparat, mikroskop), noga (odrivna noga pri skoku), uho (telefoniranje).", ""),
]

POLA2 = [
    S("Intimna higiena malčkov", [ZDR], "Delate v skupini otrok, starih 1 do 2 leti.", [
        P(3, "Po korakih (zaporedju) opišite, kako poteka skrb za njihovo intimno higieno.",
          "Štiri od: pripravimo previjalno mizo; otroka ves čas nadzorujemo; čistimo z vlažno bombažno krpico; kožo osušimo; namestimo čisto plenico, ne pretesno. "
          "Razlika: pri deklicah brišemo od zgoraj navzdol (od spredaj nazaj) in ne razpiramo sramnih ustnic; pri dečkih obrišemo trebuh do popka in kožne gube okrog spolovila.",
          "Štirje koraki 2 točki, razlika med dečkom in deklico 1 točka."),
        P(1, "Od česa je odvisna velikost plenic, ki jih uporabimo?", "Od teže otroka.", ""),
    ]),
    S("Miha se udari v glavo", [ZDR], "Na igrišču Miha pade in se udari v glavo; pojavi se buška.", [
        P(3, "V šestih korakih opišite, kaj mora storiti vzgojiteljica.",
          "Šest od: otroka pomiri; na buško položi hladen obkladek in ga menja; ne uporablja krem in mazil; preveri, ali je izgubil zavest (sum na pretres možganov); opazuje ga do konca dneva in zapisuje; napiše zapisnik; obvesti starše.",
          "Šest 3 točke, pet ali štiri 2, trije 1."),
        P(1, "Navedite pet podatkov, ki jih mora vsebovati zapisnik o dogodku.",
          "Pet od: kdo, kje, kdaj (datum, ura), vzrok in vrsta poškodbe, opis nesreče, ukrepanje vzgojitelja, podpis.", ""),
    ]),
    S("Aleš in barvice", [RAZ], "Štiriletni Aleš naj bi barvice zložil po velikosti in barvi. Tri mu uspe zložiti, s četrto in peto ima težave.", [
        P(1, "Poimenujte značilnost mišljenja, ki je opisana v primeru.", "Seriacija (urejanje po vrstnem redu) ali centracija.",
          "Samo »predoperativna stopnja« se ne prizna."),
        P(2, "Navedite in opišite še dve značilnosti mišljenja predšolskega otroka.",
          "Dve od: predpojmi; egocentrizem; animizem; artificializem; finalizem; realizem; ireverzibilnost; odsotnost konzervacije; klasifikacija le po enem kriteriju.",
          "Dve z opisom 2 točki, ena z opisom ali dve brez opisa 1."),
        P(2, "Z dvema primeroma pojasnite, kako lahko starši in vzgojiteljica spodbudno vplivajo na razvoj otrokovega mišljenja.",
          "Dva od: omogočijo igro z različnimi materiali (kocke, plastelin, papir); postavljajo vprašanja, na katera otrok sam išče odgovor (zakaj se avto premika, ali je mravlja živa); delajo poskuse (prelivanje vode, oblikovanje plastelina).", ""),
    ]),
    S("Mateja in shujševalna kura", [RAZ, ZDR], "Mateja je v četrtem mesecu nosečnosti. Moti jo pridobivanje maščob, zato razmišlja o hitri shujševalni kuri.", [
        P(1, "Kako imenujemo škodljive dejavnike, ki v predrojstvenem obdobju vplivajo na razvoj otroka?", "Teratogeni dejavniki.", ""),
        P(2, "Pojasnite, kako bi lahko Matejina odločitev vplivala na razvoj otroka.",
          "Dve od: nižja porodna teža; podhranjenost lahko vodi v splav; telesne napake; napake v delovanju živčnega sistema; kasnejše težave v spoznavnem razvoju.", ""),
        P(4, "S pomočjo primerov pojasnite dve zakonitosti delovanja škodljivih dejavnikov.",
          "Dve od: učinek je največji v kritičnem obdobju (npr. na srce v embrionalnem obdobju); vsak dejavnik učinkuje specifično (rdečke na različne dele telesa); učinek je odvisen od genotipa matere in otroka; "
          "en dejavnik lahko poveča učinek drugega (podhranjenost in zdravila); različni dejavniki lahko povzročijo isto napako (gluhost zaradi rdečk ali kinina); daljša in močnejša izpostavljenost pomeni večjo verjetnost napak.",
          "Dve s primeroma 4 točke, dve in en primer 3, ena s primerom ali dve brez 2, ena 1."),
    ]),
    S("Na igrišče", [KUR], "Z oddelkom drugega starostnega obdobja (3–5 let) se odpravljate na igrišče.", [
        P(3, "S tremi koraki (elementi) predstavite potek prehoda iz igralnice na igrišče.",
          "Tri od: prehod poteka mirno, brez hitenja; otroci gredo v garderobo po skupinah; starejši pomagajo mlajšim pri oblačenju; ena strokovna delavka gre s prvo skupino na igrišče in počaka na ostale.", ""),
        P(3, "Pojasnite tri načela oziroma smernice, ki jih moramo upoštevati pri organizaciji dejavnosti na vrtčevskem igrišču.",
          "Tri od: otrokom ponudimo sredstva za športne in druge igre; otroci se vključijo v vodeno dejavnost ali igre po želji; delavka, ki ne vodi dejavnosti, nevsiljivo nadzira in skrbi za varnost; delavki nudita podporo.", ""),
    ]),
    S("Stimulativna igralnica", [KUR], "", [
        P(4, "S štirimi primeri pojasnite, kako uredimo igralnico v vrtcu za otroke drugega starostnega obdobja, da ustreza kriteriju stimulativnosti prostora.",
          "Štiri od: tematski kotički in kotiček za umik; vsaj en fleksibilen kotiček; stene odražajo vsebino dela; panoji in police za izdelke, ki jih urejajo otroci; igrače pregledno urejene v višini otrokovih oči.", "Vsak primer 1 točka."),
    ]),
    S("Prvi vstop v vrtec", [PED], "Za otroka, ki prvič vstopa v vrtec, je to velik izziv.", [
        P(2, "Zapišite dve priporočili, kako naj poteka ustrezna priprava otroka na vrtec v družini.",
          "Dve od: z otrokom obiščejo vrtec in si ogledajo prostore; pogovarjajo se o igri, igračah in otrocih v vrtcu; otroka občasno zaupajo znani osebi.", ""),
        P(2, "Opišite tri naloge vzgojiteljice ob uvajanju novinca v oddelek.",
          "Podpira občutek varnosti (dotik, nasmeh, ime); mu priskoči na pomoč v težavah; izbira dejavnosti, ob katerih doživi veselje in uspeh.", "Tri 2 točki, dve 1."),
        P(2, "Navedite štiri težave, ki se lahko pojavijo v uvajalnem obdobju.", "Otroci ob ločitvi jokajo, so nemirni, prestrašeni, lahko zbolijo, odklanjajo vrtec in starše.", ""),
    ]),
    S("Priprava na izlet", [PED], "Vzgojiteljica v pripravi na izlet v naravo natančno opiše rastline in živali, ki jih bodo opazovali.", [
        P(1, "Kako imenujemo ta del priprave?", "Vsebinska priprava.", ""),
        P(1, "Navedite še tri pomembne elemente (sestavine), ki jih mora vzgojiteljica vključiti v svojo pripravo.", "Metodična (cilji, metode), organizacijska in tehnična priprava.", ""),
        P(2, "Pojasnite tri področja dela in naloge pomočnice vzgojiteljice v skupini.",
          "Sodeluje pri pripravi, načrtovanju in izvajanju vzgojnega dela; sodeluje pri dogovorih s starši o postopnem uvajanju; sodeluje pri dogovorih s starši o organizaciji življenja v vrtcu.",
          "Vsak odgovor mora biti na kratko opisan; tri 2 točki, dva 1."),
    ]),
]
