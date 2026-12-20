"""Print and buffer timestamped log messages."""

import time
from os import PathLike

LOG_LINES: list[str] = []
DEBUG = False


def log(message: str) -> None:
    """Print a timestamped message and buffer it for the log file."""
    stamp = time.strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{stamp}] {message}"
    LOG_LINES.append(line)
    print(line)


def debug(message: str) -> None:
    """Log a debug message when debugging is enabled."""
    if DEBUG:
        log(f"DEBUG: {message}")


def flush_log(path: str | PathLike[str]) -> None:
    """Append buffered messages to the log and clear them after writing."""
    with open(path, "a", encoding="utf-8") as log_file:
        for line in LOG_LINES:
            log_file.write(f"{line}\n")
    LOG_LINES.clear()
