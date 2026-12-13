"""Omit each complete synthetic pair once and report the remaining mean."""
import argparse
import csv
from pathlib import Path
from statistics import mean

from measurements import load
from solution.analysis import match


def rows(pairs):
    complete = [pair for pair in pairs if pair.delta is not None]
    for omitted in complete:
        remaining = [p.delta for p in complete if p.position != omitted.position]
        value = f"{mean(remaining):.2f}" if remaining else ""
        yield omitted.position, len(remaining), value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("--out", type=Path, required=True, help="new CSV file")
    args = parser.parse_args()
    try:
        pairs = match(load(args.csv))
        table = list(rows(pairs))
        with args.out.open("x", newline="", encoding="utf-8") as stream:
            writer = csv.writer(stream, lineterminator="\n")
            writer.writerow(["omitted_mm", "remaining_pairs", "mean_delta_MPa"])
            writer.writerows(table)
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(1, f"error: {error}\n")
    print(f"Synthetic data: {len(table)} omissions.")


if __name__ == "__main__":
    main()
