# python3 tools/matura/uradne/poklicna_zdravstvena_nega/gradi.py
# Prave pole RIC, poklicna matura, Zdravstvena nega (2. predmet) z rešitvami in razlagami → api/data/uradne/poklicna_zdravstvena_nega.json
# Zgradba datotek r<leto>_<rok>.py je opisana v tools/matura/uradne/pm_stroka.py.
import os
import sys

TU = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(TU, ".."))
import pm_stroka  # noqa: E402

if __name__ == "__main__":
    pm_stroka.main("poklicna_zdravstvena_nega", "Zdravstvena nega", TU)
