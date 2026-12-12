# Module 04 · Working with a coding agent

**Prerequisite** — [Module 03 and its brief](../03-project-brief/brief.md), Python 3.12, a POSIX shell, `mktemp`, `diff` and `patch`.  
**Study time** — 100 minutes. Lesson and illustrated notes 50, guided exercise 20, independent exercise 20, quiz 5, summary 5.  
**Prompting skill** — Specify what the agent can change, what it must preserve and which observations would prove the result.

## Learning objectives

- Inspect the repository and its instructions before delegating a change.
- Build a small runnable tracker from an empty directory with one prompt.
- Review a focused diff and repeat a failing check after the fix.
- Divide independent tasks among agents and reconcile their evidence.

## 1. Inspect → implement → review → verify

Անին ուզում է, որ ծրագիրն ընդունի նաև `DONE` գրառումը։ Արամը շտապում է փոխել տվյալների բազայի թույլատրելի արժեքները։ Նախ պետք է պարզել՝ ո՞ր պահին է ծրագիրը մերժում այդ բառը։ Եթե մուտքն արդեն մերժվել է հրամանը կարդալիս, պահված տվյալների կառուցվածքը փոխելը խնդիրը չի լուծի։

**Coding agent**-ը ծրագրային ֆայլեր կարդացող և թույլատրված գործիքներով աշխատող օգնական է։ **Repository**-ն նախագծի ֆայլերի ու դրանց տարբերակների պահոցն է։ **Repository context**-ը տվյալ խնդիրը հասկանալու համար անհրաժեշտ տեղեկությունն է՝ կիրառելի հրահանգները, գործարկման եղանակը, կոդը և թեստերը։

| Step | Ask the agent for | Check before moving on |
|---|---|---|
| Inspect | Files read, existing behavior, smallest reproducible input | Does the cited file actually control this behavior? |
| Implement | One scoped change and a test | Did the new test expose the old behavior first? |
| Review | Changed paths and a diff | Can you connect every edit to a requirement? |
| Verify | Commands, exit codes, observed data and test count | Can you reproduce the same result independently? |

**Instructions and permissions.** `AGENTS.md`-ը նախագծում աշխատելու հրահանգների ֆայլ է։ Տեղային Codex-ը հրահանգները հավաքում է նախագծի արմատից մինչև ընթացիկ պանակը։ Եթե ծրագրին չի հաջողվում գտնել արմատը, այն ստուգում է միայն ընթացիկ պանակը։ Նույն պանակում `AGENTS.override.md`-ն առաջնություն ունի։ Հրահանգում գրված «գործարկիր թեստերը» արտահայտությունն ինքնին գործարկման թույլտվություն չի տալիս։ Ստուգեք՝ տվյալ միջավայրում ի՞նչ կարելի է կարդալ, խմբագրել և գործարկել։ [Source register · AI-02, AI-05](../../SOURCES.md)

**Diff**-ը ցույց է տալիս երկու տարբերակների միջև փոխված տողերը։ **Patch**-ը փոփոխություններ պարունակող ֆայլ է, որը կարող եք կիրառել սկզբնական տարբերակի վրա։

**Inspection prompt** · Run in the reviewed `scaffold/` folder after Example 1.

```text
Inspect this repository without editing it. Name the applicable instructions,
the command entry point and the test that protects a sibling task.
Report what you read, what you ran and what is still unknown.
```

## Worked example 1 · One prompt, one empty folder

**Scaffold**-ը նախագծի սկզբնական աշխատող կառուցվածքն է։ Այս փորձի համար ընտրել ենք Project A-ի մի մասը՝ ստեղծել առաջադրանք, տեսնել ցուցակը և փոխել կարգավիճակը։ Ամբողջական tracker-ի վերանշանակումն ու թիմային հաշվետվությունը կգտնեք Project A-ում։

**Predict first.** Ani owns tasks 1 and 2. If the command updates by owner instead of ID, which unexpected row will change after `status 2 done`?

**Prediction check.** Առաջին առաջադրանքը նույնպես կնշվի ավարտված։ Ուստի պահանջում ենք երկու տողն էլ կարդացող թեստ։

**Vague prompt**

```text
Build a tracker for me and my teammate.
```

**Illustrative flawed AI response**

> I built a script with a Python list. You can add and finish tasks during a session.

Ծրագիրը փակելուց հետո Արամը պետք է գտնի Անիի ավելացրած առաջադրանքը։ Այդ պահանջը ստուգելու համար տվյալը գրեք մեկ գործարկմամբ և կարդացեք հաջորդով։

**Full build prompt · recorded assignment**

Ստորև մեկ agent-ին տրված ամբողջ առաջադրանքն է՝ ընթեռնելիության համար տողերի բաժանված։ Եթե փորձը կրկնում եք, նախ ստեղծեք նոր դատարկ պանակ և փոխարինեք բացարձակ ուղին ձեր պանակի ուղիով։

```text
Build the first working slice of a two-person tracker from an empty folder.
Work only in /workspace/Learn2Prompt/modules/04-coding-agent/scaffold.
Inspect it first. Create exactly tracker.py, tests/test_tracker.py, README.md,
AGENTS.md and .gitignore. Use Python 3.12 standard library, argparse and a
persistent local SQLite file. Support python3 tracker.py --db PATH add TITLE
--owner Ani, list, and status ID STATE. Owners are Ani and Aram. Start tasks
in todo. Allow only lowercase todo, doing and done. List a tab-separated header
ID, Owner, Status, Title and rows in ID order. Reject blank titles, invalid owners,
unknown IDs and invalid states with a nonzero exit. Preserve other tasks when
updating one. Use SQL parameters. Include CLI tests in separate processes with
temporary data, including two tasks for the same owner. Write English setup,
examples and instructions for future coding agents. Ignore local databases
and Python caches. Run python3 -B -m unittest discover -s tests -v and a
two-task smoke check. Report the files, commands, counts and evidence.
Leave no database or cache in the folder. Do not use the network, read other
project files, create Git metadata or delegate.
```

**Resulting file tree**

```text
scaffold/
├── .gitignore
├── AGENTS.md
├── README.md
├── tracker.py
└── tests/
    └── test_tracker.py
```

**Inspect the generated files.** Այս պանակում առաջին անգամ ստեղծված `AGENTS.md`-ը նախատեսված է հետագա աշխատանքների համար։ Դրա մեջ նշված թեստի հրամանը համեմատեք README-ի հետ։ `tracker.py`-ում գտեք հետևյալ հատվածը։ Հարցականների փոխարեն SQLite-ը ստանում է երկու առանձին արժեք՝ նոր կարգավիճակն ու ID-ն։ [Agent instructions](scaffold/AGENTS.md) · [README](scaffold/README.md) · [Implementation](scaffold/tracker.py) · [Tests](scaffold/tests/test_tracker.py)

```python
result = db.execute(
    "UPDATE tasks SET status = ? WHERE id = ?", (args.state, args.id)
)
```

**Verify from the course root**

```sh
app=modules/04-coding-agent/scaffold
python3 -B -m unittest discover -s "$app/tests" -v
db="$(mktemp -d)/tasks.sqlite3"
python3 "$app/tracker.py" --db "$db" add "Draft" --owner Ani
python3 "$app/tracker.py" --db "$db" add "Review" --owner Ani
python3 "$app/tracker.py" --db "$db" status 2 done
python3 "$app/tracker.py" --db "$db" list
```

**Observed result** — Seven tests passed in the reviewed copy. The last command returned these rows.

```text
ID	Owner	Status	Title
1	Ani	todo	Draft
2	Ani	done	Review
```

Եթե ցուցակը դատարկ է, համեմատեք բոլոր կանչերի `--db` ուղիները։ Այս սկզբնական տարբերակը կարող է բացել ընթացիկ պանակի `tracker.sqlite3` ֆայլը, երբ ուղին բացակայում է։ Երկու մասնակիցների համար միշտ նշեք նույն ուղին։ Պատրաստի ֆայլերը նոր պանակ պատճենելիս ձեր փորձը նշեք որպես `offline replay`։

### What six passing tests missed

**Predict first.** The first build printed `Added task 1` for `--db :memory:`. What would a separate `list` process find?

**Observed failure.** Սկզբնական վեց թեստերն անցան։ Սակայն `:memory:` արժեքով հաջորդ գործարկումը տպեց միայն սյունակների անունները։ Տվյալն անհետացավ առաջին գործարկման ավարտին։ Նույնը տեղի ունեցավ դատարկ ուղիով։ Ստուգողն առաջարկեց փորձել երկու դեպքն էլ։

**Replay the original and the reviewed copy.** Run each block separately from the course root.

```sh
lab=modules/04-coding-agent
first=$(mktemp -d)
cp -R "$lab/scaffold/." "$first/"
patch -R -d "$first" -p0 < "$lab/scaffold-review.patch"
python3 "$first/tracker.py" --db :memory: add Draft --owner Ani
python3 "$first/tracker.py" --db :memory: list
```

```sh
python3 "$lab/scaffold/tracker.py" --db :memory: add Draft --owner Ani
```

**Review result** — The last command exits with code 2 and reports `choose a persistent SQLite file`. Յոթերորդ թեստը ստուգում է `:memory:` արժեքը, դատարկ տողը և միայն բացատներով տողը։ Սկզբնական ծրագրով երեք ստուգումներն էլ ձախողվեցին։ Ուղու ստուգումն ավելացնելուց հետո բոլոր յոթ թեստերն անցան։ [Post-generation changes](scaffold-review.patch)

## Worked example 2 · Change one behavior in an existing repository

Այժմ աշխատեք Project A-ի ամբողջական տարբերակի ժամանակավոր պատճենով։ Նրա `status` հրամանը փոքրատառ է պահանջում։ Թիմը ցանկանում է ընդունել նաև մեծատառ և խառը գրությունը։ **Regression test**-ը թեստ է, որը հետագա փոփոխության ժամանակ կհայտնաբերի արդեն ուղղված սխալի վերադարձը։

**Predict first.** Should `DoNe` be stored as `DoNe` or `done`? Should `closed` become valid?

**Acceptance rule** — Store `done`. Reject `closed`. Keep the existing three stored states.

**Focused prompt · recorded assignment**

```text
Work only in /tmp/l2p04-status, a disposable copy of the complete tracker.
Inspect tracker.py and tests/test_tracker.py. Accept DONE and DoNe wherever
the status command accepts done. Apply the same case rule to todo and doing.
Store the canonical lowercase status. Preserve owner validation, the database
schema and invalid-state rejection. Edit only tests/test_tracker.py and
tracker.py. First add one CLI test named test_status_ignores_case to the
existing test class. Assert the persisted status after each mixed-case update.
Run it against the original implementation and report the failure. Then make
a one-line parser change using type=str.lower. Run the test and the complete
suite with python3 -B -m unittest discover -s tests -v. Report commands,
exit codes and the change. Use no network or Git actions. Do not delegate.
```

**Replay the change.** Use one shell at the course root. Run each block separately. If an expected failure stops the shell, restart without `set -e` and use a fresh copy.

1. **Inspect the baseline.** Պատճենում սկզբում պետք է անցնեն 8 թեստերը։ Համեմատության համար սկզբնական ֆայլը կգտնեք Project A-ում։

   ```sh
   src=projects/assignment-tracker/solution
   lab=modules/04-coding-agent
   work=$(mktemp -d)
   cp -R "$src/." "$work/"
   echo "$work"
   python3 -B -m unittest discover -s "$work/tests" -v
   ```

2. **Choose one route.** For a live run, replace the path in the focused prompt with the path from step 1. Ask the agent to do the work. Inspect its failure report and skip both `patch` commands. For an offline replay, apply the [test patch](status-test.patch) first.

   ```sh
   patch -d "$work" -p0 < "$lab/status-test.patch"
   python3 -B -m unittest discover -s "$work/tests" -k test_status_ignores_case -v
   ```

   **Offline failure** — One test, four failing subtests for `DONE`, `ToDo`, `DoInG` and `DoNe`. The CLI exits with code 2 each time. The test runner exits with code 1.

3. **Review the proposed fix.** `argparse`-ը Python-ի հրամանային մուտքը մշակող գրադարանն է։ `type=str.lower`-ը փոքրատառերի է վերածում մուտքը նախքան `choices`-ի ստուգումը։ Առկա երեք արժեքները շարունակում են որոշել ընդունելի կարգավիճակները։ [Python documentation · choices](https://docs.python.org/3.12/library/argparse.html#choices) · [Fix patch](status-fix.patch)

   ```diff
   -    status.add_argument("status", choices=STATUSES)
   +    status.add_argument("status", type=str.lower, choices=STATUSES)
   ```

   **Offline only.** Apply the fix once.

   ```sh
   patch -d "$work" -p0 < "$lab/status-fix.patch"
   ```

4. **Verify either route.** Ստուգեք թե՛ թեստի, թե՛ ծրագրի փոփոխությունը։ Տարբերություն գտնելիս GNU `diff -u`-ն վերադարձնում է 1։ Այստեղ ակնկալում ենք երկու փոփոխություն՝ նոր թեստն ու մուտքի մեկ կանոնը։ [Source register · CLI-02](../../SOURCES.md)

   ```sh
   diff -u "$src/tests/test_tracker.py" "$work/tests/test_tracker.py"
   diff -u "$src/tracker.py" "$work/tracker.py"
   python3 -B -m unittest discover -s "$work/tests" -k test_status_ignores_case -v
   python3 -B -m unittest discover -s "$work/tests" -v
   ```

**Observed result** — One targeted pass, then nine passing tests. Եթե տեսնում եք `Ran 0 tests`, համոզվեք, որ ստուգում եք պատճենի `tests` պանակը և նոր թեստի ճիշտ անունը։ Եթե նույն թեստը անցել է նաև սկզբնական կոդով, նորից ստուգեք՝ թեստը կարդո՞ւմ է պահված արժեքը։

## 2. Delegate independent work

**Subagent**-ը հիմնական agent-ից սահմանված ենթախնդիր ստացող օգնական է։ Եթե միաժամանակ մեկը նոր թեստ է գրում, իսկ մյուսը փոխում է նույն ծրագրի վարքագիծը, կարելի է կորցնել սկզբնական ձախողման ապացույցը։ Փոխարենը մեկին հանձնեք փորձը ժամանակավոր պատճենում։ Մյուսը կարող է զուգահեռ կարդալ սկզբնական ֆայլերն ու գտնել այն վարքագիծը, որը փոփոխությունը պետք է պահպանի։ [Source register · AI-06](../../SOURCES.md)

**Copy-ready delegation prompt**

```text
Copy projects/assignment-tracker/solution to a fresh temporary directory.
Work in that copy. Accept all letter cases for todo, doing and done on
status. Store lowercase. Keep owner validation and other states unchanged.
Delegate two independent read-only tasks in parallel.
One reviewer reads tracker.py and lists status and owner constraints.
A second reviewer reads tests/test_tracker.py and identifies coverage gaps.
Both return file paths and evidence without edits. Wait for both reports.
Edit only tests/test_tracker.py and tracker.py in the copy. Demonstrate
the new test failing, then implement the fix. Review both diffs. Run the
complete suite and try an invalid owner. Report commands and results.
```

## 3. Reconcile the two reports

**Check the handoff.** Եթե առաջին ստուգողը պնդում է, որ `DONE`-ը մերժվում է, խնդրեք ցույց տալ համապատասխան կանոնը։ Երկրորդ ստուգողի նշած թեստը բացեք ու պարզեք՝ այն արդեն փորձո՞ւմ է այդ մուտքը։ Հետո համեմատեք երկու եզրակացությունները գործարկման արդյունքի հետ։

**Illustrative AI reports** · Original Project A files

| Reviewer | Finding | Evidence to inspect |
|---|---|---|
| Implementation | The parser checks three lowercase choices. The owner must match a known name. | `tracker.py` · `parse_args()`, `STATUSES`, `OWNERS` |
| Tests | The suite rejects `closed` and protects a second task. It has no case for `DoNe`. | `tests/test_tracker.py` · `test_invalid_updates_leave_original_task_intact`, `test_status_changes_only_selected_task` |

**Predict first.** If the new status test passes, could the program also accept `ani` as an owner by mistake?

**Independent check.** Use the fixed `$work` copy from Example 2. Run the rejected input separately. Keep the same shell for all three blocks.

```sh
db="$(mktemp -d)/check.sqlite3"
python3 "$work/tracker.py" --db "$db" add Draft --owner Ani
python3 "$work/tracker.py" --db "$db" status 1 DoNe
```

```sh
python3 "$work/tracker.py" --db "$db" add Extra --owner ani
```

```sh
echo "$?"
python3 "$work/tracker.py" --db "$db" list
```

**Expected result** — Exit code 2. One row, `1 / Ani / done / Draft`.

**Decision.** Նոր թեստը ստուգում է կարգավիճակի գրությունը։ Անվան կանոնը կարող է փոխվել նույնիսկ այն դեպքում, երբ բոլոր ինը թեստերն անցել են։ Եթե ցուցակում հայտնվեց երկրորդ տողը, բացեք `add` հրամանի փոփոխությունը։ Նման սխալի փորձը կգտնեք «Spot an unrelated edit in a diff» բաժնում։

## Practice

1. [04-G · Reproduce the first working tracker](../../exercises/04-G.md)
2. [04-I · Change one input rule](../../exercises/04-I.md)
3. [04-Q · Quiz](../../exercises/04-Q.md)

[One-page summary](summary.md) · [Roadmap](../../ROADMAP.md)
