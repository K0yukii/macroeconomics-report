from pathlib import Path

import pytest

from src.data_io import read_rows
from src.reports import average_gdp


def test_average_gdp_basic():
    """Checks average GDP for a simple case."""
    rows = [
        {"country": "A", "gdp": "10"},
        {"country": "A", "gdp": "20"},
        {"country": "B", "gdp": "30"},
    ]

    report = average_gdp(rows)

    assert report == [
        {"country": "B", "gdp": 30.0},
        {"country": "A", "gdp": 15.0},
    ]


def test_average_gdp_sort_desc():
    """Checks sorting by GDP in descending order."""
    rows = [
        {"country": "A", "gdp": "1"},
        {"country": "B", "gdp": "100"},
        {"country": "C", "gdp": "50"},
    ]

    report = average_gdp(rows)

    assert [r["country"] for r in report] == ["B", "C", "A"]


def test_average_gdp_skips_invalid_rows():
    """Checks that invalid rows are skipped."""
    rows = [
        {"country": "A", "gdp": "10"},
        {"country": "A", "gdp": "bad"},
        {"country": "", "gdp": "100"},
        {"country": "B", "gdp": None},
        {"country": "B", "gdp": "20"},
    ]

    report = average_gdp(rows)

    assert report == [
        {"country": "B", "gdp": 20.0},
        {"country": "A", "gdp": 10.0},
    ]


def test_read_rows_multiple_files(tmp_path: Path):
    """Checks reading and merging multiple CSV files."""
    f1 = tmp_path / "f1.csv"
    f2 = tmp_path / "f2.csv"

    f1.write_text(
        "country,year,gdp\n"
        "A,2023,10\n"
        "B,2023,20\n",
        encoding="utf-8",
    )
    f2.write_text(
        "country,year,gdp\n"
        "A,2022,30\n",
        encoding="utf-8",
    )

    rows = read_rows([str(f1), str(f2)])

    assert len(rows) == 3
    assert rows[0]["country"] == "A"
    assert rows[-1]["gdp"] == "30"


def test_read_rows_missing_file():
    """Checks error on missing CSV file."""
    with pytest.raises(FileNotFoundError):
        read_rows(["missing.csv"])
