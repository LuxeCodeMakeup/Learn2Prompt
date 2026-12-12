import csv
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from measurements import HEADER, Reading, load
from solution.analysis import match


ROOT = Path(__file__).resolve().parents[2]
SAMPLE = ROOT / "data/synthetic_stress.csv"


class ReportTests(TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.output = Path(folder.name) / "report"

    def cli(self, source):
        return subprocess.run([sys.executable, "-m", "solution.analysis", str(source),
                               "--out", str(self.output)], cwd=ROOT, capture_output=True, text=True)

    def test_position_matching(self):
        pairs = {p.position: p for p in match(load(SAMPLE))}
        self.assertEqual(pairs[2].delta, -30)  # 102 - 132, independently calculated.
        self.assertIsNone(pairs[4].delta)
        self.assertEqual(pairs[6].delta, 5)

    def test_unpaired_positions_and_zero(self):
        r = Reading(0, 1)
        pairs = match({"before": {1: r, 2: r}, "after": {3: r, 2: r}})
        self.assertEqual([(p.position, p.delta) for p in pairs], [(1, None), (2, 0), (3, None)])

    def test_order_invariance(self):
        original = load(SAMPLE)
        reordered = {name: dict(reversed(list(rows.items()))) for name, rows in original.items()}
        self.assertEqual(match(original), match(reordered))

    def test_public_report(self):
        result = self.cli(SAMPLE)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("6 positions, 5 matched pairs", result.stdout)
        with (self.output / "comparison.csv").open(newline="") as stream:
            rows = list(csv.DictReader(stream))
        self.assertEqual([row["delta_MPa"] for row in rows],
                         ["-36.0", "-30.0", "", "5.0", "-14.0", "-8.0"])
        self.assertEqual(rows[2]["after_MPa"], "")
        image = (self.output / "stress.png").read_bytes()
        self.assertEqual(image[:8], b"\x89PNG\r\n\x1a\n")
        report = (self.output / "interpretation.md").read_text(encoding="utf-8")
        for expected in ("Synthetic", "-16.60 MPa", "4 mm"):
            self.assertIn(expected, report)

    def test_no_matched_pairs(self):
        source = self.output.parent / "single.csv"
        source.write_text(",".join(HEADER) + "\n0,before,-20,1\n", encoding="utf-8")
        result = self.cli(source)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("0 matched pairs", result.stdout)
        self.assertNotIn("միջին փոփոխությունը", (self.output / "interpretation.md").read_text())

    def test_invalid_csv_creates_no_report(self):
        source = self.output.parent / "broken.csv"
        source.write_text(",".join(HEADER) + "\n2,after,not-a-number,4\n", encoding="utf-8")
        result = self.cli(source)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("line 2: invalid stress_MPa", result.stderr)
        self.assertFalse(self.output.exists())

    def test_existing_report_preserved(self):
        self.output.mkdir()
        marker = self.output / "original"
        marker.write_text("retain")
        result = self.cli(SAMPLE)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("already exists", result.stderr)
        self.assertEqual(list(self.output.iterdir()), [marker])
        self.assertEqual(marker.read_text(), "retain")
