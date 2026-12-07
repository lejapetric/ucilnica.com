# Kmetijstvo kot drugi predmet poklicne mature (kmetijsko-podjetniški tehnik), po predmetnem
# izpitnem katalogu in poročilu DPK 2026: izpitna pola 1 (20 točk, 30 minut), izpitna pola 2
# (20 točk, 60 minut), ustni izpit.
from predmeti_pm import P, D, T

PREDMET = dict(
    ime="Kmetijstvo",
    rod="kmetijstva",
    osnova="biologija",
    opis="Kmetijstvo kot drugi predmet poklicne mature za kmetijsko-podjetniške tehnike: pridelava poljščin, krmnih rastlin in vrtnin, sadjarstvo in vinogradništvo, reja živali, varstvo rastlin, svetovanje, podjetništvo in trženje ter trajnostni razvoj.",
    kartica="Drugi predmet za kmetijsko-podjetniške tehnike: poljedelstvo, vrtnine, sadje in vino, živinoreja, varstvo rastlin, trženje.",
    sklopi={
        1: ("Rastlinska pridelava", "Tla in gnojenje, poljščine, krmne rastline, vrtnine, sadje in vinska trta."),
        2: ("Živinoreja", "Prehrana in reja govedi, prašičev, drobnice in perutnine."),
        3: ("Varstvo rastlin in trajnostni razvoj", "Škodljivi organizmi, FFS, integrirano in ekološko kmetovanje."),
        4: ("Vodenje kmetije, prodaja in svetovanje", "Kalkulacije, poslovni izid, trženje in svetovanje kupcem."),
    },
    meta=[("2", "Izpitni poli"), ("30 + 60", "Minut"), ("20 + 20", "Točk pisno"), ("2.", "Predmet PM")],
    izpit=[
        "Kmetijstvo je <strong>drugi predmet</strong> poklicne mature v programu <strong>kmetijsko-podjetniški tehnik</strong>. Izpit ima pisni in ustni del.",
        "<strong>Izpitna pola 1</strong> (30 minut, 20 točk): krajše naloge iz vseh modulov. <strong>Izpitna pola 2</strong> (60 minut, 20 točk): strukturirane naloge ob primeru kmetije: tehnologija pridelave ali reje, izračuni (gnojenje, krmni obrok, kalkulacija), svetovanje. Dovoljeno je žepno računalo.",
        "<strong>Ustni izpit</strong>: vprašanja iz modulov Prodaja in svetovanje v kmetijstvu, Vodenje del na kmetijskem gospodarstvu, Varstvo rastlin, Podjetništvo in trženje ter Trajnostni razvoj.",
    ],
    pole_opis="Vadbene pole v zgradbi poklicne mature: izpitna pola 1 s krajšimi nalogami in izpitna pola 2 s strukturiranimi nalogami ob primeru kmetije.",
    katalog=("Predmetni izpitni katalog za poklicno maturo, kmetijstvo", "https://www.ric.si/poklicna-matura/predmeti/drugi-predmet/"),
    dodatek=" Dovoljeno je žepno računalo.",
)

POGLAVJA = [
    P(1, "kme_tla_gnojenje", "Tla in gnojenje", "Lastnosti tal, humus, pH, hranila, organska in mineralna gnojila, gnojilni načrt, nitratna direktiva.",
      "Rodovitna tla in pravilno gnojenje so osnova vsake pridelave.",
      ["pozna sestavo in lastnosti tal (tekstura, struktura, pH, humus),", "pozna makro in mikro hranila ter znake pomanjkanja,", "izračuna potrebo po gnojilu iz analize tal in vsebnosti hranil v gnojilu."],
      "obe poli (izračun gnojenja) in ustni izpit.",
      ["Pozabiš, da NPK 15-15-15 pomeni 15 % N, P₂O₅ in K₂O.", "Gnojevko razvažaš na zamrznjena tla.", "Apnenje brez meritve pH."],
      [D("Tla in hranila", "Lastnosti, hranila.", """
Tla: mineralni delci (pesek, melj, glina), humus, voda, zrak, organizmi. **Tekstura**: peščena (prepustna, topla), ilovnata (najboljša), glinena (težka, zadržuje vodo). **pH**: večina rastlin 6–7; kisla tla apnimo.

| Hranilo | Vloga | Pomanjkanje |
| N (dušik) | rast, zelena masa | bledo rumeni spodnji listi |
| P (fosfor) | korenine, cvetenje | vijoličasti listi |
| K (kalij) | odpornost, kakovost | ožig robov listov |
| Mg, Ca, S | klorofil, celične stene | kloroza med žilami (Mg) |
| mikrohranila | B, Fe, Zn, Mn | razne kloroze, deformacije |""",
         T("Prepoznaj pomanjkanje", "Spodnji listi koruze so svetlo rumeni od konice po sredini. Katero hranilo manjka?", "»znaki pomanjkanja«.", "hranila",
           ("Lega simptoma.", "Spodnji (starejši) listi → mobilno hranilo."),
           ("Vzorec.", "Rumenenje v obliki črke V od konice."),
           ("Hranilo in ukrep.", "Dušik; dognojevanje z KAN."))),
       D("Gnojila in gnojilni načrt", "Organska, mineralna, izračun.", """
**Organska gnojila**: hlevski gnoj, gnojevka, gnojnica, kompost, zeleni podor. **Mineralna**: enojna (KAN 27 % N, urea 46 % N, superfosfat, kalijeva sol) in sestavljena (NPK 15-15-15, 7-20-30).

> **Potrebna količina gnojila** = potreba po hranilu [kg/ha] / delež hranila v gnojilu.

Nitratna direktiva in uredba: omejitev 170 kg N/ha iz živinskih gnojil letno, prepoved gnojenja na zamrznjena, zasnežena, razmočena tla in v zimskem obdobju, varovalni pasovi ob vodah.""",
         T("Izračunaj gnojilo", "Pšenica potrebuje 60 kg N/ha dognojevanja. Koliko KAN (27 % N) na 2,5 ha?", "»količina gnojila«.", "gnojenje",
           ("Na hektar.", "60/0,27 = 222 kg KAN/ha."),
           ("Za površino.", "222 · 2,5 = 555 kg."),
           ("Pakiranje.", "≈ 11 vreč po 50 kg.")))]),

    P(1, "kme_poljscine_krma", "Poljščine in krmne rastline", "Kolobar, obdelava tal, setev, žita, koruza, oljnice, krompir, travinje, silaža, seno.",
      "Tehnologija pridelave najpomembnejših poljščin in krme.",
      ["pozna kolobar in obdelavo tal ter izračuna setveno normo,", "pozna tehnologijo pridelave žit, koruze, krompirja in oljnic,", "pozna travinje, pripravo sena in silaže."],
      "obe poli in ustni izpit.",
      ["Setveno normo računaš brez kalivosti in čistoče.", "Koruzo za silažo pospraviš prepozno (preveč suhe snovi).", "Monokultura brez kolobarja."],
      [D("Poljščine", "Kolobar, setev, tehnologije.", """
**Kolobar**: menjava poljščin (žita – okopavine – metuljnice) zmanjša bolezni in plevele, izboljša tla. Obdelava: oranje ali ohranitvena obdelava, priprava setvenice.

> **Setvena norma** [kg/ha] = število zrn/m² · masa 1000 zrn [g] / (uporabna vrednost [%]); uporabna vrednost = kalivost · čistoča / 100.

| Poljščina | Setev | Posebnosti |
| ozimna pšenica | oktober, 450–550 zrn/m² | dognojevanje z N spomladi |
| koruza | april–maj, 7–9 rastlin/m² | silaža ali zrnje |
| krompir | april, gomolji | osipanje, krompirjeva plesen |
| oljna ogrščica | konec avgusta | |""",
         T("Setvena norma", "Pšenica: 500 zrn/m², masa 1000 zrn 45 g, kalivost 95 %, čistoča 98 %. Setvena norma?", "»setvena norma«.", "setev",
           ("Uporabna vrednost.", "95 · 98 /100 = 93,1 %."),
           ("Norma.", "500 · 45 / 93,1 ≈ 242 kg/ha."),
           ("Za 3 ha.", "≈ 726 kg semena."))),
       D("Krmne rastline", "Travinje, seno, silaža.", """
**Travinje**: travniki (košnja) in pašniki; trave in metuljnice (detelje – dušik iz zraka). Kakovost krme je največja v začetku latenja trav (ali brstenju metuljnic).

- **seno**: sušenje na polju do 85 % suhe snovi, nevarnost dežja in izgub listov,
- **silaža**: mlečnokislinsko vrenje brez zraka; travna silaža (35–40 % SS, ovelo), koruzna silaža (30–35 % SS, voščena zrelost); dobro tlačenje in prekrivanje,
- **senaža**, bale v foliji.""",
         T("Priprava koruzne silaže", "Kdaj in kako pripraviš koruzno silažo?", "»silaža«.", "silaža",
           ("Čas spravila.", "Voščena zrelost, 30–35 % suhe snovi."),
           ("Siliranje.", "Sesekljaj, hitro polni silos, tlači."),
           ("Zaprtje.", "Prekrij s folijo in obteži; odpiranje po 6 tednih.")))]),

    P(1, "kme_vrtnine_sadje_vino", "Vrtnine, sadje in vinska trta", "Pridelava vrtnin, zavarovani prostori, sadni vrt, rez, obiranje, vinograd, trgatev, osnove kletarjenja.",
      "Intenzivne panoge z visoko dodano vrednostjo.",
      ["pozna tehnologijo pridelave vrtnin na prostem in v zavarovanih prostorih,", "pozna zasnovo sadovnjaka, podlage, rez in varstvo sadnega drevja,", "pozna vinogradniška dela, trgatev in osnove predelave grozdja v vino."],
      "obe poli in ustni izpit.",
      ["Sadike paradižnika presadiš pred koncem pozebe.", "Zimska rez breskve kot jablane (breskev rodi na enoletnem lesu).", "Trgatev brez merjenja sladkorja (°Oe)."],
      [D("Vrtnine", "Pridelava in zavarovani prostori.", """
Skupine: plodovke (paradižnik, paprika, kumare), kapusnice, korenovke, čebulnice, solatnice, stročnice. Vzgoja sadik, presajanje po ledenih možeh (sredina maja), zastirka, namakanje kapljično.

**Zavarovani prostori**: rastlinjaki in tuneli – zgodnejša pridelava, nadzor temperature in vlage, hidroponika. Kolobar v vrtu: ne sadi iste družine na isto mesto več let.""",
         T("Načrtuj pridelavo paradižnika", "Opiši pridelavo paradižnika v plastenjaku.", "»tehnologija pridelave«.", "vrtnine",
           ("Sadike.", "Setev februarja, presajanje aprila v ogrevan ali maja v neogrevan plastenjak."),
           ("Nega.", "Opora, zalistanje, kapljično namakanje in fertirigacija."),
           ("Varstvo.", "Zračenje proti plesni, rumene lepljive plošče, biotično varstvo.")))
       , D("Sadjarstvo in vinogradništvo", "Sadovnjak, vinograd, vino.", """
**Sadovnjak**: izbira lege, sorte in **podlage** (šibka M9 za gost nasad), gojitvena oblika (vretenast grm), rez (zimska in poletna), redčenje plodov, toča mreže, obiranje ob tehnološki zrelosti, skladiščenje v ULO hladilnicah.

**Vinograd**: gojitvene oblike (enošparonski guyot), zimska rez, zelena dela (pletev, vršičkanje), varstvo (peronospora, oidij). **Trgatev** po merjenju sladkorne stopnje (°Oe, refraktometer). Predelava: belo vino – stiskanje, razsluzevanje, vrenje mošta; rdeče – maceracija na tropinah.""",
         T("Določi čas trgatve", "Kako ugotoviš, da je grozdje zrelo za trgatev?", "»trgatev«.", "vinogradništvo",
           ("Sladkor.", "Refraktometer: npr. 80–90 °Oe za kakovostno belo vino."),
           ("Kislina in okus.", "Skupne kisline, okus jagod, rjave peške."),
           ("Zdravstveno stanje.", "Pri gnilobi zgodnejša trgatev.")))]),

    P(2, "kme_zivinoreja", "Živinoreja", "Pasme, prehrana, krmni obrok, reja govedi, prašičev, drobnice in perutnine, dobrobit živali.",
      "Reja domačih živali za mleko, meso in jajca.",
      ["pozna pasme in usmeritve reje govedi, prašičev, drobnice in perutnine,", "sestavi preprost krmni obrok iz potreb in vsebnosti krme,", "pozna razmnoževanje, hlevsko tehnologijo in dobrobit živali."],
      "obe poli (krmni obrok) in ustni izpit.",
      ["Prežvekovalcem daješ preveč koncentrata (acidoza).", "Pri krmnem obroku pozabiš na suho snov.", "Lisasta pasma je kombinirana, ne izključno mlečna."],
      [D("Pasme in reja", "Govedo, prašiči, drobnica, perutnina.", """
| Vrsta | Pasme in usmeritve |
| govedo | mlečne: črno-bela (holštajn), rjava; kombinirana: lisasta; mesne: limuzin, šarole; avtohtona: cikasto |
| prašiči | landrace, large white, krškopoljski (avtohtoni) |
| drobnica | ovce (jezersko-solčavska, istrska pramenka), koze (srnasta, sanska) |
| perutnina | nesnice, brojlerji; štajerska kokoš |

Govedo: brejost ~280 dni, telitev, laktacija ~305 dni, presušitev. Prašiči: brejost 114 dni (3 mesece, 3 tedne, 3 dni). Hlevi: privezi ali prosta reja, molzišče, gnojišče, dobrobit (prostor, svetloba, zrak).""",
         T("Načrtuj laktacijo", "Krava je telila 1. marca. Kdaj jo osemeniš in kdaj presušiš?", "»laktacija«, »osemenitev«.", "govedoreja",
           ("Osemenitev.", "60–80 dni po telitvi → maj."),
           ("Naslednja telitev.", "≈ 280 dni po osemenitvi → februar naslednje leto."),
           ("Presušitev.", "6–8 tednov pred telitvijo → december.")))
       , D("Prehrana živali", "Krma, krmni obrok.", """
Krma: voluminozna (seno, silaža, paša) in močna (koncentrati: žita, sojine tropine). Prežvekovalci potrebujejo veliko strukturne vlaknine; vampni mikroorganizmi prebavijo celulozo.

> **Krmni obrok**: potrebe živali (vzdrževanje + proizvodnja) za energijo (NEL, MJ) in beljakovine (g) pokrijemo s krmo; računamo na **suho snov**.

Primer: krava 650 kg za 25 kg mleka potrebuje ~120 MJ NEL; zaužije ~20 kg SS.""",
         T("Krmni obrok", "Krava potrebuje 120 MJ NEL. Seno (5,5 MJ/kg SS) da 8 kg SS, silaža (6,4 MJ/kg SS) 9 kg SS. Koliko koncentrata (7,8 MJ/kg SS)?", "»krmni obrok«.", "prehrana živali",
           ("Energija iz voluminozne krme.", "8 · 5,5 + 9 · 6,4 = 44 + 57,6 = 101,6 MJ."),
           ("Primanjkljaj.", "120 − 101,6 = 18,4 MJ."),
           ("Koncentrat.", "18,4/7,8 ≈ 2,4 kg SS (≈ 2,7 kg sveže pri 88 % SS).")))]),

    P(3, "kme_varstvo_rastlin", "Varstvo rastlin", "Bolezni, škodljivci, pleveli, fitofarmacevtska sredstva, odmerjanje, varno delo, integrirano varstvo.",
      "Varstvo rastlin ohranja pridelek in mora biti varno za ljudi in okolje.",
      ["prepozna pomembne bolezni, škodljivce in plevele,", "izbere in odmeri fitofarmacevtsko sredstvo ter upošteva karenco,", "pozna varno delo s FFS, škropilnice in načela integriranega varstva."],
      "obe poli in ustni izpit (svetovanje o FFS).",
      ["Karenco zamenjaš z delovnim časom.", "Odmerek na ha ne preračunaš na rezervoar.", "Škropiš med cvetenjem z insekticidom, nevarnim za čebele."],
      [D("Škodljivi organizmi", "Bolezni, škodljivci, pleveli.", """
| Skupina | Primeri | Ukrepi |
| glivične bolezni | krompirjeva plesen, peronospora vinske trte, škrlup jablane, rje žit | fungicidi, odporne sorte, kolobar |
| bakterijske, virusne | hrušev ožig, virusi krompirja | higiena, zdrav sadilni material |
| škodljivci | koloradski hrošč, listne uši, koruzni hrošč, jabolčni zavijač | insekticidi, feromonske vabe, koristni organizmi |
| pleveli | ambrozija, navadna kostreba, ščir | herbicidi, mehansko, zastirke |

**Integrirano varstvo**: preventiva (kolobar, sorte), spremljanje (prag škodljivosti, prognoza), nekemični ukrepi najprej, kemični le, ko je potrebno.""",
         T("Svetuj ukrep", "Kmet opazi koloradske hrošče na krompirju. Kaj svetuješ?", "»svetovanje«, »škodljivec«.", "varstvo rastlin",
           ("Spremljanje.", "Preveri prag (ličinke na rastlinah)."),
           ("Ukrep.", "Insekticid, registriran za krompir, menjava aktivnih snovi (odpornost)."),
           ("Opozorila.", "Karenca, zaščitna oprema, ne v vetru.")))
       , D("FFS in odmerjanje", "Uporaba, varnost.", """
**FFS** (fitofarmacevtska sredstva): registrirana v Sloveniji; na etiketi: aktivna snov, odmerek, karenca, delovna karenca, opozorila. Uporabnik potrebuje **izkaznico** o usposabljanju; škropilnica redno pregledana.

> **Odmerek v rezervoar** = odmerek na ha · površina, ki jo poškropimo z enim rezervoarjem (= prostornina rezervoarja / poraba vode na ha).

**Karenca**: dnevi od zadnje uporabe do spravila. Varstvo čebel: ne škropi cvetočih rastlin z nevarnimi sredstvi, škropi zvečer. Prazna embalaža trikrat sprana, v zbiranje.""",
         T("Odmerek v rezervoar", "Odmerek 1,5 L/ha, poraba vode 300 L/ha, rezervoar 600 L. Koliko sredstva na rezervoar?", "»odmerek«, »rezervoar«.", "odmerjanje FFS",
           ("Površina na rezervoar.", "600/300 = 2 ha."),
           ("Sredstvo.", "1,5 · 2 = 3 L."),
           ("Priprava.", "Polovica vode, sredstvo, mešanje, dolij do 600 L.")))]),

    P(3, "kme_trajnostni_razvoj", "Trajnostni razvoj in ekološko kmetovanje", "Vplivi kmetijstva na okolje, ekološko in integrirano kmetovanje, biodiverziteta, podnebne spremembe, KOPOP, kmetijska politika.",
      "Kmetijstvo mora pridelati hrano in hkrati varovati okolje.",
      ["pozna vplive kmetijstva na vode, tla, zrak in biodiverziteto,", "primerja konvencionalno, integrirano in ekološko kmetovanje,", "pozna skupno kmetijsko politiko EU in ukrepe za trajnostno kmetovanje."],
      "obe poli in ustni izpit.",
      ["Ekološko kmetovanje brez certifikata prodajaš kot ekološko.", "Biodiverziteto omejiš na čebele.", "Pozabiš na erozijo in zbitost tal."],
      [D("Vplivi in sistemi kmetovanja", "Okolje, ekološko kmetovanje.", """
Vplivi: nitrati in FFS v podtalnici, erozija, zbitost tal, toplogredni plini (metan iz prebave prežvekovalcev, N₂O iz gnojil), izguba habitatov.

| Sistem | Značilnosti |
| konvencionalni | mineralna gnojila, FFS po potrebi |
| integrirani | kolobar, analiza tal, pragovi škodljivosti, omejitve |
| ekološki | brez sintetičnih gnojil in FFS ter GSO, kolobar z metuljnicami, dobrobit živali, kontrola in certifikat (znak EU) |

Podnebne spremembe: suše, toča, nove bolezni → namakanje, odporne sorte, zavarovanje.""",
         T("Preusmeritev v ekološko", "Kaj mora narediti kmetija, ki želi prodajati ekološko mleko?", "»ekološko«.", "ekološko kmetovanje",
           ("Prijava.", "Kontrolna organizacija, preusmeritveno obdobje."),
           ("Pravila.", "Ekološka krma, paša, brez sintetičnih FFS in gnojil."),
           ("Certifikat in znak.", "Po preusmeritvi znak EU za ekološko pridelavo.")))
       , D("Kmetijska politika", "SKP, podpore, KOPOP.", """
**Skupna kmetijska politika (SKP)**: neposredna plačila (I. steber) in razvoj podeželja (II. steber). Pogojenost: dobro kmetijsko in okoljsko stanje. Ukrepi za okolje in podnebje (intervencije KOPOP), ekološko kmetovanje, mladi prevzemniki, naložbe.

Krajevne posebnosti: kmetije na območjih z omejenimi možnostmi (hribovite), dopolnilne dejavnosti (predelava, turizem).""",
         T("Pridobi podporo", "Mlad prevzemnik kmetije želi kupiti traktor. Kje išče podporo?", "»podpore«.", "SKP",
           ("Ukrep.", "Razvoj podeželja: pomoč mladim kmetom, naložbe v kmetijska gospodarstva."),
           ("Pogoji.", "Poslovni načrt, izobrazba, starost do 40 let."),
           ("Postopek.", "Javni razpis ARSKTRP, svetovalec kmetijske svetovalne službe.")))]),

    P(4, "kme_vodenje_trzenje", "Vodenje kmetije, prodaja in svetovanje", "Kalkulacije, pokritje, poslovni izid kmetije, trženje kmetijskih pridelkov, neposredna prodaja, svetovanje kupcem v kmetijski trgovini.",
      "Kmetija je podjetje: računa stroške, trži in svetuje.",
      ["izdela kalkulacijo pokritja za pridelek ali rejo,", "pozna trženjske poti in oblike neposredne prodaje, znake kakovosti,", "svetuje kupcem o semenu, gnojilih, FFS, krmi in strojih."],
      "izpitna pola 2 (kalkulacija) in ustni izpit.",
      ["Pokritje zamenjaš z dobičkom (fiksni stroški niso odšteti).", "Pri svetovanju o FFS ne vprašaš po kulturi in površini.", "Neposredna prodaja brez registracije dejavnosti."],
      [D("Kalkulacije", "Pokritje, poslovni izid.", """
> **Pokritje** = prihodki − spremenljivi stroški. **Poslovni izid** = pokritje − stalni stroški.

Spremenljivi stroški: seme, gnojila, FFS, gorivo, krma, veterinar. Stalni: amortizacija strojev in objektov, zavarovanje, lastno delo. Prihodki: prodaja pridelkov + podpore.

Kazalniki: pridelek na ha, mleko na kravo, stroški na kg pridelka, cena za pokritje stroškov.""",
         T("Pokritje pšenice", "Pridelek 6 t/ha po 220 €/t, podpore 200 €/ha, spremenljivi stroški 750 €/ha. Pokritje na ha?", "»pokritje«, »kalkulacija«.", "kalkulacija",
           ("Prihodki.", "6 · 220 + 200 = 1520 €/ha."),
           ("Pokritje.", "1520 − 750 = 770 €/ha."),
           ("Razlaga.", "Iz tega se pokrijejo stalni stroški.")))
       , D("Trženje in svetovanje", "Prodajne poti, kakovost, svetovanje.", """
Prodajne poti: zadruga, odkupovalec, trgovina, **neposredna prodaja** (na kmetiji, tržnica, zabojčki, spletna trgovina), javni zavodi (lokalna hrana v šolah). Znaki kakovosti: izbrana kakovost Slovenija, ekološki, ZOP/ZGO, višja kakovost.

**Svetovanje v kmetijski trgovini**: ugotovi potrebe (kultura, površina, težava), predlagaj izdelek (seme, gnojilo, FFS, krma), pojasni uporabo, odmerek, varnost in karenco, ponudi alternativo.""",
         T("Svetuj kupcu", "Kupec želi »nekaj za plevel« v koruzi. Kako svetuješ?", "»svetovanje«.", "svetovanje",
           ("Vprašanja.", "Faza koruze, vrste plevelov, površina, izkaznica FFS."),
           ("Predlog.", "Registriran herbicid za koruzo v ustrezni fazi, odmerek na ha."),
           ("Opozorila.", "Zaščitna oprema, ne pred dežjem, varovalni pas ob vodi.")))]),
]
