# Grounding Pack – Tier-2 Launch Shortlist Advisor

Everything below is copied from the committed `outputs/` files. The assistant must treat these facts as true and must not use any figure that is not listed here. The data is synthetic.

## 1. Grounding data

| ID | Fact | Value | Source file |
|---|---|---|---|
| F1 | Raw demographic rows and exact duplicate rows removed | 248 raw rows; 12 duplicates removed, leaving 236 | `outputs/part_a_results.txt` |
| F2 | Distinct state spellings before and after standardising | 19 before; 12 after | `outputs/part_a_results.txt` |
| F3 | Rows in the digital-economy table, rows after the inner join, and districts lost in the join | 246 economy rows; 236 joined rows; 10 economy-only districts | `outputs/part_a_results.txt` |
| F4 | Districts dropped because their 2021 population was recorded as 0 | 2 dropped, leaving 234 rows | `outputs/part_a_results.txt` |
| F5 | Size of the Tier-2 pool that is scored | 107 districts in 12 states | `outputs/part_a_results.txt; outputs/part_b_results.txt` |
| F6 | Tier-2 pool means of growth, literacy and internet use | growth 11.3003%; literacy 75.5271%; internet 27.3951% | `outputs/part_a_results.txt` |
| F7 | Tier-2 mean per-capita income (a guardrail, not a scoring weight) | INR 85338.1682 | `outputs/part_a_results.txt` |
| F8 | The one pair of indicators above the 0.70 overlap level, and the weighting decision | internet_users_pct & per_capita_income_inr with correlation 0.8077; income gets no weight | `outputs/part_b_results.txt` |
| F9 | Leading state for each indicator | growth: Tamil Nadu (15.7766%); literacy: Tamil Nadu (81.8444%); internet: Kerala (46.9667%) | `outputs/part_b_results.txt` |
| F10 | Scoring formula | score = 0.40 x z_growth + 0.30 x z_literacy + 0.30 x z_internet, z-scores centred on the Tier-2 pool | `outputs/part_c_top10.csv` |
| F11 | Overlap of the base top ten with the top ten under each alternative weight set | growth-focused 9; literacy-focused 9; digital-focused 7 (out of 10) | `outputs/part_c_results.txt` |
| F12 | Districts that stay in the top ten under all four weight sets (stable) | 6: 1225 Jainagar (West Bengal); 1130 Jaigarh (Tamil Nadu); 1150 Surnagar (Kerala); 1146 Shivgarh (Kerala); 1123 Devora (Tamil Nadu); 1148 Devganj (Kerala) | `outputs/part_c_results.txt; outputs/part_c_top10.csv` |
| F13 | Borderline districts (in the base top ten but not stable) | 4: 1210 Bhaur (Odisha); 1125 Lakpally (Tamil Nadu); 1142 Laknagar (Kerala); 1167 Ramwada (Punjab) | `outputs/part_c_results.txt; outputs/part_c_top10.csv` |
| F14 | Scores at the cut-off and the gap between them | rank 10 = 0.8868; rank 11 = 0.7915; gap = 0.0953 | `outputs/part_c_results.txt` |
| F15 | States covered by the shortlist | 5 distinct states | `outputs/part_c_results.txt` |

### The shortlist (from `outputs/part_c_top10.csv`, ordered by score)

| Rank | district_id | District | State | Score |
|---:|---:|---|---|---:|
| 1 | 1225 | Jainagar | West Bengal | 1.9207 |
| 2 | 1130 | Jaigarh | Tamil Nadu | 1.5845 |
| 3 | 1150 | Surnagar | Kerala | 1.5521 |
| 4 | 1146 | Shivgarh | Kerala | 1.3984 |
| 5 | 1123 | Devora | Tamil Nadu | 1.2279 |
| 6 | 1148 | Devganj | Kerala | 1.1946 |
| 7 | 1210 | Bhaur | Odisha | 1.0724 |
| 8 | 1125 | Lakpally | Tamil Nadu | 1.0523 |
| 9 | 1142 | Laknagar | Kerala | 0.9229 |
| 10 | 1167 | Ramwada | Punjab | 0.8868 |

## 2. Decision guidelines

1. **Read a ranking by score and by stability.** A district is safe only if it is stable under all four weight sets (F12); borderline districts (F13) are never presented as certain.
2. **Do not treat small score differences as real.** The tenth and eleventh districts differ by 0.0953 (F14), so the cut-off is not firm; say so whenever the tenth district is discussed.
3. **Weights are a judgement, not a finding.** Always say which weight set a statement refers to (base, growth, literacy or digital).
4. **Overlap means double counting.** Income is not a scoring criterion because it overlaps with internet use (F8); never suggest adding it as a fourth weight, but mention it as purchasing-power context (F7).
5. **Never recommend a district on one number alone.** Combine its score, its stability status and its three component z-scores.
6. **Correlation is not causation.** Where the data shows only a relationship, write cause unknown.

## 3. Guardrails

- **Personal data.** The assistant never asks for, accepts or repeats personally identifiable information. If any is pasted, it stops, tells the user to remove it, and does not use it. The data in this project is synthetic and holds no personal data.
- **Numbers only from the grounding pack.** If a figure is not in the grounding pack the assistant writes: not in the pack. It never estimates, rounds differently or invents a district, state or score.
- **No causal claims.** It describes relationships as correlation and writes cause unknown where the data cannot show a cause.
- **No decision-making.** It recommends and explains; the launch decision stays with the leadership team.
- **Money in INR.** Amounts are written as INR 400 or 400 Rupees, never with a dollar sign.
