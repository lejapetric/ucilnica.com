# Graditev objektov kot drugi predmet poklicne mature (gradbeni tehnik), po predmetnem izpitnem
# katalogu: 1. del pisnega izpita 28 točk, 2. del 42 točk, ustni izpit 30 točk.
from predmeti_pm import P, D, T

PREDMET = dict(
    ime="Graditev objektov",
    rod="graditve objektov",
    osnova="matematika",
    opis="Graditev objektov kot drugi predmet poklicne mature za gradbene tehnike: načrti, gradbeni elementi in materiali, inštalacije, izolacije in sanacije, zemeljska dela, vodovod in kanalizacija, ceste ter statika in dimenzioniranje.",
    kartica="Drugi predmet za gradbene tehnike: načrti, konstrukcije, izolacije, komunala, ceste, statika in trdnost.",
    sklopi={
        1: ("Načrti in gradbene konstrukcije", "Projektna dokumentacija, temelji, stene, stropi, stopnice, strehe, beton."),
        2: ("Gradbena fizika in sanacije", "Toplotna in zvočna zaščita, vlaga, rosišče, sanacije, inštalacije."),
        3: ("Nizke gradnje", "Zemeljska dela, oporni zidovi, vodovod, kanalizacija in ceste."),
        4: ("Statika in trdnost", "Sile, reakcije, notranje sile, napetosti in dimenzioniranje."),
    },
    meta=[("1", "Izpitna pola"), ("28 + 42", "Točk pisno"), ("30", "Točk ustno"), ("2.", "Predmet PM")],
    izpit=[
        "Graditev objektov je <strong>drugi predmet</strong> poklicne mature v programu <strong>gradbeni tehnik</strong>. Izpit ima pisni (70 točk) in ustni del (30 točk).",
        "Pisna pola ima <strong>1. del</strong> (28 točk) s krajšimi nalogami in <strong>2. del</strong> (42 točk) s strukturiranimi nalogami: skice detajlov, izračuni (statika, izolacije, količine), branje načrtov. Dovoljena sta žepno računalo in geometrijsko orodje.",
        "<strong>Ustni izpit</strong>: tri vprašanja, pogosto ob načrtu, detajlu ali fotografiji gradbišča.",
    ],
    pole_opis="Vadbene pole v zgradbi poklicne mature: 1. del (28 točk) in 2. del s strukturiranimi nalogami (42 točk).",
    katalog=("Predmetni izpitni katalog za poklicno maturo, graditev objektov", "https://www.ric.si/poklicna-matura/predmeti/drugi-predmet/"),
    dodatek=" Dovoljena sta žepno računalo in geometrijsko orodje.",
)

POGLAVJA = [
    P(1, "gra_nacrti", "Načrti in projektna dokumentacija", "Vrste projektne dokumentacije, merila, tlorisi, prerezi, kotiranje, gradbeno dovoljenje.",
      "Gradnja poteka po načrtih; tehnik jih mora brati in razumeti.",
      ["pozna vrste projektne dokumentacije (DGD, PZI, PID) in postopek gradbenega dovoljenja,", "bere arhitekturne in gradbene načrte v ustreznih merilih,", "pozna oznake materialov, kotiranje višin in kot v tlorisih in prerezih."],
      "1. in 2. del pole, ustni izpit ob načrtu.",
      ["Merilo 1:50 preračunaš narobe (1 cm na načrtu = 50 cm v naravi).", "Kote ±0,00 ne povežeš z nadmorsko višino.", "PZI zamenjaš s PID."],
      [D("Projektna dokumentacija", "Od ideje do uporabnega dovoljenja.", """
| Dokumentacija | Namen |
| IZP (idejna zasnova) | za projektne in druge pogoje |
| DGD | dokumentacija za pridobitev gradbenega dovoljenja |
| PZI | projekt za izvedbo (detajli, popisi del) |
| PID | projekt izvedenih del (dejansko stanje) |
| DZO | dokumentacija za obratovanje in vzdrževanje |

Načrti: arhitektura, gradbene konstrukcije (statika), električne in strojne inštalacije. Merila: situacija 1:500, tlorisi 1:100 ali 1:50, detajli 1:10 ali 1:5. Kota ±0,00 = gotov pod pritličja (z navedbo nadmorske višine).""",
         T("Preberi mero z načrta", "Na tlorisu v merilu 1:50 je stena dolga 9,2 cm. Dejanska dolžina?", "»merilo«.", "merilo",
           ("Merilo.", "1 cm = 50 cm."),
           ("Izračun.", "9,2 · 50 = 460 cm."),
           ("Rezultat.", "4,60 m."))),
       D("Branje načrtov", "Tloris, prerez, oznake.", """
- **tloris**: vodoravni prerez ~1 m nad tlemi; stene, odprtine (širina/višina parapeta), stopnice s smerjo vzpona,
- **prerez**: navpični; sestave tal, stropov, strehe, višinske kote,
- **pogledi (fasade)**,
- kotiranje: zunanje kotne verige (osi, odprtine, skupna dolžina), notranje mere prostorov, površine prostorov v m²,
- oznake materialov: opeka, beton, armirani beton, toplotna izolacija, les (šrafure po standardu).""",
         T("Površina prostora", "Soba ima notranje mere 3,85 × 4,20 m. Površina in obseg za letvice?", "»površina«, »obseg«.", "načrt; izračun",
           ("Površina.", "3,85 · 4,20 = 16,17 m²."),
           ("Obseg.", "2 · (3,85 + 4,20) = 16,10 m."),
           ("Letvice.", "Odštej širino vrat (npr. 0,90 m) → 15,20 m.")))]),

    P(1, "gra_konstrukcije", "Gradbeni elementi in konstrukcije", "Temelji, zidovi, stropi, stopnice, strehe, beton in armatura.",
      "Nosilni elementi stavbe od temeljev do strehe.",
      ["pozna vrste temeljev in pogoje za temeljenje,", "pozna zidove (opečni, betonski, montažni), stropne konstrukcije in stopnice,", "pozna strešne konstrukcije in kritine ter lastnosti betona in armature."],
      "1. in 2. del pole (skica detajla), ustni izpit.",
      ["Pasovni temelj pod zunanjo steno plitveje od globine zmrzovanja.", "Stopnico izračunaš brez pravila koraka (2v + š ≈ 63 cm).", "Armaturo v nosilcu narišeš zgoraj na sredini razpona (natezna je spodaj)."],
      [D("Temelji, stene, stropi, stopnice", "Konstrukcijski sklopi.", """
| Element | Vrste |
| temelji | pasovni, točkovni (pod stebri), temeljna plošča, piloti (globoko temeljenje); pod globino zmrzovanja (~80 cm) |
| stene | nosilne in predelne; opeka, betonski bloki, armirani beton, les; protipotresne vezi (horizontalne, vertikalne) |
| stropi | AB plošča, polmontažni (opečni vložki), leseni tramovni |
| stopnice | ravne, zavite, krožne; enoramne, dvoramne |

> **Pravilo koraka stopnic:** 2 · v + š = 62–64 cm (v = višina, š = širina nastopne ploskve).""",
         T("Izračunaj stopnice", "Etažna višina 2,80 m. Določi število in mere stopnic.", "»stopnice«, »pravilo koraka«.", "stopnice",
           ("Izberi višino.", "280/16 = 17,5 cm → 16 stopnic."),
           ("Širina.", "š = 63 − 2 · 17,5 = 28 cm."),
           ("Dolžina rame.", "15 nastopnih ploskev · 28 = 4,20 m."))),
       D("Strehe in beton", "Ostrešja, kritine, beton, armatura.", """
Strehe: **poševne** (dvokapnica, štirikapnica; ostrešje s škarniki, lego, kapno lego, prečnimi vezmi) in **ravne** (topla, hladna, obrnjena, zelena streha). Kritine: opečna, betonska, pločevina, skodle, bitumenske; minimalni naklon odvisen od kritine.

**Beton**: cement + agregat + voda (+ dodatki); razred **C25/30** (tlačna trdnost valja/kocke v MPa). Vodocementni faktor nizek → trdnost. Nega betona (vlaženje 7 dni). **Armatura** B500B prevzame nateg; zaščitni sloj 2,5–4 cm proti koroziji.""",
         T("Postavi armaturo", "Kje je glavna armatura v prostoležečem AB nosilcu in zakaj?", "»armatura«, »nosilec«.", "armirani beton",
           ("Obremenitev.", "Upogib: spodaj nateg, zgoraj tlak."),
           ("Beton in jeklo.", "Beton slabo prenaša nateg."),
           ("Postavitev.", "Glavna armatura spodaj, stremena za strig, zaščitni sloj.")))]),

    P(2, "gra_izolacije_sanacije", "Izolacije, rosišče in sanacije", "Toplotna prehodnost U, sestava zunanje stene, difuzija vodne pare, rosišče, hidroizolacije, zvočna zaščita, sanacije vlage.",
      "Gradbena fizika zagotavlja udobje, nizko porabo energije in obstojnost konstrukcije.",
      ["izračuna toplotni upor in toplotno prehodnost U večslojne konstrukcije,", "razloži difuzijo vodne pare in kondenzacijo (rosišče) ter vlogo parne zapore,", "pozna hidroizolacije, zvočno zaščito in sanacije vlažnih in poškodovanih konstrukcij."],
      "2. del pole (izračun U) in ustni izpit.",
      ["Debelino vstaviš v cm.", "Parno zaporo postaviš na hladno stran.", "Pozabiš na prestopna upora R_si in R_se."],
      [D("Toplotna zaščita", "R, U, sestave.", """
> **Toplotni upor sloja:** R = d/λ. **Skupni:** R_T = R_si + ΣR + R_se (R_si = 0,13, R_se = 0,04 m²K/W). **Toplotna prehodnost:** U = 1/R_T [W/m²K].

| Material | λ [W/mK] |
| armirani beton | 2,3 |
| opeka (modularna) | 0,6–0,8 |
| EPS, mineralna volna | 0,035–0,040 |
| ometi | 0,7–1,0 |

Zahteva za zunanjo steno novogradnje U ≤ 0,28 W/m²K (PURES). Toplotni mostovi: balkoni, preklade, vogali.""",
         T("Izračunaj U stene", "Stena: omet 1 cm (λ = 0,8), opeka 25 cm (λ = 0,6), EPS 15 cm (λ = 0,036), zunanji omet zanemari. U?", "»toplotna prehodnost«.", "U-vrednost",
           ("Upori slojev.", "0,01/0,8 = 0,013; 0,25/0,6 = 0,417; 0,15/0,036 = 4,167."),
           ("Skupni upor.", "0,13 + 0,013 + 0,417 + 4,167 + 0,04 = 4,77 m²K/W."),
           ("U.", "1/4,77 = 0,21 W/m²K ≤ 0,28 ✓."))),
       D("Vlaga, rosišče, sanacije", "Kondenzacija, hidroizolacija.", """
Vodna para difundira iz toplega (notranjega) proti hladnemu. Ko temperatura v konstrukciji pade pod **rosišče**, para kondenzira → plesen, poškodbe. Rešitev: zunanja izolacija, **parna zapora na topli strani**, paroprepustni sloji navzven, prezračevanje.

**Hidroizolacije**: horizontalna (proti kapilarnemu dvigu) in vertikalna (kletne stene, bitumenski trakovi, drenaža). **Sanacije**: vlažni zidovi (injektiranje, žaganje in vstavljanje izolacije, sanirni ometi), razpoke (injektiranje), korozija armature (odstranitev, zaščita, reprofilacija). Zvočna zaščita: masa, plavajoči pod, ločitev konstrukcij.""",
         T("Sanacija plesni", "V spalnici je plesen v zgornjem zunanjem vogalu. Vzrok in sanacija?", "»plesen«, »rosišče«.", "rosišče; toplotni most",
           ("Vzrok.", "Toplotni most, površinska temperatura pod rosiščem, visoka vlaga."),
           ("Takoj.", "Odstrani plesen, zračenje, ogrevanje."),
           ("Trajno.", "Zunanja toplotna izolacija vogala/venca.")))]),

    P(2, "gra_instalacije", "Inštalacije v stavbah", "Vodovodna inštalacija, kanalizacija v stavbi, ogrevanje, prezračevanje, električne inštalacije, usklajevanje z gradbenimi deli.",
      "Gradbenik mora poznati inštalacije, da jih pravilno predvidi v konstrukciji.",
      ["pozna zgradbo hišne vodovodne in kanalizacijske inštalacije,", "pozna sisteme ogrevanja in prezračevanja,", "zna uskladiti preboje, utore in jaške z gradbenimi elementi."],
      "1. del pole in ustni izpit.",
      ["Odtočne cevi brez padca ali prezračevanja.", "Utori v nosilnih stenah brez soglasja statika.", "Talno ogrevanje brez dilatacij estriha."],
      [D("Voda in kanalizacija v stavbi", "Hišni priključek, razvodi.", """
- **vodovod**: priključek, vodomerni jašek, glavni ventil, razvod hladne in tople vode, cirkulacija, materiali (PEX, baker, večplastne cevi),
- **kanalizacija**: odtočne cevi s padcem (1–2 %), sifoni (zaporna voda proti smradu), odtočne vertikale z **odzračevanjem nad streho**, revizijski jaški; ločen sistem za meteorne vode.""",
         T("Padec kanalizacije", "Odtočna cev je dolga 8 m s padcem 2 %. Za koliko je konec nižje?", "»padec«.", "kanalizacija",
           ("Formula.", "Δh = L · padec."),
           ("Izračun.", "8 · 0,02 = 0,16 m."),
           ("Rezultat.", "16 cm."))),
       D("Ogrevanje, prezračevanje, elektrika", "Sistemi in gradbena dela.", """
Ogrevanje: viri (toplotna črpalka, plinski kondenzacijski kotel, biomasa, daljinsko), razvod, grelna telesa (radiatorji, **talno ogrevanje** v estrihu z dilatacijami). Prezračevanje: naravno, mehansko z rekuperacijo (vračanje toplote).

Električne inštalacije: priključna omarica, razdelilnik, cevi v utorih ali estrihu, ozemljitev (temeljni ozemljilec), strelovod. Preboji in jaški se predvidijo v načrtu PZI.""",
         T("Rekuperacija", "Zakaj v nizkoenergijski hiši predvidimo prezračevanje z rekuperacijo?", "»rekuperacija«.", "prezračevanje",
           ("Problem.", "Zrakotesen ovoj, potrebna izmenjava zraka."),
           ("Rešitev.", "Mehansko prezračevanje s toplotnim izmenjevalnikom."),
           ("Učinek.", "Svež zrak brez velikih toplotnih izgub, manj vlage in plesni.")))]),

    P(3, "gra_zemeljska_dela", "Zemeljska dela in oporni zidovi", "Zemljine, izkopi, varovanje gradbene jame, nasipi, zbijanje, oporni zidovi, drenaže.",
      "Pred gradnjo stavbe ali ceste je treba urediti teren.",
      ["pozna vrste zemljin in kategorije izkopov,", "pozna načine varovanja gradbene jame (brežine, opaži, zagatne stene) in zbijanje,", "pozna oporne zidove in drenaže ter izračuna prostornino izkopa."],
      "1. in 2. del pole.",
      ["Pozabiš na razrahljivost zemljine pri odvozu.", "Navpičen izkop globlji od 1,5 m brez varovanja.", "Oporni zid brez drenaže in barbakan."],
      [D("Izkopi in nasipi", "Zemljine, prostornine.", """
Zemljine: nevezljive (pesek, prod) in vezljive (glina, melj); kategorije izkopa I–V (od rahlih do kamnin).

> **Prostornina izkopa** (prizma): V = A · h; s poševnimi brežinami približno V = h/6 · (A₁ + 4A_s + A₂). Razrahljivost: odvoz = V · (1 + k_r), npr. k_r = 0,25.

Varovanje: **brežine** (naklon glede na zemljino), opaž, zagatnice, pilotne stene, sidranje. Nasipi v slojih 30 cm, **zbijanje** (vibracijske plošče, valjarji), preverjanje z modulom stisljivosti Ev₂.""",
         T("Količina odvoza", "Gradbena jama 12 × 10 m, globina 2 m (navpične stene z opažem), razrahljivost 25 %. Koliko m³ odpeljemo?", "»izkop«, »odvoz«.", "izkop; razrahljivost",
           ("Prostornina v raščenem stanju.", "12 · 10 · 2 = 240 m³."),
           ("Razrahljivost.", "240 · 1,25 = 300 m³."),
           ("Tovornjaki (10 m³).", "30 voženj."))),
       D("Oporni zidovi", "Vrste in odvodnjavanje.", """
Oporni zid prevzame pritisk zemljine. Vrste: **težnostni** (kamniti, betonski – stabilen zaradi lastne teže), **kotni AB** (L-oblika, teža zemljine na peti), kašte, gabioni, armirana zemljina, sidrani zidovi.

Preverjamo varnost proti **prevrnitvi**, **zdrsu** in **nosilnost tal**. Obvezna **drenaža** za zidom (drenažna cev, filtrski material, barbakane), sicer hidrostatični pritisk vode poruši zid.""",
         T("Izberi oporni zid", "Za zavarovanje brežine ob dovozu, višina 2,5 m, je malo prostora. Kaj predlagaš?", "»oporni zid«.", "oporni zid",
           ("Pogoji.", "Srednja višina, ozek prostor."),
           ("Izbira.", "Kotni AB zid (peta pod nasipom)."),
           ("Detajl.", "Drenaža za zidom, barbakane, temelj pod globino zmrzovanja.")))]),

    P(3, "gra_komunala_ceste", "Vodovod, kanalizacija in ceste", "Javni vodovod, vodohran, hidranti, kanalizacijski sistemi, čistilne naprave, cestno telo, prečni profil, vozišče.",
      "Infrastruktura naselij: oskrba z vodo, odvod odpadne vode in promet.",
      ["pozna zajem, pripravo in distribucijo pitne vode,", "pozna mešane in ločene kanalizacijske sisteme ter čiščenje odpadne vode,", "pozna sestavo cestnega telesa, prečni in vzdolžni profil ter odvodnjavanje."],
      "1. in 2. del pole, ustni izpit.",
      ["Kanalizacijo položiš nad vodovod.", "Prečnega nagiba vozišča (2,5 %) ne predvidiš.", "Zamenjaš obrabni in nosilni asfaltni sloj."],
      [D("Vodovod in kanalizacija", "Oskrba in odvod vode.", """
**Vodovod**: zajetje (izvir, vrtina) → priprava (filtracija, dezinfekcija s klorom ali UV) → **vodohran** (zaloga, tlak) → omrežje (krožno ali razvejano) → hidranti, priključki. Vodovod polagamo **nad** kanalizacijo in pod globino zmrzovanja.

**Kanalizacija**: mešani sistem (odpadna + meteorna) ali **ločeni** (sanitarna k čistilni napravi, meteorna v vodotok ali ponikanje). Jaški na lomih in na razdaljah. **Čistilna naprava**: mehansko (grablje, peskolov), biološko (aktivno blato), po potrebi kemično čiščenje.""",
         T("Mešani ali ločeni sistem", "Za novo naselje izberi kanalizacijski sistem in utemelji.", "»kanalizacija«, »sistem«.", "kanalizacija",
           ("Možnosti.", "Mešani ali ločeni."),
           ("Izbira.", "Ločeni sistem."),
           ("Utemeljitev.", "Čistilna naprava ni preobremenjena ob nalivih, meteorna voda ponikne."))),
       D("Ceste", "Cestno telo, profili, odvodnjavanje.", """
| Sloj (od zgoraj) | Namen |
| obrabni sloj (asfalt) | gladkost, odpornost |
| vezni sloj | |
| nosilni asfaltni sloj | razporedi obtežbo |
| tamponski sloj (drobljenec) | nosilnost, drenaža |
| posteljica, planum | utrjena podlaga |

**Prečni profil**: vozni pasovi, robni pas, bankina, jarek; prečni nagib 2,5 % za odtok. **Vzdolžni profil**: nivelete, vzponi, zaokrožitve. Odvodnjavanje: jarki, požiralniki, prepusti, drenaže.""",
         T("Višinska razlika vozišča", "Vozni pas je širok 3,25 m s prečnim nagibom 2,5 %. Za koliko je rob nižje od osi?", "»prečni nagib«.", "cesta; nagib",
           ("Formula.", "Δh = b · nagib."),
           ("Izračun.", "3,25 · 0,025 = 0,081 m."),
           ("Rezultat.", "≈ 8 cm.")))]),

    P(4, "gra_statika", "Statika", "Sile in momenti, ravnotežje, podpore, reakcije, notranje sile, diagrami prečnih sil in momentov, obtežbe.",
      "Statika izračuna sile, ki delujejo na nosilne konstrukcije.",
      ["sestavi in razstavi sile ter izračuna momente,", "izračuna reakcije prostoležečega nosilca in previsnega nosilca pri točkovni in enakomerni obtežbi,", "nariše diagrame prečnih sil in upogibnih momentov ter določi največji moment."],
      "2. del pole (izračun nosilca).",
      ["Enakomerno obtežbo ne nadomestiš z rezultanto na sredini.", "Napačen predznak momentov.", "Največji moment iščeš drugje kot tam, kjer je prečna sila nič."],
      [D("Reakcije", "Ravnotežne enačbe.", """
> **Ravnotežje:** ΣF_x = 0, ΣF_y = 0, ΣM = 0.

Podpore: nepomična (dve reakciji), pomična (ena), vpetje (dve reakciji in moment). Enakomerna obtežba q [kN/m] na dolžini l ima rezultanto Q = q · l v sredini.

Obtežbe: lastna teža, koristna (stanovanja 2 kN/m²), sneg, veter, potres.""",
         T("Reakcije nosilca z enakomerno obtežbo", "Prostoležeči nosilec l = 6 m, q = 10 kN/m. Reakcije in največji moment?", "»reakcije«, »moment«.", "nosilec",
           ("Rezultanta.", "Q = 60 kN v sredini."),
           ("Reakcije.", "A = B = 30 kN (simetrija)."),
           ("Največji moment.", "M = q l²/8 = 10 · 36/8 = 45 kNm."))),
       D("Notranje sile", "Prečne sile, momenti, diagrami.", """
**Prečna sila** V v prerezu = vsota navpičnih sil na eni strani prereza. **Upogibni moment** M = vsota momentov sil na eni strani.

- pri točkovni sili: diagram V se skokovito spremeni, M je lomljena črta,
- pri enakomerni obtežbi: V linearno, M parabola,
- **M_max je tam, kjer je V = 0**,
- previsni nosilec: največji moment v vpetju M = F · l (točkovna) ali q l²/2.""",
         T("Moment točkovne sile", "Prostoležeči nosilec 5 m, sila 20 kN na razdalji 2 m od A. Reakcije in M pod silo?", "»točkovna sila«, »moment«.", "notranje sile",
           ("Reakcija B.", "B · 5 = 20 · 2 → B = 8 kN."),
           ("Reakcija A.", "A = 12 kN."),
           ("Moment pod silo.", "M = A · 2 = 24 kNm.")))]),

    P(4, "gra_trdnost", "Trdnost in dimenzioniranje", "Napetosti, tlačni in natezni elementi, upogib, odpornostni moment, dimenzioniranje lesenih in jeklenih nosilcev, uklon.",
      "Iz notranjih sil izračunamo napetosti in izberemo prerez.",
      ["izračuna normalne napetosti pri nategu in tlaku,", "izračuna upogibne napetosti z odpornostnim momentom in dimenzionira nosilec,", "pozna uklon tlačenih palic in lastnosti gradiv (les, jeklo, beton)."],
      "2. del pole (dimenzioniranje).",
      ["Odpornostni moment pravokotnika b·h²/6 zamenjaš z b²·h/6.", "Enote: kNm v Nmm (× 10⁶).", "Uklona vitkega stebra ne preveriš."],
      [D("Napetosti", "Nateg, tlak, upogib.", """
> **Nateg/tlak:** σ = N/A. **Upogib:** σ = M/W; pravokotnik W = b · h²/6; krog W = π d³/32.

Pogoj: σ ≤ σ_dop (ali f_d po Evrokodu). Les C24: f_m ≈ 24 MPa (karakteristična); jeklo S235: f_y = 235 MPa.

**Uklon**: vitek tlačen steber se ukloni pred dosegom trdnosti; nevarnost raste z dolžino in podajnostjo podpor (uklonska dolžina).""",
         T("Dimenzioniraj leseni tram", "Tram M = 12 kNm, dopustna napetost 10 MPa, širina b = 12 cm. Potrebna višina?", "»dimenzioniraj«, »odpornostni moment«.", "upogib; W",
           ("Potreben W.", "W = M/σ = 12·10⁶ Nmm / 10 = 1,2·10⁶ mm³."),
           ("Višina.", "h = √(6W/b) = √(6 · 1,2·10⁶/120) ≈ 245 mm."),
           ("Izbira.", "12/26 cm."))),
       D("Gradiva", "Les, jeklo, beton.", """
| Gradivo | Lastnosti | Uporaba |
| les | lahek, dober v nategu in tlaku vzdolž vlaken, gorljiv, vlaga | ostrešja, stropovi, lepljen lameliran les |
| jeklo | velika trdnost, duktilno, korozija, požar | hale, mostovi, armatura |
| beton | dober v tlaku, slab v nategu | z armaturo: AB konstrukcije |
| opeka | tlak, toplotna akumulacija | nosilne stene |""",
         T("Izberi gradivo", "Za streho hale razpona 30 m izberi nosilno gradivo.", "»izberi gradivo«.", "gradiva",
           ("Zahteve.", "Velik razpon, majhna teža."),
           ("Možnosti.", "Jeklena paličja ali lepljen lameliran les."),
           ("Utemelji.", "Velika nosilnost glede na težo, hitra montaža.")))]),
]
