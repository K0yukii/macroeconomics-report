"""CLI for macroeconomic reports."""

import argparse

from tabulate import tabulate

from src.data_io import read_rows
from src.reports import REPORTS


def build_parser() -> argparse.ArgumentParser:
    """Build the argument parser."""
    parser = argparse.ArgumentParser(prog="macro-report")
    parser.add_argument("--files", nargs="+", required=True)
    parser.add_argument("--report", required=True, choices=sorted(REPORTS.keys()))
    return parser


def run(files: list[str], report_name: str) -> None:
    """Run a report and print the result."""
    rows = read_rows(files)
    report = REPORTS[report_name](rows)

    print(
        tabulate(
            report,
            headers="keys",
            tablefmt="github",
            floatfmt=".2f",
        )
    )


def main() -> None:
    """CLI entry point."""
    args = build_parser().parse_args()
    run(args.files, args.report)


if __name__ == "__main__":
    main()
