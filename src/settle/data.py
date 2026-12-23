"""One loader per cohort. Each returns one row per person."""
import pandas as pd

from .config import DATA, FASTING_GLUCOSE_MAX, HBA1C_MAX
from .features import mean_glucose

HALL_COLUMNS = {
    "A1C": "hba1c", "FBG": "fasting_glucose", "SSPG": "sspg", "BMI": "bmi",
    "insulin": "insulin", "Trg": "triglycerides", "HDL": "hdl", "ogtt.2hr": "glucose_2h",
}


def load_hall(path=DATA / "hall" / "hall.csv"):
    """Hall et al. 2018: one sensor, SSPG and blood tests."""
    raw = pd.read_csv(path, usecols=["id", "time", "gl", *HALL_COLUMNS], parse_dates=["time"])
    people = raw.groupby("id")[list(HALL_COLUMNS)].first().rename(columns=HALL_COLUMNS)
    people = people.mask(people < 0)  # the source codes a missing value as -1
    people["sensor_mean"] = pd.Series(
        {pid: mean_glucose(d.time, d.gl, "5min") for pid, d in raw.groupby("id")}
    )
    people["tg_hdl"] = people.triglycerides / people.hdl
    return people.dropna(subset=["sensor_mean", "sspg", "hba1c", "fasting_glucose"])


def load_cgmacros(folder=DATA / "CGMacros"):
    """CGMacros: two sensors worn together, fasting insulin, no SSPG."""
    bio = pd.read_csv(folder / "bio.csv").rename(columns=str.strip).set_index("subject")
    people = bio.rename(columns={
        "A1c PDL (Lab)": "hba1c", "Fasting GLU - PDL (Lab)": "fasting_glucose", "Insulin": "insulin",
    })[["hba1c", "fasting_glucose", "insulin"]]
    sensors = {}
    for path in sorted(folder.glob("CGMacros-*/CGMacros-*.csv")):
        trace = pd.read_csv(path, usecols=["Timestamp", "Libre GL", "Dexcom GL"], parse_dates=["Timestamp"])
        sensors[int(path.stem.split("-")[1])] = {
            name: mean_glucose(trace.Timestamp, trace[column], "1min")
            for name, column in (("dexcom_mean", "Dexcom GL"), ("libre_mean", "Libre GL"))
        }
    people = people.join(pd.DataFrame.from_dict(sensors, orient="index"), how="inner")
    people["homa_ir"] = people.fasting_glucose * people.insulin / 405
    return people


def normal_blood_tests(people):
    """Keep people whose HbA1c and fasting glucose are both normal."""
    return people[(people.hba1c < HBA1C_MAX) & (people.fasting_glucose < FASTING_GLUCOSE_MAX)]


# Metwally publishes BMI as a category only: ranked from lowest to highest
# Outside the sensor's range the file says "Low" or "High": use the range limits (mg/dL)
SENSOR_LIMITS = {"Low": 40, "High": 400}

BMI_CLASSES = {"<18.5": 1, "18.5-24.9": 2, "25-29.9": 3, "30-34.9": 4, "35-39.9": 5}


def load_metwally(folder=DATA / "metwally"):
    """Metwally et al. 2025: confirmation cohort. SSPG and disposition index, no insulin or lipids.

    A few people have two visits: their values are averaged.
    """
    def per_person(name, columns):
        table = pd.read_csv(folder / name, usecols=["SubjectID", *columns])
        if "BMI" in columns:
            table["BMI"] = table.BMI.map(BMI_CLASSES)
        return table.groupby("SubjectID")[columns].mean()

    people = per_person("filtered_study_participants_characteristics.csv", ["HbA1c", "FPG", "BMI", "OGTT_2h"])
    people = people.join(per_person("filtered_metabolic_tests.csv", ["sspg", "di"]))
    people = people.rename(columns={"HbA1c": "hba1c", "FPG": "fasting_glucose",
                                    "BMI": "bmi_class", "OGTT_2h": "glucose_2h"})
    cgm = pd.read_csv(folder / "filtered_cgm_03222026.csv", parse_dates=["timestamp"])
    cgm["glucose_value"] = pd.to_numeric(cgm.glucose_value.replace(SENSOR_LIMITS))
    people["sensor_mean"] = pd.Series(
        {pid: mean_glucose(d.timestamp, d.glucose_value, "5min") for pid, d in cgm.groupby("subject")}
    )
    return people.dropna(subset=["sensor_mean", "sspg", "hba1c", "fasting_glucose"])
