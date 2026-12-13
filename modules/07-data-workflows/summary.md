# Module 07 · Data review checklist

## Before analysis

| Check | Evidence to retain |
|---|---|
| Source | Author, date, file, purpose, synthetic label or experimental method |
| Research question | What changes, what stays fixed and which quantity is compared |
| Schema | Exact header, units, finite values, sign convention and unique keys |
| Missingness | Separate blank readings, absent rows, invalid structure and measured zero |
| Reproduction | Input digest, package versions, commands, exit codes and fresh report path |

## Copy-ready prompt

```text
Read [source and dictionary]. Name the exact comparison, units and keys.
Preserve the originals. Test a malformed copy. Match by numeric position.
Keep unpaired rows visible. Calculate after minus before for complete
pairs only. Return a hand check, counts, sum, mean, unit-labelled chart,
interpretation and commands. State what the bars mean, which assumptions
are missing and what the evidence cannot support. Identify synthetic data.
```

## Synthetic Project B checks

1. Match 2 mm by position. Compute 102 − 132 = −30 MPa.
2. Keep 115 MPa at 4 mm. Leave the final value and change blank.
3. Check 6 mm for the exception. Compute 93 − 88 = +5 MPa.
4. Add the five changes. Divide −83 MPa by 5 to obtain −16.60 MPa.
5. Inspect the chart. Upper bars show ±1 assigned standard uncertainty. Lower stems show the signed changes relative to zero.
6. Compare every output row with the input using [audit.py](audit.py).

**Interpretation.** Տարբեր դիրքերի լարումների ցրվածությունը նկարագրում է տարածական փոփոխությունը։ Տվյալ դիրքի ստանդարտ անորոշությունը վերաբերում է այդ չափմանը։ Տարբերության անորոշությունը կախված է նաև երկու գնահատականների կապից։ Եթե կապը հայտնի չէ, նշեք հաշվարկի ենթադրությունը։ Բացակայող չափումը պահեք դատարկ։

[Lesson](README.md) · [Guided](../../exercises/07-G.md) · [Independent](../../exercises/07-I.md) · [Quiz](../../exercises/07-Q.md)
