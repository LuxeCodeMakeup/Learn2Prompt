# Worked submission · Project A

**Rough idea** — “I want to see what my teammate finished.”

**Scope** — Two fictional users on one computer. Synthetic tasks. Reconstructed teaching prompts and a deliberately faulty patch. The commands, test counts and observations below come from local runs on 2026-12-13.

## 1. Project brief

Անին ու Արամը հերթով աշխատում են նույն համակարգչով։ Երկու տարբեր գրառումների վերնագրերն են `Review notes`։ Արամը ստանձնում է առաջին աշխատանքը։ Հաջորդ անգամ Անին պետք է հստակ տեսնի, որ երկրորդն իրենն է և դեռ անելիք է։

**Decision** — Use a Python command-line interface (CLI) and one local SQLite file. Pass its absolute path with `--db` on every call. Use the numeric ID to identify a task. Treat `owner` as the responsible person. Anyone with write access can edit either person’s records.

| ID | Requirement from the brief | Check with duplicate titles |
|---|---|---|
| R1 | Persist new tasks. | Add twice in starter. Read IDs 1 and 2 as Ani, `todo` in solution. |
| R2 | Update one ID. | Start ID 1. Reassign it to Aram. It stays `doing`. ID 2 stays unchanged. |
| R3 | Show the work remaining. | Finish ID 1. Read both complete rows in a new process. |
| R4 | Count progress. | Ani has one `todo`. Aram has one `done`. Team has two tasks. |
| R5 | Reject an invalid state. | `closed` exits 2. Starter reads back the same two rows. |

[Original brief](../modules/03-project-brief/brief.md) · [Project overview](../projects/assignment-tracker/README.md) · [Full starter and solution prompt trail](../projects/assignment-tracker/prompt-trace.md)

## 2. Prompts and decisions

**Planning prompt · reconstructed**

```text
Ani and Aram share one computer. They need to know which of two identically
named tasks is still open. Turn this into a small local project brief.
List the commands, persistent fields, allowed users and states, and one
acceptance check per requirement. Explain what a name cannot prove.
Keep remote access outside the first version.
```

**Decision** — Keep a stable ID. Աշխատանքի վերնագիրը կարող է կրկնվել, իսկ պատասխանատուն կարող է փոխվել։ Երկու դեպքում էլ նույնացուցիչը մնում է նույնը։

**Build prompt · reconstructed**

```text
Build a two-person tracker in a new folder. Use Python 3.12, argparse and
sqlite3. Supply starter/tracker.py and solution/tracker.py. Give each
edition a README.md and tests/test_tracker.py with temporary CLI tests.
Require --db PATH to a persistent SQLite file. Share the same tasks table
across editions. Each row has an integer primary key id, title, owner and
status. Support add TITLE --owner NAME and list in both editions. Require
a nonblank title and owner Ani or Aram. Start in todo. List the ID, owner,
status and title in ID order. In solution add assign ID NAME, status ID STATE
and progress. Accept todo, doing and done. Use SQL parameters. Preserve
all other rows. Reject invalid changes with nonzero exits. Report counts
for Ani, Aram and Team including zeros. Test storage across processes,
invalid inputs, status, reassignment, sibling rows and team progress.
Return setup and test commands, results and limits. Use only synthetic data.
```

**Decision** — Reuse the working [starter](../projects/assignment-tracker/starter/tracker.py) and [complete tracker](../projects/assignment-tracker/solution/tracker.py). `starter`-ով ավելացված գրառումները պետք է տեսանելի լինեն `solution`-ում։ Այդ պատճառով ընդունման փորձը սկսվում է մեկ տարբերակով ու ավարտվում մյուսով։

**Review prompt · reconstructed**

```text
Work on a temporary copy only. First run both existing suites. Add a separate
check_handoff.py that takes the project directory and uses a fresh database.
Exercise R1 through R5 above via the public CLIs. Check both rows after
each change. Compare Team alone and then all three progress rows.
Try an update that selects the newest task with the requested title.
Show its diff, the old suite outcome and the new check outcome. Restore
the ID predicate. Rerun on fresh data. Report actual output and limits.
```

**Decision** — Keep [the acceptance check](check_handoff.py) separate from the eight [solution tests](../projects/assignment-tracker/solution/tests/test_tracker.py). Այդպես նույն թեստաշարը կարող ենք գործարկել թե՛ սխալ, թե՛ ուղղված պատճենով և առանձին տեսնել նոր ստուգման արդյունքը։

## 3. First run

Use one POSIX shell at the Learn2Prompt root. Run each block separately. Two commands in step 4 intentionally return 1. Use an interactive shell without `set -e`.

```sh
lab=$(mktemp -d)
cp -R projects/assignment-tracker "$lab/app"
cp capstone/check_handoff.py "$lab/"
python3 --version
python3 -c "import sqlite3; print(sqlite3.sqlite_version)"
python3 -B -m unittest discover -s "$lab/app/starter/tests" -v
python3 -B -m unittest discover -s "$lab/app/solution/tests" -v
python3 -B "$lab/check_handoff.py" "$lab/app"
```

**Observed** — Linux, Python 3.12.14, SQLite 3.53.1. Starter 4 passed. Solution 8 passed. All seven acceptance checks passed. Each invocation of the checker creates its own temporary database.

## 4. Compare a faulty update with the original

**Predict first.** The [illustrative patch](duplicate-title.patch) takes the highest ID among tasks with the same title. Which of R1–R5 will still pass? Apply it only to the copy.

```sh
patch -d "$lab/app/solution" -p0 < capstone/duplicate-title.patch
diff -u projects/assignment-tracker/solution/tracker.py "$lab/app/solution/tracker.py"
printf 'Diff exit = %s\n' "$?"
python3 -B -m unittest discover -s "$lab/app/solution/tests" -v
python3 -B "$lab/check_handoff.py" "$lab/app"
printf 'Check exit = %s\n' "$?"
```

**SQL diff · selected expressions from the Python strings**

```diff
-UPDATE tasks SET status = ? WHERE id = ?
+UPDATE tasks SET status = ? WHERE id = (
+    SELECT MAX(id) FROM tasks WHERE title = (
+        SELECT title FROM tasks WHERE id = ?))
```

**Observed** — GNU `diff` returned 1 for changed text. The existing suite passed 8 tests. The checker returned 1 for failed checks.

```text
PASS R1 new tasks
FAIL R2 start
FAIL R2 reassign
FAIL R3 final list
PASS R4 team only
FAIL R4 all counts
PASS R5 invalid state
```

**Hold.** Առաջին սխալը երևում է `status 1 doing` հրամանից հետո։ Ներքին հարցումը գտնում է առաջին աշխատանքի վերնագիրը։ `MAX(id)`-ն այդ վերնագրով ընտրում է երկրորդը։ Սխալ պատճենում վերջում Անիի գործն է նշված ավարտված։ R5-ն անցնում է, քանի որ մերժված հրամանը պահպանում է արդեն սխալ վիճակը։

## 5. Restore and verify

```sh
patch -R -d "$lab/app/solution" -p0 < capstone/duplicate-title.patch
diff -u projects/assignment-tracker/solution/tracker.py "$lab/app/solution/tracker.py"
printf 'Diff exit = %s\n' "$?"
python3 -B "$lab/check_handoff.py" "$lab/app"
printf 'Check exit = %s\n' "$?"
python3 -B -m unittest discover -s "$lab/app/solution/tests" -v
```

**Observed** — Both exit codes were 0. All seven checks and eight solution tests passed. The checker printed these rows before the PASS lines.

```text
Fictional tasks after handoff
ID      Owner   Status  Title
1       Aram    done    Review notes
2       Ani     todo    Review notes
Owner   todo    doing   done    total
Ani     1       0       0       1
Aram    0       0       1       1
Team    1       0       1       2
closed: exit 2
```

Ուղղված տարբերակն օգտագործում է `WHERE id = ?` պայմանը։ Թեստը նոր տվյալներով է սկսվում։ Սխալ գործարկմամբ նախկինում փոխված իրական գրառումների վիճակը վերականգնելու համար պետք կլիներ դրանց նախնական պատճենը։

## 6. Teammate handoff

**Release decision** — Accept the unmodified reference for sequential use on one local computer. Remote use, simultaneous writers and account permissions were outside this check.

> Aram, use the copied `app/` folder and `check_handoff.py`. From their parent directory run `python3 -B check_handoff.py app`. Expect seven PASS lines. Then open `app/solution/README.md`. Use the same absolute database path as Ani. Run `list` before updating any task. If a row is missing, stop and check the path and ID. Report the command, version and observed rows with private data removed.

**Clean replay.** From the original course root, copy only the release inputs and run the teammate command.

```sh
handoff=$(mktemp -d)
cp -R projects/assignment-tracker "$handoff/app"
cp capstone/check_handoff.py "$handoff/"
(cd "$handoff" && python3 -B check_handoff.py app)
```

**Observed** — Seven PASS lines, exit 0. Local self-replay. No separate user account was involved.

[Setup](../projects/assignment-tracker/solution/README.md) · [Earlier verification](../projects/assignment-tracker/evidence/verification.md) · [Source register · TEST-01, CLI-02](../SOURCES.md) · [Module 09](../modules/09-capstone/README.md) · [09-G](../exercises/09-G.md)
