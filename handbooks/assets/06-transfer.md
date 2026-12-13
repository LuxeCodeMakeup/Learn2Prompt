# Follow the value back to its position

**Predict first.** The flawed report shows −20 MPa for a starting value of 132 MPa. Recover the final value by addition. Locate it in the middle column.

![Two paths from 132 MPa to a final reading in a differently ordered list](06-pairs.svg)

**Figure 2.** Project B · Original illustration from the [synthetic CSV](../../projects/materials-analysis/data/synthetic_stress.csv). Row numbers count only the `after` records.

1. **Trace the dashed line.** 132 − 20 = 112 MPa։ Երկրորդ տողում տեսնում ենք այդ արժեքը։ Այն պատկանում է 0 mm դիրքին։ Նույն սյունակում երկու չափում կարող են նաև նույն արժեքն ունենալ։ Արժեքը գտնելուց հետո միշտ ստուգեք դիրքը։
2. **Trace the solid line.** Վերջնական չափումների հինգերորդ տողում դիրքը 2 mm է։ 102 MPa արժեքը համադրեք նույն դիրքի սկզբնական 132 MPa արժեքի հետ։
3. **Check the blank.** Վեցերորդ տողում դիրքը 4 mm է։ Դիրքը կա, բայց չափումը բացակայում է։ Համապատասխան գրառման առկայությունը դեռ չի նշանակում, որ կարելի է հաշվել տարբերությունը։

**Review question.** Would `zip(..., strict=True)` catch this particular fault?

**Answer** — No. Both inputs contain six items. `strict=True` ընտրանքը հայտնաբերում է երկարության տարբերությունը։ Երկու շարքի տարրերի դիրքերը համեմատելու համար յուրաքանչյուր արժեքը պետք է փնտրել իր բանալիով։

[Source register · TEST-03, TEST-05](../../SOURCES.md) · [Pairing code](../../projects/materials-analysis/solution/analysis.py) · [Independent exercise](../../exercises/06-I.md)
