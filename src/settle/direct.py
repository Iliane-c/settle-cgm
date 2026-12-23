"""DiRECT, Newcastle part: data of the figures of Al-Mrabeh et al. 2020 (CC BY 4.0, doi 10.17632/8z6jfmvdtf.1).

The files hold no person number. Each block gives the baseline value beside the value at a later visit, so the
visits of one person are linked by their baseline value, measure by measure.
"""
import re

import openpyxl
import pandas as pd

from .config import DATA

FOLDER = DATA / "direct"
FILES = {"Figure 6/AL-MRABEH et al. _Data for Fig.6.xlsx": ["glucose", "insulin", "liver_fat", "vldl_production", "vldl_tg",
                                                             "total_tg", "pancreas_fat", "first_phase"],
         "Supplementary Figure 1/AL-MRABEH et al. _Data for Supp.Fig.1.xlsx": ["weight", None, "hba1c"]}
SIZE = {"stayed": {2: 38, 4: 28, 5: 20}, "relapsed": {2: 13, 4: 13, 5: 13}}     # visits: 2 = 5, 4 = 12, 5 = 24 months
SHEET = {"stayed": "responders", "relapsed": "relapsers"}


def blocks(sheet):
    """Yield (visit, column) of each baseline / later visit pair, in order."""
    header = {c.column: str(c.value).strip() for c in sheet[3] if c.value is not None}
    for column, name in header.items():
        later = header.get(column + 1, "")
        if re.search(r"-0?1$", name) and re.search(r"-0?[245]$", later):
            yield int(later[-1]), column


def load_blocks():
    """{(group, measure, visit): table with columns first, later} in the order of the file."""
    out = {}
    for file, measures in FILES.items():
        book = openpyxl.load_workbook(FOLDER / file, data_only=True)
        for group, name in SHEET.items():
            sheet = next(s for s in book if s.title.strip().lower() == name)
            for i, (visit, column) in enumerate(blocks(sheet)):
                measure = measures[i // 3]
                if measure is None:
                    continue
                rows = [(sheet.cell(r, column).value, sheet.cell(r, column + 1).value) for r in range(4, 4 + SIZE[group][visit])]
                table = pd.DataFrame(rows, columns=["first", "later"]).apply(pd.to_numeric, errors="coerce")
                out[group, measure, visit] = table
    return out


def load_direct():
    """One row per person who reached remission: values at 0, 5, 12 and 24 months (columns like weight_5).

    People who stayed in remission come from the 24-month list. Their row in the 5 and 12-month lists is the
    one where the baseline values of all measures agree.
    """
    data = load_blocks()
    measures = [m for ms in FILES.values() for m in ms if m]
    month = {2: 5, 4: 12, 5: 24}

    def row_in(visit, i):
        """Row of the i-th person of the 24-month list in the list of another visit."""
        n = SIZE["stayed"][visit]
        agree, clash = pd.Series(0, index=range(n)), pd.Series(False, index=range(n))
        for m in measures:
            value, others = data["stayed", m, 5]["first"][i], data["stayed", m, visit]["first"]
            same = (others - value).abs() < 1e-6
            agree += same
            clash |= ~same & others.notna() & pd.notna(value)
        fits = agree[~clash & (agree >= 5)]
        return fits.index[0] if len(fits) == 1 else None

    rows = []
    for group in ("stayed", "relapsed"):
        for i in range(SIZE[group][5]):
            person = {"relapsed": group == "relapsed"}
            for visit in (2, 4, 5):
                j = i if group == "relapsed" or visit == 5 else row_in(visit, i)
                for m in measures:
                    table = data[group, m, visit]
                    person[f"{m}_0"] = data[group, m, 5]["first"][i]
                    person[f"{m}_{month[visit]}"] = table.later[j] if j is not None else float("nan")
            rows.append(person)
    return pd.DataFrame(rows)
