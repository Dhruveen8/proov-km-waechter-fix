"""Cars that broke down had traveled farther since service and worked harder.
Total mileage and age had nearly identical averages across the two groups.
"""

from pathlib import Path

import pandas as pd

from km_wachter import SERVICE_INTERVAL_KM, WARN_AT_PERCENT

HISTORY_FILE = Path(__file__).with_name("fleet_history.csv")
RISK_WEIGHTS = {
    "km_since_service": 0.60,
    "avg_daily_km": 0.20,
    "load_factor": 0.20,
}
COMPARISON_COLUMNS = ["odometer_km", "age_years", *RISK_WEIGHTS]


def compare_outcomes(fleet: pd.DataFrame) -> pd.DataFrame:
    """Compare the mean of each input by breakdown outcome."""
    return fleet.groupby("broke_down")[COMPARISON_COLUMNS].mean().T


def rank_risk(fleet: pd.DataFrame) -> pd.DataFrame:
    """Rank cars by a weighted 0–100 score relative to this fleet."""
    weights = pd.Series(RISK_WEIGHTS)
    factors = fleet[list(weights.index)]
    percentiles = (factors.rank(method="average") - 1) / max(len(fleet) - 1, 1)
    score = percentiles.mul(weights).sum(axis="columns") * 100
    warning_km = SERVICE_INTERVAL_KM * WARN_AT_PERCENT / 100
    return fleet[["car_id", *weights.index]].assign(
        risk_score=score,
        service_due=fleet["km_since_service"].ge(warning_km),
    ).sort_values(["risk_score", "car_id"], ascending=[False, True])


def main() -> None:
    """Print the historical group comparison and each vehicle's risk rank."""
    fleet = pd.read_csv(HISTORY_FILE)
    comparison = compare_outcomes(fleet).rename(
        columns={0: "Kept going", 1: "Broke down"}
    )
    breakdowns = int(fleet["broke_down"].sum())
    print(f"Historical averages ({breakdowns} broke down, {len(fleet) - breakdowns} kept going)")
    print(comparison.to_string(float_format=lambda value: f"{value:,.2f}"))

    print("\nFleet risk ranking (relative score, 0–100)")
    print("Weights: 60% km since service, 20% daily km, 20% load factor.")
    print(f"Service due uses the existing {WARN_AT_PERCENT}% maintenance rule.")
    ranking = rank_risk(fleet)
    print(ranking.to_string(index=False, formatters={"risk_score": lambda value: f"{value:.2f}"}))


if __name__ == "__main__":
    main()
