# Logistika kot drugi predmet poklicne mature (logistični tehnik), po predmetnem izpitnem katalogu:
# 1. del pisnega izpita 25 točk, 2. del 45 točk, ustni izpit 30 točk.
from predmeti_pm import P, D, T

PREDMET = dict(
    ime="Logistika",
    rod="logistike",
    osnova="geografija",
    opis="Logistika kot drugi predmet poklicne mature za logistične tehnike: lastnosti blaga, transportni pripomočki in infrastruktura, organizacija prevoza, kombinirani in specifični prevozi, potniški in trajnostni promet, varno delo ter skladiščenje.",
    kartica="Drugi predmet za logistične tehnike: blago, prevozi, infrastruktura, ADR, potniški promet in skladiščenje.",
    sklopi={
        1: ("Blago in transportna sredstva", "Lastnosti blaga, embalaža, transportni pripomočki in infrastruktura."),
        2: ("Organizacija prevozov", "Prevozne listine, kombinirani, specifični in potniški promet, trajnost."),
        3: ("Skladiščenje in varno delo", "Skladiščna oprema, skladiščni procesi, storilnost in varnost."),
    },
    meta=[("1", "Izpitna pola"), ("25 + 45", "Točk pisno"), ("30", "Točk ustno"), ("2.", "Predmet PM")],
    izpit=[
        "Logistika je <strong>drugi predmet</strong> poklicne mature v programu <strong>logistični tehnik</strong>. Izpit ima pisni (70 točk) in ustni del (30 točk).",
        "Pisna pola ima <strong>1. del</strong> (25 točk) s krajšimi nalogami in <strong>2. del</strong> (45 točk) s strukturiranimi nalogami: načrt prevoza, izračuni (obremenitev, čas vožnje, skladiščne kapacitete, storilnost), izpolnjevanje listin. Dovoljeno je žepno računalo.",
        "<strong>Ustni izpit</strong>: tri vprašanja, pogosto ob primeru pošiljke, listini ali tlorisu skladišča.",
    ],
    pole_opis="Vadbene pole v zgradbi poklicne mature: 1. del (25 točk) in 2. del s strukturiranimi nalogami (45 točk).",
    katalog=("Predmetni izpitni katalog za poklicno maturo, logistika", "https://www.ric.si/poklicna-matura/predmeti/drugi-predmet/"),
    dodatek=" Dovoljeno je žepno računalo.",
)

POGLAVJA = [
    P(1, "log_blago_embalaza", "Lastnosti blaga in embalaža", "Fizikalne, kemične in biološke lastnosti blaga, kosovno in razsuto blago, embalaža, oznake, palete.",
      "Kako lastnosti blaga določajo prevoz, ravnanje in skladiščenje.",
      ["razvrsti blago po agregatnem stanju, obliki in lastnostih (pokvarljivo, nevarno, občutljivo),", "pozna funkcije in vrste embalaže ter manipulacijske oznake,", "pozna standardne palete in izračuna izkoriščenost tovornega prostora."],
      "1. in 2. del pole.",
      ["EUR paleto zamenjaš z industrijsko (1200 × 800 proti 1200 × 1000 mm).", "Manipulacijske oznake (»ta stran zgoraj«) pozabiš.", "Pri razsutem blagu računaš na palete."],
      [D("Blago", "Vrste in lastnosti.", """
| Delitev | Primeri |
| kosovno | zaboji, sodi, palete |
| razsuto | žito, pesek, premog |
| tekoče in plinasto | nafta, utekočinjen plin (cisterne) |
| pokvarljivo | sadje, meso (hladna veriga) |
| nevarno | razvrščeno v razrede ADR 1–9 |
| občutljivo | steklo, elektronika |

Lastnosti: masa, prostornina, gostota, **volumska masa** (lahko in zajetno blago), lomljivost, higroskopnost, vnetljivost.""",
         T("Določi pogoje prevoza", "Prevažaš sveže meso. Katere lastnosti blaga upoštevaš?", "»lastnosti blaga«.", "pokvarljivo blago",
           ("Lastnost.", "Pokvarljivo, hladna veriga 0–4 °C."),
           ("Vozilo.", "Hladilnik z zapisovalnikom temperature (ATP)."),
           ("Ravnanje.", "Hitro nakladanje, higiena, rok dostave."))),
       D("Embalaža in palete", "Funkcije, oznake, izkoristek.", """
Funkcije embalaže: zaščitna, skladiščno-transportna, manipulativna, prodajna, informativna. Vrste: prodajna, skupinska, transportna.

| Paleta | Mere |
| EUR (EPAL) | 1200 × 800 mm |
| industrijska | 1200 × 1000 mm |
| polovična | 800 × 600 mm |

Standardna polpriklopnica: 13,6 m × 2,45 m → **33 EUR palet** (vzdolžno 3 v vrsti). Manipulacijske oznake: ta stran zgoraj, lomljivo, varuj pred vlago, mesto prijema.""",
         T("Število palet v tovornjaku", "Koliko EUR palet gre v polpriklopnik 13,6 × 2,45 m?", "»izkoriščenost«, »palete«.", "palete",
           ("Postavitev.", "Tri palete po širini z daljšo stranjo vzdolžno: 3 · 0,8 = 2,4 m ≤ 2,45 m."),
           ("Vrste po dolžini.", "13,6/1,2 = 11,3 → 11 vrst."),
           ("Skupaj.", "11 · 3 = 33 palet.")))]),

    P(1, "log_pripomocki_infrastruktura", "Transportni pripomočki in infrastruktura", "Vozila cestnega, železniškega, vodnega in zračnega prometa, zabojniki, terminali, pristanišča, letališča.",
      "Prometni sistemi in njihova infrastruktura.",
      ["pozna vrste vozil in transportnih sredstev po prometnih panogah,", "pozna zabojnike (TEU), izmenljive zabojnike in polpriklopnike,", "pozna prometno infrastrukturo Slovenije (koridorji, Luka Koper, terminali)."],
      "1. del pole in ustni izpit.",
      ["TEU zamenjaš s 40-čevljskim zabojnikom (1 TEU = 20').", "Luko Koper umestiš izven koridorjev.", "Zračni promet za razsuto blago."],
      [D("Prometne panoge", "Prednosti in slabosti.", """
| Panoga | Prednosti | Slabosti |
| cestni | od vrat do vrat, prilagodljiv | onesnaževanje, zastoji |
| železniški | velike količine, okolju prijazen | vezan na tire, pretovori |
| pomorski | ogromne količine, poceni | počasen |
| rečni | poceni | odvisen od vodostaja |
| zračni | hiter, varen | drag, majhne količine |
| cevovodni | neprekinjen | le tekočine, plini |

Zabojniki ISO: 20' = **1 TEU**, 40' = 2 TEU; posebni: hladilni, odprti, cisterne. Izmenljivi zabojniki in polpriklopniki za kombinirani promet.""",
         T("Izberi prevoz", "50 ton zdravil mora iz Šanghaja v Ljubljano v 3 dneh. Katera panoga?", "»izberi prevoz«.", "prometne panoge",
           ("Zahteve.", "Kratek rok, visoka vrednost."),
           ("Izbira.", "Zračni promet (tovorno letalo)."),
           ("Zadnji del.", "Cestni prevoz z letališča do skladišča."))),
       D("Infrastruktura", "Slovenija v evropskem prometu.", """
Slovenija leži na **vseevropskih koridorjih** (Sredozemski: Koper–Ljubljana–Budimpešta; Baltsko-jadranski). **Luka Koper**: kontejnerski terminal, avtomobilski terminal, terminali za razsuti tovor; povezava z zaledjem po železnici (drugi tir Divača–Koper). Letališče Jožeta Pučnika, logistični centri (Ljubljana, Maribor, Celje), avtocestni križ.

Infrastruktura: ceste, železnice, pristanišča, letališča, **terminali** (pretovor med panogami), logistično-distribucijski centri.""",
         T("Pot zabojnika", "Opiši pot zabojnika z Daljnega vzhoda do Avstrije prek Slovenije.", "»pot blaga«.", "infrastruktura",
           ("Morje.", "Kontejnerska ladja do Luke Koper."),
           ("Pretovor.", "Kontejnerski terminal, carinjenje."),
           ("Kopno.", "Železnica do Avstrije (kombinirani promet).")))]),

    P(2, "log_organizacija_prevoza", "Organizacija prevoza", "Prevozna pogodba, listine (CMR, tovorni list CIM, konosament, AWB), Incoterms, špedicija, tahograf in čas vožnje, obremenitev vozila.",
      "Od naročila do dostave: kdo, s čim in s katerimi listinami.",
      ["pozna udeležence (pošiljatelj, prevoznik, špediter, prejemnik) in prevozne listine,", "razloži paritete Incoterms,", "izračuna čas vožnje po socialni zakonodaji in obremenitev vozila."],
      "2. del pole (načrt prevoza, izračun) in ustni izpit.",
      ["CMR uporabiš za pomorski prevoz (konosament).", "Pozabiš na 45-minutni odmor po 4,5 h vožnje.", "Koristna nosilnost presežena zaradi lastne mase vozila."],
      [D("Listine in Incoterms", "Prevozne listine in paritete.", """
| Panoga | Listina |
| cestni (mednarodni) | CMR tovorni list |
| železniški | tovorni list CIM |
| pomorski | konosament (B/L) – vrednostni papir |
| zračni | letalski tovorni list (AWB) |

**Incoterms 2020** določajo, kdo plača prevoz, zavarovanje in kje preide tveganje: EXW (franko tovarna – kupec vse), FCA, CPT, CIP, DAP, DPU, **DDP** (prodajalec vse, tudi carino); za morje FAS, FOB, CFR, CIF.

**Špediter** organizira prevoz in carinjenje za naročnika.""",
         T("Pojasni pariteto", "Pogodba ima pariteto FOB Koper. Kdo plača kaj?", "»Incoterms«.", "Incoterms",
           ("Do ladje.", "Prodajalec plača prevoz do Kopra in natovarjanje na ladjo."),
           ("Prehod tveganja.", "Ko je blago na krovu ladje."),
           ("Od tam.", "Kupec plača ladijski prevoz, zavarovanje, uvoz."))),
       D("Čas vožnje in obremenitev", "Socialna zakonodaja, nosilnost.", """
Uredba EU 561/2006: dnevna vožnja do **9 ur** (2-krat tedensko 10 ur), po **4,5 h vožnje 45 min odmora**, dnevni počitek 11 h, tedenska vožnja do 56 h. Beleži **tahograf** (digitalni, pametni).

> **Koristna nosilnost** = največja dovoljena masa − lastna masa vozila. Najv. dovoljena masa vlačilca s polpriklopnikom 40 t.""",
         T("Načrtuj vožnjo", "Razdalja 720 km, povprečna hitrost 70 km/h. Ali voznik pride v enem dnevu?", "»čas vožnje«, »odmor«.", "socialna zakonodaja",
           ("Čas vožnje.", "720/70 ≈ 10,3 h."),
           ("Omejitev.", "Največ 10 h (podaljšani dan), torej ne."),
           ("Rešitev.", "Dva voznika ali dva dneva z dnevnim počitkom.")))]),

    P(2, "log_kombinirani_specificni", "Kombinirani in specifični prevozi", "Kombinirani in multimodalni promet, tehnologije (Ro-La, kontejner, izmenljivi zabojnik), prevoz nevarnega blaga ADR, izredni prevozi, hladilni prevozi.",
      "Sodobne tehnologije prevoza in posebni tovori.",
      ["loči intermodalni, multimodalni in kombinirani promet ter tehnologije,", "pozna prevoz nevarnega blaga po ADR (razredi, oznake, dokumenti, oprema),", "pozna izredne in hladilne prevoze."],
      "1. in 2. del pole, ustni izpit.",
      ["Oranžno tablo brez številk (pri cisternah sta Kemlerjeva in UN številka).", "Ro-La zamenjaš s prevozom zabojnikov.", "Hladilni prevoz brez dokumentiranja temperature."],
      [D("Kombinirani promet", "Tehnologije.", """
- **multimodalni**: več panog, ena pogodba,
- **intermodalni**: ista enota (zabojnik) brez pretovora blaga,
- **kombinirani**: glavni del po železnici ali vodi, začetni in končni del po cesti (kratek).

Tehnologije: **Ro-La** (cel tovornjak na vagonu, voznik v spalnem vagonu), **Ro-Ro** (vozila na ladjo), zabojniki in izmenljivi zabojniki, polpriklopniki na železnici (žerjavno prekladanje). Prednosti: manj CO₂, manj zastojev, prihranek časa voznikov.""",
         T("Izberi tehnologijo", "Prevoznik želi tovornjake iz Ljubljane v Nemčijo peljati okolju prijazneje brez pretovora. Kaj predlagaš?", "»kombinirani promet«.", "Ro-La",
           ("Pogoj.", "Brez pretovora blaga in vozila."),
           ("Predlog.", "Ro-La ali polpriklopniki na vagonih."),
           ("Prednosti.", "Manj emisij, voznik počiva med vožnjo."))),
       D("Nevarno blago ADR", "Razredi, oznake, dokumenti.", """
| Razred | Snovi |
| 1 | eksplozivi |
| 2 | plini |
| 3 | vnetljive tekočine |
| 4 | vnetljive trdne snovi |
| 5 | oksidanti, organski peroksidi |
| 6 | strupene in kužne snovi |
| 7 | radioaktivne |
| 8 | jedke |
| 9 | razne nevarne snovi |

Oznake: **oranžne table** (pri cisternah z identifikacijsko številko nevarnosti – Kemlerjevo – zgoraj in UN številko spodaj, npr. 33/1203 = bencin), nalepke nevarnosti na tovorkih in vozilu. Dokumenti: prevozna listina, pisna navodila, certifikat ADR za voznika. Oprema: gasilni aparati, zagozda, opozorilni znaki, osebna zaščitna oprema.""",
         T("Preberi oranžno tablo", "Cisterna ima tablo 33/1203. Kaj pomeni?", "»oranžna tabla«, »ADR«.", "ADR",
           ("Zgoraj.", "33 = zelo vnetljiva tekočina."),
           ("Spodaj.", "UN 1203 = bencin."),
           ("Ukrep ob nesreči.", "Brez odprtega ognja, obvesti 112, pisna navodila.")))]),

    P(2, "log_potniski_trajnostni", "Potniški in trajnostni promet", "Javni potniški promet, vozni redi, integrirani prevozi, mestna logistika, emisije, alternativna goriva, trajnostna mobilnost.",
      "Prevoz ljudi in zmanjševanje vplivov prometa na okolje.",
      ["pozna vrste in organizacijo javnega potniškega prometa,", "izdela preprost vozni red in izračuna obračalni čas in število vozil,", "pozna ukrepe trajnostne mobilnosti in zelene logistike."],
      "1. in 2. del pole, ustni izpit.",
      ["Obračalni čas brez postanka na končni postaji.", "Električna vozila brez upoštevanja vira elektrike.", "Zamenjaš linijski in izredni prevoz."],
      [D("Javni potniški promet", "Linije, vozni redi.", """
Vrste: mestni in medkrajevni avtobusni promet, železniški, linijski, posebni linijski (šolski), izredni (turistični), taksi. **Integrirani javni potniški promet** (enotna vozovnica IJPP).

> **Obračalni čas** = 2 · vozni čas + čas na končnih postajah. **Število vozil** = obračalni čas / interval.""",
         T("Število avtobusov", "Linija: vožnja v eno smer 25 min, na vsaki končni 5 min, interval 10 min. Koliko avtobusov?", "»obračalni čas«, »interval«.", "vozni red",
           ("Obračalni čas.", "2 · 25 + 2 · 5 = 60 min."),
           ("Število vozil.", "60/10 = 6."),
           ("Rezultat.", "6 avtobusov.")))
       , D("Trajnostni promet", "Emisije, ukrepi.", """
Promet povzroča emisije CO₂, NOx, trdnih delcev, hrup in zastoje. Ukrepi:

- prenos tovora s ceste na železnico (kombinirani promet),
- optimizacija poti in polnjenja vozil (manj praznih voženj),
- alternativna goriva: elektrika, vodik, bioplin, LNG; standardi EURO VI,
- **mestna logistika**: zbirni centri, dostava z električnimi vozili in kolesi, časovna okna,
- trajnostna mobilnost: javni prevoz, kolo, hoja, souporaba vozil, P+R parkirišča.""",
         T("Zelena dostava v mestu", "Predlagaj ukrepe za okolju prijaznejšo dostavo paketov v središču mesta.", "»mestna logistika«.", "trajnost",
           ("Zbirni center.", "Na obrobju mesta."),
           ("Zadnji kilometer.", "Električna dostavna kolesa, paketomati."),
           ("Organizacija.", "Optimizirane poti, dostava v časovnih oknih.")))]),

    P(3, "log_skladiscenje", "Skladiščenje", "Vrste skladišč, skladiščna oprema, regali, viličarji, skladiščni procesi, FIFO in LIFO, inventura, storilnost.",
      "Skladišče je vozlišče med nabavo, proizvodnjo in prodajo.",
      ["pozna vrste skladišč in skladiščno opremo (regali, transportna sredstva),", "opiše skladiščne procese (prevzem, uskladiščenje, komisioniranje, odprema) in metode FIFO, LIFO, FEFO,", "izračuna skladiščne kapacitete, obrat zalog in storilnost."],
      "2. del pole (izračuni) in ustni izpit.",
      ["FEFO zamenjaš s FIFO (pri FEFO odloča rok uporabe).", "Kapaciteto regala računaš brez nosilnosti police.", "Koeficient obrata obrneš."],
      [D("Skladišča in oprema", "Vrste, regali, viličarji.", """
Vrste skladišč: odprta, pokrita, zaprta; splošna, posebna (hladilnice, za nevarno blago); centralna, distribucijska, carinska.

| Oprema | Uporaba |
| paletni regali | palete, dostop do vsake |
| pretočni regali | FIFO, blago drsi po valjčkih |
| konzolni regali | dolgo blago (cevi, profili) |
| visokoregalno avtomatizirano | velika gostota, avtomatski dvigalniki |
| viličarji (čelni, retrak, visokoregalni), ročni paletni voziček | transport |

Označevanje lokacij (regal-nivo-mesto), črtne kode in RFID, skladiščni informacijski sistem (WMS).""",
         T("Kapaciteta regala", "Paletni regal ima 12 polj, vsako s 4 nivoji in 3 paletnimi mesti. Koliko palet sprejme?", "»kapaciteta«.", "skladiščna kapaciteta",
           ("Mesta na polje.", "4 · 3 = 12."),
           ("Skupaj.", "12 · 12 = 144 palet."),
           ("Preveri nosilnost.", "Masa palete ≤ nosilnost nivoja/3."))),
       D("Skladiščni procesi in kazalniki", "Prevzem, komisioniranje, FIFO, storilnost.", """
Procesi: **prevzem** (količinski in kakovostni, primerjava z dobavnico), **uskladiščenje**, **hramba**, **komisioniranje** (zbiranje po naročilu), pakiranje, **odprema**, **inventura** (redna letna, sprotna).

| Metoda | Kaj gre prvo ven |
| FIFO | prvo prejeto |
| LIFO | zadnje prejeto |
| FEFO | prvo s potekom roka |

> **Koeficient obrata zalog** = poraba (prodaja) / povprečna zaloga; **dnevi vezave** = 365 / koeficient. **Storilnost** = opravljeno delo / čas (npr. komisionirane vrstice na uro).""",
         T("Obrat zalog", "Letna prodaja 1 200 000 €, povprečna zaloga 200 000 €. Koeficient obrata in dnevi vezave?", "»obrat zalog«.", "kazalniki skladišča",
           ("Koeficient.", "1 200 000/200 000 = 6."),
           ("Dnevi vezave.", "365/6 ≈ 61 dni."),
           ("Razlaga.", "Zaloga se obrne 6-krat letno.")))]),

    P(3, "log_varno_delo", "Varno delo v logistiki", "Nevarnosti v skladišču in prometu, viličarji, ročno premeščanje bremen, osebna zaščitna oprema, varovanje tovora, požarna varnost.",
      "Logistika ima veliko nevarnosti: vozila, višine, bremena, nevarne snovi.",
      ["pozna nevarnosti in ukrepe pri delu z viličarji in v skladišču,", "pozna pravilno ročno premeščanje bremen in osebno zaščitno opremo,", "pozna pravilno varovanje tovora na vozilu in požarno varnost."],
      "1. del pole in ustni izpit.",
      ["Vožnja viličarja z dvignjenim bremenom.", "Tovor brez pritrditve, ker je »težak«.", "Dviganje bremena s sklonjenim hrbtom."],
      [D("Varnost v skladišču", "Viličarji, bremena, OZO.", """
- **viličar**: usposobljen voznik, pregled pred delom, vožnja z vilicami nizko in nagnjenimi nazaj, ne prevažaj ljudi, hitrost prilagodi, pas,
- **ročno premeščanje**: breme blizu telesa, iz počepa z ravnim hrbtom, brez sukanja, omejitve mase (moški ~25 kg, ženske ~15 kg),
- **OZO**: zaščitni čevlji, odsevni brezrokavnik, rokavice, čelada pri visokih regalih,
- označene poti za pešce in vozila, nosilnost regalov, red in čistoča.""",
         T("Nevarnost pri viličarju", "Voznik viličarja vozi z dvignjeno paleto na 2 m. Kaj je narobe?", "»varno delo«, »viličar«.", "viličar",
           ("Nevarnost.", "Visoko težišče, prevrnitev, padec bremena."),
           ("Pravilno.", "Breme nizko (~15 cm), jarbol nagnjen nazaj."),
           ("Dvig.", "Šele pred regalom ob mirovanju.")))
       , D("Varovanje tovora in požar", "Pritrjevanje, gašenje.", """
Tovor mora biti pritrjen, da prenese sile zaviranja (0,8 teže naprej), zavijanja in pospeševanja (0,5 bočno in nazaj). Metode: **oblikovno** (naslon na čelno steno, zapolnitev praznin), **trenjsko** (pritrdilni trakovi čez tovor), protizdrsne podloge.

Požarna varnost: gasilni aparati (prah ABC, CO₂ za elektriko), evakuacijske poti, prepoved kajenja, ločeno skladiščenje vnetljivih snovi, polnjenje baterij viličarjev v prezračenem prostoru.""",
         T("Pritrdi tovor", "Na polpriklopniku je 20 palet pijač. Kako zavaruješ tovor?", "»varovanje tovora«.", "pritrjevanje",
           ("Oblikovno.", "Palete tesno skupaj in ob čelni steni."),
           ("Trenjsko.", "Pritrdilni trakovi, protizdrsne podloge."),
           ("Preveri.", "Dovoljena osna obremenitev, zapisnik.")))]),
]
