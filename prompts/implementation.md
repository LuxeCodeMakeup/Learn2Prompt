# Implementation · Change one behavior

## When to use

Օգտագործեք, երբ կարող եք անվանել այն վարքագիծը, որը պետք է փոխվի, և այն հարակից կանոնը, որը պետք է պահպանվի։

## Reusable template

```text
Inspect [repository, instructions and tests]. Summarize the current
behavior. Work only in [allowed copy and paths]. Implement [change].
Keep [invariants]. Write a failing test first. Check [inputs] through
the public interface. Return the diff, commands, test counts, results
and any checks you could not run. Do not publish or access live data.
```

## Filled-in example

```text
Copy projects/assignment-tracker/solution to a new temporary folder.
In that copy edit only tracker.py and tests/test_tracker.py. Accept
DoNe, ToDo and DoInG in status. Store lowercase. Retain strict owner
spelling and rejection of closed. Add a CLI test, run it against the
original parser and report the failure. Apply the smallest parser fix.
Rerun the test and full suite. Try owner ani and read back the rows.
Show both diffs, exit codes and the number of tests actually run.
```

## Check the output

1. Inspect the two diffs against the baseline. Look for a conversion on `status`.
2. Check the stored spelling after each call and the rejection of `closed`.
3. Check the invalid owner independently, even if the tests pass.

Սկզբնական տարբերակում մուտքը մերժվում է։ Փոփոխությունից հետո `DoNe`-ը պահվում է որպես `done`։ Անվան համար `ani` գրությունը շարունակում է վերադարձնել 2 կոդը։ Լրացուցիչ առաջադրանք չպետք է հայտնվի։

[Practice](../modules/04-coding-agent/README.md) · [Source register · CLI-01](../SOURCES.md) · [Prompt library](README.md)
