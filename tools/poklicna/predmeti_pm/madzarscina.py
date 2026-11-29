# Madžarščina kot prvi predmet poklicne mature (materinščina madžarske narodne skupnosti), po
# predmetnem izpitnem katalogu (Magyar nyelv mint anyanyelv, PIK PM 2025) in katalogu 2027:
# 1. feladatlap (nem művészi szöveg, 40 %), 2. feladatlap (iskolai irodalmi fogalmazás, 30 %),
# szóbeli vizsga (nyelvi kérdés 10 % + irodalom 20 %).
from predmeti_pm import P, D, T

PREDMET = dict(
    ime="Madžarščina",
    rod="madžarščine",
    osnova="slovenscina",
    opis="Madžarščina kot prvi predmet poklicne mature na narodnostno mešanem območju po katalogu 2025/2027: razumevanje in tvorba neumetnostnih besedil, jezik, šolska književna fogalmazás in književnost za ustni izpit.",
    kartica="Prvi predmet v madžarski narodni skupnosti: neumetnostno besedilo, jezik, književni spis in madžarska ter svetovna književnost.",
    sklopi={
        1: ("Neumetnostna besedila (1. feladatlap)", "Razumevanje besedila in tvorba krajšega besedila (100–150 besed)."),
        2: ("Jezik (nyelv)", "Glasoslovje, besedje, besedne vrste, skladnja, besedilo, pravopis, jezik in družba."),
        3: ("Književnost (2. feladatlap in ustni izpit)", "Šolski književni spis ter svetovna in madžarska književnost."),
    },
    meta=[("2", "Izpitni poli"), ("120", "Minut"), ("70 + 30", "Odstotkov (pisno + ustno)"), ("Prvi", "Predmet")],
    izpit=[
        "Madžarščina je <strong>prvi predmet</strong> poklicne mature za dijake dvojezičnih šol v Prekmurju (namesto slovenščine). Pisni del traja <strong>120 minut</strong> (70 %).",
        "<strong>1. feladatlap</strong> (60 minut, 40 %): naloge o neumetnostnem besedilu (publicističnem, strokovnem, poljudnoznanstvenem ali uradnem), ki preverjajo razumevanje in jezikovno znanje, ter <strong>krajše besedilo</strong> po danih merilih (100–150 besed). <strong>2. feladatlap</strong> (60 minut, 30 %): voden ali manj voden <strong>šolski književni spis</strong> (400–600 besed) ob poljubnem književnem delu ali odlomku.",
        "<strong>Ustni izpit</strong> (do 20 minut, 30 %): <strong>jezikovno vprašanje</strong> ob neumetnostnem besedilu (10 %; teme: ember és nyelv, kommunikáció, a magyar nyelv története) in <strong>književnost</strong> (20 %): glasno branje, razlaga in analiza besedila.",
    ],
    pole_opis="Vadbene pole v zgradbi poklicne mature: 1. feladatlap z neumetnostnim besedilom in krajšim spisom ter 2. feladatlap s šolskim književnim spisom.",
    katalog=("Predmetni izpitni katalog za poklicno maturo, madžarščina (magyar nyelv mint anyanyelv)", "https://www.ric.si/poklicna-matura/predmeti/prvi-predmet/madzarscina/"),
)

POGLAVJA = [
    P(1, "mad_izpit_pm", "Izpit iz madžarščine na poklicni maturi", "Zgradba izpita, obe feladatlapa, ustni izpit in merila.",
      "Kako je sestavljen izpit iz madžarščine kot prvega predmeta in kako se točkuje.",
      ["pozna zgradbo pisnega in ustnega izpita ter deleže,", "pozna merila za ocenjevanje spisov in ustnega nastopa,", "zna razporediti čas pri obeh feladatlapih."],
      "pisni del: dva feladatlapa po 60 minut (40 % + 30 %), ustni del 30 %.",
      ["Spis ne doseže ali močno preseže zahtevanega obsega.", "Pri ustnem izpitu bereš z napačnim naglasom ali zatikanjem.", "Odgovori ne izhajajo iz izhodiščnega besedila."],
      [D("Zgradba izpita", "Írásbeli és szóbeli vizsga.", """
| Del | Kaj delaš | Čas | Delež |
| 1. feladatlap | naloge ob neumetnostnem besedilu (szövegértés, nyelvi feladatok) in krajše besedilo, 100–150 besed | 60 min | 40 % |
| 2. feladatlap | irányított ali kevésbé irányított iskolai irodalmi fogalmazás, 400–600 besed | 60 min | 30 % |
| Ustni: nyelv | jezikovno vprašanje ob neumetnostnem besedilu | 15 min priprave | 10 % |
| Ustni: irodalom | glasno branje, razlaga, analiza | do 20 min | 20 % |

Pišeš z modrim ali črnim kemičnim ali nalivnim peresom. **Vodeni spis** (irányított) ima zapisana merila, ki jim slediš po vrsti; **manj voden** (kevésbé irányított) dopušča bolj samostojno razlago.""",
         T("Načrtuj čas pri 1. feladatlapu", "Imaš 60 minut za naloge ob besedilu in krajši spis. Kako razporediš čas?", "»1. feladatlap«, »időbeosztás«.", "čas; feladatlap",
           ("Preberi vprašanja, nato besedilo.", "Okrog 10 minut."),
           ("Reši naloge po vrsti.", "Okrog 25 minut; nejasne pusti za konec."),
           ("Napiši krajše besedilo in preveri obseg ter pravopis.", "Okrog 25 minut."))),
       D("Merila za ustni izpit", "Kaj ocenjujejo pri jezikovnem in književnem delu.", """
Pri **jezikovnem vprašanju** se ocenjujejo: upoštevanje govornega položaja in jezikovne vljudnosti, samostojnost v pogovoru, jasnost in pravilen naglas, knjižni jezik in besedišče (ne narečno).

Pri **književnosti**: glasno branje (helyesejtés, tempo, hangsúly), poznavanje dela in obdobja, samostojnost analize, raba strokovnih pojmov. Brez pomoči izpraševalca dobiš višjo oceno (7 točk in več pomeni samostojno analizo).

> Glasno branje vadi vnaprej: madžarski naglas je **vedno na prvem zlogu**, dolžine samoglasnikov in soglasnikov (<em>kör – kőr, hal – hall</em>) spreminjajo pomen.""",
         T("Pripravi ustni nastop", "Dobiš odlomek iz Kosztolányijeve Édes Anna. Kako uporabiš 15 minut priprave?", "»szóbeli«, »felkészülés«.", "ustni; priprava",
           ("Preberi odlomek dvakrat, enkrat polglasno.", "Označi težke besede in premore."),
           ("Zapiši ključne točke: avtor, delo, mesto odlomka, tema.", "Lélektani regény, Anna in Vizyjevi."),
           ("Pripravi 2–3 opažanja o slogu in sporočilu.", "Elidegenedés, cselédsors, belső monológ.")))]),

    P(1, "mad_szovegertes", "Razumevanje neumetnostnega besedila", "Pošiljatelj, naslovnik, namen, tema, zvrst, iskanje podatkov in sklepanje.",
      "1. feladatlap se začne z neumetnostnim besedilom (publicističnim, strokovnim, poljudnoznanstvenim ali uradnim).",
      ["določi pošiljatelja (feladó), naslovnika (címzett), namen, temo in zvrst besedila,", "poišče zahtevane podatke in povzame glavne misli,", "rešuje pomenske, oblikoslovne, skladenjske, besedilne in slogovne naloge ob besedilu."],
      "naloge ob besedilu v 1. feladatlapu.",
      ["Tema in namen besedila sta zamenjana.", "Odgovor iz splošnega znanja, ne iz besedila.", "Spregledaš veznike, ki obrnejo pomen (de, azonban, mégis)."],
      [D("Govorni položaj in vrsta besedila", "Kommunikációs helyzet, műfaj, stílusréteg.", """
| Vprašanje | Kje iščeš | Primer |
| Ki a feladó? | podpis, vir, uvod | újságíró, intézmény |
| Ki a címzett? | nagovor, slog | szülők, diákok, polgárok |
| Mi a szándék? | glagoli, velelnik, sklep | tájékoztat, meggyőz, felhív |
| Mi a téma? | naslov, ključne besede | a műanyag hulladék |
| Milyen műfaj? | oblika, zgradba | hír, interjú, hirdetés, kérvény |

**Slogovne plasti** (stílusrétegek): társalgási, publicisztikai, tudományos-szakmai (ismeretterjesztő), hivatalos, szépirodalmi. Publicistični slog: aktualnost, citati, naslovi; strokovni: termini, pasivne in neosebne oblike, natančnost; uradni: ustaljene formule.""",
         T("Določi govorni položaj", "Határozd meg a szöveg feladóját, címzettjét és szándékát!", "»feladó«, »címzett«, »szándék«.", "feladó; címzett; szándék",
           ("Poglej vir in podpis.", "Polgármesteri Hivatal → feladó."),
           ("Poišči nagovor.", "Kedves Lakosok! → címzett: a település lakói."),
           ("Iz glagolov določi namen.", "kérjük, tegyék ki … → felhívás, cselekvésre késztet."))),
       D("Iskanje podatkov in povzemanje", "Adatkeresés, tételmondat, összefoglalás.", """
**Tételmondat** (temeljna poved) nosi glavno misel odstavka, navadno na začetku. Za povzetek: v vsakem odstavku poišči tételmondat, izpusti primere in ponovitve, povezuj z vezniki.

| Veznik | Razmerje |
| és, továbbá, valamint | dodajanje |
| de, azonban, viszont, mégis | nasprotje |
| mert, ugyanis, hiszen | vzrok |
| ezért, tehát, így | posledica |
| például, vagyis | ponazoritev, pojasnilo |""",
         T("Povzemi besedilo", "Foglald össze a szöveg lényegét 3–4 mondatban!", "»foglald össze«, »lényeg«.", "összefoglalás; tételmondat",
           ("Poišči tételmondat vsakega odstavka.", "Podčrtaj ga."),
           ("Preoblikuj s svojimi besedami.", "Brez citiranja celih povedi."),
           ("Poveži povedi z vezniki.", "Először …, ezért …, végül …")))]),

    P(1, "mad_szovegalkotas", "Tvorba krajšega besedila", "Besedilne vrste kataloga: pismo, uradno pismo, prošnja, prijava, vabilo, življenjepis, motivacijsko pismo, novica, oglas, intervju.",
      "Drugi del 1. feladatlapa: krajše besedilo (100–150 besed) po danih merilih.",
      ["upošteva zvrstne zahteve besedilne vrste,", "piše ustrezno, razumljivo, pravopisno in slovnično pravilno,", "upošteva vse točke navodila in obseg."],
      "krajše besedilo v 1. feladatlapu (100–150 besed).",
      ["Manjka kraj in datum ali podpis.", "Tikanje (te) v uradnem pismu namesto Ön/Önök.", "Preseženo ali premalo besed."],
      [D("Uradna besedila", "Hivatalos levél, kérvény, pályázat, motivációs levél, önéletrajz.", """
## Zgradba uradnega pisma (hivatalos levél)

- pošiljatelj in naslovnik, **Tárgy:** (zadeva),
- nagovor: <em>Tisztelt Igazgató Úr! / Tisztelt Hölgyem/Uram!</em>,
- jedro: namen, podatki, prošnja ali zahteva,
- sklep: <em>Válaszát előre is köszönöm. Tisztelettel:</em>,
- kraj in datum (<em>Lendva, 2027. május 10.</em>), podpis, priloge (<em>Melléklet</em>).

| Vrsta | Jedro |
| kérvény | kaj prosiš, utemeljitev, rok |
| pályázat / motivációs levél | na kaj se prijavljaš, izkušnje, zakaj si primeren |
| szakmai önéletrajz | személyes adatok, tanulmányok, munkatapasztalat, nyelvtudás, készségek |
| meghívó | kdo, kaj, kdaj, kje, program, prijava |

> Uporabljaj vikanje z **Ön / Önök** in pogojnik vljudnosti (<em>szeretném kérni, lenne szíves</em>).""",
         T("Napiši prošnjo", "Írj kérvényt az iskola igazgatójának, amelyben szabadnapot kérsz egy sportverseny miatt (100–150 szó)!", "»írj kérvényt«, »hivatalos levél«.", "kérvény; hivatalos levél",
           ("Glava in zadeva.", "Tárgy: Kérvény távolmaradás engedélyezésére"),
           ("Nagovor in namen.", "Tisztelt Igazgató Úr! Azzal a kéréssel fordulok Önhöz, hogy …"),
           ("Utemeljitev s podatki.", "május 15-én az országos atlétikai versenyen képviselem az iskolát."),
           ("Sklep, kraj, datum, podpis.", "Kérésem kedvező elbírálását remélve, tisztelettel: …"))),
       D("Publicistična in zasebna besedila", "Hír, beszámoló, interjú, hirdetés, magánlevél, jellemzés.", """
| Vrsta | Zgradba in jezik |
| hír (novica) | odgovori na vprašanja ki? mit? hol? mikor? miért? hogyan?; najpomembnejše najprej, objektivno |
| beszámoló (poročilo) | potek dogodka po vrsti, pretekli čas, vtisi na koncu |
| interjú | predstavitev sogovornika, vprašanja in odgovori, sklep |
| hirdetés (oglas) | kaj, cena, kontakt, kratke povedi |
| magánlevél | nagovor (<em>Kedves Anna!</em>), tikanje, osebni ton, pozdrav (<em>Ölel: …</em>) |
| jellemzés (oris) | zunanjost, značaj, dejanja kot dokaz, mnenje |""",
         T("Napiši novico", "Írj rövid hírt az iskolai jótékonysági napról!", "»írj hírt«, »tudósítás«.", "hír; 5W",
           ("Naslov in prva poved z bistvom.", "Ki, mit, hol, mikor."),
           ("Podrobnosti in citat.", "»Örülünk, hogy …« – mondta az igazgató."),
           ("Preveri obseg in objektivnost.", "Brez osebnih mnenj.")))]),

    P(2, "mad_hangtan_szotan", "Glasoslovje, besedje in besedne vrste", "Hangtan, illeszkedés, mássalhangzótörvények, szókészlet, szófajok, szóelemek, szóalkotás, jelentéstan.",
      "Jezikovne naloge ob besedilu in ustni izpit preverjajo glasoslovje, besedje, pomen in oblikoslovje.",
      ["pozna samoglasnike in soglasnike, samoglasniško harmonijo in soglasniške zakone,", "loči besedne vrste in besedotvorne prvine (tő, képző, jel, rag),", "pozna pomenska razmerja in plasti besedja (jövevényszó, idegen szó, szólás, közmondás)."],
      "jezikovne naloge v 1. feladatlapu in ustni jezikovni del.",
      ["Zamenjaš jel in rag.", "Hasonulás zapišeš po izgovoru (pravopis ostane po besedotvorju: barátság).", "Szólás in közmondás zamenjaš."],
      [D("Glasoslovje", "Hang, betű, hangrend, illeszkedés, mássalhangzótörvények.", """
Madžarščina ima 14 samoglasnikov (kratki in dolgi pari: a–á, e–é, i–í, o–ó, ö–ő, u–ú, ü–ű) in 25 soglasnikov (tudi dolgi: <em>hall, könnyű</em>).

- **hangrend**: magas (e, é, i, í, ö, ő, ü, ű), mély (a, á, o, ó, u, ú), vegyes (mešane besede),
- **illeszkedés** (samoglasniška harmonija): obrazilo se prilagodi korenu: <em>házban – kertben – kőben</em>,

| Soglasniški zakon | Primer |
| zöngésség szerinti hasonulás | <em>népdal</em> [nébdal], <em>vasgolyó</em> [vazsgolyó] |
| teljes hasonulás | <em>egészség</em> [egésség], <em>azzal</em> |
| összeolvadás | <em>látja</em> [láttya] |
| rövidülés | <em>váltsd</em> |
| kiesés | <em>mondtam</em> [montam] |""",
         T("Poimenuj glasovni pojav", "Milyen hangtörvény érvényesül a <em>népdal</em> szóban?", "»hangtörvény«, »kiejtés«.", "hasonulás; kiejtés",
           ("Zapiši izgovor.", "[nébdal]"),
           ("Primerjaj s pisavo.", "Nezveneči p se pred zvenečim d izgovori kot zveneči b."),
           ("Poimenuj in preveri pravopis.", "Zöngésség szerinti részleges hasonulás; zapis ostane po szóelemző elvu (nép + dal)."))),
       D("Besedje in besedne vrste", "Szókészlet, jelentéstan, szófajok, szóelemek.", """
| Pojem | Primer |
| egyjelentésű / többjelentésű | ceruza / levél (rastlina, pismo) |
| azonos alakú | ár (cena, poplava, šilo) |
| rokon értelmű (szinonima) | szép – csinos – gyönyörű |
| ellentétes (antonima) | nagy – kicsi |
| hangutánzó / hangfestő | csörög / kacsázik |
| jövevényszó / idegen szó | asztal (slovanska) / internet |
| szólás / közmondás | »kibújik a szög a zsákból« / »Lassan járj, tovább érsz.« |

**Besedne vrste**: ige, névszók (főnév, melléknév, számnév, névmás, igenevek: főnévi, melléknévi, határozói), határozószó, viszonyszók (névelő, névutó, igekötő, kötőszó, módosítószó), mondatszók.

**Szóelemek**: szótő + toldalék: **képző** (nova beseda: <em>tanul-ó</em>), **jel** (število, čas, način: <em>ház-ak, olvas-t</em>), **rag** (sklon, oseba: <em>ház-ban, olvas-ok</em>). Vrstni red: tő – képző – jel – rag (<em>tanul-ó-k-nak</em>). Szóalkotás: szóképzés, szóösszetétel, mozaikszó.""",
         T("Razčleni besedo", "Bontsd szóelemekre: <em>tanulóinknak</em>!", "»szóelemekre bontás«, »képző, jel, rag«.", "szóelemek; toldalék",
           ("Poišči koren.", "tanul (ige)"),
           ("Loči obrazila po vrsti.", "-ó (képző: melléknévi igenév → főnév), -i (birtoktöbbesítő jel), -nk (birtokos személyjel), -nak (rag)."),
           ("Določi besedno vrsto celote.", "főnév, részeshatározó ragos alak.")))]),

    P(2, "mad_mondattan_szovegtan", "Skladnja, besedilo in pravopis", "Mondatrészek, szószerkezetek, egyszerű és összetett mondat, szöveg, stílus, helyesírás.",
      "Skladnja in besediloslovje sta jedro jezikovnih nalog ob besedilu; pravopis se ocenjuje v obeh spisih.",
      ["prepozna stavčne člene in besedne zveze,", "loči enostavčne in zložene povedi (priredje, podredje),", "pozna kohezijo besedila, slogovne plasti in pravopisna načela."],
      "jezikovne naloge v 1. feladatlapu, pravilnost spisov.",
      ["Pri zloženih povedih pozabiš na vejico pred veznikom hogy, mert, ami.", "Pisanje skupaj in narazen (szóösszetétel) po občutku.", "Alany in tárgy zamenjaš pri pasivnih zgradbah."],
      [D("Skladnja", "Mondatrészek, szószerkezetek, mondatfajták.", """
**Mondatrészek**: alany (ki? mi?), állítmány (mit csinál? milyen? mi?), tárgy (kit? mit?), határozók (hol? mikor? hogyan? miért? …), jelzők (milyen? hány? kinek a …?).

| Szószerkezet | Razmerje | Primer |
| hozzárendelő | alany + állítmány | Péter olvas. |
| alárendelő | jelzős, tárgyas, határozós | piros alma, könyvet olvas |
| mellérendelő | kapcsolatos, ellentétes, választó … | kenyér és tej |

**Povedi**: tőmondat (le alany + állítmány), bővített mondat, összetett mondat: **alárendelő** (főmondat + mellékmondat: <em>Tudom, hogy eljössz.</em>) ali **mellérendelő** (kapcsolatos, ellentétes, választó, következtető, magyarázó: <em>Esett, ezért otthon maradtunk.</em>). Po naklonu: kijelentő, kérdő, felkiáltó, óhajtó, felszólító; állító, tagadó, tiltó.""",
         T("Določi vrsto zložene povedi", "Milyen összetett mondat: »Azért tanulok, hogy sikeres legyen az érettségim.«", "»mondatfajta«, »alárendelő vagy mellérendelő«.", "összetett mondat; mellékmondat",
           ("Poišči stavka in veznik.", "Azért tanulok | hogy sikeres legyen …"),
           ("Ali je eden odvisen od drugega?", "Da: drugi pojasnjuje kazalno besedo azért."),
           ("Poimenuj vrsto odvisnika.", "Alárendelő összetett mondat, célhatározói mellékmondat."))),
       D("Besedilo in pravopis", "Szövegkohézió, bekezdés, stílus, helyesírási elvek.", """
**Kohezija**: ponavljanje, sopomenke, zaimki (névmások), vezniki, členki. **Bekezdés** (odstavek) ima eno misel in tételmondat.

## Pravopisna načela (helyesírási elvek)

| Elv | Pomen | Primer |
| kiejtés szerinti | pišemo, kot izgovarjamo | asztal, ír |
| szóelemző | ohranimo obliko besedotvornih delov | barátság (ne baráccság), látja |
| hagyomány szerinti | stari zapisi priimkov | Kossuth, Széchenyi, Dessewffy |
| egyszerűsítő | trije enaki soglasniki se poenostavijo v dva | toll + val → tollal (ne tolllal) |

Še: **betűrend**, szótagolás (deljenje na konci vrstice), kis és nagy kezdőbetű (<em>magyar, Magyarország</em>), egybeírás és különírás (<em>vasút</em> zloženka, <em>vas út</em> = železna pot).""",
         T("Popravi pravopis", "Javítsd a helyesírási hibákat és indokold: »A baráccság fontos, mert együt vagyunk.«", "»javítsd«, »indokold«.", "helyesírás; elv",
           ("Poišči napake.", "baráccság, együt."),
           ("Popravi.", "barátság, együtt."),
           ("Utemelji z načelom.", "szóelemző elv (barát + ság); együtt: hagyományos dvojni t.")))]),

    P(2, "mad_nyelv_tarsadalom", "Jezik, sporazumevanje in zgodovina jezika", "Ember és nyelv, kommunikáció és tömegkommunikáció, nyelvváltozatok, a magyar nyelv története, kétnyelvűség.",
      "Tri teme ustnega jezikovnega dela: ember és nyelv; kommunikáció, tömegkommunikáció; a nyelvek világa, a magyar nyelv története.",
      ["pozna jezik kot znakovni sistem in jezikovne različice,", "pozna prvine sporazumevanja, verbalno in neverbalno komunikacijo ter množične medije,", "pozna uralsko jezikovno družino, obdobja madžarske zgodovine jezika, jezikovne spomenike in položaj madžarščine v Sloveniji."],
      "ustni jezikovni del (10 %) ob neumetnostnem besedilu.",
      ["Madžarščino uvrstiš med indoevropske jezike.", "Narečje enačiš z napačno rabo.", "Pozabiš na položaj madžarščine v Sloveniji (dvojezičnost, ustavna zaščita)."],
      [D("Jezik in sporazumevanje", "Jel, nyelvváltozat, kommunikációs tényezők, tömegkommunikáció.", """
**Nyelvi jel**: povezava oblike in pomena; jezik je **jelrendszer**. **Nyelvváltozatok**: irodalmi nyelv (köznyelv), regionális köznyelv, nyelvjárás (narečje), csoportnyelv (diáknyelv, szleng), szaknyelv.

| Kommunikációs tényező | Pomen |
| adó, vevő | pošiljatelj, prejemnik |
| üzenet, kód, csatorna | sporočilo, jezik, pot |
| beszédhelyzet, valóság | okoliščine, o čem je govor |

**Nem verbális** sredstva: mimika, gesztusi, testtartás, térköz, hanghordozás. **Tömegkommunikáció**: en pošiljatelj, množica prejemnikov, posredno, enosmerno (sajtó, rádió, televízió, internet); vloge: obveščanje, mnenje, zabava, oglaševanje.

**Kétnyelvűség v Prekmurju**: madžarščina je ustavno varovan jezik madžarske narodne skupnosti, dvojezične šole, napisi in uradi; **anyanyelv** (madžarščina) in **környezetnyelv** (slovenščina).""",
         T("Ustno vprašanje o komunikaciji", "Mutasd be a kommunikációs folyamat tényezőit egy példán!", "»kommunikációs tényezők«, »példa«.", "kommunikáció; tényezők",
           ("Izberi primer.", "SMS prijatelju."),
           ("Poimenuj tényezőket na primeru.", "adó: én, vevő: barátom, csatorna: telefon, kód: magyar nyelv."),
           ("Dodaj zvrst in neverbalno.", "Társalgási stílus, hangulatjelek."))),
       D("Zgodovina madžarskega jezika", "Nyelvrokonság, őshaza, nyelvtörténeti korszakok, nyelvemlékek.", """
Madžarščina spada v **ugrofinsko vejo uralske jezikovne družine**; najbližji sorodnika sta **vogulščina (manysi)** in **osti­ščina (hanti)**, dalje finščina in estonščina. Pradomovina (őshaza) je bila ob Uralu.

| Obdobje | Čas | Značilnosti |
| ősmagyar kor | do 896 (honfoglalás) | brez zapisov, izposojenke iz iranskih in turških jezikov |
| ómagyar kor | 896–1526 | prvi spomeniki: Tihanyi alapítólevél (1055), Halotti beszéd (ok. 1195), Ómagyar Mária-siralom (ok. 1300) |
| középmagyar kor | 1526–1772 | tisk, prevod Biblije (Károli, 1590) |
| újmagyar kor | 1772–1920 | nyelvújítás (Kazinczy), nove besede (iroda, tanár …) |
| legújabb kor | od 1920 | madžarščina v več državah, manjšinske skupnosti |""",
         T("Predstavi jezikovni spomenik", "Mutasd be a Halotti beszéd és könyörgés jelentőségét!", "»nyelvemlék«, »jelentőség«.", "nyelvemlék; ómagyar",
           ("Čas in vir.", "ok. 1192–1195, Pray-kódex."),
           ("Vsebina.", "Pogrebni govor: »Látjátok feleim szümtükkel, mik vogymuk.«"),
           ("Pomen.", "Prvo ohranjeno povezano madžarsko besedilo.")))]),

    P(3, "mad_irodalmi_fogalmazas", "Šolski književni spis", "2. feladatlap: irányított in kevésbé irányított irodalmi fogalmazás, 400–600 besed.",
      "V 2. feladatlapu pišeš spis ob poljubnem književnem delu ali odlomku.",
      ["razume merila (szempontok) in jim sledi,", "zgradi spis z uvodom, jedrom in sklepom ter dokaze iz besedila,", "uporablja književne pojme ter piše pravilno in slogovno ustrezno."],
      "2. feladatlap: 400–600 besed, 30 %.",
      ["Samo obnova vsebine.", "Izpustiš eno od meril vodenega spisa.", "Ni citatov ali primerov iz dela."],
      [D("Zgradba spisa", "Bevezetés, tárgyalás, befejezés.", """
| Del | Vsebina |
| bevezetés | avtor, delo, obdobje, tema, napoved |
| tárgyalás | merila po vrsti, vsak v svojem odstavku; trditev + dokaz iz besedila + razlaga |
| befejezés | povzetek, osebno mnenje, aktualnost |

**Irányított** fogalmazás: merila so dana (npr. jellemezd a főszereplőt, mutasd be a konfliktust, értelmezd a címet). **Kevésbé irányított**: dobiš širšo temo, sam izbereš vidike.

> Uporabljaj **jelen idő** za vsebino dela in strokovne pojme: elbeszélő, nézőpont, motívum, jellem, szerkezet, műfaj.""",
         T("Načrtuj vodeni spis", "Mutasd be Timár Mihály vívódását Jókai Az arany ember című regényében a megadott szempontok szerint!", "»szempontok szerint«, »mutasd be«.", "fogalmazás; szempontok",
           ("Preberi merila in jih oštevilči.", "1. kettős élet, 2. Tímea és Noémi, 3. a cím jelentése."),
           ("Za vsako merilo zapiši dokaz iz dela.", "Senki szigete ↔ Komárom."),
           ("Napiši uvod in sklep.", "Romantikus és realista vonások; vívódó hős."))),
       D("Jezik in slog spisa", "Kohézió, idézet, szakszókincs, helyesírás.", """
- citat v narekovajih (<em>„…“</em>) in pojasnilo, kaj dokazuje,
- povezovanje odstavkov: <em>először, ezenkívül, ezzel szemben, végül, összegezve</em>,
- izogibaj se ponavljanju imena: zaimki, opisi (<em>a regény hőse, a költő</em>),
- preveri obseg (400–600 besed) in pravopis (ly/j, dolgi samoglasniki, egybeírás).""",
         T("Vključi citat", "Használj idézetet az érvelésedben!", "»idézz«, »támaszd alá«.", "idézet; érv",
           ("Napoved.", "A költő maga így vall erről:"),
           ("Citat.", "„Szabadság, szerelem! / E kettő kell nekem.“"),
           ("Razlaga.", "Az idézet mutatja Petőfi értékrendjét.")))]),

    P(3, "mad_irodalom_okor_barokk", "Od Biblije do baroka", "Biblija, antika, srednji vek, renesansa, barok in klasicistična drama.",
      "Svetovna in madžarska književnost do 17. stoletja po seznamu kataloga.",
      ["pozna zgradbo in pomen Biblije (Jónás, A tékozló fiú),", "pozna antični ep in tragedijo (Homérosz, Szophoklész),", "predstavi srednji vek (Dante, madžarski spomeniki), renesanso (Boccaccio, Shakespeare, Balassi), barok in Molièra."],
      "ustni izpit in spis 2. feladatlapa.",
      ["Tragedijo zamenjaš z dramo nasploh.", "Pri Balassiju ne omeniš Júlia-pesmi.", "Pozabiš na pravilo treh enot pri klasicizmu."],
      [D("Biblija in antika", "Biblia, Homérosz, Szophoklész.", """
| Delo | Ključni pojmi |
| **Biblija**: Ószövetség (Jónás próféta), Újszövetség (A tékozló fiú) | zgradba (Stara in Nova zaveza), példázat (prilika), evangélium, etično sporočilo: pokorščina, odpuščanje |
| **Homérosz**: Iliász ali Odüsszeia | trójai mondakör, eposz: invokáció, in medias res, állandó jelzők, isteni beavatkozás, hexameter |
| **Szophoklész**: Oidipusz király ali Antigoné | görög színház, thébai mondakör, tragédia, tragikus hős, katarzis, sors in krivda |""",
         T("Razloži prilike", "Értelmezd A tékozló fiú példázatát!", "»példázat«, »értelmezd«.", "példázat; Biblia",
           ("Obnovi na kratko.", "Mlajši sin zapravi dediščino, se vrne, oče ga sprejme."),
           ("Pojasni simbole.", "Oče = Bog, sin = grešnik, starejši brat = samopravičnost."),
           ("Sporočilo.", "Odpuščanje in kesanje."))),
       D("Srednji vek, renesansa in barok", "Dante, nyelvemlékek, Boccaccio, Shakespeare, Balassi, Molière.", """
| Avtor / delo | Ključni pojmi |
| Dante: Isteni színjáték | srednjeveški svetovni nazor, potovanje skozi onostranstvo, alegorija |
| Halotti beszéd, Ómagyar Mária-siralom | začetki madžarske književnosti, nyelvemlékek |
| Boccaccio: Dekameron (A sólyom feláldozása) | novela, okvirna pripoved, »deset dni« |
| Shakespeare: Rómeó és Júlia ali Hamlet | angleški renesančni oder, zgradba drame, humanistične vrednote |
| Balassi Bálint: Hogy Júliára talála … | madžarska renesančna ljubezenska lirika, Balassi-strófa |
| Barok, klasicistična drama | hármas egység (kraj, čas, dejanje) |
| Molière: Tartuffe | komedija, komika, značajska komedija, hinavščina |""",
         T("Predstavi dramski lik", "Jellemezd Tartuffe-öt!", "»jellemezd«, »komikum«.", "jellem; komédia",
           ("Zunanje dejanje.", "Svetohlinec, ki se vtihotapi v Orgonovo hišo."),
           ("Značaj z dokazi.", "Hinavščina: pobožne besede, pohlep po denarju in Elmiri."),
           ("Vloga v komediji.", "Razkrinkanje: jellemkomédia, kritika hinavščine.")))]),

    P(3, "mad_irodalom_felvilagosodas_realizmus", "Od razsvetljenstva do realizma", "Csokonai, Berzsenyi, romantika, Puskin, Kölcsey, Vörösmarty, Petőfi, Arany, Jókai, realizem.",
      "Madžarska književnost reformnega obdobja in romantike ter evropski realizem.",
      ["pozna razsvetljenstvo, klasicizem, sentimentalizem in jezikovno prenovo (Kazinczy),", "predstavi romantiko in reformno obdobje (Kölcsey, Vörösmarty, Petőfi, Arany, Jókai),", "pozna realizem in naturalizem (Stendhal ali Balzac, Gogol, Dosztojevszkij)."],
      "ustni izpit in spis 2. feladatlapa.",
      ["Himnusz in Szózat zamenjaš.", "Arany balade brez pojma ballada (»tragédia dalban elbeszélve«).", "Pri Dosztojevszkiju samo obnova brez eszmeregény."],
      [D("Razsvetljenstvo in romantika", "Csokonai, Berzsenyi, Kölcsey, Vörösmarty, Petőfi, Puskin.", """
| Avtor | Delo | Ključni pojmi |
| Csokonai Vitéz Mihály | A Reményhez | Lilla-versek, rokokó in sentimentalizem |
| Berzsenyi Dániel | A közelítő tél | elégia, minevanje |
| Puskin | Anyegin | verzes regény, »felesleges ember« |
| Kölcsey Ferenc | Himnusz | himnusz, bűn és bűnhődés motívuma |
| Vörösmarty Mihály | Szózat | óda, retorikus szerkezet, nemzethalál-vízió |
| Petőfi Sándor | Szabadság, szerelem; Egy gondolat bánt engemet; Szeptember végén; Az apostol | ars poetica, látomásköltészet, hitvesi líra, elégia |

**Romantika**: čustvo, domišljija, narod, svoboda, nasprotja, byronizem. **Reformkor** (1825–1848): narodni preporod, jezik, Pozsonyi országgyűlés.""",
         T("Primerjaj Himnusz in Szózat", "Hasonlítsd össze Kölcsey Himnuszát és Vörösmarty Szózatát!", "»hasonlítsd össze«.", "Himnusz; Szózat",
           ("Zvrst in nagovor.", "Himnusz: Bogu (ima); Szózat: narodu (óda)."),
           ("Pogled na zgodovino.", "Himnusz: kazen za grehe; Szózat: zvestoba domovini, »nemzethalál« vizija."),
           ("Skupno.", "Narodni pesmi reformnega obdobja, retorična zgradba."))),
       D("Arany, Jókai in realizem", "Ballada, romantikus-realista regény, eszmeregény.", """
| Avtor | Delo | Ključni pojmi |
| Arany János | Toldi estéje; Ágnes asszony ali A walesi bárdok | értékkonfliktus, ballada: sűrítés, kihagyás, párbeszéd, tragikus |
| Jókai Mór | Az arany ember | romantikus és realista jegyek, Timár Mihály vívódó hős |
| Stendhal ali Balzac | Vörös és fekete / Goriot apó | realistični roman, karrier- in eszmeregény |
| Gogol | A köpönyeg | groteszk, »mali človek« |
| Dosztojevszkij | Bűn és bűnhődés | eszmeregény, Raszkolnyikov in »izjemni človek«, kesanje |

**Realizem**: verodostojna podoba družbe, tipični liki v tipičnih okoliščinah, vsevedni pripovedovalec. **Naturalizem**: dednost in okolje določata človeka.""",
         T("Analiziraj balado", "Elemezd Arany János Ágnes asszony című balladáját!", "»ballada«, »elemezd«.", "ballada; Arany",
           ("Zvrstni znaki.", "Sűrítés, kihagyás, refrén (»Oh! irgalmazz, nagy Isten!«)."),
           ("Zgradba.", "Ogrodje: tóparti jelenet, börtön, bíróság, megőrülés."),
           ("Sporočilo.", "Bűn és lelkiismeret, bűnhődés.")))]),

    P(3, "mad_irodalom_20_szazad", "Književnost 20. stoletja", "Mikszáth, Nyugat (Ady, Babits, Kosztolányi, Móricz), Kafka, József Attila, Radnóti, Nagy László, Déry, Örkény, Németh László, Kertész.",
      "Madžarska in svetovna književnost od preloma stoletja do sodobnosti po seznamu kataloga.",
      ["pozna Mikszátha in revijo Nyugat ter njene avtorje,", "predstavi Kafko, Józsefa Attilo in Radnótija,", "pozna avtorje novejše madžarske književnosti (Nagy László, Déry, Örkény ali Németh László, Kertész)."],
      "ustni izpit in spis 2. feladatlapa.",
      ["Pri Adyju ne ločiš Léda- in Csinszka-pesmi.", "Örkényjev groteskni humor razumeš kot komedijo.", "Sorstalanság beremo kot avtobiografijo brez fikcije."],
      [D("Prelom stoletja in Nyugat", "Mikszáth, Ady, Babits, Kosztolányi, Móricz, Kafka.", """
| Avtor | Delo | Ključni pojmi |
| Mikszáth Kálmán | Bede Anna tartozása | anekdotičen pripovedovalec, nova podoba kmeta |
| Ady Endre | A Hortobágy poétája / A magyar Ugaron; Héja-nász az avaron; Őrizem a szemedet | látomásos tájvers, Léda-szerelem, Csinszka-versek, szimbolizmus |
| Babits Mihály | Jónás könyve | biblijska parafraza, odgovornost izobraženca |
| Kosztolányi Dezső | Édes Anna | lélektani regény, elidegenedés, cselédsors |
| Móricz Zsigmond | Tragédia | realizem, naturalizem, lélektaniság |
| Franz Kafka | Az átváltozás | groteszk, elidegenedés, abszurd |

**Nyugat** (1908): revija, ki prenovi madžarsko književnost, odprta evropski moderni.""",
         T("Razloži simbol", "Értelmezd az Ugar szimbólumát Ady versében!", "»szimbólum«, »értelmezd«.", "szimbólum; Ady",
           ("Dobesedni pomen.", "Neobdelana zemlja."),
           ("Preneseni pomen.", "Zaostala, kulturno zapuščena Madžarska."),
           ("Pesnikov odnos.", "Kesernyés kritika in ljubezen do domovine."))),
       D("Od Józsefa Attile do Kertésza", "József Attila, Radnóti, Nagy László, Déry, Örkény, Németh László, Kertész.", """
| Avtor | Delo | Ključni pojmi |
| József Attila | Tiszta szívvel; Talán eltűnök hirtelen… ali Íme, hát megleltem hazámat | motívumi, időszembesítés, létösszegzés |
| Radnóti Miklós | Hetedik ecloga | ekloga, holokavst, delovno taborišče, hexameter |
| Nagy László | Ki viszi át a Szerelmet | ars poetica, prenašanje vrednot |
| Déry Tibor | Szerelem | elbeszélésmód, politični zapor, ljubezen |
| Örkény István / Németh László | Tóték / Iszony | groteszk in abszurd / lélektani regény |
| Kertész Imre | Sorstalanság | holokauszt-irodalom, naivni pripovedovalec, önéletrajziság in fikcija, Nobelova nagrada 2002 |""",
         T("Predstavi pripovedovalca", "Mutasd be az elbeszélő nézőpontját a Sorstalanságban!", "»elbeszélő«, »nézőpont«.", "elbeszélő; Kertész",
           ("Kdo pripoveduje.", "Köves Gyuri, 15-letni deček, prvoosebno."),
           ("Posebnost.", "Naivni, »razumevajoči« pogled, ki taborišče opisuje kot naravno."),
           ("Učinek.", "Bralec sam občuti grozo; ironija, sorstalanság = brez usode.")))]),
]
