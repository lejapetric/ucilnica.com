LETO, ROK, DATUM = 2023, "jesenski", "sobota, 26. avgust 2023"
RIC = {
    1: "https://www.ric.si/mma/M232-451-1-1.pdf/20240329103618/?m=1711704978",
    2: "https://www.ric.si/mma/M232-451-1-2.pdf/20240329103619/?m=1711704978",
    "ocenjevanje": "https://www.ric.si/mma/M232-451-1-3.pdf/20240329103620/?m=1711704978",
}

POLA1 = [
    N(["temeljni_pojmi", "baze"],
      "Slika prikazuje 17 objektov, ki se med seboj razlikujejo po različnih lastnostih. Na podlagi lastnosti definirajte tri različne atribute entitete *objekt*.",
      [P(None, "", slika=opis("Pravokotnik, v katerem je 17 zvezd: različno velikih, različnih odtenkov sive (od svetle do črne), z različnim številom krakov (pet, šest …), nekatere imajo v sredini piko ali manjšo zvezdo.")),
       P(1, "", [
           ("!Atributi: odtenek sivine, število krakov, velikost (ali položaj na sliki, vzorec v sredini)", "Atribut mora temeljiti na lastnosti, po kateri se objekti razlikujejo."),
       ])]),

    N(["druzbeni_vidiki"],
      "Kdaj lahko uporaba pametnega telefona kaže znake odvisnosti oz. zasvojenosti? Opišite primer in ga utemeljite.",
      [P(1, "", [
           ("!Ko uporabnik vsako minuto preverja, ali je dobil novo sporočilo.", "Neprestano preverjanje onemogoča zbrano, neprekinjeno delo; uporabnik telefona ne more odložiti, tudi ko bi to želel."),
       ])]),

    N(["zgradba_racunalnika"],
      "V čem je bistvena prednost računalnikov z von Neumannovo arhitekturo v primerjavi z računalniki, ki so obstajali pred tem?",
      [P(1, "", [
           ("!Program je shranjen v pomnilniku (skupaj s podatki).", "Prej so računalnik za novo nalogo fizično preklopili ali prevezali; zdaj le naložimo drug program."),
       ])]),

    N(["slika", "zapis_podatkov"],
      "V barvnem modelu RGB TrueColor uporabljamo po 8 bitov za vsako barvno komponento. Butalci so se odločili rdeči barvi nameniti 6 bitov, modri 7 bitov in zeleni 11 bitov. "
      "Župan je ponosno izjavil: »Na ta način lahko prikažemo več barv kot v običajnem barvnem modelu RGB!« Ali je njegova izjava pravilna? Utemeljite odgovor.",
      [P(1, "", [
           ("2^6 · 2^7 · 2^11 = 2^{24}", ""),
           ("2^8 · 2^8 · 2^8 = 2^{24}", ""),
           ("!Ne, v obeh modelih je enako barv (2^{24}), saj je skupno število bitov 24.", ""),
       ])]),

    N(["temeljni_pojmi", "zapis_podatkov"],
      "Digitalna ura, ki je videti kot analogna, deluje tako, da se vsako sekundo kliče funkcija `Prikazi(cas)`, ki glede na parameter cas premakne kazalce na uri. Ali gre za analogno ali digitalno predstavitev podatkov? Utemeljite odgovor.",
      [P(1, "", [
           ("!Digitalno.", "Čas se posodablja v diskretnih korakih (vsako sekundo), ne zvezno; kazalci so le način prikaza."),
       ])]),

    N(["vloga_it"],
      "Podjetji Alef in Bet se ukvarjata s spletnim oglaševanjem in imata približno enak tržni delež. Pri Alefu so želeli za četrtino povečati dnevno število ogledov spletišča. Prenovo so zaključili v enem mesecu; po pol leta se je število ogledov povečalo za tretjino. "
      "Pri Betu so si zastavili enak cilj. Prenovo so zaključili v dveh tednih; po pol leta se je število ogledov povečalo za četrtino.",
      [P(2, "Primerjajte najprej učinkovitost in nato uspešnost prenove spletišča med podjetjema.", [
           ("!Učinkovitost: Bet je bil učinkovitejši, ker je cilj dosegel v krajšem času (z manj viri).", "Učinkovitost je razmerje med vloženimi viri in rezultatom."),
           ("!Uspešnost: obe podjetji sta enako uspešni, ker sta obe dosegli cilj (vsaj četrtino več ogledov).", "Uspešnost pove, ali smo dosegli zastavljeni cilj."),
       ])]),

    N(["programska_oprema"],
      "Peter Zmeda je kupil računalnik brez operacijskega sistema, ker je bil cenejši. Ko ga je doma vklopil, je ugotovil, da je računalnik neuporaben.",
      [P(1, "Pomagajte Petru in razložite, kaj je naloga operacijskega sistema.", [
           ("!Premošča vrzel med strojno opremo in programi ter uporabniškim programom dodeljuje vire (procesor, pomnilnik, naprave).", ""),
       ]),
       P(1, "Opišite postopek nalaganja operacijskega sistema ob vklopu računalnika.", [
           ("!Procesor začne izvajati program v bralnem (nehlapljivem) pomnilniku (BIOS/UEFI), ki naloži operacijski sistem z diska (ali omrežja) v delovni pomnilnik in ga zažene.", ""),
       ])]),

    N(["druzbeni_vidiki", "zapis_podatkov"],
      "V podjetju ButArh imata strežnika Jupiter in Venera vsak svojo podatkovno bazo. Ob koncu delovnega dne skrbnik Peter na strežniku Saturn ročno naredi varnostno kopijo obeh baz in Saturn odklopi iz omrežja. Do novega delovnega dne se bazi ne spreminjata več. "
      "Zjutraj je bil Peter opozorjen na morebiten vdor hekerjev, zato je primerjal velikosti:",
      [P(None, "", slika=tabela(["Strežnik", "Velikost varnostne kopije", "Velikost trenutnega stanja"], [
           ["Venera", "13259864215 B", "13259864215 B"], ["Jupiter", "17559864978 B", "17559865578 B"]])),
       P(1, "Ali lahko Peter na podlagi primerjanja velikosti zaključi, da so hekerji spreminjali podatke v bazah? Odgovor utemeljite.", [
           ("!Za Jupiter da: baza se je spremenila (razlika 600 B), čeprav se ponoči ne bi smela.", ""),
           ("!Za Venero ne moremo sklepati, da je nedotaknjena: podatke je mogoče spremeniti, ne da bi se velikost spremenila.", ""),
       ]),
       P(1, "Peter je velikost baze na Veneri zapisal na krajši način kot 12,35, vendar ne ve, katero predpono enote B mora uporabiti: Gi ali G. Pomagajte mu in utemeljite odgovor.", [
           ("13 259 864 215 / 2^{30} ≈ 12,35", "1 GiB = 2^{30} B = 1 073 741 824 B"),
           ("!GiB", "Z G (10^9) bi zapisal 13,26 GB."),
       ])]),

    N(["temeljni_pojmi"],
      "Butalci vsako nedeljsko popoldne pod vaško lipo igrajo igro Vleci karto z osnovnim kompletom 52 kart (13 kart v vsaki od štirih barv).",
      [P(1, "Koliko informacije je dobil župan, ko je videl peka iz kompleta izvleči srčevega kralja? Utemeljite z računom.", [
           ("p = 1/52", ""),
           ("!I = log_{2} 52 ≈ 5,70 bita", ""),
       ]),
       P(1, "V novi igri s celotnim kompletom je policaj izvlekel najprej pikovega in takoj zatem še križevega asa. Koliko informacije je dobil župan? Utemeljite z računom.", [
           ("p = 1/52 · 1/51", "Druga karta je izvlečena iz 51 preostalih."),
           ("!I = log_{2} 52 + log_{2} 51 ≈ 5,70 + 5,67 = 11,37 bita", ""),
       ])]),

    N(["programiranje"],
      "Peter Zmeda je našel listek z ukazi, ki jih je izvedel z računalnikom.",
      [P(2, "Napišite vrednosti spremenljivk k, p in t po izvršitvi ukazov.", [
           ("p = 3^4 = 81", ""),
           ("t = int(81/6 + 0,55) = int(14,05) = 14", ""),
           ("k = 14 % 10 = 4", ""),
           ("p = 4 // 2 = 2", ""),
           ("t = 28 % 3 = 1", ""),
           ("!k = 4, p = 2, t = 1", ""),
       ], slika=koda('''
          >>> p = 3**4
          >>> t = int(p/6+0.55)
          >>> k = t%(t-4)
          >>> p = k//(t-12)
          >>> t = (k*7)%3''')),
       P(1, "Zapišite celoten izpis spodnjega programa.", [
           ("x = 3, y = 3 → 3^3 % 5 = 27 % 5 = 2", ""),
           ("!Rezultat je: 2 !", "print loči argumente s presledkom."),
       ], slika=koda('''
          x = 4
          y = 3
          x = y
          print("Rezultat je:", (x**y) % 5, "!")'''))]),

    N(["zapis_podatkov"],
      "Butalska mladina se prepira, katera glasbena skupina je bolj popularna: lokalna skupina 77777 ali skupina ABBA. Sklenili so, da popularnost skupine predstavlja kar njeno ime: popularnost skupine 77777 je 77777_{8}, skupine ABBA pa ABBA_{16}.",
      [P(2, "Pomagajte butalskim otrokom izračunati, katera skupina je popularnejša. Utemeljite odgovor.", [
           ("ABBA_{16} = 10·16^3 + 11·16^2 + 11·16 + 10 = 43 962", ""),
           ("77777_{8} = 8^5 − 1 = 32 767", ""),
           ("!ABBA je popularnejša.", ""),
       ]),
       P(1, "V Tepanjah so ustanovili skupino 10, katere popularnost je 10_{s}. Kakšen je najmanjši s, da bo skupina 10 najpopularnejša od vseh treh? Utemeljite odgovor.", [
           ("10_{s} = s", ""),
           ("!s = 43 963", "Prvo število, večje od 43 962."),
       ])]),

    N(["zapis_podatkov", "zgradba_racunalnika"],
      "Butalci so razvili procesor, ki računa s števili v desetiškem znanstvenem zapisu m e e (vrednost m · 10^e), pri čemer sta m in e celi števili, 0 ≤ m < 1000 in 0 ≤ e < 4, prva števka osnove pa mora biti večja od nič (osnova 012 je neveljavna, 903 pa veljavna).",
      [P(1, "Kako z znanstvenim zapisom zapišemo število a = 456?", [("!456e0", "")]),
       P(1, "Kako zapišemo število b = 123 000?", [("!123e3", "123 · 10^3")]),
       P(1, "Kako z znanstvenim zapisom zapišemo vsoto števil a in b?", [
           ("a + b = 123 456", "Za zapis bi potrebovali 6 števk osnove, na voljo pa so le 3."),
           ("!123e3 (= b)", "Spodnje števke se izgubijo; vsota je enaka b."),
       ])]),

    N(["baze"],
      "Dan je model E-R, ki opisuje obiske strank pri serviserjih, ki popravljajo njihove avtomobile: entiteti STRANKA in SERVISER sta povezani z razmerjem mnogo : mnogo. Stranka lahko izbere serviserja; ker lahko serviser zboli ali zamenja podjetje, lahko stranka zamenja serviserja.",
      [P(2, "Napišite štiri atribute za stranko in štiri atribute za serviserja ter določite primarna ključa.", [
           ("!STRANKA: EMŠO (PK), ime, priimek, datum rojstva", ""),
           ("!SERVISER: id_serviserja (PK), ime, priimek, področje", ""),
       ]),
       P(2, "Ustrezno razrešite števnost mnogo : mnogo. V novem diagramu zapišite vse primarne in tuje ključe pri vseh entitetah.", [
           ("@slika", entitete(("STRANKA", ["#EMŠO", "ime", "priimek", "datum_rojstva"]),
                               ("OBISK", ["#id_obiska", "→EMŠO_stranke", "→id_serviserja", "datum"]),
                               ("SERVISER", ["#id_serviserja", "ime", "priimek", "področje"]),
                               razmerja=["STRANKA 1 : M OBISK", "SERVISER 1 : N OBISK"])),
           ("!Nova entiteta OBISK s PK id_obiska in tujima ključema EMŠO_stranke in id_serviserja; STRANKA in SERVISER tujih ključev nimata.", ""),
       ])]),

    N(["omrezja", "zapis_podatkov"],
      "Peter Zmeda je v računalniški učilnici našel listek, na katerem sta bili napisani števili `A1-34-1C-D8-B4-F0` in `9C00:0000:0000:0000:BF10:0005:1000:00F2`.",
      [P(1, "V katerem številskem sistemu sta zapisani števili? Utemeljite odgovor.", [
           ("!V šestnajstiškem.", "Vsebujeta števke 0–9 in črke A–F."),
       ]),
       P(1, "Koliko bitov zasede binarno zapisano število A1-34-1C-D8-B4-F0? Utemeljite odgovor.", [
           ("12 šestnajstiških števk · 4 biti", ""),
           ("!48 bitov", ""),
       ]),
       P(2, "Kje v računalniških omrežjih srečamo ti števili? Opišite njuno vlogo.", [
           ("!A1-34-1C-D8-B4-F0: naslov MAC, fizični (strojni) naslov omrežne kartice, za dostavo okvirjev v lokalnem omrežju.", ""),
           ("!9C00:…:00F2: naslov IPv6, naslov naprave v internetu, za usmerjanje paketov med omrežji.", ""),
       ]),
       P(1, "Metka je rekla, da se eno od teh števil lahko zapiše krajše. Izvedite okrajšavo.", [
           ("!9C00::BF10:5:1000:F2", "Zaporedje ničelnih skupin nadomestimo z ::, vodilne ničle izpustimo."),
       ])]),

    N(["programiranje", "algoritem"],
      "Tabele imajo lahko lastnosti: naraščajoča urejenost (npr. [18, 48, 89, 95]), padajoča urejenost (npr. [78, 65, 18, 6]) in dvosmerna (bitonična) urejenost: vrednosti najprej padajo in nato naraščajo ([78, 65, 18, 6, 20, 74]) ali obrnjeno ([6, 20, 74, 78, 65, 18]). Peter mora napisati funkcije, ki preverjajo te lastnosti.",
      [P(1, "Dopolnite funkcijo `narascajoca(tabela)`, ki vrne True, če je tabela urejena naraščajoče, sicer False.", [
           ("@koda", '''def narascajoca(tabela):
    for i in range(1, len(tabela)):
        if tabela[i - 1] >= tabela[i]:
            return False
    return True''', "Zadošča en par, ki ne narašča, da vrnemo False. Prazna ali enoelementna tabela je urejena."),
       ]),
       P(1, "Dopolnite funkcijo `padajoca(tabela)`.", [
           ("@koda", '''def padajoca(tabela):
    for i in range(1, len(tabela)):
        if tabela[i - 1] <= tabela[i]:
            return False
    return True''', ""),
       ]),
       P(1, "Dopolnite funkcijo `urejena(tabela)`, ki vrne True, če je tabela urejena naraščajoče ali padajoče.", [
           ("@koda", '''def urejena(tabela):
    return narascajoca(tabela) or padajoca(tabela)''', ""),
       ]),
       P(2, "Dopolnite funkcijo `dvosmerna(tabela)`, ki vrne True, če je tabela dvosmerno urejena.", [
           (None, "Tabelo razdelimo na dva dela: smer se sme zamenjati največ enkrat."),
           ("@koda", '''def dvosmerna(tabela):
    menjav = 0
    for i in range(2, len(tabela)):
        prej = tabela[i - 1] > tabela[i - 2]     # je prej naraščalo?
        zdaj = tabela[i] > tabela[i - 1]
        if prej != zdaj:
            menjav += 1
    return menjav <= 1''', "Štejemo, kolikokrat se smer spremeni. Za [78, 65, 18, 6, 20, 74] se spremeni enkrat."),
       ])]),
]

# ---------------------------------------------------------------- izpitna pola 2
POLA2 = [
    N(["temeljni_pojmi"],
      "Kognitivna hierarhija ali informacijska piramida vsebuje pojme modrost, informacija, podatki in znanje. Modrost je najvišja stopnja, ki lahko prinese pravilno odločanje v dani situaciji.",
      [P(2, "Dopolnite informacijsko piramido (pod modrostjo) tako, da bodo pojmi ustrezno hierarhično urejeni.", [
           ("!modrost → znanje → informacije → podatki (od vrha proti dnu)", "Podatki so osnova; z obdelavo in razumevanjem nastanejo informacije, iz njih znanje."),
       ]),
       P(2, "Peter je na spletni strani prodajalne zagledal napis: »VELIKA PRILOŽNOST ZA VAS / ČRNI PETEK, 12. 5. / VSE –50 %«. Poiščite štiri različne podatke in za vsakega zapišite, kakšno informacijo je Peter dobil.", [
           ("!črni petek: poseben dan razprodaj", ""),
           ("!12. 5.: datum razprodaje", ""),
           ("!vse: popust velja za vse artikle", ""),
           ("!−50 %: cene so prepolovljene", ""),
       ]),
       P(1, "Kaj je Peter potreboval, da je iz teh podatkov prišel do informacije? Smiselno utemeljite odgovor.", [
           ("!Znanje.", "Vedeti mora, kaj je črni petek, razumeti zapis datumov, pomen besede »vse« in odstotkov z negativnim predznakom."),
       ])]),

    N(["slika", "strojna_oprema"],
      "Peter Zmeda je s pametnim telefonom posnel fotografijo butalske šole. Na papirju A4 (210 × 297 mm) je bil s kakovostjo natisnjene slike zelo zadovoljen, na formatu A0 (841 × 1189 mm) pa je doživel razočaranje.",
      [P(2, "V čem je razlika v kakovosti natisnjenih slik? Utemeljite, zakaj je prišlo do te razlike.", [
           ("!Slika na A0 je slabša (vidne so slikovne točke, zamegljenost).", ""),
           (None, "Število točk se ni spremenilo, natisnili pa smo jih na 16-krat večjo ploščino, zato je točk na palec (dpi) bistveno manj."),
       ]),
       P(2, "Slika bo prikazana tudi na zaslonu. Peter bo izbral zaslon z najmanjšo slikovno piko. Zasloni: 1 (diagonala 107,95 cm, 3840 × 2160), 2 (86,36 cm, 3440 × 1440), 3 (68,58 cm, 2560 × 1440). Katerega je izbral? Utemeljite odgovor.", [
           ("diagonala v pikah = √(š^2 + v^2)", ""),
           ("1: √(3840^2 + 2160^2) ≈ 4406 → 1079,5 mm / 4406 ≈ 0,245 mm", ""),
           ("2: √(3440^2 + 1440^2) ≈ 3729 → 863,6 mm / 3729 ≈ 0,232 mm", ""),
           ("3: √(2560^2 + 1440^2) ≈ 2937 → 685,8 mm / 2937 ≈ 0,234 mm", ""),
           ("!Zaslon 2", ""),
       ]),
       P(1, "Peter je kupil zaslon Butale 101, ki mu je bil v trgovini zelo všeč. Doma, na svojem računalniku, ni bil več zadovoljen s kakovostjo slike, čeprav zaslon brezhibno deluje. Zakaj?", [
           ("!Kakovost slike je odvisna tudi od grafične kartice.", "Če ta ne podpira največje ločljivosti ali barvne globine zaslona, je slika slabša."),
       ])]),

    N(["algoritem", "programiranje"],
      "Zaporedje 1, 2, …, 10 želimo premešati v zaporedje 6, 10, 4, 8, 2, 9, 7, 1, 3, 5. Število 1 prestavimo na 8. mesto, število 2 na 5. mesto in tako naprej. Mesta, na katera prestavimo števila, tvorijo mešalni vektor: 8, 5, 9, 3, 10, 1, 7, 4, 6, 2.",
      [P(1, "Ali je zaporedje 2, 3, 7, 10, 9, 2, 5, 4, 6, 8 mešalni vektor? Utemeljite odgovor.", [
           ("!Ne.", "Mesto 2 se pojavi dvakrat, mesta 1 pa ni; dve števili bi šli na isto mesto in prvo mesto bi ostalo prazno."),
       ]),
       P(1, "Zaporedje 57, 59, 62, 74, 53, 12, 27, 45, 56, 72 želimo urediti od največjega do najmanjšega. Opišite, kako lahko pri urejanju uporabimo mešalni vektor.", [
           (None, "Za vsako število določimo mesto v urejenem zaporedju (koliko števil je večjih od njega + 1). Ta mesta tvorijo mešalni vektor, s katerim zaporedje premešamo."),
           ("!5, 4, 3, 1, 7, 10, 9, 8, 6, 2", "Da dobimo 74, 72, 62, 59, 57, 56, 53, 45, 27, 12. (Za naraščajoči vrstni red bi bil vektor 6, 7, 8, 10, 4, 1, 2, 3, 5, 9.)"),
       ]),
       P(3, "Dopolnite funkcijo `JeMesalniVektor(vekt)` tako, da vrne True, če je parameter vekt mešalni vektor, in False, če ni.", [
           ("@koda", '''def JeMesalniVektor(vekt):
    n = len(vekt)
    zaseden = [False] * n
    for m in vekt:
        if m < 1 or m > n or zaseden[m - 1]:
            return False
        zaseden[m - 1] = True
    return True''', "Vsako mesto od 1 do n se mora pojaviti natanko enkrat."),
       ])]),

    N(["splet"],
      "Metka Hitra je članica folklornega društva in naj bi izdelala spletno stran društva po teh navodilih: v naslovu zavihka naj piše »Butalska folklora«; stran naj ima tabelo z dvema vrsticama in tremi stolpci; "
      "v prvi vrstici naj bo združena celica čez vse tri stolpce z glavnim naslovom »Folklorno društvo Butale«; v drugi vrstici naj bo v prvi celici slika `folkloristi.jpg` (v isti mapi kot stran), v tretji celici pa slika `nose.jpg` (v podmapi `slike`), "
      "ki naj bo povezava na stran https://narodnenose.si/; pod tabelo naj bo besedilo »Podpirajo nas« in pod njim neoštevilčen seznam podpornikov: Butgas, d. o. o., Mesarija Butalček in Butalska pekarna.",
      [P(9, "Pomagajte Metki dokončati kodo spletne strani in na prava mesta dodajte ustrezne ukaze.", [
           ("@koda", '''<html>
<head>
  <title>Butalska folklora</title>
  <meta content="text/html; charset=utf-8">
</head>
<body style="color: rgb(0, 0, 153); background-color: white;">
  <table style="width: 1080px; height: 700px;">
    <tr>
      <td colspan="3">
        <h1>Folklorno društvo Butale</h1>
      </td>
    </tr>
    <tr>
      <td><img src="folkloristi.jpg"></td>
      <td></td>
      <td>
        <a href="https://narodnenose.si/">
          <img src="slike/nose.jpg">
        </a>
      </td>
    </tr>
  </table>
  <p>Podpirajo nas:</p>
  <ul>
    <li>Butgas, d. o. o.</li>
    <li>Mesarija Butalček</li>
    <li>Butalska pekarna</li>
  </ul>
</body>
</html>''', "Točke: title, h1, tri celice v drugi vrstici, slika folkloristi.jpg, povezava a (ukaz in mesto), slika slike/nose.jpg, ul in li."),
       ], slika=koda('''
          <html>
          <head>
            <meta content="text/html; charset=utf-8">
          </head>
          <body style="color: rgb(0, 0, 153); background-color: white;">
            <table style="width: 1080px; height: 700px;">
              <tr>
                <td colspan="3">
                </td>
              </tr>
              <tr>
              </tr>
            </table>
            <p> Podpirajo nas: </p>
          </body>
          </html>'''))]),

    N(["programiranje", "programski_jezik"],
      "Profesor je razložil osnovno zgradbo funkcije in njeno uporabo, nato pa preveril, kaj so si dijaki zapomnili.",
      [P(None, "", slika=koda('''
          def Ime_pri(ime, priimek):
              if len(priimek) > len(ime):
                  return 'Priimek daljši!'
              elif len(priimek) == len(ime):
                  return 'Enaka sta!'
              else:
                  return 'Ime je daljše!\'''')),
       P(2, "V uradni poli so z okvirji označeni deli funkcije: A je okvir okoli vrstic od `if` do konca, B okoli vrednosti `'Enaka sta!'`, C okoli `Ime_pri`, D okoli `(ime, priimek)`. Vsakemu opisu (telo funkcije, ime funkcije, argumenti funkcije, rezultat funkcije) pripišite oznako.", [
           ("!telo funkcije: A; ime funkcije: C; argumenti: D; rezultat: B", ""),
       ]),
       P(2, "Napišite stavek s primerom klica funkcije. Kaj funkcija v vašem primeru vrne?", [
           ("!Ime_pri('Peter', 'Pan')", ""),
           ("!vrne 'Ime je daljše!'", "len('Pan') = 3 < len('Peter') = 5"),
       ]),
       P(4, "Napišite funkcijo `tri_d_tri()`, ki od uporabnika zahteva vnos treh števil in jih vrne kot seznam. Funkcija sprejme število, če je pozitivno in deljivo s 3; sicer uporabnika opozori in zahteva novo število.", [
           ("@koda", '''def tri_d_tri():
    seznam = []
    while len(seznam) < 3:
        vnos = int(input("Vnesi število: "))
        if vnos <= 0:
            print("Število ni pozitivno!")
        elif vnos % 3 != 0:
            print("Število ni deljivo s 3!")
        else:
            seznam.append(vnos)
    return seznam''', "Zanka teče, dokler nimamo treh ustreznih števil."),
       ]),
       P(2, "Napišite program, ki s pomočjo `tri_d_tri()` prebere tri števila ter jih izpiše v zaporedju: največje, najmanjše in preostalo število. Uporabite lahko le osnovne ukaze ter funkciji `min(a, b)` in `max(a, b)`.", [
           ("@koda", '''a, b, c = tri_d_tri()
najvecje = max(a, max(b, c))
najmanjse = min(a, min(b, c))
preostalo = a + b + c - najvecje - najmanjse
print(najvecje, najmanjse, preostalo)''', "Preostalo število dobimo kot vsoto vseh minus največje in najmanjše (deluje tudi pri enakih številih)."),
       ])]),

    N(["programiranje"],
      "Mihcasti Kimpež je ustanovil podjetje za dostavo paketov. Zaposlil je tri dostavljavce: Anžeta Meketača, Gregorja Copatko in Toneta Štibalarja. Paketi so označeni z naraščajočimi števili od 1 naprej. Vsak dostavljavec hkrati dostavi po tri pakete: "
      "paketi 1–3 Anže, 4–6 Gregor, 7–9 Tone, 10–12 spet Anže in tako naprej (paket 13 je dostavil Gregor).",
      [P(1, "Kdo bo dostavljal paket 274? Utemeljite odgovor.", [
           ("274 % 9 = 4", "Vzorec se ponavlja na 9 paketov; ostanki 1–3 Anže, 4–6 Gregor, 7, 8 in 0 Tone."),
           ("!Gregor Copatka", ""),
       ]),
       P(4, "Napišite funkcijo `dostava(stevilka_paketa)`, ki vrne ime dostavljavca.", [
           ("@koda", '''def dostava(stevilka_paketa):
    ostanek = stevilka_paketa % 9
    if 1 <= ostanek <= 3:
        return 'Anže'
    elif 4 <= ostanek <= 6:
        return 'Gregor'
    else:
        return 'Tone\'''', "Ali krajše: ['Anže', 'Gregor', 'Tone'][((stevilka_paketa - 1) % 9) // 3]."),
       ]),
       P(None, "Podjetje zdaj dostavlja tudi v Tepanje. Podatki so v treh tabelah: STRANKA (imena strank), KRAJ (kraji strank) in DOSTAVLJENO (ali je bil paket že dostavljen); isti indeks pomeni isto stranko.",
         slika=tabela(["indeks", "STRANKA", "KRAJ", "DOSTAVLJENO"], [
             ["[0]", "Bučopihal, Francot", "Butale", "True"], ["[1]", "Železobutnil, Lukež", "Butale", "True"],
             ["[2]", "Avtokupil, Antonija", "Tepanje", "False"], ["…", "…", "…", "…"], ["[742]", "Brezovidel, Micka", "Butale", "False"]])),
       P(1, "Kako je ime stranki iz Butal, kateri še niso dostavili paketa?", [
           ("!Micka Brezovidel", "STRANKA[742]: KRAJ Butale, DOSTAVLJENO False."),
       ]),
       P(4, "Napišite funkcijo `dostava_v_Butale()`, ki bo vrnila, kolikšen delež vseh trenutno dostavljenih paketov je bil dostavljen v Butalah.", [
           ("@koda", '''def dostava_v_Butale():
    dostavljenih = 0
    v_butalah = 0
    for i in range(len(DOSTAVLJENO)):
        if DOSTAVLJENO[i]:
            dostavljenih += 1
            if KRAJ[i] == 'Butale':
                v_butalah += 1
    return v_butalah / dostavljenih''', "Imenovalec so le dostavljeni paketi."),
       ])]),
]
