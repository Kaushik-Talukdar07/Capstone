# Part B – Findings

All numbers come from `outputs/part_b_results.txt`, `outputs/part_b_state_table.csv` and `outputs/part_b_correlation.csv`.

## (a) Which states lead, and does one state dominate?

The Tier-2 pool covers 12 states (`state_count_tier2`).

- Tamil Nadu has the highest mean growth, 15.7766% (`top_state_by_growth`).
- Tamil Nadu has the highest mean literacy, 81.8444% (`top_state_by_literacy`).
- Kerala has the highest mean internet use, 46.9667% (`top_state_by_internet`).

No single state leads all three indicators, so no one state dominates. Tamil Nadu has a mean internet use of 33.1392%, against Kerala's 46.9667%, so strength on one indicator does not guarantee strength on another.

## (b) Which pair overlaps, and what does that mean for the weights?

Pairs above the 0.70 warning level: `internet_users_pct & per_capita_income_inr` (count = 1), with `corr_internet_income` = 0.8077.

Decision: **per-capita income gets no weight**. Internet use is already one of the three criteria leadership asked for and it measures digital reach directly. Income stays in the pack as purchasing-power context and as a guardrail, not as a scoring criterion.

If both were weighted, the information they share would be counted twice. The digital and income side would carry more than its intended share of the score, and districts that are high on both would be pushed up the ranking more than the 0.30 internet weight justifies.

## (c) Which indicators are close to independent?

Growth is close to independent of the others: growth and literacy 0.1664, growth and internet -0.0237. Literacy and internet overlap only moderately (0.4018), and literacy and income 0.3111. Because growth adds information the other indicators do not carry, it works as a separate criterion; literacy and internet each still add something.

## (d) A lurking variable

State-level digital infrastructure (for example mobile network coverage) could explain why a high-literacy district also shows high internet use without literacy causing it. The data shows correlation only; the cause is unknown.

## (e) A limitation of district averages

A district average hides differences inside the district. A district with a high mean internet use can still have large groups with no access, so the average may not describe the shoppers the brand would actually reach.
