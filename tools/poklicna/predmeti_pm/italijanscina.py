# Italijanščina kot prvi predmet poklicne mature (materinščina italijanske narodne skupnosti),
# po predmetnem izpitnem katalogu PIK PM 2025 (čistopis) in katalogu 2027: izpitna pola 1
# (razumevanje in tvorba neumetnostnih besedil, 40 %), izpitna pola 2 (šolski esej, 30 %),
# ustni izpit (analiza književnega besedila, 30 %).
from predmeti_pm import P, D, T

PREDMET = dict(
    ime="Italijanščina",
    rod="italijanščine",
    osnova="italijanscina",
    opis="Italijanščina kot prvi predmet poklicne mature na narodnostno mešanem območju po katalogu 2025/2027: razumevanje in tvorba neumetnostnih besedil, jezik, šolski esej in književnost za ustni izpit.",
    kartica="Prvi predmet v italijanski narodni skupnosti: neumetnostna besedila, jezik, esej in italijanska književnost.",
    sklopi={
        1: ("Neumetnostna besedila (izpitna pola 1)", "Razumevanje izhodiščnega besedila in tvorba funkcionalnih besedil."),
        2: ("Jezik (riflessione sulla lingua)", "Besedišče, oblikoslovje, skladnja ter jezik v družbi in skozi čas."),
        3: ("Esej (izpitna pola 2)", "Saggio argomentativo o espositivo-argomentativo na književno temo."),
        4: ("Književnost (ustni izpit)", "Analiza književnega besedila ter avtorji od dolce stil nuovo do 20. stoletja."),
    },
    meta=[("2", "Izpitni poli"), ("120", "Minut"), ("70 + 30", "Odstotkov (pisno + ustno)"), ("Prvi", "Predmet")],
    izpit=[
        "Italijanščina je <strong>prvi predmet</strong> poklicne mature za dijake šol z italijanskim učnim jezikom (namesto slovenščine). Pisni del traja <strong>120 minut</strong> in ima dve izpitni poli po 60 minut (70 %).",
        "<strong>Izpitna pola 1</strong> (40 točk): razumevanje neumetnostnega besedila (prova di comprensione) in tvorba neumetnostnega besedila dane vrste. <strong>Izpitna pola 2</strong> (30 točk): <strong>šolski esej</strong> (saggio argomentativo o espositivo-argomentativo) na književno temo, ki jo komisija razglasi za dve leti. Pri poli 2 je dovoljen slovar.",
        "<strong>Ustni izpit</strong> traja do 20 minut (30 %): analiza književnega besedila s predstavitvijo avtorja, dela in književnega obdobja ter jezikovnih izbir. Ocenjujejo se znanje, povezovanje in izražanje (branje, govor).",
    ],
    pole_opis="Vadbene pole v zgradbi poklicne mature: izpitna pola 1 z razumevanjem in tvorbo neumetnostnega besedila ter izpitna pola 2 s šolskim esejem.",
    katalog=("Predmetni izpitni katalog za poklicno maturo, italijanščina (lingua italiana)", "https://www.ric.si/poklicna-matura/predmeti/prvi-predmet/italijanscina/"),
    dodatek=" Pri izpitni poli 2 smeš uporabljati slovar.",
)

POGLAVJA = [
    P(1, "ita_izpit_pm", "Izpit iz italijanščine na poklicni maturi", "Zgradba izpita, izpitni poli, ustni izpit, merila in točkovanje.",
      "Kako je sestavljen izpit iz italijanščine kot prvega predmeta in kako se ocenjuje vsak del.",
      ["pozna zgradbo pisnega in ustnega izpita ter delež posameznih delov,", "pozna merila za ocenjevanje eseja in ustnega izpita,", "zna razporediti čas na obeh izpitnih polah."],
      "pisni del ima dve poli po 60 minut (40 + 30 točk), ustni del 30 točk.",
      ["Prekratek ali predolg esej: drži se zahtevanega obsega in obeh navodil naloge.", "Na ustnem izpitu samo obnoviš vsebino, ne povežeš besedila z avtorjem in obdobjem.", "Pri poli 1 odgovarjaš iz splošnega znanja namesto iz izhodiščnega besedila."],
      [D("Zgradba izpita", "Dve izpitni poli in ustni izpit.", """
| Del izpita | Kaj delaš | Čas | Točke |
| Izpitna pola 1 | prova di comprensione di testi non letterari: vprašanja o izhodiščnem besedilu in tvorba neumetnostnega besedila | 60 min | 40 (40 %) |
| Izpitna pola 2 | saggio argomentativo o espositivo-argomentativo na književno temo | 60 min | 30 (30 %) |
| Ustni izpit | analiza književnega besedila, avtor, delo, obdobje, jezikovne izbire | do 20 min | 30 (30 %) |

Uporabljaš nalivno pero ali kemični svinčnik. Pri **izpitni poli 2** smeš uporabljati **slovar**. Tematsko linijo za esej (linea tematica) komisija razglasi na začetku šolskega leta in praviloma velja dve leti zapored; izbere jo s seznama del 20. stoletja v katalogu (Svevo, Pirandello, Moravia, Pavese, Calvino, Primo Levi, Sciascia, Morante, Tabucchi, Eco, Buzzati …).

> **Nasvet za čas:** pri poli 1 najprej dvakrat preberi besedilo (enkrat na hitro, enkrat natančno s podčrtovanjem), nato odgovarjaj po vrsti; za tvorbo besedila pusti vsaj 20 minut.""",
         T("Razporedi čas na izpitni poli", "Imaš 60 minut za izpitno polo 1 z desetimi vprašanji in tvorbo besedila. Kako boš delal?",
           "»izpitna pola 1«, »tempo«, »come organizzare il tempo«.", "čas; izpitna pola",
           ("Preberi navodila in vprašanja, preden bereš besedilo.", "Veš, kaj iščeš: podatke, namen, besedišče."),
           ("Preberi besedilo dvakrat in označi ključne podatke.", "Okrog 10 minut."),
           ("Odgovori na vprašanja o besedilu.", "Okrog 25 minut, odgovori s celimi povedmi, kadar to zahteva navodilo."),
           ("Napiši in preveri tvorbeno nalogo.", "Okrog 20 minut + 5 minut za pregled pravopisa."))),
       D("Merila za ocenjevanje", "Kaj prinaša točke pri eseju in na ustnem izpitu.", """
## Esej (izpitna pola 2)

| Merilo | Kaj ocenjevalec gleda |
| Rispondenza alle richieste | ali odgovoriš na obe zahtevi navodila |
| Conoscenze | znanje o delu, avtorju in obdobju |
| Organizzazione | zgradba, povezanost (coesione) in smiselnost (coerenza) |
| Svolgimento | koliko vidikov teme obdelaš |
| Originalità e senso critico | lastno stališče, kritična presoja |
| Lessico, sintassi, ortografia | ustrezno besedišče, pravilna skladnja in pravopis |

## Ustni izpit

Ocenjujejo se tri področja po 10 točk: **znanje in prepoznavanje glavnih pojmov** (conoscenze), **povezovanje znanja in poglabljanje** (collegare le conoscenze) ter **obvladanje izraznih sredstev** (lessico, strutture, pronuncia, lettura). Brez pomoči izpraševalca dobiš višjo oceno.""",
         T("Preveri esej po merilih", "Napisal si esej. Kako ga v zadnjih petih minutah preveriš?",
           "»rileggi«, »controlla«, »merila«.", "merila; pregled",
           ("Ali odgovoriš na obe zahtevi navodila?", "Če je druga zahteva samo omenjena, dodaj odstavek."),
           ("Ali ima vsak odstavek eno misel in povezovalnik?", "inoltre, tuttavia, di conseguenza, infine."),
           ("Popravi pravopis in naglase.", "perché, poiché, è/e, po', qual è.")))]),

    P(1, "ita_analisi_testo", "Razumevanje neumetnostnega besedila", "Vrste besedil, coerenza in coesione, strategije branja, eksplicitne in implicitne informacije.",
      "Izpitna pola 1 se začne z izhodiščnim neumetnostnim besedilom: publicističnim, strokovnim, poljudnoznanstvenim ali uradnim.",
      ["prepozna vrsto besedila, namen in naslovnika,", "poišče podatke, glavno misel (concetti principali) in tematski načrt besedila,", "razloži povezovalna sredstva (connettivi, anafore) in sklepa o implicitnih pomenih."],
      "vprašanja zaprtega in odprtega tipa o izhodiščnem besedilu (prova di comprensione).",
      ["Odgovor prepišeš iz besedila brez preoblikovanja, ko navodilo zahteva povzetek s svojimi besedami.", "Zamenjaš namen besedila (informirati, prepričati, navajati) z njegovo temo.", "Spregledaš povezovalnike, ki obrnejo pomen (però, tuttavia, invece)."],
      [D("Vrste besedil in namen", "Testo informativo, espositivo, argomentativo, regolativo, descrittivo, narrativo.", """
| Vrsta besedila | Namen | Prepoznavni znaki |
| narrativo | pripoveduje dogodke | časovno zaporedje, pretekli časi |
| descrittivo | opisuje | pridevniki, prostorski izrazi |
| espositivo / informativo | razlaga, obvešča | definicije, podatki, tretja oseba |
| argomentativo | prepričuje | teza, argomenti, protiargument, sklep |
| regolativo | navaja, kaj storiti | velelnik, nedoločnik, oštevilčeni koraki |

Besedilo je **coerente**, ko so misli smiselno povezane (ena tema, logično zaporedje), in **coeso**, ko so povezane z jezikovnimi sredstvi: zaimki (anafora: <em>Marco… lui</em>), sopomenke, povezovalniki (<em>quindi, perciò, infatti, inoltre, tuttavia</em>).

## Vrste branja

- **lettura orientativa**: preletiš naslov, podnaslove, slike, da veš, o čem je besedilo,
- **lettura selettiva**: iščeš določen podatek (datum, število, ime),
- **lettura analitica**: natančno bereš, podčrtuješ ključne besede in povzemaš odstavke.""",
         T("Določi vrsto in namen besedila", "Določi vrsto besedila in namen avtorja (es. articolo di giornale sul riciclo).",
           "»tipo di testo«, »scopo dell'autore«, »a chi si rivolge«.", "tipo di testo; scopo; destinatario",
           ("Poglej vir, naslov in obliko.", "Časopisni članek z naslovom v obliki trditve."),
           ("Poišči tezo in argumente ali le podatke.", "Če avtor zagovarja stališče in navaja razloge, je besedilo argomentativo."),
           ("Napiši namen z glagolom.", "Lo scopo è convincere il lettore a fare la raccolta differenziata."))),
       D("Glavne misli in povezave", "Concetti principali, piano tematico, connettivi, impliciti.", """
**Tematski načrt** (piano tematico) dobiš tako, da vsakemu odstavku pripišeš eno kratko povzemalno poved. Glavna misel besedila je pogosto v uvodu ali sklepu.

| Povezovalnik | Odnos |
| e, inoltre, anche | dodajanje |
| ma, però, tuttavia, invece | nasprotje |
| perché, poiché, dato che | vzrok |
| quindi, perciò, di conseguenza | posledica |
| per esempio, cioè, ossia | ponazoritev, pojasnilo |
| infine, in conclusione | sklep |

**Implicitna informacija** ni zapisana, a jo razbereš: iz <em>Anche quest'anno il treno è arrivato in ritardo</em> sklepaš, da zamude niso izjema.""",
         T("Povzemi odstavek", "Povzemi drugi odstavek v eni povedi.", "»riassumi«, »sintetizza«, »idea principale«.", "riassunto; idea principale",
           ("Podčrtaj ključne besede v odstavku.", "Samo samostalnike in glagole, ki nosijo pomen."),
           ("Izpusti primere in ponovitve.", "Ostanejo trditev in vzrok."),
           ("Zapiši s svojimi besedami v eni povedi.", "Il riciclo riduce i rifiuti e fa risparmiare materie prime.")),
         T("Razloži povezovalnik", "Kakšno vlogo ima <em>tuttavia</em> v povedi …?", "»funzione del connettivo«, »che rapporto esprime«.", "connettivo; coesione",
           ("Preberi del pred in za povezovalnikom.", "Prvi del trdi nekaj pozitivnega, drugi omejitev."),
           ("Poimenuj odnos.", "Tuttavia izraža nasprotje (avversativo)."),
           ("Predlagaj sopomenko za preverjanje.", "Tuttavia = però, ciononostante.")))]),

    P(1, "ita_testi_funzionali", "Tvorba neumetnostnih besedil", "Prošnja za zaposlitev, CV, reklamacija, zapisnik, poročilo, ocena, poslovno pismo.",
      "Drugi del izpitne pole 1 zahteva besedilo dane vrste. Katalog našteva funkcionalna besedila, ki jih moraš znati tvoriti.",
      ["pozna zgradbo in jezik funkcionalnih besedil (domanda di assunzione, curriculum vitae, reclamo, verbale, relazione, recensione, lettera commerciale),", "upošteva naslovnika, namen in ustrezen register,", "pravilno uporablja ločila in oblike vljudnosti."],
      "tvorba besedila dane vrste v izpitni poli 1, z upoštevanjem vseh navodil.",
      ["Neformalni register (ciao, tu) v uradnem dopisu.", "Manjka naslovnik, datum ali podpis.", "Ne upoštevaš vseh točk iz navodila."],
      [D("Uradni dopis in poslovno pismo", "Lettera formale, domanda di assunzione, reclamo, lettera commerciale.", """
## Zgradba uradnega pisma

- pošiljatelj (levo zgoraj) in naslovnik (desno),
- kraj in datum (<em>Capodistria, 10 maggio 2027</em>),
- zadeva: <strong>Oggetto:</strong> Domanda di assunzione,
- nagovor: <em>Gentile Signora, / Spettabile Ditta,</em>,
- jedro: namen, podatki, zahteva,
- sklep: <em>In attesa di un Vostro cortese riscontro, porgo distinti saluti.</em>,
- podpis in priloge (<em>Allegati: curriculum vitae</em>).

| Besedilo | Jedro |
| domanda di assunzione | na katero mesto se prijavljaš, izobrazba, izkušnje, zakaj si primeren, razpoložljivost |
| reclamo | kaj si kupil ali naročil, kdaj, kaj je narobe, kaj zahtevaš (zamenjava, vračilo) |
| lettera commerciale | povpraševanje, ponudba, naročilo, s točnimi podatki o količini, ceni, roku |
| risposta a un'inserzione | omeniš oglas (vir, datum) in odgovoriš na zahteve oglasa |

> Uporabljaj **Lei / Voi** z veliko začetnico, pogojnik vljudnosti (<em>vorrei, sarei grato</em>) in brez okrajšav.""",
         T("Napiši reklamacijo", "Kupil si prenosnik, ki se po tednu dni ne prižge. Napiši reklamacijo trgovini (100–150 besed).",
           "»scrivi un reclamo«, »lettera formale«.", "reclamo; lettera formale",
           ("Glava: pošiljatelj, naslovnik, kraj, datum, oggetto.", "Oggetto: Reclamo per computer portatile difettoso."),
           ("Uvod: kaj, kdaj, kje si kupil (številka računa).", "Il 2 maggio ho acquistato presso il Vostro negozio …"),
           ("Jedro: opis napake in posledic.", "Dopo una settimana il computer non si accende più."),
           ("Zahteva in rok.", "Chiedo la sostituzione del prodotto entro 15 giorni."),
           ("Vljuden sklep in podpis.", "Distinti saluti, Marco Rossi. Allegato: copia dello scontrino."))),
       D("Poročila in ocene", "Curriculum vitae, verbale, relazione, recensione, regolamento, testo pubblicitario.", """
| Besedilo | Zgradba in jezik |
| curriculum vitae | osebni podatki, izobrazba, delovne izkušnje, jeziki, digitalne in druge spretnosti; obratni časovni red, alineje |
| verbale (zapisnik) | datum, kraj, prisotni, dnevni red, potek po točkah, sklepi, podpis zapisnikarja; preteklik, brezosebno |
| relazione (poročilo) | uvod (namen, okoliščine), potek, rezultati, sklep; objektivno, tretja oseba |
| recensione (ocena) | podatki o delu, kratka predstavitev vsebine, ocena z utemeljitvijo, priporočilo |
| testo pubblicitario | slogan, nagovor bralca (tu/voi), velelnik, pridevniki, presežnik |

**Ločila:** vejica loči naštevanje in vrinjene stavke, ne loči pa osebka od povedka; podpičje loči daljše dele naštevanja; dvopičje uvaja naštevanje ali premi govor.""",
         T("Napiši zapisnik sestanka", "Napiši zapisnik sestanka razrednega sveta dijakov.", "»verbale«, »resoconto della riunione«.", "verbale; riunione",
           ("Uvodni podatki.", "Il giorno 12 marzo 2027, alle ore 13, nell'aula 5 si è riunito il consiglio …"),
           ("Prisotni in dnevni red.", "Presenti: … Ordine del giorno: 1. gita scolastica, 2. varie."),
           ("Potek po točkah, brezosebno.", "Si è discusso …, si è deciso …"),
           ("Konec in podpis.", "La riunione si è chiusa alle ore 14. Il verbalista: …")))]),

    P(2, "ita_lessico", "Besedišče in pomen besed", "Polisemija, sinonimi in antonimi, besedne družine, pomenska polja, morfemi in tvorba besed.",
      "Jezikovna vprašanja v izpitni poli 1 preverjajo pomen besed iz izhodiščnega besedila in njihovo tvorbo.",
      ["razloži pomen besed in izrazov v sobesedilu in jih parafrazira,", "prepozna sopomenke, protipomenke, nadpomenke, večpomenskost in pomenska polja,", "razčleni besedo na morfeme (radice, prefisso, suffisso) in pozna načine tvorbe."],
      "naloge o pomenu in tvorbi besed iz izhodiščnega besedila.",
      ["Sopomenka ne ustreza sobesedilu (večpomenska beseda).", "Zamenjaš predpono in pripono.", "Pomanjševalnico zamenjaš z ljubkovalnico ali slabšalnico."],
      [D("Pomenska razmerja", "Significato e significante, polisemia, sinonimia, antonimia, iperonimi.", """
Vsaka beseda ima **significante** (glasovno ali pisno obliko) in **significato** (pomen). Pomen je odvisen od sobesedila.

| Pojem | Pomen | Primer |
| sinonimi | podoben pomen | casa – abitazione |
| antonimi | nasproten pomen | alto – basso; vivo – morto |
| iperonimo / iponimo | nadpomenka / podpomenka | fiore – rosa |
| polisemia | ena beseda, več pomenov | penna (pero ptice, pisalo) |
| omonimi | ista oblika, različen izvor | riso (riž) – riso (smeh) |
| campo semantico | besede iste teme | scuola: aula, lavagna, voto |
| famiglia lessicale | besede z istim korenom | fiore, fioraio, fiorire |

Pomen je **denotativen** (slovarski) ali **konotativen** (čustveni, pridruženi): <em>volpe</em> = žival / zvit človek.""",
         T("Pomen besede v sobesedilu", "Spiega il significato della parola <em>pesante</em> nella frase »un clima pesante in ufficio«.",
           "»spiega il significato«, »sostituisci con un sinonimo«.", "significato; sinonimo; contesto",
           ("Preberi celo poved in okolico.", "Gre za vzdušje, ne za težo."),
           ("Določi preneseni pomen.", "pesante = teso, opprimente."),
           ("Preveri z zamenjavo v povedi.", "un clima teso in ufficio – pomen ostane."))),
       D("Tvorba besed", "Morfemi, derivazione, alterazione, composizione.", """
Beseda se deli na **morfeme**: koren (radice, nosi pomen) in obrazila: **prefisso** (pred korenom), **suffisso** (za korenom), **desinenza** (končnica za spol in število): <em>in-cred-ibil-e</em>.

- **derivazione**: nova beseda s pripono ali predpono (<em>lavoro → lavoratore, fare → disfare</em>),
- **alterazione**: spremeni odtenek pomena: pomanjševalnice (-ino, -etto, -ello), povečevalnice (-one), slabšalnice (-accio), ljubkovalnice (-uccio),
- **composizione**: zloženke (<em>capostazione, portafoglio, apriscatole</em>),
- izposojenke in tujke (<em>computer, sport</em>), kratice (<em>UE, CV</em>).""",
         T("Razčleni besedo", "Dividi in morfemi la parola <em>riscrivere</em> e indica il tipo di formazione.", "»morfemi«, »prefisso«, »suffisso«, »derivata«.", "morfemi; derivazione",
           ("Poišči koren.", "scriv-"),
           ("Poišči predpono in končnico.", "ri- (ponovitev), -ere (nedoločnik)."),
           ("Poimenuj tvorbo.", "Parola derivata con prefisso.")))]),

    P(2, "ita_morfologia", "Besedne vrste", "Samostalnik, člen, pridevnik, zaimek, glagol (načini, časi, stanja), prislov, predlog, veznik.",
      "Katalog zahteva, da znaš besedne vrste prepoznati, analizirati in pravilno uporabiti v lastnem besedilu.",
      ["analizira samostalnike, člene, pridevnike, prislove in zaimke po obliki in vlogi,", "pozna glagolske načine in čase, tvorno, trpno in povratno obliko,", "pravilno uporablja predloge in veznike kot povezovalna sredstva."],
      "jezikovne naloge v izpitni poli 1 in pravilnost lastnega besedila (merilo sintassi).",
      ["Napačna raba congiuntivo (penso che è namesto penso che sia).", "Napačno ujemanje deležnika s pomožnikom essere.", "Zamenjava zaimkov gli/le in ne/ci."],
      [D("Imenske besede in zaimki", "Nome, articolo, aggettivo, pronome.", """
| Besedna vrsta | Kaj določamo | Primer |
| nome | spol, število, vrsta (comune/proprio, concreto/astratto, collettivo) | gente – collettivo |
| articolo | determinativo, indeterminativo, partitivo | lo studente, uno zaino, del pane |
| aggettivo | qualificativo (stopnje), possessivo, dimostrativo, indefinito | bellissimo, più alto di |
| pronome | personale, relativo, possessivo, dimostrativo, indefinito | che, il quale, cui |

**Osebni zaimki** v vlogi predmeta: <em>lo, la, li, le</em> (neposredni), <em>gli, le</em> (posredni), združeni <em>glielo</em>; <em>ne</em> (od tega, nekaj), <em>ci</em> (tja, o tem). Oziralni zaimek <em>cui</em> stoji za predlogom (<em>la città in cui vivo</em>).""",
         T("Analiza besede", "Fai l'analisi grammaticale delle parole sottolineate.", "»analisi grammaticale«, »che parte del discorso«.", "analisi grammaticale",
           ("Določi besedno vrsto.", "<em>quale</em> v »la ragazza alla quale scrivo« = pronome relativo."),
           ("Dodaj oblikovne lastnosti.", "femminile singolare."),
           ("Določi, na kaj se nanaša.", "Nadomešča samostalnik <em>ragazza</em>."))),
       D("Glagol", "Modi, tempi, forma attiva, passiva, riflessiva.", """
| Način | Raba | Primer |
| indicativo | resničnost | studio, ho studiato, studierò |
| congiuntivo | negotovost, želja, mnenje, za nekaterimi vezniki | penso che sia; benché piova |
| condizionale | pogoj, vljudnost, prihodnost v preteklosti | vorrei; disse che sarebbe venuto |
| imperativo | ukaz | vieni!, non toccare! |
| infinito, participio, gerundio | neosebne oblike | studiare, studiato, studiando |

Sestavljeni časi s pomožnikom <em>avere</em> ali <em>essere</em>; pri <em>essere</em> se deležnik ujema z osebkom (<em>le ragazze sono partite</em>). **Trpnik**: <em>essere/venire + participio</em> (<em>la lettera è scritta da Anna</em>). **Povratna oblika**: <em>mi lavo, ci vediamo</em>.""",
         T("Popravi glagolsko obliko", "Correggi l'errore: »Credo che Marco ha ragione.«", "»correggi«, »forma verbale corretta«.", "congiuntivo; correzione",
           ("Poišči glagol v odvisniku.", "ha ragione."),
           ("Preveri, kaj zahteva glagol nadrednega stavka.", "credere che → congiuntivo."),
           ("Zapiši pravilno.", "Credo che Marco abbia ragione.")))]),

    P(2, "ita_sintassi", "Skladnja stavka in povedi", "Stavčni členi, dopolnila, priredje in podredje, odvisniki, periodo ipotetico, premi in odvisni govor.",
      "Katalog zahteva logično analizo stavka (analisi logica) in povedi (analisi del periodo) ter pravilno tvorbo zloženih povedi.",
      ["prepozna osebek, povedek (verbale, nominale) in dopolnila,", "loči priredje in podredje ter vrste odvisnikov,", "pravilno tvori periodo ipotetico in pretvori premi govor v odvisnega."],
      "naloge analisi logica in del periodo, pretvorbe povedi.",
      ["Periodo ipotetico tretje vrste s pogojnikom v pogojnem stavku (se avrei).", "Pri odvisnem govoru ne spremeniš časov in zaimkov.", "Povedek s copulo zamenjaš z glagolskim povedkom."],
      [D("Analisi logica", "Soggetto, predicato, complementi.", """
**Predicato verbale**: glagol s polnim pomenom (<em>Luca corre</em>). **Predicato nominale**: vez <em>essere</em> + imenski del (<em>Luca è stanco</em>).

| Dopolnilo | Vprašanje | Primer |
| complemento oggetto | chi? che cosa? | leggo **un libro** |
| di termine | a chi? a che cosa? | scrivo **a Paolo** |
| di specificazione | di chi? di che cosa? | il libro **di Anna** |
| di luogo | dove? da dove? | vado **a scuola** |
| di tempo | quando? per quanto tempo? | **ieri**, **per due ore** |
| d'agente | da chi? (pri trpniku) | scritto **da Dante** |
| di mezzo, di modo, di causa, di fine | con che cosa? come? perché? a che scopo? | **in treno**, **con calma**, **per la pioggia** |""",
         T("Logična analiza", "Fai l'analisi logica: »Ieri Marta ha regalato un libro al fratello.«", "»analisi logica«, »complementi«.", "analisi logica; complementi",
           ("Poišči povedek.", "ha regalato – predicato verbale."),
           ("Poišči osebek (chi?).", "Marta."),
           ("Določi dopolnila z vprašanji.", "un libro – oggetto; al fratello – di termine; ieri – di tempo."))),
       D("Analisi del periodo", "Coordinazione, subordinazione, periodo ipotetico, discorso indiretto.", """
Poved ima **glavni stavek** (proposizione principale), lahko **priredne** (coordinate: e, ma, o, quindi) in **odvisne** (subordinate). Odvisniki so **espliciti** (z osebno glagolsko obliko: <em>perché era stanco</em>) ali **impliciti** (z nedoločnikom, deležnikom, gerundijem: <em>essendo stanco</em>).

| Odvisnik | Veznik | Primer |
| causale | perché, poiché | poiché pioveva, rimasi a casa |
| finale | perché + cong., per + inf. | studio per superare l'esame |
| temporale | quando, mentre, dopo che | mentre leggevo, suonò il telefono |
| concessiva | benché, sebbene + cong. | benché fosse tardi, uscì |
| relativa | che, il quale, cui | il libro che leggo |
| oggettiva / soggettiva | che | so che verrai; è giusto che tu parli |

## Periodo ipotetico

| Tip | Se … (protasi) | Apodosi |
| della realtà | se piove (indicativo) | resto a casa |
| della possibilità | se piovesse (cong. imperfetto) | resterei (condizionale presente) |
| dell'irrealtà | se fosse piovuto (cong. trapassato) | sarei rimasto (condizionale passato) |

**Odvisni govor:** <em>Disse: »Vengo domani.«</em> → <em>Disse che sarebbe venuto il giorno dopo.</em> Spremeniš osebo, čas in časovne prislove (oggi → quel giorno, domani → il giorno dopo).""",
         T("Pretvori v periodo ipotetico", "Trasforma in periodo ipotetico dell'irrealtà: »Se studi, superi l'esame.«", "»periodo ipotetico«, »trasforma«.", "periodo ipotetico; irrealtà",
           ("Določi tip izhodiščne povedi.", "della realtà (indicativo)."),
           ("Pogojni stavek: congiuntivo trapassato.", "Se avessi studiato,"),
           ("Glavni stavek: condizionale passato.", "avresti superato l'esame.")))]),

    P(2, "ita_lingua_societa", "Jezik, sporazumevanje in jezikovne zvrsti", "Prvine sporazumevanja, funkcije jezika, registri, strokovni jeziki, narečja, zgodovina jezika in manjšina.",
      "Jezik v družbi: kako se sporočilo prilagodi okoliščinam in kako se je italijanščina razvijala.",
      ["prepozna prvine sporazumevanja in jezikovne funkcije,", "loči registre, strokovne jezike in jezik medijev ter oglasov,", "pozna jezikovne družine, razvoj italijanščine, narečja in položaj italijanske manjšine."],
      "vprašanja o izhodiščnem besedilu (register, funkcija jezika) in na ustnem izpitu.",
      ["Narečja so »napačna italijanščina«: so samostojni sistemi iz latinščine.", "Register zamenjaš z zvrstjo (strokovni jezik).", "Pozabiš na naslovnika pri izbiri registra."],
      [D("Sporazumevanje in zvrsti", "Elementi della comunicazione, funzioni, registri, linguaggi settoriali.", """
Prvine sporazumevanja (Jakobson): **emittente, destinatario, messaggio, codice, canale, contesto (referente)**. Vsaki pripada **funkcija jezika**:

| Funkcija | Poudarek na | Besedilo |
| referenziale | vsebini | novica, učbenik |
| emotiva / espressiva | pošiljatelju | dnevnik, pismo prijatelju |
| conativa | naslovniku | oglas, navodilo |
| fatica | kanalu | Pronto? Mi senti? |
| metalinguistica | kodu | slovarska razlaga |
| poetica | sporočilu samemu | pesem, slogan |

**Registri:** aulico, formale, standard, colloquiale, familiare, volgare. **Linguaggi settoriali**: medicina, pravo, informatika, gospodarstvo – natančni strokovni izrazi, kratice, brezosebne oblike.""",
         T("Določi register in funkcijo", "Quale registro e quale funzione prevale nel testo pubblicitario …?", "»registro«, »funzione linguistica«.", "registro; funzione",
           ("Poglej naslovnika in nagovor.", "tu, velelnik: Scopri! Prova!"),
           ("Določi funkcijo.", "conativa (prepričuje naslovnika)."),
           ("Določi register z dokazom iz besedila.", "colloquiale: kratke povedi, vzkliki."))),
       D("Italijanščina skozi čas in prostor", "Famiglie linguistiche, dal latino all'italiano, dialetti, minoranza.", """
Italijanščina je **romanski jezik** indoevropske družine (z njo še francoščina, španščina, portugalščina, romunščina). Razvila se je iz **ljudske latinščine** (latino volgare). Prvi zapisi: <em>Indovinello veronese</em> (8./9. st.), <em>Placito capuano</em> (960). Knjižni jezik temelji na **florentinščini 14. stoletja** (Dante, Petrarca, Boccaccio); Pietro Bembo (<em>Prose della volgar lingua</em>, 1525) jo postavi za zgled, Manzoni jo v 19. st. približa govorjeni rabi.

- **dialetti**: samostojni sistemi iz latinščine (veneto, friulano, istroveneto …), danes ob standardni italijanščini,
- **italiano regionale**: standard z barvo pokrajine (izgovor, besede),
- **minoranza italiana** v Sloveniji (Koper, Izola, Piran): ustavno varovana, dvojezičnost, šole z italijanskim učnim jezikom, istrobeneško narečje v vsakdanji rabi.""",
         T("Primerjaj narečje in standard", "Confronta una frase in dialetto istroveneto con l'italiano standard.", "»dialetto«, »italiano standard«, »differenze«.", "dialetto; standard",
           ("Zapiši obe različici.", "»Xe tardi, andemo!« – »È tardi, andiamo!«"),
           ("Poišči glasovne in oblikovne razlike.", "xe/è, andemo/andiamo."),
           ("Pojasni rabo.", "Narečje v družini in med prijatelji, standard v šoli in uradih.")))]),

    P(3, "ita_saggio", "Šolski esej (saggio argomentativo)", "Izpitna pola 2: razčlemba naslova, načrt, uvod, jedro, sklep, citati, merila.",
      "Esej izpitne pole 2 je argumentativen ali razlagalno-argumentativen; tema je vezana na književno delo s seznama in na sodobnost.",
      ["razume navodilo in obe zahtevi naloge,", "zgradi tezo, argumente s primeri iz dela in protiargument,", "piše povezano, z ustreznim besediščem in pravopisom."],
      "izpitna pola 2: esej na književno temo (30 točk), dovoljen slovar.",
      ["Obnova vsebine namesto argumentacije.", "Ni lastnega stališča ali sklepa.", "Odstavki brez povezovalnikov in brez primerov iz dela."],
      [D("Načrt in zgradba eseja", "Tesi, argomenti, antitesi, conclusione.", """
## Koraki

- **razčleni naslov**: podčrtaj ključne besede in obe zahtevi (npr. <em>analizza il rapporto tra il protagonista e la società; esprimi la tua opinione</em>),
- **zbiranje idej**: iz dela (dogodki, osebe, citati) in iz sodobnosti,
- **scaletta** (načrt): uvod – 3 argumenti – protiargument – sklep,
- piši, nato **preberi** po merilih.

| Del | Vsebina | Izrazi |
| introduzione | predstavitev teme, avtorja in dela, teza | In questo saggio intendo dimostrare che … |
| argomentazione | vsak odstavek en argument + primer iz dela | In primo luogo …, inoltre …, ad esempio … |
| antitesi | možen ugovor in zavrnitev | Qualcuno potrebbe obiettare che …, tuttavia … |
| conclusione | povzetek, odgovor na tezo, povezava s sodobnostjo | In conclusione …, alla luce di quanto detto … |""",
         T("Načrtuj esej", "Il protagonista de »Il fu Mattia Pascal« cerca la libertà. Ci riesce? Argomenta.", "»argomenta«, »esprimi la tua opinione«, »saggio«.", "saggio; tesi; argomenti",
           ("Postavi tezo.", "Mattia non trova la libertà, perché senza identità non si può vivere nella società."),
           ("Izberi tri argumente iz dela.", "Adriano Meis non può sposarsi, denunciare il furto, avere documenti."),
           ("Dodaj protiargument.", "All'inizio si sente libero dai legami familiari."),
           ("Sklep s povezavo s sodobnostjo.", "Anche oggi l'identità è legata ai documenti e ai social."))),
       D("Jezik eseja", "Coesione, citazioni, lessico critico.", """
- **Citat** iz dela daj v narekovaje in ga pojasni: <em>Come afferma il narratore, »…«; con queste parole …</em>,
- uporabljaj **sedanjik** za vsebino dela (presente storico): <em>Mattia decide di …</em>,
- **besedišče kritike**: narratore, protagonista, tematica, stile, punto di vista, ironia, alienazione, identità,
- izogibaj se ponavljanju: sinonimi, zaimki, perifraze (<em>lo scrittore siciliano</em> = Pirandello),
- preveri **ločila**, naglase (<em>perché, è, più, città</em>) in apostrof (<em>un'idea, un amico, qual è</em>).""",
         T("Vključi citat", "Nel tuo saggio usa una citazione per sostenere un argomento.", "»cita«, »fai riferimento al testo«.", "citazione; argomento",
           ("Napovej citat.", "Il protagonista stesso riconosce: …"),
           ("Navedi kratek citat v narekovajih.", "»Io sono il fu Mattia Pascal.«"),
           ("Razloži, kaj dokazuje.", "La frase mostra che Mattia ha perso la propria identità.")))]),

    P(4, "ita_analisi_letteraria", "Analiza književnega besedila", "Ustni izpit: parafraza, teme, pripovedovalec, metrika, retorične figure, kontekst.",
      "Na ustnem izpitu analiziraš besedilo, predstaviš avtorja in obdobje ter pojasniš jezikovne izbire.",
      ["glasno in izrazno bere ter parafrazira besedilo,", "prepozna figure (suono, significato, sintassi, pensiero) in razloži njihov učinek,", "poveže besedilo z avtorjem, delom in književnozgodovinskim okvirom."],
      "ustni izpit: analiza besedila (30 točk), 15 minut priprave.",
      ["Naštevaš figure brez razlage učinka.", "Ne ločiš avtorja in pripovedovalca.", "Pozabiš na kontekst obdobja."],
      [D("Poezija: metrika in figure", "Verso, rima, strofa, figure retoriche.", """
**Verso**: endecasillabo (11 zlogov, najpogostejši), settenario, novenario. **Rima**: baciata (AABB), alternata (ABAB), incrociata (ABBA), incatenata (ABA BCB – terzina dantesca). **Kitice**: terzina, quartina, sonetto (2 quartine + 2 terzine), canzone, verso libero (20. st.).

| Skupina | Figure |
| suono | onomatopea, allitterazione, assonanza, consonanza, paronomasia |
| significato | metafora, similitudine, metonimia, sineddoche, ossimoro, allegoria |
| sintassi | anafora, parallelismo, inversione (anastrofe), enjambement, chiasmo |
| pensiero | sinestesia, analogia, ironia, iperbole, antitesi |""",
         T("Razloži figuro", "Individua la figura nel verso »M'illumino / d'immenso« (Ungaretti) e spiegane l'effetto.", "»figura retorica«, »effetto«.", "figura retorica; effetto",
           ("Poimenuj figuro.", "Analogia/metafora: svetloba kot doživetje neskončnosti; kratka verza."),
           ("Razloži dobesedni in preneseni pomen.", "Pesnik doživi občutek povezanosti z vesoljem."),
           ("Poveži s poetiko.", "Ermetismo: bistvena beseda, belina, verso libero."))),
       D("Proza: pripovedna analiza", "Fabula e intreccio, narratore, punto di vista, personaggi, tempo e spazio.", """
- **fabula** (zaporedje dogodkov v času) in **intreccio** (kako so dogodki razporejeni v besedilu: flashback, anticipazione),
- **narratore**: interno (prva oseba) ali esterno (tretja oseba), onnisciente ali s **focalizzazione** (interna, esterna),
- **personaggi**: protagonista, antagonista, statični in dinamični, opis neposreden ali posreden,
- **tempo e spazio**: zgodovinski okvir, simbolni prostori,
- **tecniche**: discorso diretto, indiretto, indiretto libero, monologo interiore, flusso di coscienza (Svevo).

## Shema ustne analize

| Korak | Vprašanje |
| 1 | Chi è l'autore e in quale periodo scrive? |
| 2 | Di quale opera fa parte il brano e di che cosa parla? |
| 3 | Quali temi emergono? |
| 4 | Quali scelte linguistiche e stilistiche (figure, lessico, sintassi)? |
| 5 | Che cosa ne pensi e come si collega all'oggi? |""",
         T("Analiziraj odlomek proze", "Analizza un brano de »I Malavoglia« di Verga.", "»analizza il brano«, »tecnica narrativa«.", "analisi; narratore",
           ("Umesti odlomek.", "Verismo, 1881, ciclo dei Vinti."),
           ("Določi pripovedovalca in tehniko.", "Narratore popolare, impersonalità, discorso indiretto libero, regressione."),
           ("Poimenuj temo.", "Ideale dell'ostrica, legame con la famiglia e il paese."),
           ("Zaključi z mnenjem.", "Il mondo dei pescatori di Aci Trezza è travolto dal progresso.")))]),

    P(4, "ita_letteratura_origini_cinquecento", "Od dolce stil nuovo do renesanse", "Dante, Petrarca, Boccaccio, Lorenzo de' Medici, Machiavelli, Ariosto, Tasso.",
      "Književnozgodovinski sklopi kataloga od 13. do 16. stoletja.",
      ["predstavi dolce stil nuovo in Dantejevo Božansko komedijo,", "pozna Petrarcov Canzoniere in Boccacciov Decameron,", "predstavi humanizem in renesanso: Lorenzo de' Medici, Machiavelli, Ariosto, Tasso."],
      "ustni izpit: besedilo in avtor iz teh obdobij.",
      ["Zamenjaš Beatrice (Dante) in Laura (Petrarca).", "Pri Decameronu ne omeniš okvirne pripovedi.", "Machiavellija zreduciraš na »cilj opravičuje sredstva«."],
      [D("Duecento in Trecento", "Dolce stil nuovo, Dante, Petrarca, Boccaccio.", """
| Avtor | Dela | Ključni pojmi |
| **Dante Alighieri** (1265–1321) | Vita nova, Divina Commedia (Inferno, Purgatorio, Paradiso), De vulgari eloquentia | donna angelo (Beatrice), allegoria, terzina, potovanje duše k Bogu, vodnik Vergil |
| **Francesco Petrarca** (1304–1374) | Canzoniere (Rerum vulgarium fragmenta, 366 pesmi) | Laura, notranji razkol, sonet, petrarkizem, humanizem |
| **Giovanni Boccaccio** (1313–1375) | Decameron (100 novel) | okvirna pripoved (kuga 1348, 10 mladih, 10 dni), fortuna, amore, ingegno, meščanstvo |

**Dolce stil nuovo** (Guinizzelli, Cavalcanti, Dante): ljubezen oplemeniti srce, ženska kot angel posrednik med človekom in Bogom, sladek, izbran jezik.""",
         T("Predstavi avtorja in delo", "Presenta Dante e la struttura della Divina Commedia.", "»presenta l'autore«, »struttura dell'opera«.", "autore; opera; struttura",
           ("Življenje in obdobje.", "Firenze, guelfi bianchi, esilio 1302."),
           ("Zgradba dela.", "3 cantiche × 33 canti + 1 = 100, terzine incatenate, endecasillabo."),
           ("Pomen in teme.", "Viaggio allegorico dell'anima, giustizia divina, contrappasso."))),
       D("Quattrocento in Cinquecento", "Umanesimo, Rinascimento, Controriforma.", """
| Avtor | Delo | Ključni pojmi |
| **Lorenzo de' Medici** | Canzona di Bacco (Trionfo di Bacco e Arianna) | carpe diem: »Quant'è bella giovinezza«, humanizem v Firencah |
| **Niccolò Machiavelli** | Il Principe (1513), Mandragola | virtù in fortuna, realistična politika, država kot cilj |
| **Ludovico Ariosto** | Orlando furioso | viteški ep, ironija, ottava, Orlandova norost, Angelica |
| **Torquato Tasso** | Gerusalemme liberata | protireformacija, prva križarska vojna, razpetost med čutnim in verskim |

**Humanizem** postavi človeka v središče, obnovi antične klasike; **renesansa** prinese harmonijo, mero in vsestranskega človeka. **Protireformacija** (tridentinski koncil) prinese verski nadzor in notranji nemir (Tasso).""",
         T("Primerjaj dve obdobji", "Confronta l'Umanesimo e la Controriforma attraverso Ariosto e Tasso.", "»confronta«, »differenze«.", "confronto; periodo",
           ("Opiši pogled na svet v prvem obdobju.", "Ariosto: ironia, armonia, gioco della fortuna."),
           ("Opiši drugo obdobje.", "Tasso: inquietudine, fede, conflitto tra piacere e dovere."),
           ("Poveži z zgodovino.", "Concilio di Trento (1545–1563).")))]),

    P(4, "ita_letteratura_seicento_ottocento", "Od baroka do verizma in dekadentizma", "Galileo, Marino, Goldoni, Alfieri, Parini, Foscolo, Leopardi, Manzoni, Verga, Pascoli, D'Annunzio.",
      "Književnozgodovinski sklopi kataloga od 17. do konca 19. stoletja.",
      ["predstavi barok, razsvetljenstvo in Goldonijevo reformo komedije,", "pozna Foscola, Leopardija in Manzonija (romantika, risorgimento),", "predstavi verizem (Verga) in dekadentizem (Pascoli, D'Annunzio)."],
      "ustni izpit: besedilo in avtor iz teh obdobij.",
      ["Leopardijev pesimizem brez razlikovanja faz (storico, cosmico).", "Verizem enačiš s francoskim naturalizmom brez razlik.", "Manzonija omejiš na zgodbo Renza in Lucie brez provvidenza."],
      [D("Seicento in Settecento", "Barocco, scienza, Illuminismo.", """
| Avtor | Delo | Ključni pojmi |
| **Galileo Galilei** | Sidereus nuncius, Dialogo sopra i due massimi sistemi | znanstvena metoda, poljudna proza v italijanščini, proces 1633 |
| **Giovan Battista Marino** | Adone | barok: »è del poeta il fin la meraviglia«, concettismo, metafore |
| **Carlo Goldoni** | La locandiera, Il servitore di due padroni | reforma komedije: namesto maske značaji, napisan tekst |
| **Vittorio Alfieri** | Saul, Mirra, Vita | tragedija, tiranija, svoboda posameznika |
| **Giuseppe Parini** | Il Giorno, Odi | razsvetljenska satira plemstva, civilna poezija |""",
         T("Pojasni Goldonijevo reformo", "Spiega la riforma del teatro di Goldoni con un esempio.", "»riforma«, »commedia dell'arte«.", "riforma; commedia",
           ("Kaj je bilo prej.", "Commedia dell'arte: maschere, improvvisazione, canovaccio."),
           ("Kaj Goldoni spremeni.", "Testo scritto, personaggi realistici, »Mondo e Teatro«."),
           ("Primer.", "Mirandolina ne »La locandiera«: inteligentna meščanka.")))
       , D("Ottocento", "Neoclassicismo, Romanticismo, Risorgimento, Verismo, Decadentismo.", """
| Avtor | Delo | Ključni pojmi |
| **Ugo Foscolo** | Dei Sepolcri, Ultime lettere di Jacopo Ortis, soneti (A Zacinto) | neoklasicizem in predromantika, iluzije, spomin, domovina |
| **Giacomo Leopardi** | Canti (L'infinito, A Silvia, Il sabato del villaggio), Operette morali | pesimizem (storico → cosmico), natura matrigna, idillio |
| **Alessandro Manzoni** | I promessi sposi, Il cinque maggio | zgodovinski roman, »vero storico«, provvidenza, jezik florentinščine |
| **Giovanni Verga** | I Malavoglia, Mastro-don Gesualdo, Rosso Malpelo | verizem, impersonalità, ciclo dei Vinti, ideale dell'ostrica |
| **Giovanni Pascoli** | Myricae, X Agosto, Il fanciullino | dekadentizem, poetika otroka, nido, simbol, onomatopeja |
| **Gabriele D'Annunzio** | Il piacere, Alcyone (La pioggia nel pineto) | estetizem, superuomo, panizem, glasbenost verza |""",
         T("Primerjaj dva pesnika", "Confronta il rapporto con la natura in Leopardi e D'Annunzio.", "»confronta«, »natura«.", "confronto; natura",
           ("Leopardi.", "Natura matrigna, indifferente al dolore umano."),
           ("D'Annunzio.", "Panismo: il poeta si fonde con la natura (La pioggia nel pineto)."),
           ("Sklep.", "Due visioni opposte: pessimismo e vitalismo estetico.")))]),

    P(4, "ita_letteratura_novecento", "Književnost 20. stoletja", "Pirandello, Svevo, hermetizem (Ungaretti, Montale, Quasimodo, Saba), neorealizem in sodobna proza.",
      "Zadnji književnozgodovinski sklop kataloga in hkrati obdobje, iz katerega so dela za esej.",
      ["predstavi Pirandella (umorismo, maschera) in Sveva (inetto, psihoanaliza),", "pozna poezijo Ungarettija, Montala, Quasimoda in Sabe,", "pozna neorealizem in pisatelje: Calvino, Pavese, Moravia, Levi, Sciascia, Morante, Bassani, Eco, Tomizza, Slataper."],
      "ustni izpit in esej izpitne pole 2 (dela z seznama kataloga).",
      ["Pirandellov umorismo zamenjaš s komičnim.", "Montalovega »male di vivere« ne povežeš s simboli (muro, osso).", "Neorealizma ne umestiš v čas po 2. svetovni vojni."],
      [D("Pirandello, Svevo in poezija", "Crisi dell'io, umorismo, inetto, ermetismo.", """
| Avtor | Delo | Ključni pojmi |
| **Luigi Pirandello** | Il fu Mattia Pascal, Uno, nessuno e centomila, Sei personaggi in cerca d'autore, Così è (se vi pare), Enrico IV | maschera in vita, umorismo (sentimento del contrario), relativizem, teatro nel teatro |
| **Italo Svevo** | La coscienza di Zeno, Una vita, Senilità | inetto, psihoanaliza, ironija, Trst, nezanesljiv pripovedovalec |
| **Giuseppe Ungaretti** | L'allegria (Veglia, Soldati, Mattina) | vojna, bistvena beseda, belina, analogija |
| **Eugenio Montale** | Ossi di seppia (Spesso il male di vivere ho incontrato) | male di vivere, correlativo oggettivo, divina indifferenza |
| **Salvatore Quasimodo** | Ed è subito sera, Alle fronde dei salici | hermetizem, nato civilna poezija |
| **Umberto Saba** | Il Canzoniere (Trieste, La capra) | »poesia onesta«, vsakdanjost, Trst |""",
         T("Razloži ključni pojem", "Che cos'è l'umorismo per Pirandello? Fai un esempio.", "»spiega il concetto«, »esempio«.", "umorismo; maschera",
           ("Definicija.", "Avvertimento del contrario (komično) → sentimento del contrario (premislek)."),
           ("Primer iz eseja L'umorismo.", "La vecchia signora truccata: prima ridiamo, poi capiamo la sua tristezza."),
           ("Poveži z delom.", "Mattia Pascal / Adriano Meis: maschere che non lasciano vivere."))),
       D("Neorealizem in sodobna proza", "Narrativa del Novecento.", """
**Neorealismo** (približno 1943–1955): pričevanje o vojni, odporništvu in revščini, preprost jezik, angažma (Vittorini, Pratolini, Pavese, Calvino – I sentieri dei nidi di ragno).

| Avtor | Delo | Tema |
| Primo Levi | Se questo è un uomo, La tregua | pričevanje o Auschwitzu, dostojanstvo človeka |
| Cesare Pavese | La luna e i falò, La casa in collina | vrnitev, korenine, osamljenost |
| Alberto Moravia | Gli indifferenti, La noia | brezbrižnost meščanstva, odtujenost |
| Italo Calvino | Le città invisibili, Il barone rampante, Se una notte d'inverno un viaggiatore | od neorealizma k fantastiki in kombinatoriki |
| Leonardo Sciascia | Il giorno della civetta, A ciascuno il suo | mafija, resnica in moč |
| Elsa Morante | La storia, L'isola di Arturo | zgodovina skozi preproste ljudi |
| Giorgio Bassani | Il giardino dei Finzi-Contini | rasni zakoni, Ferrara, spomin |
| Umberto Eco | Il nome della rosa | postmodernizem, detektivka v srednjem veku |
| Fulvio Tomizza, Scipio Slataper | Materada; Il mio Carso | Istra, Kras, obmejna identiteta |""",
         T("Umesti avtorja", "Colloca Calvino nella letteratura del Novecento.", "»colloca«, »fasi della produzione«.", "Calvino; fasi",
           ("Prva faza.", "Neorealismo: I sentieri dei nidi di ragno (1947)."),
           ("Druga faza.", "Fantastico: trilogia I nostri antenati."),
           ("Tretja faza.", "Combinatoria e postmoderno: Le città invisibili, Se una notte …")))]),
]
