# Predmeti poklicne mature, ki imajo (zaenkrat) samo snov: prvi predmet v jeziku narodne skupnosti
# (italijanščina, madžarščina) in drugi (strokovni) predmeti. Vsak modul v tej mapi opiše en predmet:
#
#   PREDMET = dict(ime, rod, opis, sklopi, meta, izpit, katalog, kartica, osnova)
#   POGLAVJA = [P(sklop, slug, naslov, opis, uvod, cilji, izpit, napake, deli)]
#
# Iz tega snovi.py naredi vrstice v api/data/snovi.json, strani.py okvir predmeta (stran predmeta,
# pregled snovi, meni, kartica na naslovnici), razlage_pm.py pa strani z razlago.
#
# Besedilo razlage (teorija v D) je v preprostem zapisu, ločeni z eno prazno vrstico:
#   ## Naslov            podnaslov (h4)
#   - alineja            seznam (vse vrstice bloka se začnejo z »- «)
#   | a | b |            tabela (prva vrstica je glava)
#   > besedilo           poudarjen okvir (formula, pravilo)
#   drugo                odstavek
# V vrstici: **krepko**, HTML (<sub>, <sup>, <em>) je dovoljen.
import importlib
import os
from collections import namedtuple

P = namedtuple("P", "sklop slug naslov opis uvod cilji izpit napake deli")


def D(naslov, podnaslov, teorija, *tipi):
    """Podpoglavje (sklop na strani): naslov, podnaslov, teorija v preprostem zapisu, tipi nalog."""
    return (naslov, podnaslov, teorija, tipi)


def T(naslov, naloga, prepoznaj, kljucne, *koraki):
    """Tip naloge: kljucne so ločene s podpičjem, koraki so pari (korak, primer na nalogi)."""
    return (naslov, naloga, prepoznaj, [k.strip() for k in kljucne.split(";") if k.strip()], list(koraki))


# vrstni red: prvi predmet, nato drugi (strokovni) predmeti po abecedi (kemija je v strani.py)
MODULI = [
    "italijanscina", "madzarscina",
    "avtomehatronika", "elektrotehnika", "farmacija", "frizerstvo", "gastronomija_turisticne",
    "gastronomija_turizem", "gospodarstvo", "graditev_objektov", "kmetijstvo", "kozmetika", "logistika",
    "medijska_tehnologija", "mehatronika", "naravovarstvo", "aranzerstvo", "racunalnistvo", "strojnistvo",
    "veterinarstvo", "predsolska_vzgoja", "zasebno_varovanje", "zdravstvena_nega", "zivilstvo",
]


def vsi():
    """[(slug predmeta, PREDMET, POGLAVJA)] za module, ki že obstajajo."""
    out = []
    mapa = os.path.dirname(os.path.abspath(__file__))
    for m in MODULI:
        if not os.path.exists(os.path.join(mapa, m + ".py")):
            continue
        mod = importlib.import_module(f"predmeti_pm.{m}")
        out.append((f"poklicna_{m}", mod.PREDMET, mod.POGLAVJA))
    return out
