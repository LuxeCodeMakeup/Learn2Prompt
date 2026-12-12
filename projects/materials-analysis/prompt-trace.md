# Project B · Prompt and change record

**Provenance** — Illustrative, reconstructed prompts. The commands below exercised the actual implementation and an intentionally faulty copy.

## Build prompt

```text
Build a synthetic materials-science workflow in Python. Provide a runnable starter
that reads and validates a CSV with position_mm, treatment, stress_MPa and
uncertainty_MPa. Centralize validation so the complete edition reads the same inputs.
Require finite values, nonnegative position and uncertainty, and a unique
numeric position per treatment. Accept a blank measurement only when both value
and uncertainty are blank. Keep measured zero distinct from missing data.

In the full report take the union of before and after positions. Pair by numeric
position even when rows are reordered. Keep unpaired positions visible. Calculate
delta = after - before only for complete pairs. Export the comparison CSV, a
unit-labeled PNG with individual uncertainties, and a short Armenian interpretation.
Label the data, figure and interpretation synthetic. Include an independently
calculated expected value in a test. Provide exact setup, run and test commands.
```

[Input fixture](data/synthetic_stress.csv) · [CSV reader](measurements.py) · [Starter](starter/analysis.py) · [Complete implementation](solution/analysis.py) · [Report](report/interpretation.md)

## Focused change prompt

```text
Investigate the 2 mm comparison. Show the two source rows, the expected signed
difference, and the actual result from the existing code before proposing a fix.
Keep the original CSV order. Fix only the matching logic. Check that 4 mm retains
its before reading and has no delta. Run the targeted test and the full suite.
```

**Illustrative flawed change** — Ծրագիրը վերցնում է դասավորված դիրքերը և զուգավորում դրանք վերջնական չափումների հետ՝ ըստ CSV-ի տողերի հերթականության։ Թվերը վերջավոր են, իսկ տողերի քանակը ճիշտ է։ Այդ պայմանները բավարար չեն ճիշտ համադրումը հաստատելու համար։ [Exact faulty diff](evidence/row-order.patch)

## Reproduce the failure and fix

1. Complete setup in the project README. From `materials-analysis`, copy the source and tests to a temporary directory. Use the POSIX `patch` utility.

   ```sh
   py="$PWD/.venv/bin/python"
   trial=$(mktemp -d)
   cp -R measurements.py data starter solution "$trial/"
   patch -d "$trial" -p0 < evidence/row-order.patch
   ```

2. Run the targeted test in the faulty copy. Expect a nonzero exit and `-20.0 != -30`.

   ```sh
   (cd "$trial" && "$py" -m unittest discover -s solution/tests -k test_position_matching -v)
   ```

3. Restore the position lookup. Run the same assertion and the full report suite.

   ```sh
   patch -R -d "$trial" -p0 < evidence/row-order.patch
   (cd "$trial" && "$py" -m unittest discover -s solution/tests -k test_position_matching -v)
   (cd "$trial" && "$py" -m unittest discover -s solution/tests -v)
   ```

2 mm դիրքի սկզբնական արժեքը 132 MPa է։ Սխալ տարբերակը վերցնում է 0 mm դիրքի վերջնական արժեքը՝ 112 MPa։ Ճիշտ տարբերակը գտնում է 2 mm դիրքի վերջնական արժեքը՝ 102 MPa։ Այդ պատճառով թեստում ակնկալվում է −30 MPa։ [Verification record](evidence/verification.md)
