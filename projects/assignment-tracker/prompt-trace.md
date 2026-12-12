# Assignment tracker · Prompts and change evidence

**Provenance** — Reconstructed, illustrative teaching prompts. The files, command runs and regression results are from this project.

## Build prompt

```text
Build a small Python CLI for Ani and Aram from an empty project folder.
Create starter/tracker.py and solution/tracker.py. Make each edition work on its
own with Python and sqlite3. Give each edition a README and unittest CLI tests.

Require --db PATH so people working in different directories can choose the
same local SQLite file. Use columns id, title, owner and status. Create tasks
in todo. The starter must support add TITLE --owner NAME and list. Reject a
blank title or an unknown owner. Display rows in ID order.

In the complete edition add assign ID NAME, status ID STATE and progress.
Allow todo, doing and done. Preserve other tasks when updating one ID.
Report counts for Ani, Aram and Team. Include zero counts. Preserve starter
records when the complete edition opens the same database.

Show one two-person run and supply its final tasks as a CSV snapshot.
Test persistence across processes, rejected input, shared progress and
updates when one person owns two tasks. Use temporary databases.
```

**Resulting files** — [Starter CLI](starter/tracker.py) · [Complete CLI](solution/tracker.py) · [Starter tests](starter/tests/test_tracker.py) · [Complete tests](solution/tests/test_tracker.py) · [Sample snapshot](data/sample_tasks.csv)

## Focused change prompt

```text
Inspect the existing status command. Ani owns tasks 1 and 2. After
"status 2 done", task 1 must still be todo. Reproduce the problem using the CLI
and report both rows before editing. Limit the fix to the update predicate.
Add an assertion for the sibling task. Run the targeted test, then the suite.
```

**Illustrative flawed change** — Կարգավիճակի փոփոխությունը տարածվում է ընտրված առաջադրանքի պատասխանատուին պատկանող բոլոր առաջադրանքների վրա։ Միայն ընտրված առաջադրանքի վերջնական կարգավիճակը ստուգելու դեպքում սխալը մնում է աննկատ։ [Reproduction patch](evidence/owner-wide-update.patch)

## Reproduce in a temporary copy

1. From the `assignment-tracker` directory, copy the complete edition. Apply the illustrative change to that copy. This diagnostic uses the POSIX `patch` utility.

   ```sh
   trial=$(mktemp -d)
   cp -R solution "$trial/app"
   patch -d "$trial/app" -p0 < evidence/owner-wide-update.patch
   python3 "$trial/app/tracker.py" --db "$trial/demo.sqlite3" add "Calibrate" --owner Ani
   python3 "$trial/app/tracker.py" --db "$trial/demo.sqlite3" add "Plot" --owner Ani
   python3 "$trial/app/tracker.py" --db "$trial/demo.sqlite3" list
   python3 "$trial/app/tracker.py" --db "$trial/demo.sqlite3" status 2 done
   python3 "$trial/app/tracker.py" --db "$trial/demo.sqlite3" list
   ```

2. Run the weak check against the database. It passes on the faulty version.

   ```sh
   python3 - "$trial/demo.sqlite3" <<'PY'
   import sqlite3
   import sys

   with sqlite3.connect(sys.argv[1]) as db:
       selected = db.execute("SELECT status FROM tasks WHERE id = 2").fetchone()
   assert selected == ("done",), selected
   print("PASS: task 2 is done")
   PY
   ```

3. Run the strong check. Expect one failure. The assertion checks both rows using the public CLI.

   ```sh
   python3 -m unittest discover -s "$trial/app/tests" -k status_changes_only_selected_task -v
   ```

   | Task | Before | Expected after | Observed with flaw |
   |---|---|---|---|
   | 1 · Calibrate | todo | todo | done |
   | 2 · Plot | todo | done | done |

4. Restore the ID predicate in the temporary copy and rerun. Each test starts with a fresh database.

   ```sh
   patch -R -d "$trial/app" -p0 < evidence/owner-wide-update.patch
   python3 -m unittest discover -s "$trial/app/tests" -k status_changes_only_selected_task -v
   python3 -m unittest discover -s "$trial/app/tests" -v
   ```

**Fix** — SQL-ի `WHERE id = ?` պայմանը գտնում է մեկ առաջադրանք։ Ուղղումը փոխում է հետագա թարմացումների վարքագիծը։ Նախկին սխալ կանչով արդեն փոխված տվյալների վերականգնումը պահանջում է դրանց նախորդ վիճակի մասին տեղեկություն։ [Fixed implementation](solution/tracker.py) · [Observed results](evidence/verification.md)
