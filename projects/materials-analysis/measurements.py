"""Read the synthetic teaching CSV, retaining explicit missing measurements."""
import csv
import math
from dataclasses import dataclass
from pathlib import Path
from typing import Optional


HEADER = ["position_mm", "treatment", "stress_MPa", "uncertainty_MPa"]


@dataclass(frozen=True)
class Reading:
    stress: float
    uncertainty: float


Records = dict[str, dict[float, Optional[Reading]]]


def number(cell: str, name: str, line: int) -> float:
    try:
        value = float(cell)
    except ValueError:
        raise ValueError(f"line {line}: invalid {name}") from None
    if not math.isfinite(value):
        raise ValueError(f"line {line}: non-finite {name}")
    return value


def load(path: Path) -> Records:
    records: Records = {"before": {}, "after": {}}
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, strict=True)
        if next(reader, None) != HEADER:
            raise ValueError(f"expected header: {','.join(HEADER)}")
        for row in reader:
            line = reader.line_num
            if len(row) != len(HEADER):
                raise ValueError(f"line {line}: expected four fields")
            position, treatment, stress, uncertainty = (cell.strip() for cell in row)
            x = number(position, "position_mm", line)
            if x < 0 or treatment not in records:
                raise ValueError(f"line {line}: invalid position or treatment")
            if x in records[treatment]:
                raise ValueError(f"line {line}: duplicate ({x:g}, {treatment})")
            reading = None
            if stress or uncertainty:
                value = number(stress, "stress_MPa", line)
                u = number(uncertainty, "uncertainty_MPa", line)
                if u < 0:
                    raise ValueError(f"line {line}: negative uncertainty")
                reading = Reading(value, u)
            records[treatment][x] = reading
    if not any(records.values()):
        raise ValueError("expected at least one data row")
    return records
