# Debugging · Collect evidence before patching

## When to use

Այս երկու հարցումները տվեք հերթով։ Երկրորդին անցեք, երբ կարողանաք նույն մուտքով ինքնուրույն կրկնել սխալը։

## Reusable template

```text
1. Diagnose [symptom] in [disposable copy]. Make no edits. Show a
minimal input, expected and actual outputs, the command, exit code,
first point of divergence and a test that distinguishes two hypotheses.
Stop with an evidence table.
2. After I reproduce it, fix only [responsible line]. Keep [control].
Run the same test and the full suite. Explain any remaining data damage.
```

## Filled-in example

```text
1. In a temporary Project A copy with owner-wide-update.patch applied,
create Calibrate and Plot for Ani. Run status 2 done. Show both stored
rows before and after. Compare selecting by owner and selecting by ID.
Show why checking only task 2 can pass. Stop before changing the code.
2. Once reproduced, correct only the UPDATE predicate. Use a fresh DB,
repeat the two-row test and run the suite. Check the old DB separately.
```

## Check the output

1. Inspect the first row after the faulty update. It should expose the failure.
2. Find the same test name in the failing and passing output.
3. Compare `list` on both databases after the fix.

Սխալ տարբերակում երկու տողն էլ դառնում են `done`։ Նոր տվյալներով ճիշտ արդյունքը `todo`, ապա `done` է։ Ծրագրի ուղղումը չի վերականգնում հին ֆայլում արդեն փոխված տողերը։

[Practice](../projects/assignment-tracker/prompt-trace.md) · [Source register · TEST-01, TEST-04](../SOURCES.md) · [Prompt library](README.md)
