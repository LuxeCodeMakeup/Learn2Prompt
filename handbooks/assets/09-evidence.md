# Can a sign error survive a rerun?

**Illustrative AI review · reconstructed**

> Both runs gave a shift of 5.40 MPa when I omitted 6 mm. The sign must be correct. The material is safe.

**Predict first.** Reverse the subtraction in every pair of the synthetic data. What happens to each mean? What happens to the distance between the two means?

## Check the sign against the raw input

Run from the course root. Use the original reader and calculate the changes independently of the report.

```sh
(cd projects/materials-analysis && python3 -B - <<'PY'
from pathlib import Path
from statistics import mean
from measurements import load
data = load(Path("data/synthetic_stress.csv"))
before, after = data["before"], data["after"]
delta = {p: after[p].stress - before[p].stress
         for p in before.keys() & after.keys()
         if before[p] is not None and after[p] is not None}
for sign in (1, -1):
    full = mean(sign * d for d in delta.values())
    omit = mean(sign * d for p, d in delta.items() if p != 6)
    print(f"{full:+.2f}  {omit:+.2f}  {abs(omit - full):.2f}")
PY
)
```

**Observed output · synthetic data** — Full mean, mean without 6 mm and absolute shift, all in MPa. The second row deliberately reverses the sign.

```text
-16.60  -22.00  5.40
+16.60  +22.00  5.40
```

**Check one pair.** 6 mm դիրքում լարումն աճել է 5 MPa-ով։ `after − before` կարգով ստանում ենք +5 MPa։ Հակառակ կարգով կստանանք −5 MPa։ Եթե բոլոր տարբերությունների նշանները փոխենք, երկու միջինների նշաններն էլ կփոխվեն։ Դրանց միջև հեռավորությունը կմնա նույնը։

## Decide what the evidence supports

**Sign check.** Գումարն ամենից շատ մեծանում է, երբ հանում ենք ամենափոքր տարբերությունը՝ −36 MPa։ Ստանում ենք −83 − (−36) = −47 MPa։ Նույնիսկ այս գումարն է բացասական։ Ուստի մեկական զույգ հանելուց հետո բոլոր հինգ միջիններն էլ բացասական են։

**Decision** — Reject the safety claim. Այս սինթետիկ օրինակում 5.40 MPa-ը ցույց է տալիս, թե որքան է փոխվել միջինը մեկ զույգ հանելիս։ Այդ թվով հնարավոր չէ գնահատել չափման անորոշությունը կամ իրական նյութի անվտանգությունը։

[Synthetic input](../../projects/materials-analysis/data/synthetic_stress.csv) · [Rubric](../../capstone/rubric.md) · [Source register · CAP-01, CAP-03](../../SOURCES.md)
