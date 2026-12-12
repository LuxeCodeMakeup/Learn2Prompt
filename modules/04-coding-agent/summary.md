# Module 04 · Agent review checklist

| Stage | Required evidence | Stop and investigate if… |
|---|---|---|
| Inspect | Working directory, applicable instructions, input and baseline command | The agent inspected a different copy. |
| Implement | Test that exposes the old behavior, then a narrow patch | The new test passes for the wrong reason. |
| Review | File list, diff and preserved behavior | Owner rules change during a status-only request. |
| Verify | Target test, full suite, independent CLI output | The test count is zero or a sibling task changed. |

## Copy-ready prompt

```text
Inspect [files and instructions]. Reproduce [input] in a disposable copy.
You may edit [paths]. Keep [existing behavior]. Show the failing assertion
before changing the code. Implement [one behavior]. Report both diffs,
the commands, exit codes, counts and observed output. Identify any check
you could not perform. If you delegate, assign each file to one writer.
```

## Evidence to keep

1. Save the original input and expected rows.
2. Record the path to the copy and the command that reproduces the issue.
3. Compare each changed file against that baseline.
4. Repeat the same test. Check the complete suite and one negative case.
5. Record the remaining uncertainty before handing over the result.

Եթե հրամանը հաջող է ավարտվել, բացեք պահպանված տվյալները նոր գործարկմամբ։ Մեկ առաջադրանքի կարգավիճակը փոխելու դեպքում ստուգեք նաև երկրորդ առաջադրանքը։ Եթե մի քանի agent են աշխատել, արդյունքները համեմատեք նույն սկզբնական տարբերակի հետ։

[Lesson](README.md) · [Guided](../../exercises/04-G.md) · [Independent](../../exercises/04-I.md) · [Quiz](../../exercises/04-Q.md)
