# Module 14: does what a sensor sees in daily life reflect the response to sugar?

Exploratory. Plan written 23 December 2026. Before writing it, only the 2-hour glucose values of Hall et al. 2018 were looked at, to count cases. The sensor values were not compared with them.

## Why the first idea was changed
The question was: does a sensor find people with normal blood tests whose glucose is 140 mg/dL or more 2 hours after a sugar drink? Among the people of Hall et al. with normal tests, only 3 are in that case. Detection cannot be measured with 3 people. The 2-hour glucose is therefore used as a continuous measure.

## Question
Among people with normal HbA1c and fasting glucose, does the sensor follow the 2-hour glucose better than the fasting tests do?

## Method
- People: Hall et al. 2018, normal blood tests, a valid 2-hour glucose, at least 3 complete sensor days. SSPG is not required here.
- Main sensor measure, fixed now: the 95th percentile of glucose on complete days, which reflects the peaks after meals.
- Also shown: mean glucose and share of time above 140 mg/dL.
- Compared with: fasting glucose, HbA1c, body mass index, fasting insulin.
- Spearman correlation with the 2-hour glucose, 95% bootstrap interval. Difference between the main sensor measure and fasting glucose, same resampled people.

## Reading rule
- "The sensor follows it better": the whole interval of the difference is above zero.
- Otherwise: not shown. With about 40 people, an interval of about 0.3 on each side is expected, so only a large difference can be seen.

# Results (23 December 2026)
38 people with normal blood tests.

| Measure | Spearman with 2-hour glucose |
|---|---|
| Sensor, 95th percentile (main) | 0.53 (0.24 to 0.76) |
| Sensor, mean | 0.54 (0.25 to 0.75) |
| Sensor, time above 140 | 0.52 (0.23 to 0.73) |
| Body mass index | 0.39 (0.07 to 0.64) |
| Fasting glucose | 0.29 (-0.08 to 0.58) |
| HbA1c | 0.25 (-0.08 to 0.54) |
| Fasting insulin (35 people) | 0.25 (-0.12 to 0.56) |

Main sensor measure minus fasting glucose: 0.25 (-0.18 to 0.67).

**By the rule.** The sensor follows the 2-hour glucose. That it does so better than fasting glucose is **not shown**: the interval includes zero.

## Reading
- Even among people whose blood tests are normal, everyday sensor glucose carries information on the response to sugar.
- The peaks do no better than the plain mean. The idea that the information lies in the meals is not supported here.
- If the true difference is 0.25, about 220 people would be needed to show it with 80% power (rough calculation from the width of this interval).

## Limits
- 38 people, one city. Several measures were compared.
- We have not checked whether the sugar drink test took place while the sensor was worn. If it did, part of the link would be built in.

## Close prior work
- Zhang, preprint, April 2026: same data, all glucose levels together. Correlation with 2-hour glucose 0.70 for a new persistence index, 0.62 for mean glucose, 0.45 for fasting glucose. No result for people with normal tests. https://www.medrxiv.org/content/10.64898/2026.04.22.26351476v1.full
- Singh et al., preprint, December 2025 (Duke): sugar drink taken at home with a sensor. 3 of 35 people with normal HbA1c had a 2-hour value of 140 to 199. https://www.medrxiv.org/content/10.64898/2025.12.14.25341915v1.full

## Where this could be confirmed
Updated in [module 17](module17-what-we-need.md): the Maastricht Study is the best fit.
- Kobe: 64 people without known diabetes, sensor data public, 2-hour glucose measured. The value has to be requested.
- Metwally et al.: 14 eligible people, sealed until registration. Too few alone.
