"""Confirmation A: NHANES August 2021 to August 2023. Run once, after the plan is public.

Usage: python scripts/confirm_nhanes.py https://osf.io/xxxxx
Plan: docs/en/frozen-plan.md. Use "rehearsal" instead of the link to test the code on 2017-2018, already analysed.
"""
import sys

import pandas as pd

import _common  # noqa: F401  (makes src/ importable)
from settle.config import FASTING_GLUCOSE_MAX, HBA1C_MAX, RESULTS
from settle.nhanes import load_fasting
from settle.survey import share

HIGH_INSULIN, OBESE = 10, 30
A1_LIMIT, A2_LIMIT = 0.20, 0.25


def verdict(low, high, limit):
    return "supported" if low > limit else "contradicted" if high < limit else "undetermined"


link = sys.argv[1] if len(sys.argv) > 1 else ""
rehearsal = link == "rehearsal"
if not (rehearsal or link.startswith("https://osf.io/")):
    sys.exit("Register the plan first, then give its link: python scripts/confirm_nhanes.py https://osf.io/xxxxx")

people = load_fasting("J" if rehearsal else "L")
normal = (people.hba1c < HBA1C_MAX) & (people.fasting_glucose < FASTING_GLUCOSE_MAX)
hidden = normal & (people.insulin >= HIGH_INSULIN)
rows = []
for name, yes, among, limit in (("A1", people.insulin >= HIGH_INSULIN, normal, A1_LIMIT),
                                ("A2", people.bmi < OBESE, hidden & people.bmi.notna(), A2_LIMIT)):
    value, low, high = share(people, yes, among)
    rows.append({"hypothesis": name, "people": int(among.sum()), "share": value, "ci_low": low, "ci_high": high,
                 "limit": limit, "result": verdict(low, high, limit), "plan": link})
table = pd.DataFrame(rows)
print(table.round(3).to_string(index=False))
if not rehearsal:
    table.to_csv(RESULTS / "confirmation_nhanes.csv", index=False)
