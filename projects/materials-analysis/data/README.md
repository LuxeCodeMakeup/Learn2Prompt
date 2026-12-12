# Synthetic dataset · Residual stress

**Provenance** — Learn2Prompt teaching fixture, 2026-12-11. Hand-authored synthetic values.  
**File** — [synthetic_stress.csv](synthetic_stress.csv)  
**Design** — One fictional plate, six positions along a line. Two nominal treatment states. Positive stress denotes tension.

Այս թվերը կազմվել են համադրման մեթոդը ստուգելու համար։ Որևէ նյութի բաղադրություն, ջերմաստիճան կամ սարք այս թվերին չի վերագրվել։ CSV-ում վերջնական չափումների տողերը միտումնավոր այլ հերթականությամբ են դասավորված։

| Column | Unit | Accepted values |
|---|---|---|
| `position_mm` | mm | Finite, nonnegative position. Each numeric position occurs at most once per treatment. |
| `treatment` | — | `before` or `after`. |
| `stress_MPa` | MPa | Finite signed value. Zero is a measured value. |
| `uncertainty_MPa` | MPa | Finite, nonnegative assigned standard uncertainty for that reading. |

**Missingness** — Եթե նույն տողի երկու վերջին դաշտերը դատարկ են, տվյալ դիրքի չափումը բացակայում է։ Թերի տողը, որտեղ բացակայում է միայն անորոշությունը կամ միայն լարումը, համարվում է սխալ։ Ամբողջական տարբերակը պահպանում է նաև այն դիրքը, որը կա միայն մեկ փուլի տողերում։

**Uncertainty** — Յուրաքանչյուր սինթետիկ չափման համար առանձին տրված է ստանդարտ անորոշություն։ Այստեղ այն ընտրված է ուսումնական օրինակի համար։ Գծիկները չեն ներկայացնում թիթեղի տարբեր դիրքերի լարումների ցրվածությունը։ Երկու չափումների սխալների փոխկապվածության մասին տվյալ չկա, ուստի տարբերության համար առանձին անորոշություն չենք գնահատել։

**Independent check** — 2 mm դիրքը գտեք երկու փուլերի տողերում։ Ստուգեք՝ 102 − 132 = −30 MPa։ 4 mm դիրքի դեպքում վերջնական չափումը բացակայում է, ուստի տարբերություն չի հաշվվում։
