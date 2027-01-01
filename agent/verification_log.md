# Verification Log – guided run (`agent/run_1.md`)

Every claim below is taken from the guided reply and checked against a committed output file. Verdicts are `supported`, `unsupported` or `contradicted`.

## 1. Claims checked

| # | Claim in the guided reply | Checked against (file and value) | Verdict |
|---|---|---|---|
| 1 | Six districts stay in the top ten under all four weight sets | `outputs/part_c_results.txt`: `stable_in_all_four_count = 6` | supported |
| 2 | The stable districts are Jainagar, Jaigarh, Surnagar, Shivgarh, Devora and Devganj | `outputs/part_c_results.txt`: `stable_in_all_four_ids = 1123; 1130; 1146; 1148; 1150; 1225`; names from `outputs/part_c_top10.csv` | supported |
| 3 | The borderline districts are Bhaur, Lakpally, Laknagar and Ramwada | `outputs/part_c_top10.csv` rows 1210, 1125, 1142 and 1167, none of which is in the stable id list | supported |
| 4 | Jainagar (West Bengal) has the top score, 1.9207, and Ramwada (Punjab) the tenth, 0.8868 | `outputs/part_c_results.txt`: `rank_1_district_id = 1225`, `rank_1_score = 1.9207`, `rank_10_district_id = 1167`, `rank_10_score = 0.8868` | supported |
| 5 | All ten district ids, names, states and scores in the table | `outputs/part_c_top10.csv`, all ten rows at 4 decimals | supported |
| 6 | Base weights are growth 0.40, literacy 0.30 and internet 0.30 | `code/part_c.py` and the formula in `agent/grounding_pack.md` | supported |
| 7 | Tenth-placed Ramwada leads the eleventh by 0.0953 | `outputs/part_c_results.txt`: `rank_10_score = 0.8868`, `rank_11_score = 0.7915`; 0.8868 - 0.7915 = 0.0953 | supported |
| 8 | District-level component z-scores are not in the pack | `agent/grounding_pack.md` lists scores only | supported |

Result: 8 claims checked, 8 supported, 0 unsupported, 0 contradicted. The reply contains no invented district, state or number and no dollar sign.

## 2. Defects found across the two replies

1. **The grounding pack is missing the per-district component z-scores.** Decision guideline 5 tells the assistant to combine a district's score, its stability and its three z-scores. The pack has none of the z-scores, so the guided reply could not follow the rule and told the reader to check them elsewhere. The assistant behaved correctly; the gap is in the pack.
2. **The reason given for each borderline district is generic.** The guided reply says each one "drops out under at least one alternative weight set" but not which set. The pack holds only the overlap counts (9, 9 and 7 out of 10), so the assistant had nothing more specific to say.
3. **The baseline reply gave no answer.** With no specification and no data it declined to name districts, asked for a dataset and offered a generic method (many random weightings, criteria such as logistics cost) that does not match this project's three criteria and three fixed alternative weight sets. This is a correct refusal to invent, but it shows why the pack is needed.

## 3. Baseline versus guided

The grounding pack changed the answer from no shortlist and no numbers to a ten-district shortlist with six stable and four borderline districts, every figure of which traces to an output file. The specification changed the shape of the reply into a one-sentence answer, a table, two reasoned lists and a caveat in a short space. The pack did not supply the per-district z-scores or the weight set that removes each borderline district, so the reply could not apply guideline 5 or explain each borderline case, and it did not make the launch decision, which stays with leadership.

## 4. Fixes for the next version

- Add each shortlisted district's three z-scores (from `outputs/part_c_top10.csv`) to the grounding pack.
- Re-run the guided chat and update `agent/run_1.md` and this log to match.
