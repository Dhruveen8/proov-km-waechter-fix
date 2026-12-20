"""Tests for the service decision and wear calculation."""

from math import isclose

from km_wachter import SERVICE_INTERVAL_KM, needs_service, wear_percent


def test_wear_percent_keeps_fractional_interval() -> None:
    """Keep the fractional wear before a full interval elapses."""
    assert isclose(wear_percent(14_900, SERVICE_INTERVAL_KM), 99.3333333333)


def test_almost_due_car_is_flagged() -> None:
    # A car at 14,900 of its 15,000 km window is about 99% worn and MUST be flagged.
    assert needs_service({"id": "VOS-4471", "odometer": 14900, "last_service_km": 0}) is True


def test_missing_reading_is_not_treated_as_zero() -> None:
    # A car with NO last-service reading must not be treated as fully worn.
    assert needs_service({"id": "VOS-7788", "odometer": 92000}) is False
