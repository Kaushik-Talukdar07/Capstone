# Data Dictionary – India Tier-2 Opportunity Map

All counts come from `outputs/part_a_results.txt`. The data is synthetic.

| table | column | meaning | unit or allowed values | owning team | data-quality risk |
|---|---|---|---|---|---|
| demographics_raw.csv | district_id | Unique district number, the join key | Integer ID | Data Engineering | 10 districts in the digital-economy table have no demographic record (`economy_only_rows`) and are lost in the inner join. |
| demographics_raw.csv | state | State of the district | State name | Data Engineering | 19 different spellings (case, spaces, abbreviations) were standardised into 12 states. |
| demographics_raw.csv | district | District name | Text | Market Analytics | Names are only labels; two districts can share a name across states, so `district_id` must be used for joining. |
| demographics_raw.csv | city_tier | Tier of the district | Tier-1, Tier-2, Tier-3 | Market Strategy | The Tier-2 pool of 107 districts depends on this label being correct. |
| demographics_raw.csv | population_2011 | Population at the first census | Number of people | Market Analytics | Historical figure; it is the base of the growth rate, so any error here changes `growth_pct`. |
| demographics_raw.csv | population_2021 | Population at the second census interval (simulated estimate) | Number of people; 0 means not recorded | Market Analytics | 2 records were 0 (not recorded) and were dropped because a growth rate cannot be computed. |
| demographics_raw.csv | literacy_pct | Literate share of the population | Percent, 0 to 100 | Market Analytics | 3 values were above 100 and were replaced with the median of the valid values (75.4000). |
| demographics_raw.csv | urban_pct | Urban share of the population | Percent, 0 to 100 | Market Analytics | Not used in the score; a district average hides the split between urban and rural areas. |
| digital_economy_raw.csv | district_id | Unique district number, the join key | Integer ID | Data Engineering | 10 unmatched districts (`economy_only_rows`); the file has 246 rows against 236 matched. |
| digital_economy_raw.csv | per_capita_income_inr | Average income per person per year | INR | Economic Research | Correlates 0.8077 with internet use, so it gets no score weight; it is kept as a guardrail. |
| digital_economy_raw.csv | internet_users_pct | Share of people using the internet | Percent, 0 to 100 | Digital Strategy | 14 blank values were filled with the observed mean (27.9530), which pulls those districts toward the average. |
| digital_economy_raw.csv | smartphone_users_pct | Share of people using a smartphone | Percent, 0 to 100 | Digital Strategy | 11 blank values were filled with the observed mean (25.1102); the column is not used in the score. |
