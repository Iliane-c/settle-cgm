"""Every rule of the study in one place. Changing a value here changes all modules."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
RESULTS = ROOT / "results"

# "Normal blood tests": both values below these limits
HBA1C_MAX = 5.7          # %
FASTING_GLUCOSE_MAX = 100  # mg/dL

# Insulin resistance: steady-state plasma glucose (SSPG) at or above this value
SSPG_RESISTANT = 120     # mg/dL

# A sensor day is used if this share of readings is present
MIN_DAY_COVERAGE = 0.8
MIN_DAYS = 3

# Statistics
SENSITIVE_LEFT_ALONE = 0.9   # share of sensitive people who get no alert
N_BOOTSTRAP = 10_000
SEED = 20261222
