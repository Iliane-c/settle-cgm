"""NHANES 2005 to 2018: one row per adult without known diabetes, with fasting blood tests."""
import numpy as np
import pandas as pd

from .config import DATA

FOLDER = DATA / "nhanes"
CYCLES = {"D": 2005, "E": 2007, "F": 2009, "G": 2011, "H": 2013, "I": 2015, "J": 2017}   # file letter: first year
TOSOH = ("H", "I", "J")       # cycles measured on the Tosoh insulin assay
SMOKING = {1: "current", 2: "current", 3: "former"}


# Insulin conversions published by the survey (uU/mL)
def mercodia_to_roche(x):
    return 0.8868 * x + 0.0011 * x**2 - 0.0744      # GLU_G documentation


def roche_to_tosoh(x):
    return 10 ** (1.024 * np.log10(x) - 0.0802)     # INS_H documentation


def tosoh_to_roche(x):
    return 10 ** (0.9765 * np.log10(x) + 0.07832)   # INS_H documentation


def _read(name, columns):
    table = pd.read_sas(FOLDER / f"{name}.xpt", format="xport")
    return table[["SEQN", *columns]].set_index("SEQN")


def _deaths(year):
    """Fixed-width file. Columns from the survey's own reading program."""
    table = pd.read_fwf(FOLDER / f"deaths_{year}.dat", colspecs=[(0, 14), (15, 16), (45, 48)],
                        names=["SEQN", "died", "months"], na_values=["."])
    return table.set_index("SEQN")


def _cycle(letter):
    insulin_file = f"INS_{letter}" if letter in TOSOH else f"GLU_{letter}"
    pills = "DID070" if letter in ("D", "E") else "DIQ070"
    people = _read(f"DEMO_{letter}", ["RIDAGEYR", "RIAGENDR", "RIDRETH1", "DMDEDUC2", "RIDEXPRG", "SDMVSTRA", "SDMVPSU"])
    people = people.join([
        _read(f"GLU_{letter}", ["LBXGLU", "WTSAF2YR"]), _read(insulin_file, ["LBXIN"]),
        _read(f"GHB_{letter}", ["LBXGH"]), _read(f"BMX_{letter}", ["BMXBMI"]),
        _read(f"DIQ_{letter}", ["DIQ010", "DIQ050", pills]).rename(columns={pills: "pills"}),
        _read(f"SMQ_{letter}", ["SMQ020", "SMQ040"]), _deaths(CYCLES[letter]),
    ])
    if letter != "J":     # the glucose drink test stopped in 2016
        people = people.join(_read(f"OGTT_{letter}", ["LBXGLT", "WTSOG2YR"]))
    return people.assign(cycle=letter)


def load_nhanes():
    """Adults (20+), fasting, not pregnant, no known diabetes, with HbA1c, glucose and insulin."""
    p = pd.concat([_cycle(letter) for letter in CYCLES])
    keep = (p.RIDAGEYR >= 20) & (p.WTSAF2YR > 0) & (p.RIDEXPRG != 1)
    keep &= (p.DIQ010 != 1) & (p.DIQ050 != 1) & (p.pills != 1)
    p = p[keep & p[["LBXGH", "LBXGLU", "LBXIN"]].notna().all(axis=1)]

    insulin = p.LBXIN.where(~p.cycle.isin(["D", "E", "F"]), mercodia_to_roche(p.LBXIN))
    insulin = insulin.where(p.cycle.isin(TOSOH), roche_to_tosoh(insulin))
    smoking = p.SMQ040.map(SMOKING).where(p.SMQ020 == 1, p.SMQ020.map({2: "never"}))
    return pd.DataFrame({
        "cycle": p.cycle, "weight": p.WTSAF2YR, "stratum": p.SDMVSTRA, "unit": p.SDMVPSU,
        "age": p.RIDAGEYR, "woman": (p.RIAGENDR == 2).astype(int), "ethnicity": p.RIDRETH1,
        "education": p.DMDEDUC2.map({1: "low", 2: "low", 3: "middle", 4: "high", 5: "high"}),
        "smoking": smoking, "bmi": p.BMXBMI, "hba1c": p.LBXGH, "fasting_glucose": p.LBXGLU,
        "insulin": insulin,          # Tosoh scale
        "glucose_2h": p.LBXGLT, "drink_weight": p.WTSOG2YR,
        "died": p.died, "years": p.months / 12,
    })


def load_fasting(letter):
    """One Tosoh cycle, only what the confirmation needs. Same rules as load_nhanes."""
    p = _read(f"DEMO_{letter}", ["RIDAGEYR", "RIDEXPRG", "SDMVSTRA", "SDMVPSU"]).join([
        _read(f"GLU_{letter}", ["LBXGLU", "WTSAF2YR"]), _read(f"INS_{letter}", ["LBXIN"]),
        _read(f"GHB_{letter}", ["LBXGH"]), _read(f"BMX_{letter}", ["BMXBMI"]),
        _read(f"DIQ_{letter}", ["DIQ010", "DIQ050", "DIQ070"])])
    keep = (p.RIDAGEYR >= 20) & (p.WTSAF2YR > 0) & (p.RIDEXPRG != 1)
    keep &= (p.DIQ010 != 1) & (p.DIQ050 != 1) & (p.DIQ070 != 1)
    p = p[keep & p[["LBXGH", "LBXGLU", "LBXIN"]].notna().all(axis=1)]
    return p.rename(columns={"WTSAF2YR": "weight", "SDMVSTRA": "stratum", "SDMVPSU": "unit", "LBXGH": "hba1c",
                             "LBXGLU": "fasting_glucose", "LBXIN": "insulin", "BMXBMI": "bmi"})
