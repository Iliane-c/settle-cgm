"""Module 6. What does a beta-cell compensation model predict for a glucose sensor?

For each degree of compensation k, simulate people, keep those with normal blood tests,
and ask how well mean sensor glucose and fasting insulin find the resistant ones.
Model prediction only. It says what to expect, not what is true.
"""
import numpy as np
import pandas as pd

from _common import plt, save
from settle.compensation import virtual_people
from settle.config import FASTING_GLUCOSE_MAX, HBA1C_MAX, RESULTS, SEED, SSPG_RESISTANT
from settle.data import load_hall, normal_blood_tests
from settle.stats import alerts, auroc

K_VALUES = (0, 0.25, 0.5, 0.75, 0.9, 1)
PEOPLE = 6000
HALL_SIZE = (11, 18)        # resistant, sensitive people with normal blood tests in Hall et al.
HALL_FOUND, HALL_AUROC = 3, 0.75
DRAWS = 2000


def normal_group(people):
    return people[(people.hba1c < HBA1C_MAX) & (people.fasting_glucose < FASTING_GLUCOSE_MAX)]


def measure(group):
    r, s = group[group.resistant], group[~group.resistant]
    out = {"people": len(group), "resistant": len(r)}
    for name in ("sensor_mean", "insulin"):
        out[f"auroc_{name}"] = auroc(r[name].to_numpy(), s[name].to_numpy())
        out[f"found_{name}"] = alerts(r[name].to_numpy(), s[name].to_numpy()).mean()
    return out


def small_study(group, rng):
    """Repeat a study of Hall's size many times: how often is 3 or fewer of 11 found?"""
    r, s = group[group.resistant].sensor_mean.to_numpy(), group[~group.resistant].sensor_mean.to_numpy()
    r = rng.choice(r, (DRAWS, HALL_SIZE[0]))
    s = rng.choice(s, (DRAWS, HALL_SIZE[1]))
    found = alerts(r, s).sum(axis=1)
    return {"small_auroc_median": np.median(auroc(r, s)), "small_found_median": np.median(found),
            "chance_3_or_fewer": (found <= HALL_FOUND).mean()}


rng = np.random.default_rng(SEED)
rows = []
for k in K_VALUES:
    everyone = virtual_people(PEOPLE, k, SEED)
    normal = normal_group(everyone)
    rows.append({"k": k, "share_normal": len(normal) / PEOPLE,
                 **{f"all_{a}": b for a, b in measure(everyone).items() if a.startswith("auroc_sensor")},
                 **measure(normal), **small_study(normal, rng)})
table = pd.DataFrame(rows)

fig, (left, right) = plt.subplots(1, 2, figsize=(7.2, 3.2))
left.plot(table.k, table.all_auroc_sensor_mean, "o--", color="0.55", label="Sensor, everyone")
left.plot(table.k, table.auroc_sensor_mean, "o-", color="#d95f02", label="Sensor, normal blood tests")
left.plot(table.k, table.auroc_insulin, "o-", color="#1f77b4", label="Fasting insulin, normal blood tests")
left.axhspan(0.55, 0.91, color="#d95f02", alpha=0.12)
left.axhline(HALL_AUROC, color="#d95f02", lw=0.8, ls=":")
left.set(xlabel="Compensation k (0 none, 1 exact)", ylabel="AUROC", ylim=(0.4, 1.02))
left.set_title("Finding resistant people (normal blood tests)", loc="left", fontsize=9)
left.legend(loc="lower left", fontsize=7)
left.text(0.02, 0.93, "Band: Hall et al. 2018, sensor", fontsize=7, color="#d95f02", transform=left.transAxes)
right.plot(table.k, table.chance_3_or_fewer, "o-", color="#d95f02")
right.set(xlabel="Compensation k (0 none, 1 exact)", ylabel="Chance", ylim=(0, 1.02))
right.set_title("Chance a sensor finds 3 of 11 or fewer", loc="left", fontsize=9)
save(table, fig, "module6_model")


# How much do the assumed spreads matter? Same question with half and double the scatter.
checks = []
for noise in (0.5, 1, 2):
    for k in (0.5, 1):
        normal = normal_group(virtual_people(PEOPLE, k, SEED, noise))
        checks.append({"noise": noise, "k": k, **measure(normal)})
checks = pd.DataFrame(checks)[["noise", "k", "auroc_sensor_mean", "auroc_insulin"]]
checks.to_csv(RESULTS / "module6_assumptions.csv", index=False)
print("Assumed scatter x0.5, x1, x2:\n", checks.round(2).to_string(index=False), "\n")

# Hall et al. 2018 (exploratory, same people as module 1): does keeping only normal blood tests lower the sensor AUROC?
hall = load_hall()
selection = []
for label, group in (("Everyone", hall), ("Normal blood tests", normal_blood_tests(hall))):
    resistant = group.sspg >= SSPG_RESISTANT
    selection.append({"group": label, "people": len(group), "resistant": int(resistant.sum()),
                      "auroc_sensor_mean": auroc(group.sensor_mean[resistant].to_numpy(),
                                                 group.sensor_mean[~resistant].to_numpy())})
selection = pd.DataFrame(selection)
selection.to_csv(RESULTS / "module6_hall_selection.csv", index=False)
print("Hall et al., sensor mean:\n", selection.round(2).to_string(index=False))
