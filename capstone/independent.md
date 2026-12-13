# Independent brief · Project B

**Research question** — In the synthetic plate, does omitting any one complete position change the sign of the mean signed stress change? Which omission moves the mean furthest from its original value?

Վեց դիրքերից մեկում վերջնական արժեքը բացակայում է։ Մեկ ուրիշում լարումն աճել է։ Թիմակիցը ցանկանում է հասկանալ, թե այդ մեկ աճը որքանով է ազդում ընդհանուր պատկերի վրա։ Ձեզ պետք է առանձին հաշվարկ յուրաքանչյուր ամբողջական զույգի համար։

## 1. Inputs and scope

Use a copy of [Project B](../projects/materials-analysis/README.md). Read the [synthetic data dictionary](../projects/materials-analysis/data/README.md), [raw CSV](../projects/materials-analysis/data/synthetic_stress.csv), [reader](../projects/materials-analysis/measurements.py) and [matching code](../projects/materials-analysis/solution/analysis.py). Preserve those files. Work from the raw CSV. Generate a fresh report.

**Provenance**-ը տվյալների ծագման և մշակման պատմությունն է։ Learn2Prompt-ի այս ուսումնական թվերը կազմված են ձեռքով։ SCI-02 հոդվածի հեղինակները չափումներ են կատարել պողպատների տարբեր խորություններում։ Հոդվածի չափումները այս աղյուսակի աղբյուրը չեն։ [Source register · DATA-01, SCI-02](../SOURCES.md)

## 2. Implement the extension

1. Reuse `load` and `match`. Calculate `delta = after − before` in MPa at each numeric position in mm. Keep only complete pairs for means. Count a measured zero.
2. Create `sensitivity.py INPUT --out NEW_FILE`. For each complete position, omit just that pair from the full set. Write one row per omission in ascending numeric order. Divide by the number of remaining pairs. Round only the final mean to two decimal places.
3. Write the CSV header `omitted_mm,remaining_pairs,mean_delta_MPa`. Use the decimal position as in `comparison.csv` and an integer count. With one pair, write a row with count 0 and a blank mean. With no pairs, write only the header.
4. Reject duplicate numeric keys and existing outputs with a nonzero exit. Preserve the previous file. Write CLI tests for the six cases in the [rubric](rubric.md).
5. Compare each new mean to the full mean. Report the largest absolute difference in MPa and the omitted position. Explain the sign, the missing value and the limits of this synthetic analysis.

## 3. Required submission

Submit the following files in one folder. Keep the environment and caches outside the submission. Recreate all four report files when checking the handoff.

```text
README.md                         Setup, run, tests, expected output, troubleshooting
evidence.md                       Brief, provenance, prompts, decisions and checks
measurements.py                   Original reader
requirements.txt                  Original package versions
data/README.md                    Original dictionary
data/synthetic_stress.csv         Original fixture
solution/analysis.py              Original report generator
solution/tests/test_analysis.py   Original seven tests
sensitivity.py                    Your new CLI
test_sensitivity.py               Your new tests
report/comparison.csv             Paired measurements and changes
report/stress.png                 Labeled synthetic figure
report/interpretation.md          Original report interpretation
report/sensitivity.csv            New omission table
```

**Pass criteria** — Score at least 80/100 and meet every required condition in the rubric. Demonstrate the new behavior in your own copy before consulting the answer.

[Milestones](milestones.md) · [Rubric](rubric.md) · [09-I](../exercises/09-I.md) · [Module 09](../modules/09-capstone/README.md)
