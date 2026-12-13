"""Cross-check a validated Module 07 synthetic fixture without importing Project B.

Use the starter to validate the input first. These two fixtures have small, exact
integer readings. Compare every exported row using decimal arithmetic and a
separate search for each state. This is a teaching check, not a new CSV reader.
"""
import argparse
import csv
from decimal import Decimal, InvalidOperation
from pathlib import Path


RAW = ("position_mm", "treatment", "stress_MPa", "uncertainty_MPa")
EXPORT = ("position_mm", "before_MPa", "after_MPa", "delta_MPa")


def rows(path, fields):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream)
        if next(reader, None) != list(fields):
            raise ValueError(f"{path.name}: unexpected header")
        results = []
        for row in reader:
            if len(row) != len(fields):
                raise ValueError(f"{path.name}:{reader.line_num}: expected four fields")
            results.append(dict(zip(fields, row)))
        return results


def audit(raw, table):
    original = rows(raw, RAW)
    positions = sorted({Decimal(row["position_mm"]) for row in original})
    actual = rows(table, EXPORT)
    if len(actual) != len(positions):
        raise ValueError(f"expected {len(positions)} positions, got {len(actual)} rows")

    def lookup(x, stage):
        for row in original:
            if Decimal(row["position_mm"]) == x and row["treatment"] == stage:
                cell = row["stress_MPa"]
                return Decimal(cell) if cell else None
        return None

    changes = []
    for x, row in zip(positions, actual):
        before = lookup(x, "before")
        after = lookup(x, "after")
        change = None
        if before is not None and after is not None:
            change = after - before
            changes.append(change)
        expected = (x, before, after, change)
        observed = tuple(Decimal(row[k]) if row[k] else None for k in EXPORT)
        if observed != expected:
            raise ValueError(f"{x} mm: expected {expected}, got {observed}")

    print(f"Synthetic check: {len(positions)} positions, {len(changes)} pairs.")
    if changes:
        print(f"Sum = {sum(changes)} MPa. Mean = {sum(changes)/len(changes):.2f} MPa.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw", type=Path, help="validated synthetic input CSV")
    parser.add_argument("comparison", type=Path, help="generated comparison CSV")
    args = parser.parse_args()
    try:
        audit(args.raw, args.comparison)
    except (ValueError, InvalidOperation) as error:
        parser.exit(1, f"error: {error}\n")
