"""CSV input utilities."""

import csv
from pathlib import Path


def read_rows(paths: list[str]) -> list[dict[str, str]]:
    """Read rows from one or more CSV files."""
    rows = []

    for p in paths:
        path = Path(p)
        if not path.is_file():
            raise FileNotFoundError(f"CSV not found: {p}")

        with path.open(encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            rows.extend(reader)

    return rows
