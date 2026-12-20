"""Summarize and print the nightly fleet-health report."""

from collections.abc import Sequence
from typing import TypedDict

import fleet_utils
from config_loader import load_settings, get_setting
from km_wachter import Car, car_wear, needs_service
from log_util import log, flush_log


class FleetSummary(TypedDict):
    """Fleet size, number of flagged cars, and average known wear."""

    count: int
    due: int
    average_wear: float


def fleet_summary(fleet: Sequence[Car]) -> FleetSummary:
    """Count all cars and average wear over known readings."""
    readings = [wear for car in fleet if (wear := car_wear(car)) is not None]
    return {
        "count": len(fleet),
        "due": sum(needs_service(car) for car in fleet),
        "average_wear": fleet_utils.mean(readings),
    }


def print_report(fleet: Sequence[Car]) -> None:
    """Print fleet health and append the report title to the log."""
    settings = load_settings()
    summary = fleet_summary(fleet)
    total_km = sum(car["odometer"] for car in fleet)
    miles = fleet_utils.format_number(fleet_utils.km_to_miles(total_km))

    log(get_setting(settings, "report_title", "Nightly fleet report"))
    print(f"Fleet: {summary['count']} cars")
    print(f"Due for service: {summary['due']}")
    print(f"Average wear: {summary['average_wear']:.2f}%")
    print(f"Fleet distance: {miles} miles")
    flush_log(get_setting(settings, "log_file", "km_wachter.log"))
