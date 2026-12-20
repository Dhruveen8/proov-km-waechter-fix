"""Convert, format, and summarize fleet data."""

from collections.abc import Iterable
from typing import TypeVar

MILES_PER_KM = 1 / 1.609344
T = TypeVar("T")


def km_to_miles(km: float) -> float:
    """Convert kilometers to miles for the UK partner report."""
    return km * MILES_PER_KM


def format_number(value: float) -> str:
    """Format a number to one decimal place."""
    return f"{value:.1f}"


def format_percent(value: float) -> str:
    """Format a percentage as a whole number."""
    return f"{int(value)}%"


def mean(values: Iterable[float]) -> float:
    """Return the arithmetic mean, or zero if there are no values."""
    total = 0.0
    count = 0
    for value in values:
        total += value
        count += 1
    if count == 0:
        return 0.0
    return total / count


def is_due(pct: float, threshold: float) -> bool:
    """Return whether the percentage has reached the threshold."""
    return pct >= threshold


def parse_service_date(text: str) -> tuple[int, int, int] | None:
    """Parse the legacy DD.MM.YYYY form into year, month, and day."""
    parts = text.split(".")
    if len(parts) != 3:
        return None
    day = int(parts[0])
    month = int(parts[1])
    year = int(parts[2])
    return (year, month, day)


def chunk_list(items: Iterable[T], size: int) -> list[list[T]]:
    """Group consecutive items into chunks of the requested size."""
    chunks = []
    current = []
    for item in items:
        current.append(item)
        if len(current) == size:
            chunks.append(current)
            current = []
    if current:
        chunks.append(current)
    return chunks
