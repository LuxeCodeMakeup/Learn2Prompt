# Project brief · Two-person assignment tracker

**Starting request** — “Build a tracker for me and my teammate.”

**Users and outcome.** Ani and Aram share a lab computer. At handoff, each needs to see who owns the next task and how much work remains. Both can update any task. Owner names record responsibility.

**First useful version.** A Python command-line interface (CLI) stores tasks in one local SQLite file. Both users pass the same absolute path with `--db`. Each task has a stable ID, title, one owner and one status.

**Main workflow.** Ani creates “Review notes” for herself. She marks it `doing`. Aram takes ownership and marks it `done`. Both read the same list and team totals on subsequent runs.

| ID | Requirement | Acceptance check |
|---|---|---|
| R1 | Create a titled task for Ani or Aram. | A fresh store assigns ID 1. A later `list` shows the title, owner and `todo`. |
| R2 | Reassign or change status by ID. | Reassignment preserves ID, title and status. Updating task 1 leaves task 2 intact. |
| R3 | Make handoff easy to inspect. | One `list` command shows ID, owner, status and title together. Neither user needs to open the database manually. |
| R4 | Show shared progress. | `progress` gives counts for Ani, Aram and Team. With one completed task and one open task, Team has total 2 and done 1. |
| R5 | Reject invalid updates. | An unknown status returns a nonzero exit code. The saved rows remain identical. |

**File map** · relative to `projects/assignment-tracker/`

```text
solution/tracker.py             CLI and SQLite persistence
solution/tests/test_tracker.py  command-line behavior checks
solution/README.md              setup, run and test instructions
data/sample_tasks.csv           expected three-task review snapshot
```

**Definition of done.** From a clean copy, follow the README, complete the two-person workflow, check R1–R5, and run the complete-edition tests. Retain the final list, progress table and test outcome for handoff.

**Deferred.** Remote access. Reopen this decision when a required handoff involves two different computers and the team can demonstrate where the shared-computer workflow breaks down.
