# Module 09 · Capstone

**Prerequisite** — [Module 08](../08-shipping/README.md). Use Python 3.12 with SQLite and `venv`, a POSIX shell, `mktemp`, GNU `diff` and `patch`. Project B needs its [pinned packages](../../projects/materials-analysis/requirements.txt).\
**Study time** — 150 minutes. Lesson and illustrated notes 35, guided replay 25, independent capstone 80, quiz 5, summary 5.\
**Prompting skill** — Ask for a decision, the observation that supports it and a check that could overturn it.

## Learning objectives

- Turn a rough idea into acceptance criteria and a runnable handoff.
- Compare a weak and a revised review prompt on the same case.
- Find a wrong update even when all existing tests pass.
- Extend a synthetic analysis and justify its limits with independent evidence.

## 1. Decide what would change your mind

Անին ու Արամը նույն անունով երկու առաջադրանք ունեն։ Արամն ավարտում է առաջինը։ Ծրագիրը հայտնում է, որ երկու առաջադրանքից մեկն ավարտված է։ Անին հաջորդ օրը բացում է ցուցակը։ Կարո՞ղ է այնտեղ ավարտված լինել երկրորդը։

**Predict first.** Write two different lists of task IDs and states that give the same count of completed tasks.

**Check.** `1 done, 2 todo` և `1 todo, 2 done` ցուցակներում ավարտված է մեկական առաջադրանք։ Ընդհանուր թիվը չի ցույց տալիս, թե որ աշխատանքն է մնացել Անիին։

**Acceptance criterion**-ը դիտարկելի պայման է, որով որոշում ենք՝ պահանջը կատարվե՞լ է։ **Evidence**-ը տվյալ որոշումը ստուգելու համար պահպանված նյութն է։ Օրինակ՝ Արամի կատարած հրամանն ու հաջորդ գործարկմամբ կարդացած երկու տողերը։ **Handoff**-ի ժամանակ թիմակիցը ստանում է ծրագիրը, տվյալները և ստուգման քայլերը։

1. **State the decision.** Write the smallest claim you are about to accept.
2. **Predict the result.** Name the starting files, input and expected values.
3. **Try to disprove it.** Choose a case where a plausible mistake gives a different result.
4. **Record the observation.** Keep the command, exit code, output and any mismatch.
5. **Decide and replay.** Release, revise or hold. Repeat the check from the files you plan to share.

NASA-ի հարցը վերաբերում է պահանջի ստուգելիությանը։ OpenAI-ի ուղեցույցն առաջարկում է արդյունքները համեմատել նախապես ընտրված չափանիշների հետ։ Երկուսն այստեղ կապում ենք նույն դեպքով։ [Source register · REQ-01, AI-04](../../SOURCES.md)

## Worked example 1 · Follow a tracker from idea to handoff

**Rough idea** — “Help two people finish the right assignment.”

**Inputs** — [Project A](../../projects/assignment-tracker/README.md), two fictional tasks called `Review notes`, one local database. Ani creates IDs 1 and 2. Aram takes ID 1 and finishes it.

**Vague prompt**

```text
Check the tracker. Can I hand it over?
```

**Illustrative flawed AI response · reconstructed**

> All eight tests passed. Team shows one done out of two. Ship it.

**Predict first.** A faulty update selects the newest task with the requested title. Which ID will end up marked done? Would the reported team total change?

**Revised prompt · reconstructed**

```text
Use a fresh database and the two editions in the supplied Project A copy.
In starter, add "Review notes" twice for Ani. In solution, start ID 1,
assign it to Aram and mark it done. Check both IDs after each change.
Read progress by owner and Team. Try status 1 closed. Read back in starter.
Give observed rows, exit codes and a release decision. Hold if any check
fails or was not run. Do not edit the files.
```

**Run from the course root**

```sh
python3 -B capstone/check_handoff.py projects/assignment-tracker
```

**Observed on the reference** — ID 1, Aram, `done`. ID 2, Ani, `todo`. Seven checks passed. The invalid command exited 2. The checker exited 0.

| Evidence from the same case | Faulty copy | Reference |
|---|---|---|
| Existing tests and team count | 8 pass, 1 done | 8 pass, 1 done |
| ID marked done | 2 · Ani | 1 · Aram |
| Decision with the revised checks | Hold | Accept for local use |

Թույլ ստուգումը երկու տարբերակն էլ կընդուներ։ Վերանայված ստուգումը բացահայտեց սխալ տարբերակը։ Աղյուսակում համեմատել ենք ծրագրի իրական գործարկումները։ Prompt-ները վերակազմված ուսումնական օրինակներ են։ Մոդելի պատասխանների հաճախականությունը չենք չափել։

**Inspect the submission.** Follow the [worked capstone](../../capstone/worked.md) from brief to diff, failing check, repair and clean handoff. Use the [guided exercise](../../exercises/09-G.md) to replay the failure in a disposable copy.

## Worked example 2 · Plan an independent analysis

**Question** — Does the sign of the mean change depend on one position in the synthetic plate?

**Sensitivity analysis**-ը ցույց է տալիս, թե ինչպես է փոխվում արդյունքը, երբ փոխում ենք հաշվարկի մեկ պայման։ Այստեղ ամեն անգամ դուրս ենք թողնում մեկ ամբողջական զույգ ու նորից հաշվում մնացած տարբերությունների միջինը։ Այս եղանակը կոչվում է **leave-one-out**։ Յուրաքանչյուր հաշվարկ սկսվում է նույն ամբողջական խմբից։

**Inputs** — [Synthetic CSV](../../projects/materials-analysis/data/synthetic_stress.csv) and [matching code](../../projects/materials-analysis/solution/analysis.py). Position is in mm. Stress is in MPa. Use `after − before` at the same numeric position.

**Predict first.** At 6 mm, stress rises from 88 to 93 MPa. If the full mean is negative, will omitting this pair make the mean more negative? Should the missing 4 mm pair enter the denominator?

**Check without reading the report.** Run from the course root.

```sh
(
  cd projects/materials-analysis || exit 1
  python3 -B - <<'PY'
from pathlib import Path
from measurements import load
from solution.analysis import match
pairs = match(load(Path("data/synthetic_stress.csv")))
for omitted in (None, 6):
    values = [p.delta for p in pairs
              if p.delta is not None and p.position != omitted]
    print(omitted, len(values), sum(values), sum(values) / len(values))
PY
)
```

**Observed** — Columns are omitted position (mm), count, sum (MPa) and mean (MPa). `None` keeps all complete pairs.

```text
None 5 -83.0 -16.6
6 4 -88.0 -22.0
```

**Independent check.** 6 mm դիրքի տարբերությունը 93 − 88 = +5 MPa է։ Այն հանելուց հետո մյուս չորս տարբերությունների գումարը −36 − 30 − 14 − 8 = −88 MPa է։ Միջինը −88 / 4 = −22 MPa է։ 4 mm դիրքի վերջնական արժեքը բացակայում է։ Այդ դիրքը սկզբից էլ հաշվարկի մեջ չէր մտել։

**Planning prompt · reconstructed**

```text
Plan a new sensitivity CSV for this synthetic Project B copy. Read the
data dictionary and existing match function. Identify the unit of omission,
the denominator, the zero case and an example I can calculate by hand.
Separate evidence from the current report from proposed new tests.
Do not edit any files. State what these synthetic values cannot establish.
```

**Mistake and recovery.** Եթե հինգ տարբերության գումարը բաժանեք վեցի, կհաշվեք նաև բացակայող արժեքը։ Նախ գրեք յուրաքանչյուր տարբերությունն իր դիրքի կողքին։ Հաշվեք թվով լրացված վանդակները։ Զրոն նույնպես թիվ է։ Համեմատեք ձեր ցուցակը [համադրված աղյուսակի](../../projects/materials-analysis/report/comparison.csv) հետ։

<div style="break-before: page"></div>

## 2. Evaluate the handoff

**Computational reproducibility**-ն նույն մուտքով, մեթոդով, կոդով և նկարագրված պայմաններում համադրելի արդյունք ստանալու հնարավորությունն է։ Կրկնվող սխալը նույնպես կարող է նույն թիվը տալ։ Երկրորդ գործարկումն ու ձեռքով ստուգումը տարբեր հարցերի են պատասխանում։ [Source register · CAP-01–CAP-03, TEST-01](../../SOURCES.md)

| Before accepting | Keep | Hold if |
|---|---|---|
| Prompt revision | Same input, two checks, one decision per version | The agent changed the case. |
| Computation | Raw rows, formula, units and an independent result | Expected values come from the same function. |
| Handoff | Fresh run, file list, tests and remaining limits | A file is missing or a result is unexplained. |

### Decide whether the evidence is sufficient

**Case · Synthetic data.** A teammate sends two matching CSV files. Both show a 5.40 MPa shift when 6 mm is omitted. The signed means are missing.

**Predict first.** If the teammate computed `before − after`, would a check of the absolute shift expose the mistake?

**Check.** Նշանները փոխելիս նույն հեռավորությունը կստանաք։ Ճիշտ հաշվարկով միջինը −16.60 MPa է։ Հակառակ հերթականությամբ այն +16.60 MPa է։ Երկու դեպքում էլ 6 mm դիրքը հանելիս միջինը սկզբնականից շեղվում է 5.40 MPa-ով։ Ստուգեք նաև այդ դիրքի առանձին տարբերությունը՝ 93 − 88 = +5 MPa։ [Run both sign conventions](../../handbooks/assets/09-evidence.md)

**Release review prompt · reconstructed**

```text
Review the attached synthetic report for a teammate. Check the direction
of subtraction at 6 mm from the raw rows. State the signed mean with and
without that position. Separately report the absolute shift. For each
value name the evidence, the check and the result. Hold the release if
the sign, units, denominator or reproducibility evidence is missing.
```

**Decision record · Sample**

| Claim | Evidence to retain | Decision |
|---|---|---|
| Task 1 was completed by Aram. | List read back after reopening the same file. Check ID 2 as well. | Accept only if 1 is done and 2 is still todo. |
| The reported change has the right sign. | Match 6 mm in the raw rows. Compare +5 MPa to the table. | Hold if only the absolute shift is supplied. |
| A teammate can rerun the analysis. | Record both commands and compare the two new CSVs with the originals. | State who performed the replay. |

Միայնակ կատարված կրկնափորձը ցույց է տալիս, թե ինչ ստացաք ձեր միջավայրում։ Եթե թիմակիցը չի գործարկել ծրագիրը, այդ արդյունքը նրա անունից մի ներկայացրեք։

## Practice

1. [09-G · Replay Project A](../../exercises/09-G.md)
2. [09-I · Complete Project B](../../exercises/09-I.md) · [Brief](../../capstone/independent.md) · [Milestones](../../capstone/milestones.md) · [Rubric](../../capstone/rubric.md)
3. [09-Q · Quiz](../../exercises/09-Q.md)

[One-page summary](summary.md) · [Capstone index](../../capstone/README.md) · [Roadmap](../../ROADMAP.md)
