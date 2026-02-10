import argparse
from tabulate import tabulate

from macro_report.io import read_rows
from macro_report.reports import REPORTS


def build_parser():
    parser = argparse.ArgumentParser(prog="macro-report")
    parser.add_argument("--files", nargs="+", required=True)
    parser.add_argument("--report", required=True, choices=sorted(REPORTS.keys()))
    return parser


def run(files, report_name):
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


def main():
    args = build_parser().parse_args()
    run(args.files, args.report)


if __name__ == "__main__":
    main()
