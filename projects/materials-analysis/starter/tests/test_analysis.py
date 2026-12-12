import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from measurements import HEADER, load


ROOT = Path(__file__).resolve().parents[2]
SAMPLE = ROOT / "data/synthetic_stress.csv"


class ValidationTests(TestCase):
    def read(self, rows, header=None):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "input.csv"
            path.write_text((header or ",".join(HEADER)) + "\n" + rows, encoding="utf-8")
            return load(path)

    def test_public_cli(self):
        proc = subprocess.run([sys.executable, "-m", "starter.analysis", str(SAMPLE)],
                              cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertEqual(proc.stdout.splitlines(), [
            "Synthetic dataset", "before: 6 rows, 6 measured, 0 blank",
            "after: 6 rows, 5 measured, 1 blank"])

    def test_blank_and_measured_zero(self):
        r = self.read("4,before,0,0\n4,after,,\n")
        self.assertEqual(r["before"][4].stress, 0)
        self.assertIsNone(r["after"][4])

    def test_invalid_records(self):
        for row, error in [
            ("0,before,15", "four fields"), ("0,before,15,1,extra", "four fields"),
            ("0,unknown,2,1", "treatment"), ("-1,after,2,0", "position"),
            ("0,after,12,-1", "negative uncertainty"), ("0,after,foo,2", "invalid stress"),
            ("0,after,2,", "uncertainty"), ("0,before,,2", "invalid stress"),
            ("NaN,after,2,0", "non-finite position"), ("0,before,inf,2", "non-finite stress"),
            ("0,after,2,nan", "non-finite uncertainty"),
            ("2,before,3,1\n2.0,before,4,1", "duplicate"),
        ]:
            with self.subTest(row=row), self.assertRaisesRegex(ValueError, error):
                self.read(row)

    def test_header_units_and_empty_input(self):
        with self.assertRaisesRegex(ValueError, "expected header"):
            self.read("0,before,15,1", "position_mm,treatment,stress_Pa,uncertainty_MPa")
        with self.assertRaisesRegex(ValueError, "at least one"):
            self.read("")
