# Farmacija, poklicna matura, spomladanski rok 2026 (P261-F401-1-1), prva pola po katalogu 2026: 1. del (30 točk) in
# 2. del (40 točk), 120 minut. Naloge RIC, rešitve po navodilih za ocenjevanje P261-F401-1-2; razlage so naše.
LETO, ROK = 2026, "spomladanski"
DATUM = "torek, 9. junij 2026"
MINUT = 120
TOCKE = (30, 40)
RIC = {
    "pola": "https://www.ric.si/mma/P261-F401-1-1.pdf/2026100609045836/?m=1791270298",
    "ocenjevanje": "https://www.ric.si/mma/P261-F401-1-2.pdf/2026100609045843/?m=1791270298",
}

OTC1, OTC2, DROGE = "far_otc_prebavila_dihala", "far_otc_koza_drugo", "far_rastlinske_droge"

DEL1 = [
    M(OTC2, "Katera učinkovina nima antiseptičnega učinka?", ["Lidokain.", "Vodikov peroksid.", "Povidon jod.", "Klorheksidin."], "A",
      "Lidokain je lokalni anestetik: omrtviči, ne uničuje mikrobov. Vodikov peroksid, povidon jod in klorheksidin so antiseptiki."),
    M(DROGE, "Pri kateri zdravstveni težavi uporabljamo korenino ginsenga?", ["Pri blagi depresiji.", "Ob nemiru in napetosti.", "Pri potovalni bolezni.", "Pri utrujenosti in izčrpanosti."], "D",
      "Ginseng je adaptogen: krepi odpornost in zmogljivost ob utrujenosti in izčrpanosti."),
    M(OTC1, "Pri kateri zdravstveni težavi uporabljamo butamirat?", ["Pri vnetju želodčne sluznice.", "Pri hemoroidih.", "Pri suhem kašlju.", "Pri vnetju nosne sluznice."], "C",
      "Butamirat je antitusik, zavira refleks kašlja, zato ga uporabljamo pri suhem, dražečem kašlju."),
    M(DROGE, "Skorja hrasta vsebuje", ["eterična olja.", "flavonoide.", "čreslovine.", "grenčine."], "C",
      "Hrastova skorja je bogata s čreslovinami (tanini), ki delujejo adstringentno."),
    M("far_racunstvo", "Koncentracija NaCl v fiziološki raztopini je", ["0,9 mol/L.", "9,0 mol/L.", "0,9 %.", "9,0 %."], "C",
      "Fiziološka raztopina vsebuje 0,9 g NaCl v 100 mL (približno 0,15 mol/L), kar je izotonično s krvno plazmo."),
    M(OTC1, "Katera učinkovina se uporablja pri istih težavah kot eterično olje navadne kumine?", ["Natrijev hidrogenkarbonat.", "Aktivno oglje.", "Cinkov oksid.", "Povidon jod."], "B",
      "Kuminovo olje je karminativ (napenjanje, vetrovi); aktivno oglje prav tako veže pline in snovi v črevesju."),
    M(OTC2, "Kako deluje antihipertenziv?", ["Zniža zvišan krvni tlak.", "Preprečuje slabost in bruhanje.", "Zdravi motnje srčnega ritma.", "Zmanjša občutek bolečine."], "A",
      "Hipertenzija je zvišan krvni tlak, antihipertenzivi ga znižajo. Proti slabosti delujejo antiemetiki, proti motnjam ritma antiaritmiki."),
    M(DROGE, "Kako s strokovnim izrazom imenujemo delovanje učinkovine, ki povečuje znojenje?", ["Holagog.", "Dekongestiv.", "Emoliens.", "Diaforetik."], "D",
      "Diaforetik (npr. lipov cvet) poveča znojenje. Holagog pospeši izločanje žolča, dekongestiv zmanjša oteklino sluznice, emoliens mehča kožo."),
    M(OTC2, "Katero bolezen zdravimo z diuretiki?", ["Revmatična obolenja.", "Vnetje kože.", "Krče v prebavilih.", "Vnetje sečil."], "D",
      "Diuretiki povečajo izločanje seča in s tem spiranje sečil pri vnetjih."),
    M(DROGE, "Katera rastlinska droga deluje odvajalno?", ["Korenina rumenega svišča.", "Skorja hrasta.", "Skorja navadne krhlike.", "Korenina navadnega gladeža."], "C",
      "Krhlikova skorja vsebuje antrakinone, ki spodbujajo peristaltiko debelega črevesa. Svišč je grenčina, hrast adstringent (zapira)."),
    K(OTC2, 4, "Povežite učinkovino ali rastlinsko drogo z učinkom (1 antidepresiv, 2 ekspektorans, 3 adstringent, 4 antimikotik): "
               "bizmutov subgalat, zel šentjanževke, ciklopiroks, list navadnega bršljana.",
      "bizmutov subgalat 3, zel šentjanževke 1, ciklopiroks 4, list bršljana 2",
      "Bizmutove soli strjujejo beljakovine površine (adstringent), šentjanževka deluje pri blagi depresiji, ciklopiroks proti glivam, bršljan razredči sluz (ekspektorans). Za vsak par 1 točka."),
    K(OTC1, 4, "Povežite zdravstveno težavo z učinkovino za samozdravljenje (1 diosmin, 2 simetikon, 3 pantoprazol, 4 klotrimazol): "
               "vetrovi, vensko popuščanje, glivična okužba kože, gastroezofagealna refluksna bolezen.",
      "vetrovi 2, vensko popuščanje 1, glivična okužba kože 4, refluksna bolezen 3",
      "Simetikon razbija mehurčke plina, diosmin krepi vensko steno, klotrimazol je antimikotik, pantoprazol zavira protonsko črpalko in zmanjša nastajanje kisline."),
    K(DROGE, 4, "Povežite rastlinsko drogo z indikacijo: zel njivske preslice, korenika grozdnate svetilke, eterično olje melalevke, seme divjega kostanja. "
                "Indikacije: 1 navali vročine, hitro bitje srca, nespečnost, motnje razpoloženja; 2 razširjene vene, težke noge, otekanje; "
                "3 pekoče odvajanje majhnih količin motnega seča, bolečine v spodnjem delu trebuha; 4 luščenje kože med prsti in na podplatih, razpoke, mehurčki.",
      "preslica 3, grozdnata svetilka 1, melalevka 4, divji kostanj 2",
      "Preslica je diuretik (vnetje sečil), grozdnata svetilka pomaga pri težavah v menopavzi, olje melalevke (čajevca) deluje protiglivično (atletsko stopalo), divji kostanj (escin) pri venskem popuščanju."),
    K(OTC1, 1, "V katero skupino zdravil glede na mehanizem delovanja sodi zdravilo s cetirizinom?", "antihistaminiki (H₁-antihistaminiki, antagonisti histamina)",
      "Cetirizin zasede receptorje H₁, zato histamin ne povzroči alergijskih simptomov."),
    K(DROGE, 1, "Katero rastlinsko drogo svetujemo bolniku z blago demenco?", "list ginka", "Napisana mora biti droga (list), ne samo rastlina. Ginko izboljša prekrvavitev možganov."),
    K(OTC1, 1, "Katero učinkovino z analgetičnim učinkom svetujemo bolniku z gastritisom?", "paracetamol",
      "Nesteroidni antirevmatiki (ibuprofen, acetilsalicilna kislina) dražijo želodčno sluznico, paracetamol je ne."),
    K("far_racunstvo", 1, "Zdravilo za akutno hemoroidalno bolezen se uporablja sedem dni: prve štiri dni po dve tableti trikrat na dan, naslednje tri dni po dve tableti dvakrat na dan. "
                         "Na voljo so škatle s po 30, 36, 60, 120 in 180 tabletami. Katero pakiranje bi izdali?", "škatlo s 36 tabletami",
      [(None, "4 · 3 · 2 = 24 tablet in 3 · 2 · 2 = 12 tablet, skupaj 36 tablet"), (None, "Pot do rezultata mora biti predstavljena.")]),
    K(OTC2, 2, "Napišite dva primera, ko se mora bolnik z benigno hiperplazijo prostate posvetovati z zdravnikom.",
      "dva od: kri v urinu, nezmožnost uriniranja, težave se pojavijo prvič, težave se stopnjujejo, močna bolečina",
      "Splošni simptomi hiperplazije (pogosto nočno uriniranje, šibek curek) se ne priznajo. Za vsak primer 1 točka."),
    K(OTC2, 2, "Razložite pojem keratolitik. Napišite eno zdravstveno težavo, pri kateri uporabljamo keratolitike.",
      "Keratolitik je snov, ki lušči poroženele plasti kože; uporabljamo ga npr. pri zadebeljeni koži, aknah, kurjih očesih ali luskavici.",
      "Primer: salicilna kislina, sečnina v višji koncentraciji. 1 točka za razlago, 1 za indikacijo."),
]

DEL2 = [
    S("Prehlad", [DROGE, OTC1], "Bolnik ima znake prehlada: nekoliko povišano telesno temperaturo, voden izcedek iz nosu, bolečine v žrelu in suh kašelj.", [
        P(1, "Katero rastlinsko drogo svetujemo pri izcedku iz nosu?", "eterično olje poprove mete", "Napisana mora biti droga, ne rastlina."),
        P(1, "Kako deluje? Učinek poimenujte s strokovnim izrazom in ga razložite.", "dekongestiv: oži žile v nosni sluznici, zmanjša izcedek in oteklino ter olajša dihanje skozi nos", ""),
        P(3, "Naštejte tri rastlinske droge, ki lajšajo suh kašelj.",
          "tri od: steljka islandskega lišaja, cvet lipe, korenina navadnega sleza, cvet gozdnega slezenovca, list slezenovca, list ozkolistnega trpotca",
          "Vse vsebujejo sluzi. Pri trpotcu mora biti navedeno »ozkolistni«; če kandidat napiše rastline namesto drog, dobi 1 točko."),
        P(1, "Kako delujejo? Učinek poimenujte s strokovnim izrazom in ga razložite.", "antitusik (blaži suh kašelj) oziroma emoliens: sluz prekrije sluznico in jo varuje pred draženjem", ""),
        P(1, "Na kratko opišite, kako bi iz teh drog pripravili zdravilni čaj.", "macerat (prelivek): drogo prelijemo s hladno vodo in pustimo stati nekaj časa",
          "Sluzi bi vroča voda razgradila, zato jih ne kuhamo. Samo izraz »macerat« ne zadošča."),
        P(1, "Na kaj morate opozoriti bolnika, ki uživa ta čaj?", "Sluzi lahko zakasnijo absorpcijo zdravil, zato naj čaj pije vsaj pol ure do ure pred ali po zdravilih (ali: ne pije in je takoj po čaju; čaja ne pripravlja z vročo vodo).", ""),
    ]),
    S("Antacidi pri refluksni bolezni", [OTC1], "Zdravilo pri gastroezofagealni refluksni bolezni vsebuje aluminijev hidroksid, magnezijev karbonat in magnezijev hidroksid.", [
        P(2, "Naštejte tri simptome ali znake te bolezni.", "tri od: zgaga (pekoč občutek za prsnico), vračanje kisline v požiralnik, spahovanje kisline, neprijeten okus v ustih, slab zadah, bolečina v zgornjem delu trebuha, kašelj, boleče žrelo",
          "Za tri pravilne 2 točki, za dva 1 točka."),
        P(3, "Napišite formule vseh zdravilnih učinkovin.", "Al(OH)₃, MgCO₃, Mg(OH)₂", ""),
        P(1, "Opišite mehanizem delovanja teh učinkovin.", "Nevtralizirajo odvečno želodčno kislino.", "Npr. Mg(OH)₂ + 2HCl → MgCl₂ + 2H₂O."),
        P(2, "Pojasnite, zakaj je smiselno kombinirati te učinkovine.",
          "Magnezijeve soli delujejo odvajalno, aluminijeve zapirajo, zato se neželeni učinki na prebavo izničijo; magnezijeve soli delujejo hitro, aluminijeve počasneje in dalj časa, zato je učinek hiter in dolg.",
          "Za navedbo razloga brez pojasnila 1 točka."),
    ]),
    S("Mazilo s kafro", ["far_racunstvo", "far_farmacevtske_oblike"], "S pomočjo mazila triturata želimo izdelati mazilo s kafro.", [
        P(2, "Koliko gramov kafre in koliko belega vazelina potrebujemo za 250,0 g 10-% mazila triturata?", "25,0 g kafre in 225,0 g belega vazelina",
          [(None, "kafra: 250,0 · 0,10 = 25,0 g; vazelin: 250,0 − 25,0 = 225,0 g")]),
        P(4, "Izračunajte količine sestavin za recepturo, kafro nadomestite z 10-% triturom v belem vazelinu: Rp./ Kafra 5,0; Eterično olje evkalipta 5,0; Lanolin 40,0; Beli vazelin 50,0; M. f. ung.; D. Sc. No. II (Duo).",
          "100,0 g triturata, 10,0 g eteričnega olja evkalipta, 80,0 g lanolina in 10,0 g belega vazelina",
          [(None, "No. II: izdelamo dva lončka, torej 10,0 g kafre, 10,0 g olja, 80,0 g lanolina, 100,0 g vazelina."),
           (None, "10,0 g kafre je v 10,0 : 0,10 = 100,0 g triturata, ki prinese 90,0 g vazelina; vazelina dodamo še 100,0 − 90,0 = 10,0 g."),
           (None, "Pravilen izračun za en lonček (50 g; 5,0 g; 40,0 g; 5,0 g) prinese 2 točki.")]),
    ]),
    S("Etanol za tinkturo", ["far_racunstvo"], "Potrebujemo 300 mL 60,0-% (V/V) etanola, ki ga pripravimo iz 96,0-% (V/V) etanola in prečiščene vode.", [
        P(None, tabela(["% (V/V) etanol", "% (m/m) etanol", "gostota (kg/m³)"], [["96,0", "93,84", "807,42"], ["60,0", "52,09", "909,11"]])),
        P(1, "Koliko gramov 60-% (V/V) etanola moramo pripraviti?", "272,73 g", [(None, "300 mL · 0,90911 g/mL = 272,73 g")]),
        P(2, "Koliko gramov koncentriranega etanola in koliko gramov vode potrebujemo?", "151,39 g 96-% etanola in 121,34 g vode",
          [(None, "čisti etanol: 272,73 · 0,5209 = 142,07 g; 96-% etanol: 142,07 : 0,9384 = 151,39 g"), (None, "voda: 272,73 − 151,39 = 121,34 g")]),
        P(1, "Koliko mililitrov je 151,39 g 96-% (V/V) etanola?", "187,50 mL", [(None, "V = 151,39 g : 0,80742 g/mL = 187,50 mL")]),
    ]),
    S("Svečke s paracetamolom", ["far_racunstvo", "far_farmacevtske_oblike"],
      "Svečke izdelujemo z vlivanjem. Eksperimentalno smo določili, da 100 g paracetamola izpodrine 74 g trde masti.", [
        P(1, "Izračunajte faktor izpodrivanja za paracetamol.", "0,74", [(None, "f = 74 g : 100 g = 0,74 (1 g učinkovine izpodrine 0,74 g podlage)")]),
        P(3, "Rp./ Paracetamolum 0,120; Adeps solidus q.s.; M.f.supp.; D. tal. dos. No XX. Pri vlivanju izgubimo 5 % mase, masa prazne svečke je 2,2 g. "
             "Izračunajte količino učinkovine in podlage.", "2,52 g paracetamola in 44,34 g trde masti",
          [(None, "brez izgub: paracetamol 20 · 0,120 = 2,40 g; trda mast 20 · 2,2 − 2,40 · 0,74 = 44,00 − 1,78 = 42,22 g"),
           (None, "z 5 % izgub vse pomnožimo z 1,05: 2,52 g paracetamola in 44,34 g trde masti"),
           (None, "Za izračun brez izgub dobi kandidat 1 točko.")]),
    ]),
    S("Razredčena klorovodikova kislina", ["far_analiza"],
      "Razredčena HCl mora po farmakopeji vsebovati od 9,5 do 10,5 % HCl. 6,04 g raztopine razredčimo s 30 mL vode in titriramo z 1 M NaOH (f = 1,0045) ob metil rdečem; porabimo 15,34 mL.", [
        P(1, "Zapišite reakcijo, ki poteče med titracijo.", "HCl + NaOH → NaCl + H₂O", ""),
        P(3, "Izračunajte masni odstotek HCl v vzorcu.", "9,30 %",
          [(None, "n(HCl) = 15,34 mL · 1 M · 1,0045 = 15,41 mmol = 0,01541 mol"), (None, "m(HCl) = 0,01541 mol · 36,46 g/mol = 0,56178 g"),
           (None, "w = 0,56178 : 6,04 = 9,30 %")]),
        P(1, "Ali vzorec ustreza farmakopeji? Utemeljite.", "Ne, vsebuje 9,30 % HCl, spodnja meja pa je 9,50 %.", ""),
    ]),
    S("Atropinijev sulfat, gravimetrija", ["far_analiza"],
      "Določamo atropinijev sulfat ((C₁₇H₂₃NO₃)₂ · H₂SO₄, zapisano C₃₄H₄₈N₂O₆ · SO₄). Viala vsebuje 10,0 mL raztopine. Vsebino 5 vial razredčimo do 100 mL, sulfat oborimo z BaCl₂ "
      "(SO₄²⁻ + BaCl₂ → BaSO₄ + 2Cl⁻), oborino žarimo; masa BaSO₄ je 177,9 mg.", [
        P(1, "Izračunajte gravimetrični faktor.", "F_g = 2,9003", [(None, "F_g = M(atropinijev sulfat) : M(BaSO₄) = 676,9 : 233,39 = 2,9003 (en sulfat na molekulo)")]),
        P(1, "Izračunajte maso atropinijevega sulfata v vzorcu (v mg).", "515,96 mg", [(None, "177,9 mg · 2,9003 = 515,96 mg")]),
        P(1, "Koliko miligramov atropinijevega sulfata je v eni viali?", "103,19 mg", [(None, "515,96 mg : 5 = 103,19 mg")]),
        P(2, "Predpisano je 100,0 mg/10 mL, dovoljeno odstopanje ±5 %. Izračunajte interval in utemeljite, ali je vsebnost ustrezna.",
          "Interval je 95,0 do 105,0 mg/10 mL; 103,19 mg je v intervalu, zato je vsebnost ustrezna.", ""),
    ]),
]
