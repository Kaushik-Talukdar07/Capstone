# India Tier-2 Opportunity Map – Decision Pack (Census project)

A reproducible shortlist of the ten Tier-2 districts most worth a consumer-brand launch, with the data clean-up, the indicator checks, the scoring, an AI-assisted insight assistant and its verification, a chart specification and an executive memo. The data is synthetic.

## How to run

Run every script from the repository root, in this order:

```
python3 generate_data.py
python3 code/part_a.py
python3 code/part_b.py
python3 code/part_c.py
```

Install the three packages first with `pip install -r requirements.txt` (pandas, numpy, scipy). `generate_data.py` and `helpers.py` are committed exactly as provided. The `data/` folder is generated and is not committed. Each script rewrites its files in `outputs/`.

## Fingerprint

`outputs/fingerprint.txt` (written by `code/part_a.py`) matches the brief exactly:

```
demographics_raw.csv rows = 248
digital_economy_raw.csv rows = 246
sum of population_2011 = 375457282
sum of per_capita_income_inr = 20888529
```

## Pinned cleaning rules and why each is reasonable

1. **Drop exact duplicate rows (keep the first).** A row that is an exact copy adds no information and would count a district twice; a blank is different, because the district still exists and only one value is missing, so blanks are filled, not dropped.
2. **Count the defects after de-duplicating and before any replacement.** The counts then describe the data as it arrived, so they stay honest after the fixes.
3. **Standardise state names with a mapping function.** Differences of case, spaces and abbreviations are the same state written differently; leaving them would split one state into several groups.
4. **Replace literacy above 100 with the median of the valid values.** A share above 100 percent is impossible, and the median is not pulled by extreme values; it is computed on the de-duplicated table before anything is replaced.
5. **Fill blank internet and smartphone values with the observed mean.** Filling keeps the district in the analysis, and the mean is neutral because it adds no difference between districts; the means are computed over the whole digital-economy table as read, before the join and before any filling.
6. **Inner join on `district_id`.** Only districts that appear in both tables have all the indicators needed for a score; the districts lost are counted (`economy_only_rows`).
7. **Drop joined rows with a 2021 population of 0.** A growth rate cannot be computed from a population that was not recorded.
8. **Compute `growth_pct` from the two populations.** It turns two raw counts into one comparable rate that does not depend on district size.
9. **Use only the `Tier-2` rows.** The brand's question is about Tier-2 districts, so the pool, the z-scores and the means are all taken over that group.

## What is in each folder

- `code/`: one script per Part (`part_a.py`, `part_b.py`, `part_c.py`).
- `outputs/`: the fingerprint, three results files and the three CSV tables, all produced by the scripts.
- `docs/`: KPI tree, data dictionary, Part B and C findings, chart specification and executive memo.
- `agent/`: agent specification, grounding pack, baseline run, guided run and verification log.

## AI-help note

Claude (a chat assistant) helped with the following: reviewing the Part A, B and C code against the brief, writing the function that creates `outputs/fingerprint.txt`, drafting the text of the files in `docs/` and `agent/` and of this README, and checking my numbers. Every number in those files comes from my committed `outputs/` files, which my scripts produce. The Part A, B and C analysis code is my own work, and I can explain every line. The baseline and guided runs in `agent/` were made in separate Claude chats and are pasted verbatim.
