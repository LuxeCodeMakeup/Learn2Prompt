# Module 06 · Debugging and testing with AI

**Prerequisite** — [Module 05](../05-git-collaboration/README.md), Python 3.12, a POSIX shell, `mktemp`, `patch` and `diff`.\
**Study time** — 90 minutes. Lesson and illustrated notes 40, guided exercise 20, independent exercise 20, quiz 5, summary 5.\
**Prompting skill** — Ask for a reproduced failure before requesting a patch.

## Learning objectives

- Record the exact input, expected output and observed output in each project.
- Show how a weak assertion passes on faulty code. Strengthen it to expose the error.
- Trace a wrong value to one selection rule. Test the smallest fix with the same input.
- Evaluate an AI report using the test name, failure reason, exit code and suite count.

## 1. What does a passing check prove?

Անին ավարտել է երկու առաջադրանքից մեկը։ Ծրագիրը հայտնում է, որ երկրորդի կարգավիճակը փոխվել է։ Արամը նկատում է, որ ցուցակում այլևս անավարտ առաջադրանք չկա։ Ո՞ր տվյալը պետք է ստուգեն միասին։

**Debugging**-ը ծրագրի սխալը վերարտադրելու, դրա պատճառը գտնելու և ուղղումը ստուգելու աշխատանքն է։ **Test**-ը որոշակի պայմաններում ստուգում է ծրագրի վարքագիծը։ **Assertion**-ը թեստում գրված ստուգման պայմանն է։ Եթե այն չի կատարվում, թեստը ձախողվում է։

**Predict first.** Let `status = "todo"`. Which check fails?

```python
self.assertTrue(status)
self.assertEqual(status, "done")
```

**Answer** — Only the second check fails. Առաջինը ստուգում է `bool(status)` արժեքը։ Ոչ դատարկ տողի դեպքում այն `True` է։ Երկրորդը համեմատում է երկու արժեք։ Եթե կարևոր է նաև առաջին առաջադրանքի վիճակը, այդ ստուգումը պետք է ընդգրկի երկու տողն էլ։ [Source register · TEST-01](../../SOURCES.md)

**Regression test**-ը ստուգում է՝ նախկինում ուղղված սխալը նորից ի հայտ եկե՞լ է։ **Test suite**-ը միասին գործարկվող թեստերի խումբ է։ Նախ գործարկեք այն թեստը, որը պետք է հայտնաբերի տվյալ սխալը։ Ուղղումից հետո նույն թեստով ստուգեք արդյունքը։ Հետո գործարկեք ամբողջ խումբը։

## Worked example 1 · One update, two changed tasks

**Rule** — `status 2 done` must change only task 2. Both tasks start in `todo`.

**Vague prompt**

```text
The tracker looks wrong. Fix it and tell me if it works.
```

**Illustrative flawed AI response**

> I ran status 2 done. The program printed “Updated task 2.” I checked task 2 in the database. It is done. The problem is resolved.

**Predict first.** Would all three observations still hold if the command changed every task owned by Ani?

**Revised prompt · diagnosis only**

```text
Use the disposable tracker copy I provide. Leave source and tests unchanged.
In a new temporary database, add Calibrate and Plot for Ani, in that order.
Record list before and after status 2 done. Only task 2 should change.
Run test_status_changes_only_selected_task. Give the exact commands,
both lists, the first differing row, test count and exit code. Identify
the line that selects the affected rows. Stop before proposing a patch.
Mark anything you cannot run as "not run".
```

**Replay from the course root.** Use one shell that stays open after a failed command. Expect exit code 1 for a failing assertion or a `diff` that finds changes. The prompts are illustrative. The results below come from local runs. An AI account is optional.

### 1. Reproduce the report

Copy the [complete tracker](../../projects/assignment-tracker/solution/tracker.py). Apply the [deliberate fault](../../projects/assignment-tracker/evidence/owner-wide-update.patch) only in the copy. For a live diagnosis, give the agent the printed folder path and ask it to use its own new database.

```sh
s=projects/assignment-tracker
a=$(mktemp -d)
cp -R "$s/solution/." "$a/"
patch -d "$a" -p0 < "$s/evidence/owner-wide-update.patch"
cp "$a/tracker.py" "$a/before.py"
echo "$a"
db="$a/demo.sqlite3"
tracker_trial() { python3 "$a/tracker.py" --db "$db" "$@"; }
tracker_trial add Calibrate --owner Ani
tracker_trial add Plot --owner Ani
tracker_trial list
tracker_trial status 2 done
tracker_trial list
```

**Observed output**

```text
Created task 1.
Created task 2.
ID	Owner	Status	Title
1	Ani	todo	Calibrate
2	Ani	todo	Plot
Updated task 2.
ID	Owner	Status	Title
1	Ani	done	Calibrate
2	Ani	done	Plot
```

**Answer** — Yes. Առաջին առաջադրանքը պետք է մնար `todo`։ Տպված հաղորդագրության մեջ ծրագիրը նշում է հրամանում տրված համարը։ Այն չի թվարկում փոխված տողերը։

### 2. Compare two checks on the faulty code

Run the weak assertion on the saved database.

```sh
python3 - "$db" <<'PY'
from sqlite3 import connect
from sys import argv
from unittest import TestCase
with connect(argv[1]) as db:
    row = db.execute("SELECT status FROM tasks WHERE id = 2").fetchone()
TestCase().assertEqual(row, ("done",))
print("PASS: task 2 is done")
PY
```

**Observed output** — `PASS: task 2 is done`. Նույնիսկ ճշգրիտ հավասարության ստուգումը բաց է թողնում առաջին տողի սխալը։ [Existing test](../../projects/assignment-tracker/solution/tests/test_tracker.py) ֆայլի `test_status_changes_only_selected_task` թեստը նոր բազայում կրկնում է նույն քայլերը։ Այն ստուգում է երկու տողն էլ։

```python
self.assertEqual(self.tasks(), [
    ["1", "Ani", "todo", "Calibrate"],
    ["2", "Ani", "done", "Plot"],
])
```

Run the stronger test. `-k` ընտրանքը թեստերն ընտրում է ըստ անվան։ `-v` ընտրանքով կտեսնեք գործարկված թեստի անունը։ [Source register · TEST-02](../../SOURCES.md)

```sh
tracker_tests() { python3 -B -m unittest discover -s "$a/tests" -v "$@"; }
tracker_tests -k test_status_changes_only_selected_task
echo "$?"
```

**Observed failure** — One test, exit code 1. The first row below is actual. The next is expected.

```text
First differing element 0:
['1', 'Ani', 'done', 'Calibrate']
['1', 'Ani', 'todo', 'Calibrate']
```

### 3. Isolate the cause and verify the fix

**Diagnosis** — `WHERE owner = (SELECT owner FROM tasks WHERE id = ?)` պայմանը նախ գտնում է երկրորդ առաջադրանքի պատասխանատուին՝ Անիին։ Այնուհետև SQLite-ը փոխում է Անիի երկու տողերն էլ։ Մեկ առաջադրանք ունենալու դեպքում երկու կանոնն էլ կընտրեին նույն տողը։ [Source register · TEST-04](../../SOURCES.md)

**Follow-up prompt**

```text
The two-row test exposed the unwanted update. Propose a one-line change
to the status UPDATE in tracker.py. Preserve all tests. Show the diff
and give commands to rerun the same test and the full suite.
```

Reverse the deliberate fault once. Check that only the status selection changes to `WHERE id = ?`.

```sh
patch -R -d "$a" -p0 < "$s/evidence/owner-wide-update.patch"
diff -u "$a/before.py" "$a/tracker.py"
tracker_tests -k test_status_changes_only_selected_task
echo "$?"
tracker_tests
tracker_trial list
```

**Observed result** — One targeted pass, exit 0. All eight tests passed. The original database still showed `done` for both rows.

**Check a fresh database.** Ծրագրի ուղղումը գործում է հաջորդ թարմացման ժամանակ։ Արդեն փոխված գրառումները վերականգնելու համար հարկավոր է իմանալ դրանց նախորդ վիճակը։

```sh
db="$a/fresh.sqlite3"
tracker_trial add Calibrate --owner Ani
tracker_trial add Plot --owner Ani
tracker_trial status 2 done
tracker_trial list
```

**Fresh result** — `1 / Ani / todo / Calibrate` and `2 / Ani / done / Plot`. [Project A evidence](../../projects/assignment-tracker/evidence/verification.md)

## Worked example 2 · Which measurement belongs at 2 mm?

Project B-ի [սինթետիկ տվյալները](../../projects/materials-analysis/data/synthetic_stress.csv) նկարագրում են թիթեղի լարումը ջերմամշակումից առաջ և հետո։ Դիրքի միավորը միլիմետրն է (mm), լարման միավորը՝ մեգապասկալը (MPa)։ **Delta**-ն նույն դիրքի վերջնական և սկզբնական արժեքների տարբերությունն է՝ `after − before`։ **Key**-ը տվյալը գտնելու համար օգտագործվող արժեքն է։ Այստեղ յուրաքանչյուր փուլի ներսում բանալին դիրքն է։

**Predict first.** Compute the expected delta at 2 mm. What would you get if you took the second `after` row instead? Use the original order.

```csv
position_mm,treatment,stress_MPa,uncertainty_MPa
0,before,148,4
2,before,132,4
4,before,115,3
6,before,88,3
8,before,84,3
10,before,72,2
8,after,70,3
0,after,112,3
6,after,93,3
10,after,64,2
2,after,102,4
4,after,,
```

**Vague prompt**

```text
Fix the stress comparison. The numbers look wrong.
```

**Illustrative flawed AI response**

> I sorted the input CSV by position. The rows now line up, so I kept the existing calculation.

Տողերը վերադասավորելուց հետո սխալը կարող է թաքնվել։ Մեզ անհրաժեշտ է գտնել սխալ զույգը հենց սկզբնական ֆայլում։

**Revised prompt · diagnosis only**

```text
In this temporary Project B copy, do not edit files. Read the original CSV
in its given order. Quote both 2 mm rows and calculate after minus before
by hand. Run test_position_matching. Trace the observed after value to
its source position. Check 4 mm separately. Show evidence before any fix.
```

### 1. Run the failing case

Start from the course root. Use one shell. If you already have the [Project B dependencies](../../projects/materials-analysis/requirements.txt) active, skip this setup. Only the full report suite needs Matplotlib.

```sh
envdir=$(mktemp -d)
python3 -m venv "$envdir/venv"
. "$envdir/venv/bin/activate"
python3 -m pip install -r projects/materials-analysis/requirements.txt
```

Copy the data and code. Apply the [row-order fault](../../projects/materials-analysis/evidence/row-order.patch). Verify the [test name](../../projects/materials-analysis/solution/tests/test_analysis.py) in the output.

```sh
p=projects/materials-analysis
b=$(mktemp -d)
cp -R "$p/measurements.py" "$p/data" "$p/solution" "$b/"
patch -d "$b" -p0 < "$p/evidence/row-order.patch"
cp "$b/solution/analysis.py" "$b/before.py"
report_tests() {
    (cd "$b" && python3 -B -m unittest discover -s solution/tests -v "$@")
}
report_tests -k test_position_matching
echo "$?"
```

**Observed failure** — `AssertionError: -20.0 != -30`. One test, exit 1.

### 2. Trace the wrong value

Inspect the intermediate values before changing [match()](../../projects/materials-analysis/solution/analysis.py). Read the three output columns as position (mm), after (MPa) and delta (MPa).

```sh
show_pairs() {
    (cd "$b" && python3 -B - <<'PY'
from pathlib import Path
from measurements import load
from solution.analysis import match
records = load(Path("data/synthetic_stress.csv"))
print(list(records["after"]))
for row in match(records):
    print(row.position, row.after.stress if row.after else None, row.delta)
PY
    )
}
show_pairs
```

**Observed order** — `[8.0, 0.0, 6.0, 10.0, 2.0, 4.0]`. Compare these two rows.

| Position | Faulty after | Faulty delta | Expected after | Expected delta |
|---|---|---|---|---|
| 2 mm | 112 MPa at 0 mm | −20 MPa | 102 MPa | −30 MPa |
| 4 mm | 93 MPa at 6 mm | −22 MPa | Missing | None |

**Diagnosis.** Սխալ տարբերակում `zip(positions, after.values())` կանչը զուգակցում է երկու շարքի նույն հերթական համարն ունեցող տարրերը։ Դիրքերը դասավորված են աճման կարգով։ [Տվյալները կարդացող ծրագիրը](../../projects/materials-analysis/measurements.py) վերջնական արժեքները բառարանում ավելացրել է ֆայլի հերթականությամբ։ Երկրորդ դիրքը 2 mm է։ Երկրորդ վերջնական չափումը 112 MPa է և պատկանում է 0 mm դիրքին։ Հանումը ճիշտ է՝ 112 − 132 = −20։ Սխալն առաջացել է չափումն ընտրելիս։ [Source register · TEST-03, TEST-05](../../SOURCES.md)

### 3. Repair the lookup

Keep the original CSV order. Restore `after.get(x)` and compare the diff. Rerun the same test and inspect the pairs before the full suite.

```sh
patch -R -d "$b" -p0 < "$p/evidence/row-order.patch"
diff -u "$b/before.py" "$b/solution/analysis.py"
report_tests -k test_position_matching
echo "$?"
show_pairs
report_tests
```

**Observed result** — One targeted pass, exit 0. All seven report tests passed. Rows at 2 mm and 4 mm now read `2.0 102.0 -30.0` and `4.0 None None`.

`after.get(2)` կանչով ստանում ենք 102 MPa։ Հետևաբար տարբերությունը 102 − 132 = −30 MPa է։ 4 mm դիրքի վերջնական չափումը բացակայում է։ Այստեղ `None` նշանակում է, որ արժեք չկա։ Այդ դիրքի 115 MPa սկզբնական արժեքը մնում է [արդյունքների աղյուսակում](../../projects/materials-analysis/report/comparison.csv)։ [Project B evidence](../../projects/materials-analysis/evidence/verification.md)

## 2. Evaluate the AI report

Use one point per item. Require all four before accepting a fix. Record an unavailable run as `not run`.

| # | Evidence to request | Recovery if missing |
|---|---|---|
| 1 | Exact input and independent expectation | Read the requirement or calculate from source rows. |
| 2 | Named failing test and first mismatch | For `Ran 0 tests`, check `-k`, the test path and spelling. |
| 3 | A cause linked to a changed line | Reject a sorted input file or a relaxed assertion. Review the diff. |
| 4 | Same test passing, suite count and fresh output | For an import error, check the working directory and environment. Repeat the run. |

**Score the illustrative response.** The first AI response earns 0/4. Այն հայտնում է միայն երկրորդ առաջադրանքի վիճակը։ Վերանայված prompt-ը պահանջում է վերարտադրել սխալը և գտնել դրա պատճառը։ Ուղղումը գնահատեք, երբ տեսել եք նաև փոփոխված տողը և նոր գործարկման արդյունքը։

### Best practices

1. **Record the first difference.** Եթե ձախողման պատճառը սխալ ուղին է, ուղղեք ուղին և կրկնեք փորձը։ Այդպիսի ձախողումը տվյալների սխալ չի ապացուցում։
2. **Keep the expected result independent.** Եթե նույն ֆունկցիայով հաշվում եք և՛ ակնկալվող, և՛ իրական արժեքը, նույն սխալը կարող է կրկնվել երկու հաշվարկում էլ։
3. **Change one rule at a time.** Թեստի մուտքն ու ակնկալվող արժեքը պահեք անփոփոխ։ Արդյունքի փոփոխությունը համեմատեք կոդի փոփոխված տողի հետ։

## Practice

1. [06-G · Strengthen a tracker test](../../exercises/06-G.md)
2. [06-I · Distinguish zero from missing](../../exercises/06-I.md)
3. [06-Q · Quiz](../../exercises/06-Q.md)

[Illustrated notes](../../handbooks/assets/06-reading.md) · [Position matching](../../handbooks/assets/06-transfer.md) · [Input checks](../../handbooks/assets/06-evidence.md) · [One-page summary](summary.md) · [Roadmap](../../ROADMAP.md)
