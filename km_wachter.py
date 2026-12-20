"""Decide when a Vossberg Mobility car needs service."""

from collections.abc import Iterable
from typing import NotRequired, TypedDict

SERVICE_INTERVAL_KM = 15000
WARN_AT_PERCENT = 80


class Car(TypedDict):
    """A vehicle and its odometer readings in kilometers."""

    id: str
    odometer: int
    last_service_km: NotRequired[int | None]


def wear_percent(km_since_service: int, interval: int) -> float:
    """Return the percentage of the service interval used."""
    return km_since_service / interval * 100


def car_wear(car: Car) -> float | None:
    """Return wear when the last-service reading is known."""
    last_service_km = car.get("last_service_km")
    if last_service_km is None:
        return None
    return wear_percent(car["odometer"] - last_service_km, SERVICE_INTERVAL_KM)


def needs_service(car: Car) -> bool:
    """Flag a car at or above the warning threshold."""
    wear = car_wear(car)
    return wear is not None and wear >= WARN_AT_PERCENT


def check_fleet(fleet: Iterable[Car]) -> list[str]:
    """Print service alerts and return the flagged vehicle IDs."""
    flagged = []
    for car in fleet:
        if needs_service(car):
            flagged.append(car["id"])
            print(f"SERVICE DUE: {car['id']}")
    return flagged
