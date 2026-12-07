# Gastronomija in turizem s podjetništvom kot drugi predmet poklicne mature (gostinsko-turistični
# tehnik, PTI), po predmetnem izpitnem katalogu: 1. del pisnega izpita 30 točk, 2. del 40 točk,
# ustni izpit 30 točk.
from predmeti_pm import P, D, T

PREDMET = dict(
    ime="Gastronomija in turizem s podjetništvom",
    rod="gastronomije in turizma s podjetništvom",
    osnova="ekonomija",
    opis="Gastronomija in turizem s podjetništvom kot drugi predmet poklicne mature za gostinsko-turistične tehnike: ekonomika gostinstva in turizma, zdrava prehrana in HACCP, predpisi in pogodbe, upravičenost poslovanja, ustanavljanje podjetja, dediščina ter komuniciranje in vodenje.",
    kartica="Drugi predmet za gostinsko-turistične tehnike (PTI): ekonomika, HACCP, predpisi, podjetništvo, dediščina, vodenje.",
    sklopi={
        1: ("Ekonomika gostinstva in turizma", "Turizem kot gospodarska dejavnost, ponudba in povpraševanje."),
        2: ("Prehrana in varnost živil", "Zdrava prehrana, HACCP, higiena."),
        3: ("Podjetništvo in poslovanje", "Predpisi, pogodbe, DDV, upravičenost poslovanja, ustanovitev."),
        4: ("Dediščina, komuniciranje in vodenje", "Kulinarična in kulturna dediščina, delo z gosti in sodelavci."),
    },
    meta=[("1", "Izpitna pola"), ("30 + 40", "Točk pisno"), ("30", "Točk ustno"), ("2.", "Predmet PM")],
    izpit=[
        "Gastronomija in turizem s podjetništvom je <strong>drugi predmet</strong> poklicne mature v programu poklicno-tehniškega izobraževanja <strong>gostinsko-turistični tehnik</strong>. Izpit ima pisni (70 točk) in ustni del (30 točk).",
        "Pisna pola ima <strong>1. del</strong> (30 točk) s krajšimi nalogami in <strong>2. del</strong> (40 točk) s strukturiranimi nalogami ob primeru gostinskega ali turističnega podjetja. Dovoljeno je žepno računalo.",
        "<strong>Ustni izpit</strong>: tri vprašanja, pogosto ob primeru iz prakse.",
    ],
    pole_opis="Vadbene pole v zgradbi poklicne mature: 1. del (30 točk) in 2. del s strukturiranimi nalogami (40 točk).",
    katalog=("Predmetni izpitni katalog za poklicno maturo, gastronomija in turizem s podjetništvom", "https://www.ric.si/poklicna-matura/predmeti/drugi-predmet/"),
    dodatek=" Dovoljeno je žepno računalo.",
)

POGLAVJA = [
    P(1, "gtp_ekonomika_turizma", "Ekonomika gostinstva in turizma", "Turizem in njegovi učinki, turistično povpraševanje in ponudba, statistika, sezonskost, destinacija.",
      "Turizem je pomembna gospodarska dejavnost z gospodarskimi, družbenimi in okoljskimi učinki.",
      ["pozna pojme turizem, turist, destinacija in vrste turizma,", "razloži dejavnike turističnega povpraševanja in elemente ponudbe,", "izračuna turistične kazalnike (prihodi, nočitve, povprečna doba bivanja) in pozna učinke turizma."],
      "1. in 2. del pole, ustni izpit.",
      ["Prihod in nočitev zamenjana.", "Učinke turizma navedeš samo pozitivne.", "Sezonskosti ne povežeš z zaposlovanjem in cenami."],
      [D("Turizem in povpraševanje", "Pojmi, vrste, dejavniki.", """
**Turist** potuje zunaj običajnega okolja in prenoči vsaj enkrat (enodnevni obiskovalec ne prenoči). **Destinacija**: privlačnosti, dostopnost, nastanitev in gostinstvo, storitve, podoba.

Vrste turizma: zdraviliški, gorski, obmorski, mestni, kongresni, kulinarični, podeželski, športni, kulturni.

Dejavniki povpraševanja: dohodek, prosti čas, cene, moda, varnost, demografija, tečaji. **Sezonskost**: povpraševanje se zgošča v poletni in zimski sezoni → nihanje zasedenosti, sezonsko delo, cenovni razredi.""",
         T("Izračunaj dobo bivanja", "Kraj je imel 12 000 prihodov in 42 000 nočitev. Povprečna doba bivanja?", "»povprečna doba bivanja«.", "turistični kazalniki",
           ("Formula.", "nočitve / prihodi."),
           ("Izračun.", "42 000/12 000 = 3,5."),
           ("Razlaga.", "Gost v povprečju ostane 3,5 noči."))),
       D("Učinki turizma", "Gospodarski, družbeni, okoljski.", """
| Učinek | Pozitivno | Negativno |
| gospodarski | delovna mesta, prihodki, devize, razvoj infrastrukture | sezonsko delo, rast cen nepremičnin |
| družbeni | spoznavanje kultur, ohranjanje dediščine | prenaseljenost, izguba avtentičnosti |
| okoljski | zavarovana območja, ozaveščanje | promet, odpadki, poraba vode |

Turizem kot **multiplikator**: denar turista se porazdeli po lokalnem gospodarstvu (trgovina, kmetje, obrtniki).""",
         T("Oceni učinke", "Na majhnem otoku zgradijo veliko letovišče. Oceni učinke.", "»učinki turizma«.", "učinki",
           ("Gospodarski.", "Delovna mesta, a odliv dobička k tujemu lastniku."),
           ("Družbeni.", "Novi poklici, pritisk na tradicijo."),
           ("Okoljski.", "Poraba vode, odpadki; ukrep: nosilna zmogljivost.")))]),

    P(2, "gtp_prehrana_haccp", "Zdrava prehrana in HACCP", "Hranila, priporočila, prehranske skupine, sistem HACCP, kritične kontrolne točke, higiena, alergeni.",
      "Varna in uravnotežena hrana je temeljna odgovornost gostinca.",
      ["sestavi uravnotežen obrok po prehranskih priporočilih,", "pozna 7 načel sistema HACCP in kritične kontrolne točke,", "pozna osebno higieno, čiščenje, temperature in označevanje alergenov."],
      "1. in 2. del pole, ustni izpit.",
      ["Kritično kontrolno točko določiš brez mejne vrednosti.", "Ohlajanje kuhane hrane na sobni temperaturi čez noč.", "Navzkrižna kontaminacija pri deski za meso in solato."],
      [D("Zdrava prehrana", "Priporočila.", """
Priporočila: 5 obrokov na dan, veliko zelenjave in sadja, polnozrnata žita, manj soli (do 5 g), sladkorja in nasičenih maščob, dovolj tekočine. **Zdrav krožnik**: ½ zelenjava in sadje, ¼ škrobna živila, ¼ beljakovine.

Energijski delež: ogljikovi hidrati 50–55 %, maščobe 30 %, beljakovine 10–15 %. Prilagoditve za otroke, športnike, starejše, vegetarijance.""",
         T("Oceni obrok", "Kosilo: dunajski zrezek, pomfri, kokakola. Oceni in izboljšaj.", "»oceni obrok«.", "zdrava prehrana",
           ("Ocena.", "Veliko maščob in sladkorja, brez zelenjave."),
           ("Izboljšava.", "Piščanec na žaru, pečen krompir, solata, voda."),
           ("Utemelji.", "Zdrav krožnik.")))
       , D("HACCP", "Sistem varnosti živil.", """
## 7 načel HACCP

- analiza tveganj (biološka, kemična, fizikalna),
- določitev **kritičnih kontrolnih točk** (KKT),
- mejne vrednosti (npr. jedro mesa ≥ 75 °C),
- spremljanje (merjenje, zapisi),
- korektivni ukrepi,
- preverjanje,
- dokumentacija.

| Faza | Mejna vrednost |
| hlajenje | 0–5 °C |
| zamrzovanje | −18 °C |
| toplotna obdelava | jedro ≥ 70–75 °C |
| toplo držanje | ≥ 63 °C |
| hitro ohlajanje | pod 10 °C v 2 urah (šoker) |

Osebna higiena: zdravstvena sposobnost, čista delovna obleka, umivanje rok, brez nakita, ločene barvne deske.""",
         T("Določi KKT", "Pri pripravi piščančjih nabodal določi kritično kontrolno točko.", "»KKT«, »HACCP«.", "HACCP",
           ("Tveganje.", "Salmonela v surovem piščancu."),
           ("KKT.", "Toplotna obdelava."),
           ("Mejna vrednost in ukrep.", "Jedro ≥ 75 °C, merjenje z vbodnim termometrom; če ne, nadaljuj pečenje.")))]),

    P(3, "gtp_predpisi_pogodbe", "Pravni predpisi, DDV in prodajna pogodba", "Zakon o gostinstvu, varstvo potrošnikov, prodajna pogodba, gostinska in turistična pogodba, DDV, davčne blagajne.",
      "Pravni okvir poslovanja gostinca in turističnega podjetja.",
      ["pozna predpise za gostinsko dejavnost in varstvo potrošnikov,", "pozna prodajno pogodbo ter gostinske pogodbe (alotma, garantna, turistično potovanje),", "izračuna DDV in pozna davčno potrjevanje računov."],
      "2. del pole in ustni izpit.",
      ["Alotmajsko in garantno pogodbo zamenjaš.", "Ceno navedeš brez DDV (cenik mora biti s DDV).", "Račun brez davčnega potrjevanja (EOR)."],
      [D("Pogodbe v gostinstvu in turizmu", "Prodajna, alotma, garancija.", """
**Prodajna pogodba**: prodajalec izroči stvar, kupec plača; ponudba, sprejem, pogoji dobave in plačila.

| Pogodba | Bistvo |
| alotmajska | hotel agenciji odstopi kontingent sob; agencija jih lahko vrne do roka brez stroškov |
| garantna | agencija plača dogovorjene sobe ne glede na zasedenost (nižja cena) |
| pogodba o organiziranju potovanja | paket organizatorja s potrošnikom; pravice ob odpovedi, zamudah |
| gostinska (sprejem gostov) | rezervacija, pogoji odpovedi |

**Varstvo potrošnikov**: jasne cene z DDV, cenik na vidnem mestu, račun, reklamacije, knjiga pritožb.""",
         T("Izberi pogodbo", "Agencija želi poleti 20 sob, a ni prepričana o prodaji. Katero pogodbo predlagaš?", "»alotma«, »garancija«.", "pogodbe",
           ("Tveganje agencije.", "Negotova prodaja."),
           ("Izbira.", "Alotmajska pogodba z rokom vračila (npr. 21 dni pred prihodom)."),
           ("Za hotel.", "Po roku vrnjene sobe proda drugim."))),
       D("DDV in računi", "Stopnje, izračun, davčne blagajne.", """
> **Cena z DDV** = osnova · (1 + stopnja). **DDV iz cene z DDV** = cena · stopnja / (1 + stopnja).

Stopnje (preveri veljavne): splošna 22 %, nižja 9,5 % (priprava hrane, nastanitev), 5 % (nekatera živila, knjige). **Davčno potrjevanje računov**: vsak gotovinski račun ima EOR in ZOI kodo; kupec lahko preveri račun.""",
         T("Izloči DDV", "Kosilo stane 12,05 € z 9,5 % DDV. Koliko je DDV?", "»izloči DDV«.", "DDV",
           ("Osnova.", "12,05 / 1,095 = 11,00 €."),
           ("DDV.", "12,05 − 11,00 = 1,05 €."),
           ("Preverba.", "11,00 · 0,095 = 1,045 ≈ 1,05 €.")))]),

    P(3, "gtp_upravicenost_ustanovitev", "Upravičenost poslovanja in ustanovitev podjetja", "Prihodki, stroški, poslovni izid, prelomna točka, kazalniki, poslovni načrt, pravne oblike, financiranje.",
      "Kako preverimo, ali se poslovna ideja splača, in kako podjetje ustanovimo.",
      ["izračuna poslovni izid, prelomno točko in kazalnike,", "pripravi bistvene dele poslovnega načrta,", "primerja pravne oblike, vire financiranja in postopek ustanovitve."],
      "2. del pole (izračuni, načrt) in ustni izpit.",
      ["Stalne stroške deliš s ceno namesto s prispevkom za kritje.", "Poslovni načrt brez analize konkurence.", "S.p. z omejeno odgovornostjo."],
      [D("Upravičenost poslovanja", "Prelomna točka, kazalniki.", """
> **Prelomna točka:** Q = stalni stroški / (cena − spremenljivi stroški na enoto). **Gospodarnost** = prihodki / odhodki. **Donosnost** = dobiček / kapital (ali prihodki).

Za investicijo: doba vračila = investicija / letni neto denarni tok.""",
         T("Prelomna točka za kosila", "Stalni stroški 6000 € mesečno, kosilo 9 €, spremenljivi stroški 4 €. Koliko kosil na mesec?", "»prelomna točka«.", "prelomna točka",
           ("Prispevek.", "9 − 4 = 5 €."),
           ("Količina.", "6000/5 = 1200 kosil."),
           ("Na dan (25 dni).", "48 kosil."))),
       D("Ustanovitev in financiranje", "Poslovni načrt, oblike, viri.", """
Poslovni načrt: povzetek, podjetje in ponudba, trg in konkurenca, trženje, organizacija in kadri, finančni del (investicije, viri, izid, denarni tok).

Oblike: s.p. (neomejena odgovornost), d.o.o. (7500 €), dopolnilna dejavnost na kmetiji. Ustanovitev prek točke SPOT, vpis v Poslovni register (AJPES).

Viri financiranja: lastni prihranki, kredit, subvencije (Slovenski podjetniški sklad, Zavod za zaposlovanje), poslovni angeli, množično financiranje.""",
         T("Izberi vir financiranja", "Mlad kuhar želi odpreti bistro, ima 5000 €, potrebuje 30 000 €. Viri?", "»financiranje«.", "viri financiranja",
           ("Lastni.", "5000 €."),
           ("Spodbude.", "Subvencija za samozaposlitev, mikrokredit SPS."),
           ("Tuji.", "Bančni kredit za opremo, lizing kavnega aparata.")))]),

    P(4, "gtp_dediscina", "Kulinarična in kulturna dediščina v turizmu", "Gastronomske regije Slovenije, zaščitena živila, vina, kulturna dediščina, interpretacija.",
      "Dediščina daje turistični ponudbi prepoznavnost in zgodbo.",
      ["pozna slovenske gastronomske regije, tradicionalne jedi in zaščitena živila,", "pozna vinorodne dežele in značilna vina,", "vključi kulturno in naravno dediščino v ponudbo."],
      "1. in 2. del pole, ustni izpit.",
      ["Zamenjaš regije jedi (bograč – Prekmurje).", "Jedi predstaviš brez zgodbe.", "Oznake kakovosti ne ločiš (ZOP, ZGO, ZTP)."],
      [D("Kulinarika in vina", "Regije, jedi, zaščita.", """
| Regija | Jedi in pridelki |
| Prekmurje | prekmurska gibanica (ZTP), bograč, bučno olje |
| Gorenjska | kranjska klobasa (ZGO), ajdovi žganci, trnič |
| Kras in Istra | kraški pršut (ZGO), teran, oljčno olje Slovenske Istre (ZOP), piranska sol |
| Idrijsko | idrijski žlikrofi (ZTP) |
| Dolenjska | cviček, potica, matevž |

Vinorodne dežele: **Primorska** (rebula, malvazija, teran), **Podravje** (laški rizling, šipon, sauvignon), **Posavje** (cviček, metliška črnina).""",
         T("Sestavi degustacijo", "Sestavi degustacijski meni s tremi slovenskimi regijami.", "»degustacija«, »regije«.", "kulinarična dediščina",
           ("Predjed.", "Kraški pršut s teranom."),
           ("Glavna jed.", "Idrijski žlikrofi z bakalco."),
           ("Sladica.", "Prekmurska gibanica s šiponom ali ledenim vinom."))),
       D("Kulturna dediščina in interpretacija", "Zgodba v ponudbi.", """
Kulturna dediščina: stavbe, muzeji, običaji (kurentovanje, škofjeloški pasijon), obrti (klekljanje, lončarstvo), prireditve. Naravna: Triglavski narodni park, jame, Soča.

**Interpretacija**: zgodba, doživetje z vsemi čutili, aktivno sodelovanje (delavnica peke potice), avtentičnost, povezovanje lokalnih ponudnikov. Znaki kakovosti: Okusi Slovenije, Slovenia Green.""",
         T("Vključi dediščino", "Kako bi gostilna ob Idrijci vključila dediščino v ponudbo?", "»dediščina v ponudbi«.", "interpretacija",
           ("Jedi.", "Idrijski žlikrofi, zgodba o rudarjih."),
           ("Doživetje.", "Delavnica izdelave žlikrofov, čipke kot dekoracija."),
           ("Povezava.", "Paket z ogledom rudnika (UNESCO).")))]),

    P(4, "gtp_komuniciranje_vodenje", "Komuniciranje in vodenje", "Komunikacija z gosti, poslovna komunikacija, delo v timu, vodenje, motivacija, reševanje konfliktov.",
      "V gostinstvu in turizmu je uspeh odvisen od ljudi: gostov in sodelavcev.",
      ["uporablja verbalno in neverbalno komunikacijo v stiku z gosti,", "pozna poslovno komunikacijo (telefon, e-pošta, bonton),", "pozna stile vodenja, motivacijo, delo v timu in reševanje konfliktov."],
      "1. del pole in ustni izpit.",
      ["Ob pritožbi skačeš v besedo.", "E-pošta gostu brez nagovora in podpisa.", "Konflikt rešuješ pred gosti."],
      [D("Komunikacija z gosti", "Verbalna, neverbalna, pritožbe.", """
Neverbalna komunikacija: nasmeh, očesni stik, drža, urejenost, razdalja. Verbalna: vikanje, jasnost, aktivno poslušanje, tuji jeziki.

**Telefon**: pozdrav, ime obrata in svoje ime, ponudba pomoči, povzetek dogovora. **E-pošta**: zadeva, nagovor, kratka jasna vsebina, podpis s kontakti. **Pritožba**: poslušaj, opraviči se, ponudi rešitev, zahvali se, preveri.""",
         T("Odgovori na pritožbo", "Gost se pritoži, da je juha mrzla. Kako ravnaš?", "»pritožba«.", "komunikacija",
           ("Poslušaj.", "Brez prekinjanja, očesni stik."),
           ("Opraviči se in reši.", "»Oprostite, takoj prinesem vročo.«"),
           ("Zaključi.", "Preveri zadovoljstvo, morda pozornost (sladica).")))
       , D("Vodenje in tim", "Stili vodenja, motivacija, konflikti.", """
Stili vodenja: avtoritarni, demokratični, laissez-faire; v gostinstvu pogosto situacijski (v gneči hitro, sicer vključujoče).

**Motivacija**: plača, pohvala, napredovanje, izobraževanje, dobri odnosi (Maslow, Herzberg). **Tim**: jasne naloge, komunikacija, zaupanje. **Konflikti**: pogovor na samem, poslušanje obeh strani, iskanje skupne rešitve (win-win).""",
         T("Reši konflikt", "Natakar in kuhar se prepirata o zamudah pri izdaji jedi. Kako ukrepaš kot vodja?", "»konflikt«, »vodja«.", "vodenje",
           ("Ločeno in umirjeno.", "Pogovor po izmeni, ne pred gosti."),
           ("Vzroki.", "Prepozno oddana naročila, premalo osebja?"),
           ("Dogovor.", "Sistem naročanja, jasni roki, spremljanje.")))]),
]
