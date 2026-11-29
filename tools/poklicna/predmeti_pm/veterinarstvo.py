# Veterinarstvo kot drugi predmet poklicne mature (veterinarski tehnik), po predmetnem izpitnem
# katalogu in poročilu DPK 2026: pisni izpit 40 % (izpitna pola 1: 20 nalog zaprtega tipa;
# izpitna pola 2: 4 strukturirane naloge po 5 točk), ustni izpit 60 %.
from predmeti_pm import P, D, T

PREDMET = dict(
    ime="Veterinarstvo",
    rod="veterinarstva",
    osnova="biologija",
    opis="Veterinarstvo kot drugi predmet poklicne mature za veterinarske tehnike: anatomija in fiziologija živali, zdravstveno varstvo in bolezenska stanja, parazitologija, veterinarska tehnologija (klinični postopki, zdravila, laboratorij) ter higiena živil in zoonoze.",
    kartica="Drugi predmet za veterinarske tehnike: anatomija živali, bolezni, paraziti, klinični postopki, zdravila, higiena živil.",
    sklopi={
        1: ("Telo živali", "Anatomija in fiziologija domačih živali."),
        2: ("Bolezenska stanja in paraziti", "Kužne in nekužne bolezni, parazitologija, zoonoze."),
        3: ("Veterinarska tehnologija", "Klinični pregled, zdravila, asistenca, laboratorij in higiena."),
    },
    meta=[("2", "Izpitni poli"), ("40 %", "Pisno"), ("60 %", "Ustno"), ("2.", "Predmet PM")],
    izpit=[
        "Veterinarstvo je <strong>drugi predmet</strong> poklicne mature v programu <strong>veterinarski tehnik</strong>. Pisni izpit šteje <strong>40 %</strong>, ustni <strong>60 %</strong>.",
        "<strong>Izpitna pola 1</strong>: 20 nalog zaprtega in kratkega tipa iz vseh področij. <strong>Izpitna pola 2</strong>: 4 strukturirane naloge po 5 točk ob primeru živali (bolezensko stanje, parazit, postopek, izračun odmerka). Dovoljeno je žepno računalo.",
        "<strong>Ustni izpit</strong> (60 %): vprašanja s področij bolezenskih stanj, parazitologije in veterinarske tehnologije, pogosto ob preparatu, instrumentu ali primeru.",
    ],
    pole_opis="Vadbene pole v zgradbi poklicne mature: izpitna pola 1 z 20 nalogami in izpitna pola 2 s štirimi strukturiranimi nalogami.",
    katalog=("Predmetni izpitni katalog za poklicno maturo, veterinarstvo", "https://www.ric.si/poklicna-matura/predmeti/drugi-predmet/"),
    dodatek=" Dovoljeno je žepno računalo.",
)

POGLAVJA = [
    P(1, "vet_anatomija", "Anatomija in fiziologija živali", "Celica in tkiva, okostje, mišice, prebavila prežvekovalcev in enoželodčnih živali, dihala, srce in obtok, sečila, spolovila.",
      "Za razumevanje bolezni moraš poznati zdravo telo.",
      ["pozna zgradbo in delovanje organskih sistemov domačih živali,", "primerja prebavila prežvekovalcev, konja, prašiča, psa in mačke ter ptic,", "pozna normalne vrednosti telesne temperature, srčnega utripa in dihanja."],
      "obe poli in ustni izpit.",
      ["Vamp zamenjaš s siriščnikom (pravi želodec).", "Konj nima žolčnika – pozabiš.", "Normalno temperaturo psa (38–39 °C) imaš za vročino."],
      [D("Organski sistemi", "Okostje, obtok, dihala.", """
- **okostje**: lobanja, hrbtenica (vratna, prsna, ledvena, križnica, repna vretenca), prsni koš, okončine,
- **srce in obtok**: štirje prekati in preddvori, mali in veliki krvni obtok,
- **dihala**: nos, grlo, sapnik, pljuča; ptice imajo zračne vrečke,
- **sečila**: ledvici, sečevoda, mehur, sečnica,
- **spolovila**: brejost – mačka in pes ~63 dni, svinja 114, ovca in koza ~150, krava ~280, kobila ~340 dni.

| Žival | Temperatura (°C) | Utrip (/min) | Dihanje (/min) |
| pes | 38–39 | 70–120 | 10–30 |
| mačka | 38–39,2 | 120–180 | 20–30 |
| govedo | 38–39 | 60–80 | 10–30 |
| konj | 37,5–38 | 28–40 | 8–16 |""",
         T("Oceni vitalne znake", "Pes ima 39,8 °C, utrip 140/min, dihanje 40/min. Oceni.", "»vitalni znaki«.", "vitalni znaki",
           ("Temperatura.", "Povišana (normalno do 39 °C)."),
           ("Utrip in dihanje.", "Povišana."),
           ("Sklep.", "Vročina – možna okužba ali bolečina; obvesti veterinarja.")))
       , D("Prebavila", "Prežvekovalci in enoželodčne živali.", """
**Prežvekovalci** (govedo, ovca, koza) imajo štiri dele želodca: **vamp** (mikrobna fermentacija celuloze), **kapica**, **prebiralnik** (vsrkavanje vode), **siriščnik** (pravi želodec z encimi). Prežvekovanje, nastajanje plinov (napenjanje ob napaki v krmi).

**Enoželodčne**: pes in mačka (mesojedi, kratko črevo), prašič (vsejed), **konj** (enoželodčni rastlinojed, velika slepo črevo za fermentacijo, nima žolčnika, ne more bruhati – kolike). **Ptice**: golša, žlezni in mišični želodec, kloaka.""",
         T("Pojasni napenjanje", "Krava je po paši na mladi detelji napihnjena na levi strani. Kaj se je zgodilo?", "»napenjanje«, »vamp«.", "prežvekovalci",
           ("Organ.", "Vamp na levi strani."),
           ("Vzrok.", "Penasto vrenje mlade metuljnice, plini se ne izločijo."),
           ("Ukrep.", "Takoj veterinar; sredstva proti penjenju, sonda ali trokar.")))]),

    P(2, "vet_bolezenska_stanja", "Bolezenska stanja", "Vnetje, vročina, šok, dehidracija, bolezni prebavil, dihal, kože, presnovne bolezni, kužne bolezni in cepljenja.",
      "Prepoznavanje bolezenskih znakov in pomoč veterinarju.",
      ["pozna splošna bolezenska stanja (vnetje, vročina, šok, dehidracija),", "pozna pogoste bolezni domačih živali in njihove znake,", "pozna kužne bolezni, cepilne sheme in ukrepe ob prijavljivih boleznih."],
      "obe poli in ustni izpit.",
      ["Pasjo kugo zamenjaš s steklino.", "Mlečno vročico pripišeš okužbi (je pomanjkanje kalcija).", "Prijavljive bolezni ne javiš."],
      [D("Splošna stanja in bolezni", "Vnetje, šok, presnovne bolezni.", """
**Vnetje**: rdečina, oteklina, vročina, bolečina, motena funkcija. **Šok**: blede sluznice, podaljšan kapilarni čas (> 2 s), hiter šibek utrip, hladne okončine. **Dehidracija**: kožna guba se počasi vrača, suhe sluznice.

| Bolezen | Vrsta | Znaki |
| mlečna vročica (hipokalcemija) | krave po telitvi | ležanje, nizka temperatura |
| ketoza | krave v laktaciji | vonj po acetonu, manj mleka |
| kolike | konj | brcanje proti trebuhu, valjanje |
| dilatacija in zasuk želodca | veliki psi | napet trebuh, neuspešno bruhanje – nujno |
| sladkorna bolezen | psi, mačke | žeja, pogosto uriniranje |""",
         T("Prepoznaj nujno stanje", "Doga po obroku slini, poskuša bruhati, trebuh je napet. Kaj sumiš?", "»nujno stanje«.", "zasuk želodca",
           ("Znaki.", "Neuspešno bruhanje, napet trebuh, velik pes po obroku."),
           ("Sum.", "Dilatacija in zasuk želodca."),
           ("Ukrep.", "Takoj veterinar, operacija; pripravi kirurško sobo.")))
       , D("Kužne bolezni in cepljenje", "Virusne, bakterijske, prijavljive.", """
| Bolezen | Vrsta | Pomen |
| steklina | vse sesalce, zoonoza | obvezno cepljenje psov |
| pasja kuga, parvoviroza | psi | cepljenje mladičev |
| mačji kugi (panlevkopenija), kihavica | mačke | cepljenje |
| afriška prašičja kuga | prašiči | prijavljiva, ni cepiva |
| slinavka in parkljevka, aviarna influenca | govedo, perutnina | prijavljive |
| bruceloza, tuberkuloza | govedo | zoonozi, nadzor |

Cepljenje mladičev psov: 6–8 tednov, ponovitve na 3–4 tedne do 16 tednov, nato letno; steklina po predpisih (Slovenija od 12. tedna, nato po shemi).""",
         T("Cepilna shema", "Lastnik ima 8 tednov starega mladiča. Kakšno cepljenje mu svetuješ?", "»cepljenje«.", "cepljenje",
           ("Prvo cepljenje.", "Kombinirano (kuga, parvoviroza, hepatitis)."),
           ("Ponovitve.", "Na 3–4 tedne do 16. tedna."),
           ("Steklina in čip.", "Po predpisu od 12 tednov; mikročip in vpis v register.")))]),

    P(2, "vet_parazitologija", "Parazitologija", "Notranji in zunanji zajedavci, razvojni krogi, diagnostika, razglistenje, zoonoze.",
      "Zajedavci so pogosti; nekateri se prenašajo na človeka.",
      ["pozna glavne notranje zajedavce (glisti, trakulje, metljaji, praživali) in njihove razvojne kroge,", "pozna zunanje zajedavce (bolhe, klopi, uši, garje) in bolezni, ki jih prenašajo,", "izvede osnovno koprološko preiskavo in svetuje o razglistenju."],
      "obe poli in ustni izpit (preparat).",
      ["Pasja trakulja (Echinococcus) ni nevarna človeku – napaka.", "Razglistenje enkrat za vedno.", "Pri bolhah zdraviš samo žival, ne okolja."],
      [D("Notranji zajedavci", "Glisti, trakulje, metljaji, praživali.", """
| Zajedavec | Gostitelj | Pomen |
| Toxocara (glista) | pes, mačka | mladiči, zoonoza (otroci) |
| Echinococcus (trakulja) | pes, lisica; vmesni gostitelj človek, ovca | ciste v jetrih – nevarna zoonoza |
| Dipylidium (trakulja) | pes, mačka, prek bolh | |
| veliki metljaj | prežvekovalci, prek polžkov | jetra |
| Toxoplasma (praživali) | mačka (končni gostitelj) | nevarnost za nosečnice |
| kokcidije, Giardia | mladiči | driske |

**Razvojni krog**: končni gostitelj (spolna oblika), vmesni gostitelj (ličinke). **Koprološka preiskava**: flotacija (jajčeca lahko plavajo v nasičeni raztopini), sedimentacija za metljaje.""",
         T("Pot okužbe", "Kako se pes okuži z Dipylidium caninum in kako preprečiš?", "»razvojni krog«.", "trakulje",
           ("Vmesni gostitelj.", "Bolha."),
           ("Okužba.", "Pes pri lizanju pogoltne okuženo bolho."),
           ("Preprečevanje.", "Zaščita pred bolhami + prazikvantel.")))
       , D("Zunanji zajedavci", "Bolhe, klopi, garje.", """
- **bolhe**: srbenje, alergijski dermatitis, prenašajo trakuljo; zdravljenje živali in okolja (jajčeca v preprogah),
- **klopi**: prenašajo boreliozo, babeziozo (pasja malarija), klopni meningoencefalitis; odstranjevanje s pinceto, repelenti,
- **uši** in **puhojedi**,
- **garje** (Sarcoptes – nalezljive tudi za človeka, Demodex – v mešičkih), ušesni pršici (Otodectes),
- diagnostika: kožni ostrg, pregled dlake, glavnik za bolhe.""",
         T("Svetuj ob bolhah", "Mačka ima bolhe, v stanovanju živi še pes. Kaj svetuješ?", "»bolhe«, »svetovanje«.", "bolhe",
           ("Živali.", "Zdravljenje vseh živali v gospodinjstvu (spot-on, ogrlica)."),
           ("Okolje.", "Sesanje, pranje ležišč, sprej za okolje."),
           ("Trakulja.", "Razglistenje proti Dipylidium.")))]),

    P(3, "vet_klinicni_postopki", "Veterinarska tehnologija in klinični postopki", "Sprejem in fiksacija živali, klinični pregled, aplikacija zdravil, odmerjanje, asistenca pri operaciji, sterilizacija.",
      "Veterinarski tehnik pomaga veterinarju pri pregledih, zdravljenju in operacijah.",
      ["varno fiksira živali in izvede osnovni klinični pregled,", "pozna načine aplikacije zdravil in izračuna odmerek,", "pripravi kirurški poseg: sterilizacija, asepsa, priprava živali in instrumentov."],
      "obe poli (izračun odmerka) in ustni izpit.",
      ["Odmerek v mg/kg pretvoriš v mL brez koncentracije.", "Intravensko daš zdravilo, namenjeno za podkožno.", "Sterilen instrument odložiš na nesterilno površino."],
      [D("Pregled in zdravila", "Fiksacija, aplikacija, odmerjanje.", """
Fiksacija: povodec, nagobčnik, brisača za mačko, stiskalnica za govedo; varnost osebja.

Klinični pregled: anamneza, splošno stanje, temperatura (rektalno), utrip, dihanje, sluznice in kapilarni čas, bezgavke, avskultacija.

Aplikacija: per os (skozi usta), **s.c.** (podkožno – v kožno gubo), **i.m.** (v mišico), **i.v.** (v veno), lokalno (koža, oko, uho).

> **Volumen zdravila [mL]** = odmerek [mg/kg] · masa [kg] / koncentracija [mg/mL].""",
         T("Izračunaj odmerek", "Pes 24 kg, zdravilo 5 mg/kg, koncentracija 50 mg/mL. Koliko mL?", "»odmerek«, »mL«.", "odmerjanje",
           ("Potrebna količina.", "5 · 24 = 120 mg."),
           ("Volumen.", "120/50 = 2,4 mL."),
           ("Preverba.", "Pot aplikacije po navodilu (npr. s.c.).")))
       , D("Asistenca pri posegih", "Asepsa, sterilizacija, anestezija.", """
- **sterilizacija** instrumentov: avtoklav (para 121–134 °C), pakiranje in označevanje,
- **asepsa**: kirurško umivanje rok, sterilne rokavice, halja, kirurško polje (britje, razkuževanje),
- **priprava živali**: tešča (12 h brez hrane), venska kanila, premedikacija, anestezija (inhalacijska, injekcijska), spremljanje (utrip, dihanje, SpO₂, temperatura),
- **po operaciji**: ogrevanje, spremljanje prebujanja, nega rane, ovratnik.""",
         T("Pripravi kastracijo mačke", "Opiši pripravo mačke na kastracijo.", "»priprava na operacijo«.", "asistenca",
           ("Pred posegom.", "Tešča, pregled, tehtanje."),
           ("Anestezija in polje.", "Premedikacija, kanila, britje in razkuževanje trebuha."),
           ("Med in po.", "Monitoring, ogrevanje, nadzor prebujanja.")))]),

    P(3, "vet_laboratorij_higiena", "Laboratorij, higiena živil in zoonoze", "Odvzem vzorcev, krvna slika, urin, mikroskopiranje, higiena živil živalskega izvora, zoonoze, dobrobit živali, zakonodaja.",
      "Laboratorijska diagnostika in javno zdravje.",
      ["odvzame in pripravi vzorce krvi, urina, blata in kože,", "pozna osnovne laboratorijske preiskave in njihovo razlago,", "pozna higieno živil živalskega izvora, zoonoze in predpise o dobrobiti in identifikaciji živali."],
      "obe poli in ustni izpit.",
      ["Kri za krvno sliko v epruveti brez antikoagulanta (EDTA).", "Vzorec brez oznake živali in datuma.", "Salmonelozo ne povežeš z jajci in perutnino."],
      [D("Laboratorij", "Vzorci in preiskave.", """
| Preiskava | Vzorec | Kaj izvemo |
| krvna slika | kri v EDTA epruveti | eritrociti, levkociti, hematokrit, trombociti |
| biokemija | serum (epruveta brez antikoagulanta) | jetra, ledvice, glukoza |
| urin | sterilno (cistocenteza) ali spontano | gostota, pH, kristali, beljakovine |
| blato | sveže | jajčeca zajedavcev (flotacija) |
| kožni ostrg | koža | garje |

Vzorec vedno označi (žival, lastnik, datum, vrsta vzorca), pravilno shrani in hitro dostavi.""",
         T("Pripravi vzorec krvi", "Veterinar naroči krvno sliko in biokemijo. Kako pripraviš epruvete?", "»vzorec«.", "laboratorij",
           ("Krvna slika.", "EDTA epruveta (vijolična), nežno obračaj."),
           ("Biokemija.", "Epruveta brez antikoagulanta, centrifugiranje za serum."),
           ("Označevanje.", "Ime živali, lastnik, datum, ura.")))
       , D("Higiena živil in zoonoze", "Javno zdravje.", """
**Zoonoze** se prenašajo med živalmi in človekom: steklina, salmoneloza (jajca, perutnina), kampilobakterioza, listerioza, toksoplazmoza, ehinokokoza, trihineloza (divji prašič), bruceloza, tuberkuloza.

**Higiena živil**: nadzor klanja (pregled pred in po zakolu), hladna veriga, sledljivost, HACCP. Uradni veterinarji (UVHVVR).

**Zakonodaja**: identifikacija (ušesne znamke govedi, mikročip psov), register, dobrobit živali (Zakon o zaščiti živali), ravnanje z živalskimi stranskimi proizvodi.""",
         T("Preprečevanje zoonoze", "Lovec ustreli divjega prašiča. Kaj mora storiti pred uživanjem mesa?", "»zoonoza«, »divjačina«.", "trihineloza",
           ("Nevarnost.", "Trihineloza."),
           ("Ukrep.", "Vzorec mišičnine na preiskavo na trihine."),
           ("Uporaba.", "Meso šele po negativnem izvidu; dobro toplotno obdelano.")))]),
]
