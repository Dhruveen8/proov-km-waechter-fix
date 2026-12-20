"""Read the fleet's key-value settings file."""

from os import PathLike

SETTINGS_FILE = "settings.cfg"

KNOWN_KEYS = [
    "service_interval_km",
    "warn_at_percent",
    "report_title",
    "history_file",
    "log_file",
    "mileage_unit",
]


def load_settings(path: str | PathLike[str] | None = None) -> dict[str, str]:
    """Load recognized keys from a settings file."""
    if path is None:
        path = SETTINGS_FILE
    settings = {}
    with open(path, encoding="utf-8") as settings_file:
        for line in settings_file:
            line = line.strip()
            if line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", maxsplit=1)
            key = key.strip()
            if key in KNOWN_KEYS:
                settings[key] = value.strip()
    return settings


def get_int(settings: dict[str, str], key: str, fallback: int) -> int:
    """Read an integer setting with a fallback for missing or invalid text."""
    try:
        return int(settings[key])
    except (KeyError, ValueError):
        return fallback


def get_setting(settings: dict[str, str], key: str, fallback: str = "") -> str:
    """Read a text setting with a fallback for missing keys."""
    return settings.get(key, fallback)
