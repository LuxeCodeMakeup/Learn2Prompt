"""Validate and inventory a synthetic stress CSV."""
import argparse
import csv
from pathlib import Path

from measurements import load


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    args = parser.parse_args()
    try:
        records = load(args.csv)
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(1, f"error: {error}\n")
    print("Synthetic dataset")
    for treatment, group in records.items():
        missing = sum(reading is None for reading in group.values())
        print(f"{treatment}: {len(group)} rows, {len(group) - missing} measured, {missing} blank")


if __name__ == "__main__":
    main()
