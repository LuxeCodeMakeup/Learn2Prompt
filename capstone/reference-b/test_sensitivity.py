"""Exercise the sensitivity CLI against synthetic data in a Project B copy."""
import csv
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from unittest import TestCase


ROOT = Path(__file__).resolve().parent
SAMPLE = ROOT / "data/synthetic_stress.csv"
HEADER = ["omitted_mm", "remaining_pairs", "mean_delta_MPa"]


class SensitivityTests(TestCase):
    def setUp(self):
        work = TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.source = Path(work.name) / "synthetic.csv"
        self.output = self.source.with_name("sensitivity.csv")

    def write(self, data):
        self.source.write_text(
            "position_mm,treatment,stress_MPa,uncertainty_MPa\n" + data,
            encoding="utf-8",
        )
        return self.source

    def cli(self, source):
        return subprocess.run(
            [sys.executable, "-B", "sensitivity.py", str(source), "--out", str(self.output)],
            cwd=ROOT, capture_output=True, text=True,
        )

    def read(self, source):
        result = self.cli(source)
        self.assertEqual(result.returncode, 0, result.stderr)
        with self.output.open(newline="", encoding="utf-8") as stream:
            reader = csv.reader(stream)
            self.assertEqual(next(reader), HEADER)
            return list(reader)

    def test_synthetic_plate(self):
        self.assertEqual(self.read(SAMPLE), [
            ["0.0", "4", "-11.75"], ["2.0", "4", "-13.25"],
            ["6.0", "4", "-22.00"], ["8.0", "4", "-17.25"],
            ["10.0", "4", "-18.75"],
        ])

    def test_zero_and_order(self):
        source = self.write("8,before,7,1\n2,before,0,1\n2,after,0,1\n8,after,11,1\n")
        self.assertEqual(self.read(source), [["2.0", "1", "4.00"], ["8.0", "1", "0.00"]])

    def test_one_pair(self):
        source = self.write("3,before,8,1\n3,after,6,1\n4,after,7,1\n")
        self.assertEqual(self.read(source), [["3.0", "0", ""]])

    def test_no_pairs(self):
        source = self.write("2,before,7,1\n2,after,,\n")
        self.assertEqual(self.read(source), [])

    def test_duplicate_rejected(self):
        result = self.cli(self.write("2,before,7,1\n2.0,before,8,1\n"))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("duplicate", result.stderr)
        self.assertFalse(self.output.exists())

    def test_existing_file_preserved(self):
        self.output.write_text("original", encoding="utf-8")
        result = self.cli(SAMPLE)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.output.read_text(encoding="utf-8"), "original")
