"""Module 8. Normal blood tests and high insulin in US adults (NHANES 2005 to 2018).

Plan written before the data were opened: docs/en/module8-nhanes-plan.md
"""
import numpy as np
import pandas as pd

from _common import plt, save
from settle.config import FASTING_GLUCOSE_MAX, HBA1C_MAX, RESULTS
from settle.nhanes import TOSOH, load_nhanes, tosoh_to_roche
from settle.survey import cox_survey, share

HIGH_INSULIN = 10            # uU/mL, from Nianogo et al. 2024
CUTOFFS = range(6, 21)
OLD_INSTRUMENT = lambda glucose: 0.9776 * glucose + 0.4994   # survey documentation, 2015 to 2018

everyone = load_nhanes()
normal = (everyone.hba1c < HBA1C_MAX) & (everyone.fasting_glucose < FASTING_GLUCOSE_MAX)
print("Adults kept:", len(everyone), " with normal blood tests:", int(normal.sum()), "\n")

# Question 1 (main): high insulin behind normal blood tests, 2013 to 2018
recent = everyone[everyone.cycle.isin(TOSOH)].assign(weight=lambda d: d.weight / len(TOSOH))
recent_normal = normal[recent.index]
shares = pd.DataFrame([(c, *share(recent, recent.insulin >= c, recent_normal)) for c in CUTOFFS],
                      columns=["cutoff", "share", "ci_low", "ci_high"])
high = recent.insulin >= HIGH_INSULIN
print("Normal tests, 2013 to 2018:", int(recent_normal.sum()), "people, high insulin:", int((recent_normal & high).sum()))
print("Millions of adults with normal tests and high insulin:",
      round((recent.weight * (recent_normal & high)).sum() / 1e6, 1))
print("Share of all high-insulin adults who have normal tests: %.2f (%.2f to %.2f)\n" % share(recent, recent_normal, high))

# Question 2: same people of 2013-2014, only the assay changes
same = everyone[everyone.cycle == "H"]
same_normal = normal[same.index]
tosoh, roche = same.insulin >= HIGH_INSULIN, tosoh_to_roche(same.insulin) >= HIGH_INSULIN
assay = pd.DataFrame([(name, *share(same, yes, same_normal)) for name, yes in
                      (("Tosoh", tosoh), ("Roche equivalent", roche), ("Change side", tosoh != roche))],
                     columns=["assay", "share", "ci_low", "ci_high"])
assay.to_csv(RESULTS / "module8_assay.csv", index=False)
print("Same people, 2013-2014 (n = %d):\n" % same_normal.sum(), assay.round(3).to_string(index=False), "\n")

# Question 3: deaths, people with normal blood tests, 20 to 79 years
def survival(people, extra=(), skip_years=0):
    d = people[(people.age < 80) & (people.years > skip_years) & people.died.notna()].copy()
    d["insulin_doubling"] = np.log2(d.insulin)
    d = d.dropna(subset=["education", "smoking", *extra])
    d = pd.get_dummies(d, columns=["ethnicity", "education", "smoking"], drop_first=True, dtype=float)
    columns = ["insulin_doubling", "woman", *extra, *(c for c in d if c.startswith(("ethnicity_", "education_", "smoking_")))]
    d["leave"] = d.age + d.years
    d["age"] = d.age + skip_years
    row = cox_survey(d, columns).loc["insulin_doubling"]
    return {"people": len(d), "deaths": int(d.died.sum()), **row}


healthy = everyone[normal]
corrected = everyone.fasting_glucose.where(~everyone.cycle.isin(["I", "J"]), OLD_INSTRUMENT(everyone.fasting_glucose))
deaths = pd.DataFrame([
    {"analysis": "A. Main", **survival(healthy)},
    {"analysis": "B. Main + body mass index", **survival(healthy, extra=("bmi",))},
    {"analysis": "Check: A without first 2 years", **survival(healthy, skip_years=2)},
    {"analysis": "Check: A, glucose on one instrument",
     **survival(everyone[(everyone.hba1c < HBA1C_MAX) & (corrected < FASTING_GLUCOSE_MAX)])},
])
deaths.to_csv(RESULTS / "module8_deaths.csv", index=False)
print("Hazard ratio of death per doubling of insulin:\n", deaths.round(2).to_string(index=False), "\n")

fig, (left, right) = plt.subplots(1, 2, figsize=(7.2, 3.2), width_ratios=(1, 1.1))
left.fill_between(shares.cutoff, shares.ci_low * 100, shares.ci_high * 100, color="#1f5fa8", alpha=0.2, lw=0)
left.plot(shares.cutoff, shares.share * 100, "o-", ms=3, color="#1f5fa8")
main = shares[shares.cutoff == HIGH_INSULIN].iloc[0]
left.annotate(f"{main.share:.0%} at 10", (HIGH_INSULIN, main.share * 100), xytext=(12, main.share * 100 + 10),
              arrowprops={"arrowstyle": "-", "lw": 0.6})
left.set(xlabel="Insulin cutoff (uU/mL)", ylabel="Adults with normal blood tests (%)", ylim=(0, None))
left.set_title("High insulin behind normal tests", loc="left", fontsize=9)
y = np.arange(len(deaths))[::-1]
right.errorbar(deaths.hazard_ratio, y, xerr=[deaths.hazard_ratio - deaths.ci_low, deaths.ci_high - deaths.hazard_ratio],
               fmt="o", color="#1f5fa8", ms=4, lw=1)
right.axvline(1, color="0.5", lw=0.8, ls=":")
right.set_yticks(y, ["Main", "+ body mass index", "Without first 2 years", "One glucose instrument"])
right.set(xscale="log", xlabel="Hazard ratio of death per doubling of insulin", ylim=(-0.6, 3.6))
right.set_xticks([0.6, 0.8, 1, 1.25, 1.6], ["0.6", "0.8", "1", "1.25", "1.6"])
right.minorticks_off()
right.set_title("Deaths up to 2019", loc="left", fontsize=9)
save(shares, fig, "module8_population")
