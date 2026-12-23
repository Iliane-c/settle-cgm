# Exploratory check: do two glucose sensors see insulin resistance when blood tests look normal?

Status: exploratory, small sample, no conclusion. CGMacros is not one of the cohorts of the planned primary tests.

## Method
CGMacros (45 people). Mean glucose per sensor over days with at least 80% of minutes recorded. Insulin resistance estimated by HOMA-IR (a fasting surrogate, not SSPG). "Normal blood tests": HbA1c below 5.7% and fasting glucose below 100 mg/dL. Script: `scripts/module5_two_sensors.py`.

## Result
![Mean sensor glucose against HOMA-IR](../../results/module5_two_sensors.png)

| | Dexcom | Libre |
|---|---|---|
| Spearman with HOMA-IR, normal blood tests (n = 10) | 0.83 (95% CI 0.33 to 1.00) | 0.31 (95% CI -0.38 to 0.89) |
| Spearman with HOMA-IR, everyone (n = 44) | 0.53 (0.24 to 0.74) | 0.53 (0.25 to 0.72) |

- Only 2 of the 10 people with normal blood tests had HOMA-IR of 2.9 or more.
- Dexcom read a median 33 mg/dL higher than Libre in the same person.
- Among people with normal blood tests, the two sensors did not rank people alike (Spearman -0.03).

## Reading
The answer depends on the sensor, so any claim about what "a glucose sensor" can see must be tested per device. The sample is far too small to decide whether sensors detect compensated resistance.

## Limits
HOMA-IR includes fasting glucose and insulin only. Bootstrap intervals with n = 10 are unreliable. Age and BMI are not adjusted for.
