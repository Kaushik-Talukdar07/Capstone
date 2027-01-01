# KPI Tree – India Tier-2 Opportunity Map

All values come from `outputs/part_a_results.txt` and `outputs/part_c_top10.csv`.

## North Star

**Launch attractiveness of the shortlist** = mean weighted score of the ten shortlisted districts
(mean of the `score` column in `outputs/part_c_top10.csv`) = **1.2813**
Owner: Head of Market Strategy

## Influencing metrics

| Metric | Formula / column | Value | How it moves the North Star | Owning team |
|---|---|---|---|---|
| Mean `z_growth` of the shortlist | mean of `z_growth`, `outputs/part_c_top10.csv` | 1.5227 | Carries a 0.40 weight; a higher growth z-score in the ten raises the score directly. | Market Analytics |
| Mean `z_literacy` of the shortlist | mean of `z_literacy`, `outputs/part_c_top10.csv` | 1.2624 | Carries a 0.30 weight; more literate districts in the ten raise the score. | Market Analytics |
| Mean `z_internet` of the shortlist | mean of `z_internet`, `outputs/part_c_top10.csv` | 0.9782 | Carries a 0.30 weight; higher digital adoption in the ten raises the score. | Digital Strategy |

**Check:** 0.40 × 1.5227 + 0.30 × 1.2624 + 0.30 × 0.9782 = **1.2813**, which equals the North Star (1.2813).
(Recomputing from the already-rounded z-values of the ten CSV rows can differ by 0.0001; that is only 4-decimal rounding and is inside the 0.0005 tolerance.)

**Why the pool means do not move the North Star:** z-scores are centred on the Tier-2 pool means (`tier2_mean_growth_pct` = 11.3003, `tier2_mean_literacy_pct` = 75.5271, `tier2_mean_internet_pct` = 27.3951), so the pool means only set the zero point. Raising them would shift every district's raw value and the zero point together; only a district's position relative to the pool moves its score.

## Guardrails

| Guardrail | Current value | How pushing the North Star could damage it | Owning team |
|---|---|---|---|
| `tier2_mean_income_inr` (purchasing power; not a weighted criterion) | INR 85338.1682 | Chasing growth, literacy and internet alone can select districts with low income, where people cannot afford the product. | Economic Research |
| Share of imputed internet values = `blank_internet / economy_rows` | 14 / 246 = 5.69% | The mean-filled values sit at the pool average, so they pull `z_internet` toward zero and can hide the real position of those districts. | Data Engineering |
| Districts lost = `economy_only_rows` + (`inner_merge_rows` − `rows_after_dropping_zero_population`) | 10 + (236 − 234) = 12 | A district dropped by the join or the zero-population rule can never reach the shortlist, however attractive it might be. | Data Engineering |

## Type of tree

The tree is **descriptive**: it states what the data shows about the shortlist. Part C adds a **prescriptive** step, because it recommends which ten districts to launch in and tests how firm that list is under three other weight sets.
