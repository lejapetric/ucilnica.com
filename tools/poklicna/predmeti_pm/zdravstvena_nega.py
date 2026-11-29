# Zdravstvena nega kot drugi predmet poklicne mature (tehnik zdravstvene nege), po predmetnem
# izpitnem katalogu: pisni izpit 110 minut (1. del 35 točk naloge kratkih odgovorov, 2. del 35
# točk strukturirane naloge ob primeru pacienta) 70 %, ustni izpit 30 %.
from predmeti_pm import P, D, T

PREDMET = dict(
    ime="Zdravstvena nega",
    rod="zdravstvene nege",
    osnova="biologija",
    opis="Zdravstvena nega kot drugi predmet poklicne mature za tehnike zdravstvene nege: varnost pri delu, zdravstvena nega pri življenjskih aktivnostih, diagnostično-terapevtski postopki, prva pomoč ter zdravstvena nega internističnega, kirurškega, onkološkega, infekcijskega, duševno bolnega pacienta, žene in otročnice, otroka, starostnika in paliativnega pacienta.",
    kartica="Drugi predmet za tehnike zdravstvene nege: življenjske aktivnosti, vitalni znaki, aplikacija zdravil, prva pomoč, nega po področjih.",
    sklopi={
        1: ("Temelji zdravstvene nege", "Varnost, življenjske aktivnosti, diagnostično-terapevtski postopki, prva pomoč."),
        2: ("Zdravstvena nega odraslega", "Internistična, kirurška, onkološka, infekcijska nega in duševno zdravje."),
        3: ("Posebne skupine pacientov", "Žena in otročnica, otrok, starostnik, paliativna oskrba."),
    },
    meta=[("110 min", "Pisni izpit"), ("70 %", "Pisno"), ("30 %", "Ustno"), ("2.", "Predmet PM")],
    izpit=[
        "Zdravstvena nega je <strong>drugi predmet</strong> poklicne mature v programu <strong>tehnik zdravstvene nege</strong>. Pisni izpit traja <strong>110 minut</strong> in šteje <strong>70 %</strong>, ustni <strong>30 %</strong>.",
        "Pisni izpit ima <strong>dva dela</strong>: 1. del (35 točk) naloge kratkih odgovorov iz vseh štirinajstih področij, 2. del (35 točk) strukturirane naloge ob opisu pacienta (negovalne diagnoze, intervencije, postopki, izračun odmerka). Dovoljeno je žepno računalo.",
        "<strong>Ustni izpit</strong> (30 %): vprašanja ob primeru pacienta in postopku zdravstvene nege.",
    ],
    pole_opis="Vadbene pole v zgradbi poklicne mature: naloge kratkih odgovorov in strukturirane naloge ob primeru pacienta.",
    katalog=("Predmetni izpitni katalog za poklicno maturo, zdravstvena nega", "https://www.ric.si/poklicna-matura/predmeti/drugi-predmet/"),
    dodatek=" Dovoljeno je žepno računalo.",
)

POGLAVJA = [
    P(1, "zdn_varnost", "Varnost pacienta in zdravstvenega delavca", "Higiena rok, preprečevanje bolnišničnih okužb, osebna varovalna oprema, ostri predmeti, ergonomija, varnost pacienta.",
      "Prva naloga v zdravstveni negi je, da nikomur ne škodujemo.",
      ["pozna pet trenutkov za higieno rok in razliko med umivanjem in razkuževanjem,", "pozna standardne in posebne ukrepe izolacije ter osebno varovalno opremo,", "pozna ukrepe ob vbodu z ostrim predmetom in ergonomijo dela."],
      "oba dela pisnega izpita in ustni izpit.",
      ["Iglo po uporabi pokriješ s pokrovčkom (recapping je prepovedan).", "Rokavice nadomestijo razkuževanje rok.", "Pri okužbi s <em>C. difficile</em> roke samo razkužiš (spore – treba jih je umiti)."],
      [D("Higiena rok in izolacija", "Preprečevanje okužb.", """
**Pet trenutkov za higieno rok** (SZO): pred stikom s pacientom, pred aseptičnim postopkom, po izpostavljenosti telesnim tekočinam, po stiku s pacientom, po stiku z njegovo okolico.

- **razkuževanje** (20–30 s) je prvi izbor, **umivanje** ob vidni umazaniji in pri <em>C. difficile</em>, norovirusu,
- **standardni ukrepi** veljajo za vse paciente (higiena rok, OVO po tveganju, ravnanje z ostrimi predmeti, čiščenje),
- **posebni ukrepi** glede na prenos: **kontaktna** (MRSA, ESBL), **kapljična** (gripa, covid-19), **aerogena** (tuberkuloza, ošpice – maska FFP2/FFP3).""",
         T("Izberi izolacijo", "Pri pacientu je potrjena odprta pljučna tuberkuloza. Katero izolacijo in OVO uporabiš?", "»izolacija«.", "aerogena; FFP",
           ("Prenos.", "Po zraku (aerogeni)."),
           ("Ukrepi.", "Enoposteljna soba z zaprtimi vrati, po možnosti podtlak."),
           ("OVO.", "Respirator FFP2/FFP3; pacient ob prevozu kirurško masko.")))
       , D("Vbod z iglo in ergonomija", "Varnost osebja.", """
**Vbod ali ureznina** z rabljeno iglo: rano pusti krvaveti, izperi z vodo in milom, razkuži, **prijavi** nadrejenemu, obišči ambulanto (testiranje na HBV, HCV, HIV, po potrebi zaščita v 2 urah).

Preventiva: zabojnik za ostre predmete na mestu uporabe, ne pokrivaj igel, cepljenje proti hepatitisu B.

**Ergonomija**: dvigaj s pokrčenimi koleni, blizu telesa, uporabljaj pripomočke (drsna rjuha, dvigalo), višina postelje v višini bokov.""",
         T("Ukrepaj ob vbodu", "Med odvzemom krvi se zbodeš z rabljeno iglo. Kaj narediš?", "»vbod«.", "vbod; ukrep",
           ("Takoj.", "Spodbudi krvavitev, izperi, razkuži."),
           ("Prijava.", "Obvesti nadrejenega, izpolni obrazec."),
           ("Obravnava.", "Ambulanta za testiranje in morebitno zaščito.")))]),

    P(1, "zdn_zivljenjske", "Zdravstvena nega pri življenjskih aktivnostih", "Model V. Henderson, proces zdravstvene nege, negovalne diagnoze, vitalni znaki, prehranjevanje, izločanje, gibanje, preprečevanje razjede zaradi pritiska.",
      "Pacientu pomagamo pri aktivnostih, ki jih ne zmore sam.",
      ["pozna 14 temeljnih življenjskih aktivnosti in proces zdravstvene nege,", "meri in vrednoti vitalne znake,", "oceni ogroženost za razjedo zaradi pritiska in izvaja preventivo."],
      "oba dela pisnega izpita in ustni izpit.",
      ["Negovalno diagnozo zamenjaš z medicinsko (»pljučnica« namesto »neučinkovito čiščenje dihalnih poti«).", "Ležečega pacienta ne obračaš vsaj na 2 uri.", "Utrip 110/min imaš za normalen."],
      [D("Proces zdravstvene nege in vitalni znaki", "Ugotavljanje, načrt, izvedba, vrednotenje.", """
**Proces zdravstvene nege**: ugotavljanje potreb → negovalna diagnoza → cilji → načrtovanje intervencij → izvedba → vrednotenje.

| Vitalni znak (odrasel) | Normalno |
| telesna temperatura | 36–37 °C (aksilarno) |
| srčni utrip | 60–100/min |
| dihanje | 12–20/min |
| krvni tlak | pod 120/80 mmHg optimalno, nad 140/90 hipertenzija |
| nasičenost s kisikom | 95–100 % |

Odstopanja: **tahikardija** (> 100), **bradikardija** (< 60), **tahipneja**, **dispneja**, **hipotenzija**, **febrilnost** (> 38 °C).""",
         T("Vrednoti vitalne znake", "Pacient ima RR 90/55, utrip 118/min, dihanje 24/min, je bled in poten. Kaj sklepaš?", "»vrednoti«.", "vitalni znaki; šok",
           ("Tlak.", "Hipotenzija."),
           ("Utrip in dihanje.", "Tahikardija, tahipneja."),
           ("Sklep.", "Znaki šoka – takoj obvesti zdravnika, položaj, kisik po naročilu.")))
       , D("Razjeda zaradi pritiska in gibanje", "Preventiva in ocenjevanje.", """
Ogroženost ocenimo z **lestvico Braden** (zaznavanje, vlažnost, aktivnost, gibljivost, prehrana, trenje in strig; nižji seštevek, večja ogroženost) ali Waterlow.

Rizična mesta: križnica, pete, trohanter, lopatice, zatilje, komolci.

| Stopnja | Opis |
| 1 | nebledeča rdečina, koža cela |
| 2 | delna izguba kože, mehur |
| 3 | izguba vseh plasti kože, viden maščobni sloj |
| 4 | vidne kite, mišica ali kost |

Preventiva: obračanje vsaj na 2 uri, antidekubitusna blazina, suha koža, prehrana, razbremenitev pet.""",
         T("Oceni razjedo", "Na križnici je nebledeča rdečina, koža je nepoškodovana. Stopnja in ukrep?", "»stopnja«.", "razjeda; stopnja",
           ("Stopnja.", "1. stopnja."),
           ("Ukrep.", "Razbremenitev, obračanje, nega kože, ponovna ocena po lestvici.")))]),

    P(1, "zdn_postopki", "Diagnostično-terapevtski postopki in zdravila", "Aplikacija zdravil (pravilo 10 P), poti aplikacije, izračun odmerka, odvzem krvi, infuzija, kateterizacija, vzorci.",
      "Tehnik zdravstvene nege pogosto pripravlja in aplicira zdravila po naročilu zdravnika.",
      ["pozna pravila varne aplikacije zdravil,", "zna izračunati odmerek in hitrost infuzije,", "pozna postopke odvzema krvi, urina in brisov ter vstavitve urinskega katetra."],
      "predvsem 2. del pisnega izpita.",
      ["Pri izračunu odmerka zamenjaš mg in ml.", "Intramuskularno injekcijo daš v zgornji notranji kvadrant zadnjice (nevarnost za ishiadični živec).", "Pri sistemu za infuzijo pozabiš, da je 1 ml = 20 kapljic."],
      [D("Aplikacija zdravil", "Pravila in poti.", """
**Pravilo 10 P**: pravi pacient, zdravilo, odmerek, pot, čas, dokumentiranje, razlog, odziv pacienta, pravica do zavrnitve, pravilna informacija.

| Pot | Primer |
| per os | tablete, sirupi |
| subkutano (s. c.) | inzulin, nizkomolekularni heparin (trebuh) |
| intramuskularno (i. m.) | deltoidna mišica, ventroglutealno |
| intravensko (i. v.) | bolus, infuzija |
| inhalacijsko, transdermalno, rektalno | pršilo, obliž, svečka |""",
         T("Izračunaj odmerek", "Naročenih je 75 mg zdravila, v ampuli je 100 mg/2 ml. Koliko ml pripraviš?", "»koliko ml«.", "odmerek; izračun",
           ("Koncentracija.", "100 mg / 2 ml = 50 mg/ml."),
           ("Račun.", "75 mg / 50 mg/ml = 1,5 ml.")))
       , D("Infuzija, odvzemi in kateterizacija", "Hitrost infuzije, vzorci.", """
> Hitrost infuzije (kapljice/min) = volumen (ml) × 20 / čas (min)

- **odvzem venske krvi**: identifikacija, vrstni red epruvet (hemokultura, citrat, serum, heparin, EDTA, glukoza), prevez do 1 minute,
- **urin**: srednji curek po umivanju; 24-urni urin; urinokultura v sterilno posodo,
- **urinski kateter**: aseptično, zaprt sistem, vrečka pod nivojem mehurja, pri moškem penis dvignjen.""",
         T("Izračunaj hitrost", "Naročenih je 500 ml fiziološke raztopine v 4 urah. Koliko kapljic na minuto?", "»kapljic na minuto«.", "infuzija; hitrost",
           ("Čas v minutah.", "4 h = 240 min."),
           ("Račun.", "500 × 20 / 240 ≈ 42 kapljic/min.")))]),

    P(1, "zdn_prva_pomoc", "Prva pomoč in nujna stanja", "Ocena po ABCDE, temeljni in dodatni postopki oživljanja, AED, anafilaksija, hipoglikemija, krvavitve, zastrupitve.",
      "V bolnišnici ali na cesti: pravilni prvi koraki rešijo življenje.",
      ["oceni pacienta po pristopu ABCDE,", "izvaja TPO z AED pri odraslem in otroku,", "prepozna in ukrepa ob anafilaksiji, hipoglikemiji in krvavitvi."],
      "oba dela pisnega izpita in ustni izpit.",
      ["Nezavestnemu diabetiku daš piti sladek čaj (nevarnost aspiracije).", "Pri anafilaksiji čakaš na zdravnika namesto adrenalina po protokolu.", "Pri otroku pozabiš 5 začetnih vpihov."],
      [D("ABCDE in oživljanje", "Sistematičen pristop.", """
| Črka | Kaj ocenimo |
| A (airway) | prehodnost dihalne poti |
| B (breathing) | dihanje, frekvenca, SpO<sub>2</sub> |
| C (circulation) | utrip, tlak, kapilarna polnitev, krvavitve |
| D (disability) | zavest (AVPU, GCS), zenice, glukoza |
| E (exposure) | pregled telesa, temperatura |

**TPO odrasel**: 30 : 2, globina 5–6 cm, 100–120/min, AED čim prej. **Otrok**: 5 začetnih vpihov, nato 15 : 2, globina tretjina prsnega koša.""",
         T("Oživljaj otroka", "Pri 4-letnem otroku ugotoviš, da ne diha. Si sam, s telefonom. Postopek?", "»otrok«, »oživljanje«.", "TPO; otrok",
           ("Začetek.", "5 začetnih vpihov."),
           ("Klic.", "112 na zvočniku."),
           ("Nadaljevanje.", "15 stisov : 2 vpiha.")))
       , D("Nujna stanja", "Anafilaksija, hipoglikemija, krvavitev.", """
- **anafilaksija**: oteklina, urtikarija, piskanje, padec tlaka; **adrenalin i. m.** v zunanje stegno (po protokolu), 112, ležeči položaj z dvignjenimi nogami,
- **hipoglikemija** (< 4 mmol/l): tresenje, potenje, zmedenost; zavesten – 15–20 g glukoze per os; nezavesten – glukagon ali glukoza i. v., nič per os,
- **močna krvavitev**: neposreden pritisk, kompresijska obveza, turniket na okončini,
- **zastrupitev**: 112, Center za zastrupitve, ne izzivaj bruhanja pri jedkovinah.""",
         T("Prepoznaj stanje", "Pacient z diabetesom se poti, trese in je zmeden, glukoza 2,8 mmol/l, požira. Kaj narediš?", "»glukoza«.", "hipoglikemija",
           ("Stanje.", "Hipoglikemija."),
           ("Ukrep.", "15–20 g glukoze per os (sok, glukozne tablete)."),
           ("Kontrola.", "Glukoza čez 15 minut, obvesti zdravnika.")))]),

    P(2, "zdn_internisticna", "Internistična in onkološka zdravstvena nega", "Srčno-žilne bolezni, bolezni dihal, sladkorna bolezen, ledvice; onkološki pacient, kemoterapija, obsevanje.",
      "Internistični pacienti so najpogostejši na oddelkih.",
      ["pozna zdravstveno nego pacienta s srčnim popuščanjem, miokardnim infarktom, KOPB in sladkorno boleznijo,", "pozna aplikacijo inzulina in samokontrolo,", "pozna stranske učinke onkološkega zdravljenja in zdravstveno nego."],
      "oba dela pisnega izpita in ustni izpit.",
      ["Pacientu s KOPB daš visok pretok kisika brez naročila.", "Inzulin injiciraš vedno v isto mesto.", "Pri nevtropeniji dovoliš sveže cvetje v sobi."],
      [D("Srce, dihala in diabetes", "Pogosta internistična stanja.", """
| Bolezen | Znaki | Zdravstvena nega |
| srčno popuščanje | oteklina nog, dispneja, nočno kašljanje | polsedeči položaj, tehtanje vsak dan, bilanca tekočin, manj soli |
| akutni koronarni sindrom | bolečina za prsnico, širjenje v roko | mir, EKG, kisik po naročilu, nadzor vitalnih znakov |
| KOPB | kronični kašelj, dispneja | dihalne vaje, kisik po naročilu (ciljna SpO<sub>2</sub> 88–92 %), inhalatorji |
| sladkorna bolezen | žeja, poliurija, hujšanje | samokontrola glukoze, menjava mest za inzulin, nega stopal |""",
         T("Načrtuj nego", "Pacient s srčnim popuščanjem je v 2 dneh pridobil 2 kg. Kaj to pomeni in kaj narediš?", "»tehtanje«.", "srčno popuščanje",
           ("Pomen.", "Zastajanje tekočine."),
           ("Ukrep.", "Obvesti zdravnika, bilanca tekočin, polsedeči položaj, opazuj otekline in dihanje.")))
       , D("Onkološki pacient", "Kemoterapija, obsevanje, nevtropenija.", """
- **kemoterapija**: slabost in bruhanje (antiemetiki pred aplikacijo), izpadanje las, vnetje ustne sluznice (nega ust), **nevtropenija** (zaščitna izolacija, brez svežega cvetja, higiena rok, merjenje temperature),
- **citostatiki**: priprava v zaščitni komori, rokavice, ravnanje z izločki 48 ur,
- **obsevanje**: koža na obsevanem polju – blago umivanje, brez dišav in vroče vode,
- psihosocialna podpora, obvladovanje bolečine.""",
         T("Ukrepaj ob vročini", "Pacient 10 dni po kemoterapiji ima 38,4 °C. Zakaj je to nujno?", "»nevtropenija«.", "febrilna nevtropenija",
           ("Vzrok.", "Možna febrilna nevtropenija – nizka obramba."),
           ("Ukrep.", "Takoj obvesti zdravnika, odvzem hemokultur po naročilu, zaščitna izolacija.")))]),

    P(2, "zdn_kirurska", "Kirurška in infekcijska zdravstvena nega", "Predoperativna in pooperativna nega, oskrba rane, drenaže, bolečina; nalezljive bolezni in izolacija.",
      "Pacient pred operacijo in po njej potrebuje skrbno pripravo in nadzor.",
      ["pozna predoperativno pripravo in pooperativni nadzor,", "pozna aseptično oskrbo rane in znake okužbe,", "pozna zdravstveno nego pacienta z nalezljivo boleznijo."],
      "oba dela pisnega izpita in ustni izpit.",
      ["Pred operacijo dovoliš hrano 2 uri prej (praviloma 6 ur tešče za hrano).", "Rano oskrbiš od zunaj navznoter.", "Bolečine ne oceniš z lestvico."],
      [D("Pred operacijo in po njej", "Priprava in nadzor.", """
**Predoperativno**: soglasje, tešče (hrana 6 h, bistre tekočine 2 h po protokolu), higiena, odstranitev nakita in proteze, premedikacija, označitev mesta, kontrolni seznam.

**Pooperativno**: vitalni znaki, zavest, bolečina (**VAS 0–10**), rana in drenaže, izločanje urina, slabost, zgodnja mobilizacija, preprečevanje tromboze (nogavice, heparin), dihalne vaje.

**Oskrba rane**: aseptično, od čistega proti nečistemu (od reza navzven); znaki okužbe: rdečina, oteklina, toplota, bolečina, gnoj, vročina.""",
         T("Prepoznaj zaplet", "Tretji dan po operaciji je rana rdeča, toplejša, izteka gnojna vsebina, telesna temperatura 38,2 °C. Kaj je to?", "»zaplet«.", "okužba rane",
           ("Znaki.", "Lokalni in sistemski znaki vnetja."),
           ("Sklep.", "Okužba operativne rane."),
           ("Ukrep.", "Obvesti zdravnika, bris rane po naročilu, aseptična preveza.")))
       , D("Infekcijska zdravstvena nega", "Nalezljive bolezni.", """
| Bolezen | Prenos | Posebnost |
| hepatitis A | fekalno-oralni | higiena rok, cepljenje |
| hepatitis B, C, HIV | kri, spolni stik | standardni ukrepi, ostri predmeti |
| gripa, covid-19 | kapljični | kirurška maska, cepljenje |
| <em>C. difficile</em> | kontaktni, spore | umivanje rok, klorni pripravki |
| meningokokni meningitis | kapljični | izolacija prvih 24 h antibiotika, profilaksa kontaktov |

Pri driski: bilanca tekočin, rehidracija, nega perianalne kože.""",
         T("Izberi ukrepe", "Pacient ima drisko zaradi <em>C. difficile</em>. Kateri ukrepi?", "»izolacija«.", "kontaktna izolacija",
           ("Izolacija.", "Kontaktna, lastno stranišče."),
           ("Roke.", "Umivanje z milom in vodo (razkužilo ne uniči spor)."),
           ("Okolje.", "Čiščenje s sporocidnim sredstvom.")))]),

    P(2, "zdn_dusevno", "Duševno zdravje", "Duševne motnje (depresija, anksioznost, shizofrenija, odvisnosti, demenca), terapevtska komunikacija, samomorilna ogroženost, posebni varovalni ukrepi.",
      "Odnos in pogovor sta v psihiatrični negi glavno orodje.",
      ["pozna pogoste duševne motnje in njihove znake,", "uporablja terapevtsko komunikacijo,", "prepozna samomorilno ogroženost in pozna posebne varovalne ukrepe."],
      "oba dela pisnega izpita in ustni izpit.",
      ["Pacienta z blodnjo prepričuješ, da nima prav.", "O samomorilnih mislih se bojiš vprašati (vprašanje ne poveča tveganja).", "Fizično oviranje izvedeš brez zdravnikove odredbe in nadzora."],
      [D("Duševne motnje", "Znaki in pristop.", """
| Motnja | Znaki | Pristop |
| depresija | potrtost, brezvoljnost, motnje spanja, samomorilne misli | podpora, opazovanje, varno okolje |
| anksiozna motnja | strah, nemir, napadi panike | mirno okolje, dihalne tehnike |
| shizofrenija | blodnje, halucinacije, umik | ne potrjuj in ne prepiraj, usmeri v resničnost |
| odvisnost od alkohola | odtegnitveni sindrom: tremor, potenje, delirij | nadzor vitalnih znakov, varnost |
| demenca | upad spomina, dezorientacija | stalnost, orientacija, varnost |""",
         T("Odzovi se na halucinacijo", "Pacient pravi, da mu glasovi govorijo, da je v nevarnosti. Kako odgovoriš?", "»komunikacija«.", "terapevtska komunikacija",
           ("Ne potrjuj.", "»Jaz glasov ne slišim.«"),
           ("Sočutje.", "»Vidim, da vas je strah, tu ste na varnem.«"),
           ("Nadzor.", "Opazuj in obvesti zdravnika.")))
       , D("Samomorilna ogroženost in varovalni ukrepi", "Varnost pacienta.", """
Znaki ogroženosti: govorjenje o smrti, poslavljanje, razdajanje stvari, nenadno pomirjenje po depresiji, prejšnji poskusi.

Ukrepi: **neposredno vprašaj**, ne puščaj samega, odstrani nevarne predmete, obvesti zdravnika, dokumentiraj.

**Posebni varovalni ukrepi** (Zakon o duševnem zdravju): **fizično oviranje** s pasovi ali **omejitev gibanja** na prostor – samo po odredbi zdravnika, najmanj časa, stalen nadzor, zapis.""",
         T("Ukrepaj ob sumu", "Pacientka po tednih potrtosti nenadoma deli osebne stvari sopacientkam in je mirna. Kaj narediš?", "»samomorilna ogroženost«.", "samomor; ogroženost",
           ("Znak.", "Razdajanje stvari in nenadno pomirjenje."),
           ("Ukrep.", "Neposredno vprašaj, ne puščaj same, obvesti zdravnika, dokumentiraj.")))]),

    P(3, "zdn_zena_otrok", "Žena, otročnica in otrok", "Nosečnost, porod in poporodno obdobje, dojenje, novorojenček, zdrav in bolan otrok, cepljenje.",
      "Nega se prilagaja starosti in posebnostim obdobja.",
      ["pozna potek nosečnosti, poroda in poporodnega obdobja,", "pozna nego novorojenčka in dojenje,", "pozna vitalne znake otroka, razvoj in cepilni program."],
      "oba dela pisnega izpita in ustni izpit.",
      ["Normalni utrip novorojenčka (120–160) imaš za tahikardijo.", "Vročino pri dojenčku ohlajaš z alkoholom.", "Lohije pripišeš krvavitvi."],
      [D("Nosečnost, porod, otročnica", "Obdobja in nega.", """
- **nosečnost** traja 40 tednov (280 dni), trije trimesečja; preventivni pregledi, šola za starše,
- **porod**: prva doba (odpiranje), druga (iztis), tretja (posteljična), četrta (2 uri nadzora),
- **poporodno obdobje (puerperij)** ~6 tednov: krčenje maternice, **lohije** (izcedek: krvave → rjave → bele), nega presredka, dojenje,
- **dojenje**: izključno do 6. meseca; pravilen prijem, dojenje po potrebi.

**Apgar** (1., 5., 10. minuta): barva, utrip, odziv, mišični tonus, dihanje; 7–10 normalno.""",
         T("Oceni po Apgarju", "Novorojenček: telo rožnato, okončine modrikaste (1), utrip 130 (2), joka (2), dobro giblje (2), močno joka (2). Seštevek?", "»Apgar«.", "Apgar",
           ("Seštevek.", "1 + 2 + 2 + 2 + 2 = 9."),
           ("Sklep.", "Dobro stanje.")))
       , D("Zdrav in bolan otrok", "Vitalni znaki in posebnosti.", """
| Starost | Utrip (/min) | Dihanje (/min) |
| novorojenček | 120–160 | 30–60 |
| dojenček | 100–150 | 25–40 |
| predšolski | 80–120 | 20–30 |
| šolski | 70–110 | 18–25 |

Posebnosti: hitra **dehidracija** (mokre plenice, solze, fontanela), vročinski krči, odmerki po telesni masi, prisotnost staršev. **Cepilni program**: obvezna in priporočena cepljenja po programu NIJZ (npr. ošpice-mumps-rdečke, davica-tetanus-oslovski kašelj).""",
         T("Prepoznaj dehidracijo", "Dojenček po driski ima suhe plenice 8 ur, udrto fontanelo in joka brez solz. Kaj to pomeni?", "»dehidracija«.", "dehidracija; otrok",
           ("Znaki.", "Malo urina, udrta fontanela, brez solz."),
           ("Sklep.", "Zmerna do huda dehidracija – takoj zdravnik.")))]),

    P(3, "zdn_starostnik", "Starostnik in paliativna oskrba", "Starostne spremembe, padci, inkontinenca, polifarmacija, demenca; paliativna oskrba, bolečina, umirajoči pacient in svojci.",
      "Starostnikov je vse več, paliativna oskrba pa je del vsake stroke.",
      ["pozna spremembe v starosti in sindrome starostnika,", "oceni ogroženost za padec in izvaja preventivo,", "pozna načela paliativne oskrbe in nego umirajočega."],
      "oba dela pisnega izpita in ustni izpit.",
      ["Zmedenost starostnika pripišeš starosti, ne pa okužbi ali zdravilom (delirij).", "Pri umirajočem vztrajaš pri hranjenju.", "Opioide odklanjaš iz strahu pred odvisnostjo pri paliativnem pacientu."],
      [D("Starostnik", "Gerontološki sindromi.", """
- **spremembe**: slabši vid in sluh, manj mišične mase, tanjša koža, manjši občutek žeje,
- **sindromi starostnika**: padci, inkontinenca, delirij, demenca, krhkost, polifarmacija, podhranjenost,
- **padci**: ocena ogroženosti (npr. Morse), primerna obutev, osvetlitev, pripomočki, klicna naprava na dosegu, nizka postelja,
- **delirij**: nenaden začetek, nihanje zavesti – iskati vzrok (okužba, dehidracija, zdravila).""",
         T("Prepreči padec", "Starostnik ponoči hodi na stranišče, je že dvakrat padel. Ukrepi?", "»padec«.", "padci; preventiva",
           ("Okolje.", "Nočna lučka, prosta pot, nizka postelja."),
           ("Pomoč.", "Klicna naprava, sobni stol ob postelji, obutev z nedrsečim podplatom."),
           ("Ocena.", "Lestvica ogroženosti, pregled zdravil.")))
       , D("Paliativna oskrba", "Kakovost življenja do konca.", """
Paliativna oskrba je celostna oskrba pacienta z neozdravljivo boleznijo in njegovih **svojcev**: telesne, psihične, socialne in duhovne potrebe.

- **bolečina**: ocena z lestvico, analgetiki po urniku (lestvica SZO), opioidi, nefarmakološki ukrepi,
- drugi simptomi: dispneja, slabost, zaprtje (ob opioidih), nemir, suha usta – nega ust,
- **umirajoči**: spremembe dihanja, hladne okončine, manjša potreba po hrani in tekočini; prisotnost svojcev, dostojanstvo,
- **žalovanje** svojcev, podpora.""",
         T("Nega umirajočega", "Umirajoča pacientka ne želi več jesti, ima suha usta. Kaj narediš?", "»umirajoči«.", "paliativa",
           ("Hrana.", "Ne vsiljuješ; to je naraven del umiranja."),
           ("Usta.", "Redna nega ust, vlaženje ustnic."),
           ("Svojci.", "Razložiš in jih vključiš.")))]),
]
