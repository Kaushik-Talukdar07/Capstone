# Chart Specification – Tier-2 Launch Shortlist

Three charts carry the decision. None is drawn or submitted; each is specified with the table of values it would show, copied from the committed output files.

## Chart 1 – Which ten districts, and how firm is each?

- **Question it answers:** Which ten Tier-2 districts score highest, and which of them are stable under every weighting?
- **Chart type and rule:** Horizontal bar chart. Rule: **comparison** of one measure (score) across ten named items.
- **Axes and units:** y-axis: district name (with state), ordered from the highest score at the top. x-axis: launch score, a z-score based index with no unit, from 0 to 2.0.
- **Baseline:** The x-axis starts at zero. A bar's length must be proportional to its value; if the axis began at 0.8, the Ramwada bar (0.8868) would look almost empty next to Jainagar (1.9207), a lie factor well above 1.
- **Colour:** Hue shows the category stable or borderline: dark blue for stable, orange for borderline, a colour-blind-friendly pair that also differs in lightness. No rainbow scale.
- **Table of values** (from `outputs/part_c_top10.csv` and `outputs/part_c_results.txt`):

| Rank | district_id | District | State | Score | Status |
|---:|---:|---|---|---:|---|
| 1 | 1225 | Jainagar | West Bengal | 1.9207 | stable |
| 2 | 1130 | Jaigarh | Tamil Nadu | 1.5845 | stable |
| 3 | 1150 | Surnagar | Kerala | 1.5521 | stable |
| 4 | 1146 | Shivgarh | Kerala | 1.3984 | stable |
| 5 | 1123 | Devora | Tamil Nadu | 1.2279 | stable |
| 6 | 1148 | Devganj | Kerala | 1.1946 | stable |
| 7 | 1210 | Bhaur | Odisha | 1.0724 | borderline |
| 8 | 1125 | Lakpally | Tamil Nadu | 1.0523 | borderline |
| 9 | 1142 | Laknagar | Kerala | 0.9229 | borderline |
| 10 | 1167 | Ramwada | Punjab | 0.8868 | borderline |

## Chart 2 – How firm is the shortlist when the weights change?

- **Question it answers:** How many of the base top ten remain when the weights change, and how many survive all four weight sets?
- **Chart type and rule:** Vertical bar chart. Rule: **comparison** of counts across four conditions.
- **Axes and units:** x-axis: weight set (growth-focused, literacy-focused, digital-focused, in all four sets). y-axis: number of districts out of the base ten, from 0 to 10.
- **Baseline:** The y-axis starts at zero and ends at 10, the size of the shortlist, so a bar of 6 reads as six tenths of the list. A truncated axis would make the drop from 9 to 6 look larger than it is.
- **Colour:** One hue (a single blue) for all bars, because the bars are not categories of a different kind. A darker shade marks the "all four sets" bar, using saturation to show the stricter, ordered condition. A colour-blind-friendly blue is used and no rainbow.
- **Table of values** (from `outputs/part_c_results.txt`):

| Weight set | Districts in common with the base top ten (out of 10) |
|---|---:|
| growth-focused (`overlap_with_base_growth`) | 9 |
| literacy-focused (`overlap_with_base_literacy`) | 9 |
| digital-focused (`overlap_with_base_digital`) | 7 |
| in all four sets (`stable_in_all_four_count`) | 6 |

## Chart 3 – Which indicators overlap?

- **Question it answers:** Which pairs of indicators measure nearly the same thing, so that only one of them may carry a weight?
- **Chart type and rule:** Heatmap of the correlation matrix. Rule: **relationship** between pairs of variables.
- **Axes and units:** Both axes list the four indicators (growth, literacy, internet use, per-capita income in INR). Each cell shows the correlation, a unitless value from -1 to 1, printed to 4 decimals.
- **Baseline:** The colour scale is fixed from -1 to 1 with zero (no relationship) as the neutral middle, so a weak correlation looks weak. A scale that ran only from the smallest to the largest value would exaggerate small differences (lie factor above 1).
- **Colour:** Saturation shows the size of the correlation: pale near zero, strongly saturated near 1 or -1. A diverging blue and orange scheme (blue for positive, orange for negative) is used, colour-blind-friendly, with no rainbow. The one pair above 0.70 (internet use and income) is outlined.
- **Table of values** (from `outputs/part_b_correlation.csv`):

| indicator | growth_pct | literacy_pct | internet_users_pct | per_capita_income_inr |
|---|---:|---:|---:|---:|
| growth_pct | 1.0000 | 0.1664 | -0.0237 | 0.0356 |
| literacy_pct | 0.1664 | 1.0000 | 0.4018 | 0.3111 |
| internet_users_pct | -0.0237 | 0.4018 | 1.0000 | 0.8077 |
| per_capita_income_inr | 0.0356 | 0.3111 | 0.8077 | 1.0000 |

## Dashboard layout

The three charts sit on one **tiled** dashboard (fixed, non-overlapping tiles): Chart 1 in a large tile on the left, Charts 2 and 3 stacked in two smaller tiles on the right, so the reader sees the answer first and the evidence beside it. Chart 1 acts as the **filter** for the others: the reader selects a status in it, stable or borderline, and the other tiles highlight that group. The reader also gets one filter, **state**, which narrows Chart 1 to the districts of the chosen state.
