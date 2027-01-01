import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")

import os
import pandas as pd

from part_a import build_clean_data
from helpers import fmt


def build_part_b():

    # Step 1: Get the cleaned Tier-2 data from Part A
    merged_clean, tier2, part_a_results = build_clean_data()

    # Step 2: Create the state-level summary
    state_table = tier2.groupby("state").agg(
        districts=("district_id", "count"),
        mean_growth_pct=("growth_pct", "mean"),
        mean_literacy_pct=("literacy_pct", "mean"),
        mean_internet_pct=("internet_users_pct", "mean")
    ).reset_index()

    # Sort states by average population growth
    state_table = state_table.sort_values(
        by="mean_growth_pct",
        ascending=False
    )

    # Step 3: Find the top state for each indicator
    top_growth = state_table.sort_values(
        by="mean_growth_pct",
        ascending=False
    ).iloc[0]

    top_literacy = state_table.sort_values(
        by="mean_literacy_pct",
        ascending=False
    ).iloc[0]

    top_internet = state_table.sort_values(
        by="mean_internet_pct",
        ascending=False
    ).iloc[0]

    # Step 4: Calculate the correlation matrix
    indicators = [
        "growth_pct",
        "literacy_pct",
        "internet_users_pct",
        "per_capita_income_inr"
    ]

    correlation_matrix = tier2[indicators].corr()

    # Step 5: Check all indicator pairs for high correlation
    high_correlation_pairs = []

    for i in range(len(indicators)):
        for j in range(i + 1, len(indicators)):

            correlation = correlation_matrix.loc[
                indicators[i], indicators[j]
            ]

            if abs(correlation) > 0.70:
                pair = indicators[i] + " & " + indicators[j]
                high_correlation_pairs.append(pair)

    if len(high_correlation_pairs) == 0:
        pairs_above_0_70 = "none"
    else:
        pairs_above_0_70 = "; ".join(high_correlation_pairs)

    # Step 6: Prepare the results
    results = {
        "state_count_tier2": int(len(state_table)),
        "top_state_by_growth": top_growth["state"],
        "top_state_growth_pct": top_growth["mean_growth_pct"],
        "top_state_by_literacy": top_literacy["state"],
        "top_state_literacy_pct": top_literacy["mean_literacy_pct"],
        "top_state_by_internet": top_internet["state"],
        "top_state_internet_pct": top_internet["mean_internet_pct"],
        "corr_growth_literacy": correlation_matrix.loc["growth_pct", "literacy_pct"],
        "corr_growth_internet": correlation_matrix.loc["growth_pct", "internet_users_pct"],
        "corr_literacy_internet": correlation_matrix.loc["literacy_pct", "internet_users_pct"],
        "corr_internet_income": correlation_matrix.loc["internet_users_pct", "per_capita_income_inr"],
        "corr_literacy_income": correlation_matrix.loc["literacy_pct", "per_capita_income_inr"],
        "pairs_above_0_70": pairs_above_0_70,
        "pairs_above_0_70_count": int(len(high_correlation_pairs))
    }

    # Step 7: Create the output folder
    os.makedirs("outputs", exist_ok=True)

    # Save the state-level table
    state_table.to_csv(
        "outputs/part_b_state_table.csv",
        index=False,
        float_format="%.4f"
    )

    # Save the correlation matrix
    correlation_table = correlation_matrix.reset_index()
    correlation_table.columns = ["indicator"] + indicators

    correlation_table.to_csv(
        "outputs/part_b_correlation.csv",
        index=False,
        float_format="%.4f"
    )

    # Save the results file
    with open("outputs/part_b_results.txt", "w") as file:
        for key, value in results.items():
            file.write(f"{key} = {fmt(value)}\n")

    return state_table, correlation_table, results


if __name__ == "__main__":
    state_table, correlation_table, results = build_part_b()

    print("PART B RESULTS")

    for key, value in results.items():
        print(f"{key} = {fmt(value)}")
