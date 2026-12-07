# python3 tools/poklicna/pole_ang.py
# Vadbene maturitetne pole poklicne mature iz angleščine → api/data/matura-poklicna_anglescina.json
#
# Zgradba po katalogu PIK ANG 2026 (vsak rok ima tri izpitne pole):
#   izpitna pola 1 (50 minut, 25 točk): bralno razumevanje, tri besedila;
#   izpitna pola 2 (do 20 minut, 15 točk): slušno razumevanje, dva posnetka;
#   izpitna pola 3 (50 minut, 30 točk): A) krajši vodeni sestavek 50–70 besed (10 točk),
#                                        B) daljši vodeni ali prosti sestavek 150–180 besed (20 točk).
# Besedila, posnetki in naloge pol 1 in 2 ter naloge daljšega sestavka so iz naših vadbenih pol
# splošne mature (osnovna raven); nalogam z vprašanji odvzamemo zadnje postavke, da se točke
# ujemajo s katalogom. Naloge krajšega sestavka so napisane na novo (spodaj). Uradne pole
# poklicne mature izdaja RIC.
import json
import os
import re

KOREN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
SM = {p["id"]: p for p in json.load(open(os.path.join(KOREN, "api", "data", "matura-anglescina.json"), encoding="utf-8"))}
IZHOD = os.path.join(KOREN, "api", "data", "matura-poklicna_anglescina.json")

from snovi import SNOVI  # noqa: E402

SLUG = "poklicna_anglescina"
NASLOVI = {slug: naslov for _, slug, naslov, _ in SNOVI[SLUG]}
IME_ROKA = {"spomladanski": "spomladanski rok", "jesenski": "jesenski rok", "zimski": "zimski rok"}

# (leto PM, rok PM, rok splošne mature za pole 1–3, rok splošne mature za tretje besedilo pole 1,
#  daljši sestavek: "vodeni" (del A splošne mature) ali "prosti" (esej splošne mature))
ROKI = [
    (2026, "spomladanski", "2026-spomladanski", "2025-jesenski-2", "vodeni"),
    (2025, "spomladanski", "2025-spomladanski", "2024-spomladanski", "prosti"),
    (2025, "jesenski", "2025-jesenski", "2023-jesenski", "vodeni"),
    (2025, "zimski", "2025-jesenski-2", "2022-jesenski", "prosti"),
    (2024, "spomladanski", "2024-spomladanski", "2022-jesenski-2", "vodeni"),
    (2024, "jesenski", "2024-jesenski", "2021-spomladanski", "prosti"),
    (2024, "zimski", "2023-spomladanski", "2021-jesenski-2", "vodeni"),
    (2023, "spomladanski", "2023-jesenski", "2020-jesenski", "prosti"),
]

VIR = ("Vadbena pola Učilnica.com. Zgradba, vrsta nalog in točkovanje sledijo predmetnemu izpitnemu katalogu za poklicno maturo "
       "(angleščina, PIK ANG 2026), besedila, naloge in rešitve pa so naši. Uradne pole izdaja Državni izpitni center (RIC), ki ima nanje vse avtorske pravice.")


def sm(rok, st):
    return SM[f"anglescina-osnovna-{rok}-{st}"]


def snov(slug, sklop=None):
    return f"/views/{SLUG}/snov/{slug}/{slug}_razlaga.html" + (f"#sklop-{sklop}" if sklop else "")


def je_seznam(n):
    return '<ol class="ang-vprasanja">' in n["besedilo"] and re.search(r'<div class="rk-korak"><div class="rk-v">1\. ', n["razlaga"]) is not None


def skrajsaj(n, k):
    """Nalogi z vprašanji (ol.ang-vprasanja) obdrži le prvih k postavk: k točk."""
    if int(n["tocke"]) == k:
        return n
    assert je_seznam(n) and k < int(n["tocke"]), (n["oznaka"], k)
    b = n["besedilo"]
    zac = b.index('<ol class="ang-vprasanja">')
    i = b.index(f'<li><span class="ang-st">{k + 1}.</span>', zac)
    # konec seznama: </ol>, ki zapre ol.ang-vprasanja (seznam ima lahko vgnezdene sezname)
    globina, j = 0, zac
    for m in re.finditer(r"<ol\b|</ol>", b[zac:]):
        globina += 1 if m.group(0) == "<ol" else -1
        if globina == 0:
            j = zac + m.start()
            break
    b = b[:i] + b[j:]
    deli = n["rezultat"].split("<br>")
    assert len(deli) == int(n["tocke"]), n["oznaka"]
    r = "<br>".join(deli[:k])
    raz = n["razlaga"]
    for st in range(k + 1, int(n["tocke"]) + 1):
        novo = re.sub(rf'<div class="rk-korak"><div class="rk-v">{st}\. .*?</div><div class="rk-kom">.*?</div></div>', "", raz, count=1, flags=re.S)
        assert novo != raz, (n["oznaka"], st)
        raz = novo
    return {**n, "tocke": k, "besedilo": b, "rezultat": r, "razlaga": raz}


def task(n, i):
    return re.sub(r"^Task \d+", f"Task {i}", n["oznaka"])


def kopija(n, nid, oznaka, poglavje, sklop=None):
    x = {"id": nid, "oznaka": oznaka, "poglavje": [poglavje], "snov": snov(poglavje, sklop), "snovNaslov": NASLOVI[poglavje],
         "tocke": int(n["tocke"]), "besedilo": n["besedilo"], "rezultat": n["rezultat"], "razlaga": n["razlaga"]}
    for k in ("tip", "preverjanje"):
        if n.get(k):
            x[k] = n[k]
    return x


def pola1(leto, rok, vir, dodatni):
    a = sm(vir, 1)["naloge"][:2]
    ostane = 25 - sum(int(n["tocke"]) for n in a)
    tretja = next(n for n in sm(dodatni, 1)["naloge"][:2] if je_seznam(n) and int(n["tocke"]) >= ostane)
    naloge = a + [skrajsaj(tretja, ostane)]
    assert sum(int(n["tocke"]) for n in naloge) == 25
    return {
        "stevilka": 1,
        "naslov": f"Angleščina, poklicna matura, {IME_ROKA[rok]} {leto}, izpitna pola 1: bralno razumevanje (vadbena pola Učilnica.com)",
        "navodilo": "50 minut, 25 točk. Tri besedila z nalogami, vsaka pravilna rešitev je vredna 1 točko. Dovoljena sta enojezični in dvojezični slovar.",
        "deli": {"A": "BRALNO RAZUMEVANJE"},
        "naloge": [kopija(n, f"A{i}", task(n, i), "bralno_razumevanje_pm") for i, n in enumerate(naloge, 1)],
    }


def pola2(leto, rok, vir):
    a, b = sm(vir, 2)["naloge"][:2]
    presezek = int(a["tocke"]) + int(b["tocke"]) - 15
    assert presezek >= 0
    # odvzamemo postavke daljši nalogi (ali obema, če ena ne zadošča)
    if int(b["tocke"]) >= int(a["tocke"]) and je_seznam(b) or not je_seznam(a):
        b = skrajsaj(b, int(b["tocke"]) - presezek)
    else:
        a = skrajsaj(a, int(a["tocke"]) - presezek)
    assert int(a["tocke"]) + int(b["tocke"]) == 15
    return {
        "stevilka": 2,
        "naslov": f"Angleščina, poklicna matura, {IME_ROKA[rok]} {leto}, izpitna pola 2: slušno razumevanje (vadbena pola Učilnica.com)",
        "navodilo": "do 20 minut, 15 točk. Dva posnetka, vsakega poslušaš dvakrat. Dovoljena sta enojezični in dvojezični slovar.",
        "vir_dodatek": " Besedila posnetkov so naša, prebere jih bralnik v brskalniku.",
        "deli": {"A": "SLUŠNO RAZUMEVANJE"},
        "naloge": [kopija(n, f"A{i}", task(n, i), "slusno_razumevanje_pm", 2) for i, n in enumerate((a, b), 1)],
    }


def daljsi(n, nacin):
    """Del A (vodeni) ali esej (prosti) splošne mature → daljši sestavek 150–180 besed."""
    def popravi(t):
        t = re.sub(r"120[–-]150 words", "150–180 words", t)
        t = re.sub(r"220[–-]250 words", "150–180 words", t)
        t = re.sub(r"120[–-]150 besed", "150–180 besed", t)
        t = re.sub(r"220[–-]250 besed", "150–180 besed", t)
        t = t.replace("Preštej besede (120–150)", "Preštej besede (150–180)").replace("Preštej besede: 120–150", "Preštej besede: 150–180")
        t = re.sub(r"Število besed: (\d+) \(zahtevanih 120–150\)\.",
                   r"Število besed: \1. Zgled je pisan za splošno maturo (120–150 besed); na poklicni maturi napiši 150–180 besed, zato vsako iztočnico razvij še z eno povedjo (razlog ali primer).", t)
        t = re.sub(r"Število besed: (\d+) \(zahtevanih 220–250\)\.",
                   r"Število besed: \1. Zgled je pisan za splošno maturo (220–250 besed); na poklicni maturi napiši 150–180 besed, zato naj ima jedro dva argumenta s po dvema ali tremi povedmi.", t)
        return t
    vrsta = re.sub(r"^[AB]\)\s*", "", n["oznaka"]).split(" (")[0]
    oznaka = f"B) {vrsta} (150–180 words)" if nacin == "vodeni" else "B) Free composition (150–180 words)"
    x = kopija({**n, "tocke": 20, "besedilo": popravi(n["besedilo"]), "rezultat": popravi(n["rezultat"]), "razlaga": popravi(n["razlaga"])},
               "B1", oznaka, "daljsi_sestavek_pm")
    if nacin == "prosti":
        x["besedilo"] = x["besedilo"].replace("Choose ONE essay title.", "Choose ONE title.").replace("the essay title you have chosen", "the title you have chosen")
        x["besedilo"] = x["besedilo"].replace("How far do you agree or disagree with the statement?", "Write a composition in which you say how far you agree or disagree with the statement.")
    assert not re.search(r"120[–-]150|220[–-]250 words", x["besedilo"] + x["rezultat"]), x["besedilo"][:200]
    return x


def pola3(leto, rok, vir, nacin, krajsi):
    s3 = sm(vir, 3)["naloge"]
    b = daljsi(s3[0] if nacin == "vodeni" else s3[1], nacin)
    a = {"id": "A1", "oznaka": f"A) {krajsi['vrsta']} (50–70 words)", "poglavje": ["krajsi_sestavek_pm"],
         "snov": snov("krajsi_sestavek_pm", 1), "snovNaslov": NASLOVI["krajsi_sestavek_pm"], "tocke": 10, "tip": "esej",
         "besedilo": krajsi_besedilo(krajsi), "rezultat": krajsi["rezultat"], "razlaga": krajsi_razlaga(krajsi)}
    return {
        "stevilka": 3,
        "naslov": f"Angleščina, poklicna matura, {IME_ROKA[rok]} {leto}, izpitna pola 3: pisno sporočanje (vadbena pola Učilnica.com)",
        "navodilo": "50 minut (15 + 35). Del A: krajši vodeni sestavek, 50–70 besed (10 točk). Del B: daljši " + ("vodeni" if nacin == "vodeni" else "prosti") + " sestavek, 150–180 besed (20 točk). Dovoljena sta enojezični in dvojezični slovar.",
        "deli": {"A": "A) KRAJŠI PISNI SESTAVEK", "B": "B) DALJŠI PISNI SESTAVEK"},
        "naloge": [a, b],
    }


# ------------------------------------------------------------------ krajši sestavki (lastni)

KRAJSI = [
    dict(vrsta="E-mail", naslov="E-mail to a friend",
         uvod="Your English-speaking friend Sam is coming to visit you in Slovenia next month.",
         naloga="Write an e-mail of 50–70 words to Sam in which you:",
         iztocnice=["say how you feel about the visit,", "suggest two things you can do together,", "tell Sam what to bring."],
         glava="Hi Sam,", slog="neformalno",
         rezultat="Neformalno e-sporočilo z nagovorom in pozdravom ter vsemi tremi iztočnicami (občutki, dve dejavnosti, kaj naj prinese); 50–70 besed.",
         zgled="""Hi Sam,
I'm so excited that you're coming next month! We could go hiking in the Julian Alps and spend a day in Ljubljana, where there are lots of nice cafés by the river. Don't forget to bring good walking shoes and a warm jacket, because it can be cold in the mountains in the evening.
Can't wait to see you!
Nika"""),
    dict(vrsta="Note", naslov="Note to your flatmate",
         uvod="You share a flat with an exchange student, Alex. You have to leave early tomorrow morning and you will not see Alex.",
         naloga="Write a note of 50–70 words to Alex in which you:",
         iztocnice=["explain where you are going and why,", "ask Alex to do something for you while you are away,", "say when you will be back."],
         glava="Alex,", slog="neformalno",
         rezultat="Kratko neformalno sporočilo z vsemi tremi iztočnicami (kam in zakaj, prošnja, kdaj se vrneš); 50–70 besed.",
         zgled="""Alex,
I'm leaving at six tomorrow morning because I'm going to Maribor for a job interview at a car parts company. Could you please water my plants on Thursday and take the parcel from the post office for me? The receipt is on the kitchen table. I'll be back on Friday evening, so let's have dinner together then.
Thanks a lot!
Matej"""),
    dict(vrsta="Notice", naslov="Notice for the school noticeboard",
         uvod="You lost your phone at school yesterday.",
         naloga="Write a notice of 50–70 words for the school noticeboard in which you:",
         iztocnice=["say when and where you lost the phone,", "describe the phone,", "explain how people can contact you."],
         glava="", slog="nevtralno",
         rezultat="Obvestilo z naslovom in vsemi tremi iztočnicami (kdaj in kje, opis telefona, kako te dobijo); 50–70 besed.",
         zgled="""LOST PHONE
I lost my phone yesterday afternoon, probably in the school canteen or in the gym after the basketball match. It is a black Samsung in a dark blue case with a small sticker of a tiger on the back. There is a photo of my dog on the screen. If you find it, please give it to the school secretary or e-mail me at jan.k@email.si. Thank you!"""),
    dict(vrsta="Invitation", naslov="Invitation to a party",
         uvod="You are organising a party to celebrate the end of the school year.",
         naloga="Write an invitation of 50–70 words to your English classmates in which you:",
         iztocnice=["say when and where the party is,", "describe what you are going to do,", "ask them to bring something."],
         glava="Hi everyone,", slog="neformalno",
         rezultat="Neformalno vabilo z vsemi tremi iztočnicami (kdaj in kje, program, kaj naj prinesejo) in prošnjo za odgovor; 50–70 besed.",
         zgled="""Hi everyone,
We've finished another school year, so let's celebrate! I'm having a barbecue party in my garden on Saturday, 21 June, from 7 p.m. We'll grill some food, play volleyball and listen to music until late. Could you each bring a drink or a salad? Please let me know by Wednesday if you can come.
See you there!
Eva"""),
    dict(vrsta="Postcard", naslov="Postcard from a trip",
         uvod="You are on a school trip abroad.",
         naloga="Write a postcard of 50–70 words to your English-speaking cousin in which you:",
         iztocnice=["say where you are and who you are with,", "describe what you have done so far,", "say what you are going to do next."],
         glava="Dear Emma,", slog="neformalno",
         rezultat="Razglednica z nagovorom, vsemi tremi iztočnicami (kje in s kom, kaj si že počel, kaj boš še) in pozdravom; 50–70 besed.",
         zgled="""Dear Emma,
Greetings from Vienna! I'm here on a three-day school trip with my class and two teachers. Yesterday we visited Schönbrunn Palace and in the evening we ate the famous Sachertorte, which was delicious. Today we've been to a science museum. Tomorrow we're going to see a concert, and then we'll take the train home.
Lots of love,
Tim"""),
    dict(vrsta="E-mail", naslov="Reply to an advertisement",
         uvod="You have seen this advertisement in a local English newspaper: <em>Summer job: assistant at a tourist information centre. Good English needed.</em>",
         naloga="Write an e-mail of 50–70 words to the manager in which you:",
         iztocnice=["say why you are interested in the job,", "describe your experience or skills,", "ask about the working hours."],
         glava="Dear Sir or Madam,", slog="formalno",
         rezultat="Kratko formalno e-sporočilo (prijava) s formalnim nagovorom in zaključkom ter vsemi tremi iztočnicami (zanimanje, izkušnje, vprašanje o delovnem času); 50–70 besed, brez skrajšanih oblik.",
         zgled="""Dear Sir or Madam,
I am writing to apply for the summer job at your tourist information centre. I enjoy meeting people from other countries and I know my town very well. Last year I worked as a waiter, so I am used to dealing with customers in English. Could you please tell me what the working hours are?
Yours faithfully,
Lara Kos"""),
    dict(vrsta="E-mail", naslov="E-mail to your teacher",
         uvod="You cannot come to your English lesson tomorrow, when you were supposed to give a presentation.",
         naloga="Write an e-mail of 50–70 words to your English teacher, Mr Brown, in which you:",
         iztocnice=["apologise and explain why you cannot come,", "suggest another day for your presentation,", "ask about the homework."],
         glava="Dear Mr Brown,", slog="formalno",
         rezultat="Vljudno e-sporočilo učitelju z opravičilom in razlogom, predlogom drugega dne in vprašanjem o domači nalogi; 50–70 besed.",
         zgled="""Dear Mr Brown,
I am sorry, but I cannot come to the English lesson tomorrow because I have to go to the dentist in the morning. Would it be possible to give my presentation on renewable energy next Monday instead? Could you also tell me which exercises we have to do for homework?
Thank you for your understanding.
Kind regards,
Žiga Horvat"""),
    dict(vrsta="Message", naslov="Message to a colleague",
         uvod="You work part-time at a hotel reception. A guest has called while your colleague Chris was at lunch.",
         naloga="Write a message of 50–70 words to Chris in which you:",
         iztocnice=["say who called and when,", "explain what the guest wants,", "tell Chris what to do."],
         glava="Chris,", slog="nevtralno",
         rezultat="Sporočilo sodelavcu z vsemi tremi iztočnicami (kdo in kdaj je klical, kaj gost želi, kaj naj sodelavec stori); 50–70 besed.",
         zgled="""Chris,
Mrs Taylor from room 214 called at about half past twelve. She would like to stay two more nights, until Sunday, and she wants to know if we can book a taxi to the airport for Monday at 6 a.m. Please check if the room is free and call her back on 040 555 321 before 4 p.m.
Thanks,
Ana"""),
]


def krajsi_besedilo(k):
    izt = "".join(f"<li>{t}</li>" for t in k["iztocnice"])
    glava = f'<div class="ang-glava">{k["glava"]}</div>' if k["glava"] else ""
    return (f'<p class="pola-naslov-naloge"><strong>{k["naslov"]}</strong></p><p>{k["uvod"]}</p>'
            f'<p>{k["naloga"]}</p><ul>{izt}</ul>{glava}')


def stevilo_besed(t):
    return len(re.findall(r"[A-Za-zÀ-ž0-9][\w'’.:@-]*", t))


def krajsi_razlaga(k):
    n = stevilo_besed(k["zgled"])
    assert 50 <= n <= 70, (k["naslov"], n)
    sez = "".join(f"<li>{t.rstrip(',.')}</li>" for t in k["iztocnice"])
    zgled = "".join(f"<p>{p}</p>" for p in k["zgled"].split("\n"))
    slog = {"formalno": "Formalni slog: formalni nagovor in zaključek, brez skrajšanih oblik (I am, I cannot), vljudna vprašanja (Could you please …?).",
            "neformalno": "Neformalni slog: sproščen nagovor (Hi …, Dear …), skrajšane oblike so dovoljene (I'm, can't), prijazen zaključek (See you!, Love,).",
            "nevtralno": "Nevtralni slog: kratke, jasne povedi z vsemi podatki (kdo, kaj, kdaj, kje), brez nepotrebnih okraskov."}[k["slog"]]
    return (f'<div class="pis-seznam"><h5>Kaj zahteva navodilo: kontrolni seznam</h5><p>Vsaka vrstica je ena zahteva. Vsaka mora biti v tvojem besedilu jasno vidna; ko jo napišeš, jo odkljukaj.</p>'
            f'<ol><li>{k["vrsta"]} (50–70 words)</li>{sez}</ol></div>'
            f'<details class="pis-vodnik" open><summary>Kako napišeš krajši sestavek</summary><ul><li>{slog}</li>'
            f'<li>Vsaka iztočnica dobi eno ali dve povedi. Povedi poveži (and, but, because, so, then).</li>'
            f'<li>Merila: sporočilnost 0–4 (vse iztočnice, jasno sporočilo), jezik in besedišče 0–4, vezljivost 0–2.</li>'
            f'<li>Preštej besede: 50–70. Nagovor in pozdrav štejeta.</li></ul></details>'
            f'<div class="pis-zgled"><h5>Zgledno besedilo (eden od mogočih odgovorov)</h5><div lang="en">{zgled}</div>'
            f'<p lang="sl">Število besed: {n} (zahtevanih 50–70). Zgled je eden od mogočih odgovorov; tvoje besedilo je lahko drugačno, a mora izpolniti vse zahteve iz navodila.</p></div>')


def pole_roka(i, leto, rok, vir, dodatni, nacin):
    out = []
    for p in (pola1(leto, rok, vir, dodatni), pola2(leto, rok, vir), pola3(leto, rok, vir, nacin, KRAJSI[i])):
        dodatek = p.pop("vir_dodatek", "")
        out.append({"id": f"{SLUG}-{leto}-{rok}-{p['stevilka']}", "predmet": SLUG, "raven": "enotna", "leto": leto, "rok": rok,
                    "izvedba": 1, "pdf": None, **{k: p[k] for k in ("stevilka", "naslov", "navodilo")}, "vir": VIR + dodatek,
                    "deli": p["deli"], "naloge": p["naloge"]})
    return out


if __name__ == "__main__":
    pole = [p for i, r in enumerate(ROKI) for p in pole_roka(i, *r)]
    with open(IZHOD, "w", encoding="utf-8") as f:
        f.write("[\n" + ",\n".join(json.dumps(p, ensure_ascii=False) for p in pole) + "\n]\n")
    print(f"{len(pole)} pol, {sum(len(p['naloge']) for p in pole)} nalog")
    for p in pole:
        print(p["id"], [(n["id"], n["oznaka"], n["tocke"]) for n in p["naloge"]])
