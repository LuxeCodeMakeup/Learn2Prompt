"""Rebuild the two Module 07 teaching figures from Project B's synthetic CSV."""
import argparse
import csv
from math import sqrt
from pathlib import Path
from statistics import mean

from matplotlib.figure import Figure

SOURCE = Path(__file__).resolve().parents[2] / "projects/materials-analysis/data/synthetic_stress.csv"
INK, BLUE, GREEN, RUST = "#18384b", "#155b87", "#155f50", "#a04323"


def read_fixture():
    readings = {"before": {}, "after": {}}
    with SOURCE.open(newline="", encoding="utf-8") as stream:
        for row in csv.DictReader(stream):
            if row["stress_MPa"]:
                readings[row["treatment"]][int(row["position_mm"])] = (
                    int(row["stress_MPa"]), int(row["uncertainty_MPa"])
                )
    return readings["before"], readings["after"]


def pairing(before, after):
    """Show which values enter each denominator and the effect of a missing reading."""
    fig = Figure(figsize=(7.2, 3.45), facecolor="white")
    fig.text(.015, .94, "Synthetic plate   /   Which positions count?", fontsize=14,
             weight="bold", color=INK)
    ax = fig.add_axes([.015, .31, .97, .56])
    positions = sorted(before.keys() | after.keys())
    matched = before.keys() & after.keys()
    ax.set(xlim=(-1.4, 6.9), ylim=(-.6, 3))
    ax.set_axis_off()
    ax.text(-1.37, 2.61, "Position", size=10, weight="bold", color=INK)
    for col, x in enumerate(positions):
        ax.text(col, 2.61, f"{x} mm", ha="center", color=INK, weight="bold", size=10)
        for row, series in [(2, before), (1, after), (0, None)]:
            if series is None:
                val = f"{after[x][0] - before[x][0]:+d}" if x in matched else "No pair"
            else:
                val = str(series[x][0]) if x in series else "Blank"
            bg, fg = (("#e8f0f4", INK) if row else ("#dcefe9", GREEN))
            if x not in matched:
                bg, fg = "#fae9df", RUST
            ax.add_patch(figure_cell(col, row, bg))
            ax.text(col, row, val.replace("-", "−"), ha="center", va="center", color=fg,
                    fontsize=10, weight="bold" if not row or x not in matched else "normal")
    for i, name in enumerate(("Change", "After", "Before")):
        ax.text(-1.37, i, name, va="center", weight="bold", color=INK, size=10)
    ax.text(6.25, 2.61, "Count", ha="center", color=INK, weight="bold", size=10)
    for i, group in enumerate((matched, after, before)):
        ax.text(6.25, i, str(len(group)), va="center", ha="center", weight="bold",
                size=11, color=INK)
    old = mean(v for v, _ in before.values())
    new = mean(v for v, _ in after.values())
    old_paired = mean(before[x][0] for x in matched)
    new_paired = mean(after[x][0] for x in matched)
    fig.text(.015, .23, "Stress and signed change in MPa", color=INK, size=9)
    for y, label, final, initial, color in [
        (.13, "All readings by state", new, old, RUST),
        (.025, "Matched positions only", new_paired, old_paired, GREEN),
    ]:
        fig.text(.015, y, label, color=color, weight="bold", size=10)
        value = f"{final:.2f} − {initial:.2f}  =  {final - initial:.2f} MPa"
        fig.text(.46, y, value.replace("-", "−"), color=color, weight="bold", size=10)
    return fig


def figure_cell(col, row, color):
    from matplotlib.patches import Rectangle

    return Rectangle((col - .467, row - .443), .934, .886, facecolor=color)


def uncertainty(before, after):
    """Apply JCGM 100:2008, section 5.2, equation (16), with coefficients +1, −1."""
    b, a = before[2][1], after[2][1]

    def model(r):
        return sqrt(a * a + b * b - 2 * r * a * b)

    fig = Figure(figsize=(7.2, 3.55), facecolor="white")
    fig.text(.015, .93, "Synthetic 2 mm pair   /   What if the readings are correlated?",
             size=13, weight="bold", color=INK)
    fig.text(.015, .84, f"Scenarios only     •     Before u = {b} MPa     •     After u = {a} MPa",
             size=10, color=INK)
    ax = fig.add_axes([.12, .18, .85, .60])
    rs = [i / 100 for i in range(-100, 101)]
    ax.plot(rs, [model(r) for r in rs], color=BLUE, lw=2.6)
    ax.set(xlim=(-1.03, 1.03), ylim=(0, 8.5), xticks=[-1, -.5, 0, .5, 1],
           yticks=[0, 2, 4, 6, 8])
    ax.set_xlabel("Assumed correlation coefficient r", color=INK)
    ax.set_ylabel("u(change)  (MPa)", color=INK)
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["bottom", "left"]].set_color("#91a5b0")
    ax.tick_params(colors=INK, length=0, pad=5)
    ax.grid(axis="y", color="#e0e9ed")
    for r, color in [(-.5, GREEN), (0, RUST), (.5, GREEN)]:
        u = model(r)
        ax.vlines(r, 0, u, ls="--", lw=1.2, color=color)
        ax.plot(r, u, "o", ms=7, color=color)
        ax.annotate(f"{u:.2f} MPa", (r, u), xytext=(8, 6), textcoords="offset points",
                    color=color, fontsize=10, weight="bold")
    return fig


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="new directory for both PNG files")
    destination = parser.parse_args().output
    destination.mkdir()
    fixture = read_fixture()
    for name, make in [("pairs", pairing), ("correlation", uncertainty)]:
        make(*fixture).savefig(destination / f"07-{name}.png", dpi=200)
