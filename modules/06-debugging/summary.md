# Module 06 · Debugging checklist

**Use when** — An AI report says a bug is fixed, a test passes unexpectedly or an output value disagrees with its source.

## Copy-ready prompt

```text
Use [temporary copy]. Make no edits. Reproduce [input] on fresh data.
Show [expected result] and the actual output, including [unchanged case].
Run [test]. Record its name, command, count, exit code and first mismatch.
Trace the wrong value to one line. Mark unexecuted checks as "not run".
Stop for review. After review, change only [allowed line or function].
Rerun the same test, the full suite and the original case on fresh data.
Return the diff, observed results and remaining uncertainty.
```

## Evidence to keep

| Step | Check | Investigate if… |
|---|---|---|
| 1. Reproduce | Original input and independently expected values | The input was sorted or the database was reused. |
| 2. Expose | Named failing assertion on the original fault | The test passes, runs zero cases or fails on import. |
| 3. Isolate | One line explains the observed value | The proposed change edits the expectation. |
| 4. Repair | Minimal diff, unchanged test now passing | A new test replaced the original failing test. |
| 5. Verify | Suite count and fresh output | Only an exit code was reported. |

## Two checks worth repeating

- **Project A** — For `status 2 done`, check both tasks owned by Ani. Expect `todo` and `done` in ID order.
- **Project B** — At 2 mm, expect 102 − 132 = −30 MPa. At 4 mm, keep 115 MPa before and no delta.

Ծրագրի սխալն ուղղելուց հետո նոր տվյալներով կրկնեք նույն փորձը։ Նախկինում վնասված տվյալները ստուգեք առանձին։ Եթե չունեք դրանց սկզբնական արժեքները, արձանագրեք՝ ինչն է դեռ անհայտ։

[Lesson](README.md) · [Guided](../../exercises/06-G.md) · [Independent](../../exercises/06-I.md) · [Quiz](../../exercises/06-Q.md)
