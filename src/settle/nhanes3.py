"""NHANES III (1988 to 1994): adults with normal blood tests, and deaths up to 2019."""
import re

import numpy as np
import pandas as pd

from .config import DATA, FASTING_GLUCOSE_MAX, HBA1C_MAX

FOLDER = DATA / "nhanes3"


def columns_of(program):
    """Column positions written in the INPUT block of the survey's own reading program."""
    block = re.search(r"\bINPUT\b(.*?);", program, flags=re.S | re.I).group(1)
    return {name.upper(): (int(start) - 1, int(end or start))
            for name, start, end in re.findall(r"([A-Za-z]\w*)\s+\$?\s*(\d+)(?:\s*-\s*(\d+))?", block)}


def _read(name, wanted):
    where = columns_of((FOLDER / f"{name}.sas").read_text(errors="replace"))
    table = pd.read_fwf(FOLDER / f"{name}.dat", colspecs=[where[w] for w in wanted], names=wanted, dtype=str)
    for w in wanted:
        width = where[w][1] - where[w][0]
        if width >= 3 and not w.startswith("WT") and w != "SEQN":
            table[w] = table[w].mask(table[w].str.fullmatch(r"8+|7+|9+") & (table[w].str.len() == width))   # "no value" codes
    return table.apply(pd.to_numeric, errors="coerce").set_index("SEQN")


def _deaths():
    """Same layout as the other survey years. `diabetes` is 1 if the certificate mentions it."""
    table = pd.read_fwf(FOLDER / "deaths.dat", colspecs=[(0, 14), (14, 15), (15, 16), (19, 20), (45, 48)],
                        names=["SEQN", "eligible", "died", "diabetes", "months"], na_values=["."])
    return table[table.eligible == 1].set_index("SEQN")


def load_nhanes3(phase, registration=""):
    """People with normal blood tests. Phase 2 opens only with the link of a public registration."""
    if phase != 1 and not registration.startswith("https://osf.io/"):
        raise PermissionError("Phase 2 is sealed: register the plan first (docs/en/module12-thirty-years.md)")
    lab = _read("lab", ["SEQN", "SDPPHASE", f"SDPSTRA{phase}", f"SDPPSU{phase}", f"WTPFSD{phase}", "HSAGEIR", "HSSEX",
                        "DMARETHN", "PHPFAST", "GHP", "G1P", "G2P", "I1P", "I2P"])
    lab = lab[lab.SDPPHASE == phase]
    p = lab.join([_read("adult", ["SEQN", "HAD1", "HAD6", "HAD10"]), _read("exam", ["SEQN", "BMPBMI", "MAPF12R"]), _deaths()])
    keep = p.HSAGEIR.between(20, 79) & (p[f"WTPFSD{phase}"] > 0) & (p.PHPFAST >= 8) & (p.PHPFAST < 24)
    keep &= (p.HAD1 != 1) & (p.HAD6 != 1) & (p.HAD10 != 1) & (p.MAPF12R != 1)
    keep &= (p.GHP < HBA1C_MAX) & (p.G1P < FASTING_GLUCOSE_MAX) & (p.I1P > 0) & p.BMPBMI.notna() & (p.months > 0)
    p = p[keep]
    return pd.DataFrame({
        "weight": p[f"WTPFSD{phase}"], "stratum": p[f"SDPSTRA{phase}"], "unit": p[f"SDPPSU{phase}"],
        "age": p.HSAGEIR, "leave": p.HSAGEIR + p.months / 12, "woman": (p.HSSEX == 2).astype(int),
        "ethnicity": p.DMARETHN, "bmi": p.BMPBMI, "hba1c": p.GHP, "fasting_glucose": p.G1P,
        "insulin": p.I1P, "glucose_2h": p.G2P, "insulin_2h": p.I2P,
        "died": p.died == 1, "died_with_diabetes": (p.died == 1) & (p.diabetes == 1),
        "insulin_doubling": np.log2(p.I1P),
    })
