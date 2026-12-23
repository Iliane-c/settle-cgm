# Module 9: beta cells before and after diabetes (organ donors)

Exploratory: the comparison was chosen after opening the file. Step 1 of the [architecture](architecture.md).

## Data
Islet single-cell atlas, 48 donors, 245,878 cells (https://doi.org/10.5281/zenodo.14656366, CC BY 4.0). Cell types are those given by the authors. Put `annotated_meta.txt` from Rmarkdown.zip in `data/islets/`. The archive also holds genetic variants of donors (.vcf files): not used and not copied.

## Result
| Group | Donors | Beta cells among endocrine cells | Difference from no diabetes |
|---|---|---|---|
| No diabetes | 17 | 55% (51 to 60%) | |
| Prediabetes | 14 | 57% (51 to 64%) | +2 points (-6 to +10) |
| Type 2 diabetes | 17 | 42% (37 to 48%) | -13 points (-20 to -6) |

In the authors' own notebook, gene activity of beta cells says the same: 511 genes differ between no diabetes and type 2 diabetes, while no diabetes and prediabetes are described as very similar.

## Reading
No loss is visible in prediabetes. The difference appears with diagnosed diabetes. This fits a period of compensation followed by a break, but does not prove it: each donor is seen once, so nobody is followed over time.

## Not new, and limits
- The authors already report the 13 point fall. What we add is one donor, one point, and the interval for prediabetes.
- The interval for prediabetes is wide: a loss of up to 6 points is not excluded.
- Isolating islets can kill some cells more than others. Donors with diabetes were often treated.
- A share of cells is not a number of cells, and says nothing of how well each cell works.
