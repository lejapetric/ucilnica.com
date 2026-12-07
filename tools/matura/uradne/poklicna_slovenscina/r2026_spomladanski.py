# Slovenščina, poklicna matura, spomladanski rok 2026 (P261-A101-1-1, P261-A101-1-2). Naloge RIC, rešitve po navodilih za
# ocenjevanje P261-A101-1-3; razlage in načrti interpretacij so naši.
LETO, ROK, DATUM = 2026, "spomladanski", "petek, 29. maj 2026"
_R = "https://www.ric.si/mma/"
RIC = {1: _R + "P261-A101-1-1.pdf/2026100609045749/?m=1791270297", 2: _R + "P261-A101-1-2.pdf/2026100609045761/?m=1791270297",
       "ocenjevanje": _R + "P261-A101-1-3.pdf/2026100609045718/?m=1791270297"}

PRILOGA = ("Neolitske risbe iz Bestažovce – slovenski jamski biser",
           "Eva Horvat, 30. januar 2023",
           "Prirejeno po spletnem portalu STAznanost (znanost.sta.si)",
           "Poljudnoznanstveni članek o najmanj 7000 let starih jamskih risbah v jami Bestažovca pri Sežani: kaj so našli, kdo jih je "
           "odkril leta 2009, zakaj je jama zaprta, kako so risbe datirali, čemu je jama morda služila in kje so še podobne risbe. "
           "Trije odstavki imajo mednaslove (Za javnost zaprta jama, 7000 let stare risbe, »Rdeče črte« tudi v drugih jamah).")

POLA1 = [
    N(["razclemba", "sporazumevanje"],
      "Določite okoliščine, v katerih je nastalo izhodiščno besedilo. Dopolnite preglednico.",
      [P(None, tabela(["Okoliščina", "Podatek"], [["", "Eva Horvat"], ["Naslovnik", ""], ["", "30. januar 2023"], ["Mesto objave", ""]])),
       P(2, "", [("Eva Horvat → sporočevalka (tvorka, avtorica)", ""),
                 ("naslovnik → bralci portala STAznanost (tisti, ki jih zanima zgodovina)", ""),
                 ("30. januar 2023 → čas (datum) objave", ""),
                 ("mesto objave → spletni portal STAznanost (znanost.sta.si)", ""),
                 ("!sporočevalka; bralci portala STAznanost; čas objave; STAznanost", "4 pravilne rešitve 2 točki, 3 ali 2 pravilni 1 točka.")])]),
    N(["publicisticna", "strokovna"],
      "V katero besedilno vrsto spada izhodiščno besedilo?\n\nIzhodiščno besedilo je\nA ocena.\nB reportaža.\nC poljudnoznanstveni članek.\n"
      "Č komentar.\nD publicistično poročilo.\nE predstavitev kraja.",
      [P(1, "", [("!C", "Strokovno temo (arheologija, datiranje) razloži razumljivo širšemu krogu bralcev, objavljeno je na portalu o znanosti.")])]),
    N(["razclemba", "publicisticna"],
      "Rešite nalogo o naslovu izhodiščnega besedila.",
      [P(2, "V povedi/povedih razložite, zakaj so neolitske risbe iz Bestažovce v naslovu poimenovane //slovenski jamski biser//.",
         [("!Tako so poimenovane, ker so prazgodovinske jamske risbe pri nas zelo redke in zato izjemno dragocene.",
           "Biser = nekaj redkega in dragocenega; v zadnjem odstavku piše, da so take najdbe v tem prostoru prava redkost. 1 za pomen, 1 za jezik.")]),
       P(1, "Katero vlogo ima naslov? Obkrožite dve ustrezni črki.\n\nNaslov izhodiščnega besedila\nA napove temo besedila.\nB opredeli "
            "besedilno vrsto.\nC pritegne naslovnikovo pozornost.\nČ povzame celotno besedilo.",
         [("!A, C", "Naslov pove, o čem bo govor (risbe iz Bestažovce), metafora »biser« pa pritegne bralca. Točka le za obe pravilni.")]),
       ]),
    N(["razclemba", "povezanost"],
      "V izhodiščnem besedilu so nekateri odstavki naslovljeni. Napišite možne mednaslove še za preostale.",
      [P(None, tabela(["Odstavek", "Mednaslov"], [["2. odstavek (Na stenah jame …)", ""], ["3. odstavek (Risbe so odkrili …)", ""],
                                                 ["6. odstavek (V neolitiku so ljudje …)", ""]])),
       P(2, "", [("2. odstavek → npr. Prazgodovinske risbe v jami / Pike, črte, simboli in figure", "Odstavek opiše, kaj je narisano."),
                 ("3. odstavek → npr. Odkritje jamskih risb / Kdaj so risbe odkrili?", "Odstavek pove, kdo in kdaj je risbe odkril."),
                 ("6. odstavek → npr. Najstarejše svetišče pri nas? / Jama kot zatočišče in svetišče", "Odstavek razlaga namen jame."),
                 ("!npr. Prazgodovinske risbe v jami; Odkritje jamskih risb; Najstarejše svetišče pri nas?",
                  "Mednaslov mora biti pravopisno pravilen. 3 pravilni 2 točki, 2 pravilna 1 točka.")])]),
    N(["razclemba"],
      "Katere podatke o jami Bestažovca izvemo iz izhodiščnega besedila? Obkrožite črke pred štirimi pravilnimi rešitvami.\n\n"
      "Iz besedila izvemo,\nA kje se jama nahaja.\nB kako velika je.\nC kdaj so jo sodobni jamarji začeli raziskovati.\nČ kdo je odkril "
      "risbe na stenah jame.\nD s čim so risbe narisane.\nE kaj bestažovske risbe pomenijo.\nF kje si lahko ogledamo arheološke predmete iz Bestažovce.",
      [P(2, "", [("!A, Č, D, F", "Pri Sežani; Mihevc in Volk; z rdečo okro in ogljem; v muzeju v Postojni. Pomen risb ostaja skrivnost (E). "
                                 "4 pravilne 2 točki, 3 ali 2 pravilne 1 točka; več kot štiri obkrožene 0 točk.")])]),
    N(["razclemba"],
      "Obkrožite DA, če je trditev v skladu z izhodiščnim besedilom, oziroma NE, če ni.\n\n"
      "– Jamske risbe iz Bestažovce so prva prazgodovinska najdba v Sloveniji. DA / NE\n"
      "– Najznamenitejši predmet iz Bestažovce je neandertalčeva piščal. DA / NE\n"
      "– Danes je Bestažovca dostopna samo strokovnjakom. DA / NE\n"
      "– V jami Bestažovca so odkrili tudi prazgodovinsko orodje. DA / NE\n"
      "– Poustvarjene risbe iz Bestažovce si lahko ogledamo v muzeju. DA / NE\n"
      "– Bestažovca je uvrščena na Unescov seznam svetovne kulturne dediščine. DA / NE",
      [P(3, "", [("NE", "So prve prazgodovinske jamske risbe, ne prva prazgodovinska najdba (piščal, kolo)."),
                 ("NE", "Piščal je iz Divjih bab."),
                 ("DA", "Obisk je mogoč le za znanstveno raziskovanje."),
                 ("DA", "Kamnita sekira iz žada, orodje iz roženca."),
                 ("DA", "V Postojni je reprodukcija dela risb."),
                 ("NE", "Na Unescovem seznamu so le nekatere druge jamske risbe v svetu."),
                 ("!NE, NE, DA, DA, DA, NE", "6 pravilnih 3 točke, 5 ali 4 pravilne 2 točki, 3 ali 2 pravilni 1 točka.")])]),
    N(["razclemba"],
      "V smiselno povezanih povedih napišite, kako so dokazali, da so risbe iz Bestažovce stare več tisoč let, čemu so bile verjetno "
      "namenjene in zakaj so se lahko tako dolgo ohranile.",
      [P(4, "", [("Dokaz starosti: radiokarbonska datacija oglja je pokazala, da je bil ta del jame dostopen le do pred okoli 7000 leti.", ""),
                 ("Namen: jama je bila verjetno svetišče, prostor za obrede (oglje, ostanki bakel, venec trave okoli stalagmita).", ""),
                 ("Ohranitev: grušč je zaprl vhod, zato je bila klima v jami stabilnejša.", ""),
                 ("!Risbe so stare najmanj 7000 let, kar so dokazali z radiokarbonsko datacijo oglja, saj ta del jame pozneje ni bil več "
                  "dostopen. Strokovnjaki domnevajo, da je bila jama svetišče. Ohranile so se, ker je grušč zaprl vhod in je bila klima "
                  "v jami stabilnejša.",
                  "Po 1 točka za dokaz, namen in razlog ohranitve, 1 za jezik (le, če sta za vsebino vsaj 2 točki).")])]),
    N(["razclemba"],
      "Zakaj je jama Bestažovca danes zaprta za javnost? Navedite dva različna razloga.",
      [P(2, "", [("!da bi zaščitili risbe; obisk je dovoljen le za znanstveno raziskovanje (jama je tudi težko dostopna)",
                  "Oba razloga sta v odstavku Za javnost zaprta jama. 1 točka za vsakega.")])]),
    N(["razclemba"],
      "Ali se vam zdi prav, da je tako pomembna dediščina javnosti nedostopna? Svoje mnenje utemeljite v povedi/povedih.",
      [P(2, "", [("!Npr. Prav se mi zdi, da je jama zaprta, saj so tako stare risbe neprecenljive in bi jih obiskovalci lahko uničili; "
                  "repliko si lahko ogledamo v postojnskem muzeju.",
                  "Sprejemljivo je tudi nasprotno mnenje (npr. risbe bi zaščitili in jamo odprli za vse), če je utemeljeno. 1 za pomen, 1 za jezik.")])]),
    N(["slovarji", "pomen"],
      "Preberite slovarski sestavek iz SSKJ2 in rešite nalogo.",
      [P(None, "", slika=slovar(
          "**popŕh** -a m (ȓ)\n1. knjiž. tanka, rahla plast česa sipkega, zlasti snega: //sonce je stopilo poprh; poprh na skalah / snežni "
          "poprh / z oslabljenim pomenom poprh slane;// pren. //poprh liričnosti v drami//\n2. agr. tanka voščena prevleka na listju in "
          "sadežih: //poprh na slivah; listi z modrim poprhom//\n3. glagolnik od poprhati: //poprh z razpršilom//")),
       P(1, "V katerem slovarskem pomenu je beseda //poprh// uporabljena v 2. odstavku izhodiščnega besedila (//pod plastjo kalcitnega "
            "poprha//)? S številko pomenske razlage dopolnite poved.\n\nBeseda //poprh// je v besedilu uporabljena v …… pomenu.",
         [("!1. (prvem)", "Tanka plast nečesa – tu kalcita na steni.")]),
       P(2, "Obkrožite DA, če trditev drži, oziroma NE, če ne drži.\n\n– Beseda //poprh// je glagol. DA / NE\n– V besedi //poprh// sta dva "
            "samoglasnika. DA / NE\n– Beseda //poprh// je večpomenka. DA / NE\n– V slovarskem sestavku je terminološko gnezdo. DA / NE",
         [("!NE, DA, DA, NE", "Oznaka m = samostalnik moškega spola; o in zlogotvorni r (popŕh); ima tri pomene; terminološkega gnezda (♦) ni. "
                              "4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")]),
       P(1, "Izpišite podatek, ki kaže, da se beseda //poprh// lahko uporablja kot strokovni izraz.",
         [("!agr.", "Kvalifikator agr. (agronomija) pri 2. pomenu označuje strokovni izraz.")]),
       ]),
    N(["pomen", "naglas"],
      "Preberite izpisano poved in rešite nalogo.\n\n//Obe najdbi sta se v vedenje slovenske javnosti že dodobra zasidrali.//",
      [P(2, "Kaj pomeni, da sta se najdbi v vedenje slovenske javnosti že dodobra zasidrali? Odgovorite v povedi/povedih.",
         [("!To pomeni, da sta ti dve najdbi v slovenski javnosti zelo dobro poznani.", "Zasidrati se = trdno se ustaliti. 1 za pomen, 1 za jezik.")]),
       P(1, "V besedi iz izpisane povedi obkrožite naglašeni samoglasnik: //vedenje//.",
         [("!vedénje (drugi e)", "Vedénje = znanje, védenje o čem.")]),
       P(2, "Besedi //vedenje// spremenite naglasno mesto in novo besedo uporabite v smiselni povedi.",
         [("!vêdenje: Tvoje vedenje v šoli je nesprejemljivo.", "Vêdenje = obnašanje. 1 za pomen, 1 za jezik.")]),
       ]),
    N(["besedotvorje"],
      "Podčrtanima besedama pripišite besedi iz iste besedne družine, ki sta zapisani v drugi povedi.\n\n//Gre za prve prazgodovinske jamske "
      "__risbe__, __najdene__ v Sloveniji. Doslej so našli 32 znakov, narisanih z rdečo okro, na stropu pa še 28 z ogljem narejenih pik in nekaj črt.//",
      [P(2, "", [("!risbe – narisanih; najdene – (so) našli", "Ista besedna družina = isti koren (ris-, najd-/naš-). 1 + 1 točka.")])]),
    N(["prevzete", "slovarji"],
      "Rešite nalogo o prevzetih besedah.",
      [P(2, "Prevzete besede iz izhodiščnega besedila povežite z njihovim pomenom.\n\n"
            "…… figura\n…… ritual\n…… datacija\n…… stalagmit\n\n1 čas, doba\n2 obred, bogoslužje\n3 stoječi kapnik\n"
            "4 časovna določitev pojava, nastanka\n5 običaj, pravilo\n6 lik, kip, podoba",
         [("!figura 6; ritual 2; datacija 4; stalagmit 3", "4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")]),
       P(1, "V katerem jezikovnem priročniku najdemo podatek o tem, ali je beseda domača ali prevzeta?",
         [("!V (Slovenskem) etimološkem slovarju.", "Etimologija = izvor besed.")]),
       P(2, "Poleg navedenih je v izhodiščnem besedilu še več prevzetih besed. Ali se vam zdi njihova uporaba v tovrstnih besedilih primerna? "
            "Svoje mnenje utemeljite v povedi/povedih.",
         [("!Npr. Raba prevzetih besed se mi zdi primerna, saj je besedilo poljudnoznanstveni članek, za katerega so strokovni izrazi značilni.",
           "Sprejemljivo je tudi nasprotno mnenje (bralcem bi jih morali razložiti). 1 za pomen, 1 za jezik.")]),
       ]),
    N(["pridevnik", "zacetnica"],
      "Iz besed v oklepajih tvorite pridevnike in z njimi dopolnite besedilo.\n\n//Že v prejšnjem stoletju so …… (Sežana) jamarji redno "
      "obiskovali …… (Kras) jamo Bestažovca, a stenskih poslikav niso opazili. Po …… (Mihevc) odkritju prazgodovinskih risb so jamo zaprli, "
      "lahko pa si v …… (Postojna) muzeju ogledamo njihovo reprodukcijo.//",
      [P(2, "", [("!sežanski; kraško; Mihevčevem; postojnskem",
                  "Vrstni pridevniki iz zemljepisnih imen (-ski) se pišejo z malo, svojilni pridevnik iz osebnega imena (-ev) z veliko. "
                  "Pazi na sklon: kraško jamo (tožilnik), Mihevčevem odkritju, postojnskem muzeju (mestnik). Samo pravopisno pravilne rešitve; "
                  "4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")])]),
    N(["stavcni_cleni", "glagol"],
      "Preberite izpisani povedi in rešite nalogo.\n\n//Naši davni predniki so __v neolitiku__ __v jamo__ prihajali __iz Perkove pečine__.//\n"
      "//Ko je grušč zaprl prehod med njima, je morebitnim obiskovalcem preprečil dostop do Bestažovce.//",
      [P(2, "Vprašajte se po podčrtanih delih prve povedi. Z vprašalnicami dopolnite povedi.\n\n…… so prihajali? V neolitiku.\n"
            "…… so prihajali? V jamo.\n…… so prihajali? Iz Perkove pečine.",
         [("!Kdaj; Kam; Od kod", "3 pravilne 2 točki, 2 pravilni 1 točka.")]),
       P(1, "Katero stavčnočlensko vlogo opravljajo podčrtani deli povedi?\n\nA povedki.\nB osebki.\nC predmeti.\nČ prislovna določila.",
         [("!Č", "Kdaj, kam, od kod so vprašanja za prislovna določila časa in kraja.")]),
       P(2, "Glagoloma iz izpisanih povedi (//so prihajali//, //je zaprl//) določite glagolski vid in jima pripišite vidski par.",
         [("!so prihajali: nedovršni – so prišli; je zaprl: dovršni – je zapiral",
           "Vidski par je lahko tudi v drugi obliki (priti, zapirati). 4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")]),
       ]),
    N(["nepregibne"],
      "Povedi dopolnite z ustreznimi predlogi.\n\n//Neandertalčevo piščal so našli …… Divjih babah, leseno kolo z ostjo pa …… Ljubljanskem barju. "
      "Dragocene predmete iz Bestažovce so prenesli …… rova v muzej, jamske risbe pa si lahko predstavljamo le …… pomočjo fotografij.//",
      [P(2, "", [("!v; na; iz; s", "V Divjih babah (jama), na barju (površina), iz rova, s pomočjo (pred p pišemo s). "
                                   "4 pravilne 2 točki, 3 ali 2 pravilne 1 točka.")])]),
    N(["besedotvorje"],
      "Navedenim tvorjenkam določite vrsto.",
      [P(None, tabela(["Tvorjenka", "Vrsta tvorjenke"], [["prazgodovina", ""], ["skrivnost", ""], ["krasoslovec", ""]])),
       P(2, "", [("prazgodovina → sestavljenka", "Predpona pra- + zgodovina."),
                 ("skrivnost → izpeljanka", "skriven + -ost."),
                 ("krasoslovec → zloženka", "Dve korenski osnovi (kras + slov-) z medpono -o-."),
                 ("!sestavljenka; izpeljanka; zloženka", "3 pravilne 2 točki, 2 pravilni 1 točka.")])]),
    N(["odprta", "uradna"],
      "Napišite javno vabilo.\n\nPredstavljajte si, da ste dijak/dijakinja Šolskega centra Srečka Kosovela Sežana. V okviru projektnega tedna "
      "boste s člani zgodovinskega krožka pripravili razstavo o arheoloških najdbah na Krasu. Na otvoritev razstave povabite dijake šole in "
      "okoliške prebivalce. Pri pisanju javnega vabila si pomagajte z izhodiščnim besedilom, manjkajoče podatke si izmislite in besedilo "
      "ustrezno oblikujte.",
      [P(12, "", ["## Ustreznost besedilni vrsti (3 točke)",
                  ("Izrek vabila / naslov besedilne vrste (npr. Vabimo vas …, Vljudno vabljeni).", "1 točka."),
                  ("Sporočevalec: Šolski center Srečka Kosovela Sežana (zgodovinski krožek).", "1 točka."),
                  ("Nebesedne prvine: krepki tisk ali velike črke za ključne podatke, členjenost, likovni element.", "Dve različni prvini 1 točka."),
                  "## Vsebina (5 točk)",
                  ("Kaj: otvoritev razstave o arheoloških najdbah na Krasu; kje: npr. v avli ŠC Sežana; kdaj: datum in ura.", "1 točka za vsak podatek."),
                  ("Še dve navedbi: koga vabimo, ob kateri priložnosti (projektni teden), zanimivost razstave, spremljevalni program.", "2 točki."),
                  "## Jezik in slog (4 točke)",
                  ("Jezikovna pravilnost: vsaki 2 napaki −1 točka.", "Do 2 točki."),
                  ("Slog: natančni podatki, brez ponavljanja, enogovorno javno besedilo brez prvin uradnega pisma (brez naslovov, kraja in datuma, "
                   "pozdrava, podpisa) in brez »Sem dijak …«.", "Do 2 točki; jezik in slog se točkujeta le, če je za vsebino in ustreznost vsaj 4 točke."),
                  ("!Javno vabilo z izrekom vabila, organizatorjem, podatki kaj, kje in kdaj ter vsaj dvema dodatnima navedbama; poudarjeni ključni podatki.",
                   "Uradno vabilo ali obvestilo ne dobi točk za ustreznost vrsti in slog; druga besedilna vrsta 0 točk.")])]),
]

PRIMER_TVORBA = """Vse ljubitelje zgodovine vabimo na razstavo

**POTOVANJE V PRADAVNINO,**

ki jo v okviru projektnega tedna pripravljamo dijakinje in dijaki zgodovinskega krožka Šolskega centra Srečka Kosovela Sežana. Na razstavi bodo predstavljene najodmevnejše arheološke najdbe na Krasu.

Otvoritev razstave bo **v ponedeljek, 15. junija 2026, ob 13. uri v šolski telovadnici.**

Na otvoritvi nas bo nagovoril jamar Bojan Volk, ki je z Andrejem Mihevcem odkril prazgodovinske jamske risbe v jami Bestažovca.

**Vljudno vabljeni!**"""

POLA2 = [
    I("vodena", "Anže Voh Boštic: VSE ALI NIČ (odlomek, Črna ovca)",
      "Prvoosebni pripovedovalec se spominja dogodka iz srednje šole: po pretepu pred šolo ravnatelj razrede vpraša, ali naj zaposli "
      "varnostnika. Pred razredno uro so vsi sošolci glasno proti, pripovedovalec ima pomisleke, a se odloči podpreti večino. Ko učiteljica "
      "vpraša, kdo je proti, roko dvigne le on, zato se razjezi na sošolce, oni se mu smejijo, učiteljica pa ga okrega.",
      "Anže Voh Boštic: Vse ali nič. Ljubljana: Cankarjeva založba, 2023, str. 140–142",
      ["Opredelite odlomek glede na književno zvrst in ga povzemite.",
       "Razložite problem v odlomku: Zakaj je novica o zaposlitvi varnostnika povzročila nesoglasje med dijaki? Kako se je na pogovor med "
       "sošolci pred razredno uro odzval pripovedovalec? Zakaj se je med uro razburil? Citirajte poved, ki izraža vzrok za njegovo razburjenje.",
       "Povzemite ugotovitve in izrazite svoje mnenje o ravnanju pripovedovalčevih sošolcev. Ob primeru iz življenja presodite, ali so mladi "
       "v javnosti pripravljeni zagovarjati svoje prepričanje.",
       "Svoje besedilo ustrezno členite, pri pisanju upoštevajte slovnična in pravopisna pravila ter slogovno ustreznost."],
      ["## Uvod: zvrst (2) in povzetek (4)",
       ("Odlomek je epika (pripovedna proza): prvoosebni pripovedovalec pripoveduje o dogodku v šoli; premi govor brez narekovajev doda "
        "dramatične prvine, izražanje jeze pa lirske.", "Za 2 točki poleg zvrsti navedeš še značilnost, ki jo dokažeš z odlomkom."),
       ("Po nasilju pred šolo naj bi šola zaposlila varnostnika. Vsi sošolci so bili proti, pripovedovalec je dvomil, a se je prilagodil večini. "
        "Pri glasovanju je bil edini proti, ostali so se potuhnili. Razjezil se je, sošolci so se mu smejali, učiteljica ga je okregala.",
        "Povzetek (ne obnova): vsi glavni motivi v nekaj povedih, brez napak."),
       "## Jedro: razlaga problema (3 × 2) in citat (2)",
       ("Nesoglasje: dijaki varnostnika vidijo kot nadzor (»imeti stalno na vrvici«), ne kot zaščito po nasilnem dogodku.", "Odgovor na 1. vprašanje."),
       ("Odziv pripovedovalca: predlaga razumen premislek (spomni na pretep), a ga nočejo poslušati, zato se zaradi pripadnosti prilagodi večini.",
        "Odgovor na 2. vprašanje."),
       ("Razburjenje: sošolci so se pred učiteljico potuhnili in ga pustili samega, zato je on obveljal za »črno ovco«.", "Odgovor na 3. vprašanje."),
       ("Citat: »Pa ste me pustili izviseti, da sem zdaj jaz neka črna ovca.«", "Citat mora natančno potrjevati razlago vzroka."),
       "## Sklep: povzetek ugotovitev (2), mnenje (2), presoja s primerom (2 + 2)",
       ("Povzetek: odlomek pokaže, kako se mnenje večine spremeni pred avtoriteto in kako posameznik ostane sam.", ""),
       ("Mnenje: sošolci so ravnali hinavsko in strahopetno; pripovedovalec je bil vsaj dosleden.", "Mnenje razložiš, ne le zapišeš."),
       ("Presoja: mladi pogosto glasno kritizirajo v skupini, v javnosti pa molčijo iz strahu pred posledicami ali posmehom; nekateri pa si upajo.",
        "Presodiš na splošno, ne le o odlomku."),
       ("Primer iz življenja: opišeš konkreten dogodek (npr. ko je razred kolektivno protestiral in se nato nihče ni oglasil pri ravnatelju).",
        "Primer je treba opisati, ne le omeniti."),
       (None, "Zgradba: uvod, jedro, sklep v odstavkih, vsaj 400 besed. Jezik: slovnica, pravopis in slog po 2 točki.")],
      "Po navodilih RIC: zvrst z značilnostjo (epika, prvoosebni pripovedovalec, premi govor); povzetek z vsemi glavnimi motivi; razlaga "
      "nesoglasja (varnostnik kot nadzor), pripovedovalčevega odziva (dvom, nato prilagoditev večini) in razburjenja (sošolci so se potuhnili); "
      "ustrezen citat (npr. »Pa ste me pustili izviseti …«); povzetek ugotovitev, razloženo mnenje o sošolcih, splošna presoja z opisanim "
      "primerom iz življenja; logična členitev in jezikovna pravilnost.",
      "knjizevnost_druga_polovica"),
    I("samostojna", "Mateja Gomboc: GORICA (odlomek)",
      "Prvoosebna pripovedovalka, mlada učiteljica, opisuje prvo leto zakona z Milanom: on se iz službe na občini vrača razdražen, molči, "
      "kadi na hodniku, njenih vprašanj ne sliši in zvečer sedi nad knjigami, ona pa čaka, da bi jo pogledal.",
      "Mateja Gomboc: Gorica. Dob pri Domžalah: Miš, 2024, str. 250–251",
      "Opredelite odlomek glede na književno zvrst in ga povzemite. Izberite problem oziroma prvino odlomka in ga/jo razložite. Razlago "
      "utemeljite s primerom iz odlomka. Povzemite ugotovitve in napišite svoje mnenje o problemu oziroma prvini v odlomku in na splošno. "
      "Mnenje utemeljite s primerom iz lastnih ali tujih izkušenj ali iz kakega drugega književnega besedila. Svoje besedilo ustrezno členite, "
      "pri pisanju upoštevajte pravopisna in slovnična pravila ter slogovno ustreznost. Interpretacijo lahko tudi izvirno naslovite.",
      ["## Uvod: zvrst (2) in povzetek (4)",
       ("Epika (pripovedna proza): prvoosebna pripovedovalka pripoveduje o odnosu z možem; dialog in izražanje čustev.", ""),
       ("V letu po poroki pripovedovalka spozna, da skupno življenje ni takšno, kot je pričakovala: Milan je zaprt vase, njej se ne posveča, "
        "ona pa se trudi in hrepeni po njegovi pozornosti.", "Povzetek z vsemi glavnimi motivi."),
       "## Jedro: izbira problema (3), razlaga (3), citat (2)",
       ("Problem: odtujenost v zakonu (težave v zvezi).", "3 točke le za osrednji problem; »zapiranje vase« je le nakazan problem (1 točka)."),
       ("Razlaga: živita skupaj, a vsak svoje življenje; ni več pogovorov in vprašanj, ki so ju »kot drobni šivi« povezovala; ona je ljubosumna "
        "celo na črke v njegovih zapiskih.", "Jasna in natančna razlaga z lastnimi besedami."),
       ("Citat: »Skril se je v svojo tišino.« ali »Saj ne bi razumela, če bi ti razlagal.«", "Citat mora potrditi razlago."),
       "## Sklep: povzetek (2), mnenje (2), presoja (2), primer (2)",
       ("Povzetek: odlomek prikaže streznitev mlade žene, ki ugotovi, da sta si z možem tujca.", ""),
       ("Mnenje: Milan ne razume, da zveza pomeni deliti skrbi; tudi ona bi lahko odločneje povedala, kaj jo boli.", ""),
       ("Presoja: zveza temelji na pogovoru in zanimanju za drugega; molk počasi uniči bližino.", ""),
       ("Primer: opiši par iz svoje okolice ali drugo književno delo (npr. Cankarjev Martin Kačur – odtujenost med Kačurjem in Tončko).", "Primer opišeš."),
       (None, "Izviren naslov ni obvezen, a pomaga (npr. Tišina med nama). Vsaj 400 besed.")],
      "Po navodilih RIC: zvrst z značilnostjo; povzetek; izbran osrednji problem (odtujenost v zakonu, težave v zvezi), jasna razlaga in "
      "ustrezen citat (»Skril se je v svojo tišino.«, »Obstala sem, da bi me videl na vratih.«); povzetek ugotovitev, razloženo mnenje, "
      "splošna presoja z opisanim primerom; členitev in jezikovna pravilnost.",
      "knjizevnost_druga_polovica"),
]
