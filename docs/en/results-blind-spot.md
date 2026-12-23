# First result: the blind spot of a glucose sensor (development cohort)

Exploratory. Cohort: Hall et al. 2018. Plan: [analysis-plan-blind-spot.md](analysis-plan-blind-spot.md). Script: `scripts/module1_blind_spot.py`. Numbers: [blind_spot_hall.csv](blind_spot_hall.csv).

![Mean sensor glucose against SSPG](../../results/module1_blind_spot.png)

- 29 of 41 people had normal blood tests. 11 of these 29 were insulin resistant (SSPG 120 mg/dL or more).
- Mean sensor glucose: AUROC 0.75 (95% CI 0.55 to 0.91). By the plan's rule, the sensor carries some signal.
- With 90% of sensitive people left alone, it detected 3 of the 11 resistant people (27%; interval 0% to 82%).
- BMI did about as well: AUROC 0.72 (0.50 to 0.92).
- With the stricter cut-off of 150 mg/dL (9 people): sensor 0.84 (0.68 to 0.96), BMI 0.86 (0.71 to 0.98).

## What this does and does not show
The glucose trace is not fully blind, but a simple alert on mean glucose misses most resistant people in this sample, and it is not shown to beat BMI. The intervals are very wide. Whether the remaining signal comes from resistance or from incomplete insulin compensation is not tested here. The second cohort has not been analysed.
