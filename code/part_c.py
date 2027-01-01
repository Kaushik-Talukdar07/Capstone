import sys
sys.path.insert(0, ".")
sys.path.insert(0, "code")

import os
from part_a import build_clean_data
from helpers import fmt, count_distinct


def build_part_c():

    # Step 1: Get the cleaned Tier-2 districts
    merged_clean, tier2, part_a_results = build_clean_data()
    tier2 = tier2.copy()

    # Step 2: Calculate z-scores for the three selected indicators
    indicators = [
        "growth_pct",
        "literacy_pct",
        "internet_users_pct"
    ]

    tier2["z_growth"] = (
        tier2["growth_pct"] - tier2["growth_pct"].mean()
    ) / tier2["growth_pct"].std()

    tier2["z_literacy"] = (
        tier2["literacy_pct"] - tier2["literacy_pct"].mean()
    ) / tier2["literacy_pct"].std()

    tier2["z_internet"] = (
        tier2["internet_users_pct"]
        - tier2["internet_users_pct"].mean()
    ) / tier2["internet_users_pct"].std()

    # Step 3: Calculate the base opportunity score
    tier2["score"] = (
        0.40 * tier2["z_growth"]
        + 0.30 * tier2["z_literacy"]
        + 0.30 * tier2["z_internet"]
    )

    # Rank districts from highest to lowest score
    ranked = tier2.sort_values(
        by="score",
        ascending=False
    ).copy()

    # Select the first ten districts
    top10 = ranked.head(10).copy()

    # Step 4: Test the three alternative weighting schemes
    alternative_weights = {
        "growth": (0.60, 0.20, 0.20),
        "literacy": (0.20, 0.50, 0.30),
        "digital": (0.25, 0.25, 0.50)
    }

    base_top10_ids = set(top10["district_id"])
    overlaps = {}
    alternative_top10_ids = {}

    for name, weights in alternative_weights.items():

        growth_weight, literacy_weight, internet_weight = weights

        tier2["alternative_score"] = (
            growth_weight * tier2["z_growth"]
            + literacy_weight * tier2["z_literacy"]
            + internet_weight * tier2["z_internet"]
        )

        alternative_ranked = tier2.sort_values(
            by="alternative_score",
            ascending=False
        )

        alternative_top10 = alternative_ranked.head(10)

        alternative_ids = set(alternative_top10["district_id"])
        alternative_top10_ids[name] = alternative_ids

        overlaps[name] = len(
            base_top10_ids.intersection(alternative_ids)
        )

    # Step 5: Find districts that appear in all four top-ten lists
    stable_ids = base_top10_ids.copy()

    for alternative_ids in alternative_top10_ids.values():
        stable_ids = stable_ids.intersection(alternative_ids)

    stable_ids = sorted(stable_ids)

    if len(stable_ids) == 0:
        stable_ids_text = "none"
    else:
        stable_ids_text = "; ".join(
            str(int(district_id)) for district_id in stable_ids
        )

    # Step 6: Prepare the top-ten output table
    top10_output = top10[[
        "district_id",
        "state",
        "district",
        "z_growth",
        "z_literacy",
        "z_internet",
        "score"
    ]].copy()

    # Step 7: Prepare the Part C results
    results = {
        "rank_1_district_id": int(ranked.iloc[0]["district_id"]),
        "rank_1_score": ranked.iloc[0]["score"],
        "rank_2_district_id": int(ranked.iloc[1]["district_id"]),
        "rank_2_score": ranked.iloc[1]["score"],
        "rank_3_district_id": int(ranked.iloc[2]["district_id"]),
        "rank_3_score": ranked.iloc[2]["score"],
        "rank_10_district_id": int(ranked.iloc[9]["district_id"]),
        "rank_10_score": ranked.iloc[9]["score"],
        "rank_11_score": ranked.iloc[10]["score"],
        "overlap_with_base_growth": overlaps["growth"],
        "overlap_with_base_literacy": overlaps["literacy"],
        "overlap_with_base_digital": overlaps["digital"],
        "stable_in_all_four_count": len(stable_ids),
        "stable_in_all_four_ids": stable_ids_text,
        "top10_states_distinct": count_distinct(top10["state"])
    }

    # Step 8: Save the output files
    os.makedirs("outputs", exist_ok=True)

    top10_output.to_csv(
        "outputs/part_c_top10.csv",
        index=False,
        float_format="%.4f"
    )

    with open("outputs/part_c_results.txt", "w") as file:
        for key, value in results.items():
            file.write(f"{key} = {fmt(value)}\n")

    return ranked, top10_output, results


if __name__ == "__main__":

    ranked, top10_output, results = build_part_c()

    print("PART C RESULTS")

    for key, value in results.items():
        print(f"{key} = {fmt(value)}")
