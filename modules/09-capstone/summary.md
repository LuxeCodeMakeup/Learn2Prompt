# Module 09 · Capstone checklist

## When to use it

Նախագիծը փոխանցելուց առաջ յուրաքանչյուր որոշման կողքին գրեք այն ստուգումը, որը կարող է փոխել այդ որոշումը։ Եթե ստուգումը դեռ չեք կատարել, արդյունքը նշեք `not run`։

## Procedure

1. Name the users, their question, the data source and one limit.
2. Choose a case that could expose a plausible error. Predict the values.
3. Save the prompt, the proposed change and your decision.
4. Reproduce one failure in a copy. Inspect the diff. Repeat the same check.
5. Test the complete project. Run the handoff from a fresh folder.
6. Match each claim to the command, observed output and remaining uncertainty.

| Claim | Minimum check | Reason to hold |
|---|---|---|
| Tracker updated the right task | Read both IDs and counts per owner. | Only the team total matches. |
| Synthetic mean is correct | Add the signed differences independently. | A missing pair counted as zero. |
| Omission is correct | Remove one complete pair. Count again. | The denominator stayed at the full count (5 instead of 4). |
| Another reader can run it | Follow the README in a clean copy. | A file exists only on the author’s machine. |

## Copy-ready prompt

```text
Inspect [files] for [decision]. Keep [baseline] unchanged. Use [case].
Compare the expected [rows or numbers with units] with actual output.
Give the command and exit code for each check. Report one limitation.
Mark anything you did not run. Hold the handoff on any unresolved mismatch.
```

**Decision check.** Նույն հրամանը երկու անգամ գործարկելով կարող եք կրկնել նաև սխալը։ Մեկ արդյունքը ստուգեք այլ եղանակով։ Սինթետիկ տվյալներով հաշվարկը վերաբերում է միայն տրված օրինակին։

[Lesson](README.md) · [Guided](../../exercises/09-G.md) · [Independent](../../exercises/09-I.md) · [Quiz](../../exercises/09-Q.md) · [Rubric](../../capstone/rubric.md)
