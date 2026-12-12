# Project A · Verification record

**Date** — 2026-12-11  
**Environment** — Linux, Python 3.12.14, SQLite 3.53.1, POSIX shell  
**Method** — Copied the project to a fresh temporary directory. Executed the setup, run and test blocks from all three READMEs in their stated working directories. Each CLI invocation started a new Python process.

| Check | Observed result |
|---|---|
| Starter README | Two tasks survived separate invocations. Ani owned task 1 and Aram owned task 2. Both were in `todo`. |
| Complete tracker README | Aram owned task 1 after reassignment. Its status was `done`. Both Aram and Team had one completed task. |
| Project README | Compared all four fields of all three SQLite rows against the CSV by ID. All matched. The team had one task in each state. |
| `python3 -m unittest discover -s starter/tests -v` | 4 passed. Covers empty storage, two different working directories sharing one file, bad input and rejection of transient storage. |
| `python3 -m unittest discover -s solution/tests -v` | 8 passed. Includes the starter behavior plus changes limited to one ID, reassignment with progress counts, empty progress and invalid updates. |
| Cross-edition handoff | Created task 1 with the starter, reassigned it and set it to `doing` with the complete tracker. The starter then read `1 / Aram / doing / Legacy task` from the same file. |
| Deliberately faulty implementation | The weak assertion passed. The two-row test failed with exit code 1. After restoring the ID predicate, the targeted test passed and all eight complete-tracker tests passed. |

## Observed team report

```text
Owner	todo	doing	done	total
Ani	0	1	0	1
Aram	1	0	1	2
Team	1	1	1	3
```

## Regression evidence

The weak assertion printed `PASS: task 2 is done`. The stronger assertion reported the following first difference. Output order is actual, then expected.

```text
First differing element 0:
['1', 'Ani', 'done', 'Calibrate']
['1', 'Ani', 'todo', 'Calibrate']
```

[Two-person review commands](../README.md) · [Exact failure and fix commands](../prompt-trace.md) · [Sample CSV](../data/sample_tasks.csv)

## Verification scope

Executed on the Linux configuration above. Windows, macOS and other Python versions were not tested. The shared-file checks exercised separate local processes. Remote access and multi-user authentication are outside this project's scope.
