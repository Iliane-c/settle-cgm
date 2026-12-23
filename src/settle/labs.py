"""What a fixed insulin cutoff finds when laboratories do not agree."""
import numpy as np

from .config import SENSITIVE_LEFT_ALONE

Z90 = 1.2816   # 90th percentile of a standard normal
LABS = {"Reads low": -Z90, "Typical": 0.0, "Reads high": Z90}


def lab_factor(cv, z):
    """Factor of a lab at position z, when lab factors are log-normal with median 1 and this CV."""
    return np.exp(z * np.sqrt(np.log(1 + cv**2)))


def detection_by_lab(resistant, sensitive, cv):
    """Share found and share of false alarms in three labs that share one cutoff."""
    cutoff = np.quantile(sensitive, SENSITIVE_LEFT_ALONE)
    return [{"lab": lab, "factor": lab_factor(cv, z),
             "found": (resistant * lab_factor(cv, z) > cutoff).mean(),
             "false_alarms": (sensitive * lab_factor(cv, z) > cutoff).mean()} for lab, z in LABS.items()]
