# Synthetic stress · Sensitivity report

**Location** — This folder contains the reference additions. If you are in Learn2Prompt, open section 2 of `solutions/09-I.md`. Run only the assembly commands from `base=projects/materials-analysis` through `cd "$work"`. Stop there. Run the steps below in that shell.

If you received the assembled submission, start in its root folder. Check that it contains `measurements.py`, `requirements.txt`, `solution/`, `data/`, `sensitivity.py` and `test_sensitivity.py`. If it already includes `report/`, choose an unused directory name in every command below.

**Question** — Does omitting any one complete synthetic position reverse the sign of the equal-weight mean change?

## Setup and run

1. Use Python 3.12 with `venv`, a POSIX shell, access to the pinned packages and a new output directory. Keep this shell open.

```sh
export PYTHONDONTWRITEBYTECODE=1
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -B -m solution.analysis data/synthetic_stress.csv --out report
.venv/bin/python -B sensitivity.py data/synthetic_stress.csv --out report/sensitivity.csv
```

2. Run both test suites. Expect seven original tests and six extension tests.

```sh
.venv/bin/python -B -m unittest discover -s solution/tests -v
.venv/bin/python -B -m unittest test_sensitivity -v
cat report/sensitivity.csv
```

3. Inspect `report/comparison.csv`, `report/stress.png` and `report/interpretation.md`. Expect six positions, five pairs and a mean of −16.60 MPa. Find the missing pair at 4 mm. In `report/sensitivity.csv`, expect five omissions. Omitting 6 mm leaves four pairs with mean −22.00 MPa. Read `evidence.md` for interpretation.

**Troubleshooting** — Start in the folder containing `measurements.py`. If `report` exists, use a fresh name in both commands. If Matplotlib needs a writable cache, set `export MPLCONFIGDIR=$(mktemp -d)`. For a failed check, keep the command and error, check the CSV against the synthetic data dictionary and report the mismatch to the project maintainer.
