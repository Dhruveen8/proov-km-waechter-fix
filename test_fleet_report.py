"""Tests for the nightly fleet summary."""

from math import isclose

from fleet_report import fleet_summary
from km_wachter import Car

SAMPLE: list[Car] = [
    {"id": "VOS-4471", "odometer": 14900, "last_service_km": 0},
    {"id": "VOS-2210", "odometer": 48400, "last_service_km": 45000},
]


def test_summary_counts_due_cars() -> None:
    # Only VOS-4471 is nearly worn, so exactly one car is due.
    assert fleet_summary(SAMPLE)["due"] == 1


def test_summary_handles_missing_service_reading() -> None:
    """Keep the car in the fleet count and exclude its unknown wear."""
    known_summary = fleet_summary(SAMPLE)
    summary = fleet_summary([*SAMPLE, {"id": "VOS-7788", "odometer": 92000}])

    assert summary["count"] == 3
    assert summary["due"] == 1
    assert summary["average_wear"] == known_summary["average_wear"]


def test_summary_keeps_fractional_average_wear() -> None:
    """Preserve a fractional average across the fleet."""
    fleet: list[Car] = [
        {"id": "A", "odometer": 15000, "last_service_km": 0},
        {"id": "B", "odometer": 15000, "last_service_km": 0},
        {"id": "C", "odometer": 0, "last_service_km": 0},
    ]
    assert isclose(fleet_summary(fleet)["average_wear"], 200 / 3)
