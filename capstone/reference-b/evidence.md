# Synthetic stress · Evidence record

**Scope** — Learn2Prompt teaching example, synthetic data by the course authors, 2026-12-11. Local self-replay on Linux, Python 3.12.14 and Matplotlib 3.10.8, 2026-12-13. The prompts below are reconstructed teaching examples.

## Brief and prediction

**Question** — Which one-position omission most changes the mean signed stress difference? Can any omission change its sign?

**Input** — `data/synthetic_stress.csv`. SHA-256 `c16158fee5e5d6a412c27c2b6b1a094ac82b16bfaf42ecd42210133006c3cb64`. One fictional plate. Numeric position in mm, synthetic stress and assigned standard uncertainty in MPa. Use `after − before` on complete pairs only.

**Prediction** — Removing the positive change at 6 mm will make the negative mean more negative. I expect it to remain negative even without the largest decrease.

## Planning prompt

```text
Read the synthetic dictionary and the Project B report. Plan a calculation
that reveals whether the sign of the mean depends on one complete position.
Name one source of bias from missing data and a manual check. Make no edits.
```

**Decision** — Omit each complete pair once. Keep 4 mm in the base report. 4 mm դիրքի վերջնական չափումը բացակայում է։ Զրո գրելու դեպքում կստանայինք չեղած տարբերություն կամ սխալ քանակ։ Այն դուրս է մնում միջինից։

## Focused prompt

```text
Create sensitivity.py and test_sensitivity.py in this Project B copy.
Use load and match unchanged on the synthetic input. Write a new CSV file
selected by --out with columns omitted_mm,remaining_pairs,mean_delta_MPa.
Omit each complete pair once in numeric order. Keep zero. Use a blank mean
for no remaining values. Reject duplicate input and existing output.
Test the plate, reordered zero, one pair, no pairs and both rejections.
Show the expected and actual zero case, then both test suite results.
```

**Decision** — Accept `is not None`. Վերադասավորված օրինակում զրոն առկա չափումներից ստացված տարբերություն է։ Դրա կորուստը փոխում է նաև մյուս տողի արդյունքը։

## Failed check and repair

**Deliberate regression** — In a disposable copy, replace `if pair.delta is not None` with `if pair.delta`. Run `.venv/bin/python -B -m unittest test_sensitivity.SensitivityTests.test_zero_and_order -v`.

**Observed exit 1** — Actual `[['8.0', '0', '']]`. Expected `[['2.0', '1', '4.00'], ['8.0', '1', '0.00']]`.

```diff
-    complete = [pair for pair in pairs if pair.delta]
+    complete = [pair for pair in pairs if pair.delta is not None]
```

**Rerun** — Same test passed, exit 0. All six extension tests and all seven original tests passed with the repaired code.

## Independent calculation and interpretation

Սկզբնական հինգ տարբերություններն են −36, −30, +5, −14 և −8 MPa։ Միջինը −83 / 5 = −16.60 MPa է։ Եթե դուրս թողնենք 0 mm դիրքը, կստանանք (−30 + 5 − 14 − 8) / 4 = −11.75 MPa։ Աղյուսակի առաջին տողը համընկնում է այս հաշվարկին։

| Omitted (mm) | Remaining | Mean (MPa) | Absolute shift (MPa) |
|---:|---:|---:|---:|
| 0 | 4 | −11.75 | 4.85 |
| 2 | 4 | −13.25 | 3.35 |
| 6 | 4 | −22.00 | 5.40 |
| 8 | 4 | −17.25 | 0.65 |
| 10 | 4 | −18.75 | 2.15 |

Բոլոր հինգ միջինները բացասական են։ Միջինն ամենաշատը փոխվում է 6 mm դիրքը հանելիս՝ 5.40 MPa-ով։ Հենց այդ դիրքում էր տարբերությունը դրական։ Այս թիվը ցույց է տալիս մեկ զույգի ազդեցությունը միջինի վրա։ Գծապատկերի վերևի մասում ուղղահայաց հատվածները ցույց են տալիս առանձին չափումներին վերագրված ստանդարտ անորոշությունը։ Այս սինթետիկ օրինակով իրական նյութի վարքագիծը կանխատեսել չենք կարող։

## Clean handoff

**Commands** — Both setup and test blocks in `README.md`, from a fresh copy without an environment or output files. Compare both new CSVs with the first run using `diff -u`. Inspect the image and generated text.

**Observed** — Both CLI runs and both suites exited 0. Six positions, five pairs and five omissions. Both CSV comparisons exited 0. The figure labels the data synthetic, uses mm and MPa, and shows “No pair” at 4 mm. The interpretation reports −16.60 MPa.

**Release decision** — Accept this synthetic demonstration on the tested configuration. Other platforms and real specimens remain untested.
