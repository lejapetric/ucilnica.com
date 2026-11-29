# python3 tools/poklicna/razlage_ang.py
# Strani z razlago za poklicno maturo iz angleščine (tretji predmet, namesto matematike), po
# predmetnem izpitnem katalogu za poklicno maturo PIK ANG 2026: izpitna pola 1 (bralno
# razumevanje, 50 minut, 25 točk), izpitna pola 2 (slušno razumevanje, do 20 minut, 15 točk),
# izpitna pola 3 (pisno sporočanje, 50 minut: krajši sestavek 50–70 besed za 10 točk in daljši
# sestavek 150–180 besed za 20 točk) in ustni izpit (30 točk: ena splošna in dve strokovni temi).
# Stran je sestavljena iz sklopov razlag splošne mature (osnovna raven) in iz lastnih sklopov za
# dele, ki jih ima samo poklicna matura (zgradba izpita in merila, krajši sestavek, ustni izpit
# s splošnimi temami, angleščina stroke in poslovna komunikacija).
import os
import re

from razlage_slo import sklop, tip  # pomožni funkciji za lastne sklope
import razlage_mat as rm

KOREN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
rm.SM = os.path.join(KOREN, "public", "views", "anglescina", "snov")
rm.IZHOD = os.path.join(KOREN, "public", "views", "poklicna_anglescina", "snov")
rm.PREDMET, rm.SLUG, rm.IZ = "Angleščina", "poklicna_anglescina", "iz angleščine"
rm.DODATEK = " Pri vseh izpitnih polah smeš uporabljati enojezični in dvojezični slovar."

SM_SLUGI = ["besedisce", "besedotvorje", "bralno_razumevanje", "cleni_predlogi_odvisniki", "daljsi_pisni_sestavek", "glagolski_casi",
            "krajsi_pisni_sestavek", "modalni_glagoli", "opis_slike", "pogojniki", "pridevniki_prislovi", "slusno_razumevanje",
            "trpnik_porocani_govor", "ustni_izpit", "vprasanja_zaimki"]
rm.VIRI = {s: f"{s}/{s}" for s in SM_SLUGI}

# Sklopi splošne mature navajajo obseg in točke splošne mature; na poklicni maturi je daljši
# sestavek 150–180 besed, izpitne pole pa so drugače razdeljene.
ZAMENJAVE = [
    ("120–150 besed", "150–180 besed"), ("120–150 words", "150–180 words"), ("120-150 words", "150–180 words"),
    ("220–250 besed", "150–180 besed"), ("220–250 words", "150–180 words"), ("220-250 words", "150–180 words"),
    (" (3A)", ""), (" (3B)", ""), (" (OR)", ""), (" (VR in OR)", ""),
    # razporeditev besed v eseju splošne mature (220–250) prilagodimo na 150–180 besed
    ("napiši tezo (svoje stališče)</td><td>40–50 besed", "napiši tezo (svoje stališče)</td><td>25–30 besed"),
    ("prvi argument + razlaga + primer</td><td>60 besed", "prvi argument + razlaga + primer</td><td>40 besed"),
    ("drugi argument + razlaga + primer</td><td>60 besed", "drugi argument + razlaga + primer</td><td>40 besed"),
    ("protiargument in odgovor nanj</td><td>40–50 besed", "protiargument in odgovor nanj</td><td>30 besed"),
    ("širši pogled</td><td>30–40 besed", "širši pogled</td><td>20–25 besed"),
    ("about 150–180 words", "150–180 words"),
    ("(<em>gapped sentences</em> na OR, <em>gapped text</em> na VR)", "(<em>gapped sentences</em>)"),
]
_predelaj = rm.predelaj


def predelaj(*a):
    h, tipi = _predelaj(*a)
    for x, y in ZAMENJAVE:
        h = h.replace(x, y)
    # besedišče: na poklicni maturi brez besed, označenih »samo za višjo raven«
    h = re.sub(r'\s*<h3 class="stopnja-naslov" data-stopnja="v">.*?</h3>\s*<div class="tabela-wrap" data-stopnja="v">.*?</table></div>', "", h, flags=re.S)
    return h, tipi


rm.predelaj = predelaj
_kljuc_vrstice = rm.kljuc_vrstice


def kljuc_vrstice(kljuc):
    out = {}
    for n, t in _kljuc_vrstice(kljuc).items():
        for x, y in ZAMENJAVE:
            t = t.replace(x, y)
        out[n] = t.replace("„about 150–180 words“", "„150–180 words“")
    return out


rm.kljuc_vrstice = kljuc_vrstice


def tabela(glava, vrstice):
    th = "".join(f"<th>{g}</th>" for g in glava)
    tr = "".join("\n                  <tr>" + "".join(f"<td>{c}</td>" for c in v) + "</tr>" for v in vrstice)
    return f"""            <div class="tabela-wrap">
              <table class="tabela">
                <thead><tr>{th}</tr></thead>
                <tbody>{tr}
                </tbody>
              </table>
            </div>"""


def besede(naslov, vrstice):
    """Tabela besedišča: (beseda, prevod, primer)."""
    return f"            <h4>{naslov}</h4>\n" + tabela(["Beseda ali zveza", "Prevod", "Primer"], [
        (f'<strong lang="en">{a}</strong>', b, f'<em lang="en">{c}</em>') for a, b, c in vrstice])


def vzorec(naslov, besedilo, opomba=""):
    odst = "".join(f"<p>{p}</p>" for p in besedilo.strip().split("\n"))
    op = f"\n            <p>{opomba}</p>" if opomba else ""
    return f"""            <div class="primer">
              <p><strong>{naslov}</strong></p>
              <div lang="en">{odst}</div>
            </div>{op}"""


# ------------------------------------------------------------------ izpit

IZPIT_ZGRADBA = sklop(
    "Zgradba izpita in točkovanje", "Tri izpitne pole in ustni izpit: kaj delaš, koliko časa imaš in koliko točk šteje vsak del.",
    """            <p>Angleščina je na poklicni maturi <strong>tretji predmet</strong>: izbereš jo <strong>namesto matematike</strong>. Izpit se opravlja na eni ravni in ima pisni (70 %) in ustni del (30 %). Pisni del traja 120 minut in ima tri izpitne pole s kratkimi odmori. Pri <strong>vseh izpitnih polah smeš uporabljati enojezični in dvojezični slovar</strong>, pišeš z nalivnim peresom ali kemičnim svinčnikom.</p>
""" + tabela(["Del izpita", "Kaj delaš", "Čas", "Točke", "Delež"], [
        ("Izpitna pola 1", "Bralno razumevanje: več besedil različnih vrst in različni tipi nalog", "50 minut", "25", "25 %"),
        ("Izpitna pola 2", "Slušno razumevanje: posnetke slišiš dvakrat", "do 20 minut", "15", "15 %"),
        ("Izpitna pola 3, del A", "Krajši vodeni pisni sestavek, 50–70 besed", "15 minut", "10", "10 %"),
        ("Izpitna pola 3, del B", "Daljši vodeni ali prosti pisni sestavek, 150–180 besed", "35 minut", "20", "20 %"),
        ("Ustni izpit", "Izpitni listek s tremi nalogami: ena splošna in dve strokovni temi", "do 20 minut", "30", "30 %"),
    ]) + """
            <p><strong>Tipi nalog</strong> v polah 1 in 2: izbirni tip, dopolnjevanje, urejanje in razvrščanje, zapisovanje ključnih informacij, kratki odgovori, alternativni tip (true/false) in povezovanje. Na poklicni maturi ni posebne naloge iz rabe jezika (vrzeli s slovnico): slovnica in besedišče se ocenjujeta v pisnih sestavkih in na ustnem izpitu.</p>
            <p>Pisni del in ustni izpit ocenijo učitelji na šoli po merilih iz kataloga in po navodilih za ocenjevanje, ki jih objavi Državni izpitni center. Ustni izpit pripravi aktiv učiteljev tujih jezikov na tvoji šoli, zato so <strong>strokovne teme</strong> vezane na tvoj program (strojništvo, ekonomija, gostinstvo, zdravstvo …).</p>""",
    tip(1, "Razporedi čas na izpitni poli 1", "Pola 1 ima tri besedila in 25 točk. Imaš 50 minut. Kako razporediš čas?",
        "»50 minut«, »izpitna pola 1«, »več besedil«.", ["čas", "izpitna pola 1"],
        [("Preštej besedila in točke.", "Tri besedila, okoli 8 točk vsako."),
         ("Za vsako besedilo nameni enak del časa in pusti rezervo.", "3 × 14 minut = 42 minut, 8 minut ostane za preverjanje."),
         ("Slovar uporabljaj le za besede, brez katerih ne moreš odgovoriti.", "Ne prevajaj celega besedila, poišči ključno besedo v vprašanju.")]))

IZPIT_PISANJE = sklop(
    "Merila za pisne sestavke", "Kako ocenjevalci točkujejo krajši (10 točk) in daljši sestavek (20 točk).",
    """            <h4>Krajši pisni sestavek (del A, 10 točk)</h4>
""" + tabela(["Merilo", "Točke", "Kaj pomeni"], [
        ("Sporočilnost", "0–4", "Upoštevaš vse iztočnice iz navodila, sporočilo je jasno in ustreza namenu ter naslovniku."),
        ("Jezik in besedišče", "0–4", "Slovnično pravilne povedi, pravilno črkovanje, besede ustrezajo temi."),
        ("Vezljivost", "0–2", "Povedi so povezane (and, but, because, so), sestavek ima začetek in konec."),
    ]) + """
            <h4>Daljši pisni sestavek (del B, 20 točk)</h4>
""" + tabela(["Merilo", "Točke", "Kaj pomeni"], [
        ("Vsebina in sporočilnost", "0–5", "Vodeni sestavek: vse iztočnice so razvite. Prosti sestavek: tema je razvita z razlogi in primeri."),
        ("Jezik", "0–5", "Raznolike in pravilne slovnične strukture: časi, pogojniki, trpnik, odvisni stavki."),
        ("Besedišče", "0–5", "Bogato in natančno besedišče, primerno temi in slogu (formalno ali neformalno)."),
        ("Zgradba in vezljivost", "0–5", "Uvod, jedro v odstavkih in zaključek; povezovalci (however, therefore, in addition)."),
    ]) + """
            <ul>
              <li>Sestavek dobi <strong>0 točk</strong>, če je vsebinsko ali sporočilno povsem neustrezen (napišeš o drugi temi), nečitljiv ali ga ne napišeš.</li>
              <li>Obseg je del naloge: drži se 50–70 oziroma 150–180 besed. Prekratek sestavek ne more razviti vseh iztočnic, predolg pa ima več napak.</li>
              <li>Navodilo je v angleščini. Vsako iztočnico (<em>explain, describe, ask, suggest</em>) obkroži in jo v sestavku odkljukaj.</li>
            </ul>""",
    tip(2, "Preveri sestavek pred oddajo", "Napisal si krajši sestavek. Kaj preveriš v zadnji minuti?",
        "»preveri«, »merila«, »iztočnice«.", ["merila", "iztočnice"],
        [("Odkljukaj vse iztočnice iz navodila.", "Tri iztočnice = tri jasno vidne povedi ali odstavki."),
         ("Preštej besede.", "Okoli 60 besed: vsaka vrstica ima približno 10 besed."),
         ("Preveri glagole in velike začetnice.", "He <strong>goes</strong>, I <strong>went</strong>; Monday, Slovenia, English.")]))

IZPIT_USTNI = sklop(
    "Ustni izpit: listek in merila", "Tri naloge na izpitnem listku, pet meril po 6 točk in kako poteka izpit.",
    """            <p>Ustni izpit traja <strong>do 20 minut</strong> in prinese <strong>30 točk</strong>. Izvlečeš izpitni listek s tremi nalogami: <strong>ena je s splošno temo</strong>, <strong>dve sta s strokovnih področij</strong> tvojega programa. Vrstni red nalog ni predpisan. Listke pripravijo učitelji angleščine na tvoji šoli.</p>
            <p><strong>Tipi nalog</strong> na listku: igra vlog, pogovor ob iztočnici (slika, graf, oglas, navodila), predstavitev teme in interpretacija kratkega avtentičnega besedila (do 100 besed).</p>
""" + tabela(["Merilo", "Točke"], [
        ("Sporočilnost in jasnost izražanja", "0–6"), ("Jezik (slovnična pravilnost)", "0–6"), ("Besedišče (tudi strokovno)", "0–6"),
        ("Tekočnost govora, izgovarjava in intonacija", "0–6"), ("Sodelovanje v pogovoru", "0–6"),
    ]) + """
            <p>Podrobna razlaga s frazami in primeri pogovorov je v poglavjih <a href="/views/poklicna_anglescina/snov/ustni_izpit_pm/ustni_izpit_pm_razlaga.html">Ustni izpit in splošne teme</a> in <a href="/views/poklicna_anglescina/snov/strokovna_anglescina_pm/strokovna_anglescina_pm_razlaga.html">Angleščina stroke in poslovna komunikacija</a>.</p>""")

# ------------------------------------------------------------------ razumevanje

BRALNO_PM = sklop(
    "Izpitna pola 1 na poklicni maturi", "Kaj te čaka v 50 minutah in kako uporabljaš slovar.",
    """            <p>Izpitna pola 1 ima <strong>več besedil različnih vrst</strong> (članek, oglas, navodila, intervju, zgodba, spletna stran) in različne tipe nalog: kratke odgovore, izbirni tip, true/false, povezovanje naslovov ali trditev z odstavki in vstavljanje manjkajočih povedi. Vsaka pravilna rešitev je vredna 1 točko, skupaj <strong>25 točk</strong>.</p>
            <ul>
              <li><strong>Najprej preberi navodilo in primer (0)</strong>: pove, koliko besed smeš napisati in kako zapišeš odgovor.</li>
              <li><strong>Vprašanja preberi pred besedilom</strong>, podčrtaj ključne besede (imena, števila, datumi).</li>
              <li><strong>Slovar je dovoljen</strong>, vendar porabi čas. Poišči le besedo, od katere je odvisen odgovor.</li>
              <li>Pri kratkih odgovorih piši <strong>besede iz besedila</strong> in se drži omejitve (npr. 1–5 besed).</li>
              <li>Ne puščaj praznih mest: za napačen odgovor ne izgubiš točk.</li>
            </ul>""")

SLUSNO_PM = sklop(
    "Izpitna pola 2 na poklicni maturi", "Do 20 minut, 15 točk: posnetek slišiš dvakrat.",
    """            <p>Izpitna pola 2 traja <strong>do 20 minut</strong> in ima <strong>15 točk</strong>. Posnetke (pogovor, intervju, obvestilo, radijska oddaja) slišiš <strong>dvakrat</strong>. Pred prvim poslušanjem imaš čas, da prebereš nalogo. Naloge so izbirnega tipa, true/false, dopolnjevanje, povezovanje ali zapisovanje ključnih informacij (številke, imena, časi).</p>
            <ul>
              <li>Pri prvem poslušanju označi, kar slišiš z gotovostjo, pri drugem preveri in dopolni.</li>
              <li>Pri zapisovanju informacij pazi na <strong>števila</strong> (fifteen ali fifty), <strong>čase</strong> (half past seven = 7.30) in <strong>črkovanje imen</strong>, ki jih govorec črkuje.</li>
              <li>Pazi na besede, ki spremenijo odgovor: <em>but, actually, instead, not any more</em>.</li>
            </ul>
            <p>Na Učilnici posnetke vadbenih pol prebere bralnik v brskalniku (angleški glas). Posnetek poslušaj dvakrat in besedilo posnetka odpri šele po reševanju.</p>""")

# ------------------------------------------------------------------ krajši sestavek

KRAJSI_ZGRADBA = sklop(
    "Kaj je krajši pisni sestavek", "Vodeni sestavek s tremi ali štirimi iztočnicami v 50–70 besedah.",
    """            <p>Del A izpitne pole 3 je <strong>krajši vodeni pisni sestavek</strong>: <strong>50–70 besed</strong>, <strong>15 minut</strong>, <strong>10 točk</strong>. Navodilo opiše okoliščino (komu pišeš in zakaj) in našteje tri ali štiri iztočnice. Vsako iztočnico razviješ v eni ali dveh povedih.</p>
""" + tabela(["Besedilna vrsta", "Slog", "Začetek", "Konec"], [
        ("E-sporočilo prijatelju", "neformalno", "Hi Tom, / Dear Ana,", "Write soon! / Love, / Best wishes,"),
        ("Kratko sporočilo (note, message)", "neformalno ali nevtralno", "Mum, / Hi Jake,", "See you later, / Thanks!"),
        ("Razglednica", "neformalno", "Dear Grandma,", "Lots of love,"),
        ("Vabilo", "neformalno", "Hi everyone,", "Hope you can come! Let me know by Friday."),
        ("Kratko formalno e-sporočilo (povpraševanje, odgovor na oglas)", "formalno", "Dear Sir or Madam, / Dear Mr Smith,", "I look forward to hearing from you. Yours faithfully, / Kind regards,"),
        ("Obvestilo (notice)", "nevtralno", "naslov: NOTICE / LOST PHONE", "podatki za stik"),
    ]) + """
            <h4>Kako napišeš krajši sestavek v 15 minutah</h4>
            <ol>
              <li><strong>2 minuti</strong>: obkroži naslovnika, namen in iztočnice. Odloči, ali je slog formalen ali neformalen.</li>
              <li><strong>10 minut</strong>: nagovor, ena poved uvoda (zakaj pišeš), vsaka iztočnica v svoji povedi, sklepna poved, pozdrav.</li>
              <li><strong>3 minute</strong>: preštej besede (nagovor in pozdrav štejeta), odkljukaj iztočnice, preveri glagole.</li>
            </ol>
            <p>V neformalnem slogu so skrajšane oblike (<em>I'm, can't</em>) dovoljene, v formalnem slogu jih ne uporabljaj.</p>""",
    tip(1, "Napiši vodeno e-sporočilo prijatelju", "Your English friend is coming to Slovenia next month. Write an e-mail (50–70 words) in which you: invite him to stay at your place, suggest two things you can do together, tell him what to bring.",
        "»Write an e-mail (50–70 words)«, »your friend«, »in which you: …«.", ["e-mail", "friend", "50–70 words"],
        [("Določi slog in naslovnika.", "Prijatelj: neformalno, Hi Jack, … Write soon!"),
         ("Vsako iztočnico zapiši v svoji povedi.", "You can stay at our house. / We could go hiking in the Alps or visit Ljubljana. / Bring good shoes and a warm jacket."),
         ("Dodaj uvodno in sklepno poved ter preštej besede.", "I'm so happy you're coming! … Can't wait to see you! Skupaj okoli 60 besed.")]) +
    tip(2, "Napiši kratko formalno sporočilo ali odgovor na oglas", "You saw an advertisement for a weekend job in a hotel. Write an e-mail (50–70 words) to the manager in which you: say which job you are interested in, describe your experience, ask about the pay.",
        "»advertisement«, »manager«, »ask about«, formalni naslovnik.", ["advertisement", "manager", "formal"],
        [("Izberi formalni nagovor in pozdrav.", "Dear Sir or Madam, … Yours faithfully, Ana Novak"),
         ("Začni z namenom pisanja.", "I am writing to apply for the weekend receptionist job advertised on your website."),
         ("Razvij iztočnice brez skrajšanih oblik.", "Last summer I worked at a campsite reception. Could you tell me how much the job pays per hour?")]))

KRAJSI_VZORCI = sklop(
    "Vzorčni krajši sestavki", "Trije sestavki po 50–70 besed z vsemi iztočnicami.",
    vzorec("E-sporočilo prijatelju (64 besed)", """Hi Jack,
I'm so happy you're coming to Slovenia next month! You can stay at our place, we have a spare room. We could go hiking in the Julian Alps and spend a day in Ljubljana, where there are great cafés by the river. Don't forget to bring good walking shoes and a warm jacket, because the mountains can be cold.
Can't wait to see you!
Luka""", "Vse tri iztočnice (povabilo, dve dejavnosti, kaj prinese) so v svojih povedih. Povezovalci: <em>and, where, because</em>.") + "\n" +
    vzorec("Odgovor na oglas (62 besed)", """Dear Sir or Madam,
I am writing to apply for the weekend receptionist job advertised on your website. Last summer I worked at the reception of a campsite in Piran, so I am used to dealing with guests in English and German. Could you please tell me how much the job pays per hour?
I look forward to hearing from you.
Yours faithfully,
Ana Novak""", "Formalni slog: brez skrajšanih oblik, vljudno vprašanje <em>Could you please tell me …</em>") + "\n" +
    vzorec("Obvestilo (52 besed)", """LOST: BLACK SPORTS BAG
I lost my black sports bag in the school gym on Tuesday afternoon, after the volleyball match. It has a red stripe and my name, Maja, on the side. Inside there are trainers, a blue towel and my maths notebook. If you find it, please call me on 041 123 456. Thank you!""", "Obvestilo ima naslov, kaj, kdaj in kje se je zgodilo, opis in podatke za stik.") + """
            <h4>Uporabne fraze</h4>
""" + tabela(["Namen", "Neformalno", "Formalno"], [
        ("povod za pisanje", "Just a quick message to say …", "I am writing to ask about / to apply for …"),
        ("povabilo", "Would you like to come to …?", "We would be delighted if you could attend …"),
        ("predlog", "How about …ing? / We could …", "I would like to suggest …"),
        ("vprašanje", "Can you tell me …?", "Could you please let me know …?"),
        ("opravičilo", "Sorry, I can't make it because …", "I apologise for …"),
        ("zahvala", "Thanks a lot for …", "Thank you very much for …"),
        ("zaključek", "Write soon! / See you!", "I look forward to hearing from you."),
    ]))

# ------------------------------------------------------------------ daljši sestavek

DALJSI_PM = sklop(
    "Daljši sestavek na poklicni maturi", "150–180 besed v 35 minutah: vodeni ali prosti sestavek, merila za 20 točk.",
    """            <p>Del B izpitne pole 3 je <strong>daljši pisni sestavek</strong>: <strong>150–180 besed</strong>, <strong>35 minut</strong>, <strong>20 točk</strong>. Sestavek je lahko <strong>voden</strong> (navodilo našteje iztočnice, npr. formalno ali neformalno pismo, članek za šolsko spletno stran, poročilo) ali <strong>prost</strong> (napišeš svoje mnenje o temi, podobno kratkemu eseju).</p>
""" + tabela(["Korak", "Čas", "Kaj narediš"], [
        ("Načrt", "5 minut", "Obkroži iztočnice, določi slog, za vsak odstavek zapiši ključne besede."),
        ("Pisanje", "25 minut", "Uvod (namen), 2–3 odstavki jedra (iztočnice z razlogi in primeri), zaključek."),
        ("Pregled", "5 minut", "Preštej besede, preveri glagolske čase, ujemanje (he goes), členi, velike začetnice."),
    ]) + """
            <p>Za vsebino dobiš največ točk, če je <strong>vsaka iztočnica razvita</strong>: ne le omenjena, ampak z razlogom ali primerom (<em>I would like to work with children <strong>because</strong> I have two younger brothers and …</em>). Pri prostem sestavku jasno povej svoje mnenje in ga podpri z dvema ali tremi argumenti.</p>""",
    tip(1, "Načrtuj daljši vodeni sestavek", "Write a letter (150–180 words) to the organisers of a summer camp in which you: introduce yourself, explain why you want to be a volunteer, describe your skills, ask about accommodation.",
        "»Write a letter / an article / a report (150–180 words)«, seznam iztočnic.", ["150–180 words", "in which you"],
        [("Določi slog po naslovniku.", "Organizatorji (ne poznaš jih): formalno, Dear Sir or Madam, … Yours faithfully,"),
         ("Vsaki iztočnici nameni odstavek ali dva do tri povedi.", "4 iztočnice × 35–40 besed + uvod in zaključek ≈ 170 besed."),
         ("Vsako iztočnico razvij z razlogom ali primerom.", "I am good at organising games, as I have been a scout leader for two years.")]))

# ------------------------------------------------------------------ ustni izpit

USTNI_PM = sklop(
    "Kako poteka ustni izpit na poklicni maturi", "Izpitni listek s tremi nalogami, 30 točk, do 20 minut.",
    """            <p>Na ustnem izpitu izvlečeš <strong>izpitni listek s tremi nalogami</strong>. <strong>Ena naloga je s splošno temo</strong> (spodaj), <strong>dve sta s strokovnih področij</strong> tvojega programa. Pred izpitom imaš čas za pripravo. Izpit vodi izpraševalec, ki ti postavlja vprašanja in se s tabo pogovarja; ocenjuje se celoten pogovor.</p>
""" + tabela(["Tip naloge", "Kaj narediš", "Uporabne fraze"], [
        ("Igra vlog", "Prevzameš vlogo (stranka, receptor, prodajalec, sodelavec) in se pogovarjaš z izpraševalcem.", "Good morning, how can I help you? / I'd like to book … / Could you repeat that, please?"),
        ("Pogovor ob iztočnici", "Opišeš sliko, graf, oglas ali navodila in odgovarjaš na vprašanja.", "In the picture I can see … / The graph shows that … / According to the advert …"),
        ("Predstavitev teme", "Krajše samostojno predstaviš temo (npr. svoj poklic, napravo, postopek).", "I'd like to talk about … / First … then … finally …"),
        ("Interpretacija besedila", "Prebereš kratko avtentično besedilo (do 100 besed) in poveš, o čem govori, ter odgovoriš na vprašanja.", "The text is about … / The main idea is … / In my opinion …"),
    ]) + """
            <p><strong>Merila</strong> (vsako 0–6 točk): sporočilnost in jasnost, jezik, besedišče, tekočnost z izgovarjavo in intonacijo ter sodelovanje v pogovoru. Odgovarjaj s celimi povedmi, odgovore razširi (<em>Yes, I do, because …</em>) in če česa ne razumeš, vprašaj (<em>Sorry, could you say that again?</em>). Tudi to šteje kot sodelovanje v pogovoru.</p>""",
    tip(1, "Igra vlog", "You are a receptionist at a hotel. A guest (the examiner) wants to book a room for the weekend. Find out what he needs and give him information about prices and breakfast.",
        "»You are …«, »the examiner is …«, »find out«, »give information«.", ["role play", "you are"],
        [("Prevzemi vlogo in pozdravi.", "Good afternoon, Hotel Bled, how can I help you?"),
         ("Postavljaj vprašanja, ki jih zahteva naloga.", "For how many nights? / Would you like a single or a double room?"),
         ("Daj informacije in zaključi pogovor.", "A double room is 90 euros per night, breakfast is included. Is there anything else I can do for you?")]) +
    tip(2, "Pogovor ob iztočnici (slika, graf, oglas)", "Look at the advert for a smartphone. Describe it and say whether you would buy it and why.",
        "»Look at the picture / graph / advert«, »describe«, »would you …?«.", ["describe", "picture", "graph"],
        [("Povej, kaj je na iztočnici, v eni povedi.", "This is an advert for a new smartphone, the X5."),
         ("Opiši podrobnosti od pomembnih proti manj pomembnim.", "It has a big screen and three cameras. The price is 499 euros."),
         ("Poveži z izkušnjo in mnenjem.", "I wouldn't buy it because my phone is only a year old and it's too expensive for me.")]))

SPLOSNE_TEME = sklop(
    "Splošne teme kataloga", "Jaz, moj dom, moj svet, moja šola, moje okolje, moja država in medkulturnost: vprašanja in fraze.",
    tabela(["Tema", "Možna vprašanja", "Besede in fraze"], [
        ("<strong>Jaz</strong> (Me)", "Tell me something about yourself. What are your hobbies? What are you like?", "I'm 18 and I come from … / I'm keen on … / I'd describe myself as hard-working and friendly."),
        ("<strong>Moj dom</strong> (My home)", "Describe your home. What do you do to help at home?", "We live in a flat / a detached house. / My room is small but cosy. / I do the washing-up and take out the rubbish."),
        ("<strong>Moj svet</strong> (My world: družina, prijatelji, prosti čas, zdravje)", "How do you spend your free time? What do you do to stay healthy?", "I hang out with friends. / I try to eat healthy food and get enough sleep."),
        ("<strong>Moja šola</strong> (My school)", "What do you like about your school? What are your plans after school?", "My favourite subject is … / We do work experience in a company. / I'd like to find a job / go to university."),
        ("<strong>Moje okolje</strong> (My environment: kraj, narava, promet)", "What is your town like? How can young people protect the environment?", "It's a small town near … / We should recycle, use public transport and save energy."),
        ("<strong>Moja država, sosednja, evropska ali tuja država</strong>", "What would you show a foreign visitor in Slovenia? Which country would you like to visit?", "I'd take them to Lake Bled and the Postojna Cave. / I'd love to visit … because …"),
        ("<strong>Medkulturnost</strong>", "Why is it important to learn foreign languages? Have you ever met people from other cultures?", "Speaking English helps you find a job and make friends abroad. / Every culture has its own customs."),
    ]) + """
            <p>Za vsako temo si pripravi <strong>kratek monolog (1 minuta)</strong> in tri osebne primere. Na izpitu jih povežeš z iztočnico na listku. Besedišče po temah najdeš v poglavju <a href="/views/poklicna_anglescina/snov/besedisce_pm/besedisce_pm_razlaga.html">Besedišče in besedotvorje</a>.</p>""",
    tip(3, "Predstavitev splošne teme", "Talk about your school and your plans for the future.",
        "»Talk about …«, »tell me about …«, splošna tema iz kataloga.", ["talk about", "tell me about"],
        [("Začni s splošno povedjo.", "I go to a secondary school of mechanical engineering in Maribor."),
         ("Navedi dve ali tri podrobnosti z razlogi.", "I like practical lessons best, because we work with real machines. Last year I did work experience in a car factory."),
         ("Zaključi z načrti ali mnenjem.", "After the matura I'd like to get a job and maybe study part-time later.")]))

# ------------------------------------------------------------------ angleščina stroke

STROKA_IZRAZOSLOVJE = sklop(
    "Strokovno izrazoslovje: kako se pripraviš", "Dve nalogi na listku sta s tvojega strokovnega področja. Kako sestaviš svoj slovarček stroke.",
    """            <p>Strokovne teme kataloga so: <strong>osnovno strokovno izrazoslovje</strong> tvojega programa, <strong>poslovna komunikacija</strong>, <strong>informacijska in komunikacijska tehnologija</strong>, <strong>varovanje okolja</strong>, <strong>varnost na delovnem mestu</strong> ter <strong>razvoj znanosti in tehnologije</strong>. Ker se programi razlikujejo, ti učitelji na šoli povedo, katere vsebine stroke bodo na listkih.</p>
            <ul>
              <li>Za svoj poklic si sestavi <strong>slovarček 60–100 izrazov</strong>: orodja in naprave, materiali, postopki, delovno mesto, stranke.</li>
              <li>Pripravi <strong>opis postopka</strong> v korakih (<em>First … Then … After that … Finally …</em>) in <strong>opis naprave</strong> (<em>It is made of … It is used for … It consists of …</em>).</li>
              <li>Pripravi kratko predstavitev <strong>svojega poklica</strong> in <strong>praktičnega usposabljanja</strong> (kje si delal, kaj si delal, kaj si se naučil).</li>
            </ul>
""" + besede("Delo in poklic", [
        ("work experience / work placement", "praktično usposabljanje", "I did my work experience in a local hotel."),
        ("employer / employee", "delodajalec / zaposleni", "The employer pays for the training of new employees."),
        ("colleague", "sodelavec", "My colleagues helped me a lot in the first week."),
        ("be responsible for", "biti odgovoren za", "I was responsible for checking the stock."),
        ("skills", "spretnosti, znanja", "Good communication skills are important in my job."),
        ("qualification", "kvalifikacija, izobrazba", "You need a qualification to work as a nurse."),
        ("shift", "izmena", "I worked the morning shift from 6 a.m. to 2 p.m."),
        ("salary / wage", "plača (mesečna / urna)", "The wage is 7 euros per hour."),
        ("customer / client", "stranka", "We must always be polite to customers."),
        ("tool / device / equipment", "orodje / naprava / oprema", "This device is used for measuring temperature."),
        ("be made of", "biti narejen iz", "The frame is made of aluminium."),
        ("consist of", "sestavljati se iz", "The system consists of a sensor and a control unit."),
        ("procedure", "postopek", "Follow the procedure step by step."),
    ]),
    tip(1, "Opis naprave ali postopka iz stroke", "Describe a tool or device you use in your profession and explain how it works.",
        "»describe a tool / device / process«, »how does it work«, »what is it used for«.", ["device", "process", "used for"],
        [("Poimenuj napravo in povej namen.", "This is a multimeter. It is used for measuring voltage, current and resistance."),
         ("Opiši dele in material.", "It consists of a display, a dial and two probes, a red one and a black one."),
         ("Opiši uporabo po korakih s trpnikom ali ukazi.", "First, the dial is set to volts. Then the probes are connected … Finally, the value is read on the display.")]))

STROKA_POSLOVNA = sklop(
    "Poslovna komunikacija", "Telefonski klic, poslovna e-pošta, življenjepis, razgovor za službo in pritožba stranke.",
    besede("Telefon in sestanki", [
        ("Could I speak to …, please?", "Lahko govorim z …?", "Could I speak to Mr Brown, please?"),
        ("I'll put you through.", "Prevezal vas bom.", "Just a moment, I'll put you through."),
        ("leave a message", "pustiti sporočilo", "Would you like to leave a message?"),
        ("call back", "poklicati nazaj", "I'll ask her to call you back this afternoon."),
        ("arrange a meeting", "dogovoriti sestanek", "I'd like to arrange a meeting for next Monday."),
        ("Is Tuesday convenient for you?", "Vam ustreza torek?", "Is Tuesday at 10 convenient for you?"),
        ("confirm / cancel", "potrditi / odpovedati", "I'm writing to confirm our order."),
    ]) + "\n" + besede("Prijava na delovno mesto in stranke", [
        ("apply for a job", "prijaviti se na delovno mesto", "I'm applying for the job of sales assistant."),
        ("CV (curriculum vitae)", "življenjepis", "Please send your CV and a cover letter."),
        ("job interview", "razgovor za službo", "I have a job interview on Friday."),
        ("experience", "izkušnje", "I have two years of experience in customer service."),
        ("deadline", "rok", "The deadline for applications is 15 May."),
        ("complaint", "pritožba", "The customer made a complaint about the delay."),
        ("refund", "vračilo denarja", "We will give you a full refund."),
        ("invoice", "račun (faktura)", "The invoice is attached to this e-mail."),
        ("order / delivery", "naročilo / dostava", "Delivery takes three working days."),
    ]) + """
            <h4>Razgovor za službo: pogosta vprašanja</h4>
            <ul lang="en">
              <li><em>Why do you want this job?</em> – I'm interested in … and I'd like to use the skills I learned during my work experience.</li>
              <li><em>What are your strengths?</em> – I'm reliable, I work well in a team and I learn quickly.</li>
              <li><em>Where do you see yourself in five years?</em> – I'd like to have more responsibility and maybe lead a small team.</li>
            </ul>""",
    tip(2, "Igra vlog s stranko (pritožba)", "You work in a shop. A customer (the examiner) wants to return a product that does not work. Deal with the complaint.",
        "»customer«, »complaint«, »deal with«, »return«.", ["complaint", "customer", "refund"],
        [("Vljudno pozdravi in vprašaj, kaj je narobe.", "Good morning. How can I help you? What seems to be the problem?"),
         ("Opraviči se in vprašaj za podatke.", "I'm sorry to hear that. Do you have the receipt? When did you buy it?"),
         ("Ponudi rešitev.", "We can replace it or give you a full refund. Which would you prefer?")]))

STROKA_TEHNOLOGIJA = sklop(
    "IKT, okolje, varnost pri delu ter znanost in tehnologija", "Besedišče in vprašanja za štiri strokovne teme, ki so skupne vsem programom.",
    besede("Informacijska in komunikacijska tehnologija", [
        ("device", "naprava", "Most young people use more than one device every day."),
        ("download / upload", "prenesti s spleta / naložiti na splet", "You can download the app for free."),
        ("password", "geslo", "Never share your password with anyone."),
        ("software / hardware", "programska / strojna oprema", "The company installed new software."),
        ("data / personal data", "podatki / osebni podatki", "Companies must protect personal data."),
        ("cloud", "oblak (shramba)", "All our files are saved in the cloud."),
        ("cyberbullying", "spletno nasilje", "Cyberbullying is a serious problem in schools."),
    ]) + "\n" + besede("Varovanje okolja", [
        ("pollution", "onesnaženje", "Air pollution is a problem in big cities."),
        ("recycle / waste", "reciklirati / odpadki", "We recycle paper, glass and plastic waste."),
        ("renewable energy", "obnovljiva energija", "Solar panels produce renewable energy."),
        ("reduce", "zmanjšati", "We should reduce the use of plastic bags."),
        ("climate change", "podnebne spremembe", "Climate change causes more extreme weather."),
        ("environmentally friendly", "okolju prijazen", "Cycling is an environmentally friendly way to travel."),
    ]) + "\n" + besede("Varnost na delovnem mestu", [
        ("protective clothing / equipment", "zaščitna obleka / oprema", "Workers must wear protective clothing."),
        ("safety goggles / gloves / helmet", "zaščitna očala / rokavice / čelada", "Always wear safety goggles when you use this machine."),
        ("injury / injure", "poškodba / poškodovati", "Most injuries happen because of carelessness."),
        ("first aid", "prva pomoč", "Every workshop has a first aid kit."),
        ("fire extinguisher / emergency exit", "gasilni aparat / zasilni izhod", "Do not block the emergency exit."),
        ("hazard / dangerous", "nevarnost / nevaren", "Wet floors are a common hazard."),
        ("must / mustn't", "moraš / ne smeš", "You mustn't smoke in the warehouse."),
    ]) + "\n" + besede("Razvoj znanosti in tehnologije", [
        ("invention / invent", "izum / izumiti", "The internet is one of the most important inventions."),
        ("artificial intelligence (AI)", "umetna inteligenca", "Artificial intelligence is changing many jobs."),
        ("robot / automation", "robot / avtomatizacija", "Robots do dangerous work in factories."),
        ("research", "raziskave", "Scientists do research to find new medicines."),
        ("advantage / disadvantage", "prednost / slabost", "One advantage of new technology is that work is faster."),
    ]),
    tip(3, "Pogovor o strokovni temi (varnost, okolje, tehnologija)", "Look at the safety signs. Explain what they mean and why safety at work is important in your profession.",
        "»safety signs«, »explain«, »why is it important«, »in your profession«.", ["safety", "environment", "technology"],
        [("Poimenuj, kar vidiš.", "The first sign means that you must wear safety goggles. The second one shows the emergency exit."),
         ("Uporabi modalne glagole za pravila.", "You must wear gloves. You mustn't eat in the lab. You should check the machine before you start."),
         ("Poveži z izkušnjo iz stroke.", "During my work experience in a workshop, a colleague cut his hand because he didn't wear gloves.")]))

L = "@"  # lasten sklop

POGLAVJA = {
    "izpit_pm_anglescina": dict(
        uvod="Izpit iz angleščine je na poklicni maturi tretji predmet, ki ga izbereš namesto matematike. Ima tri izpitne pole (bralno razumevanje, slušno razumevanje, pisno sporočanje) in ustni izpit s splošno in strokovnima temama.",
        sklopi=[(L, IZPIT_ZGRADBA), (L, IZPIT_PISANJE), (L, IZPIT_USTNI)],
        cilji=["razume bistvo in podrobnosti v različnih pisnih in govorjenih besedilih",
               "napiše krajši vodeni sestavek (50–70 besed) in daljši vodeni ali prosti sestavek (150–180 besed)",
               "se sporazumeva o splošnih temah in o temah s svojega strokovnega področja",
               "uporablja enojezični in dvojezični slovar"],
        izpit="Pisni del ima 70 točk (25 + 15 + 30), ustni izpit 30 točk.",
        napake=["Misliš, da je na poklicni maturi naloga iz rabe jezika (vrzeli): ni je, slovnica se ocenjuje v sestavkih in govoru.",
                "Ne vzameš slovarja, čeprav je dovoljen pri vseh polah.",
                "Pri krajšem sestavku napišeš 120 besed: obseg je 50–70 besed.",
                "Za ustni izpit se pripraviš le na splošne teme, dve od treh nalog pa sta strokovni."]),
    "bralno_razumevanje_pm": dict(
        uvod="Bralno razumevanje je izpitna pola 1: v 50 minutah prebereš več besedil različnih vrst in rešiš naloge za 25 točk. Spodaj so strategije branja in vsi tipi nalog s postopki.",
        sklopi=[(L, BRALNO_PM), ("bralno_razumevanje", 1), ("bralno_razumevanje", 2), ("bralno_razumevanje", 3), ("bralno_razumevanje", 4)],
        cilji=["razume splošni pomen in bistvene podatke besedila",
               "poišče podrobne informacije v besedilu",
               "razume namen besedila in odnos pisca",
               "uporablja slovar pri razumevanju besedila"],
        izpit="Tipične naloge so kratki odgovori (1–5 besed), izbirni tip, true/false in povezovanje trditev z odstavki.",
        napake=["Pri kratkih odgovorih napišeš več besed, kot jih dovoli navodilo.",
                "Odgovoriš po svojem znanju namesto po besedilu.",
                "Preveč časa porabiš za slovar.",
                "Pustiš prazna mesta, čeprav za napačen odgovor ne izgubiš točk."]),
    "slusno_razumevanje_pm": dict(
        uvod="Slušno razumevanje je izpitna pola 2: do 20 minut, 15 točk. Posnetke slišiš dvakrat in med poslušanjem rešuješ naloge.",
        sklopi=[(L, SLUSNO_PM), ("slusno_razumevanje", 1), ("slusno_razumevanje", 2), ("slusno_razumevanje", 3)],
        cilji=["razume bistvo in podrobnosti govorjenih besedil (pogovor, intervju, obvestilo)",
               "zapiše ključne informacije: imena, števila, čase, kraje",
               "prepozna mnenje in namen govorca"],
        izpit="Naloge so izbirni tip, true/false, dopolnjevanje in zapisovanje ključnih informacij.",
        napake=["Zamenjaš fifteen in fifty.",
                "Zapišeš prvi podatek, ki ga slišiš, govorec pa ga popravi (actually, no, sorry).",
                "Pred poslušanjem ne prebereš naloge.",
                "Imena, ki jih govorec črkuje, zapišeš napačno."]),
    "krajsi_sestavek_pm": dict(
        uvod="Krajši pisni sestavek je del A izpitne pole 3: vodeni sestavek v 50–70 besedah, 15 minut, 10 točk. Navodilo pove, komu pišeš, zakaj in katere iztočnice moraš upoštevati.",
        sklopi=[(L, KRAJSI_ZGRADBA), (L, KRAJSI_VZORCI)],
        cilji=["napiše krajše sporočilo, e-sporočilo, obvestilo ali vabilo v 50–70 besedah",
               "upošteva vse iztočnice, naslovnika in namen",
               "loči formalni in neformalni slog"],
        izpit="Ocenjujejo se sporočilnost (0–4), jezik in besedišče (0–4) ter vezljivost (0–2).",
        napake=["Izpustiš eno od iztočnic.",
                "V formalnem sporočilu uporabiš skrajšane oblike in neformalne pozdrave.",
                "Napišeš bistveno manj kot 50 ali več kot 70 besed.",
                "Ne napišeš nagovora in pozdrava."]),
    "daljsi_sestavek_pm": dict(
        uvod="Daljši pisni sestavek je del B izpitne pole 3: 150–180 besed v 35 minutah za 20 točk. Lahko je voden (pismo, članek, poročilo z iztočnicami) ali prost (tvoje mnenje o temi).",
        sklopi=[(L, DALJSI_PM), ("krajsi_pisni_sestavek", 1), ("krajsi_pisni_sestavek", 2), ("krajsi_pisni_sestavek", 3), ("daljsi_pisni_sestavek", 1), ("daljsi_pisni_sestavek", 3)],
        cilji=["napiše daljše vodeno besedilo (formalno ali neformalno pismo, članek, poročilo) v 150–180 besedah",
               "napiše prosti sestavek, v katerem izrazi in utemelji svoje mnenje",
               "besedilo razdeli na odstavke in jih poveže s povezovalci"],
        izpit="Ocenjujejo se vsebina in sporočilnost, jezik, besedišče ter zgradba in vezljivost, vsako 0–5 točk.",
        napake=["Iztočnico le omeniš, ne razviješ je z razlogom ali primerom.",
                "Besedilo ni razdeljeno na odstavke.",
                "Slog se med besedilom spreminja (Dear Sir … See ya!).",
                "Ne pustiš časa za pregled glagolskih časov."]),
    "glagolski_casi_pm": dict(
        uvod="Glagolski časi in modalni glagoli so osnova pravilnega pisanja in govorjenja. Na poklicni maturi se ocenjujejo v pisnih sestavkih (merilo jezik) in na ustnem izpitu.",
        sklopi=[("glagolski_casi", 1), ("glagolski_casi", 2), ("glagolski_casi", 3), ("glagolski_casi", 4), ("modalni_glagoli", 1), ("modalni_glagoli", 2), ("modalni_glagoli", 3)],
        cilji=["pravilno uporablja sedanje, pretekle in prihodnje čase",
               "loči present perfect in past simple",
               "z modalnimi glagoli izraža sposobnost, dovoljenje, dolžnost, nasvet in verjetnost"],
        izpit="V sestavku o izkušnji (praktično usposabljanje, izlet) uporabiš past simple, za pravila na delovnem mestu must in mustn't, za načrte going to in will.",
        napake=["Pri he, she, it v sedanjiku pozabiš na -s (he work).",
                "Z izrazi yesterday, last year, ago uporabiš present perfect.",
                "Za must uporabiš to (you must to wear).",
                "Pretekli čas nepravilnih glagolov (buyed namesto bought)."]),
    "pogojniki_trpnik_pm": dict(
        uvod="Pogojniki, trpnik in poročani govor naredijo besedilo bolj raznoliko. Trpnik je pogost v opisih postopkov iz stroke, pogojniki pa v nasvetih in predlogih.",
        sklopi=[("pogojniki", 1), ("pogojniki", 3), ("trpnik_porocani_govor", 1), ("trpnik_porocani_govor", 3), ("trpnik_porocani_govor", 4)],
        cilji=["uporablja ničti, prvi, drugi in tretji pogojnik",
               "tvori trpnik v osnovnih časih in ga uporablja v opisu postopka",
               "poroča izjave, vprašanja in prošnje drugih"],
        izpit="Opis postopka iz stroke s trpnikom (The parts are cleaned and then …) in nasvet s pogojnikom (If I were you, I would …).",
        napake=["V pogojnem odvisniku uporabiš will (If it will rain …).",
                "Pri trpniku pozabiš na obliko be (The car repaired).",
                "Pri poročanem govoru ne premakneš časa nazaj.",
                "V poročanem vprašanju obdržiš vprašalni besedni red."]),
    "besedne_vrste_pm": dict(
        uvod="Členi, predlogi, primerjava pridevnikov in pravilno postavljena vprašanja so drobni deli jezika, ki jih ocenjevalci opazijo v vsakem sestavku in na ustnem izpitu.",
        sklopi=[("cleni_predlogi_odvisniki", 1), ("cleni_predlogi_odvisniki", 3), ("cleni_predlogi_odvisniki", 4), ("pridevniki_prislovi", 1), ("pridevniki_prislovi", 3),
                ("vprasanja_zaimki", 1), ("vprasanja_zaimki", 2)],
        cilji=["pravilno uporablja določni in nedoločni člen",
               "uporablja predloge časa in kraja ter oziralne odvisnike (who, which, that)",
               "primerja z pridevniki in prislovi ter uporablja too in enough",
               "tvori vprašanja in vprašalne dodatke"],
        izpit="Pravilna vprašanja potrebuješ v igri vlog na ustnem izpitu in pri iztočnici »ask about …« v sestavkih.",
        napake=["Izpustiš člen pred števnim samostalnikom v ednini (I am student).",
                "Napačen predlog časa (in Monday namesto on Monday).",
                "V vprašanju pozabiš na do ali does (Where you work?).",
                "Primerjava z more pri kratkih pridevnikih (more cheap)."]),
    "besedisce_pm": dict(
        uvod="Besedišče po tematskih področjih iz kataloga s prevodi in primeri ter besedotvorje. Na poklicni maturi štejejo besede, označene kot nujne, pogoste in občasne; besede samo za višjo raven splošne mature so izpuščene.",
        sklopi=[("besedisce", 1), ("besedisce", 3), ("besedisce", 4), ("besedisce", 6), ("besedisce", 8), ("besedisce", 9), ("besedisce", 11), ("besedisce", 14),
                ("besedotvorje", 1), ("besedotvorje", 2), ("besedotvorje", 3)],
        cilji=["uporablja besedišče splošnih tem: prosti čas, zdravje, družina, okolje, mediji, šola in delo, tehnologija",
               "prepozna in tvori besede s priponami in predponami",
               "uporablja pogoste frazne glagole in kolokacije"],
        izpit="Bogato in natančno besedišče je eno od štirih meril daljšega sestavka in eno od petih meril ustnega izpita.",
        napake=["Dobesedno prevajaš iz slovenščine (make a photo namesto take a photo).",
                "Zamenjaš lažne prijatelje (actual ≠ aktualen, eventually ≠ eventualno).",
                "Isto besedo ponavljaš (good, nice) namesto sopomenk.",
                "Pri frazni glagolih izpustiš predlog (look for, take up)."]),
    "ustni_izpit_pm": dict(
        uvod="Ustni izpit traja do 20 minut in prinese 30 točk. Izpitni listek ima tri naloge: eno splošno in dve strokovni. Spodaj so tipi nalog, splošne teme kataloga ter fraze za opis slike in pogovor.",
        sklopi=[(L, USTNI_PM), (L, SPLOSNE_TEME), ("ustni_izpit", 1), ("ustni_izpit", 2), ("opis_slike", 1), ("opis_slike", 2)],
        cilji=["sodeluje v pogovoru in igri vlog o splošnih in strokovnih temah",
               "opiše sliko, graf ali drugo iztočnico in izrazi mnenje",
               "predstavi temo in odgovarja na vprašanja izpraševalca",
               "razume in povzame kratko avtentično besedilo"],
        izpit="Ocenjujejo se sporočilnost in jasnost, jezik, besedišče, tekočnost z izgovarjavo ter sodelovanje v pogovoru, vsako 0–6 točk.",
        napake=["Odgovarjaš z eno besedo (Yes. / No.).",
                "Naučen monolog poveš, ne da bi poslušal vprašanje.",
                "Ko česa ne razumeš, molčiš namesto da vprašaš.",
                "Pri igri vlog ne prevzameš vloge (govoriš o vlogi namesto v njej)."]),
    "strokovna_anglescina_pm": dict(
        uvod="Dve od treh nalog na ustnem listku sta s strokovnih področij: strokovno izrazoslovje tvojega programa, poslovna komunikacija, informacijska in komunikacijska tehnologija, varovanje okolja, varnost na delovnem mestu ter razvoj znanosti in tehnologije.",
        sklopi=[(L, STROKA_IZRAZOSLOVJE), (L, STROKA_POSLOVNA), (L, STROKA_TEHNOLOGIJA)],
        cilji=["uporablja osnovno strokovno izrazoslovje svojega programa",
               "opiše napravo, orodje ali postopek s svojega področja",
               "se sporazumeva v poslovnih okoliščinah (telefon, e-pošta, stranka, razgovor za službo)",
               "se pogovarja o IKT, varovanju okolja, varnosti pri delu ter razvoju znanosti in tehnologije"],
        izpit="Na listku je igra vlog (stranka, sodelavec, razgovor za službo), opis naprave ali postopka ali pogovor o varnostnih znakih, grafu ali oglasu iz stroke.",
        napake=["Za stroko se ne pripraviš, ker misliš, da je izpit le iz splošnih tem.",
                "Strokovnih izrazov ne znaš izgovoriti, ker si jih le prebral.",
                "V poslovnem pogovoru si preveč neformalen (Hey, what's up?).",
                "Postopek opišeš brez povezovalcev zaporedja (first, then, finally)."]),
}
rm.POGLAVJA = POGLAVJA

# Strani, ki potrebujejo dodatne sloge strani splošne mature (tabele besedišča s stopnjami)
SLOGI = {"besedisce_pm": "besedisce"}


def dodaj_slog(slug, vir):
    s = open(os.path.join(rm.SM, vir, f"{vir}_razlaga.html"), encoding="utf-8").read()
    m = re.search(r"\n  <style>.*?</style>", s, re.S)
    pot = os.path.join(rm.IZHOD, slug, f"{slug}_razlaga.html")
    h = open(pot, encoding="utf-8").read()
    h = h.replace('  <link rel="stylesheet" href="/style/snov.css">\n', '  <link rel="stylesheet" href="/style/snov.css">' + m.group(0) + "\n", 1)
    open(pot, "w", encoding="utf-8").write(h)


if __name__ == "__main__":
    from snovi import SNOVI
    for i, (_, slug, naslov, opis) in enumerate(SNOVI["poklicna_anglescina"], 1):
        s, t = rm.zgradi(slug, f"4.{i}", naslov, opis)
        if slug in SLOGI:
            dodaj_slog(slug, SLOGI[slug])
        print(f"4.{i} {slug}: {s} sklopov, {t} tipov")
