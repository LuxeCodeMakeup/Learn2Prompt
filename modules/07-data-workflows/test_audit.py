"""Check that the independent audit distinguishes empty cells from lost fields."""
import contextlib
import io
from pathlib import Path
import tempfile
import unittest

from audit import audit

BASE = Path(__file__).resolve().parents[2] / "projects/materials-analysis"
RAW = BASE / "data/synthetic_stress.csv"
TABLE = BASE / "report/comparison.csv"


class AuditTests(unittest.TestCase):
    def test_blank_cells_preserve_five_pairs(self):
        with contextlib.redirect_stdout(io.StringIO()) as log:
            audit(RAW, TABLE)
        self.assertIn("6 positions, 5 pairs.", log.getvalue())
        self.assertIn("Mean = -16.60 MPa.", log.getvalue())

    def test_reject_damaged_exports(self):
        with tempfile.TemporaryDirectory() as folder:
            copy = Path(folder) / "comparison.csv"
            for old, new in [
                ("4.0,115.0,,", "4.0,115.0"),
                ("4.0,115.0,,", "4.0,115.0,,,junk"),
                ("delta_MPa", "delta_Pa"),
                ("-30.0", "30.0"),
            ]:
                with self.subTest(change=new):
                    copy.write_text(TABLE.read_text().replace(old, new))
                    with self.assertRaises(ValueError):
                        audit(RAW, copy)


if __name__ == "__main__":
    unittest.main()
