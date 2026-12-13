# Project B · Milestones

**Time** — 80 minutes within 09-I. Keep `evidence.md` open throughout. Record the real outcome of each step, including any failed check.

## 1. Brief and prediction · 10 minutes

1. State the question, synthetic origin, units, sign convention and exclusion rule. Predict the effect of omitting 6 mm. Calculate one other omission by hand.
2. Write an English planning prompt. Ask for one likely mistake and a test that would expose it. Record your decision and a reason. Label any reconstructed responses.
3. From the course root, prepare a clean working folder. Keep this shell open.

```sh
base=projects/materials-analysis
export PYTHONDONTWRITEBYTECODE=1
work=$(mktemp -d)
cp -R "$base/data" "$base/measurements.py" "$base/requirements.txt" "$work/"
mkdir -p "$work/solution/tests"
cp "$base/solution/analysis.py" "$work/solution/"
cp "$base/solution/tests/test_analysis.py" "$work/solution/tests/"
printf 'Working folder = %s\n' "$work"
cd "$work"
```

## 2. First run · 15 minutes

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -B -m solution.analysis data/synthetic_stress.csv --out report
.venv/bin/python -B -m unittest discover -s solution/tests -v
```

**Checkpoint** — Confirm six positions, five complete pairs, 4 mm missing its final value and seven tests passing. Inspect the image for units and the synthetic label. Record the full mean.

## 3. Implementation and evidence · 35 minutes

1. Write a focused English prompt. Specify allowed files, preserved behavior and expected observations. Implement the new CLI and tests in `$work`.
2. In a disposable copy, show how dropping a valid zero changes an expected row. Save a failing assertion and the smallest corrective diff. Rerun the same test after the fix.
3. Run these commands in the correct working copy. Compare your manual result with the matching row. Explain the largest shift and the sign. Record your release decision.

```sh
.venv/bin/python -B -m unittest test_sensitivity -v
.venv/bin/python -B sensitivity.py data/synthetic_stress.csv --out report/sensitivity.csv
cat report/sensitivity.csv
```

## 4. Handoff · 20 minutes

1. Finish `README.md` and `evidence.md`. Build a fresh folder from the submission inputs only. From `$work` run the following commands.

```sh
review=$(mktemp -d)
cp -R data solution measurements.py requirements.txt sensitivity.py \
  test_sensitivity.py README.md evidence.md "$review/"
cd "$review"
```

2. Follow your README with a fresh environment. Generate `report/`. Compare both CSVs with the first run. Check the figure and interpretation. Record versions, test counts, differences and exit codes in the submission’s `evidence.md`. Identify a self-replay or a teammate run accurately.

```sh
diff -u "$work/report/comparison.csv" report/comparison.csv
diff -u "$work/report/sensitivity.csv" report/sensitivity.csv
```

3. **Package the submission.** In the clean replay folder, finish the evidence log. Copy the 14 files listed in the brief. Inspect the list before sharing.

```sh
submission=$(mktemp -d)
cp -R data solution measurements.py requirements.txt sensitivity.py \
  test_sensitivity.py README.md evidence.md report "$submission/"
find "$submission" -type f | sort
```

**Recovery** — If an output exists, choose a new destination. If fewer tests run, inspect the folder and test names. If a number differs, compare the input rows, units and denominator before editing code.

[Brief](independent.md) · [Rubric](rubric.md) · [Project B](../projects/materials-analysis/README.md) · [Module 09](../modules/09-capstone/README.md)
