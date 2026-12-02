# python3 tools/matura/uradne/poklicna_predsolska_vzgoja/gradi.py
# Prave pole RIC, poklicna matura, Vzgoja predšolskega otroka (2. predmet) z rešitvami in razlagami → api/data/uradne/poklicna_predsolska_vzgoja.json
# Zgradba datotek r<leto>_<rok>.py je opisana v tools/matura/uradne/pm_stroka.py.
import os
import sys

TU = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(TU, ".."))
import pm_stroka  # noqa: E402

if __name__ == "__main__":
    pm_stroka.main("poklicna_predsolska_vzgoja", "Vzgoja predšolskega otroka", TU)
