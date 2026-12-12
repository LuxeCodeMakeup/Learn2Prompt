"""Generate a comparison table, figure and interpretation from a synthetic stress CSV."""
import argparse
import csv
from dataclasses import dataclass
from pathlib import Path
from statistics import mean
from tempfile import TemporaryDirectory
from typing import Optional

from measurements import Reading, Records, load


@dataclass(frozen=True)
class Pair:
    position: float
    before: Optional[Reading]
    after: Optional[Reading]

    @property
    def delta(self):
        if self.before is None or self.after is None:
            return None
        return self.after.stress - self.before.stress


def match(records: Records) -> list[Pair]:
    before, after = records["before"], records["after"]
    positions = sorted(before.keys() | after.keys())
    return [Pair(x, before.get(x), after.get(x)) for x in positions]


def write_table(path, pairs):
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(["position_mm", "before_MPa", "after_MPa", "delta_MPa"])
        for p in pairs:
            writer.writerow([p.position, p.before.stress if p.before else None,
                             p.after.stress if p.after else None, p.delta])


def draw(path, pairs):
    from matplotlib.backends.backend_agg import FigureCanvasAgg
    from matplotlib.figure import Figure

    fig = Figure(figsize=(8.4, 6.5), layout="constrained", facecolor="white")
    FigureCanvasAgg(fig)
    raw, change = fig.subplots(2, 1, sharex=True, height_ratios=[1.5, 1])
    fig.suptitle("Residual stress before and after heat treatment", fontsize=17, weight="bold")
    raw.set_title("Synthetic teaching data   •   Error bars show ±1 standard uncertainty",
                  fontsize=10, color="#445160", loc="left", pad=9)
    for field, color, marker in [("before", "#155b87", "o"), ("after", "#ac4827", "s")]:
        samples = [(p.position, getattr(p, field)) for p in pairs if getattr(p, field)]
        raw.errorbar([x for x, _ in samples], [r.stress for _, r in samples],
                     yerr=[r.uncertainty for _, r in samples], fmt=marker,
                     color=color, capsize=4, markersize=6, label=field.capitalize())
    raw.legend(frameon=False)
    raw.set_ylabel("Residual stress (MPa)")
    change.axhline(0, color="#637383", linewidth=1)
    for p in pairs:
        if p.delta is None:
            change.text(p.position, 0.07, "No pair", transform=change.get_xaxis_transform(),
                        ha="center", va="bottom", fontsize=9, color="#586575")
        else:
            change.vlines(p.position, 0, p.delta, color="#367463", linewidth=2)
            change.plot(p.position, p.delta, "o", color="#225e50")
    change.set_ylabel("After − before (MPa)")
    change.set_xlabel("Position along plate (mm)")
    if len(pairs) <= 15:
        change.set_xticks([p.position for p in pairs])
    for ax in (raw, change):
        ax.grid(axis="y", color="#e0e6eb", linewidth=0.8)
        ax.set_axisbelow(True)
        ax.spines[["top", "right"]].set_visible(False)
        ax.margins(x=0.09, y=0.16)
    fig.savefig(path, dpi=160, metadata={"Title": "Synthetic residual stress comparison"})


def write_interpretation(path, pairs):
    matched = [p for p in pairs if p.delta is not None]
    lines = ["# Synthetic teaching data · Residual stress", "",
             f"Տվյալները սինթետիկ են։ {len(pairs)} դիրքից {len(matched)}-ի համար կան երկու չափումները։"]
    if matched:
        lower = sum(p.delta < 0 for p in matched)
        higher = sum(p.delta > 0 for p in matched)
        lines.extend(["", f"Լարումը նվազել է {lower} դիրքում, աճել է {higher} դիրքում, "
                      f"իսկ {len(matched)-lower-higher} դիրքում մնացել է նույնը։ "
                      f"Զույգերի միջին փոփոխությունը ({len(matched)} դիրք, հավասար կշիռ) "
                      f"{mean(p.delta for p in matched):.2f} MPa է։"])
    for p in pairs:
        missing = [name for name in ("before", "after") if getattr(p, name) is None]
        if missing:
            lines.extend(["", f"{p.position:g} mm դիրքում բացակայում է "
                          f"{' / '.join(missing)} չափումը։ Այդ դիրքի տարբերությունը չի հաշվարկվել։"])
    lines.extend(["", "Տարբերությունը հաշվվում է որպես after − before։ Գծապատկերի վերևի հատվածում "
                  "յուրաքանչյուր ուղղահայաց գծիկ ցույց է տալիս տվյալ արժեքին վերագրված մեկ ստանդարտ "
                  "անորոշությունը։ Դիրքերի միջև փոփոխությունն արտացոլում է տարածական տարբերությունը։ "
                  "Այս օրինակից չի կարելի եզրակացնել, թե ինչպես կփոխվի իրական նմուշի լարումը։"])
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def publish(output, pairs):
    if output.exists():
        raise ValueError(f"output already exists: {output}")
    with TemporaryDirectory(dir=output.parent) as scratch:
        report = Path(scratch) / "report"
        report.mkdir()
        write_table(report / "comparison.csv", pairs)
        draw(report / "stress.png", pairs)
        write_interpretation(report / "interpretation.md", pairs)
        report.rename(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("--out", type=Path, required=True, help="new report directory")
    args = parser.parse_args()
    try:
        pairs = match(load(args.csv))
        publish(args.out, pairs)
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(1, f"error: {error}\n")
    print(f"Synthetic dataset: {len(pairs)} positions, "
          f"{sum(p.delta is not None for p in pairs)} matched pairs.")
    print(f"Report: {args.out}")


if __name__ == "__main__":
    main()
