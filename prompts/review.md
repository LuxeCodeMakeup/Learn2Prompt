# Review · Test the claim in a diff

## When to use

Օգտագործեք, երբ առաջարկը համոզիչ է թվում, իսկ թեստերը ստուգում են միայն արդյունքի ձևաչափը։ Փնտրեք մեկ մուտք, որը կարող է հերքել պնդումը։

## Reusable template

```text
Review [diff] against [acceptance criteria]. Read [fixtures] first.
Use read-only inspection. For each actionable finding give file and
line, trigger, observed or predicted effect, minimal counterexample
and a focused check. Label predictions. Prioritize errors that change
the result. State which checks actually ran. Make no edits.
```

## Filled-in example

```text
Inspect projects/materials-analysis/evidence/row-order.patch alongside
solution/analysis.py and data/synthetic_stress.csv in that project.
The synthetic report must compare by numeric position and keep missing
readings visible. Predict the signed delta at 2 mm from the proposed
code and from the raw pair. Identify a test that would catch the error.
Explain whether checking only the exported row count is sufficient.
```

## Check the output

1. Locate the `2,before` and `2,after` records in the raw CSV.
2. Trace the second value consumed from the after rows by the faulty loop.
3. Confirm the predicted failure with the linked disposable-copy procedure.

Սինթետիկ տվյալներում 2 mm դիրքի համար ճիշտ տարբերությունը 102 − 132 = −30 MPa է։ Տողերի հերթականությամբ ընտրված 112 MPa արժեքը պատկանում է 0 mm դիրքին։ Սխալ տարբերությունը −20 MPa է։ Երկու աղյուսակն էլ կարող են ունենալ վեց տող։

[Practice](../projects/materials-analysis/prompt-trace.md) · [Source register · DATA-03, TEST-03](../SOURCES.md) · [Prompt library](README.md)
