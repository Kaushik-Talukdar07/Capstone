import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt


def build_clean_data():

    # Step 1: Load the two original datasets
    demographics = load_csv("data/demographics_raw.csv")
    economy = load_csv("data/digital_economy_raw.csv")

    raw_demographic_rows = len(demographics)

    # Step 2: Remove exact duplicate rows
    demographics = drop_exact_duplicates(demographics)

    duplicate_rows = raw_demographic_rows - len(demographics)
    demographic_rows_after_dedupe = len(demographics)

    # Step 3: Count the data-quality issues before fixing them
    distinct_state_spellings_before = count_distinct(demographics["state"])

    impossible_literacy = int(
        (demographics["literacy_pct"] > 100).sum()
    )

    zero_population_2021 = int(
        (demographics["population_2021"] == 0).sum()
    )

    blank_internet = int(economy["internet_users_pct"].isna().sum())
    blank_smartphone = int(economy["smartphone_users_pct"].isna().sum())

    # Step 4: Standardise state names
    def standardise_state(state):
        state = state.strip().lower()

        state_mapping = {
            "m.p.": "Madhya Pradesh",
            "u.p.": "Uttar Pradesh",
            "tamilnadu": "Tamil Nadu",
            "w. bengal": "West Bengal"
        }

        return state_mapping.get(state, state.title())

    demographics["state"] = demographics["state"].map(standardise_state)

    distinct_state_after = count_distinct(demographics["state"])

    # Step 5: Replace invalid literacy values with the valid-value median
    median_valid_literacy = demographics.loc[
        demographics["literacy_pct"] <= 100,
        "literacy_pct"
    ].median()

    demographics.loc[
        demographics["literacy_pct"] > 100,
        "literacy_pct"
    ] = median_valid_literacy

    # Step 6: Fill missing digital indicators using the original means
    mean_internet_observed = economy["internet_users_pct"].mean()
    mean_smartphone_observed = economy["smartphone_users_pct"].mean()

    economy["internet_users_pct"] = economy[
        "internet_users_pct"
    ].fillna(mean_internet_observed)

    economy["smartphone_users_pct"] = economy[
        "smartphone_users_pct"
    ].fillna(mean_smartphone_observed)

    economy_rows = len(economy)

    # Step 7: Join both datasets using district_id
    merged = pd.merge(
        demographics,
        economy,
        on="district_id",
        how="inner"
    )

    inner_merge_rows = len(merged)
    economy_only_rows = economy_rows - inner_merge_rows

    # Step 8: Remove districts with zero 2021 population
    merged_clean = merged.loc[
        merged["population_2021"] > 0
    ].copy()

    rows_after_dropping_zero_population = len(merged_clean)

    # Step 9: Calculate population growth
    merged_clean["growth_pct"] = (
        (merged_clean["population_2021"] -
         merged_clean["population_2011"])
        / merged_clean["population_2011"]
    ) * 100

    # Step 10: Create the Tier-2 analysis pool
    tier2 = merged_clean.loc[
        merged_clean["city_tier"] == "Tier-2"
    ].copy()

    # Step 11: Count districts in each tier
    tier_counts = merged_clean["city_tier"].value_counts()

    districts_Tier_1 = int(tier_counts.get("Tier-1", 0))
    districts_Tier_2 = int(tier_counts.get("Tier-2", 0))
    districts_Tier_3 = int(tier_counts.get("Tier-3", 0))

    # Step 12: Calculate the Tier-2 average KPIs
    tier2_mean_growth_pct = tier2["growth_pct"].mean()
    tier2_mean_literacy_pct = tier2["literacy_pct"].mean()
    tier2_mean_internet_pct = tier2["internet_users_pct"].mean()
    tier2_mean_income_inr = tier2["per_capita_income_inr"].mean()

    # Collect all required Part A results in the correct order
    results = {
        "raw_demographic_rows": int(raw_demographic_rows),
        "duplicate_rows": int(duplicate_rows),
        "demographic_rows_after_dedupe": int(demographic_rows_after_dedupe),
        "distinct_state_spellings_before": int(distinct_state_spellings_before),
        "distinct_state_after": int(distinct_state_after),
        "impossible_literacy": int(impossible_literacy),
        "zero_population_2021": int(zero_population_2021),
        "median_valid_literacy": median_valid_literacy,
        "blank_internet": int(blank_internet),
        "blank_smartphone": int(blank_smartphone),
        "mean_internet_observed": mean_internet_observed,
        "mean_smartphone_observed": mean_smartphone_observed,
        "economy_rows": int(economy_rows),
        "inner_merge_rows": int(inner_merge_rows),
        "economy_only_rows": int(economy_only_rows),
        "rows_after_dropping_zero_population": int(rows_after_dropping_zero_population),
        "districts_Tier_1": districts_Tier_1,
        "districts_Tier_2": districts_Tier_2,
        "districts_Tier_3": districts_Tier_3,
        "tier2_mean_growth_pct": tier2_mean_growth_pct,
        "tier2_mean_literacy_pct": tier2_mean_literacy_pct,
        "tier2_mean_internet_pct": tier2_mean_internet_pct,
        "tier2_mean_income_inr": tier2_mean_income_inr
    }

    return merged_clean, tier2, results


def write_fingerprint():
    """Write the four fingerprint lines the brief asks for to outputs/fingerprint.txt."""
    demographics = load_csv("data/demographics_raw.csv")
    economy = load_csv("data/digital_economy_raw.csv")
    lines = [
        f"demographics_raw.csv rows = {len(demographics)}",
        f"digital_economy_raw.csv rows = {len(economy)}",
        f"sum of population_2011 = {int(demographics['population_2011'].sum())}",
        f"sum of per_capita_income_inr = {int(economy['per_capita_income_inr'].sum())}",
    ]
    os.makedirs("outputs", exist_ok=True)
    with open("outputs/fingerprint.txt", "w") as file:
        file.write("\n".join(lines) + "\n")
    return lines


if __name__ == "__main__":

    for line in write_fingerprint():
        print(line)


    os.makedirs("outputs", exist_ok=True)

    merged_clean, tier2, results = build_clean_data()

    # Save the Part A results
    with open("outputs/part_a_results.txt", "w") as file:
        for key, value in results.items():
            file.write(f"{key} = {fmt(value)}\n")

    print("Part A completed successfully!")
    print("\nPART A RESULTS")

    for key, value in results.items():
        print(f"{key} = {fmt(value)}")


def write_fingerprint():
    demographics = load_csv("data/demographics_raw.csv")
    economy = load_csv("data/digital_economy_raw.csv")
    lines = [
        f"demographics_raw.csv rows = {len(demographics)}",
        f"digital_economy_raw.csv rows = {len(economy)}",
        f"sum of population_2011 = {int(demographics['population_2011'].sum())}",
        f"sum of per_capita_income_inr = {int(economy['per_capita_income_inr'].sum())}",
    ]
    os.makedirs("outputs", exist_ok=True)
    with open("outputs/fingerprint.txt", "w") as file:
        file.write("\n".join(lines) + "\n")
    return lines
