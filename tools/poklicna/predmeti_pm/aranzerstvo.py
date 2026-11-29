# Oblikovanje v aranžerstvu kot drugi predmet poklicne mature (aranžerski tehnik), po predmetnem
# izpitnem katalogu in poročilu DPK 2026: pisni izpit 60 % (izpitna pola 1: 4 naloge, 40 točk;
# izpitna pola 2: praktična oblikovalska naloga, 20 točk), ustni izpit 40 %.
from predmeti_pm import P, D, T

PREDMET = dict(
    ime="Oblikovanje v aranžerstvu",
    rod="oblikovanja v aranžerstvu",
    osnova="umetnostna_zgodovina",
    opis="Oblikovanje v aranžerstvu kot drugi predmet poklicne mature za aranžerske tehnike: vizualno komuniciranje (likovne spremenljivke, perspektiva), oblikovalske zakonitosti, zgodovinski slogi ter snovanje aranžiranja in oblikovanja prostora.",
    kartica="Drugi predmet za aranžerske tehnike: likovni jezik, kompozicija, barve, perspektiva, slogi, izložbe in prostor.",
    sklopi={
        1: ("Vizualno komuniciranje", "Likovne spremenljivke, barva, perspektiva in vizualno sporočilo."),
        2: ("Oblikovalske zakonitosti", "Kompozicija, ravnovesje, ritem, kontrast, zlati rez."),
        3: ("Zgodovinski slogi", "Slogi v umetnosti, arhitekturi in oblikovanju."),
        4: ("Snovanje aranžiranja in prostora", "Izložbe, sejemski prostori, prodajni prostor, praktična naloga."),
    },
    meta=[("2", "Izpitni poli"), ("60 %", "Pisno"), ("40 %", "Ustno"), ("2.", "Predmet PM")],
    izpit=[
        "Oblikovanje v aranžerstvu je <strong>drugi predmet</strong> poklicne mature v programu <strong>aranžerski tehnik</strong>. Pisni izpit šteje <strong>60 %</strong>, ustni <strong>40 %</strong>.",
        "<strong>Izpitna pola 1</strong> (40 točk): štiri naloge – vizualno komuniciranje (likovne spremenljivke, perspektiva), oblikovalske zakonitosti, zgodovinski slogi ter snovanje aranžiranja in oblikovanja prostora. <strong>Izpitna pola 2</strong> (20 točk): praktična oblikovalska naloga (skica idejne rešitve aranžmaja ali prostora). Potrebuješ risarski pribor.",
        "<strong>Ustni izpit</strong> (40 %): predstavitev in utemeljitev oblikovalskih rešitev ter vprašanja iz vseh sklopov.",
    ],
    pole_opis="Vadbene pole v zgradbi poklicne mature: izpitna pola 1 s štirimi nalogami (40 točk) in izpitna pola 2 s praktično oblikovalsko nalogo (20 točk).",
    katalog=("Predmetni izpitni katalog za poklicno maturo, oblikovanje v aranžerstvu", "https://www.ric.si/poklicna-matura/predmeti/drugi-predmet/"),
    dodatek=" Za izpitno polo 2 potrebuješ risarski in barvni pribor.",
)

POGLAVJA = [
    P(1, "ara_likovne_spremenljivke", "Likovne spremenljivke in barva", "Točka, linija, ploskev, prostor, tekstura, barvni krog, kontrasti, psihologija barv.",
      "Likovni jezik je orodje, s katerim aranžer gradi vizualno sporočilo.",
      ["pozna likovne prvine (točka, linija, ploskev, telo, tekstura, svetlo-temno, barva) in njihove spremenljivke,", "pozna barvni krog, mešanje barv in sedem barvnih kontrastov,", "uporablja psihološki in simbolni pomen barv v aranžmaju."],
      "izpitna pola 1 in ustni izpit.",
      ["Komplementarni kontrast zamenjaš s kontrastom svetlo-temno.", "Barve izbereš brez ciljne skupine in sporočila.", "Teksturo prezreš v izložbi (materiali)."],
      [D("Likovne prvine", "Spremenljivke oblike.", """
| Prvina | Spremenljivke | Učinek |
| točka | velikost, gostota, razporeditev | poudarek, ritem |
| linija | smer, debelina, oblika (ravna, krivulja) | vodoravna miruje, navpična dviguje, poševna dinamika |
| ploskev | oblika, velikost, lega | geometrijske stabilne, organske žive |
| telo, prostor | volumen, globina | |
| tekstura | gladka, groba, sijajna | otip, kakovost blaga |
| svetlo-temno | tonska lestvica | plastičnost, globina |""",
         T("Izberi linijo", "Kakšne linije uporabiš v izložbi športne opreme in zakaj?", "»likovne prvine«, »učinek«.", "linija",
           ("Sporočilo.", "Gibanje, energija."),
           ("Linije.", "Poševne, diagonalne, dinamične krivulje."),
           ("Izvedba.", "Diagonalno postavljeni trakovi, lutke v gibanju."))),
       D("Barva", "Barvni krog in kontrasti.", """
Primarne (rumena, rdeča, modra), sekundarne, terciarne; tople in hladne; svetlost, nasičenost.

## Sedem barvnih kontrastov (Itten)

- kontrast barve same po sebi (čiste barve),
- svetlo-temno,
- toplo-hladno,
- **komplementarni** (nasprotni na krogu: rdeča–zelena, modra–oranžna, rumena–vijolična),
- simultani,
- kvalitativni (čisto proti zamolklo),
- kvantitativni (razmerje površin).

Psihologija: rdeča energija in razprodaja, modra zaupanje, zelena narava, črna elegantnost, bela čistost.""",
         T("Barvna shema izložbe", "Zasnuj barvno shemo za zimsko izložbo luksuznih ur.", "»barvna shema«.", "barvni kontrasti",
           ("Sporočilo.", "Elegantno, dragoceno, zimsko."),
           ("Barve.", "Hladna modro-bela z zlatimi poudarki."),
           ("Kontrast.", "Toplo-hladno in kvantitativni (malo zlate na veliki modri).")))]),

    P(1, "ara_perspektiva", "Perspektiva in prostorsko prikazovanje", "Paralelna projekcija, aksonometrija, enobežiščna in dvobežiščna perspektiva, skiciranje izložbe in prostora.",
      "Z risbo v perspektivi naročniku prikažemo idejo izložbe ali prostora.",
      ["loči paralelne projekcije (tloris, naris, aksonometrija) in perspektivo,", "nariše predmet in prostor v eno- in dvobežiščni perspektivi,", "skicira idejno rešitev izložbe s pravilnimi razmerji."],
      "izpitna pola 1 in praktična naloga pole 2.",
      ["Horizont ni na višini oči.", "Navpične črte zbegajo v bežišče (v eno- in dvobežiščni ostanejo navpične).", "Razmerja predmetov v izložbi niso realna."],
      [D("Vrste prikazovanja", "Projekcije in perspektiva.", """
| Način | Lastnost | Uporaba |
| tloris, naris, stranski ris | prave mere | delavniški načrt izložbe |
| aksonometrija (izometrija) | vzporednice ostanejo vzporedne | prikaz pohištva, stojnic |
| enobežiščna perspektiva | eno bežišče na horizontu, pogled frontalno | izložba, hodnik |
| dvobežiščna perspektiva | dve bežišči, pogled na vogal | vogalna izložba, sejemski prostor |

**Horizont** = višina oči opazovalca; predmeti nad njim kažejo spodnjo ploskev, pod njim zgornjo.""",
         T("Nariši izložbo", "Nariši okvir izložbe v enobežiščni perspektivi.", "»enobežiščna perspektiva«.", "perspektiva",
           ("Okvir.", "Nariši sprednjo ploskev (steklo) v pravi obliki."),
           ("Horizont in bežišče.", "Na višini oči, bežišče v sredini."),
           ("Globina.", "Vogale poveži z bežiščem, določi zadnjo steno.")))
       , D("Skica idejne rešitve", "Od ideje do predstavitve.", """
- določi **mere** in merilo (npr. izložba 3 × 2,5 × 1,5 m, merilo 1 : 20),
- tloris s postavitvijo elementov,
- perspektivna skica z osvetlitvijo in barvami,
- legenda materialov in opis ideje,
- čista, berljiva risba, smiselne proporce (človeška figura kot merilo).""",
         T("Predstavi idejo", "Kako predstaviš idejo izložbe naročniku?", "»predstavitev«.", "skica",
           ("Tloris.", "Postavitev in mere."),
           ("Perspektiva.", "Pogled kupca z ulice."),
           ("Opis.", "Tema, barve, materiali, osvetlitev, stroški.")))]),

    P(2, "ara_kompozicija", "Oblikovalske zakonitosti", "Kompozicija, ravnovesje, simetrija, ritem, poudarek, kontrast, proporci, zlati rez, gestalt načela.",
      "Zakonitosti, ki naredijo aranžma urejen, privlačen in razumljiv.",
      ["pozna vrste kompozicij (simetrična, asimetrična, trikotna, diagonalna, ritmična),", "uporablja ravnovesje, ritem, poudarek, kontrast in proporce,", "izračuna in uporabi zlati rez ter pozna gestalt načela zaznavanja."],
      "izpitna pola 1 in praktična naloga.",
      ["Poudarek postaviš točno v središče brez razloga.", "Vse elemente enake velikosti (monotonija).", "Zlati rez računaš 1 : 2."],
      [D("Kompozicija", "Ravnovesje, ritem, poudarek.", """
| Kompozicija | Učinek | Primer v izložbi |
| simetrična | mir, red, formalnost | izdelek v sredini, enako ob straneh |
| asimetrična | napetost, sodobnost | ravnovesje različnih mas |
| trikotna (piramidna) | stabilnost, vrh je poudarek | izdelki na podstavkih različnih višin |
| diagonalna | gibanje | trak, stopničasta postavitev |
| ritmična | ponavljanje | vrsta lutk, ponavljanje motivov |

**Poudarek** (dominanta) pritegne pogled; ostali elementi so podrejeni. **Kontrast** (velikost, barva, tekstura) ustvari zanimivost; **belina** (prazen prostor) da elementom prostor.""",
         T("Izberi kompozicijo", "Izložba z eno novo torbico kot glavnim izdelkom. Kompozicija?", "»kompozicija«.", "kompozicija",
           ("Cilj.", "Poudariti en izdelek."),
           ("Kompozicija.", "Trikotna ali asimetrična z dominanto v zlatem rezu."),
           ("Podpora.", "Usmerjena luč, nevtralno ozadje, dekor podrejen.")))
       , D("Proporci in zlati rez", "Razmerja, gestalt.", """
> **Zlati rez:** a : b = (a + b) : a ≈ 1,618; daljši del ≈ 0,618 celote, krajši ≈ 0,382.

Uporaba: postavitev poudarka, razmerje stranic panojev, višina polic. Poenostavitev: **pravilo tretjin**.

Gestalt načela: bližina (bližnji elementi so skupina), podobnost, zaprtost, kontinuiteta, figura–ozadje.""",
         T("Postavi poudarek v zlati rez", "Izložba je široka 3 m. Kje postaviš glavni izdelek?", "»zlati rez«.", "zlati rez",
           ("Daljši del.", "3 · 0,618 = 1,85 m."),
           ("Krajši del.", "3 − 1,85 = 1,15 m."),
           ("Postavitev.", "1,15 m od levega ali desnega roba.")))]),

    P(3, "ara_slogi_zgodnji", "Zgodovinski slogi do baroka", "Antika, romanika, gotika, renesansa, barok in rokoko: arhitektura, ornament, pohištvo.",
      "Slogi so vir navdiha za tematske izložbe in prostore.",
      ["prepozna značilnosti antične, romanske, gotske, renesančne, baročne in rokokojske umetnosti,", "pozna značilne ornamente, oblike in materiale,", "uporabi slogovne prvine v sodobnem aranžmaju."],
      "izpitna pola 1 in ustni izpit.",
      ["Gotiko zamenjaš z romaniko (šilasti proti polkrožnim lokom).", "Rokoko opišeš kot monumentalen.", "Slog zgolj našteješ brez uporabe v aranžmaju."],
      [D("Od antike do gotike", "Značilnosti slogov.", """
| Slog | Značilnosti | Ornament, prvine |
| antika (Grčija, Rim) | harmonija, simetrija, stebri (dorski, jonski, korintski), rimski obok | meander, akantov list, palmeta |
| romanika (11.–12. st.) | masivni zidovi, polkrožni lok, majhna okna | geometrijski, živalski motivi |
| gotika (12.–15. st.) | šilasti lok, rebrasti obok, velika okna z vitraži, vertikalnost | krabe, rozete, krogovičje |""",
         T("Prepoznaj slog", "Stavba ima šilaste loke, rozeto in barvna okna. Slog?", "»prepoznaj slog«.", "gotika",
           ("Poišči značilnosti.", "Šilasti lok, rozeta, vitraži."),
           ("Slog.", "Gotika."),
           ("Uporaba.", "Vitražni motivi v velikonočni izložbi.")))
       , D("Renesansa, barok, rokoko", "Novi vek.", """
| Slog | Značilnosti | Ornament, prvine |
| renesansa (15.–16. st.) | antični red, perspektiva, mera, simetrija | groteske, festoni, pilastri |
| barok (17. st.) | razgibanost, dramatičnost, svetloba, bogastvo, iluzija | volute, školjke, zlato |
| rokoko (18. st.) | lahkotnost, asimetrija, pastelne barve, intimni prostori | rocaille (školjkast ornament), cvetlice |""",
         T("Baročna izložba", "Kako bi s prvinami baroka oblikoval izložbo za praznični nakit?", "»slog v izložbi«.", "barok",
           ("Prvine.", "Zlato, žameten temno rdeč, volute."),
           ("Kompozicija.", "Dramatična, diagonalna, s kontrastom svetlobe."),
           ("Osvetlitev.", "Usmerjene luči, odsevi na nakitu.")))]),

    P(3, "ara_slogi_moderni", "Slogi 19. in 20. stoletja", "Klasicizem, bidermajer, historizem, secesija, art deco, Bauhaus, modernizem, pop art, postmodernizem, Plečnik.",
      "Moderni slogi so najpogostejši navdih v sodobnem oblikovanju.",
      ["prepozna značilnosti klasicizma, bidermajerja, historizma in secesije,", "pozna art deco, Bauhaus, modernizem, pop art in postmodernizem,", "pozna slovensko oblikovanje (Plečnik, Ravnikar) in uporabi slog v aranžmaju."],
      "izpitna pola 1 in ustni izpit.",
      ["Secesijo zamenjaš z art decojem (organske linije proti geometriji).", "Bauhaus opišeš kot okrasen.", "Plečnika umestiš v baroko."],
      [D("Od klasicizma do secesije", "19. stoletje in prelom.", """
| Slog | Značilnosti |
| klasicizem | vrnitev k antiki, strogost, simetrija |
| bidermajer | meščansko udobje, preprosto pohištvo, svetel les |
| historizem | posnemanje starih slogov (neogotika, neorenesansa) |
| **secesija** (art nouveau, ok. 1900) | organske, valovite linije, rastlinski motivi, ženski liki, steklo in kovina; Ljubljana: Urbanc, Miklošičeva ulica |""",
         T("Prepoznaj secesijo", "Po čem prepoznaš secesijsko fasado?", "»secesija«.", "secesija",
           ("Linije.", "Valovite, organske."),
           ("Motivi.", "Rastline, cvetovi, ženski obrazi."),
           ("Primer.", "Urbanova hiša v Ljubljani.")))
       , D("20. stoletje", "Art deco, Bauhaus, modernizem, pop art.", """
| Slog | Značilnosti |
| art deco (1920–1930) | geometrija, simetrija, razkošni materiali, zlato in črna, cikcak |
| Bauhaus (1919–1933) | »oblika sledi funkciji«, preprostost, osnovne barve in oblike, industrijska izdelava |
| modernizem | čiste linije, beton, steklo, odprti prostori |
| pop art (1960) | potrošniška kultura, žive barve, strip, ponavljanje (Warhol) |
| postmodernizem | citati, igrivost, mešanje slogov |

**Jože Plečnik**: Ljubljana (Tromostovje, NUK, tržnice, Žale), predelava antičnih prvin na svojstven način (UNESCO).""",
         T("Pop art izložba", "Zasnuj poletno izložbo sladoleda v slogu pop arta.", "»slog v izložbi«.", "pop art",
           ("Barve.", "Žive, kontrastne (rumena, roza, turkizna)."),
           ("Motivi.", "Ponavljanje kornetov, stripovski oblački."),
           ("Kompozicija.", "Ritmična mreža, ploski barvni panoji.")))]),

    P(4, "ara_izlozbe_prostor", "Snovanje aranžiranja in oblikovanja prostora", "Vrste izložb, postopek snovanja, osvetlitev, materiali, prodajni prostor, sejemski prostor, praktična naloga.",
      "Od naročila do izvedbe izložbe ali prostora.",
      ["pozna vrste izložb in prodajnih prostorov ter vizualni merchandising,", "izvede postopek snovanja: analiza, ideja, skica, materiali, osvetlitev, izvedba,", "zasnuje sejemski razstavni prostor in pripravi praktično rešitev za izpitno polo 2."],
      "izpitni poli 1 in 2 ter ustni izpit.",
      ["Izložba brez jasne teme in poudarka.", "Osvetlitev, ki bliješči mimoidoče.", "Prodajni prostor brez upoštevanja poti kupca."],
      [D("Izložbe", "Vrste, postopek, osvetlitev.", """
Vrste izložb: odprta (pogled v trgovino), zaprta, vogalna, otok, vitrina; po vsebini: tematska, sezonska, razprodajna, prestižna (en izdelek), informativna.

## Postopek snovanja

- naročilo in analiza (izdelki, ciljna skupina, celostna podoba, proračun),
- tema in ideja,
- skice (tloris, perspektiva), izbor barv in materialov,
- osvetlitev: splošna, **usmerjena** (poudarek), dekorativna; barvna temperatura (topla 2700–3000 K, nevtralna 4000 K),
- izvedba, varnost (stabilnost, požar), vzdrževanje.""",
         T("Zasnuj sezonsko izložbo", "Zasnuj jesensko izložbo za trgovino s čevlji.", "»zasnuj izložbo«.", "izložba",
           ("Tema in barve.", "Jesen: oker, oranžna, rjava; listje, leseni zaboji."),
           ("Kompozicija.", "Trikotna, poudarek na novih škornjih v zlatem rezu."),
           ("Osvetlitev.", "Topla 3000 K, usmerjena na izdelke.")))
       , D("Prodajni in sejemski prostor", "Merchandising, sejmi.", """
**Prodajni prostor**: cone (vstopna, vroče in hladne cone), pot kupca (večinoma v desno, proti urnemu kazalcu), višina oči (najbolj prodajno), skupine izdelkov, ponovljivost, čistoča.

**Sejemski prostor**: tipi stojnic (vrstna, vogalna, čelna, otok), celostna podoba podjetja, odprtost in dostopnost, prostor za pogovor, skladišče, osvetlitev, informacijske table. Načrt v merilu s tlorisom in perspektivo.""",
         T("Zasnuj stojnico", "Za lokalno pekarno zasnuj vogalno sejemsko stojnico 3 × 3 m.", "»sejemski prostor«.", "sejem",
           ("Tloris.", "Dve odprti strani, pult na vogalu, zadaj skladišče."),
           ("Celostna podoba.", "Logo na hrbtni steni, barve pekarne."),
           ("Doživetje.", "Degustacija, vonj kruha, topla osvetlitev.")))]),
]
